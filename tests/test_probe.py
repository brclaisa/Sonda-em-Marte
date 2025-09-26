import pytest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from domain.entities import Probe, Direction, Position


class TestProbe:
    def test_probe_initialization(self):
        """Testa a inicialização de uma sonda."""
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        
        assert probe.id == "test-1"
        assert probe.x == 0
        assert probe.y == 0
        assert probe.direction == Direction.NORTH
        assert probe.plateau_width == 5
        assert probe.plateau_height == 5
        assert probe.position == Position(0, 0)
    
    def test_move_forward_north(self):
        """Testa movimento para o norte."""
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        
        success = probe.move_forward()
        
        assert success is True
        assert probe.x == 0
        assert probe.y == 1
        assert probe.direction == Direction.NORTH
    
    def test_move_forward_east(self):
        """Testa movimento para o leste."""
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.EAST,
            plateau_width=5,
            plateau_height=5
        )
        
        success = probe.move_forward()
        
        assert success is True
        assert probe.x == 1
        assert probe.y == 0
        assert probe.direction == Direction.EAST
    
    def test_move_forward_south(self):
        """Testa movimento para o sul."""
        probe = Probe(
            id="test-1",
            x=1,
            y=1,
            direction=Direction.SOUTH,
            plateau_width=5,
            plateau_height=5
        )
        
        success = probe.move_forward()
        
        assert success is True
        assert probe.x == 1
        assert probe.y == 0
        assert probe.direction == Direction.SOUTH
    
    def test_move_forward_west(self):
        """Testa movimento para o oeste."""
        probe = Probe(
            id="test-1",
            x=1,
            y=0,
            direction=Direction.WEST,
            plateau_width=5,
            plateau_height=5
        )
        
        success = probe.move_forward()
        
        assert success is True
        assert probe.x == 0
        assert probe.y == 0
        assert probe.direction == Direction.WEST
    
    def test_move_out_of_bounds_north(self):
        """Testa movimento para fora dos limites (norte)."""
        probe = Probe(
            id="test-1",
            x=0,
            y=5,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        
        success = probe.move_forward()
        
        assert success is False
        assert probe.x == 0
        assert probe.y == 5  # Posição não deve mudar
    
    def test_move_out_of_bounds_south(self):
        """Testa movimento para fora dos limites (sul)."""
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.SOUTH,
            plateau_width=5,
            plateau_height=5
        )
        
        success = probe.move_forward()
        
        assert success is False
        assert probe.x == 0
        assert probe.y == 0  # Posição não deve mudar
    
    def test_turn_left(self):
        """Testa rotação para a esquerda."""
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        
        probe.turn_left()
        assert probe.direction == Direction.WEST
        
        probe.turn_left()
        assert probe.direction == Direction.SOUTH
        
        probe.turn_left()
        assert probe.direction == Direction.EAST
        
        probe.turn_left()
        assert probe.direction == Direction.NORTH
    
    def test_turn_right(self):
        """Testa rotação para a direita."""
        probe = Probe(
            id="test-1",
            x=0,
            y=0,
            direction=Direction.NORTH,
            plateau_width=5,
            plateau_height=5
        )
        
        probe.turn_right()
        assert probe.direction == Direction.EAST
        
        probe.turn_right()
        assert probe.direction == Direction.SOUTH
        
        probe.turn_right()
        assert probe.direction == Direction.WEST
        
        probe.turn_right()
        assert probe.direction == Direction.NORTH
