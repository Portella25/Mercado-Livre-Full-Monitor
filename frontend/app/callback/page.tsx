'use client';

import { useEffect, useState } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';
import { toast } from 'react-toastify';
import { exchangeCodeForToken, saveToken } from '@/services/authService';
import { FaSpinner, FaExclamationTriangle } from 'react-icons/fa';

export default function Callback() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const code = searchParams.get('code');
    const error = searchParams.get('error');

    if (error) {
      setError('Autenticação negada ou cancelada.');
      setIsLoading(false);
      setTimeout(() => router.push('/tokens'), 3000);
      return;
    }

    if (!code) {
      setError('Código de autorização não encontrado.');
      setIsLoading(false);
      setTimeout(() => router.push('/tokens'), 3000);
      return;
    }

    const processCode = async () => {
      try {
        const tokenData = await exchangeCodeForToken(code);
        if (tokenData.access_token) {
          // Salvar token usando a função do serviço
          saveToken(tokenData);
          toast.success('Token obtido com sucesso!');
          router.push('/tokens');
        } else {
          throw new Error('Token não recebido');
        }
      } catch (error) {
        console.error('Erro ao trocar código por token:', error);
        setError('Falha ao completar autenticação. Tente novamente.');
        setIsLoading(false);
        setTimeout(() => router.push('/tokens'), 3000);
      }
    };

    processCode();
  }, [searchParams, router]);

  return (
    <div className="min-h-screen flex items-center justify-center bg-ml-dark-blue">
      <div className="card max-w-md w-full text-center p-8">
        {isLoading ? (
          <>
            <h1 className="text-2xl font-bold text-ml-dark-blue dark:text-ml-yellow mb-4">Autenticando...</h1>
            <div className="flex justify-center">
              <FaSpinner className="animate-spin text-4xl text-ml-yellow" />
            </div>
            <p className="mt-4 text-ml-yellow">Processando autenticação com Mercado Livre...</p>
          </>
        ) : (
          <>
            <h1 className="text-2xl font-bold text-red-600 mb-4">Erro de Autenticação</h1>
            <div className="flex justify-center mb-4">
              <FaExclamationTriangle className="text-4xl text-red-500" />
            </div>
            <p className="text-red-500 mb-4">{error}</p>
            <p className="text-ml-yellow">Redirecionando para a página de gerenciamento de tokens em alguns segundos...</p>
            <button 
              onClick={() => router.push('/tokens')} 
              className="btn-primary mt-4"
            >
              Ir para Gerenciamento de Tokens
            </button>
          </>
        )}
      </div>
    </div>
  );
}