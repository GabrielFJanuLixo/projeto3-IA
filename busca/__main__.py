"""ETAPA 3: pergunta -> trechos mais parecidos do manual (sem LLM).

uso: poetry run task search "como trocar o pneu?" [--indice ivf] [-k 5]
"""
import argparse

from config import K_PADRAO, TIPOS_INDICE


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pergunta")
    ap.add_argument("--indice", choices=TIPOS_INDICE, default="flat")
    ap.add_argument("-k", type=int, default=K_PADRAO)
    a = ap.parse_args()
    from integracoes import indices as repositorio
    from busca.recuperacao import recuperar
    from ingestao.chunks import carregar_chunks

    chunks = carregar_chunks()
    indice = repositorio.carregar(a.indice, chunks)
    for nota, c in recuperar(a.pergunta, indice, chunks, a.k):
        print(f"\n[{nota:.3f}] pág. {c['page']} | {c['section']}\n{c['text'][:300]}")


if __name__ == "__main__":
    main()
