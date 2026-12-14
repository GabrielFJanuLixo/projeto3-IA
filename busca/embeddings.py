"""Preparação do embedding de uma pergunta."""
from integracoes.embeddings import embed_normalizados


def embed_consulta(pergunta):
    return embed_normalizados([f"task: question answering | query: {pergunta}"])
