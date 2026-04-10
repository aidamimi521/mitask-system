#!/usr/bin/env python3
"""
日志配置
"""

import logging
from logging.handlers import RotatingFileHandler
import os

# 创建日志目录
log_dir = "logs"
os.makedirs(log_dir, exist_ok=True)

# 配置日志格式
log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
date_format = "%Y-%m-%d %H:%M:%S"

# 创建根日志记录器
logger = logging.getLogger("mitask")
logger.setLevel(logging.INFO)

# 控制台处理器
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_formatter = logging.Formatter(log_format, date_format)
console_handler.setFormatter(console_formatter)

# 文件处理器
file_handler = RotatingFileHandler(
    os.path.join(log_dir, "mitask.log"),
    maxBytes=10 * 1024 * 1024,  # 10MB
    backupCount=5
)
file_handler.setLevel(logging.INFO)
file_formatter = logging.Formatter(log_format, date_format)
file_handler.setFormatter(file_formatter)

# 添加处理器
logger.addHandler(console_handler)
logger.addHandler(file_handler)

# 设置SQLAlchemy日志级别
logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)
