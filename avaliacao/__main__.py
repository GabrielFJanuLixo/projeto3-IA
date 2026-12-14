"""Comandos de avaliação dos índices e das respostas."""
import argparse

from config import DIR_AVALIACAO, DIR_RESULTADOS, K_PADRAO, TIPOS_INDICE


def avaliar_indices(args):
    from avaliacao.indices import comparar_indices
    from avaliacao.leitura import carregar_perguntas
    from avaliacao.relatorios import imprimir_benchmark, salvar_benchmark
    from ingestao.chunks import carregar_chunks

    chunks = carregar_chunks()
    perguntas = carregar_perguntas()
    linhas = comparar_indices(chunks, perguntas, args.k)
    salvar_benchmark(linhas, DIR_RESULTADOS / "benchmark.csv")
    print(f"{len(chunks)} chunks, {len(perguntas)} perguntas, k={args.k}")
    imprimir_benchmark(linhas)


def avaliar_respostas(args):
    from avaliacao.leitura import carregar_perguntas
    from avaliacao.relatorios import CAMPOS, exportar_markdown, imprimir_resumo, registro_csv
    from avaliacao.respostas import avaliar_pergunta
    from integracoes.indices import carregar
    from ingestao.chunks import carregar_chunks

    chunks = carregar_chunks()
    indice = carregar(args.indice, chunks)
    perguntas = carregar_perguntas()
    saida = DIR_RESULTADOS / "respostas.csv"
    linhas = []
    with registro_csv(saida, CAMPOS) as registrar:
        for n, pergunta in enumerate(perguntas, 1):
            sem, com = avaliar_pergunta(pergunta, indice, chunks, args.k)
            linhas.extend([sem, com])
            registrar([sem, com])
            print(f"{n:2d}/{len(perguntas)} sem={sem['veredito']:9s} "
                  f"com={com['veredito']:9s} {pergunta['pergunta']}")

    print(f"\níndice={args.indice} k={args.k}")
    imprimir_resumo(linhas)
    exportar_markdown(linhas, perguntas, DIR_AVALIACAO / "respostas.md")
    print(f"detalhes em {saida} e avaliacao/respostas.md")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    comandos = parser.add_subparsers(dest="comando", required=True)
    indices = comandos.add_parser("indices", help="Compara qualidade e latência dos índices.")
    indices.add_argument("-k", type=int, default=K_PADRAO)
    indices.set_defaults(executar=avaliar_indices)
    respostas = comandos.add_parser("respostas", help="Avalia respostas com e sem RAG.")
    respostas.add_argument("--indice", choices=TIPOS_INDICE, default="flat")
    respostas.add_argument("-k", type=int, default=K_PADRAO)
    respostas.set_defaults(executar=avaliar_respostas)
    args = parser.parse_args()
    args.executar(args)


if __name__ == "__main__":
    main()
