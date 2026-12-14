"""Gera os embeddings dos chunks e cria os quatro índices.

uso: poetry run task index
"""
import time

import faiss

from kicks_rag.indexacao import chunks as modulo_chunks
from kicks_rag.indexacao import indices
from kicks_rag.indexacao.config import DIR_INDICE
from kicks_rag.indexacao.embeddings import embed_documentos


def main():
    chunks = modulo_chunks.carregar()
    vetores = embed_documentos(chunks)
    prontos = {}
    for tipo in indices.TIPOS:
        t0 = time.perf_counter()
        prontos[tipo] = indices.construir(tipo, vetores)
        tempo = (time.perf_counter() - t0) * 1000
        tamanho = faiss.serialize_index(prontos[tipo]).nbytes / 1024
        print(f"{tipo:6s} construído em {tempo:8.1f} ms | {tamanho:8.0f} KB")
    indices.salvar(prontos, chunks)
    print(f"índices salvos em {DIR_INDICE}")


if __name__ == "__main__":
    main()
