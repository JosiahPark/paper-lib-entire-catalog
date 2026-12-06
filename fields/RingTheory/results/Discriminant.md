# Discriminant

Area `PaperLib.RingTheory.Discriminant` of DeepMind's PaperLib: 2 modules, 47 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DifferentCodifferentTower/DifferentTowerEuler` | 32 | Trace-Dual Codifferent, Localization and Tower Laws, Quotient Length, and Ramification |
| `TraceStickelberger/TraceDiscriminantStickelberger` | 15 | Trace Discriminants, Stickelberger Congruence, and Separable Criteria |

### Trace-Dual Codifferent, Localization and Tower Laws, Quotient Length, and Ramification

`PaperLib.RingTheory.Discriminant.DifferentCodifferentTower.DifferentTowerEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Discriminant/DifferentCodifferentTower/DifferentTowerEuler.lean) · 32 public theorems · 3 definitions · 775 lines

This module develops the trace-dual codifferent API `PaperLib.RingTheory.Discriminant.traceDualCodifferent`, its principal-different linear equivalences and quotient length formulas, localization and tower laws for the codifferent and Dedekind's different ideal, and ramification index criteria for `differentIdeal A B`, complementing `Mathlib.RingTheory.DedekindDomain.Different` and `TauCeti.RingTheory.DedekindDomain.Different` under standard Lean axioms.

**Main definitions**

- All public definitions and results below live in `namespace PaperLib.RingTheory.Discriminant`:
- `traceDualCodifferent`: the trace-dual codifferent `B* = {x ∈ L | Tr_{L/K}(x B) ⊆ A}` as a fractional ideal `FractionalIdeal B⁰ L`.
- `traceDualCodifferentEquivOfDifferentSpan`: linear equivalence `B ≃ₗ[B] B*` when `differentIdeal A B` is principal.
- `dedekindDifferentQuotientEquivCodifferent`: quotient equivalence `(B ⧸ 𝔇_{B/A}) ≃ₗ[B] (B* ⧸ B)` when `differentIdeal A B` is principal.

**Main results**

- `traceDualCodifferent_mem_iff`, `traceDualCodifferent_mem_iff_forall_algebraMap`, `traceDualCodifferent_coe`, `traceDualCodifferent_mem_iff_isIntegral`, `traceDualCodifferent_inv_eq_coeIdeal_differentIdeal`, `traceDualCodifferent_mul_coeIdeal_differentIdeal`, `traceDualCodifferent_gal_apply_mem_iff`, `traceDualCodifferent_dual_eq_mul_inv`: duality, Galois invariance, and inverse-different characterizations of `traceDualCodifferent`.
- `traceDualCodifferent_localization_submodule`, `traceDualCodifferent_localization_fractional`, `dedekindDifferent_localization`: localization compatibility for the codifferent and different.
- `traceDualCodifferent_tower`, `dedekindDifferent_tower_multiplicity_of_liesOver`: tower law for the codifferent and nonzero-prime multiplicity tower formula for the different.
- `traceDualCodifferent_length_quotient_eq_differentIdeal`, `traceDualCodifferent_length_quotient_eq_multiplicity_mul_finrank`: `A`-module length equalities for `B* ⧸ B`.
- `ramification_differentIdeal_dvd_iff_one_lt_ramificationIdx_of_isSeparable`, `ramification_differentIdeal_dvd_iff_one_lt_ramificationIdx_of_finite`, `ramification_differentIdeal_dvd_iff_one_lt_ramificationIdx_of_moduleFinite_int`, `ramification_differentIdeal_dvd_iff_one_lt_ramificationIdx_of_charZero`, `ramification_differentIdeal_dvd_iff_one_lt_ramificationIdx`, `ramification_differentIdeal_pow_sub_one_dvd`: ramification index divisibility criteria and lower bound for `differentIdeal A B`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Serre 1968, *Corps locaux*


### Trace Discriminants, Stickelberger Congruence, and Separable Criteria

`PaperLib.RingTheory.Discriminant.TraceStickelberger.TraceDiscriminantStickelberger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Discriminant/TraceStickelberger/TraceDiscriminantStickelberger.lean) · 15 public theorems · 2 definitions · 603 lines

This module develops properties of the trace discriminant `Algebra.discr R b` for finite free commutative algebras over a commutative ring `R`, complementing `Mathlib.RingTheory.Discriminant` and `TauCeti.RingTheory.Etale.Discriminant` under standard Lean axioms.

**Main results**

- `PaperLib.RingTheory.Discriminant.traceDiscriminant_basisChange_mulSq`, `PaperLib.RingTheory.Discriminant.traceDiscriminant_basisChange_exists_unitSq`, and `PaperLib.RingTheory.Discriminant.traceDiscriminant_basisChange_isUnit_iff`: basis-change transformation law, unit-square relation between bases, and basis invariance of invertibility.
- `PaperLib.RingTheory.Discriminant.traceDiscriminant_baseChange`, `PaperLib.RingTheory.Discriminant.traceDiscriminant_prod_eq_mul`, and `PaperLib.RingTheory.Discriminant.traceDiscriminant_pi_eq_prod`: compatibility of the trace discriminant with `Module.Basis.baseChange` and finite direct products.
- `PaperLib.RingTheory.Discriminant.polyDiscr_monic_splits_eq_vandermonde_sq`, `PaperLib.RingTheory.Discriminant.traceDiscriminant_powerBasis_eq_normDeriv`, `PaperLib.RingTheory.Discriminant.algebraMap_traceDiscriminant_powerBasis_eq_vandermonde_sq`, and `PaperLib.RingTheory.Discriminant.discriminant_vandermonde_eq_resultantDeriv`: exact identities relating the power-basis trace discriminant to the signed norm of the derivative of the minimal polynomial, the polynomial discriminant, the signed resultant with its derivative, and the squared Vandermonde determinant.
- `PaperLib.RingTheory.Discriminant.isSeparable_iff_isUnit_traceDiscriminant`: a finite field extension `L / K` is separable if and only if the trace discriminant of any `K`-basis is a unit.
- `PaperLib.RingTheory.Discriminant.det_sq_eq_detp_add_sq_sub_four_mul` and `PaperLib.RingTheory.Discriminant.stickelberger_intDiscriminant_modFour`: algebraic even/odd determinant-splitting identity via `Matrix.detp` and Stickelberger's congruence `Algebra.discr ℤ b % 4 = 0 ∨ Algebra.discr ℤ b % 4 = 1` for every finite free commutative `ℤ`-algebra.
- `PaperLib.RingTheory.Discriminant.traceDiscriminant_dualNumber` and `PaperLib.RingTheory.Discriminant.not_etale_dualNumber`: vanishing of the trace discriminant of `DualNumber R` and failure of étaleness over every nontrivial commutative ring `R`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


