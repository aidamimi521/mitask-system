#!/usr/bin/env python3
"""
任务模型
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Enum, ForeignKey, JSON
from sqlalchemy.orm import relationship
import enum

from app.core.database import Base
from app.core.config import settings


class TaskStatus(str, enum.Enum):
    """任务状态"""
    DRAFT = "draft"  # 草稿
    PUBLISHED = "published"  # 已发布
    IN_PROGRESS = "in_progress"  # 进行中
    COMPLETED = "completed"  # 已完成
    STOPPED = "stopped"  # 已停止
    DELETED = "deleted"  # 已删除（回收站）


class TaskPriority(str, enum.Enum):
    """任务优先级"""
    URGENT = "urgent"  # 紧急
    HIGH = "high"  # 高
    MEDIUM = "medium"  # 中
    LOW = "low"  # 低


class Task(Base):
    """任务表"""
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    
    # 任务属性
    status = Column(Enum(TaskStatus), default=TaskStatus.DRAFT)
    priority = Column(Enum(TaskPriority), default=TaskPriority.MEDIUM)
    
    # 期限设置
    has_deadline = Column(Boolean, default=False)
    deadline = Column(DateTime, nullable=True)
    remind_before_days = Column(Integer, default=1)  # 提前几天提醒
    
    # 进度跟踪
    progress = Column(Integer, default=0)  # 0-100
    progress_notes = Column(Text)  # 进度说明
    
    # 完成信息
    completed_at = Column(DateTime, nullable=True)
    completion_notes = Column(Text)
    
    # 元数据
    tags = Column(JSON, default=list)  # 标签
    attachments = Column(JSON, default=list)  # 附件列表
    
    # 外键关系
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    recipient_id = Column(Integer, ForeignKey("recipients.id"), nullable=True)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    published_at = Column(DateTime, nullable=True)
    deleted_at = Column(DateTime, nullable=True)  # 软删除时间
    
    # 关系
    owner = relationship("User", back_populates="tasks")
    recipient = relationship("Recipient", back_populates="tasks")
    
    def is_expired(self) -> bool:
        """检查任务是否过期"""
        if not self.has_deadline or not self.deadline:
            return False
        return datetime.now() > self.deadline
    
    def days_until_deadline(self) -> int:
        """距离截止日期还有多少天"""
        if not self.has_deadline or not self.deadline:
            return None
        
        delta = self.deadline - datetime.now()
        return max(0, delta.days)
    
    def should_remind(self) -> bool:
        """是否需要提醒"""
        if not self.has_deadline or not self.deadline:
            return False
        
        if self.status in [TaskStatus.COMPLETED, TaskStatus.STOPPED, TaskStatus.DELETED]:
            return False
        
        days_left = self.days_until_deadline()
        return days_left is not None and days_left <= self.remind_before_days
