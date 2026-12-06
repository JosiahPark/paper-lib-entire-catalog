# Segre Subalgebra

Area `PaperLib.RingTheory.SegreSubalgebra` of DeepMind's PaperLib: 4 modules, 157 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 53 | Finite Generation, Augmentation Ideal, and Bihomogeneous Reynolds Retraction |
| `Defs` | 39 | Bihomogeneous Degrees and the Segre Coordinate Subalgebra |
| `Grading` | 39 | Homogeneous Grading and Diagonal Bidegree Decomposition of the Segre Subalgebra |
| `Presentation` | 26 | Toric Presentation and the Determinantal Ideal of Two-by-Two Minors |

### Finite Generation, Augmentation Ideal, and Bihomogeneous Reynolds Retraction

`PaperLib.RingTheory.SegreSubalgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SegreSubalgebra/Basic.lean) · 53 public theorems · 3 definitions · 684 lines

For arbitrary index types `σ` and `τ` and a commutative semiring `R`, we establish the balanced monomial characterization and Reynolds retraction properties of the Segre coordinate subalgebra `MvPolynomial.segreSubalgebra R σ τ`, analyze its homogeneous augmentation ideal `MvPolynomial.SegreSubalgebra.maxIdeal R σ τ` and residue algebra isomorphism, derive cyclically pure ideal and radical contraction from `MvPolynomial (σ ⊕ τ) R`, and prove finite generation and Noetherianity when `σ` and `τ` are finite.

**Main declarations**

- `MvPolynomial.segreProj_monomial`, `MvPolynomial.segreProj_mul_of_eq`, `MvPolynomial.segreProj_mul_of_mem`, `MvPolynomial.mul_segreProj_of_mem`: action of `segreProj` on monomials and the left/right Reynolds identities.
- `MvPolynomial.exists_monomial_eq_mul_segreGen`, `MvPolynomial.monomial_mem_segreSubalgebra`: balanced monomial factorization and membership in `segreSubalgebra R σ τ`.
- `MvPolynomial.mem_segreSubalgebra_iff`, `MvPolynomial.mem_segreSubalgebra_iff_coeff`, `MvPolynomial.range_segreProj`: fixed-point, coefficient, and range characterizations of `segreSubalgebra R σ τ`, together with non-membership of single variables and nontriviality / properness witnesses over nontrivial base semirings (`MvPolynomial.X_inl_notMem_segreSubalgebra`, `MvPolynomial.X_inr_notMem_segreSubalgebra`, `MvPolynomial.segreGen_ne_zero`, `MvPolynomial.segreSubalgebra_ne_bot`, `MvPolynomial.segreSubalgebra_ne_top`, `MvPolynomial.segreSubalgebra_int_fin_one_ne_bot`, `MvPolynomial.segreSubalgebra_int_fin_one_ne_top`).
- `MvPolynomial.SegreSubalgebra.retraction`: surjective `R`-linear Reynolds retraction `MvPolynomial (σ ⊕ τ) R →ₗ[R] segreSubalgebra R σ τ`.
- `MvPolynomial.SegreSubalgebra.constantCoeffAlgHom`, `MvPolynomial.SegreSubalgebra.mem_maxIdeal_iff`, `MvPolynomial.SegreSubalgebra.ker_constantCoeffAlgHom`: constant-term evaluation on `segreSubalgebra R σ τ` and identification of its kernel with `maxIdeal R σ τ`.
- `MvPolynomial.SegreSubalgebra.quotientMaxIdealAlgEquiv`, `MvPolynomial.SegreSubalgebra.isPrime_maxIdeal`, `MvPolynomial.SegreSubalgebra.isMaximal_maxIdeal`: canonical residue `R`-algebra isomorphism `(segreSubalgebra R σ τ ⧸ maxIdeal R σ τ) ≃ₐ[R] R` and primality/maximality criteria.
- `MvPolynomial.SegreSubalgebra.comap_map_val_eq`, `MvPolynomial.SegreSubalgebra.mem_span_val_iff`, `MvPolynomial.SegreSubalgebra.mem_radical_span_val_iff`: cyclically pure ideal and radical contraction from `MvPolynomial (σ ⊕ τ) R` to `segreSubalgebra R σ τ`.
- `MvPolynomial.segreSubalgebra_fg`, `MvPolynomial.SegreSubalgebra.instFiniteType`, `MvPolynomial.SegreSubalgebra.instIsNoetherianRing`: finite generation and Noetherianity for finite `σ` and `τ`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Hochster 1977](https://doi.org/10.1090/s0002-9947-1977-0463152-5), *Cyclic Purity Versus Purity in Excellent Noetherian Rings*


### Bihomogeneous Degrees and the Segre Coordinate Subalgebra

`PaperLib.RingTheory.SegreSubalgebra.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SegreSubalgebra/Defs.lean) · 39 public theorems · 9 definitions · 396 lines

For index types `σ` and `τ` and a commutative semiring `R`, we equip multi-indices `d : σ ⊕ τ →₀ ℕ` with their left and right total degrees `MvPolynomial.degLeft` and `MvPolynomial.degRight`, define the Segre monomial generators `X (Sum.inl i) * X (Sum.inr j)` in `MvPolynomial (σ ⊕ τ) R`, and construct the Segre evaluation homomorphism `MvPolynomial.segreHom`, the Segre coordinate subalgebra `MvPolynomial.segreSubalgebra` together with its homogeneous augmentation ideal `MvPolynomial.SegreSubalgebra.maxIdeal`, and the `R`-linear projection `MvPolynomial.segreProj` onto balanced polynomials (`degLeft d = degRight d`).

**Main declarations**

- `MvPolynomial.degLeft`, `MvPolynomial.degRight`: left and right total degree homomorphisms `(σ ⊕ τ →₀ ℕ) →+ ℕ`.
- `MvPolynomial.segreExponent`: exponent multi-index of the Segre generator indexed by `(i, j)`.
- `MvPolynomial.segreGen`: Segre generator `X (Sum.inl i) * X (Sum.inr j)` in `MvPolynomial (σ ⊕ τ) R`.
- `MvPolynomial.segreHom`: canonical `R`-algebra homomorphism `MvPolynomial (σ × τ) R →ₐ[R] MvPolynomial (σ ⊕ τ) R` sending `X (i, j)` to `segreGen i j`.
- `MvPolynomial.segreSubalgebra`: the `R`-subalgebra generated by all `segreGen i j`.
- `MvPolynomial.SegreSubalgebra.gen`, `MvPolynomial.SegreSubalgebra.maxIdeal`: bundled generators of `segreSubalgebra R σ τ` and the ideal they span.
- `MvPolynomial.segreProj`: `R`-linear projection onto polynomials supported on balanced multi-indices `degLeft d = degRight d`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*


### Homogeneous Grading and Diagonal Bidegree Decomposition of the Segre Subalgebra

`PaperLib.RingTheory.SegreSubalgebra.Grading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SegreSubalgebra/Grading.lean) · 39 public theorems · 4 definitions · 648 lines

For arbitrary index types `σ` and `τ` and a commutative semiring `R`, the polynomial algebra `MvPolynomial (σ ⊕ τ) R` carries three canonical internal `ℕ`-gradings: the standard total-degree grading `MvPolynomial.homogeneousSubmodule (σ ⊕ τ) R`, the left-degree weighted grading associated with `Sum.elim 1 0`, and the right-degree weighted grading associated with `Sum.elim 0 1`.

**Main declarations**

- `MvPolynomial.SegreSubalgebra.diagonalSubmodule`: the `n`-th diagonal bidegree `R`-submodule of `MvPolynomial (σ ⊕ τ) R`.
- `MvPolynomial.isHomogeneous_segreGen`, `MvPolynomial.isWeightedHomogeneous_left_segreGen`, `MvPolynomial.isWeightedHomogeneous_right_segreGen`, `MvPolynomial.segreGen_mem_diagonalSubmodule`: homogeneity and diagonal bidegree membership of each Segre generator.
- `MvPolynomial.isHomogeneous_segreSubalgebra`, `MvPolynomial.isWeightedHomogeneous_left_segreSubalgebra`, `MvPolynomial.isWeightedHomogeneous_right_segreSubalgebra`: homogeneity of `segreSubalgebra R σ τ` in all three ambient gradings.
- `MvPolynomial.SegreSubalgebra.gradedAlgebraTotal`, `MvPolynomial.SegreSubalgebra.gradedAlgebraLeft`, `MvPolynomial.SegreSubalgebra.gradedAlgebraRight`: induced `GradedAlgebra` structures on `segreSubalgebra R σ τ`.
- `MvPolynomial.homogeneousComponent_odd_of_mem_segreSubalgebra`, `MvPolynomial.homogeneousComponent_two_mul_eq_weighted_left`, `MvPolynomial.homogeneousComponent_two_mul_eq_weighted_right`, `MvPolynomial.homogeneousComponent_two_mul_mem_diagonalSubmodule`: collapse of homogeneous projections along diagonal bidegrees on `segreSubalgebra R σ τ`.
- `MvPolynomial.SegreSubalgebra.diagonalSubmodule_zero`, `MvPolynomial.SegreSubalgebra.diagonalSubmodule_one`, `MvPolynomial.SegreSubalgebra.diagonalSubmodule_mul_le`, `MvPolynomial.SegreSubalgebra.diagonalSubmodule_eq_pow`: multiplicative structure of the diagonal bidegree submodules.
- `MvPolynomial.SegreSubalgebra.diagonalSubmodule_eq_inf_homogeneousSubmodule`, `MvPolynomial.SegreSubalgebra.diagonalSubmodule_eq_inf_weightedLeft`, `MvPolynomial.SegreSubalgebra.diagonalSubmodule_eq_inf_weightedRight`: subalgebra intersection descriptions of `diagonalSubmodule R σ τ n`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Toric Presentation and the Determinantal Ideal of Two-by-Two Minors

`PaperLib.RingTheory.SegreSubalgebra.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SegreSubalgebra/Presentation.lean) · 26 public theorems · 1 definitions · 576 lines

For arbitrary index types `σ` and `τ`, we study the kernel of the Segre evaluation homomorphism `MvPolynomial.segreHom R σ τ : MvPolynomial (σ × τ) R →ₐ[R] MvPolynomial (σ ⊕ τ) R`.

**Main declarations**

- `MvPolynomial.linearCombination_segreExponent_inl_eq_mapDomain`, `MvPolynomial.linearCombination_segreExponent_inr_eq_mapDomain`, `MvPolynomial.linearCombination_segreExponent_eq_iff_mapDomain`: marginal characterization of `Finsupp.linearCombination ℕ segreExponent` via `Finsupp.mapDomain Prod.fst` and `Finsupp.mapDomain Prod.snd` with no decidability or finiteness hypotheses.
- `MvPolynomial.linearCombination_segreExponent_inl`, `MvPolynomial.linearCombination_segreExponent_inr`, `MvPolynomial.linearCombination_segreExponent_eq_iff`: explicit `Finsupp.sum` formulas for the row and column marginals.
- `MvPolynomial.linearCombination_segreExponent_inl_eq_sum`, `MvPolynomial.linearCombination_segreExponent_inr_eq_sum`, `MvPolynomial.linearCombination_segreExponent_eq_iff_sum`: finite-sum marginal formulas when `σ` or `τ` is finite.
- `MvPolynomial.degLeft_linearCombination_segreExponent`, `MvPolynomial.degRight_linearCombination_segreExponent`: left and right total degrees of `Finsupp.linearCombination ℕ segreExponent u` both equal `u.degree`.
- `MvPolynomial.ker_segreHom_eq_toricIdeal`: over any commutative semiring `R`, the kernel of `segreHom R σ τ` equals `TauCeti.toricIdeal R segreExponent`.
- `MvPolynomial.segreHom_mvPolynomialMinor_fin_two`, `MvPolynomial.determinantalIdeal_fin_two_le_ker_segreHom`: every `2 × 2` generic minor vanishes under `segreHom R σ τ`.
- `MvPolynomial.ker_segreHom_eq_determinantalIdeal`, `MvPolynomial.toricIdeal_segreExponent_eq_determinantalIdeal`: over any commutative ring `R`, the kernel of `segreHom R σ τ` (and `TauCeti.toricIdeal R segreExponent`) equals `determinantalIdeal R σ τ (Fin 2)`.
- `MvPolynomial.minor_binomial_mem_determinantalIdeal_fin_two`, `MvPolynomial.minor_binomial_ne_zero`, `MvPolynomial.determinantalIdeal_fin_two_ne_bot`, `MvPolynomial.determinantalIdeal_fin_two_ne_top`, `MvPolynomial.X_notMem_determinantalIdeal_fin_two`: positive and negative membership and nontriviality witnesses for `determinantalIdeal R σ τ (Fin 2)`.
- `MvPolynomial.SegreSubalgebra.quotientDeterminantalIdealAlgEquiv`: canonical `R`-algebra isomorphism from `MvPolynomial (σ × τ) R ⧸ determinantalIdeal R σ τ (Fin 2)` onto `segreSubalgebra R σ τ`.
- `MvPolynomial.determinantalIdeal_fin_two_isPrime`: over an integral domain `R`, `determinantalIdeal R σ τ (Fin 2)` is a prime ideal.

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


