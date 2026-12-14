"""Leitura, gravação e normalização dos chunks em JSON."""
import json
from pathlib import Path

from config import DIR_CHUNKS
from esquemas.documento import DocumentChunk, Topic


def _titulos(topicos: list[Topic]) -> list[str]:
    """Achata a árvore de tópicos da página, na ordem do sumário."""
    nomes = []
    for t in topicos:
        nomes.append(" ".join(t.title.split()))
        nomes.extend(_titulos(t.children))
    return nomes


def carregar_chunks(pasta=DIR_CHUNKS) -> list[dict]:
    """Devolve [{id, text, source, page, section}], na ordem dos arquivos."""
    arquivos = sorted(pasta.glob("*.json"))
    if not arquivos:
        raise SystemExit(f"Nenhum chunk em {pasta}. Rode: poetry run task ingest")
    chunks = []
    for arquivo in arquivos:
        na_pagina: dict[int, int] = {}
        for registro in json.loads(arquivo.read_text(encoding="utf-8")):
            c = DocumentChunk.model_validate(registro)
            if not c.text.strip():
                continue
            pagina = c.page.number
            i = na_pagina[pagina] = na_pagina.get(pagina, -1) + 1
            chunks.append({
                "id": f"{arquivo.stem}:p{pagina:03d}:c{i:02d}",
                "text": c.text,
                "source": c.source,
                "page": pagina,
                "section": " > ".join(_titulos(c.page.topics)),
            })
    if not chunks:
        raise SystemExit(f"Os arquivos em {pasta} não têm texto")
    return chunks


def salvar_chunks(chunks: list[DocumentChunk], destino: Path) -> None:
    destino.parent.mkdir(parents=True, exist_ok=True)
    registros = [chunk.model_dump() for chunk in chunks]
    destino.write_text(json.dumps(registros, ensure_ascii=False, indent=2), encoding="utf-8")
