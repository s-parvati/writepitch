"""Run: python3 -m unittest discover -s tests"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import recruiter_search as rs  # noqa: E402

EXAMPLE = os.path.join(ROOT, "examples", "fictional-user")


class RecruiterSearchTest(unittest.TestCase):
    def test_word_boundaries(self):
        self.assertTrue(rs.has("Go, PostgreSQL", "go"))
        self.assertFalse(rs.has("Google Cloud", "go"))
        self.assertTrue(rs.has("C++ and Node.js", "c++"))

    def test_status_levels(self):
        secs = {"headline": "Senior Software Engineer | Go", "skills": "Go", "about": "Kafka work",
                "location": "Denver"}
        s = {"name": "x", "title": ["senior software engineer"], "must": [["go"]], "nice": [], "location": ["denver"]}
        self.assertEqual(rs.evaluate(secs, s)["status"], "FOUND")
        s["must"].append(["kafka"])
        self.assertEqual(rs.evaluate(secs, s)["status"], "WEAK")
        s["must"].append(["rust"])
        self.assertEqual(rs.evaluate(secs, s)["status"], "MISSED")

    def test_example_workspace(self):
        tmp = tempfile.mkdtemp()
        try:
            ws = os.path.join(tmp, "ws")
            shutil.copytree(EXAMPLE, ws)
            out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "recruiter_search.py"), ws],
                                 capture_output=True, text=True, check=True).stdout
            self.assertIn("0 found, 1 weak, 2 missed", out)
            md = open(os.path.join(ws, "profile", "recruiter_search_report.md")).read()
            fixes = md.split("## Fixes")[1].split("## Titles")[0]
            self.assertIn("**kafka**", fixes)
            self.assertNotIn("pci dss", fixes)      # NOT BACKED is never suggested
            self.assertNotIn("ledger", fixes)       # not in the bank: check facts first
            self.assertIn("- pci dss", md.split("## Not backed")[1])
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
