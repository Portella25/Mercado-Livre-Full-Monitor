'use client';

import { useState, useEffect } from 'react';
import { FaKey, FaSync, FaPlus, FaTrash, FaEdit, FaSave, FaTimes } from 'react-icons/fa';
import Header from '@/components/Header';
import { getAuthUrl, exchangeCodeForToken, refreshToken } from '@/services/authService';

interface Token {
  id: string;
  name: string;
  token: string;
  refresh_token: string;
  expires_at: string;
  created_at: string;
}

export default function TokensPage() {
  const [tokens, setTokens] = useState<Token[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [editingToken, setEditingToken] = useState<Token | null>(null);
  const [newTokenName, setNewTokenName] = useState('');
  const [isAddingToken, setIsAddingToken] = useState(false);

  // Função para carregar os tokens
  const loadTokens = async () => {
    setLoading(true);
    setError(null);
    try {
      // Simulação de carregamento de tokens - em uma implementação real, isso viria da API
      const mockTokens: Token[] = [
        {
          id: '1',
          name: 'Token Principal',
          token: 'APP_USR-123456789-012345-67890123-4567890123',
          refresh_token: 'TG-1234567890123456789012',
          expires_at: new Date(Date.now() + 6 * 30 * 24 * 60 * 60 * 1000).toISOString(), // 6 meses no futuro
          created_at: new Date().toISOString()
        }
      ];
      
      setTokens(mockTokens);
    } catch (err) {
      setError('Erro ao carregar tokens. Por favor, tente novamente.');
      console.error('Erro ao carregar tokens:', err);
    } finally {
      setLoading(false);
    }
  };

  // Carregar tokens ao montar o componente
  useEffect(() => {
    loadTokens();
  }, []);

  // Função para obter novo token
  const handleGetNewToken = async () => {
    try {
      // Em uma implementação real, isso redirecionaria para a página de autorização do Mercado Livre
      const authUrl = await getAuthUrl();
      window.open(authUrl, '_blank');
    } catch (err) {
      setError('Erro ao obter URL de autorização. Por favor, tente novamente.');
      console.error('Erro ao obter URL de autorização:', err);
    }
  };

  // Função para atualizar token
  const handleRefreshToken = async (tokenId: string) => {
    try {
      const tokenToRefresh = tokens.find(t => t.id === tokenId);
      if (!tokenToRefresh) return;

      // Em uma implementação real, isso chamaria a API para atualizar o token
      const refreshedToken = {
        ...tokenToRefresh,
        token: `APP_USR-${Math.random().toString(36).substring(2, 15)}`,
        refresh_token: `TG-${Math.random().toString(36).substring(2, 15)}`,
        expires_at: new Date(Date.now() + 6 * 30 * 24 * 60 * 60 * 1000).toISOString() // 6 meses no futuro
      };

      setTokens(tokens.map(t => t.id === tokenId ? refreshedToken : t));
    } catch (err) {
      setError('Erro ao atualizar token. Por favor, tente novamente.');
      console.error('Erro ao atualizar token:', err);
    }
  };

  // Função para excluir token
  const handleDeleteToken = (tokenId: string) => {
    if (window.confirm('Tem certeza que deseja excluir este token?')) {
      // Em uma implementação real, isso chamaria a API para excluir o token
      setTokens(tokens.filter(t => t.id !== tokenId));
    }
  };

  // Função para iniciar edição de token
  const handleEditToken = (token: Token) => {
    setEditingToken(token);
    setNewTokenName(token.name);
  };

  // Função para salvar edição de token
  const handleSaveEdit = () => {
    if (!editingToken) return;
    
    // Em uma implementação real, isso chamaria a API para atualizar o nome do token
    const updatedTokens = tokens.map(t => 
      t.id === editingToken.id ? { ...t, name: newTokenName } : t
    );
    
    setTokens(updatedTokens);
    setEditingToken(null);
    setNewTokenName('');
  };

  // Função para cancelar edição
  const handleCancelEdit = () => {
    setEditingToken(null);
    setNewTokenName('');
  };

  // Função para adicionar novo token manualmente
  const handleAddToken = () => {
    setIsAddingToken(true);
    setNewTokenName('Novo Token');
  };

  // Função para salvar novo token
  const handleSaveNewToken = () => {
    // Em uma implementação real, isso chamaria a API para adicionar o token
    const newToken: Token = {
      id: Date.now().toString(),
      name: newTokenName,
      token: 'APP_USR-000000000-000000-00000000-0000000000',
      refresh_token: 'TG-0000000000000000000000',
      expires_at: new Date(Date.now() + 6 * 30 * 24 * 60 * 60 * 1000).toISOString(),
      created_at: new Date().toISOString()
    };
    
    setTokens([...tokens, newToken]);
    setIsAddingToken(false);
    setNewTokenName('');
  };

  // Função para cancelar adição de novo token
  const handleCancelAddToken = () => {
    setIsAddingToken(false);
    setNewTokenName('');
  };

  // Formatar data
  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return new Intl.DateTimeFormat('pt-BR', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    }).format(date);
  };

  // Verificar se o token está expirado
  const isTokenExpired = (expiresAt: string) => {
    return new Date(expiresAt) < new Date();
  };

  // Mascarar token para exibição
  const maskToken = (token: string) => {
    if (token.length <= 10) return '********';
    return token.substring(0, 5) + '...' + token.substring(token.length - 5);
  };

  return (
    <main className="min-h-screen">
      <Header />
      
      <div className="container mx-auto px-4 py-8">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-2xl font-bold text-ml-dark-blue dark:text-ml-yellow">Gerenciamento de Tokens</h1>
          
          <div className="flex space-x-4">
            <button 
              onClick={handleGetNewToken}
              className="btn-primary flex items-center"
            >
              <FaKey className="mr-2" />
              Obter Novo Token
            </button>
            
            <button 
              onClick={handleAddToken}
              className="btn-secondary flex items-center"
              disabled={isAddingToken}
            >
              <FaPlus className="mr-2" />
              Adicionar Token
            </button>
          </div>
        </div>
        
        {error && (
          <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
            {error}
          </div>
        )}
        
        {loading ? (
          <div className="text-center py-8">
            <FaSync className="animate-spin text-ml-dark-blue dark:text-ml-yellow text-3xl mx-auto mb-2" />
            <p>Carregando tokens...</p>
          </div>
        ) : (
          <div className="card">
            {tokens.length === 0 && !isAddingToken ? (
              <div className="text-center py-8 text-ml-yellow">
                <p>Nenhum token encontrado. Clique em "Obter Novo Token" para começar.</p>
              </div>
            ) : (
              <div className="overflow-x-auto">
                <table className="min-w-full divide-y divide-ml-yellow">
                  <thead className="bg-blue-900">
                    <tr>
                      <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                        Nome
                      </th>
                      <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                        Token
                      </th>
                      <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                        Refresh Token
                      </th>
                      <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                        Expira em
                      </th>
                      <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                        Criado em
                      </th>
                      <th scope="col" className="px-6 py-3 text-right text-xs font-medium text-ml-yellow uppercase tracking-wider">
                        Ações
                      </th>
                    </tr>
                  </thead>
                  <tbody className="bg-ml-dark-blue divide-y divide-ml-yellow">
                    {isAddingToken && (
                      <tr>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <input
                            type="text"
                            className="input-field"
                            value={newTokenName}
                            onChange={(e) => setNewTokenName(e.target.value)}
                            placeholder="Nome do token"
                          />
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                          Será gerado
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                          Será gerado
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                          -
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                          -
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                          <div className="flex items-center justify-end space-x-2">
                            <button
                              onClick={handleSaveNewToken}
                              className="text-green-500 hover:text-green-700"
                              title="Salvar"
                            >
                              <FaSave />
                            </button>
                            <button
                              onClick={handleCancelAddToken}
                              className="text-red-500 hover:text-red-700"
                              title="Cancelar"
                            >
                              <FaTimes />
                            </button>
                          </div>
                        </td>
                      </tr>
                    )}
                    
                    {tokens.map((token) => (
                      <tr key={token.id} className="hover:bg-blue-800 transition-colors duration-150">
                        <td className="px-6 py-4 whitespace-nowrap">
                          {editingToken?.id === token.id ? (
                            <input
                              type="text"
                              className="input-field"
                              value={newTokenName}
                              onChange={(e) => setNewTokenName(e.target.value)}
                            />
                          ) : (
                            <div className="text-sm font-medium text-white">{token.name}</div>
                          )}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                          {maskToken(token.token)}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                          {maskToken(token.refresh_token)}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap">
                          <span className={`px-2 inline-flex text-xs leading-5 font-semibold rounded-full ${isTokenExpired(token.expires_at) ? 'bg-red-100 text-red-800' : 'bg-green-100 text-green-800'}`}>
                            {formatDate(token.expires_at)}
                          </span>
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                          {formatDate(token.created_at)}
                        </td>
                        <td className="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                          {editingToken?.id === token.id ? (
                            <div className="flex items-center justify-end space-x-2">
                              <button
                                onClick={handleSaveEdit}
                                className="text-green-500 hover:text-green-700"
                                title="Salvar"
                              >
                                <FaSave />
                              </button>
                              <button
                                onClick={handleCancelEdit}
                                className="text-red-500 hover:text-red-700"
                                title="Cancelar"
                              >
                                <FaTimes />
                              </button>
                            </div>
                          ) : (
                            <div className="flex items-center justify-end space-x-2">
                              <button
                                onClick={() => handleRefreshToken(token.id)}
                                className="text-ml-yellow hover:text-yellow-400"
                                title="Atualizar token"
                              >
                                <FaSync />
                              </button>
                              <button
                                onClick={() => handleEditToken(token)}
                                className="text-ml-yellow hover:text-yellow-400"
                                title="Editar nome"
                              >
                                <FaEdit />
                              </button>
                              <button
                                onClick={() => handleDeleteToken(token.id)}
                                className="text-red-500 hover:text-red-700"
                                title="Excluir token"
                              >
                                <FaTrash />
                              </button>
                            </div>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </div>
        )}
      </div>
    </main>
  );
}