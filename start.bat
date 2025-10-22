@echo off
REM Windows 批处理启动脚本

echo ========================================
echo   Sora2 Video Generator
echo ========================================
echo.

REM 检查虚拟环境
if exist "venv\Scripts\activate.bat" (
    echo [INFO] 激活虚拟环境...
    call venv\Scripts\activate.bat
) else (
    echo [WARN] 未找到虚拟环境，使用系统 Python
)

REM 获取启动模式
set MODE=%1
if "%MODE%"=="" set MODE=dev

if "%MODE%"=="prod" (
    echo [INFO] 启动生产环境服务器...
    python start.py prod
) else (
    echo [INFO] 启动开发环境服务器...
    python start.py dev
)

pause
