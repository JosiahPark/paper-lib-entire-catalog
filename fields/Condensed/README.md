# PaperLib Condensed

[← All fields](../../README.md) · [List of results](RESULTS.md) · [Megatheorems](MEGATHEOREMS.md) · [Data files](data) · [Search page](../../docs/Condensed/index.html)

Catalog of `PaperLib/Condensed` in [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at commit [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) (2026-12-05). PaperLib was written by AI systems: Lean checks the proofs, but nobody has checked that each statement says what its name claims.

| | |
|---|---:|
| Lean modules | 45 |
| Areas (top-level directories and files) | 10 |
| Public theorems and lemmas | 2,135 |
| of which named in their docstring | 46 |
| Theorems and lemmas including private ones | 2,747 |
| Definitions, structures and classes | 1,139 |
| Lines of Lean | 53,804 |
| Distinct books and papers cited in the annotations | 20 |
| Megatheorems (stated, not proved) | 0 |
| Results tagged as depending on a megatheorem | 0 |

## Table of results

One row per area of `PaperLib.Condensed`, 10 in all. The area name links to its full list of modules and results.

**Named results** shows up to five theorems per area, 8 in total, each linked to its Lean statement at the indexed commit. They are drawn from the 46 public theorems that PaperLib's own docstrings give a name to. All of those, with source links, are in [`data/named_results.csv.gz`](data/named_results.csv.gz).

How to read the selection:

- **It is automatic.** A script ranks the docstring titles, preferring eponymous theorems to auxiliary statements such as sharpness witnesses and special cases, and spreads the picks across an area's modules ([`scripts/headline.py`](../../scripts/headline.py)). It is a sample of what an area contains, not a ranking by importance.
- **The names are PaperLib's.** Whether a Lean statement matches the classical theorem of that name has not been checked. Follow the link and read the statement.
- **Listed theorems are ordinary theorems in the source**: none is a megatheorem or tagged as depending on one. This catalog did not compile the library, so that rests on upstream's tagging.
- **Areas with no qualifying named theorem** show a megatheorem instead, marked ‡ and stated without proof (0 areas), or failing that the title of a module, marked *(module)* (5 areas).

| Area | Modules | Public theorems | Named results |
|---|---:|---:|---|
| [**Analytic Ring**](results/AnalyticRing.md) | 3 | 91 | [Pre-Analytic Rings, Complete Modules, Reflective Localization, and Solid Witnesses](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/AnalyticRing/PreAnalyticMeasureCompl/AnalyticMeasureCompletion.lean) *(module)* |
| [**Condensed Ab**](results/CondensedAb.md) | 5 | 305 | [Grothendieck AB Axioms, Stonean Projective Generators, and Null-Sequence Free Modules](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedAb/InternallyProjective/NullSequenceGenerators.lean) *(module)* |
| [**Condensed Ring**](results/CondensedRing.md) | 2 | 59 | [Huber Rational Localization and DVR Completion Bridge](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedRing/HuberLocCompletionInterop/DvrCompletionBridge.lean) *(module)* |
| [**Condensed Set**](results/CondensedSet.md) | 4 | 212 | [Quasi-Compact and Quasi-Separated Condensed Sets and Compact Hausdorff Equivalence](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/CondensedSet/QuasiCompactQuasiSepCond/QcqsFiltration.lean) *(module)* |
| [**Light Condensed**](results/LightCondensed.md) | 4 | 205 | [Hausdorff–Alexandroff theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/LightCondensed/CantorTowerInternalHom/LightProfiniteHom.lean#L780) |
| [**Liquid**](results/Liquid.md) | 5 | 388 | [Sharp Aoki–Rolewicz `p`-norm metrization](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Liquid/PConvexQuasiBanachAoki/AokiRolewiczEntropy.lean#L660) |
| [**Nuclear**](results/Nuclear.md) | 4 | 314 | [Grothendieck–Pietsch nuclearity theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Nuclear/TraceClassNuclearFrechet/KotheNuclearFrechet.lean#L1092)<br>[Nuclearity and Montel/Heine–Borel compactness for rapid-decay and holomorphic power-series spaces](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Nuclear/TraceClassNuclearFrechet/KotheNuclearFrechet.lean#L1206) |
| [**Profinite**](results/Profinite.md) | 2 | 96 | [Extremally Disconnected Profinite Covers, Gleason Covers, and Condensed Test Sites](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Profinite/GleasonCover/GleasonTestSites.lean) *(module)* |
| [**Pyknotic**](results/Pyknotic.md) | 4 | 188 | [Filtered Cutoff Colimit & Pyknotic Stabilization Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Pyknotic/CutoffCardinalSiteChange/CutoffKanComparison.lean#L1329)<br>[Exactness of Pyknotic Universe-Change Functors](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Pyknotic/StoneanProjectiveResolv/DeligneEnoughPoints.lean#L1303)<br>[Deligne's Enough Points for Pyknotic Toposes](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Pyknotic/StoneanProjectiveResolv/DeligneEnoughPoints.lean#L1114) |
| [**Solid**](results/Solid.md) | 12 | 277 | [Nöbeling–Specker duality theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidNullSequenceTensor/SolidIntMeasures.lean#L869) |
