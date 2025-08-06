import os
import json
import logging
from fastapi import APIRouter, HTTPException, UploadFile, File, Form, Depends, BackgroundTasks, Response, Body
from fastapi.responses import FileResponse, JSONResponse
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import List, Optional, Dict
import shutil
from datetime import datetime
import tempfile
from pydantic import BaseModel, EmailStr, Field

# Modificando imports para execução local
from auth.token_manager import token_manager
from auth.user_manager import user_manager
from core.monitor import monitor
from services.excel_handler import excel_handler

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('api_routes')

router = APIRouter(prefix="/api")

# Modelos Pydantic para validação de dados
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    name: str
    is_admin: bool = False

class UserUpdate(BaseModel):
    name: Optional[str] = None
    password: Optional[str] = None
    is_admin: Optional[bool] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Middleware para verificar autenticação (desativado)
async def verify_token(token: str = None):
    # Autenticação desativada - sempre retorna sucesso
    return "admin@admin.com"

# Middleware para verificar se o usuário é administrador (desativado)
async def verify_admin(token: str = None):
    # Autenticação desativada - sempre retorna sucesso como administrador
    return "admin@admin.com"

@router.get("/status")
async def get_status():
    """Endpoint para verificar o status da API"""
    return {
        "status": "online",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

@router.post("/login")
async def login(code: str = Form(None), email: str = Form(None), password: str = Form(None)):
    """Endpoint para autenticar com código de autorização ou credenciais"""
    try:
        # Login com credenciais
        if email and password:
            user = user_manager.authenticate_user(email, password)
            if not user:
                raise HTTPException(status_code=401, detail="Credenciais inválidas")
            
            # Gera token para o usuário autenticado
            token_data = token_manager.exchange_code_for_token("CREDENTIALS")
            
            return {
                "success": True,
                "access_token": token_data["access_token"],
                "refresh_token": token_data["refresh_token"],
                "token_type": token_data["token_type"],
                "expires_in": token_data["expires_in"],
                "user_email": email,
                "user_name": user["name"],
                "is_admin": user["is_admin"]
            }
        
        # Login com código de autorização OAuth2
        elif code:
            token_data = token_manager.exchange_code_for_token(code)
            
            return {
                "success": True,
                "token": token_data
            }
        else:
            raise HTTPException(status_code=400, detail="Código de autorização ou credenciais são necessários")
    except HTTPException as e:
        # Repassa exceções HTTP
        raise e
    except Exception as e:
        logger.error(f"Error during login: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro durante autenticação: {str(e)}")

@router.get("/authorize")
async def get_auth_url():
    """Endpoint para obter a URL de autorização"""
    try:
        auth_url = token_manager.generate_auth_url()
        
        # Gera um código de autorização para simular o fluxo OAuth2
        auth_code = token_manager.generate_auth_code()
        
        return {
            "success": True,
            "auth_url": auth_url,
            "auth_code": auth_code  # Na vida real, este código viria do servidor de autorização
        }
    except Exception as e:
        logger.error(f"Error generating auth URL: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao gerar URL de autorização: {str(e)}")

# Endpoints para gerenciamento de usuários (requer privilégios de administrador)
@router.post("/users", status_code=201)
async def create_user(user: UserCreate, token: str = Depends(verify_admin)):
    """Cria um novo usuário (apenas administradores)"""
    try:
        # Verifica se o email já está em uso
        existing_user = user_manager.get_user_by_email(user.email)
        if existing_user:
            raise HTTPException(status_code=400, detail="Email já está em uso")
        
        # Cria o novo usuário
        new_user = user_manager.create_user(
            email=user.email,
            password=user.password,
            name=user.name,
            is_admin=user.is_admin
        )
        
        # Remove a senha do retorno por segurança
        if "password" in new_user:
            del new_user["password"]
            
        return new_user
    except HTTPException as e:
        raise e
    except Exception as e:
        logger.error(f"Error creating user: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao criar usuário: {str(e)}")

@router.get("/users")
async def list_users(token: str = Depends(verify_admin)):
    """Lista todos os usuários (apenas administradores)"""
    try:
        users = user_manager.list_users()
        
        # Remove senhas do retorno por segurança
        for user in users:
            if "password" in user:
                del user["password"]
                
        return users
    except Exception as e:
        logger.error(f"Error listing users: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao listar usuários: {str(e)}")

@router.get("/users/{email}")
async def get_user(email: str, token: str = Depends(verify_admin)):
    """Obtém detalhes de um usuário específico (apenas administradores)"""
    try:
        user = user_manager.get_user_by_email(email)
        if not user:
            raise HTTPException(status_code=404, detail="Usuário não encontrado")
        
        # Remove a senha do retorno por segurança
        if "password" in user:
            del user["password"]
            
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
        logger.error(f"Error getting user: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao obter usuário: {str(e)}")

@router.put("/users/{email}")
async def update_user(email: str, user_update: UserUpdate, token: str = Depends(verify_admin)):
    """Atualiza um usuário existente (apenas administradores)"""
    try:
        # Verifica se o usuário existe
        existing_user = user_manager.get_user_by_email(email)
        if not existing_user:
            raise HTTPException(status_code=404, detail="Usuário não encontrado")
        
        # Atualiza o usuário
        updated_user = user_manager.update_user(
            email=email,
            name=user_update.name,
            password=user_update.password,
            is_admin=user_update.is_admin
        )
        
        # Remove a senha do retorno por segurança
        if "password" in updated_user:
            del updated_user["password"]
            
        return updated_user
    except HTTPException as e:
        raise e
    except Exception as e:
        logger.error(f"Error updating user: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao atualizar usuário: {str(e)}")

@router.delete("/users/{email}")
async def delete_user(email: str, token: str = Depends(verify_admin)):
    """Remove um usuário (apenas administradores)"""
    try:
        # Verifica se o usuário existe
        existing_user = user_manager.get_user_by_email(email)
        if not existing_user:
            raise HTTPException(status_code=404, detail="Usuário não encontrado")
        
        # Não permite remover o último administrador
        if existing_user.get("is_admin", False):
            admin_count = sum(1 for user in user_manager.list_users() if user.get("is_admin", False))
            if admin_count <= 1:
                raise HTTPException(
                    status_code=400, 
                    detail="Não é possível remover o último administrador do sistema"
                )
        
        # Remove o usuário
        success = user_manager.delete_user(email)
        if not success:
            raise HTTPException(status_code=500, detail="Falha ao remover usuário")
            
        return {"message": "Usuário removido com sucesso"}
    except HTTPException as e:
        raise e
    except Exception as e:
        logger.error(f"Error deleting user: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao remover usuário: {str(e)}")

@router.get("/callback")
async def callback(code: str):
    """Endpoint para receber o callback de autorização"""
    try:
        # Na vida real, este endpoint receberia o código de autorização do servidor OAuth2
        # e redirecionaria o usuário de volta para o frontend
        
        return {
            "success": True,
            "message": "Autorização concluída. Você pode fechar esta janela e voltar para o aplicativo.",
            "code": code
        }
    except Exception as e:
        logger.error(f"Error during callback: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro durante callback: {str(e)}")

@router.post("/refresh")
async def refresh_token(refresh_token: str = Form(...)):
    """Endpoint para renovar o token de acesso usando o refresh token"""
    try:
        # Valida o refresh token
        if not token_manager.validate_refresh_token(refresh_token):
            raise HTTPException(status_code=401, detail="Refresh token inválido ou expirado")
        
        # Gera novos tokens
        token_data = token_manager.exchange_code_for_token("REFRESH")
        
        return {
            "success": True,
            "access_token": token_data["access_token"],
            "refresh_token": token_data["refresh_token"],
            "token_type": token_data["token_type"],
            "expires_in": token_data["expires_in"]
        }
    except HTTPException as e:
        # Repassa exceções HTTP
        raise e
    except Exception as e:
        logger.error(f"Error refreshing token: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao renovar token: {str(e)}")

@router.post("/run")
async def run_monitor(background_tasks: BackgroundTasks, file: UploadFile = File(...), token: str = Form(None)):
    """Endpoint para executar o monitoramento"""
    try:
        # Verificação de token desativada
        
        # Salva o arquivo temporariamente
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx")
        try:
            contents = await file.read()
            with open(temp_file.name, 'wb') as f:
                f.write(contents)
        except Exception as e:
            os.unlink(temp_file.name)
            logger.error(f"Error saving uploaded file: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Erro ao salvar arquivo: {str(e)}")
        
        # Executa o monitoramento
        result = monitor.run(temp_file.name)
        
        # Adiciona tarefa para remover o arquivo temporário após o processamento
        background_tasks.add_task(os.unlink, temp_file.name)
        
        return result
    except HTTPException as e:
        # Repassa exceções HTTP
        raise e
    except Exception as e:
        logger.error(f"Error running monitor: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao executar monitoramento: {str(e)}")

@router.get("/monitor/status")
async def get_monitor_status(token: str = None):
    """Endpoint para verificar o status do monitoramento"""
    try:
        # Verificação de token desativada
        
        # Obtém o status do monitor
        status = monitor.get_status()
        
        return status
    except HTTPException as e:
        # Repassa exceções HTTP
        raise e
    except Exception as e:
        logger.error(f"Error getting monitor status: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao obter status do monitoramento: {str(e)}")

@router.post("/monitor/stop")
async def stop_monitor(token: str = Form(None)):
    """Endpoint para parar o monitoramento"""
    try:
        # Verificação de token desativada
        
        # Para o monitor
        result = monitor.stop()
        
        return result
    except HTTPException as e:
        # Repassa exceções HTTP
        raise e
    except Exception as e:
        logger.error(f"Error stopping monitor: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao parar monitoramento: {str(e)}")

@router.get("/reports")
async def list_reports(token: str = None):
    """Endpoint para listar relatórios disponíveis"""
    try:
        # Verificação de token desativada
        
        # Lista os relatórios
        reports = excel_handler.list_reports()
        
        return {
            "success": True,
            "reports": reports
        }
    except HTTPException as e:
        # Repassa exceções HTTP
        raise e
    except Exception as e:
        logger.error(f"Error listing reports: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao listar relatórios: {str(e)}")

@router.get("/reports/download/{filename}")
async def download_report(filename: str, token: str = None):
    """Endpoint para baixar um relatório"""
    try:
        # Verificação de token desativada
        
        # Caminho para o arquivo
        file_path = os.path.join(excel_handler.output_dir, filename)
        
        # Verifica se o arquivo existe
        if not os.path.exists(file_path):
            raise HTTPException(status_code=404, detail=f"Relatório não encontrado: {filename}")
        
        # Retorna o arquivo
        return FileResponse(
            path=file_path,
            filename=filename,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    except HTTPException as e:
        # Repassa exceções HTTP
        raise e
    except Exception as e:
        logger.error(f"Error downloading report: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Erro ao baixar relatório: {str(e)}")