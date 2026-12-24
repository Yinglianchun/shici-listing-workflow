"""Find literal candidates and validate supplied reviews for one scope and version."""
import hashlib
import json
import re
import sys
from pathlib import Path

STATUSES = ("连续原词", "自然表达", "限定场景", "仅后台", "未覆盖", "待核")


def literal_pattern(term):
    words = r"\s+".join(re.escape(word) for word in term.split())
    return re.compile(r"(?<!\w)" + words + r"(?!\w)", re.IGNORECASE)


def positive_literal(pattern, text, quote):
    # Search in the original field so a clipped quote cannot hide a negation.
    for section in re.finditer(re.escape(quote), text):
        for match in pattern.finditer(text, section.start()):
            if match.end() > section.end():
                break
            if not re.search(r"\b(?:non|not|no|without)[\s‐‑‒–—-]+$", text[:match.start()], re.I):
                return True
    return False


def substantive(text):
    return isinstance(text, str) and text.strip().rstrip("。.!") not in (
        "", "意思相同", "同义", "语义相同")


def verified_status(review, fields, backend, pattern, conditions=None):
    status = review.get("status", "待核")
    if status not in STATUSES:
        raise ValueError(f"未知核对结果 {status}")
    if not substantive(review.get("reason")):
        return "待核"
    if status in ("未覆盖", "待核"):
        return status

    source = backend if status == "仅后台" else fields
    quotes = review.get("evidence", {})
    if not quotes or any(not quote.strip() or quote not in source.get(field, "")
                         for field, quote in quotes.items()):
        return "待核"
    if conditions is not None:
        # Conditions come from the frozen selection, never from the reviewed draft.
        proofs = review.get("proofs", {})
        if not conditions or set(proofs) != set(conditions):
            return "待核"
        for label, proof in proofs.items():
            field = proof.get("field")
            excerpt = proof.get("quote", "")
            if (not excerpt.strip() or excerpt not in quotes.get(field, "")
                    or proof.get("fact") != conditions[label]
                    or not substantive(proof.get("why"))):
                return "待核"
    if status == "连续原词" and not any(
            positive_literal(pattern, source[field], quote) for field, quote in quotes.items()):
        return "待核"
    # A literal that occurs only in a negated phrase cannot be rescued by relabelling it.
    if status in ("自然表达", "仅后台") and all(pattern.search(q) for q in quotes.values()):
        if not any(positive_literal(pattern, source[f], q) for f, q in quotes.items()):
            return "待核"
    return status


def check(terms, fields, version, backend=None, reviews=None, plan=None):
    backend = backend or {}
    reviews = reviews or {}
    ids = [item["id"] for item in terms]
    if (not str(version or "").strip() or not all(str(k or "").strip() for k in ids)
            or len(set(ids)) != len(ids)):
        raise ValueError("请提供版本和唯一的非空 ID")
    if set(reviews) - set(ids):
        raise ValueError("复核记录包含清单外 ID")

    if plan is not None:
        if not all(str(plan.get(k) or "").strip() for k in
                   ("store", "market", "sku", "selection", "basis", "scope")):
            raise ValueError("缺少子体、选词版本、基数或范围")
        if not terms or {r["id"]: r["term"] for r in terms} != plan["terms"]:
            raise ValueError("与写前清单不符，请核对漏行、增行或改词")
        if set(plan["conditions"]) != set(ids) or any(
            not isinstance(c, dict) or not c
            or any(not label.strip() or not fact.strip() for label, fact in c.items()) for c in plan["conditions"].values()
        ):
            raise ValueError("写前逐词列出独立条件")
        if (not (fields or backend) or set(fields) != set(plan["fields"])
                or set(backend) != set(plan.get("backend", []))):
            raise ValueError("与本次核对字段不一致")
        if set(fields) & set(backend) or any(not v.strip() for v in [*fields.values(), *backend.values()]):
            raise ValueError("前后台字段重复或字段缺稿")
        if plan["scope"] == "长描述" and (backend or any(not f.startswith("长描述") for f in fields)):
            raise ValueError("长描述只接受本稿段落")
    snapshot = json.dumps([plan, version, fields, backend], sort_keys=True, ensure_ascii=False)
    revision = hashlib.sha256(snapshot.encode()).hexdigest()
    rows = []
    counts = dict.fromkeys(STATUSES, 0)
    for item in terms:
        key, term = item["id"], item["term"]
        if not term.strip():
            raise ValueError(f"{key} 缺少核对词")
        pattern = literal_pattern(term)
        review = reviews.get(key, {})
        status = "待核"
        if review.get("version") == version and (plan is None or review.get("revision") == revision):
            status = verified_status(review, fields, backend, pattern,
                                     plan["conditions"][key] if plan is not None else None)
        counts[status] += 1
        rows.append({
            "id": key, "term": term, "status": status,
            "front_candidates": [k for k, v in fields.items() if pattern.search(v)],
            "backend_candidates": [k for k, v in backend.items() if pattern.search(v)],
            "review": review,
        })

    total = len(rows)
    covered = counts["连续原词"] + counts["自然表达"]
    return {"version": version, "revision": revision, "rows": rows, "counts": counts,
            "evidence_complete": plan is not None and counts["待核"] == 0,
            "review_rate": (total - counts["待核"]) / total if total else None,
            "front_rate": covered / total if total else None}


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    result = check(**data)
    Path(sys.argv[2]).write_text(json.dumps(result, ensure_ascii=False, indent=2),
                                 encoding="utf-8")
