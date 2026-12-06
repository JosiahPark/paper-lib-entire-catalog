#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check this repository against itself and against a checkout of google-deepmind/formal-papers.

Usage: python3 scripts/check.py /path/to/formal-papers [Field ...]

For every field (or the ones named) it recounts the data files, confirms each module appears once in the lists,
recounts public theorems independently where it can, and tests every link in the field's table of results against
the Lean source. It then checks the repository-wide totals and the numbers quoted in README.md and
INSTRUCTIONS.md. Prints one line per check that fails, a summary per field, and exits non-zero on any failure.
Standard library only.
"""
import csv
import glob
import gzip
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "scripts"))
import headline  # noqa: E402

csv.field_size_limit(10 ** 9)
FAILED = []
N_CHECKS = 0
STAT_KEYS = ["Lean modules", "Areas (top-level directories and files)", "Public theorems and lemmas",
             "of which named in their docstring", "Theorems and lemmas including private ones",
             "Definitions, structures and classes", "Lines of Lean", "Megatheorems (stated, not proved)",
             "Results tagged as depending on a megatheorem"]


def check(name, ok, detail=""):
    global N_CHECKS
    N_CHECKS += 1
    if not ok:
        print("FAIL  " + name + (f"  [{detail}]" if detail else ""))
        FAILED.append(name)


def rows_of(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def gz_rows(path):
    with gzip.open(path, "rt", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def gz_json(path):
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        return [json.loads(line) for line in fh]


def fmt(n):
    return f"{n:,}"


def check_field(field, up, sha):
    """Returns (stats, number of table links) for the field."""
    base = os.path.join(HERE, "fields", field)
    d = os.path.join(base, "data")
    src = os.path.join(up, "PaperLib", field)
    tag = f"{field}: "
    mods, areas = rows_of(os.path.join(d, "modules.csv")), rows_of(os.path.join(d, "areas.csv"))
    works, megas = rows_of(os.path.join(d, "works.csv")), rows_of(os.path.join(d, "megatheorems.csv"))
    stats = json.load(open(os.path.join(d, "stats.json"), encoding="utf-8"))
    full, results = gz_json(os.path.join(d, "modules.jsonl.gz")), gz_json(os.path.join(d, "results.jsonl.gz"))
    named = gz_rows(os.path.join(d, "named_results.csv.gz"))
    total = lambda rows, k: sum(int(r[k]) for r in rows)  # noqa: E731
    by_mod = {m["module"]: m for m in mods}
    prefix = f"PaperLib.{field}."

    # the data files agree with each other and with the checkout
    n_lean = sum(1 for _dp, _dn, fn in os.walk(src) for f in fn if f.endswith(".lean"))
    check(tag + "one row per Lean file", len(mods) == n_lean == len(full) == len(by_mod), f"{len(mods)} rows, {n_lean} files")
    check(tag + "areas.csv sums match modules.csv", total(areas, "modules") == len(mods) and all(
        total(areas, k) == total(mods, k) for k in
        ("public_theorems", "all_theorems", "definitions", "megatheorems", "megatheorem_corollaries", "lines")))
    proved = [r for r in named if r["stated_not_proved"] == "0"]
    expect = {
        "Lean modules": len(mods), "Areas (top-level directories and files)": len(areas),
        "Public theorems and lemmas": total(mods, "public_theorems"), "of which named in their docstring": len(proved),
        "Theorems and lemmas including private ones": total(mods, "all_theorems"),
        "Definitions, structures and classes": total(mods, "definitions"), "Lines of Lean": total(mods, "lines"),
        "Distinct books and papers cited in the annotations": len(works),
        "Megatheorems (stated, not proved)": len(megas),
        "Results tagged as depending on a megatheorem": total(mods, "megatheorem_corollaries"),
    }
    check(tag + "stats.json matches a recount", stats == expect,
          "; ".join(f"{k}: {stats.get(k)} vs {v}" for k, v in expect.items() if stats.get(k) != v))
    cited = {w["id"] for m in full for w in m["works"]}
    check(tag + "cited works match works.csv", cited == {w["id"] for w in works}, f"{len(cited)} cited, {len(works)} listed")
    check(tag + "literature records cite listed works", all(w["id"] in cited for r in results for w in r["works"]))

    # "public" recounted independently where a module has no public section
    bad = []
    for dp, _dn, fn in os.walk(src):
        for f in fn:
            if not f.endswith(".lean"):
                continue
            text = open(os.path.join(dp, f), encoding="utf-8", errors="replace").read()
            if re.search(r"^(?:@\[[^\]]*\]\s*)*public\s+(?:noncomputable\s+)?section\b", text, re.M):
                continue
            code = re.sub(r"--[^\n]*", "", re.sub(r"/-.*?-/", "", text, flags=re.S))
            n = len(re.findall(r"^(?:@\[[^\]]*\]\s*)*(?:(?:protected|noncomputable|nonrec)\s+)*public\s+"
                               r"(?:(?:protected|noncomputable|nonrec)\s+)*(?:theorem|lemma)\b", code, re.M))
            rel = os.path.relpath(os.path.join(dp, f), src)[:-5]
            if n != int(by_mod[prefix + rel.replace(os.sep, ".")]["public_theorems"]):
                bad.append(rel)
    check(tag + "public counts in modules without a public section", not bad, f"differ: {bad[:4]}")

    # the lists
    seen = {}
    for path in glob.glob(os.path.join(base, "results", "**", "*.md"), recursive=True):
        for m in re.finditer(r"^`(PaperLib\.[^`]+)` · \[source\]", open(path, encoding="utf-8").read(), re.M):
            seen[m.group(1)] = seen.get(m.group(1), 0) + 1
    check(tag + "every module appears exactly once in results/", set(seen) == set(by_mod) and set(seen.values()) <= {1},
          f"{len(seen)} listed, {len(by_mod)} modules")
    index = open(os.path.join(base, "RESULTS.md"), encoding="utf-8").read()
    links = re.findall(r"\]\((results/[^) ]+)", index)
    check(tag + "RESULTS.md links resolve", bool(links) and all(os.path.exists(os.path.join(base, l)) for l in links))

    # the table of results, link by link, against the Lean source
    readme = open(os.path.join(base, "README.md"), encoding="utf-8").read()
    check(tag + "README numbers match stats.json", all(f"| {k} | {fmt(v)} |" in readme for k, v in stats.items()))
    table_rows = [l for l in readme.split("\n") if l.startswith("| [**")]
    check(tag + "table has one row per area", len(table_rows) == len(areas), f"{len(table_rows)} rows, {len(areas)} areas")
    for target in re.findall(r"^\| \[\*\*[^\]]*\*\*\]\(([^)]+)\)", readme, re.M):
        if not os.path.exists(os.path.join(base, target)):
            check(tag + "area link resolves", False, target)
            break
    by_line = {(r["module"], r["line"]): r for r in named}
    link = re.compile(r"\[((?:[^\[\]\\]|\\.|\[[^\]]*\])*)\]\(https://github\.com/google-deepmind/formal-papers/blob/"
                      + sha + "/PaperLib/" + re.escape(field) + r"/([^)#]+)\.lean(?:#L(\d+))?\)( ‡)?")
    unescape = lambda t: re.sub(r"\\([\\*_\[\]~])", r"\1", t)  # noqa: E731
    problems, n_links, picks, cache = [], 0, 0, {}
    for row in table_rows:
        cell = row.rsplit(" | ", 1)[1]
        found = link.findall(cell)
        if cell.count("](https://") != len(found):
            problems.append(("unparsed link", row[:60]))
        if len(re.findall(r"(?<!\\)\|", re.sub(r"`[^`]*`", "", row))) != 5:
            problems.append(("wrong number of cells", row[:60]))
        for text, path, line, mega in found:
            n_links += 1
            file = os.path.join(src, path + ".lean")
            if not os.path.exists(file):
                problems.append(("no such file", path))
                continue
            if not line:
                continue
            lines = cache.setdefault(path, open(file, encoding="utf-8").read().split("\n"))
            rec = by_line.get((prefix + path.replace("/", "."), line))
            m = re.match(r"(?:@\[[^\]]*\]\s*)*(?:(?:protected|noncomputable|public|nonrec)\s+)*"
                         r"(theorem|lemma|megatheorem)\s+([^\s:({\[]+)", lines[int(line) - 1])
            above = "\n".join(lines[max(0, int(line) - 60):int(line) - 1])
            # the declaration's own docstring starts a line; an attribute such as to_additive may carry a second one
            starts = [x.start() for x in re.finditer(r"^\s*/--", above, re.M)]
            head = above[starts[-1]:] if starts else ""
            attrs = re.sub(r"/--.*?-/", "", head, flags=re.S)
            if rec is None:
                problems.append(("not an exported named theorem", path, line))
            elif not m or m.group(2).rstrip(".") != rec["declaration"] or m.group(1) != rec["kind"]:
                problems.append(("line is not that declaration", path, line))
            elif unescape(text) != (headline.detex(rec["title"]) or rec["title"]):
                problems.append(("title differs from the docstring title", path, line))
            elif bool(mega) != (rec["stated_not_proved"] == "1"):
                problems.append(("megatheorem mark is wrong", path, line))
            elif rec["depends_on_megatheorem"] == "1" or "megatheorem_corollary" in attrs:
                problems.append(("depends on a megatheorem", path, line))
            elif re.sub(r"\W+", "", rec["title"])[:18] not in re.sub(r"\W+", "", head.replace("--", "–")):
                problems.append(("docstring does not carry the title", path, line))
            elif not mega:
                picks += 1
    check(tag + "every table link checks out against the source", not problems, f"{problems[:3]}")
    check(tag + "stated number of named results", f"{fmt(picks)} in total" in readme, f"{picks} counted")
    return stats, n_links


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    up = sys.argv[1]
    if not os.path.isdir(os.path.join(up, "PaperLib")):
        sys.exit(f"error: {up} does not look like a formal-papers checkout")
    all_fields = sorted(f for f in os.listdir(os.path.join(HERE, "fields"))
                        if os.path.isfile(os.path.join(HERE, "fields", f, "data", "stats.json")))
    fields = sys.argv[2:] or all_fields
    readme = open(os.path.join(HERE, "README.md"), encoding="utf-8").read()
    instr = open(os.path.join(HERE, "INSTRUCTIONS.md"), encoding="utf-8").read()
    sha = (re.search(r"formal-papers/tree/([0-9a-f]{40})", readme) or [None, ""])[1]
    try:
        head = subprocess.run(["git", "-C", up, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except OSError:
        head = ""
    check("checkout is at the commit the catalog indexes", head == sha, f"checkout {head[:7]}, catalog {sha[:7]}")

    per, n_links = {}, 0
    for f in fields:
        before = len(FAILED)
        per[f], k = check_field(f, up, sha)
        n_links += k
        print(("ok    " if len(FAILED) == before else "FAIL  ") + f"{f}: {per[f]['Lean modules']:,} modules, {k} table links")

    if fields == all_fields:
        # ---------- repository-wide files ----------
        upstream = sorted(x for x in os.listdir(os.path.join(up, "PaperLib"))
                          if os.path.isdir(os.path.join(up, "PaperLib", x)) and x != "Meta")
        check("every upstream field except Meta is catalogued", upstream == all_fields,
              f"missing {sorted(set(upstream) - set(all_fields))}, extra {sorted(set(all_fields) - set(upstream))}")
        stats = json.load(open(os.path.join(HERE, "data", "stats.json"), encoding="utf-8"))
        check("data/stats.json sums the fields", stats["Fields"] == len(all_fields)
              and all(stats[k] == sum(per[f][k] for f in all_fields) for k in STAT_KEYS))
        works = rows_of(os.path.join(HERE, "data", "works.csv"))
        ids = set()
        for f in all_fields:
            ids |= {w["id"] for w in rows_of(os.path.join(HERE, "fields", f, "data", "works.csv"))}
        check("data/works.csv is the union of the fields' works",
              ids == {w["id"] for w in works} and stats["Distinct books and papers cited in the annotations"] == len(ids))
        frows = {r["field"]: r for r in rows_of(os.path.join(HERE, "data", "fields.csv"))}
        check("data/fields.csv matches the fields", set(frows) == set(all_fields) and all(
            int(frows[f]["modules"]) == per[f]["Lean modules"]
            and int(frows[f]["public_theorems"]) == per[f]["Public theorems and lemmas"] for f in all_fields))
        block = readme[readme.index("<!-- stats:start -->"):readme.index("<!-- stats:end -->")]
        check("README numbers table matches data/stats.json", all(f"| {k} | {fmt(v)} |" in block for k, v in stats.items()))
        table = readme[readme.index("<!-- fields-table:start -->"):readme.index("<!-- fields-table:end -->")]
        check("README has one row per field", len([l for l in table.split("\n") if l.startswith("| [**")]) == len(all_fields))
        for name, text in (("README.md", readme), ("INSTRUCTIONS.md", instr), ("RESULTS.md", open(os.path.join(HERE, "RESULTS.md"), encoding="utf-8").read()),
                           ("MEGATHEOREMS.md", open(os.path.join(HERE, "MEGATHEOREMS.md"), encoding="utf-8").read()),
                           ("ANALYSIS.md", open(os.path.join(HERE, "ANALYSIS.md"), encoding="utf-8").read())):
            rel = [t for t in re.findall(r"\]\(([A-Za-z][^):#\s]*)(?:#[^)]*)?\)", text) if not t.startswith("http")]
            missing = [t for t in rel if not os.path.exists(os.path.join(HERE, t))]
            check(f"relative links in {name} resolve", not missing, ", ".join(missing[:4]))
        for f in all_fields:
            page = os.path.join(HERE, "docs", f)
            meta_ok = os.path.isfile(os.path.join(page, "index.html")) and len(os.listdir(os.path.join(page, "data"))) >= 3
            check(f"docs/{f} has a page and its data", meta_ok)

        # ---------- numbers quoted in INSTRUCTIONS.md (its examples use the Analysis field) ----------
        d = os.path.join(HERE, "fields", "Analysis", "data")
        mods, full = rows_of(os.path.join(d, "modules.csv")), gz_json(os.path.join(d, "modules.jsonl.gz"))
        results, named = gz_json(os.path.join(d, "results.jsonl.gz")), gz_rows(os.path.join(d, "named_results.csv.gz"))
        files = glob.glob(os.path.join(HERE, "fields", "Analysis", "results", "**", "*.md"), recursive=True)
        stein = "10.1090/s0002-9947-1956-0082586-0"
        claims = [
            (f"print(len(hits))                      # {sum(1 for m in mods if 'interpolation' in m['title'].lower())}", "snippet, modules on a topic"),
            (f"print(len(decls))                     # {sum(len(r['declarations']) for r in results if any(w['id'] == stein for w in r['works']))}", "snippet, declarations per paper"),
            (f"print(len(risky))                     # {sum(1 for m in mods if int(m['megatheorems']) or int(m['megatheorem_corollaries']))}", "snippet, megatheorem modules"),
            (f"# {len(named)} {sum(1 for r in named if 'Riesz–Thorin' in r['title'])}", "snippet, named theorems"),
            (f"({sum(1 for p in files if 'Riesz–Thorin' in open(p, encoding='utf-8').read())} files)", "grep example, files"),
            (f"# {sum(1 for m in full if 'riesz–thorin' in json.dumps(m, ensure_ascii=False).lower())} module records mention it", "grep example, records"),
            (f"{sum(1 for r in named if r['stated_not_proved'] == '1')} megatheorems in this file", "megatheorems in the named file"),
            (f"{fmt(stats['Megatheorems (stated, not proved)'])} megatheorems", "megatheorems across fields"),
            (f"{len(all_fields)} fields", "number of fields"),
        ]
        for needle, name in claims:
            check("INSTRUCTIONS: " + name, needle in instr, f"expected to find: {needle}")

    print()
    print(f"{N_CHECKS} checks, {n_links:,} table links tested. " +
          ("All passed." if not FAILED else f"{len(FAILED)} failed: " + "; ".join(FAILED[:8])))
    sys.exit(1 if FAILED else 0)


if __name__ == "__main__":
    main()
