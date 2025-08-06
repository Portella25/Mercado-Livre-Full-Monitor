import sys
import os

print(f"Python executable: {sys.executable}")
print(f"Python version: {sys.version}")
print(f"Python path: {sys.path}")

# Verificar onde o pip está instalando os pacotes
pip_site_packages = os.path.join(os.path.dirname(sys.executable), 'Lib', 'site-packages')
print(f"Pip site-packages: {pip_site_packages}")
print(f"Este diretório existe: {os.path.exists(pip_site_packages)}")

# Verificar se o uvicorn está no site-packages
uvicorn_path = os.path.join(pip_site_packages, 'uvicorn')
print(f"Uvicorn path: {uvicorn_path}")
print(f"Uvicorn existe: {os.path.exists(uvicorn_path)}")