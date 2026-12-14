# Perguntas e respostas sobre o manual do Nissan Kicks com RAG

Projeto da Unidade III de Inteligência Artificial (UFRN, Prof. Marcelo A. C. Fernandes).
**Tema 3: LLMs, SLMs, RAG e busca vetorial.**

O sistema responde dúvidas sobre o Nissan Kicks 2024/2025 consultando o manual do
proprietário (327 páginas) e citando a página usada. O projeto compara quatro
estratégias de busca vetorial (FLAT, IVF, HNSW e IVF-PQ) e as respostas do modelo
com e sem RAG.

## Organização

```
dados/          manual em PDF (os arquivos gerados também ficam aqui, fora do git)
ingestao/       etapa 1: corta o PDF em trechos
  chunk.py          extração do texto e chunking
  documento.py      formato de um trecho
rag/            etapas 2 a 4: indexar, buscar e responder
  indexar.py        gera os embeddings e cria os índices
  indices.py        índices FAISS: criar, salvar, carregar e consultar
  buscar.py         acha os trechos parecidos com a pergunta
  responder.py      resposta com e sem RAG (os prompts estão aqui)
  gemini.py         chamadas à API do Gemini
  leitura.py        lê os trechos e as perguntas
  config.py         caminhos, modelos e parâmetros
avaliacao/      experimentos
  perguntas.jsonl       14 perguntas, páginas esperadas e respostas de referência
  avaliar_indices.py    compara os quatro índices
  avaliar_respostas.py  corrige as respostas com e sem RAG
  respostas.md          todas as respostas e correções da última execução
```

## Como funciona

```
Indexação (uma vez):   PDF → trechos → embeddings → índices FAISS
Consulta:              pergunta → embedding → 5 trechos mais próximos → Gemini → resposta com a página
```

| Etapa | Escolha |
|---|---|
| Extração e chunking | pypdf por página; trechos de 1400 caracteres com 250 de sobreposição (747 trechos) |
| Embeddings | `gemini-embedding-2`, 768 dimensões, norma 1 |
| Índices | FAISS com produto interno (equivale ao cosseno) |
| IVF / IVF-PQ | 19 grupos; IVF-PQ com 96 subvetores de 4 bits |
| HNSW | M = 32, efConstruction = 200 |
| Resposta | `gemini-3.8-flash`, temperatura 0, k = 5 |

## Como rodar

Requer Python 3.11 ou superior, Poetry 2.x e uma chave da API do Gemini.
Os comandos são executados na raiz do repositório.

```bash
poetry install
cp .env.example .env      # cole a sua chave no arquivo .env
poetry run task ingest    # PDF -> dados/chunks/
poetry run task index     # trechos -> dados/indices/
```

```bash
poetry run task ask "qual óleo usar no motor?"   # resposta com e sem RAG
poetry run task search "como trocar o pneu?"     # só a busca, sem LLM
poetry run task benchmark                        # compara os índices
poetry run task evaluate                         # avalia as respostas (mais de 10 min)
```

`ask` e `search` aceitam `--indice flat|ivf|hnsw|ivfpq` e `-k`. Os CSVs das
avaliações são gravados em `dados/resultados/`.

## Resultados

### Índices (14 perguntas, k = 5)

| Índice | recall@5 vs. FLAT | hit@5 | MRR | Latência (ms) | Tamanho (KB) |
|---|--:|--:|--:|--:|--:|
| FLAT | 1,000 | 1,000 | 1,000 | 0,033 | 2241 |
| IVF (nprobe = 1) | 0,800 | 0,857 | 0,857 | 0,005 | 2304 |
| IVF (nprobe = 8) | 1,000 | 1,000 | 1,000 | 0,018 | 2304 |
| HNSW (efSearch = 8) | 0,986 | 1,000 | 1,000 | 0,008 | 2439 |
| HNSW (efSearch = 16) | 1,000 | 1,000 | 1,000 | 0,011 | 2439 |
| IVF-PQ (nprobe = 1) | 0,757 | 0,857 | 0,821 | 0,011 | 146 |
| IVF-PQ (nprobe = 8) | 0,829 | 1,000 | 0,917 | 0,032 | 146 |

A latência é a mediana só da busca, em 1 thread. Para uma base deste tamanho o
FLAT é suficiente; o IVF-PQ ocupa cerca de 15 vezes menos, com perda de recall.

### Respostas com e sem RAG (índice FLAT)

| Métrica | Sem RAG | Com RAG |
|---|--:|--:|
| Nota média (0 a 1) | 0,68 | 0,93 |
| Corretas / parciais / incorretas | 6 / 7 / 1 | 12 / 2 / 0 |
| Contradizem o manual | 4 de 14 | 0 de 14 |
| Fiéis aos trechos recuperados | não se aplica | 14 de 14 |
| Tempo mediano de resposta | 13,3 s | 10,3 s |

A nota é dada por um segundo modelo (`gemini-3.7-flash`), que compara a resposta
com a referência sem saber se ela usou RAG: correta = 1, parcial = 0,5,
incorreta = 0. Exemplos de erro sem RAG: indicar óleo 0W-20 (o manual recomenda
5W-30) e mandar desligar o motor superaquecido (o manual manda mantê-lo ligado,
salvo vapor ou vazamento).

## Limitações

- Amostra pequena: 14 perguntas, e o hit@5 chega a 1,000 em quase todos os índices.
- Perguntas, páginas esperadas e respostas de referência foram elaboradas com auxílio
  de IA; as páginas de três perguntas foram ampliadas após os primeiros resultados.
- A correção é feita por um modelo da mesma família do avaliado, em uma única execução.
- Só o texto do PDF é usado; o que está apenas em figuras se perde.

## Uso de IA generativa

O Claude Code (Anthropic) apoiou a escrita e a organização do código, o conjunto de
perguntas e a documentação. Os modelos Gemini fazem parte do próprio sistema.
