# Polynomial Law

Area `PaperLib.RingTheory.PolynomialLaw` of DeepMind's PaperLib: 6 modules, 271 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 26 | Algebra and Graded Monoid Structures on Algebra-Valued Polynomial Laws |
| `BaseChange` | 37 | Scalar Extension of Polynomial Laws and Faithfully Flat Injectivity |
| `Basic` | 72 | Constant Polynomial Laws, Linear Congruence, and Binary Products |
| `Decomposition` | 51 | Homogeneous Components and Direct-Sum Decomposition of Polynomial Laws |
| `Determinant` | 39 | Multiplicative Composition, Determinant Polynomial Laws, and Algebra Norms |
| `MvPolynomial` | 46 | Polynomial Laws on Finite Free Modules and Faithfulness of the Ground Map |

### Algebra and Graded Monoid Structures on Algebra-Valued Polynomial Laws

`PaperLib.RingTheory.PolynomialLaw.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialLaw/Algebra.lean) · 26 public theorems · 2 definitions · 406 lines

For an associative unital `R`-algebra `A`, pointwise multiplication on each scalar extension `S ⊗[R] A` and multiplicative identity `1 = PolynomialLaw.const R M 1` equip `M →ₚₗ[R] A` with semiring, commutative semiring, ring, commutative ring, and `R`-algebra structures, together with an `ℕ`-graded monoid structure on `PolynomialLaw.homogeneousSubmodule R M A`.

**Main declarations**

- `PolynomialLaw.instSemiring`, `PolynomialLaw.instCommSemiring`, `PolynomialLaw.instRing`, `PolynomialLaw.instCommRing`, `PolynomialLaw.instAlgebra`: pointwise ring and `R`-algebra structures on `M →ₚₗ[R] A` for an associative `R`-algebra `A`, bridged to `PolynomialLaw.power` via `PolynomialLaw.power_comp_eq_pow`.
- `PolynomialLaw.groundAlgHom`, `PolynomialLaw.compRightAlgHom`: `R`-algebra homomorphisms of ground evaluation and precomposition.
- `PolynomialLaw.IsHomogeneousOfDegree.mul`, `PolynomialLaw.IsHomogeneousOfDegree.pow`, `PolynomialLaw.instGradedMonoidHomogeneousSubmodule`: graded multiplicativity and the `ℕ`-graded monoid structure on `PolynomialLaw.homogeneousSubmodule R M A`.

**Literature-linked results**

- *theorem, exact match* — Degree-0 homogeneity of constant 1 and additivity of homogeneous degrees under pointwise multiplication and powers of polynomial laws. (3 declarations; Roby 1963)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Scalar Extension of Polynomial Laws and Faithfully Flat Injectivity

`PaperLib.RingTheory.PolynomialLaw.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialLaw/BaseChange.lean) · 37 public theorems · 5 definitions · 688 lines

Given a commutative semiring `R`, a commutative `R`-algebra `A`, and `R`-modules `M` and `N`, any polynomial law `f : M →ₚₗ[R] N` extends canonically to an `A`-polynomial law `f.baseChange A : (A ⊗[R] M) →ₚₗ[A] (A ⊗[R] N)` by restricting `f` along `R → A → S` for every commutative `A`-algebra `S` and conjugating by the tensor-product cancellation isomorphisms `S ⊗[A] (A ⊗[R] M) ≃ₗ[S] S ⊗[R] M` and `S ⊗[A] (A ⊗[R] N) ≃ₗ[S] S ⊗[R] N`.

**Main declarations**

- `PolynomialLaw.homogeneousComponent_zero_eq_const`, `PolynomialLaw.homogeneousComponent_const`: bridge identifying `f.homogeneousComponent 0` with `PolynomialLaw.const R M (f.ground 0)`.
- `PolynomialLaw.instSMulOfAlgebra`, `PolynomialLaw.instModuleOfAlgebra`, `PolynomialLaw.instIsScalarTowerOfAlgebra`, `PolynomialLaw.instAlgebraOfAlgebra`: scalar-tower `R`-module and `R`-algebra structures on `A`-polynomial laws along `R → A`.
- `PolynomialLaw.baseChange`, `PolynomialLaw.baseChange_toFun`, `PolynomialLaw.baseChangeLinearMap`: universe-polymorphic scalar extension of polynomial laws along `R → A` and its `R`-linearity.
- `PolynomialLaw.ground_baseChange`, `PolynomialLaw.baseChange_id`, `PolynomialLaw.baseChange_comp`, `PolynomialLaw.baseChange_const`, `LinearMap.toPolynomialLaw_baseChange`: ground map and functoriality identities for `PolynomialLaw.baseChange`.
- `PolynomialLaw.IsHomogeneousOfDegree.baseChange`, `PolynomialLaw.homogeneousComponent_baseChange`, `PolynomialLaw.HasDegreeLe.baseChange`: compatibility with homogeneity, homogeneous components, and degree bounds.
- `PolynomialLaw.baseChange_one`, `PolynomialLaw.baseChange_mul`, `PolynomialLaw.baseChangeAlgHom`, `PolynomialLaw.IsMultiplicative.baseChange`: `R`-algebra homomorphism on algebra-valued laws and preservation of multiplicative polynomial laws.
- `PolynomialLaw.coeff_baseChange_one_tmul`, `PolynomialLaw.baseChange_injective_of_tmul_one_injective`, `PolynomialLaw.baseChange_injective_of_faithfullyFlat`: base change of generic coefficients and injectivity criteria (including faithfully flat descent of equality, homogeneity, and degree bounds).
- `PolynomialLaw.baseChange_rat_int_injective`, `PolynomialLaw.baseChange_polynomial_int_injective`, `PolynomialLaw.not_injective_baseChange_quotient_two_int`: domain-authentic positive and negative injectivity witnesses over `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Multiplicativity preservation and faithfully flat injectivity/reflection of homogeneity and degree bounds for base-changed polynomial laws. (4 declarations; Roby 1963; Ferrand 1998)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; [Ferrand 1998](https://doi.org/10.24033/bsmf.2319), *Un foncteur norme*


### Constant Polynomial Laws, Linear Congruence, and Binary Products

`PaperLib.RingTheory.PolynomialLaw.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialLaw/Basic.lean) · 72 public theorems · 9 definitions · 828 lines

This file develops foundational functorial, universal, and homogeneous degree-zero constructions for polynomial laws `M →ₚₗ[R] N` over a commutative semiring `R`, bridging `Mathlib.RingTheory.PolynomialLaw.Basic` with `TauCeti.RingTheory.PolynomialLaw.{Basic,Homogeneous}`.

**Main declarations**

- `PolynomialLaw.ground_comp`, `PolynomialLaw.compRightLinearMap`, `LinearEquiv.congrPolynomialLaw`: functoriality of `PolynomialLaw.ground`, right-composition linear maps, and linear equivalences of polynomial-law modules induced by module isomorphisms.
- `PolynomialLaw.const`, `PolynomialLaw.constLinearMap`: constant polynomial laws `M →ₚₗ[R] N` and their `R`-linear embedding.
- `PolynomialLaw.IsHomogeneousOfDegree.eq_zero_of_ne`: polynomial laws simultaneously homogeneous of two distinct degrees vanish, over any commutative semiring.
- `PolynomialLaw.IsHomogeneousOfDegree.eq_const_ground_zero`, `PolynomialLaw.isHomogeneousOfDegree_zero_iff`, `PolynomialLaw.homogeneousSubmoduleZeroEquiv`: classification of degree-zero homogeneous polynomial laws as constant laws.
- `PolynomialLaw.prod`, `PolynomialLaw.prodRightEquiv`, `PolynomialLaw.prodMap`, `PolynomialLaw.homogeneousSubmoduleProdEquiv`: binary products of polynomial laws and compatibility with homogeneity.

**Literature-linked results**

- *theorem, exact match* — Universal pairing identity and componentwise homogeneity of product polynomial laws. (3 declarations; Roby 1963)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Homogeneous Components and Direct-Sum Decomposition of Polynomial Laws

`PaperLib.RingTheory.PolynomialLaw.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialLaw/Decomposition.lean) · 51 public theorems · 7 definitions · 823 lines

For a polynomial law `f : M →ₚₗ[R] N` between modules over a commutative semiring `R` and a natural number `d : ℕ`, Roby's degree-`d` homogeneous component `f.homogeneousComponent d` sends `x : S ⊗[R] M` to the coefficient of `X ^ d` in `f_{S[X]}(X • ι_S(x))`, where `ι_S : S →ₐ[R] S[X]` is the scalar inclusion.

**Main declarations**

- `PolynomialLaw.homogeneousComponent`: the degree-`d` homogeneous component of `f : M →ₚₗ[R] N`.
- `PolynomialLaw.homogeneousComponentLinearMap`, `PolynomialLaw.homogeneousProj`: bundled `R`-linear endomorphism and projection onto `PolynomialLaw.homogeneousSubmodule R M N d`.
- `PolynomialLaw.coeff_homogeneousComponent`: `coeff R N m (f.homogeneousComponent d) k` equals `coeff R N m f k` when `∑ j, k j = d` and `0` otherwise.
- `PolynomialLaw.isHomogeneousOfDegree_homogeneousComponent`, `PolynomialLaw.isHomogeneousOfDegree_iff_homogeneousComponent_eq`, `PolynomialLaw.homogeneousComponent_homogeneousComponent`: homogeneity, fixed-point characterization, and orthogonal idempotence of homogeneous component projections.
- `PolynomialLaw.iSupIndep_homogeneousSubmodule`: supremum independence of the homogeneous submodules across all degrees.
- `PolynomialLaw.finite_support_homogeneousComponent_toFun`, `PolynomialLaw.finsum_homogeneousComponent_toFun`, `PolynomialLaw.ext_homogeneousComponent`: pointwise local finiteness, pointwise `∑ᶠ` reconstruction, and componentwise extensionality.
- `PolynomialLaw.HasDegreeLe`, `PolynomialLaw.degreeLeSubmodule`, `PolynomialLaw.HasDegreeLe.comp`: polynomial laws of degree at most `n`, their `R`-submodule, and degree-bound multiplication under composition.
- `PolynomialLaw.finite_support_homogeneousComponent`, `PolynomialLaw.exists_hasDegreeLe`, `PolynomialLaw.isInternal_homogeneousSubmodule`, `PolynomialLaw.homogeneousDirectSumEquiv`: global degree boundedness and Roby's internal/external direct-sum decomposition when `[Module.Finite R M]`.
- `PolynomialLaw.infiniteDegreeLaw`, `PolynomialLaw.infinite_support_homogeneousComponent_infiniteDegreeLaw`, `PolynomialLaw.not_exists_hasDegreeLe_infiniteDegreeLaw`: sharpness witness on `ℕ →₀ R` over any `[Nontrivial R]`.

**Literature-linked results**

- *theorem, exact match* — Roby's direct-sum decomposition of finite-degree polynomial laws into homogeneous components and existence of an infinite-degree law on a free module of infinite rank. (3 declarations; Roby 1963)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Multiplicative Composition, Determinant Polynomial Laws, and Algebra Norms

`PaperLib.RingTheory.PolynomialLaw.Determinant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialLaw/Determinant.lean) · 39 public theorems · 5 definitions · 633 lines

This file develops the Yoneda postcomposition characterization of multiplicative polynomial laws between associative unital `R`-algebras and constructs the canonical polynomial laws of matrix determinants, endomorphism determinants on finite free modules, and algebra norms on finite free algebras over a commutative ring `R`.

**Main declarations**

- `PolynomialLaw.IsMultiplicative.comp_one`, `PolynomialLaw.IsMultiplicative.comp_mul`, `PolynomialLaw.IsMultiplicative.comp_pow`, `PolynomialLaw.IsMultiplicative.compMonoidHom`, `PolynomialLaw.IsMultiplicative.groundMonoidHom`: multiplicative polynomial laws act as monoid homomorphisms under postcomposition on `M →ₚₗ[R] A` and on ground maps `A →* B`.
- `PolynomialLaw.isMultiplicative_iff_prod_comp_mul`, `PolynomialLaw.isMultiplicative_iff_prod_compMonoidHom`, `PolynomialLaw.isMultiplicative_iff_forall_comp_mul`, `PolynomialLaw.isMultiplicative_iff_forall_compMonoidHom`, `PolynomialLaw.isMultiplicative_tfae`: Yoneda three-way characterization of `PolynomialLaw.IsMultiplicative` via postcomposition on `M →ₚₗ[R] A` for all `R`-modules `M` or on the universal test module `A × A`.
- `Matrix.detPolynomialLaw`, `Matrix.ground_detPolynomialLaw`, `Matrix.isHomogeneousOfDegree_detPolynomialLaw`, `Matrix.isMultiplicative_detPolynomialLaw`: the matrix determinant polynomial law `Matrix I I R →ₚₗ[R] R` of degree `Fintype.card I`.
- `LinearMap.detPolynomialLaw`, `LinearMap.detPolynomialLaw_eq_comp_toMatrixAlgEquiv`, `LinearMap.ground_detPolynomialLaw`, `LinearMap.isHomogeneousOfDegree_detPolynomialLaw`, `LinearMap.isMultiplicative_detPolynomialLaw`: the basis-free endomorphism determinant polynomial law `Module.End R M →ₚₗ[R] R` of degree `Module.finrank R M` on a finite free `R`-module `M`, and its basis-invariance factorization through `LinearMap.toMatrixAlgEquiv`.
- `Algebra.tensorProductEnd_baseChange_lmul`, `Algebra.normPolynomialLaw`, `Algebra.normPolynomialLaw_toFun`, `Algebra.ground_normPolynomialLaw`, `Algebra.isHomogeneousOfDegree_normPolynomialLaw`, `Algebra.isMultiplicative_normPolynomialLaw`: base-change compatibility of left multiplication under `LinearMap.tensorProductEnd` and the algebra norm polynomial law `A →ₚₗ[R] R` of degree `Module.finrank R A` on a finite free `R`-algebra `A`.
- `Matrix.not_isHomogeneousOfDegree_one_detPolynomialLaw_fin_two_int`, `Matrix.not_exists_linearMap_toPolynomialLaw_eq_detPolynomialLaw_fin_two_int`, `Matrix.not_exists_algHom_toPolynomialLaw_eq_detPolynomialLaw_fin_two_int`, `Matrix.exists_isMultiplicative_and_not_isHomogeneousOfDegree_one`: separation witness showing that `Matrix.detPolynomialLaw (Fin 2) ℤ` is multiplicative and homogeneous of degree `2`, hence not homogeneous of degree `1` and not induced by any linear or algebra homomorphism.

**Literature-linked results**

- *theorem, exact match* — Multiplicativity and rank-degree homogeneity of determinant and algebra-norm polynomial laws. (4 declarations; Roby 1963; Ferrand 1998)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; [Ferrand 1998](https://doi.org/10.24033/bsmf.2319), *Un foncteur norme*


### Polynomial Laws on Finite Free Modules and Faithfulness of the Ground Map

`PaperLib.RingTheory.PolynomialLaw.MvPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialLaw/MvPolynomial.lean) · 46 public theorems · 6 definitions · 634 lines

When an `R`-module `M` admits a finite `R`-basis `b : Module.Basis ι R M`, scalar extension equips `S ⊗[R] M` with `S`-linear coordinate forms `b.coordBaseChange S i : S ⊗[R] M →ₗ[S] S` decomposing every tensor `x : S ⊗[R] M` uniquely as `∑ i, b.coordBaseChange S i x ⊗ₜ[R] b i`. Finitely supported multi-index coefficient tables `c : (ι →₀ ℕ) →₀ N` then synthesize polynomial laws `PolynomialLaw.ofCoeff b c : M →ₚₗ[R] N` inverse to `TauCeti`'s generic coefficient map `PolynomialLaw.coeff R N b`.

**Main declarations**

- `Module.Basis.coordBaseChange`: scalar-extended `S`-linear coordinate functional `S ⊗[R] M →ₗ[S] S` associated to `b : Module.Basis ι R M` and `i : ι`.
- `Module.Basis.sum_coordBaseChange_tmul_eq`: canonical decomposition `∑ i, b.coordBaseChange S i x ⊗ₜ[R] b i = x` for `[Fintype ι]`.
- `PolynomialLaw.ofCoeff`: synthesis of a polynomial law `M →ₚₗ[R] N` from a finitely supported multi-index coefficient table `(ι →₀ ℕ) →₀ N` relative to a finite basis `b`.
- `PolynomialLaw.coeffEquiv`, `PolynomialLaw.mvPolynomialTensorEquiv`: Roby's `R`-linear isomorphisms `(M →ₚₗ[R] N) ≃ₗ[R] ((ι →₀ ℕ) →₀ N)` and `(M →ₚₗ[R] N) ≃ₗ[R] MvPolynomial ι R ⊗[R] N`.
- `PolynomialLaw.mvPolynomialAlgEquiv`, `PolynomialLaw.homogeneousMvPolynomialEquiv`: Roby's `R`-algebra isomorphism `(M →ₚₗ[R] R) ≃ₐ[R] MvPolynomial ι R` and its degree-`d` homogeneous restriction `homogeneousSubmodule R M R d ≃ₗ[R] MvPolynomial.homogeneousSubmodule ι R d`.
- `PolynomialLaw.lground_injective_of_infinite`, `PolynomialLaw.ext_ground_of_infinite`: faithfulness of `PolynomialLaw.ground` on finite free modules over infinite integral domains.
- `PolynomialLaw.ground_power_card_eq_ground_id`, `PolynomialLaw.power_card_ne_id`, `PolynomialLaw.not_injective_lground_of_finiteField`: failure of ground-map injectivity over finite fields.

**Literature-linked results**

- *theorem, exact match* — Recovery of polynomial evaluation on the ground ring, faithfulness of ground evaluation over infinite integral domains, and failure over finite fields (Frobenius witness). (5 declarations; Roby 1963)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


