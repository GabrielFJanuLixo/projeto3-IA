"""Os quatro índices FAISS: como são criados, gravados, lidos e consultados.

flat    compara a pergunta com todos os vetores (exato, é a referência)
ivf     agrupa os vetores e procura só nos grupos mais próximos
hnsw    grafo de vizinhos em camadas
ivfpq   ivf com os vetores comprimidos
"""
import hashlib
import json
import math

import faiss

from kicks_rag.config import (DIMENSAO, DIR_INDICE, HNSW_EF_CONSTRUCTION, HNSW_EF_SEARCH,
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


def _assinatura(chunks):
    """Muda se os chunks mudarem, para nunca consultar um índice velho."""
    base = json.dumps([[c["id"], c["text"], c["section"]] for c in chunks], ensure_ascii=False)
    return hashlib.sha1(base.encode()).hexdigest()


def salvar(prontos, chunks):
    DIR_INDICE.mkdir(parents=True, exist_ok=True)
    for tipo, indice in prontos.items():
        faiss.write_index(indice, str(DIR_INDICE / f"{tipo}.faiss"))
    meta = {"modelo": MODELO_EMBEDDING, "dimensao": DIMENSAO, "n": len(chunks),
            "assinatura": _assinatura(chunks)}
    (DIR_INDICE / "meta.json").write_text(json.dumps(meta, indent=2))


def carregar(tipo, chunks):
    meta_path = DIR_INDICE / "meta.json"
    if not meta_path.exists():
        raise SystemExit("Índice não encontrado. Rode: poetry run task index")
    meta = json.loads(meta_path.read_text())
    if (meta["assinatura"], meta["modelo"], meta["dimensao"]) != (_assinatura(chunks), MODELO_EMBEDDING, DIMENSAO):
        raise SystemExit("Índice desatualizado. Rode: poetry run task index")
    return faiss.read_index(str(DIR_INDICE / f"{tipo}.faiss"))


def mais_proximos(indice, vetor, chunks, k):
    """Devolve [(similaridade, chunk)] do mais parecido para o menos."""
    notas, posicoes = indice.search(vetor, k)
    return [(float(s), chunks[i]) for s, i in zip(notas[0], posicoes[0]) if i >= 0]
