# Prismatization

Area `PaperLib.AlgebraicGeometry.Prismatization` of DeepMind's PaperLib: 7 modules, 467 public theorems, 189 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CartierWittDivisor` | 92 | Cartier–Witt Divisors and the Hodge–Tate Locus |
| `DeltaRing` | 69 | `δ`-Rings, Joyal's `W₂`-Section Theorem, and Distinguished Elements |
| `Functor` | 94 | The Prismatization Functor, Hodge–Tate Specialization, de Rham Map, and Prismatic Atlas |
| `Prism` | 37 | Bhatt–Scholze Prisms, Orientability, and Crystalline Prisms |
| `ReesFiltration` | 86 | Rees Filtrations, Five-Lemma Induction, and Pullback-Square Criteria |
| `WeylSen` | 58 | Sen Operators, Graded Weyl Modules, and Fibre Comparison |
| `WittCofree` | 31 | Witt Vectors as Cofree `δ`-Rings and Joyal's Adjunction |

### Cartier–Witt Divisors and the Hodge–Tate Locus

`PaperLib.AlgebraicGeometry.Prismatization.CartierWittDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Prismatization/CartierWittDivisor.lean) · 92 public theorems · 32 definitions · 1,120 lines

Universal Frobenius and Verschiebung identities on `p`-typical Witt vectors, the unit criterion over `(p : R) ∈ Ideal.jacobson ⊥`, generalized Cartier divisors, Cartier–Witt divisors, base change, the Bhatt–Lurie `p`-nilpotence theorem for Cartier–Witt quotients, and the Hodge–Tate locus together with the automorphism group of the de Rham point in characteristic `p`.

**Main declarations**

- `WittVector.frobenius_teichmuller_eq_pow`, `WittVector.verschiebung_mul_verschiebung`, `WittVector.verschiebung_pow_p`, `WittVector.natCast_p_coeff_zero`, `WittVector.natCast_p_coeff_one`, `WittVector.isUnit_iff_isUnit_coeff_zero_of_mem_jacobson`, `WittVector.isUnit_iff_isUnit_coeff_zero_of_isNilpotent`
- `AlgebraicGeometry.GeneralizedCartierDivisor`, `AlgebraicGeometry.GeneralizedCartierDivisor.Equiv`
- `AlgebraicGeometry.GeneralizedCartierDivisor.baseChange`, `AlgebraicGeometry.GeneralizedCartierDivisor.quotientMap`
- `AlgebraicGeometry.GeneralizedCartierDivisor.IsCartierWitt`, `AlgebraicGeometry.CartierWittDivisor`, `AlgebraicGeometry.CartierWittDivisor.deRham`, `AlgebraicGeometry.CartierWittDivisor.isNilpotent_natCast_p_quotientRing`
- `AlgebraicGeometry.CartierWittDivisor.IsHodgeTate`, `AlgebraicGeometry.CartierWittDivisor.hodgeTateAugmentation`, `AlgebraicGeometry.CartierWittDivisor.deRhamQuotientEquiv`, `AlgebraicGeometry.CartierWittDivisor.autDeRhamEquiv`, `AlgebraicGeometry.CartierWittDivisor.autDeRhamMulEquiv`

**Literature-linked results**

- *theorem, exact match* — Witt Verschiebung identities and unit criterion modulo Jacobson radical, p-nilpotence of Cartier-Witt quotient rings, de Rham quotient isomorphism W(R)/(p) ≅ R/(p), and F-fixed unit automorphisms. (95 declarations; Bhatt & Scholze 2022; Drinfeld 2024; Serre 1979)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Buium 2005](https://doi.org/10.1090/surv/118), *Arithmetic Differential Equations*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Drinfeld 2024](https://doi.org/10.1007/s00029-024-00937-3), *Prismatization*; [Anschütz & Le Bras 2023](https://doi.org/10.1017/fmp.2022.22), *Prismatic Dieudonné Theory*


### `δ`-Rings, Joyal's `W₂`-Section Theorem, and Distinguished Elements

`PaperLib.AlgebraicGeometry.Prismatization.DeltaRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Prismatization/DeltaRing.lean) · 69 public theorems · 25 definitions · 858 lines

A `δ`-ring (`DeltaRing p A`) at a prime `p` is a commutative ring `A` with a `p`-derivation `δ : A → A` whose map `φ(x) = x ^ p + p * δ(x)` is a ring endomorphism lifting Frobenius mod `p`.

**Main declarations**

- `DeltaRing.carry`, `DeltaRing`, `DeltaRing.delta`, `DeltaRing.frobeniusLift`, `DeltaRing.compatSubring`, `DeltaRing.ofFrobeniusLift`, `DeltaRing.ofFrobeniusLiftExists`, `DeltaRing.ext_of_isSMulRegular`, `DeltaRing.instInt`.
- `DeltaRingHom` (`A →δ[p] B`), `DeltaRingEquiv` (`A ≃δ[p] B`), `FreeDeltaRing`, `FreeDeltaRing.liftEquiv`, `DeltaRing.frobeniusLift_delta`.
- `DeltaRing.wittTwoSection`, `DeltaRing.ofWittTwoSection`, `DeltaRing.equivWittTwoSection`.
- `DeltaRing.IsDistinguished`, `DeltaRing.isDistinguished_iff_p_mem_span`, `DeltaRing.isDistinguished_mul_of_isUnit_iff`, `DeltaRing.isDistinguished_natCast_p`.

**Literature-linked results**

- *theorem, exact match* — Binomial carry identities, uniqueness of δ on p-torsion-free rings, universal property of FreeDeltaRing, bijection between δ-ring structures and W_2-sections, and distinguished element criteria. (80 declarations; Bhatt & Scholze 2022; Buium 2005; Borger 2011)

**Sources**: [Buium 2005](https://doi.org/10.1090/surv/118), *Arithmetic Differential Equations*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*


### The Prismatization Functor, Hodge–Tate Specialization, de Rham Map, and Prismatic Atlas

`PaperLib.AlgebraicGeometry.Prismatization.Functor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Prismatization/Functor.lean) · 94 public theorems · 35 definitions · 1,098 lines

The Bhatt–Lurie / Drinfeld prismatization functor `X^△(R)` of schemes and affine formal schemes `Spf(A₀)^△(R)` (as groupoids, canonically equivalent on `Spec(A₁)`), its Hodge–Tate fiber `X̄^△(R)`, Hodge–Tate specialization `π_{X, HT}` and section `s_{X, HT}` over perfect `𝔽_p`-algebras, the de Rham nil-thickening `W(R)/pW(R) ↠ R/pR` and prime-spectrum homeomorphism, the de Rham section `ρ_{X, dR}`, and the prismatic atlas map from Bhatt–Scholze prisms `(A, I)` into `WCart(R)` and prismatization.

**Main declarations**

- `AlgebraicGeometry.Scheme.PrismatizationPoint`, `AlgebraicGeometry.Scheme.PrismatizationPoint.Equiv`, `AlgebraicGeometry.FormalPrismatizationPoint`, `AlgebraicGeometry.FormalPrismatizationPoint.Equiv`, `AlgebraicGeometry.FormalPrismatizationPoint.Equiv.equivSchemePrismatizationEquiv`, `AlgebraicGeometry.Scheme.HodgeTatePrismatizationPoint`
- `AlgebraicGeometry.Scheme.PrismatizationPoint.hodgeTateSpecialization`, `AlgebraicGeometry.Scheme.hodgeTateSection`, `AlgebraicGeometry.Scheme.deRhamSection`
- `WittVector.quotientNatCastToQuotient`, `WittVector.primeSpectrumQuotientNatCastHomeomorph`
- `IsPrism.atlasCartierWittDivisor`, `IsPrism.atlasQuotientHom`, `IsPrism.atlasFormalPrismatizationPoint`, `IsPrism.atlasSchemePrismatizationPoint`

**Literature-linked results**

- *theorem, close match* — Nil-thickening homeomorphism Spec(R/pR) ≅ Spec(W(R)/pW(R)), groupoid functoriality and formal-to-scheme equivalence of prismatization, Hodge-Tate/de Rham sections, and prismatic atlas compatibility. (96 declarations; Bhatt & Scholze 2022; Bhatt & Scholze 2023; Anschütz & Le Bras 2023)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Buium 2005](https://doi.org/10.1090/surv/118), *Arithmetic Differential Equations*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Bhatt & Scholze 2023](https://doi.org/10.4310/cjm.2023.v11.n2.a3), *Prismatic F-crystals and crystalline Galois representations*; [Anschütz & Le Bras 2023](https://doi.org/10.1017/fmp.2022.22), *Prismatic Dieudonné Theory*


### Bhatt–Scholze Prisms, Orientability, and Crystalline Prisms

`PaperLib.AlgebraicGeometry.Prismatization.Prism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Prismatization/Prism.lean) · 37 public theorems · 9 definitions · 574 lines

Following Bhatt and Scholze, a *prism* at a prime `p` is a `δ`-ring `A` together with an invertible ideal `I ⊆ A` such that `A` is derived `(p, I)`-complete and `p ∈ I ⊔ Ideal.map (DeltaRing.frobeniusLift p) I`. We establish the inclusion of derived-complete ideals in the Jacobson radical, bounded `p^∞`-torsion, the structure and orientation uniqueness of orientable prisms, and crystalline prisms `(A, (p))` (including Witt vectors `𝕎 k` of perfect `𝔽_p`-algebras).

**Main declarations**

- `TauCeti.IsDerivedComplete.le_jacobson_bot`: if `R` is derived `I`-complete, then `I ≤ Ideal.jacobson ⊥`.
- `Module.HasBoundedPTorsion`: bounded `p^∞`-torsion predicate `∃ N, M[p^∞] = M[p^N]`, with torsion-free/bounded-exponent constructors, equivalence invariance, and `[Nontrivial]` witnesses.
- `Ideal.mem_nonZeroDivisors_iff_invertible_span`: a principal ideal `(d)` is an invertible `A`-module if and only if `d ∈ nonZeroDivisors A`.
- `IsPrism`, `IsBoundedPrism`, `IsOrientablePrism`, `IsCrystallinePrism`, `PrismHom`: Bhatt–Scholze prisms, bounded/orientable/crystalline specializations, and bundled prism morphisms.
- `isPrism_span_singleton_iff`, `IsPrism.span_singleton_eq_iff_existsUnique_unit_mul`: orientable prism criterion via distinguished elements and orientation uniqueness up to `Aˣ`.
- `IsPrism.of_crystalline`, `IsPrism.algebraZModQuotientSpanP`, `WittVector.instIsBoundedPrismSpanP`: crystalline prisms `(A, (p))` over `p`-torsion-free derived `(p)`-complete `δ`-rings, their `𝔽_p`-algebra Hodge–Tate quotients, and Witt vector prisms `𝕎 k`.

**Literature-linked results**

- *theorem, exact match* — Inclusion of derived-complete ideals in the Jacobson radical, invertibility of principal ideals generated by nonzerodivisors, distinguished-element criterion and unit uniqueness for orientable prisms, and Witt crystalline prisms. (45 declarations; Bhatt & Scholze 2022; Anschütz & Le Bras 2023; Eisenbud 1995)

**Sources**: [Buium 2005](https://doi.org/10.1090/surv/118), *Arithmetic Differential Equations*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Anschütz & Le Bras 2023](https://doi.org/10.1017/fmp.2022.22), *Prismatic Dieudonné Theory*


### Rees Filtrations, Five-Lemma Induction, and Pullback-Square Criteria

`PaperLib.AlgebraicGeometry.Prismatization.ReesFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Prismatization/ReesFiltration.lean) · 86 public theorems · 52 definitions · 1,341 lines

Quasi-coherent modules on `𝔸¹_- / 𝔾_m` and `𝔸¹_+ / 𝔾_m` via the Rees equivalence (`DecreasingFiltration`, `IncreasingFiltration`), twisting, sign reversal (`i ↦ -i`), filtered linear maps, five-lemma induction, pullback-square criteria, and arithmetic invertibility.

**Main declarations**

- `DecreasingFiltration`, `stepIter`, `stepLe`, `ofSubmodules`, `gradedPiece`, `twist`, `twistGradedPieceEquiv`, `quotientAt`, `pieceQuotient`, `pieceQuotientEquivQuotientAt`, `IncreasingFiltration`, `HasLowerBound`, `HasLowerBound.twist`, `toIncreasing`, `toDecreasing`, `IncreasingFiltration.colimit_ext`.
- `FilteredLinearMap`, `FilteredLinearMap.gradedMap`, `FilteredLinearMap.quotientMap`, `FilteredLinearMap.pieceQuotientMap`, `FilteredLinearMap.bijective_pieceQuotientMap_of_gradedMap_bijective`, `FilteredLinearMap.bijective_quotientMap_of_gradedMap_bijective`.
- `IncFilteredLinearMap`, `IncFilteredLinearMap.gradedMap`, `IncFilteredLinearMap.colimitMap`, `IncFilteredLinearMap.twist`, `IncFilteredLinearMap.bijective_map_of_gradedMap_bijective`, `IncFilteredLinearMap.bijective_colimitMap_of_bijective_map`, `IncFilteredLinearMap.bijective_colimitMap_of_gradedMap_bijective`.
- `LinearMap.squarePullback`, `LinearMap.squareToPullback`, `LinearMap.squareQuotientMap`, `LinearMap.isPullback_iff_quotient_injective`, `LinearMap.isPullback_iff_quotient_bijective`, `FilteredLinearMap.pullbackEquivOfQuotientBijective`, `FilteredLinearMap.pullbackEquivOfGradedBijective`, `isUnit_neg_intCast_of_algebra_rat`, `isUnit_neg_intCast_of_coprime_prime`, and `[Nontrivial]` witnesses (`ℤ`, `ℚ`, `ZMod p`).

**Literature-linked results**

- *theorem, close match* — Equivalence between decreasing and increasing filtrations, inductive five-lemma transfer from graded bijectivity to truncated quotients and colimits, and quotient criteria for pullback squares. (86 declarations; Simpson 1997; Bhatt & Scholze 2022; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Simpson 1997](https://doi.org/10.1090/pspum/062.2/1492538), *The Hodge filtration on nonabelian cohomology*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Sen Operators, Graded Weyl Modules, and Fibre Comparison

`PaperLib.AlgebraicGeometry.Prismatization.WeylSen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Prismatization/WeylSen.lean) · 58 public theorems · 28 definitions · 1,405 lines

This module develops the algebraic infrastructure of Sen operators on $B\mathbb{G}_m^{\sharp}$ and graded Weyl modules on $(\mathbb{Z}_p^{\mathcal{N}})_{t=0}$:

1. **Sen modules and Breuil–Kisin twists (`SenModule`)**: an $R$-module equipped with a Sen endomorphism $\Theta$, the $p$-adic local nilpotence condition `SenModule.IsLocallyNilpotentModP` on $\Theta^p - \Theta$ modulo $p$, Breuil–Kisin twists `SenModule.twist`, twist-invariance for prime $p$, and rank-one twists `SenModule.trivialTwist`.
2. **Iterated divided-power Leibniz–Weyl equivalence and divided-power coactions**: over any commutative ring $R$, $D u - u D = 1$ in $\mathrm{End}_R(M)$ is equivalent (`weyl_iff_leibniz_pow`) to the iterated Leibniz identity, bridges to single-variable `IsWeylPair` and `WeylAlgebra R Unit`, and locally nilpotent $D$ induces a counital, coassociative divided-power coaction `dpCoaction` of `DividedPowerAlgebra R R` on $M$.
3. **Graded Weyl modules (`FilteredWeylModule`)**: $\mathbb{Z}$-graded $R$-modules with operators $u_i, D_i$ satisfying $D_{i+1} u_i - u_{i-1} D_i = \mathrm{id}$, direct-sum `WeylAlgebra R Unit` action and Euler shifts, degree shifts `twist`, Sen operators $\Theta_i = u_{i-1} D_i - i$, associated graded scalar action $-i$, inductive Sen invertibility (`bijective_senOp_of_lowerBound`), Sen operator uniqueness (`injective_senOp_add_intCast_of_lowerBound`, `eq_zero_of_comm_D_of_mem_range_uIn`, `eq_senOp_of_comm_D_of_graded_eq`), the $3 \times 3$ fibre comparison (`bijective_kerDToGraded_of_bijective_senOp_neg_one`, `kerSenNegOneEquiv`, `cokerSenNegOneEquiv`), and sharp `[Nontrivial]` polynomial witnesses.

**Main declarations**

- `AlgebraicGeometry.SenModule`, `AlgebraicGeometry.SenModule.IsLocallyNilpotentModP`, `AlgebraicGeometry.SenModule.twist`, `AlgebraicGeometry.SenModule.trivialTwist`, `AlgebraicGeometry.SenModule.IsLocallyNilpotentModP.twist`
- `AlgebraicGeometry.weyl_iff_leibniz_pow`, `AlgebraicGeometry.weyl_iff_isWeylPair_unit`, `AlgebraicGeometry.weylAlgebraUnitHom`, `AlgebraicGeometry.dpCoaction`, `AlgebraicGeometry.dpCoaction_counital`, `AlgebraicGeometry.dpCoaction_coassoc`
- `AlgebraicGeometry.FilteredWeylModule`, `AlgebraicGeometry.FilteredWeylModule.totalModule`, `AlgebraicGeometry.FilteredWeylModule.totalU`, `AlgebraicGeometry.FilteredWeylModule.totalD`, `AlgebraicGeometry.FilteredWeylModule.isWeylPair_total`, `AlgebraicGeometry.FilteredWeylModule.weylAlgebraHom`, `AlgebraicGeometry.FilteredWeylModule.twist`, `AlgebraicGeometry.FilteredWeylModule.senOp`, `AlgebraicGeometry.FilteredWeylModule.gradedPiece`, `AlgebraicGeometry.FilteredWeylModule.gradedSenOp`, `AlgebraicGeometry.FilteredWeylModule.bijective_senOp_of_lowerBound`, `AlgebraicGeometry.FilteredWeylModule.injective_senOp_add_intCast_of_lowerBound`, `AlgebraicGeometry.FilteredWeylModule.eq_zero_of_comm_D_of_mem_range_uIn`, `AlgebraicGeometry.FilteredWeylModule.eq_senOp_of_comm_D_of_graded_eq`, `AlgebraicGeometry.FilteredWeylModule.kerDToGraded`, `AlgebraicGeometry.FilteredWeylModule.bijective_kerDToGraded_of_bijective_senOp_neg_one`, `AlgebraicGeometry.FilteredWeylModule.kerSenNegOneEquiv`, `AlgebraicGeometry.FilteredWeylModule.cokerSenNegOneEquiv`, `AlgebraicGeometry.FilteredWeylModule.polyModule`

**Literature-linked results**

- *theorem, close match* — Mod-p local nilpotence preservation under twists, iterated Leibniz-Weyl equivalence, counital/coassociative divided-power coaction, inductive Sen bijectivity, and kernel/cokernel comparison at Θ_{-1}. (60 declarations; Sen 1973; Bhatt & Scholze 2023; Bhatt & Scholze 2022)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Buium 2005](https://doi.org/10.1090/surv/118), *Arithmetic Differential Equations*; [Sen 1973](https://doi.org/10.2307/1970879), *Lie Algebras of Galois Groups Arising from Hodge-Tate Modules*; [Bhatt & Scholze 2023](https://doi.org/10.4310/cjm.2023.v11.n2.a3), *Prismatic F-crystals and crystalline Galois representations*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Witt Vectors as Cofree `δ`-Rings and Joyal's Adjunction

`PaperLib.AlgebraicGeometry.Prismatization.WittCofree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Prismatization/WittCofree.lean) · 31 public theorems · 8 definitions · 609 lines

Joyal's explicit `p`-derivation `wittDelta` on `p`-typical Witt vectors `WittVector p R` over an arbitrary commutative ring `R`, the canonical `DeltaRing p (WittVector p R)` instance whose Frobenius lift equals `WittVector.frobenius`, functoriality of `WittVector.map` as a bundled `δ`-ring homomorphism, and Joyal's cofree `δ`-ring adjunction `(A →δ[p] WittVector p R) ≃ (A →+* R)` along `WittVector.constantCoeff` together with the ghost coordinate formula `ghostComponent n (deltaLift p f a) = f ((frobeniusLift p)^[n] a)` and the Witt comonad comultiplication `wittDeltaComul`.

**Main declarations**

- `WittVector.wittDelta`, `WittVector.frobenius_eq_pow_add_p_mul_wittDelta`, `WittVector.map_wittDelta`, `WittVector.instDeltaRing`
- `WittVector.frobeniusLift_eq_frobenius`, `WittVector.delta_coeff_zero`, `WittVector.deltaRing_isDistinguished_iff`
- `WittVector.mapDeltaRingHom`, `WittVector.deltaLift`, `WittVector.deltaLiftEquiv`, `WittVector.ghostComponent_deltaLift`, `WittVector.wittDeltaComul`

**Literature-linked results**

- *theorem, exact match* — Identity φ(x) = x^p + p δ(x) on W(R), naturality of wittDelta, Joyal's adjunction Hom_δ(A, W(R)) ≃ Hom_Ring(A, R), ghost formula w_n(deltaLift f a) = f(φ^n a), and comonad laws. (32 declarations; Borger 2011; Borger 2010; Bhatt & Scholze 2022; Buium 2005)

**Sources**: [Buium 2005](https://doi.org/10.1090/surv/118), *Arithmetic Differential Equations*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*; [Borger 2010](https://doi.org/10.1007/s00208-010-0608-1), *The basic geometry of Witt vectors. II: Spaces*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


