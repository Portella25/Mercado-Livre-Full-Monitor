from core.monitor import monitor
import os
import time

def check_and_print_status():
    status = monitor.get_status()
    print(f"Status do monitoramento: {status}")
    return status

if __name__ == '__main__':
    # Usar caminho relativo para o arquivo CSV
    input_file = os.path.join('..', 'input', 'produtos_teste.csv')
    print(f"Iniciando monitoramento com arquivo: {input_file}")
    result = monitor.run(input_file)
    print(f"Resultado do monitoramento: {result}")
    
    # Verificar status inicial
    check_and_print_status()
    
    # Aguardar e verificar status periodicamente
    max_wait_time = 60  # segundos
    interval = 5  # segundos
    waited = 0
    
    print(f"Aguardando conclusão do monitoramento (máximo {max_wait_time} segundos)...")
    while waited < max_wait_time:
        time.sleep(interval)
        waited += interval
        status = check_and_print_status()
        
        # Se o monitoramento foi concluído ou ocorreu um erro, sair do loop
        if not status['running'] or status['status'] in ['completed', 'error']:
            break
    
    # Verificar se há relatórios gerados
    output_dir = os.path.join('..', 'output')
    print(f"\nVerificando relatórios em: {output_dir}")
    if os.path.exists(output_dir):
        files = os.listdir(output_dir)
        print(f"Arquivos encontrados: {files}")
        
        # Verificar se há arquivos de relatório (excluindo .gitkeep)
        report_files = [f for f in files if f != '.gitkeep' and (f.endswith('.xlsx') or f.endswith('.csv'))]
        if report_files:
            print(f"Relatórios gerados: {report_files}")
        else:
            print("Nenhum relatório foi gerado.")
    else:
        print(f"Diretório de saída não encontrado: {output_dir}")