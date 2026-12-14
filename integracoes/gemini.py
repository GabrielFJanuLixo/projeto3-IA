"""Cliente Gemini: conexão, tentativas e chamadas à API."""
import os
import time
from functools import lru_cache

import numpy as np
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from config import DIMENSAO, MODELO_EMBEDDING, MODELO_LLM, RAIZ


@lru_cache
def _cliente():
    load_dotenv(RAIZ / ".env")
    chave = os.environ.get("GEMINI_API_KEY")
    if not chave:
        raise SystemExit("Defina GEMINI_API_KEY no arquivo .env (veja .env.example)")
    return genai.Client(api_key=chave)


def _com_retry(funcao, tentativas=6):
    """Tenta de novo quando a API está ocupada ou o limite de uso estoura."""
    for i in range(tentativas):
        try:
            return funcao()
        except errors.APIError as e:
            if e.code not in (429, 500, 503) or i == tentativas - 1:
                raise
            espera = min(60, 5 * 2**i)
            print(f"  API {e.code}, nova tentativa em {espera}s")
            time.sleep(espera)


def embed_textos(textos):
    # No gemini-embedding-2 uma lista de str vira UM vetor só: cada texto
    # precisa ir no seu próprio Content.
    conteudos = [types.Content(parts=[types.Part(text=t)]) for t in textos]
    r = _com_retry(lambda: _cliente().models.embed_content(
        model=MODELO_EMBEDDING, contents=conteudos,
        config=types.EmbedContentConfig(output_dimensionality=DIMENSAO)))
    if len(r.embeddings) != len(textos):
        raise RuntimeError(f"pedi {len(textos)} embeddings, vieram {len(r.embeddings)}")
    return [e.values for e in r.embeddings]


def embed_normalizados(textos):
    """Normaliza os vetores para usar produto interno como similaridade cosseno."""
    vetores = np.array(embed_textos(textos), dtype="float32")
    normas = np.linalg.norm(vetores, axis=1, keepdims=True)
    if vetores.shape != (len(textos), DIMENSAO) or not np.isfinite(vetores).all() or (normas == 0).any():
        raise ValueError("A API retornou embeddings inválidos.")
    return vetores / normas


def gerar(prompt):
    r = _com_retry(lambda: _cliente().models.generate_content(
        model=MODELO_LLM, contents=prompt,
        config=types.GenerateContentConfig(temperature=0)))
    return r.text


def gerar_json(prompt, esquema, modelo):
    """Resposta obrigada a seguir um esquema Pydantic (usado pelo corretor)."""
    r = _com_retry(lambda: _cliente().models.generate_content(
        model=modelo, contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0, response_mime_type="application/json", response_schema=esquema)))
    return esquema.model_validate_json(r.text)
