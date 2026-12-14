"""Lettura dei risultati dei progetti 1 e 2 per il report di portfolio (settimana 11).

Funzioni pure: leggono i file di risultati così come sono, senza chiamare l'API.
"""
import json
from pathlib import Path


def is_perfect(detail: dict) -> bool:
    """Stessa definizione di invoice-extractor: tutti i campi giusti, nessuna riga sbagliata o mancante."""
    _, false_pos, false_neg = detail["items"]
    return all(detail["scalars"].values()) and false_pos == 0 and false_neg == 0


def load_invoice(path: Path) -> dict[str, bool]:
    """{id del caso: record perfetto?}. Gli errori API non sono colpa del modello: esclusi."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {d["id"]: is_perfect(d) for d in data["details"] if d["error_kind"] != "api"}


def align(a: dict[str, bool], b: dict[str, bool]) -> tuple[list[bool], list[bool]]:
    """Solo i casi presenti in entrambi, nello stesso ordine: serve ai test appaiati."""
    common = sorted(a.keys() & b.keys())
    return [a[k] for k in common], [b[k] for k in common]


def load_ranks(path: Path) -> dict[str, dict[str, int | None]]:
    """AI-act-QA: {modalità: {id domanda: posizione del primo pezzo giusto, o None}}."""
    return json.loads(Path(path).read_text(encoding="utf-8"))["first_gold_rank"]


def hits_at_k(ranks: dict[str, int | None], k: int) -> dict[str, bool]:
    """hit@k per domanda: vero se il primo pezzo giusto è tra i primi k."""
    return {qid: rank is not None and rank <= k for qid, rank in ranks.items()}