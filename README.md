# projeto3-IA

RAG sobre o manual do proprietário do Nissan Kicks (Tema 3: LLMs, RAG e busca vetorial).

## Pipeline

    PDF -> chunking -> data/chunks.jsonl -> embeddings (gemini-embedding-2, 768d)
        -> índices FAISS (FLAT, IVF, HNSW, IVF-PQ) -> top-k -> gemini-3.8-flash

## Como rodar

    python3.12 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env        # e cole sua chave do Gemini

    # chunking PROVISÓRIO (mock); o PDF não vai para o git
    python src/mock_chunks.py caminho/do/manual.pdf

    python src/indexar.py                        # embeddings + 4 índices
    python src/buscar.py "como trocar o pneu?"   # só recuperação
    python src/perguntar.py "qual óleo usar?"    # com e sem RAG
    python src/benchmark.py                      # results/benchmark.csv

## Para quem está fazendo o chunking

Gere `data/chunks.jsonl`, um JSON por linha:

    {"id": "p041-c02", "text": "...", "page": 41, "section": "Segurança"}

`id` único, `text` não vazio, `page` = página do PDF começando em 1 (não o número
impresso no rodapé). `section` é opcional. Depois é só rodar `indexar.py`: o cache
só embeda o que mudou.

## Limitações atuais

- Os chunks são mock (janelas de 1200 caracteres, 200 de sobreposição, sem atravessar páginas).
- O gabarito (`eval/perguntas.jsonl`) tem 14 perguntas, foi montado com auxílio de IA e
  três entradas foram ampliadas depois de ver os resultados. Precisa de revisão do grupo.
- Com poucas centenas de vetores, a diferença de latência entre os índices é de
  microssegundos; o tempo real é dominado pelas chamadas à API.
- Ainda não há avaliação da qualidade das respostas com e sem RAG em lote.

## Uso de IA

Código de indexação e avaliação escrito com auxílio do Claude Code (declarar no relatório).
