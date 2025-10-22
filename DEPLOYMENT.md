# 🚀 生产环境部署指南

## 📋 部署前检查清单

### 1. 环境准备

- [ ] Python 3.8+ 已安装
- [ ] 虚拟环境已创建
- [ ] 所有依赖已安装
- [ ] 防火墙规则已配置
- [ ] 域名已解析（如果需要）

### 2. 配置优化

- [ ] `.env` 文件已配置
- [ ] Worker 数量已优化
- [ ] 超时时间已调整
- [ ] 日志路径已设置

### 3. 安全加固

- [ ] API Key 存储机制已验证
- [ ] CORS 策略已配置
- [ ] HTTPS 已启用
- [ ] 敏感信息已移除

## 🔧 部署方式

### 方式一：直接部署（推荐用于小规模）

#### 步骤 1: 配置环境变量

编辑 `.env` 文件：

```env
HOST=0.0.0.0
PORT=8000
WORKERS=4  # CPU 核心数 * 2 + 1
API_BASE_URL=https://api.apiyi.com/v1/chat/completions
REQUEST_TIMEOUT=600
```

#### 步骤 2: 启动服务

Linux/Mac:
```bash
./start.sh prod
```

Windows（使用开发模式，因为 Gunicorn 不支持 Windows）:
```bash
start.bat
```

#### 步骤 3: 配置进程守护（Linux）

使用 systemd 创建服务：

```bash
sudo nano /etc/systemd/system/sora2-video.service
```

内容：

```ini
[Unit]
Description=Sora2 Video Generator
After=network.target

[Service]
Type=notify
User=your-username
WorkingDirectory=/path/to/easy-api
Environment="PATH=/path/to/easy-api/venv/bin"
ExecStart=/path/to/easy-api/venv/bin/gunicorn -c gunicorn_config.py app.main:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

启动服务：

```bash
sudo systemctl daemon-reload
sudo systemctl enable sora2-video
sudo systemctl start sora2-video
sudo systemctl status sora2-video
```

### 方式二：使用 Docker（推荐用于生产环境）

#### Dockerfile

创建 `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用
COPY app/ ./app/
COPY static/ ./static/
COPY gunicorn_config.py .
COPY .env .

# 暴露端口
EXPOSE 8000

# 启动应用
CMD ["gunicorn", "-c", "gunicorn_config.py", "app.main:app"]
```

#### docker-compose.yml

```yaml
version: '3.8'

services:
  sora2-video:
    build: .
    ports:
      - "8000:8000"
    environment:
      - HOST=0.0.0.0
      - PORT=8000
      - WORKERS=4
    restart: always
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

构建和运行：

```bash
docker-compose up -d
```

### 方式三：使用 Nginx 反向代理

#### Nginx 配置

创建 `/etc/nginx/sites-available/sora2-video`:

```nginx
upstream sora2_backend {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name your-domain.com;

    # 重定向到 HTTPS（可选）
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    # SSL 证书配置
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;

    # 日志
    access_log /var/log/nginx/sora2-video-access.log;
    error_log /var/log/nginx/sora2-video-error.log;

    # 静态文件
    location /static/ {
        alias /path/to/easy-api/static/;
        expires 30d;
    }

    # API 代理
    location / {
        proxy_pass http://sora2_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # SSE 必需配置
        proxy_buffering off;
        proxy_cache off;
        proxy_read_timeout 600s;
        proxy_connect_timeout 600s;
        proxy_send_timeout 600s;

        # WebSocket 支持（如果需要）
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }

    # 限流（可选）
    limit_req_zone $binary_remote_addr zone=video_gen:10m rate=5r/m;

    location /api/generate {
        limit_req zone=video_gen burst=2;
        proxy_pass http://sora2_backend;
        # ... 其他配置同上
    }
}
```

启用配置：

```bash
sudo ln -s /etc/nginx/sites-available/sora2-video /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

## 📊 性能优化

### 1. Worker 数量调优

```python
# gunicorn_config.py
import multiprocessing

# 公式：(2 * CPU 核心数) + 1
workers = multiprocessing.cpu_count() * 2 + 1

# 或根据内存调整
# 每个 worker 约占用 50-100MB
# 假设有 4GB 可用内存：
# workers = 4096MB / 100MB = ~40 workers
```

### 2. 连接池优化

```python
# app/main.py
import httpx

# 创建全局连接池
http_client = httpx.AsyncClient(
    timeout=settings.request_timeout,
    limits=httpx.Limits(
        max_keepalive_connections=20,
        max_connections=100
    )
)
```

### 3. 缓存策略

添加 Redis 缓存（可选）:

```bash
pip install redis
```

```python
# app/cache.py
import redis
import json

cache = redis.Redis(host='localhost', port=6379, db=0)

def cache_video(prompt, video_url, ttl=86400):
    """缓存视频链接 24 小时"""
    key = f"video:{hash(prompt)}"
    cache.setex(key, ttl, video_url)

def get_cached_video(prompt):
    """获取缓存的视频"""
    key = f"video:{hash(prompt)}"
    return cache.get(key)
```

## 🔐 安全最佳实践

### 1. 限流

使用 Nginx 限流：

```nginx
limit_req_zone $binary_remote_addr zone=api_limit:10m rate=10r/m;

location /api/ {
    limit_req zone=api_limit burst=5;
}
```

### 2. CORS 配置

生产环境严格配置 CORS：

```python
# app/main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-domain.com"],  # 仅允许特定域名
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

### 3. 环境变量保护

确保 `.env` 不被提交：

```bash
# .gitignore
.env
*.env
```

### 4. API Key 验证（可选）

添加服务端 API Key 验证：

```python
# app/middleware.py
from fastapi import Request, HTTPException

async def verify_service_key(request: Request, call_next):
    """验证服务访问密钥"""
    service_key = request.headers.get("X-Service-Key")
    if not service_key or service_key != settings.service_key:
        raise HTTPException(status_code=403, detail="Invalid service key")
    return await call_next(request)
```

## 📈 监控和日志

### 1. 日志配置

```python
# app/main.py
import logging
from logging.handlers import RotatingFileHandler

# 配置文件日志
handler = RotatingFileHandler(
    'logs/app.log',
    maxBytes=10*1024*1024,  # 10MB
    backupCount=5
)
handler.setFormatter(logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
))
logger.addHandler(handler)
```

### 2. 健康检查

```python
# app/main.py
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "Sora2 Video Generation",
        "timestamp": datetime.now().isoformat()
    }
```

### 3. 监控指标（可选）

使用 Prometheus:

```bash
pip install prometheus-fastapi-instrumentator
```

```python
# app/main.py
from prometheus_fastapi_instrumentator import Instrumentator

Instrumentator().instrument(app).expose(app)
```

## 🔄 更新和维护

### 更新应用

```bash
# 拉取最新代码
git pull

# 激活虚拟环境
source venv/bin/activate

# 更新依赖
pip install -r requirements.txt --upgrade

# 重启服务
sudo systemctl restart sora2-video
```

### 备份策略

```bash
# 备份脚本
#!/bin/bash
BACKUP_DIR="/backup/sora2-video"
DATE=$(date +%Y%m%d_%H%M%S)

# 备份代码
tar -czf $BACKUP_DIR/code_$DATE.tar.gz /path/to/easy-api

# 备份配置
cp /path/to/easy-api/.env $BACKUP_DIR/env_$DATE.backup
```

## 📞 故障处理

### 服务无法启动

```bash
# 查看日志
sudo journalctl -u sora2-video -n 50

# 检查端口占用
sudo netstat -tlnp | grep 8000

# 测试配置
gunicorn --check-config -c gunicorn_config.py app.main:app
```

### 性能问题

```bash
# 查看资源使用
htop

# 查看连接数
netstat -an | grep 8000 | wc -l

# 分析慢查询
tail -f /var/log/nginx/sora2-video-access.log
```

## 📋 部署后检查

- [ ] 应用正常启动
- [ ] 健康检查通过：`curl http://localhost:8000/health`
- [ ] 前端页面可访问
- [ ] API 接口正常响应
- [ ] SSL 证书有效
- [ ] 日志正常记录
- [ ] 监控指标正常
- [ ] 备份脚本已配置

---

**祝部署顺利！🎉**
