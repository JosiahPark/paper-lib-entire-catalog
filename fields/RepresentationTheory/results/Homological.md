# Homological

Area `PaperLib.RepresentationTheory.Homological` of DeepMind's PaperLib: 9 modules, 216 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CupProduct/Basic` | 22 | Alexander--Whitney Cochain and Cohomology Cup Products |
| `CupProduct/Properties` | 20 | Algebraic, Functorial, Graded-Commutative, and Projection Properties of the Cup Product |
| `CupProduct/Ring` | 14 | Graded Cohomology Ring and Nontrivial Cup-Square Witnesses |
| `Mackey` | 46 | Mackey Double-Coset Formulas and the Cartan–Eilenberg Stable Elements Theorem |
| `PeriodicCohomology` | 16 | Periodic Cohomology of Finite Groups and Period-Two Cyclicity |
| `RelativeProjectivity/Basic` | 15 | Relative Trace Factorization and Homology of Relatively Projective Representations |
| `RelativeProjectivity/CohomologicalDimension` | 26 | Discrete Cohomological Dimension of Groups |
| `RelativeProjectivity/InfiniteCyclic` | 14 | Infinite Cyclic Resolution and Cohomological Dimension One |
| `UniversalCoefficient` | 43 | Kronecker Evaluation, Cartan–Eilenberg Duality, and Universal Coefficients |

### Alexander--Whitney Cochain and Cohomology Cup Products

`PaperLib.RepresentationTheory.Homological.CupProduct.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/CupProduct/Basic.lean) · 22 public theorems · 9 definitions · 489 lines

Flags: 1 formalization caveat

This module constructs prefix tuple products `prefixProd`, the inhomogeneous Alexander--Whitney cup products `cochainCup` and `cochainCupWith` on group cochains, proves their graded Leibniz coboundary law, and descends them via cocycles (`cocyclesCup`) to the `k`-bilinear cohomology cup products `cup` and `cupWith`.

**Main declarations**

- `groupCohomology.prefixProd`: prefix product `g 0 * ⋯ * g (p - 1)` of a tuple `Fin r → M₀`.
- `groupCohomology.cochainCup`, `groupCohomology.cochainCupWith`: `k`-bilinear cochain cup products.
- `groupCohomology.d_cochainCup`, `groupCohomology.d_cochainCupWith`: graded Leibniz coboundary laws on inhomogeneous cochains.
- `groupCohomology.cocyclesCup`: `k`-bilinear cup product on inhomogeneous cocycles.
- `groupCohomology.cup`, `groupCohomology.cupWith`: `k`-bilinear cohomology cup products.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Mac Lane 1963](https://doi.org/10.1007/978-3-642-62029-4), *Homology*; [Ádem & Milgram 1994](https://doi.org/10.1007/978-3-662-06282-1), *Cohomology of Finite Groups*


### Algebraic, Functorial, Graded-Commutative, and Projection Properties of the Cup Product

`PaperLib.RepresentationTheory.Homological.CupProduct.Properties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/CupProduct/Properties.lean) · 20 public theorems · 0 definitions · 572 lines

This module proves associativity, unitality, compatible-pair naturality, subgroup restriction compatibility, degree-zero invariant formulas, connecting homomorphism compatibility for split short exact sequences, Koszul graded commutativity via upward dimension shifting, and finite-index corestriction projection formulas for the Alexander--Whitney cup product.

**Main declarations**

- `groupCohomology.cochainCup_assoc`, `groupCohomology.cochainCup_one_left`, `groupCohomology.cochainCup_one_right`, `groupCohomology.cochainsMap_cochainCup`: cochain-level associativity, unitality, and compatible-pair naturality.
- `groupCohomology.cup_assoc`, `groupCohomology.cup_one_left`, `groupCohomology.cup_one_right`, `groupCohomology.map_cup`, `groupCohomology.cup_map_left`, `groupCohomology.cup_map_right`, `groupCohomology.res_cup`: cohomology associativity, unitality, and functoriality.
- `groupCohomology.cup_zero_left`, `groupCohomology.cup_zero_right`: degree-zero invariant formulas.
- `groupCohomology.cup_δ_of_rightInverse`, `groupCohomology.cup_δ_of_leftInverse`, `groupCohomology.δ_cup_of_rightInverse`, `groupCohomology.δ_cup_of_leftInverse`: connecting homomorphism formulas.
- `groupCohomology.cup_gradedComm`: Koszul graded commutativity up to `(β_ M N).hom`.
- `groupCohomology.corestriction_cup_res`, `groupCohomology.corestriction_res_cup`: finite-index cohomological projection formulas.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*; [Ádem & Milgram 1994](https://doi.org/10.1007/978-3-662-06282-1), *Cohomology of Finite Groups*


### Graded Cohomology Ring and Nontrivial Cup-Square Witnesses

`PaperLib.RepresentationTheory.Homological.CupProduct.Ring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/CupProduct/Ring.lean) · 14 public theorems · 3 definitions · 436 lines

This module specializes the Alexander--Whitney cup product to trivial `k`-coefficients (`trivialCup`), equips `CohomologyRing k G = ⨁ n : ℕ, H^n(G, k)` with its graded-commutative `k`-algebra structure, constructs contravariant pullback `k`-algebra homomorphisms `cohomologyRingMap`, and establishes separation witnesses on `C₂ = Multiplicative (ZMod 2)` versus `PUnit`.

**Main declarations**

- `groupCohomology.trivialCup`: `k`-bilinear cup product on trivial `k`-coefficients.
- `groupCohomology.instGOneGroupCohomologyTrivial`, `groupCohomology.instGMulGroupCohomologyTrivial`, `groupCohomology.instGRingGroupCohomologyTrivial`, `groupCohomology.instGAlgebraGroupCohomologyTrivial`: externally graded ring and `k`-algebra instances on `n ↦ H^n(G, k)`.
- `groupCohomology.CohomologyRing`: the graded cohomology ring `⨁ n : ℕ, H^n(G, k)`.
- `groupCohomology.of_mul_of_gradedComm`: Koszul graded commutativity of homogeneous products.
- `groupCohomology.cohomologyRingMap`: contravariant `k`-algebra homomorphism along `φ : G' →* G`.
- `groupCohomology.exists_trivialCup_self_ne_zero_zmod_two`, `groupCohomology.subsingleton_groupCohomology_punit_succ`: mod-`2` cup-square non-vanishing on `C₂` versus positive-degree vanishing on `PUnit`.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Ádem & Milgram 1994](https://doi.org/10.1007/978-3-662-06282-1), *Cohomology of Finite Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Mackey Double-Coset Formulas and the Cartan–Eilenberg Stable Elements Theorem

`PaperLib.RepresentationTheory.Homological.Mackey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/Mackey.lean) · 46 public theorems · 19 definitions · 969 lines

Mackey double-coset decomposition formulas for ordinary group cohomology (`groupCohomology`) and group homology (`groupHomology`), $G$-stable subgroup cohomology elements, and the Cartan–Eilenberg stable elements theorem over any commutative ring `k` and group `G`.

**Main declarations**

- `Rep.mackeyConjIso`, `groupCohomology.mackeyConjRes`, `groupCohomology.mackeySummandMap`, `groupHomology.mackeyConjCores`, `groupHomology.mackeySummandMap`, `groupHomology.innerConjToResHom`.
- `groupCohomology.mackeySummandMap_eq_of_mk_eq`, `groupHomology.mackeySummandMap_eq_of_mk_eq`, `groupCohomology.corestriction_comp_res_eq_sum_mackeySummandMap`, `groupCohomology.corestriction_comp_res_eq_sum_mackeySummandMap_out`, `groupHomology.res_comp_transfer_eq_sum_mackeySummandMap`, `groupHomology.res_comp_transfer_eq_sum_mackeySummandMap_out`.
- `groupCohomology.IsStableElement`, `groupCohomology.stableSubmodule`, `groupCohomology.isStableElement_res`, `groupCohomology.resToStable`, `groupCohomology.res_corestriction_of_isStableElement`, `groupCohomology.cartanEilenbergPPrimaryEquiv`, `groupCohomology.sylowPPrimaryEquivStable`, `groupCohomology.equivStableOfIsUnitIndex`, `groupCohomology.stableSubmodule_eq_conjInvariants_of_normal`, `groupCohomology.sylowNormalPPrimaryEquivConjInvariants`, `groupCohomology.DihedralThree.stableSubmodule_normal_zmodThree_eq_bot`, `groupCohomology.DihedralThree.exists_ne_zero_not_isStableElement_zmodThree`, `groupCohomology.DihedralThree.stableSubmodule_reflSubgroup_zmodTwo_eq_top`, `groupCohomology.DihedralThree.exists_ne_zero_isStableElement_reflSubgroup_zmodTwo`.

**Sources**: [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*; [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Ádem & Milgram 1994](https://doi.org/10.1007/978-3-662-06282-1), *Cohomology of Finite Groups*; [Mackey 1953](https://doi.org/10.2307/1969786), *Induced Representations of Locally Compact Groups II. The Frobenius Reciprocity Theorem*


### Periodic Cohomology of Finite Groups and Period-Two Cyclicity

`PaperLib.RepresentationTheory.Homological.PeriodicCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/PeriodicCohomology.lean) · 16 public theorems · 14 definitions · 537 lines

This module formalizes cohomological periodicity for finite groups (`Rep.HasPeriodicTrivialTateCohomology`, `Rep.HasPeriodicProjectiveResolution`, and `Rep.HasCyclicTateCohomologyAt`), establishes dimension shifting along finite projective chains `0 → A → P_{n-1} → ⋯ → P_0 → B → 0` over `ℤ[G]`, proves the implication chain from a periodic projective resolution of length `n` to `n`-periodic Tate cohomology and cyclic degree-`n` and degree-`(-n)` cohomology `ℤ / |G|`, and proves the period-two cyclicity theorem: every finite group of cohomological period `2` is cyclic. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Rep.ProjectiveChain`, `Rep.ProjectiveChain.ofTwoShortExact`, `Rep.ProjectiveChain.ofFourTermExact`, `Rep.PeriodicProjectiveSequence`: finite exact chains `0 → A → P_{n-1} → ⋯ → P_0 → B → 0` with `ℤ[G]`-projective middle terms and periodic projective sequences for a representation `A`.
- `Rep.ProjectiveChain.tateCohomologyIso`: iterated Tate connecting isomorphism `tateCohomology B k ≅ tateCohomology A (k + n)`.
- `Rep.HasPeriodicProjectiveResolution`, `Rep.HasPeriodicTrivialTateCohomology`, `Rep.HasCyclicTateCohomologyAt`: three characterizations `C₂(n)`, `C₁(n)`, and `C₃(n)` of cohomological period `n > 0`.

**Main results**

- `Rep.isZero_tateCohomology_of_projective`: Tate cohomology of a `ℤ[G]`-projective representation vanishes in every integer degree.
- `Rep.HasPeriodicProjectiveResolution.hasPeriodicTrivialTateCohomology`, `Rep.HasPeriodicTrivialTateCohomology.nonempty_linearEquiv_mul_add`, `Rep.HasPeriodicTrivialTateCohomology.hasCyclicTateCohomologyAt`, `Rep.HasPeriodicTrivialTateCohomology.nonempty_tateCohomology_neg_linearEquiv_zmod_card`, `Rep.HasPeriodicTrivialTateCohomology.nonempty_groupHomology_pred_linearEquiv_zmod_card`: periodicity transfer from projective chains to all integer shifts `a * n + k`, `Ĥ^n(G; ℤ)`, `Ĥ^{-n}(G; ℤ)`, and `H_{n-1}(G; ℤ) ≃ₗ[ℤ] ZMod (Nat.card G)` for `2 ≤ n`.
- `Rep.isCyclic_of_abelianization_addEquiv_zmod_card`, `Rep.isCyclic_of_hasPeriodicTrivialTateCohomology_two`, `Rep.isCyclic_of_hasPeriodicProjectiveResolution_two`, `Rep.isCyclic_of_hasCyclicTateCohomologyAt_two`: period-two cyclicity theorems for finite groups (`IsCyclic G`).

**Sources**: [Swan 1960](https://doi.org/10.2307/1970135), *Periodic Resolutions for Finite Groups*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*; [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Ádem & Milgram 1994](https://doi.org/10.1007/978-3-662-06282-1), *Cohomology of Finite Groups*


### Relative Trace Factorization and Homology of Relatively Projective Representations

`PaperLib.RepresentationTheory.Homological.RelativeProjectivity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/RelativeProjectivity/Basic.lean) · 15 public theorems · 0 definitions · 427 lines

This module develops the relative trace factorization across ordinary group cohomology, group homology, and Tate cohomology, together with the resulting splitting and acyclicity theorems for relatively projective representations in `Rep k G`.

**Main declarations**

- `groupCohomology.res_comp_map_comp_corestriction_eq_map_relTrace`, `groupHomology.transfer_comp_map_comp_cores_eq_map_relTrace`, `TauCeti.TateCohomology.res_comp_map_comp_cor_eq_map_relTrace`: relative trace factorization.
- `Rep.IsRelProjective.isSplitEpi_groupHomology_cores`, `Rep.IsRelProjective.isZero_groupHomology_of_res`, `Rep.IsRelProjective.isZero_groupHomology_succ_of_bot`, `Rep.IsRelProjective.isSplitMono_groupCohomology_res`, `Rep.IsRelProjective.isSplitEpi_groupCohomology_corestriction`, `Rep.IsRelProjective.isZero_groupCohomology_of_res`, `Rep.IsRelProjective.isSplitMono_groupHomology_transfer`, `Rep.IsRelProjective.isSplitMono_tateCohomology_res`, `Rep.IsRelProjective.isSplitEpi_tateCohomology_cor`, `Rep.IsRelProjective.isZero_groupCohomology_succ_of_bot`, `Rep.IsRelProjective.isZero_tateCohomology_res_of_bot`, `Rep.IsRelProjective.isZero_tateCohomology_of_bot`: homological splittings and acyclicity of relatively projective representations.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Higman 1954](https://doi.org/10.1215/s0012-7094-54-02137-7), *Modules with a group of operators*; [Higman 1955](https://doi.org/10.4153/cjm-1955-052-4), *Induced and Produced Modules*; [Chouinard 1976](https://doi.org/10.1016/0022-4049(76)90055-4), *Projectivity and relative projectivity over group rings*


### Discrete Cohomological Dimension of Groups

`PaperLib.RepresentationTheory.Homological.RelativeProjectivity.CohomologicalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/RelativeProjectivity/CohomologicalDimension.lean) · 26 public theorems · 2 definitions · 358 lines

This module defines the discrete `k`-cohomological dimension `Rep.cohomologicalDimension k G : ℕ∞` of a group `G` over a commutative ring `k` and establishes its fundamental structural properties and obstructions:

- **Definitions and dimension-shifting**: `Rep.HasCohomologicalDimensionLE` and `Rep.cohomologicalDimension`, upward dimension-shifting single-degree criterion (`Rep.hasCohomologicalDimensionLE_iff_isZero_succ`), and the three-way equivalence (`Rep.cohomologicalDimension_le_tfae`).
- **Functoriality and dimension zero**: isomorphism invariance (`Rep.cohomologicalDimension_congr`), subgroup monotonicity (`Rep.cohomologicalDimension_subgroup_le`), universal relative-projectivity and invertible-index equality (`Rep.cohomologicalDimension_subgroup_eq_of_isUnit_index`), and dimension-zero characterizations including Maschke's theorem (`Rep.cohomologicalDimension_eq_zero_of_isUnit_natCard`).
- **Torsion and modular obstructions**: infinite dimension for finite cyclic groups of non-unit order (`Rep.cohomologicalDimension_eq_top_of_isCyclic_of_not_isUnit_natCard`), the torsion obstruction over `ℤ` (`Rep.isMulTorsionFree_of_cohomologicalDimension_lt_top`), and modular prime-divisor infinite dimension (`Rep.cohomologicalDimension_eq_top_of_charP_of_dvd_natCard`).

**Main declarations**

- `Rep.HasCohomologicalDimensionLE`, `Rep.cohomologicalDimension`, `Rep.cohomologicalDimension_le_nat_iff`, `Rep.hasCohomologicalDimensionLE_iff_isZero_succ`, `Rep.cohomologicalDimension_le_tfae`, `Rep.cohomologicalDimension_congr`, `Rep.cohomologicalDimension_subgroup_le`, `Rep.cohomologicalDimension_subgroup_eq_of_forall_isRelProjective`, `Rep.cohomologicalDimension_subgroup_eq_of_isUnit_index`, `Rep.cohomologicalDimension_eq_zero_iff`, `Rep.cohomologicalDimension_of_subsingleton_group`, `Rep.cohomologicalDimension_of_subsingleton_ring`, `Rep.cohomologicalDimension_eq_zero_of_isUnit_natCard`: discrete cohomological dimension API.
- `Rep.cohomologicalDimension_eq_top_of_isCyclic_of_not_isUnit_natCard`, `Rep.eq_one_of_isOfFinOrder_of_cohomologicalDimension_lt_top`, `Rep.isMulTorsionFree_of_cohomologicalDimension_lt_top`, `Rep.cohomologicalDimension_int_eq_top_of_finite`, `Rep.cohomologicalDimension_eq_top_of_dvd_natCard_of_natCast_eq_zero`, `Rep.cohomologicalDimension_eq_top_of_charP_of_dvd_natCard`: torsion and modular obstructions.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*


### Infinite Cyclic Resolution and Cohomological Dimension One

`PaperLib.RepresentationTheory.Homological.RelativeProjectivity.InfiniteCyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/RelativeProjectivity/InfiniteCyclic.lean) · 14 public theorems · 8 definitions · 538 lines

This module constructs the canonical two-term free resolution of the trivial representation of `Multiplicative ℤ` over an arbitrary commutative ring `k`, computes its homology and cohomology in all positive degrees, and determines its discrete cohomological dimension, all proved under standard Lean axioms:

- **Two-term free resolution**: the generator-minus-identity differential `PaperLib.Rep.infiniteCyclicDiff`, short exact sequence `PaperLib.Rep.infiniteCyclicSES` (`PaperLib.Rep.infiniteCyclicSES_shortExact`), and length-one projective resolution `PaperLib.Rep.infiniteCyclicProjectiveResolution`.
- **Vanishing and degree-one computations**: vanishing in degrees `≥ 2` (`PaperLib.Rep.isZero_groupCohomology_infiniteCyclic_add_two`, `PaperLib.Rep.isZero_groupHomology_infiniteCyclic_add_two`), `H^1(Z, A) ≅ A_Z` (`PaperLib.Rep.groupCohomologyOneInfiniteCyclicIso`), and `H_1(Z, A) ≅ A^Z` (`PaperLib.Rep.groupHomologyOneInfiniteCyclicIso`).
- **Cohomological dimension one and separation**: `PaperLib.Rep.cohomologicalDimension_infiniteCyclic_eq_one` over nontrivial commutative rings `k`, together with nontrivial existence theorems separating `Rep.HasCohomologicalDimensionLE _ _ 0` from `Rep.HasCohomologicalDimensionLE _ _ 1`.

**Main definitions**

- `PaperLib.Rep.infiniteCyclicDiff`: the generator-minus-identity differential `γ - 1` on the left regular representation of `Multiplicative ℤ`.
- `PaperLib.Rep.infiniteCyclicSES`: the two-term short complex `k[Z] --(γ - 1)--> k[Z] --ε--> k` in `Rep k (Multiplicative ℤ)`.
- `PaperLib.Rep.infiniteCyclicProjectiveResolution`: the canonical length-one projective resolution of the trivial representation `Rep.trivial k (Multiplicative ℤ) k`.
- `PaperLib.Rep.groupCohomologyOneInfiniteCyclicIso`, `PaperLib.Rep.groupCohomologyOneInfiniteCyclicLinearEquiv`: canonical identification `H^1(Multiplicative ℤ, A) ≅ A_Z`.
- `PaperLib.Rep.groupHomologyOneInfiniteCyclicIso`, `PaperLib.Rep.groupHomologyOneInfiniteCyclicLinearEquiv`: canonical identification `H_1(Multiplicative ℤ, A) ≅ A^Z`.

**Main results**

- `PaperLib.Rep.infiniteCyclicDiff_injective`, `PaperLib.Rep.range_infiniteCyclicDiff_eq_ker_augmentation`, `PaperLib.Rep.infiniteCyclicSES_shortExact`: injectivity of `γ - 1`, image-kernel identification with the augmentation ideal, and short exactness of the two-term sequence.
- `PaperLib.Rep.isZero_groupCohomology_infiniteCyclic_add_two`, `PaperLib.Rep.isZero_groupHomology_infiniteCyclic_add_two`: vanishing of `H^{m+2}(Z, A)` and `H_{m+2}(Z, A)` for all representations `A`.
- `PaperLib.Rep.hasCohomologicalDimensionLE_one_infiniteCyclic`, `PaperLib.Rep.cohomologicalDimension_infiniteCyclic_le_one`, `PaperLib.Rep.not_isZero_groupCohomology_one_trivial_infiniteCyclic`, `PaperLib.Rep.cohomologicalDimension_infiniteCyclic_eq_one`: `cohomologicalDimension k Z = 1` for every nontrivial commutative ring `k`.
- `PaperLib.Rep.exists_nontrivial_hasCohomologicalDimensionLE_zero`, `PaperLib.Rep.exists_nontrivial_not_hasCohomologicalDimensionLE_zero`: nontrivial separation between cohomological dimension `0` and cohomological dimension `1`.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Mac Lane 1963](https://doi.org/10.1007/978-3-642-62029-4), *Homology*


### Kronecker Evaluation, Cartan–Eilenberg Duality, and Universal Coefficients

`PaperLib.RepresentationTheory.Homological.UniversalCoefficient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Homological/UniversalCoefficient.lean) · 43 public theorems · 25 definitions · 1,011 lines

Given a group `G`, a commutative ring `k`, `A : Rep k G`, and a `k`-module `N` with trivial `G`-action, tensor-hom adjunction identifies the cochain complex computing `Hⁿ(G, Homₖ(A, N))` with `Homₖ((A ⊗ₖ B_•(k, G))_G, N)`. This module constructs the equivariant Kronecker evaluation map, proves its functoriality, change-of-groups adjointness, and finite-index transfer–corestriction adjointness, establishes Cartan–Eilenberg duality for injective and divisible targets (including Pontryagin duality with `AddCircle (1 : ℚ)`), and constructs the split universal coefficient short exact sequence over principal ideal domains together with a degree-`2` sharpness witness on `C₂`.

**Main declarations**

- `Rep.ihomTrivialRingIso`, `Rep.resIhomTrivialIso`, `Rep.ihomIndCoindResIso`: internal-hom isomorphisms `Homₖ(k, N) ≅ N`, `Res_φ Homₖ(A, N) ≅ Homₖ(Res_φ A, N)`, and contragredient induction–coinduction duality `Homₖ(Ind_φ Res_φ A, N) ≅ Coind_φ Res_φ Homₖ(A, N)`.
- `groupCohomology.kronecker`, `groupCohomology.trivialKronecker`: equivariant Kronecker evaluation `Hⁿ(G, Homₖ(A, N)) →ₗ[k] (Hₙ(G, A) →ₗ[k] N)` and its trivial-coefficient specialization.
- `groupCohomology.kronecker_map_right`, `kronecker_map_left`, `kronecker_map_changeOfGroups`, `kronecker_res_eq_cores`, `kronecker_corestriction_eq_transfer`: functoriality, change-of-groups adjointness, and finite-index transfer–corestriction adjointness `⟨cor_S^G ξ, z⟩ = ⟨ξ, tr_S^G z⟩`.
- `groupCohomology.kroneckerZeroLinearEquiv`, `kroneckerLinearEquivOfInjective`, `kroneckerLinearEquivOfField`, `kroneckerLinearEquivOfDivisible`, `pontryaginKroneckerAddEquiv`: degree-zero isomorphism and Cartan–Eilenberg / Pontryagin duality with no freeness on `A`.
- `Rep.free_barCoinvariantsTensorObj_X`, `groupCohomology.uctExtToCohomology`, `uctExtToCohomology_injective`, `uctKroneckerSection`, `kronecker_surjective_of_pid`, `exact_uctExtToCohomology_kronecker`, `uctShortComplex_shortExact`, `uctShortComplexSplitting`, `trivialUctShortComplexSplitting`, `kroneckerLinearEquivSuccOfProjective`: split PID universal coefficient sequence and projective-homology isomorphism.
- `groupCohomology.subsingleton_groupHomology_two_c2_int`, `groupCohomology.nontrivial_groupCohomology_ihom_two_c2_int`, `groupCohomology.not_injective_kronecker_two_c2_int`: sharpness witnesses on `C₂` in degree `2`.

**Sources**: [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*; [Mac Lane 1963](https://doi.org/10.1007/978-3-642-62029-4), *Homology*; [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


