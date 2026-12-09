#!/usr/bin/env python3
"""Map the user's own connections onto their target companies. Runs locally; reads and writes only workspace files.

Usage:
  python3 network_map.py <workspace> [--connections network/connections.csv]
                         [--targets scout/target_companies.md ...] [--facts facts/experience_facts.md]
                         [--aliases network/company_aliases.md] [--function engineering]
                         [--out network/map.md] [--json]

Inputs
  connections.csv   The user's own export (for example LinkedIn: Settings > Data privacy >
                    Get a copy of your data > Connections). Any notes above the header row are skipped.
                    Needed columns: First Name, Last Name, Company, Position. Optional: URL, Connected On.
  target_companies  The "Company" column of the first table in scout/target_companies.md.
  experience_facts  Role headings "## Employer, Title (dates)" give past employers.
  company_aliases   Optional lines "Canonical name: alias one; alias two" for renames and acquisitions,
                    and "not: name one; name two" for company names that must never match a target.

Output
  network/map.md: a heat table per target company, the best people to reconnect with, people at
  your past employers, and companies where you know many people but which are not on your target list.

Nothing is sent anywhere. The script makes no network calls.
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime

SUFFIXES = {
    "inc", "incorporated", "llc", "ltd", "limited", "corp", "corporation", "co", "company", "plc",
    "gmbh", "ag", "sa", "bv", "pvt", "private", "lp", "llp", "holdings", "group", "the",
}

CATEGORIES = [
    ("recruiting", r"recruit|talent|sourc(er|ing)|people partner|hr business|human resources|staffing"),
    ("leadership", r"\b(vp|svp|evp|avp)\b|vice president|head of|\bdirector\b|chief|\bc[tei]o\b|founder|general manager|\bgm\b|managing partner"),
    ("management", r"manager|\blead\b|team lead|supervisor"),
    ("engineering", r"engineer|developer|architect|\bsre\b|devops|programmer|scientist|\bml\b|machine learning|data|platform|software|firmware|security|qa\b|test"),
    ("product", r"product|design|ux|ui\b|research"),
]

FUNCTION_WORDS = {
    "engineering": r"engineer|software|platform|infrastructure|technology|technical|developer|architect|devops|sre|data|ml|ai|cto",
    "product": r"product|cpo",
    "data": r"data|analytics|ml|ai|machine learning",
    "design": r"design|ux|creative",
}


def norm(name):
    s = (name or "").lower().replace("&", " and ")
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    toks = [t for t in s.split() if t not in SUFFIXES]
    return " ".join(toks)


def read_connections(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        lines = f.read().splitlines()
    start = next((i for i, l in enumerate(lines) if "first name" in l.lower() and "company" in l.lower()), None)
    if start is None:
        sys.exit(f"{path}: no header row with 'First Name' and 'Company' found")
    rows = []
    for r in csv.DictReader(lines[start:]):
        r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items()}
        name = f"{r.get('first name', '')} {r.get('last name', '')}".strip()
        if not name and not r.get("company"):
            continue
        rows.append({
            "name": name or "(name hidden)",
            "company": r.get("company", ""),
            "position": r.get("position", ""),
            "url": r.get("url", ""),
            "connected_on": r.get("connected on", ""),
        })
    return rows


def read_first_table_column(path, column="company"):
    """Company names from the first markdown table with a Company column. If the file has no such
    table, fall back to plain lines of the form "Company | note | ..." (a first cell holding
    "A, B, C" counts as three companies)."""
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        lines = [l.rstrip("\n") for l in f]
    out, header = [], None
    for line in lines:
        t = line.strip()
        if not t.startswith("|"):
            if header is not None and out:
                break
            continue
        cells = [c.strip() for c in t.strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
            if column not in header:
                header = None
            continue
        if set(t.replace("|", "").strip()) <= set("-: "):
            continue
        i = header.index(column)
        v = cells[i] if i < len(cells) else ""
        if v and not v.lower().startswith(("example", "<")):
            out.append(v)
    if out:
        return out
    for line in lines:
        t = line.strip().lstrip("-* ")
        if "|" not in t or t.startswith(("#", "|")) or t.lower().startswith("format"):
            continue
        first = t.split("|", 1)[0].strip()
        for name in first.split(","):
            name = re.sub(r"\s*\(.*?\)\s*", " ", name).strip()
            if name and len(name) < 60:
                out.append(name)
    return list(dict.fromkeys(out))


def read_past_employers(path):
    if not os.path.exists(path):
        return []
    out = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^##\s+(?:\d+\.\s*)?(.+?),\s+.+\(", line)
            if m and m.group(1).lower() not in ("contact", "education"):
                out.append(m.group(1).strip())
    return list(dict.fromkeys(out))


def read_aliases(path):
    aliases = {}
    blocked = set()
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip().lstrip("-* ")
                if ":" in line and not line.startswith("#"):
                    canon, rest = line.split(":", 1)
                    if canon.strip().lower() == "not":
                        blocked.update(norm(a) for a in rest.split(";") if norm(a))
                        continue
                    for a in [canon] + rest.split(";"):
                        if norm(a):
                            aliases[norm(a)] = canon.strip()
    return aliases, blocked


def category(position):
    p = position.lower()
    for name, pat in CATEGORIES:
        if re.search(pat, p):
            return name
    return "other"


def in_function(position, function):
    pat = FUNCTION_WORDS.get(function)
    return bool(pat and re.search(pat, position.lower()))


def match(company, targets_norm, aliases, blocked=frozenset()):
    """Return (canonical target, 'exact' | 'alias' | 'partial') or (None, None)."""
    n = norm(company)
    if not n or n in blocked:
        return None, None
    if n in targets_norm:
        return targets_norm[n], "exact"
    if n in aliases and norm(aliases[n]) in targets_norm:
        return targets_norm[norm(aliases[n])], "alias"
    for tn, canon in targets_norm.items():
        if len(tn) >= 4 and (n.startswith(tn + " ") or tn.startswith(n + " ")):
            return canon, "partial"
    return None, None


def heat(people, function):
    cats = Counter(p["category"] for p in people)
    leaders_in_fn = sum(1 for p in people if p["category"] == "leadership" and in_function(p["position"], function))
    score = (
        min(3, 3 * leaders_in_fn)
        + min(2, 2 * cats["recruiting"])
        + min(3, cats["engineering"] + cats["management"])
        + min(1, cats["leadership"] - leaders_in_fn)
        + min(1, 0.5 * (cats["product"] + cats["other"]))
    )
    return round(min(10, score), 1)


RANK = {"leadership": 0, "management": 1, "recruiting": 2, "engineering": 3, "product": 4, "other": 5}


def best_people(people, function, n=3):
    def key(p):
        return (0 if in_function(p["position"], function) else 1, RANK[p["category"]], p["name"])
    return sorted(people, key=key)[:n]


def why(p, function):
    c = p["category"]
    if c == "leadership":
        return "could be the hiring manager or know who is" if in_function(p["position"], function) else "senior; can point you to the right leader"
    if c == "management":
        return "likely on or near a hiring team"
    if c == "recruiting":
        return "recruiting: can say what is open and route a referral"
    if c == "engineering":
        return "can describe the team and refer you"
    return "can introduce you inside the company"


def months_since(d):
    for fmt in ("%d %b %Y", "%Y-%m-%d", "%m/%d/%Y", "%d-%b-%y"):
        try:
            t = datetime.strptime(d, fmt).date()
            return (date.today().year - t.year) * 12 + date.today().month - t.month
        except ValueError:
            continue
    return None


def build(args):
    ws = args.workspace
    p = lambda rel: rel if os.path.isabs(rel) else os.path.join(ws, rel)
    conns = read_connections(p(args.connections))
    targets = []
    for t in args.targets or ["scout/target_companies.md"]:
        targets += read_first_table_column(p(t))
    targets = list(dict.fromkeys(targets))
    past = read_past_employers(p(args.facts))
    if args.past:
        past += [x.strip() for x in args.past.split(";") if x.strip()]
    aliases, blocked = read_aliases(p(args.aliases))

    targets_norm = {norm(t): t for t in targets if norm(t)}
    past_norm = {norm(t): t for t in past if norm(t)}

    by_target, by_past, partials = defaultdict(list), defaultdict(list), []
    other = Counter()
    for c in conns:
        c["category"] = category(c["position"])
        t, how = match(c["company"], targets_norm, aliases, blocked)
        if t:
            c["match"] = how
            by_target[t].append(c)
            if how == "partial":
                partials.append((c["company"], t))
            continue
        pe, _ = match(c["company"], past_norm, aliases, blocked)
        if pe:
            by_past[pe].append(c)
            continue
        if norm(c["company"]):
            other[c["company"]] += 1

    rows = []
    for t in targets:
        people = by_target.get(t, [])
        cats = Counter(x["category"] for x in people)
        rows.append({
            "company": t,
            "heat": heat(people, args.function) if people else 0,
            "count": len(people),
            "leadership": cats["leadership"],
            "management": cats["management"],
            "recruiting": cats["recruiting"],
            "engineering": cats["engineering"],
            "best": [dict(name=x["name"], position=x["position"], category=x["category"], url=x["url"],
                          connected_on=x["connected_on"], why=why(x, args.function),
                          match=x.get("match")) for x in best_people(people, args.function)],
        })
    rows.sort(key=lambda r: (-r["heat"], -r["count"], r["company"]))
    suggest = [(co, n) for co, n in other.most_common(15) if n >= 3]
    return {
        "generated": date.today().isoformat(),
        "connections": len(conns),
        "targets": rows,
        "past_employers": {k: len(v) for k, v in by_past.items()},
        "partial_matches": sorted(set(partials)),
        "not_on_target_list": suggest,
    }


def to_markdown(m, function):
    L = [f"# Network map ({m['generated']})", "",
         f"Built locally from your connections export ({m['connections']} connections) against "
         f"`scout/target_companies.md`. Function used for ranking: {function}. Rerun after you update the export or the target list.", "",
         "Heat (0 to 10): a leader in your function there counts most, then a recruiter, then engineers and managers.", "",
         "| Company | Heat | People | Leaders | Managers | Recruiting | Engineering | Best first contact |",
         "|---|---|---|---|---|---|---|---|"]
    for r in m["targets"]:
        first = f"{r['best'][0]['name']} ({r['best'][0]['position']})" if r["best"] else "none: ask for a second-degree intro"
        L.append(f"| {r['company']} | {r['heat']} | {r['count']} | {r['leadership']} | {r['management']} | {r['recruiting']} | {r['engineering']} | {first} |")
    L += ["", "## Who to reconnect with, by company", ""]
    for r in m["targets"]:
        if not r["best"]:
            continue
        L.append(f"### {r['company']} (heat {r['heat']})")
        for b in r["best"]:
            age = months_since(b["connected_on"])
            age_s = f", connected {age} months ago" if age is not None else ""
            flag = " [check: partial company-name match]" if b["match"] == "partial" else ""
            L.append(f"- **{b['name']}**, {b['position']}: {b['why']}{age_s}{flag}")
        L.append("")
    cold = [r["company"] for r in m["targets"] if not r["count"]]
    if cold:
        L += ["## No direct connections", "",
              "Ask who you know that knows someone there, or look at second-degree connections in your own browser: "
              + ", ".join(cold), ""]
    if m["past_employers"]:
        L += ["## People at your past employers", "",
              "Former colleagues are your best source of introductions and references.", ""]
        L += [f"- {k}: {v}" for k, v in sorted(m["past_employers"].items(), key=lambda kv: -kv[1])]
        L.append("")
    if m["not_on_target_list"]:
        L += ["## You know several people here, but it is not on your target list", "",
              "Worth a look if the company fits your profile:", ""]
        L += [f"- {co}: {n}" for co, n in m["not_on_target_list"]]
        L.append("")
    if m["partial_matches"]:
        L += ["## Partial name matches to confirm", "",
              "To accept one, add `Target: other name` to `network/company_aliases.md`; to reject it, add `not: other name`.", ""]
        L += [f"- '{a}' matched to {b}" for a, b in m["partial_matches"]]
        L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("workspace")
    ap.add_argument("--connections", default="network/connections.csv")
    ap.add_argument("--targets", action="append", help="target company file; repeat for several (default scout/target_companies.md)")
    ap.add_argument("--facts", default="facts/experience_facts.md")
    ap.add_argument("--aliases", default="network/company_aliases.md")
    ap.add_argument("--past", default="", help="extra past employers, separated by semicolons")
    ap.add_argument("--function", default="engineering", choices=sorted(FUNCTION_WORDS))
    ap.add_argument("--out", default="network/map.md")
    ap.add_argument("--json", action="store_true", help="print the map as JSON instead of writing markdown")
    args = ap.parse_args()
    m = build(args)
    if args.json:
        print(json.dumps(m, indent=2))
        return
    out = args.out if os.path.isabs(args.out) else os.path.join(args.workspace, args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(to_markdown(m, args.function) + "\n")
    print(f"Wrote {out}: {len(m['targets'])} target companies, "
          f"{sum(1 for r in m['targets'] if r['count'])} with connections, {m['connections']} connections read.")


if __name__ == "__main__":
    main()
