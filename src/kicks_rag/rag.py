"""ETAPA 4: pergunta -> resposta do Gemini, com e sem os trechos do manual.

uso: poetry run task ask "qual óleo usar no motor?" [--indice hnsw] [-k 5]
"""
import argparse
import time

from kicks_rag import indices
from kicks_rag.buscar import recuperar
from kicks_rag.config import K_PADRAO
from kicks_rag.gemini import gerar
from kicks_rag.leitura import carregar_chunks

PROMPT_RAG = """Você responde dúvidas sobre o Nissan Kicks usando APENAS os trechos do manual abaixo.
Cite a página entre colchetes, ex.: [pág. 41]. Se a resposta não estiver nos trechos, diga que não encontrou.

Trechos:
{contexto}

Pergunta: {pergunta}"""

PROMPT_SEM_RAG = "Responda à dúvida sobre o Nissan Kicks.\n\nPergunta: {pergunta}"


def responder_sem_rag(pergunta):
    return gerar(PROMPT_SEM_RAG.format(pergunta=pergunta))


def responder_com_rag(pergunta, indice, chunks, k=K_PADRAO):
    """Devolve (resposta, trechos usados)."""
    achados = recuperar(pergunta, indice, chunks, k)
    contexto = "\n\n".join(f"[pág. {c['page']}] {c['text']}" for _, c in achados)
    return gerar(PROMPT_RAG.format(contexto=contexto, pergunta=pergunta)), achados


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pergunta")
    ap.add_argument("--indice", choices=indices.TIPOS, default="flat")
    ap.add_argument("-k", type=int, default=K_PADRAO)
    a = ap.parse_args()
    chunks = carregar_chunks()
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
