"""Extrai chunks dos PDFs encontrados na pasta manual/."""

import argparse
import json
from pathlib import Path

from kicks_rag.ingestao.chunk_splitter import extract_chunks_from_pdf

PROJECT_ROOT = Path(__file__).resolve().parents[3]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extrai texto de PDFs e salva chunks em JSON."
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=PROJECT_ROOT / "manual",
        help="Pasta com os PDFs de entrada (padrão: manual/).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_ROOT / "dados" / "chunks",
        help="Pasta para salvar os JSONs (padrão: dados/chunks/).",
    )
    args = parser.parse_args()

    pdf_paths = sorted(args.input_dir.glob("*.pdf"))
    if not pdf_paths:
        raise FileNotFoundError(f"Nenhum PDF encontrado em {args.input_dir}.")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    for pdf_path in pdf_paths:
        output_path = args.output_dir / f"{pdf_path.stem}.json"
        chunk_count = _export_pdf_chunks(pdf_path, output_path)
        print(f"{chunk_count} trechos salvos em {output_path}")


def _export_pdf_chunks(pdf_path: Path, output_path: Path) -> int:
    """Extract one PDF, save its chunks as JSON, and return their count."""
    chunks = extract_chunks_from_pdf(pdf_path)
    if not chunks:
        raise ValueError(f"Nenhum texto encontrado em {pdf_path}.")

    records = [chunk.model_dump() for chunk in chunks]
    content = json.dumps(records, ensure_ascii=False, indent=2)
    output_path.write_text(content, encoding="utf-8")
    return len(chunks)


if __name__ == "__main__":
    main()
