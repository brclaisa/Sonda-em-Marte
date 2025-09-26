# 🚀 Como Executar o Projeto

## 🐳 Opção 1: Docker (Recomendado - Mais Fácil)

### Pré-requisitos
- Docker e Docker Compose instalados

### Passos
```bash
# 1. Construir e executar o container
docker-compose up --build

# 2. Em outro terminal, testar a API
python3 exemplo_uso.py

# 3. Parar quando terminar
docker-compose down
```

### ✅ Vantagens
- Não precisa instalar Python ou dependências
- Funciona em qualquer sistema operacional
- Ambiente isolado e consistente

---

## 💻 Opção 2: Execução Local

### Pré-requisitos
- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

### Passos Detalhados

#### 1️⃣ Criar Ambiente Virtual
```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

#### 2️⃣ Instalar Dependências
```bash
# Instalar dependências principais
pip install -r requirements.txt

# Para desenvolvimento (opcional)
pip install -r requirements-dev.txt
```

#### 3️⃣ Executar a API
```bash
# Navegar para o diretório src
cd src

# Executar a aplicação
python main.py
```

#### 4️⃣ Testar a API
```bash
# Em outro terminal (mantenha o anterior rodando)
python3 exemplo_uso.py
```

### 🔄 Alternativa com Uvicorn
```bash
cd src
uvicorn main:app --host 0.0.0.0 --port 8002 --reload
```

### ✅ Vantagens
- Controle total sobre o ambiente
- Hot reload para desenvolvimento
- Debugging mais fácil

---

## 🌐 Acessar a Documentação

Após executar a aplicação, acesse:

- **🏠 API Base**: http://localhost:8002
- **📚 Swagger UI**: http://localhost:8002/docs (Documentação interativa - Lança, move e lista as sondas)
- **❤️ Health Check**: http://localhost:8002/health

---

## ✅ Verificar se está funcionando

### Teste Rápido
```bash
curl http://localhost:8002/health
```

**Resposta esperada**: `{"status": "healthy"}`

### Teste Completo
```bash
# Executar script de exemplo completo
python3 exemplo_uso.py
```

---

## 🔧 Desenvolvimento

### Executar Testes
```bash
# Ativar ambiente virtual
source venv/bin/activate

# Executar todos os testes
pytest tests/ -v

# Executar com cobertura
pytest tests/ --cov=src
```

### Modo Debug
```bash
cd src
uvicorn main:app --reload --host 0.0.0.0 --port 8002 --log-level debug
```

---

## ⚠️ Solução de Problemas

### Erro: "Port already in use"
```bash
# Verificar processos usando a porta
lsof -i :8002

# Parar Docker se necessário
docker-compose down

# Ou usar porta diferente
uvicorn main:app --host 0.0.0.0 --port 8003 --reload
```

### Erro: "Module not found"
```bash
# Verificar se o ambiente virtual está ativo
which python

# Reinstalar dependências
pip install --force-reinstall -r requirements.txt
```

### Erro: "Python version"
```bash
# Verificar versão do Python
python --version

# Deve ser Python 3.11 ou superior
```

---

## 📋 Comandos Úteis

```bash
# Ver logs do Docker
docker-compose logs -f

# Reconstruir container
docker-compose up --build --force-recreate

# Parar e remover tudo
docker-compose down -v

# Executar em background
docker-compose up -d
```
