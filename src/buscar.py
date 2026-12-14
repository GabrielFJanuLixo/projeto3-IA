"""uso: python src/buscar.py "como trocar o pneu?" [--indice hnsw] [-k 5]"""
import argparse

import chunks as modulo_chunks
import indices
from gemini import embed_consulta


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pergunta")
    ap.add_argument("--indice", choices=indices.TIPOS, default="flat")
    ap.add_argument("-k", type=int, default=5)
    a = ap.parse_args()
    chunks = modulo_chunks.carregar()
    indice = indices.carregar(a.indice, chunks)
    for nota, c in indices.buscar(indice, embed_consulta(a.pergunta), chunks, a.k):
        print(f"\n[{nota:.3f}] {c['id']} (pág. {c['page']}, {c.get('section', '')})\n{c['text'][:300]}")


if __name__ == "__main__":
    main()
