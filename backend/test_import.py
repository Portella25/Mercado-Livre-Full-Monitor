try:
    import uvicorn
    print(f"Uvicorn importado com sucesso. Versão: {uvicorn.__version__}")
except ImportError as e:
    print(f"Erro ao importar uvicorn: {e}")

print("Script executado com sucesso.")