"""Configurações compartilhadas. Tudo que vale citar no relatório fica aqui."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CHUNKS = RAIZ / "data" / "chunks.jsonl"
DIR_INDICE = RAIZ / "index"
DIR_RESULTADOS = RAIZ / "results"
PERGUNTAS = RAIZ / "eval" / "perguntas.jsonl"

MODELO_EMBEDDING = "gemini-embedding-2"
DIMENSAO = 768
TAMANHO_LOTE = 100
MODELO_LLM = "gemini-3.8-flash"

# Parâmetros dos índices
HNSW_M = 32
HNSW_EF_CONSTRUCTION = 200
HNSW_EF_SEARCH = 64
IVF_NPROBE = 8
PQ_M = 96  # subvetores; precisa dividir DIMENSAO
