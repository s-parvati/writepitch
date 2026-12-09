#!/usr/bin/env python3
"""Build the Gemini app edition of WritePitch: one skill folder plus a zip, from the repo's own files.

Usage:
  python3 scripts/build_gemini_app_pack.py [--out dist/gemini-app]

Writes:
  <out>/writepitch/SKILL.md                      (from gemini-app/SKILL.md)
  <out>/writepitch/workflows.md                  (every skills/writepitch-*/SKILL.md, frontmatter removed)
  <out>/writepitch/reviewers.md                  (every agents/*.md)
  <out>/writepitch/templates.md                  (every file under templates/, by path)
  <out>/writepitch/references-<name>.md          (skills/writepitch/references/*.md)
  <out>/writepitch-gemini-app.zip

Paths such as WRITEPITCH_ROOT/skills/writepitch/references/personas.md are rewritten to the file
names above, so the text reads correctly inside the Gemini app. Run it after changing any skill.
"""
import argparse
import os
import re
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["onboard", "facts", "jd", "outline", "build", "review", "scout", "outreach",
         "track", "plan", "interview", "profile", "explain"]
LIMIT_BYTES = 100 * 1024 * 1024  # Gemini app skill file limit (all files together)


def strip_frontmatter(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def frontmatter_field(text, field):
    m = re.search(rf"^{field}:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def rewrite(text):
    text = re.sub(r"`?WRITEPITCH_ROOT/skills/writepitch/references/([a-z_]+)\.md`?", r"`references-\1.md`", text)
    text = re.sub(r"`?WRITEPITCH_ROOT/skills/writepitch/SKILL\.md`?", "the WritePitch skill's rules", text)
    text = re.sub(r"`?WRITEPITCH_ROOT/templates/_job/([A-Za-z_]+\.md)`?", r"the `_job/\1` section of `templates.md`", text)
    text = re.sub(r"`?WRITEPITCH_ROOT/templates/?`?", "`templates.md`", text)
    text = re.sub(r"`?WRITEPITCH_ROOT/agents/?`?", "`reviewers.md`", text)
    text = re.sub(r"`?python3 WRITEPITCH_ROOT/scripts/([a-z_]+)\.py[^`\n]*`?",
                  r"the \1 script (in this app, do the manual equivalent described in the skill)", text)
    text = re.sub(r"`?WRITEPITCH_ROOT/scripts/([a-z_]+)\.py`?", r"the \1 script (manual equivalent in this app)", text)
    text = re.sub(r"^`WRITEPITCH_ROOT` means.*\n\n?", "", text, flags=re.M)
    text = re.sub(r"^Read the WritePitch skill's rules first\.?.*\n\n?", "", text, flags=re.M)
    return text.replace("WRITEPITCH_ROOT", "the WritePitch skill")


def build(out):
    pack = os.path.join(out, "writepitch")
    if os.path.exists(pack):
        shutil.rmtree(pack)
    os.makedirs(pack)

    shutil.copy(os.path.join(ROOT, "gemini-app", "SKILL.md"), os.path.join(pack, "SKILL.md"))

    parts = ["# WritePitch workflows\n\nOne section per task. Run the section the user asks for. The first section is the shared core: the layers, the workspace map and the rules every workflow follows.\n"]
    core = strip_frontmatter(open(os.path.join(ROOT, "skills", "writepitch", "SKILL.md"), encoding="utf-8").read())
    core = core.split("## Which skill to run")[0]
    core = re.sub(r"^# .*\n", "", core, flags=re.M)
    core = re.sub(r"^(#{1,5}) ", lambda m: "#" * min(6, len(m.group(1)) + 1) + " ", rewrite(core), flags=re.M)
    parts.append("## core\n\n" + core.strip() + "\n")
    for name in ORDER:
        path = os.path.join(ROOT, "skills", f"writepitch-{name}", "SKILL.md")
        raw = open(path, encoding="utf-8").read()
        body = rewrite(strip_frontmatter(raw))
        body = re.sub(r"^(#{1,5}) ", lambda m: "#" * min(6, len(m.group(1)) + 1) + " ", body, flags=re.M)
        parts.append(f"## {name}\n\n_When to use: {frontmatter_field(raw, 'description')}_\n\n{body.strip()}\n")
    open(os.path.join(pack, "workflows.md"), "w", encoding="utf-8").write("\n\n".join(parts) + "\n")

    parts = ["# WritePitch reviewers\n\nOne section per reviewer. Each review pass uses only its own section, its persona card and its listed inputs.\n"]
    for f in sorted(os.listdir(os.path.join(ROOT, "agents"))):
        if f.endswith(".md"):
            raw = open(os.path.join(ROOT, "agents", f), encoding="utf-8").read()
            body = re.sub(r"^(#{1,5}) ", lambda m: "#" * min(6, len(m.group(1)) + 1) + " ", rewrite(strip_frontmatter(raw)), flags=re.M)
            parts.append(f"## {frontmatter_field(raw, 'name')}\n\n_{frontmatter_field(raw, 'description')}_\n\n{body.strip()}\n")
    open(os.path.join(pack, "reviewers.md"), "w", encoding="utf-8").write("\n\n".join(parts) + "\n")

    parts = ["# WritePitch workspace templates\n\nThe starting content of every workspace file, by path. Files under `_job/` are copied once per job into `jobs/<company>-<role>/`.\n"]
    tdir = os.path.join(ROOT, "templates")
    for dirpath, _, files in sorted(os.walk(tdir)):
        for f in sorted(files):
            rel = os.path.relpath(os.path.join(dirpath, f), tdir)
            body = open(os.path.join(dirpath, f), encoding="utf-8").read().rstrip()
            parts.append(f"## File: {rel}\n\n````markdown\n{body}\n````\n")
    open(os.path.join(pack, "templates.md"), "w", encoding="utf-8").write("\n".join(parts))

    rdir = os.path.join(ROOT, "skills", "writepitch", "references")
    for f in sorted(os.listdir(rdir)):
        if f.endswith(".md"):
            text = rewrite(open(os.path.join(rdir, f), encoding="utf-8").read())
            open(os.path.join(pack, f"references-{f}"), "w", encoding="utf-8").write(text)

    total = sum(os.path.getsize(os.path.join(pack, f)) for f in os.listdir(pack))
    if total > LIMIT_BYTES:
        raise SystemExit(f"pack is {total} bytes, over the Gemini app limit")
    leftovers = [f for f in os.listdir(pack) if "WRITEPITCH_ROOT" in open(os.path.join(pack, f), encoding="utf-8").read()]
    if leftovers:
        raise SystemExit(f"unrewritten WRITEPITCH_ROOT in {leftovers}")

    zpath = os.path.join(out, "writepitch-gemini-app.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(os.listdir(pack)):
            info = zipfile.ZipInfo(f"writepitch/{f}", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, open(os.path.join(pack, f), "rb").read())
    print(f"Built {pack} ({len(os.listdir(pack))} files, {total // 1024} KB) and {zpath}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=os.path.join(ROOT, "dist", "gemini-app"))
    build(ap.parse_args().out)


if __name__ == "__main__":
    main()
