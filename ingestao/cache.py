"""Persistência do cache de embeddings em NPZ."""
import numpy as np

from config import DIR_INDICE

CACHE = DIR_INDICE / "cache_embeddings.npz"


def carregar_cache():
    if not CACHE.exists():
        return {}
    with np.load(CACHE) as arquivo:
        return dict(arquivo)


def salvar_cache(cache):
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    np.savez(CACHE, **cache)
