# Local Ring

Area `PaperLib.RingTheory.LocalRing` of DeepMind's PaperLib: 27 modules, 1,006 public theorems, 213 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdmissibleRing` | 5 | Canonical Fractional Ideals and Full Biduality in Admissible Local Rings |
| `AdmissibleRing/Basic` | 29 | Admissible One-Dimensional Local Rings, Discrete Valuation Branches, and Conductors |
| `AdmissibleRing/Valuation` | 32 | Branch Valuations, Simultaneous Approximation, and Residue Extraction |
| `AdmissibleValueSet` | 17 | Canonical Ideals, Length Duality, and Value-Set Characterizations in Admissible Local Rings |
| `AdmissibleValueSet/Basic` | 43 | Value Sets, Valuation Filtrations, and Step-Length Formulas in Admissible Local Rings |
| `AnalyticallyReduced` | 27 | Analytically Reduced Local Rings and One-Dimensional Normalizations |
| `AnalyticallyReducedCanonical` | 19 | Canonical Ideals and Length Duality for One-Dimensional Analytically Reduced Local Rings |
| `Bleached` | 26 | Bleached Rings, Triangular Matrix Idempotent Lifting, and Chen's Strongly J-Clean Theorem |
| `ChainRing` | 35 | Finite Chain Rings and Socle--Rank Duality |
| `Chevalley` | 17 | Chevalley's One-Step Domination Lemma and Local Homomorphism Extension Theorem |
| `CohenStructure` | 15 | Cohen Structure Theorem for Equicharacteristic Complete Local Rings |
| `Cotangent` | 36 | Functorial Cotangent and Tangent Spaces, Derivation Duality, and Local Surjectivity |
| `Domination` | 37 | Domination Poset of Local Subrings, Directed Suprema, and Prime Centers |
| `Finite` | 40 | Finite Associative Rings and Finite Local Rings |
| `GeneralizedLoewyLength` | 22 | Generalized Loewy Length of One-Dimensional Cohen–Macaulay Local Rings |
| `KrullSubspace` | 41 | Domination, Krull Subspaces, Chevalley's Theorem, and Cofinal Ideal-Chain Vanishing |
| `Node/BlowupConductor` | 36 | Blowup Conductors, Henselian Morse Splitting, and the Unibranch Dichotomy of Nodes |
| `Node/Gorenstein` | 64 | Relative Gorenstein Trace Duality and Iwanaga–Gorenstein Structure of Nodal Algebras |
| `Node/MonomialBasis` | 81 | Monomial `ℤ`-Basis, Internal `ℤ`-Grading, Laurent Charts, and Permanence of `NodeAlgebra` |
| `Node/TangentCone` | 74 | Northcott–Rees Reductions, Hilbert–Samuel Multiplicity, and the Nodal Tangent Cone |
| `Noncommutative` | 53 | Noncommutative Local Rings, Residue Division Rings, and Local Centers |
| `Pullback` | 72 | Fiber Products of Local Rings, Length Additivity, and Artinian–Noetherian Permanence |
| `Semilocal/Basic` | 43 | Noncommutative Semilocal Rings and Radical Quotients |
| `Semilocal/CyclicallyPresented` | 45 | Cyclically Presented Modules, Direct Sums, and Annihilator Characterizations |
| `Semilocal/Semipotent` | 36 | Semipotent Rings, Bounded Nilpotency Index, and Beidar's Simple Ring Theorem |
| `Semilocal/UniformSimple` | 26 | Nonsingularity of Simple Rings, the Johnson–Lam Criterion, and the Hart–Koh Theorem |
| `ZariskiSubspace` | 35 | Analytic Irreducibility, Dimension Inequality, and Zariski's Subspace Theorem |

### Canonical Fractional Ideals and Full Biduality in Admissible Local Rings

`PaperLib.RingTheory.LocalRing.AdmissibleRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/AdmissibleRing.lean) · 5 public theorems · 2 definitions · 957 lines

Let `R` be an admissible one-dimensional local ring (`IsLocalRing.IsAdmissibleRing R`). Building on the branch discrete valuation rings and residue-field identifications of `PaperLib.RingTheory.LocalRing.AdmissibleRing.Basic`, the extended/regular branch valuations of `PaperLib.RingTheory.LocalRing.AdmissibleRing.Valuation`, zero-dimensional Matlis duality from `PaperLib.RingTheory.Gorenstein.CanonicalModule` and `PaperLib.RingTheory.Gorenstein.CanonicalModuleExistence`, and Jäger's socle-length-one criterion from `PaperLib.RingTheory.Ideal.FractionalIdeal.Canonical`, this module proves:

1. **Unconditional existence of canonical fractional ideals** (`IsLocalRing.IsAdmissibleRing.exists_isCanonical`, `IsLocalRing.IsAdmissibleRing.exists_isCanonical_le_integralClosure`): every admissible local ring `R` admits a canonical fractional ideal `ω : FractionalIdeal R⁰ (FractionRing R)` with `ω ≤ integralClosureFractionalIdeal R`.
2. **Full biduality for arbitrary (not necessarily regular) fractional ideals** (`FractionalIdeal.IsCanonical.colonSubmodule_colonSubmodule_eq`): over any reduced Noetherian local ring `R` of Krull dimension `1` whose normalization `integralClosure R (FractionRing R)` is module-finite over `R` (in particular, over any admissible local ring `R` via `IsLocalRing.IsAdmissibleRing.colonSubmodule_colonSubmodule_eq`), every canonical fractional ideal `J` satisfies `(J :_Q (J :_Q I)) = I` for **every** fractional ideal `I : FractionalIdeal R⁰ (FractionRing R)`, including non-regular fractional ideals supported on proper subsets of `minimalPrimes R`.

**Main declarations**

- `IsLocalRing.IsAdmissibleRing.exists_isCanonical_le_integralClosure`, `IsLocalRing.IsAdmissibleRing.exists_isCanonical`: existence of canonical fractional ideals in admissible one-dimensional local rings.
- `FractionalIdeal.IsCanonical.colonSubmodule_colonSubmodule_eq`, `IsLocalRing.IsAdmissibleRing.colonSubmodule_colonSubmodule_eq`: full double-colon biduality `(J :_Q (J :_Q I)) = I` for arbitrary (regular or non-regular) fractional ideals `I`.
- `IsLocalRing.exists_not_isRegular_and_colonSubmodule_colonSubmodule_eq_powerSeries_rat`: concrete `[Nontrivial]` non-regular fractional ideal (`0`) witnessing full biduality.

**Sources**: [D'Anna 1997](https://doi.org/10.1080/00927879708826033), *The canonical module of a one-dimensional reduced local ring*; [Jäger 1977](https://doi.org/10.1007/bf01220445), *Längenberechnung und kanonische Ideale in eindimensionalen Ringen*; [Barucci, D'Anna & Fröberg 2000](https://doi.org/10.1016/s0022-4049(98)00160-1), *Analytically unramified one-dimensional semilocal rings and their value semigroups*; [Herzog & Kunz 1971](https://doi.org/10.1007/bfb0059377), *Der kanonische Modul eines Cohen-Macaulay-Rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Admissible One-Dimensional Local Rings, Discrete Valuation Branches, and Conductors

`PaperLib.RingTheory.LocalRing.AdmissibleRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/AdmissibleRing/Basic.lean) · 29 public theorems · 8 definitions · 440 lines

This module introduces admissible one-dimensional local rings (`IsLocalRing.IsAdmissibleRing`) together with their discrete valuation branches (`IsLocalRing.BranchIndex`, `IsLocalRing.BranchDVR`), residual rationality (`IsLocalRing.IsResiduallyRational`), normalization and conductor fractional ideals, and concrete `[Nontrivial]` witnesses.

**Main declarations**

- `IsLocalRing.BranchIndex`, `IsLocalRing.BranchDVR`, `IsLocalRing.nonempty_branchIndex`, `IsLocalRing.IsResiduallyRational`, `IsLocalRing.isResiduallyRational_def`, `IsLocalRing.isResiduallyRational_iff`, `IsLocalRing.under_asIdeal_branchIndex`, `IsLocalRing.instIsLocalHomAlgebraMapBranchDVR`, `IsLocalRing.isResiduallyRational_iff_surjective_residueField_map`, `IsLocalRing.IsResiduallyRational.residueFieldEquivBranch`.
- `IsLocalRing.IsAdmissibleRing`, `IsLocalRing.isAdmissibleRing_iff`, `IsLocalRing.IsAdmissibleRing.mk_of_isAnalyticallyReduced`, `IsLocalRing.IsAdmissibleRing.isReduced`, `IsLocalRing.IsAdmissibleRing.krullDimLE_one`, `IsLocalRing.IsAdmissibleRing.finite_integralClosure`, `IsLocalRing.IsAdmissibleRing.isNoetherianRing_integralClosure`, `IsLocalRing.IsAdmissibleRing.isReduced_integralClosure`, `IsLocalRing.IsAdmissibleRing.isPrincipalIdealRing_integralClosure`, `IsLocalRing.IsAdmissibleRing.finite_branchIndex`, `IsLocalRing.IsAdmissibleRing.isDomain_branchDVR`, `IsLocalRing.IsAdmissibleRing.isDiscreteValuationRing_branchDVR`, `IsLocalRing.IsAdmissibleRing.residueFieldEquivBranch`, `IsLocalRing.IsAdmissibleRing.isFractional_integralClosure`, `IsLocalRing.IsAdmissibleRing.integralClosureFractionalIdeal`, `IsLocalRing.IsAdmissibleRing.conductorFractionalIdeal`, `IsLocalRing.IsAdmissibleRing.conductorFractionalIdeal_eq_coeIdeal`.
- `IsLocalRing.isAdmissibleRing_powerSeries_rat`, `IsLocalRing.not_isAdmissibleRing_zmod_four`.

**Sources**: [Barucci, D'Anna & Fröberg 2000](https://doi.org/10.1016/s0022-4049(98)00160-1), *Analytically unramified one-dimensional semilocal rings and their value semigroups*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Branch Valuations, Simultaneous Approximation, and Residue Extraction

`PaperLib.RingTheory.LocalRing.AdmissibleRing.Valuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/AdmissibleRing/Valuation.lean) · 32 public theorems · 9 definitions · 979 lines

For an admissible one-dimensional local ring `R` (`IsLocalRing.IsAdmissibleRing`), this module constructs the localization homomorphisms `IsLocalRing.branchFracMap` into the fraction fields of the branch DVRs, the extended valuation `IsLocalRing.extendedVal : FractionRing R → BranchIndex R → WithTop ℤ`, the regular value map `IsLocalRing.val`, the unit value map `IsLocalRing.valOfUnit`, the normalization characterization `IsLocalRing.mem_integralClosure_iff_nonneg_extendedVal`, simultaneous approximation `IsLocalRing.exists_unit_with_val`, branch residue cancellation `IsLocalRing.exists_residue_eq_of_extendedVal_eq`, and the graded filtration residue map `IsLocalRing.branchGradedResidue`.

**Main declarations**

- `IsLocalRing.branchFracMap`, `IsLocalRing.branchFracMap_algebraMap`, `IsLocalRing.branchFracMap_integralClosure`, `IsLocalRing.eq_zero_iff_forall_branchFracMap_eq_zero`, `IsLocalRing.mem_nonZeroDivisors_iff_forall_branchFracMap_ne_zero`.
- `IsLocalRing.extendedVal`, `IsLocalRing.extendedVal_zero`, `IsLocalRing.extendedVal_one`, `IsLocalRing.extendedVal_mul`, `IsLocalRing.extendedVal_neg`, `IsLocalRing.extendedVal_pow`, `IsLocalRing.min_le_extendedVal_add`, `IsLocalRing.extendedVal_add_eq_min_of_ne`, `IsLocalRing.extendedVal_eq_top_iff`, `IsLocalRing.mem_nonZeroDivisors_iff_forall_extendedVal_ne_top`, `IsLocalRing.extendedVal_integralClosure_eq_addVal`.
- `IsLocalRing.val`, `IsLocalRing.extendedVal_eq_coe_val`, `IsLocalRing.val_one`, `IsLocalRing.val_mul`, `IsLocalRing.val_pow`, `IsLocalRing.valOfUnit`, `IsLocalRing.valOfUnit_def`, `IsLocalRing.extendedVal_unit`, `IsLocalRing.valOfUnit_one`, `IsLocalRing.valOfUnit_mul`, `IsLocalRing.valOfUnit_inv`, `IsLocalRing.valOfUnit_zpow`.
- `IsLocalRing.mem_integralClosure_iff_nonneg_extendedVal`, `IsLocalRing.isUnit_integralClosure_iff_valOfUnit_eq_zero`, `IsLocalRing.exists_unit_with_val`, `IsLocalRing.exists_residue_eq_of_extendedVal_eq`, `IsLocalRing.branchUniformizer`, `IsLocalRing.irreducible_branchUniformizer`, `IsLocalRing.branchFiltrationSubmodule`, `IsLocalRing.mem_branchFiltrationSubmodule_iff`, `IsLocalRing.branchGradedResidue`, `IsLocalRing.branchGradedResidue_eq_zero_iff`.

**Sources**: [Barucci, D'Anna & Fröberg 2000](https://doi.org/10.1016/s0022-4049(98)00160-1), *Analytically unramified one-dimensional semilocal rings and their value semigroups*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Canonical Ideals, Length Duality, and Value-Set Characterizations in Admissible Local Rings

`PaperLib.RingTheory.LocalRing.AdmissibleValueSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/AdmissibleValueSet.lean) · 17 public theorems · 2 definitions · 989 lines

Building on `PaperLib.RingTheory.LocalRing.AdmissibleValueSet.Basic`, this module establishes length duality and canonical-ideal value-set theorems for an admissible one-dimensional local ring `R` (`IsLocalRing.IsAdmissibleRing`):

1. **Path-sum length formula**: `ℓ_R(u R̃ / v R̃) = ∑ᶠ i, ((valOfUnit R v i - valOfUnit R u i).toNat : ℕ∞)` for `valOfUnit R u ≤ valOfUnit R v`, and `ℓ_R(R̃(a) / R̃(b)) = ∑ᶠ i, ((b i - a i).toNat : ℕ∞)` for `0 ≤ a ≤ b`.
2. **D'Anna–KST step-length duality**: `ℓ_R(I(α) / I(α + e_i)) + ℓ_R((J : I)(β - e_i) / (J : I)(β)) ≤ 1` whenever `α + β = conductor R J hJ`, with **equality** when `J` is canonical.
3. **Canonical value sets**: `valueSet R (J.colon I hI)` and `valueSet R J` for canonical `J`, normalized canonical ideals `1 ≤ ω ≤ R̃` realizing `canonicalValueSet R`, uniqueness up to a unit of `integralClosure R (FractionRing R)`, value-set characterizations of canonical ideals, and the Kunz–Gorenstein equivalence `TauCeti.IsIwanagaGorenstein R ↔ valueSet R 1 = canonicalValueSet R`.

**Main declarations**

- `IsLocalRing.IsAdmissibleRing.length_spanSingleton_mul_integralClosure_quotient`, `IsLocalRing.IsAdmissibleRing.length_valFiltration_quotient_integralClosure`
- `IsLocalRing.IsAdmissibleRing.length_valFiltration_add_colon_le_one`, `IsLocalRing.IsAdmissibleRing.IsCanonical.length_valFiltration_add_colon_eq_one`
- `IsLocalRing.IsAdmissibleRing.IsCanonical.valueSet_colon`, `IsLocalRing.IsAdmissibleRing.IsCanonical.valueSet_eq`, `IsLocalRing.IsAdmissibleRing.canonicalValueSet`, `IsLocalRing.IsAdmissibleRing.exists_normalized_canonical`, `IsLocalRing.IsAdmissibleRing.exists_unit_integralClosure_mul_eq_of_isCanonical_of_valueSet_eq`
- `IsLocalRing.IsAdmissibleRing.isCanonical_iff_valueSet_eq_translate_canonicalValueSet`, `IsLocalRing.IsAdmissibleRing.isCanonical_iff_valueSet_eq_fiber_empty`, `IsLocalRing.IsAdmissibleRing.isIwanagaGorenstein_iff_valueSet_one_eq_canonicalValueSet`, `IsLocalRing.IsAdmissibleRing.canonicalValueSet_eq_valueSet_one_powerSeries_rat`

**Sources**: [D'Anna 1997](https://doi.org/10.1080/00927879708826033), *The canonical module of a one-dimensional reduced local ring*; [Barucci, D'Anna & Fröberg 2000](https://doi.org/10.1016/s0022-4049(98)00160-1), *Analytically unramified one-dimensional semilocal rings and their value semigroups*; [Kunz 1970](https://doi.org/10.1090/s0002-9939-1970-0265353-7), *The Value-Semigroup of a One-Dimensional Gorenstein Ring*; [Herzog & Kunz 1971](https://doi.org/10.1007/bfb0059377), *Der kanonische Modul eines Cohen-Macaulay-Rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Value Sets, Valuation Filtrations, and Step-Length Formulas in Admissible Local Rings

`PaperLib.RingTheory.LocalRing.AdmissibleValueSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/AdmissibleValueSet/Basic.lean) · 43 public theorems · 5 definitions · 967 lines

For an admissible one-dimensional local ring `R` (`IsLocalRing.IsAdmissibleRing`), this module develops the value set `valueSet R I ⊆ BranchIndex R → ℤ` of a fractional ideal `I`, proves that `valueSet R I` is a good semigroup ideal over the good semigroup `valueSet R 1`, defines the minimum element, conductor, and Frobenius vector (`minValue`, `conductor`, `frobenius`), constructs the valuation filtration submodules `valFiltration R I α`, proves D'Anna's step-length formula `length_valFiltration_quotient`, and identifies `(I :_Q R̃)` with the conductor multiple of the normalization.

**Main declarations**

- `IsLocalRing.IsAdmissibleRing.instFiniteBranchIndex`, `IsLocalRing.IsAdmissibleRing.instNonemptyBranchIndex`: finiteness and nonemptiness instances.
- `valueSet`, `valueSet_def`, `mem_valueSet_iff`, `valueSet_mono`, `zero_mem_valueSet_one`, `add_mem_valueSet_mul`, `add_mem_valueSet_one`, `add_mem_valueSet_of_mem_one`, `add_mem_valueSet_of_colon`, `valueSet_spanSingleton_mul`, `valueSet_integralClosure`, `mem_spanSingleton_mul_integralClosure_iff`: value sets and algebraic rules.
- `isGoodValueSet_valueSet`, `isGoodSemigroup_valueSet_one`, `isGoodSemigroupIdeal_valueSet`, `minValue`, `conductor`, `frobenius`: good-semigroup structure and invariants.
- `valFiltration`, `valFiltration_eq_self_of_le_minValue`, `length_valFiltration_quotient`, `length_valFiltration_quotient_le_of_valueSet_subset`, `length_valFiltration_quotient_eq_of_valueSet_eq`, `valFiltration_spanSingleton_mul_integralClosure`, `valFiltration_integralClosure_eq_spanSingleton`, `valFiltration_eq_spanSingleton_mul_integralClosure_of_conductor_le`, `valFiltration_eq_valFiltration_integralClosure_of_conductor_le`, `colon_integralClosure_eq`: valuation filtrations, step-length formula, and conductor.

**Sources**: [Barucci, D'Anna & Fröberg 2000](https://doi.org/10.1016/s0022-4049(98)00160-1), *Analytically unramified one-dimensional semilocal rings and their value semigroups*; [Herzog & Kunz 1971](https://doi.org/10.1007/bfb0059377), *Der kanonische Modul eines Cohen-Macaulay-Rings*


### Analytically Reduced Local Rings and One-Dimensional Normalizations

`PaperLib.RingTheory.LocalRing.AnalyticallyReduced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/AnalyticallyReduced.lean) · 27 public theorems · 6 definitions · 965 lines

This module develops:

1. `IsLocalRing.IsAnalyticallyReduced` (reducedness of `AdicCompletion (maximalIdeal R) R`), its API, and Cohen–Macaulayness of reduced Noetherian rings of Krull dimension at most `1`.
2. Finite-product decompositions `FractionRing.equivPiMinimalPrimes` and `integralClosure.equivPiMinimalPrimes` for reduced Noetherian rings.
3. A principal-ideal complete Nakayama criterion and characteristic-free module-finite normalization for complete Noetherian local domains of Krull dimension at most `1`.
4. Faithfully flat descent to analytically reduced Noetherian local rings of Krull dimension at most `1` (finite, Noetherian, reduced, semilocal, principal-ideal normalization), DVR localizations at maximal ideals when `ringKrullDim R = 1`, and the canonical bijection `MaximalSpectrum S ≃ minimalPrimes R` for reduced Noetherian Henselian (e.g. complete) rings.
5. Concrete `[Nontrivial]` witnesses: `PowerSeries ℚ` and `ZMod 4`.

**Main declarations**

- `IsLocalRing.IsAnalyticallyReduced`, `IsLocalRing.isAnalyticallyReduced_def`, `IsLocalRing.isAnalyticallyReduced_iff`, `IsLocalRing.IsAnalyticallyReduced.isReduced`, `IsLocalRing.isAnalyticallyReduced_of_isAdicComplete_of_isReduced`, `IsLocalRing.IsAnalyticallyIrreducible.isAnalyticallyReduced`, `IsLocalRing.isAnalyticallyReduced_of_ringEquiv`, `IsLocalRing.isAnalyticallyReduced_congr`
- `TauCeti.Ring.isCohenMacaulay_of_isReduced_of_krullDimLE_one`, `TauCeti.Ring.isCohenMacaulay_of_isReduced_of_ringKrullDim_eq_one`
- `FractionRing.equivPiMinimalPrimes`, `FractionRing.equivPiMinimalPrimes_algebraMap`, `integralClosure.equivPiMinimalPrimes`, `integralClosure.coe_equivPiMinimalPrimes_apply`, `integralClosure.equivPiMinimalPrimes_symm_apply_coe`, `integralClosure.isDomain_localization_atPrime`
- `Module.finite_of_finite_quotient_span_singleton_of_isAdicComplete`, `Module.finite_integralClosure_of_isAdicComplete_of_krullDimLE_one`
- `IsLocalRing.IsAnalyticallyReduced.finite_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.isNoetherianRing_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.isReduced_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.finite_maximalSpectrum_integralClosure`, `IsLocalRing.nonempty_maximalSpectrum_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.isPrincipalIdealRing_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.isDomain_localization_atPrime_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.isDiscreteValuationRing_localization_atPrime_integralClosure`, `integralClosure.maximalSpectrumEquivMinimalPrimes`, `integralClosure.mem_maximalSpectrumEquivMinimalPrimes_symm_iff`, `IsLocalRing.nonempty_maximalSpectrum_integralClosure_equiv_minimalPrimes`
- `IsLocalRing.isAnalyticallyReduced_and_ringKrullDim_powerSeries_rat`, `IsLocalRing.not_isAnalyticallyReduced_zmod_four`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Zariski & Samuel 1960](https://doi.org/10.1007/978-3-662-29244-0), *Commutative Algebra, Volume II*; [Barucci, D'Anna & Fröberg 2000](https://doi.org/10.1016/s0022-4049(98)00160-1), *Analytically unramified one-dimensional semilocal rings and their value semigroups*


### Canonical Ideals and Length Duality for One-Dimensional Analytically Reduced Local Rings

`PaperLib.RingTheory.LocalRing.AnalyticallyReducedCanonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/AnalyticallyReducedCanonical.lean) · 19 public theorems · 3 definitions · 1,498 lines

Unconditional canonical-ideal existence and duality theory for one-dimensional Noetherian analytically reduced local rings without residual rationality hypotheses, covering:

1. Finite local Artinian Matlis-dual canonicity (`matlisDual_of_finite_local`).
2. Unconditional canonical fractional and integral ideals inside the normalization.
3. Conductor–canonical length duality and fractional-ideal colon identities.
4. Swanson–Huneke canonical generator bound, Barucci–Fröberg equality, and Sally's theorem.
5. Concrete `[Nontrivial]` witnesses on `PowerSeries ℚ`.

**Main declarations**

- `Module.IsCanonicalModule.matlisDual_of_finite_local`
- `IsLocalRing.IsAnalyticallyReduced.isFractional_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.integralClosureFractionalIdeal`, `IsLocalRing.IsAnalyticallyReduced.exists_isCanonical_le_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.exists_isCanonical`, `IsLocalRing.IsAnalyticallyReduced.exists_isCanonical_ideal`
- `FractionalIdeal.IsCanonical.colon_integralClosure_eq_conductor_mul`, `FractionalIdeal.IsCanonical.length_quotient_conductor_mul_eq`, `FractionalIdeal.IsCanonical.colon_mul_eq_one_colon`, `FractionalIdeal.IsCanonical.conductor_mul_le_mul_iff_one_colon_le`
- `IsLocalRing.IsAnalyticallyReduced.length_conductor_add_spanFinrank_le_of_mul_integralClosure`, `IsLocalRing.IsAnalyticallyReduced.length_conductor_add_spanFinrank_eq_iff`, `IsLocalRing.IsAnalyticallyReduced.spanFinrank_canonical_add_length_conductor_le`, `IsLocalRing.not_nonempty_linearEquiv_canonical_maximalIdeal_of_not_isRegularLocalRing`
- `IsLocalRing.exists_isCanonical_ideal_powerSeries_rat`, `IsLocalRing.length_quotient_conductor_mul_powerSeries_rat`

**Sources**: [D'Anna 1997](https://doi.org/10.1080/00927879708826033), *The canonical module of a one-dimensional reduced local ring*; [Barucci & Fröberg 1997](https://doi.org/10.1006/jabr.1996.6837), *One-Dimensional Almost Gorenstein Rings*; [Jäger 1977](https://doi.org/10.1007/bf01220445), *Längenberechnung und kanonische Ideale in eindimensionalen Ringen*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Kunz 1971](https://doi.org/10.1007/bfb0059377), *Der kanonische Modul eines Cohen-Macaulay-Rings*


### Bleached Rings, Triangular Matrix Idempotent Lifting, and Chen's Strongly J-Clean Theorem

`PaperLib.RingTheory.LocalRing.Bleached` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Bleached.lean) · 26 public theorems · 3 definitions · 1,390 lines

This module develops bleached rings (`Ring.IsBleached`), unit and Jacobson-radical criteria for the upper-triangular matrix subring `Matrix.upperTriangularSubring (Fin n) R`, Borooah–Diesl–Dorsey's idempotent workhorse lemma and diagonal lifting theorem (Borooah–Diesl–Dorsey 2007, Lemmas 6 & 7), Chen's strongly J-clean triangular matrix theorem (Chen 2010, Theorem 4.4), and nontrivial commutative and noncommutative witnesses:

1. **Bleached rings (`Ring.IsBleached`)**: for `a, b : R`, `Ring.leftMulSubRightMul a b : R →+ R` is the additive endomorphism `x ↦ a * x - x * b`. A ring `R` is bleached if both `leftMulSubRightMul a b` and `leftMulSubRightMul b a` are surjective whenever `IsUnit a` and `b ∈ Ring.jacobson R`. The class is invariant under ring equivalences (`RingEquiv.isBleached_iff`) and contains all commutative rings (`CommRing.toIsBleached`), all rings with nil Jacobson radical (`Ring.isBleached_of_forall_isNilpotent`), and all rings in which every element of `Ring.jacobson R` has a positive power in `Subring.center R` (`Ring.isBleached_of_forall_pow_mem_center`).
2. **Units, Jacobson radical, and order-connected interval embeddings for `T_n(R)`**: an upper triangular matrix `M : Matrix.upperTriangularSubring ι R` is a two-sided unit in `T_n(R)` iff every diagonal entry `M.1 i i` is a unit in `R` (`Matrix.isUnit_upperTriangularSubring_iff`), and lies in `Ring.jacobson (Matrix.upperTriangularSubring ι R)` iff every `M.1 i i` lies in `Ring.jacobson R` (`Matrix.mem_jacobson_upperTriangularSubring_iff`). The embedding `Matrix.intervalEmb` has order-connected range (`Matrix.ordConnected_range_intervalEmb`) for `IsUpperTriangular.submatrix_mul`.
3. **Borooah–Diesl–Dorsey idempotent lifting**: the characteristic-free four-case corner analysis (`Matrix.upperTriangularSubring.idempotent_workhorse`) and offset-by-offset lifting of commuting idempotents from prescribed diagonal entries `eDiag : Fin n → {0, 1}` (`Matrix.upperTriangularSubring.exists_idempotent_commute_of_diag`).
4. **Chen's strongly J-clean triangular matrix theorem**: whenever `R` is a bleached local ring with `Nonempty ((R ⧸ Ring.jacobson R) ≃+* ZMod 2)`, every matrix `A : T_n(R)` decomposes as `E + (A - E)` with `IsIdempotentElem E`, `Commute A E`, and `A - E ∈ Ring.jacobson T_n(R)` (`IsLocalRing.exists_commuting_idempotent_sub_mem_jacobson_upperTriangularSubring`), so `T_n(R)` is strongly clean (`IsLocalRing.isStronglyCleanRing_upperTriangularSubring_of_quotient_equiv_zmod_two`).
5. **Nontrivial positive and separation witnesses**: `ZMod 4` is bleached (`ZMod.isBleached_four`) and `T_3(ZMod 4)` is strongly clean (`IsLocalRing.isStronglyCleanRing_upperTriangularSubring_fin_three_zmod_four`); the noncommutative dual numbers `DualNumber (Quaternion ℝ)` are bleached with nonzero Jacobson radical (`DualNumber.isBleached_quaternion_real`); and `ZMod 3` shows that the residue-field condition `R ⧸ Ring.jacobson R ≃+* ZMod 2` cannot be omitted in Chen's theorem (`ZMod.bleached_local_not_stronglyJClean_three`).

**Main declarations**

- `Ring.leftMulSubRightMul`, `Ring.leftMulSubRightMul_def`, `Ring.leftMulSubRightMul_apply`, `Ring.IsBleached`, `Ring.isBleached_def`, `Ring.isBleached_iff`, `RingEquiv.isBleached_iff`, `CommRing.toIsBleached`, `Ring.isBleached_of_forall_isNilpotent`, `Ring.isBleached_of_forall_pow_mem_center`.
- `Matrix.isUnit_upperTriangularSubring_iff`, `Matrix.mem_jacobson_upperTriangularSubring_iff`, `Matrix.intervalEmb`, `Matrix.intervalEmb_def`, `Matrix.intervalEmb_apply_val`, `Matrix.intervalEmb_zero`, `Matrix.intervalEmb_last`, `Matrix.strictMono_intervalEmb`, `Matrix.range_intervalEmb`, `Matrix.ordConnected_range_intervalEmb`.
- `Matrix.upperTriangularSubring.idempotent_workhorse`, `Matrix.upperTriangularSubring.exists_idempotent_commute_of_diag`.
- `Ring.isStronglyCleanElem_of_isIdempotentElem_sub_mem_jacobson`, `IsLocalRing.exists_commuting_idempotent_sub_mem_jacobson_upperTriangularSubring`, `IsLocalRing.isStronglyCleanRing_upperTriangularSubring_of_quotient_equiv_zmod_two`.
- `ZMod.isBleached_four`, `DualNumber.mem_jacobson_iff`, `DualNumber.isBleached_quaternion_real`, `IsLocalRing.isStronglyCleanRing_upperTriangularSubring_fin_three_zmod_four`, `ZMod.bleached_local_not_stronglyJClean_three`.

**Sources**: [Borooah, Diesl & Dorsey 2007](https://doi.org/10.1016/j.jalgebra.2006.10.029), *Strongly clean triangular matrix rings over local rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Finite Chain Rings and Socle--Rank Duality

`PaperLib.RingTheory.LocalRing.ChainRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/ChainRing.lean) · 35 public theorems · 10 definitions · 1,477 lines

A **finite chain ring** (`Ring.IsFiniteChainRing A`) is an associative unital finite local ring whose Jacobson radical `Ring.jacobson A` is a principal left ideal. Equivalently, its left and right ideals form finite chains `(Ring.jacobson A) ^ k` (`0 ≤ k ≤ e`), every power is two-sided and principal on both sides, `Aᵐᵒᵖ` is a finite chain ring, and `A` is quasi-Frobenius (Lam, *A First Course in Noncommutative Rings*, §23; Horimoto--Shiromoto, LNCS 2227). Over `A`, `Submodule.spanFinrank` agrees with the residue dimension and determines `Nat.card (TauCeti.socle A X)`, yielding monotonicity, exactness bounds, left-right rank symmetry, coordinate-support ranks, intermediate-rank realization, freeness of finitely generated local projectives, free injective envelopes, and Horimoto--Shiromoto socle-rank duality.

**Main declarations**

- `Ring.IsFiniteChainRing`, `Ring.isFiniteChainRing_iff`, `Ring.isFiniteChainRing_def`, `Ring.IsFiniteChainRing.exists_pow_jacobson_eq_bot`, `Ring.IsFiniteChainRing.nilpotencyIndex`, `Ring.IsFiniteChainRing.nilpotencyIndex_def`, `Ring.IsFiniteChainRing.one_le_nilpotencyIndex`, `Ring.IsFiniteChainRing.jacobson_pow_nilpotencyIndex`, `Ring.IsFiniteChainRing.jacobson_pow_ne_bot_of_lt`, `Ring.IsFiniteChainRing.jacobson_pow_eq_span_singleton`, `Ring.IsFiniteChainRing.exists_ideal_eq_jacobson_pow`, `Ring.IsFiniteChainRing.ideal_le_or_le`, `Ring.IsFiniteChainRing.coe_span_op_singleton_eq_jacobson`, `Ring.IsFiniteChainRing.mulOpposite`, `Ring.isFiniteChainRing_mulOpposite_iff`, `Ring.IsFiniteChainRing.coe_jacobson_pow_eq_span_op_singleton`, `Ring.IsFiniteChainRing.exists_op_submodule_eq_jacobson_pow`, `Ring.IsFiniteChainRing.op_submodule_le_or_le`, `Ring.IsFiniteChainRing.coe_rightAnnihilator_jacobson_pow`, `Ring.IsFiniteChainRing.leftAnnihilator_jacobson_pow`, `Ring.IsFiniteChainRing.isQuasiFrobenius`, `Ring.IsFiniteChainRing.toIsQuasiFrobenius`, `Ring.isFiniteChainRing_zmod_prime_pow`, `Ring.isFiniteChainRing_zmod_four`, `Ring.not_isFiniteChainRing_matrix_fin_two_zmod_two`, `Ring.isLocalRing_finite_trivSqZeroExt_zmod_two_and_not_isFiniteChainRing`.
- `Submodule.spanFinrank_top_eq_finrank_quotient_jacobson`, `Submodule.spanFinrank_eq_finrank_quotient_jacobson`, `Submodule.natCard_socle_eq_pow_spanFinrank`, `Submodule.spanFinrank_mono_of_finiteChainRing`, `Submodule.spanFinrank_le_add_quotient_of_finiteChainRing`, `Submodule.spanFinrank_left_eq_right_of_finiteChainRing`, `Submodule.spanFinrank_pi_finset_compl_bot`, `Submodule.spanFinrank_op_pi_finset_compl_bot`, `Submodule.exists_spanFinrank_eq_of_le_of_finiteChainRing`, `Module.nonempty_linearEquiv_fin_of_projective_of_isLocalRing`, `Module.Free.of_projective_of_isLocalRing`, `Submodule.exists_free_injectiveEnvelope_of_finiteChainRing`, `Submodule.exists_free_injectiveEnvelope_left_of_finiteChainRing`, `Submodule.spanFinrank_leftOrthogonal_pi_compl_bot_of_free`.

**Sources**: [Clark & Drake 1973](https://doi.org/10.1007/bf02992827), *Finite chain rings*; [Honold & Landjev 2000](https://doi.org/10.1007/pl00012382), *On the Structure of Linear and Cyclic Codes over a Finite Chain Ring*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Chevalley's One-Step Domination Lemma and Local Homomorphism Extension Theorem

`PaperLib.RingTheory.LocalRing.Chevalley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Chevalley.lean) · 17 public theorems · 5 definitions · 777 lines

Building on `PaperLib.RingTheory.LocalRing.Domination`, this module proves Chevalley's constructive one-step domination lemma via minimal-degree polynomial relations in `A[x]` and `A[x⁻¹]`, establishes Chevalley's theorem extending local homomorphisms from local subrings of a field into algebraically closed fields to dominating valuation subrings, and constructs the explicit `ℚ(√2)` / `ZMod 5` counterexample showing that algebraic closedness of the target field is indispensable. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.LocalSubring.zLocFiveToAdjoinRootSqrtTwo`, `PaperLib.LocalSubring.zLocFiveSubring`, `PaperLib.LocalSubring.zLocFiveSubringEquiv`, `PaperLib.LocalSubring.zLocFiveToZModFive`, `PaperLib.LocalSubring.zLocFiveSubringResidue`

**Main results**

- `PaperLib.LocalSubring.map_maximalIdeal_adjoin_ne_top_or_inv`, `PaperLib.LocalSubring.map_maximalIdeal_closure_insert_ne_top_or_inv`, `PaperLib.LocalSubring.exists_le_and_mem_or_inv_mem`
- `PaperLib.LocalSubring.exists_valuationSubring_extension_of_subring`, `PaperLib.LocalSubring.exists_valuationSubring_extension_of_isAlgClosed`
- `PaperLib.LocalSubring.zLocFiveSubringResidue_surjective`, `PaperLib.LocalSubring.instIsLocalHomZLocFiveSubringResidue`, `PaperLib.LocalSubring.not_exists_valuationSubring_hom_zmod_five`, `PaperLib.LocalSubring.exists_lt_valuationSubring_zLocFiveSubring`, `PaperLib.LocalSubring.toSubring_le_top_and_not_le_top_zLocFiveSubring`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Cohen Structure Theorem for Equicharacteristic Complete Local Rings

`PaperLib.RingTheory.LocalRing.CohenStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/CohenStructure.lean) · 15 public theorems · 1 definitions · 694 lines

This module formalizes equicharacteristic local rings, Zariski closedness of ideals in Noetherian local rings for the maximal-ideal adic topology, and the classical structural results of the Cohen structure theorem for complete Noetherian equicharacteristic local rings, all proved unconditionally under standard Lean axioms.

**Main definitions**

- `IsLocalRing.IsEquicharacteristic`: a local ring `R` is equicharacteristic when `ringChar R = ringChar (ResidueField R)`.

**Main results**

- `IsLocalRing.isEquicharacteristic_def`, `IsLocalRing.isEquicharacteristic_iff_exists_field_ringHom`, `IsLocalRing.isEquicharacteristic_iff_exists_isField_subring`, `IsLocalRing.isEquicharacteristic_of_field`: unfolding lemma and field-homomorphism / field-subring characterizations of equicharacteristic local rings.
- `IsLocalRing.isClosed_ideal_of_isAdic`: every ideal of a Noetherian local ring is closed in the maximal-ideal adic topology.
- `IsLocalRing.exists_residueFieldSection_of_isEquicharacteristic`, `IsLocalRing.exists_coefficientField_subring_of_isEquicharacteristic`: existence of a coefficient field for every complete equicharacteristic local ring.
- `IsLocalRing.exists_quotient_mvPowerSeries_algEquiv_of_section`, `IsLocalRing.exists_section_and_quotient_mvPowerSeries_algEquiv_of_isEquicharacteristic`: presentation of a complete Noetherian equicharacteristic local ring as a quotient of formal power series in embedding-dimension many variables.
- `IsLocalRing.exists_finite_mvPowerSeries_subalgebra_of_section`: Cohen–Noether normalization expressing a complete Noetherian local ring with a coefficient field as a finite module over a regular power-series subalgebra `k⟦X₁, …, X_d⟧` with `d = dim R`.
- `IsRegularLocalRing.nonempty_mvPowerSeries_algEquiv_of_section`: isomorphism of a complete regular local ring with a coefficient field to `k⟦X₁, …, X_d⟧`.
- `IsLocalRing.cohen_structure_equicharacteristic`: bundled statement combining all parts, together with positive witnesses for `PowerSeries ℚ` and `MvPowerSeries (Fin 2) (ZMod 3)` and the mixed-characteristic negative witness `ZMod 4`.

**Sources**: [Cohen 1946](https://doi.org/10.1090/s0002-9947-1946-0016094-3), *On the Structure and Ideal Theory of Complete Local Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Functorial Cotangent and Tangent Spaces, Derivation Duality, and Local Surjectivity

`PaperLib.RingTheory.LocalRing.Cotangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Cotangent.lean) · 36 public theorems · 9 definitions · 838 lines

This module develops functorial cotangent/tangent spaces, derivation duality, unconditional Nakayama local surjectivity, and minimal module generating tuples over commutative local rings:

1. **Functorial cotangent maps, base-changed cotangent maps, and Zariski tangent spaces** (`IsLocalRing.CotangentSpace`, `IsLocalRing.TangentSpace`): `CotangentSpace.map f` is the `ResidueField.map f`-semilinear cotangent map induced by a local ring homomorphism `f : R →+* S`, with identity/composition functoriality, ring-isomorphism transport `CotangentSpace.mapEquiv`, scalar-extended `ResidueField S`-linear map `CotangentSpace.baseChangeMap R S`, maximal-ideal generation equivalences under `(maximalIdeal S).FG`, and contravariant `TangentSpace.pullback`.
2. **Universal Taylor derivation and Zariski tangent duality** (`IsLocalRing`): when `algebraMap k (ResidueField R)` is surjective over a field `k`, `taylorCotangentDerivation` is the universal Taylor `k`-derivation into `CotangentSpace R` and `tangentSpaceDerivEquiv` is the canonical `ResidueField R`-linear equivalence `TangentSpace R ≃ₗ[ResidueField R] Derivation k R (ResidueField R)`.
3. **Unconditional Nakayama local surjectivity criterion and non-finite sharpness**: without Noetherian hypotheses on `R` or `S`, a module-finite local algebra map `algebraMap R S` is surjective iff both `ResidueField.map (algebraMap R S)` and `CotangentSpace.map (algebraMap R S)` are surjective; `ratPolyLocToPowerSeries` (`ℚ[X]_(X) →+* ℚ⟦X⟧`) proves sharpness when module-finiteness is omitted.
4. **Minimal generating tuples over commutative local rings**: for `M` finite over `R` and `v : Fin n → M`, `v` spans `M` iff `1 ⊗ₜ v i` spans `ResidueField R ⊗[R] M`, giving `finrank ≤ n` with equality iff the residual images are linearly independent (equivalently, form a basis), accompanied by `[Nontrivial]` witnesses on `DualNumber ℚ`.

**Main declarations**

- `IsLocalRing.CotangentSpace.map`, `IsLocalRing.CotangentSpace.mapEquiv`, `IsLocalRing.CotangentSpace.baseChangeMap`, `IsLocalRing.TangentSpace`, `IsLocalRing.TangentSpace.pullback`, `IsLocalRing.taylorCotangentDerivation`, `IsLocalRing.tangentSpaceDerivEquiv`
- `IsLocalRing.map_maximalIdeal_eq_iff_span_range_cotangentSpaceMap_eq_top`, `IsLocalRing.map_maximalIdeal_eq_iff_baseChangeMap_surjective`, `IsLocalRing.algebraMap_surjective_iff_residueField_and_cotangentSpace_surjective`, `IsLocalRing.ratPolyLocToPowerSeries`, `IsLocalRing.not_surjective_ratPolyLocToPowerSeries`
- `IsLocalRing.span_range_eq_top_iff_span_tmul_eq_top`, `IsLocalRing.finrank_residueField_tensorProduct_le_of_span_eq_top`, `IsLocalRing.finrank_residueField_tensorProduct_eq_iff_linearIndependent`, `IsLocalRing.finrank_residueField_tensorProduct_eq_iff_nonempty_basis`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Domination Poset of Local Subrings, Directed Suprema, and Prime Centers

`PaperLib.RingTheory.LocalRing.Domination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Domination.lean) · 37 public theorems · 6 definitions · 477 lines

This module develops the order-theoretic, colimit, and prime-center infrastructure of local subrings (`LocalSubring R`) of an arbitrary commutative ring `R`, together with the universal domination adjunction for prime localizations (`LocalSubring.ofPrime`) inside fields:

1. **Five-way domination characterization and residue field functoriality**: for local subrings `A, B : LocalSubring R` with `h : A.toSubring ≤ B.toSubring`, domination `A ≤ B` is equivalent to `IsLocalHom (Subring.inclusion h)`, contraction `B.maximalIdeal.comap _ = A.maximalIdeal`, extension `A.maximalIdeal.map _ ≤ B.maximalIdeal`, and the ambient set identity `𝔪_A = 𝔪_B ∩ A`; moreover, `A ≤ B` functorially induces an injective field homomorphism `LocalSubring.residueFieldMap : A.ResidueField →+* B.ResidueField`.
2. **Directed suprema in the domination poset**: every nonempty directed family `D : ι → LocalSubring R` admits a directed supremum `LocalSubring.iSupOfDirected D hD` with underlying subring `⨆ i, (D i).toSubring`, maximal ideal consisting of elements that lie in `(D i).maximalIdeal` for some (equivalently, every) index `i` whose subring contains them, and least upper bound property `IsLUB (Set.range D) (LocalSubring.iSupOfDirected D hD)`.
3. **Prime center and domination adjunction for prime localizations**: for `S ≤ A.toSubring`, the contraction `LocalSubring.center A h : Ideal S` of `A.maximalIdeal` is a prime ideal of `S`, and over a field `K` the prime localization `LocalSubring.ofPrime S P` satisfies `LocalSubring.ofPrime S P ≤ A ↔ ∃ h : S ≤ A.toSubring, A.center h = P`, accompanied by concrete `[Nontrivial]` domination and non-domination witnesses on `ℚ` (`ℤ_(2) ≤ ℤ_(2)` vs `ℤ_(2) ≰ ℚ`).

**Main declarations**

- `LocalSubring.maximalIdeal`, `LocalSubring.ResidueField`, `LocalSubring.residue`
- `LocalSubring.le_tfae`, `LocalSubring.le_iff_comap_maximalIdeal`, `LocalSubring.le_iff_map_maximalIdeal_le`, `LocalSubring.le_iff_image_maximalIdeal_eq`
- `LocalSubring.residueFieldMap`, `LocalSubring.residueFieldMap_refl`, `LocalSubring.residueFieldMap_trans`, `LocalSubring.residueFieldMap_injective`
- `LocalSubring.iSupOfDirected`, `LocalSubring.mem_maximalIdeal_iSupOfDirected_iff_exists`, `LocalSubring.mem_maximalIdeal_iSupOfDirected_iff_forall`, `LocalSubring.le_iSupOfDirected`, `LocalSubring.iSupOfDirected_le`, `LocalSubring.isLUB_iSupOfDirected`
- `LocalSubring.center`, `LocalSubring.instIsPrimeCenter`, `LocalSubring.center_ofPrime`, `LocalSubring.ofPrime_le_iff`, `LocalSubring.exists_subring_le_and_not_domination_rat`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Zariski & Samuel 1960](https://doi.org/10.1007/978-3-662-29244-0), *Commutative Algebra, Volume II*


### Finite Associative Rings and Finite Local Rings

`PaperLib.RingTheory.LocalRing.Finite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Finite.lean) · 40 public theorems · 4 definitions · 885 lines

This module develops the general structure theory of finite associative unital rings and finite local rings on Mathlib's `Ring`, `IsLocalRing`, `Ring.jacobson`, `Subring.center`, `AddSubgroup`, and `TauCeti.IsLocalRing`:

1. **Cyclic center-quotient and Eldridge's commutativity theorem**: any associative ring `R` whose additive quotient `R ⧸ (Subring.center R).toAddSubgroup` is cyclic is commutative (`Ring.mul_comm_of_isAddCyclic_quotient_center`, yielding `Ring.commRingOfIsAddCyclicQuotientCenter`). For a finite noncommutative ring of prime-power order `p ^ n`, the center satisfies `p ^ 2 * Nat.card (Subring.center R) ≤ Nat.card R` (`Ring.prime_sq_mul_natCard_center_le_of_exists_mul_ne_mul`), whence every associative ring of order `p` or `p ^ 2` (`p ^ k` with `k ≤ 2`) is commutative (`Ring.mul_comm_of_card_eq_prime`, `Ring.mul_comm_of_card_eq_prime_sq`, `Ring.mul_comm_of_card_eq_prime_pow_le_two`).
2. **Finite local rings, prime-power order, and radical filtration**: for a finite associative local ring `R`, Wedderburn's little theorem equips `R ⧸ Ring.jacobson R` with a finite field structure (`IsLocalRing.quotientJacobsonField`) of prime-power order `p ^ f` (`0 < f`) and characteristic `p` (`IsLocalRing.exists_prime_pow_card_quotient_jacobson`), while `(ringChar (R ⧸ Ring.jacobson R) : R) ∈ Ring.jacobson R` (`IsLocalRing.natCast_mem_jacobson_of_finite`) and `Nat.card (R ⧸ Ring.jacobson R) * Nat.card (Ring.jacobson R) = Nat.card R` (`IsLocalRing.card_quotient_jacobson_mul_card_jacobson`). Filtering `R` by the nilpotent powers `(Ring.jacobson R) ^ k` yields `Nat.card R = p ^ n`, `Nat.card (Ring.jacobson R) = p ^ (n - f)`, and `f ∣ n` (`IsLocalRing.exists_card_eq_pow_and_dvd_of_finite`), together with additive subgroup divisibility and prime-index bounds (`IsLocalRing.natCard_addSubgroup_dvd_card`, `IsLocalRing.prime_mul_natCard_le_of_addSubgroup_lt`, `IsLocalRing.prime_mul_natCard_le_of_addSubgroup_lt_top`).
3. **Unit lifting and radical centrality**: the canonical projection modulo `Ring.jacobson R` induces a surjective unit homomorphism (`IsLocalRing.unitsMapQuotientJacobson_surjective`) with kernel cardinality equal to `Nat.card (Ring.jacobson R)` (`IsLocalRing.natCard_ker_unitsMapQuotientJacobson`). In a finite local ring, every unit of `R ⧸ Ring.jacobson R` lifts to a unit of `R` of the exact same multiplicative order (`IsLocalRing.exists_unit_mk_and_orderOf_eq_of_finite`). Lifting a cyclic generator of `(R ⧸ Ring.jacobson R)ˣ` shows that any finite local ring with `(Ring.jacobson R : Set R) ⊆ Subring.center R` is commutative (`IsLocalRing.mul_comm_of_jacobson_subset_center_of_finite`).
4. **Domain and separation witnesses**: `ZMod 4` is a commutative finite local ring of order `2 ^ 2` with residue degree `f = 1` (`IsLocalRing.zmod_four_finite_local_witness`), while the `16`-element Frobenius-twisted dual-number ring `IsLocalRing.F4SkewDual` over `GaloisField 2 2` is an authentic noncommutative finite local ring with `Nat.card (Ring.jacobson _) = 4` where `Ring.jacobson F4SkewDual` fails to lie in `Subring.center F4SkewDual`.

**Main declarations**

- `Ring.mul_comm_of_isAddCyclic_quotient_center`, `Ring.commRingOfIsAddCyclicQuotientCenter`, `Ring.prime_sq_mul_natCard_center_le_of_exists_mul_ne_mul`, `Ring.mul_comm_of_card_eq_prime`, `Ring.mul_comm_of_card_eq_prime_sq`, `Ring.mul_comm_of_card_eq_prime_pow_le_two`.
- `IsLocalRing.quotientJacobsonField`, `IsLocalRing.quotientJacobsonField_def`, `IsLocalRing.exists_prime_pow_card_quotient_jacobson`, `IsLocalRing.natCast_mem_jacobson_of_finite`, `IsLocalRing.card_quotient_jacobson_mul_card_jacobson`, `IsLocalRing.exists_card_eq_pow_and_dvd_of_finite`, `IsLocalRing.natCard_addSubgroup_dvd_card`, `IsLocalRing.prime_mul_natCard_le_of_addSubgroup_lt`, `IsLocalRing.prime_mul_natCard_le_of_addSubgroup_lt_top`.
- `IsLocalRing.unitsMapQuotientJacobson_surjective`, `IsLocalRing.natCard_ker_unitsMapQuotientJacobson`, `IsLocalRing.exists_unit_mk_and_orderOf_eq_of_finite`, `IsLocalRing.mul_comm_of_jacobson_subset_center_of_finite`.
- `IsLocalRing.zmod_four_finite_local_witness`, `IsLocalRing.F4SkewDual`, `IsLocalRing.F4SkewDual.equivProd`, `IsLocalRing.F4SkewDual.natCard_eq`, `IsLocalRing.F4SkewDual.isUnit_iff`, `IsLocalRing.F4SkewDual.mem_jacobson_iff`, `IsLocalRing.F4SkewDual.natCard_jacobson_eq`, `IsLocalRing.F4SkewDual.exists_mul_ne_mul`, `IsLocalRing.F4SkewDual.not_jacobson_subset_center`.

**Sources**: [Eldridge 1968](https://doi.org/10.2307/2314716), *Orders for Finite Noncommutative Rings with Unity*; [Ganske & McDonald 1973](https://doi.org/10.1216/rmj-1973-3-4-521), *Finite local rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Generalized Loewy Length of One-Dimensional Cohen–Macaulay Local Rings

`PaperLib.RingTheory.LocalRing.GeneralizedLoewyLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/GeneralizedLoewyLength.lean) · 22 public theorems · 2 definitions · 512 lines

Flags: 1 formalization caveat

For a commutative local ring `(R, 𝔪)`, this module defines the generalized Loewy length `IsLocalRing.genLoewyLength R` as the least integer `i ≥ 1` such that `𝔪 ^ i ≤ Ideal.span {z}` for some non-zero-divisor `z ∈ 𝔪` (totalized to `0` when no such `i` and `z` exist), and defines the witness predicate `IsLocalRing.IsGenLoewyWitness R z`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `IsLocalRing.genLoewyLength`: the generalized Loewy length of a local ring `(R, 𝔪)`.
- `IsLocalRing.IsGenLoewyWitness`: predicate asserting that `z ∈ 𝔪` is a non-zero-divisor satisfying `𝔪 ^ genLoewyLength R ≤ Ideal.span {z}`.

**Main results**

- `IsLocalRing.genLoewyLength_def`, `IsLocalRing.isGenLoewyWitness_def`, `IsLocalRing.isGenLoewyWitness_iff`, `IsLocalRing.IsGenLoewyWitness.mem_maximalIdeal`, `IsLocalRing.IsGenLoewyWitness.mem_nonZeroDivisors`, `IsLocalRing.IsGenLoewyWitness.pow_le_span`, `IsLocalRing.genLoewyLength_le_of_pow_le_span`: basic unfolding, projections, and upper-bound criterion.
- `IsLocalRing.exists_isGenLoewyWitness_of_ringKrullDim_eq_one`, `IsLocalRing.genLoewyLength_pos_of_ringKrullDim_eq_one`: positivity and witness existence over one-dimensional Cohen–Macaulay Noetherian local rings.
- `IsLocalRing.genLoewyLength_le_mul_reductionNumberOn_succ`: upper bound `d * (r + 1)` from a principal reduction `(z)` of `𝔪 ^ d` with reduction number `r`.
- `IsLocalRing.nonZeroDivisor_of_isLeftRegular_associatedGraded`, `IsLocalRing.pow_le_smul_pow_of_pow_le_span_of_isLeftRegular_associatedGraded`: regularity and ideal-power contraction `𝔪 ^ g ≤ (z) * 𝔪 ^ (g - d)` from a left-regular initial form in `gr_𝔪 R`.
- `IsLocalRing.pow_le_smul_pow_of_finrank_gradedPiece_le`, `IsLocalRing.pow_add_le_span_of_finrank_gradedPiece_le`, `IsLocalRing.isReductionOn_pow_of_finrank_gradedPiece_le`, `IsLocalRing.reductionNumberOn_pow_le_of_finrank_gradedPiece_le`, `IsLocalRing.genLoewyLength_le_add_of_finrank_gradedPiece_le`: graded-piece dimension stability criterion yielding `𝔪 ^ (N + d) ≤ (z) * 𝔪 ^ N`, principal reduction, and `genLoewyLength R ≤ N + d`.
- `IsLocalRing.genLoewyLength_eq_zero_of_isField`, `IsLocalRing.genLoewyLength_eq_one_of_maximalIdeal_eq_span_singleton`, `IsLocalRing.isGenLoewyWitness_of_maximalIdeal_eq_span_singleton`, `IsLocalRing.genLoewyLength_prime_localization`, `IsLocalRing.isGenLoewyWitness_prime_localization`: field evaluation (`0`) and principal maximal ideal / `ℤ_(p)` DVR witnesses (`1`).

**Sources**: [Rossi & Valla 1997](https://doi.org/10.1006/jabr.1997.6770), *Some Remarks on Index and Generalized Loewy Length of a Gorenstein Local Ring*; [Northcott & Rees 1954](https://doi.org/10.1017/s0305004100029194), *Reductions of ideals in local rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Domination, Krull Subspaces, Chevalley's Theorem, and Cofinal Ideal-Chain Vanishing

`PaperLib.RingTheory.LocalRing.KrullSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/KrullSubspace.lean) · 41 public theorems · 3 definitions · 955 lines

This module develops domination and Krull subspace theory for local rings, Chevalley's theorem for complete Noetherian local rings, the completion-injectivity criterion for Krull subspaces, and a cofinal ideal-chain submodule vanishing principle:

1. **Domination of local rings (`IsLocalRing.Dominates`)**: a local algebra `R₁ → R₂` satisfies `Dominates R₁ R₂` when `algebraMap R₁ R₂` is both injective and a local ring homomorphism. We establish characterizations via contraction and extension of maximal ideals, reflexivity and transitivity along scalar towers, subring characterizations, and the bridge to the domination partial order on `LocalSubring R`.
2. **Krull subspaces (`IsLocalRing.IsKrullSubspace`)**: a local algebra `R₁ → R₂` is a Krull subspace when `algebraMap R₁ R₂` is injective and induces the `𝔪₁`-adic topology on `R₁` from the `𝔪₂`-adic topology on `R₂`. We show that every Krull subspace is dominated, characterize `IsKrullSubspace R₁ R₂` by cofinality of contracted maximal-ideal powers (both in quantifier form and via a divergent sequence `a : ℕ → ℕ`), deduce the subring intersection formulation, and prove reflexivity, transitivity, and right cancellation.
3. **Chevalley's theorem and the completion-injectivity criterion**: in a complete Noetherian local ring `(R, 𝔪)`, every descending chain of ideals `I : ℕ → Ideal R` with trivial intersection satisfies `∀ k, ∃ n, I n ≤ 𝔪 ^ k`. Defining the canonical completion ring homomorphism `IsLocalRing.adicCompletionMap R₁ R₂` for a local algebra `R₁ → R₂` between Noetherian local rings, we prove that `IsKrullSubspace R₁ R₂` holds if and only if `adicCompletionMap R₁ R₂` is injective.
4. **Cofinal ideal-chain submodule vanishing**: for an `A`-linear map `φ : A →ₗ[A] M` from a Noetherian local ring `A` to a finitely generated `A`-module `M`, if a family of ideals `I : ℕ → Ideal A` has constant image `N` from some index `k₀` onward and is cofinal in the powers of `maximalIdeal A`, then `N = ⊥`, together with a positive-indexed sequence corollary.
5. **Examples and counterexamples**: nontrivial examples of Krull subspaces and cofinal ideal-chain vanishing on `PowerSeries ℚ`, the non-dominated local subring `ℤ_(2) ⊆ ℚ`, and a counterexample on `PowerSeries (PowerSeries ℚ)` showing that cofinality cannot be dropped.

**Main declarations**

- `IsLocalRing.Dominates`, `IsLocalRing.dominates_def`, `IsLocalRing.dominates_iff`, `IsLocalRing.dominates_iff_comap_maximalIdeal`, `IsLocalRing.dominates_iff_map_maximalIdeal_le`, `IsLocalRing.dominates_refl`, `IsLocalRing.dominates_trans`, `IsLocalRing.dominates_subring_iff`, `IsLocalRing.dominates_subring_iff_image_subset`, `IsLocalRing.dominates_subring_iff_image_eq_inter`
- `LocalSubring.le_iff_dominates_of_le`, `LocalSubring.le_iff_dominates`
- `IsLocalRing.IsKrullSubspace`, `IsLocalRing.isKrullSubspace_def`, `IsLocalRing.isKrullSubspace_iff`, `IsLocalRing.IsKrullSubspace.dominates`, `IsLocalRing.isKrullSubspace_iff_dominates_and_exists_le`, `IsLocalRing.isKrullSubspace_iff_dominates_and_tendsto`, `IsLocalRing.isKrullSubspace_subring_iff_inter_subset`, `IsLocalRing.isKrullSubspace_refl`, `IsLocalRing.isKrullSubspace_trans`, `IsLocalRing.isKrullSubspace_of_comp_right`
- `IsLocalRing.exists_le_maximalIdeal_pow_of_iInf_eq_bot`, `IsLocalRing.adicCompletionMap`, `IsLocalRing.adicCompletionMap_def`, `IsLocalRing.adicCompletionMap_of`, `IsLocalRing.adicCompletionMap_algebraMap`, `IsLocalRing.instIsLocalHomAdicCompletionMap`, `IsLocalRing.isKrullSubspace_of_injective_adicCompletionMap`, `IsLocalRing.injective_adicCompletionMap_of_isKrullSubspace`, `IsLocalRing.isKrullSubspace_iff_injective_adicCompletionMap`
- `IsLocalRing.eq_bot_of_map_eq_of_forall_exists_le_maximalIdeal_pow`, `IsLocalRing.eq_bot_of_forall_pos_map_eq_of_seq_le_maximalIdeal_pow`
- `IsLocalRing.exists_nontrivial_isKrullSubspace_powerSeries_rat`, `IsLocalRing.exists_cofinal_vanishing_witness_powerSeries_rat`, `IsLocalRing.exists_localSubring_not_dominates_and_not_isKrullSubspace_rat`, `IsLocalRing.exists_non_cofinal_ideal_chain_nonzero_map_powerSeries_rat`

**Sources**: [Zariski & Samuel 1960](https://doi.org/10.1007/978-3-662-29244-0), *Commutative Algebra, Volume II*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Blowup Conductors, Henselian Morse Splitting, and the Unibranch Dichotomy of Nodes

`PaperLib.RingTheory.LocalRing.Node.BlowupConductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Node/BlowupConductor.lean) · 36 public theorems · 12 definitions · 1,042 lines

For a local ring $(A, \mathfrak{m})$ with normalized quadratic nodal presentation $(x, y, a, b)$, this module proves: (1) injectivity of $A \to B = A[\mathfrak{m}/x]$, $\kappa \simeq_A B / A$ of length $1$, exact conductors $\mathfrak{c}_{B/A} = \mathfrak{m}$ and $\mathfrak{C}_{B/A} = \mathfrak{m} B = x B = \iota(\mathfrak{m})$, quotient isomorphisms to $\kappa \otimes_A B$ and $\kappa[W]/(W^2 + \bar{b} W + \bar{a})$, and Gorenstein colengths $2$ and $1$; (2) characteristic-free Henselian Morse splitting of binary quadratic forms, its regular-local converse, and strict Henselization splitting; (3) discrete valuation ring normalization and the unibranch dichotomy at unsplit nodes, witnessed on `PaperLib.IsLocalRing.CircleNodeLocalRing`.

**Main declarations**

- `PaperLib.Ideal.algebraMap_affineBlowup_injective`, `PaperLib.IsLocalRing.smul_divBy_mem_range_iff`, `PaperLib.IsLocalRing.residueFieldEquivBlowupQuotient`, `PaperLib.IsLocalRing.length_blowupQuotient`, `PaperLib.IsLocalRing.conductor_affineBlowup`, `PaperLib.IsLocalRing.conductorIdeal_bot_affineBlowup`, `PaperLib.IsLocalRing.quotientConductorIdealEquivTensorAffineBlowup`, `PaperLib.IsLocalRing.adjoinRootEquivQuotientConductorIdealAffineBlowup`, `PaperLib.IsLocalRing.length_quotient_conductorIdeal_affineBlowup`, `PaperLib.IsLocalRing.length_range_quotient_conductorIdeal`
- `PaperLib.HenselianLocalRing.exists_span_pair_eq_and_mul_eq_quadratic`, `PaperLib.IsRegularLocalRing.exists_quadratic_root_of_maximalIdeal_eq_span_pair_of_eq_mul`, `PaperLib.HenselianLocalRing.exists_maximalIdeal_eq_span_pair_and_eq_mul_iff`, `PaperLib.StrictHenselization.exists_maximalIdeal_eq_span_pair_and_algebraMap_eq_mul`, `PaperLib.StrictHenselization.quotientQuadraticAlgEquiv`
- `PaperLib.IsLocalRing.isDiscreteValuationRing_affineBlowup_of_irreducible`, `PaperLib.IsLocalRing.isIntegralClosure_affineBlowup_fractionRing_of_irreducible`, `PaperLib.IsLocalRing.isUnibranch_of_nodal_of_irreducible`, `PaperLib.IsLocalRing.not_isGeometricallyUnibranch_of_nodal_of_irreducible`, `PaperLib.IsLocalRing.CircleNodeLocalRing`, `PaperLib.IsLocalRing.isUnibranch_circleNodeLocalRing`, `PaperLib.IsLocalRing.isDomain_henselization_circleNodeLocalRing`, `PaperLib.IsLocalRing.not_isGeometricallyUnibranch_circleNodeLocalRing`, `PaperLib.IsLocalRing.not_isIntegrallyClosed_circleNodeLocalRing`

**Literature-linked results**

- *theorem, broader than source* — Proves the conductor-length doubling identity, DVR normalization of irreducible nodal rings via affine blowup, Henselian splitting criteria, and unibranch-but-not-geometrically-unibranch behavior of `CircleNodeLocalRing`. (10 declarations; Matsumura 1987; Huneke & Swanson 2006; Grothendieck & Dieudonné 1971)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Relative Gorenstein Trace Duality and Iwanaga–Gorenstein Structure of Nodal Algebras

`PaperLib.RingTheory.LocalRing.Node.Gorenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Node/Gorenstein.lean) · 64 public theorems · 28 definitions · 1,088 lines

Building on `TauCeti.NodeAlgebra`, `TauCeti.IsIwanagaGorenstein`, `Algebra.IsGorenstein`, `Algebra.IsGorensteinTrace`, and `IsLocalRing.IsGorensteinArtin`, this module establishes: (1) the `R[X]`-algebra structure `X ↦ coord a 0 + coord a 1`, rank-`2` basis `(1, coord a 0)`, relative Frobenius trace `PaperLib.NodeAlgebra.relativeTrace`, Gram matrix `Matrix.of ![![0, 1], ![1, X]]` of determinant `-1`, dual basis `(-coord a 1, 1)`, self-duality, and `Algebra.IsGorenstein`; (2) `PaperLib.IsRegularLocalRing.isIwanagaGorenstein` and global/local Iwanaga–Gorensteinness of `NodeAlgebra R a` over polynomial bases, fields, regular rings, and thick DVR nodes; and (3) `2`-dimensional regular local plane-curve nodes versus `PaperLib.SpatialTripleNode K`, a `1`-dimensional reduced Cohen–Macaulay local ring that is not Iwanaga–Gorenstein.

**Main declarations**

- `PaperLib.NodeAlgebra.sumPolyAlgebra`, `PaperLib.NodeAlgebra.adjoinRootSumAlgEquiv`, `PaperLib.NodeAlgebra.sumPolyBasis`, `PaperLib.NodeAlgebra.relativeTrace`, `PaperLib.NodeAlgebra.isGorensteinTrace_relativeTrace`, `PaperLib.NodeAlgebra.relativeTraceMatlisEquiv`, `PaperLib.NodeAlgebra.isGorenstein_sumPoly_of_isRegularRing`.
- `PaperLib.IsRegularLocalRing.isIwanagaGorenstein`, `PaperLib.NodeAlgebra.injectiveDimension_eq_one_of_field`, `PaperLib.NodeAlgebra.isIwanagaGorenstein_localization_atPrime`, `PaperLib.NodeAlgebra.isIwanagaGorenstein_of_isRegularRing`, `PaperLib.NodeAlgebra.isIwanagaGorenstein_localization_origin_of_irreducible`.
- `PaperLib.IsRegularLocalRing.isIwanagaGorenstein_quotient_of_ringKrullDim_eq_two`, `PaperLib.SpatialTripleNode`, `PaperLib.SpatialTripleNode.quotParamAlgEquiv`, `PaperLib.SpatialTripleNode.isCohenMacaulay`, `PaperLib.SpatialTripleNode.ringKrullDim_eq_one`, `PaperLib.SpatialTripleNode.not_isIwanagaGorenstein`.

**Literature-linked results**

- *theorem, exact match* — Proves Gorensteinness of planar nodal algebras and hypersurface quotients of regular local rings via trace nondegeneracy, and proves that `SpatialTripleNode` is Cohen–Macaulay of socle length 2 and hence not Gorenstein. (9 declarations; Bass 1963; Bruns & Herzog 1998; Iwanaga 1979; Iwanaga 1980)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bass 1963](https://doi.org/10.1007/bf01112819), *On the ubiquity of Gorenstein rings*; [Iwanaga 1979](https://doi.org/10.1080/00927877908822356), *On rings with finite self-injective dimension*; [Iwanaga 1980](https://doi.org/10.21099/tkbjm/1496158797), *On rings with finite self-injective dimension II*


### Monomial `ℤ`-Basis, Internal `ℤ`-Grading, Laurent Charts, and Permanence of `NodeAlgebra`

`PaperLib.RingTheory.LocalRing.Node.MonomialBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Node/MonomialBasis.lean) · 81 public theorems · 24 definitions · 1,136 lines

For a commutative ring `R` and parameter `a : R`, this module develops the signed coordinate monomial basis, constant-term retraction, internal `ℤ`-grading, branch-swap and torus automorphisms, Laurent chart equivalences, and ring-theoretic permanence dichotomies of `TauCeti.NodeAlgebra R a`.

**Main declarations**

- `PaperLib.NodeAlgebra.signedMonomial`, `PaperLib.NodeAlgebra.signedMonomial_mul`, `PaperLib.NodeAlgebra.finsuppEquiv`, `PaperLib.NodeAlgebra.monomialBasis`, `PaperLib.NodeAlgebra.constantTerm`, `PaperLib.NodeAlgebra.universallyInjective_algebraMap`, `PaperLib.NodeAlgebra.algebraMap_injective`, `PaperLib.NodeAlgebra.weightSubmodule`, `PaperLib.NodeAlgebra.gradedAlgebra`, `PaperLib.NodeAlgebra.swapEquiv`, `PaperLib.NodeAlgebra.torusEquiv`, `PaperLib.NodeAlgebra.torusAutHom`.
- `PaperLib.NodeAlgebra.awayCoordZeroLaurentEquiv`, `PaperLib.NodeAlgebra.awayCoordOneLaurentEquiv`, `PaperLib.NodeAlgebra.laurentEquivOfIsUnit`, `PaperLib.NodeAlgebra.map_injective_of_injective`, `PaperLib.NodeAlgebra.isReduced_iff`, `PaperLib.NodeAlgebra.isDomain_iff`, `PaperLib.NodeAlgebra.quotientSpanCoordZeroEquiv`, `PaperLib.NodeAlgebra.quotientSpanCoordOneEquiv`, `PaperLib.NodeAlgebra.minimalPrimes_eq`, `PaperLib.NodeAlgebra.isSeminormal_of_nodeAlgebra`, `PaperLib.NodeAlgebra.isSeminormalIn_branchMap`, `PaperLib.NodeAlgebra.isSeminormal_of_polynomial`, `PaperLib.NodeAlgebra.isSeminormal_of_isIntegrallyClosed_of_finite_minimalPrimes`, `PaperLib.NodeAlgebra.isSeminormal_of_isIntegrallyClosed`, `PaperLib.NodeAlgebra.cuspidalTailSubring`.

**Literature-linked results**

- *theorem, exact match* — Proves universal injectivity, reducedness/domain criteria, minimal prime decomposition, and Swan's seminormality characterization for nodal algebras (with a non-seminormal cuspidal sharpness witness). (8 declarations; Swan 1980; Matsumura 1987; Huneke & Swanson 2006)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Swan 1980](https://doi.org/10.1016/0021-8693(80)90318-x), *On seminormality*


### Northcott–Rees Reductions, Hilbert–Samuel Multiplicity, and the Nodal Tangent Cone

`PaperLib.RingTheory.LocalRing.Node.TangentCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Node/TangentCone.lean) · 74 public theorems · 28 definitions · 1,389 lines

For a local ring `(A, 𝔪)` with residue field `κ = A ⧸ 𝔪` and quadratic nodal presentation `PaperLib.IsLocalRing.IsQuadraticNode x y a b`, we establish `(x) * 𝔪 = 𝔪²`, reduction number and analytic spread `1`, periodicity `𝔪 / 𝔪² ≃ₗ 𝔪 ^ (n + 1) / 𝔪 ^ (n + 2)` of `κ`-rank `2`, colengths `2 * n + 1`, `e₀(𝔪, A) = 2` and `e₁(𝔪, A) = 1`, `TangentConeModel a b ≃ₐ[κ] 𝔪.AssociatedGraded`, `TauCeti.NodeAlgebra κ 0 ≃ₐ[κ] 𝔪.AssociatedGraded`, reducedness and domain dichotomy under `IsUnit (discrim a b 1)`, and `[Nontrivial]` witnesses over `ℚ`.

**Main declarations**

- `PaperLib.Ideal.instModuleResidueFieldGradedPieceMaximalIdeal`, `PaperLib.Ideal.AssociatedGraded.instAlgebraResidueField`, `PaperLib.IsLocalRing.IsQuadraticNode`, `PaperLib.IsLocalRing.exists_isQuadraticNode_of_isUnit_det_hessian`, `PaperLib.IsLocalRing.tangentQuadPoly`, `PaperLib.IsLocalRing.TangentConeModel` (`mk`, `coord`, `lift`, `hom_ext`).
- `PaperLib.IsLocalRing.IsQuadraticNode`: `sq_mem_span_singleton_mul_maximalIdeal`, `span_singleton_mul_maximalIdeal_eq_sq`, `maximalIdeal_pow_succ_eq`, `maximalIdeal_pow_succ_eq_span_pair`, `isReductionOn_span_singleton_maximalIdeal`, `reductionNumberOn_span_singleton_maximalIdeal`, `analyticSpread_maximalIdeal`, `gradedPieceMulPowEquiv`, `gradedPieceOneLinearEquiv`, `gradedPieceOneBasis`, `finrank_gradedPiece_succ`, `length_quotient_maximalIdeal_pow_succ`, `nodalHilbertSeq`, `hasHilbertCoeffs_adicFiltration_maximalIdeal`, `hilbertCoeff_zero_maximalIdeal`, `hilbertCoeff_one_maximalIdeal`, `tangentConeModelEquiv`, `nodeAlgebraZeroEquivAssociatedGraded`, `nodeAlgebraZeroEquivAssociatedGradedOfDiscrim`, `isReduced_associatedGraded`, `isDomain_associatedGraded_iff`, `isDomain_associatedGraded_iff_not_exists_root`; plus `PaperLib.IsLocalRing.finrank_gradedPiece_zero`, `PaperLib.IsLocalRing.length_quotient_maximalIdeal_pow_zero`, `PaperLib.IsLocalRing.analyticSpread_maximalIdeal_of_isUnit_det_hessian`, `PaperLib.IsLocalRing.hilbertCoeff_maximalIdeal_of_isUnit_det_hessian`.
- `PaperLib.IsLocalRing.ratPlaneOrigin`, `PaperLib.IsLocalRing.RatPlaneLocal`, `PaperLib.IsLocalRing.ratPlaneCurveElem`, `PaperLib.IsLocalRing.ratPlaneCurveIdeal`, `PaperLib.IsLocalRing.RatPlaneCurveQuot`, `PaperLib.IsLocalRing.ratPlaneCurvePolyMk`, `PaperLib.IsLocalRing.isQuadraticNode_ratPlaneCurveQuot`, `PaperLib.IsLocalRing.isQuadraticNode_ratSplitNode`, `PaperLib.IsLocalRing.isReduced_associatedGraded_ratSplitNode`, `PaperLib.IsLocalRing.not_isDomain_associatedGraded_ratSplitNode`, `PaperLib.IsLocalRing.isDomain_associatedGraded_ratCircleNode`, `PaperLib.IsLocalRing.not_isQuadraticNode_localization_span_X_rat`, `PaperLib.IsLocalRing.isQuadraticNode_ratCusp`, `PaperLib.IsLocalRing.not_isReduced_associatedGraded_ratCusp`.

**Literature-linked results**

- *theorem, exact match* — Proves principal reduction number 1 and analytic spread 1 of the maximal ideal, Hilbert–Samuel coefficients `e_0 = 2, e_1 = 1`, Hessian nondegeneracy criterion, reducedness/integrality of the tangent cone, and cusp non-reducedness. (10 declarations; Northcott & Rees 1954; Huneke & Swanson 2006; Bruns & Herzog 1998; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Northcott & Rees 1954](https://doi.org/10.1017/s0305004100029194), *Reductions of ideals in local rings*


### Noncommutative Local Rings, Residue Division Rings, and Local Centers

`PaperLib.RingTheory.LocalRing.Noncommutative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Noncommutative.lean) · 53 public theorems · 5 definitions · 786 lines

This module develops the noncommutative theory of associative unital local rings, local ring homomorphisms, functorial residue division rings, and local centers on Mathlib's `IsLocalRing`, `Ring.jacobson`, `TwoSidedIdeal`, `IsLocalHom`, `Subring.center`, and `TauCeti.IsSemiperfectRing`:

1. **Seven-way characterization and unique maximal ideals**: over an arbitrary associative ring `R`, locality (`IsLocalRing R`) is equivalent to additive closure of `nonunits R` under `Nontrivial R`, coincidence `(Ring.jacobson R : Set R) = nonunits R` under `Nontrivial R`, division-ring invertibility of every nonzero class in a nontrivial radical quotient `R ⧸ Ring.jacobson R`, existence of a unique maximal proper left ideal, existence of a unique maximal proper right ideal, and idempotent rigidity (`e = 0 ∨ e = 1`) on a nontrivial semiperfect ring (`IsLocalRing.noncomm_tfae`). When `R` is local, `Ring.jacobson R` is simultaneously the unique maximal proper left ideal, `Ring.jacobson Rᵐᵒᵖ` is the unique maximal proper right ideal, and `(Ring.jacobson R).toTwoSided` is the unique maximal proper two-sided ideal.
2. **Noncommutative local homomorphisms and residue functoriality**: for associative local rings `R` and `S`, unit reflection (`IsLocalHom f`) is equivalent to `f '' J(R) ⊆ J(S)`, `J(R) ≤ J(S).comap f`, and `J(S).comap f = J(R)` (`IsLocalRing.noncomm_local_hom_tfae`). Every surjective ring homomorphism from an associative local ring onto a nontrivial associative ring is automatically a local homomorphism (`IsLocalHom.of_surjective_ring`). Descending local homomorphisms modulo Jacobson radicals yields injective division-ring homomorphisms `IsLocalRing.QuotientJacobson.map` and ring equivalences `IsLocalRing.QuotientJacobson.mapEquiv`.
3. **Locality of the center**: for any associative local ring `R`, the center inclusion `(Subring.center R).subtype` reflects units (`Subring.instIsLocalHomCenterSubtype`), making `Subring.center R` a commutative local ring (`Subring.instIsLocalRingCenter`) with maximal ideal `IsLocalRing.maximalIdeal (Subring.center R) = (Ring.jacobson R).comap (Subring.center R).subtype` and canonical injective field embedding `IsLocalRing.centerResidueToQuotientCenter : IsLocalRing.ResidueField (Subring.center R) →+* Subring.center (R ⧸ Ring.jacobson R)`.
4. **Domain-authentic separation witnesses**: Hamilton's real quaternions `Quaternion ℝ` form a nontrivial genuinely noncommutative local ring whose center is isomorphic to `ℝ`; `2 × 2` rational matrices `Matrix (Fin 2) (Fin 2) ℚ` form a nontrivial semiperfect ring with zero Jacobson radical that fails locality via a nontrivial idempotent; and the zero ring `PUnit` witnesses the necessity of `Nontrivial R` in the semiperfect idempotent criterion.

**Main declarations**

- `DivisionSemiring.instIsLocalRing`: every division semiring (hence every division ring) is a local ring.
- `IsLocalRing.of_isLocalRing_quotient_jacobson`, `IsLocalRing.of_divisionRing_quotient_jacobson`, `IsLocalRing.of_ringEquiv_divisionRing_quotient_jacobson`, `IsLocalRing.instIsSemiperfectRing`, `IsLocalRing.coe_jacobson_eq_nonunits`, `IsLocalRing.instIsMaximalJacobson`, `IsLocalRing.le_jacobson_of_ne_top`, `IsLocalRing.isMaximal_leftIdeal_iff_eq_jacobson`, `IsLocalRing.isMaximal_rightIdeal_iff_eq_jacobson`, `IsLocalRing.existsUnique_isMaximal_leftIdeal`, `IsLocalRing.existsUnique_isMaximal_rightIdeal`, `IsLocalRing.isCoatom_jacobson_toTwoSided`, `IsLocalRing.isCoatom_twoSidedIdeal_iff`, `IsLocalRing.isLocalRing_iff_existsUnique_isMaximal_leftIdeal`, `IsLocalRing.isLocalRing_iff_existsUnique_isMaximal_rightIdeal`, `IsLocalRing.isLocalRing_iff_isSemiperfectRing_and_idempotent`, `IsLocalRing.noncomm_tfae`: seven-way characterization of noncommutative local rings and simultaneous uniqueness of maximal left, right, and two-sided ideals.
- `IsLocalRing.noncomm_local_hom_tfae`, `IsLocalRing.isLocalHom_iff_image_jacobson_subset`, `IsLocalRing.isLocalHom_iff_jacobson_le_comap`, `IsLocalRing.isLocalHom_iff_comap_jacobson_eq`, `IsLocalRing.comap_jacobson_eq_of_isLocalHom`, `IsLocalRing.jacobson_le_comap_of_isLocalHom`, `IsLocalRing.image_jacobson_subset_of_isLocalHom`, `IsLocalHom.of_surjective_ring`, `IsLocalRing.QuotientJacobson.map`, `IsLocalRing.QuotientJacobson.mapEquiv`: noncommutative local homomorphisms, automatic locality of surjections, and functoriality of `R ⧸ Ring.jacobson R`.
- `Subring.instIsLocalHomCenterSubtype`, `Subring.instIsLocalRingCenter`, `Subring.maximalIdeal_center_eq_comap_jacobson`, `Subring.mem_maximalIdeal_center_iff`, `IsLocalRing.centerToQuotientCenter`, `IsLocalRing.centerResidueToQuotientCenter`: locality of `Subring.center R`, contraction formula for `𝔪_{Z(R)}`, and injective residue field map into `Z(R ⧸ Ring.jacobson R)`.
- `Quaternion.mem_center_iff_eq_re`, `Quaternion.centerRingEquiv`, `Quaternion.isLocalRing_real`, `Quaternion.exists_mul_ne_mul_real`, `Quaternion.isLocalRing_center_real`, `Quaternion.nonempty_center_real_ringEquiv`, `IsLocalRing.matrix_fin_two_rat_semiperfect_not_isLocalRing`, `IsLocalRing.punit_semiperfect_idempotent_not_isLocalRing`: nontrivial noncommutative and semiperfect separation witnesses.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Fiber Products of Local Rings, Length Additivity, and Artinian–Noetherian Permanence

`PaperLib.RingTheory.LocalRing.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Pullback.lean) · 72 public theorems · 11 definitions · 800 lines

Given unital ring homomorphisms `f : R →+* T` and `g : S →+* T`, their fiber product `f.pullback g` is the subring `{(r, s) ∈ R × S | f r = g s} ⊆ R × S` with projections `f.pullbackFst g` and `f.pullbackSnd g`. Building on `Mathlib.RingTheory.LocalRing.Pullback` and `TauCeti.RingTheory.LocalRing.Residue`, this module establishes:

1. **Units, locality equivalence, and Jacobson radical**: instances `RingHom.instIsLocalRingPullback`, `AlgHom.instIsLocalHomPullbackFst`, `AlgHom.instIsLocalHomPullbackSnd`, and `AlgHom.instIsLocalRingPullback`; unit reflection (`RingHom.isUnit_pullback_iff_fst`, `RingHom.isUnit_pullback_iff_snd`); two-way locality `IsLocalRing (f.pullback g) ↔ IsLocalRing R` along surjective local `g` (`RingHom.isLocalRing_pullback_iff`); and Jacobson radical preimage formulas (`RingHom.jacobson_pullback_eq_comap_fst`, `RingHom.mem_jacobson_pullback_iff_fst`).
2. **Maximal ideals and residue field isomorphism**: maximal ideal preimages (`RingHom.maximalIdeal_pullback_eq_comap_fst`, `RingHom.mem_maximalIdeal_pullback_iff_fst`, `RingHom.mem_maximalIdeal_pullback_iff_and`) and `RingHom.pullbackResidueFieldEquiv : IsLocalRing.ResidueField (f.pullback g) ≃+* IsLocalRing.ResidueField R` for surjective local `g`.
3. **Kernel equivalences, Jordan–Hölder length additivity, and chain-condition permanence**: `RingHom.kerPullbackFstAddEquiv`, `(f.pullbackSnd g)`-semilinear `RingHom.kerPullbackFstSemilinearMap`, and `AlgHom.kerPullbackFstLinearEquiv`; unconditional `R₀`-module length identities `AlgHom.length_pullback_eq_add_ker` and `AlgHom.length_pullback_add_length_eq` for surjective `g`; and two-way Noetherian/Artinian permanence `RingHom.isNoetherianRing_pullback_iff` and `RingHom.isArtinianRing_pullback_iff` (with local corollaries) when both `f` and `g` are surjective.
4. **Cuspidal gluing and non-surjective permanence failure**: the first-order Taylor quotient `PowerSeries.toDualNumber : R⟦X⟧ →+* R[ε]` and cuspidal subring `PowerSeries.cuspidalSubring R` (`R + X^2 R⟦X⟧`) with `PowerSeries.cuspidalPullbackEquiv`, proving `ℚ ×_{ℚ[ε]} ℚ⟦X⟧` is a local domain that is not a field (witnessed by `(0, X^2)`); and `RatFunc.subspaceToPullbackIdealOrderEmb`, proving `ℚ ×_{ℚ(X)} (ℚ(X)[ε])` is a local ring between Artinian local rings `ℚ` and `ℚ(X)[ε]` with surjective right leg that is neither Noetherian nor Artinian.

**Main declarations**

- `RingHom.instIsLocalRingPullback`, `AlgHom.instIsLocalHomPullbackFst`, `AlgHom.instIsLocalHomPullbackSnd`, `AlgHom.instIsLocalRingPullback`, `RingHom.isUnit_pullback_iff_fst`, `RingHom.isUnit_pullback_iff_snd`, `RingHom.isLocalRing_pullback_iff`, `RingHom.jacobson_pullback_eq_comap_fst`, `RingHom.maximalIdeal_pullback_eq_comap_fst`, `RingHom.mem_maximalIdeal_pullback_iff_and`, `RingHom.pullbackResidueFieldEquiv`.
- `RingHom.kerPullbackFstAddEquiv`, `RingHom.kerPullbackFstSemilinearMap`, `AlgHom.kerPullbackFstLinearEquiv`, `AlgHom.length_pullback_eq_add_ker`, `AlgHom.length_pullback_add_length_eq`, `RingHom.isNoetherianRing_pullback_iff`, `RingHom.isArtinianRing_pullback_iff`, `RingHom.isLocalRing_and_isNoetherianRing_pullback`, `RingHom.isLocalRing_and_isArtinianRing_pullback`.
- `PowerSeries.toDualNumber`, `PowerSeries.cuspidalSubring`, `PowerSeries.cuspidalPullbackEquiv`, `PowerSeries.isLocalRing_cuspidalPullback_rat`, `PowerSeries.isDomain_cuspidalPullback_rat`, `PowerSeries.not_isField_cuspidalPullback_rat`, `RatFunc.dualNumberFstHom`, `RatFunc.subspaceToPullbackIdealOrderEmb`, `RatFunc.isLocalRing_pullback_dualNumber_rat`, `RatFunc.not_isNoetherianRing_pullback_dualNumber_rat`, `RatFunc.not_isArtinianRing_pullback_dualNumber_rat`.

**Sources**: [Fontana 1980](https://doi.org/10.1007/bf01796550), *Topologically defined classes of commutative rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Noncommutative Semilocal Rings and Radical Quotients

`PaperLib.RingTheory.LocalRing.Semilocal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Semilocal/Basic.lean) · 43 public theorems · 5 definitions · 630 lines

Following Bass (1964) and Lam (*A First Course in Noncommutative Rings*, §20), an associative unital ring `R` is **semilocal** (`PaperLib.IsSemilocalRing R`) if its radical quotient `R ⧸ Ring.jacobson R` is a semisimple ring (`IsSemisimpleRing (R ⧸ Ring.jacobson R)`). Because the Jacobson radical has zero image in `R ⧸ Ring.jacobson R` and respects opposite rings, semilocality is equivalent to both left and right Artinianness of `R ⧸ Ring.jacobson R` and over commutative rings recovers finiteness of `MaximalSpectrum R`.

**Main declarations**

- `PaperLib.IsSemilocalRing`, `PaperLib.IsSemilocalRing.isSemisimpleRing_quotient_jacobson`, `PaperLib.isSemilocalRing_iff`, `PaperLib.isSemilocalRing_iff_isArtinianRing_quotient_jacobson`, `PaperLib.IsSemilocalRing.mulOpposite`, `PaperLib.isSemilocalRing_mulOpposite_iff`, `PaperLib.isSemilocalRing_iff_isArtinianRing_mulOpposite_quotient_jacobson`, `PaperLib.isSemilocalRing_tfae`: definition and noncommutative radical-quotient characterizations of semilocal rings.
- `PaperLib.CommRing.quotientJacobsonEquivPiQuotient`, `PaperLib.CommRing.quotientJacobsonEquivPiQuotient_mk`, `PaperLib.CommRing.isSemilocalRing_of_finite_maximalSpectrum`, `PaperLib.CommRing.finite_maximalSpectrum_of_isSemilocalRing`, `PaperLib.CommRing.isSemilocalRing_iff_finite_maximalSpectrum`: Chinese Remainder splitting of `R ⧸ Ring.jacobson R` and equivalence between `PaperLib.IsSemilocalRing R` and `Finite (MaximalSpectrum R)` over commutative rings.
- `PaperLib.IsSemilocalRing.of_subsingleton`, `PaperLib.IsSemilocalRing.of_isLocalRing`, `PaperLib.IsSemilocalRing.of_isSemiprimaryRing`, `PaperLib.IsSemilocalRing.of_isArtinianRing`, `PaperLib.IsSemilocalRing.of_isArtinianRing_mulOpposite`, `PaperLib.IsSemilocalRing.of_isSemisimpleRing`, `PaperLib.IsSemilocalRing.of_isSemiperfectRing`: hierarchy instances and implications.
- `PaperLib.IsSemilocalRing.of_surjective`, `PaperLib.IsSemilocalRing.quotient`, `PaperLib.RingEquiv.quotientJacobson`, `PaperLib.RingEquiv.isSemilocalRing`, `PaperLib.RingEquiv.isSemilocalRing_iff`, `PaperLib.Ring.mem_jacobson_prod_iff`, `PaperLib.Ring.jacobson_prod`, `PaperLib.Ring.quotientJacobsonProdHom`, `PaperLib.Ring.quotientJacobsonProdEquiv`, `PaperLib.IsSemilocalRing.prod`, `PaperLib.isSemilocalRing_prod_iff`, `PaperLib.IsSemilocalRing.pi`: quotient, isomorphism, and product permanence.
- `PaperLib.IsSimpleRing.jacobson_eq_bot`, `PaperLib.IsSimpleRing.isSemisimpleRing_of_isSemilocalRing`, `PaperLib.IsSimpleRing.isArtinianRing_of_isSemilocalRing`, `PaperLib.IsSimpleRing.isArtinianRing_mulOpposite_of_isSemilocalRing`, `PaperLib.IsSimpleRing.isLeftGoldieRing_of_isSemilocalRing`, `PaperLib.IsSimpleRing.isRightGoldieRing_of_isSemilocalRing`, `PaperLib.IsSimpleRing.isGoldieRing_of_isSemilocalRing`: Wedderburn–Artin and Goldie collapse on simple semilocal rings.
- `PaperLib.isSemilocalRing_zmod_six`, `PaperLib.isSemilocalRing_and_not_isLocalRing_zmod_six`, `PaperLib.isSemilocalRing_rat_prod_rat`, `PaperLib.isSemilocalRing_and_not_isLocalRing_rat_prod_rat`, `PaperLib.not_isSemilocalRing_int`, `PaperLib.exists_nontrivial_isSemilocalRing_and_not_isLocalRing`, `PaperLib.exists_nontrivial_not_isSemilocalRing`: nontrivial separation witnesses.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Cyclically Presented Modules, Direct Sums, and Annihilator Characterizations

`PaperLib.RingTheory.LocalRing.Semilocal.CyclicallyPresented` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Semilocal/CyclicallyPresented.lean) · 45 public theorems · 6 definitions · 802 lines

A left module `M` over an associative unital ring `R` is **cyclically presented** (`PaperLib.Module.IsCyclicallyPresented R M`) if `M ≃ₗ[R] R ⧸ Ideal.span {a}` for some `a : R`, where `Ideal.span {a}` denotes the cyclic left ideal `R ∙ a`. Building on this fundamental class of finitely presented cyclic modules, this module (`PaperLib.RingTheory.LocalRing.Semilocal.CyclicallyPresented`) develops:

1. **Cyclically presented modules, arbitrary direct sums, and direct summands**:
- `PaperLib.Module.IsCyclicallyPresented`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented`, and `PaperLib.Module.IsSummandOfDirectSumOfCyclicallyPresented`, stated in fixed small universes alongside universe-polymorphic internal (`of_iSupIndep`), external (`of_directSum`), and linear equivalence (`of_linearEquiv`, `_congr`) transport principles.
- Basic closure properties: cyclic quotients `R ⧸ Ideal.span {a}`, `R` itself (`a = 0`), subsingleton modules (`a = 1`), single-element generation and finite generation, free modules, binary products, disjoint suprema and internal complements, Nakayama-type vanishing descent from finite `R`-modules (`subsingleton_of_forall_finite_smul_eq_top`), Kaplansky's support reduction for complemented submodules of direct sums of cyclically presented modules (`isSummandOfDirectSumOfCyclicallyPresented_of_isCompl`), and projective modules.
2. **Annihilator quotients, Schanuel--Evans cancellation, and principal ideal rings**:
- Over a commutative ring `R`, the canonical linear equivalence `PaperLib.Ideal.spanSingletonQuotientAnnihilatorEquiv x : Ideal.span {x} ≃ₗ[R] R ⧸ (Ideal.span {x}).annihilator`.
- Bass stable range one for commutative semilocal rings (`PaperLib.CommRing.hasStableRangeOne_of_isSemilocalRing`), combining radical-quotient Artinianness with Jacobson unit reflection.
- Via Schanuel's lemma in automorphism form and Evans's cancellation theorem, over any commutative ring of Bass stable range one (and hence over any commutative semilocal ring), a principal ideal `Ideal.span {x}` is cyclically presented as an `R`-module if and only if its annihilator `(Ideal.span {x}).annihilator` is a principal ideal (`PaperLib.CommRing` theorems `isCyclicallyPresented_span_singleton_iff_isPrincipal_annihilator_of_hasStableRangeOne` and `isCyclicallyPresented_span_singleton_iff_isPrincipal_annihilator`).
- Over any commutative principal ideal ring (not necessarily a domain), every ideal is cyclically presented (`PaperLib.IsPrincipalIdealRing.isCyclicallyPresented_ideal`).
- Concrete witnesses: `ZMod 6` is cyclically presented over `ℤ` (`PaperLib.Int.isCyclicallyPresented_zmod_six`), whereas the non-principal ideal `(2, X)` in `ℤ[X]` is not cyclically presented (`PaperLib.Polynomial.not_isCyclicallyPresented_span_two_X`).

**Main declarations**

- `PaperLib.Module.IsCyclicallyPresented`, `PaperLib.Module.isCyclicallyPresented_def`, `PaperLib.Module.isCyclicallyPresented_iff`, `PaperLib.Module.IsCyclicallyPresented.of_linearEquiv`, `PaperLib.Module.isCyclicallyPresented_congr`, `PaperLib.Module.isCyclicallyPresented_quotient_span_singleton`, `PaperLib.Module.isCyclicallyPresented_self`, `PaperLib.Module.isCyclicallyPresented_of_subsingleton`, `PaperLib.Module.IsCyclicallyPresented.exists_span_singleton_eq_top`, `PaperLib.Module.IsCyclicallyPresented.fg`, `PaperLib.Module.IsCyclicallyPresented.finite`: cyclically presented left modules and basic properties.
- `PaperLib.Module.IsDirectSumOfCyclicallyPresented`, `PaperLib.Module.isDirectSumOfCyclicallyPresented_def`, `PaperLib.Module.isDirectSumOfCyclicallyPresented_iff`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.of_iSupIndep`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.of_linearEquiv`, `PaperLib.Module.isDirectSumOfCyclicallyPresented_congr`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.of_directSum`, `PaperLib.Module.isDirectSumOfCyclicallyPresented_iff_exists_directSum_quotient`, `PaperLib.Module.IsCyclicallyPresented.isDirectSumOfCyclicallyPresented`, `PaperLib.Module.isDirectSumOfCyclicallyPresented_of_subsingleton`, `PaperLib.Module.isDirectSumOfCyclicallyPresented_of_free`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.prod`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.sup_of_disjoint`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.of_isCompl`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.subsingleton_of_forall_finite_smul_eq_top`: direct sums of cyclically presented modules, closure, and Nakayama descent.
- `PaperLib.Module.IsSummandOfDirectSumOfCyclicallyPresented`, `PaperLib.Module.isSummandOfDirectSumOfCyclicallyPresented_def`, `PaperLib.Module.isSummandOfDirectSumOfCyclicallyPresented_iff`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.isSummandOfDirectSumOfCyclicallyPresented`, `PaperLib.Module.IsDirectSumOfCyclicallyPresented.` `isSummandOfDirectSumOfCyclicallyPresented_of_isCompl`, `PaperLib.Module.IsSummandOfDirectSumOfCyclicallyPresented.of_linearEquiv`, `PaperLib.Module.isSummandOfDirectSumOfCyclicallyPresented_congr`, `PaperLib.Module.IsCyclicallyPresented.isSummandOfDirectSumOfCyclicallyPresented`, `PaperLib.Module.isSummandOfDirectSumOfCyclicallyPresented_of_subsingleton`, `PaperLib.Module.isSummandOfDirectSumOfCyclicallyPresented_of_projective`, `PaperLib.Module.IsSummandOfDirectSumOfCyclicallyPresented.prod`: direct summands of direct sums of cyclically presented modules and Kaplansky support reduction.
- `PaperLib.Ideal.spanSingletonQuotientAnnihilatorEquiv`, `PaperLib.CommRing.hasStableRangeOne_of_isSemilocalRing`, `PaperLib.CommRing.isCyclicallyPresented_span_singleton_of_isPrincipal_annihilator`, `PaperLib.CommRing.` `isCyclicallyPresented_span_singleton_iff_isPrincipal_annihilator_of_hasStableRangeOne`, `PaperLib.CommRing.isCyclicallyPresented_span_singleton_iff_isPrincipal_annihilator`, `PaperLib.IsPrincipalIdealRing.isCyclicallyPresented_ideal`, `PaperLib.IsPrincipalIdealRing.isDirectSumOfCyclicallyPresented_ideal`, `PaperLib.Int.isCyclicallyPresented_zmod_six`, `PaperLib.Polynomial.not_isCyclicallyPresented_span_two_X`: annihilator characterization of cyclically presented principal ideals, PIR consequences, and concrete witnesses.

**Sources**: [Warfield 1970](https://doi.org/10.1090/s0002-9939-1970-0254030-4), *Decomposability of Finitely Presented Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Jacobson 1989, *Basic algebra. II*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Semipotent Rings, Bounded Nilpotency Index, and Beidar's Simple Ring Theorem

`PaperLib.RingTheory.LocalRing.Semilocal.Semipotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Semilocal/Semipotent.lean) · 36 public theorems · 4 definitions · 942 lines

This module (`PaperLib.RingTheory.LocalRing.Semilocal.Semipotent`) develops semipotent rings (`PaperLib.IsSemipotentRing`, also called $I_0$-rings by Nicholson), rings of bounded index of nilpotence (`PaperLib.HasBoundedNilpotencyIndex`), the sharp nilpotency bound $A^n = 0$ for $n \times n$ matrices over arbitrary division rings, the prime-ring orthogonal idempotent bound under bounded nilpotency index, and Beidar's structure theorem proving that every simple semipotent ring of bounded nilpotency index is semisimple, left and right Artinian, and two-sided Goldie:

1. **Semipotent rings (`PaperLib.IsSemipotentRing`)**: right-ideal definition outside the Jacobson radical, equivalence with nonzero right ideals not contained in `Ring.jacobson R`, four-way left-right symmetric `List.TFAE` characterization (`PaperLib.isSemipotentRing_tfae`), opposite-ring and `RingEquiv` invariance, Nicholson's exchange-implies-semipotent theorem (`PaperLib.Ring.IsExchangeRing.isSemipotentRing`) with local, semisimple, semiperfect, and directed-colimit specializations, nonzero idempotents in every nonzero right ideal of a simple semipotent ring, and concrete witnesses on `ℚ`, `Matrix (Fin 2) (Fin 2) ℚ`, and `ℤ`.
2. **Bounded index of nilpotence (`PaperLib.HasBoundedNilpotencyIndex`) and Beidar's theorem**: definition and functoriality (`RingEquiv`, `MulOpposite`, `IsReduced`), nilpotency bound `A ^ n = 0` for nilpotent `n × n` matrices over any division ring (`PaperLib.Matrix.pow_eq_zero_of_isNilpotent`, `PaperLib.Matrix.hasBoundedNilpotencyIndex`), orthogonal-idempotent bounds in prime rings of nilpotency index `≤ n` (`PaperLib.IsPrimeRing.not_exists_orthogonal_idempotents_of_pow_nilpotent_eq_zero`, `PaperLib.IsPrimeRing.le_of_orthogonal_idempotents_of_pow_nilpotent_eq_zero`), Beidar's theorem that every simple semipotent ring of bounded nilpotency index is semisimple, left and right Artinian, and left, right, and two-sided Goldie (`PaperLib.IsSimpleRing.isSemisimpleRing_of_isSemipotentRing_of_hasBoundedNilpotencyIndex`, `PaperLib.IsSimpleRing.isGoldieRing_of_isSemipotentRing_of_hasBoundedNilpotencyIndex`), and sharpness on `DyadicMatrixDirectLimit` (`PaperLib.not_hasBoundedNilpotencyIndex_dyadicMatrixDirectLimit`, `PaperLib.not_isSemisimpleRing_dyadicMatrixDirectLimit`, `PaperLib.not_isArtinianRing_mulOpposite_dyadicMatrixDirectLimit`).

**Main declarations**

- `PaperLib.IsSemipotentRing`, `PaperLib.isSemipotentRing_iff`, `PaperLib.isSemipotentRing_iff_ne_bot_not_subset_jacobson`, `PaperLib.isSemipotentRing_iff_exists_mul_right`, `PaperLib.isSemipotentRing_iff_forall_ideal`, `PaperLib.isSemipotentRing_iff_exists_mul_left`, `PaperLib.isSemipotentRing_tfae`, `PaperLib.isSemipotentRing_mulOpposite_iff`, `PaperLib.RingEquiv.isSemipotentRing`, `PaperLib.RingEquiv.isSemipotentRing_iff`.
- `PaperLib.Ring.IsExchangeRing.isSemipotentRing`, `PaperLib.IsLocalRing.isSemipotentRing`, `PaperLib.IsSemisimpleRing.isSemipotentRing`, `PaperLib.IsSemiperfectRing.isSemipotentRing`, `PaperLib.DirectLimit.instIsExchangeRing`, `PaperLib.IsSimpleRing.exists_ne_zero_isIdempotentElem_of_isSemipotentRing`.
- `PaperLib.isSemipotentRing_rat`, `PaperLib.isSemipotentRing_matrix_two_rat`, `PaperLib.not_isSemipotentRing_int`.
- `PaperLib.HasBoundedNilpotencyIndex`, `PaperLib.hasBoundedNilpotencyIndex_def`, `PaperLib.hasBoundedNilpotencyIndex_iff`, `PaperLib.RingEquiv.hasBoundedNilpotencyIndex`, `PaperLib.RingEquiv.hasBoundedNilpotencyIndex_iff`, `PaperLib.hasBoundedNilpotencyIndex_mulOpposite_iff`, `PaperLib.IsReduced.hasBoundedNilpotencyIndex`.
- `PaperLib.Matrix.pow_eq_zero_of_isNilpotent`, `PaperLib.Matrix.hasBoundedNilpotencyIndex`.
- `PaperLib.IsPrimeRing.not_exists_orthogonal_idempotents_of_pow_nilpotent_eq_zero`, `PaperLib.IsPrimeRing.le_of_orthogonal_idempotents_of_pow_nilpotent_eq_zero`, `PaperLib.IsSimpleRing.isSemisimpleRing_of_isSemipotentRing_of_hasBoundedNilpotencyIndex`, `PaperLib.IsSimpleRing.isArtinianRing_of_isSemipotentRing_of_hasBoundedNilpotencyIndex`, `PaperLib.IsSimpleRing.isArtinianRing_mulOpposite_of_isSemipotentRing_of_hasBoundedNilpotencyIndex`, `PaperLib.IsSimpleRing.isLeftGoldieRing_of_isSemipotentRing_of_hasBoundedNilpotencyIndex`, `PaperLib.IsSimpleRing.isRightGoldieRing_of_isSemipotentRing_of_hasBoundedNilpotencyIndex`, `PaperLib.IsSimpleRing.isGoldieRing_of_isSemipotentRing_of_hasBoundedNilpotencyIndex`, `PaperLib.isSemipotentRing_dyadicMatrixDirectLimit`, `PaperLib.not_hasBoundedNilpotencyIndex_dyadicMatrixDirectLimit`, `PaperLib.not_isSemisimpleRing_dyadicMatrixDirectLimit`, `PaperLib.not_isArtinianRing_mulOpposite_dyadicMatrixDirectLimit`.

**Sources**: [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*


### Nonsingularity of Simple Rings, the Johnson–Lam Criterion, and the Hart–Koh Theorem

`PaperLib.RingTheory.LocalRing.Semilocal.UniformSimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/Semilocal/UniformSimple.lean) · 26 public theorems · 3 definitions · 957 lines

This module (`PaperLib.RingTheory.LocalRing.Semilocal.UniformSimple`) establishes the structural Goldie-theoretic criteria linking simple unital rings, nonsingular modules, uniform submodules, and finite Goldie dimension:

1. **Nonsingularity of simple unital rings**:
- Every simple unital ring $R$ has trivial left and right singular ideals (`PaperLib.IsSimpleRing.isLeftNonsingular`, `PaperLib.IsSimpleRing.isRightNonsingular`), since $Z({}_R R)$ is a two-sided ideal (`Module.instIsTwoSidedSingularSubmoduleSelf`) that cannot contain $1 \in R$.
2. **Johnson–Lam Goldie criterion**:
- Any left (resp. right) nonsingular ring whose regular module has finite Goldie dimension satisfies the ascending chain condition on left (resp. right) annihilator ideals and is therefore a left (resp. right) Goldie ring (`PaperLib.Ring.IsLeftNonsingular.hasLeftAnnihilatorACC_of_hasFiniteGoldieDim`, `PaperLib.Ring.IsLeftNonsingular.isLeftGoldieRing_of_hasFiniteGoldieDim`, `PaperLib.Ring.IsRightNonsingular.hasRightAnnihilatorACC_of_hasFiniteGoldieDim`, `PaperLib.Ring.IsRightNonsingular.isRightGoldieRing_of_hasFiniteGoldieDim`).
3. **Uniform submodules, quantitative finite-sum bounds in nonsingular modules, and the Hart–Koh theorem**:
- Ambient lattice characterization of uniform submodules (`PaperLib.Submodule.isUniform_iff_ne_bot_and_forall_le_inf_ne_bot`), invariance of `Module.uniformDim` and `Module.HasFiniteGoldieDim` along essential monomorphisms (`PaperLib.IsEssential.uniformDim_eq_of_injective`, `PaperLib.IsEssential.hasFiniteGoldieDim_iff_of_injective`), quantitative `+ 1` uniform dimension bound and stability of `Module.HasFiniteGoldieDim` under products with a uniform module (`PaperLib.Module.IsUniform.uniformDim_prod_le_add_one`, `PaperLib.Module.HasFiniteGoldieDim.prod_of_isUniform`), and quantitative subadditivity and finite Goldie dimension of any finite supremum of uniform submodules inside a nonsingular module (`PaperLib.Module.IsNonsingular.uniformDim_sup_le_add_one_of_isUniform`, `PaperLib.Module.IsNonsingular.hasFiniteGoldieDim_sup_of_isUniform`, `PaperLib.Module.IsNonsingular.uniformDim_biSup_le_card_of_isUniform`, `PaperLib.Module.IsNonsingular.hasFiniteGoldieDim_biSup_of_isUniform`).
- **Hart–Koh Theorem**: a simple unital ring containing a uniform left (resp. right) ideal is left (resp. right) Goldie (`PaperLib.IsSimpleRing.isLeftGoldieRing_of_exists_isUniform`, `PaperLib.IsSimpleRing.isRightGoldieRing_of_exists_isUniform`, `PaperLib.IsSimpleRing.isRightGoldieRing_of_exists_uniform_rightIdeal`).
4. **Concrete `[Nontrivial]` witnesses**:
- Existence of uniform left and right ideals on $M_2(\mathbb{Q})$ (`PaperLib.exists_isUniform_leftIdeal_matrix_two_rat`, `PaperLib.exists_isUniform_rightIdeal_matrix_two_rat`) and failure of finite left and right Goldie dimension, the left and right Goldie properties, and existence of uniform left and right ideals in the simple non-Artinian colimit `DyadicMatrixDirectLimit` (`PaperLib.not_hasFiniteGoldieDim_dyadicMatrixDirectLimit`, `PaperLib.not_isLeftGoldieRing_dyadicMatrixDirectLimit`, `PaperLib.not_exists_isUniform_leftIdeal_dyadicMatrixDirectLimit`, `PaperLib.not_hasFiniteGoldieDim_mulOpposite_dyadicMatrixDirectLimit`, `PaperLib.not_isRightGoldieRing_dyadicMatrixDirectLimit`, `PaperLib.not_exists_isUniform_rightIdeal_dyadicMatrixDirectLimit`).

**Main declarations**

- `PaperLib.IsSimpleRing.isLeftNonsingular`, `PaperLib.IsSimpleRing.isRightNonsingular`
- `PaperLib.Ring.IsLeftNonsingular.hasLeftAnnihilatorACC_of_hasFiniteGoldieDim`, `PaperLib.Ring.IsLeftNonsingular.isLeftGoldieRing_of_hasFiniteGoldieDim`, `PaperLib.Ring.IsRightNonsingular.hasRightAnnihilatorACC_of_hasFiniteGoldieDim`, `PaperLib.Ring.IsRightNonsingular.isRightGoldieRing_of_hasFiniteGoldieDim`
- `PaperLib.IsEssential.uniformDim_eq_of_injective`, `PaperLib.IsEssential.hasFiniteGoldieDim_iff_of_injective`, `PaperLib.Submodule.isUniform_iff_ne_bot_and_forall_le_inf_ne_bot`, `PaperLib.Module.IsUniform.uniformDim_prod_le_add_one`, `PaperLib.Module.HasFiniteGoldieDim.prod_of_isUniform`, `PaperLib.Module.IsNonsingular.uniformDim_sup_le_add_one_of_isUniform`, `PaperLib.Module.IsNonsingular.hasFiniteGoldieDim_sup_of_isUniform`, `PaperLib.Module.IsNonsingular.uniformDim_biSup_le_card_of_isUniform`, `PaperLib.Module.IsNonsingular.hasFiniteGoldieDim_biSup_of_isUniform`
- `PaperLib.IsSimpleRing.isLeftGoldieRing_of_exists_isUniform`, `PaperLib.IsSimpleRing.isRightGoldieRing_of_exists_isUniform`, `PaperLib.IsSimpleRing.isRightGoldieRing_of_exists_uniform_rightIdeal`
- `PaperLib.exists_isUniform_leftIdeal_matrix_two_rat`, `PaperLib.exists_isUniform_rightIdeal_matrix_two_rat`, `PaperLib.not_hasFiniteGoldieDim_dyadicMatrixDirectLimit`, `PaperLib.not_isLeftGoldieRing_dyadicMatrixDirectLimit`, `PaperLib.not_exists_isUniform_leftIdeal_dyadicMatrixDirectLimit`, `PaperLib.not_hasFiniteGoldieDim_mulOpposite_dyadicMatrixDirectLimit`, `PaperLib.not_isRightGoldieRing_dyadicMatrixDirectLimit`, `PaperLib.not_exists_isUniform_rightIdeal_dyadicMatrixDirectLimit`

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Johnson 1951](https://doi.org/10.1090/s0002-9939-1951-0045695-9), *The Extended Centralizer of a Ring Over a Module*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Analytic Irreducibility, Dimension Inequality, and Zariski's Subspace Theorem

`PaperLib.RingTheory.LocalRing.ZariskiSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocalRing/ZariskiSubspace.lean) · 35 public theorems · 9 definitions · 1,472 lines

Flags: 2 formalization caveats

This module develops analytic irreducibility for local rings, relative and residual transcendence degrees for extensions of domains and local rings, the dimension inequality for finitely generated algebras over Noetherian domains, and Zariski's subspace theorem, together with concrete `[Nontrivial]` positive and sharpness witnesses (`PowerSeries ℚ ↪ (PowerSeries ℚ)[Y]_{(X, Y)}` and the nodal cubic localization).

**Main declarations**

- `IsLocalRing.IsAnalyticallyIrreducible`, `IsLocalRing.isAnalyticallyIrreducible_def`, `IsLocalRing.isAnalyticallyIrreducible_iff`, `IsLocalRing.IsAnalyticallyIrreducible.isDomain`, `IsLocalRing.isAnalyticallyIrreducible_of_isAdicComplete_of_isDomain`, `IsLocalRing.isAnalyticallyIrreducible_of_ringEquiv`, `IsLocalRing.isAnalyticallyIrreducible_congr`
- `IsLocalRing.relTrdeg`, `IsLocalRing.relTrdeg_def`, `IsLocalRing.relTrdeg_self`, `IsLocalRing.enatRelTrdeg`, `IsLocalRing.enatRelTrdeg_def`, `IsLocalRing.enatRelTrdeg_self`, `IsLocalRing.natRelTrdeg`, `IsLocalRing.natRelTrdeg_def`, `IsLocalRing.natRelTrdeg_self`, `IsLocalRing.HasFiniteRelTrdeg`, `IsLocalRing.hasFiniteRelTrdeg_def`, `IsLocalRing.hasFiniteRelTrdeg_iff`, `IsLocalRing.hasFiniteRelTrdeg_iff_enatRelTrdeg_lt_top`, `IsLocalRing.enatRelTrdeg_eq_natRelTrdeg`, `IsLocalRing.relTrdeg_eq_trdeg_fractionRing`
- `IsLocalRing.resTrdeg`, `IsLocalRing.resTrdeg_def`, `IsLocalRing.resTrdeg_self`, `IsLocalRing.resTrdeg_eq_trdeg_map`, `IsLocalRing.enatResTrdeg`, `IsLocalRing.enatResTrdeg_def`, `IsLocalRing.enatResTrdeg_self`, `IsLocalRing.natResTrdeg`, `IsLocalRing.natResTrdeg_def`, `IsLocalRing.natResTrdeg_self`, `IsLocalRing.enatResTrdeg_eq_natResTrdeg`, `IsLocalRing.fieldRange_residueField_map_subring`, `IsLocalRing.resTrdeg_subring_eq_trdeg_map`
- `Ideal.height_add_trdeg_quotient_le_of_finiteType`, `Ideal.height_add_trdeg_residueField_le_of_finiteType`, `IsLocalRing.ringKrullDim_localization_add_enatResTrdeg_le_of_finiteType`
- `IsLocalRing.isKrullSubspace_of_ringKrullDim_add_eq`, `IsLocalRing.isKrullSubspace_of_natKrullDim_add_eq`, `IsLocalRing.isKrullSubspace_subring_of_ringKrullDim_add_eq`
- `IsLocalRing.exists_nontrivial_isAnalyticallyIrreducible_and_isKrullSubspace_powerSeries_rat`, `IsLocalRing.exists_nontrivial_not_isAnalyticallyIrreducible_and_not_isKrullSubspace`

**Sources**: [Zariski & Samuel 1960](https://doi.org/10.1007/978-3-662-29244-0), *Commutative Algebra, Volume II*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Abhyankar 1956](https://doi.org/10.2307/2372519), *On the Valuations Centered in a Local Domain*


