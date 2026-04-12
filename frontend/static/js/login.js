// MI-TASK MT-002 用户登录功能
// 执行时间: 2026-04-12 22:38
// 开发者: 蜜幂 (Mimi)

// 1. 登录表单提交处理
document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');
    const loginBtn = document.getElementById('loginBtn');
    const loginSuccess = document.getElementById('loginSuccess');
    const registerSuccess = document.getElementById('registerSuccess');
    
    if (!loginForm) {
        console.error('登录表单未找到');
        return;
    }
    
    // 检查URL参数，显示注册成功提示
    const urlParams = new URLSearchParams(window.location.search);
    if (urlParams.get('registered') === 'true') {
        if (registerSuccess) {
            registerSuccess.style.display = 'block';
            // 5秒后自动隐藏
            setTimeout(() => {
                registerSuccess.style.display = 'none';
            }, 5000);
        }
    }
    
    // 表单提交处理
    loginForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        
        // 禁用提交按钮，防止重复提交
        loginBtn.disabled = true;
        loginBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> 登录中...';
        
        // 获取表单数据
        const formData = {
            username: document.getElementById('username').value.trim(),
            password: document.getElementById('password').value,
            rememberMe: document.getElementById('rememberMe').checked
        };
        
        // 客户端验证
        const validationErrors = validateLoginData(formData);
        
        if (validationErrors.length > 0) {
            // 显示错误信息
            showLoginErrors(validationErrors);
            loginBtn.disabled = false;
            loginBtn.innerHTML = '<i class="fas fa-sign-in-alt"></i> 登录';
            return;
        }
        
        // 清除之前的错误信息
        clearLoginErrors();
        
        try {
            // 发送登录请求到后端API
            const response = await fetch('/api/v1/auth/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    username: formData.username,
                    password: formData.password
                })
            });
            
            const result = await response.json();
            
            if (response.ok) {
                // 登录成功
                handleLoginSuccess(result, formData.rememberMe);
                
            } else {
                // 登录失败
                showLoginApiError(result.error || '登录失败，请检查用户名和密码');
                loginBtn.disabled = false;
                loginBtn.innerHTML = '<i class="fas fa-sign-in-alt"></i> 登录';
            }
            
        } catch (error) {
            // 网络错误
            showLoginApiError('网络错误，请检查连接后重试');
            console.error('登录请求失败:', error);
            loginBtn.disabled = false;
            loginBtn.innerHTML = '<i class="fas fa-sign-in-alt"></i> 登录';
        }
    });
    
    // 密码显示/隐藏切换
    const togglePassword = document.getElementById('togglePassword');
    const passwordInput = document.getElementById('password');
    
    if (togglePassword && passwordInput) {
        togglePassword.addEventListener('click', function() {
            const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            passwordInput.setAttribute('type', type);
            this.querySelector('i').classList.toggle('fa-eye');
            this.querySelector('i').classList.toggle('fa-eye-slash');
        });
    }
    
    // 自动填充记住的用户名
    const savedUsername = localStorage.getItem('mitask_username');
    if (savedUsername && document.getElementById('username')) {
        document.getElementById('username').value = savedUsername;
        document.getElementById('rememberMe').checked = true;
    }
});

// 2. 登录数据验证
function validateLoginData(data) {
    const errors = [];
    
    // 用户名/邮箱验证
    if (!data.username) {
        errors.push({ field: 'username', message: '用户名或邮箱不能为空' });
    }
    
    // 密码验证
    if (!data.password) {
        errors.push({ field: 'password', message: '密码不能为空' });
    }
    
    return errors;
}

// 3. 显示登录错误
function showLoginErrors(errors) {
    // 先清除所有错误
    clearLoginErrors();
    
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

// 4. 清除登录错误
function clearLoginErrors() {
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

// 5. 显示登录API错误
function showLoginApiError(message) {
    // 创建错误提示
    const errorDiv = document.createElement('div');
    errorDiv.className = 'api-error-message';
    errorDiv.innerHTML = `
        <i class="fas fa-exclamation-circle"></i>
        <span>${message}</span>
    `;
    
    // 添加到表单顶部
    const form = document.getElementById('loginForm');
    if (form) {
        // 移除之前的错误提示
        const existingError = form.querySelector('.api-error-message');
        if (existingError) {
            existingError.remove();
        }
        
        form.insertBefore(errorDiv, form.firstChild);
        
        // 5秒后自动移除
        setTimeout(() => {
            if (errorDiv.parentNode) {
                errorDiv.parentNode.removeChild(errorDiv);
            }
        }, 5000);
    }
}

// 6. 处理登录成功
function handleLoginSuccess(result, rememberMe) {
    const loginForm = document.getElementById('loginForm');
    const loginSuccess = document.getElementById('loginSuccess');
    
    if (!loginForm || !loginSuccess) return;
    
    // 保存用户令牌
    if (result.token) {
        localStorage.setItem('mitask_token', result.token);
        localStorage.setItem('mitask_user', JSON.stringify(result.user));
        
        // 如果勾选了记住我，保存用户名
        if (rememberMe) {
            localStorage.setItem('mitask_username', result.user.username);
        } else {
            localStorage.removeItem('mitask_username');
        }
    }
    
    // 显示成功消息，隐藏表单
    loginSuccess.style.display = 'block';
    loginForm.style.display = 'none';
    
    // 显示倒计时
    let countdown = 3;
    const countdownElement = document.createElement('div');
    countdownElement.className = 'countdown';
    countdownElement.style.textAlign = 'center';
    countdownElement.style.marginTop = '20px';
    countdownElement.style.fontSize = '18px';
    countdownElement.style.color = '#667eea';
    countdownElement.innerHTML = `页面将在 <span id="countdownNumber">3</span> 秒后跳转...`;
    
    loginSuccess.appendChild(countdownElement);
    
    // 倒计时跳转
    const countdownInterval = setInterval(() => {
        countdown--;
        const countdownNumber = document.getElementById('countdownNumber');
        if (countdownNumber) {
            countdownNumber.textContent = countdown;
        }
        
        if (countdown <= 0) {
            clearInterval(countdownInterval);
            // 跳转到任务管理页面
            window.location.href = '/tasks.html';
        }
    }, 1000);
}

// 7. 检查登录状态
function checkLoginStatus() {
    const token = localStorage.getItem('mitask_token');
    const user = localStorage.getItem('mitask_user');
    
    if (token && user) {
        // 验证令牌有效性
        try {
            const userData = JSON.parse(user);
            const tokenExpiry = userData.expiry || 0;
            const currentTime = Math.floor(Date.now() / 1000);
            
            if (tokenExpiry > currentTime) {
                // 令牌有效，自动跳转到任务页面
                window.location.href = '/tasks.html';
                return true;
            } else {
                // 令牌过期，清除
                localStorage.removeItem('mitask_token');
                localStorage.removeItem('mitask_user');
            }
        } catch (error) {
            console.error('解析用户数据失败:', error);
            localStorage.removeItem('mitask_token');
            localStorage.removeItem('mitask_user');
        }
    }
    
    return false;
}

// 8. 页面加载时检查登录状态
window.addEventListener('load', function() {
    // 如果是登录页面，检查是否已登录
    if (window.location.pathname.includes('login.html')) {
        if (checkLoginStatus()) {
            // 已登录，跳转到任务页面
            window.location.href = '/tasks.html';
        }
    }
});

// 9. 登出功能
function logout() {
    localStorage.removeItem('mitask_token');
    localStorage.removeItem('mitask_user');
    localStorage.removeItem('mitask_username');
    window.location.href = '/login.html';
}

// 10. 获取当前用户信息
function getCurrentUser() {
    const userStr = localStorage.getItem('mitask_user');
    if (userStr) {
        try {
            return JSON.parse(userStr);
        } catch (error) {
            console.error('解析用户信息失败:', error);
            return null;
        }
    }
    return null;
}

// 11. 获取认证令牌
function getAuthToken() {
    return localStorage.getItem('mitask_token');
}

// 12. 检查是否已登录
function isLoggedIn() {
    return !!getAuthToken() && !!getCurrentUser();
}