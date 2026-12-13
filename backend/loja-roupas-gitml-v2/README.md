# Loja Roupas Gitml

Projeto criado pelo **GBIT NEXUS — AI Software Factory**.

Crie uma loja virtual de roupas com categorias, produtos, preços demonstrativos, carrinho e contato

## Estrutura

- `frontend/`: interface e experiência web.
- `backend/`: API Python/FastAPI, quando selecionada.
- `database/`: documentação dos dados, quando selecionada.
- `ARCHITECTURE.md`: plano e decisões da arquitetura.

## Executar o frontend React

```bash
cd frontend
npm install
npm run dev
```

Abra http://localhost:5173.

## Executar o backend FastAPI

```bash
cd backend
python -m venv .venv
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 4100
```

API: http://127.0.0.1:4100/health

Documentação: http://127.0.0.1:4100/docs

## Observação

Revise os dados, integrações, autenticação e segurança antes de utilizar em produção.
