"""Coordena embeddings, construção e persistência dos índices."""
import time

import faiss

from config import TIPOS_INDICE
from ingestao import indices
from integracoes import indices as repositorio
from ingestao.embeddings import embed_documentos


def indexar(chunks):
    vetores = embed_documentos(chunks)
    prontos = {}
    medidas = []
    for tipo in TIPOS_INDICE:
        inicio = time.perf_counter()
        prontos[tipo] = indices.construir(tipo, vetores)
        medidas.append({
            "indice": tipo,
            "tempo_ms": (time.perf_counter() - inicio) * 1000,
            "tamanho_kb": faiss.serialize_index(prontos[tipo]).nbytes / 1024,
        })
    repositorio.salvar(prontos, chunks)
    return medidas
