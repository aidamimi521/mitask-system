/**
 * 用户注册页面JavaScript
 * 处理用户注册表单的验证和提交
 */

// 注册表单提交处理
document.addEventListener('DOMContentLoaded', function() {
    const registerForm = document.getElementById('registerForm');
    const registerBtn = document.getElementById('registerBtn');
    
    if (!registerForm || !registerBtn) return;
    
    // 表单提交事件
    registerForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        
        // 获取表单数据
        const username = document.getElementById('username').value.trim();
        const email = document.getElementById('email').value.trim();
        const password = document.getElementById('password').value;
        const confirmPassword = document.getElementById('confirmPassword').value;
        const agreeTerms = document.getElementById('agreeTerms').checked;
        
        // 清除所有错误消息
        clearError('usernameError');
        clearError('emailError');
        clearError('passwordError');
        clearError('confirmPasswordError');
        clearError('termsError');
        
        // 验证表单数据
        let isValid = true;
        
        // 验证用户名
        const usernameError = validateUsername(username);
        if (usernameError) {
            showError('usernameError', usernameError);
            isValid = false;
        }
        
        // 验证邮箱
        const emailError = validateEmail(email);
        if (emailError) {
            showError('emailError', emailError);
            isValid = false;
        }
        
        // 验证密码
        const passwordError = validatePassword(password);
        if (passwordError) {
            showError('passwordError', passwordError);
            isValid = false;
        }
        
        // 验证确认密码
        const confirmPasswordError = validateConfirmPassword(password, confirmPassword);
        if (confirmPasswordError) {
            showError('confirmPasswordError', confirmPasswordError);
            isValid = false;
        }
        
        // 验证服务条款
        if (!agreeTerms) {
            showError('termsError', '请同意服务条款和隐私政策');
            isValid = false;
        }
        
        if (!isValid) {
            return;
        }
        
        // 显示加载状态
        const originalButtonText = showLoading(registerBtn);
        
        try {
            // 准备请求数据
            const requestData = {
                username: username,
                email: email,
                password: password,
                confirm_password: confirmPassword
            };
            
            // 发送注册请求
            const response = await fetch('/api/v1/auth/register', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(requestData)
            });
            
            const result = await response.json();
            
            if (response.ok && result.success) {
                // 注册成功
                showSuccessMessage();
                
                // 3秒后跳转到登录页面
                setTimeout(() => {
                    window.location.href = '/login.html';
                }, 3000);
            } else {
                // 注册失败，显示错误消息
                restoreButton(registerBtn, originalButtonText);
                
                if (result.errors) {
                    // 显示字段错误
                    if (result.errors.username) {
                        showError('usernameError', result.errors.username[0]);
                    }
                    if (result.errors.email) {
                        showError('emailError', result.errors.email[0]);
                    }
                    if (result.errors.password) {
                        showError('passwordError', result.errors.password[0]);
                    }
                } else {
                    // 显示通用错误
                    showError('usernameError', result.message || '注册失败，请稍后重试');
                }
            }
        } catch (error) {
            // 网络错误或其他异常
            restoreButton(registerBtn, originalButtonText);
            showError('usernameError', '网络错误，请检查网络连接后重试');
            console.error('注册请求失败:', error);
        }
    });
    
    // 实时验证用户名
    const usernameInput = document.getElementById('username');
    if (usernameInput) {
        usernameInput.addEventListener('blur', function() {
            const error = validateUsername(this.value.trim());
            if (error) {
                showError('usernameError', error);
            } else {
                clearError('usernameError');
            }
        });
    }
    
    // 实时验证邮箱
    const emailInput = document.getElementById('email');
    if (emailInput) {
        emailInput.addEventListener('blur', function() {
            const error = validateEmail(this.value.trim());
            if (error) {
                showError('emailError', error);
            } else {
                clearError('emailError');
            }
        });
    }
    
    // 实时验证密码
    const passwordInput = document.getElementById('password');
    if (passwordInput) {
        passwordInput.addEventListener('blur', function() {
            const error = validatePassword(this.value);
            if (error) {
                showError('passwordError', error);
            } else {
                clearError('passwordError');
            }
        });
    }
    
    // 实时验证确认密码
    const confirmPasswordInput = document.getElementById('confirmPassword');
    if (confirmPasswordInput) {
        confirmPasswordInput.addEventListener('blur', function() {
            const password = document.getElementById('password').value;
            const error = validateConfirmPassword(password, this.value);
            if (error) {
                showError('confirmPasswordError', error);
            } else {
                clearError('confirmPasswordError');
            }
        });
    }
});
