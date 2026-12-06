# Intersection Theory

Area `PaperLib.AlgebraicGeometry.IntersectionTheory` of DeepMind's PaperLib: 7 modules, 345 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bezout` | 25 | Scheme-Theoretic Bézout's Theorem for Projective Plane Curves |
| `CartierCommutativity` | 13 | Local and Global Surface Intersection Symmetry and Fulton's Commutativity |
| `CartierIntersection` | 42 | Cartier Divisor Intersection with Cycles, First Chern Action, and Proper Pullbacks |
| `CartierProjection` | 6 | Cartier Divisor Projection Formulas and Curve Degree Agreement |
| `ChernQuotient` | 53 | Twisted Chern Quotients and Projective-Bundle Segre Pushforwards |
| `SchurBalancing` | 91 | Schur Positivity, Product–Schur Hodge–Riemann, and Symmetric Balancing |
| `SchurChern` | 115 | Dual Jacobi–Trudi Chern Schur Determinants and Rank-Two Identities |

### Scheme-Theoretic Bézout's Theorem for Projective Plane Curves

`PaperLib.AlgebraicGeometry.IntersectionTheory.Bezout` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IntersectionTheory/Bezout.lean) · 25 public theorems · 24 definitions · 967 lines

This module formalizes the scheme-theoretic Bézout theorem on $\mathbb{P}^2_k$ over an arbitrary field $k$ for arbitrary (possibly singular, reducible, or nonreduced) projective plane curves $C_G = \mathrm{Proj}(k[X_0, X_1, X_2]/(G))$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.projectivePlane`, `TauCeti.AlgebraicGeometry.projectivePlaneIsoMvProj`, `TauCeti.AlgebraicGeometry.projectivePlaneTwistingSheaf`, `TauCeti.AlgebraicGeometry.projectivePlaneHypersurfaceDivisor`: the projective plane $\mathbb{P}^2_R = \mathrm{Proj}(\mathrm{Sym}_R(R^3))$, its isomorphism with $\mathrm{Proj}(R[X_0, X_1, X_2])$, its twisting line bundles $\mathcal{O}_{\mathbb{P}^2}(n)$, and the effective Cartier divisor cut out by any nonzero homogeneous polynomial $H$.
- `TauCeti.AlgebraicGeometry.projectivePlaneCurve.closedImmersion`, `TauCeti.AlgebraicGeometry.projectivePlaneCurve.topologicalKrullDim_le_one`, `TauCeti.AlgebraicGeometry.projectivePlaneCurve.subsingleton_cohomology_of_two_le`, `TauCeti.AlgebraicGeometry.projectivePlaneCurve.eulerCharBelow_closedImmersion_twistingSheaf`, `TauCeti.AlgebraicGeometry.projectivePlaneCurve.intersectionNumber_projectivePlaneTwistingSheaf`, `TauCeti.AlgebraicGeometry.projectivePlaneCurve.finrank_sections_hypersurface_intersection`: closed immersion $\iota_G : C_G \hookrightarrow \mathbb{P}^2_k$, properness, Krull dimension $\le 1$, Grothendieck $H^q = 0$ ($q \ge 2$) via a two-open linear cover over $\overline{k}$ and flat base change, exact-sequence Euler characteristic identity, the scheme-theoretic Bézout formula $([\mathcal{O}_{\mathbb{P}^2_k}(d_2)] \cdot C_G)_k = d_1 d_2$, and proper effective Cartier intersection $\dim_k \Gamma(D_H \cap C_G, \mathcal{O}_{D_H \cap C_G}) = d_1 d_2$.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IntersectionTheory.Bezout` covering scheme-theoretic Bézout degree formulas for arbitrary possibly singular, reducible, or nonreduced projective plane curves over a field. (28 declarations; Fulton 1998; Hartshorne 1977; Eisenbud & Harris 2016)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Local and Global Surface Intersection Symmetry and Fulton's Commutativity

`PaperLib.AlgebraicGeometry.IntersectionTheory.CartierCommutativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IntersectionTheory/CartierCommutativity.lean) · 13 public theorems · 2 definitions · 915 lines

Following Fulton's *Intersection Theory* (§2.4), this module proves local intersection symmetry on two-dimensional regular local rings, global surface intersection symmetry for effective Cartier divisors meeting properly on two-dimensional regular integral schemes, commutativity of the Chow first Chern class operators `LineBundleClass.chernOneCap`, and canonical twisting line-bundle class and degree computations on `ℙ¹_κ`:

1. Local symmetry on two-dimensional regular local rings (`length_quotient_span_pair_lt_top_of_forall_height_eq_one`, `charDivisor_sum_ord_eq_length_quotient_span_pair`, `charDivisor_sum_ord_comm`).
2. Global surface symmetry and commutativity of `LineBundleClass.chernOneCap` (`subschemeCycle_sup_mem_cyclesOfDimension_zero`, `intersectCycle_inv_mk_subschemeCycle_eq_sup`, `intersectCycle_inv_mk_subschemeCycle_comm`, `chernOneCap_comm`).
3. Canonical twisting line-bundle classes, degrees, and nontriviality on `projectiveLine κ` (`ProjectiveLine.twistingLineBundleClass`, `ProjectiveLine.curveDegree_chernOneCap_twistingLineBundleClass`, `ProjectiveLine.nontrivial_chowGroup_zero`, `ProjectiveLine.nontrivial_projectiveLine`).

**Main declarations**

- All public declarations live in `PaperLib.AlgebraicGeometry.IntersectionTheory`:
- `charDivisor_apply_quotient_span_singleton`
- `length_quotient_span_pair_lt_top_of_forall_height_eq_one`
- `charDivisor_sum_ord_eq_length_quotient_span_pair`
- `charDivisor_sum_ord_comm`
- `subschemeCycle_sup_mem_cyclesOfDimension_zero`
- `intersectCycle_inv_mk_subschemeCycle_eq_sup`
- `intersectCycle_inv_mk_subschemeCycle_comm`
- `chernOneCap_comm`
- `ProjectiveLine.twistingLineBundleClass`
- `ProjectiveLine.twistingLineBundleClass_def`
- `ProjectiveLine.eulerDegree_twistingLineBundleClass`
- `ProjectiveLine.curveDegree_chernOneCap_twistingLineBundleClass`
- `ProjectiveLine.nontrivial_chowGroup_zero`
- `ProjectiveLine.nontrivial_projectiveLine`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IntersectionTheory.CartierCommutativity` covering local intersection symmetry over two-dimensional regular local rings, global surface Cartier divisor intersection symmetry, and Fulton's commutativity theorem. (13 declarations; Fulton 1998; Liu 2002; Eisenbud 1995)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Cartier Divisor Intersection with Cycles, First Chern Action, and Proper Pullbacks

`PaperLib.AlgebraicGeometry.IntersectionTheory.CartierIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IntersectionTheory/CartierIntersection.lean) · 42 public theorems · 8 definitions · 811 lines

Flags: 1 formalization caveat

Let `κ` be a field and let `X` be a Noetherian scheme locally of finite type over `Spec (.of κ)`. Following Fulton's *Intersection Theory* (§2.1–2.3), this module develops the intersection of Picard line-bundle classes (`TauCeti.AlgebraicGeometry.LineBundleClass`) and Cartier divisors with algebraic cycles and Chow groups:

1. Subscheme dimension, stalk kernel/length, and Cartier-to-Weil cycle comparison lemmas (`TauCeti.AlgebraicGeometry.Chow.isNoetherian_of_closedImmersion`, `TauCeti.AlgebraicGeometry.Chow.toAlgebraicCycle_mem_cyclesOfDimension`, `TauCeti.AlgebraicGeometry.Chow.fundamentalCycle_mem_cyclesOfDimension`, `TauCeti.AlgebraicGeometry.Chow.exists_finset_eq_sum_primeCycle`, `Scheme.IdealSheafData.IsEffectiveCartier.subschemeCycle_eq_toAlgebraicCycle_toWeilDivisor`).
2. First Chern intersection with integral closed subschemes, cycles, and Chow groups (`LineBundleClass.intersectIntegralSubscheme`, `LineBundleClass.intersectCycle`, `Scheme.CartierDivisor.intersectCycle`, `LineBundleClass.IsRatCompatible`, `LineBundleClass.chernOneCap`).
3. Proper intersection with effective Cartier divisors and top-dimensional comparison with `Cl(X) ≃+ CH_{n-1}(X)` (`LineBundleClass.intersectIntegralSubscheme_inv_mk_toInvertibleSheaf`, `LineBundleClass.ratEquiv_top_eq_bot`, `LineBundleClass.isRatCompatible_top`, `Scheme.CartierDivisor.intersectCycle_top_fundamentalCycle`).

**Main declarations**

- `TauCeti.AlgebraicGeometry.Chow.isNoetherian_of_closedImmersion`
- `TauCeti.AlgebraicGeometry.Chow.toAlgebraicCycle_mem_cyclesOfDimension`
- `TauCeti.AlgebraicGeometry.Chow.fundamentalCycle_mem_cyclesOfDimension`
- `TauCeti.AlgebraicGeometry.Chow.exists_finset_eq_sum_primeCycle`
- `AlgebraicGeometry.Scheme.IdealSheafData.ker_subschemeι_stalkMap`
- `AlgebraicGeometry.Scheme.IdealSheafData.length_stalk_subscheme_eq`
- `AlgebraicGeometry.Scheme.IdealSheafData.germ_mem_maximalIdeal_iff_mem_support`
- `AlgebraicGeometry.Scheme.IdealSheafData.isUnit_germ_of_notMem_support`
- `Scheme.IdealSheafData.IsEffectiveCartier.subschemeCycle_eq_toAlgebraicCycle_toWeilDivisor`
- `TauCeti.AlgebraicGeometry.LineBundleClass.intersectIntegralSubscheme`
- `TauCeti.AlgebraicGeometry.LineBundleClass.intersectCycle`
- `TauCeti.AlgebraicGeometry.LineBundleClass.intersectCycleHom`
- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.intersectCycle`
- `TauCeti.AlgebraicGeometry.LineBundleClass.IsRatCompatible`
- `TauCeti.AlgebraicGeometry.LineBundleClass.ratCompatibleSubgroup`
- `TauCeti.AlgebraicGeometry.LineBundleClass.chernOneCap`
- `TauCeti.AlgebraicGeometry.LineBundleClass.intersectIntegralSubscheme_inv_mk_toInvertibleSheaf`
- `TauCeti.AlgebraicGeometry.LineBundleClass.ratEquiv_top_eq_bot`
- `TauCeti.AlgebraicGeometry.LineBundleClass.isRatCompatible_top`
- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.intersectCycle_top_fundamentalCycle`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IntersectionTheory.CartierIntersection` covering intersection of Picard line-bundle classes and Cartier divisors with algebraic cycles, first Chern class operators on Chow groups, and flat/proper pullbacks. (42 declarations; Fulton 1998; Eisenbud & Harris 2016; Hartshorne 1977)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Cartier Divisor Projection Formulas and Curve Degree Agreement

`PaperLib.AlgebraicGeometry.IntersectionTheory.CartierProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IntersectionTheory/CartierProjection.lean) · 6 public theorems · 1 definitions · 408 lines

Following Fulton's *Intersection Theory* (§2.3), this module proves the cycle-level and Chow-level projection formulas for `LineBundleClass.intersectCycle` and `LineBundleClass.chernOneCap` along finite morphisms and closed immersions over `Spec (.of κ)`, together with exact agreement between the zero-cycle Chow degree `ChowGroup.curveDegree` of `c₁(ι^* a) ∩ [C]` and the Euler-characteristic curve intersection number `LineBundleClass.intersectionNumber κ ι a`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.LineBundleClass.finitePushforward_intersectCycle`
- `TauCeti.AlgebraicGeometry.LineBundleClass.finitePushforward_chernOneCap`
- `TauCeti.AlgebraicGeometry.LineBundleClass.pushforward_intersectCycle`
- `TauCeti.AlgebraicGeometry.LineBundleClass.pushforward_chernOneCap`
- `TauCeti.AlgebraicGeometry.LineBundleClass.curveDegree_chernOneCap_fundamentalCycle`
- `TauCeti.AlgebraicGeometry.LineBundleClass.finitePushforward_chernOneCap_and_degree`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IntersectionTheory.CartierProjection` covering cycle-level and Chow-level projection formulas for first Chern class intersection operators along finite morphisms and closed immersions. (6 declarations; Fulton 1998; Liu 2002)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Twisted Chern Quotients and Projective-Bundle Segre Pushforwards

`PaperLib.AlgebraicGeometry.IntersectionTheory.ChernQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IntersectionTheory/ChernQuotient.lean) · 53 public theorems · 6 definitions · 872 lines

This module develops (under standard Lean axioms) formal power-series calculus for twisted vector-bundle Chern series, line-bundle Chern quotients, rank-two projective-bundle Segre pushforwards on the tautological subbundle $\mathcal{O}_{\mathbb{P}(E)}(-1)$, and square-zero Calabi–Yau threefold Chern-quotient expansions over an arbitrary commutative ring $R$, corresponding:

1. **Twisted vector-bundle total Chern series** (`\label{def:it-chern-quotient-series}`, `\label{prop:it-twist-and-quotient-expansion}`): `twistBundleChernSeries r c α` for $c(L \otimes E)$, its binomial coefficient expansion, vanishing above degree $r$, ring-homomorphism functoriality, and the square-zero base expansion ($\alpha^2 = 0$), specializing at $r = 3$ with $(c_0, c_1, c_2, c_3) = (1, 0, \beta, \gamma)$ to $1 + 3 \alpha X + \beta X^2 + (\alpha \beta + \gamma) X^3$.
2. **Line-bundle Chern-quotient series** (`\label{def:it-chern-quotient-series}`, `\label{prop:it-twist-and-quotient-expansion}`): `chernQuotientLineSeries cE u` for $c(E) (1 + u X)^{-1}$, denominator clearing, step recurrence, functoriality, and the finite degree-$d$ binomial-inverse expansion `coeff_chernQuotientLineSeries_add` for $c(E) (1 + (u + v) X)^{-1}$.
3. **Rank-two projective-bundle Segre pushforwards on $\mathcal{O}(-1)$ versus $\mathcal{O}(1)$** (`\label{thm:it-rank-two-segre-pushforward}`): `splitRankTwoChern`, Segre series factorization into $(1 + x_1 X)^{-1}(1 + x_2 X)^{-1}$, `tautologicalSubClass`, Fulton's pushforward sign law $\pi_*^\vee(\zeta_c^a) = (-1)^a s_{a - 1}(c)$ ($a \ge 1$), and $(-1)^a$ sign cancellation in `relPushforward_coeff_chernQuotientLineSeries_tautologicalSubClass`.
4. **Calabi–Yau threefold square-zero Chern-quotient expansion and cubic-term comparison** (`\label{thm:it-cy-threefold-chern-quotient}`): closed-form coefficients of `cyThreefoldChernQuotient` through degree $4$ under $\alpha^2 = 0$, its degree-$4$ product expansion isolating $\alpha_1 \alpha_2 (\psi_1 \psi_2)$ independently of $\beta_1, \beta_2, \gamma_1, \gamma_2$, comparison with `truncatedCYChernQuotient` whose $\alpha_1 \alpha_2$ term shifts to $\alpha_1 \alpha_2 (\psi_1 \psi_2 - 2 \beta_1 - 2 \beta_2)$, and `[Nontrivial]` separation witnesses over $\mathbb{Z}$ and `DualNumber (DualNumber ℤ)`.

**Main declarations**

- `AlgebraicGeometry.twistBundleChernSeries`, `AlgebraicGeometry.coeff_twistBundleChernSeries`, `AlgebraicGeometry.coeff_twistBundleChernSeries_of_sq_eq_zero`, `AlgebraicGeometry.twistBundleChernSeries_three_of_sq_eq_zero`
- `AlgebraicGeometry.chernQuotientLineSeries`, `AlgebraicGeometry.chernQuotientLineSeries_mul_one_add`, `AlgebraicGeometry.coeff_chernQuotientLineSeries_add`
- `AlgebraicGeometry.splitRankTwoChern`, `AlgebraicGeometry.totalSegreSeries_splitRankTwoChern`, `AlgebraicGeometry.segreClass_splitRankTwoChern`, `AlgebraicGeometry.tautologicalSubClass`, `AlgebraicGeometry.relPushforward_tautologicalSubClass_zero`, `AlgebraicGeometry.relPushforward_tautologicalSubClass_pow`, `AlgebraicGeometry.relPushforward_coeff_chernQuotientLineSeries_tautologicalSubClass`
- `AlgebraicGeometry.cyThreefoldChernQuotient`, `AlgebraicGeometry.coeff_mul_cyThreefoldChernQuotient_four`, `AlgebraicGeometry.crossDiff_coeff_mul_cyThreefoldChernQuotient_four`, `AlgebraicGeometry.truncatedCYChernQuotient`, `AlgebraicGeometry.coeff_mul_truncatedCYChernQuotient_four`, `AlgebraicGeometry.crossDiff_coeff_mul_truncatedCYChernQuotient_four`, `AlgebraicGeometry.coeff_mul_cyThreefoldChernQuotient_sub_truncated_four`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IntersectionTheory.ChernQuotient` covering formal power-series calculus for twisted vector-bundle Chern series, line-bundle Chern quotients, and projective-bundle Segre pushforwards. (53 declarations; Fulton 1998; Hirzebruch 1966; Eisenbud & Harris 2016)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*


### Schur Positivity, Product–Schur Hodge–Riemann, and Symmetric Balancing

`PaperLib.AlgebraicGeometry.IntersectionTheory.SchurBalancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IntersectionTheory/SchurBalancing.lean) · 91 public theorems · 11 definitions · 1,141 lines

This module develops dimension-free Lorentzian reverse Cauchy–Schwarz inequalities for symmetric bilinear forms, Ross–Toma numerical Schur positivity (`HasNumericalSchurPositivity`) and product–Schur weak Hodge–Riemann relations (`HasProductSchurHodgeRiemann`) over graded rational Chow structures, the division-free symmetric Schur balancing lemma (`deg_pow_mul_pow_le_succ_pred`), two-row partition balancing (`deg_chern_mul_le_succ_pred`), internal-zeros sharpness against naive symmetric log-concavity (`remZerosSeq`), slice log-concavity (`deg_pow_mul_pow_logConcave`), positive-scale cover pullback descent (`HasNumericalSchurPositivity.of_pullback_scale`, `HasProductSchurHodgeRiemann.of_pullback_scale`), and the explicit `ℙ¹ × ℙ¹` Chow ring model on `MvPolynomial (Fin 2) ℚ`.

**Main declarations**

- `LinearMap.BilinForm.HasAtMostOnePosEigenvalue`, `LinearMap.BilinForm.mul_self_le_sq_of_hasAtMostOnePosEigenvalue`, `LinearMap.BilinForm.hasAtMostOnePosEigenvalue_iff_sigPos_le_one`: dimension-free Lorentzian positivity bound, reverse Cauchy–Schwarz without finite-dimensionality or nondegeneracy, and equivalence with `sigPos B.toQuadraticMap ≤ 1` in finite dimension.
- `AlgebraicGeometry.schurIntersectionBilin`, `AlgebraicGeometry.HasNumericalSchurPositivity`, `AlgebraicGeometry.HasProductSchurHodgeRiemann`, `AlgebraicGeometry.deg_sq_mul_deg_sq_le_sq`: codimension-`1` intersection bilinear form twisted by `η`, Ross–Toma numerical Schur positivity and product–Schur Hodge–Riemann predicates, and the mixed Hodge-index inequality.
- `AlgebraicGeometry.deg_pow_mul_pow_eq_of_succ`, `AlgebraicGeometry.deg_sub_sq_mul_pow_mul_completeHomogTwo`, `AlgebraicGeometry.deg_pow_mul_pow_le_succ_pred`, `AlgebraicGeometry.deg_chern_mul_le_succ_pred`: symmetric divisor balancing and two-row Chern-class balancing.
- `AlgebraicGeometry.remZerosSeq`, `AlgebraicGeometry.remZerosSeq_counterexample`: nonnegative symmetric log-concave sequence `![1, 0, 0, 1]` with internal zeros failing balancing and `IsUnimodalFin`.
- `AlgebraicGeometry.deg_pow_mul_pow_nonneg`, `AlgebraicGeometry.deg_pow_mul_pow_logConcave`, `AlgebraicGeometry.isLogConcaveFin_deg_pow_mul_pow`, `AlgebraicGeometry.HasNumericalSchurPositivity.of_pullback_scale`, `AlgebraicGeometry.HasProductSchurHodgeRiemann.of_pullback_scale`, `AlgebraicGeometry.deg_pow_mul_pow_eq_swap_of_ringHom`, `AlgebraicGeometry.deg_pow_mul_pow_le_succ_pred_of_pullback_scale`: slice log-concavity and positive-scale cover descent with downstairs involution symmetry.
- `AlgebraicGeometry.prodProjLineCodim`, `AlgebraicGeometry.prodProjLineIntegral`, `AlgebraicGeometry.prodProjLineNef`, `AlgebraicGeometry.isGradedRatChow_prodProjLine`, `AlgebraicGeometry.hasNumericalSchurPositivity_prodProjLine`, `AlgebraicGeometry.hasProductSchurHodgeRiemann_prodProjLine`, `AlgebraicGeometry.prodProjLineIntegral_balancing_strict_lt`: `ℙ¹ × ℙ¹` Chow ring model and nontrivial separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IntersectionTheory.SchurBalancing` covering Lorentzian reverse Cauchy-Schwarz inequalities, numerical Schur positivity of ample vector bundles, and product-Schur Hodge-Riemann relations over graded Chow rings. (91 declarations; Fulton & Lazarsfeld 1983; Fulton 1998; Macdonald 1995)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Lazarsfeld 1983](https://doi.org/10.2307/2006953), *Positive Polynomials for Ample Vector Bundles*


### Dual Jacobi–Trudi Chern Schur Determinants and Rank-Two Identities

`PaperLib.AlgebraicGeometry.IntersectionTheory.SchurChern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/IntersectionTheory/SchurChern.lean) · 115 public theorems · 10 definitions · 986 lines

This module develops formal graded Chern class sequences `c : ℤ → R`, dual Jacobi–Trudi Chern Schur determinants `s_μ(c) = det (c_{μ_i + j - i})`, line-bundle, Whitney-sum, and split rank-two Chern sequences, two-variable complete homogeneous polynomials and the classical rank-two Schur identity, codimension-tracked products of Schur classes (`IsSchurClassProduct`), and graded rational Chow membership.

**Main declarations**

- `AlgebraicGeometry.ofNatChern`, `AlgebraicGeometry.IsNormalizedChernSeq`: zero-extended `ℤ`-indexed Chern sequences and normalization (`c 0 = 1`, `c k = 0` for `k < 0`).
- `AlgebraicGeometry.schurChernMatrix`, `AlgebraicGeometry.chernSchurDet`: dual Jacobi–Trudi matrix and determinant `s_μ(c)`, with `chernSchurDet_nil`, `chernSchurDet_singleton`, `chernSchurDet_pair`, `chernSchurDet_pair_of_pos`, `chernSchurDet_one_one`, `chernSchurDet_sub_one_succ`, `map_chernSchurDet`, rank-bound vanishing, zero-tail invariance, and the rank-two tridiagonal recurrence `chernSchurDet_replicate_one_add_two`.
- `AlgebraicGeometry.lineChern`, `AlgebraicGeometry.whitneyChern`, `AlgebraicGeometry.rankTwoChern`: line-bundle, Whitney-sum, and split rank-two Chern sequences, with bridges to `AlgebraicTopology.chernClass`.
- `AlgebraicGeometry.completeHomogTwo`: complete homogeneous polynomial `h_r(A, B)`, the classical rank-two Schur identity `chernSchurDet_rankTwoChern_replicate_one`, the line-bundle Schur formula `chernSchurDet_lineChern_of_pairwise`, telescoping `sub_mul_completeHomogTwo`, `sub_sq_mul_completeHomogTwo`, and `sub_sq_mul_pow_mul_completeHomogTwo`.
- `AlgebraicGeometry.IsSchurClassProduct`, `AlgebraicGeometry.chernSchurDet_mem_of_isGradedRatChow`: codimension-tracked products of partition Schur classes and `IsGradedRatChow` membership.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.IntersectionTheory.SchurChern` covering dual Jacobi-Trudi Schur determinants of formal Chern class sequences, Whitney-sum and splitting-root identities, and rank-two complete homogeneous Schur formulas. (115 declarations; Fulton & Lazarsfeld 1983; Fulton 1998; Macdonald 1995)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Lazarsfeld 1983](https://doi.org/10.2307/2006953), *Positive Polynomials for Ample Vector Bundles*


