# Min Degree Threshold

Area `PaperLib.Combinatorics.MinDegreeThreshold` of DeepMind's PaperLib: 13 modules, 489 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AndrasfaiCliqueChromatic` | 11 | General Andrásfai–Erdős–Sós Theorem and Hajnal–Kneser Clique Chromatic Thresholds |
| `ApproxHom` | 10 | Approximate Graph Homomorphisms and Fox–Zhao's Triangle Theorem |
| `Basic` | 134 | Minimum-Degree Thresholds Beyond Bounded Colourability: Canonical Thresholds and Inequalities |
| `BehrendCliqueRemoval` | 2 | Behrend-Boosted Clique Lower Bound on Polynomial Removal |
| `BipartiteRemoval` | 1 | Non-Bipartite Behrend Barrier for Polynomial Graph Removal at Zero Minimum Degree |
| `BipartiteSupersaturation` | 1 | Bipartite Supersaturation and Polynomial Graph Removal at Zero Minimum Degree |
| `ChromaticProfile` | 97 | Chromatic Profiles of Graphs and Graph Families |
| `CliqueBlowupVC` | 16 | Clique VC-Dimension Reduction, Haussler–Turán Partitions, and Bounded Blow-Up Quotients |
| `CliqueExtremalJoins` | 23 | Extremal Clique Joins and Exact Minimum-Degree Thresholds for Cliques |
| `CliqueRemovalThreshold` | 6 | Fox–Wigderson Clique Removal Threshold Theorem |
| `Conjectures` | 51 | Minimum-Degree Threshold Formulas, Second-Order Codegree, and Canonical Open Conjectures |
| `NeighborhoodVC` | 54 | Neighborhood VC-Dimension, Maximal `H`-Free Graphs, and Decomposition Families |
| `Removal` | 83 | Minimum-Degree Removal Lemma Thresholds |

### General Andrásfai–Erdős–Sós Theorem and Hajnal–Kneser Clique Chromatic Thresholds

`PaperLib.Combinatorics.MinDegreeThreshold.AndrasfaiCliqueChromatic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/AndrasfaiCliqueChromatic.lean) · 11 public theorems · 2 definitions · 939 lines

This module establishes the standard Lean axioms extremal degree and chromatic-threshold theory for cliques:

1. **Turán minimum-degree bound for `K_m`-free graphs**: every finite nonempty `K_m`-free graph `G` (`1 ≤ m`) has a vertex `u` satisfying `(m - 1) * G.degree u ≤ (m - 2) * Fintype.card V`, hence `(m - 1) * G.minDegree ≤ (m - 2) * Fintype.card V`.
2. **General Andrásfai–Erdős–Sós theorem for all cliques**: every finite `K_{r + 1}`-free graph `G` (`1 ≤ r`) with `((3 * r - 4) / (3 * r - 1)) * Fintype.card V < G.minDegree` is `r`-colorable (equivalently, every `K_s`-free graph with `2 ≤ s` and `((3 * s - 7) / (3 * s - 4)) * Fintype.card V < G.minDegree` is `(s - 1)`-colorable), yielding the upper bound `δ_χ(K_s) ≤ (3 * s - 7) / (3 * s - 4)` (`3 ≤ s`) and sharpness at `cycleGraph 5`.
3. **Hajnal–Kneser chromatic-threshold lower bound**: joining Kneser graphs `KG(Fin m, k)` embedded into a triangle-free dense bipartite scaffold with balanced complete `(s - 3)`-partite Turán graphs shows that no `α < (2 * s - 5) / (2 * s - 3)` is chromatically admissible for `K_s` (`3 ≤ s`), whence `(2 * s - 5) / (2 * s - 3) ≤ δ_χ(K_s)` and `1 / 3 ≤ δ_χ(K_3)`.

**Main declarations**

- `SimpleGraph.exists_degree_mul_le_of_free_top_fin`, `SimpleGraph.minDegree_mul_le_of_free_top_fin`: Turán minimum-degree bound for `K_m`-free graphs.
- `SimpleGraph.colorable_of_free_top_fin_of_minDegree_gt`, `SimpleGraph.colorable_sub_one_of_free_top_fin_of_minDegree_gt`, `SimpleGraph.andrasfai_erdos_sos_cliques`, `SimpleGraph.chromaticThreshold_top_fin_le`: general Andrásfai–Erdős–Sós theorem for cliques and resulting chromatic-threshold upper bound.
- `SimpleGraph.free_top_fin_three_cycleGraph_five`, `SimpleGraph.not_colorable_two_cycleGraph_five` (reusing `SimpleGraph.minDegree_cycleGraph_five` from `PaperLib.Combinatorics.ExtremalGraphTheory.TriangleStability`): sharpness of the `(3 * s - 7) / (3 * s - 4)` bound at `s = 3` (`cycleGraph 5`).
- `SimpleGraph.not_isChromaticAdmissible_top_fin_of_lt`, `SimpleGraph.chromaticThreshold_top_fin_ge`, `SimpleGraph.one_third_le_chromaticThreshold_top_fin_three`: Hajnal–Kneser chromatic-threshold lower bound for all cliques `K_s` (`3 ≤ s`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for general Andrasfai-Erdos-Sos theorem and Hajnal-Kneser clique chromatic thresholds. (11 declarations; Andrásfai, Erdős & Sós 1974; Erdős & Simonovits 1973)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bollobás 1979](https://doi.org/10.1007/978-1-4612-9967-7), *Graph Theory*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*; [Erdős & Simonovits 1973](https://doi.org/10.1016/0012-365x(73)90126-x), *On a valence problem in extremal graph theory*


### Approximate Graph Homomorphisms and Fox–Zhao's Triangle Theorem

`PaperLib.Combinatorics.MinDegreeThreshold.ApproxHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/ApproxHom.lean) · 10 public theorems · 3 definitions · 404 lines

This module defines $\varepsilon$-approximate graph homomorphisms on finite simple graphs and proves the Fox–Zhao approximate homomorphism theorem for triangle-free graphs via Szemerédi's regularity lemma and the $3$-clique counting lemma, together with exact sharpness at $\varepsilon = 0$ via Erdős high-chromatic triangle-free graphs.

**Main declarations**

- `SimpleGraph.HasApproxHom`: predicate asserting that a finite simple graph `G` admits a vertex map `f : V → W` into `F` under which at most `ε * |V|^2` edges of `G` fail to map to edges of `F`.
- `SimpleGraph.hasApproxHom_def`, `SimpleGraph.hasApproxHom_iff`: definitional unfolding and `Iff` characterization of `SimpleGraph.HasApproxHom`.
- `SimpleGraph.HasApproxHom.of_hom`, `SimpleGraph.HasApproxHom.mono`, `SimpleGraph.HasApproxHom.congr`: exact-homomorphism inclusion, tolerance monotonicity, and isomorphism invariance.
- `SimpleGraph.exists_triangleFree_approxHom`, `SimpleGraph.foxZhao_approxHom_triangle`: **Fox–Zhao approximate homomorphism theorem** — for every `ε > 0`, there exists a finite triangle-free simple graph `F` on `Fin m` to which every finite triangle-free simple graph admits an `ε`-approximate homomorphism.
- `SimpleGraph.hasApproxHom_top_fin_two_zero`, `SimpleGraph.not_hasApproxHom_top_fin_two_bot_zero`, `SimpleGraph.not_hasApproxHom_top_fin_three_zero`: basic examples and sharpness showing that `ε > 0` cannot be strengthened to `ε = 0` in Fox–Zhao's theorem.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for approximate graph homomorphisms and regularity-based triangle-free approximate homomorphism bounds. (10 declarations; Łuczak 2006; Thomassen 2002; Brandt 1999)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Łuczak 2006](https://doi.org/10.1007/s00493-006-0028-8), *On The Structure Of Triangle-Free Graphs Of Large Minimum Degree*; [Thomassen 2002](https://doi.org/10.1007/s00493-002-0009-5), *On the Chromatic Number of Triangle-Free Graphs of Large Minimum Degree*; [Brandt 1999](https://doi.org/10.1017/s0963548399003831), *On the Structure of Dense Triangle-Free Graphs*


### Minimum-Degree Thresholds Beyond Bounded Colourability: Canonical Thresholds and Inequalities

`PaperLib.Combinatorics.MinDegreeThreshold.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/Basic.lean) · 134 public theorems · 21 definitions · 1,210 lines

Flags: 9 formalization caveats

This module defines the nine canonical minimum-degree threshold parameters for `H`-free graphs and proves their universal (under standard Lean axioms) inequalities, monotonicity laws, diagonal identities, threshold spectra, accumulation-point equivalence, exact `K_2` evaluations, and Andrásfai-graph lower-bound witnesses.

**Main declarations**

- `SimpleGraph.IsChromaticAdmissible`, `SimpleGraph.chromaticThreshold` (`δ_χ(H)`), and `SimpleGraph.isChromaticAdmissible_iff_chromaticNumber`.
- `SimpleGraph.IsHomAdmissible`, `SimpleGraph.homThreshold` (`δ_hom(H)`), and `SimpleGraph.homThreshold_eq_sInf_pos` (`sInf {α ≥ 0 | ...} = sInf {α > 0 | ...}`).
- `SimpleGraph.IsFamilyHomAdmissible`, `SimpleGraph.familyHomThreshold` (`δ_hom(ℱ)`).
- `SimpleGraph.IsAsymHomAdmissible`, `SimpleGraph.asymHomThreshold` (`δ_hom(ℱ₁; ℱ₂)`).
- `SimpleGraph.IsVCChromaticAdmissible`, `SimpleGraph.vcChromaticThreshold` (`δ_χ^VC(H)`).
- `SimpleGraph.IsVCHomAdmissible`, `SimpleGraph.vcHomThreshold` (`δ_hom^VC(H)`).
- `SimpleGraph.IsVCAsymHomAdmissible`, `SimpleGraph.vcAsymHomThreshold` (`δ_hom^VC(ℱ₁; ℱ₂)`).
- `SimpleGraph.IsVCAdmissible`, `SimpleGraph.vcThreshold` (`δ_VC(H)`).
- `SimpleGraph.IsBlowupAdmissible`, `SimpleGraph.blowupThreshold` (`δ_B(H)`).
- Universal inequalities (`chromaticThreshold_le_homThreshold`, `homThreshold_le_blowupThreshold`, `vcThreshold_le_blowupThreshold`, `vcChromaticThreshold_le_chromaticThreshold`, `vcHomThreshold_le_homThreshold`, `vcChromaticThreshold_le_vcHomThreshold`, `chromaticThreshold_le_max_vcThreshold_vcChromaticThreshold`, `homThreshold_le_max_vcThreshold_vcHomThreshold`), subgraph monotonicity (`chromaticThreshold_mono`, `vcChromaticThreshold_mono`), diagonal identities (`familyHomThreshold_singleton`, `asymHomThreshold_self`, `vcAsymHomThreshold_singleton_self`, `vcAsymHomThreshold_anti_right`), spectra (`thresholdSpectrum`, `thresholdSpectrumAt`, `IsSpectrumAccumPoint`, `isSpectrumAccumPoint_iff_accPt`), exact `K_2` evaluations, and Andrásfai-graph witnesses (`not_isBlowupAdmissible_top_fin_three_one_third`, `one_third_le_blowupThreshold_top_fin_three`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for canonical minimum-degree threshold parameters, universal inequalities, monotonicity, and threshold spectra. (134 declarations; Erdős & Simonovits 1973; Andrásfai, Erdős & Sós 1974; Łuczak 2006; Haussler 1995)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Erdős & Simonovits 1973](https://doi.org/10.1016/0012-365x(73)90126-x), *On a valence problem in extremal graph theory*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*; [Łuczak 2006](https://doi.org/10.1007/s00493-006-0028-8), *On The Structure Of Triangle-Free Graphs Of Large Minimum Degree*; [Haussler 1995](https://doi.org/10.1016/0097-3165(95)90052-7), *Sphere packing numbers for subsets of the Boolean n-cube with bounded Vapnik-Chervonenkis dimension*


### Behrend-Boosted Clique Lower Bound on Polynomial Removal

`PaperLib.Combinatorics.MinDegreeThreshold.BehrendCliqueRemoval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/BehrendCliqueRemoval.lean) · 2 public theorems · 7 definitions · 914 lines

This module establishes the super-polynomial Behrend-type lower bound for the Fox–Wigderson clique removal theorem: for every integer $r \ge 3$ and every density $\gamma < (2r - 5) / (2r - 3)$, `γ` is not polynomial-removal admissible for `K_r`, whence \[ \frac{2r - 5}{2r - 3} \le \delta_{\mathrm{poly\text{-}rem}}(K_r). \]

**Main declarations**

- `SimpleGraph.not_isPolyRemovalAdmissible_top_fin_of_lt`: no `γ < (2r - 5) / (2r - 3)` is polynomial-removal admissible for `⊤ : SimpleGraph (Fin r)` (`3 ≤ r`).
- `SimpleGraph.le_polyRemovalThreshold_top_fin`: lower bound `(2r - 5) / (2r - 3) ≤ (⊤ : SimpleGraph (Fin r)).polyRemovalThreshold` (`3 ≤ r`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Behrend-type super-polynomial lower bounds for clique polynomial removal thresholds. (2 declarations; Behrend 1946; Fox & Wigderson 2022; Alon 2002)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Behrend 1946](https://doi.org/10.1073/pnas.32.12.331), *On Sets of Integers Which Contain No Three Terms in Arithmetical Progression*; [Fox & Wigderson 2022](https://doi.org/10.1002/jgt.22891), *Minimum degree and the graph removal lemma*; [Alon 2002](https://doi.org/10.1002/rsa.10056), *Testing subgraphs in large graphs*


### Non-Bipartite Behrend Barrier for Polynomial Graph Removal at Zero Minimum Degree

`PaperLib.Combinatorics.MinDegreeThreshold.BipartiteRemoval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/BipartiteRemoval.lean) · 1 public theorems · 4 definitions · 791 lines

This module proves the reverse direction of Alon's (2002) bipartite characterization of unrestricted polynomial graph removal (`γ = 0`) on canonical `SimpleGraph` carriers under standard Lean axioms: no finite non-`2`-colorable simple graph `H` satisfies `H.IsPolyRemovalAdmissible 0`.

**Main declarations**

- `SimpleGraph.not_isPolyRemovalAdmissible_zero_of_not_colorable_two`: `¬ H.Colorable 2 → ¬ H.IsPolyRemovalAdmissible 0` for every finite simple graph `H`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for non-bipartite Behrend barrier for unrestricted polynomial graph removal at zero minimum degree. (1 declaration; Alon 2002; Behrend 1946)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Alon 2002](https://doi.org/10.1002/rsa.10056), *Testing subgraphs in large graphs*; [Behrend 1946](https://doi.org/10.1073/pnas.32.12.331), *On Sets of Integers Which Contain No Three Terms in Arithmetical Progression*


### Bipartite Supersaturation and Polynomial Graph Removal at Zero Minimum Degree

`PaperLib.Combinatorics.MinDegreeThreshold.BipartiteSupersaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/BipartiteSupersaturation.lean) · 1 public theorems · 0 definitions · 608 lines

This module proves the forward direction of Alon's (2002) bipartite characterization of unrestricted polynomial graph removal (`γ = 0`) on canonical `SimpleGraph` carriers under standard Lean axioms: every finite `2`-colorable simple graph `H` on a nonempty vertex set satisfies `H.IsPolyRemovalAdmissible 0`.

**Main declarations**

- `SimpleGraph.isPolyRemovalAdmissible_zero_of_colorable_two`: `H.Colorable 2 → H.IsPolyRemovalAdmissible 0` for every finite simple graph `H` on a nonempty vertex set `W`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for bipartite supersaturation and the forward direction of Alon's polynomial graph removal characterization. (1 declaration; Alon 2002; Erdős & Simonovits 1982)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Alon 2002](https://doi.org/10.1002/rsa.10056), *Testing subgraphs in large graphs*; [Erdős & Simonovits 1982](https://doi.org/10.1007/bf02579234), *Compactness results in extremal graph theory*


### Chromatic Profiles of Graphs and Graph Families

`PaperLib.Combinatorics.MinDegreeThreshold.ChromaticProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/ChromaticProfile.lean) · 97 public theorems · 7 definitions · 949 lines

Flags: 3 formalization caveats

This module develops the Erdős–Simonovits chromatic profile `δ_χ(H, c)` for single forbidden graphs, together with the family chromatic profile `δ_χ(ℱ, c)`, family chromatic threshold `δ_χ(ℱ)`, and family chromatic number `χ(ℱ)` for families of finite graphs. Under standard Lean axioms, we prove monotonicity, isomorphism invariance, characterization criteria for upper and lower bounds, exact infimum identities relating chromatic thresholds to chromatic profiles, universal comparison with homomorphism thresholds, the Erdős–Stone–Simonovits sub-chromatic profile theorem (`δ_χ(ℱ, c) = 1 - 1 / r` when `χ(ℱ) = r + 1` and `c < r`), bipartite vanishing, and concrete exact evaluations on cliques and odd-cycle families.

**Main declarations**

- `SimpleGraph.IsColorableAtAdmissible`, `SimpleGraph.chromaticProfile` (`δ_χ(H, c)`), `SimpleGraph.chromaticThreshold_le_chromaticProfile`, and `SimpleGraph.chromaticThreshold_eq_iInf_chromaticProfile`.
- Upper- and lower-bound criteria (`SimpleGraph.chromaticProfile_le_of_isColorableAtAdmissible`, `SimpleGraph.chromaticProfile_le_of_forall_pos_add`, `SimpleGraph.le_chromaticProfile_of_not_isColorableAtAdmissible`, `SimpleGraph.le_chromaticProfile_of_forall_lt`, `SimpleGraph.le_chromaticProfile_of_frequently_not_colorable`).
- `SimpleGraph.IsFamilyColorableAtAdmissible`, `SimpleGraph.familyChromaticProfile` (`δ_χ(ℱ, c)`), `SimpleGraph.IsFamilyChromaticAdmissible`, `SimpleGraph.familyChromaticThreshold` (`δ_χ(ℱ)`), and `SimpleGraph.familyChromaticThreshold_le_familyHomThreshold`.
- `SimpleGraph.familyChromaticNumber` (`χ(ℱ)`), attainment lemmas on `ℕ∞`, the Erdős–Stone–Simonovits sub-chromatic profile theorems (`SimpleGraph.familyChromaticProfile_eq_one_sub_inv_of_lt`, `SimpleGraph.chromaticProfile_eq_one_sub_inv_of_lt`), bipartite vanishing (`SimpleGraph.chromaticProfile_eq_zero_of_colorable_two`), and exact evaluations on `K_2`, `K_{r+1}`, `K_3`, and `oddCycleFamily`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Erdos-Simonovits chromatic profiles for single forbidden graphs and graph families. (97 declarations; Erdős & Simonovits 1973; Brandt 1999; Balogh, Butterfield, Hu et al. 2015)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Erdős & Simonovits 1973](https://doi.org/10.1016/0012-365x(73)90126-x), *On a valence problem in extremal graph theory*; [Brandt 1999](https://doi.org/10.1017/s0963548399003831), *On the Structure of Dense Triangle-Free Graphs*; [Balogh, Butterfield, Hu et al. 2015](https://doi.org/10.1017/s0963548315000061), *On the Chromatic Thresholds of Hypergraphs*


### Clique VC-Dimension Reduction, Haussler–Turán Partitions, and Bounded Blow-Up Quotients

`PaperLib.Combinatorics.MinDegreeThreshold.CliqueBlowupVC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/CliqueBlowupVC.lean) · 16 public theorems · 3 definitions · 1,250 lines

This module establishes the upper-bound and structural standard Lean axioms minimum-degree threshold theory for complete graphs `K_s` (`(⊤ : SimpleGraph (Fin s))`, `3 ≤ s`):

1. **Weighted diamond replacement (`3 ≤ s`)**: for non-adjacent distinct vertices `u ≠ w` sharing an `(s - 2)`-clique `z` in a `K_s`-free graph `G` with `((2 * s - 5) / (2 * s - 3) + ε) * Fintype.card V ≤ G.minDegree`, each coordinate replacement set `C_i` (`SimpleGraph.cliqueReplacementSet`) has cardinality at least `(2 * s - 3) * ε * Fintype.card V`.
2. **VC-dimension reduction above `(2s - 5) / (2s - 3)`**: combining Erdős–Szekeres Ramsey extraction on shattered sets (`SimpleGraph.exists_subset_isNClique_or_isNIndepSet_of_choose_le`, derived from `SimpleGraph.exists_isNClique_or_isNIndepSet_of_choose_le`) with `(s - 2)`-fold clique supersaturation in non-edge common neighborhoods of maximal `K_s`-free graphs (`SimpleGraph.card_cliqueFinset_common_ge`) proves `SimpleGraph.isVCAdmissible_top_fin_of_lt` and `SimpleGraph.vcThreshold_top_fin_le`.
3. **Haussler–Turán colouring and bounded blow-up quotients (`3 ≤ s`)**: combining Haussler's neighborhood partition, Turán's theorem on common neighborhoods, and coordinate-by-coordinate diamond replacement proves `SimpleGraph.vcChromaticThreshold_top_fin_le`, `SimpleGraph.isBlowupAdmissible_top_fin_of_lt`, and `SimpleGraph.blowupThreshold_top_fin_le`.

**Main declarations**

- `SimpleGraph.cliqueReplacementSet`, `SimpleGraph.card_cliqueReplacementSet_ge`: weighted diamond replacement set and lower bound (`3 ≤ s`).
- `SimpleGraph.exists_subset_isNClique_or_isNIndepSet_of_choose_le`: Erdős–Szekeres two-color Ramsey lemma on finite vertex subsets.
- `SimpleGraph.card_cliqueFinset_common_ge`, `SimpleGraph.isVCAdmissible_top_fin_of_lt`, `SimpleGraph.vcThreshold_top_fin_le`: `(s - 2)`-clique supersaturation, unconditional VC-admissibility, and VC-threshold upper bound for `K_s` (`3 ≤ s`).
- `SimpleGraph.not_adj_of_card_symmDiff_neighborFinset_le`, `SimpleGraph.isVCChromaticAdmissible_top_fin_of_lt`, `SimpleGraph.vcChromaticThreshold_top_fin_le`: Haussler–Turán independent-fiber lemma and VC-bounded chromatic-threshold upper bound `(s - 3) / (s - 2)` for `K_s` (`3 ≤ s`).
- `SimpleGraph.cliqueBlowupBound`, `SimpleGraph.exists_isBlowup_top_fin_of_isMaximalFree`, `SimpleGraph.isBlowupAdmissible_top_fin_of_lt`, `SimpleGraph.blowupThreshold_top_fin_le`: bounded blow-up quotient structure theorem, blow-up admissibility, and blow-up threshold upper bound for `K_s` (`3 ≤ s`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for weighted diamond replacement, clique VC-dimension reduction, Haussler-Turan partitions, and bounded blow-up quotients. (16 declarations; Haussler 1995; Brönnimann & Goodrich 1995; Andrásfai, Erdős & Sós 1974)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Haussler 1995](https://doi.org/10.1016/0097-3165(95)90052-7), *Sphere packing numbers for subsets of the Boolean n-cube with bounded Vapnik-Chervonenkis dimension*; [Brönnimann & Goodrich 1995](https://doi.org/10.1007/bf02570718), *Almost optimal set covers in finite VC-dimension*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*


### Extremal Clique Joins and Exact Minimum-Degree Thresholds for Cliques

`PaperLib.Combinatorics.MinDegreeThreshold.CliqueExtremalJoins` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/CliqueExtremalJoins.lean) · 23 public theorems · 3 definitions · 1,056 lines

This module completes the unconditional evaluation (under standard Lean axioms) of the minimum-degree thresholds of complete graphs `K_s` (`(⊤ : SimpleGraph (Fin s))` for `3 ≤ s`):

1. **Exact chromatic, homomorphism, and blow-up thresholds of `K_s` (`3 ≤ s`)**: combining the Hajnal–Kneser lower bound `chromaticThreshold_top_fin_ge`, the universal chain `δ_χ(K_s) ≤ δ_hom(K_s) ≤ δ_B(K_s)`, and the bounded blow-up quotient upper bound `blowupThreshold_top_fin_le` yields `δ_χ(K_s) = δ_hom(K_s) = δ_B(K_s) = (2s - 5) / (2s - 3)` (equal to `1 / 3` at `s = 3`).
2. **Andrásfai–Turán complete joins and exact VC-bounded homomorphism threshold `δ_hom^VC(K_s)`**: forming the complete join `SimpleGraph.andrasfaiJoinTuranGraph s d` of `andrasfaiGraph d` with the balanced `(s - 3)`-partite Turán graph of part size `2d - 1` produces `K_s`-free regular graphs of order `(2s - 3)d - (s - 2)`, degree `(2s - 5)d - (s - 3)`, VC-dimension at most `(s - 3) + 3`, and minimum target order `≥ 3d - 1` under homomorphisms into `K_s`-free graphs, proving `δ_hom^VC(K_s) = (2s - 5) / (2s - 3)` (`3 ≤ s`).
3. **Erdős–Hajnal shift-graph joins and exact VC-bounded chromatic threshold `δ_χ^VC(K_s)`**: embedding the finite shift graph `SimpleGraph.finShiftGraph N` into the partial complete join `SimpleGraph.shiftJoinTuranGraph s N M` with an `(s - 2)`-partite Turán graph refutes VC-chromatic admissibility below `(s - 3) / (s - 2)` for `s ≥ 4`, proving `δ_χ^VC(K_s) = (s - 3) / (s - 2)` for all `3 ≤ s` and `δ_χ^VC(K_3) = 0`.

**Main declarations**

- `SimpleGraph.chromaticThreshold_top_fin`, `SimpleGraph.homThreshold_top_fin`, `SimpleGraph.blowupThreshold_top_fin`, `SimpleGraph.chromaticThreshold_top_fin_three`, `SimpleGraph.homThreshold_top_fin_three`, `SimpleGraph.blowupThreshold_top_fin_three`: exact evaluations `(2s - 5) / (2s - 3)` (`3 ≤ s`) and `1 / 3` (`s = 3`).
- `SimpleGraph.andrasfaiJoinTuranGraph`, `SimpleGraph.injective_of_hom_andrasfaiGraph`, `SimpleGraph.not_isVCHomAdmissible_top_fin`, `SimpleGraph.vcHomThreshold_top_fin`, `SimpleGraph.vcHomThreshold_top_fin_three`: Andrásfai–Turán extremal join and exact evaluation of `δ_hom^VC(K_s)` (`3 ≤ s`).
- `SimpleGraph.finShiftGraph`, `SimpleGraph.shiftJoinTuranGraph`, `SimpleGraph.not_isVCChromaticAdmissible_top_fin_of_lt`, `SimpleGraph.vcChromaticThreshold_top_fin`, `SimpleGraph.vcChromaticThreshold_top_fin_three`: Erdős–Hajnal shift-graph join and exact evaluation of `δ_χ^VC(K_s)` (`3 ≤ s`).

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for extremal clique joins and exact chromatic, homomorphism, and blow-up minimum-degree thresholds for cliques. (41 declarations; Erdős & Simonovits 1973; Andrásfai, Erdős & Sós 1974; Łuczak 2006)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bollobás 1979](https://doi.org/10.1007/978-1-4612-9967-7), *Graph Theory*; [Erdős & Simonovits 1973](https://doi.org/10.1016/0012-365x(73)90126-x), *On a valence problem in extremal graph theory*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*; [Łuczak 2006](https://doi.org/10.1007/s00493-006-0028-8), *On The Structure Of Triangle-Free Graphs Of Large Minimum Degree*


### Fox–Wigderson Clique Removal Threshold Theorem

`PaperLib.Combinatorics.MinDegreeThreshold.CliqueRemovalThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/CliqueRemovalThreshold.lean) · 6 public theorems · 2 definitions · 634 lines

This module completes the proof of the Fox–Wigderson clique removal threshold theorem determining the exact polynomial-removal, linear-removal, and popular-edge minimum-degree thresholds of every complete graph $K_r$ (`⊤ : SimpleGraph (Fin r)`) for $r \ge 3$: \[ \delta_{\mathrm{poly\text{-}rem}}(K_r) = \delta_{\mathrm{lin\text{-}rem}}(K_r) = \delta_{\mathrm{pop\text{-}edge}}(K_r) = \frac{2r - 5}{2r - 3}. \]

**Main declarations**

- `SimpleGraph.isPopularEdgeAdmissible_top_fin_of_gt`, `SimpleGraph.popularEdgeThreshold_top_fin_le`: upper bound $\delta_{\mathrm{pop\text{-}edge}}(K_r) \le (2r - 5) / (2r - 3)$ for $r \ge 3$.
- `SimpleGraph.polyRemovalThreshold_top_fin_eq`, `SimpleGraph.linRemovalThreshold_top_fin_eq`, `SimpleGraph.popularEdgeThreshold_top_fin_eq`: **Fox–Wigderson clique removal threshold theorem**.
- `SimpleGraph.polyRemovalThreshold_top_fin_three`: specialization $\delta_{\mathrm{poly\text{-}rem}}(K_3) = 1 / 3$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for Fox-Wigderson clique removal threshold theorem determining polynomial-removal, linear-removal, and popular-edge thresholds. (6 declarations; Fox & Wigderson 2022; Alon 2002; Andrásfai, Erdős & Sós 1974)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Fox & Wigderson 2022](https://doi.org/10.1002/jgt.22891), *Minimum degree and the graph removal lemma*; [Alon 2002](https://doi.org/10.1002/rsa.10056), *Testing subgraphs in large graphs*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*


### Minimum-Degree Threshold Formulas, Second-Order Codegree, and Canonical Open Conjectures

`PaperLib.Combinatorics.MinDegreeThreshold.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/Conjectures.lean) · 51 public theorems · 18 definitions · 746 lines

Flags: 1 formalization caveat · states conjecture(s)

This module collects standard Lean axioms structural formulas, second-order non-edge codegree invariants, and canonical open conjectures and problems for minimum-degree thresholds of simple graphs:

1. **Structural threshold value formulas**:
- `SimpleGraph.vcAsymCliqueValue`: the exact interpolation fraction `((s - 3)(t - s + 2) + 1) / ((s - 2)(t - s + 2) + 1)` for VC-bounded asymmetric clique homomorphism thresholds, together with diagonal evaluation, strict antitonicity in `t`, and convergence to `(s - 3) / (s - 2)`.
- `SimpleGraph.vcCompleteTripartiteValue`: the three-branch value formula for the VC threshold of complete tripartite graphs `K_{a, b, c}`.
- `SimpleGraph.gjsThreeChromaticLinRemovalValue`: the Gishboliner–Jin–Sudakov three-case linear-removal value (`1 / 2`, `1 / 3`, or `1 / 4`), together with exhaustiveness and mutual exclusivity of the three structural cases and evaluations on `cycleGraph 5` and `K_3`.
2. **Second-order non-edge codegree and defective non-edges**:
- `SimpleGraph.HasMinNonEdgeCodegreeGt` and `SimpleGraph.minNonEdgeCodegree` (`δ_2^∘(G)`), with the maximal `K_3`-free common-neighbor lower bound `SimpleGraph.three_mul_minDegree_le_card_add_commonNeighbors`.
- `SimpleGraph.defectiveNonEdges` (`D_τ(G)`) and `SimpleGraph.nonEdgeCodegreeFamily` (`𝒩_2^∘(G)`), with maximal `K_3`-free vanishing above `1 / 3 + τ / 3` and concrete witnesses.
3. **Canonical open conjectures and open problems**:
- `SimpleGraph.OddCycleHomExactProblem`, `SimpleGraph.GhwAsymmetricOddCyclesConjecture`, `SimpleGraph.VCHomStrictSeparationProblem`, `SimpleGraph.VCVsChromaticProblem`, `SimpleGraph.VCVsHomProblem`, `SimpleGraph.BlowupAccumulationEndpointsConjecture`, `SimpleGraph.BlowupSpectrumIntervalConjecture`, `SimpleGraph.MoreValuesPolyRemovalThreeChromaticProblem`, `SimpleGraph.FoxWigdersonFourThresholdsDistinctConjecture`, `SimpleGraph.RobustSecondOrderBlowupQuestion`, and `SimpleGraph.AllNonTautologicalThresholdsDistinctQuestion`, together with standard Lean axioms structural deductions among them.

**Main declarations**

- `SimpleGraph.vcAsymCliqueValue`, `SimpleGraph.vcAsymCliqueValue_self`, `SimpleGraph.vcAsymCliqueValue_strictAnti`, `SimpleGraph.tendsto_vcAsymCliqueValue`.
- `SimpleGraph.vcCompleteTripartiteValue`, `SimpleGraph.vcCompleteTripartiteValue_middle`.
- `SimpleGraph.gjsThreeChromaticLinRemovalValue`, `SimpleGraph.gjs_three_cases_exhaustive_exclusive`, `SimpleGraph.gjsThreeChromaticLinRemovalValue_cycleGraph_five`, `SimpleGraph.gjsThreeChromaticLinRemovalValue_top_fin_three`.
- `SimpleGraph.HasMinNonEdgeCodegreeGt`, `SimpleGraph.minNonEdgeCodegree`, `SimpleGraph.lt_minNonEdgeCodegree_iff`, `SimpleGraph.three_mul_minDegree_le_card_add_commonNeighbors`, `SimpleGraph.defectiveNonEdges`, `SimpleGraph.defectiveNonEdges_eq_empty_of_isMaximalFree_top_fin_three`, `SimpleGraph.nonEdgeCodegreeFamily`.
- `SimpleGraph.OddCycleHomExactProblem`, `SimpleGraph.GhwAsymmetricOddCyclesConjecture`, `SimpleGraph.VCHomStrictSeparationProblem`, `SimpleGraph.VCVsChromaticProblem`, `SimpleGraph.VCVsHomProblem`, `SimpleGraph.BlowupAccumulationEndpointsConjecture`, `SimpleGraph.BlowupSpectrumIntervalConjecture`, `SimpleGraph.MoreValuesPolyRemovalThreeChromaticProblem`, `SimpleGraph.FoxWigdersonFourThresholdsDistinctConjecture`, `SimpleGraph.RobustSecondOrderBlowupQuestion`, `SimpleGraph.AllNonTautologicalThresholdsDistinctQuestion`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for structural threshold value formulas, second-order non-edge codegree invariants, and open conjectures on minimum-degree thresholds. (51 declarations; Allen, Böttcher, Griffiths et al. 2013; Ebsen & Schacht 2020; Fox & Wigderson 2022; Haussler 1995)
- *conjecture, exact match* — Open problem asking whether the Ebsen-Schacht upper bound 1/(2k - 1) is exact for every odd cycle homomorphism threshold. (1 declaration; Ebsen & Schacht 2020; Letzter & Snyder 2018)
- *conjecture, exact match* — Conjecture that an odd-girth gap of two collapses the asymmetric odd-cycle family homomorphism threshold to zero. (1 declaration; Ebsen & Schacht 2020; Letzter & Snyder 2018; Łuczak 2006)
- *conjecture, exact match* — Open problem asking whether some finite graph has VC-bounded homomorphism threshold strictly below its classical homomorphism threshold. (1 declaration; Allen, Böttcher, Griffiths et al. 2013; Ebsen & Schacht 2020; Haussler 1995)
- *conjecture, exact match* — Open problem asking whether chromatic threshold is bounded above by VC threshold for all finite graphs of chromatic number at least 3. (1 declaration; Allen, Böttcher, Griffiths et al. 2013; Haussler 1995)
- *conjecture, exact match* — Open problem asking whether homomorphism threshold is bounded above by VC threshold for all finite graphs of chromatic number at least 3. (1 declaration; Ebsen & Schacht 2020; Haussler 1995)
- *conjecture, exact match* — Conjecture that (m - 1)/m is an accumulation point of the non-bipartite blow-up threshold spectrum for every m at least 2. (1 declaration; Allen, Böttcher, Griffiths et al. 2013; Erdős & Simonovits 1973)
- *conjecture, exact match* — Conjecture that the blow-up threshold spectrum contains every rational in some non-degenerate subinterval of (0, 1]. (1 declaration; Allen, Böttcher, Griffiths et al. 2013; Erdős & Simonovits 1973)
- … 4 more in `data/results.jsonl.gz`

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Allen, Böttcher, Griffiths et al. 2013](https://doi.org/10.1016/j.aim.2012.11.016), *The chromatic thresholds of graphs*; [Ebsen & Schacht 2020](https://doi.org/10.1007/s00493-019-3920-8), *Homomorphism Thresholds for Odd Cycles*; [Fox & Wigderson 2022](https://doi.org/10.1002/jgt.22891), *Minimum degree and the graph removal lemma*; [Haussler 1995](https://doi.org/10.1016/0097-3165(95)90052-7), *Sphere packing numbers for subsets of the Boolean n-cube with bounded Vapnik-Chervonenkis dimension*; [Letzter & Snyder 2018](https://doi.org/10.1002/jgt.22369), *The homomorphism threshold of {C3, C5}-free graphs*; [Łuczak 2006](https://doi.org/10.1007/s00493-006-0028-8), *On The Structure Of Triangle-Free Graphs Of Large Minimum Degree*; [Erdős & Simonovits 1973](https://doi.org/10.1016/0012-365x(73)90126-x), *On a valence problem in extremal graph theory*; [Gishboliner, Jin & Sudakov 2024](https://doi.org/10.1016/j.jctb.2024.01.003), *The minimum degree removal lemma thresholds*; …


### Neighborhood VC-Dimension, Maximal `H`-Free Graphs, and Decomposition Families

`PaperLib.Combinatorics.MinDegreeThreshold.NeighborhoodVC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/NeighborhoodVC.lean) · 54 public theorems · 10 definitions · 987 lines

This module develops the combinatorial building blocks underlying minimum-degree thresholds of `H`-free graphs:

1. Neighborhood set systems `SimpleGraph.neighborFamily` and graph VC-dimension `SimpleGraph.vcDim` on finite simple graphs, including isomorphism invariance, blow-up cardinality and VC-dimension bounds (`IsBlowup.card_neighborFamily_le`, `IsBlowup.vcDim_le_card`), and Andrásfai-graph neighborhood counts (`card_neighborFamily_andrasfaiGraph`).
2. Spanning-maximal `H`-free graphs `SimpleGraph.IsMaximalFree`, edge completion counts `SimpleGraph.completionCount` (with the exact `6`-fold common-neighbor formula for `K_3` and maximal `K_3`-freeness of Andrásfai graphs), forbidden graph families `SimpleGraph.FamilyFree`, odd-cycle families `SimpleGraph.oddCycleFamily`, complete tripartite graphs `SimpleGraph.completeTripartiteGraph`, and bipartite decomposition families `SimpleGraph.IsInDecompositionFamily` / `SimpleGraph.HasForestInDecompositionFamily`.

**Main declarations**

- `SimpleGraph.neighborFamily`, `SimpleGraph.vcDim`: neighborhood set system and VC-dimension of a finite simple graph, together with `vcDim_le_iff`, `vcDim_eq_of_iso`, `IsBlowup.card_neighborFamily_le`, `IsBlowup.vcDim_le_card`, `vcDim_bot_fin`, and `vcDim_top_fin_two`.
- `SimpleGraph.IsMaximalFree`, `SimpleGraph.exists_le_isMaximalFree`, `SimpleGraph.completionCount`, `SimpleGraph.completionCount_top_fin_three_eq`, `SimpleGraph.isMaximalFree_top_fin_three_andrasfaiGraph`, `SimpleGraph.card_neighborFamily_andrasfaiGraph`.
- `SimpleGraph.FamilyFree`, `SimpleGraph.oddCycleFamily`, `SimpleGraph.completeTripartiteGraph`, `SimpleGraph.completeTripartiteGraphEmb`, `SimpleGraph.IsInDecompositionFamily`, `SimpleGraph.HasForestInDecompositionFamily`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for neighborhood set systems, graph VC-dimension, maximal H-free graphs, and decomposition families. (54 declarations; Haussler 1995; Brönnimann & Goodrich 1995; Allen, Böttcher, Griffiths et al. 2013)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Haussler 1995](https://doi.org/10.1016/0097-3165(95)90052-7), *Sphere packing numbers for subsets of the Boolean n-cube with bounded Vapnik-Chervonenkis dimension*; [Brönnimann & Goodrich 1995](https://doi.org/10.1007/bf02570718), *Almost optimal set covers in finite VC-dimension*; [Allen, Böttcher, Griffiths et al. 2013](https://doi.org/10.1016/j.aim.2012.11.016), *The chromatic thresholds of graphs*


### Minimum-Degree Removal Lemma Thresholds

`PaperLib.Combinatorics.MinDegreeThreshold.Removal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MinDegreeThreshold/Removal.lean) · 83 public theorems · 13 definitions · 970 lines

Flags: 4 formalization caveats

This module develops the general theory of critical edges, extended odd girth, edge-disjoint copy packing, supersaturation removal functions $\delta(\varepsilon, H; \gamma)$, and minimum-degree linear-removal, polynomial-removal, and popular-edge thresholds on canonical `SimpleGraph` carriers.

**Main declarations**

- `SimpleGraph.IsCriticalEdge`: an edge of `G` whose deletion strictly lowers the chromatic number.
- `SimpleGraph.oddEGirth`: the extended odd girth of `G` in `ℕ∞` (`⊤` when `G` has no odd cycle).
- `SimpleGraph.copyEdgeSet`, `SimpleGraph.HasEdgeDisjointCopies`: edge set of a `SimpleGraph.Copy` and existence of `k` pairwise edge-disjoint copies of `H` in `G`.
- `SimpleGraph.IsRemovalDelta`, `SimpleGraph.removalDelta`: supersaturation parameter $\delta(\varepsilon, H; \gamma) \in [0, 1]$, attaining its maximum via `SimpleGraph.isGreatest_isRemovalDelta`.
- `SimpleGraph.IsLinRemovalAdmissible`, `SimpleGraph.linRemovalThreshold`: linear removal threshold $\delta_{\mathrm{lin\text{-}rem}}(H)$.
- `SimpleGraph.IsPolyRemovalAdmissible`, `SimpleGraph.polyRemovalThreshold`: polynomial removal threshold $\delta_{\mathrm{poly\text{-}rem}}(H)$.
- `SimpleGraph.copyCountContainingEdge`, `SimpleGraph.IsPopularEdgeAdmissible`, `SimpleGraph.popularEdgeThreshold`: popular-edge threshold $\delta_{\mathrm{pop\text{-}edge}}(H)$.
- `SimpleGraph.polyRemovalThreshold_le_linRemovalThreshold`, `SimpleGraph.linRemovalThreshold_le_popularEdgeThreshold`: universal comparison inequalities $\delta_{\mathrm{poly\text{-}rem}}(H) \le \delta_{\mathrm{lin\text{-}rem}}(H) \le \delta_{\mathrm{pop\text{-}edge}}(H)$.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for critical edges, extended odd girth, edge-disjoint copy packing, and minimum-degree removal lemma threshold definitions. (83 declarations; Alon 2002; Erdős & Simonovits 1982; Behrend 1946)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Alon 2002](https://doi.org/10.1002/rsa.10056), *Testing subgraphs in large graphs*; [Erdős & Simonovits 1982](https://doi.org/10.1007/bf02579234), *Compactness results in extremal graph theory*; [Behrend 1946](https://doi.org/10.1073/pnas.32.12.331), *On Sets of Integers Which Contain No Three Terms in Arithmetical Progression*


