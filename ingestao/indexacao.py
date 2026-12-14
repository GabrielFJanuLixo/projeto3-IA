"""Gera embeddings em lotes, mantém o cache e constrói os índices."""
import hashlib
import math
import time

import faiss
import numpy as np

from config import DIMENSAO, DIR_INDICE, IVF_NPROBE, MODELO_EMBEDDING, TAMANHO_LOTE, ESTRATEGIAS_BUSCA
from integracoes import indices as repositorio
from integracoes.gemini import embed_normalizados

CACHE = DIR_INDICE / "cache_embeddings.npz"


def carregar_cache():
    if not CACHE.exists():
        return {}
    with np.load(CACHE) as arquivo:
        return dict(arquivo)


def salvar_cache(cache):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    np.savez(CACHE, **cache)


def embed_documentos(chunks):
    """Um vetor por chunk. Só chama a API para o que ainda não está no cache."""
    textos = [f"title: {c.get('section') or 'none'} | text: {c['text']}" for c in chunks]
    chaves = [hashlib.sha1(f"{MODELO_EMBEDDING}|{DIMENSAO}|{t}".encode()).hexdigest() for t in textos]
    cache = carregar_cache()
    pendentes = list({k: t for k, t in zip(chaves, textos) if k not in cache}.items())
    print(f"{len(textos)} chunks, {len(pendentes)} para embedar")
    for i in range(0, len(pendentes), TAMANHO_LOTE):
        lote = pendentes[i:i + TAMANHO_LOTE]
        for (chave, _), vetor in zip(lote, embed_normalizados([t for _, t in lote])):
            cache[chave] = vetor
        salvar_cache(cache)  # salva a cada lote, para não perder o que já foi feito
        print(f"  {i + len(lote)}/{len(pendentes)}")
    return np.stack([cache[k] for k in chaves])


def numero_de_grupos(n):
    """nlist ~ sqrt(n), com pelo menos 39 vetores de treino por grupo."""
    return max(1, min(int(math.sqrt(n)), n // 39))


def construir(estrategia, vetores):
    n, d = vetores.shape
    if estrategia == "flat":
        indice = faiss.IndexFlatIP(d)
    elif estrategia == "ivf":
        nlist = numero_de_grupos(n)
        indice = faiss.IndexIVFFlat(faiss.IndexFlatIP(d), d, nlist, faiss.METRIC_INNER_PRODUCT)
        indice.train(vetores)
        indice.nprobe = min(IVF_NPROBE, nlist)
    else:
        raise ValueError(estrategia)
    indice.add(vetores)
    return indice


def indexar(chunks):
    vetores = embed_documentos(chunks)
    prontos = {}
    medidas = []
    for estrategia in ESTRATEGIAS_BUSCA:
        inicio = time.perf_counter()
        prontos[estrategia] = construir(estrategia, vetores)
        medidas.append({
            "estrategia": estrategia,
            "tempo_ms": (time.perf_counter() - inicio) * 1000,
            "tamanho_kib": faiss.serialize_index(prontos[estrategia]).nbytes / 1024,
        })
    repositorio.salvar(prontos, chunks)
    return medidas
