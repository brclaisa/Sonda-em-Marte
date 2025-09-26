from typing import List, Optional, Dict
from domain.entities import Probe
from domain.repositories import ProbeRepository


class InMemoryProbeRepository(ProbeRepository):
    """Implementação em memória do repositório de sondas."""
    
    def __init__(self):
        self._probes: Dict[str, Probe] = {}
    
    def save(self, probe: Probe) -> Probe:
        """Salva uma sonda no repositório."""
        self._probes[probe.id] = probe
        return probe
    
    def find_by_id(self, probe_id: str) -> Optional[Probe]:
        """Busca uma sonda pelo ID."""
        return self._probes.get(probe_id)
    
    def find_all(self) -> List[Probe]:
        """Retorna todas as sondas."""
        return list(self._probes.values())
    
    def update(self, probe: Probe) -> Probe:
        """Atualiza uma sonda existente."""
        if probe.id not in self._probes:
            raise ValueError(f"Sonda com ID {probe.id} não encontrada")
        
        self._probes[probe.id] = probe
        return probe
