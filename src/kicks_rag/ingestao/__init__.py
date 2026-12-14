"""Ingestão de documentos para o pipeline RAG."""

from kicks_rag.ingestao.chunk_splitter import extract_chunks_from_pdf
from kicks_rag.esquemas.document import DocumentChunk

__all__ = ["DocumentChunk", "extract_chunks_from_pdf"]
