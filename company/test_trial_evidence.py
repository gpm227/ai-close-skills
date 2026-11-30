"""Keep recorded artifacts tied to the exact task receipts that cite them."""
import hashlib
import json
from pathlib import Path
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class TrialEvidenceTest(unittest.TestCase):
    def test_catalog_evidence_matches_recorded_artifacts(self):
        proof = ROOT / "proof/quality"
        # The original trial predates later additions to the installable catalog.
        cases = {
            "assemble-prospect-list",
            "brief-an-account",
            "build-marketing-one-sheet",
            "build-proof-library",
            "build-sales-deck",
            "build-target-accounts",
            "compare-vendor-proposals",
            "define-brand-positioning",
            "define-brand-voice",
            "define-icp",
            "define-visual-standards",
            "design-workflow-automation",
            "develop-thought-leadership",
            "diagnose-campaign-results",
            "diagnose-workflow-failure",
            "draft-linkedin-outreach",
            "draft-outbound-email",
            "extract-buyer-insights",
            "extract-site-data",
            "improve-skill",
            "period-report",
            "plan-outbound-test",
            "prepare-sales-call",
            "retrieve-brand-assets",
            "review-brand-work",
            "review-crm-duplicates",
            "review-outbound-copy",
            "review-sales-pipeline",
            "select-target-market",
            "standardize-task-instructions",
            "substantiate-offer",
            "triage-sales-replies",
            "write-brand-copy",
            "write-channel-copy-guide",
            "write-conversion-copy",
            "write-linkedin-post",
        }
        for filename in ("requests.json", "acceptance.json"):
            self.assertEqual(set(json.loads((proof / filename).read_text())), cases)
        results = json.loads((proof / "results.json").read_text())
        self.assertEqual(sorted(r["skill"] for r in results), sorted(cases))
        with ZipFile(proof / "worked-trials.zip") as outputs:
            for record in results:
                with self.subTest(skill=record["skill"]):
                    actual = outputs.read(record["output_file"])
                    self.assertEqual(hashlib.sha256(actual).hexdigest(), record["output_sha256"])
                    self.assertIn(record["output_evidence"], actual.decode())
