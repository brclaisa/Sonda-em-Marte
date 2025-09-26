from typing import Optional
from domain.repositories import ProbeRepository


class MoveProbeRequest:
    def __init__(self, probe_id: str, commands: str):
        self.probe_id = probe_id
        self.commands = commands


class MoveProbeResponse:
    def __init__(self, id: str, x: int, y: int, direction: str, success: bool, message: str = ""):
        self.id = id
        self.x = x
        self.y = y
        self.direction = direction
        self.success = success
        self.message = message


class MoveProbeUseCase:
    def __init__(self, probe_repository: ProbeRepository):
        self.probe_repository = probe_repository
    
    def execute(self, request: MoveProbeRequest) -> MoveProbeResponse:
        """Executa o caso de uso de mover uma sonda."""
        # Buscar sonda
        probe = self.probe_repository.find_by_id(request.probe_id)
        if not probe:
            return MoveProbeResponse(
                id=request.probe_id,
                x=0,
                y=0,
                direction="NORTH",
                success=False,
                message="Sonda não encontrada"
            )
        
        # Validar comandos
        if not self._is_valid_commands(request.commands):
            return MoveProbeResponse(
                id=probe.id,
                x=probe.x,
                y=probe.y,
                direction=probe.direction.value,
                success=False,
                message="Sequência de comandos inválida. Use apenas M, L ou R"
            )
        
        # Executar comandos
        original_x, original_y = probe.x, probe.y
        original_direction = probe.direction
        
        for command in request.commands.upper():
            if command == 'M':
                if not probe.move_forward():
                    # Se não conseguiu mover, desfazer todos os movimentos
                    probe.x = original_x
                    probe.y = original_y
                    probe.direction = original_direction
                    return MoveProbeResponse(
                        id=probe.id,
                        x=probe.x,
                        y=probe.y,
                        direction=probe.direction.value,
                        success=False,
                        message="Movimento inválido - sonda sairia dos limites do planalto"
                    )
            elif command == 'L':
                probe.turn_left()
            elif command == 'R':
                probe.turn_right()
        
        # Salvar alterações
        self.probe_repository.update(probe)
        
        return MoveProbeResponse(
            id=probe.id,
            x=probe.x,
            y=probe.y,
            direction=probe.direction.value,
            success=True,
            message="Comandos executados com sucesso"
        )
    
    def _is_valid_commands(self, commands: str) -> bool:
        """Valida se a sequência de comandos é válida."""
        valid_commands = {'M', 'L', 'R'}
        return all(command.upper() in valid_commands for command in commands)
