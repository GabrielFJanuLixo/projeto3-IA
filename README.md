# Perguntas e respostas sobre o manual do Nissan Kicks com RAG

Projeto da Unidade III de Inteligência Artificial (UFRN, Prof. Marcelo A. C. Fernandes).
**Tema 3: LLMs, SLMs, RAG e busca vetorial.**

O sistema responde dúvidas sobre o Nissan Kicks 2024/2025 consultando o manual do
proprietário (327 páginas) e citando a página usada. O projeto compara duas
estratégias de busca vetorial (FLAT e IVF) e as respostas do modelo com e sem RAG.
O enunciado está em [`enunciado/`](enunciado/).

## Organização

A ingestão prepara a base vetorial; a busca consulta a base pronta. Cada pacote
executável tem seu próprio `__main__.py` para os argumentos e a saída no terminal.

```
config.py              caminhos, modelos e parâmetros
ingestao/
  __main__.py              comandos chunks e indexar
  pdf.py                   extração do texto, tópicos e chunking por página
  chunks.py                gravação, leitura e normalização dos chunks JSON
  embeddings.py            embeddings dos documentos em lotes
  cache.py                 persistência do cache de embeddings em NPZ
  indices.py               construção dos índices FAISS FLAT e IVF
  indexacao.py              coordenação dos embeddings e criação dos índices
busca/
  __main__.py              comando de busca
  embeddings.py            preparação do embedding da pergunta
  recuperacao.py            consulta aos índices e recuperação dos chunks
rag/
  __main__.py              comando de perguntas e respostas
  responder.py             prompts e geração de respostas com e sem RAG
avaliacao/
  __main__.py              comandos indices e respostas
  indices.py               métricas e comparação dos índices FLAT e IVF
  respostas.py             correção e fidelidade das respostas
  relatorios.py            CSV, Markdown e apresentação dos resultados
  leitura.py               leitura das perguntas dos experimentos
  perguntas.jsonl          perguntas, páginas esperadas e referências
  respostas.md             respostas e correções da última execução
integracoes/
  gemini.py                conexão, tentativas e chamadas à API
  embeddings.py            geração e normalização de vetores compartilhada
  indices.py               gravação, carregamento e validação dos índices FAISS
esquemas/
  documento.py             modelos de chunks, páginas e tópicos
  avaliacao.py             modelos de correção e fidelidade
dados/                 manual em PDF e arquivos gerados
enunciado/             enunciado do projeto
```

A ingestão usa a persistência compartilhada para salvar os índices; a busca, o
RAG e a avaliação usam essa mesma integração para carregar os índices prontos.
A geração de vetores normalizados é compartilhada entre documentos e perguntas.

Os comandos Taskipy apontam para os pontos de entrada dos pacotes:

| Task | Comando |
|---|---|
| `ingest` | `python -m ingestao chunks` |
| `index` | `python -m ingestao indexar` |
| `search` | `python -m busca` |
| `ask` | `python -m rag` |
| `benchmark` | `python -m avaliacao indices` |
| `evaluate` | `python -m avaliacao respostas` |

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
| FLAT | busca exata, compara com todos os vetores |
| IVF | 19 grupos; visita os `nprobe` mais próximos (padrão: 8) |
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

`ask` e `search` aceitam `--indice flat|ivf` e `-k`. Os CSVs das
avaliações são gravados em `dados/resultados/`.

## Resultados

### Índices (14 perguntas, k = 5)

| Índice | recall@5 vs. FLAT | hit@5 | MRR | Latência (ms) | Tamanho (KB) |
|---|--:|--:|--:|--:|--:|
| FLAT | 1,000 | 1,000 | 1,000 | 0,033 | 2241 |
| IVF (nprobe = 1) | 0,800 | 0,857 | 0,857 | 0,005 | 2304 |
| IVF (nprobe = 4) | 0,929 | 1,000 | 1,000 | 0,011 | 2304 |
| IVF (nprobe = 8) | 1,000 | 1,000 | 1,000 | 0,018 | 2304 |
| IVF (nprobe = 16) | 1,000 | 1,000 | 1,000 | 0,031 | 2304 |

A latência é a mediana só da busca, em 1 thread. Com `nprobe` = 8 o IVF devolve o
mesmo resultado do FLAT em cerca de metade do tempo; visitando um só grupo, é mais
rápido e perde 20% dos vizinhos. Para uma base deste tamanho a diferença é de
microssegundos, e o FLAT é suficiente.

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

- Amostra pequena: 14 perguntas, e o hit@5 chega a 1,000 em quase todas as configurações.
- Perguntas, páginas esperadas e respostas de referência foram elaboradas com auxílio
  de IA; as páginas de três perguntas foram ampliadas após os primeiros resultados.
- A correção é feita por um modelo da mesma família do avaliado, em uma única execução.
- Só o texto do PDF é usado; o que está apenas em figuras se perde.

## Uso de IA generativa

O Claude Code (Anthropic) apoiou a escrita e a organização do código, o conjunto de
perguntas e a documentação. Os modelos Gemini fazem parte do próprio sistema.
