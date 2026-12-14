# Resultados preliminares (14/12/2026)

Chunks da ingestão com `chunk_size=1400` e sobreposição 250: **747 chunks**.
14 perguntas, k=5. Reproduzir com `poetry run task benchmark` e `poetry run task evaluate`.

## Índices

| Índice (parâmetro)  | recall@5 vs. FLAT | hit@5 |   MRR | Latência (ms) | Tamanho (KB) |
|---------------------|------------------:|------:|------:|--------------:|-------------:|
| FLAT                |             1,000 | 1,000 | 1,000 |         0,033 |         2241 |
| IVF (nprobe=1)      |             0,800 | 0,857 | 0,857 |         0,005 |         2304 |
| IVF (nprobe=8)      |             1,000 | 1,000 | 1,000 |         0,018 |         2304 |
| HNSW (efSearch=8)   |             0,986 | 1,000 | 1,000 |         0,008 |         2439 |
| HNSW (efSearch=16)  |             1,000 | 1,000 | 1,000 |         0,011 |         2439 |
| IVF-PQ (nprobe=1)   |             0,757 | 0,857 | 0,821 |         0,011 |          146 |
| IVF-PQ (nprobe=8)   |             0,829 | 1,000 | 0,917 |         0,032 |          146 |

Latência mediana só da busca, 1 thread, sem contar o embedding da pergunta.

## Respostas com e sem RAG (índice FLAT)

| Métrica                      | Sem RAG |  Com RAG |
|------------------------------|--------:|---------:|
| Nota média (0 a 1)           |    0,68 |     0,93 |
| Corretas / parciais / erradas| 6 / 7 / 1 | 12 / 2 / 0 |
| Contradizem o manual         |  4 / 14 |   0 / 14 |
| Fiéis aos trechos            |       — |  14 / 14 |
| Latência mediana da resposta |  13,3 s |   10,3 s |

## O que o manual contradiz nas respostas sem RAG

- Óleo: indica 0W-20 como preferencial; o manual recomenda 5W-30.
- Superaquecimento: manda desligar o motor; o manual manda manter ligado, salvo vapor ou vazamento.
- Criança no banco da frente: sugere exceções que a Nissan veda no manual.
- Chave canivete: põe o polo + para cima; o manual manda voltá-lo para baixo.

## Limitações

- Amostra pequena (14 perguntas) e perguntas fáceis: o hit@5 satura.
- Gabarito e respostas de referência feitos com auxílio de IA, sem revisão do grupo.
- Corretor é um LLM, em uma única execução.
- Com 747 vetores, as diferenças de latência entre índices são de microssegundos.
- Com os chunks anteriores (800/150, 1244 chunks), a nota foi 0,71 sem RAG e 0,89 com RAG.
  A resposta sem RAG não usa os chunks, então a variação de 0,71 para 0,68 é ruído
  entre execuções, e diferenças dessa ordem não devem ser interpretadas.
