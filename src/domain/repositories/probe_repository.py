from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities import Probe


class ProbeRepository(ABC):
    """Interface para repositório de sondas."""
    
    @abstractmethod
    def save(self, probe: Probe) -> Probe:
        """Salva uma sonda no repositório."""
        pass
    
    @abstractmethod
    def find_by_id(self, probe_id: str) -> Optional[Probe]:
        """Busca uma sonda pelo ID."""
        pass
    
    @abstractmethod
    def find_all(self) -> List[Probe]:
        """Retorna todas as sondas."""
        pass
    
    @abstractmethod
    def update(self, probe: Probe) -> Probe:
        """Atualiza uma sonda existente."""
        pass
