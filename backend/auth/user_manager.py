import os
import json
import logging
import hashlib
import secrets
from datetime import datetime
from typing import Dict, List, Optional

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('user_manager')

class UserManager:
    def __init__(self):
        self.users_file = os.path.join(os.path.dirname(__file__), 'users.json')
        self.users = self._load_users()
        
        # Criar usuário admin padrão se não existir
        if not self.get_user_by_email('admin@admin.com'):
            self.create_user(
                email='admin@admin.com',
                password='admin123',
                name='Administrador',
                is_admin=True
            )
            logger.info("Usuário administrador padrão criado")
    
    def _load_users(self) -> Dict:
        """Carrega usuários do arquivo JSON"""
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                logger.error(f"Erro ao carregar usuários: {str(e)}")
                return {}
        return {}
    
    def _save_users(self) -> None:
        """Salva usuários no arquivo JSON"""
        try:
            # Cria o diretório se não existir
            os.makedirs(os.path.dirname(self.users_file), exist_ok=True)
            
            with open(self.users_file, 'w', encoding='utf-8') as f:
                json.dump(self.users, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.error(f"Erro ao salvar usuários: {str(e)}")
    
    def _hash_password(self, password: str) -> str:
        """Cria um hash seguro da senha"""
        salt = secrets.token_hex(16)
        pwdhash = hashlib.pbkdf2_hmac(
            'sha256', 
            password.encode('utf-8'), 
            salt.encode('utf-8'), 
            100000
        ).hex()
        return f"{salt}${pwdhash}"
    
    def _verify_password(self, stored_password: str, provided_password: str) -> bool:
        """Verifica se a senha fornecida corresponde ao hash armazenado"""
        try:
            salt, pwdhash = stored_password.split('$')
            calculated_hash = hashlib.pbkdf2_hmac(
                'sha256', 
                provided_password.encode('utf-8'), 
                salt.encode('utf-8'), 
                100000
            ).hex()
            return calculated_hash == pwdhash
        except Exception as e:
            logger.error(f"Erro ao verificar senha: {str(e)}")
            return False
    
    def create_user(self, email: str, password: str, name: str, is_admin: bool = False) -> Dict:
        """Cria um novo usuário"""
        if email in self.users:
            raise ValueError(f"Usuário com email {email} já existe")
        
        user_id = secrets.token_hex(8)
        self.users[email] = {
            'id': user_id,
            'email': email,
            'password': self._hash_password(password),
            'name': name,
            'is_admin': is_admin,
            'created_at': datetime.now().isoformat(),
            'last_login': None
        }
        
        self._save_users()
        
        # Retorna usuário sem a senha
        user_data = self.users[email].copy()
        user_data.pop('password')
        return user_data
    
    def authenticate_user(self, email: str, password: str) -> Optional[Dict]:
        """Autentica um usuário com email e senha"""
        if email not in self.users:
            return None
        
        user = self.users[email]
        if not self._verify_password(user['password'], password):
            return None
        
        # Atualiza último login
        self.users[email]['last_login'] = datetime.now().isoformat()
        self._save_users()
        
        # Retorna usuário sem a senha
        user_data = user.copy()
        user_data.pop('password')
        return user_data
    
    def get_user_by_email(self, email: str) -> Optional[Dict]:
        """Obtém um usuário pelo email"""
        if email not in self.users:
            return None
        
        # Retorna usuário sem a senha
        user_data = self.users[email].copy()
        user_data.pop('password')
        return user_data
    
    def update_user(self, email: str, data: Dict) -> Optional[Dict]:
        """Atualiza dados de um usuário"""
        if email not in self.users:
            return None
        
        user = self.users[email]
        
        # Atualiza campos permitidos
        if 'name' in data:
            user['name'] = data['name']
        
        if 'is_admin' in data:
            user['is_admin'] = data['is_admin']
        
        if 'password' in data:
            user['password'] = self._hash_password(data['password'])
        
        self._save_users()
        
        # Retorna usuário sem a senha
        user_data = user.copy()
        user_data.pop('password')
        return user_data
    
    def delete_user(self, email: str) -> bool:
        """Remove um usuário"""
        if email not in self.users:
            return False
        
        # Não permite remover o último administrador
        if self.users[email]['is_admin'] and self._count_admins() <= 1:
            raise ValueError("Não é possível remover o último administrador")
        
        del self.users[email]
        self._save_users()
        return True
    
    def list_users(self) -> List[Dict]:
        """Lista todos os usuários"""
        users_list = []
        for email, user in self.users.items():
            user_data = user.copy()
            user_data.pop('password')  # Remove senha por segurança
            users_list.append(user_data)
        
        return users_list
    
    def _count_admins(self) -> int:
        """Conta o número de administradores"""
        return sum(1 for user in self.users.values() if user['is_admin'])

# Instância global para uso em toda a aplicação
user_manager = UserManager()