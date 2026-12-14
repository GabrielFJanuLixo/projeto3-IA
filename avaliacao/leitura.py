"""Leitura do conjunto de perguntas usado nos experimentos."""
import json

from config import PERGUNTAS


def carregar_perguntas() -> list[dict]:
    """Devolve [{pergunta, paginas, referencia}] de avaliacao/perguntas.jsonl."""
    linhas = PERGUNTAS.read_text(encoding="utf-8").splitlines()
    return [json.loads(l) for l in linhas if l.strip()]
