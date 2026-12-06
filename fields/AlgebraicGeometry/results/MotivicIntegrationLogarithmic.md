# Motivic Integration Logarithmic

Area `PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic` of DeepMind's PaperLib: 10 modules, 309 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LogMonoid/Barycentric` | 7 | Barycentric Star-Subdivision of the Open Positive Tropical Orthant |
| `LogMonoid/Basic` | 33 | Sharp, Integral, Saturated, Fine, and `fs` Logarithmic Monoids |
| `LogMonoid/Characteristic` | 23 | Characteristic Sharpening Quotient and Tropical Weight Duality |
| `LogStructure/BoundaryChart` | 15 | Boundary Pre-Logarithmic Charts of Relative Normal Crossings Pairs |
| `LogStructure/KatoLog` | 41 | Kato Logarithmic Structures, Logification, and Neat Charts |
| `MotivicRing/Basic` | 49 | The Grothendieck Ring of Finite-Type Schemes and Motivic Invariants |
| `MotivicRing/Lefschetz` | 13 | Affine Space, the Lefschetz Motive, Localization, and Torus Excision |
| `MotivicZeta/VolumePolynomial` | 22 | Denef–Loeser Polynomials, Cyclotomic Pole Cancellation, and Batyrev Stringy Euler Formula |
| `PointCount` | 22 | Finite-Field Rational-Point Realizations and Non-Degeneracy of Motivic Rings |
| `StratifiedInvariant` | 84 | Stratified Motivic Invariants, Piecewise-Trivial Fibrations, and Solid Echelon Towers |

### Barycentric Star-Subdivision of the Open Positive Tropical Orthant

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.LogMonoid.Barycentric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/LogMonoid/Barycentric.lean) · 7 public theorems · 1 definitions · 196 lines

This module provides the standalone combinatorial bijection `barycentricInteriorEquiv` decomposing strictly positive integer weight vectors `k : I → ℕ` on a nonempty finite index set `I` into their nonempty argmin stratum `S = {i : I | k i = min_j k j}`, their positive minimal coordinate `m = min_j k j > 0` along the barycentric ray `m • 1_I`, and their residual boundary vector `k' = k - m • 1_I` vanishing on `S` and strictly positive outside `S`.

**Main declarations**

- `barycentricInteriorEquiv`: barycentric star-subdivision equivalence decomposing `{k : I → ℕ // ∀ i, 0 < k i}` by argmin stratum, minimal ray multiplicity, and residual vector.
- `barycentricInteriorEquiv_symm_apply`, `barycentricInteriorEquiv_min_eq`, `barycentricInteriorEquiv_residual_apply`, `barycentricInteriorEquiv_min_add_residual`, `barycentricInteriorEquiv_min_le`, `mem_barycentricInteriorEquiv_support_iff`: simp and evaluation API for `barycentricInteriorEquiv`.
- `barycentricInteriorEquiv_finTwo_witness`: explicit `[Nontrivial]` decomposition witness on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Proves argmin-stratum support, minimal ray extraction, and residual decomposition identities for barycentricInteriorEquiv. (7 declarations; Ulirsch 2017; Bultot & Nicaise 2019; Ogus 2018)

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ulirsch 2017](https://doi.org/10.1112/plms.12031), *Functorial tropicalization of logarithmic schemes: the case of constant coefficients*; [Bultot & Nicaise 2019](https://doi.org/10.1007/s00209-019-02342-5), *Computing motivic zeta functions on log smooth models*


### Sharp, Integral, Saturated, Fine, and `fs` Logarithmic Monoids

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.LogMonoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/LogMonoid/Basic.lean) · 33 public theorems · 6 definitions · 474 lines

This module develops the foundational commutative-monoid theory of Kato–Ogus logarithmic geometry: sharp additive monoids (`AddMonoid.IsSharp`), Grothendieck-group integrality and saturation (`AddCommMonoid.IsSaturated`, `AddCommMonoid.IsFine`, `AddCommMonoid.IsFS`), the cuspidal numerical submonoid `⟨2, 3⟩ ≤ ℕ` (`AddCommMonoid.cuspidalSubmonoid`), and local monoid homomorphisms (`AddMonoidHom.IsLocalHom`).

**Main declarations**

- `AddMonoid.IsSharp`, `AddMonoid.isSharp_iff`, `AddMonoid.isSharp_iff_subsingleton_addUnits`, `AddMonoid.isSharp_iff_eq_zero_of_add_eq_zero`, `AddMonoid.not_isSharp_int`: sharp additive monoids, equivalent characterizations, product/submonoid closure, and `ℤ` non-sharpness witness.
- `AddCommMonoid.isCancelAdd_iff_injective_grothendieckOf`, `AddCommMonoid.IsSaturated`, `AddCommMonoid.isSaturated_iff_nsmul_add`, `AddCommMonoid.IsFine`, `AddCommMonoid.IsFS`, `AddCommMonoid.cuspidalSubmonoid`: integrality, saturation, fine/`fs` monoids, and the cuspidal non-saturated fine sharp submonoid `⟨2, 3⟩ ≤ ℕ`.
- `AddMonoidHom.IsLocalHom`, `AddMonoidHom.isLocalHom_iff`, `AddMonoidHom.isAddUnit_map_iff`, `AddMonoidHom.isLocalHom_iff_eq_zero`, `AddMonoidHom.isLocalHom_id_nat`, `AddMonoidHom.not_isLocalHom_zero_nat`: local additive monoid homomorphisms and basic witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Grothendieck-group injectivity and root-closure characterizations of integral and saturated monoids, non-saturation of &lt;2, 3>, and composition laws for local monoid homomorphisms. (33 declarations; Ogus 2018; Kato 1994; Olsson 2003)

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*; [Olsson 2003](https://doi.org/10.1016/j.ansens.2002.11.001), *Logarithmic geometry and algebraic stacks*


### Characteristic Sharpening Quotient and Tropical Weight Duality

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.LogMonoid.Characteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/LogMonoid/Characteristic.lean) · 23 public theorems · 7 definitions · 396 lines

This module constructs the characteristic sharpening quotient `P̅ = P ⧸ Pˣ` (`AddCommMonoid.unitCon`, `AddCommMonoid.CharacteristicMonoid`, `AddCommMonoid.toCharacteristic`) for any additive commutative monoid `P`, proves its functoriality (`AddCommMonoid.CharacteristicMonoid.map`), its adjoint universal property into sharp monoids (`AddCommMonoid.CharacteristicMonoid.liftEquiv`), its canonical isomorphism on sharp monoids (`AddCommMonoid.CharacteristicMonoid.ofSharpEquiv`), and inheritance of `IsCancelAdd`, `AddMonoid.FG`, `IsFine`, `IsSaturated`, and `IsFS` under sharpening. It also proves that `toCharacteristic P` is a local homomorphism (`AddMonoidHom.isLocalHom_toCharacteristic`) and establishes coordinate-weight duality on `Fin r → ℕ` (`AddMonoidHom.finNatWeightEquiv`) together with the interior tropical cone characterization (`AddMonoidHom.isLocalHom_finNatWeightEquiv_symm_iff`).

**Main declarations**

- `AddCommMonoid.unitCon`, `AddCommMonoid.CharacteristicMonoid`, `AddCommMonoid.toCharacteristic`, `AddCommMonoid.toCharacteristic_eq_iff`, `AddCommMonoid.toCharacteristic_eq_zero_iff`: sharpening congruence and quotient `P ⧸ Pˣ`.
- `AddCommMonoid.CharacteristicMonoid.map`, `AddCommMonoid.CharacteristicMonoid.liftEquiv`, `AddCommMonoid.CharacteristicMonoid.ofSharpEquiv`, `AddCommMonoid.isSharp_iff_bijective_toCharacteristic`: functoriality, universal property into sharp monoids, and sharpness characterization.
- `AddCommMonoid.instIsSharpCharacteristicMonoid`, `AddCommMonoid.instSubsingletonCharacteristicMonoidOfAddCommGroup`, `AddCommMonoid.nontrivial_characteristicMonoid_nat`, `AddCommMonoid.instIsCancelAddCharacteristicMonoid`, `AddCommMonoid.instFGCharacteristicMonoid`, `AddCommMonoid.instIsFineCharacteristicMonoid`, `AddCommMonoid.instIsSaturatedCharacteristicMonoid`, `AddCommMonoid.instIsFSCharacteristicMonoid`: structural inheritance under sharpening.
- `AddMonoidHom.isLocalHom_toCharacteristic`, `AddMonoidHom.finNatWeightEquiv`, `AddMonoidHom.isLocalHom_finNatWeightEquiv_symm_iff`, `AddMonoidHom.isLocalHom_iff_finNatWeightEquiv_pos`: locality of sharpening and coordinate-weight duality on `Fin r → ℕ`.

**Literature-linked results**

- *theorem, exact match* — Proves the universal adjunction into sharp monoids, preservation of integrality/saturation/fs properties under sharpening, and the strictly-positive weight characterization of local homomorphisms N^r -> N. (23 declarations; Ogus 2018; Ulirsch 2017; Kato 1994)

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ulirsch 2017](https://doi.org/10.1112/plms.12031), *Functorial tropicalization of logarithmic schemes: the case of constant coefficients*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*


### Boundary Pre-Logarithmic Charts of Relative Normal Crossings Pairs

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.LogStructure.BoundaryChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/LogStructure/BoundaryChart.lean) · 15 public theorems · 2 definitions · 266 lines

This module equips every relative algebraic normal crossings chart `c : TauCeti.SmoothPair.AlgebraicChart K σ I` with its canonical boundary pre-logarithmic chart `c.boundaryPreLog : Multiplicative (Fin c.r → ℕ) →* R`, sending an exponent tuple `m` to the boundary monomial `∏ i : Fin c.r, c.coord (X i) ^ m i`.

**Main declarations**

- `TauCeti.SmoothPair.AlgebraicChart.boundaryPreLog`, `TauCeti.SmoothPair.AlgebraicChart.boundaryPreLog_ones_eq_generator`, `TauCeti.SmoothPair.AlgebraicChart.boundaryPreLog_ones_mem_nonZeroDivisors`, `TauCeti.SmoothPair.AlgebraicChart.boundaryPreLog_map`, `TauCeti.SmoothPair.AlgebraicChart.boundaryPreLog_localize`: boundary pre-logarithmic charts of normal crossings pairs and their étale/localization functoriality.
- `TauCeti.SmoothPair.AlgebraicChart.isUnit_boundaryPreLog_modelAlgebraicChart_iff`, `TauCeti.SmoothPair.AlgebraicChart.isNeatChart_boundaryPreLog_modelAlgebraicChart`, `TauCeti.SmoothPair.AlgebraicChart.modelAlgebraicChartCharacteristicEquiv`: neatness and characteristic monoid computation on `modelAlgebraicChart K n r hr`.
- `TauCeti.SmoothPair.AlgebraicChart.isUnit_boundaryPreLog_localize_generator`, `TauCeti.SmoothPair.AlgebraicChart.not_isNeatChart_boundaryPreLog_localize_generator`, `TauCeti.SmoothPair.AlgebraicChart.subsingleton_characteristicMonoid_localize_generator`, `TauCeti.SmoothPair.AlgebraicChart.instSubsingletonCharacteristicMonoidLocalizeGenerator`: interior unit criterion, non-neatness witness for `0 < c.r`, and log-triviality on `Localization.Away c.generator`.

**Literature-linked results**

- *theorem, close match* — Proves compatibility of boundary pre-logarithmic charts with étale base change and localization, neatness on model coordinate charts, and interior log-triviality away from the boundary generator. (15 declarations; Ogus 2018; Kato 1994; Bultot & Nicaise 2019)

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*; [Bultot & Nicaise 2019](https://doi.org/10.1007/s00209-019-02342-5), *Computing motivic zeta functions on log smooth models*


### Kato Logarithmic Structures, Logification, and Neat Charts

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.LogStructure.KatoLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/LogStructure/KatoLog.lean) · 41 public theorems · 11 definitions · 671 lines

This module develops the ring-theoretic foundations of Kato's logarithmic geometry over arbitrary commutative multiplicative monoids and semirings, the universal logification pushout, neat and all-unit characteristic monoid criteria, and the univariate monomial pre-logarithmic structure on `A[X]`.

**Main declarations**

- `MonoidHom.IsLogStructure`, `MonoidHom.isLogStructure_iff_isUnit_and_bijective_unitsMap`, `MonoidHom.IsLogStructure.unitsEquiv`, `MonoidHom.isLogStructure_unitsCoeHom`: Kato logarithmic structures, unit-group characterization, and the trivial logarithmic structure `Rˣ →* R`.
- `MonoidHom.logifyCon`, `MonoidHom.Logification`, `MonoidHom.toLogification`, `MonoidHom.unitsToLogification`, `MonoidHom.logify`, `MonoidHom.isLogStructure_logify`, `MonoidHom.logifyLiftEquiv`: Kato logification quotient, structure morphism, and universal adjunction equivalence.
- `MonoidHom.IsNeatChart`, `MonoidHom.IsNeatChart.isSharp`, `MonoidHom.IsNeatChart.characteristicEquiv`, `MonoidHom.subsingleton_characteristicMonoid_logification_of_forall_isUnit`, `MonoidHom.not_isNeatChart_one`: neat chart isomorphism onto the characteristic monoid, all-units triviality, and a non-neatness witness on nontrivial monoids.
- `Polynomial.monomialPreLog`, `Polynomial.not_isLogStructure_monomialPreLog_int`, `Polynomial.isNeatChart_monomialPreLog`: univariate monomial pre-logarithmic structure `n ↦ X ^ n`, non-logarithmicity over `ℤ`, and neatness over nontrivial semirings.

**Literature-linked results**

- *theorem, exact match* — Proves unit-reflection characterizations of logarithmic structures, the universal adjunction of Kato logification, characteristic-monoid isomorphisms for neat charts, and non-logarithmicity of the monomial chart on Z[X]. (41 declarations; Ogus 2018; Olsson 2003; Kato 1994)

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Olsson 2003](https://doi.org/10.1016/j.ansens.2002.11.001), *Logarithmic geometry and algebraic stacks*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*


### The Grothendieck Ring of Finite-Type Schemes and Motivic Invariants

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.MotivicRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/MotivicRing/Basic.lean) · 49 public theorems · 14 definitions · 625 lines

This module constructs the category of schemes of finite type over an arbitrary base scheme $S$, the predicate of ring-valued motivic invariants, and the Grothendieck ring $K_0(\mathrm{Var}_S)$ together with its universal property:

- **Finite-type $S$-schemes and motivic invariants**: the category `FiniteTypeOver S` of morphisms `X ⟶ S` that are locally of finite type and quasi-compact (`MorphismProperty.Over`), equipped with canonical base, empty, and fiber-product objects, together with the predicate `IsMotivicInvariant` axiomatizing base normalization, empty-scheme vanishing, $S$-isomorphism invariance, closed-open scissor additivity, and fiber-product multiplicativity, plus negative witnesses over any nontrivial commutative ring.
- **Grothendieck ring and universal property**: the quotient ring `GrothendieckRing S` of `MvPolynomial (FiniteTypeOver S) ℤ` by `grothendieckIdeal S`, the class map `grothendieckClass`, and the equivalence `grothendieckRingLiftEquiv` identifying ring homomorphisms `GrothendieckRing S →+* R` with $R$-valued motivic invariants.

**Main declarations**

- `AlgebraicGeometry.isFiniteTypeMorphism`, `AlgebraicGeometry.FiniteTypeOver`, `AlgebraicGeometry.FiniteTypeOver.mk'`, `AlgebraicGeometry.FiniteTypeOver.base`, `AlgebraicGeometry.FiniteTypeOver.empty`, `AlgebraicGeometry.FiniteTypeOver.pullbackObj`: schemes of finite type over `S` and their standard constructors.
- `AlgebraicGeometry.IsMotivicInvariant`, `RingHom.comp_isMotivicInvariant`, `AlgebraicGeometry.not_isMotivicInvariant_zero`, `AlgebraicGeometry.not_isMotivicInvariant_const_one`, `AlgebraicGeometry.exists_not_isMotivicInvariant`: motivic invariants on `FiniteTypeOver S` valued in a commutative ring, functoriality along ring homomorphisms, and negative witnesses.
- `AlgebraicGeometry.grothendieckRelSet`, `AlgebraicGeometry.grothendieckIdeal`, `AlgebraicGeometry.GrothendieckRing`, `AlgebraicGeometry.grothendieckClass`, `AlgebraicGeometry.grothendieckRingLiftEquiv`: the Grothendieck ring $K_0(\mathrm{Var}_S)$ and its universal property.

**Literature-linked results**

- *theorem, exact match* — Proves scissor additivity and fiber-product multiplicativity in GrothendieckRing S and the universal bijection identifying ring homomorphisms out of GrothendieckRing S with motivic invariants. (49 declarations; Bittner 2004; Larsen & Lunts 2003; Craw 1999)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Bittner 2004](https://doi.org/10.1112/s0010437x03000617), *The universal Euler characteristic for varieties of characteristic zero*; [Larsen & Lunts 2003](https://doi.org/10.17323/1609-4514-2003-3-1-85-95), *Motivic Measures and Stable Birational Geometry*; [Craw 1999](https://doi.org/10.48550/arxiv.math/9911179), *An introduction to motivic integration*


### Affine Space, the Lefschetz Motive, Localization, and Torus Excision

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.MotivicRing.Lefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/MotivicRing/Lefschetz.lean) · 13 public theorems · 7 definitions · 380 lines

This module extends the Grothendieck ring $K_0(\mathrm{Var}_S)$ of finite-type $S$-schemes with relative affine spaces, the Lefschetz motive $\mathbb{L}_S = [\mathbb{A}^1_S]$, its localization $M_S = K_0(\mathrm{Var}_S)[\mathbb{L}_S^{-1}]$, the closed-open excision formula $[\mathbb{G}_{m, A}] = \mathbb{L}_{\mathrm{Spec}\,A} - 1$ for the multiplicative group over an affine base, and the coordinate-hyperplane stratification polynomial identity:

- **Relative affine spaces and the Lefschetz localization**: the finite-type $S$-scheme `FiniteTypeOver.affineSpace n S`, the zero-dimensional class identity `grothendieckClass_affineSpace_zero`, the Lefschetz class `lefschetzClass S`, the localized motivic ring `LocalizedMotivicRing S`, its extensionality principle `localizedMotivicRing_hom_ext`, and the explicit unit `localizedLefschetzUnit S`.
- **Algebraic torus excision and coordinate-hyperplane stratification**: closed-open excision on `Spec (Polynomial A)` decomposing $\mathbb{A}^1_{\mathrm{Spec}\,A}$ into the zero section $\mathrm{Spec}\,A$ and the multiplicative group `multiplicativeGroupOver A` to establish `lefschetzClass_spec_eq_one_add_multiplicativeGroupOver` and `grothendieckClass_multiplicativeGroupOver`, alongside `sum_pow_sub_one_stratification`.

**Main declarations**

- `AlgebraicGeometry.FiniteTypeOver.affineSpace`, `AlgebraicGeometry.grothendieckClass_affineSpace_zero`: relative affine $n$-space over `S` as a finite-type $S$-scheme and normalization $[\mathbb{A}^0_S] = 1$.
- `AlgebraicGeometry.lefschetzClass`, `AlgebraicGeometry.LocalizedMotivicRing`, `AlgebraicGeometry.localizedMotivicRing_hom_ext`, `AlgebraicGeometry.localizedLefschetzUnit`: the Lefschetz motive $\mathbb{L}_S$, the localized motivic ring $M_S$, and the invertible Lefschetz class in $M_S^\times$.
- `AlgebraicGeometry.multiplicativeGroupOver`, `AlgebraicGeometry.lefschetzClass_spec_eq_one_add_multiplicativeGroupOver`, `AlgebraicGeometry.grothendieckClass_multiplicativeGroupOver`, `AlgebraicGeometry.sum_pow_sub_one_stratification`: algebraic torus excision $[\mathbb{G}_{m, A}] = \mathbb{L}_{\mathrm{Spec}\,A} - 1$ and coordinate-hyperplane stratification identity.

**Literature-linked results**

- *theorem, exact match* — Proves normalization [A^0_S] = 1, closed-open torus excision [G_{m, A}] = L - 1, and the binomial stratification identity for powers of L. (13 declarations; Bittner 2004; Larsen & Lunts 2003; Craw 1999)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Bittner 2004](https://doi.org/10.1112/s0010437x03000617), *The universal Euler characteristic for varieties of characteristic zero*; [Larsen & Lunts 2003](https://doi.org/10.17323/1609-4514-2003-3-1-85-95), *Motivic Measures and Stable Birational Geometry*; [Craw 1999](https://doi.org/10.48550/arxiv.math/9911179), *An introduction to motivic integration*


### Denef–Loeser Polynomials, Cyclotomic Pole Cancellation, and Batyrev Stringy Euler Formula

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.MotivicZeta.VolumePolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/MotivicZeta/VolumePolynomial.lean) · 22 public theorems · 4 definitions · 353 lines

This module develops the polynomial and motivic-volume layer of logarithmic motivic integration over any commutative ring `R` equipped with a unit Lefschetz motive `L : Rˣ` and a finite index set `I` of simple normal crossings boundary components with divisor multiplicities `N : I → ℕ` and logarithmic discrepancies `ν : I → ℕ`:

**Main declarations**

- `Polynomial.denefLoeserDenominator`, `Polynomial.denefLoeserDenominator_def`, `Polynomial.eval_zero_denefLoeserDenominator`, `Polynomial.denefLoeserNumerator`, `Polynomial.denefLoeserNumerator_def`, `Polynomial.denefLoeserNumerator_eq_sum`, `Polynomial.degree_denefLoeserNumerator_le`, `Polynomial.natDegree_denefLoeserNumerator_le`: universal denominator `Δ_{N, ν}(T)` and cleared numerator `P_log(c, N, ν; T)` with degree bound `≤ ∑ i, N i`.
- `Polynomial.cyclotomicTower`, `Polynomial.cyclotomicTower_def`, `Polynomial.cyclotomicTower_zero`, `Polynomial.cyclotomicTower_one`, `Polynomial.cyclotomicTower_succ`, `Polynomial.cyclotomicTower_eval_one`, `Polynomial.sub_one_mul_cyclotomicTower`: cyclotomic projective-tower sum `Φ_n(L)` and its `(L - 1)`-factorization.
- `Polynomial.reducedLogVolumeNumerator`, `Polynomial.reducedLogVolumeNumerator_def`, `Polynomial.reducedLogVolumeNumerator_eq_sum`, `Polynomial.prod_pow_sub_one_eq`, `Polynomial.rawLogVolumeNumerator_eq_pow_sub_one_mul_reduced`, `Polynomial.prod_cyclotomicTower_eq_one`, `Polynomial.reducedLogVolumeNumerator_of_eq_one`, `Polynomial.reducedLogVolumeNumerator_one`, `Polynomial.prod_cast_pos_ne_zero`, `Polynomial.batyrev_stringy_euler_eq`, `Polynomial.exists_reducedLogVolumeNumerator_ne_zero`: universal cyclotomic `(L - 1)`-pole cancellation, pure smooth specialization, Batyrev's stringy Euler formula, and concrete non-vacuity witness.

**Literature-linked results**

- *theorem, exact match* — Proves numerator degree bounds, universal (L - 1)-pole cancellation into cyclotomic towers, and Batyrev's stringy Euler characteristic specialization at L = 1. (22 declarations; Batyrev 1997; Bultot & Nicaise 2019; Craw 1999)

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Batyrev 1997](https://doi.org/10.48550/arxiv.alg-geom/9711008), *Stringy Hodge numbers of varieties with Gorenstein canonical singularities*; [Bultot & Nicaise 2019](https://doi.org/10.1007/s00209-019-02342-5), *Computing motivic zeta functions on log smooth models*; [Craw 1999](https://doi.org/10.48550/arxiv.math/9911179), *An introduction to motivic integration*


### Finite-Field Rational-Point Realizations and Non-Degeneracy of Motivic Rings

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.PointCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/PointCount.lean) · 22 public theorems · 3 definitions · 643 lines

This module constructs finite-field rational-point counting realizations for the Grothendieck ring $K_0(\mathrm{Var}_{\mathrm{Spec}\,k})$ and the localized motivic ring $M_{\mathrm{Spec}\,k} = K_0(\mathrm{Var}_{\mathrm{Spec}\,k})[\mathbb{L}^{-1}]$, establishing their unconditional non-degeneracy and the distinctness of all powers of the Lefschetz motive:

- **Finiteness and motivic invariance of rational points**: for any commutative ring $k$, finite field $L$ over $k$, and finite-type $\mathrm{Spec}\,k$-scheme $X$, the set of $L$-rational points $\mathrm{Hom}_{\mathrm{Spec}\,k}(\mathrm{Spec}\,L, X)$ is finite (`finite_rationalPoints`), and counting $L$-rational points defines a $\mathbb{Z}$-valued motivic invariant (`isMotivicInvariant_numberOfRationalPoints`).
- **Point-counting ring homomorphisms**: `pointCountRingHom` is the unique ring homomorphism $K_0(\mathrm{Var}_{\mathrm{Spec}\,k}) \longrightarrow \mathbb{Z}$ sending $[X] \mapsto |X(L)|$ and $\mathbb{L}_{\mathrm{Spec}\,k} \mapsto |L| \ge 2$ (`two_le_card_of_finite_field`), and `localizedPointCountRingHom` is its unique extension $M_{\mathrm{Spec}\,k} \longrightarrow \mathbb{Q}$ sending $\mathbb{L}_{\mathrm{Spec}\,k}^{-1} \mapsto |L|^{-1}$.
- **Non-degeneracy and distinctness of Lefschetz powers**: whenever $k$ admits an algebra map to a finite field $L$ (in particular for every finite field $k$ and for $k = \mathbb{Z}$ via $\mathbb{F}_2$), both $K_0(\mathrm{Var}_{\mathrm{Spec}\,k})$ and $M_{\mathrm{Spec}\,k}$ are nontrivial commutative rings in which all natural powers $\mathbb{L}^d$ ($d \in \mathbb{N}$) and all integer powers $\mathbb{L}^m$ ($m \in \mathbb{Z}$) are pairwise distinct.

**Main declarations**

- `AlgebraicGeometry.finite_rationalPoints`, `AlgebraicGeometry.isMotivicInvariant_numberOfRationalPoints`: finiteness and motivic invariance of $L$-rational point counts on `FiniteTypeOver (Spec (.of k))`.
- `AlgebraicGeometry.pointCountRingHom`, `AlgebraicGeometry.pointCountRingHom_unique`, `AlgebraicGeometry.two_le_card_of_finite_field`, `AlgebraicGeometry.localizedPointCountRingHom`, `AlgebraicGeometry.localizedPointCountRingHom_unique`: finite-field point-counting ring homomorphisms into $\mathbb{Z}$ and $\mathbb{Q}$ and their uniqueness.
- `AlgebraicGeometry.nontrivial_grothendieckRing_of_finite_field`, `AlgebraicGeometry.nontrivial_localizedMotivicRing_of_finite_field`, `AlgebraicGeometry.injective_lefschetzClass_pow`, `AlgebraicGeometry.injective_localizedLefschetzUnit_zpow`, `AlgebraicGeometry.injective_val_localizedLefschetzUnit_zpow`: non-degeneracy and injectivity of natural and integer powers of the Lefschetz motive.
- `AlgebraicGeometry.instNontrivialGrothendieckRingOfFiniteField`, `AlgebraicGeometry.instNontrivialLocalizedMotivicRingOfFiniteField`, `AlgebraicGeometry.instNontrivialGrothendieckRingSpecInt`, `AlgebraicGeometry.instNontrivialLocalizedMotivicRingSpecInt`, `AlgebraicGeometry.instNontrivialGrothendieckRingSpecULiftInt`, `AlgebraicGeometry.instNontrivialLocalizedMotivicRingSpecULiftInt`, `AlgebraicGeometry.exists_isMotivicInvariant_specInt`: `Nontrivial` instances over finite fields and $\mathrm{Spec}\,\mathbb{Z}$, and positive non-vacuity witness for `IsMotivicInvariant`.

**Literature-linked results**

- *theorem, close match* — Proves finiteness and scissor/pullback motivic invariance of L-rational point counts, uniqueness of the point-counting homomorphisms, non-degeneracy of Grothendieck and localized motivic rings, and injectivity of Lefschetz powers. (22 declarations; Larsen & Lunts 2003; Bittner 2004)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Larsen & Lunts 2003](https://doi.org/10.17323/1609-4514-2003-3-1-85-95), *Motivic Measures and Stable Birational Geometry*; [Bittner 2004](https://doi.org/10.1112/s0010437x03000617), *The universal Euler characteristic for varieties of characteristic zero*


### Stratified Motivic Invariants, Piecewise-Trivial Fibrations, and Solid Echelon Towers

`PaperLib.AlgebraicGeometry.MotivicIntegrationLogarithmic.StratifiedInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MotivicIntegrationLogarithmic/StratifiedInvariant.lean) · 84 public theorems · 24 definitions · 1,465 lines

Stratified motivic invariants, genuine geometric stratifications, piecewise-trivial fibrations, and solid echelon towers on finite-type $S$-schemes:

- **Grothendieck-ring sum decompositions vs. geometric stratifications**: `HasGrothendieckSum` records $[X] = \sum_i [X_i]$ in $K_0(\mathrm{Var}_S)$, whereas `IsLocallyClosedStratification` requires actual locally closed immersions $\iota_i : X_i \hookrightarrow X$ over $S$ partitioning $X$, and `ClosedFiltration` / `IsClosedFiltrationStratification` package descending closed chains $X \cong X_0 \supseteq \cdots \supseteq X_{m + 1} = \varnothing$ of open-closed scissor decompositions (`IsScissorDecomposition`).
- **Piecewise-trivial fibrations**: `IsPiecewiseTrivialOver f F` for an actual $S$-morphism $f : X \longrightarrow Y$ asserts that $Y$ admits a `ClosedFiltration` over whose locally closed strata $Y_j \hookrightarrow Y$ the base changes $X \times_Y Y_j$ are isomorphic over $Y_j$ to $Y_j \times_S F$; pulling back the filtration along $f$ yields `[X] = [Y] * [F]` and open subfibration multiplicativity `[U] = [Y] * [F_U]`.
- **Stratified motivic polynomials**: `stratifiedGrothendieckPoly` and `stratifiedMotivicPoly H` ($\sum_i H([X_i]) y^{d(i)} \in A[y]$), specializing to depth $0$ at $y = 0$ and $H([X])$ at $y = 1$, with fiber-product multiplicativity and `grothendieckRingLiftEquiv` compatibility.
- **Solid echelon towers & affine operators**: `IsSolidEchelonStep`, `IsSolidEchelonTower`, `affineEchelonOp` ($P \mapsto (a_0 + b_0 y) P + (a_1 y + b_1 y^2) \partial_y P$), conjugation `mul_X_affineEchelonOp`, and unique tower realization `affineEchelonSeq`.
- **Geometric realizations & witnesses**: projective cellular decompositions of $\mathbb{P}^n_K$, coordinate-hyperplane tower $\mathbb{A}^n_{\mathrm{Spec}\,A}$ with $((\mathbb{L} - 1) + y)^n$, and nontrivial witnesses.

**Main declarations**

- `PaperLib.AlgebraicGeometry.HasGrothendieckSum`, `PaperLib.AlgebraicGeometry.IsLocallyClosedStratification`, `PaperLib.AlgebraicGeometry.ClosedFiltration`, `PaperLib.AlgebraicGeometry.IsClosedFiltrationStratification`, `PaperLib.AlgebraicGeometry.IsPiecewiseTrivialOver`, `PaperLib.AlgebraicGeometry.grothendieckClass_open_eq_mul_of_piecewiseTrivial`, `PaperLib.AlgebraicGeometry.stratifiedGrothendieckPoly`, `PaperLib.AlgebraicGeometry.stratifiedMotivicPoly`, `PaperLib.AlgebraicGeometry.stratifiedMotivicPoly_pullbackObj`, `PaperLib.AlgebraicGeometry.affineEchelonOp`, `PaperLib.AlgebraicGeometry.mul_X_affineEchelonOp`, `PaperLib.AlgebraicGeometry.IsSolidEchelonStep`, `PaperLib.AlgebraicGeometry.isSolidEchelonStep_of_fiberwise`, `PaperLib.AlgebraicGeometry.isSolidEchelonStep_of_scissor_decomposition`, `PaperLib.AlgebraicGeometry.isSolidEchelonStep_affine_iff`, `PaperLib.AlgebraicGeometry.affineEchelonSeq`, `PaperLib.AlgebraicGeometry.IsSolidEchelonTower`, `PaperLib.AlgebraicGeometry.IsSolidEchelonTower.stratifiedMotivicPoly_eq_affineEchelonSeq`, `PaperLib.AlgebraicGeometry.projectiveCellularStrata`, `PaperLib.AlgebraicGeometry.hasGrothendieckSum_projectiveSpace`, `PaperLib.AlgebraicGeometry.coordHyperplaneStrata`, `PaperLib.AlgebraicGeometry.isSolidEchelonTower_coordHyperplane`, `PaperLib.AlgebraicGeometry.exists_not_isSolidEchelonStep`, `PaperLib.AlgebraicGeometry.exists_not_isSolidEchelonTower`.

**Literature-linked results**

- *theorem, close match* — Proves stability and telescoping of locally closed stratifications and closed filtrations, pullback fiber multiplicativity on piecewise-trivial morphisms, pullback multiplicativity of stratified motivic polynomials, affine echelon tower recurrences, and cellular projective/hyperplane evaluations with non-vacuity witnesses. (84 declarations; Bittner 2004; Larsen & Lunts 2003)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Bittner 2004](https://doi.org/10.1112/s0010437x03000617), *The universal Euler characteristic for varieties of characteristic zero*; [Larsen & Lunts 2003](https://doi.org/10.17323/1609-4514-2003-3-1-85-95), *Motivic Measures and Stable Birational Geometry*


