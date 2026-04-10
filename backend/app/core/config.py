#!/usr/bin/env python3
"""
蜜务通(MiTask)系统配置
"""

import os
from typing import List, Optional
from pydantic import BaseSettings, AnyHttpUrl


class Settings(BaseSettings):
    """系统配置"""
    
    # 应用配置
    APP_NAME: str = "蜜务通"
    APP_VERSION: str = "1.0.0"
    APP_DESCRIPTION: str = "家庭任务管理系统"
    API_V1_STR: str = "/api/v1"
    
    # 服务器配置
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []
    
    # 数据库配置
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/mitask")
    
    # Redis配置
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # JWT配置
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7天
    
    # 短信配置
    SMS_PROVIDER: str = "aliyun"  # aliyun, tencent, etc.
    SMS_APP_KEY: str = os.getenv("SMS_APP_KEY", "")
    SMS_APP_SECRET: str = os.getenv("SMS_APP_SECRET", "")
    SMS_SIGN_NAME: str = "蜜务通"
    SMS_TEMPLATE_CODE: str = os.getenv("SMS_TEMPLATE_CODE", "")
    
    # 任务配置
    FREE_USER_MAX_TASKS: int = 20  # 免费用户最大任务数
    FREE_USER_VALID_DAYS: int = 365  # 免费用户有效期(天)
    TASK_PRIORITY_LEVELS: List[str] = ["紧急", "高", "中", "低"]
    RECIPIENT_TYPES: List[str] = ["儿子", "女儿", "孙子", "孙女", "其他"]
    
    # 文件存储
    UPLOAD_DIR: str = "/var/www/mitask/uploads"
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    
    # 定时任务
    TASK_REMINDER_CRON: str = "0 9,18 * * *"  # 每天9点和18点提醒
    TASK_EXPIRE_CHECK_CRON: str = "0 0 * * *"  # 每天0点检查过期
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
