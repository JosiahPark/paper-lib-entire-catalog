# Smooth Admissible

Area `PaperLib.RepresentationTheory.SmoothAdmissible` of DeepMind's PaperLib: 16 modules, 546 public theorems, 172 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelian` | 42 | Abelian Structure on `Rep.Smooth`, Central $\mathrm{Ext}$ Annihilation, and Filtration Clearing |
| `AlgebraicHaar/Basic` | 51 | Algebraic Haar Measure, Modular Character, Pro-Order Invertibility, and Elementary Sections |
| `AlgebraicHaar/Frobenius` | 4 | Degree-0 Frobenius Reciprocity for Closed Subgroups |
| `AlgebraicHaar/QuotientIntegral` | 11 | Algebraic Quotient Integration in Stages, Exactness, and Hecke-Resolution Isomorphism |
| `CompactInduction/Basic` | 36 | Smooth Induction, Compact Smooth Induction, and Right Frobenius Reciprocity |
| `CompactInduction/Duality` | 15 | Transitivity and Smooth Contragredient Duality of Open Compact Induction |
| `CompactInduction/OpenSubgroup` | 13 | Open-Subgroup Compact Induction and Left Frobenius Reciprocity |
| `DiscreteBridge` | 60 | Discrete Action Continuity, Character Twists, and Compact Smooth Semisimplicity |
| `FrobeniusExt/Projectives` | 24 | Projective Generators and Enough Projectives in `Rep.Smooth` |
| `FrobeniusExt/Reciprocity` | 21 | Higher-Degree Closed-Subgroup Frobenius Reciprocity and Coinvariants |
| `HeckeAlgebra/Basic` | 37 | Left-Coset Permutation Representations and Double-Coset Hecke Actions |
| `HeckeAlgebra/SphericalEquivalence` | 10 | Compact-Open Averaging Bridge and the Spherical Hecke Equivalence |
| `InvolutionLattice` | 73 | Symmetric Spaces, Involution Quotient Lattices, and Unramified Tori |
| `MatrixCoefficient` | 58 | Smooth Contragredient Functoriality, Annihilator Duality, and Matrix Coefficients |
| `OrbitFiltration` | 42 | Double-Coset Orbit Filtrations, Support Exact Sequences, and Krull Specialization |
| `Schur` | 49 | Smooth Schur's Lemmas, Central Characters, and External Tensor Products |

### Abelian Structure on `Rep.Smooth`, Central $\mathrm{Ext}$ Annihilation, and Filtration Clearing

`PaperLib.RepresentationTheory.SmoothAdmissible.Abelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/Abelian.lean) · 42 public theorems · 15 definitions · 872 lines

Abelian and $A$-linear category structure on smooth representations `Rep.Smooth A G`, central annihilation of `CategoryTheory.Abelian.Ext` along finite filtrations (generalizing and specializing to `Rep.Smooth A G`), and filtration denominator clearing for intertwining maps.

**Main declarations**

- `Rep.Smooth.instContainsZeroIsSmooth`, `Rep.Smooth.instIsClosedUnderSubobjectsIsSmooth`, `Rep.Smooth.instIsClosedUnderQuotientsIsSmooth`, `Rep.Smooth.instIsClosedUnderBinaryProductsIsSmooth`, `Rep.Smooth.instIsClosedUnderFiniteProductsIsSmooth`, `Rep.Smooth.centerToCatCenter`.
- `Rep.Smooth.ofSubrepresentation`, `Rep.Smooth.ofSubquotient`, `Rep.Smooth.shortExact_ofSubrepresentation_ofSubquotient`.
- `CategoryTheory.Abelian.Ext.sub_smul_eq_zero_of_catCenter`, `CategoryTheory.Abelian.Ext.mul_smul_eq_zero_of_shortExact_left`, `CategoryTheory.Abelian.Ext.mul_smul_eq_zero_of_shortExact_right`, `CategoryTheory.Abelian.Ext.prod_smul_eq_zero_of_filtrations`, `CategoryTheory.Abelian.Ext.subsingleton_of_filtrations_isUnit`, `Rep.Smooth.ext_prod_smul_eq_zero_of_filtrations`, `Rep.Smooth.ext_eq_zero_of_filtrations_isUnit`.
- `Subrepresentation.liftQ`, `Subrepresentation.subquotientMk`, `Subrepresentation.subquotientLiftQ`, `Representation.rangeAlgebraMapSubrep`, `Representation.IntertwiningMap.prod_smul_apply_mem_of_filtration`, `Representation.IntertwiningMap.prodSmulCodRestrictOfFiltration`, `Representation.IntertwiningMap.prod_smul_mem_range_algebraMap_of_filtration`, `Representation.IntertwiningMap.prodSmulToLinearCharacterOfFiltration`.
- `Rep.Smooth.exists_central_ext_separation_zmod2`, `Representation.exists_filtration_denominator_clearing_zmod2`.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Algebraic Haar Measure, Modular Character, Pro-Order Invertibility, and Elementary Sections

`PaperLib.RepresentationTheory.SmoothAdmissible.AlgebraicHaar.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/AlgebraicHaar/Basic.lean) · 51 public theorems · 9 definitions · 1,369 lines

This module develops `R`-valued algebraic Haar volumes, algebraic modular characters on topological groups equipped with a compact open subgroup `U₀` whose pro-order is invertible in `R`, and elementary sections `F_{v, U}` of compact smooth induction from a subgroup `K ≤ H`.

**Main declarations**

- `Subgroup.instNonarchimedeanGroup`: every subgroup of a nonarchimedean group is nonarchimedean in the subspace topology.
- `OpenSubgroup.IsProOrderInvertible`, `OpenSubgroup.IsProOrderInvertible.mono`, `OpenSubgroup.IsProOrderInvertible.conj`, `OpenSubgroup.IsProOrderInvertible.comap_open`, `OpenSubgroup.IsProOrderInvertible.comap_closed`, `OpenSubgroup.isProOrderInvertible_of_charZero`: pro-order invertibility and stability.
- `OpenSubgroup.algHaarVol`, `OpenSubgroup.algHaarVol_self`, `OpenSubgroup.algHaarVol_eq_index_mul`, `OpenSubgroup.algHaarVol_isUnit_of_isProOrderInvertible`, `OpenSubgroup.algHaarVol_isUnit_of_le`, `OpenSubgroup.algModularChar`, `OpenSubgroup.algModularChar_comp_openSubgroup`, `OpenSubgroup.IsAlgUnimodular`: normalized `R`-valued algebraic Haar volume, modular character, and unimodularity.
- `Subgroup.relIndex_eq_mul_map_ker`: relative-index multiplicativity `[K : W] = [f(K) : f(W)] * [K ∩ ker f : W ∩ ker f]` across any group homomorphism `f : G →* Q`.
- `OpenSubgroup.isProOrderInvertible_comap_equiv`, `OpenSubgroup.isProOrderInvertible_map_open`, `OpenSubgroup.algAutoModulus`, `OpenSubgroup.topConjAut`, `OpenSubgroup.algAutoModulus_conj`, `OpenSubgroup.algAutoModulus_eq_of_isProOrderInvertible`, `OpenSubgroup.algAutoModulus_equiv_congr`, `OpenSubgroup.algAutoModulus_exact`: automorphism modulus `[α(K) : K]`, lattice-index transport, and exact-sequence modulus factorization.
- `Representation.compactSmoothIndSection`, `Representation.compactSmoothIndSection_map_k`, `Representation.compactSmoothIndSection_refinement`, `Representation.doubleCosetSetoid`, `Representation.finite_image_doubleCoset_support`, `Representation.compactSmoothInd_eq_finsum_doubleCoset`: elementary sections `F_{v, U}`, `K`-translation, normal refinement, and finite double-coset spanning decomposition.

**Sources**: [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Degree-0 Frobenius Reciprocity for Closed Subgroups

`PaperLib.RepresentationTheory.SmoothAdmissible.AlgebraicHaar.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/AlgebraicHaar/Frobenius.lean) · 4 public theorems · 9 definitions · 1,082 lines

This module proves degree-0 Frobenius reciprocity for compact smooth induction from a closed subgroup of a nonarchimedean group equipped with a compact open subgroup of invertible pro-order.

**Main declarations**

- `Representation.compactSmoothIndClosedFrobeniusEquivMod`, `Representation.compactSmoothIndClosedFrobeniusEquivMod_apply`, `Representation.compactSmoothIndClosedFrobeniusEquivMod_symm_apply_section`: general degree-0 closed-subgroup Frobenius reciprocity `Hom_H(c-Ind_K^H τ, W ⊗ δ_H η) ≃ₗ[A] Hom_K(τ, W ⊗ δ_K η|_K)`.
- `Representation.compactSmoothIndClosedFrobeniusEquiv`, `Representation.compactSmoothIndClosedFrobeniusEquiv_apply`, `Representation.compactSmoothIndClosedFrobeniusEquiv_symm_apply_section`: unimodular degree-0 closed-subgroup Frobenius reciprocity `Hom_H(c-Ind_K^H τ, W ⊗ η) ≃ₗ[A] Hom_K(τ, W ⊗ δ_K η|_K)`.

**Sources**: [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Mackey 1951](https://doi.org/10.2307/2372309), *On Induced Representations of Groups*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Algebraic Quotient Integration in Stages, Exactness, and Hecke-Resolution Isomorphism

`PaperLib.RepresentationTheory.SmoothAdmissible.AlgebraicHaar.QuotientIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/AlgebraicHaar/QuotientIntegral.lean) · 11 public theorems · 7 definitions · 875 lines

This module develops algebraic quotient integration (including integration in stages along nested closed subgroups), proves that compact smooth induction preserves injective, surjective, and exact sequences of smooth representations on a locally compact nonarchimedean group, constructs the canonical `H`-equivariant isomorphism `c-Ind_K^H (C_c^∞(K, A)) ≃ C_c^∞(H, A)`, and provides domain-authentic positive and negative witnesses on `Equiv.Perm (Fin 3)`.

**Main declarations**

- `Representation.algQuotIntegral`, `Representation.algQuotIntegral_apply_section`: canonical algebraic quotient integral `c-Ind_K^H (W ⊗ δ_K η|_K) → W ⊗ δ_H η` and its evaluation on elementary sections.
- `Representation.algQuotIntegralStage`, `Representation.algQuotIntegral_stages`: integration in stages along nested closed subgroups `K₁ ≤ K₂ ≤ H`.
- `Representation.IntertwiningMap.compactSmoothIndMap_injective`, `Representation.IntertwiningMap.compactSmoothIndMap_surjective`, `Representation.IntertwiningMap.compactSmoothIndMap_exact`: exactness of `compactSmoothInd K`.
- `Representation.rightRegularCc`, `Representation.isSmooth_rightRegularCc`, `Representation.compactSmoothIndRightRegularCcEquiv`: right-regular compactly supported locally constant function representation `C_c^∞(H, A)` and canonical `H`-equivariant isomorphism `c-Ind_K^H (C_c^∞(K, A)) ≃ C_c^∞(H, A)`.
- `permFin3_algebraicHaar_witness_rat`, `not_isProOrderInvertible_permFin3_zmod2`: positive and negative witnesses on `Equiv.Perm (Fin 3)` over `ℚ` and `ZMod 2`.

**Sources**: [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Smooth Induction, Compact Smooth Induction, and Right Frobenius Reciprocity

`PaperLib.RepresentationTheory.SmoothAdmissible.CompactInduction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/CompactInduction/Basic.lean) · 36 public theorems · 9 definitions · 457 lines

This module develops the foundational theory of smooth induction and compact smooth induction for representations of topological groups, establishing their functoriality, smoothness, cocompact equality, and Right Frobenius Reciprocity.

**Main declarations**

- `Representation.smoothIndSubmodule`, `Representation.smoothInd`, `Representation.IntertwiningMap.smoothIndMap`: underlying `k`-submodule, smooth representation, and functoriality of smooth induction `Ind_H^G(σ)`.
- `Representation.compactSmoothIndSubmodule`, `Representation.compactSmoothInd`, `Representation.compactSmoothIndInclusion`, `Representation.IntertwiningMap.compactSmoothIndMap`: underlying `k`-submodule, representation, canonical `G`-equivariant inclusion into `smoothInd H σ`, and functoriality of `c-Ind_H^G(σ)`.
- `Representation.isSmooth_smoothInd`, `Representation.isSmooth_compactSmoothInd`, `Representation.compactSmoothIndSubmodule_eq_smoothIndSubmodule_of_mul_compact`, `Representation.compactSmoothIndSubmodule_eq_smoothIndSubmodule_of_compactSpace`, `Representation.compactSmoothIndSubmodule_eq_smoothIndSubmodule_of_finiteIndex`, `Representation.compactSmoothIndEquivSmoothIndOfMulCompact`, `Representation.smoothIndFrobeniusEquiv`: smoothness, cocompact equality, and Right Frobenius Reciprocity.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Mackey 1951](https://doi.org/10.2307/2372309), *On Induced Representations of Groups*


### Transitivity and Smooth Contragredient Duality of Open Compact Induction

`PaperLib.RepresentationTheory.SmoothAdmissible.CompactInduction.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/CompactInduction/Duality.lean) · 15 public theorems · 8 definitions · 573 lines

This module establishes transitivity of compact smooth induction along nested open subgroups, constructs the canonical smooth contragredient duality isomorphism between smooth induction of a smooth dual and the smooth dual of compact smooth induction, and exhibits a nontrivial example separating compact smooth induction from full smooth induction.

**Main declarations**

- `Representation.resSubgroupOf`, `Representation.IsSmooth.resSubgroupOf`: restriction of a representation along `V₀.toSubgroup.subgroupOf U.toSubgroup` and preservation of smoothness.
- `Representation.compactSmoothIndTransEquiv`: transitivity isomorphism `c-Ind_U^G (c-Ind_{V₀}^U (τ)) ≃ c-Ind_{V₀}^G (τ)` for nested open subgroups `V₀ ≤ U ≤ G`.
- `Representation.smoothIndDualPairingLinear`, `Representation.smoothIndDualToCompactSmoothIndDual`, `Representation.smoothIndDualEquivCompactSmoothIndDual`: right-coset duality pairing and canonical smooth contragredient isomorphism `Ind_U^G(σ̃) ≃ (c-Ind_U^G(σ))˜`.
- `Representation.exists_nontrivial_compactSmoothInd_ne_smoothInd`: nontrivial example separating `compactSmoothIndSubmodule` from `smoothIndSubmodule` on `Multiplicative ℤ`.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Open-Subgroup Compact Induction and Left Frobenius Reciprocity

`PaperLib.RepresentationTheory.SmoothAdmissible.CompactInduction.OpenSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/CompactInduction/OpenSubgroup.lean) · 13 public theorems · 5 definitions · 438 lines

This module develops the open-subgroup structure of compact smooth induction and establishes Left Frobenius Reciprocity.

**Main declarations**

- `Representation.mem_compactSmoothIndSubmodule_open_iff_exists_finset`, `Representation.finite_image_rightCoset_support`, `Representation.mem_compactSmoothIndSubmodule_open_iff`: right-coset support characterizations of `compactSmoothIndSubmodule U.toSubgroup σ` for an open subgroup `U` and smooth `σ`.
- `Representation.compactSmoothIndSingle`, `Representation.compactSmoothIndSingle_injective`: extension by zero outside `U` and its injectivity.
- `Representation.finite_support_section_compactSmoothInd`, `Representation.compactSmoothInd_eq_finsum_section`: finite right-coset section decomposition of `compactSmoothInd U.toSubgroup σ`.
- `Representation.compactSmoothIndFrobeniusEquiv`: Left Frobenius Reciprocity for compact smooth induction from an open subgroup.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Discrete Action Continuity, Character Twists, and Compact Smooth Semisimplicity

`PaperLib.RepresentationTheory.SmoothAdmissible.DiscreteBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/DiscreteBridge.lean) · 60 public theorems · 15 definitions · 1,036 lines

This module develops the discrete topological dictionary for smooth representations of topological groups, permanence of smoothness and admissibility under binary products, external direct sums, and open-kernel character twists, and smooth semisimplicity on compact topological groups together with the irreducible-multiplicity criterion for admissibility.

**Main declarations**

- `Representation.isSmooth_iff_continuous_action`, `Representation.toContRepresentation`, `Representation.contIntertwiningMapLinearEquiv`, `Representation.isSmoothDiscrete_ofDiscreteModule_iff`: discrete action continuity and `TauCeti.IsSmoothDiscrete` dictionary.
- `Rep.Smooth`, `Rep.smoothEquivDiscreteRep`, `Rep.smoothEquivSmoothDiscreteTopRep`: categorical equivalences with `TauCeti.DiscreteRep` and `TauCeti.SmoothDiscreteTopRep`.
- `Representation.smoothSubmodule_prod`, `Representation.isSmooth_prod_iff`, `Representation.prodInvariantsEquiv`, `Representation.isAdmissible_prod_iff`, `Representation.isSmooth_directSum_iff`: products and external direct sums.
- `Representation.smoothSubmodule_charTwist_of_isOpen_ker`, `Representation.isSmooth_charTwist_iff_of_isOpen_ker`, `Representation.charTwist_dual`, `Representation.smoothSubmodule_dual_charTwist`, `Representation.smoothDualCharTwistEquiv`, `Representation.isAdmissible_charTwist_iff_of_isOpen_ker`: open-kernel character twists.
- `Representation.orbitSubrep`, `Representation.IsSmooth.exists_open_normal_fixing_span_orbit`, `Representation.IsSmooth.fg_span_orbit`, `Representation.IsSmooth.finiteDimensional_of_isIrreducible`, `Representation.IsSmooth.exists_open_normal_le_ker_of_isIrreducible`: compact cyclic and irreducible smooth representations.
- `Representation.IsSmooth.isSemisimpleRepresentation`, `Representation.IsSmooth.exists_isCompl_subrepresentation`: compact smooth semisimplicity.
- `Representation.trivialIntertwiningMapEquivInvariants`, `Representation.IsAdmissible.finiteDimensional_intertwiningMap_of_isIrreducible`, `Representation.isAdmissible_iff_forall_finiteDimensional_intertwiningMap`: multiplicity criterion for admissibility.
- `Representation.exists_nontrivial_infinite_compact_semisimple`: domain-authentic `[Nontrivial]` infinite-dimensional smooth semisimple witness on the compact Cantor group over `ℚ`.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Projective Generators and Enough Projectives in `Rep.Smooth`

`PaperLib.RepresentationTheory.SmoothAdmissible.FrobeniusExt.Projectives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/FrobeniusExt/Projectives.lean) · 24 public theorems · 12 definitions · 1,117 lines

This module proves exactness of `U`-invariants `M ↦ M^U` on smooth representations for compact open subgroups `U` of `R`-invertible pro-order, constructs arbitrary small coproducts (`directSumCofan`) and normalized left-averaging idempotents on `c-Ind_⊥^H (trivial A ⊥ V)`, establishes projectivity of `c-Ind_U^H (trivial A U V)` and `rightRegularCcObj A H` (`C_c^∞(H, A)`) when `H` is first-countable and nonarchimedean, and deduces `EnoughProjectives` and `HasExt` for `Rep.Smooth.{u, v, max u v w} A H`.

**Main declarations**

- `Representation.surjective_invariants_of_surjective_of_isProOrderInvertible`: taking `U`-invariants preserves surjections of smooth `A`-linear representations when `U.IsProOrderInvertible R`.
- `Rep.Smooth.epi_iff_surjective`, `Rep.Smooth.mono_iff_injective`: epimorphisms and monomorphisms in `Rep.Smooth A G` coincide with surjective and injective intertwining maps.
- `Rep.Smooth.compactSmoothIndOpenTrivialObj`, `Rep.Smooth.trivialIntertwiningEquivInvariants`, `Rep.Smooth.projective_compactSmoothInd_openSubgroup_trivial`, `Rep.Smooth.projective_compactSmoothInd_openSubgroup_trivial_self`: projectivity of `c-Ind_U^H (trivial A U V)` for pro-order-invertible open `U ≤ H` and projective `A`-modules `V`.
- `Representation.directSumLof`, `Rep.Smooth.directSumCofan`, `Rep.Smooth.directSumCofanIsColimit`, `Rep.Smooth.instIsClosedUnderCoproductsIsSmooth`, `Rep.Smooth.projective_directSumCofan_pt`: explicit arbitrary small coproducts in `Rep.Smooth A G` and preservation of projectivity.
- `Representation.exists_leftInvariant_openSubgroup_compactSmoothInd_bot`, `Representation.openTrivialToBot`, `Representation.leftAvgToOpenTrivial`, `Representation.leftAvgEnd`, `Representation.leftAvgEnd_eq_self_of_leftInv`, `Representation.leftAvgToOpenTrivial_comp_openTrivialToBot`, `Representation.leftAvgEnd_comp_of_le`: normalized left-averaging projections and idempotent absorption laws on `c-Ind_⊥^H (trivial A ⊥ V)`.
- `Rep.Smooth.compactSmoothIndBotTrivialObj`, `Rep.Smooth.rightRegularCcObj`, `Rep.Smooth.projective_compactSmoothIndBotTrivialObj`, `Rep.Smooth.projective_rightRegularCc`, `Rep.Smooth.exists_epi_directSum_compactSmoothIndBotTrivialObj`, `Rep.Smooth.enoughProjectives_repSmooth`, `Rep.Smooth.hasExt_repSmooth`: projectivity of `C_c^∞(H, A)`, projective generator presentation, `EnoughProjectives`, and `HasExt`.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Higher-Degree Closed-Subgroup Frobenius Reciprocity and Coinvariants

`PaperLib.RepresentationTheory.SmoothAdmissible.FrobeniusExt.Reciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/FrobeniusExt/Reciprocity.lean) · 21 public theorems · 22 definitions · 1,135 lines

This module packages compact smooth induction as an exact `A`-linear coproduct-preserving functor `Rep.Smooth.compactSmoothIndFunctor K` that preserves projective objects for closed subgroups `K ≤ H`, proves higher-degree closed-subgroup Frobenius reciprocity for `CategoryTheory.Abelian.Ext` in all degrees `k : ℕ` (both in general with the modular character `δ_H` and in the algebraically unimodular case `δ_H = 1`, natural in `τ` and `W` and compatible with degree-`0` `Abelian.Ext.mk₀`), derives the Yoneda coinvariant isomorphism `(c-Ind_K^H τ)_H ≃ₗ[A] (τ ⊗ δ_K⁻¹)_K`, and provides a domain-authentic `[Nontrivial]` witness on `Equiv.Perm (Fin 3)` over `ℚ`.

**Main declarations**

- Functoriality, exactness, and projectives: `Rep.Smooth.compactSmoothIndObj`, `Rep.Smooth.compactSmoothIndFunctor`, `Rep.Smooth.compactSmoothIndFunctor_map_shortExact`, `Rep.Smooth.preservesFiniteLimits_compactSmoothIndFunctor`, `Rep.Smooth.preservesFiniteColimits_compactSmoothIndFunctor`, `Rep.Smooth.compactSmoothIndFunctorDirectSumIso`, `Rep.Smooth.compactSmoothIndFunctorBotTrivialIso`, `Rep.Smooth.compactSmoothIndFunctorRightRegularCcIso`, `Rep.Smooth.preservesProjectiveObjects_compactSmoothIndFunctor`.
- Higher-degree Frobenius reciprocity: `Rep.Smooth.trivialCharTwistObj`, `Rep.Smooth.trivialCharTwistMap`, `Rep.Smooth.algModCharTwistObj`, `Rep.Smooth.algModCharTwistClosedObj`, `Rep.Smooth.algQuotIntegralHom`, `Rep.Smooth.compactSmoothIndClosedFrobeniusExtEquivMod`, `Rep.Smooth.compactSmoothIndClosedFrobeniusExtEquiv` (with `_mk₀`, `_precomp`, `_postcomp`).
- Coinvariants and witness: `Representation.coinvariantsLiftEquiv`, `Representation.charTwistIntertwiningEquiv`, `Representation.compactSmoothIndCoinvariantsEquivMod`, `Representation.compactSmoothIndCoinvariantsEquiv`, `permFin3_frobeniusExt_witness_rat`.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Left-Coset Permutation Representations and Double-Coset Hecke Actions

`PaperLib.RepresentationTheory.SmoothAdmissible.HeckeAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/HeckeAlgebra/Basic.lean) · 37 public theorems · 12 definitions · 746 lines

For a topological group `G` and a compact open subgroup `K ≤ G`, `G` commensurates `K` (`OpenSubgroup.isHeckeTriple_top`), equipping `𝕋 (⊤ : Submonoid G) K.toSubgroup k` with a unital associative convolution `k`-algebra structure (`HeckeCosetModule.instAlgebraHeckeRing`) acting faithfully on the right of `LeftCosetModule (⊤ : Submonoid G) K.toSubgroup k`.

**Main declarations**

- `HeckeCoset.instMulActionTopBot`, `HeckeCoset.smul_one_topBot_eq_one_of_mem`, `LeftCosetModule.rightActionLinearMap`, `Representation.leftCosetRep`, `Representation.op_smul_leftCosetRep`, `Representation.leftCosetRightHecke`, `Representation.isSmooth_leftCosetRep`, `Representation.span_asModule_single_one_leftCosetRep`, `Representation.eq_top_of_single_one_mem_subrepresentation`.
- `Representation.leftCosetHomEquiv`, `Representation.leftCosetSingleOneInvariant`, `Representation.IntertwiningMap.instModuleHeckeRing`, `Representation.instModuleHeckeInvariants`, `Representation.leftCosetHomHeckeLinearEquiv`, `Representation.coe_hecke_single_smul_invariants`, `Representation.coe_hecke_single_smul_invariants_decomp`, `Representation.IntertwiningMap.invariantsHeckeLinearMap`, `Representation.Equiv.invariantsHeckeLinearEquiv`, `Representation.heckeOpAlgEquivEnd`, `Representation.heckeEquivLeftCosetInvariants`.

**Sources**: [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Compact-Open Averaging Bridge and the Spherical Hecke Equivalence

`PaperLib.RepresentationTheory.SmoothAdmissible.HeckeAlgebra.SphericalEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/HeckeAlgebra/SphericalEquivalence.lean) · 10 public theorems · 4 definitions · 677 lines

Over a field `k` of characteristic zero and a compact open subgroup `K ≤ G`, this module proves the averaging bridge `[K g K] • v = d_K(g) • smoothAverage (ρ g v)` and deduces the Bernstein--Green spherical Hecke equivalence: simplicity of `V^K` as a left `𝕋 (⊤ : Submonoid G) K.toSubgroup k`- module, the isomorphism equivalence `V₁ ≃_G V₂ ↔ V₁^K ≃_{ℋ} V₂^K`, essential surjectivity onto quotients by maximal left ideals and arbitrary simple left Hecke modules (unique up to `G`-equivalence), and commutative Hecke multiplicity one (`finrank k V^K ≤ 1`) over algebraically closed fields when the Hecke algebra is commutative and of finite type.

**Main declarations**

- `Representation.coe_hecke_single_smul_eq_card_smul_smoothAverage`, `Representation.smoothAverage_apply_eq_inv_card_smul_hecke_single`: compact-open averaging bridge identifying double-coset Hecke operators with scaled `K`-averages.
- `Representation.isSimpleModule_hecke_invariants`, `Representation.nonempty_equiv_iff_nonempty_invariants_heckeLinearEquiv`, `Representation.equiv_of_invariants_heckeLinearEquiv`, `Representation.exists_maximal_subrepresentation_invariants_quotient`, `Representation.exists_smooth_irreducible_invariants_heckeLinearEquiv`: Bernstein--Green spherical Hecke equivalence between smooth irreducible representations with nonzero `K`-invariants and simple left Hecke modules.
- `Representation.finrank_invariants_eq_one_iff_nontrivial_of_hecke_mul_comm`, `Representation.finrank_invariants_le_one_of_hecke_mul_comm`: commutative Hecke multiplicity one over algebraically closed fields of characteristic zero.
- `Representation.exists_nontrivial_spherical_hecke_witness`: domain-authentic `[Nontrivial]` witness on `ℤˣ` over `ℚ`.

**Sources**: [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Shalika 1974](https://doi.org/10.2307/1971071), *The Multiplicity One Theorem for GL_n*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Symmetric Spaces, Involution Quotient Lattices, and Unramified Tori

`PaperLib.RepresentationTheory.SmoothAdmissible.InvolutionLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/InvolutionLattice.lean) · 73 public theorems · 17 definitions · 1,022 lines

Reusable algebraic infrastructure for involutions on groups, modules, free abelian lattices, and coordinate rings `R[Λ]` (`AddMonoidAlgebra R Λ`) of split tori:

1. **Symmetric spaces and twisted involutions (`MulAut`, `LinearEquiv`)**: `MulAut.symSpace`, `MulAut.twistedConj`, `MulAut.symPoint`, `MulAut.twistedInvolution`, fixed-subgroup conjugation, fiber independence of `S ⊓ H.map (MulAut.conj u)`, stability of symmetric pairs under conjugation and restriction, and `ker (id + τ) ⊓ (U ⊔ τ U) = (id - τ) U` when `IsUnit (2 : k)`.
2. **Involution quotient lattices (`AddEquiv`)**: `2`-torsion of `AddEquiv.involutionCoinv τ` and `AddEquiv.antiInvolutionCoinv τ`, the torsion-free quotient `AddEquiv.antiInvolutionLattice τ`, freeness/finiteness, anti-equivariance, vanishing on fixed points, and functoriality.
3. **Coordinate rings `R[Λ]` (`AddMonoidAlgebra`)**: Noetherianity and integrality for finitely generated free `ℤ`-modules `Λ`, `AddMonoidAlgebra.universalAddChar`, `AddMonoidAlgebra.evalAddCharHom`, `AddMonoidAlgebra.addCharEquivAlgHom`, separator nonvanishing, subtorus twisting `AddMonoidAlgebra.twistAlgEquiv`, the subtorus-stable ideal weight-component theorem, and injectivity of torus isogenies on coordinate rings and fraction fields.
4. **Nontrivial witnesses**: concrete witnesses on `ℤ × ℤ` with the coordinate-swap involution.

**Main declarations**

- `MulAut.symSpace`, `MulAut.twistedConj`, `MulAut.symPoint`, `MulAut.twistedInvolution`, `MulAut.twistedInvolution_involutive`, `MulAut.twistedInvolution_symPoint`, `MulAut.twistedInvolution_symPoint_mul`, `MulAut.fixedSubgroup_twistedInvolution_symPoint`, `MulAut.conj_subgroup_eq_of_symPoint_eq`, `MulAut.inf_conj_subgroup_eq_of_symPoint_eq`, `MulAut.conj_le_fixedSubgroup_twistedInvolution_symPoint`, `MulAut.inf_conj_le_inf_fixedSubgroup_twistedInvolution_symPoint`, `LinearEquiv.ker_id_add_inf_sup_map`.
- `AddEquiv.involutionCoinv`, `AddEquiv.antiInvolutionCoinv`, `AddEquiv.two_smul_eq_zero_of_mem_torsion_involutionCoinv`, `AddEquiv.two_smul_eq_zero_of_mem_torsion_antiInvolutionCoinv`, `AddEquiv.antiInvolutionLattice`, `AddEquiv.antiInvolutionLatticeMk`, `AddEquiv.antiInvolutionLattice_isTorsionFree`, `AddEquiv.antiInvolutionLattice_free`, `AddEquiv.antiInvolutionLattice_finite`, `AddEquiv.antiInvolutionLatticeMk_involution`, `AddEquiv.antiInvolutionLatticeMk_of_fixed`, `AddEquiv.antiInvolutionLatticeCongr`.
- `AddMonoidAlgebra.uniqueSums_of_moduleFree_int`, `AddMonoidAlgebra.isDomain_of_moduleFree_int`, `AddMonoidAlgebra.isNoetherianRing_of_moduleFree_finite_int`, `AddMonoidAlgebra.universalAddChar`, `AddMonoidAlgebra.evalAddCharHom`, `AddMonoidAlgebra.addCharEquivAlgHom`, `AddMonoidAlgebra.single_zero_sub_single_ne_zero`, `AddMonoidAlgebra.single_sub_single_zero_ne_zero`, `AddMonoidAlgebra.map_single_zero_sub_single_ne_zero`, `AddMonoidAlgebra.mapRingHom_single_zero_sub_single_ne_zero`, `AddMonoidAlgebra.charTwistAlgEquiv`, `AddMonoidAlgebra.twistAlgEquiv`, `AddMonoidAlgebra.forall_twistAlgEquiv_eq_self_iff`, `AddMonoidAlgebra.exists_mem_ideal_support_subset_of_twistAlgEquiv_stable`, `AddMonoidAlgebra.exists_mem_ideal_support_subset_of_twistAlgEquiv_stable_of_finite`, `AddMonoidAlgebra.mapDomainAlgHom_injective`, `AddMonoidAlgebra.mapDomainFractionRingAlgHom`, `AddMonoidAlgebra.mapDomainFractionRingAlgHom_injective`.
- `AddEquiv.nontrivial_antiInvolutionLattice_prodComm_int`, `AddEquiv.antiInvolutionLatticeMk_prodComm_int_diag`, `AddMonoidAlgebra.single_zero_sub_single_prodComm_int_ne_zero`, `MulAut.exists_mem_and_not_mem_symSpace_prodComm`.

**Sources**: [Shalika 1974](https://doi.org/10.2307/1971071), *The Multiplicity One Theorem for GL_n*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Smooth Contragredient Functoriality, Annihilator Duality, and Matrix Coefficients

`PaperLib.RepresentationTheory.SmoothAdmissible.MatrixCoefficient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/MatrixCoefficient.lean) · 58 public theorems · 11 definitions · 955 lines

This module develops contravariant functoriality and exactness of the smooth contragredient functor, universal separation by smooth functionals and injectivity of canonical bidual evaluation, the order-reversing smooth annihilator lattice isomorphism on admissible representations, and smooth matrix coefficients together with their bi-invariance, local constancy, translation laws, contragredient inversion, and faithful realizations of irreducible representations.

**Main declarations**

- `Representation.IntertwiningMap.smoothDualMap`, `Representation.Equiv.smoothDualEquiv`: contravariant action of the smooth contragredient on intertwining maps and representation equivalences.
- `Subrepresentation.smoothAnnihilator`, `Subrepresentation.smoothPreannihilator`: smooth annihilator and preannihilator subrepresentations in `ρ.smoothDual` and `ρ`.
- `Representation.IntertwiningMap.smoothDualMap_injective_of_surjective`, `Representation.IntertwiningMap.smoothDualMap_surjective_of_injective`, `Representation.IntertwiningMap.smoothDualMap_exact_of_exact`: contravariant exactness of the smooth contragredient functor.
- `Representation.IsSmooth.exists_smoothDual_apply_ne_zero`, `Representation.IsSmooth.injective_smoothEval`, `Representation.isAdmissible_iff_surjective_smoothEval`: separation of nonzero smooth vectors by smooth functionals, universal injectivity of bidual evaluation, and characterization of admissibility via surjectivity of `smoothEval`.
- `Representation.IsSmooth.smoothPreannihilator_smoothAnnihilator`, `Representation.IsAdmissible.smoothAnnihilator_smoothPreannihilator`, `Representation.smoothAnnihilatorOrderIso`, `Representation.IsAdmissible.isIrreducible_smoothDual_iff`: order-reversing smooth annihilator lattice isomorphism for admissible representations and irreducibility invariance under smooth contragredients.
- `Representation.smoothMatrixCoeff`, `Representation.smoothMatrixCoeffBilin`, `Representation.smoothMatrixCoeff_mul_mul_of_mem_invariants`, `Representation.IsSmooth.isLocallyConstant_smoothMatrixCoeff`, `Representation.IsSmooth.continuous_smoothMatrixCoeff`: smooth matrix coefficients, their bundled bilinearity, double-coset bi-invariance, local constancy, and continuity.
- `Representation.smoothMatrixCoeff_ρ_left`, `Representation.smoothMatrixCoeff_smoothDual_right`, `Representation.smoothMatrixCoeff_inv`, `Representation.smoothMatrixCoeff_intertwiningMap`: left/right translation identities, contragredient inversion, and functoriality of smooth matrix coefficients.
- `Representation.rightRegularFun`, `Representation.smoothMatrixCoeffIntertwiningMap`, `Representation.IsIrreducible.injective_smoothMatrixCoeff_of_ne_zero`, `Representation.IsIrreducible.exists_injective_smoothMatrixCoeff`: right-translation representation on `G → k` and faithful matrix-coefficient embeddings of irreducible representations.
- `Representation.exists_nontrivial_injective_smoothMatrixCoeff_cantor`, `Representation.exists_nontrivial_not_surjective_smoothEval`: domain-authentic `[Nontrivial]` witnesses for faithful locally constant matrix-coefficient embeddings on the compact nonarchimedean Cantor group and universal injectivity without surjectivity of `smoothEval`.

**Sources**: [Casselman & Miličić 1982](https://doi.org/10.1215/s0012-7094-82-04943-2), *Asymptotic behavior of matrix coefficients of admissible representations*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Double-Coset Orbit Filtrations, Support Exact Sequences, and Krull Specialization

`PaperLib.RepresentationTheory.SmoothAdmissible.OrbitFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/OrbitFiltration.lean) · 42 public theorems · 11 definitions · 1,461 lines

Reusable topological and representation-theoretic infrastructure for analyzing smoothly induced representations via double-coset filtrations:

1. **Finite-index double-coset topology**: openness, closedness, and finiteness equivalences for `P g H` vs. `P g K` (`H ≤ K` normal of finite index), plus the double-coset frontier condition.
2. **Finite locally closed stratifications**: open-prefix and adapted open-prefix orderings placing `(closure (O i₀))ᶜ`, `O i₀`, and `closure (O i₀) \ O i₀` consecutively.
3. **Support filtrations and orbit restriction**: `supportSubrep`, `orbitRestriction` into `compactSmoothInd`, kernel identification, nonarchimedean surjectivity, and the coborder compact-support equivalence.
4. **Semidirect stabilizers and coinvariant reduction**: modular subgroup identities, `semidirectProj`, `coinvariantsQuotRep`, and `coinvariantsInflHomEquiv`.
5. **Krull intersection specialization**: nonzero specialized `R`-linear `G`-equivariant form on `V ⧸ (ker ev • ⊤)` over a Noetherian integral domain `A`, plus `[Nontrivial]` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`isOpen_doubleCoset_iff_of_finiteIndex`, `isClosed_doubleCoset_iff_of_finiteIndex`, `finite_doubleCosets_iff_of_finiteIndex`, `subset_closure_doubleCoset_of_inter_nonempty`, `exists_adapted_open_prefix_ordering`, `exists_open_prefix_ordering`, `supportSubrep`, `supportSubrep_def`, `mem_supportSubrep_iff`, `supportSubrep_mono`, `supportSubrep_empty`, `supportSubrep_univ`, `orbitStabSubgroup`, `orbitStabSubgroup_def`, `mem_orbitStabSubgroup_iff`, `orbitStabConjHom`, `coe_orbitStabConjHom_apply`, `orbitConjRep`, `orbitConjRep_def`, `orbitConjRep_apply`, `orbitQuotientMap`, `orbitQuotientMap_mk`, `orbitQuotientMap_injective`, `range_orbitQuotientMap`, `orbitQuotientMap_continuous`, `orbitRestriction`, `orbitRestriction_def`, `coe_orbitRestriction_apply`, `mem_ker_orbitRestriction_iff`, `coborder_doubleCoset_right_invariant`, `mem_supportSubrep_coborder_iff_compactSupport`, `orbitRestriction_surjective`, `semidirect_inf_eq`, `semidirect_inf_disjoint`, `le_of_mul_eq_of_proj_le`, `inf_eq_of_semidirect_le`, `semidirectProj`, `semidirectProj_mul`, `semidirectProj_surjective`, `ker_semidirectProj` …

**Sources**: [Mackey 1951](https://doi.org/10.2307/2372309), *On Induced Representations of Groups*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


### Smooth Schur's Lemmas, Central Characters, and External Tensor Products

`PaperLib.RepresentationTheory.SmoothAdmissible.Schur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SmoothAdmissible/Schur.lean) · 49 public theorems · 6 definitions · 1,092 lines

This module develops admissible Schur's lemma, Dixmier's cardinal Schur lemma, Jacquet's second-countable smooth Schur lemma, scalar-commutant central characters, and external tensor products of smooth, admissible, and irreducible representations.

**Main declarations**

- `Representation.exists_compact_openSubgroup_nontrivial_invariants`, `Representation.IsIrreducible.algebraMap_intertwiningMap_bijective_of_invariants`, `Representation.IsIrreducible.algebraMap_intertwiningMap_bijective_of_isAdmissible`, `Representation.IsIrreducible.isOfRealType_of_isAdmissible`: admissible Schur's lemma.
- `OpenSubgroup.countable_quotient`, `Representation.IsSmooth.rank_le_aleph0_of_span_orbit_eq_top`, `Representation.IsIrreducible.rank_le_aleph0_of_isSmooth`: second-countable coset countability and countable-rank bounds.
- `DivisionRing.bijective_algebraMap_of_lift_rank_lt_card`, `Representation.IsIrreducible.algebraMap_intertwiningMap_bijective_of_lift_rank_lt`, `Representation.IsIrreducible.algebraMap_intertwiningMap_bijective_of_uncountable`, `Representation.IsIrreducible.isOfRealType_of_uncountable`: Dixmier and Jacquet Schur lemmas.
- `Representation.centerIntertwiningMap`, `Representation.centralChar`, `Representation.IsOfRealType.centralChar`, `Representation.centralChar_charTwist_apply`, `Representation.IsSmooth.isOpen_ker_centralChar`, `Representation.smoothDual_center_apply`, `Representation.centralChar_smoothDual`: central characters and contragredient inversion.
- `Representation.IsSmooth.externalTensor`, `Representation.IsSmooth.tprod`, `Representation.externalTensorOpenInvariantsEquiv`, `Representation.IsAdmissible.externalTensor`, `Representation.IsIrreducible.externalTensor`, `Representation.IsIrreducible.externalTensor_of_isAdmissible`: external tensor products.
- `Representation.exists_nontrivial_centralChar_ne_one`, `Representation.exists_nontrivial_centralChar_eq_one`: `[Nontrivial]` witnesses over `ℚ`.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*


