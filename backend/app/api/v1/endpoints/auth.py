#!/usr/bin/env python3
"""
认证API
"""

from datetime import datetime, timedelta
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import jwt
from pydantic import BaseModel

from app.core.config import settings
from app.core.database import get_db
from app.models.user import User
from app.services.sms import send_verification_code
from app.utils.security import verify_password, get_password_hash

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login")


class SendCodeRequest(BaseModel):
    """发送验证码请求"""
    mobile: str


class VerifyCodeRequest(BaseModel):
    """验证验证码请求"""
    mobile: str
    code: str


class LoginRequest(BaseModel):
    """登录请求"""
    mobile: str
    password: str


class RegisterRequest(BaseModel):
    """注册请求"""
    mobile: str
    password: str
    code: str
    nickname: Optional[str] = None


class TokenResponse(BaseModel):
    """令牌响应"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int


@router.post("/send-code", response_model=dict)
async def send_verification_code_api(request: SendCodeRequest, db: Session = Depends(get_db)):
    """发送验证码"""
    # 这里应该调用短信服务发送验证码
    # 实际实现中，应该生成验证码并存储到Redis，设置过期时间
    code = "123456"  # 测试用固定验证码
    
    # 模拟发送短信
    success = send_verification_code(request.mobile, code)
    
    if success:
        return {"message": "验证码已发送", "mobile": request.mobile}
    else:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="验证码发送失败"
        )


@router.post("/verify-code", response_model=dict)
async def verify_code_api(request: VerifyCodeRequest, db: Session = Depends(get_db)):
    """验证验证码"""
    # 这里应该从Redis验证验证码
    # 测试用，固定验证码123456
    if request.code != "123456":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="验证码错误"
        )
    
    return {"message": "验证码验证成功", "mobile": request.mobile}


@router.post("/register", response_model=dict)
async def register_api(request: RegisterRequest, db: Session = Depends(get_db)):
    """用户注册"""
    # 检查手机号是否已注册
    existing_user = db.query(User).filter(User.mobile == request.mobile).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="手机号已注册"
        )
    
    # 验证验证码（简化）
    if request.code != "123456":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="验证码错误"
        )
    
    # 创建用户
    user = User(
        mobile=request.mobile,
        password_hash=get_password_hash(request.password),
        nickname=request.nickname or f"用户{request.mobile[-4:]}",
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return {
        "message": "注册成功",
        "user_id": user.id,
        "mobile": user.mobile,
        "nickname": user.nickname
    }


@router.post("/login", response_model=TokenResponse)
async def login_api(request: LoginRequest, db: Session = Depends(get_db)):
    """密码登录"""
    user = db.query(User).filter(User.mobile == request.mobile).first()
    
    if not user or not verify_password(request.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="手机号或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if user.status != "active":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="用户账户不可用"
        )
    
    # 更新最后登录时间
    user.last_login = datetime.now()
    db.commit()
    
    # 生成JWT令牌
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id), "role": user.role},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }


@router.post("/login-sms", response_model=TokenResponse)
async def login_sms_api(request: VerifyCodeRequest, db: Session = Depends(get_db)):
    """短信验证码登录"""
    # 验证验证码
    if request.code != "123456":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="验证码错误"
        )
    
    user = db.query(User).filter(User.mobile == request.mobile).first()
    
    if not user:
        # 如果用户不存在，自动注册
        user = User(
            mobile=request.mobile,
            password_hash=get_password_hash(""),  # 空密码
            nickname=f"用户{request.mobile[-4:]}",
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    
    if user.status != "active":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="用户账户不可用"
        )
    
    # 更新最后登录时间
    user.last_login = datetime.now()
    db.commit()
    
    # 生成JWT令牌
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id), "role": user.role},
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """创建JWT访问令牌"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now() + expires_delta
    else:
        expire = datetime.now() + timedelta(minutes=15)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt
