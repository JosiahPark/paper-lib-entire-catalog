# Analysis of PaperLib's contents

A statistical look at PaperLib, the shared Lean 4 library of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers), at commit [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) (2026-12-05). Everything here is computed by [`scripts/analyze.py`](scripts/analyze.py) from the data files in this repository, which come from reading the Lean source and the annotation files as text. Nothing was compiled, and the per-paper formalizations in the separate `formal-papers-<period>` repositories are not covered.

## Findings

- **Scale.** 84,004 modules in 30 fields and 2,438 areas: 79,966,008 lines of Lean, 3,019,580 public theorems and lemmas, 655,506 definitions.
- **Analysis dominates.** Analysis holds 22.5% of all modules; the five largest fields (Analysis, Combinatorics, Probability, Number Theory, Geometry) hold 55.8%.
- **About a fifth of the theorems are internal.** 21.8% of theorems and lemmas are private to their file. The exported ones average 26 lines of source each.
- **Files are cut to a length limit.** No module exceeds 1,499 lines and 23.8% sit between 1,250 and 1,500. Upstream's `lakefile.toml` sets the long-file linter to 1,500 lines, so long developments are split across sibling modules.
- **Unproved literature results are rare but widespread.** 567 megatheorems are stated as axioms, in 27 of the 30 fields, and 3,821 results are tagged as depending on one. They touch 654 modules, 0.78% of the library.
- **Journal articles by count, textbooks by weight.** The annotations cite 47,941 distinct works. Only 12.6% are books, yet the 20 most-cited works are all books. The median cited work dates from 1999, and the most-cited one is Horn & Johnson, *Matrix Analysis* (2012), cited by 1,581 modules.
- **About one public theorem in 12 has a name.** 261,726 (8.7%) carry a bold name in their docstring.
- **Nearly half of the modules build on TauCeti as well as Mathlib.** 45.2% import TauCeti directly.
- **Formal definitions often differ at the edges.** The annotations record 22,027 caveats across 12,975 modules (15.4%). The commonest kind, 40.8% of them, is a function that returns 0 or a default value outside its natural domain.

## Size by field

| Field | Modules | Share | Areas | Lines | Public theorems | Median lines per module |
|---|---:|---:|---:|---:|---:|---:|
| [Analysis](fields/Analysis/README.md) | 18,940 | 22.5% | 317 | 18,245,413 | 575,642 | 965 |
| [Combinatorics](fields/Combinatorics/README.md) | 8,534 | 10.2% | 192 | 7,924,310 | 329,366 | 923 |
| [Probability](fields/Probability/README.md) | 7,806 | 9.3% | 155 | 7,684,680 | 214,167 | 981 |
| [Number Theory](fields/NumberTheory/README.md) | 6,520 | 7.8% | 184 | 6,425,342 | 204,283 | 991 |
| [Geometry](fields/Geometry/README.md) | 5,075 | 6.0% | 104 | 5,044,253 | 174,310 | 999 |
| [Optimization](fields/Optimization/README.md) | 3,446 | 4.1% | 109 | 3,191,629 | 136,768 | 920 |
| [Algebra](fields/Algebra/README.md) | 3,339 | 4.0% | 103 | 3,111,702 | 170,325 | 934 |
| [Algebraic Geometry](fields/AlgebraicGeometry/README.md) | 3,149 | 3.7% | 144 | 3,009,595 | 99,653 | 964 |
| [Dynamics](fields/Dynamics/README.md) | 2,772 | 3.3% | 89 | 2,712,593 | 97,537 | 975 |
| [Group Theory](fields/GroupTheory/README.md) | 2,278 | 2.7% | 97 | 2,110,794 | 90,802 | 938 |
| [Ring Theory](fields/RingTheory/README.md) | 2,262 | 2.7% | 135 | 2,003,857 | 89,988 | 889 |
| [Numerical Analysis](fields/NumericalAnalysis/README.md) | 2,218 | 2.6% | 49 | 2,116,540 | 102,497 | 954 |
| [Topology](fields/Topology/README.md) | 2,042 | 2.4% | 81 | 1,747,533 | 87,336 | 863 |
| [Linear Algebra](fields/LinearAlgebra/README.md) | 1,902 | 2.3% | 74 | 1,694,446 | 82,085 | 890 |
| [Information Theory](fields/InformationTheory/README.md) | 1,787 | 2.1% | 34 | 1,668,273 | 63,051 | 926 |
| [Representation Theory](fields/RepresentationTheory/README.md) | 1,571 | 1.9% | 92 | 1,554,169 | 60,581 | 991 |
| [Computability](fields/Computability/README.md) | 1,519 | 1.8% | 39 | 1,478,914 | 57,420 | 961 |
| [Algebraic Topology](fields/AlgebraicTopology/README.md) | 1,242 | 1.5% | 51 | 1,144,424 | 48,847 | 937 |
| [Statistics](fields/Statistics/README.md) | 1,227 | 1.5% | 48 | 1,146,264 | 44,315 | 927 |
| [Category Theory](fields/CategoryTheory/README.md) | 1,218 | 1.4% | 50 | 1,134,688 | 52,756 | 937 |
| [Measure Theory](fields/MeasureTheory/README.md) | 1,173 | 1.4% | 19 | 1,091,430 | 39,500 | 935 |
| [Order](fields/Order/README.md) | 858 | 1.0% | 54 | 749,911 | 50,135 | 868 |
| [Model Theory](fields/ModelTheory/README.md) | 670 | 0.8% | 41 | 648,676 | 28,410 | 974 |
| [Logic](fields/Logic/README.md) | 630 | 0.7% | 31 | 618,720 | 42,648 | 977 |
| [Set Theory](fields/SetTheory/README.md) | 591 | 0.7% | 22 | 544,967 | 25,052 | 935 |
| [Field Theory](fields/FieldTheory/README.md) | 421 | 0.5% | 27 | 384,231 | 13,574 | 912 |
| [Knot Theory](fields/KnotTheory/README.md) | 406 | 0.5% | 36 | 387,121 | 16,094 | 965 |
| [Data](fields/Data/README.md) | 201 | 0.2% | 30 | 177,957 | 12,459 | 890 |
| [Low-Dimensional Topology](fields/LowDimTopology/README.md) | 162 | 0.2% | 21 | 159,772 | 7,844 | 1,017 |
| [Condensed](fields/Condensed/README.md) | 45 | 0.1% | 10 | 53,804 | 2,135 | 1,313 |
| **All fields** | **84,004** | 100% | 2,438 | 79,966,008 | 3,019,580 | 953 |

### Module length

| Lines | Modules | Share |
|---|---:|---:|
| under 250 | 1,057 | 1.3% |
| 250–499 | 7,675 | 9.1% |
| 500–749 | 15,844 | 18.9% |
| 750–999 | 22,759 | 27.1% |
| 1,000–1,249 | 16,710 | 19.9% |
| 1,250–1,499 | 19,959 | 23.8% |
| 1,500 or more | 0 | 0.0% |

### Largest areas

| Area | Field | Modules | Public theorems |
|---|---|---:|---:|
| `PDE` | Analysis | 1,823 | 47,452 |
| `SimpleGraph` | Combinatorics | 1,690 | 62,832 |
| `SpecialFunctions` | Analysis | 925 | 24,958 |
| `Complex` | Analysis | 910 | 28,750 |
| `Fourier` | Analysis | 784 | 26,216 |
| `ODE` | Analysis | 761 | 24,123 |
| `Sobolev` | Analysis | 752 | 22,730 |
| `Coding` | Information Theory | 671 | 26,045 |
| `Matrix` | Linear Algebra | 661 | 26,403 |
| `Matrix` | Analysis | 658 | 22,652 |
| `Riemannian` | Geometry | 613 | 16,135 |
| `HarmonicAnalysis` | Analysis | 608 | 19,297 |
| `RandomMatrixUniversality` | Probability | 532 | 9,186 |
| `Complexity` | Computability | 510 | 12,079 |
| `Distributions` | Probability | 498 | 16,518 |

## Public and private theorems

A theorem is public when its module exports it. Private theorems are helpers visible only inside their file.

| Field | All theorems | Public | Private share | Lines per public theorem | Definitions per 100 public theorems |
|---|---:|---:|---:|---:|---:|
| Analysis | 778,043 | 575,642 | 26.0% | 32 | 18 |
| Combinatorics | 416,935 | 329,366 | 21.0% | 24 | 20 |
| Probability | 298,299 | 214,167 | 28.2% | 36 | 18 |
| Number Theory | 274,451 | 204,283 | 25.6% | 31 | 24 |
| Geometry | 230,520 | 174,310 | 24.4% | 29 | 24 |
| Optimization | 165,166 | 136,768 | 17.2% | 23 | 17 |
| Algebra | 199,569 | 170,325 | 14.7% | 18 | 25 |
| Algebraic Geometry | 128,882 | 99,653 | 22.7% | 30 | 32 |
| Dynamics | 124,363 | 97,537 | 21.6% | 28 | 19 |
| Group Theory | 113,167 | 90,802 | 19.8% | 23 | 24 |
| Ring Theory | 108,170 | 89,988 | 16.8% | 22 | 20 |
| Numerical Analysis | 124,600 | 102,497 | 17.7% | 21 | 18 |
| Topology | 100,052 | 87,336 | 12.7% | 20 | 20 |
| Linear Algebra | 99,142 | 82,085 | 17.2% | 21 | 17 |
| Information Theory | 81,003 | 63,051 | 22.2% | 26 | 19 |
| Representation Theory | 77,137 | 60,581 | 21.5% | 26 | 31 |
| Computability | 76,800 | 57,420 | 25.2% | 26 | 34 |
| Algebraic Topology | 60,241 | 48,847 | 18.9% | 23 | 34 |
| Statistics | 56,653 | 44,315 | 21.8% | 26 | 17 |
| Category Theory | 61,077 | 52,756 | 13.6% | 22 | 35 |
| Measure Theory | 50,689 | 39,500 | 22.1% | 28 | 16 |
| Order | 55,663 | 50,135 | 9.9% | 15 | 22 |
| Model Theory | 36,110 | 28,410 | 21.3% | 23 | 34 |
| Logic | 49,503 | 42,648 | 13.8% | 15 | 28 |
| Set Theory | 30,122 | 25,052 | 16.8% | 22 | 21 |
| Field Theory | 17,415 | 13,574 | 22.1% | 28 | 17 |
| Knot Theory | 21,953 | 16,094 | 26.7% | 24 | 28 |
| Data | 14,375 | 12,459 | 13.3% | 14 | 21 |
| Low-Dimensional Topology | 9,738 | 7,844 | 19.4% | 20 | 31 |
| Condensed | 2,747 | 2,135 | 22.3% | 25 | 53 |

## Reliance on unproved results

Megatheorems are literature results that PaperLib states without proof. A module is counted as touched when it states one or has a result tagged as depending on one. The full list is in [MEGATHEOREMS.md](MEGATHEOREMS.md).

| Field | Megatheorems | Tagged dependent results | Modules touched | Share of the field's modules |
|---|---:|---:|---:|---:|
| Number Theory | 75 | 715 | 112 | 1.72% |
| Analysis | 108 | 512 | 109 | 0.58% |
| Group Theory | 51 | 413 | 71 | 3.12% |
| Combinatorics | 45 | 313 | 56 | 0.66% |
| Geometry | 75 | 319 | 53 | 1.04% |
| Algebraic Geometry | 35 | 224 | 42 | 1.33% |
| Probability | 42 | 191 | 40 | 0.51% |
| Dynamics | 26 | 153 | 34 | 1.23% |
| Topology | 18 | 215 | 31 | 1.52% |
| Algebraic Topology | 9 | 244 | 15 | 1.21% |
| Algebra | 14 | 114 | 12 | 0.36% |
| Computability | 9 | 38 | 12 | 0.79% |
| Knot Theory | 9 | 88 | 12 | 2.96% |
| Low-Dimensional Topology | 12 | 91 | 11 | 6.79% |
| Representation Theory | 6 | 49 | 9 | 0.57% |
| Ring Theory | 6 | 44 | 7 | 0.31% |
| Measure Theory | 7 | 25 | 6 | 0.51% |
| Optimization | 4 | 6 | 4 | 0.12% |
| Set Theory | 2 | 26 | 4 | 0.68% |
| Model Theory | 2 | 11 | 3 | 0.45% |
| Category Theory | 2 | 5 | 2 | 0.16% |
| Field Theory | 1 | 5 | 2 | 0.48% |
| Numerical Analysis | 2 | 4 | 2 | 0.09% |
| Order | 4 | 6 | 2 | 0.23% |
| Information Theory | 1 | 0 | 1 | 0.06% |
| Linear Algebra | 1 | 8 | 1 | 0.05% |
| Logic | 1 | 2 | 1 | 0.16% |

## Literature

| Kind of work | Distinct works | Share |
|---|---:|---:|
| journal article | 39,196 | 81.8% |
| book | 6,017 | 12.6% |
| book chapter | 1,452 | 3.0% |
| conference paper | 702 | 1.5% |
| other or unspecified | 574 | 1.2% |

### When the cited works were published

| Decade | Distinct works | Share |
|---|---:|---:|
| before 1900 | 94 | 0.2% |
| 1900s | 90 | 0.2% |
| 1910s | 112 | 0.2% |
| 1920s | 229 | 0.5% |
| 1930s | 564 | 1.2% |
| 1940s | 679 | 1.4% |
| 1950s | 1,569 | 3.3% |
| 1960s | 2,995 | 6.3% |
| 1970s | 5,015 | 10.5% |
| 1980s | 5,617 | 11.7% |
| 1990s | 7,888 | 16.5% |
| 2000s | 10,367 | 21.6% |
| 2010s | 9,965 | 20.8% |
| 2020s | 2,730 | 5.7% |

### Most-cited works

| Work | Year | Modules citing | Fields citing | Mostly in |
|---|---:|---:|---:|---|
| Horn & Johnson, *Matrix Analysis* | 2012 | 1,581 | 18 | Linear Algebra |
| Kallenberg, *Foundations of Modern Probability* | 2021 | 1,296 | 10 | Probability |
| Bollobás, *Modern Graph Theory* | 1998 | 1,120 | 6 | Combinatorics |
| Lang, *Algebra* | 2002 | 1,026 | 20 | Linear Algebra |
| Brezis, *Functional Analysis, Sobolev Spaces and Partial Differential Equations* | 2010 | 949 | 8 | Analysis |
| Evans, *Partial Differential Equations* | 2010 | 895 | 7 | Analysis |
| Boucheron et al., *Concentration Inequalities* | 2013 | 893 | 8 | Probability |
| Gilbarg & Trudinger, *Elliptic Partial Differential Equations of Second Order* | 2001 | 872 | 4 | Analysis |
| Bondy & Murty, *Graph Theory* | 2007 | 867 | 5 | Combinatorics |
| Hartshorne, *Algebraic Geometry* | 1977 | 857 | 14 | Algebraic Geometry |
| Matsumura, *Commutative Ring Theory* | 1987 | 821 | 8 | Ring Theory |
| Bogachev, *Measure Theory. Vol. I* | 2007 | 819 | 12 | Measure Theory |
| Grafakos, *Classical Fourier Analysis* | 2014 | 783 | 10 | Analysis |
| Boyd & Vandenberghe, *Convex Optimization* | 2004 | 753 | 12 | Optimization |
| Diestel, *Graph Theory* | 2017 | 733 | 5 | Combinatorics |
| Neukirch, *Algebraic Number Theory* | 1999 | 722 | 8 | Number Theory |
| Rockafellar, *Convex Analysis* | 1970 | 695 | 15 | Optimization |
| Eisenbud, *Commutative algebra* | 1995 | 685 | 10 | Ring Theory |
| Vershynin, *High-Dimensional Probability* | 2018 | 681 | 9 | Probability |
| Diestel, *Graph Theory* | 2025 | 673 | 12 | Combinatorics |

### How closely the Lean statements are said to match their sources

The annotation files link groups of declarations to the literature in 171,052 records and label each link. The labels were assigned by the same automated process that wrote the library.

| Label | Records | Share |
|---|---:|---:|
| close match | 94,071 | 55.0% |
| exact match | 65,950 | 38.6% |
| related | 9,030 | 5.3% |
| narrower than the source | 1,067 | 0.6% |
| broader than the source | 919 | 0.5% |
| other or unlabelled | 15 | 0.0% |

| Kind of record | Records | Share |
|---|---:|---:|
| theorem | 64,316 | 37.6% |
| unspecified | 52,736 | 30.8% |
| definition | 44,008 | 25.7% |
| formalizes | 7,068 | 4.1% |
| conjecture | 1,855 | 1.1% |
| lemma | 464 | 0.3% |

## Named theorems

| Field | Named public theorems | Share of public theorems |
|---|---:|---:|
| Analysis | 62,812 | 10.9% |
| Combinatorics | 20,658 | 6.3% |
| Probability | 29,489 | 13.8% |
| Number Theory | 21,960 | 10.7% |
| Geometry | 18,288 | 10.5% |
| Optimization | 14,721 | 10.8% |
| Algebra | 6,442 | 3.8% |
| Algebraic Geometry | 9,275 | 9.3% |
| Dynamics | 8,074 | 8.3% |
| Group Theory | 5,046 | 5.6% |
| Ring Theory | 6,519 | 7.2% |
| Numerical Analysis | 9,948 | 9.7% |
| Topology | 3,924 | 4.5% |
| Linear Algebra | 6,129 | 7.5% |
| Information Theory | 7,795 | 12.4% |
| Representation Theory | 5,147 | 8.5% |
| Computability | 2,674 | 4.7% |
| Algebraic Topology | 2,609 | 5.3% |
| Statistics | 4,930 | 11.1% |
| Category Theory | 1,224 | 2.3% |
| Measure Theory | 4,623 | 11.7% |
| Order | 1,453 | 2.9% |
| Model Theory | 1,742 | 6.1% |
| Logic | 555 | 1.3% |
| Set Theory | 1,839 | 7.3% |
| Field Theory | 1,666 | 12.3% |
| Knot Theory | 1,275 | 7.9% |
| Data | 308 | 2.5% |
| Low-Dimensional Topology | 555 | 7.1% |
| Condensed | 46 | 2.2% |

### Names that recur most often

Hyphenated eponyms counted over the docstring titles of all named theorems. A name counts once per theorem whose title contains it.

| Name | Named theorems |
|---|---:|
| Cauchy–Schwarz | 456 |
| Hilbert–Schmidt | 259 |
| Monge–Ampère | 195 |
| Gagliardo–Nirenberg | 121 |
| Gauss–Green | 117 |
| Rellich–Kondrachov | 115 |
| Kullback–Leibler | 104 |
| Radon–Nikodym | 103 |
| Moore–Penrose | 94 |
| Arzelà–Ascoli | 93 |
| Hahn–Banach | 91 |
| Hardy–Littlewood | 91 |
| Euler–Lagrange | 88 |
| Littlewood–Paley | 86 |
| Mittag–Leffler | 83 |
| Euler–Maclaurin | 83 |
| Laplace–Beltrami | 78 |
| Azuma–Hoeffding | 75 |
| Artin–Schreier | 70 |
| Riemann–Roch | 70 |
| Riemann–Liouville | 70 |
| Hausdorff–Young | 70 |
| Levi–Civita | 69 |
| Mayer–Vietoris | 69 |
| Courant–Fischer | 69 |

## Dependencies

| Field | Modules importing TauCeti | Mathlib imports per module | PaperLib imports staying in the field | Other fields it imports most |
|---|---:|---:|---:|---|
| Analysis | 54.4% | 4.0 | 92.2% | Geometry (329), Topology (264), Linear Algebra (260) |
| Combinatorics | 20.5% | 3.0 | 88.2% | Linear Algebra (213), Analysis (198), Number Theory (150) |
| Probability | 54.0% | 3.4 | 87.4% | Analysis (711), Statistics (232), Combinatorics (232) |
| Number Theory | 47.0% | 4.8 | 86.7% | Analysis (316), Algebra (168), Ring Theory (136) |
| Geometry | 59.2% | 3.2 | 84.5% | Analysis (468), Topology (208), Algebraic Geometry (103) |
| Optimization | 30.4% | 4.0 | 75.0% | Analysis (792), Probability (99), Linear Algebra (96) |
| Algebra | 33.0% | 3.3 | 84.9% | Ring Theory (167), Group Theory (95), Linear Algebra (56) |
| Algebraic Geometry | 65.0% | 3.1 | 87.7% | Ring Theory (211), Number Theory (121), Linear Algebra (63) |
| Dynamics | 34.2% | 4.2 | 81.0% | Analysis (350), Topology (134), Measure Theory (78) |
| Group Theory | 42.2% | 3.0 | 85.2% | Topology (80), Combinatorics (75), Algebra (67) |
| Ring Theory | 57.2% | 3.9 | 83.1% | Algebra (209), Algebraic Geometry (99), Linear Algebra (56) |
| Numerical Analysis | 31.0% | 3.8 | 74.3% | Analysis (554), Linear Algebra (156), Probability (66) |
| Topology | 35.7% | 2.4 | 85.8% | Algebraic Topology (85), Set Theory (61), Analysis (60) |
| Linear Algebra | 48.2% | 3.2 | 78.6% | Analysis (122), Ring Theory (67), Combinatorics (64) |
| Information Theory | 56.8% | 3.6 | 79.4% | Analysis (158), Probability (128), Linear Algebra (120) |
| Representation Theory | 65.6% | 3.3 | 76.0% | Algebra (93), Combinatorics (90), Ring Theory (83) |
| Computability | 14.4% | 3.5 | 90.4% | Combinatorics (95), Logic (47), Linear Algebra (33) |
| Algebraic Topology | 60.9% | 2.4 | 84.4% | Topology (89), Category Theory (48), Combinatorics (41) |
| Statistics | 51.5% | 4.0 | 57.9% | Probability (478), Analysis (151), Information Theory (86) |
| Category Theory | 35.0% | 3.0 | 89.4% | Algebraic Topology (71), Algebraic Geometry (22), Algebra (21) |
| Measure Theory | 51.0% | 4.0 | 73.6% | Analysis (146), Topology (75), Probability (65) |
| Order | 8.3% | 4.0 | 79.9% | Combinatorics (81), Topology (69), Set Theory (27) |
| Model Theory | 32.1% | 3.0 | 84.1% | Ring Theory (67), Computability (48), Field Theory (29) |
| Logic | 8.1% | 2.6 | 66.4% | Model Theory (100), Computability (74), Order (65) |
| Set Theory | 16.9% | 1.9 | 86.5% | Topology (66), Order (34), Combinatorics (17) |
| Field Theory | 68.2% | 4.5 | 72.5% | Number Theory (37), Ring Theory (33), Algebraic Geometry (25) |
| Knot Theory | 67.7% | 4.3 | 83.8% | Group Theory (25), Algebra (20), Combinatorics (19) |
| Data | 28.4% | 8.2 | 53.6% | Combinatorics (24), Analysis (15), Category Theory (13) |
| Low-Dimensional Topology | 67.9% | 5.4 | 48.1% | Topology (45), Knot Theory (18), Geometry (11) |
| Condensed | 26.7% | 18.7 | 60.7% | Category Theory (9), Analysis (9), Topology (3) |

### Most-imported modules

| Module | Imported by |
|---|---:|
| `PaperLib.Meta.Megatheorem` | 685 |
| `PaperLib.Computability.Complexity.PolynomialTime.Basic` | 234 |
| `PaperLib.Computability.Complexity.PolynomialTime.Composition` | 233 |
| `PaperLib.Optimization.FirstOrder.Smoothness` | 140 |
| `PaperLib.Computability.Complexity.PolynomialTime.ArrayMachine` | 127 |
| `PaperLib.InformationTheory.Entropy.Shannon` | 123 |
| `PaperLib.Probability.StochasticCalculus.ItoIntegral.Elementary` | 122 |
| `PaperLib.Probability.FunctionalLimit.Donsker` | 114 |
| `PaperLib.LinearAlgebra.Matrix.GeneralizedInverse` | 111 |
| `PaperLib.Probability.ProbabilityMassFunction.Basic` | 109 |
| `PaperLib.Probability.CentralLimitTheorem.PolyaSlutsky` | 101 |
| `PaperLib.Combinatorics.SimpleGraph.RootedTree` | 100 |
| `PaperLib.NumberTheory.Analytic.FareyArcs.Defs` | 99 |
| `PaperLib.Probability.GaussianTail.MillsRatio` | 99 |
| `PaperLib.Combinatorics.Domination.Basic` | 92 |

`PaperLib.Meta.Megatheorem` provides the megatheorem command and tags. 83 of the modules that import it neither state a megatheorem nor carry a tagged result, so the import count overstates the reliance on unproved results; the table under [Reliance on unproved results](#reliance-on-unproved-results) counts actual use.

## Caveats recorded in the annotations

Each caveat notes a place where a Lean definition departs from the textbook one. The categories below come from keyword matching on the caveat text and are approximate.

| Kind of caveat | Caveats | Share |
|---|---:|---:|
| returns 0 or a default value outside its natural domain | 8,978 | 40.8% |
| other | 5,293 | 24.0% |
| division, inverse, root or logarithm outside its domain | 4,577 | 20.8% |
| an infimum or supremum that is 0 when unbounded or empty | 1,547 | 7.0% |
| truncated subtraction or a cast between number types | 703 | 3.2% |
| an arbitrary choice (`Classical.choose`, `arbitrary`, `default`) | 610 | 2.8% |
| an infinite sum or integral that is 0 when it does not converge | 200 | 0.9% |
| a limit that is a junk value when it does not exist | 119 | 0.5% |

The twelve fields with the most caveats:

| Field | Caveats | Modules with a caveat | Share of modules |
|---|---:|---:|---:|
| Analysis | 5,798 | 3,269 | 17.3% |
| Probability | 3,221 | 1,907 | 24.4% |
| Combinatorics | 2,743 | 1,600 | 18.7% |
| Number Theory | 1,443 | 888 | 13.6% |
| Geometry | 1,320 | 769 | 15.2% |
| Optimization | 1,100 | 680 | 19.7% |
| Numerical Analysis | 719 | 421 | 19.0% |
| Dynamics | 652 | 418 | 15.1% |
| Information Theory | 605 | 375 | 21.0% |
| Statistics | 522 | 301 | 24.5% |
| Algebra | 424 | 249 | 7.5% |
| Linear Algebra | 408 | 268 | 14.1% |

## Documentation coverage

99.96% of modules open with a header docstring and 88.9% list their main declarations in it. Fields below the overall rate for the second figure:

| Field | Modules with a main-declarations section |
|---|---:|
| Condensed | 77.8% |
| Number Theory | 81.0% |
| Knot Theory | 81.8% |
| Algebraic Geometry | 82.2% |
| Representation Theory | 82.3% |
| Set Theory | 82.6% |
| Probability | 83.3% |
| Category Theory | 84.1% |
| Geometry | 86.5% |
| Low-Dimensional Topology | 87.0% |
| Dynamics | 88.1% |
| Analysis | 88.5% |
