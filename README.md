# F&F Imports — API REST & Catálogo Web

Sistema web e API RESTful desenvolvidos para a **F&F Imports** (Feira dos Importados — Brasília/DF), permitindo a divulgação pública do catálogo de produtos importados, filtragem por categoria, marca e faixa de preço, redirecionamento direto para atendimento via WhatsApp e gerenciamento completo (CRUD) por meio de um painel administrativo autenticado via JWT.

---

## Tecnologias Utilizadas

* **Back-end:** Python 3.12+, Django 5.2+, Django REST Framework (DRF)
* **Documentação OpenAPI:** `drf-spectacular` (Swagger UI & ReDoc)
* **Autenticação:** JWT (`PyJWT` via `AdminJWTAuthentication`) com hash de senhas em `bcrypt`
* **Banco de Dados:** MySQL 8.0+ (`mysqlclient`)
* **Hospedagem & Produção:** Render (Web Service + Gunicorn + WhiteNoise) e Filess.io (MySQL Online)
* **Front-end:** HTML5, CSS3 e JavaScript Vanilla (ES6+ / `Fetch API`)

---

## Ambiente Hospedado (Produção)

* **URL Base da API:** `https://ff-django-ppi-tsi-1.onrender.com`
* **Documentação Interativa (Swagger UI):** `https://ff-django-ppi-tsi-1.onrender.com/api/docs/`
* **Documentação Alternativa (ReDoc):** `https://ff-django-ppi-tsi-1.onrender.com/api/redoc/`
* **Repositório Oficial:** `https://github.com/yvesxn/FF_Django-PPI-TSI`

---

## Pré-requisitos (Execução Local)

Antes de iniciar localmente, certifique-se de ter instalado em sua máquina:

1. **Python 3.12+** (com `pip` e `venv`)
2. **MySQL Server 8.0+** (e opcionalmente o **MySQL Workbench**)
3. **Git**

---

## 1. Configuração e Execução Local

### 1.1. Criar o schema no MySQL local
Acesse o seu cliente MySQL (terminal ou MySQL Workbench) e execute:

```sql
CREATE DATABASE IF NOT EXISTS ff_django
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

*(Opcional)* Caso deseje criar um usuário dedicado para a aplicação em vez de utilizar o `root`:

```sql
CREATE USER 'ff_user'@'localhost' IDENTIFIED BY 'sua_senha_segura';
GRANT ALL PRIVILEGES ON ff_django.* TO 'ff_user'@'localhost';
FLUSH PRIVILEGES;
```

### 1.2. Clonar o repositório e ativar o ambiente virtual
```bash
git clone https://github.com/yvesxn/FF_Django-PPI-TSI.git
cd FF_Django-PPI-TSI/ff_django

# Criar o ambiente virtual
python -m venv .venv

# Ativar no Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Ativar no Linux / macOS
source .venv/bin/activate
```

### 1.3. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 1.4. Configurar as variáveis de ambiente (`.env`)
Na pasta onde se encontra o `manage.py`, crie o arquivo `.env` com as credenciais locais:

```env
SECRET_KEY=sua-chave-secreta-django-local
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=ff_django
DB_USER=root
DB_PASSWORD=sua_senha_do_mysql
DB_HOST=127.0.0.1
DB_PORT=3306
```

> **Nota:** Certifique-se de que o serviço do MySQL esteja ativo na porta `3306` antes de aplicar as migrações.

### 1.5. Aplicar as migrações e criar o administrador padrão
```bash
python manage.py migrate
python manage.py criar_admin
```

* **E-mail padrão:** `admin@ffimports.com`
* **Senha padrão:** `123456`

*(Opcional)* Para popular marcas, categorias e produtos iniciais via Django Shell:
```bash
python manage.py shell
```
```python
from api.models import Marca, Categoria, Produto

m1, _ = Marca.objects.get_or_create(id=1, defaults={"nome": "Apple"})
m2, _ = Marca.objects.get_or_create(id=2, defaults={"nome": "Samsung"})

c1, _ = Categoria.objects.get_or_create(id=1, defaults={"nome": "Smartphones"})
c2, _ = Categoria.objects.get_or_create(id=2, defaults={"nome": "Smartwatches"})

Produto.objects.get_or_create(
    nome="iPhone 15 Pro",
    defaults={
        "descricao": "256GB Titânio Natural",
        "preco": 6500.00,
        "disponivel": True,
        "categoria": c1,
        "marca": m1
    }
)
exit()
```

### 1.6. Iniciar o servidor local
Inicie o servidor Django (porta `8000` padrão ou `3000` para integração com os arquivos `.js` locais):

```bash
python manage.py runserver 3000
```

* **API Local:** `http://localhost:3000/api/`
* **Swagger Local:** `http://localhost:3000/api/docs/`

### 1.7. Executar o Front-end
1. Abra a pasta `src/` do projeto.
2. Execute o arquivo `index.html` utilizando a extensão **Live Server** no VS Code (ou abra diretamente no navegador).
3. Para acessar a área administrativa, clique em **Admin** no menu superior (ou abra `login.html`) e entre com as credenciais criadas no passo **1.5**.

---

## 2. Execução de Testes na Hospedagem (Produção)

A validação funcional e de segurança da API em produção é realizada diretamente sobre o ambiente hospedado no **Render + Filess.io** utilizando a interface interativa do **Swagger UI** (ou clientes HTTP como Postman / Insomnia).

### 2.1. Roteiro de Execução via Swagger UI
1. Acesse **`https://ff-django-ppi-tsi-1.onrender.com/api/docs/`** (aguarde cerca de 30–50 segundos caso a instância gratuita do Render esteja despertando de inatividade).
2. **Testes Públicos (sem autenticação):**
   * Expanda `GET /api/produtos`, `GET /api/produtos/destaques`, `GET /api/categorias` ou `GET /api/marcas`.
   * Clique em **Try it out** $\rightarrow$ **Execute** e valide o retorno HTTP `200 OK`.
3. **Autenticação e Obtenção do Token JWT:**
   * Expanda `POST /api/auth/login` e clique em **Try it out**.
   * Envie o payload com as credenciais administrativas:
     ```json
     {
       "email": "admin@ffimports.com",
       "senha": "123456"
     }
     ```
   * Copie o valor do campo `token` retornado na resposta `200 OK`.
4. **Autorização na Sessão Swagger:**
   * Clique no botão **Authorize** (no canto superior direito da página).
   * Cole o token JWT copiado no campo `Value` e clique em **Authorize** $\rightarrow$ **Close**.
5. **Testes Protegidos (CRUD Administrativo & Validações):**
   * Execute `GET /api/auth/me` para confirmar a sessão ativa (`200 OK`).
   * Cadastre categorias/marcas (`POST /api/categorias`, `POST /api/marcas`) e produtos (`POST /api/produtos`) validando o status `201 Created`.
   * Teste atualizações (`PUT /api/produtos/{id}`), exclusões (`DELETE /api/produtos/{id}` $\rightarrow$ `204 No Content`) e cenários de erro (`400 Bad Request` para campos inválidos/negativos, `403 Forbidden` sem token e `404 Not Found` para IDs inexistentes).

### 2.2. Verificação de Segurança de Deploy
Para auditar as diretivas de produção (`HTTPS`, `HSTS`, cookies seguros e `DEBUG=False`), execute no ambiente configurado com variáveis de produção:

```bash
python manage.py check --deploy
```

---

## 3. Principais Endpoints da API

| Método | Endpoint | Acesso | Descrição |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/auth/login` | Público | Autentica o administrador e retorna o token JWT |
| `GET` | `/api/auth/me` | Admin (JWT) | Retorna os dados do administrador logado |
| `GET` | `/api/produtos` | Público / Admin | Lista produtos com filtros (`?search=`, `?categoria=`, `?marca=`, `?preco_min=`, `?preco_max=`) |
| `GET` | `/api/produtos/destaques` | Público | Lista os 8 produtos disponíveis mais recentes |
| `GET` | `/api/produtos/{id}` | Público | Detalhes de um produto específico e suas imagens |
| `POST` | `/api/produtos` | Admin (JWT) | Cadastra um novo produto |
| `PUT` / `PATCH` | `/api/produtos/{id}` | Admin (JWT) | Atualiza um produto existente |
| `DELETE` | `/api/produtos/{id}` | Admin (JWT) | Remove um produto do catálogo |
| `POST` | `/api/produtos/{id}/imagens` | Admin (JWT) | Adiciona uma nova imagem à galeria do produto |
| `GET` / `POST` | `/api/categorias` | Público (`GET`) / Admin (`POST`) | Lista ou cadastra categorias |
| `GET` / `POST` | `/api/marcas` | Público (`GET`) / Admin (`POST`) | Lista ou cadastra marcas |

---

## 4. Estrutura do Projeto

```text
ff_django/
├── api/                        # Aplicação Django REST Framework
│   ├── management/commands/    # Comandos customizados (criar_admin.py)
│   ├── migrations/             # Migrações do banco MySQL
│   ├── authentication.py       # Autenticação JWT para administradores
│   ├── models.py               # Modelos (Administrador, Produto, Categoria, Marca, ImagemProduto)
│   ├── permissions.py          # Permissões de leitura pública e escrita restrita
│   ├── serializers.py          # Serialização e validação JSON
│   ├── urls.py                 # Rotas da API e documentação OpenAPI
│   └── views.py                # ViewSets e regras de negócio
├── ff_django/                  # Configurações principais do projeto Django (settings.py)
├── src/                        # Front-end (HTML, CSS, JS)
│   ├── index.html              # Página inicial
│   ├── catalogo.html           # Catálogo com filtros e paginação
│   ├── produto.html            # Página de detalhes do produto
│   ├── login.html              # Tela de login administrativo
│   └── painel-novo-produto.html# Painel CRUD de produtos
├── manage.py
└── requirements.txt
```