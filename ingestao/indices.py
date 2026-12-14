"""Construção dos índices FAISS FLAT e IVF."""
import math

import faiss

from config import IVF_NPROBE


def numero_de_grupos(n):
    """nlist ~ sqrt(n), com pelo menos 39 vetores de treino por grupo."""
    return max(1, min(int(math.sqrt(n)), n // 39))


def construir(tipo, vetores):
    n, d = vetores.shape
    if tipo == "flat":
        indice = faiss.IndexFlatIP(d)
    elif tipo == "ivf":
        nlist = numero_de_grupos(n)
        indice = faiss.IndexIVFFlat(faiss.IndexFlatIP(d), d, nlist, faiss.METRIC_INNER_PRODUCT)
        indice.train(vetores)
        indice.nprobe = min(IVF_NPROBE, nlist)
    else:
        raise ValueError(tipo)
    indice.add(vetores)
    return indice

