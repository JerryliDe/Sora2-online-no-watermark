# 🚀 快速开始指南

## 5 分钟快速上手

### 1️⃣ 安装依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2️⃣ 启动服务器

**方式一：使用启动脚本（推荐）**

Windows:
```cmd
start.bat
```

Linux/Mac:
```bash
chmod +x start.sh
./start.sh
```

**方式二：直接运行**

```bash
python start.py
```

### 3️⃣ 访问应用

打开浏览器访问：http://localhost:8000

### 4️⃣ 获取 API Key

1. 访问 [API易官网](https://apiyi.com)
2. 注册/登录账号
3. 在控制台获取 API Key

### 5️⃣ 生成视频

1. 在页面中输入您的 **易API Key**（会自动保存到浏览器）
2. 选择视频模型（竖屏/横屏，时长）
3. 输入视频描述提示词
4. （可选）输入参考图片 URL
5. 点击"开始生成视频"
6. 等待 2-4 分钟完成生成

## 📝 提示词示例

### 文生视频

```
一只可爱的金毛犬在海边奔跑，夕阳西下，海浪轻拍沙滩，画面温馨
```

```
城市夜景，霓虹灯闪烁，车流如织，镜头缓缓推进
```

```
春天的樱花树下，花瓣飘落，一个小女孩在追逐蝴蝶
```

### 图生视频

提供参考图片 URL，然后使用提示词：

```
让这个场景动起来，添加生动的细节和自然的动态效果
```

```
根据这张图片生成一段视频，展现画面中的动态美
```

## ⚙️ 生产环境部署

### 启动生产服务器（多 worker）

Windows:
```cmd
start.bat prod
```

Linux/Mac:
```bash
./start.sh prod
```

### 使用 Nginx 反向代理

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;

        # SSE 必需
        proxy_buffering off;
        proxy_cache off;
        proxy_read_timeout 600s;
    }
}
```

## 🐛 故障排除

### 问题 1: 端口被占用

修改 `.env` 文件中的 `PORT` 值：

```env
PORT=8080
```

### 问题 2: 依赖安装失败

使用国内镜像：

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 问题 3: 视频生成失败

检查：
- ✅ API Key 是否正确
- ✅ 账户余额是否充足
- ✅ 网络连接是否正常
- ✅ 提示词是否违规

### 问题 4: Windows 上无法使用 Gunicorn

Gunicorn 不支持 Windows，请：
- 使用开发模式：`start.bat`
- 或使用 Docker 部署

## 🔒 安全提示

- ✅ API Key 仅保存在浏览器本地
- ✅ 后端不存储任何密钥
- ⚠️ 生产环境请配置 HTTPS
- ⚠️ 定期更新依赖包

## 📞 获取帮助

- 📖 [完整文档](README.md)
- 🌐 [API易文档](https://docs.apiyi.com)
- 💬 [常见问题](https://docs.apiyi.com/faq)

---

**开始创造精彩视频吧！🎬**
