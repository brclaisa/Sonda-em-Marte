from typing import List
from domain.repositories import ProbeRepository


class ProbeInfo:
    def __init__(self, id: str, x: int, y: int, direction: str):
        self.id = id
        self.x = x
        self.y = y
        self.direction = direction


class ListProbesResponse:
    def __init__(self, probes: List[ProbeInfo]):
        self.probes = probes


class ListProbesUseCase:
    def __init__(self, probe_repository: ProbeRepository):
        self.probe_repository = probe_repository
    
    def execute(self) -> ListProbesResponse:
        """Executa o caso de uso de listar todas as sondas."""
        probes = self.probe_repository.find_all()
        
        probe_infos = [
            ProbeInfo(
                id=probe.id,
                x=probe.x,
                y=probe.y,
                direction=probe.direction.value
            )
            for probe in probes
        ]
        
        return ListProbesResponse(probes=probe_infos)
