"""Contrato entre o chunking e a indexação.

data/chunks.jsonl, um JSON por linha:
    {"id": "p041-c02", "text": "...", "page": 41, "section": "Cinto de segurança"}

id      obrigatório, único
text    obrigatório, não vazio
page    obrigatório, página do PDF começando em 1 (usada na avaliação)
section opcional
"""
import json

from config import CHUNKS


def carregar(caminho=CHUNKS):
    if not caminho.exists():
        raise SystemExit(f"{caminho} não existe. Rode o chunking (ou src/mock_chunks.py).")
    chunks, ids = [], set()
    for n, linha in enumerate(caminho.read_text(encoding="utf-8").splitlines(), 1):
        if not linha.strip():
            continue
        c = json.loads(linha)
        faltando = [k for k in ("id", "text", "page") if k not in c]
        if faltando:
            raise SystemExit(f"linha {n}: faltam os campos {faltando}")
        if not c["text"].strip():
            raise SystemExit(f"linha {n}: text vazio")
        if c["id"] in ids:
            raise SystemExit(f"linha {n}: id repetido {c['id']!r}")
        ids.add(c["id"])
        chunks.append(c)
    if not chunks:
        raise SystemExit(f"{caminho} está vazio")
    return chunks
