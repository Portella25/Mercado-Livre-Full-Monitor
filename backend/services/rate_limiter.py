import time
from datetime import datetime, timedelta
import threading
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('rate_limiter')

class RateLimiter:
    def __init__(self, max_requests_per_minute=1400):
        self.max_requests_per_minute = max_requests_per_minute
        self.request_timestamps = []
        self.lock = threading.Lock()
        logger.info(f"Rate limiter initialized with {max_requests_per_minute} requests per minute")
    
    def wait_if_needed(self):
        """Verifica se o limite de taxa foi atingido e espera se necessário"""
        with self.lock:
            current_time = datetime.now()
            # Remove timestamps mais antigos que 1 minuto
            one_minute_ago = current_time - timedelta(minutes=1)
            self.request_timestamps = [ts for ts in self.request_timestamps if ts > one_minute_ago]
            
            # Verifica se o limite foi atingido
            if len(self.request_timestamps) >= self.max_requests_per_minute:
                # Calcula quanto tempo esperar
                oldest_timestamp = self.request_timestamps[0]
                wait_time = (oldest_timestamp + timedelta(minutes=1) - current_time).total_seconds()
                
                if wait_time > 0:
                    logger.warning(f"Rate limit reached. Waiting for {wait_time:.2f} seconds")
                    time.sleep(wait_time)
                    # Atualiza o tempo atual após a espera
                    current_time = datetime.now()
                    # Limpa timestamps antigos novamente
                    one_minute_ago = current_time - timedelta(minutes=1)
                    self.request_timestamps = [ts for ts in self.request_timestamps if ts > one_minute_ago]
            
            # Registra esta requisição
            self.request_timestamps.append(current_time)
            return len(self.request_timestamps)
    
    def get_current_rate(self):
        """Retorna a taxa atual de requisições por minuto"""
        with self.lock:
            current_time = datetime.now()
            one_minute_ago = current_time - timedelta(minutes=1)
            # Conta apenas timestamps dos últimos 60 segundos
            recent_requests = [ts for ts in self.request_timestamps if ts > one_minute_ago]
            return len(recent_requests)
    
    def reset(self):
        """Reseta o contador de requisições"""
        with self.lock:
            self.request_timestamps = []
            logger.info("Rate limiter reset")

# Instância global para uso em toda a aplicação
rate_limiter = RateLimiter(max_requests_per_minute=1400)