"""MOCK do chunking: provisório, só para destravar a indexação.

Corta o texto de cada página em janelas fixas com sobreposição. O chunking de
verdade substitui este script, desde que gere o mesmo formato (ver chunks.py).

uso: python src/mock_chunks.py "../Manual_de_Proprietário_-_Kicks_2024,5.pdf"
"""
import json
import re
import sys

import pymupdf

from config import CHUNKS

TAMANHO, SOBREPOSICAO = 1200, 200
RUIDO = re.compile(r"^(Conteúdo|Alfabético|Capítulo|— [\w-]+ —)\s*$", re.M)


def secao_da_pagina(sumario, pagina):
    atual = ""
    for nivel, titulo, inicio in sumario:
        if nivel == 1 and inicio <= pagina:
            atual = titulo
    return " ".join(atual.split())


def janelas(texto):
    inicio = 0
    while inicio < len(texto):
        fim = min(inicio + TAMANHO, len(texto))
        if fim < len(texto):  # não cortar palavra no meio
            espaco = texto.rfind(" ", inicio + TAMANHO // 2, fim)
            fim = espaco if espaco > 0 else fim
        yield texto[inicio:fim].strip()
        if fim == len(texto):
            break
        inicio = fim - SOBREPOSICAO


def main(pdf):
    doc = pymupdf.open(pdf)
    sumario = doc.get_toc()
    CHUNKS.parent.mkdir(exist_ok=True)
    total = 0
    with CHUNKS.open("w", encoding="utf-8") as saida:
        for numero, pagina in enumerate(doc, 1):
            texto = RUIDO.sub("", pagina.get_text())
            texto = re.sub(r"-\n(?=[a-zà-ú])", "", texto)  # desfaz hifenização
            texto = re.sub(r"\s+", " ", texto).strip()
            for i, trecho in enumerate(janelas(texto)):
                if len(trecho) < 80:
                    continue
                json.dump({"id": f"p{numero:03d}-c{i:02d}", "text": trecho, "page": numero,
                           "section": secao_da_pagina(sumario, numero)}, saida, ensure_ascii=False)
                saida.write("\n")
                total += 1
    print(f"{total} chunks de {len(doc)} páginas -> {CHUNKS}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
