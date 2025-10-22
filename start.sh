#!/bin/bash
# Linux/Mac 启动脚本

echo "========================================"
echo "  Sora2 Video Generator"
echo "========================================"
echo ""

# 检查虚拟环境
if [ -d "venv" ]; then
    echo "[INFO] 激活虚拟环境..."
    source venv/bin/activate
else
    echo "[WARN] 未找到虚拟环境，使用系统 Python"
fi

# 获取启动模式
MODE=${1:-dev}

if [ "$MODE" = "prod" ] || [ "$MODE" = "production" ]; then
    echo "[INFO] 启动生产环境服务器..."
    python start.py prod
else
    echo "[INFO] 启动开发环境服务器..."
    python start.py dev
fi
