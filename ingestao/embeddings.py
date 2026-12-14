"""Embeddings dos documentos em lotes, com cache incremental."""
import hashlib

import numpy as np

from ingestao.cache import carregar_cache, salvar_cache
from config import DIMENSAO, MODELO_EMBEDDING, TAMANHO_LOTE
from integracoes.embeddings import embed_normalizados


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


