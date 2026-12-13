<p align="center">
  <img src="banner-nexus.png" alt="GBIT NEXUS AI — Uma ferramenta para criar projetos com IA" width="960">
</p>


<h1 align="center">🏭 GBIT NEXUS — AI Software Factory</h1>

<p align="center">
  <strong>Descreva sua ideia. Receba o plano de arquitetura e um projeto inicial pronto para baixar.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React-TypeScript-61DAFB" alt="React">
  <img src="https://img.shields.io/badge/FastAPI-Python-009688" alt="FastAPI">
  <img src="https://img.shields.io/badge/Vite-Frontend-646CFF" alt="Vite">
  <img src="https://img.shields.io/badge/Idiomas-PT%20%7C%20EN-blue" alt="Idiomas">
</p>

---

## ✨ O que é o GBIT NEXUS

O **GBIT NEXUS** é um site que gera projetos de software a partir de uma descrição em texto.

Você escreve o que quer criar, o sistema monta um **plano de arquitetura** e, com um clique, entrega um **arquivo ZIP** com as pastas e os arquivos iniciais do projeto, já com README e documentação.

Funciona em **português e inglês**.

## 🚀 Como usar o site

### Passo a passo

1. **Descreva sua ideia.**
   Escreva com suas palavras o sistema que deseja criar.
   Exemplo: *"Um sistema de agendamento para clínicas, com login, cadastro de pacientes e painel administrativo."*

2. **Gere o plano de arquitetura.**
   O sistema organiza a ideia em módulos, telas e camadas. Revise o plano e, se precisar, ajuste a descrição e gere de novo.

3. **Escolha o formato de saída.**

   | Formato | Para quem é | O que você recebe |
   |---|---|---|
   | **Full Stack** | Sistema completo | Frontend React + backend FastAPI |
   | **React + TypeScript** | Só interface | Projeto de frontend |
   | **Python + FastAPI** | Só API | Projeto de backend |
   | **GITML** | Sites no formato `.gitml` | `site.gitml` e prévia em HTML |

4. **Clique em gerar o projeto.**
   O navegador baixa automaticamente um arquivo `.zip`.

5. **Extraia o ZIP.**
   Clique com o botão direito no arquivo e escolha **Extrair tudo**.

6. **Abra a pasta e siga o README do projeto gerado.**
   Cada ZIP traz as instruções para instalar e executar a aplicação.

### O que vem dentro do ZIP

O pacote já vem organizado em pastas, conforme o formato escolhido:

```text
meu-projeto/
├── frontend/        # Interface (React + TypeScript), se escolhido
├── backend/         # API (FastAPI), se escolhido
├── docs/            # Documentação da arquitetura
└── README.md        # Instruções para rodar o projeto gerado
```

O ZIP **não** inclui ambientes virtuais, `node_modules`, `.git`, caches nem arquivos temporários. Isso deixa o pacote leve e limpo.

### Usando o formato GITML

A saída GITML cria dois arquivos importantes:

- `frontend/preview.html` — **abra direto no navegador** para ver a prévia do site.
- `frontend/site.gitml` — arquivo-fonte do site. A renderização completa exige um ambiente com runtime GITML.

## 📦 Gerar arquivos e baixar

Todo projeto é gerado e entregue como **ZIP para download**. Para criar outro projeto ou outra versão, basta alterar a descrição ou o formato de saída e gerar novamente. Você pode, por exemplo, gerar a mesma ideia como **Full Stack** e depois como **GITML**, para comparar os resultados.

> 🔄 **Conversão entre formatos de arquivo** ainda não faz parte desta versão. Está prevista para as próximas evoluções.

## 💻 Como rodar o GBIT NEXUS no seu computador

### Requisitos

- Node.js 20 ou superior
- Python 3.10 ou superior (recomendado 3.11+)

### 1. Iniciar o backend (Windows — Git Bash)

<p align="center">
  <img src="banner-backend.png" alt="GBIT NEXOS AI — Uma Ferramenta Para Criar Projetos Com ai" width="960">
</p>

```bash
cd backend
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 4100
```

Com o servidor ligado, estes endereços ficam disponíveis:

- Verificação de saúde: <http://127.0.0.1:4100/health>
- Documentação da API (Swagger): <http://127.0.0.1:4100/docs>

### 2. Iniciar o frontend (em outro terminal)

```bash
cd frontend
npm install
npm run dev
```

Abra <http://localhost:5173> no navegador. O Vite encaminha as chamadas `/api` para o backend em `http://127.0.0.1:4100`.

> Mantenha os **dois terminais abertos** enquanto usa o site.

## ❓ Problemas comuns

| Problema | O que fazer |
|---|---|
| O site abre, mas não gera o projeto | Confirme que o backend está rodando e que <http://127.0.0.1:4100/health> responde |
| Erro ao ativar o ambiente virtual | No Git Bash use `source .venv/Scripts/activate` |
| Porta 4100 ou 5173 ocupada | Feche o programa que usa a porta ou troque a porta no comando |
| O ZIP não abre | Baixe novamente e extraia com **Extrair tudo** |

## ⚙️ Informações técnicas

- Frontend em React + TypeScript + Vite, com interface bilíngue.
- Backend em FastAPI.
- Rota oficial de geração: `POST /api/generator/create`.
- Rota de planejamento: `POST /architect/plan` (mantida por compatibilidade).
- A geração é **determinística**, baseada nos módulos e templates do projeto, e **não exige chave de API**.

## ⚠️ Avisos importantes

- O ZIP gerado é um **ponto de partida funcional**, não um sistema pronto para produção. Antes de publicar, revise autenticação, pagamentos, persistência e segurança.
- **Não execute código gerado sem revisar.** Uma futura função de execução deve usar um sandbox isolado com limites de recursos.
- Guarde segredos no backend, em variáveis de ambiente. **Nunca** envie um arquivo `.env` real ao repositório.

## 📁 Estrutura do repositório

```text
gbit-nexus/
├── backend/      # API FastAPI
├── frontend/     # Dashboard React + TypeScript + Vite
├── templates/    # Modelos usados na geração
├── engine/       # Motor de geração
├── config/       # Configurações
├── gbit.yml
└── README.md
```

## 🗺️ Próximas evoluções

- Conversão entre formatos de arquivo.
- Execução do código gerado em sandbox isolado.
- Novos templates e formatos de saída.

---

<p align="center">
  <strong>GBIT NEXUS</strong><br>
  Desenvolvido por Gislaine Cristina Lopes Fernandes.
</p>