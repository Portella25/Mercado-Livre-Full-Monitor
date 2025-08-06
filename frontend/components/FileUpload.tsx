import { useRef, useState } from 'react';
import { FaUpload, FaFile, FaTimesCircle } from 'react-icons/fa';

interface FileUploadProps {
  onFileChange: (file: File | null) => void;
  selectedFile: File | null;
  accept: string;
  label: string;
}

export default function FileUpload({ onFileChange, selectedFile, accept, label }: FileUploadProps) {
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [dragActive, setDragActive] = useState(false);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (files && files.length > 0) {
      onFileChange(files[0]);
    }
  };

  const handleDrag = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    
    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      const file = e.dataTransfer.files[0];
      // Verificar se o arquivo é do tipo aceito
      if (accept.includes(file.name.split('.').pop()?.toLowerCase() || '')) {
        onFileChange(file);
      }
    }
  };

  const handleButtonClick = () => {
    fileInputRef.current?.click();
  };

  const handleRemoveFile = () => {
    onFileChange(null);
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  return (
    <div className="w-full">
      <div 
        className={`border-2 border-dashed rounded-lg p-6 text-center ${dragActive ? 'border-ml-yellow bg-ml-dark-blue/20' : 'border-ml-dark-blue'} text-white transition-colors duration-300`}
        onDragEnter={handleDrag}
        onDragOver={handleDrag}
        onDragLeave={handleDrag}
        onDrop={handleDrop}
      >
        {!selectedFile ? (
          <>
            <FaUpload className="mx-auto text-ml-yellow text-3xl mb-3" />
            <p className="mb-2 text-sm text-ml-yellow">
              <span className="font-semibold">{label}</span>
            </p>
            <p className="text-xs text-ml-yellow mb-4">
              Arraste e solte um arquivo aqui ou clique para selecionar
            </p>
            <button
              type="button"
              onClick={handleButtonClick}
              className="btn-primary text-sm py-1.5"
            >
              Selecionar Arquivo
            </button>
          </>
        ) : (
          <div className="flex items-center justify-between bg-blue-900 p-3 rounded-md transition-colors duration-300">
            <div className="flex items-center">
              <FaFile className="text-ml-yellow text-xl mr-3" />
              <div className="text-left">
                <p className="font-medium text-white truncate max-w-xs" title={selectedFile.name}>
                  {selectedFile.name}
                </p>
                <p className="text-xs text-ml-yellow">
                  {(selectedFile.size / 1024).toFixed(2)} KB
                </p>
              </div>
            </div>
            <button
              type="button"
              onClick={handleRemoveFile}
              className="text-ml-yellow hover:text-red-500 transition-colors"
              title="Remover arquivo"
            >
              <FaTimesCircle />
            </button>
          </div>
        )}
      </div>
      <input
        ref={fileInputRef}
        type="file"
        className="hidden"
        accept={accept}
        onChange={handleFileChange}
      />
    </div>
  );
}