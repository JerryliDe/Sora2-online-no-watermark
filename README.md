# 🎬 Sora2 无水印视频生成

基于 OpenAI Sora 2 官方 API 的 Web 视频生成应用，支持文生视频和图生视频，音视频同步，物理真实性大幅提升。

## ✨ 核心特性

- 🎥 **无水印输出** - 生成视频无水印（官网版本有水印）
- 🎵 **音视频同步** - 业界首个音视频同步生成功能
- 🌈 **多模型支持** - 竖屏/横屏，10秒/15秒，多种分辨率可选
- 🖼️ **图生视频** - 支持上传参考图片生成视频
- 🔒 **隐私安全** - API Key 仅存储在浏览器本地，后端不持久化
- ⚡ **生产就绪** - 支持多 worker 部署，适用于生产环境
- 💎 **界面简洁** - 使用 Tailwind CSS，美观大方不花哨

## 📋 可用模型

| 模型名 | 分辨率 | 时长 | 价格 |
|--------|--------|------|------|
| `sora_video2` | 704×1280 (竖屏) | ~10秒 | $0.15 |
| `sora_video2-landscape` | 1280×704 (横屏) | ~10秒 | $0.15 |
| `sora_video2-15s` | 704×1280 (竖屏) | ~15秒 | $0.25 |
| `sora_video2-landscape-15s` | 1280×704 (横屏) | ~15秒 | $0.25 |
| `sora-2-pro-all` | 1024×1792 (Pro) | ~15秒 | $0.40 |

## 🚀 快速开始

### 环境要求

- Python 3.8+
- Windows / Linux / macOS

### 安装步骤

1. **克隆项目**

```bash
git clone <repository-url>
cd easy-api
```

2. **创建虚拟环境**

Windows:
```cmd
python -m venv venv
venv\Scripts\activate
```

Linux/Mac:
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **安装依赖**

```bash
pip install -r requirements.txt
```

4. **配置环境变量（可选）**

复制 `.env.example` 为 `.env` 并根据需要修改：

```bash
cp .env.example .env
```

## 🎮 运行应用

### 开发模式（推荐用于测试）

Windows:
```cmd
start.bat
# 或
python start.py dev
```

Linux/Mac:
```bash
chmod +x start.sh
./start.sh
# 或
python start.py dev
```

### 生产模式（多 worker）

Windows:
```cmd
start.bat prod
```

Linux/Mac:
```bash
./start.sh prod
```

### 直接使用 Uvicorn/Gunicorn

开发环境：
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

生产环境：
```bash
gunicorn -c gunicorn_config.py app.main:app
```

## 📖 使用说明

1. 访问 `http://localhost:8000`
2. 输入您的**易API Key**（从 [API易](https://apiyi.com) 获取）
3. 选择视频模型（竖屏/横屏，时长）
4. 输入视频描述提示词
5. （可选）输入参考图片 URL 进行图生视频
6. 点击"开始生成视频"按钮
7. 等待 2-4 分钟，视频生成完成后自动显示

### 示例提示词

- 文生视频：`一只可爱的金毛犬在海边奔跑，夕阳西下，海浪轻拍沙滩`
- 图生视频：`让这个场景动起来，添加生动的细节`（需提供图片 URL）

## 🔧 配置说明

### 环境变量

在 `.env` 文件中配置：

```env
# 服务器配置
HOST=0.0.0.0
PORT=8000

# Workers 数量（生产环境建议 CPU 核心数 * 2 + 1）
WORKERS=4

# API 配置
API_BASE_URL=https://api.apiyi.com/v1/chat/completions
REQUEST_TIMEOUT=600
```

### Gunicorn 配置

编辑 `gunicorn_config.py` 调整生产环境参数：

- `workers`: Worker 进程数
- `timeout`: 请求超时时间（视频生成需要较长时间）
- `worker_class`: 使用 `uvicorn.workers.UvicornWorker`

## 📁 项目结构

```
easy-api/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 主应用
│   └── config.py            # 配置管理
├── static/
│   └── index.html           # 前端页面
├── requirements.txt         # Python 依赖
├── gunicorn_config.py      # Gunicorn 配置
├── start.py                 # 启动脚本
├── start.bat                # Windows 启动脚本
├── start.sh                 # Linux/Mac 启动脚本
├── .env.example             # 环境变量示例
└── README.md                # 项目文档
```

## 🔐 安全性

- ✅ API Key 仅存储在浏览器 `localStorage`
- ✅ 后端不存储、不持久化任何用户密钥
- ✅ 所有请求直接转发到 API易 服务器
- ✅ CORS 配置可根据需要调整
- ⚠️ 生产环境建议配置 HTTPS

## 🐛 常见问题

### 1. 视频生成失败

- 检查 API Key 是否正确
- 确认账户余额是否充足
- 查看提示词是否违规

### 2. 请求超时

- 视频生成通常需要 2-4 分钟
- 确保 `REQUEST_TIMEOUT` 设置足够大（默认 600 秒）
- 检查网络连接稳定性

### 3. Windows 上 Gunicorn 无法运行

Gunicorn 不支持 Windows，Windows 环境下可以：

- 使用开发模式：`start.bat`
- 使用 waitress：`pip install waitress`
- 使用 Docker 部署

### 4. 视频无法播放

- 检查视频链接是否有效（有效期 1 天）
- 尝试在新窗口打开
- 及时下载保存视频

## 📦 依赖说明

所有依赖都兼容 Windows 系统：

- `fastapi` - Web 框架
- `uvicorn` - ASGI 服务器
- `gunicorn` - WSGI 服务器（Linux/Mac 生产环境）
- `httpx` - 异步 HTTP 客户端
- `pydantic` - 数据验证

## 🚀 生产部署建议

1. **使用反向代理（Nginx/Caddy）**
2. **配置 HTTPS 证书**
3. **设置合适的 worker 数量**
4. **配置日志收集和监控**
5. **定期备份配置文件**

### Nginx 配置示例

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # SSE 必需配置
        proxy_buffering off;
        proxy_cache off;
        proxy_read_timeout 600s;
    }
}
```

## 📄 许可证

本项目仅供学习和研究使用。使用前请确保遵守 [API易服务条款](https://apiyi.com/terms)。

## 🙏 致谢

- [OpenAI Sora 2](https://openai.com/sora) - 革命性的视频生成模型
- [API易](https://apiyi.com) - 提供稳定的 API 服务
- [FastAPI](https://fastapi.tiangolo.com/) - 现代化的 Python Web 框架
- [Tailwind CSS](https://tailwindcss.com/) - 实用优先的 CSS 框架

## 📞 技术支持

- 📖 [API易文档](https://docs.apiyi.com)
- 💬 [常见问题](https://docs.apiyi.com/faq)
- 🔧 [API 手册](https://docs.apiyi.com/api-manual)

---

**⚡️ Made with ❤️ by AI Native Team by DeepV Code CLI**
