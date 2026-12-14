"""Formatos das correções estruturadas produzidas pelo modelo avaliador."""
from typing import Literal

from pydantic import BaseModel


class Correcao(BaseModel):
    veredito: Literal["correta", "parcial", "incorreta"]
    contradiz: bool
    justificativa: str


class Fidelidade(BaseModel):
    fiel: bool
    sem_apoio: str
