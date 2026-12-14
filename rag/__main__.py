"""ETAPA 4: pergunta -> resposta do Gemini, com e sem os trechos do manual.

uso: poetry run task ask "qual óleo usar no motor?" [--estrategia ivf] [-k 5]
"""
import argparse
import time

from config import K_PADRAO, ESTRATEGIAS_BUSCA


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pergunta")
    ap.add_argument("--estrategia", choices=ESTRATEGIAS_BUSCA, default="flat")
    ap.add_argument("-k", type=int, default=K_PADRAO)
    a = ap.parse_args()
    from integracoes import indices as repositorio
    from busca.recuperacao import validar_k
    from ingestao.chunks import carregar_chunks
    from rag.responder import responder_com_rag, responder_sem_rag

    chunks = carregar_chunks()
    validar_k(a.k, len(chunks))
    indice = repositorio.carregar(a.estrategia, chunks)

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
