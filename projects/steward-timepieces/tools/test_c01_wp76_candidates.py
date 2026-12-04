"""Regression tests for WP-76 candidate study."""
from copy import deepcopy
import json
from pathlib import Path
import unittest
from c01_wp76_candidates import CandidateStudyError, validate_study

DATA=Path(__file__).resolve().parents[1]/"data"/"c01-wp76-going-train-candidates.json"
class TestWP76Candidates(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.baseline=json.loads(DATA.read_text(encoding="utf-8"))
    def test_baseline_valid(self): self.assertIn("schema_valid",validate_study(self.baseline))
    def test_duplicate_candidate_rejected(self):
        d=deepcopy(self.baseline); d["candidates"].append(deepcopy(d["candidates"][0]))
        with self.assertRaisesRegex(CandidateStudyError,"unique"): validate_study(d)
    def test_unknown_barrel_speed_remains_null(self):
        d=deepcopy(self.baseline); d["kinematic_anchors"][-1]["speed_rpm"]={"numerator":1,"denominator":60}
        with self.assertRaisesRegex(CandidateStudyError,"unresolved"): validate_study(d)
    def test_candidate_cannot_be_selected(self):
        d=deepcopy(self.baseline); d["selection"]["selected_candidate"]="WP76-A"
        with self.assertRaisesRegex(CandidateStudyError,"selection"): validate_study(d)
    def test_comparison_criteria_are_complete(self):
        d=deepcopy(self.baseline); d["comparison_criteria"].pop()
        with self.assertRaisesRegex(CandidateStudyError,"incomplete"): validate_study(d)
    def test_transfer_mesh_count_not_invented(self):
        d=deepcopy(self.baseline); d["candidates"][1]["added_seconds_transfer_meshes"]=1
        with self.assertRaisesRegex(CandidateStudyError,"must remain null"): validate_study(d)
    def test_manufacturing_release_rejected(self):
        d=deepcopy(self.baseline); d["release_flags"]["manufacturing_release"]=True
        with self.assertRaisesRegex(CandidateStudyError,"must remain false"): validate_study(d)

if __name__=="__main__": unittest.main()
