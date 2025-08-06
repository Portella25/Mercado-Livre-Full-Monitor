import { useState } from 'react';
import { FaDownload, FaSync, FaFileExcel, FaSearch } from 'react-icons/fa';

interface Report {
  name: string;
  created_at: string;
  size: number;
  product_count: number;
}

interface ReportListProps {
  reports: Report[];
  onDownload: (reportName: string) => void;
  onRefresh: () => void;
}

export default function ReportList({ reports, onDownload, onRefresh }: ReportListProps) {
  const [searchTerm, setSearchTerm] = useState('');
  const [isRefreshing, setIsRefreshing] = useState(false);

  // Filtrar relatórios com base no termo de pesquisa
  const filteredReports = reports.filter(report => 
    report.name.toLowerCase().includes(searchTerm.toLowerCase())
  );

  // Formatar tamanho do arquivo
  const formatFileSize = (bytes: number) => {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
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

  // Atualizar lista de relatórios
  const handleRefresh = async () => {
    setIsRefreshing(true);
    await onRefresh();
    setTimeout(() => setIsRefreshing(false), 500);
  };

  return (
    <div>
      <div className="flex flex-col md:flex-row justify-between items-start md:items-center mb-4 gap-4">
        <div className="relative w-full md:w-64">
          <div className="absolute inset-y-0 left-0 flex items-center pl-3 pointer-events-none">
            <FaSearch className="text-ml-dark-blue" />
          </div>
          <input
            type="text"
            className="input-field pl-10"
            placeholder="Buscar relatórios..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
        
        <button
          onClick={handleRefresh}
          className="btn-secondary flex items-center"
          disabled={isRefreshing}
        >
          <FaSync className={`mr-2 ${isRefreshing ? 'animate-spin' : ''}`} />
          Atualizar
        </button>
      </div>

      {filteredReports.length === 0 ? (
        <div className="text-center py-8 text-ml-yellow">
          {reports.length === 0 ? (
            <p>Nenhum relatório gerado ainda.</p>
          ) : (
            <p>Nenhum relatório encontrado para "{searchTerm}".</p>
          )}
        </div>
      ) : (
        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-ml-yellow">
            <thead className="bg-blue-900">
              <tr>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                  Nome do Relatório
                </th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                  Data de Criação
                </th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                  Tamanho
                </th>
                <th scope="col" className="px-6 py-3 text-left text-xs font-medium text-ml-yellow uppercase tracking-wider">
                  Produtos
                </th>
                <th scope="col" className="px-6 py-3 text-right text-xs font-medium text-ml-yellow uppercase tracking-wider">
                  Ações
                </th>
              </tr>
            </thead>
            <tbody className="bg-ml-dark-blue divide-y divide-ml-yellow">
              {filteredReports.map((report, index) => (
                <tr key={index} className="hover:bg-blue-800 transition-colors duration-150">
                  <td className="px-6 py-4 whitespace-nowrap">
                    <div className="flex items-center">
                      <FaFileExcel className="text-green-600 mr-2" />
                      <span className="text-sm font-medium text-white truncate max-w-xs" title={report.name}>
                        {report.name}
                      </span>
                    </div>
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                    {formatDate(report.created_at)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                    {formatFileSize(report.size)}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-sm text-ml-yellow">
                    {report.product_count}
                  </td>
                  <td className="px-6 py-4 whitespace-nowrap text-right text-sm font-medium">
                    <button
                      onClick={() => onDownload(report.name)}
                      className="text-ml-yellow hover:text-yellow-400 flex items-center ml-auto"
                      title="Baixar relatório"
                    >
                      <FaDownload className="mr-1" />
                      <span>Baixar</span>
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}