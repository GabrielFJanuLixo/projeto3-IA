"""Geração de vetores normalizados para documentos e consultas."""
import numpy as np

from integracoes.gemini import embed_textos


def embed_normalizados(textos):
    """Normaliza os vetores para usar produto interno como similaridade cosseno."""
    vetores = np.array(embed_textos(textos), dtype="float32")
    return vetores / np.linalg.norm(vetores, axis=1, keepdims=True)


