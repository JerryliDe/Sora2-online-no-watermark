"""启动脚本 - 支持开发和生产环境"""
import sys
import os
import subprocess
import socket


def find_available_port(start_port=8000, max_attempts=10):
    """
    自动查找可用端口
    从 start_port 开始，如果被占用则递增，最多尝试 max_attempts 次

    Args:
        start_port: 起始端口号（默认 8000）
        max_attempts: 最大尝试次数（默认 10）

    Returns:
        tuple: (可用端口号, 是否是默认端口)
    """
    for attempt in range(max_attempts):
        port = start_port + attempt
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()

        if result != 0:  # 端口未被占用
            return port, attempt == 0

    # 如果所有端口都被占用，返回最后一个尝试的端口（让用户看到错误）
    return start_port + max_attempts - 1, False


def start_development():
    """开发环境启动（热重载）"""
    port, is_default = find_available_port()
    print("🚀 启动开发服务器（热重载模式）...")
    if not is_default:
        print(f"⚠️  端口 8000 被占用，自动切换至端口 {port}")

    subprocess.run([
        sys.executable, "-m", "uvicorn",
        "app.main:app",
        "--host", "0.0.0.0",
        "--port", str(port),
        "--reload"
    ])


def start_production():
    """生产环境启动（多 worker）"""
    port, is_default = find_available_port()
    print("🚀 启动生产服务器（多 worker 模式）...")
    if not is_default:
        print(f"⚠️  端口 8000 被占用，自动切换至端口 {port}")

    # 设置环境变量，供 gunicorn_config.py 使用
    os.environ['PORT'] = str(port)

    subprocess.run([
        sys.executable, "-m", "gunicorn",
        "-c", "gunicorn_config.py",
        "app.main:app"
    ])


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "dev"

    if mode == "prod" or mode == "production":
        start_production()
    else:
        start_development()
