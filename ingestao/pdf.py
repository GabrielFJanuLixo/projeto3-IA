"""Extração de texto, tópicos e chunks por página de um PDF."""
from collections.abc import Iterator
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from pypdf.generic import Destination
from pypdf.types import OutlineType

from config import TAMANHO_CHUNK, SOBREPOSICAO_CHUNK
from esquemas.documento import DocumentChunk, PageMetadata, Topic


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
        chunk_size=TAMANHO_CHUNK,
        chunk_overlap=SOBREPOSICAO_CHUNK,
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
