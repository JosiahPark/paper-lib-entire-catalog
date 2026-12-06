# Dual Number

Area `PaperLib.Algebra.DualNumber` of DeepMind's PaperLib: 7 modules, 351 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 68 | Conjugation, Trace and Norm, Unit Decomposition, Nilpotents, and Coefficient Equivalences |
| `Grading` | 63 | Internal Gradings, Homogeneous Maps, Koszul Twists, and the Degree-One Grading on Dual Numbers |
| `LocalRing` | 37 | Local Chain-Ring Structure and Polynomial Projections over Dual Numbers |
| `Matrix` | 31 | Matrices over Dual Numbers, Jacobi's Determinant Formula, and First-Order Matrix Inversion |
| `Order` | 68 | Lexicographic Order, Appreciable Units, Dual Absolute Value, and Dual Square Root |
| `Polynomial` | 35 | First-Order Taylor Calculus and Truncated Polynomial Quotients on Dual Numbers |
| `Trace` | 49 | Explicit Frobenius Duality, Dual Basis, Casimir Element, and Self-Orthogonality on Dual Numbers |

### Conjugation, Trace and Norm, Unit Decomposition, Nilpotents, and Coefficient Equivalences

`PaperLib.Algebra.DualNumber.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DualNumber/Basic.lean) · 68 public theorems · 7 definitions · 682 lines

This module develops foundational algebraic structure on the dual numbers `R[ε]` (`DualNumber R`) over general rings and commutative rings, building on `Mathlib.Algebra.DualNumber`, `Mathlib.RingTheory.DualNumber`, and `TauCeti.Algebra.DualNumber`:

1. **Dual conjugation (`DualNumber.conj`, `DualNumber.conjAlgEquiv`)**: the canonical involution `a + b ε ↦ a - b ε`, packaged over any `R`-algebra `A` (`[CommSemiring R] [Ring A]`) as a self-inverse `R`-algebra automorphism `A[ε] ≃ₐ[R] A[ε]`, with fixed-point criteria (`conj z = z ↔ 2 • z.snd = 0`, simplifying to `z.snd = 0` when `A` is `ℕ`-torsion-free or `2` is regular) and naturality with `AlgHom.dualNumberMap`.
2. **Norm and trace (`DualNumber.normMonoidHom`, `DualNumber.algebraTrace`)**: norm identity `z * conj z = inl (z.fst * z.fst)` for commuting coordinates, multiplicative norm homomorphism `R[ε] →* R` (`z ↦ z.fst ^ 2`), linear trace form `R[ε] →ₗ[R] R` (`z ↦ 2 • z.fst`), and agreement with `LinearMap.trace` and `LinearMap.det` of `LinearMap.mulLeft R z` computed on `TauCeti.dualNumberBasis R`, together with the quadratic Cayley–Hamilton identity `z ^ 2 - inl (algebraTrace R z) * z + inl (normMonoidHom R z) = 0`.
3. **Explicit unit-group decomposition (`DualNumber.expEps`, `DualNumber.unitsEquiv`)**: embedding `Multiplicative R →* R[ε]ˣ` (`b ↦ 1 + b ε`) and explicit multiplicative isomorphism `R[ε]ˣ ≃* Rˣ × Multiplicative R` over any commutative ring `R`.
4. **Nilpotents, nilradical, and non-zero-divisors**: over reduced semirings, `IsNilpotent z` is equivalent to `z.fst = 0` and to `ε ∣ z`, identifying `nilradical R[ε]` with `Ideal.span {ε}` and `TrivSqZeroExt.kerIdeal R R`; over nontrivial zero-divisor-free semirings (including integral domains), `z ∈ nonZeroDivisors R[ε] ↔ z.fst ≠ 0`.
5. **Coefficient algebra equivalences (`AlgEquiv.dualNumberCongr`)**: functoriality of `A ↦ A[ε]` on `AlgEquiv` via `AlgHom.dualNumberMap` and compatibility with base change `TauCeti.dualNumberAlgebraTensorAlgEquiv`.

**Main declarations**

- `DualNumber.conj`, `DualNumber.conjAlgEquiv`: dual conjugation and its `R`-algebra automorphism.
- `DualNumber.conj_eq_self_iff`, `DualNumber.conj_eq_self_iff_snd_eq_zero`, `DualNumber.conj_eq_self_iff_of_isRegular_two`: fixed-point characterizations of `DualNumber.conj`.
- `DualNumber.mul_conj_of_commute`, `DualNumber.mul_conj`, `DualNumber.normMonoidHom`, `DualNumber.algebraTrace`, `DualNumber.trace_mulLeft`, `DualNumber.det_mulLeft`, `DualNumber.sq_sub_algebraTrace_mul_add_normMonoidHom`: norm and trace forms, left-multiplication trace/determinant formulas, and Cayley–Hamilton identity.
- `DualNumber.expEps`, `DualNumber.unitsEquiv`: infinitesimal exponential unit homomorphism and multiplicative decomposition `R[ε]ˣ ≃* Rˣ × Multiplicative R`.
- `DualNumber.isNilpotent_iff_fst_eq_zero`, `DualNumber.isNilpotent_iff_eps_dvd_of_isReduced`, `DualNumber.span_eps_eq_kerIdeal`, `DualNumber.nilradical_eq_span_eps`, `DualNumber.mem_nonZeroDivisors_iff`: nilpotent, nilradical, and non-zero-divisor criteria.
- `AlgEquiv.dualNumberCongr`, `AlgEquiv.dualNumberCongr_dualNumberAlgebraTensorAlgEquiv`: functoriality on `AlgEquiv` and compatibility with base change.
- `DualNumber.unitsEquiv_int_witness`, `DualNumber.isNilpotent_and_not_isNilpotent_int_witness`: concrete non-vacuity witnesses over `ℤ`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Ringel & Zhang 2016](https://doi.org/10.1016/j.jalgebra.2016.12.001), *Representations of quivers over the algebra of dual numbers*; [Palmér & Roos 1973](https://doi.org/10.1016/0021-8693(73)90113-0), *Explicit formulae for the global homological dimensions of trivial extensions of rings*


### Internal Gradings, Homogeneous Maps, Koszul Twists, and the Degree-One Grading on Dual Numbers

`PaperLib.Algebra.DualNumber.Grading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DualNumber/Grading.lean) · 63 public theorems · 12 definitions · 748 lines

This module bridges `TauCeti.Algebra.DualNumber.Grading` (where scalars sit in degree `0` and the infinitesimal generator `ε` sits in degree `2`) with the bundled internal-grading, homogeneous-map, shift, and Koszul-twist infrastructure of `TauCeti.LinearAlgebra.Graded` and `TauCeti.Algebra.Module.GradedModule.Internal`, and complements it with the standard degree-one grading `DualNumber.unitGrade` in which `deg 1 = 0` and `deg ε = 1`.

**Main declarations**

- `TauCeti.dualNumberInternalGrading`, `TauCeti.dualNumberIntegerInternalGrading`: bundled `ℕ`- and `ℤ`-indexed `TauCeti.InternalGrading` structures for the degree-two grading on `DualNumber R`.
- `TauCeti.isHomogeneous_mulLeft_eps_dualNumberGrade`, `TauCeti.isHomogeneous_mulLeft_eps_dualNumberIntegerGrade`, `TauCeti.isHomogeneous_fstHom_dualNumberIntegerGrade`, `TauCeti.isHomogeneous_sndHom_dualNumberIntegerGrade`, `TauCeti.isHomogeneous_inl_comp_fst_dualNumberGrade`, `TauCeti.isHomogeneous_inr_comp_snd_dualNumberGrade`, `TauCeti.isHomogeneous_dualNumberMap_dualNumberGrade`, `TauCeti.isHomogeneous_dualNumberMap_dualNumberIntegerGrade`: degrees and homogeneity of canonical multiplication, projection, inclusion, and functorial maps in the degree-two grading.
- `TauCeti.koszulTwist_dualNumberIntegerInternalGrading`: in the degree-two integer grading over a commutative ring, `InternalGrading.koszulTwist` is `LinearMap.id` for every parameter `q : ℤ`.
- `DualNumber.unitGrade`, `DualNumber.unitIntegerGrade`: the degree-one `ℕ`- and `ℤ`-gradings on `R[ε]` placing scalars in degree `0` and `R · ε` in degree `1`.
- `DualNumber.unitGradedMonoid`, `DualNumber.isInternal_unitGrade`, `DualNumber.unitGradedAlgebra`, `DualNumber.unitIntegerGradedAlgebra`, `DualNumber.unitInternalGrading`, `DualNumber.unitIntegerInternalGrading`: graded monoid, internal direct sum, `GradedAlgebra`, and `InternalGrading` structures for the degree-one grading.
- `DualNumber.koszulTwist_unitIntegerInternalGrading_eps`, `DualNumber.fst_koszulTwist_unitIntegerInternalGrading`, `DualNumber.snd_koszulTwist_unitIntegerInternalGrading`, `DualNumber.koszulTwist_one_unitIntegerInternalGrading_apply`: action of `koszulTwist` in the degree-one grading and realization of `q = 1` as dual conjugation.
- `DualNumber.exists_mem_and_not_mem_unitGrade_int`, `DualNumber.koszulTwist_one_unitIntegerInternalGrading_int_ne_id`, `DualNumber.koszulTwist_even_vs_unit_int`: concrete witnesses over `ℤ[ε]`.

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Ringel & Zhang 2016](https://doi.org/10.1016/j.jalgebra.2016.12.001), *Representations of quivers over the algebra of dual numbers*; [Palmér & Roos 1973](https://doi.org/10.1016/0021-8693(73)90113-0), *Explicit formulae for the global homological dimensions of trivial extensions of rings*


### Local Chain-Ring Structure and Polynomial Projections over Dual Numbers

`PaperLib.Algebra.DualNumber.LocalRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DualNumber/LocalRing.lean) · 37 public theorems · 4 definitions · 402 lines

This module establishes the local principal ideal chain-ring structure of `DualNumber F` (`F[ε]`, with `ε ^ 2 = 0`) over a field `F`, together with canonical scalar and infinitesimal polynomial projections on `(DualNumber R)[X]`:

1. **Cardinality, units, and local chain-ring structure of `DualNumber F`**: `DualNumber.natCard_eq_sq`, `DualNumber.isUnit_one_add_eps`, `DualNumber.isUnit_iff_fst_ne_zero`, `DualNumber.isLocalRing`, the three-element ideal chain `⊥ ⊂ Ideal.span {ε} ⊂ ⊤` (`DualNumber.ideal_eq_bot_or_span_eps_or_top`), `DualNumber.isPrincipalIdealRing`, characteristic inheritance `DualNumber.charP`, and finite-field length coprimality `DualNumber.isUnit_natCast_iff_coprime_card`.
2. **Scalar and infinitesimal polynomial maps over `DualNumber R`**: `DualNumber.fstPolyHom : (DualNumber R)[X] →+* R[X]`, `DualNumber.inlPolyHom : R[X] →+* (DualNumber R)[X]`, `DualNumber.epsPolyMap : R[X] →ₗ[R] (DualNumber R)[X]`, and `DualNumber.sndPolyMap : (DualNumber R)[X] →ₗ[R] R[X]`, with the unique decomposition `f = inlPolyHom (fstPolyHom f) + C ε * inlPolyHom (sndPolyMap f)` and degree/monicity/reverse preservation lemmas.
3. **Concrete non-vacuity witnesses** over `ZMod 3`.

**Main declarations**

- `DualNumber.natCard_eq_sq`, `DualNumber.isUnit_one_add_eps`, `DualNumber.isUnit_iff_fst_ne_zero`
- `DualNumber.isLocalRing`, `DualNumber.ideal_eq_bot_or_span_eps_or_top`, `DualNumber.isPrincipalIdealRing`, `DualNumber.charP`, `DualNumber.isUnit_natCast_iff_coprime_card`
- `DualNumber.fstPolyHom`, `DualNumber.inlPolyHom`, `DualNumber.epsPolyMap`, `DualNumber.sndPolyMap`, `DualNumber.eq_inlPolyHom_add_eps_mul`, `DualNumber.inlPolyHom_add_eps_mul_inj`
- `DualNumber.monic_inlPolyHom_add_eps_mul`, `DualNumber.natDegree_inlPolyHom_add_eps_mul`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Ringel & Zhang 2016](https://doi.org/10.1016/j.jalgebra.2016.12.001), *Representations of quivers over the algebra of dual numbers*


### Matrices over Dual Numbers, Jacobi's Determinant Formula, and First-Order Matrix Inversion

`PaperLib.Algebra.DualNumber.Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DualNumber/Matrix.lean) · 31 public theorems · 0 definitions · 461 lines

This file develops the entrywise and algebraic calculus of matrices over the dual numbers `R[ε]`, extending Mathlib's `Matrix.dualNumberEquiv : Matrix n n R[ε] ≃ₐ[R] (Matrix n n R)[ε]` and TauCeti's `TauCeti.Algebra.DualNumber.Matrix`:

1. **Entrywise decomposition, products, and powers**: splitting `Matrix.dualNumberEquiv.symm` as `A.map inl + B.map inr`, products of scalar and infinitesimal matrices over arbitrary semirings, the action of `A.map inl + B.map inr` on dual vectors (`*ᵥ` and `ᵥ*`), and the binomial formula `(1 + M.map inr) ^ k = 1 + (k • M).map inr`.
2. **Trace and transpose compatibility**: scalar and infinitesimal parts of `Matrix.trace`, trace of `Matrix.dualNumberEquiv.symm`, and compatibility of `Matrix.dualNumberEquiv` with transpose.
3. **Jacobi's first-order determinant variation**: over any commutative ring `R`, `det (1 + M.map inr) = 1 + inr (trace M)`, and for arbitrary square matrices `A, B`, `det (A.map inl + B.map inr) = inl (det A) + inr (trace (adjugate A * B))` (proved without invertibility or characteristic assumptions), specializing when `IsUnit A.det` to `det A * trace (A⁻¹ * B)`.
4. **Invertibility and explicit first-order matrix inverse**: invertibility of `1 + M.map inr` with explicit inverse `1 - M.map inr`, characterization `IsUnit M ↔ IsUnit (M.map fst)` for `M : Matrix n n R[ε]`, and the explicit inverse formula `(A.map inl + B.map inr)⁻¹ = A⁻¹.map inl - (A⁻¹ * B * A⁻¹).map inr` when `IsUnit A.det`, plus a concrete `Fin 2` integer witness.

**Main declarations**

- `Matrix.dualNumberEquiv_symm_eq_map_inl_add_map_inr`: `dualNumberEquiv.symm d` splits into `d.fst.map inl + d.snd.map inr`.
- `Matrix.map_inl_add_map_inr_mulVec`, `Matrix.vecMul_map_inl_add_map_inr`: dual matrix-vector multiplication formulas.
- `Matrix.one_add_map_inr_pow`: `(1 + M.map inr) ^ k = 1 + (k • M).map inr`.
- `Matrix.fst_trace`, `Matrix.snd_trace`, `Matrix.dualNumberEquiv_transpose`: trace and transpose compatibility with dual-number components.
- `Matrix.det_one_add_map_inr`: `det (1 + M.map inr) = 1 + inr (trace M)`.
- `Matrix.det_map_inl_add_map_inr`: Jacobi's determinant formula `det (A.map inl + B.map inr) = inl (det A) + inr (trace (adjugate A * B))`.
- `Matrix.snd_det_map_inl_add_map_inr_of_isUnit_det`: invertible-base specialization `(det (A.map inl + B.map inr)).snd = det A * trace (A⁻¹ * B)`.
- `Matrix.isUnit_one_add_map_inr`: `1 + M.map inr` is a unit over any ring.
- `Matrix.isUnit_dualNumber_iff`: `IsUnit M ↔ IsUnit (M.map fst)` for `M : Matrix n n R[ε]`.
- `Matrix.nonsing_inv_map_inl_add_map_inr`: explicit nonsingular inverse `(A.map inl + B.map inr)⁻¹ = A⁻¹.map inl - (A⁻¹ * B * A⁻¹).map inr` when `IsUnit A.det`.
- `Matrix.exists_fin_two_int_dual_matrix_unit_and_nonunit`: non-vacuity witness on `Matrix (Fin 2) (Fin 2) ℤ[ε]`.

**Sources**: [Magnus & Neudecker 2019](https://doi.org/10.1002/9781119541219), *Matrix Differential Calculus with Applications in Statistics and Econometrics*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Wei, Ding & Wei 2024](https://doi.org/10.1137/23m1556642), *Singular Value Decomposition of Dual Matrices and its Application to Traveling Wave Identification in the Brain*; [Udwadia, Pennestri & de Falco 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103878), *Do all dual matrices have dual Moore–Penrose generalized inverses ?*; [Qi & Cui 2024](https://doi.org/10.1137/24m1652234), *Eigenvalues of Dual Hermitian Matrices with Application in Formation Control*


### Lexicographic Order, Appreciable Units, Dual Absolute Value, and Dual Square Root

`PaperLib.Algebra.DualNumber.Order` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DualNumber/Order.lean) · 68 public theorems · 14 definitions · 926 lines

Flags: 1 formalization caveat

This module equips the dual numbers `R[ε]` (`DualNumber R = TrivSqZeroExt R R`) with the lexicographic order induced by an order on `R` (`a + b ε ≤ c + d ε ↔ a < c ∨ (a = c ∧ b ≤ d)`), and develops ordered-algebraic structure, non-Archimedean phenomena, dual absolute values, and real dual square roots.

**Main declarations**

- `DualNumber.instLE`, `DualNumber.instLT`, `DualNumber.instPreorder`, `DualNumber.instPartialOrder`, `DualNumber.instLinearOrder`: scoped lexicographic order instances on `R[ε]` via `Prod.Lex` (`open scoped DualNumber.Order`), with decidability transferred directly from `Prod.Lex.decidable` and `instDecidableEq`.
- `DualNumber.le_def`, `DualNumber.lt_def`, `DualNumber.inl_le_inl_iff`, `DualNumber.inl_lt_inl_iff`, `DualNumber.inr_le_inr_iff`, `DualNumber.inr_lt_inr_iff`, `DualNumber.nonneg_iff`, `DualNumber.pos_iff`, `DualNumber.fst_mono`, `DualNumber.lt_of_fst_lt`, `DualNumber.eps_pos`: coordinate characterizations, monotonicity of `fst`, and positivity of `ε`.
- `DualNumber.instIsOrderedAddMonoid`, `DualNumber.instIsOrderedCancelAddMonoid`: scoped translation invariance of the lexicographic order on `R[ε]` (`open scoped DualNumber.Order`).
- `DualNumber.IsAppreciable`, `DualNumber.IsInfinitesimal`, `DualNumber.instDecidableIsAppreciable`, `DualNumber.instDecidableIsInfinitesimal`, `DualNumber.isUnit_iff_isAppreciable`, `DualNumber.ringInverse_of_isAppreciable`, `DualNumber.mul_ringInverse_of_isAppreciable`, `DualNumber.ringInverse_mul_of_isAppreciable`: appreciable and infinitesimal dual numbers, decidability, and explicit `Ring.inverse` over fields.
- `DualNumber.mul_nonneg`, `DualNumber.sq_nonneg`, `DualNumber.mul_pos_of_isAppreciable_left`, `DualNumber.mul_pos_of_isAppreciable_right`, `DualNumber.mul_pos_of_isAppreciable`, `DualNumber.mul_le_mul_of_nonneg_left`, `DualNumber.mul_le_mul_of_nonneg_right`, `DualNumber.sq_le_sq_of_nonneg`, `DualNumber.ringInverse_pos_of_pos_of_isAppreciable`, `DualNumber.isAppreciable_ringInverse`: ordered multiplication, inversion positivity, and monotonicity on the nonnegative cone.
- `DualNumber.inr_lt_inl_of_pos`, `DualNumber.not_exists_isGreatest_range_inr`, `DualNumber.not_exists_isLUB_range_inr`: non-Archimedean domination of `inr` by positive scalars and failure of Dedekind completeness for `K[ε]`.
- `DualNumber.dualAbs`, `DualNumber.dualAbs_nonneg`, `DualNumber.dualAbs_eq_self`, `DualNumber.dualAbs_add_le`, `DualNumber.dualAbs_mul`, `DualNumber.sq_dualAbs`, `DualNumber.dualAbs_of_isAppreciable_real`: lexicographic absolute value on `R[ε]`.
- `DualNumber.dualSqrt`, `DualNumber.sq_dualSqrt`, `DualNumber.dualSqrt_sq_eq_dualAbs`, `DualNumber.dualSqrt_mul`, `DualNumber.dualSqrt_mono`: principal square root on `ℝ[ε]`.
- `DualNumber.eps_mul_eps_witness`, `DualNumber.dualSqrt_sq_eps_ne_dualAbs_eps`, `DualNumber.dualSqrt_real_witness`: sharpness and non-vacuity witnesses.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Qi & Cui 2024](https://doi.org/10.1137/24m1652234), *Eigenvalues of Dual Hermitian Matrices with Application in Formation Control*; [Wei, Ding & Wei 2024](https://doi.org/10.1137/23m1556642), *Singular Value Decomposition of Dual Matrices and its Application to Traveling Wave Identification in the Brain*


### First-Order Taylor Calculus and Truncated Polynomial Quotients on Dual Numbers

`PaperLib.Algebra.DualNumber.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DualNumber/Polynomial.lean) · 35 public theorems · 3 definitions · 507 lines

This module develops polynomial and multivariate polynomial evaluation over the dual numbers `A[ε]` (`DualNumber A`) together with canonical quotient-algebra presentations of `R[ε]`, building on `Mathlib.Algebra.DualNumber`, `Mathlib.Algebra.Polynomial.Taylor`, `Mathlib.RingTheory.AdjoinRoot`, and `TauCeti.Algebra.DualNumber.Polynomial`:

1. **Univariate first-order Taylor expansion (`DualNumber.aeval_inl_add_inr`)**: over any commutative `R`-algebra `A` (`[CommSemiring R] [CommSemiring A] [Algebra R A]`), evaluating a univariate polynomial `p : R[X]` at `inl a + inr b = a + b ε` yields `inl (aeval a p) + inr (aeval a p.derivative * b)`, without requiring subtraction on `R` or `A`. Together with `TauCeti`'s `DualNumber.aeval_eps`, this identifies the vanishing locus and ideal kernel of `aeval (ε : R[ε])` with `Ideal.span {X ^ 2}`.
2. **Truncated polynomial presentations (`DualNumber.adjoinRootXSqAlgEquiv`, `DualNumber.quotientSpanXSqAlgEquiv`, `DualNumber.adjoinRootSubCSqAlgEquiv`)**: explicit `R`-algebra isomorphisms `AdjoinRoot (X ^ 2 : R[X]) ≃ₐ[R] R[ε]`, `(R[X] ⧸ Ideal.span {X ^ 2}) ≃ₐ[R] R[ε]`, and the shifted jet presentation `AdjoinRoot ((X - C c) ^ 2 : R[X]) ≃ₐ[R] R[ε]` sending `root ((X - C c) ^ 2)` to `inl c + ε` and `mk ((X - C c) ^ 2) p` to `inl (p.eval c) + inr (p.derivative.eval c)`.
3. **Multivariate directional Taylor expansion (`MvPolynomial.aeval_inl_add_inr_finsupp`, `MvPolynomial.aeval_inl_add_inr_vars`)**: over any commutative `R`-algebra `A` (`[CommSemiring R] [CommSemiring A] [Algebra R A]`), evaluating `p : MvPolynomial σ R` at a perturbed tuple `i ↦ inl (a i) + inr (b i)` expands in scalar and directional partial-derivative parts, both along a finitely supported perturbation `b : σ →₀ A` and along an arbitrary perturbation `b : σ → A` summed over `p.vars`.

**Main declarations**

- `DualNumber.aeval_inl_add_inr`, `DualNumber.fst_aeval_inl_add_inr`, `DualNumber.snd_aeval_inl_add_inr`, `DualNumber.aeval_inl_add_smul_eps`: univariate first-order Taylor formula on `A[ε]` over commutative semirings.
- `DualNumber.aeval_eps_eq_zero_iff`, `DualNumber.ker_aeval_eps`: kernel of `aeval (ε : R[ε])` as `Ideal.span {X ^ 2}`.
- `DualNumber.adjoinRootXSqAlgEquiv`, `DualNumber.quotientSpanXSqAlgEquiv`, `DualNumber.adjoinRootSubCSqAlgEquiv`: explicit `R`-algebra equivalences with truncated and shifted polynomial quotients.
- `MvPolynomial.aeval_inl_add_inr_finsupp`, `MvPolynomial.aeval_inl_add_inr_vars`: multivariate first-order directional Taylor expansion over `A[ε]`.
- `DualNumber.adjoinRootSubCSqAlgEquiv_int_witness`, `MvPolynomial.aeval_inl_add_inr_vars_nat_int_witness`: concrete non-vacuity witnesses over `ℤ`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Explicit Frobenius Duality, Dual Basis, Casimir Element, and Self-Orthogonality on Dual Numbers

`PaperLib.Algebra.DualNumber.Trace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/DualNumber/Trace.lean) · 49 public theorems · 3 definitions · 578 lines

This module extends `TauCeti.Algebra.DualNumber.Trace` (which constructs the symmetric associative perfect Frobenius pairing `TauCeti.dualNumberTracePairing` sending `(x, y)` to `(x * y).snd`) with explicit duality formulas, basis transport, Frobenius Casimir structure, isotropic submodule identities over any commutative semiring `R`, and an exact comparison with the Frobenius theory of `QuadraticAlgebra R 0 0` over any commutative ring `R`:

1. **Explicit Frobenius self-duality (`DualNumber.frobeniusDualEquiv`)**: constructive inverse formula `f ↦ inl (f ε) + inr (f 1)` for `R[ε] ≃ₗ[R] Module.Dual R R[ε]`, bridge to Mathlib's non-constructive `LinearMap.toPerfPair`, and coordinate/functional reconstruction identities. Unlike `QuadraticAlgebra.traceDualEquiv` (which uses the endomorphism trace pairing `(x, y) ↦ trace (x * y)` and requires `IsUnit (discr a b)` over a commutative ring — failing identically for `R[ε] ≃ₐ[R] QuadraticAlgebra R 0 0` since `discr 0 0 = 0`), `DualNumber.frobeniusDualEquiv` uses the infinitesimal-coordinate Frobenius pairing `TauCeti.dualNumberTracePairing` and holds unconditionally over every commutative semiring `R`.
2. **Pairing-dual basis (`DualNumber.dualTraceBasis`)**: the swapped basis `(ε, 1)` dual to `TauCeti.dualNumberBasis R = (1, ε)` under `dualNumberTracePairing`, identifying `frobeniusDualEquiv ∘ dualTraceBasis` with `(dualNumberBasis R).dualBasis` and factoring `(dualNumberBasis R).toDualEquiv`.
3. **Frobenius Casimir element (`DualNumber.casimir`)**: the symmetric Casimir tensor `c = 1 ⊗ₜ ε + ε ⊗ₜ 1 ∈ R[ε] ⊗[R] R[ε]`, its `R[ε]`-bimodule centrality `(z ⊗ 1) c = (1 ⊗ z) c`, counit-comultiplication (snake) identities under `TensorProduct.lid` and `TensorProduct.rid`, tensor-algebra powers `c * c = 2 • (ε ⊗ₜ ε)` and `c ^ 3 = 0`, and non-separability (`μ(c) = 2 • ε` is nilpotent of square zero and `μ(c) ≠ 1` when `Nontrivial R`).
4. **Lagrangian self-orthogonality**: both `ker fstHom = R · ε` (the scalar-restricted ideal `(Ideal.span {ε}).restrictScalars R`) and `ker sndHom = R · 1` equal their own orthogonal complements under `dualNumberTracePairing`.
5. **Comparison with `QuadraticAlgebra.Frobenius`**: over any commutative ring `R`, transport along `QuadraticAlgebra.algEquivDualNumber : QuadraticAlgebra R 0 0 ≃ₐ[R] R[ε]` identifies `TauCeti.dualNumberTracePairing`, `DualNumber.frobeniusDualEquiv`, `DualNumber.dualTraceBasis`, and `DualNumber.casimir` with `QuadraticAlgebra.imPairing 0 0`, `QuadraticAlgebra.imDualEquiv 0 0`, `QuadraticAlgebra.imDualBasis 0 0`, and `QuadraticAlgebra.imCasimir 0 0`, while over any nontrivial commutative ring `R` the endomorphism trace pairing `QuadraticAlgebra.tracePairing 0 0` is neither Frobenius nor perfect (`discr 0 0 = 0` is never a unit), distinguishing `DualNumber.frobeniusDualEquiv` sharply from `QuadraticAlgebra.traceDualEquiv`.

**Main declarations**

- `DualNumber.frobeniusDualEquiv`: explicit `R`-linear equivalence `R[ε] ≃ₗ[R] Module.Dual R R[ε]` induced by `TauCeti.dualNumberTracePairing R`, with inverse `f ↦ inl (f ε) + inr (f 1)`.
- `DualNumber.frobeniusDualEquiv_eq_toPerfPair`, `DualNumber.eq_tracePairing_smul_add`, `DualNumber.dual_eq_apply_smul_frobeniusDualEquiv`: agreement with `LinearMap.toPerfPair` and reconstruction formulas in `R[ε]` and `Module.Dual R R[ε]`.
- `DualNumber.dualTraceBasis`, `DualNumber.dualNumberTracePairing_basis_dualTraceBasis`, `DualNumber.frobeniusDualEquiv_dualTraceBasis`, `DualNumber.basis_equiv_dualTraceBasis_trans_frobeniusDualEquiv`: the Frobenius-dual basis `(ε, 1)` and its compatibility with `dualBasis` and `toDualEquiv`.
- `DualNumber.casimir`, `DualNumber.comm_casimir`, `DualNumber.rTensor_mulLeft_casimir_eq_lTensor`, `DualNumber.lid_rTensor_tracePairing_casimir`, `DualNumber.rid_lTensor_tracePairing_casimir`, `DualNumber.casimir_sq`, `DualNumber.casimir_pow_three`, `DualNumber.mul'_casimir`, `DualNumber.isNilpotent_mul'_casimir`, `DualNumber.mul'_casimir_ne_one`: Casimir symmetry, centrality, snake identities, tensor-algebra nilpotency, and failure of separability.
- `DualNumber.orthogonal_ker_fstHom_eq_self`, `DualNumber.orthogonal_ker_sndHom_eq_self`, `DualNumber.orthogonal_span_eps_eq_self`, `DualNumber.setOf_forall_mem_span_eps_tracePairing_eq_zero`: self-orthogonality of `(ε)` and the scalar subalgebra.
- `DualNumber.dualNumberTracePairing_algEquivDualNumber`, `DualNumber.frobeniusDualEquiv_algEquivDualNumber`, `DualNumber.frobeniusDualEquiv_eq_trans_imDualEquiv`, `DualNumber.algEquivDualNumber_imDualBasis`, `DualNumber.map_imCasimir_eq_casimir`, `DualNumber.not_isPerfPair_quadraticAlgebra_tracePairing_zero`: exact identification with the imaginary-part Frobenius structure on `QuadraticAlgebra R 0 0` and contrast with the degenerate endomorphism trace pairing `QuadraticAlgebra.tracePairing 0 0`.
- `DualNumber.exists_mem_and_not_mem_orthogonal_span_eps_int`, `DualNumber.casimir_frob_not_separable_int`: concrete witnesses over `ℤ[ε]`.

**Sources**: [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Ringel & Zhang 2016](https://doi.org/10.1016/j.jalgebra.2016.12.001), *Representations of quivers over the algebra of dual numbers*


