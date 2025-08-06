import os
import sys
import json
from datetime import datetime

# Adiciona o diretório atual ao path para importar os módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importa os serviços necessários
from services.excel_handler import excel_handler
from core.monitor import Monitor
from services.rate_limiter import RateLimiter

def main():
    # Inicializa o rate limiter (já está sendo importado globalmente)
    # Não é necessário criar uma nova instância
    
    # Inicializa o monitor
    monitor = Monitor()
    
    # Obtém o status atual do monitor
    status = monitor.get_status()
    print("\nStatus do monitoramento:")
    print(json.dumps(status, indent=4))
    
    # Lista os relatórios disponíveis
    reports = excel_handler.list_reports()
    
    print(f"\nRelatórios disponíveis ({len(reports)}):")
    if not reports:
        print("Nenhum relatório encontrado.")
    else:
        # Formata a saída como uma tabela
        print("{:<30} {:<15} {:<20} {:<10}".format(
            "Nome do arquivo", "Tipo", "Data de criação", "Tamanho"))
        print("-" * 80)
        
        for report in reports:
            print("{:<30} {:<15} {:<20} {:<10}".format(
                report["filename"], 
                report.get("type", "Desconhecido"),
                report["created_at"], 
                report["size_formatted"]))

if __name__ == "__main__":
    main()