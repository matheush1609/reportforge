# ReportForge

ReportForge is a small project built to study asynchronous processing with FastAPI.

The idea is simple: instead of making the user wait for a heavy report to be generated, the API starts the job in the background, returns an identifier, and allows the client to track progress until the file is ready for download.

## Features

* Background report generation
* Progress tracking
* CSV export
* File download endpoint
* Modular architecture for future expansion

## Running locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Current stack

* Python
* FastAPI
* Pydantic
* BackgroundTasks
* Pytest

## Future ideas

* MongoDB persistence
* Redis integration
* Celery workers
* WebSocket updates
* JWT authentication
* Expiring download links

---

# Português

O ReportForge é um projeto criado para estudar processamento assíncrono com FastAPI.

A proposta é simples: em vez de fazer o usuário esperar a geração de um relatório pesado, a API inicia o processamento em segundo plano, retorna um identificador e permite acompanhar o progresso até que o arquivo esteja disponível para download.

## Funcionalidades

* Geração de relatórios em segundo plano
* Acompanhamento de progresso
* Exportação em CSV
* Endpoint para download
* Arquitetura preparada para futuras melhorias

## Executando localmente

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Documentação da API:

```text
http://127.0.0.1:8000/docs
```

## Tecnologias

* Python
* FastAPI
* Pydantic
* BackgroundTasks
* Pytest

## Próximos passos

* Persistência com MongoDB
* Integração com Redis
* Workers com Celery
* Atualizações via WebSocket
* Autenticação JWT
* Links temporários para download

```
```
