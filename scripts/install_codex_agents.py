#!/usr/bin/env python3
"""Install WritePitch's reviewer agents as Codex custom agents (optional).

Codex plugins do not ship agents, so this copies each file in agents/ to a Codex
custom-agent TOML file. Run once after installing the plugin:

  python3 install_codex_agents.py            # user-wide: ~/.codex/agents/
  python3 install_codex_agents.py --project  # this project only: ./.codex/agents/
"""
import argparse
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
AGENTS = os.path.join(HERE, "..", "agents")


def parse(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise SystemExit(f"{path}: no frontmatter")
    meta = dict(re.findall(r"^(\w[\w-]*):\s*(.*)$", m.group(1), re.M))
    return meta["name"], meta["description"], m.group(2).strip()


def toml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", action="store_true", help="install into ./.codex/agents instead of ~/.codex/agents")
    a = ap.parse_args()
    out = os.path.join(os.getcwd(), ".codex", "agents") if a.project else os.path.expanduser("~/.codex/agents")
    os.makedirs(out, exist_ok=True)
    for path in sorted(glob.glob(os.path.join(AGENTS, "*.md"))):
        name, desc, body = parse(path)
        if "'''" in body:
            raise SystemExit(f"{path}: body contains ''' which TOML literal strings cannot hold")
        dest = os.path.join(out, name + ".toml")
        with open(dest, "w", encoding="utf-8") as f:
            f.write(f"name = {toml_str(name)}\n")
            f.write(f"description = {toml_str(desc)}\n")
            f.write("developer_instructions = '''\n" + body + "\n'''\n")
        print("Wrote", dest)


if __name__ == "__main__":
    main()
