#!/usr/bin/env python3
"""
支付模型
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
import enum

from app.core.database import Base


class PaymentStatus(str, enum.Enum):
    """支付状态"""
    PENDING = "pending"  # 待支付
    PAID = "paid"  # 已支付
    FAILED = "failed"  # 支付失败
    REFUNDED = "refunded"  # 已退款


class PaymentPlan(str, enum.Enum):
    """付费计划"""
    MONTHLY = "monthly"  # 月付
    QUARTERLY = "quarterly"  # 季付
    YEARLY = "yearly"  # 年付
    LIFETIME = "lifetime"  # 终身


class Payment(Base):
    """支付记录表"""
    __tablename__ = "payments"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(String(50), unique=True, index=True)  # 订单号
    amount = Column(Float, nullable=False)  # 支付金额
    currency = Column(String(3), default="CNY")  # 货币
    
    # 支付信息
    status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING)
    plan = Column(Enum(PaymentPlan), nullable=False)
    payment_method = Column(String(50))  # 支付方式: wechat, alipay, etc.
    transaction_id = Column(String(100))  # 第三方交易ID
    
    # 有效期
    valid_days = Column(Integer)  # 有效天数
    valid_from = Column(DateTime)
    valid_until = Column(DateTime)
    
    # 外键关系
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 时间戳
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    paid_at = Column(DateTime, nullable=True)
    
    # 关系
    user = relationship("User", back_populates="payments")
