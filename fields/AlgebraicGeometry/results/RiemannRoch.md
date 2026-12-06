# Riemann Roch

Area `PaperLib.AlgebraicGeometry.RiemannRoch` of DeepMind's PaperLib: 13 modules, 524 public theorems, 135 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AluffiChernCalculus` | 73 | Aluffi Chern–Segre Calculus, CSM–Euler Involution, and Manivel–Porteous Bridge |
| `ChernCharacter` | 70 | Truncated Exponential Chern Characters, Split-Bundle Newton Identities, and Uniqueness |
| `Curve/AbstractLaw` | 38 | Abstract Curve Riemann–Roch Law, Clifford Index, and Special Line Bundles |
| `Curve/Cohomology` | 25 | Cohomological Curve Riemann–Roch, Unconditional Clifford Bound, and Atiyah–Weil Formula |
| `Curve/Witnesses` | 14 | Curve Riemann–Roch Base-Case Witnesses and Hypothesis-Sharpness Counterexamples |
| `CurveDeterminant` | 1 | Determinant degree identity for vector bundles on regular proper curves |
| `CurveDivisorDuality` | 6 | Divisor-sheaf and iterated-biproduct Serre duality on curves |
| `CurveResolution` | 7 | Divisor-sheaf resolutions and rank-`r` embeddings on regular proper curves |
| `KappaClass` | 40 | Normalized Chern Characters ($\kappa$-Classes) and Exponentially-Twisted Group Actions |
| `NormalConeGRR/Deformation` | 31 | Fulton–MacPherson Deformation to the Normal Cone |
| `ToddPolynomial` | 68 | Graded Rational Chow Structures and Universal Todd Polynomials |
| `ToddSchurPositivity` | 104 | Hirzebruch Todd Polynomials, Schur Positivity, and Miyaoka–Yau Inequalities |
| `WeightedLine` | 47 | Rank Invariance, Riemann–Roch Slope Shift, and Coxeter Order Witnesses |

### Aluffi Chern–Segre Calculus, CSM–Euler Involution, and Manivel–Porteous Bridge

`PaperLib.AlgebraicGeometry.RiemannRoch.AluffiChernCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/AluffiChernCalculus.lean) · 73 public theorems · 9 definitions · 866 lines

This module develops (under standard Lean axioms) formal power-series, polynomial, and determinantal calculus underlying characteristic-class twists, Chern–Schwartz–MacPherson (CSM) polynomials, simple normal crossing (SNC) stratum inclusion-exclusion, and Manivel–Porteous degeneracy formulas over an arbitrary commutative ring $R$, corresponding:

1. **Aluffi dual involution, binomial power series, and line-bundle tensor twist**: on $R\llbracket X \rrbracket$, Aluffi's sign involution `aluffiDual`, the generalized binomial series $(1 + L X)^z$ (`binomialSeries`), Aluffi's line-bundle tensor twist `aluffiTensorLine` (identified with substitution by `PowerSeries.twistSubstSeries`), its additive group action law, ring-homomorphism multiplicativity and commutation with `PowerSeries.invOfUnit`, Aluffi's codimension-invariance lemma for $((1 + L X)^{c - 1} \cdot (f \otimes L))_c = f_c$, and the rank-$r$ vector-bundle twist `chernTensorLine`.
2. **Aluffi's CSM–Euler polynomial involution and SNC stratum inclusion-exclusion**: Aluffi's monic-division polynomial involution $\mathcal{I}(p)(X) = (X p(-X - 1) + p(0)) /_{\mathrm{m}} (X + 1)$ (`aluffiEulerInvolution`), its functional equation, constant-term preservation, involutivity ($\mathcal{I}^2 = \mathrm{id}$), derivative evaluation $\mathcal{I}(p)(-1) = p(0) + p'(0)$, bundled equivalence `aluffiEulerInvolutionEquiv`, and the cleared-denominator SNC stratum inclusion-exclusion identity `sum_sncClearedStratumWeight_eq_one`.
3. **Manivel virtual-rank twist coefficients and Porteous determinant bridge**: Manivel's binomial twist coefficients `manivelTwistCoeff` and virtual-rank line-twisted Chern classes `manivelLineTwistChern`, unification with `binomialSeries` and `aluffiTensorLine`, triangular evaluations `porteousDet_zero_right_eq_pow` and `porteousDet_coe_poly_of_natDegree_le` of `PowerSeries.porteousDet`, and the rank-$1$ Manivel–Porteous compatibility `porteousDet_mul_binomialSeries_neg_one_eq_manivel`.
4. **Under standard Lean axioms, non-vacuity and sharpness witnesses**: concrete evaluations over $\mathbb{Z}$ for Aluffi's codimension invariance (and failure at shifted exponent), `aluffiEulerInvolutionEquiv`, and `porteousDet_coe_poly_of_natDegree_le` (and failure when the degree bound is dropped).

**Main declarations**

- `AlgebraicGeometry.aluffiDual`, `AlgebraicGeometry.aluffiDual_involutive`, `AlgebraicGeometry.aluffiDual_invOfUnit`
- `AlgebraicGeometry.binomialSeries`, `AlgebraicGeometry.binomialSeries_mul`, `AlgebraicGeometry.isUnit_binomialSeries`, `AlgebraicGeometry.aluffiDual_binomialSeries`
- `AlgebraicGeometry.aluffiTensorLine`, `AlgebraicGeometry.aluffiTensorLine_aluffiTensorLine`, `AlgebraicGeometry.coeff_binomialSeries_mul_aluffiTensorLine`, `AlgebraicGeometry.coeff_binomialSeries_sub_one_mul_aluffiTensorLine`, `AlgebraicGeometry.coeff_binomialSeries_sub_one_mul_eq_aluffiTensorLine_neg`, `AlgebraicGeometry.aluffiTensorLine_mul`, `AlgebraicGeometry.aluffiTensorLine_invOfUnit`
- `AlgebraicGeometry.chernTensorLine`, `AlgebraicGeometry.chernTensorLine_eq_binomialSeries_mul_aluffiTensorLine`
- `AlgebraicGeometry.aluffiEulerInvolution`, `AlgebraicGeometry.aluffiEulerInvolution_involutive`, `AlgebraicGeometry.eval_neg_one_aluffiEulerInvolution`, `AlgebraicGeometry.aluffiEulerInvolutionEquiv`
- `AlgebraicGeometry.sncClearedStratumWeight`, `AlgebraicGeometry.sum_sncClearedStratumWeight_eq_one`
- `AlgebraicGeometry.manivelTwistCoeff`, `AlgebraicGeometry.manivelLineTwistChern`, `AlgebraicGeometry.porteousDet_zero_right_eq_pow`, `AlgebraicGeometry.porteousDet_coe_poly_of_natDegree_le`, `AlgebraicGeometry.porteousDet_mul_binomialSeries_neg_one_eq_manivel`

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Aluffi 1999](https://doi.org/10.1090/s0002-9947-99-02256-4), *Chern classes for singular hypersurfaces*; [Aluffi 2013](https://doi.org/10.1007/s12215-013-0106-x), *Euler characteristics of general linear sections and polynomial Chern classes*; [Porteous 1971](https://doi.org/10.1007/bfb0066829), *Simple singularities of maps*


### Truncated Exponential Chern Characters, Split-Bundle Newton Identities, and Uniqueness

`PaperLib.AlgebraicGeometry.RiemannRoch.ChernCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/ChernCharacter.lean) · 70 public theorems · 8 definitions · 797 lines

This module extends `PaperLib.AlgebraicGeometry.RiemannRoch.ToddPolynomial` and `PaperLib.AlgebraicTopology.CharacteristicClass.ChernPolynomial` with foundations in Lean with standard axioms for the truncated exponential Chern character, degree-$2$ and degree-$3$ split-bundle Newton bridges, normalized total Chern polynomials and degree-$3$ Segre inversion, ring- and group-homomorphism uniqueness on line-bundle-generated Grothendieck rings, and dual-number non-vacuity and sharpness witnesses.

**Main declarations**

- `AlgebraicGeometry.truncChernChar_succ`, `AlgebraicGeometry.truncChernChar_eq_of_pow_eq_zero`, `AlgebraicGeometry.truncChernChar_mul_eq_of_mul_eq_zero`, `AlgebraicGeometry.map_truncChernChar_ringHom`, `AlgebraicGeometry.truncChernChar_add_of_mul_pow_eq_zero`, `AlgebraicGeometry.truncChernChar_mul_neg_of_pow_eq_zero`, `AlgebraicGeometry.truncChernChar_neg_mul_of_pow_eq_zero`, `AlgebraicGeometry.isUnit_truncChernChar_of_pow_eq_zero`, `AlgebraicGeometry.IsGradedRatChow.truncChernChar_add_of_gt_eq_bot`, `AlgebraicGeometry.IsGradedRatChow.truncChernChar_mul_neg_of_gt_eq_bot`, `AlgebraicGeometry.IsGradedRatChow.isUnit_truncChernChar_of_gt_eq_bot`, `AlgebraicGeometry.truncChernCharMonoidHom`, `AlgebraicGeometry.IsGradedRatChow.truncChernCharMonoidHom`.
- `AlgebraicGeometry.truncatedChernChar`, `AlgebraicGeometry.truncatedChernChar_lineBundle`, `AlgebraicGeometry.truncChernChar_three_eq_truncatedChernChar_add`, `AlgebraicGeometry.truncatedChernChar_whitney_add`, `AlgebraicGeometry.truncatedChernChar_dual`, `AlgebraicGeometry.sum_truncChernChar_two_eq_truncatedChernChar`, `AlgebraicGeometry.sum_truncChernChar_two_neg_eq_truncatedChernChar`, `AlgebraicGeometry.chernCharPow_three_eq_chernClass`, `AlgebraicGeometry.sum_truncChernChar_three_eq`.
- `AlgebraicGeometry.IsTotalChernPoly`, `AlgebraicGeometry.IsTotalChernPoly.mul`, `AlgebraicGeometry.IsTotalChernPoly.prod`, `AlgebraicGeometry.isTotalChernPoly_totalChernPoly`, `AlgebraicGeometry.IsTotalChernPoly.coeff_mul_one`, `AlgebraicGeometry.IsTotalChernPoly.coeff_mul_two`, `AlgebraicGeometry.IsTotalChernPoly.coeff_mul_three`, `AlgebraicGeometry.segreClass3`, `AlgebraicGeometry.segreClass3_inversion`, `AlgebraicGeometry.segreClass3_dual`, `AlgebraicGeometry.segreClass3_zero`.
- `AlgebraicGeometry.chernChar_ringHom_unique_of_subring_closure_eq_top`, `AlgebraicGeometry.chernChar_addMonoidHom_unique_of_addSubgroup_closure_eq_top`.
- `AlgebraicGeometry.dualNumCodim`, `AlgebraicGeometry.isGradedRatChow_dualNum`, `AlgebraicGeometry.dualNumLineClass`, `AlgebraicGeometry.dualNumChHom`, `AlgebraicGeometry.dualNumChHom_unique`, `AlgebraicGeometry.truncChernChar_one_add_ne_mul_rat`, `AlgebraicGeometry.truncChernChar_one_mul_neg_ne_one_rat`, `AlgebraicGeometry.isTotalChernPoly_one_add_X_int`, `AlgebraicGeometry.not_isTotalChernPoly_two_add_X_int`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Borel & Serre 1958](https://doi.org/10.24033/bsmf.1500), *Le théorème de Riemann-Roch*; [Todd 1938](https://doi.org/10.1112/plms/s2-43.3.190), *The Arithmetical Invariants of Algebraic Loci*; [Atiyah & Hirzebruch 1959](https://doi.org/10.1090/s0002-9904-1959-10344-x), *Riemann-Roch theorems for differentiable manifolds*


### Abstract Curve Riemann–Roch Law, Clifford Index, and Special Line Bundles

`PaperLib.AlgebraicGeometry.RiemannRoch.Curve.AbstractLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/Curve/AbstractLaw.lean) · 38 public theorems · 3 definitions · 407 lines

This module formalizes the abstract Curve Riemann–Roch law (`IsCurveRiemannRochLaw`), the Clifford index (`LineBundleClass.cliffordIndex`), special line bundles (`LineBundleClass.IsSpecialLineBundle`), and their consequences under standard Lean axioms on curves over a field `K`:

1. **Clifford index and special line bundles**: On any scheme `X`, we define `LineBundleClass.cliffordIndex` and `LineBundleClass.IsSpecialLineBundle` with Serre-residual symmetry.
2. **Abstract Curve Riemann–Roch law (`IsCurveRiemannRochLaw`)**: On a curve `C` over `K` (`Scheme.IsCurveOver K`), `IsCurveRiemannRochLaw` packages `h⁰(1) = 1`, negative-degree vanishing, degree-zero nontrivial vanishing, and the Serre-duality identity `h⁰(L) - h⁰(κ · L⁻¹) = deg(L) + 1 - g`.
3. **Algebraic consequences**: Degree-zero triviality dichotomy, uniqueness of the canonical class, canonical invariants `h⁰(κ) = g` and `deg(κ) = 2g - 2`, Riemann's inequality, `H¹`-vanishing and the exact dimension formula above degree `2g - 2`, genus-zero degree injectivity and exact dimension formulas, genus-one canonical triviality `κ = 1` and positive-degree exactness, Clifford Serre duality `Cliff(κ · L⁻¹) = Cliff(L)`, degree bounds `0 ≤ deg(L) ≤ 2g - 2` for special bundles, and Clifford's inequality from section subadditivity.

**Main declarations**

- `TauCeti.AlgebraicGeometry.LineBundleClass.cliffordIndex`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsSpecialLineBundle`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw`, `TauCeti.AlgebraicGeometry.isCurveRiemannRochLaw_def`, `TauCeti.AlgebraicGeometry.isCurveRiemannRochLaw_iff`.
- `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.h0_le_one_of_deg_eq_zero`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.eq_one_iff_h0_eq_one_of_deg_eq_zero`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.canonical_eq_of_isCurveRiemannRochLaw`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.h0_canonical`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.deg_canonical`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.riemann_inequality`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.h0_canonical_mul_inv_eq_zero_of_lt_deg`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.h0_eq_of_two_mul_genus_sub_two_lt_deg`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.deg_injective_of_genus_eq_zero`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.canonical_eq_one_of_genus_eq_one`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.cliffordIndex_canonical_mul_inv`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.two_mul_h0_le_deg_add_two_of_subadditive`, `TauCeti.AlgebraicGeometry.IsCurveRiemannRochLaw.cliffordIndex_nonneg_of_subadditive`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Serre 1955](https://doi.org/10.1007/bf02564268), *Un théorème de dualité*


### Cohomological Curve Riemann–Roch, Unconditional Clifford Bound, and Atiyah–Weil Formula

`PaperLib.AlgebraicGeometry.RiemannRoch.Curve.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/Curve/Cohomology.lean) · 25 public theorems · 3 definitions · 481 lines

Flags: 1 formalization caveat

This module instantiates the abstract Curve Riemann–Roch law (`IsCurveRiemannRochLaw`) on regular proper curves over a field `K`, establishes the unconditional Clifford inequality, proves the Atiyah–Weil Riemann–Roch theorem for constant-rank vector bundles, and verifies positive and non-tautology witnesses on the projective line `ℙ¹_K`:

1. **Cohomological section dimension and Euler degree**: Descends `dim_K H⁰(X, ℒ)` to `LineBundleClass.finrankCohomologyZero`, bundles Euler degree as `LineBundleClass.eulerDegreeAddHom`, and constructs the Weil canonical class `curveCanonicalClass` on regular proper curves over an exact constant field.
2. **Cohomological Curve Riemann–Roch and unconditional Clifford inequality**: Proves `isCurveRiemannRochLaw_cohomology` and unconditional Clifford bounds `2 dim_K H⁰(C, L) ≤ deg_Euler(L) + 2` in the range `0 ≤ deg(L) ≤ 2g - 2` (and for all special line bundles).
3. **Atiyah–Weil Riemann–Roch for constant-rank vector bundles**: Proves cohomology vanishing in degrees `n ≥ 2`, finite-dimensionality, and the Atiyah–Weil and twisted Atiyah–Weil Riemann–Roch formulas on `FiniteLocallyFreeSheaf.FixedRank`.
4. **Projective line `ℙ¹_K` specialization**: Identifies `curveCanonicalClass K (projectiveLine K) = [𝒪(-2)]` and proves both positive and non-tautology witnesses for `IsCurveRiemannRochLaw` on `ℙ¹_K`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.LineBundleClass.finrankCohomologyZero`, `AlgebraicGeometry.Scheme.IsCurveOver.isSeparated`, `TauCeti.AlgebraicGeometry.LineBundleClass.eulerDegreeAddHom`, `TauCeti.AlgebraicGeometry.curveCanonicalClass`, `TauCeti.AlgebraicGeometry.isCurveRiemannRochLaw_cohomology`.
- `InvertibleSheaf.two_mul_finrank_cohomology_zero_le_eulerDegree_add_two`, `TauCeti.AlgebraicGeometry.LineBundleClass.two_mul_finrankCohomologyZero_le_eulerDegree_add_two`, `TauCeti.AlgebraicGeometry.LineBundleClass.cliffordIndex_nonneg_of_eulerDegree_bounds`, `TauCeti.AlgebraicGeometry.LineBundleClass.cliffordIndex_nonneg_of_isSpecialLineBundle`.
- `FiniteLocallyFreeSheaf.FixedRank.subsingleton_cohomology_of_two_le`, `FiniteLocallyFreeSheaf.FixedRank.finiteDimensional_cohomology`, `FiniteLocallyFreeSheaf.FixedRank.finrank_cohomology_zero_sub_one_eq_eulerCharBelow`, `FiniteLocallyFreeSheaf.FixedRank.eulerCharBelow_eq_vectorBundleDegree_add`, `FiniteLocallyFreeSheaf.FixedRank.eulerCharBelow_twist_eq_vectorBundleDegree_add`.
- `TauCeti.AlgebraicGeometry.projectiveLine.instIsIntegrallyClosedInFunctionField`, `TauCeti.AlgebraicGeometry.projectiveLine.curveCanonicalClass_eq_twistingSheaf_neg_two`, `TauCeti.AlgebraicGeometry.projectiveLine.isCurveRiemannRochLaw`, `TauCeti.AlgebraicGeometry.projectiveLine.not_isCurveRiemannRochLaw_zero`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Serre 1955](https://doi.org/10.1007/bf02564268), *Un théorème de dualité*; [Atiyah 1957](https://doi.org/10.1112/plms/s3-7.1.414), *Vector Bundles Over an Elliptic Curve*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_28), *Généralisation des fonctions abéliennes*


### Curve Riemann–Roch Base-Case Witnesses and Hypothesis-Sharpness Counterexamples

`PaperLib.AlgebraicGeometry.RiemannRoch.Curve.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/Curve/Witnesses.lean) · 14 public theorems · 2 definitions · 313 lines

Base-case (under standard Lean axioms) witnesses and hypothesis-sharpness counterexamples accompanying the Curve Riemann–Roch and Vector-Bundle Serre Duality theorem:

1. **Under standard Lean axioms, determinant-degree base cases**: Verifies `deg_K(E) = deg_Euler(det E)` unconditionally under standard Lean axioms for trivial bundles of any rank (`vectorBundleDegree_eq_eulerDegree_determinant_free`) and for all rank-`1` bundles (`vectorBundleDegree_eq_eulerDegree_determinant_one`), together with the determinant Atiyah–Weil formula for trivial bundles on `ℙ¹_K`.
2. **Non-properness sharpness (`affineLine K`)**: Constructs `𝔸¹_K = 𝔸(ULift (Fin 1); Spec K)`, proving it is integral, smooth of relative dimension `1`, and of Krull dimension `1`, yet non-proper over `Spec K` with infinite-dimensional global sections `H⁰(𝔸¹_K, 𝒪)` (causing Mathlib's totalized `finrank` to evaluate to `0`).
3. **Smoothness sharpness (`cuspidalCurveRing K`)**: Constructs the cuspidal cubic coordinate ring `K[t², t³] ⊆ K[t]`, proving it is an integral domain that is not integrally closed, hence `Spec K[t², t³] ⟶ Spec K` is not smooth.

**Main declarations**

- `FiniteLocallyFreeSheaf.FixedRank.vectorBundleDegree_eq_eulerDegree_determinant_free`, `FiniteLocallyFreeSheaf.FixedRank.vectorBundleDegree_eq_eulerDegree_determinant_one`, `TauCeti.AlgebraicGeometry.projectiveLine.eulerCharBelow_free_eq_determinant_add`.
- `TauCeti.AlgebraicGeometry.affineLine`, `TauCeti.AlgebraicGeometry.affineLine_def`, `TauCeti.AlgebraicGeometry.affineLine.topologicalKrullDim_eq_one`, `TauCeti.AlgebraicGeometry.affineLine.instNontrivial`, `TauCeti.AlgebraicGeometry.affineLine.not_isProper`, `TauCeti.AlgebraicGeometry.affineLine.not_isCurveOver`, `TauCeti.AlgebraicGeometry.affineLine.not_finiteDimensional_cohomology_zero_trivial`, `TauCeti.AlgebraicGeometry.affineLine.finrank_cohomology_zero_trivial_eq_zero`.
- `TauCeti.AlgebraicGeometry.cuspidalCurveRing`, `TauCeti.AlgebraicGeometry.cuspidalCurveRing_def`, `TauCeti.AlgebraicGeometry.cuspidalCurveRing.coeff_one_eq_zero`, `TauCeti.AlgebraicGeometry.cuspidalCurveRing.isDomain`, `TauCeti.AlgebraicGeometry.cuspidalCurveRing.not_isIntegrallyClosed`, `TauCeti.AlgebraicGeometry.cuspidalCurveRing.not_smooth`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Atiyah 1957](https://doi.org/10.1112/plms/s3-7.1.414), *Vector Bundles Over an Elliptic Curve*


### Determinant degree identity for vector bundles on regular proper curves

`PaperLib.AlgebraicGeometry.RiemannRoch.CurveDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/CurveDeterminant.lean) · 1 public theorems · 13 definitions · 1,485 lines

On a regular proper integral curve `C` over a field `K`, every constant-rank `r` finite locally free sheaf `E` satisfies `E.vectorBundleDegree K = (det E).eulerDegree K`. We establish `(det E) ⊗ L ≅ det (E ⊞ L)`, verify the identity on `iterBiprod r L`, embed `iterBiprod r 𝒪_C(D) ↪ E` via `exists_mono_iterBiprod_of_fixedRank`, and compare the torsion cokernels `cokernel φ` and `cokernel (det φ)` locally at each closed point via `Matrix.length_quotient_range_mulVecLin_eq_ord_det_of_krullDimLE_one`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.vectorBundleDegree_eq_eulerDegree_determinant_of_isCurveOver`: Atiyah–Weil determinant degree identity `E.vectorBundleDegree K = (det E).eulerDegree K` for any constant-rank finite locally free sheaf `E` on a regular proper integral curve.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Atiyah 1957](https://doi.org/10.1112/plms/s3-7.1.414), *Vector Bundles Over an Elliptic Curve*


### Divisor-sheaf and iterated-biproduct Serre duality on curves

`PaperLib.AlgebraicGeometry.RiemannRoch.CurveDivisorDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/CurveDivisorDuality.lean) · 6 public theorems · 22 definitions · 1,279 lines

This module extracts the divisor-sheaf Hom classification, principal-parts multiplication, and natural Serre duality for divisor sheaves and their iterated biproducts on a smooth or regular proper integral curve `C` over an exact constant field `K`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.homBaseModule`: `K`-module structure on `M ⟶ N` via precomposition with `globalSectionsSmul`.
- `PaperLib.AlgebraicGeometry.precompHomLinear`, `PaperLib.AlgebraicGeometry.postcompHomLinear`, `PaperLib.AlgebraicGeometry.precompHomLinearEquiv`, `PaperLib.AlgebraicGeometry.postcompHomLinearEquiv`: `K`-linear maps and equivalences induced by pre- and postcomposition on sheaf Hom spaces.
- `PaperLib.AlgebraicGeometry.homEquivCohomologyZeroDualTensor`: `K`-linear equivalence `(E ⟶ B) ≃ₗ[K] H⁰(C, E^\vee ⊗ B)` for a finite locally free sheaf `E`.
- `PaperLib.AlgebraicGeometry.homSheafEquivGlobalSections`, `PaperLib.AlgebraicGeometry.homSheafEquivCohomologyZero`: classification of sheaf morphisms `(𝒪_C(D₁) ⟶ 𝒪_C(D₀)) ≃ₗ[K] Γ(𝒪_C(D₀ - D₁), ⊤) ≃ₗ[K] H⁰(C, 𝒪_C(D₀ - D₁))`.
- `PaperLib.AlgebraicGeometry.serreDualityDivisor`: Serre duality `H¹(C, 𝒪_C(D))^* ≃ₗ[K] (𝒪_C(D) ⟶ 𝒪_C(K_div))` for divisor sheaves.
- `PaperLib.AlgebraicGeometry.serreDualityIterBiprod`: recursive extension of divisor Serre duality to iterated biproducts `iterBiprod m 𝒪_C(D)`.

**Main results**

- `PaperLib.AlgebraicGeometry.precompHomLinear_zero`, `PaperLib.AlgebraicGeometry.precompHomLinear_id`, `PaperLib.AlgebraicGeometry.postcompHomLinear_zero`, `PaperLib.AlgebraicGeometry.postcompHomLinear_id`: simp identities for pre- and postcomposition.
- `PaperLib.AlgebraicGeometry.serreDualityDivisor_naturality`: naturality of `serreDualityDivisor` with respect to arbitrary morphisms `𝒪_C(D₁) ⟶ 𝒪_C(D₀)`.
- `PaperLib.AlgebraicGeometry.serreDualityIterBiprod_naturality`: naturality of `serreDualityIterBiprod` with respect to arbitrary morphisms between iterated biproducts.
- Corresponds 1-to-1.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Serre 1955](https://doi.org/10.1007/bf02564268), *Un théorème de dualité*


### Divisor-sheaf resolutions and rank-`r` embeddings on regular proper curves

`PaperLib.AlgebraicGeometry.RiemannRoch.CurveResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/CurveResolution.lean) · 7 public theorems · 13 definitions · 1,480 lines

On a regular proper integral curve `C` over a field `K`, choosing a transcendental rational function `x ∈ K(C)` realizes `C` as a two-chart model over affine opens `U, V`. Using the pole and zero divisors of `x`, sections over `U` or `V` extend to morphisms from `𝒪_C(-n • D_∞)`, yielding epimorphisms, two-term presentations, and rank-`r` embeddings from iterated biproducts `iterBiprod m 𝒪_C(D)`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.iterBiprod`, `TauCeti.AlgebraicGeometry.iterBiprodSuccIso`, `TauCeti.AlgebraicGeometry.isZero_fixedRank_free_zero`, `TauCeti.AlgebraicGeometry.subsingleton_sections_iterBiprod_zero`: recursive `r`-fold biproduct of an invertible sheaf and its rank-zero properties.
- `TauCeti.AlgebraicGeometry.exists_epi_iterBiprod`, `TauCeti.AlgebraicGeometry.exists_two_term_presentation_iterBiprod`, `TauCeti.AlgebraicGeometry.exists_mono_iterBiprod_of_fixedRank`: divisor-sheaf surjections, two-term presentations, and rank-`r` embeddings on regular proper integral curves.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Normalized Chern Characters ($\kappa$-Classes) and Exponentially-Twisted Group Actions

`PaperLib.AlgebraicGeometry.RiemannRoch.KappaClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/KappaClass.lean) · 40 public theorems · 7 definitions · 846 lines

Flags: 2 formalization caveats

This module defines the algebraic normalized (projective) Chern character $\kappa(r, c_1, \mathrm{ch}) = \mathrm{ch}_{\le d}(-r^{-1} c_1) \cdot \mathrm{ch}$ and its graded counterpart on bounded $\mathbb{N}$-graded commutative $\mathbb{Q}$-algebras equipped with a degree-$0$ augmentation, together with exponentially-twisted group actions $\rho'_g(x) = \mathrm{ch}_{\le d}(\omega - \rho_g(\omega)) \cdot \rho_g(x)$. All results are proved under standard Lean axioms.

**Main definitions**

- `AlgebraicGeometry.kappaClass`: the unindexed normalized Chern character $\kappa_d(r, c_1, \mathrm{ch}) = \mathrm{ch}_{\le d}(-r^{-1} c_1) \cdot \mathrm{ch}$.
- `AlgebraicGeometry.gradedKappaClass`: the graded normalized Chern character on $\mathbb{N}$-graded commutative $\mathbb{Q}$-algebras with augmentation `aug`.
- `AlgebraicGeometry.expTwistAction`, `AlgebraicGeometry.expTwistLinearEquiv`: the exponentially-twisted group action $\rho'_g(x) = \mathrm{ch}_{\le d}(\omega - \rho_g(\omega)) \cdot \rho_g(x)$ and its bundled $\mathbb{Q}$-linear automorphism in bounded graded degree.
- `AlgebraicGeometry.twoDimDualCodim`, `AlgebraicGeometry.twoDimDualAug`, `AlgebraicGeometry.twoDimDualPermAction`: the two-dimensional square-zero extension model $\mathbb{Q} \oplus \mathbb{Q}^2$ with $S_2$-permutation action.

**Main results**

- `AlgebraicGeometry.kappaClass_truncChernChar_mul`, `AlgebraicGeometry.kappaClass_smul`: twist invariance and nonzero rational scaling homogeneity of `kappaClass`, together with boundary and functoriality laws.
- `AlgebraicGeometry.gradedKappaClass_truncChernChar_mul`, `AlgebraicGeometry.aug_gradedKappaClass`, `AlgebraicGeometry.decompose_one_gradedKappaClass`, `AlgebraicGeometry.gradedKappaClass_idem`, `AlgebraicGeometry.map_gradedKappaClass`: augmentation preservation, degree-$1$ vanishing, twist invariance, idempotence, and equivariance of `gradedKappaClass`.
- `AlgebraicGeometry.expTwistAction_mul`, `AlgebraicGeometry.expTwistAction_intertwines`, `AlgebraicGeometry.gradedKappaClass_expTwistAction`, `AlgebraicGeometry.gradedKappaClass_fixed_of_expTwistAction_fixed`: group-action composition, intertwining, and fixed-point transfer from $\rho'_g$ to $\rho_g$ via `gradedKappaClass`.
- `AlgebraicGeometry.exists_nonvacuous_expTwistAction_fixed_kappa`: concrete non-vacuity witness on `TrivSqZeroExt ℚ (Fin 2 → ℚ)` with $G = S_2$.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Markman 2002](https://doi.org/10.1515/crll.2002.028), *Generators of the cohomology ring of moduli spaces of sheaves on symplectic surfaces*; [Markman 2006](https://doi.org/10.1016/j.aim.2006.03.006), *Integral generators for the cohomology ring of moduli spaces of sheaves over Poisson surfaces*


### Fulton–MacPherson Deformation to the Normal Cone

`PaperLib.AlgebraicGeometry.RiemannRoch.NormalConeGRR.Deformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/NormalConeGRR/Deformation.lean) · 31 public theorems · 25 definitions · 1,414 lines

This module formalizes Fulton–MacPherson's deformation to the normal cone in both the affine algebraic setting (via the extended Rees algebra over any commutative ring `R`) and the global scheme-theoretic setting (via the blowup `M_{X/Y} = Bl_{X × {0}}(Y ×_K ℙ¹_K)` over any field `K`), unconditionally under standard Lean axioms.

**Main definitions**

- `extendedReesAlgebra`, `deformationParam`, `extendedReesAlgebraHomPoly`, `extendedReesAwayEquiv`, `extendedReesToAssociatedGraded`, `extendedReesQuotParamEquiv`, `associatedGradedEquivSymmetricOfIsLinearType`, `projectiveNormalConeIsoProjSymmetricOfIsLinearType`, `extendedReesToQuotientPoly`.
- `projectiveLineZeroPoint`, `deformationAmbient`, `deformationCenterMap`, `deformationCenterIdeal`, `deformationSpace`, `deformationBlowupMap`, `deformationToP1`, `deformationToTarget`, `deformationExceptionalIdeal`, `deformationFiberZeroMap`, `deformationStrictTransformY0Ideal`, `deformationStrictTransformY0`, `deformationStrictTransformY0ι`.

**Main results**

- `isSMulRegular_deformationParam`, `extendedReesToAssociatedGraded_surjective`, `ker_extendedReesToAssociatedGraded`, `extendedReesToQuotientPoly_surjective`, `isClosedImmersion_spec_extendedReesToQuotientPoly`.
- `isClosedImmersion_projectiveLineZeroPoint`, `isClosedImmersion_deformationCenterMap`, `isEffectiveCartier_deformationExceptionalIdeal`, `isProjective_deformationSpace`, `isProper_deformationSpace`, `isProper_deformationToP1`, `isIso_deformationBlowupMap_compl`, `isIntegral_deformationAmbient`, `isIntegral_deformationSpace`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Graded Rational Chow Structures and Universal Todd Polynomials

`PaperLib.AlgebraicGeometry.RiemannRoch.ToddPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/ToddPolynomial.lean) · 68 public theorems · 13 definitions · 742 lines

This module develops graded rational Chow structures over commutative `ℚ`-algebras, universal Todd polynomials through codimension `4`, unipotent invertibility of truncated Todd classes in bounded codimension, the truncated exponential line-bundle Chern character, splitting-principle and universal Todd denominator-clearing identities, low-dimensional degree expansions in dimensions `d = 1, 2, 3`, and the hyperplane polynomial Chow model `ℚ[X]` with explicit threefold integral and non-tautology witnesses.

**Main declarations**

- `Nat.toddDenominator_four`, `AlgebraicGeometry.IsGradedRatChow`, `AlgebraicGeometry.IsGradedRatChow.toddTrunc3_sub_one_pow_succ_eq_zero_of_gt_eq_bot`, `AlgebraicGeometry.IsGradedRatChow.isUnit_toddTrunc3_of_gt_eq_bot`.
- `AlgebraicGeometry.toddPoly0`, `AlgebraicGeometry.toddPoly1`, `AlgebraicGeometry.toddPoly2`, `AlgebraicGeometry.toddPoly3`, `AlgebraicGeometry.toddPoly4`, `AlgebraicGeometry.toddTrunc3`, `AlgebraicGeometry.truncChernChar`, `AlgebraicGeometry.toddSplitFactor2`, `AlgebraicGeometry.toddSplitFactor4`.
- `AlgebraicGeometry.coeff_one_toddSplitFactor2_mul_three`, `AlgebraicGeometry.coeff_two_toddSplitFactor2_mul_three`, `AlgebraicGeometry.coeff_three_toddSplitFactor2_mul_three`, `AlgebraicGeometry.coeff_four_toddSplitFactor4_mul_four`, `AlgebraicGeometry.IsGradedRatChow.truncChernChar_add_sub_mul_mem_iSup_gt`, `AlgebraicGeometry.IsGradedRatChow.deg_truncChernChar_add_mul_eq`, `AlgebraicGeometry.IsGradedRatChow.deg_truncChernChar_one_mul_toddTrunc3`, `AlgebraicGeometry.IsGradedRatChow.deg_truncChernChar_two_mul_toddTrunc3`, `AlgebraicGeometry.IsGradedRatChow.deg_truncChernChar_three_mul_toddTrunc3`.
- `AlgebraicGeometry.polyHyperplaneCodim`, `AlgebraicGeometry.polyHyperplaneIntegral`, `AlgebraicGeometry.isGradedRatChow_polyHyperplane`, `AlgebraicGeometry.not_isGradedRatChow_polyHyperplane_of_ne`, `AlgebraicGeometry.polyHyperplaneIntegral_three_truncChernChar_toddTrunc3`.

**Sources**: [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Todd 1938](https://doi.org/10.1112/plms/s2-43.3.190), *The Arithmetical Invariants of Algebraic Loci*; [Borel & Serre 1958](https://doi.org/10.24033/bsmf.1500), *Le théorème de Riemann-Roch*


### Hirzebruch Todd Polynomials, Schur Positivity, and Miyaoka–Yau Inequalities

`PaperLib.AlgebraicGeometry.RiemannRoch.ToddSchurPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/ToddSchurPositivity.lean) · 104 public theorems · 12 definitions · 935 lines

Flags: 2 formalization caveats

This module develops, under standard Lean axioms, the algebraic theory of weight-$4$ Schur polynomials, signed Hirzebruch Todd polynomials and dimension-indexed Todd genera through dimension $4$, formal Taylor inversion of the single-root Todd series modulo $x^5$, the truncated Hirzebruch $\chi_y$-genus integrand factor, degree-$4$ cotangent and tangent algebraic decompositions of $\mathrm{td}_4$, nonnegative-root elementary symmetric and Schur positivity bounds via `AlgebraicTopology.chernClass`, the Miyaoka–Yau Chern number inequality, strict positivity of the signed Todd genus in dimensions $1 \le n \le 4$ and of the tangent Todd polynomial on fourfolds, and sharpness counterexamples.

**Main definitions**

- `PaperLib.AlgebraicGeometry.schurPoly211`, `PaperLib.AlgebraicGeometry.schurPoly22`: weight-$4$ Schur polynomials $S_{(2,1,1)}(c_1, c_3, c_4) = c_1 c_3 - c_4$ and $S_{(2,2)}(c_1, c_2, c_3) = c_2^2 - c_1 c_3$.
- `PaperLib.AlgebraicGeometry.signedToddPoly1`, `PaperLib.AlgebraicGeometry.signedToddPoly2`, `PaperLib.AlgebraicGeometry.signedToddPoly3`, `PaperLib.AlgebraicGeometry.signedToddPoly4`: signed Hirzebruch Todd polynomials $\widetilde{\mathrm{td}}_n = (-1)^n \mathrm{td}_n$ in degrees $1 \le n \le 4$.
- `PaperLib.AlgebraicGeometry.toddGenus`, `PaperLib.AlgebraicGeometry.signedToddGenus`: dimension-indexed Todd and signed Todd genera agreeing with $\mathrm{td}_n$ and $(-1)^n \mathrm{td}_n$ for $0 \le n \le 4$ and vanishing for $n > 4$.
- `PaperLib.AlgebraicGeometry.toddFactorDegFour`, `PaperLib.AlgebraicGeometry.invToddFactorDegFour`, `PaperLib.AlgebraicGeometry.hirzebruchChiYFactorDegFour`: degree-$4$ Taylor truncations of $\frac{x}{1 - e^{-x}}$, $\frac{1 - e^{-x}}{x}$, and the Hirzebruch $\chi_y$-genus integrand factor.
- `PaperLib.AlgebraicGeometry.SatisfiesMiyaokaYauInequality`: the numerical Miyaoka–Yau Chern number inequality in dimension $n \ge 2$.

**Main results**

- `PaperLib.AlgebraicGeometry.schurPoly22_add_schurPoly211`, `PaperLib.AlgebraicGeometry.sq_nonneg_of_schurPoly22_nonneg_of_schurPoly211_nonneg`: Pieri decomposition $S_{(2,2)} + S_{(2,1,1)} + c_4 = c_2^2$ and its ordered-ring consequence.
- `PaperLib.AlgebraicGeometry.invToddFactorDegFour_mul_toddFactorDegFour_eq`, `PaperLib.AlgebraicGeometry.hirzebruchChiYFactorDegFour_eq_mul_truncChernChar`: Taylor inversion modulo $x^5$ and identification with `truncChernChar 4 (-x)`.
- `PaperLib.AlgebraicGeometry.toddPoly4_eq_cotangent_decomp`, `PaperLib.AlgebraicGeometry.toddPoly4_eq_tangent_decomp`: cotangent and tangent algebraic decompositions of $\mathrm{td}_4$ (and their signed counterparts).
- `PaperLib.AlgebraicGeometry.chernClass_nonneg_of_nonneg`, `PaperLib.AlgebraicGeometry.chernClass_fin_four_two_le_pow`, `PaperLib.AlgebraicGeometry.chernClass_fin_four_three_le_pow`, `PaperLib.AlgebraicGeometry.chernClass_fin_four_four_le_pow`, `PaperLib.AlgebraicGeometry.schurPoly211_chernClass_fin_four_nonneg`, `PaperLib.AlgebraicGeometry.schurPoly22_chernClass_fin_four_nonneg`: elementary symmetric and weight-$4$ Schur positivity bounds for nonnegative formal Chern roots.
- `PaperLib.AlgebraicGeometry.signedToddPoly1_pos`, `PaperLib.AlgebraicGeometry.toddPoly2_ge_of_miyaokaYau`, `PaperLib.AlgebraicGeometry.signedToddPoly2_pos`, `PaperLib.AlgebraicGeometry.signedToddPoly3_ge_of_miyaokaYau`, `PaperLib.AlgebraicGeometry.signedToddPoly3_pos`, `PaperLib.AlgebraicGeometry.toddPoly4_ge_mul_of_miyaokaYau`, `PaperLib.AlgebraicGeometry.toddPoly4_ge_pow_of_miyaokaYau`, `PaperLib.AlgebraicGeometry.signedToddPoly4_pos`, `PaperLib.AlgebraicGeometry.signedToddGenus_pos_of_le_four`: strict positivity of the signed Todd genus in dimensions $1 \le n \le 4$ under Miyaoka–Yau and Schur nonnegativity.
- `PaperLib.AlgebraicGeometry.toddPoly4_ge_of_tangent_bounds`, `PaperLib.AlgebraicGeometry.toddPoly4_pos_of_tangent_bounds`: degree-$4$ tangent Todd positivity.
- `PaperLib.AlgebraicGeometry.exists_toddPoly4_neg_of_miyaokaYau_without_schur`, `PaperLib.AlgebraicGeometry.exists_signedToddPoly2_neg_without_miyaokaYau`: sharpness counterexamples for the Schur and Miyaoka–Yau hypotheses.

**Sources**: [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Todd 1938](https://doi.org/10.1112/plms/s2-43.3.190), *The Arithmetical Invariants of Algebraic Loci*; [Atiyah & Hirzebruch 1959](https://doi.org/10.1090/s0002-9904-1959-10344-x), *Riemann-Roch theorems for differentiable manifolds*; [Miyaoka 1977](https://doi.org/10.1007/bf01389789), *On the Chern numbers of surfaces of general type*


### Rank Invariance, Riemann–Roch Slope Shift, and Coxeter Order Witnesses

`PaperLib.AlgebraicGeometry.RiemannRoch.WeightedLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RiemannRoch/WeightedLine.lean) · 47 public theorems · 5 definitions · 784 lines

Building on `PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CartanMatrix.Coxeter`, this module establishes the K-theoretic rank and weighted degree linear forms on `AlgebraicGeometry.StringGroup.CanonicalIndex p → ℤ`, the additive orbifold Riemann–Roch slope shift under the Coxeter transformation, the infinite-order criterion whenever $\delta_p(\vec{\omega}_p) \neq 0$, and separating Kronecker versus tubular witnesses. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.canonicalRankForm`: the rank linear form $\mathrm{rk}_p(u) = \sum_{y \in I_{\mathrm{can}}(p)} u_y$ on `CanonicalIndex p → ℤ`.
- `PaperLib.AlgebraicGeometry.canonicalDegreeForm`: the weighted degree linear form $\deg_p(u) = \sum_{y \in I_{\mathrm{can}}(p)} \delta_p(y)\, u_y$ on `CanonicalIndex p → ℤ`.
- `PaperLib.AlgebraicGeometry.canonicalRankWitness`, `PaperLib.AlgebraicGeometry.canonicalDegreeWitness`: dual witness vectors $u_0 = e_0 - e_{\vec{c}}$ and $w_0$ satisfying $H_p^{\mathsf{T}} u_0 = \mathbf{1}$ and $H_p^{\mathsf{T}} w_0 = d$.

**Main results**

- `PaperLib.AlgebraicGeometry.transpose_canonicalCartanMatrix_mulVec_canonicalRankWitness`, `PaperLib.AlgebraicGeometry.canonicalCartanMatrix_mulVec_canonicalRankWitness`, `PaperLib.AlgebraicGeometry.transpose_canonicalCartanMatrix_mulVec_canonicalDegreeWitness`, `PaperLib.AlgebraicGeometry.canonicalCartanMatrix_mulVec_canonicalDegreeWitness`, `PaperLib.AlgebraicGeometry.transpose_canonicalCoxeterMatrix_mulVec_ones`, `PaperLib.AlgebraicGeometry.transpose_canonicalCoxeterMatrix_mulVec_degree`: dual witness evaluations and transpose Coxeter actions on $\mathbf{1}$ and the degree vector $d$.
- `PaperLib.AlgebraicGeometry.canonicalRankForm_coxeter`, `PaperLib.AlgebraicGeometry.canonicalDegreeForm_coxeter`, `PaperLib.AlgebraicGeometry.canonicalRankForm_coxeter_pow`, `PaperLib.AlgebraicGeometry.canonicalDegreeForm_coxeter_pow`, `PaperLib.AlgebraicGeometry.canonicalRankForm_coxeter_zpow`, `PaperLib.AlgebraicGeometry.canonicalDegreeForm_coxeter_zpow`, `PaperLib.AlgebraicGeometry.canonicalRankForm_coxeterInv`, `PaperLib.AlgebraicGeometry.canonicalDegreeForm_coxeterInv`: Coxeter rank invariance and additive Riemann–Roch slope shift $\deg_p(\Phi_p^m u) = \deg_p(u) + m\,\delta_p(\vec{\omega}_p)\,\mathrm{rk}_p(u)$ for all $m \in \mathbb{Z}$.
- `PaperLib.AlgebraicGeometry.not_isOfFinOrder_canonicalCoxeterGL_of_degree_dualizing_ne_zero`: infinite multiplicative order of `canonicalCoxeterGL p` whenever $\delta_p(\vec{\omega}_p) \neq 0$.
- `PaperLib.AlgebraicGeometry.not_isOfFinOrder_canonicalCoxeterGL_one_one`, `PaperLib.AlgebraicGeometry.orderOf_canonicalCoxeterGL_four_twos`, `PaperLib.AlgebraicGeometry.isOfFinOrder_canonicalCoxeterGL_four_twos`: infinite Coxeter order for domestic Kronecker weights `![1, 1]` versus exact Coxeter order `2` for tubular weights `![2, 2, 2, 2]`.

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


