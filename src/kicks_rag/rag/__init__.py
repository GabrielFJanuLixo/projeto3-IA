"""Geração de respostas com o Gemini, com e sem os trechos recuperados."""
from google.genai import types

from kicks_rag.indexacao import indices
from kicks_rag.indexacao.embeddings import cliente, com_retry, embed_consulta

MODELO_LLM = "gemini-3.8-flash"

PROMPT_RAG = """Você responde dúvidas sobre o Nissan Kicks usando APENAS os trechos do manual abaixo.
Cite a página entre colchetes, ex.: [pág. 41]. Se a resposta não estiver nos trechos, diga que não encontrou.

Trechos:
{contexto}

Pergunta: {pergunta}"""

PROMPT_SEM_RAG = "Responda à dúvida sobre o Nissan Kicks.\n\nPergunta: {pergunta}"


def gerar(prompt):
    r = com_retry(lambda: cliente().models.generate_content(
        model=MODELO_LLM, contents=prompt,
        config=types.GenerateContentConfig(temperature=0)))
    return r.text


def responder_sem_rag(pergunta):
    return gerar(PROMPT_SEM_RAG.format(pergunta=pergunta))


def responder_com_rag(pergunta, indice, chunks, k=5):
    achados = indices.buscar(indice, embed_consulta(pergunta), chunks, k)
    contexto = "\n\n".join(f"[pág. {c['page']}] {c['text']}" for _, c in achados)
    return gerar(PROMPT_RAG.format(contexto=contexto, pergunta=pergunta)), achados
