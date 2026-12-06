# Multivariate Polynomial

Area `PaperLib.Algebra.MvPolynomial` of DeepMind's PaperLib: 35 modules, 1,385 public theorems, 173 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdmissibleFun` | 79 | Nonnegative-Coefficient Multivariate Polynomials and Admissible Functions on Positive Orthants |
| `BooleanInterpolation` | 27 | Multilinear Polynomials and Boolean Cube Interpolation |
| `CartesianLagrange` | 22 | Multivariate Tensor-Product Lagrange Interpolation on Cartesian Grids |
| `ClosedTwoForm` | 44 | Closed Polynomial Two-Forms, Frobenius Subalgebras, and Differential Equations |
| `CommutingEval` | 60 | Commuting Noncommutative Evaluation, Affine Automorphisms, and Coordinate Slices |
| `CompleteSymmetricEuler` | 92 | Complete Homogeneous Symmetric Evaluations, Wronski--Newton Identities, and Euler Expansions |
| `Content` | 87 | Multivariate Content Ideals, Dedekind–Mertens Theorem, Gauss's Lemma, and McCoy's Theorem |
| `DicksonTwo` | 14 | Generalized Multivariate Dickson Polynomials of the Second Kind |
| `DifferentialVariational` | 63 | Differential Polynomials, Variational Derivatives, and Hydrodynamic Brackets |
| `GirardWaring` | 13 | Explicit Girard--Waring Partition Formula for Symmetric Power Sums |
| `HasseDeriv` | 35 | Hasse Derivatives, Divided-Power Euler Identities, and Hasse–Schmidt Jet Homomorphisms |
| `HessianGraph` | 39 | Pointwise Linearization and Hasse–Taylor Quadratic Potentials |
| `HomogeneousRename` | 14 | Variable Renaming for Homogeneous and Weighted-Homogeneous Multivariate Polynomials |
| `JacobiTrudiRecursion` | 48 | Jacobi--Trudi Determinants, Pieri Recursions, and Casselman--Shalika Whittaker Tables |
| `LowDegreeExtension` | 79 | Multivariate Low-Degree Extensions, Affine Line Restrictions, and Schwartz–Zippel Bounds |
| `MultilinearSplitting` | 18 | Multilinear Polynomial Splitting, Interpolation, Surjectivity, and Orthant Non-Vanishing |
| `MultiplicityBounds` | 46 | Extended Schwartz–Zippel Multiplicity Bounds, Prescribed-Order Interpolation, and Line Slices |
| `MultiplicityFree` | 42 | Multiplicity-Free Multivariate Polynomials |
| `MultiplicitySchwartzZippel` | 12 | Multiplicity Schwartz–Zippel Lemma and Determinant Vanishing Orders |
| `MultiplicitySchwartzZippelExt` | 66 | Univariate Vanishing Order, Affine Line Restrictions, and Multiplicity Schwartz–Zippel |
| `PolyaPositive` | 27 | Multinomial Norm and Multivariate Quantitative Pólya Positivity |
| `PolynomialPotential` | 73 | Polynomial Lagrangian Fields and the Algebraic Poincaré Lemma |
| `Presentation` | 53 | Canonical Polynomial Presentations, Bar Contracting Homotopies, and Universal Retracts |
| `RealStability/Determinantal` | 8 | Determinantal Real Stability and Mixed Rank-One Characteristic Polynomials |
| `RealStability/Polarization` | 18 | Real-Stable Closure, Walsh Polarization, and Multiaffine Lieb–Sokal Contraction |
| `RealStability/WeylNecessity` | 5 | Analytic and Algebraic Necessity Helpers for the Borcea–Brändén Theorem |
| `RealStability/WeylStability` | 4 | Borcea–Brändén Characterization of Linear Real-Stability Preservers |
| `RealStability/WeylSufficiency` | 9 | Weyl Polynomial Differential Operators and Sufficiency of the Symbol Criterion |
| `Schauz` | 8 | Schauz's Coefficient Formula and Diagonal Combinatorial Nonvanishing |
| `SchmidtIrreducibility` | 40 | Weighted Leading Parts and Schmidt's Criterion for Absolute Irreducibility |
| `SchurSymmetricInterop/JacobiTrudiBridge` | 50 | Jacobi--Trudi, Newton--Girard, and Lexicographic Leading-Monomial Bridges for Schur Polynomials |
| `SubspaceEval` | 19 | Multivariate Polynomial Subspace Evaluation and Vandermonde Coefficient Extraction |
| `Supported` | 56 | Supported Subalgebras, Complete Lattice Homomorphisms, and Partial Specialization |
| `Taylor` | 49 | Taylor Shift Automorphisms, Directional Forward Differences, and Polarization |
| `WeightedBilin` | 66 | Monomial-Weighted Bilinear Forms, Shift-Adjoint Differential Operators, and Multi-Index Splittings |

### Nonnegative-Coefficient Multivariate Polynomials and Admissible Functions on Positive Orthants

`PaperLib.Algebra.MvPolynomial.AdmissibleFun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/AdmissibleFun.lean) · 79 public theorems · 7 definitions · 1,182 lines

Theory of multivariate polynomials with nonnegative coefficients and admissible (subtraction-free rational) functions on positive orthants `{x : σ → K | ∀ i, 0 < x i}`.

**Main declarations**

- `MvPolynomial.IsNonnegCoeff`, `MvPolynomial.isNonnegCoeff_def`, `MvPolynomial.nonnegCoeffSubsemiring`, `MvPolynomial.mem_nonnegCoeffSubsemiring`.
- `MvPolynomial.IsNonnegCoeff.aeval_nonneg`, `MvPolynomial.IsNonnegCoeff.eval_nonneg`, `MvPolynomial.IsNonnegCoeff.monomial_le_aeval`, `MvPolynomial.IsNonnegCoeff.monomial_le_eval`, `MvPolynomial.IsNonnegCoeff.aeval_pos`, `MvPolynomial.IsNonnegCoeff.eval_pos`, `MvPolynomial.IsNonnegCoeff.aeval_eq_zero_iff`, `MvPolynomial.IsNonnegCoeff.eval_eq_zero_iff`, `MvPolynomial.IsNonnegCoeff.aeval_mono`, `MvPolynomial.IsNonnegCoeff.eval_mono`.
- `MvPolynomial.diagRightHom`, `MvPolynomial.eval_map_diagRightHom`, `MvPolynomial.IsNonnegCoeff.coeff_diagRightHom`, `MvPolynomial.IsNonnegCoeff.diagRightHom_ne_zero`.
- `MvPolynomial.IsAdmissibleFunOver`, `MvPolynomial.IsAdmissibleFun`, `MvPolynomial.isAdmissibleFunOver_def`, `MvPolynomial.isAdmissibleFun_iff`, `MvPolynomial.isAdmissibleFunOver_nat_iff`, `MvPolynomial.IsAdmissibleFunOver.toIsAdmissibleFun`, `MvPolynomial.IsAdmissibleFunOver.eq_zero_or_forall_pos`, `MvPolynomial.IsAdmissibleFunOver.add`, `MvPolynomial.IsAdmissibleFunOver.mul`, `MvPolynomial.IsAdmissibleFunOver.pow`, `MvPolynomial.IsAdmissibleFunOver.inv`, `MvPolynomial.IsAdmissibleFunOver.div`, `MvPolynomial.IsAdmissibleFunOver.comp`.
- `MvPolynomial.IsAdmissibleFunOver.continuousOn`, `MvPolynomial.IsAdmissibleFunOver.restrict_left_of_tendsto_diag`, `MvPolynomial.IsAdmissibleFunOver.restrict_left_of_continuousOn`, `MvPolynomial.IsAdmissibleFunOver.restrict_zero_of_continuousOn_prod`, `MvPolynomial.IsAdmissibleFunOver.boundary_eq_zero_or_forall_pos`.
- `MvPolynomial.isAdmissibleFunOver_nat_example_fin_two`, `MvPolynomial.not_isNonnegCoeff_X_zero_sub_X_one`, `MvPolynomial.not_isAdmissibleFun_sub_fin_two`, `MvPolynomial.isAdmissibleFunOver_boundary_cancellation_witness`, `MvPolynomial.not_isAdmissibleFun_discontinuous_boundary_witness`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*


### Multilinear Polynomials and Boolean Cube Interpolation

`PaperLib.Algebra.MvPolynomial.BooleanInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/BooleanInterpolation.lean) · 27 public theorems · 4 definitions · 536 lines

This module develops multilinear multivariate polynomials over commutative semirings and rings via Mathlib's `MvPolynomial.restrictDegree σ R 1` and establishes existence and uniqueness of multilinear polynomial interpolation on the Boolean hypercube `{0, 1}^σ`:

1. **Elementwise characterization and indicator monomials (`MvPolynomial.mem_restrictDegree_one_iff`, `MvPolynomial.indicatorMonomial`, `MvPolynomial.eq_indicatorMonomial_support_of_le_one`, `MvPolynomial.eval_eq_sum_image_support_of_mem_restrictDegree_one`, `MvPolynomial.eval_eq_sum_subsets_of_mem_restrictDegree_one`)**: a polynomial `f : MvPolynomial σ R` belongs to `MvPolynomial.restrictDegree σ R 1` if and only if every monomial in `f.support` has exponent at most `1` in each coordinate, i.e., equals `indicatorMonomial m.support`. Consequently, `eval z f` expands over `0`-`1` indicator subsets.
2. **Boolean cube vectors and multilinear Lagrange basis (`MvPolynomial.boolCubeVec`, `MvPolynomial.boolLagrangeBasis`, `MvPolynomial.eval_boolLagrangeBasis`, `MvPolynomial.mem_restrictDegree_one_boolLagrangeBasis`)**: for finite `σ` and a commutative ring `R`, the basis polynomial `boolLagrangeBasis S = ∏ i : σ, if i ∈ S then X i else 1 - X i` belongs to `MvPolynomial.restrictDegree σ R 1` and evaluates to `1` at `boolCubeVec S` and `0` at `boolCubeVec T` for `T ≠ S`.
3. **Unique multilinear interpolation (`MvPolynomial.multilinearInterpolant`, `MvPolynomial.mem_restrictDegree_one_multilinearInterpolant`, `MvPolynomial.eval_multilinearInterpolant`, `MvPolynomial.eq_zero_of_eval_boolCubeVec_eq_zero`, `MvPolynomial.eq_of_eval_boolCubeVec_eq`, `MvPolynomial.existsUnique_multilinear_on_boolCube`)**: every function `g : Finset σ → R` admits a unique interpolant in `MvPolynomial.restrictDegree σ R 1` agreeing with `g` on all Boolean cube vectors `boolCubeVec S`.
4. **Concrete witnesses on `Fin 2` over `ℤ` (`MvPolynomial.boolOr_fin_two_witness`, `MvPolynomial.X_zero_sq_notMem_restrictDegree_one_fin_two`, `MvPolynomial.X_zero_sq_eval_boolCubeVec_fin_two`)**: explicit positive interpolation witness for the binary Boolean OR function `X 0 + X 1 - X 0 * X 1` and sharpness witness showing that `X 0 ^ 2 ∉ MvPolynomial.restrictDegree (Fin 2) ℤ 1` agrees with `X 0` on the Boolean cube.

**Main declarations**

- `MvPolynomial.mem_restrictDegree_one_iff`, `MvPolynomial.C_mem_restrictDegree_one`, `MvPolynomial.X_mem_restrictDegree_one`, `MvPolynomial.monomial_indicatorMonomial_mem_restrictDegree_one`: membership characterizations and basic generators in `MvPolynomial.restrictDegree σ R 1`.
- `MvPolynomial.indicatorMonomial`, `MvPolynomial.indicatorMonomial_apply`, `MvPolynomial.indicatorMonomial_support`, `MvPolynomial.indicatorMonomial_inj`, `MvPolynomial.indicatorMonomial_eq_iff`, `MvPolynomial.eq_indicatorMonomial_support_of_le_one`, `MvPolynomial.eval_monomial_indicatorMonomial`, `MvPolynomial.eval_eq_sum_image_support_of_mem_restrictDegree_one`, `MvPolynomial.eval_eq_sum_subsets_of_mem_restrictDegree_one`: `0`-`1` indicator exponents and multilinear subset expansion.
- `MvPolynomial.boolCubeVec`, `MvPolynomial.boolCubeVec_def`, `MvPolynomial.boolCubeVec_apply`, `MvPolynomial.prod_boolCubeVec`: characteristic `0`-`1` vectors on the Boolean hypercube.
- `MvPolynomial.boolLagrangeBasis`, `MvPolynomial.boolLagrangeBasis_def`, `MvPolynomial.eval_boolLagrangeBasis`, `MvPolynomial.mem_restrictDegree_one_boolLagrangeBasis`: multilinear Lagrange basis polynomials on `{0, 1}^σ`.
- `MvPolynomial.multilinearInterpolant`, `MvPolynomial.multilinearInterpolant_def`, `MvPolynomial.mem_restrictDegree_one_multilinearInterpolant`, `MvPolynomial.eval_multilinearInterpolant`, `MvPolynomial.eq_zero_of_eval_boolCubeVec_eq_zero`, `MvPolynomial.eq_of_eval_boolCubeVec_eq`, `MvPolynomial.existsUnique_multilinear_on_boolCube`: existence and uniqueness of multilinear interpolation on the Boolean cube.
- `MvPolynomial.boolOr_fin_two_witness`, `MvPolynomial.X_zero_sq_notMem_restrictDegree_one_fin_two`, `MvPolynomial.X_zero_sq_eval_boolCubeVec_fin_two`: concrete positive and sharpness witnesses on `Fin 2` over `ℤ`.

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*; [Schauz 2008](https://doi.org/10.37236/734), *Algebraically Solvable Problems: Describing Polynomials as Equivalent to Explicit Solutions*


### Multivariate Tensor-Product Lagrange Interpolation on Cartesian Grids

`PaperLib.Algebra.MvPolynomial.CartesianLagrange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/CartesianLagrange.lean) · 22 public theorems · 9 definitions · 706 lines

This module constructs multivariate Lagrange interpolation on finite Cartesian product grids over a field `K` via `Mathlib.LinearAlgebra.Lagrange` and `MvPolynomial.finSuccEquiv`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.MvPolynomial.cartesianLagrange`: recursive tensor-product Lagrange interpolant on a finite Cartesian product grid.
- `PaperLib.MvPolynomial.bivariateLagrange`: two-variable (`Fin 2`) Cartesian Lagrange interpolant.
- `PaperLib.MvPolynomial.trivariateLagrange`: three-variable (`Fin 3`) Cartesian Lagrange interpolant.

**Main results**

- `PaperLib.MvPolynomial.cartesianLagrange_zero`, `PaperLib.MvPolynomial.cartesianLagrange_succ`, `PaperLib.MvPolynomial.cartesianLagrange_zero_values`: base, step, and zero-value laws.
- `PaperLib.MvPolynomial.degreeOf_cartesianLagrange_le`, `PaperLib.MvPolynomial.degreeOf_cartesianLagrange_lt`, `PaperLib.MvPolynomial.eval_cartesianLagrange_at_node`: coordinatewise degree bounds and node evaluation.
- `PaperLib.MvPolynomial.eq_zero_of_degreeOf_lt_of_eval_pi_eq_zero`, `PaperLib.MvPolynomial.eq_of_degreeOf_lt_of_eval_pi_eq`, `PaperLib.MvPolynomial.eq_cartesianLagrange`: grid vanishing criterion, uniqueness, and canonical Lagrange representation.
- `PaperLib.MvPolynomial.eval_bivariateLagrange_at_node`, `PaperLib.MvPolynomial.degreeOf_bivariateLagrange_zero_lt`, `PaperLib.MvPolynomial.degreeOf_bivariateLagrange_one_lt`, `PaperLib.MvPolynomial.degreeOf_bivariateLagrange_lt`, `PaperLib.MvPolynomial.eq_of_degreeOf_lt_of_eval_fin2_eq`, `PaperLib.MvPolynomial.eq_bivariateLagrange`: two-variable (`Fin 2`) Cartesian Lagrange API.
- `PaperLib.MvPolynomial.eval_trivariateLagrange_at_node`, `PaperLib.MvPolynomial.degreeOf_trivariateLagrange_zero_lt`, `PaperLib.MvPolynomial.degreeOf_trivariateLagrange_one_lt`, `PaperLib.MvPolynomial.degreeOf_trivariateLagrange_two_lt`, `PaperLib.MvPolynomial.degreeOf_trivariateLagrange_lt`, `PaperLib.MvPolynomial.eq_of_degreeOf_lt_of_eval_fin3_eq`, `PaperLib.MvPolynomial.eq_trivariateLagrange`: three-variable (`Fin 3`) Cartesian Lagrange API.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*; [Schauz 2008](https://doi.org/10.37236/734), *Algebraically Solvable Problems: Describing Polynomials as Equivalent to Explicit Solutions*


### Closed Polynomial Two-Forms, Frobenius Subalgebras, and Differential Equations

`PaperLib.Algebra.MvPolynomial.ClosedTwoForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/ClosedTwoForm.lean) · 44 public theorems · 4 definitions · 944 lines

This module develops positive-characteristic multivariate polynomial calculus for iterated partial derivatives, Frobenius subalgebras (`MvPolynomial.frobeniusSubalgebra`, `MvPolynomial.frobeniusSubalgebraAlgEquiv`), Cartier-Frobenius decomposition of closed polynomial two-forms (`MvPolynomial.exists_pderiv_sub_add_frobenius_mul_X_pow_pred`), Jacobian matrices and canonical Frobenius-root extensions of `k`-algebra homomorphisms (`AlgHom.jacobian`, `AlgHom.frobeniusRootExtend`), and total-degree bounds and uniqueness for prime-power differential operators (`MvPolynomial.totalDegree_eq_zero_of_totalDegree_pow_prime_add_pderiv_pow_pred_lt`, `MvPolynomial.eq_of_pow_prime_add_pderiv_pow_pred`), together with `ZMod 2` sharpness witnesses.

**Main declarations**

- `MvPolynomial.pderiv_pow_char`, `MvPolynomial.pderiv_expand`, `MvPolynomial.pderiv_pow_pred_X_pow_pred`, `MvPolynomial.pderiv_pow_expand_mul`, `MvPolynomial.pderiv_pow_pred_expand_mul`.
- `MvPolynomial.frobeniusSubalgebra`, `MvPolynomial.frobeniusSubalgebraAlgEquiv`, `MvPolynomial.mem_frobeniusSubalgebra_iff_forall_pderiv_eq_zero`, `MvPolynomial.expand_map_frobenius`, `MvPolynomial.pderiv_map_frobenius`, `MvPolynomial.expand_pderiv_map_frobenius`.
- `MvPolynomial.cocycle_iff_lt`, `MvPolynomial.exists_pderiv_sub_add_frobenius_mul_X_pow_pred`, `MvPolynomial.eq_frobenius_of_pderiv_sub_add_frobenius_mul_X_pow_pred`.
- `MvPolynomial.pderiv_algHom_apply`, `AlgHom.jacobian`, `AlgHom.jacobian_id`, `AlgHom.jacobian_comp`, `AlgHom.frobeniusRootExtend`, `AlgHom.frobeniusRootExtend_comp_expand`, `AlgHom.frobeniusRootExtend_comp`, `AlgHom.jacobian_eq_map_frobenius_frobeniusRootExtend`, `AlgHom.expand_jacobian_eq_jacobian_frobeniusRootExtend_pow`.
- `MvPolynomial.totalDegree_eq_zero_of_totalDegree_pow_prime_add_pderiv_pow_pred_lt`, `MvPolynomial.pderiv_eq_zero_of_totalDegree_pow_prime_add_pderiv_pow_pred_lt`, `MvPolynomial.eq_of_pow_prime_add_pderiv_pow_pred`.
- `MvPolynomial.frobeniusSubalgebra_witness_zmod_two`, `MvPolynomial.closedTwoForm_exact_witness_zmod_two`, `MvPolynomial.closedTwoForm_nonexact_witness_zmod_two`, `MvPolynomial.closedTwoForm_nonclosed_witness_zmod_two`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Commuting Noncommutative Evaluation, Affine Automorphisms, and Coordinate Slices

`PaperLib.Algebra.MvPolynomial.CommutingEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/CommutingEval.lean) · 60 public theorems · 5 definitions · 694 lines

This module extends multivariate polynomial algebra over `Mathlib.Algebra.MvPolynomial` and `TauCeti.Algebra.MvPolynomial.Equiv` in three directions:

1. **Commuting noncommutative algebra evaluation (`MvPolynomial.aevalOfCommute`)**: given a commutative semiring `R`, a possibly noncommutative `R`-algebra `A`, and a pairwise commuting family `f : σ → A` (`∀ i j, Commute (f i) (f j)`), the subalgebra `Algebra.adjoin R (Set.range f)` is commutative (`Algebra.isMulCommutative_adjoin`), inducing a canonical `R`-algebra homomorphism `aevalOfCommute hf : MvPolynomial σ R →ₐ[R] A` sending `X i ↦ f i`. We prove its monomial and support-sum formulas via `Finset.noncommProd`, range identification, pairwise commutativity of evaluated polynomials, functoriality along `R`-algebra homomorphisms, uniqueness, agreement with `MvPolynomial.aeval` when `A` is commutative, and a concrete witness in `Matrix (Fin 2) (Fin 2) ℚ`.
2. **Coordinate affine variable automorphisms (`MvPolynomial.negVarsEquiv`, `MvPolynomial.affineVarEquiv`)**: over a commutative ring `R`, uniform variable negation `X j ↦ -X j` forms an involutive `R`-algebra automorphism `negVarsEquiv σ R` whose inverse is itself, and uniform affine changes of variables `X j ↦ (a : R) • X j + C b` (`a : Rˣ`, `b : R`) form `R`-algebra automorphisms `affineVarEquiv a b` with explicit inverse `affineVarEquiv a⁻¹ (-(a⁻¹ : R) * b)` and semidirect composition law.
3. **Coordinate specialization, lifting, and the irreducible vanishing-slice theorem (`MvPolynomial.coordSubst`, `MvPolynomial.coordLift`, `MvPolynomial.coordSubst_eq_zero_iff_X_sub_C_dvd`, `MvPolynomial.eq_C_mul_X_sub_C_of_irreducible_of_coordSubst_eq_zero`)**: for `j : Fin (d + 1)` and `a : R`, substituting `X j ↦ C a` while shifting the remaining coordinates along `j.succAbove` yields an `R`-algebra retraction `coordSubst j a` of the injective lifting map `coordLift j`. Identifying `coordSubst j a` with univariate evaluation via `MvPolynomial.finSuccEquiv'`, we prove over any commutative ring `R` that `coordSubst j a P = 0 ↔ (X j - C a) ∣ P`, deduce over any field `K` that every irreducible polynomial vanishing on `X j = a` is a nonzero scalar multiple of `X j - C a`, and record non-vacuity and sharpness witnesses in `MvPolynomial (Fin 2) ℂ`.

**Main declarations**

- `MvPolynomial.aevalOfCommute`, `MvPolynomial.aevalOfCommute_X`, `MvPolynomial.aevalOfCommute_C`, `MvPolynomial.aevalOfCommute_monomial`, `MvPolynomial.aevalOfCommute_eq_sum`, `MvPolynomial.range_aevalOfCommute`, `MvPolynomial.commute_aevalOfCommute`, `MvPolynomial.algHom_comp_aevalOfCommute`, `MvPolynomial.commute_algHom_X`, `MvPolynomial.aevalOfCommute_unique`, `MvPolynomial.aevalOfCommute_comp_X`, `MvPolynomial.aevalOfCommute_eq_aeval`: commuting noncommutative algebra evaluation.
- `MvPolynomial.negVarsEquiv`, `MvPolynomial.negVarsEquiv_symm`, `MvPolynomial.negVarsEquiv_X`, `MvPolynomial.negVarsEquiv_C`, `MvPolynomial.negVarsEquiv_monomial`, `MvPolynomial.affineVarEquiv`, `MvPolynomial.affineVarEquiv_X`, `MvPolynomial.affineVarEquiv_C`, `MvPolynomial.affineVarEquiv_symm`, `MvPolynomial.affineVarEquiv_trans`: uniform negation and affine variable automorphisms.
- `MvPolynomial.coordSubst`, `MvPolynomial.coordLift`, `MvPolynomial.coordSubst_comp_coordLift`, `MvPolynomial.coordLift_injective`, `MvPolynomial.eval_coordSubst`, `MvPolynomial.eval_coordLift`, `MvPolynomial.not_isUnit_X_sub_C`, `MvPolynomial.coordSubst_eq_zero_iff_X_sub_C_dvd`, `MvPolynomial.irreducible_X_sub_C`, `MvPolynomial.eq_C_mul_X_sub_C_of_irreducible_of_coordSubst_eq_zero`, `MvPolynomial.irreducible_and_coordSubst_eq_zero_iff`: coordinate slicing and vanishing-slice characterization.
- `MvPolynomial.exists_not_commute_matrix_fin_two_rat`, `MvPolynomial.aevalOfCommute_matrix_fin_two_rat_witness`, `MvPolynomial.irreducible_vanishing_slice_complex_witness`, `MvPolynomial.reducible_vanishing_slice_complex_witness`: noncommutative and sharpness witnesses.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*


### Complete Homogeneous Symmetric Evaluations, Wronski--Newton Identities, and Euler Expansions

`PaperLib.Algebra.MvPolynomial.CompleteSymmetricEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/CompleteSymmetricEuler.lean) · 92 public theorems · 27 definitions · 1,433 lines

This module develops elementary, complete homogeneous, and power-sum symmetric evaluations on arbitrary rank-$n$ tuples $\alpha : \mathrm{Fin}\,n \to R$, establishes the Wronski--Euler formal power-series inversion, Toeplitz determinantal recovery formulas, and Newton power-sum recurrences, and identifies prime-power Dirichlet coefficients of unramified $\mathrm{GL}_n$ local Euler factors with complete homogeneous and single-row Schur evaluations.

**Main definitions**

- `PaperLib.Algebra.SymmetricFunctions.elemSymmEval`, `PaperLib.Algebra.SymmetricFunctions.completeHomogEval`, `PaperLib.Algebra.SymmetricFunctions.completeHomogRec`, `PaperLib.Algebra.SymmetricFunctions.powerSumEval`, `PaperLib.Algebra.SymmetricFunctions.eulerReciprocalSeries`, `PaperLib.Algebra.SymmetricFunctions.completeHomogSeries`: tuple symmetric evaluations, variable-peeling recurrences, and formal generating series.
- `PaperLib.Algebra.SymmetricFunctions.UnramifiedSatakeParameter`, `PaperLib.Algebra.SymmetricFunctions.UnramifiedSatakeParameter.localEulerSeries`, `PaperLib.Algebra.SymmetricFunctions.UnramifiedSatakeParameter.primePowerCoeff`, `PaperLib.Algebra.SymmetricFunctions.UnramifiedSatakeParameter.contragredient`, `PaperLib.Algebra.SymmetricFunctions.UnramifiedSatakeParameter.rankinSelbergTensor`: unramified $\mathrm{GL}_n$ Satake parameters, local Euler series, and tensor products.

**Main results**

- `PaperLib.Algebra.SymmetricFunctions.eulerReciprocalSeries_mul_completeHomogSeries`, `PaperLib.Algebra.SymmetricFunctions.det_elemToCompleteToeplitz`, `PaperLib.Algebra.SymmetricFunctions.det_completeToElemToeplitz`, `PaperLib.Algebra.SymmetricFunctions.newton_mul_elemSymmEval`, `PaperLib.Algebra.SymmetricFunctions.newton_mul_completeHomogEval`, `PaperLib.Algebra.SymmetricFunctions.eulerReciprocalSeries_eq_iff_forall_completeHomogEval_le`: Euler inversion, Toeplitz recovery, Newton recurrences, and bounded-degree determination.
- `PaperLib.Algebra.SymmetricFunctions.UnramifiedSatakeParameter.shimura_rankinSelberg_fin_two`: single-row Schur identification, Cauchy--Shimura series, and degree-truncation sharpness.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Multivariate Content Ideals, Dedekind–Mertens Theorem, Gauss's Lemma, and McCoy's Theorem

`PaperLib.Algebra.MvPolynomial.Content` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/Content.lean) · 87 public theorems · 3 definitions · 724 lines

This module develops the multiplicative ideal theory, GCD content theory, and zero-divisor characterizations of `MvPolynomial σ R` by combining Coquand's constructive univariate Dedekind–Mertens equality (`PaperLib.RingTheory.MultiplicativeIdeal.DedekindMertens`) with Kronecker's weight-separating substitution (`TauCeti.RingTheory.MvPolynomial.Kronecker`).

**Main declarations**

- `MvPolynomial.contentIdeal`, `MvPolynomial.IsPrimitive`, `MvPolynomial.content`: content ideal, primitivity predicate, and normalized GCD content on `MvPolynomial σ R`.
- `MvPolynomial.contentIdeal_le_iff`, `MvPolynomial.contentIdeal_map`, `MvPolynomial.contentIdeal_rename_le`, `MvPolynomial.contentIdeal_rename_of_injective`, `MvPolynomial.contentIdeal_toMvPolynomial`, `MvPolynomial.contentIdeal_aeval_X`, `MvPolynomial.contentIdeal_eq_top_iff`: algebraic calculus and functoriality of `contentIdeal`.
- `MvPolynomial.contentIdeal_aeval_X_pow_eq`, `MvPolynomial.exists_contentIdeal_pow_succ_mul_eq`, `MvPolynomial.radical_contentIdeal_mul`, `MvPolynomial.contentIdeal_mul_of_cancel`, `MvPolynomial.contentIdeal_mul_eq_top_iff`: Kronecker reduction, multivariate Dedekind–Mertens, and content-ideal Gauss lemmas.
- `MvPolynomial.content_aeval_X_pow_eq`, `MvPolynomial.associated_content_mul`, `MvPolynomial.content_mul`, `MvPolynomial.isPrimitive_mul_iff`: Kronecker GCD preservation and multivariate Gauss lemma over normalized GCD domains.
- `MvPolynomial.tfae_exists_ne_zero_mul_eq_zero`, `MvPolynomial.mem_nonZeroDivisors_iff_smul`, `MvPolynomial.mem_nonZeroDivisors_iff_annihilator_contentIdeal_eq_bot`: McCoy's theorem.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Heinzer & Huneke 1998](https://doi.org/10.1090/s0002-9939-98-04165-3), *The Dedekind-Mertens Lemma and the contents of polynomials*; [Bruns & Guerrieri 1999](https://doi.org/10.1090/s0002-9939-99-04535-9), *The Dedekind-Mertens formula and determinantal rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*


### Generalized Multivariate Dickson Polynomials of the Second Kind

`PaperLib.Algebra.MvPolynomial.DicksonTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/DicksonTwo.lean) · 14 public theorems · 2 definitions · 319 lines

This module defines the multivariate generalized Dickson polynomials of the second kind `MvPolynomial.dicksonTwo k n R : MvPolynomial (Fin k) R` as weighted multinomial sums over `MvPolynomial.weightedTuples k n`, establishes their basic API, proves their ordinary generating function as the power-series inverse of `1 - ∑ r, β r * X ^ (r + 1)` over any commutative ring, and specializes `k = 2` to Mathlib's `Polynomial.dickson 2 a n` and `Polynomial.Chebyshev.S`.

**Main declarations**

- `MvPolynomial.weightedTuples`: finset of `k`-tuples `a : Fin k → ℕ` of total weight `∑ r : Fin k, (r.1 + 1) * a r = w`.
- `MvPolynomial.dicksonTwo`: the multivariate Dickson polynomial of the second kind of weight `n` in `k` variables.
- `MvPolynomial.one_sub_sum_mul_mk_eval_dicksonTwo`: generating series identity `(1 - ∑ r, C (β r) * X ^ (r + 1)) * mk (fun n ↦ eval β (dicksonTwo k n R)) = 1`.
- `MvPolynomial.mk_eval_dicksonTwo_eq_invOfUnit`, `MvPolynomial.mk_eval_dicksonTwo_eq_inv`: closed power-series inverse formulas.
- `MvPolynomial.eval_pair_dicksonTwo_eq_dickson_two`, `MvPolynomial.eval_pair_one_neg_one_dicksonTwo_eq_chebyshev_S`: univariate specializations at `k = 2` to Dickson polynomials of the second kind and Chebyshev `S` polynomials.

**Sources**: [Lidl, Mullen & Turnwald 1993](https://openalex.org/W7018247461), *Dickson polynomials*; [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*; [Hou, Mullen, Sellers & Yucas 2009](https://doi.org/10.1016/j.ffa.2009.06.004), *Reversed Dickson polynomials over finite fields*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*


### Differential Polynomials, Variational Derivatives, and Hydrodynamic Brackets

`PaperLib.Algebra.MvPolynomial.DifferentialVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/DifferentialVariational.lean) · 63 public theorems · 11 definitions · 1,314 lines

Flags: 1 formalization caveat

This module develops the formal variational calculus on the algebra of differential polynomials `MvPolynomial (ι × ℕ) R`, where the indeterminate `X (α, p)` represents the `p`-th formal derivative $u_\alpha^{(p)}$ of a field component indexed by `α : ι`.

**Main declarations**

- `PaperLib.MvPolynomial.jetDeriv`, `PaperLib.MvPolynomial.jetDeriv_def`, `PaperLib.MvPolynomial.jetDeriv_X`, `PaperLib.MvPolynomial.jetDeriv_C`, `PaperLib.MvPolynomial.jetDeriv_mul`, `PaperLib.MvPolynomial.jetDeriv_pow`, `PaperLib.MvPolynomial.jetDeriv_monomial`: the total jet derivation on `MvPolynomial (ι × ℕ) R`.
- `PaperLib.MvPolynomial.pderiv_zero_jetDeriv`, `PaperLib.MvPolynomial.pderiv_succ_jetDeriv`: commutation identities between `pderiv` and `jetDeriv`.
- `PaperLib.MvPolynomial.diffDegree`, `PaperLib.MvPolynomial.diffDegree_def`, `PaperLib.MvPolynomial.diffDegree_zero`, `PaperLib.MvPolynomial.diffDegree_single`, `PaperLib.MvPolynomial.diffDegree_add`, `PaperLib.MvPolynomial.conformalWeight`, `PaperLib.MvPolynomial.conformalWeight_def`, `PaperLib.MvPolynomial.conformalWeight_zero`, `PaperLib.MvPolynomial.conformalWeight_single`, `PaperLib.MvPolynomial.conformalWeight_add`, `PaperLib.MvPolynomial.conformalWeight_eq_diffDegree_add_degree`, `PaperLib.MvPolynomial.jetOrder`, `PaperLib.MvPolynomial.jetOrder_def`, `PaperLib.MvPolynomial.pderiv_eq_zero_of_jetOrder_lt`, `PaperLib.MvPolynomial.jetDeriv_isHomogeneous`, `PaperLib.MvPolynomial.jetDeriv_homogeneousComponent`: differential gradings, jet order, and homogeneity.
- `PaperLib.MvPolynomial.jetDeriv_eq_zero_iff`, `PaperLib.MvPolynomial.ker_jetDeriv_eq_range_C`: kernel of `jetDeriv` over commutative `ℚ`-algebras.
- `PaperLib.MvPolynomial.iter_jetDeriv_mul_sub_eq_jetDeriv`, `PaperLib.MvPolynomial.iter_jetDeriv_mul_sub_mem_range_jetDeriv`: integration by parts.
- `PaperLib.MvPolynomial.variationalDeriv`, `PaperLib.MvPolynomial.variationalDeriv_def`, `PaperLib.MvPolynomial.variationalDeriv_eq_sum_of_jetOrder_le`, `PaperLib.MvPolynomial.variationalDeriv_eq_finsum`, `PaperLib.MvPolynomial.variationalDeriv_C`, `PaperLib.MvPolynomial.variationalDeriv_X`, `PaperLib.MvPolynomial.variationalDeriv_jetDeriv`, `PaperLib.MvPolynomial.variationalDeriv_homogeneousComponent`: the Euler–Lagrange variational derivative.
- `PaperLib.MvPolynomial.eulerScalingOp`, `PaperLib.MvPolynomial.eulerScalingOp_def`, `PaperLib.MvPolynomial.eulerScalingOp_X`, `PaperLib.MvPolynomial.eulerScalingOp_of_isHomogeneous`, `PaperLib.MvPolynomial.eulerScalingOp_sub_sum_variationalDeriv_mem_range_jetDeriv`, `PaperLib.MvPolynomial.forall_variationalDeriv_eq_zero_iff`: Euler scaling homotopy and exactness of the Euler–Lagrange complex.
- `PaperLib.MvPolynomial.LocalFunctional`, `PaperLib.MvPolynomial.localFunctionalMk`, `PaperLib.MvPolynomial.localFunctionalMk_def`, `PaperLib.MvPolynomial.variationalDerivLocal`, `PaperLib.MvPolynomial.variationalDerivLocal_mk`, `PaperLib.MvPolynomial.hydrodynamicBracket`, `PaperLib.MvPolynomial.hydrodynamicBracket_mk`, `PaperLib.MvPolynomial.hydrodynamicDeriv`, `PaperLib.MvPolynomial.hydrodynamicDeriv_X`, `PaperLib.MvPolynomial.localFunctionalMk_hydrodynamicDeriv`, `PaperLib.MvPolynomial.hydrodynamicBracket_skew`, `PaperLib.MvPolynomial.hydrodynamicBracket_self`: local functionals and the hydrodynamic bracket.
- `PaperLib.MvPolynomial.jetDeriv_X_zero_ne_zero_rat`, `PaperLib.MvPolynomial.variationalDeriv_X_sq_ne_zero_rat`, `PaperLib.MvPolynomial.localFunctionalMk_X_zero_ne_zero_rat`, `PaperLib.MvPolynomial.hydrodynamicBracket_ne_zero_rat`, `PaperLib.MvPolynomial.variationalDeriv_X_one_eq_zero_rat`, `PaperLib.MvPolynomial.localFunctionalMk_X_one_eq_zero_rat`: non-vacuity and sharpness witnesses over `ℚ`.

**Sources**: [Olver 1993](https://doi.org/10.1007/978-1-4612-4350-2), *Applications of Lie Groups to Differential Equations*; [Faddeev & Takhtajan 1987](https://doi.org/10.1007/978-3-540-69969-9), *Hamiltonian Methods in the Theory of Solitons*; [Dubrovin & Novikov 1989](https://doi.org/10.1070/rm1989v044n06abeh002300), *Hydrodynamics of weakly deformed soliton lattices. Differential geometry and Hamiltonian theory*; [Barakat, De Sole & Kac 2009](https://doi.org/10.1007/s11537-009-0932-y), *Poisson vertex algebras in the theory of Hamiltonian equations*; [Gel'fand, Manin & Shubin 1976](https://doi.org/10.1007/bf01076026), *Poisson brackets and the kernel of the variational derivative in the formal calculus of variations*


### Explicit Girard--Waring Partition Formula for Symmetric Power Sums

`PaperLib.Algebra.MvPolynomial.GirardWaring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/GirardWaring.lean) · 13 public theorems · 3 definitions · 958 lines

This module proves the explicit multivariable Girard--Waring (Girard--Newton) formula expressing each symmetric power sum `MvPolynomial.psum σ R k` (`1 ≤ k`) as a polynomial in the elementary symmetric polynomials `MvPolynomial.esymm σ R l` (`1 ≤ l ≤ k`), indexed by integer partition multiplicity tuples `(p₁, ..., pₖ)` satisfying `∑ l ∈ Icc 1 k, l * p l = k`.

**Main definitions**

- `PaperLib.Finset.waringTuplesUpTo`, `PaperLib.Finset.waringTuples`: finite sets of partition multiplicity tuples `p : ℕ →₀ ℕ` supported in `Icc 1 r` (resp. `Icc 1 k`) with `∑ l, l * p l = k`.
- `PaperLib.Nat.waringPartitionCoeff`: integer partition coefficient equal to `k * (∑ p_l - 1)! / ∏ p_l!`.

**Main results**

- `PaperLib.Nat.waringPartitionCoeff_mul_prod_factorial`: factorial specification `(∏ l ∈ Icc 1 k, (p l)!) * waringPartitionCoeff k p = k * (∑ l ∈ Icc 1 k, p l - 1)!`.
- `PaperLib.MvPolynomial.psum_eq_sum_waringTuples`: division-free Girard--Waring identity over any commutative ring `R`.
- `PaperLib.MvPolynomial.psum_eq_sum_waringTuples_rat`, `PaperLib.MvPolynomial.aeval_psum_eq_sum_waringTuples_div`, `PaperLib.Finset.sum_pow_eq_sum_waringTuples_div`: factorial-denominator forms over `ℚ`-algebras and characteristic-zero fields.

**Literature-linked results**

- *theorem, exact match* — Proves the explicit multivariable Girard–Waring partition formula for power-sum symmetric polynomials. (4 declarations; Gould 1999; Macdonald 1995)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.MvPolynomial.GirardWaring` covering the explicit multivariable Girard–Waring partition formula expressing power-sum symmetric polynomials in terms of elementary symmetric polynomials. (9 declarations; Gould 1999; Macdonald 1995; Stanley 1999)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Gould 1999](https://doi.org/10.1080/00150517.1999.12428871), *The Girard-Waring Power Sum Formulas for Symmetric Functions, and Fibonacci Sequences*


### Hasse Derivatives, Divided-Power Euler Identities, and Hasse–Schmidt Jet Homomorphisms

`PaperLib.Algebra.MvPolynomial.HasseDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/HasseDeriv.lean) · 35 public theorems · 2 definitions · 424 lines

This module extends `TauCeti.Algebra.MvPolynomial.HasseDeriv.Basic`, `TauCeti.RingTheory.MvPolynomial.HasseDeriv.Taylor`, `TauCeti.RingTheory.MvPolynomial.OrderAt`, and `TauCeti.RingTheory.MvPowerSeries.HasseDeriv.Basic` with commutation, disjoint-support additivity, total-degree and variable-support bounds, homogeneous divided-power Euler identities, and universal and pointwise Hasse–Schmidt jet homomorphisms valued in `MvPowerSeries`:

1. **Commutation, disjoint multiplicativity, degree/support bounds, and Euler identity (`MvPolynomial.hasseDeriv_comm`, `MvPolynomial.hasseDeriv_comp_of_disjoint`, `MvPolynomial.totalDegree_hasseDeriv_le`, `MvPolynomial.IsHomogeneous.sum_X_mul_hasseDeriv_single_one`)**: pairwise commutativity of all Hasse derivative operators `hasseDeriv a` and `hasseDeriv b`, exact composition `(hasseDeriv a).comp (hasseDeriv b) = hasseDeriv (a + b)` for disjointly supported multi-indices, first-order specialization `hasseDeriv (Finsupp.single i 1) P = pderiv i P`, `totalDegree`, `vars`, and `supported` preservation, and the homogeneous divided-power Euler identity over any finite superset of `P.vars`.
2. **Universal and pointwise Hasse–Taylor jet homomorphisms (`MvPolynomial.hasseJetHom`, `MvPolynomial.hasseJetAtHom`)**: the `R`-algebra homomorphisms assembling all Hasse derivatives `P ↦ (fun d ↦ hasseDeriv d P)` in `MvPowerSeries σ (MvPolynomial σ R)` and their basepoint evaluations `P ↦ (fun d ↦ eval a (hasseDeriv d P))` in `MvPowerSeries σ R`.
3. **Differential equivariance and evaluation specialization (`MvPolynomial.map_eval_hasseJetHom`, `MvPolynomial.hasseJetAtHom_eq_coe_taylor`, `MvPolynomial.hasseJetAtHom_taylor`, `MvPolynomial.hasseDeriv_hasseJetHom`, `MvPolynomial.hasseDeriv_hasseJetAtHom`)**: specialization of `hasseJetHom` along `MvPowerSeries.map (eval a)`, identification of `hasseJetAtHom a P` with the formal power series coercion of `taylor a P`, translation compatibility `hasseJetAtHom a (taylor b P) = hasseJetAtHom (a + b) P`, and Hasse–Schmidt equivariance intertwining `MvPowerSeries.hasseDeriv` with `MvPolynomial.hasseDeriv`.
4. **Counit splitting, characteristic-free faithfulness, vanishing order, and characteristic-`2` witnesses (`MvPolynomial.constantCoeff_hasseJetHom`, `MvPolynomial.hasseJetHom_injective`, `MvPolynomial.hasseJetAtHom_injective`, `MvPolynomial.le_orderAt_iff_hasseJetAtHom`, `MvPolynomial.orderAt_eq_top_iff_hasseJetAtHom_eq_zero`)**: constant-term splitting, injectivity of `hasseJetHom` over every commutative semiring and of `hasseJetAtHom a` over every commutative ring, vanishing-order characterization via `hasseJetAtHom`, and characteristic-`2` witnesses on `X 0 ^ 2 : MvPolynomial (Fin 1) (ZMod 2)` separating Hasse–Taylor jets from iterated ordinary partial derivatives.

**Main declarations**

- `MvPolynomial.hasseDeriv_comm`, `MvPolynomial.hasseDeriv_hasseDeriv_comm`, `MvPolynomial.hasseDeriv_comp_of_disjoint`, `MvPolynomial.hasseDeriv_apply_of_disjoint`: commutation and disjoint-support composition of Hasse derivatives.
- `MvPolynomial.hasseDeriv_single_one`, `MvPolynomial.totalDegree_hasseDeriv_le`, `MvPolynomial.vars_hasseDeriv_subset`, `MvPolynomial.hasseDeriv_eq_zero_of_totalDegree_lt`, `MvPolynomial.hasseDeriv_eq_zero_of_not_support_subset_vars`, `MvPolynomial.hasseDeriv_mem_supported`, `MvPolynomial.IsHomogeneous.sum_X_mul_hasseDeriv_single_one`: first-order specialization, degree/variable bounds, subalgebra stability, and homogeneous Euler identity.
- `MvPolynomial.hasseJetHom`, `MvPolynomial.hasseJetAtHom`, `MvPolynomial.coeff_hasseJetHom`, `MvPolynomial.coeff_hasseJetAtHom`, `MvPolynomial.coeff_hasseJetAtHom_eq_coeff_taylor`: universal and pointwise Hasse–Taylor jet `R`-algebra homomorphisms into `MvPowerSeries` and their coefficient formulas.
- `MvPolynomial.map_eval_hasseJetHom`, `MvPolynomial.hasseJetAtHom_eq_coe_taylor`, `MvPolynomial.hasseJetAtHom_zero`, `MvPolynomial.hasseJetAtHom_taylor`, `MvPolynomial.hasseDeriv_hasseJetHom`, `MvPolynomial.hasseDeriv_hasseJetAtHom`: evaluation specialization, Taylor shift identification, and Hasse–Schmidt differential equivariance.
- `MvPolynomial.constantCoeff_hasseJetHom`, `MvPolynomial.constantCoeff_hasseJetAtHom`, `MvPolynomial.hasseJetHom_injective`, `MvPolynomial.hasseJetAtHom_injective`, `MvPolynomial.hasseJetAtHom_eq_iff`, `MvPolynomial.le_orderAt_iff_hasseJetAtHom`, `MvPolynomial.orderAt_eq_top_iff_hasseJetAtHom_eq_zero`: constant-term counit identities, characteristic-free faithfulness, and vanishing-order characterizations.
- `MvPolynomial.iterate_pderiv_X_sq_zmod_two`, `MvPolynomial.eval_zero_X_sq_zmod_two`, `MvPolynomial.coeff_two_hasseJetAtHom_zero_X_sq_zmod_two`, `MvPolynomial.hasseJetAtHom_zero_X_sq_zmod_two_ne_zero`, `MvPolynomial.orderAt_zero_X_sq_zmod_two`: characteristic-`2` witnesses separating Hasse–Taylor jets from ordinary iterated partial derivatives.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*


### Pointwise Linearization and Hasse–Taylor Quadratic Potentials

`PaperLib.Algebra.MvPolynomial.HessianGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/HessianGraph.lean) · 39 public theorems · 3 definitions · 864 lines

Linearizing a polynomial covector field `F : σ → MvPolynomial σ R` at a basepoint `x : σ → R` produces an `R`-bilinear form `PaperLib.MvPolynomial.jacobianBilin F x` on `σ → R` whose cotangent graph lies in `(σ → R) × Module.Dual R (σ → R)`. Naive second-order Taylor potentials require `2` to be invertible in `R`; replacing iterated partial derivatives by second-order divided-power Hasse derivatives (`MvPolynomial.hasseDeriv`) eliminates all denominators and yields a canonical quadratic form `PaperLib.MvPolynomial.hasseTaylorQuadPotential Φ x` in arbitrary characteristic whose polar bilinear form is `PaperLib.MvPolynomial.jacobianBilin (PaperLib.MvPolynomial.gradient Φ) x`.

**Main declarations**

- `PaperLib.MvPolynomial.jacobianBilin`: evaluated Jacobian bilinear form `(u, v) ↦ ∑ i, ∑ j, u i * v j * eval x (pderiv j (F i))` on `σ → R` at `x : σ → R`.
- `PaperLib.MvPolynomial.degreeTwoMultiIndices`: `Finset (σ →₀ ℕ)` of all multi-indices of total degree `2` on `[Fintype σ]`, characterized without `[DecidableEq σ]` by `mem_degreeTwoMultiIndices_iff`.
- `PaperLib.MvPolynomial.hasseTaylorQuadPotential`: second-order Hasse–Taylor quadratic form `u ↦ ∑ d ∈ degreeTwoMultiIndices σ, eval x (hasseDeriv d Φ) * ∏ i, u i ^ d i` on `σ → R`.
- `PaperLib.MvPolynomial.eq_zero_of_forall_eval_eq_zero`: identity principle for multivariate polynomials over infinite integral domains.
- `PaperLib.MvPolynomial.isSymm_jacobianBilin_iff`, `PaperLib.MvPolynomial.IsLagrangianField.isSymm_jacobianBilin`, `PaperLib.MvPolynomial.IsLagrangianField.isLagrangian_graph_jacobianBilin`, `PaperLib.MvPolynomial.isLagrangianField_iff_forall_isLagrangian_graph_jacobianBilin`: pointwise symmetry and cotangent-graph Lagrangian criteria for polynomial vector fields.
- `PaperLib.MvPolynomial.polarBilin_hasseTaylorQuadPotential`, `PaperLib.MvPolynomial.potentialGraph_hasseTaylorQuadPotential`, `PaperLib.MvPolynomial.IsPotentialFor.isQuadraticPotentialFor_hasseTaylorQuadPotential`, `PaperLib.MvPolynomial.IsPotentialLagrangianField.hasQuadraticPotential_jacobianBilin`, `PaperLib.MvPolynomial.IsPotentialLagrangianField.isPotentialLagrangian_graph_jacobianBilin`: exact polarization identity `(hasseTaylorQuadPotential Φ x).polarBilin = jacobianBilin (gradient Φ) x` and potential Lagrangianity of linearized gradients in arbitrary characteristic.
- `PaperLib.MvPolynomial.isLagrangianField_and_not_isPotentialLagrangian_fin_one_int`, `PaperLib.MvPolynomial.not_isLagrangianField_and_forall_isLagrangian_finiteField`, `PaperLib.MvPolynomial.not_isPotentialLagrangianField_and_isPotentialLagrangian_odd_char`: arithmetic (`ℤ`), finite-field (`𝔽_q`), and odd-characteristic (`p ≥ 3`) obstruction and sharpness examples.

**Sources**: [Weinstein 1971](https://doi.org/10.1016/0001-8708(71)90020-x), *Symplectic manifolds and their Lagrangian submanifolds*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Variable Renaming for Homogeneous and Weighted-Homogeneous Multivariate Polynomials

`PaperLib.Algebra.MvPolynomial.HomogeneousRename` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/HomogeneousRename.lean) · 14 public theorems · 0 definitions · 331 lines

This module develops variable-renaming preservation, reflection, component equivariance, and degree bounds for weighted-homogeneous and standard homogeneous multivariate polynomials over arbitrary commutative semirings `R`, index types `σ, τ`, and additive commutative weight monoids `M`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.MvPolynomial.isWeightedHomogeneous_rename`, `PaperLib.MvPolynomial.isWeightedHomogeneous_rename_of_weight_eq`, `PaperLib.MvPolynomial.isWeightedHomogeneous_rename_iff`, `PaperLib.MvPolynomial.isWeightedHomogeneous_renameEquiv_iff`, `PaperLib.MvPolynomial.rename_mem_weightedHomogeneousSubmodule`, `PaperLib.MvPolynomial.rename_mem_weightedHomogeneousSubmodule_iff`: weighted homogeneity and weighted homogeneous submodule invariance under variable renaming.
- `PaperLib.MvPolynomial.rename_weightedHomogeneousComponent`, `PaperLib.MvPolynomial.weightedTotalDegree_rename_le`, `PaperLib.MvPolynomial.weightedTotalDegree_rename_eq_of_injective`: equivariance of weighted homogeneous components and weighted total-degree bounds under renaming.
- `PaperLib.MvPolynomial.isHomogeneous_rename`, `PaperLib.MvPolynomial.isHomogeneous_rename_iff`, `PaperLib.MvPolynomial.isHomogeneous_renameEquiv_iff`, `PaperLib.MvPolynomial.rename_mem_homogeneousSubmodule`, `PaperLib.MvPolynomial.rename_mem_homogeneousSubmodule_iff`: standard homogeneity and homogeneous submodule invariance under variable renaming.

**Literature-linked results**

- *theorem, close match* — Preservation, reflection, component equivariance, and degree bounds for weighted and standard homogeneity under variable renaming. (14 declarations; Eisenbud 1995; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*


### Jacobi--Trudi Determinants, Pieri Recursions, and Casselman--Shalika Whittaker Tables

`PaperLib.Algebra.MvPolynomial.JacobiTrudiRecursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/JacobiTrudiRecursion.lean) · 48 public theorems · 19 definitions · 1,286 lines

This module establishes combinatorial Schur evaluations on arbitrary rank-$n$ tuples over commutative semirings and commutative rings, proves the Jacobi--Trudi and dual Jacobi--Trudi determinant identities together with straightening anti-symmetry and single-row, single-column, two-row, and hook specializations, proves the horizontal-strip and vertical-strip Pieri multiplication rules and existence/uniqueness of universal integral polynomials in $(h_1, \dots, h_{|\mu|})$, and develops unramified $\mathrm{GL}_n$ Casselman--Shalika spherical Whittaker evaluations, Pieri--Hecke recursions, and full Whittaker table determination from the local Euler factor $L_{\mathrm{loc}}(X, A)$.

**Main definitions**

- `PaperLib.Algebra.SymmetricFunctions.schurDiagramEval`, `PaperLib.Algebra.SymmetricFunctions.schurPartitionEval`, `PaperLib.Algebra.SymmetricFunctions.jacobiTrudiMatrix`, `PaperLib.Algebra.SymmetricFunctions.jacobiTrudiDiagramMatrix`, `PaperLib.Algebra.SymmetricFunctions.dualJacobiTrudiDiagramMatrix`: combinatorial Schur evaluations and Jacobi--Trudi / dual Jacobi--Trudi matrices.
- `PaperLib.Algebra.SymmetricFunctions.IsHorizStrip`, `PaperLib.Algebra.SymmetricFunctions.IsVertStrip`, `PaperLib.Algebra.SymmetricFunctions.universalSchurInCompletePoly`: horizontal/vertical strips and universal Schur polynomials in complete homogeneous generators.
- `PaperLib.Algebra.SymmetricFunctions.IsDominantCoweight`, `PaperLib.Algebra.SymmetricFunctions.twoRhoPairing`, `PaperLib.Algebra.SymmetricFunctions.rationalSchurEval`, `PaperLib.Algebra.SymmetricFunctions.casselmanShalikaWhittaker`: dominant coweights, Weyl $2\rho$-pairings, rational Schur characters, and spherical Whittaker functions.

**Main results**

- `PaperLib.Algebra.SymmetricFunctions.schurDiagramEval_eq_det_jacobiTrudi`, `PaperLib.Algebra.SymmetricFunctions.schurEval_eq_jacobiTrudiDet`, `PaperLib.Algebra.SymmetricFunctions.schurDiagramEval_eq_det_dualJacobiTrudi`, `PaperLib.Algebra.SymmetricFunctions.schurDiagramEval_twoRow_eq`, `PaperLib.Algebra.SymmetricFunctions.schurDiagramEval_hook_eq`: Jacobi--Trudi identities and two-row / hook formulas.
- `PaperLib.Algebra.SymmetricFunctions.schurDiagramEval_mul_completeHomogEval`, `PaperLib.Algebra.SymmetricFunctions.schurDiagramEval_mul_elemSymmEval`, `PaperLib.Algebra.SymmetricFunctions.aeval_universalSchurInCompletePoly`, `PaperLib.Algebra.SymmetricFunctions.eq_universalSchurInCompletePoly_of_forall_eval`: horizontal/vertical Pieri rules and unique universal polynomiality in $(h_1, \dots, h_{|\mu|})$.
- `PaperLib.Algebra.SymmetricFunctions.casselmanShalikaWhittaker_mul_primePowerCoeff_eq_sum`, `PaperLib.Algebra.SymmetricFunctions.localEulerSeries_eq_iff_forall_casselmanShalikaWhittaker`: Pieri--Hecke recursion and Euler determination of spherical Whittaker tables.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Casselman & Shalika 1980](https://openalex.org/W93116817), *The unramified principal series of p-adic groups. II. The Whittaker function*


### Multivariate Low-Degree Extensions, Affine Line Restrictions, and Schwartz–Zippel Bounds

`PaperLib.Algebra.MvPolynomial.LowDegreeExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/LowDegreeExtension.lean) · 79 public theorems · 9 definitions · 998 lines

Flags: 1 formalization caveat

This module develops multivariate Lagrange interpolation on uniform product grids `e(Fin (d + 1))^m` over an arbitrary field `F`, the resulting low-degree extension (`PaperLib.MvPolynomial.lowDegreeExtension`), linear combinations of low-degree extensions (`PaperLib.MvPolynomial.linearCombLDE`), univariate restrictions along affine lines (`PaperLib.MvPolynomial.restrictToLineHom` and `PaperLib.MvPolynomial.restrictToLine`), and Schwartz–Zippel agreement bounds (`PaperLib.MvPolynomial.schwartz_zippel_lowDegreeExtension` and `PaperLib.MvPolynomial.card_filter_eval_eq_le_of_natDegree_le`).

**Main definitions**

- `PaperLib.MvPolynomial.gridPoint`: product grid point in `Fin m → F` indexed by `Fin m → Fin (d + 1)` via an embedding `e : Fin (d + 1) ↪ F`.
- `PaperLib.MvPolynomial.lagrangeBasis`: tensor-product multivariate Lagrange basis polynomial on the product grid `e(Fin (d + 1))^m`.
- `PaperLib.MvPolynomial.HasIndivDegree`: predicate stating that a polynomial in `MvPolynomial (Fin m) R` has individual degree at most `d` in every coordinate.
- `PaperLib.MvPolynomial.lowDegreeExtension`: explicit basis expansion of the multivariate low-degree extension of a grid table `f : (Fin m → Fin (d + 1)) → F`.
- `PaperLib.MvPolynomial.linearCombLDE`: finite `F`-linear combination of low-degree extensions on a shared product grid.
- `PaperLib.MvPolynomial.affineLine`, `PaperLib.MvPolynomial.lineThrough`: parametrized affine lines in `Fin m → F`.
- `PaperLib.MvPolynomial.restrictToLineHom`, `PaperLib.MvPolynomial.restrictToLine`: univariate polynomial restriction of an `m`-variate polynomial along an affine line.

**Main results**

- `PaperLib.MvPolynomial.gridPoint_injective`, `PaperLib.MvPolynomial.gridPoint_inj`: injectivity of the product grid map.
- `PaperLib.MvPolynomial.eval_lagrangeBasis`, `PaperLib.MvPolynomial.eval_lagrangeBasis_gridPoint`, `PaperLib.MvPolynomial.degreeOf_lagrangeBasis_le`, `PaperLib.MvPolynomial.totalDegree_lagrangeBasis_le`, `PaperLib.MvPolynomial.sum_lagrangeBasis`: evaluation, Kronecker-delta interpolation, degree bounds, and partition of unity for `lagrangeBasis`.
- `PaperLib.MvPolynomial.hasIndivDegree_iff`, `PaperLib.MvPolynomial.hasIndivDegree_iff_mem_restrictDegree`: characterizations of `HasIndivDegree` and equivalence with Mathlib's `MvPolynomial.restrictDegree`.
- `PaperLib.MvPolynomial.eval_lowDegreeExtension_gridPoint`, `PaperLib.MvPolynomial.degreeOf_lowDegreeExtension_le`, `PaperLib.MvPolynomial.hasIndivDegree_lowDegreeExtension`, `PaperLib.MvPolynomial.totalDegree_lowDegreeExtension_le`, `PaperLib.MvPolynomial.lowDegreeExtension_const`, `PaperLib.MvPolynomial.lowDegreeExtension_sum`, `PaperLib.MvPolynomial.lowDegreeExtension_eq_cartesianLagrange`: interpolation, degree bounds, linearity, and equivalence with `PaperLib.MvPolynomial.cartesianLagrange`.
- `PaperLib.MvPolynomial.eq_zero_of_degreeOf_le_of_eval_gridPoint_eq_zero`, `PaperLib.MvPolynomial.eq_lowDegreeExtension_of_degreeOf_le`, `PaperLib.MvPolynomial.eq_lowDegreeExtension_of_hasIndivDegree`, `PaperLib.MvPolynomial.lowDegreeExtension_injective`: grid vanishing, uniqueness, and injectivity of `lowDegreeExtension`.
- `PaperLib.MvPolynomial.linearCombLDE_eq_lowDegreeExtension`, `PaperLib.MvPolynomial.hasIndivDegree_linearCombLDE`: linearity and degree bounds for `linearCombLDE`.
- `PaperLib.MvPolynomial.eval_restrictToLine`, `PaperLib.MvPolynomial.natDegree_restrictToLine_le`, `PaperLib.MvPolynomial.natDegree_restrictToLine_le_of_degreeOf_le`: evaluation and degree bounds for affine line restrictions.
- `PaperLib.MvPolynomial.schwartz_zippel_lowDegreeExtension`, `PaperLib.MvPolynomial.schwartz_zippel_lowDegreeExtension_real`, `PaperLib.MvPolynomial.card_filter_eval_eq_le_of_natDegree_le`: Schwartz–Zippel agreement bounds for distinct low-degree extensions and univariate polynomials.

**Sources**: [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast Probabilistic Algorithms for Verification of Polynomial Identities*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Multilinear Polynomial Splitting, Interpolation, Surjectivity, and Orthant Non-Vanishing

`PaperLib.Algebra.MvPolynomial.MultilinearSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/MultilinearSplitting.lean) · 18 public theorems · 0 definitions · 468 lines

This module develops structural results for multilinear multivariate polynomials `PaperLib.MvPolynomial.IsMultilinear` (imported from `PaperLib.Combinatorics.BooleanFunction.MultilinearDegree`):

1. **Algebraic and substitution closure**: characterization via partial degrees `MvPolynomial.isMultilinear_iff_forall_degreeOf_le_one`, closure under scalar multiplication, negation, subtraction, products over disjoint variable sets `MvPolynomial.IsMultilinear.mul_of_disjoint_vars`, finite disjoint products, monomial variable products `MvPolynomial.isMultilinear_prod_X`, and coordinatewise affine substitution `MvPolynomial.IsMultilinear.eval₂_C_mul_X_add_C`.
2. **Variable splitting and 1D affine interpolation**: splitting any multilinear polynomial `p` on an indeterminate `i` as `p = X i * g + h` with `g, h` multilinear and free of `i` (`MvPolynomial.exists_isMultilinear_split_on_var`), variable-support descent `MvPolynomial.vars_split_right_subset_erase`, partial-derivative extraction `MvPolynomial.pderiv_eq_of_isMultilinear_split`, and linear interpolation identities `MvPolynomial.eval_update_of_isMultilinear` and `MvPolynomial.eval_update_eq_add_mul_pderiv_of_isMultilinear`.
3. **Field surjectivity and orthant non-vanishing**: every non-constant multilinear polynomial over a field is surjective onto the ground field (`MvPolynomial.exists_eval_eq_of_isMultilinear_of_not_const`), and every nonzero multilinear polynomial over a linearly ordered field takes a nonzero value in every open coordinate orthant (`MvPolynomial.exists_eval_ne_zero_of_isMultilinear_sameSign`).

**Main results**

- `MvPolynomial.isMultilinear_iff_forall_degreeOf_le_one`, `MvPolynomial.IsMultilinear.smul`, `MvPolynomial.IsMultilinear.neg`, `MvPolynomial.IsMultilinear.sub`, `MvPolynomial.IsMultilinear.mul_of_disjoint_vars`, `MvPolynomial.isMultilinear_prod_of_pairwise_disjoint_vars`, `MvPolynomial.isMultilinear_prod_X`, `MvPolynomial.IsMultilinear.eval₂_C_mul_X_add_C`.
- `MvPolynomial.exists_isMultilinear_split_on_var`, `MvPolynomial.vars_split_right_subset_erase`, `MvPolynomial.coeff_split_right`, `MvPolynomial.pderiv_eq_of_isMultilinear_split`, `MvPolynomial.eval_update_of_isMultilinear`, `MvPolynomial.eval_update_eq_add_mul_pderiv_of_isMultilinear`.
- `MvPolynomial.exists_eval_eq_of_isMultilinear_of_not_const`, `MvPolynomial.exists_eval_ne_zero_of_isMultilinear_sameSign`.
- `MvPolynomial.exists_split_X_mul_X_fin_two`, `MvPolynomial.exists_eval_ne_zero_sameSign_fin_two`.

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast Probabilistic Algorithms for Verification of Polynomial Identities*


### Extended Schwartz–Zippel Multiplicity Bounds, Prescribed-Order Interpolation, and Line Slices

`PaperLib.Algebra.MvPolynomial.MultiplicityBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/MultiplicityBounds.lean) · 46 public theorems · 1 definitions · 933 lines

This module develops multiplicity-sensitive polynomial vanishing bounds, prescribed-multiplicity polynomial interpolation, homogeneous top-degree Hasse derivative commutation, and affine-line restriction order bounds over arbitrary fields and integral domains (independent of characteristic), extending `TauCeti.Algebra.MvPolynomial.HasseDeriv.Basic`, `TauCeti.RingTheory.MvPolynomial.OrderAt`, `TauCeti.RingTheory.MvPolynomial.HasseDeriv.Grid`, `TauCeti.RingTheory.MvPolynomial.DirectionalOrder`, and `TauCeti.RingTheory.MvPolynomial.Finrank`:

1. **Univariate Taylor-order, Hasse-derivative, and coordinate-embedding bridge**: identifies `(p : PowerSeries R).order` with `p.trailingDegree`, characterizes `(n : ℕ∞) ≤ (p.taylor a : PowerSeries R).order` via Hasse derivatives over any semiring, equates `(p.taylor a : PowerSeries R).order` and `(p.taylor a).trailingDegree` with `(p.rootMultiplicity a : ℕ∞)` for `p ≠ 0` over commutative rings, and bridges coordinate embeddings `p.toMvPolynomial i` to `MvPolynomial.orderAt`.
2. **Extended Schwartz–Zippel lemma with Hasse multiplicity**: proves the Dvir–Kopparty–Saraf–Sudan bound `∑ a ∈ U^σ, f.orderAt a ≤ f.totalDegree * U.card ^ (card σ - 1)` for nonzero `f : MvPolynomial σ R` over an integral domain `R` without `[DecidableEq R]`.
3. **Multi-index dimension count and prescribed-multiplicity interpolation**: proves `Nat.card {α : Fin n →₀ ℕ // α.degree < M} = (M + n - 1).choose n` (`1 ≤ n`) and constructs nonzero polynomials of degree `≤ d` with prescribed orders `N x` across `S : Finset (σ → F)` whenever `∑ x ∈ S, (N x + card σ - 1).choose (card σ) < (d + card σ).choose (card σ)`.
4. **Homogeneous Hasse derivatives and affine-line restrictions**: commutes `homogeneousComponent` with `hasseDeriv α` under `α.degree ≤ d`, defines the affine-line restriction `R`-algebra homomorphism `lineRestriction a b`, identifies top coefficients with homogeneous evaluations at `b`, and bounds `Q.orderAt (a + t • b)` by `(lineRestriction a b Q).rootMultiplicity t`.
5. **Tightness, positive-characteristic, and degree-guard sharpness witnesses**: provides exact equality witnesses over `ℚ` and `ZMod 2` (including `(X 0 + X 1) ^ 2` in characteristic `2`), prescribed-order interpolation on `(ZMod 2)^2`, and sharpness of `α.degree ≤ d`.

**Main declarations**

- `Polynomial.order_coe_eq_trailingDegree`, `Polynomial.order_coe_taylor_eq_trailingDegree_taylor`, `Polynomial.le_order_coe_taylor_iff_forall_eval_hasseDeriv_eq_zero`, `Polynomial.le_trailingDegree_taylor_iff_forall_eval_hasseDeriv_eq_zero`, `Polynomial.trailingDegree_taylor`, `Polynomial.order_coe_taylor`, `Polynomial.toNat_order_coe_taylor`: univariate Taylor-order and root-multiplicity bridge.
- `MvPolynomial.taylor_toMvPolynomial`, `MvPolynomial.orderAt_toMvPolynomial`, `MvPolynomial.orderAt_toMvPolynomial_eq_rootMultiplicity`, `MvPolynomial.toNat_orderAt_toMvPolynomial`: univariate-to-multivariate coordinate order bridge.
- `MvPolynomial.sum_toNat_orderAt_fin_le_totalDegree_mul_pow`, `MvPolynomial.sum_orderAt_fin_le_totalDegree_mul_pow`, `MvPolynomial.sum_toNat_orderAt_le_totalDegree_mul_pow`, `MvPolynomial.sum_orderAt_le_totalDegree_mul_pow`, `MvPolynomial.sum_univ_toNat_orderAt_le_totalDegree_mul_pow`, `MvPolynomial.sum_univ_orderAt_le_totalDegree_mul_pow`: extended Schwartz–Zippel lemma.
- `MvPolynomial.natCard_degree_le`, `MvPolynomial.natCard_degree_lt`, `MvPolynomial.natCard_fin_degree_lt`, `MvPolynomial.exists_ne_zero_totalDegree_le_orderAt`, `MvPolynomial.exists_ne_zero_totalDegree_le_orderAt_fin`, `MvPolynomial.exists_ne_zero_totalDegree_le_forall_orderAt`, `MvPolynomial.exists_ne_zero_totalDegree_le_forall_orderAt_fin`: prescribed-order interpolation.
- `MvPolynomial.homogeneousComponent_hasseDeriv`, `MvPolynomial.lineRestriction`, `MvPolynomial.lineRestriction_def`, `MvPolynomial.eval_lineRestriction`, `MvPolynomial.coeff_lineRestriction`, `MvPolynomial.taylor_lineRestriction`, `MvPolynomial.natDegree_lineRestriction_le`, `MvPolynomial.coeff_lineRestriction_eq_eval_homogeneousComponent`, `MvPolynomial.coeff_lineRestriction_totalDegree`, `MvPolynomial.orderAt_add_smul_le_trailingDegree_taylor_lineRestriction`, `MvPolynomial.orderAt_add_smul_le_rootMultiplicity_lineRestriction`, `MvPolynomial.toNat_orderAt_add_smul_le_rootMultiplicity_lineRestriction`, `MvPolynomial.sum_toNat_orderAt_add_smul_le_totalDegree`, `MvPolynomial.sum_orderAt_add_smul_le_totalDegree`, `MvPolynomial.lineRestriction_eq_zero_of_totalDegree_lt_sum_orderAt`: homogeneous Hasse derivatives and affine-line restriction vanishing bounds.
- `MvPolynomial.sum_toNat_orderAt_fin_eq_X_zero_sq_rat`, `MvPolynomial.sum_toNat_orderAt_fin_eq_add_sq_zmod_two`, `MvPolynomial.exists_ne_zero_totalDegree_le_orderAt_zmod_two_witness`, `MvPolynomial.homogeneousComponent_hasseDeriv_lt_counterexample`: sharpness witnesses.

**Sources**: [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast Probabilistic Algorithms for Verification of Polynomial Identities*


### Multiplicity-Free Multivariate Polynomials

`PaperLib.Algebra.MvPolynomial.MultiplicityFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/MultiplicityFree.lean) · 42 public theorems · 1 definitions · 547 lines

A multivariate polynomial `f : MvPolynomial σ R` over a commutative semiring `R` is *multiplicity-free* (`MvPolynomial.IsMultiplicityFree f`) if every monomial coefficient `f.coeff d` equals `0` or `1`, equivalently if `f.coeff d = 1` for every exponent `d ∈ f.support`, or equivalently if `f` equals the unweighted sum `∑ d ∈ f.support, monomial d 1`.

**Main declarations**

- `MvPolynomial.IsMultiplicityFree`, `MvPolynomial.isMultiplicityFree_def`, `MvPolynomial.isMultiplicityFree_iff`, `MvPolynomial.IsMultiplicityFree.coeff_eq_zero_or_one`, `MvPolynomial.IsMultiplicityFree.coeff_eq_one_of_mem_support`, `MvPolynomial.isMultiplicityFree_iff_forall_mem_support`, `MvPolynomial.isMultiplicityFree_iff_eq_sum_support`, `MvPolynomial.isMultiplicityFree_iff_forall_equivFunOnFinite`: core predicate and equivalent characterizations.
- `MvPolynomial.isMultiplicityFree_of_subsingleton`, `MvPolynomial.isMultiplicityFree_zero`, `MvPolynomial.isMultiplicityFree_one`, `MvPolynomial.isMultiplicityFree_C_iff`, `MvPolynomial.isMultiplicityFree_X`, `MvPolynomial.isMultiplicityFree_X_pow`, `MvPolynomial.isMultiplicityFree_monomial_iff`, `MvPolynomial.isMultiplicityFree_monomial_one`, `MvPolynomial.isMultiplicityFree_prod_X_pow`, `MvPolynomial.isMultiplicityFree_prod_univ_X_pow`: basic multiplicity-free polynomials.
- `MvPolynomial.isMultiplicityFree_monomial_one_mul_iff`, `MvPolynomial.isMultiplicityFree_mul_monomial_one_iff`, `MvPolynomial.isMultiplicityFree_X_mul_iff`, `MvPolynomial.isMultiplicityFree_mul_X_iff`, `MvPolynomial.isMultiplicityFree_X_pow_mul_iff`, `MvPolynomial.isMultiplicityFree_mul_X_pow_iff`, `MvPolynomial.isMultiplicityFree_prod_X_pow_mul_iff`, `MvPolynomial.isMultiplicityFree_mul_prod_X_pow_iff`, `MvPolynomial.isMultiplicityFree_prod_univ_X_pow_mul_iff`, `MvPolynomial.isMultiplicityFree_mul_prod_univ_X_pow_iff`: invariance under monic monomial multiplication.
- `MvPolynomial.IsMultiplicityFree.map`, `MvPolynomial.isMultiplicityFree_map_iff_of_injective`, `MvPolynomial.IsMultiplicityFree.rename_of_injective`, `MvPolynomial.isMultiplicityFree_rename_iff_of_injective`, `MvPolynomial.isMultiplicityFree_renameEquiv_iff`: functoriality under scalar maps and variable renamings.
- `MvPolynomial.isMultiplicityFree_add_of_disjoint_support`, `MvPolynomial.isMultiplicityFree_sum_of_pairwise_disjoint_support`, `MvPolynomial.IsMultiplicityFree.mul_of_disjoint_vars`, `MvPolynomial.isMultiplicityFree_sum_monomial_one_of_injOn`, `MvPolynomial.isMultiplicityFree_sum_monomial_one_iff`: disjoint-support sums, disjoint-variable products, and monic monomial sums.
- `MvPolynomial.isMultiplicityFree_X_add_X_of_ne`, `MvPolynomial.not_isMultiplicityFree_two_mul_X`, `MvPolynomial.isMultiplicityFree_two_mul_X_zmod_two`, `MvPolynomial.isMultiplicityFree_sum_monomial_one_non_injOn_zmod_two`, `MvPolynomial.exists_isMultiplicityFree_and_not_isMultiplicityFree_int`: non-vacuity and sharpness witnesses.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*


### Multiplicity Schwartz–Zippel Lemma and Determinant Vanishing Orders

`PaperLib.Algebra.MvPolynomial.MultiplicitySchwartzZippel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/MultiplicitySchwartzZippel.lean) · 12 public theorems · 2 definitions · 737 lines

This module proves the **multiplicity Schwartz–Zippel lemma** of Dvir, Kopparty, Saraf, and Sudan over any commutative integral domain `R`, together with a **determinant vanishing-order lower bound** for polynomial matrices whose columns vanish at a point, using `MvPolynomial.orderAt` from `TauCeti.RingTheory.MvPolynomial.OrderAt`:

1. **Determinant vanishing-order lower bound**: over any commutative ring `R`, if `M` is a square matrix over `MvPolynomial σ R` whose columns indexed by `S : Finset ι` vanish at `a : σ → R`, then `(S.card : ℕ∞) ≤ M.det.orderAt a` (`PaperLib.MvPolynomial.le_orderAt_det_of_eval_col_eq_zero`), and whenever `M.det ≠ 0`, `S.card ≤ (M.det.orderAt a).toNat` (`PaperLib.MvPolynomial.card_le_toNat_orderAt_det_of_eval_col_eq_zero`).
2. **Multiplicity Schwartz–Zippel lemma**: for every nonzero `n`-variate polynomial `p : MvPolynomial (Fin n) R` over an integral domain `R` and every finite product grid `Fintype.piFinset T` (`T : Fin n → Finset R`) with uniform factor size `∀ i, #(T i) = q`, the sum of vanishing orders `(p.orderAt x).toNat` over `x ∈ Fintype.piFinset T` is at most `p.totalDegree * q ^ (n - 1)`, with specializations to uniform power grids `S ^ n`, degree-bounded corollaries `p.totalDegree ≤ D`, multiplicity-threshold count bounds, and existence of points of low vanishing order.

**Main definitions**

- `PaperLib.MvPolynomial.lastDegreeSlice`: leading coefficient polynomial of `f : MvPolynomial (Fin (n + 1)) R` with respect to the last variable `X (Fin.last n)`.

**Main results**

- `PaperLib.MvPolynomial.le_orderAt_det_of_eval_col_eq_zero`, `PaperLib.MvPolynomial.card_le_toNat_orderAt_det_of_eval_col_eq_zero`: determinant vanishing-order lower bounds (`ℕ∞` and `ℕ` forms) when `S` columns vanish at a point.
- `PaperLib.MvPolynomial.coeff_lastDegreeSlice`, `PaperLib.MvPolynomial.lastDegreeSlice_ne_zero`, `PaperLib.MvPolynomial.totalDegree_lastDegreeSlice_add_le`: coefficient formula, nonvanishing, and total degree bound for `PaperLib.MvPolynomial.lastDegreeSlice`.
- `PaperLib.MvPolynomial.sum_orderAt_snoc_le`: fiber multiplicity upper bound along the last coordinate on finite subsets `T_last : Finset R`.
- `PaperLib.MvPolynomial.sum_orderAt_le_totalDegree_mul`, `PaperLib.MvPolynomial.sum_orderAt_le_totalDegree_mul_uniform`: multiplicity Schwartz–Zippel inequality on uniform-factor product grids and power grids `S ^ n`.
- `PaperLib.MvPolynomial.sum_orderAt_le_mul_of_totalDegree_le`, `PaperLib.MvPolynomial.sum_orderAt_le_mul_uniform_of_totalDegree_le`: degree-bounded corollaries (`p.totalDegree ≤ D`) on product grids and power grids `S ^ n`.
- `PaperLib.MvPolynomial.card_filter_le_orderAt_mul_le`: multiplicity-threshold count bound `#{x ∈ Fintype.piFinset T | (s : ℕ∞) ≤ p.orderAt x} * s ≤ p.totalDegree * q ^ (n - 1)`.
- `PaperLib.MvPolynomial.exists_orderAt_lt_of_totalDegree_lt`: existence of a grid point of order `< s` when `p.totalDegree < s * q`.

**Literature-linked results**

- *theorem, related* — Determinant vanishing-order lower bound (`ℕ∞` and `ℕ` forms) when `S` columns vanish at a point. (2 declarations; Cox, Little & O'Shea 2007)

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast Probabilistic Algorithms for Verification of Polynomial Identities*


### Univariate Vanishing Order, Affine Line Restrictions, and Multiplicity Schwartz–Zippel

`PaperLib.Algebra.MvPolynomial.MultiplicitySchwartzZippelExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/MultiplicitySchwartzZippelExt.lean) · 66 public theorems · 3 definitions · 1,046 lines

This module builds characteristic-free multiplicity and line-restriction infrastructure on top of `PaperLib.Algebra.MvPolynomial.HasseDeriv`, `PaperLib.Algebra.MvPolynomial.Taylor`, `TauCeti.RingTheory.MvPolynomial.DirectionalOrder`, and `TauCeti.RingTheory.MvPolynomial.HasseDeriv.Grid`:

1. **Univariate polynomial vanishing order (`Polynomial.vanishingOrder`)**: over any semiring `R`, the vanishing order `P.vanishingOrder a : ℕ∞` at `a : R` is the formal power series order of the Taylor translate `Polynomial.taylor a P`. It is characterized unconditionally by Hasse derivatives (`Polynomial.le_vanishingOrder_iff`, `Polynomial.vanishingOrder_eq_coe_iff`), satisfies `Polynomial.vanishingOrder_taylor` and affine-reparametrization invariance `Polynomial.vanishingOrder_comp_C_add_C_mul_X`, agrees with `Polynomial.rootMultiplicity` for nonzero polynomials over any commutative ring (`Polynomial.vanishingOrder_eq_rootMultiplicity_of_ne_zero`), and sums over any finite set to at most `P.natDegree` over integral domains (`Polynomial.sum_vanishingOrder_le_natDegree`).
2. **Hasse-derivative order characterizations and affine line restrictions (`MvPolynomial.le_orderAt_iff_forall_hasseDeriv`, `MvPolynomial.lineRestrict`, `MvPolynomial.lineOrder`)**: characterizes `MvPolynomial.orderAt` in terms of `MvPolynomial.hasseDeriv` over any commutative semiring, proves the Hasse-derivative order drop bound `MvPolynomial.le_orderAt_hasseDeriv_of_le`, defines `P.lineRestrict a b` and its vanishing order `P.lineOrder a b t₀`, proves `P.orderAt (a + t₀ • b) ≤ P.lineOrder a b t₀`, and establishes parametrization invariance `MvPolynomial.lineOrder_eq_of_lineRange_eq` over every field (including `ZMod 2`).
3. **Generalized Schwartz–Zippel lemma with multiplicities (Dvir–Kopparty–Saraf–Sudan)**: over any integral domain `R` and finite grid `S ^ σ`, every nonzero multivariate polynomial `P` satisfies `∑ p ∈ Fintype.piFinset (fun _ : σ ↦ S), P.orderAt p ≤` `(P.totalDegree * S.card ^ (Fintype.card σ - 1) : ℕ∞)` (`MvPolynomial.sum_orderAt_piFinset_le`, `MvPolynomial.sum_orderAt_le`), yielding the natural-number multiplicity sum and uniform-multiplicity bounds `MvPolynomial.sum_le_totalDegree_mul_card_pow_of_le_orderAt` and `MvPolynomial.card_mul_le_totalDegree_mul_card_pow_of_le_orderAt`.
4. **Concrete witnesses**: sharpness of multiplicity Schwartz–Zippel on `(X 0 - X 1) ^ 2` over `ZMod 3`, characteristic-`2` separation of `orderAt` from iterated `pderiv` on `X 0 ^ 2` over `ZMod 2`, and strict vs. exact line-order behavior with two-point line invariance on `X 0 * X 1` over `ZMod 2`.

**Main declarations**

- `Polynomial.vanishingOrder`, `Polynomial.vanishingOrder_def`, `Polynomial.vanishingOrder_zero`, `Polynomial.vanishingOrder_eq_top_iff`, `Polynomial.le_vanishingOrder_iff`, `Polynomial.vanishingOrder_eq_coe_iff`, `Polynomial.vanishingOrder_taylor`, `Polynomial.vanishingOrder_eq_rootMultiplicity_of_ne_zero`, `Polynomial.sum_vanishingOrder_le_natDegree`, `Polynomial.vanishingOrder_comp_C_add_C_mul_X_of_isUnit`, `Polynomial.vanishingOrder_comp_C_add_C_mul_X`: univariate vanishing order via Taylor shifts, Hasse-derivative characterization, domain root-multiplicity identification, degree bound, and affine invariance.
- `MvPolynomial.le_orderAt_iff_forall_hasseDeriv`, `MvPolynomial.orderAt_eq_coe_iff_hasseDeriv`, `MvPolynomial.le_orderAt_hasseDeriv_of_le`: characteristic-free Hasse-derivative characterizations and shift bounds for `MvPolynomial.orderAt`.
- `MvPolynomial.lineRestrict`, `MvPolynomial.lineRestrict_def`, `MvPolynomial.lineRestrict_C`, `MvPolynomial.lineRestrict_X`, `MvPolynomial.eval_lineRestrict`, `MvPolynomial.coeff_lineRestrict`, `MvPolynomial.natDegree_lineRestrict_le`, `MvPolynomial.lineOrder`, `MvPolynomial.lineOrder_def`, `MvPolynomial.lineOrder_zero`, `MvPolynomial.lineOrder_eq_top_iff`, `MvPolynomial.le_lineOrder_iff`, `MvPolynomial.orderAt_le_lineOrder`, `MvPolynomial.lineOrder_eq_of_lineRange_eq`: affine line restrictions, line vanishing orders, ambient-order comparison, and field reparametrization invariance.
- `MvPolynomial.sum_orderAt_piFinset_le`, `MvPolynomial.sum_orderAt_le`, `MvPolynomial.sum_le_totalDegree_mul_card_pow_of_le_orderAt`, `MvPolynomial.card_mul_le_totalDegree_mul_card_pow_of_le_orderAt`: generalized Schwartz–Zippel lemma with multiplicities over arbitrary integral domains and finite index sets.
- `MvPolynomial.sum_orderAt_X_zero_sub_X_one_sq_zmod_three`, `MvPolynomial.char_two_orderAt_vs_pderiv_X_sq`, `MvPolynomial.lineOrder_X_zero_mul_X_one_zmod_two`: concrete sharpness, characteristic-`2` separation, and line-order witnesses.

**Sources**: [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast Probabilistic Algorithms for Verification of Polynomial Identities*


### Multinomial Norm and Multivariate Quantitative Pólya Positivity

`PaperLib.Algebra.MvPolynomial.PolyaPositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/PolyaPositive.lean) · 27 public theorems · 1 definitions · 1,029 lines

This module develops the multinomial norm on multivariate real polynomials `MvPolynomial σ ℝ` (Powers--Reznick 2001 / Nie--Schweighofer 2007) and the quantitative multivariate Pólya theorem on the standard simplex:

1. **Multinomial norm (`PaperLib.MvPolynomial.multinomialNorm`)**: Defined as `sup_{α ∈ p.support} |p.coeff α| / α.multinomial`. We establish the full norm and coefficient API (`multinomialNorm_def`, `multinomialNorm_nonneg`, `multinomialNorm_zero`, `multinomialNorm_C`, `multinomialNorm_one`, `multinomialNorm_X`, `multinomialNorm_neg`, `multinomialNorm_smul`, `multinomialNorm_add_le`, `abs_coeff_div_multinomial_le_multinomialNorm`, `abs_coeff_le_multinomial_mul_multinomialNorm`, `multinomialNorm_le_iff`, `multinomialNorm_eq_zero_iff`, `multinomialNorm_homogeneousComponent_le`) and the Nie--Schweighofer product and power inequalities (`multinomialNorm_mul_le_of_isHomogeneous`, `multinomialNorm_sum_X_pow_le`, `multinomialNorm_sum_X_pow`, `multinomialNorm_mul_sum_X_pow_le`, `multinomialNorm_mul_le`, `multinomialNorm_pow_le_tight`, `multinomialNorm_pow_le`, `multinomialNorm_mul_sub_one_pow_le`).
2. **Powers--Reznick quantitative Pólya theorem (`PaperLib.MvPolynomial.polya_powersReznick`)**: If `p : MvPolynomial σ ℝ` is homogeneous of degree `d` on a nonempty finite type `σ` with `lam ≤ eval x p` (`0 < lam`) on the standard simplex, then whenever `d = 0 ∨ ((d * (d - 1) : ℕ) : ℝ) * multinomialNorm p < 2 * lam * (N + d : ℝ)`, every degree-`(N + d)` coefficient of `p * (∑ i : σ, X i) ^ N` is strictly positive. Includes the `Convexity.StdSimplex` form (`polya_powersReznick_stdSimplex`), qualitative corollary (`polya_exists_pos_coeffs`), and positive and sharpness witnesses on `Fin 2`.

**Main definitions**

- `PaperLib.MvPolynomial.multinomialNorm`: the multinomial norm on `MvPolynomial σ ℝ`.

**Main results**

- `PaperLib.MvPolynomial.multinomialNorm_mul_le_of_isHomogeneous`, `PaperLib.MvPolynomial.multinomialNorm_sum_X_pow`, `PaperLib.MvPolynomial.multinomialNorm_mul_sum_X_pow_le`, `PaperLib.MvPolynomial.multinomialNorm_mul_le`, `PaperLib.MvPolynomial.multinomialNorm_pow_le`, `PaperLib.MvPolynomial.multinomialNorm_mul_sub_one_pow_le`.
- `PaperLib.MvPolynomial.polya_powersReznick`, `PaperLib.MvPolynomial.polya_powersReznick_stdSimplex`, `PaperLib.MvPolynomial.polya_exists_pos_coeffs`.
- `PaperLib.MvPolynomial.polya_witness_fin_two`, `PaperLib.MvPolynomial.not_polya_nonneg_fin_two_sq`.

**Literature-linked results**

- *theorem, close match* — Submultiplicativity and tight power bounds for the multinomial norm, quantitative Powers-Reznick multivariate Pólya theorem on the standard simplex, and sharpness counterexample. (11 declarations; Powers & Reznick 2001)

**Sources**: [Powers & Reznick 2001](https://doi.org/10.1016/s0022-4049(00)00155-9), *A new bound for Pólya's Theorem with applications to polynomials positive on polyhedra*; [Nie & Schweighofer 2006](https://doi.org/10.1016/j.jco.2006.07.002), *On the complexity of Putinar's Positivstellensatz*; [Marshall 2008](https://doi.org/10.1090/surv/146), *Positive Polynomials and Sums of Squares*


### Polynomial Lagrangian Fields and the Algebraic Poincaré Lemma

`PaperLib.Algebra.MvPolynomial.PolynomialPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/PolynomialPotential.lean) · 73 public theorems · 13 definitions · 904 lines

This module develops the formal calculus of polynomial vector fields `F : σ → MvPolynomial σ R`, their formal gradients, Lagrangian (closed `1`-form) symmetry, polynomial potentials, the explicit Euler–Poincaré radial potential operator over `ℚ`-algebras, and obstructions over `ℤ` and in positive characteristic.

**Main declarations**

- `PaperLib.MvPolynomial.gradient`: the `R`-linear formal gradient `MvPolynomial σ R →ₗ[R] (σ → MvPolynomial σ R)` sending `Φ` to `i ↦ pderiv i Φ`.
- `PaperLib.MvPolynomial.IsPotentialFor`, `PaperLib.MvPolynomial.IsLagrangianField`, `PaperLib.MvPolynomial.IsPotentialLagrangianField`: predicates for polynomial potentials, formal Jacobian symmetry `∂_j (F i) = ∂_i (F j)`, and existence of a polynomial potential.
- `PaperLib.MvPolynomial.lagrangianFieldSubmodule`, `PaperLib.MvPolynomial.potentialLagrangianFieldSubmodule`: `R`-submodules of Lagrangian and potential Lagrangian polynomial vector fields, with `potentialLagrangianFieldSubmodule R σ ≤ lagrangianFieldSubmodule R σ`.
- `PaperLib.MvPolynomial.gradient_eq_zero_iff`, `PaperLib.MvPolynomial.IsPotentialFor.sub_eq_C_constantCoeff`, `PaperLib.MvPolynomial.IsPotentialFor.eq_of_constantCoeff_eq`: characterization of `ker(gradient)` as constant polynomials and uniqueness of potentials up to constants under `[NoZeroSMulDivisors ℕ R]`.
- `PaperLib.MvPolynomial.poincarePotential`: the `R`-linear Euler–Poincaré radial potential operator over `ℚ`-algebras for `[Fintype σ]`, satisfying `poincarePotential_gradient`, `IsLagrangianField.isPotentialFor_poincarePotential`, `isPotentialLagrangianField_iff_isLagrangianField`, and `existsUnique_isPotentialFor_and_constantCoeff_eq_zero`.
- `PaperLib.MvPolynomial.not_isPotentialLagrangianField_piSingle_X_int`, `PaperLib.MvPolynomial.gradient_X_pow_char_eq_zero_and_ne_C_constantCoeff`, `PaperLib.MvPolynomial.not_isPotentialLagrangianField_piSingle_X_pow_char_sub_one`, `PaperLib.MvPolynomial.not_isLagrangianField_vecCons_X_one_zero`: integral, positive-characteristic, and non-Lagrangian obstruction and separation witnesses.

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Canonical Polynomial Presentations, Bar Contracting Homotopies, and Universal Retracts

`PaperLib.Algebra.MvPolynomial.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/Presentation.lean) · 53 public theorems · 11 definitions · 681 lines

Every commutative `R`-algebra `B` is canonically presented by the surjective evaluation counit `MvPolynomial.ACounit R B : MvPolynomial B R →ₐ[R] B` (`X b ↦ b`). Building on `Mathlib.Algebra.MvPolynomial.Counit`, `TauCeti.Algebra.MvPolynomial.PolynomialPresentation`, and `TauCeti.Algebra.MvPolynomial.Lift`, this module develops:

1. **Canonical presentation ideal and elementary relations (`PaperLib.MvPolynomial.presentationIdeal`, `PaperLib.MvPolynomial.presentationRelIdeal`, `PaperLib.MvPolynomial.quotientPresentationIdealAlgEquiv`)**: the kernel ideal `presentationIdeal R B = RingHom.ker (ACounit R B).toRingHom`, the first-isomorphism equivalence `(MvPolynomial B R ⧸ presentationIdeal R B) ≃ₐ[R] B`, and the equality of `presentationIdeal R B` with the ideal `presentationRelIdeal R B` generated by the elementary scalar, additive, and multiplicative relations (`presentationRelConst`, `presentationRelAdd`, `presentationRelMul`) as well as with the span of `{p - X (ACounit R B p)} ∪ {X 0}`.
2. **Simplicial bar face maps and contracting homotopy (`PaperLib.MvPolynomial.barEvalFace`, `PaperLib.MvPolynomial.barRenameFace`, `PaperLib.MvPolynomial.barHomotopy`)**: the degree-one bar face maps `d₀, d₁ : MvPolynomial (MvPolynomial B R) R →ₐ[R] MvPolynomial B R`, their coequalization under `ACounit R B`, the explicit homotopy formula `((barEvalFace R B).toLinearMap - (barRenameFace R B).toLinearMap) (barHomotopy R B p) = p - X (ACounit R B p) + X 0` splitting `presentationIdeal R B`, and exactness at `MvPolynomial B R` bridging to `MvPolynomial.exact_aeval_sub_rename`.
3. **Universal lifting and permanence of polynomial retracts (`PaperLib.MvPolynomial.IsPolynomialRetractOn`, `PaperLib.MvPolynomial.isPolynomialRetractOn_tfae`)**: projective lifting along surjective `R`-algebra homomorphisms, universe-polymorphic reduction `IsPolynomialRetractOn.to_self` from any variable set `σ` to `A` itself, the four-way `List.TFAE` characterization, descent of `IsReduced` and `NoZeroDivisors`, and concrete positive and negative examples (`DualNumber ℚ`, `ZMod 4`).

**Main definitions**

- `PaperLib.MvPolynomial.presentationIdeal`, `PaperLib.MvPolynomial.presentationRelConst`, `PaperLib.MvPolynomial.presentationRelAdd`, `PaperLib.MvPolynomial.presentationRelMul`, `PaperLib.MvPolynomial.presentationRelSelf`, `PaperLib.MvPolynomial.presentationRelIdeal`: canonical presentation kernel ideal and elementary presentation relations.
- `PaperLib.MvPolynomial.quotientPresentationIdealAlgEquiv`: canonical quotient algebra isomorphism `(MvPolynomial B R ⧸ presentationIdeal R B) ≃ₐ[R] B`.
- `PaperLib.MvPolynomial.barEvalFace`, `PaperLib.MvPolynomial.barRenameFace`, `PaperLib.MvPolynomial.barHomotopy`: degree-one bar resolution face maps and contracting homotopy.
- `PaperLib.MvPolynomial.IsPolynomialRetractOn`: predicate expressing that a commutative `R`-algebra is an `R`-algebra retract of a polynomial algebra `MvPolynomial σ R`.

**Main results**

- `PaperLib.MvPolynomial.presentationRelSelf_mem_presentationRelIdeal`, `PaperLib.MvPolynomial.presentationIdeal_eq_presentationRelIdeal`, `PaperLib.MvPolynomial.presentationIdeal_eq_span_presentationRelSelf_union_X_zero`: explicit generator theorems for `PaperLib.MvPolynomial.presentationIdeal`.
- `PaperLib.MvPolynomial.ACounit_comp_barEvalFace`, `PaperLib.MvPolynomial.barEvalFace_sub_barRenameFace_X`, `PaperLib.MvPolynomial.barEvalFace_sub_barRenameFace_barHomotopy`, `PaperLib.MvPolynomial.barEvalFace_sub_barRenameFace_barHomotopy_of_mem`, `PaperLib.MvPolynomial.range_barEvalFace_sub_barRenameFace`, `PaperLib.MvPolynomial.exact_barEvalFace_sub_barRenameFace`: bar resolution face identities, contracting homotopy splitting, and exactness.
- `PaperLib.MvPolynomial.IsPolynomialRetractOn.exists_comp_eq_of_surjective`, `PaperLib.MvPolynomial.IsPolynomialRetractOn.exists_comp_ACounit_eq_id`, `PaperLib.MvPolynomial.IsPolynomialRetractOn.to_self`, `PaperLib.MvPolynomial.isPolynomialRetractOn_tfae`, `PaperLib.MvPolynomial.IsPolynomialRetractOn.isReduced`, `PaperLib.MvPolynomial.IsPolynomialRetractOn.noZeroDivisors`: universal lifting, four-way `TFAE` characterization, and structural permanence of polynomial retracts.
- `PaperLib.MvPolynomial.isPolynomialRetractOn_mvPolynomial`, `PaperLib.MvPolynomial.isPolynomialRetractOn_self`, `PaperLib.MvPolynomial.isPolynomialRetractOn_fin_one_fin_two_int`, `PaperLib.MvPolynomial.not_isPolynomialRetractOn_dualNumber_rat`, `PaperLib.MvPolynomial.not_isPolynomialRetractOn_zmod_four`: positive and negative examples.

**Sources**: [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*


### Determinantal Real Stability and Mixed Rank-One Characteristic Polynomials

`PaperLib.Algebra.MvPolynomial.RealStability.Determinantal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/RealStability/Determinantal.lean) · 8 public theorems · 2 definitions · 981 lines

This module establishes the real stability of positive-semidefinite linear matrix pencils, rank-one matrix determinant and differential-operator identities, and the real-rootedness of Bernoulli-mixed rank-one determinantal characteristic polynomials, proved entirely under standard Lean axioms.

**Main results**

- `PaperLib.Matrix.PosSemidef.isRealStable_det_sum_smul`: for real symmetric positive-semidefinite matrices `A : σ → Matrix n n ℝ`, `(∑ j, X j • (A j).map C).det` is real-stable.
- `PaperLib.Matrix.det_one_add_vecMulVec`, `PaperLib.Matrix.det_add_smul_vecMulVec_of_isUnit`, `PaperLib.Matrix.derivative_det_add_X_smul_vecMulVec_of_isUnit`: rank-one determinant and Jacobi derivative identities.
- `PaperLib.Matrix.aeval_zero_one_add_pderiv_det_add_vecMulVec`: first-order differential evaluation identity for pairs of rank-one perturbations.
- `PaperLib.Matrix.monic_sum_bernoulli_det_add_vecMulVec`, `PaperLib.Matrix.degree_sum_bernoulli_det_add_vecMulVec`, `PaperLib.Matrix.PosSemidef.splits_sum_bernoulli_det_add_vecMulVec`: monicity, degree, and real-rootedness of Bernoulli-mixed rank-one determinantal characteristic polynomials.

**Literature-linked results**

- *theorem, exact match* — Proves real stability of positive-semidefinite linear matrix pencils and Marcus–Spielman–Srivastava real-rootedness of mixed rank-one characteristic polynomials. (8 declarations; Marcus, Spielman & Srivastava 2015; Borcea & Brändén 2009; Wagner 2010)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Real-Stable Closure, Walsh Polarization, and Multiaffine Lieb–Sokal Contraction

`PaperLib.Algebra.MvPolynomial.RealStability.Polarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/RealStability/Polarization.lean) · 18 public theorems · 1 definitions · 831 lines

This module establishes the foundational closure operations and differential-polarization tools for **real-stable multivariate polynomials** (`MvPolynomial.IsRealStable`), all proved under standard Lean axioms:

1. **Walsh's Coincidence Disc Lemma** on the open upper half-plane (`PaperLib.Polynomial.eval_add_sub_div_mul_derivative_ne_zero`).
2. **Closure properties and univariate equivalence** (`PaperLib.MvPolynomial.IsRealStable.rename`, `PaperLib.MvPolynomial.isRealStable_rename_equiv`, `PaperLib.MvPolynomial.IsRealStable.shiftReal`, `PaperLib.MvPolynomial.IsRealStable.smul_real`, `PaperLib.MvPolynomial.IsRealStable.evalZeroAt`, `PaperLib.MvPolynomial.IsRealStable.evalReal`, `PaperLib.MvPolynomial.IsRealStable.pderiv`, `PaperLib.MvPolynomial.IsRealStable.splits_aeval_X`, and `PaperLib.Polynomial.splits_iff_isRealStable_aeval_X`).
3. **One-step Walsh polarization** (`PaperLib.MvPolynomial.IsRealStable.walshPolarizeStep`) and **multiaffine Lieb–Sokal contraction** (`PaperLib.MvPolynomial.IsRealStable.sub_pderiv_pderiv_of_degreeOf_le_one`, `PaperLib.MvPolynomial.IsRealStable.liebSokalStep`).

**Main definitions**

- `PaperLib.MvPolynomial.evalCoordPoly`: univariate complex polynomial obtained by varying one coordinate while freezing all other coordinates.

**Main results**

- `PaperLib.Polynomial.eval_add_sub_div_mul_derivative_ne_zero`: Walsh's coincidence disc lemma.
- `PaperLib.MvPolynomial.IsRealStable.rename`, `PaperLib.MvPolynomial.isRealStable_rename_equiv`, `PaperLib.MvPolynomial.IsRealStable.shiftReal`, `PaperLib.MvPolynomial.IsRealStable.smul_real`, `PaperLib.MvPolynomial.IsRealStable.evalZeroAt`, `PaperLib.MvPolynomial.IsRealStable.evalReal`, `PaperLib.MvPolynomial.IsRealStable.pderiv`.
- `PaperLib.MvPolynomial.IsRealStable.splits_aeval_X`, `PaperLib.Polynomial.splits_iff_isRealStable_aeval_X`.
- `PaperLib.MvPolynomial.IsRealStable.walshPolarizeStep`: one-step Walsh polarization preservation.
- `PaperLib.MvPolynomial.IsRealStable.sub_pderiv_pderiv_of_degreeOf_le_one`, `PaperLib.MvPolynomial.IsRealStable.liebSokalStep`: Lieb–Sokal contraction `1 - ∂_w ∂_y`.

**Literature-linked results**

- *theorem, exact match* — Proves Walsh's coincidence disc lemma, real-stable closure properties, and multiaffine Lieb–Sokal contraction. (18 declarations; Borcea & Brändén 2009; Wagner 2010)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Analytic and Algebraic Necessity Helpers for the Borcea–Brändén Theorem

`PaperLib.Algebra.MvPolynomial.RealStability.WeylNecessity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/RealStability/WeylNecessity.lean) · 5 public theorems · 1 definitions · 1,043 lines

This module establishes the Hurwitz sphere-minimum convergence lemma, the positive-integer grid nonvanishing lemma, and the complexified Bernoulli test-polynomial evaluation and upper-half-plane nonvanishing lemmas used in the necessity direction (`⇒`) of Borcea–Brändén's characterization of linear real-stability preservers, proved entirely under standard Lean axioms.

**Main results**

- `PaperLib.Polynomial.hurwitz_seq_ball_eval`: uniform limit nonvanishing for analytic sequences on closed discs.
- `PaperLib.MvPolynomial.exists_pos_nat_aeval_div_ne_zero`: positive-integer grid nonvanishing for nonzero multivariate polynomials.
- `PaperLib.MvPolynomial.weylSeriesOp_map_complex`: commutation of scalar extension `ℝ → ℂ` with `PaperLib.MvPolynomial.weylSeriesOp`.
- `PaperLib.MvPolynomial.eval_weylSeriesOp_prod_one_sub_pow`: exact action of `weylSeriesOp` on factorized Bernoulli powers `∏ i, (1 - a_i X_i)^{k_i}`.
- `PaperLib.MvPolynomial.eval_weylSeriesOp_bernoulli_ne_zero`: upper-half-plane nonvanishing of `weylSeriesOp` on high-degree Bernoulli powers under a real-stability-preserving operator.

**Literature-linked results**

- *theorem, exact match* — Proves Hurwitz sphere-minimum convergence and upper-half-plane test-polynomial lemmas for the necessity direction of Borcea–Brändén's theorem. (5 declarations; Borcea & Brändén 2009; Wagner 2010)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Borcea–Brändén Characterization of Linear Real-Stability Preservers

`PaperLib.Algebra.MvPolynomial.RealStability.WeylStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/RealStability/WeylStability.lean) · 4 public theorems · 1 definitions · 992 lines

This module proves the Borcea–Brändén algebraic characterization of finite-order polynomial differential operators preserving real stability on `MvPolynomial σ ℝ`, and derives its first-order nonnegative differential corollaries together with a negative sharpness witness, proved entirely under standard Lean axioms.

**Main results**

- `PaperLib.MvPolynomial.preservesRealStability_weylSeriesOp_iff`: `weylSeriesOp c` preserves real stability on `MvPolynomial σ ℝ` if and only if its reflected bivariate symbol `weylReflectedSymbol c` is real-stable.
- `PaperLib.MvPolynomial.IsRealStable.one_add_sum_smul_pderiv`, `PaperLib.MvPolynomial.IsRealStable.one_add_pderiv_add_pderiv`: nonnegative first-order differential stability preservers.
- `PaperLib.MvPolynomial.not_preservesRealStability_one_add_pderiv_sq`: negative sharpness witness showing `1 + ∂^2` fails to preserve real stability.

**Literature-linked results**

- *theorem, exact match* — Proves the Borcea–Brändén symbol characterization of finite-order linear real-stability preservers and first-order differential corollaries. (4 declarations; Borcea & Brändén 2009; Wagner 2010; Marcus, Spielman & Srivastava 2015)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison-Singer problem*


### Weyl Polynomial Differential Operators and Sufficiency of the Symbol Criterion

`PaperLib.Algebra.MvPolynomial.RealStability.WeylSufficiency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/RealStability/WeylSufficiency.lean) · 9 public theorems · 8 definitions · 974 lines

This module defines finite-order polynomial differential operators on `MvPolynomial σ R` in normal form `T = ∑_{(α, β)} c(α, β) z^α ∂^β` together with their algebraic symbol `F_T(z, w)` and reflected symbol `F_T(z, -w)` in `MvPolynomial (σ ⊕ σ) R`, and proves the sufficiency direction of the Borcea–Brändén symbol characterization of linear real-stability preservers under standard Lean axioms.

**Main definitions**

- `PaperLib.MvPolynomial.weylSeriesOp`: normal-ordered finite-order polynomial differential operator `∑_{(α, β)} c(α, β) z^α ∂^β`.
- `PaperLib.MvPolynomial.weylSymbol`: algebraic symbol `F_T(z, w) = ∑_{(α, β)} c(α, β) z^α w^β`.
- `PaperLib.MvPolynomial.weylReflectedSymbol`: reflected symbol `F_T(z, -w)`.

**Main results**

- `PaperLib.MvPolynomial.aeval_weylSymbol`, `PaperLib.MvPolynomial.aeval_weylReflectedSymbol`.
- `PaperLib.MvPolynomial.IsRealStable.weylSeriesOp_of_weylReflectedSymbol`: if `weylReflectedSymbol c` is real-stable, then `weylSeriesOp c` preserves real stability on `MvPolynomial σ ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves symbol evaluation identities, zero-operator/symbol simplifications, and the sufficiency direction of the Borcea–Brändén theorem. (9 declarations; Borcea & Brändén 2009; Wagner 2010)

**Sources**: [Rahman & Schmeisser 2002](https://doi.org/10.1093/oso/9780198534938.001.0001), *Analytic Theory of Polynomials*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*


### Schauz's Coefficient Formula and Diagonal Combinatorial Nonvanishing

`PaperLib.Algebra.MvPolynomial.Schauz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/Schauz.lean) · 8 public theorems · 0 definitions · 255 lines

This module derives Uwe Schauz's uniform-exponent multivariate Lagrange coefficient formula (2008, Theorem 3.3(i)) and its diagonal grid nonvanishing corollaries from the canonical Karasev–Petrov and Alon Combinatorial Nullstellensatz in `PaperLib.RingTheory.MvPolynomial.CombinatorialNullstellensatz`:

1. **Univariate `k`-node specializations (`MvPolynomial.prod_sub_erase_ne_zero`, `MvPolynomial.sum_pow_div_prod_sub_erase`)**: for any field `F`, any finite set `B : Finset F` of cardinality `k ≥ 1`, and every exponent `n ≤ k - 1`, `∑ b ∈ B, b ^ n / ∏ a ∈ B.erase b, (b - a) = if n = k - 1 then 1 else 0`, deduced directly from `Lagrange.prod_erase_sub_ne_zero` and `Lagrange.sum_pow_div_prod_sub_eq`.
2. **Schauz's coefficient formula (`MvPolynomial.coeff_eq_sum_piFinset_div`, `MvPolynomial.coeff_eq_sum_piFinset_const_div`)**: for a finite index type `V`, `k ≥ 1`, any polynomial `P : MvPolynomial V F` with `P.totalDegree ≤ Fintype.card V * (k - 1)`, and any family of `k`-element sets `B : V → Finset F` (or a uniform `k`-element set `B : Finset F`), the coefficient of `∏ v, X v ^ (k - 1)` in `P` equals the weighted evaluation sum `∑ c ∈ Fintype.piFinset B, eval c P / ∏ v, ∏ a ∈ (B v).erase (c v), (c v - a)`, obtained by specializing `MvPolynomial.coeff_eq_sum_eval_div_prod` to `d = fun _ ↦ k - 1`.
3. **Schauz / Alon–Tarsi diagonal nonvanishing criterion (`MvPolynomial.exists_eval_ne_zero_of_coeff_sum_single_ne_zero`, `MvPolynomial.exists_eval_ne_zero_of_coeff_ne_zero_const`)**: over any integral domain `R`, if `P.totalDegree ≤ Fintype.card V * (k - 1)` (`1 ≤ k`) and the coefficient of `∏ v, X v ^ (k - 1)` in `P` is nonzero, then `P` takes a nonzero value on every product of `k`-element subsets `B : V → Finset R`, specializing canonical `MvPolynomial.exists_eval_ne_zero_of_coeff_ne_zero`.
4. **Concrete witnesses (`MvPolynomial.schauz_coeff_formula_fin_two_rat_witness`, `MvPolynomial.schauz_coeff_formula_degree_sharpness_witness`)**: a positive witness on `X 0 * X 1 : MvPolynomial (Fin 2) ℚ` with `k = 2` and `B _ = {0, 1}`, and a sharpness witness on `X 0 ^ 2 : MvPolynomial (Fin 1) ℚ` showing that the formula fails (`0 ≠ 1`) when the total-degree bound `P.totalDegree ≤ Fintype.card V * (k - 1)` is violated.

**Main declarations**

- `MvPolynomial.prod_sub_erase_ne_zero`, `MvPolynomial.sum_pow_div_prod_sub_erase`: nonvanishing of nodal difference products and univariate `k`-node Lagrange power-sum identity.
- `MvPolynomial.coeff_eq_sum_piFinset_div`, `MvPolynomial.coeff_eq_sum_piFinset_const_div`: Schauz's coefficient formula for general coordinate boxes and uniform boxes.
- `MvPolynomial.exists_eval_ne_zero_of_coeff_sum_single_ne_zero`, `MvPolynomial.exists_eval_ne_zero_of_coeff_ne_zero_const`: nonvanishing of `P` on `k`-element grids over any integral domain when the diagonal `(k - 1)`-monomial coefficient is nonzero.
- `MvPolynomial.schauz_coeff_formula_fin_two_rat_witness`, `MvPolynomial.schauz_coeff_formula_degree_sharpness_witness`: positive and degree-sharpness witnesses over `ℚ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Schauz 2008](https://doi.org/10.37236/734), *Algebraically Solvable Problems: Describing Polynomials as Equivalent to Explicit Solutions*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Weighted Leading Parts and Schmidt's Criterion for Absolute Irreducibility

`PaperLib.Algebra.MvPolynomial.SchmidtIrreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/SchmidtIrreducibility.lean) · 40 public theorems · 1 definitions · 883 lines

Weighted-degree multiplicativity for multivariate polynomials over integral domains and a characteristic-free proof of Schmidt's weighted-corner criterion for absolute irreducibility of bivariate polynomials.

**Main declarations**

- `MvPolynomial.weightedLeadingPart`, `MvPolynomial.weightedLeadingPart_def`, `MvPolynomial.coeff_weightedLeadingPart`, `MvPolynomial.weightedLeadingPart_zero`, `MvPolynomial.isWeightedHomogeneous_weightedLeadingPart`, `MvPolynomial.support_weightedLeadingPart`, `MvPolynomial.weightedLeadingPart_eq_self_of_isWeightedHomogeneous`, `MvPolynomial.weightedLeadingPart_eq_zero_iff`, `MvPolynomial.weightedHomogeneousComponent_add_mul`, `MvPolynomial.weightedTotalDegree_mul`, `MvPolynomial.weightedLeadingPart_mul`, `MvPolynomial.weightedTotalDegree_eq_zero_iff_totalDegree_eq_zero`, `MvPolynomial.isUnit_iff_weightedTotalDegree_eq_zero`.
- `MvPolynomial.weight_fin_two_eq_mul_iff_of_coprime`, `MvPolynomial.weightedLeadingPart_of_weighted_corners`, `MvPolynomial.irreducible_of_weighted_corners`, `MvPolynomial.isAbsolutelyIrreducible_of_weighted_corners`.
- `MvPolynomial.coeff_aeval_X`, `MvPolynomial.coeff_aeval_X_single`, `MvPolynomial.coeff_aeval_X_single_of_ne`, `MvPolynomial.totalDegree_aeval_X_zero_add_aeval_X_one`, `MvPolynomial.totalDegree_aeval_X_zero_sub_aeval_X_one`, `MvPolynomial.isAbsolutelyIrreducible_aeval_X_zero_sub_aeval_X_one_of_coprime`, `MvPolynomial.irreducible_aeval_X_zero_sub_aeval_X_one_of_coprime`, `MvPolynomial.isAbsolutelyIrreducible_aeval_X_zero_add_aeval_X_one_of_coprime`, `MvPolynomial.irreducible_aeval_X_zero_add_aeval_X_one_of_coprime`.
- `MvPolynomial.coeff_coeff_equivMvPolynomial_symm`, `MvPolynomial.coeff_equivMvPolynomial`, `MvPolynomial.isAbsolutelyIrreducible_of_schmidt_criterion`, `MvPolynomial.isAbsolutelyIrreducible_of_schmidt_criterion_strict`, `MvPolynomial.isAbsolutelyIrreducible_equivMvPolynomial_of_schmidt`, `Polynomial.Bivariate.irreducible_of_schmidt_criterion`.
- Positive and sharpness witnesses: `MvPolynomial.isAbsolutelyIrreducible_X_zero_cube_sub_X_one_sq`, `MvPolynomial.isAbsolutelyIrreducible_X_zero_cube_sub_X_one_pow_five`, `MvPolynomial.isAbsolutelyIrreducible_X_zero_cube_add_X_zero_mul_X_one_sub_X_one_sq`, `MvPolynomial.not_isAbsolutelyIrreducible_X_zero_sq_sub_X_one_sq`, `MvPolynomial.schmidt_coprime_sharpness_witness`, `MvPolynomial.not_isAbsolutelyIrreducible_X_zero_mul_X_zero_sq_add_X_one_sq`, `MvPolynomial.schmidt_corner_sharpness_witness`, `MvPolynomial.not_isAbsolutelyIrreducible_X_zero_cube_add_one_mul_X_one_sq_add_one`, `MvPolynomial.schmidt_weight_bound_sharpness_witness`.

**Sources**: [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields An Elementary Approach*; [Lidl & Niederreiter 1996](https://openalex.org/W2613956024), *Finite fields*; [Gao 2001](https://doi.org/10.1006/jabr.2000.8586), *Absolute Irreducibility of Polynomials via Newton Polytopes*; [Kaltofen 1985](https://doi.org/10.1016/s0747-7171(85)80029-8), *Fast parallel absolute irreducibility testing*


### Jacobi--Trudi, Newton--Girard, and Lexicographic Leading-Monomial Bridges for Schur Polynomials

`PaperLib.Algebra.MvPolynomial.SchurSymmetricInterop.JacobiTrudiBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/SchurSymmetricInterop/JacobiTrudiBridge.lean) · 50 public theorems · 0 definitions · 1,123 lines

This module establishes an interoperability layer connecting Schur polynomials, complete homogeneous symmetric polynomials, elementary symmetric polynomials, power sums, and the graded ring `TauCeti.SymmetricFunction R` of stable symmetric functions, together with lexicographic leading-monomial and monic-normalization properties with respect to `MonomialOrder.lex`.

**Main results**

- **One-row and one-column specializations**: `schurPoly_oneRow_eq_completeHomogeneous`, `schurPoly_oneCol_eq_elementarySymmetric`, their Young-diagram and stable counterparts, and the corresponding Jacobi--Trudi and dual Jacobi--Trudi determinantal formulas (including the explicit Toeplitz expressions for `h_n` in terms of `e_k` and `e_n` in terms of `h_k`).
- **Generating-function cancellation**: `stableEsymm_hsymm_generatingCancellation`, `esymm_hsymm_generatingCancellation`, `esymm_hsymm_generatingCancellation_of_ne_zero`, and the formal power-series identity `powerSeries_hsymm_mul_altEsymm`.
- **Newton--Girard recurrences**: `newtonGirard_psum_esymm_recurrence`, its complete homogeneous counterpart `newtonGirard_psum_hsymm_recurrence`, and both stable liftings in `TauCeti.SymmetricFunction R`.
- **Pieri and Jacobi--Trudi interoperability**: `esymm_one_mul_schurPoly`, `hsymm_one_mul_schurPoly`, `esymm_one_mul_schurPoly_eq_hsymm_one_mul`, `jacobiTrudi_eq_dualJacobiTrudi_schurPoly`, and `aeval_esymm_newtonMvPolynomial_eq_psum`.
- **Dominance and lexicographic monicity**: `schurPoly_leadingMonomial_dominance`, `lex_degree_diagramSchurPoly`, `lex_degree_schurPoly_fin`, `lex_monic_schurPoly_fin`, and `lex_monicNormalize_schurPoly_fin`.
- **Concrete and sharpness witnesses**: explicit verifications on `Fin 3` over `ℚ` and `ZMod 2` for `[2, 1]` and the hook `[3, 1]`, plus a sharpness witness when `N < μ.parts.card`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Multivariate Polynomial Subspace Evaluation and Vandermonde Coefficient Extraction

`PaperLib.Algebra.MvPolynomial.SubspaceEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/SubspaceEval.lean) · 19 public theorems · 3 definitions · 601 lines

This module develops vector-valued multivariate polynomial evaluation into arbitrary `K`-modules (without finite-dimensionality assumptions on `V` or finiteness assumptions on the variable index type `σ`) and proves Vandermonde-based coefficient extraction into arbitrary `K`-submodules `M`, established unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Univariate Vandermonde subspace extraction**: over a field `K` and an arbitrary `K`-module `V`, inverting `Matrix.vandermonde x` at `d` distinct evaluation points `x : Fin d → K` writes each coefficient `c j` explicitly as a `K`-linear combination of the evaluated sums `∑ k, x i ^ k • c k`, showing `c j ∈ M`. Consequently, any finitely supported `c : ℕ →₀ V` whose evaluations lie in `M` on an infinite subset `S ⊆ K` (or on `ℤ` when `[CharZero K]`) has every coefficient `c k ∈ M`.
2. **Vector-valued multivariate evaluation**: for a commutative semiring `K`, a `K`-module `V`, and a finitely supported family `c : (σ →₀ ℕ) →₀ V`, `MvPolynomial.vecEval c x` evaluates `c.sum fun a v ↦ (∏ i ∈ a.support, x i ^ a i) • v`, with linearity, functoriality, and finite index-set API lemmas.
3. **Multivariate subspace extraction, integer-lattice, endomorphism, and `MvPolynomial` specializations**: by induction on the finite set of active variables in `c.support`, if `vecEval c x ∈ M` for all `x` in a Cartesian product of infinite subsets `S i ⊆ K`, then `c a ∈ M` for every multi-index `a : σ →₀ ℕ`. Specializing to `ℤ`-lattices in characteristic zero yields coefficient extraction for finitely supported families of endomorphisms `c : (σ → ℕ) → Module.End K V` acting on `v : V`, for finite linear combinations `∑ i ∈ s, p i • w i` with `p i : MvPolynomial σ K`, and for vanishing (`M = ⊥`).
4. **Sharpness witness**: over `ZMod 2`, the polynomial `X ^ 2 + X` vanishes at every point of `ZMod 2` despite having nonzero coefficients, showing that the infinite-set / characteristic-zero hypothesis cannot be dropped.

**Main definitions**

- `MvPolynomial.vecEval`: vector-valued evaluation of `c : (σ →₀ ℕ) →₀ V` at `x : σ → K`.

**Main results**

- `MvPolynomial.coeff_mem_of_forall_vandermonde_mem`, `MvPolynomial.finsupp_apply_mem_of_forall_eval_mem_infinite`, `MvPolynomial.finsupp_apply_mem_of_forall_eval_int_mem`: univariate Vandermonde subspace extraction at distinct points, over infinite sets, and over `ℤ` in characteristic zero.
- `MvPolynomial.vecEval_def`, `MvPolynomial.vecEval_zero`, `MvPolynomial.vecEval_single`, `MvPolynomial.vecEval_add`, `MvPolynomial.vecEval_smul`, `MvPolynomial.vecEval_map`, `MvPolynomial.vecEval_apply`, `MvPolynomial.vecEval_eq_sum_fintype`: algebraic and functorial evaluation API for `MvPolynomial.vecEval`.
- `MvPolynomial.coeff_mem_of_forall_vecEval_mem_of_infinite`, `MvPolynomial.coeff_mem_of_forall_vecEval_int_mem`, `MvPolynomial.eq_zero_of_forall_vecEval_int_eq_zero`: multivariate subspace extraction over products of infinite sets, over `ℤ`-lattices, and integer-lattice vanishing.
- `MvPolynomial.finsupp_end_apply_mem_of_forall_eval_int_mem`, `MvPolynomial.end_apply_mem_of_forall_eval_int_mem`, `MvPolynomial.sum_coeff_smul_mem_of_forall_eval_int_mem`, `MvPolynomial.sum_coeff_smul_apply_mem_of_forall_eval_int_mem`: endomorphism-valued and `MvPolynomial`-weighted integer-lattice coefficient extraction.
- `MvPolynomial.exists_nonzero_zmod_two_forall_eval_eq_zero`: characteristic-`2` sharpness witness.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Supported Subalgebras, Complete Lattice Homomorphisms, and Partial Specialization

`PaperLib.Algebra.MvPolynomial.Supported` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/Supported.lean) · 56 public theorems · 4 definitions · 743 lines

For an index type `σ` and a commutative semiring `R`, Mathlib defines `MvPolynomial.supported R s` as the `R`-subalgebra of `MvPolynomial σ R` generated by `{X i | i ∈ s}`, coinciding with the locus of polynomials whose active variable set `p.vars` is contained in `s`. Building on `Mathlib.Algebra.MvPolynomial.Supported`, `Mathlib.Algebra.MvPolynomial.Equiv`, and `TauCeti.Algebra.MvPolynomial.Variables`, this module develops:

1. **Complete lattice structure and strict monotonicity (`MvPolynomial.supportedCompleteLatticeHom`, `MvPolynomial.supportedOrderEmbedding`)**: `s ↦ supported R s` preserves arbitrary infima and suprema (`supported_iInf`, `supported_sInf`, `supported_inf`, `supported_iSup`, `supported_sSup`, `supported_sup`), packaging into a `CompleteLatticeHom`, and over `[Nontrivial R]` upgrades to an `OrderEmbedding` satisfying `supported_inj` and `supported_inf_eq_bot_iff`.
2. **Partial specialization and complement bipartition (`MvPolynomial.specializeCompl`, `MvPolynomial.complAlgEquiv`)**: the `R`-algebra endomorphism `specializeCompl s a` fixing `X i` for `i ∈ s` and evaluating `X i ↦ C (a i)` for `i ∉ s`, together with the canonical complement-bipartition isomorphism `MvPolynomial σ R ≃ₐ[R] MvPolynomial s (MvPolynomial ↥sᶜ R)`.
3. **Retraction, idempotence, `killCompl` bridge, and kernel**: monomial evaluation formula (`specializeCompl_monomial`, `specializeCompl_monomial_eq_monomial`), fixed-point and range identities (`specializeCompl_eq_self_iff`, `range_specializeCompl`), semigroup composition (`specializeCompl_comp_specializeCompl`, `specializeCompl_idempotent`), compatibility at `a = 0` with `MvPolynomial.killCompl` (`supportedEquivMvPolynomial_comp_specializeCompl_zero`), and over `[CommRing R]` the kernel presentation `RingHom.ker (specializeCompl s a) = Ideal.span ((fun i ↦ X i - C (a i)) '' sᶜ)` (`sub_specializeCompl_mem_span`, `ker_specializeCompl`).
4. **Disjoint-variable support multiplication**: building on `Finsupp.injOn_add_of_disjoint` and `MvPolynomial.coeff_add_mul_of_disjoint_vars`, unique multi-index decomposition for `c ∈ (P * Q).support`, support sumset equality `(P * Q).support = P.support + Q.support`, support cardinality multiplicativity `#(P * Q).support = #P.support * #Q.support`, and active-variable union `(P * Q).vars = P.vars ∪ Q.vars` under `[NoZeroDivisors R]`.
5. **Concrete witnesses over `ℤ`**: strict chain `supported ℤ ∅ < supported ℤ {0} < supported ℤ univ` on `Fin 2` and `#((1 + X 0) * (1 + X 1)).support = 4`.

**Main declarations**

- `MvPolynomial.supported_iInf`, `MvPolynomial.supported_sInf`, `MvPolynomial.supported_sInter`, `MvPolynomial.supported_inf`, `MvPolynomial.supported_iSup`, `MvPolynomial.supported_sSup`, `MvPolynomial.supported_sUnion`, `MvPolynomial.supported_sup`: complete lattice preservation of `MvPolynomial.supported`.
- `MvPolynomial.supportedCompleteLatticeHom`, `MvPolynomial.supportedOrderEmbedding`, `MvPolynomial.supported_inj`, `MvPolynomial.supported_inf_eq_bot_iff`, `MvPolynomial.supported_inf_eq_bot_iff_inter_eq_empty`: bundled `CompleteLatticeHom`, `OrderEmbedding` under `[Nontrivial R]`, injectivity, and disjointness criterion.
- `MvPolynomial.specializeCompl`, `MvPolynomial.complAlgEquiv`: partial specialization outside `s` and complement-bipartition `R`-algebra isomorphism.
- `MvPolynomial.specializeCompl_monomial`, `MvPolynomial.specializeCompl_monomial_eq_monomial`, `MvPolynomial.specializeCompl_mem_supported`, `MvPolynomial.specializeCompl_eq_self_iff`, `MvPolynomial.range_specializeCompl`, `MvPolynomial.specializeCompl_comp_specializeCompl`, `MvPolynomial.specializeCompl_idempotent`, `MvPolynomial.supportedEquivMvPolynomial_comp_specializeCompl_zero`, `MvPolynomial.sub_specializeCompl_mem_span`, `MvPolynomial.ker_specializeCompl`: retraction, monoid law, `killCompl` bridge, and kernel presentation of `MvPolynomial.specializeCompl`.
- `MvPolynomial.existsUnique_add_of_mem_support_mul_of_disjoint_vars`, `MvPolynomial.existsUnique_mem_support_add_of_mem_support_mul_of_disjoint_vars`, `MvPolynomial.eq_filter_vars_add_filter_vars_of_mem_support_mul`, `MvPolynomial.support_mul_eq_add_of_disjoint_vars`, `MvPolynomial.card_support_mul_of_disjoint_vars`, `MvPolynomial.support_mul_of_disjoint_vars`, `MvPolynomial.card_support_mul_of_disjoint_vars_of_noZeroDivisors`, `MvPolynomial.vars_mul_of_disjoint_vars`: support and variable identities for products in disjoint variables.
- `MvPolynomial.supported_empty_lt_supported_zero_int`, `MvPolynomial.supported_zero_lt_supported_univ_int`, `MvPolynomial.X_zero_mem_supported_zero_and_notMem_empty_int`, `MvPolynomial.X_one_mem_supported_univ_and_notMem_zero_int`, `MvPolynomial.card_support_one_add_X_zero_mul_one_add_X_one_int`: concrete witnesses over `ℤ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*


### Taylor Shift Automorphisms, Directional Forward Differences, and Polarization

`PaperLib.Algebra.MvPolynomial.Taylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/Taylor.lean) · 49 public theorems · 4 definitions · 527 lines

This module develops the automorphism-group representation of multivariate Taylor shifts, the directional and multi-increment forward difference operators on `MvPolynomial σ R`, their discrete Leibniz and degree-reduction calculus, and coordinate Stirling and factorial polarization formulas building on `TauCeti.RingTheory.MvPolynomial.OrderAt`, `TauCeti.RingTheory.MvPolynomial.HasseDeriv.Taylor`, and `TauCeti.Algebra.Group.ForwardDiff`:

1. **Taylor shift automorphisms and affine contravariant action (`MvPolynomial.taylorAlgEquiv`, `MvPolynomial.taylorAutHom`, `MvPolynomial.comap_taylor`)**: over a commutative ring `R`, the Taylor shifts `p ↦ p(X + a)` upgrade to `R`-algebra automorphisms `taylorAlgEquiv a` with inverse `taylorAlgEquiv (-a)`, assembling into an injective group homomorphism `taylorAutHom R σ : Multiplicative (σ → R) →* (MvPolynomial σ R ≃ₐ[R] MvPolynomial σ R)`. Under `MvPolynomial.comap`, `taylor a` acts on affine points `σ → R` by translation `x ↦ x + a` over every commutative semiring `R`.
2. **Directional and multi-increment forward differences (`MvPolynomial.fwdDiff`, `MvPolynomial.fwdDiffList`)**: the `R`-linear endomorphisms `Δ_h(p) = taylor h p - p` and their iterated list compositions commute pairwise, satisfy the discrete Leibniz identities `Δ_h(p * q) = taylor h p * Δ_h(q) + Δ_h(p) * q = p * Δ_h(q) + Δ_h(p) * q + Δ_h(p) * Δ_h(q)`, intertwine polynomial evaluation with functional forward differences `_root_.fwdDiff`, preserve top-degree coefficients in `taylor h p`, and strictly drop `totalDegree` by at least `1` at each step so `(fwdDiff h)^[k] p = 0` whenever `p.totalDegree < k`.
3. **Coordinate annihilation, Stirling power differences, and factorial polarization (`MvPolynomial.taylor_piSingle_of_notMem_vars`, `MvPolynomial.eval_zero_iterate_fwdDiff_X_pow`, `MvPolynomial.iterate_fwdDiff_X_pow_self`)**: coordinate shifts along `Pi.single i a` fix polynomials independent of `X i`, intertwine univariate polynomials `g.toMvPolynomial i` with univariate forward differences, evaluate `k`-th coordinate differences of `X i ^ m` at `0` to `k! * S(m, k)`, and polarize `(fwdDiff (Pi.single i 1))^[m] (X i ^ m)` to the constant polynomial `m!`.

**Main declarations**

- `MvPolynomial.taylor_injective_center`, `MvPolynomial.taylor_eq_taylor_iff`, `MvPolynomial.comap_taylor`: faithfulness and affine translation pullback of `MvPolynomial.taylor` over commutative semirings.
- `MvPolynomial.taylorAlgEquiv`, `MvPolynomial.taylorAutHom`, `MvPolynomial.taylorAutHom_injective`, `MvPolynomial.comapEquiv_taylorAlgEquiv`: Taylor shift `R`-algebra automorphisms and faithful translation representation over commutative rings.
- `MvPolynomial.fwdDiff`, `MvPolynomial.fwdDiffList`, `MvPolynomial.fwdDiff_comm`, `MvPolynomial.fwdDiff_mul`, `MvPolynomial.fwdDiff_mul_eq_add_mul`, `MvPolynomial.eval_iterate_fwdDiff`: directional and multi-increment forward difference operators, commutation, discrete Leibniz rules, and evaluation intertwining.
- `MvPolynomial.coeff_taylor_eq_coeff_of_totalDegree_le`, `MvPolynomial.coeff_fwdDiff_eq_zero_of_totalDegree_le`, `MvPolynomial.totalDegree_fwdDiff_le`, `MvPolynomial.totalDegree_iterate_fwdDiff_le`, `MvPolynomial.iterate_fwdDiff_eq_zero_of_totalDegree_lt`: top-degree Taylor invariance and degree reduction of forward differences.
- `MvPolynomial.taylor_piSingle_of_notMem_vars`, `MvPolynomial.fwdDiff_piSingle_of_notMem_vars`, `MvPolynomial.eval_zero_iterate_fwdDiff_toMvPolynomial`, `MvPolynomial.eval_zero_iterate_fwdDiff_aeval_X`, `MvPolynomial.eval_zero_iterate_fwdDiff_X_pow`, `MvPolynomial.iterate_fwdDiff_X_pow_self`: coordinate annihilation, Stirling power formula, and exact factorial polarization.
- `MvPolynomial.fwdDiff_X_zero_sq_mul_X_one`, `MvPolynomial.iterate_two_fwdDiff_X_zero_sq_mul_X_one`, `MvPolynomial.fwdDiff_one_iterate_two_fwdDiff_X_zero_sq_mul_X_one`: concrete forward-difference witnesses in `MvPolynomial (Fin 2) ℤ`.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*


### Monomial-Weighted Bilinear Forms, Shift-Adjoint Differential Operators, and Multi-Index Splittings

`PaperLib.Algebra.MvPolynomial.WeightedBilin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/WeightedBilin.lean) · 66 public theorems · 8 definitions · 1,148 lines

This module develops multiplicative monomial weights, diagonal weighted symmetric bilinear forms, elementary variable-shift differential operators and their division-free polynomial adjoints, iterated partial-derivative constant-term pairings on monomials, finite ordered multi-index decompositions, and multiset multiplicity-factorial symmetry factors across `MvPolynomial`, `Finsupp`, and `Multiset`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Multiplicative monomial weights and diagonal weighted bilinear forms**: for any index type `σ`, commutative semiring `R`, and per-variable weight `s : σ → R`, `monomialProdWeight s α` evaluates `∏ k ∈ α.support, s k ^ α k`, and `weightedBilin s` defines the symmetric `R`-bilinear pairing making distinct monomials orthogonal with diagonal weight `monomialProdWeight s α`, satisfying the monic cut-shift factorization and orthogonal monomial basis recovery over fields.
2. **Elementary variable-shift differential operators and iterated `pderiv` pairings**: `elementaryShift i j` applies `X j * pderiv i`, while `elementaryShiftAdjoint w i j` acts on monomials without division, satisfying the characteristic-free cleared-denominator adjoint identity `s i * weightedBilin s (elementaryShift i j p) q = weightedBilin s p (elementaryShiftAdjoint (s j) i j q)` and matching the differential quotient in characteristic zero; `foldlPderiv` computes sequential partial derivatives via `degreeFactorialProd` and Hasse derivatives.
3. **Finite ordered multi-index decompositions and multiset symmetry factors**: `Finsupp.orderedDecompositions n β` enumerates all `γ : Fin n → (σ →₀ ℕ)` summing to `β`, and `Multiset.countFactorialProd F` evaluates `∏ x ∈ F.toFinset, (F.count x)!`, satisfying the division-free tuple-counting and permutation-stabilizer cardinality identities.

**Main definitions**

- `MvPolynomial.monomialProdWeight`: multiplicative monomial weight `∏ k ∈ α.support, s k ^ α k`.
- `MvPolynomial.weightedBilin`: symmetric `R`-bilinear form diagonal in the monomial basis with diagonal entries `monomialProdWeight s α`.
- `MvPolynomial.elementaryShift`, `MvPolynomial.elementaryShiftAdjoint`: elementary variable-shift derivation `X j * pderiv i` and its division-free polynomial adjoint.
- `MvPolynomial.degreeFactorialProd`, `MvPolynomial.foldlPderiv`: multi-index factorial product and sequential formal partial derivative operator.
- `Finsupp.orderedDecompositions`: finite set of ordered `n`-tuples summing to `β : σ →₀ ℕ`.
- `Multiset.countFactorialProd`: multiplicity-factorial symmetry factor `∏ x ∈ F.toFinset, (F.count x)!`.

**Main results**

- `MvPolynomial.monomialProdWeight_add`, `MvPolynomial.monomialProdWeight_sum`, `MvPolynomial.monomialProdWeight_ne_zero`: multiplicativity and nonvanishing of monomial weights.
- `MvPolynomial.weightedBilin_comm`, `MvPolynomial.weightedBilin_monomial`, `MvPolynomial.weightedBilin_monomial_mul_monomial`, `MvPolynomial.eq_sum_weightedBilin_div_monomial`: symmetry, monomial orthogonality, cut-shift factorization, and orthogonal monomial basis recovery over fields.
- `MvPolynomial.mul_weightedBilin_elementaryShift`, `MvPolynomial.weightedBilin_elementaryShift_eq`, `MvPolynomial.elementaryShiftAdjoint_monomial_eq_div_X_mul_pderiv`: characteristic-free shift-adjointness and characteristic-zero differential-quotient representation.
- `MvPolynomial.foldlPderiv_eq_degreeFactorialProd_smul_hasseDeriv`, `MvPolynomial.constantCoeff_foldlPderiv_ofFn_monomial`, `MvPolynomial.weightedBilin_foldlPderiv_ofFn_monomial_one`: Hasse-derivative reduction and constant-term extraction for sequential partial derivatives.
- `Finsupp.mem_orderedDecompositions`, `Finsupp.sum_orderedDecompositions_two`: membership and antidiagonal correspondence for ordered multi-index decompositions.
- `Multiset.countFactorialProd_mul_countPerms`, `Multiset.card_filter_ofFn_coe_mul_countFactorialProd`, `Multiset.card_perm_stabilizer_eq_countFactorialProd`: multinomial orbit and permutation stabilizer cardinality identities.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*


