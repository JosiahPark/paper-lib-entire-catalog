# Conservative Jacobian

Area `PaperLib.Optimization.ConservativeJacobian` of DeepMind's PaperLib: 9 modules, 115 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 51 | Bolte–Pauwels Conservative Jacobians and Nonsmooth Path Calculus |
| `DefinableClarke` | 22 | Definable Bouligand/Clarke Gradients and O-Minimal Stabilization |
| `DefinableClarkeMatrix` | 13 | Definable Matrix Clarke Jacobians, Path-Differentiability, and Matrix Calculus |
| `DefinableClarkePath` | 1 | Bolte–Pauwels Definable Clarke Path-Differentiability Theorem |
| `DefinableDescent` | 10 | Bolte–Pauwels Definable Conservative-Gradient Descent Convergence |
| `DefinableDescentCore` | 2 | Piecewise-Linear Interpolation and Limit-Curve Stationarity for Definable Descent |
| `DefinableSetValued` | 11 | Definable Set-Valued Maps, Carathéodory Convex Hulls, and Conservative Sard Finiteness |
| `DescentSharpness` | 3 | Sharpness Counterexamples for Definable Conservative-Gradient Descent |
| `QuadraticConvergence` | 2 | Strongly Convex Quadratic Convergence for Conservative-Gradient Descent |

### Bolte–Pauwels Conservative Jacobians and Nonsmooth Path Calculus

`PaperLib.Optimization.ConservativeJacobian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/Basic.lean) · 51 public theorems · 10 definitions · 1,480 lines

Foundational theory of Bolte–Pauwels conservative Jacobians, conservative gradients, and path-differentiable maps on real normed, inner-product, and coordinate spaces, proved under standard Lean axioms:

- **Absolutely continuous paths (`IsACPath`)**: restriction of `AbsolutelyContinuousOnInterval` to `[0, 1]`, continuity, `LipschitzOnWith` / `LocallyLipschitz` composition, and a.e. differentiability in finite dimensions.
- **Stampacchia zero-level-set and agreement lemmas**: countability of isolated points of subsets of `ℝ`, a.e. derivative vanishing on level sets, and a.e. derivative agreement for scalar and `Pi`-valued curves.
- **Conservative Jacobians, gradients, and matrix Jacobians**: `IsConservativeJacobian`, `IsPathDifferentiable`, `IsConservativeGradient`, and `IsMatrixConservativeJacobian`, with exact Riesz-duality and coordinate-matrix equivalences, calculus rules (`add`, `neg`, `sub`, `const_smul`, `prodMk`, `comp`, `comp_matrix`), convex-hull stability, finite closed-cover selection, and the coordinatewise $\ell_1$-hinge penalty conservative gradient.

**Main declarations**

- `Optimization.IsACPath`, `Optimization.isACPath_def`, `Optimization.isACPath_iff`, `Optimization.IsACPath.continuousOn`, `Optimization.IsACPath.comp_lipschitzOnWith`, `Optimization.IsACPath.comp_locallyLipschitz`, `Optimization.IsACPath.ae_differentiableAt`.
- `Optimization.countable_isolated_points`, `Optimization.ae_deriv_eq_zero_of_eq_zero_on`, `Optimization.ae_deriv_eq_of_eqOn`, `Optimization.ae_deriv_pi_eq_of_eqOn`.
- `Optimization.IsConservativeJacobian`, `Optimization.isConservativeJacobian_def`, `Optimization.isConservativeJacobian_iff`, `Optimization.IsPathDifferentiable`, `Optimization.isPathDifferentiable_def`, `Optimization.isPathDifferentiable_iff`, `Optimization.IsConservativeGradient`, `Optimization.isConservativeGradient_def`, `Optimization.isConservativeGradient_iff`, `Optimization.isConservativeGradient_iff_isConservativeJacobian`, `Optimization.IsMatrixConservativeJacobian`, `Optimization.isMatrixConservativeJacobian_def`, `Optimization.isMatrixConservativeJacobian_iff`, `Optimization.isMatrixConservativeJacobian_iff_isConservativeJacobian`, `Optimization.isMatrixConservativeJacobian_fin1_iff_isConservativeGradient`.
- `Optimization.IsConservativeJacobian.isCompact_values`, `Optimization.isConservativeJacobian_const`, `Optimization.isConservativeJacobian_id`, `Optimization.isConservativeJacobian_of_contDiff`, `Optimization.isConservativeGradient_of_contDiff`, `Optimization.isMatrixConservativeJacobian_of_contDiff`, `Optimization.IsConservativeJacobian.add`, `Optimization.IsConservativeJacobian.neg`, `Optimization.IsConservativeJacobian.sub`, `Optimization.IsConservativeJacobian.const_smul`, `Optimization.IsConservativeJacobian.prodMk`, `Optimization.IsConservativeJacobian.comp`, `Optimization.IsMatrixConservativeJacobian.comp`, `Optimization.IsConservativeGradient.comp_matrix`, `Optimization.IsConservativeJacobian.convexHull`, `Optimization.isConservativeJacobian_of_finite_closed_cover`, `Optimization.isMatrixConservativeJacobian_of_finite_closed_cover`.
- `Optimization.hingePenalty`, `Optimization.hingePenalty_def`, `Optimization.hingePenaltyJacobian`, `Optimization.hingePenaltyJacobian_def`, `Optimization.mem_hingePenaltyJacobian_iff`, `Optimization.isConservativeGradient_hingePenalty`, `Optimization.zero_mem_hingePenaltyJacobian_of_nonpos`, `Optimization.hingePenaltyJacobian_eq_singleton_zero_iff`.

**Literature-linked results**

- *theorem, exact match* — Absolutely continuous paths, Stampacchia zero-level-set agreement lemmas, Bolte–Pauwels conservative Jacobians, conservative gradients, path-differentiability, and hinge-penalty witnesses. (51 declarations; Bolte & Pauwels 2021; Clarke 1990; Rockafellar & Wets 1998)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*


### Definable Bouligand/Clarke Gradients and O-Minimal Stabilization

`PaperLib.Optimization.ConservativeJacobian.DefinableClarke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/DefinableClarke.lean) · 22 public theorems · 7 definitions · 1,160 lines

Foundational geometric and definability machinery for Bolte–Pauwels's theorem that every locally Lipschitz function definable in an o-minimal structure `D : Real.OMinimalStructure` admits its Clarke generalized Jacobian as a conservative Jacobian:

1. **Lebesgue nullity of empty-interior definable sets**: `Optimization.volume_eq_zero_of_isDefinable_interior_eq_empty`.
2. **Coordinate Bouligand/Clarke gradients and o-minimal definability**: `Optimization.bouligandGrad`, `Optimization.clarkeGrad`, `Optimization.clarkeMatrixJacobian`, `Optimization.isDefinableSetValuedMap_bouligandGrad`, `Optimization.isDefinableSetValuedMap_clarkeGrad`.
3. **Null-set avoidance and open-bottom definable stabilization**: `Optimization.bouligandGradAvoid`, `Optimization.clarkeGrad_subset_convexHull_avoid`, `Optimization.isDefinable_bouligandGradAvoid_on_open`, `Optimization.exists_box_Ioo_subset_of_definable_cover`, `Optimization.exists_box_Ioo_subset_of_dense_open`.

**Public declarations** (extracted from source; the module docstring lists none)

`volume_eq_zero_of_isDefinable_interior_eq_empty`, `clmToPi`, `piToCLM`, `clmToPiCLE`, `bouligandGrad`, `clarkeGrad`, `clarkeMatrixJacobian`, `isDefinableSetValuedMap_bouligandGrad`, `isDefinableSetValuedMap_clarkeGrad`, `bouligandGradAvoid`

**Literature-linked results**

- *theorem, exact match* — Lebesgue nullity of empty-interior definable sets, o-minimal definability of coordinate Bouligand and Clarke generalized gradients, null-set avoidance, and definable stabilization. (22 declarations; Bolte & Pauwels 2021; Bolte, Daniilidis, Lewis & Shiota 2007; van den Dries 1998; Clarke 1990)

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Bolte, Daniilidis, Lewis & Shiota 2007](https://doi.org/10.1137/060670080), *Clarke Subgradients of Stratifiable Functions*


### Definable Matrix Clarke Jacobians, Path-Differentiability, and Matrix Calculus

`PaperLib.Optimization.ConservativeJacobian.DefinableClarkeMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/DefinableClarkeMatrix.lean) · 13 public theorems · 4 definitions · 758 lines

Extends `DefinableClarkePath` to vector-valued definable locally Lipschitz maps and develops product, bilinear matrix-vector product, and matrix-inversion rules for conservative Jacobians:

- **Euclidean Clarke conservative gradient**: `Optimization.isDefinableSetValuedMapEucl_clarkeGradSubdiff` and `Optimization.isConservativeGradient_clarke_of_definable`.
- **Row-wise and full Clarke matrix Jacobians**: `Optimization.rowClarkeMatrixJacobian`, `Optimization.isDefinableSetValuedMap_rowClarkeMatrixJacobian`, `Optimization.isMatrixConservativeJacobian_rowClarke_of_definable`, `Optimization.clarkeMatrixJacobian_subset_rowClarkeMatrixJacobian`, `Optimization.isMatrixConservativeJacobian_clarke_of_definable`, and `Optimization.isPathDifferentiable_of_locallyLipschitz_definable`.
- **Product and matrix rules**: `Optimization.IsConservativeGradient.mul`, `Optimization.IsConservativeJacobian.clm_apply`, `Optimization.IsConservativeJacobian.mulVec`, and `Optimization.IsConservativeJacobian.matrix_inv`.

**Public declarations** (extracted from source; the module docstring lists none)

`isDefinableSetValuedMapEucl_clarkeGradSubdiff`, `isConservativeGradient_clarke_of_definable`, `flattenMatrixCLE`, `rowClarkeMatrixJacobian`, `rowClarkeMatrixJacobian_def`, `mem_rowClarkeMatrixJacobian_iff`, `isDefinableSetValuedMap_rowClarkeMatrixJacobian`, `isMatrixConservativeJacobian_rowClarke_of_definable`, `clarkeMatrixJacobian_subset_rowClarkeMatrixJacobian`, `isMatrixConservativeJacobian_clarke_of_definable`, `isPathDifferentiable_of_locallyLipschitz_definable`, `IsConservativeGradient.mul`, `IsConservativeJacobian.clm_apply`, `IsConservativeJacobian.mulVec`, `IsConservativeJacobian.matrix_inv`

**Literature-linked results**

- *theorem, exact match* — Euclidean Clarke conservative gradients, row-wise and full Clarke matrix Jacobians for definable locally Lipschitz maps, path-differentiability, and product/matrix calculus rules. (13 declarations; Bolte & Pauwels 2021; Bolte, Daniilidis, Lewis & Shiota 2007; van den Dries 1998)

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Bolte, Daniilidis, Lewis & Shiota 2007](https://doi.org/10.1137/060670080), *Clarke Subgradients of Stratifiable Functions*


### Bolte–Pauwels Definable Clarke Path-Differentiability Theorem

`PaperLib.Optimization.ConservativeJacobian.DefinableClarkePath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/DefinableClarkePath.lean) · 1 public theorems · 1 definitions · 1,340 lines

Completes the scalar core of Bolte–Pauwels's definability and path-differentiability theorem (Bolte and Pauwels 2021, Proposition 2 / Corollary 2): every locally Lipschitz scalar function definable in an o-minimal structure `D : Real.OMinimalStructure` on `(ℝ, +, ·)` admits its Clarke generalized Jacobian as a conservative Jacobian. Euclidean conservative-gradient and vector-valued matrix extensions live in `DefinableClarkeMatrix.lean`.

**Main declarations**

- `Optimization.isConservativeJacobian_clarke_of_definable`: every locally Lipschitz `D`-definable scalar function `f : (Fin n → ℝ) → ℝ` admits `VariationalAnalysis.clarkeJacobian f` as a conservative Jacobian.

**Literature-linked results**

- *theorem, exact match* — Scalar Bolte–Pauwels theorem that every locally Lipschitz real function definable in an o-minimal structure admits its Clarke generalized Jacobian as a conservative Jacobian. (1 declaration; Bolte & Pauwels 2021; Bolte, Daniilidis, Lewis & Shiota 2007)

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Bolte, Daniilidis, Lewis & Shiota 2007](https://doi.org/10.1137/060670080), *Clarke Subgradients of Stratifiable Functions*


### Bolte–Pauwels Definable Conservative-Gradient Descent Convergence

`PaperLib.Optimization.ConservativeJacobian.DefinableDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/DefinableDescent.lean) · 10 public theorems · 0 definitions · 584 lines

This module proves the Bolte–Pauwels convergence theorem for nonsmooth subgradient and conservative-gradient descent methods with diminishing square-summable step sizes on o-minimally definable functions, together with its main specializations:

- **Cluster-point characterization**: `Optimization.mapClusterPt_atTop_iff_exists_strictMono`.
- **Bolte–Pauwels definable descent convergence**: for any locally Lipschitz `D`-definable function `φ` with `D`-definable conservative gradient `J` and any bounded trajectory $x_{k+1} = x_k - \alpha_k p_k$ with $p_k \in J(x_k)$, $\alpha_k \ge 0$, $\sum \alpha_k = \infty$, and $\sum \alpha_k^2 < \infty$:
1. the set of cluster points of $(x_k)$ is nonempty and compact;
2. $(\varphi(x_k))$ converges to a finite limit $v^*$, and $\varphi(x^*) = v^*$ at every cluster point $x^*$;
3. every cluster point $x^*$ satisfies $0 \in \mathrm{conv}(J(x^*))$ (`Optimization.bolte_pauwels_definable_descent` in `EuclideanSpace ℝ (Fin n)` and `Optimization.bolte_pauwels_definable_descent_pi` in `Fin n → ℝ`).
- **Specializations**: convex-valued conservative gradients (`Optimization.bolte_pauwels_definable_descent_of_convex`), convergent iterates (`Optimization.bolte_pauwels_definable_descent_of_tendsto`), isolated critical points (`Optimization.bolte_pauwels_definable_descent_of_isolated` and `Optimization.bolte_pauwels_definable_descent_of_all_isolated`), and polynomial step-size schedules $\alpha_k = c (k + 1)^{-\zeta}$ for $\zeta \in (1/2, 1]$ (`Optimization.summable_poly_stepsize_sq`, `Optimization.not_summable_poly_stepsize`, `Optimization.bolte_pauwels_definable_descent_poly_stepsize`).

**Main declarations**

- `Optimization.mapClusterPt_atTop_iff_exists_strictMono`
- `Optimization.bolte_pauwels_definable_descent`
- `Optimization.bolte_pauwels_definable_descent_pi`
- `Optimization.bolte_pauwels_definable_descent_of_convex`
- `Optimization.bolte_pauwels_definable_descent_of_tendsto`
- `Optimization.bolte_pauwels_definable_descent_of_isolated`
- `Optimization.bolte_pauwels_definable_descent_of_all_isolated`
- `Optimization.summable_poly_stepsize_sq`
- `Optimization.not_summable_poly_stepsize`
- `Optimization.bolte_pauwels_definable_descent_poly_stepsize`

**Literature-linked results**

- *theorem, exact match* — Bolte–Pauwels convergence of bounded nonsmooth conservative-gradient descent with diminishing square-summable step sizes to conservative critical points and convergent objective values. (10 declarations; Bolte & Pauwels 2021; Davis, Drusvyatskiy, Kakade & Lee 2020; Benaïm, Hofbauer & Sorin 2005)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Davis, Drusvyatskiy, Kakade & Lee 2020](https://doi.org/10.1007/s10208-018-09409-5), *Stochastic Subgradient Method Converges on Tame Functions*; [Benaïm, Hofbauer & Sorin 2005](https://doi.org/10.1137/s0363012904439301), *Stochastic Approximations and Differential Inclusions*


### Piecewise-Linear Interpolation and Limit-Curve Stationarity for Definable Descent

`PaperLib.Optimization.ConservativeJacobian.DefinableDescentCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/DefinableDescentCore.lean) · 2 public theorems · 4 definitions · 1,146 lines

This module provides the continuous-time piecewise-linear interpolation, Arzelà–Ascoli subsequential limit-curve extraction, and conservative-gradient differential-inclusion stationarity engine underlying `Optimization.bolte_pauwels_definable_descent`:

- `Optimization.exists_bound_on_compact_of_isConservativeGradient`: uniform norm bound for a conservative gradient on compact sets.
- `Optimization.bolte_pauwels_definable_descent_pos`: Bolte–Pauwels convergence under strictly positive diminishing square-summable step sizes `α_k > 0`.

**Main declarations**

- `Optimization.exists_bound_on_compact_of_isConservativeGradient`
- `Optimization.bolte_pauwels_definable_descent_pos`

**Literature-linked results**

- *theorem, exact match* — Piecewise-linear trajectory interpolation, Arzelà–Ascoli limit-curve extraction, and continuous-time conservative-gradient differential-inclusion stationarity for definable descent. (2 declarations; Bolte & Pauwels 2021; Benaïm, Hofbauer & Sorin 2005; Davis, Drusvyatskiy, Kakade & Lee 2020)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Benaïm, Hofbauer & Sorin 2005](https://doi.org/10.1137/s0363012904439301), *Stochastic Approximations and Differential Inclusions*; [Davis, Drusvyatskiy, Kakade & Lee 2020](https://doi.org/10.1007/s10208-018-09409-5), *Stochastic Subgradient Method Converges on Tame Functions*


### Definable Set-Valued Maps, Carathéodory Convex Hulls, and Conservative Sard Finiteness

`PaperLib.Optimization.ConservativeJacobian.DefinableSetValued` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/DefinableSetValued.lean) · 11 public theorems · 3 definitions · 529 lines

This module develops the o-minimal definability theory of set-valued maps and proves the definable conservative Sard finiteness theorem:

- **Definable set-valued maps**: `Optimization.IsDefinableSetValuedMap` (in coordinate space `Fin n → ℝ`) and `Optimization.IsDefinableSetValuedMapEucl` (in `EuclideanSpace ℝ (Fin n)`), characterized by o-minimal definability of their graphs.
- **Carathéodory convex hull stability**: pointwise convex hulls preserve o-minimal definability of set-valued maps (`Optimization.IsDefinableSetValuedMap.convexHull` and `Optimization.IsDefinableSetValuedMapEucl.convexHull`), yielding o-minimal definability of the conservative critical locus `{x | 0 ∈ convexHull ℝ (J x)}` (`Optimization.IsDefinableSetValuedMap.definable_zero_mem_convexHull` and `Optimization.IsDefinableSetValuedMapEucl.definable_zero_mem_convexHull`).
- **Definable conservative Sard finiteness**: if `φ` and its conservative gradient `J` are definable in an o-minimal structure `D`, then the set of conservative critical values `φ '' {x | 0 ∈ convexHull ℝ (J x)}` is finite (`Optimization.finite_image_critical_of_definable_pi` and `Optimization.finite_image_critical_of_definable`).

**Main declarations**

- `Optimization.IsDefinableSetValuedMap`, `Optimization.isDefinableSetValuedMap_def`, `Optimization.isDefinableSetValuedMap_iff`.
- `Optimization.IsDefinableSetValuedMapEucl`, `Optimization.isDefinableSetValuedMapEucl_def`, `Optimization.isDefinableSetValuedMapEucl_iff`, `Optimization.isDefinableSetValuedMapEucl_toLp_image_iff`.
- `Optimization.IsDefinableSetValuedMap.convexHull`, `Optimization.IsDefinableSetValuedMapEucl.convexHull`, `Optimization.IsDefinableSetValuedMap.definable_zero_mem_convexHull`, `Optimization.IsDefinableSetValuedMapEucl.definable_zero_mem_convexHull`.
- `Optimization.finite_image_critical_of_definable_pi`, `Optimization.finite_image_critical_of_definable`.

**Literature-linked results**

- *theorem, exact match* — O-minimal definable set-valued maps, pointwise Carathéodory convex-hull definability preservation, and the definable conservative Sard finiteness theorem for critical values. (11 declarations; Bolte & Pauwels 2021; Bolte, Daniilidis, Lewis & Shiota 2007; van den Dries 1998)

**Sources**: [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Bolte, Daniilidis, Lewis & Shiota 2007](https://doi.org/10.1137/060670080), *Clarke Subgradients of Stratifiable Functions*


### Sharpness Counterexamples for Definable Conservative-Gradient Descent

`PaperLib.Optimization.ConservativeJacobian.DescentSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/DescentSharpness.lean) · 3 public theorems · 0 definitions · 445 lines

This module constructs three one-dimensional sharpness counterexamples showing that none of the main hypotheses in `Optimization.bolte_pauwels_definable_descent` can be dropped or weakened:

1. `Optimization.sharpness_nonconvex_conservative_gradient`: on $\varphi(x) = |x|$ with the non-convex conservative gradient $J(0) = \{-1, 1\}$, iterates converge to $0$ with $0 \in \mathrm{conv}(J(0))$ yet $0 \notin J(0)$, showing the convex hull cannot be removed.
2. `Optimization.sharpness_unbounded_iterates`: on $\varphi(x) = x$ with $J(x) = \{1\}$ and $\alpha_k = (k + 1)^{-1}$, iterates diverge to $-\infty$ with empty cluster-point set and no critical point, showing boundedness cannot be omitted.
3. `Optimization.sharpness_signed_stepsizes`: on $\varphi(x) = \min(x, x/2)$ with oscillating signed step sizes where $\sum_{k < N} \alpha_k \to +\infty$ and $\sum \alpha_k^2 < \infty$, iterates converge to $0$ while $0 \notin \mathrm{conv}(J(z))$ everywhere, showing nonnegativity $\alpha_k \ge 0$ cannot be weakened to conditional divergence of $\sum \alpha_k$.

**Main declarations**

- `Optimization.sharpness_nonconvex_conservative_gradient`
- `Optimization.sharpness_unbounded_iterates`
- `Optimization.sharpness_signed_stepsizes`

**Literature-linked results**

- *theorem, exact match* — One-dimensional sharpness counterexamples showing necessity of convex-hull stationarity, iterate boundedness, and nonnegative step sizes in definable conservative-gradient descent. (3 declarations; Bolte & Pauwels 2021; Davis, Drusvyatskiy, Kakade & Lee 2020)

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*; [Davis, Drusvyatskiy, Kakade & Lee 2020](https://doi.org/10.1007/s10208-018-09409-5), *Stochastic Subgradient Method Converges on Tame Functions*


### Strongly Convex Quadratic Convergence for Conservative-Gradient Descent

`PaperLib.Optimization.ConservativeJacobian.QuadraticConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ConservativeJacobian/QuadraticConvergence.lean) · 2 public theorems · 0 definitions · 285 lines

This module establishes the smooth strongly convex quadratic base case accompanying the Bolte–Pauwels definable conservative-gradient descent convergence theorem:

- `Optimization.isConservativeGradient_quadratic`: for any symmetric matrix `Q`, the quadratic form $\varphi(x) = \frac{1}{2} x^\top Q x + b^\top x$ admits the singleton conservative gradient $\{Q x + b\}$.
- `Optimization.strongly_convex_quadratic_gd_converges`: when `Q` is positive definite, gradient descent $x_{k+1} = x_k - \alpha_k (Q x_k + b)$ with $\alpha_k \ge 0$, $\sum \alpha_k = \infty$, and $\sum \alpha_k^2 < \infty$ is automatically bounded and converges to the unique global minimizer $x^* = -Q^{-1} b$ without assuming a priori boundedness of the iterates.

**Main declarations**

- `Optimization.isConservativeGradient_quadratic`
- `Optimization.strongly_convex_quadratic_gd_converges`

**Literature-linked results**

- *theorem, exact match* — Smooth strongly convex quadratic conservative-gradient verification and unconditional global convergence of diminishing square-summable gradient descent to the unique minimizer. (2 declarations; Bolte & Pauwels 2021; Nocedal & Wright 2006; Nesterov 2004)

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Bolte & Pauwels 2021](https://doi.org/10.1007/s10107-020-01501-5), *Conservative set valued fields, automatic differentiation, stochastic gradient methods and deep learning*


