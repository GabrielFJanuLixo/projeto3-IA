"""Todas as configurações do projeto: caminhos, modelos e parâmetros.

Para mudar um experimento, mude aqui.
"""
from pathlib import Path

# Caminhos
RAIZ = Path(__file__).resolve().parent
DIR_PDF = RAIZ / "dados"                        # PDFs de entrada
DIR_CHUNKS = RAIZ / "dados" / "chunks"          # saída da ingestão
DIR_INDICE = RAIZ / "dados" / "indices"         # índices e cache de embeddings
DIR_RESULTADOS = RAIZ / "dados" / "resultados"  # CSVs das avaliações
DIR_AVALIACAO = RAIZ / "avaliacao"             # perguntas e respostas
PERGUNTAS = DIR_AVALIACAO / "perguntas.jsonl"

# Modelos do Gemini
MODELO_EMBEDDING = "gemini-embedding-2"
MODELO_LLM = "gemini-3.8-flash"   # responde
MODELO_JUIZ = "gemini-3.7-flash"  # corrige as respostas na avaliação
DIMENSAO = 768                    # tamanho de cada vetor
TAMANHO_LOTE = 100                # textos por chamada de embedding

# Chunking (caracteres)
TAMANHO_CHUNK = 1400
SOBREPOSICAO_CHUNK = 250

# Busca
K_PADRAO = 5  # quantos trechos são recuperados

# Índice IVF
IVF_NPROBE = 8  # quantos grupos são visitados em cada busca

ESTRATEGIAS_BUSCA = ("flat", "ivf")
