from pydantic import BaseModel, EmailStr, validator
from typing import Optional
import re

class UserRegisterSchema(BaseModel):
    """用户注册请求模式"""
    username: str
    email: EmailStr
    password: str
    confirm_password: str
    
    @validator('username')
    def validate_username(cls, v):
        if len(v) < 3 or len(v) > 20:
            raise ValueError('用户名长度必须在3-20个字符之间')
        
        if not re.match(r'^[a-zA-Z0-9_]+$', v):
            raise ValueError('用户名只能包含字母、数字和下划线')
        
        return v
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('密码长度至少8个字符')
        
        # 检查是否包含字母和数字
        if not re.search(r'[a-zA-Z]', v) or not re.search(r'[0-9]', v):
            raise ValueError('密码必须包含字母和数字')
        
        return v
    
    @validator('confirm_password')
    def validate_confirm_password(cls, v, values):
        if 'password' in values and v != values['password']:
            raise ValueError('两次输入的密码不一致')
        return v

class UserLoginSchema(BaseModel):
    """用户登录请求模式"""
    username: str
    password: str

class UserUpdateSchema(BaseModel):
    """用户更新请求模式"""
    display_name: Optional[str] = None
    avatar_url: Optional[str] = None
    
    @validator('display_name')
    def validate_display_name(cls, v):
        if v is not None and len(v) > 50:
            raise ValueError('显示名称不能超过50个字符')
        return v

class UserResponseSchema(BaseModel):
    """用户响应模式"""
    id: int
    username: str
    email: str
    display_name: Optional[str] = None
    avatar_url: Optional[str] = None
    status: str
    role: str
    created_at: str
    updated_at: str
    
    class Config:
        from_attributes = True

class UserPublicResponseSchema(BaseModel):
    """用户公开响应模式（不包含敏感信息）"""
    id: int
    username: str
    display_name: Optional[str] = None
    avatar_url: Optional[str] = None
    
    class Config:
        from_attributes = True