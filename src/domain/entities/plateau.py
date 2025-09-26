from dataclasses import dataclass


@dataclass
class Plateau:
    width: int
    height: int
    
    def __post_init__(self):
        if self.width < 0 or self.height < 0:
            raise ValueError("As dimensões do planalto devem ser positivas")
