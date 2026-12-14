"""Chamadas à API do Gemini (embeddings e LLM), com cache e retry."""
import hashlib
import os
import time
from functools import lru_cache

import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from config import DIMENSAO, DIR_INDICE, MODELO_EMBEDDING, MODELO_LLM, RAIZ, TAMANHO_LOTE

CACHE = DIR_INDICE / "cache_embeddings.npz"


@lru_cache
def cliente():
    load_dotenv(RAIZ / ".env")
    chave = os.environ.get("GEMINI_API_KEY")
    if not chave:
        raise SystemExit("Defina GEMINI_API_KEY no arquivo .env (veja .env.example)")
    return genai.Client(api_key=chave)


def com_retry(funcao, tentativas=6):
    for i in range(tentativas):
        try:
            return funcao()
        except errors.APIError as e:
            if e.code not in (429, 500, 503) or i == tentativas - 1:
                raise
            espera = min(60, 5 * 2**i)
            print(f"  API {e.code}, nova tentativa em {espera}s")
            time.sleep(espera)


def _embed(textos):
    # No gemini-embedding-2 uma lista de str vira UM vetor só: cada texto
    # precisa ir no seu próprio Content.
    conteudos = [types.Content(parts=[types.Part(text=t)]) for t in textos]
    r = com_retry(lambda: cliente().models.embed_content(
        model=MODELO_EMBEDDING, contents=conteudos,
        config=types.EmbedContentConfig(output_dimensionality=DIMENSAO)))
    if len(r.embeddings) != len(textos):
        raise RuntimeError(f"pedi {len(textos)} embeddings, vieram {len(r.embeddings)}")
    v = np.array([e.values for e in r.embeddings], dtype="float32")
    return v / np.linalg.norm(v, axis=1, keepdims=True)  # produto interno = cosseno


def embed_documentos(chunks):
    """Embeda os chunks, reaproveitando o cache (salvo a cada lote)."""
    textos = [f"title: {c.get('section') or 'none'} | text: {c['text']}" for c in chunks]
    chaves = [hashlib.sha1(f"{MODELO_EMBEDDING}|{DIMENSAO}|{t}".encode()).hexdigest() for t in textos]
    cache = dict(np.load(CACHE)) if CACHE.exists() else {}
    pendentes = list({k: t for k, t in zip(chaves, textos) if k not in cache}.items())
    print(f"{len(textos)} chunks, {len(pendentes)} para embedar")
    DIR_INDICE.mkdir(exist_ok=True)
    for i in range(0, len(pendentes), TAMANHO_LOTE):
        lote = pendentes[i:i + TAMANHO_LOTE]
        for (chave, _), vetor in zip(lote, _embed([t for _, t in lote])):
            cache[chave] = vetor
        np.savez(CACHE, **cache)
        print(f"  {i + len(lote)}/{len(pendentes)}")
    return np.stack([cache[k] for k in chaves])


def embed_consulta(pergunta):
    return _embed([f"task: question answering | query: {pergunta}"])


def gerar(prompt):
    r = com_retry(lambda: cliente().models.generate_content(
        model=MODELO_LLM, contents=prompt,
        config=types.GenerateContentConfig(temperature=0)))
    return r.text
