import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from domain.entities import Probe, Direction
from infrastructure.repositories import InMemoryProbeRepository


class TestInMemoryProbeRepository:
    def test_save_probe(self):
        """Testa salvamento de sonda."""
        repository = InMemoryProbeRepository()
        
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        
        saved_probe = repository.save(probe)
        
        assert saved_probe.id == probe.id
        assert repository.find_by_id("test-1") is not None
    
    def test_find_by_id_existing(self):
        """Testa busca de sonda existente."""
        repository = InMemoryProbeRepository()
        
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        repository.save(probe)
        
        found_probe = repository.find_by_id("test-1")
        
        assert found_probe is not None
        assert found_probe.id == "test-1"
    
    def test_find_by_id_nonexistent(self):
        """Testa busca de sonda inexistente."""
        repository = InMemoryProbeRepository()
        
        found_probe = repository.find_by_id("nonexistent")
        
        assert found_probe is None
    
    def test_find_all_empty(self):
        """Testa busca de todas as sondas quando vazio."""
        repository = InMemoryProbeRepository()
        
        probes = repository.find_all()
        
        assert len(probes) == 0
    
    def test_find_all_with_data(self):
        """Testa busca de todas as sondas com dados."""
        repository = InMemoryProbeRepository()
        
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
        
        probes = repository.find_all()
        
        assert len(probes) == 2
        assert any(p.id == "test-1" for p in probes)
        assert any(p.id == "test-2" for p in probes)
    
    def test_update_existing_probe(self):
        """Testa atualização de sonda existente."""
        repository = InMemoryProbeRepository()
        
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        repository.save(probe)
        
        # Modificar a sonda
        probe.x = 2
        probe.y = 3
        probe.turn_right()
        
        updated_probe = repository.update(probe)
        
        assert updated_probe.x == 2
        assert updated_probe.y == 3
        assert updated_probe.direction == Direction.EAST
        
        # Verificar se foi persistido
        found_probe = repository.find_by_id("test-1")
        assert found_probe.x == 2
        assert found_probe.y == 3
        assert found_probe.direction == Direction.EAST
    
    def test_update_nonexistent_probe(self):
        """Testa atualização de sonda inexistente."""
        repository = InMemoryProbeRepository()
        
        probe = Probe(
            id="nonexistent",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        
        with pytest.raises(ValueError, match="Sonda com ID nonexistent não encontrada"):
            repository.update(probe)
