import uuid
import string
import random
from typing import Optional
from domain.entities import Probe, Direction, Plateau
from domain.repositories import ProbeRepository


class LaunchProbeRequest:
    def __init__(self, x: int, y: int, direction: str):
        self.x = x
        self.y = y
        self.direction = direction


class LaunchProbeResponse:
    def __init__(self, id: str, x: int, y: int, direction: str):
        self.id = id
        self.x = x
        self.y = y
        self.direction = direction


def generate_short_id() -> str:
    """Gera um ID único de 5 caracteres alfanuméricos."""
    characters = string.ascii_letters + string.digits  # A-Z, a-z, 0-9
    return ''.join(random.choices(characters, k=5))


class LaunchProbeUseCase:
    def __init__(self, probe_repository: ProbeRepository):
        self.probe_repository = probe_repository
    
    def execute(self, request: LaunchProbeRequest) -> LaunchProbeResponse:
        """Executa o caso de uso de lançar uma sonda."""
        # Validar direção
        try:
            direction = Direction(request.direction.upper())
        except ValueError:
            raise ValueError(f"Direção inválida: {request.direction}")
        
        # Validar dimensões do planalto
        if request.x <= 0 or request.y <= 0:
            raise ValueError("As dimensões do planalto devem ser maiores que zero")
        
        # Criar planalto
        plateau = Plateau(request.x, request.y)
        
        # Criar sonda com ID único de 5 caracteres
        probe_id = generate_short_id()
        probe = Probe(
            id=probe_id,
            x=0,  # Sempre inicia em (0,0)
            y=0,
            direction=direction,
            plateau_width=plateau.width,
            plateau_height=plateau.height
        )
        
        # Salvar sonda
        saved_probe = self.probe_repository.save(probe)
        
        return LaunchProbeResponse(
            id=saved_probe.id,
            x=saved_probe.x,
            y=saved_probe.y,
            direction=saved_probe.direction.value
        )
