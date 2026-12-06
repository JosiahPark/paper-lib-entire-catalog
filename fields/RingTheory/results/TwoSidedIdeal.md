# Two Sided Ideal

Area `PaperLib.RingTheory.TwoSidedIdeal` of DeepMind's PaperLib: 13 modules, 571 public theorems, 89 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Commuting` | 24 | Rings with Commuting Ideals, Noncommutative CRT Equivalences, and Comaximal Ideal Products |
| `ExtendedCentroid` | 29 | The Extended Centroid and Martindale's Linear Independence Theorem |
| `Isomorphism` | 75 | Modularity, Correspondence, Isomorphism Theorems, Noncommutative CRT, and Maximal Ideals |
| `Martindale` | 16 | Martindale's Additivity Theorem for Multiplicative Bijections |
| `MaxLeftQuotient` | 34 | Dense Left Ideals and the Utumi Maximal Left Ring of Quotients |
| `MinimalPrime` | 79 | Minimal Prime Two-Sided Ideals, Irredundant Decompositions, and Semiprime Annihilators |
| `Mul` | 69 | Multiplication, Residuated Quantales, and Matrix Compatibility of Two-Sided Ideals |
| `Prime` | 54 | Noncommutative Prime, Completely Prime, and Semiprime Two-Sided Ideals |
| `PrimeRadical` | 34 | Noncommutative `m`-Systems and the Baer–McCoy Prime Radical |
| `PrimeSpectrum` | 64 | The Noncommutative Prime Spectrum and Hull–Kernel Topology |
| `Primitive` | 37 | Left and Right Primitive Two-Sided Ideals of Non-Unital Rings |
| `QuasiDuo` | 18 | Yu's Characterization, Permanence, and Radical Reducedness for Quasi-Duo Rings |
| `Subdirect` | 38 | Subdirect Products of Rings, Birkhoff's Criterion, and Jacobson's $x^p = x$ Theorem |

### Rings with Commuting Ideals, Noncommutative CRT Equivalences, and Comaximal Ideal Products

`PaperLib.RingTheory.TwoSidedIdeal.Commuting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/Commuting.lean) · 24 public theorems · 3 definitions · 648 lines

This module develops the theory of **rings with commuting ideals** (CI-rings), proves the four-way TFAE characterization of the noncommutative Chinese Remainder Theorem, and establishes finite comaximal product-equals-intersection laws and quotient-by-product ring isomorphisms in CI-rings, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Ring.IsCommutingIdealRing`: typeclass for (possibly non-unital, possibly non-associative) rings whose two-sided ideals commute under ideal multiplication (`I * J = J * I`).
- `TwoSidedIdeal.quotientFinProdRingEquivPi`, `TwoSidedIdeal.quotientNoncommProdRingEquivPi`: quotient-by-product Chinese Remainder Theorem ring isomorphisms over finite CI-ring ideal families.

**Main results**

- `Ring.isCommutingIdealRing_def`, `Ring.isCommutingIdealRing_iff`, `Ring.instIsCommutingIdealRingOfCommRing`, `Ring.instIsCommutingIdealRingOfIsSimpleRing`, `Ring.instIsCommutingIdealRingMulOpposite`, `Ring.isCommutingIdealRing_mulOpposite_iff`, `Ring.isCommutingIdealRing_of_surjective`, `Ring.isCommutingIdealRing_iff_of_ringEquiv`, `TwoSidedIdeal.mul_comm_of_isCommutingIdealRing`, `TwoSidedIdeal.commute_of_isCommutingIdealRing`, `TwoSidedIdeal.pairwise_commute_of_isCommutingIdealRing`, `TwoSidedIdeal.Quotient.instIsCommutingIdealRing`: characterizations, fundamental instances, opposite invariance, and homomorphic invariance for CI-rings.
- `Prod.instIsCommutingIdealRing`, `Prod.isCommutingIdealRing_iff`, `Pi.instIsCommutingIdealRing`, `Pi.isCommutingIdealRing_iff`, `Matrix.instIsCommutingIdealRing`, `Matrix.isCommutingIdealRing_iff`, `IsIdempotentElem.Corner.instIsCommutingIdealRing`: permanence of CI-rings under finite direct products, matrix rings, and idempotent corners.
- `TwoSidedIdeal.crt_tfae`: four-way TFAE characterization of the noncommutative Chinese Remainder Theorem over arbitrary unital rings.
- `TwoSidedIdeal.listProd_eq_foldr_inf_of_pairwise_sup_eq_top`, `TwoSidedIdeal.listMapProd_eq_iInf_of_pairwise_sup_eq_top`, `TwoSidedIdeal.finProd_eq_iInf_of_pairwise_sup_eq_top`, `TwoSidedIdeal.noncommProd_eq_iInf_of_pairwise_sup_eq_top_of_commute`, `TwoSidedIdeal.noncommProd_eq_iInf_of_pairwise_sup_eq_top`, `TwoSidedIdeal.quotientFinProdRingEquivPi_mk`, `TwoSidedIdeal.quotientFinProdRingEquivPi_mk_apply`, `TwoSidedIdeal.quotientNoncommProdRingEquivPi_mk`, `TwoSidedIdeal.quotientNoncommProdRingEquivPi_mk_apply`: finite comaximal ideal product equals intersection and evaluation laws in CI-rings.
- `Ring.isCommutingIdealRing_matrix_fin_two_int`, `Ring.exists_mul_ne_comm_matrix_fin_two_int`, `Ring.not_isCommutingIdealRing_upperTriangularTwoInt`: concrete witnesses separating CI-rings strictly between commutative rings and general noncommutative rings.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Jacobson 1989, *Basic algebra. II*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### The Extended Centroid and Martindale's Linear Independence Theorem

`PaperLib.RingTheory.TwoSidedIdeal.ExtendedCentroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/ExtendedCentroid.lean) · 29 public theorems · 3 definitions · 1,087 lines

This module defines the extended centroid `Ring.ExtendedCentroid R` of an associative unital ring `R` as the center of its Utumi maximal left ring of quotients `Ring.MaxLeftQuotient R`, proves that `Ring.ExtendedCentroid R` is a field whenever `R` is a prime ring, and establishes the one-sided and full two-sided Martindale–Brešar linear independence theorems over the extended centroid. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Ring.ExtendedCentroid`: the extended centroid `C(R) = Z(MaxLeftQuotient R)` of a ring `R`, equipped with `CommRing` and `Algebra (ExtendedCentroid R) (MaxLeftQuotient R)` instances.
- `Ring.ExtendedCentroid.equivCenter`: the canonical ring isomorphism `ExtendedCentroid R ≃+* Subring.center (MaxLeftQuotient R)`.
- `Ring.ExtendedCentroid.centerHom`: the canonical injective ring embedding `Subring.center R →+* ExtendedCentroid R`.

**Main results**

- `Ring.ExtendedCentroid.isField`, `Ring.ExtendedCentroid.instFieldExtendedCentroid`: the extended centroid of a prime ring is a field.
- `Ring.ExtendedCentroid.eq_zero_of_sum_mul_coeHom_mul_eq_zero_of_linearIndependent_right`, `Ring.ExtendedCentroid.eq_zero_of_sum_mul_coeHom_mul_eq_zero_of_linearIndependent_left`: one-sided Martindale linear independence theorems over the extended centroid.
- `Ring.ExtendedCentroid.exists_smul_eq_of_mul_coeHom_mul_eq`, `Ring.ExtendedCentroid.not_linearIndependent_of_mul_coeHom_mul_eq`: two-element proportionality and linear dependence corollaries of Martindale's theorem.
- `Ring.ExtendedCentroid.mem_span_right_of_sum_mul_coeHom_mul_eq_of_linearIndependent_left`, `Ring.ExtendedCentroid.mem_span_left_of_sum_mul_coeHom_mul_eq_of_linearIndependent_right`: full two-sided Martindale–Brešar linear independence theorems.
- `Ring.ExtendedCentroid.exists_smul_eq_matrix_rat`, `Ring.ExtendedCentroid.prod_rat_sharpness_witness`: positive (`M₂(ℚ)`) and sharpness (`ℚ × ℚ`) witnesses illustrating the primality hypothesis.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Martindale 1969](https://doi.org/10.1016/0021-8693(69)90029-5), *Prime rings satisfying a generalized polynomial identity*; [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*


### Modularity, Correspondence, Isomorphism Theorems, Noncommutative CRT, and Maximal Ideals

`PaperLib.RingTheory.TwoSidedIdeal.Isomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/Isomorphism.lean) · 75 public theorems · 22 definitions · 1,020 lines

This module develops the lattice correspondence theory, the three ring isomorphism theorems, the noncommutative Chinese Remainder Theorem, and the theory of maximal two-sided ideals for `TwoSidedIdeal`, building on `Mathlib.RingTheory.TwoSidedIdeal` and `TauCeti.RingTheory.TwoSidedIdeal.Quotient`.

**Main declarations**

- `TwoSidedIdeal.sup_inf_assoc_of_le`, `TwoSidedIdeal.instIsModularLattice`: Dedekind modularity of the lattice of two-sided ideals of a possibly non-unital, possibly non-associative ring.
- `TwoSidedIdeal.coe_map_of_surjective`, `TwoSidedIdeal.map_comap_of_surjective`, `TwoSidedIdeal.comap_map_of_surjective`, `TwoSidedIdeal.correspondenceOrderIsoOfSurjective`, `TwoSidedIdeal.quotientOrderIsoIci`: surjective pushforward–pullback identities and lattice correspondence theorems for two-sided ideals.
- `TwoSidedIdeal.quotientKerEquivRange`, `TwoSidedIdeal.quotientKerEquivOfSurjective`: the First Isomorphism Theorem for non-unital ring homomorphisms.
- `TwoSidedIdeal.toNonUnitalSubring`, `TwoSidedIdeal.supNonUnitalSubring`, `TwoSidedIdeal.quotientComapEquivSupQuotient`, `TwoSidedIdeal.quotientInfEquivSupQuotient`: the Second (Diamond) Isomorphism Theorem for non-unital subrings and two-sided ideals.
- `TwoSidedIdeal.quotientQuotientEquivQuotient`: the computable Third Isomorphism Theorem `(A ⧸ I) ⧸ (J.map (Quotient.mk I)) ≃+* A ⧸ J` for `I ≤ J`.
- `TwoSidedIdeal.sup_biInf_eq_top`, `TwoSidedIdeal.piQuotientMk`, `TwoSidedIdeal.quotientToPi`, `TwoSidedIdeal.quotientInfRingEquivPi`, `TwoSidedIdeal.quotientInfRingEquivProd`, `TwoSidedIdeal.matrixIntModSixEquivProd`: the Noncommutative Chinese Remainder Theorem over arbitrary unital rings and an explicit `2 × 2` integer matrix witness.
- `TwoSidedIdeal.IsMaximal`, `TwoSidedIdeal.isCompactElement_top`, `TwoSidedIdeal.instIsCoatomic`, `TwoSidedIdeal.isMaximal_iff_isSimpleRing_quotient`, `TwoSidedIdeal.exists_le_isMaximal`, `TwoSidedIdeal.exists_isMaximal`, `TwoSidedIdeal.isMaximal_bot_iff_isSimpleRing`, `TwoSidedIdeal.matrix_isMaximal_iff`, `TwoSidedIdeal.isMaximal_iff_asIdeal_isMaximal`: maximal two-sided ideals, compactness of `⊤` and coatomicity, simple quotients, Krull existence, Morita matrix invariance, commutative bridge to `Ideal.IsMaximal`, and nontrivial witnesses.

**Sources**: Jacobson 1974, *Basic algebra. I*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Martindale's Additivity Theorem for Multiplicative Bijections

`PaperLib.RingTheory.TwoSidedIdeal.Martindale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/Martindale.lean) · 16 public theorems · 2 definitions · 458 lines

This module establishes Martindale's additivity theorem (1969) for multiplicative bijections out of associative unital rings possessing a Peirce-nondegenerate idempotent decomposition, together with the prime-ring corollary and concrete matrix and real-algebra witnesses, building on `PaperLib.RingTheory.TwoSidedIdeal.Prime`:

- `Ring.map_add_of_bijective_mul_of_idempotent`: every multiplicative bijection `φ : R → S` from a unital ring `R` onto an associative (possibly non-unital) ring `S` is additive whenever `R` admits an idempotent `e` satisfying the Peirce nondegeneracy conditions `(∀ r : R, x * r * e = 0) → x = 0` and `(∀ r : R, x * r * (1 - e) = 0) → x = 0`.
- `Ring.ringEquivOfBijectiveMulOfIdempotent`: bundled ring isomorphism `R ≃+* S` when `S` is unital, with definitional and `@[simp]` evaluation API.
- `Ring.map_add_of_bijective_mul_of_isPrimeRing` and `Ring.ringEquivOfBijectiveMulOfIsPrimeRing`: corollaries for a unital prime ring `R` containing a nontrivial idempotent `e` (`e ≠ 0`, `e ≠ 1`).
- Concrete positive and sharpness witnesses (`Ring.map_add_of_bijective_mul_matrix_rat`, `Ring.not_map_add_cube_real`, `Ring.not_map_add_cube_prod_real`) over `Matrix (Fin 2) (Fin 2) ℚ`, `ℝ`, and `ℝ × ℝ`.

**Main declarations**

- `Ring.map_add_of_bijective_mul_of_idempotent`, `Ring.ringEquivOfBijectiveMulOfIdempotent`, `Ring.ringEquivOfBijectiveMulOfIdempotent_def`, `Ring.ringEquivOfBijectiveMulOfIdempotent_apply`, `Ring.ringEquivOfBijectiveMulOfIdempotent_symm_apply_apply`, `Ring.apply_ringEquivOfBijectiveMulOfIdempotent_symm_apply`.
- `Ring.map_add_of_bijective_mul_of_isPrimeRing`, `Ring.ringEquivOfBijectiveMulOfIsPrimeRing`, `Ring.ringEquivOfBijectiveMulOfIsPrimeRing_def`, `Ring.ringEquivOfBijectiveMulOfIsPrimeRing_apply`, `Ring.ringEquivOfBijectiveMulOfIsPrimeRing_symm_apply_apply`, `Ring.apply_ringEquivOfBijectiveMulOfIsPrimeRing_symm_apply`.
- `Ring.isPrimeRing_matrix_rat`, `Ring.map_add_of_bijective_mul_matrix_rat`, `Ring.isPrimeRing_real`, `Ring.not_map_add_cube_real`, `Ring.not_isPrimeRing_prod_real`, `Ring.not_map_add_cube_prod_real`.

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Martindale 1969](https://doi.org/10.1090/s0002-9939-1969-0240129-7), *When are Multiplicative Mappings Additive?*


### Dense Left Ideals and the Utumi Maximal Left Ring of Quotients

`PaperLib.RingTheory.TwoSidedIdeal.MaxLeftQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/MaxLeftQuotient.lean) · 34 public theorems · 17 definitions · 766 lines

This module defines dense (rational) left ideals of an associative unital ring `R` and constructs the Utumi maximal left ring of quotients `Ring.MaxLeftQuotient R` using the right-composition convention so that `R` embeds canonically as a ring homomorphism `Ring.MaxLeftQuotient.coeHom`.

**Main declarations**

- `Ideal.IsDense`, `Ideal.isDense_def`, `Ideal.isDense_iff`, `Ideal.isDense_top`, `Ideal.IsDense.mono`, `Ideal.IsDense.inf`, `Ideal.IsDense.comap_mulRight`, `Ideal.IsDense.comap_linearMap`, `Ideal.IsDense.eq_zero_of_forall_mul_eq_zero`, `TwoSidedIdeal.isDense_asIdeal`.
- `Ring.MaxLeftQuotient`, `Ring.MaxLeftQuotient.instRing`, `Ring.MaxLeftQuotient.ofDenseLinearMap`, `Ring.MaxLeftQuotient.ofDenseLinearMap_eq_iff`, `Ring.MaxLeftQuotient.exists_dense_linearMap`, `Ring.MaxLeftQuotient.coeHom`, `Ring.MaxLeftQuotient.coeHom_apply`, `Ring.MaxLeftQuotient.coeHom_mul_ofDenseLinearMap`, `Ring.MaxLeftQuotient.coeHom_injective`, `Ring.MaxLeftQuotient.coeHom_inj`, `Ring.MaxLeftQuotient.exists_dense_mul_coeHom_mem`, `Ring.MaxLeftQuotient.exists_dense_forall_linearMap`, `Ring.MaxLeftQuotient.eq_zero_of_forall_coeHom_mul_eq_zero`, `Ring.MaxLeftQuotient.eq_of_forall_coeHom_mul_eq`, `Ring.MaxLeftQuotient.coeHom_mem_center_of_mem_center`, `Ring.MaxLeftQuotient.mem_center_of_coeHom_mem_center`, `Ring.MaxLeftQuotient.coeHom_mem_center_iff`, `Ring.MaxLeftQuotient.mem_center_iff_forall_mul_coeHom_eq`.
- `Ring.MaxLeftQuotient.instIsPrimeRing`, `Ring.MaxLeftQuotient.coeHom_mul_coeHom_mul_eq_zero_iff`, `Ring.MaxLeftQuotient.eq_zero_of_forall_coeHom_mul_coeHom_mul_eq_zero`, `Ring.MaxLeftQuotient.mul_coeHom_mul_coeHom_eq_zero_iff`, `Ring.MaxLeftQuotient.eq_zero_of_forall_mul_coeHom_mul_coeHom_eq_zero`, `Ring.MaxLeftQuotient.mul_coeHom_mul_eq_zero_iff`, `Ring.MaxLeftQuotient.eq_zero_or_eq_zero_of_forall_mul_coeHom_mul_eq_zero`.
- `Ring.MaxLeftQuotient.isPrimeRing_maxLeftQuotient_matrix_rat`, `Ring.MaxLeftQuotient.exists_coeHom_two_mul_eq_one_int`, `Ring.MaxLeftQuotient.not_isPrimeRing_prod_rat`, `Ring.MaxLeftQuotient.not_isPrimeRing_maxLeftQuotient_prod_rat`, `Ring.MaxLeftQuotient.coeHom_prod_rat_sandwich_zero`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*; [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Martindale 1969](https://doi.org/10.1016/0021-8693(69)90029-5), *Prime rings satisfying a generalized polynomial identity*


### Minimal Prime Two-Sided Ideals, Irredundant Decompositions, and Semiprime Annihilators

`PaperLib.RingTheory.TwoSidedIdeal.MinimalPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/MinimalPrime.lean) · 79 public theorems · 9 definitions · 1,300 lines

Flags: 1 formalization caveat

This module develops minimal prime two-sided ideals (`TwoSidedIdeal.minimalPrimes`), structural bridges across quotients, ring equivalences, opposite rings, and commutative rings, finite prime-product characterizations, irredundant zero-intersection sets (`TwoSidedIdeal.IsIrredundant`), common two-sided annihilators in semiprime rings (`TwoSidedIdeal.annihilator`), and annihilator complements (`TwoSidedIdeal.minimalPrimeCompl`), building on `PaperLib.RingTheory.TwoSidedIdeal.PrimeRadical` and `PaperLib.RingTheory.QuasiFrobenius.Annihilator`.

**Main declarations**

- `TwoSidedIdeal.minimalPrimes`, `TwoSidedIdeal.minimalPrimes_def`, `TwoSidedIdeal.mem_minimalPrimes_iff`, `TwoSidedIdeal.mem_minimalPrimes_bot_iff`, `TwoSidedIdeal.isPrime_of_mem_minimalPrimes`, `TwoSidedIdeal.le_of_mem_minimalPrimes`, `TwoSidedIdeal.eq_of_mem_minimalPrimes_of_le`, `TwoSidedIdeal.minimalPrimes_top`.
- `TwoSidedIdeal.isPrime_sInf_of_isChain`, `TwoSidedIdeal.exists_mem_minimalPrimes_le`, `TwoSidedIdeal.minimalPrimes_nonempty_of_ne_top`, `TwoSidedIdeal.minimalPrimes_bot_nonempty`, `TwoSidedIdeal.primeRadical_eq_sInf_minimalPrimes`, `TwoSidedIdeal.minimalPrimes_primeRadical`, `TwoSidedIdeal.sInf_minimalPrimes_bot_eq_bot`.
- `TwoSidedIdeal.quotientMinimalPrimesEquiv`, `TwoSidedIdeal.minimalPrimes_finite_iff_quotient`, `TwoSidedIdeal.ncard_minimalPrimes_eq_quotient`, `TwoSidedIdeal.primeRadicalQuotientMinimalPrimesEquiv`, `RingEquiv.minimalPrimesEquiv`, `RingEquiv.minimalPrimesBotEquiv`, `TwoSidedIdeal.op_mem_minimalPrimes_iff`, `TwoSidedIdeal.mem_minimalPrimes_iff_asIdeal_mem_minimalPrimes`, `TwoSidedIdeal.minimalPrimesBotEquivComm`.
- `TwoSidedIdeal.exists_mem_le_of_list_prod_le`, `TwoSidedIdeal.minimalPrimes_eq_minimal_of_list_prod_le`, `TwoSidedIdeal.minimalPrimes_bot_eq_minimal_of_list_prod_eq_bot`, `TwoSidedIdeal.IsIrredundant`, `IsSemiprimeRing.isIrredundant_minimalPrimes`, `IsSemiprimeRing.eq_minimalPrimes_of_isIrredundant`.
- `IsSemiprimeRing.leftAnnihilator_eq_rightAnnihilator`, `TwoSidedIdeal.annihilator`, `TwoSidedIdeal.minimalPrimeCompl`, `TwoSidedIdeal.minimalPrimeCompl_ne_bot`, `TwoSidedIdeal.annihilator_minimalPrimeCompl`, `TwoSidedIdeal.annihilator_eq_minimalPrimeCompl`, `TwoSidedIdeal.disjoint_nonZeroDivisors_of_mem_minimalPrimes`, `TwoSidedIdeal.isRegular_quotient_of_mem_minimalPrimes`.
- Concrete witnesses over `ℤ`, `ZMod 6`, and `Matrix (Fin 2) (Fin 2) ℤ`: `TwoSidedIdeal.minimalPrimes_bot_int`, `TwoSidedIdeal.minimalPrimes_span_six_int`, `TwoSidedIdeal.minimalPrimes_bot_zmod_six`, `TwoSidedIdeal.minimalPrimes_bot_matrix_int`, `TwoSidedIdeal.minimalPrimes_matrix_span_six_int`, `TwoSidedIdeal.isIrredundant_minimalPrimes_bot_zmod_six`, `TwoSidedIdeal.not_isIrredundant_bot_insert_span_two_int`.

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Multiplication, Residuated Quantales, and Matrix Compatibility of Two-Sided Ideals

`PaperLib.RingTheory.TwoSidedIdeal.Mul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/Mul.lean) · 69 public theorems · 5 definitions · 979 lines

This module develops the multiplicative, quantale-theoretic, matrix-ideal, and comaximal structure of two-sided ideals `TwoSidedIdeal R` across the ring hierarchy:

**Main declarations**

- `TwoSidedIdeal.instZero`, `TwoSidedIdeal.instAdd`, `TwoSidedIdeal.instMul`, `TwoSidedIdeal.instNonUnitalNonAssocSemiring`, `TwoSidedIdeal.op_mul`, `TwoSidedIdeal.unop_mul`.
- `TwoSidedIdeal.mem_mul_iff_mem_closure`, `TwoSidedIdeal.mul_induction_on`, `TwoSidedIdeal.instNonUnitalSemiring`, `TwoSidedIdeal.instIsQuantale`, `TwoSidedIdeal.mul_iSup`, `TwoSidedIdeal.iSup_mul`, `TwoSidedIdeal.mem_leftMulResiduation`, `TwoSidedIdeal.mem_rightMulResiduation`, `TwoSidedIdeal.map_mul_le`, `TwoSidedIdeal.map_mul_of_surjective`.
- `TwoSidedIdeal.instOne`, `TwoSidedIdeal.instIdemSemiring`, `TwoSidedIdeal.instIdemCommSemiring`, `TwoSidedIdeal.span_mul_span`, `TwoSidedIdeal.asIdealHom`, `TwoSidedIdeal.ringEquivIdeal`, `TwoSidedIdeal.matrix_mul`, `TwoSidedIdeal.matrix_pow`.
- `TwoSidedIdeal.sup_mul_eq_top`, `TwoSidedIdeal.pow_sup_pow_eq_top`, `TwoSidedIdeal.inf_eq_mul_sup_mul_of_sup_eq_top`, `TwoSidedIdeal.upperTriangularTwoInt`, `TwoSidedIdeal.upperTriRowZeroIdeal_mul_ne_comm`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Noncommutative Prime, Completely Prime, and Semiprime Two-Sided Ideals

`PaperLib.RingTheory.TwoSidedIdeal.Prime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/Prime.lean) · 54 public theorems · 5 definitions · 832 lines

This module develops the theory of prime, completely prime, and semiprime two-sided ideals and prime and semiprime rings in noncommutative ring theory, building on `PaperLib.RingTheory.TwoSidedIdeal.Mul` and `PaperLib.RingTheory.TwoSidedIdeal.Isomorphism`:

- `TwoSidedIdeal.IsCompletelyPrime` over `[NonUnitalNonAssocRing R]`, `TwoSidedIdeal.IsPrime` and `TwoSidedIdeal.IsSemiprime` over `[NonUnitalRing R]`, and the ring-level classes `IsPrimeRing R` and `IsSemiprimeRing R`.
- Five-way equivalence `TwoSidedIdeal.isPrime_tfae` over `[Ring R]` connecting two-sided ideal products, left-ideal products, McCoy's elementwise sandwich condition `∀ r, a * r * b ∈ P`, principal two-sided spans, and `IsPrimeRing (R ⧸ P)`.
- Five-way equivalence `TwoSidedIdeal.isSemiprime_tfae` over `[Ring R]` connecting `J * J ≤ I`, `J ^ n ≤ I` (`n ≥ 1`), left-ideal squares `L ^ 2 ≤ I.asIdeal`, elementwise `∀ r, a * r * a ∈ I`, and `IsSemiprimeRing (R ⧸ I)`.
- Bridges to completely prime ideals and domain quotients, maximal ideals (`IsMaximal.isPrime`), simple rings (`IsSimpleRing.toIsPrimeRing`), primitive ideals (`isPrime_of_isPrimitive`), Jacobson-semisimple rings (`isSemiprimeRing_of_jacobson_eq_bot`), surjective pullbacks, center contraction (`comap_center_isPrime`), commutative rings, Morita matrix invariance (`matrix_isPrime_iff`, `matrix_isSemiprime_iff`), and sharp `2 × 2` matrix separating witnesses.

**Main declarations**

- `TwoSidedIdeal.IsCompletelyPrime`, `TwoSidedIdeal.IsPrime`, `TwoSidedIdeal.IsSemiprime`, `IsPrimeRing`, `IsSemiprimeRing`.
- `TwoSidedIdeal.isPrime_iff_forall_mul_mul_mem`, `TwoSidedIdeal.isPrime_tfae`, `isPrimeRing_iff_forall_mul_mul_eq_zero`, `TwoSidedIdeal.IsPrime.infPrime`.
- `TwoSidedIdeal.isSemiprime_iff_forall_mul_mul_mem`, `TwoSidedIdeal.isSemiprime_tfae`, `isSemiprimeRing_iff_forall_mul_mul_eq_zero`, `TwoSidedIdeal.isSemiprime_sInf`.
- `TwoSidedIdeal.IsCompletelyPrime.isPrime`, `TwoSidedIdeal.isCompletelyPrime_iff_nontrivial_and_noZeroDivisors_quotient`, `TwoSidedIdeal.isCompletelyPrime_iff_isDomain_quotient`, `TwoSidedIdeal.isCompletelyPrime_iff_asIdeal_isPrime`.
- `TwoSidedIdeal.IsMaximal.isPrime`, `IsSimpleRing.toIsPrimeRing`, `TwoSidedIdeal.isPrime_of_isPrimitive`, `isSemiprimeRing_of_jacobson_eq_bot`.
- `TwoSidedIdeal.comap_isPrime_iff_of_surjective`, `TwoSidedIdeal.comap_isSemiprime_iff_of_surjective`, `TwoSidedIdeal.comap_isCompletelyPrime_iff_of_surjective`, `TwoSidedIdeal.comap_center_isPrime`.
- `TwoSidedIdeal.isPrime_iff_isCompletelyPrime`, `TwoSidedIdeal.isPrime_iff_asIdeal_isPrime`, `TwoSidedIdeal.isSemiprime_iff_asIdeal_isRadical`, `TwoSidedIdeal.matrix_isPrime_iff`, `TwoSidedIdeal.matrix_isSemiprime_iff`.
- `TwoSidedIdeal.isPrime_bot_matrix_rat`, `TwoSidedIdeal.not_isCompletelyPrime_bot_matrix_rat`, `TwoSidedIdeal.isSemiprime_matrix_span_six_int`, `TwoSidedIdeal.not_isPrime_matrix_span_six_int`, `TwoSidedIdeal.not_isSemiprime_matrix_span_four_int`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### Noncommutative `m`-Systems and the Baer–McCoy Prime Radical

`PaperLib.RingTheory.TwoSidedIdeal.PrimeRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/PrimeRadical.lean) · 34 public theorems · 3 definitions · 535 lines

Flags: 1 formalization caveat

This module develops noncommutative `m`-systems (`Ring.IsMSystem`) and the Baer–McCoy prime radical (`TwoSidedIdeal.primeRadical`) of two-sided ideals, building on `PaperLib.RingTheory.TwoSidedIdeal.Prime` and `TauCeti.RingTheory.Ideal.Primitive`:

- `Ring.IsMSystem` over `[Mul R]`, multiplicative submonoid (`Submonoid.isMSystem`) and prime-complement (`isPrime_iff_isMSystem_compl`) characterizations over unital rings.
- `TwoSidedIdeal.primeRadical` over `[NonUnitalRing R]`, semiprimality, and radical identities for ideal products and binary intersections.
- The Krull–McCoy separation lemma (`exists_isPrime_le_and_disjoint_of_isMSystem`), McCoy's elementwise `m`-system theorem (`mem_primeRadical_iff_forall_isMSystem`), and semiprime radical duality (`isSemiprime_iff_primeRadical_eq_self`, `primeRadical_idem`).
- Radical calculus for powers and nilpotent ideals, inclusion into `TwoSidedIdeal.jacobson` and `Ring.jacobson`, commutative radical compatibility (`asIdeal_primeRadical`), Morita matrix compatibility (`primeRadical_matrix`) for arbitrary finite index types `n` (including empty `n`), and concrete `2 × 2` integer matrix witnesses.

**Main declarations**

- `Ring.IsMSystem`, `Submonoid.isMSystem`, `TwoSidedIdeal.isPrime_iff_isMSystem_compl`.
- `TwoSidedIdeal.primeRadical`, `TwoSidedIdeal.exists_isPrime_le_and_disjoint_of_isMSystem`, `TwoSidedIdeal.mem_primeRadical_iff_forall_isMSystem`.
- `TwoSidedIdeal.isSemiprime_iff_primeRadical_eq_self`, `isSemiprimeRing_iff_primeRadical_bot_eq_bot`, `TwoSidedIdeal.primeRadical_idem`.
- `TwoSidedIdeal.primeRadical_mul`, `TwoSidedIdeal.primeRadical_inf`, `TwoSidedIdeal.primeRadical_pow`, `TwoSidedIdeal.le_primeRadical_of_pow_le`, `TwoSidedIdeal.le_primeRadical_bot_of_isNilpotent`, `TwoSidedIdeal.primeRadical_le_jacobson`, `TwoSidedIdeal.asIdeal_primeRadical`, `TwoSidedIdeal.primeRadical_matrix`.
- `Ring.isMSystem_singleton_single_zero_one_matrix_int`, `Ring.not_isMSystem_singleton_two_matrix_int`, `TwoSidedIdeal.primeRadical_matrix_span_four_int`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### The Noncommutative Prime Spectrum and Hull–Kernel Topology

`PaperLib.RingTheory.TwoSidedIdeal.PrimeSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/PrimeSpectrum.lean) · 64 public theorems · 12 definitions · 906 lines

This module develops the noncommutative prime spectrum `TwoSidedIdeal.PrimeSpectrum R` (`Spec₂(R)`) of an associative ring `R` equipped with its hull–kernel (Jacobson–Zariski) topology, building on `PaperLib.RingTheory.TwoSidedIdeal.PrimeRadical`, `PaperLib.Algebra.Semiring.TwoSidedPrime`, `Mathlib.Topology.Order.HullKernel` (relative `Topology.lower` topology), `TauCeti.RingTheory.Spectrum.Primitive.Basic`, and `Mathlib.RingTheory.Spectrum.Prime.Topology`:

- `TwoSidedIdeal.PrimeSpectrum R` over `[NonUnitalRing R]`, together with `hull` and `kernel`, the antitone Galois connection, identities `kernel (hull I) = I.primeRadical`, `hull I.primeRadical = hull I`, and `hull (I * J) = hull (I ⊓ J) = hull I ∪ hull J`, and the `T₀` hull–kernel topology (realized as the relative `Topology.lower` topology on prime two-sided ideals via `Mathlib.Topology.Order.HullKernel`) with `closure X = hull (kernel X)`.
- Over `[Ring R]`, the order anti-isomorphism `closedsOrderIsoSemiprime` between closed subsets of `PrimeSpectrum R` and semiprime two-sided ideals of `R`.
- Topological irreducibility characterizations `isIrreducible_hull_iff` and `irreducibleSpace_iff`, showing in particular that `PrimeSpectrum R` is irreducible whenever `R` is a prime ring.
- Functorial bridges: topological embedding `ofPrimitiveSpectrum` from `TauCeti.PrimitiveSpectrum R`, continuous central contraction `comapCenter` to `_root_.PrimeSpectrum (Subalgebra.center k A)`, closed embedding `comapOfSurjective` with range `hull (ker f)`, semiring two-sided prime unification `isPrime_iff_asIdeal_isTwoSidedPrime`, `Ideal.isTwoSidedPrime_iff_toTwoSided_isPrime`, and Zariski homeomorphism `homeomorphTwoSidedPrimeSpectrum` factoring the commutative Zariski homeomorphism `homeomorphPrimeSpectrum` (`homeomorphPrimeSpectrum_eq_trans`), Morita matrix homeomorphism `homeomorphMatrix`, and `[Nontrivial]` irreducibility witnesses in `Matrix (Fin 2) (Fin 2) ℤ`.

**Main declarations**

- `TwoSidedIdeal.PrimeSpectrum`, `TwoSidedIdeal.PrimeSpectrum.hull`, `TwoSidedIdeal.PrimeSpectrum.kernel`, `TwoSidedIdeal.PrimeSpectrum.gc`, `TwoSidedIdeal.PrimeSpectrum.instTopologicalSpace`, `TwoSidedIdeal.PrimeSpectrum.instT0Space`, `TwoSidedIdeal.PrimeSpectrum.closedsOrderIsoSemiprime`.
- `TwoSidedIdeal.PrimeSpectrum.isIrreducible_hull_iff`, `TwoSidedIdeal.PrimeSpectrum.irreducibleSpace_iff`, `TwoSidedIdeal.PrimeSpectrum.instIrreducibleSpaceOfIsPrimeRing`.
- `TwoSidedIdeal.isPrime_iff_asIdeal_isTwoSidedPrime`, `Ideal.isTwoSidedPrime_iff_toTwoSided_isPrime`.
- `TwoSidedIdeal.PrimeSpectrum.ofPrimitiveSpectrum`, `TwoSidedIdeal.PrimeSpectrum.isEmbedding_ofPrimitiveSpectrum`, `TwoSidedIdeal.PrimeSpectrum.comapCenter`, `TwoSidedIdeal.PrimeSpectrum.comapOfSurjective`, `TwoSidedIdeal.PrimeSpectrum.isClosedEmbedding_comapOfSurjective`, `TwoSidedIdeal.PrimeSpectrum.homeomorphTwoSidedPrimeSpectrum`, `TwoSidedIdeal.PrimeSpectrum.homeomorphPrimeSpectrum`, `TwoSidedIdeal.PrimeSpectrum.homeomorphPrimeSpectrum_eq_trans`, `TwoSidedIdeal.PrimeSpectrum.homeomorphMatrix`.
- `TwoSidedIdeal.PrimeSpectrum.instNontrivialMatrixInt`, `TwoSidedIdeal.PrimeSpectrum.isIrreducible_hull_matrix_span_four_int`, `TwoSidedIdeal.PrimeSpectrum.not_isIrreducible_hull_matrix_span_six_int`.

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; Jacobson 1989, *Basic algebra. II*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Left and Right Primitive Two-Sided Ideals of Non-Unital Rings

`PaperLib.RingTheory.TwoSidedIdeal.Primitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/Primitive.lean) · 37 public theorems · 5 definitions · 803 lines

This module develops the theory of unital (nondegenerate) simple left modules and left and right primitive two-sided ideals over arbitrary associative (possibly non-unital) rings `[NonUnitalRing R]`, bridging directly to `TwoSidedIdeal.IsPrime` and to `TauCeti`'s unital `Ideal.IsPrimitive`:

- **Unital (nondegenerate) and simple left modules**: a left `R`-module structure on an additive commutative group `M` is modeled canonically as a non-unital ring homomorphism `ρ : R →ₙ+* AddMonoid.End M`. We define `TwoSidedIdeal.IsUnitalLeftMod ρ` (the additive subgroup generated by `{ρ r m | r : R, m : M}` equals `⊤`, i.e., `R · M = M`) and `TwoSidedIdeal.IsSimpleUnitalLeftMod ρ` (`Nontrivial M`, `IsUnitalLeftMod ρ`, and `M` has no proper nonzero `R`-invariant additive subgroups), proving cyclic transitivity (`IsSimpleUnitalLeftMod.exists_apply_eq`), transport along additive group equivalences (`IsSimpleUnitalLeftMod.congr`), and pullback along surjective non-unital ring homomorphisms (`IsSimpleUnitalLeftMod.comp_of_surjective`).
- **Left and right primitive two-sided ideals**: `TwoSidedIdeal.IsLeftPrimitive P` (existence of a simple unital left `R`-module in `Type u` with kernel `P`), `TwoSidedIdeal.IsRightPrimitive P` (defined via `P.op.IsLeftPrimitive` and characterized via simple unital left `Rᵐᵒᵖ`-modules), universe-polymorphic constructors descending any simple unital module `M : Type v` to a cyclic quotient `R ⧸ leftAnn m₀` in `Type u` (`isLeftPrimitive_of_simpleUnitalLeftMod`, `isRightPrimitive_of_simpleUnitalRightMod`), properness (`ne_top`), primality over non-unital rings (`IsLeftPrimitive.isPrime`, `IsRightPrimitive.isPrime`), pullback along surjective non-unital ring homomorphisms (`comap_isLeftPrimitive_of_surjective`, `comap_isRightPrimitive_of_surjective`), opposite duality (`isLeftPrimitive_op_iff`, `isRightPrimitive_op_iff`), and the unital bridge `isLeftPrimitive_iff_asIdeal_isPrimitive : P.IsLeftPrimitive ↔ P.asIdeal.IsPrimitive`.
- **Concrete `[Nontrivial]` positive and negative witnesses** over `ℚ` and `Matrix (Fin 2) (Fin 2) ℚ`.

**Main declarations**

- `TwoSidedIdeal.IsUnitalLeftMod`, `TwoSidedIdeal.isUnitalLeftMod_def`, `TwoSidedIdeal.isUnitalLeftMod_iff`, `TwoSidedIdeal.isUnitalLeftMod_of_forall_exists_fix`.
- `TwoSidedIdeal.IsSimpleUnitalLeftMod`, `TwoSidedIdeal.isSimpleUnitalLeftMod_def`, `TwoSidedIdeal.isSimpleUnitalLeftMod_iff`, `TwoSidedIdeal.IsSimpleUnitalLeftMod.nontrivial`, `TwoSidedIdeal.IsSimpleUnitalLeftMod.isUnitalLeftMod`, `TwoSidedIdeal.IsSimpleUnitalLeftMod.eq_bot_or_eq_top`, `TwoSidedIdeal.IsSimpleUnitalLeftMod.exists_apply_eq`, `TwoSidedIdeal.IsSimpleUnitalLeftMod.comp_of_surjective`, `TwoSidedIdeal.ker_comp`.
- `TwoSidedIdeal.IsLeftPrimitive`, `TwoSidedIdeal.isLeftPrimitive_def`, `TwoSidedIdeal.isLeftPrimitive_iff`, `TwoSidedIdeal.IsRightPrimitive`, `TwoSidedIdeal.isRightPrimitive_def`, `TwoSidedIdeal.isRightPrimitive_iff`, `TwoSidedIdeal.isRightPrimitive_iff_exists_simpleUnitalRightMod`.
- `TwoSidedIdeal.isLeftPrimitive_of_simpleUnitalLeftMod`, `TwoSidedIdeal.isRightPrimitive_of_simpleUnitalRightMod`.
- `TwoSidedIdeal.IsLeftPrimitive.ne_top`, `TwoSidedIdeal.IsRightPrimitive.ne_top`, `TwoSidedIdeal.not_isLeftPrimitive_top`, `TwoSidedIdeal.not_isRightPrimitive_top`, `TwoSidedIdeal.IsLeftPrimitive.isPrime`, `TwoSidedIdeal.IsRightPrimitive.isPrime`, `TwoSidedIdeal.comap_isLeftPrimitive_of_surjective`, `TwoSidedIdeal.comap_isRightPrimitive_of_surjective`, `TwoSidedIdeal.isLeftPrimitive_op_iff`, `TwoSidedIdeal.isRightPrimitive_op_iff`, `TwoSidedIdeal.isLeftPrimitive_iff_asIdeal_isPrimitive`.
- `TwoSidedIdeal.isLeftPrimitive_bot_rat`, `TwoSidedIdeal.isRightPrimitive_bot_rat`, `TwoSidedIdeal.not_isLeftPrimitive_top_rat`, `TwoSidedIdeal.isLeftPrimitive_bot_matrix_rat`, `TwoSidedIdeal.isRightPrimitive_bot_matrix_rat`.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Yu's Characterization, Permanence, and Radical Reducedness for Quasi-Duo Rings

`PaperLib.RingTheory.TwoSidedIdeal.QuasiDuo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/QuasiDuo.lean) · 18 public theorems · 0 definitions · 375 lines

Building on the canonical quasi-duo classes `Ring.IsLeftQuasiDuo`, `Ring.IsRightQuasiDuo`, and `Ring.IsQuasiDuo` from `PaperLib.RingTheory.Jacobson.Semiregular`, this module develops the opposite right-ideal characterization, Yu's elementwise and Jacobson-radical quotient criteria, permanence under surjective homomorphisms and arbitrary direct products, reducedness of the radical quotient, and local-ring theorems and witnesses, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Right-ideal characterization**: `Ring.isRightQuasiDuo_iff_forall_submodule_op` identifies right quasi-duality of a semiring `R` with closure of every coatom of `Submodule Rᵐᵒᵖ R` under left multiplication by `R`.
- **Elementwise characterization and permanence (Yu)**: `Ring.IsLeftQuasiDuo R` holds if and only if `∀ x y : R, ∃ u v : R, u * x + v * (1 - x * y) = 1` (`Ring.isLeftQuasiDuo_iff_forall_exists_mul_add_mul_one_sub_eq_one`, with right-sided dual `Ring.isRightQuasiDuo_iff_forall_exists_mul_add_one_sub_mul_eq_one`), yielding permanence under surjective ring homomorphisms (`Ring.IsLeftQuasiDuo.of_surjective`, `Ring.IsRightQuasiDuo.of_surjective`, `Ring.IsQuasiDuo.of_surjective`), Yu's theorem (`Ring.isLeftQuasiDuo_quotient_jacobson_iff`, `Ring.isRightQuasiDuo_quotient_jacobson_iff`, `Ring.isQuasiDuo_quotient_jacobson_iff`), arbitrary direct products (`Ring.isLeftQuasiDuo_pi_iff`, `Ring.isRightQuasiDuo_pi_iff`, `Ring.isQuasiDuo_pi_iff`), and reducedness of `R ⧸ Ring.jacobson R` (`Ring.IsLeftQuasiDuo.isReduced_quotient_jacobson`, `Ring.IsRightQuasiDuo.isReduced_quotient_jacobson`).
- **Associative local rings and noncommutative witness**: every associative local ring is left, right, and two-sided quasi-duo (`Ring.isLeftQuasiDuo_of_isLocalRing`, `Ring.isRightQuasiDuo_of_isLocalRing`, `Ring.isQuasiDuo_of_isLocalRing`), exemplified by Hamilton's real quaternion algebra `Quaternion ℝ` (`Quaternion.isQuasiDuo_real`).

**Main definitions**

- None (reuses `Ring.IsLeftQuasiDuo`, `Ring.IsRightQuasiDuo`, and `Ring.IsQuasiDuo` from `PaperLib.RingTheory.Jacobson.Semiregular`).

**Main results**

- `Ring.isRightQuasiDuo_iff_forall_submodule_op`.
- `Ring.isLeftQuasiDuo_iff_forall_exists_mul_add_mul_one_sub_eq_one`, `Ring.isRightQuasiDuo_iff_forall_exists_mul_add_one_sub_mul_eq_one`.
- `Ring.IsLeftQuasiDuo.of_surjective`, `Ring.IsRightQuasiDuo.of_surjective`, `Ring.IsQuasiDuo.of_surjective`.
- `Ring.isLeftQuasiDuo_quotient_jacobson_iff`, `Ring.isRightQuasiDuo_quotient_jacobson_iff`, `Ring.isQuasiDuo_quotient_jacobson_iff`.
- `Ring.isLeftQuasiDuo_pi_iff`, `Ring.isRightQuasiDuo_pi_iff`, `Ring.isQuasiDuo_pi_iff`.
- `Ring.IsLeftQuasiDuo.isReduced_quotient_jacobson`, `Ring.IsRightQuasiDuo.isReduced_quotient_jacobson`.
- `Ring.isLeftQuasiDuo_of_isLocalRing`, `Ring.isRightQuasiDuo_of_isLocalRing`, `Ring.isQuasiDuo_of_isLocalRing`, `Quaternion.isQuasiDuo_real`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Yu 1995](https://doi.org/10.1017/s0017089500030342), *On quasi-duo rings*; [Lam & Dugas 2004](https://doi.org/10.1016/j.jpaa.2004.08.011), *Quasi-duo rings and stable range descent*


### Subdirect Products of Rings, Birkhoff's Criterion, and Jacobson's $x^p = x$ Theorem

`PaperLib.RingTheory.TwoSidedIdeal.Subdirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/TwoSidedIdeal/Subdirect.lean) · 38 public theorems · 3 definitions · 632 lines

This module develops the theory of subdirect products of associative unital semirings and rings, Birkhoff's ideal-intersection criterion for two-sided ideals, and Jacobson's subdirect product representation theorem for characteristic-$p$ rings satisfying $x^p = x$, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Subdirect product embeddings (`Ring.IsSubdirectProduct`, `Ring.IsSubdirectProductOf`)**: a ring homomorphism `φ : R →+* Π i, F i` is a subdirect product if `φ` is injective and every coordinate projection `fun r ↦ φ r i` is surjective. A semiring `R : Type u` is a subdirect product of copies of `S` (`Ring.IsSubdirectProductOf R S`) if there exists an index type `ι : Type u` and a subdirect product homomorphism `R →+* (ι → S)`. We ship `_def`, `@[simp, grind =] _iff`, smallness-based universe reduction (`IsSubdirectProductOf.of_isSubdirectProduct`), invariance under ring isomorphisms (`RingEquiv.isSubdirectProductOf_iff`, `RingEquiv.isSubdirectProductOf_iff_right`), reflexivity (`isSubdirectProductOf_self`), transitivity, closure under binary and arbitrary direct products (`IsSubdirectProductOf.prod`, `IsSubdirectProductOf.pi`), and transfer of identities and reducedness.
- **Birkhoff's criterion (`TwoSidedIdeal`)**: for any family `I : ι → TwoSidedIdeal R`, the canonical map `TwoSidedIdeal.quotientToPi I : R ⧸ (⨅ i, I i) →+* ∀ i, R ⧸ I i` is always a subdirect product (`TwoSidedIdeal.isSubdirectProduct_quotientToPi`, and in particular when `⨅ i, I i = ⊥` via `TwoSidedIdeal.isSubdirectProduct_quotientToPi_of_iInf_eq_bot`), while `TwoSidedIdeal.piQuotientMk I : R →+* ∀ i, R ⧸ I i` is a subdirect product if and only if `⨅ i, I i = ⊥` (`TwoSidedIdeal.isSubdirectProduct_piQuotientMk_iff`).
- **Jacobson's $x^p = x$ subdirect representation (`Ring.isSubdirectProductOf_zmod_of_pow_eq_self`)**: for a prime `p ≥ 3`, any associative unital ring `R` satisfying `(p : R) = 0` and `∀ x : R, x ^ p = x` is a subdirect product of copies of `ZMod p` (and in particular commutative). For nontrivial `R`, von Neumann regularity gives `Ring.jacobson R = ⊥`, so the annihilators `P M = (Module.annihilator R (R ⧸ M.1)).toTwoSided` over maximal left ideals satisfy `⨅ M, P M = ⊥`; each primitive quotient `S := R ⧸ P M` is a prime reduced ring with every nonzero element satisfying `x ^ (p - 1) = 1`, hence has no zero divisors and is isomorphic to `ZMod p` by evaluating `X ^ p - X = ∏ k : ZMod p, (X - C k)`.
- **Concrete `[Nontrivial]` positive and negative witnesses** on `ZMod 3 × ZMod 3`, `ℕ → ZMod 3`, `ZMod 9`, and `ZMod 2`.

**Main definitions**

- `Ring.IsSubdirectProduct`, `Ring.IsSubdirectProductOf`, `Ring.ringEquivZModOfIsPrimeRingOfPowEqSelf`.

**Main results**

- `Ring.isSubdirectProduct_def`, `Ring.isSubdirectProduct_iff`, `Ring.IsSubdirectProduct.postcomp_ringEquiv`, `Ring.IsSubdirectProduct.comp_ringEquiv`, `Ring.IsSubdirectProduct.isReduced`.
- `Ring.isSubdirectProductOf_def`, `Ring.isSubdirectProductOf_iff`, `Ring.IsSubdirectProductOf.of_isSubdirectProduct`, `RingEquiv.isSubdirectProductOf_iff`, `RingEquiv.isSubdirectProductOf_iff_right`, `Ring.isSubdirectProductOf_self`, `Ring.IsSubdirectProductOf.prod`, `Ring.IsSubdirectProductOf.pi`, `Ring.IsSubdirectProductOf.trans`.
- `TwoSidedIdeal.isSubdirectProduct_quotientToPi`, `TwoSidedIdeal.isSubdirectProduct_quotientToPi_of_iInf_eq_bot`, `TwoSidedIdeal.isSubdirectProduct_piQuotientMk_iff`, `TwoSidedIdeal.isSubdirectProduct_piQuotientMk_of_iInf_eq_bot`, `TwoSidedIdeal.isSubdirectProductOf_of_iInf_eq_bot`.
- `Ring.isSubdirectProductOf_zmod_of_pow_eq_self`, `Ring.mul_comm_of_pow_eq_self`.
- `Ring.isSubdirectProductOf_zmod_three_prod`, `Ring.isSubdirectProductOf_nat_fun_zmod_three`, `Ring.not_isSubdirectProductOf_zmod_nine_zmod_three`, `Ring.not_isSubdirectProductOf_zmod_two_zmod_three`.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Birkhoff 1944](https://doi.org/10.1090/s0002-9904-1944-08235-9), *Subdirect unions in universal algebra*


