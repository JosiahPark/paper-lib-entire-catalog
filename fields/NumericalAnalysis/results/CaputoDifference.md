# Caputo Difference

Area `PaperLib.NumericalAnalysis.CaputoDifference` of DeepMind's PaperLib: 6 modules, 179 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `L1Coercivity` | 19 | Kac–Murdock–Szegő Exponential Toeplitz Positivity and L1 Memory Coercivity |
| `L1Interpolant` | 10 | Piecewise-Linear Grid Interpolant and Exact Caputo Evaluation |
| `L1Scheme` | 36 | The Caputo L1 Finite-Difference Scheme and $O(\tau^{2 - \alpha})$ Truncation Error |
| `L1Weights` | 42 | Lin–Xu L1 Caputo Quadrature Weights, Bernstein Representation, and Difference Operator |
| `L2Scheme` | 45 | Modified L2 Finite-Difference Discretization for Caputo Diffusion-Wave Derivatives |
| `NumerovCompact` | 27 | Fourth-Order Numerov Compact Spatial Difference Operators and Tridiagonal Solvability |

### Kac–Murdock–Szegő Exponential Toeplitz Positivity and L1 Memory Coercivity

`PaperLib.NumericalAnalysis.CaputoDifference.L1Coercivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CaputoDifference/L1Coercivity.lean) · 19 public theorems · 1 definitions · 521 lines

Proves positive definiteness of the Kac–Murdock–Szegő exponential Toeplitz matrix and unconditional $\frac{1}{2}$-coercivity (with uniform sharpness) of the causal Lin–Xu L1 Caputo memory pairing on real inner product spaces:

1. Unconditional Kac–Murdock–Szegő Cholesky sum-of-squares identity for the geometric kernel $r^{|k-j|}$ on real inner product spaces, strict positive definiteness of $M_{i,j}(\tau) = \mathrm{e}^{-|i-j|\tau}$ for $\tau > 0$, and boundary failure at $\tau = 0$, $n = 2$.
2. Integral representation of the symmetric L1 Toeplitz quadratic form against the Bernstein measure $\mu_\alpha$, yielding nonnegativity and strict positivity for nontrivial vectors.
3. Exact lower-triangular Toeplitz symmetrization, unconditional $\frac{1}{2}$-coercivity of causal L1 Caputo memory pairings and scaled differences, and uniform sharpness of $\frac{1}{2}$ across $\alpha \in (0, 1)$ at horizon $N = 1$.

**Main declarations**

- `NumericalAnalysis.CaputoL1.expToeplitzMatrix`, `NumericalAnalysis.CaputoL1.sum_pow_natDist_inner_eq`, `NumericalAnalysis.CaputoL1.posDef_expToeplitzMatrix`, `NumericalAnalysis.CaputoL1.not_posDef_expToeplitzMatrix_zero`, `NumericalAnalysis.CaputoL1.sum_caputoL1Weight_natDist_inner_nonneg`, `NumericalAnalysis.CaputoL1.sum_caputoL1Weight_natDist_inner_pos_of_exists_ne_zero`: Kac–Murdock–Szegő sum-of-squares decomposition and symmetric L1 Toeplitz positivity.
- `NumericalAnalysis.CaputoL1.sum_lowerTriangular_caputoL1Weight_inner_eq`, `NumericalAnalysis.CaputoL1.half_sum_norm_sq_le_sum_caputoL1Weight_inner`, `NumericalAnalysis.CaputoL1.half_sum_norm_sub_sq_le_sum_caputoL1Weight_inner`, `NumericalAnalysis.CaputoL1.sum_inner_caputoL1Diff_ge`, `NumericalAnalysis.CaputoL1.not_forall_caputoL1_coercivity_gt_half`: lower-triangular symmetrization, L1 memory coercivity, and uniform sharpness of $\frac{1}{2}$.

**Literature-linked results**

- *theorem, close match* — Cholesky sum-of-squares positivity of expToeplitzMatrix for r in (0, 1), Laplace-Bernstein integral positivity of symmetric L1 Toeplitz forms, and sharp 1/2-coercivity of causal L1 Caputo memory pairings. (19 declarations; Trench 1999; Lin & Xu 2007; Widder 1941)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; Widder 1941, *The Laplace Transform*; [Trench 1999](https://doi.org/10.1016/s0024-3795(99)00080-4), *Asymptotic distribution of the spectra of a class of generalized Kac–Murdock–Szegö matrices*; [Lin & Xu 2007](https://doi.org/10.1016/j.jcp.2007.02.001), *Finite difference/spectral approximations for the time-fractional diffusion equation*


### Piecewise-Linear Grid Interpolant and Exact Caputo Evaluation

`PaperLib.NumericalAnalysis.CaputoDifference.L1Interpolant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CaputoDifference/L1Interpolant.lean) · 10 public theorems · 1 definitions · 358 lines

Develops the continuous piecewise-linear temporal grid interpolant $\Pi_{\Delta t} u$ and proves exactness of the Lin–Xu L1 Caputo finite-difference operator $({}^C D_{0^+}^\alpha \Pi_{\Delta t} u)((k + 1)\Delta t) = \delta_t^\alpha u^{k+1}$ on real Banach spaces for $\alpha \in (0, 1)$ and $\Delta t > 0$:

1. Piecewise-linear grid interpolant `NumericalAnalysis.CaputoL1.caputoL1Interp`, node interpolation, affine subinterval agreement, and Fréchet derivative on open grid cells.
2. Global continuity on $\mathbb{R}$ for all $\Delta t \in \mathbb{R}$.
3. Exact evaluation of the left-sided Caputo fractional derivative of $\Pi_{\Delta t} u$ at grid nodes $(k + 1)\Delta t$ on any real Banach space.

**Main declarations**

- `NumericalAnalysis.CaputoL1.caputoL1Interp`, `NumericalAnalysis.CaputoL1.caputoL1Interp_def`: continuous piecewise-linear grid interpolant $\Pi_{\Delta t} u : \mathbb{R} \to E$.
- `NumericalAnalysis.CaputoL1.caputoL1Interp_natCast_mul`, `NumericalAnalysis.CaputoL1.caputoL1Interp_eq_on_Icc`, `NumericalAnalysis.CaputoL1.hasDerivAt_caputoL1Interp`, `NumericalAnalysis.CaputoL1.deriv_caputoL1Interp_of_mem_Ioo`, `NumericalAnalysis.CaputoL1.continuous_caputoL1Interp`: node interpolation, subinterval affine formula, interior slope, and global continuity.
- `NumericalAnalysis.CaputoL1.caputoDeriv_caputoL1Interp_eq_caputoL1Diff`: exact Caputo evaluation $({}^C D_{0^+}^\alpha \Pi_{\Delta t} u)((k + 1)\Delta t) = \delta_t^\alpha u^{k+1}$ on real Banach spaces.

**Literature-linked results**

- *theorem, exact match* — Global continuity, cellwise affine linearity and differentiability on open grid cells, and exact identity ({}^C D_{0+}^alpha Pi_{Delta t} u)((k+1) Delta t) = delta_t^alpha u^{k+1}. (10 declarations; Lin & Xu 2007; Gao & Sun 2010)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Lin & Xu 2007](https://doi.org/10.1016/j.jcp.2007.02.001), *Finite difference/spectral approximations for the time-fractional diffusion equation*; [Gao & Sun 2010](https://doi.org/10.1016/j.jcp.2010.10.007), *A compact finite difference scheme for the fractional sub-diffusion equations*


### The Caputo L1 Finite-Difference Scheme and $O(\tau^{2 - \alpha})$ Truncation Error

`PaperLib.NumericalAnalysis.CaputoDifference.L1Scheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CaputoDifference/L1Scheme.lean) · 36 public theorems · 4 definitions · 820 lines

Develops the piecewise-linear L1 quadrature discretization of the left-sided Caputo fractional derivative $({}^C D_{0^+}^\alpha v)(t_n)$ of order $\alpha \in (0, 1)$ on a uniform temporal grid $t_k = k \tau$ ($\tau > 0$):

- Normalized L1 quadrature weights $a_k^{(\alpha)}$ avoiding the $0^{1 - \alpha}$ degeneracy at $\alpha = 1$, together with strict positivity, strict monotonicity $a_{k + 1}^{(\alpha)} < a_k^{(\alpha)}$, telescoping partial sums, telescoping consecutive-difference sums, and first-order boundary collapse at $\alpha = 1$.
- The discrete L1 Caputo difference operator $D_\tau^\alpha V^n$ in discrete maximum-principle form, its summation-by-parts equivalence with weighted backward differences, linearity, constant annihilation, exact recovery of the backward Euler quotient $(V^n - V^{n - 1}) / \tau$ at $\alpha = 1$, and exactness on affine functions $t \mapsto c + m t$.
- The explicit Sun–Wu truncation error constant $C_\alpha = \frac{1}{\Gamma(2 - \alpha)} + \frac{1}{8\,\Gamma(1 - \alpha)}$, the uniform $O(\tau^{2 - \alpha})$ truncation residual bound on $C^2([0, t_n])$ via Peano-kernel integration by parts, and exact $O(\tau^{2 - \alpha})$ residual evaluation on $t \mapsto t^2$ witnessing exponent sharpness.

**Main declarations**

- `NumericalAnalysis.caputoL1Weight`, `NumericalAnalysis.caputoL1Weight_eq_sub`, `NumericalAnalysis.caputoL1Weight_pos`, `NumericalAnalysis.caputoL1Weight_strictAnti`, `NumericalAnalysis.sum_caputoL1Weight`, `NumericalAnalysis.sum_caputoL1Weight_sub`, `NumericalAnalysis.caputoL1Weight_one_zero`, `NumericalAnalysis.caputoL1Weight_one_succ`: normalized L1 weights and their order, telescoping, and $\alpha = 1$ limit properties.
- `NumericalAnalysis.caputoL1Diff`, `NumericalAnalysis.caputoL1Diff_eq_sum_sub`, `NumericalAnalysis.caputoL1Diff_eq_sum_range`, `NumericalAnalysis.caputoL1Diff_one`, `NumericalAnalysis.caputoL1Diff_linear`: L1 backward difference operator, summation by parts, backward-Euler boundary limit, and affine exactness.
- `NumericalAnalysis.caputoL1ErrorConst`, `NumericalAnalysis.caputoL1Residual`, `NumericalAnalysis.abs_caputoL1Residual_le_of_iteratedDerivWithin_bound`, `NumericalAnalysis.abs_caputoL1Residual_le_sSup`, `NumericalAnalysis.abs_caputoL1Residual_le`, `NumericalAnalysis.exists_caputoL1ErrorConst`, `NumericalAnalysis.caputoL1Residual_sq_one`, `NumericalAnalysis.caputoL1Residual_sq_pos`: explicit Sun–Wu $O(\tau^{2 - \alpha})$ truncation error bound and quadratic sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Strict positivity, strict monotonicity, and telescoping sums of L1 weights, discrete maximum-principle sign structure, and non-asymptotic O(tau^{2 - alpha}) C^2 truncation error bound. (36 declarations; Lin & Xu 2007; Gao & Sun 2010; Cui 2009)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Lin & Xu 2007](https://doi.org/10.1016/j.jcp.2007.02.001), *Finite difference/spectral approximations for the time-fractional diffusion equation*; [Gao & Sun 2010](https://doi.org/10.1016/j.jcp.2010.10.007), *A compact finite difference scheme for the fractional sub-diffusion equations*; [Cui 2009](https://doi.org/10.1016/j.jcp.2009.07.021), *Compact finite difference method for the fractional diffusion equation*


### Lin–Xu L1 Caputo Quadrature Weights, Bernstein Representation, and Difference Operator

`PaperLib.NumericalAnalysis.CaputoDifference.L1Weights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CaputoDifference/L1Weights.lean) · 42 public theorems · 4 definitions · 579 lines

Develops the unnormalized Lin–Xu L1 Caputo quadrature weights, complete monotonicity and Hausdorff–Bernstein–Widder Laplace probability representation, vector-valued discrete L1 Caputo difference operator, and algebraic bridge lemmas connecting to `PaperLib.NumericalAnalysis.CaputoDifference.L1Scheme`:

1. L1 Caputo quadrature weights $b_k^{(\alpha)} = (k + 1)^{1 - \alpha} - k^{1 - \alpha}$, scaling factor $\alpha_0(\alpha, \Delta t) = \Gamma(2 - \alpha)(\Delta t)^\alpha$, and continuous profile $b_\alpha(x) = (x + 1)^{1 - \alpha} - x^{1 - \alpha}$.
2. Normalization, positivity, endpoint degeneration at $\alpha = 1$, telescoping partial sums, singular-power integral representation, strict monotonicity, decay rate $b_k^{(\alpha)} \le (1 - \alpha)k^{-\alpha}$, and bridge to `NumericalAnalysis.caputoL1Weight`.
3. Complete monotonicity of shifted negative powers and of $b_\alpha$ on $(0, \infty)$ with continuity on $[0, \infty)$, together with the Hausdorff–Bernstein–Widder Laplace probability measure representation of $b_k^{(\alpha)}$ and strictly positive open-half-line mass.
4. Discrete L1 Caputo difference operator $\delta_t^\alpha u^{k+1}$ on real vector spaces, linearity, commutation with linear and continuous linear maps, summation-by-parts convex history decomposition, and scalar bridge to `NumericalAnalysis.caputoL1Diff`.

**Main declarations**

- `NumericalAnalysis.CaputoL1.caputoL1Weight`, `NumericalAnalysis.CaputoL1.caputoL1Scale`, `NumericalAnalysis.CaputoL1.caputoL1Profile`, `NumericalAnalysis.CaputoL1.caputoL1Diff`: unnormalized L1 Caputo weights, scaling factor, continuous profile, and vector-valued discrete difference operator.
- `NumericalAnalysis.CaputoL1.caputoL1Weight_div_gamma_eq_l1Scheme`, `NumericalAnalysis.CaputoL1.caputoL1Diff_eq_l1Scheme`: bridges to `PaperLib.NumericalAnalysis.CaputoDifference.L1Scheme`.
- `NumericalAnalysis.CaputoL1.isContinuousCompletelyMonotoneOnIoi_caputoL1Profile`, `NumericalAnalysis.CaputoL1.caputoL1Weight_eq_integral_bernsteinMeasure`, `NumericalAnalysis.CaputoL1.bernsteinMeasure_caputoL1Profile_Ioi_pos`: complete monotonicity and Hausdorff–Bernstein–Widder Laplace representation.
- `NumericalAnalysis.CaputoL1.caputoL1Diff_eq_history`, `LinearMap.map_caputoL1Diff`, `ContinuousLinearMap.map_caputoL1Diff`: operator commutation and history decomposition.

**Literature-linked results**

- *theorem, close match* — Strict positivity, convexity/complete-monotonicity differences, Gamma-integral Laplace probability representation of caputoL1Weight, and summation-by-parts / discrete coercivity bridges. (42 declarations; Lin & Xu 2007; Widder 1941)

**Sources**: Widder 1941, *The Laplace Transform*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Lin & Xu 2007](https://doi.org/10.1016/j.jcp.2007.02.001), *Finite difference/spectral approximations for the time-fractional diffusion equation*


### Modified L2 Finite-Difference Discretization for Caputo Diffusion-Wave Derivatives

`PaperLib.NumericalAnalysis.CaputoDifference.L2Scheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CaputoDifference/L2Scheme.lean) · 45 public theorems · 6 definitions · 863 lines

Develops the modified $L_2$ finite-difference scheme for left-sided Caputo fractional derivatives ${}^C D_{0^+}^{2, \beta} v$ in the diffusion-wave regime $\beta \in (1, 2)$ on a uniform grid $t_k = k \tau$: guarded weights $b_k^{(\beta)}$, the modified $L_2$ operator $\Delta_t^\beta v^n$ and initial-velocity approximation, and the sharp $O(\tau)$ truncation error bound under $C^2[0, t_n] \cap C^3(0, t_n]$ with $|v'''| \in L^1(0, t_n)$, quadratic exactness, and cubic non-vanishing witness.

**Main declarations**

- `NumericalAnalysis.caputoL2Weight`, `caputoL2Weight_pos`, `caputoL2Weight_strictAnti`, `sum_caputoL2Weight`, `integral_sub_rpow_eq_caputoL2Weight`, `caputoL2Weight_eq_caputoL1Weight`: modified $L_2$ weights and $L_1$ order-shift duality.
- `NumericalAnalysis.secondCentralDiff`, `initialSecondDiff`, `caputoL2Diff`, `caputoL2Approx`, `caputoL2Approx_eq_sum_secondCentralDiff`, `caputoL2Diff_two_of_two_le`, `caputoL2Diff_two_one`: modified $L_2$ operator, second-difference decomposition, and $\beta = 2$ recovery.
- `NumericalAnalysis.caputoL2Residual`, `abs_caputoL2Residual_le`, `abs_caputoL2Residual_le_of_Ioo`, `caputoL2Residual_quadratic_eq_zero`, `caputoL2Residual_cube_ne_zero`: truncation error theory.

**Literature-linked results**

- *theorem, exact match* — Positivity, strict antotonicity, and telescoping identities for caputoL2Weight, exact quadratic reproduction, and non-asymptotic O(tau^{3 - beta}) C^3 truncation error bounds. (45 declarations; Sun & Wu 2005; LeVeque 2007)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Sun & Wu 2005](https://doi.org/10.1016/j.apnum.2005.03.003), *A fully discrete difference scheme for a diffusion-wave system*


### Fourth-Order Numerov Compact Spatial Difference Operators and Tridiagonal Solvability

`PaperLib.NumericalAnalysis.CaputoDifference.NumerovCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/CaputoDifference/NumerovCompact.lean) · 27 public theorems · 4 definitions · 745 lines

Develops the fourth-order Numerov (Padé) spatial averaging and compact finite-difference operators on uniform one-dimensional grids $\{0, 1, \dots, M\}$, establishing the exact sixth-derivative Peano kernel identity, sharp fourth-order $\frac{M_6}{240} h^4$ spatial truncation error bounds, polynomial exactness up to degree $5$ with sixth-degree sharpness, discrete energy coercivity $\langle \mu \mathcal{A}_x v - \delta_x^2 v, v \rangle \ge \frac{2}{3} \mu \|v\|_2^2$, and unique solvability (`∃!`) of implicit Numerov–Helmholtz Dirichlet tridiagonal boundary value problems.

**Main declarations**

- `NumericalAnalysis.spatialSecondDiff`, `NumericalAnalysis.numerovAvg`, `NumericalAnalysis.numerovKernel`, `NumericalAnalysis.numerovSpatialResidual`: centered second-order spatial difference $\delta_x^2$, Numerov three-point spatial averaging operator $\mathcal{A}_x$, fifth-degree Numerov Peano kernel $\theta(s) = (1 - s)^3(5 - 3(1 - s)^2)$, and spatial compact truncation residual $R_x^3[w(x_i)] = (\mathcal{A}_x w'')_i - \delta_x^2 w_i$.
- `NumericalAnalysis.numerovAvg_eq_add_spatialSecondDiff`, `NumericalAnalysis.abs_numerovAvg_le`, `NumericalAnalysis.numerovKernel_nonneg`, `NumericalAnalysis.integral_numerovKernel`: operator identity $\mathcal{A}_x = I + \frac{h^2}{12}\delta_x^2$, $L^\infty$ contractivity, kernel nonnegativity, and $\int_0^1 \theta(s)\,\mathrm{d}s = \frac{3}{4}$.
- `NumericalAnalysis.numerovSpatialResidual_eq_peano_integral`, `NumericalAnalysis.abs_numerovSpatialResidual_le`, `NumericalAnalysis.numerovSpatialResidual_pow_six`: exact sixth-derivative Peano integral representation, fourth-order error bound $|R_x^3[w(x_i)]| \le \frac{M_6}{240} h^4$, and sharp $x^6$ witness $R_x^3[x^6|_{x_i}] = 3 h^4$.
- `NumericalAnalysis.numerovHelmholtz_coercive`, `NumericalAnalysis.existsUnique_numerovHelmholtz_dirichlet`: discrete energy coercivity on homogeneous Dirichlet profiles and unique solvability of inhomogeneous Dirichlet Numerov–Helmholtz tridiagonal systems for all $\mu > 0$ and $h > 0$.

**Literature-linked results**

- *theorem, exact match* — Exact sixth-derivative Peano integral representation, sharp (M_6 / 240) h^4 truncation bound, exactness on degree-5 polynomials, and symmetric positive-definite tridiagonal solvability. (27 declarations; Gao & Sun 2010; Cui 2009; Lele 1992)

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Gao & Sun 2010](https://doi.org/10.1016/j.jcp.2010.10.007), *A compact finite difference scheme for the fractional sub-diffusion equations*; [Cui 2009](https://doi.org/10.1016/j.jcp.2009.07.021), *Compact finite difference method for the fractional diffusion equation*; [Lele 1992](https://doi.org/10.1016/0021-9991(92)90324-r), *Compact finite difference schemes with spectral-like resolution*


