"""Configurações da indexação. Tudo que vale citar no relatório fica aqui."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
DIR_CHUNKS = RAIZ / "dados" / "chunks"
DIR_INDICE = RAIZ / "dados" / "indices"

MODELO_EMBEDDING = "gemini-embedding-2"
DIMENSAO = 768
TAMANHO_LOTE = 100

# Parâmetros dos índices
HNSW_M = 32
HNSW_EF_CONSTRUCTION = 200
HNSW_EF_SEARCH = 64
IVF_NPROBE = 8
PQ_M = 96  # subvetores; precisa dividir DIMENSAO
