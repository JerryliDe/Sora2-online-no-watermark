from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import List, Optional, Literal
import httpx
import json
import logging
import os

from app.config import settings

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Sora2 无水印视频生成",
    description="基于 API易 的 Sora2 视频生成服务",
    version="1.0.0"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# 启动事件处理器
@app.on_event("startup")
async def on_startup():
    """服务器启动时打印服务地址"""
    port = os.getenv('PORT', settings.port)
    print(f"\n✅ 服务器已在 http://localhost:{port} 可用\n")


# 请求模型
class ContentItem(BaseModel):
    type: Literal["text", "image_url"]
    text: Optional[str] = None
    image_url: Optional[dict] = None


class Message(BaseModel):
    role: str = "user"
    content: List[ContentItem]


class VideoGenerationRequest(BaseModel):
    api_key: str = Field(..., description="易API Key")
    model: str = Field(
        default="sora_video2",
        description="模型名称"
    )
    prompt: str = Field(..., description="视频生成提示词")
    image_url: Optional[str] = Field(None, description="参考图片URL（可选，用于图生视频）")


@app.get("/", response_class=HTMLResponse)
async def read_root():
    """返回前端页面"""
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/api/generate")
async def generate_video(request: VideoGenerationRequest):
    """
    生成视频的流式接口
    """
    try:
        # 构建消息内容
        content: List[ContentItem] = [
            ContentItem(type="text", text=request.prompt)
        ]

        # 如果有图片URL，添加到内容中
        if request.image_url:
            content.append(
                ContentItem(
                    type="image_url",
                    image_url={"url": request.image_url}
                )
            )

        # 构建请求数据
        payload = {
            "model": request.model,
            "stream": True,
            "messages": [
                {
                    "role": "user",
                    "content": [item.model_dump(exclude_none=True) for item in content]
                }
            ]
        }

        headers = {
            "Authorization": f"Bearer {request.api_key}",
            "Content-Type": "application/json"
        }

        logger.info(f"开始生成视频 - 模型: {request.model}, 提示词: {request.prompt[:50]}...")

        # 创建流式生成器
        async def event_generator():
            async with httpx.AsyncClient(timeout=settings.request_timeout) as client:
                try:
                    async with client.stream(
                        "POST",
                        settings.api_base_url,
                        json=payload,
                        headers=headers
                    ) as response:
                        if response.status_code != 200:
                            error_text = await response.aread()
                            logger.error(f"API 错误: {response.status_code} - {error_text.decode()}")
                            yield f"data: {json.dumps({'error': f'API 错误: {response.status_code}'})}\n\n"
                            return

                        # 逐行读取流式响应
                        async for line in response.aiter_lines():
                            if line.strip():
                                if line.startswith("data: "):
                                    data = line[6:]  # 去掉 "data: " 前缀
                                    if data.strip() == "[DONE]":
                                        yield f"data: {json.dumps({'done': True})}\n\n"
                                    else:
                                        # 直接转发服务器的数据
                                        yield f"data: {data}\n\n"

                except httpx.TimeoutException:
                    logger.error("请求超时")
                    yield f"data: {json.dumps({'error': '请求超时，请稍后重试'})}\n\n"
                except Exception as e:
                    logger.error(f"生成视频时出错: {str(e)}")
                    yield f"data: {json.dumps({'error': f'生成失败: {str(e)}'})}\n\n"

        return StreamingResponse(
            event_generator(),
            media_type="text/event-stream",
            headers={
                "Cache-Control": "no-cache",
                "Connection": "keep-alive",
                "X-Accel-Buffering": "no"
            }
        )

    except Exception as e:
        logger.error(f"处理请求时出错: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/models")
async def get_models():
    """获取可用模型列表"""
    models = [
        {
            "id": "sora_video2",
            "name": "Sora Video 2 - 竖屏",
            "description": "704×1280，约10秒，$0.15/次",
            "resolution": "704×1280",
            "duration": "~10秒",
            "price": "$0.15"
        },
        {
            "id": "sora_video2-landscape",
            "name": "Sora Video 2 - 横屏",
            "description": "1280×704，约10秒，$0.15/次",
            "resolution": "1280×704",
            "duration": "~10秒",
            "price": "$0.15"
        },
        {
            "id": "sora_video2-15s",
            "name": "Sora Video 2 - 竖屏15秒",
            "description": "704×1280，约15秒，$0.25/次",
            "resolution": "704×1280",
            "duration": "~15秒",
            "price": "$0.25"
        },
        {
            "id": "sora_video2-landscape-15s",
            "name": "Sora Video 2 - 横屏15秒",
            "description": "1280×704，约15秒，$0.25/次",
            "resolution": "1280×704",
            "duration": "~15秒",
            "price": "$0.25"
        },
        {
            "id": "sora-2-pro-all",
            "name": "Sora 2 Pro",
            "description": "1024×1792，约15秒，$0.40/次",
            "resolution": "1024×1792",
            "duration": "~15秒",
            "price": "$0.40"
        }
    ]
    return {"models": models}


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return {"status": "healthy", "service": "Sora2 Video Generation"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True
    )
