# Non Unital Poisson

Area `PaperLib.Algebra.NonUnitalPoisson` of DeepMind's PaperLib: 2 modules, 110 public theorems, 19 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 89 | Non-Unital Poisson Algebras, Ideals, Quotients, and the Dedekind Criterion |
| `Structure` | 21 | Associative Powers, Finite-Dimensional Unit Existence, Lie Rigidity, and Outcalt Bridge |

### Non-Unital Poisson Algebras, Ideals, Quotients, and the Dedekind Criterion

`PaperLib.Algebra.NonUnitalPoisson.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonUnitalPoisson/Basic.lean) · 89 public theorems · 18 definitions · 1,103 lines

Foundational theory of non-unital algebraic Poisson algebras over an arbitrary commutative ring `R`, where the commutative associative multiplication is not assumed to carry an identity element and the Lie bracket `B : P →ₗ[R] P →ₗ[R] P` is explicitly alternating (`B x x = 0`), ensuring soundness in characteristic `2`.

**Main declarations**

- `NonAssocAlgebra.IsNilpotentElem`: associative-style nilpotency predicate via positive `NonAssocAlgebra.principalPow`.
- `LinearMap.IsNonUnitalPoissonBracket`, `LinearMap.isNonUnitalPoissonBracket_iff_isPoissonBracket`, `LinearMap.IsNonUnitalPoissonBracket.mem_lieCenter_of_isIdempotent`: non-unital Poisson brackets, unital compatibility, and arbitrary-characteristic Lie-centrality of idempotents.
- `LinearMap.lieCenter`, `LinearMap.derivedSubmodule`, `LinearMap.IsMixedPoisson`: Lie center, derived submodule `[P, P]`, and mixed Poisson condition (`P^2 ≠ ⊥ ∧ [P, P] ≠ ⊥`).
- `LinearMap.IsNonUnitalPoissonSubalgebra`, `LinearMap.restrictNonUnitalSubalgebra`, `LinearMap.IsNonUnitalPoissonIdeal`, `LinearMap.IsNonUnitalPoissonIdeal.toTwoSidedIdeal`: Poisson subalgebras, restricted brackets, and Poisson ideals.
- `LinearMap.IsNonUnitalPoissonBracket.isNonUnitalPoissonIdeal_squareSubmodule`, `LinearMap.IsNonUnitalPoissonBracket.isNonUnitalPoissonIdeal_annihilator`: Poisson ideal properties of `P^2` and `Ann(P(+,\cdot))`.
- `LinearMap.poissonAdjoin`, `LinearMap.IsNonUnitalPoissonBracket.poissonAdjoin_singleton_eq_adjoin`, `LinearMap.IsNonUnitalPoissonBracket.poissonAdjoin_singleton_eq_span_principalPow`, `LinearMap.IsNonUnitalPoissonBracket.apply_eq_zero_of_mem_poissonAdjoin_singleton`: generated Poisson subalgebras and structure of one-generated Poisson subalgebras.
- `LinearMap.IsDedekindPoisson`, `LinearMap.isDedekindPoisson_iff_forall_poissonAdjoin_singleton`: Dedekind Poisson algebras and the cyclic Dedekind criterion.
- `LinearMap.IsNonUnitalPoissonAlgHom`, `LinearMap.IsNonUnitalPoissonBracket.quotient`, `LinearMap.IsDedekindPoisson.quotient`: Poisson homomorphisms, quotient Poisson algebras modulo Poisson ideals, and quotient/surjective permanence of the Dedekind property.
- Separation witnesses over `[Nontrivial R]` on `R`, `R × R`, and `SymmetricAlgebra R (TauCeti.heisenberg R)`.

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Farkas 1998](https://doi.org/10.1080/00927879808826136), *Poisson polynomial identities*


### Associative Powers, Finite-Dimensional Unit Existence, Lie Rigidity, and Outcalt Bridge

`PaperLib.Algebra.NonUnitalPoisson.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/NonUnitalPoisson/Structure.lean) · 21 public theorems · 1 definitions · 639 lines

Reusable structural results for non-unital commutative associative algebras and non-unital Poisson algebras over arbitrary commutative rings and fields:

1. **Associative lower powers and unit existence (`NonAssocAlgebra`)**: `mulSubmodule_lowerPower`, `lowerPower_succ_eq_mulSubmodule_top`, `rightPower_eq_lowerPower`, `principalPow_add`, `principalPow_mem_lowerPower`, and existence of a multiplicative identity element in any finitely generated free (in particular, finite-dimensional over a field) commutative associative algebra satisfying `A^2 = A` (`exists_mul_identity_of_squareSubmodule_eq_top_of_basis`, `exists_mul_identity_of_squareSubmodule_eq_top`), proved via `Unitization` and `Matrix.adjugate`.
2. **Lie ideal rigidity and derived inclusion (`LinearMap`)**: `IsNonUnitalPoissonBracket.isLieBracket`, `IsLieBracket.eq_zero_of_forall_span_singleton_ideal` (over an arbitrary field, a Lie algebra whose `1`-dimensional subspaces are ideals is abelian), `IsDedekindPoisson.derivedSubmodule_le_squareSubmodule` (`[P, P] ≤ P^2`), and `IsDedekindPoisson.derivedSubmodule_eq_bot_of_squareSubmodule_eq_bot`.
3. **Outcalt `$H$-algebra` bridge (`NonAssocAlgebra.IsHAlgebra`, `LinearMap`)**: unconditional power-associativity of `(P, *)` where `x * y = x y + B x y` (`isPowerAssociative_bilinAlg_add`), and when `2` is invertible, exact correspondence of subalgebras, two-sided ideals, and the Dedekind/$H$-algebra condition (`isDedekindPoisson_iff_isHAlgebra_bilinAlg_add`).

**Main declarations**

- `NonAssocAlgebra.mulSubmodule_lowerPower`, `NonAssocAlgebra.lowerPower_succ_eq_mulSubmodule_top`, `NonAssocAlgebra.rightPower_eq_lowerPower`, `NonAssocAlgebra.principalPow_add`, `NonAssocAlgebra.principalPow_mem_lowerPower`, `NonAssocAlgebra.lowerPower_eq_of_lowerPower_succ_eq`, `NonAssocAlgebra.squareSubmodule_eq_top_of_mulSubmodule_self_eq`, `NonAssocAlgebra.exists_mul_identity_of_squareSubmodule_eq_top_of_basis`, `NonAssocAlgebra.exists_mul_identity_of_squareSubmodule_eq_top`.
- `LinearMap.IsNonUnitalPoissonBracket.isLieBracket`, `LinearMap.IsLieBracket.eq_zero_of_forall_span_singleton_ideal`, `LinearMap.IsDedekindPoisson.derivedSubmodule_le_squareSubmodule`, `LinearMap.IsDedekindPoisson.derivedSubmodule_eq_bot_of_squareSubmodule_eq_bot`.
- `NonAssocAlgebra.IsHAlgebra`, `LinearMap.IsNonUnitalPoissonBracket.rightMulPow_toBilinAlg_add`, `LinearMap.IsNonUnitalPoissonBracket.isPowerAssociative_bilinAlg_add`, `LinearMap.isNonUnitalPoissonSubalgebra_iff_bilinAlg_add_closed`, `LinearMap.isNonUnitalPoissonIdeal_iff_bilinAlg_add_ideal`, `LinearMap.isDedekindPoisson_iff_isHAlgebra_bilinAlg_add`, `LinearMap.isDedekindPoisson_iff_isHAlgebra_bilinAlg_add_of_two_ne_zero`.

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Farkas 1998](https://doi.org/10.1080/00927879808826136), *Poisson polynomial identities*; [Outcalt 1967](https://doi.org/10.2140/pjm.1967.20.481), *Power-associative algebras in which every subalgebra is an ideal*


