import os
from datetime import datetime
import logging
import csv

# Tente importar as bibliotecas Excel, mas não falhe se não estiverem disponíveis
try:
    import openpyxl
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False

try:
    import xlrd
    XLRD_AVAILABLE = True
except ImportError:
    XLRD_AVAILABLE = False

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('excel_handler')

class ExcelHandler:
    def __init__(self, input_dir="../input", output_dir="../output"):
        # Converte caminhos relativos para absolutos
        self.input_dir = os.path.abspath(input_dir)
        self.output_dir = os.path.abspath(output_dir)
        
        # Garante que os diretórios existam
        os.makedirs(self.input_dir, exist_ok=True)
        os.makedirs(self.output_dir, exist_ok=True)
        
        logger.info(f"Excel handler initialized with input_dir={self.input_dir}, output_dir={self.output_dir}")
    
    def read_product_ids(self, file_path):
        """Lê IDs de produtos de um arquivo Excel ou CSV"""
        try:
            # Verifica se o arquivo existe
            if not os.path.exists(file_path):
                logger.error(f"File not found: {file_path}")
                return None
            
            # Verifica a extensão do arquivo
            file_ext = os.path.splitext(file_path)[1].lower()
            
            # Lê o arquivo com base na extensão
            product_ids = []
            headers = []
            id_column_index = -1
            
            # Suporte para CSV
            if file_ext == '.csv':
                with open(file_path, 'r', newline='') as csvfile:
                    reader = csv.reader(csvfile)
                    # Lê os cabeçalhos (primeira linha)
                    try:
                        headers = next(reader)
                        headers = [h.lower() for h in headers]
                    except StopIteration:
                        logger.error(f"Empty CSV file: {file_path}")
                        return None
                    
                    # Encontra a coluna de ID
                    for i, header in enumerate(headers):
                        if 'id' in header:
                            id_column_index = i
                            break
                    
                    if id_column_index == -1:
                        logger.error(f"No ID column found in {file_path}")
                        return None
                    
                    # Lê os IDs de produtos (a partir da segunda linha)
                    for row in reader:
                        if len(row) > id_column_index and row[id_column_index]:
                            product_id = str(row[id_column_index])
                            if product_id.lower() != 'nan':
                                product_ids.append(product_id)
            
            # Suporte para XLSX se disponível
            elif file_ext == '.xlsx' and OPENPYXL_AVAILABLE:
                # Usa openpyxl para arquivos .xlsx
                workbook = openpyxl.load_workbook(file_path, read_only=True)
                sheet = workbook.active
                
                # Lê os cabeçalhos (primeira linha)
                for cell in sheet[1]:
                    headers.append(str(cell.value).lower() if cell.value else '')
                
                # Encontra a coluna de ID
                for i, header in enumerate(headers):
                    if 'id' in header:
                        id_column_index = i
                        break
                
                if id_column_index == -1:
                    logger.error(f"No ID column found in {file_path}")
                    return None
                
                # Lê os IDs de produtos (a partir da segunda linha)
                for row in list(sheet.rows)[1:]:
                    if len(row) > id_column_index and row[id_column_index].value:
                        product_id = str(row[id_column_index].value)
                        if product_id.lower() != 'nan':
                            product_ids.append(product_id)
                
                workbook.close()
            
            # Suporte para XLS se disponível
            elif file_ext == '.xls' and XLRD_AVAILABLE:
                # Usa xlrd para arquivos .xls
                workbook = xlrd.open_workbook(file_path)
                sheet = workbook.sheet_by_index(0)
                
                # Lê os cabeçalhos (primeira linha)
                for i in range(sheet.ncols):
                    header = str(sheet.cell_value(0, i)).lower()
                    headers.append(header)
                    if 'id' in header:
                        id_column_index = i
                
                if id_column_index == -1:
                    logger.error(f"No ID column found in {file_path}")
                    return None
                
                # Lê os IDs de produtos (a partir da segunda linha)
                for row_idx in range(1, sheet.nrows):
                    product_id = str(sheet.cell_value(row_idx, id_column_index))
                    if product_id and product_id.lower() != 'nan':
                        product_ids.append(product_id)
            
            else:
                logger.error(f"Unsupported file format or missing library: {file_ext}")
                return None
            
            logger.info(f"Read {len(product_ids)} product IDs from {file_path}")
            return product_ids
        
        except Exception as e:
            logger.error(f"Error reading Excel file {file_path}: {str(e)}")
            return None
    
    def save_report(self, data, filename=None):
        """Salva dados em um arquivo Excel ou CSV de relatório"""
        try:
            # Gera um nome de arquivo se não for fornecido
            if not filename:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                if OPENPYXL_AVAILABLE:
                    filename = f"fulfillment_report_{timestamp}.xlsx"
                else:
                    filename = f"fulfillment_report_{timestamp}.csv"
            
            # Verifica se há dados para salvar
            if not data or len(data) == 0:
                logger.warning("No data to save in report")
                # Cria um arquivo vazio com mensagem
                if filename.endswith('.csv'):
                    output_path = os.path.join(self.output_dir, filename)
                    with open(output_path, 'w', newline='') as csvfile:
                        writer = csv.writer(csvfile)
                        writer.writerow(["No data available"])
                else:
                    # Tenta usar Excel se disponível
                    if not OPENPYXL_AVAILABLE:
                        # Se não tiver openpyxl, converte para CSV
                        filename = filename.replace('.xlsx', '.csv')
                        output_path = os.path.join(self.output_dir, filename)
                        with open(output_path, 'w', newline='') as csvfile:
                            writer = csv.writer(csvfile)
                            writer.writerow(["No data available"])
                    else:
                        output_path = os.path.join(self.output_dir, filename)
                        workbook = openpyxl.Workbook()
                        sheet = workbook.active
                        sheet['A1'] = "No data available"
                        workbook.save(output_path)
                return output_path
            
            # Extrai os cabeçalhos (nomes das colunas)
            headers = list(data[0].keys())
            
            # Decide o formato com base na extensão e disponibilidade de bibliotecas
            if filename.endswith('.xlsx') and OPENPYXL_AVAILABLE:
                # Salva como Excel usando openpyxl
                output_path = os.path.join(self.output_dir, filename)
                
                # Cria um novo workbook e seleciona a planilha ativa
                workbook = openpyxl.Workbook()
                sheet = workbook.active
                
                # Adiciona os cabeçalhos
                for col_idx, header in enumerate(headers, 1):
                    sheet.cell(row=1, column=col_idx, value=header)
                
                # Adiciona os dados
                for row_idx, row_data in enumerate(data, 2):  # Começa da linha 2 (após os cabeçalhos)
                    for col_idx, header in enumerate(headers, 1):
                        sheet.cell(row=row_idx, column=col_idx, value=row_data.get(header, ""))
                
                # Salva o workbook
                workbook.save(output_path)
            else:
                # Se não for possível salvar como Excel, salva como CSV
                if not filename.endswith('.csv'):
                    filename = filename.replace('.xlsx', '.csv')
                    logger.info(f"openpyxl not available, saving as CSV instead: {filename}")
                
                output_path = os.path.join(self.output_dir, filename)
                
                # Salva como CSV
                with open(output_path, 'w', newline='') as csvfile:
                    # Coleta todos os possíveis cabeçalhos de todos os registros
                    all_headers = set()
                    for item in data:
                        all_headers.update(item.keys())
                    
                    # Usa todos os cabeçalhos encontrados
                    fieldnames = list(all_headers)
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    writer.writeheader()
                    writer.writerows(data)
            
            logger.info(f"Report saved to {output_path}")
            return output_path
        
        except Exception as e:
            logger.error(f"Error saving report: {str(e)}")
            return None
    
    def list_reports(self):
        """Lista todos os relatórios no diretório de saída"""
        try:
            # Verifica se o diretório existe
            if not os.path.exists(self.output_dir):
                logger.error(f"Output directory not found: {self.output_dir}")
                return []
            
            # Lista todos os arquivos Excel e CSV no diretório de saída
            reports = []
            for filename in os.listdir(self.output_dir):
                # Inclui arquivos Excel e CSV, mas ignora .gitkeep
                if filename.endswith(('.xlsx', '.xls', '.csv')) and filename != '.gitkeep':
                    file_path = os.path.join(self.output_dir, filename)
                    file_size = os.path.getsize(file_path)
                    file_time = os.path.getmtime(file_path)
                    file_time_str = datetime.fromtimestamp(file_time).strftime("%Y-%m-%d %H:%M:%S")
                    
                    # Determina o tipo de arquivo
                    if filename.endswith('.csv'):
                        file_type = 'CSV'
                    elif filename.endswith('.xlsx'):
                        file_type = 'XLSX'
                    elif filename.endswith('.xls'):
                        file_type = 'XLS'
                    else:
                        file_type = 'Unknown'
                    
                    reports.append({
                        "filename": filename,
                        "path": file_path,
                        "size": file_size,
                        "size_formatted": self._format_size(file_size),
                        "created_at": file_time_str,
                        "type": file_type
                    })
            
            # Ordena por data de criação (mais recente primeiro)
            reports.sort(key=lambda x: x["created_at"], reverse=True)
            
            logger.info(f"Found {len(reports)} reports in {self.output_dir}")
            return reports
        
        except Exception as e:
            logger.error(f"Error listing reports: {str(e)}")
            return []
    
    def _format_size(self, size_bytes):
        """Formata o tamanho do arquivo em uma string legível"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} TB"

# Instância global para uso em toda a aplicação
excel_handler = ExcelHandler()