# API da Sonda em Marte 🚀

Uma API REST desenvolvida em Python usando FastAPI para controlar o movimento de sondas enviadas em missão para Marte. O projeto implementa os princípios da **Clean Architecture**, garantindo código limpo, testável e manutenível.

## 📋 Funcionalidades

- **Lançar Sonda**: Cria uma nova sonda com ID único e define o tamanho do planalto marciano
- **Mover Sonda**: Executa comandos de movimento (M), rotação à esquerda (L) e rotação à direita (R)
- **Listar Sondas**: Visualiza o estado atual de todas as sondas lançadas
- **Validação Robusta**: Controle de limites, validação de comandos e rollback automático
- **IDs Curtos**: Identificadores únicos de apenas 5 caracteres alfanuméricos

## 🏗️ Arquitetura

O projeto implementa **Clean Architecture** com separação clara de responsabilidades:

### 📁 Estrutura de Camadas

```
src/
├── domain/                    # 🎯 Camada de Domínio (Regras de Negócio)
│   ├── entities/             # Entidades: Probe, Plateau, Direction, Position
│   └── repositories/         # Interfaces abstratas dos repositórios
├── application/              # 🔄 Camada de Aplicação (Casos de Uso)
│   └── use_cases/           # LaunchProbe, MoveProbe, ListProbes
└── infrastructure/           # 🛠️ Camada de Infraestrutura (Implementações)
    ├── repositories/        # Implementação em memória do repositório
    └── controllers/         # Endpoints REST da API
```

### 🔄 Fluxo de Dados

1. **Controller** → Recebe requisições HTTP
2. **Use Case** → Executa lógica de negócio
3. **Domain Entity** → Aplica regras de negócio
4. **Repository** → Persiste/recupera dados
5. **Response** → Retorna dados formatados

### 🎯 Princípios Aplicados

- **Inversão de Dependência**: Domain não depende de Infrastructure
- **Separação de Responsabilidades**: Cada camada tem uma responsabilidade específica
- **Testabilidade**: Fácil de testar com mocks e stubs
- **Manutenibilidade**: Mudanças isoladas em cada camada

## 🚀 Como Executar

### 🐳 Opção 1: Docker (Mais Fácil)

```bash
# 1. Construir e executar o container
docker-compose up --build

# 2. Em outro terminal, testar a API
python3 exemplo_uso.py

# 3. Parar quando terminar
docker-compose down
```

**Vantagens**: Não precisa instalar dependências, funciona em qualquer ambiente.

### 💻 Opção 2: Execução Local

```bash
# 1. Criar ambiente virtual (Python 3.11+)
python3 -m venv venv
source venv/bin/activate

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Executar a aplicação
cd src
python main.py

# 4. Em outro terminal, testar
python3 exemplo_uso.py
```

**Alternativa com uvicorn**:
```bash
cd src
uvicorn main:app --host 0.0.0.0 --port 8002 --reload
```

### 🔧 Opção 3: Desenvolvimento

```bash
# 1. Instalar dependências de desenvolvimento
pip install -r requirements-dev.txt

# 2. Executar testes
pytest tests/ -v

# 3. Executar com hot reload (detecta mudanças automaticamente)
cd src
uvicorn main:app --reload --host 0.0.0.0 --port 8002
```

### ⚠️ Solução de Problemas

**Erro "Port already in use"**:
```bash
# Verificar se a porta está ocupada
lsof -i :8002

# Parar Docker se necessário
docker-compose down

# Ou usar porta diferente
uvicorn main:app --host 0.0.0.0 --port 8003 --reload
```

**Erro de dependências**:
```bash
# Reinstalar dependências
pip install --force-reinstall -r requirements.txt
```

## 📚 Documentação da API

Após executar a aplicação, acesse:

- **Swagger UI**: http://localhost:8002/docs
- **ReDoc**: http://localhost:8002/redoc
- **Health Check**: http://localhost:8002/health

## 🔌 Endpoints

### 1. Lançar Sonda e Configurar Malha

**POST** `/api/v1/probes/`

```json
{
    "x": 5,
    "y": 5,
    "direction": "NORTH"
}
```

**Resposta:**
```json
{
    "id": "abc123",
    "x": 0,
    "y": 0,
    "direction": "NORTH"
}
```

### 2. Mover Sonda

**POST** `/api/v1/probes/{probe_id}/move`

```json
{
    "commands": "MRM"
}
```

**Resposta:**
```json
{
    "id": "abc123",
    "x": 1,
    "y": 1,
    "direction": "EAST",
    "success": true,
    "message": "Comandos executados com sucesso"
}
```

### 3. Listar Todas as Sondas

**GET** `/api/v1/probes/`

**Resposta:**
```json
{
    "probes": [
        {
            "id": "abc123",
            "x": 1,
            "y": 1,
            "direction": "EAST"
        }
    ]
}
```

## 🎮 Comandos de Movimento

- **M**: Move a sonda 1 espaço na direção atual
- **L**: Rotaciona a sonda 90° para a esquerda
- **R**: Rotaciona a sonda 90° para a direita

## 🧪 Testes

```bash
# Executar todos os testes
pytest tests/

# Executar com cobertura
pytest tests/ --cov=src

# Executar testes específicos
pytest tests/test_probe.py
```

## 📁 Estrutura do Projeto

```
Sonda-em-Marte/
├── src/
│   ├── domain/
│   │   ├── entities/
│   │   │   ├── probe.py
│   │   │   ├── plateau.py
│   │   │   └── __init__.py
│   │   └── repositories/
│   │       ├── probe_repository.py
│   │       └── __init__.py
│   ├── application/
│   │   └── use_cases/
│   │       ├── launch_probe_use_case.py
│   │       ├── move_probe_use_case.py
│   │       ├── list_probes_use_case.py
│   │       └── __init__.py
│   ├── infrastructure/
│   │   ├── repositories/
│   │   │   ├── in_memory_probe_repository.py
│   │   │   └── __init__.py
│   │   ├── controllers/
│   │   │   ├── probe_controller.py
│   │   │   └── __init__.py
│   │   └── __init__.py
│   └── main.py
├── tests/
│   ├── test_probe.py
│   ├── test_use_cases.py
│   ├── test_repository.py
│   └── __init__.py
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── README.md
```

## 🔧 Tecnologias Utilizadas

### 🐍 Backend
- **Python 3.11+** - Linguagem principal
- **FastAPI** - Framework web moderno, rápido e com documentação automática
- **Pydantic** - Validação de dados e serialização
- **Uvicorn** - Servidor ASGI de alta performance

### 🧪 Testes e Qualidade
- **Pytest** - Framework de testes unitários
- **Pytest-asyncio** - Suporte a testes assíncronos
- **Requests** - Biblioteca para testes de integração

### 🐳 Containerização
- **Docker** - Containerização da aplicação
- **Docker Compose** - Orquestração de containers

### 📋 Validação e Documentação
- **Pydantic Validators** - Validação robusta de entrada
- **Swagger UI** - Documentação interativa da API
- **ReDoc** - Documentação alternativa da API


## 📝 Exemplo de Uso

### Opção 1: Script Python (Recomendado)

```bash
# Executar o exemplo completo
python3 exemplo_uso.py
```

### Opção 2: Comandos cURL

```bash
# 1. Lançar uma sonda
curl -X POST "http://localhost:8002/api/v1/probes/" \
     -H "Content-Type: application/json" \
     -d '{"x": 5, "y": 5, "direction": "NORTH"}'

# 2. Mover a sonda (usando o ID retornado)
curl -X POST "http://localhost:8002/api/v1/probes/{probe_id}/move" \
     -H "Content-Type: application/json" \
     -d '{"commands": "MRM"}'

# 3. Listar todas as sondas
curl -X GET "http://localhost:8002/api/v1/probes/"
```

