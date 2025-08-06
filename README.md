# App Web Monitor ML Fulfillment

Aplicação para monitoramento de produtos Mercado Envios Full, desenvolvida com Next.js 14+ (App Router) e FastAPI.

## Estrutura do Projeto

```
mercado_livre_full_monitor/
├── backend/               # API FastAPI
│   ├── api/               # Endpoints da API
│   ├── auth/              # Autenticação OAuth2
│   ├── config/            # Configurações
│   ├── core/              # Lógica de negócio
│   ├── services/          # Serviços (ML API, Excel, etc)
│   ├── main.py            # Ponto de entrada da API
│   └── requirements.txt   # Dependências Python
├── frontend/              # Aplicação Next.js
│   ├── app/               # Páginas da aplicação
│   │   ├── dashboard/     # Dashboard principal
│   │   └── login/         # Página de login
│   ├── components/        # Componentes React
│   ├── public/            # Arquivos estáticos
│   └── services/          # Serviços de API
├── input/                 # Diretório para arquivos de entrada
└── output/                # Diretório para relatórios gerados
```

## Funcionalidades

### Backend

- **Autenticação OAuth2 simulada**: Simula o fluxo de autenticação do Mercado Livre
- **Cliente API Mercado Livre simulado**: Simula chamadas à API do Mercado Livre
- **Manipulação de arquivos**: 
  - Leitura de IDs de produtos a partir de arquivos CSV, XLSX ou XLS
  - Geração de relatórios em formato CSV ou XLSX (dependendo das bibliotecas disponíveis)
- **Limitador de taxa**: Simula o limite de 1400 requisições por minuto
- **Orquestrador de monitoramento**: Gerencia o processo de monitoramento

### Frontend

- **Página de login**: Autenticação com credenciais ou OAuth2
- **Dashboard**: Interface para monitoramento de produtos
- **Upload de arquivos**: Suporte para arquivos Excel (.xlsx)
- **Exibição de status**: Progresso, estatísticas e tempo estimado
- **Lista de relatórios**: Visualização e download de relatórios gerados

## Requisitos

- Python 3.8+
- Node.js 18+
- npm ou yarn

### Bibliotecas Python

O sistema foi adaptado para funcionar com as seguintes opções de bibliotecas:

- Bibliotecas para manipulação de arquivos Excel (opcionais):
  - openpyxl (para arquivos .xlsx)
  - xlrd (para arquivos .xls)
- Módulo csv (padrão do Python, para arquivos .csv)

## Instalação

1. Clone o repositório:

```bash
git clone <url-do-repositorio>
cd mercado_livre_full_monitor
```

2. Instale as dependências:

```bash
npm run install:all
```

Ou instale manualmente:

```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install

# Raiz (para concurrently)
cd ..
npm install
```

## Execução

Para iniciar tanto o backend quanto o frontend simultaneamente:

```bash
npm run dev
```

Para iniciar separadamente:

```bash
# Backend
npm run dev:backend

# Frontend
npm run dev:frontend
```

### Scripts de Linha de Comando

Além da interface web, você pode usar os seguintes scripts Python para interagir com o sistema:

#### Iniciar Monitoramento

```bash
cd backend
python start_monitor.py -f ../input/seu_arquivo.csv
```

Opções disponíveis:
- `-f, --file`: Caminho para o arquivo de entrada (CSV, XLSX ou XLS)
- `-l, --list`: Lista os relatórios disponíveis
- `-w, --wait`: Tempo máximo de espera em segundos (padrão: 60)

#### Listar Relatórios

```bash
cd backend
python list_reports.py
```

ou

```bash
cd backend
python start_monitor.py -l
```

## Formato dos Relatórios

Os relatórios gerados contêm as seguintes informações para cada produto:

- `product_id`: ID do produto no Mercado Livre
- `status`: Status da consulta (success ou error)
- `inventory_status`: Status do inventário (in_stock, low_stock, out_of_stock)
- `available_quantity`: Quantidade disponível
- `warehouse_id`: ID do armazém
- `checked_at`: Data e hora da verificação
- `error_code`: Código de erro (se houver)
- `error_message`: Mensagem de erro (se houver)

## Acesso

- **Frontend**: http://localhost:3000
- **API Backend**: http://localhost:8000
- **Documentação da API**: http://localhost:8000/docs

## Observações

- Esta aplicação é uma simulação e não faz requisições reais à API do Mercado Livre
- Os dados gerados são fictícios para fins de demonstração
- O limite de taxa é simulado e não representa o limite real da API