import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from application.use_cases import (
    LaunchProbeUseCase, LaunchProbeRequest,
    MoveProbeUseCase, MoveProbeRequest,
    ListProbesUseCase
)
from infrastructure.repositories import InMemoryProbeRepository


class TestLaunchProbeUseCase:
    def test_launch_probe_success(self):
        """Testa lançamento de sonda com sucesso."""
        repository = InMemoryProbeRepository()
        use_case = LaunchProbeUseCase(repository)
        
        request = LaunchProbeRequest(x=5, y=5, direction="NORTH")
        response = use_case.execute(request)
        
        assert response.x == 0
        assert response.y == 0
        assert response.direction == "NORTH"
        assert response.id is not None
        
        # Verificar se foi salva no repositório
        probe = repository.find_by_id(response.id)
        assert probe is not None
        assert probe.direction.value == "NORTH"
    
    def test_launch_probe_invalid_direction(self):
        """Testa lançamento com direção inválida."""
        repository = InMemoryProbeRepository()
        use_case = LaunchProbeUseCase(repository)
        
        request = LaunchProbeRequest(x=5, y=5, direction="INVALID")
        
        with pytest.raises(ValueError, match="Direção inválida"):
            use_case.execute(request)
    
    def test_launch_probe_invalid_dimensions(self):
        """Testa lançamento com dimensões inválidas."""
        repository = InMemoryProbeRepository()
        use_case = LaunchProbeUseCase(repository)
        
        request = LaunchProbeRequest(x=0, y=5, direction="NORTH")
        
        with pytest.raises(ValueError, match="As dimensões do planalto devem ser maiores que zero"):
            use_case.execute(request)


class TestMoveProbeUseCase:
    def test_move_probe_success(self):
        """Testa movimento de sonda com sucesso."""
        repository = InMemoryProbeRepository()
        use_case = MoveProbeUseCase(repository)
        
        # Primeiro, criar uma sonda
        from domain.entities import Probe, Direction
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        repository.save(probe)
        
        # Mover a sonda
        request = MoveProbeRequest(probe_id="test-1", commands="MRM")
        response = use_case.execute(request)
        
        assert response.success is True
        assert response.x == 1
        assert response.y == 1
        assert response.direction == "EAST"
    
    def test_move_probe_not_found(self):
        """Testa movimento de sonda inexistente."""
        repository = InMemoryProbeRepository()
        use_case = MoveProbeUseCase(repository)
        
        request = MoveProbeRequest(probe_id="nonexistent", commands="M")
        response = use_case.execute(request)
        
        assert response.success is False
        assert "Sonda não encontrada" in response.message
    
    def test_move_probe_invalid_commands(self):
        """Testa movimento com comandos inválidos."""
        repository = InMemoryProbeRepository()
        use_case = MoveProbeUseCase(repository)
        
        # Primeiro, criar uma sonda
        from domain.entities import Probe, Direction
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        repository.save(probe)
        
        request = MoveProbeRequest(probe_id="test-1", commands="MXL")
        response = use_case.execute(request)
        
        assert response.success is False
        assert "Sequência de comandos inválida" in response.message
    
    def test_move_probe_out_of_bounds(self):
        """Testa movimento que sairia dos limites."""
        repository = InMemoryProbeRepository()
        use_case = MoveProbeUseCase(repository)
        
        # Primeiro, criar uma sonda na borda
        from domain.entities import Probe, Direction
        probe = Probe(
            id="test-1",
            x=5,
            y=5,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        repository.save(probe)
        
        request = MoveProbeRequest(probe_id="test-1", commands="M")
        response = use_case.execute(request)
        
        assert response.success is False
        assert "Movimento inválido" in response.message


class TestListProbesUseCase:
    def test_list_probes_empty(self):
        """Testa listagem quando não há sondas."""
        repository = InMemoryProbeRepository()
        use_case = ListProbesUseCase(repository)
        
        response = use_case.execute()
        
        assert len(response.probes) == 0
    
    def test_list_probes_with_data(self):
        """Testa listagem com sondas existentes."""
        repository = InMemoryProbeRepository()
        use_case = ListProbesUseCase(repository)
        
        # Criar sondas
        from domain.entities import Probe, Direction
        probe1 = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        probe2 = Probe(
            id="test-2",
            x=1,
            y=1,
            direction=Direction.EAST,
            plateau_width=5,
            plateau_height=5
        )
        
        repository.save(probe1)
        repository.save(probe2)
        
        response = use_case.execute()
        
        assert len(response.probes) == 2
        assert any(p.id == "test-1" for p in response.probes)
        assert any(p.id == "test-2" for p in response.probes)
