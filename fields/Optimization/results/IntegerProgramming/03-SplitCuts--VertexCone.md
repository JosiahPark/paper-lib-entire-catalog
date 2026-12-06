# Integer Programming — SplitCuts – VertexCone

Area `PaperLib.Optimization.IntegerProgramming` of DeepMind's PaperLib: 152 modules, 6,795 public theorems, 1,385 definitions. This file is part 3 of 3 (15 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SplitCuts/Basic` | 61 | Split Disjunctions and Parametrized Cut-Generating Programs |
| `SplitCuts/NormTwo` | 15 | $\ell_2$-Normalized CGP Representability via Rank-One Quadratic Normalizations |
| `SplitCuts/Subadditive` | 33 | Ch\'etelat--Lodi Subadditive Cuts and Split-Cut Representability |
| `Stiemke` | 4 | Stiemke's Theorem of the Alternative |
| `SymmetryDetectionGraph` | 15 | Symmetry Detection Graphs, Salvagnin Constructions, and Amalgamation |
| `ThreeDimMonge` | 5 | 3-Dimensional Monge Sequences and North-West-Up Optimality |
| `TotalUnimodularity` | 29 | Totally Unimodular Matrices and Hoffman–Kruskal Integrality |
| `TotallyBalanced` | 31 | Totally Balanced Matrices, Doubly Lexical Orderings, and Fulkerson–Hoffman–Oppenheim Integrality |
| `TransportationPolytope` | 29 | Axial Transportation Polytopes, Total Unimodularity, and 3D North-West-Up Monge Sequences |
| `UnaryThreshold` | 52 | Coordinate Permutation Orbits, Blockwise Rearrangement, and Unary Threshold Extended Formulations |
| `UnitCommitment/MatrixSum` | 83 | Matrix Summation, Entrywise Ratios, and Binary-Box Optimization |
| `UnitCommitment/MinUpDown` | 68 | Discrete-Time Minimum Up-Time and Down-Time Constraints |
| `UnitCommitment/RajanTakriti` | 75 | Rajan–Takriti Multi-Period Minimum Up-Time and Down-Time Integer Hull |
| `ValidCutCone` | 27 | The Cone of Valid Linear Inequalities and Single-Hyperplane Normalizations |
| `VertexCone` | 26 | Vertex Cones, Polytope Edges, and Subdeterminant-Bounded Matrices |

### Split Disjunctions and Parametrized Cut-Generating Programs

`PaperLib.Optimization.IntegerProgramming.SplitCuts.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SplitCuts/Basic.lean) · 61 public theorems · 20 definitions · 884 lines

Flags: 3 formalization caveats

This module develops the polyhedral and convex-analytic foundations of split cutting planes and parametrized cut-generating programs (CGPs) for mixed-integer linear optimization over finite index types `m` (constraints) and `n` (decision variables):

- Continuous linear relaxations `PaperLib.Optimization.SplitCuts.relaxRegion` ($\tilde{X}(A, b) = \{x \mid A x \le b,\, x \ge 0\}$), mixed-integer feasible regions `PaperLib.Optimization.SplitCuts.mipRegion` ($X(A, b, I) = \tilde{X}(A, b) \cap \mathrm{mixedIntPoints}(I)$), and pure-integer feasible regions `PaperLib.Optimization.SplitCuts.pureIntRegion` ($\tilde{X}(A, b) \cap \mathbb{Z}^n$).
- Valid linear inequalities `PaperLib.Optimization.SplitCuts.ValidHalfspaceIneq`, cutting planes `PaperLib.Optimization.SplitCuts.IsCut`, convex-hull equivalence (`validHalfspaceIneq_convexHull_iff`), and monotonic lower-bound improvement under appended valid inequalities.
- Two-sided split disjunctions `PaperLib.Optimization.SplitCuts.ValidSplitDisj`, the split disjunction hull `PaperLib.Optimization.SplitCuts.splitHull`, and the integrality sufficiency criterion (`validSplitDisj_of_int`).
- The homogeneous disjunctive cut cone `PaperLib.Optimization.SplitCuts.InCutCone`, the $\ell_p$-normalized cut-generating program feasible set `PaperLib.Optimization.SplitCuts.IsCgpFeasible` (parametrized by an arbitrary normalization matrix $D$ and extended exponent $p \in [1, \infty]$ via `PiLp p`), the trivial $\ell_1$ normalization `PaperLib.Optimization.SplitCuts.trivialNormMatrix`, cone soundness (`InCutCone.validHalfspaceIneq_splitHull`), convexity of the CGP feasible set (`convex_cgpFeasibleSet`), unboundedness without normalization (`exists_inCutCone_obj_gt`), and exact coordinatewise elimination of $(g, h)$ (`cgpOptimalCut`, `cgpOptimalRhs`, `InCutCone.obj_le_optimal`, and the four-term multiplier upper bound).

**Main declarations**

- `PaperLib.Optimization.SplitCuts.relaxRegion`, `PaperLib.Optimization.SplitCuts.mipRegion`, `PaperLib.Optimization.SplitCuts.pureIntRegion`: linear relaxation, mixed-integer, and pure-integer feasible sets.
- `PaperLib.Optimization.SplitCuts.ValidHalfspaceIneq`, `PaperLib.Optimization.SplitCuts.IsCut`, `PaperLib.Optimization.SplitCuts.validHalfspaceIneq_convexHull_iff`, `PaperLib.Optimization.SplitCuts.sInf_le_sInf_inter_validIneq`: valid inequalities, cuts, and monotonic relaxation bounds.
- `PaperLib.Optimization.SplitCuts.ValidSplitDisj`, `PaperLib.Optimization.SplitCuts.splitHull`, `PaperLib.Optimization.SplitCuts.validSplitDisj_of_int`, `PaperLib.Optimization.SplitCuts.convexHull_subset_splitHull`: split disjunctions and split hulls.
- `PaperLib.Optimization.SplitCuts.InCutCone`, `PaperLib.Optimization.SplitCuts.IsCgpFeasible`, `PaperLib.Optimization.SplitCuts.IsCgpOptimal`, `PaperLib.Optimization.SplitCuts.trivialNormMatrix`, `PaperLib.Optimization.SplitCuts.InCutCone.validHalfspaceIneq_splitHull`, `PaperLib.Optimization.SplitCuts.convex_cgpFeasibleSet`, `PaperLib.Optimization.SplitCuts.exists_inCutCone_obj_gt`, `PaperLib.Optimization.SplitCuts.cgpOptimalCut`, `PaperLib.Optimization.SplitCuts.cgpOptimalRhs`, `PaperLib.Optimization.SplitCuts.InCutCone.obj_le_optimal`, `PaperLib.Optimization.SplitCuts.cgpOptimal_obj_le_four_min`: CGP formulation, soundness, convexity, unboundedness, and elimination.

**Literature-linked results**

- *theorem, close match* — Convex-hull validity equivalence, lower-bound monotonicity under appended cuts, Farkas-disjunctive cut-cone validity over split hulls, CGP scaling invariance, and compact attainment. (61 declarations; Cook, Kannan & Schrijver 1990; Balas, Ceria & Cornuéjols 1993; Caprara & Letchford 2003; Cornuéjols 2007)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Cook, Kannan & Schrijver 1990](https://doi.org/10.1007/bf01580858), *Chvátal closures for mixed integer programming problems*; [Balas, Ceria & Cornuéjols 1993](https://doi.org/10.1007/bf01581273), *A lift-and-project cutting plane algorithm for mixed 0–1 programs*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*; [Caprara & Letchford 2003](https://doi.org/10.1007/s10107-002-0320-3), *On the separation of split cuts and related inequalities*


### $\ell_2$-Normalized CGP Representability via Rank-One Quadratic Normalizations

`PaperLib.Optimization.IntegerProgramming.SplitCuts.NormTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SplitCuts/NormTwo.lean) · 15 public theorems · 5 definitions · 502 lines

Flags: 1 formalization caveat

This module proves that every violated tight cut in the homogeneous disjunctive cut cone $\mathcal{C}(A, b, \pi, \eta)$ — and in particular every undominated canonical subadditive cut separating a nonnegative point $\bar{x} \ge 0$ — is an **optimal** solution of the $\ell_2$-normalized cut-generating program $\mathrm{CGP}(A, b, \pi, \eta, D, 2, \bar{x})$ for an explicit symmetric positive semidefinite rank-$1$ normalization matrix $D$:

- Selection of an active linear piece `PaperLib.Optimization.SplitCuts.cgpActiveFunctional` for the coordinatewise minimum/maximum objective at `(u⋆, v⋆)`, with explicit evaluation (`cgpActiveFunctional_dotProduct`), exact attainment (`cgpActiveFunctional_dotProduct_eq`), and global domination over the entire cut cone (`InCutCone.obj_le_cgpActiveFunctional_dotProduct`).
- Construction of the rank-$1$ symmetric positive semidefinite normalization matrix `PaperLib.Optimization.SplitCuts.cgpRankOneNormMatrix` ($D = \frac{1}{\|c\|_2 (c^\top z^\star)} c c^\top$), coordinate evaluation (`cgpRankOneNormMatrix_apply`), symmetry (`cgpRankOneNormMatrix_isSymm`), positive semidefiniteness (`cgpRankOneNormMatrix_posSemidef`), and exact $\ell_2$-norm evaluation (`norm_cgpRankOneNormMatrix_mulVec_two`).
- **General $\ell_2$-CGP optimality theorem** (`exists_posSemidef_isCgpOptimal_two`): any tight cone point $(g^\star, h^\star, u^\star, v^\star)$ with $(g^\star)^\top \bar{x} - h^\star > 0$ for $\bar{x} \ge 0$ is optimal for $\mathrm{CGP}(A, b, \pi, \eta, D, 2, \bar{x})$ for a symmetric positive semidefinite matrix $D$.
- **Subadditive cut $\ell_2$-CGP representability** (`exists_subaddSplit_isCgpOptimal_two`, `cgpNormTwoPsdClosure_subset_subaddCutClosure`, `cgpNormTwoClosure_subset_subaddCutClosure`): every canonical subadditive cut cutting off $\bar{x} \ge 0$ (at $t^\star = \{-b^\top w\}$) is generated as an optimal solution of $\mathrm{CGP}(A, b, \pi, \eta, D, 2, \bar{x})$ for an integer split disjunction $(\pi, \eta)$ and symmetric positive semidefinite $D$, so both the general closure `cgpNormTwoClosure` and the PSD-normalized closure `cgpNormTwoPsdClosure` of $\ell_2$-CGP cuts are contained in the closure `subaddCutClosure` of canonical subadditive cuts.

**Main declarations**

- `PaperLib.Optimization.SplitCuts.cgpActiveFunctional`, `PaperLib.Optimization.SplitCuts.cgpActiveFunctional_dotProduct`, `PaperLib.Optimization.SplitCuts.cgpActiveFunctional_dotProduct_eq`, `PaperLib.Optimization.SplitCuts.InCutCone.obj_le_cgpActiveFunctional_dotProduct`: active linear majorant for the exact reduced CGP objective.
- `PaperLib.Optimization.SplitCuts.cgpRankOneNormMatrix`, `PaperLib.Optimization.SplitCuts.cgpRankOneNormMatrix_apply`, `PaperLib.Optimization.SplitCuts.cgpRankOneNormMatrix_isSymm`, `PaperLib.Optimization.SplitCuts.cgpRankOneNormMatrix_posSemidef`, `PaperLib.Optimization.SplitCuts.norm_cgpRankOneNormMatrix_mulVec_two`: rank-$1$ symmetric positive semidefinite normalization matrix and exact $\ell_2$-norm formula.
- `PaperLib.Optimization.SplitCuts.exists_posSemidef_isCgpOptimal_two`: every violated tight disjunctive cone cut is $\ell_2$-CGP optimal for some symmetric positive semidefinite normalization matrix.
- `PaperLib.Optimization.SplitCuts.cgpNormTwoClosure`, `PaperLib.Optimization.SplitCuts.mem_cgpNormTwoClosure_iff`, `PaperLib.Optimization.SplitCuts.cgpNormTwoPsdClosure`, `PaperLib.Optimization.SplitCuts.mem_cgpNormTwoPsdClosure_iff`, `PaperLib.Optimization.SplitCuts.subaddCutClosure`, `PaperLib.Optimization.SplitCuts.mem_subaddCutClosure_iff`, `PaperLib.Optimization.SplitCuts.exists_subaddSplit_isCgpOptimal_two`, `PaperLib.Optimization.SplitCuts.cgpNormTwoClosure_subset_cgpNormTwoPsdClosure`, `PaperLib.Optimization.SplitCuts.cgpNormTwoPsdClosure_subset_subaddCutClosure`, `PaperLib.Optimization.SplitCuts.cgpNormTwoClosure_subset_subaddCutClosure`: $\ell_2$-CGP representability of canonical subadditive cuts and closure inclusions.

**Literature-linked results**

- *theorem, close match* — Symmetry, positive semidefiniteness, and l2-norm calibration of cgpRankOneNormMatrix, CGP optimality of violated tight cone cuts under rank-one normalizations, and containment in the subadditive closure. (12 declarations; Balas, Ceria & Cornuéjols 1993; Caprara & Letchford 2003; Andersen, Cornuéjols & Li 2005)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Balas, Ceria & Cornuéjols 1993](https://doi.org/10.1007/bf01581273), *A lift-and-project cutting plane algorithm for mixed 0–1 programs*; [Caprara & Letchford 2003](https://doi.org/10.1007/s10107-002-0320-3), *On the separation of split cuts and related inequalities*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*; [Andersen, Cornuéjols & Li 2005](https://doi.org/10.1287/mnsc.1050.0382), *Reduce-and-Split Cuts: Improving the Performance of Mixed-Integer Gomory Cuts*


### Ch\'etelat--Lodi Subadditive Cuts and Split-Cut Representability

`PaperLib.Optimization.IntegerProgramming.SplitCuts.Subadditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SplitCuts/Subadditive.lean) · 33 public theorems · 9 definitions · 935 lines

Flags: 3 formalization caveats

This module develops the Ch\'etelat--Lodi subadditive cut-generating function $\Phi_{w, t}$ on $\mathbb{R}^m$, its global subadditivity, pure-integer cut validity, optimality of the canonical threshold $t^\star = \{-b^\top w\}$, and exact realization of Ch\'etelat--Lodi subadditive cuts as feasible points of the trivial-normalized cut-generating program (CGP):

- The scalar tent function `PaperLib.Optimization.SplitCuts.subaddTent` ($f_t(\alpha) = \min(\{\alpha\},\, \frac{t}{1 - t}(1 - \{\alpha\}))$) and vector subadditive function `PaperLib.Optimization.SplitCuts.subaddPhi` ($\Phi_{w, t}(y) = f_t(w^\top y) + \sum_i \max(-w_i, \frac{t}{1 - t} w_i) y_i$).
- Global subadditivity of `subaddTent` (`subaddTent_add_le`) and `subaddPhi` (`subaddPhi_add_le`), nonnegative integer subhomogeneity (`subaddPhi_nsmul_le`), nonpositivity on $-\mathbb{R}_+^m$ (`subaddPhi_neg_nonpos_of_nonneg`), and validity of the induced pure-integer inequality $\sum_j \Phi_{w, t}(-A_j) x_j \ge \Phi_{w, t}(-b)$ on $\mathrm{conv}(X_{\mathrm{int}}(A, b))$ (`validHalfspaceIneq_convexHull_pureIntRegion_subaddCut`).
- Global threshold dominance (`subaddCut_slack_ge_of_ge`, `subaddCut_slack_mul_ge_of_le`, `subaddCut_dominates_of_eq_fract_neg_dotProduct`): for every $w \in \mathbb{R}^m$, the threshold $t^\star = \{-b^\top w\} \in [0, 1)$ dominates every other $\hat{t} \in [0, 1)$ on the entire linear relaxation $\tilde{X}(A, b)$.
- Exact split-cut realization (`subaddSplitDisj`, `subaddSplitEta`, `subaddSplitU`, `subaddSplitV`, `subaddSplitG`, `subaddSplitH`, `subaddSplit_isCgpFeasible_trivial`, `subaddSplit_validHalfspaceIneq_convexHull_pureIntRegion`, `subaddSplit_ineq_iff_subaddCut`): for $t^\star = \{-b^\top w\}$ and $\eta = \lfloor -b^\top w \rfloor$, the integer disjunction $\pi_j = \lfloor -A_j^\top w \rfloor$ (when $\{-A_j^\top w\} \le t^\star$) or $\lceil -A_j^\top w \rceil$ (when $\{-A_j^\top w\} > t^\star$) yields a trivial-normalized CGP feasible point $(g, h, u, v)$ with $g_j = -(1 - t^\star)\Phi_{w, t^\star}(-A_j)$ and $h = -(1 - t^\star)\Phi_{w, t^\star}(-b)$.

**Main declarations**

- `PaperLib.Optimization.SplitCuts.subaddTent`, `PaperLib.Optimization.SplitCuts.subaddPhi`, `PaperLib.Optimization.SplitCuts.subaddCutVec`: the Ch\'etelat--Lodi scalar tent, vector subadditive function, and cut coefficient vector.
- `PaperLib.Optimization.SplitCuts.subaddTent_add_le`, `PaperLib.Optimization.SplitCuts.subaddPhi_add_le`, `PaperLib.Optimization.SplitCuts.subaddPhi_neg_nonpos_of_nonneg`, `PaperLib.Optimization.SplitCuts.validHalfspaceIneq_pureIntRegion_subaddCut`, `PaperLib.Optimization.SplitCuts.validHalfspaceIneq_convexHull_pureIntRegion_subaddCut`: subadditivity and cut validity for pure-integer programs.
- `PaperLib.Optimization.SplitCuts.subaddCut_slack_ge_of_ge`, `PaperLib.Optimization.SplitCuts.subaddCut_slack_mul_ge_of_le`, `PaperLib.Optimization.SplitCuts.subaddCut_dominates_of_eq_fract_neg_dotProduct`: global dominance of the threshold $t^\star = \{-b^\top w\}$.
- `PaperLib.Optimization.SplitCuts.subaddSplitDisj`, `PaperLib.Optimization.SplitCuts.subaddSplitEta`, `PaperLib.Optimization.SplitCuts.subaddSplitU`, `PaperLib.Optimization.SplitCuts.subaddSplitV`, `PaperLib.Optimization.SplitCuts.subaddSplitG`, `PaperLib.Optimization.SplitCuts.subaddSplitH`, `PaperLib.Optimization.SplitCuts.subaddSplitG_eq`, `PaperLib.Optimization.SplitCuts.subaddSplitH_eq`, `PaperLib.Optimization.SplitCuts.subaddSplit_isCgpFeasible_trivial`, `PaperLib.Optimization.SplitCuts.subaddSplit_ineq_iff_subaddCut`: split-cut realization and CGP feasibility.

**Literature-linked results**

- *theorem, close match* — Global subadditivity of subaddTent and subaddPhi, pure-integer cut validity, dominance of the fractional-part threshold, and realization as feasible CGP solutions. (33 declarations; Andersen, Cornuéjols & Li 2005; Cornuéjols 2007; Caprara & Letchford 2003)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Andersen, Cornuéjols & Li 2005](https://doi.org/10.1287/mnsc.1050.0382), *Reduce-and-Split Cuts: Improving the Performance of Mixed-Integer Gomory Cuts*; [Cornuéjols 2007](https://doi.org/10.1007/s10107-006-0086-0), *Valid inequalities for mixed integer linear programs*; [Cook, Kannan & Schrijver 1990](https://doi.org/10.1007/bf01580858), *Chvátal closures for mixed integer programming problems*; [Caprara & Letchford 2003](https://doi.org/10.1007/s10107-002-0320-3), *On the separation of split cuts and related inequalities*


### Stiemke's Theorem of the Alternative

`PaperLib.Optimization.IntegerProgramming.Stiemke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/Stiemke.lean) · 4 public theorems · 0 definitions · 215 lines

This module establishes Stiemke's theorem of the alternative for homogeneous and constant-row-sum linear systems over an arbitrary linearly ordered field `K`, proved under standard Lean axioms from Fourier–Motzkin feasibility duality (`Matrix.exists_mulVec_le_iff_not_exists_dual`):

- `Matrix.exists_pos_mulVec_eq_zero_iff` and `Matrix.xor_exists_pos_mulVec_eq_zero`: either there exists a strictly positive vector `y : m → K` satisfying `Aᵀ *ᵥ y = 0`, or there exists a vector `z : n → K` such that `A *ᵥ z ≥ 0` and `A *ᵥ z ≠ 0`, and never both.
- `Matrix.exists_pos_mulVec_eq_const_iff`: there exist a strictly positive vector `y : m → K` and a scalar `μ : K` with `Aᵀ *ᵥ y = fun _ ↦ μ` if and only if no zero-sum vector `z : n → K` satisfies `A *ᵥ z ≥ 0` and `A *ᵥ z ≠ 0`.
- `Matrix.exists_nontrivial_stiemke_separation`: nontrivial separation witnesses on `Fin 2 → ℝ` realizing both alternatives.

**Main declarations**

- `Matrix.exists_pos_mulVec_eq_zero_iff`: equivalence form of Stiemke's theorem of the alternative over any linearly ordered field.
- `Matrix.xor_exists_pos_mulVec_eq_zero`: exclusive-or form of Stiemke's theorem of the alternative.
- `Matrix.exists_pos_mulVec_eq_const_iff`: constant-right-hand-side variant of Stiemke's theorem for zero-sum primal vectors.
- `Matrix.exists_nontrivial_stiemke_separation`: nontrivial separation witnesses on `Fin 2 → ℝ` exhibiting matrices realizing each branch of Stiemke's alternative.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence, exclusive-or, and constant-row-sum forms of Stiemke's theorem of the alternative over arbitrary linearly ordered fields. (4 declarations; Dantzig & Curtis Eaves 1973; Mangasarian 1994; Bachem & Kern 1992)

**Sources**: [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Bachem & Kern 1992](https://doi.org/10.1007/978-3-642-58152-6), *Linear Programming Duality*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dantzig & Curtis Eaves 1973](https://doi.org/10.1016/0097-3165(73)90004-6), *Fourier-Motzkin elimination and its dual*


### Symmetry Detection Graphs, Salvagnin Constructions, and Amalgamation

`PaperLib.Optimization.IntegerProgramming.SymmetryDetectionGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/SymmetryDetectionGraph.lean) · 15 public theorems · 7 definitions · 821 lines

General and mixed-integer linear symmetry detection graphs (`IsGeneralSDG`, `LinearMIP.IsSDG`), Salvagnin's bipartite formulation graph (`LinearMIP.salvagninSDG`) and its unconditionally anchored extension (`LinearMIP.anchoredSalvagninSDG`), constraint joining (`LinearMIP.joinConstraints`), and merged SDG amalgamation theorems under standard Lean axioms, together with an explicit sharpness counterexample when anchor-color separation is omitted.

**Main declarations**

- **General and linear SDGs**: `Optimization.IsGeneralSDG`, `Optimization.LinearMIP.IsSDG`, `Optimization.LinearMIP.isSDG_iff_isGeneralSDG`.
- **Salvagnin bipartite and anchored SDGs**: `Optimization.LinearMIP.salvagninSDG`, `Optimization.LinearMIP.salvagninSDG_aut_iff_isFormulationSymmetry`, `Optimization.LinearMIP.salvagninSDG_isSDG`, `Optimization.LinearMIP.anchoredSalvagninSDG`, `Optimization.LinearMIP.anchoredSalvagninSDG_isAnchored`, `Optimization.LinearMIP.anchoredSalvagninSDG_aut_iff_isFormulationSymmetry`, `Optimization.LinearMIP.anchoredSalvagninSDG_isSDG`.
- **Constraint joining and SDG amalgamation**: `Optimization.LinearMIP.joinConstraints`, `Optimization.LinearMIP.joinConstraints_feasible_iff`, `Optimization.LinearMIP.IsSymmetry.joinConstraints`, `Optimization.isGeneralSDG_amalgamate`, `Optimization.isGeneralSDG_amalgamate_add`, `Optimization.LinearMIP.isSDG_amalgamate`, `Optimization.LinearMIP.anchoredSalvagninSDG_amalgamate_isSDG`, `Optimization.LinearMIP.exists_anchored_sdgs_amalgamate_not_isSDG`.

**Literature-linked results**

- *theorem, exact match* — Proves exact correspondence between color-preserving automorphisms of Salvagnin's bipartite and anchored graphs and LinearMIP formulation symmetries, together with multi-block SDG amalgamation. (49 declarations; Liberti 2010; Pfetsch & Rehn 2018; Margot 2009)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Liberti 2010](https://doi.org/10.1007/s10107-010-0351-0), *Reformulations in mathematical programming: automatic symmetry detection and exploitation*; [Pfetsch & Rehn 2018](https://doi.org/10.1007/s12532-018-0140-y), *A computational comparison of symmetry handling methods for mixed integer programs*; [Margot 2009](https://doi.org/10.1007/978-3-540-68279-0_17), *Symmetry in Integer Linear Programming*


### 3-Dimensional Monge Sequences and North-West-Up Optimality

`PaperLib.Optimization.IntegerProgramming.ThreeDimMonge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/ThreeDimMonge.lean) · 5 public theorems · 1 definitions · 1,471 lines

This module formalizes Rudolf's necessary and sufficient characterization (1998) of 3-dimensional Monge sequences for the 3-way axial transportation problem and proves optimality of the generalized 3D North-West-Up greedy algorithm (`Matrix.northWestUp`).

**Main declarations**

- `Matrix.IsThreeDimMongeSequence`, `Matrix.isThreeDimMongeSequence_def`, `Matrix.isThreeDimMongeSequence_iff`: Rudolf's 3D Monge sequence predicate.
- `Matrix.northWestUp_isMinOn_of_isThreeDimMongeSequence`, `Matrix.isThreeDimMongeSequence_of_forall_northWestUp_isMinOn`, `Matrix.isThreeDimMongeSequence_iff_forall_northWestUp_isMinOn`: necessity and sufficiency characterizing optimality of generalized 3D North-West-Up.

**Literature-linked results**

- *theorem, close match* — Proves that a complete ordering of Fin l x Fin m x Fin n makes the 3D North-West-Up greedy algorithm optimal for all nonnegative equal-sum 1-marginals if and only if it is a 3-dimensional Monge sequence. (5 declarations; Burkard, Klinz & Rudolf 1996; Bein, Brucker, Park & Pathak 1995)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Burkard, Klinz & Rudolf 1996](https://doi.org/10.1016/0166-218x(95)00103-x), *Perspectives of Monge properties in optimization*; [Bein, Brucker, Park & Pathak 1995](https://doi.org/10.1016/0166-218x(93)e0121-e), *A Monge property for the d-dimensional transportation problem*


### Totally Unimodular Matrices and Hoffman–Kruskal Integrality

`PaperLib.Optimization.IntegerProgramming.TotalUnimodularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/TotalUnimodularity.lean) · 29 public theorems · 0 definitions · 623 lines

This module extends Mathlib's `Matrix.IsTotallyUnimodular` with algebraic closure operations and proves the Hoffman–Kruskal extreme-point integrality theorem together with integer-hull exactness for bounded totally unimodular polyhedra:

- **Closure properties of totally unimodular matrices**: row and column sign scalings, matrix negation `-A`, zero and identity matrices, row duplication `fromRows A A`, two-sided row stacking `fromRows A (-A)`, negative identity row extension `fromRows A (-1)`, signed unit-row extension, and full two-sided box-and-row stacking `fromRows (fromRows A (-A)) (fromRows 1 (-1))` over any commutative ring.
- **Extreme-point generation of bounded half-space polyhedra**: finiteness of `Set.extremePoints ℝ (A.halfspacePolyhedron b)` when `[Finite m] [Fintype n]` and the Minkowski–Krein–Milman identity `convexHull ℝ (Set.extremePoints ℝ (A.halfspacePolyhedron b)) = A.halfspacePolyhedron b` for bounded half-space polyhedra.
- **Hoffman–Kruskal theorem**: for a totally unimodular integer matrix `A : Matrix m n ℤ` and integer vector `b : m → ℤ`, every extreme point of `(A.map (Int.cast : ℤ → ℝ)).halfspacePolyhedron (fun i ↦ (b i : ℝ))` belongs to `intPoints n`, and similarly for two-sided box and row-bounded polyhedra `{x | ℓ ≤ x ∧ x ≤ u ∧ b₁ ≤ A *ᵥ x ∧ A *ᵥ x ≤ b₂}`.
- **Integer-hull exactness and sharpness**: when a totally unimodular integer half-space polyhedron `P` is bounded (in particular for any two-sided box-and-row system), `integerHull P = P`; dropping total unimodularity on `Fin 2 → ℝ` for `[2I; -I] x ≤ (1, 0)` yields the fractional extreme point `(1/2, 1/2) ∉ intPoints (Fin 2)` and strict inclusion `integerHull P ≠ P`.

**Main declarations**

- `Matrix.IsTotallyUnimodular.mul_row_sign`, `Matrix.IsTotallyUnimodular.mul_col_sign`, `Matrix.IsTotallyUnimodular.neg`, `Matrix.neg_isTotallyUnimodular_iff`: sign-scaling and negation invariance of `Matrix.IsTotallyUnimodular`.
- `Matrix.fromRows_self_isTotallyUnimodular_iff`, `Matrix.fromRows_neg_self_isTotallyUnimodular_iff`, `Matrix.fromRows_neg_one_isTotallyUnimodular_iff`, `Matrix.fromRows_twoSided_isTotallyUnimodular_iff`: row-duplication, negated-copy, negative identity, and four-block two-sided stacking characterizations for `Matrix.IsTotallyUnimodular`.
- `Matrix.finite_extremePoints_halfspacePolyhedron`, `Matrix.convexHull_extremePoints_halfspacePolyhedron`: finiteness of extreme points of finite-row half-space polyhedra and `convexHull` recovery under boundedness.
- `Matrix.IsTotallyUnimodular.extremePoints_halfspacePolyhedron_subset_intPoints`, `Matrix.IsTotallyUnimodular.extremePoints_box_inter_subset_intPoints`: Hoffman–Kruskal integrality of extreme points for half-space and two-sided box-and-row polyhedra.
- `Matrix.IsTotallyUnimodular.integerHull_halfspacePolyhedron_eq`, `Matrix.IsTotallyUnimodular.integerHull_box_inter_eq`: equality `integerHull P = P` for bounded totally unimodular polyhedra and two-sided box-constrained systems.

**Literature-linked results**

- *theorem, exact match* — Proves algebraic closure properties of totally unimodular matrices and the Hoffman-Kruskal theorem establishing extreme-point integrality and integer-hull exactness for bounded TU polyhedra. (29 declarations; Hoffman & Kruskal 1957; Conforti, Cornuéjols & Zambelli 2014; Nemhauser & Wolsey 1988)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Totally Balanced Matrices, Doubly Lexical Orderings, and Fulkerson–Hoffman–Oppenheim Integrality

`PaperLib.Optimization.IntegerProgramming.TotallyBalanced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/TotallyBalanced.lean) · 31 public theorems · 10 definitions · 1,424 lines

This module develops the combinatorial and polyhedral theory of totally balanced `{0, 1}`-matrices, Lubiw's doubly lexical / $\Gamma$-free characterization, and the Fulkerson–Hoffman–Oppenheim extreme-point integrality theorem for set-partitioning and set-packing equality polyhedra:

- **Totally balanced matrices** (`Matrix.IsTotallyBalanced`): `{0, 1}`-matrices containing no $k \times k$ ($k \ge 3$) square submatrix with pairwise distinct columns and all row and column sums equal to `2` (equivalently, no such $k \times k$ submatrix for any `k > 0`), together with unconditional closure under submatrices, transposition, and row/column permutations.
- **$\Gamma$-free and doubly lexical matrices** (`Matrix.IsGammaFree`, `Matrix.IsDoublyLexical`): matrices avoiding the $2 \times 2$ $\Gamma$-subconfiguration `[[1, 1], [1, 0]]`, and matrices whose rows and columns are simultaneously sorted in right-to-left / bottom-to-top binary lexicographical order via maximizing `∑ i j, 2^(i + j) * M i j` (`Matrix.exists_perm_isDoublyLexical`).
- **Lubiw's characterization** (`Matrix.isTotallyBalanced_iff_exists_perm_isGammaFree`): a `{0, 1}` matrix is totally balanced if and only if some row and column permutation is $\Gamma$-free.
- **Fulkerson–Hoffman–Oppenheim extreme-point integrality** (`Matrix.IsTotallyBalanced.extremePoints_setPartitionPolyhedron_subset_zeroOne`, `Matrix.IsTotallyBalanced.integerHull_setPartitionPolyhedron_eq`): for any finite totally balanced matrix `A : Matrix m n ℤ`, every extreme point of `{x : n → ℝ | (∀ j, 0 ≤ x j) ∧ A *ᵥ x = 1}` has entries in `{0, 1}` (and hence lies in `intPoints n`), and when every column of `A` is nonzero the integer hull coincides with the polyhedron.
- **Nontrivial separation witnesses on `Fin 3`**: a $3 \times 3$ $\Gamma$-free totally balanced matrix whose equality polyhedron matches its integer hull, contrasted with `oddCycleSumMatrix` (not totally balanced, with fractional extreme point `(1/2, 1/2, 1/2)`).

**Main declarations**

- `Matrix.IsTotallyBalanced`, `Matrix.isTotallyBalanced_iff_forall_pos`, `Matrix.IsTotallyBalanced.submatrix`, `Matrix.isTotallyBalanced_transpose_iff`: totally balanced `{0, 1}`-matrices and structural closure laws.
- `Matrix.IsGammaFree`, `Matrix.IsDoublyLexical`, `Matrix.lexWeight`, `Matrix.exists_perm_isDoublyLexical`: $\Gamma$-free matrices and existence of doubly lexical orderings.
- `Matrix.IsGammaFree.isTotallyBalanced`, `Matrix.IsTotallyBalanced.isGammaFree_of_isDoublyLexical`, `Matrix.isTotallyBalanced_iff_exists_perm_isGammaFree`: Lubiw's equivalence theorem.
- `Matrix.setPartitionPolyhedron`, `Matrix.IsTotallyBalanced.extremePoints_setPartitionPolyhedron_subset_zeroOne`, `Matrix.IsTotallyBalanced.extremePoints_setPartitionPolyhedron_subset_intPoints`, `Matrix.IsTotallyBalanced.integerHull_setPartitionPolyhedron_eq`: Fulkerson–Hoffman–Oppenheim integrality.
- `Matrix.gammaFreeExampleThree`, `Matrix.isTotallyBalanced_gammaFreeExampleThree`, `Matrix.not_isTotallyBalanced_oddCycleSumMatrix`, `Matrix.half_mem_extremePoints_oddCycleSetPartitionPolyhedron`, `Matrix.exists_nontrivial_totallyBalanced_separation`: `Fin 3` witnesses and separation.

**Literature-linked results**

- *theorem, exact match* — Proves existence of doubly lexical permutations, Lubiw's equivalence between total balancedness and permutable Gamma-freeness, and extreme-point integrality of totally balanced set-partitioning and set-packing polyhedra. (31 declarations; Lubiw 1987; Hoffman, Kolen & Sakarovitch 1985; Fulkerson, Hoffman & Oppenheim 1974; Conforti, Cornuéjols & Zambelli 2014)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Hoffman, Kolen & Sakarovitch 1985](https://doi.org/10.1137/0606070), *Totally-Balanced and Greedy Matrices*; [Lubiw 1987](https://doi.org/10.1137/0216057), *Doubly Lexical Orderings of Matrices*; [Fulkerson, Hoffman & Oppenheim 1974](https://doi.org/10.1007/bfb0121244), *On balanced matrices*


### Axial Transportation Polytopes, Total Unimodularity, and 3D North-West-Up Monge Sequences

`PaperLib.Optimization.IntegerProgramming.TransportationPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/TransportationPolytope.lean) · 29 public theorems · 9 definitions · 1,098 lines

This module formalizes 2-way and 3-way axial transportation polytopes on finite index sets, two-way total unimodularity, and the generalized 3-way North-West-Up greedy algorithm:

1. **2-way transportation polytopes and total unimodularity**: `Matrix.twoWaySumMatrix` encodes row and column sums of `l × m` tables; negating its column-sum rows and transposing places it in `isTotallyUnimodular_of_single_sub_single`, proving `Matrix.isTotallyUnimodular_twoWaySumMatrix` and integrality of vertices of integer-marginal 2-way transportation polytopes `Matrix.extremePoints_twoWayTransportationPolytope_subset_intPoints`.
2. **3-way axial transportation polytopes**: `Matrix.threeWaySumMatrix` and `Matrix.threeWayTransportationPolytope` formalize 3-way tables with fixed 1-marginals, along with convexity, closedness, and compactness.
3. **Generalized 3D North-West-Up algorithm**: `Matrix.northWestUp` processes any complete `Nodup` ordering `seq : List (l × m × n)` greedily, producing a feasible solution in `threeWayTransportationPolytope` whenever `0 ≤ a₁, a₂, a₃` and `∑ a₁ = ∑ a₂ = ∑ a₃`, and preserving integrality (`Matrix.northWestUp_int_mem`).

**Main declarations**

- `Matrix.twoWaySumMatrix`, `Matrix.twoWayTransportationPolytope`, `Matrix.isTotallyUnimodular_twoWaySumMatrix`, `Matrix.extremePoints_twoWayTransportationPolytope_subset_intPoints`: 2-way transportation polytopes, total unimodularity, and integral extreme points.
- `Matrix.threeWaySumMatrix`, `Matrix.threeWayTransportationPolytope`, `Matrix.isCompact_threeWayTransportationPolytope`: 3-way axial transportation polytopes.
- `Matrix.northWestUp`, `Matrix.northWestUp_eq_zero_of_notMem`, `Matrix.northWestUp_cons_of_notMem`, `Matrix.northWestUp_append_of_min_eq_zero`, `Matrix.northWestUp_mem_threeWayTransportationPolytope_of_nodup`, `Matrix.northWestUp_mem_threeWayTransportationPolytope`, `Matrix.northWestUp_int_mem_of_nodup`, `Matrix.northWestUp_int_mem`: generalized 3D North-West-Up algorithm, prefix/sublist properties, real feasibility, and integrality.

**Literature-linked results**

- *theorem, exact match* — Proves total unimodularity and integer-vertex exactness for 2-way transportation polytopes together with compactness and integral feasibility preservation of 3D North-West-Up. (29 declarations; Hoffman & Kruskal 1957; Burkard, Klinz & Rudolf 1996; Bein, Brucker, Park & Pathak 1995; Nemhauser & Wolsey 1988)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [De Loera, Hemmecke & Köppe 2012](https://doi.org/10.1137/1.9781611972443), *Algebraic and Geometric Ideas in the Theory of Discrete Optimization*; [Burkard, Klinz & Rudolf 1996](https://doi.org/10.1016/0166-218x(95)00103-x), *Perspectives of Monge properties in optimization*; [Bein, Brucker, Park & Pathak 1995](https://doi.org/10.1016/0166-218x(93)e0121-e), *A Monge property for the d-dimensional transportation problem*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Coordinate Permutation Orbits, Blockwise Rearrangement, and Unary Threshold Extended Formulations

`PaperLib.Optimization.IntegerProgramming.UnaryThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/UnaryThreshold.lean) · 52 public theorems · 10 definitions · 778 lines

Reusable optimization infrastructure under standard Lean axioms for permutation symmetry groups of mixed-binary linear programs: the left coordinate-permutation action `vecPerm`, Young subgroups preserving a variable coloring `cls : ι → κ` and their product decomposition across color fibers, blockwise non-increasing rearrangements `blockSortedDesc`, Hardy–Littlewood–Pólya rearrangement maximization of linear forms over Young subgroups, unary threshold linking constraints `IsUnaryThresholdLinked`, and the exact binary extended formulation collapsing exponentially large Young-orbit cut families into a single aggregated linear inequality.

**Main declarations**

- **Coordinate permutation action**: `Optimization.vecPerm`, `Optimization.vecPerm_mul`, `Optimization.vecPerm_comp_eq`, `Optimization.vecPerm_injective`, `Optimization.vecPerm_inv_eq_self_iff`, `Optimization.isBinaryVec_vecPerm_iff`, `Optimization.isUnitIntervalVec_vecPerm_iff`, `Optimization.sum_vecPerm`, `Optimization.dotProduct_vecPerm`, `Optimization.dotProduct_vecPerm_right`, `Optimization.dotProduct_eq_forall_iff`.
- **Young subgroups and color fibers**: `Optimization.youngSubgroup`, `Optimization.classFinset`, `Optimization.disjoint_classFinset`, `Optimization.sum_classFinset`, `Optimization.youngSubgroupMulEquiv`.
- **Blockwise non-increasing rearrangement**: `Optimization.blockSortedDescEquiv`, `Optimization.blockSortedDesc`, `Optimization.eq_of_antitone_of_exists_perm`, `Optimization.exists_equiv_blockSortedDesc`, `Optimization.antitone_blockSortedDesc`, `Optimization.sum_blockSortedDesc`, `Optimization.blockSortedDesc_vecPerm_of_stabilizes`, `Optimization.blockSortedDesc_vecPerm_inv_of_stabilizes`.
- **Rearrangement maximization over Young subgroups**: `Optimization.dotProduct_vecPerm_le_sum_blockSortedDesc`, `Optimization.exists_mem_youngSubgroup_dotProduct_eq`, `Optimization.forall_mem_youngSubgroup_cut_le_iff`, `Optimization.exists_mem_youngSubgroup_cut_violated_iff`.
- **Unary threshold linking and binary extended formulation**: `Optimization.IsUnaryThresholdLinked`, `Optimization.unaryThresholdVec`, `Optimization.isBinaryVec_unaryThresholdVec`, `Optimization.antitone_unaryThresholdVec`, `Optimization.isUnaryThresholdLinked_unaryThresholdVec`, `Optimization.isUnaryThresholdLinked_iff_eq_unaryThresholdVec`, `Optimization.sum_unaryThresholdVec_eq_sum`, `Optimization.blockSortedDesc_eq_unaryThresholdVec`, `Optimization.youngSubgroup_cut_iff_extended`.
- **Sharpness and separation witnesses**: `Optimization.exists_fractional_unaryThresholdLinked_ne_blockSortedDesc`, `Optimization.exists_fin4_twoBlock_extended_cut_separation`.

**Literature-linked results**

- *theorem, close match* — Proves fiberwise product decomposition of Young subgroups, Hardy-Littlewood-Polya rearrangement maximization over Young orbits, and exact binary collapse of exponential orbit-cut families via unary threshold variables. (52 declarations; Kaibel & Pfetsch 2007; Ostrowski, Linderoth, Rossi & Smriglio 2009; Margot 2009)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Wolsey 2020](https://doi.org/10.1002/9781119606475), *Integer Programming*; [Kaibel & Pfetsch 2007](https://doi.org/10.1007/s10107-006-0081-5), *Packing and partitioning orbitopes*; [Ostrowski, Linderoth, Rossi & Smriglio 2009](https://doi.org/10.1007/s10107-009-0273-x), *Orbital branching*; [Margot 2009](https://doi.org/10.1007/978-3-540-68279-0_17), *Symmetry in Integer Linear Programming*


### Matrix Summation, Entrywise Ratios, and Binary-Box Optimization

`PaperLib.Optimization.IntegerProgramming.UnitCommitment.MatrixSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/UnitCommitment/MatrixSum.lean) · 83 public theorems · 12 definitions · 692 lines

Flags: 2 formalization caveats

Reusable matrix-aggregation, Hadamard-product bounding, entrywise-ratio, and binary/unit-box optimization foundations built on canonical `Mathlib` carriers (`Matrix`, `Matrix.hadamard`, `Matrix.mulVec`, `Matrix.vecMul`, `Matrix.trace`, `Convex`, and `IsMaxOn`).

**Main definitions**

- **Row, column, and grand sums**: `PaperLib.UnitCommitment.rowSum`, `PaperLib.UnitCommitment.colSum`, `PaperLib.UnitCommitment.grandSum`, `PaperLib.UnitCommitment.rowSumLinearMap`, `PaperLib.UnitCommitment.colSumLinearMap`, `PaperLib.UnitCommitment.grandSumLinearMap`.
- **Entrywise ratios**: `PaperLib.UnitCommitment.entrywiseVecDiv`, `PaperLib.UnitCommitment.entrywiseDiv`.
- **Binary and unit-box predicates**: `PaperLib.UnitCommitment.IsBinaryVec`, `PaperLib.UnitCommitment.IsUnitBoxVec`, `PaperLib.UnitCommitment.IsBinaryMatrix`, `PaperLib.UnitCommitment.IsUnitBoxMatrix`.

**Main results**

- **Sum linearity, transposition, and matrix identities**: `PaperLib.UnitCommitment.rowSum_apply`, `PaperLib.UnitCommitment.colSum_apply`, `PaperLib.UnitCommitment.grandSum_def`, `PaperLib.UnitCommitment.rowSum_zero`, `PaperLib.UnitCommitment.colSum_zero`, `PaperLib.UnitCommitment.grandSum_zero`, `PaperLib.UnitCommitment.rowSum_add`, `PaperLib.UnitCommitment.colSum_add`, `PaperLib.UnitCommitment.grandSum_add`, `PaperLib.UnitCommitment.rowSum_smul`, `PaperLib.UnitCommitment.colSum_smul`, `PaperLib.UnitCommitment.grandSum_smul`, `PaperLib.UnitCommitment.rowSum_transpose`, `PaperLib.UnitCommitment.colSum_transpose`, `PaperLib.UnitCommitment.grandSum_transpose`, `PaperLib.UnitCommitment.grandSum_eq_sum_rowSum`, `PaperLib.UnitCommitment.grandSum_eq_sum_colSum`, `PaperLib.UnitCommitment.rowSumLinearMap_apply`, `PaperLib.UnitCommitment.colSumLinearMap_apply`, `PaperLib.UnitCommitment.grandSumLinearMap_apply`, `PaperLib.UnitCommitment.rowSum_neg`, `PaperLib.UnitCommitment.colSum_neg`, `PaperLib.UnitCommitment.grandSum_neg`, `PaperLib.UnitCommitment.rowSum_sub`, `PaperLib.UnitCommitment.colSum_sub`, `PaperLib.UnitCommitment.grandSum_sub`, `PaperLib.UnitCommitment.rowSum_eq_mulVec_one`, `PaperLib.UnitCommitment.colSum_eq_vecMul_one`, `PaperLib.UnitCommitment.grandSum_eq_dotProduct_rowSum`, `PaperLib.UnitCommitment.grandSum_eq_dotProduct_colSum`, `PaperLib.UnitCommitment.grandSum_hadamard_eq_trace`, `PaperLib.UnitCommitment.grandSum_of_one`, `PaperLib.UnitCommitment.grandSum_hadamard_rowWeight`.
- **Order and Hadamard bounds**: `PaperLib.UnitCommitment.rowSum_mono`, `PaperLib.UnitCommitment.colSum_mono`, `PaperLib.UnitCommitment.grandSum_mono`, `PaperLib.UnitCommitment.rowSum_nonneg`, `PaperLib.UnitCommitment.colSum_nonneg`, `PaperLib.UnitCommitment.grandSum_nonneg`, `PaperLib.UnitCommitment.hadamard_nonneg`, `PaperLib.UnitCommitment.hadamard_le_of_nonneg_of_le_one`, `PaperLib.UnitCommitment.rowSum_hadamard_le_rowSum`, `PaperLib.UnitCommitment.colSum_hadamard_le_colSum`, `PaperLib.UnitCommitment.grandSum_hadamard_le_grandSum`.
- **Entrywise ratios**: `PaperLib.UnitCommitment.entrywiseVecDiv_apply`, `PaperLib.UnitCommitment.entrywiseDiv_apply`, `PaperLib.UnitCommitment.entrywiseVecDiv_nonneg`, `PaperLib.UnitCommitment.entrywiseVecDiv_le_one`, `PaperLib.UnitCommitment.entrywiseVecDiv_mono_left`, `PaperLib.UnitCommitment.entrywiseVecDiv_mul_cancel`, `PaperLib.UnitCommitment.entrywiseDiv_nonneg`, `PaperLib.UnitCommitment.entrywiseDiv_le_one`, `PaperLib.UnitCommitment.entrywiseDiv_mono_left`, `PaperLib.UnitCommitment.entrywiseDiv_mul_cancel`.
- **Binary `{0, 1}` and unit-box `[0, 1]` sets**: `PaperLib.UnitCommitment.isBinaryVec_def`, `PaperLib.UnitCommitment.isBinaryVec_iff`, `PaperLib.UnitCommitment.isUnitBoxVec_def`, `PaperLib.UnitCommitment.isUnitBoxVec_iff`, `PaperLib.UnitCommitment.isBinaryMatrix_def`, `PaperLib.UnitCommitment.isBinaryMatrix_iff`, `PaperLib.UnitCommitment.isUnitBoxMatrix_def`, `PaperLib.UnitCommitment.isUnitBoxMatrix_iff`, `PaperLib.UnitCommitment.IsBinaryVec.isUnitBoxVec`, `PaperLib.UnitCommitment.IsBinaryMatrix.isUnitBoxMatrix`, `PaperLib.UnitCommitment.IsBinaryMatrix.zero`, `PaperLib.UnitCommitment.IsBinaryMatrix.of_one`, `PaperLib.UnitCommitment.IsBinaryMatrix.hadamard`, `PaperLib.UnitCommitment.IsBinaryMatrix.hadamard_self`, `PaperLib.UnitCommitment.IsBinaryMatrix.complement`, `PaperLib.UnitCommitment.convex_isUnitBoxVec`, `PaperLib.UnitCommitment.convex_isUnitBoxMatrix`.
- **Finite optimization, LP relaxations, and witnesses**: `PaperLib.UnitCommitment.finite_isBinaryVec`, `PaperLib.UnitCommitment.finite_isBinaryMatrix`, `PaperLib.UnitCommitment.exists_max_of_finite_binary`, `PaperLib.UnitCommitment.lpRelaxation_le_bound`, `PaperLib.UnitCommitment.isMaxOn_of_relaxation_max`, `PaperLib.UnitCommitment.isBinaryMatrix_of_one_fin_one`, `PaperLib.UnitCommitment.grandSum_of_one_fin_one`, `PaperLib.UnitCommitment.not_isBinaryMatrix_of_two_fin_one`, `PaperLib.UnitCommitment.not_isUnitBoxMatrix_of_two_fin_one`, `PaperLib.UnitCommitment.isBinaryMatrix_of_one_fin_two`, `PaperLib.UnitCommitment.not_isBinaryMatrix_of_two_fin_two`, `PaperLib.UnitCommitment.not_isUnitBoxMatrix_of_two_fin_two`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Frangioni, Gentile & Lacalandra 2008](https://doi.org/10.1109/tpwrs.2008.2004744), *Tighter Approximated MILP Formulations for Unit Commitment Problems*; [Knueven, Ostrowski & Watson 2020](https://doi.org/10.1287/ijoc.2019.0944), *On Mixed-Integer Programming Formulations for the Unit Commitment Problem*


### Discrete-Time Minimum Up-Time and Down-Time Constraints

`PaperLib.Optimization.IntegerProgramming.UnitCommitment.MinUpDown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/UnitCommitment/MinUpDown.lean) · 68 public theorems · 9 definitions · 665 lines

Discrete-time start-up/shut-down transition balance, canonical binary transition indicators, backward sliding-window sums, minimum up-time and down-time inequalities, persistence and active-duration lower bounds, contiguous-block schedules, and polyhedral convexity over `Fin T`.

**Main definitions**

- `PaperLib.UnitCommitment.IsStartShutConsistent`, `PaperLib.UnitCommitment.IsStartShutExclusive`: start-up/shut-down transition balance and mutual exclusivity.
- `PaperLib.UnitCommitment.startUpVec`, `PaperLib.UnitCommitment.shutDownVec`: canonical binary transition indicators.
- `PaperLib.UnitCommitment.backwardWindow`, `PaperLib.UnitCommitment.windowSum`: backward `m`-period window filter and aggregated window sum.
- `PaperLib.UnitCommitment.IsMinUpWindow`, `PaperLib.UnitCommitment.IsMinDownWindow`: minimum up-time and down-time window constraints.
- `PaperLib.UnitCommitment.blockIndicator`: contiguous active-block indicator on `[a, b)`.

**Main results**

- `PaperLib.UnitCommitment.IsStartShutConsistent.eq_initial_add_sum`: prefix telescoping identity.
- `PaperLib.UnitCommitment.startUpVec_shutDownVec_consistent`, `PaperLib.UnitCommitment.eq_startUpVec_and_shutDownVec`, `PaperLib.UnitCommitment.eq_startUpVec_and_shutDownVec_of_exclusive`: consistency and uniqueness of canonical binary transition indicators under mutual exclusivity.
- `PaperLib.UnitCommitment.IsMinUpWindow.eq_one_of_startUp_eq_one`, `PaperLib.UnitCommitment.IsMinDownWindow.eq_zero_of_shutDown_eq_one`, `PaperLib.UnitCommitment.IsMinUpWindow.sum_ge_min_of_startUp_eq_one`, `PaperLib.UnitCommitment.IsMinUpWindow.sum_ge_of_interior_startUp`, `PaperLib.UnitCommitment.IsMinUpWindow.mono`, `PaperLib.UnitCommitment.IsMinDownWindow.mono`: minimum up/down-time persistence, active-duration bounds, and monotonicity.
- `PaperLib.UnitCommitment.blockIndicator_isMinUpWindow`, `PaperLib.UnitCommitment.blockIndicator_isMinDownWindow`, `PaperLib.UnitCommitment.convex_isStartShutConsistent`, `PaperLib.UnitCommitment.convex_isMinUpWindow`, `PaperLib.UnitCommitment.convex_isMinDownWindow`: contiguous-block feasibility and convexity of the continuous relaxation.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lee, Leung & Margot 2004](https://doi.org/10.1016/j.disopt.2003.12.001), *Min-up/min-down polytopes*; [Frangioni, Gentile & Lacalandra 2008](https://doi.org/10.1109/tpwrs.2008.2004744), *Tighter Approximated MILP Formulations for Unit Commitment Problems*; [Knueven, Ostrowski & Watson 2020](https://doi.org/10.1287/ijoc.2019.0944), *On Mixed-Integer Programming Formulations for the Unit Commitment Problem*


### Rajan–Takriti Multi-Period Minimum Up-Time and Down-Time Integer Hull

`PaperLib.Optimization.IntegerProgramming.UnitCommitment.RajanTakriti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/UnitCommitment/RajanTakriti.lean) · 75 public theorems · 20 definitions · 962 lines

Rajan–Takriti (2005) integer-hull theorem for the single-unit multi-period minimum up/down-time polytope over `Fin T ⊕ Fin T ⊕ Fin T → ℝ`, built on `MinUpDown` and `DifferenceConstraints`.

**Main definitions**

- `PaperLib.UnitCommitment.commitU`, `PaperLib.UnitCommitment.commitV`, `PaperLib.UnitCommitment.commitW`, `PaperLib.UnitCommitment.commitVec`: coordinate projections and assembly on `Fin T ⊕ Fin T ⊕ Fin T → R`.
- `PaperLib.UnitCommitment.minUpDownPolytope`: continuous relaxation polytope of the Rajan–Takriti minimum up/down-time formulation.
- `PaperLib.UnitCommitment.prefixStartSum`, `PaperLib.UnitCommitment.yExt`, `PaperLib.UnitCommitment.consistentSubmodule`, `PaperLib.UnitCommitment.toDiffCoord`, `PaperLib.UnitCommitment.ofDiffCoord`, `PaperLib.UnitCommitment.consistentEquiv`: prefix-sum coordinates and unimodular `R`-linear equivalence on consistent trajectories.
- `PaperLib.UnitCommitment.rtYOpt`, `PaperLib.UnitCommitment.rtZOpt`, `PaperLib.UnitCommitment.rtPos`, `PaperLib.UnitCommitment.rtNeg`, `PaperLib.UnitCommitment.rtRhs`, `PaperLib.UnitCommitment.rtDiffPolytope`: difference-constraint representation of `minUpDownPolytope`.

**Main results**

- `PaperLib.UnitCommitment.convex_minUpDownPolytope`, `PaperLib.UnitCommitment.unitBox_of_mem_minUpDownPolytope`, `PaperLib.UnitCommitment.mem_minUpDownPolytope_inter_intPoints_iff`, `PaperLib.UnitCommitment.mem_minUpDownPolytope_inter_intPoints_iff_canonical`: convexity, unit-box bounds, and canonical characterization of integer feasible points.
- `PaperLib.UnitCommitment.image_rtDiffPolytope_eq_minUpDownPolytope`, `PaperLib.UnitCommitment.extremePoints_minUpDownPolytope_subset_intPoints`, `PaperLib.UnitCommitment.extremePoints_minUpDownPolytope_binary`, `PaperLib.UnitCommitment.integerHull_minUpDownPolytope_eq`, `PaperLib.UnitCommitment.isRationalPolyhedron_minUpDownPolytope`: difference-constraint equivalence, extreme-point integrality, integer-hull theorem, and rational polyhedrality.
- `PaperLib.UnitCommitment.isMinUpWindow_one_iff`, `PaperLib.UnitCommitment.isMinDownWindow_one_iff`, `PaperLib.UnitCommitment.minUpDownPolytope_one_one`, `PaperLib.UnitCommitment.isMinUpWindow_iff_interior`, `PaperLib.UnitCommitment.isMinDownWindow_iff_interior`: `(1, 1)` specialization and interior-window equivalences.
- `PaperLib.UnitCommitment.exists_mem_minUpDownPolytope_zero_up_violating`, `PaperLib.UnitCommitment.not_isBounded_minUpDownPolytope_zero_zero`: sharpness witnesses for `1 ≤ mUp` and `1 ≤ mDown` (the half-integral decomposition witness is verified as a `private` theorem).

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Lee, Leung & Margot 2004](https://doi.org/10.1016/j.disopt.2003.12.001), *Min-up/min-down polytopes*; [Frangioni, Gentile & Lacalandra 2008](https://doi.org/10.1109/tpwrs.2008.2004744), *Tighter Approximated MILP Formulations for Unit Commitment Problems*; [Knueven, Ostrowski & Watson 2020](https://doi.org/10.1287/ijoc.2019.0944), *On Mixed-Integer Programming Formulations for the Unit Commitment Problem*


### The Cone of Valid Linear Inequalities and Single-Hyperplane Normalizations

`PaperLib.Optimization.IntegerProgramming.ValidCutCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/ValidCutCone.lean) · 27 public theorems · 5 definitions · 1,183 lines

This module develops the general polyhedral theory of the cone of valid linear inequalities `(l, β) ∈ StrongDual ℝ E × ℝ` (`l x ≤ β` for all `x ∈ P`) of a convex polyhedron `P` in a finite-dimensional real normed space `E`, following the Conforti–Wolsey valid-cut cone representation and single-hyperplane normalization theory:

1. **Valid cut set and valid cut cone**: `validCutSet P` is the closed convex pointed cone of all continuous linear inequalities valid for `P`, packaged as `validCutCone P : PointedCone ℝ (StrongDual ℝ E × ℝ)` and always containing the trivial inequality `(0, 1)`.
2. **Irredundant affine-envelope and facet presentations**: `IsIrredundantAffRep P πEq` and `IsIrredundantFacetRep P πLe` package linearly independent equation presentations of `affineSpan ℝ P` and intrinsic irredundant facet-defining inequality presentations of `P`, with existence theorems `exists_isIrredundantAffRep` and `exists_isIrredundantFacetRep_of_isConvexPolyhedron`.
3. **Conforti–Wolsey valid-cut cone representation**: for every nonempty polyhedron with finite irredundant affine-envelope and facet presentations, `validCutCone P` decomposes as the Minkowski sum of the pointed cone generated by `(0, 1)` and `Set.range πLe` with the linear subspace spanned by `Set.range πEq` (`validCutCone_eq_add_span`).
4. **Irredundancy and necessity of generators**: every facet generator (`πLe j₀`) and every affine-envelope generator (`πEq k₀`) is strictly necessary (`facet_generator_not_mem_cone_erase`, `affSpan_generator_not_mem_cone_erase`), while `(0, 1)` is necessary if and only if the reversed facet inequalities are jointly feasible on `affineSpan ℝ P` (`trivial_cut_not_mem_cone_iff`), witnessed in both regimes on `Fin 1 → ℝ` (`exists_trivial_cut_mem_cone_unitInterval`, `exists_trivial_cut_not_mem_cone_ray`).
5. **Single-hyperplane normalizations and facet correspondence**: nonzero extreme points of `{d ∈ validCutSet P | φ d ≤ 1}` (when `φ > 0` on nonzero valid cuts) or `{d ∈ validCutSet P | |φ d| ≤ 1}` (when `affineSpan ℝ P = ⊤` and `ker φ ∩ validCutSet P = {0}`) generate extreme rays of `validCutSet P` (`isExtremeRay_of_mem_extremePoints_hyperplane_le`, `isExtremeRay_of_mem_extremePoints_abs_le_one`), and every non-trivial extreme ray of a full-dimensional convex polyhedron is a positive multiple of a facet generator and defines a facet of `P` (`exists_pos_smul_eq_of_extremeRay_validCutCone`, `isFacet_of_extremeRay_validCutCone`).
6. **Coordinate-space linear-cut bridge**: `linearCutToCutPair` and `mem_validCutSet_linearCut_iff` identify `Optimization.LinearCut n` on `n → ℝ` with pairs in `StrongDual ℝ (n → ℝ) × ℝ`.

**Main declarations**

- `Optimization.IntegerProgramming.validCutSet`, `Optimization.IntegerProgramming.validCutCone`, `Optimization.IntegerProgramming.zero_one_mem_validCutSet`, `Optimization.IntegerProgramming.convex_validCutSet`, `Optimization.IntegerProgramming.isClosed_validCutSet`.
- `Optimization.IntegerProgramming.IsIrredundantAffRep`, `Optimization.IntegerProgramming.exists_isIrredundantAffRep`, `Optimization.IntegerProgramming.IsIrredundantFacetRep`, `Optimization.IntegerProgramming.exists_isIrredundantFacetRep_of_isConvexPolyhedron`.
- `Optimization.IntegerProgramming.validCutCone_eq_add_span`.
- `Optimization.IntegerProgramming.facet_generator_not_mem_cone_erase`, `Optimization.IntegerProgramming.affSpan_generator_not_mem_cone_erase`, `Optimization.IntegerProgramming.trivial_cut_not_mem_cone_iff`, `Optimization.IntegerProgramming.exists_trivial_cut_mem_cone_unitInterval`, `Optimization.IntegerProgramming.exists_trivial_cut_not_mem_cone_ray`.
- `Optimization.IntegerProgramming.isExtremeRay_of_mem_extremePoints_hyperplane_le`, `Optimization.IntegerProgramming.isExtremeRay_of_mem_extremePoints_abs_le_one`, `Optimization.IntegerProgramming.exists_pos_smul_eq_of_extremeRay_validCutCone`, `Optimization.IntegerProgramming.isFacet_of_extremeRay_validCutCone`.
- `Optimization.IntegerProgramming.linearCutToCutPair`, `Optimization.IntegerProgramming.mem_validCutSet_linearCut_iff`.

**Literature-linked results**

- *theorem, exact match* — Proves the Conforti-Wolsey conical generation decomposition of validCutCone from irredundant facet and equation systems and facet completeness under single-hyperplane normalizations. (27 declarations; Conforti, Cornuéjols & Zambelli 2014; Fischetti, Lodi & Tramontani 2009; Conforti & Wolsey 2007)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Balas 2018](https://doi.org/10.1007/978-3-030-00148-3), *Disjunctive Programming*; [Fischetti, Lodi & Tramontani 2009](https://doi.org/10.1007/s10107-009-0300-y), *On the separation of disjunctive cuts*; [Conforti & Wolsey 2007](https://doi.org/10.1007/s10107-007-0101-0), *Compact formulations as a union of polyhedra*


### Vertex Cones, Polytope Edges, and Subdeterminant-Bounded Matrices

`PaperLib.Optimization.IntegerProgramming.VertexCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/VertexCone.lean) · 26 public theorems · 3 definitions · 374 lines

This module develops vertex cones of linear half-space systems, 1-dimensional convex extreme subsets (edges) of polyhedra, and subdeterminant-bounded integer matrices.

**Main declarations**

- `Matrix.vertexCone`, `Matrix.isRationalPolyhedron_vertexCone`, `Matrix.extremePoints_vertexCone_eq_singleton`: the vertex cone `A.vertexCone b v` cut out by constraints active at `v`, its convexity, closedness, rationality, and unique extreme point.
- `Matrix.IsSubdetBounded`: boundedness of all full-column-rank `n × n` subdeterminants by `Δ`.
- `Optimization.IsPolytopeEdge`, `Optimization.IsPolytopeEdge.exists_eq_segment`: 1-dimensional convex extreme subsets of polyhedra and their characterization as closed segments between distinct extreme points for bounded rational polyhedra.

**Literature-linked results**

- *theorem, exact match* — Proves rationality and unique-apex extremality of Matrix.vertexCone and characterizes 1-dimensional edges of bounded rational polyhedra as closed segments between distinct extreme points. (26 declarations; Conforti, Cornuéjols & Zambelli 2014; Ziegler 1995)

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Artmann, Weismantel & Zenklusen 2017](https://doi.org/10.1145/3055399.3055473), *A strongly polynomial algorithm for bimodular integer linear programming*


