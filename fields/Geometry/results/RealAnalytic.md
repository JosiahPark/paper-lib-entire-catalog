# Real Analytic

Area `PaperLib.Geometry.RealAnalytic` of DeepMind's PaperLib: 8 modules, 366 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticSet` | 104 | Real-Analytic Sets in Normed Spaces and Manifolds |
| `AnalyticZeroMeasure` | 37 | Inverse-Trigonometric Real-Analyticity and Countable Analytic Zero-Locus Genericity |
| `LogIntegrability` | 8 | Local and Compact-Set Integrability of `log ∣f∣` for Real-Analytic Functions |
| `OneDim` | 70 | One-Dimensional Semianalytic Geometry on the Real Line |
| `PlanarCurveTopology` | 9 | Topology of Filled Hulls and Frontiers Bounded by Planar Real-Analytic Zero Sets |
| `SemianalyticMap` | 82 | Products, Slices, and Semianalytic Maps |
| `Subanalytic` | 38 | Subanalytic Sets, Intrinsic Dimension, Fiber Bounds, and Codimension-One Nullity |
| `ZeroSetMeasure` | 18 | Measure Zero of Real-Analytic Zero Sets (Mityagin's Theorem) |

### Real-Analytic Sets in Normed Spaces and Manifolds

`PaperLib.Geometry.RealAnalytic.AnalyticSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RealAnalytic/AnalyticSet.lean) · 104 public theorems · 4 definitions · 934 lines

A subset `s` of a real normed space `E` is *real-analytic at* `x ∈ E` (`TauCeti.RealAnalyticAt s x`) if on some neighborhood `U ∈ 𝓝 x` it agrees inside `U` with the simultaneous zero locus of finitely many scalar functions `f₁, …, fₘ : E → ℝ` real-analytic on `U`. Over `ℝ`, summing squares reduces any finite system to a single nonnegative real-analytic equation on `U`. Testing every ambient point defines global real-analytic sets (`TauCeti.IsRealAnalyticSet`), which are closed in `E` and obey the preconnected identity dichotomy (`U ⊆ s` or `interior s ∩ U = ∅`).

**Main declarations**

- `TauCeti.RealAnalyticAt`, `TauCeti.IsRealAnalyticSet`, `TauCeti.MRealAnalyticAt`, `TauCeti.IsMRealAnalyticSet`: local and global real-analytic sets in normed spaces and manifolds.
- `TauCeti.realAnalyticAt_iff_exists_nonneg_eq_zero`, `TauCeti.realAnalyticAt_iff_exists_eq_zero`, `TauCeti.realAnalyticAt_iff_eventuallyEq_setOf_eq_zero`: single-equation and germ normal forms.
- `TauCeti.isOpen_setOf_semianalyticAt`, `TauCeti.isOpen_setOf_realAnalyticAt`, `TauCeti.isOpen_setOf_mSemianalyticAt`, `TauCeti.isOpen_setOf_mRealAnalyticAt`: openness of local semianalyticity and real-analyticity loci.
- `TauCeti.IsRealAnalyticSet.isClosed`, `TauCeti.isRealAnalyticSet_iff_isClosed_and_forall_mem`, `TauCeti.IsMRealAnalyticSet.isClosed`, `TauCeti.isMRealAnalyticSet_iff_isClosed_and_forall_mem`: topological closedness and intrinsic characterizations.
- `TauCeti.IsAnalyticSubmanifold.realAnalyticAt`, `TauCeti.IsAnalyticSubmanifold.isRealAnalyticSet_iff_isClosed`, `AnalyticOnNhd.isRealAnalyticSet_graphOn_univ`, `TauCeti.isRealAnalyticSet_sphere`: real-analytic submanifolds of `ℝⁿ`, global analytic graphs, and inner-product spheres.
- `TauCeti.subset_or_interior_inter_eq_empty_of_realAnalyticAt`, `TauCeti.IsRealAnalyticSet.eq_univ_or_interior_eq_empty`, `TauCeti.IsRealAnalyticSet.eq_univ_or_isNowhereDense`, `TauCeti.IsRealAnalyticSet.dense_compl_of_ne_univ`: identity dichotomy and nowhere-density.

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Narasimhan 1966](https://doi.org/10.1007/bfb0077071), *Introduction to the Theory of Analytic Spaces*; [Bierstone & Milman 1988](https://doi.org/10.1007/bf02699126), *Semianalytic and subanalytic sets*; [Grauert 1958](https://doi.org/10.2307/1970257), *On Levi's Problem and the Imbedding of Real-Analytic Manifolds*


### Inverse-Trigonometric Real-Analyticity and Countable Analytic Zero-Locus Genericity

`PaperLib.Geometry.RealAnalytic.AnalyticZeroMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RealAnalytic/AnalyticZeroMeasure.lean) · 37 public theorems · 1 definitions · 539 lines

This module establishes real-analyticity of the square-root and inverse trigonometric/hyperbolic functions alongside semianalyticity, nowhere-density, Euclidean Lebesgue nullity, and Baire category genericity theorems for countable families of real-analytic zero loci:

- **Real-analyticity of square root, inverse trigonometric, and hyperbolic functions** (`Real.analyticAt_sqrt`, `Real.analyticOnNhd_sqrt`, `Real.analyticAt_arctan`, `Real.analyticOnNhd_arctan`, `AnalyticAt.arctan`, `AnalyticOnNhd.arctan`, `Real.arccos_eq_pi_div_two_sub_arctan`, `Real.analyticAt_arccos`, `Real.analyticOnNhd_arccos`, `Real.analyticAt_arcsin`, `Real.analyticOnNhd_arcsin`, `Real.arcosh_eq_log_add_sqrt`, `Real.analyticOnNhd_log_add_sqrt_sub_one`, `Real.analyticOnNhd_arcosh_Ioi`; plus Mathlib's `Real.analyticOnNhd_arcosh`).
- **One-dimensional discreteness, semianalyticity, and compact finiteness** (`AnalyticOnNhd.isDiscrete_setOf_eq_zero_real`, `AnalyticOnNhd.countable_setOf_eq_zero_real`, `AnalyticOnNhd.volume_setOf_eq_zero_real`, `AnalyticOnNhd.isSemianalytic_setOf_eq_zero_real`, `AnalyticOnNhd.finite_inter_setOf_eq_zero_real`).
- **Coordinate, orthant-cylinder, Euclidean Lebesgue nullity, and Baire genericity** (`AnalyticOnNhd.volume_setOf_eq_zero_pi_univ`, `AnalyticOnNhd.volume_setOf_eq_zero_pi_posOrthant`, `AnalyticOnNhd.volume_setOf_eq_zero_euclidean`, `AnalyticOnNhd.ae_ne_zero_restrict_euclidean`, `AnalyticOnNhd.isNowhereDense_setOf_eq_zero`, `AnalyticOnNhd.isOpen_setOf_ne_zero`, `AnalyticOnNhd.subset_closure_setOf_ne_zero`, `AnalyticOnNhd.isNowhereDense_setOf_eq_zero_univ`, `AnalyticOnNhd.dense_setOf_ne_zero_univ`, `AnalyticOnNhd.volume_iUnion_setOf_eq_zero_euclidean`, `AnalyticOnNhd.volume_sdiff_iUnion_setOf_eq_zero_euclidean`, `AnalyticOnNhd.ae_forall_ne_zero_restrict_euclidean`, `AnalyticOnNhd.subset_closure_sdiff_iUnion_setOf_eq_zero`, `AnalyticOnNhd.nonempty_sdiff_iUnion_setOf_eq_zero`, `AnalyticOnNhd.dense_compl_iUnion_setOf_eq_zero`), building on `AnalyticOnNhd.interior_setOf_eq_zero_eq_empty`, `AnalyticOnNhd.volume_setOf_eq_zero_pi`, and `AnalyticOnNhd.measure_setOf_eq_zero`, plus positive (`AnalyticOnNhd.volume_unitSphere_euclideanFinTwo_eq_zero`) and sharpness witnesses (`AnalyticOnNhd.not_analytic_zeroLocus_Ici_zero`, `AnalyticOnNhd.volume_zero_fun_unitBox_finTwo`).

**Main declarations**

- `Real.analyticAt_sqrt`, `Real.analyticOnNhd_sqrt`, `Real.analyticAt_arctan`, `Real.analyticOnNhd_arctan`, `AnalyticAt.arctan`, `AnalyticOnNhd.arctan`, `Real.arccos_eq_pi_div_two_sub_arctan`, `Real.analyticAt_arccos`, `Real.analyticOnNhd_arccos`, `Real.analyticAt_arcsin`, `Real.analyticOnNhd_arcsin`, `Real.arcosh_eq_log_add_sqrt`, `Real.analyticOnNhd_log_add_sqrt_sub_one`, `Real.analyticOnNhd_arcosh_Ioi`.
- `AnalyticOnNhd.isDiscrete_setOf_eq_zero_real`, `AnalyticOnNhd.countable_setOf_eq_zero_real`, `AnalyticOnNhd.volume_setOf_eq_zero_real`, `AnalyticOnNhd.isSemianalytic_setOf_eq_zero_real`, `AnalyticOnNhd.finite_inter_setOf_eq_zero_real`.
- `AnalyticOnNhd.volume_setOf_eq_zero_pi_univ`, `AnalyticOnNhd.volume_setOf_eq_zero_pi_posOrthant`, `AnalyticOnNhd.volume_setOf_eq_zero_euclidean`, `AnalyticOnNhd.ae_ne_zero_restrict_euclidean`, `AnalyticOnNhd.isNowhereDense_setOf_eq_zero`, `AnalyticOnNhd.isOpen_setOf_ne_zero`, `AnalyticOnNhd.subset_closure_setOf_ne_zero`, `AnalyticOnNhd.isNowhereDense_setOf_eq_zero_univ`, `AnalyticOnNhd.dense_setOf_ne_zero_univ`.
- `AnalyticOnNhd.volume_iUnion_setOf_eq_zero_euclidean`, `AnalyticOnNhd.volume_sdiff_iUnion_setOf_eq_zero_euclidean`, `AnalyticOnNhd.ae_forall_ne_zero_restrict_euclidean`, `AnalyticOnNhd.subset_closure_sdiff_iUnion_setOf_eq_zero`, `AnalyticOnNhd.nonempty_sdiff_iUnion_setOf_eq_zero`, `AnalyticOnNhd.dense_compl_iUnion_setOf_eq_zero`.
- `AnalyticOnNhd.volume_unitSphere_euclideanFinTwo_eq_zero`, `AnalyticOnNhd.not_analytic_zeroLocus_Ici_zero`, `AnalyticOnNhd.volume_zero_fun_unitBox_finTwo`.

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Mityagin 2020](https://doi.org/10.1134/s0001434620030189), *The Zero Set of a Real Analytic Function*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Bierstone & Milman 1988](https://doi.org/10.1007/bf02699126), *Semianalytic and subanalytic sets*


### Local and Compact-Set Integrability of `log |f|` for Real-Analytic Functions

`PaperLib.Geometry.RealAnalytic.LogIntegrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RealAnalytic/LogIntegrability.lean) · 8 public theorems · 2 definitions · 796 lines

This module proves that if `f` is a real-analytic function on an open preconnected domain `U` in `Fin n → ℝ` or any finite-dimensional real normed space `E` and `f` does not vanish identically on `U`, then `x ↦ Real.log |f x|` is locally Lebesgue-integrable on `U`, integrable on every compact subset `K ⊆ U` with respect to any additive Haar measure, and integrable against any bounded measurable density supported in a compact subset of `U`.

**Main declarations**

- `Real.integrableOn_log_abs_sub_Icc`: 1D integrability of `t ↦ Real.log |t - a|` on `[a - r, a + r]`.
- `AnalyticOnNhd.integrableOn_log_abs_local`: local integrability of `x ↦ Real.log |f x|` near any point of `U` in `Fin n → ℝ`.
- `AnalyticOnNhd.integrableOn_log_abs_of_isCompact`: integrability of `x ↦ Real.log |f x|` on compact subsets `K ⊆ U` in `Fin n → ℝ`.
- `AnalyticOnNhd.integrableOn_log_abs_euclidean_of_isCompact`: Haar-measure integrability on compact subsets `K ⊆ U` of any finite-dimensional real normed space `E`.
- `AnalyticOnNhd.integrable_log_abs_withDensity`: global integrability against a bounded measurable density supported on a compact subset `K ⊆ U`.
- `AnalyticOnNhd.ae_exp_log_abs_eq`: `Real.exp (Real.log |f x|) = |f x|` almost everywhere on `U`.
- `AnalyticOnNhd.integrableOn_log_abs_unitBox_finTwo`: positive singular example on `[0, 1]^2`.
- `Real.not_integrableOn_log_abs_expNegInvGlue`: sharpness showing smooth (`C^∞`) functions need not satisfy local integrability of `Real.log |f|`.

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Łojasiewicz 1991](https://doi.org/10.1007/978-3-0348-7617-9), *Introduction to Complex Analytic Geometry*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mityagin 2020](https://doi.org/10.1134/s0001434620030189), *The Zero Set of a Real Analytic Function*


### One-Dimensional Semianalytic Geometry on the Real Line

`PaperLib.Geometry.RealAnalytic.OneDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RealAnalytic/OneDim.lean) · 70 public theorems · 2 definitions · 715 lines

Near any point $x \in \mathbb{R}$, a subset $s \subseteq \mathbb{R}$ is semianalytic at $x$ if and only if its germ at $x$ agrees with $\{y \in \mathbb{R} \mid \mathrm{sgn}(y - x) \in C\}$ for some subset $C \subseteq \{-1, 0, 1\}$ (`TauCeti.semianalyticAt_real_iff`). This module exploits that three-cell local sign decomposition to establish topological closure, interior, frontier, discrete-set, and connected-component structure theorems for semianalytic subsets of $\mathbb{R}$:

- **Sign-set closure and interior operators** (`TauCeti.closureSignSet`, `TauCeti.interiorSignSet`): combinatorial closure $C^{\mathrm{cl}}$ and interior $C^{\mathrm{int}} = ((C^c)^{\mathrm{cl}})^c$ on `Set SignType`, with De Morgan duality, idempotence, binary union/intersection distribution, and sign-membership characterizations.
- **Closure, interior, and frontier stability on $\mathbb{R}$** (`TauCeti.closure_setOf_sign_sub_mem`, `TauCeti.interior_setOf_sign_sub_mem`, `TauCeti.eventuallyEq_closure_setOf_sign`, `TauCeti.eventuallyEq_interior_setOf_sign`, `TauCeti.SemianalyticAt.closure_real`, `TauCeti.SemianalyticAt.interior_real`, `TauCeti.SemianalyticAt.frontier_real`, `TauCeti.IsSemianalytic.closure_real`, `TauCeti.IsSemianalytic.interior_real`, `TauCeti.IsSemianalytic.frontier_real`): local sign evolution of $\overline{s}$ and $\mathrm{int}(s)$ and preservation of local and global semianalyticity on $\mathbb{R}$ under closure, interior, and frontier.
- **Empty-interior, discrete-closed, nowhere-dense, and bounded-finite characterizations** (`IsClosed.isSemianalytic_of_isDiscrete_real`, `TauCeti.IsSemianalytic.isClosed_of_interior_eq_empty_real`, `TauCeti.IsSemianalytic.isDiscrete_of_interior_eq_empty_real`, `TauCeti.isSemianalytic_and_interior_eq_empty_iff`, `TauCeti.IsSemianalytic.isNowhereDense_real_iff`, `Bornology.IsBounded.finite_iff_interior_eq_empty_of_isSemianalytic`, `TauCeti.not_semianalyticAt_ratCast_range`, `TauCeti.not_isSemianalytic_ratCast_range`).
- **Order-connected sets and local finiteness of connected components on $\mathbb{R}$** (`Set.OrdConnected.isSemianalytic`, `IsPreconnected.isSemianalytic_real`, `TauCeti.isSemianalytic_connectedComponentIn_real`, `TauCeti.SemianalyticAt.exists_Ioo_ncard_connectedComponentIn_le_three`, `TauCeti.IsSemianalytic.locallyFinite_connectedComponentIn_real`, `TauCeti.IsSemianalytic.finite_image_connectedComponentIn_inter`, `Bornology.IsBounded.finite_image_connectedComponentIn_of_isSemianalytic`), together with the unbounded integer-lattice sharpness witness (`TauCeti.isSemianalytic_intCast_range`, `TauCeti.infinite_connectedComponentIn_intCast_range`).

**Main declarations**

- `TauCeti.closureSignSet`, `TauCeti.interiorSignSet`: closure and interior operators on subsets of `SignType`.
- `TauCeti.eventuallyEq_closure_setOf_sign`, `TauCeti.eventuallyEq_interior_setOf_sign`: local germ formulas for `closure s` and `interior s` from a sign-cell presentation at $x \in \mathbb{R}$.
- `TauCeti.SemianalyticAt.closure_real`, `TauCeti.SemianalyticAt.interior_real`, `TauCeti.SemianalyticAt.frontier_real`, `TauCeti.IsSemianalytic.closure_real`, `TauCeti.IsSemianalytic.interior_real`, `TauCeti.IsSemianalytic.frontier_real`: stability of semianalyticity on $\mathbb{R}$ under closure, interior, and frontier.
- `TauCeti.isSemianalytic_and_interior_eq_empty_iff`: $s \subseteq \mathbb{R}$ is semianalytic with empty interior if and only if $s$ is closed and discrete.
- `TauCeti.IsSemianalytic.isNowhereDense_real_iff`, `Bornology.IsBounded.finite_iff_interior_eq_empty_of_isSemianalytic`, `TauCeti.not_isSemianalytic_ratCast_range`: nowhere-density, bounded finiteness, and failure of semianalyticity for $\mathbb{Q} \subseteq \mathbb{R}$.
- `Set.OrdConnected.isSemianalytic`, `IsPreconnected.isSemianalytic_real`, `TauCeti.isSemianalytic_connectedComponentIn_real`: global semianalyticity of order-connected sets, preconnected sets, and connected components on $\mathbb{R}$.
- `TauCeti.SemianalyticAt.exists_Ioo_ncard_connectedComponentIn_le_three`, `TauCeti.IsSemianalytic.locallyFinite_connectedComponentIn_real`, `TauCeti.IsSemianalytic.finite_image_connectedComponentIn_inter`, `Bornology.IsBounded.finite_image_connectedComponentIn_of_isSemianalytic`: local three-component bound, local finiteness, compact-intersection finiteness, and bounded finiteness of connected components on $\mathbb{R}$.

**Sources**: [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Bierstone & Milman 1988](https://doi.org/10.1007/bf02699126), *Semianalytic and subanalytic sets*; [Denef & van den Dries 1988](https://doi.org/10.2307/1971463), *p-adic and Real Subanalytic Sets*


### Topology of Filled Hulls and Frontiers Bounded by Planar Real-Analytic Zero Sets

`PaperLib.Geometry.RealAnalytic.PlanarCurveTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RealAnalytic/PlanarCurveTopology.lean) · 9 public theorems · 0 definitions · 1,300 lines

This module develops topological properties of the filled hull `TauCeti.filledHull U₀` of an open subset `U₀` in a proper real normed space (in particular `ℂ`) and proves local connectedness of `frontier U₀` and `frontier (TauCeti.filledHull U₀)` when `U₀` avoids and is bounded by the zero locus of a non-degenerate real-analytic function `g : ℂ → ℝ`.

**Main declarations**

- `RealAnalytic.isOpen_filledHull`: `TauCeti.filledHull U₀` is open whenever `U₀` is open in a proper normed space.
- `RealAnalytic.isBounded_filledHull`: `TauCeti.filledHull U₀` is bounded whenever `U₀` is bounded.
- `RealAnalytic.filledHull_filledHull`: idempotence of `TauCeti.filledHull`.
- `RealAnalytic.isConnected_filledHull`: connectedness of `TauCeti.filledHull U₀` for open connected `U₀` in a nontrivial proper real normed space.
- `RealAnalytic.isSimplyConnected_filledHull`: simple connectedness of `TauCeti.filledHull U₀` for open connected `U₀ ⊆ ℂ`.
- `RealAnalytic.frontier_filledHull_subset`: `frontier (TauCeti.filledHull U₀) ⊆ frontier U₀` for open `U₀`.
- `RealAnalytic.locallyConnectedSpace_frontier_of_realAnalytic_zero`: local connectedness of `frontier U₀` when `frontier U₀ ⊆ {z ∈ B | g z = 0}` and `U₀ ⊆ {g ≠ 0}`.
- `RealAnalytic.locallyConnectedSpace_frontier_filledHull_of_realAnalytic_zero`: local connectedness of `frontier (TauCeti.filledHull U₀)` when `frontier U₀ ⊆ {z ∈ B | g z = 0}` and `U₀ ⊆ {g ≠ 0}`.
- `RealAnalytic.locallyConnectedSpace_frontier_filledHull_of_isPreconnected`: preconnected-domain corollary requiring only `∃ z ∈ B, g z ≠ 0`.

**Sources**: [Bierstone & Milman 1988](https://doi.org/10.1007/bf02699126), *Semianalytic and subanalytic sets*; [Łojasiewicz 1991](https://doi.org/10.1007/978-3-0348-7617-9), *Introduction to Complex Analytic Geometry*; [Narasimhan 1966](https://doi.org/10.1007/bfb0077071), *Introduction to the Theory of Analytic Spaces*; [Bruhat & Whitney 1959](https://doi.org/10.1007/bf02565913), *Quelques propriétés fondamentales des ensembles analytiques-réels*


### Products, Slices, and Semianalytic Maps

`PaperLib.Geometry.RealAnalytic.SemianalyticMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RealAnalytic/SemianalyticMap.lean) · 82 public theorems · 5 definitions · 824 lines

This module develops Cartesian product, coordinate-slice, and manifold locally finite union stability for semianalytic sets, introduces local-domain and global semianalytic maps on real normed spaces and charted spaces via their graphs, establishes their structural and algebraic calculus together with real-analytic and semialgebraic bridges, and constructs the canonical piecewise-analytic examples (`abs`, `max`, `min`), Dirichlet's rational indicator counterexample, and the discrete hyperbola lattice witnessing failure of semianalyticity under unbounded linear projection.

**Main declarations**

- `TauCeti.IsAnalyticBooleanCombination.prod`, `TauCeti.SemianalyticAt.prod`, `TauCeti.IsSemianalytic.prod`, `TauCeti.isSemianalytic_prod_iff`: Cartesian products and coordinate slices (`preimage_prodMk_left`, `preimage_prodMk_right`) of semianalytic sets.
- `TauCeti.MSemianalyticAt.biUnion`, `TauCeti.MSemianalyticAt.biInter`, `TauCeti.IsMSemianalytic.biUnion`, `TauCeti.IsMSemianalytic.biInter`, `LocallyFinite.isMSemianalytic_iUnion`, `TauCeti.MSemianalyticAt.prod`, `TauCeti.IsMSemianalytic.prod`: finite set-indexed operations, unconditional locally finite unions, and boundaryless products for manifold semianalytic sets.
- `TauCeti.IsSemianalyticOn`, `TauCeti.IsSemianalyticMap`, `TauCeti.IsMSemianalyticOn`, `TauCeti.IsMSemianalyticMap`: semianalytic maps on domains and globally on real normed spaces and charted spaces via `Set.graphOn`.
- `TauCeti.IsSemianalyticOn.glue`, `TauCeti.IsMSemianalyticOn.glue`, `LocallyFinite.isSemianalyticOn_iUnion`, `TauCeti.IsSemianalyticOn.neg`, `TauCeti.IsSemianalyticOn.const_smul_of_ne_zero`, `TauCeti.IsSemianalyticOn.prodMk`, `TauCeti.IsSemianalyticOn.pi`, `TauCeti.IsSemianalyticMap.comp_analyticOnNhd`: piecewise gluing, locally finite domain unions, and graph-pullback operations on semianalytic maps.
- `AnalyticOnNhd.isSemianalyticOn`, `AnalyticOnNhd.isSemianalyticMap`, `ContinuousLinearMap.isSemianalyticMap`, `TauCeti.IsSemianalyticOn.const_smul`, `TauCeti.IsSemialgebraicOn.isSemianalyticOn`, `TauCeti.IsSemialgebraicMap.isSemianalyticMap`: bridges from real-analytic maps into finite-dimensional targets and from semialgebraic maps.
- `TauCeti.isSemianalyticMap_abs`, `TauCeti.isSemianalyticMap_max`, `TauCeti.isSemianalyticMap_min`, `TauCeti.not_analyticAt_abs_zero`, `TauCeti.not_isSemianalyticMap_ratIndicator`, `TauCeti.hyperbolaLatticeSet`, `TauCeti.isSemianalytic_hyperbolaLatticeSet`, `TauCeti.not_semianalyticAt_fst_image_hyperbolaLatticeSet`, `TauCeti.exists_isSemianalytic_graphOn_and_not_isSemianalytic`: piecewise-linear semianalytic maps, non-semianalyticity of `ℚ`'s indicator, and the discrete hyperbola lattice counterexample.

**Sources**: [Bierstone & Milman 1988](https://doi.org/10.1007/bf02699126), *Semianalytic and subanalytic sets*; [Shiota 1997](https://doi.org/10.1007/978-1-4612-2008-4), *Geometry of Subanalytic and Semialgebraic Sets*; [Denef & van den Dries 1988](https://doi.org/10.2307/1971463), *p-adic and Real Subanalytic Sets*; [Gabriélov 1968](https://doi.org/10.1007/bf01075680), *Projections of semi-analytic sets*


### Subanalytic Sets, Intrinsic Dimension, Fiber Bounds, and Codimension-One Nullity

`PaperLib.Geometry.RealAnalytic.Subanalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RealAnalytic/Subanalytic.lean) · 38 public theorems · 8 definitions · 980 lines

Develops `Manifold.SubanalyticAt`, `Manifold.IsSubanalytic`, and `Manifold.subanalyticDim` under standard Lean axioms; see Bierstone–Milman, *Publ. Math. IHÉS* **67** (1988), 5–42.

**Public declarations** (extracted from source; the module docstring lists none)

`subanalyticDim`, `subanalyticDim_def`, `subanalyticDim_le_iff`, `le_subanalyticDim`, `subanalyticDim_eq_bot_iff`, `subanalyticDim_empty`, `subanalyticDim_mono`, `subanalyticDim_eq_semialgebraicDim`, `subanalyticDim_le_of_isEmbedding`, `subanalyticDim_image_of_isEmbedding`, `subanalyticDim_image_homeomorph`, `subanalyticDim_eq_of_isOpenEmbedding`, `subanalyticDim_le_finrank`, `subanalyticDim_eq_of_isOpen`, `subanalyticDim_lt_natCast_iff_le_pred`, `subanalyticDim_iUnion_of_isLocallyClosed`, `subanalyticDim_biUnion_of_isLocallyClosed`, `SubanalyticAt`, `subanalyticAt_def`, `IsSubanalytic`, `isSubanalytic_def`, `isSubanalytic_iff`, `IsSubanalytic.subanalyticAt`, `subanalyticAt_empty`, `isSubanalytic_empty`, `SubanalyticAt.congr`, `SubanalyticAt.union`, `IsSubanalytic.union`, `IsSubanalytic.biUnion`, `isSubanalytic_iUnion_of_locallyFinite`, `IsSubanalytic.iUnion`, `isSubanalytic_of_isMSemianalytic`, `isMSemianalytic_and_subanalyticDim_zeroSet_lt`, `subanalyticDim_zeroSet_le_pred`, `exists_countable_compact_isMSemianalytic_cover`, `subanalyticDim_prod_and_isSubanalytic_snd`, `manifoldDimH_le_of_isSubanalytic_of_subanalyticDim_le`, `isNullSet_of_isSubanalytic_of_subanalyticDim_lt`, `isSubanalytic_unitCircle_and_isNullSet`, `isSubanalytic_and_not_isNullSet_Ioo_real` …

**Sources**: [Bierstone & Milman 1988](https://doi.org/10.1007/bf02699126), *Semianalytic and subanalytic sets*; [Shiota 1997](https://doi.org/10.1007/978-1-4612-2008-4), *Geometry of Subanalytic and Semialgebraic Sets*; [Denef & van den Dries 1988](https://doi.org/10.2307/1971463), *p-adic and Real Subanalytic Sets*; [Gabriélov 1968](https://doi.org/10.1007/bf01075680), *Projections of semi-analytic sets*


### Measure Zero of Real-Analytic Zero Sets (Mityagin's Theorem)

`PaperLib.Geometry.RealAnalytic.ZeroSetMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RealAnalytic/ZeroSetMeasure.lean) · 18 public theorems · 1 definitions · 785 lines

A real-analytic function on a connected open subset of a finite-dimensional real normed space, or on a preconnected boundaryless real-analytic manifold, either vanishes identically or has a zero locus of measure zero. This fundamental dichotomy (often attributed to Mityagin in the elementary Fubini form on $\mathbb{R}^n$) extends to arbitrary additive Haar measures, to chartwise nullity (`TauCeti.IsNullSet`), to Riemannian volume measures and their densities, and to proper global real-analytic subsets (`TauCeti.IsRealAnalyticSet`, `TauCeti.IsMRealAnalyticSet`).

**Main declarations**

- `RealAnalytic.countable_setOf_mem_Ioo_eq_zero`, `RealAnalytic.measure_setOf_mem_Ioo_eq_zero`, `RealAnalytic.volume_setOf_mem_Ioo_eq_zero`, `RealAnalytic.countable_setOf_mem_eq_zero_real`, `RealAnalytic.measure_setOf_mem_eq_zero_real`: countability and atomless measure zero for one-dimensional real-analytic zero sets.
- `RealAnalytic.volume_setOf_mem_pi_Ioo_eq_zero`: Lebesgue measure zero on open coordinate boxes in `Fin n → ℝ`.
- `RealAnalytic.measure_setOf_eq_zero_of_analyticOnNhd`, `RealAnalytic.measure_setOf_eq_zero_of_analyticOnNhd_univ`, `RealAnalytic.measure_inter_eq_zero_of_realAnalyticAt`, `RealAnalytic.measure_eq_zero_of_isRealAnalyticSet`: Haar measure zero for real-analytic zero sets and real-analytic subsets in finite-dimensional real normed spaces.
- `RealAnalytic.isNullSet_setOf_eq_zero`, `RealAnalytic.isNullSet_of_isMRealAnalyticSet`: chartwise nullity on boundaryless preconnected `C^ω` manifolds.
- `RealAnalytic.riemannianVolume_setOf_eq_zero`, `RealAnalytic.riemannianVolume_withDensity_setOf_eq_zero`, `RealAnalytic.riemannianVolume_eq_zero_of_isMRealAnalyticSet`: Riemannian volume zero and density-weighted volume zero.
- `RealAnalytic.measure_eq_zero_of_isNullSet_of_chartwise_addHaar`, `RealAnalytic.measure_setOf_eq_zero_of_contMDiff`, `RealAnalytic.measure_eq_zero_of_isMRealAnalyticSet`: nullity for arbitrary Borel measures whose chart pushforwards are absolutely continuous with respect to coordinate Haar measure.

**Sources**: [Mityagin 2020](https://doi.org/10.1134/s0001434620030189), *The Zero Set of a Real Analytic Function*; [Krantz & Parks 2002](https://doi.org/10.1007/978-0-8176-8134-0), *A Primer of Real Analytic Functions*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


