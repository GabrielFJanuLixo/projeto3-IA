"""Recuperação dos chunks mais próximos de uma pergunta."""
from integracoes.gemini import embed_normalizados
from config import K_PADRAO


def validar_k(k, quantidade):
    if not 1 <= k <= quantidade:
        raise ValueError(f"k deve estar entre 1 e {quantidade}; recebido: {k}.")


def embed_consulta(pergunta):
    return embed_normalizados([f"task: question answering | query: {pergunta}"])


def mais_proximos(indice, vetor, chunks, k):
    """Devolve [(similaridade, chunk)] do mais parecido para o menos."""
    validar_k(k, len(chunks))
    notas, posicoes = indice.search(vetor, k)
    return [(float(s), chunks[i]) for s, i in zip(notas[0], posicoes[0]) if i >= 0]


def recuperar(pergunta, indice, chunks, k=K_PADRAO):
    """Transforma a pergunta em vetor e devolve os k chunks mais próximos."""
    validar_k(k, len(chunks))
    if not pergunta.strip():
        raise ValueError("A pergunta não pode estar vazia.")
    return mais_proximos(indice, embed_consulta(pergunta), chunks, k)
