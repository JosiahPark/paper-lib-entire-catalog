# Krull Schmidt

Area `PaperLib.RingTheory.KrullSchmidt` of DeepMind's PaperLib: 8 modules, 191 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CrawleyJonssonWarfield` | 17 | Countably Generated Modules, Kaplansky's Lemma, and the Crawley–Jónsson–Warfield Theorem |
| `CyclicallyPresentedSummand` | 14 | Kaplansky Countable Reduction and the Crawley--Jónsson--Warfield Direct Summand Theorem |
| `ExchangeProperty` | 23 | The Two-Exchange Property, Warfield's Theorem, and Noetherian Decompositions |
| `FiniteLocal` | 24 | Finite Monoid Idempotents, Finite Local Rings, Galois-Ring Lifts, and Bass–Krull–Schmidt |
| `InfiniteDirectSum` | 13 | Infinite Direct Sums: Azumaya's Exchange Lemma and Decomposition Theorem |
| `Multiplicity` | 42 | Krull–Schmidt Multiplicities, Total Summand Counts, and Isomorphism Completeness |
| `PowerCancellation` | 30 | Bass Stable Range One, Evans Cancellation, and Power Cancellation |
| `StableRangeTwo` | 28 | Bass Stable Range Two and Higher-Rank Stably Free Modules |

### Countably Generated Modules, Kaplansky's Lemma, and the Crawley–Jónsson–Warfield Theorem

`PaperLib.RingTheory.KrullSchmidt.CrawleyJonssonWarfield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KrullSchmidt/CrawleyJonssonWarfield.lean) · 17 public theorems · 6 definitions · 1,460 lines

This module builds on `PaperLib.RingTheory.KrullSchmidt.InfiniteDirectSum` to establish Kaplansky's decomposition lemma and the Crawley–Jónsson–Warfield theorem for direct summands of direct sums of countably generated modules:

1. **Countably generated modules**: defines `Module.IsCountablyGenerated` (`_def` and `_iff` lemmas), closure under finite generation (`Module.IsCountablyGenerated.of_finite`), countable direct sums (`Module.IsCountablyGenerated.directSum`), surjections, summands, and linear equivalences (`_of_surjective`, `_of_isCompl`, `Module.isCountablyGenerated_congr`), plus countable-support containment in arbitrary direct sums.
2. **Countable Crawley–Jónsson–Warfield (`Module.HasTwoExchange`)**: proves that any countably generated direct summand `C` of `⨁ i, G i` where each `G i` satisfies `Module.HasTwoExchange` decomposes as an internal direct sum over `ℕ` of summands of finite direct sums of the `G i` (`Module.exists_linearEquiv_directSum_of_isCountablyGenerated_of_isCompl`, `Module.exists_linearEquiv_directSum_of_countable_of_isCompl`), and classifies finite-sum summands for local endomorphism rings (`Module.exists_sub_linearEquiv_of_isCompl_finite`).
3. **Kaplansky's decomposition lemma (Anderson–Fuller 26.1)**: via transfinite ordinal recursion, every direct summand `P` of an arbitrary direct sum `⨁ i, G i` of countably generated modules decomposes as an internal direct sum of countably generated submodules (`Module.kaplansky_directSum_decomposition`).
4. **Crawley–Jónsson–Warfield Theorem (Anderson–Fuller 26.5)**: combining Kaplansky's lemma, the countable `HasTwoExchange` decomposition, the finite-sum summand lemma, and Azumaya's theorem (`Module.exists_equiv_linearEquiv_of_infinite_directSumEquiv`), any complementary splitting `IsCompl P Q` of `M ≃ₗ[A] ⨁ i : ι, G i` (with each `G i` countably generated and `IsLocalRing (Module.End A (G i))`) admits `S : Set ι` with `P ≃ₗ[A] ⨁ i : S, G i.1` and `Q ≃ₗ[A] ⨁ i : (Sᶜ : Set ι), G i.1` (`Module.crawleyJonssonWarfield`, `Module.crawleyJonssonWarfield_of_finite`).
5. **Concrete examples**: infinite direct-sum splittings, countable generation, and Crawley–Jónsson–Warfield / Azumaya decompositions for `⨁ _ : ℕ, ZMod 4` over `ℤ` and `⨁ _ : ℕ, ℚ` over `ℚ`.

**Main declarations**

- `Module.IsCountablyGenerated`, `Module.isCountablyGenerated_def`, `Module.isCountablyGenerated_iff`, `Module.IsCountablyGenerated.of_finite`, `Module.IsCountablyGenerated.directSum`, `Module.IsCountablyGenerated.of_surjective`, `Module.IsCountablyGenerated.of_isCompl`, `Module.isCountablyGenerated_congr`: countably generated modules and closure properties.
- `Module.exists_linearEquiv_directSum_of_isCountablyGenerated_of_isCompl`, `Module.exists_linearEquiv_directSum_of_countable_of_isCompl`, `Module.exists_sub_linearEquiv_of_isCompl_finite`: countable CJW via `Module.HasTwoExchange` and finite-sum direct summands for local endomorphism rings.
- `Module.kaplansky_directSum_decomposition`: Kaplansky's decomposition lemma (AF 26.1).
- `Module.crawleyJonssonWarfield`, `Module.crawleyJonssonWarfield_of_finite`: Crawley–Jónsson–Warfield theorem (AF 26.5).
- `Module.isCountablyGenerated_directSum_nat_zmod_four`, `Module.isCountablyGenerated_directSum_nat_rat`, `Module.exists_isCompl_directSum_nat_zmod_four`, `Module.exists_isCompl_directSum_nat_rat`: concrete infinite direct-sum examples.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Crawley & Jónsson 1964](https://doi.org/10.2140/pjm.1964.14.797), *Refinements for infinite direct decompositions of algebraic systems*; [Warfield 1969](https://doi.org/10.1090/s0002-9939-1969-0242886-2), *A Krull-Schmidt Theorem for Infinite Sums of Modules*; [Kaplansky 1958](https://doi.org/10.2307/1970252), *Projective Modules*


### Kaplansky Countable Reduction and the Crawley--Jónsson--Warfield Direct Summand Theorem

`PaperLib.RingTheory.KrullSchmidt.CyclicallyPresentedSummand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KrullSchmidt/CyclicallyPresentedSummand.lean) · 14 public theorems · 0 definitions · 1,311 lines

This module establishes the direct-summand structure theory for arbitrary (possibly uncountable) direct sums of cyclically presented modules over commutative local rings, together with the underlying noncommutative Kaplansky and Crawley--Jónsson--Warfield decomposition theorems and a sharpness counterexample over `ℤ[√(-5)]`:

1. **Locality of quotient endomorphism rings and 2-exchange**:
- Over an associative local ring `R`, the endomorphism ring `Module.End R (R ⧸ I)` of the quotient by any proper two-sided ideal `I ≠ ⊤` is local (`IsLocalRing.isLocalRing_end_quotient`).
- Consequently, over a commutative local ring `R`, every cyclically presented `R`-module is either trivial or has a local endomorphism ring (`Module.IsCyclicallyPresented.subsingleton_or_isLocalRing_end`) and unconditionally satisfies Crawley--Jónsson's 2-exchange property (`Module.IsCyclicallyPresented.hasTwoExchange`).
2. **Kaplansky's countable reduction theorem**:
- Over any associative unital ring `R` (with no chain or locality assumptions), if an `R`-module `X` is the internal direct sum of countably generated (in particular, finitely generated) submodules `B i` (`i : ι`), then any complemented submodule `P` of `X` (`IsCompl P Q`) is the internal direct sum of countably generated submodules of `P` (`Module.exists_iSupIndep_nat_span_of_isCompl`, `Module.exists_iSupIndep_nat_span_of_isCompl_of_fg`), proved via Zorn's lemma on projection- closed coordinate subsets.
3. **The Crawley--Jónsson--Warfield direct summand theorem**:
- Combining finite Azumaya--Warfield summand splitting, countable exchange exhaustion, and Kaplansky's countable reduction shows that any complemented submodule `P` of an internal direct sum of countably generated or finitely generated `R`-modules `B i` whose nonzero members have local endomorphism rings is itself an internal direct sum of submodules each linearly isomorphic to some `B i` (`Module.exists_iSupIndep_linearEquiv_of_isCompl_of_nat_span`, `Module.exists_iSupIndep_linearEquiv_of_isCompl_of_isLocalRing_end`).
- Over a commutative local ring `R`, direct summands of direct sums of cyclically presented `R`-modules coincide with direct sums of cyclically presented `R`-modules (`Module.IsDirectSumOfCyclicallyPresented.of_isCompl_of_isLocalRing`, `Module.IsSummandOfDirectSumOfCyclicallyPresented.isDirectSumOfCyclicallyPresented`, `Module.isSummandOfDirectSumOfCyclicallyPresented_iff_of_isLocalRing`).
4. **Non-local sharpness over `ℤ[√(-5)]`**:
- Over the non-local commutative integral domain `Zsqrtd (-5)`, the non-principal projective ideal `I = Ideal.span {3, ⟨1, 1⟩}` is a direct summand of `Zsqrtd (-5) × Zsqrtd (-5)` (hence satisfies `PaperLib.Module.IsSummandOfDirectSumOfCyclicallyPresented`), yet is indecomposable and not cyclically presented, refuting `PaperLib.Module.IsDirectSumOfCyclicallyPresented` when locality of `R` is omitted (`Zsqrtd.not_isLocalRing_neg_five`, `Zsqrtd.isSummandOfDirectSumOfCyclicallyPresented_span_three_one_one`, `Zsqrtd.not_isDirectSumOfCyclicallyPresented_span_three_one_one`, `Module.exists_commRing_isDomain_isSummand_and_not_isDirectSumOfCyclicallyPresented`).

**Main declarations**

- `IsLocalRing.isLocalRing_end_quotient`, `Module.IsCyclicallyPresented.subsingleton_or_isLocalRing_end`, `Module.IsCyclicallyPresented.hasTwoExchange`: endomorphism locality of proper two-sided quotients of local rings and 2-exchange for cyclically presented modules over commutative local rings.
- `Module.exists_iSupIndep_nat_span_of_isCompl`, `Module.exists_iSupIndep_nat_span_of_isCompl_of_fg`: **Kaplansky's countable reduction theorem**.
- `Module.exists_iSupIndep_linearEquiv_of_isCompl_of_nat_span`, `Module.exists_iSupIndep_linearEquiv_of_isCompl_of_isLocalRing_end`, `Module.IsDirectSumOfCyclicallyPresented.of_isCompl_of_isLocalRing`, `Module.IsSummandOfDirectSumOfCyclicallyPresented.isDirectSumOfCyclicallyPresented`, `Module.isSummandOfDirectSumOfCyclicallyPresented_iff_of_isLocalRing`: **Crawley--Jónsson--Warfield direct summand theorem** and its specialization to cyclically presented modules over commutative local rings.
- `Zsqrtd.not_isLocalRing_neg_five`, `Zsqrtd.isSummandOfDirectSumOfCyclicallyPresented_span_three_one_one`, `Zsqrtd.not_isDirectSumOfCyclicallyPresented_span_three_one_one`, `Module.exists_commRing_isDomain_isSummand_and_not_isDirectSumOfCyclicallyPresented`: non-local sharpness counterexample over `Zsqrtd (-5)`.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Warfield 1969](https://doi.org/10.1090/s0002-9939-1969-0242886-2), *A Krull-Schmidt Theorem for Infinite Sums of Modules*; [Crawley & Jónsson 1964](https://doi.org/10.2140/pjm.1964.14.797), *Refinements for infinite direct decompositions of algebraic systems*; [Kaplansky 1958](https://doi.org/10.2307/1970252), *Projective Modules*


### The Two-Exchange Property, Warfield's Theorem, and Noetherian Decompositions

`PaperLib.RingTheory.KrullSchmidt.ExchangeProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KrullSchmidt/ExchangeProperty.lean) · 23 public theorems · 1 definitions · 650 lines

This module develops the module-theoretic exchange framework underlying Krull–Schmidt–Azumaya theory beyond finite length, complementing `TauCeti.RingTheory.KrullSchmidt`:

1. **Noetherian indecomposable decompositions**: dual to `TauCeti`'s Artinian existence theorem, ascending well-founded induction on the complement `K` of a direct summand `Q` decomposes every complemented submodule — and hence every Noetherian module — into a finite direct sum of indecomposable submodules (`Module.exists_finset_isIndecomposableModule_of_isCompl`, `Module.exists_isInternal_isIndecomposableModule_of_isNoetherian`).
2. **Crawley–Jónsson's 2-exchange property** (`Module.HasTwoExchange`): a module `M` has the 2-exchange property when, in every ambient module `X = M' ⊕ N = B₁ ⊕ B₂` in the same universe with `M ≃ₗ[A] M'`, there exist `C₁ ≤ B₁` and `C₂ ≤ B₂` satisfying `X = M' ⊕ (C₁ ⊔ C₂)`.
3. **Warfield's theorem** (`Module.isLocalRing_end_iff_isIndecomposableModule_and_hasTwoExchange`): `Module.End A M` is a local ring if and only if `M` is indecomposable and has 2-exchange.
4. **Finite-sum closure and Crawley–Jónsson–Azumaya summand refinement**: subsingleton (zero-module) closure (`Module.hasTwoExchange_of_subsingleton`), binary product, finite indexed product, and finite external direct-sum closure (`Module.HasTwoExchange.prod`, `Module.HasTwoExchange.pi`, `Module.HasTwoExchange.directSum`), 2-exchange for finite-length modules (`Module.hasTwoExchange_of_isFiniteLength`), and refinement of an arbitrary finite internal direct sum `⨆ i, B i = ⊤` (without indecomposability on `B i`) against a summand with local endomorphism ring (`Module.exists_isCompl_and_le_of_isLocalRing_end`).
5. **Domain-authentic witnesses**: positive witnesses on `ℚ` and `ℚ × ℚ`, and negative witness on the indecomposable Noetherian `ℤ`-module `ℤ` (`Module.not_hasTwoExchange_int`).

**Main declarations**

- `Module.exists_finset_isIndecomposableModule_of_isCompl`, `Module.exists_finset_isIndecomposableModule_sup_eq_top`, `Module.exists_isInternal_isIndecomposableModule_of_isNoetherian`, `Module.exists_linearEquiv_directSum_isIndecomposableModule_of_isNoetherian`, `Module.exists_isCompl_isIndecomposableModule_of_isNoetherian`: Noetherian existence of finite indecomposable decompositions and indecomposable direct summands.
- `Module.HasTwoExchange`, `Module.hasTwoExchange_iff`, `Module.hasTwoExchange_of_subsingleton`, `Module.instHasTwoExchangeSubsingleton`, `Module.HasTwoExchange.of_linearEquiv`, `Module.hasTwoExchange_congr`: Crawley–Jónsson's 2-exchange property, subsingleton (zero-module) closure, and linear-equivalence invariance.
- `Module.hasTwoExchange_of_isLocalRing_end`, `Module.isLocalRing_end_of_hasTwoExchange`, `Module.isLocalRing_end_iff_isIndecomposableModule_and_hasTwoExchange`: **Warfield's theorem**.
- `Module.HasTwoExchange.prod`, `Module.instHasTwoExchangeProd`, `Module.HasTwoExchange.pi`, `Module.instHasTwoExchangePi`, `Module.HasTwoExchange.fin_pi`, `Module.HasTwoExchange.directSum`, `Module.instHasTwoExchangeDirectSum`, `Module.HasTwoExchange.fin_directSum`, `Module.hasTwoExchange_of_isFiniteLength`: binary product, finite indexed product, and finite external direct-sum closure, and finite-length 2-exchange.
- `Module.exists_isCompl_and_le_of_isLocalRing_end`: **Crawley–Jónsson–Azumaya summand refinement**.
- `Module.hasTwoExchange_rat`, `Module.hasTwoExchange_rat_prod`, `Module.isIndecomposableModule_int`, `Module.not_hasTwoExchange_int`: nontrivial witnesses.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Warfield 1972](https://doi.org/10.1007/bf01419573), *Exchange rings and decompositions of modules*; [Crawley & Jónsson 1964](https://doi.org/10.2140/pjm.1964.14.797), *Refinements for infinite direct decompositions of algebraic systems*; [Azumaya 1950](https://doi.org/10.1017/s002776300002290x), *Corrections and Supplementaries to My Paper concerning Krull-Remak-Schmidt's Theorem*


### Finite Monoid Idempotents, Finite Local Rings, Galois-Ring Lifts, and Bass–Krull–Schmidt

`PaperLib.RingTheory.KrullSchmidt.FiniteLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KrullSchmidt/FiniteLocal.lean) · 24 public theorems · 0 definitions · 750 lines

Finite-quotient and nilpotent-kernel criteria for idempotents, locality of rings, Galois-ring lifts of finite fields, and the categorical Bass / Krull–Schmidt theorem for objects whose endomorphism rings admit a nil-kernel homomorphism to a finite ring.

**Main declarations**

- `exists_pow_isIdempotentElem`, `exists_pow_isIdempotentElem_of_nil_ker`
- `isLocalRing_of_forall_not_isUnit_isNilpotent`, `isLocalRing_of_idempotent_eq_zero_or_one_of_nil_ker_finite`, `IsLocalRing.isIndecomposableRing`
- `isLocalRing_of_finite_of_isIndecomposableRing`, `isLocalRing_iff_isIndecomposableRing_of_finite`, `isNilpotent_of_mem_maximalIdeal_of_finite`, `exists_maximalIdeal_pow_eq_bot_of_finite`, `exists_prime_charP_residueField_of_finite`, `exists_prime_charP_residueField_of_finite_of_isIndecomposableRing`, `exists_galoisRing_lift`
- `CategoryTheory.isLocalRing_end_of_indecomposable_of_nil_ker_finite`, `CategoryTheory.exists_iso_biproduct_indecomposable_of_nil_ker_finite`, `CategoryTheory.bass_krullSchmidt_refinement`, `CategoryTheory.exists_iso_of_indecomposable_of_iso_biprod_biproduct`, `CategoryTheory.bass_krullSchmidt_uniqueness`, `CategoryTheory.isKrullSchmidt_of_nil_ker_finite`, `CategoryTheory.isKrullSchmidt_fullSubcategory_of_nil_ker_finite`
- `isIndecomposableRing_zmod_four`, `isLocalRing_zmod_four`, `exists_galoisRing_lift_zmod_two`, `not_isIndecomposableRing_zmod_six`, `not_isLocalRing_zmod_six`

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Ganske & McDonald 1973](https://doi.org/10.1216/rmj-1973-3-4-521), *Finite local rings*; [Krause 2015](https://doi.org/10.1016/j.exmath.2015.10.001), *Krull–Schmidt categories and projective covers*; [Evans 1973](https://doi.org/10.2140/pjm.1973.46.115), *Krull-Schmidt and cancellation over local rings*


### Infinite Direct Sums: Azumaya's Exchange Lemma and Decomposition Theorem

`PaperLib.RingTheory.KrullSchmidt.InfiniteDirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KrullSchmidt/InfiniteDirectSum.lean) · 13 public theorems · 0 definitions · 965 lines

This module extends Krull–Schmidt–Azumaya decomposition theory from finite direct sums to arbitrary (possibly uncountable) direct sums of modules:

1. **Azumaya's exchange lemma for arbitrary direct sums**: when `M ≃ₗ[A] ⨁ i, G i` and `IsCompl N S` with `IsLocalRing (Module.End A N)`, examining the finite support of `eM x₀` for `0 ≠ x₀ ∈ N` yields an index `i₀` whose coordinate projection splits `N` onto a direct summand of `G i₀` (`Module.exists_isUnit_projection_of_directSum`, `Module.exists_isCompl_directSummand_of_directSum`). When `G i₀` is indecomposable, `N ≃ₗ[A] G i₀` and `N` exchanges with the `i₀`-th internal summand (`Module.exists_linearEquiv_and_isCompl_of_directSum`, `Module.exists_linearEquiv_and_isCompl_biSup_ne_of_iSupIndep`). Iterating yields finite-subset exchange (`Module.exists_embedding_linearEquiv_and_isCompl_of_iSupIndep`, `Module.exists_embedding_linearEquiv_and_isCompl_of_directSum`).
2. **Azumaya's Decomposition Theorem (Anderson–Fuller 12.6)**: if `(⨁ i : ι, G i) ≃ₗ[A] ⨁ k : κ, H k` with `∀ i, IsLocalRing (Module.End A (G i))` and `∀ k, TauCeti.IsIndecomposableModule A (H k)` (arbitrary index types `ι`, `κ`), then every `H k` is isomorphic to some `G i` (hence has local endomorphism ring), every isomorphism type `X` occurs with the same cardinal multiplicity on both sides (`Module.cardinal_lift_eq_of_infinite_directSum`, `Module.cardinal_eq_of_infinite_directSum`), and there exists a bijection `σ : ι ≃ κ` with `∀ i, Nonempty (G i ≃ₗ[A] H (σ i))` (`Module.exists_equiv_linearEquiv_of_infinite_directSumEquiv`, `Module.exists_equiv_linearEquiv_of_infinite_directSum_of_isLocalRing_end`, `Module.exists_equiv_linearEquiv_of_infinite_iSupIndep_of_isLocalRing_end`).

**Main declarations**

- `Module.exists_isUnit_projection_of_directSum`, `Module.exists_isCompl_directSummand_of_directSum`, `Module.exists_linearEquiv_and_isCompl_of_directSum`, `Module.exists_linearEquiv_and_isCompl_biSup_ne_of_iSupIndep`, `Module.exists_embedding_linearEquiv_and_isCompl_of_iSupIndep`, `Module.exists_embedding_linearEquiv_and_isCompl_of_directSum`: Azumaya's exchange lemma and finite-subset exchange for arbitrary direct sums.
- `Module.exists_linearEquiv_of_infinite_directSum`, `Module.isLocalRing_end_of_infinite_directSum`, `Module.cardinal_lift_eq_of_infinite_directSum`, `Module.cardinal_eq_of_infinite_directSum`, `Module.exists_equiv_linearEquiv_of_infinite_directSumEquiv`, `Module.exists_equiv_linearEquiv_of_infinite_directSum_of_isLocalRing_end`, `Module.exists_equiv_linearEquiv_of_infinite_iSupIndep_of_isLocalRing_end`: Azumaya's decomposition theorem (AF 12.6) for arbitrary direct sums.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Azumaya 1950](https://doi.org/10.1017/s002776300002290x), *Corrections and Supplementaries to My Paper concerning Krull-Remak-Schmidt's Theorem*; [Crawley & Jónsson 1964](https://doi.org/10.2140/pjm.1964.14.797), *Refinements for infinite direct decompositions of algebraic systems*


### Krull–Schmidt Multiplicities, Total Summand Counts, and Isomorphism Completeness

`PaperLib.RingTheory.KrullSchmidt.Multiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KrullSchmidt/Multiplicity.lean) · 42 public theorems · 3 definitions · 799 lines

This module completes the Krull–Schmidt multiplicity calculus on top of `TauCeti.RingTheory.KrullSchmidt.Multiplicity` and `Mathlib.RingTheory.Length`, establishing occurrence criteria for indecomposable direct summands, finite indexed product and external direct-sum additivity, the total indecomposable summand count `Module.indecomposableSummandCount` and its composition-length and semisimplicity characterizations, multiplicity isomorphism completeness for finite-length modules, and concrete nontrivial witnesses over `ℚ` and `ℤ`.

**Main declarations**

- `Module.indecomposableMultiplicity_ne_zero_iff`, `Module.indecomposableMultiplicity_pos_iff`, `Module.indecomposableMultiplicity_ne_zero_iff_exists_prod`: occurrence of `N` with positive Krull–Schmidt multiplicity iff `N` is an indecomposable direct summand of `M`.
- `Module.indecomposableMultiplicity_pi`, `Module.indecomposableMultiplicity_fin_pi`, `Module.indecomposableMultiplicity_directSum`, `Module.finite_of_linearEquiv_directSum_isIndecomposableModule`, `Module.indecomposableMultiplicity_eq_natCard_of_directSum`: additivity, index finiteness, and subtype-cardinality formulas for finite products and external direct sums.
- `Module.indecomposableSummandCount`: total number of indecomposable direct summands of an Artinian module, together with invariance, additivity, and length bounds (`Module.indecomposableMultiplicity_mul_length_le_length`, `Module.isFiniteLength_of_indecomposableMultiplicity_pos`, `Module.one_le_length_and_length_le_of_indecomposableMultiplicity_pos`, `Module.indecomposableSummandCount_coe_le_length`).
- `Module.indecomposableSummandCount_coe_eq_length_iff_isSemisimpleModule`: an Artinian module is semisimple if and only if its indecomposable summand count equals its composition length.
- `Module.nonempty_linearEquiv_iff_forall_isIndecomposableModule_multiplicity_eq`, `Module.nonempty_linearEquiv_iff_forall_indecomposableMultiplicity_eq`: multiplicity isomorphism completeness for finite-length modules.
- `Module.length_rat_fin_three`, `Module.indecomposableMultiplicity_int_zmod_four_self`, `Module.indecomposableMultiplicity_int_zmod_four_zmod_two`, `Module.length_int_zmod_four`, `Module.not_isSemisimpleModule_int_zmod_four`: explicit multiplicity, summand-count, and composition-length evaluations on `Fin 3 → ℚ` and `ZMod 4`.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Azumaya 1950](https://doi.org/10.1017/s002776300002290x), *Corrections and Supplementaries to My Paper concerning Krull-Remak-Schmidt's Theorem*; [Krause 2015](https://doi.org/10.1016/j.exmath.2015.10.001), *Krull–Schmidt categories and projective covers*


### Bass Stable Range One, Evans Cancellation, and Power Cancellation

`PaperLib.RingTheory.KrullSchmidt.PowerCancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KrullSchmidt/PowerCancellation.lean) · 30 public theorems · 3 definitions · 708 lines

This module develops **Bass stable range one** for semirings and rings, **Evans's cancellation theorem** for direct summands whose endomorphism rings have stable range one, **power cancellation** `Mⁿ ≃ₗ[A] Nⁿ → M ≃ₗ[A] N` (`0 < n`) for Noetherian, finite-length, and Henselian modules, and the equivalence between stable equivalence and isomorphism (together with freeness of finitely generated stably free modules) over rings whose endomorphism rings have stable range one or satisfy Krull–Schmidt cancellation.

**Main declarations**

- `Ring.HasStableRangeOne`, `Ring.hasStableRangeOne_iff`: Bass's stable range one mixin (`x * a + b = 1 → ∃ y, IsUnit (a + y * b)`) and its characterizing equivalence.
- `Ring.HasStableRangeOne.isDedekindFiniteMonoid`, `Ring.HasStableRangeOne.of_ringEquiv`, `Ring.hasStableRangeOne_congr`, `Ring.hasStableRangeOne_prod_iff`, `Ring.hasStableRangeOne_pi_iff`, `Ring.HasStableRangeOne.of_isLocalRing`, `Ring.hasStableRangeOne_quotient_jacobson_iff`, `Ring.hasStableRangeOne_mulOpposite_iff`, `Ring.hasStableRangeOne_moduleEndSelf_iff`, `Ring.HasStableRangeOne.of_isArtinianRing`: Dedekind-finiteness, isomorphism/product invariance, Jacobson-radical lifting, Vaserstein's opposite-ring symmetry, and local/commutative-Artinian instances.
- `Ring.hasStableRangeOne_rat_prod`, `Ring.not_isLocalRing_rat_prod`, `Ring.not_hasStableRangeOne_int`: concrete `[Nontrivial]` separation witnesses.
- `LinearEquiv.exists_linearEquiv_isUnit_snd_comp_inr_of_hasStableRangeOne_end`, `Module.nonempty_linearEquiv_of_prod_linearEquiv_of_hasStableRangeOne_end`, `Module.nonempty_linearEquiv_of_prod_fin_pi_of_hasStableRangeOne_end`: Evans's cancellation theorem.
- `Module.exists_sup_eq_and_disjoint_isIndecomposableModule_of_isCompl`, `Module.exists_prod_linearEquiv_of_prod_linearEquiv_pi_of_isLocalRing_end`, `Module.nonempty_linearEquiv_of_pi_linearEquiv_of_isNoetherian`, `Module.nonempty_linearEquiv_of_pi_linearEquiv_of_isFiniteLength`, `Module.nonempty_linearEquiv_of_pi_linearEquiv_of_henselianRing`, `Module.nonempty_fin_zero_pi_rat_and_isEmpty_linearEquiv`: Azumaya–Noetherian, finite-length, and Henselian power cancellation and sharpness at `n = 0`.
- `Module.stableEquivalent_iff_nonempty_linearEquiv_of_hasStableRangeOne_end`, `Module.stableEquivalent_iff_nonempty_linearEquiv_of_isLocalRing`, `Module.stableEquivalent_iff_nonempty_linearEquiv_of_isArtinianRing`, `Module.stableEquivalent_iff_nonempty_linearEquiv_of_henselianRing`, `Module.free_of_isStablyFree_of_hasStableRangeOne_end`, `Module.free_of_isStablyFree_of_isLocalRing`, `Module.free_of_isStablyFree_of_isArtinianRing`, `Module.free_of_isStablyFree_of_henselianRing`: stable equivalence rigidity and freeness of finitely generated stably free modules.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Evans 1973](https://doi.org/10.2140/pjm.1973.46.115), *Krull-Schmidt and cancellation over local rings*; [Warfield 1972](https://doi.org/10.1007/bf01419573), *Exchange rings and decompositions of modules*


### Bass Stable Range Two and Higher-Rank Stably Free Modules

`PaperLib.RingTheory.KrullSchmidt.StableRangeTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/KrullSchmidt/StableRangeTwo.lean) · 28 public theorems · 5 definitions · 960 lines

This module develops **Bass stable range two** (`Ring.HasStableRangeTwo`) for semirings and rings, proves **Bass's stable range two theorem** for arbitrary (not necessarily commutative) rings finitely generated as `ℤ`-modules, establishes freeness of higher-rank stably free modules (`2 ≤ r`) over rings of stable range two alongside freeness of rank-zero and rank-one stably free modules over commutative rings, and deduces the **Bass–Jacobinski higher-rank stably free theorem** and **commutative / cyclic group-ring stably free theorem** over `MonoidAlgebra ℤ G`.

**Main declarations**

- `Ring.HasStableRangeTwo`, `Ring.hasStableRangeTwo_iff`, `Ring.HasStableRangeOne.instHasStableRangeTwo`, `Ring.instHasStableRangeTwoSubsingleton`, `Ring.HasStableRangeTwo.of_ringEquiv`, `Ring.hasStableRangeTwo_congr`, `Ring.hasStableRangeTwo_prod_iff`, `Ring.instHasStableRangeTwoProd`, `Ring.hasStableRangeTwo_pi_iff`, `Ring.instHasStableRangeTwoPi`, `Ring.HasStableRangeTwo.of_surjective`, `Ring.hasStableRangeTwo_quotient_jacobson_iff`, `Ring.HasStableRangeTwo.exists_unimodular_pair_of_fin_sum`.
- `Ring.hasStableRangeOne_of_isArtinianRing`, `Ring.hasStableRangeOne_of_finite`, `Ring.HasStableRangeTwo.of_module_finite_int`, `Ring.instHasStableRangeTwoInt`, `Ring.hasStableRangeTwo_int`, `Ring.instHasStableRangeTwoMonoidAlgebraInt`, `Ring.hasStableRangeTwo_monoidAlgebra_int`, `Ring.hasStableRangeTwo_monoidAlgebra_int_perm_fin_three`, `Ring.exists_mul_ne_mul_monoidAlgebra_int_perm_fin_three`, `Ring.not_hasStableRangeOne_monoidAlgebra_int_perm_fin_three`.
- `Module.nonempty_ker_linearEquiv_fin_of_hasStableRangeTwo`, `Module.nonempty_linearEquiv_fin_of_prod_fin_equiv_of_hasStableRangeTwo`, `Module.free_of_prod_fin_equiv_of_hasStableRangeTwo`, `Module.subsingleton_of_prod_fin_equiv_self`, `Module.nonempty_linearEquiv_self_of_prod_fin_equiv_succ`, `Module.free_of_isStablyFree_of_commRing_of_hasStableRangeTwo`.
- `Module.finite_int_of_finite_monoidAlgebra_int`, `Module.free_int_of_finite_of_isStablyFree_monoidAlgebra_int`, `Module.exists_prod_fin_equiv_of_isStablyFree_monoidAlgebra_int`, `Module.free_of_isStablyFree_monoidAlgebra_int_of_card_lt_finrank`, `Module.free_of_isStablyFree_monoidAlgebra_int_of_commGroup`, `Module.free_of_isStablyFree_monoidAlgebra_int_of_isCyclic`.

**Sources**: Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Evans 1973](https://doi.org/10.2140/pjm.1973.46.115), *Krull-Schmidt and cancellation over local rings*


