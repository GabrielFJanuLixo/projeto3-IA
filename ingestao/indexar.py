"""ETAPA 2: chunks -> embeddings -> índices.

Entrada: dados/chunks/*.json     Saída: dados/indices/

uso: poetry run task index
"""
import time

import faiss

from rag import indices
from rag.config import DIR_INDICE
from rag.gemini import embed_documentos
from rag.leitura import carregar_chunks


def main():
    chunks = carregar_chunks()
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
