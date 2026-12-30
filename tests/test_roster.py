"""Unit tests for SubmitKit roster (roll number -> name) validation."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import submitkit


class RosterValidationTest(unittest.TestCase):
    def _make_folder(self, tmp, files, config=None):
        folder = Path(tmp)
        if config is not None:
            (folder / "submitkit.json").write_text(json.dumps(config), encoding="utf-8")
        for name, content in files.items():
            (folder / name).write_text(content, encoding="utf-8")
        return folder

    def test_matching_roster_passes_with_plain_and_r_prefixed_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._make_folder(
                tmp,
                {
                    "PPS_R38_Harsh_Registration_v01.c": "int main() {}\n",
                    "MAT_R41_Ananya_Vectors_v01.pdf": "data\n",
                },
                {"roster": {"38": "Harsh", "R41": "Ananya"}},
            )
            report = submitkit.check_folder(folder)
            self.assertEqual(report["passed"], 2)
            self.assertEqual(report["failed"], 0)
            self.assertEqual(submitkit.main(["check", str(folder)]), 0)

    def test_wrong_name_for_roll_number_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._make_folder(
                tmp,
                {"PPS_R38_Wrongname_Registration_v01.c": "int main() {}\n"},
                {"roster": {"38": "Harsh"}},
            )
            report = submitkit.check_folder(folder)
            self.assertEqual(report["failed"], 1)
            errs = report["files"][0]["errors"]
            self.assertTrue(any("Name mismatch for R38: expected Harsh, got Wrongname" in e for e in errs), errs)
            self.assertEqual(submitkit.main(["check", str(folder)]), 1)

    def test_roll_number_not_in_roster_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._make_folder(
                tmp,
                {"PPS_R99_Ghost_Registration_v01.c": "int main() {}\n"},
                {"roster": {"38": "Harsh"}},
            )
            report = submitkit.check_folder(folder)
            self.assertEqual(report["failed"], 1)
            errs = report["files"][0]["errors"]
            self.assertTrue(any("Unknown roll number: R99" in e for e in errs), errs)

    def test_case_insensitive_name_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._make_folder(
                tmp,
                {"PPS_R38_Harsh_Registration_v01.c": "int main() {}\n"},
                {"roster": {"38": "harsh"}},
            )
            report = submitkit.check_folder(folder)
            self.assertEqual(report["passed"], 1)
            self.assertEqual(report["failed"], 0)

    def test_empty_roster_keeps_default_behavior(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self._make_folder(
                tmp,
                {"PPS_R99_Anyone_Registration_v01.c": "int main() {}\n"},
                {"roster": {}},
            )
            report = submitkit.check_folder(folder)
            self.assertEqual(report["passed"], 1)
            self.assertEqual(report["failed"], 0)


if __name__ == "__main__":
    unittest.main()
