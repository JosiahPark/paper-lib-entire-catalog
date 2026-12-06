# Simplex Polynomial

Area `PaperLib.Optimization.SimplexPolynomial` of DeepMind's PaperLib: 1 modules, 111 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 111 | Symmetric Tensor Polynomials on Scaled Simplices, Quadratic Equality Penalties, and Dynamic Range |

### Symmetric Tensor Polynomials on Scaled Simplices, Quadratic Equality Penalties, and Dynamic Range

`PaperLib.Optimization.SimplexPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SimplexPolynomial/Basic.lean) · 111 public theorems · 20 definitions · 1,167 lines

Flags: 3 formalization caveats

Foundational theory for polynomial optimization over scaled simplices, reservoir-bin bounded integer encodings, linear-equality quadratic penalty Hamiltonians, and guarded coefficient dynamic range in decibels:

1. **Scaled `R`-simplices and reservoir-bin integer encoding**: geometry of `scaledSimplex ι R = {x : ι → ℝ | (∀ i, 0 ≤ x i) ∧ ∑ i, x i = R}` (bridging compactness from `PaperLib.Optimization.SimplexMixture.isCompact_isProbDist` and `ProbabilityTheory.IsProbDist`), Weierstrass existence of global extrema, and exact embedding of bounded natural vectors `y : ι → ℕ` into `scaledSimplex (ι ⊕ Unit) R` via `photonLift` and `photonDecode`.
2. **Symmetric order-`r` tensor forms, symmetrization, and simplex degree-lifting**: permutation symmetry (`IsSymmTensor`), multilinear diagonal evaluation (`evalTensorForm`), canonical factorial symmetrization (`symmetrizeTensor`) with exact diagonal evaluation invariance (`evalTensorForm_symmetrizeTensor`), inhomogeneous degree-`d` polynomials (`evalPolyUpTo`), and exact simplex degree-lifting (`liftTensorSucc`, `liftTensorCast`, `homogenizePolyUpTo`).
3. **Linear-equality quadratic penalty Hamiltonians**: squared residual penalty (`linEqPenalty`), penalized linear-objective Hamiltonian (`penalizedHamiltonian`), exact QUBO objective expansion (`penalizedHamiltonian_eq_quboObj`), integer residual unit gap (`one_le_linEqPenalty_of_int_mulVec_ne`), and exact penalty ground-state equivalence above `(c ⬝ᵥ yStar - L) / δ` (`feasible_of_penalizedHamiltonian_le`, `isMinOn_penalizedHamiltonian_iff`) together with its integer-lattice specialization (`δ = 1`).
4. **Guarded coefficient dynamic range in decibels**: `coeffDynamicRatio` and `dynamicRangeDb` via `Real.logb 10`, unconditional positivity and nonnegativity, subset monotonicity, strict inflation under new minimum or maximum nonzero magnitudes, nonzero scale invariance, and rational bounds `2 < Real.logb 10 200 < 7 / 3` and `23 < dynamicRangeDb {1, 200} < 70 / 3`.
5. **Nontrivial binary witnesses and threshold sharpness**: explicit non-symmetric bilinear tensor witness on `Fin 2` and razor-sharp penalty-threshold counterexample on `{0, 1}^2` showing infeasible global minimizers for every `α < 2` and feasible global optimality for every `α > 2`.

**Main declarations**

- `scaledSimplex`, `scaledSimplex_one_eq_isProbDist`, `convex_scaledSimplex`, `isCompact_scaledSimplex`, `isClosed_scaledSimplex`, `exists_isMinOn_scaledSimplex`, `photonLift`, `photonDecode`, `photonLift_mem_scaledSimplex_iff`.
- `IsSymmTensor`, `evalTensorForm`, `symmetrizeTensor`, `evalTensorForm_symmetrizeTensor`, `evalPolyUpTo`, `exists_isMinOn_evalPolyUpTo_scaledSimplex`, `liftTensorSucc`, `evalTensorForm_liftTensorSucc`, `liftTensorCast`, `homogenizePolyUpTo`, `evalTensorForm_homogenizePolyUpTo`.
- `linEqPenalty`, `penalizedHamiltonian`, `penalizedHamiltonian_eq_quboObj`, `one_le_linEqPenalty_of_int_mulVec_ne`, `feasible_of_penalizedHamiltonian_le`, `isMinOn_penalizedHamiltonian_iff`, `isMinOn_int_penalizedHamiltonian_iff`.
- `coeffDynamicRatio`, `dynamicRangeDb`, `coeffDynamicRatio_mono`, `dynamicRangeDb_mono`, `dynamicRangeDb_lt_of_abs_lt_min`, `dynamicRangeDb_image_mul`, `logb_ten_twoHundred_bounds`, `dynamicRangeDb_pair_one_twoHundred`, `upperTriTensor`, `exists_not_isSymmTensor_fin_two`, `exists_sharp_penalty_threshold_fin_two`.

**Sources**: [Lasserre 2009](https://doi.org/10.1142/p665), *Moments, Positive Polynomials and Their Applications*; [Horst, Pardalos & Thoai 2000](https://doi.org/10.1007/978-1-4615-0015-5), *Introduction to Global Optimization*; [de Klerk, Laurent & Parrilo 2006](https://doi.org/10.1016/j.tcs.2006.05.011), *A PTAS for the minimization of polynomials of fixed degree over the simplex*; [Lucas 2014](https://doi.org/10.3389/fphy.2014.00005), *Ising formulations of many NP problems*; [Bomze, Dür, de Klerk et al. 2000](https://doi.org/10.1023/a:1026583532263), *On Copositive Programming and Standard Quadratic Optimization Problems*


