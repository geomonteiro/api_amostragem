
import os
import urllib.parse
from typing import List
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    """Configurações centralizadas da aplicação Backend"""
    
    # Ambiente
    ENV: str = os.getenv("ENVIRONMENT", "development")
    
    # Database
    PG_HOST: str = os.getenv("POSTGRES_HOST", "")
    PG_PORT: str = os.getenv("POSTGRES_PORT", "5432")
    PG_DB: str = os.getenv("POSTGRES_DB", "")
    PG_USER: str = os.getenv("POSTGRES_USER", "")
    PG_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "")
    PG_SCHEMA: str = "public"
    PG_TABLE: str = "arquivos"
    
    # Segurança de paths
    ALLOWED_ROOT_DIR: str = os.getenv("ALLOWED_ROOT_DIR", "")
    UNC_BASE_PREFIX: str = os.getenv("UNC_BASE_PREFIX", "")
    BASE_FILE_URL: str = os.getenv("BASE_FILE_URL", "")
    
    # Performance DB
    POOL_SIZE: int = 5
    MAX_OVERFLOW: int = 10
    POOL_TIMEOUT: int = 30
    CONNECT_TIMEOUT: int = 10
    COMMAND_TIMEOUT: int = 60
    
    def __post_init__(self):
        self._set_environment_config()

    def _set_environment_config(self):
        if self.ENV == 'production':
            self.POOL_SIZE = 20
            self.MAX_OVERFLOW = 20
        else:
            self.POOL_SIZE = 5
            self.MAX_OVERFLOW = 10

    @property
    def connection_string(self) -> str:
        """Retorna string de conexão PostgreSQL"""
        if not self.PG_HOST: 
            return ""
        return (
            f"postgresql+psycopg2://{self.PG_USER}:{urllib.parse.quote(self.PG_PASSWORD)}"
            f"@{self.PG_HOST}:{self.PG_PORT}/{self.PG_DB}"
        )

settings = Settings()