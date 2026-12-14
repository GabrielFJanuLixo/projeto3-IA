"""Construção, gravação e leitura dos índices FAISS."""
import hashlib
import json
import math

import faiss

from kicks_rag.indexacao.config import (DIMENSAO, DIR_INDICE, HNSW_EF_CONSTRUCTION, HNSW_EF_SEARCH,
                    HNSW_M, IVF_NPROBE, MODELO_EMBEDDING, PQ_M)

TIPOS = ("flat", "ivf", "hnsw", "ivfpq")
IP = faiss.METRIC_INNER_PRODUCT


def parametros_ivf(n):
    """nlist ~ sqrt(n); nbits do PQ limitado pelo que dá para treinar (39 pontos por centróide)."""
    nlist = max(1, min(int(math.sqrt(n)), n // 39))
    nbits = max(4, min(8, int(math.log2(max(n / 39, 1)))))
    return nlist, nbits


def construir(tipo, vetores):
    n, d = vetores.shape
    nlist, nbits = parametros_ivf(n)
    if tipo == "flat":
        indice = faiss.IndexFlatIP(d)
    elif tipo == "hnsw":
        indice = faiss.IndexHNSWFlat(d, HNSW_M, IP)
        indice.hnsw.efConstruction = HNSW_EF_CONSTRUCTION
        indice.hnsw.efSearch = HNSW_EF_SEARCH
    elif tipo in ("ivf", "ivfpq"):
        quantizador = faiss.IndexFlatIP(d)
        if tipo == "ivf":
            indice = faiss.IndexIVFFlat(quantizador, d, nlist, IP)
        else:
            if n < 2**nbits:
                raise SystemExit(f"IVF-PQ precisa de pelo menos {2**nbits} chunks, há {n}")
            indice = faiss.IndexIVFPQ(quantizador, d, nlist, PQ_M, nbits, IP)
        indice.train(vetores)
        indice.nprobe = min(IVF_NPROBE, nlist)
    else:
        raise ValueError(tipo)
    indice.add(vetores)
    return indice


def assinatura(chunks):
    """Muda se os chunks mudarem, para nunca consultar um índice velho."""
    base = json.dumps([[c["id"], c["text"], c["section"]] for c in chunks], ensure_ascii=False)
    return hashlib.sha1(base.encode()).hexdigest()


def salvar(indices, chunks):
    DIR_INDICE.mkdir(exist_ok=True)
    for tipo, indice in indices.items():
        faiss.write_index(indice, str(DIR_INDICE / f"{tipo}.faiss"))
    meta = {"modelo": MODELO_EMBEDDING, "dimensao": DIMENSAO, "n": len(chunks),
            "assinatura": assinatura(chunks)}
    (DIR_INDICE / "meta.json").write_text(json.dumps(meta, indent=2))


def carregar(tipo, chunks):
    meta_path = DIR_INDICE / "meta.json"
    if not meta_path.exists():
        raise SystemExit("Índice não encontrado. Rode: poetry run task index")
    meta = json.loads(meta_path.read_text())
    if (meta["assinatura"], meta["modelo"], meta["dimensao"]) != (assinatura(chunks), MODELO_EMBEDDING, DIMENSAO):
        raise SystemExit("Índice desatualizado. Rode: poetry run task index")
    return faiss.read_index(str(DIR_INDICE / f"{tipo}.faiss"))


def buscar(indice, consulta, chunks, k):
    notas, posicoes = indice.search(consulta, k)
    return [(float(s), chunks[i]) for s, i in zip(notas[0], posicoes[0]) if i >= 0]
