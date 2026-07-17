# Запуск

### 1. запустити PostgreSQL у Docker

```bash
docker run --name hw06-postgres -p 5433:5432 -e POSTGRES_PASSWORD=mysecretpassword -d postgres
```

### 2. залежності

```bash
python -m venv .venv
.venv\Scripts\activate
pip install sqlalchemy alembic psycopg2-binary faker asyncpg
```

### 3. міграції

```bash
alembic upgrade head
```

### 4. заповнити базу даних

```bash
python seed.py
```

### 5. виконати

```bash
python my_select.py
```
