# Projeto 3 — Inteligência Artificial

## Tema 3: LLMs, SLMs, RAG e busca vetorial

Sistema de recuperação de informações e geração de respostas fundamentadas no
manual público do Nissan Kicks 2024/2025. O projeto vai comparar estratégias
de busca vetorial e avaliar recuperação, qualidade das respostas e latência,
incluindo uma referência de respostas sem RAG.

Para entender como o código está organizado, leia o [guia do código](docs/codigo.md).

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

## Busca, RAG e avaliação

```bash
poetry run task search "como trocar o pneu?"     # só recuperação
poetry run task ask "qual óleo usar no motor?"   # resposta com e sem RAG
poetry run task benchmark                        # dados/resultados/benchmark.csv
poetry run task evaluate                         # dados/resultados/respostas.csv
```

`search` e `ask` aceitam `--indice flat|ivf|hnsw|ivfpq` e `-k`. O LLM é o
`gemini-3.8-flash`. O benchmark mede recall@k contra o FLAT, hit@k, MRR, latência
da busca e tamanho do índice, variando `nprobe` e `efSearch`.

Limitações da avaliação atual:

- O gabarito (`eval/perguntas.jsonl`, 14 perguntas) foi montado com auxílio de IA,
  e três entradas foram ampliadas depois de ver resultados. Precisa de revisão do grupo.
- As respostas de referência também foram escritas com auxílio de IA, a partir das
  páginas do manual, e algumas pedem detalhes além do que a pergunta pede.
- A correção das respostas é feita por um LLM (`gemini-3.7-flash`), de uma família
  igual à do modelo avaliado, em uma única execução.

`evaluate` responde as 14 perguntas com e sem RAG e corrige cada resposta contra a
referência, sem informar o modo ao corretor. Com RAG, verifica também se tudo o que
foi afirmado está nos trechos recuperados. Os números da última execução estão em
[docs/resultados.md](docs/resultados.md).
As perguntas, respostas e correções estão em [docs/respostas.md](docs/respostas.md).

## Uso de IA

A indexação, a RAG e a avaliação foram escritas com auxílio do Claude Code (declarar no relatório).
