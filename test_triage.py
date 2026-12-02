import json
import unittest
from pathlib import Path

from triage_intake.cli import run
from triage_intake.normalizers import detect_component, detect_data_loss, from_slack, from_zendesk

DATA = Path(__file__).resolve().parent.parent / "sample-data"


class NormalizerTests(unittest.TestCase):
    def test_component_detection(self):
        self.assertEqual(detect_component("Tab completion hangs"), "completion")
        self.assertEqual(detect_component("SSH remote agent hangs"), "remote")

    def test_data_loss(self):
        self.assertTrue(detect_data_loss("I lost my conversation"))
        self.assertFalse(detect_data_loss("colors look off"))

    def test_slack_title_is_first_sentence(self):
        msg = json.loads((DATA / "slack_messages.json").read_text())[0]
        self.assertTrue(from_slack(msg).title.startswith("Seeing a bunch"))

    def test_zendesk_uses_custom_fields(self):
        t = json.loads((DATA / "zendesk_tickets.json").read_text())[0]
        r = from_zendesk(t)
        self.assertEqual((r.customer_tier, r.platform, r.app_version), ("enterprise", "macOS", "1.4.2"))


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.primaries = run(DATA)

    def test_cross_source_dedupe_reduces_volume(self):
        total = sum(r.report_count for r in self.primaries)
        self.assertEqual(total, 16)
        self.assertLess(len(self.primaries), 16)

    def test_startup_crash_is_p0(self):
        startup = next(r for r in self.primaries if r.component == "startup")
        self.assertEqual(startup.severity, "P0")

    def test_cosmetic_issue_is_p3(self):
        ui = next(r for r in self.primaries if r.component == "diff-ui")
        self.assertEqual(ui.severity, "P3")

    def test_sorted_most_severe_first(self):
        order = [r.severity for r in self.primaries]
        self.assertEqual(order, sorted(order))


if __name__ == "__main__":
    unittest.main()
