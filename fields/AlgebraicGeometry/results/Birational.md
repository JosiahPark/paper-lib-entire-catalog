# Birational

Area `PaperLib.AlgebraicGeometry.Birational` of DeepMind's PaperLib: 22 modules, 1,153 public theorems, 292 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BCHM` | 23 | Birkar–Cascini–Hacon–McKernan (BCHM): Canonical Rings and Existence of Log Minimal Models |
| `Contraction` | 33 | Zariski's Birational Pushforward Theorem and Mori Contraction Regimes |
| `Cremona` | 50 | The Plane Cremona Transformation |
| `DivisorialValuation` | 62 | Prime Divisors Over a Scheme, Divisorial Valuations, and Model-Independent Centers |
| `EmbeddedDesingularization/CleanBoundary` | 53 | Boundary Factorizations, Affine Rees Charts, and Coordinate-Boundary Extraction |
| `EmbeddedDesingularization/CompanionIdeal` | 45 | Companion Marked Ideals, Clean-Stratum Permissibility, and Sharpness |
| `EmbeddedDesingularization/HomogenizedIdeal` | 49 | Włodarczyk's Homogenized Ideal and Coordinate-Independence of Maximal Contact |
| `EmbeddedDesingularization/QuasiOrdinaryWeierstrass` | 70 | Embedded Order-Reduction of Quasi-Ordinary Weierstrass Hypersurfaces |
| `Equivariant` | 63 | Equivariant Rational Maps and Equivariant Birational Equivalence |
| `Graph` | 34 | Graphs of Rational Maps and Their Behavior Under Restriction |
| `Indeterminacy` | 40 | Indeterminacy Loci, Maximal Representatives, and Codimension-Two Valuative Extension |
| `MaximalContactBlowup/BlowupTransform` | 45 | Giraud's Persistence of Maximal Contact Under Smooth-Center Blowups |
| `MaximalContactBlowup/DerivativeIdeal` | 83 | Differential-Operator Derivative Ideals and Characteristic-Zero Order Drop |
| `MaximalContactBlowup/EtaleBaseChange` | 78 | Derivation Ideals, Stalk-Étale Base Change, and Étale Invariance of Marked Ideals |
| `MaximalContactBlowup/FlatBlowupPullback` | 39 | Permissible Marked Blowup Towers, Principalization Realization, and Automorphism Equivariance |
| `MaximalContactBlowup/FlatTransform` | 55 | Flat Base Change of Blowups, Colon Commutation, and Étale Singular-Locus Invariance |
| `MaximalContactBlowup/MarkedRescaling` | 56 | Scheme-Theoretic Power Rescaling and Commensurable Marked Ideals |
| `MaximalContactBlowup/MaximalContactSynthesis` | 45 | Maximal Contact Hypersurfaces, Derivative Ideals, and Smooth-Center Blowups |
| `MaximalContactBlowup/TschirnhausContact` | 82 | Tschirnhaus Maximal Contact, Coefficient Ideals, and Characteristic-`p` Obstructions |
| `Morphism` | 48 | Birational Morphisms, Maximal Isomorphism Loci, and Exceptional Loci |
| `RationalMap` | 73 | Birational Rational Maps and Birational Automorphism Groups |
| `SpreadingOut` | 27 | Field Endomorphism Degree Tower Law and Generic-Stalk Spreading Out |

### Birkar–Cascini–Hacon–McKernan (BCHM): Canonical Rings and Existence of Log Minimal Models

`PaperLib.AlgebraicGeometry.Birational.BCHM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/BCHM.lean) · 23 public theorems · 4 definitions · 1,468 lines

Flags: **2 megatheorems** (stated, not proved) · 14 results depend on megatheorems

Canonical characteristic-zero `megatheorem` pillars and `@[megatheorem_corollary]` consequences for the Birkar–Cascini–Hacon–McKernan (2010) theorems on the algebraic Minimal Model Program (Birkar–Cascini–Hacon–McKernan 2010, *J. Amer. Math. Soc.* 23(2), 405–468):

1. **Canonical ring finite generation (`bchm_finiteType_canonicalRing`, BCHM Corollary 1.1.2)**: for any normal projective variety $X$ over a field $k$ of characteristic zero and any klt pair $(X, \Delta)$ with effective $\mathbb{Q}$-divisor boundary $\Delta \ge 0$, the graded log canonical ring $R(X, K_X + \Delta) = \bigoplus_{m \ge 0} H^0(X, \mathcal{O}_X(\lfloor m(K_X + \Delta) \rfloor))$ is a finitely generated $k$-algebra.
2. **Existence of relative log minimal models (`bchm_exists_relLogMinimalModel`, BCHM Theorem 1.2(1) and Theorem 3.9.1)**: for any projective $k$-morphism $\pi : X \to U$ between normal projective varieties over a field $k$ of characteristic zero and any klt pair $(X, \Delta)$ such that $K_X + \Delta$ is $\pi$-pseudo-effective and either $\Delta$ is $\pi$-big or $K_X + \Delta$ is relatively $\mathbb{R}$-big over $\pi$, there exists a $\mathbb{Q}$-factorial klt relative log minimal model $\varphi : X \dashrightarrow Y$ over $U$ whose pushed-forward adjoint divisor $K_Y + \varphi_*\Delta$ is relatively $\mathbb{R}$-semiample over $\pi_Y : Y \to U$.
3. **Existence of absolute log minimal models (`bchm_exists_logMinimalModel`, BCHM Theorem 1.2(1) and Theorem 3.9.1)**: derived unconditionally as an `@[megatheorem_corollary]` theorem from `bchm_exists_relLogMinimalModel` by specializing to $U = \mathrm{Spec}\,k$.
4. **Existence of log canonical models (`bchm_exists_logCanonicalModel`, BCHM Theorem 1.2(2))**: derived unconditionally as an `@[megatheorem_corollary]` theorem from `bchm_exists_logMinimalModel` via semiample-and-big contraction and crepant-modification descent: for any klt pair $(X, \Delta)$ of log general type ($K_X + \Delta$ $\mathbb{R}$-big) on a normal projective variety over a field $k$ of characteristic zero, there exists a klt log canonical model $\psi : X \dashrightarrow Z$ on which $K_Z + \psi_*\Delta$ is $\mathbb{R}$-ample.

**Megatheorems (literature results taken as axioms)**

- `bchm_finiteType_canonicalRing` — BCHM Finite Generation of Log Canonical Rings [Birkar, Cascini, Hacon & McKernan 2009]
- `bchm_exists_relLogMinimalModel` — BCHM Existence of Relative Log Minimal Models and Relative Semiampleness [Birkar, Cascini, Hacon & McKernan 2009]

**Main results**

- Inside `namespace PaperLib.AlgebraicGeometry.Birational`:
- `IsRelBigWeilDivisor`, `IsRelLogMinimalModel`: relative bigness of $\mathbb{R}$-Weil divisors and relative log minimal models over a base morphism $\pi : X \to U$.
- `bchm_finiteType_canonicalRing`, `bchm_exists_relLogMinimalModel`: canonical BCHM `megatheorem` pillars.
- `bchm_exists_logMinimalModel`, `bchm_exists_logCanonicalModel`, `bchm_finiteType_canonicalRing_zero`, `bchm_finiteType_canonicalRing_of_isEpsLogCanonical`, `bchm_exists_logMinimalModel_of_isRBig`, `bchm_exists_logMinimalModel_of_isBigWeilDivisor`, `bchm_exists_logMinimalModel_of_isRAmple_boundary`, `bchm_exists_logMinimalModel_of_nonneg`, `bchm_exists_logMinimalModel_of_isRLinearEquiv_nonneg`, `bchm_exists_logMinimalModel_of_isRNef_and_big`, `bchm_exists_logMinimalModel_of_isEpsLogCanonical`, `bchm_exists_logCanonicalModel_of_isEpsLogCanonical`, `bchm_exists_logMinimalModel_and_logCanonicalModel_of_isRBig`, `bchm_exists_logMinimalModel_and_finiteType_canonicalRing`: standard `@[megatheorem_corollary]` consequences.
- `bchm_baseCase_spec_self`, `bchm_relBaseCase_spec_self`, `bchm_relSharpness_not_isRelRPseudoEffective_projectiveLine_rat`: proved under standard Lean axioms (with the $\mathbb{P}^1$ geometry, base-case, and sharpness theorems `projectiveLineCanonicalDivisor`, `isCanonicalDivisor_projectiveLineCanonicalDivisor`, `isIso_of_isModification_projectiveLine`, `isEpsLogCanonical_projectiveLine_of_forall_le`, `isKlt_projectiveLine_of_forall_lt`, `bchm_baseCase_projectiveLine_rat_canonicalRing`, `bchm_sharpness_irrational_klt_canonicalRing_projectiveLine_rat`, and `bchm_sharpness_not_isRPseudoEffective_projectiveLine_rat` re-exported from `PaperLib.AlgebraicGeometry.MinimalModelProgram.BCHM.ProjectiveLine`).

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem stating the Birkar-Cascini-Hacon-McKernan (2010, Corollary 1.1.2) finite generation of log canonical section rings for klt pairs in characteristic zero. (1 declaration; Birkar, Cascini, Hacon & McKernan 2009)
- *theorem, exact match* — Axiomatized as a PaperLib megatheorem stating the Birkar-Cascini-Hacon-McKernan (2010, Theorem 1.2(1) and Theorem 3.9.1) existence of relative log minimal models and relative R-semiampleness for klt pairs over a projective base in characteristic zero. (1 declaration; Birkar, Cascini, Hacon & McKernan 2009)
- *theorem, exact match* — Proved as a @[megatheorem_corollary] theorem deduced from bchm_exists_relLogMinimalModel applied to the structure morphism X -> Spec k, establishing absolute existence of log minimal models and semiampleness (BCHM 2010, Theorem 1.2(1) and Theorem 3.9.1). (1 declaration; Birkar, Cascini, Hacon & McKernan 2009)
- *theorem, close match* — Establishes BCHM corollaries including Spec-k comparison equivalences, existence of log canonical models, log minimal models for pairs with R-big or R-ample boundary, epsilon-lc specializations, and relative/absolute base cases and hypothesis-sharpness witnesses. (18 declarations; Birkar, Cascini, Hacon & McKernan 2009)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Birkar, Cascini, Hacon & McKernan 2009](https://doi.org/10.1090/s0894-0347-09-00649-3), *Existence of minimal models for varieties of log general type*


### Zariski's Birational Pushforward Theorem and Mori Contraction Regimes

`PaperLib.AlgebraicGeometry.Birational.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/Contraction.lean) · 33 public theorems · 7 definitions · 748 lines

This module establishes Zariski's birational pushforward theorem at full non-Noetherian normal integral scheme generality via Grothendieck's valuative criterion of properness and Krull's valuation-overring intersection identity, develops proper contraction morphisms (algebraic fiber spaces) extending `AlgebraicGeometry.Scheme.Hom.IsContraction` and Mori's geometric contraction regimes (divisorial, small, and fiber contractions), proves the Zariski contraction bridge and Mori's three-way geometric trichotomy, and provides concrete projective-line fiber contraction and chart open-immersion separation witnesses.

**Main declarations**

- `AlgebraicGeometry.IsBirational.isIso_c_of_isProper`, `AlgebraicGeometry.IsBirational.isIso_app_of_isProper`, `AlgebraicGeometry.IsBirational.isIso_appTop_of_isProper`, `TauCeti.AlgebraicGeometry.IsModification.isIso_c`, `TauCeti.AlgebraicGeometry.IsModification.isIso_app`, `TauCeti.AlgebraicGeometry.IsModification.isIso_appTop`, `TauCeti.AlgebraicGeometry.IsModification.appRingEquiv`: Zariski's birational pushforward theorem $\mu^\sharp : \mathcal{O}_X \xrightarrow{\sim} \mu_* \mathcal{O}_Y$ and section ring isomorphisms for proper birational morphisms (modifications) onto normal integral schemes.
- `AlgebraicGeometry.IsContraction`, `AlgebraicGeometry.isContraction_iff_isProper_and_hom_isContraction`, `AlgebraicGeometry.IsContraction.toSurjective`, `AlgebraicGeometry.IsContraction.isIso_c`, `AlgebraicGeometry.isContraction_iff`, `AlgebraicGeometry.isContraction_iff_forall_isIso_app`, `AlgebraicGeometry.IsContraction.isIso_appTop`, `AlgebraicGeometry.IsContraction.of_isIso`, `AlgebraicGeometry.IsContraction.comp`: proper contraction morphisms extending `AlgebraicGeometry.Scheme.Hom.IsContraction` and their section and composition properties.
- `AlgebraicGeometry.Scheme.Hom.ContractsExceptionalDivisor`, `AlgebraicGeometry.Scheme.Hom.HasSmallExceptionalLocus`, `AlgebraicGeometry.Scheme.Hom.HasSmallExceptionalLocus.two_le_coheight`, `AlgebraicGeometry.IsDivisorialContraction`, `AlgebraicGeometry.IsSmallContraction`, `AlgebraicGeometry.IsFiberContraction`: exceptional-locus codimension predicates and Mori's divisorial, small, and fiber contraction classes.
- `AlgebraicGeometry.Surjective.of_isProper_of_isDominant`, `TauCeti.AlgebraicGeometry.IsModification.toIsContraction`, `AlgebraicGeometry.IsBirational.isContraction_of_isProper`, `AlgebraicGeometry.IsDivisorialContraction.not_isSmallContraction`, `AlgebraicGeometry.IsDivisorialContraction.not_isFiberContraction`, `AlgebraicGeometry.IsSmallContraction.not_isFiberContraction`, `AlgebraicGeometry.IsContraction.divisorial_or_small_or_fiber`: Zariski contraction bridge, pairwise mutual exclusivity, and Mori geometric trichotomy.
- `TauCeti.AlgebraicGeometry.projectiveLine.instIsContractionOver`, `TauCeti.AlgebraicGeometry.projectiveLine.instIsFiberContractionOverField`, `TauCeti.AlgebraicGeometry.projectiveLine.instIsBirationalPolynomialChartι`, `TauCeti.AlgebraicGeometry.projectiveLine.not_isContraction_polynomialChartι`, `AlgebraicGeometry.exists_isFiberContraction`, `AlgebraicGeometry.exists_isBirational_not_isContraction`: projective-line fiber contraction and chart immersion witnesses over arbitrary fields and nontrivial schemes over $\mathbb{Q}$.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Debarre 2001](https://doi.org/10.1007/978-1-4757-5406-3), *Higher-Dimensional Algebraic Geometry*; [Mori 1982](https://doi.org/10.2307/2007050), *Threefolds Whose Canonical Bundles Are Not Numerically Effective*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*


### The Plane Cremona Transformation

`PaperLib.AlgebraicGeometry.Birational.Cremona` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/Cremona.lean) · 50 public theorems · 18 definitions · 1,442 lines

This module constructs the plane Cremona rational map `Cr : ℙ²_k ⤏ ℙ²_k`, `[X₀ : X₁ : X₂] ↦ [X₁ X₂ : X₀ X₂ : X₀ X₁]`, on the projective plane `ℙ²_k = Proj k[X₀, X₁, X₂]` over an arbitrary field `k`, proves that it is a birational involution over `Spec k` of exact order `2` in `(ℙ²_k).BirationalAut`, and determines its exact maximal domain of definition and indeterminacy locus: `Dom(Cr) = ℙ²_k \ {p₀, p₁, p₂} = D₊(X₁ X₂) ∪ D₊(X₀ X₂) ∪ D₊(X₀ X₁)` and `Ind(Cr) = {p₀, p₁, p₂}`, where `p₀ = (X₁, X₂)`, `p₁ = (X₀, X₂)`, and `p₂ = (X₀, X₁)` are the three coordinate points of `ℙ²_k`.

**Main declarations**

- `HomogeneousLocalization.mapScale`: ring homomorphism between homogeneous localizations induced by a ring homomorphism scaling `ℕ`-degrees by a constant factor `c`.
- `AlgebraicGeometry.Scheme.instIsIntegralProjPlane`: integrality of `ℙ²_k = Proj k[X₀, X₁, X₂]`.
- `AlgebraicGeometry.Scheme.projPlaneToSpec`: canonical structure morphism `ℙ²_k ⟶ Spec k`.
- `AlgebraicGeometry.Scheme.cremonaPolyHom`, `AlgebraicGeometry.Scheme.cremonaAwayHom`, `AlgebraicGeometry.Scheme.cremonaAwayEquiv`: polynomial and torus coordinate-ring endomorphisms defining the plane Cremona involution.
- `AlgebraicGeometry.Scheme.cremonaPartialIso`, `cremonaPartialIso_iso_hom`, `cremonaPartialIso_iso_inv`, `AlgebraicGeometry.Scheme.cremonaPartialMap`, `cremonaPartialMap_hom`, `AlgebraicGeometry.Scheme.cremonaRationalMap`: the plane Cremona partial isomorphism, partial map, and rational map `ℙ²_k ⤏ ℙ²_k`, pinned publicly to `cremonaAwayHom`.
- `AlgebraicGeometry.Scheme.isBirational_cremonaRationalMap`, `AlgebraicGeometry.Scheme.cremonaRationalMap_inv`, `AlgebraicGeometry.Scheme.cremonaRationalMap_comp_self`, `AlgebraicGeometry.Scheme.cremonaPartialIso_isOver_projPlaneToSpec`: birational involution properties over `Spec k`.
- `AlgebraicGeometry.Scheme.projPlanePoint`, `AlgebraicGeometry.Scheme.projPlaneCoordPoint`, `AlgebraicGeometry.Scheme.projPlaneCoordPoint_asIdeal_eq_span`, `AlgebraicGeometry.Scheme.projPlaneCoordPoint_injective`: homogeneous ray points and the three distinct coordinate points `p₀ = (X₁, X₂)`, `p₁ = (X₀, X₂)`, `p₂ = (X₀, X₁)`.
- `AlgebraicGeometry.Scheme.cremonaRationalMap_domain`, `AlgebraicGeometry.Scheme.cremonaRationalMap_domain_eq_union`, `AlgebraicGeometry.Scheme.cremonaRationalMap_indeterminacyLocus`: exact domain of definition and indeterminacy locus of the plane Cremona transformation.
- `AlgebraicGeometry.Scheme.BirationalAut.planeCremona`, `AlgebraicGeometry.Scheme.BirationalAut.orderOf_planeCremona`: the plane Cremona element of exact order `2` in `(ℙ²_k).BirationalAut`.
- `AlgebraicGeometry.Scheme.cremonaRationalMap_witness_rat`, `AlgebraicGeometry.Scheme.instNontrivialProjPlane`, `AlgebraicGeometry.Scheme.BirationalAut.instNontrivialProjPlane`: positive and negative domain and indeterminacy witnesses on `ℙ²_ℚ`, and scoped `Nontrivial` instances for `ℙ²_k` and `(ℙ²_k).BirationalAut`.

**Sources**: [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*; [Kollár, Smith & Corti 2004](https://doi.org/10.1017/cbo9780511734991), *Rational and Nearly Rational Varieties*; [Dolgachev & Iskovskikh 2009](https://doi.org/10.1007/978-0-8176-4745-2_11), *Finite Subgroups of the Plane Cremona Group*; [Serre 2009](https://doi.org/10.17323/1609-4514-2009-9-1-183-198), *A Minkowski-style Bound for the Orders of the Finite Subgroups of the Cremona Group of Rank 2 over an Arbitrary Field*; [Cantat, Lamy & Cornulier 2013](https://doi.org/10.1007/s11511-013-0090-1), *Normal subgroups in the Cremona group*; [Prokhorov & Shramov 2016](https://doi.org/10.1353/ajm.2016.0017), *Jordan property for Cremona groups*


### Prime Divisors Over a Scheme, Divisorial Valuations, and Model-Independent Centers

`PaperLib.AlgebraicGeometry.Birational.DivisorialValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/DivisorialValuation.lean) · 62 public theorems · 14 definitions · 896 lines

This module develops prime divisors over an integral scheme (`AlgebraicGeometry.Scheme.PrimeDivisorOver`), their divisorial valuation subrings inside the function field, their irreducible closed centers and exceptionality predicates, Grothendieck valuative model-independence of divisorial centers on separated integral schemes, and concrete non-exceptional, exceptional, and non-divisor separation witnesses over $\mathbb{Q}$.

**Main declarations**

- `ValuationRing.valuationSubring`, `ValuationRing.equivValuationSubring`, `ValuationRing.valuationSubring_eq_dvr`: canonical valuation subring of a fraction field `K` with carrier `Set.range (algebraMap R K)` attached to a valuation domain `R`, canonical local ring isomorphism `R ≃+* valuationSubring R K`, and identification with the maximal-ideal adic valuation subring when `R` is a discrete valuation ring.
- `AlgebraicGeometry.Scheme.PrimeDivisorOver`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.ofCoheightEqOne`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.coheight_point_eq_one`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.point_ne_genericPoint`: prime divisors `(Y, μ, η_E)` over an integral scheme `X` on normal integral modifications `μ : Y ⟶ X` with discrete valuation ring stalk, codimension-one constructor on locally Noetherian normal models, and codimension-one / non-generic-point properties.
- `AlgebraicGeometry.Scheme.PrimeDivisorOver.center`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.IsExceptional`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.valuationSubring`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.valuationSubringEquivStalk`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.Equiv`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.instSetoid`: irreducible closed centers on `X`, exceptionality, induced discrete valuation subrings of `X.functionField` with explicit stalk isomorphism, and valuation-equivalence of prime divisors over `X`.
- `AlgebraicGeometry.Scheme.PrimeDivisorOver.fromSpecValuationSubring`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.Equiv.fromSpecValuationSubring_eq`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.Equiv.hom_point_eq`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.Equiv.center_eq`: canonical valuation-center morphism `Spec 𝒪_v ⟶ X` and model-independence of divisorial center points and irreducible closed centers on separated integral schemes via `IsSeparated.valuativeCriterion`.
- `AlgebraicGeometry.Scheme.PrimeDivisorOver.affineLineRat`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.not_isExceptional_affineLineRat`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.center_affineLineRat`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.not_equiv_affineLineRat_zero_one`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.not_isDiscreteValuationRing_stalk_genericPoint`, `AlgebraicGeometry.Scheme.PrimeDivisorOver.exists_isExceptional`: concrete prime divisor witnesses on $\mathbb{A}^1_{\mathbb{Q}} = \mathrm{Spec}\,\mathbb{Q}[X]$, generic-point non-divisor witness, nontriviality of divisorial equivalence classes, and an exceptional prime divisor witness on the normalization of the rational cuspidal cubic.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Mustaţǎ 2002](https://doi.org/10.1016/s0021-8693(02)00112-6), *On multiplicities of graded sequences of ideals*


### Boundary Factorizations, Affine Rees Charts, and Coordinate-Boundary Extraction

`PaperLib.AlgebraicGeometry.Birational.EmbeddedDesingularization.CleanBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/EmbeddedDesingularization/CleanBoundary.lean) · 53 public theorems · 20 definitions · 894 lines

This module formalizes multiplicative boundary factorizations (`BoundaryFactorization`) separating accumulated effective Cartier exceptional divisors from residual clean ideal sheaves during principalization and embedded desingularization across schemes (`Scheme.{u}`) and multivariate polynomial coordinate charts (`MvPolynomial σ K`), following Bierstone–Milman (1997, §4.11–4.14), Włodarczyk (2005, §3.7), and Kollár (2007, Chapter 3, §3.92–3.96).

**Main declarations**

- `AlgebraicGeometry.EmbeddedDesingularization.CleanBoundary.BoundaryFactorization`: scheme-level multiplicative decomposition `marked.ideal = monomial * clean` with `monomial` effective Cartier, equipped with `trivial`, `ofMul`, `clean_eq_colon`, `blowupTransform`, and `blowupTransformOfBirational`.
- `AlgebraicGeometry.EmbeddedDesingularization.CleanBoundary` blowup transform factorizations and affine Rees chart bridges: `controlledTransform_mul_boundary`, `markedTransform_mul_boundary`, `controlledTransform_mul_of_factorization`, `specIdealSheaf`, `affineBlowupMapEquiv`, `specBlowupChartι`, `exists_specBlowupChartι_eq`, `comap_controlledTransform_specBlowupChartι`, and `comap_controlledTransform_specBlowupChartι_of_eq_mul`.
- `AlgebraicGeometry.EmbeddedDesingularization.CleanBoundary` coordinate-chart extraction, origin order additivity, and pure-monomial reduction at `c = 0`: `coordMonomialIdeal`, `IsBoundaryClean`, `coordBoundaryFactorization`, `exists_coordMonomialIdeal_mul_isBoundaryClean`, `orderAt_coordMonomialIdeal_mul_originPrime`, `BoundaryFactorization.isResolved_clean_one_iff_eq_top`, `BoundaryFactorization.ideal_eq_monomial_of_isResolved_clean_one`, and `coordMonomialIdeal_mul_eq_self_of_isResolved`.
- `AlgebraicGeometry.EmbeddedDesingularization.CleanBoundary` arithmetic and three-dimensional coordinate witnesses: `specIntTwelveFactorization`, `specIntTwelveTwoSixFactorization`, `xzBoundaryFactorization`, `isBoundaryClean_xz`, `cuspCylinderFactorization`, and `isBoundaryClean_cuspCylinder`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*


### Companion Marked Ideals, Clean-Stratum Permissibility, and Sharpness

`PaperLib.AlgebraicGeometry.Birational.EmbeddedDesingularization.CompanionIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/EmbeddedDesingularization/CompanionIdeal.lean) · 45 public theorems · 5 definitions · 1,283 lines

This module formalizes the Włodarczyk–Kollár companion marked ideal (`companionMarkedIdeal` and `companionOfFactorization`) separating a residual clean factor `I_clean` of target multiplicity `c` from an accumulated exceptional divisor `D_mon` inside a marked ideal `M = (D_mon * I_clean, b)` on any scheme `X : Scheme.{u}`, following Bierstone–Milman (1997, §4.11–4.14), Włodarczyk (2005, §3.7, Step 1 Case 1), and Kollár (2007, Chapter 3, §3.92–3.96).

**Main declarations**

- `AlgebraicGeometry.EmbeddedDesingularization.CompanionIdeal.companionMarkedIdeal` and `companionOfFactorization`: the homogenized sum `⟨I_clean ^ (b - c) ⊔ D_mon ^ c, c * (b - c)⟩` via `MarkedIdeal.hadd` when `c < b`, and `⟨I_clean, b⟩` when `b ≤ c`.
- `AlgebraicGeometry.EmbeddedDesingularization.CompanionIdeal` singular-locus intersection, clean-stratum equivalence, and permissibility transfer: `singularLocus_companionMarkedIdeal`, `mem_singularLocus_mul_iff_companionMarkedIdeal`, `singularLocus_companionMarkedIdeal_eq_stratum`, `isPermissible_of_companion`, and `totalTransform_le_of_isPermissible_companion`.
- `AlgebraicGeometry.EmbeddedDesingularization.CompanionIdeal` Cartier colon distributivity and companion transform commutation: `colon_sup_of_isEffectiveCartier_le`, `markedTransform_companionMarkedIdeal`, `markedTransform_companionMarkedIdeal_of_le`, and `markedTransform_companionOfFactorization`.
- `AlgebraicGeometry.EmbeddedDesingularization.CompanionIdeal` Kollár's sharpness counterexample for `⟨x * z⟩` (`b = 2`), 1-step resolution via `⟨x, z⟩`, arithmetic companion witnesses on `Spec (.of ℤ)`, and the cuspidal cylinder `⟨x * (z^2 - y^3)⟩` (`b = 3`) on `𝔸³_ℚ`: `not_singularLocus_clean_subset_xz`, `not_isPermissibleCenter_bad_xz`, `isResolved_markedTransform_xz`, `singularLocus_companion_cuspCylinder_eq_singleton`, `orderAt_lt_two_clean_transform_cuspCylinder_yChart`, `orderAt_lt_two_clean_transform_cuspCylinder_zChart`, and `isResolved_markedTransform_cuspCylinder`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*


### Włodarczyk's Homogenized Ideal and Coordinate-Independence of Maximal Contact

`PaperLib.AlgebraicGeometry.Birational.EmbeddedDesingularization.HomogenizedIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/EmbeddedDesingularization/HomogenizedIdeal.lean) · 49 public theorems · 13 definitions · 1,358 lines

This module formalizes Włodarczyk's homogenized ideal construction (Włodarczyk, *Inventiones Mathematicae*, 2005, Section 3.6, Definition 3.6.1, Lemma 3.6.2, and Theorem 3.6.3, and Kollár, *Lectures on Resolution of Singularities*, Princeton University Press, 2007, Chapter 3, Sections 3.83–3.91, Example 3.84, Definition 3.87, Lemma 3.88, and Theorem 3.89, building on Bierstone–Milman, *Inventiones Mathematicae*, 1997, Section 4) on `MvPolynomial σ K`.

**Main declarations**

- `derivStep`, `wlodarczykStep`, `wlodarczykIdeal`, `tunedIdeal`: Hasse–Schmidt derivative ideals, weighted steps, Włodarczyk's homogenized ideal `ℋ(I, b)`, and tuned ideal `𝒯(I, b)`.
- `derivStep_eq_span_multiIndexDeriv`, `le_wlodarczykIdeal`, `wlodarczykIdeal_mono`, `wlodarczykIdeal_one`, `hasseDeriv_mem_differentialOperators`, `orderAt_wlodarczykIdeal_ge_iff`: lattice laws, `TauCeti.multiIndexDeriv` agreement, and local order preservation.
- `substVarAlgHom`, `shearAlgEquiv`, `restrictHyperplaneZero`, `restrictHyperplaneShear`, `substVarAlgHom_X_add_eq_sum_hasseDeriv`, `map_shearAlgEquiv_wlodarczykIdeal`, `restrictHyperplaneShear_wlodarczykIdeal`, `kollarExampleIdeal`, `cubicContactIdeal`: Taylor-shear symmetry, hyperplane restriction invariance, and `b = 2, 3` concrete witnesses.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*


### Embedded Order-Reduction of Quasi-Ordinary Weierstrass Hypersurfaces

`PaperLib.AlgebraicGeometry.Birational.EmbeddedDesingularization.QuasiOrdinaryWeierstrass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/EmbeddedDesingularization/QuasiOrdinaryWeierstrass.lean) · 70 public theorems · 28 definitions · 1,459 lines

This module develops the unconditional arbitrary-dimension embedded order-reduction tower for pure binomial (monomial-discriminant) quasi-ordinary Weierstrass hypersurfaces `f_{b, c, a}(z, x₀, …, x_{n-1}) = z^b - c ∏_{i=0}^{n-1} xᵢ^{aᵢ}` in `MvPolynomial (Option (Fin n)) K` (`none` = transverse variable `z`, `some i` = base coordinate `xᵢ`), following Bierstone–Milman (1997, §§2, 7), Włodarczyk (2005), and Kollár (2007, Ch. 3, §§3.10–3.12, 3.70).

**Main declarations**

- `AlgebraicGeometry.EmbeddedDesingularization.QuasiOrdinaryWeierstrass`:
- `qoPoly`, `IsQOResolved`, `derivIdeal`, `maximalIdealAt`, `HasOrderAtLeast`, `zeroBaseCoords`, `iterate_pderiv_none_qoPoly`, `X_none_mem_derivIdeal_qoPoly`, `mem_maximalIdealAt_pow_qoPoly_iff`, `hasOrderAtLeast_qoPoly_iff`, `forall_not_hasOrderAtLeast_qoPoly_iff`.
- `IsMinimalCriticalSubset`, `canonicalCriticalSubset`, `qoCenterIdeal`, `qoCoordEquiv`, `qoZChartAlgEquiv`, `qoBaseChartAlgEquiv`, `qoZChartTransform`, `qoNextExp`, `qoPoly_mem_qoCenterIdeal_pow`, `qoZChart_totalTransform_eq`, `qoZChart_ideal_eq`, `qoBaseChart_totalTransform_eq`, `qoBaseChart_ideal_eq`, `qoNextExp_sum_lt`, `X_mul_pderiv_qoZChartTransform`, `qoZChartTransform_pderiv_ne_zero_of_eval_eq_zero`.
- `QOResolutionTree`, `QOLeaf`, `QOResolutionTree.MemLeaf`, `QOResolutionTree.depth`, `qoResolutionTree`, `QOResolutionTree.leaf_dichotomy`, `qoResolutionTree_not_hasOrderAtLeast_of_memLeaf`.
- `cusp_hasOrderAtLeast_iff`, `cusp_resolution_depth`, `whitney_hasOrderAtLeast_iff`, `whitney_isMinimalCriticalSubset_iff`, `whitney_resolution_depth`, `threefold_hasOrderAtLeast_iff`, `threefold_leaf_not_hasOrderAtLeast`, `charP_qoZChartTransform_eq_pow`, `charP_qoZChartTransform_mem_maximalIdealAt_pow`.

**Sources**: [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Lipman 1988](https://doi.org/10.1090/memo/0388), *Topological invariants of quasi-ordinary singularities*; [González Pérez 2003](https://doi.org/10.5802/aif.1993), *Toric embedded resolutions of quasi-ordinary hypersurface singularities*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*


### Equivariant Rational Maps and Equivariant Birational Equivalence

`PaperLib.AlgebraicGeometry.Birational.Equivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/Equivariant.lean) · 63 public theorems · 17 definitions · 1,168 lines

This module develops $G$-equivariant rational maps (`RationalMap.IsEquivariant`), partial isomorphisms (`PartialIso.IsEquivariant`), and $G$-birational equivalence (`EquivariantBirational`, `EquivariantBirationalOver`) for a group action `σ : G →* Aut X` on top of `Scheme.Opens.IsInvariant` and `PaperLib.AlgebraicGeometry.Scheme.Opens.IsInvariant.restrictAction` (`PaperLib.AlgebraicGeometry.Scheme.GroupAction.InvariantOpen`) and `PaperLib.AlgebraicGeometry.Birational.RationalMap`, including restricted open automorphisms, maximal-domain invariance, composition/inversion/inflation closure, `BirationalAut.ofAction`, and explicit $\mathbb{Z}/2\mathbb{Z}$ sign-involution witnesses on $\mathrm{Spec}\,\mathbb{Q}[X]$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.Birational.Opens.IsInvariant.restrictAut`: restricted scheme automorphism on a $G$-invariant open subscheme constructed via `isoOfEq` and `preimageIso`.
- `PaperLib.AlgebraicGeometry.Birational.PartialMap.IsEquivariant`, `PaperLib.AlgebraicGeometry.Birational.RationalMap.IsEquivariant`, `PaperLib.AlgebraicGeometry.Birational.PartialIso.IsEquivariant`: $G$-equivariance predicates on partial maps, rational maps, and partial isomorphisms.
- `PaperLib.AlgebraicGeometry.Birational.EquivariantBirational`, `PaperLib.AlgebraicGeometry.Birational.EquivariantBirationalOver`: $G$-birational equivalence of schemes (absolute and over a base scheme $S$).
- `PaperLib.AlgebraicGeometry.Birational.BirationalAut.ofAction`: canonical homomorphism `G →* X.BirationalAut` induced by a regular action `σX : G →* Aut X`.
- `PaperLib.AlgebraicGeometry.Birational.signAut`, `PaperLib.AlgebraicGeometry.Birational.signAction`, `PaperLib.AlgebraicGeometry.Birational.translationOneAut`: sign-involution action and translation witness on $\mathbb{A}^1_{\mathbb{Q}} = \mathrm{Spec}\,\mathbb{Q}[X]$.

**Main results**

- `PaperLib.AlgebraicGeometry.Birational.RationalMap.isInvariant_domain`, `PaperLib.AlgebraicGeometry.Birational.RationalMap.isEquivariant_iff_toPartialMap`: $G$-invariance of the maximal domain of definition and glued-representative criterion on reduced to separated schemes.
- `PaperLib.AlgebraicGeometry.Birational.PartialMap.IsEquivariant.comp`, `PaperLib.AlgebraicGeometry.Birational.RationalMap.IsEquivariant.comp`, `PaperLib.AlgebraicGeometry.Birational.RationalMap.IsEquivariant.inv`, `PaperLib.AlgebraicGeometry.Birational.PartialIso.IsEquivariant.symm`, `PaperLib.AlgebraicGeometry.Birational.PartialIso.IsEquivariant.trans`: composition, inversion, and inflation closure for $G$-equivariant maps and equivalence-relation laws for `EquivariantBirational` and `EquivariantBirationalOver`.
- `PaperLib.AlgebraicGeometry.Birational.BirationalAut.ofAction_injective`: injectivity of `G →* X.BirationalAut` for faithful actions on irreducible, reduced, separated schemes.
- `PaperLib.AlgebraicGeometry.Birational.PartialIso.isEquivariant_cremonaInvolution_signAction`, `PaperLib.AlgebraicGeometry.Birational.not_isEquivariant_translationOneAut_signAction`, `PaperLib.AlgebraicGeometry.Birational.BirationalAut.exists_isEquivariant_notMem_range_ofAut`, `PaperLib.AlgebraicGeometry.Birational.RationalMap.exists_isBirational_not_isEquivariant`: separation witnesses on $\mathrm{Spec}\,\mathbb{Q}[X]$ showing the Cremona involution is $G$-equivariant outside `BirationalAut.ofAut.range` while `X ↦ X + 1` is non-equivariant.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kollár, Smith & Corti 2004](https://doi.org/10.1017/cbo9780511734991), *Rational and Nearly Rational Varieties*; [Abramovich & Wang 1997](https://doi.org/10.4310/mrl.1997.v4.n3.a11), *Equivariant resolution of singularities in characteristic 0*; [Dolgachev & Iskovskikh 2009](https://doi.org/10.1007/978-0-8176-4745-2_11), *Finite Subgroups of the Plane Cremona Group*; [Prokhorov & Shramov 2016](https://doi.org/10.1353/ajm.2016.0017), *Jordan property for Cremona groups*


### Graphs of Rational Maps and Their Behavior Under Restriction

`PaperLib.AlgebraicGeometry.Birational.Graph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/Graph.lean) · 34 public theorems · 30 definitions · 1,149 lines

Under standard Lean axioms, this module (in namespace `PaperLib.AlgebraicGeometry.Birational.Graph`) defines the Zariski-closed graph `graph` of an `S`-rational map `φ : X ⤏ Y` in `X ×_S Y` and the restriction `restrict` of `φ` along an `S`-morphism `ι : Z ⟶ X` whose preimage of `φ.domain` is dense in `Z`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Birational.Graph.restrictPartialMap`: the partial map on `Z` obtained by restricting `φ.toPartialMap` along `ι : Z ⟶ X`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.restrict`: the restricted `S`-rational map `φ|_Z : Z ⤏ Y`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.graphOnDomain`: the graph morphism `φ.domain ⟶ pullback (X ↘ S) (Y ↘ S)`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.graph`: the Zariski closure of the image of `graphOnDomain` in `X ×_S Y`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.prodMapLeft`: the morphism `ι ×_S id_Y : pullback (Z ↘ S) (Y ↘ S) ⟶ pullback (X ↘ S) (Y ↘ S)`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.a2OverSpec`, `projLineOverSpec`, `a1OverSpec`: canonical `Spec k`-scheme structures on `𝔸²_k = Spec k[x, y]`, `ℙ¹_k = Proj k[T₀, T₁]`, and `𝔸¹_k = Spec k[x]`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.yZeroRingHom`, `yZeroImmersion`: the closed immersion `𝔸¹_k ↪ 𝔸²_k` cutting out `{y = 0}`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.a2ToProjLinePartialMap`, `a2ToProjLineRationalMap`: the projection rational map `(x, y) ↦ [x : y]` from `𝔸²_k` to `ℙ¹_k` (regular on `D(x)`).

**Main results**

- `PaperLib.AlgebraicGeometry.Birational.Graph.graph_restrict_subset`: the general inclusion `(ι ×_S id_Y)(Γ_{φ|_Z}) ⊆ Γ_φ ∩ π₁⁻¹(im ι)`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.graph_restrict_id`: equality for `ι = 𝟙 X`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.isClosedImmersion_yZeroImmersion`: closed-immersion property for `{y = 0} ↪ 𝔸²_k`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.graph_restrict_a2ToProjLine_ssubset`: strict inclusion `(ι ×_k id)(Γ_{φ|_Z}) ⊂ Γ_φ ∩ π₁⁻¹(im ι)` for `a2ToProjLineRationalMap k` and `yZeroImmersion k` over any field `k`.
- `PaperLib.AlgebraicGeometry.Birational.Graph.exists_graph_restrict_ssubset`: existential strict-inclusion corollary over any field `k`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Indeterminacy Loci, Maximal Representatives, and Codimension-Two Valuative Extension

`PaperLib.AlgebraicGeometry.Birational.Indeterminacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/Indeterminacy.lean) · 40 public theorems · 4 definitions · 739 lines

This module develops the topological and scheme-theoretic theory of indeterminacy loci of rational maps between schemes, the generic-point and glued maximal-representative characterizations of partial and rational morphisms, projective coordinate normalization over valuation domains, pointwise valuative extension into universally closed locally finite-type targets, the resulting codimension-two bound on indeterminacy loci over normal locally Noetherian integral schemes, and explicit separation witnesses on the rational affine line `Spec ℚ[X]`.

**Main declarations**

- `AlgebraicGeometry.Scheme.RationalMap.indeterminacyLocus`: the closed nowhere-dense indeterminacy locus `(f.domain : Set X)ᶜ` of a rational map `f : X ⤏ Y`.
- `AlgebraicGeometry.Scheme.PartialMap.equiv_iff_fromFunctionField_eq` and `AlgebraicGeometry.Scheme.PartialMap.toRationalMap_eq_iff_fromFunctionField_eq`: two partial maps out of an integral scheme are equivalent (and determine the same rational map) if and only if they induce the same morphism `Spec K(X) ⟶ Y`.
- `AlgebraicGeometry.Scheme.RationalMap.fromFunctionField_injective` and `AlgebraicGeometry.Scheme.RationalMap.fromFunctionField_inj`: injectivity of generic-point restriction `Spec K(X) ⟶ Y` on rational maps out of an integral scheme.
- `AlgebraicGeometry.Scheme.RationalMap.eq_toPartialMap_iff` and `AlgebraicGeometry.Scheme.RationalMap.toRationalMap_eq_iff_restrict_eq`: uniqueness and universal restriction property of the glued maximal representative `f.toPartialMap` from a reduced scheme to a separated scheme.
- `AlgebraicGeometry.Scheme.RationalMap.toRationalMap_toHom_of_isReduced` and `AlgebraicGeometry.Scheme.RationalMap.indeterminacyLocus_eq_empty_iff_existsUnique_hom`: bijective recovery of global morphisms (and relative `S`-morphisms) from rational maps with empty indeterminacy locus.
- `ValuationRing.exists_unit_smul_mem_and_isUnit`: projective coordinate normalization rescaling a nonzero finite tuple over `Frac(R)` into `R` with at least one unit entry.
- `AlgebraicGeometry.Scheme.RationalMap.mem_domain_of_valuationRing_stalk`: pointwise valuative extension at any point `x : X` whose stalk `𝒪_{X, x}` is a valuation ring.
- `TauCeti.AlgebraicGeometry.IsNormalScheme.valuationRing_stalk_of_coheight_le_one`: stalks of points of specialization coheight at most `1` on a locally Noetherian normal scheme are valuation rings.
- `AlgebraicGeometry.Scheme.RationalMap.two_le_coheight_of_mem_indeterminacyLocus` and `AlgebraicGeometry.Scheme.RationalMap.indeterminacyLocus_eq_empty_of_topologicalKrullDim_le_one`: codimension-two bound on indeterminacy loci and global extension in Krull dimension at most `1`.
- `AlgebraicGeometry.Scheme.RationalMap.affineLineReciprocal`, `AlgebraicGeometry.Scheme.RationalMap.exists_indeterminacyLocus_eq_empty`, and `AlgebraicGeometry.Scheme.RationalMap.exists_indeterminacyLocus_nonempty`: separation of empty and nonempty indeterminacy loci on `Spec ℚ[X]`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Mori 1982](https://doi.org/10.2307/2007050), *Threefolds Whose Canonical Bundles Are Not Numerically Effective*


### Giraud's Persistence of Maximal Contact Under Smooth-Center Blowups

`PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.BlowupTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/MaximalContactBlowup/BlowupTransform.lean) · 45 public theorems · 13 definitions · 1,445 lines

Flags: 2 formalization caveats

This module formalizes the affine coordinate-chart blowup calculus along smooth coordinate centers `C = ⟨X_0, …, X_{r-1}⟩` contained in a coordinate maximal-contact hyperplane `H = V(X_h)` and proves Giraud's persistence of maximal contact in characteristic zero across every blowup chart:

1. On the transverse chart `D_+(X_h)`, the `(b - 1)`-st order weighted Euler operator sends `weierstrassChartZeroTransform` to `(-1)^(b - 1) * b!`, forcing `orderAt < b` (Kollár 2007).
2. On every strict-transform chart `D_+(X_j)` (`j ≠ h`), the `b`-controlled transform remains depressed Weierstrass in `z' = X_h / X_j`, confining points of order `≥ b` to `H'_j`.

**Main declarations**

- `AlgebraicGeometry.MaximalContactBlowup.BlowupTransform`: `centerDeg`, `chartSubst`, `weierstrassPoly`, `IsWeierstrassAlongCenter`, `IsDepressedWeierstrassAlongCenter`, `chartZeroEulerOp_weierstrassChartZeroTransform`, `orderAt_weierstrassChartZeroTransform_lt`, `orderAt_controlledTransform_chart_self_lt`, `orderAt_controlledTransform_chart_ne_mem_hyperplane`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Giraud 1975](https://doi.org/10.24033/asens.1286), *Contact maximal en caractéristique positive*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*


### Differential-Operator Derivative Ideals and Characteristic-Zero Order Drop

`PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.DerivativeIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/MaximalContactBlowup/DerivativeIdeal.lean) · 83 public theorems · 19 definitions · 1,446 lines

This module develops Grothendieck differential-operator derivative ideals (`derivIdeal R k I`), coordinate multi-index partial-derivative ideals on polynomial algebras (`coordDerivIdeal K k I`), local vanishing-order drop inequalities at arbitrary prime ideals, exact characteristic-zero vanishing-order drop and partial-derivative criteria at rational maximal ideals, marked polynomial ideals (`MarkedPolyIdeal σ K`) with rational singular-locus invariance, concrete witnesses over `ℚ` (the semicubical cusp and Whitney umbrella), and Kollár's characteristic-`p` sharpness counterexample `X₀ ^ p ∈ (ℤ/pℤ)[X₀]`.

**Main declarations**

- `AlgebraicGeometry.MaximalContactBlowup.DerivativeIdeal.derivIdeal`, `derivIdeal_derivIdeal_le`, `derivIdeal_pow_le`, `derivIdeal_one_mul_le`: Grothendieck differential-operator derivative ideals, filtration, tower composition, and Leibniz ideal-power and product containments.
- `AlgebraicGeometry.MaximalContactBlowup.DerivativeIdeal.pderiv_comm_end`, `pderivMultiIndex`, `coordDerivIdeal`, `coordDerivIdeal_coordDerivIdeal`, `coordDerivIdeal_mul_le`, `coordDerivIdeal_eq_derivIdeal`: coordinate multi-index partial-derivative ideals, exact tower composition, graded Leibniz product containment, and coincidence with `derivIdeal` in characteristic zero.
- `AlgebraicGeometry.MaximalContactBlowup.DerivativeIdeal.orderAt_le_orderAt_derivIdeal_add`, `pointMaximalIdeal`, `pointPrime`, `mem_pointMaximalIdeal_pow_iff_forall_pderivMultiIndex`, `natCast_le_orderAt_pointPrime_iff_coordDerivIdeal_le`, `orderAt_coordDerivIdeal_pointPrime`: local vanishing-order drop at arbitrary primes and exact characteristic-zero order drop at rational points.
- `AlgebraicGeometry.MaximalContactBlowup.DerivativeIdeal.MarkedPolyIdeal`, `MarkedPolyIdeal.singularSet_subset_deriv`, `MarkedPolyIdeal.rationalSingularSet_deriv_eq`: marked polynomial ideals, marked derivative lowering, and rational singular-locus invariance.
- `AlgebraicGeometry.MaximalContactBlowup.DerivativeIdeal.cuspMarked`, `whitneyMarked`, `charPCounterexampleIdeal`, `orderAt_coordDerivIdeal_one_charPCounterexample_ne`, `charPCounterexample_deriv_criterion_fails`: semicubical cusp and Whitney umbrella witnesses over `ℚ`, and prime-characteristic failure of order drop over `ZMod p`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Giraud 1975](https://doi.org/10.24033/asens.1286), *Contact maximal en caractéristique positive*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*


### Derivation Ideals, Stalk-Étale Base Change, and Étale Invariance of Marked Ideals

`PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.EtaleBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/MaximalContactBlowup/EtaleBaseChange.lean) · 78 public theorems · 10 definitions · 1,336 lines

This module develops the algebraic and scheme-theoretic étale invariance pillars underlying maximal-contact hypersurfaces and canonical characteristic-zero desingularization (Bierstone–Milman 1997; Włodarczyk 2005, §3.4; Kollár 2007, Ch. 3):

1. **First-order and iterated derivation ideals and formally étale commutation**: defines `firstDerivIdeal R I`, `iterDerivIdeal R k I`, and `liftDerivOfFormallyEtale B D`, establishes monotonicity, additivity, Leibniz product and power-drop bounds (`iterDerivIdeal_pow_le`), local and prime vanishing-order drop (`orderAt_le_iterDerivIdeal_add`), and exact commutation `(iterDerivIdeal R k I).map (algebraMap A B) = iterDerivIdeal R k (I.map (algebraMap A B))` along formally étale extensions of smooth algebras (`map_iterDerivIdeal_eq_of_smooth`).
2. **Faithfully flat unramified local order laws and `IsStalkEtaleLike` scheme base change**: proves vanishing-order non-decrease under local homomorphisms and exact preservation under faithfully flat unramified extensions, defines `IsStalkEtaleLike f` (with instances for flat formally unramified locally finite-type morphisms, étale morphisms, open immersions, and isomorphisms), and proves functorial pullback, exact singular-locus preimage commutation, and cover descent of `MarkedIdeal.IsResolved` and `MarkedIdeal.IsPermissibleCenter`.
3. **Étale normal crossings charts, concrete witnesses, and ramified sharpness**: proves derivation exhaustion and exact vanishing-order bounds on `TauCeti.SmoothPair.AlgebraicChart`, constructs Zariski-localization and affine-plane open-immersion witnesses, and formalizes Kollár's ramified quadratic counterexample `t ↦ u²` showing strict order jump and failure of derivation commutation without the unramified hypothesis.

**Main declarations**

- `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.firstDerivIdeal`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.iterDerivIdeal`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.liftDerivOfFormallyEtale`: first-order and iterated `R`-derivation ideals and unique derivation lifts along formally étale extensions.
- `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.iterDerivIdeal_pow_le`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.orderAt_le_iterDerivIdeal_add`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.map_iterDerivIdeal_eq`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.map_iterDerivIdeal_eq_of_smooth`: Leibniz power drop, prime vanishing-order drop, and formally étale commutation.
- `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.localOrder_le_map_of_isLocalHom`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.localOrder_map_eq_of_faithfullyFlat`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.orderAt_map_eq_of_etale`: local and prime vanishing-order laws under local and faithfully flat unramified homomorphisms.
- `IsStalkEtaleLike`, `preimage_singularLocus_subset_comap`, `singularLocus_comap_eq_of_isStalkEtaleLike`, `isResolved_iff_forall_comap_of_iUnion_range_eq_univ`, `isPermissibleCenter_iff_forall_comap_of_iUnion_range_eq_univ`: stalk-étale-like scheme morphisms, singular-locus commutation, and cover descent.
- `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.algebraicChart_iterDerivIdeal_eq_top`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.algebraicChart_orderAt_le_r`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.modelChart_orderAt_origin_eq_r`: derivation exhaustion and order bounds on `TauCeti.SmoothPair.AlgebraicChart`.
- `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.iterDerivIdeal_span_X_cube_rat`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.quadRamifiedMarkedIdeal_sharpness`, `AlgebraicGeometry.MaximalContactBlowup.EtaleBaseChange.map_firstDerivIdeal_ne_quadRamifiedHom`: concrete Zariski/open-immersion witnesses and Kollár's ramified quadratic counterexample.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*; [Giraud 1975](https://doi.org/10.24033/asens.1286), *Contact maximal en caractéristique positive*


### Permissible Marked Blowup Towers, Principalization Realization, and Automorphism Equivariance

`PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.FlatBlowupPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/MaximalContactBlowup/FlatBlowupPullback.lean) · 39 public theorems · 7 definitions · 857 lines

Building on `PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.FlatTransform`, this module constructs blowup automorphism lifts (`blowupAut`), lifted group actions (`liftBlowupAction`), permissible modification blowup steps (`MarkedBlowupStep`), and iterated permissible marked blowup towers (`MarkedBlowupTower`) on `Scheme.{u}`, proving birational pullback of effective Cartier divisors onto reduced schemes, modification blowup-tower realization, multiplicity-`1` principalization and strong-resolution bridges, step-by-step étale and flat universally open base change of marked blowup towers, `Aut(X, M)`-equivariance, and concrete arithmetic and `𝔸²_ℚ` witnesses (Bierstone–Milman 1997, §§1, 4, Włodarczyk 2005, §§3.4, 4, and Kollár 2007, Ch. 3).

**Main declarations**

- `AlgebraicGeometry.MaximalContactBlowup.FlatBlowupPullback`: `blowupAut`, `blowupAut_hom_blowupToBase`, `blowupAut_inv_blowupToBase`, `eq_blowupAut_hom`, `blowupAut_one`, `blowupAut_mul`, `liftBlowupAction`, `liftBlowupAction_apply`, `MarkedBlowupStep`, `markedBlowupStep_iff`, `MarkedBlowupTower`, `markedBlowupTower_zero_iff`, `markedBlowupTower_succ_iff`, `comap_isEffectiveCartier_of_isBirational`, `MarkedBlowupTower.isBlowupTower`, `MarkedBlowupTower.isModification`, `MarkedBlowupTower.isIso_morphismRestrict_of_disjoint`, `MarkedBlowupTower.isEffectiveCartier_comap`, `MarkedBlowupTower.isPrincipalization`, `MarkedBlowupTower.isStrongResolution_of_top`, `isModification_of_isPullback_of_universallyOpen`, `MarkedBlowupStep.comap_of_flat`, `MarkedBlowupTower.pullback_of_etale`, `MarkedBlowupTower.pullback_one_of_flat`, `eq_blowupMapIso_hom`, `comap_markedTransform_blowupMapIso`, `blowupAut_hom_eq_blowupCongr_comp_blowupMap`, `comap_markedTransform_blowupAut`, `comap_markedTransform_liftBlowupAction`, `markedBlowupStep_specInt_four_two`, `markedBlowupTower_specInt_four_two`, `not_markedBlowupStep_specInt_two_two`, `markedBlowupStep_affinePlaneOrigin`, `markedBlowupTower_affinePlaneOrigin`, `not_markedBlowupTower_zero_affinePlaneOrigin`, `affinePlanePermAction`, `affinePlaneSwapAut`, `comap_affinePlaneOriginIdealSheaf_perm`, `affinePlanePermAction_swap_mul_self`, `affinePlaneBlowupPermAction`, `blowupAut_witness_specInt`, `blowupAut_affinePlaneSwap_ne_one`, `blowupAut_affinePlaneSwap_mul_self`, `liftBlowupAction_witness_specInt`, `liftBlowupAction_witness_affinePlane`, `comap_markedTransform_affinePlaneBlowupPermAction`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Abramovich & Wang 1997](https://doi.org/10.4310/mrl.1997.v4.n3.a11), *Equivariant resolution of singularities in characteristic 0*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*


### Flat Base Change of Blowups, Colon Commutation, and Étale Singular-Locus Invariance

`PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.FlatTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/MaximalContactBlowup/FlatTransform.lean) · 55 public theorems · 7 definitions · 1,143 lines

This module develops center-congruence and flat base-change isomorphisms for blowups, morphism property lifting along `Scheme.IdealSheafData.blowupMap`, divisibility-guarded pullback of controlled and marked transforms along arbitrary scheme morphisms (including closed immersions of maximal-contact hypersurfaces), flat pullback commutation for ideal intersections, finite-type colons, saturations, and unconditional blowup transforms, étale invariance of pointwise vanishing orders and singular loci, and Kollár's non-flat sharpness counterexamples on `𝔸²_ℚ` (Bierstone and Milman 1997, §4, Włodarczyk 2005, §3.4, and Kollár 2007, Props. 3.19 and 3.60 and Ex. 3.19.1).

**Main declarations**

- `AlgebraicGeometry.MaximalContactBlowup.FlatTransform`: `blowupCongr`, `blowupCongr_hom_blowupToBase`, `blowupCongr_inv_blowupToBase`, `blowupCongr_refl`, `blowupCongr_symm`, `blowupCongr_trans`, `blowupBaseChangeIso`, `blowupBaseChangeIso_hom`, `blowupBaseChangeIso_hom_fst`, `blowupBaseChangeIso_hom_snd`, `blowupBaseChangeIso_inv_comp_fst`, `blowupBaseChangeIso_inv_comp_snd`, `isIso_blowupMap`, `blowupMapIso`, `blowupMapIso_hom`, `blowupMapIso_hom_blowupToBase`, `blowupMapIso_inv_blowupToBase`, `blowupMap_id`, `blowupMap_comp`, `flat_blowupMap`, `universallyOpen_blowupMap`, `smooth_blowupMap`, `etale_blowupMap`, `comap_exceptionalIdealSheaf_blowupMap`, `comap_totalTransform_blowupMap`, `isPermissibleCenter_comap`, `comap_controlledTransform_blowupMap_of_totalTransform_le`, `comap_controlledTransform_blowupMap_of_le_pow`, `comap_markedTransform_blowupMap_of_totalTransform_le`, `comap_markedTransform_blowupMap_of_isPermissibleCenter`, `map_inf_of_flat`, `map_colon_singleton_of_flat`, `map_colon_of_fg_of_flat`, `comap_inf_of_flat`, `comap_colon_of_flat`, `comap_saturation_of_flat`, `comap_controlledTransform_blowupMap_of_flat`, `comap_strictTransform_blowupMap_of_flat`, `comap_markedTransform_blowupMap_of_flat`, `orderAt_le_orderAt_comap`, `preimage_singularLocus_subset_comap`, `orderAt_comap_of_etale`, `singularLocus_comap_of_etale`, `isResolved_comap_of_etale`, `isResolved_comap_iff_of_etale_of_surjective`, `preimage_blowupMap_singularLocus_markedTransform_of_etale`, `blowupCongr_witness_specInt`, `blowupCongr_witness_affinePlane`, `blowupBaseChangeIso_witness_specInt`, `blowupBaseChangeIso_witness_affinePlane`, `blowupMapIso_witness_specInt`, `blowupMapIso_witness_affinePlane`, `affinePlaneYZeroι`, `isClosedImmersion_affinePlaneYZeroι`, `not_isPullback_blowupMap_affinePlaneYZero`, `not_isIso_blowupBaseChangeHom_affinePlaneYZero`, `affinePlaneParabolaIdealSheaf`, `controlledTransform_comap_ne_comap_controlledTransform_affinePlaneYZero`, `strictTransform_comap_ne_comap_strictTransform_affinePlaneYZero`, `markedTransform_comap_ne_comap_markedTransform_affinePlaneYZero`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*


### Scheme-Theoretic Power Rescaling and Commensurable Marked Ideals

`PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.MarkedRescaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/MaximalContactBlowup/MarkedRescaling.lean) · 56 public theorems · 3 definitions · 657 lines

This module develops scalar power rescaling (`rescalePow`), multiplicity-homogenized addition (`homogAdd`), and commensurable equivalence (`MarkedEquivalent`) of marked ideals on arbitrary schemes `X : Scheme.{u}`, proves stalk-order multiplicativity and singular-locus invariance on regular loci and regular schemes, and establishes exact commutation of `markedTransform` with graded multiplication, power rescaling, same-multiplicity addition, homogenized addition, and commensurable equivalence under effective Cartier divisibility.

**Main declarations**

- `AlgebraicGeometry.MaximalContactBlowup.MarkedRescaling.rescalePow`: scalar power rescaling `M ↦ (M.ideal ^ k, k * M.mult)`.
- `AlgebraicGeometry.MaximalContactBlowup.MarkedRescaling.homogAdd`: homogenized binary sum `(I, μ) ⊞ (J, ν) = (I^ν ⊔ J^μ, μ * ν)`.
- `AlgebraicGeometry.MaximalContactBlowup.MarkedRescaling.MarkedEquivalent`: commensurable equivalence `∃ k l > 0, rescalePow M k = rescalePow N l`.
- `AlgebraicGeometry.MaximalContactBlowup.MarkedRescaling.singularLocus_rescalePow`, `isResolved_rescalePow_iff`, `singularLocus_homogAdd`: invariance of singular loci and resolution on regular schemes.
- `AlgebraicGeometry.MaximalContactBlowup.MarkedRescaling.colon_sup_of_isEffectiveCartier`, `markedTransform_mul_of_totalTransform_le`, `markedTransform_rescalePow_of_totalTransform_le`, `markedTransform_hadd_of_totalTransform_le`, `markedTransform_homogAdd_of_totalTransform_le`, `MarkedEquivalent.markedTransform_of_totalTransform_le`: exact Cartier blowup transform commutation on arbitrary schemes.
- Concrete witnesses on `Spec (.of ℤ)` and `𝔸²_ℚ` and sharpness counterexamples on `Spec (.of (TrivSqZeroExt ℚ ℚ))` and `𝔸³_ℚ`.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*


### Maximal Contact Hypersurfaces, Derivative Ideals, and Smooth-Center Blowups

`PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.MaximalContactSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/MaximalContactBlowup/MaximalContactSynthesis.lean) · 45 public theorems · 20 definitions · 1,169 lines

Headline synthesis module uniting all seven pillars of the maximal-contact and permissible-blowup engine for characteristic-zero principalization and embedded desingularization following Bierstone–Milman (*Invent. Math.* 128, 1997, §§1, 4), Włodarczyk (*J. Amer. Math. Soc.* 18, 2005, §§3–4), and Kollár (*Lectures on Resolution of Singularities*, Princeton Univ. Press, 2007, Ch. 3):

1. **Grothendieck–Tschirnhaus maximal contact & `b!`-coefficient reduction** (`DerivativeIdeal` + `EtaleBaseChange` + `TschirnhausContact`).
2. **Chart-atlas persistence of maximal contact & commensurable rescaling** (`TschirnhausContact` + `BlowupTransform` + `MarkedRescaling`).
3. **Étale cover descent, closed-subscheme restriction & equivariant towers** (`EtaleBaseChange` + `FlatTransform` + `FlatBlowupPullback` + `MarkedRescaling`).
4. **End-to-end classical `ℚ`-examples & unified four-obstruction sharpness**.

**Main declarations**

- `toDerivMarkedIdeal`, `weierstrassDerivMarked`, `coeffDerivMarked`, `grothendieckTschirnhausContact`, `grothendieckTschirnhausSingEquiv`, `grothendieck_tschirnhaus_maximal_contact_reduction`: Cross-Pillar Theorem 1.
- `WeierstrassBlowupPresentation`, `weierstrassPolyToOptionPoly`, `complete_chart_atlas_persistence_of_maximal_contact`: Cross-Pillar Theorem 2.
- `range_blowupMap_of_flat`, `etale_cover_descent_permissible_and_markedTransform`, `closed_subscheme_restriction_markedTransform`, `markedBlowupTower_rescalePow`, `markedBlowupTower_etale_principalization_equivariance`: Cross-Pillar Theorem 3.
- `shiftedCusp_end_to_end_resolution_rat`, `whitney_and_cubic_end_to_end_rat`, `affinePlane_equivariant_tower_and_cover_rat`, `unified_four_obstruction_sharpness`: Pillar 4.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*; [Giraud 1975](https://doi.org/10.24033/asens.1286), *Contact maximal en caractéristique positive*


### Tschirnhaus Maximal Contact, Coefficient Ideals, and Characteristic-`p` Obstructions

`PaperLib.AlgebraicGeometry.Birational.MaximalContactBlowup.TschirnhausContact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/MaximalContactBlowup/TschirnhausContact.lean) · 82 public theorems · 32 definitions · 1,374 lines

Flags: 3 formalization caveats

This module develops characteristic-zero Tschirnhaus maximal-contact hypersurfaces, weighted coefficient marked ideals of multiplicity `b!`, and positive-characteristic derivative obstructions following Bierstone–Milman (*Invent. Math.* 128, 1997, §4), Włodarczyk (*J. Amer. Math. Soc.* 18, 2005, §3.5), Kollár (*Lectures on Resolution of Singularities*, Princeton Univ. Press, 2007, Ch. 3, §§3.53–3.61 and §3.75), and Narasimhan (*Duke Math. J.* 50, 1983).

**Main declarations**

- `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.IsWeierstrassOfOrder`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.IsDepressedWeierstrass`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.iterDerivZ`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.tschirnhausShift`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.tschirnhausCoord`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.tschirnhausAlgEquiv`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.tschirnhausCentered`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.iterDerivZ_sub_one_of_monic`: Weierstrass polynomials, exact `(b - 1)`-th transverse derivatives, and Tschirnhaus centering.
- `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.ratZeroLocus`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.ratSingLocus`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.MarkedPolyIdeal`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.zDerivIdeal`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.MaximalContactHypersurface`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.tschirnhausMaximalContact`: transverse derivative ideals, maximal-contact hypersurfaces, singular-locus containment, and characteristic-zero existence.
- `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.coeffWeight`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.coeffIdeal`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.coeffMarkedIdeal`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.depressedWeierstrass_orderAt_ge_iff`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.singLocusEquivSubZeroProd`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.singLocusEquivCoeffSingLocus`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.weierstrassSingLocusEquiv`: `b!`-weighted coefficient ideals and exact singular-locus dimension reduction.
- `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.cuspMaximalContact`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.cubicMaximalContact`, `AlgebraicGeometry.MaximalContactBlowup.TschirnhausContact.diagCharTwoMv`: concrete `ℚ`-surface witnesses and characteristic-`2` derivative obstructions.

**Sources**: [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Abhyankar 1998](https://doi.org/10.1007/978-3-662-03580-1), *Resolution of Singularities of Embedded Algebraic Surfaces*; [Giraud 1975](https://doi.org/10.24033/asens.1286), *Contact maximal en caractéristique positive*; [Bierstone & Milman 1997](https://doi.org/10.1007/s002220050141), *Canonical desingularization in characteristic zero by blowing up the maximum strata of a local invariant*; [Włodarczyk 2005](https://doi.org/10.1090/s0894-0347-05-00493-5), *Simple Hironaka resolution in characteristic zero*


### Birational Morphisms, Maximal Isomorphism Loci, and Exceptional Loci

`PaperLib.AlgebraicGeometry.Birational.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/Morphism.lean) · 48 public theorems · 8 definitions · 858 lines

This module develops birational morphisms of arbitrary schemes (`AlgebraicGeometry.IsBirational`), their bridge with proper birational modifications (`TauCeti.AlgebraicGeometry.IsModification`), their maximal base isomorphism open (`AlgebraicGeometry.Scheme.Hom.maxIsoOpen`) and closed exceptional locus (`AlgebraicGeometry.Scheme.Hom.exceptionalLocus`), generic-stalk and function-field isomorphisms on irreducible schemes, birationality of blowup projections away from nowhere-dense centers at full scheme-theoretic generality, and concrete separation witnesses on the affine line $\mathbb{A}^1_{\mathbb{Q}} = \mathrm{Spec}\,\mathbb{Q}[X]$.

**Main declarations**

- `AlgebraicGeometry.IsBirational`, `AlgebraicGeometry.isBirational_iff`: Prop-valued mixin class for scheme morphisms restricting to an isomorphism over a topologically dense open subscheme of the target with topologically dense preimage in the source.
- `AlgebraicGeometry.IsModification.toIsBirational`, `AlgebraicGeometry.isModification_iff_isProper_and_isBirational`, `AlgebraicGeometry.IsBirational.isModification_iff_isProper`, `AlgebraicGeometry.IsBirational.isModification`: characterizations bridging `IsBirational` and `TauCeti.AlgebraicGeometry.IsModification`.
- `AlgebraicGeometry.Scheme.Hom.maxIsoOpen`, `AlgebraicGeometry.Scheme.Hom.exceptionalLocus`, `AlgebraicGeometry.Scheme.Hom.isIso_morphismRestrict_maxIsoOpen`, `AlgebraicGeometry.Scheme.Hom.le_maxIsoOpen_iff`, `AlgebraicGeometry.Scheme.Hom.maxIsoOpen_eq_top_iff`, `AlgebraicGeometry.isBirational_iff_dense_maxIsoOpen`, `AlgebraicGeometry.Scheme.Hom.exceptionalLocus_eq_empty_iff_isIso`, `AlgebraicGeometry.Scheme.Hom.exceptionalLocus_comp_subset`: Zariski gluing over the maximal isomorphism open, density characterization of birationality, and closedness, emptiness, nontriviality, and composition properties of exceptional loci.
- `AlgebraicGeometry.IsBirational.of_isIso`, `AlgebraicGeometry.IsBirational.of_isOpenImmersion_of_isDominant`, `AlgebraicGeometry.IsBirational.dense_preimage`, `AlgebraicGeometry.IsBirational.toIsDominant`, `AlgebraicGeometry.IsBirational.comp`, `AlgebraicGeometry.IsBirational.partialIso`, `AlgebraicGeometry.IsBirational.birationalOver`, `AlgebraicGeometry.IsBirational.birational`: permanence, dominance, multiplicative morphism property instances, and partial-isomorphism bridges.
- `AlgebraicGeometry.IsBirational.genericPoint_eq`, `AlgebraicGeometry.IsBirational.isIso_stalkMap_genericPoint`, `AlgebraicGeometry.IsBirational.isIso_functionFieldMap`, `AlgebraicGeometry.IsBirational.functionFieldRingEquiv`: generic-point preservation and isomorphisms of generic stalks and function fields on irreducible schemes.
- `AlgebraicGeometry.Scheme.IdealSheafData.isBirational_blowupToBase`, `AlgebraicGeometry.Scheme.IdealSheafData.isModification_blowupToBase_of_isProper`, `AlgebraicGeometry.Scheme.IdealSheafData.isModification_blowupToBase_of_fg`, `AlgebraicGeometry.Scheme.IdealSheafData.isModification_blowupToBase_of_isLocallyNoetherian`: birationality and modification criteria for blowups away from nowhere-dense centers.
- `AlgebraicGeometry.affineLinePuncturedRatι`, `AlgebraicGeometry.affineLineOriginRatι`, `AlgebraicGeometry.exists_isBirational_not_isModification`, `AlgebraicGeometry.exists_isProper_not_isBirational`: concrete witnesses on $\mathrm{Spec}\,\mathbb{Q}[X]$ and nontrivial separation witnesses over $\mathbb{Q}$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Mori 1982](https://doi.org/10.2307/2007050), *Threefolds Whose Canonical Bundles Are Not Numerically Effective*


### Birational Rational Maps and Birational Automorphism Groups

`PaperLib.AlgebraicGeometry.Birational.RationalMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/RationalMap.lean) · 73 public theorems · 10 definitions · 1,042 lines

This module develops the theory of birational rational maps (`Scheme.RationalMap.IsBirational`), their birational inverses (`Scheme.RationalMap.inv`), and the birational automorphism group (`Scheme.BirationalAut`) of an irreducible scheme on top of Mathlib's `Scheme.PartialIso`, `Scheme.RationalMap`, and `Scheme.RationalMap.comp`.

**Main declarations**

- `AlgebraicGeometry.Scheme.RationalMap.IsBirational`, `RationalMap.partialIso`, `RationalMap.inv`, `AlgebraicGeometry.Scheme.BirationalAut`.
- `PartialIso.isBirational_toRationalMap`, `RationalMap.IsBirational.isDominant`, `birational_iff_exists_isBirational`, `birationalOver_iff_exists_isBirational_isOver`, `IsBirational.toRationalMap_partialIso`, `Hom.isBirational_toRationalMap_of_isBirational`, `Hom.isBirational_toRationalMap_of_isIso`, `Hom.isBirational_toRationalMap_of_isOpenImmersion_of_isDominant`, `PartialIso.toRationalMap_trans`, `RationalMap.IsBirational.comp`.
- `PartialIso.toRationalMap_symm`, `RationalMap.comp_inv`, `RationalMap.inv_comp`, `RationalMap.eq_inv_iff`, `RationalMap.existsUnique_comp_eq_id`, `RationalMap.eq_inv_iff_comp_eq_id`, `RationalMap.existsUnique_isDominant_comp_eq_id`, `RationalMap.inv_id`, `RationalMap.inv_inv`, `RationalMap.inv_comp_eq`, `PartialIso.isOver_of_toRationalMap_isOver`, `RationalMap.isOver_inv`, `RationalMap.isOver_inv_iff`, `BirationalAut.instGroup`, `BirationalAut.ofAut`, `BirationalAut.ofAut_injective`.
- `PartialIso.cremonaInvolution`, `BirationalAut.cremonaInvolution`, `BirationalAut.orderOf_cremonaInvolution`, `BirationalAut.cremonaInvolution_notMem_range_ofAut`, `BirationalAut.instNontrivialSpecRatPolynomial`, `RationalMap.exists_not_isBirational`, `RationalMap.exists_isDominant_not_isBirational`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Dolgachev & Iskovskikh 2009](https://doi.org/10.1007/978-0-8176-4745-2_11), *Finite Subgroups of the Plane Cremona Group*; [Prokhorov 2011](https://doi.org/10.1090/s1056-3911-2011-00586-9), *Simple finite subgroups of the Cremona group of rank 3*; [Prokhorov & Shramov 2016](https://doi.org/10.1353/ajm.2016.0017), *Jordan property for Cremona groups*


### Field Endomorphism Degree Tower Law and Generic-Stalk Spreading Out

`PaperLib.AlgebraicGeometry.Birational.SpreadingOut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Birational/SpreadingOut.lean) · 27 public theorems · 3 definitions · 679 lines

Flags: 1 formalization caveat

This module develops the multiplicative degree tower law for ring homomorphisms between fields, finiteness and positivity of the extension degree of algebra endomorphisms on field extensions essentially of finite type, separating degree witnesses on univariate rational function fields, spreading out of generic-stalk isomorphisms along dominant morphisms of integral schemes to dense-open and birational over-isomorphisms, and a pentagon-relation criterion forcing a dominant endomorphism to induce a generic-stalk isomorphism.

**Main definitions**

- `PaperLib.RingHom.fieldFinrank`: the vector-space extension degree `[K₂ : φ(K₁)]` of a ring homomorphism `φ : K₁ →+* K₂` between fields (totalized to `0` when infinite-dimensional).
- `PaperLib.RatFunc.sqEndo`: the ring endomorphism `X ↦ X ^ 2` of `RatFunc K`.
- `PaperLib.RatFunc.sqEndoAlgHom`: the `K`-algebra endomorphism `X ↦ X ^ 2` of `RatFunc K`.

**Main results**

- `PaperLib.RingHom.fieldFinrank_id`, `PaperLib.RingHom.fieldFinrank_comp`, `PaperLib.RingHom.fieldFinrank_eq_one_iff`, `PaperLib.RingHom.fieldFinrank_eq_finrank_fieldRange`, `PaperLib.RingHom.fieldFinrank_pos_of_finiteDimensional`, `PaperLib.RingHom.finiteDimensional_comp_of_finiteDimensional`
- `PaperLib.AlgHom.finiteDimensional_fieldRange_of_essFiniteType`, `PaperLib.AlgHom.fieldFinrank_pos_of_essFiniteType`
- `PaperLib.RatFunc.fieldFinrank_sqEndo`, `PaperLib.RatFunc.one_lt_fieldFinrank_sqEndo`, `PaperLib.RatFunc.one_lt_fieldFinrank_sqEndo_rat`, `PaperLib.RatFunc.not_surjective_sqEndo`, `PaperLib.RatFunc.fieldFinrank_pos_sqEndoAlgHom`, `PaperLib.RatFunc.fieldFinrank_pos_sqEndoAlgHom_rat`
- `PaperLib.AlgebraicGeometry.exists_opens_iso_of_isIso_stalkMap_genericPoint`, `PaperLib.AlgebraicGeometry.partialIso_toRationalMap_and_isOver`, `PaperLib.AlgebraicGeometry.birationalOver_of_isIso_stalkMap_genericPoint`, `PaperLib.AlgebraicGeometry.schemeBirationalOver_of_isIso_stalkMap_genericPoint`, `PaperLib.AlgebraicGeometry.isIso_stalkMap_genericPoint_of_pentagon`

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Troisième partie)*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


