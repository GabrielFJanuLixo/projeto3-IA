# Guia do código

O projeto é uma linha de montagem. Cada etapa tem um arquivo.

```
manual/*.pdf
   │  ETAPA 1  ingestao/         corta o PDF em trechos (chunks)
   ▼
dados/chunks/*.json
   │  ETAPA 2  indexar.py        transforma cada trecho em vetor e monta os índices
   ▼
dados/indices/
   │  ETAPA 3  buscar.py         acha os trechos parecidos com a pergunta
   ▼
   │  ETAPA 4  rag.py            manda pergunta + trechos pro Gemini
   ▼
resposta com a página citada
```

A etapa 1 e a 2 rodam uma vez (ou quando o chunking muda). A 3 e a 4 rodam a cada pergunta.

## Arquivos (`src/kicks_rag/`)

| Arquivo | Para que serve | Comando |
|---|---|---|
| `ingestao/chunk.py` | Lê o PDF e corta em chunks, com página e tópicos do sumário | `poetry run task ingest` |
| `indexar.py` | Gera os embeddings e cria os 4 índices | `poetry run task index` |
| `buscar.py` | Só a busca, sem LLM | `poetry run task search "..."` |
| `rag.py` | Resposta com e sem RAG; os prompts estão aqui | `poetry run task ask "..."` |
| `avaliar_indices.py` | Compara FLAT, IVF, HNSW e IVF-PQ | `poetry run task benchmark` |
| `avaliar_respostas.py` | Corrige as respostas com e sem RAG | `poetry run task evaluate` |

Arquivos de apoio, usados pelas etapas:

| Arquivo | Para que serve |
|---|---|
| `config.py` | Caminhos, nomes dos modelos e parâmetros |
| `gemini.py` | Único lugar que chama a API do Gemini |
| `indices.py` | Os índices FAISS: criar, salvar, carregar, consultar |
| `leitura.py` | Lê os chunks e as perguntas |
| `esquemas/document.py` | Formato de um chunk |

## Por onde começar a ler

1. `config.py`
2. `rag.py`: a função `responder_com_rag` é o RAG inteiro em três linhas
3. `buscar.py` e `indices.py`
4. `indexar.py` e `gemini.py`
5. Os dois `avaliar_*.py`

## O caminho de uma pergunta

`poetry run task ask "qual óleo usar no motor?"`

1. `rag.py` carrega os chunks (`leitura.py`) e o índice (`indices.py`).
2. `buscar.recuperar` transforma a pergunta em vetor (`gemini.embed_consulta`).
3. `indices.mais_proximos` devolve os 5 chunks mais parecidos.
4. `rag.py` coloca esses chunks dentro do `PROMPT_RAG`.
5. `gemini.gerar` devolve a resposta.

## Quero mudar uma coisa, onde mexo?

| Mudança | Onde | Depois rodar |
|---|---|---|
| Tamanho do chunk | `ingestao/chunk.py` | `ingest` e `index` |
| Modelo, k ou parâmetro dos índices | `config.py` | `index`, se for de índice |
| Texto do prompt | `rag.py` | nada |
| Perguntas de avaliação | `eval/perguntas.jsonl` | `evaluate` |
