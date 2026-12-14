"""Gravação e carregamento dos índices, com validação de compatibilidade."""
import hashlib
import json

import faiss

from config import DIMENSAO, DIR_INDICE, MODELO_EMBEDDING, IVF_NPROBE, ESTRATEGIAS_BUSCA


def _assinatura(chunks):
    """Muda se os chunks mudarem, para nunca consultar um índice velho."""
    base = json.dumps([[c["id"], c["text"], c["section"]] for c in chunks], ensure_ascii=False)
    return hashlib.sha1(base.encode()).hexdigest()


def salvar(prontos, chunks):
    DIR_INDICE.mkdir(parents=True, exist_ok=True)
    for estrategia, indice in prontos.items():
        faiss.write_index(indice, str(DIR_INDICE / f"{estrategia}.faiss"))
    meta = {"modelo": MODELO_EMBEDDING, "dimensao": DIMENSAO, "n": len(chunks),
            "assinatura": _assinatura(chunks)}
    (DIR_INDICE / "meta.json").write_text(json.dumps(meta, indent=2))


def carregar(estrategia, chunks):
    if estrategia not in ESTRATEGIAS_BUSCA:
        raise ValueError(f"Estratégia desconhecida: {estrategia}")
    caminho = DIR_INDICE / f"{estrategia}.faiss"
    meta_path = DIR_INDICE / "meta.json"
    if not meta_path.exists() or not caminho.exists():
        raise SystemExit("Índice não encontrado. Rode: poetry run task index")
    meta = json.loads(meta_path.read_text())
    if (meta["assinatura"], meta["modelo"], meta["dimensao"]) != (_assinatura(chunks), MODELO_EMBEDDING, DIMENSAO):
        raise SystemExit("Índice desatualizado. Rode: poetry run task index")
    indice = faiss.read_index(str(caminho))
    if indice.ntotal != len(chunks) or indice.d != DIMENSAO:
        raise SystemExit("Índice incompatível. Rode: poetry run task index")
    if estrategia == "ivf":
        if IVF_NPROBE < 1:
            raise ValueError("IVF_NPROBE deve ser positivo.")
        indice.nprobe = min(IVF_NPROBE, indice.nlist)
    return indice
