import random
import json
import time
from datetime import datetime, timedelta
# Modificando imports para execução local
from services.rate_limiter import rate_limiter

# Simulação da API do Mercado Livre
class MLApiClient:
    def __init__(self, token=None):
        self.token = token
        self.base_url = "https://api.mercadolibre.com"
        # Dados fictícios para simulação
        self.mock_data = {
            # Produto com dados fixos para testes
            "MLAx111111111": {
                "id": "MLAx111111111",
                "title": "iPhone 13 Pro Max 256GB",
                "price": 1299.99,
                "available_quantity": 50,
                "shipping": {
                    "mode": "me2",
                    "methods": ["Standard", "Express"],
                    "tags": ["fulfillment"],
                    "status": "active"
                },
                "seller": {
                    "id": 12345678,
                    "nickname": "APPLE_OFFICIAL"
                },
                "attributes": [
                    {"id": "BRAND", "value_name": "Apple"},
                    {"id": "MODEL", "value_name": "iPhone 13 Pro Max"},
                    {"id": "COLOR", "value_name": "Graphite"}
                ],
                "status": "active",
                "fulfillment": {
                    "service_type": "fulfillment",
                    "inventory_status": "in_stock",
                    "logistic_type": "fulfillment",
                    "warehouse_id": "BRSP01"
                }
            },
            # Produto que simula erro
            "MLAx444444444": None
        }
        
        # Nomes de produtos para geração aleatória
        self.product_names = [
            "Smart TV 4K 55 polegadas", "Notebook Gamer 16GB RAM", 
            "Fone de Ouvido Bluetooth", "Smartphone Android 128GB", 
            "Console de Videogame", "Câmera DSLR Profissional", 
            "Tablet 10 polegadas", "Monitor Ultrawide 34\"", 
            "Teclado Mecânico RGB", "Mouse Gamer 16000 DPI"
        ]
        
        # Marcas para geração aleatória
        self.brands = [
            "Samsung", "LG", "Sony", "Apple", "Xiaomi", 
            "Dell", "HP", "Asus", "Acer", "Lenovo"
        ]
        
        # Cores para geração aleatória
        self.colors = [
            "Preto", "Branco", "Prata", "Azul", "Vermelho", 
            "Verde", "Dourado", "Grafite", "Rosa", "Roxo"
        ]
        
        # Status de inventário para geração aleatória
        self.inventory_statuses = [
            "in_stock", "low_stock", "out_of_stock"
        ]
        
        # IDs de armazém para geração aleatória
        self.warehouse_ids = [
            "BRSP01", "BRRJ01", "BRPR01", "BRRS01", "BRMG01"
        ]
    
    def _generate_random_product(self, product_id):
        """Gera dados aleatórios para um produto"""
        price = round(random.uniform(50, 2000), 2)
        available_quantity = random.randint(0, 100)
        
        # Determina status de inventário com base na quantidade
        if available_quantity == 0:
            inventory_status = "out_of_stock"
        elif available_quantity < 10:
            inventory_status = "low_stock"
        else:
            inventory_status = "in_stock"
        
        return {
            "id": product_id,
            "title": random.choice(self.product_names),
            "price": price,
            "available_quantity": available_quantity,
            "shipping": {
                "mode": "me2",
                "methods": ["Standard", "Express"],
                "tags": ["fulfillment"],
                "status": "active"
            },
            "seller": {
                "id": random.randint(10000, 99999),
                "nickname": f"SELLER_{random.randint(1000, 9999)}"
            },
            "attributes": [
                {"id": "BRAND", "value_name": random.choice(self.brands)},
                {"id": "MODEL", "value_name": f"Model {random.randint(1000, 9999)}"},
                {"id": "COLOR", "value_name": random.choice(self.colors)}
            ],
            "status": "active",
            "fulfillment": {
                "service_type": "fulfillment",
                "inventory_status": inventory_status,
                "logistic_type": "fulfillment",
                "warehouse_id": random.choice(self.warehouse_ids)
            }
        }
    
    def get_product(self, product_id):
        """Simula a obtenção de informações de um produto"""
        # Simula o rate limit
        rate_limiter.wait_if_needed()
        
        # Simula tempo de resposta da API
        time.sleep(random.uniform(0.05, 0.2))
        
        # Caso especial para simular erro
        if product_id == "MLAx444444444":
            return {
                "error": "not_found",
                "message": "Item not found",
                "status": 404
            }
        
        # Verifica se o produto está no mock_data
        if product_id in self.mock_data and self.mock_data[product_id] is not None:
            return self.mock_data[product_id]
        
        # Gera dados aleatórios para outros IDs
        return self._generate_random_product(product_id)
    
    def get_fulfillment_status(self, product_id):
        """Simula a obtenção do status de fulfillment de um produto"""
        # Simula o rate limit
        rate_limiter.wait_if_needed()
        
        # Simula tempo de resposta da API
        time.sleep(random.uniform(0.05, 0.2))
        
        # Caso especial para simular erro
        if product_id == "MLAx444444444":
            return {
                "error": "not_found",
                "message": "Item not found",
                "status": 404
            }
        
        # Obtém o produto
        product = self.get_product(product_id)
        if "error" in product:
            return product
        
        # Retorna apenas as informações de fulfillment
        return {
            "id": product_id,
            "fulfillment": product["fulfillment"],
            "available_quantity": product["available_quantity"],
            "updated_at": datetime.now().isoformat()
        }
    
    def get_inventory_report(self, product_ids):
        """Simula a obtenção de um relatório de inventário para múltiplos produtos"""
        results = []
        
        for product_id in product_ids:
            # Simula o rate limit para cada produto
            rate_limiter.wait_if_needed()
            
            # Simula tempo de resposta da API
            time.sleep(random.uniform(0.05, 0.2))
            
            status = self.get_fulfillment_status(product_id)
            results.append(status)
        
        return results

# Instância global para uso em toda a aplicação
ml_api_client = MLApiClient()