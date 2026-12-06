# Finite Etale

Area `PaperLib.AlgebraicGeometry.FiniteEtale` of DeepMind's PaperLib: 13 modules, 267 public theorems, 102 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArithmeticAffineSpace` | 11 | Triviality of the Étale Fundamental Group of `Spec ℤ` and Arithmetic Affine Spaces `𝔸ⁿ_ℤ` |
| `ArtinSchreier/Algebra` | 23 | Artin–Schreier Polynomials, Standard Étaleness, Translations, and Zero Splitting |
| `ArtinSchreier/Cover` | 14 | Artin–Schreier Finite Étale Covers, Deck Actions, and Geometric Fibers |
| `ArtinSchreier/Dichotomy` | 15 | Artin–Schreier Field Dichotomy and Non-Galois Kummer Separation over `ℚ` |
| `ExactBaseChange` | 45 | Exactness of Base Change, Stalk Rank, and the Fundamental-Group Dictionary |
| `NormalGenericFiber` | 33 | Generic-Fiber Computation of the Étale Fundamental Group of Normal Schemes |
| `RatFuncDescent` | 20 | Constant-Field Descent in Rational Function Fields and Laurent Integrality |
| `TameCovering` | 58 | Tame Étale Coverings, Local Systems, and Split-Torus Isogenies |
| `TameKummer` | 14 | Multi-Kummer Tame Coverings, Split-Torus Tameness, and Positive Witnesses |
| `TorusCurveClassification` | 7 | One-Dimensional Tame Classification on `𝔾ₘ¹` via Hurwitz and Riemann–Roch |
| `TorusNormalDomain` | 11 | Split-Torus Normality and Idempotent Domain-Component Reduction for Tame Coverings |
| `TorusTameClassification` | 2 | Unconditional Classification of Tame Finite Étale Coverings and Local Systems on Split Tori |
| `WildCurve` | 14 | Wild Artin–Schreier Curve Coverings, Projective Models, and Non-Tame Local Systems |

### Triviality of the Étale Fundamental Group of `Spec ℤ` and Arithmetic Affine Spaces `𝔸ⁿ_ℤ`

`PaperLib.AlgebraicGeometry.FiniteEtale.ArithmeticAffineSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/ArithmeticAffineSpace.lean) · 11 public theorems · 3 definitions · 1,342 lines

Unconditional proof under standard Lean axioms that `Spec ℤ` and every arithmetic affine space `𝔸ⁿ_ℤ = Spec ℤ[t₁, …, tₙ]` (`n : ℕ`) have trivial étale fundamental group:

1. **Minkowski's theorem for `Spec ℤ`** (`bijective_algebraMap_of_etale_domain_int`): every finite étale integral domain `B` over `ℤ` has fraction field `K` a number field with `B ≃ₐ[ℤ] 𝓞 K`, unit discriminant by `TauCeti.Algebra.etale_iff_isUnit_discr`, hence `[K : ℚ] = 1` by `NumberField.abs_discr_gt_two`, so `ℤ → B` is bijective.
2. **Affine line `𝔸¹_K` in characteristic zero** (`bijective_algebraMap_of_etale_domain_polynomial_of_isAlgClosed`): over an algebraically closed field `K` of characteristic zero, every finite étale domain `B` over `K[X]` has fraction field `F / K(X)` unramified at all finite places and automatically tamely ramified at `∞`; the Riemann–Hurwitz formula `TauCeti.hurwitz_genus_formula_ratFunc` yields `-2 ≤ 2g - 2 = -d - r_∞ ≤ -d - 1`, forcing `d = 1` and bijectivity of `K[X] → B`.
3. **Polynomial-ring descent** (`bijective_algebraMap_of_etale_domain_polynomial`): if `R` is an integrally closed domain of characteristic zero admitting no nontrivial finite étale domain extensions, then neither does `Polynomial R`. Base change to `Ω[X]` (`Ω = AlgebraicClosure (FractionRing R)`) and Step 2 embed `B ↪ Ω[X]`; constant-field descent in `RatFunc Ω / RatFunc (FractionRing R)` (`exists_constant_subextension_of_separable_ratFunc`) together with coefficientwise integrality identifies `B ≃ₐ[R[X]] A₀[X]` for `A₀ = integralClosure R L₀`; specialization at `X = 0` shows `A₀` is finite étale over `R`, whence `A₀ = R` and `B = R[X]`.
4. **Arithmetic affine spaces `𝔸ⁿ_ℤ`** (`bijective_algebraMap_of_etale_domain_mvPolynomialInt`, `isIso_of_isConnected_specMvPolynomialInt`, `subsingleton_aut_fiber_specMvPolynomialInt`, `autFiberSpecMvPolynomialIntContinuousMulEquivPUnit`, `isIso_of_isConnected_specInt`, `subsingleton_aut_fiber_specInt`, `integralClosure_mvPolynomialInt_eq_bot`): induction on `n : ℕ` via `MvPolynomial.finSuccEquiv` and connected-spectrum idempotent triviality imply every connected finite étale covering of `Spec ℤ[t₁, …, tₙ]` (and in particular `Spec ℤ`) is an isomorphism, so `π₁(Spec ℤ[t₁, …, tₙ], s)` is trivial.

**Main declarations**

- `AlgebraicGeometry.FiniteEtale.bijective_algebraMap_of_etale_domain_int`
- `AlgebraicGeometry.FiniteEtale.bijective_algebraMap_of_etale_domain_polynomial_of_isAlgClosed`
- `AlgebraicGeometry.FiniteEtale.bijective_algebraMap_of_etale_domain_polynomial`
- `AlgebraicGeometry.FiniteEtale.bijective_algebraMap_of_etale_domain_mvPolynomialInt`
- `AlgebraicGeometry.FiniteEtale.isIso_of_isConnected_specMvPolynomialInt`
- `AlgebraicGeometry.FiniteEtale.subsingleton_aut_fiber_specMvPolynomialInt`
- `AlgebraicGeometry.FiniteEtale.autFiberSpecMvPolynomialIntContinuousMulEquivPUnit`
- `AlgebraicGeometry.FiniteEtale.isIso_of_isConnected_specInt`
- `AlgebraicGeometry.FiniteEtale.subsingleton_aut_fiber_specInt`
- `AlgebraicGeometry.FiniteEtale.integralClosure_mvPolynomialInt_eq_bot`

**Sources**: [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Artin–Schreier Polynomials, Standard Étaleness, Translations, and Zero Splitting

`PaperLib.AlgebraicGeometry.FiniteEtale.ArtinSchreier.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/ArtinSchreier/Algebra.lean) · 23 public theorems · 13 definitions · 509 lines

Over a commutative ring `R` of prime characteristic `p`, the Artin–Schreier polynomial `X ^ p - X - C a` (`a : R`) has formal derivative `-1 ∈ R[X]ˣ`, making the quotient `ArtinSchreierAlg p a = R[X]/(X ^ p - X - a)` unconditionally monic, free of rank `p`, and standard étale over `R` without any invertibility assumption on `a`.

**Main declarations**

- `Polynomial.artinSchreierPoly`, `Polynomial.monic_artinSchreierPoly`, `Polynomial.derivative_artinSchreierPoly`, `Polynomial.isUnit_derivative_artinSchreierPoly`, `Polynomial.separable_artinSchreierPoly`
- `TauCeti.ArtinSchreierAlg`, `TauCeti.artinSchreierRoot`, `TauCeti.artinSchreierAlgBasis`, `TauCeti.finrank_artinSchreierAlg`, `TauCeti.instIsStandardEtaleArtinSchreierAlg`, `TauCeti.instEtaleArtinSchreierAlg`
- `TauCeti.artinSchreierAlgAut`, `TauCeti.artinSchreierTranslateAlgEquiv`, `TauCeti.artinSchreierZeroAlgEquiv`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad p^n*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Artin–Schreier Finite Étale Covers, Deck Actions, and Geometric Fibers

`PaperLib.AlgebraicGeometry.FiniteEtale.ArtinSchreier.Cover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/ArtinSchreier/Cover.lean) · 14 public theorems · 10 definitions · 340 lines

Over a commutative ring `R` of prime characteristic `p`, this module constructs the affine finite étale Artin–Schreier cover `artinSchreierCover p a = Spec(R[X]/(X ^ p - X - a)) ⟶ Spec R`, its contravariant `ZMod p`-deck action, parameter-translation and splitting isomorphisms, and the identification of its geometric fibers with Artin–Schreier roots:

1. **Finite étale covers and deck actions**: `TauCeti.FiniteEtaleScheme.artinSchreierAlgebra`, `TauCeti.FiniteEtaleScheme.artinSchreierCover`, deck transformations `TauCeti.FiniteEtaleScheme.artinSchreierCoverDeck` assembling into `TauCeti.FiniteEtaleScheme.artinSchreierCoverDeckHom`, deck-equivariant translation isomorphism `TauCeti.FiniteEtaleScheme.artinSchreierCoverTranslateIso`, and trivial cover splitting `TauCeti.FiniteEtaleScheme.artinSchreierCoverZeroIso` and `TauCeti.FiniteEtaleScheme.artinSchreierCoverSplitIso`.
2. **Geometric fibers and `ZMod p`-equivariance**: `TauCeti.FiniteEtaleScheme.artinSchreierCoverFiberEquiv` identifying the geometric fiber at a separably closed point `Spec Ω ⟶ Spec R` with `{ω : Ω // ω ^ p - ω = algebraMap R Ω a}` equivariantly for the `ZMod p`-translation action, specializing at `algebraMap R Ω a = 0` to `TauCeti.FiniteEtaleScheme.artinSchreierCoverFiberEquivZMod`.

**Main declarations**

- `TauCeti.FiniteEtaleScheme.artinSchreierAlgebra`, `TauCeti.FiniteEtaleScheme.artinSchreierCover`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverDeck`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverDeckHom`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverTranslateIso`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverZeroIso`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverSplitIso`
- `TauCeti.FiniteEtaleScheme.artinSchreierCoverFiberEquiv`, `TauCeti.FiniteEtaleScheme.coe_artinSchreierCoverFiberEquiv_apply`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverFiberEquiv_map_deck`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverFiberEquivZMod`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverFiberEquivZMod_map_deck`

**Sources**: [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad p^n*


### Artin–Schreier Field Dichotomy and Non-Galois Kummer Separation over `ℚ`

`PaperLib.AlgebraicGeometry.FiniteEtale.ArtinSchreier.Dichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/ArtinSchreier/Dichotomy.lean) · 15 public theorems · 7 definitions · 461 lines

This module establishes the sharp dichotomy for Artin–Schreier finite étale covers over fields of characteristic `p` and contrasts connected Galois versus connected non-Galois Kummer covers over `Spec (.of ℚ)`:

1. **Characteristic-`p` field dichotomy**: over a field `K` of characteristic `p`, `artinSchreierCover p a` has Galois degree `p`, is `IsSplitTrivial` if and only if `∃ r : K, r ^ p - r = a`, and otherwise is connected and `IsGalois` with automorphism group of order `p` (realized by the injective `ZMod p`-deck homomorphism `artinSchreierCoverDeckHom`).
2. **Connected Galois versus non-Galois Kummer covers over `Spec (.of ℚ)`**: the quadratic Kummer cover `quadraticNegOneKummerCoverRat` (`X ^ 2 + 1`) is connected and Galois of degree `2`, whereas the cubic Kummer cover `cubicTwoKummerCoverRat` (`X ^ 3 - 2`) is connected of degree `3` with trivial automorphism group (`Nat.card = 1`) and hence not Galois.

**Main declarations**

- `TauCeti.FiniteEtaleScheme.degree_artinSchreierCover`, `TauCeti.FiniteEtaleScheme.isSplitTrivial_artinSchreierCover_iff`, `TauCeti.FiniteEtaleScheme.isConnected_artinSchreierCover_of_forall_pow_sub_ne`, `TauCeti.FiniteEtaleScheme.isConnected_artinSchreierCover_iff`, `TauCeti.FiniteEtaleScheme.artinSchreierCoverDeckHom_injective`, `TauCeti.FiniteEtaleScheme.card_aut_artinSchreierCover_of_forall_pow_sub_ne`, `TauCeti.FiniteEtaleScheme.isGalois_artinSchreierCover_of_forall_pow_sub_ne`
- `TauCeti.FiniteEtaleScheme.quadraticNegOneKummerCoverRat`, `TauCeti.FiniteEtaleScheme.isConnected_quadraticNegOneKummerCoverRat`, `TauCeti.FiniteEtaleScheme.degree_quadraticNegOneKummerCoverRat`, `TauCeti.FiniteEtaleScheme.isGalois_quadraticNegOneKummerCoverRat`, `TauCeti.FiniteEtaleScheme.cubicTwoKummerCoverRat`, `TauCeti.FiniteEtaleScheme.isConnected_cubicTwoKummerCoverRat`, `TauCeti.FiniteEtaleScheme.degree_cubicTwoKummerCoverRat`, `TauCeti.FiniteEtaleScheme.instSubsingletonAutCubicTwoKummerCoverRat`, `TauCeti.FiniteEtaleScheme.card_aut_cubicTwoKummerCoverRat`, `TauCeti.FiniteEtaleScheme.not_isGalois_cubicTwoKummerCoverRat`

**Sources**: [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*


### Exactness of Base Change, Stalk Rank, and the Fundamental-Group Dictionary

`PaperLib.AlgebraicGeometry.FiniteEtale.ExactBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/ExactBaseChange.lean) · 45 public theorems · 4 definitions · 891 lines

This module establishes exactness of scheme pullback on finite étale schemes, identifies categorical connectedness and intrinsic Galois degree with Zariski connectedness and flat stalk rank, and develops Grothendieck's étale fundamental-group dictionary along morphisms of schemes:

1. **Exactness of base change**: along any scheme morphism `f : T ⟶ S`, `pullback f` preserves finite-group quotients (`preservesColimitsOfShape_singleObj_pullback`) and is exact (`instIsExactFunctorPullback`).
2. **Initiality, connectedness, and stalk rank**: characterizes initial, terminal, and connected objects (`nonempty_isInitial_iff_isEmpty`, `nonempty_isTerminal_iff_isIso`, `isConnected_iff_connectedSpace`), and on connected `S` proves `X.obj.hom.finrank s = degree X` (`finrank_eq_degree`) with global constancy and `Aut X` divisibility/Galois criteria.
3. **Fundamental-group dictionary and homotopy exactness**: identifies `mapAutFiber` with `piOne` (`mapAutFiber_eq_piOne`) and characterizes surjectivity, injectivity, categorical equivalence (`mapAutFiberContinuousMulEquiv`), triviality, and three-term homotopy exactness.
4. **Base-change witnesses**: contrasts `Spec ℂ ⟶ Spec ℝ` (non-full, non-surjective on `π₁`) with identity pullback `𝟙 S` (`instIsEquivalencePullbackId`).

**Main declarations**

- `TauCeti.FiniteEtaleScheme.instIsExactFunctorPullback`, `TauCeti.FiniteEtaleScheme.preservesColimitsOfShape_singleObj_pullback`
- `TauCeti.FiniteEtaleScheme.isConnected_iff_connectedSpace`, `TauCeti.FiniteEtaleScheme.finrank_eq_degree`, `TauCeti.FiniteEtaleScheme.finrank_eq_finrank`, `TauCeti.FiniteEtaleScheme.card_aut_dvd_finrank`, `TauCeti.FiniteEtaleScheme.isGalois_iff_card_aut_eq_finrank`
- `TauCeti.FiniteEtaleScheme.mapAutFiber_eq_piOne`, `TauCeti.FiniteEtaleScheme.tfae_surjective_mapAutFiber`, `TauCeti.FiniteEtaleScheme.tfae_injective_mapAutFiber`, `TauCeti.FiniteEtaleScheme.isEquivalence_pullback_iff_bijective_mapAutFiber`, `TauCeti.FiniteEtaleScheme.mapAutFiberContinuousMulEquiv`, `TauCeti.FiniteEtaleScheme.range_mapAutFiber_eq_ker_mapAutFiber_iff`
- `TauCeti.FiniteEtaleScheme.not_connectedSpace_pullback_specRealComplex`, `TauCeti.FiniteEtaleScheme.not_surjective_mapAutFiber_realToComplex`, `TauCeti.FiniteEtaleScheme.instIsEquivalencePullbackId`

**Sources**: [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*


### Generic-Fiber Computation of the Étale Fundamental Group of Normal Schemes

`PaperLib.AlgebraicGeometry.FiniteEtale.NormalGenericFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/NormalGenericFiber.lean) · 33 public theorems · 21 definitions · 1,478 lines

This module establishes Grothendieck's SGA1 generic-fiber computation of the étale fundamental group of a locally Noetherian normal integral scheme `X` directly on `TauCeti.FiniteEtaleScheme` and `TauCeti.FiniteEtaleScheme.fiber`:

1. **Normality, integrality, dominance, and surjectivity of connected finite étale covers**: étale morphisms preserve normality (`isNormalScheme_of_etale`), connected locally Noetherian normal schemes are integral (`isIntegral_of_connectedSpace_of_isNormalScheme`), and every connected finite étale cover of a locally Noetherian normal (integral) scheme is integral, dominant, and surjective (`isIntegral_of_isConnected_of_isNormalScheme`, `isDominant_of_isConnected_of_isNormalScheme`, `surjective_of_isConnected`).
2. **Generic point, generic geometric point, and surjectivity on `π₁`**: defines `genericPointHom` and `genericGeometricPoint`, identifies the generic fiber of any integral finite étale cover `Y` with `Spec Y.obj.left.functionField` (`pullbackGenericPointHomIso`), deduces finite separability of `k(Y) / k(X)` and connectedness of generic fibers, and proves `surjective_mapAutFiber_genericPointHom`.
3. **Maximal formally unramified extension and Galois covers**: defines `maximalUnramifiedExtension X Ω : IntermediateField X.functionField Ω`, shows it lies in `separableClosure X.functionField Ω`, is algebraic, separable, normal, and Galois over `X.functionField`, coincides with the supremum over Galois covers, and proves that a Galois integral finite étale cover `Y` has Galois function field extension with `Aut Y ≃* (Y.obj.left.functionField ≃ₐ[X.functionField] Y.obj.left.functionField)`.
4. **Main theorem & specializations**: constructs the canonical continuous topological group isomorphisms `galContinuousMulEquivAutFiberGeneric` and `autFiberGenericContinuousMulEquivGal` between `Gal(maximalUnramifiedExtension X Ω / k(X))` and `Aut (fiber (genericGeometricPoint X Ω))` for arbitrary separably closed `Ω / k(X)`, specializes to `Spec (.of K)` (`maximalUnramifiedExtension_spec_field_eq_separableClosure`), and characterizes triviality of the étale fundamental group.
5. **Witnesses**: exhibits nontrivial (`Spec (.of ℚ)`) and trivial (`Spec (.of K)` for separably closed `K`) normal integral schemes.

**Main declarations**

- `TauCeti.FiniteEtaleScheme.isNormalScheme_of_etale`, `TauCeti.FiniteEtaleScheme.isIntegral_of_connectedSpace_of_isNormalScheme`, `TauCeti.FiniteEtaleScheme.isIntegral_of_isConnected_of_isNormalScheme`, `TauCeti.FiniteEtaleScheme.isDominant_of_isConnected_of_isNormalScheme`, `TauCeti.FiniteEtaleScheme.surjective_of_isConnected`
- `TauCeti.FiniteEtaleScheme.genericPointHom`, `TauCeti.FiniteEtaleScheme.genericGeometricPoint`, `TauCeti.FiniteEtaleScheme.pullbackGenericPointHomIso`, `TauCeti.FiniteEtaleScheme.connectedSpace_pullback_genericPointHom`, `TauCeti.FiniteEtaleScheme.surjective_mapAutFiber_genericPointHom`
- `TauCeti.FiniteEtaleScheme.maximalUnramifiedExtension`, `TauCeti.FiniteEtaleScheme.maximalUnramifiedExtension_le_separableClosure`, `TauCeti.FiniteEtaleScheme.isGalois_maximalUnramifiedExtension`, `TauCeti.FiniteEtaleScheme.isGalois_functionField_of_isGalois`, `TauCeti.FiniteEtaleScheme.autMulEquivGalFunctionField`
- `TauCeti.FiniteEtaleScheme.galContinuousMulEquivAutFiberGeneric`, `TauCeti.FiniteEtaleScheme.autFiberGenericContinuousMulEquivGal`, `TauCeti.FiniteEtaleScheme.maximalUnramifiedExtension_spec_field_eq_separableClosure`, `TauCeti.FiniteEtaleScheme.subsingleton_aut_fiber_generic_iff_maximalUnramifiedExtension_eq_bot`, `TauCeti.FiniteEtaleScheme.subsingleton_aut_fiber_generic_iff_forall_isConnected_isIso`

**Sources**: [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Constant-Field Descent in Rational Function Fields and Laurent Integrality

`PaperLib.AlgebraicGeometry.FiniteEtale.RatFuncDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/RatFuncDescent.lean) · 20 public theorems · 3 definitions · 995 lines

Reusable algebraic infrastructure supporting higher-dimensional torus tame classification:

1. **Coefficientwise integrality on Laurent polynomials** (`isIntegral_coeff_of_isIntegral_laurent`): if `f ∈ Ω[U, U⁻¹]` is integral over `R[U, U⁻¹]` (`R`, `Ω` integral domains with `Algebra R Ω`), then every coefficient `f.coeff k` is integral over `R`.
2. **Constant-field descent in `RatFunc Ω / RatFunc E`** (`exists_constant_subextension_of_separable_ratFunc`): for any field `E` with algebraic closure `Ω := AlgebraicClosure E`, every finite separable intermediate field `F₂ / RatFunc E` inside `RatFunc Ω` is the rational-function field `RatFunc L₀` of a finite separable intermediate field `L₀ / E` inside `Ω`.
3. **Laurent coefficient membership from rational-function descent** (`coeff_mem_of_laurentToRatFunc_mem_ratFunc`): if `f ∈ Ω[U, U⁻¹]` maps under `laurentToRatFunc Ω` into the image of `RatFunc L₀`, then every coefficient `f.coeff k` lies in `L₀`.

**Main results**

- `AlgebraicGeometry.FiniteEtale.laurentMapRingHom`
- `AlgebraicGeometry.FiniteEtale.isIntegral_coeff_of_isIntegral_laurent`
- `AlgebraicGeometry.FiniteEtale.ratFuncMapRingHom`
- `AlgebraicGeometry.FiniteEtale.exists_constant_subextension_of_separable_ratFunc`
- `AlgebraicGeometry.FiniteEtale.coeff_mem_of_laurentToRatFunc_mem_ratFunc`

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Tame Étale Coverings, Local Systems, and Split-Torus Isogenies

`PaperLib.AlgebraicGeometry.FiniteEtale.TameCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/TameCovering.lean) · 58 public theorems · 24 definitions · 1,114 lines

Reusable infrastructure for tame étale theory:

1. **Tame ramification & curve-tested tame finite étale coverings**: `IsTameIndex`, `IsTamelyRamifiedAt`, `IsTamelyRamified` (via `Scheme.Hom.ramificationIdxAt`), `HasEquicharRegularBoundary`, and characteristic-independent curve-tested tameness `IsTameCurveCovering`, `IsTameFiniteEtaleCover` built on `Scheme.Hom.IsTamelyRamifiedInCodimOne` (Stacks `0BSE`, Kerz–Schmidt), together with isomorphism invariance and arbitrary base-change stability `IsTameFiniteEtaleCover.baseChange`.
2. **Étale local systems, finite monodromy, representable sheaves, and tame local systems**: `HasFiniteMonodromy` and `IsTameLocalSystem` on `Sheaf X.smallEtaleTopology A` built directly on Mathlib's `Sheaf.IsConstant`, natural composition/identity/constant-sheaf isomorphisms for `smallEtalePullback` (via `TauCeti.CategoryTheory.Sites.ConstantSheaf`), pullback stability `IsTameLocalSystem.pullback`, and representable small étale sheaf trivialization (`smallEtalePullbackYonedaIso`, `etale_specMap_piConst`, `yonedaSpecPiIsoConstantSheaf`).
3. **Split-torus Kummer multi-power isogenies and wild Artin–Schreier contrast**: `splitTorusRing`, `splitTorusScheme`, `torusExponentMulHom`, `torusMultiPowAlgHom`, `torusMultiPowIsogeny`, `torusPowIsogeny`, composition and factorization (`torusPowIsogeny_factorization`), points map (`torusMultiPowAlgHom_pointsMulEquiv`), finiteness (`isFinite_torusMultiPowIsogeny`), étaleness (`etale_torusMultiPowIsogeny`), coordinate units, extensionality, and surjectivity (`torusCoordUnit`, `coe_torusCoordUnit`, `splitTorusAlgHom_ext`, `injective_torusMultiPowAlgHom`, `surjective_specMap_torusMultiPowAlgHom`, `surjective_torusMultiPowIsogeny`, `surjective_torusPowIsogeny`), and the wild-degree Artin–Schreier witness `not_isTameIndex_degree_artinSchreierCover`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTameIndex`, `isTameIndex_iff`, `isTameIndex_zero_char`, `isTameIndex_one`, `isTameIndex_one_of_zero_or_prime`, `isTameIndex_mul`, `isTameIndex_prod`, `isTameIndex_ringChar_iff_isUnit`, `not_isTameIndex_self`, `not_isTameIndex_zero`, `IsTamelyRamifiedAt`, `isTamelyRamifiedAt_iff`, `IsTamelyRamified`, `isTamelyRamified_iff`, `ramificationIdxAt_id`, `isTamelyRamified_of_isIso`, `isTamelyRamified_id`, `isTamelyRamified_comp`, `isTamelyRamifiedWRT_iff_of_algEquiv`, `isTamelyRamifiedInCodimOne_comp_iso_iff`, `HasEquicharRegularBoundary`, `hasEquicharRegularBoundary_iff`, `hasEquicharRegularBoundary_of_over_field`, `IsTameCurveCovering`, `isTameCurveCovering_iff`, `isTameCurveCovering_of_isIso`, `isTameCurveCovering_comp_iso_iff`, `IsTameFiniteEtaleCover`, `isTameFiniteEtaleCover_iff`, `isTameFiniteEtaleCover_of_isIso`, `isTameFiniteEtaleCover_id`, `isTameFiniteEtaleCover_comp_iso_iff`, `IsTameFiniteEtaleCover.isTameCurveCovering_pullback`, `IsTameFiniteEtaleCover.baseChange`, `smallEtalePullbackCompIso`, `smallEtalePullbackIdIso`, `smallEtalePullbackConstantSheafIso`, `isConstant_smallEtalePullback`, `HasFiniteMonodromy`, `hasFiniteMonodromy_iff` …

**Sources**: [Grothendieck & Murre 1971](https://doi.org/10.1007/bfb0069608), *The Tame Fundamental Group of a Formal Neighbourhood of a Divisor with Normal Crossings on a Scheme*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Kerz & Schmidt 2009](https://doi.org/10.1007/s00208-009-0409-6), *On different notions of tameness in arithmetic geometry*


### Multi-Kummer Tame Coverings, Split-Torus Tameness, and Positive Witnesses

`PaperLib.AlgebraicGeometry.FiniteEtale.TameKummer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/TameKummer.lean) · 14 public theorems · 7 definitions · 1,223 lines

Under standard Lean axioms, development of standard tame Kummer coverings, the DVR Multi-Kummer Tameness Theorem, unconditional scheme-level tameness of standard tame coverings and split-torus Kummer isogenies, and positive non-isomorphism and non-constant tame local system witnesses in characteristic `3`:

1. **Standard tame coverings**: `standardTameCoverAlgebra`, `standardTameCoverHom`, `IsStandardTameCovering`, `isStandardTameCovering_iff`, `isStandardTameCovering_singleRoot`, `finite_standardTameCoverAlgebra`, `etale_standardTameCoverAlgebra`, and `isStandardTameCovering_specMap_torusMultiPowAlgHom`.
2. **DVR Multi-Kummer Tameness Theorem**: `isTamelyRamifiedWRT_of_adjoin_pow_eq`, proving that adjoining `e i`-th roots of elements of `Kˣ` with residue-invertible exponents `e i` yields a finite, separable, tamely ramified extension over any discrete valuation ring `A`.
3. **Unconditional scheme-level tameness**: `isTameFiniteEtaleCover_standardTameCoverHom`, `isTameFiniteEtaleCover_of_isStandardTameCovering`, `isTameFiniteEtaleCover_torusMultiPowIsogeny`, and `isTameFiniteEtaleCover_torusPowIsogeny`.
4. **Positive characteristic-`3` witnesses**: `isTameFiniteEtaleCover_torusPowIsogeny_zmod3` (tame, surjective, non-iso), and `isTameLocalSystem_and_not_isConstant_zmod3` (non-constant tame local system on `𝔾ₘ¹` over `𝔽₃`).

**Public declarations** (extracted from source; the module docstring lists none)

`standardTameCoverAlgebra`, `standardTameCoverHom`, `standardTameCoverHom_def`, `IsStandardTameCovering`, `isStandardTameCovering_iff`, `isStandardTameCovering_singleRoot`, `finite_standardTameCoverAlgebra`, `etale_standardTameCoverAlgebra`, `isStandardTameCovering_specMap_torusMultiPowAlgHom`, `isTamelyRamifiedWRT_of_adjoin_pow_eq`, `isTameFiniteEtaleCover_standardTameCoverHom`, `isTameFiniteEtaleCover_of_isStandardTameCovering`, `isTameFiniteEtaleCover_torusMultiPowIsogeny`, `isTameFiniteEtaleCover_torusPowIsogeny`, `isTameFiniteEtaleCover_torusPowIsogeny_zmod3`, `isConstant_smallEtalePullback_torusSq_zmod3`, `isTameLocalSystem_and_not_isConstant_zmod3`

**Sources**: [Grothendieck & Murre 1971](https://doi.org/10.1007/bfb0069608), *The Tame Fundamental Group of a Formal Neighbourhood of a Divisor with Normal Crossings on a Scheme*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Abhyankar 1957](https://doi.org/10.2307/2372438), *Coverings of Algebraic Curves*; [Kerz & Schmidt 2009](https://doi.org/10.1007/s00208-009-0409-6), *On different notions of tameness in arithmetic geometry*


### One-Dimensional Tame Classification on `𝔾ₘ¹` via Hurwitz and Riemann–Roch

`PaperLib.AlgebraicGeometry.FiniteEtale.TorusCurveClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/TorusCurveClassification.lean) · 7 public theorems · 3 definitions · 1,359 lines

Over an algebraically closed field `K`, every nonempty curve-tested tame finite étale covering of the one-dimensional torus `𝔾ₘ¹ = Spec K[T, T⁻¹]` is dominated by a tame Kummer power covering `T ↦ T^d` (`IsTameIndex (ringChar K) d`).

**Main results**

- `AlgebraicGeometry.FiniteEtale.laurentEquivOverlapHolomorphyRing`, `AlgebraicGeometry.FiniteEtale.laurentToRatFunc`, `AlgebraicGeometry.FiniteEtale.isFractionRing_laurentToRatFunc`: identification of `K[T, T⁻¹]` with the overlap holomorphy ring of `ℙ¹_K` and fraction field `RatFunc K`.
- `AlgebraicGeometry.FiniteEtale.exists_laurentPow_hom_of_isTameFiniteEtaleCover_domain`: 1-dimensional tame classification for connected normal finite étale domains over `K[T, T⁻¹]`.
- `AlgebraicGeometry.FiniteEtale.exists_laurentPow_lift_of_isTameFiniteEtaleCover`: 1-dimensional tame classification for arbitrary surjective tame finite étale covers of `Spec (LaurentPolynomial K)`.

**Sources**: [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Murre 1971](https://doi.org/10.1007/bfb0069608), *The Tame Fundamental Group of a Formal Neighbourhood of a Divisor with Normal Crossings on a Scheme*


### Split-Torus Normality and Idempotent Domain-Component Reduction for Tame Coverings

`PaperLib.AlgebraicGeometry.FiniteEtale.TorusNormalDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/TorusNormalDomain.lean) · 11 public theorems · 3 definitions · 495 lines

Foundational infrastructure for the unconditional (under standard Lean axioms) classification of tame finite étale coverings of split tori:

1. **Inductive Laurent presentation, domain, and normality of `splitTorusRing R n`**: identifying `splitTorusRing R (n + 1)` with `LaurentPolynomial (splitTorusRing R n)` (`splitTorusRingSuccEquivLaurent`), proving `IsDomain` and `IsIntegrallyClosed` for all `n : ℕ`.
2. **Idempotent-summand passage to a connected normal finite étale domain**: for any nonempty surjective tame finite étale covering `f : Y ⟶ Spec R` of a normal domain `R`, extracting a finite separable field extension `F / FractionRing R` and a clopen embedding `Spec (integralClosure R F) ↪ Y` whose composition with `f` is a surjective tame finite étale covering (`exists_normal_domain_factor_of_isTameFiniteEtaleCover`).

**Main results**

- `AlgebraicGeometry.FiniteEtale.splitTorusRingZeroEquiv`, `AlgebraicGeometry.FiniteEtale.splitTorusRingOneEquivLaurent`, `AlgebraicGeometry.FiniteEtale.splitTorusRingSuccEquivLaurent`: inductive Laurent presentations of `splitTorusRing R n`.
- `AlgebraicGeometry.FiniteEtale.isDomain_splitTorusRing`, `AlgebraicGeometry.FiniteEtale.isIntegrallyClosed_splitTorusRing`: domain and integral closure of `splitTorusRing R n`.
- `AlgebraicGeometry.FiniteEtale.isTamelyRamifiedInCodimOne_comp_of_isOpenImmersion`, `AlgebraicGeometry.FiniteEtale.isTameFiniteEtaleCover_comp_of_isOpenImmersion`: stability of tame ramification under precomposition with open immersions.
- `AlgebraicGeometry.FiniteEtale.exists_normal_domain_factor_of_isTameFiniteEtaleCover`: reduction of a surjective tame finite étale cover of `Spec R` (`R` a normal domain) to an irreducible normal finite étale domain `integralClosure R F`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck & Murre 1971](https://doi.org/10.1007/bfb0069608), *The Tame Fundamental Group of a Formal Neighbourhood of a Divisor with Normal Crossings on a Scheme*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Unconditional Classification of Tame Finite Étale Coverings and Local Systems on Split Tori

`PaperLib.AlgebraicGeometry.FiniteEtale.TorusTameClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/TorusTameClassification.lean) · 2 public theorems · 1 definitions · 1,192 lines

Over an algebraically closed field `K`, every nonempty curve-tested tame finite étale covering of the `n`-dimensional split torus `𝔾ₘⁿ = Spec K[T₁±¹, …, Tₙ±¹]` is dominated by a tame multi-power Kummer isogeny `[e] : 𝔾ₘⁿ ⟶ 𝔾ₘⁿ` (`∀ i, IsTameIndex (ringChar K) (e i)`), and consequently every tame étale local system on `𝔾ₘⁿ` is trivialized by a tame multi-power (and hence uniform-power) Kummer isogeny.

**Main results**

- `AlgebraicGeometry.FiniteEtale.exists_torusMultiPowIsogeny_lift_of_isTameFiniteEtaleCover`
- `AlgebraicGeometry.FiniteEtale.exists_torusMultiPow_trivial_of_isTameLocalSystem`

**Sources**: [Grothendieck & Murre 1971](https://doi.org/10.1007/bfb0069608), *The Tame Fundamental Group of a Formal Neighbourhood of a Divisor with Normal Crossings on a Scheme*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Kerz & Schmidt 2009](https://doi.org/10.1007/s00208-009-0409-6), *On different notions of tameness in arithmetic geometry*; [Katz 1986](https://doi.org/10.5802/aif.1069), *Local-to-global extensions of representations of fundamental groups*


### Wild Artin–Schreier Curve Coverings, Projective Models, and Non-Tame Local Systems

`PaperLib.AlgebraicGeometry.FiniteEtale.WildCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FiniteEtale/WildCurve.lean) · 14 public theorems · 3 definitions · 1,260 lines

Over a field `k` of prime characteristic `p`, this module develops the canonical wild finite étale counterexample — the Artin–Schreier covering `y^p - y = x` over the affine line `𝔸¹_k` — and proves its non-tameness at both the covering and sheaf levels:

1. **Ring-isomorphism transport & Artin–Schreier affine cover**: `isTamelyRamifiedWRT_of_ringEquiv`, `artinSchreierAffineLineCover`, `isFinite_etale_surjective_artinSchreierAffineLineCover`, and `isFractionRing_artinSchreierAlg` identifying the fraction field of `k[x][y]/(y^p - y - x)` with `TauCeti.ArtinSchreierMonomial.FunctionField k p 1`.
2. **Wild curve-covering non-tameness**: `not_isTamelyRamifiedWRT_infty_artinSchreier`, `not_isTameCurveCovering_artinSchreierAffineLineCover`, and `not_isTameFiniteEtaleCover_artinSchreierAffineLineCover`, using the two-chart projective model `ℙ¹_k` of `k(x)` and wild ramification `e = p` at `∞`.
3. **Projective Artin–Schreier model and smooth-proper graph factorization**: `artinSchreierProjectiveCover`, `isFinite_artinSchreierProjectiveCover`, `isProper_artinSchreierProjectiveCover`, and `artinSchreierProjectiveCover_graphFactorization` factoring the projective Artin–Schreier curve morphism through a closed immersion followed by a proper (and, over a perfect field `k`, smooth of relative dimension `1`) projection.
4. **Wild local system with finite monodromy**: `hasFiniteMonodromy_and_not_isTameLocalSystem_artinSchreier`, showing that the representable small étale sheaf of `artinSchreierAffineLineCover k p` on `𝔸¹_k` has finite monodromy (`HasFiniteMonodromy`) yet is NOT a tame local system (`¬ IsTameLocalSystem`).

**Public declarations** (extracted from source; the module docstring lists none)

`isTamelyRamifiedWRT_of_ringEquiv`, `artinSchreierAffineLineCover`, `isFinite_etale_surjective_artinSchreierAffineLineCover`, `artinSchreierAlgToFunctionField`, `artinSchreierAlgToFunctionField_root`, `artinSchreierAlgToFunctionField_injective`, `isDomain_artinSchreierAlg`, `isFractionRing_artinSchreierAlg`, `not_isTamelyRamifiedWRT_infty_artinSchreier`, `not_isTameCurveCovering_artinSchreierAffineLineCover`, `not_isTameFiniteEtaleCover_artinSchreierAffineLineCover`, `genX_ne_zero`, `artinSchreierProjectiveCover`, `isFinite_artinSchreierProjectiveCover`, `isProper_artinSchreierProjectiveCover`, `artinSchreierProjectiveCover_graphFactorization`, `hasFiniteMonodromy_and_not_isTameLocalSystem_artinSchreier`

**Sources**: [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Abhyankar 1957](https://doi.org/10.2307/2372438), *Coverings of Algebraic Curves*; [Serre 1988](https://doi.org/10.1007/978-1-4612-1035-1), *Algebraic Groups and Class Fields*; [Raynaud 1994](https://doi.org/10.1007/bf01231568), *Revêtements de la droite affine en caractéristique p > 0 et conjecture d'Abhyankar*; [Harbater 1994](https://doi.org/10.1007/bf01232232), *Abhyankar's conjecture on Galois groups over curves*


