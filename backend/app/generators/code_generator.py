
import html
import json
import re

def _safe_text(value: str) -> str:
    return html.escape(str(value or ""), quote=True)

def _slug(value: str) -> str:
    value = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "-",
        str(value).strip()
    ).strip("-_").lower()

    return value[:60] or "meu-projeto"

def _is_store(description: str, requirements: list[str]) -> bool:
    text = " ".join([description, *requirements]).lower()

    keywords = (
        "loja",
        "loja virtual",
        "e-commerce",
        "ecommerce",
        "comércio eletrônico",
        "comercio eletronico",
        "vitrine",
        "carrinho",
        "produtos",
        "estoque",
        "catálogo de produtos",
        "catalogo de produtos",
    )

    return any(word in text for word in keywords)

def _store_categories(description: str) -> list[str]:
    text = description.lower()

    if any(word in text for word in ("roupa", "moda", "vestuário", "vestuario")):
        return ["Camisetas", "Calças", "Vestidos", "Acessórios"]

    if any(word in text for word in ("eletrônico", "eletronico", "tecnologia")):
        return ["Celulares", "Computadores", "Acessórios", "Eletrônicos"]

    if any(word in text for word in ("beleza", "cosmético", "cosmetico")):
        return ["Maquiagem", "Cuidados", "Perfumes", "Acessórios"]

    return ["Destaques", "Novidades", "Mais vendidos", "Ofertas"]



def _store_products(description: str) -> list[dict]:
    text = description.lower()

    if any(word in text for word in ("roupa", "moda", "vestuário", "vestuario")):
        items = [
            ("Camiseta básica", "Camisetas", "Camiseta confortável para uso diário.", 7990,
             "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=700"),
            ("Calça jeans", "Calças", "Calça jeans de corte moderno.", 15990,
             "https://images.unsplash.com/photo-1542272604-787c3835535d?w=700"),
            ("Jaqueta casual", "Acessórios", "Jaqueta versátil para diversas ocasiões.", 22990,
             "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=700"),
            ("Vestido elegante", "Vestidos", "Vestido com acabamento especial.", 18990,
             "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=700"),
        ]

    elif any(word in text for word in ("eletrônico", "eletronico", "tecnologia")):
        items = [
            ("Smartphone", "Celulares", "Dispositivo para o dia a dia.", 129990,
             "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=700"),
            ("Fone Bluetooth", "Acessórios", "Áudio sem fio e confortável.", 15990,
             "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=700"),
            ("Notebook", "Computadores", "Equipamento para trabalho e estudo.", 299990,
             "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=700"),
            ("Teclado sem fio", "Acessórios", "Teclado compacto e moderno.", 12990,
             "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=700"),
        ]

    elif any(word in text for word in ("beleza", "cosmético", "cosmetico")):
        items = [
            ("Kit de maquiagem", "Maquiagem", "Kit demonstrativo de maquiagem.", 8990,
             "https://images.unsplash.com/photo-1512496015851-a90fb38ba796?w=700"),
            ("Creme hidratante", "Cuidados", "Produto para cuidados pessoais.", 4990,
             "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=700"),
            ("Perfume especial", "Perfumes", "Fragrância para diversas ocasiões.", 13990,
             "https://images.unsplash.com/photo-1541643600914-78b084683601?w=700"),
            ("Kit de cuidados", "Cuidados", "Conjunto demonstrativo de cuidados.", 6990,
             "https://images.unsplash.com/photo-1556229010-6c3f2c9ca5f8?w=700"),
        ]

    else:
        items = [
            ("Produto em destaque", "Destaques", "Produto selecionado para nossa vitrine.", 7990,
             "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=700"),
            ("Novidade da loja", "Novidades", "Conheça uma das nossas novidades.", 9990,
             "https://images.unsplash.com/photo-1491553895911-0055eca6402d?w=700"),
            ("Produto popular", "Mais vendidos", "Um dos destaques da coleção.", 12990,
             "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=700"),
            ("Oferta especial", "Ofertas", "Produto com preço demonstrativo.", 5990,
             "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=700"),
        ]

    return [
        {
            "name": name,
            "category": category,
            "description": product_description,
            "price_cents": price,
            "price": f"R$ {price / 100:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."),
            "image": image,
        }
        for name, category, product_description, price, image in items
    ]




def _generate_store_gitml(title: str, description: str, requirements: list[str]) -> str:
    categories = _store_categories(description)
    products = _store_products(description)

    category_cards = "\n".join(
        f'      <card title="{_safe_text(category)}" description="Explore nossa coleção de {_safe_text(category.lower())}." />'
        for category in categories
    )

    product_cards = "\n".join(
        f'      <card title="{_safe_text(product["name"])}" image="{_safe_text(product["image"])}" description="{_safe_text(product["category"])} | {_safe_text(product["description"])} | {_safe_text(product["price"])}" />'
        for product in products
    )

    return f"""<!-- GBIT NEXUS | GITML | LOJA VIRTUAL -->
<GBML-PAGE title="{_safe_text(title)}" theme="light">

  <nav brand="{_safe_text(title)}">
    <link label="Início" href="#inicio" />
    <link label="Categorias" href="#categorias" />
    <link label="Produtos" href="#produtos" />
    <link label="Carrinho" href="#carrinho" />
    <link label="Contato" href="#contato" />
  </nav>

  <hero
    id="inicio"
    title="Bem-vindo à {_safe_text(title)}"
    subtitle="{_safe_text(description or 'Descubra nossos produtos e novidades.')}"
  />

  <section id="categorias" title="Explore nossas categorias">
    <grid columns="2">
{category_cards}
    </grid>
  </section>

  <section id="produtos" title="Produtos em destaque">
    <grid columns="2">
{product_cards}
    </grid>
  </section>

  <section id="carrinho" title="Carrinho de compras">
    <card
      title="Sua sacola"
      description="Consulte os produtos selecionados e seus preços na prévia interativa HTML."
    />
  </section>

  <section id="sobre" title="Nossa loja">
    <card
      title="Qualidade e experiência"
      description="Conheça nossos produtos, confira os detalhes e entre em contato para realizar seu pedido."
    />
  </section>

  <section id="contato" title="Fale conosco">
    <card
      title="Atendimento"
      description="Utilize a prévia HTML para testar o formulário demonstrativo de contato."
    />
  </section>

  <footer text="© 2026 {_safe_text(title)} | Criado com GBIT NEXUS" />

</GBML-PAGE>
"""



def _generate_store_preview(title: str, description: str, requirements: list[str]) -> str:
    categories = _store_categories(description)
    products = _store_products(description)

    category_html = (
        '<button class="category active" data-filter="all">Todas</button>'
        + "".join(
            f'<button class="category" data-filter="{_safe_text(category)}">{_safe_text(category)}</button>'
            for category in categories
        )
    )

    product_html = "".join(
        f"""
        <article class="product" data-category="{_safe_text(product["category"])}">
         <img
    class="product-image"
    src="{_safe_text(product["image"])}"
    alt="{_safe_text(product["name"])}"
    loading="lazy"
    onerror="this.style.display='none'"
/>
          <div class="product-info">
            <span class="tag">{_safe_text(product["category"].upper())}</span>
            <h3>{_safe_text(product["name"])}</h3>
            <p>{_safe_text(product["description"])}</p>
            <strong>{_safe_text(product["price"])}</strong>
            <button class="buy" data-add="{index}">Adicionar ao carrinho</button>
          </div>
        </article>
        """
        for index, product in enumerate(products)
    )

    products_json = json.dumps(products, ensure_ascii=False).replace("</", "<\\/")

    template = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="__DESCRIPTION__">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:#f7f7f5;color:#222;font-family:Arial,sans-serif}
header{background:#fff;border-bottom:1px solid #eee;position:sticky;top:0;z-index:5}
nav{max-width:1150px;margin:auto;padding:20px 24px;display:flex;justify-content:space-between;align-items:center;gap:20px}
.brand{font-size:22px;font-weight:800}
nav a{color:#333;text-decoration:none;margin-left:15px;font-size:14px}
.hero{background:#182b27;color:white;padding:90px 24px;text-align:center}
.hero small{color:#b6d8c7;letter-spacing:3px}
.hero h1{font-size:clamp(38px,7vw,68px);margin:18px 0}
.hero p{max-width:680px;margin:auto;color:#d4e1da;line-height:1.8}
.container{max-width:1150px;margin:auto;padding:55px 24px}
.section-title{font-size:30px;margin:0 0 28px}
.categories{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:28px}
.category{padding:13px 20px;border:1px solid #d9dfd9;border-radius:25px;background:white;cursor:pointer;color:#263a32}
.category.active,.category:hover{background:#203b30;color:white}
.products{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:22px}
.product{background:#fff;border:1px solid #e9e9e5;border-radius:14px;overflow:hidden}
.product[hidden]{display:none}
.product-image{
    width:100%;
    height:260px;
    object-fit:cover;
    display:block;
    background:#eee;
}
.product-info{padding:22px}
.tag{font-size:10px;letter-spacing:2px;color:#668675;font-weight:bold}
.product h3{margin:12px 0 8px}
.product p{color:#777;line-height:1.6;font-size:14px;min-height:42px}
.product strong{display:block;margin:18px 0;font-size:20px}
.buy{display:block;width:100%;background:#203b30;color:white;padding:13px;text-align:center;border:0;border-radius:8px;cursor:pointer}
.buy:hover{background:#315744}
.cart{background:white;border:1px solid #e9e9e5;border-radius:14px;padding:25px}
.cart-item{display:flex;justify-content:space-between;gap:12px;padding:14px 0;border-bottom:1px solid #eee}
.remove{border:0;background:#f5e8e8;color:#8b2929;padding:7px 12px;border-radius:7px;cursor:pointer}
.total{font-size:23px;font-weight:bold;text-align:right;margin-top:20px}
.empty{color:#777}
.about{background:#fff;border-radius:14px;padding:30px;line-height:1.8}
.contact-form{display:grid;gap:13px;max-width:600px}
.contact-form input,.contact-form textarea{width:100%;padding:13px;border:1px solid #ddd;border-radius:8px;font:inherit}
.contact-form textarea{min-height:110px;resize:vertical}
.contact-form button{background:#203b30;color:white;padding:14px;border:0;border-radius:8px;cursor:pointer}
#contact-message{color:#315744;font-weight:bold}
footer{background:#182b27;color:white;padding:35px 24px;text-align:center}
@media(max-width:650px){
nav{align-items:flex-start;flex-direction:column}
nav a{margin:0 12px 0 0}
.hero{padding:60px 20px}
.container{padding:40px 18px}
}
</style>
</head>
<body>
<header>
<nav>
<div class="brand">__TITLE__</div>
<div>
<a href="#inicio">Início</a>
<a href="#categorias">Categorias</a>
<a href="#produtos">Produtos</a>
<a href="#carrinho">Carrinho (<span id="cart-count">0</span>)</a>
<a href="#contato">Contato</a>
</div>
</nav>
</header>

<section class="hero" id="inicio">
<small>GBIT NEXUS · LOJA VIRTUAL</small>
<h1>__TITLE__</h1>
<p>__DESCRIPTION__</p>
</section>

<section class="container" id="categorias">
<h2 class="section-title">Explore nossas categorias</h2>
<div class="categories">__CATEGORIES__</div>
</section>

<section class="container" id="produtos">
<h2 class="section-title">Produtos em destaque</h2>
<div class="products">__PRODUCTS_HTML__</div>
</section>

<section class="container" id="carrinho">
<h2 class="section-title">Seu carrinho</h2>
<div class="cart">
<div id="cart-items"><p class="empty">Seu carrinho está vazio.</p></div>
<div class="total">Total: <span id="cart-total">R$ 0,00</span></div>
</div>
</section>

<section class="container">
<div class="about">
<h2>Sobre nossa loja</h2>
<p>Uma experiência de compra preparada para apresentar nossos produtos e facilitar o contato com nossos clientes.</p>
</div>
</section>

<section class="container" id="contato">
<div class="about">
<h2>Entre em contato</h2>
<p>Envie uma mensagem demonstrativa para nossa loja.</p>
<form class="contact-form" id="contact-form">
<input name="name" placeholder="Seu nome" required>
<input name="email" type="email" placeholder="Seu e-mail" required>
<textarea name="message" placeholder="Escreva sua mensagem" required></textarea>
<button type="submit">Enviar mensagem</button>
<p id="contact-message" aria-live="polite"></p>
</form>
</div>
</section>

<footer>© 2026 __TITLE__ · Criado com GBIT NEXUS</footer>

<script>
const products = __PRODUCTS_JSON__;
let cart = [];

const money = cents => new Intl.NumberFormat('pt-BR', {
  style: 'currency',
  currency: 'BRL'
}).format(cents / 100);

function renderCart() {
  const container = document.getElementById('cart-items');
  document.getElementById('cart-count').textContent = cart.length;

  if (cart.length === 0) {
    container.innerHTML = '<p class="empty">Seu carrinho está vazio.</p>';
  } else {
    container.innerHTML = cart.map((productIndex, cartIndex) => {
      const product = products[productIndex];
      return `
        <div class="cart-item">
          <span>${product.name} — ${money(product.price_cents)}</span>
          <button class="remove" data-remove="${cartIndex}">Remover</button>
        </div>
      `;
    }).join('');
  }

  const total = cart.reduce(
    (sum, index) => sum + products[index].price_cents,
    0
  );

  document.getElementById('cart-total').textContent = money(total);
}

document.addEventListener('click', event => {
  const addButton = event.target.closest('[data-add]');
  const removeButton = event.target.closest('[data-remove]');
  const filterButton = event.target.closest('[data-filter]');

  if (addButton) {
    cart.push(Number(addButton.dataset.add));
    renderCart();
  }

  if (removeButton) {
    cart.splice(Number(removeButton.dataset.remove), 1);
    renderCart();
  }

  if (filterButton) {
    const selected = filterButton.dataset.filter;

    document.querySelectorAll('.category').forEach(button => {
      button.classList.toggle('active', button === filterButton);
    });

    document.querySelectorAll('.product').forEach(product => {
      product.hidden = selected !== 'all' &&
        product.dataset.category !== selected;
    });
  }
});

document.getElementById('contact-form').addEventListener('submit', event => {
  event.preventDefault();

  document.getElementById('contact-message').textContent =
    'Mensagem validada! Configure uma integração para realizar o envio.';
  event.target.reset();
});

renderCart();
</script>
</body>
</html>
"""

    replacements = {
        "__DESCRIPTION__": _safe_text(description or "Descubra nossos produtos e novidades."),
        "__TITLE__": _safe_text(title),
        "__CATEGORIES__": category_html,
        "__PRODUCTS_HTML__": product_html,
        "__PRODUCTS_JSON__": products_json,
    }

    for marker, value in replacements.items():
        template = template.replace(marker, value)

    return template


def generate_files(
    plan: dict,
    description: str,
    requirements: list[str]
) -> dict[str, str]:

    name = _slug(plan["project_name"])
    title = name.replace("-", " ").replace("_", " ").title()

    stack = plan["stack"]
    modules = plan["modules"]
    features = plan["features"]

    is_store = _is_store(description, requirements)

    files: dict[str, str] = {
        ".gitignore": """node_modules/
dist/
build/
.env
.env.*
!.env.example
.venv/
venv/
__pycache__/
*.py[cod]
.pytest_cache/
""",
        "README.md": f"""# {title}

Projeto criado pelo **GBIT NEXUS — AI Software Factory**.

{description or "Aplicação inicial gerada pelo GBIT NEXUS."}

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
""",
        "ARCHITECTURE.md": (
            "# Arquitetura\n\n"
            "## Módulos\n"
            + "".join(f"- {module}\n" for module in modules)
            + "\n## Funcionalidades\n"
            + ("".join(f"- {feature}\n" for feature in features) or "- Base inicial\n")
            + "\n## Requisitos\n"
            + ("".join(f"- {item}\n" for item in requirements) or "- Não informados\n")
        ),
    }

    if "frontend" in modules and stack["frontend"] == "gitml":

        files["frontend/site.gitml"] = (
            _generate_store_gitml(title, description, requirements)
            if is_store
            else f"""<!-- GBIT NEXUS | GITML PAGE -->
<GBML-PAGE title="{_safe_text(title)}" theme="dark">
  <nav brand="{_safe_text(title)}">
    <link label="Início" href="#inicio" />
    <link label="Recursos" href="#recursos" />
  </nav>
  <hero
    id="inicio"
    title="{_safe_text(title)}"
    subtitle="{_safe_text(description or 'Uma experiência criada com GBIT NEXUS.')}"
  />
  <section id="recursos" title="Funcionalidades">
    <grid columns="2">
      {''.join(f'<card title="{_safe_text(feature.title())}" description="Funcionalidade planejada pelo Architect." />' for feature in features) or '<card title="Projeto inicial" description="Estrutura pronta para evoluir." />'}
    </grid>
  </section>
  <footer text="Criado com GBIT NEXUS" />
</GBML-PAGE>
"""
        )

        files["frontend/README.md"] = """# GITML

Edite `site.gitml` com a linguagem GITML.

O arquivo `preview.html` é uma prévia visual estática.
Para renderização completa do GITML, utilize um ambiente GBIT com suporte ao runtime GITML.
"""

        files["frontend/preview.html"] = (
            _generate_store_preview(title, description, requirements)
            if is_store
            else f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_safe_text(title)}</title>
<style>
body{{margin:0;background:#091426;color:#edf5ff;font:16px system-ui}}
main{{max-width:980px;margin:10vh auto;padding:32px}}
small{{color:#65c8ff;letter-spacing:2px}}
h1{{font-size:clamp(2.5rem,7vw,5rem);margin:.4em 0}}
p{{color:#a9bad0;line-height:1.7}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}}
article{{padding:22px;border:1px solid #263c5a;border-radius:14px;background:#101f34}}
</style>
</head>
<body>
<main>
<small>GBIT NEXUS · GITML</small>
<h1>{_safe_text(title)}</h1>
<p>{_safe_text(description or "Projeto gerado pelo GBIT NEXUS.")}</p>
<h2>Funcionalidades</h2>
<div class="grid">
{''.join(f'<article><h3>{_safe_text(feature.title())}</h3><p>Estrutura planejada pelo Architect.</p></article>' for feature in features) or '<article>Projeto inicial pronto para evoluir.</article>'}
</div>
</main>
</body>
</html>
"""
        )

    elif "frontend" in modules:

        files.update({
            "frontend/package.json": json.dumps({
                "name": name + "-frontend",
                "private": True,
                "version": "1.0.0",
                "type": "module",
                "scripts": {
                    "dev": "vite --host 0.0.0.0",
                    "build": "tsc -b && vite build",
                    "preview": "vite preview --host 0.0.0.0"
                },
                "dependencies": {
                    "react": "^18.3.1",
                    "react-dom": "^18.3.1",
                    "lucide-react": "^0.468.0"
                },
                "devDependencies": {
                    "@types/react": "^18.3.12",
                    "@types/react-dom": "^18.3.1",
                    "@vitejs/plugin-react": "^4.3.4",
                    "typescript": "^5.7.2",
                    "vite": "^6.0.1"
                }
            }, indent=2),

            "frontend/index.html": f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{_safe_text(title)}</title>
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
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:4100',
        changeOrigin: true
      }
    }
  }
})
""",

            "frontend/tsconfig.json": json.dumps({
                "compilerOptions": {
                    "target": "ES2020",
                    "useDefineForClassFields": True,
                    "lib": ["ES2020", "DOM", "DOM.Iterable"],
                    "module": "ESNext",
                    "skipLibCheck": True,
                    "moduleResolution": "Bundler",
                    "allowImportingTsExtensions": True,
                    "resolveJsonModule": True,
                    "isolatedModules": True,
                    "noEmit": True,
                    "jsx": "react-jsx",
                    "strict": True
                },
                "include": ["src"]
            }, indent=2),

            "frontend/src/main.tsx": """import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './style.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
)
""",

            "frontend/src/App.tsx": f"""import {{ useState }} from 'react'
import {{ ShoppingBag }} from 'lucide-react'

const products = {json.dumps(_store_products(description) if is_store else [], ensure_ascii=False)}
const features = {json.dumps(features, ensure_ascii=False)}

export default function App() {{
  const [cart, setCart] = useState(0)

  return (
    <main className="page">
      <nav>
        <strong>{title}</strong>
        <span><ShoppingBag size={{18}} /> Carrinho: {{cart}}</span>
      </nav>

      <section className="hero">
        <small>GBIT NEXUS</small>
        <h1>{title}</h1>
        <p>{_safe_text(description or 'Uma aplicação moderna pronta para evoluir.')}</p>
      </section>

      <section>
        <h2>{'Produtos em destaque' if is_store else 'Funcionalidades'}</h2>
        <div className="grid">
          {{(products.length ? products : features.map((name:string) => ({{name, description:'Funcionalidade do projeto', price:''}}))).map((item:any, index:number) => (
            <article key={{item.name + index}}>
              <h3>{{item.name}}</h3>
              <p>{{item.description}}</p>
              {{item.price && <strong>{{item.price}}</strong>}}
              {{products.length > 0 && <button onClick={{() => setCart(cart + 1)}}>Adicionar ao carrinho</button>}}
            </article>
          ))}}
        </div>
      </section>

      <footer>Construído com GBIT NEXUS</footer>
    </main>
  )
}}
""",

            "frontend/src/style.css": """*{box-sizing:border-box}
body{margin:0;background:#f7f7f5;color:#222;font:16px Arial,sans-serif}
.page{max-width:1100px;margin:auto;padding:25px}
nav{display:flex;justify-content:space-between;padding:18px 0;border-bottom:1px solid #ddd}
.hero{padding:75px 0}
.hero h1{font-size:clamp(38px,7vw,68px)}
.hero p{max-width:700px;line-height:1.8;color:#666}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}
article{padding:24px;background:white;border:1px solid #e7e7e7;border-radius:12px}
article p{color:#777;line-height:1.6}
button{background:#203b30;color:white;border:0;padding:12px 18px;border-radius:8px;cursor:pointer}
footer{margin-top:60px;padding:25px 0;color:#777}
"""
        })

    if "backend" in modules:
        files.update({
            "backend/requirements.txt": """fastapi>=0.115,<1
uvicorn[standard]>=0.30,<1
pydantic>=2.9,<3
""",
            "backend/app/__init__.py": "",
            "backend/app/main.py": f"""from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="{title} API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/health")
def health():
    return {{"status": "ok", "service": "{name}-api"}}
"""
        })

    if "database" in modules:
        files["database/README.md"] = (
            f"# Dados\n\nAdaptador selecionado: `{stack['database']}`.\n\n"
            "Configure a persistência conforme as necessidades do projeto.\n"
        )

    return files