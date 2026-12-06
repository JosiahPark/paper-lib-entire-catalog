# Quadrature — SimplexDirichlet – TwoPointHermite

Area `PaperLib.NumericalAnalysis.Quadrature` of DeepMind's PaperLib: 99 modules, 4,456 public theorems, 694 definitions. This file is part 2 of 2 (21 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SimplexDirichlet` | 29 | Standard Simplices, Dirichlet Monomial Integrals, and Affine Simplex Transfers |
| `SimplexPrism` | 92 | Stroud Conical-Product Quadrature on Simplices and Triangular Prisms |
| `SimplexSymmetricRule` | 54 | Symmetric and Conical-Product Simplex Quadrature Rules |
| `Simpson` | 57 | Simpson Quadrature, Peano Derivative Kernel, and Classical Error Bounds |
| `SimpsonBounds` | 20 | Chord-Dominated Simpson Quadrature Error Bounds |
| `SincQuadrature` | 65 | Sinc Quadrature on Horizontal Analytic Strips and the Balakrishnan Resolvent Kernel |
| `SphericalDesign/SobolevKernelFormula` | 14 | Reproducing-Kernel Series for Spherical Sobolev Worst-Case Error and Jittered RMSE |
| `SphericalDesign/ZonalHarmonicBounds` | 6 | Zonal Harmonic Oscillation Bounds and Flat-Top Zonal Kernels |
| `SplineQuasiInterp` | 60 | Symmetrized Banded Spline Quasi-Interpolation and Superconvergent Quadrature |
| `SteffensenKernel` | 21 | Nodal Error Polynomials and Steffensen Error Kernel for Even-Order Newton–Cotes Rules |
| `Stochastic/Basic` | 28 | Vanilla and Stratified Monte Carlo Integral Estimators |
| `Stochastic/SiegelP3` | 44 | Order-3 Siegel–O'Brien Unbiased Quadrature Rule (`P_3`) |
| `StochasticMesh` | 120 | Stochastic Quadrature Rules on Master Elements and Quasi-Uniform Affine Meshes |
| `SymmetricGaussianCubature` | 30 | Symmetric Multivariate Gaussian Cubature Rules and Polynomial Stein Identities |
| `TaylorMidpoint` | 47 | Taylor-Expanded Composite Midpoint Quadrature |
| `TensorBox/Basic` | 63 | Closed Axis-Aligned Boxes, Tensor-Product Quadrature, and Polynomial Exactness |
| `TensorBox/Error` | 10 | Anisotropic Tensor-Product Box Quadrature Error Bounds |
| `TensorGaussLegendre` | 104 | Tensor-Product Gauss–Legendre Quadrature, Nodal Bases, and Box Partitions |
| `TriangleSymmetry` | 67 | Symmetric Triangle Quadrature Rules and Classical Hammer--Stroud Formulas |
| `TrigEulerMaclaurin` | 51 | Trigonometric Euler–Maclaurin Expansions and Cardinal Sine Quadrature |
| `TwoPointHermite` | 32 | Generalized Rolle Multiplicity Reduction and Two-Point Hermite Interpolation |

### Standard Simplices, Dirichlet Monomial Integrals, and Affine Simplex Transfers

`PaperLib.NumericalAnalysis.Quadrature.SimplexDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SimplexDirichlet.lean) · 29 public theorems · 4 definitions · 655 lines

Dimension-general Lebesgue measure and integration theory on the standard $n$-simplex $\Delta^n = \{x \in \mathbb{R}^n : x_i \ge 0,\; \sum_{i=0}^{n-1} x_i \le 1\}$ and arbitrary non-degenerate affine $n$-simplices in $\mathbb{R}^n$.

**Main declarations**

- `Quadrature.stdSimplexSet`: the standard $n$-simplex in `Fin n → ℝ`, with `stdSimplexSet_def`, `mem_stdSimplexSet_iff`, `zero_mem_stdSimplexSet`, `nonempty_stdSimplexSet`, `convex_stdSimplexSet`, `isClosed_stdSimplexSet`, `isCompact_stdSimplexSet`, and `measurableSet_stdSimplexSet`.
- `Quadrature.barycentricLift`: the affine barycentric coordinate map $x \mapsto (1 - \sum_i x_i, x_0, \dots, x_{n-1}) \in \mathbb{R}^{n+1}$, with `barycentricLift_def`, `barycentricLift_zero`, `barycentricLift_succ`, `sum_barycentricLift`, and `mem_stdSimplexSet_iff_nonneg_barycentricLift`.
- `Quadrature.intervalIntegral_pow_mul_one_sub_pow`: the Euler beta integral $\int_0^1 t^a (1 - t)^b\,dt = \frac{a!\,b!}{(a + b + 1)!}$.
- `Quadrature.setIntegral_stdSimplexSet_barycentric_prod`: Dirichlet's simplex monomial integral $\int_{\Delta^n} \prod_{j=0}^n \lambda_j(x)^{\alpha_j}\,dx = \frac{\prod_{j=0}^n \alpha_j!}{(\sum_{j=0}^n \alpha_j + n)!}$, together with `Quadrature.volume_real_stdSimplexSet` and `Quadrature.volume_stdSimplexSet`.
- `Quadrature.simplexEdgeLinearMap`, `Quadrature.affineSimplexMap`: affine simplex parameterization from $(n + 1)$ vertices in `Fin n → ℝ`, with `affineSimplexMap_image_eq_convexHull` and `setIntegral_image_affineSimplexMap`.
- `Quadrature.volume_real_stdSimplexSet_one`, `Quadrature.volume_real_stdSimplexSet_two`, `Quadrature.volume_real_stdSimplexSet_three`, and `Quadrature.setIntegral_stdSimplexSet_two_barycentric_mul_witness`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Beta-function integral, Dirichlet's exact barycentric monomial integral ∫_{Δ^n} ∏ λ_j^{α_j} = (∏ α_j!)/(n + ∑ α_j)!, simplex volume 1/n!, and affine Jacobian change of variables. (4 declarations; Hammer & Stroud 1956; Grundmann & Möller 1978; Brenner & Scott 2007)

**Sources**: [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Hammer & Stroud 1956](https://doi.org/10.1090/s0025-5718-1956-0086390-2), *Numerical integration over simplexes*; [Grundmann & Möller 1978](https://doi.org/10.1137/0715019), *Invariant Integration Formulas for the n -Simplex by Combinatorial Methods*


### Stroud Conical-Product Quadrature on Simplices and Triangular Prisms

`PaperLib.NumericalAnalysis.Quadrature.SimplexPrism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SimplexPrism.lean) · 92 public theorems · 14 definitions · 1,033 lines

Constructs and verifies Stroud conical-product Gaussian quadrature rules on the unit reference triangle, unit reference tetrahedron, and unit reference triangular prism on top of `PaperLib.Analysis.OrthogonalPolynomials.JacobiQuadrature`.

**Main declarations**

- Unit-interval Jacobi quadrature with weight `(1 - s) ^ k`: `Quadrature.unitJacobiNode`, `Quadrature.unitJacobiWeight`, `Quadrature.strictMono_unitJacobiNode`, `Quadrature.unitJacobiNode_mem_Ioo`, `Quadrature.unitJacobiWeight_pos`, `Quadrature.integral_one_sub_pow_mul_eq_sum_unitJacobi`, `Quadrature.sum_unitJacobiWeight`, `Quadrature.unitJacobiNode_one`, `Quadrature.unitJacobiWeight_one`.
- Reference triangle: `Quadrature.triangleStroudNode`, `Quadrature.triangleStroudWeight`, `Quadrature.triangleStroudQuad`, `Quadrature.triangleIntegral`, `Quadrature.triangleStroudNode_mem_interior`, `Quadrature.triangleStroudWeight_pos`, `Quadrature.sum_triangleStroudWeight`, `Quadrature.card_triangleStroudIndex`, `Quadrature.card_image_triangleStroudNode`, `Quadrature.triangleIntegral_mvPolynomial_eq_stroudQuad`.
- Reference tetrahedron: `Quadrature.tetraStroudNode`, `Quadrature.tetraStroudWeight`, `Quadrature.tetraStroudQuad`, `Quadrature.tetraIntegral`, `Quadrature.tetraStroudNode_mem_interior`, `Quadrature.tetraStroudWeight_pos`, `Quadrature.sum_tetraStroudWeight`, `Quadrature.card_tetraStroudIndex`, `Quadrature.card_image_tetraStroudNode`, `Quadrature.card_tetraStroudIndex_max`, `Quadrature.card_image_tetraStroudNode_max`, `Quadrature.tetraIntegral_mvPolynomial_eq_stroudQuad`, `Quadrature.tetraIntegral_mvPolynomial_eq_stroudQuad_max`.
- Reference triangular prism: `Quadrature.prismStroudNode`, `Quadrature.prismStroudWeight`, `Quadrature.prismStroudQuad`, `Quadrature.prismIntegral`, `Quadrature.prismStroudNode_mem_interior`, `Quadrature.prismStroudWeight_pos`, `Quadrature.sum_prismStroudWeight`, `Quadrature.card_prismStroudIndex`, `Quadrature.card_image_prismStroudNode`, `Quadrature.prismIntegral_mvPolynomial_eq_stroudQuad`, `Quadrature.prismIntegral_mvPolynomial_eq_stroudQuad_of_totalDegree_lt`, `Quadrature.prismIntegral_mvPolynomial_eq_stroudQuad_max`, `Quadrature.prismIntegral_mvPolynomial_eq_stroudQuad_max_aniso`, `Quadrature.prismIntegral_mvPolynomial_eq_stroudQuad_max_plus_two`.
- Low-order non-vacuity witnesses (`m = 1` and `m = 2`): `Quadrature.triangleStroudNode_one_eq`, `Quadrature.tetraStroudNode_one_eq`, `Quadrature.prismStroudNode_one_eq`, `Quadrature.triangleStroudQuad_one_linear`, `Quadrature.triangleIntegral_linear`, `Quadrature.triangleStroudQuad_two_mul`, `Quadrature.tetraStroudQuad_two_mul`, `Quadrature.prismStroudQuad_two_aniso`.

**Literature-linked results**

- *theorem, exact match* — Strict interiority, strict positivity of weights, and exact multivariate polynomial integration on triangles, tetrahedra, and triangular prisms. (5 declarations; Hammer & Stroud 1956; Hammer, Marlowe & Stroud 1956; Duffy 1982)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Hammer & Stroud 1956](https://doi.org/10.1090/s0025-5718-1956-0086390-2), *Numerical integration over simplexes*; [Hammer, Marlowe & Stroud 1956](https://doi.org/10.1090/s0025-5718-1956-0086389-6), *Numerical integration over simplexes and cones*; [Duffy 1982](https://doi.org/10.1137/0719090), *Quadrature Over a Pyramid or Cube of Integrands with a Singularity at a Vertex*


### Symmetric and Conical-Product Simplex Quadrature Rules

`PaperLib.NumericalAnalysis.Quadrature.SimplexSymmetricRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SimplexSymmetricRule.lean) · 54 public theorems · 27 definitions · 1,314 lines

Constructs and verifies symmetric quadrature rules on the unit reference triangle and unit reference tetrahedron alongside anisotropic conical-product Gauss–Jacobi quadrature on the reference triangle:

- **Hammer–Marlowe–Stroud / Dunavant 6-point degree-4 rule on the reference triangle** (`Fin 2 × Fin 3`): two 3-point cyclic orbits with strictly interior nodes, strictly positive weights summing to `1 / 2`, and exact integration of all bivariate polynomials of total degree `≤ 4`.
- **Anisotropic conical-product Gauss–Jacobi quadrature on the reference triangle** (`Fin m₁ × Fin m₂`): unequal-order Duffy product of `m₁`-point `(1 - u) ^ 1` and `m₂`-point unit-interval Jacobi rules, with strictly interior nodes, node injectivity, strictly positive weights summing to `1 / 2`, and exactness whenever `P.totalDegree < 2 * m₁` and every monomial degree in `x 1` is `< 2 * m₂`.
- **Keast (1986) 11-point degree-4 rule on the reference tetrahedron** (`Fin 11`): centroid, 4-orbit, and 6-orbit symmetric nodes strictly inside the open unit tetrahedron, weights summing to `1 / 6`, and exact integration of all trivariate polynomials of total degree `≤ 4`.
- **Positive-weight 11-point degree-3 rule on the reference tetrahedron** (`Fin 11`): rational 3-orbit rule with strictly interior nodes, strictly positive weights summing to `1 / 6`, and exact integration of all trivariate polynomials of total degree `≤ 3`.

**Main declarations**

- Triangle 6-point degree-4 rule: `Quadrature.triangleSixPointNode`, `Quadrature.triangleSixPointNode_def`, `Quadrature.triangleSixPointNode_zero`, `Quadrature.triangleSixPointNode_one`, `Quadrature.triangleSixPointWeight`, `Quadrature.triangleSixPointWeight_def`, `Quadrature.triangleSixPointQuad`, `Quadrature.triangleSixPointQuad_def`, `Quadrature.triangleSixPointNode_mem_interior`, `Quadrature.triangleSixPointWeight_pos`, `Quadrature.sum_triangleSixPointWeight`, `Quadrature.triangleSixPointQuad_zero`, `Quadrature.triangleSixPointQuad_add`, `Quadrature.triangleSixPointQuad_smul`, `Quadrature.triangleSixPointQuad_const`, `Quadrature.triangleSixPointQuad_nonneg`, `Quadrature.triangleIntegral_mvPolynomial_eq_sixPointQuad`.
- Triangle anisotropic conical-product rule: `Quadrature.triangleConicalNode`, `Quadrature.triangleConicalNode_def`, `Quadrature.triangleConicalNode_zero`, `Quadrature.triangleConicalNode_one`, `Quadrature.triangleConicalWeight`, `Quadrature.triangleConicalWeight_def`, `Quadrature.triangleConicalQuad`, `Quadrature.triangleConicalQuad_def`, `Quadrature.triangleConicalNode_mem_interior`, `Quadrature.triangleConicalNode_injective`, `Quadrature.triangleConicalWeight_pos`, `Quadrature.sum_triangleConicalWeight`, `Quadrature.card_triangleConicalIndex`, `Quadrature.card_image_triangleConicalNode`, `Quadrature.triangleConicalQuad_zero`, `Quadrature.triangleConicalQuad_add`, `Quadrature.triangleConicalQuad_smul`, `Quadrature.triangleConicalQuad_const`, `Quadrature.triangleConicalQuad_nonneg`, `Quadrature.triangleIntegral_monomial_eq_conicalQuad`, `Quadrature.triangleIntegral_mvPolynomial_eq_conicalQuad`.
- Tetrahedron Keast 11-point degree-4 rule: `Quadrature.tetraKeastElevenNode`, `Quadrature.tetraKeastElevenNode_def`, `Quadrature.tetraKeastElevenWeight`, `Quadrature.tetraKeastElevenWeight_def`, `Quadrature.tetraKeastElevenQuad`, `Quadrature.tetraKeastElevenQuad_def`, `Quadrature.tetraKeastElevenNode_mem_interior`, `Quadrature.sum_tetraKeastElevenWeight`, `Quadrature.tetraKeastElevenQuad_zero`, `Quadrature.tetraKeastElevenQuad_add`, `Quadrature.tetraKeastElevenQuad_smul`, `Quadrature.tetraKeastElevenQuad_const`, `Quadrature.tetraIntegral_mvPolynomial_eq_keastElevenQuad`.
- Tetrahedron positive-weight 11-point degree-3 rule: `Quadrature.tetraElevenPosNode`, `Quadrature.tetraElevenPosNode_def`, `Quadrature.tetraElevenPosWeight`, `Quadrature.tetraElevenPosWeight_def`, `Quadrature.tetraElevenPosQuad`, `Quadrature.tetraElevenPosQuad_def`, `Quadrature.tetraElevenPosNode_mem_interior`, `Quadrature.tetraElevenPosWeight_pos`, `Quadrature.sum_tetraElevenPosWeight`, `Quadrature.tetraElevenPosQuad_zero`, `Quadrature.tetraElevenPosQuad_add`, `Quadrature.tetraElevenPosQuad_smul`, `Quadrature.tetraElevenPosQuad_const`, `Quadrature.tetraElevenPosQuad_nonneg`, `Quadrature.tetraIntegral_mvPolynomial_eq_elevenPosQuad`.

**Literature-linked results**

- *theorem, exact match* — Weight normalization/positivity and exact degree-4 polynomial integration on the reference triangle and tetrahedron. (6 declarations; Hammer, Marlowe & Stroud 1956; Dunavant 1985; Keast 1986; Yu 1984)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Hammer, Marlowe & Stroud 1956](https://doi.org/10.1090/s0025-5718-1956-0086389-6), *Numerical integration over simplexes and cones*; [Dunavant 1985](https://doi.org/10.1002/nme.1620210612), *High degree efficient symmetrical Gaussian quadrature rules for the triangle*; [Keast 1986](https://doi.org/10.1016/0045-7825(86)90059-9), *Moderate-degree tetrahedral quadrature formulas*; [Yu 1984](https://doi.org/10.1016/0045-7825(84)90072-0), *Symmetric gaussian quadrature formulae for tetrahedronal regions*


### Simpson Quadrature, Peano Derivative Kernel, and Classical Error Bounds

`PaperLib.NumericalAnalysis.Quadrature.Simpson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/Simpson.lean) · 57 public theorems · 3 definitions · 821 lines

Reusable Layer 3 numerical integration infrastructure for Simpson's rule on $[a, b]$: core definitions (`simpsonAvg`, `simpsonError`, `simpsonDerivKernel`) and algebraic APIs; degree-$3$ exactness and exact quartic error $(b - a)^4 / 120$; first-order Peano kernel identities under closed/open-interval `HasDerivAt`, directed-step $a + h$, and `AbsolutelyContinuousOnInterval`; the classical fourth-derivative Lagrange remainder and sharp $1/2880$ bound; and closed-form $L^1$, linear-weighted $L^1$, and $L^p$ ($p > -1$) kernel moments.

**Main declarations**

- Core & exactness: `simpsonAvg`, `simpsonError`, `simpsonDerivKernel`, `simpsonError_cubic_poly`, `mul_simpsonAvg_cubic_poly`, `simpsonError_pow_four`, `mul_simpsonAvg_sub_integral_pow_four`.
- Peano identities: `simpsonError_eq_integral_simpsonDerivKernel_of_hasDerivAt`, `simpsonError_eq_split_integral_of_hasDerivAt`, `simpsonError_eq_integral_simpsonDerivKernel_of_hasDerivAt_Ioo`, `simpsonError_eq_split_integral_of_hasDerivAt_Ioo`, `simpsonError_add_eq_integral_simpsonDerivKernel_of_hasDerivAt`, `simpsonError_add_eq_integral_simpsonDerivKernel_of_hasDerivAt_Ioo`, `simpsonError_eq_integral_simpsonDerivKernel_of_ac`, `simpsonError_eq_split_integral_of_ac`, `simpsonError_add_eq_integral_simpsonDerivKernel_of_ac`.
- Fourth-derivative bound: `exists_simpsonError_eq_iteratedDeriv_four`, `abs_simpsonError_le_of_iteratedDeriv_four`, `abs_mul_simpsonAvg_sub_integral_le_of_iteratedDeriv_four`, `abs_simpsonError_le_sSup_iteratedDeriv_four`, `abs_simpsonError_pow_four_eq_bound`.
- Kernel moments: `integral_abs_simpsonDerivKernel`, `integral_abs_sub_one_sixth_zero_half`, `integral_abs_sub_five_sixths_half_one`, `integral_mul_abs_sub_one_sixth_zero_half`, `integral_one_sub_mul_abs_sub_one_sixth_zero_half`, `integral_mul_abs_sub_five_sixths_half_one`, `integral_one_sub_mul_abs_sub_five_sixths_half_one`, `integral_rpow_abs_sub_one_sixth_zero_half`, `integral_rpow_abs_sub_five_sixths_half_one`, `integral_rpow_abs_simpsonDerivKernel`.

**Literature-linked results**

- *theorem, exact match* — Cubic exactness, first-order Peano integral identity for differentiable and AC functions, classical fourth-derivative Lagrange remainder, and sharp (b - a)⁵ ‖f⁽⁴⁾‖_∞ / 2880 bound. (8 declarations; Davis & Rabinowitz 1984; Süli & Mayers 2003; Dragomir, Agarwal & Cerone 2000)

**Sources**: [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Braß & Petras 2011](https://doi.org/10.1090/surv/178), *Quadrature Theory*; [Dragomir, Agarwal & Cerone 2000](https://doi.org/10.1155/s102558340000031x), *On Simpson's inequality and applications*


### Chord-Dominated Simpson Quadrature Error Bounds

`PaperLib.NumericalAnalysis.Quadrature.SimpsonBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SimpsonBounds.lean) · 20 public theorems · 0 definitions · 587 lines

Reusable Layer 3 error bounds for Simpson's rule under linear chord domination of $|f'|$ or $|f'|^q$ on $[a, a + h]$ ($h > 0$) and $[a, b]$ ($a < b$):

- Automatic a.e. strong measurability and interval integrability of $f'$ on $[a, a + h]$ and of $t \mapsto |f'(a + t h)|^q$ on $[0, 1]$ derived directly from interior differentiability and chord domination, eliminating redundant `IntervalIntegrable f'` hypotheses.
- Four families of Simpson error bounds for both directed steps $[a, a + h]$ ($h > 0$) and standard intervals $[a, b]$ ($a < b$):
1. First-order $L^1$ chord bound with constant $5/72$.
2. Split-Hölder chord bound for conjugate exponents $p, q$.
3. Global-Hölder chord bound for conjugate exponents $p, q$, with exact algebraic equivalence between the split-summed and reduced kernel moment constants.
4. Weighted $L^1$–$L^q$ power-mean chord bound for all $q \ge 1$ with rational moment weights $61/1296$ and $29/1296$.
- Non-vacuity and sharpness witnesses on affine functions $x \mapsto c x + d$ and the quartic function $x \mapsto x^4$ on $[0, 1]$.

**Main declarations**

- Automatic regularity: `aestronglyMeasurable_of_hasDerivAt_Ioo`, `aestronglyMeasurable_comp_line_of_hasDerivAt_Ioo`, `abs_le_rpow_max_of_rpow_chord`, `intervalIntegrable_of_rpow_chord`, `intervalIntegrable_rpow_comp_line_of_rpow_chord`, `intervalIntegrable_of_abs_deriv_chord`.
- Constant equivalence: `two_mul_add_two_rpow_div_six_rpow`.
- Directed-step bounds ($h > 0$): `abs_simpsonError_add_le_of_abs_deriv_chord`, `abs_simpsonError_add_le_split_holder_of_rpow_chord`, `abs_simpsonError_add_le_holder_of_rpow_chord`, `abs_simpsonError_add_le_power_mean_of_rpow_chord`.
- Standard-interval bounds ($a < b$): `abs_simpsonError_le_of_abs_deriv_chord`, `abs_simpsonError_le_split_holder_of_rpow_chord`, `abs_simpsonError_le_holder_of_rpow_chord`, `abs_simpsonError_le_power_mean_of_rpow_chord`.
- Witnesses: `simpsonError_affine_nonvacuity_first_order`, `simpsonError_affine_nonvacuity_holder`, `simpsonError_affine_nonvacuity_power_mean`, `simpsonError_pow_four_first_order_witness`, `simpsonError_pow_four_power_mean_witness`.

**Literature-linked results**

- *theorem, exact match* — Simpson-type error inequalities via Hölder and power-mean estimates when |f'| or |f'|^q satisfies linear chord domination (convexity-type bounds, Dragomir et al. 2000). (7 declarations; Dragomir, Agarwal & Cerone 2000; Dragomir, Pečarić & Wang 2000; Braß & Petras 2011)

**Sources**: [Braß & Petras 2011](https://doi.org/10.1090/surv/178), *Quadrature Theory*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Dragomir, Agarwal & Cerone 2000](https://doi.org/10.1155/s102558340000031x), *On Simpson's inequality and applications*; [Dragomir, Pečarić & Wang 2000](https://doi.org/10.1016/s0895-7177(00)00046-7), *The unified treatment of trapezoid, Simpson, and Ostrowski type inequality for monotonic mappings and applications*


### Sinc Quadrature on Horizontal Analytic Strips and the Balakrishnan Resolvent Kernel

`PaperLib.NumericalAnalysis.Quadrature.SincQuadrature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SincQuadrature.lean) · 65 public theorems · 13 definitions · 1,366 lines

This module develops exponentially convergent infinite and truncated sinc (trapezoidal) quadrature for analytic functions with bi-exponential decay on closed horizontal strips of `ℂ`, together with the Balakrishnan–sinc resolvent kernel specialization for fractional negative powers $\lambda^{-s}$ ($0 < s < 1$, $\lambda > 0$).

**Main declarations**

- `Quadrature.openStrip`, `Quadrature.closedStrip`, `Quadrature.stripBoundaryL1`, `Quadrature.HasBiExpStripDecay`: horizontal strips, boundary $L^1$ norm, and bi-exponential strip-analytic predicate (`Quadrature.isOpen_openStrip`, `Quadrature.isClosed_closedStrip`, `Quadrature.openStrip_subset_closedStrip`).
- `Quadrature.HasBiExpStripDecay.integrable_horiz`, `Quadrature.HasBiExpStripDecay.integrable_real`, `Quadrature.HasBiExpStripDecay.stripBoundaryL1_le`, `Quadrature.HasBiExpStripDecay.summable_sample`: horizontal integrability, boundary $L^1$ bound, and grid summability.
- `Quadrature.sincQuadInf`, `Quadrature.sincQuadInfComplex`, `Quadrature.norm_integral_sub_sincQuadInf_le`, `Quadrature.abs_integral_re_sub_sincQuadInf_le`: infinite sinc quadrature and Poisson–Cauchy aliasing bounds.
- `Quadrature.sincQuadTrunc`, `Quadrature.sincQuadTruncComplex`, `Quadrature.norm_sincQuadInf_sub_sincQuadTrunc_le`, `Quadrature.norm_integral_sub_sincQuadTruncComplex_le`, `Quadrature.abs_integral_re_sub_sincQuadTrunc_le`: truncated sinc quadrature, step-uniform exponential tail bounds, and the full truncated Lund–Bowers error theorem.
- `Quadrature.balakrishnanSincSum`, `Quadrature.integral_balakrishnanLogKernel`, `Quadrature.balakrishnanStripIntegrand`, `Quadrature.hasBiExpStripDecay_balakrishnanStripIntegrand`: Balakrishnan–sinc sum, exact logarithmic integral identity for $\lambda^{-s}$, and uniform strip analyticity on $\overline{\mathcal{D}_{\pi / 2}}$.
- `Quadrature.balakrishnanSincErrorConst`, `Quadrature.abs_rpow_neg_sub_balakrishnanSincSum_le_explicit`, `Quadrature.exists_balakrishnanSincSum_error_le`, `Quadrature.balakrishnanSincSum_le_exp_mul_rpow_neg`, `Quadrature.exists_balakrishnanSincSum_stability_le`, `Quadrature.balakrishnanSincSum_sub_bounds`: balanced $O(e^{-\pi^2 / k} \lambda^{-r / 2})$ error bounds, exact-constant $e^{k_0} \lambda^{-s}$ stability, and relative Lipschitz perturbation.
- `Quadrature.zero_term_le_balakrishnanSincSum`, `Quadrature.tendsto_balakrishnanSincSum_atTop`, `Quadrature.hasBiExpStripDecay_inv_cosh`, `Quadrature.not_hasBiExpStripDecay_const_one`, `Quadrature.exists_and_exists_not_hasBiExpStripDecay`: unbounded-step divergence and `[Nontrivial]` strip-decay witnesses.

**Literature-linked results**

- *theorem, exact match* — Exponential aliasing and truncation error bounds for sinc quadrature on strips and the Bonito–Pasciak (2015) exponential convergence theorem for fractional powers λ^{-s}. (7 declarations; Stenger 1981; Lund & Bowers 1992; Stenger 1993; Bonito & Pasciak 2015)

**Sources**: [Lund & Bowers 1992](https://doi.org/10.1137/1.9781611971637), *Sinc Methods for Quadrature and Differential Equations*; [Stenger 1993](https://doi.org/10.1007/978-1-4612-2706-9), *Numerical Methods Based on Sinc and Analytic Functions*; [Stenger 1981](https://doi.org/10.1137/1023037), *Numerical Methods Based on Whittaker Cardinal, or Sinc Functions*; [Bonito & Pasciak 2015](https://doi.org/10.1090/s0025-5718-2015-02937-8), *Numerical approximation of fractional powers of elliptic operators*


### Reproducing-Kernel Series for Spherical Sobolev Worst-Case Error and Jittered RMSE

`PaperLib.NumericalAnalysis.Quadrature.SphericalDesign.SobolevKernelFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SphericalDesign/SobolevKernelFormula.lean) · 14 public theorems · 6 definitions · 967 lines

Establishes the zonal-harmonic reproducing-kernel series representations of the squared worst-case quadrature error `Quadrature.sphereSobolevWceSq` and the squared jittered quasi-Monte Carlo root-mean-square error `Quadrature.qmcJitteredRmse ^ 2` on the unit sphere $S^d$ for $d \ge 1$ and $s > d / 2$, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Quadrature.sphereSobolevModeErrorSq`: degree-$m$ zonal-harmonic squared quadrature error at node configuration `u : Fin N → UnitSphere d`.
- `PaperLib.Quadrature.sphereSobolevModeRmseSq`: degree-$m$ jittered root-mean-square quadrature error over an area-regular partition `R`.

**Main results**

- `PaperLib.Quadrature.sphereSobolevModeErrorSq_def`, `PaperLib.Quadrature.sphereSobolevModeErrorSq_nonneg`, `PaperLib.Quadrature.sphereSobolevModeErrorSq_zero`, `PaperLib.Quadrature.sphereSobolevModeErrorSq_le_finrank`, `PaperLib.Quadrature.summable_sphereSobolevModeErrorSq`, `PaperLib.Quadrature.sphereSobolevWceSq_eq_tsum`.
- `PaperLib.Quadrature.sphereSobolevModeRmseSq_def`, `PaperLib.Quadrature.sphereSobolevModeRmseSq_nonneg`, `PaperLib.Quadrature.sphereSobolevModeRmseSq_zero`, `PaperLib.Quadrature.sphereSobolevModeRmseSq_eq_sub`, `PaperLib.Quadrature.sphereSobolevModeRmseSq_le_two_mul_finrank_div`, `PaperLib.Quadrature.integral_sphereSobolevModeErrorSq`, `PaperLib.Quadrature.summable_sphereSobolevModeRmseSq`, `PaperLib.Quadrature.qmcJitteredRmse_sq_eq_tsum`.

**Literature-linked results**

- *theorem, exact match* — Reproducing-kernel series expansions for squared worst-case error in H^s(S^d) (s > d/2) and squared jittered QMC root-mean-square error. (4 declarations; Brauchart, Saff, Sloan & Womersley 2014; Dai & Xu 2013)

**Sources**: [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Brauchart, Saff, Sloan & Womersley 2014](https://doi.org/10.1090/s0025-5718-2014-02839-1), *QMC designs: Optimal order Quasi Monte Carlo integration schemes on the sphere*


### Zonal Harmonic Oscillation Bounds and Flat-Top Zonal Kernels

`PaperLib.NumericalAnalysis.Quadrature.SphericalDesign.ZonalHarmonicBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SphericalDesign/ZonalHarmonicBounds.lean) · 6 public theorems · 0 definitions · 654 lines

This module proves quantitative oscillation estimates for zonal harmonics on the unit sphere `UnitSphere d`, cumulative lower bounds for the dimensions of spherical harmonic spaces, uniformly `L¹`-bounded flat-top zonal kernels in every dimension `d ≥ 1`, and elementary power-sum and `p`-series tail inequalities.

**Main results**

- `PaperLib.Quadrature.finrank_sub_zonalHarmonic_nonneg`: nonnegativity of `dim H_m(S^d) - Z_m(x, y)`.
- `PaperLib.Quadrature.finrank_sub_zonalHarmonic_le`: quadratic oscillation bound `dim H_m(S^d) - Z_m(x, y) ≤ dim H_m(S^d) * m² * d_S(x, y)²` for `d ≥ 1`, `m ≥ 1`.
- `PaperLib.Quadrature.sum_finrank_harmonicSubmodule_ge`: cumulative harmonic dimension lower bound `L^d / d! ≤ ∑_{m=1}^L dim H_m(S^d)` for `d ≥ 1`, `L ≥ 1`.
- `PaperLib.Quadrature.exists_flatTop_zonalKernel_l1_bound`: existence of flat-top zonal kernels supported on degrees `[1, 2L]` with uniform `L¹(σ_d)` bound for every `d ≥ 1`.
- `PaperLib.Quadrature.tsum_nat_add_rpow_neg_le`: `p`-series tail bound `∑'_{k} (M + 1 + k)^(-α) ≤ (α - 1)⁻¹ * M^(1 - α)` for `α > 1`, `M ≥ 1`.
- `PaperLib.Quadrature.sum_Icc_rpow_le`: power-sum upper bound `∑_{m=1}^M m^γ ≤ (1 + (γ + 1)⁻¹) * M^(γ + 1)` for `γ > -1`, `M ≥ 1`.

**Literature-linked results**

- *theorem, exact match* — Zonal-harmonic oscillation bounds, cumulative spherical-harmonic dimension lower bounds, and uniform L¹ bounds for flat-top delayed-Cesàro zonal kernels on S^d. (4 declarations; Dai & Xu 2013; Brauchart, Saff, Sloan & Womersley 2014)

**Sources**: [Dai & Xu 2013](https://doi.org/10.1007/978-1-4614-6660-4), *Approximation Theory and Harmonic Analysis on Spheres and Balls*; [Atkinson & Han 2012](https://doi.org/10.1007/978-3-642-25983-8), *Spherical Harmonics and Approximations on the Unit Sphere: An Introduction*; [Brauchart, Saff, Sloan & Womersley 2014](https://doi.org/10.1090/s0025-5718-2014-02839-1), *QMC designs: Optimal order Quasi Monte Carlo integration schemes on the sphere*


### Symmetrized Banded Spline Quasi-Interpolation and Superconvergent Quadrature

`PaperLib.NumericalAnalysis.Quadrature.SplineQuasiInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SplineQuasiInterp.lean) · 60 public theorems · 11 definitions · 1,326 lines

Develops uniform open B-spline knot grids (`Quadrature.uniformOpenKnotVector`, `Quadrature.uniformBreakpoint`), the domain-independent symmetrized banded nodal-to-B-spline quasi-interpolation matrix (`Quadrature.splineQuasiInterpMatrix`) built from mirrored local Lagrange windows and de Boor–Fix dual functionals, the nodal spline quasi-interpolant (`Quadrature.nodalSplineQuasiInterp`) with exact degree-`p` polynomial reproduction and uniform $C^{p+1}$ error bounds under standard Lean axioms, and the induced spline quasi-interpolation quadrature rule (`Quadrature.splineQuasiInterpWeights`, `Quadrature.splineQuasiInterpQuad`, `Quadrature.splineQuasiInterpUnitRule`) with reflection-symmetric weights, even-degree `p + 1` polynomial superconvergence, $O(((b - a) / n)^{p + 2})$ error bounds, and sharp witnesses.

**Main declarations**

- `Quadrature.uniformBreakpoint`, `Quadrature.uniformOpenKnotVector`, `Quadrature.isClampedGrid_uniformOpenKnotVector`, `Quadrature.isOpen_uniformOpenKnotVector`, `Quadrature.firstKnot_uniformOpenKnotVector`, `Quadrature.lastKnot_uniformOpenKnotVector`, `Quadrature.numBasis_uniformOpenKnotVector`, `Quadrature.expandedKnot_uniformOpenKnotVector`.
- `Quadrature.splineQuasiInterpMatrix`, `Quadrature.splineQuasiInterpMatrix_symm`, `Quadrature.splineQuasiInterpMatrix_eq_zero_of_bandwidth`.
- `Quadrature.nodalSplineQuasiInterpCoeff`, `Quadrature.nodalSplineQuasiInterp`, `Quadrature.nodalSplineQuasiInterp_mem_splineSpace`, `Quadrature.nodalSplineQuasiInterp_eval_poly`, `Quadrature.splineQuasiInterpErrorConst`, `Quadrature.abs_sub_nodalSplineQuasiInterp_le_of_contDiffOn`, `Quadrature.abs_sub_nodalSplineQuasiInterp_le`, `Quadrature.exists_abs_sub_nodalSplineQuasiInterp_le`.
- `Quadrature.splineQuasiInterpWeights`, `Quadrature.splineQuasiInterpQuad`, `Quadrature.splineQuasiInterpUnitRule`, `Quadrature.splineQuasiInterpQuad_eq_integral`, `Quadrature.splineQuasiInterpWeights_symm`, `Quadrature.abs_integral_sub_splineQuasiInterpQuad_le_of_contDiffOn`, `Quadrature.abs_integral_sub_splineQuasiInterpQuad_le`, `Quadrature.splineQuasiInterpQuad_eval_poly_of_even`, `Quadrature.abs_integral_sub_splineQuasiInterpQuad_le_of_even_of_contDiffOn`, `Quadrature.abs_integral_sub_splineQuasiInterpQuad_le_of_even`, `Quadrature.splineQuasiInterpQuad_two_two_cube`, `Quadrature.splineQuasiInterpQuad_two_two_fourth_pow_ne`.

**Literature-linked results**

- *theorem, exact match* — Symmetry and bandedness of the quasi-interpolation matrix, degree-p reproduction, O(h^{p+1}) approximation, and superconvergent degree-(p+1) quadrature exactness for even p. (7 declarations; de Boor & Fix 1973; de Boor 1978; Schumaker 2007)

**Sources**: [de Boor 1978](https://doi.org/10.1007/978-1-4612-6333-3), *A Practical Guide to Splines*; [Schumaker 2007](https://doi.org/10.1017/cbo9780511618994), *Spline Functions: Basic Theory*; [de Boor & Fix 1973](https://doi.org/10.1016/0021-9045(73)90029-4), *Spline approximation by quasiinterpolants*


### Nodal Error Polynomials and Steffensen Error Kernel for Even-Order Newton–Cotes Rules

`PaperLib.NumericalAnalysis.Quadrature.SteffensenKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SteffensenKernel.lean) · 21 public theorems · 2 definitions · 507 lines

Nodal error polynomial and Steffensen error kernel for closed Newton–Cotes quadrature of order `Q ≥ 1`, together with strict positivity of the kernel on `(0, Q)` for all even `Q ≥ 2`:

1. **Nodal error polynomial `Quadrature.newtonCotesNodePoly`**: $\omega_Q(X) = \prod_{i = 0}^Q (X - i)$ with degree $Q + 1$, integer roots $0, \dots, Q$, factorization $\omega_Q(X) = (X - k) P_{Q, k}(X)$, and reflection anti-symmetry $\omega_Q(Q - t) = (-1)^{Q + 1} \omega_Q(t)$.
2. **Steffensen error kernel `Quadrature.newtonCotesErrorKernel`**: $G_Q(y) = \int_0^y \omega_Q(t)\,dt$ with reflection symmetry $G_Q(Q - y) = G_Q(y)$ for even $Q$, endpoint vanishing $G_Q(Q) = 0$, strict positivity $G_Q(y) > 0$ on $(0, Q)$ for all even $Q \ge 2$ via adjacent-factor pairing $\omega_Q(t) + \omega_Q(t + 1) = (2t + 1 - Q) \prod_{r=0}^{Q-1}(t - r)$, positive kernel integral $\int_0^Q G_Q(y)\,dy > 0$, and closed-form $Q = 2$ integral $\int_0^2 G_2(y)\,dy = 4 / 15$.

**Main declarations**

- `Quadrature.newtonCotesNodePoly`, `Quadrature.newtonCotesNodePoly_def`, `Quadrature.newtonCotesNodePoly_eval`, `Quadrature.monic_newtonCotesNodePoly`, `Quadrature.natDegree_newtonCotesNodePoly`, `Quadrature.newtonCotesNodePoly_eval_node`, `Quadrature.newtonCotesNodePoly_eval_eq_zero_iff`, `Quadrature.newtonCotesNodePoly_eq_sub_mul_newtonCotesPoly_poly`, `Quadrature.newtonCotesNodePoly_eq_sub_mul_newtonCotesPoly`, `Quadrature.newtonCotesNodePoly_eval_sub`, `Quadrature.newtonCotesNodePoly_two_eval`.
- `Quadrature.newtonCotesErrorKernel`, `Quadrature.newtonCotesErrorKernel_def`, `Quadrature.newtonCotesErrorKernel_apply`, `Quadrature.newtonCotesErrorKernel_zero`, `Quadrature.hasDerivAt_newtonCotesErrorKernel`, `Quadrature.continuous_newtonCotesErrorKernel`, `Quadrature.newtonCotesErrorKernel_symm`, `Quadrature.newtonCotesErrorKernel_end`, `Quadrature.newtonCotesErrorKernel_two_eq`, `Quadrature.integral_newtonCotesErrorKernel_two`, `Quadrature.newtonCotesErrorKernel_pos`, `Quadrature.integral_newtonCotesErrorKernel_pos`.

**Literature-linked results**

- *theorem, exact match* — Symmetry, endpoint vanishing, and strict positivity of Steffensen's error kernel K_Q on (0, Q) for all even Q ≥ 2. (4 declarations; Davis & Rabinowitz 1984; Stoer & Bulirsch 2002; Braß & Petras 2011)

**Sources**: [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Braß & Petras 2011](https://doi.org/10.1090/surv/178), *Quadrature Theory*


### Vanilla and Stratified Monte Carlo Integral Estimators

`PaperLib.NumericalAnalysis.Quadrature.Stochastic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/Stochastic/Basic.lean) · 28 public theorems · 2 definitions · 500 lines

Reusable Monte Carlo integration and variance analysis infrastructure on general measure spaces and real intervals:

1. **Vanilla uniform Monte Carlo estimator**: `PaperLib.Quadrature.vanillaMCEstimator`, algebraic APIs, conditioned uniform measure identity `PaperLib.Quadrature.cond_volume_eq_ofReal_inv_smul`, $L^2$-transfer `PaperLib.Quadrature.memLp_restrict_iff_memLp_comp_isUniform`, unbiasedness (`PaperLib.Quadrature.integral_vanillaMCEstimator`), and exact variance formulas (`PaperLib.Quadrature.variance_vanillaMCEstimator_eq_mul_variance`, `PaperLib.Quadrature.variance_vanillaMCEstimator`).
2. **Stratified Monte Carlo estimator and affine interval pullback**: `PaperLib.Quadrature.setIntegral_iUnion_partition`, `PaperLib.Quadrature.intervalIntegral_affine_pullback_symm`, `PaperLib.Quadrature.integral_Ioo_affine_pullback`, `PaperLib.Quadrature.stratifiedMCEstimator`, unbiasedness and variance additivity for general independent stratum estimators (`PaperLib.Quadrature.integral_sum_stratified`, `PaperLib.Quadrature.variance_sum_of_pairwise_indepFun`, `PaperLib.Quadrature.variance_sum_of_iIndepFun`), and concrete stratified Monte Carlo formulas (`PaperLib.Quadrature.integral_stratifiedMCEstimator`, `PaperLib.Quadrature.variance_stratifiedMCEstimator`, `PaperLib.Quadrature.variance_stratifiedMCEstimator_eq_sum`).
3. **Product-space Monte Carlo witness**: `PaperLib.Quadrature.vanillaMC_unitInterval_witness_integral` and `PaperLib.Quadrature.vanillaMC_unitInterval_witness_variance` on $(0, 1)^N$.

**Main definitions**

- `PaperLib.Quadrature.vanillaMCEstimator`, `PaperLib.Quadrature.stratifiedMCEstimator`.

**Main results**

- `PaperLib.Quadrature.cond_volume_eq_ofReal_inv_smul`, `PaperLib.Quadrature.memLp_restrict_iff_memLp_comp_isUniform`, `PaperLib.Quadrature.integrable_vanillaMCEstimator`, `PaperLib.Quadrature.integral_vanillaMCEstimator`, `PaperLib.Quadrature.memLp_vanillaMCEstimator`, `PaperLib.Quadrature.variance_vanillaMCEstimator_eq_mul_variance`, `PaperLib.Quadrature.variance_vanillaMCEstimator`.
- `PaperLib.Quadrature.setIntegral_iUnion_partition`, `PaperLib.Quadrature.intervalIntegral_affine_pullback_symm`, `PaperLib.Quadrature.integral_Ioo_affine_pullback`, `PaperLib.Quadrature.integral_sum_stratified`, `PaperLib.Quadrature.variance_sum_of_pairwise_indepFun`, `PaperLib.Quadrature.variance_sum_of_iIndepFun`, `PaperLib.Quadrature.integral_stratifiedMCEstimator`, `PaperLib.Quadrature.variance_stratifiedMCEstimator`, `PaperLib.Quadrature.variance_stratifiedMCEstimator_eq_sum`.
- `PaperLib.Quadrature.vanillaMC_unitInterval_witness_integral`, `PaperLib.Quadrature.vanillaMC_unitInterval_witness_variance`.

**Literature-linked results**

- *theorem, exact match* — Proves unbiasedness and exact O(1/N) and stratum-wise variance decompositions for crude and stratified Monte Carlo quadrature estimators. (5 declarations; Caflisch 1998; Haber 1969; Glasserman 2003; Asmussen & Glynn 2007)

**Sources**: [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Asmussen & Glynn 2007](https://doi.org/10.1007/978-0-387-69033-9), *Stochastic Simulation: Algorithms and Analysis*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Caflisch 1998](https://doi.org/10.1017/s0962492900002804), *Monte Carlo and quasi-Monte Carlo methods*; [Haber 1969](https://doi.org/10.1090/s0025-5718-1969-0260139-1), *Stochastic Quadrature Formulas*


### Order-3 Siegel–O'Brien Unbiased Quadrature Rule (`P_3`)

`PaperLib.NumericalAnalysis.Quadrature.Stochastic.SiegelP3` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/Stochastic/SiegelP3.lean) · 44 public theorems · 8 definitions · 1,004 lines

Reusable infrastructure for the order-3 Siegel–O'Brien stochastic quadrature rule on $[-1, 1]$ and composite $K$-panel subinterval estimators on $[a, b]$:

1. **Siegel–O'Brien measure and rule**: `PaperLib.Quadrature.siegelP3Density`, `PaperLib.Quadrature.siegelP3Measure` (with `IsProbabilityMeasure`), `PaperLib.Quadrature.siegelP3Rule`, integrability and integral reduction (`PaperLib.Quadrature.integrable_siegelP3Measure_iff`, `PaperLib.Quadrature.integral_siegelP3Measure`), and unbiasedness (`PaperLib.Quadrature.integrable_siegelP3Rule`, `PaperLib.Quadrature.integral_siegelP3Rule`).
2. **Cubic polynomial exactness**: pointwise exactness (`PaperLib.Quadrature.siegelP3Rule_poly_eq_integral`) and zero variance (`PaperLib.Quadrature.variance_siegelP3Rule_poly`) for $\deg p \le 3$.
3. **$C^4$ Taylor residual and variance bounds**: `PaperLib.Quadrature.abs_evenPart_sub_taylor_le`, `PaperLib.Quadrature.abs_siegelP3Rule_sub_taylorIntegral_le`, `PaperLib.Quadrature.abs_siegelP3Rule_sub_integral_le`, `PaperLib.Quadrature.memLp_siegelP3Rule_of_contDiffOn`, and `PaperLib.Quadrature.variance_siegelP3Rule_le` ($\mathrm{Var} \le M_4^2 / 3024$).
4. **Composite $P_3$ estimator on uniform subintervals**: `PaperLib.Quadrature.uniformSubintervalLeft`, `PaperLib.Quadrature.uniformSubintervalRight`, `PaperLib.Quadrature.siegelP3RuleOn`, `PaperLib.Quadrature.compositeSiegelP3Estimator`, unbiasedness (`PaperLib.Quadrature.integral_compositeSiegelP3Estimator`), and $O(K^{-9})$ / $O((3K)^{-9})$ variance scaling (`PaperLib.Quadrature.variance_compositeSiegelP3Estimator_le`, `PaperLib.Quadrature.variance_compositeSiegelP3Estimator_evalCount_le`).
5. **Concrete witnesses**: cubic exactness (`PaperLib.Quadrature.variance_siegelP3Rule_cubicWitness`), exact quartic variance $16 / 525$ (`PaperLib.Quadrature.variance_siegelP3Rule_quarticWitness`), and composite quartic scaling (`PaperLib.Quadrature.compositeSiegelP3_quartic_witness_variance_le`).

**Main definitions**

- `PaperLib.Quadrature.siegelP3Density`, `PaperLib.Quadrature.siegelP3Measure`, `PaperLib.Quadrature.siegelP3Rule`.
- `PaperLib.Quadrature.uniformSubintervalLeft`, `PaperLib.Quadrature.uniformSubintervalRight`, `PaperLib.Quadrature.siegelP3RuleOn`, `PaperLib.Quadrature.compositeSiegelP3Estimator`.

**Main results**

- `PaperLib.Quadrature.isProbabilityMeasure_siegelP3Measure`, `PaperLib.Quadrature.integrable_siegelP3Rule`, `PaperLib.Quadrature.integral_siegelP3Rule`.
- `PaperLib.Quadrature.siegelP3Rule_poly_eq_integral`, `PaperLib.Quadrature.variance_siegelP3Rule_poly`.
- `PaperLib.Quadrature.abs_evenPart_sub_taylor_le`, `PaperLib.Quadrature.abs_siegelP3Rule_sub_taylorIntegral_le`, `PaperLib.Quadrature.abs_siegelP3Rule_sub_integral_le`, `PaperLib.Quadrature.memLp_siegelP3Rule_of_contDiffOn`, `PaperLib.Quadrature.variance_siegelP3Rule_le`.
- `PaperLib.Quadrature.integral_compositeSiegelP3Estimator`, `PaperLib.Quadrature.variance_compositeSiegelP3Estimator_le`, `PaperLib.Quadrature.variance_compositeSiegelP3Estimator_evalCount_le`.
- `PaperLib.Quadrature.variance_siegelP3Rule_cubicWitness`, `PaperLib.Quadrature.variance_siegelP3Rule_quarticWitness`, `PaperLib.Quadrature.compositeSiegelP3_quartic_witness_integral`, `PaperLib.Quadrature.compositeSiegelP3_quartic_witness_variance_le`.

**Literature-linked results**

- *theorem, exact match* — Proves unbiasedness, pointwise exactness and zero variance on cubic polynomials, C^4 single-panel error/variance bounds, and O(K^{-9}) composite variance decay for the Siegel-O'Brien P_3 rule. (8 declarations; Siegel & O’Brien 1985; Haber 1969; Caflisch 1998)

**Sources**: [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Siegel & O’Brien 1985](https://doi.org/10.1137/0906014), *Unbiased Monte Carlo Integration Methods with Exactness for Low Order Polynomials*; [Haber 1969](https://doi.org/10.1090/s0025-5718-1969-0260139-1), *Stochastic Quadrature Formulas*; [Caflisch 1998](https://doi.org/10.1017/s0962492900002804), *Monte Carlo and quasi-Monte Carlo methods*


### Stochastic Quadrature Rules on Master Elements and Quasi-Uniform Affine Meshes

`PaperLib.NumericalAnalysis.Quadrature.StochasticMesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/StochasticMesh.lean) · 120 public theorems · 27 definitions · 1,441 lines

Flags: 1 formalization caveat

Nodal quadrature rules, polynomial exactness, master-element Taylor error bounds, affine and nonlinear pullback/pushforward rules, global quasi-uniform finite-element mesh error and variance bounds, and the antipodal hypercube rule in `EuclideanSpace ℝ (Fin d)`.

**Main declarations**

- `Quadrature.QuadratureRule`, `Quadrature.QuadratureRule.eval`, `Quadrature.QuadratureRule.HasNonnegWeights`, `Quadrature.QuadratureRule.SupportedIn`, `Quadrature.evalMvPoly`, `Quadrature.QuadratureRule.IsExactOrder`, `Quadrature.IsStochasticOrder`, `Quadrature.IsUnbiasedRule`
- `Quadrature.derivSupNormOn`, `Quadrature.AffineElement`, `Quadrature.AffineElement.pushRule`, `Quadrature.nonlinearPullbackEval`, `Quadrature.meshEval`
- `Quadrature.abs_eval_sub_setIntegral_le_of_isExactOrder_center`, `Quadrature.abs_eval_sub_setIntegral_le_of_isExactOrder`, `Quadrature.abs_pushRule_eval_sub_setIntegral_le`, `Quadrature.integral_nonlinearPullbackEval`, `Quadrature.meshSampleMeasure`, `Quadrature.integral_meshEval`, `Quadrature.meshElementConst`, `Quadrature.abs_meshEval_sub_setIntegral_le`, `Quadrature.variance_meshEval_le`
- `Quadrature.symmCube`, `Quadrature.volume_symmCube`, `Quadrature.antipodalCubeRule`, `Quadrature.isExactOrder_antipodalCubeRule_one`, `Quadrature.isUnbiasedRule_map_antipodalCubeRule`, `Quadrature.setIntegral_sq_coord_symmCube`, `Quadrature.not_isExactOrder_antipodalCubeRule_ones_two`

**Literature-linked results**

- *theorem, close match* — Volume normalization of exact rules, unbiasedness, and stochastic order-1 exactness of the randomized antipodal cube rule. (4 declarations; Haber 1969; Caflisch 1998; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Robert & Casella 2004](https://doi.org/10.1007/978-1-4757-4145-2), *Monte Carlo Statistical Methods*; [Glasserman 2003](https://doi.org/10.1007/978-0-387-21617-1), *Monte Carlo Methods in Financial Engineering*; [Haber 1969](https://doi.org/10.1090/s0025-5718-1969-0260139-1), *Stochastic Quadrature Formulas*; [Caflisch 1998](https://doi.org/10.1017/s0962492900002804), *Monte Carlo and quasi-Monte Carlo methods*


### Symmetric Multivariate Gaussian Cubature Rules and Polynomial Stein Identities

`PaperLib.NumericalAnalysis.Quadrature.SymmetricGaussianCubature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/SymmetricGaussianCubature.lean) · 30 public theorems · 7 definitions · 1,261 lines

Polynomial Gaussian integration-by-parts identities for exact second-order Fourier--Hermite coefficients, the $2m$-point third-order spherical cubature rule (together with explicit degree-$4$ counterexamples for $C_G$), and the $(2m^2 + 1)$-point fifth-order symmetric McNamee--Stenger cubature rule on $\mathbb{R}^m$.

**Main declarations**

- Polynomial Gaussian integration by parts: `Quadrature.exactFHCoeffB_poly_eq`, `Quadrature.exactFHCoeffC_poly_eq`.
- Third-order $2m$-point spherical cubature: `Quadrature.sphericalCubature3Rule`, `Quadrature.sphericalCubature3Rule_def`, `Quadrature.sphericalCubature3Rule_nodes`, `Quadrature.sphericalCubature3Rule_weights`, `Quadrature.sphericalCubature3Rule_eval`, `Quadrature.sphericalCubature3Rule_isPositive`, `Quadrature.sphericalCubature3Rule_sum_weights`, `Quadrature.sphericalCubature3Rule_isExactOfDegree`, `Quadrature.fhCoeff_sphericalCubature3Rule_affine_eq_exact`, `Quadrature.fhCoeffAB_sphericalCubature3Rule_quad_eq_exact`, `Quadrature.fhCoeffC_sphericalCubature3Rule_coord_sq`, `Quadrature.fhCoeffC_sphericalCubature3Rule_coord_sq_ne_exact`, `Quadrature.fhCoeffC_sphericalCubature3Rule_norm_sq`, `Quadrature.sphericalCubature3Rule_three_ne_integral_mixed_quartic`.
- Fifth-order $(2m^2 + 1)$-point McNamee--Stenger cubature: `Quadrature.mcNameeStenger5Rule`, `Quadrature.mcNameeStenger5Rule_def`, `Quadrature.mcNameeStenger5Rule_nodes`, `Quadrature.mcNameeStenger5Rule_weights`, `Quadrature.mcNameeStenger5Rule_nodes_zero`, `Quadrature.mcNameeStenger5Rule_weights_zero`, `Quadrature.mcNameeStenger5Rule_eval`, `Quadrature.mcNameeStenger5Rule_sum_weights`, `Quadrature.mcNameeStenger5Rule_isPositive_iff`, `Quadrature.mcNameeStenger5Rule_isPositive`, `Quadrature.mcNameeStenger5Rule_four_axial_weight_zero`, `Quadrature.mcNameeStenger5Rule_exists_neg_axial_weight`, `Quadrature.mcNameeStenger5Rule_one_eval_eq_gaussHermiteRule`, `Quadrature.mcNameeStenger5Rule_isExactOfDegree`, `Quadrature.fhCoeff_mcNameeStenger5Rule_eq_exact`, `Quadrature.mcNameeStenger5Rule_eval_pow_six`.

**Literature-linked results**

- *theorem, exact match* — Polynomial Stein (Gaussian integration-by-parts) identities, degree-3 exactness of the 2m-point spherical rule, positivity threshold m &lt; 4, and degree-5 exactness of the McNamee–Stenger rule. (7 declarations; McNamee & Stenger 1967; Cools 1997)

**Sources**: [Stroud & Secrest 1966](https://openalex.org/W2014114127), *Gaussian quadrature formulas*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [McNamee & Stenger 1967](https://doi.org/10.1007/bf02162032), *Construction of fully symmetric numerical integration formulas of fully symmetric numerical integration formulas*; [Cools 1997](https://doi.org/10.1017/s0962492900002701), *Constructing cubature formulae: the science behind the art*


### Taylor-Expanded Composite Midpoint Quadrature

`PaperLib.NumericalAnalysis.Quadrature.TaylorMidpoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/TaylorMidpoint.lean) · 47 public theorems · 3 definitions · 801 lines

Flags: 2 formalization caveats

Higher-order numerical quadrature built on `PaperLib.Quadrature.compositeMidpointSum` and `PaperLib.Approximation.approxTaylorPoly` over $[a, b]$ and $[0, 1]$:

1. **Midpoint nodes and Taylor-expanded midpoint rules**: `midpointNode`, `taylorMidpoint`, and `evenTaylorMidpoint`, with parity collapse (`taylorMidpoint_eq_evenTaylorMidpoint`), linearity, symmetric panel-integral identities, and unit-interval double-sum expansions.
2. **Continuous convergence**: `compositeMidpointSum_tendsto_integral` for `ContinuousOn f (Icc a b)`.
3. **Quantitative error bounds**: $O(L^{-(2K + 2)})$ error bounds for `evenTaylorMidpoint` and `taylorMidpoint` under `ContDiffOn ℝ (2 * K + 2 : ℕ)` with sharp factorial-power constants.
4. **Sharp convergence for arbitrary order $M$**: convergence as $L \to \infty$ under continuity on $[a, b]$ and uniform boundedness of $f^{(2k)}$ ($1 \le k \le \lfloor M/2 \rfloor$) on $(a, b)$, plus $M \le 1$, $C^M$, and $C^\infty$ corollaries.
5. **Exactness and sharpness**: monomial exactness up to degree $2K + 1$, exact closed-form error for $x^{2K + 2}$ on $[a, b]$, and unit-interval single-panel constant saturation.

**Main declarations**

- `Quadrature.midpointNode`, `Quadrature.midpointNode_mem_Icc`, `Quadrature.midpointNode_mem_Ioo`, `Quadrature.midpointNode_unit`, `Quadrature.compositeMidpointSum_eq_sum_midpointNode`.
- `Quadrature.taylorMidpoint`, `Quadrature.evenTaylorMidpoint`, `Quadrature.taylorMidpoint_eq_evenTaylorMidpoint`, `Quadrature.taylorMidpoint_unit`, `Quadrature.evenTaylorMidpoint_unit`, `Quadrature.integral_sub_pow_symm`, `Quadrature.integral_approxTaylorPoly_symm`, `Quadrature.taylorMidpoint_eq_sum_integral_approxTaylorPoly`.
- `Quadrature.compositeMidpointSum_tendsto_integral`.
- `Quadrature.abs_integral_sub_evenTaylorMidpoint_le`, `Quadrature.abs_integral_sub_taylorMidpoint_le`, `Quadrature.abs_integral_unit_sub_evenTaylorMidpoint_le`.
- `Quadrature.evenTaylorMidpoint_tendsto_integral`, `Quadrature.taylorMidpoint_tendsto_integral_of_le_one`, `Quadrature.taylorMidpoint_tendsto_integral`, `Quadrature.taylorMidpoint_tendsto_integral_of_contDiffOn`, `Quadrature.taylorMidpoint_tendsto_integral_of_contDiff_infty`.
- `Quadrature.evenTaylorMidpoint_pow`, `Quadrature.taylorMidpoint_pow`, `Quadrature.integral_pow_sub_evenTaylorMidpoint_pow`, `Quadrature.integral_unit_pow_sub_evenTaylorMidpoint_one`.

**Literature-linked results**

- *theorem, exact match* — Odd-derivative parity cancellation on symmetric panels, O(h^{2K+2}) error bounds, and convergence on continuous and smooth functions. (5 declarations; Davis & Rabinowitz 1984; Stoer & Bulirsch 2002)

**Sources**: [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*


### Closed Axis-Aligned Boxes, Tensor-Product Quadrature, and Polynomial Exactness

`PaperLib.NumericalAnalysis.Quadrature.TensorBox.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/TensorBox/Basic.lean) · 63 public theorems · 5 definitions · 705 lines

Develops box topology, compactness, and measure equivalence for canonical axis-aligned boxes `TauCeti.PDE.closedBox` and `FiniteElement.openBox` in `EuclideanSpace ℝ (Fin d)`, dimension-generic tensor-product unit quadrature `Quadrature.tensorProdEval`, affine-mapped box quadrature `Quadrature.boxEval`, tensor Gauss–Legendre rules `Quadrature.tensorGaussLegendreEval` and `Quadrature.boxGaussLegendreEval`, weight-norm stability bounds, multi-dimensional affine pullback and product-separation integral identities, and exact integration on `FiniteElement.coordPolySubmodule` and `FiniteElement.totalDegreePolySubmodule`.

**Main declarations**

- `Quadrature.openBox_subset_closedBox`, `Quadrature.convex_closedBox`, `Quadrature.isClosed_closedBox`, `Quadrature.isCompact_closedBox`, `Quadrature.nonempty_closedBox`, `Quadrature.closure_openBox_eq_closedBox`, `Quadrature.boxAffineMap_mapsTo_closedBox`, `Quadrature.preimage_boxAffineMap_closedBox`, `Quadrature.volume_closedBox`, `Quadrature.openBox_ae_eq_closedBox`, `Quadrature.integral_openBox_eq_integral_closedBox`.
- `Quadrature.tensorProdEval`, `Quadrature.tensorProdWeightNorm`, `Quadrature.boxEval`, `Quadrature.tensorGaussLegendreEval`, `Quadrature.boxGaussLegendreEval`, `Quadrature.boxEval_eq_tensorProdEval_jacobian`, `Quadrature.boxEval_eq_tensorProdEval_det`, `Quadrature.norm_tensorProdEval_le`, `Quadrature.norm_boxEval_le`.
- `Quadrature.integral_openBox_eq_affine_pullback`, `Quadrature.integral_openBox_eq_affine_pullback_real`, `Quadrature.tensorProdEval_prod`, `Quadrature.integral_openBox_zero_one_prod`, `Quadrature.integral_openBox_zero_one_monomialFun`, `Quadrature.tensorProdEval_eq_integral_of_mem_coordPolySubmodule`, `Quadrature.boxEval_eq_integral_of_mem_coordPolySubmodule`, `Quadrature.tensorProdEval_eq_integral_of_mem_totalDegreePolySubmodule`, `Quadrature.boxEval_eq_integral_of_mem_totalDegreePolySubmodule`, `Quadrature.tensorGaussLegendreEval_eq_integral_of_mem_coordPolySubmodule`, `Quadrature.boxGaussLegendreEval_eq_integral_of_mem_coordPolySubmodule`, `Quadrature.tensorGaussLegendreEval_eq_integral_of_mem_totalDegreePolySubmodule`, `Quadrature.boxGaussLegendreEval_eq_integral_of_mem_totalDegreePolySubmodule`.

**Literature-linked results**

- *theorem, exact match* — Weight-norm stability and exact integration of coordinate-degree and total-degree multivariate polynomials on axis-aligned boxes. (5 declarations; Gerstner & Griebel 2003; Davis & Rabinowitz 1984; Novak & Ritter 1999)

**Sources**: [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Gerstner & Griebel 2003](https://doi.org/10.1007/s00607-003-0015-5), *Dimension-Adaptive Tensor-Product Quadrature*; [Novak & Ritter 1999](https://doi.org/10.1007/s003659900119), *Simple Cubature Formulas with High Polynomial Exactness*


### Anisotropic Tensor-Product Box Quadrature Error Bounds

`PaperLib.NumericalAnalysis.Quadrature.TensorBox.Error` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/TensorBox/Error.lean) · 10 public theorems · 3 definitions · 1,025 lines

This module defines canonical coordinate partial derivatives `Quadrature.coordDeriv` via `Quadrature.coordBasisTuple`, establishes symmetry of higher Fréchet derivatives `iteratedFDeriv` on open domains, proves multinomial multi-index fiber counting and radial Taylor remainder bounds from the unit-cube center `c = (1/2, ..., 1/2)`, derives explicit and tensor Gauss–Legendre anisotropic box quadrature error bounds scaling as `∏ i, h_i ^ (α_i + 1)`, and provides concrete two-dimensional exactness, anisotropic scaling, midpoint quadratic error, and degree-`2 * k + 2` sharpness results. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Quadrature.coordBasisTuple`: canonical coordinate index tuple of length `∑ i, α i` with `α i` occurrences of coordinate `i : Fin d`.
- `Quadrature.coordDeriv`: coordinate partial derivative `D^α f(y)` obtained by evaluating `iteratedFDeriv ℝ (∑ i, α i) f y` on the standard Euclidean basis vectors indexed by `Quadrature.coordBasisTuple α`.

**Main results**

- `Quadrature.anisotropic_box_quad_error_of_bound`: explicit anisotropic box quadrature error bound for any tensor-product quadrature rule on `[0, 1]` exact of degree `p` in every direction.
- `Quadrature.anisotropic_box_quad_error_gaussLegendre`: dimension-generic anisotropic error bound for tensor-product Gauss–Legendre rules with constant `C = (1 / 2 : ℝ) ^ p`.
- `Quadrature.boxGaussLegendreEval_fin_two_exact_witness`, `Quadrature.boxGaussLegendreEval_fin_two_anisotropic_scaling_witness`, `Quadrature.boxGaussLegendreEval_fin_two_zero_quadratic_error`, `Quadrature.exists_not_exact_boxGaussLegendreEval_fin_two`: concrete `d = 2` exactness, anisotropic `O(h₂ ^ (2 * k + 3))` scaling, midpoint error `h₂ ^ 3 / 12`, and degree-`2 * k + 2` sharpness results on `(0, 1) × (0, h₂)`.

**Literature-linked results**

- *theorem, close match* — Anisotropic tensor-product box and Gauss–Legendre quadrature error bounds weighted by per-coordinate box side lengths. (2 declarations; Brenner & Scott 2007; Gerstner & Griebel 2003; Davis & Rabinowitz 1984)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Gerstner & Griebel 2003](https://doi.org/10.1007/s00607-003-0015-5), *Dimension-Adaptive Tensor-Product Quadrature*


### Tensor-Product Gauss–Legendre Quadrature, Nodal Bases, and Box Partitions

`PaperLib.NumericalAnalysis.Quadrature.TensorGaussLegendre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/TensorGaussLegendre.lean) · 104 public theorems · 19 definitions · 659 lines

Scaled/composite 1D Gauss–Legendre rules, Fubini/affine integration on `openBox`, `𝒬_{2k-1}` tensor rules, nodal bases on `[0, 1]^d` with `L²` mass diagonalization, and `boxCellBox`.

**Public declarations** (extracted from source; the module docstring lists none)

`setIntegral_openBox_prod`, `setIntegral_openBox_boxAffineMap`, `shiftedLegendreReal_eval_zero`, `shiftedLegendreReal_eval_one`, `glUnitNode`, `glUnitNode_def`, `glUnitWeight`, `glUnitWeight_def`, `glUnitQuad`, `glUnitQuad_def`, `glUnitNode_mem_Ioo`, `glUnitNode_mem_Icc`, `strictMono_glUnitNode`, `injective_glUnitNode`, `glUnitWeight_pos`, `eval_shiftedLegendreReal_glUnitNode`, `glUnitQuad_eq_unitRule_eval`, `glUnitQuad_exact_poly`, `sum_glUnitWeight`, `glNode`, `glNode_def`, `glWeight`, `glWeight_def`, `glQuad`, `glQuad_def`, `glQuad_zero`, `glQuad_add`, `glQuad_sub`, `glQuad_smul`, `glQuad_congr`, `glNode_mem_Ioo`, `glNode_mem_Icc`, `strictMono_glNode`, `injective_glNode`, `glWeight_pos`, `sum_glWeight`, `glQuad_nonneg`, `glQuad_exact_poly`, `compositeGLNode1D`, `compositeGLNode1D_def` …

**Literature-linked results**

- *theorem, exact match* — Polynomial exactness of 1D/affine Gauss–Legendre rules, positivity of composite weights, and exact additivity of integrals over sub-box partitions. (4 declarations; Brenner & Scott 2007; Shen, Tang & Wang 2011; Davis & Rabinowitz 1984)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Shen, Tang & Wang 2011](https://doi.org/10.1007/978-3-540-71041-7), *Spectral Methods: Algorithms, Analysis and Applications*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*


### Symmetric Triangle Quadrature Rules and Classical Hammer--Stroud Formulas

`PaperLib.NumericalAnalysis.Quadrature.TriangleSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/TriangleSymmetry.lean) · 67 public theorems · 20 definitions · 1,425 lines

This module develops $S_3$-symmetric quadrature rules on arbitrary planar affine triangles $T$ in `EuclideanSpace ℝ (Fin 2)`:

1. **Barycentric point map and $S_3$ affine symmetries**: `Quadrature.triPoint` and `Quadrature.triPermEquiv` (the unique affine self-equivalence of $\mathbb{R}^2$ permuting the vertices of $T$ by $\sigma \in \mathfrak{S}_3$), with group action laws, unit Jacobian $|\det| = 1$, closed/open simplex invariance, and $\mathfrak{S}_3$-invariance of set integrals over `T.closedSimplex`.
2. **General $n$-node triangle quadrature rules**: `Quadrature.TriangleQuadRule`, area-scaled evaluation `Quadrature.TriangleQuadRule.eval`, linearity (`evalLinear`), polynomial/subspace exactness `Quadrature.TriangleQuadRule.IsExactOn` with linear-combination closure, and $\mathfrak{S}_3$ symmetry `Quadrature.TriangleQuadRule.IsSymmetric`.
3. **Orbit-decomposed symmetric quadrature rules of type $[n_0, n_1, n_2]$**: barycenter `Quadrature.type0Point`, 3-point median orbits `Quadrature.type1Orbit`, 6-point general orbits `Quadrature.type2Orbit`, orbit injectivity and $\mathfrak{S}_3$-invariance, `Quadrature.SymOrbitQuadRule`, and its coercion `toTriangleQuadRule` with `n₀ + 3 * n₁ + 6 * n₂` nodes and automatic $\mathfrak{S}_3$ symmetry.
4. **Exact simplex monomial integration and Hammer--Stroud rules**: exact pullback formula `Quadrature.setIntegral_closedSimplex_eq_two_triArea_mul`, exact monomial integral `Quadrature.setIntegral_fullSimplex2_monomial`, and the classical Hammer--Stroud (1956) 3-node quadratic rule (`Quadrature.hammerStroudQuadratic`, exact on `SimplexSpline.polyFun2 2`, sharp at degree $3$) and 4-node cubic rule (`Quadrature.hammerStroudCubic`, exact on `SimplexSpline.polyFun2 3`).

**Main declarations**

- `Quadrature.triPoint`, `Quadrature.triPoint_mem_closedSimplex`, `Quadrature.triPoint_mem_openSimplex`.
- `Quadrature.triPermEquiv`, `Quadrature.triPermEquiv_points`, `Quadrature.triPermEquiv_triPoint`, `Quadrature.triPermEquiv_one`, `Quadrature.triPermEquiv_mul`, `Quadrature.triPermEquiv_symm`, `Quadrature.abs_det_triPermEquiv`, `Quadrature.triPermEquiv_image_closedSimplex`, `Quadrature.triPermEquiv_image_openSimplex`, `Quadrature.setIntegral_comp_triPermEquiv`.
- `Quadrature.TriangleQuadRule`, `Quadrature.TriangleQuadRule.eval`, `Quadrature.TriangleQuadRule.evalLinear`, `Quadrature.TriangleQuadRule.IsExactOn`, `Quadrature.TriangleQuadRule.IsSymmetric`, `Quadrature.TriangleQuadRule.isSymmetric_of_node_perm`.
- `Quadrature.type0Point`, `Quadrature.type1Orbit`, `Quadrature.type2Orbit`, `Quadrature.type1Orbit_injective`, `Quadrature.type2Orbit_injective`, `Quadrature.SymOrbitQuadRule`, `Quadrature.SymOrbitQuadRule.eval`, `Quadrature.SymOrbitQuadRule.toTriangleQuadRule`, `Quadrature.SymOrbitQuadRule.toTriangleQuadRule_isSymmetric`, `Quadrature.SymOrbitQuadRule.eval_comp_triPermEquiv`.
- `Quadrature.setIntegral_closedSimplex_eq_two_triArea_mul`, `Quadrature.setIntegral_fullSimplex2_monomial`, `Quadrature.hammerStroudQuadratic`, `Quadrature.hammerStroudQuadratic_isExactOn_polyFun2`, `Quadrature.hammerStroudQuadratic_not_isExactOn_polyFun2_three`, `Quadrature.hammerStroudCubic`, `Quadrature.hammerStroudCubic_isExactOn_polyFun2`.

**Literature-linked results**

- *theorem, exact match* — S₃ affine invariance, degree-2 exactness (with degree-3 sharpness) of the 3-point rule, and degree-3 exactness of the 4-point Hammer–Marlowe–Stroud triangle rule. (6 declarations; Hammer, Marlowe & Stroud 1956; Hammer & Stroud 1956)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Hammer, Marlowe & Stroud 1956](https://doi.org/10.1090/s0025-5718-1956-0086389-6), *Numerical integration over simplexes and cones*; [Hammer & Stroud 1956](https://doi.org/10.1090/s0025-5718-1956-0086390-2), *Numerical integration over simplexes*; [Dunavant 1985](https://doi.org/10.1002/nme.1620210612), *High degree efficient symmetrical Gaussian quadrature rules for the triangle*


### Trigonometric Euler–Maclaurin Expansions and Cardinal Sine Quadrature

`PaperLib.NumericalAnalysis.Quadrature.TrigEulerMaclaurin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/TrigEulerMaclaurin.lean) · 51 public theorems · 8 definitions · 1,366 lines

Flags: 3 formalization caveats

Quadrature and Fourier-analytic theory under standard Lean axioms for the normalized cardinal sine $\mathrm{sinc}(x) = \frac{\sin(\pi x)}{\pi x}$ (`Quadrature.normSinc`), dyadic Shannon scaling functions (`Quadrature.shannonScaling`), trigonometric midpoint and trapezoidal rules on $[0, \pi]$, Belov's Euler–Maclaurin series representations and geometric error bounds, and the composite Simpson–midpoint–trapezoidal combination:

1. **Normalized cardinal sine and Shannon scaling functions**: `Quadrature.normSinc` and `Quadrature.shannonScaling`, cosine integral representations on $[0, \pi]$ and $[0, 1/2]$, and the $L^1$ Fourier–Parseval projection identity for $\int_{\mathbb{R}} f(x)\,\phi_{m,k}(x)\,dx$.
2. **Trigonometric midpoint and trapezoidal sums**: `Quadrature.trigMidpointNode`, `Quadrature.trigMidpointSum`, and `Quadrature.trigTrapezoidalSum`, with exact bridges to `PaperLib.Quadrature.compositeMidpointSum` and `intervalIntegral.compositeTrapezoidal`.
3. **Belov's Euler–Maclaurin coefficients**: `Quadrature.belovMidpointCoeff` ($b_1 = 1/24$) and `Quadrature.belovTrapCoeff` ($a_1 = 1/12 = 2 b_1$), zeta-series representations, strict positivity, the $0.08$ decay ratio $b_k < 0.08\, b_{k-1}$ and $a_k < 0.08\, a_{k-1}$ for all $k \ge 2$, and explicit geometric majorants.
4. **All-orders, second-order, and infinite Euler–Maclaurin expansions of $\mathrm{sinc}(x)$**: exact finite-order identities with integral remainders, $O(|x|^3 / J^4)$ corrected error bounds, infinite series convergence (`HasSum`) for $|x| < 2 J$, Belov's closed-form geometric error bounds for $J > \pi \sqrt{0.08}\,|x|$, and sufficiency of $\pi \sqrt{0.08} < 0.89$ and $J \ge \max(\lceil |x| \rceil, 1)$.
5. **Composite Simpson combination and sharpness witnesses**: exact decomposition $S_J(f; a, b) = \frac{2}{3} M_J(f; a, b) + \frac{1}{3} T_J(f; a, b)$, cancellation of the first-derivative Euler–Maclaurin boundary coefficient, and sharpness at $x = 2 J$ showing $|x| < 2 J$ is the exact convergence threshold for the Belov series.

**Main declarations**

- `Quadrature.normSinc`, `Quadrature.normSinc_eq_integral_cos`, `Quadrature.normSinc_eq_two_mul_integral_cos`, `Quadrature.shannonScaling`, `Quadrature.re_fourier_mul_cexp_eq_integral_shannonScaling`.
- `Quadrature.trigMidpointNode`, `Quadrature.trigMidpointSum`, `Quadrature.trigTrapezoidalSum`, `Quadrature.trigMidpointSum_eq_compositeMidpointSum`, `Quadrature.trigTrapezoidalSum_eq_compositeTrapezoidal`.
- `Quadrature.belovMidpointCoeff`, `Quadrature.belovTrapCoeff`, `Quadrature.belovMidpointCoeff_pos`, `Quadrature.belovTrapCoeff_pos`, `Quadrature.belovMidpointCoeff_ratio_lt`, `Quadrature.belovTrapCoeff_ratio_lt`, `Quadrature.belovMidpointCoeff_le_pow`, `Quadrature.belovTrapCoeff_le_pow`.
- `Quadrature.normSinc_eq_trigMidpointSum_add_eulerMaclaurin`, `Quadrature.normSinc_eq_trigTrapezoidalSum_add_eulerMaclaurin`, `Quadrature.abs_normSinc_sub_trigMidpointSum_second_order_le`, `Quadrature.abs_normSinc_sub_trigTrapezoidalSum_first_order_le`, `Quadrature.hasSum_normSinc_sub_trigMidpointSum`, `Quadrature.hasSum_normSinc_sub_trigTrapezoidalSum`, `Quadrature.abs_normSinc_sub_trigMidpointSum_le`, `Quadrature.abs_normSinc_sub_trigTrapezoidalSum_le`, `Quadrature.pi_mul_sqrt_eight_hundredths_lt`.
- `Quadrature.compositeSimpsonSum`, `Quadrature.compositeSimpsonSum_eq_two_thirds_midpoint_add_one_third_trapezoidal`, `Quadrature.simpson_eulerMaclaurin_first_coeff_zero`, `Quadrature.trigMidpointSum_two_mul_eq_neg_one`.

**Literature-linked results**

- *theorem, close match* — Cosine-integral identity for sinc, Riemann-zeta representations of Euler–Maclaurin coefficients, convergent series expansions for midpoint/trapezoidal quadrature of cos(θ x), and Simpson combination. (8 declarations; Apostol 1999; Stenger 1993; Trefethen & Weideman 2014)

**Sources**: [Stenger 1993](https://doi.org/10.1007/978-1-4612-2706-9), *Numerical Methods Based on Sinc and Analytic Functions*; [Lund & Bowers 1992](https://doi.org/10.1137/1.9781611971637), *Sinc Methods for Quadrature and Differential Equations*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Apostol 1999](https://doi.org/10.1080/00029890.1999.12005063), *An Elementary View of Euler's Summation Formula*; [Trefethen & Weideman 2014](https://doi.org/10.1137/130932132), *The Exponentially Convergent Trapezoidal Rule*


### Generalized Rolle Multiplicity Reduction and Two-Point Hermite Interpolation

`PaperLib.NumericalAnalysis.Quadrature.TwoPointHermite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Quadrature/TwoPointHermite.lean) · 32 public theorems · 7 definitions · 817 lines

Univariate generalized Rolle multiplicity reduction on compact intervals `[a, b]` (`a < b`) and two-point Hermite polynomial interpolation of order `s` on `[a, b]`:

1. **Generalized Rolle multiplicity reduction**: proves that any real $C^k([a, b])$ function whose roots on $[a, b]$ have total multiplicity at least $k + 1$ admits a zero of $f^{(k)}$ in $[a, b]$.
2. **Two-point Hermite cardinal polynomials and reconstruction**: constructs `Quadrature.twoPointHermite` and cardinal basis polynomials `Quadrature.hermiteCardinalLeft` ($\ell_{\mathrm{E},j}^s$) and `Quadrature.hermiteCardinalRight` ($\ell_{\mathrm{I},j}^s$) via `PaperLib.Polynomial.hermiteInterpolant`, establishing Kronecker-delta endpoint derivative conditions, degree-`≤ 2s + 1` polynomial exactness, affine pullback to `[-1, 1]`, unit-interval `[0, 1]` endpoint reflection symmetry $\ell_{\mathrm{I},j}^s(\sigma) = (-1)^j \ell_{\mathrm{E},j}^s(1 - \sigma)$, and closed-form $s = 0, 1$ cardinal polynomials.

**Main declarations**

- `Quadrature.exists_iteratedDerivWithin_eq_zero_of_multiplicity`: generalized Rolle theorem on `[a, b]` for roots with multiplicities.
- `Quadrature.twoPointNodePoly`, `Quadrature.twoPointHermitePoly`, `Quadrature.hermiteCardinalLeft`, `Quadrature.hermiteCardinalRight`, `Quadrature.twoPointHermite`: two-point Hermite node polynomial, algebraic interpolant, cardinal basis polynomials, and Banach-space Hermite interpolant.
- `Quadrature.iteratedDerivWithin_twoPointHermite_real`, `Quadrature.twoPointHermite_poly_eq`, `Quadrature.hermiteCardinalLeft_affine_symm`, `Quadrature.hermiteCardinalRight_affine_symm`, `Quadrature.hermiteCardinalRight_unit_symm`: endpoint interpolation, polynomial exactness, and affine/reflection symmetries.
- `Quadrature.hermiteCardinalLeft_zero_zero`, `Quadrature.hermiteCardinalRight_zero_zero`, `Quadrature.hermiteCardinalLeft_one_zero`, `Quadrature.hermiteCardinalLeft_one_one`: explicit $s = 0, 1$ cardinal basis polynomials on `[0, 1]`.

**Literature-linked results**

- *theorem, exact match* — Generalized Rolle multiplicity reduction, derivative matching through order s at both endpoints, uniqueness, and reproduction of polynomials of degree ≤ 2s + 1. (5 declarations; Birkhoff 1906; Stoer & Bulirsch 2002)

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Davis & Rabinowitz 1984](https://doi.org/10.1016/c2013-0-10566-1), *Methods of Numerical Integration*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Birkhoff 1906](https://doi.org/10.1090/s0002-9947-1906-1500736-1), *General mean value and remainder theorems with applications to mechanical differentiation and quadrature*


