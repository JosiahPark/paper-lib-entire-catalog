# Non Assoc

Area `PaperLib.Algebra.NonAssoc` of DeepMind's PaperLib: 29 modules, 1,710 public theorems, 398 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Admissible/Akivis` | 78 | Akivis Algebras, Commutator–Associator Functor, and Lie-Admissibility |
| `Admissible/Examples` | 21 | Separation Witnesses for Lie-Admissible, Pre-Lie, Alternative, and Jordan-Admissible Algebras |
| `Admissible/JordanAdmissible` | 58 | Anticommutator Algebras, Jordan-Admissibility, and Flexible Polarization |
| `AlbertXu` | 54 | Albert–Frank–Osborn–Xu Divided-Power Novikov Algebras |
| `BinaryLie/BaseChange` | 39 | Scalar Extension (Base Change) of Binary Lie Superalgebras |
| `BinaryLie/Basic` | 97 | Binary Lie Algebras, Modules, Ideals, and Binary Lie Superalgebras |
| `BinaryLie/ImagOctMalcev` | 30 | Purely Even Binary Lie Superalgebras, Lie/Malcev Bridges, and `ImagOctMalcev` |
| `BinaryLie/SuperalgebraB2` | 42 | Superalgebra Equivalences and the Two-Dimensional Binary Lie Superalgebra `B₂` |
| `BinaryLie/WeightFormula` | 51 | Weight Functionals and the Weight Formula for Binary Lie Superalgebras |
| `Compatible` | 143 | Compatible, Matching, and Annihilator-Valued Bilinear Structures |
| `JordanHom` | 52 | Brešar's Cyclic Map Theorem and Non-Unital Jordan Algebra Homomorphisms |
| `LeftSymmetric` | 132 | Left-Symmetric and Lie-Admissible Bilinear Algebras |
| `Malcev/Alternative` | 46 | Malcev–Bruck–Kleinfeld Commutator Algebras and Concrete Witnesses |
| `Malcev/Basic` | 97 | Malcev Rings, Malcev Algebras, Morphisms, and Lie Bridges |
| `Malcev/Sagle` | 25 | Lie Nucleus and Sagle's Four-Variable Identity for Malcev Algebras |
| `MockLie` | 45 | Mock-Lie (Jacobi–Jordan) Algebras and Matrix Derivation Subalgebras |
| `Novikov` | 56 | Novikov Algebras, Operator Commutators, Unital Rigidity, and Gel'fand–Dorfman Constructions |
| `NovikovPoisson` | 91 | Novikov–Poisson Algebras and Quadratic Novikov Algebras |
| `NovikovSeries` | 27 | Left Novikov Series, Osborn's Lemma, Shestakov–Zhang Theorems, and Towers' Radical |
| `PowerAssociative/Albert` | 3 | Albert's Fourth-Power Theorem for Commutative Algebras |
| `PowerAssociative/Basic` | 27 | Iterated Powers, Power-Associativity Classes, and Alternative / Jordan Power-Associativity |
| `PowerAssociative/Kokoris` | 47 | Kokoris Sharpness Counterexamples in Characteristics `2`, `3`, and `5` |
| `Series` | 77 | General Non-Associative Series, Sums of Nilpotent Ideals, and Associative Radicals |
| `ShiftNovikov` | 73 | Jet Shift Derivations, Smooth Jet Evaluation, Weight Gradings, and Tree Monomial Generation |
| `SimpleNovikov` | 14 | Structure Theory of Simple Finite-Dimensional Left Novikov Algebras |
| `SpecialUniversalEnvelope` | 32 | Scalar-Invariant Two-Sided Ideal Quotients and Jacobson's Special Universal Envelope |
| `SymplecticLeftSymmetric` | 65 | Symplectic Left-Symmetric and Symplectic Associative Algebras |
| `Tortkara` | 106 | Tortkara Algebras, Zinbiel Commutators, Metabelianity, and Nilpotency |
| `UniversalEnvelopingAlgebra` | 82 | Universal Multiplicative Enveloping Algebras of Left Pre-Lie Algebras |

### Akivis Algebras, Commutator–Associator Functor, and Lie-Admissibility

`PaperLib.Algebra.NonAssoc.Admissible.Akivis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Admissible/Akivis.lean) · 78 public theorems · 20 definitions · 773 lines

An Akivis ring `(A, +, ⁅·, ·⁆, akivisAssoc)` pairs a skew-symmetric bi-additive bracket with a tri-additive ternary associator governed by the Teichmüller–Akivis identity. Every nonassociative ring yields an Akivis ring via the commutator `⁅x, y⁆ = x * y - y * x` and associator `(x * y) * z - x * (y * z)`, every Lie ring embeds as an Akivis ring with vanishing ternary associator, and Lie-admissibility is equivalent to vanishing of the six-term associator alternation and of the commutator Jacobian.

**Main declarations**

- `AkivisRing`, `AkivisAlgebra`, `akivisAssoc`, `AkivisHom`, `AkivisEquiv`: Akivis rings and `R`-algebras governed by the Teichmüller–Akivis identity, with bundled `R`-linear morphisms and equivalences.
- `CommutatorAkivis`, `CommutatorAkivis.mapNonUnitalAlgHom`, `CommutatorAkivis.mapNonUnitalRingHom`, `LieAkivis`: commutator–associator Akivis functor and zero-associator Lie–Akivis embedding.
- `commutator_jacobian_eq_associator_sum`, `associator_sum_eq_iff_commutator_jacobian_eq_zero`, `commutator_jacobian_eq_zero_iff_leibniz`, `nonempty_lieAdmissibleRing_iff`, `lieAdmissibleRingOfJacobian`: Teichmüller–Akivis commutator identity and three-way characterization of Lie-admissibility.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Akivis 1976](https://doi.org/10.1007/bf00969285), *Local algebras of a multidimensional three-web*; [Markl & Remm 2005](https://doi.org/10.1016/j.jalgebra.2005.09.018), *Algebras with one operation including Poisson and other Lie-admissible algebras*


### Separation Witnesses for Lie-Admissible, Pre-Lie, Alternative, and Jordan-Admissible Algebras

`PaperLib.Algebra.NonAssoc.Admissible.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Admissible/Examples.lean) · 21 public theorems · 3 definitions · 332 lines

Concrete witnesses and non-vacuity results separating the classes of nonassociative algebras introduced in `PaperLib.Algebra.NonAssoc.Admissible.Akivis` and `PaperLib.Algebra.NonAssoc.Admissible.JordanAdmissible`:

- Every commutative nonassociative ring is Lie-admissible with abelian commutator bracket.
- The two-dimensional commutative algebra `CommLieAdmissibleWitness R` is Lie-admissible over any nontrivial commutative ring `R`, fails both left and right pre-Lie symmetry, and fails Jordan-admissibility whenever `(8 : R) ≠ 0`.
- Zorn's split octonion algebra `TauCeti.Octonion ℤ` is alternative, flexible, and Jordan-admissible, yet admits no `LieAdmissibleRing` structure extending its ring operations.
- `CommutatorAkivis (TauCeti.Octonion ℤ)` witnesses non-vacuity of Akivis rings with nonzero ternary associator, while an explicit tri-additive map on `Fin 3 → ℤ` witnesses non-tautology of the Teichmüller–Akivis identity.

**Main declarations**

- `NonUnitalNonAssocCommRing.commutator_eq_zero`, `NonUnitalNonAssocCommRing.instLieAdmissibleRing`, `NonUnitalNonAssocCommRing.instLieAdmissibleAlgebra`, `NonUnitalNonAssocCommRing.isLieAbelian`: Lie-admissibility of commutative nonassociative rings.
- `CommLieAdmissibleWitness`, `CommLieAdmissibleWitness.exists_associator_ne_swap_left`, `CommLieAdmissibleWitness.exists_associator_ne_swap_right`, `CommLieAdmissibleWitness.not_isJordanAdmissible_of_eight_ne_zero`, `CommLieAdmissibleWitness.not_isJordanAdmissible_int`: two-dimensional witness separating Lie-admissible algebras from pre-Lie and Jordan-admissible algebras.
- `TauCeti.Octonion.exists_associator_lieAdmissible_ne`, `TauCeti.Octonion.not_exists_lieAdmissibleRing`, `akivis_nonvacuous_and_nontautological`: split octonion separation and positive/negative Akivis witnesses.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Markl & Remm 2005](https://doi.org/10.1016/j.jalgebra.2005.09.018), *Algebras with one operation including Poisson and other Lie-admissible algebras*; [Albert 1948](https://doi.org/10.1090/s0002-9947-1948-0027750-7), *Power-associative rings*


### Anticommutator Algebras, Jordan-Admissibility, and Flexible Polarization

`PaperLib.Algebra.NonAssoc.Admissible.JordanAdmissible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Admissible/JordanAdmissible.lean) · 58 public theorems · 16 definitions · 970 lines

Every nonassociative ring `A` carries its commutative anticommutator ring `AntiCommutator A` (`x • y = x * y + y * x`) and, when `2` is invertible in a base ring `R`, the normalized symmetrized algebra `NormSymAlg R A` (`x ∘ y = ⅟(2 : R) • (x * y + y * x)`). A nonassociative ring `A` is Jordan-admissible (`PaperLib.IsJordanAdmissible A`) when the unscaled Jordan-admissible identity `((x * y + y * x) * (x * x) + (x * x) * (x * y + y * x)) =` `x * (y * (x * x) + (x * x) * y) + (y * (x * x) + (x * x) * y) * x` holds identically, avoiding the characteristic-`2` degeneracy where `x • x = x * x + x * x = 0`. Consequently, `AntiCommutator A` is always a commutative Jordan ring, and the converse holds whenever multiplication by `2` is injective on `A` (in particular, when `[Invertible (2 : R)]` acts cleanly, where Jordan-admissibility is also equivalent to `IsCommJordan (NormSymAlg R A)`). On flexible algebras, commutator adjoints act as derivations of `AntiCommutator A` and `NormSymAlg R A` (yielding a Lie homomorphism into `PaperLib.NonAssocAlg.derivationLieAlgebra` when `A` is also Lie-admissible); every alternative ring of arbitrary characteristic is Jordan-admissible. All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- Inside `namespace PaperLib`:
- `AntiCommutator`, `NormSymAlg`, `NormSymAlg.mulEquivSymAlg`, `NormSymAlg.ringEquivSymAlg`, `IsJordanAdmissible`, `IsJordanAdmissible.toIsCommJordanAntiCommutator`, `isJordanAdmissible_iff`, `isJordanAdmissible_of_isCommJordan_antiCommutator`, `isJordanAdmissible_iff_isCommJordan_antiCommutator`: anticommutator ring, normalized symmetrized `R`-algebra, bridge to Mathlib's `SymAlg A`, and Jordan-admissible rings.
- `two_nsmul_mul_eq_antiComm_add_commutator`, `mul_eq_normSym_add_half_commutator`, `isJordanAdmissible_iff_isCommJordan_normSymAlg`, `isJordanAdmissible_iff_symAlg_lmul_comm_rmul_rmul`: characteristic-free and normalized polarization identities.
- `IsFlexible.commutator_antiComm_leibniz`, `IsFlexible.adAntiCommDerivation`, `IsFlexible.adNormSymDerivation`, `IsFlexible.adAntiCommLieHom`, `IsFlexible.adNormSymLieHom`: flexible anticommutator inner derivations and Lie homomorphisms.
- `IsAlternative.antiComm_jordan_sq`, `IsAlternative.toIsJordanAdmissible`, `NormSymAlg.instIsCommJordanOfAlternative`: characteristic-free Jordan-admissibility of alternative rings.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Albert 1948](https://doi.org/10.1090/s0002-9947-1948-0027750-7), *Power-associative rings*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*


### Albert–Frank–Osborn–Xu Divided-Power Novikov Algebras

`PaperLib.Algebra.NonAssoc.AlbertXu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/AlbertXu.lean) · 54 public theorems · 10 definitions · 1,459 lines

This module constructs and analyzes the finite-dimensional divided-power left Novikov algebras `LeftNovikovRing.AlbertXu R m a b` of rank `m` over a commutative ring `R`, introduced in positive characteristic by Albert, Frank, Osborn, and Xu. All results are proved under standard Lean axioms.

**Main declarations**

- `LeftNovikovRing.AlbertXu`, `LeftNovikovRing.AlbertXu.ofVec`, `LeftNovikovRing.AlbertXu.toVec`, `LeftNovikovRing.AlbertXu.basis`, `LeftNovikovRing.AlbertXu.finrank_eq`, `LeftNovikovRing.AlbertXu.y`.
- `LeftNovikovRing.AlbertXu.instNonUnitalNonAssocRing`, `LeftNovikovRing.AlbertXu.basis_mul_basis`, `LeftNovikovRing.AlbertXu.y_neg_one_mul_y_neg_one`, `LeftNovikovRing.AlbertXu.y_neg_one_mul_y_zero`, `LeftNovikovRing.AlbertXu.y_mul_y_neg_one`, `LeftNovikovRing.AlbertXu.y_mul_y_of_nonneg`.
- `LeftNovikovRing.AlbertXu.mul_right_comm_unconditional`, `LeftNovikovRing.AlbertXu.leftNovikovRingOfChooseEqZero`, `LeftNovikovRing.AlbertXu.leftNovikovAlgebraOfChooseEqZero`, `LeftNovikovRing.AlbertXu.instLeftNovikovRing`, `LeftNovikovRing.AlbertXu.instLeftNovikovAlgebra`.
- `LeftNovikovRing.AlbertXu.mul_basis_one`, `LeftNovikovRing.AlbertXu.exists_mul_assoc_ne`, `LeftNovikovRing.AlbertXu.not_exists_left_id`, `LeftNovikovRing.AlbertXu.not_exists_add_eq_mul_basis_one`, `LeftNovikovRing.AlbertXu.not_exists_add_eq_mul_y_zero`, `LeftNovikovRing.AlbertXu.not_exists_add_eq_mul_rank_one`, `LeftNovikovRing.AlbertXu.isSimpleRing_of_three_le_pow`, `LeftNovikovRing.AlbertXu.isSimpleRing_of_two_lt_prime`, `LeftNovikovRing.AlbertXu.isSimpleRing`.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Xu 1996](https://doi.org/10.1006/jabr.1996.0356), *On Simple Novikov Algebras and Their Irreducible Modules*; [Osborn 1992](https://doi.org/10.1080/00927879208824486), *Simple novikov algebras with an idempotent*; [Osborn 1994](https://doi.org/10.1006/jabr.1994.1181), *Infinite Dimensional Novikov Algebras of Characteristic 0*


### Scalar Extension (Base Change) of Binary Lie Superalgebras

`PaperLib.Algebra.NonAssoc.BinaryLie.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/BinaryLie/BaseChange.lean) · 39 public theorems · 9 definitions · 485 lines

Extension of scalars `S ⊗[R] 𝒪` of an `R`-superalgebra `(S, 𝒮)` along a commutative `R`-algebra `𝒪`:

1. **The base-change carrier `BaseChange R S 𝒪`**: type synonym for `S ⊗[R] 𝒪` carrying canonical `NonUnitalNonAssocRing`, `Module 𝒪`, `IsScalarTower 𝒪`, and `SMulCommClass 𝒪` structures with `of (x ⊗ₜ f) * of (y ⊗ₜ g) = of ((x * y) ⊗ₜ (f * g))`.
2. **Induced `ZMod 2`-grading `baseChangeGrading 𝒮 𝒪`**: defined via the `𝒪`-linear base-change projections `baseChangeProj 𝒮 𝒪 i`, with computable `DirectSum.Decomposition` and `tmul_mem_baseChangeGrading`.
3. **Preservation of the binary Lie superalgebra axioms (`instIsBinaryLieSuperalgebraBaseChange`)**: by multilinearity of multiplication and `sblExpr` and commutativity of `𝒪`, every base change of a binary Lie superalgebra is again a binary Lie superalgebra over `𝒪`.
4. **Universal `𝒪`-linear extension (`extendLinear`)**: any `R`-linear functional `f : ↥(𝒮 i) →ₗ[R] 𝒪` extends canonically to an `𝒪`-linear functional `extendLinear 𝒮 𝒪 i f : ↥(baseChangeGrading 𝒮 𝒪 i) →ₗ[𝒪] 𝒪` satisfying `extendLinear 𝒮 𝒪 i f (x ⊗ₜ c) = c * f x`, without requiring any basis or freeness assumption.

**Main declarations**

- `BinaryLie.BaseChange`, `BinaryLie.BaseChange.of`, `BinaryLie.BaseChange.toTensor`, `BinaryLie.BaseChange.tmul`, `BinaryLie.BaseChange.tmul_mul_tmul`
- `BinaryLie.baseChangeProj`, `BinaryLie.baseChangeGrading`, `BinaryLie.instDecompositionBaseChangeGrading`, `BinaryLie.tmul_mem_baseChangeGrading`
- `BinaryLie.instIsBinaryLieSuperalgebraBaseChange`
- `BinaryLie.extendLinear`, `BinaryLie.extendLinear_tmul`

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Grishkov, Shestakov & Rasskazova 2022](https://doi.org/10.1007/s10469-022-09663-1), *New Examples of Binary Lie Superalgebras and Algebras*; [Grishkov, Rasskazova & Shestakov 2024](https://doi.org/10.1016/j.jalgebra.2023.07.030), *Simple binary Lie and non-Lie superalgebra has solvable even part*


### Binary Lie Algebras, Modules, Ideals, and Binary Lie Superalgebras

`PaperLib.Algebra.NonAssoc.BinaryLie.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/BinaryLie/Basic.lean) · 97 public theorems · 24 definitions · 1,132 lines

Foundational theory of binary Lie algebras, binary Lie modules via split null extensions, non-associative two-sided ideals, derived and solvable normal series, and binary Lie superalgebras over arbitrary commutative rings:

1. **The binary Lie identity (`sblExpr`) and `IsBinaryLieAlgebra`**: the four-variable Koszul-signed expression `sblExpr`, its multilinearity, `IsBinaryLieAlgebra`, Gainov's identity when `2` is invertible, and the bridge from `LieRing` (`CommutatorRing`).
2. **Non-associative ideals, derived series, solvable normal series, and quotients**: `IsTwoSidedIdeal`, `mulSubmodule`, `derivedSeries`, `IsSolvable`, `IsAbelianSubmodule`, `HasSolvableNormalSeries`, `quotientNonUnitalNonAssocRing`, inheritance of `IsBinaryLieAlgebra` and `IsSolvable`, and pullback of solvable normal series.
3. **Split null extensions and binary Lie modules**: `SplitNullExt`, `IsBinaryLieModule`, `IsActionInvariant`, `quotAction`, `IsBinaryLieModule.quotient`, `IsIrreducibleModule`, and `exists_maximal_invariant_submodule`.
4. **Binary Lie superalgebras, graded ideals, Lie bridges, and even-odd modules**: `IsBinaryLieSuperalgebra`, parity skew-symmetry and eight-term expansions, `IsGradedIdeal`, `isGradedIdeal_sup_iff`, `IsSimpleSuperalgebra`, `IsLieSuperalgebra` with bridges to `LieSuperalgebra` and `IsBinaryLieSuperalgebra`, and the even binary Lie algebra / odd binary Lie module (`instIsBinaryLieAlgebraEvenPart`, `evenAct`, `isBinaryLieModule_evenAct`).

**Main declarations**

- `BinaryLie.sblExpr`, `BinaryLie.IsBinaryLieAlgebra`, `BinaryLie.gainov_identity`, `BinaryLie.instIsBinaryLieAlgebraCommutatorRing`
- `BinaryLie.IsTwoSidedIdeal`, `BinaryLie.mulSubmodule`, `BinaryLie.derivedSeries`, `BinaryLie.IsSolvable`, `BinaryLie.IsAbelianSubmodule`, `BinaryLie.HasSolvableNormalSeries`, `BinaryLie.quotientNonUnitalNonAssocRing`, `BinaryLie.hasSolvableNormalSeries_of_quotient`
- `BinaryLie.SplitNullExt`, `BinaryLie.IsBinaryLieModule`, `BinaryLie.IsActionInvariant`, `BinaryLie.quotAction`, `BinaryLie.IsBinaryLieModule.quotient`, `BinaryLie.IsIrreducibleModule`, `BinaryLie.exists_maximal_invariant_submodule`
- `BinaryLie.IsBinaryLieSuperalgebra`, `BinaryLie.IsGradedIdeal`, `BinaryLie.isGradedIdeal_sup_iff`, `BinaryLie.IsSimpleSuperalgebra`, `BinaryLie.IsLieSuperalgebra`, `BinaryLie.IsLieSuperalgebra.toLieSuperalgebra`, `BinaryLie.IsLieSuperalgebra.toIsBinaryLieSuperalgebra`
- `BinaryLie.instIsBinaryLieAlgebraEvenPart`, `BinaryLie.evenAct`, `BinaryLie.isBinaryLieModule_evenAct`

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Kuzmin 1998](https://doi.org/10.1007/bf02671589), *Binary lie algebras of small dimensions*; [Abdelwahab, Calderón & Kaygorodov 2019](https://doi.org/10.1142/s0218196719500437), *The algebraic and geometric classification of nilpotent binary Lie algebras*; [Kaygorodov, Popov & Volkov 2018](https://doi.org/10.1080/00927872.2018.1459647), *Degenerations of binary Lie and nilpotent Malcev algebras*


### Purely Even Binary Lie Superalgebras, Lie/Malcev Bridges, and `ImagOctMalcev`

`PaperLib.Algebra.NonAssoc.BinaryLie.ImagOctMalcev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/BinaryLie/ImagOctMalcev.lean) · 30 public theorems · 8 definitions · 650 lines

Purely even superalgebra bridges for Lie algebras, Malcev algebras, and binary Lie algebras, together with the seven-dimensional imaginary octonion cross-product Malcev algebra `ImagOctMalcev R`:

1. **Purely even binary Lie superalgebras and Lie/Malcev bridges**: every binary Lie algebra `L` over `R` carries a canonical `IsBinaryLieSuperalgebra R (purelyEvenGrading R L)` instance; any superalgebra with `Subsingleton ↥(ℬ 1)` is canonically equivalent via `SuperAlgEquiv.ofSubsingletonOdd` to `purelyEvenGrading R B`; `CommutatorRing L` turns any `LieRing L` (and `LieAlgebra R L`) into a binary Lie algebra (and purely even Lie superalgebra); `MalcevBracketRing M` turns any `MalcevRing M` satisfying `SatisfiesSagle M` (in particular any torsion-free Malcev ring or any Malcev `R`-algebra with `2` invertible in `R`) into a binary Lie algebra; and `isSolvable_purelyEvenZero_iff` identifies solvability of `↥((purelyEvenGrading R L) 0)` with solvability of `L`.
2. **The imaginary octonion Malcev algebra (`ImagOctMalcev R`)**: built on the trace-zero submodule `TauCeti.CayleyDickson.imaginary R` equipped with `TauCeti.CayleyDickson.cross` over any commutative ring `R` with `2` invertible, deduced from `AltMalcev.satisfiesSagle` on `TauCeti.CayleyDickson ℍ[R]` and proved under standard Lean axioms to be:
- a `MalcevRing`, `MalcevAlgebra R`, `IsBinaryLieAlgebra`, and purely even `IsBinaryLieSuperalgebra`;
- `7`-dimensional over any field `K` with `2` invertible (`finrank_imagOctMalcev`);
- perfect (`derivedSeries R (ImagOctMalcev R) n = ⊤`) and hence not solvable whenever `R` is nontrivial (`not_isSolvable_imagOctMalcev`);
- a simple superalgebra over any field `K` with `2` invertible (`isSimpleSuperalgebra_imagOctMalcev`);
- not a Lie superalgebra whenever `(3 : R) ≠ 0` (`not_isLieSuperalgebra_imagOctMalcev`).

**Main declarations**

- `BinaryLie.instIsBinaryLieSuperalgebraPurelyEven`, `BinaryLie.instIsLieSuperalgebraPurelyEvenCommutatorRing`, `MalcevBracketRing.isBinaryLieAlgebra_of_satisfiesSagle`, `MalcevBracketRing.instIsBinaryLieAlgebraOfIsAddTorsionFree`, `MalcevBracketRing.isBinaryLieAlgebra_of_invertible_two`, `BinaryLie.SuperAlgEquiv.ofSubsingletonOdd`, `BinaryLie.purelyEvenZeroLinearEquiv`, `BinaryLie.isSolvable_purelyEvenZero_iff`
- `BinaryLie.ImagOctMalcev`, `BinaryLie.ImagOctMalcev.of`, `BinaryLie.ImagOctMalcev.toImag`, `BinaryLie.ImagOctMalcev.linearEquiv`, `BinaryLie.ImagOctMalcev.satisfiesSagle`, `BinaryLie.ImagOctMalcev.instMalcevRing`, `BinaryLie.ImagOctMalcev.instMalcevAlgebra`, `BinaryLie.ImagOctMalcev.instIsBinaryLieAlgebra`, `BinaryLie.ImagOctMalcev.unitVec`, `BinaryLie.ImagOctMalcev.mul_mul_self_left`
- `BinaryLie.finrank_imagOctMalcev`, `BinaryLie.derivedSeries_imagOctMalcev_eq_top`, `BinaryLie.not_isSolvable_imagOctMalcev`, `BinaryLie.isSimpleSuperalgebra_imagOctMalcev`, `BinaryLie.not_isLieSuperalgebra_imagOctMalcev`

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Sagle 1961](https://doi.org/10.1090/s0002-9947-1961-0143791-x), *Malcev algebras*; [Filippov 1976](https://doi.org/10.1007/bf01877239), *Central simple Mal'tsev algebras*; [Grishkov 1981](https://doi.org/10.1070/im1981v017n02abeh001334), *Structure and Representation of Binary-Lie Algebras*


### Superalgebra Equivalences and the Two-Dimensional Binary Lie Superalgebra `B₂`

`PaperLib.Algebra.NonAssoc.BinaryLie.SuperalgebraB2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/BinaryLie/SuperalgebraB2.lean) · 42 public theorems · 12 definitions · 505 lines

Isomorphisms of `ZMod 2`-graded non-associative superalgebras, structure-transfer theorems, the two-dimensional simple non-Lie binary Lie superalgebra `B₂(R)`, and concrete `ℚ`-witnesses:

1. **Superalgebra equivalences (`SuperAlgEquiv`)**: `R`-linear bijections preserving multiplication and `ZMod 2`-grading, with `refl`, `symm`, `trans`, homogeneous projection compatibility `map_proj`, and transport of `IsBinaryLieSuperalgebra`, `IsSimpleSuperalgebra`, and `IsLieSuperalgebra`.
2. **The two-dimensional superalgebra `B₂` (`SuperalgebraB2`)**: carried by `R × R` with `e * e = 0`, `e * x = -x * e = x`, `x * x = e`, proved to be a binary Lie superalgebra over any commutative ring `R`, simple over any field `K`, and not a Lie superalgebra whenever `(3 : R) ≠ 0`.
3. **Non-vacuity and non-tautology witnesses (`AbelianAlg`, `witness_b2_rat`, `witness_abelian_rat`)**: separating Lie, binary Lie, and simple superalgebras on nontrivial `ℚ`-algebras.

**Main declarations**

- `BinaryLie.SuperAlgEquiv`, `BinaryLie.SuperAlgEquiv.refl`, `BinaryLie.SuperAlgEquiv.symm`, `BinaryLie.SuperAlgEquiv.trans`, `BinaryLie.SuperAlgEquiv.map_proj`, `BinaryLie.SuperAlgEquiv.isBinaryLieSuperalgebra_iff`, `BinaryLie.SuperAlgEquiv.isSimpleSuperalgebra_iff`, `BinaryLie.SuperAlgEquiv.isLieSuperalgebra_iff`
- `BinaryLie.SuperalgebraB2`, `BinaryLie.b2Grading`, `BinaryLie.instIsBinaryLieSuperalgebraB2`, `BinaryLie.isSimpleSuperalgebra_b2`, `BinaryLie.not_isLieSuperalgebra_b2`
- `BinaryLie.AbelianAlg`, `BinaryLie.witness_b2_rat`, `BinaryLie.witness_abelian_rat`

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Kuzmin 1998](https://doi.org/10.1007/bf02671589), *Binary lie algebras of small dimensions*; [Abdelwahab, Calderón & Kaygorodov 2019](https://doi.org/10.1142/s0218196719500437), *The algebraic and geometric classification of nilpotent binary Lie algebras*; [Kaygorodov, Popov & Volkov 2018](https://doi.org/10.1080/00927872.2018.1459647), *Degenerations of binary Lie and nilpotent Malcev algebras*


### Weight Functionals and the Weight Formula for Binary Lie Superalgebras

`PaperLib.Algebra.NonAssoc.BinaryLie.WeightFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/BinaryLie/WeightFormula.lean) · 51 public theorems · 11 definitions · 809 lines

Flags: 1 formalization caveat

Weight functionals, the weight formula over an arbitrary commutative ring, and the formal power series deformation argument proving vanishing of the weight defect over fields of characteristic zero:

1. **Odd multiplication and weight functionals (`oddMul`, `IsWeightFunctional`)**: the symmetric `R`-bilinear odd-odd product `oddMul : ↥(𝒮 1) →ₗ[R] ↥(𝒮 1) →ₗ[R] ↥(𝒮 0)`, the surjectivity criterion `exists_eq_one_of_surjective`, the weight functional predicate `IsWeightFunctional`, the weight defect `sigmaOf`, and the kernel-valued defect vector `hVec`.
2. **Weight identities and the weight formula over a commutative ring**: scalar identities `weight_phi_identity` and `weight_lam_half_identity`, kernel/symmetry identities (`weight_basic_ker`, `weight_basic_u`, `weight_lam_symm`, `weight_lam_hVec_ker`), and the weight formula `weight_formula`, `sigmaOf_mul_eq_zero`, and `sigmaOf_indep` whenever `2` is invertible.
3. **Formal power series deformation (`thetaOp`, `psiSeries`, `phiSeries`, `lamSeries`, `tauSeries`)**: over a field `K` of characteristic zero, the differential identities for the one-parameter deformation `(Λ, Φ)` of `(λ, φ)` and the truncation lemma `trunc_weight_formula` over `K⟦X⟧ ⧸ (X^k)` via `BaseChange` and `extendLinear`.
4. **Vanishing of the weight defect (`sigmaOf_eq_zero`, `lam_evenAct_oddMul_eq`)**: whenever `↥(𝒮 1)` is finite-dimensional over `K` (`[CharZero K]`), Cayley--Hamilton forces `Λ(a)` to be constant, yielding `σ = 0` and `λ((ax)y) = λ(a)λ(xy)`.
5. **Non-vacuity witnesses on `SuperalgebraB2`**: positive and negative weight functional witnesses exercising `weight_formula` and `lam_evenAct_oddMul_eq` on `SuperalgebraB2 ℚ`.

**Main declarations**

- `BinaryLie.oddMul`, `BinaryLie.exists_eq_one_of_surjective`, `BinaryLie.IsWeightFunctional`, `BinaryLie.sigmaOf`, `BinaryLie.hVec`
- `BinaryLie.weight_phi_identity`, `BinaryLie.weight_lam_half_identity`, `BinaryLie.weight_scalar_identities`, `BinaryLie.weight_basic_ker`, `BinaryLie.weight_basic_u`, `BinaryLie.weight_lam_symm`, `BinaryLie.weight_lam_hVec_ker`
- `BinaryLie.weight_formula`, `BinaryLie.sigmaOf_mul_eq_zero`, `BinaryLie.sigmaOf_indep`
- `BinaryLie.thetaOp`, `BinaryLie.psiSeries`, `BinaryLie.phiSeries`, `BinaryLie.lamSeries`, `BinaryLie.tauSeries`, `BinaryLie.derivative_phiSeries`, `BinaryLie.derivative_lamSeries`, `BinaryLie.derivative_phiSeries_evenAct_sub`, `BinaryLie.trunc_weight_formula`
- `BinaryLie.phiSeries_evenAct`, `BinaryLie.lamSeries_mul_eq_zero`, `BinaryLie.lamSeries_eq_C`, `BinaryLie.sigmaOf_eq_zero`, `BinaryLie.lam_evenAct_oddMul_eq`
- `BinaryLie.b2Lam`, `BinaryLie.b2Phi`, `BinaryLie.isWeightFunctional_b2`, `BinaryLie.witness_weightFormula_b2_rat`

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Grishkov, Rasskazova & Shestakov 2024](https://doi.org/10.1016/j.jalgebra.2023.07.030), *Simple binary Lie and non-Lie superalgebra has solvable even part*; [Grishkov, Shestakov & Rasskazova 2022](https://doi.org/10.1007/s10469-022-09663-1), *New Examples of Binary Lie Superalgebras and Algebras*


### Compatible, Matching, and Annihilator-Valued Bilinear Structures

`PaperLib.Algebra.NonAssoc.Compatible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Compatible.lean) · 143 public theorems · 25 definitions · 1,479 lines

Coordinate-free theory of compatible, $\sigma$-matching, interchangeable, totally compatible, and mutually annihilating $R$-bilinear multiplications on a module $V$, together with compatible associative algebra structures, mutations, isomorphism and anti-isomorphism transport, centroid multiplications, annihilator-valued bilinear maps and endomorphisms, and proper totally compatible structures on associative algebras.

**Main declarations**

- **Bilinear annihilators and compatibility** (`LinearMap`): `bilinAnnihilator`, `bilinAnnihilator_mul_eq_annihilator`, `mulSpan_mul_eq_squareSubmodule`, `IsCompatibleAssoc`, `isAssociative_add_iff_isCompatibleAssoc`, `isAssociative_smul_add_smul_of_isCompatibleAssoc`, `IsSigmaMatching`, `isSigmaMatching_one_iff`, `isSigmaMatching_swap_iff`, `isSigmaMatching_self_iff_isAssociative`, `IsSigmaMatching.isCompatibleAssoc`, `IsInterchangeable`, `isInterchangeable_refl`, `IsTotallyCompatible`, `isTotallyCompatible_self_iff_isAssociative`, `isTotallyCompatible_iff_forall_isSigmaMatching`, `isTotallyCompatible_iff_isInterchangeable_and_exists_isSigmaMatching`, `AreMutuallyAnnihilating`, `areMutuallyAnnihilating_iff_mulSpan_le_bilinAnnihilator`, `isInterchangeable_sum`, `isInterchangeable_sum_of_pairwise`, `isSigmaMatching_sum_of_forall`, `isTotallyCompatible_sum_of_forall`, `isSigmaMatching_sum_of_pairwise`, `isTotallyCompatible_sum_of_pairwise`, `isSigmaMatching_sum_right`, `isTotallyCompatible_sum_right`, `isAssociative_sum_of_pairwise_isCompatibleAssoc`, `nonAssocBilinProd2`, `interchangeableNonCompatMul₁`, `interchangeableNonCompatMul₂`.
- **Algebra structures, mutations, centroids, and proper structures** (`NonAssocAlgebra`): `IsSigmaMatchingStructure`, `IsInterchangeableStructure`, `IsTotallyCompatibleStructure`, `isSigmaMatchingStructure_add_iff_isAssociative`, `isTotallyCompatibleStructure_add_iff_isAssociative`, `mutationMul`, `IsAntiAut`, `antiAutEquivMulOpposite`, `mapBilin`, `antiMapBilin`, `AreIsomorphicStructures`, `AreAntiIsomorphicStructures`, `centroidMul`, `IsAnnihilatorValuedBilin`, `annihilatorValuedBilinOfCompl`, `isAnnihilatorValuedBilin_iff_exists_compl_bilin`, `IsAnnihilatorValuedMap`, `NonAssocRing.IsCentroidMap.isTotallyCompatibleStructure_centroidMul`, `IsAnnihilatorValuedStructure`, `isTotallyCompatibleStructure_centroidMul_add_iff`, `IsProperTotallyCompatibleStructure`, `isProperTotallyCompatibleStructure_of_unital`, `isProperTotallyCompatibleStructure_of_squareSubmodule_eq_bot`.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Elduque & Myung 1994](https://doi.org/10.1007/978-94-015-8279-7), *Mutations of Alternative Algebras*; [Odesskii & Sokolov 2006](https://doi.org/10.1155/imrn/2006/43734), *Algebraic structures connected with pairs of compatible associative algebras*; [Golubchik & Sokolov 2002](https://doi.org/10.1023/a:1020141820038), *Compatible Lie Brackets and Integrable Equations of the Principal Chiral Model Type*


### Brešar's Cyclic Map Theorem and Non-Unital Jordan Algebra Homomorphisms

`PaperLib.Algebra.NonAssoc.JordanHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/JordanHom.lean) · 52 public theorems · 8 definitions · 813 lines

This module develops two foundational components connecting associative commutator generation and non-unital Jordan algebra homomorphisms (with scalar-invariant two-sided ideal quotients and Jacobson's special universal envelope developed in `PaperLib.Algebra.NonAssoc.SpecialUniversalEnvelope`):

1. **Brešar's cyclic map theorem (`AddMonoidHom.cyclicDefect`, `AddMonoidHom.cyclicCenter`, `AddMonoidHom.bresar_cyclic_of_mem_closure_doubleCommutators`, `LinearMap.cyclicDefect`, `LinearMap.cyclicCenter`, `LinearMap.bresar_cyclic_of_mem_adjoin_doubleCommutators`, `LinearMap.bresar_cyclic_of_mem_adjoin_doubleCommutators_of_two_ne_zero`)**: for any possibly non-unital associative ring `A` and `2`-torsion-free abelian group `X`, every biadditive skew-symmetric map `f : A →+ A →+ X` satisfying `f (x * x) x = 0` has completely alternating cyclic defect `cyclicDefect f x y z = f (x * y) z + f (y * z) x + f (z * x) y` that satisfies the Hochschild `3`-cocycle identity, cuts out a non-unital subring `cyclicCenter`, and vanishes whenever an argument lies in the non-unital subring (or `F`-subalgebra) generated by double commutators `⁅⁅a, b⁆, ⁅c, d⁆⁆`.
2. **Non-unital Jordan algebra homomorphisms (`AntiCommutator.homEquiv`, `AntiCommutator.apply_mul_add_mul_comm`, `AntiCommutator.map_mul_self_of_two_torsion_free`, `AntiCommutator.map_mul_self`, `AntiCommutator.map_mul_mul_self`, `AntiCommutator.map_mul_mul_left_right`, `AntiCommutator.map_one_isIdempotentElem`, `AntiCommutator.map_one_mul_apply`, `AntiCommutator.apply_mul_map_one`, `AntiCommutator.map_one_mul_of_mem_adjoin`, `AntiCommutator.mul_map_one_of_mem_adjoin`)**: characterization and construction of `AntiCommutator A →ₙₐ[F] AntiCommutator B` from anticommutator-preserving `F`-linear maps, preservation of squares, cubes, and symmetric products `x * y * x` under `2`-torsion-freeness or `[Invertible (2 : F)]`, and idempotence and two-sided identity action of the image of `1` on the generated non-unital subalgebra when `A` is unital.
3. **Non-vacuity and sharpness witnesses**: nontrivial cyclic and non-cyclic skew-symmetric `ℚ`-bilinear maps on `Matrix (Fin 2) (Fin 2) ℚ` and on a `3`-dimensional commutative nilpotent `ℚ`-algebra `CommNilpotentThreeRat`.

**Main declarations**

- `AddMonoidHom.cyclicDefect`, `AddMonoidHom.cyclicCenter`, `AddMonoidHom.bresar_cyclic_of_mem_closure_doubleCommutators`, `LinearMap.cyclicDefect`, `LinearMap.cyclicCenter`, `LinearMap.bresar_cyclic_of_mem_adjoin_doubleCommutators`, `LinearMap.bresar_cyclic_of_mem_adjoin_doubleCommutators_of_two_ne_zero`
- `AntiCommutator.homEquiv`, `AntiCommutator.apply_mul_add_mul_comm`, `AntiCommutator.map_mul_self_of_two_torsion_free`, `AntiCommutator.map_mul_self`, `AntiCommutator.map_mul_mul_self`, `AntiCommutator.map_mul_mul_left_right`, `AntiCommutator.map_one_isIdempotentElem`, `AntiCommutator.map_one_mul_apply`, `AntiCommutator.apply_mul_map_one`, `AntiCommutator.map_one_mul_of_mem_adjoin`, `AntiCommutator.mul_map_one_of_mem_adjoin`
- `LinearMap.exists_nontrivial_bresar_cyclic_matrix_rat`, `LinearMap.exists_skew_not_cyclic_matrix_rat`, `CommNilpotentThreeRat`, `CommNilpotentThreeRat.exists_skew_not_cyclic`

**Sources**: [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [Brešar 2007](https://doi.org/10.1017/s0308210504001088), *Characterizing homomorphisms, derivations and multipliers in rings with idempotents*; [Brešar 1988](https://doi.org/10.1090/s0002-9939-1988-0929422-1), *Jordan derivations on semiprime rings*; [Herstein 1957](https://doi.org/10.1090/s0002-9939-1957-0095864-2), *Jordan derivations of prime rings*


### Left-Symmetric and Lie-Admissible Bilinear Algebras

`PaperLib.Algebra.NonAssoc.LeftSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/LeftSymmetric.lean) · 132 public theorems · 33 definitions · 1,020 lines

Coordinate-free theory of arbitrary `R`-bilinear multiplications `mul : U →ₗ[R] U →ₗ[R] U` over a commutative ring `R`, centered on left-symmetric (left pre-Lie) algebras, Lie-admissible algebras, the algebraic curvature tensor, the Bianchi identity, canonical bridges with Mathlib's `LeftPreLieAlgebra` and `LieAdmissibleAlgebra`, dual Lie representations, and separation witnesses.

**Main declarations**

- `LinearMap.cyclicSum`, `LinearMap.leftMul`, `LinearMap.rightMul`, `LinearMap.commBracket`, `LinearMap.mulAssociator`, `LinearMap.algCurvature`, `LinearMap.IsLieAdmissible`, `LinearMap.IsAssociative`, `LinearMap.IsLeftSymmetric`: core operators and classes of bilinear multiplication.
- `LinearMap.mulAssociator_sub_swap_eq_neg_algCurvature`, `LinearMap.cyclicSum_commBracket_eq_cyclicSum_algCurvature`, `LinearMap.isLieAdmissible_iff_cyclicSum_algCurvature_eq_zero`, `LinearMap.isLeftSymmetric_iff_algCurvature_eq_zero`, `LinearMap.IsLeftSymmetric.isLieAdmissible`, `LinearMap.IsLeftSymmetric.leftMul_commBracket`, `LinearMap.IsLeftSymmetric.rightMul_mul`, `LinearMap.isLeftSymmetric_of_isAssociative`, `LinearMap.IsLeftSymmetric.isAssociative_of_commBracket_eq_zero`: the Bianchi identity and left-symmetric representation identities.
- `LeftPreLieAlgebra.isLeftSymmetric_mul`, `LieAdmissibleAlgebra.isLieAdmissible_mul`, `Associative.isAssociative_mul`, `LieAlgebra.lieBracket`, `LinearMap.BilinAlg`, `LinearMap.BilinLie`, `LinearMap.lieRingOfBracket`, `LinearMap.lieAlgebraOfBracket`: canonical bridges between bilinear maps and Mathlib algebra typeclasses.
- `LinearMap.leftMulTranspose`, `LinearMap.rightMulTranspose`, `LinearMap.adTranspose`, `LinearMap.dualLieRepr`, `LinearMap.IsLeftSymmetric.dualLieRepr_commBracket`, `LeftPreLieAlgebra.dualLieHom`, `LieAdmissibleAlgebra.toEnd_dual_eq_neg_adTranspose`: transpose operators and the dual Lie representation.
- `LinearMap.nonAssocLeftSymmMul`, `LinearMap.commNonLeftSymmMul`, `LinearMap.nonLieAdmissibleMul`: characteristic-free separation witnesses over any nontrivial commutative ring.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Burde 2006](https://doi.org/10.2478/s11533-006-0014-9), *Left-symmetric algebras, or pre-Lie algebras in geometry and physics*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*; [Segal 1992](https://doi.org/10.1007/bf01444735), *The structure of complete left-symmetric algebras*; [Bai 2008](https://doi.org/10.1142/s0219199708002752), *Left-symmetric bialgebras and an analogue of the classical Yang-Baxter equation*


### Malcev–Bruck–Kleinfeld Commutator Algebras and Concrete Witnesses

`PaperLib.Algebra.NonAssoc.Malcev.Alternative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Malcev/Alternative.lean) · 46 public theorems · 10 definitions · 560 lines

Alternative commutator algebras and concrete witnesses separating Lie, Malcev, and general anticommutative algebras over arbitrary commutative rings:

1. **Malcev–Bruck–Kleinfeld commutator theorem**: on any non-unital alternative ring `A` of arbitrary characteristic, Kleinfeld's identities `[x * x, y, z] = x * [x, y, z] + [x, y, z] * x` and `[x, y, x * z - z * x] = [x, y, z] * x - x * [x, y, z]`, the Bruck–Kleinfeld formula `malcevJacobian x y z = (6 : ℕ) • associator x y z` on `AltMalcev A`, and characteristic-free `MalcevRing (AltMalcev A)`, `MalcevAlgebra R (AltMalcev A)`, `SatisfiesSagle (AltMalcev A)`, and `sagleInnerDer` derivation membership.
2. **Characteristic-6 collapse**: collapse of `AltMalcev A` to a `LieRing` whenever `(6 : ℕ) • u = 0` for all `u : A`, specializing to `CharP B 2`, `CharP B 3`, and `CharP B 6`.
3. **Split octonion Malcev witness and four-dimensional non-Malcev witness**: non-Lie Malcev witness on `AltMalcev (TauCeti.Octonion R)` whenever `(6 : R) ≠ 0` (including `ℤ` and `ℚ`), and a four-dimensional anticommutative `R`-algebra `NonMalcevWitness R` (`⁅x, x⁆ = 0`) violating both Malcev's identity and Sagle's identity over every nontrivial commutative ring `R`.

**Main declarations**

- `associator_mul_self_left`, `associator_mul_self_right_inner`, `associator_commutator_right`
- `AltMalcev`, `AltMalcev.malcevJacobian_eq_six_nsmul_associator`, `AltMalcev.instMalcevRing`, `AltMalcev.instMalcevAlgebra`, `AltMalcev.satisfiesSagle`, `AltMalcev.sagleInnerDer_mem_derivationLieAlgebra`
- `AltMalcev.toLieRingOfSixNsmulEqZero`, `AltMalcev.toLieRingOfCharTwo`, `AltMalcev.toLieRingOfCharThree`, `AltMalcev.toLieRingOfCharSix`
- `TauCeti.Octonion.instMalcevAlgebra`, `TauCeti.Octonion.exists_malcevJacobian_ne_zero`, `TauCeti.Octonion.not_leibniz_lie`, `TauCeti.Octonion.exists_malcevJacobian_ne_zero_int`, `TauCeti.Octonion.exists_malcevJacobian_ne_zero_rat`
- `NonMalcevWitness`, `NonMalcevWitness.lie_self`, `NonMalcevWitness.malcevJacobian_basisVec_ne`, `NonMalcevWitness.not_malcev_jacobi`, `NonMalcevWitness.not_satisfiesSagle`

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Sagle 1961](https://doi.org/10.1090/s0002-9947-1961-0143791-x), *Malcev algebras*; [Elduque & Myung 1994](https://doi.org/10.1007/978-94-015-8279-7), *Mutations of Alternative Algebras*; [Filippov 1976](https://doi.org/10.1007/bf01875932), *On engelian Mal'tsev algebras*


### Malcev Rings, Malcev Algebras, Morphisms, and Lie Bridges

`PaperLib.Algebra.NonAssoc.Malcev.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Malcev/Basic.lean) · 97 public theorems · 21 definitions · 745 lines

Foundational definitions and basic structural theory of Malcev rings and Malcev algebras over arbitrary commutative rings without characteristic assumptions:

1. **Jacobian, Sagle defect, Malcev rings, and Malcev algebras**: `malcevJacobian`, `sagleDefect`, `SatisfiesSagle`, `MalcevRing`, and `MalcevAlgebra`, generalizing Lie rings and Lie algebras by relaxing `J(x, y, z) = 0` to Malcev's degree-four identity `J(x, y, ⁅x, z⁆) = ⁅J(x, y, z), x⁆`.
2. **Alternating Jacobian and Lie bridges**: characteristic-free skew-symmetry and cyclic and alternating laws for `malcevJacobian`, canonical embeddings `LieRing.toMalcevRing` and `LieAlgebra.toMalcevAlgebra`, and the exact criterion `MalcevRing.leibniz_lie_iff_malcevJacobian_eq_zero` yielding `MalcevRing.toLieRingOfJacobianEqZero`.
3. **Morphisms, equivalences, and bracket ring wrapper**: bundled `R`-linear homomorphisms `MalcevHom`, equivalences `MalcevEquiv` (preserving `SatisfiesSagle`), and the non-associative bracket ring wrapper `MalcevBracketRing` bridging to `NonUnitalAlgHom` and `TauCeti.derivationLieAlgebra`.

**Main declarations**

- `malcevJacobian`, `sagleDefect`, `SatisfiesSagle`, `MalcevRing`, `MalcevAlgebra`
- `MalcevRing.lie_skew`, `malcevJacobian_cycle`, `MalcevRing.malcevJacobian_swap_left`, `MalcevRing.malcevJacobian_self_left`
- `LieRing.toMalcevRing`, `LieAlgebra.toMalcevAlgebra`, `MalcevRing.leibniz_lie_iff_malcevJacobian_eq_zero`, `MalcevRing.toLieRingOfJacobianEqZero`, `MalcevAlgebra.toLieAlgebraOfJacobianEqZero`
- `MalcevHom`, `MalcevEquiv`, `MalcevBracketRing`, `MalcevHom.toNonUnitalAlgHom`

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Sagle 1961](https://doi.org/10.1090/s0002-9947-1961-0143791-x), *Malcev algebras*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Filippov 1976](https://doi.org/10.1007/bf01875932), *On engelian Mal'tsev algebras*


### Lie Nucleus and Sagle's Four-Variable Identity for Malcev Algebras

`PaperLib.Algebra.NonAssoc.Malcev.Sagle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Malcev/Sagle.lean) · 25 public theorems · 7 definitions · 437 lines

Lie nucleus subalgebras and Sagle's four-variable identity and inner derivations for Malcev rings and Malcev algebras over arbitrary commutative rings:

1. **Lie nucleus (`MalcevRing.lieNucleus`, `MalcevAlgebra.lieNucleus`)**: elements `n` whose Jacobian `malcevJacobian n x y` vanishes for all `x, y`. Such elements act as left derivations of `⁅·, ·⁆` and of `malcevJacobian`, so `lieNucleus` is closed under the Malcev bracket and forms a `LieRing` and `LieAlgebra R`.
2. **Sagle's four-variable identity and inner derivations**: Sagle's inner operator `sagleInnerDer R a b` (`z ↦ ⁅a, ⁅b, z⁆⁆ - ⁅b, ⁅a, z⁆⁆ + ⁅⁅a, b⁆, z⁆`), characteristic-free derivation of `MalcevRing.ofSagle` and inner-derivation Leibniz compatibility from `SatisfiesSagle`, and conversely `(2 : ℕ) • sagleDefect x y z t = 0` in every `MalcevRing` (yielding `SatisfiesSagle` and derivation membership in `TauCeti.derivationLieAlgebra R (MalcevBracketRing M)` whenever `[Invertible (2 : R)]` or `[IsAddTorsionFree M]`).

**Main declarations**

- `MalcevRing.lieNucleus`, `MalcevRing.leibniz_lie_of_mem_lieNucleus`, `MalcevRing.lie_mem_lieNucleus`, `MalcevRing.instLieRingLieNucleus`
- `MalcevAlgebra.lieNucleus`, `MalcevAlgebra.instLieRingLieNucleus`, `MalcevAlgebra.instLieAlgebraLieNucleus`
- `sagleInnerAddEnd`, `malcevJacobian_sub_eq_sagleDefect`, `MalcevRing.ofSagle`, `sagleInnerAddEnd_lie_sub_eq`, `sagleInnerAddEnd_map_lie_of_sagle`
- `MalcevRing.sagleInnerEnd`, `sagleInnerDer`, `sagleInnerDer_mem_derivationLieAlgebra_of_sagle`
- `MalcevRing.two_nsmul_sagleDefect_eq_zero`, `MalcevRing.satisfiesSagle_of_isAddTorsionFree`, `MalcevAlgebra.satisfiesSagle_of_invertible_two`, `MalcevAlgebra.sagleInnerDer_mem_derivationLieAlgebra_of_invertible_two`, `MalcevAlgebra.sagleInnerDer_mem_derivationLieAlgebra_of_isAddTorsionFree`

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Sagle 1961](https://doi.org/10.1090/s0002-9947-1961-0143791-x), *Malcev algebras*; [Filippov 1976](https://doi.org/10.1007/bf01875932), *On engelian Mal'tsev algebras*


### Mock-Lie (Jacobi–Jordan) Algebras and Matrix Derivation Subalgebras

`PaperLib.Algebra.NonAssoc.MockLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/MockLie.lean) · 45 public theorems · 11 definitions · 761 lines

Theory of Mock-Lie (Jacobi–Jordan) algebras over arbitrary commutative rings: commutative non-associative algebras satisfying the Jacobi identity `J(x, y, z) = 0`. Covers core predicates, equivalence transport, annihilator and product-space dimension invariance, operator identities for left multiplication `L_x`, two-step nilpotency of finite-dimensional Mock-Lie algebras of dimension at most `4` when `2` and `3` are invertible, basis and matrix Lie subalgebra criteria for derivations of arbitrary non-associative algebras, and characteristic- and dimension-sharpness witnesses.

**Main declarations**

- `NonAssocAlg.IsCommutativeMul`, `NonAssocAlg.IsMockLieAlg`, `NonAssocAlg.IsTwoStepNilpotentAlg`, `NonAssocAlg.annihilatorSubmodule`, `NonAssocAlg.finrank_annihilatorSubmodule_congr`, `NonAssocAlg.finrank_mulSubmodule_top_congr`, `NonAssocAlg.isMockLieAlg_iff_satisfiesIdentities_jacobiJordanIdentities`, `NonAssocAlg.isTwoStepNilpotentAlg_iff_lowerCentralSubmodule_two_eq_bot`, `NonAssocAlg.IsTwoStepNilpotentAlg.isMockLieAlg`
- `NonAssocAlg.IsMockLieAlg.two_smul_mulLeft_sq`, `NonAssocAlg.IsMockLieAlg.three_smul_mul_sq_self`, `NonAssocAlg.IsMockLieAlg.twelve_smul_mulLeft_cube`, `NonAssocAlg.IsMockLieAlg.four_smul_mulLeft_cube`, `NonAssocAlg.IsMockLieAlg.mulLeft_cube_eq_zero`, `NonAssocAlg.IsMockLieAlg.isTwoStepNilpotentAlg_of_finrank_le_four`, `NonAssocAlg.IsMockLieAlg.mul_mul_mul_eq_zero_of_finrank_le_four`
- `NonAssocAlg.mem_derivationLieAlgebra_iff_basis`, `NonAssocAlg.derivationMatrixSubmodule`, `NonAssocAlg.derivationMatrixSubalgebra`, `NonAssocAlg.derivationLieAlgebraEquivMatrix`, `NonAssocAlg.finrank_derivationLieAlgebra_eq_finrank_matrixSubmodule`
- `NonAssocAlg.charThreeUnitMul`, `NonAssocAlg.charTwoNonNilpMul`, `NonAssocAlg.dimFiveNonTwoStepMul` and their Mock-Lie and non-two-step-nilpotency theorems

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Burde & Fialowski 2014](https://doi.org/10.1016/j.laa.2014.07.034), *Jacobi–Jordan algebras*; [Zusmanovich 2016](https://doi.org/10.1016/j.laa.2016.12.029), *Special and exceptional mock-Lie algebras*; [Camacho, Kaygorodov, Lopatkin & Salim 2020](https://doi.org/10.2478/cm-2020-0019), *The variety of dual mock-Lie algebras*


### Novikov Algebras, Operator Commutators, Unital Rigidity, and Gel'fand–Dorfman Constructions

`PaperLib.Algebra.NonAssoc.Novikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Novikov.lean) · 56 public theorems · 20 definitions · 931 lines

This module develops left and right Novikov rings and `R`-algebras over arbitrary commutative rings without characteristic or unitality hypotheses:

1. **Left and right Novikov rings and algebras** (`LeftNovikovRing`, `LeftNovikovAlgebra`, `RightNovikovRing`, `RightNovikovAlgebra`): left pre-Lie rings satisfying right-commutativity `(x * y) * z = (x * z) * y`, their `R`-bilinear algebra counterparts, dual right Novikov structures satisfying `x * (y * z) = y * (x * z)`, direct-product instances on `A × B`, and inheritance by `NonUnitalSubring` and `NonUnitalSubalgebra`.
2. **Opposite duality, commutative bridges, and multiplication operators**: opposite-ring bijection between left and right Novikov structures on `Aᵐᵒᵖ`, `abbrev` bridges from `NonUnitalCommRing`, `CommRing`, and commutative `Algebra R A`, pairwise commutativity of right multiplications, left-multiplication Lie representation, mixed operator commutator identities `⁅L_x, R_y⁆ = R_{x * y} - R_x ∘ R_y = R_{x * y} - R_y ∘ R_x` in `AddMonoid.End A` and `Module.End R A`, and the associator-commutator law `associator x z y - associator x y z = x * ⁅y, z⁆`.
3. **Zelmanov's unital rigidity theorem** (`LeftNovikovRing.commRingOfLeftId`, `RightNovikovRing.commRingOfRightId`): any left Novikov ring admitting a left identity `e` (`∀ x, e * x = x`), and dually any right Novikov ring admitting a right identity, is both commutative and associative, assembling into a `CommRing`.
4. **Gel'fand–Dorfman–Filipov differential construction** (`GelfandDorfman D c`): on any commutative `R`-algebra `A` with `D : Derivation R A A` and translation scalar `c : A`, the deformed product `x * y = x * D y + c * x * y` has associator `-x * y * (D (D z) + D (c * z))`, forming a `LeftNovikovAlgebra R`, with `c`-independent Wronskian Lie bracket isomorphic to `GelfandDorfman D 0` (`GelfandDorfman.wronskianLieEquiv`) and functoriality under intertwining algebra homomorphisms (`GelfandDorfman.map`).
5. **Witt-type polynomial models and pre-Lie separation**: univariate polynomial Witt multiplication and Lie bracket formulas on `GelfandDorfman (Polynomial.derivative' (R := R)) 0`, a characteristic-free noncommutative and nonassociative bivariate polynomial left Novikov algebra `GelfandDorfman.bivariateSepDerivation R`, and the `2 × 2` matrix separation witness over any nontrivial commutative ring.

**Main declarations**

- `LeftNovikovRing`, `LeftNovikovAlgebra`, `RightNovikovRing`, `RightNovikovAlgebra`, `NonUnitalCommRing.instLeftNovikovRing`, `NonUnitalCommRing.instRightNovikovRing`, `CommRing.instLeftNovikovRing`, `CommRing.instRightNovikovRing`, `Algebra.instLeftNovikovAlgebra`, `Algebra.instRightNovikovAlgebra`.
- `LeftNovikovRing.mulRight_commute`, `LeftNovikovRing.lie_mulRight_mulRight`, `LeftNovikovRing.lie_mulLeft_mulLeft`, `LeftNovikovRing.lie_mulLeft_mulRight`, `LeftNovikovRing.lie_mulLeft_mulRight'`, `LeftNovikovRing.associator_swap_right_sub`, `LeftNovikovRing.associator_swap_right_of_comm`, `LeftNovikovAlgebra.mulRight_commute`, `LeftNovikovAlgebra.lie_mulRight_mulRight`, `LeftNovikovAlgebra.lie_mulLeft_mulLeft`, `LeftNovikovAlgebra.lie_mulLeft_mulRight`, `LeftNovikovAlgebra.lie_mulLeft_mulRight'`.
- `LeftNovikovRing.mul_comm_of_left_id`, `LeftNovikovRing.mul_right_id_of_left_id`, `LeftNovikovRing.mul_assoc_of_left_id`, `LeftNovikovRing.commRingOfLeftId`, `RightNovikovRing.mul_comm_of_right_id`, `RightNovikovRing.mul_left_id_of_right_id`, `RightNovikovRing.mul_assoc_of_right_id`, `RightNovikovRing.commRingOfRightId`.
- `GelfandDorfman`, `GelfandDorfman.ofGelfandDorfman`, `GelfandDorfman.toGelfandDorfman`, `GelfandDorfman.toGelfandDorfman_associator`, `GelfandDorfman.toGelfandDorfman_lie`, `GelfandDorfman.wronskianLieEquiv`, `GelfandDorfman.map`.
- `GelfandDorfman.witt_mul_X_pow_succ`, `GelfandDorfman.witt_lie_X_pow_succ`, `GelfandDorfman.bivariateSepDerivation`, `GelfandDorfman.exists_mul_ne_comm_bivariateSep`, `GelfandDorfman.exists_mul_assoc_ne_bivariateSep`, `Matrix.exists_mul_right_comm_ne_fin_two`, `Matrix.not_exists_leftNovikovRing_fin_two`.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Gel'fand & Dorfman 1979](https://doi.org/10.1007/bf01078363), *Hamiltonian operators and algebraic structures related to them*; [Osborn 1992](https://doi.org/10.1080/00927879208824486), *Simple novikov algebras with an idempotent*; [Burde 2006](https://doi.org/10.2478/s11533-006-0014-9), *Left-symmetric algebras, or pre-Lie algebras in geometry and physics*


### Novikov–Poisson Algebras and Quadratic Novikov Algebras

`PaperLib.Algebra.NonAssoc.NovikovPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/NovikovPoisson.lean) · 91 public theorems · 19 definitions · 962 lines

Coordinate-free `R`-bilinear theory of Novikov–Poisson algebras (Xu, *J. Algebra* 185 (1996) and *J. Algebra* 190 (1997)) and quadratic Novikov algebras (Bordemann, 1997; Zhu–Chen, 2007) over an arbitrary commutative ring `R`, without characteristic or finite-dimensionality restrictions:

1. **Bilinear predicates and algebra bridges** (`NovikovPoisson.IsLeftNovikovBilin`, `NovikovPoisson.IsCommAssocBilin`, `NovikovPoisson.IsNovikovPoissonBilin`, `NovikovPoisson.IsNovikovPoissonEnd`): `R`-bilinear formulations of left Novikov, commutative associative, and Novikov–Poisson structures and their endomorphisms, together with two-way bridges to `LeftNovikovRing`, `LeftNovikovAlgebra`, `Algebra`, and `LinearMap.BilinAlg`.
2. **Gel'fand–Dorfman–Filipov–Xu differential and averaging constructions** (`NovikovPoisson.rightOpMul`, `NovikovPoisson.shiftedRightOpMul`): every derivation `D` on a commutative associative `R`-bilinear algebra `(A, ·)` and translation element `a : A` define a Novikov–Poisson algebra via `x * y = x · D y + (a · x) · y`, while every averaging-type linear endomorphism satisfying `d (x · d y) = d x · d y` makes `x * y = x · d y` associative and left Novikov.
3. **Xu's unital Novikov–Poisson derivation and structure theorem** (`NovikovPoisson.xuDerivation`, `NovikovPoisson.xuDerivation_map_mul`, `NovikovPoisson.star_eq_shiftedRightOpMul_xuDerivation`, `NovikovPoisson.xuDerivation_commute_of_map_one`): when `(A, ·)` admits a left identity `e`, the linear map `x ↦ e * x - (e * e) · x = e * x - x * e` is a derivation of `(A, ·)` commuting with every `e`-fixing Novikov–Poisson endomorphism and reconstructing `star` as `x * y = x · ∂ y + ((e * e) · x) · y`.
4. **Tensor products of Novikov–Poisson algebras** (`NovikovPoisson.tensorCdot`, `NovikovPoisson.tensorStar`, `NovikovPoisson.IsNovikovPoissonBilin.tensor`, `NovikovPoisson.IsNovikovPoissonEnd.tensorMap`): `(x₁ ⊗ x₂) · (y₁ ⊗ y₂) = (x₁ · y₁) ⊗ (x₂ · y₂)` and `(x₁ ⊗ x₂) * (y₁ ⊗ y₂) = (x₁ * y₁) ⊗ (x₂ · y₂) + (x₁ · y₁) ⊗ (x₂ * y₂)` equip `A₁ ⊗[R] A₂` with a canonical Novikov–Poisson structure functorial in `TensorProduct.map α β`.
5. **Quadratic Novikov algebras, central commutators, and concrete witnesses** (`NovikovPoisson.IsQuadraticNovikovBilin`, `NovikovPoisson.novikovCenter`, `NovikovPoisson.IsQuadraticNovikovBilin.comm_mem_novikovCenter`): in any left Novikov algebra carrying a symmetric nondegenerate invariant `R`-bilinear form, every commutator `y * z - z * y` lies in the two-sided annihilator center `novikovCenter star`, forcing two-step nilpotency of the sub-adjacent Lie algebra, accompanied by concrete witnesses on `R × R` and `Polynomial R`.

**Main declarations**

- `NovikovPoisson.IsLeftNovikovBilin`, `NovikovPoisson.instLeftNovikovRingBilinAlg`, `NovikovPoisson.instLeftNovikovAlgebraBilinAlg`, `LeftNovikovAlgebra.isLeftNovikovBilin_mul`.
- `NovikovPoisson.IsCommAssocBilin`, `Algebra.isCommAssocBilin_mul`, `NovikovPoisson.IsNovikovPoissonBilin`, `NovikovPoisson.IsNovikovPoissonEnd`.
- `NovikovPoisson.rightOpMul`, `NovikovPoisson.shiftedRightOpMul`, `NovikovPoisson.isNovikovPoissonBilin_shiftedRightOpMul_of_derivation`, `NovikovPoisson.isNovikovPoissonBilin_rightOpMul_of_derivation`, `NovikovPoisson.isNovikovPoissonBilin_mul_rightOpMul_derivation`, `NovikovPoisson.isNovikovPoissonBilin_mul_shiftedRightOpMul_derivation`, `NovikovPoisson.isAssociative_rightOpMul_of_averaging`, `NovikovPoisson.isLeftNovikovBilin_rightOpMul_of_averaging`.
- `NovikovPoisson.star_eq_cdot_star_one`, `NovikovPoisson.cdot_star_one_one_eq_star_one`, `NovikovPoisson.xuDerivation`, `NovikovPoisson.xuDerivation_eq_sub`, `NovikovPoisson.xuDerivation_map_mul`, `NovikovPoisson.star_eq_shiftedRightOpMul_xuDerivation`, `NovikovPoisson.xuDerivation_commute_of_map_one`.
- `NovikovPoisson.tensorCdot`, `NovikovPoisson.tensorStar`, `NovikovPoisson.IsCommAssocBilin.tensor`, `NovikovPoisson.IsNovikovPoissonBilin.tensor`, `NovikovPoisson.IsNovikovPoissonEnd.tensorMap`.
- `NovikovPoisson.IsQuadraticNovikovBilin`, `NovikovPoisson.novikovCenter`, `NovikovPoisson.IsQuadraticNovikovBilin.comm_mem_novikovCenter`, `NovikovPoisson.IsQuadraticNovikovBilin.commBracket_commBracket_eq_zero`, `NovikovPoisson.dualNumberMul`, `NovikovPoisson.hyperbolicForm`, `NovikovPoisson.isQuadraticNovikovBilin_dualNumber`, `NovikovPoisson.polynomialNovikovStar`, `NovikovPoisson.isNovikovPoissonBilin_polynomial`, `NovikovPoisson.exists_polynomialNovikovStar_ne_comm`.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Xu 1997](https://doi.org/10.1006/jabr.1996.6911), *Novikov–Poisson Algebras*; [Dong & Hong 2025](https://doi.org/10.1080/00927872.2025.2578694), *On quadratic Novikov algebras*; [Bokut', Chen & Zhang 2016](https://doi.org/10.1016/j.jalgebra.2016.12.006), *On free Gelfand–Dorfman–Novikov–Poisson algebras and a PBW theorem*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Left Novikov Series, Osborn's Lemma, Shestakov–Zhang Theorems, and Towers' Radical

`PaperLib.Algebra.NonAssoc.NovikovSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/NovikovSeries.lean) · 27 public theorems · 3 definitions · 726 lines

Characteristic-free structural theory of nilpotency and solvability for left Novikov algebras over arbitrary commutative rings and fields:

1. **Osborn's lemma and ideal closure** (`LeftNovikovAlgebra`):
- `isTwoSidedIdealSubmodule_mulSubmodule`: the product `B * C` of two two-sided ideals is a two-sided ideal, whence all `subLowerPower`, `subRightPower`, `subLeftPower`, and `subDerivedSeries` terms of a two-sided ideal remain two-sided ideals, and the sum of two nilpotent two-sided ideals is nilpotent (`isNilpotent_sup`).
2. **Shestakov–Zhang equivalence and Itô's theorem**:
- Concise lower central series recursion (`subLowerPower_succ_eq_for_submodule`) and `subLowerPower_square_le_rightPower`: `(A²)^m ≤ A_L^{m+1}`.
- `subRightPower_three_pow_le_derivedSeries`: `(A^{(m)})_L^{3^n} ≤ A^{(m+n)}`.
- `nilpotent_solvable_tfae` (Shestakov–Zhang Theorem 3.3): `A` is right-nilpotent iff `A²` is nilpotent iff `A` is solvable; plus `isNilpotent_iff_isSolvable_and_isLeftNilpotent`.
- `ito_derivedSeries_two_eq_bot` / `ito_four_mul_eq_zero`: Shestakov–Zhang Itô's theorem for `A = S + T` with `S * S = ⊥` and `T * T = ⊥`.
3. **Towers' nilpotent radical and separation witnesses**:
- `exists_greatest_nilpotent_ideal`, `nilpotentRadical`, and `isNilpotent_iff_nilpotentRadical_eq_top` for finite-dimensional left Novikov algebras.
- Two-dimensional witnesses over `ℚ`: `nonNilpotentSolvableMul` (right-nilpotent and solvable, not nilpotent) and `nilpotentTwoDimMul` (nilpotent of index 3).

**Main declarations**

- `LeftNovikovAlgebra.isTwoSidedIdealSubmodule_mulSubmodule`, `LeftNovikovAlgebra.isTwoSidedIdealSubmodule_subLowerPower`, `LeftNovikovAlgebra.isNilpotent_sup`, `LeftNovikovAlgebra.subRightPower_three_pow_le_derivedSeries`, `LeftNovikovAlgebra.subLowerPower_square_le_rightPower`, `LeftNovikovAlgebra.nilpotent_solvable_tfae`, `LeftNovikovAlgebra.ito_derivedSeries_two_eq_bot`, `LeftNovikovAlgebra.ito_four_mul_eq_zero`, `LeftNovikovAlgebra.exists_greatest_nilpotent_ideal`, `LeftNovikovAlgebra.nilpotentRadical`, `LeftNovikovAlgebra.isNilpotent_iff_nilpotentRadical_eq_top`
- `LeftNovikovAlgebra.nonNilpotentSolvableMul`, `LeftNovikovAlgebra.nilpotentTwoDimMul`

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Shestakov & Zhang 2020](https://doi.org/10.1080/00927872.2020.1789652), *Solvability and nilpotency of Novikov algebras*; [Osborn 1992](https://doi.org/10.1080/00927879208824486), *Simple novikov algebras with an idempotent*; [Filippov 1989](https://doi.org/10.1007/bf01158719), *A class of simple nonassociative algebras*


### Albert's Fourth-Power Theorem for Commutative Algebras

`PaperLib.Algebra.NonAssoc.PowerAssociative.Albert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/PowerAssociative/Albert.lean) · 3 public theorems · 0 definitions · 301 lines

Albert's 1948 criterion for power-associativity of commutative nonassociative algebras: over any commutative ring `R` in which `2`, `3`, and `5` are invertible, fourth-power associativity $(x \cdot x) \cdot (x \cdot x) = x \cdot (x \cdot (x \cdot x))$ implies full power-associativity.

**Main declarations**

- `albert_polarized_fourth_power`: full fourth-difference polarization of $(x \cdot x) \cdot (x \cdot x) = x \cdot (x \cdot (x \cdot x))$ in a commutative nonassociative `R`-algebra with `Invertible (2 : R)`.
- `isPowerAssociative_of_isFourthPowerAssociative`: **Albert's fourth-power theorem** for commutative nonassociative `R`-algebras when `2`, `3`, and `5` are invertible in `R`.
- `isPowerAssociative_iff_fourth_power`: equivalence between `IsPowerAssociative A` and the fourth-power identity `(x * x) * (x * x) = x * (x * (x * x))` when `2`, `3`, and `5` are invertible in `R`.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Albert 1948](https://doi.org/10.1090/s0002-9947-1948-0027750-7), *Power-associative rings*; [Albert 1950](https://doi.org/10.1090/s0002-9947-1950-0038959-x), *A theory of power-associative commutative algebras*


### Iterated Powers, Power-Associativity Classes, and Alternative / Jordan Power-Associativity

`PaperLib.Algebra.NonAssoc.PowerAssociative.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/PowerAssociative/Basic.lean) · 27 public theorems · 5 definitions · 485 lines

Foundational theory of single-element powers in nonassociative magmas and rings:

1. **Iterated right-nested powers and magma-level classes**: right-nested positive powers `rightMulPow` ($x^{\langle n + 1 \rangle}$), unital powers `unitalMulPow` ($x^{[m]}$), and the classes `IsThirdPowerAssociative`, `IsFourthPowerAssociative`, and `IsPowerAssociative`, together with permanence under `Semigroup`, `CommMagma`, `IsFlexible`, `Prod`, `MulHomClass` pullback, `MulEquiv`, `MulMemClass`, and `MulOpposite`.
2. **Alternative rings and commutative Jordan algebras**: unconditional power-associativity of all (not necessarily unital) alternative rings in arbitrary characteristic, and commutativity of the power multiplication operators $L_{x^{\langle n + 1 \rangle}}$ plus power-associativity for every commutative Jordan `R`-algebra with `Invertible (2 : R)`.

**Main declarations**

- `rightMulPow`, `unitalMulPow`: right-nested positive powers $x^{\langle n + 1 \rangle}$ on any magma and unital powers $x^{[m]}$ on any magma with `One`.
- `IsThirdPowerAssociative`, `IsFourthPowerAssociative`, `IsPowerAssociative`: magma-level typeclasses for $(x \cdot x) \cdot x = x \cdot (x \cdot x)$, $(x \cdot x) \cdot (x \cdot x) = x \cdot (x \cdot (x \cdot x))$, and $x^{\langle a + 1 \rangle} \cdot x^{\langle b + 1 \rangle} = x^{\langle a + b + 2 \rangle}$, with permanence across `Semigroup`, `CommMagma`, `Prod`, `MulMemClass`, `MulEquiv`, and `MulOpposite`.
- `associator_rightMulPow_eq_zero`, `IsAlternative.instIsPowerAssociative`: every (not necessarily unital) alternative ring of arbitrary characteristic is power-associative.
- `CommJordan.mulLeft_rightMulPow_mem_adjoin`, `CommJordan.commute_mulLeft_rightMulPow`, `CommJordan.isPowerAssociative`: in any commutative Jordan `R`-algebra with `Invertible (2 : R)`, all left multiplications by powers of a single element commute and the algebra is power-associative.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Albert 1948](https://doi.org/10.1090/s0002-9947-1948-0027750-7), *Power-associative rings*; [Albert 1950](https://doi.org/10.1090/s0002-9947-1950-0038959-x), *A theory of power-associative commutative algebras*


### Kokoris Sharpness Counterexamples in Characteristics `2`, `3`, and `5`

`PaperLib.Algebra.NonAssoc.PowerAssociative.Kokoris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/PowerAssociative/Kokoris.lean) · 47 public theorems · 9 definitions · 648 lines

Explicit finite-dimensional commutative nonassociative algebras demonstrating that each of the three prime invertibility hypotheses (`2`, `3`, and `5`) in Albert's fourth-power theorem is independently indispensable, together with a non-vacuity separation witness failing third-power associativity:

1. `KokorisCharTwo`: `3`-dimensional commutative `ZMod 2`-algebra on `Fin 3 → ZMod 2` in which `3` and `5` are invertible and `IsFourthPowerAssociative` holds, yet `e₁^{⟨2⟩} * e₁^{⟨3⟩} ≠ e₁^{⟨5⟩}`.
2. `KokorisCharThree`: `5`-dimensional commutative `ZMod 3`-algebra on `Fin 5 → ZMod 3` in which `2` and `5` are invertible and `IsFourthPowerAssociative` holds, yet `e₁^{⟨2⟩} * e₁^{⟨3⟩} ≠ e₁^{⟨5⟩}`.
3. `KokorisCharFive`: `6`-dimensional commutative `ZMod 5`-algebra on `Fin 6 → ZMod 5` in which `2` and `3` are invertible and `IsFourthPowerAssociative` holds, yet `e₁^{⟨2⟩} * e₁^{⟨4⟩} ≠ e₁^{⟨6⟩}`.
4. `not_isThirdPowerAssociative_nonAltRing_int`, `not_isFourthPowerAssociative_nonAltRing_int`, and `exists_commRing_isThirdPowerAssociative_not_isFourthPowerAssociative`: non-vacuity separation witnesses showing that a nontrivial nonassociative ring can fail `IsThirdPowerAssociative` (and hence `IsFourthPowerAssociative`), and that a nontrivial commutative third-power associative ring can still fail `IsFourthPowerAssociative`.

**Main declarations**

- `KokorisCharTwo`, `KokorisCharTwo.instIsFourthPowerAssociative`, `KokorisCharTwo.invertible_three_and_five`, `KokorisCharTwo.not_isPowerAssociative`
- `KokorisCharThree`, `KokorisCharThree.instIsFourthPowerAssociative`, `KokorisCharThree.invertible_two_and_five`, `KokorisCharThree.not_isPowerAssociative`
- `KokorisCharFive`, `KokorisCharFive.instIsFourthPowerAssociative`, `KokorisCharFive.invertible_two_and_three`, `KokorisCharFive.not_isPowerAssociative`
- `not_isThirdPowerAssociative_nonAltRing_int`, `not_isFourthPowerAssociative_nonAltRing_int`, `exists_commRing_isThirdPowerAssociative_not_isFourthPowerAssociative`

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Kokoris 1952](https://doi.org/10.1073/pnas.38.6.534), *Power-Associative Commutative Algebras of Degree Two*; [Kokoris 1956](https://doi.org/10.2307/1969601), *Simple Power-Associative Algebras of Degree Two*; [Albert 1948](https://doi.org/10.1090/s0002-9947-1948-0027750-7), *Power-associative rings*


### General Non-Associative Series, Sums of Nilpotent Ideals, and Associative Radicals

`PaperLib.Algebra.NonAssoc.Series` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Series.lean) · 77 public theorems · 9 definitions · 957 lines

Submodule-relative series (`leftPower`, `subDerivedSeries`, `subRightPower`, `subLeftPower`, `subLowerPower`), subalgebra and surjective-homomorphism transport, ideal-sum nilpotency, and the associative series collapse and nilpotent radical:

1. **Left powers and submodule-relative series** (`NonAssocAlgebra`):
- `leftPower R A` (`A_R^k`), `IsLeftNilpotent R A`, and inclusions among `leftPower`, `rightPower`, `lowerPower`, and `derivedSeries`.
- Submodule-relative `subDerivedSeries`, `subRightPower`, `subLeftPower`, and `subLowerPower` with monotonicity, antitonicity, and inclusion chains.
- `NonUnitalSubalgebra` subtype bridges and surjective `NonUnitalAlgHom` transport.
2. **Sums of nilpotent two-sided ideals**:
- Lattice interpolation showing `I ⊔ J` is nilpotent whenever `I, J` are nilpotent two-sided ideals whose lower powers remain two-sided ideals of `A`.
3. **Associative series and nilpotent radical**:
- Coincidence `subLowerPower R S k = subRightPower R S k` and `subDerivedSeries R S m = subLowerPower R S (2 ^ m)`, giving `isSolvable_iff_isNilpotent_of_assoc`, `isRightNilpotent_iff_isNilpotent_of_assoc`, and the greatest nilpotent two-sided ideal `assocNilpotentRadical K A` in finite dimension.

**Main declarations**

- `NonAssocAlgebra.leftPower`, `NonAssocAlgebra.IsLeftNilpotent`, `NonAssocAlgebra.IsNilpotent.isLeftNilpotent`, `NonAssocAlgebra.IsLeftNilpotent.isSolvable`
- `NonAssocAlgebra.subDerivedSeries`, `NonAssocAlgebra.subRightPower`, `NonAssocAlgebra.subLeftPower`, `NonAssocAlgebra.subLowerPower`
- `NonAssocAlgebra.isNilpotent_subalgebra_iff`, `NonAssocAlgebra.isRightNilpotent_subalgebra_iff`, `NonAssocAlgebra.isSolvable_subalgebra_iff`
- `NonAssocAlgebra.IsNilpotent.map_surjective`, `NonAssocAlgebra.IsRightNilpotent.map_surjective`, `NonAssocAlgebra.IsLeftNilpotent.map_surjective`, `NonAssocAlgebra.IsSolvable.map_surjective`
- `NonAssocAlgebra.IsTwoSidedIdealSubmodule.iSup`, `NonAssocAlgebra.IsTwoSidedIdealSubmodule.biSup`, `NonAssocAlgebra.isNilpotent_sup_of_subLowerPower_ideal`
- `NonAssocAlgebra.subLowerPower_eq_subRightPower_of_assoc`, `NonAssocAlgebra.subDerivedSeries_eq_subLowerPower_two_pow_of_assoc`, `NonAssocAlgebra.isRightNilpotent_iff_isNilpotent_of_assoc`, `NonAssocAlgebra.isSolvable_iff_isNilpotent_of_assoc`, `NonAssocAlgebra.assocNilpotentRadical`

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Shestakov & Zhang 2020](https://doi.org/10.1080/00927872.2020.1789652), *Solvability and nilpotency of Novikov algebras*


### Jet Shift Derivations, Smooth Jet Evaluation, Weight Gradings, and Tree Monomial Generation

`PaperLib.Algebra.NonAssoc.ShiftNovikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/ShiftNovikov.lean) · 73 public theorems · 12 definitions · 1,067 lines

1. **Jet shift derivation (`MvPolynomial.shiftDeriv`)**: `R`-derivation sending `X (i, k)` to `X (i, k + 1)` over any commutative ring `R`, with iterate formula, `rename` intertwining, general Leibniz rule `iterate_shiftDeriv_mul`, factorial–binomial identity, and Wronskian iterate expansion.

**Main declarations**

- `MvPolynomial.shiftDeriv`, `MvPolynomial.shiftDeriv_def`, `MvPolynomial.shiftDeriv_X`, `MvPolynomial.shiftDeriv_C`, `MvPolynomial.iterate_shiftDeriv_X`, `MvPolynomial.shiftDeriv_rename`, `MvPolynomial.iterate_shiftDeriv_rename`, `MvPolynomial.iterate_shiftDeriv_mul`, `MvPolynomial.factorial_mul_choose_sub_choose_pred`, `MvPolynomial.iterate_shiftDeriv_wronskian`.
- `MvPolynomial.jetCoords`, `MvPolynomial.scaledJetEval`, `MvPolynomial.scaledJetEvalAlgHom`, `MvPolynomial.contDiff_scaledJetEval`, `MvPolynomial.deriv_scaledJetEval`, `MvPolynomial.iteratedDeriv_scaledJetEval`, `MvPolynomial.exists_smooth_jetCoords_eqOn`, `MvPolynomial.eq_zero_of_scaledJetEval_zero_at_zero`, `MvPolynomial.eq_zero_of_scaledJetEval_eq_zero`, `MvPolynomial.jetCoords_eq_zero_of_iteratedDeriv_eq_zero`, `MvPolynomial.scaledJetEval_X_eq_zero`, `MvPolynomial.scaledJetEval_eq_constantCoeff_of_forall_mem_vars`, `MvPolynomial.scaledJetEval_monomial_eq_zero`.
- `MvPolynomial.monomialWeight`, `MvPolynomial.IsWeightHomogeneous`, `MvPolynomial.IsWeightHomogeneous.mul`, `MvPolynomial.IsWeightHomogeneous.shiftDeriv`, `GelfandDorfman.isWeightHomogeneous_mul_weightOne`, `GelfandDorfman.weightOneSubalgebra`, `GelfandDorfman.mem_weightOneSubalgebra_iff`.
- `OrderedTree.unitMonomial`, `OrderedTree.unitDegProfile`, `OrderedTree.unitDegProfile_fertility_one`, `OrderedTree.unitMonomial_eq_prod_unitDegProfile`, `OrderedTree.unitMonomial_isWeightHomogeneous`, `OrderedTree.exists_of_unitDegProfile_fertility_one`, `OrderedTree.not_exists_unitDegProfile_of_fertility_ne_one`, `GelfandDorfman.unitMonomial_mem_nonUnitalSubring_closure`, `GelfandDorfman.unitMonomial_one_child_eq`, `GelfandDorfman.unitMonomial_two_children_eq`, `GelfandDorfman.exists_mul_ne_comm_shiftDeriv`, `GelfandDorfman.exists_mul_assoc_ne_shiftDeriv`, `GelfandDorfman.X_one_notMem_closure_X_zero`.

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Dzhumadiľdaev & Löfwall 2002](https://doi.org/10.4310/hha.2002.v4.n2.a8), *Trees, free right-symmetric algebras, free Novikov algebras and identities*; [Gel'fand & Dorfman 1979](https://doi.org/10.1007/bf01078363), *Hamiltonian operators and algebraic structures related to them*


### Structure Theory of Simple Finite-Dimensional Left Novikov Algebras

`PaperLib.Algebra.NonAssoc.SimpleNovikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/SimpleNovikov.lean) · 14 public theorems · 4 definitions · 672 lines

Finite-dimensional simple left Novikov algebras over a field `F` (under standard Lean axioms):

1. **Envelope & Fitting theorem**: `mulRightSubalgebra F A` is a commutative subalgebra of `Module.End F A` stabilized by `[mulLeft F x, -]`, containing `LinearMap.id` and inverses.
2. **Zelmanov's theorem (`[CharZero F]`)**: `A` has a left identity and is a field (`zelmanov_simple_exists_left_id`, `zelmanovSimpleCommRing`, `zelmanov_simple_isField`).
3. **Non-left-quasiregularity**: fails over algebraically closed `F` in any characteristic.
4. **Base case & sharpness**: rank-one holds unconditionally; `AlbertXu (ZMod 3) 3 0 0` witnesses sharpness of `CharZero F` (`zelmanov_charZero_sharp`).

**Main declarations**

- `LeftNovikovAlgebra`: `mulRightSubalgebra`, `mulRightSubalgebra_mul_comm`, `lie_mulLeft_mem_mulRightSubalgebra`, `exists_not_isNilpotent_mem_mulRightSubalgebra`, `exists_inv_mem_mulRightSubalgebra_of_not_isNilpotent`, `id_mem_mulRightSubalgebra_of_isSimpleRing`.
- `LeftNovikovRing`: `zelmanov_simple_exists_left_id`, `zelmanovSimpleCommRing`, `zelmanov_simple_isField`, `not_forall_exists_add_eq_mul_of_isSimpleRing`, `exists_left_id_of_finrank_eq_one`, `zelmanov_charZero_sharp`.

**Sources**: [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Xu 1996](https://doi.org/10.1006/jabr.1996.0356), *On Simple Novikov Algebras and Their Irreducible Modules*; [Osborn 1992](https://doi.org/10.1080/00927879208824486), *Simple novikov algebras with an idempotent*; [Filippov 1989](https://doi.org/10.1007/bf01158719), *A class of simple nonassociative algebras*


### Scalar-Invariant Two-Sided Ideal Quotients and Jacobson's Special Universal Envelope

`PaperLib.Algebra.NonAssoc.SpecialUniversalEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/SpecialUniversalEnvelope.lean) · 32 public theorems · 18 definitions · 615 lines

This module develops diamond-free `F`-module and non-unital `F`-algebra quotients by `F`-scalar-invariant two-sided ideals of possibly non-unital associative rings, the reduced tensor algebra `T⁺(J)` of an `F`-module `J`, and Jacobson's special universal envelope `U_s(J)` of a non-unital non-associative `F`-algebra `J` (such as a Jordan or anticommutator algebra):

1. **Scalar-invariant two-sided ideal quotients (`TwoSidedIdeal.IsSMulInvariant`, `TwoSidedIdeal.toSMulSubmodule`, `TwoSidedIdeal.toNonUnitalSubalgebra`, `TwoSidedIdeal.Quotient.instModule`, `TwoSidedIdeal.Quotient.mkNonUnitalAlgHom`, `TwoSidedIdeal.Quotient.liftNonUnitalAlgHom`, `TwoSidedIdeal.Quotient.factorNonUnitalAlgHom`)**: for any possibly non-unital ring `A` carrying an `F`-module structure and an `F`-scalar-invariant two-sided ideal `I`, `A ⧸ I` inherits an `F`-module and non-unital `F`-algebra structure from `A ⧸ I.toSMulSubmodule F` that agrees definitionally with `TwoSidedIdeal.Quotient.algebra` when `A` is unital and with the `ℤ`-module structure of `TwoSidedIdeal.Quotient.addCommGroup`.
2. **Reduced tensor algebra (`ReducedTensorAlgebra`, `ReducedTensorAlgebra.ι`, `ReducedTensorAlgebra.adjoin_range_ι_eq_top`, `ReducedTensorAlgebra.hom_ext`, `ReducedTensorAlgebra.lift`)**: the non-unital associative `F`-subalgebra of `TensorAlgebra F J` generated by `TensorAlgebra.ι F`, together with its universal bijection `(J →ₗ[F] B) ≃ (ReducedTensorAlgebra F J →ₙₐ[F] B)` into any possibly non-unital associative `F`-algebra `B` constructed via `Unitization F B`.
3. **Jacobson's special universal envelope (`SpecialUniversalEnvelope`, `SpecialUniversalEnvelope.ι`, `SpecialUniversalEnvelope.adjoin_range_ι_eq_top`, `SpecialUniversalEnvelope.compIota`, `SpecialUniversalEnvelope.hom_ext`, `SpecialUniversalEnvelope.lift`, `SpecialUniversalEnvelope.lift_comp_ι`, `SpecialUniversalEnvelope.instNontrivialAntiCommutatorRat`)**: quotient of `ReducedTensorAlgebra F J` by the `F`-invariant two-sided ideal generated by `ι x * ι y + ι y * ι x - ι (x * y)`, with universal bijection `(J →ₙₐ[F] AntiCommutator B) ≃ (SpecialUniversalEnvelope F J →ₙₐ[F] B)` and a `[Nontrivial]` witness on `SpecialUniversalEnvelope ℚ (AntiCommutator ℚ)`.

**Main declarations**

- `TwoSidedIdeal.IsSMulInvariant`, `TwoSidedIdeal.isSMulInvariant_iff`, `TwoSidedIdeal.isSMulInvariant_span_of_forall`, `TwoSidedIdeal.toSMulSubmodule`, `TwoSidedIdeal.toNonUnitalSubalgebra`, `TwoSidedIdeal.Quotient.instSMul`, `TwoSidedIdeal.Quotient.instModule`, `TwoSidedIdeal.Quotient.mkNonUnitalAlgHom`, `TwoSidedIdeal.Quotient.nonUnitalAlgHom_ext`, `TwoSidedIdeal.Quotient.liftNonUnitalAlgHom`, `TwoSidedIdeal.Quotient.factorNonUnitalAlgHom`
- `ReducedTensorAlgebra`, `ReducedTensorAlgebra.ι`, `ReducedTensorAlgebra.adjoin_range_ι_eq_top`, `ReducedTensorAlgebra.hom_ext`, `ReducedTensorAlgebra.lift`
- `SpecialUniversalEnvelope`, `SpecialUniversalEnvelope.relIdeal`, `SpecialUniversalEnvelope.ι`, `SpecialUniversalEnvelope.adjoin_range_ι_eq_top`, `SpecialUniversalEnvelope.compIota`, `SpecialUniversalEnvelope.hom_ext`, `SpecialUniversalEnvelope.lift`, `SpecialUniversalEnvelope.lift_comp_ι`, `SpecialUniversalEnvelope.instNontrivialAntiCommutatorRat`

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*


### Symplectic Left-Symmetric and Symplectic Associative Algebras

`PaperLib.Algebra.NonAssoc.SymplecticLeftSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/SymplecticLeftSymmetric.lean) · 65 public theorems · 8 definitions · 794 lines

Coordinate-free algebraic theory of `R`-bilinear multiplications `mul : U →ₗ[R] U →ₗ[R] U` equipped with a nondegenerate left-invariant bilinear form `ω : LinearMap.BilinForm R U` over a commutative ring `R`, together with canonical product, commutator, symmetrized, and cube submodules, two-sided ideals, abelian left-symmetric vanishing, symplectic associative structure theorems, and characteristic-free separation witnesses.

**Main declarations**

- `LinearMap.mulSpan`, `LinearMap.commSpan`, `LinearMap.symmSpan`, `LinearMap.mulCubeSpan`, `LinearMap.IsTwoSidedIdeal`: product submodule `U · U`, commutator submodule `D(U · U)`, symmetrized submodule `S(U · U)`, triple-product submodule `U^3`, and two-sided ideal predicate for an `R`-bilinear multiplication `mul : U →ₗ[R] U →ₗ[R] U`.
- `LinearMap.commSpan_le_mulSpan`, `LinearMap.symmSpan_le_mulSpan`, `LinearMap.mulCubeSpan_le_mulSpan`, `LinearMap.commSpan_sup_symmSpan_eq_mulSpan`, `LinearMap.isTwoSidedIdeal_mulSpan`: inclusion hierarchy and polarization decomposition `D(U · U) ⊔ S(U · U) = U · U` when `[Invertible (2 : R)]`.
- `LinearMap.apply_mul_comm_right`, `LinearMap.apply_commBracket_cyclicSum_eq_zero`, `LinearMap.mem_orthogonal_mulSpan_iff`: two-cocycle identity for alternating left-invariant forms and orthogonal complement characterization `u ∈ ω.orthogonal (mulSpan mul) ↔ rightMul mul u = 0`.
- `LinearMap.IsLeftSymmetric.two_nsmul_rightMul_mul_eq_zero_of_commBracket_eq_zero`, `LinearMap.IsLeftSymmetric.mul_mul_eq_zero_of_commBracket_eq_zero`, `LinearMap.IsLeftSymmetric.mulCubeSpan_eq_bot_of_commBracket_eq_zero`, `LinearMap.IsLeftSymmetric.isIsotropic_mulSpan_of_commBracket_eq_zero`, `LinearMap.IsLeftSymmetric.isLagrangian_mulSpan_iff_isCoisotropic`: abelian symplectic left-symmetric algebras satisfy `2 • R_{u · v} = 0`, hence `U^3 = ⊥` and isotropy of `U · U` under `2`-cancellativity.
- `LinearMap.IsAssociative.leftMul_mul`, `LinearMap.IsAssociative.leftMul_mul_eq_neg_swap_of_symplectic`, `LinearMap.IsAssociative.two_nsmul_leftMul_mul_mul_eq_zero_of_symplectic`, `LinearMap.IsAssociative.mul_mul_mul_eq_zero_of_symplectic`, `LinearMap.IsAssociative.leftMul_and_rightMul_eq_zero_of_mem_mulCubeSpan`, `LinearMap.IsAssociative.mulCubeSpan_le_mulSpan_inf_orthogonal`, `LinearMap.IsAssociative.mul_eq_zero_of_mem_orthogonal_mulSpan_of_mem_mulSpan`, `LinearMap.IsAssociative.mul_mem_orthogonal_mulSpan`, `LinearMap.isCoisotropic_mulSpan_sup_orthogonal`, `LinearMap.IsAssociative.isTwoSidedIdeal_mulSpan_sup_orthogonal`, `LinearMap.IsAssociative.mul_eq_zero_of_mem_mulSpan_sup_orthogonal`: symplectic associative algebras satisfy `L_{u · v} = L_u ∘ L_v = -L_{v · u}`, `2 • L_{(u · v) · w} = 0`, four-fold nilpotency `((u · v) · w) · x = 0`, `U^3 ≤ (U · U) ⊓ (U · U)^⊥`, and `J = (U · U) ⊔ (U · U)^⊥` is a coisotropic two-sided ideal with `J · J = 0` under `2`-cancellativity.
- `LinearMap.stdSympFormProd`, `LinearMap.abelianSympAssocMul`, `LinearMap.nonAbelianSympLSAMul`, `LinearMap.isLagrangian_mulSpan_abelianSympAssocMul`, `LinearMap.abelianSympAssocMul_witness_properties`, `LinearMap.not_isIsotropic_mulSpan_nonAbelianSympLSAMul`, `LinearMap.nonAbelianSympLSAMul_witness_properties`: two-dimensional witnesses on `R × R`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Chu 1974](https://doi.org/10.1090/s0002-9947-1974-0342642-7), *Symplectic homogeneous spaces*; [Burde 2006](https://doi.org/10.2478/s11533-006-0014-9), *Left-symmetric algebras, or pre-Lie algebras in geometry and physics*; [Bai 2008](https://doi.org/10.1142/s0219199708002752), *Left-symmetric bialgebras and an analogue of the classical Yang-Baxter equation*


### Tortkara Algebras, Zinbiel Commutators, Metabelianity, and Nilpotency

`PaperLib.Algebra.NonAssoc.Tortkara` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/Tortkara.lean) · 106 public theorems · 21 definitions · 1,013 lines

Coordinate-free theory of anticommutative non-unital non-associative algebras over arbitrary commutative rings (characteristic-free), covering Tortkara algebras, Dzhumadil'daev's Zinbiel commutator theorem, metabelian algebras, lower central series nilpotency, isomorphism invariance (including derivation Lie algebra `Module.finrank`), and separation witnesses.

**Main declarations**

- `NonAssocAlg.IsAnticommutativeMul`, `NonAssocAlg.algJacobian`, `NonAssocAlg.IsLieAlg`, `NonAssocAlg.IsMalcevAlg`, `NonAssocAlg.IsTortkaraAlg`, `NonAssocAlg.IsLieAlg.isMalcevAlg`, `NonAssocAlg.MulBracket`, `NonAssocAlg.IsMalcevAlg.malcevRing`, `NonAssocAlg.IsMalcevAlg.malcevAlgebra`, `NonAssocAlg.IsLieAlg.lieRing`, `NonAssocAlg.IsLieAlg.lieAlgebra`, `NonAssocAlg.isMalcevAlg_malcevBracketRing`, `NonAssocAlg.isLieAlg_commutatorRing`
- `NonAssocAlg.IsMetabelianAlg`, `NonAssocAlg.mulSubmodule`, `NonAssocAlg.lowerCentralSubmodule`, `NonAssocAlg.lowerCentralSubmodule_antitone`, `NonAssocAlg.IsAnticommutativeMul.lowerCentralSubmodule_succ_eq_right`, `NonAssocAlg.IsNilpotentAlg`, `NonAssocAlg.isNilpotentAlg_iff_lowerCentralSubmodule_finrank_eq_bot`, `NonAssocAlg.IsAnticommutativeMul.finrank_lowerCentralSubmodule_one_le`, `NonAssocAlg.IsAnticommutativeMul.isNilpotentAlg_iff_lowerCentralSubmodule_finrank_sub_one_eq_bot`
- `NonAssocAlg.isAnticommutativeMul_iff_of_equiv`, `NonAssocAlg.isLieAlg_iff_of_equiv`, `NonAssocAlg.isMalcevAlg_iff_of_equiv`, `NonAssocAlg.isTortkaraAlg_iff_of_equiv`, `NonAssocAlg.isMetabelianAlg_iff_of_equiv`, `NonAssocAlg.lowerCentralSubmodule_map`, `NonAssocAlg.isNilpotentAlg_iff_of_equiv`, `NonAssocAlg.finrank_derivationLieAlgebra_congr`
- `NonAssocAlg.IsLieAlg.isTortkaraAlg_of_isMetabelianAlg`, `IsZinbielOp.algJacobian_commBracket`, `IsZinbielOp.tortkara_commBracket`, `IsZinbielOp.isTortkaraAlg_bilinAlg_commBracket`, `ZinbielAlgebra.isTortkaraAlg_bilinAlg_commBracket`
- `NonAssocAlg.heisenbergMul`, `NonAssocAlg.tortkaraNonMalcevMul`, `NonAssocAlg.lieNonTortkaraMul`

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Zhevlakov, Slin'ko, Shestakov & Shirshov 2021](https://openalex.org/W1538534850), *Rings that are nearly associative*; [Dzhumadil’daev 2007](https://doi.org/10.1007/s10958-007-0244-9), *Zinbiel algebras under q-commutators*; [Loday 1995](https://doi.org/10.7146/math.scand.a-12560), *CUP-Product for Leibnitz Cohomology and Dual Leibniz Algebras.*


### Universal Multiplicative Enveloping Algebras of Left Pre-Lie Algebras

`PaperLib.Algebra.NonAssoc.UniversalEnvelopingAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonAssoc/UniversalEnvelopingAlgebra.lean) · 82 public theorems · 42 definitions · 1,045 lines

Universal multiplicative (left-symmetric) enveloping algebra of a left pre-Lie `R`-algebra `A` over any commutative ring `R` via `RingQuot` on `TensorAlgebra R (A × A)`, unconditional smash-product tensor factorization `(_root_.UniversalEnvelopingAlgebra R A ⊗[R] TensorAlgebra R A) ≃ₗ[R] UniversalEnvelopingAlgebra R A` via `smashDeriv`, and the Kozybaev–Umirbaev PBW–word basis theorem (`rightSubalgebraAlgEquivFreeAlgebra`, `leftSubalgebraBasis`, `envelopingBasis`).

**Main declarations**

- `LeftPreLieAlgebra.RepPair`, `LeftPreLieAlgebra.RepPair.comp`, `LeftPreLieAlgebra.regularRepPair`
- `LeftPreLieAlgebra.UniversalEnvelopingAlgebra`, `inl`, `inr`, `universalRepPair`, `inlLieHom`, `lift`, `adjoin_range_inl_union_range_inr_eq_top`
- `ofLieEnveloping`, `ofTensorAlgebra`, `leftSubalgebra`, `rightSubalgebra`, `augmentation`, `rightIdeal`, `rightIdeal_eq_asIdeal_span`
- `smashDeriv`, `tensorEquiv`, `leftSubalgebraAlgEquiv`, `rightSubalgebraAlgEquivTensorAlgebra`, `quotientRightIdealAlgEquiv`, `isCompl_leftSubalgebra_rightIdeal`
- `tensorAlgebraAlgEquivFreeAlgebra`, `rightSubalgebraAlgEquivFreeAlgebra`, `leftSubalgebraBasis`, `envelopingBasis`, `LeftPreLieAlgebra.ZeroLeftPreLie`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Oudom & Guin 2008](https://doi.org/10.1017/is008001011jkt037), *On the Lie enveloping algebra of a pre-Lie algebra*; [Burde 2006](https://doi.org/10.2478/s11533-006-0014-9), *Left-symmetric algebras, or pre-Lie algebras in geometry and physics*; [Segal 1992](https://doi.org/10.1007/bf01444735), *The structure of complete left-symmetric algebras*


