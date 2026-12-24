"""Find literal candidates and validate supplied reviews for one scope and version."""
import json
import re
import sys
from pathlib import Path

STATUSES = ("连续原词", "自然表达", "限定场景", "仅后台", "未覆盖", "待核")


def literal_pattern(term):
    words = r"\s+".join(re.escape(word) for word in term.split())
    return re.compile(r"(?<!\w)" + words + r"(?!\w)", re.IGNORECASE)


def verified_status(review, fields, backend, pattern):
    status = review.get("status", "待核")
    if status not in STATUSES:
        raise ValueError(f"未知核对结果 {status}")
    if not review.get("reason", "").strip():
        return "待核"
    if status in ("未覆盖", "待核"):
        return status

    source = backend if status == "仅后台" else fields
    quotes = review.get("evidence", {})
    if not quotes or any(not quote.strip() or quote not in source.get(field, "")
                         for field, quote in quotes.items()):
        return "待核"
    if status == "连续原词":
        for field, quote in quotes.items():
            for section in re.finditer(re.escape(quote), source[field]):
                match = pattern.search(source[field], section.start())
                if match and match.end() <= section.end():
                    return status
        return "待核"
    return status


def check(terms, fields, version, backend=None, reviews=None):
    backend = backend or {}
    reviews = reviews or {}
    ids = [item["id"] for item in terms]
    if not version or not all(ids) or len(set(ids)) != len(ids):
        raise ValueError("请提供版本和唯一的非空 ID")
    if set(reviews) - set(ids):
        raise ValueError("复核记录包含清单外 ID")

    rows = []
    counts = dict.fromkeys(STATUSES, 0)
    for item in terms:
        key, term = item["id"], item["term"]
        if not term.strip():
            raise ValueError(f"{key} 缺少核对词")
        pattern = literal_pattern(term)
        review = reviews.get(key, {})
        status = "待核"
        if review.get("version") == version:
            status = verified_status(review, fields, backend, pattern)
        counts[status] += 1
        rows.append({
            "id": key, "term": term, "status": status,
            "front_candidates": [k for k, v in fields.items() if pattern.search(v)],
            "backend_candidates": [k for k, v in backend.items() if pattern.search(v)],
            "review": review,
        })

    total = len(rows)
    covered = counts["连续原词"] + counts["自然表达"]
    return {"version": version, "rows": rows, "counts": counts,
            "review_rate": (total - counts["待核"]) / total if total else None,
            "front_rate": covered / total if total else None}


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    result = check(**data)
    Path(sys.argv[2]).write_text(json.dumps(result, ensure_ascii=False, indent=2),
                                 encoding="utf-8")
