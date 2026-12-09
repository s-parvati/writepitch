#!/usr/bin/env python3
"""Test whether a public profile would come up in the searches a recruiter would run. Runs locally.

Usage:
  python3 recruiter_search.py <workspace> [--profile profile/public_profile.md]
                              [--searches profile/recruiter_searches.md]
                              [--keywords profile/keyword_bank.md] [--out profile/recruiter_search_report.md]

profile/public_profile.md   The profile text, pasted by the user, under these headings:
                            ## Headline, ## Current title, ## Location, ## About, ## Experience, ## Skills
                            (## Open to work is optional: the titles and locations set there).
profile/recruiter_searches.md
                            One "### <name>" block per search, with lines:
                              - title: alt one | alt two          (any one of these titles)
                              - must: term | variant ; term two   (every ;-group must match, any |-variant)
                              - nice: term ; term                 (optional, improves rank)
                              - location: city | remote           (optional)
profile/keyword_bank.md     Only keywords listed there as backed are suggested as fixes; NOT BACKED ones are listed as gaps.

Result per search:
  FOUND   title in the headline, current title or open-to-work titles; every must term present; location matches.
  WEAK    every must term present somewhere, but the title or a must term is only in the About or
          Experience text, or the location does not match. Many recruiter tools rank these lower.
  MISSED  the title or a must term is missing entirely.

This approximates how recruiter search tools weigh fields. It is not any vendor's ranking algorithm.
"""
import argparse
import os
import re
import sys

STRONG = ("headline", "current title", "open to work", "skills")
WEAK = ("about", "experience")


def read_sections(path):
    secs, cur = {}, None
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^##\s+(.+?)\s*$", line)
            if m:
                cur = m.group(1).strip().lower()
                secs[cur] = ""
            elif cur:
                secs[cur] += line
    return secs


def read_searches(path):
    out, cur = [], None
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^###\s+(.+?)\s*$", line)
            if m:
                cur = {"name": m.group(1), "title": [], "must": [], "nice": [], "location": []}
                out.append(cur)
                continue
            m = re.match(r"^\s*[-*]\s*(title|must|nice|location)\s*:\s*(.*)$", line, re.I)
            if m and cur is not None:
                key, val = m.group(1).lower(), m.group(2)
                groups = [[v.strip() for v in g.split("|") if v.strip()] for g in val.split(";")]
                groups = [g for g in groups if g]
                if key in ("title", "location"):
                    cur[key] = [v for g in groups for v in g]
                else:
                    cur[key] = groups
    return [s for s in out if s["title"] or s["must"]]


def read_bank(path):
    """Return (backed, not_backed) sets of lower-case keywords from the keyword bank table."""
    backed, nb = set(), set()
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) < 3 or set("".join(cells)) <= set("-: ") or cells[1].lower() == "keyword":
                    continue
                (nb if "not backed" in cells[-1].lower() else backed).add(cells[1].lower())
    return backed, nb


def has(text, term):
    pat = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
    return re.search(pat, text.lower()) is not None


def where(secs, alts, fields):
    found = []
    for f in fields:
        if any(has(secs.get(f, ""), a) for a in alts):
            found.append(f)
    return found


def evaluate(secs, s):
    res = {"name": s["name"], "rows": [], "status": "FOUND"}

    def downgrade(to):
        order = {"FOUND": 0, "WEAK": 1, "MISSED": 2}
        if order[to] > order[res["status"]]:
            res["status"] = to

    if s["title"]:
        strong = where(secs, s["title"], ("headline", "current title", "open to work"))
        weak = where(secs, s["title"], WEAK)
        state = "strong" if strong else "weak" if weak else "missing"
        res["rows"].append(("title", " | ".join(s["title"]), state, strong or weak))
        downgrade({"strong": "FOUND", "weak": "WEAK", "missing": "MISSED"}[state])
    for g in s["must"]:
        strong, weak = where(secs, g, STRONG), where(secs, g, WEAK)
        state = "strong" if strong else "weak" if weak else "missing"
        res["rows"].append(("must", " | ".join(g), state, strong or weak))
        downgrade({"strong": "FOUND", "weak": "WEAK", "missing": "MISSED"}[state])
    for g in s["nice"]:
        found = where(secs, g, STRONG + WEAK)
        res["rows"].append(("nice", " | ".join(g), "present" if found else "missing", found))
    if s["location"]:
        found = where(secs, s["location"], ("location", "open to work", "headline"))
        res["rows"].append(("location", " | ".join(s["location"]), "strong" if found else "missing", found))
        if not found:
            downgrade("WEAK")
    return res


def fixes(results, backed, not_backed):
    """Suggest where to add each weak or missing term, using only keywords the bank marks as backed."""
    add, titles, unknown, gaps = {}, set(), set(), set()
    for r in results:
        for kind, term, state, _ in r["rows"]:
            if kind == "location" or state in ("strong", "present"):
                continue
            alts = term.split(" | ")
            if kind == "title":
                titles.add(alts[0])
                continue
            pick = next((a for a in alts if a.lower() in backed), None)
            if pick is None:
                (gaps if all(a.lower() in not_backed for a in alts) else unknown).add(alts[0])
                continue
            if kind == "must":
                place = "Skills and the headline" if state == "missing" else "Skills (now only in About or Experience)"
            else:
                place = "Skills or a role bullet"
            prev = add.get(pick)
            if prev is None or prev.startswith("Skills (") or prev.startswith("Skills or"):
                add[pick] = place if prev is None or place == "Skills and the headline" else prev
    return add, titles, unknown, gaps


def to_markdown(results, add, titles, unknown, gaps):
    L = ["# Recruiter search test", "",
         "How your profile fares in the searches a recruiter would likely run for your target roles. "
         "An approximation of how recruiter tools weigh fields, not any vendor's ranking.", "",
         "| Search | Result | Weak or missing |", "|---|---|---|"]
    for r in results:
        miss = [f"{t.replace(' | ', ' / ')} ({s})" for k, t, s, _ in r["rows"] if s in ("weak", "missing") and k != "nice"]
        L.append(f"| {r['name']} | {r['status']} | {'; '.join(miss) or 'none'} |")
    L += ["", "## Detail", ""]
    for r in results:
        L.append(f"### {r['name']}: {r['status']}")
        for k, t, s, w in r["rows"]:
            L.append(f"- {k}: {t}: {s}" + (f" (in {', '.join(w)})" if w else ""))
        L.append("")
    if add:
        L += ["## Fixes (backed by your keyword bank)", ""]
        L += [f"- **{t}**: put it in {place}" for t, place in sorted(add.items())]
        L.append("")
    if titles:
        L += ["## Titles", "",
              "Add target titles you have not held to your open-to-work titles, where only recruiters see them. "
              "Put a title in the headline only if you have held it or it describes your current work.", ""]
        L += [f"- {t}" for t in sorted(titles)]
        L.append("")
    if unknown:
        L += ["## Not in your keyword bank yet", "",
              "Check your facts. If one backs the term, add it to `profile/keyword_bank.md` as backed and rerun.", ""]
        L += [f"- {t}" for t in sorted(unknown)]
        L.append("")
    if gaps:
        L += ["## Not backed by your facts (do not add)", "",
              "Recruiters search for these, but your facts do not support them. They belong in `facts/gaps.md`.", ""]
        L += [f"- {g}" for g in sorted(gaps)]
        L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("workspace")
    ap.add_argument("--profile", default="profile/public_profile.md")
    ap.add_argument("--searches", default="profile/recruiter_searches.md")
    ap.add_argument("--keywords", default="profile/keyword_bank.md")
    ap.add_argument("--out", default="profile/recruiter_search_report.md")
    a = ap.parse_args()
    p = lambda rel: rel if os.path.isabs(rel) else os.path.join(a.workspace, rel)
    for need in (a.profile, a.searches):
        if not os.path.exists(p(need)):
            sys.exit(f"missing {p(need)}")
    secs = read_sections(p(a.profile))
    searches = read_searches(p(a.searches))
    if not searches:
        sys.exit("no searches found; see the format at the top of this script")
    results = [evaluate(secs, s) for s in searches]
    backed, nb = read_bank(p(a.keywords))
    add, titles, unknown, gaps = fixes(results, backed, nb)
    with open(p(a.out), "w", encoding="utf-8") as f:
        f.write(to_markdown(results, add, titles, unknown, gaps) + "\n")
    counts = {k: sum(1 for r in results if r["status"] == k) for k in ("FOUND", "WEAK", "MISSED")}
    print(f"Wrote {p(a.out)}: {counts['FOUND']} found, {counts['WEAK']} weak, {counts['MISSED']} missed "
          f"out of {len(results)} searches.")


if __name__ == "__main__":
    main()
