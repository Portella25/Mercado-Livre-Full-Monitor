import os
import uvicorn
import logging
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Modificando imports para execução local
from api.routes import router as api_router
from config.settings import settings

# Configuração de logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('main')

# Criação da aplicação FastAPI
app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=settings.CORS_ALLOW_METHODS,
    allow_headers=settings.CORS_ALLOW_HEADERS,
)

# Middleware para logging de requisições
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Request: {request.method} {request.url.path}")
    response = await call_next(request)
    logger.info(f"Response: {response.status_code}")
    return response

# Middleware para tratamento de exceções
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": f"Erro interno do servidor: {str(exc)}"},
    )

# Inclusão das rotas da API
app.include_router(api_router)

# Rota raiz
@app.get("/")
async def root():
    return {
        "message": "Mercado Livre Full Monitor API",
        "version": settings.API_VERSION,
        "docs": "/docs"
    }

# Função para iniciar o servidor
def start():
    """Inicia o servidor FastAPI"""
    try:
        # Garante que os diretórios de entrada e saída existam
        os.makedirs(os.path.abspath(settings.INPUT_DIR), exist_ok=True)
        os.makedirs(os.path.abspath(settings.OUTPUT_DIR), exist_ok=True)
        
        # Inicia o servidor
        uvicorn.run(
            "main:app",
            host=settings.HOST,
            port=settings.PORT,
            reload=settings.RELOAD
        )
    except Exception as e:
        logger.error(f"Error starting server: {str(e)}")

# Ponto de entrada para execução direta
if __name__ == "__main__":
    start()