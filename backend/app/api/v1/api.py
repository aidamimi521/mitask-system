#!/usr/bin/env python3
"""
API路由配置
"""

from fastapi import APIRouter

from app.api.v1.endpoints import auth, users, tasks, recipients, payments, admin

api_router = APIRouter()

# 认证相关
api_router.include_router(auth.router, prefix="/auth", tags=["认证"])

# 用户相关
api_router.include_router(users.router, prefix="/users", tags=["用户"])

# 任务相关
api_router.include_router(tasks.router, prefix="/tasks", tags=["任务"])

# 接收人相关
api_router.include_router(recipients.router, prefix="/recipients", tags=["接收人"])

# 支付相关
api_router.include_router(payments.router, prefix="/payments", tags=["支付"])

# 管理员相关
api_router.include_router(admin.router, prefix="/admin", tags=["管理员"])
