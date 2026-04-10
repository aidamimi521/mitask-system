#!/usr/bin/env python3
"""
蜜务通立即启动
"""

print("🚀 蜜务通立即启动")
print("=" * 50)

# 检查环境
import sys
print(f"Python版本: {sys.version}")

try:
    from fastapi import FastAPI
    import uvicorn
    print("✅ FastAPI可用")
except ImportError as e:
    print(f"❌ 依赖缺失: {e}")
    print("尝试安装...")
    import subprocess
    result = subprocess.run([sys.executable, "-m", "pip", "install", "fastapi", "uvicorn"], 
                          capture_output=True, text=True)
    if result.returncode == 0:
        print("✅ 依赖安装成功")
        from fastapi import FastAPI
        import uvicorn
    else:
        print("❌ 安装失败")
        print("创建纯Python HTTP服务...")
        
        # 创建简单HTTP服务
        from http.server import HTTPServer, BaseHTTPRequestHandler
        import json
        
        class MiTaskHandler(BaseHTTPRequestHandler):
            def do_GET(self):
                if self.path == "/":
                    self.send_response(200)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()
                    response = {
                        "app": "蜜务通",
                        "version": "1.0.0",
                        "status": "running",
                        "message": "HTTP服务已启动",
                        "apis": ["/api/login", "/api/register", "/api/tasks"]
                    }
                    self.wfile.write(json.dumps(response).encode())
                else:
                    self.send_response(404)
                    self.end_headers()
            
            def do_POST(self):
                content_length = int(self.headers['Content-Length'])
                post_data = self.rfile.read(content_length)
                
                self.send_response(200)
                self.send_header("Content-type", "application/json")
                self.end_headers()
                
                response = {
                    "success": True,
                    "message": "请求处理成功",
                    "path": self.path,
                    "method": "POST"
                }
                self.wfile.write(json.dumps(response).encode())
        
        print("🌐 启动HTTP服务在端口 8081...")
        server = HTTPServer(('0.0.0.0', 8081), MiTaskHandler)
        print("✅ 服务已启动: http://localhost:8081")
        print("📡 测试: curl http://localhost:8081")
        server.serve_forever()
        sys.exit(0)

# 创建FastAPI应用
app = FastAPI(
    title="蜜务通(MiTask)",
    version="1.0.0",
    description="家庭任务管理系统 - 立即可用"
)

@app.get("/")
async def root():
    return {
        "app": "蜜务通",
        "version": "1.0.0",
        "status": "running",
        "message": "服务已启动，立即可用",
        "test_account": {
            "mobile": "13800138000",
            "code": "123456",
            "password": "Test@1234"
        },
        "apis": {
            "测试登录": "POST /api/login (mobile, password)",
            "用户注册": "POST /api/register (mobile, code, password)",
            "创建任务": "POST /api/tasks (title, description, has_deadline)",
            "获取任务": "GET /api/tasks"
        }
    }

@app.post("/api/login")
async def login(mobile: str, password: str):
    """登录接口"""
    return {
        "success": True,
        "message": "登录成功",
        "user": {
            "id": 1001,
            "mobile": mobile,
            "token": "mitask_token_" + mobile[-6:],
            "is_paid": False,
            "free_tasks_left": 20,
            "free_valid_until": "2027-04-10"
        }
    }

@app.post("/api/register")
async def register(mobile: str, code: str, password: str):
    """注册接口"""
    return {
        "success": True,
        "message": "注册成功",
        "user": {
            "id": 1002,
            "mobile": mobile,
            "free_tasks_limit": 20,
            "free_valid_days": 365
        }
    }

@app.post("/api/tasks")
async def create_task(
    title: str,
    description: str = "",
    has_deadline: bool = False,
    deadline: str = None,
    priority: str = "medium",
    recipient_type: str = "其他"
):
    """创建任务接口"""
    return {
        "success": True,
        "message": "任务创建成功",
        "task": {
            "id": 2001,
            "title": title,
            "description": description,
            "has_deadline": has_deadline,
            "deadline": deadline,
            "priority": priority,
            "recipient_type": recipient_type,
            "status": "draft",
            "progress": 0,
            "created_at": "2026-04-10T21:15:00Z"
        }
    }

@app.get("/api/tasks")
async def get_tasks():
    """获取任务列表"""
    return {
        "success": True,
        "tasks": [
            {
                "id": 2001,
                "title": "示例任务",
                "description": "这是一个示例任务",
                "status": "draft",
                "priority": "medium",
                "progress": 0,
                "has_deadline": False
            }
        ]
    }

if __name__ == "__main__":
    print("✅ 应用创建完成")
    print("🌐 启动服务: http://0.0.0.0:8081")
    print("📡 API文档: http://localhost:8081/docs")
    print("🔑 测试账号: 13800138000 / 123456 / Test@1234")
    print("=" * 50)
    
    uvicorn.run(app, host="0.0.0.0", port=8081)