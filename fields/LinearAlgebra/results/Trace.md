# Trace

Area `PaperLib.LinearAlgebra.Trace` of DeepMind's PaperLib: 10 modules, 442 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Intertwining` | 55 | Intertwining Subquotient Endomorphisms and Fowler–Guest Trace Identities |
| `Lefschetz` | 59 | Alternating Lefschetz Traces and Graded Euler–Poincaré Characteristics |
| `Monomial` | 38 | Monomial Permutation Endomorphisms, Fixed-Point Traces, and Orbit Counting |
| `Reynolds` | 19 | Finite-Order Reynolds Projectors and Symmetry-Adapted Maxwell–Calladine Counting |
| `ScaledSection` | 49 | Scaled Linear Sections and Trace-Kernel Direct-Sum Splittings |
| `UnimodularTrace/Basic` | 42 | Rescaled Chebyshev Polynomials and Tridiagonal Toeplitz Matrices |
| `UnimodularTrace/ChebyshevPower` | 40 | Chebyshev Power Formulas, Kolář–Ali Trace Identities, and Checkerboard Unimodular Semigroups |
| `UnimodularTrace/SpectralClassification` | 43 | Classification, Eigenvalue Moduli, and Nonlinear Trace Doubling in `SL(2, ℝ)` |
| `UnimodularTrace/TraceMap` | 58 | Generalised Fibonacci Substitution Words, Asymptotics, and Coupled Trace Maps |
| `UpperTriangular` | 39 | Block Upper-Triangular Endomorphisms, Traces, and Fixed-Subspace Splitting |

### Intertwining Subquotient Endomorphisms and Fowler–Guest Trace Identities

`PaperLib.LinearAlgebra.Trace.Intertwining` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/Intertwining.lean) · 55 public theorems · 9 definitions · 756 lines

Given an `R`-linear map `T : V →ₗ[R] W` intertwining endomorphisms `A : Module.End R V` and `B : Module.End R W` (`LinearMap.IsIntertwining A B T`, i.e., `B ∘ₗ T = T ∘ₗ A`), `A` restricts to `hf.kerEndo` on `LinearMap.ker T`, `B` restricts to `hf.rangeEndo` on `LinearMap.range T` and descends (over a ring) to `hf.cokerEndo` on `W ⧸ LinearMap.range T`, and—modulo an `A`-invariant submodule `R₀ ≤ V`—`hf.kerEndo` descends to `hf.relKerEndo` on `LinearMap.ker T ⧸ R₀.submoduleOf (LinearMap.ker T)`.

**Main declarations**

- `LinearMap.IsIntertwining.relKerEndo`: induced endomorphism on `LinearMap.ker T ⧸ R₀.submoduleOf (LinearMap.ker T)` for an `A`-invariant submodule `R₀ ≤ V`.
- `LinearMap.rangeOrthogonalEndo`, `LinearMap.kerAdjointEndo`, `LinearMap.cokerEquivKerAdjoint`, `LinearMap.IsIntertwining.relKerOrthogonalEndo`, `LinearMap.relKerEquivInfOrthogonal`: orthogonal-complement and Hilbert-adjoint-kernel realizations and quotient equivalences.
- `Module.Projective.of_exact`, `Module.Projective.of_submodule_quotient`, `Module.Free.of_exact`, `Module.Free.of_submodule_quotient`, `LinearMap.projectiveTrace_prodMap_add_inl_comp_snd`, `LinearMap.projectiveTrace_eq_add_of_exact`, `LinearMap.projectiveTrace_quotient_add_restrict`, `LinearMap.trace_quotient_add_restrict`: projective/free short-exact permanence and trace additivity.
- `LinearMap.IsIntertwining.trace_kerEndo_sub_cokerEndo`, `LinearMap.IsIntertwining.trace_relKerEndo_sub_cokerEndo`, `LinearMap.IsIntertwining.trace_relKerOrthogonalEndo_sub_kerAdjointEndo`: Fowler–Guest intertwining rank–nullity trace identities.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Alternating Lefschetz Traces and Graded Euler–Poincaré Characteristics

`PaperLib.LinearAlgebra.Trace.Lefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/Lefschetz.lean) · 59 public theorems · 7 definitions · 954 lines

This module formalizes alternating Lefschetz traces and graded Euler–Poincaré characteristics on bounded graded module families `H : Fin n → Type*` and on bounded-support $\mathbb{Z}$-graded modules with endomorphism (`GradedModuleWithEndo R`), modeling bounded degreewise endomorphisms directly as elements of the dependent product algebra `∀ i : Fin n, H i →ₗ[R] H i`:

1. The $R$-linear functional `LinearMap.lefschetzTrace` on `∀ i : Fin n, H i →ₗ[R] H i`, scalar-power homogeneity (`LinearMap.lefschetzTrace_smul_pow`), the finite-free graded Euler–Poincaré characteristic `LinearMap.gradedEulerChar`, specialization at `1`, `id`, and zeroth powers (`LinearMap.lefschetzTrace_one`, `LinearMap.lefschetzTrace_id`, `LinearMap.lefschetzTrace_pow_zero`), and invariance under degreewise linear equivalences (`LinearMap.lefschetzTrace_conj`, `LinearMap.gradedEulerChar_congr`).
2. Direct-sum additivity (`LinearMap.lefschetzTrace_prodMap`, `LinearMap.gradedEulerChar_prod`), intertwining graded short exact sequences (`LinearMap.IsGradedShortExact`), preservation under powers (`LinearMap.IsGradedShortExact.pow`), middle-term finite-freeness inheritance (`LinearMap.IsGradedShortExact.free_mid`, `LinearMap.IsGradedShortExact.finite_mid`), and short-exact additivity of traces, Lefschetz traces, iterated Lefschetz traces, and graded Euler–Poincaré characteristics via `LinearMap.trace_eq_add_of_exact`.
3. Künneth bidegree multiplicativity on bounded graded families (`LinearMap.lefschetzTrace_tensorProduct_sum`) and concrete upper-triangular short exact sequence witnesses over $\mathbb{Z}$ in degrees $\{0, 1\}$ (`LinearMap.lefschetzWitnessLeft`, `LinearMap.lefschetzWitnessMid`, `LinearMap.lefschetzWitnessRight`, `LinearMap.exists_isGradedShortExact`, `LinearMap.exists_not_isGradedShortExact`).
4. The $\mathbb{Z}$-graded Lefschetz trace `GradedModuleWithEndo.lefschetzTrace` defined via `finsum` with `Int.negOnePow` signs, finite support under `GradedModuleWithEndo.HasBoundedSupport`, evaluation on zero, single-degree concentrations, scalar twists, cohomological shifts, and binary direct sums, and Künneth multiplicativity on `GradedModuleWithEndo.kroneckerTensorObj` (`GradedModuleWithEndo.HasBoundedSupport.lefschetzTrace_kroneckerTensorObj`).

**Main declarations**

- `LinearMap.lefschetzTrace`, `LinearMap.gradedEulerChar`: alternating Lefschetz trace functional on `∀ i : Fin n, H i →ₗ[R] H i` and graded Euler–Poincaré characteristic of finite free graded families.
- `LinearMap.lefschetzTrace_one`, `LinearMap.lefschetzTrace_id`, `LinearMap.lefschetzTrace_pow_zero`, `LinearMap.lefschetzTrace_conj`, `LinearMap.gradedEulerChar_congr`: Euler–Poincaré specialization and degreewise isomorphism invariance.
- `LinearMap.lefschetzTrace_prodMap`, `LinearMap.gradedEulerChar_prod`, `LinearMap.IsGradedShortExact`, `LinearMap.IsGradedShortExact.free_mid`, `LinearMap.IsGradedShortExact.finite_mid`, `LinearMap.IsGradedShortExact.trace_eq_add`, `LinearMap.IsGradedShortExact.lefschetzTrace_eq_add`, `LinearMap.IsGradedShortExact.lefschetzTrace_pow_eq_add`, `LinearMap.IsGradedShortExact.gradedEulerChar_eq_add`: direct-sum and short-exact-sequence additivity of Lefschetz traces and graded Euler–Poincaré characteristics.
- `LinearMap.lefschetzTrace_tensorProduct_sum`, `ModuleWithEndo.trace_directSumObj_of_bddSupport`, `GradedModuleWithEndo.lefschetzTrace`, `GradedModuleWithEndo.HasBoundedSupport.lefschetzTrace_shift`, `GradedModuleWithEndo.HasBoundedSupport.lefschetzTrace_kroneckerTensorObj`: bounded and $\mathbb{Z}$-graded Lefschetz traces, shift parity, and Künneth tensor multiplicativity.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Hatcher 2002, *Algebraic topology*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Monomial Permutation Endomorphisms, Fixed-Point Traces, and Orbit Counting

`PaperLib.LinearAlgebra.Trace.Monomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/Monomial.lean) · 38 public theorems · 7 definitions · 585 lines

Given a set `X`, a left `R`-semimodule `U`, a permutation `σ : Equiv.Perm X`, and a family of local endomorphisms `L : X → Module.End R U`, the *monomial permutation endomorphism* `PaperLib.Module.End.monomialPermEnd σ L : Module.End R (X → U)` acts on `f : X → U` by `(monomialPermEnd σ L f) x = L x (f (σ.symm x))`. Specializing to `U = R` and `L x = id` gives the *scalar permutation endomorphism* `PaperLib.Module.End.permFunEnd R σ : Module.End R (X → R)`.

**Main definitions**

- `PaperLib.Module.End.monomialPermEnd`: monomial permutation endomorphism `(x ↦ L x (f (σ.symm x)))` on `X → U`.
- `PaperLib.Module.End.permFunEnd`, `PaperLib.Module.End.permFunEndMonoidHom`: scalar permutation endomorphism on `X → R` and its monoid homomorphism `Equiv.Perm X →* Module.End R (X → R)`.
- `PaperLib.Module.End.orbitQuotientFunEquivFixedSubmodule`, `PaperLib.Module.End.orbitQuotientFunEquivEigenspaceOne`: `⟨σ⟩`-orbit-quotient linear equivalences onto fixed submodules and `1`-eigenspaces.

**Main results**

- `PaperLib.Module.End.proj_comp_monomialPermEnd_comp_single`: diagonal block extraction isolating fixed points `σ x = x`.
- `PaperLib.Module.End.trace_monomialPermEnd`, `PaperLib.Module.End.trace_permFunEnd`: fixed-point trace formulas over commutative semirings.
- `PaperLib.Module.End.finiteDimensional_eigenspace_one_permFunEnd`, `PaperLib.Module.End.finrank_eigenspace_one_permFunEnd`, `PaperLib.Module.End.finrank_fixedSubmodule_monomialPermEnd_id`: finite-dimensionality and orbit-counting dimension formulas over arbitrary fields.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Finite-Order Reynolds Projectors and Symmetry-Adapted Maxwell–Calladine Counting

`PaperLib.LinearAlgebra.Trace.Reynolds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/Reynolds.lean) · 19 public theorems · 1 definitions · 371 lines

Building on the subquotient intertwiners, inner-product conjugacies, and short-exact trace additivity in `PaperLib.LinearAlgebra.Trace.Intertwining`, this module develops:

1. Finite-order Reynolds averaging operators `Module.End.reynoldsProjector A n` over a field `K`, their range (`A.eigenspace 1` and `A.fixedSubmodule`) and idempotence whenever `(n : K) ≠ 0` and `A ^ n = 1`, the character-averaging formula for `finrank K (A.eigenspace 1)`, and short-exact additivity of `1`-eigenspace dimensions on invariant subspaces and quotients in characteristic zero.
2. Symmetry-adapted Maxwell–Calladine fixed-subspace counting equations in unreduced, relative (`R₀ ≤ ker T`), and inner-product / Hilbert-adjoint forms, together with strict relative-kernel dimension positivity, symmetry-invariant kernel mode existence outside `R₀`, and an active concrete witness over `ℚ`.

**Main declarations**

- `Module.End.reynoldsProjector`, `Module.End.range_reynoldsProjector_eq_eigenspace_one`, `Module.End.isIdempotentElem_reynoldsProjector`, `Module.End.finrank_eigenspace_one_eq_reynolds_trace`, `Module.End.finrank_eigenspace_one_eq_add_quotient`: finite-order Reynolds projector and `1`-eigenspace dimension formulas.
- `LinearMap.IsIntertwining.eigenspace_one_kerEndo_sub_cokerEndo_eq`, `LinearMap.IsIntertwining.eigenspace_one_relKerEndo_sub_cokerEndo_eq`, `LinearMap.IsIntertwining.eigenspace_one_relKerOrthogonalEndo_sub_kerAdjointEndo_eq`, `LinearMap.IsIntertwining.finrank_eigenspace_one_relKerEndo_pos_of_lt`, `LinearMap.IsIntertwining.exists_mem_ker_fixed_notMem_of_lt`, `LinearMap.exists_maxwell_calladine_mode_rat`: symmetry-adapted Maxwell–Calladine counting equations, invariant kernel mode existence, and active rational witness.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Scaled Linear Sections and Trace-Kernel Direct-Sum Splittings

`PaperLib.LinearAlgebra.Trace.ScaledSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/ScaledSection.lean) · 49 public theorems · 6 definitions · 769 lines

This module develops scaled right sections of $R$-linear maps and the canonical direct-sum decomposition of an $R$-module into the kernel of a trace-like map and its target whenever the scaling factor is invertible in the base ring:

1. **Scaled linear sections** (`PaperLib.LinearAlgebra.Trace.IsScaledSection`): the `Prop`-valued mixin class asserting that $f(g(h)) = r \cdot h$ for $R$-linear maps $f : E \to_R H$ and $g : H \to_R E$ and a scalar $r \in R$, together with right-inverse instances for factor $1$, closure under composition and scalar rescaling, equivalence transport, injectivity/surjectivity under unit factors, and canonical instances for finite coordinate sums (`PaperLib.LinearAlgebra.Trace.sumProj`), matrix traces (`Matrix.traceLinearMap`), projective contraction traces (`LinearMap.projectiveTrace`), and finite-free module traces (`LinearMap.trace`).
2. **Invertible-factor splittings** (`PaperLib.LinearAlgebra.Trace.normalizedSection`, `PaperLib.LinearAlgebra.Trace.scaledKerProj`, `PaperLib.LinearAlgebra.Trace.equivKerProdOfScaledSection`, `PaperLib.LinearAlgebra.Trace.endEquivKerTraceProd`): when the scaling factor $r = u \in R^\times$ is a unit over a commutative ring $R$, rescaling $g$ by $u^{-1}$ produces an $R$-linear right inverse $\sigma_u = u^{-1} \cdot g$ of $f$, the retraction $\pi_u(x) = x - \sigma_u(f(x))$ projects $E$ onto $\ker(f)$ with kernel $\mathrm{range}(g)$, and $(\pi_u, f) : E \simeq_R \ker(f) \times H$ is a canonical $R$-linear isomorphism specializing on finitely generated free modules of invertible rank to the decomposition $\mathrm{End}_R(M) \simeq_R \ker(\mathrm{tr}_R) \times R$ into traceless and scalar endomorphisms.
3. **Separation witnesses and characteristic-$p$ non-splitting**: positive and negative `[Nontrivial R]` witnesses for `PaperLib.LinearAlgebra.Trace.IsScaledSection` on the rank-two module $\mathrm{Fin}\,2 \to R$, and nontrivial intersection $\ker(\mathrm{sumProj}) \cap \mathrm{range}(\mathrm{const}) \ne \bot$ whenever $n > 0$ and $(n : R) = 0$.

**Main definitions**

- `PaperLib.LinearAlgebra.Trace.IsScaledSection`: mixin class asserting `∀ h, f (g h) = r • h`.
- `PaperLib.LinearAlgebra.Trace.sumProj`: $R$-linear coordinate-sum map `(ι → M) →ₗ[R] M`.
- `PaperLib.LinearAlgebra.Trace.normalizedSection`: unit-rescaled linear map `((u⁻¹ : Rˣ) : R) • g`.
- `PaperLib.LinearAlgebra.Trace.scaledKerProj`: $R$-linear retraction `E →ₗ[R] LinearMap.ker f` associated to a scaled section with unit factor.
- `PaperLib.LinearAlgebra.Trace.equivKerProdOfScaledSection`: canonical $R$-linear isomorphism `E ≃ₗ[R] (LinearMap.ker f × H)` induced by a scaled section with unit factor.
- `PaperLib.LinearAlgebra.Trace.endEquivKerTraceProd`: canonical splitting `Module.End R M ≃ₗ[R] (LinearMap.ker (LinearMap.trace R M) × R)` when `(Module.finrank R M : R)` is a unit in $R$.

**Main results**

- `PaperLib.LinearAlgebra.Trace.isScaledSection_iff`, `PaperLib.LinearAlgebra.Trace.IsScaledSection.of_comp_eq_id`, `PaperLib.LinearAlgebra.Trace.IsScaledSection.comp`, `PaperLib.LinearAlgebra.Trace.IsScaledSection.congr`, `PaperLib.LinearAlgebra.Trace.isScaledSection_congr_iff`, `PaperLib.LinearAlgebra.Trace.IsScaledSection.comp_eq_smul_id`, `PaperLib.LinearAlgebra.Trace.isScaledSection_iff_comp_eq_smul_id`, `PaperLib.LinearAlgebra.Trace.IsScaledSection.smul_left`, `PaperLib.LinearAlgebra.Trace.IsScaledSection.smul_right`: pointwise characterization, right-inverse specialization, composition, equivalence transport, and scalar closure rules.
- `PaperLib.LinearAlgebra.Trace.instIsScaledSectionId`, `PaperLib.LinearAlgebra.Trace.instIsScaledSectionFstInl`, `PaperLib.LinearAlgebra.Trace.instIsScaledSectionSndInr`, `PaperLib.LinearAlgebra.Trace.instIsScaledSectionSumProjConst`, `PaperLib.LinearAlgebra.Trace.instIsScaledSectionTraceScalar`, `PaperLib.LinearAlgebra.Trace.instIsScaledSectionProjectiveTrace`, `PaperLib.LinearAlgebra.Trace.instIsScaledSectionEndTrace`: canonical instances for identity, product projections, coordinate sums, matrix traces, projective traces, and finite-free module traces.
- `PaperLib.LinearAlgebra.Trace.IsScaledSection.surjective`, `PaperLib.LinearAlgebra.Trace.IsScaledSection.injective`, `PaperLib.LinearAlgebra.Trace.apply_normalizedSection`, `PaperLib.LinearAlgebra.Trace.comp_normalizedSection`, `PaperLib.LinearAlgebra.Trace.isScaledSection_normalizedSection`: invertibility consequences and normalized right-inverse properties.
- `PaperLib.LinearAlgebra.Trace.scaledKerProj_eq_self`, `PaperLib.LinearAlgebra.Trace.surjective_scaledKerProj`, `PaperLib.LinearAlgebra.Trace.range_scaledKerProj`, `PaperLib.LinearAlgebra.Trace.ker_scaledKerProj`, `PaperLib.LinearAlgebra.Trace.isCompl_ker_range_of_isScaledSection`, `PaperLib.LinearAlgebra.Trace.ker_inf_range_eq_bot_of_isScaledSection`, `PaperLib.LinearAlgebra.Trace.ker_sup_range_eq_top_of_isScaledSection`, `PaperLib.LinearAlgebra.Trace.eq_zero_iff_scaledKerProj_eq_zero_and_apply_eq_zero`, `PaperLib.LinearAlgebra.Trace.eq_zero_of_subsingleton_ker_of_apply_eq_zero`: kernel-projection identities, complementary-submodule decomposition, and vanishing criteria.
- `PaperLib.LinearAlgebra.Trace.isScaledSection_endTrace_of_eq`, `PaperLib.LinearAlgebra.Trace.isCompl_ker_trace_range_algebraMap`: complementary decomposition of `Module.End R M` into traceless and scalar endomorphisms for invertible rank.
- `PaperLib.LinearAlgebra.Trace.isScaledSection_sumProj_fin_two`, `PaperLib.LinearAlgebra.Trace.not_isScaledSection_fst_const_fin_two_zero`, `PaperLib.LinearAlgebra.Trace.not_isScaledSection_sumProj_fin_two_one`, `PaperLib.LinearAlgebra.Trace.const_one_ne_zero_of_pos`, `PaperLib.LinearAlgebra.Trace.exists_isScaledSection_fin_two`, `PaperLib.LinearAlgebra.Trace.exists_not_isScaledSection_fin_two`, `PaperLib.LinearAlgebra.Trace.not_isScaledSection_sumProj_fin_one_zero`, `PaperLib.LinearAlgebra.Trace.const_one_mem_ker_sumProj_of_natCast_eq_zero`, `PaperLib.LinearAlgebra.Trace.ker_sumProj_inf_range_const_ne_bot`: `[Nontrivial R]` separation witnesses and characteristic-$p$ non-splitting on $\mathrm{Fin}\,n \to R$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Rescaled Chebyshev Polynomials and Tridiagonal Toeplitz Matrices

`PaperLib.LinearAlgebra.Trace.UnimodularTrace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/UnimodularTrace/Basic.lean) · 42 public theorems · 3 definitions · 915 lines

This module develops parity for all `n : ℤ` on both `Polynomial.Chebyshev.S` and `Polynomial.Chebyshev.C`, ordered-ring monotonicity and growth inequalities, derivative positivity, and the finite-sum and closed-form Binet representations for `S` and `C`, together with the symmetric tridiagonal Toeplitz matrices `PaperLib.Matrix.toeplitzTridiag`, their determinant evaluation, positive definiteness, invertibility, inverse-trace positivity, and complex eigenvalue reality and positivity on `[2, ∞)`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Polynomial.Chebyshev.binetRootPlus`, `PaperLib.Polynomial.Chebyshev.binetRootMinus`: larger and smaller quadratic Binet roots `(x ± √(x² - 4)) / 2`.
- `PaperLib.Matrix.toeplitzTridiag`: symmetric `n × n` tridiagonal Toeplitz matrix with constant diagonal `x` and adjacent off-diagonals `1`.

**Main results**

- **Chebyshev parity**: `PaperLib.Polynomial.Chebyshev.isEven_S_of_even`, `PaperLib.Polynomial.Chebyshev.isOdd_S_of_odd`, `PaperLib.Polynomial.Chebyshev.S_comp_neg_X`, `PaperLib.Polynomial.Chebyshev.S_eval_neg`, `PaperLib.Polynomial.Chebyshev.C_comp_neg_X`, `PaperLib.Polynomial.Chebyshev.C_eval_neg`.
- **Ordered-ring inequalities, derivative bounds, and Binet formulas on `S` and `C`**: `PaperLib.Polynomial.Chebyshev.one_le_S_eval_succ_sub`, `PaperLib.Polynomial.Chebyshev.natCast_add_one_le_S_eval_unimodular_trace`, `PaperLib.Polynomial.Chebyshev.natCast_add_one_le_abs_S_eval`, `PaperLib.Polynomial.Chebyshev.S_eval_pos_of_two_le`, `PaperLib.Polynomial.Chebyshev.S_eval_mono_nat`, `PaperLib.Polynomial.Chebyshev.abs_S_eval_mono`, `PaperLib.Polynomial.Chebyshev.two_le_abs_S_eval`, `PaperLib.Polynomial.Chebyshev.S_eval_sandwich`, `PaperLib.Polynomial.Chebyshev.two_mul_abs_S_eval_le_succ`, `PaperLib.Polynomial.Chebyshev.derivative_S_zero`, `PaperLib.Polynomial.Chebyshev.one_le_derivative_S_eval_succ_sub`, `PaperLib.Polynomial.Chebyshev.derivative_S_eval_nonneg_of_two_le`, `PaperLib.Polynomial.Chebyshev.derivative_S_eval_pos_of_two_le`, `PaperLib.Polynomial.Chebyshev.binetRootPlus_add_binetRootMinus`, `PaperLib.Polynomial.Chebyshev.binetRootPlus_mul_binetRootMinus`, `PaperLib.Polynomial.Chebyshev.binetRoot_bounds`, `PaperLib.Polynomial.Chebyshev.binetRootMinus_lt_binetRootPlus`, `PaperLib.Polynomial.Chebyshev.S_eval_eq_sum_binet`, `PaperLib.Polynomial.Chebyshev.C_eval_eq_pow_binet`, `PaperLib.Polynomial.Chebyshev.sqrt_sub_four_mul_S_eval`, `PaperLib.Polynomial.Chebyshev.S_eval_eq_binet_div`.
- **Tridiagonal Toeplitz matrices**: `PaperLib.Matrix.toeplitzTridiag_real_eq_symTridiag`, `PaperLib.Matrix.det_toeplitzTridiag`, `PaperLib.Matrix.eigenvalue_pos_toeplitzTridiag`, `PaperLib.Matrix.posDef_toeplitzTridiag`, `PaperLib.Matrix.isUnit_toeplitzTridiag`, `PaperLib.Matrix.trace_inv_pos_toeplitzTridiag`, `PaperLib.Matrix.complex_eigenvalue_toeplitzTridiag`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Noschese, Pasquini & Reichel 2012](https://doi.org/10.1002/nla.1811), *Tridiagonal Toeplitz matrices: properties and novel applications*; [Kolář & Ali 1990](https://doi.org/10.1103/physrevb.42.1062), *Trace maps of general substitutional sequences*


### Chebyshev Power Formulas, Kolář–Ali Trace Identities, and Checkerboard Unimodular Semigroups

`PaperLib.LinearAlgebra.Trace.UnimodularTrace.ChebyshevPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/UnimodularTrace/ChebyshevPower.lean) · 40 public theorems · 2 definitions · 683 lines

This module develops explicit rescaled-Chebyshev expansions for arbitrary natural powers and two-matrix products of `2 × 2` unimodular matrices over a commutative ring, together with the checkerboard sign-definite unimodular matrix semigroups over ordered commutative rings:

1. **Unimodular matrix power and trace formulas**: for any `A : Matrix (Fin 2) (Fin 2) R` with `A.det = 1` over a `[CommRing R]` and every `k : ℕ` (including `k = 0`), `A ^ k` expands in terms of `A`, `1`, and evaluations of the rescaled second-kind Chebyshev polynomials `Polynomial.Chebyshev.S` at `A.trace` (`PaperLib.Matrix.pow_eq_chebyshevS_smul_sub`, `PaperLib.Matrix.SpecialLinearGroup.coe_pow_eq_chebyshevS_smul_sub`), and `(A ^ k).trace` evaluates the rescaled first-kind Chebyshev polynomial `Polynomial.Chebyshev.C` at `A.trace` (`PaperLib.Matrix.trace_pow_eq_chebyshevC`, `PaperLib.Matrix.SpecialLinearGroup.trace_pow_eq_chebyshevC`).
2. **Kolář–Ali two-matrix unimodular trace identity**: expanding `(A ^ l * B ^ m).trace` for any `A, B` of determinant `1` and `l, m : ℕ` in terms of `A.trace`, `B.trace`, `(A * B).trace`, and `Polynomial.Chebyshev.S` (`PaperLib.Matrix.chebyshevS_eval_mul_sub_two_mul_pred`, `PaperLib.Matrix.trace_pow_mul_pow_eq`, `PaperLib.Matrix.SpecialLinearGroup.trace_pow_mul_pow_eq`, `PaperLib.Matrix.SpecialLinearGroup.trace_pow_mul_pow_succ_eq`).
3. **Checkerboard sign-definite unimodular semigroups**: the sign-definite classes `PaperLib.Matrix.IsPosCheckerboard` and `PaperLib.Matrix.IsNegCheckerboard` over ordered commutative rings, multiplicative parity closure under matrix multiplication, powers, and nonempty list products (`PaperLib.Matrix.IsPosCheckerboard.pow`, `PaperLib.Matrix.listProd_isPosOrNegCheckerboard`), and non-cancelling diagonal and trace growth bounds (`PaperLib.Matrix.IsPosCheckerboard.lt_abs_mul_zero_zero`, `PaperLib.Matrix.IsPosCheckerboard.lt_abs_mul_one_one`, `PaperLib.Matrix.lt_abs_mul_diag_of_pos_or_neg`, `PaperLib.Matrix.pow_le_abs_diag_listProd_of_isNegCheckerboard`).

**Main definitions**

- `PaperLib.Matrix.IsPosCheckerboard`: positive-diagonal checkerboard unimodular `2 × 2` matrices (`det = 1`, positive diagonal entries, negative off-diagonal entries).
- `PaperLib.Matrix.IsNegCheckerboard`: negative-diagonal checkerboard unimodular `2 × 2` matrices (`-A` satisfies `PaperLib.Matrix.IsPosCheckerboard`).

**Main results**

- `PaperLib.Matrix.pow_eq_chebyshevS_smul_sub`, `PaperLib.Matrix.SpecialLinearGroup.coe_pow_eq_chebyshevS_smul_sub`: Chebyshev-`S` expansion of `A ^ k` for `2 × 2` determinant-one matrices and elements of `SL(2, R)`.
- `PaperLib.Matrix.trace_pow_eq_chebyshevC`, `PaperLib.Matrix.SpecialLinearGroup.trace_pow_eq_chebyshevC`: trace of `A ^ k` as `(Polynomial.Chebyshev.C R (k : ℤ)).eval A.trace`.
- `PaperLib.Matrix.chebyshevS_eval_mul_sub_two_mul_pred`, `PaperLib.Matrix.trace_pow_mul_pow_eq`, `PaperLib.Matrix.SpecialLinearGroup.trace_pow_mul_pow_eq`, `PaperLib.Matrix.SpecialLinearGroup.trace_pow_mul_pow_succ_eq`: Kolář–Ali trace identity for `(A ^ l * B ^ m).trace` and its `m + 1` specialization.
- `PaperLib.Matrix.isPosCheckerboard_def`, `PaperLib.Matrix.isPosCheckerboard_iff`, `PaperLib.Matrix.IsPosCheckerboard.det_eq_one`, `PaperLib.Matrix.IsPosCheckerboard.zero_zero_pos`, `PaperLib.Matrix.IsPosCheckerboard.one_one_pos`, `PaperLib.Matrix.IsPosCheckerboard.zero_one_neg`, `PaperLib.Matrix.IsPosCheckerboard.one_zero_neg`, `PaperLib.Matrix.IsPosCheckerboard.trace_pos`: characterization and entry/trace sign lemmas for positive checkerboard matrices.
- `PaperLib.Matrix.isNegCheckerboard_def`, `PaperLib.Matrix.isNegCheckerboard_iff`, `PaperLib.Matrix.neg_isPosCheckerboard_iff`, `PaperLib.Matrix.isPosCheckerboard_neg_iff`, `PaperLib.Matrix.IsPosCheckerboard.neg`, `PaperLib.Matrix.IsNegCheckerboard.neg`, `PaperLib.Matrix.IsNegCheckerboard.det_eq_one`, `PaperLib.Matrix.IsNegCheckerboard.zero_zero_neg`, `PaperLib.Matrix.IsNegCheckerboard.one_one_neg`, `PaperLib.Matrix.IsNegCheckerboard.zero_one_pos`, `PaperLib.Matrix.IsNegCheckerboard.one_zero_pos`, `PaperLib.Matrix.IsNegCheckerboard.trace_neg`, `PaperLib.Matrix.abs_trace_eq_add_abs_diag`: negative checkerboard matrices and trace non-cancellation.
- `PaperLib.Matrix.IsPosCheckerboard.mul`, `PaperLib.Matrix.IsPosCheckerboard.pow`, `PaperLib.Matrix.IsNegCheckerboard.mul`, `PaperLib.Matrix.IsPosCheckerboard.mul_isNegCheckerboard`, `PaperLib.Matrix.IsNegCheckerboard.mul_isPosCheckerboard`, `PaperLib.Matrix.IsPosCheckerboard.lt_abs_mul_zero_zero`, `PaperLib.Matrix.IsPosCheckerboard.lt_abs_mul_one_one`, `PaperLib.Matrix.lt_abs_mul_diag_of_pos_or_neg`, `PaperLib.Matrix.listProd_isPosOrNegCheckerboard`, `PaperLib.Matrix.pow_le_abs_diag_listProd_of_pos_or_neg`, `PaperLib.Matrix.pow_le_abs_diag_listProd_of_isNegCheckerboard`: multiplicative closure and exponential diagonal/trace lower bounds.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kolář & Ali 1990](https://doi.org/10.1103/physrevb.42.1062), *Trace maps of general substitutional sequences*


### Classification, Eigenvalue Moduli, and Nonlinear Trace Doubling in `SL(2, ℝ)`

`PaperLib.LinearAlgebra.Trace.UnimodularTrace.SpectralClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/UnimodularTrace/SpectralClassification.lean) · 43 public theorems · 4 definitions · 1,191 lines

Flags: 2 formalization caveats

This module develops reflection conjugation symmetry, characteristic polynomial and Cramer eigenvector identities, extremal eigenvalue moduli, the hyperbolic–parabolic–elliptic spectral classification of `SL(2, ℝ)`, trace-modulus divergence equivalence, the Euclidean operator norm lower bound, and nonlinear trace doubling:

1. **Reflection matrix and symmetry conjugation**: the diagonal reflection `PaperLib.Matrix.reflectionDiag`, its algebraic and vector-action identities, the `SL(2, R)` conjugation criterion `M⁻¹ = PaperLib.Matrix.reflectionDiag R * M * PaperLib.Matrix.reflectionDiag R ↔ M 0 0 = M 1 1`, and trace evaluation for reflection-symmetric matrices with a coordinate eigenvector.
2. **Characteristic polynomial, transpose eigenvectors, and Cramer decomposition**: the quadratic characteristic polynomial `PaperLib.Matrix.SpecialLinearGroup.charpoly_fin_two` over any commutative ring, root characterization, eigenvector existence, transpose eigenvector duality (`PaperLib.Matrix.SpecialLinearGroup.transpose_mulVec_perp`), the `2 × 2` Cramer eigenvector decomposition (`PaperLib.Matrix.cramer_mulVec_eq`), and determinant nonvanishing for distinct eigenvalues (`PaperLib.Matrix.eigenvector_det_ne_zero`).
3. **Classification of `SL(2, ℝ)` and eigenvalue moduli**: extremal eigenvalue moduli `PaperLib.Matrix.SpecialLinearGroup.minEigNorm` and `PaperLib.Matrix.SpecialLinearGroup.maxEigNorm`, their reciprocal and sum identities, complex characteristic root modulus bounds and attainment, power laws (`PaperLib.Matrix.SpecialLinearGroup.minEigNorm_pow`, `PaperLib.Matrix.SpecialLinearGroup.maxEigNorm_pow`), and the three-regime spectral classification (`PaperLib.Matrix.SpecialLinearGroup.hyperbolic_real_eigenvalues`, `PaperLib.Matrix.SpecialLinearGroup.parabolic_unique_eigenvalue`, `PaperLib.Matrix.SpecialLinearGroup.elliptic_complex_conj_eigenvalues`, `PaperLib.Matrix.SpecialLinearGroup.sl2r_partition`).
4. **Trace-modulus divergence, operator norm lower bound, and nonlinear doubling**: equivalence of `minEigNorm (T N) → 0` and `|(T N).trace| → ∞`, the Euclidean operator norm lower bound `1 ≤ ‖(M : Matrix (Fin 2) (Fin 2) ℝ)‖` and `0 ≤ Real.log ‖(M : Matrix (Fin 2) (Fin 2) ℝ)‖`, and exponential doubling for solutions of `x (k + 3) = x (k + 2) * x (k + 1) - x k`.

**Main definitions**

- `PaperLib.Matrix.reflectionDiag`: diagonal reflection matrix `diag(1, -1)`.
- `PaperLib.Matrix.SpecialLinearGroup.minEigNorm`: smaller eigenvalue modulus of `M : SL(2, ℝ)`.
- `PaperLib.Matrix.SpecialLinearGroup.maxEigNorm`: larger eigenvalue modulus of `M : SL(2, ℝ)`.

**Main results**

- `PaperLib.Matrix.reflectionDiag_def`, `PaperLib.Matrix.reflectionDiag_apply_zero_zero`, `PaperLib.Matrix.reflectionDiag_apply_zero_one`, `PaperLib.Matrix.reflectionDiag_apply_one_zero`, `PaperLib.Matrix.reflectionDiag_apply_one_one`, `PaperLib.Matrix.reflectionDiag_sq`, `PaperLib.Matrix.reflectionDiag_mul_self`, `PaperLib.Matrix.reflectionDiag_transpose`, `PaperLib.Matrix.det_reflectionDiag`, `PaperLib.Matrix.reflectionDiag_mulVec`.
- `PaperLib.Matrix.SpecialLinearGroup.inv_eq_reflection_mul_self_iff`, `PaperLib.Matrix.SpecialLinearGroup.trace_eq_two_mul_of_inv_eq_reflection`, `PaperLib.Matrix.SpecialLinearGroup.abs_trace_eq_two_of_inv_eq_reflection_of_coord_eigenvector`.
- `PaperLib.Matrix.isRoot_charpoly_iff_hasEigenvalue`, `PaperLib.Matrix.exists_nonzero_mulVec_of_isRoot_charpoly`, `PaperLib.Matrix.cramer_mulVec_eq`, `PaperLib.Matrix.eigenvector_det_ne_zero`.
- `PaperLib.Matrix.SpecialLinearGroup.charpoly_fin_two`, `PaperLib.Matrix.SpecialLinearGroup.isRoot_charpoly_iff`, `PaperLib.Matrix.SpecialLinearGroup.transpose_mulVec_perp`.
- `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_def`, `PaperLib.Matrix.SpecialLinearGroup.maxEigNorm_def`, `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_pos`, `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_le_one`, `PaperLib.Matrix.SpecialLinearGroup.one_le_maxEigNorm`, `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_mul_maxEigNorm`, `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_add_maxEigNorm`, `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_lt_one_iff`, `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_eq_one_iff`, `PaperLib.Matrix.SpecialLinearGroup.maxEigNorm_eq_inv_minEigNorm`, `PaperLib.Matrix.SpecialLinearGroup.hyperbolic_real_eigenvalues`, `PaperLib.Matrix.SpecialLinearGroup.parabolic_unique_eigenvalue`, `PaperLib.Matrix.SpecialLinearGroup.elliptic_complex_conj_eigenvalues`, `PaperLib.Matrix.SpecialLinearGroup.sl2r_partition`, `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_le_norm_le_maxEigNorm_of_isRoot_charpoly`, `PaperLib.Matrix.SpecialLinearGroup.exists_isRoot_charpoly_norm_eq_minEigNorm`, `PaperLib.Matrix.SpecialLinearGroup.exists_isRoot_charpoly_norm_eq_maxEigNorm`, `PaperLib.Matrix.SpecialLinearGroup.minEigNorm_pow`, `PaperLib.Matrix.SpecialLinearGroup.maxEigNorm_pow`.
- `PaperLib.Matrix.SpecialLinearGroup.tendsto_minEigNorm_zero_iff_tendsto_abs_trace_atTop`, `PaperLib.Matrix.SpecialLinearGroup.one_le_l2OpNorm`, `PaperLib.Matrix.SpecialLinearGroup.trace_recurrence_doubling`, `PaperLib.Matrix.SpecialLinearGroup.tendsto_abs_atTop_of_trace_recurrence_doubling`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kolář & Ali 1990](https://doi.org/10.1103/physrevb.42.1062), *Trace maps of general substitutional sequences*


### Generalised Fibonacci Substitution Words, Asymptotics, and Coupled Trace Maps

`PaperLib.LinearAlgebra.Trace.UnimodularTrace.TraceMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/UnimodularTrace/TraceMap.lean) · 58 public theorems · 9 definitions · 863 lines

This module develops generalised Fibonacci substitution words on a binary alphabet (`true` = `A`, `false` = `B`), their letter-count and length recurrences, the closed Binet formula and asymptotic growth ratio for the generalised Fibonacci numbers, and the contravariant `SL(2, R)` transfer-matrix realization leading to the coupled Kolář–Ali trace map and its classical mean specializations:

1. **Generalised Fibonacci words and numbers**: the substitution morphism `PaperLib.List.genFibSubst` (`A ↦ A^m B^l`, `B ↦ A`), finite words `PaperLib.List.genFibWord`, the concatenation recurrence `PaperLib.List.genFibWord_add_two`, exact length equality with `PaperLib.Nat.genFib`, and coupled/decoupled letter-count recurrences.
2. **Asymptotic growth ratio**: the quadratic characteristic roots `PaperLib.Nat.genFibLimitRatio` and `PaperLib.Nat.genFibConjRatio`, the explicit Binet representation `PaperLib.Nat.genFib_eq_binet`, and convergence of consecutive quotients `(genFib m l (n + 1) : ℝ) / genFib m l n → genFibLimitRatio m l`.
3. **Contravariant `SL(2, R)` transfer realization and coupled Kolář–Ali trace map**: word evaluation `PaperLib.Matrix.SpecialLinearGroup.evalTransferWord`, the transfer sequence `PaperLib.Matrix.SpecialLinearGroup.genFibTransfer`, traces `PaperLib.Matrix.SpecialLinearGroup.genFibTrace` and auxiliary traces `PaperLib.Matrix.SpecialLinearGroup.genFibAuxTrace`, the general coupled trace map (`PaperLib.Matrix.SpecialLinearGroup.genFibTrace_add_two`, `PaperLib.Matrix.SpecialLinearGroup.genFibAuxTrace_add_three`), and explicit specializations for precious means (`l = 1`), the silver mean (`m = 2, l = 1`), the golden mean (`m = 1, l = 1`), and metal means (`m = 1`).

**Main definitions**

- `PaperLib.List.genFibSubst`: the generalised Fibonacci substitution morphism on binary words.
- `PaperLib.List.genFibWord`: the `n`-th finite generalised Fibonacci word.
- `PaperLib.Nat.genFib`: the generalised Fibonacci number sequence `F_n`.
- `PaperLib.Nat.genFibLimitRatio`, `PaperLib.Nat.genFibConjRatio`: dominant and conjugate characteristic roots `(m ± √(m^2 + 4l)) / 2`.
- `PaperLib.Matrix.SpecialLinearGroup.evalTransferWord`: contravariant `SL(2, R)` realization of a binary word.
- `PaperLib.Matrix.SpecialLinearGroup.genFibTransfer`: the `n`-th generalised Fibonacci transfer matrix in `SL(2, R)`.
- `PaperLib.Matrix.SpecialLinearGroup.genFibTrace`, `PaperLib.Matrix.SpecialLinearGroup.genFibAuxTrace`: main trace `x_n = tr(T_n)` and auxiliary trace `t_n = tr(T_{n-2} * T_{n-1})`.

**Main results**

- `PaperLib.List.genFibWord_add_two`, `PaperLib.List.length_genFibWord`, `PaperLib.List.count_true_genFibWord_succ`, `PaperLib.List.count_false_genFibWord_succ`, `PaperLib.List.count_true_genFibWord_add_two`, `PaperLib.List.count_false_genFibWord_add_two`, `PaperLib.List.count_true_add_count_false_genFibWord`, `PaperLib.List.genFibWord_ne_nil`.
- `PaperLib.Nat.genFib_pos`, `PaperLib.Nat.genFibLimitRatio_sq`, `PaperLib.Nat.lt_genFibLimitRatio`, `PaperLib.Nat.abs_genFibConjRatio_lt_genFibLimitRatio`, `PaperLib.Nat.genFib_eq_binet`, `PaperLib.Nat.tendsto_genFib_div_atTop`.
- `PaperLib.Matrix.SpecialLinearGroup.genFibTransfer_add_two`, `PaperLib.Matrix.SpecialLinearGroup.genFibTrace_add_two`, `PaperLib.Matrix.SpecialLinearGroup.genFibAuxTrace_add_three`.
- `PaperLib.Matrix.SpecialLinearGroup.genFibTrace_precious_add_two`, `PaperLib.Matrix.SpecialLinearGroup.genFibAuxTrace_precious_add_three`, `PaperLib.Matrix.SpecialLinearGroup.genFibAuxTrace_precious_add_three_eq`, `PaperLib.Matrix.SpecialLinearGroup.genFibTrace_silver_add_two`, `PaperLib.Matrix.SpecialLinearGroup.genFibAuxTrace_silver_add_three`, `PaperLib.Matrix.SpecialLinearGroup.genFibAuxTrace_golden_eq_trace`, `PaperLib.Matrix.SpecialLinearGroup.genFibTrace_golden_add_three`, `PaperLib.Matrix.SpecialLinearGroup.genFibTrace_metal_add_three`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kolář & Ali 1990](https://doi.org/10.1103/physreva.42.7112), *Trace maps associated with general two-letter substitution rules*; [Kolář & Ali 1990](https://doi.org/10.1103/physrevb.42.1062), *Trace maps of general substitutional sequences*


### Block Upper-Triangular Endomorphisms, Traces, and Fixed-Subspace Splitting

`PaperLib.LinearAlgebra.Trace.UpperTriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Trace/UpperTriangular.lean) · 39 public theorems · 5 definitions · 649 lines

Given left `R`-semimodules `V₁` and `V₂`, diagonal endomorphisms `A₁ : Module.End R V₁` and `A₂ : Module.End R V₂`, and an off-diagonal linear map `C : V₂ →ₗ[R] V₁`, the *block upper-triangular endomorphism* `LinearMap.blockUpperTriEnd A₁ A₂ C : Module.End R (V₁ × V₂)` acts by `(v₁, v₂) ↦ (A₁ v₁ + C v₂, A₂ v₂)`.

**Main declarations**

- `LinearMap.blockUpperTriEnd`: block upper-triangular endomorphism `(v₁, v₂) ↦ (A₁ v₁ + C v₂, A₂ v₂)` on `V₁ × V₂`.
- `LinearMap.projectiveTrace_blockUpperTriEnd`, `LinearMap.trace_blockUpperTriEnd`: projective and free trace additivity independent of `C`.
- `LinearMap.mem_eigenspace_one_blockUpperTriEnd_iff`, `LinearMap.eigenspaceOneBlockUpperTriZeroEquiv`, `LinearMap.finrank_eigenspace_one_blockUpperTriEnd_zero`: coupled fixed-point system and `C = 0` splitting.
- `LinearMap.eigenspaceOneBlockUpperTriEquivOfAut`, `LinearMap.eigenspaceOneBlockUpperTriEquivOfBot`, `LinearMap.rank_eigenspace_one_blockUpperTriEnd_of_eigenspace_bot`, `LinearMap.finrank_eigenspace_one_blockUpperTriEnd_of_eigenspace_bot`: graph isomorphism and cardinal/finite dimension formulas when `id - A₁` is invertible (`A₁.eigenspace 1 = ⊥`).
- `LinearMap.exists_conj_prodMap_of_isSemisimple_blockUpperTriEnd`, `LinearMap.nonempty_eigenspaceBlockUpperTriEquivProd_of_isSemisimple`, `LinearMap.finrank_eigenspace_one_blockUpperTriEnd_of_pow_eq_one_of_ne_zero`, `LinearMap.finrank_eigenspace_one_blockUpperTriEnd_of_pow_eq_one`: semisimple conjugation to `A₁.prodMap A₂` and finite-order fixed-subspace dimension formula.
- `LinearMap.unipotentShearEnd`, `LinearMap.finrank_eigenspace_one_unipotentShearEnd`, `LinearMap.unipotentShearEnd_sq_zmod_two`, `LinearMap.not_unipotentShearEnd_pow_eq_one_rat`: unipotent shear sharpness witnesses over arbitrary fields, `ZMod 2`, and `ℚ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


