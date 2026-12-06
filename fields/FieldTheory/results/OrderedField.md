# Ordered Field

Area `PaperLib.FieldTheory.OrderedField` of DeepMind's PaperLib: 7 modules, 462 public theorems, 72 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinSchreierReal/FormallyRealCone` | 114 | Quadratic Preorderings, Ordering Cones, and Artin–Schreier Theory of Formally Real Fields |
| `ArtinSchreierSerreReal/RealClosureLevel` | 40 | Formally Real Fields, Artin's Sum-of-Squares Theorem, Real Closures, and Pfister's Level Theorem |
| `EuclideanField/Basic` | 72 | Set-Theoretic Field Orderings, Euclidean Fields, and Quadratic Closure |
| `EuclideanField/Complexification` | 29 | Odd-Degree Permanence, Complexification, and Artin–Schreier Closure |
| `HarrisonSignaturePfister/PfisterLocalGlobal` | 82 | Space of Orderings, Total Signature, and Pfister's Local-Global Principle |
| `SignMatrixTarskiInterop/SignMatrixBridge` | 58 | Ordered-Field Bridge for Sign-Determination Matrices and Tarski Queries |
| `StenglePositivstellensatz/RealSpectrumStengle` | 67 | Real Spectrum, Preordering Cones, Positivstellensatz, and Hilbert's 17th Problem |

### Quadratic Preorderings, Ordering Cones, and Artin–Schreier Theory of Formally Real Fields

`PaperLib.FieldTheory.OrderedField.ArtinSchreierReal.FormallyRealCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/OrderedField/ArtinSchreierReal/FormallyRealCone.lean) · 114 public theorems · 20 definitions · 1,179 lines

This module develops the canonical Artin–Schreier cone theory of formally real, ordered, and real closed fields on top of `Mathlib.Algebra.Order.Ring.Ordering`, `Mathlib.FieldTheory.IsRealClosed`, `TauCeti.Algebra.Order.Ring.Ordering`, and `PaperLib.RingTheory.PrimeSpectrum.RealSpectrum.Basic`:

1. **Quadratic preordering cones (`PaperLib.FieldTheory.OrderedValuation.PreorderingCone`)**: bundled quadratic preorderings `P ⊆ K` on a field `K` (subsemirings containing all squares and excluding `-1`), with `SetLike`, `SubsemiringClass`, `PartialOrder`, order isomorphism to `{S : Subsemiring K // S.IsPreordering}`, inversion/division closure, pointedness (`P ∩ (-P) = {0}`), characteristic zero, minimal sum-of-squares preordering `PreorderingCone.sumSq`, quadratic adjunction `PreorderingCone.adjoin`, functorial pullback `PreorderingCone.comap`, and directed suprema `PreorderingCone.iSup`.
2. **Maximal positive ordering cones (`PaperLib.FieldTheory.OrderedValuation.OrderingCone`)**: total (`x ∈ O ∨ -x ∈ O`) preordering cones on a field `K`, canonical bijections with `RealSpectrum K` (`OrderingCone.equivRealSpectrum`) and with compatible linear field orders (`OrderingCone.equivLinearOrder`), equivalence between maximality as a preordering cone and totality (`PreorderingCone.isMax_iff_spanning`), Zorn extension (`PreorderingCone.exists_orderingCone_le`, `PreorderingCone.exists_orderingCone_le_mem`), Artin's preordering intersection theorem (`PreorderingCone.coe_eq_iInter_orderingCones`), multiplicative sign characters (`OrderingCone.signHom`), and pullback (`OrderingCone.comap`).
3. **Formally real fields and Artin–Schreier characterizations**: `IsFormallyRealField K` (existence of a compatible linear field ordering), the Artin–Schreier existence theorem `artinSchreier_formallyReal_iff_negOne_notSumSq` (`IsFormallyRealField K ↔ ¬ IsSumSq (-1 : K)`), the six-way `artinSchreier_tfae` equivalence, and Artin's characterization of sums of squares as totally positive elements (`artinSchreier_sumOfSquares_eq_inter_orderings`, `artinSchreier_isSumSq_iff_forall_orderingCone`, `artinSchreier_isSumSq_iff_forall_linearOrder`, and the general `char ≠ 2` form `isSumSq_iff_forall_orderingCone_of_two_ne_zero`).
4. **Real-closed intermediate-value and odd-degree root properties**: uniqueness of the preordering and ordering cone on a real closed field (`realClosedUniqueOrderingCone`, `realClosedUniquePreorderingCone`), closed-interval, open-interval, and general intermediate-value theorems for polynomials (`realClosed_intermediate_value_Icc`, `realClosed_intermediate_value_Ioo`, `realClosed_intermediate_value_between`), odd-degree root existence (`realClosed_exists_root_of_odd_natDegree`), and ordered equivalences (`realClosed_iff_intermediate_value`, `realClosed_iff_nonneg_isSquare_and_odd_root`).
5. **Non-vacuity and sharpness witnesses**: explicit witnesses on `ℚ`, `ℝ`, `ℂ`, `ZMod 2`, and the quadratic number field `ℚ(√2)` (which admits two distinct ordering cones separating `√2` from sums of squares).

**Main declarations**

- `PaperLib.FieldTheory.OrderedValuation.PreorderingCone`
- `PaperLib.FieldTheory.OrderedValuation.OrderingCone`
- `PaperLib.FieldTheory.OrderedValuation.OrderingCone.equivLinearOrder`
- `PaperLib.FieldTheory.OrderedValuation.IsFormallyRealField`
- `PaperLib.FieldTheory.OrderedValuation.artinSchreier_formallyReal_iff_negOne_notSumSq`
- `PaperLib.FieldTheory.OrderedValuation.artinSchreier_sumOfSquares_eq_inter_orderings`
- `PaperLib.FieldTheory.OrderedValuation.realClosedUniqueOrderingCone`
- `PaperLib.FieldTheory.OrderedValuation.realClosed_intermediate_value_Icc`
- `PaperLib.FieldTheory.OrderedValuation.realClosed_exists_root_of_odd_natDegree`

**Literature-linked results**

- *theorem, exact match* — Artin–Schreier criterion for formally real fields (-1 is not a sum of squares iff an ordering exists), Zorn extension of preorderings to maximal ordering cones, Artin's intersection characterization of sums of squares, and characterizations of real closed fields. (13 declarations; Artin & Schreier 1927)

**Sources**: [Artin & Schreier 1927](https://doi.org/10.1007/bf02952512), *Algebraische Konstruktion reeller Körper*; [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*


### Formally Real Fields, Artin's Sum-of-Squares Theorem, Real Closures, and Pfister's Level Theorem

`PaperLib.FieldTheory.OrderedField.ArtinSchreierSerreReal.RealClosureLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/OrderedField/ArtinSchreierSerreReal/RealClosureLevel.lean) · 40 public theorems · 1 definitions · 957 lines

This module develops the Artin–Schreier–Lam–Pfister theory of formally real fields, total positive ordering cones, odd-degree and quadratic ordering extensions, real-closed fields, real closures, and Pfister's power-of-two level (Stufe) theorem under standard Lean axioms, building directly on the canonical carriers `IsFormallyReal`, `Subsemiring.IsPreordering`, `Subsemiring.IsOrdering`, `IsRealClosed`, `RealClosure`, `IsRealClosure`, `Ring.stufe`, `Ring.sumSqBounded`, `IsPythagorean`, and `TauCeti.pfisterForm`.

**Main results**

- **Formally real fields and Artin–Schreier ordering existence**:
- `PaperLib.FieldTheory.OrderedField.isFormallyReal_iff_exists_linearOrder`, `PaperLib.FieldTheory.OrderedField.isFormallyReal_iff_exists_isOrdering`, `PaperLib.FieldTheory.OrderedField.isFormallyReal_iff_exists_isPreordering`, `PaperLib.FieldTheory.OrderedField.isFormallyReal_iff_negOne_notSumSq`, and `PaperLib.FieldTheory.OrderedField.isFormallyReal_tfae`: equivalence of `IsFormallyReal K` with existence of a strict ordered-ring linear order, existence of a total positive ring ordering `O : Subsemiring K`, existence of a quadratic preordering `P`, `¬ IsSumSq (-1 : K)`, `IsSemireal K`, and `Ring.stufe K = ⊤`.
- `PaperLib.FieldTheory.OrderedField.isFormallyReal_charZero`, `PaperLib.FieldTheory.OrderedField.isFormallyReal_of_linearOrder`, `PaperLib.FieldTheory.OrderedField.isFormallyReal_of_isOrdering`, `PaperLib.FieldTheory.OrderedField.isFormallyReal_of_ringHom`, `PaperLib.FieldTheory.OrderedField.isFormallyReal_congr`, and `PaperLib.FieldTheory.OrderedField.isFormallyReal_of_intermediateField`: characteristic-zero and functorial inheritance lemmas for `IsFormallyReal`.
- **Zorn preordering extension, Artin's sum-of-squares theorem, and quadratic extensions**:
- `PaperLib.FieldTheory.OrderedField.mem_preordering_iff_forall_ordering` and `PaperLib.FieldTheory.OrderedField.preordering_eq_iInter_orderings`.
- `PaperLib.FieldTheory.OrderedField.artin_positiveCone_iff_sumOfSquares`, `PaperLib.FieldTheory.OrderedField.artin_linearOrder_nonneg_iff_sumOfSquares`, `PaperLib.FieldTheory.OrderedField.artin_sumSq_eq_iInter_orderings`, `PaperLib.FieldTheory.OrderedField.artin_positiveCone_iff_sumOfSquares_of_two_ne_zero`, and `PaperLib.FieldTheory.OrderedField.exists_ordering_separating_nonSumSq`: Artin's positive-cone characterization of sums of squares and separation.
- `PaperLib.FieldTheory.OrderedField.ordering_quadratic_extension_exists_pair`, `PaperLib.FieldTheory.OrderedField.ordering_extends_to_quadraticAlgebra_iff`, and `PaperLib.FieldTheory.OrderedField.quadraticAlgebra_isFormallyReal_iff`: quadratic ordering extension criteria.
- **Odd-degree extensions preserve formal reality and orderings**:
- `PaperLib.FieldTheory.OrderedField.ordering_exists_extension_of_odd_finrank`, `PaperLib.FieldTheory.OrderedField.isFormallyReal_of_odd_finrank`, and `PaperLib.FieldTheory.OrderedField.isFormallyReal_iff_of_odd_finrank`.
- **Artin–Schreier characterization of real-closed fields and real closures**:
- `PaperLib.FieldTheory.OrderedField.isPythagorean_of_isFormallyReal_of_sq_or_neg_sq`, `PaperLib.FieldTheory.OrderedField.isRealClosed_iff_squares_union_neg_squares_and_odd_root`, `PaperLib.FieldTheory.OrderedField.isRealClosed_iff_quadraticAlgebra_negOne_isAlgClosed`, `PaperLib.FieldTheory.OrderedField.isRealClosed_iff_exists_quadraticAlgebra_negOne_isAlgClosed`, `PaperLib.FieldTheory.OrderedField.isRealClosed_iff_maximal_formallyReal_algebraic`, `PaperLib.FieldTheory.OrderedField.isRealClosed_unique_ordering_and_pythagorean`, and universe-polymorphic `PaperLib.FieldTheory.OrderedField.realClosure_exists_and_unique`.
- **Pfister's Level (Stufe) Theorem, Pfister multiplicative forms, and finite-field level bounds**:
- `PaperLib.FieldTheory.OrderedField.pfister_stufeLevel_isPowerOfTwo`, `PaperLib.FieldTheory.OrderedField.pfister_stufeLevel_minimal`, `PaperLib.FieldTheory.OrderedField.pfister_sumSq_twoPow_inv_closed`, `PaperLib.FieldTheory.OrderedField.pfister_sumSq_twoPow_div_closed`, `PaperLib.FieldTheory.OrderedField.pfisterForm_const_neg_one_eq_one`, `PaperLib.FieldTheory.OrderedField.mem_sumSqBounded_twoPow_iff_represents_pfisterForm`, `PaperLib.FieldTheory.OrderedField.pfister_stufe_eq_one_of_charTwo`, `PaperLib.FieldTheory.OrderedField.pfister_stufe_le_two_of_finite`, and `PaperLib.FieldTheory.OrderedField.pfister_stufe_eq_one_or_two_of_finite`.

**Sources**: [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*


### Set-Theoretic Field Orderings, Euclidean Fields, and Quadratic Closure

`PaperLib.FieldTheory.OrderedField.EuclideanField.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/OrderedField/EuclideanField/Basic.lean) · 72 public theorems · 8 definitions · 858 lines

This module develops set-theoretic field orderings, quadratically closed fields, formally real algebraically maximal fields, and Euclidean fields together with their intrinsic linear order and Lam's unique-ordering Pythagorean characterization:

1. **Set-theoretic field orderings (`PaperLib.Field.IsSetOrdering`)**: formalizes Lam's five-axiom definition (`S ⊊ F` containing squares, closed under `+` and `*`, `S ∪ -S = F`, `S ∩ -S = {0}`), proves `-1 ∉ S` and `ΣF² ⊆ S`, builds `PaperLib.Field.setOrderingEquivSubsemiring` and `PaperLib.RingEquiv.setOrderingEquiv`, and characterizes formal reality via `PaperLib.Field.IsSetOrdering`.
2. **Quadratically closed, Euclidean, and maximally formally real fields**: defines `PaperLib.Field.IsQuadraticallyClosed`, `PaperLib.Field.IsFormallyRealAlgebraicallyMaximal`, and `PaperLib.Field.IsEuclideanField`, constructs the canonical linear order `PaperLib.Field.IsEuclideanField.linearOrder` (`PaperLib.Field.IsEuclideanField.linearOrder_unique`), proves Lam's five-way characterization `PaperLib.Field.isEuclideanField_tfae`, and equates formal-real algebraic maximality with `IsRealClosed` (`PaperLib.Field.IsEuclideanField.of_isRealClosed`).

**Main declarations**

- `PaperLib.Field.IsSetOrdering`, `PaperLib.Field.isSetOrdering_iff`, `PaperLib.Field.IsSetOrdering.neg_one_notMem`, `PaperLib.Field.IsSetOrdering.eq_sq_add_neg_one_mul_sq`, `PaperLib.Field.IsSetOrdering.toSubsemiring`, `PaperLib.Field.IsSetOrdering.image`, `PaperLib.Subsemiring.IsOrdering.isSetOrdering`, `PaperLib.Field.setOrderingEquivSubsemiring`, `PaperLib.RingEquiv.setOrderingEquiv`, `PaperLib.Field.isFormallyReal_iff_nonempty_isSetOrdering`, `PaperLib.Field.isFormallyReal_iff_nonempty_isOrdering`.
- `PaperLib.Field.IsQuadraticallyClosed`, `PaperLib.Field.isQuadraticallyClosed_iff`, `PaperLib.Field.isQuadraticallyClosed_iff_range_sq_eq_univ`, `PaperLib.RingEquiv.isQuadraticallyClosed`, `PaperLib.RingEquiv.isQuadraticallyClosed_iff`.
- `PaperLib.Field.IsFormallyRealAlgebraicallyMaximal`, `PaperLib.Field.isFormallyRealAlgebraicallyMaximal_iff`, `PaperLib.Field.isFormallyRealAlgebraicallyMaximal_iff_isRealClosed`, `PaperLib.RingEquiv.isFormallyRealAlgebraicallyMaximal`, `PaperLib.RingEquiv.isFormallyRealAlgebraicallyMaximal_iff`.
- `PaperLib.Field.IsEuclideanField`, `PaperLib.Field.isEuclideanField_iff`, `PaperLib.Field.isEuclideanField_iff_units`, `PaperLib.Field.isEuclideanField_tfae`, `PaperLib.Field.isEuclideanField_iff_isPythagorean_and_unique_isSetOrdering`, `PaperLib.Field.isEuclideanField_iff_isPythagorean_and_unique_isOrdering`, `PaperLib.Field.IsEuclideanField.linearOrder`, `PaperLib.Field.IsEuclideanField.isStrictOrderedRing`, `PaperLib.Field.IsEuclideanField.linearOrder_unique`, `PaperLib.Field.IsEuclideanField.isPythagorean`, `PaperLib.Field.IsEuclideanField.of_isRealClosed`, `PaperLib.RingEquiv.isEuclideanField`, `PaperLib.RingEquiv.isEuclideanField_iff`.

**Literature-linked results**

- *theorem, exact match* — Set-theoretic field orderings and the Artin–Schreier characterization of formally real fields (-1 not a sum of squares iff an ordering exists). (3 declarations; Lam 2005; Artin & Schreier 1927)
- *theorem, exact match* — Euclidean fields, uniqueness of their intrinsic linear order, equivalence with being Pythagorean and uniquely ordered, and equivalence of real closure with maximal formal reality. (6 declarations; Lam 2005; Artin & Schreier 1927)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Artin & Schreier 1927](https://doi.org/10.1007/bf02952512), *Algebraische Konstruktion reeller Körper*


### Odd-Degree Permanence, Complexification, and Artin–Schreier Closure

`PaperLib.FieldTheory.OrderedField.EuclideanField.Complexification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/OrderedField/EuclideanField/Complexification.lean) · 29 public theorems · 2 definitions · 798 lines

This module builds on `PaperLib.FieldTheory.OrderedField.EuclideanField.Basic` to develop odd-degree permanence of formal reality, explicit complexification of Euclidean fields via `E[X]/(X^2 + 1)`, `QuadraticAlgebra E (-1) 0`, and `IntermediateField.adjoin E {i}`, Artin–Schreier algebraic closure under odd-degree polynomial roots, and separating examples:

1. **Odd-degree extensions preserve formal reality (`PaperLib.Field.isFormallyReal_of_odd_finrank`)**: applying Springer's odd-degree anisotropy theorem to the `n`-dimensional diagonal unit quadratic form `n⟨1⟩` shows that every finite odd-degree extension `K / F` of a formally real field `F` remains formally real.
2. **Complexification and Artin–Schreier algebraic closure**: constructs canonical `R`-algebra / `E`-algebra isomorphisms `PaperLib.QuadraticAlgebra.adjoinRootXSqAddOneEquiv` and `PaperLib.QuadraticAlgebra.adjoinEquivOfSqEqNegOne`, characterizes irreducibility of `X^2 + 1` via `¬ IsSquare (-1 : K)` (`PaperLib.Polynomial.irreducible_X_sq_add_one_iff`), proves that over any Euclidean field `E` the extensions `QuadraticAlgebra E (-1) 0`, `AdjoinRoot (X ^ 2 + 1 : E[X])`, and `IntermediateField.adjoin E ({i} : Set K)` (for `i ^ 2 = -1`) are quadratically closed, and proves that if every odd-degree polynomial in `E[X]` has a root in `E`, then `E` is real closed and all three complexifications are algebraically closed.
3. **Non-vacuity and separating examples**: concrete examples on `ℝ`, `algebraicClosure ℚ ℝ`, `ℚ`, `QuadraticAlgebra ℚ 2 0`, and `ℂ`.

**Main declarations**

- `PaperLib.Field.isFormallyReal_of_odd_finrank`.
- `PaperLib.QuadraticAlgebra.adjoinRootXSqAddOneEquiv`, `PaperLib.QuadraticAlgebra.adjoinRootXSqAddOneEquiv_def`, `PaperLib.QuadraticAlgebra.adjoinRootXSqAddOneEquiv_root`, `PaperLib.QuadraticAlgebra.adjoinRootXSqAddOneEquiv_mk`, `PaperLib.QuadraticAlgebra.adjoinRootXSqAddOneEquiv_symm_apply`, `PaperLib.QuadraticAlgebra.adjoinRootXSqAddOneEquiv_symm_omega`.
- `PaperLib.QuadraticAlgebra.adjoinEquivOfSqEqNegOne`, `PaperLib.QuadraticAlgebra.adjoinEquivOfSqEqNegOne_def`, `PaperLib.QuadraticAlgebra.adjoinEquivOfSqEqNegOne_apply_coe`, `PaperLib.QuadraticAlgebra.adjoinEquivOfSqEqNegOne_omega`, `PaperLib.QuadraticAlgebra.adjoinEquivOfSqEqNegOne_symm_gen`, `PaperLib.QuadraticAlgebra.adjoinEquivOfSqEqNegOne_symm_mk`, `PaperLib.QuadraticAlgebra.adjoinEquivOfSqEqNegOne_symm_apply_coe`, `PaperLib.QuadraticAlgebra.mem_adjoin_singleton_iff_of_sq_eq_neg_one`.
- `PaperLib.Polynomial.irreducible_X_sq_add_one_iff`, `PaperLib.Polynomial.irreducible_X_sq_add_one_of_not_isSquare_neg_one`.
- `PaperLib.Field.IsEuclideanField.irreducible_X_sq_add_one`, `PaperLib.Field.IsEuclideanField.instFactIrreducibleXSqAddOne`, `PaperLib.Field.IsEuclideanField.isField_quadraticAlgebra`, `PaperLib.Field.IsEuclideanField.isQuadraticallyClosed_quadraticAlgebra`, `PaperLib.Field.IsEuclideanField.isQuadraticallyClosed_adjoinRoot`, `PaperLib.Field.IsEuclideanField.isQuadraticallyClosed_adjoin`, `PaperLib.Field.IsEuclideanField.isRealClosed_of_forall_odd_natDegree_exists_isRoot`, `PaperLib.Field.IsEuclideanField.isAlgClosed_quadraticAlgebra_of_odd_roots`, `PaperLib.Field.IsEuclideanField.isAlgClosed_adjoinRoot_of_odd_roots`, `PaperLib.Field.IsEuclideanField.isAlgClosed_adjoin_of_odd_roots`.
- `PaperLib.Field.IsEuclideanField.real_isEuclideanField_and_algClosed`, `PaperLib.Field.IsEuclideanField.algebraicClosure_rat_real_euclidean`, `PaperLib.Field.IsEuclideanField.rat_formallyReal_unique_ordering_and_not_euclidean`, `PaperLib.Field.IsEuclideanField.quadSqrtTwo_formallyReal_two_orderings_and_not_euclidean`, `PaperLib.Field.IsEuclideanField.complex_quadClosed_oddRoots_and_not_euclidean`.

**Literature-linked results**

- *theorem, exact match* — Odd-degree finite field extensions of a formally real field remain formally real. (1 declaration; Lam 2005; Artin & Schreier 1927)
- *theorem, exact match* — Artin–Schreier algebraic closure theorem: if E is Euclidean and every odd-degree polynomial over E has a root in E, then E is real closed and E(√-1) is algebraically closed. (5 declarations; Artin & Schreier 1927; Lang 2002)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Artin & Schreier 1927](https://doi.org/10.1007/bf02952512), *Algebraische Konstruktion reeller Körper*; [Artin & Schreier 1927](https://doi.org/10.1007/bf02952522), *Eine Kennzeichnung der reell abgeschlossenen Körper*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Space of Orderings, Total Signature, and Pfister's Local-Global Principle

`PaperLib.FieldTheory.OrderedField.HarrisonSignaturePfister.PfisterLocalGlobal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/OrderedField/HarrisonSignaturePfister/PfisterLocalGlobal.lean) · 82 public theorems · 20 definitions · 1,440 lines

This module develops the Harrison Stone-space topology on the space of orderings `FieldOrdering F` of a field `F`, the continuous total signature ring homomorphism `TauCeti.WittRing F →+* C(FieldOrdering F, ℤ)`, Pfister's local-global principle identifying its kernel with the torsion and `2`-primary torsion ideal of `TauCeti.WittRing F`, the characterization of formally real Pythagorean fields via torsion-free Witt rings, and separating witnesses over `ℝ`, `ℂ`, `ℚ`, and `RatFunc ℝ`.

**Public declarations** (extracted from source; the module docstring lists none)

`FieldOrdering`, `FieldOrdering.mem_toSubsemiring`, `FieldOrdering.ext_iff_mem`, `FieldOrdering.equivOrderingSubtype`, `FieldOrdering.equivOrderingSubtype_apply`, `FieldOrdering.equivOrderingSubtype_symm_apply`, `FieldOrdering.isPreordering`, `FieldOrdering.isSpanning`, `FieldOrdering.mem_or_neg_mem`, `FieldOrdering.neg_one_notMem`, `FieldOrdering.sq_mem`, `FieldOrdering.mem_of_isSquare`, `FieldOrdering.eq_zero_of_mem_of_neg_mem`, `FieldOrdering.notMem_iff`, `FieldOrdering.mul_mem_iff_of_ne_zero`, `FieldOrdering.toLinearOrder`, `FieldOrdering.toLinearOrder_le_iff`, `FieldOrdering.toLinearOrder_nonneg_iff`, `FieldOrdering.isStrictOrderedRing`, `FieldOrdering.ofLinearOrder`, `FieldOrdering.mem_ofLinearOrder_iff`, `FieldOrdering.ofLinearOrder_toLinearOrder`, `FieldOrdering.toLinearOrder_ofLinearOrder`, `FieldOrdering.equivLinearOrder`, `FieldOrdering.equivLinearOrder_apply`, `FieldOrdering.equivLinearOrder_symm_apply`, `FieldOrdering.comap`, `FieldOrdering.comap_def`, `FieldOrdering.mem_comap_iff`, `FieldOrdering.comap_id`, `FieldOrdering.comap_comp`, `FieldOrdering.nonempty_iff_isFormallyReal`, `harrisonSet`, `harrisonSet_def`, `mem_harrisonSet_iff`, `harrisonSet_zero`, `harrisonSet_one`, `harrisonSet_neg_one`, `harrisonSet_compl_of_ne_zero`, `harrisonSet_mul_of_ne_zero` …

**Literature-linked results**

- *theorem, exact match* — Pfister's local-global principle identifying the kernel of the total signature homomorphism on WittRing F with the additive torsion ideal and proving that all Witt torsion is 2-primary. (8 declarations; Pfister 1966)
- *theorem, close match* — Space of field orderings equipped with the clopen Harrison subbasis H(a) = {P | a ∈ P} as a compact totally disconnected Hausdorff (Stone) space on which signatures vary continuously. (6 declarations; Lorenz & Leicht 1970)
- *theorem, close match* — Characterization of formally real Pythagorean fields via torsion-freeness of the Witt ring and injectivity of the total signature map. (4 declarations; Diller & Dress 1965)

**Sources**: [Pfister 1966](https://doi.org/10.1007/bf01389724), *Quadratische Formen in beliebigen Körpern*; [Lorenz & Leicht 1970](https://doi.org/10.1007/bf01402972), *Die Primideale des Wittschen Ringes*; [Diller & Dress 1965](https://doi.org/10.1007/bf01220014), *Zur Galoistheorie pythagoreischer Körper*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Ordered-Field Bridge for Sign-Determination Matrices and Tarski Queries

`PaperLib.FieldTheory.OrderedField.SignMatrixTarskiInterop.SignMatrixBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/OrderedField/SignMatrixTarskiInterop/SignMatrixBridge.lean) · 58 public theorems · 5 definitions · 904 lines

This module bridges rational sign-determination moment matrices (`TauCeti.SignDetermination`) with polynomial sign partitions and Tarski queries over arbitrary linear ordered fields and ordered integral domains.

**Main definitions and results**

- `PaperLib.Geometry.TarskiSignCoxeterRootInterop.threeWaySignCounts`: single-polynomial `{-, 0, +}` sign partition on a finite point set, with monotonicity, negation symmetry, order-homomorphism invariance, and cleared-denominator integer recovery (`signCount_partition_signSum_identity`).
- `PaperLib.Geometry.TarskiSignCoxeterRootInterop.signMatrixOver` and `signInverseOver`: canonical rational-cast lifts of the one-coordinate sign matrix and its Lagrange inverse to a characteristic-zero field `K`, together with two-sided invertibility and closed-form Tarski query recovery (`signMatrix_signInverse_tarskiRecover_simp`, `tarskiQuery_threeWay_recovery_orderedField`, `tarskiQuery_signCount_pos_iff_orderedField`).
- `PaperLib.Geometry.TarskiSignCoxeterRootInterop.fullMatrixOver` and `fullInverseOver`: tensor-power ternary moment matrices over a characteristic-zero field `K`, two-sided invertibility and reindexed square unit characterization (`fullMatrix_invertible_orderedField`), adapted submatrix invertibility, functorial ring-homomorphism transport, and Tarski query preservation under strictly monotone homomorphisms when all roots lift.
- Concrete non-vacuity and sharpness examples over `ℚ` and arbitrary linear ordered fields.
- All results use only standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Literature-linked results**

- *theorem, close match* — Three-way {-, 0, +} polynomial sign partitions, univariate and tensor-power ternary sign-determination matrices with explicit Lagrange inverses, adapted invertible submatrices, and exact Tarski query recovery over ordered fields. (12 declarations; Basu, Pollack & Roy 2006)

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*


### Real Spectrum, Preordering Cones, Positivstellensatz, and Hilbert's 17th Problem

`PaperLib.FieldTheory.OrderedField.StenglePositivstellensatz.RealSpectrumStengle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/OrderedField/StenglePositivstellensatz/RealSpectrumStengle.lean) · 67 public theorems · 16 definitions · 1,471 lines

This module develops preordering cones (`IsPreorderingCone`), Coste–Roy's real spectrum `Sper` with its Harrison and constructible topologies (`SpectralSpace` and `IsSpectralMap`), the abstract and semialgebraic Krivine–Stengle Positivstellensätze (`krivineStengle_abstractPositivstellensatz`, `stengle_semialgebraic_empty_iff`), Artin–Lang multivariate sign transfer (`exists_sign_eval_eq_of_isRealClosed`), Hilbert's 17th problem (`artinSeventeenth_*`), and Motzkin's counterexample.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPreorderingCone`, `isPreorderingCone_def`, `isPreorderingCone_iff`, `isPreorderingCone_iff_sq_and_neg_one`, `isPreorderingCone_iff_sumSq_le`, `IsPreorderingCone.sumSq_le`, `IsPreorderingCone.sq_mem`, `IsPreorderingCone.mem_of_isSumSq`, `IsPreorderingCone.neg_one_notMem`, `IsPreorderingCone.comap`, `isPreorderingCone_preorderingClosure_iff`, `IsPreorderingCone.adjoin_of_neg_notMem_field`, `Sper`, `mem_asSubsemiring`, `mem_mk`, `isPreorderingCone`, `neg_one_notMem`, `mem_or_neg_mem`, `sq_mem`, `mem_or_mem_of_neg_mul_mem`, `supportIdeal`, `mem_supportIdeal_iff`, `support`, `asIdeal_support`, `posLocus`, `mem_posLocus_iff`, `mem_posLocus_iff_mem_and_notMem_supportIdeal`, `posLocus_inter_neg`, `posLocus_mul`, `posLocus_sq`, `support_preimage_basicOpen`, `basicOpen`, `mem_basicOpen_iff`, `basicOpen_union`, `nonnegLocus`, `mem_nonnegLocus_iff`, `nonnegLocus_preorderingClosure`, `isOpen_posLocus`, `isTopologicalBasis_range_basicOpen`, `isOpen_basicOpen` …

**Literature-linked results**

- *theorem, exact match* — Stengle's semialgebraic Nullstellensatz and Positivstellensatz characterizing empty sign-condition loci over real closed fields via finitely generated preordering certificates. (5 declarations; Stengle 1974)
- *theorem, close match* — Krivine's abstract Positivstellensatz for preordering cones in commutative rings. (2 declarations; Krivine 1964)
- *theorem, exact match* — Artin's solution to Hilbert's 17th problem representing positive semidefinite polynomials and rational functions over real closed fields and ℚ as sums of squares of rational functions. (6 declarations; Artin 1927)

**Sources**: [Stengle 1974](https://doi.org/10.1007/bf01362149), *A nullstellensatz and a positivstellensatz in semialgebraic geometry*; [Krivine 1964](https://doi.org/10.1007/bf02807438), *Anneaux préordonnés*; [Artin 1927](https://doi.org/10.1007/bf02952513), *Über die Zerlegung definiter Funktionen in Quadrate*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Prestel 1984](https://doi.org/10.1007/bfb0101548), *Lectures on Formally Real Fields*


