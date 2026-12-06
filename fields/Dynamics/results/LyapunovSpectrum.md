# Lyapunov Spectrum

Area `PaperLib.Dynamics.LyapunovSpectrum` of DeepMind's PaperLib: 4 modules, 119 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 34 | Discrete-Time Lyapunov Sequences, Transition Matrices, and Fundamental Systems |
| `Perturbation` | 46 | Perturbations, Spectral Stability, Openness, and Lyapunov Transformations |
| `Spectrum` | 19 | Upper Lyapunov Exponents, Normal Fundamental Systems, and Lyapunov Spectrum |
| `SubspaceAngle` | 20 | Vector-to-Subspace Angles, Condition-Number Distortion, and Limsup Envelopes |

### Discrete-Time Lyapunov Sequences, Transition Matrices, and Fundamental Systems

`PaperLib.Dynamics.LyapunovSpectrum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LyapunovSpectrum/Basic.lean) · 34 public theorems · 9 definitions · 523 lines

Flags: 1 formalization caveat

Foundational theory of discrete-time nonautonomous linear equations $x(n + 1) = A(n)\,x(n)$ ($n \in \mathbb{N}^+$) on $\mathbb{R}^s$ (`EuclideanSpace ℝ (Fin s)`), covering bounded-growth Lyapunov matrix sequences, two-sided transition matrices, solution spaces, and fundamental systems of solutions (FSS). See `PaperLib.Dynamics.LyapunovSpectrum.Spectrum` for upper Lyapunov exponents, sublevel filtrations, normal and incompressible FSS, Gaishun's equivalence and existence theorems, and the well-defined Lyapunov spectrum.

**Main declarations**

- `Dynamics.seqSupNorm`, `Dynamics.IsLyapunovSeq`, `Dynamics.lyapBound`, `Dynamics.norm_le_lyapBound`, `Dynamics.norm_inv_le_lyapBound`, `Dynamics.one_le_lyapBound`: uniform operator-norm bounds for invertible discrete matrix sequences.
- `Dynamics.forwardProd`, `Dynamics.transitionMatrix`, `Dynamics.transitionMatrix_self`, `Dynamics.transitionMatrix_succ_left`, `Dynamics.transitionMatrix_mul`, `Dynamics.transitionMatrix_inv`, `Dynamics.isUnit_transitionMatrix`, `Dynamics.norm_transitionMatrix_le`: two-sided discrete transition matrix $\Phi(n, m)$ and its cocycle, invertibility, and exponential growth estimates.
- `Dynamics.IsLinearDiscreteSol`, `Dynamics.isLinearDiscreteSol_iff_eq_transitionMatrix`, `Dynamics.solOfInit`, `Dynamics.solOfInit_self`, `Dynamics.isLinearDiscreteSol_solOfInit`, `Dynamics.IsFSS`, `Dynamics.isFSS_iff_linearIndependent_at`, `Dynamics.IsFSS.basisAt`: solution space and fundamental systems of solutions.

**Sources**: [Barreira & Pesin 2002](https://doi.org/10.1090/ulect/023), *Lyapunov Exponents and Smooth Ergodic Theory*; [Coppel 1978](https://doi.org/10.1007/bfb0067780), *Dichotomies in Stability Theory*


### Perturbations, Spectral Stability, Openness, and Lyapunov Transformations

`PaperLib.Dynamics.LyapunovSpectrum.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LyapunovSpectrum/Perturbation.lean) · 46 public theorems · 15 definitions · 902 lines

Perturbation theory and coordinate-transformation invariance for discrete-time nonautonomous linear systems $x(n + 1) = A(n)\,x(n)$ on $\mathbb{R}^s$ (`EuclideanSpace ℝ (Fin s)`):

1. **Additive and multiplicative perturbations**: admissible perturbation sets and balls (`Dynamics.IsAdmissibleAddPert`, `Dynamics.IsAdmissibleMultPert`, `Dynamics.addPertBall`, `Dynamics.multPertBall`), spectral neighborhoods (`Dynamics.specNbhd`), additive and multiplicative spectral sets and balls (`Dynamics.addSpectralSet`, `Dynamics.addSpectralBall`, `Dynamics.multSpectralSet`, `Dynamics.multSpectralBall`), quantitative comparison inclusions, and Banach-perturbation admissibility (`Dynamics.isAdmissibleMultPert_of_norm_sub_one_le`).
2. **Spectral stability, openness, and local assignability**: equivalence of additive and multiplicative spectral stability (`Dynamics.IsLyapSpectrumStable`, `Dynamics.isLyapSpectrumStable_iff_mult`) and equivalence of spectral openness and local assignability (`Dynamics.IsLyapSpectrumOpen`, `Dynamics.IsLyapSpectrumLocallyAssignable`, `Dynamics.isLyapSpectrumOpen_iff_locallyAssignable`).
3. **Lyapunov transformations and diagonal witness**: preservation of Lyapunov sequences, transition matrices, solutions, fundamental systems, upper Lyapunov exponents, normality, and the Lyapunov spectrum under Lyapunov coordinate transformations (`Dynamics.lyapTransformSeq`, `Dynamics.lyapSpectrum_lyapTransformSeq`), together with an explicit constant-diagonal spectrum witness (`Dynamics.constDiagSeq`, `Dynamics.lyapSpectrum_constDiagSeq_of_monotone`).

**Main declarations**

- `Dynamics.specNbhd`, `Dynamics.IsAdmissibleAddPert`, `Dynamics.IsAdmissibleMultPert`, `Dynamics.isAdmissibleAddPert_iff_exists_multPert`, `Dynamics.addPertBall`, `Dynamics.multPertBall`, `Dynamics.addSpectralSet`, `Dynamics.addSpectralBall`, `Dynamics.multSpectralSet`, `Dynamics.multSpectralBall`, `Dynamics.bddAbove_norm_of_isAdmissibleAddPert`, `Dynamics.bddAbove_norm_sub_one_of_isAdmissibleMultPert`, `Dynamics.exists_multPert_of_mem_addPertBall`, `Dynamics.exists_addPert_of_mem_multPertBall`, `Dynamics.addSpectralSet_eq_multSpectralSet`, `Dynamics.addSpectralBall_subset_multSpectralBall`, `Dynamics.multSpectralBall_subset_addSpectralBall`, `Dynamics.isAdmissibleMultPert_of_norm_sub_one_le`.
- `Dynamics.IsLyapSpectrumStable`, `Dynamics.isLyapSpectrumStable_iff_mult`, `Dynamics.IsLyapSpectrumOpen`, `Dynamics.IsLyapSpectrumLocallyAssignable`, `Dynamics.isLyapSpectrumOpen_iff_locallyAssignable`, `Dynamics.isLyapSpectrumOpen_iff_add`.
- `Dynamics.lyapTransformSeq`, `Dynamics.isLyapunovSeq_lyapTransformSeq`, `Dynamics.transitionMatrix_lyapTransformSeq`, `Dynamics.isLinearDiscreteSol_lyapTransformSeq`, `Dynamics.isFSS_lyapTransformSeq`, `Dynamics.lyapExp_lyapTransform`, `Dynamics.isNormalFSS_lyapTransformSeq`, `Dynamics.lyapSpectrum_lyapTransformSeq`, `Dynamics.constDiagSeq`, `Dynamics.isLyapunovSeq_constDiagSeq`, `Dynamics.lyapSpectrum_constDiagSeq_of_monotone`.

**Sources**: [Barreira & Pesin 2007](https://doi.org/10.1017/cbo9781107326026), *Nonuniform Hyperbolicity*; [Barreira & Pesin 2002](https://doi.org/10.1090/ulect/023), *Lyapunov Exponents and Smooth Ergodic Theory*


### Upper Lyapunov Exponents, Normal Fundamental Systems, and Lyapunov Spectrum

`PaperLib.Dynamics.LyapunovSpectrum.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LyapunovSpectrum/Spectrum.lean) · 19 public theorems · 6 definitions · 1,011 lines

Flags: 2 formalization caveats

Theory of upper Lyapunov characteristic exponents, sublevel solution filtrations, normal and incompressible fundamental systems of solutions (Gaishun's equivalence and existence theorems), and the well-defined Lyapunov spectrum of discrete-time linear systems $x(n + 1) = A(n)\,x(n)$ on $\mathbb{R}^s$.

**Main declarations**

- `Dynamics.lyapExp`, `Dynamics.lyapExp_def`, `Dynamics.bddAbove_expAvg_of_isLinearDiscreteSol`, `Dynamics.bddBelow_expAvg_of_isLinearDiscreteSol`, `Dynamics.lyapExp_le_log_lyapBound`, `Dynamics.neg_log_lyapBound_le_lyapExp`, `Dynamics.lyapExp_smul_eq`, `Dynamics.lyapExp_add_le`, `Dynamics.lyapExp_add_eq_max_of_ne`, `Dynamics.linearIndependent_of_strictMono_lyapExp`: upper Lyapunov exponents, finite growth bounds, non-cancellation identity, and linear independence of solutions with strictly increasing exponents.
- `Dynamics.lyapSubspace`, `Dynamics.lyapSubspace_def`, `Dynamics.mem_lyapSubspace_iff`: sublevel solution filtration at time `1`.
- `Dynamics.IsNormalFSS`, `Dynamics.isNormalFSS_def`, `Dynamics.isNormalFSS_iff_forall_level`, `Dynamics.exists_isNormalFSS`, `Dynamics.IsIncompressibleFSS`, `Dynamics.isIncompressibleFSS_def`, `Dynamics.isNormalFSS_iff_isIncompressibleFSS`, `Dynamics.isNormalFSS_of_pairwise_ne`: Gaishun's equivalence between normality and incompressibility, existence of normal FSS, and normality of systems with pairwise distinct exponents.
- `Dynamics.lyapSpectrum`, `Dynamics.lyapSpectrum_eq_sort_of_isNormalFSS`, `Dynamics.lyapSpectrum_eq_of_isNormalFSS`: well-definedness and uniqueness of the Lyapunov spectrum across all normal fundamental systems of solutions.

**Sources**: [Barreira & Pesin 2007](https://doi.org/10.1017/cbo9781107326026), *Nonuniform Hyperbolicity*; [Barreira & Pesin 2002](https://doi.org/10.1090/ulect/023), *Lyapunov Exponents and Smooth Ergodic Theory*; [Pesin 1977](https://doi.org/10.1070/rm1977v032n04abeh001639), *Characteristic Lyapunov exponents and smooth ergodic theory*; [Benettin, Galgani, Giorgilli & Strelcyn 1980](https://doi.org/10.1007/bf02128236), *Lyapunov Characteristic Exponents for smooth dynamical systems and for hamiltonian systems; a method for computing all of them. Part 1: Theory*; [Raghunathan 1979](https://doi.org/10.1007/bf02760464), *A proof of Oseledec's multiplicative ergodic theorem*


### Vector-to-Subspace Angles, Condition-Number Distortion, and Limsup Envelopes

`PaperLib.Dynamics.LyapunovSpectrum.SubspaceAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/LyapunovSpectrum/SubspaceAngle.lean) · 20 public theorems · 2 definitions · 700 lines

Flags: 1 formalization caveat

This module develops three foundational tools for Lyapunov spectrum and Oseledets filtration estimates:

1. **Vector-to-subspace angle (`InnerProductGeometry.subspaceAngle`)**: the infimal unoriented angle `sInf { θ | ∃ q ∈ V, q ≠ 0 ∧ θ = angle p q }` between a vector `p` and nonzero vectors in a real inner product submodule `V`, together with its range `[0, π / 2]`, orthogonal-projection `sin`/`cos`/`arcsin` identities, strict positivity outside `V`, and one-dimensional span formulas.
2. **Hyperplane angle distortion and oblique-projection norm (`Matrix.subspaceAngle_map_ge` and `Matrix.norm_obliqueProj_eq_inv_sin_subspaceAngle`)**: quantitative lower bounds on `subspaceAngle (X p) (V.map X)` for nonsingular `X : Matrix (Fin s) (Fin s) ℝ` and hyperplanes `V` via `Matrix.l2CondNumber X` and Jordan's inequality, plus the exact `ℓ₂` operator-norm identity `‖H‖ = (Real.sin (subspaceAngle p V))⁻¹` for oblique projections along `V` onto `p`.
3. **Limsup growth envelopes (`Dynamics.limsupEnvelope`)**: convexity, global Lipschitz continuity, subsequence slope lower bounds, strict monotonicity on `[0, ∞)`, and intermediate-value attainment for `μ ↦ Filter.limsup (fun k : ℕ+ ↦ a k + μ * b k) Filter.atTop` with bounded sequences `a, b : ℕ+ → ℝ`.

**Main declarations**

- `InnerProductGeometry.subspaceAngle`, `InnerProductGeometry.subspaceAngle_def`, `InnerProductGeometry.subspaceAngle_bot`, `InnerProductGeometry.subspaceAngle_nonneg`, `InnerProductGeometry.subspaceAngle_le_pi_div_two`, `InnerProductGeometry.sin_subspaceAngle_eq`, `InnerProductGeometry.cos_subspaceAngle_eq`, `InnerProductGeometry.subspaceAngle_eq_arcsin`, `InnerProductGeometry.subspaceAngle_pos_of_notMem`, `InnerProductGeometry.sin_subspaceAngle_pos_of_notMem`, `InnerProductGeometry.subspaceAngle_span_singleton`, `InnerProductGeometry.cos_subspaceAngle_span_singleton`.
- `Matrix.subspaceAngle_map_ge`, `Matrix.norm_obliqueProj_eq_inv_sin_subspaceAngle`.
- `Dynamics.limsupEnvelope`, `Dynamics.limsupEnvelope_def`, `Dynamics.limsupEnvelope_zero`, `Dynamics.convexOn_limsupEnvelope`, `Dynamics.lipschitzWith_limsupEnvelope`, `Dynamics.limsupEnvelope_sub_ge`, `Dynamics.strictMonoOn_limsupEnvelope_Ici`, `Dynamics.exists_limsupEnvelope_eq`.

**Sources**: [Barreira & Pesin 2002](https://doi.org/10.1090/ulect/023), *Lyapunov Exponents and Smooth Ergodic Theory*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Golub & Kahan 1965](https://doi.org/10.1137/0702016), *Calculating the Singular Values and Pseudo-Inverse of a Matrix*


