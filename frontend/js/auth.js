/**
 * 认证相关通用JavaScript函数
 * 用于用户注册和登录页面的通用功能
 */

// 密码显示/隐藏切换
function initPasswordToggle() {
    const toggleButtons = document.querySelectorAll('.toggle-password');
    
    toggleButtons.forEach(button => {
        button.addEventListener('click', function() {
            const input = this.parentElement.querySelector('input');
            const icon = this.querySelector('i');
            
            if (input.type === 'password') {
                input.type = 'text';
                icon.classList.remove('fa-eye');
                icon.classList.add('fa-eye-slash');
            } else {
                input.type = 'password';
                icon.classList.remove('fa-eye-slash');
                icon.classList.add('fa-eye');
            }
        });
    });
}

// 密码强度检查
function checkPasswordStrength(password) {
    let strength = 0;
    
    // 长度检查
    if (password.length >= 8) strength++;
    if (password.length >= 12) strength++;
    
    // 包含小写字母
    if (/[a-z]/.test(password)) strength++;
    
    // 包含大写字母
    if (/[A-Z]/.test(password)) strength++;
    
    // 包含数字
    if (/[0-9]/.test(password)) strength++;
    
    // 包含特殊字符
    if (/[^A-Za-z0-9]/.test(password)) strength++;
    
    return strength;
}

// 更新密码强度显示
function updatePasswordStrength(password, strengthBar, strengthText) {
    const strength = checkPasswordStrength(password);
    
    // 移除所有类
    strengthBar.classList.remove('weak', 'medium', 'strong');
    
    // 根据强度添加类
    if (strength <= 2) {
        strengthBar.classList.add('weak');
        strengthText.textContent = '弱';
        strengthText.style.color = '#ef4444';
    } else if (strength <= 4) {
        strengthBar.classList.add('medium');
        strengthText.textContent = '中';
        strengthText.style.color = '#f59e0b';
    } else {
        strengthBar.classList.add('strong');
        strengthText.textContent = '强';
        strengthText.style.color = '#10b981';
    }
}

// 显示错误消息
function showError(elementId, message) {
    const errorElement = document.getElementById(elementId);
    if (errorElement) {
        errorElement.textContent = message;
        errorElement.style.display = 'block';
        
        // 添加错误类到输入框
        const inputElement = document.getElementById(elementId.replace('Error', ''));
        if (inputElement) {
            inputElement.classList.add('error');
        }
    }
}

// 清除错误消息
function clearError(elementId) {
    const errorElement = document.getElementById(elementId);
    if (errorElement) {
        errorElement.textContent = '';
        errorElement.style.display = 'none';
        
        // 移除错误类从输入框
        const inputElement = document.getElementById(elementId.replace('Error', ''));
        if (inputElement) {
            inputElement.classList.remove('error');
        }
    }
}

// 验证用户名
function validateUsername(username) {
    if (!username) {
        return '用户名不能为空';
    }
    
    if (username.length < 3 || username.length > 20) {
        return '用户名长度必须在3-20个字符之间';
    }
    
    if (!/^[a-zA-Z0-9_]+$/.test(username)) {
        return '用户名只能包含字母、数字和下划线';
    }
    
    return '';
}

// 验证邮箱
function validateEmail(email) {
    if (!email) {
        return '邮箱不能为空';
    }
    
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email)) {
        return '请输入有效的邮箱地址';
    }
    
    return '';
}

// 验证密码
function validatePassword(password) {
    if (!password) {
        return '密码不能为空';
    }
    
    if (password.length < 8) {
        return '密码长度至少8个字符';
    }
    
    // 检查是否包含字母和数字
    if (!/[a-zA-Z]/.test(password) || !/[0-9]/.test(password)) {
        return '密码必须包含字母和数字';
    }
    
    return '';
}

// 验证确认密码
function validateConfirmPassword(password, confirmPassword) {
    if (!confirmPassword) {
        return '请确认密码';
    }
    
    if (password !== confirmPassword) {
        return '两次输入的密码不一致';
    }
    
    return '';
}

// 显示加载状态
function showLoading(button) {
    const originalText = button.innerHTML;
    button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> 处理中...';
    button.disabled = true;
    return originalText;
}

// 恢复按钮状态
function restoreButton(button, originalText) {
    button.innerHTML = originalText;
    button.disabled = false;
}

// 显示成功消息
function showSuccessMessage() {
    const form = document.getElementById('registerForm');
    const successMessage = document.getElementById('successMessage');
    
    if (form && successMessage) {
        form.style.display = 'none';
        successMessage.style.display = 'block';
    }
}

// 页面加载完成后初始化
document.addEventListener('DOMContentLoaded', function() {
    initPasswordToggle();
    
    // 密码强度实时检查
    const passwordInput = document.getElementById('password');
    const strengthBar = document.getElementById('strengthBar');
    const strengthText = document.getElementById('strengthText');
    
    if (passwordInput && strengthBar && strengthText) {
        passwordInput.addEventListener('input', function() {
            updatePasswordStrength(this.value, strengthBar, strengthText);
        });
    }
});
