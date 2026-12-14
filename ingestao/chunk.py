"""ETAPA 1: PDF -> trechos (chunks) com página e tópicos do sumário.

Entrada: dados/*.pdf     Saída: dados/chunks/

uso: poetry run task ingest
"""

import argparse
import json
from collections.abc import Iterator
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from pypdf.generic import Destination
from pypdf.types import OutlineType

from rag.config import DIR_CHUNKS, DIR_PDF
from ingestao.documento import (
    DocumentChunk,
    PageMetadata,
    Topic,
)


def _iter_outline_paths(
    outline: OutlineType, parent_path: tuple[str, ...] = ()
) -> Iterator[tuple[Destination, tuple[str, ...]]]:
    """Yield PDF outline destinations with their ancestor topic titles."""
    current_path = parent_path
    for entry in outline:
        if isinstance(entry, list):
            # A nested list belongs to the preceding outline destination.
            yield from _iter_outline_paths(entry, current_path)
        elif isinstance(entry, Destination):
            title = entry.title.strip()
            current_path = parent_path + (title,) if title else parent_path
            yield entry, current_path


def _read_topic_paths_by_page(
    reader: PdfReader,
) -> dict[int, list[tuple[str, ...]]]:
    """Resolve PDF outline destinations and group their topic paths by page."""
    paths_by_page: dict[int, list[tuple[str, ...]]] = {}
    page_count = len(reader.pages)

    for destination, path in _iter_outline_paths(reader.outline):
        page_index = reader.get_destination_page_number(destination)
        if page_index is None or not 0 <= page_index < page_count:
            continue
        paths_by_page.setdefault(page_index + 1, []).append(path)

    return paths_by_page


def _build_topic_tree(paths: list[tuple[str, ...]]) -> list[Topic]:
    """Merge outline paths into an ordered tree, sharing common ancestors."""
    child_paths_by_title: dict[str, list[tuple[str, ...]]] = {}
    for path in paths:
        if path:
            title, child_path = path[0], path[1:]
            child_paths_by_title.setdefault(title, []).append(child_path)

    return [
        Topic(title=title, children=_build_topic_tree(child_paths))
        for title, child_paths in child_paths_by_title.items()
    ]


def _iter_page_metadata(reader: PdfReader) -> Iterator[PageMetadata]:
    """Attach outline topics to physical pages, carrying topics across pages."""
    paths_by_page = _read_topic_paths_by_page(reader)
    continuation_path: tuple[str, ...] = ()

    for page_number in range(1, len(reader.pages) + 1):
        paths = paths_by_page.get(page_number, [])
        if paths:
            continuation_path = paths[-1]
        elif continuation_path:
            paths = [continuation_path]

        yield PageMetadata(
            number=page_number,
            topics=_build_topic_tree(paths),
        )


def extract_chunks_from_pdf(path: Path) -> list[DocumentChunk]:
    """Split text by page and attach document, page, and outline metadata."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1400,
        chunk_overlap=250,
    )
    chunks: list[DocumentChunk] = []

    with path.open("rb") as pdf_file:
        reader = PdfReader(pdf_file)
        metadata_iter = _iter_page_metadata(reader)

        for pdf_page, page_metadata in zip(
            reader.pages, metadata_iter, strict=True
        ):
            page_text = pdf_page.extract_text() or ""
            for chunk_text in splitter.split_text(page_text):
                chunks.append(
                    DocumentChunk(
                        text=chunk_text,
                        source=path.name,
                        page=page_metadata.model_copy(deep=True),
                    )
                )

    return chunks


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extrai texto de PDFs e salva chunks em JSON."
    )
    parser.add_argument(
        "--input-dir",
        type=Path,
        default=DIR_PDF,
        help="Pasta com os PDFs de entrada (padrão: dados/).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DIR_CHUNKS,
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
