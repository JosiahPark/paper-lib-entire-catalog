# Delta Ring

Area `PaperLib.RingTheory.DeltaRing` of DeepMind's PaperLib: 5 modules, 334 public theorems, 72 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Constructions` | 83 | Categorical and Ring-Theoretic Constructions on `δ`-Rings |
| `DualNumber` | 62 | `δ`-Ring Structures on Dual Numbers and `p`-Torsion Square-Zero Extensions |
| `Localization` | 49 | Rank-One Elements, Idempotent Rigidity, and Localization of `δ`-Rings |
| `PDerivation` | 88 | Joyal–Buium Relative `p`-Derivations and `δ`-Ring Equivalence |
| `TruncatedLift` | 52 | Truncated Frobenius Lifts Modulo `p^2` and Ramification Obstructions |

### Categorical and Ring-Theoretic Constructions on `δ`-Rings

`PaperLib.RingTheory.DeltaRing.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DeltaRing/Constructions.lean) · 83 public theorems · 23 definitions · 1,089 lines

Transport of `δ`-ring structures along ring equivalences, binary and arbitrary products of `δ`-rings, `δ`-ring structures on commutative `ℚ`-algebras and on `ℚ`, `δ`-subrings, `δ`-ideals (including `δ`-ideal generation), quotient `δ`-rings, and the first isomorphism theorem for `δ`-rings.

**Main declarations**

- `DeltaRing.transport`, `DeltaRing.transport_def`, `DeltaRing.map_delta_ringEquiv_iff_eq_transport`, `DeltaRingEquiv.ofTransport`, `DeltaRingEquiv.exists_toRingEquiv_eq_iff_eq_transport`: transport of `DeltaRing p` along `A ≃+* B` and characterization of `δ`-ring equivalences.
- `DeltaRing.instProd`, `DeltaRingHom.fst`, `DeltaRingHom.snd`, `DeltaRingHom.prod`, `DeltaRingHom.prodEquiv`: binary products of `δ`-rings and their universal property.
- `DeltaRing.instPi`, `DeltaRingHom.proj`, `DeltaRingHom.pi`, `DeltaRingHom.piEquiv`: indexed products of `δ`-rings and their universal property.
- `DeltaRing.ofRatAlgebraEnd`, `DeltaRing.equivRatAlgebraEnd`, `DeltaRing.instRat`, `DeltaRing.instUniqueRat`, `DeltaRingHom.intCastRat`, `DeltaRingHom.intCastRat_injective`: classification of `δ`-ring structures on `ℚ`-algebras by ring endomorphisms, unique `δ`-ring structure on `ℚ`, and injective canonical morphism `ℤ →δ[p] ℚ`.
- `Subring.IsDeltaSubring`, `Subring.instDeltaRing`, `Subring.eq_instDeltaRing`, `Subring.subtypeDeltaRingHom`: `δ`-subrings, lattice and morphism closures, and unique induced subring `δ`-structures.
- `Ideal.IsDeltaIdeal`, `Ideal.isDeltaIdeal_sInf`, `Ideal.deltaIdealSpan`, `Ideal.instIsDeltaIdealSpan`, `Ideal.deltaIdealSpan_le_iff`, `Ideal.Quotient.instDeltaRing`, `Ideal.Quotient.eq_instDeltaRing`, `Ideal.Quotient.mkDeltaRingHom`, `Ideal.Quotient.liftDeltaRingHom`, `Ideal.Quotient.liftDeltaRingHomEquiv`, `Ideal.Quotient.liftSpanDeltaRingHomEquiv`, `DeltaRingHom.quotientKerEquivRange`, `Ideal.not_isDeltaIdeal_span_p_int`: `δ`-ideals, closure under infima and suprema, generated `δ`-ideals, unique quotient `δ`-rings, universal quotient lifting, and the first isomorphism theorem.

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*


### `δ`-Ring Structures on Dual Numbers and `p`-Torsion Square-Zero Extensions

`PaperLib.RingTheory.DeltaRing.DualNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DeltaRing/DualNumber.lean) · 62 public theorems · 15 definitions · 858 lines

For a commutative ring `R`, the dual numbers `DualNumber R` (`R[ε] = TrivSqZeroExt R R`) carry explicit `δ`-ring lifts of `DeltaRing p R` controlled by the `n`-th power formula and the first-order Taylor expansion of the `p`-adic addition carry polynomial `DeltaRing.carry`.

**Main declarations**

- `DualNumber.pow_eq_inl_add_inr`, `DeltaRing.carry_dualNumber_fst`, `DeltaRing.carry_dualNumber_snd`.
- `DualNumber.scaleSndAlgHom`, `DualNumber.scaleSndAlgHom_zero`, `DualNumber.scaleSndAlgHom_comp`, `DualNumber.scaleSndAlgHom_eq_trivSqZeroExt_map`, `DualNumber.mapRingHom`, `DualNumber.mapRingHom_id`, `DualNumber.mapRingHom_comp`.
- `DeltaRing.dualNumberTrivial`, `DeltaRing.delta_dualNumberTrivial`, `DeltaRing.frobeniusLift_dualNumberTrivial`, `DeltaRing.dualNumberInlDeltaRingHom`, `DeltaRing.dualNumberFstDeltaRingHom`, `DeltaRing.dualNumberScaleTrivialDeltaRingHom`, `DeltaRing.dualNumberMapTrivialDeltaRingHom`.
- `DeltaRing.dualNumberParam`, `DeltaRing.delta_dualNumberParam`, `DeltaRing.frobeniusLift_dualNumberParam`, `DeltaRing.dualNumberParam_eq_iff`, `DeltaRing.dualNumberParamInlDeltaRingHom`, `DeltaRing.dualNumberParamFstDeltaRingHom`, `DeltaRing.dualNumberParamScaleDeltaRingHom`, `DeltaRing.dualNumberIntTwoZero`, `DeltaRing.dualNumberIntTwoOne`.
- `DeltaRing.trivSqZeroExtIntZMod`, `DeltaRing.delta_trivSqZeroExtIntZMod`, `DeltaRing.frobeniusLift_trivSqZeroExtIntZMod`, `DeltaRing.trivSqZeroExtIntZMod_eq_iff`, `DeltaRing.exists_ne_deltaRing_eq_frobeniusLift`.

**Sources**: [Buium 2017](https://doi.org/10.1090/surv/222), *Foundations of Arithmetic Differential Geometry*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*; [Borger 2010](https://doi.org/10.1007/s00208-010-0608-1), *The basic geometry of Witt vectors. II: Spaces*


### Rank-One Elements, Idempotent Rigidity, and Localization of `δ`-Rings

`PaperLib.RingTheory.DeltaRing.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DeltaRing/Localization.lean) · 49 public theorems · 15 definitions · 878 lines

Rank-one (`δ`-constant) elements, rigidity of idempotents when `p` lies in the Jacobson radical (together with a sharpness counterexample on `ℚ × ℚ`), the explicit `p`-derivation and Frobenius formulas on unit inverses and fractions, the unit criterion in `W₂(B)`, and universal localization of `δ`-rings together with its universal mapping property.

**Main declarations**

- `TruncatedWittVector.constantCoeff`, `TruncatedWittVector.map`: zeroth-coordinate projection and functorial ring homomorphism on `TruncatedWittVector p n`.
- `DeltaRing.IsDeltaConstant`, `DeltaRing.rankOneSubmonoid`, `DeltaRing.IsDeltaConstant.iterate_frobeniusLift_eq_pow_pow`: `δ`-constant (rank-one) elements, their multiplicative submonoid, and iterated Frobenius powers.
- `DeltaRing.delta_eq_zero_of_isIdempotentElem`, `DeltaRing.frobeniusLift_eq_self_of_isIdempotentElem`, `DeltaRing.prodSwapRat`, `DeltaRing.frobeniusLift_prodSwapRat`, `DeltaRing.exists_isIdempotentElem_delta_ne_zero`: idempotent rigidity over `p ∈ J(A)` and its sharpness when `p` is invertible.
- `DeltaRing.isUnit_frobeniusLift_units`, `DeltaRing.frobeniusLift_units_inv`, `DeltaRing.delta_units_inv`, `DeltaRing.delta_mul_units_inv`: Frobenius and `p`-derivation formulas on unit inverses and fractions.
- `DeltaRing.wittTwoGhostOneHom`, `DeltaRing.wittTwoUnit`, `DeltaRing.wittTwo_isUnit_iff`: first ghost homomorphism and unit criterion on `TruncatedWittVector p 2 B`.
- `DeltaRing.ofIsLocalization`, `DeltaRing.algebraMapDeltaRingHom`, `DeltaRing.delta_mk'`, `DeltaRing.frobeniusLift_mk'`, `DeltaRing.liftDeltaRingHom`, `DeltaRing.liftDeltaRingHomEquiv`, `DeltaRing.eq_of_isLocalization`, `DeltaRing.ofIsLocalizationMapsTo`, `DeltaRing.ofIsLocalizationRankOne`, `DeltaRing.ofIsLocalizationJacobson`, `DeltaRing.localizationAtPrime`: unique `δ`-ring structure and universal mapping property on localizations where `φ(S)` maps to units, together with rank-one, Jacobson, and prime specializations.

**Sources**: [Buium 2017](https://doi.org/10.1090/surv/222), *Foundations of Arithmetic Differential Geometry*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Commelin & Lewis 2021](https://doi.org/10.1145/3437992.3439919), *Formalizing the Ring of Witt Vectors*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Joyal–Buium Relative `p`-Derivations and `δ`-Ring Equivalence

`PaperLib.RingTheory.DeltaRing.PDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DeltaRing/PDerivation.lean) · 88 public theorems · 12 definitions · 913 lines

Given commutative rings `A` and `B`, a ring homomorphism `f : A →+* B`, and `p : ℕ`, a relative Joyal–Buium `p`-derivation along `f` (`PDerivation p f`) is a map `D : A → B` satisfying `D 0 = 0`, `D 1 = 0`, `D (a + b) = D a + D b - DeltaRing.carry p (f a) (f b)`, and the relative `p`-Leibniz law `D (a * b) = f a ^ p * D b + f b ^ p * D a + (p : B) * D a * D b`.

**Main declarations**

- `DeltaRing.carry_eq_sum_Ico`, `DeltaRing.carry_zero_p`, `DeltaRing.carry_one`, `DeltaRing.carry_two`, `DeltaRing.carry_three`, `DeltaRing.mul_choose_div_self`, `DeltaRing.carry_neg_self_of_odd`, `DeltaRing.carry_two_neg_self`, `DeltaRing.dvd_iterate_pow_add_mul_sub_pow`, `DeltaRing.dvd_iterate_frobeniusLift_sub_pow`.
- `PDerivation`, `PDerivation.map_add_add_carry`, `PDerivation.map_neg`, `PDerivation.map_sub`, `PDerivation.map_sub_eq_add_carry`.
- `PDerivation.attachedFrobenius`, `PDerivation.attachedPhi`, `PDerivation.mul_map_mul`, `PDerivation.mul_apply_mul`, `PDerivation.mul_apply_add_add_pow_sub`, `PDerivation.dvd_pow_sub_self`, `PDerivation.int_dvd_sub_pow`, `PDerivation.apply_natCast`, `PDerivation.apply_intCast`, `PDerivation.apply_natCast_p`, `PDerivation.subsingleton_codomain_of_natCast_eq_zero`, `PDerivation.subsingleton_of_natCast_eq_zero`.
- `PDerivation.comp`, `PDerivation.map`, `PDerivation.congrRingEquiv`, `PDerivation.congrId`, `PDerivation.attachedFrobenius_congrId`, `PDerivation.attachedPhi_congrId`, `PDerivation.eq_of_isSMulRegular`, `PDerivation.ofFrobeniusLift`.
- `DeltaRing.equivPDerivation`, `DeltaRing.forall_mem_compatSubring_iff_pDerivation`, `DeltaRing.compatSubring_eq_top_iff_pDerivation`, `DeltaRing.map_delta_iff_map_frobeniusLift`, `DeltaRing.instUniqueInt`, `PDerivation.instUniqueInt`, `DeltaRing.delta_int_natCast_p_lt_zero`, `DeltaRing.delta_int_two_lt_zero`, `DeltaRingHom.ofInt`, `DeltaRingHom.instUniqueFromInt`, `PDerivation.intPDerivation`, `PDerivation.not_exists_pDerivation_int_coe_eq_zero`, `PDerivation.intToZModPDerivation`.

**Sources**: [Buium 2017](https://doi.org/10.1090/surv/222), *Foundations of Arithmetic Differential Geometry*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*; [Commelin & Lewis 2021](https://doi.org/10.1145/3437992.3439919), *Formalizing the Ring of Witt Vectors*


### Truncated Frobenius Lifts Modulo `p^2` and Ramification Obstructions

`PaperLib.RingTheory.DeltaRing.TruncatedLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DeltaRing/TruncatedLift.lean) · 52 public theorems · 7 definitions · 892 lines

In mixed-characteristic commutative algebra and prismatic cohomology, a `δ`-ring structure on a `p`-torsion-free ring `R` requires a global Frobenius lift `R →+* R`, whereas lifting Frobenius merely modulo `p^2` (`R →+* R ⧸ (p^2)`) corresponds to a relative Joyal–Buium `p`-derivation into `R ⧸ (p)`. This file develops the theory of truncated Frobenius lifts modulo `p^2`, their equivalence with `p`-derivations modulo `p` over `p`-torsion-free rings, and the universal ramification obstruction showing that no ring containing a `p`-ramified uniformizer `π^e` (`e ≥ 2`) admits a Frobenius lift modulo `p^2`, a `p`-derivation modulo `p`, or a `δ`-ring structure.

**Main declarations**

- `DeltaRing.q₂₁`, `DeltaRing.q₂₁_def`, `DeltaRing.q₂₁_mk`, `DeltaRing.q₂₁_comp_mk`, `DeltaRing.q₂₁_surjective`: canonical quotient projection `R ⧸ (p^2) →+* R ⧸ (p)`.
- `DeltaRing.mulP`, `DeltaRing.mulP_mk`, `DeltaRing.mulP_mul_mulP`, `DeltaRing.q₂₁_mulP`, `DeltaRing.mul_mulP`, `DeltaRing.mulP_mul`, `DeltaRing.q₂₁_eq_zero_iff_exists_mulP`, `DeltaRing.mulP_injective_of_isSMulRegular`: multiplication-by-`p` additive map `R ⧸ (p) →+ R ⧸ (p^2)` and its square-zero module properties.
- `DeltaRing.IsFrobeniusLiftModSq`, `DeltaRing.isFrobeniusLiftModSq_def`, `DeltaRing.isFrobeniusLiftModSq_iff_sub_mem_span_p`, `DeltaRing.isFrobeniusLiftModSq_iff_exists_mulP`, `DeltaRing.frobeniusLiftModSq`, `DeltaRing.isFrobeniusLiftModSq_frobeniusLiftModSq`: predicate for truncated Frobenius lifts `R →+* R ⧸ (p^2)` and canonical realization from any `DeltaRing p R`.
- `PDerivation.toFrobeniusLiftModSq`, `PDerivation.isFrobeniusLiftModSq_toFrobeniusLiftModSq`, `PDerivation.ofFrobeniusLiftModSq`, `DeltaRing.equivPDerivationModP`: correspondence and `p`-torsion-free bijection between truncated Frobenius lifts modulo `p^2` and `PDerivation p (Ideal.Quotient.mk (Ideal.span {(p : R)}))`.
- `DeltaRing.sq_dvd_natCast_of_isFrobeniusLiftModSq_of_mem`, `DeltaRing.sq_dvd_natCast_of_isFrobeniusLiftModSq`, `DeltaRing.sq_dvd_natCast_of_isFrobeniusLiftModSq_of_associated`, `DeltaRing.isUnit_natCast_of_isFrobeniusLiftModSq`, `DeltaRing.isUnit_natCast_of_pDerivation_modP_of_ramified`, `DeltaRing.subsingleton_of_pDerivation_modP_of_ramified`, `DeltaRing.isUnit_natCast_of_deltaRing_of_ramified`, `DeltaRing.subsingleton_of_deltaRing_of_ramified`, `DeltaRing.not_isFrobeniusLiftModSq_of_ramified`, `DeltaRing.isEmpty_frobLiftModSq_of_ramified`, `DeltaRing.isEmpty_pDerivation_modP_of_ramified`, `DeltaRing.isEmpty_deltaRing_of_ramified`, `DeltaRing.isEmpty_frobLiftModSq_of_dvr_ramified`, `DeltaRing.isEmpty_pDerivation_modP_of_dvr_ramified`, `DeltaRing.isEmpty_deltaRing_of_dvr_ramified`: universal ramification obstruction theorem, torsion-free-free `p`-derivation/completeness corollaries, and discrete valuation ring specializations.
- `DeltaRing.exists_isFrobeniusLiftModSq_int`, `DeltaRing.exists_not_isFrobeniusLiftModSq_polynomial`, `DeltaRing.isEmpty_frobLiftModSq_adjoinRoot_X_sq_sub_p`, `DeltaRing.isEmpty_pDerivation_modP_adjoinRoot_X_sq_sub_p`, `DeltaRing.isEmpty_deltaRing_adjoinRoot_X_sq_sub_p`: nontrivial positive witness on `ℤ`, non-tautology witness on `ℤ[X]`, and nontrivial ramified negative witness on `ℤ[√p]`.

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*


