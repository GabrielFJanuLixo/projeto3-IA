"""Lê data/chunks.jsonl, gera os embeddings e cria os quatro índices.

uso: python src/indexar.py
"""
import time

import faiss

import chunks as modulo_chunks
import indices
from config import DIR_INDICE
from gemini import embed_documentos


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
