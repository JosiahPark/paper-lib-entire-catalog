# Separable

Area `PaperLib.FieldTheory.Separable` of DeepMind's PaperLib: 6 modules, 145 public theorems, 9 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KaehlerJacobian` | 27 | Kähler Differential and Jacobian Criteria for Algebraic Independence and Invariant Fractions |
| `MacLane` | 33 | Mac Lane's Theorem, Geometric Reducedness, and Transcendental Separability |
| `PrimeDegree` | 19 | Prime-Degree Field Extensions: Separability Dichotomy and Subfield Rigidity |
| `Regular` | 22 | Regular Field Extensions and Domain Base Change |
| `RootCriteria` | 18 | Simple-Root Criteria, Root-Counting Separability, and Commuting Subalgebras |
| `SeparatingElement` | 26 | Separating Elements in Transcendence Degree One |

### Kähler Differential and Jacobian Criteria for Algebraic Independence and Invariant Fractions

`PaperLib.FieldTheory.Separable.KaehlerJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Separable/KaehlerJacobian.lean) · 27 public theorems · 6 definitions · 799 lines

Flags: 2 formalization caveats

Formalizes: (1) the Kähler differential criterion for algebraic independence over transcendentally separable and perfect field extensions (`Algebra.algebraicIndependent_of_linearIndependent_kaehlerDifferential`, `Algebra.algebraicIndependent_of_linearIndependent_kaehlerDifferential_of_perfectField`); (2) gradients and the conormal kernel presentation over fraction fields of affine domains (`MvPolynomial.fractionGradient`, `MvPolynomial.finsuppFractionGradient`, `KaehlerDifferential.mvPolynomialFractionMap`, `KaehlerDifferential.mvPolynomialPiFractionMap`, `KaehlerDifferential.isLocalizedModule_map_fractionRing`, `KaehlerDifferential.ker_mvPolynomialFractionMap`, `KaehlerDifferential.ker_mvPolynomialFractionMap_of_localization`); (3) the Jacobian matrix rank criterion (`MvPolynomial.quotientFractionGradient`, `KaehlerDifferential.mvPolynomialPiFractionMap_quotientFractionGradient`, `Algebra.algebraicIndependent_of_rank_jacobian`); (4) finite-group invariant fraction quotients and the Reynolds operator (`MulSemiringAction.exists_fixedPoints_div_of_isFractionRing`, `MulSemiringAction.exists_fixedPoints_div_of_mem_fixedPoints`, `MulSemiringAction.reynoldsOperator`); and (5) positive and characteristic-$2$ sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`Algebra.algebraicIndependent_of_linearIndependent_kaehlerDifferential`, `Algebra.algebraicIndependent_of_linearIndependent_kaehlerDifferential_of_perfectField`, `fractionGradient`, `fractionGradient_def`, `fractionGradient_apply`, `finsuppFractionGradient`, `finsuppFractionGradient_def`, `finsuppFractionGradient_apply`, `mvPolynomialFractionMap`, `mvPolynomialFractionMap_single`, `mvPolynomialFractionMap_finsuppFractionGradient`, `mvPolynomialPiFractionMap`, `mvPolynomialPiFractionMap_single`, `mvPolynomialPiFractionMap_fractionGradient`, `isLocalizedModule_map_fractionRing`, `ker_mvPolynomialFractionMap`, `ker_mvPolynomialFractionMap_of_localization`, `quotientFractionGradient`, `quotientFractionGradient_def`, `quotientFractionGradient_apply`, `KaehlerDifferential.mvPolynomialPiFractionMap_quotientFractionGradient`, `Algebra.algebraicIndependent_of_rank_jacobian`, `exists_fixedPoints_div_of_isFractionRing`, `exists_fixedPoints_div_of_mem_fixedPoints`, `reynoldsOperator`, `reynoldsOperator_def`, `reynoldsOperator_smul`, `reynoldsOperator_of_invariant`, `reynoldsOperator_add`, `reynoldsOperator_smul_invariant`, `Algebra.algebraicIndependent_fractionRing_mvPolynomial_div_add`, `KaehlerDifferential.D_adjoinPthRoots_ratFunc_zmod_two_ne_zero`, `Algebra.not_algebraicIndependent_adjoinPthRoots_ratFunc_zmod_two`

**Literature-linked results**

- *theorem, exact match* — Kähler differential criterion for algebraic independence over transcendentally separable and perfect field extensions. (2 declarations; Eisenbud 1995; Matsumura 1987)
- *theorem, exact match* — Localization of Kähler differentials at non-zero-divisors and the conormal kernel presentation for fraction fields of affine domains. (3 declarations; Eisenbud 1995; Matsumura 1987)
- *theorem, close match* — Quotient gradient and Jacobian matrix rank criterion for algebraic independence of rational functions on an affine domain. (3 declarations; Eisenbud 1995; Sturmfels 2008)
- *theorem, exact match* — Invariant fraction quotients in fraction fields of domains under finite-group actions and equivariance/projection properties of the Reynolds operator. (6 declarations; Sturmfels 2008)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Sturmfels 2008](https://doi.org/10.1007/978-3-211-77417-5), *Algorithms in Invariant Theory*


### Mac Lane's Theorem, Geometric Reducedness, and Transcendental Separability

`PaperLib.FieldTheory.Separable.MacLane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Separable/MacLane.lean) · 33 public theorems · 1 definitions · 776 lines

This module formalizes Mac Lane's characterization of transcendentally separable field extensions, separating transcendence bases, Frobenius linear-independence criteria via $p$-th root tensor products, reduced base change for purely transcendental and separably generated extensions, tower and subextension closure properties, and linear disjointness from purely inseparable extensions.

**Main declarations**

- `Algebra.IsSeparatingTranscendenceBasis`: predicate that a subset `s : Set K` is a transcendence basis of `K / k` over which `K` is separable algebraic (`IsTranscendenceBasis k ((↑) : s → K)` and `Algebra.IsSeparable (IntermediateField.adjoin k s) K`).
- `Algebra.isSeparatingTranscendenceBasis_def`, `Algebra.isSeparatingTranscendenceBasis_iff`, `Algebra.isSeparablyGenerated_iff_exists_isSeparatingTranscendenceBasis`, `Algebra.isSeparatingTranscendenceBasis_empty_iff`, `AlgEquiv.isSeparatingTranscendenceBasis_image`: basic API and invariance under `k`-algebra equivalences for separating transcendence bases.
- `Algebra.linearIndepOn_pow_of_isReduced_adjoinPthRoots_tensorProduct`, `Algebra.isReduced_adjoinPthRoots_tensorProduct_of_linearIndepOn_pow`, `Algebra.isReduced_adjoinPthRoots_tensorProduct_iff`, `Algebra.frobenius_linearIndepOn_tfae`: equivalence of reducedness of `AdjoinPthRoots k ⊗[k] A` with preservation of `k`-linear independence by the $p$-th power map on arbitrary or finite subsets of a reduced commutative `k`-algebra `A`.
- `Algebra.isReduced_fractionRing_mvPolynomial_tensorProduct`, `Algebra.IsSeparablyGenerated.isReduced_tensorProduct`, `Algebra.IsSeparablyGenerated.isGeometricallyReduced`: reducedness of `FractionRing (MvPolynomial σ k) ⊗[k] A` and `K ⊗[k] A` for every reduced commutative `k`-algebra `A` when `K / k` is separably generated, together with geometric reducedness of `K / k`.
- `Algebra.IsTranscendentalSeparable.isReduced_tensorProduct`, `Algebra.isTranscendentalSeparable_iff_isGeometricallyReduced`, `Algebra.isTranscendentalSeparable_iff_isReduced_adjoinPthRoots_tensorProduct`, `Algebra.isTranscendentalSeparable_iff_linearIndepOn_pow`, `Algebra.isTranscendentalSeparable_iff_forall_finset_linearIndepOn_pow`, `Algebra.isTranscendentalSeparable_tfae`: Mac Lane's theorem equating transcendental separability, universal reduced base change, geometric reducedness, reducedness of `AdjoinPthRoots k ⊗[k] K`, and preservation of `k`-linear independence under `(· ^ p)`.
- `Algebra.isSeparablyGenerated_iff_isTranscendentalSeparable`, `Algebra.isSeparablyGenerated_iff_isGeometricallyReduced`, `Algebra.isSeparablyGenerated_iff_exists_finset_isSeparatingTranscendenceBasis`: equivalences with separable generation and finite separating transcendence bases for finitely generated field extensions (`Algebra.EssFiniteType k K`).
- `Algebra.IsSeparablyGenerated.toIsTranscendentalSeparable`, `Algebra.IsTranscendentalSeparable.tower_bot`, `Algebra.IsTranscendentalSeparable.of_algHom`, `Algebra.IsTranscendentalSeparable.isSeparablyGenerated_of_essFiniteType`, `Algebra.IsTranscendentalSeparable.trans`, `Algebra.IsSeparablyGenerated.trans`: permanence properties under subextensions, embeddings, and field towers.
- `Algebra.IsTranscendentalSeparable.isDomain_tensorProduct_of_isPurelyInseparable`, `Algebra.IsTranscendentalSeparable.isField_tensorProduct_of_isPurelyInseparable`, `Algebra.IsTranscendentalSeparable.linearDisjoint_of_isPurelyInseparable`, `Algebra.isTranscendentalSeparable_of_linearDisjoint_adjoinPthRoots`: tensor-field and linear disjointness criteria with purely inseparable extensions and `AdjoinPthRoots k`.
- `RatFunc.isSeparatingTranscendenceBasis_singleton_X`, `RatFunc.instIsSeparablyGenerated`, `RatFunc.not_isAlgebraic`, `AdjoinPthRoots.not_isTranscendentalSeparable_ratFunc_zmod_two`, `AdjoinPthRoots.not_isSeparablyGenerated_ratFunc_zmod_two`, `AdjoinPthRoots.not_surjective_algebraMap_ratFunc_zmod_two`: concrete `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Mac Lane's theorem characterizing transcendentally separable field extensions via geometric reducedness, reducedness of k^{1/p} ⊗_k K, preservation of linear independence under Frobenius p-th powers, and finite separating transcendence bases. (13 declarations; Mac Lane 1939; Bourbaki 1990; Lang 2002; Matsumura 1987)
- *theorem, exact match* — Subextension descent, tower transitivity, and linear disjointness from purely inseparable extensions (and k^{1/p}) for transcendentally separable field extensions. (9 declarations; Mac Lane 1939; Lang 2002; Bourbaki 1990)

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Mac Lane 1939](https://doi.org/10.1215/s0012-7094-39-00532-6), *Modular fields. I. Separating transcendence bases*


### Prime-Degree Field Extensions: Separability Dichotomy and Subfield Rigidity

`PaperLib.FieldTheory.Separable.PrimeDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Separable/PrimeDegree.lean) · 19 public theorems · 0 definitions · 512 lines

For a field extension `L / K` whose vector-space dimension `Module.finrank K L = p` is prime, the multiplicativity identity `[L : K] = [L : K]_s [L : K]_i` leaves no strictly intermediate factorization: `L / K` is either separable (`[L : K]_s = p` and `[L : K]_i = 1`) or purely inseparable (`[L : K]_s = 1` and `[L : K]_i = p`). Building on `TauCeti.FieldTheory.Separable.PrimeDegree` and `TauCeti.FieldTheory.PurelyInseparable.Exponent`, this module establishes the full separability dichotomy, degree-pair classification, base and top characteristic forcing (`CharP K p` and `CharP L p`), pure-inseparability exponent equality (`IsPurelyInseparable.exponent K L = 1`), `p`-th power characterizations in characteristic `p`, and quadratic specializations.

**Main results**

- `PaperLib.Algebra.isSeparable_or_isPurelyInseparable_of_finrank_prime`: a prime-degree field extension is either separable or purely inseparable.
- `PaperLib.Algebra.isSeparable_iff_not_isPurelyInseparable_of_finrank_prime`: a prime-degree field extension is separable if and only if it is not purely inseparable.
- `PaperLib.Field.finSepDegree_and_finInsepDegree_of_finrank_prime`: in prime degree `p`, either `([L : K]_s, [L : K]_i) = (p, 1)` or `([L : K]_s, [L : K]_i) = (1, p)`.
- `PaperLib.Algebra.charP_of_finrank_prime_of_not_isSeparable`, `PaperLib.Algebra.charP_top_of_finrank_prime_of_not_isSeparable`, `PaperLib.Algebra.isSeparable_of_finrank_prime_of_charP_ne`: an inseparable extension of prime degree `p` forces characteristic `p` on both `K` and `L`, so any prime-degree extension in characteristic `q ≠ p` (including `q = 0`) is separable.
- `PaperLib.IsPurelyInseparable.exponent_eq_one_of_finrank_prime`: a finite purely inseparable extension of prime degree has exponent equal to `1`.
- `PaperLib.Algebra.not_isSeparable_iff_forall_pow_mem_of_finrank_eq_prime`, `PaperLib.Algebra.isSeparable_iff_exists_pow_notMem_of_finrank_eq_prime`: in prime characteristic `p`, an extension of degree `p` is inseparable iff every `p`-th power lies in `K`, and separable iff some `p`-th power lies outside `K`.
- `PaperLib.Algebra.finrank_eq_two_and_charP_two_of_finrank_le_two_of_not_isSeparable`, `PaperLib.Algebra.not_isSeparable_iff_forall_sq_mem_of_finrank_eq_two`, `PaperLib.Algebra.isSeparable_iff_exists_sq_notMem_of_finrank_eq_two`: quadratic inseparability forces degree `2`, characteristic `2`, and squares in `K`, with sharp characteristic-`2` equivalences.
- `PaperLib.IntermediateField.adjoin_simple_eq_top_of_finrank_prime`, `PaperLib.minpoly.natDegree_eq_finrank_of_finrank_prime`, `PaperLib.Algebra.isSeparable_iff_isSeparable_of_finrank_prime`, `PaperLib.Algebra.isSeparable_iff_derivative_minpoly_ne_zero_of_finrank_prime`: primitive generation, minimal-polynomial degree, and derivative separability criteria for any element outside `K` in a prime-degree extension.
- `PaperLib.IntermediateField.adjoin_range_pow_le_of_finrank_eq_prime_of_not_isSeparable`, `PaperLib.IntermediateField.sup_adjoin_simple_eq_top_of_finrank_eq_prime_of_not_isSeparable`, `PaperLib.IntermediateField.subsingleton_setOf_finrank_eq_prime_and_not_isSeparable`: containment of `p`-th powers, compositum triviality with a separating simple subfield, and subsingleton uniqueness of inseparable prime-index intermediate fields.

**Literature-linked results**

- *theorem, exact match* — Dichotomy between separability and pure inseparability of exponent 1 for field extensions of prime degree p, forcing char(K) = p in the inseparable case. (8 declarations; Steinitz 1910; Lang 2002; Bourbaki 1990)
- *theorem, close match* — Primitive generation of prime-degree field extensions by any non-base element and uniqueness of inseparable prime-index subfields below a simple separable generator. (5 declarations; Lang 2002; Bourbaki 1990)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Steinitz 1910](https://doi.org/10.1515/crll.1910.137.167), *Algebraische Theorie der Körper.*


### Regular Field Extensions and Domain Base Change

`PaperLib.FieldTheory.Separable.Regular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Separable/Regular.lean) · 22 public theorems · 1 definitions · 441 lines

Following Weil and Lang, a field extension `F / k` is *regular* (`Algebra.IsRegularExtension k F`) if `F / k` is transcendentally separable (`Algebra.IsTranscendentalSeparable k F`) and `k` is integrally closed (equivalently, algebraically closed) in `F` (`IsIntegrallyClosedIn k F`).

**Main declarations**

- `Algebra.IsRegularExtension`: typeclass predicate asserting that a field extension `F / k` is transcendentally separable and `k` is integrally closed in `F`.
- `Algebra.isRegularExtension_def`, `Algebra.isRegularExtension_iff`, `Algebra.isRegularExtension_iff_algebraicClosure_eq_bot`, `Algebra.IsRegularExtension.isGeometricallyReduced`, `Algebra.IsRegularExtension.algebraicClosure_eq_bot`, `Algebra.IsRegularExtension.mem_range_algebraMap_of_isAlgebraic`, `AlgEquiv.isRegularExtension`, `AlgEquiv.isRegularExtension_iff`: foundational API, geometric reducedness, triviality of the relative algebraic closure `algebraicClosure k F = ⊥`, constant descent for algebraic elements, and invariance under `k`-algebra equivalences.
- `Algebra.IsRegularExtension.isDomain_tensorProduct`, `Algebra.IsRegularExtension.isDomain_tensorProduct'`, `Algebra.IsRegularExtension.of_isDomain_tensorProduct_of_isAlgClosed`, `Algebra.IsRegularExtension.of_isDomain_tensorProduct_of_isAlgClosed'`, `Algebra.isRegularExtension_iff_isGeometricallyReduced_and_isIntegrallyClosedIn`, `Algebra.isRegularExtension_iff_isDomain_algebraicClosure_tensorProduct`, `Algebra.isRegularExtension_iff_isDomain_tensorProduct_algebraicClosure`, `Algebra.isRegularExtension_tfae`: equivalence of regularity of `F / k` with geometric reducedness plus exact constants, with `F ⊗[k] A` being an integral domain for every commutative `k`-algebra domain `A` (and for every field extension `L / k`), with `AlgebraicClosure k ⊗[k] F` being an integral domain, and with `Ω ⊗[k] F` being an integral domain for some algebraically closed `k`-field `Ω`.
- `Algebra.instIsRegularExtensionFractionRingMvPolynomial`, `RatFunc.instIsRegularExtension`, `Algebra.IsRegularExtension.of_isAlgClosed`, `Algebra.isRegularExtension_iff_isIntegrallyClosedIn_of_perfectField`, `Algebra.IsRegularExtension.of_algHom`, `Algebra.IsRegularExtension.tower_bot`, `Algebra.IsRegularExtension.trans`, `Algebra.IsRegularExtension.of_isFractionRing_tensorProduct`, `Algebra.IsRegularExtension.fractionRing_tensorProduct`: permanence of regularity for purely transcendental extensions, extensions of algebraically closed and perfect fields, subextensions, towers, and fraction fields of `F ⊗[k] K`.
- `Algebra.exists_isSeparable_and_not_isRegularExtension_rat_witness`, `Algebra.exists_isIntegrallyClosedIn_and_not_isRegularExtension_witness`: `[Nontrivial]` witnesses establishing the independence of transcendental separability and exactness of the constant field.

**Literature-linked results**

- *theorem, exact match* — Characterization of regular field extensions F/k via geometric reducedness with exact constants and integrality of tensor products F ⊗_k A and k̄ ⊗_k F. (6 declarations; Weil 1946; Lang 2002; Bourbaki 1990; Matsumura 1987)
- *theorem, exact match* — Permanence of regularity for purely transcendental extensions, extensions of algebraically closed and perfect fields, subextensions, towers, and fraction fields of base-changed tensor products. (8 declarations; Lang 2002; Bourbaki 1990; Stichtenoth 2009)

**Sources**: [Weil 1946](https://doi.org/10.1090/coll/029), *Foundations of Algebraic Geometry*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*


### Simple-Root Criteria, Root-Counting Separability, and Commuting Subalgebras

`PaperLib.FieldTheory.Separable.RootCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Separable/RootCriteria.lean) · 18 public theorems · 0 definitions · 373 lines

Flags: 1 formalization caveat

This module develops three foundational criteria and permanence laws for algebraic separability:

1. **Simple-root characterizations in possibly noncommutative domains**: an element `y` of a domain `A` (not assumed commutative or finite-dimensional) over a field `K` is separable over `K` if and only if `y` is a simple root of some polynomial `p ∈ K[X]` (`aeval y p = 0` and `aeval y (derivative p) ≠ 0`), if and only if `y` is integral over `K` and `aeval y (derivative (minpoly K y)) ≠ 0`. When `L = K⟮y⟯` is a simple field extension, this is equivalent to `L / K` being finite-dimensional and separable.
2. **Distinct-root counting characterizations of polynomial separability**: for any polynomial `p ∈ F[X]` and field extension `E / F`, `Fintype.card (p.rootSet E) ≤ p.natDegree` holds unconditionally, and for `p ≠ 0` the lower bound `p.natDegree ≤ Fintype.card (p.rootSet E)`, the equality `Fintype.card (p.rootSet E) = p.natDegree`, the conjunction `(p.map (algebraMap F E)).Splits ∧ p.Separable`, and `Nonempty (p.rootSet E ≃ Fin p.natDegree)` are equivalent without any prior splitting hypothesis. In particular, `p` is separable over `F` if and only if `p.natDegree ≤ Fintype.card (p.rootSet E)` in some field extension `E / F`.
3. **Tower invariance and commuting generator subalgebras in noncommutative domains**: along a separable field extension `L / K` inside a tower `K → L → A` into a domain `A`, separability of elements, of `L`-subalgebras, and of `A` itself is invariant between `K` and `L`. Furthermore, a pairwise commuting subset `s ⊆ A` of `K`-separable elements generates an integral commutative subalgebra `Algebra.adjoin K s` that is a field (and finite-dimensional over `K` when `s` is finite).

**Main declarations**

- `IsSeparable.of_aeval_derivative_ne_zero`
- `isSeparable_iff_exists_aeval_eq_zero_and_derivative_ne_zero`
- `isSeparable_iff_isIntegral_and_aeval_derivative_minpoly_ne_zero`
- `isSeparable_tfae`
- `Algebra.finiteDimensional_and_isSeparable_iff_exists_aeval_derivative_ne_zero`
- `Polynomial.card_rootSet_le_natDegree`
- `Polynomial.natDegree_le_card_rootSet_iff`
- `Polynomial.card_rootSet_eq_natDegree_iff`
- `Polynomial.rootSet_tfae`
- `Polynomial.separable_iff_exists_natDegree_le_card_rootSet`
- `isSeparable_iff_of_isSeparable_tower`
- `Subalgebra.isSeparable_restrictScalars_iff`
- `Algebra.isSeparable_iff_of_isSeparable_tower`
- `Set.Pairwise.isIntegral_adjoin_of_isSeparable`
- `Set.Pairwise.isField_adjoin_of_isSeparable`
- `Set.Pairwise.finiteDimensional_adjoin_of_isSeparable`
- `Polynomial.rootSet_rat_separable_and_inseparable_witness`
- `isSeparable_and_not_isSeparable_adjoinPthRoots_ratFunc_zmod_two_witness`

**Literature-linked results**

- *theorem, exact match* — Characterization of algebraic separability via simple roots (p(y) = 0 and p'(y) ≠ 0) and nonvanishing of the minimal polynomial derivative. (5 declarations; Lang 2002; Bourbaki 1990)
- *theorem, exact match* — Distinct-root counting criteria: a nonzero polynomial splits into distinct linear factors over E iff |Z_E(p)| = deg(p), and is separable iff some extension achieves deg(p) ≤ |Z_E(p)|. (5 declarations; Lang 2002; Bourbaki 1990; Steinitz 1910)
- *theorem, broader than source* — Tower invariance of separability and subfield generation by pairwise-commuting separable elements, generalized from commutative field extensions to arbitrary domains over a field. (6 declarations; Lang 2002; Bourbaki 1990)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Steinitz 1910](https://doi.org/10.1515/crll.1910.137.167), *Algebraische Theorie der Körper.*


### Separating Elements in Transcendence Degree One

`PaperLib.FieldTheory.Separable.SeparatingElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Separable/SeparatingElement.lean) · 26 public theorems · 1 definitions · 422 lines

This module formalizes separating elements (separating parameters) of field extensions `F / k`: elements `x : F` that are transcendental over `k` and over whose simple subfield `k⟮x⟯` the ambient field `F` is separable algebraic. We identify separating elements with singleton separating transcendence bases, deduce separable generation, geometric reducedness, transcendental separability, transcendence degree one, reduced and domain base-change theorems, and finite dimensionality over `k⟮x⟯` for finitely generated extensions. In transcendence degree one under `Algebra.EssFiniteType k F`, we establish the equivalence of the existence of a separating element with separable generation, transcendental separability, and geometric reducedness (automatic over a perfect base field), together with the purely inseparable obstruction from elements outside `k` having a `q ^ n`-th power in `k`.

**Main declarations**

- `Algebra.IsSeparatingElement`: predicate that `x : F` is transcendental over `k` and `F` is separable over `k⟮x⟯`.
- `Algebra.isSeparatingElement_def`, `Algebra.isSeparatingElement_iff`, `Algebra.IsSeparatingElement.transcendental`, `Algebra.IsSeparatingElement.isSeparable_adjoin`, `Algebra.IsSeparatingElement.isAlgebraic_adjoin`, `AlgEquiv.isSeparatingElement_apply`, `AlgEquiv.isSeparatingElement_iff`: foundational API and invariance under `k`-algebra equivalences.
- `Algebra.isSeparatingElement_iff_isSeparatingTranscendenceBasis_singleton`, `Algebra.IsSeparatingElement.isSeparablyGenerated`, `Algebra.IsSeparatingElement.isGeometricallyReduced`, `Algebra.IsSeparatingElement.isTranscendentalSeparable`, `Algebra.IsSeparatingElement.trdeg_eq_one`, `Algebra.IsSeparatingElement.isReduced_tensorProduct`, `Algebra.IsSeparatingElement.isDomain_tensorProduct`: singleton separating transcendence basis characterization, permanence to separable generation and geometric reducedness, transcendence degree one, and reduced/domain tensor-product consequences.
- `Algebra.IsSeparatingElement.finiteDimensional_adjoin`, `Algebra.exists_isSeparatingElement_iff_isGeometricallyReduced`, `Algebra.exists_isSeparatingElement_iff_isSeparablyGenerated`, `Algebra.exists_isSeparatingElement_iff_isTranscendentalSeparable`, `Algebra.exists_isSeparatingElement_tfae`, `Algebra.exists_isSeparatingElement_of_perfectField`: finiteness over `k⟮x⟯` and equivalences for the existence of separating elements in finitely generated extensions of transcendence degree one.
- `Algebra.not_isSeparatingElement_of_pow_mem`, `Algebra.not_exists_isSeparatingElement_of_pow_mem`: purely inseparable obstruction to separating elements from elements outside `(algebraMap k F).range` with a `q ^ n`-th power in `(algebraMap k F).range`.
- `RatFunc.isSeparatingElement_X`, `RatFunc.isSeparatingElement_X_sub_inv`, `RatFunc.not_isSeparatingElement_C`, `RatFunc.not_exists_isSeparatingElement_adjoinPthRoots_ratFunc_zmod_two`: concrete `[Nontrivial]` positive and negative witnesses at both the element and extension levels.

**Literature-linked results**

- *theorem, exact match* — Existence of separating elements in finitely generated extensions of transcendence degree one (including automatic existence over perfect base fields) and purely inseparable obstruction. (11 declarations; Mac Lane 1939; Stichtenoth 2009; Bourbaki 1990)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Mac Lane 1939](https://doi.org/10.1215/s0012-7094-39-00532-6), *Modular fields. I. Separating transcendence bases*


