'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { toast } from 'react-toastify';
import { FaUpload, FaPlay, FaStop, FaDownload, FaSignOutAlt } from 'react-icons/fa';
import { startMonitor, stopMonitor, getMonitorStatus, listReports, downloadReport } from '@/services/monitorService';
import Header from '@/components/Header';
import StatusCard from '@/components/StatusCard';
import ReportList from '@/components/ReportList';
import FileUpload from '@/components/FileUpload';

export default function Dashboard() {
  // Componente já está usando as classes do Tailwind que suportam o tema escuro através das classes globais
  const router = useRouter();
  const [isLoading, setIsLoading] = useState(false);
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState({
    isRunning: false,
    progress: 0,
    processed: 0,
    total: 0,
    errors: 0,
    currentFile: '',
    startTime: null as Date | null,
    estimatedEndTime: null as Date | null,
  });
  const [reports, setReports] = useState<any[]>([]);

  useEffect(() => {
    // Carregar relatórios existentes
    fetchReports();

    // Verificar status do monitor
    checkStatus();

    // Configurar intervalo para verificar status
    const interval = setInterval(checkStatus, 5000);
    return () => clearInterval(interval);
  }, [router]);

  // Buscar relatórios
  const fetchReports = async () => {
    try {
      const data = await listReports();
      setReports(data.reports || []);
    } catch (error) {
      console.error('Erro ao buscar relatórios:', error);
    }
  };

  // Verificar status do monitor
  const checkStatus = async () => {
    try {
      const data = await getMonitorStatus();
      setStatus({
        isRunning: data.is_running,
        progress: data.progress,
        processed: data.processed_items,
        total: data.total_items,
        errors: data.error_count,
        currentFile: data.current_file,
        startTime: data.start_time ? new Date(data.start_time) : null,
        estimatedEndTime: data.estimated_end_time ? new Date(data.estimated_end_time) : null,
      });

      // Se o monitor terminou, atualizar a lista de relatórios
      if (data.is_running === false && data.progress === 100 && data.total_items > 0) {
        fetchReports();
      }
    } catch (error) {
      console.error('Erro ao verificar status:', error);
    }
  };

  // Manipular upload de arquivo
  const handleFileChange = (selectedFile: File | null) => {
    setFile(selectedFile);
  };

  // Iniciar monitoramento
  const handleStartMonitor = async () => {
    if (!file) {
      toast.error('Selecione um arquivo Excel para iniciar o monitoramento.');
      return;
    }

    setIsLoading(true);
    try {
      const formData = new FormData();
      formData.append('file', file);
      
      const response = await startMonitor(formData);
      if (response.success) {
        toast.success('Monitoramento iniciado com sucesso!');
        setFile(null);
        await checkStatus();
      } else {
        throw new Error(response.message || 'Erro ao iniciar monitoramento');
      }
    } catch (error: any) {
      console.error('Erro ao iniciar monitoramento:', error);
      toast.error(error.message || 'Falha ao iniciar monitoramento. Tente novamente.');
    } finally {
      setIsLoading(false);
    }
  };

  // Parar monitoramento
  const handleStopMonitor = async () => {
    setIsLoading(true);
    try {
      const response = await stopMonitor();
      if (response.success) {
        toast.success('Monitoramento interrompido com sucesso!');
        await checkStatus();
      } else {
        throw new Error(response.message || 'Erro ao parar monitoramento');
      }
    } catch (error: any) {
      console.error('Erro ao parar monitoramento:', error);
      toast.error(error.message || 'Falha ao parar monitoramento. Tente novamente.');
    } finally {
      setIsLoading(false);
    }
  };

  // Baixar relatório
  const handleDownloadReport = async (reportName: string) => {
    try {
      await downloadReport(reportName);
      toast.success('Download iniciado!');
    } catch (error) {
      console.error('Erro ao baixar relatório:', error);
      toast.error('Falha ao baixar relatório. Tente novamente.');
    }
  };

  // Função removida: Logout

  return (
    <div className="min-h-screen">
      <Header />

      <main className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <StatusCard 
            status={status} 
            isLoading={isLoading} 
          />
          
          <div className="card col-span-1 md:col-span-2">
            <h2 className="text-xl font-bold mb-4 text-ml-dark-blue dark:text-ml-yellow">Iniciar Monitoramento</h2>
            
            <FileUpload 
              onFileChange={handleFileChange} 
              selectedFile={file} 
              accept=".xlsx" 
              label="Selecione um arquivo Excel com IDs de produtos" 
            />
            
            <div className="flex space-x-4 mt-6">
              <button
                onClick={handleStartMonitor}
                disabled={!file || isLoading || status.isRunning}
                className={`btn-primary flex items-center ${(!file || isLoading || status.isRunning) ? 'opacity-50 cursor-not-allowed' : ''}`}
              >
                <FaPlay className="mr-2" />
                Iniciar
              </button>
              
              <button
                onClick={handleStopMonitor}
                disabled={!status.isRunning || isLoading}
                className={`btn-secondary flex items-center ${(!status.isRunning || isLoading) ? 'opacity-50 cursor-not-allowed' : ''}`}
              >
                <FaStop className="mr-2" />
                Parar
              </button>
            </div>
          </div>
        </div>

        <div className="card">
          <h2 className="text-xl font-bold mb-4 text-ml-dark-blue dark:text-ml-yellow">Relatórios Gerados</h2>
          <ReportList 
            reports={reports} 
            onDownload={handleDownloadReport} 
            onRefresh={fetchReports} 
          />
        </div>
      </main>
    </div>
  );
}