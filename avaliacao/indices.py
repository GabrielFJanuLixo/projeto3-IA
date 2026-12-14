"""Métricas e experimento de comparação da recuperação FLAT e IVF."""
import time

import faiss
import numpy as np

from integracoes import indices as repositorio
from busca.recuperacao import embed_consulta


REPETICOES = 200


VARIACOES = {
    "flat": [None],
    "ivf": [1, 4, 8, 16],  # nprobe (grupos visitados)
}


def medir_latencia(indice, consultas, k):
    tempos = []
    for _ in range(REPETICOES):
        for q in consultas:
            t0 = time.perf_counter()
            indice.search(q[None], k)
            tempos.append(time.perf_counter() - t0)
    return float(np.median(tempos) * 1000)


def medir_qualidade(achados, exatos, perguntas, chunks, k):
    """Médias de recall@k, hit@k e MRR sobre todas as perguntas."""
    recall, hit, mrr = [], [], []
    for p, a, e in zip(perguntas, achados, exatos):
        recall.append(len(set(a) & set(e)) / k)
        posicao = next((n for n, i in enumerate(a, 1)
                        if i >= 0 and chunks[i]["page"] in p["paginas"]), None)
        hit.append(posicao is not None)
        mrr.append(1 / posicao if posicao else 0)
    return {f"recall@{k}": round(float(np.mean(recall)), 3),
            f"hit@{k}": round(float(np.mean(hit)), 3),
            "mrr": round(float(np.mean(mrr)), 3)}


def comparar_indices(chunks, perguntas, k):
    faiss.omp_set_num_threads(1)

    consultas = np.vstack([embed_consulta(p["pergunta"]) for p in perguntas])
    exatos = repositorio.carregar("flat", chunks).search(consultas, k)[1]

    linhas = []
    for tipo, valores in VARIACOES.items():
        indice = repositorio.carregar(tipo, chunks)
        for valor in valores:
            if valor is not None:
                indice.nprobe = min(valor, indice.nlist)
            achados = indice.search(consultas, k)[1]
            parametro = "" if valor is None else f"nprobe={valor}"
            linhas.append({
                "indice": tipo, "parametro": parametro,
                **medir_qualidade(achados, exatos, perguntas, chunks, k),
                "latencia_ms": round(medir_latencia(indice, consultas, k), 4),
                "tamanho_kb": round(faiss.serialize_index(indice).nbytes / 1024),
            })

    return linhas
