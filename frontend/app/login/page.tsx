'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Image from 'next/image';
import { toast } from 'react-toastify';
import { FaSignInAlt } from 'react-icons/fa';
import { loginWithCredentials, getAuthUrl } from '@/services/authService';

export default function Login() {
  const router = useRouter();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  // Verificar se já está autenticado
  useEffect(() => {
    const token = localStorage.getItem('ml_access_token');
    if (token) {
      router.push('/dashboard');
    }
  }, [router]);

  // Login com credenciais
  const handleCredentialsLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);

    try {
      const response = await loginWithCredentials(email, password);
      if (response.access_token) {
        localStorage.setItem('ml_access_token', response.access_token);
        localStorage.setItem('ml_refresh_token', response.refresh_token);
        localStorage.setItem('ml_user_email', email);
        toast.success('Login realizado com sucesso!');
        router.push('/dashboard');
      }
    } catch (error) {
      console.error('Erro ao fazer login:', error);
      toast.error('Falha ao fazer login. Verifique suas credenciais.');
    } finally {
      setIsLoading(false);
    }
  };

  // Login com OAuth2 do Mercado Livre
  const handleOAuthLogin = async () => {
    setIsLoading(true);
    try {
      const response = await getAuthUrl();
      if (response.auth_url) {
        window.location.href = response.auth_url;
      }
    } catch (error) {
      console.error('Erro ao obter URL de autenticação:', error);
      toast.error('Falha ao iniciar autenticação com Mercado Livre.');
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-ml-dark-blue">
      <div className="card max-w-md w-full bg-white">
        <div className="text-center mb-8">
          <div className="flex justify-center mb-4">
            <Image 
              src="/ml-logo.svg" 
              alt="Mercado Livre Logo" 
              width={150} 
              height={50} 
              priority
            />
          </div>
          <h1 className="text-2xl font-bold text-ml-dark-blue">Monitor de Produtos Full</h1>
          <p className="text-gray-700 mt-2">Faça login para acessar o sistema</p>
        </div>

        <form onSubmit={handleCredentialsLogin} className="space-y-4">
          <div>
            <label htmlFor="email" className="block text-sm font-medium text-ml-dark-blue mb-1">
              Email
            </label>
            <input
              id="email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="input-field"
              placeholder="seu.email@exemplo.com"
              required
            />
          </div>

          <div>
            <label htmlFor="password" className="block text-sm font-medium text-ml-dark-blue mb-1">
              Senha
            </label>
            <input
              id="password"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="input-field"
              placeholder="••••••••"
              required
            />
          </div>

          <div className="pt-2">
            <button
              type="submit"
              className="btn-primary w-full flex items-center justify-center"
              disabled={isLoading}
            >
              {isLoading ? (
                <span className="flex items-center">
                  <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  Entrando...
                </span>
              ) : (
                <span className="flex items-center">
                  <FaSignInAlt className="mr-2" />
                  Entrar
                </span>
              )}
            </button>
          </div>
        </form>

        <div className="mt-6">
          <div className="relative">
            <div className="absolute inset-0 flex items-center">
              <div className="w-full border-t border-ml-dark-blue/30"></div>
            </div>
            <div className="relative flex justify-center text-sm">
              <span className="px-2 bg-white text-ml-dark-blue">Ou continue com</span>
            </div>
          </div>

          <div className="mt-6">
            <button
              onClick={handleOAuthLogin}
              className="w-full flex justify-center py-2 px-4 border border-ml-yellow rounded-md shadow-sm bg-white text-sm font-medium text-ml-dark-blue hover:bg-ml-yellow/10 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-ml-yellow"
              disabled={isLoading}
            >
              <Image 
                src="/ml-icon.svg" 
                alt="Mercado Livre" 
                width={20} 
                height={20} 
                className="mr-2" 
              />
              Mercado Livre
            </button>
          </div>
        </div>

        <div className="mt-6 text-center text-sm text-ml-dark-blue/70">
          <p>Esta é uma aplicação de demonstração para monitoramento de produtos Mercado Envios Full.</p>
        </div>
      </div>
    </div>
  );
}