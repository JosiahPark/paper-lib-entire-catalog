# Transposed Poisson

Area `PaperLib.Algebra.TransposedPoisson` of DeepMind's PaperLib: 13 modules, 596 public theorems, 144 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 97 | Transposed Poisson Algebras, Unital Derivation Bijection, and $F$-Manifold Compatibility |
| `DeltaPoisson` | 21 | Transposed $\delta$-Poisson Structures and $\delta$-Biderivations on Lie Algebras |
| `ExtensionMutation` | 42 | Transposed Poisson Extensions by Zero, Mutations, and Conjugation Transport |
| `ExteriorAtiyah` | 46 | Exterior Atiyah Derivations, Degree-Zero/One Projections, and Non-Positive Transposed Rigidity |
| `Gerstenhaber` | 27 | Graded Poisson Algebras, Gerstenhaber Algebras, and Unital Transposed Rigidity |
| `Graded` | 54 | Graded Transposed Poisson Algebras and the Unital Parity Dichotomy |
| `Huebschmann` | 23 | Huebschmann's Correspondence, Schouten–Rinehart Rigidity, and Exterior Obstructions |
| `LieStructure` | 93 | Transposed Poisson Structures on Lie Algebras and Hom-Lie Structures |
| `Mutational` | 60 | Mutational and Poisson-Type Transposed Poisson Structures on a Fixed Lie Algebra |
| `NLie` | 20 | Transposed Poisson $n$-Lie Algebras, Wronskian Lifts, and the BBGW Conjecture |
| `NovikovPoisson` | 24 | Novikov Algebras, Novikov--Poisson Algebras, and Transposed Poisson Twists |
| `SchoutenRinehart` | 24 | Bundled Lie–Rinehart Structures and the Schouten–Rinehart Gerstenhaber Bracket |
| `ThreeLie` | 65 | Transposed Poisson $3$-Lie Algebras, $\frac{1}{3}$-Derivations, and Structure Constants |

### Transposed Poisson Algebras, Unital Derivation Bijection, and $F$-Manifold Compatibility

`PaperLib.Algebra.TransposedPoisson.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/Basic.lean) · 97 public theorems · 16 definitions · 952 lines

Coordinate-free theory of ungraded transposed Poisson algebras over a commutative ring `R`, following Bai--Bai--Guo--Wu and Sartayev--Kaygorodov. A transposed Poisson bracket on a (not necessarily unital) commutative associative `R`-algebra `A` is `B : A →ₗ[R] A →ₗ[R] A` satisfying `LinearMap.IsLieBracket` and `(2 : ℕ) • (z * B x y) = B (z * x) y + B x (z * y)`.

**Main declarations**

- `LinearMap.IsTransposedLeibniz`, `LinearMap.IsTransposedPoissonBracket`, `LinearMap.IsMulDerivation`, `LinearMap.wronskianPreLie`, `LinearMap.wronskianBracket`, `LinearMap.IsPreLieCom`, `LinearMap.hertlingManinDefect`, `LinearMap.IsFManifoldAlgebra`, `Derivation.transposedPreLie`, `Derivation.transposedBracket`
- `LinearMap.IsTransposedLeibniz.derivationAtOne`, `LinearMap.transposedPoissonSubmodule`, `Derivation.transposedBracketEquiv`, `LinearMap.rescaleBracket`, `Derivation.tensorAdd`, `LinearMap.tensorTransposedBracket`
- `LinearMap.IsTransposedPoissonBracket.cyclic_mul_apply`, `LinearMap.IsTransposedPoissonBracket.cyclic_bracket_mul_left`, `LinearMap.IsTransposedPoissonBracket.homLie_jacobi`, `LinearMap.IsTransposedPoissonBracket.cyclic_mul_bracket`, `LinearMap.IsTransposedPoissonBracket.mixed_mul_bracket`, `LinearMap.rightLeibniz_and_isTransposedPoissonBracket_iff`, `LinearMap.isPoissonBracket_and_isTransposedPoissonBracket_iff`, `LinearMap.IsLieBracket.isTransposedLeibniz_iff_hertlingManinDefect`, `LinearMap.IsTransposedPoissonBracket.isFManifoldAlgebra`, `LinearMap.IsPoissonBracket.isFManifoldAlgebra`

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*; [Yuan & Hua 2021](https://doi.org/10.1080/03081087.2021.2003287), *1/2-(Bi)derivations and Transposed Poisson Algebra Structures on Lie Algebras*; [Hertling & Manin 1999](https://doi.org/10.1155/s1073792899000148), *Weak Frobenius manifolds*


### Transposed $\delta$-Poisson Structures and $\delta$-Biderivations on Lie Algebras

`PaperLib.Algebra.TransposedPoisson.DeltaPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/DeltaPoisson.lean) · 21 public theorems · 6 definitions · 335 lines

This module develops nontrivial $\delta$-derivations, $\delta$-biderivations, and transposed $\delta$-Poisson algebra structures on a Lie algebra `(L, ⁅·, ·⁆)` over a commutative ring `R`, together with their equivalence invariance, rigidity criterion, and concrete witness on the rational Heisenberg Lie algebra:

1. **Nontrivial $\delta$-derivations and $\delta$-biderivations**: `LieAlgebra.IsNontrivialDeltaDerivation`, `LieAlgebra.IsDeltaBiderivation`, `LieAlgebra.IsDeltaBiderivation.isDeltaDerivation_left`, `LieAlgebra.IsDeltaBiderivation.isDeltaDerivation_right`, `LieAlgebra.isDeltaBiderivation_iff_forall_left_right`, `LieAlgebra.lieBracketBilinearMap`, and `LieAlgebra.IsNontrivialDeltaBiderivation`.
2. **Transposed $\delta$-Poisson structures**: `LieAlgebra.IsTransposedDeltaPoissonMul`, `LieAlgebra.isTransposedDeltaPoissonMul_invOf_two_iff`, `LieAlgebra.IsNontrivialTransposedDeltaPoissonMul`, `LieAlgebra.IsTransposedDeltaPoissonMul.isDeltaDerivation_mulRight`, and `LieAlgebra.IsTransposedDeltaPoissonMul.isDeltaDerivation_mulLeft`.
3. **Equivalence transport, rigidity, and non-vacuity witness**: `LieAlgebra.isTransposedDeltaPoissonMul_iff_of_equiv`, `LieAlgebra.isNontrivialTransposedDeltaPoissonMul_iff_of_equiv`, `LieAlgebra.not_isNontrivialTransposedDeltaPoissonMul_of_deltaDerivation_le_span_id`, and `LieAlgebra.isNontrivialTransposedDeltaPoissonMul_heisenbergWitnessMul`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsNontrivialDeltaDerivation`, `isNontrivialDeltaDerivation_def`, `isNontrivialDeltaDerivation_iff`, `IsDeltaBiderivation`, `isDeltaBiderivation_def`, `isDeltaBiderivation_iff`, `IsDeltaBiderivation.isDeltaDerivation_left`, `IsDeltaBiderivation.isDeltaDerivation_right`, `isDeltaBiderivation_iff_forall_left_right`, `lieBracketBilinearMap`, `lieBracketBilinearMap_apply`, `IsNontrivialDeltaBiderivation`, `isNontrivialDeltaBiderivation_def`, `isNontrivialDeltaBiderivation_iff`, `IsTransposedDeltaPoissonMul`, `isTransposedDeltaPoissonMul_def`, `isTransposedDeltaPoissonMul_iff`, `isTransposedDeltaPoissonMul_invOf_two_iff`, `IsNontrivialTransposedDeltaPoissonMul`, `isNontrivialTransposedDeltaPoissonMul_def`, `isNontrivialTransposedDeltaPoissonMul_iff`, `IsTransposedDeltaPoissonMul.isDeltaDerivation_mulRight`, `IsTransposedDeltaPoissonMul.isDeltaDerivation_mulLeft`, `isTransposedDeltaPoissonMul_iff_of_equiv`, `isNontrivialTransposedDeltaPoissonMul_iff_of_equiv`, `not_isNontrivialTransposedDeltaPoissonMul_of_deltaDerivation_le_span_id`, `isNontrivialTransposedDeltaPoissonMul_heisenbergWitnessMul`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Yuan & Hua 2021](https://doi.org/10.1080/03081087.2021.2003287), *1/2-(Bi)derivations and Transposed Poisson Algebra Structures on Lie Algebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Transposed Poisson Extensions by Zero, Mutations, and Conjugation Transport

`PaperLib.Algebra.TransposedPoisson.ExtensionMutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/ExtensionMutation.lean) · 42 public theorems · 11 definitions · 552 lines

Develops standard Lie-Poisson multiplications (`LieAlgebra.IsPoissonMul`), conjugation transport along Lie algebra equivalences (`LieAlgebra.conjMul`), associative mutations (`LieAlgebra.mutationMul`), and central extensions by zero from complements of `[L, L]` (`LieAlgebra.extensionByZero`, `LieAlgebra.restrictToCenter`), with a concrete witness on `TauCeti.heisenberg ℚ`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPoissonMul`, `isPoissonMul_def`, `isPoissonMul_iff`, `IsPoissonMul.mul_comm`, `IsPoissonMul.mul_assoc`, `IsPoissonMul.poissonLeibniz`, `isPoissonMul_zero`, `IsPoissonMul.smul`, `IsPoissonMul.neg`, `isPoissonMul_iff_isNonUnitalPoissonBracket`, `conjMul`, `conjMul_def`, `conjMul_apply`, `conjMul_symm_conjMul`, `conjMul_conjMul_symm`, `conjMul_zero`, `isTransposedPoissonMul_conjMul_iff`, `isPoissonMul_conjMul_iff`, `transposedPoissonEquivOfConjMul`, `nonempty_transposedPoissonEquiv_iff_exists_conjMul`, `mutationMul`, `mutationMul_def`, `mutationMul_apply`, `mutationMul_zero`, `mutationMul_eq_zero_iff`, `isCommutative_mutationMul`, `isAssociative_mutationMul`, `conjMul_mutationMul`, `mutationMul_eq_sub`, `restrictToCenter`, `restrictToCenter_def`, `restrictToCenter_apply`, `extensionByZero`, `extensionByZero_def`, `extensionByZero_apply`, `extensionByZero_add_apply`, `extensionByZero_mem_center`, `extensionByZero_eq_zero_iff`, `isCommutative_extensionByZero_iff`, `isAssociative_extensionByZero_iff` …

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Yuan & Hua 2021](https://doi.org/10.1080/03081087.2021.2003287), *1/2-(Bi)derivations and Transposed Poisson Algebra Structures on Lie Algebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Exterior Atiyah Derivations, Degree-Zero/One Projections, and Non-Positive Transposed Rigidity

`PaperLib.Algebra.TransposedPoisson.ExteriorAtiyah` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/ExteriorAtiyah.lean) · 46 public theorems · 13 definitions · 939 lines

This module develops the exterior-algebra lifting of Atiyah derivations and the classification of degree-`≤ 0` graded transposed Poisson brackets on exterior algebras `ExteriorAlgebra A E` over an `R`-algebra `A`, for arbitrary commutative rings `R` and `A` and `(R, A)`-modules `E`:

1. **`R`-restricted integer grading on `ExteriorAlgebra A E`**: `TauCeti.exteriorIntGradingR R A E`, obtained by restricting scalars from `TauCeti.ExteriorAlgebra.integerGrading A E` to `R`, inheriting `GradedAlgebra` and `IsGradedCommutative`, together with membership and boundary lemmas.
2. **Degree-`0` and degree-`1` projections and the exterior annihilator**: `ExteriorAlgebra.degreeOneProj A E` (`ExteriorAlgebra.ιInv`), unconditional injectivity `ExteriorAlgebra.ι_injective`, degree-`0` and degree-`1` reconstruction lemmas, homogeneous induction `ExteriorAlgebra.hom_induction`, the exterior annihilator submodule `ExteriorAlgebra.exteriorAnnihilator A L`, the exterior nondegeneracy predicate `ExteriorAlgebra.IsExteriorlyNondegenerate A L`, field criteria, and `[Nontrivial R]` witnesses.
3. **Exterior Atiyah derivation equivalence and degree-`≤ 0` transposed Poisson classification**: `AtiyahDerivation.toExteriorDerivation` lifting `D : AtiyahDerivation R A E` to a degree-`0` `R`-linear graded derivation on `ExteriorAlgebra A E` via a square-zero derivation algebra, `A`-linearity and Lie-bracket preservation, the `R`-linear isomorphism `AtiyahDerivation.exteriorGradedDerivationEquiv`, negative-degree transposed vanishing `TauCeti.isGradedTransposedPoisson_exterior_iff_eq_zero_of_neg`, the degree-`0` transposed Poisson isomorphism `AtiyahDerivation.exteriorDegreeZeroTransposedEquiv`, and a `[Nontrivial R]` positive witness.

**Main declarations**

- `TauCeti.exteriorIntGradingR`, `TauCeti.instGradedAlgebraExteriorIntGradingR`, `TauCeti.mem_exteriorIntGradingR_iff`, `TauCeti.exteriorIntGradingR_of_neg`, `TauCeti.algebraMap_mem_exteriorIntGradingR_zero`, `TauCeti.ι_mem_exteriorIntGradingR_one`, `TauCeti.instIsGradedCommutativeExteriorIntGradingR`.
- `ExteriorAlgebra.degreeOneProj`, `ExteriorAlgebra.degreeOneProj_def`, `ExteriorAlgebra.degreeOneProj_algebraMap`, `ExteriorAlgebra.degreeOneProj_ι`, `ExteriorAlgebra.ι_injective`, `ExteriorAlgebra.algebraMap_algebraMapInv_of_mem_integerGrading_zero`, `ExteriorAlgebra.ι_degreeOneProj_of_mem_integerGrading_one`, `ExteriorAlgebra.degreeOneProj_eq_zero_of_mem_integerGrading`, `ExteriorAlgebra.hom_induction`.
- `ExteriorAlgebra.exteriorAnnihilator`, `ExteriorAlgebra.exteriorAnnihilator_def`, `ExteriorAlgebra.mem_exteriorAnnihilator_iff`, `ExteriorAlgebra.IsExteriorlyNondegenerate`, `ExteriorAlgebra.isExteriorlyNondegenerate_def`, `ExteriorAlgebra.isExteriorlyNondegenerate_iff`, `ExteriorAlgebra.ι_mul_ι_ne_zero_of_linearIndependent`, `ExteriorAlgebra.isExteriorlyNondegenerate_of_linearIndependent`, `ExteriorAlgebra.isExteriorlyNondegenerate_fin_two`, `ExteriorAlgebra.not_isExteriorlyNondegenerate_self`.
- `AtiyahDerivation.exteriorGradedDerivation_ext`, `AtiyahDerivation.toExteriorDerivation`, `AtiyahDerivation.toExteriorDerivation_algebraMap`, `AtiyahDerivation.toExteriorDerivation_ι`, `AtiyahDerivation.toExteriorDerivation_mul`, `AtiyahDerivation.toExteriorDerivation_mem_grading`, `AtiyahDerivation.isGradedDerivation_toExteriorDerivation`, `AtiyahDerivation.toExteriorDerivation_add`, `AtiyahDerivation.toExteriorDerivation_smul`, `AtiyahDerivation.toExteriorDerivation_a_smul`, `AtiyahDerivation.toExteriorDerivation_lie`, `AtiyahDerivation.exteriorGradedDerivationEquiv`, `TauCeti.isGradedTransposedPoisson_exterior_iff_eq_zero_of_neg`, `TauCeti.gradedTransposedPoisson_exterior_eq_bot_of_neg`, `AtiyahDerivation.exteriorDegreeZeroTransposedEquiv`, `AtiyahDerivation.exteriorDegreeZeroTransposedEquiv_id_ne_zero`.

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Graded Poisson Algebras, Gerstenhaber Algebras, and Unital Transposed Rigidity

`PaperLib.Algebra.TransposedPoisson.Gerstenhaber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/Gerstenhaber.lean) · 27 public theorems · 10 definitions · 719 lines

This module develops `ℤ`-graded Poisson algebras of arbitrary integer degree `k`, Gerstenhaber algebras (`k = -1`), transposed Gerstenhaber algebras, the trilinear Gerstenhaber transposed defect, and unital Gerstenhaber rigidity over an arbitrary commutative ring `R`:

1. **Graded Poisson, Gerstenhaber, and transposed Gerstenhaber algebras**: `TauCeti.IsGradedPoissonAlgebra`, `TauCeti.IsGerstenhaberAlgebra`, `TauCeti.IsTransposedGerstenhaber`, and the `R`-trilinear defect map `TauCeti.gerstenhaberTransposedDefect`, with exact homogeneous evaluation and vanishing characterization `TauCeti.isTransposedGerstenhaber_iff_defect_eq_zero`.
2. **Unital transposed Gerstenhaber classification**: under `[Invertible (2 : R)]`, `TauCeti.transposedGerstenhaberEquiv` establishes an `R`-linear isomorphism `𝒜 (-1) ≃ₗ[R] gradedTransposedPoissonSubmodule 𝒜 (-1)` via `oddElementBracket` and evaluation at `(1, 1)`, yielding `TauCeti.isTransposedGerstenhaber_iff_eq_zero_of_nonneg` when `𝒜 p = ⊥` for all `p < 0`.
3. **Left Leibniz rule and closed defect formula** (non-unital, characteristic-free): `TauCeti.IsGerstenhaberAlgebra.leibniz_left` and `TauCeti.IsGerstenhaberAlgebra.gerstenhaberTransposedDefect_of_mem`, expressing the transposed defect of any Gerstenhaber algebra on homogeneous triples `(x, y, z)` as `(-1)^(p * (q - 1)) • (B z y * x) + (-1)^(r * (p - 1)) • (B x z * y)`.
4. **Unital Gerstenhaber rigidity** (characteristic-free, no `[Invertible (2 : R)]`): `TauCeti.IsGradedPoissonAlgebra.bracket_one_right`, `TauCeti.IsGradedPoissonAlgebra.bracket_one_left`, `TauCeti.IsGerstenhaberAlgebra.bracket_one_right`, `TauCeti.IsGerstenhaberAlgebra.bracket_one_left`, and `TauCeti.IsGerstenhaberAlgebra.isTransposedGerstenhaber_iff_eq_zero`, proving that on any unital Koszul graded-commutative algebra, a Gerstenhaber bracket is transposed Gerstenhaber if and only if it vanishes identically.
5. **Nontrivial separation witnesses**: a nonzero Gerstenhaber algebra on `TrivSqZeroExt R[X] R[X]` (with `R[X]` in degree `0` and `R[X] · ε` in degree `1`, bracket `[f · ε, g] = f * g'`), proving it fails `IsTransposedGerstenhaber`; failure of `IsGradedPoissonAlgebra` for `oddElementBracket` on `ExteriorAlgebra R R`; and a non-unital square-zero witness in degree `-1` showing that the odd-element formula vanishes identically even for a nonzero degree-`-1` element `θ ≠ 0`.

**Main declarations**

- `TauCeti.IsGradedPoissonAlgebra`, `TauCeti.isGradedPoissonAlgebra_iff`, `TauCeti.isGradedPoissonAlgebra_zero`, `TauCeti.IsGradedPoissonAlgebra.leibniz_right_mem`, `TauCeti.IsGradedPoissonAlgebra.leibniz_left`, `TauCeti.IsGradedPoissonAlgebra.bracket_one_right`, `TauCeti.IsGradedPoissonAlgebra.bracket_one_left`.
- `TauCeti.IsGerstenhaberAlgebra`, `TauCeti.isGerstenhaberAlgebra_iff`, `TauCeti.isGerstenhaberAlgebra_zero`, `TauCeti.IsTransposedGerstenhaber`, `TauCeti.isTransposedGerstenhaber_iff`, `TauCeti.isTransposedGerstenhaber_zero`.
- `TauCeti.gerstenhaberTransposedDefect`, `TauCeti.gerstenhaberTransposedDefect_def`, `TauCeti.gerstenhaberTransposedDefect_of_mem`, `TauCeti.isTransposedGerstenhaber_iff_defect_eq_zero`.
- `TauCeti.transposedGerstenhaberEquiv`, `TauCeti.transposedGerstenhaberEquiv_def`, `TauCeti.coe_transposedGerstenhaberEquiv_apply`, `TauCeti.coe_transposedGerstenhaberEquiv_symm_apply`, `TauCeti.isTransposedGerstenhaber_iff_eq_zero_of_nonneg`.
- `TauCeti.IsGerstenhaberAlgebra.leibniz_left`, `TauCeti.IsGerstenhaberAlgebra.gerstenhaberTransposedDefect_of_mem`, `TauCeti.IsGerstenhaberAlgebra.bracket_one_right`, `TauCeti.IsGerstenhaberAlgebra.bracket_one_left`, `TauCeti.IsGerstenhaberAlgebra.isTransposedGerstenhaber_eq_zero`, `TauCeti.IsGerstenhaberAlgebra.isTransposedGerstenhaber_iff_eq_zero`.
- `TauCeti.exists_nontrivial_isGerstenhaberAlgebra_ne_zero`, `TauCeti.exists_nontrivial_isGerstenhaberAlgebra_not_isTransposedGerstenhaber`, `TauCeti.not_isGerstenhaberAlgebra_oddElementBracket`, `TauCeti.exists_nonunital_oddElementBracket_eq_zero_of_ne_zero`.

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Graded Transposed Poisson Algebras and the Unital Parity Dichotomy

`PaperLib.Algebra.TransposedPoisson.Graded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/Graded.lean) · 54 public theorems · 11 definitions · 1,205 lines

This module develops `ℤ`-graded transposed Poisson algebras of arbitrary integer degree `k` over a commutative ring `R`, following `TauCeti.IsGradedCommutative`, `TauCeti.IsGradedLieAlgebra`, and `TauCeti.IsGradedDerivation`:

1. **Non-unital graded commutativity, graded transposed Leibniz, and graded half-derivations**: `TauCeti.IsNonUnitalGradedCommutative`, `TauCeti.IsGradedTransposedLeibniz`, `TauCeti.IsGradedTransposedPoisson`, and `TauCeti.IsGradedHalfDerivation`, showing left multiplication by homogeneous elements yields graded `1/2`-derivations.
2. **Sign forcing, half-derivation rigidity, and master parity identity**: graded skew-symmetry forces the shifted sign `(-1)^(r * (p + k))` (whereas the unshifted sign incurs a `(1 - (-1)^(k * r))` defect); absence of nontrivial graded `1/2`-derivations over a field of rank `> 1` forces zero multiplication; characteristic-free master parity identity and even-degree graded cyclic identity.
3. **Unital parity dichotomy, automatic Jacobi, and negative-odd rigidity**: unital reconstruction and parity split; even-degree bijection with `gradedDerivationSubmodule` via `evenDerivationBracket`; odd-degree bijection with `𝒜 k` via `oddElementBracket`; automatic graded Jacobi in both parities; and odd-degree / negative-odd rigidity.
4. **Nontrivial separation witnesses** on `ExteriorAlgebra R R` with `TauCeti.ExteriorAlgebra.integerGrading R R` at `k = 1` (positive) and `k = -1` (negative).

**Main declarations**

- `TauCeti.IsNonUnitalGradedCommutative`, `TauCeti.IsGradedTransposedLeibniz`, `TauCeti.IsGradedTransposedPoisson`, `TauCeti.IsGradedHalfDerivation`, `TauCeti.IsGradedHalfDerivation.IsScalar`, `TauCeti.IsGradedTransposedLeibniz.isGradedHalfDerivation_mulLeft`.
- `TauCeti.gradedTransposedLeibniz_swap_iff`, `TauCeti.unshifted_transposedLeibniz_swap_defect`, `TauCeti.mul_eq_zero_of_isGradedHalfDerivation_isScalar`, `TauCeti.mul_eq_zero_of_isGradedHalfDerivation_isScalar_of_one_lt_finrank`, `TauCeti.IsGradedTransposedPoisson.master_parity_identity`, `TauCeti.IsGradedTransposedPoisson.cyclic_even`.
- `TauCeti.IsGradedTransposedLeibniz.unital_reconstruction`, `TauCeti.IsGradedTransposedLeibniz.unital_parity_split`, `TauCeti.evenDerivationBracket`, `TauCeti.isGradedTransposedPoisson_evenDerivationBracket`, `TauCeti.gradeSignEnd`, `TauCeti.oddElementBracket`, `TauCeti.isGradedTransposedPoisson_oddElementBracket`, `TauCeti.gradedTransposedPoissonSubmodule`, `TauCeti.gradedEvenTransposedEquiv`, `TauCeti.gradedOddTransposedEquiv`, `TauCeti.isGradedTransposedPoisson_iff_eq_zero_of_odd_of_eq_bot`, `TauCeti.isGradedTransposedPoisson_iff_eq_zero_of_odd_of_neg`.
- `TauCeti.exists_nontrivial_isGradedTransposedPoisson_odd_one`, `TauCeti.not_isGradedTransposedPoisson_exterior_contractLeft_wronskian`, `TauCeti.exists_nontrivial_not_isGradedTransposedPoisson_neg_one`.

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*


### Huebschmann's Correspondence, Schouten–Rinehart Rigidity, and Exterior Obstructions

`PaperLib.Algebra.TransposedPoisson.Huebschmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/Huebschmann.lean) · 23 public theorems · 3 definitions · 976 lines

Building on `PaperLib.Algebra.TransposedPoisson.{ExteriorAtiyah,Gerstenhaber,SchoutenRinehart}`, this module establishes Huebschmann's bijection between bundled Lie–Rinehart structures and Gerstenhaber brackets on exterior algebras, complete Schouten–Rinehart transposed Gerstenhaber rigidity, low-degree exterior-annihilator obstructions, the field case, and gauge Lie–Rinehart rigidity over arbitrary commutative rings `R` and `A`:

1. **Huebschmann's correspondence and characteristic-`2` sharpness**: `LieRinehartStructure.ofGerstenhaber` recovers a bundled `LieRinehartStructure R A L` from any degree-`1`-alternating Gerstenhaber bracket on `ExteriorAlgebra A L`, establishing the canonical characteristic-free equivalence `LieRinehartStructure.huebschmannEquivAlternating` and, when `[Invertible (2 : R)]`, the unconditional equivalence `LieRinehartStructure.huebschmannEquiv`. Over `ZMod 2`, `LieRinehartStructure.exists_isGerstenhaberAlgebra_zmod_two_not_alternating` constructs a Gerstenhaber bracket on `ExteriorAlgebra (ZMod 2) (ZMod 2 × ZMod 2)` with `B (ι (1, 0)) (ι (1, 0)) = ι (0, 1) ≠ 0`, proving sharpness of `[Invertible (2 : R)]` when `B (ι x) (ι x) = 0` is omitted.
2. **Complete Schouten–Rinehart and Huebschmann rigidity**: `LieRinehartStructure.huebschmann_transposedGerstenhaber_iff`, `LieRinehartStructure.isTransposedGerstenhaber_exterior_iff_eq_trivial`, and `LieRinehartAlgebra.isTransposedGerstenhaber_schoutenRinehartBracket_iff` prove that `schoutenRinehartBracket R A L` is transposed Gerstenhaber if and only if both the anchor and the Lie bracket vanish identically, and when `2` is invertible in `R`, the only transposed Gerstenhaber bracket on `ExteriorAlgebra A L` corresponds under Huebschmann's bijection to `LieRinehartStructure.trivial R A L`.
3. **Low-degree and exterior-annihilator obstructions**: `LieRinehartAlgebra.anchor_eq_zero_of_isTransposedGerstenhaber`, `LieRinehartAlgebra.exterior_obstruction_of_isTransposedGerstenhaber` (proved purely inside degree `1` without evaluating at `1`), `LieRinehartAlgebra.lie_mul_ι_eq_zero_of_isTransposedGerstenhaber`, `LieRinehartAlgebra.lie_eq_zero_of_mem_exteriorAnnihilator`, `LieRinehartAlgebra.exterior_obstruction_vanishes_of_commutator_le_exteriorAnnihilator`, and the field case `LieRinehartAlgebra.lie_eq_zero_of_isTransposedGerstenhaber_field` and `LieRinehartAlgebra.isTransposedGerstenhaber_schoutenRinehartBracket_field_iff`.
4. **Gauge Lie–Rinehart rigidity**: `AtiyahDerivation.ofEndA_surjective_of_forall_symbol_eq_zero`, `AtiyahDerivation.isTransposedGerstenhaber_atiyah_iff`, non-rigidity on free modules `AtiyahDerivation.not_isTransposedGerstenhaber_atiyah_fin` for `2 ≤ n` and `[Nontrivial A]`, and `[Nontrivial R]` witness `AtiyahDerivation.schoutenRinehartBracket_atiyah_fin_two_ne_zero`.

**Main declarations**

- `LieRinehartStructure.ofGerstenhaber`, `LieRinehartStructure.ofGerstenhaber_anchor`, `LieRinehartStructure.ofGerstenhaber_bracket`, `LieRinehartStructure.ofGerstenhaber_schoutenRinehartBracket`, `LieRinehartStructure.huebschmannEquivAlternating`, `LieRinehartStructure.huebschmannEquiv`, `LieRinehartStructure.exists_isGerstenhaberAlgebra_zmod_two_not_alternating`.
- `LieRinehartStructure.huebschmann_transposedGerstenhaber_iff`, `LieRinehartStructure.isTransposedGerstenhaber_exterior_iff_eq_trivial`, `LieRinehartAlgebra.isTransposedGerstenhaber_schoutenRinehartBracket_iff`.
- `LieRinehartAlgebra.anchor_eq_zero_of_isTransposedGerstenhaber`, `LieRinehartAlgebra.exterior_obstruction_of_isTransposedGerstenhaber`, `LieRinehartAlgebra.lie_mul_ι_eq_zero_of_isTransposedGerstenhaber`, `LieRinehartAlgebra.lie_eq_zero_of_mem_exteriorAnnihilator`, `LieRinehartAlgebra.exterior_obstruction_vanishes_of_commutator_le_exteriorAnnihilator`, `LieRinehartAlgebra.lie_eq_zero_of_isTransposedGerstenhaber_field`, `LieRinehartAlgebra.isTransposedGerstenhaber_schoutenRinehartBracket_field_iff`.
- `AtiyahDerivation.ofEndA_surjective_of_forall_symbol_eq_zero`, `AtiyahDerivation.isTransposedGerstenhaber_atiyah_iff`, `AtiyahDerivation.not_isTransposedGerstenhaber_atiyah_fin`, `AtiyahDerivation.schoutenRinehartBracket_atiyah_fin_two_ne_zero`.

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Transposed Poisson Structures on Lie Algebras and Hom-Lie Structures

`PaperLib.Algebra.TransposedPoisson.LieStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/LieStructure.lean) · 93 public theorems · 16 definitions · 1,225 lines

This module develops transposed Poisson structures viewed as commutative associative multiplications compatible with a fixed Lie algebra `(L, ⁅·, ·⁆)` over a commutative ring `R`, their equivalence with `LinearMap.IsTransposedPoissonBracket`, the $\frac{1}{2}$-derivation rigidity criterion, Filippov's theorem connecting $\delta$-derivations to Hom-Lie structures, and concrete witnesses on `TauCeti.heisenberg ℚ`, `LieAlgebra.SpecialLinear.sl (Fin 2) ℚ`, and `ℚ`:

1. **Transposed Poisson structures on a fixed Lie algebra**: `LieAlgebra.IsTransposedPoissonMul`, `LieAlgebra.IsTransposedPoissonAlgebra`, the carrier bridge (`LieAlgebra.TransposedCarrier`, `LieAlgebra.nonUnitalCommRingOfMul`, `LieAlgebra.lieBracketLinearMap`, `LieAlgebra.isTransposedPoissonMul_iff_isTransposedPoissonBracket`), and `LieAlgebra.TransposedPoissonEquiv`.
2. **$\frac{1}{2}$-derivation bridge and rigidity**: `LieAlgebra.IsTransposedPoissonMul.isDeltaDerivation_mulLeft`, `LieAlgebra.IsTransposedPoissonMul.eq_zero_of_forall_isDeltaDerivation_eq_smul_id`, and the non-abelian corollary `LieAlgebra.IsTransposedPoissonMul.eq_zero_of_nonabelian_of_forall_isDeltaDerivation_eq_smul_id`.
3. **Hom-Lie structures and Filippov's theorem**: `LieAlgebra.IsHomLieStructure`, `LieAlgebra.IsNontrivialHomLieStructure`, the characteristic-free quadratic identity `LieAlgebra.IsDeltaDerivation.smul_homLie_jacobi_eq_zero`, and Filippov's theorem `LieAlgebra.IsDeltaDerivation.isHomLieStructure`.
4. **Nontrivial concrete witnesses and dimension sharpness**: positive and negative witnesses on `TauCeti.heisenberg ℚ` and `LieAlgebra.SpecialLinear.sl (Fin 2) ℚ`, together with a `1`-dimensional sharpness witness on `ℚ` showing `Module.rank K L ≠ 1` cannot be omitted when `⁅·, ·⁆ = 0`.

**Main declarations**

- `LieAlgebra.IsTransposedPoissonMul`, `LieAlgebra.IsTransposedPoissonAlgebra`, `LieAlgebra.TransposedCarrier`, `LieAlgebra.nonUnitalCommRingOfMul`, `LieAlgebra.lieBracketLinearMap`, `LieAlgebra.isTransposedPoissonMul_iff_isTransposedPoissonBracket`, `LieAlgebra.TransposedPoissonEquiv`.
- `LieAlgebra.IsTransposedPoissonMul.isDeltaDerivation_mulLeft`, `LieAlgebra.IsTransposedPoissonMul.eq_zero_of_forall_isDeltaDerivation_eq_smul_id`, `LieAlgebra.IsTransposedPoissonMul.eq_zero_of_nonabelian_of_forall_isDeltaDerivation_eq_smul_id`.
- `LieAlgebra.IsHomLieStructure`, `LieAlgebra.IsNontrivialHomLieStructure`, `LieAlgebra.IsDeltaDerivation.smul_homLie_jacobi_eq_zero`, `LieAlgebra.IsDeltaDerivation.isHomLieStructure`, `LieAlgebra.IsDeltaDerivation.isNontrivialHomLieStructure`, `LieAlgebra.IsTransposedPoissonMul.isHomLieStructure_mulLeft`.
- `LieAlgebra.heisenbergWitnessMul`, `LieAlgebra.isTransposedPoissonAlgebra_heisenbergWitnessMul`, `LieAlgebra.isNontrivialHomLieStructure_heisenbergWitnessMul_left`, `LieAlgebra.heisenbergNonTPMul`, `LieAlgebra.not_isTransposedPoissonMul_heisenbergNonTPMul`, `LieAlgebra.eq_zero_of_isTransposedPoissonMul_slFinTwo`, `LieAlgebra.not_isTransposedPoissonAlgebra_slFinTwo`, `LieAlgebra.isNontrivialHomLieStructure_slFinTwoNegOneDeriv`, `LieAlgebra.slFinTwoProjE01`, `LieAlgebra.not_isHomLieStructure_slFinTwoProjE01`, `LieAlgebra.sharpness_one_dim_rat`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*; [Yuan & Hua 2021](https://doi.org/10.1080/03081087.2021.2003287), *1/2-(Bi)derivations and Transposed Poisson Algebra Structures on Lie Algebras*


### Mutational and Poisson-Type Transposed Poisson Structures on a Fixed Lie Algebra

`PaperLib.Algebra.TransposedPoisson.Mutational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/Mutational.lean) · 60 public theorems · 14 definitions · 810 lines

Reusable theory of Poisson-type and mutational transposed Poisson structures built on `LieAlgebra.IsTransposedPoissonMul`, `LieAlgebra.TransposedCarrier`, `LieAlgebra.TransposedPoissonEquiv`, `LieAlgebra.IsTransposedPoissonMul.isDeltaDerivation_mulLeft`, and `LieAlgebra.IsTransposedPoissonMul.eq_zero_of_forall_isDeltaDerivation_eq_smul_id` from `PaperLib.Algebra.TransposedPoisson.LieStructure`:

1. **$\delta$-derivation invariance and $\frac{1}{2}$-derivation equivalence**: every $\delta$-derivation preserves `derivedSeries R L 1` and, when `IsUnit δ`, preserves `LieAlgebra.center R L`; when `2` is invertible, `IsTransposedPoissonMul μ` is equivalent to commutativity, associativity, and every `μ z` being a $\frac{1}{2}$-derivation.
2. **Central-valued maps and structures of Poisson type**: `LieAlgebra.IsCentralValuedMap`, `LieAlgebra.IsPoissonTypeMul` (with ordinary Poisson Leibniz identity), and the complement construction `LieAlgebra.poissonTypeOfCompl`.
3. **Derived-center ideal, mutational structures, orthogonal sums, and pushforward**: `LieAlgebra.derivedCenterIdeal R L` (bridged to `LieAlgebra.center R (derivedSeries R L 1)`), inner $\delta$-derivations `ad R L c`, `LieAlgebra.mutationalMul c`, `LieAlgebra.IsOrthogonalMul`, mutational--Poisson-type orthogonal sums, and `LieEquiv.pushforwardMul`.
4. **Concrete nontrivial witnesses**: a ring-polymorphic Poisson-type structure on `TauCeti.heisenberg R` (identifying `heisenbergPoissonTypeMul ℚ = heisenbergWitnessMul`), and a nonzero mutational structure plus its nontrivial orthogonal sum with a Poisson-type structure on `TauCeti.upperTriangular R (Fin 2)`.

**Main declarations**

- `LieAlgebra.IsDeltaDerivation.map_mem_derivedSeries_one`, `LieAlgebra.IsDeltaDerivation.map_mem_center`, `LieAlgebra.IsDeltaDerivation.map_mem_center_of_invOf_two`, `LieAlgebra.isTransposedPoissonMul_iff_isDeltaDerivation`, `LieAlgebra.IsDeltaDerivation.map_mem_center_of_inv_two`, `LieAlgebra.isTransposedPoissonMul_iff_isDeltaDerivation_inv_two`.
- `LieAlgebra.IsCentralValuedMap`, `LieAlgebra.IsCentralValuedMap.isDeltaDerivation`, `LieAlgebra.IsPoissonTypeMul`, `LieAlgebra.IsPoissonTypeMul.poissonLeibniz`, `LieAlgebra.poissonTypeOfCompl`, `LieAlgebra.isTransposedPoissonMul_poissonTypeOfCompl_iff`, `LieAlgebra.isPoissonTypeMul_poissonTypeOfCompl_of_center_le_derivedSeries`.
- `LieAlgebra.derivedCenterIdeal`, `LieAlgebra.mem_derivedCenterIdeal_iff`, `LieAlgebra.mem_derivedCenterIdeal_iff_mem_center_derivedSeries`, `LieAlgebra.IsDeltaDerivation.ad_of_mem_derivedCenterIdeal`, `LieAlgebra.mutationalMul`, `LieAlgebra.isTransposedPoissonMul_mutationalMul`.
- `LieAlgebra.IsOrthogonalMul`, `LieAlgebra.IsTransposedPoissonMul.add_of_isOrthogonalMul`, `LieAlgebra.isOrthogonalMul_mutationalMul_of_isPoissonTypeMul`, `LieAlgebra.IsTransposedPoissonMul.add_mutationalMul_of_isPoissonTypeMul`.
- `LieEquiv.pushforwardMul`, `LieEquiv.transposedPoissonEquivPushforward`, `LieAlgebra.IsTransposedPoissonMul.pushforward`, `LieEquiv.pushforwardMul_mutationalMul`.
- `LieAlgebra.heisenbergPoissonTypeMul`, `LieAlgebra.heisenbergPoissonTypeMul_rat_eq`, `LieAlgebra.upperTriangularFin2MutationalMul`, `LieAlgebra.upperTriangularFin2PoissonTypeMul`, `LieAlgebra.isTransposedPoissonMul_upperTriangularFin2_sum`, `LieAlgebra.upperTriangularFin2_sum_ne_summands`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Yuan & Hua 2021](https://doi.org/10.1080/03081087.2021.2003287), *1/2-(Bi)derivations and Transposed Poisson Algebra Structures on Lie Algebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Transposed Poisson $n$-Lie Algebras, Wronskian Lifts, and the BBGW Conjecture

`PaperLib.Algebra.TransposedPoisson.NLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/NLie.lean) · 20 public theorems · 3 definitions · 525 lines

Coordinate-free foundations for transposed Poisson $n$-Lie algebras ($n = m + 2 \ge 2$) over a commutative ring `R`, without assuming a multiplicative identity on `L`:

1. **Predicates (`AlternatingMap.IsTransposedPoissonNLie`)**: Filippov `(m + 2)`-Lie brackets satisfying the transposed Leibniz rule `(m + 2) • (h * μ x) = ∑ i, μ (update x i (h * x i))`.
2. **Low-arity bridges**: equivalences with `LinearMap.IsTransposedPoissonBracket` at arity `2` (`Fin 2`) and `AlternatingMap.IsTransposedPoisson3Lie` at arity `3` (`Fin 3`), together with a concrete binary family induced by `Derivation.transposedBracket`.
3. **Wronskian lifts (`AlternatingMap.wronskianLift`)**: the `(m + 3)`-ary alternating bracket `wronskianLift μ D x = ∑ i, (-1)^i • (D (x i) * μ (i.removeNth x))`, together with preservation of commuting derivations (`AlternatingMap.IsNLieDerivation.wronskianLift_of_comm`).
4. **Canonical conjecture (`AlternatingMap.TransposedPoissonNLieConjecture`)**: the open Bai--Bai--Guo--Wu conjecture predicting that `μ.wronskianLift D` is a transposed Poisson `(m + 3)`-Lie bracket over characteristic-zero fields whenever `D` is a common derivation of `(L, *)` and `(L, μ)`.

**Main declarations**

- `AlternatingMap.IsTransposedPoissonNLie`, `AlternatingMap.IsTransposedPoissonNLie.isNLieBracket`, `AlternatingMap.IsTransposedPoissonNLie.transposedLeibniz`, `AlternatingMap.IsTransposedPoissonNLie.smul_transposedLeibniz`
- `AlternatingMap.isTransposedPoissonNLie_iff_isTransposedPoissonBracket`, `AlternatingMap.isTransposedPoissonNLie_iff_isTransposedPoisson3Lie`, `AlternatingMap.isTransposedPoissonNLie_ofSkewBilinear_transposedBracket`
- `AlternatingMap.wronskianLift`, `AlternatingMap.wronskianLift_cons`, `AlternatingMap.IsNLieDerivation.wronskianLift_of_comm`
- `AlternatingMap.TransposedPoissonNLieConjecture`, `AlternatingMap.transposedPoissonNLieConjecture_iff`, `AlternatingMap.TransposedPoissonNLieConjecture.apply`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Novikov Algebras, Novikov--Poisson Algebras, and Transposed Poisson Twists

`PaperLib.Algebra.TransposedPoisson.NovikovPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/NovikovPoisson.lean) · 24 public theorems · 4 definitions · 284 lines

Coordinate-free theory of left Novikov algebras and Novikov--Poisson algebras over a commutative ring `R`, following X. Xu (1997) and Bai--Bai--Guo--Wu. A left Novikov multiplication `mul : A →ₗ[R] A →ₗ[R] A` is left-symmetric and right-commutative (`(x · y) · z = (x · z) · y`); together with a commutative associative product `*` on `A`, it forms a Novikov--Poisson algebra when `x * (y · z) = (x * y) · z` and `x · (y * z) = (x · y) * z + y * (x · z)`.

**Main declarations**

- `LinearMap.IsLeftNovikov`, `LinearMap.isLeftNovikov_def`, `LinearMap.isLeftNovikov_iff`, `LinearMap.IsLeftNovikov.isLieAdmissible`
- `LinearMap.IsNovikovPoisson`, `LinearMap.isNovikovPoisson_def`, `LinearMap.isNovikovPoisson_iff`, `LinearMap.IsNovikovPoisson.isTransposedPoissonBracket_commBracket`
- `Derivation.novikovMul`, `Derivation.isLeftNovikov_novikovMul`, `Derivation.isNovikovPoisson_novikovMul`
- `LinearMap.twistMul`, `LinearMap.IsNovikovPoisson.twistMul_isNovikovPoisson`, `LinearMap.IsNovikovPoisson.isTransposedPoissonBracket_twist`
- `Polynomial.isNovikovPoisson_novikovMul_derivative'`

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Xu 1997](https://doi.org/10.1006/jabr.1996.6911), *Novikov–Poisson Algebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*; [Zakharov 2014](https://doi.org/10.1080/00927872.2012.758269), *Novikov–Poisson Algebras and Superalgebras of Jordan Brackets*


### Bundled Lie–Rinehart Structures and the Schouten–Rinehart Gerstenhaber Bracket

`PaperLib.Algebra.TransposedPoisson.SchoutenRinehart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/SchoutenRinehart.lean) · 24 public theorems · 13 definitions · 1,185 lines

This module constructs the Schouten–Rinehart Gerstenhaber calculus on exterior algebras `ExteriorAlgebra A L` over an arbitrary commutative ring `R` and commutative unital `R`-algebra `A`, unconditionally in all characteristics:

1. **Bundled Lie–Rinehart structures**: `LieRinehartStructure R A L`, equipped with extensionality, skew-symmetry, left-slot Leibniz rule, the trivial structure `LieRinehartStructure.trivial`, and the canonical constructor `LieRinehartStructure.ofLieRinehartAlgebra` from `[LieRinehartAlgebra R A L]`.
2. **Schouten–Rinehart bracket via the graded operator jet algebra**: `LieRinehartStructure.schoutenRinehartBracket` constructed unconditionally over any commutative rings `R` and `A` via a 2-component graded derivation jet algebra (`SRJet`), together with generator evaluation `@[simp, grind =]` lemmas, alternating degree-`1` self-bracket vanishing `schoutenRinehartBracket_ι_self`, and `isGerstenhaberAlgebra_schoutenRinehartBracket`.
3. **Typeclass Schouten–Rinehart API, generator uniqueness, and `[Nontrivial R]` witnesses**: `LieRinehartAlgebra.schoutenRinehartBracket`, Gerstenhaber instance theorem `LieRinehartAlgebra.isGerstenhaberAlgebra_schoutenRinehartBracket`, generator extensionality `LieRinehartAlgebra.gerstenhaber_exterior_ext`, uniqueness `LieRinehartAlgebra.eq_schoutenRinehartBracket`, trivial-case vanishing `LieRinehartAlgebra.schoutenRinehartBracket_trivial_eq_zero`, and `[Nontrivial R]` separation witnesses on `Polynomial R`.

**Main declarations**

- `LieRinehartStructure`, `LieRinehartStructure.trivial`, `LieRinehartStructure.ofLieRinehartAlgebra`, `LieRinehartStructure.bracket_skew`, `LieRinehartStructure.bracket_smul_left`.
- `LieRinehartStructure.schoutenRinehartBracket`, `LieRinehartStructure.schoutenRinehartBracket_algebraMap_algebraMap`, `LieRinehartStructure.schoutenRinehartBracket_ι_algebraMap`, `LieRinehartStructure.schoutenRinehartBracket_algebraMap_ι`, `LieRinehartStructure.schoutenRinehartBracket_ι_ι`, `LieRinehartStructure.schoutenRinehartBracket_ι_self`, `LieRinehartStructure.isGerstenhaberAlgebra_schoutenRinehartBracket`, `LieRinehartStructure.schoutenRinehartBracket_trivial`.
- `LieRinehartAlgebra.schoutenRinehartBracket`, `LieRinehartAlgebra.schoutenRinehartBracket_def`, `LieRinehartAlgebra.schoutenRinehartBracket_ι_self`, `LieRinehartAlgebra.isGerstenhaberAlgebra_schoutenRinehartBracket`, `LieRinehartAlgebra.gerstenhaber_exterior_ext`, `LieRinehartAlgebra.eq_schoutenRinehartBracket`, `LieRinehartAlgebra.schoutenRinehartBracket_trivial_eq_zero`, `LieRinehartAlgebra.schoutenRinehartBracket_polynomialDerivativeAction_ne_zero`.

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*


### Transposed Poisson $3$-Lie Algebras, $\frac{1}{3}$-Derivations, and Structure Constants

`PaperLib.Algebra.TransposedPoisson.ThreeLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TransposedPoisson/ThreeLie.lean) · 65 public theorems · 24 definitions · 1,413 lines

Coordinate-free and basis-level foundations for $3$-Lie algebras (Filippov), $\delta$- and $\frac{1}{3}$-derivations of ternary algebras, transposed Poisson $3$-Lie algebras (Bai--Bai--Guo--Wu), homomorphisms and equivalences of $3$-Lie and transposed Poisson $3$-Lie algebras, structure-constant characterizations of $\frac{1}{3}$-derivations and automorphisms on arbitrary $n$-dimensional $3$-Lie algebras, and the canonical unique nontrivial $3$-dimensional $3$-Lie algebra `AlternatingMap.modelBracketA3` over any field.

**Main declarations**

- `AlternatingMap.IsThreeLieBracket`, `AlternatingMap.isThreeLieBracket_def`, `AlternatingMap.isThreeLieBracket_iff`, `AlternatingMap.isThreeLieBracket_zero`
- `AlternatingMap.IsTransposedPoisson3Lie`, `AlternatingMap.isTransposedPoisson3Lie_def`, `AlternatingMap.isTransposedPoisson3Lie_iff`, `AlternatingMap.isTransposedPoisson3Lie_iff_smul_three`
- `MultilinearMap.IsTernaryDeltaDerivation`, `AlternatingMap.IsDeltaDerivation`, `AlternatingMap.IsOneThirdDerivation`, `AlternatingMap.isOneThirdDerivation_iff_invOf_three`, `AlternatingMap.isTransposedPoisson3Lie_iff_forall_isOneThirdDerivation`
- `AlternatingMap.ThreeLieHom`, `AlternatingMap.ThreeLieEquiv`, `AlternatingMap.ThreeLieAut`, `AlternatingMap.TransposedPoisson3LieHom`, `AlternatingMap.TransposedPoisson3LieEquiv`, `AlternatingMap.TransposedPoisson3LieAut`
- `AlternatingMap.structureConstants`, `AlternatingMap.isOneThirdDerivation_iff_structureConstants`, `AlternatingMap.isThreeLieHom_iff_structureConstants`, `AlternatingMap.isThreeLieAut_iff_structureConstants`
- `AlternatingMap.modelBracketA3`, `AlternatingMap.isThreeLieBracket_modelBracketA3`, `AlternatingMap.modelBracketA3_ne_zero`, `AlternatingMap.exists_threeLieEquiv_modelBracketA3`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


