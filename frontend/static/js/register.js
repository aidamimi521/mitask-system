// MI-TASK MT-001 用户注册功能改进
// 完善注册跳转逻辑和错误反馈
// 执行时间: 2026-04-12 22:30

// 1. 注册表单提交处理
document.addEventListener('DOMContentLoaded', function() {
    const registerForm = document.getElementById('registerForm');
    const registerBtn = document.getElementById('registerBtn');
    const successMessage = document.getElementById('successMessage');
    
    if (!registerForm) {
        console.error('注册表单未找到');
        return;
    }
    
    // 表单提交处理
    registerForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        
        // 禁用提交按钮，防止重复提交
        registerBtn.disabled = true;
        registerBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> 注册中...';
        
        // 验证表单数据
        const formData = {
            username: document.getElementById('username').value.trim(),
            email: document.getElementById('email').value.trim(),
            password: document.getElementById('password').value,
            confirmPassword: document.getElementById('confirmPassword').value,
            agreeTerms: document.getElementById('agreeTerms').checked
        };
        
        // 客户端验证
        const validationErrors = validateFormData(formData);
        
        if (validationErrors.length > 0) {
            // 显示错误信息
            showValidationErrors(validationErrors);
            registerBtn.disabled = false;
            registerBtn.innerHTML = '<i class="fas fa-user-plus"></i> 注册账号';
            return;
        }
        
        // 清除之前的错误信息
        clearValidationErrors();
        
        try {
            // 发送注册请求到后端API
            const response = await fetch('/api/v1/auth/register', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    username: formData.username,
                    email: formData.email,
                    password: formData.password
                })
            });
            
            const result = await response.json();
            
            if (response.ok) {
                // 注册成功
                showSuccessMessage(result.message || '注册成功！');
                
                // 3秒后跳转到登录页面
                setTimeout(() => {
                    window.location.href = '/login.html?registered=true';
                }, 3000);
                
            } else {
                // 注册失败
                showApiError(result.error || '注册失败，请稍后重试');
                registerBtn.disabled = false;
                registerBtn.innerHTML = '<i class="fas fa-user-plus"></i> 注册账号';
            }
            
        } catch (error) {
            // 网络错误
            showApiError('网络错误，请检查连接后重试');
            console.error('注册请求失败:', error);
            registerBtn.disabled = false;
            registerBtn.innerHTML = '<i class="fas fa-user-plus"></i> 注册账号';
        }
    });
    
    // 密码显示/隐藏切换
    const togglePassword = document.getElementById('togglePassword');
    const toggleConfirmPassword = document.getElementById('toggleConfirmPassword');
    const passwordInput = document.getElementById('password');
    const confirmPasswordInput = document.getElementById('confirmPassword');
    
    if (togglePassword && passwordInput) {
        togglePassword.addEventListener('click', function() {
            const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            passwordInput.setAttribute('type', type);
            this.querySelector('i').classList.toggle('fa-eye');
            this.querySelector('i').classList.toggle('fa-eye-slash');
        });
    }
    
    if (toggleConfirmPassword && confirmPasswordInput) {
        toggleConfirmPassword.addEventListener('click', function() {
            const type = confirmPasswordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            confirmPasswordInput.setAttribute('type', type);
            this.querySelector('i').classList.toggle('fa-eye');
            this.querySelector('i').classList.toggle('fa-eye-slash');
        });
    }
    
    // 实时密码强度检查
    if (passwordInput) {
        passwordInput.addEventListener('input', function() {
            checkPasswordStrength(this.value);
        });
    }
    
    // 实时密码匹配检查
    if (passwordInput && confirmPasswordInput) {
        confirmPasswordInput.addEventListener('input', function() {
            checkPasswordMatch(passwordInput.value, this.value);
        });
    }
});

// 2. 表单数据验证
function validateFormData(data) {
    const errors = [];
    
    // 用户名验证
    if (!data.username) {
        errors.push({ field: 'username', message: '用户名不能为空' });
    } else if (data.username.length < 3 || data.username.length > 20) {
        errors.push({ field: 'username', message: '用户名长度必须在3-20个字符之间' });
    } else if (!/^[a-zA-Z0-9_]+$/.test(data.username)) {
        errors.push({ field: 'username', message: '用户名只能包含字母、数字和下划线' });
    }
    
    // 邮箱验证
    if (!data.email) {
        errors.push({ field: 'email', message: '邮箱不能为空' });
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) {
        errors.push({ field: 'email', message: '请输入有效的邮箱地址' });
    }
    
    // 密码验证
    if (!data.password) {
        errors.push({ field: 'password', message: '密码不能为空' });
    } else if (data.password.length < 8) {
        errors.push({ field: 'password', message: '密码长度至少8个字符' });
    }
    
    // 确认密码验证
    if (!data.confirmPassword) {
        errors.push({ field: 'confirmPassword', message: '请确认密码' });
    } else if (data.password !== data.confirmPassword) {
        errors.push({ field: 'confirmPassword', message: '两次输入的密码不一致' });
    }
    
    // 条款同意验证
    if (!data.agreeTerms) {
        errors.push({ field: 'terms', message: '请同意服务条款和隐私政策' });
    }
    
    return errors;
}

// 3. 显示验证错误
function showValidationErrors(errors) {
    // 先清除所有错误
    clearValidationErrors();
    
    errors.forEach(error => {
        const errorElement = document.getElementById(error.field + 'Error');
        if (errorElement) {
            errorElement.textContent = error.message;
            errorElement.style.display = 'block';
            
            // 高亮对应的输入框
            const inputElement = document.getElementById(error.field);
            if (inputElement) {
                inputElement.classList.add('error');
            }
        }
    });
}

// 4. 清除验证错误
function clearValidationErrors() {
    const errorElements = document.querySelectorAll('.error-message');
    errorElements.forEach(element => {
        element.textContent = '';
        element.style.display = 'none';
    });
    
    const inputElements = document.querySelectorAll('input');
    inputElements.forEach(input => {
        input.classList.remove('error');
    });
}

// 5. 显示API错误
function showApiError(message) {
    // 创建错误提示
    const errorDiv = document.createElement('div');
    errorDiv.className = 'api-error-message';
    errorDiv.innerHTML = `
        <i class="fas fa-exclamation-circle"></i>
        <span>${message}</span>
    `;
    
    // 添加到表单顶部
    const form = document.getElementById('registerForm');
    if (form) {
        form.insertBefore(errorDiv, form.firstChild);
        
        // 5秒后自动移除
        setTimeout(() => {
            if (errorDiv.parentNode) {
                errorDiv.parentNode.removeChild(errorDiv);
            }
        }, 5000);
    }
}

// 6. 显示成功消息
function showSuccessMessage(message) {
    const successMessage = document.getElementById('successMessage');
    const registerForm = document.getElementById('registerForm');
    
    if (successMessage && registerForm) {
        // 更新成功消息
        const messageElement = successMessage.querySelector('.success-text');
        if (messageElement) {
            messageElement.textContent = message;
        }
        
        // 显示成功消息，隐藏表单
        successMessage.style.display = 'block';
        registerForm.style.display = 'none';
        
        // 显示倒计时
        let countdown = 3;
        const countdownElement = successMessage.querySelector('.countdown');
        if (countdownElement) {
            const countdownInterval = setInterval(() => {
                countdownElement.textContent = countdown;
                countdown--;
                
                if (countdown < 0) {
                    clearInterval(countdownInterval);
                }
            }, 1000);
        }
    }
}

// 7. 密码强度检查
function checkPasswordStrength(password) {
    const strengthBar = document.getElementById('strengthBar');
    const strengthText = document.getElementById('strengthText');
    
    if (!strengthBar || !strengthText) return;
    
    let strength = 0;
    let text = '密码强度';
    let color = '#ddd';
    
    // 长度检查
    if (password.length >= 8) strength++;
    if (password.length >= 12) strength++;
    
    // 复杂度检查
    if (/[a-z]/.test(password)) strength++;
    if (/[A-Z]/.test(password)) strength++;
    if (/[0-9]/.test(password)) strength++;
    if (/[^a-zA-Z0-9]/.test(password)) strength++;
    
    // 根据强度设置样式
    switch (strength) {
        case 0:
        case 1:
            text = '非常弱';
            color = '#ff4757';
            break;
        case 2:
        case 3:
            text = '弱';
            color = '#ffa502';
            break;
        case 4:
            text = '中等';
            color = '#2ed573';
            break;
        case 5:
        case 6:
            text = '强';
            color = '#1e90ff';
            break;
    }
    
    strengthBar.style.width = `${(strength / 6) * 100}%`;
    strengthBar.style.backgroundColor = color;
    strengthText.textContent = text;
    strengthText.style.color = color;
}

// 8. 密码匹配检查
function checkPasswordMatch(password, confirmPassword) {
    const errorElement = document.getElementById('confirmPasswordError');
    const confirmInput = document.getElementById('confirmPassword');
    
    if (!errorElement || !confirmInput) return;
    
    if (confirmPassword && password !== confirmPassword) {
        errorElement.textContent = '两次输入的密码不一致';
        errorElement.style.display = 'block';
        confirmInput.classList.add('error');
    } else {
        errorElement.textContent = '';
        errorElement.style.display = 'none';
        confirmInput.classList.remove('error');
    }
}