import { FaSpinner, FaCheckCircle, FaExclamationTriangle } from 'react-icons/fa';

interface StatusProps {
  isRunning: boolean;
  progress: number;
  processed: number;
  total: number;
  errors: number;
  currentFile: string;
  startTime: Date | null;
  estimatedEndTime: Date | null;
}

interface StatusCardProps {
  status: StatusProps;
  isLoading: boolean;
}

export default function StatusCard({ status, isLoading }: StatusCardProps) {
  // Formatar data e hora
  const formatDateTime = (date: Date | null) => {
    if (!date) return 'N/A';
    return new Intl.DateTimeFormat('pt-BR', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      second: '2-digit',
    }).format(date);
  };

  // Calcular tempo restante
  const getRemainingTime = () => {
    if (!status.estimatedEndTime || !status.isRunning) return 'N/A';
    
    const now = new Date();
    const remaining = status.estimatedEndTime.getTime() - now.getTime();
    
    if (remaining <= 0) return 'Finalizando...';
    
    const minutes = Math.floor(remaining / 60000);
    const seconds = Math.floor((remaining % 60000) / 1000);
    
    return `${minutes}m ${seconds}s`;
  };

  return (
    <div className="card transition-colors duration-300">
      <h2 className="text-xl font-bold mb-4">Status do Monitoramento</h2>
      
      <div className="space-y-4">
        <div className="flex items-center">
          <div className="w-1/3 text-ml-yellow">Status:</div>
          <div className="w-2/3 font-medium flex items-center">
            {status.isRunning ? (
              <>
                <FaSpinner className="animate-spin text-ml-yellow mr-2" />
                <span className="text-ml-yellow">Em execução</span>
              </>
            ) : status.progress === 100 && status.total > 0 ? (
              <>
                <FaCheckCircle className="text-green-500 mr-2" />
                <span className="text-green-500">Concluído</span>
              </>
            ) : status.progress > 0 && status.progress < 100 ? (
              <>
                <FaExclamationTriangle className="text-amber-500 mr-2" />
                <span className="text-amber-500">Interrompido</span>
              </>
            ) : (
              <span className="text-ml-yellow">Inativo</span>
            )}
          </div>
        </div>

        <div className="flex items-center">
          <div className="w-1/3 text-ml-yellow">Progresso:</div>
          <div className="w-2/3">
            <div className="w-full bg-blue-900 rounded-full h-2.5">
              <div 
                className="bg-ml-yellow h-2.5 rounded-full" 
                style={{ width: `${status.progress}%` }}
              ></div>
            </div>
            <div className="text-sm mt-1 text-right text-ml-yellow">{status.progress}%</div>
          </div>
        </div>

        <div className="flex items-center">
          <div className="w-1/3 text-ml-yellow">Processados:</div>
          <div className="w-2/3 font-medium">
            {status.processed} / {status.total}
          </div>
        </div>

        <div className="flex items-center">
          <div className="w-1/3 text-ml-yellow">Erros:</div>
          <div className="w-2/3 font-medium">
            {status.errors > 0 ? (
              <span className="text-red-500">{status.errors}</span>
            ) : (
              <span>{status.errors}</span>
            )}
          </div>
        </div>

        {status.isRunning && status.currentFile && (
          <div className="flex items-center">
            <div className="w-1/3 text-ml-yellow">Arquivo:</div>
            <div className="w-2/3 font-medium truncate" title={status.currentFile}>
              {status.currentFile.split('/').pop()}
            </div>
          </div>
        )}

        {status.startTime && (
          <div className="flex items-center">
            <div className="w-1/3 text-ml-yellow">Início:</div>
            <div className="w-2/3 font-medium">
              {formatDateTime(status.startTime)}
            </div>
          </div>
        )}

        {status.isRunning && status.estimatedEndTime && (
          <>
            <div className="flex items-center">
              <div className="w-1/3 text-ml-yellow">Término est.:</div>
              <div className="w-2/3 font-medium">
                {formatDateTime(status.estimatedEndTime)}
              </div>
            </div>
            
            <div className="flex items-center">
              <div className="w-1/3 text-ml-yellow">Tempo rest.:</div>
              <div className="w-2/3 font-medium">
                {getRemainingTime()}
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
}