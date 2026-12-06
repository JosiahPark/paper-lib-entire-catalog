# Koopman Operator

Area `PaperLib.Dynamics.KoopmanOperator` of DeepMind's PaperLib: 9 modules, 520 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 70 | Deterministic $L^2$ and Stochastic Koopman Operators |
| `ContinuousFlow` | 47 | Continuous-Time Koopman Operators and Generalized Eigenfunctions |
| `EigenfunctionFlow` | 31 | Continuous-Time Flow Koopman Eigenfunctions and Forced Transport Identities |
| `Galerkin` | 62 | Finite-Dimensional Galerkin Koopman Approximation and Exact Polynomial Subspaces |
| `Generator` | 67 | Continuous-Time Flow Koopman Semigroups and Infinitesimal Generators |
| `InvariantSubspace` | 73 | Finite-Dimensional Koopman-Invariant Subspaces, Piecewise Stitching, and Equivariant Decomposition |
| `PerronFrobenius` | 95 | Perron–Frobenius Transfer Operators on Measures, $L^1$, and $L^2$ |
| `SpectralMeasure` | 48 | Unitary Spectral Measures, Koopman Angle Measures, and Filtered Spectral Densities |
| `Spectrum` | 27 | Spectral Structure of $L^2(\mu)$ Koopman Operators |

### Deterministic $L^2$ and Stochastic Koopman Operators

`PaperLib.Dynamics.KoopmanOperator.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/Basic.lean) · 70 public theorems · 7 definitions · 875 lines

This module develops the operator-theoretic foundations of deterministic and stochastic Koopman operators:

1. **Deterministic $L^2(\mu)$ Koopman operators**: for any measure-preserving map `f : X → X` on `(X, μ)`, the Koopman linear isometry `MeasureTheory.koopmanL2` and bounded linear operator `MeasureTheory.koopmanL2CLM` on `Lp ℂ 2 μ`, together with norm preservation, inner-product preservation, positive iterate power laws `koopmanL2CLM_pow_apply`, autocorrelation integral identities (with conjugate linearity in the first slot), and the equivalence with `MeasureTheory.IsKoopmanEigenfunction` and `MeasureTheory.koopmanL2PointSpectrum`.
2. **Unitary Koopman operators for a.e.-invertible maps**: given a second measure-preserving map `g : X → X` with `f ∘ g =ᵐ[μ] id`, the isometric equivalence `MeasureTheory.koopmanL2Equiv`, unitarity `MeasureTheory.koopmanL2CLM_mem_unitary`, spectral localization `MeasureTheory.spectrum_koopmanL2CLM_subset_circle` inside `Metric.sphere (0 : ℂ) 1`, adjoint identification `MeasureTheory.adjoint_koopmanL2CLM`, and the unitary integer-power group action `MeasureTheory.koopmanL2ZPow`.
3. **Stochastic Koopman operators on bounded continuous observables**: for a probability space `(Ω, P)` and a measurable family of continuous self-maps `f : Ω → X → X` on a first-countable space `X`, the contractive continuous linear operator `MeasureTheory.stochasticKoopman` on `X →ᵇ 𝕜` (`[RCLike 𝕜]`), constant and unit preservation, real positivity and monotonicity, and Dirac specialization `MeasureTheory.stochasticKoopman_dirac`.
4. **Concrete witnesses**: the unitary Koopman operator of the irrational circle rotation by `√2` on `AddCircle (1 : ℝ)` (unitarity, unit-circle spectrum, Fourier eigenvalue `fourier 1 a ≠ 1`, and off-circle spectral exclusion), and the coin-flip swap/identity stochastic Koopman operator on `Fin 2` under `MeasureTheory.uniformFinTwoMeasure` (strict contractivity averaging `(1, -1)` to `0` while fixing constants).

**Main declarations**

- `MeasureTheory.koopmanL2`, `MeasureTheory.koopmanL2CLM`, `MeasureTheory.koopmanL2CLM_pow_apply`, `MeasureTheory.inner_koopmanL2CLM_pow_left`, `MeasureTheory.inner_koopmanL2CLM_pow_right`, `MeasureTheory.inner_koopmanL2CLM_pow_self_left`, `MeasureTheory.inner_koopmanL2CLM_pow_self_right`, `MeasureTheory.koopmanL2CLM_smul_iff_isKoopmanEigenfunction`, `MeasureTheory.koopmanL2CLM_toLp_of_isKoopmanEigenfunction`, `MeasureTheory.mem_koopmanL2PointSpectrum_iff_eigenvalue_koopmanL2CLM`.
- `MeasureTheory.koopmanL2Equiv`, `MeasureTheory.koopmanL2CLM_mem_unitary`, `MeasureTheory.spectrum_koopmanL2CLM_subset_circle`, `MeasureTheory.adjoint_koopmanL2CLM`, `MeasureTheory.continuousLinearMap_adjoint_koopmanL2CLM`, `MeasureTheory.koopmanL2ZPow`.
- `MeasureTheory.stochasticKoopman`, `MeasureTheory.norm_stochasticKoopman_apply_le`, `MeasureTheory.norm_stochasticKoopman_le`, `MeasureTheory.stochasticKoopman_const`, `MeasureTheory.stochasticKoopman_one`, `MeasureTheory.stochasticKoopman_mono`, `MeasureTheory.stochasticKoopman_nonneg`, `MeasureTheory.stochasticKoopman_dirac`.
- `MeasureTheory.irrationalRotation_koopmanL2CLM_mem_unitary`, `MeasureTheory.irrationalRotation_koopmanL2CLM_spectrum_subset`, `MeasureTheory.irrationalRotation_koopmanL2CLM_fourier_one`, `MeasureTheory.irrationalRotation_koopmanL2CLM_two_not_mem_spectrum`, `MeasureTheory.stochasticKoopman_coinFlip_witness`, `MeasureTheory.exists_nontrivial_unitary_koopmanL2CLM`.

**Sources**: [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Lasota & Mackey 1994](https://doi.org/10.1007/978-1-4612-4286-4), *Chaos, Fractals, and Noise*; [Koopman 1931](https://doi.org/10.1073/pnas.17.5.315), *Hamiltonian Systems and Transformation in Hilbert Space*; [Mezić 2005](https://doi.org/10.1007/s11071-005-2824-x), *Spectral Properties of Dynamical Systems, Model Reduction and Decompositions*; [Brunton, Budišić, Kaiser & Kutz 2022](https://doi.org/10.1137/21m1401243), *Modern Koopman Theory for Dynamical Systems*


### Continuous-Time Koopman Operators and Generalized Eigenfunctions

`PaperLib.Dynamics.KoopmanOperator.ContinuousFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/ContinuousFlow.lean) · 47 public theorems · 8 definitions · 1,482 lines

This module develops the continuous-time Koopman operator semigroup and generalized Koopman eigenfunction theory for continuous flows `Flow ℝ X`:

1. **Continuous-time Koopman operator semigroup**: for any continuous flow `φ : Flow ℝ X` and topological semiring `𝕜`, the linear pullback operator `Flow.koopmanOp φ t : C(X, 𝕜) →ₗ[𝕜] C(X, 𝕜)` sending `ψ` to `x ↦ ψ (φ t x)`, together with the identity law `koopmanOp_zero`, semigroup composition laws `koopmanOp_add` and `koopmanOp_comp`, and semiconjugacy intertwining `koopmanOp_compRight`.
2. **Continuous-time Koopman eigenfunctions**: `Flow.IsKoopmanEigenfunction φ ψ μ` asserting `ψ (φ t x) = exp (μ * t) * ψ x` for all `t : ℝ` and `x : X`, closed under constant scaling, addition (for a common eigenvalue), and pointwise multiplication (adding eigenvalues), and invariant under topological conjugacy (`Flow.IsKoopmanEigenfunction.comp_homeomorph_symm`).
3. **Iterated differential shift and exponential-polynomial characterization**: the `k`-fold shifted differential operator `Flow.iteratedDerivShift μ k g t` iterating `f ↦ f' - μ f`, the exponential conjugation identity `Flow.iteratedDerivShift_eq_exp_mul_iteratedDeriv`, and the kernel characterization `Flow.iteratedDerivShift_eq_zero_iff_exists_poly` showing that for `C^k` functions (`1 ≤ k`), `(d/dt - μ)^k g = 0` holds iff `g(t) = exp (μ * t) * p(t)` for a complex polynomial `p` of degree strictly less than `k`.
4. **Generalized Koopman eigenfunctions**: `Flow.IsGenKoopmanEigenfunction φ ψ μ k` requiring `1 ≤ k` and `C^k` trajectory regularity with `(d/dt - μ)^k (t ↦ ψ (φ t x)) = 0`, together with the order-`1` bridge `Flow.isGenKoopmanEigenfunction_one_iff`, order monotonicity `Flow.IsGenKoopmanEigenfunction.mono`, and topological conjugacy invariance `Flow.IsGenKoopmanEigenfunction.comp_homeomorph_symm`.
5. **Linear-system generalized Koopman eigenfunctions**:
- `LinearFlow.isGenKoopmanEigenfunction_of_upperTriangular_ode`: for any bounded linear operator `A : E →L[ℝ] E` on a real Banach space and observables `ψ : E → Fin n → ℂ` solving an upper-triangular linear ODE along `A.flow` whose off-diagonal couplings preserve diagonal eigenvalues (`J i j ≠ 0 → J j j = J i i`, as in Jordan normal form), coordinate `i` is a generalized Koopman eigenfunction of `A.flow` with eigenvalue `J i i` and order `n - i`.
- `Matrix.exists_basis_genKoopmanEigenfunctions` and `Matrix.exists_real_basis_genKoopmanEigenfunctions`: existence of a basis of generalized eigenvectors of `Aᵀ` inducing generalized Koopman eigenfunction coordinate functionals for `A.expFlow` (and its `EuclideanSpace` and `ContinuousLinearMap.flow` transports) over `ℂ`, and over `ℝ` whenever `A.charpoly.Splits`.
6. **Concrete positive and negative witnesses**: the `2 × 2` Jordan shear block (where coordinate `1` is an order-`1` eigenfunction and coordinate `0` is an order-`2` generalized eigenfunction that is not order-`1` for any eigenvalue), a `2 × 2` upper-triangular system with distinct diagonal entries showing sharpness of diagonal block compatibility, the planar harmonic oscillator, and a non-smooth piecewise-quadratic homeomorphic conjugacy witness.

**Main declarations**

- `Flow.koopmanOp`, `Flow.koopmanOp_def`, `Flow.koopmanOp_apply`, `Flow.koopmanOp_zero`, `Flow.koopmanOp_add`, `Flow.koopmanOp_comp`.
- `Flow.IsKoopmanEigenfunction`, `Flow.isKoopmanEigenfunction_def`, `Flow.isKoopmanEigenfunction_iff`, `Flow.IsKoopmanEigenfunction.const_mul`, `Flow.IsKoopmanEigenfunction.add`, `Flow.IsKoopmanEigenfunction.mul`, `Flow.IsKoopmanEigenfunction.comp_homeomorph_symm`.
- `Flow.iteratedDerivShift`, `Flow.iteratedDerivShift_eq_exp_mul_iteratedDeriv`, `Flow.iteratedDerivShift_eq_zero_iff_exists_poly`.
- `Flow.IsGenKoopmanEigenfunction`, `Flow.isGenKoopmanEigenfunction_def`, `Flow.isGenKoopmanEigenfunction_one_iff`, `Flow.IsGenKoopmanEigenfunction.mono`, `Flow.IsGenKoopmanEigenfunction.comp_homeomorph_symm`.
- `LinearFlow.isGenKoopmanEigenfunction_of_upperTriangular_ode`, `LinearFlow.isGenKoopmanEigenfunction_of_upperTriangular_const_diag`, `Module.End.iSup_maxGenEigenspace_eq_top_of_charpoly_splits`, `Matrix.expFlow`, `Matrix.exists_basis_genKoopmanEigenfunctions`, `Matrix.exists_real_basis_genKoopmanEigenfunctions`.
- `Dynamics.jordanShearTwo_coord_one_eigenfunction`, `Dynamics.jordanShearTwo_coord_zero_order_two`, `Dynamics.not_isGenKoopmanEigenfunction_upperTriangular_distinct_diag`, `Dynamics.planarHarmonicOscillator_complex_eigenfunction`, `Dynamics.piecewiseQuadConjugacy_genKoopmanEigenfunction_witness`.

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Koopman 1931](https://doi.org/10.1073/pnas.17.5.315), *Hamiltonian Systems and Transformation in Hilbert Space*; [Mezić 2012](https://doi.org/10.1146/annurev-fluid-011212-140652), *Analysis of Fluid Flows via Spectral Properties of the Koopman Operator*; [Brunton, Budišić, Kaiser & Kutz 2022](https://doi.org/10.1137/21m1401243), *Modern Koopman Theory for Dynamical Systems*


### Continuous-Time Flow Koopman Eigenfunctions and Forced Transport Identities

`PaperLib.Dynamics.KoopmanOperator.EigenfunctionFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/EigenfunctionFlow.lean) · 31 public theorems · 7 definitions · 676 lines

This module develops continuous-time Koopman composition operators, Lie-derivative Koopman eigenfunctions along vector fields, exponential trajectory evolution laws, algebraic and real-power closure properties, real/imaginary block decomposition for complex eigenfunctions, forced transport path-integral identities, and concrete examples on `Fin 1 → ℝ`:

1. **Continuous-time Koopman flow operator (`Dynamics.koopmanFlowOp`)**: composition action $(K^t \psi)(x) := \psi(s(t, x))$ along a flow map $s : \mathbb{R} \to E \to E$, together with identity at $t = 0$ (`Dynamics.koopmanFlowOp_zero`) and contravariant semigroup composition $K^{a+b}\psi = K^b(K^a\psi)$ (`Dynamics.koopmanFlowOp_add`).
2. **Flow Koopman eigenfunctions (`Dynamics.IsFlowKoopmanEigenfunctionOn`, `Dynamics.IsFlowKoopmanEigenfunction`)**: infinitesimal Lie-derivative characterization $L_f \varphi(x) = \lambda \cdot \varphi(x)$ on a domain $U \subseteq E$ or globally on $E$.
3. **Exponential trajectory evolution laws (`Dynamics.IsFlowKoopmanEigenfunctionOn.apply_traj_eq_exp`, `Dynamics.IsFlowKoopmanEigenfunctionOn.apply_traj_eq_cexp`)**: along differentiable trajectories $\dot{x}(\tau) = f(x(\tau))$ remaining in $U$ over $[t_0, t_1]$, real and complex eigenfunctions evolve by $\varphi(x(t_1)) = e^{\lambda (t_1 - t_0)} \varphi(x(t_0))$.
4. **Eigenfunction algebra and real-power closure (`Dynamics.IsFlowKoopmanEigenfunctionOn.mul`, `Dynamics.IsFlowKoopmanEigenfunctionOn.pow`, `Dynamics.IsFlowKoopmanEigenfunctionOn.mul_pow`, `Dynamics.IsFlowKoopmanEigenfunctionOn.rpow`, `Dynamics.IsFlowKoopmanEigenfunctionOn.mul_rpow`)**: products, natural powers, monomials, and positive-locus real powers of flow Koopman eigenfunctions remain eigenfunctions with linearly combined eigenvalues.
5. **Complex-conjugate real/imaginary block decomposition (`Dynamics.IsFlowKoopmanEigenfunctionOn.re_im_lieDeriv`, `Dynamics.IsFlowKoopmanEigenfunctionOn.re_im`)**: decomposing $L_f \varphi = (\alpha + i\beta)\varphi$ into the $2 \times 2$ real rotation-dilation system for $\mathrm{Re}\,\varphi$ and $\mathrm{Im}\,\varphi$.
6. **Forced transport PDE and path-integral correction (`Dynamics.pathIntegralCorrection`, `Dynamics.forced_transport_pathIntegral_eq`, `Dynamics.forced_transport_tendsto_improperIntegral`)**: variation-of-constants representation $\eta(x) = e^{-\lambda T}\eta(x(T)) + \int_0^T e^{-\lambda \tau} g(x(\tau))\,d\tau$ for solutions of $L_f \eta - \lambda \eta = -g$ and its improper-integral limit as $T \to \infty$.
7. **Concrete examples on `Fin 1 → ℝ`**: linear scaling flow $\dot{x}_0 = a x_0$ with coordinate eigenfunction $\varphi(x) = x_0$, monomial and real-power eigenfunctions, and a damped forced transport example.

**Main declarations**

- `Dynamics.koopmanFlowOp`, `Dynamics.koopmanFlowOp_def`, `Dynamics.koopmanFlowOp_apply`, `Dynamics.koopmanFlowOp_zero`, `Dynamics.koopmanFlowOp_add`.
- `Dynamics.IsFlowKoopmanEigenfunctionOn`, `Dynamics.isFlowKoopmanEigenfunctionOn_def`, `Dynamics.isFlowKoopmanEigenfunctionOn_iff`, `Dynamics.IsFlowKoopmanEigenfunction`, `Dynamics.isFlowKoopmanEigenfunction_def`, `Dynamics.isFlowKoopmanEigenfunction_iff`.
- `Dynamics.IsFlowKoopmanEigenfunctionOn.apply_traj_eq_exp`, `Dynamics.IsFlowKoopmanEigenfunctionOn.apply_traj_eq_cexp`.
- `Dynamics.IsFlowKoopmanEigenfunctionOn.mul`, `Dynamics.IsFlowKoopmanEigenfunctionOn.pow`, `Dynamics.IsFlowKoopmanEigenfunctionOn.mul_pow`, `Dynamics.IsFlowKoopmanEigenfunctionOn.rpow`, `Dynamics.IsFlowKoopmanEigenfunctionOn.mul_rpow`.
- `Dynamics.IsFlowKoopmanEigenfunctionOn.re_im_lieDeriv`, `Dynamics.IsFlowKoopmanEigenfunctionOn.re_im`.
- `Dynamics.pathIntegralCorrection`, `Dynamics.pathIntegralCorrection_def`, `Dynamics.forced_transport_pathIntegral_eq`, `Dynamics.forced_transport_tendsto_improperIntegral`.
- `Dynamics.scalingVectorField`, `Dynamics.scalingFlow`, `Dynamics.coordZeroObs`, `Dynamics.isFlowKoopmanEigenfunction_coordZeroObs`, `Dynamics.koopmanFlowOp_scalingFlow_coordZeroObs`, `Dynamics.isFlowKoopmanEigenfunction_coordZeroObs_pow`, `Dynamics.isFlowKoopmanEigenfunctionOn_coordZeroObs_rpow`, `Dynamics.scalingForcedTransport_tendsto`.

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Mezić 2012](https://doi.org/10.1146/annurev-fluid-011212-140652), *Analysis of Fluid Flows via Spectral Properties of the Koopman Operator*; [Brunton, Budišić, Kaiser & Kutz 2022](https://doi.org/10.1137/21m1401243), *Modern Koopman Theory for Dynamical Systems*; [Mezić 2005](https://doi.org/10.1007/s11071-005-2824-x), *Spectral Properties of Dynamical Systems, Model Reduction and Decompositions*


### Finite-Dimensional Galerkin Koopman Approximation and Exact Polynomial Subspaces

`PaperLib.Dynamics.KoopmanOperator.Galerkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/Galerkin.lean) · 62 public theorems · 13 definitions · 1,342 lines

Develops the continuous-time Koopman Lie-derivative generator along ordinary differential equations, the Lebesgue-orthonormal multivariate tensor Legendre basis on the hypercube $[-1, 1]^m$, polynomial total-degree invariance under linear vector fields, finite-dimensional $L^2(\Omega)$ Galerkin Koopman projection and spectral reconstruction, exact Legendre–Galerkin state propagation for linear systems $\dot{x} = A x$ at any total degree $D \ge 1$, and concrete witnesses (the planar harmonic oscillator and $D = 0$ degree-bound sharpness).

**Main declarations**

- **Continuous-time Koopman Lie-derivative generator (`Dynamics`)**: `Dynamics.koopmanLieDeriv`, `Dynamics.koopmanLieDeriv_const`, `Dynamics.koopmanLieDeriv_add`, `Dynamics.koopmanLieDeriv_sub`, `Dynamics.koopmanLieDeriv_smul`, `Dynamics.koopmanLieDeriv_linear_comb`, `Dynamics.koopmanLieDeriv_finset_sum`, `HasDerivAt.comp_koopmanLieDeriv`, `Dynamics.koopmanLieDeriv_eq_sum_single`, `Dynamics.koopmanLieDeriv_eq_sum_partial`, `Dynamics.eq_exp_smul_mulVec_of_hasDerivAt`, `Dynamics.eq_exp_smul_mulVec_of_koopmanLieDeriv`, `Dynamics.eq_exp_diagonal_of_koopmanLieDeriv`.
- **Lebesgue-orthonormal Legendre basis on $[-1, 1]^m$ & linear Lie invariance (`Polynomial`)**: `Polynomial.lebesgueLegendreFun`, `Polynomial.integral_lebesgueLegendreFun_mul`, `Polynomial.tensorLebesgueLegendreFun`, `Polynomial.unitCube`, `Polynomial.measurableSet_unitCube`, `Polynomial.volume_unitCube`, `Polynomial.volume_unitCube_lt_top`, `Polynomial.integral_tensorLebesgueLegendreFun_mul`, `Polynomial.tensorLebesgueLegendrePoly`, `Polynomial.eval_tensorLebesgueLegendrePoly`, `Polynomial.totalDegree_tensorLebesgueLegendrePoly_le`, `Polynomial.exists_eq_sum_tensorLebesgueLegendrePoly`, `Polynomial.coord_eq_smul_tensorLebesgueLegendreFun`, `Polynomial.single_one_mem_principalLatticeFinset`, `Polynomial.mvPolyLieDerivLinear`, `Polynomial.eval_mvPolyLieDerivLinear`, `Polynomial.totalDegree_mvPolyLieDerivLinear_le`.
- **Galerkin Koopman matrices, eigendecomposition, and linear-ODE exactness (`Dynamics`)**: `Dynamics.galerkinKoopmanMatrix`, `Dynamics.galerkinObservableMatrix`, `Dynamics.galerkinKoopmanMatrix_eq_coeff`, `Dynamics.galerkinObservableMatrix_eq_coeff`, `Dynamics.galerkin_eq_exp_mulVec`, `Dynamics.galerkin_observable_eigendecomp`, `Dynamics.legendreGalerkin_linear_exact`, `Dynamics.legendreGalerkinBasis`, `Dynamics.legendreGalerkin_linear_exact_canonical`.
- **Concrete witnesses (`Dynamics`)**: `Dynamics.harmonicOscMatrix`, `Dynamics.harmonicOscMultiIndex`, `Dynamics.harmonicOscBasis`, `Dynamics.galerkinKoopmanMatrix_harmonicOsc`, `Dynamics.galerkinObservableMatrix_harmonicOsc`, `Dynamics.harmonicOsc_galerkin_exact`, `Dynamics.exists_degree_zero_galerkin_ne_trajectory`.

**Sources**: [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Williams, Kevrekidis & Rowley 2015](https://doi.org/10.1007/s00332-015-9258-5), *A Data-Driven Approximation of the Koopman Operator: Extending Dynamic Mode Decomposition*; [Korda & Mezić 2017](https://doi.org/10.1007/s00332-017-9423-0), *On Convergence of Extended Dynamic Mode Decomposition to the Koopman Operator*; [Brunton, Budišić, Kaiser & Kutz 2022](https://doi.org/10.1137/21m1401243), *Modern Koopman Theory for Dynamical Systems*


### Continuous-Time Flow Koopman Semigroups and Infinitesimal Generators

`PaperLib.Dynamics.KoopmanOperator.Generator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/Generator.lean) · 67 public theorems · 13 definitions · 987 lines

This module develops the continuous-time Koopman semigroup on topological flows, its infinitesimal generator (Lie derivative) along vector fields on normed spaces, trajectory chain rules, eigenfunction characterizations and monomial/dictionary closure, and an explicit nonlinear planar witness:

1. **Continuous-time Koopman semigroup (`Flow.koopman`)**: for any topological flow `Φ : Flow ℝ X`, the pullback family `Φ.koopman t φ x₀ = φ (Φ t x₀)`, semigroup identities (`Flow.koopman_zero`, `Flow.koopman_add`, `Flow.koopman_comp`), pointwise algebra laws (`Flow.koopman_add_fun`, `Flow.koopman_smul_fun`, `Flow.koopman_mul_fun`, `Flow.koopman_pow_fun`), and the bundled linear operator `Flow.koopmanLinearMap`.
2. **Infinitesimal generator / Lie derivative (`ODE.koopmanGenerator`)**: the directional Fréchet derivative `ODE.koopmanGenerator v φ x = fderiv ℝ φ x (v x)`, linearity and Leibniz/power rules (`ODE.koopmanGenerator_add`, `ODE.koopmanGenerator_smul`, `ODE.koopmanGenerator_const`, `ODE.koopmanGenerator_mul`, `ODE.koopmanGenerator_pow`), and the Hilbert-space gradient inner-product identity `ODE.koopmanGenerator_eq_inner_gradient`.
3. **Generator limit and trajectory chain rules**: time-zero derivative `Flow.hasDerivAt_koopman_of_hasDerivAt`, specialization `Flow.hasDerivAt_koopman_flowOfLipschitz` to `TauCeti.flowOfLipschitz`, difference-quotient limit `Flow.tendsto_koopman_sub_div_zero`, and scalar/vector trajectory chain rules (`ODE.hasDerivWithinAt_comp_of_koopmanGenerator`, `ODE.hasDerivAt_comp_of_koopmanGenerator`, `ODE.hasDerivWithinAt_vec_comp_of_koopmanGenerator`, `ODE.IsGlobalForwardODESol.hasDerivWithinAt_comp_koopmanGenerator`).
4. **Real Koopman eigenfunctions and closure laws**: real flow eigenfunction predicate (`Flow.IsRealKoopmanEigenfunction`), forward and converse generator characterizations (`Flow.IsRealKoopmanEigenfunction.koopmanGenerator_eq`, `Flow.isRealKoopmanEigenfunction_of_koopmanGenerator_eq`), monomial product closure (`Flow.IsRealKoopmanEigenfunction.mul_pow`, `ODE.koopmanGenerator_mul_pow_of_koopmanGenerator_eq`), and invertible linear dictionary conjugation `ODE.koopmanGenerator_mulVec_eigenDict`.
5. **Concrete nonlinear planar witness**: the planar quadratic-drift field `ODE.nonlinearPlanarField` (`v(x₁, x₂) = (-x₁, -3x₂ + x₁²)`), its explicit global flow `Flow.nonlinearPlanarFlow`, real Koopman eigenfunctions `ODE.nonlinearPlanarObs₁` (eigenvalue `-1`), `ODE.nonlinearPlanarObs₂` (eigenvalue `-3`), and monomial product (eigenvalue `-5`), together with the exact 3D linear lifted generator system `ODE.koopmanGenerator_nonlinearPlanarDict`.

**Main declarations**

- `Flow.koopman`, `Flow.koopman_def`, `Flow.koopman_apply`, `Flow.koopman_zero`, `Flow.koopman_add`, `Flow.koopman_comp`, `Flow.koopman_add_fun`, `Flow.koopman_smul_fun`, `Flow.koopmanLinearMap`, `Flow.koopman_mul_fun`, `Flow.koopman_pow_fun`.
- `ODE.koopmanGenerator`, `ODE.koopmanGenerator_def`, `ODE.koopmanGenerator_apply`, `ODE.koopmanGenerator_add`, `ODE.koopmanGenerator_smul`, `ODE.koopmanGenerator_const`, `ODE.koopmanGenerator_mul`, `ODE.koopmanGenerator_pow`, `ODE.koopmanGenerator_eq_inner_gradient`.
- `Flow.hasDerivAt_koopman_of_hasDerivAt`, `Flow.hasDerivAt_koopman_flowOfLipschitz`, `Flow.tendsto_koopman_sub_div_zero`, `ODE.hasDerivWithinAt_comp_of_koopmanGenerator`, `ODE.hasDerivAt_comp_of_koopmanGenerator`, `ODE.hasDerivWithinAt_vec_comp_of_koopmanGenerator`.
- `Flow.IsRealKoopmanEigenfunction`, `Flow.IsRealKoopmanEigenfunction.koopmanGenerator_eq`, `Flow.isRealKoopmanEigenfunction_of_koopmanGenerator_eq`, `Flow.IsRealKoopmanEigenfunction.mul_pow`, `ODE.koopmanGenerator_mul_pow_of_koopmanGenerator_eq`, `ODE.koopmanGenerator_mulVec_eigenDict`.
- `ODE.nonlinearPlanarField`, `Flow.nonlinearPlanarFlow`, `Flow.isRealKoopmanEigenfunction_nonlinearPlanarObs₁`, `Flow.isRealKoopmanEigenfunction_nonlinearPlanarObs₂`, `Flow.isRealKoopmanEigenfunction_nonlinearPlanarProd`, `ODE.koopmanGenerator_nonlinearPlanarDict`.

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Koopman 1931](https://doi.org/10.1073/pnas.17.5.315), *Hamiltonian Systems and Transformation in Hilbert Space*; [Brunton, Budišić, Kaiser & Kutz 2022](https://doi.org/10.1137/21m1401243), *Modern Koopman Theory for Dynamical Systems*; [Mezić 2012](https://doi.org/10.1146/annurev-fluid-011212-140652), *Analysis of Fluid Flows via Spectral Properties of the Koopman Operator*


### Finite-Dimensional Koopman-Invariant Subspaces, Piecewise Stitching, and Equivariant Decomposition

`PaperLib.Dynamics.KoopmanOperator.InvariantSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/InvariantSubspace.lean) · 73 public theorems · 8 definitions · 1,395 lines

This module develops reusable finite-dimensional Koopman-invariant subspace theory, piecewise indicator stitching on disjoint forward-invariant partitions, and equivariant Koopman decompositions:

1. **Finite-dimensional Koopman-invariant subspaces and linear state reconstruction**: `Dynamics.IsKoopmanInvariantSubspace`, `Dynamics.IsFlowKoopmanInvariantSubspace`, `Dynamics.IsKoopmanInvariantOn`, `Dynamics.IsLinearlyReconstructedOn`, finite-dimensional iteration `Dynamics.IsKoopmanInvariantOn.iterate`, linear reconstruction `Dynamics.IsKoopmanInvariantOn.iterate_reconstruct`, and diagonalization into Koopman modes (`Dynamics.IsKoopmanInvariantOn.diagonal_modes`, `Dynamics.IsKoopmanInvariantOn.iterate_reconstruct_diagonal`).
2. **Piecewise indicator stitching and $L^2(\mu)$ weak reconstruction**: forward invariance of disjoint partition indicators (`Dynamics.indicator_comp_eq_of_pairwiseDisjoint_mapsTo`, `Dynamics.indicator_comp_ae_eq_of_pairwiseDisjoint_mapsTo`), piecewise stitched observables `Dynamics.stitchedObservable`, block-invariant evolution on the partition union `Dynamics.stitchedObservable_comp_eq_on_iUnion`, preservation of linear independence `Dynamics.linearIndependent_stitchedObservable`, piecewise stitched reconstruction `Dynamics.stitchedReconstruction`, $L^2(\mu)$ zero-error collapse (`Dynamics.eLpNorm_sub_stitchedReconstruction_eq_zero`, `Dynamics.integral_norm_sq_sub_stitchedReconstruction_eq_zero`), and piecewise $L^2(\mu)$ error decomposition (`Dynamics.integral_norm_sq_sub_stitchedReconstruction_eq_sum`).
3. **$\Gamma$-equivariant dynamics, Lipschitz flows, and equivariant Koopman decomposition**: `Dynamics.IsFlowEquivariant` (paired with `Dynamics.IsEquivariant`), equivariant derivative and flow transport (`Dynamics.hasDerivAt_smul_of_isEquivariant`, `Dynamics.flowOfLipschitz_smul`), equivariant orbit reconstruction from a single fundamental domain (`Dynamics.equivariant_koopman_iterate_pullback_eq_of_mem`, `Dynamics.equivariant_koopman_iterate_eq_of_mem`, `Dynamics.equivariant_koopman_iterate_ae_eq`), and intertwining dimension reduction with scalar group-action specialization (`Dynamics.equivariant_koopman_iterate_reduced_eq_of_mem`, `Dynamics.equivariant_koopman_iterate_scalar_eq_of_mem`).
4. **Concrete nontrivial witnesses and counterexamples**: a sign-flip $\mathbb{Z}^\times$-equivariant piecewise-affine map on $\mathbb{R}$ with exact two-dimensional diagonalizable Koopman dynamics on $(0, \infty)$ and scalar dimension reduction, a globally Lipschitz linear contraction flow, piecewise stitched linear independence and $L^2(\mathrm{Lebesgue})$ reconstruction, and negative counterexamples for non-equivariant shifts and nonlinear non-invariant subspaces.

**Main declarations**

- `Dynamics.IsKoopmanInvariantSubspace`, `Dynamics.IsFlowKoopmanInvariantSubspace`, `Dynamics.IsKoopmanInvariantOn`, `Dynamics.IsLinearlyReconstructedOn`, `Dynamics.IsKoopmanInvariantOn.iterate`, `Dynamics.IsKoopmanInvariantOn.iterate_reconstruct`, `Dynamics.IsKoopmanInvariantOn.diagonal_modes`.
- `Dynamics.indicator_comp_eq_of_pairwiseDisjoint_mapsTo`, `Dynamics.indicator_comp_ae_eq_of_pairwiseDisjoint_mapsTo`, `Dynamics.stitchedObservable`, `Dynamics.stitchedObservable_comp_eq_on_iUnion`, `Dynamics.linearIndependent_stitchedObservable`, `Dynamics.stitchedReconstruction`, `Dynamics.stitchedReconstruction_eq_on_iUnion`, `Dynamics.eLpNorm_sub_stitchedReconstruction_eq_zero`, `Dynamics.integral_norm_sq_sub_stitchedReconstruction_eq_zero`, `Dynamics.integral_norm_sq_sub_stitchedReconstruction_eq_sum`.
- `Dynamics.IsFlowEquivariant`, `Dynamics.hasDerivAt_smul_of_isEquivariant`, `Dynamics.flowOfLipschitz_smul`, `Dynamics.equivariant_koopman_iterate_pullback_eq_of_mem`, `Dynamics.equivariant_koopman_iterate_eq_of_mem`, `Dynamics.equivariant_koopman_iterate_ae_eq`, `Dynamics.equivariant_koopman_iterate_reduced_eq_of_mem`, `Dynamics.equivariant_koopman_iterate_scalar_eq_of_mem`.

**Sources**: [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Lasota & Mackey 1994](https://doi.org/10.1007/978-1-4612-4286-4), *Chaos, Fractals, and Noise*; [Korda & Mezić 2018](https://doi.org/10.1016/j.automatica.2018.03.046), *Linear predictors for nonlinear dynamical systems: Koopman operator meets model predictive control*; [Brunton, Budišić, Kaiser & Kutz 2022](https://doi.org/10.1137/21m1401243), *Modern Koopman Theory for Dynamical Systems*; [Mezić 2005](https://doi.org/10.1007/s11071-005-2824-x), *Spectral Properties of Dynamical Systems, Model Reduction and Decompositions*


### Perron–Frobenius Transfer Operators on Measures, $L^1$, and $L^2$

`PaperLib.Dynamics.KoopmanOperator.PerronFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/PerronFrobenius.lean) · 95 public theorems · 8 definitions · 1,499 lines

This module develops the Perron–Frobenius transfer operator across measures, complex vector measures, Radon–Nikodym densities on $L^1(\mu)$, diffeomorphism Jacobians on finite-dimensional normed spaces, and $L^2(\mu)$ Hilbert-space adjoint duality with the Koopman operator:

1. **Measure- and complex-measure Perron–Frobenius operators** (`perronFrobeniusMeasure`, `perronFrobeniusComplex`): functoriality, invariant-measure and QMP characterizations, and Krylov–Bogoliubov existence of ergodic regular invariant probability measures.
2. **Density Perron–Frobenius operators on `Lp ℝ 1 μ` and `Lp ℂ 1 μ`** (`perronFrobeniusL1Real`, `perronFrobeniusL1`): for `[SigmaFinite μ]` and `QuasiMeasurePreserving T μ μ` (without assuming `SigmaFinite (μ.map T)`), pushing forward `μ.withDensity (ofReal g±)` yields contractions with positivity, Markov integral preservation, functoriality, and $L^\infty$–$L^1$ duality.
3. **Diffeomorphism Jacobian density formula**: for mutually inverse `T, S : E → E` (`T` measurable, `S` differentiable) on a finite-dimensional real normed space with additive Haar measure `μ` (or `volume`), `QuasiMeasurePreserving T μ μ` holds and `perronFrobeniusL1Real T hqmp g =ᵐ[μ] fun z ↦ |(fderiv ℝ S z).det| * g (S z)`.
4. **Duality with Koopman and spectral bridge**: `lpTwoToOneCLM`, `perronFrobeniusL2`, agreement with `perronFrobeniusL1` on `L²`, `P ∘ U = id`, and the Fourier bridge to `MeasureTheory.koopmanAngleMeasure`.
5. **Concrete witnesses and non-QMP counterexamples**: circle doubling Haar invariance on `AddCircle 1`, dilation non-invariance and 1D Jacobian density on `(ℝ, volume)`, irrational-rotation evaluation on `AddCircle 1`, and a non-QMP constant map.

**Main declarations**

- `MeasureTheory.perronFrobeniusMeasure`, `MeasureTheory.perronFrobeniusComplex`, `MeasureTheory.exists_ergodic_regular_isProbabilityMeasure_perronFrobeniusMeasure`
- `MeasureTheory.perronFrobeniusL1Real`, `MeasureTheory.perronFrobeniusL1`, `MeasureTheory.setIntegral_perronFrobeniusL1Real`, `MeasureTheory.setIntegral_perronFrobeniusL1`, `MeasureTheory.integral_comp_mul_perronFrobeniusL1Real`, `MeasureTheory.integral_comp_mul_perronFrobeniusL1`
- `MeasureTheory.quasiMeasurePreserving_of_leftInverse_rightInverse`, `MeasureTheory.perronFrobeniusL1Real_ae_eq_abs_det_fderiv_mul`, `MeasureTheory.perronFrobeniusL1_ae_eq_abs_det_fderiv_smul`
- `MeasureTheory.lpTwoToOneCLM`, `MeasureTheory.perronFrobeniusL2`, `MeasureTheory.lpTwoToOneCLM_perronFrobeniusL2`, `MeasureTheory.koopmanAngleFourierCoeff_eq_inner_perronFrobeniusL2_pow_right`, `MeasureTheory.koopmanAngleFourierCoeff_neg_eq_inner_perronFrobeniusL2_pow_left`
- `MeasureTheory.perronFrobeniusMeasure_two_nsmul_haarAddCircle`, `MeasureTheory.perronFrobeniusMeasure_two_mul_volume_ne`, `MeasureTheory.perronFrobeniusL1Real_two_mul_ae_eq`, `MeasureTheory.irrationalRotation_perronFrobeniusL1_fourierLp_one`, `MeasureTheory.not_quasiMeasurePreserving_const_zero_volume`

**Sources**: [Lasota & Mackey 1994](https://doi.org/10.1007/978-1-4612-4286-4), *Chaos, Fractals, and Noise*; [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Koopman 1931](https://doi.org/10.1073/pnas.17.5.315), *Hamiltonian Systems and Transformation in Hilbert Space*; [Brunton, Budišić, Kaiser & Kutz 2022](https://doi.org/10.1137/21m1401243), *Modern Koopman Theory for Dynamical Systems*; [Mezić 2005](https://doi.org/10.1007/s11071-005-2824-x), *Spectral Properties of Dynamical Systems, Model Reduction and Decompositions*


### Unitary Spectral Measures, Koopman Angle Measures, and Filtered Spectral Densities

`PaperLib.Dynamics.KoopmanOperator.SpectralMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/SpectralMeasure.lean) · 48 public theorems · 11 definitions · 786 lines

This module develops the projection-valued spectral measure and Fourier–angle measure theory of unitary operators and invertible measure-preserving Koopman operators:

1. **Unitary projection-valued spectral measure on $S^1$**:
- `MeasureTheory.unitaryCircleRep`: continuous functional calculus `⋆`-algebra homomorphism `C(Metric.sphere (0 : ℂ) 1, ℂ) →⋆ₐ[ℂ] (H →L[ℂ] H)` via `cfcHomSuperset` and `spectrum.subset_circle_of_unitary`.
- `MeasureTheory.unitarySpectralPVM`: the associated `TauCeti.ProjValMeasure` on `Metric.sphere (0 : ℂ) 1`, recovering `U`, `U ^ n`, and integer powers `(((⟨U, hU⟩ : unitary _) ^ k : unitary _) : H →L[ℂ] H)`, with probability diagonal measures on unit vectors and exact moment formulas `MeasureTheory.inner_unitary_pow_left` and `MeasureTheory.inner_unitary_pow_right`.
2. **Koopman spectral measure and angle measure on $(-\pi, \pi]$**:
- `MeasureTheory.koopmanSpectralPVM`, `MeasureTheory.koopmanScalarMeasure`, `MeasureTheory.circleArg`, `MeasureTheory.koopmanAnglePVM`, and `MeasureTheory.koopmanAngleMeasure`, together with probability normalization on unit `L²` observables and vanishing mass off `Set.Ioc (-Real.pi) Real.pi`.
- `MeasureTheory.koopmanAngleFourierCoeff`: Fourier coefficients on `ℝ`, conjugate symmetry `MeasureTheory.koopmanAngleFourierCoeff_neg`, and the exact autocorrelation identity `MeasureTheory.koopmanAngleFourierCoeff_koopmanAngleMeasure` linking the `n`-th Fourier coefficient of `koopmanAngleMeasure` to `(2 * Real.pi)⁻¹ * ⟪koopmanL2ZPow ... n φ, φ⟫_ℂ`.
3. **Filtered spectral density approximation**:
- `MeasureTheory.spectralDensityApprox`: symmetric truncated Fourier sum weighted by `filt`.
- `MeasureTheory.spectralDensityApprox_im_eq_zero`: real-valuedness when `filt` is even and `a (-n) = star (a n)`.
- `MeasureTheory.intervalIntegral_spectralDensityApprox`: exact mass integral over `(-Real.pi)..Real.pi` equal to `(2 * Real.pi : ℂ) * (filt 0 : ℂ) * a 0`.
4. **Concrete spectral witnesses**:
- Irrational circle rotation by `√2` on `AddCircle (1 : ℝ)` at `φ = fourierLp 2 1`: exact Dirac collapse `MeasureTheory.irrationalRotation_koopmanScalarMeasure_fourierLp_one` and explicit Fourier coefficients `MeasureTheory.irrationalRotation_koopmanAngleFourierCoeff_fourierLp_one`.
- Negative non-even filter counterexample `MeasureTheory.exists_nonEven_filter_spectralDensityApprox_im_ne_zero`.

**Main declarations**

- `MeasureTheory.unitaryCircleRep`, `MeasureTheory.unitarySpectralPVM`, `MeasureTheory.unitarySpectralPVM_integral_id`, `MeasureTheory.unitarySpectralPVM_integral_pow`, `MeasureTheory.unitarySpectralPVM_integral_zpow`, `MeasureTheory.isProbabilityMeasure_unitarySpectralPVM_diag`, `MeasureTheory.inner_unitary_pow_left`, `MeasureTheory.inner_unitary_pow_right`, `MeasureTheory.inner_unitary_zpow_left`, `MeasureTheory.inner_unitary_zpow_right`.
- `MeasureTheory.koopmanSpectralPVM`, `MeasureTheory.koopmanScalarMeasure`, `MeasureTheory.isProbabilityMeasure_koopmanScalarMeasure`, `MeasureTheory.circleArg`, `MeasureTheory.measurable_circleArg`, `MeasureTheory.circleArg_mem_Ioc`, `MeasureTheory.exp_I_mul_circleArg`, `MeasureTheory.koopmanAnglePVM`, `MeasureTheory.koopmanAngleMeasure`, `MeasureTheory.isProbabilityMeasure_koopmanAngleMeasure`, `MeasureTheory.koopmanAngleMeasure_compl_Ioc`, `MeasureTheory.koopmanAngleFourierCoeff`, `MeasureTheory.koopmanAngleFourierCoeff_neg`, `MeasureTheory.koopmanAngleFourierCoeff_koopmanAngleMeasure`, `MeasureTheory.koopmanAngleFourierCoeff_koopmanAngleMeasure_ofNat`.
- `MeasureTheory.spectralDensityApprox`, `MeasureTheory.spectralDensityApprox_conj_eq`, `MeasureTheory.spectralDensityApprox_im_eq_zero`, `MeasureTheory.intervalIntegral_spectralDensityApprox`, `MeasureTheory.intervalIntegral_spectralDensityApprox_koopmanAngle`.
- `MeasureTheory.irrationalRotation_koopmanScalarMeasure_fourierLp_one`, `MeasureTheory.irrationalRotation_koopmanAngleMeasure_fourierLp_one`, `MeasureTheory.irrationalRotation_koopmanAngleFourierCoeff_fourierLp_one`, `MeasureTheory.exists_nonEven_filter_spectralDensityApprox_im_ne_zero`, `MeasureTheory.heavisideFilter_spectralDensityApprox_im_eq_one`.

**Sources**: [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Koopman 1931](https://doi.org/10.1073/pnas.17.5.315), *Hamiltonian Systems and Transformation in Hilbert Space*; [Mezić 2005](https://doi.org/10.1007/s11071-005-2824-x), *Spectral Properties of Dynamical Systems, Model Reduction and Decompositions*; [Mezić 2012](https://doi.org/10.1146/annurev-fluid-011212-140652), *Analysis of Fluid Flows via Spectral Properties of the Koopman Operator*


### Spectral Structure of $L^2(\mu)$ Koopman Operators

`PaperLib.Dynamics.KoopmanOperator.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/KoopmanOperator/Spectrum.lean) · 27 public theorems · 1 definitions · 1,319 lines

This module develops operator-spectral characterizations for normal operators, non-surjective linear isometries, bounded non-measure-preserving Koopman operators, and ergodic probability-preserving Koopman operators on $L^2(\mu; \mathbb{C})$:

1. **Operator spectral criteria**:
- `ContinuousLinearMap.approximatePointSpectrum_eq_spectrum_of_isStarNormal`: for every normal bounded operator on a Hilbert space over `ℝ` or `ℂ`, the approximate point spectrum equals the full spectrum (Weyl's criterion).
- `LinearIsometry.spectrum_eq_closedBall_of_not_surjective`: every non-surjective linear isometry on a complex Banach space has spectrum equal to the closed unit disk `Metric.closedBall (0 : ℂ) 1`.
2. **Bounded non-measure-preserving $L^2(\mu)$ Koopman operators**:
- `MeasureTheory.boundedKoopmanL2CLM`: for any map `T : X → X` with `Dynamics.Semigroup.HasBoundedKoopmanPullback μ T C`, precomposition defines a bounded `ℂ`-linear operator on `Lp ℂ 2 μ` with norm at most `C` and spectrum inside `Metric.closedBall (0 : ℂ) C`, agreeing with `MeasureTheory.koopmanL2CLM` when `T` preserves `μ`.
3. **Ergodic Koopman spectrum trichotomy and multiplicative closure**:
- `MeasureTheory.MeasurePreserving.spectrum_koopmanL2CLM_of_not_surjective` (and `MeasureTheory.Ergodic.spectrum_koopmanL2CLM_of_not_surjective`): when `koopmanL2CLM` is not surjective, `spectrum ℂ K = Metric.closedBall (0 : ℂ) 1`.
- `MeasureTheory.Ergodic.spectrum_koopmanL2CLM_of_surjective_of_isAtom`: when `koopmanL2CLM` is surjective and `μ` admits an atom, `spectrum ℂ K = {z : ℂ | z ^ m = 1}` for some `m > 0`.
- `MeasureTheory.Ergodic.spectrum_koopmanL2CLM_of_surjective_of_isAtomless`: when `koopmanL2CLM` is surjective and `μ` is atomless, `spectrum ℂ K = Metric.sphere (0 : ℂ) 1`.
- `MeasureTheory.Ergodic.spectrum_koopmanL2CLM_trichotomy` and `MeasureTheory.Ergodic.mul_mem_spectrum_koopmanL2CLM`: complete trichotomy and multiplicative submonoid closure of `spectrum ℂ (koopmanL2CLM T hT.toMeasurePreserving)`.
4. **Explicit examples for all three spectral regimes**:
- One-sided Bernoulli shift on `ℕ → Bool` (`spectrum = closedBall 0 1`, `0 ∈ σ(K) \ σ_ap(K)`).
- Two-state swap `Bool.not` on `Bool` (`spectrum = {z : ℂ | z ^ 2 = 1}`).
- Irrational circle rotation by `√2` on `AddCircle (1 : ℝ)` (`spectrum = sphere 0 1`, via `AddCircle.isAtomless_haarAddCircle`).

**Main declarations**

- `ContinuousLinearMap.approximatePointSpectrum_eq_spectrum_of_isStarNormal`, `LinearIsometry.spectrum_eq_closedBall_of_not_surjective`.
- `MeasureTheory.boundedKoopmanL2CLM`, `MeasureTheory.coeFn_boundedKoopmanL2CLM`, `MeasureTheory.norm_boundedKoopmanL2CLM_apply_le`, `MeasureTheory.norm_boundedKoopmanL2CLM_le`, `MeasureTheory.spectrum_boundedKoopmanL2CLM_subset_closedBall`, `MeasureTheory.boundedKoopmanL2CLM_eq_koopmanL2CLM`.
- `MeasureTheory.MeasurePreserving.spectrum_koopmanL2CLM_of_not_surjective`, `MeasureTheory.Ergodic.spectrum_koopmanL2CLM_of_not_surjective`, `MeasureTheory.Ergodic.spectrum_koopmanL2CLM_of_surjective_of_isAtom`, `MeasureTheory.Ergodic.spectrum_koopmanL2CLM_of_surjective_of_isAtomless`, `MeasureTheory.Ergodic.spectrum_koopmanL2CLM_trichotomy`, `MeasureTheory.Ergodic.one_mem_spectrum_koopmanL2CLM`, `MeasureTheory.Ergodic.mul_mem_spectrum_koopmanL2CLM`, `MeasureTheory.Ergodic.inv_mem_spectrum_koopmanL2CLM_of_surjective`.
- `AddCircle.isAtomless_haarAddCircle`, `MeasureTheory.bernoulliShift_koopmanL2CLM_not_surjective`, `MeasureTheory.bernoulliShift_koopmanL2CLM_spectrum_eq_closedBall`, `MeasureTheory.bernoulliShift_zero_notMem_approximatePointSpectrum`, `MeasureTheory.boolNot_koopmanL2CLM_spectrum_eq`, `MeasureTheory.irrationalRotation_koopmanL2CLM_spectrum_eq_sphere`.

**Sources**: [Eisner, Farkas, Haase & Nagel 2015](https://doi.org/10.1007/978-3-319-16898-2), *Operator Theoretic Aspects of Ergodic Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Koopman 1931](https://doi.org/10.1073/pnas.17.5.315), *Hamiltonian Systems and Transformation in Hilbert Space*; [Mezić 2005](https://doi.org/10.1007/s11071-005-2824-x), *Spectral Properties of Dynamical Systems, Model Reduction and Decompositions*; [Mezić 2012](https://doi.org/10.1146/annurev-fluid-011212-140652), *Analysis of Fluid Flows via Spectral Properties of the Koopman Operator*


