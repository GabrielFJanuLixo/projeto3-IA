"""AVALIAÇÃO 1: compara FLAT, IVF, HNSW e IVF-PQ.

recall@k : quanto dos k vizinhos exatos (FLAT) o índice aproximado recupera
hit@k    : fração das perguntas com alguma página esperada nos k primeiros
mrr      : 1/posição do primeiro acerto, na média
latência : mediana por consulta, só a busca (sem o embedding), 1 thread

uso: poetry run task benchmark [-k 5]
"""
import argparse
import csv
import time

import faiss
import numpy as np

from kicks_rag import indices
from kicks_rag.config import DIR_RESULTADOS, K_PADRAO
from kicks_rag.gemini import embed_consulta
from kicks_rag.leitura import carregar_chunks, carregar_perguntas

REPETICOES = 200
VARIACOES = {
    "flat": [None],
    "ivf": [1, 4, 8, 16],      # nprobe
    "hnsw": [8, 16, 64, 128],  # efSearch
    "ivfpq": [1, 4, 8, 16],    # nprobe
}


def ajustar(tipo, indice, valor):
    if tipo == "hnsw":
        indice.hnsw.efSearch = valor
    elif tipo != "flat":
        indice.nprobe = min(valor, indice.nlist)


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


def salvar_e_imprimir(linhas):
    DIR_RESULTADOS.mkdir(parents=True, exist_ok=True)
    with (DIR_RESULTADOS / "benchmark.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=linhas[0])
        w.writeheader()
        w.writerows(linhas)
    print("  ".join(f"{c:>11}" for c in linhas[0]))
    for linha in linhas:
        print("  ".join(f"{v!s:>11}" for v in linha.values()))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("-k", type=int, default=K_PADRAO)
    k = ap.parse_args().k
    faiss.omp_set_num_threads(1)

    chunks = carregar_chunks()
    perguntas = carregar_perguntas()
    consultas = np.vstack([embed_consulta(p["pergunta"]) for p in perguntas])
    exatos = indices.carregar("flat", chunks).search(consultas, k)[1]

    linhas = []
    for tipo, valores in VARIACOES.items():
        indice = indices.carregar(tipo, chunks)
        for valor in valores:
            ajustar(tipo, indice, valor)
            achados = indice.search(consultas, k)[1]
            parametro = "" if valor is None else f"{'efSearch' if tipo == 'hnsw' else 'nprobe'}={valor}"
            linhas.append({
                "indice": tipo, "parametro": parametro,
                **medir_qualidade(achados, exatos, perguntas, chunks, k),
                "latencia_ms": round(medir_latencia(indice, consultas, k), 4),
                "tamanho_kb": round(faiss.serialize_index(indice).nbytes / 1024),
            })

    print(f"{len(chunks)} chunks, {len(perguntas)} perguntas, k={k}")
    salvar_e_imprimir(linhas)


if __name__ == "__main__":
    main()
