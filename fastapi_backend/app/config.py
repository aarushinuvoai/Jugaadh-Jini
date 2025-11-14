from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Database (use your MySQL details)
    DATABASE_URL: str = "mysql://heisenbyte:heisenbyte123@10.11.7.180:3306/heisenbyte_db"

    # Superadmin credentials (kept in env)
    ADMIN_EMAIL: str = "admin@local.com"
    ADMIN_PASSWD: str = "admin123"
    ADMIN_ROLE: str = "superadmin"

    # App settings
    APP_NAME: str = "FastAPI Auth"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
