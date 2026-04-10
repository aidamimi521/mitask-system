#!/usr/bin/env python3
"""
任务接收人模型
"""

from sqlalchemy import Column, Integer, String, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base
from app.core.config import settings


class Recipient(Base):
    """任务接收人表"""
    __tablename__ = "recipients"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    type = Column(Enum(*settings.RECIPIENT_TYPES), nullable=False)
    mobile = Column(String(11), nullable=True)
    email = Column(String(100), nullable=True)
    notes = Column(String(500))  # 备注
    
    # 外键关系
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=lambda: datetime.now())
    updated_at = Column(DateTime, default=lambda: datetime.now(), onupdate=lambda: datetime.now())
    
    # 关系
    user = relationship("User", back_populates="recipients")
    tasks = relationship("Task", back_populates="recipient")
