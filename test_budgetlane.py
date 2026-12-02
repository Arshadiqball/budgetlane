import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import budgetlane

class BudgetLaneTests(unittest.TestCase):
    def test_interactive_preempts_overnight(self):
        lanes = budgetlane.Lanes()
        lanes.push_overnight("reindex")
        lanes.push_interactive("answer")
        self.assertEqual(lanes.next_job(), ("interactive", "answer"))
        self.assertEqual(lanes.next_job(), ("overnight", "reindex"))

    def test_overnight_runs_when_interactive_is_empty(self):
        lanes = budgetlane.Lanes()
        lanes.push_overnight("reindex")
        self.assertEqual(lanes.next_job(), ("overnight", "reindex"))

    def test_empty_returns_none(self):
        self.assertIsNone(budgetlane.Lanes().next_job())

    def test_blank_job_rejected(self):
        with self.assertRaises(ValueError):
            budgetlane.Lanes().push_interactive(" ")

if __name__ == "__main__":
    unittest.main()
