#!/usr/bin/env python3
"""Scan a resume or message draft for WritePitch style-rule violations.

Usage:
  python3 style_scan.py <file.md|file.txt|file.pdf|file.docx> [--rules style_rules.md] [--max-line-chars 210]

Reads the banned lists from the "Banned ..." sections of style_rules.md (comma-separated
lines). Without --rules, uses the plugin's template. Exit code 1 when any hit is found.
"""
import argparse
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_RULES = os.path.join(HERE, "..", "templates", "rules", "style_rules.md")


def read_text(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        return subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    if ext == ".docx":
        try:
            import docx  # python-docx
        except ImportError:
            sys.exit("python-docx is needed to read .docx (pip install python-docx)")
        return "\n".join(p.text for p in docx.Document(path).paragraphs)
    with open(path, encoding="utf-8") as f:
        return f.read()


def load_banned(rules_path):
    banned = []
    section = None
    with open(rules_path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("## "):
                section = line[3:].strip().lower()
                continue
            if section and section.startswith("banned") and line.strip() and not line.startswith("#"):
                banned += [w.strip().lower() for w in line.split(",") if w.strip()]
    return banned


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--rules", default=DEFAULT_RULES)
    ap.add_argument("--max-line-chars", type=int, default=210,
                    help="approximate characters in two rendered lines; longer bullets are flagged")
    a = ap.parse_args()

    text = read_text(a.file)
    lines = text.splitlines()
    lower = text.lower()
    hits = 0

    print(f"Style scan: {a.file}\n")

    print("Banned words and phrases:")
    for term in load_banned(a.rules):
        pattern = r"\b" + re.escape(term) + r"\w*" if " " not in term else re.escape(term)
        for m in re.finditer(pattern, lower):
            ln = lower.count("\n", 0, m.start()) + 1
            print(f"  line {ln}: '{term}' -> {lines[ln-1].strip()[:100]}")
            hits += 1

    em = text.count("—")
    print(f"\nEm dashes: {em} (max 1)")
    if em > 1:
        hits += 1

    print("\nBullets over two lines:")
    bullets = [l.strip() for l in lines if re.match(r"^\s*([-*•]|\d+\.)\s+", l)]
    for b in bullets:
        if len(b) > a.max_line_chars:
            print(f"  {len(b)} chars: {b[:90]}...")
            hits += 1

    print("\nOpening verbs (flag if one verb opens over a third of bullets):")
    verbs = {}
    for b in bullets:
        w = re.sub(r"^([-*•]|\d+\.)\s+", "", b).split(" ")[0].lower().strip(",.")
        verbs[w] = verbs.get(w, 0) + 1
    for v, n in sorted(verbs.items(), key=lambda x: -x[1])[:8]:
        flag = "  <-- overused" if bullets and n / len(bullets) > 0.33 and n > 2 else ""
        print(f"  {v}: {n}{flag}")
        if flag:
            hits += 1

    print("\nPlaceholders:")
    for i, l in enumerate(lines, 1):
        if re.search(r"\[[^\]]*\?\]|\(to verify\)|TBD|XX%|\[X", l):
            print(f"  line {i}: {l.strip()[:100]}")
            hits += 1

    print("\nDouble spaces:", sum(1 for l in lines if "  " in l.strip()))
    print(f"\nTotal issues: {hits}")
    sys.exit(1 if hits else 0)


if __name__ == "__main__":
    main()
