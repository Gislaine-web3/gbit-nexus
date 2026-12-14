import { useEffect, useState } from 'react'
import { Copy, FileCode, Wrench } from 'lucide-react'
import { Activity, ArrowDownToLine, ArrowUpRight, Bot, Boxes, Check, CheckCircle2, ChevronDown, Code2, Cpu, FolderGit2, Globe2, Layers3, LoaderCircle, Rocket, ShieldCheck, Sparkles, WandSparkles } from 'lucide-react'

type Lang = 'pt' | 'en'
type Plan = { project_name: string; summary: string; recommended_stack: string[]; features: string[]; architecture: { frontend: string; backend: string; database: string; notes: string[] } }
type OutputMode = 'fullstack' | 'react' | 'fastapi' | 'gitml'
type WorkMode = 'generate' | 'repair'

const copy = {
  pt: {
    overview:'Visão geral', builder:'AI Builder', projects:'Meus projetos', templates:'Templates', settings:'Configurações',
    badge:'AI SOFTWARE FACTORY', headline:'Sua próxima ideia começa aqui.', sub:'Descreva o software que você imagina. O NEXUS organiza a arquitetura e prepara o caminho para construir.',
    promptLabel:'O que vamos construir hoje?', placeholder:'Ex.: Uma plataforma de cursos online com login, painel administrativo, aulas e pagamentos...',
    stackLabel:'Stack preferida', auto:'Recomendada pela IA', react:'React + TypeScript', fastapi:'Python + FastAPI', full:'Full Stack (React + FastAPI)',
    generate:'Gerar pasta do projeto', generating:'Analisando sua ideia...', projectsTitle:'Projetos em destaque', recent:'Comece criando seu primeiro projeto', status:'SISTEMA', online:'API conectada', offline:'API indisponível',
    featuresTitle:'Seu estúdio de desenvolvimento', feature1:'Planejamento inteligente', feature1d:'Transforme requisitos em arquitetura e tarefas.', feature2:'Geração de projetos', feature2d:'Prepare a estrutura inicial dos arquivos.', feature3:'Execução segura', feature3d:'Projetos isolados, com limites e aprovação.', result:'Plano gerado', stack:'Stack recomendada', functions:'Funcionalidades sugeridas', architecture:'Arquitetura inicial', front:'Frontend', back:'Backend', db:'Dados', notes:'Observações', demo:'Modo demonstração: sem chave de IA, usando arquiteto local.', error:'Não foi possível gerar o plano. Confira se o backend está rodando na porta 4100.', footer:'Construído para evoluir com o ecossistema GBIT.', language:'Idioma', output:'Formato do projeto', download:'Gerar e baixar projeto ZIP', downloading:'Gerando arquivos...', downloaded:'Projeto pronto para baixar', downloadError:'Não foi possível gerar o ZIP. Confira os dados e tente novamente.', fileCount:'arquivos preparados',
  },
  en: {
    overview:'Overview', builder:'AI Builder', projects:'My projects', templates:'Templates', settings:'Settings',
    badge:'AI SOFTWARE FACTORY', headline:'Your next idea starts here.', sub:'Describe the software you imagine. NEXUS organizes the architecture and prepares the path to build.',
    promptLabel:'What are we building today?', placeholder:'e.g. An online learning platform with login, admin dashboard, lessons and payments...',
    stackLabel:'Preferred stack', auto:'AI recommendation', react:'React + TypeScript', fastapi:'Python + FastAPI', full:'Full Stack (React + FastAPI)',
    generate:'Generate project folder', generating:'Analyzing your idea...', projectsTitle:'Featured projects', recent:'Start by creating your first project', status:'SYSTEM', online:'API connected', offline:'API unavailable',
    featuresTitle:'Your development studio', feature1:'Intelligent planning', feature1d:'Turn requirements into architecture and tasks.', feature2:'Project generation', feature2d:'Prepare the initial file structure.', feature3:'Safe execution', feature3d:'Isolated projects, limits and approval.', result:'Generated plan', stack:'Recommended stack', functions:'Suggested features', architecture:'Initial architecture', front:'Frontend', back:'Backend', db:'Data', notes:'Notes', demo:'Demo mode: no AI key required; using the local architect.', error:'Could not generate the plan. Check that the backend is running on port 4100.', footer:'Built to grow with the GBIT ecosystem.', language:'Language', output:'Project format', download:'Generate and download ZIP', downloading:'Generating files...', downloaded:'Project ready to download', downloadError:'Could not generate ZIP. Check the details and try again.', fileCount:'files prepared',
  }
}

export default function App() {
  const [lang, setLang] = useState<Lang>(() => (localStorage.getItem('nexus-lang') as Lang) || 'pt')
  const [description, setDescription] = useState('')
  const [stack, setStack] = useState('auto')
  const [outputMode, setOutputMode] = useState<OutputMode>('fullstack')
  const [downloading, setDownloading] = useState(false)
  const [downloadReady, setDownloadReady] = useState('')
  const [fileCount, setFileCount] = useState('')
  const [plan, setPlan] = useState<Plan | null>(null)
  const [loading, setLoading] = useState(false)
  const [apiOnline, setApiOnline] = useState(false)
  const [error, setError] = useState('')
  const [workMode, setWorkMode] = useState<WorkMode>('generate')
  const [fileName, setFileName] = useState('meu-arquivo.py')
  const [fileDescription, setFileDescription] = useState('')
  const [originalCode, setOriginalCode] = useState('')
  const [fileInstruction, setFileInstruction] = useState('')
  const [fileResult, setFileResult] = useState('')
  const [fileResultName, setFileResultName] = useState('')
  const [fileLoading, setFileLoading] = useState(false)
  const [fileMessage, setFileMessage] = useState('')
  const t = copy[lang]

  useEffect(() => {
    localStorage.setItem('nexus-lang', lang)
    document.documentElement.lang = lang === 'pt' ? 'pt-BR' : 'en'
  }, [lang])

  useEffect(() => {
    fetch('/api/health').then(r => setApiOnline(r.ok)).catch(() => setApiOnline(false))
  }, [])

  
async function createPlan() {
  if (description.trim().length < 12) {
    setError(
      lang === 'pt'
        ? 'Descreva sua ideia com pelo menos 12 caracteres.'
        : 'Please describe your idea using at least 12 characters.'
    )
    return
  }

  setLoading(true)
  setError('')
  setPlan(null)
  setDownloadReady('')

  const preferredStack =
    outputMode === 'gitml'
      ? 'gitml'
      : outputMode === 'react'
        ? 'react'
        : outputMode === 'fastapi'
          ? 'fastapi'
          : 'fullstack'

  try {
    const response = await fetch('/api/architect/plan', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        description,
        preferred_stack: preferredStack,
        language: lang
      })
    })

    if (!response.ok) {
      throw new Error(await response.text())
    }

    setPlan(await response.json())

  } catch (err) {
    setError(
      `${t.error} ${err instanceof Error ? err.message : ''}`
    )
  } finally {
    setLoading(false)
  }
}

  async function generateProject() {
    if (!description.trim()) return
    setDownloading(true); setError(''); setDownloadReady('')
    const mode = outputMode
    const payload = {
      project_name: (plan?.project_name || description.trim().split(/\s+/).slice(0,4).join('-')).toLowerCase().replace(/[^a-z0-9_-]+/g,'-').slice(0,60) || 'meu-projeto',
      description,
      requirements: plan?.features || [],
      stack: mode === 'gitml'
        ? { frontend: 'gitml', backend: 'none', database: 'none' }
        : mode === 'react'
          ? { frontend: 'react', backend: 'none', database: 'none' }
          : mode === 'fastapi'
            ? { frontend: 'none', backend: 'fastapi', database: 'sqlite' }
            : { frontend: 'react', backend: 'fastapi', database: 'sqlite' },
    }
    try {
      const response = await fetch('/api/generator/create', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) })
      if (!response.ok) {
        const detail = await response.text()
        throw new Error(detail || 'Generator API error')
      }
      const blob = await response.blob()
      const url = URL.createObjectURL(blob)
      const anchor = document.createElement('a')
      anchor.href = url
      anchor.download = `${payload.project_name}.zip`
      document.body.appendChild(anchor); anchor.click(); anchor.remove()
      URL.revokeObjectURL(url)
      setFileCount(response.headers.get('X-GBIT-File-Count') || '')
      setDownloadReady(t.downloaded)
    } catch (err) {
      setError(`${t.downloadError} ${err instanceof Error ? err.message : ''}`)
    } finally { setDownloading(false) }
  }

  async function processFile() {
    setFileLoading(true)
    setFileMessage('')
    setFileResult('')
    setError('')

    const isRepair = workMode === 'repair'

    if (isRepair && !originalCode.trim()) {
      setFileMessage(lang === 'pt' ? 'Cole o conteúdo do arquivo que deseja corrigir.' : 'Paste the file content you want to repair.')
      setFileLoading(false)
      return
    }

    if (isRepair && fileInstruction.trim().length < 5) {
      setFileMessage(lang === 'pt' ? 'Descreva a alteração que deseja fazer.' : 'Describe the change you want.')
      setFileLoading(false)
      return
    }

    if (!isRepair && fileDescription.trim().length < 10) {
      setFileMessage(lang === 'pt' ? 'Descreva o arquivo com pelo menos 10 caracteres.' : 'Describe the file using at least 10 characters.')
      setFileLoading(false)
      return
    }

    try {
      const endpoint = isRepair ? '/api/files/repair' : '/api/files/generate'
      const payload = isRepair
        ? {
            filename: fileName,
            content: originalCode,
            instruction: fileInstruction
          }
        : {
            filename: fileName,
            description: fileDescription
          }

      const response = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Erro ao processar arquivo.')
      }

      setFileResult(data.content)
      setFileResultName(data.filename)
      setFileMessage(lang === 'pt' ? 'Arquivo processado com sucesso pelo Gemini.' : 'File successfully processed by Gemini.')
    } catch (err) {
      setFileMessage(
        `${lang === 'pt' ? 'Falha ao processar arquivo:' : 'File processing failed:'} ${err instanceof Error ? err.message : ''}`
      )
    } finally {
      setFileLoading(false)
    }
  }

  async function copyFileResult() {
    try {
      await navigator.clipboard.writeText(fileResult)
      setFileMessage(lang === 'pt' ? 'Código copiado!' : 'Code copied!')
    } catch {
      setFileMessage(lang === 'pt' ? 'Não foi possível copiar o código.' : 'Could not copy the code.')
    }
  }


function getFileMimeType(filename: string): string {
  const extension = filename.split('.').pop()?.toLowerCase()

  const mimeTypes: Record<string, string> = {
    py: 'text/x-python',
    js: 'text/javascript',
    jsx: 'text/jsx',
    ts: 'text/typescript',
    tsx: 'text/tsx',
    html: 'text/html',
    css: 'text/css',
    json: 'application/json',
    yaml: 'application/yaml',
    yml: 'application/yaml',
    xml: 'application/xml',
    md: 'text/markdown',
    txt: 'text/plain',
    gitml: 'text/plain',
    sql: 'application/sql',
    svg: 'image/svg+xml',
    csv: 'text/csv',
    sh: 'text/x-shellscript',
    php: 'text/plain',
    java: 'text/plain',
    c: 'text/plain',
    cpp: 'text/plain',
    env: 'text/plain',
    toml: 'application/toml'
  }

  return mimeTypes[extension || ''] || 'text/plain;charset=utf-8'
}



  function downloadFileResult() {
    if (!fileResult) return

    const blob = new Blob([fileResult], {type: getFileMimeType(fileResultName)})
    const url = URL.createObjectURL(blob)
    const anchor = document.createElement('a')

    anchor.href = url
    anchor.download = fileResultName || 'arquivo.txt'
    document.body.appendChild(anchor)
    anchor.click()
    anchor.remove()
    URL.revokeObjectURL(url)
  }

  return <div className="app-shell">
    <aside className="sidebar">
      <div className="brand"><div className="brand-mark"><Boxes size={23}/></div><div><strong>GBIT <span>NEXUS</span></strong><small>AI SOFTWARE FACTORY</small></div></div>
      <div className="workspace-label">WORKSPACE <ChevronDown size={13}/></div>
      <nav>
        <a className="nav-item active"><Activity size={17}/>{t.overview}</a>
        <a className="nav-item"><WandSparkles size={17}/>{t.builder}<span className="nav-new">AI</span></a>
        <a className="nav-item"><FolderGit2 size={17}/>{t.projects}</a>
        <a className="nav-item"><Layers3 size={17}/>{t.templates}</a>
      </nav>
      <div className="sidebar-bottom">
        <div className="system-card"><div className="system-top"><span>{t.status}</span><span className="pulse"/></div><div className="system-status"><span className={apiOnline ? 'dot green' : 'dot amber'}/>{apiOnline ? t.online : t.offline}</div></div>
        <div className="user-card"><div className="avatar">GW</div><div><strong>Gislaine Web3</strong><small>Creator workspace</small></div><ChevronDown size={15}/></div>
      </div>
    </aside>

    <main className="main">
      <header className="topbar"><div className="breadcrumb">Workspace <span>/</span> <b>{t.overview}</b></div><div className="top-actions"><span className="build-status"><span className="dot green"/> NEXUS v0.1.0</span><button className="language" onClick={() => setLang(lang === 'pt' ? 'en' : 'pt')}><Globe2 size={16}/>{lang === 'pt' ? 'PT-BR' : 'EN'}<ChevronDown size={13}/></button></div></header>

      <section className="hero">
        <div className="hero-glow"/>
        <div className="hero-content"><div className="eyebrow"><Sparkles size={13}/>{t.badge}<span>·</span> POWERED BY GBIT</div>
          <h1>{t.headline.split(' ').slice(0,-1).join(' ')} <em>{t.headline.split(' ').slice(-1)}</em></h1>
          <p>{t.sub}</p>
          <div className="hero-tags"><span><Bot size={14}/> AI Architect</span><span><Code2 size={14}/> Code Studio</span><span><Rocket size={14}/> Deploy Ready</span></div>
        </div>
        <div className="hero-orbit"><div className="orbit-ring ring-one"/><div className="orbit-ring ring-two"/><div className="core"><Cpu size={34}/><small>NEXUS</small></div><div className="orbit-node node-a"><Code2 size={15}/></div><div className="orbit-node node-b"><Sparkles size={15}/></div><div className="orbit-node node-c"><Boxes size={15}/></div></div>
      </section>

      <section className="builder-card">
        <div className="section-heading"><div className="heading-icon"><WandSparkles size={19}/></div><div><h2>{t.builder}</h2><p>{t.promptLabel}</p></div><span className="beta">BETA</span></div>
        <textarea value={description} onChange={e => setDescription(e.target.value)} placeholder={t.placeholder} rows={4}/>
        <div className="builder-controls"><label><span>{t.stackLabel}</span><select value={stack} onChange={e => setStack(e.target.value)}><option value="auto">{t.auto}</option><option value="react">{t.react}</option><option value="fastapi">{t.fastapi}</option><option value="fullstack">{t.full}</option></select></label><label><span>{t.output}</span><select value={outputMode} onChange={e => setOutputMode(e.target.value as OutputMode)}><option value="fullstack">Full Stack (React + FastAPI)</option><option value="react">React + TypeScript</option><option value="fastapi">Python + FastAPI</option><option value="gitml">GITML (.gitml)</option></select></label><button className="generate-btn" onClick={createPlan} disabled={loading}>{loading ? <LoaderCircle className="spin" size={17}/> : <Sparkles size={17}/>} {loading ? t.generating : t.generate}<ArrowUpRight size={16}/></button></div>
        {error && <div className="error-message">{error}</div>}
        <div className="demo-note"><ShieldCheck size={14}/>{t.demo}</div>
      </section>

      <section className="file-studio">
        <div className="section-heading">
          <div className="heading-icon"><FileCode size={19}/></div>
          <div>
            <h2>{lang === 'pt' ? 'AI Code Studio' : 'AI Code Studio'}</h2>
            <p>{lang === 'pt' ? 'Gere ou atualize arquivos individuais com Gemini.' : 'Generate or update individual files with Gemini.'}</p>
          </div>
          <span className="beta">GEMINI AI</span>
        </div>

        <div className="work-mode-tabs">
          <button className={workMode === 'generate' ? 'work-tab active' : 'work-tab'} onClick={() => { setWorkMode('generate'); setFileMessage(''); setFileResult('') }}>
            <FileCode size={16}/> {lang === 'pt' ? 'Gerar arquivo' : 'Generate file'}
          </button>
          <button className={workMode === 'repair' ? 'work-tab active' : 'work-tab'} onClick={() => { setWorkMode('repair'); setFileMessage(''); setFileResult('') }}>
            <Wrench size={16}/> {lang === 'pt' ? 'Corrigir ou atualizar' : 'Repair or update'}
          </button>
        </div>

        <div className="file-form">
          <label>
            <span>{lang === 'pt' ? 'Nome do arquivo' : 'File name'}</span>
            <input value={fileName} onChange={e => setFileName(e.target.value)} placeholder="exemplo.py"/>
          </label>

          {workMode === 'generate' ? (
            <label>
              <span>{lang === 'pt' ? 'O que este arquivo deve fazer?' : 'What should this file do?'}</span>
              <textarea value={fileDescription} onChange={e => setFileDescription(e.target.value)} rows={5} placeholder={lang === 'pt' ? 'Descreva o código que deseja gerar...' : 'Describe the code you want to generate...'}/>
            </label>
          ) : (
            <>
              <label>
                <span>{lang === 'pt' ? 'Código atual do arquivo' : 'Current file code'}</span>
                <textarea className="code-input" value={originalCode} onChange={e => setOriginalCode(e.target.value)} rows={9} placeholder={lang === 'pt' ? 'Cole aqui o código completo do arquivo...' : 'Paste the complete file code here...'}/>
              </label>
              <label>
                <span>{lang === 'pt' ? 'O que deseja corrigir ou atualizar?' : 'What do you want to repair or update?'}</span>
                <textarea value={fileInstruction} onChange={e => setFileInstruction(e.target.value)} rows={3} placeholder={lang === 'pt' ? 'Ex.: corrija o erro e preserve as funções existentes...' : 'e.g. fix the error and preserve existing functions...'}/>
              </label>
            </>
          )}

          <button className="generate-btn file-generate-btn" onClick={processFile} disabled={fileLoading}>
            {fileLoading ? <LoaderCircle className="spin" size={17}/> : <Sparkles size={17}/>}
            {fileLoading
              ? (lang === 'pt' ? 'Processando com Gemini...' : 'Processing with Gemini...')
              : (workMode === 'generate'
                  ? (lang === 'pt' ? 'Gerar arquivo' : 'Generate file')
                  : (lang === 'pt' ? 'Corrigir arquivo' : 'Repair file'))}
            <ArrowUpRight size={16}/>
          </button>

          {fileMessage && <div className={fileResult ? 'file-message success' : 'file-message'}>{fileMessage}</div>}
        </div>

        {fileResult && (
          <div className="file-result">
            <div className="file-result-head">
              <div>
                <strong><FileCode size={16}/> {fileResultName}</strong>
                <small>{lang === 'pt' ? 'Resultado gerado pelo Gemini' : 'Gemini generated result'}</small>
              </div>
              <div className="file-actions">
                <button onClick={copyFileResult}><Copy size={15}/> {lang === 'pt' ? 'Copiar' : 'Copy'}</button>
                <button onClick={downloadFileResult}><ArrowDownToLine size={15}/> {lang === 'pt' ? 'Baixar' : 'Download'}</button>
              </div>
            </div>
            <pre><code>{fileResult}</code></pre>
          </div>
        )}
      </section>

      {plan && <section className="result-card">
        <div className="result-head"><div><div className="result-kicker"><Check size={14}/>{t.result}</div><h2>{plan.project_name}</h2><p>{plan.summary}</p></div><span className="result-badge">PLAN READY</span></div>
        <div className="result-grid"><div><h3>{t.stack}</h3><div className="chips">{plan.recommended_stack.map(x => <span key={x}>{x}</span>)}</div><h3>{t.functions}</h3><ul>{plan.features.map(x => <li key={x}>{x}</li>)}</ul></div><div><h3>{t.architecture}</h3><div className="architecture"><p><b>{t.front}</b>{plan.architecture.frontend}</p><p><b>{t.back}</b>{plan.architecture.backend}</p><p><b>{t.db}</b>{plan.architecture.database}</p></div><h3>{t.notes}</h3><ul>{plan.architecture.notes.map(x => <li key={x}>{x}</li>)}</ul></div></div><div className="download-panel"><div><strong>{t.downloaded}</strong><p>{t.demo}</p>{fileCount && <small>{fileCount} {t.fileCount}</small>}</div><button className="generate-btn" onClick={generateProject} disabled={downloading}><ArrowDownToLine size={17}/>{downloading ? t.downloading : t.download}<ArrowUpRight size={16}/></button></div>{downloadReady && <div className="success-message"><CheckCircle2 size={16}/>{downloadReady}</div>}
      </section>}

      <section className="features-section"><div className="section-title"><div><span className="eyebrow muted">THE NEXUS WORKFLOW</span><h2>{t.featuresTitle}</h2></div><span className="section-count">01 — 03</span></div>
        <div className="feature-grid"><article className="feature-card"><div className="feature-icon purple"><Bot size={20}/></div><h3>{t.feature1}</h3><p>{t.feature1d}</p><span className="feature-number">01</span></article><article className="feature-card"><div className="feature-icon blue"><Code2 size={20}/></div><h3>{t.feature2}</h3><p>{t.feature2d}</p><span className="feature-number">02</span></article><article className="feature-card"><div className="feature-icon green"><ShieldCheck size={20}/></div><h3>{t.feature3}</h3><p>{t.feature3d}</p><span className="feature-number">03</span></article></div>
      </section>
      <footer><span>© 2026 GBIT NEXUS</span><span>{t.footer}</span><span>BUILT WITH <b>♥</b> BY GBIT</span></footer>
    </main>
  </div>
}
