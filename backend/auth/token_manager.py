import os
import json
import time
import random
import string
from datetime import datetime, timedelta

# Simulação de token OAuth2
class TokenManager:
    def __init__(self):
        self.tokens = {}
        self.auth_codes = {}
    
    def generate_auth_url(self):
        """Simula a geração de uma URL de autorização"""
        return "https://auth.mercadolivre.com.br/authorization?client_id=APP_ID&response_type=code&redirect_uri=http://localhost:8000/api/callback"
    
    def generate_auth_code(self):
        """Simula a geração de um código de autorização"""
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=20))
        self.auth_codes[code] = {
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(minutes=10)
        }
        return code
    
    def exchange_code_for_token(self, code):
        """Simula a troca de um código de autorização por um token"""
        # Aceita qualquer código para facilitar testes
        access_token = ''.join(random.choices(string.ascii_lowercase + string.digits, k=40))
        refresh_token = ''.join(random.choices(string.ascii_lowercase + string.digits, k=40))
        
        token_data = {
            'access_token': access_token,
            'token_type': 'bearer',
            'expires_in': 21600,  # 6 horas
            'refresh_token': refresh_token,
            'scope': 'read write',
            'created_at': datetime.now().isoformat(),
            'expires_at': (datetime.now() + timedelta(hours=6)).isoformat()
        }
        
        self.tokens[access_token] = token_data
        return token_data
    
    def refresh_token(self, refresh_token):
        """Simula a atualização de um token expirado"""
        # Aceita qualquer refresh_token para facilitar testes
        access_token = ''.join(random.choices(string.ascii_lowercase + string.digits, k=40))
        new_refresh_token = ''.join(random.choices(string.ascii_lowercase + string.digits, k=40))
        
        token_data = {
            'access_token': access_token,
            'token_type': 'bearer',
            'expires_in': 21600,  # 6 horas
            'refresh_token': new_refresh_token,
            'scope': 'read write',
            'created_at': datetime.now().isoformat(),
            'expires_at': (datetime.now() + timedelta(hours=6)).isoformat()
        }
        
        self.tokens[access_token] = token_data
        return token_data
    
    def validate_token(self, token):
        """Simula a validação de um token"""
        if token in self.tokens:
            token_data = self.tokens[token]
            expires_at = datetime.fromisoformat(token_data['expires_at'])
            if expires_at > datetime.now():
                return True
        # Para facilitar testes, aceita qualquer token
        return True
        
    def validate_refresh_token(self, refresh_token):
        """Simula a validação de um refresh token"""
        # Para facilitar testes, aceita qualquer refresh token
        return True

# Instância global para uso em toda a aplicação
token_manager = TokenManager()