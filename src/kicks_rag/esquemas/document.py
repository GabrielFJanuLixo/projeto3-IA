"""Modelos Pydantic para documentos, páginas e chunks."""

from pydantic import BaseModel, Field


class Topic(BaseModel):
    title: str
    children: list["Topic"] = Field(default_factory=list)


class PageMetadata(BaseModel):
    number: int
    topics: list[Topic] = Field(default_factory=list)


class DocumentChunk(BaseModel):
    text: str
    source: str
    page: PageMetadata
