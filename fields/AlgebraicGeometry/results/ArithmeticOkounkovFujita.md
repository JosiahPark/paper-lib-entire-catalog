# Arithmetic Okounkov Fujita

Area `PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita` of DeepMind's PaperLib: 8 modules, 248 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChenOkounkovFujita` | 24 | Unified Chen–Okounkov–Fujita Theorems and Toric Product Surface Witness `ℙ¹_ℤ × ℙ¹_ℤ` |
| `ConcaveTransform` | 62 | Real Scalar Extensions, Small Sections, and the Boucksom–Chen Concave Transform |
| `FlagValuationFiltration` | 73 | Norm-Filtered Graded Algebras, Flag Valuations, and Okounkov Body Slices |
| `FujitaBrunnMinkowski` | 43 | Arithmetic Brunn–Minkowski Inequality and Arithmetic Fujita Approximation |
| `LatticeVolumeLimit` | 15 | Successive Minima, Harder–Narasimhan Slopes, and the Arithmetic Volume Limit |
| `MinkowskiSandwich` | 15 | Minkowski Successive-Minima Sandwich for Norm-Filtered Graded Algebras |
| `OkounkovLatticeAsymptotics` | 1 | Polyhedral Level Approximation for Graded Valuation Semigroups |
| `ToricProjectiveLine` | 15 | Witness 1: Torically Metrized `𝒪(d)` on `ℙ¹_ℤ` |

### Unified Chen–Okounkov–Fujita Theorems and Toric Product Surface Witness `ℙ¹_ℤ × ℙ¹_ℤ`

`PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita.ChenOkounkovFujita` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticOkounkovFujita/ChenOkounkovFujita.lean) · 24 public theorems · 9 definitions · 1,278 lines

This module completes the Chen–Okounkov–Yuan–Fujita suite (under standard Lean axioms):

- **Arithmetic bigness criterion and unified theorem bundles**: characterization of positivity of `arakelovVol` and `normalizedArakelovVol` via nonemptiness of `posHypo` (and interior slices), monotonicity of `arakelovVol` under `ProductCompatible`, and unified theorem packages `chen_okounkov_volume_asymptotics`, `chen_arithmetic_brunn_minkowski`, and `chen_arithmetic_fujita_approximation`.
- **Witness 2 — Toric product surface `ℙ¹_ℤ × ℙ¹_ℤ` (`toricProdProjLineBundle`)**: a rank-`2` norm-filtered graded algebra on `MvPolynomial (Fin 2) ℚ` parameterized by `(a, b : ℕ)` and weights `(c, α, β : ℝ)`, with rectangular Okounkov body `[0, a] × [0, b]`, affine concave transform `c + α * x₀ + β * x₁`, closed-form volume `6 * a * b * (c + α * (a / 2) + β * (b / 2))`, product compatibility, and a strict arithmetic Brunn–Minkowski witness `(30^{1/3} + 42^{1/3} < 324^{1/3})`.
- **Non-vacuity joint-hypothesis witnesses**: concrete instantiations of all unified theorems on `toricProjLineBundle 2` and `(toricProdProjLineBundle 2 1 1 1 1,` `toricProdProjLineBundle 1 2 2 1 1, toricProdProjLineBundle 3 3 3 1 1)`.

**Main declarations**

- `NormFilteredGradedAlgebra.arakelovVol_pos_iff_posHypo_nonempty`, `NormFilteredGradedAlgebra.arakelovVol_le_of_productCompatible`: arithmetic bigness criterion and volume monotonicity.
- `chen_okounkov_volume_asymptotics`, `chen_arithmetic_brunn_minkowski`, `chen_arithmetic_fujita_approximation`: unified Chen–Okounkov–Yuan–Fujita theorems.
- `toricProdProjLineBundle`, `arakelovVol_toricProdProjLineBundle`, `strict_brunn_minkowski_toricProdProjLine`: toric product surface witness `ℙ¹_ℤ × ℙ¹_ℤ`.
- `witness_chen_okounkov_fujita_toricProjLine`, `witness_chen_brunn_minkowski_toricProdProjLine`: joint-hypothesis non-vacuity witnesses.

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Boucksom & Chen 2011](https://arxiv.org/abs/0911.2923), *Okounkov bodies of filtered linear series*; [Chen 2010](https://arxiv.org/abs/0810.5479), *Arithmetic Fujita approximation*; [Yuan 2009](https://arxiv.org/abs/0811.0226), *On volumes of arithmetic line bundles*


### Real Scalar Extensions, Small Sections, and the Boucksom–Chen Concave Transform

`PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita.ConcaveTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticOkounkovFujita/ConcaveTransform.lean) · 62 public theorems · 12 definitions · 1,205 lines

Building on `FlagValuationFiltration`, this module develops the lattice-geometric and convex-analytic foundations of the Boucksom–Chen formula for a `NormFilteredGradedAlgebra K A`:

- **Integral lattice & real scalar extension**: Using finite generation and torsion-freeness of `L.integralSections m` over `ℤ`, we construct a `ℤ`-basis `L.integralBasis m` of rank `[K : ℚ] * finrank K (L.series m)` and an `ℝ`-linear equivalence `L.realExtensionEquiv m : (ℝ ⊗[ℤ] L.series m) ≃ₗ[ℝ] EuclideanSpace ℝ (Fin N)` mapping `1 ⊗ₜ L.integralSections m` onto `ℤ^N`. Norm equivalence on `EuclideanSpace ℝ (Fin N)` yields finiteness of every threshold set `L.thresholdIntegral m lam`.
- **Small sections & arithmetic volume**: We define the small integral section set `L.smallIntegralSections m`, section count `L.arithSectionCount m`, arithmetic dimension `L.h0Hat m = Real.log (L.arithSectionCount m)` (and normalized `L.normalizedH0Hat m`), and the arithmetic volume `L.arakelovVol d`.
- **Boucksom–Chen concave transform**: Given an admissible flag valuation `v`, we define the concave transform `L.concaveTransform v : (Fin d → ℝ) → EReal` and its real-valued part `L.concaveTransformReal v`, prove concavity and interior continuity on `L.okounkovBody v`, establish integrability of `max (L.concaveTransformReal v x) 0`, and prove the layer-cake integral identity equating `∫ x in L.okounkovBody v, max (L.concaveTransformReal v x) 0` with `∫ t in Set.Ioi 0, volume.real (L.okounkovSlice v t)` (and over `Set.Ioc 0 C` under linear boundedness).

**Main declarations**

- `NormFilteredGradedAlgebra.integralBasis`, `NormFilteredGradedAlgebra.realExtensionEquiv`, `NormFilteredGradedAlgebra.euclideanNorm`, `NormFilteredGradedAlgebra.finite_thresholdIntegral`: integral `ℤ`-basis, real scalar extension equivalence onto `EuclideanSpace`, norm equivalence, and finiteness of norm-thresholded integral sections.
- `NormFilteredGradedAlgebra.smallIntegralSections`, `NormFilteredGradedAlgebra.arithSectionCount`, `NormFilteredGradedAlgebra.h0Hat`, `NormFilteredGradedAlgebra.normalizedH0Hat`, `NormFilteredGradedAlgebra.arakelovVol`, `NormFilteredGradedAlgebra.normalizedArakelovVol`: arithmetic section counts and volume.
- `NormFilteredGradedAlgebra.concaveTransform`, `NormFilteredGradedAlgebra.concaveTransformReal`, `NormFilteredGradedAlgebra.concaveOn_concaveTransformReal_interior`, `NormFilteredGradedAlgebra.continuousOn_concaveTransformReal_interior`, `NormFilteredGradedAlgebra.integral_max_concaveTransformReal_zero_eq_integral_Ioc`: Boucksom–Chen concave transform and layer-cake volume formula.

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Boucksom & Chen 2011](https://arxiv.org/abs/0911.2923), *Okounkov bodies of filtered linear series*


### Norm-Filtered Graded Algebras, Flag Valuations, and Okounkov Body Slices

`PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita.FlagValuationFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticOkounkovFujita/FlagValuationFiltration.lean) · 73 public theorems · 21 definitions · 1,486 lines

This module develops the filtered-linear-series foundation of the Boucksom–Chen construction in Arakelov geometry over a number field `K` and a commutative `K`-algebra `A`:

**Main declarations**

- `AdmissibleFlagValuation`: rank-`d` `K`-algebra valuation with `Lex (Fin d → ℤ)` value group and one-dimensional leaves, with `comapAlgHom`, `ofPolynomialFlag`, and `ofRatFuncFlag`.
- `NormFilteredGradedAlgebra`: finite-dimensional graded `K`-linear series with multiplicative integral `𝓞 K`-sections `M_m` and submultiplicative archimedean seminorms.
- `NormFilteredGradedAlgebra.slice`, `NormFilteredGradedAlgebra.semigroupSlice`, `NormFilteredGradedAlgebra.okounkovSlice`: real log-norm `t`-slices `W_m^{(t)}`, valuation semigroup slices `Γ_t(L̄)`, and closed convex Okounkov body slices `Δ_t(L̄)`.
- `NormFilteredGradedAlgebra.smul_okounkovSlice_add_smul_okounkovSlice_subset`: submultiplicative slice convexity `(1 - θ) • Δ_{t₁} + θ • Δ_{t₂} ⊆ Δ_{(1 - θ) * t₁ + θ * t₂}`.
- `NormFilteredGradedAlgebra.tendsto_finrank_slice_div_pow_div_factorial`, `NormFilteredGradedAlgebra.tendsto_finrank_series_div_pow_div_factorial`: KLM volume asymptotics.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Lazarsfeld & Mustață 2009](https://arxiv.org/abs/0805.4559), *Convex bodies associated to linear series*; [Boucksom & Chen 2011](https://arxiv.org/abs/0911.2923), *Okounkov bodies of filtered linear series*; [Kaveh & Khovanskii 2012](https://arxiv.org/abs/0904.3350), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*


### Arithmetic Brunn–Minkowski Inequality and Arithmetic Fujita Approximation

`PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita.FujitaBrunnMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticOkounkovFujita/FujitaBrunnMinkowski.lean) · 43 public theorems · 6 definitions · 1,479 lines

Building on `LatticeVolumeLimit`, this module proves (under standard Lean axioms) the arithmetic Brunn–Minkowski inequality and arithmetic Fujita approximation theorem for a `NormFilteredGradedAlgebra K A`:

**Main declarations**

- `prodEuclideanEquiv`, `volume_preserving_prodEuclideanEquiv`: measure-preserving isomorphism `((Fin d → ℝ) × ℝ) ≃ₗ[ℝ] EuclideanSpace ℝ (Fin (d + 1))`.
- `NormFilteredGradedAlgebra.posHypo`, `NormFilteredGradedAlgebra.closedHypoInt`, `NormFilteredGradedAlgebra.volume_real_posHypo_eq_integral`: arithmetic hypographs and their volume formulas equal to `∫ x in L.okounkovBody v, max (L.concaveTransformReal v x) 0`, with `posHypo_nonempty_of_arakelovVol_pos`.
- `NormFilteredGradedAlgebra.ProductCompatible`, `NormFilteredGradedAlgebra.arakelovVol_rpow_add_le`, `NormFilteredGradedAlgebra.normalizedArakelovVol_rpow_add_le`, `NormFilteredGradedAlgebra.arakelovVol_rpow_add_le_of_nonempty_zeroSlice`: product compatibility, superadditivity of hypographs, and arithmetic Brunn–Minkowski inequalities.
- `NormFilteredGradedAlgebra.subalgebraGeneratedBy`, `NormFilteredGradedAlgebra.subalgebraGeneratedBy_arakelovVol_le`, `NormFilteredGradedAlgebra.exists_finitelyGenerated_subalgebra_arakelovVol_sub_lt`, `NormFilteredGradedAlgebra.exists_finitelyGenerated_subalgebra_normalizedArakelovVol_sub_lt`: finitely generated threshold-small subalgebras and arithmetic Fujita approximation.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Boucksom & Chen 2011](https://arxiv.org/abs/0911.2923), *Okounkov bodies of filtered linear series*; [Chen 2010](https://arxiv.org/abs/0810.5479), *Arithmetic Fujita approximation*; [Yuan 2009](https://arxiv.org/abs/0811.0226), *On volumes of arithmetic line bundles*


### Successive Minima, Harder–Narasimhan Slopes, and the Arithmetic Volume Limit

`PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita.LatticeVolumeLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticOkounkovFujita/LatticeVolumeLimit.lean) · 15 public theorems · 3 definitions · 1,280 lines

Building on `MinkowskiSandwich`, this module proves the number-field `[K : ℚ]`-basis slope comparison, Harder–Narasimhan compatibility, and the Boucksom–Chen–Yuan arithmetic volume convergence theorem for a `NormFilteredGradedAlgebra K A`:

- **Number-field `[K : ℚ]`-basis sandwich**: Using an integral `ℤ`-basis of `𝓞 K` with house constant `numberFieldHouse K ≥ 1`, we relate the minima counting function `L.minimaRank m t` and `[K : ℚ] * finrank K (L.slice t m)` up to an `O(1 / m)` threshold shift `Real.log (numberFieldHouse K) / m`.
- **Harder–Narasimhan compatibility**: We provide `HarderNarasimhanFiltration.filtrationAt` and `HarderNarasimhanFiltration.positiveDegree`, prove its layer-cake integral representation, and compare HN jump measures with `L.minimaRank`.
- **Boucksom–Chen–Yuan arithmetic volume convergence**: Via dominated convergence on `(0, C]`, `L.h0Hat m / (m ^ (d + 1) / (d + 1)!)` converges as `m → ∞` to `[K : ℚ] * (d + 1)! * ∫ x in Δ(L), max (G_{L̄}(x)) 0 = L.arakelovVol d`.

**Main declarations**

- `NormFilteredGradedAlgebra.numberFieldHouse`, `NormFilteredGradedAlgebra.minimaRank_le_finrank_slice`, `NormFilteredGradedAlgebra.finrank_slice_le_minimaRank`: `[K : ℚ]`-basis slope comparison.
- `Submodule.HarderNarasimhanFiltration.filtrationAt`, `Submodule.HarderNarasimhanFiltration.positiveDegree`, `Submodule.HarderNarasimhanFiltration.positiveDegree_eq_integral_Ioi`: Harder–Narasimhan threshold filtration and layer-cake positive degree.
- `NormFilteredGradedAlgebra.hn_minima_compatibility`: HN slope vs. successive-minima bound.
- `NormFilteredGradedAlgebra.tendsto_h0Hat_div_pow_div_factorial`, `NormFilteredGradedAlgebra.tendsto_normalizedH0Hat_div_pow_div_factorial`, `NormFilteredGradedAlgebra.arakelovVol_eq_factorial_mul_integral`, `NormFilteredGradedAlgebra.normalizedArakelovVol_eq_factorial_mul_integral`: arithmetic volume convergence and Boucksom–Chen–Yuan integral formula.

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Boucksom & Chen 2011](https://arxiv.org/abs/0911.2923), *Okounkov bodies of filtered linear series*; [Chen 2010](https://arxiv.org/abs/0810.5479), *Arithmetic Fujita approximation*; [Yuan 2008](https://arxiv.org/abs/math/0612424), *Big line bundles over arithmetic varieties*


### Minkowski Successive-Minima Sandwich for Norm-Filtered Graded Algebras

`PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita.MinkowskiSandwich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticOkounkovFujita/MinkowskiSandwich.lean) · 15 public theorems · 7 definitions · 1,324 lines

Building on `ConcaveTransform`, this module establishes the geometry-of-numbers sandwich relating the arithmetic section count `L.arithSectionCount m` (`L.h0Hat m = Real.log (L.arithSectionCount m)`) to the Minkowski successive minima of the standard integer lattice `ℤ^N` (`Submodule.span ℤ (Set.range (EuclideanSpace.basisFun (Fin N) ℝ).toBasis)`) in `EuclideanSpace ℝ (Fin N)` (where `N = [K : ℚ] * finrank K (L.series m)`) with respect to the unit-norm convex body `L.unitNormBody m = {v | L.euclideanNorm m v ≤ 1}`:

- `covolume_stdIntLattice`: `ZLattice.covolume` of the standard integer lattice equals `1`, plus the coordinatewise bridge `mem_stdIntLattice_iff_exists_intVec`.
- `L.unitNormBody m`: the symmetric compact convex body `{v | L.euclideanNorm m v ≤ 1}` with `0` in its interior and Minkowski gauge equal to `L.euclideanNorm m`.
- `L.successiveMinima m`, `L.minimaRank m t`: the `i`-th Minkowski successive minimum and counting function `#{i | λ_i ≤ exp (-m * t)}`, with linear boundedness lower bound `exp (-m * C) ≤ L.successiveMinima m i`.
- `abs_h0Hat_sub_sum_max_neg_log_le`: Minkowski lattice-point / successive-minima sandwich `|L.h0Hat m - ∑ i, max (-Real.log (L.successiveMinima m i)) 0| ≤ 3 * N * Real.log (N + 2)`.

**Main declarations**

- `NormFilteredGradedAlgebra.mem_stdIntLattice_iff_exists_intVec`, `NormFilteredGradedAlgebra.covolume_stdIntLattice`: standard integer lattice coordinate bridge and unit covolume.
- `NormFilteredGradedAlgebra.unitNormBody`, `NormFilteredGradedAlgebra.gauge_unitNormBody_eq`: unit norm convex body and gauge identity.
- `NormFilteredGradedAlgebra.successiveMinima`, `NormFilteredGradedAlgebra.minimaRank`, `NormFilteredGradedAlgebra.exp_neg_mul_le_successiveMinima`: successive minima API.
- `NormFilteredGradedAlgebra.abs_h0Hat_sub_sum_max_neg_log_le`: `O(N log (N + 2))` lattice-point and successive-minima sandwich.

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Gillet & Soulé 1991](https://doi.org/10.1007/bf02775796), *On the number of lattice points in convex symmetric bodies and their duals*; [Boucksom & Chen 2011](https://arxiv.org/abs/0911.2923), *Okounkov bodies of filtered linear series*


### Polyhedral Level Approximation for Graded Valuation Semigroups

`PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita.OkounkovLatticeAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticOkounkovFujita/OkounkovLatticeAsymptotics.lean) · 1 public theorems · 0 definitions · 119 lines

This module proves the polyhedral level-approximation theorem `exists_level_volume_gt_semigroup` for bounded graded semigroups `S ⊆ (Fin d → ℤ) × ℕ`, complementing the Khovanskii–Lazarsfeld–Mustaţă volume asymptotics in `PaperLib.AlgebraicGeometry.NewtonOkounkov.VolumeAsymptotics.Volume`.

**Main declarations**

- `AlgebraicGeometry.ArithmeticOkounkovFujita.exists_level_volume_gt_semigroup`: if `b < volume.real (Δ(S))` for a bounded graded semigroup `S`, then there exists a positive level `q ≥ 1` whose rescaled convex hull `convexHull ℝ (S.scaledLevel (intPiCastAddHom d) q)` already has Lebesgue volume strictly greater than `b`.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Lazarsfeld & Mustață 2009](https://arxiv.org/abs/0805.4559), *Convex bodies associated to linear series*; [Kaveh & Khovanskii 2012](https://arxiv.org/abs/0904.3350), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*


### Witness 1: Torically Metrized `𝒪(d)` on `ℙ¹_ℤ`

`PaperLib.AlgebraicGeometry.ArithmeticOkounkovFujita.ToricProjectiveLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ArithmeticOkounkovFujita/ToricProjectiveLine.lean) · 15 public theorems · 9 definitions · 1,321 lines

This module constructs an explicit, non-trivial norm-filtered graded algebra witnessing the Boucksom–Chen–Yuan arithmetic volume formula in rank `1` over `ℚ`: the torically metrized line bundle `𝒪(d)` on `ℙ¹_ℤ` (`toricProjLineBundle d`).

**Main declarations**

- `AlgebraicGeometry.ArithmeticOkounkovFujita.toricProjLineBundle`, `AlgebraicGeometry.ArithmeticOkounkovFujita.mem_toricProjLineBundle_integralSections_iff`, `AlgebraicGeometry.ArithmeticOkounkovFujita.isLinearlyBounded_toricProjLineBundle`, `AlgebraicGeometry.ArithmeticOkounkovFujita.okounkovBody_toricProjLineBundle`, `AlgebraicGeometry.ArithmeticOkounkovFujita.hasBoundedBody_toricProjLineBundle`, `AlgebraicGeometry.ArithmeticOkounkovFujita.group_closure_semigroup_toricProjLineBundle`, `AlgebraicGeometry.ArithmeticOkounkovFujita.concaveTransformReal_toricProjLineBundle`, `AlgebraicGeometry.ArithmeticOkounkovFujita.tendsto_h0Hat_toricProjLineBundle_direct`, `AlgebraicGeometry.ArithmeticOkounkovFujita.arakelovVol_toricProjLineBundle_eq_integral` (plus `integral_max_concaveTransformReal_toricProjLineBundle`, `arakelovVol_toricProjLineBundle`, and `arakelovVol_toricProjLineBundle_two`).

**Sources**: [Moriwaki 2014](https://doi.org/10.1090/mmono/244), *Arakelov Geometry*; [Boucksom & Chen 2011](https://arxiv.org/abs/0911.2923), *Okounkov bodies of filtered linear series*; [Burgos Gil, Philippon & Sombra 2018](https://arxiv.org/abs/1105.5584), *Arithmetic Geometry of Toric Varieties. Metrics, Measures and Heights*


