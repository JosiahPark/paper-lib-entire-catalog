# Reductive Group

Area `PaperLib.RepresentationTheory.ReductiveGroup` of DeepMind's PaperLib: 12 modules, 357 public theorems, 217 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjointToricWonderful` | 11 | General-Rank Split Adjoint Toric Wonderful Realization |
| `AlgebraicTori` | 20 | Algebraic Tori and Arbitrary-Field Galois Character Duality |
| `ArithmeticLattices` | 40 | Borel–Harish-Chandra, Godement's Criterion, and Arithmetic Lattice Witnesses |
| `ArithmeticSubgroups` | 46 | Arithmetic and `S`-Arithmetic Subgroups of Linear Algebraic `ℚ`-Groups |
| `FlagBorelWeil` | 53 | Weight Line Comodules, Cox--Plücker Algebras, and Borel--Weil--Bott Theory |
| `FlagSphericalWonderful` | 60 | Luna--Vust Colored Fans, Wonderful Orbit Stratifications, and Matrix Compactifications |
| `GaloisForms` | 35 | Galois Forms of Hopf Algebras, Speiser Descent, and Anisotropic Group Schemes |
| `LanglandsTotalPositivity` | 34 | Projective Similitude Coinvariants, Langlands Dual Groups, and Lusztig Total Positivity |
| `LinearAlgebraicGroups` | 18 | Linear Algebraic Groups, Component Actions, Jordan Equivariance, and Unipotent Radicals |
| `ReductiveChevalleySchemes` | 14 | Characteristic-Free `GSpin` and `Spin` Affine Group Schemes |
| `SpecialLinearFlags` | 11 | General-Rank Borel--Weil Semi-Invariant Vanishing and Dominance for `SLₙ` |
| `TorusDecomposition` | 15 | Reynolds Lattice Averaging and the Split--Anisotropic Torus Isogeny |

### General-Rank Split Adjoint Toric Wonderful Realization

`PaperLib.RepresentationTheory.ReductiveGroup.AdjointToricWonderful` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/AdjointToricWonderful.lean) · 11 public theorems · 6 definitions · 391 lines

This module constructs the rank-`r` split adjoint toric wonderful model `T_ad ↷ k^r` over an arbitrary field `k` under standard Lean axioms, establishing:

- the root-lattice character isomorphism `Hom(Multiplicative (ℤΦ), kˣ) ≃* (Δ → kˣ)` evaluated on the simple-root `ℤ`-basis;
- the wonderful `T_ad`-stratification of `k^r` by coordinate hyperplanes `D_i = {x | x_i = 0}` with `2^r` orbits, open torus orbit `X_∅^∘ ≃ T_ad`, and Zariski-open dense principal open set `D(∏ i, X_i) ⊆ Spec k[X₀, ..., X_{r-1}]`;
- simple normal crossings of the boundary divisors: linear independence of coordinate differentials `dx_i`, surjectivity of the normal restriction `k^r → k^I`, exact tangent intersection dimension `r - |I|`, and smooth closed-stratum coordinate rings `k[X₀, ..., X_{r-1}] / (X_i : i ∈ I) ≃ₐ[k] k[X_j : j ∉ I]`;
- the canonical cone-orbit bijection between the `2^r` cones of `adjointWonderfulColoredFan b` and the `2^r` orbits of `T_ad ↷ k^r`.

**Main declarations**

- `SphericalVariety.adjointTorusSimpleRootEquiv`, `SphericalVariety.adjointTorusSimpleRootEquiv_apply`, `SphericalVariety.adjointToricBoundaryDivisor`, `SphericalVariety.adjointToricBoundaryDivisor_def`, `SphericalVariety.mem_adjointToricBoundaryDivisor_iff`, `SphericalVariety.instIsWonderfulStratificationAdjointToric`, `SphericalVariety.natCard_adjointToric_orbits`, `SphericalVariety.adjointToricOpenOrbitEquiv`, `SphericalVariety.coe_adjointToricOpenOrbitEquiv_apply`, `SphericalVariety.coe_adjointToricOpenOrbitEquiv_smul`, `SphericalVariety.isOpen_and_dense_adjointToricOpenOrbit_primeSpectrum`, `SphericalVariety.linearIndependent_adjointToricDivisorDifferentials`, `SphericalVariety.surjective_adjointToricNormalRestriction`, `SphericalVariety.finrank_adjointToricClosedStratum_tangent`, `SphericalVariety.adjointToricClosedStratumCoordRingEquiv`, `SphericalVariety.adjointWonderfulConeOrbitEquiv`, `SphericalVariety.adjointWonderfulConeOrbitEquiv_apply`.

**Literature-linked results**

- *theorem, close match* — 2^r orbit count, Zariski density of the open torus orbit, and simple normal crossings of the coordinate boundary divisors. (4 declarations; De Concini & Procesi 1983; Luna & Vust 1983)

**Sources**: [De Concini & Procesi 1983](https://doi.org/10.1007/bfb0063234), *Complete symmetric varieties*; [Luna & Vust 1983](https://doi.org/10.1007/bf02564633), *Plongements d’espaces homogènes*


### Algebraic Tori and Arbitrary-Field Galois Character Duality

`PaperLib.RepresentationTheory.ReductiveGroup.AlgebraicTori` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/AlgebraicTori.lean) · 20 public theorems · 10 definitions · 607 lines

Galois lattice `k`-rank, anisotropy, maximal split and anisotropic lattice quotients, separable-closure splitting of finite-type multiplicative-type group schemes, and arbitrary-field character and cocharacter categorical equivalences for algebraic tori under standard Lean axioms.

**Main declarations**

- `TauCeti.GaloisLatticeCat.fixedSubrepresentation`, `TauCeti.GaloisLatticeCat.fixedSublattice`, `TauCeti.GaloisLatticeCat.kRank`, `TauCeti.GaloisLatticeCat.IsAnisotropic`, `TauCeti.GaloisLatticeCat.dualFixedAnnihilator`, `TauCeti.GaloisLatticeCat.maximalSplitQuotient`, `TauCeti.GaloisLatticeCat.maximalAnisotropicQuotient`: `Γ_k`-fixed sublattices, `k`-rank, anisotropy, and maximal split and anisotropic lattice quotients.
- `TauCeti.TorusCommHopfAlgCat.rank`, `TauCeti.TorusCommHopfAlgCat.kRank`, `TauCeti.TorusCommHopfAlgCat.IsAnisotropic`: geometric rank, `k`-rank, and `k`-anisotropy of an algebraic `k`-torus.
- `HopfAlgebra.groupLikeSpanned_baseChange_separableClosure`, `HopfAlgebra.existsUnique_geometricCharacterMap_eq_of_multiplicativeType`, `HopfAlgebra.geometricCharacterRepresentationMap_surjective_of_multiplicativeType`, `HopfAlgebra.torusCharacterLatticeFunctor_full`, `HopfAlgebra.torusCharacterLatticeFunctor_isEquivalence`, `HopfAlgebra.torusCocharacterLatticeFunctor_isEquivalence`: separable-closure splitting of multiplicative-type groups and arbitrary-field character and cocharacter equivalences for tori.

**Literature-linked results**

- *theorem, exact match* — Separable-closure splitting of finite-type multiplicative-type group schemes and anti-equivalence/equivalence between k-tori and continuous Galois lattices. (3 declarations; Milne 2017; Borel 1991; Springer 1998; Waterhouse 1979)

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### Borel–Harish-Chandra, Godement's Criterion, and Arithmetic Lattice Witnesses

`PaperLib.RepresentationTheory.ReductiveGroup.ArithmeticLattices` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/ArithmeticLattices.lean) · 40 public theorems · 9 definitions · 1,185 lines

Flags: 7 results depend on megatheorems

Building on `PaperLib.RepresentationTheory.ReductiveGroup.ArithmeticSubgroups` and `PaperLib.RepresentationTheory.Reductive.ReductionTheory`, this module develops the rational character/cocharacter theory, derives the Borel–Harish-Chandra and Godement lattice criteria for connected reductive linear algebraic `ℚ`-groups as `@[megatheorem_corollary]` consequences of the Siegel fundamental-set theorem on `G(ℝ)^1`, proves the reductive `ℚ`-anisotropy to trivial-character implication unconditionally under standard Lean axioms, and provides unconditional base/sharpness witnesses:

1. **Rational characters, cocharacters, and `ℚ`-anisotropy**: the multiplicative equivalence `HopfAlgebra.characterGroupLikeMulEquiv` between convolution bialgebra morphisms `WithConv (R[T;T⁻¹] →ₐc[R] H)` and `GroupLike R H`, and the `ℚ`-anisotropy predicate `HopfAlgebra.IsRationalAnisotropic H` on `ℚ`-cocharacters `H →ₐc[ℚ] ℚ[T;T⁻¹]`.
2. **Borel–Harish-Chandra and Godement criteria and semisimple/`SL_n` corollaries**: `HopfAlgebra.borel_harish_chandra_isLattice_iff` (Borel–Harish-Chandra, *Ann. of Math.* 75 (1962), Theorem 9.4) and `HopfAlgebra.godement_isUniformLattice_iff` (Theorem 11.8), proved as `@[megatheorem_corollary]` consequences of `PaperLib.ReductiveGroup.borel_harish_chandra_siegel_fundamental_set` and the unconditional necessity theorems in `ReductionTheory`, together with the unconditional theorem `HopfAlgebra.subsingleton_groupLike_of_isRationalAnisotropic_of_reductive` and corollaries for connected semisimple `ℚ`-groups and arithmetic subgroups of `SL_n(ℝ)`.
3. **Unmarked classical base cases and sharpness witnesses under standard Lean axioms**:
- `SO₂(ℤ) ≤ SO₂(ℝ)` (and `SO_n(ℤ) ≤ SO_n(ℝ)`) is unconditionally a uniform lattice and a Haar lattice, matching `ℚ`-anisotropy of `SO_{2, ℚ}`;
- `GL₁(ℤ) = {±1} ≤ GL₁(ℝ)` is neither a Haar lattice nor a uniform lattice, witnessing that `Subsingleton (GroupLike ℚ H)` cannot be omitted in `borel_harish_chandra_isLattice_iff`;
- `SL₂(ℤ) ≤ SL₂(ℝ)` is neither cocompact nor a uniform lattice, witnessing that `IsRationalAnisotropic H` cannot be omitted in `godement_isUniformLattice_iff`.

**Public declarations** (extracted from source; the module docstring lists none)

`groupLikeToLaurentBialgHom`, `groupLikeToLaurentBialgHom_T`, `characterGroupLikeMulEquiv`, `characterGroupLikeMulEquiv_apply`, `characterGroupLikeMulEquiv_symm_apply`, `characterGroupLikeEquiv`, `subsingleton_laurentBialgHom_iff_groupLike`, `IsRationalAnisotropic`, `isRationalAnisotropic_def`, `isRationalAnisotropic_iff`, `isRationalAnisotropic_iff_forall_eq_unit_comp_counit`, `isRationalAnisotropic_iff_subsingleton`, `isRationalAnisotropic_congr`, `isLattice_map_iff`, `subsingleton_groupLike_of_isRationalAnisotropic_of_reductive`, `borel_harish_chandra_isLattice_iff`, `godement_isUniformLattice_iff`, `subsingleton_groupLike_of_semisimple`, `isLattice_of_semisimple`, `isLattice_specialLinear_of_isArithmeticSubgroupOf`, `isLattice_integralSubgroup_specialLinear`, `realPointsContinuousMulEquiv`, `isLattice_of_isArithmeticSubgroup`, `isLattice_range_map_intCast`, `discreteTopology_range_map_intCast`, `isUniformLattice_range_map_intCast`, `isLattice_range_map_intCast`, `compactSpace_realPointsSubgroup_specialOrthogonal`, `isUniformLattice_and_isLattice_integralSubgroup_specialOrthogonal`, `isRationalAnisotropic_specialOrthogonal_two`, `nontrivial_groupLike_generalLinear_one`, `not_isRationalAnisotropic_generalLinear_one`, `finite_range_map_intCast_fin_one`, `not_compactSpace_fin_one_real`, `not_isCocompact_range_map_intCast_fin_one`, `not_isUniformLattice_range_map_intCast_fin_one`, `not_isLattice_range_map_intCast_fin_one`, `not_isUniformLattice_integralSubgroup_bot_one`, `not_isLattice_integralSubgroup_bot_one`, `not_isRationalAnisotropic_specialLinear_two` …

**Literature-linked results**

- *theorem, exact match* — Borel-Harish-Chandra finite-covolume criterion (1962, Theorem 9.4), proved from ReductionTheory: an arithmetic subgroup Γ ≤ G(ℝ) of a connected reductive linear algebraic ℚ-group G is a Haar lattice iff G admits no nontrivial ℚ-rational character. (1 declaration; Borel & Harish-Chandra 1962)
- *theorem, exact match* — Godement compactness criterion (Borel & Harish-Chandra 1962, Theorem 11.8; Godement 1964), proved from ReductionTheory: an arithmetic subgroup Γ ≤ G(ℝ) of a connected reductive linear algebraic ℚ-group G is a uniform (cocompact) lattice iff G is ℚ-anisotropic. (1 declaration; Borel & Harish-Chandra 1962; Godement 1964)
- *theorem, exact match* — Corollaries for semisimple ℚ-groups, SL_n(ℤ), and SO_n(ℤ), plus non-lattice GL₁(ℤ) and non-cocompact SL₂(ℤ) sharpness witnesses. (6 declarations; Borel & Harish-Chandra 1962; Godement 1964; Raghunathan 1972)

**Sources**: [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Godement 1964](https://openalex.org/W182374552), *Domaines fondamentaux des groupes arithmétiques*; [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*


### Arithmetic and `S`-Arithmetic Subgroups of Linear Algebraic `ℚ`-Groups

`PaperLib.RepresentationTheory.ReductiveGroup.ArithmeticSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/ArithmeticSubgroups.lean) · 46 public theorems · 16 definitions · 872 lines

For a closed subgroup scheme `G = Spec(H)` of `GL_{n, ℚ}` cut out by a Hopf ideal `I : TauCeti.HopfIdeal ℚ (TauCeti.GeneralLinear.coordinateHopfAlgebra ℚ n)` with coordinate Hopf algebra `H = O(GL_{n, ℚ}) / I`, this module develops:

1. **Real Lie group points, arithmetic subgroups, and `S`-arithmetic subgroups**: the closed real matrix subgroup `HopfAlgebra.realPointsSubgroup I ≤ GL(Fin n, ℝ)` (with induced `SecondCountableTopology`, `LocallyCompactSpace`, and `BorelSpace`), the standard integral subgroup `HopfAlgebra.integralSubgroup I`, the arithmeticity predicate `HopfAlgebra.IsArithmeticSubgroupOf I`, compatibility at `I = ⊥` with `Matrix.GeneralLinearGroup.IsArithmeticSubgroup`, and the `S`-integer ring `HopfAlgebra.SIntegerRing S` with `S`-arithmetic subgroups `HopfAlgebra.sIntegralSubgroup I S` and `HopfAlgebra.IsSArithmeticSubgroupOf I S` recovering the integral theory at `S = ∅`.
2. **Unconditional discreteness and coordinate-Hopf embedding independence**: every arithmetic subgroup carries the discrete subspace topology, and any `ℚ`-bialgebra isomorphism `φ : H₂ ≃ₐc[ℚ] H₁` between coordinate Hopf algebras induces a topological group isomorphism on real points carrying `integralSubgroup I₁` to a subgroup commensurable with `integralSubgroup I₂` under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`generalLinearQuotient`, `generalLinearQuotient_obj`, `realPointsSubgroup`, `realPointsSubgroup_def`, `realPointsSubgroup_eq_map_quotientPointsSubgroup`, `mem_realPointsSubgroup_iff`, `realPointsSubgroup_bot`, `isClosed_realPointsSubgroup`, `realPointsMulEquiv`, `coe_realPointsMulEquiv_apply`, `realPointsContinuousMulEquiv`, `coe_realPointsContinuousMulEquiv`, `integralSubgroup`, `integralSubgroup_def`, `map_subtype_integralSubgroup`, `IsArithmeticSubgroupOf`, `isArithmeticSubgroupOf_def`, `isArithmeticSubgroupOf_integralSubgroup`, `realPointsSubgroup_anti`, `mem_integralSubgroup_iff`, `isArithmeticSubgroupOf_iff`, `IsArithmeticSubgroupOf.of_commensurable`, `isArithmeticSubgroupOf_congr`, `IsArithmeticSubgroupOf.inf`, `isArithmeticSubgroupOf_bot_iff`, `isArithmeticSubgroupOf_bot_subgroupOf_iff`, `sIntegerSubmonoid`, `sIntegerSubmonoid_def`, `sIntegerSubmonoid_eq_of_notMem_zero`, `sIntegerSubmonoid_eq_of_forall_prime`, `sIntegerSubmonoid_empty`, `sIntegerSubmonoid_mono`, `SIntegerRing`, `sIntegerToReal`, `sIntegerToReal_algebraMap`, `sIntegerToReal_injective`, `sIntegralSubgroup`, `sIntegralSubgroup_def`, `sIntegralSubgroup_mono`, `sIntegralSubgroup_empty` …

**Literature-linked results**

- *theorem, exact match* — Discreteness of arithmetic subgroups and independence of arithmeticity from the choice of faithful ℚ-representation (Borel-Harish-Chandra invariance up to commensurability). (5 declarations; Borel & Harish-Chandra 1962; Borel 1969; Platonov & Rapinchuk 1994)

**Sources**: [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*


### Weight Line Comodules, Cox--Plücker Algebras, and Borel--Weil--Bott Theory

`PaperLib.RepresentationTheory.ReductiveGroup.FlagBorelWeil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/FlagBorelWeil.lean) · 53 public theorems · 20 definitions · 1,393 lines

This module develops rank-one group-like character comodules, semi-invariant coordinate submodules, induced costandard global-section modules, Frobenius reciprocity, Cox--Plücker graded multiplication, the characteristic-free rank-one Borel--Weil theorem on `SL₂`, integral Demazure operators `D_w` on arbitrary finite reduced integral root data, the Weyl character and dimension formulas, Bott's shifted-Weyl reflection laws, the exact singular-wall vanishing criterion, and the Borel--Weil--Bott chamber dichotomy under standard Lean axioms.

**Main declarations**

- `Bialgebra.CharacterComodule`, `Bialgebra.CharacterComodule.equivR`, `Bialgebra.CharacterComodule.instComodule`, `Bialgebra.semiInvariantSubmodule`, `Bialgebra.mul_mem_semiInvariantSubmodule`, `Bialgebra.instGradedMonoidSemiInvariantSubmodule`, `Bialgebra.costandardModule`, `Bialgebra.costandardSemiInvariantEquiv`, `Bialgebra.costandardFrobeniusEquiv`.
- `Matrix.SpecialLinearGroup.sl2Entry`, `Matrix.SpecialLinearGroup.sl2BorelFundWeight`, `Matrix.SpecialLinearGroup.sl2BorelWeight`, `Matrix.SpecialLinearGroup.semiInvariantSubmodule_sl2BorelWeight_eq_bot_of_neg`, `Matrix.SpecialLinearGroup.costandardModule_sl2BorelWeight_eq_bot_of_neg`, `Matrix.SpecialLinearGroup.sl2SemiInvariantHomogeneousEquiv`, `Matrix.SpecialLinearGroup.sl2CostandardHomogeneousEquiv`, `Matrix.SpecialLinearGroup.finrank_costandardModule_sl2BorelWeight`.
- `RootPairing.weightAugmentation`, `RootPairing.augmentation_demazureOperator_single`, `RootPairing.demazureOperator_idempotent`.
- `RootPairing.intDotAction`, `RootPairing.demazureWordOperator`, `RootPairing.demazureWordOperator_eq_prod_map_of_isReduced`, `RootPairing.demazureWordOperator_braid`, `RootPairing.weylCharacter`, `RootPairing.weylDenominator_mul_weylCharacter`, `RootPairing.isWeylInvariant_weylCharacter`, `RootPairing.prod_height_flip_mul_weightAugmentation_weylCharacter`, `RootPairing.weylDimensionFormula`, `RootPairing.weylDimensionFormula_of_weylVector`, `RootPairing.weightAugmentation_weylCharacter_pos_of_mem_dominantChamber`, `RootPairing.weylCharacter_intDotAction`, `RootPairing.weightAugmentation_weylCharacter_intDotAction`, `RootPairing.weylCharacter_eq_zero_iff`, `RootPairing.weightAugmentation_weylCharacter_eq_zero_iff`, `RootPairing.borelWeilBott_dichotomy`.
- `Matrix.SpecialLinearGroup.typeAOne_demazure_eulerChar`, `Matrix.SpecialLinearGroup.typeAOne_demazure_eulerChar_eq_finrank_costandard`, `Matrix.SpecialLinearGroup.typeAOne_demazure_eulerChar_neg_of_lt_neg_one`.

**Literature-linked results**

- *theorem, exact match* — Weyl character and dimension formulas, dot-action sign law, singular-wall vanishing criterion, and Borel-Weil-Bott chamber dichotomy. (6 declarations; Jantzen 2007; Bott 1957; Demazure 1974)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Bott 1957](https://doi.org/10.2307/1969996), *Homogeneous Vector Bundles*; [Demazure 1974](https://doi.org/10.24033/asens.1261), *Désingularisation des variétés de Schubert généralisées*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Luna--Vust Colored Fans, Wonderful Orbit Stratifications, and Matrix Compactifications

`PaperLib.RepresentationTheory.ReductiveGroup.FlagSphericalWonderful` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/FlagSphericalWonderful.lean) · 60 public theorems · 30 definitions · 1,277 lines

This module develops boundary-divisor wonderful `2^r` orbit stratifications, Luna--Vust valuation cones and colored fans for spherical embeddings, the simplicial wonderful colored fan of the adjoint valuation cone together with the antidominant Weyl-chamber fundamental domain, and the general-`n` projective matrix compactification `ℙ(Mₙ(k))` of `PGLₙ(k)` specializing at `n = 2` to the rank-one De Concini--Procesi compactification `ℙ(M₂(k)) = PGL₂(k) ⊔ (ℙ¹(k) × ℙ¹(k))` over arbitrary fields under standard Lean axioms.

**Main declarations**

- `MulAction.openStratum`, `MulAction.closedStratum`, `MulAction.IsWonderfulStratification`, `MulAction.wonderfulOrbitEquiv`, `MulAction.natCard_wonderfulOrbits`, `MulAction.closedStratumOrderEmbedding`, `MulAction.closedStratum_univ_subset_and_nonempty`.
- `SphericalVariety.lunaVustValuationCone`, `SphericalVariety.ColoredCone`, `SphericalVariety.ColoredCone.IsColoredFace`, `SphericalVariety.ColoredFan`, `SphericalVariety.ColoredFan.IsComplete`, `SphericalVariety.ColoredFan.IsToroidal`, `SphericalVariety.ColoredFan.IsWonderful`.
- `SphericalVariety.adjointSimpleRootBasis`, `SphericalVariety.adjointSimpleRootSet`, `SphericalVariety.adjointNegCoweightBasis`, `SphericalVariety.adjointValuationCone_eq_hull_neg_dualBasis`, `SphericalVariety.salient_adjointValuationCone`, `SphericalVariety.isSimplicial_adjointValuationCone`, `SphericalVariety.adjointColoredFace`, `SphericalVariety.adjointWonderfulColoredFan`, `SphericalVariety.isWonderful_adjointWonderfulColoredFan`, `SphericalVariety.existsUnique_mem_orbit_weylGroup_antidominantChamber`.
- `SphericalVariety.DeConciniProcesi.matrixBimulLinearEquivN`, `SphericalVariety.DeConciniProcesi.instMulActionPGLCompactification`, `SphericalVariety.DeConciniProcesi.pglOpenOrbit`, `SphericalVariety.DeConciniProcesi.pglOpenOrbitEquiv`, `SphericalVariety.DeConciniProcesi.projMatrixRank`, `SphericalVariety.DeConciniProcesi.rankStratum`, `SphericalVariety.DeConciniProcesi.closedRankStratum`, `SphericalVariety.DeConciniProcesi.rankStratum_top_eq_pglOpenOrbit`, `SphericalVariety.DeConciniProcesi.rankStratum_one_eq_range_matrixSegre`, `SphericalVariety.DeConciniProcesi.rankStratum_transitive`, `SphericalVariety.DeConciniProcesi.pglCompactificationOrbitEquiv`, `SphericalVariety.DeConciniProcesi.natCard_pglCompactification_orbits`, `SphericalVariety.DeConciniProcesi.matrixBimulLinearEquiv`, `SphericalVariety.DeConciniProcesi.instMulActionPGL2Compactification`, `SphericalVariety.DeConciniProcesi.pgl2BoundaryDivisor`, `SphericalVariety.DeConciniProcesi.range_matrixSegre_eq_pgl2BoundaryDivisor`, `SphericalVariety.DeConciniProcesi.pgl2BoundarySegreEquiv`, `SphericalVariety.DeConciniProcesi.instIsWonderfulStratificationPGL2`, `SphericalVariety.DeConciniProcesi.pgl2OpenOrbitEquiv`, `SphericalVariety.DeConciniProcesi.natCard_pgl2Compactification_orbits`.

**Literature-linked results**

- *theorem, exact match* — Identification of PGL_n × PGL_n orbits on ℙ(M_n(k)) with matrix rank strata and Segre boundary divisor ℙ¹ × ℙ¹ of the wonderful compactification of PGL₂. (5 declarations; Luna & Vust 1983; De Concini & Procesi 1983)

**Sources**: [Luna & Vust 1983](https://doi.org/10.1007/bf02564633), *Plongements d’espaces homogènes*; [De Concini & Procesi 1983](https://doi.org/10.1007/bfb0063234), *Complete symmetric varieties*


### Galois Forms of Hopf Algebras, Speiser Descent, and Anisotropic Group Schemes

`PaperLib.RepresentationTheory.ReductiveGroup.GaloisForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/GaloisForms.lean) · 35 public theorems · 33 definitions · 1,395 lines

Develops two foundational layers of the arithmetic theory of affine and reductive group schemes over fields under standard Lean axioms:

1. **Twisted `L/k`-forms of bialgebras/Hopf algebras and Speiser Galois descent**: `HopfAlgebra.IsGaloisForm`, pointed isomorphism classes `HopfAlgebra.GaloisFormClass`, and the pointed bijection `HopfAlgebra.galoisFormClassEquivNonabelianH1` with `TauCeti.NonabelianH1 (L ≃ₐ[k] L) ((L ⊗[k] H₀) ≃ₐc[L] (L ⊗[k] H₀))` for finite Galois `L/k`.
2. **Anisotropic affine group schemes and cocharacter bridges**: `HopfAlgebra.IsAnisotropicGroup` (`Subsingleton (H →ₐc[R] LaurentPolynomial R)`), invariance under bialgebra equivalence, diagonalizable character-lattice criterion, split `𝔾_m` negative witness, finite constant-group anisotropy, and the norm-one real circle torus `U(1)_ℝ` as a nontrivial anisotropic `ℂ/ℝ`-Galois form of `𝔾_{m,ℝ}`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsGaloisForm`, `isGaloisForm_def`, `isGaloisForm_iff`, `IsGaloisForm.refl`, `IsGaloisForm.symm`, `IsGaloisForm.trans`, `baseChangeBialgEquiv`, `baseChangeBialgEquiv_tmul`, `IsGaloisForm.of_bialgEquiv`, `GaloisForm`, `trivial`, `setoid`, `GaloisFormClass`, `mk`, `mk_eq_mk_iff`, `exists_rep`, `one_def`, `mk_eq_one_iff`, `bialgAut_mul_apply`, `bialgAut_one_apply`, `bialgAut_inv_apply`, `scalarGalHom`, `scalarGalHom_tmul`, `scalarGalHom_one`, `scalarGalHom_mul`, `scalarGalHom_inv_self`, `scalarGalHom_self_inv`, `galConjBialgEquiv`, `galConjBialgEquiv_apply`, `galSmul_bialgAut_apply`, `galoisFormClassEquivNonabelianH1`, `galoisFormClassEquivNonabelianH1_one`, `galoisFormClassEquivNonabelianH1_symm_one`, `IsAnisotropicGroup`, `isAnisotropicGroup_def`, `isAnisotropicGroup_iff`, `trivialCocharacter`, `trivialCocharacter_apply`, `isAnisotropicGroup_iff_forall_eq_trivialCocharacter`, `isAnisotropicGroup_congr` …

**Literature-linked results**

- *theorem, exact match* — Galois-descent classification of twisted Hopf-algebra forms via H¹ and nontriviality/anisotropy of the ℂ/ℝ-form U(1)_ℝ of 𝔾_m. (5 declarations; Milne 2017; Springer 1998; Knus, Merkurjev, Rost & Tignol 1998)

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### Projective Similitude Coinvariants, Langlands Dual Groups, and Lusztig Total Positivity

`PaperLib.RepresentationTheory.ReductiveGroup.LanglandsTotalPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/LanglandsTotalPositivity.lean) · 34 public theorems · 16 definitions · 1,121 lines

Formalizes projective similitude coordinate coinvariant sub-Hopf algebras, pinned Langlands dual Chevalley group schemes and algebraic $L$-groups, and Lusztig nonnegative submonoids with the Whitney–Loewner–Cauchy–Binet total positivity bridge under standard Lean axioms:

1. **Projective similitude coordinate coinvariants (`PGSim_n(C)`, `PGO_n`, `PGSp_{2m}`)**: Central scalar cocharacter `HopfAlgebra.projSimilitudeScalarHom` representing $(g, \mu) \mapsto (\lambda g, \lambda^2 \mu)$, right $\mathbb{G}_{m,R}$-coaction `HopfAlgebra.projSimilitudeScalarCoaction`, projective similitude coinvariant subalgebra `HopfAlgebra.projSimilitudeCoinvariants` (with Hopf subalgebra theorem `HopfAlgebra.isHopfSubalgebra_projSimilitudeCoinvariants`, bundled commutative Hopf algebra `HopfAlgebra.projSimilitudeCoordHopfAlgebra`, degree-zero rational coordinate invariants `HopfAlgebra.mul_mul_inv_multiplier_mem_projSimilitudeCoinvariants`, and specializations `HopfAlgebra.projOrthogonalCoinvariants` and `HopfAlgebra.projSymplecticCoinvariants`).
2. **Pinned Langlands dual Chevalley datum, group scheme, and semidirect $L$-group**: Adjoint Geck–Chevalley datum `TauCeti.DynkinType.langlandsDualDatum` of the dual Dynkin type $t^\vee$, affine group scheme `TauCeti.DynkinType.langlandsDualGroupScheme` over $\mathbb{Z}$ paired with `t.scChevalleyDatum`, diagram-automorphism action on dual $A$-points, and algebraic Langlands $L$-group `TauCeti.DynkinType.langlandsLGroup` ($G^\vee(A) \rtimes \Gamma$).
3. **Lusztig nonnegative submonoids and total positivity**: `TauCeti.DynkinType.ChevalleyDatum.lusztigNonnegSubmonoid` in $D(R)$ over strictly linearly ordered commutative rings $R$ (closed under $1$, $*$, and positive split-torus conjugation) and `Matrix.GeneralLinearGroup.lusztigNonnegSubmonoid` in $\mathrm{GL}_n(R)$ (closed under $1$, $*$, positive diagonal conjugation, and matrix transpose), the Cauchy–Binet total nonnegativity bridge `Matrix.GeneralLinearGroup.isTotallyNonneg_of_mem_lusztigNonnegSubmonoid`, strict total positivity of the rank-$2$ Lusztig positive cell (`Matrix.isTotallyPositive_lusztigCellFinTwo`), and sharpness witness `Matrix.not_isTotallyNonneg_one_sub_single_finTwo`.

**Main declarations**

- `HopfAlgebra.projSimilitudeScalarHom`, `HopfAlgebra.projSimilitudeScalarCoaction`, `HopfAlgebra.projSimilitudeCoinvariants`, `HopfAlgebra.isHopfSubalgebra_projSimilitudeCoinvariants`, `HopfAlgebra.projSimilitudeCoordHopfAlgebra`, `HopfAlgebra.mul_mul_inv_multiplier_mem_projSimilitudeCoinvariants`, `HopfAlgebra.projOrthogonalCoinvariants`, `HopfAlgebra.projSymplecticCoinvariants`.
- `TauCeti.DynkinType.langlandsDualDatum`, `TauCeti.DynkinType.langlandsDualGroupScheme`, `TauCeti.DynkinType.langlandsDualGraphAut`, `TauCeti.DynkinType.langlandsLGroup`.
- `TauCeti.DynkinType.ChevalleyDatum.lusztigNonnegSubmonoid`, `TauCeti.DynkinType.ChevalleyDatum.torusPoints_conj_mem_lusztigNonnegSubmonoid`, `Matrix.GeneralLinearGroup.lusztigNonnegSubmonoid`, `Matrix.GeneralLinearGroup.transpose_mem_lusztigNonnegSubmonoid`, `Matrix.GeneralLinearGroup.isTotallyNonneg_of_mem_lusztigNonnegSubmonoid`, `Matrix.isTotallyPositive_lusztigCellFinTwo`, `Matrix.not_isTotallyNonneg_one_sub_single_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Total nonnegativity of matrices in Lusztig's submonoid of GL_n via Whitney-Loewner-Cauchy-Binet factorization. (4 declarations; Lusztig 1994)

**Sources**: [Lusztig 1994](https://doi.org/10.1007/978-1-4612-0261-5_20), *Total Positivity in Reductive Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Linear Algebraic Groups, Component Actions, Jordan Equivariance, and Unipotent Radicals

`PaperLib.RepresentationTheory.ReductiveGroup.LinearAlgebraicGroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/LinearAlgebraicGroups.lean) · 18 public theorems · 10 definitions · 870 lines

Component-group Galois actions and cotangent Lie algebra differentials, automorphism equivariance of multiplicative Jordan decompositions with imperfect-field failure, and perfect-field Galois descent of the geometric unipotent radical alongside the imperfect pseudo-reductive dichotomy under standard Lean axioms.

**Main declarations**

- In `TauCeti.FiniteTypeCommHopfAlgCat`, `smul_one_geometricComponentGroup`, `geometricallyConnected_iff_subsingleton_geometricComponentGroup`, and `geometricallyConnected_iff_forall_geometricComponent_eq_one`, together with `Bialgebra.dualCotangentLieHom`: Galois invariance of `1 ∈ π₀(G_{k̄})`, geometric connectedness criteria, and cotangent-dual Lie differentials of bialgebra morphisms.
- `HopfAlgebra.Point.jordanDecomposition_aut`, `HopfAlgebra.Point.semisimplePart_aut`, `HopfAlgebra.Point.unipotentPart_aut`, `HopfAlgebra.Point.mem_range_algebraicClosure_iff_semisimplePart_and_unipotentPart`, `HopfAlgebra.ImperfectJordanWitness.exists_imperfect_jordan_parts_not_rational`: automorphism equivariance and perfect-field rationality of Jordan parts, and `[[0, t], [1, 0]] ∈ GL₂(𝔽₂(t))`.
- In `TauCeti.FiniteTypeCommHopfAlgCat`, `smoothUnipotentCommHopfAlgProperty_of_baseChange`, `baseChangeHopfIdeal_unipotentRadicalDefiningIdeal_linear_algebraic_groups`, and `pseudoReductiveCommHopfAlgProperty_iff_reductive_of_perfectField`, together with `HopfAlgebra.ImperfectUnipotentRadicalWitness` for `Res_{k'/k} 𝔾_m`: perfect-field descent of `R_u(G_{k̄})`, pseudo-reductive vs. reductive equivalence over perfect fields, and the `Res_{k'/k} 𝔾_m` witness over `𝔽₂(t)`.

**Literature-linked results**

- *theorem, exact match* — Automorphism invariance of Jordan decomposition, failure of rationality over imperfect fields, equivalence of pseudo-reductivity and reductivity over perfect fields, and the Conrad-Gabber-Prasad inseparable Weil-restriction counterexample. (5 declarations; Borel 1991; Springer 1998; Milne 2017; Conrad, Gabber & Prasad 2010)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*


### Characteristic-Free `GSpin` and `Spin` Affine Group Schemes

`PaperLib.RepresentationTheory.ReductiveGroup.ReductiveChevalleySchemes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/ReductiveChevalleySchemes.lean) · 14 public theorems · 31 definitions · 1,413 lines

Formalizes characteristic-free Clifford algebra base change and the affine group schemes `GSpin(Q)` and `Spin(Q)` over arbitrary commutative rings under standard Lean axioms:

1. **Characteristic-free Clifford algebra base change and subset basis**: Canonical `A`-algebra equivalence `CliffordAlgebra.charFreeBaseChangeAlgEquiv` (`Cl(Q_A) ≃ₐ[A] A ⊗[R] Cl(Q)`) without inverting `2`, reversal compatibility `CliffordAlgebra.charFreeToBaseChange_reverse`, and the rank-`2 ^ n` characteristic-free basis `CliffordAlgebra.stdCliffordBasis` respecting the `ℤ/2ℤ`-grading and vector summand.
2. **Coordinate Hopf algebras, group schemes, and functor of points**: Polynomial matrix-multiplier subgroup `CliffordAlgebra.gspinMatrixSubgroup`, Hopf ideals and coordinate Hopf `R`-algebras `CliffordAlgebra.gspinCoordHopfAlgebra` and `CliffordAlgebra.spinCoordHopfAlgebra`, affine group schemes `CliffordAlgebra.gspinGroupScheme` and `CliffordAlgebra.spinGroupScheme`, and universal `A`-point group isomorphisms `CliffordAlgebra.gspinPointsMulEquiv` and `CliffordAlgebra.spinPointsMulEquiv` onto characteristic-free Clifford vector-normalizer subgroups.
3. **Spinor norm exactness, central scalar cocharacter, field points, and hyperbolic witness**: Spinor norm coordinate morphism `CliffordAlgebra.gspinNormCoordHom` (`GSpin(Q) → 𝔾_{m,R}`) with scheme-theoretic kernel `Spin(Q)` (`CliffordAlgebra.spinGroupSchemeIsoKernelNorm`, `CliffordAlgebra.isPullback_spinGroupScheme`), central scalar cocharacter `CliffordAlgebra.gspinScalarCoordHom` (`𝔾_{m,R} → GSpin(Q)`) composing to `λ ↦ λ²`, classical field-point equivalences `CliffordAlgebra.gspinFieldPointsMulEquiv` and `CliffordAlgebra.spinFieldPointsMulEquiv`, and the characteristic-free split hyperbolic plane witness `QuadraticForm.finTwoHyperbolicForm`.

**Main declarations**

- `CliffordAlgebra.charFreeBaseChangeAlgEquiv`, `CliffordAlgebra.charFreeToBaseChange_reverse`, `CliffordAlgebra.stdCliffordBasis`.
- `CliffordAlgebra.gspinMatrixSubgroup`, `CliffordAlgebra.gspinCliffordSubgroup`, `CliffordAlgebra.spinCliffordSubgroup`, `CliffordAlgebra.gspinMatrixEquivClifford`, `CliffordAlgebra.gspinHopfIdeal`, `CliffordAlgebra.gspinCoordHopfAlgebra`, `CliffordAlgebra.gspinGroupScheme`, `CliffordAlgebra.gspinPointsMulEquiv`.
- `CliffordAlgebra.gspinNormCoordHom`, `CliffordAlgebra.spinHopfIdeal`, `CliffordAlgebra.spinCoordHopfAlgebra`, `CliffordAlgebra.spinGroupScheme`, `CliffordAlgebra.spinGroupSchemeIsoKernelNorm`, `CliffordAlgebra.isPullback_spinGroupScheme`, `CliffordAlgebra.spinPointsMulEquiv`, `CliffordAlgebra.gspinScalarCoordHom`, `CliffordAlgebra.gspinNormCoordHom_comp_gspinScalarCoordHom`.
- `CliffordAlgebra.gspinFieldPointsMulEquiv`, `CliffordAlgebra.spinFieldPointsMulEquiv`, `QuadraticForm.finTwoHyperbolicForm`, `QuadraticForm.nondegenerate_charFreeBaseChange_finTwoHyperbolicForm`, `CliffordAlgebra.nontrivial_spinPoints_finTwoHyperbolicForm`.

**Literature-linked results**

- *theorem, exact match* — Realization of Spin(Q) as the scheme-theoretic kernel of the spinor norm on GSpin(Q) and quadratic scaling on central scalars. (4 declarations; Knus, Merkurjev, Rost & Tignol 1998; Milne 2017)

**Sources**: [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### General-Rank Borel--Weil Semi-Invariant Vanishing and Dominance for `SLₙ`

`PaperLib.RepresentationTheory.ReductiveGroup.SpecialLinearFlags` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/SpecialLinearFlags.lean) · 11 public theorems · 13 definitions · 1,273 lines

This module develops the general-rank (`Fin n`) Borel--Weil semi-invariant and costandard-module classification for the special linear group scheme `SLₙ` over any commutative ring `R`, under standard Lean axioms:

- Matrix entries `slnEntry`, diagonal Borel characters `slnBorelDiagChar`, determinant relation `prod_slnBorelDiagChar_eq_one`, fundamental Borel weights `slnBorelFundWeight`, and integer Borel weights `slnBorelWeight`.
- Bottom-row flag minors / Plücker coordinates `slnFlagMinor` and their `Bₙ`-semi-invariance `slnFlagMinor_mem_semiInvariantSubmodule`.
- Explicit highest-weight vectors `slnHighestWeightVector` for dominant weights `Monotone μ`, their `Bₙ`-semi-invariance `slnHighestWeightVector_mem_semiInvariantSubmodule`, and non-vanishing via counit normalization `counit_slnHighestWeightVector_eq_one`.
- Non-dominant Borel--Weil vanishing `semiInvariantSubmodule_slnBorelWeight_eq_bot_of_not_monotone` over every commutative ring `R` via rank-one root-subgroup reductions `SL₂ ↪ SLₙ` and scalar extension to `O(SLₙ)`.
- Equivalence of non-vanishing with dominance (`Monotone μ`) for both semi-invariant submodules over any nontrivial commutative ring (`semiInvariantSubmodule_slnBorelWeight_ne_bot_iff`) and costandard modules over any field (`costandardModule_slnBorelWeight_ne_bot_iff`).

**Main declarations**

- `Matrix.SpecialLinearGroup.slnEntry`, `Matrix.SpecialLinearGroup.slnBorelDiagChar`, `Matrix.SpecialLinearGroup.prod_slnBorelDiagChar_eq_one`.
- `Matrix.SpecialLinearGroup.slnBorelFundWeight`, `Matrix.SpecialLinearGroup.slnBorelWeight`, `Matrix.SpecialLinearGroup.slnBorelWeight_def`, `Matrix.SpecialLinearGroup.slnBorelWeight_zero`, `Matrix.SpecialLinearGroup.slnBorelWeight_add`, `Matrix.SpecialLinearGroup.slnBorelWeight_neg`.
- `Matrix.SpecialLinearGroup.slnFlagMinor`, `Matrix.SpecialLinearGroup.slnFlagMinor_mem_semiInvariantSubmodule`.
- `Matrix.SpecialLinearGroup.slnHighestWeightVector`, `Matrix.SpecialLinearGroup.slnHighestWeightVector_mem_semiInvariantSubmodule`, `Matrix.SpecialLinearGroup.counit_slnHighestWeightVector_eq_one`.
- `Matrix.SpecialLinearGroup.semiInvariantSubmodule_slnBorelWeight_eq_bot_of_not_monotone`, `Matrix.SpecialLinearGroup.semiInvariantSubmodule_slnBorelWeight_ne_bot_iff`, `Matrix.SpecialLinearGroup.costandardModule_slnBorelWeight_ne_bot_iff`.

**Literature-linked results**

- *theorem, exact match* — Non-vanishing of SL_n Borel-Weil semi-invariant and costandard modules H⁰(SL_n/B_n, ℒ_μ) if and only if μ is dominant. (4 declarations; Jantzen 2007; Green 1980)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Green 1980](https://doi.org/10.1007/bfb0092296), *Polynomial Representations of GL_n*


### Reynolds Lattice Averaging and the Split--Anisotropic Torus Isogeny

`PaperLib.RepresentationTheory.ReductiveGroup.TorusDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ReductiveGroup/TorusDecomposition.lean) · 15 public theorems · 23 definitions · 969 lines

Integral Reynolds group-norm averaging on Galois lattices, invariance of `k`-rank under contragredient duality, maximal split and anisotropic subtori of algebraic `k`-tori, the central multiplication isogeny `T_s × T_a → T`, and concrete split and real circle torus witnesses under standard Lean axioms.

**Main declarations**

- `TauCeti.GaloisLatticeCat.reynoldsNorm`, `TauCeti.GaloisLatticeCat.ker_reynoldsNorm_eq_dualFixedAnnihilator`, `TauCeti.GaloisLatticeCat.kRank_dual`, `TauCeti.GaloisLatticeCat.instIsAnisotropicMaximalAnisotropicQuotient`, `TauCeti.GaloisLatticeCat.splitAnisotropicHom`, `TauCeti.GaloisLatticeCat.splitAnisotropicHom_injective_and_finite_quotient`: Reynolds norm kernel, dual `k`-rank identity, anisotropy of `M / M^{Γ_k}`, and finite-cokernel embedding `M ⟶ M_s ⊕ M_a`.
- `TauCeti.TorusCommHopfAlgCat.prod`, `TauCeti.TorusCommHopfAlgCat.characterLatticeProdIso`, `TauCeti.TorusCommHopfAlgCat.maximalSplitSubtorus`, `TauCeti.TorusCommHopfAlgCat.maximalAnisotropicSubtorus`, `TauCeti.TorusCommHopfAlgCat.rank_eq_kRank_add_rank_maximalAnisotropicSubtorus`, `TauCeti.TorusCommHopfAlgCat.splitAnisotropicIsogeny`, `TauCeti.TorusCommHopfAlgCat.isCentralIsogeny_splitAnisotropicIsogeny`: torus products, maximal split and anisotropic subtori, rank additivity, and central isogeny `T_s × T_a → T`.
- `HopfAlgebra.splitTorus`, `HopfAlgebra.rank_and_kRank_splitTorus`, `HopfAlgebra.realCircleSignRep`, `HopfAlgebra.realCircleTorus`, `HopfAlgebra.rank_and_anisotropic_realCircleTorus`: split torus `𝔾_{m,k}^n` and real norm-one circle torus `R^{(1)}_{ℂ/ℝ} 𝔾_m` witnesses.

**Literature-linked results**

- *theorem, exact match* — Decomposition rank(T) = rank_k(T) + rank(T_a) and centrality/isogeny of the multiplication morphism T_s × T_a → T. (4 declarations; Borel 1991; Milne 2017; Springer 1998)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*


