from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """应用配置"""

    # 服务器配置
    host: str = "0.0.0.0"
    port: int = 8000
    workers: int = 4

    # API 配置
    api_base_url: str = "https://api.apiyi.com/v1/chat/completions"
    request_timeout: int = 600

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
