from datetime import date
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import daily  # noqa: E402
import fetch_arxiv  # noqa: E402

CATALOG = {"schema_version": 1, "as_of": "2026-10-21", "models": []}


def ledger(records=(), start="2026-09-15"):
    records = list(records)
    return {
        "schema_version": 1,
        "source": {"api": daily.API, "search_query": "q", "retrieved_on": "2026-10-21", "snapshot_sha256": daily.snapshot_digest(records)},
        "reviewed_on": "2026-10-21", "min_first_submission_date": start,
        "eligible_row_count": len(records), "source_row_count": len(records), "records": records,
    }


def row(**extra):
    base = {"arxiv_id": "2610.00001", "title": "A paper", "listed_on": "2026-10-01", "paper_url": "https://arxiv.org/abs/2610.00001"}
    base.update(extra)
    return base


class DailyTest(unittest.TestCase):
    def test_reasons(self):
        self.assertEqual(set(daily.REASONS), {"distinct-decision-system", "data-or-evaluation", "component-or-training-method", "outside-scope", "no-distinct-decision-system", "before-jev"})

    def test_min_date(self):
        self.assertEqual(daily.MIN_DATE, date(2026, 9, 15))
        self.assertEqual(daily.validate_daily(ledger(), CATALOG, {}), 0)
        with self.assertRaises(ValueError):
            daily.validate_daily(ledger(start="2025-01-01"), CATALOG, {})

    def test_pending_counted(self):
        self.assertEqual(daily.validate_daily(ledger([row(review_level="title", decision="pending")]), CATALOG, {}), 1)

    def test_before_jev_exclusion(self):
        ok = row(review_level="abstract", decision="excluded", reason="before-jev", first_submitted="2026-09-01")
        self.assertEqual(daily.validate_daily(ledger([ok]), CATALOG, {}), 0)
        late = row(review_level="abstract", decision="excluded", reason="before-jev", first_submitted="2026-09-20")
        with self.assertRaises(ValueError):
            daily.validate_daily(ledger([late]), CATALOG, {})
        old = row(review_level="abstract", decision="excluded", reason="before-2025")
        with self.assertRaises(ValueError):
            daily.validate_daily(ledger([old]), CATALOG, {})

    def test_query(self):
        q = fetch_arxiv.query_for(date(2026, 10, 21))
        for term in ('abs:"Jev"', 'abs:"System One"', 'abs:"typed decision"', 'abs:"decision model"', 'ti:"calibrated decision"', 'abs:"systemone"'):
            self.assertIn(term, q)
        self.assertIn("submittedDate:[202609150000 TO 202610212359]", q)
        self.assertEqual(fetch_arxiv.LEDGER.name, "decision-arxiv-daily.json")


if __name__ == "__main__":
    unittest.main()
