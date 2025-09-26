from dataclasses import dataclass
from enum import Enum
from typing import Optional


class Direction(Enum):
    NORTH = "NORTH"
    SOUTH = "SOUTH"
    EAST = "EAST"
    WEST = "WEST"


@dataclass
class Position:
    x: int
    y: int
    
    def __add__(self, other):
        return Position(self.x + other.x, self.y + other.y)


@dataclass
class Probe:
    id: str
    x: int
    y: int
    direction: Direction
    plateau_width: int
    plateau_height: int
    
    def __post_init__(self):
        self.position = Position(self.x, self.y)
    
    def move_forward(self) -> bool:
        """Move a sonda uma posição na direção atual. Retorna True se o movimento foi válido."""
        new_position = self._calculate_new_position()
        
        if self._is_valid_position(new_position):
            self.position = new_position
            self.x = new_position.x
            self.y = new_position.y
            return True
        return False
    
    def turn_left(self):
        """Rotaciona a sonda 90 graus para a esquerda."""
        direction_map = {
            Direction.NORTH: Direction.WEST,
            Direction.WEST: Direction.SOUTH,
            Direction.SOUTH: Direction.EAST,
            Direction.EAST: Direction.NORTH
        }
        self.direction = direction_map[self.direction]
    
    def turn_right(self):
        """Rotaciona a sonda 90 graus para a direita."""
        direction_map = {
            Direction.NORTH: Direction.EAST,
            Direction.EAST: Direction.SOUTH,
            Direction.SOUTH: Direction.WEST,
            Direction.WEST: Direction.NORTH
        }
        self.direction = direction_map[self.direction]
    
    def _calculate_new_position(self) -> Position:
        """Calcula a nova posição baseada na direção atual."""
        direction_vectors = {
            Direction.NORTH: Position(0, 1),
            Direction.SOUTH: Position(0, -1),
            Direction.EAST: Position(1, 0),
            Direction.WEST: Position(-1, 0)
        }
        
        vector = direction_vectors[self.direction]
        return self.position + vector
    
    def _is_valid_position(self, position: Position) -> bool:
        """Verifica se a posição está dentro dos limites do planalto."""
        return (0 <= position.x <= self.plateau_width and 
                0 <= position.y <= self.plateau_height)
