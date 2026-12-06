# Complex Analytic

Area `PaperLib.Geometry.ComplexAnalytic` of DeepMind's PaperLib: 9 modules, 153 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineCone` | 30 | Affine Cones over Complex Projective Analytic Sets and Homogeneous Taylor Ideals |
| `Chow` | 9 | Chow's Algebraicity Theorem and Projective Bishop–Chow / Shiffman–Chow Continuation |
| `DimensionDecomposition` | 9 | Pure-Dimensional Stratum Decomposition of Complex-Analytic Sets |
| `ExtensionWitnesses` | 31 | Complex-Analytic Extension Base Cases and Sharpness Witnesses (under standard Lean axioms) |
| `IsolatedFiber` | 12 | Compact Complex-Analytic Sets and Isolated Holomorphic Fibers |
| `LocalParametrization` | 6 | Local Weierstrass Sheet Parametrization and Smooth-Locus Density |
| `OneDimParametrization` | 5 | One-Dimensional Complex-Analytic Parametrization and Local Defining Equations |
| `ProjectiveZeroLocus` | 11 | Complex Projective Zero Loci, Low-Dimensional Chow Theorems, and Affine Sharpness |
| `WeierstrassProjection` | 40 | Bounded Weierstrass Projections and Analyticity of Proper Base Images |

### Affine Cones over Complex Projective Analytic Sets and Homogeneous Taylor Ideals

`PaperLib.Geometry.ComplexAnalytic.AffineCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/AffineCone.lean) · 30 public theorems · 3 definitions · 468 lines

For a subset `X ⊆ ℙ ℂ (Fin (n + 1) → ℂ)`, the *punctured affine cone* `ComplexAnalytic.puncturedAffineCone X` in `ComplexAnalytic.puncturedSpace (n + 1)` consists of all nonzero vectors `v : Fin (n + 1) → ℂ` whose projectivization `[v]` lies in `X`, and the *affine cone* `ComplexAnalytic.affineCone X` adjoins the origin `0`. When `X` is nonempty and closed in `ℙ ℂ (Fin (n + 1) → ℂ)`, `affineCone X` coincides with the closure of `puncturedAffineCone X` in `Fin (n + 1) → ℂ`.

**Main declarations**

- `ComplexAnalytic.puncturedSpace`, `ComplexAnalytic.puncturedAffineCone`, `ComplexAnalytic.affineCone`
- `ComplexAnalytic.smul_mem_puncturedAffineCone`, `ComplexAnalytic.smul_mem_affineCone`, `ComplexAnalytic.closure_puncturedAffineCone_eq_affineCone`
- `ComplexAnalytic.isComplexAnalyticSetIn_puncturedAffineCone`
- `ComplexAnalytic.complexAnalyticRegLocus_zero_eq_empty_of_smul_mem`, `ComplexAnalytic.complexAnalyticRegLocus_zero_puncturedAffineCone_eq_empty`
- `ComplexAnalytic.exists_isHomogeneous_eval_eq_multilinearMap`
- `ComplexAnalytic.exists_complexProjectiveZeroLocus_of_complexAnalyticAt_affineCone`, `ComplexAnalytic.isComplexAnalyticSet_affineCone_complexProjectiveZeroLocus`, `ComplexAnalytic.complexAnalyticAt_affineCone_zero_iff`, `ComplexAnalytic.isComplexAnalyticSet_affineCone_iff`

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Chow 1949](https://doi.org/10.2307/2372375), *On Compact Complex Analytic Varieties*; [Chirka 1989](https://doi.org/10.1007/978-3-642-61525-2_3), *Complex Analytic Sets*


### Chow's Algebraicity Theorem and Projective Bishop–Chow / Shiffman–Chow Continuation

`PaperLib.Geometry.ComplexAnalytic.Chow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/Chow.lean) · 9 public theorems · 0 definitions · 228 lines

Flags: 6 results depend on megatheorems

Proves Chow's theorem (`TauCeti.chow_exists_complexProjectiveZeroLocus`) as a `@[megatheorem_corollary]` theorem derived from Bishop's complex-analytic extension theorem (`PaperLib.Geometry.Complex.Analytic.bishop_isPureDimComplexAnalyticSetIn_closure_inter`), asserting that every global manifold complex-analytic subset `X ⊆ ℙ ℂ (Fin (n + 1) → ℂ)` is the common projective zero locus `TauCeti.complexProjectiveZeroLocus p` of a finite family of homogeneous polynomials, together with empty and ambient base cases under standard Lean axioms and `@[megatheorem_corollary]` consequences: the analytic–algebraic equivalence on `ℙⁿ(ℂ)`, projective Bishop–Chow algebraization across a projective variety of vanishing `2k`-Hausdorff boundary intersection, and projective Shiffman–Chow algebraization across a closed thin obstacle of vanishing `(2k - 1)`-Hausdorff measure (`k ≥ 1`).

**Main declarations**

- Helpers and base cases under standard Lean axioms: `TauCeti.IsPureDimComplexAnalyticSet.isMComplexAnalyticSet`, `TauCeti.exists_complexProjectiveZeroLocus_empty`, `TauCeti.exists_complexProjectiveZeroLocus_univ`.
- `@[megatheorem_corollary]` Chow's theorem, equivalence, and algebraization corollaries: `TauCeti.chow_exists_complexProjectiveZeroLocus`, `TauCeti.isMComplexAnalyticSet_projectivization_iff`, `TauCeti.IsPureDimComplexAnalyticSet.chow_exists_complexProjectiveZeroLocus`, `TauCeti.bishop_chow_exists_complexProjectiveZeroLocus_closure`, `TauCeti.bishop_chow_exists_complexProjectiveZeroLocus_closure_of_preconnected`, `TauCeti.shiffman_chow_exists_complexProjectiveZeroLocus_closure`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Chow 1949](https://doi.org/10.2307/2372375), *On Compact Complex Analytic Varieties*; [Bishop 1964](https://doi.org/10.1307/mmj/1028999180), *Conditions for the analyticity of certain sets*; [Shiffman 1968](https://doi.org/10.1307/mmj/1028999912), *On the removal of singularities of analytic sets*


### Pure-Dimensional Stratum Decomposition of Complex-Analytic Sets

`PaperLib.Geometry.ComplexAnalytic.DimensionDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/DimensionDecomposition.lean) · 9 public theorems · 0 definitions · 800 lines

Flags: 4 results depend on megatheorems

Proves under standard Lean axioms nonvanishing of `2k`-Hausdorff measure and dimension uniqueness for nonempty `k`-dimensional complex-analytic submanifolds, sharp Hausdorff nullity above `2m` for bounded Weierstrass projections (`IsWeierstrassBounded.isChartHausdorffNull_of_lt`), and the global topological union identity `Z = ⋃ k : Fin (N + 1), closure (complexAnalyticRegLocus e k Z U) ∩ U`. Combining Weierstrass induction on `m` with Bishop's continuation theorem (`PaperLib.Geometry.Complex.Analytic.bishop_isPureDimComplexAnalyticSetIn_closure_inter`) yields `@[megatheorem_corollary]` complex-analyticity, pure `k`-dimensionality, and singular-locus `2k`-Hausdorff nullity of every stratum `closure (complexAnalyticRegLocus e k Z U) ∩ U` in `ℂ^N`.

**Main declarations**

- Standard Lean axioms submanifold dimension uniqueness, Weierstrass Hausdorff bounds, and union: `ComplexAnalytic.hausdorffMeasure_ne_zero_of_isAnalyticSubmanifold`, `ComplexAnalytic.eq_of_isAnalyticSubmanifold_nonempty`, `ComplexAnalytic.IsWeierstrassBounded.isChartHausdorffNull_of_lt`, `ComplexAnalytic.IsWeierstrassBounded.complexAnalyticRegLocus_eq_empty_of_gt`, `ComplexAnalytic.eq_iUnion_closure_complexAnalyticRegLocus_inter`.
- `@[megatheorem_corollary]` pure-dimensional stratum theorems (from Bishop's extension theorem): `ComplexAnalytic.isPureDimComplexAnalyticSetIn_closure_sdiff_of_null_sing`, `ComplexAnalytic.IsWeierstrassBounded.isPureDimComplexAnalyticSetIn_closure_regLocus`, `ComplexAnalytic.isPureDimComplexAnalyticSetIn_closure_regLocus`, `ComplexAnalytic.isChartHausdorffNull_sdiff_complexAnalyticRegLocus`.

**Sources**: [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Chirka 1989](https://doi.org/10.1007/978-3-642-61525-2_3), *Complex Analytic Sets*; [Bishop 1964](https://doi.org/10.1307/mmj/1028999180), *Conditions for the analyticity of certain sets*; [Shiffman 1968](https://doi.org/10.1307/mmj/1028999912), *On the removal of singularities of analytic sets*


### Complex-Analytic Extension Base Cases and Sharpness Witnesses (under standard Lean axioms)

`PaperLib.Geometry.ComplexAnalytic.ExtensionWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/ExtensionWitnesses.lean) · 31 public theorems · 0 definitions · 799 lines

Provides standard Lean axioms removable-singularity base cases and sharpness counterexamples for Bishop's and Shiffman's complex-analytic continuation theorems:

- **Disjoint-closure and dimension-zero base cases** (`TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_eq_of_disjoint`, `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_of_disjoint`, `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_eq_of_zero`, `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_of_zero`, `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_of_null_zero`).
- **Bounded holomorphic graph across a complex line** (`TauCeti.isComplexAnalyticSet_coordZero_eq`, `TauCeti.isMComplexAnalyticSetIn_coordZero_eq`, `TauCeti.isPureDimComplexAnalyticSetIn_holomorphicGraph_punctured`, `TauCeti.closure_holomorphicGraph_inter_coordZero_eq`, `TauCeti.isChartHausdorffNull_two_closure_holomorphicGraph_inter`, `TauCeti.isChartHausdorffNull_one_closure_holomorphicGraph_inter`, `TauCeti.closure_holomorphicGraph_inter_eq`, `TauCeti.isPureDimComplexAnalyticSetIn_closure_holomorphicGraph`).
- **Sharpness of complex-analyticity of `B` in Bishop and exponent `2k - 1` in Shiffman** (`TauCeti.isClosed_setOf_im_eq_zero`, `TauCeti.isPureDimComplexAnalyticSetIn_setOf_zero_lt_im`, `TauCeti.closure_setOf_zero_lt_im_eq`, `TauCeti.closure_setOf_zero_lt_im_inter_im_eq_zero`, `TauCeti.hausdorffMeasure_two_closure_setOf_zero_lt_im_inter`, `TauCeti.isChartHausdorffNull_two_closure_setOf_zero_lt_im_inter`, `TauCeti.hausdorffMeasure_one_closure_setOf_zero_lt_im_inter_ne_zero`, `TauCeti.not_isChartHausdorffNull_one_closure_setOf_zero_lt_im_inter`, `TauCeti.not_complexAnalyticAt_closure_setOf_zero_lt_im`, `TauCeti.not_complexAnalyticAt_setOf_im_eq_zero`).
- **Sharpness of `2k`-Hausdorff nullity in Bishop via `e^(1/z)`** (`TauCeti.isComplexAnalyticSet_coordZero_eq_zero`, `TauCeti.isMComplexAnalyticSet_coordZero_eq_zero`, `TauCeti.isPureDimComplexAnalyticSetIn_expInvGraph`, `TauCeti.closure_expInvGraph_eq`, `TauCeti.closure_expInvGraph_inter_coordZero_eq`, `TauCeti.hausdorffMeasure_two_closure_expInvGraph_inter_ne_zero`, `TauCeti.not_isChartHausdorffNull_two_closure_expInvGraph_inter`, `TauCeti.not_complexAnalyticAt_closure_expInvGraph`).

**Main declarations**

- `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_eq_of_disjoint`, `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_of_disjoint`, `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_eq_of_zero`, `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_of_zero`, `TauCeti.IsPureDimComplexAnalyticSetIn.closure_inter_of_null_zero`
- `TauCeti.isComplexAnalyticSet_coordZero_eq`, `TauCeti.isMComplexAnalyticSetIn_coordZero_eq`, `TauCeti.isPureDimComplexAnalyticSetIn_holomorphicGraph_punctured`, `TauCeti.closure_holomorphicGraph_inter_coordZero_eq`, `TauCeti.isChartHausdorffNull_two_closure_holomorphicGraph_inter`, `TauCeti.isChartHausdorffNull_one_closure_holomorphicGraph_inter`, `TauCeti.closure_holomorphicGraph_inter_eq`, `TauCeti.isPureDimComplexAnalyticSetIn_closure_holomorphicGraph`
- `TauCeti.isClosed_setOf_im_eq_zero`, `TauCeti.isPureDimComplexAnalyticSetIn_setOf_zero_lt_im`, `TauCeti.closure_setOf_zero_lt_im_eq`, `TauCeti.closure_setOf_zero_lt_im_inter_im_eq_zero`, `TauCeti.hausdorffMeasure_two_closure_setOf_zero_lt_im_inter`, `TauCeti.isChartHausdorffNull_two_closure_setOf_zero_lt_im_inter`, `TauCeti.hausdorffMeasure_one_closure_setOf_zero_lt_im_inter_ne_zero`, `TauCeti.not_isChartHausdorffNull_one_closure_setOf_zero_lt_im_inter`, `TauCeti.not_complexAnalyticAt_closure_setOf_zero_lt_im`, `TauCeti.not_complexAnalyticAt_setOf_im_eq_zero`
- `TauCeti.isComplexAnalyticSet_coordZero_eq_zero`, `TauCeti.isMComplexAnalyticSet_coordZero_eq_zero`, `TauCeti.isPureDimComplexAnalyticSetIn_expInvGraph`, `TauCeti.closure_expInvGraph_eq`, `TauCeti.closure_expInvGraph_inter_coordZero_eq`, `TauCeti.hausdorffMeasure_two_closure_expInvGraph_inter_ne_zero`, `TauCeti.not_isChartHausdorffNull_two_closure_expInvGraph_inter`, `TauCeti.not_complexAnalyticAt_closure_expInvGraph`

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Fuks 1963](https://doi.org/10.1090/mmono/008), *Introduction to the Theory of Analytic Functions of Several Complex Variables*; [Bishop 1964](https://doi.org/10.1307/mmj/1028999180), *Conditions for the analyticity of certain sets*; [Shiffman 1968](https://doi.org/10.1307/mmj/1028999912), *On the removal of singularities of analytic sets*; [Chirka 1989](https://doi.org/10.1007/978-3-642-61525-2_3), *Complex Analytic Sets*


### Compact Complex-Analytic Sets and Isolated Holomorphic Fibers

`PaperLib.Geometry.ComplexAnalytic.IsolatedFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/IsolatedFiber.lean) · 12 public theorems · 5 definitions · 1,470 lines

Establishes two finite-dimensional complex-analytic rigidity theorems under standard Lean axioms:

1. **Finiteness of compact complex-analytic sets** (`ComplexAnalytic.isComplexAnalyticSetIn_finite_of_isCompact`, `ComplexAnalytic.isComplexAnalyticSet_finite_of_isCompact`): every compact subset of a finite-dimensional complex normed space `E` that is complex-analytic in an open neighborhood (or globally) is finite.
2. **Derivative injectivity near isolated holomorphic fibers** (`AnalyticAt.exists_injective_fderiv_of_isolated_fiber`, `AnalyticAt.exists_ne_and_apply_eq_of_not_injective_fderiv`, `AnalyticAt.exists_ne_and_apply_eq_of_finrank_range_fderiv_lt`, `AnalyticAt.finrank_le_of_isolated_fiber`): if a holomorphic map `f : E → F` between finite-dimensional complex normed spaces has `z₀` isolated in `f ⁻¹' {f z₀}`, then every neighborhood of `z₀` contains a point where `fderiv ℂ f z` is injective (hence `Module.finrank ℂ E ≤ Module.finrank ℂ F`).

**Main declarations**

- `ComplexAnalytic.isComplexAnalyticSetIn_finite_of_isCompact`, `ComplexAnalytic.isComplexAnalyticSet_finite_of_isCompact`
- `AnalyticAt.exists_injective_fderiv_of_isolated_fiber`, `AnalyticAt.exists_ne_and_apply_eq_of_not_injective_fderiv`, `AnalyticAt.exists_ne_and_apply_eq_of_finrank_range_fderiv_lt`, `AnalyticAt.finrank_le_of_isolated_fiber`
- Concrete witnesses: `ComplexAnalytic.sqPair_isolated_fiber_zero`, `ComplexAnalytic.fderiv_sqPair_zero`, `ComplexAnalytic.exists_injective_fderiv_sqPair`, `ComplexAnalytic.finrank_range_fderiv_sumCoord_lt`, `ComplexAnalytic.exists_ne_and_sumCoord_eq_zero`, `ComplexAnalytic.not_isComplexAnalyticSet_closedBall`

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Chirka 1989](https://doi.org/10.1007/978-3-642-61525-2_3), *Complex Analytic Sets*; [Chow 1949](https://doi.org/10.2307/2372375), *On Compact Complex Analytic Varieties*


### Local Weierstrass Sheet Parametrization and Smooth-Locus Density

`PaperLib.Geometry.ComplexAnalytic.LocalParametrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/LocalParametrization.lean) · 6 public theorems · 0 definitions · 841 lines

Subresultant minors of parametric monic polynomials construct a generically nonvanishing holomorphic discriminant away from which the reduced factor splits into distinct holomorphic root branches with locally constant multiplicities. Combining these branches with filtered multiset elementary symmetric discriminants over bounded Weierstrass projections yields local holomorphic graph sheets and proves, under standard Lean axioms, smooth-locus density in `ℂ^N`.

**Public declarations** (extracted from source; the module docstring lists none)

`count_piRoots`, `exists_analyticOnNhd_separable_roots`, `IsWeierstrassBounded.exists_open_base_smooth_sheet_discriminant`, `IsWeierstrassBounded.subset_complexAnalyticRegLocus_of_smooth_sheet`, `IsWeierstrassBounded.exists_nonempty_complexAnalyticRegLocus`, `subset_closure_iUnion_complexAnalyticRegLocus`

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Chirka 1989](https://doi.org/10.1007/978-3-642-61525-2_3), *Complex Analytic Sets*; [Bishop 1964](https://doi.org/10.1307/mmj/1028999180), *Conditions for the analyticity of certain sets*


### One-Dimensional Complex-Analytic Parametrization and Local Defining Equations

`PaperLib.Geometry.ComplexAnalytic.OneDimParametrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/OneDimParametrization.lean) · 5 public theorems · 0 definitions · 1,440 lines

Establishes local Weierstrass localization, Puiseux branch lifting and uniformization for holomorphic monic polynomials over a one-dimensional base, local holomorphic curve parametrization through arbitrary points of pure one-dimensional complex-analytic sets in `ℂ^N`, and single-equation holomorphic defining functions for pure one-dimensional complex-analytic sets in `ℂ^2`.

**Main declarations**

- `ComplexAnalytic.IsWeierstrassBounded.exists_localized_at_mem`: localization of a bounded Weierstrass analytic set around a member point so every bounding monic polynomial collapses to a single power `(X - C (w_p q)) ^ d'_q` at the base point.
- `ComplexAnalytic.exists_puiseux_branches_monicOfCoeff`, `ComplexAnalytic.exists_puiseux_monicOfCoeff`: Puiseux lifting on a left half-plane and holomorphic Puiseux disc factorization for a holomorphic monic polynomial over a punctured disc.
- `ComplexAnalytic.exists_analyticOnNhd_curve_of_isPureDim_one`: local nonconstant holomorphic disc parametrization passing through any point of a pure one-dimensional complex-analytic set in `ℂ^N`.
- `ComplexAnalytic.exists_analyticOnNhd_eq_zero_of_isPureDim_one_finTwo`: local single-equation holomorphic defining function for any pure one-dimensional complex-analytic set in `ℂ^2`.

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Chirka 1989](https://doi.org/10.1007/978-3-642-61525-2_3), *Complex Analytic Sets*; [Chow 1949](https://doi.org/10.2307/2372375), *On Compact Complex Analytic Varieties*


### Complex Projective Zero Loci, Low-Dimensional Chow Theorems, and Affine Sharpness

`PaperLib.Geometry.ComplexAnalytic.ProjectiveZeroLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/ProjectiveZeroLocus.lean) · 11 public theorems · 0 definitions · 400 lines

Every projective algebraic subset `TauCeti.complexProjectiveZeroLocus p ⊆ ℙ ℂ (Fin (n + 1) → ℂ)` defined by finitely many homogeneous polynomials is a global manifold complex-analytic set, witnessed in each standard affine chart `Projectivization.affineOpenPartialHomeomorph` by the dehomogenizations `TauCeti.dehomogenize`. Conversely, in projective dimensions `0` and `1` (`ℙ ℂ (Fin 1 → ℂ)` and `ℙ ℂ (Fin 2 → ℂ)`), every global manifold complex-analytic subset is a projective zero locus (on `ℙ¹(ℂ)`, cut out by a single homogeneous polynomial) by connectedness, compactness, and the one-variable identity principle. By contrast, on non-compact affine space `ℂ`, the zero locus `{z : ℂ | Complex.sin z = 0}` is globally complex-analytic yet cannot be cut out by any finite polynomial system.

**Main declarations**

- `TauCeti.isMComplexAnalyticSet_complexProjectiveZeroLocus`
- `TauCeti.exists_homogeneous_complexProjectiveZeroLocus_fin_one`
- `TauCeti.exists_complexProjectiveZeroLocus_fin_one`
- `TauCeti.IsMComplexAnalyticSet.exists_complexProjectiveZeroLocus_fin_one`
- `TauCeti.exists_homogeneous_complexProjectiveZeroLocus_fin_two`
- `TauCeti.exists_complexProjectiveZeroLocus_fin_two`
- `TauCeti.isComplexAnalyticSet_setOf_sin_eq_zero`
- `TauCeti.isMComplexAnalyticSet_setOf_sin_eq_zero`
- `TauCeti.isComplexAnalyticSet_fin_one_setOf_sin_eq_zero`
- `TauCeti.not_exists_polynomial_eq_setOf_sin_eq_zero`
- `TauCeti.not_exists_mvPolynomial_eq_setOf_sin_eq_zero`

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Chow 1949](https://doi.org/10.2307/2372375), *On Compact Complex Analytic Varieties*; [Chirka 1989](https://doi.org/10.1007/978-3-642-61525-2_3), *Complex Analytic Sets*


### Bounded Weierstrass Projections and Analyticity of Proper Base Images

`PaperLib.Geometry.ComplexAnalytic.WeierstrassProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexAnalytic/WeierstrassProjection.lean) · 40 public theorems · 8 definitions · 792 lines

In fiber-first coordinates `Fin (c + m) → ℂ ≃ (Fin c → ℂ) × (Fin m → ℂ)`, `IsWeierstrassBounded` models complex-analytic subsets `Z` of `weierstrassCylinder c m B w₀ R` whose fiber coordinates satisfy monic polynomials over `B` with roots in `closedBall (w₀ q) (R q / 2)`. Under standard Lean axioms, we prove relative closedness of `baseCoords c m '' Z` in `B`, fiber finiteness, holomorphy of symmetric functions over filtered multiset root products (`piRoots`), the bounded Weierstrass Remmert projection theorem, and the general-position Weierstrass dimension-reduction step.

**Main declarations**

- `ComplexAnalytic.fiberCoords`, `ComplexAnalytic.baseCoords`, `ComplexAnalytic.splitCoords`, `ComplexAnalytic.weierstrassCylinder`, `ComplexAnalytic.liftBaseEquiv`
- `ComplexAnalytic.IsWeierstrassBounded`, `ComplexAnalytic.piRoots`, `ComplexAnalytic.analyticAt_sum_map_piRoots_filter`, `ComplexAnalytic.analyticAt_prod_map_piRoots_filter`
- `ComplexAnalytic.IsWeierstrassBounded.isComplexAnalyticSetIn_image_baseCoords`, `ComplexAnalytic.IsWeierstrassBounded.exists_step_of_notMem_interior`

**Sources**: [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*; [Chirka 1989](https://doi.org/10.1007/978-3-642-61525-2_3), *Complex Analytic Sets*; [Bishop 1964](https://doi.org/10.1307/mmj/1028999180), *Conditions for the analyticity of certain sets*


