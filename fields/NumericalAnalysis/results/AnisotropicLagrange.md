# Anisotropic Lagrange

Area `PaperLib.NumericalAnalysis.AnisotropicLagrange` of DeepMind's PaperLib: 6 modules, 533 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ApelError` | 65 | Two-Dimensional $\mathcal{Q}_k$ Interpolation, Inverse Inequalities, and Apel's Error Theorem |
| `Domain` | 196 | Planar Rectangular Domains, Partial Derivatives, and Bochner Energy Norms |
| `GlobalBasis` | 21 | Global Nodal Basis $\theta_{i,j}^{s,t}$ and Global Lagrange Interpolant $v^I$ |
| `OneDim` | 75 | One-Dimensional Equispaced Lagrange Interpolation, Inverse Inequalities, and Taylor Error Bounds |
| `PiecewiseIBP` | 58 | Piecewise Integration by Parts and Conforming $H_0^1(\Omega)$ Embedding |
| `TensorMesh` | 118 | 2D Tensor-Product Meshes on `[0, 1]²` and Conforming `Q_k` Spaces |

### Two-Dimensional $\mathcal{Q}_k$ Interpolation, Inverse Inequalities, and Apel's Error Theorem

`PaperLib.NumericalAnalysis.AnisotropicLagrange.ApelError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/AnisotropicLagrange/ApelError.lean) · 65 public theorems · 8 definitions · 1,341 lines

Two-dimensional tensor-product equispaced $\mathcal{Q}_k$ Lagrange basis and nodal interpolant on axis-aligned rectangles `[ax, bx] × [ay, by_]`, directional $C^1$ stability and Ciarlet inverse inequalities, and Apel's aspect-ratio-independent anisotropic $L^2$ and directional $H^1$ interpolation error estimates.

**Main declarations**

- Tensor-product $\mathcal{Q}_k$ basis, interpolant, and polynomial space: `rectNode`, `rectBasis`, `lagrangeInterp2D`, `evalBivariatePoly`, `IsQkOn`, `lagrangeInterp2D_eq_iterated`, `lagrangeInterp2D_eq_iterated_swap`, `lagrangeInterp2D_eq_self_of_isQkOn`, `not_isQkOn_pow_succ`.
- Pointwise $L^\infty$, directional $C^1$ stability, and 2D Ciarlet inverse inequalities: `c1Deriv2DConst`, `abs_lagrangeInterp2D_le`, `abs_partialDerivX_lagrangeInterp2D_le_of_le`, `abs_partialDerivY_lagrangeInterp2D_le_of_le`, `l2NormSqOn_partialDerivX_le_of_isQkOn`, `l2NormSqOn_partialDerivY_le_of_isQkOn`, `l2NormSqOn_partialDerivX_le_linf_of_isQkOn`, `l2NormSqOn_partialDerivY_le_linf_of_isQkOn`.
- Apel's classical anisotropic $\mathcal{Q}_k$ error theorem: `apelL2Const`, `apelH1Const`, `l2NormSqOn_sub_lagrangeInterp2D_le_sum`, `l2NormSqOn_partialDerivX_sub_lagrangeInterp2D_le_sum`, `l2NormSqOn_partialDerivY_sub_lagrangeInterp2D_le_sum`, `l2NormOn_sub_lagrangeInterp2D_le_sum`, `l2NormOn_partialDerivX_sub_lagrangeInterp2D_le_sum`, `l2NormOn_partialDerivY_sub_lagrangeInterp2D_le_sum`, `anisotropic_interpolation_error`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Roos, Stynes & Tobiska 2008](https://doi.org/10.1007/978-3-540-34467-4), *Robust Numerical Methods for Singularly Perturbed Differential Equations*; [Linß 2009](https://doi.org/10.1007/978-3-642-05134-0), *Layer-Adapted Meshes for Reaction-Convection-Diffusion Problems*; [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*; [Apel & Dobrowolski 1992](https://doi.org/10.1007/bf02320197), *Anisotropic interpolation with applications to the finite element method*; [Warburton & Hesthaven 2003](https://doi.org/10.1016/s0045-7825(03)00294-9), *On the constants in hp-finite element trace inverse inequalities*; [Dahmen, Faermann, Graham et al. 2003](https://doi.org/10.1090/s0025-5718-03-01583-7), *Inverse inequalities on non-quasi-uniform meshes and application to the mortar element method*


### Planar Rectangular Domains, Partial Derivatives, and Bochner Energy Norms

`PaperLib.NumericalAnalysis.AnisotropicLagrange.Domain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/AnisotropicLagrange/Domain.lean) · 196 public theorems · 33 definitions · 1,175 lines

Flags: 2 formalization caveats

Planar domain geometry, coordinate partial derivative calculus, piecewise-`C^1` cell extensions, and Bochner set-integral `L^2`, `H^1`, `L^\infty`, and singularly perturbed `ε`-energy norms on `ℝ × ℝ` for anisotropic Lagrange finite element methods.

**Main declarations**

- `FiniteElement.AnisotropicLagrange.unitSquareOpen`, `unitSquareClosed`, `unitSquareBoundary`, `rectSet`, `openRectSet`, `toEuc2`, `ofEuc2`, `measurePreserving_toEuc2`, `measurePreserving_ofEuc2`, `preimage_ofEuc2_openRectSet`, `preimage_ofEuc2_unitSquareOpen`
- `FiniteElement.AnisotropicLagrange.partialDerivX`, `partialDerivY`, `iteratedPartialDeriv`, `grad2D`, `laplacian2D`, `div2D`, `convectionTerm`, `HasC1ExtensionOn`, `contDiff_iteratedPartialDeriv`, `iteratedPartialDeriv_comp_swap`, `iteratedPartialDeriv_sepProd`
- `FiniteElement.AnisotropicLagrange.l2InnerOn`, `l2NormSqOn`, `l2NormOn`, `linfNormOn`, `gradInnerOn`, `h1SeminormSqOn`, `h1SeminormOn`, `energyNormSqOn`, `energyNormOn`
- `FiniteElement.AnisotropicLagrange.setIntegral_rectSet_eq_iterated`, `setIntegral_rectSet_eq_iterated_swap`, `abs_l2InnerOn_le`, `abs_gradInnerOn_le`, `l2NormOn_add_le`, `h1SeminormOn_add_le`, `energyNormOn_add_le`

**Sources**: [Roos, Stynes & Tobiska 2008](https://doi.org/10.1007/978-3-540-34467-4), *Robust Numerical Methods for Singularly Perturbed Differential Equations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Linß 2009](https://doi.org/10.1007/978-3-642-05134-0), *Layer-Adapted Meshes for Reaction-Convection-Diffusion Problems*; [Miller, O'Riordan & Shishkin 1996](https://doi.org/10.1142/2933), *Fitted Numerical Methods for Singular Perturbation Problems*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Global Nodal Basis $\theta_{i,j}^{s,t}$ and Global Lagrange Interpolant $v^I$

`PaperLib.NumericalAnalysis.AnisotropicLagrange.GlobalBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/AnisotropicLagrange/GlobalBasis.lean) · 21 public theorems · 7 definitions · 1,185 lines

Flags: 2 formalization caveats

One-dimensional and two-dimensional global cardinal nodal basis functions on a regular tensor-product mesh `T`, global Lagrange interpolation `v^I`, piecewise `\mathcal{Q}_k` reproduction, expansion of functions in `V^N` in the interior basis, and nontriviality of `V^N`.

**Main declarations**

- `FiniteElement.AnisotropicLagrange.nodeFinset`, `FiniteElement.AnisotropicLagrange.hat1D`, `FiniteElement.AnisotropicLagrange.TensorMesh.hatX`, `FiniteElement.AnisotropicLagrange.TensorMesh.hatY`, `FiniteElement.AnisotropicLagrange.TensorMesh.hat2D`, `FiniteElement.AnisotropicLagrange.TensorMesh.lagrangeInterp`, `FiniteElement.AnisotropicLagrange.TensorMesh.lagrangeInterp_eq_explicit_sums`, `FiniteElement.AnisotropicLagrange.TensorMesh.lagrangeInterp_eq_on_rect`, `FiniteElement.AnisotropicLagrange.TensorMesh.lagrangeInterp_eq_self_of_isPiecewiseQk`, `FiniteElement.AnisotropicLagrange.TensorMesh.eq_sum_interior_hat2D_of_memFiniteElementSpace`, `FiniteElement.AnisotropicLagrange.TensorMesh.exists_memFiniteElementSpace_nonzero`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Roos, Stynes & Tobiska 2008](https://doi.org/10.1007/978-3-540-34467-4), *Robust Numerical Methods for Singularly Perturbed Differential Equations*; [Linß 2009](https://doi.org/10.1007/978-3-642-05134-0), *Layer-Adapted Meshes for Reaction-Convection-Diffusion Problems*; [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*


### One-Dimensional Equispaced Lagrange Interpolation, Inverse Inequalities, and Taylor Error Bounds

`PaperLib.NumericalAnalysis.AnisotropicLagrange.OneDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/AnisotropicLagrange/OneDim.lean) · 75 public theorems · 18 definitions · 1,053 lines

Flags: 3 formalization caveats

Reusable 1D Lagrange finite element infrastructure on `[a, b]` for degree `k : ℕ` equispaced bases:

1. Interval $L^2$, $L^\infty$, and $H^1$ seminorms, affine rescaling, and the 1D Agmon inequality.
2. Equispaced degree-$k$ Lagrange basis and nodal interpolant on `[a, b]`, partition of unity for all `k : ℕ`, affine covariance, reflection symmetry (`1 ≤ k`), and polynomial reproduction.
3. Explicit positive $k$-only reference bounds, scale-free $C^1$ derivative stability, and nodal $L^\infty$ and $L^2$ Ciarlet–Markov inverse inequalities.
4. Taylor $L^2$ and $H^1$ interpolation error bounds ($1 \le m \le k + 1$) and quadratic witness.

**Main declarations**

- Seminorms and Agmon inequality: `l2NormSq1D`, `l2Norm1D`, `linfNorm1D`, `h1SeminormSq1D`, `l2NormSq1D_comp_affine`, `l2NormSq1D_deriv_comp_affine`, `sq_abs_le_l2NormSq1D_add_deriv`.
- Equispaced Lagrange basis and interpolant: `refNode`, `localNode`, `refBasisPoly`, `refBasis`, `scaledBasis`, `lagrangeInterp1D`, `sum_refBasis_eq_one`, `sum_scaledBasis_eq_one`, `lagrangeInterp1D_comp_affine`, `lagrangeInterp1D_comp_sub`, `lagrangeInterp1D_eval_poly`.
- Stability and inverse bounds: `refBasisLinfConst`, `refBasisDerivLinfConst`, `ciarletInv1DConst`, `abs_scaledBasis_le`, `abs_deriv_scaledBasis_le`, `abs_lagrangeInterp1D_le`, `abs_deriv_lagrangeInterp1D_le_of_deriv_le`, `l2NormSq1D_deriv_lagrangeInterp1D_le_linf`, `l2NormSq1D_deriv_lagrangeInterp1D_le_l2NormSq1D`.
- Taylor error bounds and witness: `lagrangeL2Const1D`, `lagrangeH1Const1D`, `l2NormSq1D_sub_lagrangeInterp1D_le`, `l2NormSq1D_deriv_sub_lagrangeInterp1D_le`, `l2NormSq1D_quad_sub_lagrangeInterp1D_one`, `l2NormSq1D_quad_sub_lagrangeInterp1D_one_pos`.

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Agmon 2010](https://doi.org/10.1090/chel/369), *Lectures on Elliptic Boundary Value Problems*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Apel 1999](https://openalex.org/W7017259226), *Anisotropic Finite Elements: Local Estimates and Applications*; [Warburton & Hesthaven 2003](https://doi.org/10.1016/s0045-7825(03)00294-9), *On the constants in hp-finite element trace inverse inequalities*; [Dahmen, Faermann, Graham et al. 2003](https://doi.org/10.1090/s0025-5718-03-01583-7), *Inverse inequalities on non-quasi-uniform meshes and application to the mortar element method*; [Quarteroni, Sacco & Saleri 2006](https://doi.org/10.1007/b98885), *Numerical Mathematics*


### Piecewise Integration by Parts and Conforming $H_0^1(\Omega)$ Embedding

`PaperLib.NumericalAnalysis.AnisotropicLagrange.PiecewiseIBP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/AnisotropicLagrange/PiecewiseIBP.lean) · 58 public theorems · 8 definitions · 1,469 lines

Cellwise and global two-dimensional integration by parts on a regular tensor-product mesh `T`, discrete Green and convective skew-symmetry identities, weak Fréchet derivative identification on `unitSquareOpenBox`, conforming embedding of `T.finiteElementSubmodule k` into `TauCeti.W1p0 volume unitSquareOpenBox 2`, whole-space zero-extension regularity, and directional Poincaré inequalities on both `W_0^{1,2}((0, 1)^2)` and piecewise-`C^1` functions vanishing on `unitSquareBoundary`.

**Main declarations**

- Cellwise and global 2D integration by parts: `setIntegral_rectSet_partialDerivX_eq_sub`, `setIntegral_rectSet_partialDerivY_eq_sub`, `setIntegral_rect_partialDerivX_eq_sub`, `setIntegral_rect_partialDerivY_eq_sub`, `setIntegral_unitSquareOpen_partialDerivX`, `setIntegral_unitSquareOpen_partialDerivY`, `setIntegral_unitSquareOpen_partialDerivX_eq_sub`, `setIntegral_unitSquareOpen_partialDerivY_eq_sub`, `l2Inner_partialDerivX_eq_neg`, `l2Inner_partialDerivY_eq_neg`.
- Discrete Green and convective integration by parts: `l2Inner_neg_laplacian2D_eq_gradInner`, `l2Inner_reactionDiffusion_eq`, `l2Inner_convectionTerm_eq_neg`, `l2Inner_convectionTerm_self_eq`, `setIntegral_unitSquareOpen_mul_partialDerivX_eq_neg`, `setIntegral_unitSquareOpen_mul_partialDerivX_self_eq`.
- Weak derivative identification and conforming $H_0^1((0, 1)^2)$ embedding: `unitSquareOpenBox`, `hasWeakFDerivOn_piecewiseC1`, `piecewiseC1ToW1p`, `value_piecewiseC1ToW1p_ae`, `gradient_piecewiseC1ToW1p_ae`, `norm_value_piecewiseC1ToW1p_sq`, `norm_gradient_piecewiseC1ToW1p_sq`, `piecewiseC1ToW1p_mem_w1p0Submodule`, `finiteElementToW1p0`, `finiteElementToW1p0_eq_iff`, `TensorMesh.zeroExtendedFiniteElementSubmodule`, `zeroExtendedFiniteElementToW1p0`, `zeroExtendedFiniteElementToW1p0_injective`, `exists_zeroExtendedFiniteElement_pos_w1p0_norm`, `continuous_indicator_unitSquareClosed`, `hasWeakFDerivOn_top_indicator_piecewiseC1`.
- Directional Poincaré inequalities and Lax–Milgram coercivity: `norm_value_w1p0_sq_le_half_integral_gradient_coord_sq`, `norm_value_w1p0_sq_le_half_norm_gradient_sq`, `w1p0_coercivity_le`, `l2NormSq_le_half_l2NormSq_partialDerivX`, `l2NormSq_le_half_l2NormSq_partialDerivY`, `l2NormSq_le_half_h1SeminormSq`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Roos, Stynes & Tobiska 2008](https://doi.org/10.1007/978-3-540-34467-4), *Robust Numerical Methods for Singularly Perturbed Differential Equations*


### 2D Tensor-Product Meshes on `[0, 1]²` and Conforming `Q_k` Spaces

`PaperLib.NumericalAnalysis.AnisotropicLagrange.TensorMesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/AnisotropicLagrange/TensorMesh.lean) · 118 public theorems · 20 definitions · 1,091 lines

Flags: 3 formalization caveats

Two-dimensional `N × N` tensor-product meshes on `[0, 1]²`, cellwise Bochner set-integral splittings, piecewise continuous / `C^1` / `Q_k` spaces, and the homogeneous Dirichlet conforming finite element space `V^N`. (The global nodal basis and global Lagrange interpolant `v^I` live in `PaperLib.NumericalAnalysis.AnisotropicLagrange.GlobalBasis`.)

**Main declarations**

- `FiniteElement.AnisotropicLagrange.TensorMesh`, `TensorMesh.hx`, `TensorMesh.hy`, `TensorMesh.subnodeX`, `TensorMesh.subnodeY`, `TensorMesh.rect`, `TensorMesh.openRect`, `TensorMesh.subRect`, `TensorMesh.swap`, `TensorMesh.reflectXMesh`, `TensorMesh.reflectYMesh`, `TensorMesh.IsRegular`, `TensorMesh.uniformMesh`, `TensorMesh.isRegular_uniformMesh`.
- Cellwise and strip set-integral splitting: `TensorMesh.IsRegular.subRect_eq_biUnion_rect`, `TensorMesh.IsRegular.unitSquareClosed_eq_biUnion_rect`, `TensorMesh.IsRegular.aeDisjoint_rect`, `TensorMesh.IsRegular.setIntegral_subRect_eq_sum`, `TensorMesh.IsRegular.l2InnerOn_subRect_eq_sum`, `TensorMesh.IsRegular.l2NormSqOn_subRect_eq_sum`, `TensorMesh.IsRegular.h1SeminormSqOn_subRect_eq_sum`, `TensorMesh.IsRegular.energyNormSqOn_subRect_eq_sum`, `TensorMesh.IsRegular.setIntegral_unitSquareOpen_eq_sum`, `TensorMesh.IsRegular.l2Inner_eq_sum_cells`, `TensorMesh.IsRegular.l2NormSq_eq_sum_cells`, `TensorMesh.IsRegular.h1SeminormSq_eq_sum_cells`, `TensorMesh.IsRegular.energyNormSq_eq_sum_cells`, `TensorMesh.IsRegular.l2NormSq_eq_subRect_add_compl`, `TensorMesh.IsRegular.setIntegral_unitSquareOpen_eq_stripX_split`, `TensorMesh.IsRegular.setIntegral_unitSquareOpen_eq_corner_split`, `TensorMesh.IsRegular.setIntegral_unitSquareOpen_eq_four_stripsX`.
- Piecewise spaces and `V^N`: `VanishesOnBoundary`, `TensorMesh.IsPiecewiseContinuous`, `TensorMesh.IsPiecewiseC1`, `MemPolyQkOn`, `TensorMesh.IsPiecewiseQk`, `TensorMesh.MemFiniteElementSpace`, `TensorMesh.finiteElementSubmodule`, `TensorMesh.energyNorm_add_le_of_isPiecewiseC1`.

**Sources**: [Roos, Stynes & Tobiska 2008](https://doi.org/10.1007/978-3-540-34467-4), *Robust Numerical Methods for Singularly Perturbed Differential Equations*; [Linß 2009](https://doi.org/10.1007/978-3-642-05134-0), *Layer-Adapted Meshes for Reaction-Convection-Diffusion Problems*; [Miller, O'Riordan & Shishkin 1996](https://doi.org/10.1142/2933), *Fitted Numerical Methods for Singular Perturbation Problems*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*


