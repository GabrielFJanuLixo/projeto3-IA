"""Leitura das perguntas, exportação e apresentação dos resultados."""
import csv
import hashlib
import platform
from datetime import datetime, timezone
import json
import re
import statistics
from contextlib import contextmanager

from config import (MODELO_JUIZ, MODELO_LLM, MODELO_EMBEDDING, DIMENSAO,
                    PERGUNTAS, TAMANHO_CHUNK, SOBREPOSICAO_CHUNK)


NOTAS = {"correta": 1.0, "parcial": 0.5, "incorreta": 0.0}


CAMPOS = ["pergunta", "modo", "veredito", "contradiz", "fiel", "latencia_s",
          "paginas", "justificativa", "sem_apoio", "resposta"]


def carregar_perguntas() -> list[dict]:
    """Devolve [{pergunta, paginas, referencia}] de avaliacao/perguntas.jsonl."""
    linhas = PERGUNTAS.read_text(encoding="utf-8").splitlines()
    perguntas = [json.loads(l) for l in linhas if l.strip()]
    if not perguntas:
        raise ValueError("O conjunto de perguntas está vazio.")
    textos = [p["pergunta"] for p in perguntas]
    if len(set(textos)) != len(textos):
        raise ValueError("Existem perguntas duplicadas no conjunto de avaliação.")
    return perguntas


def exportar_markdown(linhas, perguntas, destino, estrategia, k):
    """Versão legível (e versionada) das respostas, para o grupo revisar."""
    por_chave = {(x["pergunta"], x["modo"]): x for x in linhas}
    md = ["# Perguntas, respostas e correções", "",
          f"Gerado por `poetry run task evaluate`. Estratégia: {estrategia}; k={k}. "
          f"Resposta: `{MODELO_LLM}`. Corretor: `{MODELO_JUIZ}`. "
          "Nota: correta = 1, parcial = 0,5, incorreta = 0.", "",
          "| # | Pergunta | Sem RAG | Com RAG |", "|--:|---|---|---|"]
    for n, p in enumerate(perguntas, 1):
        sem, com = (por_chave[p["pergunta"], m]["veredito"] for m in ("sem_rag", "com_rag"))
        md.append(f"| {n} | {p['pergunta']} | {sem} | {com} |")
    for n, p in enumerate(perguntas, 1):
        md += ["", f"## {n}. {p['pergunta']}", "",
               f"**Referência:** {p['referencia']}", "",
               f"**Páginas esperadas:** {', '.join(map(str, p['paginas']))}"]
        for modo, nome in (("sem_rag", "Sem RAG"), ("com_rag", "Com RAG")):
            x = por_chave[p["pergunta"], modo]
            paginas = f" Páginas recuperadas: {x['paginas']}." if x["paginas"] else ""
            resposta = re.sub(r"(?m)^#+ +(.*)$", r"**\1**", x["resposta"])
            md += ["", f"**{nome}: {x['veredito']}.** {x['justificativa']}{paginas}", "",
                   "<details><summary>Ver resposta</summary>", "", resposta, "", "</details>"]
    destino.write_text("\n".join(md) + "\n", encoding="utf-8")


def imprimir_resumo(linhas):
    for modo in ("sem_rag", "com_rag"):
        m = [x for x in linhas if x["modo"] == modo]
        contagem = {v: sum(x["veredito"] == v for x in m) for v in NOTAS}
        print(f"{modo}: nota média {statistics.mean(NOTAS[x['veredito']] for x in m):.2f} | {contagem} | "
              f"contradiz {sum(x['contradiz'] for x in m)}/{len(m)} | "
              f"latência mediana {statistics.median(x['latencia_s'] for x in m):.1f}s")
    com_rag = [x for x in linhas if x["modo"] == "com_rag"]
    print(f"fidelidade aos trechos: {sum(x['fiel'] for x in com_rag)}/{len(com_rag)}")


@contextmanager
def registro_csv(destino, campos):
    """Grava cada lote imediatamente para preservar avaliações demoradas."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    with destino.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.DictWriter(arquivo, fieldnames=campos)
        writer.writeheader()

        def registrar(linhas):
            writer.writerows(linhas)
            arquivo.flush()

        yield registrar


def salvar_benchmark(linhas, destino):
    with registro_csv(destino, linhas[0]) as registrar:
        registrar(linhas)


def imprimir_benchmark(linhas):
    print("  ".join(f"{c:>11}" for c in linhas[0]))
    for linha in linhas:
        print("  ".join(f"{v!s:>11}" for v in linha.values()))


def registrar_experimento(destino, chunks, perguntas, **parametros):
    """Registra a configuração e a identidade dos dados ao lado do CSV."""
    def assinatura(dados):
        texto = json.dumps(dados, ensure_ascii=False, sort_keys=True)
        return hashlib.sha256(texto.encode()).hexdigest()

    dados = {
        "registrado_em_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(), "plataforma": platform.platform(),
        "modelo_embedding": MODELO_EMBEDDING, "dimensao": DIMENSAO,
        "modelo_resposta": MODELO_LLM, "modelo_avaliador": MODELO_JUIZ,
        "tamanho_chunk": TAMANHO_CHUNK, "sobreposicao_chunk": SOBREPOSICAO_CHUNK,
        "quantidade_chunks": len(chunks), "quantidade_perguntas": len(perguntas),
        "sha256_chunks": assinatura(chunks), "sha256_perguntas": assinatura(perguntas),
        **parametros,
    }
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.with_suffix(".json").write_text(
        json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
