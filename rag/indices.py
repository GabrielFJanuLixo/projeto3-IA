"""Os dois índices FAISS: como são criados, gravados, lidos e consultados.

flat    compara a pergunta com todos os vetores (exato, é a referência)
ivf     agrupa os vetores e procura só nos grupos mais próximos
"""
import hashlib
import json
import math

import faiss

from rag.config import DIMENSAO, DIR_INDICE, IVF_NPROBE, MODELO_EMBEDDING

TIPOS = ("flat", "ivf")


def numero_de_grupos(n):
    """nlist ~ sqrt(n), com pelo menos 39 vetores de treino por grupo."""
    return max(1, min(int(math.sqrt(n)), n // 39))


def construir(tipo, vetores):
    n, d = vetores.shape
    if tipo == "flat":
        indice = faiss.IndexFlatIP(d)
    elif tipo == "ivf":
        nlist = numero_de_grupos(n)
        indice = faiss.IndexIVFFlat(faiss.IndexFlatIP(d), d, nlist, faiss.METRIC_INNER_PRODUCT)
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
