#!/usr/bin/env python3
"""
MI-TASK蜜务通系统后端启动脚本
"""
import os
import sys
from app import create_app, db

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

app = create_app()

@app.cli.command('init-db')
def init_db():
    """初始化数据库"""
    with app.app_context():
        db.create_all()
    print('✅ 数据库初始化完成')

@app.cli.command('create-admin')
def create_admin():
    """创建管理员用户"""
    from app.models.user import User
    
    with app.app_context():
        # 检查是否已存在管理员
        admin = User.query.filter_by(username='admin').first()
        if admin:
            print('⚠️  管理员用户已存在')
            return
        
        # 创建管理员用户
        admin = User(
            username='admin',
            email='admin@mitask.com',
            display_name='系统管理员',
            role='admin'
        )
        admin.set_password('Admin123!')
        
        db.session.add(admin)
        db.session.commit()
        
        print('✅ 管理员用户创建成功')
        print(f'   用户名: admin')
        print(f'   密码: Admin123!')
        print(f'   邮箱: admin@mitask.com')

if __name__ == '__main__':
    # 开发环境运行
    app.run(host='0.0.0.0', port=5000, debug=True)