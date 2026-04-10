#!/usr/bin/env python3
"""
短信服务
"""

import random
import time
from typing import Optional

from app.core.config import settings
from app.core.logging_config import logger


def send_verification_code(mobile: str, code: str) -> bool:
    """
    发送验证码短信
    Args:
        mobile: 手机号
        code: 验证码
    Returns:
        是否发送成功
    """
    try:
        # 这里应该集成实际的短信服务商API
        # 例如阿里云、腾讯云短信服务
        
        logger.info(f"发送验证码: {mobile} -> {code}")
        
        # 模拟发送延迟
        time.sleep(0.5)
        
        # 模拟发送成功
        return True
        
    except Exception as e:
        logger.error(f"发送验证码失败: {mobile}, 错误: {e}")
        return False


def generate_verification_code(length: int = 6) -> str:
    """生成验证码"""
    return ''.join(random.choices('0123456789', k=length))


def check_rate_limit(mobile: str) -> bool:
    """检查发送频率限制"""
    # 这里应该实现Redis频率限制
    # 例如：1分钟内最多发送1次，1天内最多发送10次
    return True
