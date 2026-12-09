"""Checks the Antigravity plugin layout and the Gemini app pack against their documented rules.
Run: python3 -m unittest discover -s tests"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# Top-level keys the Antigravity plugin schema allows (additionalProperties is false).
AGY_KEYS = {"$schema", "name", "displayName", "version", "description", "logo", "author", "suggestedPrompts",
            "skills", "disabled", "homepage", "repository", "license", "keywords", "extensions"}


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    assert m, f"{path}: no frontmatter"
    return dict(re.findall(r"^([A-Za-z-]+):\s*(.+)$", m.group(1), re.M))


class AntigravityLayout(unittest.TestCase):
    def test_manifest(self):
        m = json.load(open(os.path.join(ROOT, ".antigravity-plugin", "plugin.json")))
        self.assertTrue(KEBAB.match(m["name"]))
        self.assertLessEqual(set(m), AGY_KEYS)
        self.assertLessEqual(len(m.get("suggestedPrompts", [])), 3)
        other = json.load(open(os.path.join(ROOT, ".claude-plugin", "plugin.json")))
        self.assertEqual(m["version"], other["version"])

    def test_skills(self):
        sdir = os.path.join(ROOT, "skills")
        for d in os.listdir(sdir):
            fm = frontmatter(os.path.join(sdir, d, "SKILL.md"))
            self.assertEqual(fm["name"], d)
            self.assertTrue(KEBAB.match(d) and len(d) <= 64)
            self.assertTrue(1 <= len(fm["description"]) <= 1024, d)

    def test_agents(self):
        adir = os.path.join(ROOT, "agents")
        for f in os.listdir(adir):
            fm = frontmatter(os.path.join(adir, f))
            self.assertEqual(fm["name"] + ".md", f)
            self.assertTrue(KEBAB.match(fm["name"]))
            self.assertTrue(fm["description"])

    def test_rules(self):
        self.assertTrue(os.path.exists(os.path.join(ROOT, "rules", "AGENTS.md")))


class GeminiAppPack(unittest.TestCase):
    def test_build(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_gemini_app_pack.py"), "--out", tmp],
                           check=True, capture_output=True)
            names = zipfile.ZipFile(os.path.join(tmp, "writepitch-gemini-app.zip")).namelist()
            self.assertIn("writepitch/SKILL.md", names)
            self.assertIn("writepitch/workflows.md", names)
            wf = open(os.path.join(tmp, "writepitch", "workflows.md"), encoding="utf-8").read()
            for name in ["core", "onboard", "outline", "review", "outreach", "plan", "interview", "profile"]:
                self.assertIn(f"\n## {name}\n", wf)
            fm = frontmatter(os.path.join(tmp, "writepitch", "SKILL.md"))
            self.assertEqual(fm["name"], "writepitch")
            self.assertLessEqual(len(fm["description"]), 1024)

    def test_committed_pack_is_current(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_gemini_app_pack.py"), "--out", tmp],
                           check=True, capture_output=True)
            for f in os.listdir(os.path.join(tmp, "writepitch")):
                fresh = open(os.path.join(tmp, "writepitch", f), encoding="utf-8").read()
                committed = open(os.path.join(ROOT, "dist", "gemini-app", "writepitch", f), encoding="utf-8").read()
                self.assertEqual(fresh, committed, f"dist/gemini-app is stale: rerun scripts/build_gemini_app_pack.py ({f})")


if __name__ == "__main__":
    unittest.main()
