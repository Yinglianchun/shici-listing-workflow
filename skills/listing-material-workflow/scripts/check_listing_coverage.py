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


NEGATION = re.compile(r"\b(?:non|not|no|without)[\s‐‑‒–—-]+$", re.I)


def positive_literal(pattern, text, quote):
    # Search in the original field so a clipped quote cannot hide a negation.
    for section in re.finditer(re.escape(quote), text):
        for match in pattern.finditer(text, section.start()):
            if match.end() > section.end():
                break
            if not NEGATION.search(text[:match.start()]):
                return True
    return False


def substantive(text):
    return isinstance(text, str) and text.strip().rstrip("。.!") not in (
        "", "意思相同", "同义", "语义相同")


# Only count a color that modifies the named part, not two unrelated words.
PARTS = {"镜片": r"lens(?:es)?", "镜框": r"(?:frame|rim)s?", "鼻梁": r"bridges?",
         "镜腿": r"(?:temple|arm)s?", "鼻托": r"nose pads?"}
COLOR = (r"(?:rose gold|light gold|gold(?:en)?|silver|black|white|brown|gr[ae]y|blue|"
         r"green|pink|purple|red|yellow|orange|clear|amber|bronze|champagne|beige|tortoise)")
COLOR_PATTERNS = {
    part: re.compile(
        rf"\b(?:({COLOR})(?:[- ](?:tinted|metal|finish on (?:its|the)))?[- ]{noun}"
        rf"|{noun} (?:is|are|in) ({COLOR})|{noun} (?:has|have) a ({COLOR}) finish)\b", re.I)
    for part, noun in PARTS.items()
}
POLARIZED = literal_pattern("polarized")


def color_name(value):
    return value.lower().replace("grey", "gray").replace("golden", "gold")


def part_colors(text, excerpt=None):
    # Match in the full field so clipping cannot drop a negation or shade modifier.
    spans = [(m.start(), m.end()) for m in re.finditer(re.escape(excerpt), text)] if excerpt else [(0, len(text))]
    result = set()
    for part, regex in COLOR_PATTERNS.items():
        for match in regex.finditer(text):
            if NEGATION.search(text[:match.start()]):
                continue
            if any(start <= match.start() and match.end() <= end for start, end in spans):
                result.add((part, color_name(next(value for value in match.groups() if value))))
    return result


def check_scope(scope, fields, backend):
    scope = scope.strip().removeprefix("仅").strip()
    if any(re.fullmatch(r"(?:后台)?搜索词\d*|后台.*", f) for f in fields):
        raise ValueError("后台搜索词须放入 backend")
    if any(not re.fullmatch(r"(?:后台)?搜索词\d*", f) for f in backend):
        raise ValueError("后台只接受搜索词")
    if scope in ("页面", "整页", "指定字段", "Listing"):
        return
    if scope in ("后台", "后台搜索词", "搜索词"):
        if fields or not backend:
            raise ValueError("后台核对不接受前台字段")
        return
    patterns = {
        "长描述": r"长描述(?:第?\d+段?)?", "标题": r"标题|商品名称",
        "五点": r"五点\d*", "亮点": r"(?:商品)?亮点\d*",
        "QA": r"QA\d*", "A+": r"A\+(?:模块)?\d*",
    }
    if scope not in patterns or backend or any(
            not re.fullmatch(patterns[scope], f.replace(" ", "")) for f in fields):
        raise ValueError("请核对范围与页面字段")


def verified_status(review, fields, backend, term, pattern, conditions, facts):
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
    required = part_colors(term)
    if conditions is not None:
        # Conditions come from the frozen selection, never from the reviewed draft.
        proofs = review.get("proofs", {})
        if not conditions or set(proofs) != set(conditions):
            return "待核"
        supported = set()
        for label, proof in proofs.items():
            field = proof.get("field")
            excerpt = proof.get("quote", "")
            if (not excerpt.strip() or excerpt not in quotes.get(field, "")
                    or proof.get("fact") != conditions[label]
                    or not substantive(proof.get("why"))):
                return "待核"
            fact = facts.get(conditions[label], {})
            if "color" in fact or label.endswith(("颜色", "框色", "片色")):
                part = fact.get("part")
                claim = (part, color_name(fact.get("color", "")))
                if (part not in PARTS or any(p in label and p != part for p in PARTS)
                        or claim not in part_colors(source[field], excerpt)):
                    return "待核"
                supported.add(claim)
        if not required <= supported:
            return "待核"
    elif not required <= set().union(*(part_colors(source[f], q) for f, q in quotes.items())):
        return "待核"

    # Check only quotes mentioning the claim. Extra material cannot cancel a negation.
    claims = [pattern]
    if positive_literal(POLARIZED, term, term):
        claims.append(POLARIZED)
    for claim in claims:
        mentions = [(source[f], q) for f, q in quotes.items() if claim.search(q)]
        if (mentions or (claim is pattern and status == "连续原词")) and not any(
                positive_literal(claim, text, q) for text, q in mentions):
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
        check_scope(plan["scope"], fields, backend)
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
            status = verified_status(review, fields, backend, term, pattern,
                                     plan["conditions"][key] if plan else None,
                                     plan.get("facts", {}) if plan else {})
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
