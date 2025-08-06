import os
import sys
import time
import argparse
from datetime import datetime

# Adiciona o diretório atual ao path para importar os módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Importa os serviços necessários
from services.excel_handler import excel_handler
from core.monitor import Monitor

def check_and_print_status(monitor, max_wait_seconds=60):
    """Verifica e imprime o status do monitoramento até que seja concluído ou ocorra um erro"""
    start_time = time.time()
    print("\nAguardando conclusão do monitoramento (máximo {} segundos)...".format(max_wait_seconds))
    
    while time.time() - start_time < max_wait_seconds:
        status = monitor.get_status()
        print(f"Status: {status['status']} | Progresso: {status['progress']}% | Mensagem: {status['message']}")
        
        # Verifica se o monitoramento foi concluído ou ocorreu um erro
        if not status['running']:
            if status['status'] == 'completed':
                print("\nMonitoramento concluído com sucesso!")
                return True
            elif status['status'] == 'error':
                print(f"\nErro no monitoramento: {status['message']}")
                return False
        
        # Aguarda antes de verificar novamente
        time.sleep(2)
    
    print("\nTempo máximo de espera excedido!")
    return False

def list_reports():
    """Lista os relatórios disponíveis"""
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

def main():
    # Configura o parser de argumentos
    parser = argparse.ArgumentParser(description='Inicia o monitoramento de produtos do Mercado Livre')
    parser.add_argument('-f', '--file', help='Caminho para o arquivo de entrada (CSV, XLSX ou XLS)', default='../input/produtos_teste.csv')
    parser.add_argument('-l', '--list', action='store_true', help='Lista os relatórios disponíveis')
    parser.add_argument('-w', '--wait', type=int, default=60, help='Tempo máximo de espera em segundos')
    
    args = parser.parse_args()
    
    # Se a opção -l/--list foi especificada, apenas lista os relatórios e sai
    if args.list:
        list_reports()
        return
    
    # Verifica se o arquivo de entrada existe
    if not os.path.exists(args.file):
        print(f"Erro: O arquivo {args.file} não existe!")
        return
    
    # Inicializa o monitor
    monitor = Monitor()
    
    # Inicia o monitoramento
    print(f"Iniciando monitoramento com arquivo: {args.file}")
    result = monitor.run(args.file)
    print(f"Resultado do monitoramento: {result}")
    
    # Verifica o status do monitoramento
    if result.get('success', False):
        # Aguarda a conclusão do monitoramento
        success = check_and_print_status(monitor, args.wait)
        
        # Lista os relatórios disponíveis
        if success:
            list_reports()
    else:
        print(f"Falha ao iniciar o monitoramento: {result.get('message', 'Erro desconhecido')}")

if __name__ == "__main__":
    main()