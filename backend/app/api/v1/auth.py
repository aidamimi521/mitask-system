from flask import Blueprint, request, jsonify
from app import db
from app.models.user import User
from app.schemas.user import UserRegisterSchema, UserLoginSchema
import jwt
import datetime
from functools import wraps

auth_bp = Blueprint('auth', __name__)

def token_required(f):
    """JWT令牌验证装饰器"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # 从请求头获取令牌
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            if auth_header.startswith('Bearer '):
                token = auth_header.split(' ')[1]
        
        if not token:
            return jsonify({
                'success': False,
                'message': '令牌缺失'
            }), 401
        
        try:
            # 验证令牌
            from app import create_app
            app = create_app()
            data = jwt.decode(token, app.config['JWT_SECRET_KEY'], algorithms=['HS256'])
            current_user = User.query.get(data['user_id'])
            
            if not current_user:
                return jsonify({
                    'success': False,
                    'message': '用户不存在'
                }), 401
            
        except jwt.ExpiredSignatureError:
            return jsonify({
                'success': False,
                'message': '令牌已过期'
            }), 401
        except jwt.InvalidTokenError:
            return jsonify({
                'success': False,
                'message': '无效令牌'
            }), 401
        
        return f(current_user, *args, **kwargs)
    
    return decorated

@auth_bp.route('/register', methods=['POST'])
def register():
    """用户注册"""
    try:
        # 验证请求数据
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'message': '请求数据不能为空'
            }), 400
        
        # 使用Pydantic验证
        try:
            user_data = UserRegisterSchema(**data)
        except Exception as e:
            errors = {}
            for error in e.errors():
                field = error['loc'][0]
                message = error['msg']
                if field not in errors:
                    errors[field] = []
                errors[field].append(message)
            
            return jsonify({
                'success': False,
                'message': '数据验证失败',
                'errors': errors
            }), 400
        
        # 检查用户名是否已存在
        existing_user = User.query.filter_by(username=user_data.username).first()
        if existing_user:
            return jsonify({
                'success': False,
                'message': '注册失败',
                'errors': {
                    'username': ['用户名已存在']
                }
            }), 400
        
        # 检查邮箱是否已存在
        existing_email = User.query.filter_by(email=user_data.email).first()
        if existing_email:
            return jsonify({
                'success': False,
                'message': '注册失败',
                'errors': {
                    'email': ['邮箱已存在']
                }
            }), 400
        
        # 创建新用户
        new_user = User(
            username=user_data.username,
            email=user_data.email,
            display_name=user_data.username  # 默认显示名称为用户名
        )
        
        # 设置密码
        new_user.set_password(user_data.password)
        
        # 保存到数据库
        db.session.add(new_user)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': '注册成功',
            'data': {
                'user_id': new_user.id,
                'username': new_user.username,
                'email': new_user.email,
                'created_at': new_user.created_at.isoformat()
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': '服务器内部错误',
            'error': str(e)
        }), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """用户登录"""
    try:
        # 验证请求数据
        data = request.get_json()
        
        if not data:
            return jsonify({
                'success': False,
                'message': '请求数据不能为空'
            }), 400
        
        # 使用Pydantic验证
        try:
            login_data = UserLoginSchema(**data)
        except Exception as e:
            return jsonify({
                'success': False,
                'message': '数据验证失败',
                'errors': str(e)
            }), 400
        
        # 查找用户（支持用户名或邮箱登录）
        user = User.query.filter(
            (User.username == login_data.username) | (User.email == login_data.username)
        ).first()
        
        if not user:
            return jsonify({
                'success': False,
                'message': '用户名或密码错误'
            }), 401
        
        # 验证密码
        if not user.check_password(login_data.password):
            return jsonify({
                'success': False,
                'message': '用户名或密码错误'
            }), 401
        
        # 检查用户状态
        if user.status != 'active':
            return jsonify({
                'success': False,
                'message': '用户账户已被禁用'
            }), 403
        
        # 生成JWT令牌
        from app import create_app
        app = create_app()
        
        token_payload = {
            'user_id': user.id,
            'username': user.username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)
        }
        
        token = jwt.encode(token_payload, app.config['JWT_SECRET_KEY'], algorithm='HS256')
        
        return jsonify({
            'success': True,
            'message': '登录成功',
            'data': {
                'token': token,
                'user': user.to_dict()
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': '服务器内部错误',
            'error': str(e)
        }), 500

@auth_bp.route('/logout', methods=['POST'])
@token_required
def logout(current_user):
    """用户登出"""
    # 在实际应用中，这里可以处理令牌黑名单等
    return jsonify({
        'success': True,
        'message': '登出成功'
    }), 200

@auth_bp.route('/me', methods=['GET'])
@token_required
def get_current_user(current_user):
    """获取当前用户信息"""
    return jsonify({
        'success': True,
        'data': current_user.to_dict()
    }), 200