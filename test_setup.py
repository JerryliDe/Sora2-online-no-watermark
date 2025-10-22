"""验证项目设置和依赖"""
import sys
import os

def test_imports():
    """测试核心依赖是否可以导入"""
    print("[TEST] 测试依赖导入...")

    try:
        import fastapi
        print(f"[OK] FastAPI {fastapi.__version__}")
    except ImportError as e:
        print(f"[FAIL] FastAPI: {e}")
        return False

    try:
        import uvicorn
        print(f"[OK] Uvicorn {uvicorn.__version__}")
    except ImportError as e:
        print(f"[FAIL] Uvicorn: {e}")
        return False

    try:
        import httpx
        print(f"[OK] HTTPX {httpx.__version__}")
    except ImportError as e:
        print(f"[FAIL] HTTPX: {e}")
        return False

    try:
        import pydantic
        print(f"[OK] Pydantic {pydantic.__version__}")
    except ImportError as e:
        print(f"[FAIL] Pydantic: {e}")
        return False

    return True


def test_app():
    """测试应用是否可以正常导入"""
    print("\n[TEST] 测试应用模块...")

    try:
        from app.main import app
        print("[OK] 应用导入成功")
        print(f"[OK] 应用标题: {app.title}")
        return True
    except Exception as e:
        print(f"[FAIL] 应用导入失败: {e}")
        return False


def test_files():
    """测试必要文件是否存在"""
    print("\n[TEST] 测试文件结构...")

    required_files = [
        "app/main.py",
        "app/config.py",
        "static/index.html",
        "requirements.txt",
        "gunicorn_config.py",
        "start.py",
        ".env"
    ]

    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"[OK] {file}")
        else:
            print(f"[FAIL] {file} 不存在")
            all_exist = False

    return all_exist


if __name__ == "__main__":
    print("=" * 50)
    print("  Sora2 视频生成器 - 环境测试")
    print("=" * 50)

    results = []

    # 测试导入
    results.append(("依赖导入", test_imports()))

    # 测试应用
    results.append(("应用模块", test_app()))

    # 测试文件
    results.append(("文件结构", test_files()))

    # 总结
    print("\n" + "=" * 50)
    print("  测试结果")
    print("=" * 50)

    all_passed = True
    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{name}: {status}")
        if not result:
            all_passed = False

    print("=" * 50)

    if all_passed:
        print("\n[SUCCESS] 所有测试通过！环境配置正确。")
        print("\n接下来的步骤：")
        print("1. 运行 'start.bat' 启动开发服务器")
        print("2. 访问 http://localhost:8000")
        print("3. 输入您的易API Key 开始生成视频")
        sys.exit(0)
    else:
        print("\n[WARNING] 部分测试失败，请检查上述错误。")
        sys.exit(1)