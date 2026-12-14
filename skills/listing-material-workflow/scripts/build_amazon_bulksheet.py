"""Build and verify an Amazon Sponsored Products bulksheet from a reviewed plan."""

import argparse
from collections import Counter
from datetime import date
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory

from openpyxl import load_workbook


SHEET = "Sponsored Products Campaigns"
DEFAULT_TEMPLATE = Path(__file__).resolve().parents[1] / "assets/Amazon_AdvertisingBulksheetTemplate-seller.xlsx"
FIELDS = (
    "Product", "Entity", "Operation", "Campaign ID", "Ad Group ID", "Portfolio ID",
    "Campaign Name", "Ad Group Name", "Start Date", "End Date", "Targeting Type", "State",
    "Daily Budget", "SKU", "Ad Group Default Bid", "Bid", "Keyword Text", "Match Type",
    "Bidding Strategy", "Placement", "Percentage",
)
NEGATIVE_LISTS = (
    ("negative_exact", "Negative Keyword", "negativeExact", 10),
    ("negative_phrase", "Negative Keyword", "negativePhrase", 4),
    ("campaign_negative_exact", "Campaign Negative Keyword", "negativeExact", 10),
    ("campaign_negative_phrase", "Campaign Negative Keyword", "negativePhrase", 4),
)


def required_text(value, field):
    if not isinstance(value, str) or not value.strip() or any(ord(char) < 32 for char in value):
        raise ValueError(f"{field}: expected nonblank text without control characters")
    return value.strip()


def choice(value, options, field):
    if value not in options:
        raise ValueError(f"{field}: expected one of {', '.join(options)}")
    return value


def decimal_value(value, field, allow_zero=False):
    if (
        type(value) not in (int, float)
        or not math.isfinite(value)
        or value < 0
        or (value == 0 and not allow_zero)
    ):
        raise ValueError(f"{field}: invalid numeric value {value!r}")
    return value


def named_values(book, name):
    defined = book.defined_names["SponsoredProductsCreate" + name]
    return tuple(
        cell.value
        for sheet, address in defined.destinations
        for row in book[sheet][address]
        for cell in row
        if cell.value is not None
    )


def keyword_key(value):
    return " ".join(value.casefold().split())


def collect_negatives(campaign, campaign_id, group_id, keyword, location):
    entries = []
    seen = set()
    positive = keyword_key(keyword)
    for field, entity, match, word_limit in NEGATIVE_LISTS:
        values = campaign.get(field) if field.startswith("negative_") else campaign.get(field, [])
        if not isinstance(values, list):
            raise ValueError(f"{location}.{field}: expected a list (use [] if reviewed and empty)")
        scope = group_id if entity == "Negative Keyword" else None
        for value in values:
            word = required_text(value, f"{location}.{field}")
            normalized = keyword_key(word)
            if len(word) > 80 or len(normalized.split()) > word_limit:
                raise ValueError(f"{location}.{field}: exceeds {word_limit} words or 80 characters: {word!r}")
            blocks_keyword = positive == normalized
            if match == "negativePhrase":
                if normalized in {"round", "lens"}:
                    raise ValueError(f"{location}.{field}: standalone phrase negative would block relevant searches: {word!r}")
                blocks_keyword = f" {normalized} " in f" {positive} "
            if blocks_keyword:
                raise ValueError(f"{location}.{field}: conflicts with positive keyword: {word!r}")
            identity = (scope, match, normalized)
            if identity in seen:
                raise ValueError(f"{location}.{field}: duplicate negative keyword: {word!r}")
            seen.add(identity)
            entries.append((campaign_id, scope, entity, match, word))
    return entries


def build_rows(plan, book):
    required_text(plan["account"], "account")
    required_text(plan["marketplace"], "marketplace")
    campaigns = plan["campaigns"]
    if not isinstance(campaigns, list) or not campaigns:
        raise ValueError("campaigns: expected at least one reviewed campaign")
    matches = named_values(book, "KeywordMatch_types")
    strategies = named_values(book, "CampaignBidding_strategys")
    placements = named_values(book, "BiddingAdjustmentPlacements")
    for kind in ("NegativeKeyword", "CampaignNegativeKeyword"):
        for match in ("negativeExact", "negativePhrase"):
            choice(match, named_values(book, kind + "Match_types"), "template negative match type")

    rows = []
    expected_negatives = Counter()
    used_names = set()
    for index, campaign in enumerate(campaigns, 1):
        location = f"campaigns[{index}]"
        try:
            name = required_text(campaign["name"], "name")
            group_name = required_text(campaign["ad_group_name"], "ad_group_name")
            sku = required_text(campaign["sku"], "sku")
            portfolio = required_text(campaign["portfolio_id"], "portfolio_id")
            if not (portfolio.isascii() and portfolio.isdecimal()):
                raise ValueError("portfolio_id: expected the official numeric ID as a string")
            keyword = required_text(campaign["keyword"], "keyword")
            if len(keyword) > 80 or len(keyword.split()) > 10:
                raise ValueError(f"keyword: exceeds 10 words or 80 characters: {keyword!r}")
            match = choice(campaign["match_type"], matches, "match_type")
            strategy = choice(campaign["bidding_strategy"], strategies, "bidding_strategy")
            start = date.fromisoformat(campaign["start_date"])
            end = date.fromisoformat(campaign["end_date"]) if campaign.get("end_date") else None
            if end and end < start:
                raise ValueError("end_date is before start_date")
            state = choice(campaign.get("state", "enabled"), ("enabled", "paused"), "state")
            bid = decimal_value(campaign["bid"], "bid")
            budget = decimal_value(campaign["daily_budget"], "daily_budget")
            default_bid = decimal_value(campaign.get("ad_group_default_bid", bid), "ad_group_default_bid")
            if name.casefold() in used_names:
                raise ValueError(f"duplicate campaign name: {name}")
            used_names.add(name.casefold())
            campaign_id, group_id = f"new-sp-{index}", f"new-sp-{index}-group"
            common = {"Product": "Sponsored Products", "Operation": "Create", "Campaign ID": campaign_id}
            group = {"Ad Group ID": group_id, "State": "enabled"}
            rows.append(common | {
                "Entity": "Campaign", "Campaign Name": name, "Portfolio ID": portfolio,
                "Start Date": start.strftime("%Y%m%d"), "End Date": end.strftime("%Y%m%d") if end else None,
                "Targeting Type": "MANUAL", "State": state, "Daily Budget": budget,
                "Bidding Strategy": strategy,
            })
            rows.append(common | group | {
                "Entity": "Ad Group", "Ad Group Name": group_name, "Ad Group Default Bid": default_bid,
            })
            rows.append(common | group | {"Entity": "Product Ad", "SKU": sku})
            rows.append(common | group | {
                "Entity": "Keyword", "Keyword Text": keyword, "Match Type": match, "Bid": bid,
            })
            for placement, percentage in campaign.get("placement_adjustments", {}).items():
                rows.append(common | {
                    "Entity": "Bidding Adjustment", "Placement": choice(placement, placements, "placement"),
                    "Percentage": decimal_value(percentage, "placement percentage", allow_zero=True),
                })

            negatives = collect_negatives(campaign, campaign_id, group_id, keyword, location)
            expected_negatives.update(negatives)
            for _, scope, entity, negative_match, word in negatives:
                rows.append(common | {
                    "Entity": entity, "Ad Group ID": scope, "Keyword Text": word,
                    "Match Type": negative_match, "State": "enabled",
                })
        except (KeyError, ValueError, TypeError, AttributeError) as exc:
            raise ValueError(f"{location}: {exc}") from exc
    return rows, expected_negatives


def verify(path, headers, rows, expected_negatives):
    with path.open("rb") as file:
        book = load_workbook(file, read_only=True)
        try:
            records = book[SHEET].values
            if tuple(next(records)) != headers:
                raise ValueError("saved workbook header differs from the official template")
            actual = list(records)
        finally:
            book.close()
    expected = [tuple(row.get(field) for field in headers) for row in rows]
    if actual != expected:
        raise ValueError("saved workbook rows differ from the reviewed upload plan")
    columns = {field: headers.index(field) for field in FIELDS}
    observed = Counter(
        tuple(row[columns[field]] for field in ("Campaign ID", "Ad Group ID", "Entity", "Match Type", "Keyword Text"))
        for row in actual
        if row[columns["Entity"]] in ("Negative Keyword", "Campaign Negative Keyword")
    )
    if observed != expected_negatives:
        raise ValueError("saved exact/phrase negatives differ in scope, match type, text or count")
    print(json.dumps({
        "campaigns": sum(row["Entity"] == "Campaign" for row in rows),
        "ad_groups": sum(row["Entity"] == "Ad Group" for row in rows),
        "negative_exact_rows": sum(count for key, count in observed.items() if key[3] == "negativeExact"),
        "negative_phrase_rows": sum(count for key, count in observed.items() if key[3] == "negativePhrase"),
    }))


def export(plan_path, output, template):
    if output.suffix.casefold() != ".xlsx" or output.resolve() in (template.resolve(), plan_path.resolve()):
        raise ValueError("--output must be a separate .xlsx file")
    with plan_path.open(encoding="utf-8-sig") as file:
        plan = json.load(file)
    book = load_workbook(template)
    sheet = book[SHEET]
    headers = tuple(cell.value for cell in sheet[1])
    if any(headers.count(field) != 1 for field in FIELDS):
        raise ValueError("template is missing required headers or contains duplicate headers")
    rows, expected_negatives = build_rows(plan, book)
    if len(rows) > 1_048_575:
        raise ValueError("plan exceeds Excel row limit; divide the reviewed plan into separate batches")
    if sheet.max_row > 1:
        sheet.delete_rows(2, sheet.max_row - 1)
    for index, row in enumerate(rows, 2):
        for column, field in enumerate(headers, 1):
            if row.get(field) is not None:
                cell = sheet.cell(index, column, row[field])
                if isinstance(row[field], str):
                    cell.data_type = "s"
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temporary:
        candidate = Path(temporary) / "bulksheet.xlsx"
        book.save(candidate)
        verify(candidate, headers, rows, expected_negatives)
        candidate.replace(output)
    book.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE)
    args = parser.parse_args()
    try:
        export(args.plan, args.output, args.template)
    except (KeyError, ValueError, TypeError, OSError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
