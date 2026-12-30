import tempfile, unittest
from pathlib import Path
from submitkit import check_folder

class TestCheck(unittest.TestCase):
    def run_check(self, names):
        d = tempfile.mkdtemp()
        for n in names: Path(d, n).write_text("x")
        return check_folder(d)
    def test_valid(self):
        r = self.run_check(["PPS_R38_Harsh_RegistrationModule_v01.c"])
        self.assertEqual(r["passed"], 1)
    def test_bad_name_and_v00(self):
        r = self.run_check(["harsh final final.pdf", "PPS_R38_Harsh_Task_v00.c"])
        self.assertEqual(r["failed"], 2)
    def test_unknown_subject(self):
        r = self.run_check(["XYZ_R38_Harsh_Task_v01.c"])
        self.assertEqual(r["failed"], 1)
if __name__ == "__main__": unittest.main()
