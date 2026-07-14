from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os


env_file = os.getenv(".env")
load_dotenv(env_file)


class Settings(BaseSettings):

    DB_HOST: str
    DB_PORT: int
    DB_USER: str
    DB_PASS: str
    DB_NAME: str

    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    @property
    def DATABASE_URL_ASYNCPG(self):
        base_url = f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASS}@"
        host_port = f"{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        return base_url + host_port

    class Config:
        case_sensitive = True
        extra = "ignore"


settings = Settings()
