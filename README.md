# Índice
- [Sobre o Projeto](#sobre-o-projeto)
- [Arquitetura do projeto](#arquitetura-do-projeto)
- [Instalação e configuração](#instalação-e-configuração)
- [Execução](#execução)

# Sobre o projeto
Este projeto teve por objetivo demonstrar a construção de um pipeline ETL completo utilizando as melhores práticas de Engenharia de Dados com base no tutorial completo da [Luiza Vieira](https://www.youtube.com/watch?v=I8qPqbXQBDU).

# Arquitetura do projeto
![Arquitetura do projeto](arquitetura_de_dados_draw.png)

# Instalação e configuração

### Clone o repositório
```bash
git clone https://github.com/BrunoMatheus96/ProjetoBMSL-EngDados-Pipeline_ETL_Meteorologico.git
```

### Obtenha a API Key do OpenWeatherMap
1. Acesse [OpenWeatherMap](https://openweathermap.org/api)
2. Crie uma conta gratuita
3. Gere sua API Key no dashboard
4. Guarde sua chave para o próximo passo

### Configure as váriáveis de ambiente
Crie um arquivo `.env` dentro da pasta `config/`:

```bash
# config/.env

# OpenWeatherMap API
API_KEY='É a chave de API que você deve usar para autenticar suas solicitações. Você pega ela no https://openweathermap.org/'
DATABASE='nome no banco de dados criado no postgresql'
USER='nome do usuário criado no postgresql'
PASSWORD='senha do usuário criado no postgresql'
PORT='porta do banco de dados'
DB_HOST='host.docker.internal (host do banco de dados, se estiver rodando localmente use localhost, se estiver rodando em um container docker use host.docker.internal)'
AIRFLOW_UID='5000 por padrão'

# PostgreSQL (para testes locais)
user=airflow
password=airflow
database=airflow
```

> ⚠️ **IMPORTANTE**: Nunca commite o arquivo `.env` no Git!

### Inicialize o Ambiente Airflow

```bash
# Crie a estrutura de pastas necessária
mkdir -p ./dags ./logs ./plugins ./config ./data ./src ./notebooks

# Configure as permissões (Linux/Mac)
echo -e "AIRFLOW_UID=$(id -u)" > .env
```

### Inicie os Containers Docker

```bash

# Inicie todos os serviços
docker-compose up -d
```

Aguarde alguns minutos para todos os serviços iniciarem.

### Verifique se tudo está rodando

```bash
docker-compose ps
```

Você deve ver todos os serviços com status **`healthy`** ou **`running`**:
- airflow-apiserver
- airflow-scheduler
- airflow-worker
- airflow-triggerer
- postgres
- redis

# Execução
## 1️⃣ Acesse a Interface do Airflow

Abra seu navegador em: **http://localhost:8080**

**Credenciais padrão:**
- Username: `airflow`
- Password: `airflow`

### 2️⃣ Ative a DAG

1. Na interface do Airflow, localize a DAG chamada **`weather_pipeline`**
2. Clique no botão de **Acionar/Trigger** para ativá-la
3. A DAG está configurada para executar **a cada 1 hora**