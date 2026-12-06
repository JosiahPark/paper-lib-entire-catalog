# Threefold

Area `PaperLib.AlgebraicGeometry.Threefold` of DeepMind's PaperLib: 6 modules, 511 public theorems, 122 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 52 | Algebraic Threefolds, Projective Embeddings, and Coordinate Hyperplanes |
| `FanoBasket` | 172 | Orbifold $\mathbb{Q}$-Fano Baskets, Weil Class Torsion, and Polarized Threefolds |
| `Flop` | 69 | Threefold Flopping Contractions, Proper Transforms, Reid's Elephant, and ADE Combinatorics |
| `ProkhorovBound/Basic` | 13 | Prime-Order Torsion Baskets and Prokhorov's Fano--Weil Index Bound |
| `ReidBasket` | 73 | Reid's Terminal Singularity Basket, Dedekind Sums, and Gorenstein Canonical Volumes |
| `WeightedHypersurface` | 132 | Weighted Projective Threefolds and Canonical Volume Bounds |

### Algebraic Threefolds, Projective Embeddings, and Coordinate Hyperplanes

`PaperLib.AlgebraicGeometry.Threefold.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Threefold/Basic.lean) · 52 public theorems · 12 definitions · 969 lines

This module develops the foundational scheme-theoretic hierarchy of algebraic threefolds over a field `K`, links `TauCeti`'s module-theoretic projectivity predicate `Scheme.IsProjectiveOver` to Hartshorne's closed-subscheme criterion in `projectiveSpace R N`, establishes positive and negative standard models (`affineThreeSpace K` and `projectiveThreeSpace K`) alongside dimension exclusions for points, curves, and surfaces, and constructs the coordinate hyperplanes, hyperplane class, and canonical class `-4 [H]` in the Weil divisor class group of `projectiveSpace K 3`.

**Main declarations**

- `AlgebraicGeometry.Scheme.isProjectiveOver_iff_exists_closedImmersion_projectiveSpace`, `AlgebraicGeometry.Scheme.isProjectiveOver_iff_of_iso`.
- `AlgebraicGeometry.Scheme.IsThreefoldOver`, `AlgebraicGeometry.Scheme.IsSmoothThreefoldOver`, `AlgebraicGeometry.Scheme.IsProperThreefoldOver`, `AlgebraicGeometry.Scheme.IsSmoothProperThreefoldOver`, `AlgebraicGeometry.Scheme.IsProjectiveThreefoldOver`, `AlgebraicGeometry.Scheme.IsSmoothProjectiveThreefoldOver`.
- `AlgebraicGeometry.Scheme.IsThreefoldOver.isNoetherian`, `AlgebraicGeometry.Scheme.IsThreefoldOver.nontrivial`, `AlgebraicGeometry.Scheme.IsThreefoldOver.topologicalKrullDim_ne_of_ne`, `AlgebraicGeometry.Scheme.IsSmoothThreefoldOver.smoothOfRelativeDimension`, `AlgebraicGeometry.Scheme.IsSmoothThreefoldOver.isRegular`, `AlgebraicGeometry.Scheme.isThreefoldOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isSmoothThreefoldOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isProperThreefoldOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isSmoothProperThreefoldOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isProjectiveThreefoldOver_iff_of_iso`, `AlgebraicGeometry.Scheme.isSmoothProjectiveThreefoldOver_iff_of_iso`.
- `AlgebraicGeometry.instIsIntegralProjectiveSpace`, `AlgebraicGeometry.instIsNoetherianProjectiveSpace`, `AlgebraicGeometry.instSmoothOfRelativeDimensionProjectiveSpace`, `AlgebraicGeometry.topologicalKrullDim_projectiveSpace`, `AlgebraicGeometry.affineThreeSpace`, `AlgebraicGeometry.projectiveThreeSpace`, `AlgebraicGeometry.not_isProperThreefoldOver_affineThreeSpace`, `AlgebraicGeometry.not_isProjectiveThreefoldOver_affineThreeSpace`, `AlgebraicGeometry.not_isThreefoldOver_spec_field`, `AlgebraicGeometry.not_isThreefoldOver_projectiveSpace_one`, `AlgebraicGeometry.not_isThreefoldOver_projectiveSpace_two`.
- `AlgebraicGeometry.Scheme.zsmul_divisorClass_ofPoint_eq_zero_iff`, `AlgebraicGeometry.projectiveThreeCoordHyperplane`, `AlgebraicGeometry.projectiveThreeCoordHyperplane_injective`, `AlgebraicGeometry.zsmul_ofPoint_projectiveThreeCoordHyperplane_eq_zero_iff`, `AlgebraicGeometry.projectiveThreeHyperplaneClass`, `AlgebraicGeometry.projectiveThreeCanonicalClass`.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Orbifold $\mathbb{Q}$-Fano Baskets, Weil Class Torsion, and Polarized Threefolds

`PaperLib.AlgebraicGeometry.Threefold.FanoBasket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Threefold/FanoBasket.lean) · 172 public theorems · 24 definitions · 1,313 lines

Kawamata–Viehweg orbifold $\mathbb{Q}$-Fano baskets over $T$ and Weil polarizations on projective threefolds over $K$: (1) `OrbifoldFanoBasket`, `mapAddEquiv`, `eulerChar`, `fanoWeilIndex`, and `IsKawamataViehweg`; (2) Serre duality, $r_k \le 24$, $\mathcal{D}(B)$ lattice, $T \hookrightarrow \prod_k \mathbb{Z}/r_k\mathbb{Z}$, $q_{\mathbb{Q}} \le 4$ ($s = 0$), coprimality `List.TFAE`, and $(p + 1)\sum_{k \in S_t} r_k = 24 p$; (3) `WeilFanoPolarization`, $-[K_X]$ divisibility `List.TFAE`, smooth $\mathbb{P}^3_K$, Enriques–Fano $2$-torsion, and $\mathbb{A}^3_K$/$\mathbb{P}^2_K$.

**Main declarations**

- `OrbifoldFanoBasket`, `OrbifoldFanoBasket.mapAddEquiv`, `OrbifoldFanoBasket.eulerChar`, `OrbifoldFanoBasket.fanoWeilIndex`, `OrbifoldFanoBasket.IsKawamataViehweg`, `OrbifoldFanoBasket.SatisfiesBogomolovMiyaoka`.
- `OrbifoldFanoBasket.IsKawamataViehweg.eulerChar_neg_qQ_M0`, `mem_divisibilityFinset_iff`, `combinedRestriction_injective`, `qQ_le_four_of_s_eq_zero`, `fanoWeilIndex_eq_qQ_tfae`, `prime_torsion_sum`.
- `WeilFanoPolarization`, `WeilFanoPolarization.IsPolarized`, `torsionToClassTorsionHom`, `torsionEquivClassTorsion`, `anticanonical_qQ_divisible_tfae`, `projectiveThreeFanoBasket`, `projectiveThreeFanoPolarization`, `enriquesFanoBasket`.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Debarre 2001](https://doi.org/10.1007/978-1-4757-5406-3), *Higher-Dimensional Algebraic Geometry*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Kawamata 1992](https://doi.org/10.1090/conm/131.3/1175897), *Boundedness of ℚ-Fano threefolds*; [Suzuki 2004](https://doi.org/10.1007/s00229-004-0442-4), *On Fano indices of ℚ-Fano 3-folds*; [Prokhorov 2010](https://doi.org/10.4171/dm/316), *Q-Fano threefolds of large Fano index. I*; [Sano 1996](https://doi.org/10.1017/s0027763000005663), *Classification of non-Gorenstein Q-Fano d-folds of Fano index greater than d − 2*


### Threefold Flopping Contractions, Proper Transforms, Reid's Elephant, and ADE Combinatorics

`PaperLib.AlgebraicGeometry.Threefold.Flop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Threefold/Flop.lean) · 69 public theorems · 11 definitions · 1,010 lines

Under standard Lean axioms, scheme-theoretic and root-system foundations for threefold flopping contractions:

1. **ADE highest-root labels and Katz–Morrison pairs**: highest-root coefficients `adeHighestRootLabel` on `TauCeti.DynkinType`, range bounds `1 ≤ mᵢ ≤ 6`, Coxeter number identity `1 + ∑ mᵢ = h`, Cartan-matrix dominance certificates `C *ᵥ m ≥ 0`, Katz–Morrison's six single-curve flop pairs `katzMorrisonPair` (`ℓ = 1, …, 6`), and finite-dimensionality of ADE preprojective algebras (`finiteDimensional_preprojectiveAlgebra_ade`).
2. **Proper transform of Weil divisors**: `properTransform` along a birational contraction `φ : X ⤏ Y` built via `WeilDivisor.pullback hφ.codimOneMap_injective`, together with additivity, compatibility with `SchemeRealWeilDivisor.birationalPushforward`, and identity law.
3. **Threefold flopping contractions and flops**: `IsThreefoldFloppingContraction`, `IsSingleCurveFloppingContraction`, and `IsThreefoldFlop` (with codimension-1 isomorphism, birational compatibility over `Spec R`, `ℚ`-Cartier condition, and relative nefness of proper transforms), plus `ℚ`-Cartier and numerical-triviality preservation and negative witnesses on `Spec k` and `ℙ¹_ℚ`.
4. **Reid's general elephant**: the base-change fiber product `reidGeneralElephant`, projections `reidGeneralElephantMap` and `reidGeneralElephantSlice`, universal property, and closed immersion.
5. **Toda's dimension formula**: `todaDimension`, `Icc 1 ℓ` reformulation, `∑ i²` lower bound, length-1 and length-2 specializations, and the `9 = 5 + 1 · 2²` witness.

**Main declarations**

- `AlgebraicGeometry.adeHighestRootLabel`, `AlgebraicGeometry.adeHighestRootLabel_bounds`, `AlgebraicGeometry.one_add_sum_adeHighestRootLabel_eq_coxeterNumber`, `AlgebraicGeometry.cartanMatrix_mulVec_adeHighestRootLabel_nonneg`, `AlgebraicGeometry.katzMorrisonPair`, `AlgebraicGeometry.adeHighestRootLabel_katzMorrisonPair`, `AlgebraicGeometry.finiteDimensional_preprojectiveAlgebra_ade`.
- `AlgebraicGeometry.properTransform`, `AlgebraicGeometry.toRealWeilDivisor_properTransform`, `AlgebraicGeometry.properTransform_id`.
- `AlgebraicGeometry.IsThreefoldFloppingContraction`, `AlgebraicGeometry.IsSingleCurveFloppingContraction`, `AlgebraicGeometry.IsThreefoldFlop`, `AlgebraicGeometry.IsThreefoldFlop.isQCartier_properTransform`, `AlgebraicGeometry.IsThreefoldFlop.isRelRNumericallyTrivial`, `AlgebraicGeometry.not_isThreefoldFlop_id_spec`, `AlgebraicGeometry.not_isThreefoldFlop_projectiveLine_id`.
- `AlgebraicGeometry.reidGeneralElephant`, `AlgebraicGeometry.reidGeneralElephantMap`, `AlgebraicGeometry.reidGeneralElephantSlice`, `AlgebraicGeometry.reidGeneralElephant_isPullback`, `AlgebraicGeometry.isClosedImmersion_reidGeneralElephantMap`.
- `AlgebraicGeometry.todaDimension`, `AlgebraicGeometry.todaDimension_eq_sum_Icc_one`, `AlgebraicGeometry.sum_sq_le_todaDimension`, `AlgebraicGeometry.todaDimension_nine_example`.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Kollár 1989](https://doi.org/10.1017/s0027763000001240), *Flops*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*


### Prime-Order Torsion Baskets and Prokhorov's Fano--Weil Index Bound

`PaperLib.AlgebraicGeometry.Threefold.ProkhorovBound.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Threefold/ProkhorovBound/Basic.lean) · 13 public theorems · 13 definitions · 824 lines

Combinatorial reachability elimination for prime-order Weil divisor class torsion baskets, Prokhorov's sharp Fano--Weil index bound $q_{\mathbb{Q}}(B) \le 4$ whenever $q_{\mathrm{W}}(B) \neq q_{\mathbb{Q}}(B)$, and scheme-level consequences for polarized projective threefolds:

1. Prime torsion orders on a Kawamata--Viehweg orbifold $\mathbb{Q}$-Fano basket lie in $\{2, 3, 5, 7\}$, with exact non-Cartier index multisets $\{7^3\}$ ($p = 7$) and $\{5^4\}$ or $\{5, 5, 10\}$ ($p = 5$).
2. Whenever $q_{\mathbb{Q}}(B) \ge 5$, one has $q_{\mathrm{W}}(B) = q_{\mathbb{Q}}(B)$, $\gcd(q_{\mathbb{Q}}(B), r(B)) = 1$, and $\gcd(q_{\mathbb{Q}}(B), |T|) = 1$.
3. On any polarized projective threefold $X$ over $K$, prime torsion orders in $\mathrm{im}(\iota)$ lie in $\{2, 3, 5, 7\}$ and $q_{\mathbb{Q}}(B) \ge 5$ forces $q_{\mathbb{Q}}(B)$-divisibility of $-[K_X]$ in $\mathrm{Cl}(X)$.

**Main declarations**

- `OrbifoldFanoBasket.IsKawamataViehweg.addOrderOf_mem_of_prime`, `OrbifoldFanoBasket.IsKawamataViehweg.addOrderOf_eq_of_prime`, `OrbifoldFanoBasket.IsKawamataViehweg.prime_mem_of_dvd_card`, `OrbifoldFanoBasket.IsKawamataViehweg.nonCartierSupport_r_of_addOrderOf_eq_seven`, `OrbifoldFanoBasket.IsKawamataViehweg.card_and_r_of_addOrderOf_eq_seven`, `OrbifoldFanoBasket.IsKawamataViehweg.nonCartierSupport_r_of_addOrderOf_eq_five`, `OrbifoldFanoBasket.IsKawamataViehweg.qQ_le_four_of_fanoWeilIndex_ne`, `OrbifoldFanoBasket.IsKawamataViehweg.fanoWeilIndex_eq_qQ_of_five_le`, `OrbifoldFanoBasket.IsKawamataViehweg.coprime_qQ_gorensteinIndex_of_five_le`, `OrbifoldFanoBasket.IsKawamataViehweg.coprime_qQ_card_of_five_le`.
- `WeilFanoPolarization.IsPolarized.addOrderOf_mem_of_mem_range_of_prime`, `WeilFanoPolarization.IsPolarized.exists_qQ_zsmul_eq_neg_canonical_of_five_le`, `WeilFanoPolarization.IsPolarized.qQ_le_four_of_not_exists_qQ_zsmul_eq_neg_canonicalClass`.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Debarre 2001](https://doi.org/10.1007/978-1-4757-5406-3), *Higher-Dimensional Algebraic Geometry*; [Prokhorov 2010](https://doi.org/10.4171/dm/316), *Q-Fano threefolds of large Fano index. I*; [Suzuki 2004](https://doi.org/10.1007/s00229-004-0442-4), *On Fano indices of ℚ-Fano 3-folds*


### Reid's Terminal Singularity Basket, Dedekind Sums, and Gorenstein Canonical Volumes

`PaperLib.AlgebraicGeometry.Threefold.ReidBasket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Threefold/ReidBasket.lean) · 73 public theorems · 12 definitions · 956 lines

Flags: 4 formalization caveats

This module develops Reid's terminal cyclic quotient singularity basket $\mathcal{B} = \{Q_i = \frac{1}{r_i}(1, -1, b_i)\}$ on projective terminal threefolds, unifying Dedekind-sum plurigenus corrections, Bogomolov–Miyaoka weights, Weil-divisor orbifold Riemann–Roch corrections, local Serre duality, universal subgroup torsion sums, and Reid's Gorenstein canonical volume theorem:

1. **Reid basket points and Dedekind-sum plurigenus corrections**: `ReidBasketPoint`, `ReidBasketPoint.IsWellFormed`, `ReidBasketPoint.stepContribution`, `ReidBasketPoint.plurigenusCorrection`, `ReidBasketPoint.IsWellFormed.plurigenusCorrection_self` ($l_Q(r) = \frac{r^2 - 1}{12}$), `ReidBasketPoint.IsWellFormed.plurigenusCorrection_add_r`, and `ReidBasketPoint.basketCorrection`.
2. **Bogomolov–Miyaoka weights, Weil-divisor corrections, Serre duality, and torsion sums**: `ReidBasketPoint.bmWeight`, `ReidBasketPoint.basketBmWeight`, `ReidBasketPoint.localModNat`, `ReidBasketPoint.weilCorrection`, `ReidBasketPoint.scaledWeilCorrection`, `ReidBasketPoint.IsWellFormed.stepContribution_sub_self`, `ReidBasketPoint.IsWellFormed.plurigenusCorrection_compl`, `ReidBasketPoint.IsWellFormed.weilCorrection_add_one_sub`, `ReidBasketPoint.IsWellFormed.weilCorrection_sub_b`, and `ReidBasketPoint.IsWellFormed.sum_weilCorrection_torsion`.
3. **Reid's orbifold canonical Euler characteristic and Gorenstein canonical volume theorem**: `reidOrbifoldEulerChar`, `IsMinimalTerminalPlurigenus`, `IsMinimalTerminalPlurigenus.exists_even_kx3_of_basket_nil` ($K^3 = 2 k$, $k \ge 1$), `IsMinimalTerminalPlurigenus.two_le_kx3_of_basket_nil` ($K^3 \ge 2$), non-empty basket forced by $K^3 < 2$, and concrete realizations matching $X_{10}$, $X_6$, and Iano-Fletcher's $X_{6, 8}$.

**Main declarations**

- `AlgebraicGeometry.ReidBasketPoint`, `AlgebraicGeometry.ReidBasketPoint.IsWellFormed`, `AlgebraicGeometry.ReidBasketPoint.stepContribution`, `AlgebraicGeometry.ReidBasketPoint.plurigenusCorrection`, `AlgebraicGeometry.ReidBasketPoint.basketCorrection`.
- `AlgebraicGeometry.ReidBasketPoint.IsWellFormed.plurigenusCorrection_self`, `AlgebraicGeometry.ReidBasketPoint.IsWellFormed.plurigenusCorrection_add_r`.
- `AlgebraicGeometry.ReidBasketPoint.bmWeight`, `AlgebraicGeometry.ReidBasketPoint.basketBmWeight`, `AlgebraicGeometry.ReidBasketPoint.localModNat`, `AlgebraicGeometry.ReidBasketPoint.weilCorrection`, `AlgebraicGeometry.ReidBasketPoint.scaledWeilCorrection`.
- `AlgebraicGeometry.ReidBasketPoint.IsWellFormed.weilCorrection_add_one_sub`, `AlgebraicGeometry.ReidBasketPoint.IsWellFormed.sum_weilCorrection_torsion`.
- `AlgebraicGeometry.reidOrbifoldEulerChar`, `AlgebraicGeometry.IsMinimalTerminalPlurigenus`, `AlgebraicGeometry.IsMinimalTerminalPlurigenus.exists_even_kx3_of_basket_nil`, `AlgebraicGeometry.IsMinimalTerminalPlurigenus.two_le_kx3_of_basket_nil`.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Debarre 2001](https://doi.org/10.1007/978-1-4757-5406-3), *Higher-Dimensional Algebraic Geometry*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Iano-Fletcher 2000](https://doi.org/10.1017/cbo9780511758942.005), *Working with weighted complete intersections*; [Chen & Chen 2010](https://doi.org/10.24033/asens.2124), *Explicit birational geometry of threefolds of general type, I*


### Weighted Projective Threefolds and Canonical Volume Bounds

`PaperLib.AlgebraicGeometry.Threefold.WeightedHypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Threefold/WeightedHypersurface.lean) · 132 public theorems · 50 definitions · 1,296 lines

Flags: 3 formalization caveats

Scheme-theoretic weighted projective spaces $\mathbb{P}_K(w)$, weighted monomial combinatorics with dynamic-programming enumeration, weighted hypersurface threefolds $X_d \subset \mathbb{P}_K(w_0, \dots, w_4)$, and codimension-$2$ weighted complete intersection threefolds $X_{d_1, d_2} \subset \mathbb{P}_K(w_0, \dots, w_5)$, with closed subscheme immersions, the Chen--Iano-Fletcher canonical volume bound, and extremal general-type and Fano models.

**Main declarations**

- `AlgebraicGeometry.weightedProjScheme`, `AlgebraicGeometry.weightedProjQuotientι`, `AlgebraicGeometry.weightedDegree`, `AlgebraicGeometry.weightedMonomialFinsetOfWeights`, `AlgebraicGeometry.weightedMonomialCount`, `AlgebraicGeometry.card_weightedMonomialFinsetOfWeights_eq_weightedMonomialCount`
- `AlgebraicGeometry.WeightedHypersurfaceThreefold`, `AlgebraicGeometry.WeightedHypersurfaceThreefold.IsWellFormed`, `AlgebraicGeometry.WeightedHypersurfaceThreefold.IsQuasiSmoothAtVertices`, `AlgebraicGeometry.WeightedHypersurfaceThreefold.two_mul_pg_sub_three_le_canonicalVolume`, `AlgebraicGeometry.WeightedHypersurfaceThreefold.two_le_canonicalVolume`, `AlgebraicGeometry.WeightedHypersurfaceThreefold.canonicalVolume_eq_two_iff`
- `AlgebraicGeometry.weightedHypersurfaceX10`, `AlgebraicGeometry.weightedHypersurfaceX6`, `AlgebraicGeometry.weightedHypersurfaceX12`, `AlgebraicGeometry.weightedFanoHypersurfaceX6`, `AlgebraicGeometry.weightedFanoHypersurfaceX10`, `AlgebraicGeometry.weightedFanoHypersurfaceX14`
- `AlgebraicGeometry.WeightedCompleteIntersectionThreefold`, `AlgebraicGeometry.weightedCompleteIntersectionX68`, `AlgebraicGeometry.weightedCompleteIntersectionX46`

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Dolgachev 1982](https://doi.org/10.1007/bfb0101508), *Weighted projective varieties*; [Iano-Fletcher 2000](https://doi.org/10.1017/cbo9780511758942.005), *Working with weighted complete intersections*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Chen & Chen 2010](https://doi.org/10.24033/asens.2124), *Explicit birational geometry of threefolds of general type, I*


