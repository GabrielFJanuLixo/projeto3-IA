# Projeto 3 — Inteligência Artificial

## Tema 3: LLMs, SLMs, RAG e busca vetorial

Sistema de recuperação de informações e geração de respostas fundamentadas no
manual público do Nissan Kicks 2024/2025. O projeto vai comparar estratégias
de busca vetorial e avaliar recuperação, qualidade das respostas e latência,
incluindo uma referência de respostas sem RAG.

## Requisitos

- Python 3.11 ou superior
- Poetry 2.x
- Chave da API do Gemini

## Preparar o ambiente

```bash
poetry install
cp .env.example .env   # e cole a sua chave
poetry run task ingest
poetry run task index
```

`ingest` lê os PDFs de `manual/` e grava um JSON por PDF em `dados/chunks/`.
Cada chunk inclui texto, o nome do PDF em `source`, número da página e tópicos
do sumário, sem metadados de seção. Para usar outras pastas, informe
`--input-dir` e `--output-dir`. Os requisitos experimentais estão no PDF em
`enunciado/`.

`index` gera os embeddings (`gemini-embedding-2`, 768 dimensões) e grava em
`dados/indices/` os índices FAISS FLAT, IVF, HNSW e IVF-PQ. Os embeddings ficam
em cache, então uma nova execução só envia à API o que mudou.

## Uso de IA

A indexação foi escrita com auxílio do Claude Code (declarar no relatório).
