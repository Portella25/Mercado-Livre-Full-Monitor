import api from './api';


// Interface para o token
export interface Token {
  access_token: string;
  token_type: string;
  expires_in: number;
  refresh_token: string;
  scope?: string;
  user_id?: number;
}

// Login com credenciais
export const loginWithCredentials = async (email: string, password: string) => {
  try {
    const response = await api.post('/api/login', { email, password });
    return response.data;
  } catch (error: any) {
    console.error('Erro no login:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao fazer login');
  }
};

// Obter URL de autenticação OAuth2
export const getAuthUrl = async (): Promise<string> => {
  try {
    const response = await api.get('/api/authorize');
    return response.data.auth_url || response.data;
  } catch (error: any) {
    console.error('Erro ao obter URL de autenticação:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao obter URL de autenticação');
  }
};

// Trocar código por token (OAuth2)
export const exchangeCodeForToken = async (code: string): Promise<Token> => {
  try {
    const formData = new FormData();
    formData.append('code', code);
    const response = await api.post('/api/login', formData);
    
    // Extrair os tokens da resposta
    // O endpoint /api/login retorna os tokens dentro de um objeto 'token' quando usa código
    if (response.data.token) {
      return {
        access_token: response.data.token.access_token,
        refresh_token: response.data.token.refresh_token,
        token_type: response.data.token.token_type,
        expires_in: response.data.token.expires_in,
      };
    }
    
    return response.data;
  } catch (error: any) {
    console.error('Erro ao trocar código por token:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao processar autenticação');
  }
};

// Verificar status da autenticação
export const checkAuthStatus = async () => {
  try {
    const response = await api.get('/api/status');
    return response.data;
  } catch (error) {
    console.error('Erro ao verificar status de autenticação:', error);
    throw error;
  }
};

// Atualizar token usando refresh token
export const refreshToken = async (refreshToken: string): Promise<Token> => {
  try {
    const response = await api.post('/api/auth/refresh', { refresh_token: refreshToken });
    return response.data;
  } catch (error: any) {
    console.error('Erro ao atualizar token:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao atualizar token');
  }
};

// Salvar token no localStorage
export const saveToken = (token: Token): void => {
  if (typeof window !== 'undefined') {
    localStorage.setItem('ml_token', JSON.stringify(token));
  }
};

// Obter token do localStorage
export const getToken = (): Token | null => {
  if (typeof window === 'undefined') return null;
  
  const tokenStr = localStorage.getItem('ml_token');
  if (!tokenStr) return null;
  
  try {
    return JSON.parse(tokenStr) as Token;
  } catch (error) {
    console.error('Erro ao parsear token:', error);
    return null;
  }
};

// Remover token do localStorage
export const removeToken = (): void => {
  if (typeof window !== 'undefined') {
    localStorage.removeItem('ml_token');
  }
};

// Verificar se o token está expirado
export const isTokenExpired = (token: Token): boolean => {
  if (!token) return true;
  
  // Implementação simplificada - em um caso real, você precisaria armazenar
  // a data de expiração junto com o token ou calcular com base no expires_in
  return false;
};

export default api;