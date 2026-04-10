#!/usr/bin/env python3
"""
审计日志模型
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class AuditLog(Base):
    """审计日志表"""
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # 操作信息
    action = Column(String(100), nullable=False)  # 操作类型
    resource_type = Column(String(50), nullable=False)  # 资源类型: user, task, etc.
    resource_id = Column(Integer, nullable=True)  # 资源ID
    details = Column(Text)  # 操作详情
    changes = Column(JSON)  # 变更数据
    
    # IP和用户代理
    ip_address = Column(String(45))
    user_agent = Column(String(500))
    
    # 外键关系
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.now)
    
    # 关系
    user = relationship("User")
