import os
import time
import logging
from datetime import datetime
import threading
import json

# Modificando imports para execução local
from services.ml_api_client import ml_api_client
from services.excel_handler import excel_handler
from services.rate_limiter import rate_limiter

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('monitor')

class Monitor:
    def __init__(self):
        self.running = False
        self.progress = 0
        self.status = "idle"
        self.message = ""
        self.current_task = None
        self.lock = threading.Lock()
        logger.info("Monitor initialized")
    
    def run(self, file_path):
        """Executa o monitoramento de produtos a partir de um arquivo Excel"""
        # Verifica se já está em execução
        with self.lock:
            if self.running:
                logger.warning("Monitor is already running")
                return {
                    "success": False,
                    "message": "Monitor is already running",
                    "status": self.status
                }
            
            self.running = True
            self.progress = 0
            self.status = "starting"
            self.message = "Iniciando monitoramento..."
        
        # Inicia o monitoramento em uma thread separada
        self.current_task = threading.Thread(target=self._run_monitoring, args=(file_path,))
        self.current_task.daemon = True
        self.current_task.start()
        
        return {
            "success": True,
            "message": "Monitoramento iniciado",
            "status": self.status
        }
    
    def _run_monitoring(self, file_path):
        """Executa o monitoramento em uma thread separada"""
        try:
            # Atualiza o status
            with self.lock:
                self.status = "reading_file"
                self.message = "Lendo arquivo de entrada..."
            
            # Lê os IDs de produtos do arquivo Excel
            product_ids = excel_handler.read_product_ids(file_path)
            
            if not product_ids:
                with self.lock:
                    self.status = "error"
                    self.message = "Erro ao ler arquivo de entrada"
                    self.running = False
                logger.error(f"Failed to read product IDs from {file_path}")
                return
            
            # Atualiza o status
            with self.lock:
                self.status = "processing"
                self.message = f"Processando {len(product_ids)} produtos..."
                self.progress = 0
            
            # Processa cada produto
            results = []
            total_products = len(product_ids)
            
            for i, product_id in enumerate(product_ids):
                # Atualiza o progresso
                with self.lock:
                    self.progress = int((i / total_products) * 100)
                    self.message = f"Processando produto {i+1} de {total_products}: {product_id}"
                
                # Obtém o status de fulfillment do produto
                try:
                    status = ml_api_client.get_fulfillment_status(product_id)
                    
                    # Formata o resultado para o relatório
                    if "error" in status:
                        result = {
                            "product_id": product_id,
                            "status": "error",
                            "error_message": status.get("message", "Unknown error"),
                            "error_code": status.get("status", 500),
                            "checked_at": datetime.now().isoformat()
                        }
                    else:
                        result = {
                            "product_id": product_id,
                            "status": "success",
                            "inventory_status": status.get("fulfillment", {}).get("inventory_status", "unknown"),
                            "available_quantity": status.get("available_quantity", 0),
                            "warehouse_id": status.get("fulfillment", {}).get("warehouse_id", "unknown"),
                            "checked_at": datetime.now().isoformat()
                        }
                    
                    results.append(result)
                    
                except Exception as e:
                    logger.error(f"Error processing product {product_id}: {str(e)}")
                    results.append({
                        "product_id": product_id,
                        "status": "error",
                        "error_message": str(e),
                        "checked_at": datetime.now().isoformat()
                    })
                
                # Pequena pausa para não sobrecarregar o sistema
                time.sleep(0.01)
            
            # Atualiza o status
            with self.lock:
                self.status = "saving_report"
                self.message = "Salvando relatório..."
                self.progress = 95
            
            # Gera um nome para o relatório
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            # Verifica se openpyxl está disponível para decidir o formato
            try:
                import openpyxl
                filename = f"fulfillment_report_{timestamp}.xlsx"
            except ImportError:
                filename = f"fulfillment_report_{timestamp}.csv"
            
            # Salva o relatório
            report_path = excel_handler.save_report(results, filename)
            
            if not report_path:
                with self.lock:
                    self.status = "error"
                    self.message = "Erro ao salvar relatório"
                    self.running = False
                logger.error("Failed to save report")
                return
            
            # Atualiza o status final
            with self.lock:
                self.status = "completed"
                self.message = f"Monitoramento concluído. Relatório salvo em {os.path.basename(report_path)}"
                self.progress = 100
                self.running = False
            
            logger.info(f"Monitoring completed. Report saved to {report_path}")
        
        except Exception as e:
            logger.error(f"Error during monitoring: {str(e)}")
            with self.lock:
                self.status = "error"
                self.message = f"Erro durante o monitoramento: {str(e)}"
                self.running = False
    
    def get_status(self):
        """Retorna o status atual do monitoramento"""
        with self.lock:
            return {
                "running": self.running,
                "status": self.status,
                "message": self.message,
                "progress": self.progress
            }
    
    def stop(self):
        """Para o monitoramento em execução"""
        with self.lock:
            if not self.running:
                return {
                    "success": False,
                    "message": "Monitor is not running"
                }
            
            self.running = False
            self.status = "stopped"
            self.message = "Monitoramento interrompido pelo usuário"
        
        logger.info("Monitoring stopped by user")
        return {
            "success": True,
            "message": "Monitoramento interrompido"
        }

# Instância global para uso em toda a aplicação
monitor = Monitor()