"""Comandos de avaliação da recuperação e das respostas."""
import argparse

from config import DIR_AVALIACAO, DIR_RESULTADOS, K_PADRAO, ESTRATEGIAS_BUSCA


def avaliar_recuperacao(args):
    from avaliacao.recuperacao import comparar_estrategias, CONFIGURACOES_BUSCA, REPETICOES
    from avaliacao.relatorios import carregar_perguntas, imprimir_benchmark, salvar_benchmark, registrar_experimento
    from busca.recuperacao import validar_k
    from ingestao.chunks import carregar_chunks

    chunks = carregar_chunks()
    validar_k(args.k, len(chunks))
    perguntas = carregar_perguntas()
    linhas = comparar_estrategias(chunks, perguntas, args.k)
    salvar_benchmark(linhas, DIR_RESULTADOS / "benchmark.csv")
    registrar_experimento(DIR_RESULTADOS / "benchmark.csv", chunks, perguntas,
                          k=args.k, configuracoes=CONFIGURACOES_BUSCA,
                          repeticoes=REPETICOES, threads_faiss=1)
    print(f"{len(chunks)} chunks, {len(perguntas)} perguntas, k={args.k}")
    imprimir_benchmark(linhas)


def avaliar_respostas(args):
    from avaliacao.relatorios import (
        CAMPOS, carregar_perguntas, exportar_markdown, imprimir_resumo, registro_csv, registrar_experimento,
    )
    from avaliacao.respostas import avaliar_pergunta
    from integracoes.indices import carregar
    from busca.recuperacao import validar_k
    from ingestao.chunks import carregar_chunks

    chunks = carregar_chunks()
    validar_k(args.k, len(chunks))
    indice = carregar(args.estrategia, chunks)
    perguntas = carregar_perguntas()
    saida = DIR_RESULTADOS / "respostas.csv"
    registrar_experimento(saida, chunks, perguntas, k=args.k,
                          estrategia=args.estrategia, nprobe=getattr(indice, "nprobe", None))
    linhas = []
    with registro_csv(saida, CAMPOS) as registrar:
        for n, pergunta in enumerate(perguntas, 1):
            sem, com = avaliar_pergunta(pergunta, indice, chunks, args.k)
            linhas.extend([sem, com])
            registrar([sem, com])
            print(f"{n:2d}/{len(perguntas)} sem={sem['veredito']:9s} "
                  f"com={com['veredito']:9s} {pergunta['pergunta']}")

    print(f"\nestratégia={args.estrategia} k={args.k}")
    imprimir_resumo(linhas)
    exportar_markdown(linhas, perguntas, DIR_AVALIACAO / "respostas.md", args.estrategia, args.k)
    print(f"detalhes em {saida} e avaliacao/respostas.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    comandos = parser.add_subparsers(dest="comando", required=True)
    recuperacao = comandos.add_parser(
        "recuperacao",
        help="Compara qualidade e latência das estratégias de busca.",
    )
    recuperacao.add_argument("-k", type=int, default=K_PADRAO)
    recuperacao.set_defaults(executar=avaliar_recuperacao)
    respostas = comandos.add_parser("respostas", help="Avalia respostas com e sem RAG.")
    respostas.add_argument("--estrategia", choices=ESTRATEGIAS_BUSCA, default="flat")
    respostas.add_argument("-k", type=int, default=K_PADRAO)
    respostas.set_defaults(executar=avaliar_respostas)
    args = parser.parse_args()
    args.executar(args)


if __name__ == "__main__":
    main()
