"""ETAPA 3: pergunta -> trechos mais parecidos do manual (sem LLM).

uso: poetry run task search "como trocar o pneu?" [--indice hnsw] [-k 5]
"""
import argparse

from kicks_rag import indices
from kicks_rag.config import K_PADRAO
from kicks_rag.gemini import embed_consulta
from kicks_rag.leitura import carregar_chunks


def recuperar(pergunta, indice, chunks, k=K_PADRAO):
    """Transforma a pergunta em vetor e devolve os k chunks mais próximos."""
    return indices.mais_proximos(indice, embed_consulta(pergunta), chunks, k)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pergunta")
    ap.add_argument("--indice", choices=indices.TIPOS, default="flat")
    ap.add_argument("-k", type=int, default=K_PADRAO)
    a = ap.parse_args()
    chunks = carregar_chunks()
    indice = indices.carregar(a.indice, chunks)
    for nota, c in recuperar(a.pergunta, indice, chunks, a.k):
        print(f"\n[{nota:.3f}] pág. {c['page']} | {c['section']}\n{c['text'][:300]}")


if __name__ == "__main__":
    main()
