import api from './api';

// Iniciar monitoramento
export const startMonitor = async (formData: FormData) => {
  try {
    const response = await api.post('/monitor/start', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  } catch (error: any) {
    console.error('Erro ao iniciar monitoramento:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao iniciar monitoramento');
  }
};

// Parar monitoramento
export const stopMonitor = async () => {
  try {
    const response = await api.post('/monitor/stop');
    return response.data;
  } catch (error: any) {
    console.error('Erro ao parar monitoramento:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao parar monitoramento');
  }
};

// Obter status do monitoramento
export const getMonitorStatus = async () => {
  try {
    const response = await api.get('/monitor/status');
    return response.data;
  } catch (error: any) {
    console.error('Erro ao obter status do monitoramento:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao obter status do monitoramento');
  }
};

// Listar relatórios
export const listReports = async () => {
  try {
    const response = await api.get('/reports');
    return response.data;
  } catch (error: any) {
    console.error('Erro ao listar relatórios:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao listar relatórios');
  }
};

// Baixar relatório
export const downloadReport = async (reportName: string) => {
  try {
    const response = await api.get(`/reports/download/${reportName}`, {
      responseType: 'blob',
    });
    
    // Criar URL para o blob e iniciar download
    const url = window.URL.createObjectURL(new Blob([response.data]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', reportName);
    document.body.appendChild(link);
    link.click();
    link.remove();
    
    return true;
  } catch (error: any) {
    console.error('Erro ao baixar relatório:', error);
    throw new Error(error.response?.data?.detail || 'Erro ao baixar relatório');
  }
};