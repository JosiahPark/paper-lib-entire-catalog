# SPDX-License-Identifier: MIT
"""Write ANALYSIS.md: a statistical look at the contents of PaperLib, computed from fields/<Field>/data/.

Usage: python3 scripts/analyze.py <commit_sha> <commit_date>
"""
import collections
import csv
import gzip
import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "scripts"))
import headline  # noqa: E402

SHA, SHA_DATE = sys.argv[1:3]
UPSTREAM = "https://github.com/google-deepmind/formal-papers"
csv.field_size_limit(10 ** 9)


def human(name):
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", name)
    return s.replace("Low Dim Topology", "Low-Dimensional Topology")


def who(authors):
    """Short author label: one surname, two joined by '&', or the first with 'et al.'."""
    names = [a.split(",")[0].strip() for a in authors.split(";") if a.strip()]
    if not names:
        return "(no author given)"
    return names[0] if len(names) == 1 else " & ".join(names) if len(names) == 2 else names[0] + " et al."


def pct(a, b, digits=1):
    return f"{100 * a / b:.{digits}f}%" if b else "–"


def table(header, rows, align=None):
    align = align or ["l"] + ["r"] * (len(header) - 1)
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" if a == "l" else "---:" for a in align) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(out) + "\n"


REL_NAMES = {"exactMatch": "exact match", "closeMatch": "close match", "relatedMatch": "related",
             "narrowMatch": "narrower than the source", "broadMatch": "broader than the source"}

CAVEATS = [
    ("returns 0 or a default value outside its natural domain", r"return(s|ing)? (0|zero|`0`|default|⊤|⊥|1\b)|junk value|defaults? to"),
    ("an infimum or supremum that is 0 when unbounded or empty", r"\bs?(Inf|Sup)\b|\bi(Inf|Sup)\b|infimum|supremum"),
    ("an infinite sum or integral that is 0 when it does not converge", r"tsum|non-?summable|not summable|non-?integrable|not integrable|Bochner integral"),
    ("an arbitrary choice (`Classical.choose`, `arbitrary`, `default`)", r"Classical\.(choose|arbitrary|choice)|arbitrary|Nonempty\.some"),
    ("a limit that is a junk value when it does not exist", r"limUnder|\blim\b|limit .* (does not|fails to) exist"),
    ("division, inverse, root or logarithm outside its domain", r"divi(sion|de)|\binv\b|⁻¹|sqrt|rpow|\blog\b|root"),
    ("truncated subtraction or a cast between number types", r"truncat|natural[- ]number subtraction|\bNat\.sub\b|toNat|toReal|cast"),
]


def main():
    fdir = os.path.join(HERE, "fields")
    fields = sorted(f for f in os.listdir(fdir) if os.path.isfile(os.path.join(fdir, f, "data", "stats.json")))
    S = {}                                   # per-field accumulators
    lines_all, areas_all = [], []
    rel_all, kind_all = collections.Counter(), collections.Counter()
    eponyms = collections.Counter()
    imported = collections.Counter()
    idle_mega_imports = 0
    cross = collections.defaultdict(collections.Counter)
    caveat_cat = collections.Counter()
    n_caveats = 0
    for f in fields:
        d = os.path.join(fdir, f, "data")
        mods = list(csv.DictReader(open(os.path.join(d, "modules.csv"), encoding="utf-8")))
        s = S[f] = collections.Counter()
        s["modules"] = len(mods)
        for k in ("public_theorems", "all_theorems", "definitions", "lines", "megatheorems", "megatheorem_corollaries",
                  "caveats"):
            s[k] = sum(int(m[k]) for m in mods)
        s["mega_modules"] = sum(1 for m in mods if int(m["megatheorems"]) or int(m["megatheorem_corollaries"]))
        s["caveat_modules"] = sum(1 for m in mods if int(m["caveats"]))
        s["tauceti_modules"] = sum(1 for m in mods if int(m["imports_tauceti"]))
        lens = [int(m["lines"]) for m in mods]
        s["median_lines"] = int(statistics.median(lens))
        lines_all += lens
        for a in csv.DictReader(open(os.path.join(d, "areas.csv"), encoding="utf-8")):
            areas_all.append((int(a["modules"]), f, a["area"], int(a["public_theorems"])))
            s["areas"] += 1
        with gzip.open(os.path.join(d, "modules.jsonl.gz"), "rt", encoding="utf-8") as fh:
            for line in fh:
                m = json.loads(line)
                s["with_doc"] += bool(m["has_module_doc"])
                s["with_main"] += bool(m["main_sections"])
                s["mathlib_imports"] += m["import_counts"].get("Mathlib", 0)
                if "PaperLib.Meta.Megatheorem" in m["paperlib_imports"] and not (
                        m["megatheorems"] or m["megatheorem_corollaries"]):
                    idle_mega_imports += 1
                for imp in m["paperlib_imports"]:
                    imported[imp] += 1
                    other = imp.split(".")[1] if imp.count(".") >= 1 else "?"
                    cross[f][other] += 1
                for c in m["caveats"]:
                    n_caveats += 1
                    for label, rx in CAVEATS:
                        if re.search(rx, c["text"], re.I):
                            caveat_cat[label] += 1
                            break
                    else:
                        caveat_cat["other"] += 1
        with gzip.open(os.path.join(d, "results.jsonl.gz"), "rt", encoding="utf-8") as fh:
            for line in fh:
                r = json.loads(line)
                rel_all[REL_NAMES.get(r["relation"], "other or unlabelled")] += 1
                kind_all[r["kind"] or "unspecified"] += 1
                s["conjecture_records"] += r["kind"] == "conjecture"
        with gzip.open(os.path.join(d, "named_results.csv.gz"), "rt", encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                if r["stated_not_proved"] == "1":
                    continue
                s["named"] += 1
                for m in headline.COMP.finditer(headline.strip_spans(r["title"])):
                    parts = [re.sub(r"['’]s?$", "", p) for p in re.split(r"\s?(?:–|--|-)\s?", m.group())]
                    if not any(p in headline.STOP_HARD or p in headline.COMMON_PARTS or p in headline.ADJ_SET for p in parts):
                        eponyms["–".join(parts)] += 1
    works = list(csv.DictReader(open(os.path.join(HERE, "data", "works.csv"), encoding="utf-8")))
    T = collections.Counter()
    for s in S.values():
        T.update({k: v for k, v in s.items() if k != "median_lines"})
    N = T["modules"]
    order = sorted(fields, key=lambda f: -S[f]["modules"])

    L = []
    w = L.append
    w("# Analysis of PaperLib's contents\n")
    w(f"A statistical look at PaperLib, the shared Lean 4 library of [`google-deepmind/formal-papers`]({UPSTREAM}), at "
      f"commit [`{SHA[:7]}`]({UPSTREAM}/tree/{SHA}) ({SHA_DATE}). Everything here is computed by "
      "[`scripts/analyze.py`](scripts/analyze.py) from the data files in this repository, which come from reading the "
      "Lean source and the annotation files as text. Nothing was compiled, and the per-paper formalizations in the "
      "separate `formal-papers-<period>` repositories are not covered.\n")

    # ---------- findings ----------
    big = order[0]
    books = sum(1 for x in works if x["type"] in ("book", "monograph"))
    years = sorted(int(x["year"]) for x in works if x["year"])
    top = max(works, key=lambda x: int(x["modules_citing"]))
    near_cap = sum(1 for n in lines_all if n >= 1250)
    w("## Findings\n")
    w(f"- **Scale.** {N:,} modules in {len(fields)} fields and {T['areas']:,} areas: {T['lines']:,} lines of Lean, "
      f"{T['public_theorems']:,} public theorems and lemmas, {T['definitions']:,} definitions.")
    w(f"- **Analysis dominates.** {human(big)} holds {pct(S[big]['modules'], N)} of all modules; the five largest "
      f"fields ({', '.join(human(f) for f in order[:5])}) hold {pct(sum(S[f]['modules'] for f in order[:5]), N)}.")
    w(f"- **About a fifth of the theorems are internal.** {pct(T['all_theorems'] - T['public_theorems'], T['all_theorems'])} "
      "of theorems and lemmas are private to their file. The exported ones average "
      f"{T['lines'] / T['public_theorems']:.0f} lines of source each.")
    w(f"- **Files are cut to a length limit.** No module exceeds {max(lines_all):,} lines and {pct(near_cap, N)} sit "
      "between 1,250 and 1,500. Upstream's `lakefile.toml` sets the long-file linter to 1,500 lines, so long "
      "developments are split across sibling modules.")
    n_mf = sum(1 for f in fields if S[f]["megatheorems"])
    w(f"- **Unproved literature results are rare but widespread.** {T['megatheorems']:,} megatheorems are stated as "
      f"axioms, in {n_mf} of the {len(fields)} fields, and {T['megatheorem_corollaries']:,} results are tagged as "
      f"depending on one. They touch {T['mega_modules']:,} modules, {pct(T['mega_modules'], N, 2)} of the library.")
    top20 = sorted(works, key=lambda x: -int(x["modules_citing"]))[:20]
    top20_books = sum(1 for x in top20 if x["type"] in ("book", "monograph"))
    w(f"- **Journal articles by count, textbooks by weight.** The annotations cite {len(works):,} distinct works. Only "
      f"{pct(books, len(works))} are books, yet "
      + ("the 20 most-cited works are all books" if top20_books == 20
         else f"{top20_books} of the 20 most-cited works are books") + ". The median "
      f"cited work dates from {years[len(years) // 2]}, and the most-cited one is "
      f"{who(top['authors'])}, *{top['title']}* ({top['year']}), cited by "
      f"{int(top['modules_citing']):,} modules.")
    w(f"- **About one public theorem in {round(T['public_theorems'] / T['named'])} has a name.** {T['named']:,} "
      f"({pct(T['named'], T['public_theorems'])}) carry a bold name in their docstring.")
    w(f"- **Nearly half of the modules build on TauCeti as well as Mathlib.** {pct(T['tauceti_modules'], N)} import "
      "TauCeti directly.")
    w(f"- **Formal definitions often differ at the edges.** The annotations record {n_caveats:,} caveats across "
      f"{T['caveat_modules']:,} modules ({pct(T['caveat_modules'], N)}). The commonest kind, "
      f"{pct(caveat_cat.most_common(1)[0][1], n_caveats)} of them, is a function that "
      f"{caveat_cat.most_common(1)[0][0]}.\n")

    # ---------- size ----------
    w("## Size by field\n")
    w(table(["Field", "Modules", "Share", "Areas", "Lines", "Public theorems", "Median lines per module"],
            [[f"[{human(f)}](fields/{f}/README.md)", f"{S[f]['modules']:,}", pct(S[f]["modules"], N), S[f]["areas"],
              f"{S[f]['lines']:,}", f"{S[f]['public_theorems']:,}", f"{S[f]['median_lines']:,}"] for f in order]
            + [["**All fields**", f"**{N:,}**", "100%", f"{T['areas']:,}", f"{T['lines']:,}",
                f"{T['public_theorems']:,}", f"{int(statistics.median(lines_all)):,}"]]))
    w("### Module length\n")
    bins = collections.Counter(min(n // 250, 6) for n in lines_all)
    labels = ["under 250", "250–499", "500–749", "750–999", "1,000–1,249", "1,250–1,499", "1,500 or more"]
    w(table(["Lines", "Modules", "Share"], [[labels[k], f"{bins[k]:,}", pct(bins[k], N)] for k in range(7)]))
    w("### Largest areas\n")
    w(table(["Area", "Field", "Modules", "Public theorems"],
            [[f"`{a}`", human(f), f"{n:,}", f"{t:,}"] for n, f, a, t in sorted(areas_all, reverse=True)[:15]],
            ["l", "l", "r", "r"]))

    # ---------- public / private ----------
    w("## Public and private theorems\n")
    w("A theorem is public when its module exports it. Private theorems are helpers visible only inside their file.\n")
    w(table(["Field", "All theorems", "Public", "Private share", "Lines per public theorem", "Definitions per 100 public theorems"],
            [[human(f), f"{S[f]['all_theorems']:,}", f"{S[f]['public_theorems']:,}",
              pct(S[f]["all_theorems"] - S[f]["public_theorems"], S[f]["all_theorems"]),
              f"{S[f]['lines'] / max(1, S[f]['public_theorems']):.0f}",
              f"{100 * S[f]['definitions'] / max(1, S[f]['public_theorems']):.0f}"] for f in order]))

    # ---------- megatheorems ----------
    w("## Reliance on unproved results\n")
    w("Megatheorems are literature results that PaperLib states without proof. A module is counted as touched when it "
      "states one or has a result tagged as depending on one. The full list is in [MEGATHEOREMS.md](MEGATHEOREMS.md).\n")
    w(table(["Field", "Megatheorems", "Tagged dependent results", "Modules touched", "Share of the field's modules"],
            [[human(f), S[f]["megatheorems"], S[f]["megatheorem_corollaries"], S[f]["mega_modules"],
              pct(S[f]["mega_modules"], S[f]["modules"], 2)]
             for f in sorted(fields, key=lambda f: -S[f]["mega_modules"]) if S[f]["mega_modules"]]))

    # ---------- literature ----------
    w("## Literature\n")
    types = collections.Counter({"article-journal": "journal article", "journal-article": "journal article",
                                 "book": "book", "monograph": "book", "chapter": "book chapter",
                                 "book-chapter": "book chapter", "paper-conference": "conference paper"}
                                .get(x["type"], "other or unspecified") for x in works)
    w(table(["Kind of work", "Distinct works", "Share"],
            [[k, f"{v:,}", pct(v, len(works))] for k, v in types.most_common()]))
    dec = collections.Counter()
    for y in years:
        dec["before 1900" if y < 1900 else f"{y // 10 * 10}s"] += 1
    keys = ["before 1900"] + [f"{d}s" for d in range(1900, 2030, 10)]
    w("### When the cited works were published\n")
    w(table(["Decade", "Distinct works", "Share"], [[k, f"{dec[k]:,}", pct(dec[k], len(years))] for k in keys if dec[k]]))
    w("### Most-cited works\n")
    w(table(["Work", "Year", "Modules citing", "Fields citing", "Mostly in"],
            [[f"{who(x['authors'])}, *{x['title'][:70]}*",
              x["year"], f"{int(x['modules_citing']):,}", x["fields_citing"], human(x["top_field"])]
             for x in sorted(works, key=lambda x: -int(x["modules_citing"]))[:20]], ["l", "r", "r", "r", "l"]))
    n_rec = sum(rel_all.values())
    w("### How closely the Lean statements are said to match their sources\n")
    w(f"The annotation files link groups of declarations to the literature in {n_rec:,} records and label each link. "
      "The labels were assigned by the same automated process that wrote the library.\n")
    w(table(["Label", "Records", "Share"], [[k, f"{v:,}", pct(v, n_rec)] for k, v in rel_all.most_common()]))
    w(table(["Kind of record", "Records", "Share"], [[k, f"{v:,}", pct(v, n_rec)] for k, v in kind_all.most_common(6)]))

    # ---------- named theorems ----------
    w("## Named theorems\n")
    w(table(["Field", "Named public theorems", "Share of public theorems"],
            [[human(f), f"{S[f]['named']:,}", pct(S[f]["named"], S[f]["public_theorems"])] for f in order]))
    w("### Names that recur most often\n")
    w("Hyphenated eponyms counted over the docstring titles of all named theorems. A name counts once per theorem "
      "whose title contains it.\n")
    w(table(["Name", "Named theorems"], [[k, f"{v:,}"] for k, v in eponyms.most_common(25)]))

    # ---------- imports ----------
    w("## Dependencies\n")
    w(table(["Field", "Modules importing TauCeti", "Mathlib imports per module", "PaperLib imports staying in the field",
             "Other fields it imports most"],
            [[human(f), pct(S[f]["tauceti_modules"], S[f]["modules"]), f"{S[f]['mathlib_imports'] / S[f]['modules']:.1f}",
              pct(cross[f][f], sum(cross[f].values())),
              ", ".join(f"{human(o)} ({n:,})" for o, n in cross[f].most_common(4) if o != f and o != "Meta")[:90]]
             for f in order], ["l", "r", "r", "r", "l"]))
    w("### Most-imported modules\n")
    w(table(["Module", "Imported by"], [[f"`{k}`", f"{v:,}"] for k, v in imported.most_common(15)]))
    w(f"`PaperLib.Meta.Megatheorem` provides the megatheorem command and tags. {idle_mega_imports:,} of the modules "
      "that import it neither state a megatheorem nor carry a tagged result, so the import count overstates the "
      "reliance on unproved results; the table under [Reliance on unproved results](#reliance-on-unproved-results) "
      "counts actual use.\n")

    # ---------- caveats ----------
    w("## Caveats recorded in the annotations\n")
    w("Each caveat notes a place where a Lean definition departs from the textbook one. The categories below come "
      "from keyword matching on the caveat text and are approximate.\n")
    w(table(["Kind of caveat", "Caveats", "Share"],
            [[k, f"{v:,}", pct(v, n_caveats)] for k, v in caveat_cat.most_common()]))
    w("The twelve fields with the most caveats:\n")
    w(table(["Field", "Caveats", "Modules with a caveat", "Share of modules"],
            [[human(f), f"{S[f]['caveats']:,}", f"{S[f]['caveat_modules']:,}", pct(S[f]["caveat_modules"], S[f]["modules"])]
             for f in sorted(fields, key=lambda f: -S[f]["caveats"])[:12]]))

    # ---------- documentation ----------
    w("## Documentation coverage\n")
    w(f"{pct(T['with_doc'], N, 2)} of modules open with a header docstring and {pct(T['with_main'], N)} list their main "
      "declarations in it. Fields below the overall rate for the second figure:\n")
    low = [f for f in fields if S[f]["with_main"] / S[f]["modules"] < T["with_main"] / N]
    w(table(["Field", "Modules with a main-declarations section"],
            [[human(f), pct(S[f]["with_main"], S[f]["modules"])] for f in sorted(low, key=lambda f: S[f]["with_main"] / S[f]["modules"])]))

    open(os.path.join(HERE, "ANALYSIS.md"), "w", encoding="utf-8").write("\n".join(L))
    print("analysis written:", len(fields), "fields,", f"{N:,} modules,", f"{len(works):,} works")


if __name__ == "__main__":
    main()
