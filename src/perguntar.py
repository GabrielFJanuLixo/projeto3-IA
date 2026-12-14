"""Compara a resposta do LLM com e sem RAG.

uso: python src/perguntar.py "qual óleo usar no motor?" [--indice hnsw] [-k 5]
"""
import argparse
import time

import chunks as modulo_chunks
import indices
from gemini import embed_consulta, gerar

PROMPT_RAG = """Você responde dúvidas sobre o Nissan Kicks usando APENAS os trechos do manual abaixo.
Cite a página entre colchetes, ex.: [pág. 41]. Se a resposta não estiver nos trechos, diga que não encontrou.

Trechos:
{contexto}

Pergunta: {pergunta}"""

PROMPT_SEM_RAG = "Responda à dúvida sobre o Nissan Kicks.\n\nPergunta: {pergunta}"


def responder_com_rag(pergunta, indice, chunks, k=5):
    achados = indices.buscar(indice, embed_consulta(pergunta), chunks, k)
    contexto = "\n\n".join(f"[pág. {c['page']}] {c['text']}" for _, c in achados)
    return gerar(PROMPT_RAG.format(contexto=contexto, pergunta=pergunta)), achados


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pergunta")
    ap.add_argument("--indice", choices=indices.TIPOS, default="flat")
    ap.add_argument("-k", type=int, default=5)
    a = ap.parse_args()
    chunks = modulo_chunks.carregar()
    indice = indices.carregar(a.indice, chunks)

    t0 = time.perf_counter()
    sem = gerar(PROMPT_SEM_RAG.format(pergunta=a.pergunta))
    t1 = time.perf_counter()
    com, achados = responder_com_rag(a.pergunta, indice, chunks, a.k)
    t2 = time.perf_counter()
    print(f"=== SEM RAG ({t1 - t0:.1f}s)\n{sem}\n")
    print(f"=== COM RAG ({t2 - t1:.1f}s)\n{com}\n")
    print("Páginas recuperadas:", [c["page"] for _, c in achados])


if __name__ == "__main__":
    main()
