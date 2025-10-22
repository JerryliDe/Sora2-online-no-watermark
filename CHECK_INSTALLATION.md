# ✅ 安装验证清单

## 📋 文件结构检查

请确认以下文件都已正确创建：

### 核心文件
- [x] `app/__init__.py` - Python 包标识
- [x] `app/main.py` - FastAPI 主应用
- [x] `app/config.py` - 配置管理
- [x] `static/index.html` - 前端页面

### 配置文件
- [x] `requirements.txt` - Python 依赖
- [x] `.env` - 环境变量配置
- [x] `.env.example` - 环境变量示例
- [x] `.gitignore` - Git 忽略规则
- [x] `gunicorn_config.py` - Gunicorn 配置

### 启动脚本
- [x] `start.py` - Python 启动脚本
- [x] `start.bat` - Windows 批处理脚本
- [x] `start.sh` - Linux/Mac Shell 脚本
- [x] `test_setup.py` - 环境测试脚本

### 文档文件
- [x] `README.md` - 完整项目文档
- [x] `QUICKSTART.md` - 快速开始指南
- [x] `DEPLOYMENT.md` - 生产部署指南
- [x] `PROJECT_SUMMARY.md` - 项目总结
- [x] `EXAMPLES.md` - 示例和技巧

## 🔍 功能验证步骤

### 步骤 1: 测试 Python 环境

```bash
# 激活虚拟环境
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 运行测试脚本
python test_setup.py
```

**预期输出：**
```
[OK] FastAPI 0.104.1
[OK] Uvicorn 0.24.0
[OK] HTTPX 0.25.1
[OK] Pydantic 2.5.0
[OK] 应用导入成功
[PASS] 所有测试通过
```

### 步骤 2: 启动开发服务器

```bash
# Windows
start.bat

# Linux/Mac
./start.sh
```

**预期输出：**
```
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 步骤 3: 访问前端页面

1. 打开浏览器
2. 访问 `http://localhost:8000`
3. 应该看到 "Sora2 无水印视频生成" 页面

**页面应包含：**
- ✅ 标题和说明
- ✅ API Key 输入框
- ✅ 模型选择下拉框
- ✅ 视频描述文本框
- ✅ 参考图片 URL 输入框
- ✅ "开始生成视频" 按钮

### 步骤 4: 测试 API 接口

```bash
# 测试健康检查接口
curl http://localhost:8000/health
```

**预期响应：**
```json
{
  "status": "healthy",
  "service": "Sora2 Video Generation"
}
```

```bash
# 测试模型列表接口
curl http://localhost:8000/api/models
```

**预期响应：**
```json
{
  "models": [
    {
      "id": "sora_video2",
      "name": "Sora Video 2 - 竖屏",
      ...
    },
    ...
  ]
}
```

## 🧪 完整功能测试

### 前置条件

1. 已获得易API Key（从 https://apiyi.com 获取）
2. 账户有足够余额（至少 $0.15）

### 测试流程

1. **输入 API Key**
   - 在页面输入您的易API Key
   - 检查浏览器 localStorage 是否保存（F12 → Application → Local Storage）

2. **选择模型**
   - 选择 `sora_video2`（最便宜的选项）

3. **输入提示词**
   ```
   一只可爱的猫咪在窗台上晒太阳
   ```

4. **点击生成**
   - 点击"开始生成视频"按钮
   - 观察进度显示区域

5. **查看进度**
   应该看到类似的进度信息：
   ```
   > ⌛️ 任务正在队列中，请耐心等待...
   > 🏃 进度：36.0%
   > 🏃 进度：72.0%
   > ✅ 视频生成成功，[点击这里](https://...) 查看视频~~~
   ```

6. **播放视频**
   - 视频应自动加载并播放
   - 可以下载或在新窗口打开

## ✅ 验证清单

### 环境验证
- [ ] Python 3.8+ 已安装
- [ ] 虚拟环境已创建
- [ ] 依赖包已安装
- [ ] 测试脚本通过

### 服务验证
- [ ] 开发服务器可以启动
- [ ] 访问 localhost:8000 正常
- [ ] 健康检查接口返回正常
- [ ] 模型列表接口返回正常

### 功能验证
- [ ] API Key 可以保存到浏览器
- [ ] 模型选择正常
- [ ] 可以输入提示词
- [ ] 生成按钮可点击
- [ ] 进度实时显示
- [ ] 视频可以播放
- [ ] 视频可以下载

### 文档验证
- [ ] README.md 可以阅读
- [ ] QUICKSTART.md 步骤清晰
- [ ] DEPLOYMENT.md 信息完整
- [ ] EXAMPLES.md 示例丰富

## 🚨 常见问题

### 问题 1: 虚拟环境激活失败

**Windows PowerShell 报错：**
```
无法加载文件，因为在此系统上禁止运行脚本
```

**解决方案：**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 问题 2: 端口 8000 被占用

**错误信息：**
```
[Errno 10048] error while attempting to bind on address
```

**解决方案：**
1. 修改 `.env` 文件中的 `PORT=8080`
2. 或关闭占用 8000 端口的程序

### 问题 3: 依赖安装失败

**网络问题导致下载慢：**

**解决方案：**
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 问题 4: 浏览器无法访问

**检查事项：**
1. 服务器是否正常启动
2. 防火墙是否阻止访问
3. 浏览器地址是否正确：`http://localhost:8000`

### 问题 5: 视频生成失败

**可能原因：**
1. API Key 错误或过期
2. 账户余额不足
3. 提示词违规
4. 网络连接问题

**检查方法：**
1. 验证 API Key 在 https://apiyi.com 是否有效
2. 检查账户余额
3. 修改提示词避免敏感内容
4. 检查网络连接

## 📊 性能基准测试

### 启动时间
- **开发模式：** < 5 秒
- **生产模式：** < 10 秒

### 内存占用
- **单 Worker：** ~60MB
- **4 Workers：** ~240MB

### 响应时间
- **静态页面：** < 100ms
- **API 接口：** < 50ms
- **视频生成：** 120-240 秒（由 Sora 2 决定）

## 🎉 验证成功

如果所有检查项都通过，恭喜您！

您的 Sora2 无水印视频生成应用已经完全就绪！

### 下一步

1. 📖 阅读 [EXAMPLES.md](EXAMPLES.md) 学习优秀提示词
2. 🚀 参考 [DEPLOYMENT.md](DEPLOYMENT.md) 部署到生产环境
3. 🎬 开始创作您的精彩视频！

---

**如有问题，请查看完整文档或访问 [API易文档中心](https://docs.apiyi.com)**
