"""Comandos de preparação dos chunks e indexação do manual."""
import argparse
from pathlib import Path

from config import DIR_CHUNKS, DIR_INDICE, DIR_PDF


def extrair(args):
    from ingestao.chunks import salvar_chunks
    from ingestao.pdf import extract_chunks_from_pdf

    pdf_paths = sorted(args.input_dir.glob("*.pdf"))
    if not pdf_paths:
        raise FileNotFoundError(f"Nenhum PDF encontrado em {args.input_dir}.")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for pdf_path in pdf_paths:
        output_path = args.output_dir / f"{pdf_path.stem}.json"
        chunks = extract_chunks_from_pdf(pdf_path)
        if not chunks:
            raise ValueError(f"Nenhum texto encontrado em {pdf_path}.")
        salvar_chunks(chunks, output_path)
        chunk_count = len(chunks)
        print(f"{chunk_count} trechos salvos em {output_path}")


def criar_indices(args):
    from ingestao.indexacao import indexar
    from ingestao.chunks import carregar_chunks

    for medida in indexar(carregar_chunks()):
        print(f"{medida['estrategia']:6s} construído em {medida['tempo_ms']:8.1f} ms | "
              f"{medida['tamanho_kib']:8.0f} KiB")
    print(f"índices salvos em {DIR_INDICE}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    comandos = parser.add_subparsers(dest="comando", required=True)
    chunks = comandos.add_parser("chunks", help="Extrai os chunks dos PDFs.")
    chunks.add_argument("--input-dir", type=Path, default=DIR_PDF)
    chunks.add_argument("--output-dir", type=Path, default=DIR_CHUNKS)
    chunks.set_defaults(executar=extrair)
    indices = comandos.add_parser("indexar", help="Gera embeddings e constrói os índices.")
    indices.set_defaults(executar=criar_indices)
    args = parser.parse_args()
    args.executar(args)


if __name__ == "__main__":
    main()
