import json

from portfolio_eval import align, hits_at_k, is_perfect, load_invoice, load_ranks


def detail(case_id, field_ok=True, fp=0, fn=0, error_kind=None):
    return {"id": case_id, "scalars": {"number": field_ok}, "items": [2, fp, fn],
            "error_kind": error_kind}


def test_is_perfect_needs_fields_and_lines():
    assert is_perfect(detail("a"))
    assert not is_perfect(detail("a", field_ok=False))
    assert not is_perfect(detail("a", fp=1))
    assert not is_perfect(detail("a", fn=1))


def test_load_invoice_excludes_api_errors(tmp_path):
    path = tmp_path / "eval.json"
    path.write_text(json.dumps({"details": [detail("a"), detail("b", field_ok=False),
                                            detail("c", error_kind="api")]}), encoding="utf-8")
    assert load_invoice(path) == {"a": True, "b": False}


def test_align_keeps_common_cases_in_same_order():
    assert align({"b": True, "a": False, "x": True}, {"a": True, "b": False}) == ([False, True], [True, False])


def test_hits_at_k_handles_missing_rank():
    assert hits_at_k({"q1": 1, "q2": 4, "q3": None}, 3) == {"q1": True, "q2": False, "q3": False}


def test_load_ranks(tmp_path):
    path = tmp_path / "results.json"
    path.write_text(json.dumps({"first_gold_rank": {"dense": {"q1": 1}}}), encoding="utf-8")
    assert load_ranks(path) == {"dense": {"q1": 1}}