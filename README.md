# Projeto 3 — Inteligência Artificial

## Tema 3: LLMs, SLMs, RAG e busca vetorial

Sistema de recuperação de informações e geração de respostas fundamentadas no
manual público do Nissan Kicks 2024/2025. O projeto vai comparar estratégias
de busca vetorial e avaliar recuperação, qualidade das respostas e latência,
incluindo uma referência de respostas sem RAG.

## Requisitos

- Python 3.11 ou superior
- Poetry 2.x

## Preparar o ambiente

```bash
poetry install
poetry run task ingest
```

O comando lê os PDFs de `manual/` e grava um JSON por PDF em `dados/chunks/`.
Cada chunk inclui texto, o nome do PDF em `source`, número da página e tópicos
do sumário, sem metadados de seção. Para usar outras pastas, informe
`--input-dir` e `--output-dir`. Os requisitos experimentais estão no PDF em
`enunciado/`.
