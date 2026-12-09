import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quality_rules import Detection, evaluate_detections


class QualityRulesTest(unittest.TestCase):
    def test_expected_detection_is_ok(self):
        report = evaluate_detections([Detection("grain", 0.9, (0, 0, 10, 10))])
        self.assertEqual(report["decision"], "OK")

    def test_forbidden_detection_requires_review(self):
        report = evaluate_detections([
            Detection("grain", 0.9, (0, 0, 10, 10)),
            Detection("defect", 0.8, (20, 20, 30, 30)),
        ])
        self.assertEqual(report["decision"], "À VÉRIFIER")
        self.assertTrue(report["raisons"])

    def test_low_confidence_is_ignored(self):
        report = evaluate_detections([Detection("grain", 0.2, (0, 0, 10, 10))])
        self.assertEqual(report["decision"], "À VÉRIFIER")
        self.assertEqual(report["detections_retenues"], 0)


if __name__ == "__main__":
    unittest.main()
