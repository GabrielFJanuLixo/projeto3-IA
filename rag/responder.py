"""Geração de respostas com e sem contexto recuperado do manual."""
from busca.recuperacao import recuperar
from config import K_PADRAO
from integracoes.gemini import gerar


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
