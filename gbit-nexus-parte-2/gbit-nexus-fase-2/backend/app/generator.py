from __future__ import annotations

import io
import json
import re
import zipfile
from typing import Optional

from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

router = APIRouter(tags=["NEXUS Code Generator"])


class GenerateProjectRequest(BaseModel):
    project_name: str = Field(default="meu-projeto", min_length=2, max_length=60)
    description: str = Field(min_length=10, max_length=5000)
    stack: Optional[str] = "React + TypeScript + FastAPI"


def _slug(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = value.strip("-")
    return value[:48] or "meu-projeto"


def _build_files(project_name: str, description: str) -> dict[str, str]:
    title = project_name.replace("-", " ").replace("_", " ").title()
    safe_description = description.replace("\r", " ").replace("\n", " ").strip()
    return {
        "README.md": f"""# {title}

Projeto inicial gerado pelo **GBIT NEXUS Code Generator**.

## Descrição
{safe_description}

## Estrutura
- `frontend/`: React + TypeScript + Vite
- `backend/`: Python + FastAPI

## Executar o backend
```bash
cd backend
python -m venv .venv
# Git Bash (Windows): source .venv/Scripts/activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 4100
```

## Executar o frontend
Em outro terminal:
```bash
cd frontend
npm install
npm run dev
```

Abra `http://localhost:5173`.

## Próximas etapas
Este é um scaffold funcional para iniciar o desenvolvimento. Antes de produção,
implemente autenticação real, persistência de dados, autorização, testes e
revisão de segurança. Não use dados reais ou credenciais neste protótipo.
""",
        ".gitignore": """node_modules/
dist/
.venv/
__pycache__/
*.py[cod]
.env
""",
        "frontend/package.json": json.dumps({
            "name": _slug(project_name) + "-frontend",
            "private": True,
            "version": "0.1.0",
            "type": "module",
            "scripts": {"dev": "vite", "build": "tsc -b && vite build", "preview": "vite preview"},
            "dependencies": {"react": "latest", "react-dom": "latest"},
            "devDependencies": {
                "@types/react": "latest", "@types/react-dom": "latest",
                "@vitejs/plugin-react": "latest", "typescript": "latest",
                "vite": "latest"
            }
        }, ensure_ascii=False, indent=2),
        "frontend/index.html": """<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="theme-color" content="#080f1d" />
    <title>GBIT NEXUS Project</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
""",
        "frontend/vite.config.ts": """import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: { '/api': { target: 'http://127.0.0.1:4100', changeOrigin: true } }
  }
})
""",
        "frontend/tsconfig.json": json.dumps({
            "compilerOptions": {
                "target": "ES2020", "useDefineForClassFields": True,
                "lib": ["ES2020", "DOM", "DOM.Iterable"],
                "module": "ESNext", "skipLibCheck": True,
                "moduleResolution": "Bundler", "allowImportingTsExtensions": True,
                "resolveJsonModule": True, "isolatedModules": True,
                "noEmit": True, "jsx": "react-jsx", "strict": True
            },
            "include": ["src"]
        }, indent=2),
        "frontend/src/main.tsx": """import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './styles.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode><App /></React.StrictMode>
)
""",
        "frontend/src/App.tsx": f"""import {{ useEffect, useState }} from 'react'

type Task = {{ id: number; title: string; done: boolean }}
const API = '/api'

export default function App() {{
  const [tasks, setTasks] = useState<Task[]>([])
  const [title, setTitle] = useState('')
  const [apiStatus, setApiStatus] = useState('Verificando API...')

  async function loadTasks() {{
    try {{
      const response = await fetch(`${{API}}/tasks`)
      if (!response.ok) throw new Error('API indisponível')
      setTasks(await response.json())
      setApiStatus('API conectada')
    }} catch {{
      setApiStatus('API desconectada')
    }}
  }}

  useEffect(() => {{ loadTasks() }}, [])

  async function addTask(event: React.FormEvent) {{
    event.preventDefault()
    if (!title.trim()) return
    const response = await fetch(`${{API}}/tasks`, {{
      method: 'POST',
      headers: {{ 'Content-Type': 'application/json' }},
      body: JSON.stringify({{ title: title.trim() }})
    }})
    if (response.ok) {{ setTitle(''); loadTasks() }}
  }}

  async function toggleTask(task: Task) {{
    await fetch(`${{API}}/tasks/${{task.id}}`, {{
      method: 'PATCH',
      headers: {{ 'Content-Type': 'application/json' }},
      body: JSON.stringify({{ done: !task.done }})
    }})
    loadTasks()
  }}

  return <main className="shell">
    <header><div className="brand">✦ GBIT NEXUS</div><span className="status">{{apiStatus}}</span></header>
    <section className="hero">
      <p className="eyebrow">PROJETO GERADO PELO NEXUS</p>
      <h1>{title}</h1>
      <p>{safe_description}</p>
    </section>
    <section className="panel">
      <h2>Painel de tarefas</h2>
      <form onSubmit={{addTask}}>
        <input value={{title}} onChange={{e => setTitle(e.target.value)}} placeholder="Digite uma nova tarefa..." />
        <button type="submit">Adicionar tarefa</button>
      </form>
      <ul>{{tasks.map(task => <li key={{task.id}}>
        <label><input type="checkbox" checked={{task.done}} onChange={{() => toggleTask(task)}} />
          <span className={{task.done ? 'done' : ''}}>{{task.title}}</span></label>
      </li>)}}</ul>
      {{tasks.length === 0 && <p className="muted">Nenhuma tarefa cadastrada ainda.</p>}}
    </section>
    <footer>Gerado com GBIT NEXUS · React + TypeScript + FastAPI</footer>
  </main>
}}
""",
        "frontend/src/styles.css": """* { box-sizing: border-box }
body { margin: 0; background: #080f1d; color: #e8f0ff; font-family: Inter, Segoe UI, sans-serif }
.shell { max-width: 1000px; margin: auto; padding: 32px 22px }
header { display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid #20324d; padding-bottom:18px }
.brand { color:#62caff; font-weight:800; letter-spacing:2px }
.status { color:#6ee7b7; font-size:13px }
.hero { margin:34px 0 24px; padding:28px; border:1px solid #254365; border-radius:16px; background:linear-gradient(120deg,#10243c,#151b38) }
.eyebrow { color:#65c9ff; font-size:11px; letter-spacing:2px }
h1 { font-size:clamp(25px,5vw,42px); margin:12px 0 }
.hero p:last-child { color:#a8b8d0; line-height:1.6 }
.panel { padding:26px; border:1px solid #243b59; border-radius:16px; background:#0e1929 }
form { display:flex; gap:10px; flex-wrap:wrap }
input:not([type=checkbox]) { flex:1; min-width:200px; padding:13px; color:#e8f0ff; background:#081321; border:1px solid #2b4566; border-radius:8px }
button { padding:12px 18px; border:0; border-radius:8px; color:white; font-weight:700; background:linear-gradient(100deg,#168fc1,#5949c8); cursor:pointer }
li { list-style:none; padding:12px 0; border-bottom:1px solid #1e3048 }
ul { padding:0 }
label { display:flex; gap:10px; align-items:center }
.done { color:#8292a8; text-decoration:line-through }
.muted, footer { color:#8496b0; font-size:13px }
footer { margin-top:26px }
""",
        "backend/requirements.txt": """fastapi>=0.110.0
uvicorn[standard]>=0.27.0
pydantic>=2.6.0
""",
        "backend/app/__init__.py": "",
        "backend/app/main.py": """from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="GBIT NEXUS Generated API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)

class TaskUpdate(BaseModel):
    done: bool

tasks = []
next_id = 1

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "generated-api"}

@app.get("/api/tasks")
def list_tasks():
    return tasks

@app.post("/api/tasks", status_code=201)
def create_task(payload: TaskCreate):
    global next_id
    task = {"id": next_id, "title": payload.title.strip(), "done": False}
    next_id += 1
    tasks.append(task)
    return task

@app.patch("/api/tasks/{task_id}")
def update_task(task_id: int, payload: TaskUpdate):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = payload.done
            return task
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")
"""
    }


@router.post("/generator/create")
def create_project(payload: GenerateProjectRequest):
    project_slug = _slug(payload.project_name)
    files = _build_files(project_slug, payload.description)
    memory_file = io.BytesIO()
    with zipfile.ZipFile(memory_file, mode="w", compression=zipfile.ZIP_DEFLATED) as archive:
        for relative_path, content in files.items():
            archive.writestr(f"{project_slug}/{relative_path}", content)
    memory_file.seek(0)
    return StreamingResponse(
        memory_file,
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{project_slug}.zip"'}
    )
