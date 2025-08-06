import os
from pydantic_settings import BaseSettings
from functools import lru_cache
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('settings')

class Settings(BaseSettings):
    # Configurações da API
    API_TITLE: str = "Mercado Livre Full Monitor API"
    API_DESCRIPTION: str = "API para monitoramento de produtos Mercado Envios Full"
    API_VERSION: str = "1.0.0"
    
    # Configurações do servidor
    HOST: str = "127.0.0.1"
    PORT: int = 8000
    DEBUG: bool = True
    RELOAD: bool = True
    
    # Configurações de CORS
    CORS_ORIGINS: list = ["http://localhost:3000"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["*"]
    CORS_ALLOW_HEADERS: list = ["*"]
    
    # Configurações de diretórios
    INPUT_DIR: str = "../input"
    OUTPUT_DIR: str = "../output"
    
    # Configurações de rate limit
    RATE_LIMIT_PER_MINUTE: int = 1400
    
    # Configurações de autenticação (simuladas)
    AUTH_CLIENT_ID: str = "APP_ID"
    AUTH_CLIENT_SECRET: str = "APP_SECRET"
    AUTH_REDIRECT_URI: str = "http://localhost:8000/api/callback"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

@lru_cache()
def get_settings():
    """Retorna as configurações da aplicação"""
    try:
        settings = Settings()
        logger.info("Settings loaded")
        return settings
    except Exception as e:
        logger.error(f"Error loading settings: {str(e)}")
        # Retorna configurações padrão em caso de erro
        return Settings()

# Instância global para uso em toda a aplicação
settings = get_settings()