# Reverse Sidorenko

Area `PaperLib.Combinatorics.ReverseSidorenko` of DeepMind's PaperLib: 8 modules, 86 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 34 | Symmetric-Matrix Homomorphisms, Zhao's Coloring Conjecture, and Hypothesis Sharpness |
| `BicliqueList` | 9 | Biclique List-Coloring Local Inequalities |
| `GalvinTetali` | 8 | The Weighted Galvin–Tetali Bipartite Reverse Sidorenko Theorem |
| `KernelInequality` | 8 | Complete-Bipartite Kernel Counts and the Sah–Sawhney–Stoner–Zhao Local Inequality |
| `ListColoring` | 6 | Proper List-Coloring and `q`-Coloring Reverse Sidorenko Inequalities |
| `Pillar` | 11 | The Sah–Sawhney–Stoner–Zhao Reverse Sidorenko Pillars and Consequences |
| `SymmetricMoment` | 5 | Surjective Tuple Moments and Distinct-Entry Slice Monotonicity |
| `TriangleFree` | 5 | Finite Graphical Brascamp–Lieb and Triangle-Free Reverse Sidorenko Inequalities |

### Symmetric-Matrix Homomorphisms, Zhao's Coloring Conjecture, and Hypothesis Sharpness

`PaperLib.Combinatorics.ReverseSidorenko.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ReverseSidorenko/Basic.lean) · 34 public theorems · 6 definitions · 732 lines

Flags: states conjecture(s)

This module develops the foundational symmetric-matrix homomorphism carriers, exact complete bipartite and independent-set evaluations, open bipartite swapping conjecture for proper colorings, and hypothesis-sharpness counterexamples for reverse Sidorenko theory on canonical `SimpleGraph` and `Matrix` types:

1. **Symmetric-matrix edge weights, homomorphism counts, and exact evaluations (`\label{def:rs_matrix_hom}`, `\label{prop:rs_matrix_hom_identities}`)**:
- Orientation-free edge weights `SimpleGraph.symmMatrixEdgeWeight`, homomorphism weights `SimpleGraph.matrixHomWeight`, and partition functions `SimpleGraph.matrixHomCount` defined on arbitrary finite vertex types without decidability typeclasses in their signatures.
- Nonnegativity, edgeless/empty evaluations, source-isomorphism and target-bijection invariance, disjoint-union multiplicativity, the closed-form degree-moment identity `SimpleGraph.matrixHomCount_completeBipartiteGraph` for `completeBipartiteGraph U₁ U₂`, and specializations to simple-graph homomorphisms (`matrixHomCount_adjMatrix_eq_natCard_hom`), proper `q`-colorings (`matrixHomCount_top_adjMatrix_eq_natCard_coloring`), and independent-set counts `SimpleGraph.indepSets.card` via `SimpleGraph.indepWeightMatrix` (`matrixHomCount_indepWeightMatrix_eq_card_indepSets`, `card_indepSets_completeBipartiteGraph`).
2. **Zhao's open bipartite swapping conjecture for proper colorings (`\label{conj:rs_zhao_coloring}`)**:
- Canonical statement of Zhao's (2011) bipartite swapping conjecture for proper `q`-colorings (`SimpleGraph.ZhaoColoringSwapConjecture`) and its universe-polymorphic equivalence `SimpleGraph.zhaoColoringSwapConjecture_iff_forall_finite`.
3. **Hypothesis-sharpness counterexamples (under standard Lean axioms) (`\label{prop:rs_sharpness}`)**:
- Necessity of triangle-freeness when self-loops are permitted: `K₃` into `I₂` (`SimpleGraph.lt_matrixHomCount_pow_top_fin3_one`).
- Necessity of `d`-regularity even on bipartite source graphs and loopless complete targets: `K₂ ⊔ K₁` into `K₂` (`SimpleGraph.exists_isBipartite_coloring_card_pow_gt`).

**Main declarations**

- `SimpleGraph.symmMatrixEdgeWeight`, `SimpleGraph.matrixHomWeight`, `SimpleGraph.matrixHomCount`, `SimpleGraph.indepWeightMatrix`
- `SimpleGraph.matrixHomCount_congr`, `SimpleGraph.matrixHomCount_sum`, `SimpleGraph.matrixHomCount_completeBipartiteGraph`, `SimpleGraph.matrixHomCount_adjMatrix_eq_natCard_hom`, `SimpleGraph.matrixHomCount_top_adjMatrix_eq_natCard_coloring`, `SimpleGraph.natCard_isIndepSet_eq_card_indepSets`, `SimpleGraph.matrixHomCount_indepWeightMatrix_eq_card_indepSets`, `SimpleGraph.card_indepSets_completeBipartiteGraph`
- `SimpleGraph.ZhaoColoringSwapConjecture`, `SimpleGraph.Iso.coloringEquiv`, `SimpleGraph.zhaoColoringSwapConjecture_iff_forall_finite`
- `SimpleGraph.lt_matrixHomCount_pow_top_fin3_one`, `SimpleGraph.exists_isBipartite_coloring_card_pow_gt`

**Literature-linked results**

- *conjecture, exact match* — Formulates Zhao's open coloring-swap conjecture asserting that proper q-coloring counts of regular graphs lift via bipartite double covers as in the independent-set swapping trick. (1 declaration; Zhao 2011; Zhao 2017)
- *theorem, close match* — Proves disjoint-union multiplicativity, isomorphism invariance, positive-semidefinite diagonal dominance, and specializations of matrix homomorphism counts to proper colorings and independent sets. (34 declarations; Galvin & Tetali 2004; Zhao 2011; Zhao 2017)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Zhao 2011](https://doi.org/10.1137/100800415), *The Bipartite Swapping Trick on Graph Homomorphisms*; [Zhao 2017](https://doi.org/10.4169/amer.math.monthly.124.9.827), *Extremal Regular Graphs: Independent Sets and Graph Homomorphisms*; [Galvin & Tetali 2004](https://doi.org/10.1090/dimacs/063/07), *On weighted graph homomorphisms*


### Biclique List-Coloring Local Inequalities

`PaperLib.Combinatorics.ReverseSidorenko.BicliqueList` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ReverseSidorenko/BicliqueList.lean) · 9 public theorems · 2 definitions · 1,311 lines

This module formalizes Section 4.3 of Sah, Sawhney, Stoner, and Zhao, *A reverse Sidorenko inequality*, Inventiones Mathematicae **221** (2020), 665–711, specialized to proper list colorings (where no color is looped).

**Main Definitions**

- `SimpleGraph.bicliqueListCount` — proper list-coloring count `L(a, b; A, B) = ∑_{x ∈ A^b} |B \ Im(x)|^a` of the complete bipartite graph `K_{a, b}` with color lists `A` and `B`.
- `SimpleGraph.listProperKernel` — indicator kernel `1_{x ∈ A ∧ y ∈ B ∧ x ≠ y}`.

**Main Theorems**

- `SimpleGraph.bicliqueListCount_eq_bicliqueKernelCount` — bridge between `bicliqueListCount` and `bicliqueKernelCount` for `1 ≤ a`.
- `SimpleGraph.bicliqueListCount_swap` — symmetry `L(a, b; A, B) = L(b, a; B, A)` for `1 ≤ a, b`.
- `SimpleGraph.bicliqueListCount_local_pow_le` — list-coloring specialization of Lemma 3.3.
- `SimpleGraph.bicliqueListCount_rpow_le` — Lemma 4.6 of Sah–Sawhney–Stoner–Zhao (2020).
- `SimpleGraph.bicliqueListCount_slice_pow_le` — Lemma 4.7 of Sah–Sawhney–Stoner–Zhao (2020).
- `SimpleGraph.bicliqueListCount_triangle_sum_le` — Lemma 4.8 of Sah–Sawhney–Stoner–Zhao (2020).

**Literature-linked results**

- *theorem, close match* — Proves biclique kernel representations, swap symmetries, and local triangle-sum power inequalities for complete-bipartite list-coloring counts. (9 declarations; Sah, Sawhney, Stoner & Zhao 2020; Galvin & Tetali 2004)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Sah, Sawhney, Stoner & Zhao 2020](https://doi.org/10.1007/s00222-020-00956-9), *A reverse Sidorenko inequality*; [Galvin & Tetali 2004](https://doi.org/10.1090/dimacs/063/07), *On weighted graph homomorphisms*


### The Weighted Galvin–Tetali Bipartite Reverse Sidorenko Theorem

`PaperLib.Combinatorics.ReverseSidorenko.GalvinTetali` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ReverseSidorenko/GalvinTetali.lean) · 8 public theorems · 2 definitions · 891 lines

This module proves under standard Lean axioms the entropic polymatroid reverse Sidorenko inequality for finite `d`-regular bipartite graphs and nonnegative symmetric target matrices, together with its independent-set and coloring consequences:

1. **Polymatroid Subset-Shearer Covering, Neighborhood Telescoping, and Weighted Galvin–Tetali (`\label{lem:rs_discrete_polymatroid}`, `\label{thm:rs_weighted_galvin_tetali}`)**:
- `InformationTheory.IsPolymatroidRank.natCast_mul_le_sum_of_subset` and `InformationTheory.IsPolymatroidRank.union_sub_le_sum_insert_sub`: subset-restricted Shearer covering and neighborhood marginal telescoping for polymatroid rank functions, applied via Fujishige's entropic polymatroid theorem (`InformationTheory.isPolymatroidRank_subsetEntropyReal`).
- `SimpleGraph.IsBipartite.matrixHomCount_pow_le_completeBipartiteGraph` and its normalized real-power form `SimpleGraph.IsBipartite.matrixHomCount_rpow_le_completeBipartiteGraph`: for every finite `d`-regular bipartite graph `H` and nonnegative symmetric matrix `W`, `hom(H, W) ^ (2 * d) ≤ hom(K_{d, d}, W) ^ |U|`.
- `SimpleGraph.IsBipartite.card_coloring_pow_le_completeBipartiteGraph`: proper `q`-coloring specialization (Galvin–Tetali 2004).
2. **`K_{d, d}` Independent-Set Comparison and Conditional Coloring Implication (`\label{cor:rs_kahn_zhao}`, `\label{prop:rs_zhao_implies_coloring}`)**:
- `SimpleGraph.IsRegularOfDegree.card_indepSets_pow_le_completeBipartiteGraph` and `SimpleGraph.IsRegularOfDegree.card_indepSets_rpow_le_completeBipartiteGraph`: `K_{d, d}` reverse-Sidorenko comparison forms of the Kahn–Zhao independent-set bound for arbitrary finite `d`-regular simple graphs.
- `SimpleGraph.ZhaoColoringSwapConjecture.card_coloring_pow_le_completeBipartiteGraph`: standard Lean axioms deduction that `ZhaoColoringSwapConjecture` implies the `q`-coloring reverse Sidorenko inequality for all finite `d`-regular graphs and all `q ≥ 2`.

**Main declarations**

- `InformationTheory.IsPolymatroidRank.natCast_mul_le_sum_of_subset`, `InformationTheory.IsPolymatroidRank.union_sub_le_sum_insert_sub`
- `SimpleGraph.IsBipartite.matrixHomCount_pow_le_completeBipartiteGraph`, `SimpleGraph.IsBipartite.matrixHomCount_rpow_le_completeBipartiteGraph`, `SimpleGraph.IsBipartite.card_coloring_pow_le_completeBipartiteGraph`
- `SimpleGraph.IsRegularOfDegree.card_indepSets_pow_le_completeBipartiteGraph`, `SimpleGraph.IsRegularOfDegree.card_indepSets_rpow_le_completeBipartiteGraph`
- `SimpleGraph.ZhaoColoringSwapConjecture.card_coloring_pow_le_completeBipartiteGraph`

**Literature-linked results**

- *theorem, close match* — Proves the Galvin-Tetali theorem bounding matrix homomorphism counts, proper q-coloring counts, and independent-set counts of d-regular bipartite graphs by complete regular bipartite graphs. (8 declarations; Galvin & Tetali 2004; Kahn 2001; Zhao 2017)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Galvin & Tetali 2004](https://doi.org/10.1090/dimacs/063/07), *On weighted graph homomorphisms*; [Kahn 2001](https://doi.org/10.1017/s0963548301004631), *An Entropy Approach to the Hard-Core Model on Bipartite Graphs*; [Zhao 2017](https://doi.org/10.4169/amer.math.monthly.124.9.827), *Extremal Regular Graphs: Independent Sets and Graph Homomorphisms*


### Complete-Bipartite Kernel Counts and the Sah–Sawhney–Stoner–Zhao Local Inequality

`PaperLib.Combinatorics.ReverseSidorenko.KernelInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ReverseSidorenko/KernelInequality.lean) · 8 public theorems · 1 definitions · 749 lines

This module establishes under standard Lean axioms the finite multivariable Hölder inequalities, mixed-norm kernel decoupling bounds (Lemmas 3.1 and 3.2), complete-bipartite kernel degree-moment evaluations, and path-of-length-two local log-convexity inequality (Lemma 3.3) of Sah, Sawhney, Stoner, and Zhao (*Inventiones Mathematicae* **221** (2020), 665–711, Section 3):

1. **Finite multivariable Hölder inequalities (`\label{lem:rs_ki_holder}`)**:
- `Finset.sum_prod_rpow_le_prod_sum_of_pos` and `Finset.sum_prod_le_prod_sum_pow_rpow`, derived directly from weighted arithmetic-geometric means (`Real.geom_mean_le_arith_mean_weighted`) with exact zero-mass handling.
2. **Complete-bipartite kernel counts (`\label{def:rs_ki_biclique_kernel}`)**:
- `SimpleGraph.bicliqueKernelCount`: degree-moment evaluation of a two-variable kernel `g` on `K_{b, a}`, its double-product expansion `SimpleGraph.bicliqueKernelCount_eq_sum_prod`, transpose symmetry `SimpleGraph.bicliqueKernelCount_swap`, and matrix specialization `SimpleGraph.bicliqueKernelCount_matrix_eq`.
3. **Path-of-length-two local inequality (`\label{lem:rs_ki_local_ineq}`)**:
- `SimpleGraph.bicliqueKernelCount_local_pow_le`: log-convexity bound along mixed neighborhood degree moments (Lemmas 3.1–3.3 of Sah–Sawhney–Stoner–Zhao 2020).

**Main declarations**

- `Finset.sum_prod_rpow_le_prod_sum_of_pos`, `Finset.sum_prod_le_prod_sum_pow_rpow`
- `SimpleGraph.bicliqueKernelCount`, `SimpleGraph.bicliqueKernelCount_eq_sum_prod`, `SimpleGraph.bicliqueKernelCount_swap`, `SimpleGraph.bicliqueKernelCount_nonneg`, `SimpleGraph.bicliqueKernelCount_matrix_eq`
- `SimpleGraph.bicliqueKernelCount_local_pow_le`

**Literature-linked results**

- *theorem, close match* — Proves weighted Holder sum-product inequalities and local power bounds for complete-bipartite kernel homomorphism counts. (8 declarations; Sah, Sawhney, Stoner & Zhao 2020; Galvin & Tetali 2004)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Sah, Sawhney, Stoner & Zhao 2020](https://doi.org/10.1007/s00222-020-00956-9), *A reverse Sidorenko inequality*; [Galvin & Tetali 2004](https://doi.org/10.1090/dimacs/063/07), *On weighted graph homomorphisms*


### Proper List-Coloring and `q`-Coloring Reverse Sidorenko Inequalities

`PaperLib.Combinatorics.ReverseSidorenko.ListColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ReverseSidorenko/ListColoring.lean) · 6 public theorems · 2 definitions · 1,237 lines

This module formalizes Theorem 4.1 (specialized to proper list colorings) and Theorem 1.7 of Sah, Sawhney, Stoner, and Zhao, *A reverse Sidorenko inequality*, Inventiones Mathematicae **221** (2020), 665–711.

**Main Definitions**

- `SimpleGraph.listColoringCount` — number of proper list colorings `φ : U → Ω` of a finite simple graph `H` satisfying `φ u ∈ L u` for all `u` and `φ u ≠ φ v` whenever `H.Adj u v`.
- `SimpleGraph.edgeListBicliqueFactor` — edge factor `L(d_u, d_v; L_u, L_v)^{1 / (d_u * d_v)}` on unordered vertex pairs `Sym2 U`.

**Main Theorems**

- `SimpleGraph.listColoringCount_le_prod_edgeListBicliqueFactor` — Theorem 4.1 of Sah–Sawhney–Stoner–Zhao (2020) for proper list colorings of any finite simple graph without isolated vertices.
- `SimpleGraph.isRegularOfDegree_card_coloring_pow_le` — Theorem 1.7 of Sah–Sawhney–Stoner–Zhao (2020): for every finite `d`-regular simple graph `H` (`1 ≤ d`) and every finite palette `Ω`, `Nat.card (H.Coloring Ω) ^ (2 * d) ≤ Nat.card (K_{d, d}.Coloring Ω) ^ |U|`.

**Literature-linked results**

- *theorem, close match* — Proves the edgewise biclique-factor upper bound for proper list colorings via neighborhood conditioning and deduces the Sah-Sawhney-Stoner-Zhao proper-coloring inequality for regular graphs. (6 declarations; Sah, Sawhney, Stoner & Zhao 2020; Galvin & Tetali 2004)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Sah, Sawhney, Stoner & Zhao 2020](https://doi.org/10.1007/s00222-020-00956-9), *A reverse Sidorenko inequality*; [Galvin & Tetali 2004](https://doi.org/10.1090/dimacs/063/07), *On weighted graph homomorphisms*


### The Sah–Sawhney–Stoner–Zhao Reverse Sidorenko Pillars and Consequences

`PaperLib.Combinatorics.ReverseSidorenko.Pillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ReverseSidorenko/Pillar.lean) · 11 public theorems · 0 definitions · 335 lines

This module proves the two reverse Sidorenko pillars of Sah, Sawhney, Stoner, and Zhao (*Inventiones Mathematicae* **221** (2020), 665–711, Theorems 1.9 and 1.7) from standard Lean axioms on monomorphic `Fin` carriers alongside base cases, hypothesis-sharpness counterexamples, and universe-polymorphic consequences:

1. **Base cases and negated-hypothesis sharpness theorems (`\label{prop:rs_pil_sharpness}`)**:
- Universal `d = 0` reverse Sidorenko equality `SimpleGraph.matrixHomCount_pow_zero_eq` and bipartite `q = 2` coloring bound `SimpleGraph.IsBipartite.card_coloring_two_pow_le`.
- Negated universal statements witnessing that dropping `CliqueFree 3` in the weighted theorem (`SimpleGraph.not_forall_matrixHomCount_pow_le_without_cliqueFree_three`) or dropping `IsRegularOfDegree d` in the coloring theorem (`SimpleGraph.not_forall_card_coloring_pow_le_without_regular`) is mathematically false.
2. **Sah–Sawhney–Stoner–Zhao (2020) reverse Sidorenko pillars (`\label{thm:rs_pil_triangle_free}`, `\label{thm:rs_pil_coloring}`)**:
- `SimpleGraph.sah_sawhney_stoner_zhao_triangleFree_fin`: Theorem 1.9 of Sah–Sawhney–Stoner–Zhao (2020) for `d`-regular triangle-free graphs on `Fin n` (`1 ≤ n`, `1 ≤ d`) and nonnegative symmetric matrices `W : Matrix (Fin m) (Fin m) ℝ`.
- `SimpleGraph.sah_sawhney_stoner_zhao_coloring_fin`: Theorem 1.7 of Sah–Sawhney–Stoner–Zhao (2020) for proper `q`-colorings (`2 ≤ q`) of `d`-regular graphs on `Fin n` (`1 ≤ n`, `1 ≤ d`).
3. **Universe-polymorphic and normalized-exponent consequences (`\label{cor:rs_pil_consequences}`)**:
- `SimpleGraph.matrixHomCount_pow_le_completeBipartiteGraph_of_cliqueFree_three`, `SimpleGraph.matrixHomCount_rpow_le_completeBipartiteGraph_of_cliqueFree_three`, `SimpleGraph.natCard_hom_pow_le_completeBipartiteGraph_of_cliqueFree_three`.
- `SimpleGraph.card_coloring_pow_le_completeBipartiteGraph`, `SimpleGraph.card_coloring_rpow_le_completeBipartiteGraph`.

**Main declarations**

- `SimpleGraph.matrixHomCount_pow_zero_eq`, `SimpleGraph.IsBipartite.card_coloring_two_pow_le`, `SimpleGraph.not_forall_matrixHomCount_pow_le_without_cliqueFree_three`, `SimpleGraph.not_forall_card_coloring_pow_le_without_regular`
- `SimpleGraph.sah_sawhney_stoner_zhao_triangleFree_fin`, `SimpleGraph.sah_sawhney_stoner_zhao_coloring_fin`
- `SimpleGraph.matrixHomCount_pow_le_completeBipartiteGraph_of_cliqueFree_three`, `SimpleGraph.matrixHomCount_rpow_le_completeBipartiteGraph_of_cliqueFree_three`, `SimpleGraph.natCard_hom_pow_le_completeBipartiteGraph_of_cliqueFree_three`, `SimpleGraph.card_coloring_pow_le_completeBipartiteGraph`, `SimpleGraph.card_coloring_rpow_le_completeBipartiteGraph`

**Literature-linked results**

- *theorem, close match* — Proves the Sah-Sawhney-Stoner-Zhao reverse Sidorenko inequality for triangle-free regular graphs and the unconditional K_{d,d} maximization of proper q-colorings for all d-regular graphs, together with sharpness counterexamples. (11 declarations; Sah, Sawhney, Stoner & Zhao 2020; Galvin & Tetali 2004; Zhao 2017)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Sah, Sawhney, Stoner & Zhao 2020](https://doi.org/10.1007/s00222-020-00956-9), *A reverse Sidorenko inequality*; [Galvin & Tetali 2004](https://doi.org/10.1090/dimacs/063/07), *On weighted graph homomorphisms*; [Zhao 2017](https://doi.org/10.4169/amer.math.monthly.124.9.827), *Extremal Regular Graphs: Independent Sets and Graph Homomorphisms*


### Surjective Tuple Moments and Distinct-Entry Slice Monotonicity

`PaperLib.Combinatorics.ReverseSidorenko.SymmetricMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ReverseSidorenko/SymmetricMoment.lean) · 5 public theorems · 4 definitions · 1,080 lines

Flags: 1 formalization caveat

This module formalizes Section 4.2 of Sah, Sawhney, Stoner, and Zhao, *A reverse Sidorenko inequality*, Inventiones Mathematicae **221** (2020), 665–711. Given nonnegative weights `α` on a finite set `D`, we show that the conditional expectation of `∏_{i = 1}^k α(x_i)` on `D^k` given `|Im(x)| = ℓ` is nonincreasing in `ℓ`, and deduce positive correlation with any antitone function of `|Im(x)|`.

**Main Definitions**

- `Finset.surjTupleSum` — weighted sum `∑_{x ∈ S^k, Im(x) = S} ∏_{i = 1}^k α(x_i)` over surjective tuples onto `S`.
- `Finset.surjTupleCount` — number of surjections `Fin k → Finset.range ℓ`.
- `Finset.surjTupleMean` — uniform expectation `f_{k, S}` of `∏_i α(x_i)` over surjections onto `S`.
- `Finset.distinctSliceMean` — average of `∏_i α(x_i)` over `x ∈ D^k` with `|Im(x)| = ℓ`.

**Main Theorems**

- `Finset.surjTupleMean_step_ge` — Lemma 4.3 of Sah–Sawhney–Stoner–Zhao (2020): `(1 / |S| * ∑_{x ∈ S} α x) * f_{k - 1, S} ≤ f_{k, S}` for `1 ≤ |S| < k`.
- `Finset.surjTupleMean_le_avg_erase` — Lemma 4.4 of Sah–Sawhney–Stoner–Zhao (2020): `f_{k, S} ≤ 1 / |S| * ∑_{x ∈ S} f_{k, S \ {x}}` for `2 ≤ |S| ≤ k`.
- `Finset.distinctSliceMean_antitone` — Proposition 4.2 of Sah–Sawhney–Stoner–Zhao (2020): `m_{ℓ_2} ≤ m_{ℓ_1}` for `1 ≤ ℓ_1 ≤ ℓ_2 ≤ min(|D|, k)`.
- `Finset.sum_antitone_distinctCard_mul_prod_ge` — Corollary 4.5 of Sah–Sawhney–Stoner–Zhao (2020): Chebyshev positive correlation on `D^k` for antitone functions of `|Im(x)|`.

**Literature-linked results**

- *theorem, close match* — Proves antitonicity of surjective-tuple slice means in support size and deduces positive correlation inequalities for antitone functions of distinct-value counts. (5 declarations; Sah, Sawhney, Stoner & Zhao 2020)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Sah, Sawhney, Stoner & Zhao 2020](https://doi.org/10.1007/s00222-020-00956-9), *A reverse Sidorenko inequality*


### Finite Graphical Brascamp–Lieb and Triangle-Free Reverse Sidorenko Inequalities

`PaperLib.Combinatorics.ReverseSidorenko.TriangleFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ReverseSidorenko/TriangleFree.lean) · 5 public theorems · 3 definitions · 1,032 lines

This module proves under standard Lean axioms the finite graphical Brascamp–Lieb inequality and weighted triangle-free reverse Sidorenko theorem of Sah, Sawhney, Stoner, and Zhao (*Inventiones Mathematicae* **221** (2020), 665–711, Theorems 1.12 and 1.9):

1. **Edge-kernel partition functions and complete-bipartite edge factors (`\label{def:rs_tf_kernel_hom}`)**:
- `SimpleGraph.edgeKernelWeight`, `SimpleGraph.kernelHomCount`, and `SimpleGraph.edgeBicliqueFactor`: orientation-free edge-kernel homomorphism counts and local complete-bipartite degree factors, with constant-matrix bridge `SimpleGraph.kernelHomCount_matrix_eq`.
2. **Global maximum-degree vertex-deletion induction and `d`-regular consequence (`\label{thm:rs_tf_graphical_bl}`, `\label{cor:rs_tf_regular_matrix}`)**:
- `SimpleGraph.kernelHomCount_le_prod_edgeBicliqueFactor_of_cliqueFree_three`: Theorem 1.12 of Sah–Sawhney–Stoner–Zhao (2020) on finite triangle-free simple graphs without isolated vertices.
- `SimpleGraph.isRegularOfDegree_matrixHomCount_pow_le_of_cliqueFree_three`: cleared-exponent `d`-regular weighted triangle-free reverse Sidorenko inequality (Theorem 1.9).

**Main declarations**

- `SimpleGraph.edgeKernelWeight`, `SimpleGraph.edgeKernelWeight_eq_prod`, `SimpleGraph.kernelHomCount`, `SimpleGraph.kernelHomCount_matrix_eq`, `SimpleGraph.edgeBicliqueFactor`, `SimpleGraph.edgeBicliqueFactor_mk_of_symm`
- `SimpleGraph.kernelHomCount_le_prod_edgeBicliqueFactor_of_cliqueFree_three`
- `SimpleGraph.isRegularOfDegree_matrixHomCount_pow_le_of_cliqueFree_three`

**Literature-linked results**

- *theorem, close match* — Proves the edgewise biclique-factor upper bound for nonnegative kernel homomorphism counts on triangle-free graphs and deduces the reverse Sidorenko inequality for triangle-free regular graphs. (5 declarations; Sah, Sawhney, Stoner & Zhao 2020; Galvin & Tetali 2004)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Sah, Sawhney, Stoner & Zhao 2020](https://doi.org/10.1007/s00222-020-00956-9), *A reverse Sidorenko inequality*; [Galvin & Tetali 2004](https://doi.org/10.1090/dimacs/063/07), *On weighted graph homomorphisms*


