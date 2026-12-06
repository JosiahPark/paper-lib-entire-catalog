# Dedekind Domain

Area `PaperLib.RingTheory.DedekindDomain` of DeepMind's PaperLib: 18 modules, 818 public theorems, 102 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbsoluteIrred` | 34 | Unique Factorization Classes and Absolutely Irreducible Atoms |
| `AdicValuationInterop/AlmostDedekindCompletion` | 29 | Composite Valuations, Prolongation Inequalities, and Almost Dedekind Local Completions |
| `AlmostDedekind` | 94 | Almost Dedekind Domains, Critical Ideals, and Higher Criticality |
| `ArtinDiscriminant` | 22 | Extension Steinitz Classes and Artin's Discriminant–Steinitz Theorem |
| `BoundaryValuation` | 60 | Zaks's Factorization Length, Coykendall's Boundary Valuation, and Zaks–Carlitz Sufficiency |
| `CarlitzElasticity` | 56 | Dedekind Domain Elasticity, the Valenza–Narkiewicz Formula, and Carlitz's Theorem |
| `ClassGroup/Localization` | 61 | Nagata's Localization Theorem, Prime Capitulation, and Prime-Element Invariance |
| `ClassGroup/Picard` | 53 | The Units–Principal–Class Group Sequence, Picard Naturality, and Capitulation |
| `DavenportConstant` | 43 | Zero-Sum Sequences and the Davenport Constant |
| `FiniteCharacter` | 15 | Finite-Character Almost Dedekind Domains |
| `GlobalDimension` | 13 | Global Dimension Characterization and Residue Cardinality Bounds for Dedekind Domains |
| `HalfFactorial` | 82 | Irreducible Factorizations, Atomic Monoids, Half-Factorial Monoids, and Elasticities |
| `IrreducibleReplacement` | 8 | Irreducible Polynomial Replacements over Dedekind Domains |
| `OverringTransfer` | 18 | Extension-Ring Conductors and Coykendall's Overring Transfer Theorem |
| `RelativeIdealNorm` | 29 | Intrinsic Factorization Norm and Relative Ideal Norm |
| `SmoothIntegrality` | 19 | Smoothness over Perfect Fields and Power-Series Geometric Integrality |
| `SpRankOverring` | 111 | Intersection Overrings, the Transfinite SP-Derived Sequence, and SP-Rank |
| `Steinitz` | 71 | Lattice Determinants, Steinitz Classes, and Structure Theory over Dedekind Domains |

### Unique Factorization Classes and Absolutely Irreducible Atoms

`PaperLib.RingTheory.DedekindDomain.AbsoluteIrred` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/AbsoluteIrred.lean) · 34 public theorems · 5 definitions · 525 lines

This module develops the monoid-theoretic notions of unique irreducible factorization, factorization equivalence classes, absolutely irreducible atoms, and prime-power product factorizations over commutative monoids and cancellative commutative monoids with zero.

**Main declarations**

- `Factorization.HasUniqueIrreducibleFactorization`: predicate asserting that `x : M` has an irreducible factorization and all irreducible factorizations of `x` agree up to permutation and associates.
- `Factorization.factorizationSetoid`, `Factorization.FactorizationClass`, `Factorization.natCard_factorizationClass_eq_one_iff`, `Factorization.natCard_factorizationClass_eq_two_iff`: quotient of irreducible factorizations modulo permutation and elementwise `Associated` equivalence, with cardinality `1` and `2` characterizations.
- `Factorization.IsAbsolutelyIrreducibleAtom`, `Prime.isAbsolutelyIrreducibleAtom`, `Factorization.isAbsolutelyIrreducibleAtom_two_int`: irreducible elements all of whose powers factor uniquely.
- `Factorization.exists_associated_prime_pow_mul`, `Factorization.exists_associated_prod_pow_of_dvd`, `Factorization.pow_dvd_prod_pow_iff`, `Factorization.eq_of_associated_prod_pow`, `Factorization.hasUniqueIrreducibleFactorization_pow_of_forall_rel`: reusable prime-power product factorization lemmas.

**Sources**: [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Anderson, Chapman, Halter-Koch & Zafrullah 1998](https://doi.org/10.1016/s0022-4049(96)00183-1), *Criteria for unique factorization in integral domains*


### Composite Valuations, Prolongation Inequalities, and Almost Dedekind Local Completions

`PaperLib.RingTheory.DedekindDomain.AdicValuationInterop.AlmostDedekindCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/AdicValuationInterop/AlmostDedekindCompletion.lean) · 29 public theorems · 6 definitions · 810 lines

This module bridges valuation-theoretic refinements and prolongations with almost Dedekind domains and their maximal-ideal adic completions, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Composite valuations and convex subgroups**: connects residue-field pullbacks `A.comapResidue B` and lexicographic composite valuations `Valuation.lexComposite v s hs w` with kernel convex subgroups `TauCeti.ConvexSubgroup (C.ValueGroup)ˣ`, overring order isomorphisms, refinement intervals, and prime spectra of valuation subrings.
2. **Additive prolongations and the fundamental inequality**: bridges additive valuations `w : AddValuation L (WithTop Γ)` prolonging `v₀ : AddValuation K (WithTop Γ)` (including `AdjoinRoot F` quotients and simple intermediate extensions `K⟮α⟯`) with the multiplicative ramification index `e(B / A)` and residue degree `f(B / A)`, proving `e(B / A) * f(B / A) ≤ [L : K]` and `∑ w, e(𝒪_w / 𝒪_{v₀}) * f(𝒪_w / 𝒪_{v₀}) ≤ [L : K]`.
3. **Almost Dedekind domains, local completions, and Dedekind characterization**: proves that every almost Dedekind domain `D` is integrally closed, that for every nonzero maximal ideal `M` of an almost Dedekind domain `D` (without Noetherianity or finite generation of `M` in `D`) the adic completion `AdicCompletion M D` is a complete discrete valuation ring and derived complete, and establishes the equivalence of `IsDedekindDomain D`, `IsNoetherianRing D`, and `HasFiniteMaxCharacter D` for almost Dedekind domains.

**Main definitions**

- `PaperLib.AdicValuationInterop.compositeOverringOrderIsoConvexSubgroup`: order isomorphism between valuation overrings of `A` and convex subgroups of `(A.ValueGroup)ˣ`.
- `PaperLib.AdicValuationInterop.compositeRefinementOrderIsoConvexSubgroup`: order isomorphism between intermediate valuation subrings `C ≤ D ≤ A` and convex subgroups of `(C.ValueGroup)ˣ` contained in `C.convexSubgroupOfLE A hCA`.
- `PaperLib.AdicValuationInterop.lexInnerConvexSubgroup`, `PaperLib.AdicValuationInterop.lexInnerConvexSubgroupOrderMulEquiv`: inner kernel convex subgroup of `v.lexComposite s hs w` and its order-multiplicative equivalence with `(w.valuationSubring.ValueGroup)ˣ`.
- `PaperLib.AdicValuationInterop.almostDedekindLocalCompletionResidueFieldEquiv`: canonical residue-field ring isomorphism `ResidueField (AdicCompletion M D) ≃+* ResidueField D_M`.

**Main results**

- `PaperLib.AdicValuationInterop.compositeValuation_convexSubgroup_corresp`, `PaperLib.AdicValuationInterop.overringOrderIsoConvexSubgroup_comapResidue`, `PaperLib.AdicValuationInterop.primeSpectrum_comapResidue_corresp`, `PaperLib.AdicValuationInterop.lexComposite_convexSubgroup_corresp`: composite valuation and lexicographic convex-subgroup correspondences.
- `PaperLib.AdicValuationInterop.algebraicExtension_ramificationResidue_le`, `PaperLib.AdicValuationInterop.algebraicExtension_sum_ramificationResidue_le`, `PaperLib.AdicValuationInterop.adjoinRoot_sum_ramificationResidue_le`, `PaperLib.AdicValuationInterop.simpleIntermediateField_ramificationResidue_le`: single-prolongation and sum fundamental inequalities for additive valuations.
- `PaperLib.AdicValuationInterop.almostDedekind_isIntegrallyClosed`, `PaperLib.AdicValuationInterop.almostDedekind_localCompletion_isLocalDomain`, `PaperLib.AdicValuationInterop.almostDedekind_localCompletion_isDVR`, `PaperLib.AdicValuationInterop.almostDedekind_localCompletion_isAdicComplete_and_derivedComplete`, `PaperLib.AdicValuationInterop.almostDedekind_localCompletion_algebraMap_injective`, `PaperLib.AdicValuationInterop.dedekindDomain_adicCompletion_isDVR`: integral closure and local DVR completion properties of almost Dedekind domains.
- `PaperLib.AdicValuationInterop.almostDedekind_dedekind_iff_noetherian_bridge`, `PaperLib.AdicValuationInterop.almostDedekind_dedekind_iff_finiteMaxCharacter_bridge`, `PaperLib.AdicValuationInterop.almostDedekind_noetherian_iff_finiteMaxCharacter`, `PaperLib.AdicValuationInterop.almostDedekind_dedekind_tfae`: characterizations of Dedekind domains among almost Dedekind domains.

**Sources**: Serre 1968, *Corps locaux*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Almost Dedekind Domains, Critical Ideals, and Higher Criticality

`PaperLib.RingTheory.DedekindDomain.AlmostDedekind` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/AlmostDedekind.lean) · 94 public theorems · 14 definitions · 1,012 lines

Foundational theory of almost Dedekind domains, extended local ideal valuations in $\mathbb{N} \cup \{\infty\}$, SP-domains, critical and radical-critical maximal ideals, and higher $n$-critical and $\omega$-critical maximal spectra (— see `\label{sec:almost-dedekind-critical}`).

**Main declarations**

- `Ideal.maxSpectrum`, `Ideal.maxSpectrum.equivMaximalSpectrum`, `IsAlmostDedekindDomain`, `isDiscreteValuationRing_of_maximalIdeal_eq_span_of_iInf_eq_bot`: nonzero maximal spectrum, almost Dedekind domains, and a local discrete valuation ring criterion.
- `Ideal.localVal`, `Ideal.idealValFunc`, `IsDedekindDomain.HeightOneSpectrum.localVal_eq_count`: extended local ideal valuations in `ℕ∞`, ideal valuation functions on $\mathrm{Max}(D)$, and agreement with prime factorization multiplicity in Dedekind domains.
- `IsSPDomain`, `Ideal.IsCriticalMaximal`, `Ideal.IsCriticalMaximalRad`, `Ideal.critSpectrum`, `Ideal.IsNCriticalMaximal`, `Ideal.nCritSpectrum`, `Ideal.IsOmegaCriticalMaximal`, `Ideal.omegaCritSpectrum`, `exists_valuationRing_criticalMaximalRad_and_omegaCritical`: SP-domains, critical/$n$-critical/$\omega$-critical maximal ideals and spectra, and witnesses.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Vaughan & Yeagy 1978](https://doi.org/10.4153/cjm-1978-108-5), *Factoring Ideals into Semiprime Ideals*; [Gilmer 1964](https://doi.org/10.1090/s0002-9939-1964-0166212-8), *Integral Domains Which are Almost Dedekind*


### Extension Steinitz Classes and Artin's Discriminant–Steinitz Theorem

`PaperLib.RingTheory.DedekindDomain.ArtinDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/ArtinDiscriminant.lean) · 22 public theorems · 4 definitions · 711 lines

This file constructs the relative extension lattice `Algebra.extensionLattice`, its Steinitz class `Algebra.steinitzClass` (specialized to `NumberField.steinitzClass`), and Artin's discriminant–Steinitz formula `relDiscr A B = (discr_K(b) A) · det_b(Λ)^2` for finite separable extensions of Dedekind domains and number fields.

**Main declarations**

- `Algebra.extensionLattice`, `Algebra.steinitzClass`, `Algebra.free_iff_steinitzClass_eq_one`: integral-closure lattice and relative integral basis criterion over Dedekind domains.
- `Algebra.coeIdeal_relDiscr_eq_spanSingleton_discr_mul_det_sq`, `Algebra.exists_detUnit_relDiscr_eq`: Artin's discriminant–Steinitz theorem over Dedekind domains.
- `NumberField.steinitzClass`, `NumberField.free_ringOfIntegers_iff_steinitzClass_eq_one`, `NumberField.coeIdeal_relDiscr_eq_spanSingleton_discr_mul_det_sq`, `NumberField.artinDiscriminant_sqrtNegFive`: number-field specializations and `ℚ(√-5)` witness.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Artin 1965](https://doi.org/10.1007/978-1-4614-6294-1_14), *Questions de base minimale dans la théorie des nombres algébriques*; Serre 1968, *Corps locaux*


### Zaks's Factorization Length, Coykendall's Boundary Valuation, and Zaks–Carlitz Sufficiency

`PaperLib.RingTheory.DedekindDomain.BoundaryValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/BoundaryValuation.lean) · 60 public theorems · 6 definitions · 738 lines

Flags: 3 formalization caveats

This module develops Zaks's factorization length function, Coykendall's boundary valuation and boundary homomorphism on fraction fields of half-factorial domains, overring boundary-valuation comparison along integral extensions, and weighted prime-ideal counts and Zaks–Carlitz sufficiency for Dedekind domains:

1. **Zaks's length and Coykendall's boundary valuation** (`factorLength`, `IsHalfFactorialMonoid.boundaryVal`, `IsHalfFactorialMonoid.boundaryHom`): $\ell(x) := \inf \mathsf{L}(x)$ on commutative monoids, representation-independent fraction-field extension $\partial_R : K \to \mathbb{Z}$ and multiplicative-to-additive homomorphism $\partial_R^\times : K^\times \to \mathrm{Multiplicative}\,\mathbb{Z}$ over half-factorial integral domains, with concrete evaluations `factorLength (6 : ℤ) = 2` and `IsHalfFactorialMonoid.boundaryVal ℤ (6 / 5 : ℚ) = 1`.
2. **Integral closure nonnegativity and overring factorization bounds** (`exists_ne_zero_forall_pow_mem_range_algebraMap_of_isIntegral`, `IsHalfFactorialMonoid.boundaryVal_nonneg_of_isIntegral`, `IsHalfFactorialMonoid.of_forall_irreducible_boundaryVal_eq_one`, `IsHalfFactorialMonoid.card_le_mul_card_of_boundaryVal_le`): almost-integrality of integral elements in $K = \mathrm{Frac}(R)$, nonnegativity and unit vanishing of $\partial_R$ along integral $R$-algebras $T \to K$, and half-factoriality and length-ratio bounds for overrings.
3. **Totalized ideal classes, weighted prime-ideal counts, and Zaks–Carlitz sufficiency** (`IsDedekindDomain.idealClass`, `IsDedekindDomain.primeIdealWeight`, `IsDedekindDomain.spanWeight`, `IsDedekindDomain.isHalfFactorialMonoid_of_card_classGroup_le_two`, `IsDedekindDomain.exists_irreducible_span_eq_pow_orderOf`): totalized class projection on `Ideal R`, principal/nonprincipal prime weights $w(\mathfrak{p}) \in \{2, 1\}$, proof that $|\mathrm{Cl}(R)| \le 2$ implies `IsHalfFactorialMonoid R`, concrete witness `IsDedekindDomain.spanWeight (6 : ℤ) = 4`, and irreducible prime-power generators.

**Main declarations**

- `factorLength`: Zaks's factorization length $\ell(x) := \inf \mathsf{L}(x)$ on a commutative monoid.
- `IsHalfFactorialMonoid.boundaryVal`, `IsHalfFactorialMonoid.boundaryHom`: Coykendall's boundary valuation $\partial_R : K \to \mathbb{Z}$ and unit-group homomorphism $\partial_R^\times : K^\times \to \mathrm{Multiplicative}\,\mathbb{Z}$.
- `exists_ne_zero_forall_pow_mem_range_algebraMap_of_isIntegral`, `IsHalfFactorialMonoid.boundaryVal_nonneg_of_isIntegral`, `IsHalfFactorialMonoid.of_forall_irreducible_boundaryVal_eq_one`, `IsHalfFactorialMonoid.card_le_mul_card_of_boundaryVal_le`: almost-integrality and boundary valuation bounds on integral extensions.
- `IsDedekindDomain.idealClass`, `IsDedekindDomain.primeIdealWeight`, `IsDedekindDomain.spanWeight`: totalized ideal-class map and weighted prime-ideal factor count.
- `IsDedekindDomain.isHalfFactorialMonoid_of_card_classGroup_le_two`, `IsDedekindDomain.exists_pos_lt_span_eq_pow_of_mul_span_eq_pow`, `IsDedekindDomain.exists_irreducible_span_eq_pow_orderOf`: Zaks–Carlitz sufficiency and irreducible generators of $P^{\mathrm{orderOf}([P])}$.

**Sources**: [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Zaks 1976](https://doi.org/10.1090/s0002-9904-1976-14130-4), *Half factorial domains*; [Zaks 1980](https://doi.org/10.1007/bf02788927), *Half-factorial domains*; [Coykendall 2003](https://doi.org/10.1016/s0022-4049(02)00303-1), *On the integral closure of a half-factorial domain*; [Maney 2003](https://doi.org/10.1016/s0021-8693(03)00433-2), *Boundary valuation domains*; [Coykendall 2005](https://doi.org/10.1201/9781420028249.ch3), *Extensions of Half-Factorial Domains*; [Carlitz 1960](https://doi.org/10.1090/s0002-9939-1960-0111741-2), *A Characterization of Algebraic Number Fields with Class Number Two*


### Dedekind Domain Elasticity, the Valenza–Narkiewicz Formula, and Carlitz's Theorem

`PaperLib.RingTheory.DedekindDomain.CarlitzElasticity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/CarlitzElasticity.lean) · 56 public theorems · 3 definitions · 803 lines

Building on `IsDedekindDomain.idealClass`, `IsDedekindDomain.primeIdealWeight`, `IsDedekindDomain.spanWeight`, and `davenportConst`, this module develops the class-group elasticity theory of Dedekind domains:

1. **UFD characterizations and unconditional elasticity upper bounds** (`IsDedekindDomain.tfae_uniqueFactorizationMonoid`, `IsDedekindDomain.elementElasticity_le_max_davenportConst`, `IsDedekindDomain.monoidElasticity_le_max_davenportConst`): equivalence of UFD, PID, $|\mathrm{Cl}(R)| = 1$, and $D(\mathrm{Cl}(R)) = 1$ for Dedekind domains with finite class group, multiset multiplicativity of `IsDedekindDomain.idealClass`, the prime-factor multiplicity bound $|\mathrm{normalizedFactors}(\pi R)| \le D(\mathrm{Cl}(R))$ for irreducibles $\pi \in R$, and the unconditional upper bound $\rho(R) \le \max(1, D(\mathrm{Cl}(R)) / 2)$.
2. **Nontrivial principal ideals and the Olson–Halter-Koch zero-sum dictionary** (`Ideal.IsNontrivialPrincipalIdeal`, `IsDedekindDomain.HeightOneSpectrum.primeIdealClass`, `IsDedekindDomain.HeightOneSpectrum.irreducible_iff_not_splitsIntoTwoZeroSumSubseqs`, `IsDedekindDomain.HeightOneSpectrum.nonempty_irreducible_span_eq_prod`, `IsDedekindDomain.HeightOneSpectrum.bddAbove_irreducible_span_eq_prod`, `davenportConst_classGroup_eq_sSup_irreducible`): correspondence between factorizations of height-one prime-ideal products into nontrivial principal ideals and splittable zero-sum sequences in $\mathrm{Cl}^+(R)$, irreducibility of generators of minimal zero-sum products, and the certified `sSup` formula for $D(\mathrm{Cl}(R))$.
3. **Valenza–Narkiewicz elasticity formula, Carlitz's theorem, and concrete $\mathbb{Z}$ witnesses** (`IsDedekindDomain.exists_factorizationLengths_davenportConst`, `IsDedekindDomain.monoidElasticity_eq_max_davenportConst`, `IsDedekindDomain.isHalfFactorialMonoid_iff_card_classGroup_le_two`, `isHalfFactorialMonoid_int`, `monoidElasticity_int`): realization of $\{2, D(\mathrm{Cl}(R))\} \subseteq \mathsf{L}(x)$ when $D(\mathrm{Cl}(R)) \ge 2$ and every nonzero ideal class contains a height-one prime, the exact formula $\rho(R) = \max(1, D(\mathrm{Cl}(R)) / 2)$, Carlitz's characterization `IsHalfFactorialMonoid R ↔ Nat.card (ClassGroup R) ≤ 2`, and active Dedekind witnesses on $\mathbb{Z}$.

**Main declarations**

- `Ideal.IsNontrivialPrincipalIdeal`, `IsDedekindDomain.HeightOneSpectrum.primeIdealClass`: nontrivial principal ideals and height-one additive prime-ideal classes.
- `IsDedekindDomain.tfae_uniqueFactorizationMonoid`, `IsDedekindDomain.elementElasticity_le_max_davenportConst`, `IsDedekindDomain.monoidElasticity_le_max_davenportConst`: UFD `TFAE` characterization and unconditional Davenport-constant upper bounds on element and monoid elasticities.
- `IsDedekindDomain.HeightOneSpectrum.exists_mul_isNontrivialPrincipal_eq_prod_iff`, `IsDedekindDomain.HeightOneSpectrum.irreducible_iff_not_splitsIntoTwoZeroSumSubseqs`, `IsDedekindDomain.HeightOneSpectrum.nonempty_irreducible_span_eq_prod`, `IsDedekindDomain.HeightOneSpectrum.bddAbove_irreducible_span_eq_prod`, `davenportConst_classGroup_eq_sSup_irreducible`: Olson–Halter-Koch zero-sum dictionary and nonempty bounded-above `sSup` characterization of $D(\mathrm{Cl}(R))$.
- `IsDedekindDomain.exists_factorizationLengths_davenportConst_of_ne_zero`, `IsDedekindDomain.monoidElasticity_eq_max_davenportConst`, `IsDedekindDomain.isHalfFactorialMonoid_iff_card_classGroup_le_two`: Valenza–Narkiewicz elasticity formula and Carlitz's half-factoriality theorem.
- `IsDedekindDomain.HeightOneSpectrum.primeIdealClass_surjective_int`, `isHalfFactorialMonoid_int`, `monoidElasticity_int`: concrete `[Nontrivial]` Dedekind witnesses on $\mathbb{Z}$.

**Sources**: [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Carlitz 1960](https://doi.org/10.1090/s0002-9939-1960-0111741-2), *A Characterization of Algebraic Number Fields with Class Number Two*; [Zaks 1976](https://doi.org/10.1090/s0002-9904-1976-14130-4), *Half factorial domains*; [Anderson & Anderson 1992](https://doi.org/10.1016/0022-4049(92)90144-5), *Elasticity of factorizations in integral domains*; [Narkiewicz 1979](https://doi.org/10.4064/cm-42-1-319-330), *Finite abelian groups and factorization problems*; [Valenza 1990](https://doi.org/10.1016/0022-314x(90)90074-2), *Elasticity of factorization in number fields*; [Anderson, Anderson, Chapman & Smith 1993](https://doi.org/10.1090/s0002-9939-1993-1106176-1), *Rational Elasticity of Factorizations in Krull Domains*


### Nagata's Localization Theorem, Prime Capitulation, and Prime-Element Invariance

`PaperLib.RingTheory.DedekindDomain.ClassGroup.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/ClassGroup/Localization.lean) · 61 public theorems · 8 definitions · 1,004 lines

For a Dedekind domain `R` and a multiplicative submonoid `W ≤ R⁰`, any localization `B` of `R` at `W` is again a Dedekind domain receiving `R` injectively, and extension of fractional ideals induces `ClassGroup.extendedHom R B : ClassGroup R →* ClassGroup B`. This module establishes:

1. **Prime Capitulation Locus (`PaperLib.IsDedekindDomain.localizationPrimes`)**: height-one primes of `R` meeting `W`, monotonicity, vanishing on `⊥` and `IsUnit.submonoid R`, simplification on `Submonoid.powers a` to `{v | a ∈ v.asIdeal}`, and finiteness for `a ≠ 0`.
2. **Nagata's Localization Theorem (`PaperLib.IsLocalization.idealComap0`, `PaperLib.ClassGroup.localizationClassGroupEquiv`)**: multiplicative contraction on nonzero ideals splitting extension, surjectivity of `ClassGroup.extendedHom R B`, finiteness and Lagrange divisibility transfer, kernel generation by `localizationPrimes W`, and the quotient isomorphism.
3. **PID / UFD Criteria and Prime-Element Invariance**: four-way `List.TFAE` equivalence for `Subsingleton (ClassGroup B)`, `IsPrincipalIdealRing B`, `UniqueFactorizationMonoid B`, and top-closure of `localizationPrimes W`, `PaperLib.IsLocalization.Away` specializations, and Nagata's isomorphism and PID / UFD invariance under unit-and-prime submonoids.
4. **Quadratic-Order Witnesses over `ℤ[√-5]`**: `R = QuadraticAlgebra ℤ (-5) 0` is a non-PID Dedekind domain whose localization `Localization.Away (2 : R)` becomes a PID with trivial class group, whereas `Localization.Away (11 : R)` at the inert prime `11` retains class number `2`.

**Main declarations**

- `PaperLib.IsDedekindDomain.localizationPrimes`, `PaperLib.IsDedekindDomain.mem_localizationPrimes_iff`, `PaperLib.IsDedekindDomain.notMem_localizationPrimes_iff_disjoint`, `PaperLib.IsDedekindDomain.localizationPrimes_mono`, `PaperLib.IsDedekindDomain.localizationPrimes_bot`, `PaperLib.IsDedekindDomain.localizationPrimes_isUnitSubmonoid`, `PaperLib.IsDedekindDomain.localizationPrimes_powers`, `PaperLib.IsDedekindDomain.finite_localizationPrimes_powers`.
- `PaperLib.Localization.Away.instIsDomain`, `PaperLib.Localization.Away.instIsDedekindDomain`, `PaperLib.RingEquiv.isDedekindDomain`, `PaperLib.IsLocalization.under_ne_bot_of_ne_bot`, `PaperLib.IsLocalization.idealComap0`, `PaperLib.IsLocalization.coe_idealComap0`, `PaperLib.IsLocalization.map_idealComap0`, `PaperLib.IsLocalization.not_idealComap0_le_asIdeal`.
- `PaperLib.ClassGroup.localization_extendedHom_mk0_comap`, `PaperLib.ClassGroup.localization_extendedHom_surjective`, `PaperLib.ClassGroup.finite_of_isLocalization`, `PaperLib.ClassGroup.natCard_dvd_of_isLocalization`, `PaperLib.ClassGroup.ker_localization_extendedHom`, `PaperLib.ClassGroup.localizationClassGroupEquiv`, `PaperLib.ClassGroup.subsingleton_localization_iff`, `PaperLib.ClassGroup.awayClassGroupEquiv`.
- `PaperLib.IsLocalization.isPrincipalIdealRing_iff_closure_localizationPrimes_eq_top`, `PaperLib.IsLocalization.uniqueFactorizationMonoid_iff_closure_localizationPrimes_eq_top`, `PaperLib.IsLocalization.subsingleton_classGroup_tfae`, `PaperLib.IsLocalization.Away.isPrincipalIdealRing_iff`, `PaperLib.IsLocalization.Away.uniqueFactorizationMonoid_iff`.
- `PaperLib.ClassGroup.ker_localization_extendedHom_eq_bot_of_forall_isPrincipal`, `PaperLib.ClassGroup.localization_extendedHom_bijective_of_forall_isPrincipal`, `PaperLib.ClassGroup.localizationMulEquivOfForallIsPrincipal`, `PaperLib.IsDedekindDomain.isPrincipal_of_mem_localizationPrimes_of_le_closure`, `PaperLib.IsDedekindDomain.isPrincipal_of_mem_localizationPrimes_of_le_closure_prime`, `PaperLib.ClassGroup.localizationMulEquivOfPrimeSubmonoid`, `PaperLib.ClassGroup.localizationMulEquivOfLeClosurePrime`, `PaperLib.IsLocalization.isPrincipalIdealRing_iff_of_le_closure`, `PaperLib.IsLocalization.isPrincipalIdealRing_iff_of_le_closure_prime`, `PaperLib.IsLocalization.uniqueFactorizationMonoid_iff_of_le_closure`, `PaperLib.IsLocalization.uniqueFactorizationMonoid_iff_of_le_closure_prime`.
- `PaperLib.QuadraticAlgebra.instIsDedekindDomainSqrtNegFive`, `PaperLib.QuadraticAlgebra.not_isPrincipalIdealRing_sqrtNegFive`, `PaperLib.QuadraticAlgebra.isPrincipalIdealRing_away_two_sqrtNegFive`, `PaperLib.QuadraticAlgebra.subsingleton_classGroup_away_two_sqrtNegFive`, `PaperLib.QuadraticAlgebra.not_isPrincipalIdealRing_away_eleven_sqrtNegFive`.

**Literature-linked results**

- *theorem, exact match* — Proves surjectivity of Cl(R) → Cl(W⁻¹ R), identifies its kernel with the subgroup generated by primes meeting W, proves divisibility of class numbers, proves Nagata's PID/UFD invariance theorem when inverting prime elements, and illustrates both collapse (inverting 2) and invariance (inverting prime 11) in ℤ[√-5]. (8 declarations; Bourbaki 1989)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### The Units–Principal–Class Group Sequence, Picard Naturality, and Capitulation

`PaperLib.RingTheory.DedekindDomain.ClassGroup.Picard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/ClassGroup/Picard.lean) · 53 public theorems · 6 definitions · 824 lines

This module develops the exact sequences, functorial Picard comparisons, relative capitulation isomorphisms, and concrete trivial and nontrivial class-group witnesses over integral domains and Dedekind domains:

1. **Units–principal–class group exact sequence**: along any faithful algebra map `R → A`, the induced unit homomorphism `Rˣ →* Aˣ` is injective (`PaperLib.Units.map_algebraMap_injective`) and forms a multiplicatively exact pair with `Aˣ →* (Submodule R A)ˣ` (`PaperLib.Submodule.mulExact_unitsMap_algebraMap_spanSingleton`). Over an integral domain `R` with any fraction field `K`, the principal fractional ideal map `toPrincipalIdeal R K` has kernel `(Units.map (algebraMap R K : R →* K)).range` (`PaperLib.FractionalIdeal.ker_toPrincipalIdeal`, `PaperLib.FractionalIdeal.mulExact_unitsMap_toPrincipalIdeal`), inducing a canonical group isomorphism `PaperLib.FractionalIdeal.quotientUnitsRangeEquivPrincipalIdeals R K`, while `ClassGroup.mk K` is surjective (`PaperLib.ClassGroup.mk_surjective`) with kernel `(toPrincipalIdeal R K).range` (`PaperLib.ClassGroup.ker_mk`, `PaperLib.ClassGroup.mulExact_toPrincipalIdeal_mk`).
2. **Evaluation and functorial naturality of `ClassGroup.equivPic`**: invertible fractional ideals in faithful localizations (`PaperLib.FractionalIdeal.instModuleInvertibleCoeUnits`) and nonzero ideals of Dedekind domains (`PaperLib.Ideal.instModuleInvertibleCoeNonZeroDivisors`) are invertible `R`-modules; `ClassGroup.equivPic R` sends `ClassGroup.mk K I` to `CommRing.Pic.mk R (I : FractionalIdeal R⁰ K)` (`PaperLib.ClassGroup.equivPic_mk`) and `ClassGroup.mk0 J` to `CommRing.Pic.mk R (J : Ideal R)` (`PaperLib.ClassGroup.equivPic_mk0`); and `ClassGroup.equivPic` intertwines `ClassGroup.map`, `ClassGroup.extendedHom`, and `ClassGroup.mulEquiv` with `CommRing.Pic.mapRingHom` and `CommRing.Pic.mapAlgebra` across arbitrary universe levels (`PaperLib.ClassGroup.mapRingHom_equivPic`, `PaperLib.ClassGroup.mapAlgebra_equivPic`, `PaperLib.ClassGroup.equivPic_mulEquiv`).
3. **Invertible submodule class map and relative capitulation exact sequence**: for any torsion-free extension `A → B` of integral domains, `PaperLib.ClassGroup.unitsSubmoduleToClassGroup A B` fits into the five-term exact sequence `1 → Aˣ → Bˣ → (Submodule A B)ˣ → ClassGroup A → ClassGroup B` (`PaperLib.ClassGroup.ker_unitsSubmoduleToClassGroup`, `PaperLib.ClassGroup.range_unitsSubmoduleToClassGroup`, `PaperLib.ClassGroup.mulExact_unitsMap_spanSingleton_unitsSubmoduleToClassGroup`, `PaperLib.ClassGroup.mulExact_unitsSubmoduleToClassGroup_extendedHom`), identifying the quotient of `(Submodule A B)ˣ` modulo principal `A`-submodules with the capitulation subgroup `(ClassGroup.extendedHom A B).ker` (`PaperLib.ClassGroup.unitsSubmoduleQuotEquivKerExtendedHom`), and with `ClassGroup A` itself whenever `ClassGroup B` is trivial (`PaperLib.ClassGroup.unitsSubmoduleQuotEquivOfSubsingleton`).
4. **Principal and quadratic-order witnesses**: `ClassGroup ℤ` and `CommRing.Pic ℤ` have order `1` (`PaperLib.ClassGroup.natCard_int`, `PaperLib.CommRing.Pic.natCard_int`), whereas for `ℤ[√-5]` both `ClassGroup (QuadraticAlgebra ℤ (-5) 0)` and `CommRing.Pic (QuadraticAlgebra ℤ (-5) 0)` are nontrivial of order `2` (`PaperLib.CommRing.Pic.natCard_quadraticAlgebra_neg_five`, `PaperLib.ClassGroup.instNontrivialQuadraticAlgebraNegFive`, `PaperLib.CommRing.Pic.instNontrivialQuadraticAlgebraNegFive`), and the capitulation kernel into `FractionRing (QuadraticAlgebra ℤ (-5) 0)` is nontrivial (`PaperLib.ClassGroup.nontrivial_ker_extendedHom_fractionRing_quadraticAlgebra_neg_five`).

**Main declarations**

- `PaperLib.Units.map_algebraMap_injective`, `PaperLib.Submodule.mulExact_unitsMap_algebraMap_spanSingleton`: injectivity of `Rˣ →* Aˣ` and exactness at `Aˣ` for a faithful algebra `R → A`.
- `PaperLib.FractionalIdeal.ker_toPrincipalIdeal`, `PaperLib.FractionalIdeal.mulExact_unitsMap_toPrincipalIdeal`, `PaperLib.FractionalIdeal.quotientUnitsRangeEquivPrincipalIdeals`: exactness at `Kˣ` and first isomorphism `Kˣ ⧸ (Units.map (algebraMap R K : R →* K)).range ≃* (toPrincipalIdeal R K).range`.
- `PaperLib.ClassGroup.mk_surjective`, `PaperLib.ClassGroup.ker_mk`, `PaperLib.ClassGroup.mulExact_toPrincipalIdeal_mk`: surjectivity, kernel, and exactness of `ClassGroup.mk K` for any fraction field `K`.
- `PaperLib.FractionalIdeal.instModuleInvertibleCoeUnits`, `PaperLib.Ideal.instModuleInvertibleCoeNonZeroDivisors`: `Module.Invertible` instances on invertible fractional ideals and nonzero Dedekind ideals.
- `PaperLib.ClassGroup.equivPic_mk`, `PaperLib.ClassGroup.equivPic_symm_mk`, `PaperLib.ClassGroup.equivPic_mk0`, `PaperLib.ClassGroup.equivPic_symm_mk0`: explicit evaluation of `ClassGroup.equivPic` and its inverse.
- `PaperLib.ClassGroup.extendedHom_eq_map`, `PaperLib.ClassGroup.mapAlgebra_equivPic`, `PaperLib.ClassGroup.mapAlgebra_comp_equivPic`, `PaperLib.ClassGroup.equivPic_symm_mapAlgebra`, `PaperLib.ClassGroup.mapRingHom_equivPic`, `PaperLib.ClassGroup.mapRingHom_comp_equivPic`, `PaperLib.ClassGroup.equivPic_symm_mapRingHom`, `PaperLib.ClassGroup.equivPic_mulEquiv`, `PaperLib.ClassGroup.equivPic_comp_mulEquiv`: universe-polymorphic functorial naturality of `ClassGroup.equivPic`.
- `PaperLib.ClassGroup.unitsSubmoduleToClassGroup`, `PaperLib.ClassGroup.ker_unitsSubmoduleToClassGroup`, `PaperLib.ClassGroup.range_unitsSubmoduleToClassGroup`, `PaperLib.ClassGroup.unitsSubmoduleQuotEquivKerExtendedHom`, `PaperLib.ClassGroup.unitsSubmoduleQuotEquivOfSubsingleton`: invertible submodule class homomorphism and relative capitulation exact sequence and quotient isomorphisms.
- `PaperLib.ClassGroup.natCard_int`, `PaperLib.CommRing.Pic.natCard_int`, `PaperLib.CommRing.Pic.natCard_quadraticAlgebra_neg_five`, `PaperLib.ClassGroup.nontrivial_quadraticAlgebra_neg_five`, `PaperLib.CommRing.Pic.nontrivial_quadraticAlgebra_neg_five`, `PaperLib.ClassGroup.nontrivial_ker_extendedHom_fractionRing_quadraticAlgebra_neg_five`: positive and negative cardinality and nontriviality witnesses over `ℤ` and `ℤ[√-5]`.

**Literature-linked results**

- *theorem, exact match* — Proves multiplicative exactness of the units–principal–class sequence and the relative capitulation sequence, establishes functorial naturality of ClassGroup.equivPic along algebra and ring homomorphisms, and verifies |Cl(ℤ)| = 1 and |Pic(ℤ[√-5])| = 2. (8 declarations; Weibel 2013)

**Sources**: Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Zero-Sum Sequences and the Davenport Constant

`PaperLib.RingTheory.DedekindDomain.DavenportConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/DavenportConstant.lean) · 43 public theorems · 5 definitions · 693 lines

This module develops the additive-combinatorial theory of zero-sum sequences, minimal (unsplittable) zero-sum sequences, and the Davenport constant of additive commutative monoids and finite additive abelian groups:

1. **Zero-sum and minimal zero-sum sequences** (`IsZeroSumSeq`, `SplitsIntoTwoZeroSumSubseqs`, `IsMinimalZeroSumSeq`) for finite tuples `Fin n → G` over any additive commutative monoid `G`, together with invariance under additive equivalences (`AddEquiv.isZeroSumSeq_comp_iff`, `AddEquiv.splitsIntoTwoZeroSumSubseqs_comp_iff`, `AddEquiv.isMinimalZeroSumSeq_comp_iff`) and subset/sign characterizations over additive abelian groups (`IsMinimalZeroSumSeq.ne_zero`, `isMinimalZeroSumSeq_pair_neg`).
2. **Extended and finite Davenport constants** (`enatDavenportConst`, `davenportConst`): $D_\infty(G) \in \mathbb{N} \cup \{\infty\}$ for arbitrary additive commutative monoids and $D(G) \in \mathbb{N}$ for finite additive commutative monoids, avoiding unbounded `ℕ`-`sSup` defaults while agreeing via `(davenportConst G : ℕ∞) = enatDavenportConst G` on every finite additive abelian group (`coe_davenportConst_eq_enatDavenportConst`).
3. **Pigeonhole bound, attainment, subsequence extraction, and small-order characterizations**: prefix-sum pigeonhole bound `IsMinimalZeroSumSeq.le_card` ($\ell \le |G|$), positivity and upper bound $1 \le D(G) \le |G|$ (`davenportConst_pos`, `davenportConst_le_card`), attainment by a minimal zero-sum sequence of length $D(G)$ (`exists_isMinimalZeroSumSeq_davenportConst`), existence of nonempty zero-sum subsequences for $\ell \ge D(G)$ (`hasZeroSumSubseq_of_davenportConst_le`), characterizations $D(G) = 1 \iff |G| = 1$ and $D(G) \le 2 \iff |G| \le 2$ (`davenportConst_eq_one_iff`, `davenportConst_eq_one_iff_card_eq_one`, `davenportConst_le_two_iff_card_le_two`), and concrete evaluations $D(\mathbb{Z}/2\mathbb{Z}) = 2$, $D(\mathbb{Z}/3\mathbb{Z}) = 3$, and $D_\infty(\mathbb{Z}) = \infty$.

**Main declarations**

- `IsZeroSumSeq`, `SplitsIntoTwoZeroSumSubseqs`, `IsMinimalZeroSumSeq`: zero-sum, splittable, and minimal zero-sum predicates on `Fin n → G`.
- `enatDavenportConst`, `davenportConst`: extended ($\mathbb{N}_\infty$-valued) and finite ($\mathbb{N}$-valued) Davenport constants.
- `IsMinimalZeroSumSeq.le_card`, `davenportConst_pos`, `davenportConst_le_card`, `coe_davenportConst_eq_enatDavenportConst`, `exists_isMinimalZeroSumSeq_davenportConst`: pigeonhole bound, positivity, extended-value agreement, and extremal attainment.
- `hasZeroSumSubseq_of_davenportConst_le`: nonempty zero-sum subsequence existence for sequences of length at least `davenportConst G`.
- `davenportConst_eq_one_iff`, `davenportConst_eq_one_iff_card_eq_one`, `davenportConst_le_two_iff_card_le_two`: characterizations of groups with $D(G) = 1$ and $D(G) \le 2$.

**Sources**: [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Olson 1969](https://doi.org/10.1016/0022-314x(69)90021-3), *A combinatorial problem on finite Abelian groups, I*; [Olson 1969](https://doi.org/10.1016/0022-314x(69)90037-7), *A combinatorial problem on finite Abelian groups, II*; [Narkiewicz 1979](https://doi.org/10.4064/cm-42-1-319-330), *Finite abelian groups and factorization problems*


### Finite-Character Almost Dedekind Domains

`PaperLib.RingTheory.DedekindDomain.FiniteCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/FiniteCharacter.lean) · 15 public theorems · 1 definitions · 294 lines

Characterizes Dedekind domains among almost Dedekind domains via the finite maximal character property: every nonzero element lies in only finitely many nonzero maximal ideals.

**Main declarations**

- `HasFiniteMaxCharacter`, `hasFiniteMaxCharacter_def`, `hasFiniteMaxCharacter_iff`: the finite maximal character property for commutative rings.
- `hasFiniteMaxCharacter_iff_forall_ideal`, `hasFiniteMaxCharacter_iff_maximalSpectrum`, `HasFiniteMaxCharacter.of_isField`, `HasFiniteMaxCharacter.of_isDedekindDomain`, `RingEquiv.hasFiniteMaxCharacter_iff`: ideal-level and maximal-spectrum equivalences, field and Dedekind domain instances, and ring-equivalence invariance.
- `isNoetherianRing_of_isAlmostDedekindDomain_and_hasFiniteMaxCharacter`, `isDedekindDomain_of_isAlmostDedekindDomain_and_hasFiniteMaxCharacter`, `isDedekindDomain_iff_isAlmostDedekindDomain_and_hasFiniteMaxCharacter`: an integral domain is a Dedekind domain if and only if it is an almost Dedekind domain of finite maximal character.
- `Int.hasFiniteMaxCharacter`, `Int.isDedekindDomain_and_hasFiniteMaxCharacter`, `Polynomial.not_hasFiniteMaxCharacter_int`, `exists_nontrivial_hasFiniteMaxCharacter`, `exists_nontrivial_not_hasFiniteMaxCharacter`: positive and negative nontrivial witnesses.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Gilmer 1964](https://doi.org/10.1090/s0002-9939-1964-0166212-8), *Integral Domains Which are Almost Dedekind*


### Global Dimension Characterization and Residue Cardinality Bounds for Dedekind Domains

`PaperLib.RingTheory.DedekindDomain.GlobalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/GlobalDimension.lean) · 13 public theorems · 0 definitions · 546 lines

This module establishes two classical structural theorems for Dedekind domains on top of `Mathlib` and `TauCeti.RingTheory.GlobalDimension`:

1. **Hereditary domains are Dedekind domains** ($\mathrm{gldim}(A) \le 1 \iff A$ is a Dedekind domain): for an integral domain $A$, every nonzero projective ideal is finitely generated and invertible as a fractional ideal via the dual-basis argument. Conversely, every ideal of a Dedekind domain is projective, and by dimension shifting on cyclic modules $A / I$ this yields the biconditional equivalence `IsDomain.isDedekindDomain_iff_globalDimension_le_one`, together with `IsDedekindDomain.globalDimension_eq_one_of_not_isField` for non-field Dedekind domains.
2. **Kearnes--Oman cardinality bound for DVRs and Dedekind domains**: every discrete valuation ring $V$ satisfies $|V| \le |\kappa_V|^{\aleph_0}$ by embedding $V$ into $\prod_{r \ge 1} V / \pi^r V$ via the Hausdorff property of the maximal ideal and induction on $|V / \pi^r V| = |\kappa_V|^r$. Localizing a Dedekind domain $A$ at any nonzero maximal ideal $\mathfrak{m}$ yields $|A| \le |A / \mathfrak{m}|^{\aleph_0}$, and in particular $|A| \le \mathfrak{c}$ whenever $A / \mathfrak{m}$ is finite.

**Main declarations**

- `IsDomain.fg_and_isUnit_fractionalIdeal_of_projective_ideal`: every nonzero projective ideal of an integral domain is finitely generated and invertible as a fractional ideal.
- `IsDomain.isDedekindDomain_of_forall_projective_ideal`: an integral domain in which every ideal is projective is a Dedekind domain.
- `IsDomain.forall_projective_ideal_of_globalDimension_le_one`: a commutative ring of global dimension at most $1$ has all ideals projective.
- `IsDedekindDomain.forall_projective_ideal`: every ideal of a Dedekind domain is projective.
- `IsDedekindDomain.globalDimension_le_one`: every Dedekind domain has global dimension at most $1$.
- `IsDomain.isDedekindDomain_iff_globalDimension_le_one`: an integral domain is a Dedekind domain if and only if its global dimension is at most $1$.
- `IsDedekindDomain.globalDimension_eq_one_of_not_isField`: a Dedekind domain that is not a field has global dimension equal to $1$.
- `IsDiscreteValuationRing.card_le_card_residueField_pow_aleph0`: Kearnes--Oman cardinality bound $|V| \le |\kappa_V|^{\aleph_0}$ for a discrete valuation ring $V$.
- `IsDedekindDomain.card_le_card_quotient_pow_aleph0`: Kearnes--Oman cardinality bound $|A| \le |A / \mathfrak{m}|^{\aleph_0}$ for a Dedekind domain $A$ and nonzero maximal ideal $\mathfrak{m}$.
- `IsDedekindDomain.card_le_continuum_of_finite_quotient`: $|A| \le \mathfrak{c}$ for a Dedekind domain $A$ with a nonzero maximal ideal having finite quotient.
- `IsDomain.globalDimension_int_le_one`, `IsDomain.globalDimension_rat_le_one`, `Polynomial.not_globalDimension_int_le_one`: concrete nontrivial positive and negative witnesses.

**Sources**: [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Serre 1968, *Corps locaux*; [Auslander 1955](https://doi.org/10.1017/s0027763000023291), *On the Dimension of Modules and Algebras (III): Global Dimension*; [Auslander & Buchsbaum 1957](https://doi.org/10.1090/s0002-9947-1957-0086822-7), *Homological Dimension in Local Rings*


### Irreducible Factorizations, Atomic Monoids, Half-Factorial Monoids, and Elasticities

`PaperLib.RingTheory.DedekindDomain.HalfFactorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/HalfFactorial.lean) · 82 public theorems · 10 definitions · 811 lines

Flags: 3 formalization caveats

This module develops the arithmetic factorization theory of commutative monoids and commutative monoids with zero: irreducible factorizations, atomic elements, and factorization length sets `factorizationLengths x ⊆ ℕ`; the global factorization hierarchy (`IsAtomicMonoid`, `IsBoundedFactorizationMonoid`, `IsHalfFactorialMonoid`, `IsLengthFactorial`, `WfDvdMonoid`, `UniqueFactorizationMonoid`, and `IsDedekindDomain`); extended `ℝ≥0∞`-valued element and monoid elasticities (`elementElasticity`, `monoidElasticity`); invariance under associates and multiplicative equivalences; and elasticity characterizations of half-factoriality.

**Main declarations**

- `IsIrreducibleFactorization`, `IsAtomicElement`, `factorizationLengths`: irreducible factorizations, atomic elements, and length sets $\mathsf{L}(x) \subseteq \mathbb{N}$.
- `IsAtomicMonoid`, `IsBoundedFactorizationMonoid`, `IsHalfFactorialMonoid`, `IsLengthFactorial`: atomic, bounded factorization, half-factorial, and length-factorial monoids with zero.
- `bfmMaxLength`: `WithTop ℕ`-valued maximum factorization length witnessing ACCP on bounded factorization monoids.
- `elementElasticity`, `monoidElasticity`: `ℝ≥0∞`-valued element elasticity $\rho(x)$ and global monoid elasticity $\rho(M_0)$.

**Sources**: [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*; [Zaks 1976](https://doi.org/10.1090/s0002-9904-1976-14130-4), *Half factorial domains*; [Anderson & Anderson 1992](https://doi.org/10.1016/0022-4049(92)90144-5), *Elasticity of factorizations in integral domains*


### Irreducible Polynomial Replacements over Dedekind Domains

`PaperLib.RingTheory.DedekindDomain.IrreducibleReplacement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/IrreducibleReplacement.lean) · 8 public theorems · 0 definitions · 392 lines

This module establishes the bounded-index prime finiteness theorem and the simultaneous monic irreducible polynomial replacement theorem over Dedekind domains with infinitely many maximal ideals, together with the induced adic-valuation preservation corollaries. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Polynomial.finite_heightOneSpectrum_card_quotient_le`: over a Dedekind domain `D`, only finitely many height-one primes `P` have finite quotient `D ⧸ P.asIdeal` of cardinality at most `d`.
- `Polynomial.infinite_heightOneSpectrum_of_infinite_isMaximal`: a Dedekind domain with infinitely many maximal ideals is not a field and has infinitely many height-one primes.
- `Polynomial.exists_monic_irreducible_replacements`: given non-constant monic polynomials `g : Fin q → D[X]` over a Dedekind domain `D` with infinitely many maximal ideals, and `m : ℕ`, there exist monic polynomials `f : Fin q → D[X]` of the same degrees that become pairwise non-associated irreducibles over the fraction field `K` and satisfy `f i - g i ∈ (P.asIdeal ^ (m + 1)).map C` at all height-one primes `P` with finite residue ring of cardinality at most `∑ j, (g j).natDegree`.
- `Polynomial.mem_pow_iff_of_sub_mem_map_C`: congruence `f - g ∈ (P ^ n).map C` preserves membership `f.eval a ∈ P ^ k ↔ g.eval a ∈ P ^ k` for all `a : D` and `k ≤ n`.
- `Polynomial.intValuation_eval_eq_of_sub_mem_map_C` and `Polynomial.valuation_eval_eq_of_sub_mem_map_C`: congruence `f - g ∈ (P.asIdeal ^ (m + 1)).map C` preserves `P`-adic valuations whenever either value is at least `WithZero.exp (-(m : ℤ))`.
- `Polynomial.infinite_isMaximal_int` and `Polynomial.exists_monic_irreducible_replacements_int`: non-vacuity witnesses on `ℤ` and `ℚ`.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Extension-Ring Conductors and Coykendall's Overring Transfer Theorem

`PaperLib.RingTheory.DedekindDomain.OverringTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/OverringTransfer.lean) · 18 public theorems · 1 definitions · 522 lines

This module develops the extension-ring conductor ideal $\mathfrak{f} = (R : S) \subseteq S$ of a commutative ring $R$ in a commutative $R$-algebra $S$, its bridges to `TauCeti`'s base-ring annihilator conductor, `PaperLib`'s subalgebra conductor ideal, and `Mathlib`'s monogenic conductor, quotient-unit power descent modulo $\mathfrak{f}$, and Coykendall's Dedekind overring transfer theorem. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Algebra.conductor`: extension-ring conductor ideal $\mathfrak{f} = (R : S) \subseteq S$.

**Main results**

- `Algebra.conductor_subset_range`, `Algebra.le_conductor_iff`, `Algebra.conductor_eq_top_iff`: characterization of `Algebra.conductor R S` as the largest ideal of $S$ inside `Set.range (algebraMap R S)` and its surjectivity criterion.
- `Algebra.comap_conductor`, `Algebra.conductor_eq_range_conductorIdeal`, `Algebra.conductor_eq_of_range_eq_adjoin`, `Algebra.conductor_adjoin_singleton`: bridges to `TauCeti.Algebra.conductor`, `Subalgebra.conductorIdeal`, and `_root_.conductor`.
- `exists_pow_mem_range_algebraMap_of_isCoprime_conductor`: power descent into `Set.range (algebraMap R S)` for elements coprime to `Algebra.conductor R S` when `(S ⧸ Algebra.conductor R S)ˣ` is finite.
- `IsHalfFactorialMonoid.exists_irreducible_span_algebraMap_eq_pow_orderOf`, `IsHalfFactorialMonoid.orderOf_classGroup_le_two_of_forall_ne_one_exists_prime`, `IsHalfFactorialMonoid.card_classGroup_le_two_of_forall_ne_one_exists_prime`, `IsHalfFactorialMonoid.overring_of_forall_ne_one_exists_prime`: Coykendall's prime-power generator descent, class-exponent and class-number bounds $\le 2$, and half-factorial overring transfer theorem.

**Sources**: [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Coykendall 2003](https://doi.org/10.1016/s0022-4049(02)00303-1), *On the integral closure of a half-factorial domain*; [Coykendall 2005](https://doi.org/10.1201/9781420028249.ch3), *Extensions of Half-Factorial Domains*; [Anderson, Chapman & Smith 1994](https://doi.org/10.4153/cmb-1994-063-2), *Overrings of Half-Factorial Domains*


### Intrinsic Factorization Norm and Relative Ideal Norm

`PaperLib.RingTheory.DedekindDomain.RelativeIdealNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/RelativeIdealNorm.lean) · 29 public theorems · 1 definitions · 406 lines

For any commutative ring $D$ and any Dedekind domain $R$ equipped with a $D$-algebra structure, this module introduces the intrinsic prime-factorization relative ideal norm `PaperLib.Ideal.factorizationNorm D I` as the product of $(\mathfrak{P} \cap D)^{f(\mathfrak{P}/D)}$ over the normalized prime factors $\mathfrak{P}$ of $I$, establishes its unconditional evaluation, prime-product, and multiplicativity identities without any separability, finiteness, or characteristic assumptions, and compares it with Mathlib's relative ideal norm `Ideal.relNorm D I` over finite torsion-free extensions of Dedekind domains (including principal fractional-$D$-ideal field-norm identities and $\mathbb{Z}$-base quotient-cardinality formulas, together with positive and negative examples over $\mathbb{Z}$).

**Main definitions**

- `PaperLib.Ideal.factorizationNorm`: intrinsic prime-factorization relative ideal norm $N_{R/D}^{\mathrm{fac}}(I) = \prod_{\mathfrak{P}} (\mathfrak{P} \cap D)^{f(\mathfrak{P}/D)}$ for any ideal $I$ in a Dedekind domain $R$ over a commutative ring $D$.

**Main results**

- `PaperLib.Ideal.factorizationNorm_def`, `PaperLib.Ideal.factorizationNorm_bot`, `PaperLib.Ideal.factorizationNorm_bot_eq_top`, `PaperLib.Ideal.factorizationNorm_one`, `PaperLib.Ideal.factorizationNorm_top`: unfolding equation and evaluations at $\bot$, $1$, and $\top$.
- `PaperLib.Ideal.factorizationNorm_prime`, `PaperLib.Ideal.factorizationNorm_prime_of_liesOver`, `PaperLib.Ideal.factorizationNorm_prime_finrank`, `PaperLib.Ideal.factorizationNorm_prime_finrank_quotient`: evaluation of `PaperLib.Ideal.factorizationNorm` on nonzero prime ideals in terms of inertia degree and residue quotient rank.
- `PaperLib.Ideal.factorizationNorm_mul`, `PaperLib.Ideal.factorizationNorm_pow`, `PaperLib.Ideal.factorizationNorm_multisetProd_primes`, `PaperLib.Ideal.factorizationNorm_prod_primes`, `PaperLib.Ideal.factorizationNorm_finProd_primes`, `PaperLib.Ideal.factorizationNorm_finProd_primes_finrank`: unconditional multiplicativity, power compatibility, and multiset/`Finset`/`Fin k` prime-product formulas for `PaperLib.Ideal.factorizationNorm`.
- `PaperLib.Ideal.relNorm_eq_pow_inertiaDeg`, `PaperLib.Ideal.relNorm_eq_pow_finrank_quotient`: prime-ideal formulas for `Ideal.relNorm` over a Dedekind base with perfect fraction field, including $\mathfrak{P} = \bot$.
- `PaperLib.Ideal.relNorm_prod_primes`, `PaperLib.Ideal.relNorm_finProd_primes`, `PaperLib.Ideal.relNorm_finProd_primes_finrank`, `PaperLib.Ideal.relNorm_multisetProd_primes`, `PaperLib.Ideal.relNorm_eq_prod_normalizedFactors`: prime-product and normalized-factor formulas for `Ideal.relNorm`.
- `PaperLib.Ideal.relNorm_eq_factorizationNorm`: agreement $N_{R/D}(I) = N_{R/D}^{\mathrm{fac}}(I)$ for every nonzero ideal $I \ne \bot$.
- `PaperLib.Ideal.coeIdeal_relNorm_span_singleton`, `PaperLib.Ideal.coeIdeal_factorizationNorm_span_singleton`: compatibility of `Ideal.relNorm` and `PaperLib.Ideal.factorizationNorm` on principal ideals with the principal fractional $D$-ideal generated by the field norm $N_K^F$.
- `PaperLib.Ideal.relNorm_int_eq_span_natCard_quotient`, `PaperLib.Ideal.factorizationNorm_int_eq_span_natCard_quotient`, `PaperLib.Ideal.factorizationNorm_int_span_two`, `PaperLib.Ideal.factorizationNorm_int_bot_ne_relNorm`: $\mathbb{Z}$-base quotient-cardinality formulas, concrete evaluation on $(2) \subset \mathbb{Z}$, and sharpness example at $\bot \subset \mathbb{Z}$.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Janusz 1996](https://doi.org/10.1090/gsm/007), *Algebraic Number Fields*


### Smoothness over Perfect Fields and Power-Series Geometric Integrality

`PaperLib.RingTheory.DedekindDomain.SmoothIntegrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/SmoothIntegrality.lean) · 19 public theorems · 1 definitions · 326 lines

This module establishes two general commutative-algebraic and scheme-theoretic criteria over base fields:

1. Over a perfect field $k$, a finitely generated commutative $k$-algebra $B$ is smooth over $k$ (`Algebra.Smooth k B`) if and only if $B$ is a regular ring (`IsRegularRing B`). When $B$ is an integral domain of Krull dimension at most $1$, $B$ is a Dedekind domain if and only if $B$ is smooth over $k$; in particular, every finitely generated Dedekind domain over a perfect field is smooth.
2. For any commutative ring $k$ and commutative $k$-algebra $K$, the canonical $K$-algebra homomorphism `PowerSeries.tensorToPowerSeries` ($K \otimes_k k\llbracket X \rrbracket \to_K K\llbracket X \rrbracket$) is injective whenever $k$ is a field, so any $k$-algebra $B$ embedding into $k\llbracket X \rrbracket$ remains an integral domain over every domain $k$-algebra $K$ and defines a geometrically integral affine scheme morphism $\mathrm{Spec}\, B \to \mathrm{Spec}\, k$.

**Main declarations**

- `Algebra.smooth_iff_isRegularRing_of_perfectField`: equivalence between `Algebra.Smooth k B` and `IsRegularRing B` for finite-type commutative algebras over a perfect field $k$.
- `IsDedekindDomain.iff_smooth_of_perfectField`, `IsDedekindDomain.smooth_of_perfectField`: characterization and smoothness of finite-type Dedekind domains over perfect fields.
- `PowerSeries.tensorToPowerSeries`, `PowerSeries.tensorToPowerSeries_injective`: canonical coefficient-extension homomorphism $K \otimes_k k\llbracket X \rrbracket \to_K K\llbracket X \rrbracket$ and its injectivity over a field $k$.
- `PowerSeries.isDomain_tensorProduct_of_injective`, `AlgebraicGeometry.geometricallyIntegral_spec_of_injective_powerSeries`: domain preservation under base change and `AlgebraicGeometry.GeometricallyIntegral` for $\mathrm{Spec}\, B \to \mathrm{Spec}\, k$ whenever $B$ embeds into $k\llbracket X \rrbracket$.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Intersection Overrings, the Transfinite SP-Derived Sequence, and SP-Rank

`PaperLib.RingTheory.DedekindDomain.SpRankOverring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/SpRankOverring.lean) · 111 public theorems · 21 definitions · 1,080 lines

Flags: 2 formalization caveats

This module develops local and intersection overrings $T_S = \bigcap_{M \in S} D_M \subseteq \mathrm{Frac}(D)$ of an integral domain $D$, integral closedness of intersection overrings over Dedekind domains, transfinite critical, $n$-critical, and $\omega$-critical derived sequences $\mathrm{Crit}^\alpha(D)$, ${}^n\mathrm{Crit}^\alpha(D)$, and ${}^\omega\mathrm{Crit}^\alpha(D)$ with their associated intersection overring chains, Hartogs stabilization, inheritance of the almost Dedekind property, and SP-rank. All proofs rely only on standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Ideal.localOverring`, `Ideal.interOverring`, `Ideal.toInterOverring`: local overrings $D_M \subseteq \mathrm{Frac}(D)$, intersection overrings $T_S = \bigcap_{M \in S} D_M$, and the canonical injective ring homomorphism $D \to T_S$.
- `Ideal.equivInterOverringOfEq`, `Ideal.equivInterOverringMaxSpectrum`, `Ideal.localizationAtPrimeEquivInterOverring`, `Ideal.equivMaxSpectrumInterOverring`: canonical isomorphisms $D \simeq T_{\mathrm{Max}(D)}$, $D_M \simeq (T_S)_{M T_S}$, and maximal spectrum bijections $S \simeq \mathrm{Max}(T_S)$.
- `Ideal.transfiniteFilterIter`, `Ideal.transfiniteOverring`, `Ideal.nCritIter`, `Ideal.nSpOverring`, `Ideal.omegaCritIter`, `Ideal.omegaSpOverring`, `Ideal.critIter`, `Ideal.spOverring`: transfinite derived critical chains and SP-derived overring sequences.
- `HasSPRank`, `spRank`: SP-rank predicate and ordinal-valued SP-rank invariant.

**Main results**

- `Ideal.interOverring_eq_top_iff`, `Ideal.interOverring_maxSpectrum_eq_range`: characterization of $T_S = \mathrm{Frac}(D)$ and $T_{\mathrm{Max}(D)} \simeq D$.
- `IsDedekindDomain.isIntegrallyClosed_interOverring`: integral closedness of intersection overrings of Dedekind domains.
- `Ideal.comap_toInterOverring_map_eq_self`, `Ideal.localRingHom_toInterOverring_bijective`, `Ideal.maxSpectrum_interOverring_eq_image`: contraction-extension identities, local ring isomorphisms, and maximal spectrum transfer.
- `IsAlmostDedekindDomain.interOverring`, `IsAlmostDedekindDomain.spOverring`: inheritance of the almost Dedekind property by intersection and SP-derived overrings.
- `Ideal.exists_transfiniteFilterIter_add_one_eq`, `Ideal.exists_critIter_add_one_eq`: Hartogs stabilization of transfinite derived chains and overring sequences.
- `hasSPRank_zero_iff_isField`, `hasSPRank_one_of_isPrincipalIdealRing`, `IsSPDomain.spRank_eq_one`, `exists_nontrivial_forall_not_hasSPRank`: SP-rank characterizations and explicit field, PID, and non-stabilizing valuation-ring witnesses.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Loper & Lucas 2003](https://doi.org/10.1515/crll.2003.105), *Factoring ideals in almost Dedekind domains*; [Rago & Spirito 2025](https://doi.org/10.2140/pjm.2025.337.273), *The ramification tree and almost Dedekind domains of prescribed SP-rank*; [Vaughan & Yeagy 1978](https://doi.org/10.4153/cjm-1978-108-5), *Factoring Ideals into Semiprime Ideals*


### Lattice Determinants, Steinitz Classes, and Structure Theory over Dedekind Domains

`PaperLib.RingTheory.DedekindDomain.Steinitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DedekindDomain/Steinitz.lean) · 71 public theorems · 10 definitions · 1,328 lines

Flags: 2 formalization caveats

This file develops the determinant fractional ideal `Submodule.det`, the Steinitz class `Submodule.steinitzClass`, pseudo-bases (`Submodule.IsPseudoBasis`), and the Steinitz structure theorems for full lattices and finitely generated modules over Dedekind domains, extending `Mathlib.Algebra.Module.Lattice` and `TauCeti.RingTheory.DedekindDomain.PseudoBasis`.

**Main declarations**

- `Submodule.IsFreeFullLattice`: full lattices that are free over the base ring.
- `Submodule.detSubmodule`, `Submodule.det`, `Submodule.IsLattice.detUnit`, `Submodule.steinitzClass`: lattice determinant submodule, fractional ideal, unit ideal, and Steinitz class in `ClassGroup R`.
- `Submodule.IsPseudoBasis`, `Submodule.IsLattice.exists_steinitz_pseudoBasis`: pseudo-basis theory and reduction to a single non-unit coefficient ideal.
- `Submodule.IsLattice.exists_linearEquiv_fin_prod_ideal`, `Submodule.IsLattice.isFreeFullLattice_iff_steinitzClass_eq_one`, `Module.exists_linearEquiv_fin_prod_ideal_prod_torsion`: Steinitz structure theorems for lattices and finitely generated modules over Dedekind domains.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Steinitz 1911](https://doi.org/10.1007/bf01456849), *Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. I*; [Steinitz 1912](https://doi.org/10.1007/bf01456721), *Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. II*


