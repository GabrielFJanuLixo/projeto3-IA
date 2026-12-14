"""Avaliação da recuperação com as estratégias de busca FLAT e IVF."""
import time

import faiss
import numpy as np

from integracoes import indices as repositorio
from busca.recuperacao import embed_consulta, validar_k


REPETICOES = 200


CONFIGURACOES_BUSCA = {
    "flat": [None],
    "ivf": [1, 4, 8, 16],  # nprobe (grupos visitados)
}


def medir_latencia(indice, consultas, k):
    tempos = []
    for q in consultas:  # aquecimento fora da medição
        indice.search(q[None], k)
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
        recall.append(len({i for i in a if i >= 0} & {i for i in e if i >= 0}) / k)
        posicao = next((n for n, i in enumerate(a, 1)
                        if i >= 0 and chunks[i]["page"] in p["paginas"]), None)
        hit.append(posicao is not None)
        mrr.append(1 / posicao if posicao else 0)
    return {f"recall@{k}": round(float(np.mean(recall)), 3),
            f"hit@{k}": round(float(np.mean(hit)), 3),
            f"mrr@{k}": round(float(np.mean(mrr)), 3)}


def comparar_estrategias(chunks, perguntas, k):
    validar_k(k, len(chunks))
    if not perguntas:
        raise ValueError("O conjunto de perguntas está vazio.")
    faiss.omp_set_num_threads(1)

    consultas = np.vstack([embed_consulta(p["pergunta"]) for p in perguntas])
    exatos = repositorio.carregar("flat", chunks).search(consultas, k)[1]

    linhas = []
    for estrategia, valores in CONFIGURACOES_BUSCA.items():
        indice = repositorio.carregar(estrategia, chunks)
        for valor in valores:
            if valor is not None:
                indice.nprobe = min(valor, indice.nlist)
            achados = indice.search(consultas, k)[1]
            parametro = "" if valor is None else f"nprobe={indice.nprobe}"
            linhas.append({
                "estrategia": estrategia, "parametro": parametro,
                **medir_qualidade(achados, exatos, perguntas, chunks, k),
                "latencia_ms": round(medir_latencia(indice, consultas, k), 4),
                "tamanho_kib": round(faiss.serialize_index(indice).nbytes / 1024),
            })

    return linhas
