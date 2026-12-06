# Deep Operator

Area `PaperLib.NumericalAnalysis.DeepOperator` of DeepMind's PaperLib: 8 modules, 213 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryEnforcement` | 46 | Hard-Constraint Boundary Lifting and Poisson Cutoff Functions for Operator Learning |
| `Defs` | 88 | Deep Operator Networks: Sensor Encoders, Uniform MLPs, and Smooth Realizations |
| `PhysicsInformed` | 35 | Physics-Informed Deep Operator Networks and Relative $\ell^2$ Error Bridges |
| `RectDomainApproximation` | 8 | Rectangular Domain DeepONet Approximation and Sharpness Witnesses |
| `SmoothRectApproximation` | 4 | Smooth Rectangular DeepONet Approximation (`C^{1,1}` and `C^{0,1}`) |
| `SmoothRectClosure` | 3 | Smooth Rectangular Ridge Closure and Single-Hidden-Layer Derivative Approximation |
| `SmoothRectPolynomial` | 4 | Bivariate Polynomial FTC $C^{1,1}$ and $C^{0,1}$ Density on Rectangles |
| `UniversalApproximation` | 25 | Universal Approximation Theorems for Deep Operator Networks |

### Hard-Constraint Boundary Lifting and Poisson Cutoff Functions for Operator Learning

`PaperLib.NumericalAnalysis.DeepOperator.BoundaryEnforcement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DeepOperator/BoundaryEnforcement.lean) · 46 public theorems · 6 definitions · 711 lines

Flags: 1 formalization caveat

This module develops reusable infrastructure for exact Dirichlet boundary-condition enforcement in learned operators (such as hard-constrained DeepONet architectures) together with classical maximum-principle positivity and interior-supremum attainment for normalized Poisson cutoff functions on `EuclideanSpace ℝ (Fin d)`:

1. **Hard-constraint boundary lifting (`DeepOperator.hardConstrainedOp`)**: given a boundary extension operator `h : G → E → F`, a scalar cutoff `l : E → ℝ`, and a learned residual operator `op : G → E → F`, the lifted operator `hardConstrainedOp h l op g x = h g x + l x • op g x` matches `h g` identically wherever `l` vanishes, deviates strictly wherever `l x ≠ 0` and `op g x ≠ 0` in a torsion-free `ℝ`-module, and preserves `ContinuousOn`, `DifferentiableOn`, `Differentiable`, `ContDiffOn`, and `ContDiff` regularity.
2. **Classical `C²` Poisson cutoff strict positivity (`DeepOperator.pos_on_of_neg_laplacian_pos`)**: for any open bounded domain `Ω ⊆ EuclideanSpace ℝ (Fin d)` and any scalar field `u : EuclideanSpace ℝ (Fin d) → ℝ` continuous on `closure Ω`, `C²` on `Ω`, vanishing on `frontier Ω`, and satisfying `0 < -Δ u x` throughout `Ω`, compactness of `closure Ω` combined with the interior second-derivative test (`0 ≤ ∂_i (∂_i u) x` at any local minimum, summed via `PaperLib.Analysis.PDE.laplacian_eq_sum_partialDeriv_of_contDiffAt`) yields `0 < u x` for all `x ∈ Ω`.
3. **Normalized cutoff (`DeepOperator.normalizedCutoff`) and interior `= 1` attainment**: normalizing a positive interior cutoff `u` by `M := sSup (u '' closure Ω)` produces `normalizedCutoff Ω u x = u x / M` with strictly positive denominator `0 < M`, interior bounds `0 < normalizedCutoff Ω u x ≤ 1`, zero trace on `frontier Ω`, and **interior attainment** `∃ x_* ∈ Ω, normalizedCutoff Ω u x_* = 1` (so the strict inequality `normalizedCutoff Ω u x < 1` cannot hold everywhere on `Ω`).
4. **Concrete 2D polynomial Poisson cutoff witness (`DeepOperator.unitSquareBubble`)**: on the open unit square `symmUnitSquare = (-1, 1)² ⊆ EuclideanSpace ℝ (Fin 2)`, the biquadratic bubble `unitSquareBubble x = (1 - (x 0) ^ 2) * (1 - (x 1) ^ 2)` satisfies `-Δ unitSquareBubble x = 2 * ((1 - (x 0) ^ 2) + (1 - (x 1) ^ 2)) > 0` on `symmUnitSquare`, vanishes on `frontier symmUnitSquare`, has supremum `1` on `closure symmUnitSquare`, attains `normalizedCutoff symmUnitSquare unitSquareBubble 0 = 1` at the origin, and enforces exact Dirichlet boundary values under `hardConstrainedOp`.

**Main declarations**

- **Hard-constraint boundary lifting**: `DeepOperator.hardConstrainedOp`, `DeepOperator.hardConstrainedOp_def`, `DeepOperator.hardConstrainedOp_apply`, `DeepOperator.hardConstrainedOp_eq_of_eq_zero`, `DeepOperator.hardConstrainedOp_eq_of_frontier`, `DeepOperator.hardConstrainedOp_ne_of_ne_zero`, `DeepOperator.continuousOn_hardConstrainedOp`, `DeepOperator.contDiffOn_hardConstrainedOp`, `DeepOperator.contDiff_hardConstrainedOp`, `DeepOperator.differentiableOn_hardConstrainedOp`, `DeepOperator.differentiable_hardConstrainedOp`.
- **Classical `C²` Poisson cutoff strict positivity**: `DeepOperator.partialDeriv_self_nonneg_of_isLocalMin`, `DeepOperator.pos_on_of_neg_laplacian_pos`, `DeepOperator.not_forall_pos_of_zero_cutoff`.
- **Normalized cutoff and interior `= 1` attainment**: `DeepOperator.normalizedCutoff`, `DeepOperator.normalizedCutoff_def`, `DeepOperator.normalizedCutoff_apply`, `DeepOperator.continuousOn_normalizedCutoff`, `DeepOperator.contDiffOn_normalizedCutoff`, `DeepOperator.differentiableOn_normalizedCutoff`, `DeepOperator.sSup_image_closure_pos`, `DeepOperator.normalizedCutoff_pos_and_le_one`, `DeepOperator.normalizedCutoff_nonneg_and_le_one_closure`, `DeepOperator.normalizedCutoff_eq_zero_of_mem_frontier`, `DeepOperator.exists_normalizedCutoff_eq_one`, `DeepOperator.not_forall_normalizedCutoff_lt_one`, `DeepOperator.normalizedCutoff_pos_and_le_one_of_neg_laplacian_pos`, `DeepOperator.exists_normalizedCutoff_eq_one_of_neg_laplacian_pos`, `DeepOperator.hardConstrainedOp_normalizedCutoff_eq_of_frontier`.
- **Concrete 2D polynomial Poisson cutoff witness**: `DeepOperator.symmUnitSquare`, `DeepOperator.isOpen_symmUnitSquare`, `DeepOperator.mem_symmUnitSquare_zero`, `DeepOperator.nonempty_symmUnitSquare`, `DeepOperator.isBounded_symmUnitSquare`, `DeepOperator.closure_symmUnitSquare`, `DeepOperator.unitSquareBubble`, `DeepOperator.contDiff_unitSquareBubble`, `DeepOperator.laplacian_unitSquareBubble`, `DeepOperator.neg_laplacian_unitSquareBubble`, `DeepOperator.neg_laplacian_unitSquareBubble_pos`, `DeepOperator.unitSquareBubble_eq_zero_of_mem_frontier`, `DeepOperator.unitSquareBubble_pos_on_symmUnitSquare`, `DeepOperator.sSup_unitSquareBubble_closure`, `DeepOperator.normalizedCutoff_unitSquareBubble_eq`, `DeepOperator.normalizedCutoff_unitSquareBubble_zero`, `DeepOperator.hardConstrainedOp_unitSquareBubble_eq_of_frontier`.

**Literature-linked results**

- *theorem, close match* — Exact boundary satisfaction of hard-constrained operators via smooth cutoff/bubble functions. (3 declarations; Lagaris, Likas & Fotiadis 1998; Gilbarg & Trudinger 2001)

**Sources**: [Gilbarg & Trudinger 2001](https://doi.org/10.1007/978-3-642-61798-0), *Elliptic Partial Differential Equations of Second Order*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Lagaris, Likas & Fotiadis 1998](https://doi.org/10.1109/72.712178), *Artificial neural networks for solving ordinary and partial differential equations*


### Deep Operator Networks: Sensor Encoders, Uniform MLPs, and Smooth Realizations

`PaperLib.NumericalAnalysis.DeepOperator.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DeepOperator/Defs.lean) · 88 public theorems · 20 definitions · 950 lines

This module develops foundational domain-agnostic infrastructure for Deep Operator Networks (DeepONets) on top of `PaperLib.NumericalAnalysis.NeuralNetwork.Defs` and `PaperLib.NumericalAnalysis.NeuralNetwork.PhysicsInformed`:

1. **Sensor evaluation encoders (`sensorEncode`, `scalarSensorEncode`)**: flatten evaluations of a vector-valued field `g : EuclideanSpace ℝ (Fin d) → EuclideanSpace ℝ (Fin m)` across `N` prescribed sensor locations in `EuclideanSpace ℝ (Fin d)` into `Fin (N * m) → ℝ` via `finProdFinEquiv : Fin N × Fin m ≃ Fin (N * m)`, establishing linearity, squared Euclidean norm preservation across sensors, kernel characterization (`sensorEncode sensors g = 0 ↔ ∀ k, g (sensors k) = 0`), and compatibility with scalar sensor evaluation (`m = 1`).
2. **Node-layer depth, uniform-width MLPs, and exact parameter-count laws**: define the total node-layer depth `nodeDepth Φ = Φ.dims.length` (`= Φ.hiddenLength + 2`) alongside the canonical uniform-width multi-layer perceptron `uniformMLP inDim width outDim hiddenLayers`, proving its structural invariants, exact hidden-layer parameter-count formula `width * (inDim + 1) + h * (width * (width + 1)) + outDim * (width + 1)`, invariance across arbitrary networks with uniform hidden widths, and the `2 * (width * (width + 1))` discrepancy between node-layer depth and hidden-layer count conventions.
3. **Scalar and vector-valued DeepONets (`DeepONet`)**: bundle dimension-compatible branch and trunk `NeuralNetwork.ANN` subnetworks with latent width `latentPerCoord` per output coordinate, defining the block inner-product readout `DeepONet.eval` into `EuclideanSpace ℝ (Fin outDim)` and scalar readout `DeepONet.evalScalar` (`outDim = 1`), proving coincidence of the scalar full dot product with coordinate `0` of the block readout, continuity, spatial and joint `ContDiff ℝ k` smoothness (including `ContDiff ℝ ⊤` for `Real.tanh`), uniform-width parameter counts, and concrete non-degenerate two-dimensional witnesses.

**Main declarations**

- **Sensor evaluation encoders**: `DeepOperator.sensorEncode`, `DeepOperator.sensorEncode_eq_zero_iff`, `DeepOperator.sensorEncode_norm_sq`, `DeepOperator.scalarSensorEncode`, `DeepOperator.scalarSensorEncode_eq_zero_iff`, `DeepOperator.castVec_sensorEncode_one`.
- **Node-layer depth and uniform-width MLPs**: `DeepOperator.nodeDepth`, `DeepOperator.nodeDepth_eq_hiddenLength_add_two`, `DeepOperator.dims_eq_inDim_cons_hiddenDim_append`, `DeepOperator.uniformMLPChain`, `DeepOperator.uniformMLP`, `DeepOperator.uniformMLP_length`, `DeepOperator.uniformMLP_hiddenLength`, `DeepOperator.uniformMLP_dims`, `DeepOperator.uniformMLP_hasPosDims`, `DeepOperator.uniformMLP_paramCount_succ`, `DeepOperator.uniformMLP_paramCount_of_three_le_nodeDepth`, `DeepOperator.uniformMLP_paramCount_hidden_eq_nodeDepth_add`, `DeepOperator.paramCount_eq_of_hiddenDim_replicate`, `DeepOperator.paramCount_eq_of_nodeDepth`.
- **Scalar and vector-valued DeepONets**: `DeepOperator.DeepONet`, `DeepOperator.DeepONet.paramCount`, `DeepOperator.DeepONet.uniform`, `DeepOperator.DeepONet.paramCount_uniform`, `DeepOperator.DeepONet.paramCount_of_hiddenDim_replicate`, `DeepOperator.DeepONet.branchEval`, `DeepOperator.DeepONet.trunkEval`, `DeepOperator.DeepONet.evalCoord`, `DeepOperator.DeepONet.eval`, `DeepOperator.DeepONet.evalScalar`, `DeepOperator.DeepONet.evalScalar_eq_eval_zero`, `DeepOperator.DeepONet.continuous_eval`, `DeepOperator.DeepONet.contDiff_eval`, `DeepOperator.DeepONet.contDiff_eval_uncurry`, `DeepOperator.DeepONet.contDiff_eval_tanh`, `DeepOperator.DeepONet.contDiff_evalScalar`.
- **Non-vacuity and architectural witnesses**: `DeepOperator.exists_nontrivial_deepONet`, `DeepOperator.exists_deepONet_nonconst_eval`, `DeepOperator.exists_uniform_deepONet_paramCount`.

**Literature-linked results**

- *theorem, exact match* — Continuity and C^k smoothness of DeepONet realizations under smooth activations such as tanh. (4 declarations; Lu, Jin, Pang et al. 2021; Chen & Chen 1995)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Lu, Jin, Pang et al. 2021](https://doi.org/10.1038/s42256-021-00302-5), *Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators*; [Chen & Chen 1995](https://doi.org/10.1109/72.392253), *Universal approximation to nonlinear operators by neural networks with arbitrary activation functions and its application to dynamical systems*


### Physics-Informed Deep Operator Networks and Relative $\ell^2$ Error Bridges

`PaperLib.NumericalAnalysis.DeepOperator.PhysicsInformed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DeepOperator/PhysicsInformed.lean) · 35 public theorems · 8 definitions · 673 lines

This module develops $(1 + 1)$-dimensional spatiotemporal scalar evaluation, physics-informed collocation-data loss functionals, and discrete relative $\ell^2$ error bridges for `DeepOperator.DeepONet` (`PaperLib.NumericalAnalysis.DeepOperator.Defs`), building on `PaperLib.NumericalAnalysis.NeuralNetwork.PhysicsInformed` and `PaperLib.NumericalAnalysis.Approximation.RelativeL2Error`:

1. **Spatiotemporal scalar readout (`DeepONet.evalScalarSpaceTime`)**: specialization of `DeepONet.evalScalar` at `trunkInDim = 2` to `(x, t) : ℝ × ℝ` via `WithLp.toLp 2 ![x, t]`, with decoupled query-space `ContDiff ℝ k` and `C^∞` (`Real.tanh`) smoothness for arbitrary encoded branch vectors `g_enc : Fin branchInDim → ℝ` and joint continuity in `(g_enc, (x, t))`.
2. **Physics-informed operator-learning loss functionals (`piDeepONetPhysicalLoss`, `piDeepONetTotalLoss`, `DeepONet.physicalLoss`, `DeepONet.totalLoss`)**: unweighted physical collocation loss `L_phy = L_res + L_ic + L_bc` and observational data-augmented total loss `L = L_phy + L_data`, nonnegativity, guarded exact-zero characterizations on nonempty grids, empty-grid totalization laws, and global `IsMinOn` optimality.
3. **Relative $\ell^2$ error bridges**: exact algebraic identities linking `dataLoss`, `NumericalAnalysis.rootMeanSquareError`, `NumericalAnalysis.l2GridNorm`, and `NumericalAnalysis.relativeL2Error`, yielding the upper bound `relativeL2Error ≤ √(piDeepONetTotalLoss * |ι_d|) / l2GridNorm`.
4. **Non-vacuity and sharpness witnesses**: joint exact/perturbed spatiotemporal `DeepONet` minimizer witness and a `C^∞` nonconstant spatiotemporal witness driven by sensor encoding of a discontinuous step function.

**Main declarations**

- **Spatiotemporal scalar evaluation**: `DeepOperator.DeepONet.evalScalarSpaceTime`, `DeepOperator.DeepONet.contDiff_evalScalarSpaceTime`, `DeepOperator.DeepONet.contDiff_evalScalarSpaceTime_left`, `DeepOperator.DeepONet.contDiff_evalScalarSpaceTime_right`, `DeepOperator.DeepONet.contDiff_evalScalarSpaceTime_tanh`, `DeepOperator.DeepONet.continuous_evalScalarSpaceTime`, `DeepOperator.DeepONet.continuous_evalScalarSpaceTime_uncurry`.
- **Physics-informed loss functionals**: `DeepOperator.piDeepONetPhysicalLoss`, `DeepOperator.piDeepONetTotalLoss`, `DeepOperator.piDeepONetPhysicalLoss_eq_pinnLoss_add_bc`, `DeepOperator.piDeepONetPhysicalLoss_nonneg`, `DeepOperator.piDeepONetTotalLoss_nonneg`, `DeepOperator.dataLoss_le_piDeepONetTotalLoss`, `DeepOperator.piDeepONetPhysicalLoss_of_isEmpty`, `DeepOperator.piDeepONetTotalLoss_of_isEmpty_data`, `DeepOperator.piDeepONetPhysicalLoss_eq_zero_of_exact`, `DeepOperator.piDeepONetTotalLoss_eq_zero_of_exact`, `DeepOperator.isMinOn_piDeepONetPhysicalLoss_of_exact`, `DeepOperator.isMinOn_piDeepONetTotalLoss_of_exact`, `DeepOperator.piDeepONetPhysicalLoss_eq_zero_iff`, `DeepOperator.piDeepONetTotalLoss_eq_zero_iff`, `DeepOperator.DeepONet.physicalLoss`, `DeepOperator.DeepONet.totalLoss`, `DeepOperator.DeepONet.isMinOn_totalLoss_of_exact`.
- **Relative $\ell^2$ error bridges and witnesses**: `DeepOperator.dataLoss_eq_rootMeanSquareError_sq`, `DeepOperator.dataLoss_mul_card_eq_l2GridNorm_sq`, `DeepOperator.dataLoss_mul_card_eq_relativeL2Error_sq_mul`, `DeepOperator.dataLoss_comp_mul_card_eq_relativeL2Error_sq_mul`, `DeepOperator.relativeL2Error_eq_sqrt_dataLoss_mul_card_div`, `DeepOperator.relativeL2Error_le_sqrt_piDeepONetTotalLoss_mul_card_div`, `DeepOperator.exists_exact_and_perturbed_piDeepONetTotalLoss`, `DeepOperator.exists_smooth_evalScalarSpaceTime_of_discontinuous_step`.

**Literature-linked results**

- *theorem, close match* — Zero-loss characterization for exact solutions and relative l² grid-error bound from the PI-DeepONet total loss. (3 declarations; Wang, Wang & Perdikaris 2021; Raissi, Perdikaris & Karniadakis 2018)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Wang, Wang & Perdikaris 2021](https://doi.org/10.48550/arxiv.2103.10974), *Learning the solution operator of parametric partial differential equations with physics-informed DeepONets*; [Raissi, Perdikaris & Karniadakis 2018](https://doi.org/10.1016/j.jcp.2018.10.045), *Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations*; [Lu, Jin, Pang et al. 2021](https://doi.org/10.1038/s42256-021-00302-5), *Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators*


### Rectangular Domain DeepONet Approximation and Sharpness Witnesses

`PaperLib.NumericalAnalysis.DeepOperator.RectDomainApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DeepOperator/RectDomainApproximation.lean) · 8 public theorems · 1 definitions · 318 lines

This module provides rectangular domain helpers and `ContinuousOn` DeepONet approximation wrappers on top of `PaperLib.NumericalAnalysis.DeepOperator.UniversalApproximation` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Hyperbolic tangent non-polynomiality (`DeepOperator.not_isPolynomialFun_tanh`)** and compact rectangles (`DeepOperator.rectBox`): `Real.tanh` is bounded and non-constant, hence not an algebraic polynomial.
2. **`ContinuousOn` DeepONet Universal Approximation**: (`DeepOperator.exists_deepONet_approx_compactOn`) for nonempty compact $X \subseteq \mathbb{R}^{d_x}$, compact $Y \subseteq \mathbb{R}^{d_y}$, compact $\mathcal{U} \subseteq C(X, \mathbb{R}^{d_u})$, operator $\mathcal{G} : C(X, \mathbb{R}^{d_u}) \to C(Y, \mathbb{R}^{d_v})$ continuous on $\mathcal{U}$, and continuous non-polynomial activation $\sigma : \mathbb{R} \to \mathbb{R}$, any accuracy $\varepsilon > 0$ is uniformly achieved for all $m \ge m^* \ge 1$ sensors and all $p \ge p^* \ge 1$ latent channels by a `DeepONet (m * d_u) d_y d_v p`.
3. **Base-case and sharpness witnesses**: exact constant-operator realization with positive branch/trunk dimensions (`DeepOperator.exists_deepONet_const_approx`) and failure of polynomial-activation DeepONets on monomial operators (`DeepOperator.not_exists_deepONet_polynomial_approx`).

**Main declarations**

- `DeepOperator.not_isPolynomialFun_tanh`
- `DeepOperator.rectBox`, `DeepOperator.rectBox_def`, `DeepOperator.mem_rectBox_iff`, `DeepOperator.isCompact_rectBox`, `DeepOperator.nonempty_rectBox`
- `DeepOperator.exists_deepONet_approx_compactOn`
- `DeepOperator.exists_deepONet_const_approx`
- `DeepOperator.not_exists_deepONet_polynomial_approx`

**Literature-linked results**

- *theorem, exact match* — Non-polynomiality of tanh, uniform DeepONet approximation on compact rectangles, and failure for polynomial activations. (3 declarations; Chen & Chen 1995; Lu, Jin, Pang et al. 2021; Pinkus 1999)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Lu, Jin, Pang et al. 2021](https://doi.org/10.1038/s42256-021-00302-5), *Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators*; [Chen & Chen 1995](https://doi.org/10.1109/72.392253), *Universal approximation to nonlinear operators by neural networks with arbitrary activation functions and its application to dynamical systems*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*


### Smooth Rectangular DeepONet Approximation (`C^{1,1}` and `C^{0,1}`)

`PaperLib.NumericalAnalysis.DeepOperator.SmoothRectApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DeepOperator/SmoothRectApproximation.lean) · 4 public theorems · 5 definitions · 1,435 lines

This module lifts the rectangular single-hidden-layer $C^{1,1}$ and $C^{0,1}$ theorems of `PaperLib.NumericalAnalysis.DeepOperator.SmoothRectPolynomial` to full Deep Operator Networks (`DeepOperator.DeepONet`) via a continuous sensor partition of unity on compact function sets:

1. **`DeepOperator.exists_deepONet_c11_approx_compact`**: simultaneous uniform approximation of $(G(u), \partial_x G(u), \partial_\nu G(u), \partial_\nu \partial_x G(u), \partial_x \partial_\nu G(u))$ on compact `U ⊆ C(X, ℝ^{d_u})` and `rectBox a b c d` (`a < b`, `c < d`).
2. **`DeepOperator.exists_deepONet_c01_approx_compact`**: simultaneous uniform approximation of $(G(u), \partial_\nu G(u))$ on compact `U` and `rectBox a b c d` without needing $\partial_x$ or $\partial_{x\nu}$ hypotheses.
3. **Witnesses (`DeepOperator.exists_deepONet_c11_bilinear_witness`, `DeepOperator.not_exists_deepONet_c11_affine_approx`)**: an explicit `p = 1` bilinear `Real.tanh` DeepONet witness with nonzero mixed derivative and failure of affine-activation single-hidden-layer DeepONets on `(x, ν) ↦ x * ν`.

**Main declarations**

- `DeepOperator.exists_deepONet_c11_approx_compact`
- `DeepOperator.exists_deepONet_c01_approx_compact`
- `DeepOperator.exists_deepONet_c11_bilinear_witness`
- `DeepOperator.not_exists_deepONet_c11_affine_approx`

**Literature-linked results**

- *theorem, close match* — C^{1,1} and C^{0,1} uniform operator approximation by DeepONets on compact rectangles. (4 declarations; Chen & Chen 1995; Lanthaler, Mishra & Karniadakis 2022; Pinkus 1999)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Chen & Chen 1995](https://doi.org/10.1109/72.392253), *Universal approximation to nonlinear operators by neural networks with arbitrary activation functions and its application to dynamical systems*; [Lanthaler, Mishra & Karniadakis 2022](https://doi.org/10.1093/imatrm/tnac001), *Error estimates for DeepONets: a deep learning framework in infinite dimensions*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*


### Smooth Rectangular Ridge Closure and Single-Hidden-Layer Derivative Approximation

`PaperLib.NumericalAnalysis.DeepOperator.SmoothRectClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DeepOperator/SmoothRectClosure.lean) · 3 public theorems · 3 definitions · 889 lines

This module proves bivariate polynomial density in the $C^{1,1}([a, b] \times [c, d])$ closure of zero-outer-bias single-hidden-layer neural networks (`DeepOperator.C11Closure2D`) under any smooth non-polynomial activation $\sigma : \mathbb{R} \to \mathbb{R}$.

**Main declarations**

- `DeepOperator.C11Closure2D`, `DeepOperator.C11Closure2D_def`
- `DeepOperator.polynomial_c11_mem`
- `DeepOperator.exists_singleHiddenLayerZeroBias_c11_poly_approx`

**Literature-linked results**

- *theorem, exact match* — Pinkus-style differentiation-with-respect-to-weights proof that all bivariate polynomials lie in the C^{1,1} closure of shallow neural networks. (2 declarations; Pinkus 1999)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*


### Bivariate Polynomial FTC $C^{1,1}$ and $C^{0,1}$ Density on Rectangles

`PaperLib.NumericalAnalysis.DeepOperator.SmoothRectPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DeepOperator/SmoothRectPolynomial.lean) · 4 public theorems · 1 definitions · 1,089 lines

This module proves simultaneous uniform approximation on compact rectangles `[a, b] × [c, d]` by bivariate polynomials (`DeepOperator.exists_bivariatePoly_c11_approx`, `DeepOperator.exists_bivariatePoly_c01_approx`) and by zero-outer-bias single-hidden-layer neural networks (`DeepOperator.exists_singleHiddenLayerZeroBias_c11_approx_rect`, `DeepOperator.exists_singleHiddenLayerZeroBias_c01_approx_rect`).

**Main declarations**

- `DeepOperator.exists_bivariatePoly_c11_approx`
- `DeepOperator.exists_bivariatePoly_c01_approx`
- `DeepOperator.exists_singleHiddenLayerZeroBias_c11_approx_rect`
- `DeepOperator.exists_singleHiddenLayerZeroBias_c01_approx_rect`

**Literature-linked results**

- *theorem, exact match* — Bivariate polynomial and single-hidden-layer neural network density in C^{1,1} and C^{0,1} on compact rectangles. (4 declarations; DeVore & Lorentz 1993; Pinkus 1999)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Trefethen 2019](https://doi.org/10.1137/1.9781611975949), *Approximation Theory and Approximation Practice, Extended Edition*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*


### Universal Approximation Theorems for Deep Operator Networks

`PaperLib.NumericalAnalysis.DeepOperator.UniversalApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/DeepOperator/UniversalApproximation.lean) · 25 public theorems · 14 definitions · 1,138 lines

This module establishes the universal approximation theory for Deep Operator Networks (DeepONets) on compact operator domains (Chen and Chen 1995; Lu, Jin, Pang, Zhang, and Karniadakis 2021) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Sensor and latent padding and single-hidden-layer `DeepONet` assembly**:
- `DeepOperator.sensorEmbed`, `DeepOperator.latentEmbed`, `DeepOperator.padSensorPoints`, `DeepOperator.sensorEncode_padSensorPoints_comp`;
- `DeepOperator.DeepONet.padSensors` and `DeepOperator.DeepONet.padLatent` (preserving single-hidden-layer depths `branch.length` and `trunk.length` while embedding smaller sensor sets and latent spaces into larger ones);
- `DeepOperator.DeepONet.ofSingleHiddenLayer` and `DeepOperator.exists_singleHiddenLayer_deepONet_approx_separable`.
2. **Vector-valued and scalar DeepONet universal approximation**:
- `DeepOperator.exists_deepONet_approx_compact`: every continuous nonlinear operator `G : C(U, C(Y, EuclideanSpace ℝ (Fin d_v)))` on compact `X ⊆ ℝ^{d_x}` (nonempty), compact `Y ⊆ ℝ^{d_y}`, and compact `U ⊆ C(X, ℝ^{d_u})` is uniformly approximated within `ε > 0` by a single-hidden-layer `DeepONet` (`branch.length = 2`, `trunk.length = 2`) for any continuous non-polynomial activation `σ : ℝ → ℝ` and all sufficiently large sensor counts `m ≥ mStar` and latent widths `p ≥ pStar`;
- `DeepOperator.exists_deepONet_scalar_approx_compact`: scalar-valued specialization (`d_u = 1`, `d_v = 1`).
3. **Non-vacuity witness**: `DeepOperator.exists_deepONet_approx_witness`.

**Main declarations**

- `DeepOperator.sensorEmbed`, `DeepOperator.latentEmbed`, `DeepOperator.padSensorPoints`, `DeepOperator.sensorEncode_padSensorPoints_comp`
- `DeepOperator.DeepONet.padSensors`, `DeepOperator.DeepONet.padLatent`, `DeepOperator.DeepONet.ofSingleHiddenLayer`
- `DeepOperator.exists_singleHiddenLayer_deepONet_approx_separable`
- `DeepOperator.exists_deepONet_approx_compact`
- `DeepOperator.exists_deepONet_scalar_approx_compact`
- `DeepOperator.exists_deepONet_approx_witness`

**Literature-linked results**

- *theorem, exact match* — Universal approximation theorem for single-hidden-layer and deep operator networks on compact function domains. (3 declarations; Chen & Chen 1995; Lu, Jin, Pang et al. 2021; Lanthaler, Mishra & Karniadakis 2022)

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Lu, Jin, Pang et al. 2021](https://doi.org/10.1038/s42256-021-00302-5), *Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators*; [Chen & Chen 1995](https://doi.org/10.1109/72.392253), *Universal approximation to nonlinear operators by neural networks with arbitrary activation functions and its application to dynamical systems*; [Lanthaler, Mishra & Karniadakis 2022](https://doi.org/10.1093/imatrm/tnac001), *Error estimates for DeepONets: a deep learning framework in infinite dimensions*


