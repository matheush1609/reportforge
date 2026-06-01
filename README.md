# ReportForge

ReportForge is a FastAPI backend for asynchronous report generation. A client
requests a report, receives a unique identifier, tracks processing progress,
and downloads the generated CSV file when it is ready.

This initial version uses FastAPI `BackgroundTasks` to simulate asynchronous
work and stores report metadata in memory.

## Features

- Background CSV report generation
- Report status and progress tracking
- CSV file download
- Health check endpoint
- Thread-safe in-memory storage
- Automated API tests

## Architecture

```text
app/
|-- main.py                    # FastAPI application entry point
|-- models/report.py           # Pydantic request, response, and domain models
|-- routes/reports.py          # HTTP endpoints and dependency injection
|-- services/report_service.py # Business workflow and CSV generation
`-- storage/
    |-- base.py                # Repository abstraction
    `-- memory.py              # Thread-safe in-memory implementation

reports/                       # Generated CSV files
tests/                         # Automated tests
```

The repository abstraction allows the in-memory implementation to be replaced
with MongoDB or Redis later. The service layer can also delegate generation to
Celery workers without changing the API contract.

## Installation

Python 3.11 or later is recommended.

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux or macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies and run the application:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Interactive API documentation is available at `http://127.0.0.1:8000/docs`.

## API Endpoints

| Method | Endpoint                        | Description                       |
| ------ | ------------------------------- | --------------------------------- |
| GET    | `/health`                       | Check whether the service is live |
| POST   | `/reports`                      | Start report generation           |
| GET    | `/reports/{report_id}/status`   | Check status and progress          |
| GET    | `/reports/{report_id}/download` | Download a completed report        |

### Health Check

```bash
curl http://127.0.0.1:8000/health
```

```json
{
  "status": "ok",
  "service": "reportforge"
}
```

### Create a Report

```bash
curl -X POST http://127.0.0.1:8000/reports \
  -H "Content-Type: application/json" \
  -d '{"name": "monthly-sales"}'
```

```json
{
  "report_id": "b7f3df47-8807-4a29-8876-bf8333bf13d7",
  "status": "pending"
}
```

### Check Progress

```bash
curl http://127.0.0.1:8000/reports/{report_id}/status
```

```json
{
  "status": "processing",
  "progress": 60
}
```

### Download a Report

```bash
curl -OJ http://127.0.0.1:8000/reports/{report_id}/download
```

The download endpoint returns `409 Conflict` until the report is complete and
its CSV file is available.

## Tests

```bash
pytest
```

## Roadmap

- Persist report metadata with MongoDB
- Store transient progress data in Redis
- Move report generation to Celery workers
- Add authentication and authorization
- Add report templates and richer input validation
- Store generated files in object storage
- Add observability, retries, and scheduled cleanup

---

# ReportForge em Português

O ReportForge é um backend desenvolvido com FastAPI para geração assíncrona de
relatórios. O cliente solicita um relatório, recebe um identificador único,
acompanha o progresso do processamento e baixa o arquivo CSV quando ele estiver
disponível.

Esta versão inicial utiliza `BackgroundTasks` do FastAPI para simular o
processamento assíncrono e armazena os metadados dos relatórios em memória.

## Funcionalidades

- Geração de relatórios CSV em segundo plano
- Acompanhamento do status e progresso do relatório
- Download do arquivo CSV
- Endpoint de verificação de saúde da aplicação
- Armazenamento em memória protegido para acesso concorrente
- Testes automatizados da API

## Arquitetura

```text
app/
|-- main.py                    # Ponto de entrada da aplicação FastAPI
|-- models/report.py           # Modelos Pydantic de domínio, entrada e saída
|-- routes/reports.py          # Endpoints HTTP e injeção de dependências
|-- services/report_service.py # Fluxo de negócio e geração do CSV
`-- storage/
    |-- base.py                # Abstração do repositório
    `-- memory.py              # Implementação em memória protegida por lock

reports/                       # Arquivos CSV gerados
tests/                         # Testes automatizados
```

A abstração do repositório permite substituir a implementação em memória por
MongoDB ou Redis futuramente. A camada de serviço também poderá delegar a
geração dos relatórios para workers do Celery sem alterar o contrato da API.

## Instalação

Recomenda-se utilizar Python 3.11 ou uma versão mais recente.

```bash
python -m venv .venv
```

Ative o ambiente virtual:

```bash
# Linux ou macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Instale as dependências e execute a aplicação:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A documentação interativa da API estará disponível em
`http://127.0.0.1:8000/docs`.

## Endpoints da API

| Método | Endpoint                        | Descrição                              |
| ------ | ------------------------------- | -------------------------------------- |
| GET    | `/health`                       | Verifica se o serviço está disponível  |
| POST   | `/reports`                      | Inicia a geração de um relatório       |
| GET    | `/reports/{report_id}/status`   | Consulta o status e o progresso         |
| GET    | `/reports/{report_id}/download` | Baixa um relatório concluído            |

### Verificação de Saúde

```bash
curl http://127.0.0.1:8000/health
```

```json
{
  "status": "ok",
  "service": "reportforge"
}
```

### Criar um Relatório

```bash
curl -X POST http://127.0.0.1:8000/reports \
  -H "Content-Type: application/json" \
  -d '{"name": "vendas-mensais"}'
```

```json
{
  "report_id": "b7f3df47-8807-4a29-8876-bf8333bf13d7",
  "status": "pending"
}
```

### Consultar o Progresso

```bash
curl http://127.0.0.1:8000/reports/{report_id}/status
```

```json
{
  "status": "processing",
  "progress": 60
}
```

### Baixar um Relatório

```bash
curl -OJ http://127.0.0.1:8000/reports/{report_id}/download
```

O endpoint de download retorna `409 Conflict` enquanto o relatório não estiver
concluído ou se o arquivo CSV não estiver disponível.

## Testes

```bash
pytest
```

## Próximas Melhorias

- Persistir os metadados dos relatórios com MongoDB
- Armazenar o progresso temporário no Redis
- Mover a geração dos relatórios para workers do Celery
- Adicionar autenticação e autorização
- Adicionar modelos de relatório e validações mais completas
- Armazenar arquivos gerados em object storage
- Adicionar observabilidade, novas tentativas e limpeza agendada
