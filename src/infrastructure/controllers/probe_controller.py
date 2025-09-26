from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, validator
from typing import List
import re

from application.use_cases import (
    LaunchProbeUseCase, LaunchProbeRequest,
    MoveProbeUseCase, MoveProbeRequest,
    ListProbesUseCase, ProbeInfo
)
from infrastructure.repositories import InMemoryProbeRepository

router = APIRouter(prefix="/api/v1/probes", tags=["probes"])

# Inicializar repositório e casos de uso
probe_repository = InMemoryProbeRepository()
launch_probe_use_case = LaunchProbeUseCase(probe_repository)
move_probe_use_case = MoveProbeUseCase(probe_repository)
list_probes_use_case = ListProbesUseCase(probe_repository)


class LaunchProbeRequestModel(BaseModel):
    x: int = Field(..., gt=0, le=100, description="Largura do planalto (1-100)")
    y: int = Field(..., gt=0, le=100, description="Altura do planalto (1-100)")
    direction: str = Field(..., description="Direção inicial da sonda")
    
    @validator('direction')
    def validate_direction(cls, v):
        valid_directions = {'NORTH', 'SOUTH', 'EAST', 'WEST'}
        if v.upper() not in valid_directions:
            raise ValueError(f'Direção deve ser uma de: {", ".join(valid_directions)}')
        return v.upper()
    
    class Config:
        json_schema_extra = {
            "example": {
                "x": 5,
                "y": 5,
                "direction": "NORTH"
            }
        }


class LaunchProbeResponseModel(BaseModel):
    id: str
    x: int
    y: int
    direction: str


class MoveProbeRequestModel(BaseModel):
    commands: str = Field(..., min_length=1, max_length=50, description="Sequência de comandos (M, L, R)")
    
    @validator('commands')
    def validate_commands(cls, v):
        valid_commands = {'M', 'L', 'R'}
        invalid_chars = [char for char in v.upper() if char not in valid_commands]
        if invalid_chars:
            raise ValueError(f'Comandos inválidos: {", ".join(invalid_chars)}. Use apenas M, L ou R')
        return v.upper()
    
    class Config:
        json_schema_extra = {
            "example": {
                "commands": "MRM"
            }
        }


class MoveProbeResponseModel(BaseModel):
    id: str
    x: int
    y: int
    direction: str
    success: bool
    message: str = ""


class ProbeInfoModel(BaseModel):
    id: str
    x: int
    y: int
    direction: str


class ListProbesResponseModel(BaseModel):
    probes: List[ProbeInfoModel]


@router.post("/", response_model=LaunchProbeResponseModel)
async def launch_probe(request: LaunchProbeRequestModel):
    """Lança uma nova sonda e configura a malha do planalto."""
    try:
        use_case_request = LaunchProbeRequest(
            x=request.x,
            y=request.y,
            direction=request.direction
        )
        
        response = launch_probe_use_case.execute(use_case_request)
        
        return LaunchProbeResponseModel(
            id=response.id,
            x=response.x,
            y=response.y,
            direction=response.direction
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/{probe_id}/move", response_model=MoveProbeResponseModel)
async def move_probe(probe_id: str, request: MoveProbeRequestModel):
    """Move uma sonda baseado nos comandos fornecidos."""
    try:
        # Validar formato do probe_id (5 caracteres alfanuméricos)
        if not re.match(r'^[a-zA-Z0-9]{5}$', probe_id):
            raise HTTPException(status_code=400, detail="ID da sonda inválido (deve ter 5 caracteres alfanuméricos)")
        
        use_case_request = MoveProbeRequest(
            probe_id=probe_id,
            commands=request.commands
        )
        
        response = move_probe_use_case.execute(use_case_request)
        
        return MoveProbeResponseModel(
            id=response.id,
            x=response.x,
            y=response.y,
            direction=response.direction,
            success=response.success,
            message=response.message
        )
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erro interno do servidor")


@router.get("/", response_model=ListProbesResponseModel)
async def list_probes():
    """Lista todas as sondas lançadas."""
    try:
        response = list_probes_use_case.execute()
        
        probe_models = [
            ProbeInfoModel(
                id=probe.id,
                x=probe.x,
                y=probe.y,
                direction=probe.direction
            )
            for probe in response.probes
        ]
        
        return ListProbesResponseModel(probes=probe_models)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erro interno do servidor")
