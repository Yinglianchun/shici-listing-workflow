"""Offline regression tests for the seller template and the five-file handoff."""

from collections import Counter
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from openpyxl import load_workbook

import build_amazon_bulksheet as bulk


def campaign(index):
    return {
        "name": f"Example {index}", "ad_group_name": f"Group {index}",
        "portfolio_id": "12345678901234", "sku": "EXAMPLE",
        "keyword": f"example keyword {index}", "match_type": "broad",
        "start_date": "2027-01-01", "daily_budget": 10, "bid": 0.2,
        "bidding_strategy": "Dynamic bids - up and down",
        "audience": {"id": "123456789012345678", "percentage": 10},
        "negative_exact": ["short example"], "negative_phrase": ["blue light"],
    }


class UploadTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.plan = Path(tmp.name) / "plan.json"
        self.folder = Path(tmp.name) / "upload"

    def export(self, campaigns):
        self.plan.write_text(json.dumps({
            "account": "test", "marketplace": "CA", "campaigns": campaigns,
        }), encoding="utf-8")
        bulk.export(self.plan, self.folder, bulk.DEFAULT_TEMPLATE, split=True)
        return sorted(self.folder.glob("*.xlsx"))

    def test_all_children_stay_in_the_same_file(self):
        files = self.export([campaign(i) for i in range(11)])
        self.assertEqual(len(files), 5)
        seen = set()
        for path in files:
            book = load_workbook(path, read_only=True)
            try:
                rows = book[bulk.SHEET].values
                headers = next(rows)
                records = [dict(zip(headers, row)) for row in rows]
                ids = [r["Campaign ID"] for r in records if r["Entity"] == "Campaign"]
                self.assertTrue(ids)
                self.assertTrue(seen.isdisjoint(ids))
                self.assertEqual(Counter(r["Campaign ID"] for r in records), Counter({i: 7 for i in ids}))
                seen.update(ids)
                for row in records:
                    if row["Entity"] == "Bidding Adjustment":
                        self.assertEqual(row["Audience ID"], "123456789012345678")
                        self.assertEqual(row["Shopper Cohort Percentage"], 10)
                        self.assertIsNone(row["Placement"])
                        self.assertIsNone(row["Percentage"])
                    elif row["Entity"] == "Negative Keyword":
                        self.assertEqual(row["Ad Group ID"], row["Campaign ID"] + "-group")
            finally:
                book.close()
        self.assertEqual(len(seen), 11)

    def test_small_plan_has_no_empty_files(self):
        self.assertEqual(len(self.export([campaign(1), campaign(2)])), 2)

    def test_duplicate_across_batches(self):
        data = [campaign(i) for i in range(10)]
        data[-1]["keyword"] = "EXAMPLE   KEYWORD 0"
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.export(data)
        self.assertFalse(self.folder.exists())

    def test_invalid_last_batch_publishes_nothing(self):
        data = [campaign(i) for i in range(5)]
        data[-1]["negative_exact"] = [data[-1]["keyword"]]
        with self.assertRaisesRegex(ValueError, "conflicts"):
            self.export(data)
        self.assertFalse(self.folder.exists())

    def test_size_limit_blocks_publication(self):
        with patch.object(bulk, "MAX_BYTES", 1), self.assertRaisesRegex(ValueError, "smaller than"):
            self.export([campaign(1)])
        self.assertFalse(self.folder.exists())


if __name__ == "__main__":
    unittest.main()
