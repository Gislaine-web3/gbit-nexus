# GBIT NEXUS — Fase 2: Code Generator

Este pacote adiciona um endpoint que transforma uma descrição em um projeto inicial
React + TypeScript + Vite e Python + FastAPI, entregue como arquivo ZIP.

## 1. Copiar o módulo

Copie `backend/app/generator.py` deste pacote para:

`gbit-nexus/backend/app/generator.py`

Não substitua seu `main.py` atual.

## 2. Registrar a rota no backend existente

Abra `gbit-nexus/backend/app/main.py`.

Adicione o import junto aos outros imports:

```python
from app.generator import router as generator_router
```

Depois da linha que cria a aplicação (`app = FastAPI(...)`), adicione:

```python
app.include_router(generator_router, prefix="/api")
```

Se o arquivo já tiver uma chamada `app.include_router`, mantenha-a e apenas acrescente esta.

## 3. Reiniciar o backend

No terminal do backend, pressione `CTRL+C` e execute novamente:

```bash
python -m uvicorn app.main:app --reload --port 4100
```

## 4. Testar no navegador

Abra:

`http://localhost:4100/docs`

Procure **POST /api/generator/create** e clique em **Try it out**.
Use este exemplo:

```json
{
  "project_name": "gestao-projetos",
  "description": "Plataforma de gerenciamento de projetos com cadastro de usuários, painel, tarefas e relatórios.",
  "stack": "React + TypeScript + FastAPI"
}
```

Clique em **Execute**. A resposta será um ZIP para baixar.

## 5. O que o gerador entrega

- Frontend React + TypeScript + Vite
- Backend Python + FastAPI
- Exemplo funcional de lista de tarefas (memória temporária)
- README com instruções
- `.gitignore`

## Importante

Este gerador cria um scaffold inicial funcional, não um sistema de produção completo.
Os dados de tarefas ficam em memória e são perdidos ao reiniciar a API. Autenticação,
banco persistente, permissões, testes e segurança ainda precisam ser implementados.
O campo `stack` é recebido para compatibilidade e, nesta primeira versão, o template
gerado é React + TypeScript + FastAPI. O código gerado não é executado automaticamente.
