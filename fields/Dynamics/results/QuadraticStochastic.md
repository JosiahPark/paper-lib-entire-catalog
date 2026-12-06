# Quadratic Stochastic

Area `PaperLib.Dynamics.QuadraticStochastic` of DeepMind's PaperLib: 7 modules, 398 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 73 | Quadratic Stochastic Operators and Cubic Stochastic Heredity Tensors |
| `CoordinateSimplex` | 41 | Coordinate Probability Simplices and Quadratic Stochastic Operators on `ι → ℝ` |
| `DiscreteOperators` | 81 | Polynomial and Discrete Quadratic Stochastic Operators on $\ell^1(E)$ |
| `Hyperbolic` | 63 | Hyperbolic Fixed Points, Spectral Classification, and Local Attraction |
| `Simplex` | 60 | The $\ell^1(E)$ Probability Simplex and Face-Preserving Surjectivity |
| `SpectralPower` | 55 | Spectral Power Formulas and Projection Limits for `2 × 2` Matrices |
| `VolterraSurjectivity` | 25 | Finite and Infinite-Dimensional Volterra Surjectivity and Orthogonality Preservation |

### Quadratic Stochastic Operators and Cubic Stochastic Heredity Tensors

`PaperLib.Dynamics.QuadraticStochastic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/QuadraticStochastic/Basic.lean) · 73 public theorems · 10 definitions · 915 lines

This module develops the foundational algebraic, convex, topological, and dynamical theory of cubic stochastic heredity tensors $P = (P_{ij,k})_{i,j,k \in \iota}$ and their induced quadratic stochastic operators $V_P : \Delta(\iota) \to \Delta(\iota)$ acting on finite standard simplices `Convexity.StdSimplex R ι`.

**Main declarations**

- `Dynamics.IsCubicStochastic`, `Dynamics.IsSymmetricCubic`, `Dynamics.IsVolterraCubic`: cubic stochasticity, parent-index symmetry, and the Volterra condition on cubic tensors.
- `Dynamics.quadraticMap`, `Dynamics.IsCubicStochastic.quadraticSimplexOp`, `Dynamics.weights_quadraticSimplexOp_apply`, `Dynamics.IsQuadraticStochasticOp`: the homogeneous quadratic map on `ι → R`, the induced simplex self-map on `Convexity.StdSimplex R ι`, and the predicate characterizing quadratic stochastic operators.
- `Dynamics.symmetrizeCubic`, `Dynamics.IsCubicStochastic.symmetrizeCubic`, `Dynamics.isSymmetricCubic_symmetrizeCubic`, `Dynamics.quadraticMap_symmetrizeCubic`, `Dynamics.quadraticSimplexOp_symmetrizeCubic`, `Dynamics.isQuadraticStochasticOp_iff_exists_symmetric`: canonical parent-pair symmetrization.
- `Dynamics.IsCubicStochastic.smul_add_smul`, `Dynamics.convex_setOf_isCubicStochastic`: convexity of the space of cubic stochastic tensors.
- `Dynamics.tendsto_stdSimplex_iff_weights`, `Dynamics.IsCubicStochastic.continuous_quadraticSimplexOp`, `Dynamics.IsQuadraticStochasticOp.continuous`, `Dynamics.IsQuadraticStochasticOp.isClosed_fixedPoints`, `Dynamics.IsQuadraticStochasticOp.isFixedPt_of_tendsto_iterate`, `Dynamics.IsQuadraticStochasticOp.mem_fixedPoints_of_tendsto_iterate`: coordinatewise simplex convergence, continuity, and fixed-point convergence of trajectories.
- `Dynamics.IsVolterraCubic.quadraticSimplexOp_single`, `Dynamics.IsCubicStochastic.map_quadraticSimplexOp_eq`, `Dynamics.IsCubicStochastic.map_quadraticSimplexOp_iterate_eq`: Volterra vertex invariance and marginal conservation under Mendelian state lumping.
- `Dynamics.idCubic`, `Dynamics.constCubic`, `Dynamics.swapCubic`, `Dynamics.not_isVolterraCubic_swapCubic`: identity, constant, and symmetric non-Volterra vertex-swapping witnesses.

**Literature-linked results**

- *theorem, exact match* — Cubic stochastic matrices, Volterra cubic matrices, standard-simplex quadratic stochastic maps, simplex invariance, and convex-combination properties. (73 declarations; Ganikhodzhaev, Mukhamedov & Rozikov 2011; Ganikhodzhaev 1993; Lyubich 1992)

**Sources**: [Lyubich 1992](https://doi.org/10.1007/978-3-642-76211-6), *Mathematical Structures in Population Genetics*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Ganikhodzhaev, Mukhamedov & Rozikov 2011](https://doi.org/10.1142/s0219025711004365), *Quadratic stochastic operators and processes: results and open problems*; [Ganikhodzhaev 1993](https://doi.org/10.1070/sm1993v076n02abeh003423), *Quadratic stochastic operators, Lyapunov functions, and tournaments*


### Coordinate Probability Simplices and Quadratic Stochastic Operators on `ι → ℝ`

`PaperLib.Dynamics.QuadraticStochastic.CoordinateSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/QuadraticStochastic/CoordinateSimplex.lean) · 41 public theorems · 8 definitions · 533 lines

This module develops the coordinate-space theory of finite-dimensional standard probability simplices in `ι → ℝ` and quadratic stochastic operators (QSOs) acting as self-maps of `ι → ℝ`, bridging directly to `PaperLib.Dynamics.QuadraticStochastic.Basic`:

1. **Coordinate standard probability simplex**: `Dynamics.simplex ι` as the set of nonnegative vectors in `ι → ℝ` summing to `1`, coordinate bounds in `[0, 1]`, identification with the weight-function image of `Convexity.StdSimplex ℝ ι` (`Dynamics.simplex_eq_range_stdSimplex_weights`), standard basis vertices and edge midpoints, convexity, closedness, and compactness.
2. **Symmetric quadratic stochastic operators on `ι → ℝ`**: `Dynamics.QuadraticStochasticOperator ι` parameterized by a symmetric cubic stochastic tensor `coeff : ι → ι → ι → ℝ` (`Dynamics.IsCubicStochastic`, `Dynamics.IsSymmetricCubic`), equipped with function coercion `(V x) k = Dynamics.quadraticMap V.coeff x k`, bridge to the induced map `Dynamics.IsCubicStochastic.quadraticSimplexOp` on `Convexity.StdSimplex ℝ ι`, quadratic mass-squaring $\sum_k (Vx)_k = (\sum_i x_i)^2$, forward invariance of `Dynamics.simplex ι` under evaluation and iteration, continuity, and the explicit Fréchet derivative formula $DV(x) = \bigl(2 \sum_i P_{il, k} x_i\bigr)_{k, l}$.
3. **Simplex-level QSOs and symmetric quadratic uniqueness**: `Dynamics.IsQuadraticStochasticOnSimplex`, uniqueness of symmetric homogeneous quadratic forms determined by their restriction to `Dynamics.simplex ι` (`Dynamics.eq_of_symm_quad_eqOn_simplex`), and the exact characterization `Dynamics.isQuadraticStochasticOnSimplex_iff_nonneg` showing that a homogeneous quadratic map with symmetric unit-sum tensor is a QSO on the simplex if and only if all symmetric tensor entries are nonnegative.
4. **Domain-authentic witnesses**: the constant simplex QSO `Dynamics.constSimplexQSO` and the two-state copositive quadratic map `Dynamics.copositiveNonQSO` mapping `simplex (Fin 2)` into itself while failing `Dynamics.IsQuadraticStochasticOnSimplex` due to a negative off-diagonal symmetric tensor entry.

**Main declarations**

- `Dynamics.simplex`, `Dynamics.simplex_eq_range_stdSimplex_weights`, `Dynamics.convex_simplex`, `Dynamics.isClosed_simplex`, `Dynamics.isCompact_simplex`
- `Dynamics.QuadraticStochasticOperator`, `Dynamics.QuadraticStochasticOperator.isCubicStochastic`, `Dynamics.QuadraticStochasticOperator.isSymmetricCubic`, `Dynamics.QuadraticStochasticOperator.coe_eq_quadraticMap`, `Dynamics.QuadraticStochasticOperator.toStdSimplexOp`, `Dynamics.QuadraticStochasticOperator.isQuadraticStochasticOp_toStdSimplexOp`, `Dynamics.QuadraticStochasticOperator.sum_apply`, `Dynamics.QuadraticStochasticOperator.mapsTo_simplex`, `Dynamics.QuadraticStochasticOperator.iterate_mem_simplex`, `Dynamics.QuadraticStochasticOperator.continuous`, `Dynamics.QuadraticStochasticOperator.hasFDerivAt`
- `Dynamics.IsQuadraticStochasticOnSimplex`, `Dynamics.eq_of_symm_quad_eqOn_simplex`, `Dynamics.isQuadraticStochasticOnSimplex_iff_nonneg`
- `Dynamics.constSimplexQSO`, `Dynamics.copositiveNonQSO`, `Dynamics.mapsTo_copositiveNonQSO_simplex`, `Dynamics.not_isQuadraticStochasticOnSimplex_copositiveNonQSO`

**Literature-linked results**

- *theorem, exact match* — Finite-dimensional coordinate simplex geometry (convexity, closedness, compactness), symmetric cubic stochastic matrices, and QuadraticStochasticOperator API. (41 declarations; Ganikhodzhaev, Mukhamedov & Rozikov 2011; Lyubich 1992; Ganikhodjaev, Ganikhodjaev & Jamilov 2014)

**Sources**: [Lyubich 1992](https://doi.org/10.1007/978-3-642-76211-6), *Mathematical Structures in Population Genetics*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Ganikhodzhaev, Mukhamedov & Rozikov 2011](https://doi.org/10.1142/s0219025711004365), *Quadratic stochastic operators and processes: results and open problems*; [Ganikhodjaev, Ganikhodjaev & Jamilov 2014](https://doi.org/10.1017/etds.2013.109), *Quadratic stochastic operators and zero-sum game dynamics*


### Polynomial and Discrete Quadratic Stochastic Operators on $\ell^1(E)$

`PaperLib.Dynamics.QuadraticStochastic.DiscreteOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/QuadraticStochastic/DiscreteOperators.lean) · 81 public theorems · 17 definitions · 1,298 lines

This module develops $m$-ordered polynomial stochastic operators and discrete quadratic stochastic operators (DQSOs) on the Banach space `lp (fun _ : E ↦ ℝ) 1` over an arbitrary state space `E`, establishing their analytic estimates, unit-ball scaling and surjectivity equivalences, and the canonical Lotka--Volterra skew-symmetric characterization of Volterra and permuted-Volterra DQSOs:

- $m$-ordered stochastic hypermatrices `Dynamics.PolyStochasticMatrix` and their polynomial stochastic operators `Dynamics.PolyStochasticMatrix.eval`, with $\ell^1$-norm bound $\|V_{\mathcal{P}}(x)\|_{\ell^1} \le \|x\|_{\ell^1}^m$, total-mass power identity on the nonnegative cone, and invariance of `Dynamics.lpSimplex`.
- Symmetric hereditary cubic stochastic matrices `Dynamics.HereditaryMatrix` and their associated discrete quadratic stochastic operators `Dynamics.HereditaryMatrix.eval`, together with quadratic homogeneity, total-mass squaring on the nonnegative cone, local Lipschitz continuity $\|V(x) - V(y)\|_{\ell^1} \le (\|x\|_{\ell^1} + \|y\|_{\ell^1}) \|x - y\|_{\ell^1}$, and global continuity.
- Invariance of scaled simplices, `Dynamics.lpSimplex`, `Dynamics.lpPosUnitBall`, and `Dynamics.lpPosUnitBall E \ Dynamics.lpSimplex E`, together with the three-way unit-ball surjectivity equivalence `Dynamics.HereditaryMatrix.surjOn_lpPosUnitBall_tfae`.
- Orthogonality preservation (`Dynamics.HereditaryMatrix.IsOrthogonalityPreserving`), Volterra structure (`Dynamics.HereditaryMatrix.IsVolterra`), $\sigma$-Volterra structure (`Dynamics.HereditaryMatrix.IsPermVolterraFor`), and permuted-Volterra structure (`Dynamics.HereditaryMatrix.IsPermVolterra`), along with output permutation reindexing (`Dynamics.HereditaryMatrix.reindexOut`), input pullback (`Dynamics.HereditaryMatrix.pullback`), and isometric simplex pushforward along injections (`Dynamics.lpPushforward`).
- The canonical Lotka--Volterra skew-symmetric representation (`Dynamics.HereditaryMatrix.volterraSkew`, `Dynamics.HereditaryMatrix.permVolterraSkew`, `Dynamics.HereditaryMatrix.isPermVolterraFor_iff_exists_skew`, `Dynamics.HereditaryMatrix.isVolterra_iff_exists_skew`, `Dynamics.HereditaryMatrix.eq_permVolterraSkew_of_eval_eq_skew`, `Dynamics.HereditaryMatrix.eq_volterraSkew_of_eval_eq_skew`), inverse realization and unique correspondence (`Dynamics.HereditaryMatrix.ofPermVolterraSkew`, `Dynamics.HereditaryMatrix.ofVolterraSkew`, `Dynamics.HereditaryMatrix.existsUnique_isPermVolterraFor_permVolterraSkew_eq`, `Dynamics.HereditaryMatrix.existsUnique_isVolterra_volterraSkew_eq`), support-inclusion characterization (`Dynamics.HereditaryMatrix.isVolterra_iff_support_subset`), orthogonality preservation for permuted-Volterra DQSOs, and a two-state counterexample witnessing necessity of explicit diagonal vanishing (`Dynamics.exists_volterra_fin_two_unguarded_diag_ne`).

**Main declarations**

- `Dynamics.PolyStochasticMatrix`, `Dynamics.PolyStochasticMatrix.eval`: $m$-ordered stochastic hypermatrices and polynomial stochastic operators on $\ell^1(E)$.
- `Dynamics.HereditaryMatrix`, `Dynamics.HereditaryMatrix.toPolyStochasticMatrix`, `Dynamics.HereditaryMatrix.eval`: symmetric hereditary cubic stochastic matrices and discrete quadratic stochastic operators on $\ell^1(E)$.
- `Dynamics.HereditaryMatrix.norm_eval_le`, `Dynamics.HereditaryMatrix.norm_eval_sub_eval_le`, `Dynamics.HereditaryMatrix.continuous_eval`: analytic norm and local Lipschitz estimates.
- `Dynamics.HereditaryMatrix.surjOn_lpPosUnitBall_tfae`: equivalence of surjectivity on `Dynamics.lpPosUnitBall E`, `Dynamics.lpSimplex E`, and `Dynamics.lpPosUnitBall E \ Dynamics.lpSimplex E`.
- `Dynamics.HereditaryMatrix.IsOrthogonalityPreserving`, `Dynamics.HereditaryMatrix.IsVolterra`, `Dynamics.HereditaryMatrix.IsPermVolterraFor`, `Dynamics.HereditaryMatrix.IsPermVolterra`: structural classes of DQSOs.
- `Dynamics.HereditaryMatrix.reindexOut`, `Dynamics.HereditaryMatrix.pullback`, `Dynamics.lpPushforward`: output reindexing, input pullback, and injective pushforward on $\ell^1(E)$.
- `Dynamics.HereditaryMatrix.volterraSkew`, `Dynamics.HereditaryMatrix.permVolterraSkew`, `Dynamics.HereditaryMatrix.isPermVolterraFor_iff_exists_skew`, `Dynamics.HereditaryMatrix.isVolterra_iff_exists_skew`, `Dynamics.HereditaryMatrix.eq_permVolterraSkew_of_eval_eq_skew`, `Dynamics.HereditaryMatrix.eq_volterraSkew_of_eval_eq_skew`, `Dynamics.HereditaryMatrix.ofPermVolterraSkew`, `Dynamics.HereditaryMatrix.ofVolterraSkew`, `Dynamics.HereditaryMatrix.isPermVolterraFor_ofPermVolterraSkew`, `Dynamics.HereditaryMatrix.permVolterraSkew_ofPermVolterraSkew`, `Dynamics.HereditaryMatrix.existsUnique_isPermVolterraFor_permVolterraSkew_eq`, `Dynamics.HereditaryMatrix.existsUnique_isVolterra_volterraSkew_eq`, `Dynamics.HereditaryMatrix.isVolterra_iff_support_subset`: skew-symmetric Lotka--Volterra characterization, uniqueness, inverse realization, and support-inclusion criterion.
- `Dynamics.exists_volterra_fin_two_unguarded_diag_ne`: sharpness witness for vanishing diagonal entries in the skew-symmetric representation.

**Literature-linked results**

- *theorem, exact match* — PolyStochasticMatrix and HereditaryMatrix structures on countable ℓ¹ simplices, Lipschitz/continuity estimates, simplex mapping, and permutation-Volterra skew-symmetry. (81 declarations; Ganikhodzhaev, Mukhamedov & Rozikov 2011; Ganikhodzhaev 1993; Lyubich 1992)

**Sources**: [Lyubich 1992](https://doi.org/10.1007/978-3-642-76211-6), *Mathematical Structures in Population Genetics*; Conway 1990, *A course in functional analysis*; [Ganikhodzhaev, Mukhamedov & Rozikov 2011](https://doi.org/10.1142/s0219025711004365), *Quadratic stochastic operators and processes: results and open problems*; [Ganikhodzhaev 1993](https://doi.org/10.1070/sm1993v076n02abeh003423), *Quadratic stochastic operators, Lyapunov functions, and tournaments*


### Hyperbolic Fixed Points, Spectral Classification, and Local Attraction

`PaperLib.Dynamics.QuadraticStochastic.Hyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/QuadraticStochastic/Hyperbolic.lean) · 63 public theorems · 5 definitions · 689 lines

This module develops coordinate Jacobian matrices and Devaney's spectral classification and local attraction theory for discrete-time dynamical systems $x_{n+1} = F(x_n)$ on finite-dimensional real coordinate spaces $\iota \to \mathbb{R}$:

1. **Coordinate Jacobian matrix**: `Dynamics.fderivMatrix F p` defined via `LinearMap.toMatrix' (fderiv ℝ F p).toLinearMap`, accompanied by entrywise and matrix-vector evaluation (`fderivMatrix_apply`, `fderivMatrix_mulVec`), identification from an explicit Fréchet derivative (`fderivMatrix_of_hasFDerivAt`, `fderivMatrix_eq_of_hasFDerivAt`, `differentiableAt_and_fderivMatrix_eq_of_hasFDerivAt`), standard calculus evaluations (`fderivMatrix_id`, `fderivMatrix_const`, `fderivMatrix_mulVec_map`, `fderivMatrix_smul_id`), and non-differentiable vanishing (`fderivMatrix_of_not_differentiableAt`).
2. **Complexified Jacobian spectrum and characteristic determinant criterion**: equivalence between membership in `spectrum ℂ (J.map Complex.ofRealHom)`, vanishing of the characteristic determinant `(J.map Complex.ofRealHom - μ • 1).det = 0` (`mem_spectrum_map_ofRealHom_iff_det_sub_smul_eq_zero`), and existence of a nonzero complex eigenvector (`mem_spectrum_map_ofRealHom_iff_exists_mulVec_eq_smul`), together with nonemptiness on `[Nonempty ι]` (`nonempty_spectrum_map_ofRealHom`) and explicit diagonal/scalar spectra (`spectrum_diagonal_map_ofRealHom`, `mem_spectrum_diagonal_map_ofRealHom_iff`, `spectrum_smul_one_map_ofRealHom`).
3. **Devaney spectral classification of fixed points**: `Dynamics.IsHyperbolicFixedPt`, `Dynamics.IsSpectralAttractingFixedPt`, `Dynamics.IsSpectralRepellingFixedPt`, and `Dynamics.IsSaddleFixedPt` (each guarding `DifferentiableAt ℝ F p` so `fderiv` is never read at its non-differentiable junk default), explicit `HasFDerivAt` constructors, mutual exclusivity on `[Nonempty ι]`, mixed-eigenvalue saddle characterization (`isSaddleFixedPt_iff_exists_lt_one_and_gt_one`), and the exhaustive hyperbolic trichotomy (`IsHyperbolicFixedPt.trichotomy`).
4. **Schur stability equivalence and Devaney's Local Attraction Theorem**: equivalence between `IsSpectralAttractingFixedPt F p` and Schur stability of `fderivMatrix F p` (`isSpectralAttractingFixedPt_iff_isSchurStable`), quantitative local exponential contraction (`IsSpectralAttractingFixedPt.exists_norm_iterate_sub_le`), discrete-time local asymptotic and Lyapunov stability (`IsSpectralAttractingFixedPt.isDiscreteLocallyAsymptoticallyStable`, `IsSpectralAttractingFixedPt.isDiscreteLyapunovStable`), and existence of a neighborhood (and open neighborhood) of `p` whose forward orbits converge to `p` (`IsSpectralAttractingFixedPt.exists_nhds_tendsto_iterate`, `IsSpectralAttractingFixedPt.exists_open_nhds_tendsto_iterate`).
5. **Planar `Fin 2 → ℝ` examples**: explicit attracting, repelling, saddle, and non-hyperbolic fixed-point examples at `0 : Fin 2 → ℝ`.

**Main declarations**

- `Dynamics.fderivMatrix`, `Dynamics.fderivMatrix_def`, `Dynamics.fderivMatrix_apply`, `Dynamics.fderivMatrix_mulVec`, `Dynamics.fderivMatrix_of_hasFDerivAt`, `Dynamics.fderivMatrix_eq_of_hasFDerivAt`, `Dynamics.differentiableAt_and_fderivMatrix_eq_of_hasFDerivAt`, `Dynamics.fderivMatrix_id`, `Dynamics.fderivMatrix_const`, `Dynamics.fderivMatrix_mulVec_map`, `Dynamics.fderivMatrix_smul_id`, `Dynamics.fderivMatrix_of_not_differentiableAt`.
- `Dynamics.mem_spectrum_map_ofRealHom_iff_det_sub_smul_eq_zero`, `Dynamics.mem_spectrum_map_ofRealHom_iff_det_smul_sub_eq_zero`, `Dynamics.mem_spectrum_map_ofRealHom_iff_exists_mulVec_eq_smul`, `Dynamics.nonempty_spectrum_map_ofRealHom`, `Dynamics.spectrum_diagonal_map_ofRealHom`, `Dynamics.mem_spectrum_diagonal_map_ofRealHom_iff`, `Dynamics.spectrum_smul_one_map_ofRealHom`.
- `Dynamics.IsHyperbolicFixedPt`, `Dynamics.IsSpectralAttractingFixedPt`, `Dynamics.IsSpectralRepellingFixedPt`, `Dynamics.IsSaddleFixedPt`, `Dynamics.isHyperbolicFixedPt_of_hasFDerivAt`, `Dynamics.isSpectralAttractingFixedPt_of_hasFDerivAt`, `Dynamics.isSpectralRepellingFixedPt_of_hasFDerivAt`, `Dynamics.isSaddleFixedPt_of_hasFDerivAt`.
- `Dynamics.IsSpectralAttractingFixedPt.isHyperbolicFixedPt`, `Dynamics.IsSpectralRepellingFixedPt.isHyperbolicFixedPt`, `Dynamics.IsSaddleFixedPt.isHyperbolicFixedPt`, `Dynamics.IsHyperbolicFixedPt.trichotomy`, `Dynamics.not_isSpectralAttractingFixedPt_and_isSpectralRepellingFixedPt`, `Dynamics.IsSpectralAttractingFixedPt.not_isSpectralRepellingFixedPt`, `Dynamics.IsSpectralRepellingFixedPt.not_isSpectralAttractingFixedPt`, `Dynamics.IsSpectralAttractingFixedPt.not_isSaddleFixedPt`, `Dynamics.IsSpectralRepellingFixedPt.not_isSaddleFixedPt`, `Dynamics.isSaddleFixedPt_iff_exists_lt_one_and_gt_one`.
- `Dynamics.isSpectralAttractingFixedPt_iff_isSchurStable`, `Dynamics.IsSpectralAttractingFixedPt.exists_norm_iterate_sub_le`, `Dynamics.IsSpectralAttractingFixedPt.isDiscreteLocallyAsymptoticallyStable`, `Dynamics.IsSpectralAttractingFixedPt.isDiscreteLyapunovStable`, `Dynamics.IsSpectralAttractingFixedPt.exists_nhds_tendsto_iterate`, `Dynamics.IsSpectralAttractingFixedPt.exists_open_nhds_tendsto_iterate`.
- `Dynamics.isSpectralAttractingFixedPt_half_smul_finTwo`, `Dynamics.isSpectralRepellingFixedPt_two_smul_finTwo`, `Dynamics.isSaddleFixedPt_diagHalfTwo_finTwo`, `Dynamics.not_isHyperbolicFixedPt_id_finTwo`.

**Literature-linked results**

- *theorem, exact match* — Coordinate Jacobian matrix fderivMatrix, Fréchet derivative bridge, and complexified Jacobian characteristic-determinant spectrum criterion. (18 declarations; Horn & Johnson 1991; Devaney 2018; Perko 2001)
- *theorem, exact match* — Devaney spectral classification of hyperbolic/attracting/repelling/saddle fixed points, Schur stability equivalence, and local attraction theorem. (45 declarations; Devaney 2018; Katok & Hasselblatt 1995; Guckenheimer & Holmes 1983)

**Sources**: [Devaney 2018](https://doi.org/10.4324/9780429502309), *An Introduction to Chaotic Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### The $\ell^1(E)$ Probability Simplex and Face-Preserving Surjectivity

`PaperLib.Dynamics.QuadraticStochastic.Simplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/QuadraticStochastic/Simplex.lean) · 60 public theorems · 11 definitions · 960 lines

This module develops the $\ell^1(E)$ probability simplex, scaled nonnegative simplices, and the nonnegative unit ball inside `lp (fun _ : E ↦ ℝ) 1` for an arbitrary index type `E`, establishing their geometric, topological, and combinatorial foundations for quadratic and polynomial stochastic operators:

- Scaled simplices `Dynamics.lpScaledSimplex`, the probability simplex `Dynamics.lpSimplex`, the nonnegative sub-probability unit ball `Dynamics.lpPosUnitBall`, standard basis vectors `Dynamics.lpStdBasis` (defined without any `DecidableEq` assumption), support orthogonality `Dynamics.AreSupportOrthogonal`, and the coordinate pairing `Dynamics.lpDot`.
- Bounded linear summation `Dynamics.lpSumCLM`, convexity and closedness of the scaled simplices and nonnegative unit ball, equivalence of $\ell^1$-norm convergence and coordinatewise convergence on `Dynamics.lpSimplex` (`Dynamics.tendsto_lpSimplex_iff_forall_tendsto`), the coordinate homeomorphism `Dynamics.lpSimplexCoordHomeomorph`, and the compactness dichotomy between finite and infinite state spaces (`Dynamics.isCompact_lpSimplex`, `Dynamics.not_isCompact_lpSimplex`).
- Characterizations of support orthogonality via vanishing coordinatewise products and vanishing `Dynamics.lpDot` on nonnegative vectors, together with the $m$-fold Cauchy product identity over `Fin m → E` (`Dynamics.tsum_pow_eq_tsum_pi`, `Dynamics.tsum_pow_lp_one`).
- Surjectivity of continuous face-preserving self-maps of a finite-dimensional simplex (`Dynamics.surjOn_lpSimplex_of_support_subset`), proved via Brouwer's fixed-point theorem, together with a sharpness witness showing necessity of face preservation (`Dynamics.exists_continuous_mapsTo_lpSimplex_not_surjOn`).

**Main declarations**

- `Dynamics.lpScaledSimplex`, `Dynamics.lpSimplex`, `Dynamics.lpPosUnitBall`: scaled nonnegative simplices, the $\ell^1(E)$ probability simplex, and the nonnegative unit ball.
- `Dynamics.lpStdBasis`: standard basis vectors $e_i \in \ell^1(E)$ without `DecidableEq` binders.
- `Dynamics.AreSupportOrthogonal`, `Dynamics.lpDot`: disjointness of coordinate supports and the absolutely convergent coordinate pairing $\sum_i x_i y_i$ on $\ell^1(E)$.
- `Dynamics.summable_lp_one`, `Dynamics.summable_abs_lp_one`, `Dynamics.norm_lp_one_eq_tsum_abs`: summability, absolute summability, and $\ell^1$-norm expansion of vectors in $\ell^1(E)$.
- `Dynamics.lpSumCLM`: total coordinate summation as a norm-contractive continuous linear map $\ell^1(E) \to \mathbb{R}$.
- `Dynamics.tendsto_lpSimplex_iff_forall_tendsto`, `Dynamics.lpSimplexCoordHomeomorph`: equivalence of $\ell^1$ and pointwise convergence on `Dynamics.lpSimplex`, bundled as a homeomorphism onto its coordinate image in `E → ℝ`.
- `Dynamics.isCompact_lpSimplex`, `Dynamics.not_isCompact_lpSimplex`: compactness of `Dynamics.lpSimplex E` when `E` is finite and non-compactness when `E` is infinite.
- `Dynamics.summable_mul_lp_one`, `Dynamics.abs_lpDot_le`, `Dynamics.areSupportOrthogonal_iff_lpDot_eq_zero`, `Dynamics.summable_pi_prod_of_nonneg`, `Dynamics.tsum_pow_eq_tsum_pi`, `Dynamics.tsum_pow_lp_one`: $\ell^1$-norm bound and support orthogonality for `Dynamics.lpDot`, together with $m$-fold product expansions of powers of nonnegative convergent series.
- `Dynamics.surjOn_lpSimplex_of_support_subset`, `Dynamics.exists_continuous_mapsTo_lpSimplex_not_surjOn`: Brouwer surjectivity for continuous face-preserving self-maps of `Dynamics.lpSimplex E` (`[Finite E]`) and sharpness without face preservation on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Standard basis vectors and unit/scaled probability simplices in ℓ¹(ℕ, ℝ), summability, norm identities, and coordinate bounds. (60 declarations; Conway 1990; Rudin 1991; Lyubich 1992)

**Sources**: Conway 1990, *A course in functional analysis*; [Lyubich 1992](https://doi.org/10.1007/978-3-642-76211-6), *Mathematical Structures in Population Genetics*; Rudin 1991, *Functional Analysis*


### Spectral Power Formulas and Projection Limits for `2 × 2` Matrices

`PaperLib.Dynamics.QuadraticStochastic.SpectralPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/QuadraticStochastic/SpectralPower.lean) · 55 public theorems · 5 definitions · 747 lines

This module develops explicit Cayley–Hamilton power formulas, complementary spectral idempotents, asymptotic power convergence when one eigenvalue is `1` and the other has modulus strictly less than `1`, and concrete positive witnesses and hypothesis-sharpness counterexamples on `Matrix (Fin 2) (Fin 2)`:

1. **Characteristic polynomial, spectral idempotents, and distinct-root powers (`Fin 2`)**: unconditional trace-determinant expansion of `M.charpoly` over any commutative ring, equivalence between split characteristic polynomial factorization `(X - C μ₁) * (X - C μ₂)` and Vieta's formulas `M.trace = μ₁ + μ₂ ∧ M.det = μ₁ * μ₂`, and closed-form power identities and orthogonal spectral idempotents `Matrix.planarSpectralProj` over any field when `μ₁ ≠ μ₂` (building on `TauCeti`'s planar Cayley–Hamilton identity `Matrix.sq_eq_trace_smul_sub_det_smul_one_fin_two`).
2. **Spectral projection and `n → ∞` power convergence over `ℝ`**: the rank-one idempotent `Matrix.spectralProjFinTwo` associated with eigenvalue `1` and secondary eigenvalue `μ₂`, its algebraic projection, invariance, trace, and determinant identities when `μ₂ ≠ 1`, and topological convergence `M ^ n → spectralProjFinTwo M μ₂` and `(M ^ n) *ᵥ v₀ → spectralProjFinTwo M μ₂ *ᵥ v₀` whenever `M.trace = 1 + μ₂`, `M.det = μ₂`, and `|μ₂| < 1`.
3. **Concrete witnesses and sharpness counterexamples**: the strictly positive column-stochastic contracting `2 × 2` matrix `[[3/4, 1/2], [1/4, 1/2]]` (`μ₁ = 1`, `μ₂ = 1 / 4`) converging to `[[2/3, 2/3], [1/3, 1/3]]` and sending any initial vector `v₀` to `(v₀ 0 + v₀ 1) • ![2/3, 1/3]`, the boundary swap matrix (`μ₁ = 1`, `μ₂ = -1`, `|μ₂| = 1`) whose even/odd powers and vector orbits oscillate without converging, and the repeated-root Jordan shear matrix (`μ₁ = μ₂ = 1`) with characteristic polynomial `(X - 1) ^ 2` whose matrix powers and vector orbits diverge linearly in `n`.

**Main declarations**

- `Matrix.charpoly_fin_two_eq`, `Matrix.charpoly_fin_two_eq_mul_iff`: characteristic polynomial and Vieta factorization equivalence for `2 × 2` matrices over commutative rings.
- `Matrix.pow_fin_two_of_trace_det`, `Matrix.pow_fin_two_of_charpoly_eq_mul`, `Matrix.planarSpectralProj`, `Matrix.planarSpectralProj_def`, `Matrix.planarSpectralProj_apply`, `Matrix.planarSpectralProj_add_symm`, `Matrix.planarSpectralProj_sq`, `Matrix.planarSpectralProj_mul_symm`, `Matrix.planarSpectralProj_symm_mul`, `Matrix.pow_fin_two_eq_planarSpectralProj`, `Matrix.pow_fin_two_of_one_and_eigenvalue`, `Matrix.pow_fin_two_eq_spectralProj_add`: exact closed-form expressions for `M ^ n` and general spectral idempotents over a field when the two eigenvalues are distinct.
- `Matrix.spectralProjFinTwo`, `Matrix.spectralProjFinTwo_def`, `Matrix.spectralProjFinTwo_eq_planarSpectralProj`, `Matrix.spectralProjFinTwo_apply`, `Matrix.sub_smul_eq_spectralProjFinTwo`, `Matrix.pow_fin_two_eq_spectralProjFinTwo_add`, `Matrix.pow_fin_two_eq_spectralProjFinTwo_add_one_sub`: spectral projection `(1 - μ₂)⁻¹ • (M - μ₂ • 1)` and its entrywise and power-decomposition APIs.
- `Matrix.spectralProjFinTwo_sq`, `Matrix.mul_spectralProjFinTwo`, `Matrix.spectralProjFinTwo_mul`, `Matrix.mulVec_spectralProjFinTwo_fixed`, `Matrix.trace_spectralProjFinTwo`, `Matrix.det_spectralProjFinTwo`: idempotence, left/right `M`-invariance, fixed-vector property, unit trace, and zero determinant of `Matrix.spectralProjFinTwo` when `μ₂ ≠ 1`.
- `Matrix.tendsto_pow_fin_two_of_one_and_abs_lt_one`, `Matrix.tendsto_pow_mulVec_fin_two_of_one_and_abs_lt_one`: matrix-power and orbit convergence as `n → ∞` when `|μ₂| < 1`.
- `Matrix.finTwoContractingWitness`, `Matrix.finTwoContractingWitness_def`, `Matrix.finTwoContractingWitness_pos`, `Matrix.finTwoContractingWitness_col_sum`, `Matrix.trace_finTwoContractingWitness`, `Matrix.det_finTwoContractingWitness`, `Matrix.charpoly_finTwoContractingWitness`, `Matrix.spectralProjFinTwo_finTwoContractingWitness`, `Matrix.tendsto_pow_finTwoContractingWitness`, `Matrix.tendsto_pow_mulVec_finTwoContractingWitness`: strictly positive column-stochastic contracting witness and its matrix and vector-orbit limits.
- `Matrix.finTwoSwapMatrix`, `Matrix.finTwoSwapMatrix_def`, `Matrix.trace_finTwoSwapMatrix`, `Matrix.det_finTwoSwapMatrix`, `Matrix.abs_det_finTwoSwapMatrix`, `Matrix.pow_two_mul_finTwoSwapMatrix`, `Matrix.pow_two_mul_add_one_finTwoSwapMatrix`, `Matrix.not_exists_tendsto_pow_mulVec_finTwoSwapMatrix`, `Matrix.not_exists_tendsto_pow_finTwoSwapMatrix`, `Matrix.finTwoSwapMatrix_sharpness`: boundary `|μ₂| = 1` sharpness counterexample.
- `Matrix.finTwoShearMatrix`, `Matrix.finTwoShearMatrix_def`, `Matrix.trace_finTwoShearMatrix`, `Matrix.det_finTwoShearMatrix`, `Matrix.charpoly_finTwoShearMatrix`, `Matrix.pow_finTwoShearMatrix_eq`, `Matrix.pow_finTwoShearMatrix_zero_one`, `Matrix.pow_finTwoShearMatrix_mulVec_e1`, `Matrix.not_exists_tendsto_pow_mulVec_finTwoShearMatrix`, `Matrix.not_exists_tendsto_pow_finTwoShearMatrix`, `Matrix.finTwoShearMatrix_sharpness`: repeated-eigenvalue `μ₁ = μ₂ = 1` Jordan shear counterexample.

**Literature-linked results**

- *theorem, exact match* — 2×2 characteristic polynomials, planar idempotent spectral projections, and closed-form matrix powers for eigenvalues 1 and λ. (55 declarations; Horn & Johnson 1991; Seneta 1981; Berman & Plemmons 1994)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Seneta 1981](https://doi.org/10.1007/0-387-32792-4), *Non-negative Matrices and Markov Chains*


### Finite and Infinite-Dimensional Volterra Surjectivity and Orthogonality Preservation

`PaperLib.Dynamics.QuadraticStochastic.VolterraSurjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/QuadraticStochastic/VolterraSurjectivity.lean) · 25 public theorems · 5 definitions · 954 lines

This module establishes the global surjectivity theory of Volterra and permuted-Volterra discrete quadratic stochastic operators (DQSOs) on the $\ell^1(E)$ probability simplex `Dynamics.lpSimplex E`, together with basis-permutation rigidity on arbitrary sets, the finite-dimensional three-way equivalence, the infinite-dimensional countable-state equivalence under basis permutation, sufficient Volterra-subsequence surjectivity, and infinite-dimensional separation counterexamples:

- Necessary diagonal unit witnesses (`Dynamics.HereditaryMatrix.exists_diag_eq_one_of_surjOn`), basis-permutation rigidity via `Dynamics.HereditaryMatrix.isPermVolterraFor_symm_of_surjOn_of_eval_lpStdBasis`, `Dynamics.HereditaryMatrix.IsPermVolterraFor.eq_symm_of_eval_lpStdBasis`, and `Dynamics.HereditaryMatrix.isPermVolterraFor_symm_of_isOrthogonalityPreserving_of_eval_lpStdBasis` together with global rigidity of surjective orthogonality-preserving DQSOs on arbitrary sets (`Dynamics.HereditaryMatrix.isPermVolterra_of_surjOn_of_isOrthogonalityPreserving`).
- Finite-dimensional surjectivity of Volterra and permuted-Volterra DQSOs and the three-way equivalence between orthogonality preservation, surjectivity on `Dynamics.lpSimplex E`, and permuted-Volterra structure (`Dynamics.HereditaryMatrix.tfae_finite`).
- Infinite-dimensional surjectivity of Volterra and permuted-Volterra DQSOs on countable state spaces (`Dynamics.HereditaryMatrix.surjOn_lpSimplex_of_isVolterra`, `Dynamics.HereditaryMatrix.surjOn_lpSimplex_of_isPermVolterra`), proved via finite-face Brouwer approximations, sequential compactness in $[0, 1]^{\mathbb{N}}$, and skew-symmetric partial-sum conservation (`Dynamics.HereditaryMatrix.IsVolterra.sum_eval_le`) preventing escape of mass.
- Four-way equivalence for basis-permuting DQSOs on countable state spaces (`Dynamics.HereditaryMatrix.tfae_of_eval_lpStdBasis`), a $3$-cycle witness separating $\pi^{-1}$-Volterra from $\pi$-Volterra (`Dynamics.exists_basisPerm_surjOn_not_isPermVolterraFor_self`), sufficient Volterra-subsequence surjectivity (`Dynamics.HereditaryMatrix.surjOn_lpSimplex_of_subseq_volterra`), and dyadic-splitting and one-sided shift DQSOs on $\mathbb{N}$ separating orthogonality preservation and surjectivity (`Dynamics.exists_isOrthogonalityPreserving_not_surjOn_nat`, `Dynamics.exists_surjOn_not_isOrthogonalityPreserving_nat`).

**Main declarations**

- `Dynamics.HereditaryMatrix.exists_diag_eq_one_of_surjOn`, `Dynamics.HereditaryMatrix.isPermVolterraFor_symm_of_surjOn_of_eval_lpStdBasis`, `Dynamics.HereditaryMatrix.IsPermVolterraFor.eq_symm_of_eval_lpStdBasis`, `Dynamics.HereditaryMatrix.isPermVolterra_of_surjOn_of_isOrthogonalityPreserving`, and `Dynamics.HereditaryMatrix.isPermVolterraFor_symm_of_isOrthogonalityPreserving_of_eval_lpStdBasis` establishing diagonal unit witnesses and basis-permutation rigidity on arbitrary state spaces.
- `Dynamics.HereditaryMatrix.surjOn_lpSimplex_of_isVolterra_finite`, `Dynamics.HereditaryMatrix.surjOn_lpSimplex_of_isPermVolterra_finite`, `Dynamics.HereditaryMatrix.tfae_finite`, `Dynamics.HereditaryMatrix.isOrthogonalityPreserving_iff_surjOn_finite`, `Dynamics.HereditaryMatrix.surjOn_iff_isPermVolterra_finite`, `Dynamics.HereditaryMatrix.isOrthogonalityPreserving_iff_isPermVolterra_finite`: finite-dimensional surjectivity and three-way equivalence.
- `Dynamics.HereditaryMatrix.IsVolterra.sum_eval_le`, `Dynamics.HereditaryMatrix.surjOn_lpSimplex_of_isVolterra`, `Dynamics.HereditaryMatrix.surjOn_lpSimplex_of_isPermVolterra`: skew-symmetric finite-face bound and countable-state Volterra and permuted-Volterra surjectivity.
- `Dynamics.HereditaryMatrix.tfae_of_eval_lpStdBasis`, `Dynamics.exists_basisPerm_surjOn_not_isPermVolterraFor_self`, `Dynamics.HereditaryMatrix.coeff_subseq_diag_eq_one`, `Dynamics.HereditaryMatrix.injective_of_pullback_isVolterra`, `Dynamics.HereditaryMatrix.surjOn_lpSimplex_of_subseq_volterra`, `Dynamics.exists_isOrthogonalityPreserving_not_surjOn_nat`, `Dynamics.exists_surjOn_not_isOrthogonalityPreserving_nat`: countable basis-permuting equivalence, Volterra-subsequence surjectivity, and infinite-dimensional separations on $\mathbb{N}$.

**Literature-linked results**

- *theorem, exact match* — Finite- and countable-dimensional equivalence between simplex surjectivity, orthogonality preservation, and permutation-Volterra structure of hereditary quadratic stochastic operators. (25 declarations; Ganikhodzhaev 1993; Ganikhodzhaev, Mukhamedov & Rozikov 2011; Ganikhodjaev, Ganikhodjaev & Jamilov 2014; Lyubich 1992)

**Sources**: [Lyubich 1992](https://doi.org/10.1007/978-3-642-76211-6), *Mathematical Structures in Population Genetics*; Conway 1990, *A course in functional analysis*; [Ganikhodzhaev 1993](https://doi.org/10.1070/sm1993v076n02abeh003423), *Quadratic stochastic operators, Lyapunov functions, and tournaments*; [Ganikhodzhaev, Mukhamedov & Rozikov 2011](https://doi.org/10.1142/s0219025711004365), *Quadratic stochastic operators and processes: results and open problems*; [Ganikhodjaev, Ganikhodjaev & Jamilov 2014](https://doi.org/10.1017/etds.2013.109), *Quadratic stochastic operators and zero-sum game dynamics*


