# Set Optimization

Area `PaperLib.Optimization.SetOptimization` of DeepMind's PaperLib: 8 modules, 530 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConeCompact` | 129 | Normal Cones, Conic Compactness, and Pontryagin Difference |
| `Defs` | 155 | Set Optimization: Epsilon-Weak Efficiency, Set Order Relations, and External Stability |
| `DualBase` | 25 | Dual Cone Bases and Drummond–Svaiter Representation of Gerstewitz Scalarization |
| `Excess` | 70 | Set Excess, Ball-Inclusion Formulations, and Conic Excess Identities |
| `FrechetSubdiff` | 40 | Conic Fréchet Subdifferentials and K-Lipschitz Continuity |
| `Gerstewitz` | 26 | Gerstewitz (Tammer) Nonlinear Scalarizing Functional |
| `UpperSetOrder` | 22 | Maximal Elements and Strict Upper Set Less Relation |
| `Vectorization` | 63 | Set Optimization: Multiobjective Vectorization Theory |

### Normal Cones, Conic Compactness, and Pontryagin Difference

`PaperLib.Optimization.SetOptimization.ConeCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SetOptimization/ConeCompact.lean) · 129 public theorems · 10 definitions · 1,464 lines

Normal ordering cones, conic topological/convexity/compactness notions (`IsKBounded`, `IsKClosed`, `IsKConvex`, `IsKCompact`, `IsWeaklyKCompact`, `IsKSeqCompact`), the Pontryagin set difference (`Set.pontryaginSub`), and concrete `ℓ²(ℕ)` unit-ball separation witnesses.

**Main declarations**

- **Normal cones**: `ProperCone.IsNormal`, `ProperCone.isNormal_iff_exists_pos_norm_le`, `ProperCone.IsNormal.isSalient`, `ProperCone.IsNormal.anti`, `ProperCone.isNormal_nonnegOrthant`, `ProperCone.not_isNormal_planarHalfspace`, `ProperCone.isNormal_nonnegL2Cone`.
- **Conic set properties & hierarchy**: `ProperCone.IsKBounded`, `ProperCone.IsKClosed`, `ProperCone.IsKConvex`, `ProperCone.IsKCompact`, `ProperCone.IsWeaklyKCompact`, `ProperCone.IsKSeqCompact`, `ProperCone.IsKConvex.convexHull_add_eq`, `ProperCone.IsKConvex.convexHull_add_interior_eq`, `ProperCone.IsKConvex.closure_of_isKClosed`, `Bornology.IsBounded.isKBounded`, `IsCompact.isKCompact`, `ProperCone.isWeaklyKCompact_of_isCompact_toWeakSpace`, `ProperCone.IsKCompact.isWeaklyKCompact`, `ProperCone.IsKCompact.isKSeqCompact`, `ProperCone.IsKSeqCompact.isKBounded`, `ProperCone.IsKSeqCompact.isKClosed`, `ProperCone.IsKSeqCompact.add_smul_closedBall_isKClosed`, `ProperCone.IsWeaklyKCompact.isClosed_toWeakSpace_add`, `ProperCone.IsWeaklyKCompact.isKClosed`, `ProperCone.IsWeaklyKCompact.exists_isMinOn_of_mem_strongDual`.
- **Pontryagin difference & `ℓ²(ℕ)` witnesses**: `Set.pontryaginSub`, `Set.pontryaginSub_eq_iInter`, `Set.pontryaginSub_add_subset`, `Set.add_pontryaginSub_subset`, `Set.zero_mem_pontryaginSub_iff`, `ProperCone.isWeaklyKCompact_closedBall_nonnegL2Cone`, `ProperCone.not_isKSeqCompact_closedBall_nonnegL2Cone`, `ProperCone.not_isKCompact_closedBall_nonnegL2Cone`.

**Sources**: [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Göpfert, Riahi, Tammer & Zălinescu 2003](https://doi.org/10.1007/b97568), *Variational Methods in Partially Ordered Spaces*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*; [Chen & Jahn 1998](https://doi.org/10.1007/s001860050021), *Optimality conditions for set-valued optimization problems*


### Set Optimization: Epsilon-Weak Efficiency, Set Order Relations, and External Stability

`PaperLib.Optimization.SetOptimization.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SetOptimization/Defs.lean) · 155 public theorems · 22 definitions · 1,084 lines

Foundational theory for multiobjective `ε`-weak and strong Pareto efficiency, lower/upper set order relations, set-valued weak efficiency, Pareto minimal sets, and compact external stability, with bridges to `EuclideanSpace ℝ ι` via `WithLp.equiv 2 (ι → ℝ)` and `ProperCone.nonnegOrthant`.

**Main declarations**

- `Multiobjective.IsEpsWeaklyEfficient`, `Multiobjective.isEpsWeaklyEfficient_zero_iff`, `Multiobjective.IsEpsWeaklyEfficient.mono`, `Multiobjective.IsWeaklyEfficient.isEpsWeaklyEfficient`, `Multiobjective.isEpsWeaklyEfficient_iff_exists_le`, `Multiobjective.isEpsWeaklyEfficient_of_isMinOn_coord`, `Multiobjective.IsStronglyEfficient`, `Multiobjective.IsStronglyEfficient.isEfficient`.
- `SetOptimization.nonnegCone`, `SetOptimization.posCone`, `SetOptimization.interior_nonnegCone_eq_posCone`, `SetOptimization.SetLowerLe`, `SetOptimization.SetLowerLt`, `SetOptimization.SetUpperLe`, `SetOptimization.SetUpperLt`, `SetOptimization.IsSetLowerWeaklyEfficient`, `SetOptimization.IsSetUpperWeaklyEfficient`, `SetOptimization.wargminLower`, `SetOptimization.wargminUpper`, `SetOptimization.paretoMinimalSet`, `SetOptimization.exists_mem_paretoMinimalSet_le_of_isCompact`, `SetOptimization.paretoMinimalSet_nonempty_of_isCompact`.
- `SetOptimization.euclidSetLowerLe`, `SetOptimization.euclidSetLowerLt`, `SetOptimization.euclidSetUpperLe`, `SetOptimization.euclidSetUpperLt`, `SetOptimization.IsEuclidSetLowerWeaklyEfficient`, `SetOptimization.IsEuclidSetUpperWeaklyEfficient`, `SetOptimization.euclidWargminLower`, `SetOptimization.euclidWargminUpper`, `SetOptimization.euclidParetoMinimalSet`, `SetOptimization.euclidParetoMinimalSet_ncard_eq`, `SetOptimization.exists_mem_euclidParetoMinimalSet_le_of_isCompact`, `SetOptimization.euclidParetoMinimalSet_nonempty_of_isCompact`.

**Sources**: [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*; [Chen & Jahn 1998](https://doi.org/10.1007/s001860050021), *Optimality conditions for set-valued optimization problems*


### Dual Cone Bases and Drummond–Svaiter Representation of Gerstewitz Scalarization

`PaperLib.Optimization.SetOptimization.DualBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SetOptimization/DualBase.lean) · 25 public theorems · 2 definitions · 488 lines

This module develops normalized dual cone bases `ProperCone.dualBase K e` in real inner product spaces and establishes their equivalence with the Gerstewitz (Tammer) nonlinear scalarizing functional `ProperCone.gerstewitz K e`:

1. **Normalized dual cone base**: `ProperCone.dualBase K e := {w ∈ K* | ⟪w, e⟫_ℝ = 1}`, with `dualBase_def`, `@[simp, grind =] mem_dualBase_iff`, closedness, convexity, exclusion of `0`, normed boundedness whenever `e ∈ interior (K : Set E)`, and explicit radius-inverse norm bounds when `Metric.closedBall e r ⊆ K`.
2. **Compactness and cone generation**: in complete inner product spaces with `K ≠ ⊤` and `e ∈ interior (K : Set E)`, `K.dualBase e` is nonempty and generates `K*` by nonnegative scaling (`mem_innerDual_iff_exists_smul_dualBase`). In finite-dimensional spaces, `K.dualBase e` is compact (`isCompact_dualBase`).
3. **Drummond–Svaiter dual representation and sharp Lipschitz constant**: when `K ≠ ⊤` and `e ∈ interior (K : Set E)` in a complete real inner product space, `ProperCone.gerstewitz K e y = sSup ((fun w ↦ inner ℝ w y) '' K.dualBase e)` (`gerstewitz_eq_sSup_dualBase`), giving exact sublevel and strict-sublevel characterizations for `-K` and `-interior K`, attainability in finite dimensions, and sharp Lipschitz bounds governed by `sSup (norm '' K.dualBase e)` (`1`-Lipschitz when `Metric.closedBall e 1 ⊆ K`).
4. **Concrete witnesses**: evaluation and `1`-Lipschitz witness on `ProperCone.nonnegOrthant` along `!₂[(1 : ℝ), 1]`, plus a steep planar cone witness showing `1`-Lipschitz continuity fails when `Metric.closedBall e 1 ⊆ K` does not hold.

**Main declarations**

- `ProperCone.dualBase`, `ProperCone.dualBase_def`, `ProperCone.mem_dualBase_iff`, `ProperCone.zero_notMem_dualBase`, `ProperCone.isClosed_dualBase`, `ProperCone.convex_dualBase`.
- `ProperCone.norm_le_of_closedBall_subset_of_mem_dualBase`, `ProperCone.isBounded_dualBase`, `ProperCone.dualBase_bddAbove_inner`, `ProperCone.dualBase_bddAbove_norm`.
- `ProperCone.innerDual_ne_bot_of_ne_top`, `ProperCone.nonempty_dualBase`, `ProperCone.mem_innerDual_iff_exists_smul_dualBase`, `ProperCone.gerstewitz_eq_sSup_dualBase`, `ProperCone.gerstewitz_apply_self`, `ProperCone.inner_le_gerstewitz_of_mem_dualBase`, `ProperCone.gerstewitz_pos_iff_exists_mem_dualBase`, `ProperCone.mem_neg_cone_iff_gerstewitz_nonpos`, `ProperCone.mem_neg_interior_iff_gerstewitz_neg`.
- `ProperCone.lipschitzWith_gerstewitz_of_norm_le_dualBase`, `ProperCone.abs_gerstewitz_sub_le_mul_sSup_norm`, `ProperCone.lipschitzWith_one_gerstewitz_of_closedBall_subset`.
- `ProperCone.isCompact_dualBase`, `ProperCone.exists_mem_dualBase_gerstewitz_eq`.
- `ProperCone.lipschitzWith_one_gerstewitz_nonnegOrthant_finTwo`, `ProperCone.planarSteepCone`, `ProperCone.not_lipschitzWith_one_gerstewitz_planarSteepCone`.

**Sources**: [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Göpfert, Riahi, Tammer & Zălinescu 2003](https://doi.org/10.1007/b97568), *Variational Methods in Partially Ordered Spaces*; [Graña Drummond & Svaiter 2004](https://doi.org/10.1016/j.cam.2004.06.018), *A steepest descent method for vector optimization*; [Gerth & Weidner 1990](https://doi.org/10.1007/bf00940478), *Nonconvex separation theorems and some applications in vector optimization*


### Set Excess, Ball-Inclusion Formulations, and Conic Excess Identities

`PaperLib.Optimization.SetOptimization.Excess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SetOptimization/Excess.lean) · 70 public theorems · 1 definitions · 848 lines

This module develops the one-sided Hausdorff excess (directed Hausdorff distance) `Metric.setExcess` on subsets of pseudometric, metric, and real normed spaces, together with its conic invariance and regularization theory relative to proper cones (`ProperCone`):

1. **Extended-real set excess (`Metric.setExcess`)**: $\mathrm{e}(A, B) := \sup_{x \in A} \mathrm{d}(x, B) \in [0, \infty]$, empty-set boundary laws, monotonicity, triangle inequality, closure vanishing `setExcess A B = 0 ↔ A ⊆ closure B`, symmetrization `hausdorffEDist A B = max (setExcess A B) (setExcess B A)`, and closure invariance `setExcess (closure A) (closure B) = setExcess A B`.
2. **Real-valued bridge and normed-space transformations**: finiteness for bounded `A` and nonempty `B`, `(Metric.setExcess A B).toReal` triangle and attainment bridges under `setExcess A B ≠ ⊤`, translation invariance (`setExcess_vadd_vadd`, `setExcess_add_right`), positive homogeneity (`setExcess_smul`, `setExcess_smul₀`), and open/closed ball-inclusion characterizations (`setExcess_eq_sInf_ball`, `setExcess_eq_sInf_closedBall`, `setExcess_lt_ofReal_iff_subset_add_ball`, `subset_add_smul_closedBall_of_setExcess_le`).
3. **Conic excess identities (`K : ProperCone ℝ E`)**: finiteness for cone-bounded `A ⊆ M + K` (`setExcess_add_cone_lt_top_of_bounded`), absorption on the left (`setExcess_add_cone_left`), closure invariance under `+ K` (`setExcess_add_cone_closure_right`, `setExcess_closure_add_cone`), and replacement of a solid proper cone by its interior (`ProperCone.IsSolid.closure_interior_eq`, `setExcess_add_interior_right`, `setExcess_add_interior_eq`).
4. **Nontrivial witnesses**: explicit asymmetric finite excess and nonempty unbounded `= ⊤` witnesses on `ℝ`, strict separation between `setExcess A B = 0` and `A ⊆ B`, and an unbounded `EuclideanSpace ℝ (Fin 2)` cone-excess invariance witness relative to `ProperCone.nonnegOrthant (Fin 2)`.

**Main declarations**

- `Metric.setExcess`, `Metric.setExcess_def`, `Metric.setExcess_empty_left`, `Metric.setExcess_empty_right`, `Metric.setExcess_le_iff`, `Metric.infEDist_le_setExcess_of_mem`.
- `Metric.setExcess_mono_left`, `Metric.setExcess_mono_right`, `Metric.setExcess_triangle`, `Metric.setExcess_self`, `Metric.setExcess_eq_zero_iff_subset_closure`, `Metric.hausdorffEDist_eq_max_setExcess`, `Metric.setExcess_closure_left`, `Metric.setExcess_closure_right`, `Metric.setExcess_closure`.
- `Metric.setExcess_ne_top_of_isBounded`, `Metric.toReal_setExcess_triangle`, `Metric.toReal_setExcess_eq_zero_iff_subset_closure`, `Metric.hausdorffDist_eq_max_toReal_setExcess`.
- `Metric.setExcess_vadd_vadd`, `Metric.setExcess_add_right`, `Metric.setExcess_smul₀`, `Metric.setExcess_smul`.
- `Metric.setExcess_lt_ofReal_iff_subset_add_ball`, `Metric.subset_add_smul_closedBall_of_setExcess_le`, `Metric.subset_add_smul_closedBall_of_setExcess_le_of_isCompact`, `Metric.subset_add_smul_closedBall_of_setExcess_le_of_isClosed`, `Metric.setExcess_eq_sInf_ball`, `Metric.setExcess_eq_sInf_closedBall`, `Metric.toReal_setExcess_eq_sInf_ball`.
- `ProperCone.IsSolid.closure_interior_eq`, `Metric.setExcess_add_cone_lt_top_of_bounded`, `Metric.setExcess_add_cone_left`, `Metric.setExcess_add_cone_closure_right`, `Metric.setExcess_closure_add_cone`, `Metric.setExcess_add_interior_right`, `Metric.setExcess_add_interior_eq`.
- `Metric.setExcess_Icc_real`, `Metric.setExcess_Ici_Icc_real`, `Metric.setExcess_Icc_Ioo_real`, `Metric.setExcess_nonnegOrthant_witness`, `Metric.not_isBounded_add_nonnegOrthant_witness`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*; [Chen & Jahn 1998](https://doi.org/10.1007/s001860050021), *Optimality conditions for set-valued optimization problems*


### Conic Fréchet Subdifferentials and K-Lipschitz Continuity

`PaperLib.Optimization.SetOptimization.FrechetSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SetOptimization/FrechetSubdiff.lean) · 40 public theorems · 4 definitions · 721 lines

This module develops conic first-order Fréchet differentiation and $K$-Lipschitz continuity for set-valued maps $F : Z \to \mathrm{Set}\, X$ between real normed spaces relative to a proper cone $K : \mathrm{ProperCone}\,\mathbb{R}\, X$:

1. **Epigraphical set-valued maps (`SetValuedMap.epigraphMap`)**: the epigraphical map $z \mapsto F(z) + K$, membership formulas, constant-set additivity, and cone absorption.
2. **Conic Fréchet lower and upper subdifferentials (`SetValuedMap.conicFrechetSubdiff`, `SetValuedMap.conicUpperFrechetSubdiff`)**: excess-quotient definitions along $\mathcal{N}_{\neq}(\bar{z})$, ball characterizations, norm closedness, convexity under epigraphical convexity, monotonicity in the cone, singleton-shift invariance, and exact correspondences with `VariationalAnalysis.frechetSubdiff` and `HasFDerivAt` for scalar and interval maps relative to `ProperCone.positive ℝ ℝ`.
3. **$K$-Lipschitz continuity (`SetValuedMap.IsKLipschitzAt`)**: local $K$-Lipschitz continuity in direction $e \in S_X \cap K$ (equivalent to local Lipschitz continuity on scalar singletons).
4. **Concrete scalar/interval witnesses on `ℝ`**: with $K = \mathrm{ProperCone.positive}\,\mathbb{R}\,\mathbb{R}$, $z \mapsto [z^2, z^2 + 1]$ has $0$ in both subdifferentials at $0$, whereas $z \mapsto [|z|, |z| + 1]$ is $K$-Lipschitz at $0$ with $0$ in its lower subdifferential and empty upper subdifferential.

**Main declarations**

- `SetValuedMap.epigraphMap` (`_def`, `_apply`, `mem_epigraphMap_iff`, `epigraphMap_add_const`, `subset_epigraphMap`, `epigraphMap_add_cone`).
- `SetValuedMap.conicFrechetSubdiff` (`_def`, `mem_conicFrechetSubdiff_iff`, `mem_conicFrechetSubdiff_iff_ball`, `mem_conicFrechetSubdiff_iff_subset`, `isClosed_conicFrechetSubdiff`, `convex_conicFrechetSubdiff`, `conicFrechetSubdiff_mono_cone`, `conicFrechetSubdiff_subset_add_const`, `conicFrechetSubdiff_add_singleton`).
- `SetValuedMap.conicUpperFrechetSubdiff` (`_def`, `mem_conicUpperFrechetSubdiff_iff`, `mem_conicUpperFrechetSubdiff_iff_ball`, `mem_conicUpperFrechetSubdiff_iff_subset`, `isClosed_conicUpperFrechetSubdiff`, `conicUpperFrechetSubdiff_mono_cone`, `conicUpperFrechetSubdiff_subset_add_const`, `conicUpperFrechetSubdiff_add_singleton`).
- `SetValuedMap.epigraphMap_singleton_positive`, `SetValuedMap.epigraphMap_Icc_positive`, `SetValuedMap.mem_conicFrechetSubdiff_singleton_positive_iff`, `SetValuedMap.mem_conicUpperFrechetSubdiff_singleton_positive_iff`, `SetValuedMap.hasFDerivAt_iff_mem_conicFrechetSubdiff_and_upper`, `SetValuedMap.conicFrechetSubdiff_Icc_positive`, `SetValuedMap.conicUpperFrechetSubdiff_Icc_positive`.
- `SetValuedMap.IsKLipschitzAt` (`_def`, `_iff`, `.epigraphMap_subset`, `.mono`, `isKLipschitzAt_singleton_positive_iff`).
- `SetValuedMap.zero_mem_conicFrechetSubdiff_Icc_sq`, `SetValuedMap.zero_mem_conicUpperFrechetSubdiff_Icc_sq`, `SetValuedMap.zero_mem_conicFrechetSubdiff_Icc_abs`, `SetValuedMap.conicUpperFrechetSubdiff_Icc_abs_eq_empty`, `SetValuedMap.isKLipschitzAt_Icc_abs`.

**Sources**: [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Chen & Jahn 1998](https://doi.org/10.1007/s001860050021), *Optimality conditions for set-valued optimization problems*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*


### Gerstewitz (Tammer) Nonlinear Scalarizing Functional

`PaperLib.Optimization.SetOptimization.Gerstewitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SetOptimization/Gerstewitz.lean) · 26 public theorems · 2 definitions · 416 lines

Flags: 1 formalization caveat

This module develops the Gerstewitz (Tammer) scalarizing functional `ProperCone.gerstewitz` associated with a proper convex cone `K : ProperCone ℝ E` and an interior direction `e ∈ interior (K : Set E)`:

**Main declarations**

- `ProperCone.ne_top_of_isSalient`, `ProperCone.gerstewitzSet`, `ProperCone.gerstewitzSet_def`, `ProperCone.mem_gerstewitzSet_iff`, `ProperCone.mem_gerstewitzSet_iff_mem_sub`, `ProperCone.gerstewitz`, `ProperCone.gerstewitz_def`, `ProperCone.isClosed_gerstewitzSet`.
- `ProperCone.neg_notMem_of_mem_interior`, `ProperCone.nonempty_gerstewitzSet`, `ProperCone.bddBelow_gerstewitzSet`, `ProperCone.gerstewitz_le_iff`, `ProperCone.sublevel_gerstewitz_eq`, `ProperCone.gerstewitz_lt_iff`, `ProperCone.strictSublevel_gerstewitz_eq`.
- `ProperCone.gerstewitz_add_smul`, `ProperCone.gerstewitz_zero`, `ProperCone.gerstewitz_smul_of_nonneg`, `ProperCone.gerstewitz_add_le`, `ProperCone.convexOn_gerstewitz`, `ProperCone.gerstewitz_mono`, `ProperCone.gerstewitz_strictMono_interior`, `ProperCone.lipschitzWith_gerstewitz`, `ProperCone.continuous_gerstewitz`.
- `ProperCone.gerstewitz_nonnegOrthant_finTwo`, `ProperCone.nonnegOrthant_finTwo_ne_top_and_mem_interior`, `ProperCone.gerstewitzSet_top_eq_univ`, `ProperCone.not_bddBelow_gerstewitzSet_top`.

**Sources**: [Göpfert, Riahi, Tammer & Zălinescu 2003](https://doi.org/10.1007/b97568), *Variational Methods in Partially Ordered Spaces*; [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Gerth & Weidner 1990](https://doi.org/10.1007/bf00940478), *Nonconvex separation theorems and some applications in vector optimization*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*


### Maximal Elements and Strict Upper Set Less Relation

`PaperLib.Optimization.SetOptimization.UpperSetOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SetOptimization/UpperSetOrder.lean) · 22 public theorems · 4 definitions · 381 lines

This module develops cone-maximal and weakly cone-maximal elements of subsets of ordered real topological vector spaces, together with Kuroiwa's strict upper set less relation relative to a proper convex cone `K : ProperCone ℝ E`, reusing `PaperLib.Multiobjective.SetLeU` and `PaperLib.ProperCone.ConeLe`:

1. **Cone-maximal and weakly maximal sets**: `ProperCone.maxSet` (`z ∈ C` with `∀ y ∈ C, y - z ∈ K → y = z`, equivalently `({z} + (K : Set E)) ∩ C = {z}`) and `ProperCone.wMaxSet` (`z ∈ C` with `∀ y ∈ C, y - z ∉ interior (K : Set E)`, equivalently `({z} + interior (K : Set E)) ∩ C = ∅`), with inclusion `maxSet_subset_wMaxSet` when `K ≠ ⊤` in a nontrivial topological vector space.
2. **Strict upper set less relation and `SetLeU` bridges**: `ProperCone.strictUpperSetLess` (`C ⊆ D - interior (K : Set E)`), implication `strictUpperSetLess_imp_setLeU` to `PaperLib.Multiobjective.SetLeU (K : Set E) C D`, and mixed transitivity combinations with `PaperLib.Multiobjective.SetLeU`.
3. **Compactness attainment and maximal-element generation**: when `C : Set E` is compact in a Hausdorff real topological vector space and `K : ProperCone ℝ E` is salient (`K.IsSalient`), Zorn's lemma yields a maximal majorant in `K.maxSet C` for every point of `C` (`exists_mem_maxSet_sub_mem`), nonemptiness of `K.maxSet C` for nonempty compact `C` (`nonempty_maxSet`), and the exact cone-subtraction identity `C - (K : Set E) = K.maxSet C - (K : Set E)` (`sub_cone_eq_maxSet_sub_cone`), together with finite-set specializations and monotonicity of `C ↦ sSup ((K.gerstewitz e) '' C)` under `PaperLib.Multiobjective.SetLeU (K : Set E)` (`sSup_gerstewitz_mono_of_setLeU`).
4. **Planar orthant witnesses**: explicit identification of `maxSet` and `strictUpperSetLess` on `ProperCone.nonnegOrthant (Fin 2)` and sharpness of salience on `⊤`.

**Main declarations**

- `ProperCone.maxSet`, `ProperCone.maxSet_def`, `ProperCone.mem_maxSet_iff`, `ProperCone.mem_maxSet_iff_inter_eq`, `ProperCone.maxSet_subset`.
- `ProperCone.wMaxSet`, `ProperCone.wMaxSet_def`, `ProperCone.mem_wMaxSet_iff`, `ProperCone.mem_wMaxSet_iff_disjoint`, `ProperCone.wMaxSet_subset`, `ProperCone.maxSet_subset_wMaxSet`.
- `ProperCone.strictUpperSetLess`, `ProperCone.strictUpperSetLess_def`, `ProperCone.strictUpperSetLess_iff`, `ProperCone.strictUpperSetLess_imp_setLeU`, `ProperCone.strictUpperSetLess_trans_setLeU`, `ProperCone.setLeU_trans_strictUpperSetLess`.
- `ProperCone.exists_mem_maxSet_sub_mem`, `ProperCone.nonempty_maxSet`, `ProperCone.sub_cone_eq_maxSet_sub_cone`, `ProperCone.sub_cone_eq_maxSet_sub_cone_of_finite`, `ProperCone.sSup_gerstewitz_mono_of_setLeU`.
- `ProperCone.maxSet_nonnegOrthant_finTwo_pair`, `ProperCone.strictUpperSetLess_nonnegOrthant_finTwo`, `ProperCone.maxSet_top_eq_empty`.

**Sources**: [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Hernández & Rodríguez-Marín 2006](https://doi.org/10.1016/j.jmaa.2006.01.033), *Nonconvex scalarization in set optimization with set-valued maps*; [Gerth & Weidner 1990](https://doi.org/10.1007/bf00940478), *Nonconvex separation theorems and some applications in vector optimization*


### Set Optimization: Multiobjective Vectorization Theory

`PaperLib.Optimization.SetOptimization.Vectorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SetOptimization/Vectorization.lean) · 63 public theorems · 11 definitions · 801 lines

Finite-dimensional multiobjective vectorization `(VP_p)` for lower set optimization following Eichfelder–Quintana–Rocktäschel (2022), *SIAM J. Optimization* 32(2), 1184–1209, over general decision spaces `X` and criterion index types `ι`, with `EuclideanSpace ℝ ι` bridges.

**Main declarations**

- `SetOptimization.vpFeasibleSet`, `SetOptimization.vpObj`, `SetOptimization.vpEpsWargmin`, `SetOptimization.vpWargmin`, `SetOptimization.vpEpsWargminProj`, `SetOptimization.vpWargminProj`, and `SetOptimization.euclidVp*` counterparts and `WithLp.equiv` bridges.
- `SetOptimization.vpEpsWargminProj_mono`, `SetOptimization.vpWargminProj_subset_wargminLower`, `SetOptimization.wargminLower_eq_iInter_iUnion_vpEpsWargminProj`, `SetOptimization.exists_vpWargminProj_subset_and_wargminLower_subset_of_isBounded`, `SetOptimization.vpWargminProj_max_one_ncard_sub_one_eq_wargminLower`, `SetOptimization.vpWargminProj_sSup_paretoMinimalSet_ncard_eq_wargminLower`, `SetOptimization.exists_mem_closure_iUnion_vpWargminProj_setLowerLe`, and `euclid*` forms.

**Sources**: [Khan, Tammer & Zălinescu 2014](https://doi.org/10.1007/978-3-642-54265-7), *Set-valued Optimization*; [Jahn 2004](https://doi.org/10.1007/978-3-540-24828-6), *Vector Optimization*; [Eichfelder, Quintana & Rocktäschel 2022](https://doi.org/10.1137/21m143683x), *A Vectorization Scheme for Nonconvex Set Optimization Problems*; [Jahn 2013](https://doi.org/10.1007/s10957-013-0363-z), *Vectorization in Set Optimization*


