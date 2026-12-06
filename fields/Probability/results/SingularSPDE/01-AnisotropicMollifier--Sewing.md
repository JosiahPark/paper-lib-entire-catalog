# Singular SPDE — AnisotropicMollifier – Sewing

Area `PaperLib.Probability.SingularSPDE` of DeepMind's PaperLib: 220 modules, 3,988 public theorems, 815 definitions. This file is part 1 of 2 (128 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnisotropicMollifier` | 26 | Anisotropic Vanishing-Moment Mollifiers and Taylor Remainder Bounds |
| `DecoratedTree` | 74 | Decorated Rooted Trees and the Free Tree Algebra for Singular SPDEs |
| `DiscreteHeatRosenthal/CadlagRosenthal` | 8 | Continuous-Time Càdlàg Martingale Rosenthal Inequality with Pre-Stopping and Box Exhaustion |
| `DiscreteHeatRosenthal/CadlagStopping` | 35 | Dyadic Kernel Partitions, Càdlàg Integration by Parts, and Lattice Exit-Time Stopping |
| `DiscreteHeatRosenthal/DiscreteRosenthal` | 30 | Discrete Predictable Telescoping and Dyadic Burkholder–Rosenthal Inequality |
| `DiscreteHeatRosenthal/FourierKernel` | 63 | Continuous-Time Lattice Heat Kernel on `ℤ`, Fourier Calculus, and Exponential Tail Moments |
| `DiscreteHeatRosenthal/HolderLocalLimit` | 19 | Lattice Heat Kernel Nash, Hölder, Weighted Summability, and Local CLT Estimates |
| `DiscreteHeatRosenthal/LatticeDuhamel` | 13 | Deterministic Pathwise Duhamel Formula on `ℤ` |
| `DistMollifier` | 43 | Anisotropic Refinable Mollifiers and Dyadic Kernels |
| `DistributionalReconstruction` | 79 | Hairer's Distributional Reconstruction Theorem on $\mathbb{R}^d$ |
| `DyadicExtrapolation` | 47 | Dyadic Extrapolation and Multiscale Difference Operators |
| `KpzColeHopf/ChaosHyper` | 5 | Hypercontractivity for Ordered Multiple Wiener–Itô Integrals |
| `KpzColeHopf/ClassicalHeat` | 24 | Classical Multiplicative Heat Equation on $\mathbb{T}^1$ |
| `KpzColeHopf/FeynmanKac` | 9 | Feynman–Kac Representation for the Periodic 1D Linear Multiplicative Heat Equation |
| `KpzColeHopf/HeatFlow` | 21 | Periodic 1D Heat Flow: Gaussian Representation, Smoothness, and Classical PDE |
| `KpzColeHopf/HeatKernel` | 18 | Periodic 1D Heat Kernel: Poisson Summation, Semigroup, and Increment Estimates |
| `KpzColeHopf/KolmogorovField` | 18 | 2D Kolmogorov Continuity and Uniform Tightness on $[0, T] \times \mathbb{T}^1$ |
| `KpzColeHopf/KpzConvergence` | 4 | Strict Positivity and Cole–Hopf Convergence for the 1D KPZ Equation on $\mathbb{T}^1$ |
| `KpzColeHopf/MildShe` | 21 | Unique Mild Itô–Walsh Solution for the Periodic 1D Multiplicative SHE |
| `KpzColeHopf/MollifiedNoise` | 1 | Smooth Modifications of Mollified Periodic 1D Space-Time White Noise |
| `KpzColeHopf/PathKernelBounds` | 13 | Path-Space Kernel and Quadratic Variation Bounds for Mollified SHE |
| `KpzColeHopf/PathMarkovBounds` | 2 | Markov Moment and Spatial Increment Bounds for Torus Brownian Motion |
| `KpzColeHopf/PathNoise` | 25 | Feynman–Kac Path Noise Kernel, White-Noise Fubini, and KPZ Counterterms |
| `KpzColeHopf/PicardHeat` | 8 | Global Picard Iteration and Classical Existence for Periodic 1D Linear Heat and KPZ Equations |
| `KpzColeHopf/RenormBlockApprox` | 3 | Block Stripping and Factorization for the Renormalized Weight |
| `KpzColeHopf/RenormBlocks` | 17 | Block Decomposition and Single-Block Asymptotics for KPZ Renormalization |
| `KpzColeHopf/RenormBounds` | 6 | Torus-Wraparound, Uniform Moment, and Small-Interval Bounds for KPZ Renormalization |
| `KpzColeHopf/RenormCov` | 16 | Mollifier Autocorrelation and Periodized Covariance Identity |
| `KpzColeHopf/RenormFactor` | 2 | Weak Convergence of the Renormalized Feynman–Kac Weight |
| `KpzColeHopf/RenormScaling` | 16 | Scaling and Sub-Gaussian MGF Bounds for KPZ Renormalization |
| `KpzColeHopf/SheChaos` | 22 | Wiener Chaos Kernels for the 1D Periodic Multiplicative SHE |
| `KpzColeHopf/SheChaosApprox` | 9 | Wiener Chaos Expansion for the Mollified 1D Multiplicative SHE |
| `KpzColeHopf/SheChaosBounds` | 10 | Uniform Chaos Norm and Spatial Increment Bounds for the Mollified SHE |
| `KpzColeHopf/SheChaosTightness` | 3 | Uniform Space-Time Chaos Tightness and $L^{48}$ Kolmogorov Bounds |
| `KpzColeHopf/SheChaosTime` | 11 | Shifted Covariance, Head Noise Kernel, and Temporal Chaos Bounds (Terms 1–2) |
| `KpzColeHopf/SheConvergence` | 10 | Uniform Convergence in Probability for the Mollified 1D Multiplicative SHE |
| `KpzColeHopf/SheKernelLimit` | 1 | Strong $L^2(\Delta_n)$ Convergence of Approximating SHE Chaos Kernels |
| `KpzColeHopf/SheMultiTime` | 2 | Multi-Time Feynman–Kac Weak Convergence |
| `KpzColeHopf/SheSmoothBound` | 7 | Uniform Spatial Smoothing Bounds for Approximating SHE Chaos Kernels |
| `KpzColeHopf/SheSpatialSmooth` | 10 | Coordinatewise Spatial Gaussian Smoothing of SHE Chaos Kernels |
| `KpzColeHopf/WalshIntegral` | 29 | Periodic Walsh Stochastic Integral and Canonical White-Noise Filtration |
| `KpzColeHopf/WalshPredictable` | 3 | Predictability Criteria for Periodic Walsh Integrands |
| `KpzColeHopf/WickExpansion` | 9 | Iterated Walsh Integrals and Wick Exponential Chaos Expansion |
| `KpzColeHopf/WienerChaos` | 29 | Ordered Wiener Chaos for Periodic Space-Time White Noise |
| `KpzColeHopf/WienerPathLaw` | 23 | Path-Space Distribution and Block Independence for `gluedWienerProcess` |
| `LyonsCorollaries` | 80 | Step-2 Geometric Rough Paths, Wong–Zakai Convergence, and Stroock–Varadhan Support |
| `LyonsLimit` | 44 | Lyons's Universal Limit Theorem for Geometric Rough Paths |
| `MicroscopicLimit/BoxProximity` | 9 | Time-Grid Increment Bounds and Compact-Box Proximity in Probability |
| `MicroscopicLimit/CadlagUpgrade` | 6 | Doob's $L^m$ Maximal Inequality and Right-Continuous Càdlàg Semimartingale Upgrade |
| `MicroscopicLimit/CompactPaths` | 19 | Piecewise-Linear Space-Time Path Approximations and $L^{32}$ Increment Estimates |
| `MicroscopicLimit/CoordMartingale` | 14 | Canonical Coordinate Filtrations, Trig-Cylinder Martingale Criteria, and Weak-Limit Transfer |
| `MicroscopicLimit/DuhamelBounds` | 16 | Uniform-in-`N` Rescaled Discrete Heat Kernel Moments and Difference Bounds |
| `MicroscopicLimit/DuhamelIncrements` | 13 | Stochastic Duhamel Increment Helpers for Microscopic SHE Solutions |
| `MicroscopicLimit/DuhamelRep` | 7 | Pathwise Exponential Growth, Lattice Duhamel Representation, and Martingale Bounds |
| `MicroscopicLimit/FieldIncrements` | 6 | Temporal Drift and Initial-Data $L^{32}$ Increment Bounds |
| `MicroscopicLimit/IncrementBounds` | 16 | Duhamel Drift $L^{32}$ Spatial Increment Bounds for Microscopic Lattice SHE |
| `MicroscopicLimit/InterpBridge` | 3 | Upgraded Weak-Pairing Increment Bounds |
| `MicroscopicLimit/IntervalBounds` | 7 | Microscopic Interval Sup and Oscillation Bounds via Doob and Rosenthal |
| `MicroscopicLimit/KernelMoment` | 17 | Uniform-in-`N` Weighted Discrete Heat Kernel Bounds and Narrow-Wedge Volterra Helpers |
| `MicroscopicLimit/LimitSolution` | 2 | Full-Sequence Convergence and Dembo–Tsai Scaling-Limit Assembly |
| `MicroscopicLimit/MartingaleBridge` | 13 | Rescaled Martingale and Covariation Bridge |
| `MicroscopicLimit/NarrowDuhamel` | 4 | Narrow-Wedge Mollified Duhamel Identities |
| `MicroscopicLimit/NarrowEnvelope` | 4 | Positive-Exponential Tilted Narrow-Wedge Envelopes |
| `MicroscopicLimit/NarrowGridProx` | 3 | Positive-Time Narrow-Wedge Grid-Ceiling Proximity |
| `MicroscopicLimit/NarrowGrowth` | 3 | Narrow-Wedge Gaussian Growth and Limit-Solution Assembly |
| `MicroscopicLimit/NarrowInit` | 4 | Narrow-Wedge Initial Trace and Fatou Moment Bounds |
| `MicroscopicLimit/NarrowMartingale` | 2 | Positive-Time Narrow-Wedge SHE Martingale Identification |
| `MicroscopicLimit/NarrowNuEnv` | 3 | Limit-Law Positive-Exponential Spatial Envelopes |
| `MicroscopicLimit/NarrowTilt` | 15 | Truncated Positive-Exponential Tilt Bounds for Microscopic Narrow-Wedge SHE |
| `MicroscopicLimit/NarrowTiltNoise` | 2 | Truncated Tilt Noise Bound for Microscopic Narrow-Wedge SHE |
| `MicroscopicLimit/NarrowWedgePairing` | 5 | Narrow-Wedge Initial, Drift, and Envelope $L^2$ Bounds |
| `MicroscopicLimit/NearBridge` | 15 | Near-Stationary Martingale Bridge |
| `MicroscopicLimit/NearLimitSol` | 10 | Time-Grid Ceiling Helpers and Discrete Martingale Proximity |
| `MicroscopicLimit/NearMartingale` | 16 | Near-Stationary Martingale-Problem Preliminaries |
| `MicroscopicLimit/NearMoments` | 13 | Moment Bounds and Coordinate Adaptedness for Near-Stationary Approximations |
| `MicroscopicLimit/NearSolution` | 2 | Near-Stationary Quadratic Martingale Proximity |
| `MicroscopicLimit/NoiseIncrements` | 10 | Spatial and Temporal $L^{32}$ Increment Bounds for Duhamel Noise Term |
| `MicroscopicLimit/PathInterp` | 13 | Patched Continuous Space-Time Interpolants and Tightness |
| `MicroscopicLimit/PathTightness` | 26 | Path-Space Tightness and Subsequential Weak Convergence |
| `MicroscopicLimit/PosErrorBridge` | 6 | Positive-Time Narrow-Wedge Error Vanishing Bridge |
| `MicroscopicLimit/PosMartBridge` | 26 | Positive-Time Narrow-Wedge Martingale Bridge |
| `MicroscopicLimit/PosMartProx` | 4 | Positive-Time Narrow-Wedge Martingale Proximity |
| `MicroscopicLimit/PosQuadProx` | 2 | Positive-Time Narrow-Wedge Quadratic Martingale Proximity |
| `MicroscopicLimit/PosSpaceTime` | 3 | Temporal, Positive-Time, and Nearest-Neighbor Space-Time $L^{32}$ Bounds |
| `MicroscopicLimit/Predicates` | 28 | Microscopic Lattice SHE Operators, Diffusive Rescaling, and Unbundled Predicates |
| `MicroscopicLimit/SpaceTimeBounds` | 22 | Positive-Time Initial Bounds and Near-Stationary Spatial $L^{32}$ Estimates |
| `MicroscopicLimit/SpatialPairing` | 7 | Spatial Pairing and Rescaled Filtrations |
| `MicroscopicLimit/TimeDiagBounds` | 4 | Time-Diagonal $L^2$ Orthogonality and Rosenthal Moment Bounds |
| `MicroscopicLimit/UpgradedBounds` | 6 | Covariation Dominance and Upgraded Rosenthal/L² Wrappers |
| `MicroscopicLimit/WeakPairing` | 20 | Microscopic Weak-Pairing $L^2$ Helpers |
| `MicroscopicLimit/WholeLineLimit` | 2 | Whole-Line SHE Martingale-Problem Identification |
| `MicroscopicSHE` | 31 | Dembo–Tsai Microscopic-to-Continuum Stochastic Heat Equation Scaling Limits |
| `NegReconstructionProof` | 1 | Proof of Hairer's Negative-Regularity Distributional Reconstruction Theorem |
| `PamBernstein` | 37 | Periodic Derivatives, Bernstein Inequalities, Hölder Embeddings, and Bessel Inverse |
| `PamBonyBounds` | 46 | Periodic Bony Paraproduct, Resonant Product, and Young Product Bounds on $\mathbb{T}^2$ |
| `PamCommutator` | 3 | Gubinelli–Imkeller–Perkowski Three-Term Commutator on $\mathbb{T}^2$ |
| `PamDuhamel` | 26 | Periodic Duhamel Heat Integral and Parabolic Schauder Theory |
| `PamEquation` | 24 | Paracontrolled Distributions, Enhanced Noise, and 2D PAM Equations |
| `PamFixedPoint` | 20 | Paracontrolled Picard Operators and Contraction Estimate for 2D PAM |
| `PamGlobal` | 5 | Global-in-Time 2D PAM Paracontrolled Well-Posedness and Stability |
| `PamHeatKernel` | 10 | Periodic Heat Semigroup Decay, Parabolic Smoothing, and Little-Besov Continuity |
| `PamKernelBounds` | 48 | Periodic Multiplier Kernels and Littlewood–Paley Bounds on $\mathbb{T}^2$ |
| `PamLocalSol` | 4 | Local Paracontrolled Mild Solutions for 2D PAM |
| `PamParacontrol` | 6 | Paracontrolled Duhamel–Paraproduct Commutator Bounds and Continuity |
| `PamPointwise` | 19 | Pointwise Bony–Young Products and Finite-Frequency Distributions on $\mathbb{T}^2$ |
| `PamProduct` | 15 | Commutator Algebra, Laplacian–Paraproduct Commutator, and PAM Renormalized Product |
| `PamSchauder` | 7 | Parabolic Schauder Estimates and Continuity for `torusDuhamelIntegral` |
| `PamStability` | 3 | Local Lipschitz Stability in Enhanced Noise for 2D PAM |
| `PamWellPosed` | 4 | Classical–Mild Equivalence for Smooth Noise and Complete Proof of 2D PAM Well-Posedness |
| `ParacontrolledCalculus` | 18 | Gubinelli–Imkeller–Perkowski Paracontrolled Calculus and the 2D Parabolic Anderson Model |
| `Paraproduct` | 79 | Bony Paraproducts, Resonant Thresholds, and Paracontrolled Commutators |
| `PolynomialReconstruction` | 56 | Anisotropic Polynomial Models, Classical Recovery, and Negative-Regularity Reconstruction |
| `PosReconstructionProof` | 1 | Proof of Hairer's Distributional Reconstruction Theorem ($\gamma > 0$) (under standard Lean |
| `RegularityStructure` | 88 | Hairer's Regularity Structures, Analytical Models, and Metric Reconstruction |
| `RoughBootstrap` | 22 | Smooth Signature Controls and Single-Path Bootstrap for Classical RDE Solutions |
| `RoughCoarsening` | 8 | Smooth Signature $p$-Variation Continuity and Multiplicative Coarsening |
| `RoughControlPatch` | 36 | Subinterval $p$-Variation, Controls, and Chen Multiplicative Patching |
| `RoughLipschitz` | 2 | Local Contraction and Global Lipschitz Estimate for Smooth RDE Solutions |
| `RoughPathComplete` | 2 | Classical RDE Existence and Lyons's Universal Limit Theorem |
| `RoughTaylorBound` | 31 | Quantitative Taylor-Form Bounds and Uniform-Mesh Convergence |
| `RoughTaylorCalc` | 24 | Multivariate Derivative Symmetry and $\mathrm{Lip}(\gamma)$ Product Regularity |
| `RoughTaylorDefect` | 12 | Two-Path Chen Defect Bound and Uniform-Mesh Convergence for Taylor Approximants |
| `RoughTaylorForm` | 39 | Truncated Taylor-Form Approximation and Algebraic Defect Identities |
| `RoughTaylorRem` | 10 | Multivariate Scalar Taylor Polynomials and Two-Path Remainder Estimates |
| `RoughTensorAlgebra` | 42 | Truncated Tensor Algebra, Rough-Path Completeness, and Signature Shuffles |
| `RoughVariation` | 56 | Stein–Lyons Regularity, Truncated Tensors, and Geometric $p$-Rough Paths |
| `Sewing/Additivity` | 15 | Sewing Additivity, Uniqueness, Hölder Inheritance, and Critical Divergence |
| `Sewing/Basic` | 62 | Sewing Coboundary Calculus, Dyadic Refinements, and Gubinelli's Sewing Map |

### Anisotropic Vanishing-Moment Mollifiers and Taylor Remainder Bounds

`PaperLib.Probability.SingularSPDE.AnisotropicMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/AnisotropicMollifier.lean) · 26 public theorems · 3 definitions · 1,233 lines

This module provides the analytic mollifier toolkit for the Caravenna–Zambotti proof of Hairer's negative-regularity distributional reconstruction theorem:

1. Dyadic scales `dyadScale` and a compactly supported smooth product mollifier `ρ ∈ 𝓓(ℝ^d, ℝ)` with unit integral and vanishing moments up to order `M` via a 1D Vandermonde linear combination.
2. Test-function convolution `convTest`, Young's inequality, LF-topology convergence of anisotropically rescaled mollifications, and the symmetric-square telescoping identity.
3. Vanishing-moment Taylor remainder bounds for `(ρ_{n+1} - ρ_n) ⋆ ψ`.

**Public declarations** (extracted from source; the module docstring lists none)

`dyadScale`, `convTest`

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*


### Decorated Rooted Trees and the Free Tree Algebra for Singular SPDEs

`PaperLib.Probability.SingularSPDE.DecoratedTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DecoratedTree.lean) · 74 public theorems · 24 definitions · 876 lines

This module develops unordered rooted decorated trees `ProbabilityTheory.DecoratedTree D E` with vertex decorations in `D` and edge decorations in `E`, their root-amalgamation commutative monoid structure, edge-planting operators $\mathcal{I}_a$, additive homogeneities, combinatorial symmetry factors $S(\tau)$, the free commutative tree algebra `ProbabilityTheory.TreeAlgebra R D E`, its universal multiplicative extension, and the symmetry-factor inner product, all proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.DecoratedTree`, `ProbabilityTheory.DecoratedTree.node`, `ProbabilityTheory.DecoratedTree.rootDec`, `ProbabilityTheory.DecoratedTree.branches`, `ProbabilityTheory.decoratedTreeEquiv`, `ProbabilityTheory.DecoratedTree.inductionOn`, `ProbabilityTheory.DecoratedTree.vertexCount`, `ProbabilityTheory.instDecidableEqDecoratedTree`: unordered rooted decorated trees, canonical decomposition, induction, vertex count, and decidable equality.
- `ProbabilityTheory.instCommMonoidDecoratedTree`, `ProbabilityTheory.pureRoot`, `ProbabilityTheory.plant`, `ProbabilityTheory.IsPlanted`, `ProbabilityTheory.eq_pureRoot_mul_prod_plant`, `ProbabilityTheory.treeDeg`: root-amalgamation monoid, pure root decorations $X^d$, planting $\mathcal{I}_a$, unique factorization, and additive homogeneities.
- `ProbabilityTheory.symmFactor`, `ProbabilityTheory.symmFactor_pos`, `ProbabilityTheory.symmFactor_cherry_eq_two`, `ProbabilityTheory.symmFactor_plant_mul_plant_of_ne`, `ProbabilityTheory.TreeAlgebra`, `ProbabilityTheory.treeBasis`, `ProbabilityTheory.evalTreeMul`, `ProbabilityTheory.liftTreeAlgHom`, `ProbabilityTheory.symmPairing`, `ProbabilityTheory.eq_sum_symmPairing_div_symmFactor`: symmetry factors $S(\tau)$, free tree algebra, universal multiplicative extension, and symmetry-factor inner product.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Continuous-Time Càdlàg Martingale Rosenthal Inequality with Pre-Stopping and Box Exhaustion

`PaperLib.Probability.SingularSPDE.DiscreteHeatRosenthal.CadlagRosenthal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DiscreteHeatRosenthal/CadlagRosenthal.lean) · 8 public theorems · 0 definitions · 1,427 lines

This module develops the continuous-time dyadic $p = 2^r$ Burkholder–Rosenthal inequality for smooth deterministic space-time kernels integrated against càdlàg lattice martingales on $[a, b] \times \mathbb{Z}$, combining fixed-mesh discrete dyadic Rosenthal bounds, martingale covariation bracket dominance, dominated càdlàg mesh passage ($n \to \infty$), pre-stopping via `ProbabilityTheory.DiscreteHeat.latticeExitTime` ($K \to \infty$), and lattice-box exhaustion ($L \to \infty$).

**Main declarations**

- `ProbabilityTheory.DiscreteHeat.integral_partialSups_dyadicKernelSum_dyadic_pow_le`: fixed-mesh dyadic $p = 2^r$ Burkholder–Rosenthal inequality for `dyadicKernelSum` under a predictable dominating variance density $V$.
- `ProbabilityTheory.DiscreteHeat.condExp_sq_dyadic_increment_le_of_bracket`: derives conditional square-increment dominance from a martingale covariation bracket and a pointwise kernel bound.
- `ProbabilityTheory.DiscreteHeat.lintegral_pathwiseKernelIntegral_of_dominated_cadlag_rosenthal`: continuous-time dyadic Rosenthal inequality (`lintegral` form) under a dominated càdlàg increment majorant via Fatou's lemma and dominated convergence on the vanishing jump overshoot.
- `ProbabilityTheory.DiscreteHeat.lintegral_pathwiseKernelIntegral_of_stopped_seq_rosenthal`, `ProbabilityTheory.DiscreteHeat.integral_pathwiseKernelIntegral_of_stopped_seq_rosenthal`: pre-stopping limit ($K \to \infty$) in `lintegral` and Bochner `integral` forms (including $L^{2 \cdot 2^r}$ integrability).
- `ProbabilityTheory.DiscreteHeat.integral_pathwiseKernelIntegral_cadlag_martingale_rosenthal`: end-to-end unstopped continuous-time càdlàg martingale Rosenthal inequality via `latticeExitTime` pre-stopping.
- `ProbabilityTheory.DiscreteHeat.integral_limit_latticeBox_rosenthal`: lattice-box exhaustion ($L \to \infty$) transferring the Rosenthal bound along convergence in measure.
- `ProbabilityTheory.DiscreteHeat.exists_nontrivial_cadlag_martingale_rosenthal_witness`: concrete probabilistic non-vacuity witness on the fair-coin `Bool` space.

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Rosenthal 1970](https://doi.org/10.1007/bf02771562), *On the subspaces of L^p (p > 2) spanned by sequences of independent random variables*; [Hitczenko 1990](https://doi.org/10.1214/aop/1176990639), *Best Constants in Martingale Version of Rosenthal's Inequality*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Dyadic Kernel Partitions, Càdlàg Integration by Parts, and Lattice Exit-Time Stopping

`PaperLib.Probability.SingularSPDE.DiscreteHeatRosenthal.CadlagStopping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DiscreteHeatRosenthal/CadlagStopping.lean) · 35 public theorems · 6 definitions · 1,149 lines

Flags: 1 formalization caveat

This module develops deterministic dyadic-partition integration by parts and jump bounds for càdlàg lattice paths on $[a, b] \times \mathbb{Z}$, together with the open-threshold spatial box exit time `ProbabilityTheory.DiscreteHeat.latticeExitTime`, left-limit overshoot jump bounds, stopping-time measurability under right-continuous filtrations, and optional stopping for right-continuous $L^p$ martingales ($1 \le p \le \infty$).

**Main declarations**

- `ProbabilityTheory.DiscreteHeat.dyadicGridPoint`, `ProbabilityTheory.DiscreteHeat.latticeBox`, `ProbabilityTheory.DiscreteHeat.dyadicKernelSum`, `ProbabilityTheory.DiscreteHeat.pathwiseKernelIntegral`: dyadic time partitions on $[a, b]$, symmetric lattice boxes $[-L, L] \cap \mathbb{Z}$, discrete dyadic kernel sums, and the integration-by-parts pathwise stochastic integral functional.
- `ProbabilityTheory.DiscreteHeat.intervalIntegrable_deriv_mul_sub_of_isCadlag`, `ProbabilityTheory.DiscreteHeat.tendsto_dyadicKernelSum_pathwiseKernelIntegral`, `ProbabilityTheory.DiscreteHeat.tendsto_subseq_Iio_leftLim`, `ProbabilityTheory.DiscreteHeat.nhdsWithin_Iio_inter_Icc_neBot`, `ProbabilityTheory.DiscreteHeat.eventually_max_dyadic_increment_le_of_isCadlag`, `ProbabilityTheory.DiscreteHeat.eventually_sup_dyadic_increment_pow_le_of_isCadlag`: pathwise convergence of dyadic kernel sums, left-limit filter helpers, and dyadic-mesh jump control for càdlàg paths.
- `ProbabilityTheory.DiscreteHeat.latticeExitTime`, `ProbabilityTheory.DiscreteHeat.isCadlag_stopped_Icc`, `ProbabilityTheory.DiscreteHeat.abs_stopped_jump_le_of_leftLim_bound`, `ProbabilityTheory.DiscreteHeat.eventually_latticeExitTime_eq_right_of_isCadlag`, `ProbabilityTheory.DiscreteHeat.isStoppingTime_latticeExitTime`, `ProbabilityTheory.DiscreteHeat.martingaleOn_stopped_of_rightContinuous_memLp`: open-threshold box exit times, overshoot jump bounds, stopping-time measurability, and optional stopping for right-continuous $L^p$ martingales ($1 \le p \le \infty$).
- `ProbabilityTheory.DiscreteHeat.exists_nontrivial_deterministic_cadlag_kernel_witness`: concrete deterministic jump-path non-vacuity witness on $[0, 1]$.

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Discrete Predictable Telescoping and Dyadic Burkholder–Rosenthal Inequality

`PaperLib.Probability.SingularSPDE.DiscreteHeatRosenthal.DiscreteRosenthal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DiscreteHeatRosenthal/DiscreteRosenthal.lean) · 30 public theorems · 4 definitions · 1,072 lines

Flags: 1 formalization caveat

This module develops discrete predictable telescoping moment bounds, natural-even-exponent discrete Burkholder inequalities, and the dyadic $p = 2^r$ Burkholder–Rosenthal maximal inequality for real-valued martingales and martingale-difference partial sums on finite measure spaces:

1. **Discrete predictable telescoping dual Doob / Lenglart-moment bound**: `ProbabilityTheory.DiscreteHeat.integral_sum_condExp_pow_le` and `ProbabilityTheory.DiscreteHeat.integral_sum_condExp_pow_le_of_integrable_sum` bound $\mathbb{E}[(\sum_{j < n} \mathbb{E}[a_j \mid \mathcal{F}_j])^p] \le p^p \mathbb{E}[(\sum_{j < n} a_j)^p]$ for nonnegative random variables $a_j \in L^p(\mu)$ without requiring $a_j$ to be $\mathcal{F}_j$-adapted.
2. **Maximum increment process and discrete Burkholder ($2p$)**: `ProbabilityTheory.DiscreteHeat.maxIncrementAbs` records $\max_{j < n} |X_{j+1} - X_j|$, and `ProbabilityTheory.DiscreteHeat.integral_partialSups_pow_two_mul_le_quadraticVariation` proves the natural-power discrete BDG bound at exponent $2p$ solely under $2p$-integrability of the increments.
3. **Dyadic $p = 2^r$ Burkholder–Rosenthal inequality and martingale-difference partial sums**: `ProbabilityTheory.DiscreteHeat.integral_quadraticVariation_dyadic_pow_le_rosenthal` and `ProbabilityTheory.DiscreteHeat.integral_partialSups_dyadic_pow_le_rosenthal` control the $2^r$-th moment of optional quadratic variation and the $(2 \cdot 2^r)$-th maximal moment of any zero-initial real martingale in terms of predictable quadratic variation and maximum increment moments, with ready-to-use martingale-difference partial-sum corollaries and nontrivial fair-coin witnesses.

**Main declarations**

- `ProbabilityTheory.DiscreteHeat.integral_sum_condExp_pow_le`, `ProbabilityTheory.DiscreteHeat.integral_sum_condExp_pow_le_of_integrable_sum`: discrete predictable telescoping dual Doob moment inequality for natural exponents $p \ge 1$.
- `ProbabilityTheory.DiscreteHeat.maxIncrementAbs`, `ProbabilityTheory.DiscreteHeat.memLp_maxIncrementAbs`: pathwise maximum increment magnitude $\max_{j < n} |X_{j+1}(\omega) - X_j(\omega)|$ and its $L^p$ integrability.
- `ProbabilityTheory.DiscreteHeat.partialSups_abs_eq_sup'_Iic`, `ProbabilityTheory.DiscreteHeat.integral_partialSups_pow_two_mul_le_quadraticVariation`: `Finset.sup'` representation of running maxima and natural-even-power discrete Burkholder bound.
- `ProbabilityTheory.DiscreteHeat.discreteQuadRosenthalConst`, `ProbabilityTheory.DiscreteHeat.discreteRosenthalConst`, `ProbabilityTheory.DiscreteHeat.integral_quadraticVariation_dyadic_pow_le_rosenthal`, `ProbabilityTheory.DiscreteHeat.integral_partialSups_dyadic_pow_le_rosenthal`: explicit constants and dyadic $p = 2^r$ Burkholder–Rosenthal inequalities.
- `ProbabilityTheory.DiscreteHeat.martingaleDiffPartialSum`, `ProbabilityTheory.DiscreteHeat.martingale_martingaleDiffPartialSum`, `ProbabilityTheory.DiscreteHeat.integral_partialSups_martingaleDiffPartialSum_dyadic_pow_le`, `ProbabilityTheory.DiscreteHeat.integral_partialSups_sum_martingaleDiff_dyadic_pow_le_rosenthal`: stopped partial-sum martingale associated with martingale differences and its dyadic Burkholder–Rosenthal maximal bounds.
- `ProbabilityTheory.DiscreteHeat.exists_nontrivial_integral_sum_condExp_pow_le`, `ProbabilityTheory.DiscreteHeat.exists_nontrivial_martingale_dyadic_rosenthal`: concrete nontrivial fair-coin non-vacuity witnesses.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Rosenthal 1970](https://doi.org/10.1007/bf02771562), *On the subspaces of L^p (p > 2) spanned by sequences of independent random variables*; [Hitczenko 1990](https://doi.org/10.1214/aop/1176990639), *Best Constants in Martingale Version of Rosenthal's Inequality*; [Burkholder 1973](https://doi.org/10.1214/aop/1176997023), *Distribution Function Inequalities for Martingales*


### Continuous-Time Lattice Heat Kernel on `ℤ`, Fourier Calculus, and Exponential Tail Moments

`PaperLib.Probability.SingularSPDE.DiscreteHeatRosenthal.FourierKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DiscreteHeatRosenthal/FourierKernel.lean) · 63 public theorems · 4 definitions · 983 lines

Flags: 1 formalization caveat

Formalizes the nearest-neighbor discrete Laplacian on `ℤ`, the continuous-time simple symmetric random walk (SSRW) lattice heat kernel `discreteHeatKernel` via its real Fourier integral and Poisson jump expansion, exact forward and backward lattice heat ODEs on `ℝ` and `[0, ∞)`, spatial mass conservation, strict positivity, the Chapman–Kolmogorov semigroup identity, and exponential spatial moment bounds.

**Main declarations**

- Nearest-neighbor discrete Laplacian: `ProbabilityTheory.DiscreteHeat.discreteLaplacian`, `ProbabilityTheory.DiscreteHeat.abs_discreteLaplacian_le`, `ProbabilityTheory.DiscreteHeat.tsum_mul_discreteLaplacian_eq`.
- Real Fourier & lattice heat kernel: `ProbabilityTheory.DiscreteHeat.discreteHeatFourier`, `ProbabilityTheory.DiscreteHeat.discreteHeatKernel`, `ProbabilityTheory.DiscreteHeat.discreteHeatKernel_zero_time`, `ProbabilityTheory.DiscreteHeat.discreteLaplacian_discreteHeatKernel`.
- Lattice heat ODE: `ProbabilityTheory.DiscreteHeat.hasDerivAt_discreteHeatFourier`, `ProbabilityTheory.DiscreteHeat.hasDerivAt_discreteHeatKernel`, `ProbabilityTheory.DiscreteHeat.hasDerivWithinAt_discreteHeatKernel_Ici`, `ProbabilityTheory.DiscreteHeat.not_continuousAt_discreteHeatKernel_zero_zero`, `ProbabilityTheory.DiscreteHeat.hasDerivWithinAt_discreteHeatKernel_sub`, `ProbabilityTheory.DiscreteHeat.discreteHeatKernel_eq_add_integral_discreteLaplacian`.
- SSRW, Poisson series, semigroup, & exponential moments: `ProbabilityTheory.DiscreteHeat.ssrwProb`, `ProbabilityTheory.DiscreteHeat.ssrwProb_eq_fourier`, `ProbabilityTheory.DiscreteHeat.discreteHeatKernel_eq_poisson_tsum`, `ProbabilityTheory.DiscreteHeat.discreteHeatKernel_pos`, `ProbabilityTheory.DiscreteHeat.tsum_discreteHeatKernel`, `ProbabilityTheory.DiscreteHeat.tsum_discreteHeatKernel_conv`, `ProbabilityTheory.DiscreteHeat.tsum_discreteHeatKernel_mul_exp`, `ProbabilityTheory.DiscreteHeat.tsum_discreteHeatKernel_mul_exp_abs_le`, `ProbabilityTheory.DiscreteHeat.tsum_abs_discreteLaplacian_discreteHeatKernel_mul_exp_abs_le`.

**Sources**: [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Lattice Heat Kernel Nash, Hölder, Weighted Summability, and Local CLT Estimates

`PaperLib.Probability.SingularSPDE.DiscreteHeatRosenthal.HolderLocalLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DiscreteHeatRosenthal/HolderLocalLimit.lean) · 19 public theorems · 0 definitions · 1,382 lines

Formalizes elementary trigonometric and exponential Hölder inequalities, unweighted real Fourier Nash and space-time Hölder bounds for the continuous-time lattice heat kernel on `ℤ`, exponentially weighted `ℓ¹(ℤ)` and `ℓ²(ℤ)` interpolation bounds, and uniform local central limit theorem convergence to the continuum whole-line heat kernel.

**Main declarations**

- `ProbabilityTheory.DiscreteHeat.two_div_pi_sq_mul_sq_le_one_sub_cos`, `ProbabilityTheory.DiscreteHeat.abs_cos_sub_cos_le_rpow`, `ProbabilityTheory.DiscreteHeat.abs_exp_neg_sub_exp_neg_le_rpow`, `ProbabilityTheory.DiscreteHeat.abs_one_sub_cos_sub_sq_div_two_le`: elementary trigonometric and exponential Hölder and Taylor remainder estimates.
- `ProbabilityTheory.DiscreteHeat.discreteHeatKernel_le_nash`, `ProbabilityTheory.DiscreteHeat.abs_discreteHeatKernel_sub_space_le`, `ProbabilityTheory.DiscreteHeat.abs_discreteHeatKernel_sub_time_dimensionless_le`, `ProbabilityTheory.DiscreteHeat.abs_discreteHeatKernel_sub_time_le`: unweighted real Fourier Nash and space-time Hölder estimates for `discreteHeatKernel`.
- `ProbabilityTheory.DiscreteHeat.tsum_discreteHeatKernel_weighted_l1_l2_le`, `ProbabilityTheory.DiscreteHeat.tsum_abs_discreteHeatKernel_sub_space_weighted_l1_l2_le`, `ProbabilityTheory.DiscreteHeat.tsum_abs_discreteHeatKernel_sub_time_weighted_l1_l2_le`: exponentially weighted `ℓ¹(ℤ)` and `ℓ²(ℤ)` interpolation bounds.
- `ProbabilityTheory.DiscreteHeat.tauCeti_heatKernel_half_mul_eq`, `ProbabilityTheory.DiscreteHeat.fourier_integral_eq_tauCeti_heatKernel`, `ProbabilityTheory.DiscreteHeat.exists_nat_abs_localCLT_sub_lt`, `ProbabilityTheory.DiscreteHeat.tendstoUniformlyOn_localCLT_sub`, `ProbabilityTheory.DiscreteHeat.tendstoUniformlyOn_localCLT_explicit_sub`, `ProbabilityTheory.DiscreteHeat.tendstoUniformlyOn_localCLT_explicit_box`, `ProbabilityTheory.DiscreteHeat.tendsto_localCLT_origin`, `ProbabilityTheory.DiscreteHeat.discreteHeatKernel_nash_holder_localCLT_witness`: bridge to `TauCeti.heatKernel`, real Fourier inversion, uniform Local CLT (in both `TauCeti.heatKernel` and explicit Gaussian forms, plus compact-box specialization), and concrete non-vacuity witnesses.

**Sources**: [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Corwin & Shen 2018](https://doi.org/10.1002/cpa.21744), *Open ASEP in the Weakly Asymmetric Regime*


### Deterministic Pathwise Duhamel Formula on `ℤ`

`PaperLib.Probability.SingularSPDE.DiscreteHeatRosenthal.LatticeDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DiscreteHeatRosenthal/LatticeDuhamel.lean) · 13 public theorems · 0 definitions · 994 lines

Formalizes the deterministic and pathwise Duhamel variation-of-constants formula on $\mathbb{Z}$ for càdlàg lattice evolutions driven by the nearest-neighbor discrete Laplacian, integrable drift, and càdlàg martingale or noise increments under sub-Poisson summability and exponential spatial growth.

**Main declarations**

- Càdlàg regularity and Fubini integration by parts: `exists_abs_le_of_isCadlag`, `intervalIntegrable_of_isCadlag`, `mul_intervalIntegral_eq_add_integral_deriv_mul`, `site_discreteHeat_variation_of_constants`.
- Sub-Poisson and exponential-growth Duhamel formulas: `tsum_discreteHeatKernel_zero_mul`, `discreteHeat_duhamel_of_summable`, `discreteHeat_duhamel`, `discreteHeat_duhamel_fubini`, `discreteHeat_duhamel_noise_tsum_eq_integral`.
- Noiseless Duhamel, homogeneous uniqueness, and càdlàg jump witnesses: `discreteHeat_duhamel_of_zero_martingale`, `eq_tsum_discreteHeatKernel_of_heatEq`, `discreteHeat_duhamel_const_one_witness`, `discreteHeat_duhamel_jump_witness`.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Anisotropic Refinable Mollifiers and Dyadic Kernels

`PaperLib.Probability.SingularSPDE.DistMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DistMollifier.lean) · 43 public theorems · 6 definitions · 862 lines

This module develops anisotropic dilations and rescaled test functions on $\mathbb{R}^d$, test-function convolution with derivative and LF-topology convergence estimates, iterated dyadic convolution kernels, and the existence of compactly supported smooth refinable anisotropic mollifiers.

**Main declarations**

- `ProbabilityTheory.anisoDil`, `ProbabilityTheory.anisoDilCLE`, `ProbabilityTheory.anisoScale`: inverse anisotropic dilations and anisotropically rescaled test functions on $\mathbb{R}^d$.
- `ProbabilityTheory.convTF`, `ProbabilityTheory.tendsto_convTF_of_shrinking`: convolution of test functions in $\mathcal{D}(\mathbb{R}^d, \mathbb{R})$, derivative bounds, and convergence in the LF topology under shrinking mollifiers.
- `ProbabilityTheory.dScale`, `ProbabilityTheory.iterKern`: dyadic rescaling and iterated dyadic convolution kernels.
- `ProbabilityTheory.exists_refinable_mollifier`: existence of even nonnegative compactly supported smooth kernels $\varrho, \phi_0 \in \mathcal{D}(\mathbb{R}^d, \mathbb{R})$ satisfying the exact dyadic refinement equation $\phi_0 = \varrho_{1/2} \star \phi_{1/2}$.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*


### Hairer's Distributional Reconstruction Theorem on $\mathbb{R}^d$

`PaperLib.Probability.SingularSPDE.DistributionalReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DistributionalReconstruction.lean) · 79 public theorems · 15 definitions · 1,427 lines

This module develops anisotropic scalings $\mathfrak{s} \in \mathbb{N}_{>0}^d$, scaled distances $d_{\mathfrak{s}}(x, y) = \sum_{i=1}^d |x_i - y_i|^{1/\mathfrak{s}_i}$, rescaled test functions $\varphi_x^\lambda(y) = \lambda^{-|\mathfrak{s}|} \varphi(\Lambda_{\mathfrak{s},\lambda}^{-1}(y-x))$ in $\mathcal{D}(\mathbb{R}^d, \mathbb{R})$, distributional models $(\Pi, \Gamma)$ in $\mathcal{D}'(\mathbb{R}^d, \mathbb{R})$, modelled distributions $\mathcal{D}^\gamma(\Gamma)$, reconstruction bounds, local $\mathcal{C}_{\mathfrak{s}}^\alpha$ spaces, Hairer's distributional reconstruction theorem (`hairer_distributional_reconstruction`) with its uniqueness, linearity, and regularity corollaries, explicit base cases, and sharp non-uniqueness for $\gamma \le 0$.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsScaling`, `PaperLib.ProbabilityTheory.scalingDim`, `PaperLib.ProbabilityTheory.scaledDist`, `PaperLib.ProbabilityTheory.scalingInvApply`, `PaperLib.ProbabilityTheory.scaledTestFunction`, `PaperLib.ProbabilityTheory.integral_scaledTestFunction`, `PaperLib.ProbabilityTheory.IsUnitBallTestFunction`, `PaperLib.ProbabilityTheory.exists_nonneg_isUnitBallTestFunction_integral_pos`: anisotropic scaling geometry and unit-ball test functions on $\mathbb{R}^d$.
- `PaperLib.ProbabilityTheory.IsDistributionalModel`, `PaperLib.ProbabilityTheory.IsDistModelledDistribution`, `PaperLib.ProbabilityTheory.HasReconstructionBound`, `PaperLib.ProbabilityTheory.HasLocalHolderRegularity`: distributional models, modelled distributions, reconstruction bounds, and local $\mathcal{C}_{\mathfrak{s}}^\alpha$ regularity.
- `PaperLib.ProbabilityTheory.hairer_distributional_reconstruction`, `PaperLib.ProbabilityTheory.distributionalReconstruct`, `PaperLib.ProbabilityTheory.hasReconstructionBound_distributionalReconstruct`, `PaperLib.ProbabilityTheory.eq_distributionalReconstruct_of_hasReconstructionBound`, `PaperLib.ProbabilityTheory.distributionalReconstruct_zero`, `PaperLib.ProbabilityTheory.distributionalReconstruct_add`, `PaperLib.ProbabilityTheory.distributionalReconstruct_smul`, `PaperLib.ProbabilityTheory.distributionalReconstruct_sub`, `PaperLib.ProbabilityTheory.distributionalReconstruct_transported_const`, `PaperLib.ProbabilityTheory.hasLocalHolderRegularity_distributionalReconstruct`: Hairer's distributional reconstruction theorem and its uniqueness, linearity, and regularity corollaries.
- `PaperLib.ProbabilityTheory.hasReconstructionBound_transported_const`, `PaperLib.ProbabilityTheory.zeroOrderModelPi`, `PaperLib.ProbabilityTheory.zeroOrderModelGamma`, `PaperLib.ProbabilityTheory.isDistributionalModel_zeroOrder`, `PaperLib.ProbabilityTheory.existsUnique_zeroOrderFunction_reconstruction`: transported-constant and zero-order base cases.
- `PaperLib.ProbabilityTheory.constOneDist`, `PaperLib.ProbabilityTheory.constOneDist_ne_zero`, `PaperLib.ProbabilityTheory.hasLocalHolderRegularity_constOneDist`, `PaperLib.ProbabilityTheory.exists_ne_distributionalReconstruction_of_nonpos`: $\gamma \le 0$ non-uniqueness counterexample.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Dyadic Extrapolation and Multiscale Difference Operators

`PaperLib.Probability.SingularSPDE.DyadicExtrapolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/DyadicExtrapolation.lean) · 47 public theorems · 5 definitions · 1,265 lines

Flags: 2 formalization caveats

This module develops finite-step dyadic convolution operators (`stepOp`, `stepOpTF`), Lagrange extrapolation weights (`exists_lagrange_weights`), multiscale difference operators (`diffOp`, `diffOpTF`), polynomial annihilation up to arbitrary order $r$, and anisotropic Taylor remainder bounds for rescaled test functions.

**Main declarations**

- `ProbabilityTheory.stepOp`, `ProbabilityTheory.stepOpTF`: finite-step dyadic convolution operators on functions and test functions.
- `ProbabilityTheory.exists_lagrange_weights`, `ProbabilityTheory.diffOp`, `ProbabilityTheory.diffOpTF`: Lagrange-extrapolated multiscale difference operators.
- `ProbabilityTheory.diffOp_multilinear_eq_zero`, `ProbabilityTheory.abs_sub_taylor_le`, `ProbabilityTheory.abs_diffOpTF_le`, `ProbabilityTheory.abs_diffOpTF_anisoScale_le`, `ProbabilityTheory.tsupport_diffOpTF_coord`: polynomial annihilation and order-$r$ Taylor bounds.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*


### Hypercontractivity for Ordered Multiple Wiener–Itô Integrals

`PaperLib.Probability.SingularSPDE.KpzColeHopf.ChaosHyper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/ChaosHyper.lean) · 5 public theorems · 3 definitions · 1,358 lines

Establishes Nelson's Gaussian hypercontractivity moment bounds for ordered multiple Wiener–Itô integrals `orderedWienerIntegral hW n f` via the Boolean Bonami–Beckner inequality (`BooleanFunction.HasFourierDegreeLE.cubeLpNorm_le_two`), Rademacher CLT moment convergence, common space-time refinement of `OrderedRect n`, and $L^2$ density with Fatou's lemma.

**Main declarations**

- `memLp_orderedWienerIntegral_two_mul`, `integral_orderedWienerIntegral_pow_two_mul_le`, `eLpNorm_orderedWienerIntegral_two_mul_le`.
- `chaos_series_memLp_two_mul`: $L^{2k}(\mu)$ membership and norm/moment bounds for $L^2(\mu)$ orthogonal Wiener chaos series with summable hypercontractive majorant.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Nelson 1973](https://doi.org/10.1016/0022-1236(73)90025-6), *The free Markoff field*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*


### Classical Multiplicative Heat Equation on $\mathbb{T}^1$

`PaperLib.Probability.SingularSPDE.KpzColeHopf.ClassicalHeat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/ClassicalHeat.lean) · 24 public theorems · 2 definitions · 1,390 lines

Flags: 1 formalization caveat

This module establishes the classical parabolic well-posedness theory on $[0, T] \times \mathbb{T}^1$ for the linear multiplicative heat equation $\partial_t w = \partial_{xx} w + (\xi - c) w$ with smooth potential $\xi \in C^\infty(\mathbb{R} \times \mathbb{T}^1)$ and smooth initial datum $w_0 \in C^\infty(\mathbb{T}^1)$:

1. **Parabolic maximum principle and comparison**: a supersolution minimum principle yielding nonnegativity, explicit strict positivity lower bounds $w(t, x) \ge e^{-Kt} \inf w_0$, comparison/monotonicity, and uniqueness for both `IsClassicalLinearHeatSolution` and `IsClassicalKpzSolution`.
2. **Duhamel operator and spatial derivatives**: periodic iterated derivatives `torusIterDeriv`, commutation with `torusHeatFlow1D`, the integral heat equation, and the Duhamel convolution operator `duhamelStep` with joint continuity, spatial differentiation, and Fubini–FTC PDE identity.

**Public declarations** (extracted from source; the module docstring lists none)

`parabolic_supersolution_nonneg`, `isClassicalLinearHeatSolution_nonneg`, `isClassicalLinearHeatSolution_mono`, `isClassicalLinearHeatSolution_lower_bound`, `isClassicalLinearHeatSolution_unique`, `isClassicalKpzSolution_unique`, `torusIterDeriv`, `torusIterDeriv_torusHeatFlow1D`, `integral_torusHeatFlow1D_laplacian`, `duhamelStep`, `continuousOn_torusHeatFlow1D_param`, `continuousOn_duhamelStep`, `abs_duhamelStep_le_integral`, `abs_duhamelStep_le`, `torusIterDeriv_duhamelStep`, `contDiff_duhamelStep_space`, `integral_triangle_swap`, `duhamelStep_integral_pde`

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*


### Feynman–Kac Representation for the Periodic 1D Linear Multiplicative Heat Equation

`PaperLib.Probability.SingularSPDE.KpzColeHopf.FeynmanKac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/FeynmanKac.lean) · 9 public theorems · 2 definitions · 959 lines

Flags: 1 formalization caveat

This module establishes the classical Feynman–Kac formula for solutions of the periodic 1D linear multiplicative heat equation $$\partial_t w = \partial_{xx} w + (\xi - c)\,w, \qquad w(0, \cdot) = w_0$$ on $[0, T] \times \mathbb{T}^1$: $$w(t, x) = \mathbb{E}\!\left[w_0(x + \sqrt{2}\,B_t) \exp\!\left(\int_0^t \big(\xi(t - u, x + \sqrt{2}\,B_u) - c\big)\,\mathrm{d}u\right)\right],$$ where $B$ is the canonical continuous standard Brownian motion `gluedWienerProcess` under `stdWienerInfinitePi`.

**Main definitions and results**

- `ProbabilityTheory.torusBM`: periodic Brownian motion $x + \sqrt{2}\,B_t \bmod 1$ on $\mathbb{T}^1$ driven by `gluedWienerProcess`.
- `ProbabilityTheory.kpzBM2Measure`: product Wiener measure for two independent Brownian motions.
- `ProbabilityTheory.integral_torusBM_eq_torusHeatFlow1D`: Gaussian expectation identity $\mathbb{E}[f(x + \sqrt{2}\,B_t)] = (P_t f)(x)$.
- `ProbabilityTheory.classicalHeatPicard_eq_feynmanKac_term`: term-by-term identity between the $n$-th Picard iterate and the $n$-th Taylor term of the Feynman–Kac exponential.
- `ProbabilityTheory.classicalHeatSol_eq_feynmanKac`: global Feynman–Kac representation of `classicalHeatSol`.
- `ProbabilityTheory.isClassicalLinearHeatSolution_eq_feynmanKac`: Feynman–Kac representation for any classical solution via uniqueness.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hu, Huang, Nualart & Tindel 2015](https://doi.org/10.1214/ejp.v20-3316), *Stochastic heat equations with general multiplicative Gaussian noises: Hölder continuity and intermittency*


### Periodic 1D Heat Flow: Gaussian Representation, Smoothness, and Classical PDE

`PaperLib.Probability.SingularSPDE.KpzColeHopf.HeatFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/HeatFlow.lean) · 21 public theorems · 1 definitions · 1,270 lines

Under standard Lean axioms, analytic properties of the periodic 1D heat semigroup `torusHeatFlow1D` on $\mathbb{T}^1 = \mathbb{R}/\mathbb{Z}$:

1. **Algebraic, order, and semigroup properties**: unit-interval integration identity `integral_torus1D_eq_Ioc`, monotonicity, supremum contraction, strict positivity preservation, linearity, and the Chapman–Kolmogorov semigroup identity `torusHeatFlow1D_semigroup`.
2. **Gaussian pushforward and uniform $t \downarrow 0$ convergence**: exact identity `integral_torusQuotient_gaussianReal` relating `torusHeatFlow1D` to `gaussianReal 0 (2 * t)`, uniform convergence `torusHeatFlow1D_tendsto_uniform`, and joint continuity `continuousOn_torusHeatFlow1D`.
3. **Fourier series, $C^\infty$ regularity, and the classical heat equation**: Fourier diagonalization `torusHeatFlow1D_fourier_eq`, joint $(t, x)$ smoothness `torusHeatFlow1D_contDiffOn` (and `torusHeatKernel1D_contDiffOn`), exact heat PDE `hasDerivAt_torusHeatFlow1D`, and classical solution certificate `isClassicalLinearHeatSolution_torusHeatFlow1D`.

**Main declarations**

- `ProbabilityTheory.integral_torus1D_eq_Ioc`, `ProbabilityTheory.torusHeatFlow1D_nonneg`, `ProbabilityTheory.torusHeatFlow1D_pos`, `ProbabilityTheory.torusHeatFlow1D_mono`, `ProbabilityTheory.abs_torusHeatFlow1D_le`, `ProbabilityTheory.torusHeatFlow1D_add`, `ProbabilityTheory.torusHeatFlow1D_smul`, `ProbabilityTheory.torusHeatFlow1D_semigroup`, `ProbabilityTheory.integral_torusQuotient_gaussianReal`, `ProbabilityTheory.torusHeatFlow1D_tendsto_uniform`, `ProbabilityTheory.continuousOn_torusHeatFlow1D`, `ProbabilityTheory.torusHeatFlow1D_fourier_eq`, `ProbabilityTheory.torusHeatKernel1D_contDiffOn`, `ProbabilityTheory.torusHeatFlow1D_contDiffOn`, `ProbabilityTheory.torusHeatFlow1D_contDiff_space`, `ProbabilityTheory.hasDerivAt_torusHeatFlow1D`, `ProbabilityTheory.isClassicalLinearHeatSolution_torusHeatFlow1D`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Periodic 1D Heat Kernel: Poisson Summation, Semigroup, and Increment Estimates

`PaperLib.Probability.SingularSPDE.KpzColeHopf.HeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/HeatKernel.lean) · 18 public theorems · 0 definitions · 1,265 lines

Under standard Lean axioms, analytic foundations for the periodic 1D heat kernel `torusHeatKernel1D` on $\mathbb{T}^1 = \mathbb{R}/\mathbb{Z}$:

1. **Poisson summation and strict positivity**: exact Gaussian periodization identity `torusHeatKernel1D_poisson` via `Complex.tsum_exp_neg_quadratic`, strict positivity `torusHeatKernel1D_pos`, nonnegativity, and uniform supremum bound `torusHeatKernel1D_le`.
2. **Fourier diagonalization and semigroup**: action on Fourier characters `integral_torusHeatKernel1D_mul_fourier`, Chapman–Kolmogorov semigroup `torusHeatKernel1D_semigroup`, and $L^2$ identity `integral_torusHeatKernel1D_sq`.
3. **Quantitative increment estimates**: pointwise spatial Hölder bound `torusHeatKernel1D_sub_le` and space-time $L^2$ increment bounds `integral_torusHeatKernel1D_sub_sq_space`, `integral_torusHeatKernel1D_sq_tail`, and `integral_torusHeatKernel1D_sub_sq_time`.

**Main declarations**

- `ProbabilityTheory.torusHeatKernel1D_poisson`, `ProbabilityTheory.torusHeatKernel1D_pos`, `ProbabilityTheory.torusHeatKernel1D_nonneg`, `ProbabilityTheory.torusHeatKernel1D_le`, `ProbabilityTheory.integral_torusHeatKernel1D_mul_fourier`, `ProbabilityTheory.torusHeatKernel1D_semigroup`, `ProbabilityTheory.integral_torusHeatKernel1D_sq`, `ProbabilityTheory.torusHeatKernel1D_sub_le`, `ProbabilityTheory.integral_torusHeatKernel1D_sub_sq_space`, `ProbabilityTheory.integral_torusHeatKernel1D_sq_tail`, `ProbabilityTheory.integral_torusHeatKernel1D_sub_sq_time`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*


### 2D Kolmogorov Continuity and Uniform Tightness on $[0, T] \times \mathbb{T}^1$

`PaperLib.Probability.SingularSPDE.KpzColeHopf.KolmogorovField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/KolmogorovField.lean) · 18 public theorems · 11 definitions · 1,340 lines

Flags: 1 formalization caveat

This module develops two-dimensional dyadic chaining on $[0, 1]^2$ lifted onto $[0, T] \times \mathbb{T}^1$ via the quotient parametrization `squareMap`. It provides:

- Continuous modifications `exists_continuous_modification_torus` for space-time random fields satisfying an $L^p$ increment bound with exponent $\beta > 2$, preserving deterministic continuous initial profiles pointwise on $\{0\} \times \mathbb{T}^1$.
- Explicit quantitative modulus-of-continuity tail bounds (`measure_exists_modulus_ge_le`) and global supremum deviation bounds (`measure_exists_sub_zero_ge_le`) for continuous fields.
- Tightness transfer (`tendsto_measure_exists_sub_ge_of_pointwise_and_inc` and `tendsto_measure_exists_sub_ge_of_L2_and_inc`) upgrading pointwise convergence plus uniform $L^p$ increment bounds to uniform convergence in probability on $[0, T] \times \mathbb{T}^1$.

**Public declarations** (extracted from source; the module docstring lists none)

`squareMap`, `squareDist`, `kolmogorovConst`, `exists_continuous_modification_torus`, `measure_exists_modulus_ge_le`, `measure_exists_sub_zero_ge_le`, `tendsto_measure_exists_sub_ge_of_pointwise_and_inc`, `tendsto_measure_exists_sub_ge_of_L2_and_inc`

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Strict Positivity and Cole–Hopf Convergence for the 1D KPZ Equation on $\mathbb{T}^1$

`PaperLib.Probability.SingularSPDE.KpzColeHopf.KpzConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/KpzConvergence.lean) · 4 public theorems · 2 definitions · 890 lines

This module establishes the two remaining pillars needed for `ProbabilityTheory.bhz_kpzOneDim_coleHopf_wellPosedness`:

1. **Mueller-type strict positivity** (`mildTorusSheSol_one_pos_ae`, `mildTorusSheSol_exp_pos_ae`): splitting $[0, T]$ into $N$ slabs of width $\Delta = T / N$, applying a uniform-in-noise $O(\Delta^2)$ Kolmogorov supremum deviation bound around $1$, and propagating lower bounds across slabs via the classical heat comparison principle along a common almost-sure convergent mollifier subsequence.
2. **Cole–Hopf KPZ convergence** (`kpz_coleHopf_limit_raw`): passing from uniform convergence in probability of the renormalized mollified SHE solutions $w_\varepsilon \to w$ and almost-sure strict positivity $\inf_{[0, T] \times \mathbb{T}^1} w > 0$ to uniform convergence in probability of every classical renormalized KPZ solution family $h_\varepsilon \to \log w$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_mildTorusSheSol_one_deviation_uniform`, `mildTorusSheSol_one_pos_ae`, `mildTorusSheSol_exp_pos_ae`, `kpz_coleHopf_limit_raw`

**Sources**: [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Mueller 1991](https://doi.org/10.1080/17442509108833738), *On the support of solutions to the heat equation with noise*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Kardar, Parisi & Zhang 1986](https://doi.org/10.1103/physrevlett.56.889), *Dynamic Scaling of Growing Interfaces*


### Unique Mild Itô–Walsh Solution for the Periodic 1D Multiplicative SHE

`PaperLib.Probability.SingularSPDE.KpzColeHopf.MildShe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/MildShe.lean) · 21 public theorems · 5 definitions · 1,497 lines

This module constructs the canonical continuous, adapted mild Itô–Walsh solution `mildTorusSheSol` to the 1D periodic multiplicative stochastic heat equation $\partial_t w = \partial_{xx} w + w \xi$ on $[0, T] \times \mathbb{T}^1$ with arbitrary continuous initial datum $w_0 \in C(\mathbb{T}^1, \mathbb{R})$ via its ordered Wiener chaos expansion $w(t, x) = P_t w_0(x) + \sum_{n=1}^\infty I_n^{\mathrm{ord}}(f_n(t, x))$.

**Main results**

- `exists_measurable_whiteNoiseFiltration_orderedWienerIntegral`: any ordered Wiener integral whose kernel vanishes outside $(0, t]^n$ admits a `whiteNoiseFiltration`-measurable representative at time $t$.
- `mildTorusSheSol`: continuous modification of the chaos series agreeing pointwise with $w_0$ at $t = 0$.
- `isUniqueMildTorusMultiplicativeSheSolution_mildTorusSheSol`: `mildTorusSheSol` satisfies `IsUniqueMildTorusMultiplicativeSheSolution` relative to `whiteNoiseFiltration`.
- `measure_mildTorusSheSol_one_deviation_le`: quantitative $O(\Delta^2)$ small-slab supremum deviation bound around $1$ for constant initial datum $w_0 \equiv 1$, powering the Mueller slab-comparison strict positivity proof.

**Sources**: [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*; [Alberts, Khanin & Quastel 2014](https://doi.org/10.1214/13-aop858), *The intermediate disorder regime for directed polymers in dimension 1 + 1*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*


### Smooth Modifications of Mollified Periodic 1D Space-Time White Noise

`PaperLib.Probability.SingularSPDE.KpzColeHopf.MollifiedNoise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/MollifiedNoise.lean) · 1 public theorems · 8 definitions · 1,488 lines

This module constructs a globally $C^\infty$ sample-path modification of mollified space-time white noise on $\mathbb{R} \times \mathbb{T}^1$ via a smooth time-slab partition of unity and 2D Fourier expansion of the periodized parabolic mollifier kernel.

**Main results**

- `ProbabilityTheory.exists_isSmoothMollifiedWhiteNoiseFor`: for every periodic 1D space-time white noise `W`, parabolic mollifier `ρ`, and scale `ε > 0`, there exists a smooth modification `ξEps` satisfying `IsSmoothMollifiedWhiteNoiseFor 1 μ W ρ ε ξEps`.

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*


### Path-Space Kernel and Quadratic Variation Bounds for Mollified SHE

`PaperLib.Probability.SingularSPDE.KpzColeHopf.PathKernelBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/PathKernelBounds.lean) · 13 public theorems · 3 definitions · 1,002 lines

This module establishes the deterministic and Brownian-path moment estimates driving the uniform Wiener chaos bounds and strong $L^2(\Delta_n)$ convergence of the mollified periodic 1D multiplicative stochastic heat equation:

- `crossQuad`, `pathQuad_eq_add_add_crossQuad`, `abs_crossQuad_le_min`: exact deterministic splitting of `pathQuad` at an intermediate time $s \in [0, t]$ with a simultaneous $O(\varepsilon)$ and $O(\sqrt{\min(s, t - s)})$ bound on the boundary cross-term.
- `exists_renormFactor_shift_sq_le`: uniform $L^2$ time-shift estimate $\mathbb{E}[(\Phi_\varepsilon(t_2, B) - \Phi_\varepsilon(t_1, \theta_\delta B))^2] \le C (t_2 - t_1)$ for $\delta = t_2 - t_1$.
- `integral_pow_torusBM_integral_le`: general inductive Markov moment bound $\mathbb{E}[(\int_0^b F(a + u, x + \sqrt{2}B_u)\,\mathrm{d}u)^m] \le \sqrt{m!}\,(4(\sqrt{T} + 1) L)^m\,b^{m/2}$.
- `pairCov`, `rectPairCov`, `integral_abs_pairCov_pow_le`, `integral_pairCov_sub_sq_le`, `integral_rectPairCov_sq_le`: uniform $m$-th moment, spatial Hölder ($|r|^{1/4}$ in $L^2$), and small-interval head ($O(\delta^{1/2})$ in $L^2$) bounds on the two-path covariance functional $Y_\varepsilon(h; B^1, B^2)$.

**Public declarations** (extracted from source; the module docstring lists none)

`crossQuad`, `exists_renormFactor_shift_sq_le`, `rectPairCov`, `pairCov`, `integral_abs_rectPairCov_pow_le`, `integral_pairCov_sub_sq_le`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hu, Huang, Nualart & Tindel 2015](https://doi.org/10.1214/ejp.v20-3316), *Stochastic heat equations with general multiplicative Gaussian noises: Hölder continuity and intermittency*


### Markov Moment and Spatial Increment Bounds for Torus Brownian Motion

`PaperLib.Probability.SingularSPDE.KpzColeHopf.PathMarkovBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/PathMarkovBounds.lean) · 2 public theorems · 0 definitions · 988 lines

This module establishes the general Brownian-path moment and spatial-shift increment bounds for time-integrated torus functions along `torusBM`:

- `integral_pow_torusBM_integral_le`: inductive Markov moment bound $\mathbb{E}[(\int_0^b F(a + u, x + \sqrt{2}B_u)\,\mathrm{d}u)^m] \le \sqrt{m!}\,(4(\sqrt{T} + 1) L)^m\,b^{m/2}$.
- `integral_torusBM_shift_sub_sq_le`: two-point spatial-shift $L^2$ increment bound $\mathbb{E}[(\int_0^t (f(u, \mathrm{torusBM}\,x\,u) - f(u, \mathrm{torusBM}\,(x + h)\,u))\,\mathrm{d}u)^2] \le 128 L^2 (\sqrt{T} + 1) T^{3/4} |r|^{1/2}$.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_pow_torusBM_integral_le`, `integral_torusBM_shift_sub_sq_le`

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hu, Huang, Nualart & Tindel 2015](https://doi.org/10.1214/ejp.v20-3316), *Stochastic heat equations with general multiplicative Gaussian noises: Hölder continuity and intermittency*


### Feynman–Kac Path Noise Kernel, White-Noise Fubini, and KPZ Counterterms

`PaperLib.Probability.SingularSPDE.KpzColeHopf.PathNoise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/PathNoise.lean) · 25 public theorems · 8 definitions · 1,005 lines

Flags: 1 formalization caveat

This module connects the smooth mollified white noise $\xi_\varepsilon$ along a Brownian path to the white-noise evaluation $W(\varphi_{\varepsilon, t, x, \gamma})$ and defines the deterministic KPZ BPHZ counterterms and Feynman–Kac renormalization weights:

- `ProbabilityTheory.KpzColeHopf.pathNoiseKernel` and `pathQuad`: the Brownian-path test function $\varphi_{\varepsilon, t, x, \gamma}$ and quadratic self-interaction $Q_\varepsilon(t, \gamma)$.
- `ProbabilityTheory.KpzColeHopf.integral_pathNoiseKernel_mul` and `half_integral_pathNoiseKernel_sq`: $L^2$ inner-product and norm identities.
- `ProbabilityTheory.KpzColeHopf.integral_ξEps_along_path_ae_eq_W`: white-noise Fubini identity $\int_0^t \xi_\varepsilon(t - u, x + \sqrt{2}\,\gamma_u)\,\mathrm{d}u = W(\varphi_{\varepsilon, t, x, \gamma})$ almost surely.
- `ProbabilityTheory.KpzColeHopf.pathQuadReal`, `kpzZ`, `kpzC0`, `kpzC1`, `renormFactor`, `renormFactorReal`: the unperiodized quadratic functional, stationary finite-range functional $Z_s$, deterministic BPHZ constants $(c_0(\rho), c_1(\rho))$, and renormalized weights.

**Public declarations** (extracted from source; the module docstring lists none)

`pathNoiseKernel`, `pathQuad`, `integral_pathNoiseKernel_mul`, `half_integral_pathNoiseKernel_sq`, `integral_ξEps_along_path_ae_eq_W`, `pathQuadReal`, `kpzZ`, `kpzC0`, `kpzC1`, `renormFactor`, `renormFactorReal`

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*


### Global Picard Iteration and Classical Existence for Periodic 1D Linear Heat and KPZ Equations

`PaperLib.Probability.SingularSPDE.KpzColeHopf.PicardHeat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/PicardHeat.lean) · 8 public theorems · 2 definitions · 1,131 lines

This module constructs global classical $C^\infty$ solutions to the periodic 1D linear multiplicative heat equation $$\partial_t w = \partial_{xx} w + (\xi - c)\,w, \qquad w(0, \cdot) = w_0$$ on $[0, \infty) \times \mathbb{T}^1$ via Picard iteration (`classicalHeatPicard`, `classicalHeatSol`), proves joint $C^\infty$ regularity on $(0, \infty) \times \mathbb{T}^1$, and derives existence of classical 1D KPZ solutions via the Cole–Hopf transform (`exists_isClassicalKpzSolution_of_contDiff`).

**Public declarations** (extracted from source; the module docstring lists none)

`classicalHeatPicard`, `classicalHeatSol`, `classicalHeatPicard_zero`, `classicalHeatPicard_succ`, `classicalHeatSol_eq_tsum`, `classicalHeatPicard_regularity`, `classicalHeatSol_zero`, `classicalHeatSol_duhamel`, `isClassicalLinearHeatSolution_classicalHeatSol`, `exists_isClassicalKpzSolution_of_contDiff`

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Kardar, Parisi & Zhang 1986](https://doi.org/10.1103/physrevlett.56.889), *Dynamic Scaling of Growing Interfaces*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*


### Block Stripping and Factorization for the Renormalized Weight

`PaperLib.Probability.SingularSPDE.KpzColeHopf.RenormBlockApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/RenormBlockApprox.lean) · 3 public theorems · 0 definitions · 1,020 lines

This module proves block-stripping bounds and exact $N$-block factorization for Fourier-mode expectations weighted by the renormalized path factor `renormFactor` on `gluedWienerPath`:

1. `abs_integral_renormFactor_sub_scaled_le`: strips torus wraparound and boundary remainders and applies Brownian scaling $B_t = \varepsilon \tilde{B}_{t/\varepsilon^2}$.
2. `abs_integral_scaled_sub_blocks_le`: strips the $N$ gap blocks and final tail block from the scaled path integral.
3. `integral_cos_blocks_eq_pow`: exact $N$-th power factorization via independent block increments and odd-symmetry vanishing.

**Public declarations** (extracted from source; the module docstring lists none)

`abs_integral_renormFactor_sub_scaled_le`, `abs_integral_scaled_sub_blocks_le`, `integral_cos_blocks_eq_pow`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*


### Block Decomposition and Single-Block Asymptotics for KPZ Renormalization

`PaperLib.Probability.SingularSPDE.KpzColeHopf.RenormBlocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/RenormBlocks.lean) · 17 public theorems · 1 definitions · 1,298 lines

This module develops the block decomposition of the centered renormalized exponent `kpzBlock`, complex multi-block expectation factorization, single-block Taylor asymptotics, torus-wraparound/boundary stripping, and sub-Gaussian gap-sum bounds used in `RenormFactor`.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_gluedWienerPath_shift_complex`, `integral_prod_disjoint_blocks_complex`, `abs_log_one_add_sub_le`, `integral_gluedWienerProcess_sub_sq`, `kpzBlock`, `kpzBlock_apply`, `kpzBlock_negPath`, `kpzBlock_trunc`, `kpzBlock_continuous`, `kpzBlock_add`, `kpzBlock_split_blocks`, `abs_kpzBlock_le`, `integral_kpzBlock_eq_zero`, `mul_le_half_weighted_sq`, `integral_sin_mul_renormFactor_eq_zero`, `integral_sin_mul_exp_kpzBlock_eq_zero`, `abs_single_block_sub_linear_le`, `integral_exp_gap_sum_le`

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*


### Torus-Wraparound, Uniform Moment, and Small-Interval Bounds for KPZ Renormalization

`PaperLib.Probability.SingularSPDE.KpzColeHopf.RenormBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/RenormBounds.lean) · 6 public theorems · 1 definitions · 1,494 lines

This module establishes the torus-wraparound exponential moment bound, uniform $L^p$ bounds on `renormFactor` and `renormFactorReal`, and the small-interval fourth-moment estimate $\mathbb{E}[(\Phi_\varepsilon(\delta, B) - 1)^4] \le C_T \delta^2$.

**Public declarations** (extracted from source; the module docstring lists none)

`wraparound_exp_moment_le`, `exists_uniform_exp_abs_renormLog`, `exists_uniform_Lp_renormFactor`, `exists_uniform_Lp_renormFactorReal`, `exists_small_interval_renormFactor_fourth`

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hu, Huang, Nualart & Tindel 2015](https://doi.org/10.1214/ejp.v20-3316), *Stochastic heat equations with general multiplicative Gaussian noises: Hölder continuity and intermittency*


### Mollifier Autocorrelation and Periodized Covariance Identity

`PaperLib.Probability.SingularSPDE.KpzColeHopf.RenormCov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/RenormCov.lean) · 16 public theorems · 1 definitions · 1,153 lines

This module develops the autocorrelation kernel of a 1D parabolic mollifier and proves its exact periodized $L^2(\mathbb{R} \times \mathbb{T}^1)$ covariance identity:

- `ProbabilityTheory.KpzColeHopf.integral_periodized_eq_real`: gluing a periodized sum of a continuous compactly supported function on $\mathbb{R}$ over $\mathbb{T}^1$ recovers its Lebesgue integral on $\mathbb{R}$.
- `ProbabilityTheory.KpzColeHopf.mollCov`: the autocorrelation kernel $K(\tau, y) = \int \rho(a, b)\,\rho(a - \tau, b - y)\,\mathrm{d}a\,\mathrm{d}b$.
- `ProbabilityTheory.KpzColeHopf.integral_torusPeriodizedKernel_mul`: exact inner product identity $\langle \rho_\varepsilon^{\mathrm{per}}(t - u - \cdot, x_1 - \cdot), \rho_\varepsilon^{\mathrm{per}}(t - v - \cdot, x_2 - \cdot) \rangle_{L^2} = K_\varepsilon^{\mathrm{per}}(u - v, x_1 - x_2)$.
- `ProbabilityTheory.KpzColeHopf.integral_abs_torusPeriodizedKernel_mollCov_le` and `exists_mollCov_support_bound`: $\varepsilon$-uniform $L^1$ and support/supremum bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_periodized_eq_real`, `mollCov`, `integral_torusPeriodizedKernel_mul`, `integral_abs_torusPeriodizedKernel_mollCov_le`, `exists_mollCov_support_bound`

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*


### Weak Convergence of the Renormalized Feynman–Kac Weight

`PaperLib.Probability.SingularSPDE.KpzColeHopf.RenormFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/RenormFactor.lean) · 2 public theorems · 0 definitions · 829 lines

This module proves the weak convergence of the renormalized path weight `renormFactor` on Brownian motion (`gluedWienerPath` / `torusBM`) to the periodic heat semigroup `torusHeatFlow1D`:

1. `tendsto_integral_cos_mul_renormFactor`: Fourier-mode limit $\mathbb{E}[\cos(\theta B_t)\,\Phi_\varepsilon(t, B)] \to e^{-\theta^2 t / 2}$.
2. `tendsto_integral_continuous_mul_renormFactor`: full weak convergence $\mathbb{E}[f(\mathrm{torusBM}\,x\,t)\,\Phi_\varepsilon(t, B)] \to (P_t f)(x)$ for every continuous $f \in C(\mathbb{T}^1, \mathbb{R})$.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_integral_cos_mul_renormFactor`, `tendsto_integral_continuous_mul_renormFactor`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*


### Scaling and Sub-Gaussian MGF Bounds for KPZ Renormalization

`PaperLib.Probability.SingularSPDE.KpzColeHopf.RenormScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/RenormScaling.lean) · 16 public theorems · 0 definitions · 1,160 lines

This module establishes elementary moment bounds, even/odd block splitting MGF estimates, reflection and Brownian-scaling identities, and uniform sub-Gaussian MGF bounds for the centered $Z$-integral associated with the unperiodized quadratic functional $Q_\varepsilon^{\mathbb{R}}(t, B)$ under standard Brownian motion `gluedWienerPath` on `stdWienerInfinitePi`.

**Main results**

- `ProbabilityTheory.KpzColeHopf.integral_exp_mul_le_of_bounded_zero_mean`: Hoeffding's sub-Gaussian bound for bounded mean-zero random variables.
- `ProbabilityTheory.KpzColeHopf.integral_exp_sum_shift_blocks_le`: even/odd block splitting MGF bound via `integral_prod_disjoint_blocks`.
- `ProbabilityTheory.KpzColeHopf.pathQuadReal_eq_scaled_upper` and `ProbabilityTheory.KpzColeHopf.abs_pathQuadReal_sub_scaled_kpzZ_le`: Brownian-scaling reduction from $Q_\varepsilon^{\mathbb{R}}(t, \gamma)$ to $\varepsilon \int_0^{t/\varepsilon^2} Z_s(\tilde{\gamma})\,\mathrm{d}s$ with explicit boundary remainder.
- `ProbabilityTheory.KpzColeHopf.integral_exp_kpzZ_sub_c0_le` and `ProbabilityTheory.KpzColeHopf.integral_exp_scaled_kpzZ_sub_c0_le`: sharp uniform sub-Gaussian MGF bounds for the centered $Z$-integral and its Brownian-scaled counterpart.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*


### Wiener Chaos Kernels for the 1D Periodic Multiplicative SHE

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheChaos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheChaos.lean) · 22 public theorems · 2 definitions · 1,492 lines

Flags: 1 formalization caveat

This module constructs and analyzes the deterministic ordered Wiener chaos kernels `sheChaosKernel w₀ t x n` of the mild solution to the 1D periodic multiplicative stochastic heat equation $\partial_t w = \partial_{xx} w + w\,\xi$ on $[0, T] \times \mathbb{T}^1$ with continuous initial datum $w_0$.

**Public declarations** (extracted from source; the module docstring lists none)

`sheChaosKernel`, `sheChaosBase`, `sheChaosBase_eq`, `memLp_and_integral_sheChaosKernel_sq_le`, `norm_toLp_sheChaosKernel_le`, `integral_sheChaosKernel_sub_space_sq_le`, `integral_sheChaosKernel_sub_time_sq_le`, `norm_toLp_sheChaosKernel_sub_squareMap_le`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Alberts, Khanin & Quastel 2014](https://doi.org/10.1214/13-aop858), *The intermediate disorder regime for directed polymers in dimension 1 + 1*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Wiener Chaos Expansion for the Mollified 1D Multiplicative SHE

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheChaosApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheChaosApprox.lean) · 9 public theorems · 1 definitions · 977 lines

This module establishes the exact $L^2(\mu)$ Wiener chaos decomposition and two-path covariance identity for the renormalized mollified 1D multiplicative stochastic heat equation `classicalHeatSol (ξEps om) (kpzCounterterm (kpzC0 ρ) (kpzC1 ρ) ε) w₀`:

- `sheApproxChaosKernel`: the $n$-th ordered Wiener chaos kernel $g_n^{(\varepsilon)}(t, x; z) = \mathbb{E}_B[w_0(x + \sqrt{2}B_t)\,\Phi_\varepsilon(t, B) \prod_{j=1}^n K_\varepsilon(t, x, B; z_j)]$.
- `integral_sheApproxChaosKernel_mul_eq`: two-path covariance identity expressing the $L^2(\Delta_n)$ inner product of two mollified chaos kernels via `pairCov ^ n`.
- `classicalHeatSol_memLp_and_hasSum_orderedWienerIntegral`: exact $L^2(\mu)$ Wiener chaos expansion $w_\varepsilon(t, x) = \sum_{n=0}^\infty I_n^{\mathrm{ord}}(g_n^{(\varepsilon)}(t, x))$ proved via the Feynman–Kac formula and Cameron–Martin orthogonality.

**Public declarations** (extracted from source; the module docstring lists none)

`sheApproxChaosKernel`, `integral_sheApproxChaosKernel_mul_eq`, `classicalHeatSol_memLp_and_hasSum_orderedWienerIntegral`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hu, Huang, Nualart & Tindel 2015](https://doi.org/10.1214/ejp.v20-3316), *Stochastic heat equations with general multiplicative Gaussian noises: Hölder continuity and intermittency*


### Uniform Chaos Norm and Spatial Increment Bounds for the Mollified SHE

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheChaosBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheChaosBounds.lean) · 10 public theorems · 0 definitions · 1,069 lines

This module proves $\varepsilon$-uniform Wiener chaos $L^2(\Delta_n)$ norm bounds and spatial increment bounds for the renormalized mollified 1D multiplicative stochastic heat equation on $[0, T] \times \mathbb{T}^1$, together with reusable algebraic, Hölder, and Brownian moment estimates used in `SheChaosTime`:

- `exists_norm_toLp_sheApproxChaosKernel_le`: uniform $L^2(\Delta_n)$ bound $\|g_n^{(\varepsilon)}(t, x)\|_{L^2(\Delta_n)} \le M C R^n / (n!)^{1/4}$.
- `exists_norm_toLp_sheApproxChaosKernel_sub_space_le`: uniform spatial $L^2(\Delta_n)$ increment bound for Lipschitz initial data.
- `exists_lipschitz_of_contDiff_torus`, `integral_renormFactor_prod_pow`, `integral_mul_mul_le_holder424`, `integral_gluedWienerProcess_rpow_quarter_le`: supporting estimates for the temporal and space-time $L^{48}$ Kolmogorov bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_norm_toLp_sheApproxChaosKernel_le`, `exists_norm_toLp_sheApproxChaosKernel_sub_space_le`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Alberts, Khanin & Quastel 2014](https://doi.org/10.1214/13-aop858), *The intermediate disorder regime for directed polymers in dimension 1 + 1*


### Uniform Space-Time Chaos Tightness and $L^{48}$ Kolmogorov Bounds

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheChaosTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheChaosTightness.lean) · 3 public theorems · 0 definitions · 1,253 lines

This module completes the $\varepsilon$-uniform Kolmogorov tightness estimates for the renormalized mollified 1D multiplicative stochastic heat equation on $[0, T] \times \mathbb{T}^1$:

- `exists_norm_toLp_sheApproxChaosKernel_sub_time_le`: combines the head-noise term (Term 3) with the Markov-shift and renormalization-shift bounds from `SheChaosTime` to establish the uniform temporal $L^2(\Delta_n)$ increment estimate with exponent $1/16$.
- `exists_norm_toLp_sheApproxChaosKernel_sub_squareMap_le`: combined space-time $L^2(\Delta_n)$ increment estimate along `squareMap T hT.le` with exponent $1/16$ in `squareDist a b`.
- `exists_lintegral_classicalHeatSol_sub_pow48_le`: uniform $L^{48}(\mu)$ Kolmogorov increment estimate with exponent $\beta = 3 > 2$ via Wiener chaos hypercontractivity (`chaos_series_memLp_two_mul`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_norm_toLp_sheApproxChaosKernel_sub_time_le`, `exists_norm_toLp_sheApproxChaosKernel_sub_squareMap_le`, `exists_lintegral_classicalHeatSol_sub_pow48_le`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Nelson 1973](https://doi.org/10.1016/0022-1236(73)90025-6), *The free Markoff field*


### Shifted Covariance, Head Noise Kernel, and Temporal Chaos Bounds (Terms 1–2)

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheChaosTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheChaosTime.lean) · 11 public theorems · 2 definitions · 1,478 lines

This module provides the path-splitting infrastructure and the first two terms of the $\varepsilon$-uniform temporal $L^2(\Delta_n)$ chaos increment estimate for the renormalized mollified 1D multiplicative stochastic heat equation on $[0, T] \times \mathbb{T}^1$:

- `integral_abs_shiftedPairCov_pow_le`: uniform moment bound for `pairCov` on shifted Brownian paths with random initial shift $X_\delta^1 - X_\delta^2$.
- `headNoiseKernel`, `pathNoiseKernel_split`, `integral_headNoiseKernel_mul`: decomposition of `pathNoiseKernel` into head noise on $(0, \delta]$ and shifted tail noise on $(\delta, t_2]$.
- `brownianProd`, `memLp_brownianProd`, `integral_brownianProd_mul_eq`: generic $L^2(\Delta_n)$ Fubini identity for Brownian-weighted $n$-fold kernel products.
- `norm_toLp_time_term1_le` and `norm_toLp_time_term2_le`: the Markov-shift and renormalization-shift contributions to the temporal chaos increment bound.

**Public declarations** (extracted from source; the module docstring lists none)

`headNoiseKernel`, `brownianProd`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hu, Huang, Nualart & Tindel 2015](https://doi.org/10.1214/ejp.v20-3316), *Stochastic heat equations with general multiplicative Gaussian noises: Hölder continuity and intermittency*


### Uniform Convergence in Probability for the Mollified 1D Multiplicative SHE

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheConvergence.lean) · 10 public theorems · 1 definitions · 1,184 lines

This module proves that the classical solutions `classicalHeatSol (ξEps ε om) c_ε (w₀Eps ε)` of the renormalized mollified 1D multiplicative SHE on $[0, T] \times \mathbb{T}^1$ converge uniformly in probability as $\varepsilon \downarrow 0$ to the canonical mild Itô–Walsh solution `mildTorusSheSol hW hT hw₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_lintegral_classicalHeatSol_sub_mildTorusSheSol`, `exists_lintegral_mildTorusSheSol_sub_pow48_le`, `tendsto_measure_exists_classicalHeatSol_sub_mildTorusSheSol_ge_of_contDiff`, `mildTorusSheSol_sub_ae`, `measure_exists_mildTorusSheSol_sub_heatFlow_ge_le`, `tendsto_measure_exists_classicalHeatSol_sub_mildTorusSheSol_ge`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hairer 2013](https://doi.org/10.4007/annals.2013.178.2.4), *Solving the KPZ equation*; [Alberts, Khanin & Quastel 2014](https://doi.org/10.1214/13-aop858), *The intermediate disorder regime for directed polymers in dimension 1 + 1*


### Strong $L^2(\Delta_n)$ Convergence of Approximating SHE Chaos Kernels

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheKernelLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheKernelLimit.lean) · 1 public theorems · 0 definitions · 1,050 lines

This module proves `tendsto_toLp_sheApproxChaosKernel`: for every spatially-even parabolic mollifier $\rho$, continuous initial datum $w_0 \in C(\mathbb{T}^1, \mathbb{R})$, $0 \le t \le T$, $x \in \mathbb{T}^1$, and chaos degree $n \in \mathbb{N}$, $$g_n^{(\varepsilon)}(t, x) \longrightarrow g_n(t, x) \quad \text{in } L^2(\Delta_n)$$ as $\varepsilon \downarrow 0$, via a $3\varepsilon$ spatial-smoothing decomposition through `smoothSp δ n`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_toLp_sheApproxChaosKernel`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Alberts, Khanin & Quastel 2014](https://doi.org/10.1214/13-aop858), *The intermediate disorder regime for directed polymers in dimension 1 + 1*


### Multi-Time Feynman–Kac Weak Convergence

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheMultiTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheMultiTime.lean) · 2 public theorems · 0 definitions · 745 lines

This module establishes the uniform-in-$x$ multi-time weak convergence of the renormalized Feynman–Kac weight needed for strong $L^2(\Delta_n)$ convergence of the approximating SHE chaos kernels:

- `continuous_integral_brownian_prod`: continuity in the starting point $x \in \mathbb{T}^1$ of the unrenormalized multi-time Brownian expectation.
- `tendsto_integral_prod_mul_renormFactor_uniform`: uniform-in-$x$ multi-time weak convergence of $\mathbb{E}_B[w_0(X_t)\,\Phi_\varepsilon(t, B) \prod_{k=0}^{m-1} f_k(X_{u_k})]$ as $\varepsilon \downarrow 0$, proved by induction on $m$ using `renormFactor_eq_mul_mul_exp_crossQuad` and `abs_crossQuad_le_eps_and_sqrt`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_integral_prod_mul_renormFactor_uniform`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hu, Huang, Nualart & Tindel 2015](https://doi.org/10.1214/ejp.v20-3316), *Stochastic heat equations with general multiplicative Gaussian noises: Hölder continuity and intermittency*


### Uniform Spatial Smoothing Bounds for Approximating SHE Chaos Kernels

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheSmoothBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheSmoothBound.lean) · 7 public theorems · 1 definitions · 1,080 lines

This module collects spatial-translation invariance on `orderedSimplexMeasure n`, the Jensen–Fubini smoothing inequality for `smoothSp δ n`, and the uniform-in-$\varepsilon$ bound `exists_integral_smoothSp_sheApproxChaosKernel_sub_sq_le`: $$\int_{\Delta_n} \big(S_\delta g_n^{(\varepsilon)}(t, x)(z) - g_n^{(\varepsilon)}(t, x)(z)\big)^2\,\mathrm{d}z \le K\,\delta^{1/8}$$ uniformly over $\varepsilon \in (0, 1]$, $t \in [0, T]$, and $x \in \mathbb{T}^1$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_integral_smoothSp_sheApproxChaosKernel_sub_sq_le`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Hu, Huang, Nualart & Tindel 2015](https://doi.org/10.1214/ejp.v20-3316), *Stochastic heat equations with general multiplicative Gaussian noises: Hölder continuity and intermittency*


### Coordinatewise Spatial Gaussian Smoothing of SHE Chaos Kernels

`PaperLib.Probability.SingularSPDE.KpzColeHopf.SheSpatialSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/SheSpatialSmooth.lean) · 10 public theorems · 2 definitions · 1,175 lines

Flags: 2 formalization caveats

This module defines the coordinatewise spatial Gaussian smoothing operator `smoothSp` and the spatially smoothed path-noise kernel `smoothPathNoiseKernel`, and establishes:

- `smoothSp_sheChaosKernel_eq`: exact Brownian representation of $S_\delta g_n(t, x)$ on the ordered simplex inside $(0, t)^n$.
- `smoothSp_sheApproxChaosKernel_eq`: Brownian representation of $S_\delta g_n^{(\varepsilon)}(t, x)$.
- `smoothPathNoiseKernel_eq_integral`, `abs_smoothPathNoiseKernel_le`, and `integral_smoothPathNoiseKernel_sub_sq_le`: unperiodized integral formula, uniform bound, and $L^2(\mathbb{P}_B)$ convergence rate $O(\sqrt{\varepsilon})$ to the periodic heat kernel.

**Public declarations** (extracted from source; the module docstring lists none)

`smoothSp`, `smoothSp_sheChaosKernel_eq`, `smoothPathNoiseKernel`, `smoothSp_sheApproxChaosKernel_eq`, `smoothPathNoiseKernel_eq_integral`, `abs_smoothPathNoiseKernel_le`, `integral_smoothPathNoiseKernel_sub_sq_le`

**Sources**: [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Periodic Walsh Stochastic Integral and Canonical White-Noise Filtration

`PaperLib.Probability.SingularSPDE.KpzColeHopf.WalshIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/WalshIntegral.lean) · 29 public theorems · 17 definitions · 1,415 lines

Flags: 1 formalization caveat

Construction (under standard Lean axioms) and uniqueness of the periodic Itô–Walsh stochastic integral on $(0, T] \times \mathbb{T}^1$ driven by space-time white noise $W$, together with the null-completed white-noise filtration and predictability criteria for adapted space-time integrands.

**Main declarations**

- `completeSubMeasurableSpace`, `measurable_of_ae_eq_complete`, `whiteNoiseFiltration`, `whiteNoiseFiltration_causal_past`, `whiteNoiseFiltration_indep_future`.
- `indepFun_of_indep_indicator`, `integral_mul_whiteNoise_eq_zero_of_future`, `integral_mul_whiteNoise_mul_whiteNoise_of_future`.
- `walshIsometryOf`, `walshIntegralOf`, `isTorusWalshIntegralFor_walshIntegralOf`, `exists_isTorusWalshIntegralFor`.
- `walsh_ae_eq`, `walsh_congr_integrand`, `walsh_aestronglyMeasurable_of_support_le`.

**Sources**: [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*; [Dalang 1999](https://doi.org/10.1214/ejp.v4-43), *Extending the Martingale Measure Stochastic Integral With Applications to Spatially Homogeneous S.P.D.E.'s*


### Predictability Criteria for Periodic Walsh Integrands

`PaperLib.Probability.SingularSPDE.KpzColeHopf.WalshPredictable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/WalshPredictable.lean) · 3 public theorems · 0 definitions · 791 lines

Approximation theorems identifying elementary $L^2(\mu)$-adapted rectangles and continuous adapted space-time fields weighted by singular $L^2$ kernels inside `torusWalshPredictableSubspace`.

**Main declarations**

- `isTorusPredictableWalshIntegrand_rect_memLp_two`, `walsh_rect_eq_memLp_two`.
- `isTorusPredictableWalshIntegrand_of_continuous_mul`.

**Sources**: [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*; [Dalang 1999](https://doi.org/10.1214/ejp.v4-43), *Extending the Martingale Measure Stochastic Integral With Applications to Spatially Homogeneous S.P.D.E.'s*


### Iterated Walsh Integrals and Wick Exponential Chaos Expansion

`PaperLib.Probability.SingularSPDE.KpzColeHopf.WickExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/WickExpansion.lean) · 9 public theorems · 2 definitions · 793 lines

Connects the ordered multiple Wiener–Itô integrals `orderedWienerIntegral` to the Walsh stochastic integral on $(0, T]^{n+1}$ and establishes the Cameron–Martin $L^2(\mu)$ chaos expansion of the Wick exponential $\exp(W(\varphi) - \frac{1}{2}\|\varphi\|_{L^2}^2)$.

**Main declarations**

- `walsh_eq_orderedWienerIntegral_succ`.
- `wickExpFun`, `integral_exp_mul_whiteNoise`, `memLp_two_wickExpFun`, `integral_wickExpFun_mul_orderedRectOutFun`, `wickExp_hasSum_orderedWienerIntegral`.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*


### Ordered Wiener Chaos for Periodic Space-Time White Noise

`PaperLib.Probability.SingularSPDE.KpzColeHopf.WienerChaos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/WienerChaos.lean) · 29 public theorems · 9 definitions · 1,324 lines

Constructs the ordered multiple Wiener–Itô integrals $I_n^{\mathrm{ord}} : L^2(\Delta_n) \to L^2(\mu)$ on the time-ordered simplex $\Delta_n = \{t_1 < \dots < t_n\} \subset (\mathbb{R} \times \mathbb{T}^1)^n$ as linear isometries, and establishes cross-degree orthogonality, the degree-$0$ action on constants, and vanishing expectation for positive degrees.

**Main declarations**

- `orderedSimplex`, `orderedSimplexMeasure`, `integral_orderedSimplex_prod_eq_div_factorial`, `integral_orderedSimplex_succ`.
- `OrderedRect`, `orderedRectFun`, `orderedRectOutFun`, `orderedWienerIntegral`.
- `orderedWienerIntegral_inner_eq_zero_of_ne`, `orderedWienerIntegral_zero_const`, `integral_orderedWienerIntegral_eq_zero`.

**Sources**: [Janson 1997](https://doi.org/10.1017/cbo9780511526169), *Gaussian Hilbert Spaces*; [Nualart 1995](https://doi.org/10.1007/978-1-4757-2437-0), *The Malliavin Calculus and Related Topics*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*; [Alberts, Khanin & Quastel 2014](https://doi.org/10.1214/13-aop858), *The intermediate disorder regime for directed polymers in dimension 1 + 1*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*


### Path-Space Distribution and Block Independence for `gluedWienerProcess`

`PaperLib.Probability.SingularSPDE.KpzColeHopf.WienerPathLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/KpzColeHopf/WienerPathLaw.lean) · 23 public theorems · 5 definitions · 368 lines

Flags: 1 formalization caveat

This module lifts the finite-dimensional distributional invariance and weak Markov property of `gluedWienerProcess` under `stdWienerInfinitePi` to Borel path-space identities on `C(ℝ≥0, ℝ)`.

**Main definitions and results**

- `ProbabilityTheory.KpzColeHopf.gluedWienerPath`: canonical continuous path map $\omega \mapsto (t \mapsto B_t(\omega)) \in C(\mathbb{R}_{\ge 0}, \mathbb{R})$.
- `ProbabilityTheory.KpzColeHopf.shiftPath`, `truncPath`, `negPath`, `scalePath`: measurable path-space transformations on $C(\mathbb{R}_{\ge 0}, \mathbb{R})$.
- `ProbabilityTheory.KpzColeHopf.map_negPath_gluedWienerPath`, `map_scalePath_gluedWienerPath`, `map_shiftPath_gluedWienerPath`: exact path-space distributional invariance under reflection, Brownian scaling, and time shifts.
- `ProbabilityTheory.KpzColeHopf.indepFun_shiftPath_truncPath`: independence of post-$t_0$ increments from the path truncated at $t_0$.
- `ProbabilityTheory.KpzColeHopf.integral_prod_disjoint_blocks`: factorization of expectations for products of functionals of Brownian increments over disjoint time blocks.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hairer & Pardoux 2015](https://doi.org/10.2969/jmsj/06741551), *A Wong-Zakai theorem for stochastic PDEs*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Step-2 Geometric Rough Paths, Wong–Zakai Convergence, and Stroock–Varadhan Support

`PaperLib.Probability.SingularSPDE.LyonsCorollaries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/LyonsCorollaries.lean) · 80 public theorems · 10 definitions · 1,175 lines

Extends `RoughVariation` and `LyonsLimit` with (under standard Lean axioms) step-2 truncated tensor Lie-group theory, smooth-signature invariances, continuous level-1 path extraction, convergence-in-measure and topological-support transfer theorems, and `@[megatheorem_corollary]` consequences of `lyons_universal_limit_theorem`: the continuous level-1 Itô–Lyons map, classical ODE uniqueness, deterministic and probabilistic Wong–Zakai theorems, Stroock–Varadhan topological support identities, and additive, zero-field, and trivial-driver rigidity corollaries.

**Main declarations**

- `ProbabilityTheory.tensorLevelTwoTranspose`, `ProbabilityTheory.tensorLevelOneOuter`, `ProbabilityTheory.truncateToStepTwo`, `ProbabilityTheory.stepTwoTensorInv`, `ProbabilityTheory.stepTwoExp`, `ProbabilityTheory.stepTwoLog`, `ProbabilityTheory.stepTwoExp_bch`, `ProbabilityTheory.IsStepTwoLieElement`, `ProbabilityTheory.IsStepTwoGeometricTensor`, `ProbabilityTheory.isStepTwoGeometricTensor_iff_symm`, `ProbabilityTheory.isTensorChenMultiplicative_stepTwo_iff`, `ProbabilityTheory.isStepTwoGeometricTensor_smoothSignature`, `ProbabilityTheory.isStepTwoGeometricTensor_truncateToStepTwo_geometricPRoughPath`, `ProbabilityTheory.exists_isStepTwoGeometricTensor_nontrivial`, `ProbabilityTheory.exists_not_isStepTwoGeometricTensor_nontrivial`: step-2 Chen–Lévy algebra.
- `ProbabilityTheory.abs_sub_le_dist_pRoughPath`, `ProbabilityTheory.smoothPRoughPath_congr_deriv`, `ProbabilityTheory.smoothPRoughPath_add_const`, `ProbabilityTheory.smoothSignatureLevel_smul`, `ProbabilityTheory.dense_smoothGeometricPRoughPath`, `ProbabilityTheory.geometricRoughPathLevelOnePath`, `ProbabilityTheory.dist_geometricRoughPathLevelOnePath_le`, `ProbabilityTheory.continuous_geometricRoughPathLevelOnePath`: smooth invariances & level-1 path.
- `ProbabilityTheory.tendstoInMeasure_comp_of_lipschitzOn_ball`, `ProbabilityTheory.support_map_eq_closure_image_of_closure`, `ProbabilityTheory.support_map_eq_closure_image_of_dense`: proved under standard Lean axioms, transfer theorems.
- `ProbabilityTheory.itoLyonsLevelOnePath`, `ProbabilityTheory.itoLyonsLevelOnePath_continuous`, `ProbabilityTheory.itoLyonsLevelOnePath_smooth_eq`, `ProbabilityTheory.itoLyonsLevelOnePath_lipschitzOn_ball`, `ProbabilityTheory.classicalRDESolution_unique_on_Icc`, `ProbabilityTheory.tendsto_itoLyonsLevelOnePath_of_smoothApproximation`, `ProbabilityTheory.tendstoInMeasure_itoLyonsMap`, `ProbabilityTheory.wongZakai_tendstoInMeasure_pVar`, `ProbabilityTheory.wongZakai_tendstoInMeasure_supNorm`: level-1 Itô–Lyons & Wong–Zakai.
- `ProbabilityTheory.stroockVaradhan_support_roughPath_of_family`, `ProbabilityTheory.stroockVaradhan_support_levelOne_of_family`, `ProbabilityTheory.stroockVaradhan_support_roughPath`, `ProbabilityTheory.stroockVaradhan_support_levelOne`: Stroock–Varadhan support theorems.
- `ProbabilityTheory.itoLyonsMap_const_eq_geometricPRoughPathLinearMap`, `ProbabilityTheory.itoLyonsMap_zero_vf`, `ProbabilityTheory.itoLyonsLevelOnePath_zero_vf`, `ProbabilityTheory.itoLyonsMap_trivial_driver`, `ProbabilityTheory.itoLyonsLevelOnePath_trivial_driver`: rigidity & specialization corollaries.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Lyons's Universal Limit Theorem for Geometric Rough Paths

`PaperLib.Probability.SingularSPDE.LyonsLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/LyonsLimit.lean) · 44 public theorems · 11 definitions · 1,086 lines

Formalizes classical rough differential equations, Lyons's Universal Limit Theorem (`lyons_universal_limit_theorem`, Lyons 1998, *Rev. Mat. Iberoam.* 14(2), Theorem 4.1.1), the Itô–Lyons solution map and Wong–Zakai convergence corollary, explicit base cases (additive RDEs for all $p \ge 1$, the `RoughPath.youngIntegral` bridge via `PaperLib.Probability.RoughPath.Sewing`, and scalar linear RDEs), and sharpness counterexamples (Lyons's rotating plane wave and Peano non-uniqueness for $\gamma = 1/2 < 1$).

**Main declarations**

- `ProbabilityTheory.IsClassicalRDESolution`, `ProbabilityTheory.lyons_universal_limit_theorem`, `ProbabilityTheory.itoLyonsMap`, `ProbabilityTheory.itoLyonsMap_continuous`, `ProbabilityTheory.itoLyonsMap_smooth_eq`, `ProbabilityTheory.itoLyonsMap_lipschitzOn_ball`, `ProbabilityTheory.eq_itoLyonsMap_of_continuous_of_smooth_eq`, `ProbabilityTheory.tendsto_itoLyonsMap_of_smoothApproximation`: Lyons's Universal Limit Theorem and Wong–Zakai convergence.
- `ProbabilityTheory.tensorLinearMap`, `ProbabilityTheory.pRoughPathLinearMap`, `ProbabilityTheory.geometricPRoughPathLinearMap`, `ProbabilityTheory.classicalRDE_eq_youngIntegral`, `ProbabilityTheory.scalarLinearVF`, `ProbabilityTheory.existsUnique_scalarLinearRDE_exp`, `ProbabilityTheory.scalarLinearSolMap`: explicit base cases (additive RDEs, Young integral bridge, and scalar linear RDEs).
- `ProbabilityTheory.rotatingWave`, `ProbabilityTheory.rotatingAreaVF`, `ProbabilityTheory.isLipGamma_rotatingAreaVF`, `ProbabilityTheory.rotatingWaveSol`, `ProbabilityTheory.tendsto_rotatingWave_levyArea`, `ProbabilityTheory.lyons_rotatingPlaneWave_supNorm_discontinuity`, `ProbabilityTheory.not_exists_continuous_supNorm_itoMap`, `ProbabilityTheory.peanoSqrtVF`, `ProbabilityTheory.exists_nonunique_rde_of_lipGamma_lt_one`: sharpness counterexamples.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Time-Grid Increment Bounds and Compact-Box Proximity in Probability

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.BoxProximity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/BoxProximity.lean) · 9 public theorems · 1 definitions · 1,499 lines

Establishes uniform-in-`N` $L^p$ (`1 ≤ p`) temporal and combined space-time increment bounds with arbitrary Hölder exponents $(\alpha, \beta)$ and spatial weights for `piecewiseTimeInterp` and `piecewiseTimeInterpPos`, shows almost-sure measurability via countable grid modifications, and proves compact-box proximity in probability to lattice càdlàg paths via `exists_interval_osc_bound_of_upgraded`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_probReal_piecewiseTimeInterp_box`, `tendsto_probReal_piecewiseTimeInterpPos_box`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Doob's $L^m$ Maximal Inequality and Right-Continuous Càdlàg Semimartingale Upgrade

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.CadlagUpgrade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/CadlagUpgrade.lean) · 6 public theorems · 1 definitions · 1,399 lines

This module provides two core probabilistic ingredients for the Dembo–Tsai microscopic SHE limit:

1. Finite-index and continuous-time càdlàg Doob $L^m$ ($m \ge 2$) maximal inequalities, proved from Mathlib's weak-type `MeasureTheory.maximal_ineq`, the layer-cake formula, and Hölder's inequality.
2. Pathwise everywhere-càdlàg, right-continuous null-augmented filtration (`𝒢 = (ℱ.ambientNullAugmentation P)₊`) upgrade of `HasMicroscopicHeatSemimartingale`, together with martingale preservation via uniform integrability (`Integrable.uniformIntegrable_condExp`), joint measurability, and shifted-bracket optional stopping.

**Public declarations** (extracted from source; the module docstring lists none)

`integral_sup'_pow_le_doob`, `exists_doob_cadlag_sup_bound`, `jointMeasurable_of_isCadlag_adapted`, `exists_cadlag_upgraded_microscopicHeat`, `stopped_bracket_martingale_of_upgraded`

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Piecewise-Linear Space-Time Path Approximations and $L^{32}$ Increment Estimates

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.CompactPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/CompactPaths.lean) · 19 public theorems · 4 definitions · 778 lines

Flags: 1 formalization caveat

Defines piecewise-linear temporal interpolation `piecewiseTimeInterp` and its positive-time variant `piecewiseTimeInterpPos` taking values in $C([a, b], C(\mathbb{R}))$ and $C((0, T], C(\mathbb{R}))$, establishes uniform $L^{32}$ space-time increment bounds from `PosSpaceTime`, and proves compact-box proximity in probability to lattice càdlàg paths via `exists_interval_osc_bound_of_upgraded`.

**Public declarations** (extracted from source; the module docstring lists none)

`timeGridPt`, `hatWeight`, `piecewiseTimeInterp`, `piecewiseTimeInterpPos`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Canonical Coordinate Filtrations, Trig-Cylinder Martingale Criteria, and Weak-Limit Transfer

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.CoordMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/CoordMartingale.lean) · 14 public theorems · 2 definitions · 977 lines

Provides three foundational tools for passing lattice martingale problems to continuous-path subsequential limits on $C([0, T], C(\mathbb{R}))$ and $C((0, T], C(\mathbb{R}))$:

1. Canonical coordinate filtrations `coordNearFiltration` and `coordPosFiltration` and their measurability/adaptedness properties.
2. `isAeMartingaleOn_coordNearFiltration_of_trig` and `isAeMartingaleOn_coordPosFiltration_of_trig`: Fourier/$\pi$-$\lambda$ criteria showing that a process is an `IsAeMartingaleOn` if its increments have mean $0$ and are orthogonal to trig-cylinder functionals $\cos(\sum \xi_q f(r_q, x_q))$ and $\sin(\sum \xi_q f(r_q, x_q))$ for $r_q \le s$.
3. Uniform-$L^p$ weak-convergence integral and Fatou transfer lemmas under `Tendsto μk atTop (𝓝 ν)`, together with continuity of `sheLinearMartingale`, `sheQuadMartingale`, `shePosLinearMartingale`, and `shePosQuadMartingale`.

**Public declarations** (extracted from source; the module docstring lists none)

`coordNearFiltration`, `coordPosFiltration`, `isAeMartingaleOn_coordNearFiltration_of_trig`, `isAeMartingaleOn_coordPosFiltration_of_trig`, `integral_le_liminf_of_tendsto_nonneg`, `tendsto_integral_of_tendsto_probMeas_unif_rpow`, `continuous_lineSpatialPairing_eval`, `continuous_sheLinearMartingale`, `continuous_sheQuadMartingale`, `continuous_shePosLinearMartingale`, `continuous_shePosQuadMartingale`

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Uniform-in-`N` Rescaled Discrete Heat Kernel Moments and Difference Bounds

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.DuhamelBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/DuhamelBounds.lean) · 16 public theorems · 0 definitions · 1,477 lines

Formalizes higher even spatial moments for the rescaled discrete heat kernel, exponentially weighted $\ell^1(\mathbb{Z})$ and $\ell^2(\mathbb{Z})$ bounds, spatial and temporal kernel difference estimates, weighted discrete and integral Hölder inequalities, and elementary time-integral bounds supporting Duhamel estimates.

**Main results**

- `tsum_discreteHeatKernel_pow_rescaled_le`: uniform-in-`N` even spatial moment bound.
- `tsum_discreteHeatKernel_pow_rescaled_small_le`: small-time (`N² r ≤ 1`) even spatial moment bound.
- `tsum_discreteHeatKernel_pow_eight_mul_exp_le`: exponentially weighted 8th spatial moment bound.
- `tsum_weighted_exp_of_sup_and_higher_exp`: weighted $\ell^1$ bound via finite-box splitting.
- `finset_sum_pow_le_of_weighted`, `integral_sum_pow_le_of_weighted`: weighted Hölder inequalities.
- `tsum_sq_discreteHeatKernel_sub_space_rescaled_le`, `tsum_sq_discreteHeatKernel_sub_time_rescaled_le`, `tsum_sq_discreteHeatKernel_rescaled_le`: rescaled supremum and exponentially weighted $\ell^2$ kernel and difference bounds.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Stochastic Duhamel Increment Helpers for Microscopic SHE Solutions

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.DuhamelIncrements` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/DuhamelIncrements.lean) · 13 public theorems · 1 definitions · 1,203 lines

Provides positive-time moment reductions from narrow-wedge parabolic bounds, pathwise kernel-integral identities, measurable jump-envelope bounds, and stochastic analysis helpers for the Duhamel noise term of `IsUpgradedMicroscopicHeat` processes.

**Main definitions**

- `duhamelNoiseTerm`: the Duhamel stochastic noise integral term on `[a, τ]`.

**Main results**

- `hasMicroscopicMomentBoundsOn_of_narrowWedge`: uniform positive-time $L^{2p}$ bounds on `[a, T]` (`0 < a`) from narrow-wedge parabolic moment bounds.
- `pathwiseKernelIntegral_split_sub`, `pathwiseKernelIntegral_sub_kernel`: splitting and kernel-difference identities for `DiscreteHeat.pathwiseKernelIntegral`.
- `exists_jump_envelope_of_upgraded`, `exists_jump_envelope_exp_bound`: measurable jump envelopes dominating weighted martingale jump sums over an interval.
- `integral_V_pow16_le_of_weighted_kernel_bound`: $L^{16}$ bound under a weighted kernel hypothesis for `IsUpgradedMicroscopicHeat` processes.
- `lintegral_rpow32_le_of_tendsto_ae`, `measurable_integrable_and_integral_intervalIntegral_le`: $L^{32}$ a.e.-limit and càdlàg interval-integral measurability and integrability helpers.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Corwin & Shen 2018](https://doi.org/10.1002/cpa.21744), *Open ASEP in the Weakly Asymmetric Regime*


### Pathwise Exponential Growth, Lattice Duhamel Representation, and Martingale Bounds

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.DuhamelRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/DuhamelRep.lean) · 7 public theorems · 1 definitions · 1,067 lines

This module bridges `intDiscreteLaplacian` with `DiscreteHeat.discreteLaplacian`, packages the upgraded càdlàg microscopic SHE semimartingale on `𝒢 = (ℱ.ambientNullAugmentation μ).rightCont`, establishes a.s. spatial exponential growth and the Fubini–Duhamel decomposition at fixed $N$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsUpgradedMicroscopicHeat`, `exists_upgraded_microscopicHeat`, `eventually_exists_upgraded_microscopicHeat`, `measurable_and_integral_intervalIntegral_abs_pow_le`, `exists_ae_exp_growth_and_duhamel_of_upgraded`, `discreteHeatKernel_le_exp_mul`, `pathwiseKernelIntegral_tendsto_duhamel_noise`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Temporal Drift and Initial-Data $L^{32}$ Increment Bounds

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.FieldIncrements` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/FieldIncrements.lean) · 6 public theorems · 0 definitions · 1,486 lines

Proves the temporal $L^{32}$ Duhamel drift increment bound, an $L^p$ Bochner-integrability transfer from `lintegral`, a general $k$-th exponentially weighted discrete heat kernel moment bound, spatial and temporal $L^{32}$ Duhamel initial-data increment bounds under Hölder-type initial increment hypotheses, and diagonal vanishing of `duhamelDriftTerm`. All results in this module are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.MicroscopicLimit.duhamelDriftTerm_time_lintegral_rpow32_le`: temporal $L^{32}$ `lintegral` bound for `duhamelDriftTerm`.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.integrable_and_integral_pow_le_of_lintegral`: transfers a `lintegral` bound on `|f|^p` into Bochner integrability and an integral bound.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.tsum_discreteHeatKernel_pow_mul_exp_le`: general $k$-th exponentially weighted spatial moment bound for the rescaled discrete heat kernel.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.duhamelInitTerm_space_lintegral_rpow32_of_holder`: spatial $L^{32}$ `lintegral` increment bound for `duhamelInitTerm` under Hölder-type initial increment bounds.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.duhamelInitTerm_time_lintegral_rpow32_of_holder`: temporal $L^{32}$ `lintegral` increment bound for `duhamelInitTerm` under Hölder-type initial increment bounds.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.duhamelDriftTerm_self`: diagonal vanishing of `duhamelDriftTerm`.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Duhamel Drift $L^{32}$ Spatial Increment Bounds for Microscopic Lattice SHE

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.IncrementBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/IncrementBounds.lean) · 16 public theorems · 2 definitions · 1,373 lines

Defines the Duhamel initial and drift terms for the upgraded microscopic lattice SHE, derives rescaled weighted $\ell^1$ kernel difference bounds and $L^{32}$ product-Hölder helpers, and proves an $L^{32}$ spatial increment bound for the Duhamel drift term.

**Main definitions**

- `duhamelInitTerm`: Duhamel initial-condition heat propagation term.
- `duhamelDriftTerm`: Duhamel drift integral term.

**Main results**

- `duhamel_decomp_of_upgraded`: Duhamel decomposition for an upgraded microscopic heat solution.
- `tsum_discreteHeatKernel_sub_space_rescaled_l1`: Rescaled weighted $\ell^1$ spatial kernel difference bound.
- `tsum_discreteHeatKernel_sub_time_rescaled_l1`: Rescaled weighted $\ell^1$ temporal kernel difference bound.
- `lintegral_rpow32_integral_tsum_le`: $L^{32}$ Hölder bound for weighted time-space integrals.
- `duhamelDriftTerm_space_lintegral_rpow32_le`: $L^{32}$ spatial increment bound for the Duhamel drift term.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Upgraded Weak-Pairing Increment Bounds

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.InterpBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/InterpBridge.lean) · 3 public theorems · 1 definitions · 746 lines

Establishes the rescaled martingale pairing term `weakPairingMart`, the martingale term $L^2$ bound `mart_L2_le`, and the combined upgraded weak-pairing increment $L^2$ estimate `microscopic_weak_pairing_L2_le_of_upgraded`.

**Public declarations** (extracted from source; the module docstring lists none)

`weakPairingMart`, `microscopic_weak_pairing_L2_le_of_upgraded`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Microscopic Interval Sup and Oscillation Bounds via Doob and Rosenthal

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.IntervalBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/IntervalBounds.lean) · 7 public theorems · 0 definitions · 761 lines

This module derives Doob maximal $L^q$ bounds, pathwise drift $L^q$ bounds, intervalwise supremum bounds, and $O(N^{-1/2})$ dyadic oscillation $L^{2 \cdot 2^r}$ bounds for `IsUpgradedMicroscopicHeat` on microscopic subintervals `[a, b] ⊆ [0, N^2 T]`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_martingale_sup_bound_of_upgraded`, `exists_drift_sup_bound_of_upgraded`, `exists_interval_sup_bound_of_upgraded`, `exists_interval_osc_bound_of_upgraded`

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Rosenthal 1970](https://doi.org/10.1007/bf02771562), *On the subspaces of L^p (p > 2) spanned by sequences of independent random variables*; [Hitczenko 1990](https://doi.org/10.1214/aop/1176990639), *Best Constants in Martingale Version of Rosenthal's Inequality*


### Uniform-in-`N` Weighted Discrete Heat Kernel Bounds and Narrow-Wedge Volterra Helpers

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.KernelMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/KernelMoment.lean) · 17 public theorems · 0 definitions · 1,493 lines

Uniform-in-`N` exponentially weighted pointwise, `ℓ¹`, and `ℓ²` bounds for the diffusively rescaled discrete heat kernel `p_{N^2 r}`, together with narrow-wedge `L²` Volterra helper estimates for the upgraded microscopic heat equation.

**Main results**

- `rescaled_discreteHeatKernel_mul_exp_abs_le`: uniform-in-`N` pointwise exponentially weighted bound for `N * p_{N^2 r}(w)`.
- `tsum_discreteHeatKernel_mul_exp_abs_rescaled_le` and `tsum_discreteHeatKernel_mul_neg_exp_abs_rescaled_le`: uniform-in-`N` `ℓ¹` bounds with positive and negative exponential weights.
- `tsum_discreteHeatKernel_sq_mul_exp_abs_rescaled_le` and `tsum_discreteHeatKernel_sq_mul_neg_exp_abs_rescaled_le`: uniform-in-`N` `ℓ²` bounds with positive and negative exponential weights.
- `narrowWedge_Q_props`: helper properties for the narrow-wedge `L²` Volterra setup under `IsUpgradedMicroscopicHeat`.
- `narrowWedge_noise_sum_le`: narrow-wedge `L²` noise-sum bound under `IsUpgradedMicroscopicHeat`.
- `microscopicCovErrorPairing_neg_test`: negation invariance of `microscopicCovErrorPairing` in the test function.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Full-Sequence Convergence and Dembo–Tsai Scaling-Limit Assembly

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.LimitSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/LimitSolution.lean) · 2 public theorems · 0 definitions · 482 lines

Upgrades subsequential weak convergence of patched space-time interpolants on $C([0, T], C(\mathbb{R}))$ and $C((0, T], C(\mathbb{R}))$ to full-sequence tightness and weak convergence in Skorokhod spaces via martingale-problem law uniqueness, assembling `demboTsai_microscopic_she_convergence_proof`.

**Public declarations** (extracted from source; the module docstring lists none)

`demboTsai_microscopic_she_convergence_proof`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*


### Rescaled Martingale and Covariation Bridge

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.MartingaleBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/MartingaleBridge.lean) · 13 public theorems · 2 definitions · 814 lines

Establishes summation by parts with vanishing boundary terms (`sum_latticeBox_mul_intDiscreteLaplacian`), orthogonality of increments (`integral_mul_eq_zero_of_isAeMartingaleOn`, `integral_mul_shifted_quad_eq_zero`), the macroscopically rescaled box martingale `rescaledHeatMartBox` and covariation integral `rescaledCovIntegralBox`, and their discrete decompositions (`rescaledHeatMartBox_eq_discrete_decomp`, `rescaledCovIntegralBox_sub_eq`).

**Public declarations** (extracted from source; the module docstring lists none)

`rescaledHeatMartBox`, `rescaledCovIntegralBox`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Narrow-Wedge Mollified Duhamel Identities

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowDuhamel.lean) · 4 public theorems · 0 definitions · 1,407 lines

Establishes the positive-time mollified Duhamel representation (`duhamel_nw_zero_mollified_of_env`) and mild-solution mollified identity (`mild_nw_mollified_of_mild`) under $L^1$/$L^2$ envelopes.

**Public declarations** (extracted from source; the module docstring lists none)

`memLp_lineSpatialPairing_of_exp`, `duhamel_nw_zero_mollified_of_env`, `mild_nw_mollified_of_mild`

**Sources**: [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*; [Chen & Dalang 2015](https://doi.org/10.1214/14-aop954), *Moments and growth indices for the nonlinear stochastic heat equation with rough initial conditions*


### Positive-Exponential Tilted Narrow-Wedge Envelopes

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowEnvelope.lean) · 4 public theorems · 0 definitions · 1,251 lines

Combines `narrowWedge_tilt_init_sum_le`, `narrowWedge_tilt_drift_sum_le`, and `narrowWedge_tilt_noise_sum_le` with `gronwall_volterra_narrowWedge` to obtain uniform-in-`(N, R)` tilted $L^2$ envelopes, and passes $R \to \infty$ to deduce microscopic exponential $L^2$ and uniform-in-$r$ exponential $L^1$ envelopes.

**Public declarations** (extracted from source; the module docstring lists none)

`narrowWedge_tilt_L2_envelope`, `narrowWedge_exp_L2_envelope`, `narrowWedge_exp_L1_envelope`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*


### Positive-Time Narrow-Wedge Grid-Ceiling Proximity

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowGridProx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowGridProx.lean) · 3 public theorems · 0 definitions · 1,066 lines

Proves `tendsto_rescaledHeatMartBox_pos_gridCeil_sub_L2` and `tendsto_rescaledQuadBox_pos_gridCeil_sub_L1`: uniform-in-`N` $L^2$ and $L^1$ proximity of `rescaledHeatMartBox` and `rescaledQuadBox` at `gridPosCeilTime T N s` vs `s` on `[ε, T]`.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Narrow-Wedge Gaussian Growth and Limit-Solution Assembly

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowGrowth.lean) · 3 public theorems · 0 definitions · 833 lines

Combines `NarrowMartingale`, `NarrowInit`, `NarrowNuEnv`, and `NarrowDuhamel` with a spatial $L^2$ Volterra–Gronwall comparison against the Picard mild solution from `exists_narrowWedgeMildShe_on` to upgrade any subsequential weak limit `ν` of `patchedNarrowTimeInterp hT Z N₀ N` to a full `IsNarrowWedgeSheMartingaleSolution`.

**Public declarations** (extracted from source; the module docstring lists none)

`narrowWedge_nu_gaussian_growth`, `isNarrowWedgeSheMartingaleSolution_of_tendsto_patchedNarrowTimeInterp`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*; [Chen & Dalang 2015](https://doi.org/10.1214/14-aop954), *Moments and growth indices for the nonlinear stochastic heat equation with rough initial conditions*


### Narrow-Wedge Initial Trace and Fatou Moment Bounds

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowInit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowInit.lean) · 4 public theorems · 0 definitions · 1,086 lines

Proves:

- `tendsto_microscopic_narrowWedge_init_L2`: $L^2$ convergence of rescaled initial lattice sums $N^{-1}\sum_x \varphi(x/N) Z_N(0, x) \to \varphi(0)$ from `HasMicroscopicNarrowWedgeInit`.
- `narrowWedge_init_trace_of_tendsto_patchedNarrowTimeInterp`: the Dirac $\delta_0$ `init_trace` property for any subsequential weak limit `ν` on $C((0, T], C(\mathbb{R}))$.
- `narrowWedge_nu_weighted_L2_bound`: Fatou-transferred uniform weighted $L^2$ moment bound on `ν`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_microscopic_narrowWedge_init_L2`, `narrowWedge_init_trace_of_tendsto_patchedNarrowTimeInterp`, `narrowWedge_nu_weighted_L2_bound`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*


### Positive-Time Narrow-Wedge SHE Martingale Identification

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowMartingale.lean) · 2 public theorems · 0 definitions · 780 lines

Proves `isPosTimeSheMartingale_of_tendsto_patchedNarrowTimeInterp`: any subsequential weak limit of the laws of `patchedNarrowTimeInterp hT Z N₀ N` on $C((0, T], C(\mathbb{R}))$ satisfies `IsPosTimeSheMartingale` with respect to `coordPosFiltration T`.

**Public declarations** (extracted from source; the module docstring lists none)

`isPosTimeSheMartingale_of_tendsto_patchedNarrowTimeInterp`

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*


### Limit-Law Positive-Exponential Spatial Envelopes

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowNuEnv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowNuEnv.lean) · 3 public theorems · 0 definitions · 878 lines

Transfers the microscopic exponential $L^2$ and uniform-in-$r$ exponential $L^1$ envelopes from `NarrowEnvelope` (`narrowWedge_exp_L2_envelope`, `narrowWedge_exp_L1_envelope`) to any subsequential weak limit `ν` of `patchedNarrowTimeInterp` on $C((0, T], C(\mathbb{R}))$ via compact-interval continuity, Fatou's lemma (`integral_le_liminf_of_tendsto_nonneg`), monotone convergence (`lintegral_iSup`), and Tonelli's theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`narrowWedge_nu_exp_L2_envelope`, `narrowWedge_nu_exp_L1_envelope`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*


### Truncated Positive-Exponential Tilt Bounds for Microscopic Narrow-Wedge SHE

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowTilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowTilt.lean) · 15 public theorems · 1 definitions · 1,464 lines

Establishes uniform-in-`N` and uniform-in-cutoff-`R` weighted $\ell^2$ bounds for the discrete heat initial and Duhamel drift terms under the truncated Lipschitz weight `phiTrunc γ β R (|x| / N) = γ * (|x| / N) - (γ + β) * max (|x| / N - R) 0`.

**Main definitions and results**

- `phiTrunc`: piecewise-linear truncated weight exponent.
- `tsum_discreteHeatKernel_mul_exp_phiTrunc_le`, `tsum_discreteHeatKernel_sq_mul_exp_phiTrunc_le`: tilted heat kernel bounds.
- `narrowWedge_tilt_init_sum_le`: uniform-in-`(N, R)` truncated-tilt initial propagation $\ell^2$ bound.
- `narrowWedge_tilt_drift_sum_le`: uniform-in-`(N, R)` truncated-tilt Duhamel drift $\ell^2$ bound.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Spitzer 1964](https://doi.org/10.1007/978-1-4684-6257-9), *Principles of Random Walk*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Corwin & Shen 2018](https://doi.org/10.1002/cpa.21744), *Open ASEP in the Weakly Asymmetric Regime*


### Truncated Tilt Noise Bound for Microscopic Narrow-Wedge SHE

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowTiltNoise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowTiltNoise.lean) · 2 public theorems · 0 definitions · 708 lines

Proves `narrowWedge_tilt_noise_sum_le`, the uniform-in-`(N, R)` truncated-tilt Walsh martingale noise $\ell^2$ bound.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Corwin & Shen 2018](https://doi.org/10.1002/cpa.21744), *Open ASEP in the Weakly Asymmetric Regime*


### Narrow-Wedge Initial, Drift, and Envelope $L^2$ Bounds

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NarrowWedgePairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NarrowWedgePairing.lean) · 5 public theorems · 0 definitions · 1,350 lines

Establishes the uniform-in-`N` weighted $L^2$ bounds for the discrete heat initial propagation (`narrowWedge_init_sum_le`) and drift Duhamel term (`narrowWedge_drift_sum_le`), and deduces the uniform Volterra envelope `√r * Q_N(r) ≤ M_Q` via `gronwall_volterra_narrowWedge` (`narrowWedge_L2_envelope`).

**Public declarations** (extracted from source; the module docstring lists none)

`narrowWedge_L2_envelope_of_mom`, `narrowWedge_L2_envelope`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Dalang, Khoshnevisan, Mueller et al. 2008](https://doi.org/10.1007/978-3-540-85994-9), *A Minicourse on Stochastic Partial Differential Equations*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*


### Near-Stationary Martingale Bridge

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NearBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NearBridge.lean) · 15 public theorems · 2 definitions · 1,498 lines

Flags: 1 formalization caveat

Upgrades the error-vanishing and space-time regularity bounds for `patchedNearTimeInterp` to $L^2$ convergence of the drift error (`tendsto_upgraded_drift_L2_zero`), $L^1$ convergence of the covariation error (`tendsto_upgraded_cov_L1_zero`), space-time $L^2$ lattice-box estimates (`near_Z'_L2_bounds`), a jointly measurable grid realization (`upgradedGridVal`, `patchedNearTimeInterpUpgraded`), and $L^2$ convergence of `sheLinearMartingale` to `rescaledHeatMartBox` (`tendsto_sheLinearMartingale_sub_rescaledHeatMartBox_L2`). All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.MicroscopicLimit.tendsto_upgraded_drift_L2_zero`
- `PaperLib.ProbabilityTheory.MicroscopicLimit.tendsto_upgraded_cov_L1_zero`
- `PaperLib.ProbabilityTheory.MicroscopicLimit.near_Z'_L2_bounds`
- `PaperLib.ProbabilityTheory.MicroscopicLimit.upgradedGridVal`
- `PaperLib.ProbabilityTheory.MicroscopicLimit.patchedNearTimeInterpUpgraded`
- `tendsto_sheLinearMartingale_sub_rescaledHeatMartBox_L2`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Time-Grid Ceiling Helpers and Discrete Martingale Proximity

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NearLimitSol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NearLimitSol.lean) · 10 public theorems · 2 definitions · 1,111 lines

Flags: 1 formalization caveat

Defines the time-grid ceiling index `gridCeilIdx` and grid time `gridCeilTime` on the uniform `N^3 + 1` mesh of `[0, T]`, establishes measurability of `patchedNearTimeInterpUpgraded` with respect to `rescaledFiltration` at `gridCeilTime T N s`, and proves $L^2$ and $L^1$ proximity lemmas (`tendsto_rescaledHeatMartBox_gridCeil_sub_L2` and `tendsto_rescaledQuadBox_gridCeil_sub_L1`) between `s` and `gridCeilTime T N s` for the box-truncated rescaled heat martingale and its compensated quadratic process.

**Public declarations** (extracted from source; the module docstring lists none)

`gridCeilIdx`, `gridCeilTime`

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Near-Stationary Martingale-Problem Preliminaries

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NearMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NearMartingale.lean) · 16 public theorems · 0 definitions · 1,242 lines

Provides subsequential limit identification ingredients for `patchedNearTimeInterp T Z N₀ N` on $C([0, T], C(\mathbb{R}))$: exponential second-moment growth bounds, initial-condition identification, measurability of rescaled box functionals, $L^2$/$L^4$ covariance-error and drift pairing estimates under `IsUpgradedMicroscopicHeat`, and spatial linear interpolation pairing bounds.

**Main results**

- `hasExpGrowthBound_of_tendsto_patchedNearTimeInterp`: exponential second-moment growth bound for subsequential weak limits of `patchedNearTimeInterp`.
- `init_eq_of_tendsto_patchedNearTimeInterp`: almost-sure initial condition `Z 0 = z₀` for subsequential weak limits under `HasMicroscopicNearStationaryInit`.
- `covErrorPairing_L2_le_of_upgraded`: $L^2$ bound on the covariance-error pairing.
- `driftPairing_L4_le_of_upgraded`: $L^4$ bound on the drift pairing.
- `abs_lineSpatialPairing_spatialLinearInterp_le`, `abs_lineSpatialPairing_spatialLinearInterp_sq_diff_le`: spatial linear interpolation pairing estimates.

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Gubinelli & Perkowski 2017](https://doi.org/10.1090/jams/889), *Energy solutions of KPZ are unique*


### Moment Bounds and Coordinate Adaptedness for Near-Stationary Approximations

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NearMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NearMoments.lean) · 13 public theorems · 0 definitions · 1,445 lines

Provides general $L^1$/$L^2$/$L^4$ integral bounds, continuity of `lineCompactBoxSup`, `coordNearFiltration`-measurability of `sheLinearMartingale` and `sheQuadMartingale`, and uniform-in-$N$ $L^2$/$L^4$ estimates for `patchedNearTimeInterp` and its martingale functionals.

**Public declarations** (extracted from source; the module docstring lists none)

`patchedNearTimeInterp_martingale_unif_bounds`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Near-Stationary Quadratic Martingale Proximity

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NearSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NearSolution.lean) · 2 public theorems · 0 definitions · 1,259 lines

Proves $L^1$ proximity between `sheQuadMartingale` on `patchedNearTimeInterpUpgraded` and the rescaled discrete compensated quadratic martingale `rescaledHeatMartBox ^ 2 - rescaledCovIntegralBox`.

**Main results**

- `tendsto_sheQuadMartingale_sub_rescaledQuadBox_L1`: convergence to $0$ in $L^1(P_N)$ of the difference between `sheQuadMartingale` and the rescaled discrete compensated quadratic martingale.
- `rescaledHeatMartBox_zero_scale`: `rescaledHeatMartBox` vanishes at lattice scale $N = 0$.

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Spatial and Temporal $L^{32}$ Increment Bounds for Duhamel Noise Term

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.NoiseIncrements` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/NoiseIncrements.lean) · 10 public theorems · 4 definitions · 1,317 lines

Establishes uniform $L^{32}$ spatial and temporal increment estimates for `duhamelNoiseTerm` on rescaled intervals `[N² a₀, N² s]` using `DuhamelIncrements` and `DuhamelBounds`.

**Public declarations** (extracted from source; the module docstring lists none)

`noiseCovConst`, `noiseCexp1`, `noiseCexp2`, `noiseCSup`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Rosenthal 1970](https://doi.org/10.1007/bf02771562), *On the subspaces of L^p (p > 2) spanned by sequences of independent random variables*


### Patched Continuous Space-Time Interpolants and Tightness

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.PathInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/PathInterp.lean) · 13 public theorems · 2 definitions · 886 lines

Flags: 2 formalization caveats

Defines the patched piecewise-linear space-time path approximations `patchedNearTimeInterp` in $C([0, T], C(\mathbb{R}))$ and `patchedNarrowTimeInterp` in $C((0, T], C(\mathbb{R}))$, establishes their almost-sure Borel measurability, proves sequential tightness and existence of weakly convergent subsequences via `PathTightness`, and records compact-box proximity in probability to the microscopic càdlàg trajectories.

**Public declarations** (extracted from source; the module docstring lists none)

`patchedNearTimeInterp`, `aemeasurable_patchedNearTimeInterp`, `isTight_patchedNearTimeInterp`, `exists_subseq_tendsto_patchedNearTimeInterp`, `patchedNarrowTimeInterp`, `aemeasurable_patchedNarrowTimeInterp`, `isTight_patchedNarrowTimeInterp`, `exists_subseq_tendsto_patchedNarrowTimeInterp`

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Path-Space Tightness and Subsequential Weak Convergence

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.PathTightness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/PathTightness.lean) · 26 public theorems · 11 definitions · 1,485 lines

Develops a textbook-general toolkit for tightness and weak convergence in spaces of space-time continuous functions:

- 2D dyadic chaining and Arzelà–Ascoli compactness on $[0, 1]^2$ and affine boxes $[a, b] \times [-K, K]$ for arbitrary summable dyadic edge-increment bounds and their geometric decay specialization;
- Markov $L^p$ tail bounds for general exponents $p > 0$ on $[0, 1]^2$ and anisotropic $(\alpha, \beta)$ increment bounds ($1 \le \alpha \le \beta$) on $[a, b] \times [-K, K]$;
- closed exhaustion embeddings $C(X, \mathbb{R}) \hookrightarrow \prod_n C(B_n, \mathbb{R})$, Polishness of $C([0, T], C(\mathbb{R}))$ and $C((0, T], C(\mathbb{R}))$, and Prokhorov tightness with subsequential and full-sequence weak convergence.

**Main definitions**

- `PaperLib.ProbabilityTheory.MicroscopicLimit.unitDyadic`: level-$n$ dyadic coordinate $k / 2^n \in [0, 1]$.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.dyadicEdgeMax`: maximum adjacent level-$n$ dyadic edge increment of a function on $[0, 1]^2$.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.unitSquareModulusSet`: equicontinuous modulus set in $C([0, 1]^2, \mathbb{R})$ determined by an origin bound and a sequence of dyadic edge bounds.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.boxAffineHomeo` and `PaperLib.ProbabilityTheory.MicroscopicLimit.boxModulusSet`: affine homeomorphism $[0, 1]^2 \simeq_t [a, b] \times [-K, K]$ and transported box modulus set.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.restrictSeq`: coordinate restriction map $C(X, \mathbb{R}) \to \prod_n C(B_n, \mathbb{R})$.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.NearStatBox` and `PaperLib.ProbabilityTheory.MicroscopicLimit.NarrowWedgeBox`: compact exhaustion boxes for $[0, T] \times \mathbb{R}$ and $(0, T] \times \mathbb{R}$.

**Main results**

- `PaperLib.ProbabilityTheory.MicroscopicLimit.isCompact_unitSquareModulusSet` and `PaperLib.ProbabilityTheory.MicroscopicLimit.isCompact_unitSquareModulusSet_geom`: compactness of unit-square modulus sets for arbitrary summable and geometric dyadic bounds.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.probReal_unitSquareModulusSet_compl_le` and `PaperLib.ProbabilityTheory.MicroscopicLimit.probReal_unitSquareModulusSet_geom_compl_le`: Markov $L^p$ tail bounds on $[0, 1]^2$ for general summable and geometric thresholds.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.isCompact_boxModulusSet`, `PaperLib.ProbabilityTheory.MicroscopicLimit.isCompact_boxModulusSet_geom`, `PaperLib.ProbabilityTheory.MicroscopicLimit.probReal_boxModulusSet_compl_le`, and `PaperLib.ProbabilityTheory.MicroscopicLimit.probReal_boxModulusSet_geom_compl_le`: compactness and anisotropic $(\alpha, \beta)$ Markov $L^p$ tail bounds on $[a, b] \times [-K, K]$.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.isClosedEmbedding_restrictSeq`, `PaperLib.ProbabilityTheory.MicroscopicLimit.isCompact_restrictSeq_pi`, and `PaperLib.ProbabilityTheory.MicroscopicLimit.isTightMeasureSet_of_exhaustion_stages`: closed exhaustion embeddings and stage-wise tightness on $C(I, C(\mathbb{R}))$.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.instPolishSpaceNearStatCont`, `PaperLib.ProbabilityTheory.MicroscopicLimit.instPolishSpaceNarrowWedgeCont`, and `PaperLib.ProbabilityTheory.MicroscopicLimit.polishSpace_narrowWedgeCont`: Polishness of $C([0, T], C(\mathbb{R}))$ and $C((0, T], C(\mathbb{R}))$.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.exists_subseq_tendsto_of_isTightMeasureSet` and `PaperLib.ProbabilityTheory.MicroscopicLimit.tendsto_of_isTightMeasureSet_unique_subseq`: Prokhorov subsequential and unique-limit weak convergence on Polish spaces.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*


### Positive-Time Narrow-Wedge Error Vanishing Bridge

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.PosErrorBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/PosErrorBridge.lean) · 6 public theorems · 0 definitions · 855 lines

Proves `L^4` drift-error bounds and `L^2` covariance-error bounds on `[ε, T]` for upgraded microscopic heat solutions under `HasMicroscopicNarrowWedgeMomentBounds`, together with `L^2` and `L^1` error convergence under `HasMicroscopicErrorVanishingOn ε T`.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Corwin & Shen 2018](https://doi.org/10.1002/cpa.21744), *Open ASEP in the Weakly Asymmetric Regime*


### Positive-Time Narrow-Wedge Martingale Bridge

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.PosMartBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/PosMartBridge.lean) · 26 public theorems · 6 definitions · 1,327 lines

Flags: 1 formalization caveat

Provides `posStartTime`, `gridPosCeilTime`, `patchedNarrowTimeInterpUpgraded`, `coordPosFiltration` measurability of `shePosLinearMartingale` and `shePosQuadMartingale`, uniform `L^2`/`L^4` moments of `patchedNarrowTimeInterp` on `[ε, T]`, and upgraded space-time / error-vanishing estimates on `[ε / 2, T]`.

**Public declarations** (extracted from source; the module docstring lists none)

`posStartTime`, `gridPosCeilIdx`, `gridPosCeilTime`, `patchedNarrowTimeInterpUpgraded`, `patchedNarrowTimeInterp_pos_martingale_unif_bounds`, `posUpgradedGridVal`

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Amir, Corwin & Quastel 2010](https://doi.org/10.1002/cpa.20347), *Probability distribution of the free energy of the continuum directed random polymer in 1 + 1 dimensions*


### Positive-Time Narrow-Wedge Martingale Proximity

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.PosMartProx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/PosMartProx.lean) · 4 public theorems · 0 definitions · 979 lines

Proves that shifted discrete martingales `M_t - M_ε` and compensated quadratic martingales `(M_t - M_ε)^2 - (A_t - A_ε)` are `IsAeMartingaleOn` on `[ε, T]`, and establishes `L^2` proximity between `shePosLinearMartingale` and the shifted discrete martingale difference `M_t - M_ε`.

**Main results**

- `rescaledHeatMartBox_diff_isAeMartingaleOn`: the shifted discrete martingale `M_t - M_ε` is `IsAeMartingaleOn` on `[ε, T]`.
- `rescaledQuadBox_diff_isAeMartingaleOn`: the shifted compensated quadratic martingale `(M_t - M_ε)^2 - (A_t - A_ε)` is `IsAeMartingaleOn` on `[ε, T]`.
- `tendsto_shePosLinearMartingale_sub_rescaledHeatMartBox_diff_L2`: `L^2` convergence of the difference between `shePosLinearMartingale` and the shifted discrete martingale `M_t - M_ε` to `0`.

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Positive-Time Narrow-Wedge Quadratic Martingale Proximity

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.PosQuadProx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/PosQuadProx.lean) · 2 public theorems · 0 definitions · 1,289 lines

Proves `L^1` proximity between `shePosQuadMartingale` on `patchedNarrowTimeInterpUpgraded` and the shifted discrete quadratic martingale `(M_t - M_ε)^2 - (A_t - A_ε)`.

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_shePosQuadMartingale_sub_rescaledQuadBox_diff_L1`

**Sources**: [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Temporal, Positive-Time, and Nearest-Neighbor Space-Time $L^{32}$ Bounds

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.PosSpaceTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/PosSpaceTime.lean) · 3 public theorems · 15 definitions · 1,117 lines

Proves uniform-in-`N` temporal and combined space-time $L^{32}$ moment and increment bounds for microscopic lattice stochastic heat equation (SHE) fields in the near-stationary regime on $[0, T]$ and the narrow-wedge regime on $[\varepsilon, T]$ ($0 < \varepsilon \le T$), together with an $O(N^{-1/2})$ nearest-neighbor $L^2$ gradient bound derived by $L^{32} \to L^2$ monotonicity. All results in this module are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.ProbabilityTheory.MicroscopicLimit.eventually_nearStationary_spaceTime_bounds`: eventual uniform-in-`N` $L^{32}$ moment, spatial increment, and temporal increment bounds for near-stationary microscopic SHE fields on $[0, T]$.
- `PaperLib.ProbabilityTheory.MicroscopicLimit.eventually_narrowWedge_spaceTime_bounds`: eventual uniform-in-`N` $L^{32}$ moment, spatial increment, and temporal increment bounds for narrow-wedge microscopic SHE fields on $[\varepsilon, T]$ ($0 < \varepsilon \le T$).
- `PaperLib.ProbabilityTheory.MicroscopicLimit.nn_sq_le_of_rpow32_space`: $O(N^{-1/2})$ nearest-neighbor $L^2$ increment bound deduced from a spatial $L^{32}$ increment bound.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Corwin & Shen 2018](https://doi.org/10.1002/cpa.21744), *Open ASEP in the Weakly Asymmetric Regime*


### Microscopic Lattice SHE Operators, Diffusive Rescaling, and Unbundled Predicates

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.Predicates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/Predicates.lean) · 28 public theorems · 16 definitions · 380 lines

Flags: 2 formalization caveats

Formalizes the unbundled microscopic lattice stochastic heat equation (SHE) operators, diffusive rescaling $(N^2 t, N x)$, and unbundled martingale/covariation/hydrodynamic/initial-data predicates supporting `PaperLib.Probability.SingularSPDE.MicroscopicSHE`.

**Public declarations** (extracted from source; the module docstring lists none)

`intDiscreteLaplacian`, `microscopicMacroEval`, `microscopicDriftPairing`, `microscopicCovErrorPairing`, `restrictPosToIcc`, `microscopicHeatMartingale`, `microscopicCovDensity`, `microscopicBracketMartingale`, `HasMicroscopicHeatSemimartingale`, `HasMicroscopicErrorVanishingOn`, `HasMicroscopicMomentBoundsOn`, `HasMicroscopicNarrowWedgeMomentBounds`, `HasMicroscopicNearStationaryInit`, `HasMicroscopicNarrowWedgeInit`, `HasMicroscopicPathRealizationOn`, `HasMicroscopicPosPathRealization`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Corwin & Shen 2018](https://doi.org/10.1002/cpa.21744), *Open ASEP in the Weakly Asymmetric Regime*


### Positive-Time Initial Bounds and Near-Stationary Spatial $L^{32}$ Estimates

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.SpaceTimeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/SpaceTimeBounds.lean) · 22 public theorems · 7 definitions · 1,394 lines

Proves positive-time $L^{32}$ spatial and temporal increment bounds for `duhamelInitTerm` (`duhamelInitTerm_space_lintegral_rpow32_of_pos`, `duhamelInitTerm_time_lintegral_rpow32_of_pos`), establishes measurability and algebraic Duhamel-decomposition helpers, and combines the initial, drift, and noise Duhamel estimates into a uniform-in-`N` $L^{32}$ spatial increment bound on `[0, T]` for near-stationary microscopic SHE fields (`nearStationary_space_rpow32`).

**Public declarations** (extracted from source; the module docstring lists none)

`spCsp`, `spCexp5`, `spInitC`, `spDriftC`, `spNoiseAC`, `spNoiseBC`, `nearStatSpConst`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*


### Spatial Pairing and Rescaled Filtrations

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.SpatialPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/SpatialPairing.lean) · 7 public theorems · 1 definitions · 880 lines

Defines the macroscopically rescaled filtration (`rescaledFiltration`) and establishes deterministic bounds for smooth compactly supported test functions together with cell-integral comparisons between continuous spatial pairings of `spatialLinearInterp` and rescaled discrete lattice sums.

**Main definitions**

- `rescaledFiltration`: the macroscopically rescaled filtration `s ↦ ℱ (N^2 * s)`.

**Main results**

- `exists_bounds_of_contDiff_hasCompactSupport`, `exists_exp_bounds_of_contDiff_hasCompactSupport`: uniform, Lipschitz, and exponential decay bounds for smooth compactly supported test functions.
- `abs_second_diff_sub_deriv2_le`: third-order symmetric second-difference estimate.
- `abs_lineSpatialPairing_spatialLinearInterp_sub_le`: linear spatial-pairing comparison between `spatialLinearInterp` and the rescaled lattice sum.
- `abs_lineSpatialPairing_spatialLinearInterp_sq_sub_le`: quadratic spatial-pairing comparison.
- `abs_lineSpatialPairing_deriv2_sub_discreteLaplacian_le`: comparison between pairings with `φ''` and the rescaled discrete Laplacian sum.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Time-Diagonal $L^2$ Orthogonality and Rosenthal Moment Bounds

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.TimeDiagBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/TimeDiagBounds.lean) · 4 public theorems · 0 definitions · 1,452 lines

This module proves the $L^2$ (`r = 0`) kernel-integral orthogonality bound without jump terms (together with its lattice-box exhaustion limit) and extends `DiscreteHeatRosenthal` to general $2^r$-level continuous-time Rosenthal moment bounds under time-diagonal dominance.

**Main results**

- `ProbabilityTheory.MicroscopicLimit.integral_pathwiseKernelIntegral_sq_le_of_timeDiag`: $L^2$ kernel-integral orthogonality bound without jump terms under time-diagonal dominance.
- `ProbabilityTheory.MicroscopicLimit.integral_limit_latticeBox_sq`: lattice-box exhaustion (`L → ∞`) for the $L^2$ orthogonality bound.
- `ProbabilityTheory.MicroscopicLimit.integral_pathwiseKernelIntegral_rosenthal_of_timeDiag`: unstopped continuous-time càdlàg martingale Rosenthal moment bound under time-diagonal dominance.

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Rosenthal 1970](https://doi.org/10.1007/bf02771562), *On the subspaces of L^p (p > 2) spanned by sequences of independent random variables*; [Hitczenko 1990](https://doi.org/10.1214/aop/1176990639), *Best Constants in Martingale Version of Rosenthal's Inequality*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Covariation Dominance and Upgraded Rosenthal/L² Wrappers

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.UpgradedBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/UpgradedBounds.lean) · 6 public theorems · 0 definitions · 997 lines

This module proves the AM-GM finite-range covariation dominance bounds and specializes the time-diagonal $L^2$ orthogonality and continuous-time Rosenthal inequalities to `IsUpgradedMicroscopicHeat`.

**Main results**

- `cov_diag_sum_le_of_upgraded`, `cov_abs_sum_le_of_upgraded`: AM-GM finite-range covariation dominance bounds.
- `jointMeasurable_Z'_of_upgraded`: joint measurability of `Z'` on `Icc a b × Ω`.
- `integral_pathwiseKernelIntegral_rosenthal_of_upgraded`: specialized time-diagonal Rosenthal bound for `IsUpgradedMicroscopicHeat`.
- `integral_pathwiseKernelIntegral_sq_le_of_upgraded`: specialized time-diagonal $L^2$ kernel-integral orthogonality bound for `IsUpgradedMicroscopicHeat`.

**Sources**: [Jacod & Shiryaev 2003](https://doi.org/10.1007/978-3-662-05265-5), *Limit Theorems for Stochastic Processes*; [Protter 2005](https://doi.org/10.1007/978-3-662-10061-5), *Stochastic Integration and Differential Equations*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Rosenthal 1970](https://doi.org/10.1007/bf02771562), *On the subspaces of L^p (p > 2) spanned by sequences of independent random variables*


### Microscopic Weak-Pairing $L^2$ Helpers

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.WeakPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/WeakPairing.lean) · 20 public theorems · 5 definitions · 1,482 lines

Provides the analytical and $L^2$ building blocks for microscopic weak-pairing estimates with exponentially decaying $C^2$ test functions:

- Discrete integration by parts (`sum_Icc_mul_discreteLaplacian`) and second-order difference bounds (`abs_second_diff_le_of_exp_bound`).
- Exponentially weighted $L^2$ summability and box-truncation convergence (`tsum_exp_neg_le_of_pos`, `l2_tsum_weighted_tail_zero`) together with $s^{-1/2}$-weighted time-integral $L^2$ domination (`l2_time_invSqrt_integral_le`, `l2_le_of_le_integral_QBox`).
- Exponentially fast $L^2$ decay of discrete Green's identity boundary terms (`weakPairingBdy`, `bdy_L2_tendsto_zero`) and $L^2$ bounds for the rescaled discrete-Laplacian and drift pairing integrals (`weakPairingIntLap`, `intLap_L2_le`, `weakPairingDrift`, `drift_L2_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`weakPairingBdyTerm`, `weakPairingBdy`, `weakPairingQBox`, `weakPairingIntLap`, `weakPairingDrift`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*


### Whole-Line SHE Martingale-Problem Identification

`PaperLib.Probability.SingularSPDE.MicroscopicLimit.WholeLineLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicLimit/WholeLineLimit.lean) · 2 public theorems · 0 definitions · 663 lines

Completes `isWholeLineSheMartingaleSolution_of_tendsto_patchedNearTimeInterp`: any subsequential weak limit of the laws of `patchedNearTimeInterp T Z N₀ N` on $C([0, T], C(\mathbb{R}))$ is an `IsWholeLineSheMartingaleSolution` with respect to `coordNearFiltration T`.

**Public declarations** (extracted from source; the module docstring lists none)

`isWholeLineSheMartingaleSolution_of_tendsto_patchedNearTimeInterp`

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Gubinelli & Perkowski 2017](https://doi.org/10.1090/jams/889), *Energy solutions of KPZ are unique*


### Dembo–Tsai Microscopic-to-Continuum Stochastic Heat Equation Scaling Limits

`PaperLib.Probability.SingularSPDE.MicroscopicSHE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/MicroscopicSHE.lean) · 31 public theorems · 3 definitions · 1,114 lines

Formalizes the unbundled microscopic lattice stochastic heat equation (SHE) operators, diffusive rescaling $(N^2 t, N x)$, unbundled martingale/covariation/hydrodynamic/initial-data predicates, (under standard Lean axioms) base-case and hypothesis-sharpness witnesses, Skorokhod pushforwards of the canonical continuum SHE laws, the Dembo–Tsai (2016) microscopic-to-continuum SHE convergence megatheorem, and its combined compact-space-time perturbation-transfer corollaries on $\mathscr{D}([0, T], C(\mathbb{R}))$ and $\mathscr{D}((0, T], C(\mathbb{R}))$.

**Main declarations**

- Discrete Laplacian, diffusive rescaling, and test pairings (under standard Lean axioms): `ProbabilityTheory.intDiscreteLaplacian`, `ProbabilityTheory.microscopicMacroEval`, `ProbabilityTheory.microscopicDriftPairing`, `ProbabilityTheory.microscopicCovErrorPairing`, `ProbabilityTheory.microscopicHeatMartingale`, `ProbabilityTheory.microscopicCovDensity`, `ProbabilityTheory.microscopicBracketMartingale`, `ProbabilityTheory.restrictPosToIcc`.
- Unbundled microscopic SHE predicates and positive/negative witnesses (in Lean with standard axioms): `ProbabilityTheory.HasMicroscopicHeatSemimartingale`, `ProbabilityTheory.HasMicroscopicErrorVanishingOn`, `ProbabilityTheory.HasMicroscopicMomentBoundsOn`, `ProbabilityTheory.HasMicroscopicNarrowWedgeMomentBounds`, `ProbabilityTheory.HasMicroscopicNearStationaryInit`, `ProbabilityTheory.HasMicroscopicNarrowWedgeInit`, `ProbabilityTheory.HasMicroscopicPathRealizationOn`, `ProbabilityTheory.HasMicroscopicPosPathRealization`.
- Base cases (under standard Lean axioms) and hypothesis-sharpness counterexamples: `ProbabilityTheory.microscopicShe_const_zero_coupling_baseCase`, `ProbabilityTheory.microscopicShe_zero_baseCase`, `ProbabilityTheory.not_tight_diverging_const_microscopicShe`, `ProbabilityTheory.zero_diffusivity_stationary_spike_sharpness`, `ProbabilityTheory.hasMicroscopicNarrowWedgeMomentBounds_invSqrt_dirac`, `ProbabilityTheory.eq_zero_of_discreteHeat_exp_bound`, `ProbabilityTheory.not_hasMicroscopicNarrowWedgeMomentBounds_add_nonzero_discreteHeat`, `ProbabilityTheory.not_hasMicroscopicHeatSemimartingale_of_ae_drift_exceeds`, `ProbabilityTheory.not_hasMicroscopicHeatSemimartingale_of_ae_covError_exceeds`.
- Skorokhod continuum SHE pushforward laws (`@[megatheorem_corollary]`): `ProbabilityTheory.skorokhodWholeLineSheLaw`, `ProbabilityTheory.skorokhodNarrowWedgeSheLaw`, `ProbabilityTheory.skorokhodNarrowWedgeSheLawOn`.
- Proved megatheorem and `@[megatheorem_corollary]` transfer theorems: `ProbabilityTheory.demboTsai_microscopic_she_convergence`, `ProbabilityTheory.demboTsai_nearStationary_convergence`, `ProbabilityTheory.demboTsai_narrowWedge_convergence`, `ProbabilityTheory.demboTsai_nearStationary_perturbation_transfer`, `ProbabilityTheory.demboTsai_narrowWedge_perturbation_transfer`.

**Sources**: [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Dembo & Tsai 2015](https://doi.org/10.1007/s00220-015-2527-1), *Weakly Asymmetric Non-Simple Exclusion Process and the Kardar–Parisi–Zhang Equation*; [Bertini & Giacomin 1997](https://doi.org/10.1007/s002200050044), *Stochastic Burgers and KPZ Equations from Particle Systems*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Proof of Hairer's Negative-Regularity Distributional Reconstruction Theorem

`PaperLib.Probability.SingularSPDE.NegReconstructionProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/NegReconstructionProof.lean) · 1 public theorems · 6 definitions · 1,499 lines

This module proves `ProbabilityTheory.hairer_distributional_reconstruction_neg` via the Caravenna–Zambotti mollifier-series construction (without wavelets), using the vanishing-moment mollifier and anisotropic Taylor remainder bounds from `AnisotropicMollifier`:

1. Local model-norm bounds and continuity for `x ↦ (P x (f x))(ρ_{m, x})`.
2. Construction of the reconstructed distribution `R ∈ 𝓓'(ℝ^d, ℝ)` via `TestFunction.mkCLM`.
3. Head/tail decomposition proving `HasReconstructionBound`.

**Public declarations** (extracted from source; the module docstring lists none)

`hairer_distributional_reconstruction_neg_proof`

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Periodic Derivatives, Bernstein Inequalities, Hölder Embeddings, and Bessel Inverse

`PaperLib.Probability.SingularSPDE.PamBernstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamBernstein.lean) · 37 public theorems · 1 definitions · 1,301 lines

Under standard Lean axioms, harmonic analysis for 2D PAM on $\mathbb{T}^2 = (\mathbb{R}/\mathbb{Z})^2$:

- Periodic partial derivatives $\partial_m$, linearity lemmas, and modewise Besov bounds.
- Unified $L^1$ multiplier bound on the dyadic annulus $1/2 \le \|\eta\| \le 4$ via `SchwartzMap.exists_integral_norm_fourierInv_le_of_support_subset` ($N = 2$).
- Bernstein inequalities for $\partial_m$ and $\Delta$, MVT block Lipschitz bounds, and uniform Besov-to-Hölder regularity for $0 < \alpha < 1$.
- Bessel potential smoothing $(1 - \Delta)^{-1} : \mathcal{C}^\beta \to \mathcal{C}^{\beta + 2}$ and little-Besov preservation $(1 - \Delta)^{-1} : c^\beta \to c^{\beta + 2}$.

**Public declarations** (extracted from source; the module docstring lists none)

`pamPartialDeriv`, `torusPartialDeriv_val`, `torusPartialDeriv_zero`, `torusPartialDeriv_add`, `torusPartialDeriv_sub`, `torusPartialDeriv_neg`, `torusPartialDeriv_smul`, `torusLaplacian_add`, `torusLaplacian_sub`, `torusLaplacian_neg`, `torusLaplacian_smul`, `torusLaplacian_eq_sum_partialDeriv`, `torusBesselInv_add`, `torusBesselInv_sub`, `torusBesselInv_neg`, `torusBesselInv_smul`, `isSmoothTorusDist_torusBesselInv`, `torusHeatSemigroup_add_dist`, `torusHeatSemigroup_sub`, `torusHeatSemigroup_neg`, `torusHeatSemigroup_smul`, `torusHeatSemigroup_torusLaplacian_comm`, `torusHeatSemigroup_torusBesselInv_comm`, `norm_lpSymbol_mul_val_le_supNorm`, `norm_torusLPBlock_neg_one_multiplier_le`, `norm_val_le_of_memTorusBesovHolder`, `norm_sq_add_smul_basisFun`, `exists_annulus_multiplier_l1_const`, `norm_torusLPBlock_nonneg_multiplier_le`, `exists_bernstein_partialDeriv_const`, `exists_memTorusBesovHolder_partialDeriv_const`, `exists_memTorusBesovHolder_laplacian_const`, `exists_mvt_torusLPBlock_const`, `exists_besov_holder_partialSum_const`, `exists_besov_holder_rep_const`, `exists_besselInv_block_const`, `exists_memTorusBesovHolder_besselInv_const`, `memLittleTorusBesovHolder_torusBesselInv`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*


### Periodic Bony Paraproduct, Resonant Product, and Young Product Bounds on $\mathbb{T}^2$

`PaperLib.Probability.SingularSPDE.PamBonyBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamBonyBounds.lean) · 46 public theorems · 2 definitions · 1,411 lines

Littlewood–Paley shell bounds and Bony calculus estimates on $\mathbb{T}^2 = (\mathbb{R}/\mathbb{Z})^2$:

- Shell decomposition `torusParaShell` of $u \prec v$ with sharp dyadic spectral localization $k_0 - 3 \le j \le k_0 + 4$.
- Sharp $L^\infty$ left-argument paraproduct bound (`exists_paraproduct_rep_bound_const`), positive-regularity (`exists_paraproduct_pos_const`) and negative-regularity (`exists_paraproduct_neg_const`) paraproduct bounds, and little-Besov preservation (`memLittleTorusBesovHolder_torusParaproduct`).
- Resonant shell decomposition `torusResShell` of $u \circ v$ with localization $j \ge k_0 - 2$, modewise convergence `HasTorusResonantProduct`, $\mathcal{C}^{\alpha+\beta}$ bound (`exists_resonant_const`), symmetry, and bilinearity.
- Young product bound `exists_young_product_const` in $\mathcal{C}^{\min(\alpha,\beta)}$ for all $\alpha + \beta > 0$, symmetry (`torusProduct_comm`), and bilinearity.

**Public declarations** (extracted from source; the module docstring lists none)

`pamBlockMulHat_comm`, `torusBlockMulHat_add_left`, `torusBlockMulHat_add_right`, `torusBlockMulHat_smul_left`, `torusBlockMulHat_smul_right`, `torusBlockMulDist_comm`, `torusBlockMulDist_add_left`, `torusBlockMulDist_add_right`, `torusBlockMulDist_smul_left`, `torusBlockMulDist_smul_right`, `torusParaShell`, `torusParaShell_val`, `torusBlockMulHat_para_eq_zero_of_norm_lt`, `torusBlockMulHat_para_eq_zero_of_norm_gt`, `summable_torusParaShell_val`, `torusParaproduct_add_left`, `torusParaproduct_add_right`, `torusParaproduct_smul_left`, `torusParaproduct_smul_right`, `lpSymbol_mul_torusParaShell_val_eq_zero`, `pamLPBlock_para_eq_sum`, `norm_torusLPBlock_torusParaShell_le`, `rpow_mul_norm_torusLPBlock_torusParaproduct_le_sum`, `exists_paraproduct_rep_bound_const`, `exists_paraproduct_pos_const`, `memLittleTorusBesovHolder_torusParaproduct`, `exists_paraproduct_neg_const`, `torusResShell`, `torusResShell_val`, `torusBlockMulHat_res_eq_zero_of_norm_gt`, `lpSymbol_mul_torusResShell_val_eq_zero`, `hasTorusResonantProduct_of_add_pos`, `exists_resonant_const`, `torusResonant_comm`, `torusResonant_add_left`, `torusResonant_add_right`, `torusResonant_sub_left`, `torusResonant_sub_right`, `torusResonant_smul_left`, `torusResonant_smul_right` …

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*


### Gubinelli–Imkeller–Perkowski Three-Term Commutator on $\mathbb{T}^2$

`PaperLib.Probability.SingularSPDE.PamCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamCommutator.lean) · 3 public theorems · 0 definitions · 1,332 lines

This module proves, under standard Lean axioms, the single-block paraproduct commutator estimate, the Gubinelli–Imkeller–Perkowski (GIP) three-term commutator theorem $$\|\mathcal{C}_{\chi,\varrho}(f, g, h)\|_{\mathcal{C}^{\alpha+\beta+\gamma}} \le C \|f\|_{\mathcal{C}^\alpha} \|g\|_{\mathcal{C}^\beta} \|h\|_{\mathcal{C}^\gamma}$$ for $0 < \alpha < 1$, $\beta + \gamma < 0$, $\alpha + \beta + \gamma > 0$, its trilinearity under subtraction, and its smooth-noise consistency identity $\mathcal{C}(f, g, h) = (f \prec g) \circ h - f \cdot (g \circ h)$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_paraproduct_block_comm_const`, `torusBlockMulDist_val_eq_zero_of_norm_gt`, `exists_gip_commutator_const`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Periodic Duhamel Heat Integral and Parabolic Schauder Theory

`PaperLib.Probability.SingularSPDE.PamDuhamel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamDuhamel.lean) · 26 public theorems · 0 definitions · 1,028 lines

Under standard Lean axioms, completeness of periodic Besov–Hölder spaces $\mathcal{C}^\beta(\mathbb{T}^2)$, modewise and blockwise calculus for `torusDuhamelIntegral`, sharp weighted parabolic Schauder estimates, zero-loss time-Hölder bounds, and Besov continuity on $(0, T]$ and $[0, T]$ (including the sharp little-Besov $t \to 0^+$ limit for paraproduct Duhamel integrals).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_temperate_bound_of_memTorusBesovHolder`, `torusBesovNorm_interp`, `isContOnTorusBesov_uniform_Icc`, `exists_limit_of_cauchy_besov`, `exists_limit_of_uniform_cauchy_besov`, `continuousOn_val_of_isContOnTorusBesov`, `integrableOn_rpow_Ioc`, `hasTorusDuhamelIntegral_of_cont_weighted`, `torusDuhamelIntegral_val`, `torusLPBlock_torusDuhamelIntegral_eq_integral`, `integrableOn_torusLPBlock_heat`, `hasTorusDuhamelIntegral_add`, `torusDuhamelIntegral_add`, `hasTorusDuhamelIntegral_smul`, `torusDuhamelIntegral_smul`, `hasTorusDuhamelIntegral_sub`, `torusDuhamelIntegral_sub`, `hasTorusDuhamelIntegral_congr`, `torusDuhamelIntegral_congr`, `torusDuhamelIntegral_add_time`, `hasTorusDuhamelIntegral_shift`, `torusDuhamelIntegral_const_laplacian`, `exists_rpow_mul_exp_neg_const_pub`, `integral_exp_neg_sub_le`, `integral_sub_rpow_mul_rpow_le`, `exists_integral_sub_rpow_mul_exp_neg_const`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*


### Paracontrolled Distributions, Enhanced Noise, and 2D PAM Equations

`PaperLib.Probability.SingularSPDE.PamEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamEquation.lean) · 24 public theorems · 11 definitions · 295 lines

Core (under standard Lean axioms) definitions and basic lemmas for paracontrolled distributions, the renormalized paracontrolled product, enhanced 2D PAM noise, the modewise periodic Duhamel heat integral, and mild/classical 2D PAM solutions on $\mathbb{T}^d = (\mathbb{R}/\mathbb{Z})^d$.

**Public declarations** (extracted from source; the module docstring lists none)

`torusBesovNorm_sub_le`, `torusBesovNorm_smul_le`, `rpow_mul_norm_torusLPBlock_le_torusBesovNorm`, `isContOnTorusBesov_zero`, `isContOnTorusBesov_const`, `torusParacontrolledRem`, `torusParacontrolledRem_apply`, `IsParacontrolled`, `isParacontrolled_iff`, `IsParacontrolled.zero`, `IsParacontrolled.mono_beta`, `not_isParacontrolled_dirac_zero`, `pamRenormalizedProduct`, `pamRenormalizedProduct_apply`, `pamRenormalizedProduct_zero`, `pamRenormalizedProduct_zero_noise`, `pamRenormResonant`, `pamRenormResonant_apply`, `IsPamEnhancedNoise`, `isPamEnhancedNoise_iff`, `IsPamEnhancedNoise.zero`, `not_isPamEnhancedNoise_dirac_zero`, `HasPamEnhancedNoise`, `hasPamEnhancedNoise_iff`, `pamEnhancedDist`, `pamEnhancedDist_apply`, `torusDuhamelIntegral`, `HasTorusDuhamelIntegral`, `torusDuhamelIntegral_zero_dist`, `torusDuhamelIntegral_zero_time`, `hasTorusDuhamelIntegral_zero`, `IsPamMildSolution`, `IsPamMildSolution.initial_eq`, `IsPamMildSolution.isParacontrolled`, `IsPamClassicalSolution`

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*


### Paracontrolled Picard Operators and Contraction Estimate for 2D PAM

`PaperLib.Probability.SingularSPDE.PamFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamFixedPoint.lean) · 20 public theorems · 6 definitions · 1,289 lines

Solution-pair regularity and boundedness predicates, Duhamel-integral continuity helpers, paracontrolled Picard operators, free heat-semigroup bounds, and the universal contraction estimate for the linear Picard operator of the 2D Parabolic Anderson Model on $\mathbb{T}^2$.

**Main definitions**

- `ProbabilityTheory.IsPamBoundedPair`: quantitative $\mathcal{C}^\alpha$, time-Hölder, and weighted $\mathcal{C}^{2\alpha}$ remainder bounds for a paracontrolled pair $(u, u^\sharp)$.
- `ProbabilityTheory.IsPamRegPair`: continuity regularity predicate on $(0, T_0]$ for paracontrolled pairs.
- `ProbabilityTheory.pamPicardLin`, `ProbabilityTheory.pamPicardLinSharp`: linear Duhamel and remainder parts of the PAM Picard map.
- `ProbabilityTheory.pamPicardMap`, `ProbabilityTheory.pamPicardSharp`: full paracontrolled PAM Picard map on the solution and remainder components.

**Main results**

- `ProbabilityTheory.pamPieces_cont_and_hasDuhamel`: continuity, Duhamel integrability, and splitting for the components of the renormalized product.
- `ProbabilityTheory.exists_heat_boundedPair_const`: quantitative `IsPamBoundedPair` and `IsPamRegPair` bounds for the free heat evolution $(e^{t\Delta} u_0, e^{t\Delta} u_0)$.
- `ProbabilityTheory.exists_pamPicardLin_contraction_const`: universal contraction bound for the linear Picard operator $(\mathcal{L}, \mathcal{L}^\sharp)$ on short time intervals.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Mourrat & Weber 2017](https://doi.org/10.1214/16-aop1116), *Global well-posedness of the dynamic Phi^4 model in the plane*


### Global-in-Time 2D PAM Paracontrolled Well-Posedness and Stability

`PaperLib.Probability.SingularSPDE.PamGlobal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamGlobal.lean) · 5 public theorems · 0 definitions · 1,159 lines

Time-interval restriction, shifting, and gluing of 2D PAM paracontrolled mild solutions, together with global existence, uniqueness, and quantitative Lipschitz stability on arbitrary time horizons $[0, T]$ via finite-step iteration of the local contraction theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`restrict_pamMildSolution`, `shift_pamMildSolution`, `hasTorusDuhamelIntegral_glue`, `glue_pamMildSolution`, `pam_global_wellPosedness_parts12`

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Mourrat & Weber 2017](https://doi.org/10.1214/16-aop1116), *Global well-posedness of the dynamic Phi^4 model in the plane*


### Periodic Heat Semigroup Decay, Parabolic Smoothing, and Little-Besov Continuity

`PaperLib.Probability.SingularSPDE.PamHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamHeatKernel.lean) · 10 public theorems · 0 definitions · 1,061 lines

Under standard Lean axioms, periodic heat semigroup estimates on $\mathbb{T}^2 = (\mathbb{R}/\mathbb{Z})^2$:

- Exponential block decay `‖Δ_j (e^{tΔ} u)‖_∞ ≤ C * exp(-(π²/2) * 2^(2j) * t) * ‖Δ_j u‖_∞`.
- Block difference bound `‖Δ_j (e^{tΔ} u - u)‖_∞ ≤ C * min 1 (2^(2j) * t) * ‖Δ_j u‖_∞`.
- Self-boundedness on $\mathcal{C}^\beta$, parabolic smoothing $\mathcal{C}^\beta \to \mathcal{C}^{\beta + \gamma}$, and time-increment regularity $\mathcal{C}^\beta \to \mathcal{C}^{\beta - 2\theta}$.
- Time-Hölder $L^\infty$ estimate `[e^{·Δ} u]_{C^(α/2); L^∞} ≤ C(α) * ‖u‖_{C^α}`.
- Strong continuity on $(0, T]$ in $\mathcal{C}^{\beta + \gamma}$ and on $[0, T]$ in $\mathcal{C}^\beta$ for little Besov–Hölder data $u \in c^\beta(\mathbb{T}^2)$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_heat_block_decay_const`, `exists_heat_sub_id_block_const`, `exists_heat_self_bound_const`, `exists_heat_smoothing_const`, `exists_heat_sub_id_besov_const`, `exists_heat_time_holder_rep_const`, `tendsto_torusHeatSemigroup_sub_zero_of_little`, `isContOnTorusBesov_heat_Ioc`, `isContOnTorusBesov_heat_Icc_of_little`, `isContOnTorusBesov_heat_Icc_of_lt`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Walsh 1986](https://doi.org/10.1007/bfb0074920), *An introduction to stochastic partial differential equations*


### Periodic Multiplier Kernels and Littlewood–Paley Bounds on $\mathbb{T}^2$

`PaperLib.Probability.SingularSPDE.PamKernelBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamKernelBounds.lean) · 48 public theorems · 5 definitions · 1,145 lines

Harmonic analysis primitives on the 2-torus $\mathbb{T}^2 = (\mathbb{R}/\mathbb{Z})^2$ for the 2D parabolic Anderson model:

- Exact Euclidean convolution representation of periodic Fourier multipliers on trigonometric polynomials via Schwartz inverse Fourier transforms (without needing periodization).
- Dilation-invariant $L^1$ and weighted $\|z\|^\alpha$ kernel moment bounds and commutator bounds.
- Exact Littlewood–Paley partial-sum identity $\sum_{i=-1}^{j-1} \phi_i(\xi) = \chi(2^{-j}\xi)$, smooth radial cutoffs, uniform $L^\infty$ bounds for $\Delta_j$ and $S_N$, and spectral disjointness.
- Pointwise convergence of partial sums to `torusContinuousRep` for $u \in C^\alpha$ ($\alpha > 0$) and smoothness (rapid Fourier decay) of mollified distributions.

**Public declarations** (extracted from source; the module docstring lists none)

`torusProj`, `torusProj_apply`, `torusProj_zero`, `torusProj_add`, `torusProj_sub`, `continuous_torusProj`, `surjective_torusProj`, `mFourier_torusProj`, `mFourier_torusProj_sub`, `norm_mFourier_two`, `mFourier_add_mode`, `integral_fourierInv_mul_mFourier`, `integral_fourierInv_mul_trigPoly`, `norm_trigPoly_multiplier_le`, `compSuppToSchwartz`, `compSuppToSchwartz_apply`, `norm_trigPoly_multiplier_comp_smul_le`, `integrable_norm_rpow_mul_fourierInv`, `integral_norm_rpow_mul_fourierInv_comp_smul`, `norm_trigPoly_commutator_comp_smul_le`, `sum_lpSymbol_Icc_eq_chi_dilate`, `sum_lpSymbol_range_eq_chi_dilate`, `pamBallCutoff`, `contDiff_pamBallCutoff`, `pamBallCutoff_eq_one`, `pamBallCutoff_eq_zero`, `pamAnnulusCutoff`, `contDiff_pamAnnulusCutoff`, `pamAnnulusCutoff_eq_one`, `pamAnnulusCutoff_eq_zero_of_norm_le`, `pamAnnulusCutoff_eq_zero_of_le_norm`, `tsupport_pamAnnulusCutoff_subset`, `hasCompactSupport_pamAnnulusCutoff`, `hasCompactSupport_ofReal_lpChi`, `hasCompactSupport_ofReal_lpRho`, `lpKernelConst`, `lpKernelConst_pos`, `norm_torusLPBlock_le_of_finite_freq`, `torusLPPartialSum_apply`, `pamContRep_apply` …

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*


### Local Paracontrolled Mild Solutions for 2D PAM

`PaperLib.Probability.SingularSPDE.PamLocalSol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamLocalSol.lean) · 4 public theorems · 0 definitions · 1,471 lines

Regularity bootstrap for $u^\sharp$, equivalence of fixed points and mild solutions, automatic $\mathcal{C}^{\alpha/2}_t L^\infty$ bounds, and local Picard existence, linear growth, and uniqueness for the 2D Parabolic Anderson Model on $\mathbb{T}^2$.

**Public declarations** (extracted from source; the module docstring lists none)

`isContOnTorusBesov_uSharp_bootstrap`, `isPamMildSolution_of_fixedPoint`, `isPamBoundedPair_of_isPamMildSolution`, `exists_local_pam_wellPosed`

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Mourrat & Weber 2017](https://doi.org/10.1214/16-aop1116), *Global well-posedness of the dynamic Phi^4 model in the plane*


### Paracontrolled Duhamel–Paraproduct Commutator Bounds and Continuity

`PaperLib.Probability.SingularSPDE.PamParacontrol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamParacontrol.lean) · 6 public theorems · 0 definitions · 966 lines

Exact algebraic identities, zero-loss $\mathcal{C}^{2\alpha}$ commutator bounds, and $\mathcal{C}^{2\alpha}$ time-continuity on $(0, T]$ for the paracontrolled commutator $I(u \prec \xi)(t) - u(t) \prec (1 - \Delta)^{-1}\xi$.

**Public declarations** (extracted from source; the module docstring lists none)

`hasTorusDuhamelIntegral_const`, `torusDuhamelIntegral_const_paraproduct_eq`, `torusDuhamelIntegral_paraproduct_comm_eq`, `exists_duhamel_time_diff_paraproduct_const`, `exists_duhamel_paraproduct_comm_const`, `isContOnTorusBesov_duhamel_paraproduct_comm_Ioc`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Pointwise Bony–Young Products and Finite-Frequency Distributions on $\mathbb{T}^2$

`PaperLib.Probability.SingularSPDE.PamPointwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamPointwise.lean) · 19 public theorems · 2 definitions · 880 lines

This module proves, under standard Lean axioms, the pointwise identification of the Bony–Young product for positive-regularity distributions on $\mathbb{T}^2$, linearity of `torusContinuousRep`, finite-frequency distribution helpers (`torusLPBlockDist`, `torusLPPartialSumDist`), and uniform Besov bounds on high-frequency Littlewood–Paley tails `u - S_N u`.

**Public declarations** (extracted from source; the module docstring lists none)

`torusFreqVec_add_two`, `mFourierCoeff_mFourier_two`, `mFourierCoeff_trigPoly`, `summable_torusLPBlock_of_pos`, `torusContinuousRep_add`, `torusContinuousRep_sub`, `torusProduct_eq_ofFun_rep`, `isSmoothTorusDist_of_finite_freq`, `torusContinuousRep_of_finite_freq`, `torusProduct_val_of_finite_freq`, `torusContinuousRep_torusProduct_of_finite_freq`, `torusContRep_torusBlockMulDist`, `torusLPBlockDist`, `torusLPBlockDist_val`, `isSmoothTorusDist_torusLPBlockDist`, `torusLPPartialSumDist`, `torusLPPartialSumDist_val`, `isSmoothTorusDist_torusLPPartialSumDist`, `torusContinuousRep_torusLPPartialSumDist`, `torusLPBlock_sub_torusLPPartialSumDist_eq_zero`, `memTorusBesovHolder_sub_torusLPPartialSumDist`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*


### Commutator Algebra, Laplacian–Paraproduct Commutator, and PAM Renormalized Product

`PaperLib.Probability.SingularSPDE.PamProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamProduct.lean) · 15 public theorems · 1 definitions · 936 lines

Under standard Lean axioms, algebraic and Besov–Hölder properties building on `PamCommutator`:

1. Trilinearity (`torusCommutator_sub_{left,mid,right}`) and the smooth identity $\mathcal{C}(f, g, h) = (f \prec g) \circ h - f \cdot (g \circ h)$ for smooth $h$.
2. Little-Besov closure under `pamPartialDeriv`, `torusLaplacian`, and `(1 - Δ)`, together with the exact Fourier-mode Laplacian–paraproduct commutator $\Delta(u \prec X) - u \prec \Delta X = (\Delta u) \prec X + 2 \sum_{m=0}^1 (\partial_m u) \prec (\partial_m X) \in \mathcal{C}^{2\alpha - 2}(\mathbb{T}^2)$.
3. Decomposition `pamRem₁` of `pamRenormalizedProduct`, uniform and difference $\mathcal{C}^{2\alpha - 2}$ bounds, and the (under standard Lean axioms) smooth-noise consistency identity $u \diamond \widehat{\xi} = u \cdot (\xi - c)$.

**Public declarations** (extracted from source; the module docstring lists none)

`torusCommutator_sub_left`, `torusCommutator_sub_mid`, `torusCommutator_sub_right`, `pamComm_eq_smooth`, `memLittleTorusBesovHolder_torusPartialDeriv`, `memLittleTorusBesovHolder_torusLaplacian`, `memLittleTorusBesovHolder_of_besselInv`, `torusLaplacian_torusParaproduct_sub`, `exists_laplacian_paraproduct_comm_const`, `pamRem₁`, `pamRem₁_apply`, `pamRenormalizedProduct_eq_split`, `pamRem₁_sub_u`, `exists_pamRem₁_const`, `exists_pamRem₁_diff_const`, `pamRenormalizedProduct_eq_smooth_pam`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Parabolic Schauder Estimates and Continuity for `torusDuhamelIntegral`

`PaperLib.Probability.SingularSPDE.PamSchauder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamSchauder.lean) · 7 public theorems · 0 definitions · 1,123 lines

Under standard Lean axioms, full-gain and weighted parabolic Schauder estimates, zero-loss $L^\infty$ time-Hölder bounds, Besov continuity on $(0, T]$ and $[0, T]$, and the sharp little-Besov $t \to 0^+$ limit for paraproduct Duhamel integrals.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_duhamel_schauder_gain2_const`, `exists_duhamel_schauder_weighted_const`, `exists_duhamel_time_holder_rep_const`, `isContOnTorusBesov_duhamel_Ioc_weighted`, `isContOnTorusBesov_duhamel_Ioc_gain2`, `isContOnTorusBesov_Icc_of_Ioc_and_tendsto_zero`, `tendsto_duhamel_paraproduct_zero_of_little`

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*


### Local Lipschitz Stability in Enhanced Noise for 2D PAM

`PaperLib.Probability.SingularSPDE.PamStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamStability.lean) · 3 public theorems · 0 definitions · 821 lines

Under standard Lean axioms, quantitative Lipschitz dependence of local 2D PAM paracontrolled mild solutions on the initial datum $u_0 \in \mathcal{C}^\alpha(\mathbb{T}^2)$ and enhanced noise pair $(\xi, \Xi) \in \mathcal{C}^{\alpha - 2}(\mathbb{T}^2) \times \mathcal{C}^{2\alpha - 2}(\mathbb{T}^2)$.

**Public declarations** (extracted from source; the module docstring lists none)

`isPamBoundedPair_congr`, `norm_uSharp_le_of_weighted`, `exists_local_pam_lipschitz_const`

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Mourrat & Weber 2017](https://doi.org/10.1214/16-aop1116), *Global well-posedness of the dynamic Phi^4 model in the plane*


### Classical–Mild Equivalence for Smooth Noise and Complete Proof of 2D PAM Well-Posedness

`PaperLib.Probability.SingularSPDE.PamWellPosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PamWellPosed.lean) · 4 public theorems · 0 definitions · 556 lines

Establishes the smooth-noise classical–mild equivalence and renormalization convergence (Part 3), and assembles the complete proof under standard Lean axioms of `ProbabilityTheory.pam_paracontrolled_wellPosedness` (Gubinelli–Imkeller–Perkowski 2015, *Forum Math. Pi* 3, e6, Theorem 5.4).

**Main declarations**

- `isPamEnhancedNoise_smooth`: every smooth noise $\xi$ with Wick shift $c$ yields an enhanced noise $(\xi, (1 - \Delta)^{-1}\xi \circ \xi - c)$ satisfying `IsPamEnhancedNoise`.
- `isPamClassicalSolution_of_mild_smooth`: any paracontrolled mild solution for smooth noise satisfies the classical modewise ODE (`IsPamClassicalSolution`).
- `isPamMildSolution_of_classical_smooth`: any classical solution for smooth noise yields a paracontrolled mild solution with remainder $v^\sharp = v - v \prec (1 - \Delta)^{-1}\xi$.
- `pam_paracontrolled_wellPosedness_proof`: complete proof of all three parts of `pam_paracontrolled_wellPosedness`.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Da Prato & Zabczyk 2014](https://doi.org/10.1017/cbo9781107295513), *Stochastic Equations in Infinite Dimensions*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Mourrat & Weber 2017](https://doi.org/10.1214/16-aop1116), *Global well-posedness of the dynamic Phi^4 model in the plane*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*


### Gubinelli–Imkeller–Perkowski Paracontrolled Calculus and the 2D Parabolic Anderson Model

`PaperLib.Probability.SingularSPDE.ParacontrolledCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/ParacontrolledCalculus.lean) · 18 public theorems · 0 definitions · 1,076 lines

Formalizes the Gubinelli–Imkeller–Perkowski (2015, *Forum Math. Pi* 3, e6) paracontrolled calculus on $\mathbb{T}^d = (\mathbb{R}/\mathbb{Z})^d$ and global well-posedness and mollifier-independent Wick renormalization of the 2D parabolic Anderson model (PAM) $\partial_t u = \Delta u + u \diamond \widehat{\xi}$ on $[0, T] \times \mathbb{T}^2$, built on `PaperLib.Probability.SingularSPDE.TorusBesov`.

**Main declarations**

- Under standard Lean axioms, definitions: `torusParacontrolledRem`, `IsParacontrolled`, `pamRenormalizedProduct`, `pamRenormResonant`, `IsPamEnhancedNoise`, `HasPamEnhancedNoise`, `pamEnhancedDist`, `torusDuhamelIntegral`, `HasTorusDuhamelIntegral`, `IsPamMildSolution`, `IsPamClassicalSolution`.
- Base cases (under standard Lean axioms) & sharpness/erratum witnesses: `gip_commutator_base_zero`, `gip_commutator_base_ofRealConst`, `torusLacunaryMode`, `torusLacunaryDist`, `memTorusBesovHolder_torusLacunaryDist`, `not_memLittleTorusBesovHolder_torusLacunaryDist`, `not_hasTorusResonantProduct_torusLacunaryDist_of_nonpos`, `isPamMildSolution_zero`, `isPamClassicalSolution_zero`, `isPamMildSolution_ofRealConst_zeroNoise`, `isPamMildSolution_singleMode_zeroNoise`, `isPamClassicalSolution_singleMode_zeroNoise`, `not_isContOnTorusBesov_heatSemigroup_torusLacunaryDist`, `not_exists_contOn_Icc_pamMildSolution_torusLacunaryDist`.
- Proved megatheorems & `@[megatheorem_corollary]` consequences: `gip_paracontrolled_commutator`, `pam_paracontrolled_wellPosedness`, `young_bony_besov_product`, `young_bony_besov_product_smooth`, `paracontrolled_product_closure`, `pamRenormalizedProduct_eq_smooth`, `pam_mollifier_invariance`, `pam_continuous_dependence_on_enhanced_noise`.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Mourrat & Weber 2017](https://doi.org/10.1214/16-aop1116), *Global well-posedness of the dynamic Phi^4 model in the plane*


### Bony Paraproducts, Resonant Thresholds, and Paracontrolled Commutators

`PaperLib.Probability.SingularSPDE.Paraproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/Paraproduct.lean) · 79 public theorems · 12 definitions · 1,014 lines

This module formalizes the dyadic shell calculus of Bony paraproducts, near-diagonal resonant pairings, Young's sharp $\alpha + \beta > 0$ convergence threshold versus $\alpha + \beta \le 0$ divergence, and the Gubinelli–Imkeller–Perkowski paracontrolled commutator reduction on real Banach spaces and Banach algebras, bridged to Littlewood–Paley blocks in `TauCeti.BesovSpace`.

**Main declarations**

- `ProbabilityTheory.HasDyadicRegularityWith`, `ProbabilityTheory.MemDyadicBesov`, `ProbabilityTheory.dyadicBesovSeminorm`, `ProbabilityTheory.dyadicBesovSubmodule`, `ProbabilityTheory.hasDyadicRegularityWith_besovSpace_block`: dyadic Besov–Hölder–Zygmund shell bounds, seminorms, submodules, and the `TauCeti.BesovSpace.block` bridge.
- `ProbabilityTheory.dyadicLowSum`, `ProbabilityTheory.dyadicParaproduct`, `ProbabilityTheory.resonantWindow`, `ProbabilityTheory.dyadicResonantShell`, `ProbabilityTheory.dyadicResonantPairing`: low-frequency sums, Bony paraproducts, and near-diagonal $|j - k| \le 1$ resonant shells and pairings.
- `ProbabilityTheory.bony_sum_range_eq`, `ProbabilityTheory.hasDyadicRegularityWith_dyadicParaproduct_of_pos`, `ProbabilityTheory.hasDyadicRegularityWith_dyadicParaproduct_of_neg`, `ProbabilityTheory.norm_dyadicParaproduct_of_zero_le`, `ProbabilityTheory.memDyadicBesov_dyadicParaproduct_of_zero`: finite-cutoff Bony decomposition and paraproduct regularity across $\alpha > 0$, $\alpha < 0$, and $\alpha = 0$.
- `ProbabilityTheory.norm_dyadicResonantShell_le`, `ProbabilityTheory.summable_dyadicResonantShell`, `ProbabilityTheory.norm_dyadicResonantPairing_le`, `ProbabilityTheory.norm_tsum_from_dyadicResonantShell_le`, `ProbabilityTheory.exists_not_summable_dyadicResonantShell_of_nonpos`: sharp $\alpha + \beta > 0$ resonant convergence, integrated and tail bounds, and $\alpha + \beta \le 0$ divergence.
- `ProbabilityTheory.dyadicSum`, `ProbabilityTheory.paraproductCommutatorShell`, `ProbabilityTheory.paraproductCommutator`, `ProbabilityTheory.paraproductCommutatorShell_eq`, `ProbabilityTheory.norm_paraproductCommutatorShell_le`, `ProbabilityTheory.summable_paraproductCommutatorShell`, `ProbabilityTheory.sum_resonantShell_paracontrolled_sub_eq`, `ProbabilityTheory.tendsto_sum_resonantShell_paracontrolled_sub`: Gubinelli–Imkeller–Perkowski dyadic commutator gain and paracontrolled resonant renormalization on Banach algebras.

**Sources**: [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Gubinelli, Imkeller & Perkowski 2015](https://doi.org/10.1017/fmp.2015.2), *Paracontrolled distributions and singular PDEs*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Anisotropic Polynomial Models, Classical Recovery, and Negative-Regularity Reconstruction

`PaperLib.Probability.SingularSPDE.PolynomialReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PolynomialReconstruction.lean) · 56 public theorems · 9 definitions · 1,160 lines

Building on `PaperLib.Probability.SingularSPDE.DistributionalReconstruction`, this module develops four components:

1. **Canonical $d$-dimensional anisotropic polynomial model**: homogeneities $|k|_{\mathfrak{s}} = \sum_{i=1}^d k_i \mathfrak{s}_i$, realization $(\Pi_x^{\mathrm{poly}} X^k)(\varphi) = \int (y - x)^k \varphi(y)\,dy$, binomial recentering $\Gamma_{x, y}^{\mathrm{poly}}$, and `isDistributionalModel_polyModel` with positive and negative examples.
2. **Classical continuous-function recovery**: for $\gamma > 0$ and any $\gamma$-truncated $F \in \mathcal{D}^\gamma(\Gamma^{\mathrm{poly}})$, $x \mapsto F(x)_0$ is continuous and $\mathcal{R} F = \mathrm{Distribution.ofFun}\, \top\, (x \mapsto F(x)_0)$, with constant-jet and zero-jet specializations.
3. **Unrestricted non-temperedness counterexample**: $f(x) = \exp(x_0^2)$ ($d > 0$) yields a valid $\gamma = 1$ polynomial modelled distribution reconstructed in $\mathcal{D}'(\mathbb{R}^d, \mathbb{R})$ that admits no continuous linear extension to $\mathcal{S}(\mathbb{R}^d, \mathbb{R})$.
4. **Hairer's negative-regularity ($\gamma < 0$) reconstruction theorem**: `hairer_distributional_reconstruction_neg`, explicit base cases (zero section, minimal-degree constant sectors, negative-homogeneity Dirac-delta model), sharpness counterexamples (non-uniqueness for $\gamma < 0$ and homogeneity-exponent sharpness for $\delta_{x_0}$), difference regularity, and reconstruction corollaries.

**Main declarations**

- `ProbabilityTheory.polyModelDeg`, `ProbabilityTheory.polyModelMonomial`, `ProbabilityTheory.polyModelEval`, `ProbabilityTheory.polyModelPi`, `ProbabilityTheory.polyModelGamma`, `ProbabilityTheory.polyModelGamma_comp`, `ProbabilityTheory.polyModelPi_polyModelGamma`, `ProbabilityTheory.isDistributionalModel_polyModel`, `ProbabilityTheory.not_isDistributionalModel_polyModel_zero_scaling`.
- `ProbabilityTheory.continuous_polyDegreeZero`, `ProbabilityTheory.hasReconstructionBound_ofFun_polyDegreeZero`, `ProbabilityTheory.distributionalReconstruct_polyModel_eq_ofFun`, `ProbabilityTheory.distributionalReconstruct_polyModel_apply`, `ProbabilityTheory.distributionalReconstruct_polyModel_constJet`, `ProbabilityTheory.distributionalReconstruct_polyModel_zeroJet`.
- `ProbabilityTheory.expSqFun`, `ProbabilityTheory.expSqPolyJet`, `ProbabilityTheory.isDistModelledDistribution_expSqPolyJet`, `ProbabilityTheory.isTruncatedAtOn_expSqPolyJet`, `ProbabilityTheory.hasReconstructionBound_expSqPolyJet`, `ProbabilityTheory.not_exists_polyGrowth_expSqFun`, `ProbabilityTheory.not_exists_schwartz_extension_expSqFun`.
- `ProbabilityTheory.diracModelPi`, `ProbabilityTheory.isDistributionalModel_dirac`, `ProbabilityTheory.hasReconstructionBound_ofFun_const_zero_of_neg_pure`, `ProbabilityTheory.hasReconstructionBound_minDeg_const_pure`, `ProbabilityTheory.hasReconstructionBound_dirac_const_neg_pure`, `ProbabilityTheory.not_existsUnique_reconstruction_of_neg_pure`, `ProbabilityTheory.not_isDistributionalModel_dirac_of_gt_neg_scalingDim_pure`, `ProbabilityTheory.HasReconstructionBound.sub_hasLocalHolderRegularity`, `ProbabilityTheory.hairer_distributional_reconstruction_neg`, `ProbabilityTheory.distributionalReconstructNeg`, `ProbabilityTheory.hasReconstructionBound_distributionalReconstructNeg`, `ProbabilityTheory.hasLocalHolderRegularity_distributionalReconstructNeg`, `ProbabilityTheory.hasLocalHolderRegularity_sub_distributionalReconstructNeg`, `ProbabilityTheory.hasLocalHolderRegularity_distributionalReconstructNeg_add_sub`, `ProbabilityTheory.hasLocalHolderRegularity_distributionalReconstructNeg_smul_sub`.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Proof of Hairer's Distributional Reconstruction Theorem ($\gamma > 0$) (under standard Lean

`PaperLib.Probability.SingularSPDE.PosReconstructionProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/PosReconstructionProof.lean) · 1 public theorems · 0 definitions · 1,225 lines

axioms)

**Main declarations**

- `ProbabilityTheory.hairer_distributional_reconstruction_aux`: complete existence and uniqueness proof of Hairer's distributional reconstruction theorem for $\gamma > 0$.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Bahouri, Chemin & Danchin 2011](https://doi.org/10.1007/978-3-642-16830-7), *Fourier Analysis and Nonlinear Partial Differential Equations*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Hairer's Regularity Structures, Analytical Models, and Metric Reconstruction

`PaperLib.Probability.SingularSPDE.RegularityStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RegularityStructure.lean) · 88 public theorems · 14 definitions · 1,207 lines

This module formalizes finite graded regularity structures on dependent Banach product spaces $\prod_{a \in I} T_a$, strictly lower-triangular structure operators and their explicit finite Neumann group inverses, algebraic and analytical models over pseudometric spaces, $\gamma$-modelled distributions, the canonical one-dimensional polynomial Taylor regularity structure, and Hairer's increment-based metric reconstruction theorem on compact intervals together with its sharpness below exponent $1$.

**Main declarations**

- `ProbabilityTheory.gradedProj`, `ProbabilityTheory.gradedSingle`, `ProbabilityTheory.IsStrictlyLowerTriangular`, `ProbabilityTheory.isStrictlyLowerTriangular_iff_gradedSingle`: homogeneous coordinate projections, inclusions, and strict lower-triangularity on $\prod_{a \in I} T_a$.
- `ProbabilityTheory.IsAlgebraicModelOn`, `ProbabilityTheory.IsAnalyticalModelOn`, `ProbabilityTheory.HasModelledBoundOn`, `ProbabilityTheory.IsModelledDistributionOn`, `ProbabilityTheory.IsTruncatedAtOn`: algebraic models, analytical scaling models, and $\gamma$-modelled distributions over subsets of pseudometric spaces.
- `ProbabilityTheory.isStrictlyLowerTriangular_id`, `ProbabilityTheory.IsStrictlyLowerTriangular.comp`, `ProbabilityTheory.IsStrictlyLowerTriangular.sub_id_pow_card_eq_zero`, `ProbabilityTheory.triangularInv`, `ProbabilityTheory.IsStrictlyLowerTriangular.comp_triangularInv`, `ProbabilityTheory.IsStrictlyLowerTriangular.triangularInv_comp`, `ProbabilityTheory.IsStrictlyLowerTriangular.triangularInv`, `ProbabilityTheory.IsAlgebraicModelOn.transport_inv_eq`: unipotent group closure, nilpotency of $\Gamma - \mathrm{id}$, and explicit finite Neumann inversion.
- `ProbabilityTheory.polyIntDeg`, `ProbabilityTheory.polyTaylorTransport`, `ProbabilityTheory.polyTaylorIncrement`, `ProbabilityTheory.polyTaylorTransport_comp`, `ProbabilityTheory.polyTaylorIncrement_sub_eq`, `ProbabilityTheory.isAnalyticalModelOn_polyTaylor`: the one-dimensional polynomial Taylor model.
- `ProbabilityTheory.modelLocalGerm`, `ProbabilityTheory.reconstructMap`, `ProbabilityTheory.sewingCoboundary_modelLocalGerm`, `ProbabilityTheory.hasSewingBoundOn_modelLocalGerm`, `ProbabilityTheory.isAdditiveOn_reconstructMap`, `ProbabilityTheory.norm_reconstructMap_sub_le`, `ProbabilityTheory.eq_reconstructMap_of_isAdditiveOn_of_sub_bound`, `ProbabilityTheory.existsUnique_reconstruct_on_Icc`, `ProbabilityTheory.reconstructMap_add`, `ProbabilityTheory.reconstructMap_smul`, `ProbabilityTheory.exists_ne_additive_reconstruction_of_le_one`: Hairer's metric reconstruction theorem for $\gamma > 1$ and sharp non-uniqueness for $0 < \gamma \le 1$.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Hairer 2014](https://doi.org/10.1007/s00222-014-0505-4), *A theory of regularity structures*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Smooth Signature Controls and Single-Path Bootstrap for Classical RDE Solutions

`PaperLib.Probability.SingularSPDE.RoughBootstrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughBootstrap.lean) · 22 public theorems · 2 definitions · 1,042 lines

This file establishes exact $p$-variation distance formulas for smooth geometric $p$-rough paths, additive smooth-signature controls, the single-path local bootstrap via multiplicative coarsening, and the global a priori $p$-variation bound for classical $C^1$ RDE solutions.

**Main results**

- `ProbabilityTheory.dist_smoothGeometricPRoughPath_eq`: exact $p$-variation formula for the metric distance between two smooth geometric $p$-rough paths.
- `ProbabilityTheory.smoothSignatureLevel_augPath_liftY`: projecting the augmented signature onto the state coordinates recovers the signature of the RDE solution $y$.
- `ProbabilityTheory.sigControl` and `ProbabilityTheory.sigDiffControl`: additive $p$-variation controls for smooth signatures and normalized differences.
- `ProbabilityTheory.sigControl_augPath_local_le`: single-path local bootstrap via multiplicative coarsening and the intermediate value theorem.
- `ProbabilityTheory.pVarOn_augPath_global_le`: global a priori $p$-variation bound on $[a, b]$ via greedy control partitioning and Chen patching.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Smooth Signature $p$-Variation Continuity and Multiplicative Coarsening

`PaperLib.Probability.SingularSPDE.RoughCoarsening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughCoarsening.lean) · 8 public theorems · 0 definitions · 958 lines

Under standard Lean axioms, continuity of smooth-signature $p$-variation controls and multiplicative coarsening bounds in $T^{(N)}(\mathbb{R}^d)$ for arbitrary truncation level $N \ge 1$:

- Smooth signature $p$-variation bounds and continuity (`continuousOn_pVarOn_smoothSignature`, `continuousOn_pVarOn_smoothSignature_sub`).
- Single-path (`multiplicative_coarsening_single`) and two-path difference (`multiplicative_coarsening_diff`) multiplicative coarsening bounds.

**Main declarations**

- `ProbabilityTheory.norm_smoothSignature_le_of_deriv_le`, `ProbabilityTheory.pVarOn_smoothSignature_le_of_deriv_le`, `ProbabilityTheory.ePVarOn_smoothSignature_ne_top`, `ProbabilityTheory.continuousOn_pVarOn_smoothSignature`, `ProbabilityTheory.continuousOn_pVarOn_smoothSignature_sub`.
- `ProbabilityTheory.pSeries_two_div_bound`, `ProbabilityTheory.multiplicative_coarsening_single`, `ProbabilityTheory.multiplicative_coarsening_diff`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Subinterval $p$-Variation, Controls, and Chen Multiplicative Patching

`PaperLib.Probability.SingularSPDE.RoughControlPatch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughControlPatch.lean) · 36 public theorems · 3 definitions · 1,114 lines

Under standard Lean axioms, analytic control and Chen patching machinery for rough paths:

- Subinterval $q$-variation `ePVarOn` / `pVarOn`, superadditivity `(pVarOn q X s u)^q + (pVarOn q X u t)^q ≤ (pVarOn q X s t)^q`, and comparison against abstract controls `IsControlOn`.
- Greedy control partitions (`exists_greedy_control_partition`) via the intermediate value theorem, plus the small-interior-pair lemma `exists_interior_small_control`.
- Chen multiplicative patching for both a single rough path (`pVarOn_chen_patch`) and the difference of two rough paths (`pVarOn_sub_chen_patch`).

**Main declarations**

- `ProbabilityTheory.ePVarOn`, `ProbabilityTheory.pVarOn`, `ProbabilityTheory.ePVarOn_eq_ePVar`, `ProbabilityTheory.ePVarOn_rpow_add_le`, `ProbabilityTheory.IsControlOn`, `ProbabilityTheory.isControlOn_pVarOn_rpow`.
- `ProbabilityTheory.exists_interior_small_control`, `ProbabilityTheory.exists_greedy_control_partition`.
- `ProbabilityTheory.pVarOn_chen_patch`, `ProbabilityTheory.pVarOn_sub_chen_patch`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Local Contraction and Global Lipschitz Estimate for Smooth RDE Solutions

`PaperLib.Probability.SingularSPDE.RoughLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughLipschitz.lean) · 2 public theorems · 0 definitions · 979 lines

This file proves the two-path local contraction estimate and global local Lipschitz continuity of the Itô–Lyons map on $C^1$ classical RDE solutions driven by $\mathrm{Lip}^\gamma$ vector fields ($1 \le p < \gamma$).

**Main results**

- `ProbabilityTheory.twoPath_local_contraction`: local linear contraction for the difference of two augmented classical $C^1$ RDE solutions on a small shared-control subinterval.
- `ProbabilityTheory.dist_smoothGeometricPRoughPath_rde_le`: uniform local Lipschitz estimate on closed $p$-variation balls in `GeometricPRoughPath`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Classical RDE Existence and Lyons's Universal Limit Theorem

`PaperLib.Probability.SingularSPDE.RoughPathComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughPathComplete.lean) · 2 public theorems · 0 definitions · 373 lines

Combines Picard–Lindelöf global existence for classical $C^1$ controlled ODEs $\mathrm{d}y = V(y)\,\mathrm{d}x$ with the uniform local Lipschitz estimate `dist_smoothGeometricPRoughPath_rde_le` and completeness of `GeometricPRoughPath` to prove Lyons's Universal Limit Theorem under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.exists_classical_rde_solution`: global $C^1$ existence of classical RDE solutions on $[a, b]$ for $V \in \mathrm{Lip}^\gamma(M)$ with $\gamma > p \ge 1$ and $C^1$ drivers.
- `ProbabilityTheory.lyons_universal_limit_theorem_proof`: complete proof in Lean with standard axioms of Lyons's Universal Limit Theorem.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Quantitative Taylor-Form Bounds and Uniform-Mesh Convergence

`PaperLib.Probability.SingularSPDE.RoughTaylorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughTaylorBound.lean) · 31 public theorems · 4 definitions · 1,342 lines

Under standard Lean axioms, quantitative estimates for the truncated Taylor-form approximation `taylorFormApprox` from `RoughTaylorForm`, providing the single-path and two-path defect bounds and uniform-mesh convergence needed to close Lyons's Universal Limit Theorem:

- `abs_partialDeriv_sub_le`, `abs_fin_prod_sub_le`, `rpow_div_mul_three`: calculus and combinatorial helpers.
- `termConst`, `abs_taylorFormTerm_le`, `abs_taylorFormTerm_diag_le`, `abs_taylorFormTerm_sub_le`, `abs_taylorFormTerm_diag_sub_le`: uniform bounds on individual Taylor-form terms and their two-path differences.
- `norm_taylorFormApprox_le`, `norm_taylorFormApprox_sub_le`, `norm_taylorFormApprox_defect_le`, `norm_taylorFormApprox_defect_sub_le`: single-path and two-path increment and almost-multiplicativity defect bounds controlled by $\omega$.
- `uniformNodes`, `tendsto_tensorRangeProd_taylorFormApprox`: uniform-mesh convergence of `tensorRangeProd (taylorFormApprox V x y N)` to `smoothSignature N (augPath x y)`.

**Public declarations** (extracted from source; the module docstring lists none)

`abs_polySigIntegral_le_of_eq`, `abs_polySigIntegral_sub_le_of_eq`, `abs_partialDeriv_sub_le`, `abs_fin_prod_sub_le`, `rpow_div_mul_three`, `rpow_div_mul_two`, `norm_sub_le_smoothSignature_augPath_one`, `norm_sub_sub_le_smoothSignature_augPath_one`, `card_boundedMultiIndices_le`, `card_exactMultiIndices_le`, `card_depFin_le`, `termConst`, `termConst_zero`, `one_le_termConst`, `termConst_nonneg`, `abs_taylorFormTerm_le`, `abs_taylorFormTerm_diag_le`, `abs_taylorFormTerm_sub_le`, `abs_taylorFormTerm_diag_sub_le`, `rpow_div_le_of_le_one`, `norm_taylorFormApprox_le`, `norm_taylorFormApprox_le_uniform`, `norm_taylorFormApprox_sub_le`, `prodHolderConst`, `prodHolderConst_nonneg`, `isSmoothHolder_prod_partialDeriv`, `defectSingleConst`, `defectSingleConst_nonneg`, `defectDiffConst`, `defectDiffConst_nonneg`, `comb_shift_le_termConst`, `abs_taylorFormTerm_le_rpow`, `abs_taylorFormTerm_sub_le_rpow`, `norm_taylorFormApprox_defect_le`

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Multivariate Derivative Symmetry and $\mathrm{Lip}(\gamma)$ Product Regularity

`PaperLib.Probability.SingularSPDE.RoughTaylorCalc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughTaylorCalc.lean) · 24 public theorems · 3 definitions · 1,044 lines

Under standard Lean axioms, multivariate calculus infrastructure supporting the truncated Taylor-form approximation in Lyons's Universal Limit Theorem:

- Reduction of `IsLipGamma γ M` for arbitrary $1 \le p < \gamma$ to $\gamma' = \min(\gamma, \lfloor p \rfloor + 1)$ with `lipGammaOrder γ' = ⌊p⌋₊`, and coordinate extraction for the augmented vector-field matrix `vfMat V` along `augPath x y`.
- Total permutation symmetry of `iteratedFDeriv ℝ k f x` for `ContDiff ℝ k f`, fixed-argument derivative shift `iteratedFDeriv_eval_const`, and binomial expansion `iteratedFDeriv_add_self_eq_sum`.
- `IsSmoothHolder r α C g` (bounded $C^r$ with $\alpha$-Hölder $D^r g$) and its closure under finite products `IsSmoothHolder.fin_prod`.

**Main declarations**

- `ProbabilityTheory.isLipGamma_reduce_floor`, `ProbabilityTheory.augPath`, `ProbabilityTheory.vfMat`, `ProbabilityTheory.isLipGamma_vfMat`, `ProbabilityTheory.deriv_augPath`.
- `ProbabilityTheory.iteratedFDeriv_comp_perm`, `ProbabilityTheory.iteratedFDeriv_eval_const`, `ProbabilityTheory.iteratedFDeriv_add_self_eq_sum`.
- `ProbabilityTheory.IsSmoothHolder`, `ProbabilityTheory.isSmoothHolder_of_isLipGamma`, `ProbabilityTheory.IsSmoothHolder.fin_prod`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Two-Path Chen Defect Bound and Uniform-Mesh Convergence for Taylor Approximants

`PaperLib.Probability.SingularSPDE.RoughTaylorDefect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughTaylorDefect.lean) · 12 public theorems · 1 definitions · 1,396 lines

Establishes the two-path almost-multiplicativity defect difference bound for `taylorFormApprox` (exponent $\gamma / p > 1$) and proves that iterated tensor products of `taylorFormApprox` along uniform meshes converge to the exact smooth signature `smoothSignature N (augPath x y)`.

**Main declarations**

- `ProbabilityTheory.norm_taylorFormApprox_defect_sub_le`: two-path Chen defect difference bound at order $(\Delta + \Lambda) \omega^{\gamma / p}$.
- `ProbabilityTheory.uniformNodes`: uniform mesh nodes $u + (i/m)(v - u)$ on $[u, v]$.
- `ProbabilityTheory.tensorRangeProd_smoothSignature_eq`: exact Chen telescoping of `smoothSignature` along any node sequence.
- `ProbabilityTheory.norm_tensorRangeProd_step_le`: uniform exponential-type bound on iterated tensor products with step increments $\le \eta$.
- `ProbabilityTheory.norm_smoothSignature_sub_taylorFormApprox_le_sq`: $O((t - s)^2)$ one-step consistency between `smoothSignature N (augPath x y)` and `taylorFormApprox`.
- `ProbabilityTheory.tendsto_tensorRangeProd_taylorFormApprox`: convergence of uniform-mesh tensor products of `taylorFormApprox` to `smoothSignature N (augPath x y)`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Truncated Taylor-Form Approximation and Algebraic Defect Identities

`PaperLib.Probability.SingularSPDE.RoughTaylorForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughTaylorForm.lean) · 39 public theorems · 10 definitions · 1,365 lines

Flags: 1 formalization caveat

Under standard Lean axioms, algebraic layer for the truncated Taylor-form approximation $A_{s, t} \in T^{(N)}(\mathbb{R}^{d + e})$ to the augmented smooth signature $S^{(N)}(x, y)_{s, t}$ in Lyons's Universal Limit Theorem:

- Basis partial derivatives `partialDeriv`, multilinear coordinate expansions `multilinear_apply_const_eq_sum` and `inv_factorial_iteratedFDeriv_add_eq_sum`.
- General iterated simplex integrals `iterSimplexIntegral`, multilinearity, and exact Chen multiplication (`iterSimplexIntegral_chen`, `polySigIntegral_chen`).
- Truncated Taylor-form terms `taylorFormTerm` and tensor `taylorFormApprox`, diagonal level-$k$ decoupling (`taylorFormTerm_diag_eq`), fixed-base Chen identity (`taylorFormTerm_chen`), exact defect decomposition (`taylorFormApprox_defect_eq`), and exact base-point shift representation via multivariate Taylor remainders (`taylorFormTerm_base_shift_eq`).

**Main declarations**

- `ProbabilityTheory.basisVec`, `ProbabilityTheory.partialDeriv`, `ProbabilityTheory.exactMultiIndices`, `ProbabilityTheory.liftX`, `ProbabilityTheory.liftY`.
- `ProbabilityTheory.iterSimplexIntegral`, `ProbabilityTheory.iterSimplexIntegral_chen`, `ProbabilityTheory.polySigIntegral_chen`.
- `ProbabilityTheory.taylorFormTerm`, `ProbabilityTheory.taylorFormApprox`, `ProbabilityTheory.taylorFormTerm_diag_eq`, `ProbabilityTheory.taylorFormTerm_chen`, `ProbabilityTheory.taylorFormApprox_defect_eq`, `ProbabilityTheory.taylorFormTerm_base_shift_eq`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Multivariate Scalar Taylor Polynomials and Two-Path Remainder Estimates

`PaperLib.Probability.SingularSPDE.RoughTaylorRem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughTaylorRem.lean) · 10 public theorems · 3 definitions · 676 lines

Multivariate scalar Taylor polynomial product formulas and single-path / two-path remainder bounds for the truncated Taylor-form approximation in Lyons's Universal Limit Theorem:

- `boundedMultiIndices m q`, `taylorPoly g q y h`, `taylorRem g q y h`.
- Product formulas `taylorPoly_mul` and `taylorPoly_fin_prod`.
- Single-path remainder bounds `abs_taylorRem_le_of_bound` and `abs_taylorRem_le_of_holder`.
- Two-path linear interpolation remainder difference bound `abs_taylorRem_sub_le`.

**Main declarations**

- `ProbabilityTheory.boundedMultiIndices`, `ProbabilityTheory.taylorPoly`, `ProbabilityTheory.taylorRem`.
- `ProbabilityTheory.taylorPoly_mul`, `ProbabilityTheory.taylorPoly_fin_prod`.
- `ProbabilityTheory.abs_taylorRem_le_of_bound`, `ProbabilityTheory.abs_taylorRem_le_of_holder`, `ProbabilityTheory.abs_taylorRem_sub_le`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Truncated Tensor Algebra, Rough-Path Completeness, and Signature Shuffles

`PaperLib.Probability.SingularSPDE.RoughTensorAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughTensorAlgebra.lean) · 42 public theorems · 8 definitions · 1,044 lines

Under standard Lean axioms, algebraic and analytic infrastructure for `TruncatedTensor`, `PRoughPath`, and `smoothSignatureLevel`:

- Associativity, bilinearity, unital inverse `tensorInv`, levelwise norm bounds, and finite partition products `tensorRangeProd` (with splitting, one-node coarsening, and telescoping identities) on `TruncatedTensor d N`.
- Completeness of `PRoughPath d hp a b` and `GeometricPRoughPath d hp a b` in the inhomogeneous $p$-variation metric.
- Combinatorial word shuffles `shuffleWords`, `monomialWords`, and `polySigWords` together with the shuffle product identity for `smoothSignatureLevel` and representation of polynomial iterated integrals `polySigIntegral` as finite linear combinations of smooth signatures.

**Main declarations**

- `ProbabilityTheory.tensorMul_assoc`, `ProbabilityTheory.tensorInv`, `ProbabilityTheory.tensorMul_tensorInv`, `ProbabilityTheory.tensorRangeProd`, `ProbabilityTheory.tensorRangeProd_sub_erase`, `ProbabilityTheory.tensorRangeProd_sub_eq_sum`.
- `ProbabilityTheory.instCompleteSpacePRoughPath`, `ProbabilityTheory.instCompleteSpaceGeometricPRoughPath`.
- `ProbabilityTheory.shuffleWords`, `ProbabilityTheory.monomialWords`, `ProbabilityTheory.polySigWords`, `ProbabilityTheory.polySigIntegral`, `ProbabilityTheory.smoothSignatureLevel_mul_eq_shuffleWords`, `ProbabilityTheory.prod_sub_eq_monomialWords`, `ProbabilityTheory.polySigIntegral_eq_polySigWords`.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Stein–Lyons Regularity, Truncated Tensors, and Geometric $p$-Rough Paths

`PaperLib.Probability.SingularSPDE.RoughVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/RoughVariation.lean) · 56 public theorems · 17 definitions · 785 lines

Foundational (under standard Lean axioms) infrastructure for Lyons's rough-path theory: Stein–Lyons $\mathrm{Lip}(\gamma)$ regularity, the truncated tensor algebra $T^{(N)}(\mathbb{R}^d)$ and Chen's multiplicative identity, extended $p$-variation and the inhomogeneous $p$-variation metric on $\Omega^p([a, b], \mathbb{R}^d)$, smooth signatures of $C^1$ paths, and the space $\mathscr{C}^p_g([a, b], \mathbb{R}^d)$ of geometric $p$-rough paths.

**Main declarations**

- `ProbabilityTheory.lipGammaOrder`, `ProbabilityTheory.IsLipGamma`, `ProbabilityTheory.isLipGamma_const`: Stein–Lyons $\mathrm{Lip}(\gamma)$ regularity.
- `ProbabilityTheory.TruncatedTensor`, `ProbabilityTheory.tensorOne`, `ProbabilityTheory.tensorMul`, `ProbabilityTheory.tensorMul_left_cancel`, `ProbabilityTheory.IsTensorChenMultiplicative`: $T^{(N)}(\mathbb{R}^d)$ and Chen's identity.
- `ProbabilityTheory.ePVar`, `ProbabilityTheory.ePVarDist`, `ProbabilityTheory.HasFinitePVar`, `ProbabilityTheory.PRoughPath`, `ProbabilityTheory.instMetricSpacePRoughPath`: extended $p$-variation and the $p$-variation metric space.
- `ProbabilityTheory.smoothSignatureLevel`, `ProbabilityTheory.smoothSignature`, `ProbabilityTheory.smoothPRoughPath`, `ProbabilityTheory.geometricPRoughPathSet`, `ProbabilityTheory.GeometricPRoughPath`, `ProbabilityTheory.smoothGeometricPRoughPath`, `ProbabilityTheory.trivialGeometricPRoughPath`: smooth signatures and geometric $p$-rough paths.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons, Caruana & Lévy 2007](https://doi.org/10.1007/978-3-540-71285-5), *Differential Equations Driven by Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*


### Sewing Additivity, Uniqueness, Hölder Inheritance, and Critical Divergence

`PaperLib.Probability.SingularSPDE.Sewing.Additivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/Sewing/Additivity.lean) · 15 public theorems · 4 definitions · 786 lines

Flags: 1 formalization caveat

This module establishes follow-up results to `Sewing.Basic` for Gubinelli's Banach-valued sewing lemma: Young's partition-coarsening induction and unconditional Chasles additivity of `ProbabilityTheory.sewingMap` without any continuity hypothesis on the germ, uniqueness of additive superlinear approximations, $\alpha$-Hölder inheritance and continuity of the sewn primitive, and the borderline $\theta = 1$ logarithmic counterexample proving sharpness of the $\theta > 1$ threshold.

**Main declarations**

- `ProbabilityTheory.sewingMap_add_adjacent`, `ProbabilityTheory.isAdditiveOn_sewingMap`: unconditional Chasles additivity of `sewingMap` via Young's partition-coarsening induction.
- `ProbabilityTheory.eq_zero_of_isAdditiveOn_of_norm_le`, `ProbabilityTheory.eq_sewingMap_of_isAdditiveOn_of_sub_bound`, `ProbabilityTheory.existsUnique_isAdditiveOn_and_sub_bound`: uniqueness and existence-uniqueness of Gubinelli's sewing map.
- `ProbabilityTheory.norm_sewingMap_le_of_holder`, `ProbabilityTheory.continuousOn_sewingMap_right`: $\alpha$-Hölder inheritance and continuity of the sewn primitive.
- `ProbabilityTheory.criticalLogGerm`, `ProbabilityTheory.continuous_criticalLogGerm`, `ProbabilityTheory.norm_sewingCoboundary_criticalLogGerm_le`, `ProbabilityTheory.hasSewingBoundOn_criticalLogGerm`, `ProbabilityTheory.dyadicSewingSum_criticalLogGerm_zero_one`, `ProbabilityTheory.tendsto_dyadicSewingSum_criticalLogGerm_atTop`: borderline $\theta = 1$ counterexample with linearly diverging dyadic sewing sums.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*; [Young 1936](https://doi.org/10.1007/bf02401743), *An inequality of the Hölder type, connected with Stieltjes integration*


### Sewing Coboundary Calculus, Dyadic Refinements, and Gubinelli's Sewing Map

`PaperLib.Probability.SingularSPDE.Sewing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SingularSPDE/Sewing/Basic.lean) · 62 public theorems · 7 definitions · 558 lines

Flags: 1 formalization caveat

This module establishes the foundational layer of Gubinelli's Banach-valued sewing lemma: the one-parameter increment and two-parameter Hochschild coboundary operators, ordered Chasles additivity and coboundary exactness on intervals, dyadic partitions and midpoint defect telescoping, the superlinear sewing coboundary bound, dyadic Cauchy convergence, and existence, superlinear approximation, and linearity of the sewing map.

**Main declarations**

- `ProbabilityTheory.twoPointIncrement`, `ProbabilityTheory.sewingCoboundary`, `ProbabilityTheory.IsAdditiveOn`, `ProbabilityTheory.dyadicNode`, `ProbabilityTheory.dyadicSewingSum`, `ProbabilityTheory.isAdditiveOn_and_diag_zero_iff_exists_twoPointIncrement`, `ProbabilityTheory.dyadicSewingSum_succ_eq_add_midpoint`, `ProbabilityTheory.dyadicSewingSum_sub_succ`: Hochschild coboundary calculus and dyadic refinements.
- `ProbabilityTheory.HasSewingBoundOn`, `ProbabilityTheory.sewingMap`, `ProbabilityTheory.dist_dyadicSewingSum_succ_le`, `ProbabilityTheory.cauchySeq_dyadicSewingSum`, `ProbabilityTheory.tendsto_dyadicSewingSum`, `ProbabilityTheory.norm_sewingMap_sub_le`, `ProbabilityTheory.sewingMap_self`, `ProbabilityTheory.sewingMap_congr_on`, `ProbabilityTheory.sewingMap_add`, `ProbabilityTheory.sewingMap_sub`, `ProbabilityTheory.sewingMap_smul`: sewing coboundary bounds, dyadic convergence, superlinear remainder estimate, and linearity of Gubinelli's sewing map.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Lyons & Qian 2002](https://doi.org/10.1093/acprof:oso/9780198506485.001.0001), *System Control and Rough Paths*; [Gubinelli 2004](https://doi.org/10.1016/j.jfa.2004.01.002), *Controlling rough paths*; [Feyel & de La Pradelle 2006](https://doi.org/10.1214/ejp.v11-356), *Curvilinear Integrals Along Enriched Paths*


