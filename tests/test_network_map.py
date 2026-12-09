"""Run: python3 -m unittest discover -s tests"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import network_map as nm  # noqa: E402

EXAMPLE = os.path.join(ROOT, "examples", "fictional-user")


class NetworkMapTest(unittest.TestCase):
    def test_norm_strips_suffixes(self):
        self.assertEqual(nm.norm("Acme Pay, Inc."), "acme pay")
        self.assertEqual(nm.norm("Example Freight Co."), "example freight")

    def test_categories(self):
        self.assertEqual(nm.category("Technical Recruiter"), "recruiting")
        self.assertEqual(nm.category("Director of Payments Engineering"), "leadership")
        self.assertEqual(nm.category("Engineering Manager Platform"), "management")
        self.assertEqual(nm.category("Staff Software Engineer"), "engineering")

    def test_match_and_block(self):
        t = {"acme pay": "Acme Pay"}
        self.assertEqual(nm.match("Acme Pay Inc", t, {}), ("Acme Pay", "exact"))
        self.assertEqual(nm.match("Acme Pay Europe", t, {}), ("Acme Pay", "partial"))
        self.assertEqual(nm.match("Acme Pay Europe", t, {}, {"acme pay europe"}), (None, None))
        self.assertEqual(nm.match("APX Payments", t, {"apx payments": "Acme Pay"}), ("Acme Pay", "alias"))

    def test_plain_line_targets(self):
        tmp = tempfile.mkdtemp()
        try:
            f = os.path.join(tmp, "t.md")
            open(f, "w").write("# T\nFormat: company | note\n## Seeded\nAcme Pay | fintech | x\nFoo, Bar Labs | health | y\n")
            self.assertEqual(nm.read_first_table_column(f), ["Acme Pay", "Foo", "Bar Labs"])
        finally:
            shutil.rmtree(tmp)

    def test_example_workspace(self):
        tmp = tempfile.mkdtemp()
        try:
            ws = os.path.join(tmp, "ws")
            shutil.copytree(EXAMPLE, ws)
            out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "network_map.py"), ws],
                                 capture_output=True, text=True, check=True).stdout
            self.assertIn("3 with connections", out)
            md = open(os.path.join(ws, "network", "map.md")).read()
            self.assertIn("| Acme Pay | 6.0 | 3 |", md)
            self.assertIn("Fabrikam Bank: 3", md)
            self.assertIn("Example Freight Co.: 2", md)
            self.assertIn("none: ask for a second-degree intro", md)
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
