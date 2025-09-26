#!/usr/bin/env python3
"""
Exemplo de uso da API da Sonda em Marte
"""

import requests
import json
import time

BASE_URL = "http://localhost:8002"

def testar_api():
    """Testa todos os endpoints da API"""
    print("🚀 Testando API da Sonda em Marte")
    print("=" * 50)
    
    # 1. Verificar saúde da API
    print("\n1. Verificando saúde da API...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Resposta: {response.json()}")
    
    # 2. Lançar primeira sonda
    print("\n2. Lançando primeira sonda...")
    probe_data = {
        "x": 5,
        "y": 5,
        "direction": "NORTH"
    }
    response = requests.post(f"{BASE_URL}/api/v1/probes/", json=probe_data)
    print(f"Status: {response.status_code}")
    probe1 = response.json()
    print(f"Sonda 1 criada: {json.dumps(probe1, indent=2)}")
    
    # 3. Lançar segunda sonda
    print("\n3. Lançando segunda sonda...")
    probe_data = {
        "x": 3,
        "y": 3,
        "direction": "EAST"
    }
    response = requests.post(f"{BASE_URL}/api/v1/probes/", json=probe_data)
    print(f"Status: {response.status_code}")
    probe2 = response.json()
    print(f"Sonda 2 criada: {json.dumps(probe2, indent=2)}")
    
    # 4. Mover primeira sonda
    print("\n4. Movendo primeira sonda (comandos: MRM)...")
    move_data = {"commands": "MRM"}
    response = requests.post(
        f"{BASE_URL}/api/v1/probes/{probe1['id']}/move", 
        json=move_data
    )
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Resultado: {json.dumps(result, indent=2)}")
    
    # 5. Mover segunda sonda
    print("\n5. Movendo segunda sonda (comandos: MMLR)...")
    move_data = {"commands": "MMLR"}
    response = requests.post(
        f"{BASE_URL}/api/v1/probes/{probe2['id']}/move", 
        json=move_data
    )
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Resultado: {json.dumps(result, indent=2)}")
    
    # 6. Listar todas as sondas
    print("\n6. Listando todas as sondas...")
    response = requests.get(f"{BASE_URL}/api/v1/probes/")
    print(f"Status: {response.status_code}")
    probes = response.json()
    print(f"Todas as sondas: {json.dumps(probes, indent=2)}")
    
    # 7. Testar movimento inválido
    print("\n7. Testando movimento inválido (sair dos limites)...")
    move_data = {"commands": "MMMMMMMMMM"}  # Tentar sair dos limites
    response = requests.post(
        f"{BASE_URL}/api/v1/probes/{probe1['id']}/move", 
        json=move_data
    )
    print(f"Status: {response.status_code}")
    result = response.json()
    print(f"Resultado: {json.dumps(result, indent=2)}")
    
    print("\n✅ Teste da API concluído com sucesso!")

if __name__ == "__main__":
    try:
        testar_api()
    except requests.exceptions.ConnectionError:
        print("❌ Erro: Não foi possível conectar à API.")
        print("Certifique-se de que a API está rodando em http://localhost:8002")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
