# Perguntas e respostas sobre o manual do Nissan Kicks com RAG

Projeto da Unidade III de Inteligência Artificial (UFRN, Prof. Marcelo A. C. Fernandes).
**Tema 3: LLMs, SLMs, RAG e busca vetorial.**

O sistema responde dúvidas sobre o Nissan Kicks 2024/2025 consultando o manual do
proprietário (327 páginas) e citando a página usada. O projeto compara duas
estratégias de busca vetorial (FLAT e IVF) e as respostas do modelo com e sem RAG.
O enunciado está em [`enunciado/`](enunciado/). A fonte pública da base é o
[portal de manuais da Nissan Brasil](https://www.nissan.com.br/servicos/manuais/kicks.html/1000.html).
O PDF utilizado está em `dados/`; não usamos os manuais de outros países.
As páginas nas citações e na avaliação são as posições físicas do PDF (começando
em 1), que podem diferir da numeração impressa no manual.

## Nomenclatura do Tema 3

O enunciado (página 7) pede indexação vetorial e comparação de pelo menos duas
estratégias de busca. Neste projeto:

- **Estratégia de busca:** FLAT (busca exata) ou IVF (busca por grupos).
- **Índice vetorial:** estrutura FAISS que armazena os vetores e permite executar
  a estratégia escolhida; os arquivos são `flat.faiss` e `ivf.faiss`.
- **Indexação vetorial:** preparação desses índices durante a ingestão.
- **Configuração da busca:** no IVF, `nprobe` determina quantos grupos consultar.
  Os valores 1, 4, 8 e 16 são configurações da mesma estratégia.
- **Avaliação da recuperação:** compara recall@k em relação ao FLAT, hit@k, MRR
  e latência; o tamanho medido é o do índice serializado.

## Organização

A ingestão prepara a base vetorial; a busca consulta a base pronta. Cada pacote
executável tem seu próprio `__main__.py` para os argumentos e a saída no terminal.

```
config.py              caminhos, modelos e parâmetros
ingestao/
  __main__.py              comandos chunks e indexar
  pdf.py                   extração do texto, tópicos e chunking por página
  chunks.py                gravação, leitura e normalização dos chunks JSON
  indexacao.py              embeddings em lotes, cache e construção dos índices
busca/
  __main__.py              comando de busca
  recuperacao.py            embedding da pergunta e recuperação dos chunks
rag/
  __main__.py              comando de perguntas e respostas
  responder.py             prompts e geração de respostas com e sem RAG
avaliacao/
  __main__.py              comandos recuperacao e respostas
  recuperacao.py           avaliação das estratégias de busca FLAT e IVF
  respostas.py             correção e fidelidade das respostas
  relatorios.py            leitura das perguntas, CSV, Markdown e resumos
  perguntas.jsonl          perguntas, páginas esperadas e referências
  respostas.md             respostas e correções da última execução
integracoes/
  gemini.py                chamadas à API e geração dos embeddings normalizados
  indices.py               gravação, carregamento e validação dos índices FAISS
esquemas/
  documento.py             modelos de chunks, páginas e tópicos
  avaliacao.py             modelos de correção e fidelidade
dados/                 manual em PDF e arquivos gerados
enunciado/             enunciado do projeto
```

A ingestão usa a persistência compartilhada para salvar os índices; a busca, o
RAG e a avaliação usam essa mesma integração para carregar os índices prontos.
A geração de vetores normalizados em `integracoes/gemini.py` é compartilhada
entre documentos e perguntas. Lotes e cache ficam junto da indexação, em
`ingestao/indexacao.py`.

Os comandos Taskipy apontam para os pontos de entrada dos pacotes:

| Task | Comando |
|---|---|
| `ingest` | `python -m ingestao chunks` |
| `index` | `python -m ingestao indexar` |
| `search` | `python -m busca` |
| `ask` | `python -m rag` |
| `benchmark` | `python -m avaliacao recuperacao` |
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

## Protocolo dos experimentos

1. Extraímos texto por página e dividimos em chunks com sobreposição. Os tópicos
   do sumário acompanham as páginas e entram no título usado no embedding.
   Não há OCR nem processamento de imagens.
2. FLAT e IVF recebem exatamente os mesmos vetores normalizados. O produto
   interno equivale à similaridade cosseno. FLAT é a referência exata; IVF consulta
   apenas os grupos selecionados, podendo perder vizinhos.
3. As 14 perguntas de `avaliacao/perguntas.jsonl` têm páginas esperadas e respostas
   de referência. Fixe esse conjunto antes da execução final.
4. `recall@k` mede a fração dos vizinhos do FLAT recuperada, **não** a fração de
   todos os trechos relevantes do manual. `hit@k` mede se alguma página esperada
   apareceu; `MRR@k` mede o inverso da posição do primeiro acerto (zero sem acerto).
5. A latência da busca mede somente `indice.search`, após aquecimento, com 200
   repetições por pergunta e uma thread FAISS. Exclui API, embedding e leitura de disco.
6. A comparação com/sem RAG usa o mesmo modelo de resposta, temperatura zero e as
   mesmas perguntas. O avaliador recebe a referência e a resposta sem citações.
   A fidelidade verifica apoio no contexto; não mede a correção das citações.
7. A latência da resposta sem RAG mede a geração; com RAG inclui embedding da
   pergunta, busca e geração. Ambas incluem espera e tentativas da API, mas excluem
   as chamadas de correção. Uma execução por pergunta não permite conclusões
   robustas sobre velocidade; a ordem atual é sempre sem RAG e depois com RAG.

Os prefixos usados nos embeddings seguem a
[documentação do Gemini Embedding](https://aistudio.google.com/docs/embeddings):
consulta com `task: question answering | query: ...` e documento com
`title: ... | text: ...`. O cache evita repetir chamadas para chunks já processados;
a assinatura do índice impede consultar uma base criada com outros chunks.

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
poetry run task benchmark                        # compara as estratégias de busca
poetry run task evaluate                         # avalia as respostas (mais de 10 min)
```

`ask`, `search` e `evaluate` aceitam `--estrategia flat|ivf` e `-k`. Os CSVs das
avaliações são gravados em `dados/resultados/`. O benchmark usa a coluna
`estrategia` para identificar FLAT ou IVF e `parametro` para a configuração.
CSVs antigos podem ter essa primeira coluna chamada `indice`.

As execuções também gravam `benchmark.json` ou `respostas.json` ao lado do CSV,
com modelos, parâmetros, identificação dos dados e ambiente. Esses arquivos
registram a configuração da execução; um CSV de respostas incompleto indica uma
execução interrompida.
Guarde e versione CSV e JSON usados no relatório. Uma nova execução sobrescreve
os arquivos de mesmo nome; copie os resultados antes de comparar novas execuções.

## Resultados registrados anteriormente

As tabelas abaixo são registros da versão anterior, **não foram recalculadas nesta
revisão**. O arquivo `avaliacao/respostas.md` contém respostas e vereditos; os CSVs
originais de benchmark e respostas não estão presentes neste checkout. Portanto,
as latências, contradições e fidelidade aqui transcritas ainda precisam ser
confirmadas com novas execuções e respectivos CSVs/JSONs antes da entrega.
O benchmark agora faz aquecimento antes de medir, podendo produzir outros tempos.


### Estratégias de busca (14 perguntas, k = 5)

| Estratégia / configuração | recall@5 vs. FLAT | hit@5 | MRR@5 | Latência (ms) | Tamanho do índice (KiB) |
|---|--:|--:|--:|--:|--:|
| FLAT | 1,000 | 1,000 | 1,000 | 0,033 | 2241 |
| IVF (nprobe = 1) | 0,800 | 0,857 | 0,857 | 0,005 | 2304 |
| IVF (nprobe = 4) | 0,929 | 1,000 | 1,000 | 0,011 | 2304 |
| IVF (nprobe = 8) | 1,000 | 1,000 | 1,000 | 0,018 | 2304 |
| IVF (nprobe = 16) | 1,000 | 1,000 | 1,000 | 0,031 | 2304 |

A latência é a mediana só da busca, em 1 thread. Com `nprobe` = 8 o IVF devolve o
mesmo conjunto de vizinhos do FLAT nesta amostra, em cerca de metade do tempo;
visitando um só grupo, recupera em média 80% dos vizinhos do FLAT. Para uma base deste tamanho a diferença é de
microssegundos, e o FLAT é suficiente.

### Respostas com e sem RAG (estratégia FLAT)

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

## Atendimento ao enunciado e pendências da entrega

| Exigência do Tema 3 | Onde está implementada / situação |
|---|---|
| Base de conhecimento com documentos públicos | Manual Nissan em `dados/`, fonte pública indicada acima |
| Pré-processamento, chunking, embeddings e indexação | `ingestao/` e `integracoes/gemini.py` |
| Pelo menos duas estratégias de busca | FLAT e IVF; quatro valores de `nprobe` no experimento IVF |
| LLM ou SLM e comparação com/sem RAG | `rag/responder.py` e `avaliacao/respostas.py`; basta um LLM, SLM não é obrigatório |
| Recuperação, qualidade das respostas e latência | `avaliacao/`; executar novamente e preservar os resultados brutos |
| Prompt engineering, reranking, MCP ou multiagentes | Opcionais; não são necessários para este escopo |

Para concluir a entrega, ainda é necessário:

- Revisar manualmente as referências e as correções automáticas; preservar casos
  em que o manual não oferece uma resposta completa, como o pareamento Bluetooth.
- Executar e guardar os experimentos finais; registrar máquina, versões e condições
  de execução. O JSON registra parte desse contexto, e `poetry.lock` fixa dependências.
- Preparar o relatório de até 20 páginas, com fundamentação, protocolo, resultados,
  gráficos, limitações, referências e contribuições dos integrantes.
- Gravar o vídeo de 4 a 5 minutos com participação de todos e reunir os links no PDF
  de entrega. O enunciado informa prazo de 17/12/2026 às 23h59.

A estrutura atual mantém um arquivo por parte relevante do fluxo. Cache e tentativas
são úteis por causa das chamadas externas; esquemas validam os chunks e a correção
estruturada. Não há necessidade de interface web, banco vetorial separado,
framework de agentes ou novas estratégias para cumprir este tema.

## Uso de IA generativa

Claude Code (Anthropic) e Codex (OpenAI) apoiaram a escrita e a organização do código, o conjunto de
perguntas e a documentação. Os modelos Gemini fazem parte do próprio sistema.
