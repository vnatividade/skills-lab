# sonar-skill-lab

API REST construída com **FastAPI** e arquitetura em camadas (CRUD de itens, usuários e pedidos), projetada para demonstrar análise estática com **SonarQube** e gerenciamento de dependências com **uv**.

---

## 🗂️ Estrutura do projeto

```
app/
├── api/v1/          # Rotas HTTP (items, users, orders, stats)
├── core/            # Configurações e segurança
├── db/              # Sessão e base do SQLAlchemy
├── models/          # Modelos ORM
├── repositories/    # Acesso a dados
├── schemas/         # Schemas Pydantic (request / response)
└── services/        # Regras de negócio
```

---

## 🚀 Pré-requisitos

| Ferramenta | Versão mínima |
|---|---|
| Python | 3.11 |
| [uv](https://docs.astral.sh/uv/) | 0.4+ |
| Docker + Compose | qualquer versão recente |

---

## ⚙️ Configuração local

### 1. Clonar e instalar dependências

```bash
git clone https://github.com/vnatividade/skills-lab.git
cd skills-lab

# Instala dependências e cria .venv automaticamente
uv sync
```

### 2. Variáveis de ambiente

```bash
cp .env.example .env
# Edite .env com seus valores reais
```

| Variável | Descrição |
|---|---|
| `DATABASE_URL` | Connection string PostgreSQL |
| `SECRET_KEY` | Chave para assinatura de tokens |
| `ADMIN_PASSWORD` | Senha do usuário admin |

### 3. Subir com Docker Compose

```bash
docker compose up --build
```

A API ficará disponível em `http://localhost:8000`.  
Documentação interativa: `http://localhost:8000/docs`

---

## 🛠️ Comandos uv

```bash
# Instalar / atualizar dependências
uv sync

# Adicionar nova dependência
uv add <pacote>

# Rodar a aplicação localmente (sem Docker)
uv run uvicorn app.main:app --reload

# Executar qualquer comando no ambiente gerenciado
uv run <comando>
```

---

## 🔍 Análise com SonarQube

O projeto está configurado para o SonarQube Cloud:

| Propriedade | Valor |
|---|---|
| `sonar.projectKey` | `vnatividade_sonar-skill-lab` |
| `sonar.projectName` | `sonar-skill-lab` |
| Fontes analisadas | `app/` |
| Python | 3.11 |

Para rodar a análise localmente com o SonarScanner:

```bash
sonar-scanner \
  -Dsonar.token=$SONAR_TOKEN
```

---

## 📦 Stack

- **[FastAPI](https://fastapi.tiangolo.com/)** – framework web assíncrono
- **[SQLAlchemy](https://www.sqlalchemy.org/)** – ORM
- **[Pydantic v2](https://docs.pydantic.dev/)** – validação de dados
- **[PostgreSQL](https://www.postgresql.org/)** – banco de dados
- **[uv](https://docs.astral.sh/uv/)** – gerenciador de dependências e ambientes Python
- **[SonarQube](https://www.sonarsource.com/)** – análise estática de código
