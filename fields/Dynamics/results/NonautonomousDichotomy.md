# Nonautonomous Dichotomy

Area `PaperLib.Dynamics.NonautonomousDichotomy` of DeepMind's PaperLib: 36 modules, 1,510 public theorems, 262 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptedNorm` | 63 | Perturbed Evolution Families, Adapted Norms, and Analytic Integral Helpers |
| `Admissibility` | 11 | Admissibility Characterization of Uniform Exponential Dichotomies |
| `CaratheodorySmooth` | 75 | Carathéodory Smooth Nonlinearities and Smooth Equivalence of Nonautonomous Flows |
| `CenterStableAvoidance` | 5 | Nonautonomous Center-Stable Measure-Zero Avoidance Theorem |
| `Continuous` | 152 | Continuous-Time Growth Rates, Evolution Families, and Nonautonomous $\mu$-Dichotomies |
| `Discrete` | 96 | Discrete-Time Nonautonomous Linear Systems, Growth Rates, and $\mu$-Dichotomies |
| `DiscreteSpectrum` | 29 | Dynamical Subspaces and Extended Spectral Theorem for Two-Sided Discrete Systems |
| `ExponentialRobustness` | 12 | Robustness of Nonuniform Exponential and General $\mu$-Dichotomies |
| `FlatCutoffFlow` | 12 | Mild Carathéodory Flows for Globally Lipschitz Perturbations |
| `FlatFlowBounds` | 17 | Anchored Picard Derivative Bounds for Mild Carathéodory Flows |
| `FlatFlowSmooth` | 4 | Spatial $C^m$ Regularity and Exponential Derivative Bounds for Mild Carathéodory Flows |
| `GreenOperator` | 33 | Green's Integral Operator and Whole-Line Mild Solutions on $C_b(\mathbb{R}, X)$ |
| `HomologicalEquation` | 22 | Homological Multilinear Operators, Diagonal Polynomial Bounds, and Mild Flows |
| `HomologicalMultilinear` | 28 | Radial Cutoffs, Contractive Diffeomorphisms, and Taylor Jet Bounds for Normal Forms |
| `HyperbolicLyapunovCone` | 52 | Quadratic Lyapunov Forms and Hyperbolic Cone Decay |
| `KinematicSimilarity` | 83 | Nonuniform Lyapunov Transformations and Kinematic Similarity |
| `LinearPropagator` | 30 | Linear ODE Propagators, Time Rescaling, and Quadratic Lyapunov Operators |
| `LyapunovOperator` | 4 | Quadratic Lyapunov Operator Characterization of Uniform Exponential Dichotomies |
| `LyapunovPerron` | 20 | Lyapunov–Perron Contraction Estimates and Fixed-Point Families |
| `ModuleNormCocycle` | 51 | Module Norm Sequences, Two-Sided Linear Cocycles, and Dichotomy Spectra |
| `NonuniformSpectrum` | 43 | Dynamical Subspaces, Nonuniform Dichotomy Spectral Decomposition, and Product Spectra |
| `NormalFormHelpers` | 10 | Auxiliary Multilinear Calculus and AC Helpers for Normal Forms |
| `NormalFormStep` | 1 | Single-Step Nonautonomous Polynomial Normal-Form Elimination |
| `PolynomialNormalForm` | 10 | Dichotomy Tube Bridge and Nonautonomous Polynomial Normal-Form Reduction |
| `PseudoHyperbolicSaddle` | 57 | Pseudo-Hyperbolic and Non-Uniformly Pseudo-Hyperbolic Unstable Fixed Points |
| `RandomCocycle` | 107 | Metric Dynamical Systems, Nonautonomous Random Cocycles, and Random Norms |
| `SackerSell` | 55 | Sacker–Sell Uniform Dichotomy Spectrum Decomposition and Spectral Projections |
| `ScalarBohlSpectrum` | 103 | Bohl Exponents, Scalar Propagators, and Half-Line Exponential Dichotomy Spectra |
| `ScalarCoppelAdmissibility` | 14 | Variation of Constants and Half-Line Coppel Admissibility |
| `SectorDecomposition` | 34 | Flat Sector Decomposition for Hyperbolic Carathéodory Perturbations |
| `ShiftDichotomySpectrum` | 3 | Discrete Maizel–Perron Admissibility and Radial Shift Dichotomy Spectrum |
| `ShiftRotationalSpectrum` | 8 | Rotational Gauge Symmetry of Complexified Shift Spectra |
| `StableManifold` | 24 | Global Lipschitz Stable Manifolds for Semilinear Evolution Equations |
| `TwoSidedDiscrete` | 70 | Two-Sided Discrete-Time Nonautonomous Linear Systems and Growth Rates |
| `TwoSidedNonuniform` | 124 | Two-Sided Nonuniform $\mu$-Dichotomies, Growth Rates, and Dichotomy Spectra |
| `WeightedShiftSpace` | 48 | Weighted Bounded Sequence Spaces, Spectral Bands, and Nemytskii Shifts |

### Perturbed Evolution Families, Adapted Norms, and Analytic Integral Helpers

`PaperLib.Dynamics.NonautonomousDichotomy.AdaptedNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/AdaptedNorm.lean) · 63 public theorems · 8 definitions · 1,128 lines

Flags: 1 formalization caveat

This module defines continuous-time perturbed evolution families satisfying the variation-of-constants equation on $[0, \infty)$, $\mathbb{R}$, or general sets $I \subseteq \mathbb{R}$, proves time-rescaling invariance along $C^1$ growth rates with strictly positive derivative, introduces adapted Lyapunov norms for nonuniform exponential dichotomies, and establishes Bochner integrability and continuity of the Lyapunov–Perron forward and backward integral operators.

**Main declarations**

- `Dynamics.IsPerturbedEvolOn`, `Dynamics.IsPerturbedHalfLineEvol`, `Dynamics.IsPerturbedWholeLineEvol`, `Dynamics.rescaledHalfLinePert`, `Dynamics.rescaledWholeLinePert`: variation-of-constants perturbed evolution families and time-rescaling along $C^1$ growth rates.
- `Dynamics.adaptedDichotomyNorm`, `Dynamics.norm_le_adaptedDichotomyNorm`, `Dynamics.adaptedDichotomyNorm_le`, `Dynamics.adaptedDichotomyNorm_eq_add_proj`, `Dynamics.adaptedDichotomyNorm_evol_proj_le`, `Dynamics.adaptedDichotomyNorm_contEvolBack_le`: adapted Lyapunov norms and their norm equivalence, splitting, and contraction bounds.
- `Dynamics.lpFwdOp`, `Dynamics.lpBwdOp`, `Dynamics.continuousOn_forwardIntegral`, `Dynamics.continuousOn_backwardIntegral_Ioi`, `Dynamics.continuousOn_backwardIntegral_Iio_inter`, `Dynamics.continuousOn_backwardIntegral_Icc`: Lyapunov–Perron integral operators and their integrability and continuity infrastructure.
- `Dynamics.isPerturbedWholeLineEvol_expContractionEvol`, `Dynamics.adaptedDichotomyNorm_expContractionEvol`: non-vacuity witnesses on `[Nontrivial]`.

**Literature-linked results**

- *theorem, close match* — Proves time-rescaling invariance of variation-of-constants relations, two-sided equivalence and uniform contraction estimates for the adapted Lyapunov norm, and continuity of Lyapunov–Perron integrals. (15 declarations; Barreira & Valls 2008; Bento & Silva 2009; Coppel 1978)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Bento & Silva 2009](https://doi.org/10.1016/j.jfa.2009.01.032), *Stable manifolds for nonuniform polynomial dichotomies*


### Admissibility Characterization of Uniform Exponential Dichotomies

`PaperLib.Dynamics.NonautonomousDichotomy.Admissibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/Admissibility.lean) · 11 public theorems · 5 definitions · 991 lines

Sufficiency and full characterization of uniform exponential dichotomies on $\mathbb{R}$ via admissibility on $C_b(\mathbb{R}, X)$, together with weighted $\mu$-admissibility via generalized time rescaling.

**Main declarations**

- `Dynamics.IsAdmissibleOnBCF.hasUniformContMuDichotomyOn_univ_exp`: admissibility on $C_b(\mathbb{R}, X)$ under an exponential growth bound implies a uniform exponential dichotomy.
- `Dynamics.hasUniformContMuDichotomyOn_univ_exp_iff_isAdmissibleOnBCF`: equivalence between uniform exponential dichotomy on $\mathbb{R}$ and admissibility on $C_b(\mathbb{R}, X)$.
- `Dynamics.IsMuAdmissibleOnBCF`: weighted $\mu$-admissibility predicate on $C_b(\mathbb{R}, X)$.
- `Dynamics.isMuAdmissibleOnBCF_iff_isAdmissibleOnBCF_rescaled`: equivalence between weighted $\mu$-admissibility of $T$ and exponential admissibility of $T^{\mu, \exp}$.
- `Dynamics.hasUniformContMuDichotomyOn_univ_iff_isMuAdmissibleOnBCF`: equivalence between uniform $\mu$-dichotomy on $\mathbb{R}$ and weighted $\mu$-admissibility on $C_b(\mathbb{R}, X)$.
- `Dynamics.isMuAdmissibleOnBCF_expContractionEvol_exp`, `Dynamics.not_isMuAdmissibleOnBCF_id_exp`, `Dynamics.exists_nontrivial_isMuAdmissibleOnBCF`, `Dynamics.exists_nontrivial_not_isMuAdmissibleOnBCF`: `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes equivalence between uniform exponential or μ-dichotomies on ℝ and (weighted) admissibility on C_b(ℝ, X), together with time-rescaling invariance and separating witnesses. (9 declarations; Chicone & Latushkin 1999; Latushkin, Randolph & Schnaubelt 1998; Minh, Räbiger & Schnaubelt 1998)

**Sources**: [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Latushkin, Randolph & Schnaubelt 1998](https://doi.org/10.1023/a:1022609414870), *Exponential Dichotomy and Mild Solutions of Nonautonomous Equations in Banach Spaces*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Minh, Räbiger & Schnaubelt 1998](https://doi.org/10.1007/bf01203774), *Exponential stability, exponential expansiveness, and exponential dichotomy of evolution equations on the half-line*


### Carathéodory Smooth Nonlinearities and Smooth Equivalence of Nonautonomous Flows

`PaperLib.Dynamics.NonautonomousDichotomy.CaratheodorySmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/CaratheodorySmooth.lean) · 75 public theorems · 13 definitions · 1,172 lines

This module develops $C^k$-Carathéodory nonlinearities (`IsCaratheodoryContDiff`), growth-scaled Carathéodory classes $\mathcal{O}_\mu^k$ (`MemCaratheodoryClass`) and $\mathcal{O}^k$ (`MemExpCaratheodoryClass`), global nonlinear whole-line evolution families (`IsNonlinearWholeLineEvol`), mild Carathéodory flows (`IsMildCaratheodoryFlow`), local $C^\ell$-equivalence (`AreLocallyContDiffEquivFlows`, `AreLocallyContDiffEquiv`) and its endpoint and strong-linear variants (`AreEndpointLocallyContDiffEquivFlows`, `AreEndpointLocallyContDiffEquiv`, `AreStrongLinearLocallyContDiffEquiv`), time-rescaling invariances along whole-line growth rates, and `[Nontrivial]` witnesses.

**Main declarations**

- `Dynamics.IsCaratheodoryContDiff`, `Dynamics.MemCaratheodoryClass`, `Dynamics.MemExpCaratheodoryClass`, `Dynamics.rescaledNonlinearity`: $C^k$-Carathéodory nonlinearities, classes $\mathcal{O}_\mu^k$ and $\mathcal{O}^k$, measurability of iterated Fréchet derivatives, derivative-bound criterion, and time-rescaling theorems.
- `Dynamics.IsNonlinearWholeLineEvol`, `Dynamics.rescaledNonlinearEvol`, `Dynamics.IsMildCaratheodoryFlow`, `Dynamics.IsMildCaratheodoryFlow.rescaled`: global continuous nonlinear evolution families, mild Carathéodory flows, and $C^1$ time-rescaling invariance.
- `Dynamics.AreLocallyContDiffEquivFlows`, `Dynamics.AreLocallyContDiffEquiv`: local $C^\ell$-equivalence (S1)–(S5) with intermediate-trajectory tube intertwining on `uIcc s t`, monotonicity, reflexivity, symmetry, transitivity, and time-rescaling invariance.
- `Dynamics.AreEndpointLocallyContDiffEquivFlows`, `Dynamics.AreEndpointLocallyContDiffEquiv`, `Dynamics.AreStrongLinearLocallyContDiffEquiv`: endpoint-intertwining and strong-linear-endpoint variants of local $C^\ell$-equivalence, implication bridges, and time-rescaling invariance.

**Literature-linked results**

- *theorem, close match* — Proves measurability and integrability criteria for spatial Fréchet derivatives, equivalence-relation properties of local C^ℓ-conjugacy of nonautonomous flows, and invariance under C^1 time rescaling. (19 declarations; Siegmund 2002; Barreira & Valls 2005)

**Sources**: [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Barreira & Valls 2005](https://doi.org/10.1007/s00220-005-1380-z), *Smoothness of Invariant Manifolds for Nonautonomous Equations*


### Nonautonomous Center-Stable Measure-Zero Avoidance Theorem

`PaperLib.Dynamics.NonautonomousDichotomy.CenterStableAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/CenterStableAvoidance.lean) · 5 public theorems · 0 definitions · 653 lines

Unconditional formal proof of the discrete-time nonautonomous center-stable avoidance theorem (Theorem 2.14 of Mușat and Boumal, 2026) on any finite-dimensional real normed space equipped with an additive Haar measure, together with its specializations to `EuclideanSpace ℝ (Fin m)`, arbitrary sets of non-uniformly pseudo-hyperbolic (NPH) unstable fixed points, arbitrary start times, and the zero-dimensional base case.

**Main declarations**

- `Dynamics.musat_avoidance_zero_dim`: unconditional zero-dimensional base case on `EuclideanSpace ℝ (Fin 0)`.
- `Dynamics.musat_nonautonomous_center_stable_avoidance`: if each map $h_k : E \to E$ of a discrete-time nonautonomous dynamical system on a finite-dimensional real normed space is $C^1$ with bijective Fréchet derivative almost everywhere for an additive Haar measure $\mathrm{vol}$, then the set of initial states converging to any NPH unstable fixed point has $\mathrm{vol}$-measure zero.
- `Dynamics.musat_nonautonomous_center_stable_avoidance_euclidean`: Lebesgue measure-zero specialization to `EuclideanSpace ℝ (Fin m)`.
- `Dynamics.musat_avoidance_set_eq_zero`: avoidance of any subset of NPH unstable fixed points.
- `Dynamics.musat_avoidance_set_from_time_eq_zero`: avoidance from an arbitrary start time `k₀`.

**Literature-linked results**

- *theorem, close match* — Proves Haar/Lebesgue measure-zero avoidance of non-uniformly pseudo-hyperbolic unstable fixed points for discrete-time nonautonomous C^1 dynamical systems with a.e. bijective derivative, extending autonomous strict-saddle center-stable avoidance. (5 declarations; Lee, Panageas, Piliouras et al. 2019; Shub 1987)

**Sources**: [Shub 1987](https://doi.org/10.1007/978-1-4757-1947-5), *Global Stability of Dynamical Systems*; [Federer 1996](https://doi.org/10.1007/978-3-642-62010-2), *Geometric Measure Theory*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Lee, Panageas, Piliouras et al. 2019](https://doi.org/10.1007/s10107-019-01374-3), *First-order methods almost always avoid strict saddle points*


### Continuous-Time Growth Rates, Evolution Families, and Nonautonomous $\mu$-Dichotomies

`PaperLib.Dynamics.NonautonomousDichotomy.Continuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/Continuous.lean) · 152 public theorems · 23 definitions · 1,467 lines

Flags: 3 formalization caveats

This module develops continuous-time growth rates on $[0, \infty)$ and $\mathbb{R}$, their inverses and $C^1$ logarithmic/exponential time-change calculus (including Bochner interval-integral substitution and Lebesgue null-set / quasi-measure-preserving properties), nonautonomous linear evolution families and backward kernel-restriction inverses, nonuniform and uniform $\mu$-dichotomies, generalized time-rescaling equivalences, shifted evolution families, and nonuniform and uniform Sacker–Sell dichotomy spectra.

**Main declarations**

- `Dynamics.IsHalfLineGrowthRate`, `Dynamics.IsWholeLineGrowthRate`, `Dynamics.halfLineGrowthInv`, `Dynamics.wholeLineGrowthInv`, `Dynamics.halfLineTimeChangeFromExp`, `Dynamics.wholeLineTimeChangeFromExp`: continuous-time growth rates, inverse growth rates, and exponential time-change maps, together with $C^1$ inverse-derivative, Bochner interval-integral substitution, and Lebesgue quasi-measure-preserving lemmas, plus concrete exponential and affine growth-rate instances.
- `Dynamics.IsEvolutionFamilyOn`, `Dynamics.IsHalfLineEvolutionFamily`, `Dynamics.IsWholeLineEvolutionFamily`, `Dynamics.rescaledHalfLineEvol`, `Dynamics.rescaledWholeLineEvol`: evolution families and time-rescaled evolution families.
- `Dynamics.RestrictsToKerEquiv`, `Dynamics.contEvolBack`: kernel-restriction continuous linear isomorphisms and the backward evolution operator on $\ker P(s)$.
- `Dynamics.HasContMuDichotomyOnWith`, `Dynamics.HasContMuDichotomyOn`, `Dynamics.HasUniformContMuDichotomyOn`, `Dynamics.hasContMuDichotomyOn_Ici_iff_rescaled`, `Dynamics.hasContMuDichotomyOn_univ_iff_rescaled`: continuous-time nonuniform and uniform $\mu$-dichotomies and generalized time-rescaling equivalences on $[0, \infty)$ and $\mathbb{R}$.
- `Dynamics.shiftedEvol`, `Dynamics.nonuniformDichotomySpectrum`, `Dynamics.uniformDichotomySpectrum`, `Dynamics.nonuniformDichotomySpectrum_Ici_eq_rescaled`, `Dynamics.uniformDichotomySpectrum_univ_eq_rescaled`: shifted evolution families and invariance of Sacker–Sell dichotomy spectra under time rescaling.

**Literature-linked results**

- *theorem, close match* — Proves C^1 time-change substitution and quasi-measure-preserving properties, cocycle identities for backward evolution on unstable kernels, and rescaling equivalence reducing general μ-dichotomies and spectra to exponential dichotomies. (16 declarations; Barreira & Valls 2008; Barreira & Valls 2009; Bento & Silva 2009)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Barreira & Valls 2009](https://doi.org/10.1016/j.na.2009.04.005), *Polynomial growth rates*; [Bento & Silva 2009](https://doi.org/10.1016/j.jfa.2009.01.032), *Stable manifolds for nonuniform polynomial dichotomies*


### Discrete-Time Nonautonomous Linear Systems, Growth Rates, and $\mu$-Dichotomies

`PaperLib.Dynamics.NonautonomousDichotomy.Discrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/Discrete.lean) · 96 public theorems · 20 definitions · 1,458 lines

Flags: 3 formalization caveats

This module develops foundational infrastructure for discrete-time nonautonomous linear systems $x_{n+1} = A_n x_n$ on real normed spaces, generalized discrete growth rates, their piecewise-linear extensions and explicit inverses, discrete evolution families with backward kernel-restriction inverses, nonuniform $\mu$-ordinary dichotomies and nonuniform $\mu$-dichotomies, and time-rescaled discrete systems together with the technical scaling inequalities.

**Main declarations**

- `Dynamics.IsDiscreteGrowthRate`, `Dynamics.discreteExpRate`, `Dynamics.discretePolyRate`, `Dynamics.HasBoundedDiscreteRatio`: discrete growth rates $\mu : \mathbb{N} \to \mathbb{R}$, canonical exponential and polynomial examples, and bounded successive-ratio condition $\mu_{n+1} / \mu_n \le \theta$.
- `Dynamics.discreteGrowthInterp`, `Dynamics.discreteGrowthInterpInv`, `Dynamics.bijOn_discreteGrowthInterp`, `Dynamics.continuousOn_discreteGrowthInterp`, `Dynamics.continuousOn_discreteGrowthInterpInv`: piecewise-linear extension $\widetilde{\mu}$ on $[0, +\infty)$ and its explicit inverse $\widetilde{\mu}^{-1}$ on $[1, +\infty)$.
- `Dynamics.discreteEvol`, `Dynamics.IsKerIsomorphism`, `Dynamics.discreteEvolBack`, `Dynamics.discreteEvolEquiv`: forward discrete evolution operator $\Phi_A(m, k)$, kernel-restriction isomorphism property, backward evolution operator $\Phi_A(m, k)$ on $\ker P_k$ for $m \le k$, and two-sided evolution automorphisms for invertible families.
- `Dynamics.HasDiscreteMuOrdinaryDichotomyWith`, `Dynamics.HasDiscreteMuOrdinaryDichotomy`, `Dynamics.HasDiscreteMuDichotomyWith`, `Dynamics.HasDiscreteMuDichotomyRel`, `Dynamics.HasDiscreteMuDichotomy`: nonuniform $\mu$-ordinary dichotomy and nonuniform $\mu$-dichotomy predicates, together with the implication from nonuniform $\mu$-dichotomy to nonuniform $\mu$-ordinary dichotomy at any positive scale.
- `Dynamics.rescaledIndex`, `Dynamics.discreteRescaledOp`, `Dynamics.discreteRescaledProj`, `Dynamics.le_mu_rescaledIndex_and_le_mul`, `Dynamics.mu_rescaledIndex_succ_div_le`, `Dynamics.mu_div_rescaledIndex_le_sq`: time-rescaled discrete system $Q^{\mu,\eta}$ and its scaling inequalities.
- Non-vacuity positive and negative witnesses on the nontrivial normed space $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves homeomorphism properties of piecewise-linear growth-rate interpolations, cocycle laws for forward and backward discrete evolution operators, and index-rescaling identities. (12 declarations; Barreira & Valls 2008; Megan, Sasu & Sasu 2003; Barreira & Valls 2009)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Megan, Sasu & Sasu 2003](https://doi.org/10.3934/dcds.2003.9.383), *Discrete admissibility and exponential dichotomy for evolution families*; [Bento & Silva 2009](https://doi.org/10.1016/j.jfa.2009.01.032), *Stable manifolds for nonuniform polynomial dichotomies*; [Barreira & Valls 2009](https://doi.org/10.1016/j.na.2009.04.005), *Polynomial growth rates*


### Dynamical Subspaces and Extended Spectral Theorem for Two-Sided Discrete Systems

`PaperLib.Dynamics.NonautonomousDichotomy.DiscreteSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/DiscreteSpectrum.lean) · 29 public theorems · 5 definitions · 1,372 lines

Flags: 1 formalization caveat

This module develops dynamical stable and unstable subspaces, uniqueness and local constancy of invariant dichotomy projections, extended interval decomposition in $[-\infty, +\infty]$, strict monotone inclusions across spectral gaps, boundedness under $\mu$-growth, and concrete `[Nontrivial]` witnesses for two-sided discrete-time invertible evolution families on real normed spaces.

**Main declarations**

- `Dynamics.discreteZStableSubspace`, `Dynamics.discreteZUnstableSubspace`, `Dynamics.discreteZStableSubspace_mono`, `Dynamics.discreteZUnstableSubspace_anti`, `Dynamics.discreteZStableSubspace_eq_range_proj`, `Dynamics.discreteZUnstableSubspace_eq_ker_proj`, `Dynamics.discreteZDichotomyProj_eq_of_dichotomy`: dynamical characterization of invariant subspaces and uniqueness of dichotomy projections for $(\mu, \gamma)$-weighted discrete systems.
- `Dynamics.discreteZResolventProj`, `Dynamics.discreteZResolventProj_coe_spec`, `Dynamics.discreteZResolventProj_coe_eq_of_dichotomy`, `Dynamics.isOpen_discreteZFiniteResolvent`, `Dynamics.isClosed_discreteZFiniteSpectrum`, `Dynamics.Ici_subset_discreteZResolvent_of_id`, `Dynamics.Iic_subset_discreteZResolvent_of_zero`, `Dynamics.discreteZSpectrum_subset_Icc_of_growth`: canonical resolvent projections, topological openness of the finite resolvent, and boundedness of the spectrum under $\mu$-bounded growth.
- `Dynamics.discreteZResolventProj_eq_iff_Icc_subset`, `Dynamics.discreteZRange_lt_and_ker_gt_of_not_Icc_subset`, `Dynamics.exists_discreteZSpectrum_decomposition`: finite-dimensional discrete extended spectral decomposition theorem into $1 \le m \le \dim E$ disjoint closed intervals in $[-\infty, +\infty]$, resolvent-gap characterization of equal projectors, and strict stable/unstable subspace inclusions across distinct spectral gaps.
- `Dynamics.expContractionZ`, `Dynamics.discreteZEvol_expContractionZ`, `Dynamics.hasDiscreteZMuDichotomyWith_expContractionZ`, `Dynamics.discreteZSpectrum_expContractionZ`: concrete `[Nontrivial]` witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Establishes uniqueness and local constancy of dichotomy projections, openness of the resolvent set, boundedness under μ-growth, and finite-dimensional spectral interval decomposition for two-sided discrete systems. (13 declarations; Sacker & Sell 1978; Siegmund 2002; Kloeden & Rasmussen 2011)

**Sources**: [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Sacker & Sell 1978](https://doi.org/10.1016/0022-0396(78)90057-8), *A spectral theory for linear differential systems*; [Siegmund 2002](https://doi.org/10.1023/a:1012919512399), *Dichotomy Spectrum for Nonautonomous Differential Equations*


### Robustness of Nonuniform Exponential and General $\mu$-Dichotomies

`PaperLib.Dynamics.NonautonomousDichotomy.ExponentialRobustness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/ExponentialRobustness.lean) · 12 public theorems · 0 definitions · 1,278 lines

This module proves quantitative and existential robustness of continuous-time nonuniform exponential dichotomies and general $\mu$-dichotomies on $[0, \infty)$ and $\mathbb{R}$ under small continuous operator perturbations satisfying the variation-of-constants equation.

**Main declarations**

- `Dynamics.hasContMuDichotomyOn_of_exp_perturbation`, `Dynamics.hasContMuDichotomyOn_Ici_exp_of_perturbation`, `Dynamics.exists_small_perturbation_hasContMuDichotomyOn_Ici_exp`, `Dynamics.hasContMuDichotomyOn_univ_exp_of_perturbation`, `Dynamics.exists_small_perturbation_hasContMuDichotomyOn_univ_exp`, `Dynamics.exists_small_perturbation_hasContMuDichotomyOn_univ_exp_abs`: quantitative and existential robustness of nonuniform exponential dichotomies on upper-set intervals, $[0, \infty)$, and $\mathbb{R}$.
- `Dynamics.hasContMuDichotomyOn_Ici_of_perturbation`, `Dynamics.exists_small_perturbation_hasContMuDichotomyOn_Ici`, `Dynamics.hasContMuDichotomyOn_univ_of_perturbation`, `Dynamics.exists_small_perturbation_hasContMuDichotomyOn_univ`: robustness of general $\mu$-dichotomies along $C^1$ growth rates with strictly positive derivative on $[0, \infty)$ and $\mathbb{R}$.
- `Dynamics.hasContMuDichotomyOn_expContractionEvol_perturbed`, `Dynamics.not_hasContMuDichotomyOn_expContractionEvol_add_id`: positive and negative `[Nontrivial]` witnesses demonstrating non-vacuity and sharpness of the smallness condition.

**Literature-linked results**

- *theorem, close match* — Proves quantitative roughness of exponential and general continuous-time μ-dichotomies on [0, ∞) and ℝ under small perturbations via Lyapunov–Perron fixed-point estimates and time rescaling. (12 declarations; Coppel 1978; Barreira & Valls 2008; Bento & Silva 2009)

**Sources**: [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Bento & Silva 2009](https://doi.org/10.1016/j.jfa.2009.01.032), *Stable manifolds for nonuniform polynomial dichotomies*


### Mild Carathéodory Flows for Globally Lipschitz Perturbations

`PaperLib.Dynamics.NonautonomousDichotomy.FlatCutoffFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/FlatCutoffFlow.lean) · 12 public theorems · 2 definitions · 826 lines

This module constructs the unique mild Carathéodory flow $U$ associated to an invertible whole-line linear evolution family $T$ satisfying $\|T(t, s)\| \le K e^{a |t - s|}$ and a globally Lipschitz $C^0$-Carathéodory nonlinearity $g : \mathbb{R} \to E \to E$, and proves:

- two-sided Grönwall inequality and uniqueness for mild Carathéodory solutions;
- existence, cocycle property, continuity, and uniqueness of the global mild Carathéodory flow;
- agreement of mild flows on regions where two nonlinearities coincide;
- uniform exponential Lipschitz estimate $\|U(\tau, t) z_1 - U(\tau, t) z_2\| \le K e^{(a + K L) |\tau - t|} \|z_1 - z_2\|$ and joint continuity $(t, z) \mapsto U(\tau, t) z$.

**Public declarations** (extracted from source; the module docstring lists none)

`flatConj_eqOn_mild_of_lipschitz`, `flatConj_norm_sub_le_exp_of_mild`, `flatConj_exists_mild_on_Icc`, `flatConjMildFlow`, `flatConjMildFlow_eq_of_mild_on_Icc`, `flatConj_isMildCaratheodoryFlow`, `flatConj_eq_of_isMildCaratheodoryFlow`, `flatConj_eq_of_isMildCaratheodoryFlow_on_ball`, `flatConjMildFlow_zero`, `flatConjMildFlow_lipschitz`, `flatConjMildFlow_continuous_uncurry_snd`

**Literature-linked results**

- *theorem, close match* — Establishes two-sided Gronwall uniqueness, global mild-flow existence, exponential Lipschitz dependence on initial data, and agreement on balls for cut-off Carathéodory perturbations. (9 declarations; Siegmund 2002; Barreira & Valls 2005)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Sternberg 1958](https://doi.org/10.2307/2372774), *On the Structure of Local Homeomorphisms of Euclidean n-Space, II*; [Barreira & Valls 2005](https://doi.org/10.1007/s00220-005-1380-z), *Smoothness of Invariant Manifolds for Nonautonomous Equations*


### Anchored Picard Derivative Bounds for Mild Carathéodory Flows

`PaperLib.Dynamics.NonautonomousDichotomy.FlatFlowBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/FlatFlowBounds.lean) · 17 public theorems · 1 definitions · 1,156 lines

This module establishes the foundational differentiation-under-the-integral lemmas, measurability of Faà di Bruno compositions, and uniform-in-iterate exponential derivative growth bounds for the anchored parameter-dependent Picard operator `anchoredParamPicard`, which are used in `PaperLib.Dynamics.NonautonomousDichotomy.FlatFlowSmooth` to prove spatial $C^m$ regularity and exponential derivative growth bounds for mild Carathéodory flows:

- `flatConj_aestronglyMeasurable_iteratedFDeriv_comp`, `flatConj_hasFTaylorSeriesUpToOn_intervalIntegral`: Carathéodory measurability and iterated differentiation under interval integrals;
- `anchoredParamPicard_iterate_smooth`, `anchoredParamPicard_flow_iter_rep`: smoothness, continuity, and integral representation for derivatives of anchored Picard iterates;
- `anchoredParamPicard_flow_iteratedFDeriv_bound`: uniform-in-iterate exponential derivative bounds $\|D_z^j U_n(\tau, t) z\| \le C_j e^{j (a + K + 1) |\tau - t|}$ ($1 \le j \le m$).

**Public declarations** (extracted from source; the module docstring lists none)

`anchoredParamPicard`

**Literature-linked results**

- *theorem, close match* — Proves Leibniz differentiation under Bochner interval integrals and exponential growth bounds on iterated spatial Fréchet derivatives of Picard iterates. (4 declarations; Siegmund 2002; Barreira & Valls 2005)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Barreira & Valls 2005](https://doi.org/10.1007/s00220-005-1380-z), *Smoothness of Invariant Manifolds for Nonautonomous Equations*


### Spatial $C^m$ Regularity and Exponential Derivative Bounds for Mild Carathéodory Flows

`PaperLib.Dynamics.NonautonomousDichotomy.FlatFlowSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/FlatFlowSmooth.lean) · 4 public theorems · 0 definitions · 947 lines

This module proves spatial $C^m$ regularity and sharp exponential derivative growth estimates for the global mild Carathéodory flow $U$ of an invertible whole-line linear evolution family $T$ satisfying $\|T(t, s)\| \le K e^{a |t - s|}$ ($0 \le K$, $0 \le a$) perturbed by a $C^{m+1}$-Carathéodory nonlinearity $g : \mathbb{R} \to E \to E$ with uniform derivative bounds up to order $m + 1$ and global Lipschitz constant $L \le 1$:

- `flatConjMildFlow_contDiff`: for all $\tau, t \in \mathbb{R}$, $z \mapsto U(\tau, t) z$ is $C^m$ on $E$ and $\sigma \mapsto D_z^j U(\sigma, t) z$ is continuous ($j \le m$), proved by showing that the spatial derivatives of the anchored Picard iterates have uniformly bounded exponentially weighted norms (independent of the iterate index $n$) and form a Cauchy sequence in `HasFTaylorSeriesUpToOn.of_tendstoLocallyUniformlyOn`;
- `flatConjMildFlow_iteratedFDeriv_bound`: for every $1 \le j \le m$, there exists $C_j \ge 0$ such that $\|D_z^j U(\tau, t) z\| \le C_j e^{j (a + K + 1) |\tau - t|}$ for all $\tau, t, z$, where the growth rate $a + K + 1$ depends only on $a$ and $K$ (independent of $g$ and $M_g$).

**Public declarations** (extracted from source; the module docstring lists none)

`flatConjMildFlow_contDiff`, `flatConjMildFlow_iteratedFDeriv_bound`, `flatConjMildFlow_contDiff_expContractionEvol`, `not_ae_contDiff_two_norm_smul`

**Literature-linked results**

- *theorem, close match* — Proves global spatial C^m differentiability and exponential iterated-derivative estimates for cut-off mild Carathéodory flows. (4 declarations; Siegmund 2002; Barreira & Valls 2005; Sternberg 1958)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Barreira & Valls 2005](https://doi.org/10.1007/s00220-005-1380-z), *Smoothness of Invariant Manifolds for Nonautonomous Equations*; [Sternberg 1958](https://doi.org/10.2307/2372774), *On the Structure of Local Homeomorphisms of Euclidean n-Space, II*


### Green's Integral Operator and Whole-Line Mild Solutions on $C_b(\mathbb{R}, X)$

`PaperLib.Dynamics.NonautonomousDichotomy.GreenOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/GreenOperator.lean) · 33 public theorems · 8 definitions · 990 lines

This module develops the mild variation-of-constants solution predicate on the Banach space $C_b(\mathbb{R}, X)$ of bounded continuous functions, measurability and continuity infrastructure for evolution-family mild solutions, the improper Green's integral operator associated to a uniform exponential dichotomy on $\mathbb{R}$, and the forward implication (necessity) showing that a uniform exponential dichotomy implies unique bounded continuous mild solvability for every forcing $y \in C_b(\mathbb{R}, X)$.

**Main declarations**

- `Dynamics.IsMildWholeLineSol`: predicate asserting that $x : \mathbb{R} \to_b X$ satisfies $x(t) = T(t, s) x(s) + \int_s^t T(t, r) y(r)\,\mathrm{d}r$ for all $s \le t$ in $\mathbb{R}$.
- `Dynamics.IsAdmissibleOnBCF`: admissibility predicate asserting that for every bounded continuous forcing function $y \in C_b(\mathbb{R}, X)$ there exists a unique $x \in C_b(\mathbb{R}, X)$ satisfying `IsMildWholeLineSol T y x`.
- `Dynamics.greenOpFun`: Green's integral operator formula $t \mapsto \int_{-\infty}^t T(t, r) P(r) y(r)\,\mathrm{d}r
- \int_t^{\infty} T_{\mathrm{back}}(t, r) y(r)\,\mathrm{d}r$.
- `Dynamics.integrableOn_Ioc_evol_apply`, `Dynamics.intervalIntegrable_evol_apply`, `Dynamics.continuous_of_isMildWholeLineSol`: integrability of $r \mapsto T(t, r) y(r)$ and continuity of any bounded-growth mild solution on $\mathbb{R}$.
- `Dynamics.HasUniformContMuDichotomyOn.isAdmissibleOnBCF`: a uniform exponential dichotomy on $\mathbb{R}$ implies admissibility on $C_b(\mathbb{R}, X)$.
- `Dynamics.greenSolFun`, `Dynamics.greenSolCLM`: the bounded linear Green solution operator on $C_b(\mathbb{R}, X)$ sending forcing $y$ to its unique mild solution.
- `Dynamics.tentScalar`, `Dynamics.tentForcingFun`, `Dynamics.tentForcingBCF`: continuous tent-supported forcing helpers for splitting stable and unstable subspaces.
- `Dynamics.isMildWholeLineSol_expContractionEvol_zero`, `Dynamics.not_isMildWholeLineSol_id_zero_const`, `Dynamics.isAdmissibleOnBCF_expContractionEvol`, `Dynamics.not_isAdmissibleOnBCF_id`, `Dynamics.exists_nontrivial_isAdmissibleOnBCF`, `Dynamics.exists_nontrivial_not_isAdmissibleOnBCF`: `[Nontrivial]` positive and negative witnesses for `IsMildWholeLineSol` and `IsAdmissibleOnBCF`.

**Literature-linked results**

- *theorem, exact match* — Proves that a uniform exponential dichotomy on ℝ yields unique bounded mild solutions via the bounded linear Green integral operator on C_b(ℝ, X). (8 declarations; Daleckiĭ & Kreĭn 2002; Coppel 1978; Chicone & Latushkin 1999)

**Sources**: [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Palmer 1984](https://doi.org/10.1016/0022-0396(84)90082-2), *Exponential dichotomies and transversal homoclinic points*


### Homological Multilinear Operators, Diagonal Polynomial Bounds, and Mild Flows

`PaperLib.Dynamics.NonautonomousDichotomy.HomologicalEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/HomologicalEquation.lean) · 22 public theorems · 3 definitions · 1,467 lines

This module develops three analytic ingredients for nonautonomous normal forms and smooth linearization of Carathéodory systems with invertible whole-line evolution families:

1. Smoothness, Fréchet derivative, and uniform iterated derivative bounds for homogeneous diagonal continuous multilinear polynomials `y ↦ M (fun _ ↦ y)`.
2. Pullback homological multilinear kernels `normFormHomKernel`, reference-frame primitives `normFormHomPrimitive`, and improper Bochner integral operators `normFormHomOp`, together with their analytic regularity and uniform norm bounds under exponential block nonresonance.
3. Radial cutoffs preserving exponential Carathéodory regularity, Carathéodory composition measurability, Gronwall uniqueness, and global existence of Lipschitz mild Carathéodory flows.

**Main declarations**

- `Dynamics.contDiff_multilinear_diag`, `Dynamics.fderiv_multilinear_diag`, `Dynamics.norm_iteratedFDeriv_multilinear_diag_le`: smoothness, Fréchet derivative, and uniform iterated derivative bounds for diagonal continuous multilinear polynomials `y ↦ M (fun _ ↦ y)`.
- `Dynamics.normFormHomKernel`, `Dynamics.normFormHomPrimitive`, `Dynamics.normFormHomOp`: pullback multilinear kernel, reference-frame primitive, and homological operator `H_{i, α}(t)`.
- `Dynamics.sum_normFormHomKernel_apply`: resolution-of-identity summation identity.
- `Dynamics.aestronglyMeasurable_normFormHomKernel`, `Dynamics.locallyIntegrable_normFormHomKernel`, `Dynamics.normFormHomOp_analytic_properties`: measurability, local integrability, exponential improper Bochner integrability, continuity, uniform norm bound, absolute continuity, and a.e. differentiability of the homological operator and its primitive under Sacker–Sell block nonresonance.
- `Dynamics.norm_evol_bounded_on_Icc`, `Dynamics.aestronglyMeasurable_comp_continuous_of_lipschitz`, `Dynamics.memExpCaratheodoryClass_radialCutoff`, `Dynamics.intervalIntegrable_evol_comp_of_lipschitz`, `Dynamics.mild_eqOn_uIcc_of_eq_of_lipschitz`, `Dynamics.exists_isMildCaratheodoryFlow_of_lipschitz`: radial cutoffs, Carathéodory measurability, mild-solution uniqueness, and global mild flows for uniformly Lipschitz perturbations.

**Literature-linked results**

- *theorem, close match* — Proves resolution-of-identity splitting, exponential Bochner integrability, and homological differential identities for multilinear normal-form operators. (7 declarations; Siegmund 2002; Sternberg 1957)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Sternberg 1957](https://doi.org/10.2307/2372437), *Local Contractions and a Theorem of Poincare*


### Radial Cutoffs, Contractive Diffeomorphisms, and Taylor Jet Bounds for Normal Forms

`PaperLib.Dynamics.NonautonomousDichotomy.HomologicalMultilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/HomologicalMultilinear.lean) · 28 public theorems · 4 definitions · 1,059 lines

This module builds the radial bump cutoffs, contractive near-identity global $C^\infty$ diffeomorphisms and uniform derivative bounds, Taylor jet vanishing criteria, and quantitative Taylor remainder estimates used in the nonautonomous Sternberg polynomial normal-form reduction (`HomologicalEquation` and `PolynomialNormalForm`).

**Main declarations**

- `Dynamics.normFormRadialBump`: smooth radial cutoff $\chi_\rho : E \to [0, 1]$ on a finite-dimensional real normed space equal to $1$ on `closedBall 0 (ρ / 2)` and $0$ outside `ball 0 ρ`, with derivative scaling bounds `normFormRadialBump_exists_iteratedFDeriv_bound`.
- `Dynamics.normFormNearIdInv`: global $C^\infty$ inverse of a contractive near-identity map $y \mapsto y + \psi(y)$ with $\sup \|D\psi\| \le 1 / 3$, with joint continuity and uniform iterated Fréchet derivative bounds `normFormNearIdInv_exists_iteratedFDeriv_bound`.
- `Dynamics.normFormIteratedFDeriv_eq_zero_of_isLittleO_pow`: $C^k$ jet vanishing criterion from `f =o[𝓝 0] (‖·‖^k)`.
- `Dynamics.normFormTaylorBoundOfJetZero`: quantitative Taylor bound `‖g y‖ ≤ M * ‖y‖ ^ (m + 1)` when all jets up to order `m` vanish at `0`.

**Literature-linked results**

- *theorem, close match* — Establishes C^∞ regularity of near-identity inverses, vanishing of symmetric multilinear jets from little-o bounds, and quantitative Taylor remainder bounds. (5 declarations; Siegmund 2002; Sternberg 1957)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Sternberg 1957](https://doi.org/10.2307/2372437), *Local Contractions and a Theorem of Poincare*


### Quadratic Lyapunov Forms and Hyperbolic Cone Decay

`PaperLib.Dynamics.NonautonomousDichotomy.HyperbolicLyapunovCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/HyperbolicLyapunovCone.lean) · 52 public theorems · 18 definitions · 1,308 lines

This module develops the geometric and analytic Lyapunov-cone machinery for Step 3 of the nonautonomous Sternberg-type smooth linearization theorem (`\label{thm:nonaut-sternberg}`):

- operator-norm continuity of invertible whole-line linear evolution families on finite-dimensional real normed spaces and their uniform exponential dichotomy projections;
- quadratic Lyapunov forms $V_+(t, v)$ and $V_-(t, v)$ built from a Euclidean coordinate equivalence, their uniform quadratic equivalence $c_1 \|v\|^2 \le V_+ + V_- \le c_2 \|v\|^2$, smoothness and uniform derivative bounds, and almost-everywhere time differentiation along mild Carathéodory trajectories;
- global monotonicity of the cone functional $2 V_+ - V_-$ (and symmetrically $2 V_- - V_+$) under small-Lipschitz perturbations, yielding forward/backward cone invariance and exponential decay along trajectories entering the stable/unstable sectors.

**Main declarations**

- `Dynamics.FlatConjLyapEquiv`: Euclidean coordinate equivalence equipped with an invertible exponentially-bounded whole-line evolution family and uniform exponential dichotomy projection.
- `Dynamics.FlatConjLyapEquiv.VPlus`, `Dynamics.FlatConjLyapEquiv.VMinus`: quadratic Lyapunov forms $V_+(t, v)$ and $V_-(t, v)$ with uniform coercivity, smoothness, and derivative bounds.
- `Dynamics.FlatConjLyapEquiv.norm_le_coneDecay_forward`, `Dynamics.FlatConjLyapEquiv.norm_le_coneDecay_backward`: forward and backward sector exponential decay along mild Carathéodory trajectories.

**Literature-linked results**

- *theorem, close match* — Proves norm equivalence, smoothness, orbital derivative bounds, and forward/backward exponential cone decay for quadratic dichotomy Lyapunov forms. (7 declarations; Sternberg 1958; Siegmund 2002; Daleckiĭ & Kreĭn 2002)

**Sources**: [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Sternberg 1958](https://doi.org/10.2307/2372774), *On the Structure of Local Homeomorphisms of Euclidean n-Space, II*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*


### Nonuniform Lyapunov Transformations and Kinematic Similarity

`PaperLib.Dynamics.NonautonomousDichotomy.KinematicSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/KinematicSimilarity.lean) · 83 public theorems · 9 definitions · 949 lines

This module develops nonuniform $(\mu, \varepsilon)$-Lyapunov transformations and kinematic similarity for linear evolution families and nonautonomous linear differential equations $y' = A(t) y$ on real normed and Banach spaces. We prove the three-way equivalence between ODE solution conjugation, propagator intertwining, and the operator Lyapunov differential equation $S'(t) = A(t) S(t) - S(t) B(t)$ without continuity assumptions on the generators, establish shift invariance and quantitative transfer of $(\mathrm{N}\mu, \varepsilon)$-bounded growth and two-sided nonuniform $\mu$-dichotomies under $3\varepsilon < \min\{-(\alpha + \theta), \beta - \nu\}$ (including $P \equiv \mathrm{Id}$ and $P \equiv 0$), deduce spectral invariance under uniform kinematic similarity, and provide `[Nontrivial]` witnesses.

**Main declarations**

- `Dynamics.IsLyapunovTransformWith`, `Dynamics.IsLyapunovTransform`, `Dynamics.IsUniformLyapunovTransform`, `Dynamics.IsKinematicallySimilarWith`, `Dynamics.IsKinematicallySimilar`, `Dynamics.IsUniformlyKinematicallySimilar`: nonuniform $(\mu, \varepsilon)$-Lyapunov transformations and kinematic similarity APIs.
- `Dynamics.IsEvolTrajectory`, `Dynamics.intertwines_iff_maps_trajectories`, `Dynamics.IsLinearODEEvol.hasDerivAt_snd_of_invertible`, `Dynamics.IsLinearODEEvol.isEvolTrajectory_iff_hasDerivAt`, `Dynamics.kinematicSimilarity_ode_tfae`: trajectory characterization, second-variable propagator differentiation without generator continuity, and the three-way ODE / propagator / Lyapunov equation equivalence.
- `Dynamics.IsKinematicallySimilarWith.shifted`, `Dynamics.isKinematicallySimilar_shifted_iff`, `Dynamics.HasNonuniformMuGrowthWith.of_isKinematicallySimilarWith`, `Dynamics.HasNonuniformMuGrowth.of_isKinematicallySimilar`, `Dynamics.hasUniformMuGrowth_iff_of_isUniformlyKinematicallySimilar`: spectral-shift invariance and quantitative bounded-growth transfer.
- `Dynamics.conjProj`, `Dynamics.HasTwoSidedMuDichotomyWith.of_isKinematicallySimilarWith`, `Dynamics.HasTwoSidedMuDichotomyWith.of_three_mul_lt`, `Dynamics.hasTwoSidedMuDichotomyWith_id_of_isKinematicallySimilarWith`, `Dynamics.hasTwoSidedMuDichotomyWith_zero_of_isKinematicallySimilarWith`: conjugated projections and quantitative two-sided dichotomy transfer.
- `Dynamics.HasTwoSidedMuDichotomy.iff_of_isUniformlyKinematicallySimilar`, `Dynamics.HasUniformTwoSidedMuDichotomy.iff_of_isUniformlyKinematicallySimilar`, `Dynamics.HasSlowTwoSidedMuDichotomy.iff_of_isUniformlyKinematicallySimilar`, `Dynamics.twoSidedNonuniformResolvent_eq_of_isUniformlyKinematicallySimilar`, `Dynamics.twoSidedNonuniformSpectrum_eq_of_isUniformlyKinematicallySimilar`, `Dynamics.twoSidedUniformResolvent_eq_of_isUniformlyKinematicallySimilar`, `Dynamics.twoSidedUniformSpectrum_eq_of_isUniformlyKinematicallySimilar`, `Dynamics.slowNonuniformSpectrum_eq_of_isUniformlyKinematicallySimilar`: dichotomy and spectrum invariances under uniform kinematic similarity.
- `Dynamics.expScaleEquiv`, `Dynamics.isKinematicallySimilarWith_expContractionEvol_shifted`, `Dynamics.not_isUniformlyKinematicallySimilar_expContractionEvol_id`: positive and `[Nontrivial]` negative witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes equivalence-relation properties of kinematic similarity, the differential Lyapunov transformation equation for ODE propagators, and invariance of dichotomy spectra. (13 declarations; Coppel 1978; Siegmund 2002; Barreira & Valls 2008)

**Sources**: [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Siegmund 2002](https://doi.org/10.1023/a:1012919512399), *Dichotomy Spectrum for Nonautonomous Differential Equations*


### Linear ODE Propagators, Time Rescaling, and Quadratic Lyapunov Operators

`PaperLib.Dynamics.NonautonomousDichotomy.LinearPropagator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/LinearPropagator.lean) · 30 public theorems · 5 definitions · 938 lines

This module develops the propagator theory of continuous linear nonautonomous differential equations `x' = A(t) x` on Banach and real Hilbert spaces, time-rescaling of propagators along $C^1$ whole-line growth rates, the quadratic Lyapunov operator predicate `HasQuadraticLyapunovOp`, the necessity direction from uniform exponential dichotomy to `HasQuadraticLyapunovOp`, and the polar spectral projection splitting for invertible self-adjoint operators.

**Main declarations**

- `Dynamics.IsLinearODEEvol`, `Dynamics.isLinearODEEvol_def`, `Dynamics.isLinearODEEvol_iff`, `Dynamics.eq_of_isLinearODEEvol`, `Dynamics.IsLinearODEEvol.norm_le_exp`, `Dynamics.IsLinearODEEvol.rescaledWholeLine_exp`, `Dynamics.continuous_rescaledWholeLineGen_exp`, `Dynamics.norm_rescaledWholeLineGen_exp_le`: propagator evolution families for `x' = A(t) x`, uniqueness, Grönwall norm bounds, and time-rescaling along differentiable whole-line growth rates.
- `Dynamics.linearODEEvol`, `Dynamics.linearODEEvol_def`, `Dynamics.linearODEEvol_apply`, `Dynamics.isLinearODEEvol_linearODEEvol`, `Dynamics.IsLinearODEEvol.eq_linearODEEvol`, `Dynamics.IsLinearODEEvol.comp`, `Dynamics.IsLinearODEEvol.comp_symm`, `Dynamics.IsLinearODEEvol.hasDerivAt_snd`, `Dynamics.IsLinearODEEvol.equiv`, `Dynamics.IsLinearODEEvol.isWholeLineEvolutionFamily`: Dyson-series construction of the propagator, cocycle and invertibility laws, second-variable differentiation, and embedding into whole-line evolution families.
- `Dynamics.HasQuadraticLyapunovOp`, `Dynamics.hasQuadraticLyapunovOp_def`, `Dynamics.hasQuadraticLyapunovOp_iff`: quadratic Lyapunov operator families `W : ℝ → H →L[ℝ] H` that are bounded, differentiable, self-adjoint, uniformly invertible, and satisfy `⟪W'(t) x + A(t)^* W(t) x + W(t) A(t) x, x⟫_ℝ ≤ -δ ⟪x, x⟫_ℝ`.
- `Dynamics.hasQuadraticLyapunovOp_of_hasUniformContMuDichotomyOn`: forward implication showing that a uniform exponential dichotomy on `ℝ` yields a quadratic Lyapunov operator family.
- `Dynamics.exists_polar_proj_of_selfAdjoint_isUnit`, `Dynamics.quadForm_sub_ge_of_polar_proj`, `Dynamics.quadForm_sub_le_of_polar_proj`: orthogonal polar spectral projection `Q` of an invertible self-adjoint operator `S` on a real Hilbert space and cross-form coercion bounds.
- `Dynamics.isLinearODEEvol_expContractionEvol`, `Dynamics.not_isLinearODEEvol_zero_zero`, `Dynamics.hasQuadraticLyapunovOp_neg_id`: positive and `[Nontrivial]` negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves existence, uniqueness, Gronwall growth bounds, cocycle invertibility, and second-variable differentiability of linear ODE propagators, plus construction of a quadratic Lyapunov operator from a uniform exponential dichotomy. (9 declarations; Daleckiĭ & Kreĭn 2002; Coppel 1978)

**Sources**: [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*


### Quadratic Lyapunov Operator Characterization of Uniform Exponential Dichotomies

`PaperLib.Dynamics.NonautonomousDichotomy.LyapunovOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/LyapunovOperator.lean) · 4 public theorems · 3 definitions · 1,024 lines

This module proves the sufficiency direction of the Daletskii--Krein quadratic Lyapunov operator criterion on real Hilbert spaces (`HasQuadraticLyapunovOp A` implies a uniform exponential dichotomy on `ℝ`), assembles the full equivalence theorem with `LinearPropagator`, and supplies `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `Dynamics.hasUniformContMuDichotomyOn_of_hasQuadraticLyapunovOp`: converse implication `(ii) → (i)` constructing finite-horizon dichotomy projections via polar projections of `W(±R)` and passing to the uniform norm limit as `R → ∞`.
- `Dynamics.hasUniformContMuDichotomyOn_univ_exp_iff_hasQuadraticLyapunovOp`: full Daletskii--Krein equivalence between admitting a uniform exponential dichotomy on `ℝ` and admitting a quadratic Lyapunov operator family for a continuous bounded generator `A : ℝ → H →L[ℝ] H`.
- `Dynamics.exists_nontrivial_hasQuadraticLyapunovOp`, `Dynamics.not_hasQuadraticLyapunovOp_zero`: `[Nontrivial]` positive and negative witnesses for the equivalence.

**Literature-linked results**

- *theorem, exact match* — Proves the converse and full Daleckiĭ–Kreĭn equivalence between uniform exponential dichotomy on ℝ and existence of a bounded invertible self-adjoint Lyapunov operator with strictly negative orbital derivative. (4 declarations; Daleckiĭ & Kreĭn 2002; Coppel 1978)

**Sources**: [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*


### Lyapunov–Perron Contraction Estimates and Fixed-Point Families

`PaperLib.Dynamics.NonautonomousDichotomy.LyapunovPerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/LyapunovPerron.lean) · 20 public theorems · 4 definitions · 966 lines

This module develops the Lyapunov–Perron contraction estimates for the forward and backward integral operators `lpFwdOp` and `lpBwdOp`, the abstract Neumann-series fixed-point infrastructure `lpSeries_props`, and the resulting forward and backward fixed-point solution families `fwdSol` and `bwdSol` for small continuous operator perturbations of nonuniform exponential dichotomies on measurable upper-set intervals $I \subseteq \mathbb{R}$.

**Main declarations**

- `Dynamics.exp_neg_mul_sub_le_one`, `Dynamics.exp_neg_mul_sub_mono`, `Dynamics.evol_pert_exp_cancel`: elementary exponential kernel bounds and cancellation identities.
- `Dynamics.contEvolBack_apply_evol_proj_eq_zero`, `Dynamics.pert_apply_norm_le`: projection vanishing and pointwise norm bounds on perturbations from `adaptedDichotomyNorm`.
- `Dynamics.adaptedDichotomyNorm_setIntegral_Ioi_bwd_le`, `Dynamics.adaptedDichotomyNorm_setIntegral_Iio_inter_fwd_le`: adapted-norm bounds on forward and backward improper Bochner integrals.
- `Dynamics.lpFwdOp_cont_and_bound`, `Dynamics.lpFwdOp_linear`, `Dynamics.lpBwdOp_cont_and_bound`, `Dynamics.lpBwdOp_linear`: continuity, contraction, and linearity of the Lyapunov–Perron integral operators.
- `Dynamics.lpSeries_props`: abstract Picard-series convergence, uniqueness, and linearity.
- `Dynamics.fwdIter`, `Dynamics.fwdSol`, `Dynamics.fwdSol_props`, `Dynamics.bwdIter`, `Dynamics.bwdSol`, `Dynamics.bwdSol_props`: forward and backward Lyapunov–Perron fixed-point solution families.

**Literature-linked results**

- *theorem, close match* — Proves adapted-norm contraction bounds for forward and backward Lyapunov–Perron operators and convergence, linearity, and exponential decay of the perturbed solution series. (7 declarations; Barreira & Valls 2008; Coppel 1978; Bento & Silva 2009)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Bento & Silva 2009](https://doi.org/10.1016/j.jfa.2009.01.032), *Stable manifolds for nonuniform polynomial dichotomies*


### Module Norm Sequences, Two-Sided Linear Cocycles, and Dichotomy Spectra

`PaperLib.Dynamics.NonautonomousDichotomy.ModuleNormCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/ModuleNormCocycle.lean) · 51 public theorems · 13 definitions · 607 lines

Definite module norms, ambient norm equivalence, automatic equivalence in finite dimensions, `ℤ`-indexed equivalent norm sequences, nonzero scalar multiples of continuous linear equivalences, two-sided discrete linear cocycles, strong exponential dichotomies with respect to norm sequences, and the two-sided exponential dichotomy spectrum.

**Main declarations**

- `Dynamics.ModuleNorm`, `Dynamics.ModuleNorm.ambient`, `Dynamics.ModuleNorm.IsEquivToNorm`, `Dynamics.ModuleNorm.isEquivToNorm_of_finiteDimensional`, `Dynamics.IsEquivNormSeq`: definite module norms, equivalence to the ambient norm, automatic equivalence in finite dimensions, and `ℤ`-indexed norm sequences.
- `Dynamics.scaleCLE`, `Dynamics.intCocycle`: nonzero scalar multiples of continuous linear equivalences and the two-sided discrete cocycle generated by `B : ℤ → (X ≃L[ℝ] X)`.
- `Dynamics.HasSeqExpGrowthWith`, `Dynamics.HasSeqExpGrowth`, `Dynamics.HasSeqStrongExpDichotomyWith`, `Dynamics.HasSeqStrongExpDichotomy`, `Dynamics.seqExpDichotomySpectrum`: bounded exponential growth, two-sided strong exponential dichotomy, and the exponential dichotomy spectrum.

**Literature-linked results**

- *theorem, close match* — Proves automatic equivalence of module norms on finite-dimensional spaces, cocycle and projection intertwining identities, and basic properties of the norm-sequence dichotomy spectrum. (7 declarations; Dragičević, Zhang & Zhang 2018; Barreira & Valls 2008)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Dragičević, Zhang & Zhang 2018](https://doi.org/10.1007/s00209-018-2134-x), *Smooth linearization of nonautonomous difference equations with a nonuniform dichotomy*


### Dynamical Subspaces, Nonuniform Dichotomy Spectral Decomposition, and Product Spectra

`PaperLib.Dynamics.NonautonomousDichotomy.NonuniformSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/NonuniformSpectrum.lean) · 43 public theorems · 5 definitions · 1,283 lines

Flags: 1 formalization caveat

Dynamical stable/unstable subspaces, resolvent projection uniqueness and local constancy, compact-interval spectral decomposition in finite dimensions, and direct-product spectral calculus for two-sided nonuniform $\mu$-dichotomies of invertible whole-line evolution families.

**Main declarations**

- `Dynamics.nonuniformStableSubspace`, `Dynamics.nonuniformUnstableSubspace`, `Dynamics.nonuniformStableSubspace_mono`, `Dynamics.nonuniformUnstableSubspace_anti`, `Dynamics.nonuniformStableSubspace_eq_range_proj`, `Dynamics.nonuniformUnstableSubspace_eq_ker_proj`, `Dynamics.twoSidedDichotomyProj_eq_of_dichotomy`, `Dynamics.nonuniformResolventProj`, `Dynamics.nonuniformResolventProj_spec`, `Dynamics.nonuniformResolventProj_eq_of_dichotomy`, `Dynamics.HasTwoSidedMuDichotomyWith.shifted_of_abs_sub_lt`, `Dynamics.isOpen_twoSidedNonuniformResolvent`, `Dynamics.isClosed_twoSidedNonuniformSpectrum`, `Dynamics.hasTwoSidedMuDichotomyWith_id_of_gt`, `Dynamics.hasTwoSidedMuDichotomyWith_zero_of_lt`, `Dynamics.twoSidedNonuniformSpectrum_subset_Icc`, `Dynamics.isCompact_twoSidedNonuniformSpectrum`, `Dynamics.nonuniformResolventProj_eq_of_Icc_subset_resolvent`, `Dynamics.nonuniformResolventProj_eq_zero_of_Iic_subset_resolvent`, `Dynamics.nonuniformResolventProj_eq_id_of_Ici_subset_resolvent`, `Dynamics.nonuniformResolventProj_eq_zero_of_lt_first`, `Dynamics.nonuniformResolventProj_eq_id_of_last_lt`, `Dynamics.nonuniformStableFinrank`, `Dynamics.monotone_nonuniformStableFinrank`, `Dynamics.Icc_subset_twoSidedNonuniformResolvent_of_finrank_eq`, `Dynamics.exists_twoSidedNonuniformSpectrum_decomposition`, `Dynamics.nonuniformResolventProj_ne_zero_and_ne_id_on_bounded_gap`.
- `Dynamics.prodEvol`, `Dynamics.IsInvertibleWholeLineEvol.prodEvol`, `Dynamics.shiftedEvol_prodEvol`, `Dynamics.HasTwoSidedMuDichotomyWith.prodEvol`, `Dynamics.hasTwoSidedMuDichotomy_prodEvol_of_compatible`, `Dynamics.hasTwoSidedMuDichotomy_prodEvol_of_eq_nonunif`, `Dynamics.HasTwoSidedMuDichotomyWith.of_prodEvol`, `Dynamics.twoSidedNonuniformSpectrum_union_subset_prodEvol`, `Dynamics.twoSidedUniformSpectrum_prodEvol`, `Dynamics.exists_strict_subset_twoSidedNonuniformSpectrum_prodEvol`, `Dynamics.twoSidedNonuniformSpectrum_expContractionEvol`.

**Literature-linked results**

- *theorem, close match* — Proves compactness and finite-dimensional spectral interval decomposition for two-sided nonuniform μ-dichotomy spectra, together with exact product-spectrum equality in the uniform case and strict inclusion witnesses in the nonuniform case. (10 declarations; Sacker & Sell 1978; Siegmund 2002; Barreira & Valls 2008)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Sacker & Sell 1978](https://doi.org/10.1016/0022-0396(78)90057-8), *A spectral theory for linear differential systems*; [Siegmund 2002](https://doi.org/10.1023/a:1012919512399), *Dichotomy Spectrum for Nonautonomous Differential Equations*


### Auxiliary Multilinear Calculus and AC Helpers for Normal Forms

`PaperLib.Dynamics.NonautonomousDichotomy.NormalFormHelpers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/NormalFormHelpers.lean) · 10 public theorems · 0 definitions · 1,091 lines

This module provides diagonal multilinear calculus lemmas, joint continuity of Fréchet derivatives along continuous curves, and a local `δ`-controlled absolute continuity criterion for Step 2 of the nonautonomous Sternberg smooth linearization theorem (`NormalFormStep`).

**Main declarations**

- `Dynamics.iteratedFDeriv_const_multilinear_diag_self`, `Dynamics.iteratedFDeriv_const_multilinear_diag_of_ne`: Taylor jets of constant diagonal multilinear polynomials at `0`.
- `Dynamics.hasDerivAt_multilinear_diag_comp`: product-rule differentiation of `s ↦ P s (w s, ..., w s)`.
- `Dynamics.continuous_multilinear_diag_uncurry`, `Dynamics.continuous_multilinear_eval_pair`, `Dynamics.continuous_fderiv_multilinear_diag_comp`: joint continuity helpers for Carathéodory measurability.
- `Dynamics.absolutelyContinuousOnInterval_of_dist_le_add`, `Dynamics.absolutelyContinuousOnInterval_finset_sum`: local `δ`-controlled AC comparison criterion and finite-sum AC preservation.
- `Dynamics.normalForm_step_gnew_mem`: regularity, Taylor jet vanishing, and global Lipschitz preservation for the single-step conjugated perturbation `g_new`.

**Literature-linked results**

- *theorem, close match* — Establishes multilinear jet differentiation, joint continuity, local absolute continuity criteria, and Carathéodory class membership of the transformed remainder in a normal-form step. (6 declarations; Siegmund 2002; Sternberg 1957)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Sternberg 1957](https://doi.org/10.2307/2372437), *Local Contractions and a Theorem of Poincare*


### Single-Step Nonautonomous Polynomial Normal-Form Elimination

`PaperLib.Dynamics.NonautonomousDichotomy.NormalFormStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/NormalFormStep.lean) · 1 public theorems · 0 definitions · 1,139 lines

This module establishes the single-step homological normal-form reduction `Dynamics.exists_normalForm_step` for Step 2 of the nonautonomous Sternberg smooth linearization theorem (`\label{thm:nonaut-sternberg}`), eliminating the homogeneous Taylor jet of degree `m` (`2 ≤ m`, `m + 1 ≤ r`) at the origin without loss of spatial derivatives.

**Main declarations**

- `Dynamics.exists_normalForm_step`: single-step smooth homological conjugation eliminating the homogeneous Taylor jet of degree `m` (`2 ≤ m`, `m + 1 ≤ r`) at the origin while preserving `MemExpCaratheodoryClass r`, global Lipschitz regularity, and `AreLocallyContDiffEquivFlows ℓ` for all `ℓ : ℕ`.

**Literature-linked results**

- *theorem, close match* — Proves the single-degree nonautonomous normal-form conjugation step eliminating a nonresonant homogeneous Taylor jet of degree m. (1 declaration; Siegmund 2002; Sternberg 1957)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Sternberg 1957](https://doi.org/10.2307/2372437), *Local Contractions and a Theorem of Poincare*


### Dichotomy Tube Bridge and Nonautonomous Polynomial Normal-Form Reduction

`PaperLib.Dynamics.NonautonomousDichotomy.PolynomialNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/PolynomialNormalForm.lean) · 10 public theorems · 1 definitions · 389 lines

This module implements Step 1 (hyperbolic tube-to-endpoint bridge and spectral localization) and Step 2 (nonresonant polynomial normal-form reduction up to order `k` without loss of spatial derivatives) for the nonautonomous Sternberg smooth linearization theorem (`\label{thm:nonaut-sternberg}`).

**Main declarations**

- `Dynamics.AreLocallyContDiffEquiv.areStrongLinearLocallyContDiffEquiv_of_dichotomy`: Dichotomy tube-to-endpoint bridge: when `0 ∉ uniformDichotomySpectrum univ T Real.exp`, any tube local $C^\ell$-equivalence `AreLocallyContDiffEquiv ℓ T U` upgrades to `AreStrongLinearLocallyContDiffEquiv ℓ T U`.
- `Dynamics.NonautSternbergNonresonant`, `Dynamics.nonautSternbergNonresonant_def`, `Dynamics.nonautSternbergNonresonant_iff`: multi-index nonresonance predicate `[a_i, b_i] ∩ [⟨a, q⟩, ⟨b, q⟩] = ∅` for `i : Fin n` and `q : Fin n → ℕ` (`2 ≤ ∑ j, q j ≤ k`).
- `Dynamics.exists_polynomialNormalForm_reduction`: full Step 1 + Step 2 reduction producing a globally Lipschitz $k$-flat Carathéodory perturbation `f_hat ∈ MemExpCaratheodoryClass (k + 2)` whose mild flow is locally $C^\ell$-equivalent to the original flow `U` for all `ℓ`.

**Literature-linked results**

- *theorem, close match* — Proves polynomial normal-form reduction to arbitrary flatness order under spectral nonresonance, together with automatic nonresonance for single-band contractions/expansions. (5 declarations; Siegmund 2002; Sternberg 1957; Sternberg 1958)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Arnold 1989](https://doi.org/10.1007/978-1-4757-2063-1), *Mathematical Methods of Classical Mechanics*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Sternberg 1957](https://doi.org/10.2307/2372437), *Local Contractions and a Theorem of Poincare*; [Sacker & Sell 1978](https://doi.org/10.1016/0022-0396(78)90057-8), *A spectral theory for linear differential systems*; [Sternberg 1958](https://doi.org/10.2307/2372774), *On the Structure of Local Homeomorphisms of Euclidean n-Space, II*


### Pseudo-Hyperbolic and Non-Uniformly Pseudo-Hyperbolic Unstable Fixed Points

`PaperLib.Dynamics.NonautonomousDichotomy.PseudoHyperbolicSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/PseudoHyperbolicSaddle.lean) · 57 public theorems · 10 definitions · 1,027 lines

Foundational theory of direct-sum splitting projections, adapted max-norms, orthogonal splitting norm equivalence, $(\mu, \lambda, \epsilon)$-pseudo-hyperbolicity, nonautonomous orbits, and non-uniformly pseudo-hyperbolic (NPH) unstable fixed points (Mușat and Boumal, 2026).

**Main declarations**

- `Submodule.subtypeNormSeminorm`, `Submodule.subtypeNormSeminorm_def`, `Submodule.subtypeNormSeminorm_apply`, `Submodule.subtypeNormSeminorm_pos_of_ne_zero`: restriction of the ambient norm seminorm to a real submodule.
- `Dynamics.complProjCs`, `Dynamics.complProjU`, `Dynamics.complProjCs_add_complProjU`, `Dynamics.complProjCs_of_mem_left`, `Dynamics.complProjU_of_mem_left`, `Dynamics.complProjCs_of_mem_right`, `Dynamics.complProjU_of_mem_right`, `Dynamics.complProj_unique`: complementary linear projections onto center-stable and unstable subspaces.
- `Dynamics.splitMaxNorm`, `Dynamics.splitMaxNorm_def`, `Dynamics.splitMaxNorm_nonneg`, `Dynamics.splitMaxNorm_smul`, `Dynamics.splitMaxNorm_add_le`, `Dynamics.splitMaxNorm_eq_zero_iff`, `Dynamics.splitMaxNorm_of_mem_left`, `Dynamics.splitMaxNorm_of_mem_right`: direct-sum max-seminorm and its norm properties.
- `Dynamics.splitMaxNorm_le_norm`, `Dynamics.norm_le_sqrt_two_mul_splitMaxNorm`, `Dynamics.norm_equivalent_orthogonal_split`, `Dynamics.exists_splitMaxNorm_eq_norm_witness`, `Dynamics.exists_norm_eq_sqrt_two_mul_splitMaxNorm_witness`: two-sided equivalence $\|w\|_{\max} \le \|w\| \le \sqrt{2}\|w\|_{\max}$ for orthogonal splittings and sharpness witnesses on $\mathbb{R}^2$.
- `Dynamics.IsPseudoHyperbolicOn`, `Dynamics.isPseudoHyperbolicOn_def`, `Dynamics.isPseudoHyperbolicOn_iff`, `Dynamics.IsPseudoHyperbolicOn.mono_set`, `Dynamics.IsPseudoHyperbolicOn.mono_eps`, `Dynamics.IsPseudoHyperbolicOn.injective_on_unstable`, `Dynamics.exists_isPseudoHyperbolicOn_fin_two`, `Dynamics.not_isPseudoHyperbolicOn_half_smul_fin_two`: $(\mu, \lambda, \epsilon)$-pseudo- hyperbolicity on an open neighborhood of the origin, monotonicity, unstable-subspace injectivity, and planar positive/negative witnesses.
- `Dynamics.nonautOrbit`, `Dynamics.nonautOrbit_zero`, `Dynamics.nonautOrbit_succ`, `Dynamics.nonautOrbit_add`, `Dynamics.IsNPHUnstableOrigin`, `Dynamics.shiftDynSystem`, `Dynamics.IsNPHUnstableFixedPoint`, `Dynamics.isNPHUnstableFixedPoint_zero_iff`, `Dynamics.IsNPHUnstableFixedPoint.shiftTime`, `Dynamics.IsNPHUnstableFixedPoint.congr_eventually`, `Dynamics.isNPHUnstableFixedPoint_harmonic_fin_two`, `Dynamics.not_isNPHUnstableFixedPoint_half_fin_two`: nonautonomous trajectories, NPH unstable origins and fixed points, time-shift and eventual-agreement invariance, and planar witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes orthogonal norm equivalence for split max-norms, unstable-cone expansion and injectivity under pseudo-hyperbolicity, time-shift invariance, and harmonic non-uniformly unstable saddle witnesses. (9 declarations; Shub 1987; Lee, Panageas, Piliouras et al. 2019)

**Sources**: [Shub 1987](https://doi.org/10.1007/978-1-4757-1947-5), *Global Stability of Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Lee, Panageas, Piliouras et al. 2019](https://doi.org/10.1007/s10107-019-01374-3), *First-order methods almost always avoid strict saddle points*


### Metric Dynamical Systems, Nonautonomous Random Cocycles, and Random Norms

`PaperLib.Dynamics.NonautonomousDichotomy.RandomCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/RandomCocycle.lean) · 107 public theorems · 13 definitions · 932 lines

Reusable carrier definitions and foundational lemmas for discrete-time nonautonomous random dynamical systems (NRDS) driven by invertible measure-preserving $\mathbb{Z}$-actions, skew-product shifts, forward-invariant random variables, random norms on normed spaces, and projection norm bounds from subspace unit-sphere separation, proved under standard Lean axioms.

**Main declarations**

- `Dynamics.IsMeasurePreservingZAction`, `Dynamics.IsMetricDynamicalSystem`: invertible measure-preserving $\mathbb{Z}$-actions and metric dynamical systems on probability spaces.
- `Dynamics.IsZActionInvariant`, `Dynamics.zActionRestrict`, `Dynamics.skewShift`, `Dynamics.skewShiftRestrict`: $\theta$-invariant measurable sets, restricted $\mathbb{Z}$-actions, and skew-product shifts $\Theta(\ell, \omega) = (\ell + 1, \theta^1 \omega)$.
- `Dynamics.IsSkewShiftInvariant`, `Dynamics.IsSkewShiftRV`: forward $\Theta$-invariant maps and measurable real-valued forward $\Theta$-invariant random variables with algebraic and transcendental closure properties.
- `Dynamics.IsNRDS`, `Dynamics.IsLinearNRDS`, `Dynamics.isNRDS_of_isLinearNRDS`, `Dynamics.stronglyMeasurable_clm_apply`: strongly measurable nonautonomous random dynamical systems, linear operator cocycles, Borel measurability equivalences on second-countable spaces, and strong measurability of pointwise operator evaluation on arbitrary normed spaces.
- `Dynamics.IsRandomNorm`, `Dynamics.RandomNorm`, `Dynamics.RandomNorm.ofBaseNorm`: random norms on normed spaces equivalent pointwise to the ambient norm, with measurable evaluation along strongly measurable trajectories.
- `Dynamics.norm_proj_le_two_div_sep`: Minh--R\"abinger--Schnaubelt projection norm bound $\|P v\|_{\mathcal{N}} \le \max(1, 2 / c) \|v\|_{\mathcal{N}}$ from unit-sphere separation of complementary subspaces.

**Literature-linked results**

- *theorem, close match* — Proves measurability characterizations for discrete-time random cocycles and random norms on separable Banach spaces, skew-shift invariance equivalences, and projection norm bounds from angular subspace separation. (9 declarations; Arnold 1998; Lian & Lu 2010; Minh, Räbiger & Schnaubelt 1998)

**Sources**: [Arnold 1998](https://doi.org/10.1007/978-3-662-12878-7), *Random Dynamical Systems*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Lian & Lu 2010](https://doi.org/10.1090/s0065-9266-10-00574-0), *Lyapunov exponents and invariant manifolds for random dynamical systems in a Banach space*; [Minh, Räbiger & Schnaubelt 1998](https://doi.org/10.1007/bf01203774), *Exponential stability, exponential expansiveness, and exponential dichotomy of evolution equations on the half-line*


### Sacker–Sell Uniform Dichotomy Spectrum Decomposition and Spectral Projections

`PaperLib.Dynamics.NonautonomousDichotomy.SackerSell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/SackerSell.lean) · 55 public theorems · 6 definitions · 1,437 lines

Flags: 1 formalization caveat

This module develops invertible whole-line linear evolution families on normed spaces, proves the Sacker–Sell spectral decomposition theorem for the uniform exponential dichotomy spectrum on finite-dimensional real normed spaces, and constructs the canonical invariant spectral subbundle projections with sharp exponential block growth bounds.

**Main declarations**

- `Dynamics.IsInvertibleWholeLineEvol`: invertible continuous-time whole-line evolution families satisfying $T(t, t) = \mathrm{Id}$, $T(t, s) \circ T(s, r) = T(t, r)$ for all $t, s, r \in \mathbb{R}$, and strong continuity $t \mapsto T(t, s) v$, with `Dynamics.IsInvertibleWholeLineEvol.isWholeLineEvolutionFamily`, `Dynamics.IsInvertibleWholeLineEvol.comp_symm`, `Dynamics.IsInvertibleWholeLineEvol.bijective`, `Dynamics.IsInvertibleWholeLineEvol.contEvolBack_eq`, `Dynamics.IsInvertibleWholeLineEvol.shifted`, and `Dynamics.IsInvertibleWholeLineEvol.rescaled`.
- `Dynamics.uniformDichotomySpectrum_subset_Icc`, `Dynamics.isClosed_uniformDichotomySpectrum`, `Dynamics.isCompact_uniformDichotomySpectrum`: boundedness, closedness, and compactness of the uniform exponential dichotomy spectrum under exponential growth bounds.
- `Dynamics.stableSubspace`, `Dynamics.unstableSubspace`, `Dynamics.stableSubspace_eq_range_proj`, `Dynamics.unstableSubspace_eq_ker_proj`, `Dynamics.dichotomyProj_eq_of_dichotomy`, `Dynamics.finrank_range_dichotomyProj_eq`, `Dynamics.resolventProj`: dynamical characterization of stable/unstable subspaces, uniqueness and local constancy of dichotomy projections, and time-invariance of the stable dimension.
- `Dynamics.stableFinrank`, `Dynamics.monotone_stableFinrank`, `Dynamics.Icc_subset_compl_of_finrank_eq`: monotonicity of the stable dimension and gap filling on the resolvent set.
- `Dynamics.exists_sackerSell_decomposition`: Sacker–Sell spectral decomposition of the uniform exponential dichotomy spectrum into $1 \le n \le \dim E$ disjoint compact intervals $[a_1, b_1] \cup \cdots \cup [a_n, b_n] \subseteq [-a, a]$.
- `Dynamics.exists_sackerSell_spectralProjections`: canonical invariant bounded spectral subbundle projections $Q_i(t)$ summing to $\mathrm{Id}$ with pairwise orthogonality and sharp exponential growth bounds on each spectral block.
- `Dynamics.uniformDichotomySpectrum_expContractionEvol`, `Dynamics.diagEvol`, `Dynamics.uniformDichotomySpectrum_diagEvol_neg_one_two`: concrete `[Nontrivial]` witnesses showing spectra $\{-1\}$ on $\mathbb{R}$ and $\{-1, 2\}$ on $\mathbb{R} \times \mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves the Sacker–Sell–Siegmund spectral theorem: compactness of the uniform dichotomy spectrum under bounded growth and decomposition into at most dim X compact spectral intervals with invariant spectral projections. (12 declarations; Sacker & Sell 1978; Siegmund 2002)

**Sources**: [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Sacker & Sell 1978](https://doi.org/10.1016/0022-0396(78)90057-8), *A spectral theory for linear differential systems*; [Siegmund 2002](https://doi.org/10.1023/a:1012919512399), *Dichotomy Spectrum for Nonautonomous Differential Equations*


### Bohl Exponents, Scalar Propagators, and Half-Line Exponential Dichotomy Spectra

`PaperLib.Dynamics.NonautonomousDichotomy.ScalarBohlSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/ScalarBohlSpectrum.lean) · 103 public theorems · 12 definitions · 1,451 lines

This module develops the one-dimensional Bohl exponent theory and dichotomy spectrum for bounded continuous scalar linear differential equations `x'(t) = f(t) x(t)` on `[0, \infty)`:

1. Time averages `Dynamics.timeAverage`, the Bohl tail filter `Dynamics.bohlFilter`, upper and lower Bohl exponents `Dynamics.bohlUpper`, `Dynamics.bohlLower`, upper and lower Lyapunov exponents `Dynamics.lyapunovUpper`, `Dynamics.lyapunovLower`, ordering inequalities, monotonicity, shift invariance, negation/additive-constant laws, periodic averaging limits via `ODE.periodicAverage`, and sharp threshold equivalences.
2. Scalar propagators `Dynamics.scalarPropagator` (cocycle law, inversion, time-average exponential formula, one-sided derivatives, and ODE uniqueness via `TauCeti.eq_exp_integral_smul_of_hasDerivWithinAt_smul`), half-line forward and backward scalar exponential dichotomies `Dynamics.HasForwardScalarExpDichotomy`, `Dynamics.HasBackwardScalarExpDichotomy`, their mutual exclusivity, `Dynamics.HasScalarExpDichotomy`, the scalar dichotomy spectrum `Dynamics.scalarDichotomySpectrum`, and equivalence with `Dynamics.HasUniformContMuDichotomyOn` and `Dynamics.uniformDichotomySpectrum` for `Dynamics.scalarEvolOp`.
3. The Bohl spectrum theorem identifying `Dynamics.scalarDichotomySpectrum` with the compact interval `[bohlLower f, bohlUpper f]`, exponential decay when `bohlUpper f < 0`, and exponential growth of nontrivial solutions when `0 < bohlLower f`.

**Main declarations**

- `Dynamics.timeAverage`, `Dynamics.timeAverage_mono`, `Dynamics.timeAverage_shift`, `Dynamics.bohlFilter`, `Dynamics.bohlUpper`, `Dynamics.bohlLower`, `Dynamics.lyapunovUpper`, `Dynamics.lyapunovLower`
- `Dynamics.bohlLower_le_lyapunovLower`, `Dynamics.lyapunovLower_le_lyapunovUpper`, `Dynamics.lyapunovUpper_le_bohlUpper`, `Dynamics.bohlLower_le_bohlUpper`
- `Dynamics.bohlUpper_mono`, `Dynamics.bohlLower_mono`, `Dynamics.lyapunovUpper_mono`, `Dynamics.lyapunovLower_mono`
- `Dynamics.bohlUpper_shift`, `Dynamics.bohlLower_shift`, `Dynamics.lyapunovUpper_shift`, `Dynamics.lyapunovLower_shift`
- `Dynamics.bohlUpper_add_const`, `Dynamics.bohlLower_add_const`, `Dynamics.bohlUpper_neg`, `Dynamics.bohlLower_neg`, `Dynamics.lyapunovUpper_add_const`, `Dynamics.lyapunovLower_add_const`, `Dynamics.lyapunovUpper_neg`, `Dynamics.lyapunovLower_neg`
- `Dynamics.tendsto_timeAverage_periodic`, `Dynamics.bohlUpper_periodic`, `Dynamics.bohlLower_periodic`, `Dynamics.lyapunovUpper_periodic`, `Dynamics.lyapunovLower_periodic`
- `Dynamics.bohlUpper_lt_iff`, `Dynamics.lt_bohlLower_iff`
- `Dynamics.scalarPropagator`, `Dynamics.scalarPropagator_mul`, `Dynamics.eq_scalarPropagator_mul_of_hasDerivWithinAt`
- `Dynamics.HasForwardScalarExpDichotomy`, `Dynamics.HasBackwardScalarExpDichotomy`, `Dynamics.not_hasForwardScalarExpDichotomy_and_hasBackwardScalarExpDichotomy`, `Dynamics.HasScalarExpDichotomy`, `Dynamics.scalarDichotomySpectrum`, `Dynamics.scalarEvolOp`
- `Dynamics.hasScalarExpDichotomy_iff_hasUniformContMuDichotomyOn`, `Dynamics.scalarDichotomySpectrum_eq_uniformDichotomySpectrum`
- `Dynamics.hasForwardScalarExpDichotomy_iff`, `Dynamics.hasBackwardScalarExpDichotomy_iff`, `Dynamics.scalarDichotomySpectrum_eq_Icc`, `Dynamics.hasScalarExpDichotomy_zero_iff`
- `Dynamics.exists_exp_decay_of_bohlUpper_neg`, `Dynamics.tendsto_zero_of_bohlUpper_neg`, `Dynamics.exists_exp_growth_of_bohlLower_pos`, `Dynamics.tendsto_atTop_abs_of_bohlLower_pos`

**Literature-linked results**

- *theorem, exact match* — Proves the ordering β⁻ ≤ λ⁻ ≤ λ⁺ ≤ β⁺ between Bohl and Lyapunov exponents, periodic-averaging formulas, and the Bohl spectrum theorem identifying the scalar dichotomy spectrum with [β⁻(f), β⁺(f)]. (10 declarations; Bohl 1914; Daleckiĭ & Kreĭn 2002; Sacker & Sell 1978)

**Sources**: [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Bohl 1914](https://doi.org/10.1515/crll.1914.144.284), *Über Differentialungleichungen*; [Sacker & Sell 1978](https://doi.org/10.1016/0022-0396(78)90057-8), *A spectral theory for linear differential systems*


### Variation of Constants and Half-Line Coppel Admissibility

`PaperLib.Dynamics.NonautonomousDichotomy.ScalarCoppelAdmissibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/ScalarCoppelAdmissibility.lean) · 14 public theorems · 1 definitions · 1,215 lines

This module develops the variation-of-constants theory, tail-to-half-line dichotomy extension, and the half-line Coppel admissibility characterization for bounded continuous scalar linear differential equations `x'(t) = f(t) x(t)` on `[0, \infty)`:

1. Variation-of-constants solution `Dynamics.inhomogSol`, half-line differentiability `Dynamics.hasDerivWithinAt_inhomogSol`, solution uniqueness `Dynamics.eq_inhomogSol_of_hasDerivWithinAt`, and tail-to-half-line dichotomy extension lemmas `Dynamics.hasForwardScalarExpDichotomy_of_tail` and `Dynamics.hasBackwardScalarExpDichotomy_of_tail`.
2. Half-line Coppel admissibility theorem equating `HasScalarExpDichotomy f 0` with bounded solvability of `x' = f(t) x + v(t)` for all bounded continuous `v`, bounded solvability for `v ≡ 1`, and bounded solvability for some bounded continuous `v` with `0 < liminf_{t → ∞} |v(t)|`, together with the sharp sign characterizations for `bohlUpper f < 0` and `0 < bohlLower f`.

**Main declarations**

- `Dynamics.inhomogSol`, `Dynamics.inhomogSol_eq_sub`, `Dynamics.hasDerivWithinAt_inhomogSol`, `Dynamics.eq_inhomogSol_of_hasDerivWithinAt`, `Dynamics.hasDerivWithinAt_iff_eq_inhomogSol`
- `Dynamics.hasForwardScalarExpDichotomy_of_tail`, `Dynamics.hasBackwardScalarExpDichotomy_of_tail`
- `Dynamics.hasScalarExpDichotomy_zero_iff_forall_bounded_inhomog`, `Dynamics.bohlUpper_neg_iff_forall_inhomog_bounded`, `Dynamics.bohlLower_pos_iff_existsUnique_bounded_inhomog`, `Dynamics.hasScalarExpDichotomy_zero_iff_bounded_one`, `Dynamics.hasScalarExpDichotomy_zero_iff_exists_liminf_pos_bounded`

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of scalar variation-of-constants solutions and the half-line Coppel admissibility equivalences characterizing scalar exponential dichotomy via bounded forced solutions. (10 declarations; Coppel 1978; Daleckiĭ & Kreĭn 2002; Minh, Räbiger & Schnaubelt 1998)

**Sources**: [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Minh, Räbiger & Schnaubelt 1998](https://doi.org/10.1007/bf01203774), *Exponential stability, exponential expansiveness, and exponential dichotomy of evolution equations on the half-line*


### Flat Sector Decomposition for Hyperbolic Carathéodory Perturbations

`PaperLib.Dynamics.NonautonomousDichotomy.SectorDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/SectorDecomposition.lean) · 34 public theorems · 7 definitions · 851 lines

Flags: 1 formalization caveat

This module implements the radial localization and homogeneous degree-$0$ sector decomposition for Step 3 of `\label{thm:nonaut-sternberg}`:

- `Dynamics.FlatConjLyapEquiv.sectorOmega`: the time-dependent homogeneous degree-$0$ sector weight $\Omega(t, z) = \theta(V_-(t, z) / (V_+(t, z) + V_-(t, z)))$ for $z \ne 0$, with uniform-in-time Mihlin-type derivative bounds $\|D_z^m \Omega(t, z)\| \le C_\Omega(m) \|z\|^{-m}$;
- `Dynamics.flatConjRadBump`: smooth radial cutoff $\chi_\rho(z) = \chi_1(\rho^{-1} z)$ supported in $B_\rho(0)$ and equal to $1$ on $\overline{B}_{\rho/2}(0)$;
- `Dynamics.flatConj_contDiff_of_punctured`: smooth extension across the origin for maps that are $C^m$ on $E \setminus \{0\}$ with derivative decay $\|D^j g(z)\| \le C \|z\|^{m + 1 - j}$.

**Public declarations** (extracted from source; the module docstring lists none)

`flatConjThetaSector`, `flatConj_contDiff_of_punctured`, `sectorOmega`, `exists_norm_iteratedFDeriv_sectorOmega_le`, `flatConjUnitBump`, `flatConjRadBump`, `flatConjCutoff`, `FlatConjLyapEquiv.fPlus`, `FlatConjLyapEquiv.fMinus`, `flatConj_exists_cutoff_deriv_bound`, `FlatConjLyapEquiv.exists_sector_decomp_bounds`

**Literature-linked results**

- *theorem, close match* — Proves smooth extension across the origin for flat punctured maps, homogeneous derivative bounds on the sector weight, and decomposition of flat nonlinearities into forward- and backward-decaying sector components. (4 declarations; Sternberg 1958; Siegmund 2002; Rodrigues & Solà-Morales 2004)

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Sternberg 1958](https://doi.org/10.2307/2372774), *On the Structure of Local Homeomorphisms of Euclidean n-Space, II*; [Siegmund 2002](https://doi.org/10.1006/jdeq.2000.4008), *Normal Forms for Nonautonomous Differential Equations*; [Rodrigues & Solà-Morales 2004](https://doi.org/10.1007/s10884-004-6116-9), *Smooth Linearization for a Saddle on Banach Spaces*


### Discrete Maizel–Perron Admissibility and Radial Shift Dichotomy Spectrum

`PaperLib.Dynamics.NonautonomousDichotomy.ShiftDichotomySpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/ShiftDichotomySpectrum.lean) · 3 public theorems · 0 definitions · 713 lines

Discrete Maizel–Perron admissibility theorem equating invertibility of `1 - seqShiftCLE S A hA` on `BoundedSeqSpace S` with two-sided strong exponential dichotomy of `A` with respect to `S`, and identification of the exponential dichotomy spectrum `Σ_{ED, B, S}` with the complexification modulus spectrum `{‖z‖ : z ∈ σ_ℂ(B^*_ℂ)}` (Lemma 2 of Dragičević–Zhang–Zhang, *Math. Z.* 292 (2019), 1175–1193).

**Main declarations**

- `Dynamics.isUnit_one_sub_seqShiftCLE_iff_hasSeqStrongExpDichotomy`: discrete Maizel–Perron admissibility equivalence `IsUnit (1 - A^*) ↔ HasSeqStrongExpDichotomy S A` via the hyperbolic Green's series and discrete Datko–Perron ramp estimates.
- `Dynamics.hasSeqExpGrowth_scaleCLE`, `Dynamics.complexModulusSpectrum_seqShiftCLE`: preservation of bounded exponential growth under nonzero scalar scaling and exact equality `complexModulusSpectrum (seqShiftCLE S B hB : ...) = seqExpDichotomySpectrum S B`.

**Literature-linked results**

- *theorem, exact match* — Proves the discrete Maizel–Perron admissibility theorem on weighted ℓ^∞(ℤ; (X, ‖·‖_n)) spaces and identifies the complexification modulus spectrum of the weighted shift with the two-sided dichotomy spectrum. (3 declarations; Dragičević, Zhang & Zhang 2018; Chicone & Latushkin 1999; Megan, Sasu & Sasu 2003)

**Sources**: [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Daleckiĭ & Kreĭn 2002](https://doi.org/10.1090/mmono/043), *Stability of Solutions of Differential Equations in Banach Space*; [Dragičević, Zhang & Zhang 2018](https://doi.org/10.1007/s00209-018-2134-x), *Smooth linearization of nonautonomous difference equations with a nonuniform dichotomy*; [Megan, Sasu & Sasu 2003](https://doi.org/10.3934/dcds.2003.9.383), *Discrete admissibility and exponential dichotomy for evolution families*


### Rotational Gauge Symmetry of Complexified Shift Spectra

`PaperLib.Dynamics.NonautonomousDichotomy.ShiftRotationalSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/ShiftRotationalSpectrum.lean) · 8 public theorems · 3 definitions · 279 lines

Real-complex resolvent bridge on `TauCeti.Complexification` and unit-circle coordinate gauge symmetry `(U_w z)_n = w^{-n} z_n` establishing rotational invariance of the complexified spectrum of the weighted shift operator `seqShiftCLE S B hB` on `BoundedSeqSpace S`.

**Main declarations**

- `Dynamics.isUnit_complexify_iff`, `Dynamics.ofReal_mem_spectrum_complexify_iff`: real-complex resolvent bridge equating invertibility of `r - T` on a real normed space `Y` with invertibility of `(r : ℂ) - T_ℂ` on `TauCeti.Complexification Y`.
- `Dynamics.zero_notMem_spectrum_complexify_seqShiftCLE`: `0` does not belong to the complexified spectrum of `seqShiftCLE S B hB`.
- `Dynamics.phaseGaugeCLE`, `Dynamics.complexify_seqShiftCLE_comp_phaseGaugeCLE`, `Dynamics.mem_spectrum_complexify_seqShiftCLE_iff_norm`: unit-circle coordinate gauge equivalence `(U_w z)_n = w^{-n} z_n` intertwining `B^*_ℂ` with `w • B^*_ℂ`, and rotational invariance of `spectrum ℂ (seqShiftCLE S B hB : ...).complexify`.

**Literature-linked results**

- *theorem, exact match* — Establishes the real-complex resolvent bridge and rotational gauge invariance of the complexified spectrum of invertible weighted shift operators. (5 declarations; Chicone & Latushkin 1999; Dragičević, Zhang & Zhang 2018)

**Sources**: [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; Rudin 1991, *Functional Analysis*; [Dragičević, Zhang & Zhang 2018](https://doi.org/10.1007/s00209-018-2134-x), *Smooth linearization of nonautonomous difference equations with a nonuniform dichotomy*


### Global Lipschitz Stable Manifolds for Semilinear Evolution Equations

`PaperLib.Dynamics.NonautonomousDichotomy.StableManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/StableManifold.lean) · 24 public theorems · 10 definitions · 1,475 lines

This module develops mild solutions and invariant stable manifolds for semilinear integral evolution equations on real Banach spaces, and proves the global Lipschitz invariant stable manifold theorem under a uniform exponential dichotomy via the Lyapunov–Perron contraction method without requiring joint strong continuity of the evolution family.

**Main declarations**

- `Dynamics.IsBoundedOnIci`, `Dynamics.IsSemilinearMildSolOn`: uniform boundedness and mild solutions on $[t_0, \infty)$ of $u(t) = T(t, s) u(s) + \int_s^t T(t, r) f(r, u(r))\, \mathrm{d}r$.
- `Dynamics.IsInvariantStableManifoldWith`, `Dynamics.IsInvariantStableManifold`: invariant stable manifolds with uniform positive-angle splittings, uniformly Lipschitz graph maps, fiber homeomorphisms, unique bounded mild solutions on fibers, and positive invariance.
- `Dynamics.exists_isInvariantStableManifoldWith_of_uniformExpDichotomy`, `Dynamics.exists_isInvariantStableManifold_of_uniformExpDichotomy`: global Lipschitz invariant stable manifold theorem under a uniform exponential dichotomy with threshold $2 c N \alpha / (\alpha^2 - \nu^2) < 1$ and quantitative exponential contraction along fibers.
- `Dynamics.isSemilinearMildSolOn_rescaledHalfLine_iff`, `Dynamics.isInvariantStableManifoldWith_rescaledHalfLine`: transport of mild solutions and invariant stable manifolds under $C^1$ half-line growth-rate time rescaling.

**Literature-linked results**

- *theorem, close match* — Proves the global Lipschitz stable manifold theorem under a uniform exponential dichotomy via Lyapunov–Perron contraction and transports mild solutions and stable manifolds under C^1 time rescaling. (6 declarations; Barreira & Valls 2008; Henry 1981; Bento & Silva 2009)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Henry 1981](https://doi.org/10.1007/bfb0089647), *Geometric Theory of Semilinear Parabolic Equations*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*; [Bento & Silva 2009](https://doi.org/10.1016/j.jfa.2009.01.032), *Stable manifolds for nonuniform polynomial dichotomies*


### Two-Sided Discrete-Time Nonautonomous Linear Systems and Growth Rates

`PaperLib.Dynamics.NonautonomousDichotomy.TwoSidedDiscrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/TwoSidedDiscrete.lean) · 70 public theorems · 18 definitions · 674 lines

Foundational infrastructure for two-sided discrete-time nonautonomous linear systems $x_{k+1} = A_k x_k$ ($k \in \mathbb{Z}$) on real normed spaces: non-decreasing two-sided discrete growth rates on $\mathbb{Z}$, invertible two-sided discrete evolution families, uniform $\mu$-dichotomies, $\mu$-bounded growth, $(\mu, \gamma)$-weighted systems, and the extended dichotomy spectrum $\Sigma_{\mu\mathrm{D}}(\Phi) \subseteq [-\infty, +\infty]$.

**Main declarations**

- `Dynamics.IsTwoSidedDiscreteGrowthRate`, `Dynamics.symmDiscreteGrowthRate`, `Dynamics.discreteExpZRate`, `Dynamics.not_isTwoSidedDiscreteGrowthRate_const_one`: two-sided non-decreasing discrete growth rates $\mu : \mathbb{Z} \to (0, \infty)$ with $\mu(0) = 1$, $\lim_{k\to+\infty}\mu(k)=+\infty$, and $\lim_{k\to-\infty}\mu(k)=0$.
- `Dynamics.IsInvertibleDiscreteZEvol`, `Dynamics.discreteZEvol`, `Dynamics.IsInvariantZProj`, `Dynamics.scalarDiscreteEquiv`: invertible two-sided discrete evolution families on $\mathbb{Z}$, construction from continuous linear automorphisms $A : \mathbb{Z} \to E \simeq_L[\mathbb{R}] E$, and invariant projections.
- `Dynamics.HasDiscreteZMuDichotomyWith`, `Dynamics.HasDiscreteZMuDichotomy`, `Dynamics.HasDiscreteZMuGrowthWith`, `Dynamics.HasDiscreteZMuGrowth`, `Dynamics.discreteZWeightedEvol`, `Dynamics.HasDiscreteZExtendedDichotomy`, `Dynamics.discreteZResolvent`, `Dynamics.discreteZSpectrum`, `Dynamics.discreteZFiniteResolvent`, `Dynamics.discreteZFiniteSpectrum`: uniform discrete $\mu$-dichotomy, $\mu$-bounded growth, $(\mu,\gamma)$-weighted evolution families, and the extended dichotomy spectrum in $\mathrm{EReal}$.

**Literature-linked results**

- *theorem, close match* — Proves bijectivity and cocycle laws for two-sided discrete evolution operators, projection commutation, and closure under (μ, γ)-weighting. (6 declarations; Kloeden & Rasmussen 2011; Barreira & Valls 2008)

**Sources**: [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Siegmund 2002](https://doi.org/10.1023/a:1012919512399), *Dichotomy Spectrum for Nonautonomous Differential Equations*


### Two-Sided Nonuniform $\mu$-Dichotomies, Growth Rates, and Dichotomy Spectra

`PaperLib.Dynamics.NonautonomousDichotomy.TwoSidedNonuniform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/TwoSidedNonuniform.lean) · 124 public theorems · 19 definitions · 1,042 lines

Two-sided growth rates $\mu : \mathbb{R} \to (0, \infty)$ without continuity assumptions alongside differentiable two-sided growth rates, symmetric half-line extensions and discontinuous separation witnesses, signed two-sided growth weights and ratio powers, two-sided nonuniform, uniform, and slow $\mu$-dichotomies on real normed spaces, $(\mathrm{N}\mu, \varepsilon)$-bounded growth, cocycle and ODE-generator properties of $\mu$-shifted evolution families, two-sided dichotomy spectra and resolvents with time-rescaling invariances, and positive and `[Nontrivial]` negative witnesses.

**Main declarations**

- `Dynamics.IsTwoSidedGrowthRate`, `Dynamics.isTwoSidedGrowthRate_iff_of_strictMono`, `Dynamics.IsDiffTwoSidedGrowthRate`, `Dynamics.IsWholeLineGrowthRate.isTwoSidedGrowthRate`, `Dynamics.IsDiffTwoSidedGrowthRate.isWholeLineGrowthRate`, `Dynamics.symmWholeLineGrowthRate`, `Dynamics.isTwoSidedGrowthRate_symmWholeLineGrowthRate`, `Dynamics.discontTwoSidedGrowthRate`, `Dynamics.isWholeLineGrowthRate_symmWholeLineGrowthRate`, `Dynamics.isWholeLineGrowthRate_symmPoly`, `Dynamics.isTwoSidedGrowthRate_discontTwoSidedGrowthRate`, `Dynamics.not_isWholeLineGrowthRate_discontTwoSidedGrowthRate`, `Dynamics.not_isDiffTwoSidedGrowthRate_discontTwoSidedGrowthRate`.
- `Dynamics.growthWeight`, `Dynamics.growthRatioPower`, `Dynamics.HasTwoSidedMuDichotomyWith`, `Dynamics.HasTwoSidedMuDichotomy`, `Dynamics.HasUniformTwoSidedMuDichotomy`, `Dynamics.HasSlowTwoSidedMuDichotomyWith`, `Dynamics.HasSlowTwoSidedMuDichotomy`, `Dynamics.HasNonuniformMuGrowthWith`, `Dynamics.HasNonuniformMuGrowth`, `Dynamics.HasUniformMuGrowth`.
- `Dynamics.shiftedEvol_eq_smul`, `Dynamics.shiftedEvol_comp`, `Dynamics.shiftedEvol_comp_symm`, `Dynamics.IsInvertibleWholeLineEvol.shifted_mu`, `Dynamics.IsLinearODEEvol.shifted_mu`, `Dynamics.twoSidedNonuniformSpectrum`, `Dynamics.twoSidedNonuniformResolvent`, `Dynamics.twoSidedUniformSpectrum`, `Dynamics.twoSidedUniformResolvent`, `Dynamics.slowNonuniformSpectrum`, `Dynamics.hasTwoSidedMuDichotomyWith_expContractionEvol`, `Dynamics.hasUniformTwoSidedMuDichotomy_expContractionEvol`, `Dynamics.hasNonuniformMuGrowthWith_expContractionEvol`, `Dynamics.not_hasTwoSidedMuDichotomy_id`, `Dynamics.zero_mem_twoSidedNonuniformSpectrum_id`.

**Literature-linked results**

- *theorem, close match* — Establishes hierarchy inclusions among uniform, nonuniform, and slow two-sided μ-dichotomy spectra and proves exact spectral invariance under whole-line time rescaling. (10 declarations; Barreira & Valls 2008; Barreira & Valls 2009; Bento & Silva 2009)

**Sources**: [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Kloeden & Rasmussen 2011](https://doi.org/10.1090/surv/176), *Nonautonomous Dynamical Systems*; [Barreira & Valls 2009](https://doi.org/10.1016/j.na.2009.04.005), *Polynomial growth rates*; [Bento & Silva 2009](https://doi.org/10.1016/j.jfa.2009.01.032), *Stable manifolds for nonuniform polynomial dichotomies*


### Weighted Bounded Sequence Spaces, Spectral Bands, and Nemytskii Shifts

`PaperLib.Dynamics.NonautonomousDichotomy.WeightedShiftSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NonautonomousDichotomy/WeightedShiftSpace.lean) · 48 public theorems · 13 definitions · 807 lines

The Banach space `BoundedSeqSpace S` of two-sided sequences bounded with respect to a sequence of module norms `S : ℤ → ModuleNorm ℝ X`, coordinate fiber embeddings and evaluations, fiber-preserving maps, the weighted linear shift equivalence `seqShiftCLE`, complexification modulus spectra, hyperbolic spectral band decompositions, and `C^1` regularity with global Lipschitz derivative bounds for the perturbed Nemytskii shift `seqNonlinearShift`.

**Main declarations**

- `Dynamics.BoundedSeqSpace`, `Dynamics.seqSingleCLM`, `Dynamics.seqEvalCLM`, `Dynamics.IsSeqFiberPreserving`, `Dynamics.seqShiftCLE`: the Banach space `Y_∞(S)` of `S`-bounded two-sided sequences, fiber inclusion/evaluation, fiber-preserving maps, and the linear shift equivalence `(B^* x)_n = B_{n - 1} x_{n - 1}`.
- `Dynamics.complexModulusSpectrum`, `Dynamics.IsSpectralBandFamily`, `Dynamics.HasSpectralBandGap`, `Dynamics.HasNarrowSpectralBands`, `Dynamics.spectralHolderBound`, `Dynamics.spectralHolderBound_pos`: complexification modulus spectrum, spectral band gap/narrowness predicates, and positivity of the critical Hölder bound.
- `Dynamics.IsSeqC11Perturbation`, `Dynamics.seqNonlinearShift`, `Dynamics.contDiff_seqNonlinearShift`: `C^{1,1}` nonautonomous perturbations and `C^1` regularity and Fréchet derivative bounds of `(F x)_n = B_{n-1} x_{n-1} + f_{n-1}(x_{n-1})`.

**Literature-linked results**

- *theorem, exact match* — Proves positivity of the narrow-band spectral Hölder exponent bound and C^1 regularity and Lipschitz Fréchet derivative bounds of the nonlinear Nemytskii shift operator on BoundedSeqSpace S. (7 declarations; Dragičević, Zhang & Zhang 2018; Zhang & Zhang 2014)

**Sources**: [Chicone & Latushkin 1999](https://doi.org/10.1090/surv/070), *Evolution Semigroups in Dynamical Systems and Differential Equations*; [Barreira & Valls 2008](https://doi.org/10.1007/978-3-540-74775-8), *Stability of Nonautonomous Differential Equations*; [Dragičević, Zhang & Zhang 2018](https://doi.org/10.1007/s00209-018-2134-x), *Smooth linearization of nonautonomous difference equations with a nonuniform dichotomy*; [Zhang & Zhang 2014](https://doi.org/10.1016/j.jde.2014.08.014), *Sharpness for C1 linearization of planar hyperbolic diffeomorphisms*


