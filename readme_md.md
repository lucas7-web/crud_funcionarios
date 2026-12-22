# Sistema de Gerenciamento de Funcionários (CRUD em Flask)

Aplicação web desenvolvida em **Python** com **Flask** para gerenciamento completo de funcionários (CRUD), contando com sistema de autenticação de usuários, validação de CPF, upload de foto de perfil, visualização detalhada em modal e exportação de ficha individual em PDF.

---

## Funcionalidades

- **Autenticação de Usuários**
  - Cadastro de novos usuários (`/cadastrologin`) com validação de e-mail único.
  - Login com sessão protegida via `Flask-Login` (`/`).
  - Senhas armazenadas com hash **SHA-256** (`hashlib`).
  - Logout seguro (`/logout`).
  - Barra de navegação (`navbar.html`) exibindo o nome do usuário autenticado (`current_user.nome_usuario`).

- **Gestão de Funcionários (CRUD)**
  - **Cadastro (`/cadastro`):** Registro de dados pessoais, contato, informações profissionais, contrato, salário e status.
  - **Validação de CPF:** Verificação de validade via `validate_docbr` e prevenção de duplicidade no banco de dados.
  - **Upload de Foto:** Suporte ao envio de imagem (`multipart/form-data`), salva em `static/uploads/` com `secure_filename`.
  - **Listagem e Modal de Detalhes (`/lista` + `modallista.html`):** Exibição completa dos dados do colaborador em um modal Bootstrap, incluindo foto (ou imagem padrão `static/img/default.png`) e botões de ação rápida.
  - **Atualização (`/<id>/atualizar`):** Edição dos dados cadastrais com validação de CPF.
  - **Exclusão (`/<id>/deletar`):** Remoção de registros com confirmação em JavaScript no navegador.

- **Exportação em PDF (`/<id>/pdf`)**
  - Geração dinâmica de **Ficha do Funcionário** em formato `A4` usando **ReportLab**.
  - Inclui cabeçalho estilizado, foto do colaborador (quando cadastrada), dados pessoais, contato e informações profissionais, exibida diretamente no navegador (`inline`).

---

## Tecnologias Utilizadas

- **Backend:** Python, Flask, Flask-SQLAlchemy, Flask-Login
- **Banco de Dados:** SQLite (`funcionarios.db`)
- **Validação & Utilitários:** `validate-docbr`, `Werkzeug` (`secure_filename`), `hashlib`
- **Geração de PDF:** ReportLab
- **Frontend:** HTML5, Jinja2, Bootstrap 5, Bootstrap Icons, JavaScript (máscaras e validação)

---

## Estrutura do Projeto

```text
.
├── main.py                      # Ponto de entrada da aplicação (porta 5002)
└── crud/
    ├── __init__.py              # Configuração do Flask, SQLAlchemy e LoginManager
    ├── db.py                    # Instância do SQLAlchemy
    ├── models.py                # Modelos Funcionarios, Usuario e função hash()
    ├── routes.py                # Rotas de autenticação, CRUD, upload e PDF
    ├── funcionarios.db          # Banco de dados SQLite (gerado automaticamente)
    ├── static/
    │   ├── img/                 # Imagens padrão (ex: default.png)
    │   ├── js/                  # mask_cpf.js, mask_telefone.js, validar_cpf.js
    │   └── uploads/             # Fotos enviadas no cadastro
    └── templates/
        ├── base.html            # Layout base com Bootstrap 5 e flash messages
        ├── cadastro.html        # Formulário de cadastro de funcionário
        ├── atualizar.html       # Formulário de edição de funcionário
        ├── cadastrologin.html   # Formulário de cadastro de usuário
        ├── funcionarios_pdf.html# Template HTML auxiliar para tabela de relatório
        ├── modallista.html      # Modal de detalhes e ações do funcionário
        └── include/
            └── navbar.html      # Barra de navegação superior
```

---

## Modelo de Banco de Dados (SQLite)

### Tabela `Usuario`
| Coluna | Tipo | Restrições |
| :--- | :--- | :--- |
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT |
| `nome_usuario` | VARCHAR(50) | NOT NULL |
| `email_usuario` | VARCHAR(100) | NOT NULL, UNIQUE |
| `senha_usuario` | VARCHAR(100) | NOT NULL |

### Tabela `Funcionarios`
| Coluna | Tipo | Restrições |
| :--- | :--- | :--- |
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT |
| `cpf` | VARCHAR | NOT NULL, UNIQUE |
| `nome_completo` | VARCHAR(50) | NOT NULL |
| `data_nascimento` | DATETIME | NOT NULL |
| `sexo` | VARCHAR(10) | NOT NULL |
| `telefone` | VARCHAR(15) | NOT NULL |
| `email` | VARCHAR(100) | NOT NULL |
| `funcao` | VARCHAR(100) | NOT NULL |
| `departamento` | VARCHAR(100) | NOT NULL |
| `data_emissao` | DATETIME | NOT NULL |
| `contrato` | VARCHAR(100) | NOT NULL |
| `salario` | INTEGER | NOT NULL |
| `status` | VARCHAR(10) | NOT NULL |
| `foto` | VARCHAR(100) | NULLABLE |

---

## Mapa de Rotas

| Rota | Métodos | Protegida (`@login_required`) | Descrição |
| :--- | :--- | :---: | :--- |
| `/` | `GET`, `POST` | Não | Tela e autenticação de login |
| `/cadastrologin` | `GET`, `POST` | Não | Cadastro de novo usuário |
| `/logout` | `GET` | Sim | Encerra a sessão do usuário |
| `/home` | `GET` | Sim | Página inicial |
| `/cadastro` | `GET`, `POST` | Sim | Cadastro de funcionário com upload de foto |
| `/lista` | `GET` | Sim | Listagem de funcionários |
| `/<int:id>/atualizar` | `GET`, `POST` | Não | Edição de dados do funcionário |
| `/<int:id>/deletar` | `GET` | Não | Exclusão de funcionário |
| `/<int:id>/pdf` | `GET` | Não | Gera ficha individual em PDF |

---

## Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
   cd SEU-REPOSITORIO
   ```

2. **Crie e ative um ambiente virtual:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # Linux/macOS
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install flask flask-sqlalchemy flask-login validate-docbr reportlab
   ```

4. **Execute a aplicação:**
   ```bash
   python main.py
   ```

5. **Acesse no navegador:**
   ```text
   http://127.0.0.1:5002
   ```

---

## Dicas Antes de Subir para o GitHub

- Adicione um arquivo `.gitignore` para **não** enviar a pasta `.venv/`, `__pycache__/`, o banco de dados `funcionarios.db` (caso contenha dados de teste) e arquivos de upload em `static/uploads/`.
- Recomenda-se futuramente mover `SECRET_KEY` para variáveis de ambiente, adicionar `@login_required` nas rotas de atualizar, deletar e PDF, e utilizar `werkzeug.security` para hash de senhas.

---

## Licença

Este projeto é de uso livre para fins de estudo e portfólio.