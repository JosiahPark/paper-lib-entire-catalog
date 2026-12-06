# SPDX-License-Identifier: MIT
"""Write the repository-wide files from the per-field output in fields/<Field>/.

Usage: python3 scripts/aggregate.py <commit_sha> <commit_date>

Writes data/fields.csv, data/stats.json, data/works.csv, RESULTS.md, MEGATHEOREMS.md and docs/index.html, and
replaces the generated blocks of README.md (between the `stats` and `fields-table` markers).
"""
import csv
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHA, SHA_DATE = sys.argv[1:3]
UPSTREAM = "https://github.com/google-deepmind/formal-papers"
csv.field_size_limit(10 ** 9)

KEYS = [
    ("Lean modules", "modules"), ("Areas (top-level directories and files)", "areas"),
    ("Public theorems and lemmas", "public_theorems"), ("of which named in their docstring", "named_theorems"),
    ("Theorems and lemmas including private ones", "all_theorems"),
    ("Definitions, structures and classes", "definitions"), ("Lines of Lean", "lines"),
    ("Distinct books and papers cited in the annotations", "cited_works"),
    ("Megatheorems (stated, not proved)", "megatheorems"),
    ("Results tagged as depending on a megatheorem", "megatheorem_corollaries"),
]


def human(name):
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)
    return s.replace("Low Dim Topology", "Low-Dimensional Topology")


def md_cell(s):
    parts = re.split(r"(`[^`]*`)", s)
    for k in range(0, len(parts), 2):
        parts[k] = re.sub(r"([\\*_\[\]~|])", r"\\\1", parts[k]).replace("<", "&lt;")
    return "".join(parts)


def main():
    fdir = os.path.join(HERE, "fields")
    fields = sorted(f for f in os.listdir(fdir) if os.path.isfile(os.path.join(fdir, f, "data", "stats.json")))
    rows, works, megas = [], {}, {}
    for f in fields:
        d = os.path.join(fdir, f, "data")
        st = json.load(open(os.path.join(d, "stats.json"), encoding="utf-8"))
        row = {"field": f, "name": human(f)}
        for label, key in KEYS:
            row[key] = st[label]
        row["picks"] = json.load(open(os.path.join(d, "picks.json"), encoding="utf-8"))
        rows.append(row)
        megas[f] = list(csv.DictReader(open(os.path.join(d, "megatheorems.csv"), encoding="utf-8")))
        for w in csv.DictReader(open(os.path.join(d, "works.csv"), encoding="utf-8")):
            g = works.get(w["id"])
            if g is None:
                g = works[w["id"]] = dict(w, modules_citing=0, fields=[])
            g["modules_citing"] += int(w["modules_citing"])
            g["fields"].append((int(w["modules_citing"]), f))

    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    # ---------- data/fields.csv, data/stats.json, data/works.csv ----------
    with open(os.path.join(HERE, "data", "fields.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["field", "name"] + [k for _l, k in KEYS])
        for r in rows:
            w.writerow([r["field"], r["name"]] + [r[k] for _l, k in KEYS])
    total = {label: sum(r[key] for r in rows) for label, key in KEYS}
    total["Distinct books and papers cited in the annotations"] = len(works)
    stats = {"Fields": len(rows)}
    stats.update(total)
    with open(os.path.join(HERE, "data", "stats.json"), "w", encoding="utf-8") as fh:
        json.dump(stats, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "data", "works.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "authors", "year", "title", "venue", "type", "doi", "link", "modules_citing", "fields_citing",
                    "top_field"])
        for g in sorted(works.values(), key=lambda g: (-g["modules_citing"], g["title"])):
            w.writerow([g["id"], g["authors"], g["year"], g["title"], g["venue"], g["type"], g["doi"], g["link"],
                        g["modules_citing"], len(g["fields"]), max(g["fields"])[1]])

    # ---------- README blocks ----------
    stats_md = "| | |\n|---|---:|\n" + "".join(f"| {k} | {v:,} |\n" for k, v in stats.items())
    L = ["| Field | Areas | Modules | Public theorems | Megatheorems | A few named results |", "|---|---:|---:|---:|---:|---|"]
    for r in sorted(rows, key=lambda r: r["name"].lower()):
        picks = "<br>".join(f"[{md_cell(p['title'])}]({p['url']})" for p in r["picks"])
        L.append(f"| [**{r['name']}**](fields/{r['field']}/README.md) | {r['areas']:,} | {r['modules']:,} | "
                 f"{r['public_theorems']:,} | {r['megatheorems'] or ''} | {picks} |")
    table_md = "\n".join(L) + "\n"
    readme = os.path.join(HERE, "README.md")
    text = open(readme, encoding="utf-8").read()
    for name, body in (("stats", stats_md), ("fields-table", table_md)):
        start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
        if start not in text or end not in text:
            sys.exit(f"error: README.md has lost its {name} markers")
        text = text[:text.index(start) + len(start)] + "\n" + body.rstrip("\n") + "\n" + text[text.index(end):]
    open(readme, "w", encoding="utf-8").write(text)

    # ---------- RESULTS.md, MEGATHEOREMS.md ----------
    head = (f"Snapshot of [`google-deepmind/formal-papers`]({UPSTREAM}) at commit [`{SHA[:7]}`]({UPSTREAM}/tree/{SHA}) "
            f"({SHA_DATE}). ")
    with open(os.path.join(HERE, "RESULTS.md"), "w", encoding="utf-8") as fh:
        fh.write("# List of results — PaperLib\n\n" + head +
                 f"Every one of the {stats['Lean modules']:,} modules is listed once, under its field and area, with its "
                 "description, main declarations, literature notes and sources.\n\n"
                 "| Field | Areas | Modules | Public theorems | List | Table of results |\n|---|---:|---:|---:|---|---|\n")
        for r in sorted(rows, key=lambda r: r["name"].lower()):
            fh.write(f"| **{r['name']}** | {r['areas']:,} | {r['modules']:,} | {r['public_theorems']:,} | "
                     f"[by area](fields/{r['field']}/RESULTS.md) | [named results](fields/{r['field']}/README.md) |\n")
    n_mega = stats["Megatheorems (stated, not proved)"]
    with open(os.path.join(HERE, "MEGATHEOREMS.md"), "w", encoding="utf-8") as fh:
        fh.write("# Megatheorems in PaperLib\n\n" + head +
                 "A *megatheorem* is a well-known result from the literature that PaperLib **states but does not prove**: "
                 "it is backed by a private Lean axiom, and anything tagged `@[megatheorem_corollary]` depends on one. "
                 f"There are **{n_mega:,}** across the {len(rows)} fields, with "
                 f"**{stats['Results tagged as depending on a megatheorem']:,}** tagged dependent results. Because the "
                 "statements are unproved, a misformulation would not be caught by Lean.\n\n"
                 "| Field | Megatheorems | Tagged dependent results | Full list |\n|---|---:|---:|---|\n")
        for r in sorted(rows, key=lambda r: -r["megatheorems"]):
            fh.write(f"| **{r['name']}** | {r['megatheorems']:,} | {r['megatheorem_corollaries']:,} | "
                     + (f"[list](fields/{r['field']}/MEGATHEOREMS.md)" if r["megatheorems"] else "") + " |\n")
        fh.write("\n## All megatheorems\n")
        for r in sorted(rows, key=lambda r: r["name"].lower()):
            if not megas[r["field"]]:
                continue
            fh.write(f"\n### {r['name']}\n\n")
            for g in megas[r["field"]]:
                fh.write(f"- {md_cell(g['title']) or g['declaration']} — [`{g['declaration']}`]({g['source_url']})"
                         + (f" ({md_cell(g['sources'])})" if g["sources"] else "") + "\n")

    # ---------- docs/index.html: landing page for the per-field search pages ----------
    trs = "".join(
        f'<tr><td><a href="{r["field"]}/index.html">{html.escape(r["name"])}</a></td><td>{r["areas"]:,}</td>'
        f'<td>{r["modules"]:,}</td><td>{r["public_theorems"]:,}</td><td>{r["megatheorems"] or ""}</td></tr>'
        for r in sorted(rows, key=lambda r: r["name"].lower()))
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PaperLib Catalog</title>
<style>
:root{{--bg:#EDF0F4;--surface:#FBFCFD;--ink:#121926;--muted:#566174;--line:#D0D7E1;--accent:#2343A6;color-scheme:light}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0F131A;--surface:#161C26;--ink:#E4E9F0;--muted:#97A3B4;--line:#2A3443;--accent:#9DB2FF;color-scheme:dark}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}}
main{{max-width:860px;margin:0 auto;padding:28px 20px 60px}}
h1{{font:600 28px/1.2 Georgia,"Times New Roman",serif;margin:0 0 8px}}
p{{color:var(--muted);max-width:68ch;margin:0 0 18px}}
a{{color:var(--accent)}}
table{{border-collapse:collapse;width:100%;background:var(--surface);font-variant-numeric:tabular-nums}}
th,td{{padding:7px 12px;border-bottom:1px solid var(--line);text-align:right}}
th:first-child,td:first-child{{text-align:left}}
th{{font-weight:600;font-size:14px;color:var(--muted)}}
</style>
</head>
<body>
<main>
<h1>PaperLib Catalog</h1>
<p>An unofficial index of PaperLib, the Lean 4 library behind Google DeepMind's formal-papers project, as of
{SHA_DATE}: {stats['Lean modules']:,} modules and {stats['Public theorems and lemmas']:,} public theorems in
{len(rows)} fields. Choose a field to search its modules, declarations and cited works. The formalizations are
AI-generated, so check a statement before relying on it.</p>
<table>
<thead><tr><th>Field</th><th>Areas</th><th>Modules</th><th>Public theorems</th><th>Megatheorems</th></tr></thead>
<tbody>{trs}</tbody>
</table>
</main>
</body>
</html>
"""
    os.makedirs(os.path.join(HERE, "docs"), exist_ok=True)
    open(os.path.join(HERE, "docs", "index.html"), "w", encoding="utf-8").write(page)
    print("aggregate:", len(rows), "fields |", f"{stats['Lean modules']:,} modules |", f"{len(works):,} distinct works |",
          f"{n_mega} megatheorems")


if __name__ == "__main__":
    main()
