# FastAPI + Docker + MongoDB CRUD

Este projeto implementa uma API CRUD simples utilizando **FastAPI**, **Docker** e **MongoDB**.

## Estrutura
- `docker-compose.yaml`: orquestra API + MongoDB
- `Dockerfile`: imagem da API
- `requirements.txt`: dependências
- `app/main.py`: ponto de entrada
- `app/routers/items.py`: rotas CRUD
- `app/database.py`: conexão com MongoDB
- `app/routers/health.py`: rota de healthcheck

## Como rodar
1. Clone o repositório
2. Execute:
   ```bash
   docker-compose up --build
   ```
3. API estará disponível em:
   ```
   http://localhost:8000
   ```
4. Documentação automática do Swagger:
   ```
   http://localhost:8000/docs
   ```

## Rotas principais
- `POST /items/` → cria item
- `GET /items/` → lista todos os itens
- `GET /items/{id}` → busca item por ID
- `PUT /items/{id}` → atualiza item
- `DELETE /items/{id}` → deleta item
