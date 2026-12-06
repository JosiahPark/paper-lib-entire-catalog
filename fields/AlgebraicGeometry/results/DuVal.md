# Du Val

Area `PaperLib.AlgebraicGeometry.DuVal` of DeepMind's PaperLib: 10 modules, 532 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticZeta` | 19 | Multivariate Analytic Local Zeta Integrals and Normal-Crossings Change of Variables |
| `AxisBlowup` | 53 | Codimension-Two Coordinate-Axis Blowups and Binary Monomial Blowup Trees |
| `Basic` | 70 | ADE Du Val Surface Equations, Coxeter Numbers, and Quasi-Homogeneity |
| `BlowupChart` | 51 | Polynomial Singularities and Affine Origin Blowup Charts |
| `CartanInverse` | 71 | ADE Cartan Matrix Inverses, Minuscule Pullback Weights, and Non-Contractible `(-2)`-Graphs |
| `CurveQuotient` | 31 | Du Val Curve Quotients and Prime-Power Defect Bounds |
| `LocalRiemannRoch` | 65 | Local Orbifold Riemann–Roch and Blache Euler Identities for Cyclic Du Val Singularities |
| `PartialResolution` | 78 | Iterated Partial Crepant Resolutions and Mumford Pullbacks of Type-`A` Du Val Chains |
| `TrinomialResolution` | 55 | Embedded Monomial Log Resolutions of Trinomials and ADE Du Val Surfaces |
| `ZetaPoleIndex` | 39 | Local Zeta Pole Indices and Normal-Crossings Monomial Factorizations |

### Multivariate Analytic Local Zeta Integrals and Normal-Crossings Change of Variables

`PaperLib.AlgebraicGeometry.DuVal.AnalyticZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/AnalyticZeta.lean) · 19 public theorems · 3 definitions · 981 lines

This module establishes the analytic local zeta convergence and divergence machinery linking algebraic normal-crossings resolutions to local integrability thresholds over `ℝ`, `ℂ`, and any `RCLike` scalar field equipped with Borel additive Haar measure:

1. **Euclidean ball power integrability and finite-product Tonelli**: on any nontrivial finite-dimensional real normed space `E` with Borel additive Haar measure `μ`, `∫⁻ x in Metric.ball 0 r, (‖x‖₊ : ℝ≥0∞) ^ α ∂μ < ⊤ ↔ -(Module.finrank ℝ E : ℝ) < α`, with `ℝ` (`-1 < α`) and `ℂ` (`-2 < α`) specializations and finite-product Tonelli on `Fin d → E`.
2. **Nullity of nonzero polynomial hypersurfaces and real Jacobian determinants**: over any `RCLike` field `𝕜`, `{x : Fin d → 𝕜 | eval x f = 0}` is Lebesgue null for `f ≠ 0`, bridging finiteness of `∫⁻ x in U, (‖eval x f‖₊ : ℝ≥0∞) ^ β` with `IntegrableOn (x ↦ ‖eval x f‖ ^ β) U volume`, together with `|(fderiv ℝ Φ u).det| = ‖(jacobiMatrixAt P u).det‖ ^ Module.finrank ℝ 𝕜`.
3. **Local normal-crossings convergence and smooth-zero divergence**: local convergence (`c < 1` when `eval p (pderiv s₀ g) ≠ 0`, `p s₀ ≠ 0 ∨ γ s₀ = 0`, and `-1 < γ s` whenever `p s = 0`) and smooth-zero divergence (`1 ≤ c` when `p s₀ ≠ 0 ∨ γ s₀ = 0`), plus non-vanishing convergence and divergence, via `C¹` inverse function rectification and Haar Jacobian change of variables.
4. **Non-vacuity and sharpness witnesses**: concrete convergence, divergence, and sharpness witnesses over `ℝ` and `ℂ`, including sharpness of `p s₀ ≠ 0 ∨ γ s₀ = 0` at `g = X 0`, `p = 0`.

**Main declarations**

- `AlgebraicGeometry.lintegral_ball_zero_nnnorm_rpow_lt_top_iff`, `AlgebraicGeometry.lintegral_ball_zero_real_nnnorm_rpow_lt_top_iff`, `AlgebraicGeometry.lintegral_ball_zero_complex_nnnorm_rpow_lt_top_iff`, `AlgebraicGeometry.lintegral_pi_univ_prod`.
- `AlgebraicGeometry.volume_setOf_eval_eq_zero`, `AlgebraicGeometry.volume_compl_torus_eq_zero`, `AlgebraicGeometry.lintegral_eval_nnnorm_rpow_lt_top_iff_integrableOn`, `AlgebraicGeometry.abs_det_fderiv_real_eval_family`, `AlgebraicGeometry.abs_det_fderiv_real_eval_family_real`, `AlgebraicGeometry.abs_det_fderiv_real_eval_family_complex`.
- `AlgebraicGeometry.exists_isOpen_lintegral_nonvanishing_lt_top`, `AlgebraicGeometry.lintegral_nonvanishing_zero_eq_top`, `AlgebraicGeometry.exists_isOpen_lintegral_snc_lt_top`, `AlgebraicGeometry.exists_isOpen_lintegral_snc_real_lt_top`, `AlgebraicGeometry.exists_isOpen_lintegral_snc_complex_lt_top`, `AlgebraicGeometry.lintegral_snc_eq_top_of_one_le`, `AlgebraicGeometry.lintegral_snc_real_eq_top_of_one_le`, `AlgebraicGeometry.lintegral_snc_complex_eq_top_of_one_le`.
- `AlgebraicGeometry.exists_nontrivial_analyticZeta_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.AnalyticZeta` (DuVal.AnalyticZeta). (15 declarations; Denef 1991; Veys 1993)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.AnalyticZeta` (DuVal.AnalyticZeta). (4 declarations; Denef 1991; Veys 1993)

**Sources**: [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Denef 1991](https://openalex.org/W2523967667), *Report on Igusa's local zeta function*; [Veys 1993](https://doi.org/10.24033/bsmf.2219), *Poles of Igusa's local zeta function and monodromy*


### Codimension-Two Coordinate-Axis Blowups and Binary Monomial Blowup Trees

`PaperLib.AlgebraicGeometry.DuVal.AxisBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/AxisBlowup.lean) · 53 public theorems · 17 definitions · 635 lines

This module constructs codimension-two coordinate-axis blowup charts (`{X_i = X_j = 0}`, `i ≠ j`) in arbitrary dimension `d` together with finite binary trees of coordinate-axis blowups and their composite unimodular monomial charts:

1. **Codimension-two axis blowup charts**: polynomial coordinate family `axisBlowupPoly`, `R`-algebra endomorphism `axisBlowupEnd`, point map `axisBlowupMap`, formal Jacobian determinant `u_i`, and factorization of 3-dimensional origin blowups into two codimension-two axis blowups.
2. **Binary axis-blowup trees and monomial leaf charts**: inductive tree `AxisBlowupTree d`, leaf index type `AxisBlowupLeaf T` (with `DecidableEq`, `Fintype`, `Nonempty`, and tree-grafting `AxisBlowupTree.bind` / `AxisBlowupLeaf.bindEquiv`), composite `ℕ`-exponent matrix `leafMatrix` with `det = 1` over `ℤ`, positive row/column sums, formal Jacobian exponent `leafJacExp`, polynomial/monomial leaf maps with formal Jacobian determinant `∏ s, u s ^ leafJacExp T l s`, torus injectivity over domains, closed unit polydisk covering over normed fields, and nonnegative integer cone subdivision.

**Main declarations**

- `AlgebraicGeometry.axisBlowupPoly`, `AlgebraicGeometry.axisBlowupEnd`, `AlgebraicGeometry.axisBlowupMap`, `AlgebraicGeometry.det_jacobiMatrixAt_axisBlowupPoly`, `AlgebraicGeometry.originBlowupEnd_fin3_eq_axisBlowupEnd_comp`.
- `AlgebraicGeometry.AxisBlowupTree`, `AlgebraicGeometry.AxisBlowupLeaf`, `AlgebraicGeometry.AxisBlowupTree.bind`, `AlgebraicGeometry.AxisBlowupLeaf.bindEquiv`.
- `AlgebraicGeometry.axisStepMatrix`, `AlgebraicGeometry.leafMatrix`, `AlgebraicGeometry.leafJacExp`, `AlgebraicGeometry.leafChartPoly`, `AlgebraicGeometry.leafChartEnd`, `AlgebraicGeometry.leafChartMap`.
- `AlgebraicGeometry.det_leafMatrix_int`, `AlgebraicGeometry.det_jacobiMatrixAt_leafChartPoly`, `AlgebraicGeometry.forall_leafChartMap_ne_zero_iff`, `AlgebraicGeometry.injOn_leafChartMap_torus`, `AlgebraicGeometry.leafChartMap_mem_polydisk`, `AlgebraicGeometry.exists_leaf_mem_polydisk_leafChartMap_eq`, `AlgebraicGeometry.exists_leaf_cone_combination`, `AlgebraicGeometry.exists_nontrivial_axisBlowupTree_witness`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.AxisBlowup` (DuVal.AxisBlowup). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.AxisBlowup` (DuVal.AxisBlowup). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.AxisBlowup` (DuVal.AxisBlowup). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.AxisBlowup` (DuVal.AxisBlowup). (8 declarations; Artin 1966; Reid 1987; Hartshorne 1977)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### ADE Du Val Surface Equations, Coxeter Numbers, and Quasi-Homogeneity

`PaperLib.AlgebraicGeometry.DuVal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/Basic.lean) · 70 public theorems · 5 definitions · 703 lines

Algebraic and combinatorial foundations of ADE Du Val surface singularities directly on `TauCeti.AffineDynkinType` and `TauCeti.DynkinType`:

1. **Finite Dynkin embedding and Coxeter numbers (`TauCeti.AffineDynkinType`)**: the canonical embedding `toDynkinType : AffineDynkinType → DynkinType`, the Coxeter number `coxeterNumber`, and `sum_marks_eq_coxeterNumber` ($\sum_v \delta_v = h(\Gamma)$).
2. **Canonical Du Val hypersurface polynomials (`AlgebraicGeometry`)**: `duValPoly R t`, exact evaluations and partial derivatives, and `eval_duValPoly_and_pderiv_eq_zero_iff` showing the origin is the unique singular point over any characteristic-zero integral domain.
3. **Weighted homogeneity and Coxeter ratios**: `duValWeights`, `duValWeightedDeg`, `isWeightedHomogeneous_duValPoly`, `duValWeights_surfaceRatio_eq` ($1 + 1/h$), and `duValWeights_planeCurveLct_eq` ($1/2 + 1/h$).
4. **Real vs complex zero-locus dichotomy**: `eval_duValPoly_A_eq_zero_iff_zero_of_odd`, `exists_ne_zero_eval_duValPoly_A_of_even`, and `exists_ne_zero_eval_duValPoly_complex`.

**Main declarations**

- `TauCeti.AffineDynkinType.toDynkinType`, `TauCeti.AffineDynkinType.toDynkinType_injective`, `TauCeti.AffineDynkinType.valid_toDynkinType_iff`, `TauCeti.AffineDynkinType.isSimplyLaced_toDynkinType`, `TauCeti.AffineDynkinType.rank_toDynkinType_add_one`, `TauCeti.AffineDynkinType.exists_toDynkinType_eq_iff_isSimplyLaced`, `TauCeti.AffineDynkinType.coxeterNumber`, `TauCeti.AffineDynkinType.coxeterNumber_pos`, `TauCeti.AffineDynkinType.two_le_coxeterNumber`, `TauCeti.AffineDynkinType.sum_marks_eq_coxeterNumber`.
- `AlgebraicGeometry.duValPoly`, `AlgebraicGeometry.eval_zero_duValPoly`, `AlgebraicGeometry.eval_zero_pderiv_duValPoly`, `AlgebraicGeometry.eval_duValPoly_and_pderiv_eq_zero_iff`.
- `AlgebraicGeometry.duValWeights`, `AlgebraicGeometry.duValWeightedDeg`, `AlgebraicGeometry.duValWeightedDeg_pos`, `AlgebraicGeometry.duValWeights_pos`, `AlgebraicGeometry.isWeightedHomogeneous_duValPoly`, `AlgebraicGeometry.duValWeights_surfaceRatio_eq`, `AlgebraicGeometry.duValWeights_planeCurveLct_eq`, `AlgebraicGeometry.one_lt_duValWeights_surfaceRatio`, `AlgebraicGeometry.duValWeights_planeCurveLct_le_one`, `AlgebraicGeometry.duValWeights_planeCurveLct_lt_one`.
- `AlgebraicGeometry.eval_duValPoly_A_eq_zero_iff_zero_of_odd`, `AlgebraicGeometry.exists_ne_zero_eval_duValPoly_A_of_even`, `AlgebraicGeometry.exists_ne_zero_eval_duValPoly_complex`, `AlgebraicGeometry.exists_nontrivial_duVal_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.Basic` (DuVal.Basic). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.Basic` (DuVal.Basic). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.Basic` (DuVal.Basic). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.Basic` (DuVal.Basic). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.Basic` (DuVal.Basic). (10 declarations; Artin 1966; Reid 1987; Hartshorne 1977)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Polynomial Singularities and Affine Origin Blowup Charts

`PaperLib.AlgebraicGeometry.DuVal.BlowupChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/BlowupChart.lean) · 51 public theorems · 7 definitions · 607 lines

This module develops two reusable building blocks for singularity resolution in affine space:

1. The Jacobian singularity predicate `MvPolynomial.IsSingularAt` over any commutative semiring, its single-row Jacobian characterization over fields, and its equivalence with vanishing or non-surjectivity of the analytic Fréchet derivative over nontrivially normed fields.
2. Explicit polynomial coordinate families `AlgebraicGeometry.originBlowupPoly`, algebra endomorphisms `AlgebraicGeometry.originBlowupEnd`, point maps `AlgebraicGeometry.originBlowupMap`, and their `m`-fold iterated counterparts on `𝔸^{d+1}_R`, linked directly to the scheme-theoretic origin blowup charts `AlgebraicGeometry.originBlowupChartι`, together with their exact Jacobian determinants `u i ^ d` and `u i ^ (m * d)` and the general polynomial Jacobian chain rule via dual numbers.

**Main declarations**

- `MvPolynomial.IsSingularAt`, `MvPolynomial.isSingularAt_iff`, `MvPolynomial.isSingularAt_of_dvd_sq`, `MvPolynomial.isSingularAt_mul_of_eval_zero`, `MvPolynomial.isSingularAt_iff_not_mulVec_surjective`, `MvPolynomial.isSingularAt_iff_fderiv_eq_zero`, `MvPolynomial.not_isSingularAt_of_eval_zero_iff_surjective_fderiv`, `MvPolynomial.isSingularAt_fin3_iff`: algebraic and analytic singularity criteria.
- `AlgebraicGeometry.originBlowupPoly`, `AlgebraicGeometry.originBlowupEnd`, `AlgebraicGeometry.originBlowupMap`, `AlgebraicGeometry.originBlowupChartι_toAffineSpace_eq_originBlowupEnd`, `AlgebraicGeometry.jacobiMatrixAt_originBlowupPoly_apply`, `AlgebraicGeometry.det_jacobiMatrixAt_originBlowupPoly`, `AlgebraicGeometry.fderiv_originBlowupMap_eq_jacobiMatrixAt`: single-step affine origin blowup charts and exact Jacobian determinant `u i ^ d`.
- `AlgebraicGeometry.iteratedOriginBlowupPoly`, `AlgebraicGeometry.iteratedOriginBlowupEnd`, `AlgebraicGeometry.iteratedOriginBlowupMap`, `AlgebraicGeometry.iteratedOriginBlowupEnd_add`, `AlgebraicGeometry.iteratedOriginBlowupMap_add`, `AlgebraicGeometry.det_jacobiMatrixAt_iteratedOriginBlowupPoly`, `AlgebraicGeometry.det_jacobiMatrixAt_originBlowupPoly_fin3`, `AlgebraicGeometry.det_jacobiMatrixAt_iteratedOriginBlowupPoly_fin3`: iterated blowup charts and three-dimensional specializations.
- `AlgebraicGeometry.jacobiMatrixAt_aeval_comp`, `AlgebraicGeometry.det_jacobiMatrixAt_aeval_comp`: polynomial Jacobian chain rule.
- `AlgebraicGeometry.exists_nontrivial_blowupChart_witnesses`: non-vacuity witnesses over `ℤ`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.BlowupChart` (DuVal.BlowupChart). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.BlowupChart` (DuVal.BlowupChart). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.BlowupChart` (DuVal.BlowupChart). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.BlowupChart` (DuVal.BlowupChart). (6 declarations; Artin 1966; Reid 1987; Hartshorne 1977)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### ADE Cartan Matrix Inverses, Minuscule Pullback Weights, and Non-Contractible `(-2)`-Graphs

`PaperLib.AlgebraicGeometry.DuVal.CartanInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/CartanInverse.lean) · 71 public theorems · 15 definitions · 1,380 lines

Flags: 1 formalization caveat

Reusable combinatorial and linear-algebraic foundations for Du Val surface singularities and `(-2)`-curve configurations:

1. **Finite simply-laced ADE Cartan matrices and exact rational inverses**: explicit `Matrix.of` presentations `cartanMatrixA`, `cartanMatrixD`, `cartanMatrixE6`, `cartanMatrixE7`, `cartanMatrixE8` with exact rational inverses `invCartanA`, `invCartanD`, `invCartanE6`, `invCartanE7`, `invCartanE8` (two-sided inverses, symmetry, strict positivity, and global negative definiteness of `-C` over `ℚ`).
2. **Du Val minimal resolution pullback coefficients and sharp bounds**: integrality and sharp bounds for cleared-denominator inverse Cartan columns across types $A_n$, $D_n$, $E_6$, $E_7$, $E_8$, together with sharpness counterexamples at $A_3, A_4, D_5$ and the $E_8$ fundamental cycle.
3. **Non-negative-definite `(-2)`-graph nef-weight theorem**: every symmetric integer matrix `M` with diagonal `-2` and nonnegative off-diagonal entries failing negative definiteness over `ℚ` admits a nonzero integral nef weight `γ : Fin r → ℕ` bounded by `6`.

**Main declarations**

- `AlgebraicGeometry.cartanMatrixA`, `AlgebraicGeometry.invCartanA`, `AlgebraicGeometry.cartanMatrixA_mul_invCartanA`, `AlgebraicGeometry.isNegDefOn_neg_cartanMatrixA`.
- `AlgebraicGeometry.cartanMatrixD`, `AlgebraicGeometry.invCartanD`, `AlgebraicGeometry.cartanMatrixD_mul_invCartanD`, `AlgebraicGeometry.isNegDefOn_neg_cartanMatrixD`.
- `AlgebraicGeometry.cartanMatrixE6`, `AlgebraicGeometry.cartanMatrixE7`, `AlgebraicGeometry.cartanMatrixE8`, `AlgebraicGeometry.invCartanE6`, `AlgebraicGeometry.invCartanE7`, `AlgebraicGeometry.invCartanE8`, two-sided inverses, and negative-definiteness theorems.
- `AlgebraicGeometry.exists_nat_mul_invCartanA_le`, `AlgebraicGeometry.exists_nat_mul_invCartanA_le_of_endpoint`, `AlgebraicGeometry.invCartanA_three_sharp`, `AlgebraicGeometry.invCartanA_four_sharp`, `AlgebraicGeometry.exists_nat_four_mul_invCartanD_le_of_minuscule`, `AlgebraicGeometry.exists_nat_four_mul_invCartanD_le_of_tail_or_four`, `AlgebraicGeometry.invCartanD_five_sharp`, `AlgebraicGeometry.exists_nat_three_mul_invCartanE6_le_six`, `AlgebraicGeometry.exists_nat_two_mul_invCartanE7_le_six`, `AlgebraicGeometry.exists_pos_nat_invCartanE8`, `AlgebraicGeometry.fundamentalCycleE8`.
- `AlgebraicGeometry.exists_nef_weight_le_six_of_not_isNegDefOn`, `AlgebraicGeometry.exists_nontrivial_cartanInverse_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.CartanInverse` (DuVal.CartanInverse). (15 declarations; Artin 1966; Reid 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.CartanInverse` (DuVal.CartanInverse). (15 declarations; Artin 1966; Reid 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.CartanInverse` (DuVal.CartanInverse). (15 declarations; Artin 1966; Reid 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.CartanInverse` (DuVal.CartanInverse). (15 declarations; Artin 1966; Reid 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.CartanInverse` (DuVal.CartanInverse). (11 declarations; Artin 1966; Reid 1987)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*


### Du Val Curve Quotients and Prime-Power Defect Bounds

`PaperLib.AlgebraicGeometry.DuVal.CurveQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/CurveQuotient.lean) · 31 public theorems · 2 definitions · 504 lines

Local group-theoretic invariants of surface Du Val singularities along singular curves of threefolds and the Chen--Jiang prime-power defect inequality:

1. **Local fundamental and divisor class group orders (`TauCeti.AffineDynkinType`)**: `localFundGroupOrder` ($g_C$, the order of the local fundamental group / binary polyhedral group $G_\Gamma \subset \mathrm{SL}_2(\mathbb{C})$) and `localClassGroupOrder` ($j_C$, the order of the local Weil divisor class group $\mathrm{Cl}(S_\Gamma) \cong G_\Gamma^{\mathrm{ab}}$), with divisibility $j_C \mid g_C$, node bound $j_C \le e_C$, and the sharp defect inequality $j_C - 1 / j_C \le e_C - 1 / g_C$ (with equality if and only if $\Gamma = A_n$).
2. **Chen--Jiang prime-power defect inequality (`AlgebraicGeometry`)**: monotonicity and superadditivity of $n \mapsto n - 1 / n$ on positive integers, finite-product superadditivity, and the prime-power factorization bound $\sum_{p \mid J} (p^{v_p(J)} - p^{-v_p(J)}) \le \sum_c (j_c - 1 / j_c)$ whenever every prime-power factor of $J$ divides some $j_c$ (in particular whenever $J \mid \mathrm{lcm}_c\, j_c$).

**Main declarations**

- `TauCeti.AffineDynkinType.localFundGroupOrder`, `TauCeti.AffineDynkinType.two_le_localFundGroupOrder`, `TauCeti.AffineDynkinType.localFundGroupOrder_pos`.
- `TauCeti.AffineDynkinType.localClassGroupOrder`, `TauCeti.AffineDynkinType.localClassGroupOrder_pos`, `TauCeti.AffineDynkinType.localClassGroupOrder_dvd_localFundGroupOrder`, `TauCeti.AffineDynkinType.localClassGroupOrder_le_localFundGroupOrder`, `TauCeti.AffineDynkinType.localClassGroupOrder_le_nodes`.
- `TauCeti.AffineDynkinType.localClassGroupOrder_sub_inv_le_nodes_sub_inv_fundGroupOrder`, `TauCeti.AffineDynkinType.localClassGroupOrder_sub_inv_lt_nodes_sub_inv_fundGroupOrder`, `TauCeti.AffineDynkinType.localClassGroupOrder_sub_inv_eq_nodes_sub_inv_fundGroupOrder_iff`.
- `AlgebraicGeometry.sub_inv_nonneg`, `AlgebraicGeometry.sub_inv_strictMono`, `AlgebraicGeometry.sub_inv_mono`, `AlgebraicGeometry.sub_inv_add_sub_inv_lt_mul`, `AlgebraicGeometry.sub_inv_add_sub_inv_le_mul`, `AlgebraicGeometry.sub_inv_add_sub_inv_lt_mul_iff`, `AlgebraicGeometry.sum_sub_inv_le_prod_sub_inv`, `AlgebraicGeometry.sum_primeFactors_pow_sub_inv_le_sum`, `AlgebraicGeometry.sum_primeFactors_pow_sub_inv_le_sum_of_dvd_lcm`, `AlgebraicGeometry.exists_nontrivial_duVal_curveQuotient_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.CurveQuotient` (DuVal.CurveQuotient). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.CurveQuotient` (DuVal.CurveQuotient). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.CurveQuotient` (DuVal.CurveQuotient). (1 declaration; Artin 1966; Reid 1987; Hartshorne 1977)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Local Orbifold Riemann–Roch and Blache Euler Identities for Cyclic Du Val Singularities

`PaperLib.AlgebraicGeometry.DuVal.LocalRiemannRoch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/LocalRiemannRoch.lean) · 65 public theorems · 6 definitions · 705 lines

Flags: 1 formalization caveat

Algebraic and cyclotomic theory of local Kawasaki–Blache orbifold Riemann–Roch corrections at cyclic quotient Du Val surface singularities $A_{N-1} \cong \mathbb{C}^2 / \mu_N$ ($N \ge 1$, weights $(1, -1)$), together with Blache's orbifold Euler identities, single-step blow-up transitions, and orbifold Riemann–Roch inequalities:

1. **Cyclic Du Val local Riemann–Roch correction (`duValLocalRR`)**: closed rational formula $\mu_N(m) = \frac{N^2 - 1}{12 N} - \frac{r(N - r)}{2 N}$ ($r = m \bmod N$), periodicity, evenness, uniqueness of the maximum at $m \equiv 0 \pmod{N}$, strict monotonicity of $\mu_N(0)$ for $N \ge 1$, square completion for the global minimum $-\frac{N^2 + 2}{24 N}$, and small-order evaluations.
2. **Cyclotomic Dedekind–Kawasaki identity (`duValLocalRR_eq_sum_roots`)**: over any characteristic-zero field $K$ and primitive $N$-th root of unity $\zeta \in K$ ($N \ge 1$), $\mu_N(m) = \frac{1}{N} \sum_{k=1}^{N-1} \frac{\zeta^{m k}}{(1 - \zeta^k)(1 - \zeta^{N - k})}$, with $\zeta^{-k}$ and complex $\exp(2 \pi i / N)$ specializations.
3. **Blache orbifold Euler and Riemann–Roch bounds (`duValEulerDrop`, `duValMinResEulerDrop`, `duValTopEuler`, `duValOrbEuler`, `duValOrbRR`)**: $12 \, \mu_{n+1}(0) = n + \frac{n}{n+1}$, multiset Euler characteristics, single-step blow-up jumps ($A_1$, $A_2$, $A_n \to A_{n-2}$), and sharp upper/lower bounds on orbifold Riemann–Roch sums ($K_X = 0$, $\chi(\mathcal{O}_X) = 2$).

**Main declarations**

- `AlgebraicGeometry.duValLocalRR`, `AlgebraicGeometry.duValLocalRR_zero_eq`, `AlgebraicGeometry.duValLocalRR_le_zero`, `AlgebraicGeometry.duValLocalRR_eq_zero_iff`, `AlgebraicGeometry.duValLocalRR_zero_pos`, `AlgebraicGeometry.duValLocalRR_zero_strictMono`, `AlgebraicGeometry.neg_sq_add_two_div_le_duValLocalRR`, `AlgebraicGeometry.duValLocalRR_eq_sum_roots`, `AlgebraicGeometry.duValLocalRR_eq_sum_roots_zpow`, `AlgebraicGeometry.duValLocalRR_eq_sum_complex_exp`.
- `AlgebraicGeometry.duValEulerDrop`, `AlgebraicGeometry.duValMinResEulerDrop`, `AlgebraicGeometry.twelve_mul_duValLocalRR_zero_eq`, `AlgebraicGeometry.duValTopEuler`, `AlgebraicGeometry.duValOrbEuler`, `AlgebraicGeometry.duValOrbEuler_eq_sub_twelve_localRR`, `AlgebraicGeometry.duValTopEuler_resolve_A1`, `AlgebraicGeometry.duValOrbEuler_resolve_A1`, `AlgebraicGeometry.duValTopEuler_resolve_A2`, `AlgebraicGeometry.duValOrbEuler_resolve_A2`, `AlgebraicGeometry.duValTopEuler_blowup_step`, `AlgebraicGeometry.duValOrbEuler_blowup_step`, `AlgebraicGeometry.duValOrbRR`, `AlgebraicGeometry.duValOrbRR_eq_of_duValOrbEuler`, `AlgebraicGeometry.duValOrbRR_le_trivial`, `AlgebraicGeometry.le_duValOrbRR`, `AlgebraicGeometry.exists_nontrivial_duValLocalRR_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.LocalRiemannRoch` (DuVal.LocalRiemannRoch). (15 declarations; Kawasaki 1979; Blache 1996; Reid 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.LocalRiemannRoch` (DuVal.LocalRiemannRoch). (15 declarations; Kawasaki 1979; Blache 1996; Reid 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.LocalRiemannRoch` (DuVal.LocalRiemannRoch). (15 declarations; Kawasaki 1979; Blache 1996; Reid 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.LocalRiemannRoch` (DuVal.LocalRiemannRoch). (15 declarations; Kawasaki 1979; Blache 1996; Reid 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.LocalRiemannRoch` (DuVal.LocalRiemannRoch). (5 declarations; Kawasaki 1979; Blache 1996; Reid 1987)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Blache 1996](https://doi.org/10.1007/bf02621857), *Chern classes and Hirzebruch-Riemann-Roch theorem for coherent sheaves on complex-projective orbifolds with isolated singularities*; [Kawasaki 1979](https://doi.org/10.18910/8716), *The Riemann-Roch theorem for complex V-manifolds*


### Iterated Partial Crepant Resolutions and Mumford Pullbacks of Type-`A` Du Val Chains

`PaperLib.AlgebraicGeometry.DuVal.PartialResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/PartialResolution.lean) · 78 public theorems · 8 definitions · 767 lines

Flags: 1 formalization caveat

On the minimal resolution of a type-$A_N$ Du Val surface singularity ($N \ge 1$), the exceptional locus is a chain $E_0, \dots, E_{N-1}$ of smooth rational `(-2)`-curves with intersection matrix $-C_{A_N}$. Iteratively blowing up the singular origin $s$ times ($2 s \le N + 1$) extracts the outer pairs $(E_j, E_{N-1-j})$ for $0 \le j < s$ (collapsing to $E_j$ when $2 j + 1 = N$) while leaving a central residual $A_{N - 2s}$ chain uncontracted when $2 s < N$:

1. **Minimal-resolution intersection form** (`duValAInterForm`, `duValAInterBasis`, `duValAInterFormBilin`): symmetric `ℚ`-bilinear pairing, neighbor formula, negative definiteness.
2. **Single-step Mumford pullbacks** (`duValStepL`, `duValStepL'`): integral vectors in `Fin N → ℤ` ($2 j < N$, $n_j = N - 2 j$), interior vanishing, boundary pairings, step orthogonality.
3. **Single-step orbifold blowup curves** (`duValBlowupCurve`, `duValBlowupCurve'`): rational pullbacks $C_0, C'_0$ ($n \ge 2$) with $C_0^2 = (C'_0)^2 = -n / (n - 1)$ and $C_0 \cdot C'_0 = 1 / (n - 1)$.
4. **Multi-step Cartier combinations** (`duValMultiStepDivisor`): diagonalized quadratic form, strict-transform pairings, strict-ampleness `iff` criterion, `(1, 3)` counterexample, witnesses.

**Main declarations**

- `AlgebraicGeometry.duValAInterForm`, `AlgebraicGeometry.duValAInterBasis`, `AlgebraicGeometry.duValAInterFormBilin`, `AlgebraicGeometry.duValAInterForm_self_lt_zero`
- `AlgebraicGeometry.duValStepL'`, `AlgebraicGeometry.duValStepL`, `AlgebraicGeometry.duValAInterForm_duValStepL_self`, `AlgebraicGeometry.duValAInterForm_duValStepL_of_lt`
- `AlgebraicGeometry.duValBlowupCurve`, `AlgebraicGeometry.duValBlowupCurve'`, `AlgebraicGeometry.duValAInterForm_duValBlowupCurve_self`
- `AlgebraicGeometry.duValMultiStepDivisor`, `AlgebraicGeometry.duValAInterForm_duValMultiStepDivisor_self`, `AlgebraicGeometry.duValMultiStepDivisor_strictAmple_iff`, `AlgebraicGeometry.exists_nontrivial_duValPartialResolution_witnesses`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.PartialResolution` (DuVal.PartialResolution). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.PartialResolution` (DuVal.PartialResolution). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.PartialResolution` (DuVal.PartialResolution). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.PartialResolution` (DuVal.PartialResolution). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.PartialResolution` (DuVal.PartialResolution). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.PartialResolution` (DuVal.PartialResolution). (3 declarations; Artin 1966; Reid 1987; Hartshorne 1977)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Embedded Monomial Log Resolutions of Trinomials and ADE Du Val Surfaces

`PaperLib.AlgebraicGeometry.DuVal.TrinomialResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/TrinomialResolution.lean) · 55 public theorems · 19 definitions · 1,068 lines

Constructs explicit embedded simple-normal-crossings monomial log resolutions for all Newton-nondegenerate trinomials `X^{m₁} + X^{m₂} + X^{m₃}` via binary coordinate-axis blowup trees (`PaperLib.AlgebraicGeometry.DuVal.AxisBlowup`), specialized to all valid ADE Du Val surfaces:

1. **Newton-nondegenerate trinomials**: `twoTermBlowupTree` and `trinomialResolutionTree` factor `leafChartEnd R ... (trinomialPoly R m₁ m₂ m₃)` on every leaf into `(∏ s, X s ^ trinomialLeafMult) * (1 + X^{α_ℓ} + X^{β_ℓ})` with `α_ℓ, β_ℓ` linearly independent over `ℚ`, smooth strict transform transverse to all coordinate hyperplanes in characteristic `0`, cone lower bound `(∑ w_r) / D ≤ (h_ℓ(s) + 1) / N_ℓ(s)` (plus sharpness counterexample), attainment on a central-fiber ray, and complex vs real central-fiber zero-locus dichotomy.
2. **ADE Du Val specialization**: `duValResolutionTree`, `duValLeafMult`, `duValStrictTransform`, and `duValExceptionalMin = 1 + 1 / t.coxeterNumber > 1`, with complex central-fiber zeros for all valid `t`, global positivity `≥ 1` over `ℝ` for odd `A_n`, and real zeros otherwise.

**Main declarations**

- `AlgebraicGeometry.trinomialPoly`, `AlgebraicGeometry.twoTermBlowupTree`, `AlgebraicGeometry.trinomialResolutionTree`, `AlgebraicGeometry.trinomialLeafMult`, `AlgebraicGeometry.trinomialLeafAlpha`, `AlgebraicGeometry.trinomialLeafBeta`, `AlgebraicGeometry.trinomialStrictTransform`, `AlgebraicGeometry.leafChartEnd_trinomialPoly`, `AlgebraicGeometry.linearIndependent_trinomialLeafAlpha_trinomialLeafBeta`, `AlgebraicGeometry.exists_ne_zero_eval_pderiv_trinomialStrictTransform`, `AlgebraicGeometry.div_le_zetaPoleIndex_trinomialLeaf`, `AlgebraicGeometry.exists_lt_zetaPoleIndex_trinomial_sharpness`, `AlgebraicGeometry.exists_trinomialLeaf_zetaPoleIndex_eq`, `AlgebraicGeometry.exists_leaf_eval_trinomialStrictTransform_complex_eq_zero`, `AlgebraicGeometry.one_le_eval_trinomialStrictTransform_real_of_even`, `AlgebraicGeometry.exists_leaf_eval_trinomialStrictTransform_real_eq_zero_of_mod_two_ne`.
- `AlgebraicGeometry.duValExp1`, `AlgebraicGeometry.duValExp2`, `AlgebraicGeometry.duValExp3`, `AlgebraicGeometry.duValResolutionTree`, `AlgebraicGeometry.duValLeafMult`, `AlgebraicGeometry.duValStrictTransform`, `AlgebraicGeometry.leafChartEnd_duValPoly`, `AlgebraicGeometry.exists_ne_zero_eval_pderiv_duValStrictTransform`, `AlgebraicGeometry.duValExceptionalMin`, `AlgebraicGeometry.duValExceptionalMin_eq_one_add_inv_coxeterNumber`, `AlgebraicGeometry.one_lt_duValExceptionalMin`, `AlgebraicGeometry.exists_leaf_eval_duValStrictTransform_complex_eq_zero`, `AlgebraicGeometry.one_le_eval_duValStrictTransform_real_A_odd`, `AlgebraicGeometry.exists_leaf_eval_duValStrictTransform_real_eq_zero_of_not_A_odd`, `AlgebraicGeometry.exists_nontrivial_axisBlowup_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.TrinomialResolution` (DuVal.TrinomialResolution). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.TrinomialResolution` (DuVal.TrinomialResolution). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.TrinomialResolution` (DuVal.TrinomialResolution). (15 declarations; Artin 1966; Reid 1987; Hartshorne 1977)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.TrinomialResolution` (DuVal.TrinomialResolution). (10 declarations; Artin 1966; Reid 1987; Hartshorne 1977)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Local Zeta Pole Indices and Normal-Crossings Monomial Factorizations

`PaperLib.AlgebraicGeometry.DuVal.ZetaPoleIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DuVal/ZetaPoleIndex.lean) · 39 public theorems · 6 definitions · 652 lines

Flags: 1 formalization caveat

This module develops the order-theoretic, analytic, and algebraic foundations for monomial local zeta pole indices associated with normal-crossings resolutions of singularities:

- the monomial zeta pole index `zetaPoleIndex h k = (h + 1) / k` over division semirings and linearly ordered fields, together with its ordered-field inequalities, strict shift `1 / k` over the unshifted ratio `h / k`, monotonicity, and log-discrepancy equivalence;
- the exact analytic convergence-divergence threshold of the one-dimensional local zeta integral `∫ u in (0 : ℝ)..1, u ^ (h - k * s)` at `s = zetaPoleIndex h k`, its explicit closed form `1 / (h + 1 - k * s)` below the pole, and its evaluation to `1` at the unshifted ratio `h / k`;
- nonempty finite-set coordinate minima (`finsetZetaPoleMin`) and genuine two-level atlas minima (`twoLevelZetaPoleMin`) built on `Finset.inf'` without `sInf ∅` totalized defaults;
- the polynomial chartwise normal-crossings monomial factorization predicate `IsNormalCrossingsFactorization`, linking the strict-transform polynomial factor and the formal Jacobian determinant directly to the chart map `G`, together with subset monotonicity, uniqueness of pullback and Jacobian exponents on integral domains, and vanishing-coordinate extraction;
- private and `example` non-vacuity and multiplicity-sharpness checks.

**Main declarations**

- `PaperLib.AlgebraicGeometry.zetaPoleIndex`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_def`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_zero_left`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_pos`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_le_iff`, `PaperLib.AlgebraicGeometry.le_zetaPoleIndex_iff`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_lt_iff`, `PaperLib.AlgebraicGeometry.lt_zetaPoleIndex_iff`, `PaperLib.AlgebraicGeometry.div_lt_zetaPoleIndex`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_sub_div`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_ne_div`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_mono_left`, `PaperLib.AlgebraicGeometry.zetaPoleIndex_anti_right`, `PaperLib.AlgebraicGeometry.nonneg_sub_mul_iff_le_zetaPoleIndex`: monomial zeta pole index API.
- `PaperLib.AlgebraicGeometry.intervalIntegrable_rpow_zeta_of_lt`, `PaperLib.AlgebraicGeometry.integral_rpow_zeta_eq`, `PaperLib.AlgebraicGeometry.not_intervalIntegrable_rpow_zeta_of_ge`, `PaperLib.AlgebraicGeometry.intervalIntegrable_rpow_zeta_iff`, `PaperLib.AlgebraicGeometry.intervalIntegrable_rpow_zeta_at_unshifted_ratio`, `PaperLib.AlgebraicGeometry.integral_rpow_zeta_at_unshifted_ratio`: exact analytic convergence threshold and explicit evaluation of the one-dimensional local zeta integral over `ℝ`.
- `PaperLib.AlgebraicGeometry.finsetZetaPoleMin`, `PaperLib.AlgebraicGeometry.twoLevelZetaPoleMin`: nonempty finite coordinate and two-level atlas minima with attainment, order, positivity, singleton, and pair APIs.
- `PaperLib.AlgebraicGeometry.IsNormalCrossingsFactorization`, `PaperLib.AlgebraicGeometry.isNormalCrossingsFactorization_iff`, `PaperLib.AlgebraicGeometry.IsNormalCrossingsFactorization.mono`, `PaperLib.AlgebraicGeometry.IsNormalCrossingsFactorization.exists_coord_eq_zero_of_eval_eq_zero`, `PaperLib.AlgebraicGeometry.IsNormalCrossingsFactorization.eq_pullback_exp`, `PaperLib.AlgebraicGeometry.IsNormalCrossingsFactorization.eq_jac_exp`: normal-crossings monomial factorization predicate, vanishing extraction, and multiplicity uniqueness.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.ZetaPoleIndex` (DuVal.ZetaPoleIndex). (15 declarations; Denef 1991; Veys 1993)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.ZetaPoleIndex` (DuVal.ZetaPoleIndex). (15 declarations; Denef 1991; Veys 1993)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.DuVal.ZetaPoleIndex` (DuVal.ZetaPoleIndex). (9 declarations; Denef 1991; Veys 1993)

**Sources**: [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Denef 1991](https://openalex.org/W2523967667), *Report on Igusa's local zeta function*; [Denef 1987](https://doi.org/10.2307/2374583), *On the Degree of Igusa's Local Zeta Function*; [Veys 1993](https://doi.org/10.24033/bsmf.2219), *Poles of Igusa's local zeta function and monodromy*


