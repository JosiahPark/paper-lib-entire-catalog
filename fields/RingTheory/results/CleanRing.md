# Clean Ring

Area `PaperLib.RingTheory.CleanRing` of DeepMind's PaperLib: 4 modules, 128 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IdempotentLifting/NicholsonCleanExchange` | 38 | Clean Rings, Exchange Rings, Unit-Regularity, Matrices, and Idempotent Lifting |
| `InjectiveUniformExchange/GoldieEndomorphismExchange` | 22 | Finite Goldie Rank Monomorphisms, Uniform Endomorphism Rings, and Clean/Exchange Decompositions |
| `StorrerBaerIntegralClInterop/StorrerBaerBridge` | 36 | Storrer's Theorem, Baer Hulls, Complete Boolean Idempotent Lattices, and Integral Closures |
| `StronglyRadClean` | 32 | Strongly Rad-Clean Elements, Rings, and Endomorphisms |

### Clean Rings, Exchange Rings, Unit-Regularity, Matrices, and Idempotent Lifting

`PaperLib.RingTheory.CleanRing.IdempotentLifting.NicholsonCleanExchange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CleanRing/IdempotentLifting/NicholsonCleanExchange.lean) · 38 public theorems · 7 definitions · 803 lines

This module develops the theory of clean, strongly clean, and exchange rings, including the Camillo--Khurana theorem that every unit-regular ring is clean, the Han--Nicholson theorem that full matrix rings over clean rings are clean, the cleanliness of semisimple, semiperfect, and Artinian rings, closure and Jacobson-radical lifting properties, and Nicholson's theorem linking clean rings, exchange rings, and lifting of idempotents modulo two-sided ideals.

**Main definitions**

- `PaperLib.RingTheory.CleanRing.IsCleanElement`, `PaperLib.RingTheory.CleanRing.IsStronglyCleanElement`, `PaperLib.RingTheory.CleanRing.IsExchangeElement`: clean, strongly clean, and exchange element predicates (transparent aliases of `Ring.IsCleanElem`, `Ring.IsStronglyCleanElem`, and `Ring.IsExchangeElem`).
- `PaperLib.RingTheory.CleanRing.IsCleanRing`, `PaperLib.RingTheory.CleanRing.IsStronglyCleanRing`, `PaperLib.RingTheory.CleanRing.IsExchangeRing`: clean, strongly clean, and exchange ring typeclasses (transparent aliases of `Ring.IsCleanRing`, `Ring.IsStronglyCleanRing`, and `Ring.IsExchangeRing`).
- `PaperLib.RingTheory.CleanRing.matrixFinOneRingEquiv`: canonical ring isomorphism `Matrix (Fin 1) (Fin 1) R ≃+* R`.

**Main results**

- `PaperLib.RingTheory.CleanRing.stable_range_one_of_unitRegular`: left stable range one for unit-regular rings.
- `PaperLib.RingTheory.CleanRing.unitRegular_isCleanRing`: **Camillo--Khurana theorem** -- every unit-regular ring is clean.
- `PaperLib.RingTheory.CleanRing.matrix_isCleanRing`: **Han--Nicholson theorem** -- for every clean ring `R` and every `n : ℕ`, the full matrix ring `Matrix (Fin n) (Fin n) R` is clean.
- `PaperLib.RingTheory.CleanRing.semisimpleRing_isCleanRing`, `PaperLib.RingTheory.CleanRing.semiperfectRing_isCleanRing`, `PaperLib.RingTheory.CleanRing.artinianRing_isCleanRing`: semisimple, semiperfect, and left Artinian rings are clean.
- `PaperLib.RingTheory.CleanRing.nicholson_clean_implies_exchange_idempotentLift`: **Nicholson's theorem** connecting clean rings, exchange rings, idempotent lifting modulo every two-sided ideal, finite complete orthogonal idempotent lifting, and the Jacobson-radical quotient characterization.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Finite Goldie Rank Monomorphisms, Uniform Endomorphism Rings, and Clean/Exchange Decompositions

`PaperLib.RingTheory.CleanRing.InjectiveUniformExchange.GoldieEndomorphismExchange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CleanRing/InjectiveUniformExchange/GoldieEndomorphismExchange.lean) · 22 public theorems · 0 definitions · 817 lines

This module develops Miyashita--Goldie's essential-image theorem for injective endomorphisms of finite-Goldie-rank modules, the endomorphism ring structure of uniform, uniform nonsingular, and injective uniform modules (Matlis's local-endomorphism theorem), the Matlis--Papp finite decomposition of finite-rank injective modules into injective uniform summands, and the Peirce--Schur complement theorem proving that the endomorphism ring of any finite direct sum of local-endomorphism (in particular, injective uniform) summands is clean and exchange.

**Main declarations**

- `RingTheory.GoldieUniformSingular.isEssentialSubmodule_range_of_injective_of_hasFiniteUniformDim`: **Miyashita--Goldie essential-image theorem** -- every injective endomorphism of a module with finite Goldie uniform dimension has essential image.
- `RingTheory.GoldieUniformSingular.essentialMono_surj_criterion_finiteGoldie`: an injective endomorphism `f` of a finite-Goldie-rank module `M` is surjective iff `LinearMap.range f` is essentially closed (and automatically bijective whenever `M` is injective).
- `RingTheory.GoldieUniformSingular.eq_zero_of_isEssentialSubmodule_ker_of_isNonsingular`, `RingTheory.GoldieUniformSingular.noZeroDivisors_end_of_isUniform_isNonsingular`: any linear map with essential kernel into a nonsingular module vanishes, so `Module.End R U` has no nonzero zero-divisors for every uniform nonsingular module `U`.
- `RingTheory.GoldieUniformSingular.isLocalRing_end_of_isUniform_of_injective`: **Matlis's theorem** -- the endomorphism ring of every injective uniform module is a local ring.
- `RingTheory.GoldieUniformSingular.isClean_of_orthogonal_idempotent_corners`, `RingTheory.GoldieUniformSingular.isClean_end_pi_fin_of_isLocalRing`: **Peirce--Schur complement / Han--Nicholson theorem** -- any ring with complementary clean corners is clean (and exchange), so the endomorphism ring of a finite direct sum of local-endomorphism summands is clean and exchange.
- `RingTheory.GoldieUniformSingular.exists_fin_injective_uniform_decomp_of_hasFiniteUniformDim`, `end_isClean_and_isExchange_of_moduleInjective_of_hasFiniteUniformDim`: every injective module of finite Goldie rank decomposes into a finite direct sum of injective uniform summands, and its endomorphism ring is both clean and exchange.

**Literature-linked results**

- *theorem, exact match* — Proves that every injective endomorphism of a finite-Goldie-rank module has essential image (and is bijective for injective modules), proves End_R(M) is a domain for uniform nonsingular M, and deduces End_R(E) is a division ring when E is also injective. (5 declarations; Goodearl & Warfield 2004)
- *theorem, exact match* — Proves that End_R(E) is a local ring for every uniform injective module E and decomposes every injective module of finite uniform dimension into a finite direct sum of uniform injective summands. (3 declarations; Matlis 1958)
- *theorem, exact match* — Proves local ⇒ clean ⇒ exchange, closure of clean rings under orthogonal-idempotent Peirce decompositions and finite module products, and concludes that End_R(E) is both clean and an exchange ring for every finite-Goldie-rank injective module E. (5 declarations; Han & Nicholson 2001)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*; [Han & Nicholson 2001](https://doi.org/10.1081/agb-100002409), *Extensions of clean rings*; [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*


### Storrer's Theorem, Baer Hulls, Complete Boolean Idempotent Lattices, and Integral Closures

`PaperLib.RingTheory.CleanRing.StorrerBaerIntegralClInterop.StorrerBaerBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CleanRing/StorrerBaerIntegralClInterop/StorrerBaerBridge.lean) · 36 public theorems · 16 definitions · 1,189 lines

This module bridges Utumi--Lambek complete rings of quotients (`CommRing.CompleteQuotient`), Storrer's embedding (`CommRing.storrerHom`, `CommRing.storrerLiftDenseHom`), commutative Baer rings and Baer hulls (`CommRing.IsBaer`, `CommRing.baerHull` from `PaperLib.RingTheory.Localization.BaerHull`), von Neumann regularity and strong cleanness, complete Boolean lattices of idempotents (`CompleteBooleanAlgebra`, `TauCeti.centralIdempotents`), and integral closures (`IsIntegrallyClosedIn`, `integralClosure`, `AlgHom.codRestrict`):

1. **Von Neumann regularity, strong cleanness, and unit-regularity**:
- Every reduced commutative ring has von Neumann regular complete ring of quotients (`completeQuotient_reduced_vonNeumannRegular`).
- Every commutative von Neumann regular ring is constructively strongly clean (`vonNeumannRegular_commRing_stronglyClean`), unit-regular (`vonNeumannRegular_commRing_unitRegular`), and strongly regular (`vonNeumannRegular_commRing_stronglyRegular`), specializing to `CommRing.CompleteQuotient R` (`completeQuotient_reduced_stronglyClean`) and von Neumann regular Baer hulls (`baerHull_vonNeumannRegular_stronglyClean`).
2. **Storrer lift and functoriality**:
- Injectivity and compatibility of `CommRing.storrerHom` (`storrerHom_injective_essentialExtension`, `storrerHom_comp_algebraMap_eq`), identity law (`storrerHom_id_eq`), transitivity along scalar towers (`storrerHom_comp_trans`), and interaction with `CommRing.baerHull` (`storrerHom_baerHull_algebraMap`).
3. **Baer property and complete Boolean idempotent lattices**:
- Complete Boolean algebra structure `completeBooleanAlgebraIdempotents` on `{e : A // IsIdempotentElem e}` (and `centralIdempotentsCompleteBooleanAlgebra` on `TauCeti.centralIdempotents A`) for every commutative Baer ring `A`, with annihilator characterizations of `sSup` and `sInf` (`sSup_idempotents_le_iff`, `le_sInf_idempotents_iff`).
- Specialization to `CommRing.CompleteQuotient R` and `CommRing.baerHull R` for reduced `R`, together with the canonical order isomorphism `baerHullIdempotentsOrderIsoCompleteQuotient`.
4. **Rational completeness, integral closure, and Baer hull factorization**:
- Every rationally complete reduced commutative ring `Q` admits no proper reduced rational extensions (`rationallyComplete_surjective_of_isRationalExt`), hence is integrally closed in every reduced rational extension `B` (`completeQuotient_reduced_integrallyClosed`) with `integralClosure (CompleteQuotient R) B = ⊥` (`completeQuotient_reduced_integralClosure_eq_bot`), as well as `IsIntegrallyClosed`.
- Stein factorization of `CommRing.baerHull R →ₐ[R] CommRing.CompleteQuotient R` through `integralClosure R (CommRing.CompleteQuotient R)` via `AlgHom.codRestrict` (`baerHullToIntegralClosure`).
5. **Infinite product witnesses (`∏ 𝔽₂` and `ℤ^ℕ ⊂ ℚ^ℕ`)**:
- Every direct product of fields `∀ i, K i` is rationally complete (`pi_field_isRationallyComplete`).
- For the finite/cofinite Boolean subring `eventuallyConstBoolSubring ≤ (ℕ → ZMod 2)`, `Tot(B) ≅ B ⊊ Q_max(B) ≃+* (ℕ → ZMod 2)` (`infiniteBooleanProd_completeQuot_witness`).
- For `ℤ^ℕ ⊂ ℚ^ℕ`, `Q_max(ℕ → ℤ) ≃+* (ℕ → ℚ)` with `ℤ^ℕ ⊊ Q_max(ℤ^ℕ)` and `Tot(ℕ → ℤ) ≃ ℚ^ℕ`, whereas for the eventually-constant subring `eventuallyConstIntSubring ≤ (ℕ → ℤ)`, `Tot(R) ⊊ Q_max(R) ≃+* (ℕ → ℚ)` (`eventuallyConstIntSubring_totalFrac_strict_completeQuot`).

**Main declarations**

- `RingTheory.UtumiStorrerBaerInterop.completeQuotient_reduced_vonNeumannRegular`
- `RingTheory.UtumiStorrerBaerInterop.completeQuotient_reduced_stronglyClean`
- `RingTheory.UtumiStorrerBaerInterop.storrerHom_injective_essentialExtension`
- `RingTheory.UtumiStorrerBaerInterop.storrerHom_comp_trans`
- `RingTheory.UtumiStorrerBaerInterop.completeBooleanAlgebraIdempotents`
- `RingTheory.UtumiStorrerBaerInterop.centralIdempotentsCompleteBooleanAlgebra`
- `RingTheory.UtumiStorrerBaerInterop.completeQuotient_reduced_integrallyClosed`
- `RingTheory.UtumiStorrerBaerInterop.completeQuotient_reduced_integralClosure_eq_bot`
- `RingTheory.UtumiStorrerBaerInterop.baerHullToIntegralClosure`
- `RingTheory.UtumiStorrerBaerInterop.pi_field_isRationallyComplete`
- `RingTheory.UtumiStorrerBaerInterop.infiniteBooleanProd_completeQuot_witness`
- `RingTheory.UtumiStorrerBaerInterop.natPiIntCompleteQuotientEquivNatPiRat`
- `RingTheory.UtumiStorrerBaerInterop.eventuallyConstIntSubring_totalFrac_strict_completeQuot`

**Literature-linked results**

- *theorem, exact match* — Proves that Q(R) of a reduced commutative ring is von Neumann regular, strongly clean, unit-regular, Baer, and integrally closed, establishes injectivity/essentiality and functoriality of Storrer's embedding, proves rational completeness characterization, embeds the Baer hull into the integral closure of R in Q(R), and gives the eventually-constant integer-sequence witness separating TotalFrac(R) from Q(R). (11 declarations; Storrer 1968)

**Sources**: [Storrer 1968](https://doi.org/10.1007/bf02564404), *Epimorphismen von kommutativen Ringen*; [Utumi 1956](https://doi.org/10.18910/8001), *On quotient rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Nicholson 1977](https://doi.org/10.1090/s0002-9947-1977-0439876-2), *Lifting Idempotents and Exchange Rings*


### Strongly Rad-Clean Elements, Rings, and Endomorphisms

`PaperLib.RingTheory.CleanRing.StronglyRadClean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CleanRing/StronglyRadClean.lean) · 32 public theorems · 6 definitions · 724 lines

This module develops strongly rad-clean (`PaperLib.Ring.IsStronglyRadCleanElem`, `PaperLib.Ring.IsStronglyRadCleanRing`) elements and rings over arbitrary associative unital rings:

1. **Definitions and Jacobson-corner equivalences**: `a : R` is strongly rad-clean when there exists an idempotent `e : R` commuting with `a` such that `a - e` is a unit and `he.compress a ∈ Ring.jacobson he.Corner`, equivalently `e * a * e ∈ Ring.jacobson R` (`PaperLib.Ring.isStronglyRadCleanElem_iff_mem_jacobson`).
2. **Hierarchy, permanence, and local rings**: every strongly rad-clean element is strongly clean; units and Jacobson radical elements are strongly rad-clean; strong rad-cleanness is preserved under negation, conjugation, opposite rings, ring isomorphisms, and surjective homomorphisms; and every local ring is strongly rad-clean.
3. **Endomorphism AB-decomposition and kernel splitting**: `α : Module.End R M` is strongly rad-clean iff `M = P ⊕ Q` for `α`-invariant submodules with `α|_P` bijective and `α|_Q ∈ Ring.jacobson (Module.End R Q)` (`PaperLib.Module.End.isStronglyRadCleanElem_iff`), with dual-multiplier kernel splitting `PaperLib.Module.End.isCompl_ker_of_mul_add_mul_eq_one`.
4. **Matrix Jacobson radical and witnesses**: `PaperLib.Matrix.mem_jacobson_iff`, diagonal `2 × 2` unit/Jacobson criteria, and concrete witnesses over `ZMod 4` and `ℤ`.

**Main definitions**

- `PaperLib.Ring.IsStronglyRadCleanElem`: strongly rad-clean element predicate.
- `PaperLib.Ring.IsStronglyRadCleanRing`: strongly rad-clean ring typeclass.
- `PaperLib.Matrix.zmodFourStronglyCleanNotRadCleanWitness`: concrete `2 × 2` matrix over `ZMod 4` separating strongly clean from strongly rad-clean elements.

**Main results**

- `PaperLib.Ring.isStronglyRadCleanElem_iff_mem_jacobson`: equivalence between the corner Jacobson condition `he.compress a ∈ Ring.jacobson he.Corner` and `e * a * e ∈ Ring.jacobson R`.
- `PaperLib.Ring.IsStronglyRadCleanElem.isStronglyCleanElem`, `PaperLib.Ring.IsStronglyRadCleanElem.isCleanElem`, `PaperLib.Ring.IsStronglyRadCleanElem.exists_isUnit_add_and_mul_mem_jacobson`, `PaperLib.Ring.IsStronglyRadCleanElem.neg`, `PaperLib.Ring.isStronglyRadCleanElem_neg_iff`, `PaperLib.Ring.IsStronglyRadCleanElem.map_of_surjective`, `PaperLib.RingEquiv.isStronglyRadCleanElem_iff`, `PaperLib.Ring.IsStronglyRadCleanElem.conj`, `PaperLib.Ring.IsStronglyRadCleanRing.of_surjective`, `PaperLib.Ring.IsStronglyRadCleanElem.op_iff`, `PaperLib.IsLocalRing.isStronglyRadCleanRing`.
- `PaperLib.Module.End.isStronglyRadCleanElem_iff`, `PaperLib.Module.End.isStronglyRadCleanElem_op_iff`, `PaperLib.Module.End.isCompl_ker_of_mul_add_mul_eq_one`, `PaperLib.Module.End.isCompl_ker_of_comp_add_comp_eq_one`.
- `PaperLib.Matrix.mem_jacobson_iff`, `PaperLib.Matrix.isUnit_diagonal_fin_two_iff`, `PaperLib.Matrix.mem_jacobson_diagonal_fin_two_iff`, `PaperLib.Matrix.exists_isStronglyCleanElem_and_not_isStronglyRadCleanElem_zmod_four`, `PaperLib.Int.not_isStronglyRadCleanElem_three`, `PaperLib.Int.isStronglyRadCleanElem_neg_one_and_not_one_sub`.

**Literature-linked results**

- *theorem, exact match* — Corner vs. ambient Jacobson characterization of strongly rad-clean elements, AB-decomposition theorem for module endomorphisms, and matrix separation from strongly clean elements over ℤ/4ℤ (5 declarations; Chen 2011)
- *theorem, close match* — Nicholson's endomorphism kernel-splitting characterization of strongly clean decompositions (1 declaration; Nicholson 1999)
- *theorem, close match* — Clean/nil-clean/rad-clean commuting unit-plus-idempotent absorption properties (1 declaration; Diesl 2013)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Chen 2011](https://doi.org/10.1142/8006), *Rings Related to Stable Range Conditions*; [Nicholson 1999](https://doi.org/10.1080/00927879908826649), *Strongly clean rings and Fitting's lemma*; [Diesl 2013](https://doi.org/10.1016/j.jalgebra.2013.02.020), *Nil clean rings*


