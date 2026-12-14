"""Compara a resposta do LLM com e sem RAG.

uso: poetry run task ask "qual óleo usar no motor?" [--indice hnsw] [-k 5]
"""
import argparse
import time

from kicks_rag.indexacao import chunks as modulo_chunks
from kicks_rag.indexacao import indices
from kicks_rag.rag import responder_com_rag, responder_sem_rag


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pergunta")
    ap.add_argument("--indice", choices=indices.TIPOS, default="flat")
    ap.add_argument("-k", type=int, default=5)
    a = ap.parse_args()
    chunks = modulo_chunks.carregar()
    indice = indices.carregar(a.indice, chunks)

    t0 = time.perf_counter()
    sem = responder_sem_rag(a.pergunta)
    t1 = time.perf_counter()
    com, achados = responder_com_rag(a.pergunta, indice, chunks, a.k)
    t2 = time.perf_counter()
    print(f"=== SEM RAG ({t1 - t0:.1f}s)\n{sem}\n")
    print(f"=== COM RAG ({t2 - t1:.1f}s)\n{com}\n")
    print("Páginas recuperadas:", [c["page"] for _, c in achados])


if __name__ == "__main__":
    main()
