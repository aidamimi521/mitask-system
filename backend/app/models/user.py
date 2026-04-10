#!/usr/bin/env python3
"""
用户模型
"""

from datetime import datetime, timedelta
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.orm import relationship
import enum

from app.core.database import Base
from app.core.config import settings


class UserRole(str, enum.Enum):
    """用户角色"""
    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    USER = "user"


class UserStatus(str, enum.Enum):
    """用户状态"""
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"


class User(Base):
    """用户表"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    mobile = Column(String(11), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    nickname = Column(String(50))
    avatar = Column(String(255))
    
    # 用户角色和状态
    role = Column(Enum(UserRole), default=UserRole.USER)
    status = Column(Enum(UserStatus), default=UserStatus.ACTIVE)
    
    # 付费状态
    is_paid = Column(Boolean, default=False)
    paid_until = Column(DateTime, nullable=True)
    
    # 免费用户限制
    free_tasks_used = Column(Integer, default=0)
    free_tasks_limit = Column(Integer, default=settings.FREE_USER_MAX_TASKS)
    free_valid_until = Column(DateTime, default=lambda: datetime.now() + timedelta(days=settings.FREE_USER_VALID_DAYS))
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    last_login = Column(DateTime, nullable=True)
    
    # 关系
    tasks = relationship("Task", back_populates="owner")
    recipients = relationship("Recipient", back_populates="user")
    payments = relationship("Payment", back_populates="user")
    
    def can_create_task(self) -> bool:
        """检查用户是否可以创建任务"""
        if self.is_paid and self.paid_until and self.paid_until > datetime.now():
            return True
        
        if self.free_valid_until and self.free_valid_until > datetime.now():
            return self.free_tasks_used < self.free_tasks_limit
        
        return False
    
    def get_remaining_free_tasks(self) -> int:
        """获取剩余免费任务数"""
        if self.is_paid:
            return float('inf')  # 付费用户无限制
        
        if self.free_valid_until and self.free_valid_until > datetime.now():
            return max(0, self.free_tasks_limit - self.free_tasks_used)
        
        return 0
