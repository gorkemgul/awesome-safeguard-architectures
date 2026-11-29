from datetime import date
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import daily  # noqa: E402
import fetch_arxiv  # noqa: E402

CATALOG = {"schema_version": 1, "as_of": "2026-11-29", "models": []}


def ledger(records=(), start="2025-10-29"):
    records = list(records)
    return {
        "schema_version": 1,
        "source": {"api": daily.API, "search_query": "q", "retrieved_on": "2026-11-29", "snapshot_sha256": daily.snapshot_digest(records)},
        "reviewed_on": "2026-11-29", "min_first_submission_date": start,
        "eligible_row_count": len(records), "source_row_count": len(records), "records": records,
    }


def row(**extra):
    base = {"arxiv_id": "2511.00001", "title": "A paper", "listed_on": "2025-11-03", "paper_url": "https://arxiv.org/abs/2511.00001"}
    base.update(extra)
    return base


class DailyTest(unittest.TestCase):
    def test_reasons(self):
        self.assertEqual(set(daily.REASONS), {"distinct-safeguard-system", "data-or-evaluation", "component-or-training-method", "outside-scope", "no-distinct-safeguard-system", "before-threshold"})

    def test_min_date(self):
        self.assertEqual(daily.MIN_DATE, date(2025, 10, 29))
        self.assertEqual(daily.threshold_text(), "October 29, 2025")
        self.assertEqual(daily.validate_daily(ledger(), CATALOG, {}), 0)
        with self.assertRaises(ValueError):
            daily.validate_daily(ledger(start="2023-12-07"), CATALOG, {})

    def test_pending_counted(self):
        self.assertEqual(daily.validate_daily(ledger([row(review_level="title", decision="pending")]), CATALOG, {}), 1)

    def test_before_threshold_exclusion(self):
        ok = row(review_level="abstract", decision="excluded", reason="before-threshold", first_submitted="2025-10-01")
        self.assertEqual(daily.validate_daily(ledger([ok]), CATALOG, {}), 0)
        late = row(review_level="abstract", decision="excluded", reason="before-threshold", first_submitted="2025-11-02")
        with self.assertRaises(ValueError):
            daily.validate_daily(ledger([late]), CATALOG, {})
        old_name = row(review_level="abstract", decision="excluded", reason="before-jev", first_submitted="2025-10-01")
        with self.assertRaises(ValueError):
            daily.validate_daily(ledger([old_name]), CATALOG, {})

    def test_included_needs_safeguard_reason(self):
        bad = row(review_level="abstract", decision="excluded", reason="distinct-safeguard-system")
        with self.assertRaises(ValueError):
            daily.validate_daily(ledger([bad]), CATALOG, {})

    def test_query(self):
        q = fetch_arxiv.query_for(date(2026, 11, 29))
        for term in ('abs:"guard model"', 'abs:"guardrail model"', 'abs:"safety classifier"', 'abs:"policy-following"', 'ti:"Guard"', 'abs:"safeguard model"', 'abs:"moderation model"', 'abs:"safety guard"', 'ti:"guardrail"', 'ti:"safeguard"'):
            self.assertIn(term, q)
        self.assertNotIn("Jev", q)
        self.assertIn("submittedDate:[202510290000 TO 202611292359]", q)
        self.assertEqual(fetch_arxiv.LEDGER.name, "safeguard-arxiv-daily.json")


if __name__ == "__main__":
    unittest.main()
