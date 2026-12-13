# GBIT NEXUS — AI Software Factory

Plataforma para transformar uma descrição em um plano de arquitetura e em um projeto inicial baixável.

## O que esta versão inclui

- Dashboard React + TypeScript + Vite com interface em português e inglês.
- Planejamento da ideia pela rota legada `POST /architect/plan` (mantida por compatibilidade).
- Geração e download do projeto pela rota oficial `POST /api/generator/create`.
- Seleção de saída: Full Stack (React + FastAPI), React + TypeScript, Python + FastAPI ou GITML (`.gitml`).
- Pacote ZIP com README e documentação de arquitetura do projeto gerado.
- Backend FastAPI com Swagger em `/docs` e verificação `/health`.
- Exclusão de ambientes virtuais, `node_modules`, `.git`, caches e arquivos temporários do ZIP distribuído.

## Requisitos

- Node.js 20 ou superior
- Python 3.10 ou superior (recomendado 3.11+)

## Executar no Windows (Git Bash)

### 1. Backend

```bash
cd backend
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 4100
```

API: http://127.0.0.1:4100/health  
Swagger: http://127.0.0.1:4100/docs

### 2. Frontend (outro terminal)

```bash
cd frontend
npm install
npm run dev
```

Abra http://localhost:5173. O Vite encaminha `/api` para o backend em `http://127.0.0.1:4100`.

## Fluxo de geração

1. Descreva o sistema que deseja criar.
2. Gere e revise o plano de arquitetura.
3. Escolha o formato de saída.
4. Clique para gerar o projeto.
5. O navegador baixa um arquivo ZIP com os arquivos gerados.
6. Extraia o ZIP e siga o README que acompanha o projeto para executar a aplicação.

A saída GITML inclui `frontend/site.gitml` e `frontend/preview.html`. A prévia HTML pode ser aberta diretamente no navegador; a renderização completa de `.gitml` requer um ambiente com runtime GITML.

## Observações importantes

- A geração atual é determinística e baseada nos módulos/templates do projeto; não exige chave de API.
- O ZIP gerado é um ponto de partida funcional, não uma garantia de sistema pronto para produção. Revise autenticação, pagamentos, persistência e segurança antes de publicar.
- Não execute código gerado sem revisão. Uma futura função de execução deve usar sandbox isolado com limites de recursos.
- Segredos devem ficar no backend em variáveis de ambiente; nunca inclua `.env` real no repositório.

## Estrutura

```text
gbit-nexus/
├── backend/
├── frontend/
├── templates/
├── engine/
├── config/
├── gbit.yml
└── README.md
```