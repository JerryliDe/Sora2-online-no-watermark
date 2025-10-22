"""Gunicorn 生产环境配置"""
import multiprocessing
import os

# 服务器绑定地址
bind = f"{os.getenv('HOST', '0.0.0.0')}:{os.getenv('PORT', '8000')}"

# Worker 进程数（CPU 核心数 * 2 + 1）
workers = int(os.getenv('WORKERS', multiprocessing.cpu_count() * 2 + 1))

# Worker 类型（使用 uvicorn 的 worker）
worker_class = "uvicorn.workers.UvicornWorker"

# 超时时间（秒）- 考虑视频生成需要较长时间
timeout = 600
keepalive = 120

# 日志配置
accesslog = "-"  # 输出到 stdout
errorlog = "-"   # 输出到 stderr
loglevel = "info"

# 进程命名
proc_name = "sora2-video-generator"

# 优雅重启
graceful_timeout = 30
max_requests = 1000
max_requests_jitter = 50

# 性能优化
worker_connections = 1000
preload_app = True
