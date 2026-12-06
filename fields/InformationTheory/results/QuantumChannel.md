# Quantum Channel

Area `PaperLib.InformationTheory.QuantumChannel` of DeepMind's PaperLib: 38 modules, 2,061 public theorems, 389 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmplitudeDamping` | 14 | Single-Qubit Amplitude Damping Quantum Channel |
| `Basic` | 83 | Operator-Valued Density POVMs, Weak Integrals, Operator Graphs, and Quantum Anticliques |
| `BelavkinFilteringFlow` | 62 | Belavkin Quantum Filtering Flows and Hartree–Lindblad Mean-Field Equations |
| `BkmMetric` | 41 | Bogoliubov–Kubo–Mori Metric and Integral Representation of Quantum Relative Entropy |
| `Channel` | 88 | Finite-Dimensional Quantum Channels, Density Matrices, and Heisenberg Duals |
| `ChannelPreserver` | 11 | Rank-One Uniform-Noise Preservers and Depolarizing Characterizations |
| `Circuit` | 89 | Finite-Register Quantum Circuits and Clean-Ancilla Channel Semantics |
| `CombChoi` | 16 | Sequential Comb Choi Operators and Performance Tensors |
| `Compatibility` | 76 | Compatibility of Quantum Meters, Channels, and Instruments |
| `DataProcessing` | 12 | Hockey–Stick Integral Representation and Quantum Data Processing Inequalities |
| `Defs` | 109 | Finite-Dimensional Quantum Meters, Channels, and Instruments |
| `DiamondNorm` | 50 | Singular-Value Perturbation, Trace-Norm Contractivity, and the Quantum Channel Diamond Norm |
| `ExcitationProjections` | 63 | Multipartite Excitation Projections, Number Operators, and Rank-One Outer Products |
| `Fidelity` | 57 | Uhlmann Fidelity, Bures Distance, Watrous SDP, Joint Concavity, and Channel Monotonicity |
| `GaussianChannel` | 62 | Bosonic Continuous-Variable Gaussian Quantum Channels and Superchannels |
| `GaussianSeparability` | 52 | Partial Transposition, Separability, and Simon's Criterion for Bosonic Gaussian States |
| `GaussianState` | 51 | Bosonic Continuous-Variable Gaussian Quantum States |
| `GeneralizedChannel` | 57 | Generalized Quantum Channels, Stinespring Dilations, and Trace Duality |
| `HermitianPreserving` | 33 | Hermitian-Preserving Maps, HPTP Maps, and CPTP Difference Decompositions |
| `HetGaussianChannel` | 43 | Heterogeneous Bosonic Gaussian Channels and Symplectic Symmetry Covariance |
| `HilbertSchmidt` | 46 | Hilbert–Schmidt Geometry, Trace Norm, Hockey–Stick Divergence, and Trace Contraction |
| `HockeyStickIntegral` | 4 | Frenkel Hockey–Stick Integral Formula for Positive Definite Matrices |
| `HomodyneFiltering` | 42 | Homodyne Quantum Filtering Operators and Mean-Field Lattice Generators |
| `Instrument` | 51 | Quantum Observables (POVMs), Quantum Instruments, and Measurement Compatibility |
| `KrausStinespring` | 22 | Kraus Representations, Stinespring Dilations, and Canonical Quantum Channels |
| `Lindblad` | 42 | Finite-Dimensional GKSL Lindblad Generators and Quantum Dynamical Semigroups |
| `LinkProduct` | 109 | Partial Transpose, Flat Choi Operators, and the Quantum Link Product |
| `MatrixChannel` | 101 | Finite-Dimensional Quantum States and Quantum Channels |
| `MultipartiteCumulant` | 73 | Multipartite Subset Marginals, Two-Site Lifts, Connected Cumulants, and Empirical Marginals |
| `PauliDepolarizing` | 126 | Single-Qubit Pauli Operators, Depolarizing and Dephasing Channels, and Bell States |
| `QuantumUnionBound` | 46 | Sequential Projective Measurements and the Quantum Union Bound |
| `SchmidtRank` | 32 | Bipartite Pure-State Schmidt Rank, Support Projectors, and Tensor-Bond Rank Cut Bounds |
| `SequentialComb` | 34 | Sequential Quantum Combs and Unitary Circuit Chains |
| `SymplecticInfimum` | 10 | Symplectic Quadratic-Form Infimum over Bosonic Gaussian States |
| `SymplecticPhaseSpace` | 96 | Symplectic Phase Space, Passive Unitary Isomorphism, and Pure Gaussian States |
| `Tensor` | 62 | Partial Trace, Kronecker Products, Channel Compatibility, and No-Cloning |
| `UnitalEntropy` | 47 | Unital Quantum Channels, Entropy Monotonicity, and Block-Uniform Dephasing |
| `WeylCovariant` | 49 | Finite Fourier Transform and Weyl–Heisenberg Covariant Instruments |

### Single-Qubit Amplitude Damping Quantum Channel

`PaperLib.InformationTheory.QuantumChannel.AmplitudeDamping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/AmplitudeDamping.lean) · 14 public theorems · 4 definitions · 176 lines

This module formalizes the single-qubit amplitude damping channel `Matrix.amplitudeDampingChannel` on `2 × 2` complex matrices for a damping parameter `γ : ℝ` under standard Lean axioms:

1. **Kraus operators and channel definition** (`Matrix.ampDampK0`, `Matrix.ampDampK1`, `Matrix.ampDampKraus`, `Matrix.amplitudeDampingChannel`): the two-element Kraus representation `K₀(γ) = diag(1, √(1 - γ))` and `K₁(γ) = |0⟩⟨1| √γ`, together with definitional and entrywise simplification lemmas (`ampDampK0_def`, `ampDampK0_apply`, `ampDampK1_def`, `ampDampK1_apply`, `ampDampKraus_def`, `ampDampKraus_apply`, `amplitudeDampingChannel_def`, `amplitudeDampingChannel_apply`).
2. **Channel properties** (`Matrix.ampDampKraus_sum`, `Matrix.isQuantumChannel_amplitudeDampingChannel`, `Matrix.trace_amplitudeDampingChannel`, `Matrix.IsDensityMatrix.amplitudeDampingChannel`, `Matrix.amplitudeDampingChannel_zero`): Kraus completeness `∑ r, K_r(γ)ᴴ K_r(γ) = 1` for `0 ≤ γ ≤ 1`, complete positivity and trace preservation (`IsQuantumChannel`), preservation of density matrices, and reduction to the identity map at `γ = 0`.
3. **Bloch-ball affine contraction** (`Matrix.amplitudeDampingChannel_blochState`): explicit action on `QuantumInformation.blochState r`, sending `(r₀, r₁, r₂) ↦ (√(1 - γ) r₀, √(1 - γ) r₁, γ + (1 - γ) r₂)`.

**Public declarations** (extracted from source; the module docstring lists none)

`ampDampK0`, `ampDampK0_def`, `ampDampK0_apply`, `ampDampK1`, `ampDampK1_def`, `ampDampK1_apply`, `ampDampKraus`, `ampDampKraus_def`, `ampDampKraus_apply`, `amplitudeDampingChannel`, `amplitudeDampingChannel_def`, `amplitudeDampingChannel_apply`, `ampDampKraus_sum`, `isQuantumChannel_amplitudeDampingChannel`, `trace_amplitudeDampingChannel`, `IsDensityMatrix.amplitudeDampingChannel`, `amplitudeDampingChannel_blochState`, `amplitudeDampingChannel_zero`

**Literature-linked results**

- *theorem, exact match* — Kraus operators K_0(γ), K_1(γ) and CPTP map of the single-qubit amplitude damping channel. (4 declarations; Nielsen & Chuang 2010; Holevo 2012)
- *theorem, exact match* — Kraus completeness, CPTP verification, density-matrix preservation, and Bloch-ball contraction toward |0⟩⟨0|. (5 declarations; Nielsen & Chuang 2010; Holevo 2012)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*


### Operator-Valued Density POVMs, Weak Integrals, Operator Graphs, and Quantum Anticliques

`PaperLib.InformationTheory.QuantumChannel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Basic.lean) · 83 public theorems · 11 definitions · 1,482 lines

Flags: 1 formalization caveat

This module develops operator-valued positive operator-valued measure (POVM) densities on arbitrary measure spaces with values in bounded operators on a complex Hilbert space `H`:

1. **Operator-valued POVM densities (`QuantumInfo.OperatorDensityPOVM`)**: measurable families `ω ↦ P ω` of positive bounded operators on `H` integrating weakly to the identity operator `1 : H →L[ℂ] H`, together with automatic polarization and Cauchy–Schwarz integrability of all off-diagonal matrix elements `ω ↦ ⟪ξ, P ω η⟫_ℂ`.
2. **Weak operator integrals (`OperatorDensityPOVM.weakIntegralFun`, `OperatorDensityPOVM.weakIntegral`)**: Riesz-represented bounded operators `∫ ω, f ω P(ω) dν(ω)` for `f ∈ L^∞(ν)`, establishing linearity, positivity, adjoint preservation, unitality, and the contractive norm bound `‖P.weakIntegral f‖ ≤ ‖f‖`.
3. **POVM evaluation (`OperatorDensityPOVM.measure`)**: set-indexed positive contractions `B ↦ ∫_B P(ω) dν(ω)` on all measurable sets (including sets of infinite measure), with unitality `P.measure Set.univ = 1`, finite additivity, and countable additivity in both the weak operator topology and the ultraweak topology.
4. **Non-commutative operator graphs and Knill–Laflamme quantum anticliques**: the norm-closed operator system `P.normOperatorGraph` and ultraweakly closed operator system `P.ultraweakOperatorGraph` generated by `P`, together with `QuantumInfo.IsQuantumAnticlique` and invariance of quantum anticliques under norm and ultraweak closures.

**Main declarations**

- `QuantumInfo.OperatorDensityPOVM`: operator-valued POVM density structure and extensionality.
- `QuantumInfo.OperatorDensityPOVM.integrable_inner`, `QuantumInfo.OperatorDensityPOVM.integral_inner`, `QuantumInfo.OperatorDensityPOVM.integral_norm_inner_le`: off-diagonal integrability and Cauchy–Schwarz variation bounds.
- `QuantumInfo.OperatorDensityPOVM.weakIntegralFun`, `QuantumInfo.OperatorDensityPOVM.weakIntegral`, `QuantumInfo.OperatorDensityPOVM.weakIntegralCLM`: weak operator integration against `L^∞(ν)`.
- `QuantumInfo.OperatorDensityPOVM.measure`, `QuantumInfo.OperatorDensityPOVM.hasSum_wot_measure_iUnion`, `QuantumInfo.OperatorDensityPOVM.hasSum_ultraweak_measure_iUnion`: POVM set evaluation and countable additivity in the weak operator and ultraweak topologies.
- `QuantumInfo.OperatorDensityPOVM.normOperatorGraph`, `QuantumInfo.OperatorDensityPOVM.ultraweakOperatorGraph`: norm-closed and ultraweakly closed operator systems generated by a POVM density.
- `QuantumInfo.compressSubmodule`, `QuantumInfo.IsQuantumAnticlique`, `QuantumInfo.isQuantumAnticlique_iff_exists_scalar`, `QuantumInfo.IsQuantumAnticlique.topologicalClosure`, `QuantumInfo.IsQuantumAnticlique.ultraweakClosure`, `QuantumInfo.exists_operatorDensityPOVM_and_quantumAnticlique`: Knill–Laflamme quantum anticliques, closure-transfer theorems, and concrete Hilbert-space witnesses.

**Literature-linked results**

- *theorem, close match* — Weakly measurable operator-valued POVM densities, Riesz-represented L^∞ weak integrals, and totalized set-valued POVM. (5 declarations; Davies & Lewis 1970; Heinosaari & Ziman 2012; Paulsen 2003)
- *theorem, close match* — Norm- and ultraweakly-closed noncommutative operator graphs of a POVM density and Knill–Laflamme quantum anticliques. (6 declarations; Duan, Severini & Winter 2012; Weaver 2021; Knill, Laflamme & Viola 2000)
- *theorem, close match* — Off-diagonal polarization integrability, contractive weak integration, and countable additivity in WOT and ultraweak topologies. (5 declarations; Davies & Lewis 1970; Paulsen 2003; Heinosaari & Ziman 2012)
- *theorem, close match* — Operator-system structure and invariance of Knill–Laflamme quantum anticliques under norm and ultraweak closures. (8 declarations; Duan, Severini & Winter 2012; Weaver 2021; Knill, Laflamme & Viola 2000)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Davies & Lewis 1970](https://doi.org/10.1007/bf01647093), *An operational approach to quantum probability*; [Duan, Severini & Winter 2012](https://doi.org/10.1109/tit.2012.2221677), *Zero-Error Communication via Quantum Channels, Noncommutative Graphs, and a Quantum Lovász Number*; [Weaver 2021](https://doi.org/10.1007/s12220-020-00578-w), *Quantum Graphs as Quantum Relations*; [Knill, Laflamme & Viola 2000](https://doi.org/10.1103/physrevlett.84.2525), *Theory of Quantum Error Correction for General Noise*


### Belavkin Quantum Filtering Flows and Hartree–Lindblad Mean-Field Equations

`PaperLib.InformationTheory.QuantumChannel.BelavkinFilteringFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/BelavkinFilteringFlow.lean) · 62 public theorems · 13 definitions · 1,132 lines

For finite-dimensional quantum systems on `Matrix κ κ ℂ` and `EuclideanSpace ℂ κ`, this module defines and provides a complete unfolding and regularity API (proved under standard Lean axioms) for:

1. **Multi-channel and single-channel homodyne Belavkin filtering SDEs**: `PaperLib.QuantumInformation.belavkinDrift`, `PaperLib.QuantumInformation.belavkinDriftLinearMap`, `PaperLib.QuantumInformation.IsMultiChannelBelavkinSolution`, and `PaperLib.QuantumInformation.IsBelavkinFilterSolution`, representing $$d\Gamma_t = \bigl(-i[H_t, \Gamma_t] + \mathcal{L}_{\{L_j\}}(\Gamma_t)\bigr)\,dt + \sum_{j \in \iota} \mathcal{M}_{L_j}[\Gamma_t]\,dW_j(t).$$
2. **Deterministic Hartree–Lindblad mean-field ODE**: `PaperLib.QuantumInformation.hartreeLindbladRHS` and `PaperLib.QuantumInformation.IsHartreeLindbladSolution`, representing $$\dot{\eta}_t = -i[H + \mathsf{B}_A(\eta_t), \eta_t] + \mathcal{D}_L(\eta_t).$$
3. **Vector-form multi-channel Belavkin filtering SDE**: `PaperLib.QuantumInformation.vectorQuadMean`, `PaperLib.QuantumInformation.vectorBelavkinDrift`, `PaperLib.QuantumInformation.vectorBelavkinDiff`, and `PaperLib.QuantumInformation.IsVectorBelavkinSolution`.
4. **Martingale-perturbed driven linear matrix Itô SDEs and linearised Belavkin flows**: `PaperLib.QuantumInformation.IsMatrixCenteredL2Martingale`, `PaperLib.QuantumInformation.IsDrivenLinearMatrixItoSolution`, and `PaperLib.QuantumInformation.IsLinearisedBelavkinSolution`, modeling the multi-channel linearised Belavkin SDE around a reference process `γ` with drift forcing `Φ` and continuous centered `L²` martingale perturbation `V`.

**Main declarations**

- `PaperLib.QuantumInformation.belavkinDrift`, `PaperLib.QuantumInformation.belavkinDriftLinearMap`, `PaperLib.QuantumInformation.IsMultiChannelBelavkinSolution`, `PaperLib.QuantumInformation.IsBelavkinFilterSolution`
- `PaperLib.QuantumInformation.hartreeLindbladRHS`, `PaperLib.QuantumInformation.IsHartreeLindbladSolution`
- `PaperLib.QuantumInformation.vectorQuadMean`, `PaperLib.QuantumInformation.vectorBelavkinDrift`, `PaperLib.QuantumInformation.vectorBelavkinDiff`, `PaperLib.QuantumInformation.IsVectorBelavkinSolution`
- `PaperLib.QuantumInformation.IsMatrixCenteredL2Martingale`, `PaperLib.QuantumInformation.IsDrivenLinearMatrixItoSolution`, `PaperLib.QuantumInformation.IsLinearisedBelavkinSolution`

**Literature-linked results**

- *theorem, close match* — Multi-channel and single-channel homodyne Belavkin filtering SDEs on matrix states and pure state vectors. (8 declarations; Belavkin 1992; Barchielli & Belavkin 1991; Bouten, Van Handel & James 2007)
- *theorem, close match* — Deterministic Hartree–Lindblad mean-field ODE, martingale-perturbed driven linear matrix Itô SDEs, and linearised Belavkin filtering flows. (5 declarations; de Bouard, Guo & Hérouard 2026; Spohn 1980)
- *theorem, close match* — Itô regularity, trace conservation along filtering trajectories, Hartree–Lindblad differentiability, and driven linear/linearised Belavkin trace evolution. (15 declarations; Belavkin 1992; Bouten, Van Handel & James 2007; de Bouard, Guo & Hérouard 2026)

**Sources**: Breuer & Petruccione 2002, *The Theory of Open Quantum Systems*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [Belavkin 1992](https://doi.org/10.1016/0047-259x(92)90042-e), *Quantum stochastic calculus and quantum nonlinear filtering*; [Barchielli & Belavkin 1991](https://doi.org/10.1088/0305-4470/24/7/022), *Measurements continuous in time and a posteriori states in quantum mechanics*; [Bouten, Van Handel & James 2007](https://doi.org/10.1137/060651239), *An Introduction to Quantum Filtering*; [de Bouard, Guo & Hérouard 2026](https://doi.org/10.1007/s00023-026-01700-4), *Infinite Dimensional Mean-Field Belavkin Equation: Well-posedness and Derivation*; [Spohn 1980](https://doi.org/10.1103/revmodphys.52.569), *Kinetic equations from Hamiltonian dynamics: Markovian limits*


### Bogoliubov–Kubo–Mori Metric and Integral Representation of Quantum Relative Entropy

`PaperLib.InformationTheory.QuantumChannel.BkmMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/BkmMetric.lean) · 41 public theorems · 3 definitions · 1,469 lines

Flags: 1 formalization caveat

Finite-dimensional Bogoliubov–Kubo–Mori (BKM) metric $g_\sigma(X)$ on `Matrix n n ℂ`, spectral expansion and kernel support criterion, Hilbert-seminorm triangle inequality, Loewner comparison, Hermitian real/imaginary splitting, matrix logarithm derivative along Hermitian lines, and exact second-order expansion and integral representations of `Matrix.relativeEntropy`.

**Main declarations**

- `Matrix.bkmIntegrand`, `Matrix.bkmMetric`, `Matrix.bkmWeight`, `Matrix.bkmIntegrand_eq_sum`, `Matrix.bkmIntegrand_nonneg`, `Matrix.lintegral_inv_mul_add_eq_bkmWeight`, `Matrix.PosSemidef.bkmMetric_eq_sum`.
- `Matrix.bkmMetric_smul`, `Matrix.bkmMetric_neg`, `Matrix.bkmMetric_conjTranspose`, `Matrix.bkmMetric_unitary_conj`, `Matrix.bkmMetric_isometry_conj`, `Matrix.PosSemidef.bkmMetric_add_I_smul`, `Matrix.PosSemidef.bkmMetric_eq_add_hermitianPart`.
- `Matrix.PosSemidef.bkmMetric_ne_top_iff`, `Matrix.PosSemidef.bkmMetric_ne_top_iff_of_isHermitian`, `Matrix.PosDef.bkmMetric_ne_top`, `Matrix.PosSemidef.bkmMetric_eq_zero_iff`, `Matrix.PosSemidef.bkmMetric_smul_one`, `Matrix.PosSemidef.bkmMetric_of_commute`, `Matrix.PosSemidef.bkmMetric_add_ne_top`, `Matrix.PosSemidef.sqrt_bkmMetric_add_le`, `Matrix.PosSemidef.bkmMetric_le_of_le_smul`.
- `Matrix.PosSemidef.hasDerivAt_klein_line`, `Matrix.PosSemidef.hasDerivAt_relativeEntropy_line`, `Matrix.PosSemidef.relativeEntropy_eq_lintegral_bkmMetric`, `Matrix.PosSemidef.relativeEntropy_eq_lintegral_lintegral_bkmMetric`.

**Literature-linked results**

- *theorem, exact match* — Resolvent integral formulation and spectral weight of the extended [0, ∞]-valued Bogoliubov–Kubo–Mori metric. (3 declarations; Petz 1996; Lesniewski & Ruskai 1999)
- *theorem, exact match* — Spectral expansion, kernel-support finiteness, triangle inequality, and BKM second-order/integral representations of relative entropy. (10 declarations; Petz 1996; Lesniewski & Ruskai 1999; Amari & Nagaoka 2007)

**Sources**: Ohya & Petz 1993, *Quantum Entropy and Its Use*; [Amari & Nagaoka 2007](https://doi.org/10.1090/mmono/191), *Methods of Information Geometry*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Petz 1996](https://doi.org/10.1016/0024-3795(94)00211-8), *Monotone metrics on matrix spaces*; [Lesniewski & Ruskai 1999](https://doi.org/10.1063/1.533053), *Monotone Riemannian metrics and relative entropy on noncommutative probability spaces*


### Finite-Dimensional Quantum Channels, Density Matrices, and Heisenberg Duals

`PaperLib.InformationTheory.QuantumChannel.Channel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Channel.lean) · 88 public theorems · 17 definitions · 983 lines

Foundational theory of finite-dimensional quantum states and quantum channels on matrix C⋆-algebras `CStarMatrix n n ℂ`:

1. **Matrix trace and density matrices**: `CStarMatrix.trace`, trace positivity on positive products (`CStarMatrix.trace_mul_nonneg`), density matrices (`CStarMatrix.IsDensityMatrix`), rank-one pure states (`CStarMatrix.pureState`), density-matrix separation of linear maps (`CStarMatrix.linearMap_eq_of_forall_isDensityMatrix_apply_eq`), and Schrödinger-picture Kraus maps (`CStarMatrix.schrodingerKrausMap`).
2. **Operations and Heisenberg duals on CP maps**: additive and nonnegative-scalar combinations (`CompletelyPositiveMap.addCP`, `CompletelyPositiveMap.smulNonneg`, `CompletelyPositiveMap.sumCP`), Schrödinger-picture Kraus existence (`CompletelyPositiveMap.exists_schrodingerKraus`), and the Hilbert–Schmidt Heisenberg dual (`CompletelyPositiveMap.dual`) with trace-duality and algebraic laws.
3. **Trace-preserving maps and quantum channels**: `QuantumInformation.IsTracePreserving` (including density-matrix, unital-dual, and Kraus-normalization characterizations), the subtype `QuantumInformation.QuantumChannel` with `FunLike`, `LinearMapClass`, and `CompletelyPositiveMapClass` instances, identity, composition, Kraus channels, state-replacement channels (`QuantumInformation.QuantumChannel.replace`), and explicit `Fin 2` witnesses.

**Main declarations**

- `CStarMatrix.trace`, `CStarMatrix.trace_mul_nonneg`, `CStarMatrix.IsDensityMatrix`, `CStarMatrix.pureState`, `CStarMatrix.linearMap_eq_of_forall_isDensityMatrix_apply_eq`, `CStarMatrix.eq_of_forall_isDensityMatrix_trace_mul_eq`, `CStarMatrix.schrodingerKrausLinearMap`, `CStarMatrix.schrodingerKrausMap`.
- `CompletelyPositiveMap.addCP`, `CompletelyPositiveMap.smulNonneg`, `CompletelyPositiveMap.sumCP`, `CompletelyPositiveMap.exists_schrodingerKraus`, `CompletelyPositiveMap.dual`, `CompletelyPositiveMap.trace_mul_dual`, `CompletelyPositiveMap.trace_dual_mul`, `CompletelyPositiveMap.dual_eq_iff`, `CompletelyPositiveMap.dual_comp`, `CompletelyPositiveMap.dual_id`.
- `QuantumInformation.IsTracePreserving`, `QuantumInformation.isTracePreserving_iff_forall_isDensityMatrix`, `QuantumInformation.isTracePreserving_iff_dual_one`, `QuantumInformation.isTracePreserving_schrodingerKrausMap_iff`, `QuantumInformation.QuantumChannel`, `QuantumInformation.QuantumChannel.id`, `QuantumInformation.QuantumChannel.comp`, `QuantumInformation.QuantumChannel.replace`, `QuantumInformation.exists_quantumChannel_fin_two`, `QuantumInformation.not_isTracePreserving_zero_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Density matrices, pure states, Schrödinger Kraus maps, Heisenberg duals of CP maps, and CPTP quantum channels. (15 declarations; Choi 1975; Kraus 1971; Watrous 2018)
- *theorem, exact match* — Kraus existence, Schrödinger–Heisenberg duality, trace-preservation via unital duals, and transpose counterexample. (10 declarations; Choi 1975; Kraus 1971; Jamiołkowski 1972; Peres 1996)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Kraus 1971](https://doi.org/10.1016/0003-4916(71)90108-4), *General state changes in quantum theory*; [Jamiołkowski 1972](https://doi.org/10.1016/0034-4877(72)90011-0), *Linear transformations which preserve trace and positive semidefiniteness of operators*; [Peres 1996](https://doi.org/10.1103/physrevlett.77.1413), *Separability Criterion for Density Matrices*


### Rank-One Uniform-Noise Preservers and Depolarizing Characterizations

`PaperLib.InformationTheory.QuantumChannel.ChannelPreserver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/ChannelPreserver.lean) · 11 public theorems · 0 definitions · 1,031 lines

Linear-algebraic rigidity for operators and quantum superoperators that preserve uniform noise on rank-one projections and sharp projective measurements.

**Main declarations**

- `LinearMap.eq_const_smul_of_forall_apply_eq_smul`: a linear endomorphism sending every nonzero vector to a scalar multiple of itself is a global scalar multiple of the identity.
- `Matrix.eq_depolarizingMap_of_forall_adjointMap_ketBraProj`: any `ℂ`-linear endomorphism of `Matrix n n ℂ` whose Hilbert–Schmidt adjoint maps every rank-one projection `ketBraProj v` to a uniformly noisy version `s • ketBraProj v + ((1 - s) / |n|) • 1` is a depolarizing map.
- `Matrix.partialTrace_depolarizing_iff`, `Matrix.isQuantumChannel_partialTrace_depolarizing_iff`, `Matrix.isQuantumChannel_partialTrace_eq_depolarizingMap_iff`: a bipartite cloning channel yields uniformly noisy marginals (or an approximate joint POVM) for every pair of sharp POVMs iff its partial traces are depolarizing channels.
- `Matrix.isQuantumInstrument_sum_depolarizing_iff`, `Matrix.isQuantumInstrument_sum_eq_depolarizingMap_iff`: a quantum instrument implementing a uniformly noisy version of `Q` yields an approximate joint POVM for every sharp target POVM `P` iff its total channel is a depolarizing channel.

**Literature-linked results**

- *theorem, close match* — Pointwise scalar lemma, rank-one uniform-noise preserver rigidity forcing global depolarization, and cloning/instrument equivalences. (8 declarations; Heinosaari, Miyadera & Ziman 2016; Werner 1998; Heinosaari & Wolf 2010)

**Sources**: Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Heinosaari, Miyadera & Ziman 2016](https://doi.org/10.1088/1751-8113/49/12/123001), *An invitation to quantum incompatibility*; [Werner 1998](https://doi.org/10.1103/physreva.58.1827), *Optimal cloning of pure states*; [Heinosaari & Wolf 2010](https://doi.org/10.1063/1.3480658), *Nondisturbing quantum measurements*


### Finite-Register Quantum Circuits and Clean-Ancilla Channel Semantics

`PaperLib.InformationTheory.QuantumChannel.Circuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Circuit.lean) · 89 public theorems · 29 definitions · 1,470 lines

Finite-register quantum circuits over arbitrary heterogeneous wire dimensions, CPTP superoperator channel semantics via `Matrix.IsQuantumChannel`, qubit gate-list compilation, injective wire embeddings, and clean-ancilla unitary realization.

**Main declarations**

- `QuantumInformation.piSplitTwo`, `QuantumInformation.twoSiteLift`, `QuantumInformation.ancillaInitIsometry`, `QuantumInformation.ancillaInitChannel`, `QuantumInformation.discardKraus`, `QuantumInformation.discardChannel`: two-site subsystem lifting, ancilla initialization in `|a₀⟩⟨a₀|`, and wire partial-trace channels.
- `QuantumInformation.RegIdx`, `QuantumInformation.qubitDims`, `QuantumInformation.QuantumGate`, `QuantumInformation.ChannelCircuit`, `QuantumInformation.ChannelCircuit.numGates`, `QuantumInformation.ChannelCircuit.evalChannel`, `QuantumInformation.ChannelCircuit.isQuantumChannel_evalChannel`, `QuantumInformation.IsQubitGate`, `QuantumInformation.IsQubitCircuit`: finite-register gate and circuit inductive syntax, channel semantics, and qubit specialization.
- `QuantumInformation.QubitUnitaryGate`, `QuantumInformation.toChannelCircuit`, `QuantumInformation.evalUnitaryList`, `QuantumInformation.evalChannel_toChannelCircuit`, `QuantumInformation.liftQubitMatrix`, `QuantumInformation.liftQubitGates`, `QuantumInformation.evalUnitaryList_liftQubitGates`, `QuantumInformation.initAncillasCircuit`, `QuantumInformation.discardAncillasCircuit`, `QuantumInformation.withCleanAncillas`, `QuantumInformation.ancInitBlockIsometry`, `QuantumInformation.evalChannel_withCleanAncillas`: qubit gate-list realization, wire lifting, and clean-ancilla unitary implementation.
- `QuantumInformation.qubitCircuit_cleanAncilla_bitFlip_witness`: non-vacuity witness on a two-qubit ancilla-assisted bit-flip circuit.
- Following standard quantum circuit semantics (M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*, 10th anniv. ed., Cambridge University Press, 2010, Ch. 4):
- `\label{def:qc-circuit-register}`: `QuantumInformation.piSplitTwo`, `QuantumInformation.twoSiteLift`, `QuantumInformation.ancillaInitIsometry`, `QuantumInformation.ancillaInitChannel`, `QuantumInformation.discardKraus`, `QuantumInformation.discardChannel`.
- `\label{thm:qc-circuit-ancilla-discard}`: `QuantumInformation.twoSiteLift_mem_unitaryGroup`, `QuantumInformation.subsystemLift_mem_unitaryGroup`, `QuantumInformation.isQuantumChannel_ancillaInitChannel`, `QuantumInformation.discardChannel_eq_partialTraceRight`, `QuantumInformation.isQuantumChannel_discardChannel`, `QuantumInformation.discardChannel_ancillaInitChannel`, `QuantumInformation.discardChannel_unitary_ancillaInitChannel`.
- `\label{def:qc-circuit-gate}`: `QuantumInformation.RegIdx`, `QuantumInformation.qubitDims`, `QuantumInformation.QuantumGate`, `QuantumInformation.ChannelCircuit`, `QuantumInformation.ChannelCircuit.id`, `QuantumInformation.ChannelCircuit.step`, `QuantumInformation.ChannelCircuit.numGates`, `QuantumInformation.ChannelCircuit.append`, `QuantumInformation.ChannelCircuit.comp`, `QuantumInformation.IsQubitGate`, `QuantumInformation.IsQubitCircuit`.
- `\label{thm:qc-circuit-channel}`: `QuantumInformation.QuantumGate.evalChannel`, `QuantumInformation.QuantumGate.isQuantumChannel_evalChannel`, `QuantumInformation.ChannelCircuit.numGates_append`, `QuantumInformation.ChannelCircuit.evalChannel_append`, `QuantumInformation.ChannelCircuit.evalChannel`, `QuantumInformation.ChannelCircuit.isQuantumChannel_evalChannel`, `QuantumInformation.ChannelCircuit.evalChannel_isDensityMatrix`.
- `\label{thm:qc-circuit-qubit-clean}`: `QuantumInformation.QubitUnitaryGate`, `QuantumInformation.toChannelCircuit`, `QuantumInformation.evalUnitaryList`, `QuantumInformation.evalChannel_toChannelCircuit`, `QuantumInformation.liftQubitMatrix`, `QuantumInformation.liftQubitGates`, `QuantumInformation.evalUnitaryList_liftQubitGates`, `QuantumInformation.withCleanAncillas`, `QuantumInformation.ancInitBlockIsometry`, `QuantumInformation.evalChannel_withCleanAncillas`.
- `\label{prop:qc-circuit-witness}`: `QuantumInformation.qubitCircuit_cleanAncilla_bitFlip_witness`.

**Literature-linked results**

- *theorem, exact match* — Quantum gates, sequential circuits, ancilla initialization, partial-trace discard, and qubit circuit compilation. (27 declarations; Aharonov, Kitaev & Nisan 1998; Nielsen & Chuang 2010)
- *theorem, exact match* — CPTP soundness of circuit evaluation and clean-ancilla unitary Stinespring circuit synthesis. (10 declarations; Aharonov, Kitaev & Nisan 1998; Kitaev 1997; Nielsen & Chuang 2010)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Aharonov, Kitaev & Nisan 1998](https://doi.org/10.1145/276698.276708), *Quantum circuits with mixed states*; [Kitaev 1997](https://doi.org/10.1070/rm1997v052n06abeh002155), *Quantum computations: algorithms and error correction*


### Sequential Comb Choi Operators and Performance Tensors

`PaperLib.InformationTheory.QuantumChannel.CombChoi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/CombChoi.lean) · 16 public theorems · 14 definitions · 1,125 lines

This module develops the Choi–Jamiołkowski formalism and link-product trace identity for sequential $m$-slot quantum combs on `CStarMatrix n n ℂ`:

1. **Comb wire products and task reindexing**: `QuantumInformation.CombWirePrefix`, `QuantumInformation.CombWire`, `QuantumInformation.CombSlotProd`, `QuantumInformation.combWireSplitEquiv`, `QuantumInformation.combWireTaskEquiv`, `QuantumInformation.combWireMainProj`, and `QuantumInformation.combWireSlotProj`.
2. **Sequential comb Choi operator and positivity**: `QuantumInformation.combChoiStep`, `QuantumInformation.SequentialComb.choiOperator`, and `QuantumInformation.SequentialComb.choiOperator_nonneg`, constructing the $(m + 1)$-tooth Choi–Jamiołkowski link-product matrix inductively and proving it is positive semidefinite.
3. **Performance tensors and link-product trace identity**: `QuantumInformation.choiMatrixFlat`, `QuantumInformation.slotTensorPrefix`, `QuantumInformation.performanceTensor`, `QuantumInformation.performanceTensor_nonneg`, `QuantumInformation.performanceTensor_ofUnitary`, `QuantumInformation.SequentialComb.trace_choiOperator_mul_performanceTensor`, and `QuantumInformation.exists_sequentialComb_fin_two_fidelity_witness`.

**Main declarations**

- `QuantumInformation.CombWirePrefix`, `QuantumInformation.CombWire`, `QuantumInformation.CombSlotProd`, `QuantumInformation.combWireSplitEquiv`, `QuantumInformation.combWireTaskEquiv`, `QuantumInformation.combWireMainProj`, `QuantumInformation.combWireSlotProj`.
- `QuantumInformation.combChoiStep`, `QuantumInformation.SequentialComb.choiOperator`, `QuantumInformation.SequentialComb.choiOperator_nonneg`.
- `QuantumInformation.choiMatrixFlat`, `QuantumInformation.slotTensorPrefix`, `QuantumInformation.performanceTensor`, `QuantumInformation.performanceTensor_nonneg`, `QuantumInformation.performanceTensor_ofUnitary`, `QuantumInformation.SequentialComb.trace_choiOperator_mul_performanceTensor`, `QuantumInformation.exists_sequentialComb_fin_two_fidelity_witness`.

**Literature-linked results**

- *theorem, exact match* — Inductive link-product construction of m-slot sequential comb Choi operators and performance tensors. (12 declarations; Chiribella, D'Ariano & Perinotti 2008; Chiribella, D'Ariano & Perinotti 2009)
- *theorem, exact match* — Positive semidefiniteness of comb Choi operators and link-product trace formula with performance tensors. (6 declarations; Chiribella, D'Ariano & Perinotti 2008; Chiribella, D'Ariano & Perinotti 2009)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Chiribella, D'Ariano & Perinotti 2008](https://doi.org/10.1103/physrevlett.101.060401), *Quantum Circuit Architecture*; [Chiribella, D'Ariano & Perinotti 2009](https://doi.org/10.1103/physreva.80.022339), *Theoretical framework for quantum networks*


### Compatibility of Quantum Meters, Channels, and Instruments

`PaperLib.InformationTheory.QuantumChannel.Compatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Compatibility.lean) · 76 public theorems · 12 definitions · 851 lines

Compatibility (joint realizability) for finite-dimensional quantum devices over `ℂ`: joint meters and compatibility of quantum meters, joint broadcast channels and compatibility of quantum channels, joint instruments and meter–channel compatibility, partial-trace duality, device reductions (cloner meters, sequential meters, cloner instruments), swap symmetry of channel compatibility, channel postprocessing of instruments, the canonical Lüders instrument, and convexity of all compatibility relations.

**Main declarations**

- Compatibility definitions: `Matrix.IsJointMeter`, `Matrix.AreCompatibleMeters`, `Matrix.AreCompatibleMeters.symm`, `Matrix.IsJointChannel`, `Matrix.AreCompatibleChannels`, `Matrix.IsJointInstrument`, `Matrix.IsCompatibleMeterChannel`.
- Partial-trace duality & reductions: `Matrix.trace_partialTraceRight_mul_semiring`, `Matrix.trace_partialTraceLeft_mul`, `Matrix.adjointMap_partialTraceRightLinearMap`, `Matrix.adjointMap_partialTraceLeftLinearMap`, `Matrix.clonerMeter`, `Matrix.IsJointChannel.isJointMeter_clonerMeter`, `Matrix.sequentialMeter`, `Matrix.IsJointInstrument.isJointMeter_sequentialMeter`, `Matrix.clonerInstrument`, `Matrix.IsJointChannel.isJointInstrument_clonerInstrument`, `Matrix.sequentialMeter_clonerInstrument`.
- Hierarchy, swap symmetry & postprocessing: `Matrix.AreCompatibleChannels.isCompatibleMeterChannel`, `Matrix.IsCompatibleMeterChannel.areCompatibleMeters`, `Matrix.swapChannel`, `Matrix.IsJointChannel.swapChannel`, `Matrix.areCompatibleChannels_comm`, `Matrix.postprocessInstrument`, `Matrix.isQuantumInstrument_postprocessInstrument`, `Matrix.IsJointInstrument.postprocess_const`, `Matrix.IsCompatibleMeterChannel.comp_channel`.
- Lüders instrument & convexity: `Matrix.ludersInstrument`, `Matrix.ludersInstrument_adjointMap`, `Matrix.ludersInstrument_adjointMap_one`, `Matrix.isQuantumInstrument_ludersInstrument`, `Matrix.isJointInstrument_ludersInstrument`, `Matrix.IsJointMeter.convex`, `Matrix.AreCompatibleMeters.convex`, `Matrix.IsJointChannel.convex`, `Matrix.AreCompatibleChannels.convex`, `Matrix.IsJointInstrument.convex`, `Matrix.IsCompatibleMeterChannel.convex`.

**Literature-linked results**

- *theorem, exact match* — Joint-process compatibility predicates for meters, channels, and instruments, postprocessing, and Lüders instruments. (12 declarations; Heinosaari, Miyadera & Ziman 2016; Heinosaari & Miyadera 2017; Heinosaari, Kiukas, Reitzner & Schultz 2015)
- *theorem, exact match* — Device compatibility reductions, Lüders realization of meter compatibility, and convexity of compatible sets. (12 declarations; Heinosaari, Miyadera & Ziman 2016; Heinosaari & Miyadera 2017; Carmeli, Heinosaari, Miyadera & Toigo 2019)

**Sources**: Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Heinosaari, Miyadera & Ziman 2016](https://doi.org/10.1088/1751-8113/49/12/123001), *An invitation to quantum incompatibility*; [Heinosaari & Miyadera 2017](https://doi.org/10.1088/1751-8121/aa5f6b), *Incompatibility of quantum channels*; [Heinosaari, Kiukas, Reitzner & Schultz 2015](https://doi.org/10.1088/1751-8113/48/43/435301), *Incompatibility breaking quantum channels*; [Carmeli, Heinosaari, Miyadera & Toigo 2019](https://doi.org/10.1063/1.5126496), *Witnessing incompatibility of quantum channels*


### Hockey–Stick Integral Representation and Quantum Data Processing Inequalities

`PaperLib.InformationTheory.QuantumChannel.DataProcessing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/DataProcessing.lean) · 12 public theorems · 0 definitions · 841 lines

General positive semidefinite extension of Frenkel's Hockey–Stick integral representation of Umegaki quantum relative entropy, joint convexity of quantum relative entropy, the Lindblad–Uhlmann quantum data processing inequality, and the Lesniewski–Ruskai data processing inequality for the Bogoliubov–Kubo–Mori (BKM) metric. All declarations are proved under standard Lean axioms.

**Main declarations**

- **Hockey–Stick integral & joint convexity (`Matrix`)**: `Matrix.PosSemidef.relativeEntropy_eq_lintegral_hockeyStick`, `Matrix.IsDensityMatrix.relativeEntropy_eq_lintegral_hockeyStick`, `Matrix.PosSemidef.integrableOn_hockeyStick`, `Matrix.PosSemidef.relativeEntropy_eq_integral_hockeyStick`, `Matrix.PosSemidef.relativeEntropy_convexComb_le`, `Matrix.IsDensityMatrix.relativeEntropy_convexComb_le`, `Matrix.PosSemidef.toReal_relativeEntropy_convexComb_le`.
- **Quantum data processing & witnesses (`InformationTheory.QuantumChannel`)**: `InformationTheory.QuantumChannel.relativeEntropy_map_le`, `InformationTheory.QuantumChannel.relativeEntropy_map_le_of_isDensityMatrix`, `InformationTheory.QuantumChannel.bkmMetric_map_le`, `InformationTheory.QuantumChannel.relativeEntropy_replacer_fin_two_lt`, `InformationTheory.QuantumChannel.bkmMetric_replacer_fin_two_lt`.

**Literature-linked results**

- *theorem, exact match* — Frenkel's Hockey–Stick integral representation of Umegaki relative entropy for general PSD matrices and joint convexity. (7 declarations; Frenkel 2023; Lieb & Ruskai 1973; Tropp 2011)
- *theorem, exact match* — Lindblad–Uhlmann quantum data processing inequality D(N(ρ)||N(σ)) ≤ D(ρ||σ) deduced via Hockey–Stick contraction. (3 declarations; Lindblad 1975; Uhlmann 1977; Frenkel 2023)
- *theorem, exact match* — Lesniewski–Ruskai monotonicity of the BKM Riemannian metric under quantum channels. (2 declarations; Lesniewski & Ruskai 1999; Petz 1996)

**Sources**: Ohya & Petz 1993, *Quantum Entropy and Its Use*; Wilde 2017, *Quantum Information Theory*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Frenkel 2023](https://doi.org/10.22331/q-2023-09-07-1102), *Integral formula for quantum relative entropy implies data processing inequality*; [Lieb & Ruskai 1973](https://doi.org/10.1063/1.1666274), *Proof of the strong subadditivity of quantum-mechanical entropy*; [Tropp 2011](https://doi.org/10.1090/s0002-9939-2011-11141-9), *From joint convexity of quantum relative entropy to a concavity theorem of Lieb*; [Lindblad 1975](https://doi.org/10.1007/bf01609396), *Completely positive maps and entropy inequalities*; [Uhlmann 1977](https://doi.org/10.1007/bf01609834), *Relative entropy and the Wigner-Yanase-Dyson-Lieb concavity in an interpolation theory*; [Lesniewski & Ruskai 1999](https://doi.org/10.1063/1.533053), *Monotone Riemannian metrics and relative entropy on noncommutative probability spaces*; [Petz 1996](https://doi.org/10.1016/0024-3795(94)00211-8), *Monotone metrics on matrix spaces*


### Finite-Dimensional Quantum Meters, Channels, and Instruments

`PaperLib.InformationTheory.QuantumChannel.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Defs.lean) · 109 public theorems · 10 definitions · 1,315 lines

Extensions to `PaperLib.InformationTheory.QuantumEntropy.QuantumChannels` and `PaperLib.LinearAlgebra.Matrix.PartialTranspose.Copositive` for finite-dimensional quantum information over `ℂ`: unnormalized outer products (`Matrix.ketBraProj`), POVM Loewner and convexity API (`Matrix.IsPOVM`), sharp (PVM) POVMs (`Matrix.IsSharpPOVM`) and mutual unbiasedness (`Matrix.AreMutuallyUnbiasedPOVMs`), conjugation and Hilbert–Schmidt adjoint identities (`Matrix.unitaryChannel`, `Matrix.adjointMap`), Choi and Kraus characterizations of complete positivity (`Matrix.IsCompletelyPositiveMap`), partial-trace linear maps, quantum instruments (`Matrix.IsQuantumInstrument`), depolarizing channels (`Matrix.depolarizingMap`), uniformly noisy meters (`Matrix.uniformNoisyMeter`), measure-and-prepare channels (`Matrix.measureAndPrepareMap`), and explicit qubit witnesses.

**Main declarations**

- Outer products & POVMs: `Matrix.ketBraProj`, `Matrix.isHermitian_ketBraProj`, `Matrix.posSemidef_ketBraProj`, `Matrix.trace_ketBraProj`, `Matrix.ketBraProj_mul_self`, `Matrix.ketBraProj_mul_ketBraProj`, `Matrix.trace_ketBraProj_mul_ketBraProj`, `Matrix.ketBraProj_mulVec`, `Matrix.conj_ketBraProj`, `Matrix.IsPOVM.le_one`, `Matrix.IsPOVM.convex`, `Matrix.IsSharpPOVM`, `Matrix.IsSharpPOVM.card_eq`, `Matrix.isSharpPOVM_iff_exists_orthonormalBasis`, `Matrix.AreMutuallyUnbiasedPOVMs`, `Matrix.AreMutuallyUnbiasedPOVMs.symm`.
- Adjoint & CP: `Matrix.unitaryChannel_comp`, `Matrix.unitaryChannel_one`, `Matrix.trace_adjointMap_mul`, `Matrix.adjointMap_unique`, `Matrix.adjointMap_adjointMap`, `Matrix.adjointMap_comp`, `Matrix.isTracePreservingMap_iff_adjointMap_one`, `Matrix.isTracePreservingMap_iff_forall_isDensityMatrix`, `Matrix.isCompletelyPositiveMap_iff_choiMatrix_posSemidef`, `Matrix.isCompletelyPositiveMap_iff_exists_kraus_sum`, `Matrix.IsCompletelyPositiveMap.of_kraus`, `Matrix.IsCompletelyPositiveMap.adjointMap`, `Matrix.partialTraceRightLinearMap`, `Matrix.partialTraceLeftLinearMap`.
- Channels, instruments & families: `Matrix.isQuantumChannel_iff_trace_eq_one_on_states`, `Matrix.IsQuantumChannel.convex`, `Matrix.IsQuantumInstrument`, `Matrix.IsQuantumInstrument.sum_isQuantumChannel`, `Matrix.IsQuantumInstrument.meter`, `Matrix.depolarizingMap`, `Matrix.isCompletelyPositiveMap_depolarizingMap_iff`, `Matrix.isQuantumChannel_depolarizingMap_iff`, `Matrix.uniformNoisyMeter`, `Matrix.isPOVM_uniformNoisyMeter`, `Matrix.isPOVM_uniformNoisyMeter_sharp_iff`, `Matrix.measureAndPrepareMap`, `Matrix.isQuantumChannel_measureAndPrepareMap`, `Matrix.exists_qubit_mutuallyUnbiased_sharpPOVMs`, `Matrix.exists_depolarizingMap_not_isQuantumChannel`.

**Literature-linked results**

- *theorem, exact match* — Rank-one projections, sharp and mutually unbiased POVMs, quantum instruments, and depolarizing/measure-and-prepare maps. (9 declarations; Choi 1975; Davies & Lewis 1970; Heinosaari & Ziman 2012; Watrous 2018)
- *theorem, exact match* — Choi–Kraus equivalences, orthonormal-basis characterization of PVMs, and qubit depolarizing CP threshold [-1/3, 1]. (9 declarations; Choi 1975; Kraus 1971; Ozawa 1984; Heinosaari & Ziman 2012)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Davies & Lewis 1970](https://doi.org/10.1007/bf01647093), *An operational approach to quantum probability*; [Kraus 1971](https://doi.org/10.1016/0003-4916(71)90108-4), *General state changes in quantum theory*; [Ozawa 1984](https://doi.org/10.1063/1.526000), *Quantum measuring processes of continuous observables*


### Singular-Value Perturbation, Trace-Norm Contractivity, and the Quantum Channel Diamond Norm

`PaperLib.InformationTheory.QuantumChannel.DiamondNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/DiamondNorm.lean) · 50 public theorems · 1 definitions · 1,288 lines

Singular-value rank and Weyl perturbation inequalities, Schatten-`1` identities and identification with `Matrix.traceNorm`, and the induced trace norm (`QuantumChannel.inducedTraceNorm`) over an `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), together with `ℂ`-linear quantum-channel (`IsCPTP`) trace-norm contractivity, arbitrary-ancilla stabilization, general submultiplicativity, tensor-stabilization invariance, and two-qubit transpose separation built on `PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.{Defs,DiamondNorm,DiamondNormSDP}` under standard Lean axioms.

**Main declarations**

- **Singular-value rank, Weyl perturbation, and Schatten-`1` identities (`namespace Matrix`)**: `Matrix.singularValues_toEuclideanLin_eq_zero_iff_rank_le`, `Matrix.singularValues_toEuclideanLin_pos_iff_lt_rank`, `Matrix.ncard_singularValues_pos_eq_rank`, `Matrix.card_filter_singularValues_pos_eq_rank`, `Matrix.abs_singularValues_toEuclideanLin_sub_le_opNorm`, `Matrix.abs_singularValues_toEuclideanLin_sub_le_schattenNorm_one`, `Matrix.ncard_singularValues_gt_le_rank_of_opNorm_le`, `Matrix.card_filter_singularValues_gt_le_rank_of_opNorm_le`, `Matrix.ncard_singularValues_gt_le_rank_of_schattenNorm_one_le`, `Matrix.card_filter_singularValues_gt_le_rank_of_schattenNorm_one_le`, `Matrix.ncard_singularValues_gt_le_rank`, `Matrix.card_filter_singularValues_gt_le_rank`, `Matrix.schattenNorm_one_of_posSemidef`, `Matrix.schattenNorm_one_blockDilation`, `Matrix.schattenNorm_one_vecMulVec`, `Matrix.exists_orthonormal_eq_sum_singularValues_smul_vecMulVec`, `Matrix.schattenNorm_one_transpose`, `Matrix.schattenNorm_one_eq_traceNorm`.
- **Trace-norm contractivity and induced trace norm (`namespace QuantumChannel`)**: `QuantumChannel.IsCPTP.schattenNorm_one_apply_le`, `QuantumChannel.inducedTraceNorm`, `QuantumChannel.inducedTraceNorm_def`, `QuantumChannel.inducedTraceNorm_nonneg`, `QuantumChannel.le_inducedTraceNorm_of_le_one`, `QuantumChannel.inducedTraceNorm_le_iff`, `QuantumChannel.schattenNorm_one_apply_le_inducedTraceNorm`, `QuantumChannel.inducedTraceNorm_le_of_forall_le`, `QuantumChannel.inducedTraceNorm_zero`, `QuantumChannel.inducedTraceNorm_eq_zero_iff`, `QuantumChannel.inducedTraceNorm_smul`, `QuantumChannel.inducedTraceNorm_neg`, `QuantumChannel.inducedTraceNorm_add_le`, `QuantumChannel.inducedTraceNorm_sub_le`, `QuantumChannel.inducedTraceNorm_comp_le`, `QuantumChannel.IsCPTP.inducedTraceNorm_le_one`, `QuantumChannel.IsCPTP.inducedTraceNorm_eq_one`.
- **Diamond norm, ancilla stabilization, and transpose separation (`namespace QuantumChannel`)**: `QuantumChannel.diamondNorm_eq_inducedTraceNorm`, `QuantumChannel.tensorId_kronecker_one_mul_mul`, `QuantumChannel.schattenNorm_one_tensorId_apply_le`, `QuantumChannel.inducedTraceNorm_tensorId_le_diamondNorm`, `QuantumChannel.schattenNorm_one_apply_le_diamondNorm`, `QuantumChannel.inducedTraceNorm_le_diamondNorm`, `QuantumChannel.diamondNorm_eq_iSup_nat`, `QuantumChannel.diamondNorm_sub_le`, `QuantumChannel.diamondNorm_comp_le_general`, `QuantumChannel.diamondNorm_tensorId_le`, `QuantumChannel.diamondNorm_tensorId`, `QuantumChannel.IsCPTP.diamondNorm_le_one`, `QuantumChannel.diamondNorm_comp_sub_comp_le_of_isCPTP`, `QuantumChannel.inducedTraceNorm_transposeMap`, `QuantumChannel.inducedTraceNorm_transposeMap_fin_two`, `QuantumChannel.exists_inducedTraceNorm_lt_diamondNorm_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Induced Schatten-1 superoperator norm ||Φ||_{1→1} over unit trace-norm matrices. (1 declaration; Kitaev 1997; Aharonov, Kitaev & Nisan 1998; Watrous 2009)
- *theorem, exact match* — Singular-value rank characterization, Weyl/Mirsky perturbation inequalities, and Schatten-1 trace-norm identity. (6 declarations; Horn & Johnson 2013; Bhatia 2009)
- *theorem, exact match* — CPTP trace-norm contractivity, diamond norm ancilla-stabilization invariance, submultiplicativity, and qubit transpose separation (1 vs ≥2). (9 declarations; Kitaev 1997; Aharonov, Kitaev & Nisan 1998; Watrous 2009; Watrous 2012)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kitaev 1997](https://doi.org/10.1070/rm1997v052n06abeh002155), *Quantum computations: algorithms and error correction*; [Aharonov, Kitaev & Nisan 1998](https://doi.org/10.1145/276698.276708), *Quantum circuits with mixed states*; [Watrous 2009](https://doi.org/10.48550/arxiv.0901.4709), *Semidefinite programs for completely bounded norms*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Watrous 2012](https://doi.org/10.48550/arxiv.1207.5726), *Simpler semidefinite programs for completely bounded norms*; [Regula, Takagi & Gu 2021](https://doi.org/10.22331/q-2021-08-09-522), *Operational applications of the diamond norm and related measures in quantifying the non-physicality of quantum maps*


### Multipartite Excitation Projections, Number Operators, and Rank-One Outer Products

`PaperLib.InformationTheory.QuantumChannel.ExcitationProjections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/ExcitationProjections.lean) · 63 public theorems · 10 definitions · 917 lines

For finite multipartite Hilbert spaces `EuclideanSpace ℂ (ι → β)` equipped with single-site reference states `φ : ι → EuclideanSpace ℂ β`, this module develops the orthogonal projection calculus for local reference and excitation subspaces, the excitation number operator, excitation amplitudes and diagonal observables, sector decompositions, the falling-factorial combinatorial identity, and the trace norm of rank-one outer products.

**Main declarations**

- **Single-site projections**: `QuantumInformation.siteRefProj`, `QuantumInformation.siteExcProj`, their `_def`/`_apply` unfolding API, Hermiticity, idempotence and orthogonality for unit reference vectors, and pairwise commutation.
- **Subset projections**: `QuantumInformation.subsetExcProj`, `QuantumInformation.subsetRefProj`, their `_def`/`_apply` unfolding API, empty/singleton/insert/union laws, idempotence, Hermiticity, and pairwise commutation.
- **Excitation number operator, amplitudes, and sector decomposition**: `QuantumInformation.excitationNumberOp`, `QuantumInformation.excitationAmplitude`, `QuantumInformation.excitationDiagObs`, subset antitonicity, `QuantumInformation.expectation_excitationNumberOp_eq_sum`, `QuantumInformation.sectorComponent`, completeness `QuantumInformation.sum_sectorComponent_eq`, and the falling-factorial identity `QuantumInformation.descFactorialOp_excitationNumberOp`.
- **Rank-one outer products**: `QuantumInformation.rankOneOuter` and `QuantumInformation.traceNorm_rankOneOuter`.
- **Two-qubit witnesses**: `QuantumInformation.exists_twoQubit_excitation_witnesses`.

**Literature-linked results**

- *theorem, close match* — Local reference/excitation projections, subset excitation projectors, number operator, and Fock-sector components. (10 declarations; Spohn 1980; de Bouard, Guo & Hérouard 2026)
- *theorem, close match* — Commuting sector decomposition, falling-factorial operator identity, and trace norm of rank-one outer products. (10 declarations; Spohn 1980; de Bouard, Guo & Hérouard 2026)

**Sources**: Breuer & Petruccione 2002, *The Theory of Open Quantum Systems*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Spohn 1980](https://doi.org/10.1103/revmodphys.52.569), *Kinetic equations from Hamiltonian dynamics: Markovian limits*; [de Bouard, Guo & Hérouard 2026](https://doi.org/10.1007/s00023-026-01700-4), *Infinite Dimensional Mean-Field Belavkin Equation: Well-posedness and Derivation*


### Uhlmann Fidelity, Bures Distance, Watrous SDP, Joint Concavity, and Channel Monotonicity

`PaperLib.InformationTheory.QuantumChannel.Fidelity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Fidelity.lean) · 57 public theorems · 4 definitions · 1,258 lines

Flags: 1 formalization caveat

Foundational theory of Uhlmann fidelity and Bures distance for finite-dimensional positive semidefinite matrices and quantum states over any `RCLike` scalar field `𝕜` (`ℝ` or `ℂ`), together with monotonicity (data-processing inequality) under finite-dimensional quantum channels on `CStarMatrix`:

1. **Definitions and trace-norm equivalence**: `Matrix.rootUhlmannFidelity` (`F_root(ρ, σ) = Re Tr √(√ρ σ √ρ)`), `Matrix.uhlmannFidelity` (`F(ρ, σ) = F_root(ρ, σ)²`), `Matrix.buresDistSq` (`d_B(ρ, σ)² = 2 - 2 F_root(ρ, σ)`), and `Matrix.buresDist` (`d_B(ρ, σ) = √(d_B(ρ, σ)²)`), together with the polar-positivization identity `F_root(ρ, σ) = ‖√ρ √σ‖₁`, symmetry, nonnegativity, nonnegative scaling, isometric invariance, diagonal Bhattacharyya formula, and pure-state formulas.
2. **Watrous block-matrix SDP characterization**: purely algebraic / spectral proof (without regularization limits) that for positive semidefinite `ρ, σ : Matrix n n 𝕜`, `F_root(ρ, σ) = max { Re Tr X : [[ρ, X], [Xᴴ, σ]] ≥ 0 }`, along with the sharper trace-modulus bound `‖Tr X‖ ≤ F_root(ρ, σ)` and the trace Cauchy–Schwarz and density-matrix fidelity bounds and equality characterizations (`F_root(ρ, σ) = 1 ↔ ρ = σ`, `d_B(ρ, σ) = 0 ↔ ρ = σ`).
3. **Joint concavity**: finite weighted superadditivity / joint concavity of `rootUhlmannFidelity` on the positive semidefinite cone (`Matrix.sum_smul_rootUhlmannFidelity_le`, `Matrix.PosSemidef.add_smul_rootUhlmannFidelity_le`, `Matrix.concaveOn_rootUhlmannFidelity`).
4. **Data-processing inequality (monotonicity under CPTP channels)**: Kraus-channel monotonicity on `Matrix n n 𝕜` (`Matrix.PosSemidef.rootUhlmannFidelity_le_sum_kraus`) and full monotonicity of root/squared Uhlmann fidelity and Bures distance contraction under any `QuantumInformation.QuantumChannel` (`QuantumChannel.rootUhlmannFidelity_le`, `QuantumChannel.uhlmannFidelity_le`, `QuantumChannel.buresDistSq_le`, `QuantumChannel.buresDist_le`).
5. **Sharpness and non-vacuity witnesses**: an explicit `Fin 3` diagonal density-matrix counterexample showing squared Uhlmann fidelity is not jointly concave (`Matrix.exists_uhlmannFidelity_not_jointlyConcave_fin_three`), and a `Fin 2` witness of strict fidelity increase and Bures contraction under a state-replacement channel (`QuantumInformation.exists_quantumChannel_strict_fidelity_increase_fin_two`).

**Main declarations**

- `Matrix.rootUhlmannFidelity`, `Matrix.uhlmannFidelity`, `Matrix.buresDistSq`, `Matrix.buresDist`.
- `Matrix.PosSemidef.rootUhlmannFidelity_eq_traceNorm_sqrt_mul_sqrt`, `Matrix.PosSemidef.rootUhlmannFidelity_symm`, `Matrix.PosSemidef.uhlmannFidelity_symm`, `Matrix.PosSemidef.rootUhlmannFidelity_self`, `Matrix.PosSemidef.rootUhlmannFidelity_smul`, `Matrix.PosSemidef.rootUhlmannFidelity_conj_of_conjTranspose_mul_self`, `Matrix.rootUhlmannFidelity_diagonal`, `Matrix.PosSemidef.rootUhlmannFidelity_pure_left`, `Matrix.PosSemidef.uhlmannFidelity_pure_left`, `Matrix.rootUhlmannFidelity_pure_pure`, `Matrix.uhlmannFidelity_pure_pure`.
- `Matrix.PosSemidef.exists_posSemidef_fromBlocks_re_trace_eq_rootUhlmannFidelity`, `Matrix.PosSemidef.norm_trace_le_rootUhlmannFidelity_of_posSemidef_fromBlocks`, `Matrix.PosSemidef.re_trace_le_rootUhlmannFidelity_of_posSemidef_fromBlocks`, `Matrix.PosSemidef.isGreatest_rootUhlmannFidelity_fromBlocks`.
- `Matrix.PosSemidef.rootUhlmannFidelity_le_sqrt_re_trace_mul`, `Matrix.buresDistSq_le_two`, `Matrix.IsDensityMatrix.rootUhlmannFidelity_le_one`, `Matrix.IsDensityMatrix.uhlmannFidelity_le_one`, `Matrix.IsDensityMatrix.buresDistSq_nonneg`, `Matrix.IsDensityMatrix.rootUhlmannFidelity_eq_one_iff`, `Matrix.IsDensityMatrix.buresDist_eq_zero_iff`.
- `Matrix.sum_smul_rootUhlmannFidelity_le`, `Matrix.PosSemidef.add_smul_rootUhlmannFidelity_le`, `Matrix.concaveOn_rootUhlmannFidelity`, `Matrix.PosSemidef.rootUhlmannFidelity_le_sum_kraus`.
- `QuantumInformation.QuantumChannel.rootUhlmannFidelity_le`, `QuantumInformation.QuantumChannel.uhlmannFidelity_le`, `QuantumInformation.QuantumChannel.buresDistSq_le`, `QuantumInformation.QuantumChannel.buresDist_le`.
- `Matrix.exists_uhlmannFidelity_not_jointlyConcave_fin_three`, `QuantumInformation.exists_quantumChannel_strict_fidelity_increase_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Root and squared Uhlmann fidelity and squared/unsquared Bures distance on matrix spaces. (4 declarations; Uhlmann 1976; Bures 1969)
- *theorem, exact match* — Trace-norm identity F_root(ρ, σ) = ||√ρ √σ||_1, symmetry, diagonal Bhattacharyya and pure-state formulas. (6 declarations; Uhlmann 1976; Bures 1969; Fuchs & van de Graaf 1999)
- *theorem, exact match* — Watrous block-matrix semidefinite program duality characterization of root Uhlmann fidelity. (4 declarations; Watrous 2012; Watrous 2018)
- *theorem, exact match* — Joint concavity of root fidelity, channel monotonicity (Uhlmann data processing), Bures contractivity, and witnesses. (8 declarations; Uhlmann 1976; Nielsen & Chuang 2010; Watrous 2018)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Wilde 2017, *Quantum Information Theory*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Uhlmann 1976](https://doi.org/10.1016/0034-4877(76)90060-4), *The “transition probability” in the state space of a *-algebra*; [Bures 1969](https://doi.org/10.1090/s0002-9947-1969-0236719-2), *An extension of Kakutani's theorem on infinite product measures to the tensor product of semifinite w*-algebras*; [Fuchs & van de Graaf 1999](https://doi.org/10.1109/18.761271), *Cryptographic distinguishability measures for quantum-mechanical states*; [Watrous 2012](https://doi.org/10.48550/arxiv.1207.5726), *Simpler semidefinite programs for completely bounded norms*


### Bosonic Continuous-Variable Gaussian Quantum Channels and Superchannels

`PaperLib.InformationTheory.QuantumChannel.GaussianChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/GaussianChannel.lean) · 62 public theorems · 14 definitions · 798 lines

This module formalizes finite-mode continuous-variable bosonic Gaussian quantum channels and Gaussian superchannels via their phase-space linear transformations, additive noise matrices, and displacements, following Caruso, Eisert, Giovannetti, and Holevo (2008), *New J. Phys.* 10, 083030, Serafini (2017), *Quantum Continuous Variables*, CRC Press, and Xu (2021), *Phys. Lett. A* 387, 127028.

**Main declarations**

- `QuantumInformation.GaussianChannel`: bosonic Gaussian channels $\phi(K, M, \mathbf{d})$ on mode index type `μ` with symmetric noise matrix $M$ satisfying complete positivity $M + i\Omega_\mu - i K \Omega_\mu K^{\mathrm{T}} \ge 0$.
- `QuantumInformation.GaussianChannel.apply`, `QuantumInformation.GaussianChannel.charFun_apply`, `QuantumInformation.GaussianChannel.ext_apply`: action on `GaussianState μ`, characteristic function transformation law, and faithful action extensionality across Gaussian states.
- `QuantumInformation.GaussianChannel.id`, `QuantumInformation.GaussianChannel.comp`, `QuantumInformation.GaussianChannel.const`, `QuantumInformation.GaussianChannel.attenuator`, `QuantumInformation.GaussianChannel.pureLossy`, `QuantumInformation.GaussianChannel.prod`, `QuantumInformation.GaussianChannel.tensorId`: identity, composition, replacer/constant, single-mode thermal attenuator and pure lossy, tensor product, and partial tensor-with-identity Gaussian channels.
- `QuantumInformation.GaussianSuperchannel`, `QuantumInformation.GaussianSuperchannel.apply`, `QuantumInformation.GaussianSuperchannel.apply_eq_comp`: bosonic Gaussian superchannels $\Phi(A, E, Y, \boldsymbol{\nu})$, symplectic orthogonality of $E$, pre-processing and post-processing Gaussian channels, and Xu's channel-composition factorization theorem.

**Literature-linked results**

- *theorem, exact match* — Multi-mode bosonic Gaussian channels (K, M, d) with complete positivity M + i(Ω - K Ω Kᵀ) ≥ 0 and attenuator/tensor operations. (9 declarations; Caruso, Eisert, Giovannetti & Holevo 2008; Serafini 2017; Weedbrook, Pirandola, García-Patrón et al. 2012)
- *theorem, close match* — Bosonic Gaussian superchannels transforming Gaussian channels via pre/post Gaussian channels. (5 declarations; Xu 2020; De Palma, Mari, Giovannetti & Holevo 2015)
- *theorem, close match* — Characteristic-function action, semigroup composition, and Xu's pre/post-channel factorization for Gaussian superchannels. (7 declarations; Caruso, Eisert, Giovannetti & Holevo 2008; Serafini 2017; Xu 2020; De Palma, Mari, Giovannetti & Holevo 2015)

**Sources**: Serafini 2017, *Quantum Continuous Variables: A Primer of Theoretical Methods*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [Caruso, Eisert, Giovannetti & Holevo 2008](https://doi.org/10.1088/1367-2630/10/8/083030), *Multi-mode bosonic Gaussian channels*; [Weedbrook, Pirandola, García-Patrón et al. 2012](https://doi.org/10.1103/revmodphys.84.621), *Gaussian quantum information*; [Xu 2020](https://doi.org/10.1016/j.physleta.2020.127028), *Coherence of quantum Gaussian channels*; [De Palma, Mari, Giovannetti & Holevo 2015](https://doi.org/10.1063/1.4921265), *Normal form decomposition for Gaussian-to-Gaussian superoperators*


### Partial Transposition, Separability, and Simon's Criterion for Bosonic Gaussian States

`PaperLib.InformationTheory.QuantumChannel.GaussianSeparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/GaussianSeparability.lean) · 52 public theorems · 14 definitions · 1,484 lines

This module develops partial transposition, Gaussian separability, and the Simon–Werner–Wolf separability criterion for finite-mode continuous-variable bosonic Gaussian quantum states:

1. **Multi-mode partial transposition and Gaussian separability**: `QuantumInformation.bipartiteTimeRev` ($I_{2N_A} \oplus \Sigma_{N_B}$), `QuantumInformation.sympFormPT` ($\Omega_A \oplus (-\Omega_B)$), `QuantumInformation.GaussianState.partialTransposeCov`, the positive-partial-transpose predicate `QuantumInformation.GaussianState.IsPPT`, and `QuantumInformation.GaussianState.IsGaussianSeparable` ($\Gamma \ge \Gamma_A \oplus \Gamma_B$). We prove `QuantumInformation.GaussianState.IsGaussianSeparable.isPPT` for all finite mode pairs, symmetry under `GaussianState.swap`, and violation of PPT (and hence separability) by every nonzero-squeezing `GaussianState.twoModeSqueezed` state.
2. **Williamson spectral uncertainty criterion and Simon's criterion**: for any positive definite matrix $P$, $P + i J_n \ge 0$ if and only if every symplectic eigenvalue satisfies $\nu_i(P) \ge 1$. For two-mode Gaussian states (`Fin 1 ⊕ Fin 1`), we define the block extractors `covBlockA`, `covBlockB`, `covBlockC`, and invariants `simonInvariant` and `simonHalfInvariant`, and prove Simon's criterion `QuantumInformation.GaussianState.isPPT_fin_one_iff_simon` and its half-covariance form `QuantumInformation.GaussianState.isPPT_fin_one_iff_simonHalf`.
3. **Simon–Werner–Wolf sufficiency**: every two-mode PPT Gaussian state is Gaussian separable (`QuantumInformation.GaussianState.isGaussianSeparable_fin_one_iff_isPPT`), proved via $2 \times 2$ symplectic Cholesky symmetrization, elementary $\mathrm{SO}(2)$ singular-value diagonalization, and the explicit quadratic-vertex covariance witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`bipartiteTimeRev`, `bipartiteTimeRev_def`, `bipartiteTimeRev_apply`, `bipartiteTimeRev_transpose`, `bipartiteTimeRev_mul_self`, `sympFormPT`, `sympFormPT_def`, `sympFormPT_apply`, `sympFormPT_eq_mul`, `sympFormPT_transpose`, `sympFormPT_mul_self`, `GaussianState.partialTransposeCov`, `GaussianState.partialTransposeCov_def`, `GaussianState.partialTransposeCov_apply`, `GaussianState.partialTransposeCov_isSymm`, `GaussianState.partialTransposeCov_posDef`, `GaussianState.IsPPT`, `GaussianState.isPPT_def`, `GaussianState.isPPT_iff`, `GaussianState.isPPT_iff_sympFormPT`, `GaussianState.IsGaussianSeparable`, `GaussianState.isGaussianSeparable_def`, `GaussianState.isGaussianSeparable_iff`, `GaussianState.IsGaussianSeparable.isPPT`, `GaussianState.prod_isGaussianSeparable`, `GaussianState.prod_isPPT`, `GaussianState.IsPPT.swap`, `GaussianState.IsGaussianSeparable.swap`, `GaussianState.not_isPPT_twoModeSqueezed`, `GaussianState.not_isGaussianSeparable_twoModeSqueezed`, `covBlockA`, `covBlockB`, `covBlockC`, `covBlockA_def`, `covBlockB_def`, `covBlockC_def`, `covBlockA_apply`, `covBlockB_apply`, `covBlockC_apply`, `simonInvariant` …

**Literature-linked results**

- *theorem, exact match* — Phase-space partial transposition, Gaussian separability Γ ≥ Γ_A ⊕ Γ_B, PPT predicate, and Simon's Sp(2,R)⊗Sp(2,R) invariant. (10 declarations; Simon 2000; Werner & Wolf 2001; Serafini 2017)
- *theorem, exact match* — Multi-mode separability ⇒ PPT, Williamson symplectic uncertainty criterion, and (1+1)-mode Simon–Werner–Wolf sufficiency. (7 declarations; Simon 2000; Werner & Wolf 2001; Peres 1996; Horodecki, Horodecki & Horodecki 1996)

**Sources**: Serafini 2017, *Quantum Continuous Variables: A Primer of Theoretical Methods*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [Simon 2000](https://doi.org/10.1103/physrevlett.84.2726), *Peres-Horodecki Separability Criterion for Continuous Variable Systems*; [Werner & Wolf 2001](https://doi.org/10.1103/physrevlett.86.3658), *Bound Entangled Gaussian States*; [Peres 1996](https://doi.org/10.1103/physrevlett.77.1413), *Separability Criterion for Density Matrices*; [Horodecki, Horodecki & Horodecki 1996](https://doi.org/10.1016/s0375-9601(96)00706-2), *Separability of mixed states: necessary and sufficient conditions*; [Williamson 1936](https://doi.org/10.2307/2371062), *On the Algebraic Problem Concerning the Normal Forms of Linear Dynamical Systems*


### Bosonic Continuous-Variable Gaussian Quantum States

`PaperLib.InformationTheory.QuantumChannel.GaussianState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/GaussianState.lean) · 51 public theorems · 13 definitions · 1,042 lines

This module formalizes finite-mode continuous-variable bosonic Gaussian quantum states via their phase-space covariance matrices and displacement vectors, following Serafini (2017), *Quantum Continuous Variables*, CRC Press, Weedbrook et al. (2012), *Rev. Mod. Phys.* 84, 621–669, and Braunstein and van Loock (2005), *Rev. Mod. Phys.* 77, 513–577.

**Main declarations**

- `QuantumInformation.omegaBlock`, `QuantumInformation.sigmaBlock`: single-mode $2 \times 2$ symplectic matrix $\Omega = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ and time-reversal reflection $\Sigma = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.
- `QuantumInformation.sympForm`, `QuantumInformation.timeRev`: multi-mode symplectic form $\Omega_\mu = \bigoplus_{k \in \mu} \Omega$ and time-reversal matrix $\Sigma_\mu = \bigoplus_{k \in \mu} \Sigma$ on phase space $\mu \times \mathrm{Fin}\, 2$.
- `QuantumInformation.posSemidef_ofReal_add_I_smul_iff`: for real symmetric $A$ and real skew-symmetric $B$, $A + i B \ge 0$ if and only if $\|\mathbf{w}^{\dagger} B \mathbf{w}\| \le \mathrm{Re}(\mathbf{w}^{\dagger} A \mathbf{w})$ for all complex vectors $\mathbf{w}$.
- `QuantumInformation.GaussianState`: continuous-variable Gaussian states $\rho(\Gamma, \mathbf{d})$ with real symmetric covariance matrix $\Gamma$ satisfying the Robertson–Schrödinger uncertainty relation $\Gamma + i\Omega_\mu \ge 0$.
- `QuantumInformation.GaussianState.charFun`, `QuantumInformation.GaussianState.cov_posDef`: characteristic function $\chi_\rho(z) = \exp(-\frac{1}{4} z^{\mathrm{T}}\Gamma z + i\mathbf{d}^{\mathrm{T}} z)$ and strict positive definiteness $\Gamma > 0$.
- `QuantumInformation.GaussianState.vacuum`, `QuantumInformation.GaussianState.displacedVacuum`, `QuantumInformation.GaussianState.prod`, `QuantumInformation.GaussianState.swap`, `QuantumInformation.GaussianState.twoModeSqueezed`: vacuum, coherent/displaced vacuum, bipartite product, party-swapped, and two-mode squeezed Gaussian states.

**Literature-linked results**

- *theorem, exact match* — Multi-mode symplectic form Ω_μ, time-reversal Σ_μ, Gaussian characteristic function, and vacuum/two-mode squeezed states. (13 declarations; Serafini 2017; Weedbrook, Pirandola, García-Patrón et al. 2012; Braunstein & van Loock 2005)
- *theorem, exact match* — Strict positivity of covariance matrices from Γ + iΩ_μ ≥ 0 and canonical covariance laws. (6 declarations; Serafini 2017; Weedbrook, Pirandola, García-Patrón et al. 2012; Arvind, Dutta, Mukunda & Simon 1995)

**Sources**: Serafini 2017, *Quantum Continuous Variables: A Primer of Theoretical Methods*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [Weedbrook, Pirandola, García-Patrón et al. 2012](https://doi.org/10.1103/revmodphys.84.621), *Gaussian quantum information*; [Braunstein & van Loock 2005](https://doi.org/10.1103/revmodphys.77.513), *Quantum information with continuous variables*; [Arvind, Dutta, Mukunda & Simon 1995](https://doi.org/10.1007/bf02848172), *The real symplectic groups in quantum mechanics and optics*


### Generalized Quantum Channels, Stinespring Dilations, and Trace Duality

`PaperLib.InformationTheory.QuantumChannel.GeneralizedChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/GeneralizedChannel.lean) · 57 public theorems · 7 definitions · 1,392 lines

This module develops the Stinespring–Naimark dilation theory, normal multiplication representations, generalized dual channels, exact trace-class duality, and complementary-channel operator graph theorems for operator-valued POVM densities `P : QuantumInfo.OperatorDensityPOVM H ν` on an arbitrary complex Hilbert space `H` and arbitrary measure space `(Ω, ν)`:

1. **Stinespring–Naimark dilation isometry (`OperatorDensityPOVM.stinespringIsometry`)**: continuity of `CFC.sqrt` on the positive operator cone yields `L²(ν; H)`-membership of `ω ↦ CFC.sqrt (P ω) ξ`, producing a linear isometry `V : H →L[ℂ] (Ω →₂[ν] H)` satisfying `V† ∘L V = 1`.
2. **Normal multiplication representation (`QuantumInfo.tensorFieldCLM`, `QuantumInfo.lpMulLeft`)**: pointwise action `(x, f) ↦ (ψ ↦ (ω ↦ f ω • x (ψ ω)))` on `Ω →₂[ν] H`, establishing bilinearity, adjoint compatibility `(tensorFieldCLM x f)† = tensorFieldCLM (x†) (star f)`, multiplicativity, and the unital `⋆`-representation `QuantumInfo.lpMulLeftStarAlgHom` of `L^∞(ν)`.
3. **Generalized quantum channel dual and trace duality (`OperatorDensityPOVM.dualChannelOp`, `OperatorDensityPOVM.dualChannelTensor`)**: unitality, complete positivity at every matrix order `k : ℕ`, ultraweak continuity, and exact trace-class duality `tr(ρ ∘L Φ*(x ⊗ f)) = ∫ ω, f ω * tr(P(ω)^{1/2} ρ P(ω)^{1/2} x) dν(ω)` with the sharp nuclear-norm variation bound `‖f‖_∞ ‖ρ‖₁ ‖x‖` and state normalization.
4. **Quantum-classical channel and complementary operator graph (`OperatorDensityPOVM.hatPsiStar`)**: identification `P.hatPsiStar f = P.weakIntegral f`, complete positivity, ultraweak continuity, and equality of the norm and ultraweak closures of `range P.hatPsiStar` with `P.normOperatorGraph` and `P.ultraweakOperatorGraph`, yielding the Knill–Laflamme quantum anticlique equivalence `IsQuantumAnticlique (range P.hatPsiStar) K ↔ IsQuantumAnticlique P.ultraweakOperatorGraph K`.

**Main declarations**

- `QuantumInfo.instStarOrderedRingLpTop`: canonical `StarOrderedRing` structure on `Lp ℂ ∞ ν` compatible with almost-everywhere order.
- `QuantumInfo.OperatorDensityPOVM.stinespringIsometry`, `QuantumInfo.OperatorDensityPOVM.inner_stinespringIsometry`, `QuantumInfo.OperatorDensityPOVM.isometry_stinespringIsometry`, `QuantumInfo.OperatorDensityPOVM.adjoint_comp_stinespringIsometry`: Stinespring–Naimark dilation isometry of a POVM density.
- `QuantumInfo.tensorFieldCLM`, `QuantumInfo.lpMulLeft`, `QuantumInfo.adjoint_tensorFieldCLM`, `QuantumInfo.tensorFieldCLM_comp`, `QuantumInfo.lpMulLeftStarAlgHom`: normal multiplication representation on `Ω →₂[ν] H`.
- `QuantumInfo.OperatorDensityPOVM.dualChannelOp`, `QuantumInfo.OperatorDensityPOVM.dualChannelTensor`, `QuantumInfo.OperatorDensityPOVM.inner_dualChannelTensor`, `QuantumInfo.OperatorDensityPOVM.dualChannelOp_map_nonneg`, `QuantumInfo.OperatorDensityPOVM.continuous_ultraweak_dualChannelOp`: generalized Heisenberg channel, complete positivity, and ultraweak continuity.
- `QuantumInfo.OperatorDensityPOVM.integrable_trace_dualChannelTensor`, `QuantumInfo.OperatorDensityPOVM.integral_norm_trace_dualChannelTensor_le`, `QuantumInfo.OperatorDensityPOVM.operatorTrace_comp_dualChannelTensor`, `QuantumInfo.OperatorDensityPOVM.integral_operatorTrace_sqrt_comp_sqrt`: exact trace-class duality, nuclear-norm variation estimate, and trace preservation.
- `QuantumInfo.OperatorDensityPOVM.hatPsiStar`, `QuantumInfo.OperatorDensityPOVM.hatPsiStar_apply_eq_weakIntegral`, `QuantumInfo.OperatorDensityPOVM.hatPsiStar_map_nonneg`, `QuantumInfo.OperatorDensityPOVM.continuous_ultraweak_hatPsiStar`, `QuantumInfo.OperatorDensityPOVM.topologicalClosure_range_hatPsiStar_eq_normOperatorGraph`, `QuantumInfo.OperatorDensityPOVM.ultraweakClosure_range_hatPsiStar_eq_ultraweakOperatorGraph`, `QuantumInfo.OperatorDensityPOVM.isQuantumAnticlique_range_hatPsiStar_iff`, `QuantumInfo.exists_stinespringIsometry_and_hatPsiStar_witness`: quantum-classical channel, complementary operator graph theorems, quantum anticlique equivalence, and concrete witness.

**Literature-linked results**

- *theorem, close match* — Stinespring–Naimark dilation isometry into L²(ν; H), normal multiplication action, dual channel, and complementary map Ψ̂*. (7 declarations; Stinespring 1955; Paulsen 2003; Duan, Severini & Winter 2012; Weaver 2021)
- *theorem, close match* — Normal ultraweak continuity, trace duality, operator-graph range closures, and anticlique characterization via Ψ̂*. (11 declarations; Stinespring 1955; Paulsen 2003; Duan, Severini & Winter 2012; Weaver 2021)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*; [Duan, Severini & Winter 2012](https://doi.org/10.1109/tit.2012.2221677), *Zero-Error Communication via Quantum Channels, Noncommutative Graphs, and a Quantum Lovász Number*; [Weaver 2021](https://doi.org/10.1007/s12220-020-00578-w), *Quantum Graphs as Quantum Relations*


### Hermitian-Preserving Maps, HPTP Maps, and CPTP Difference Decompositions

`PaperLib.InformationTheory.QuantumChannel.HermitianPreserving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/HermitianPreserving.lean) · 33 public theorems · 2 definitions · 724 lines

Theory of Hermitian-preserving (self-adjoint-preserving) and Hermitian-preserving trace-preserving (HPTP) linear maps on finite-dimensional matrix C⋆-algebras `CStarMatrix n n ℂ`:

1. **Hermitian-preserving linear maps**: `QuantumInformation.IsHermitianPreserving` (`Φ` maps self-adjoint matrices to self-adjoint matrices), together with equivalent characterizations via `Matrix.IsHermitian`, `⋆`-equivariance (`Φ (star X) = star (Φ X)`), and self-adjointness of the Choi–Jamiołkowski matrix (`blockNonUnitalStarAlgEquiv (choiMatrix Φ)`), plus closure under identity, composition, real linear combinations, and complete positivity.
2. **HPTP maps and Choi characterization**: `QuantumInformation.IsHPTP` (`IsHermitianPreserving Φ ∧ IsTracePreserving Φ`), the Choi partial-trace characterization of trace preservation (`QuantumInformation.isTracePreserving_iff_choiMatrix`) and HPTP maps (`QuantumInformation.isHPTP_iff_choiMatrix`), closure under identity, composition, and real affine combinations (`c₁ • Φ₁ - c₂ • Φ₂` with `c₁ - c₂ = 1`), and membership of every `QuantumChannel`.
3. **Choi action formula and CPTP difference decomposition**: the left partial-trace formula recovering `Φ X` from `Xᵀ` and the Choi matrix (`CStarMatrix.apply_eq_partialTraceLeft_transpose_mul_choi`), and the explicit Jordan–Choi quasiprobability decomposition (`QuantumInformation.exists_quantumChannel_sub_decomposition` and `QuantumInformation.isHPTP_iff_exists_quantumChannel_sub`) expressing any HPTP map as `c₁ • N₁ - c₂ • N₂` for nonnegative reals `c₁ - c₂ = 1` and quantum channels `N₁, N₂`.
4. **Non-degenerate witnesses**: the transpose map `CStarMatrix.transposeLinearMap` is HPTP on any finite index type (`QuantumInformation.isHPTP_transposeLinearMap`) yet fails complete positivity whenever the dimension is nontrivial (`QuantumInformation.exists_isHPTP_not_cp_fin_two` and `QuantumInformation.exists_isHPTP_not_cp_of_nontrivial`).

**Main declarations**

- `CStarMatrix.isSelfAdjoint_iff_isHermitian`, `CStarMatrix.apply_eq_partialTraceLeft_transpose_mul_choi`.
- `QuantumInformation.IsHermitianPreserving`, `QuantumInformation.isHermitianPreserving_def`, `QuantumInformation.isHermitianPreserving_iff`, `QuantumInformation.isHermitianPreserving_iff_forall_isHermitian`, `QuantumInformation.isHermitianPreserving_iff_map_star`, `QuantumInformation.isHermitianPreserving_iff_choiMatrix`, `QuantumInformation.isHermitianPreserving_iff_isHermitian_choiMatrix`, `CompletelyPositiveMap.isHermitianPreserving`.
- `QuantumInformation.IsHPTP`, `QuantumInformation.isHPTP_def`, `QuantumInformation.isHPTP_iff`, `QuantumInformation.isTracePreserving_iff_choiMatrix`, `QuantumInformation.isTracePreserving_iff_trace_choiMatrix`, `QuantumInformation.isHPTP_iff_choiMatrix`, `QuantumInformation.QuantumChannel.isHPTP`, `QuantumInformation.isHPTP_id`, `QuantumInformation.IsHPTP.comp`, `QuantumInformation.IsHPTP.sub_smul`.
- `QuantumInformation.exists_quantumChannel_sub_decomposition`, `QuantumInformation.isHPTP_iff_exists_quantumChannel_sub`.
- `QuantumInformation.isHPTP_transposeLinearMap`, `QuantumInformation.exists_isHPTP_not_cp_of_nontrivial`, `QuantumInformation.exists_isHPTP_not_cp_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Hermitian-preserving (star-equivariant) and Hermitian-preserving trace-preserving (HPTP) superoperators. (2 declarations; Choi 1975; Jamiołkowski 1972; Regula, Takagi & Gu 2021)
- *theorem, exact match* — Choi Hermiticity criterion for HP maps and exact CPTP difference decomposition of arbitrary HPTP maps. (7 declarations; Choi 1975; Jamiołkowski 1972; Regula, Takagi & Gu 2021; Watrous 2018)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Jamiołkowski 1972](https://doi.org/10.1016/0034-4877(72)90011-0), *Linear transformations which preserve trace and positive semidefiniteness of operators*; [Regula, Takagi & Gu 2021](https://doi.org/10.22331/q-2021-08-09-522), *Operational applications of the diamond norm and related measures in quantifying the non-physicality of quantum maps*


### Heterogeneous Bosonic Gaussian Channels and Symplectic Symmetry Covariance

`PaperLib.InformationTheory.QuantumChannel.HetGaussianChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/HetGaussianChannel.lean) · 43 public theorems · 24 definitions · 1,019 lines

This module generalizes bosonic Gaussian quantum channels to heterogeneous input/output mode sets `μ → ν` (`QuantumInformation.HetGaussianChannel`), develops their compositional and bipartite calculus (identity, composition, affine symplectic unitaries, subsystem partial trace, ancilla preparation, tensor products, and displacement-centering channels), and formalizes symplectic phase-space group representations (`QuantumInformation.SymplecticPhaseRep`), passive and squeezed passive representations, Table I phase-space tensor invariance, exact covariance characterizations, transpose invariance under commutant normalizers, and Type-1 / Type-2 phase-space asymmetry.

**Main declarations**

- `QuantumInformation.HetGaussianChannel`, `QuantumInformation.HetGaussianChannel.apply`, `QuantumInformation.HetGaussianChannel.charFun_apply`, `QuantumInformation.HetGaussianChannel.ext_apply`, `QuantumInformation.HetGaussianChannel.equivHomogeneous`: heterogeneous bosonic Gaussian channels $\mathcal{E}(X, Y, \boldsymbol{\xi})$ from `μ` to `ν`, action on `GaussianState`, characteristic function transformation, action extensionality, and equivalence with `GaussianChannel μ` when `μ = ν`.
- `QuantumInformation.HetGaussianChannel.id`, `QuantumInformation.HetGaussianChannel.comp`, `QuantumInformation.HetGaussianChannel.const`, `QuantumInformation.HetGaussianChannel.ofSymplectic`, `QuantumInformation.HetGaussianChannel.zeroDisp`, `QuantumInformation.HetGaussianChannel.discardRight`, `QuantumInformation.HetGaussianChannel.appendRight`, `QuantumInformation.HetGaussianChannel.prod`, `QuantumInformation.GaussianState.center`, `QuantumInformation.HetGaussianChannel.center_apply`: algebraic channel operations, subsystem discarding/appending, and the displacement-removing identity $\mathcal{D}^{(1)}(\mathcal{E}(\rho)) = \mathcal{E}_0(\mathcal{D}^{(1)}(\rho))$.
- `QuantumInformation.SymplecticPhaseRep`, `QuantumInformation.SymplecticPhaseRep.timeRevConj`, `QuantumInformation.SymplecticPhaseRep.directSum`, `QuantumInformation.SymplecticPhaseRep.IsPassive`, `QuantumInformation.SymplecticPhaseRep.IsSqueezedPassive`: phase-space symplectic representations of a group `G`, time-reversed and bipartite representations, passive and squeezed passive representations, and existence of invariant pure Gaussian states.
- `QuantumInformation.SymplecticPhaseRep.isInvGaussianState_iff`, `QuantumInformation.SymplecticPhaseRep.isInvHamMat_iff_omega_conj`, `QuantumInformation.SymplecticPhaseRep.isInvHamMat_iff_commute_sympForm_mul`, `QuantumInformation.HetGaussianChannel.isCovariant_iff`, `QuantumInformation.commute_transpose_of_squeezedPassive_normalizer`: exact phase-space invariance and covariance characterizations and transpose invariance under commutant normalizers.
- `QuantumInformation.SymplecticPhaseRep.HasType1Asymmetry`, `QuantumInformation.SymplecticPhaseRep.HasType2Asymmetry`, `QuantumInformation.HetGaussianChannel.not_hasType1Asymmetry_apply`, `QuantumInformation.HetGaussianChannel.not_hasType2Asymmetry_apply`: Type-1 and Type-2 phase-space asymmetry and non-generation under covariant Gaussian channels.

**Literature-linked results**

- *theorem, close match* — Heterogeneous Gaussian channels μ → ν, symplectic group representations, squeezed-passive symmetry, and covariance predicates. (24 declarations; Caruso, Eisert, Giovannetti & Holevo 2008; De Palma, Mari, Giovannetti & Holevo 2015; Serafini 2017)
- *theorem, close match* — Existence of invariant pure Gaussian states for squeezed-passive reps, covariance criteria, and asymmetry obstruction laws. (9 declarations; Serafini 2017; Caruso, Eisert, Giovannetti & Holevo 2008; De Palma, Mari, Giovannetti & Holevo 2015)

**Sources**: Serafini 2017, *Quantum Continuous Variables: A Primer of Theoretical Methods*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [Caruso, Eisert, Giovannetti & Holevo 2008](https://doi.org/10.1088/1367-2630/10/8/083030), *Multi-mode bosonic Gaussian channels*; [De Palma, Mari, Giovannetti & Holevo 2015](https://doi.org/10.1063/1.4921265), *Normal form decomposition for Gaussian-to-Gaussian superoperators*


### Hilbert–Schmidt Geometry, Trace Norm, Hockey–Stick Divergence, and Trace Contraction

`PaperLib.InformationTheory.QuantumChannel.HilbertSchmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/HilbertSchmidt.lean) · 46 public theorems · 4 definitions · 962 lines

Flags: 1 formalization caveat

Finite-dimensional Hilbert–Schmidt geometry, spectral positive part `Matrix.posPart`, trace-norm bridges to `Matrix.traceNorm` (`DaySo`), closed-form qubit trace norm, Hockey–Stick divergence `Matrix.hockeyStick` with data processing and pure-state extremality, and the trace-distance contraction coefficient `InformationTheory.traceContractCoeff` for quantum channels.

**Main declarations**

- **Positive part, trace norm & Hilbert–Schmidt geometry (`Matrix`)**: `Matrix.posPart`, `Matrix.posPart_def`, `Matrix.posPart_posSemidef`, `Matrix.posPart_isHermitian`, `Matrix.posPart_zero`, `Matrix.PosSemidef.posPart_eq`, `Matrix.IsHermitian.posPart_eq_zero_of_neg_posSemidef`, `Matrix.IsHermitian.posPart_sub_posPart_neg`, `Matrix.IsHermitian.posPart_add_posPart_neg`, `Matrix.IsHermitian.posPart_mul_posPart_neg`, `Matrix.IsHermitian.le_posPart`, `Matrix.posPart_smul_of_nonneg`, `Matrix.IsHermitian.traceNorm_eq_schattenNorm_one`, `Matrix.traceNorm_smul_real`, `Matrix.IsHermitian.traceNorm_eq_add_trace_posPart`, `Matrix.IsHermitian.traceNorm_eq_two_mul_trace_posPart`, `Matrix.traceNorm_fin_two_traceless_hermitian`, `Matrix.abs_re_trace_conjTranspose_mul_le_schattenNorm_two`, `Matrix.IsHermitian.traceNorm_le_sqrt_card_mul_schattenNorm_two`, `Matrix.IsHermitian.re_trace_mul_le_trace_posPart`, `Matrix.IsHermitian.re_trace_posPart_le_of_le_posSemidef`, `Matrix.IsHermitian.re_trace_posPart_le_of_le`, `Matrix.IsHermitian.re_trace_posPart_add_le`.
- **Hockey–Stick divergence & extremality (`Matrix`)**: `Matrix.hockeyStick`, `Matrix.hockeyStick_def`, `Matrix.hockeyStick_nonneg`, `Matrix.hockeyStick_self_of_one_le`, `Matrix.hockeyStick_le_of_le`, `Matrix.hockeyStick_le_trace_left`, `Matrix.hockeyStick_one_eq_half_traceNorm`, `Matrix.hockeyStick_le_half_traceNorm`, `Matrix.hockeyStick_map_le`, `Matrix.hockeyStick_le_mul_of_pure`, `Matrix.hockeyStick_le_mul_of_traceNorm_le`.
- **Trace-distance contraction coefficient (`InformationTheory`)**: `InformationTheory.traceContractCoeff`, `InformationTheory.traceContractCoeff_def`, `InformationTheory.traceContractCoeff_nonneg`, `InformationTheory.traceContractCoeff_le_one`, `InformationTheory.traceContractCoeff_le_of_bound`, `InformationTheory.le_traceContractCoeff_of_witness`, `InformationTheory.traceNorm_map_sub_le_traceContractCoeff`, `InformationTheory.hockeyStick_le_mul_of_traceContractCoeff`, `InformationTheory.traceContractCoeff_comp_le`, `InformationTheory.traceContractCoeff_eq_pure`, `InformationTheory.traceContractCoeff_id_fin_two`, `InformationTheory.traceContractCoeff_replacer_fin_two`, `InformationTheory.exists_traceContractCoeff_lt_one_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Spectral positive part X_+, quantum Hockey–Stick divergence E_s(A||B), and trace-distance contraction coefficient η_tr(N). (3 declarations; Frenkel 2023; Ruskai 1994; Nielsen & Chuang 2010)
- *theorem, exact match* — Hockey–Stick data processing, pure-state extremality, and Dobrushin–Ruskai pure-state characterization of trace contraction. (12 declarations; Ruskai 1994; Frenkel 2023; Nielsen & Chuang 2010)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; Wilde 2017, *Quantum Information Theory*; [Frenkel 2023](https://doi.org/10.22331/q-2023-09-07-1102), *Integral formula for quantum relative entropy implies data processing inequality*; [Ruskai 1994](https://doi.org/10.1142/s0129055x94000407), *Beyond strong subadditivity? Improved bounds on the contraction of generalized relative entropy*


### Frenkel Hockey–Stick Integral Formula for Positive Definite Matrices

`PaperLib.InformationTheory.QuantumChannel.HockeyStickIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/HockeyStickIntegral.lean) · 4 public theorems · 1 definitions · 1,223 lines

Continuity of the Hockey–Stick divergence in the threshold parameter and Frenkel's improper Hockey–Stick integral representation of quantum relative entropy for positive definite equal-trace matrices, proved under standard Lean axioms via Sylvester inertia, Fubini-Tonelli, and dominated convergence.

**Main declarations**

- `Matrix.continuous_hockeyStick`: continuity of `s ↦ Matrix.hockeyStick s A B` for Hermitian matrices.
- `Matrix.PosDef.lintegral_hockeyStick_eq`: Lebesgue integral of the weighted Hockey–Stick divergence equals `ENNReal.ofReal (RCLike.re (A * (cfc Real.log A - cfc Real.log B)).trace)`.
- `Matrix.PosDef.relativeEntropy_eq_lintegral_hockeyStick`: Frenkel's Hockey–Stick integral representation in `EReal` for equal-trace positive definite matrices.
- `Matrix.PosDef.relativeEntropy_eq_lintegral_hockeyStick_fin_two`: non-vacuity witness on diagonal `Fin 2` positive definite density matrices.

**Literature-linked results**

- *theorem, exact match* — Frenkel integral formula for Umegaki relative entropy of positive definite equal-trace matrices via Hockey–Stick divergences. (4 declarations; Frenkel 2023)

**Sources**: Ohya & Petz 1993, *Quantum Entropy and Its Use*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Frenkel 2023](https://doi.org/10.22331/q-2023-09-07-1102), *Integral formula for quantum relative entropy implies data processing inequality*


### Homodyne Quantum Filtering Operators and Mean-Field Lattice Generators

`PaperLib.InformationTheory.QuantumChannel.HomodyneFiltering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/HomodyneFiltering.lean) · 42 public theorems · 8 definitions · 838 lines

Finite-dimensional operators and analytic bounds for homodyne quantum trajectories and mean-field open quantum spin systems on a finite local Hilbert space index `β`:

1. **Single-site Lindblad dissipator**: `QuantumInformation.singleLindbladian` (`_def`, `_apply`) specializing `QuantumInformation.lindbladian` to a single jump operator `L`, with trace annihilation, involution compatibility, Hermiticity preservation, and the trace-norm bound `‖singleLindbladian L ρ‖₁ ≤ 2 ‖L‖² ‖ρ‖₁`.
2. **Nonlinear homodyne innovation operator**: `QuantumInformation.homodyneInnovationOp` (`_def`, `_apply`) given by `L * ρ + ρ * Lᴴ - Tr((L + Lᴴ) * ρ) • ρ`, with involution compatibility, Hermiticity preservation, trace annihilation on unit-trace states, and the quadratic trace-norm bound `‖homodyneInnovationOp L ρ‖₁ ≤ 2 ‖L‖ ‖ρ‖₁ (1 + ‖ρ‖₁)`.
3. **Fréchet derivative, quadratic remainder, Lipschitz bound, and trace adjoint**: `QuantumInformation.homodyneInnovationDeriv` and `QuantumInformation.homodyneInnovationDerivAdjoint` (`_def`, `_apply`) with trace formulas, exact quadratic expansion `homodyneInnovationOp_add`, the sharp trace-norm bound `‖homodyneInnovationDeriv L γ ξ‖₁ ≤ 2 ‖L‖ (1 + 2 ‖γ‖₁) ‖ξ‖₁`, the local Lipschitz estimate `traceNorm_homodyneInnovationOp_sub_le`, and exact trace duality `trace_mul_homodyneInnovationDeriv`.
4. **Bipartite mean-field contraction and exchange-symmetric kernels**: `QuantumInformation.bipartiteMeanFieldOp` (`_def`, `_apply`) mapping `ρ` to `Tr₂(A * (1 ⊗ₖ ρ))` with operator-norm control `‖bipartiteMeanFieldOp A ρ‖ ≤ ‖A‖ ‖ρ‖₁`, Hermiticity preservation, partial-trace commutator factorization, and `QuantumInformation.IsExchangeSymmetricKernel`.
5. **Mean-field Hamiltonian and multi-site Lindbladian**: `QuantumInformation.meanFieldHamiltonian` and `QuantumInformation.multiSiteLindbladian` on `Fin N → β` with Hermiticity preservation, trace annihilation, and concrete `Fin 2` witnesses.

**Main declarations**

- `QuantumInformation.singleLindbladian` (`_def`, `_apply`, `trace_singleLindbladian`, `singleLindbladian_conjTranspose`, `isHermitian_singleLindbladian`, `traceNorm_singleLindbladian_le`).
- `QuantumInformation.homodyneInnovationOp` (`_def`, `_apply`, `homodyneInnovationOp_conjTranspose`, `isHermitian_homodyneInnovationOp`, `trace_homodyneInnovationOp_of_trace_one`, `traceNorm_homodyneInnovationOp_le`).
- `QuantumInformation.homodyneInnovationDeriv` (`_def`, `_apply`, `homodyneInnovationDeriv_conjTranspose`, `trace_homodyneInnovationDeriv`, `traceNorm_homodyneInnovationDeriv_le`, `homodyneInnovationOp_add`, `traceNorm_homodyneInnovationOp_sub_le`).
- `QuantumInformation.homodyneInnovationDerivAdjoint` (`_def`, `_apply`, `trace_mul_homodyneInnovationDeriv`).
- `QuantumInformation.bipartiteMeanFieldOp` (`_def`, `_apply`, `l2OpNorm_bipartiteMeanFieldOp_le`, `isHermitian_bipartiteMeanFieldOp`, `partialTraceRight_mul_kronecker_eq_mul_bipartiteMeanFieldOp`, `partialTraceRight_kronecker_mul_eq_bipartiteMeanFieldOp_mul`, `partialTraceRight_commutator_kronecker_eq_commutator_bipartiteMeanFieldOp`).
- `QuantumInformation.IsExchangeSymmetricKernel` (`_def`, `_iff`).
- `QuantumInformation.meanFieldHamiltonian`, `QuantumInformation.multiSiteLindbladian` (`_def`, `_apply`, `isHermitian_meanFieldHamiltonian`, `trace_multiSiteLindbladian`, `isHermitian_multiSiteLindbladian`).
- `QuantumInformation.exists_homodyneFiltering_witnesses`.

**Literature-linked results**

- *theorem, close match* — Homodyne filtering innovation operator, its Fréchet derivative and adjoint, bipartite mean-field contraction, and multi-site Lindbladian. (8 declarations; Belavkin 1992; Barchielli & Belavkin 1991; Bouten, Van Handel & James 2007; Spohn 1980)
- *theorem, close match* — Sharp trace-norm and local Lipschitz bounds for homodyne innovations, trace duality, and partial-trace commutator factorization. (12 declarations; Belavkin 1992; Bouten, Van Handel & James 2007; Spohn 1980; de Bouard, Guo & Hérouard 2026)

**Sources**: Breuer & Petruccione 2002, *The Theory of Open Quantum Systems*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [Belavkin 1992](https://doi.org/10.1016/0047-259x(92)90042-e), *Quantum stochastic calculus and quantum nonlinear filtering*; [Barchielli & Belavkin 1991](https://doi.org/10.1088/0305-4470/24/7/022), *Measurements continuous in time and a posteriori states in quantum mechanics*; [Bouten, Van Handel & James 2007](https://doi.org/10.1137/060651239), *An Introduction to Quantum Filtering*; [Spohn 1980](https://doi.org/10.1103/revmodphys.52.569), *Kinetic equations from Hamiltonian dynamics: Markovian limits*; [de Bouard, Guo & Hérouard 2026](https://doi.org/10.1007/s00023-026-01700-4), *Infinite Dimensional Mean-Field Belavkin Equation: Well-posedness and Derivation*


### Quantum Observables (POVMs), Quantum Instruments, and Measurement Compatibility

`PaperLib.InformationTheory.QuantumChannel.Instrument` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Instrument.lean) · 51 public theorems · 18 definitions · 820 lines

Finite-dimensional positive operator-valued measures (POVMs), quantum instruments, and their joint-measurement compatibility theory on matrix C⋆-algebras `CStarMatrix n n ℂ`:

1. **Quantum observables (POVMs)**: `QuantumInformation.QuantumObservable` as a `Subtype` of positive-semidefinite effect families summing to `1`, with `FunLike` API, Born-rule outcome probabilities (`QuantumObservable.prob`), classical coin-flip observables (`QuantumObservable.trivial`), computational-basis projective measurements (`QuantumObservable.stdBasisProj`), and qubit `pauliZ` and `pauliX` observables.
2. **Observable–observable compatibility**: joint-POVM marginal realizability (`QuantumInformation.AreCompatibleObservables`), symmetry, compatibility with trivial observables, and the sharp `Fin 2` incompatibility witness `not_areCompatibleObservables_pauliZ_pauliX`.
3. **Quantum instruments**: `QuantumInformation.QuantumInstrument` as a `Subtype` of CP-map families summing to a trace-preserving channel, `totalChannel`, Heisenberg-dual `associatedObservable`, measurement implementation (`QuantumInstrument.Implements`) with Kraus and dual characterizations, and canonical constructors (`ofChannel`, `compChannel`, `measureAndPrepare`, `trivialOfChannel`).
4. **Observable–channel compatibility**: `QuantumInformation.AreObservableChannelCompatible` characterizing when a channel arises as the total channel of an instrument implementing a given observable, with compatibility for trivial observables and replacement channels, `Fin 2` non-trivial witnesses, and the no-measurement-without-disturbance witness `not_areObservableChannelCompatible_pauliZ_id`.

**Main declarations**

- `QuantumInformation.QuantumObservable`, `QuantumInformation.QuantumObservable.prob`, `QuantumInformation.QuantumObservable.trivial`, `QuantumInformation.QuantumObservable.stdBasisProj`, `QuantumInformation.QuantumObservable.pauliZ`, `QuantumInformation.QuantumObservable.pauliX`.
- `QuantumInformation.AreCompatibleObservables`, `QuantumInformation.AreCompatibleObservables.symm`, `QuantumInformation.trivial_areCompatibleObservables`, `QuantumInformation.not_areCompatibleObservables_pauliZ_pauliX`.
- `QuantumInformation.QuantumInstrument`, `QuantumInformation.QuantumInstrument.totalChannel`, `QuantumInformation.QuantumInstrument.associatedObservable`, `QuantumInformation.QuantumInstrument.Implements`, `QuantumInformation.QuantumInstrument.implements_iff_associatedObservable`, `QuantumInformation.QuantumInstrument.implements_schrodingerKraus_iff`, `QuantumInformation.QuantumInstrument.ofChannel`, `QuantumInformation.QuantumInstrument.compChannel`, `QuantumInformation.QuantumInstrument.measureAndPrepare`, `QuantumInformation.QuantumInstrument.trivialOfChannel`.
- `QuantumInformation.AreObservableChannelCompatible`, `QuantumInformation.trivial_areObservableChannelCompatible`, `QuantumInformation.areObservableChannelCompatible_replace`, `QuantumInformation.exists_compatibleObservableChannel_fin_two`, `QuantumInformation.not_areObservableChannelCompatible_pauliZ_id`.

**Literature-linked results**

- *theorem, exact match* — Bundled POVMs, quantum instruments, associated observables/channels, measure-and-prepare instruments, and compatibility predicates. (16 declarations; Davies & Lewis 1970; Ozawa 1984; Heinosaari & Ziman 2012)
- *theorem, exact match* — Instrument implementation criteria, incompatibility of Pauli Z and X POVMs, and no-information-without-disturbance witness (Z vs Id). (9 declarations; Davies & Lewis 1970; Ozawa 1984; Ozawa 2003; Holevo 1998)

**Sources**: Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Davies & Lewis 1970](https://doi.org/10.1007/bf01647093), *An operational approach to quantum probability*; [Ozawa 1984](https://doi.org/10.1063/1.526000), *Quantum measuring processes of continuous observables*; [Ozawa 2003](https://doi.org/10.1142/s0219749903000437), *Uncertainty principle for quantum instruments and computing*; [Holevo 1998](https://doi.org/10.1063/1.532385), *Radon–Nikodym derivatives of quantum instruments*; [Heinosaari, Miyadera & Ziman 2016](https://doi.org/10.1088/1751-8113/49/12/123001), *An invitation to quantum incompatibility*


### Kraus Representations, Stinespring Dilations, and Canonical Quantum Channels

`PaperLib.InformationTheory.QuantumChannel.KrausStinespring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/KrausStinespring.lean) · 22 public theorems · 3 definitions · 424 lines

Kraus operator-sum characterizations and representations for quantum channels (`IsCPTP`) over `ℂ`, unitary Stinespring dilations, and canonical unitary conjugation and partial-trace quantum channels built directly on `PaperLib.InformationTheory.QuantumEntropy.QuantumChannels`, `PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.Defs`, and `PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.ReducedChannel` under standard Lean axioms.

**Main declarations**

- **Kraus operator-sum superoperators**: `QuantumChannel.isCompletelyPositive_krausChannel`, `QuantumChannel.isTracePreserving_krausChannel_iff`, `QuantumChannel.isCPTP_krausChannel_iff`, `QuantumChannel.exists_kraus_of_isCPTP`.
- **Stinespring dilations**: `QuantumChannel.stinespringSuperoperator`, `QuantumChannel.stinespringSuperoperator_def`, `QuantumChannel.stinespringSuperoperator_apply`, `QuantumChannel.isCompletelyPositive_stinespringSuperoperator`, `QuantumChannel.isTracePreserving_stinespringSuperoperator`, `QuantumChannel.isCPTP_stinespringSuperoperator`, `QuantumChannel.exists_stinespring_of_isCPTP`.
- **Canonical unitary and partial-trace channels**: `QuantumChannel.isCompletelyPositive_unitaryMap`, `QuantumChannel.isTracePreserving_unitaryMap`, `QuantumChannel.partialTraceRightLinearMap`, `QuantumChannel.partialTraceRightLinearMap_def`, `QuantumChannel.partialTraceRightLinearMap_apply`, `QuantumChannel.isCompletelyPositive_partialTraceRightLinearMap`, `QuantumChannel.isTracePreserving_partialTraceRightLinearMap`, `QuantumChannel.isCPTP_partialTraceRightLinearMap`, `QuantumChannel.partialTraceLeftLinearMap`, `QuantumChannel.partialTraceLeftLinearMap_def`, `QuantumChannel.partialTraceLeftLinearMap_apply`, `QuantumChannel.isCompletelyPositive_partialTraceLeftLinearMap`, `QuantumChannel.isTracePreserving_partialTraceLeftLinearMap`, `QuantumChannel.isCPTP_partialTraceLeftLinearMap`.

**Literature-linked results**

- *theorem, exact match* — Unitary Stinespring dilation superoperator and partial-trace linear maps. (3 declarations; Stinespring 1955; Kraus 1971; Nielsen & Chuang 2010)
- *theorem, exact match* — Kraus operator-sum theorem and unitary Stinespring dilation theorem for arbitrary CPTP maps. (7 declarations; Kraus 1971; Stinespring 1955; Choi 1975)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*; [Kraus 1971](https://doi.org/10.1016/0003-4916(71)90108-4), *General state changes in quantum theory*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*


### Finite-Dimensional GKSL Lindblad Generators and Quantum Dynamical Semigroups

`PaperLib.InformationTheory.QuantumChannel.Lindblad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Lindblad.lean) · 42 public theorems · 11 definitions · 1,476 lines

For finite-dimensional matrix algebras `Matrix n n 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`), this module develops the Gorini–Kossakowski–Sudarshan–Lindblad (GKSL) generator theory of continuous-time quantum dynamical semigroups `t ↦ expSuperop t L`:

1. **Lindblad terms, Kossakowski dissipators, and commutator derivations**: `Matrix.lindbladTerm`, `Matrix.lindbladTermLinearMap`, `Matrix.lindbladDissipator`, `Matrix.commutatorDerivation`, and the complex Hamiltonian GKSL generator `Matrix.gkslGenerator`, together with trace-annihilation and star-preservation laws.
2. **Superoperator exponentials and semigroup calculus**: `Matrix.expSuperop`, the semigroup law `expSuperop_add`, derivative rules `hasDerivAt_expSuperop_apply` and `hasDerivAt_expSuperop_entry`, and the trace-preservation and star-preservation characterizations `isTracePreservingMap_expSuperop_iff` and `isStarPreservingMap_expSuperop_iff`.
3. **Sufficiency over `ℝ` and `ℂ`**: For any skew-Hermitian `K : Matrix n n 𝕜` (`Kᴴ = -K`) and positive semidefinite Kossakowski matrix `α : Matrix ι ι 𝕜`, `expSuperop t (commutatorDerivation K + lindbladDissipator α F)` is completely positive and trace-preserving for all `0 ≤ t`.
4. **Full GKSL equivalence over `ℂ`**: `Matrix.isQuantumChannel_expSuperop_iff_exists_gksl` (and its `2 ≤ Fintype.card n` and diagonalized jump-operator corollaries), characterizing generators of quantum-channel semigroups on `Matrix n n ℂ` for `[Nonempty n]`, plus `Fin 2` sanity and sharpness witnesses.

**Main declarations**

- `Matrix.lindbladTerm`, `Matrix.lindbladTermLinearMap`, `Matrix.lindbladDissipator`, `Matrix.commutatorDerivation`, `Matrix.gkslGenerator`.
- `Matrix.expSuperop`, `Matrix.expSuperop_zero`, `Matrix.expSuperop_add`, `Matrix.hasDerivAt_expSuperop_apply`, `Matrix.isTracePreservingMap_expSuperop_iff`, `Matrix.isStarPreservingMap_expSuperop_iff`.
- `Matrix.isCompletelyPositiveMap_unitaryChannel`, `Matrix.isCompletelyPositiveMap_expSuperop_of_lindblad`, `Matrix.isTracePreservingMap_expSuperop_of_lindblad`, `Matrix.isQuantumChannel_expSuperop_gkslGenerator`.
- `Matrix.isQuantumChannel_expSuperop_iff_exists_gksl`, `Matrix.isQuantumChannel_expSuperop_iff_exists_gksl_of_two_le_card`, `Matrix.isQuantumChannel_expSuperop_iff_exists_lindblad_jump`.
- `Matrix.exists_gkslGenerator_qubit_witness`, `Matrix.exists_isStarPreserving_traceZero_not_cp_expSuperop_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Lindblad dissipator, Hamiltonian commutator derivation, GKSL generator, and matrix-exponential semigroup Φ_t = exp(t L). (6 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976)
- *theorem, exact match* — GKSL characterization theorem: exp(t L) is CPTP for all t ≥ 0 iff L has Gorini–Kossakowski–Sudarshan–Lindblad form. (10 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976)

**Sources**: Breuer & Petruccione 2002, *The Theory of Open Quantum Systems*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*; [Gorini, Kossakowski & Sudarshan 1976](https://doi.org/10.1063/1.522979), *Completely positive dynamical semigroups of N-level systems*


### Partial Transpose, Flat Choi Operators, and the Quantum Link Product

`PaperLib.InformationTheory.QuantumChannel.LinkProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/LinkProduct.lean) · 109 public theorems · 8 definitions · 1,014 lines

Matrix-algebraic and quantum-information calculus for bipartite operators and sequential channel composition:

1. **Partial transpose** (`Matrix.partialTransposeFst`, `Matrix.partialTransposeSnd`): linearity, involution, commutation to full transpose, Kronecker, trace, and Hermiticity APIs.
2. **Vectorization & rank-one Choi operators** (`Matrix.vecKet`, `Matrix.choiRankOne`): Hermiticity, positive semidefiniteness, trace/partial-trace formulas, and the quadratic trace identity against tensor-product pure projectors.
3. **Link product** (`Matrix.linkProduct`, `Matrix.linkProductLeft`, `Matrix.linkProductRight`): partial-trace equivalence, bilinearity, continuity, commutativity, associativity, disjoint-system Kronecker reduction, rank-one composition, and Hermiticity/PSD preservation.
4. **Flat-matrix Choi bridge** (`QuantumInformation.choiOperator`): Kraus expansion, Choi's theorem, trace-preservation criterion, input-output action, and channel composition as link product.
5. **Non-degenerate `Fin 2` witnesses**: Bell-state partial transpose failure, non-commuting PSD link product, and Pauli-X self-composition.

**Main declarations**

- `Matrix.partialTransposeFst`, `Matrix.partialTransposeSnd`, `Matrix.partialTransposeFst_partialTransposeSnd`, `Matrix.IsHermitian.partialTransposeFst`, `Matrix.IsHermitian.partialTransposeSnd`.
- `Matrix.vecKet`, `Matrix.choiRankOne`, `Matrix.posSemidef_choiRankOne`, `Matrix.trace_choiRankOne`, `Matrix.partialTraceRight_choiRankOne`, `Matrix.choiRankOne_unitary_trace`, `Matrix.vecMulVec_star_eq_transpose`, `Matrix.trace_choiRankOne_mul_kronecker_vecMulVec`, `Matrix.trace_choiRankOne_mul_kronecker_conj_vecMulVec`.
- `Matrix.linkProduct`, `Matrix.linkProductLeft`, `Matrix.linkProductRight`, `Matrix.linkProduct_eq_partialTrace`, `Matrix.linkProductLeft_eq_partialTraceLeft`, `Matrix.linkProductRight_eq_partialTraceRight`, `Matrix.continuous_linkProduct`, `Matrix.linkProduct_comm`, `Matrix.linkProduct_assoc`, `Matrix.linkProduct_punit`, `Matrix.linkProduct_choiRankOne`, `Matrix.trace_linkProductLeft`, `Matrix.IsHermitian.linkProduct`, `Matrix.PosSemidef.linkProduct`, `Matrix.PosSemidef.linkProductLeft`, `Matrix.PosSemidef.linkProductRight`.
- `QuantumInformation.choiOperator`, `QuantumInformation.choiOperator_schrodingerKrausLinearMap`, `QuantumInformation.choiOperator_posSemidef_iff_exists_cp`, `QuantumInformation.QuantumChannel.choiOperator_posSemidef`, `QuantumInformation.isTracePreserving_iff_partialTraceRight_choiOperator_eq_one`, `QuantumInformation.QuantumChannel.partialTraceRight_choiOperator`, `QuantumInformation.apply_eq_linkProductLeft_choiOperator`, `QuantumInformation.apply_eq_partialTraceLeft_choiOperator`, `QuantumInformation.choiOperator_comp`, `QuantumInformation.QuantumChannel.choiOperator_comp`.
- `Matrix.exists_posSemidef_not_posSemidef_partialTransposeSnd_fin_two`, `Matrix.exists_noncomm_posSemidef_linkProduct_fin_two`, `QuantumInformation.exists_nonid_quantumChannel_linkProduct_self_eq_choi_id_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Partial transposes, rank-one Choi operators, flat Choi operators, and Chiribella–D'Ariano–Perinotti quantum link product. (8 declarations; Peres 1996; Jamiołkowski 1972; Choi 1975; Chiribella, D'Ariano & Perinotti 2009)
- *theorem, exact match* — Partial transpose involutivity, Hermiticity preservation, and non-positivity witness on entangled qubit states. (3 declarations; Peres 1996; Horodecki, Horodecki & Horodecki 1996)
- *theorem, exact match* — Commutativity, associativity, PSD closure of the link product, Choi–Jamiołkowski theorem, and channel-composition link identity. (9 declarations; Chiribella, D'Ariano & Perinotti 2009; Chiribella, D'Ariano & Perinotti 2008; Choi 1975; Jamiołkowski 1972)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Peres 1996](https://doi.org/10.1103/physrevlett.77.1413), *Separability Criterion for Density Matrices*; [Jamiołkowski 1972](https://doi.org/10.1016/0034-4877(72)90011-0), *Linear transformations which preserve trace and positive semidefiniteness of operators*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Chiribella, D'Ariano & Perinotti 2009](https://doi.org/10.1103/physreva.80.022339), *Theoretical framework for quantum networks*; [Horodecki, Horodecki & Horodecki 1996](https://doi.org/10.1016/s0375-9601(96)00706-2), *Separability of mixed states: necessary and sufficient conditions*; [Chiribella, D'Ariano & Perinotti 2008](https://doi.org/10.1103/physrevlett.101.060401), *Quantum Circuit Architecture*


### Finite-Dimensional Quantum States and Quantum Channels

`PaperLib.InformationTheory.QuantumChannel.MatrixChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/MatrixChannel.lean) · 101 public theorems · 19 definitions · 1,406 lines

Pure states, density-matrix support and kernel stability, isometric invariance and block-diagonal direct-sum formulas for quantum entropies, Choi–Jamiołkowski correspondence, completely positive trace-preserving maps, bundled `InformationTheory.QuantumChannel`, Stinespring dilation, and minimal Kraus families, building on `PaperLib.InformationTheory.QuantumEntropy.Bipartite`.

**Main declarations**

- **Density matrices & pure states (`Matrix`)**: `Matrix.IsDensityMatrix.eigenvalues_nonneg`, `Matrix.IsDensityMatrix.le_one`, `Matrix.IsDensityMatrix.convexComb`, `Matrix.IsDensityMatrix.ker_convexComb_eq`, `Matrix.IsDensityMatrix.posDef_iff_ker_eq_bot`, `Matrix.IsDensityMatrix.unitary_conj`, `Matrix.IsDensityMatrix.kroneckerProd`, `Matrix.IsDensityMatrix.exists_pos_smul_le`, `Matrix.IsPureState`, `Matrix.isPureState_iff`, `Matrix.isPureState_iff_mul_self`, `Matrix.isPureState_iff_finrank_range_eq_one`, and `Fin 2` witnesses.
- **Entropy invariance & strict positivity (`Matrix`)**: `Matrix.IsHermitian.vonNeumannEntropy_isometry_conj`, `Matrix.IsHermitian.vonNeumannEntropy_unitary_conj`, `Matrix.relativeEntropy_isometry_conj`, `Matrix.relativeEntropy_unitary_conj`, `Matrix.IsDensityMatrix.relativeEntropy_pos_of_ne`, `Matrix.relativeEntropy_blockDiag_convexComb`.
- **Quantum channels (`InformationTheory`)**: `InformationTheory.choiMatrix`, `InformationTheory.choiMatrix_posSemidef_iff_cstarChoi_nonneg`, `InformationTheory.IsCompletelyPositive`, `InformationTheory.isCompletelyPositive_iff_exists_kraus`, `InformationTheory.IsTracePreserving`, `InformationTheory.isTracePreserving_iff_partialTraceRight_choiMatrix`, `InformationTheory.isTracePreserving_kraus_iff`, `InformationTheory.QuantumChannel`, `InformationTheory.cpLE`, `InformationTheory.IsStinespringIsometry`, `InformationTheory.complementaryOfIsometry`, `InformationTheory.QuantumChannel.exists_stinespringIsometry`, `InformationTheory.QuantumChannel.exists_kraus_linearIndependent`, and `Fin 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Choi matrix, CP and TP predicates, CP Loewner order, complementary channels, and bundled quantum channels. (18 declarations; Choi 1975; Kraus 1971; Stinespring 1955)
- *theorem, exact match* — Isometric invariance of quantum entropies, Choi PSD equivalence, minimal Kraus representations, Stinespring isometry, and transpose counterexample. (11 declarations; Choi 1975; Kraus 1971; Stinespring 1955; Peres 1996)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Wilde 2017, *Quantum Information Theory*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Kraus 1971](https://doi.org/10.1016/0003-4916(71)90108-4), *General state changes in quantum theory*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*; [Peres 1996](https://doi.org/10.1103/physrevlett.77.1413), *Separability Criterion for Density Matrices*


### Multipartite Subset Marginals, Two-Site Lifts, Connected Cumulants, and Empirical Marginals

`PaperLib.InformationTheory.QuantumChannel.MultipartiteCumulant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/MultipartiteCumulant.lean) · 73 public theorems · 12 definitions · 848 lines

Flags: 2 formalization caveats

Finite-dimensional multipartite partial traces over arbitrary index subsets, two-site operator lifts, two-body and three-body marginals, connected two-body and three-body quantum cumulants, empirical and leave-one-out single-site marginals, and concrete two-qubit witnesses. Re-exports `Matrix.piSplitSubset` and `Matrix.subMarginal` from `PaperLib.InformationTheory.QuantumEntropy.RenyiZero`.

**Main declarations**

- `Matrix.piSplitPair`, `Matrix.twoSiteLift`, `Matrix.pairMarginal`: two-site operator lift and two-body marginal `Γ^{(i,j)}` with trace duality and single-site partial-trace consistency.
- `Matrix.piSplitTriple`, `Matrix.tripleMarginal`: three-body marginal `Γ^{(i,j,k)}` with linearity, positivity, density-matrix closure, and product-state factorization.
- `Matrix.connectedPairCumulant`, `Matrix.slot13Embed`, `Matrix.connectedTripleCumulant`: connected two-body and three-body cumulants with tracelessness, vanishing single-site partial traces, and vanishing on product states `Matrix.piKronecker`.
- `Matrix.empiricalMarginal`, `Matrix.leaveOneOutMarginal`: empirical and leave-one-out single-site averages on `Fin N → β` with trace preservation and density-matrix closure.
- `Matrix.exists_connectedPairCumulant_witnesses`: concrete `Fin 2 → Fin 2` witnesses over `ℂ` for `|00⟩⟨00|` (`Δ^{(0,1)} = 0`) and the Bell state `(|00⟩ + |11⟩) / √2` (`Δ^{(0,1)} ≠ 0`).

**Literature-linked results**

- *theorem, close match* — Two- and three-body marginals, connected pair/triple quantum cumulants Δ^(i,j), Δ^(i,j,k), and empirical/leave-one-out marginals. (10 declarations; Spohn 1980; de Bouard, Guo & Hérouard 2026)
- *theorem, close match* — Tracelessness and marginal annihilation of connected cumulants, vanishing on product states, and Bell-state nonvanishing witness. (11 declarations; Spohn 1980; de Bouard, Guo & Hérouard 2026)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; Breuer & Petruccione 2002, *The Theory of Open Quantum Systems*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Spohn 1980](https://doi.org/10.1103/revmodphys.52.569), *Kinetic equations from Hamiltonian dynamics: Markovian limits*; [de Bouard, Guo & Hérouard 2026](https://doi.org/10.1007/s00023-026-01700-4), *Infinite Dimensional Mean-Field Belavkin Equation: Well-posedness and Derivation*


### Single-Qubit Pauli Operators, Depolarizing and Dephasing Channels, and Bell States

`PaperLib.InformationTheory.QuantumChannel.PauliDepolarizing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/PauliDepolarizing.lean) · 126 public theorems · 26 definitions · 1,440 lines

This module develops finite-dimensional qubit quantum channel infrastructure on `Matrix (Fin 2) (Fin 2) ℂ` and `Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ` over `ℂ`:

1. Single-qubit Pauli matrices `Matrix.pauliMatI`, `Matrix.pauliMatX`, `Matrix.pauliMatY`, `Matrix.pauliMatZ`, their involutory, Hermitian, and trace identities, and the exact Pauli twirl identity `Matrix.pauli_twirl_eq_trace_smul_one`.
2. Single-qubit depolarizing channels (`Matrix.qubitDepolarizingChannel`, `Matrix.qubitDepolarizingChannelReal`) and dephasing channels (`Matrix.dephasingChannel`, `Matrix.dephasingChannelReal`), Kraus sum representations (`Matrix.qubitDepolarizingKraus`), trace preservation, positive-semidefiniteness and density-matrix preservation, and exact semigroup composition and commutation laws.
3. Two-qubit tensor-product linear channels (`Matrix.twoQubitProdChannel`) acting on Kronecker products, composition, trace preservation, closed-form formulas for two-qubit depolarizing (`Matrix.twoQubitDepolarizing`, `Matrix.twoQubitDepolarizingReal`) and two-qubit dephasing (`Matrix.twoQubitDephasing`, `Matrix.twoQubitDephasingReal`), and density-matrix preservation.
4. The four Bell kets (`Matrix.bellKetPhiPlus`, `Matrix.bellKetPhiMinus`, `Matrix.bellKetPsiPlus`, `Matrix.bellKetPsiMinus`) and rank-one Bell density matrices (`Matrix.bellStatePhiPlus`, `Matrix.bellStatePhiMinus`, `Matrix.bellStatePsiPlus`, `Matrix.bellStatePsiMinus`), partial traces, overlap traces, exact closure of the Bell-diagonal family (`Matrix.bellDiagonalPsiState`, `Matrix.bellDiagonalPsiStateReal`), Bell fidelity contraction (`Matrix.re_trace_bellStatePsiPlus_mul_bellDiagonalPsiStateReal`), and positive and negative witnesses (`Matrix.exists_bellDiagonalPsiStateReal_witnesses`).

**Main declarations**

- `Matrix.pauliMatI`, `Matrix.pauliMatX`, `Matrix.pauliMatY`, `Matrix.pauliMatZ`, `Matrix.pauliMatX_eq_tauCeti_pauli`, `Matrix.pauliMatY_eq_tauCeti_pauli`, `Matrix.pauliMatZ_eq_tauCeti_pauli`, `Matrix.pauli_twirl_eq_trace_smul_one`.
- `Matrix.qubitDepolarizingChannel`, `Matrix.qubitDepolarizingChannelReal`, `Matrix.qubitDepolarizingKraus`, `Matrix.dephasingChannel`, `Matrix.dephasingChannelReal`, `Matrix.IsDensityMatrix.qubitDepolarizingChannelReal`, `Matrix.IsDensityMatrix.dephasingChannelReal`, `Matrix.qubitDepolarizingChannel_comm_dephasingChannel`, `Matrix.qubitDepolarizingChannel_comp`, `Matrix.dephasingChannel_comp`.
- `Matrix.twoQubitProdChannel`, `Matrix.twoQubitProdChannel_kronecker`, `Matrix.twoQubitProdChannel_comp`, `Matrix.trace_twoQubitProdChannel`, `Matrix.qubitDepolarizingChannelLM`, `Matrix.dephasingChannelLM`, `Matrix.twoQubitDepolarizing`, `Matrix.twoQubitDepolarizingReal`, `Matrix.twoQubitDephasing`, `Matrix.twoQubitDephasingReal`, `Matrix.twoQubitDepolarizing_apply`, `Matrix.twoQubitDephasing_apply`, `Matrix.twoQubitProdChannel_depolarizing_comp_dephasing`, `Matrix.IsDensityMatrix.twoQubitDepolarizingReal`, `Matrix.IsDensityMatrix.twoQubitDephasingReal`.
- `Matrix.bellKetPhiPlus`, `Matrix.bellKetPhiMinus`, `Matrix.bellKetPsiPlus`, `Matrix.bellKetPsiMinus`, `Matrix.bellStatePhiPlus`, `Matrix.bellStatePhiMinus`, `Matrix.bellStatePsiPlus`, `Matrix.bellStatePsiMinus`, `Matrix.bellDiagonalPsiState`, `Matrix.bellDiagonalPsiStateReal`, `Matrix.twoQubitDephasing_bellStatePsiPlus`, `Matrix.twoQubitDepolarizing_bellStatePsiPlus`, `Matrix.twoQubitDephasing_bellDiagonalPsiState`, `Matrix.twoQubitDepolarizing_bellDiagonalPsiState`, `Matrix.isDensityMatrix_bellDiagonalPsiStateReal`, `Matrix.re_trace_bellStatePsiPlus_mul_bellDiagonalPsiStateReal`, `Matrix.exists_bellDiagonalPsiStateReal_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Single-qubit Pauli matrices, depolarizing/dephasing channels, two-qubit product noise, Bell basis kets/states, and Bell-diagonal mixtures. (26 declarations; Nielsen & Chuang 2010; Bennett, DiVincenzo, Smolin & Wootters 1996)
- *theorem, exact match* — Pauli twirl identity, depolarizing Kraus threshold v ∈ [-1/3, 1], semigroup composition laws, and Bell-diagonal state evolution. (9 declarations; Bennett, DiVincenzo, Smolin & Wootters 1996; Nielsen & Chuang 2010; Watrous 2018)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; Wilde 2017, *Quantum Information Theory*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Bennett, DiVincenzo, Smolin & Wootters 1996](https://doi.org/10.1103/physreva.54.3824), *Mixed-state entanglement and quantum error correction*


### Sequential Projective Measurements and the Quantum Union Bound

`PaperLib.InformationTheory.QuantumChannel.QuantumUnionBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/QuantumUnionBound.lean) · 46 public theorems · 4 definitions · 936 lines

Theory of sequential orthogonal projections on arbitrary complex inner product spaces and sequential projective (Lüders) measurements on finite-dimensional matrix algebras:

1. **Hilbert-space sequential projections**: `QuantumInformation.seqProject` applying a finite list `P : List (H →ₗ[ℂ] H)` of linear endomorphisms sequentially from left to right, norm monotonicity, single-projection Pythagorean identity, Sen's sequential $L^2$ vector-disturbance bound (`norm_sub_seqProject_sq_le`), the O'Donnell–Venkateswaran / Gao quantum union bound (`quantum_union_bound`) with universal constant `4` on arbitrary complex inner product spaces (requiring neither completeness nor finite-dimensionality), and the commuting classical constant-`1` refinement (`commuting_projection_union_bound`).
2. **Matrix and C⋆-matrix sequential measurements**: `QuantumInformation.seqMeasureMatrix` and `QuantumInformation.seqMeasureCStarMatrix` implementing sequential Lüders updates `σ ↦ p * σ * pᴴ`, preservation of Hermiticity and positive semidefiniteness, Gram-factorization lifting of the quantum union bound to positive semidefinite matrices (`quantum_union_bound_posSemidef`), density matrices (`quantum_union_bound_isDensityMatrix`), and `CStarMatrix` states (`quantum_union_bound_cstarMatrix`), together with pairwise-commuting constant-`1` refinements.
3. **Single-projection exactness and qubit sharpness witness**: exact Born-rule equality for a single projection (`one_sub_re_trace_seqMeasureMatrix_singleton`) and the explicit `Fin 2` Hadamard/computational-basis counterexample (`not_classical_union_bound_pauliZ_pauliX` and `not_classical_union_bound_cstarMatrix`) proving that the classical constant `1` fails for noncommuting sequential quantum measurements.

**Main declarations**

- `QuantumInformation.seqProject`, `QuantumInformation.norm_seqProject_le`, `QuantumInformation.norm_seqProject_sq_le`, `QuantumInformation.norm_sq_sub_norm_seqProject_singleton_sq`, `QuantumInformation.norm_sub_seqProject_sq_le`, `QuantumInformation.quantum_union_bound`, `QuantumInformation.quantum_union_bound_of_isStarProjection`, `QuantumInformation.commuting_projection_union_bound`.
- `QuantumInformation.seqMeasureMatrix`, `QuantumInformation.posSemidef_seqMeasureMatrix`, `QuantumInformation.re_trace_seqMeasureMatrix_nonneg`, `QuantumInformation.re_trace_seqMeasureMatrix_le`, `QuantumInformation.re_trace_seqMeasureMatrix_le_one`, `QuantumInformation.quantum_union_bound_posSemidef`, `QuantumInformation.quantum_union_bound_isDensityMatrix`, `QuantumInformation.commuting_projection_union_bound_posSemidef`, `QuantumInformation.commuting_projection_union_bound_isDensityMatrix`.
- `QuantumInformation.seqMeasureCStarMatrix`, `QuantumInformation.ofMatrix_symm_seqMeasureCStarMatrix`, `QuantumInformation.seqMeasureCStarMatrix_nonneg`, `QuantumInformation.quantum_union_bound_cstarMatrix`.
- `QuantumInformation.trace_sub_trace_seqMeasureMatrix_singleton`, `QuantumInformation.one_sub_re_trace_seqMeasureMatrix_singleton`, `QuantumInformation.not_classical_union_bound_pauliZ_pauliX`, `QuantumInformation.not_classical_union_bound_cstarMatrix`.

**Literature-linked results**

- *theorem, exact match* — Sequential operator products and matrix/C*-matrix sequential Lüders measurement maps. (3 declarations; Gao 2015; O'Donnell & Venkateswaran 2022; Sen 2011)
- *theorem, exact match* — Sen's L² sequential disturbance inequality, Gao / O'Donnell–Venkateswaran constant-4 quantum union bound, commuting constant-1 refinement, and Pauli Z/X counterexample. (10 declarations; Gao 2015; O'Donnell & Venkateswaran 2022; Sen 2011; Lloyd, Giovannetti & Maccone 2011)

**Sources**: Wilde 2017, *Quantum Information Theory*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Gao 2015](https://doi.org/10.1103/physreva.92.052331), *Quantum union bounds for sequential projective measurements*; [O'Donnell & Venkateswaran 2022](https://doi.org/10.1137/1.9781611977066.25), *The Quantum Union Bound made easy*; [Sen 2011](https://doi.org/10.48550/arxiv.1109.0802), *Achieving the Han-Kobayashi inner bound for the quantum interference channel by sequential decoding*; [Lloyd, Giovannetti & Maccone 2011](https://doi.org/10.1103/physrevlett.106.250501), *Sequential Projective Measurements for Channel Decoding*


### Bipartite Pure-State Schmidt Rank, Support Projectors, and Tensor-Bond Rank Cut Bounds

`PaperLib.InformationTheory.QuantumChannel.SchmidtRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/SchmidtRank.lean) · 32 public theorems · 2 definitions · 554 lines

This module develops outer-product operators `Matrix.ketBraVec`, pure-state Schmidt rank `Matrix.schmidtRank` via `Matrix.unflattenBipartite`, reduced-state rank equality, support projectors, and tensor-bond matrix rank cut bounds over `ℝ` and `ℂ` (`[RCLike 𝕜]`).

**Main declarations**

- Outer-product density operators: `Matrix.ketBraVec`, `Matrix.ketBraVec_def`, `Matrix.ketBraVec_apply`, `Matrix.ketBraVec_zero`, `Matrix.isHermitian_ketBraVec`, `Matrix.posSemidef_ketBraVec`, `Matrix.trace_ketBraVec`, `Matrix.rank_ketBraVec_le_one`, `Matrix.rank_ketBraVec_eq_one_of_ne_zero`, `Matrix.mul_ketBraVec_mul`, `Matrix.ketBraVec_eq_pureVecDensity`.
- Bipartite reshaping & reduced-rank equality: `Matrix.partialTraceRight_ketBraVec_eq`, `Matrix.partialTraceLeft_ketBraVec_eq`, `Matrix.schmidtRank`, `Matrix.schmidtRank_def`, `Matrix.schmidtRank_zero`, `Matrix.rank_unflattenBipartite_eq_schmidtRank`, `Matrix.rank_partialTraceRight_ketBraVec_eq`, `Matrix.schmidtRank_le_left`, `Matrix.schmidtRank_le_right`, `Matrix.schmidtRank_product_le_one`.
- Support projectors & support rank ceiling: `Matrix.exists_supportProj_ketBraVec`, `Matrix.rank_kronecker_proj_sandwich_le`.
- Tensor-bond rank cut bounds: `Matrix.rank_sum_kronecker_ketBraVec_le`, `Matrix.rank_quantum_memory_cut_le`, `Matrix.ceil_sqrt_rank_le_of_quantum_memory_cut`, `Matrix.rank_classical_memory_cut_le`, `Matrix.rank_hybrid_memory_cut_le`.
- Concrete witnesses on `Fin 2 × Fin 2`: `Matrix.trace_ketBraVec_bellState`, `Matrix.schmidtRank_bellState`, `Matrix.schmidtRank_product_fin_two`, `Matrix.schmidtRank_zero_fin_two`, `Matrix.exists_schmidtRank_witnesses_fin_two`, `Matrix.exists_quantum_memory_cut_sharp_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Outer-product operator |ψ⟩⟨ψ| and bipartite pure-state Schmidt rank via coefficient-matrix reshaping. (2 declarations; Nielsen & Chuang 2010; Vidal 2003; Perez-Garcia, Verstraete, Wolf & Cirac 2006)
- *theorem, close match* — Equality of Schmidt rank and reduced-state rank, tensor-bond rank cut bounds (quantum, classical, hybrid), and Bell-state sharpness. (14 declarations; Vidal 2003; Perez-Garcia, Verstraete, Wolf & Cirac 2006; Nielsen & Chuang 2010)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Aubrun & Szarek 2017](https://doi.org/10.1090/surv/223), *Alice and Bob Meet Banach: The Interface of Asymptotic Geometric Analysis and Quantum Information Theory*; [Vidal 2003](https://doi.org/10.1103/physrevlett.91.147902), *Efficient Classical Simulation of Slightly Entangled Quantum Computations*; [Perez-Garcia, Verstraete, Wolf & Cirac 2006](https://doi.org/10.48550/arxiv.quant-ph/0608197), *Matrix Product State Representations*


### Sequential Quantum Combs and Unitary Circuit Chains

`PaperLib.InformationTheory.QuantumChannel.SequentialComb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/SequentialComb.lean) · 34 public theorems · 24 definitions · 985 lines

This module develops the finite-dimensional theory of sequential $m$-slot quantum combs on matrix C⋆-algebras `CStarMatrix n n ℂ`:

1. **Unitary channels, density-matrix prepending, basis reindexing, and Choi vectorization**: `QuantumInformation.QuantumChannel.ofUnitary`, `QuantumInformation.QuantumChannel.prependDensity`, `QuantumInformation.QuantumChannel.reindex`, `QuantumInformation.choiVec`, and `QuantumInformation.choiVecProj`, together with composition, Kronecker, pure-state, partial-trace factorization, and flattened-Choi laws.
2. **Sequential $m$-slot quantum combs**: `QuantumInformation.combInWire`, `QuantumInformation.combOutWire`, `QuantumInformation.SequentialComb`, `QuantumInformation.SequentialComb.composeChain`, `QuantumInformation.SequentialComb.eval`, and `QuantumInformation.SequentialComb.evalWithEffect`, modeling $m + 1$ adaptive memory teeth $\mathcal{V}_0, \dots, \mathcal{V}_m$ wired across $m$ slot operations $\mathcal{N}_0, \dots, \mathcal{N}_{m-1}$ with trace-out or post-selection on the final ancilla register.
3. **Unitary comb chains and canonical realizations**: `QuantumInformation.unitaryChainOp`, `QuantumInformation.SequentialComb.ofUnitaryTeeth`, `QuantumInformation.SequentialComb.eval_ofUnitaryTeeth`, `QuantumInformation.SequentialComb.evalWithEffect_ofUnitaryTeeth`, and `QuantumInformation.SequentialComb.idComb`, showing that sequential combs with unitary teeth and unitary slot inputs compose coherently via the matrix product of teeth and slot unitaries.

**Main declarations**

- `QuantumInformation.QuantumChannel.ofUnitary`, `QuantumInformation.QuantumChannel.prependDensity`, `QuantumInformation.QuantumChannel.reindex`, `QuantumInformation.choiVec`, `QuantumInformation.choiVecProj`, `QuantumInformation.block_choiMatrix_ofUnitary`.
- `QuantumInformation.combInWire`, `QuantumInformation.combOutWire`, `QuantumInformation.combOutWireCastEquiv`, `QuantumInformation.combOutWireLastEquiv`, `QuantumInformation.SequentialComb`, `QuantumInformation.SequentialComb.composeChain`, `QuantumInformation.SequentialComb.eval`, `QuantumInformation.SequentialComb.evalWithEffect`.
- `QuantumInformation.unitaryChainOp`, `QuantumInformation.SequentialComb.ofUnitaryTeeth`, `QuantumInformation.SequentialComb.evalWithEffect_ofUnitaryTeeth`, `QuantumInformation.SequentialComb.eval_ofUnitaryTeeth`, `QuantumInformation.SequentialComb.idComb`, `QuantumInformation.exists_sequentialComb_fin_two_unitary_witness`.

**Literature-linked results**

- *theorem, exact match* — Sequential m-slot quantum combs, wire-threaded evaluation against m channels, and unitary-tooth circuit combs. (18 declarations; Chiribella, D'Ariano & Perinotti 2008; Chiribella, D'Ariano & Perinotti 2009)
- *theorem, exact match* — Reduction of unitary-tooth sequential combs to global unitary conjugation and qubit comb witness. (7 declarations; Chiribella, D'Ariano & Perinotti 2008; Chiribella, D'Ariano & Perinotti 2009)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Chiribella, D'Ariano & Perinotti 2008](https://doi.org/10.1103/physrevlett.101.060401), *Quantum Circuit Architecture*; [Chiribella, D'Ariano & Perinotti 2009](https://doi.org/10.1103/physreva.80.022339), *Theoretical framework for quantum networks*


### Symplectic Quadratic-Form Infimum over Bosonic Gaussian States

`PaperLib.InformationTheory.QuantumChannel.SymplecticInfimum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/SymplecticInfimum.lean) · 10 public theorems · 3 definitions · 750 lines

Flags: 2 formalization caveats

This module establishes the variational infimum of Hermitian phase-space quadratic forms over the set of finite-mode bosonic continuous-variable Gaussian quantum states, following Palma, Mari, Giovannetti, and Holevo (2015), *J. Math. Phys.* 56, 052202, Lemma 3, and Serafini (2017), *Quantum Continuous Variables*, CRC Press.

**Main declarations**

- `QuantumInformation.two_mul_abs_dotProduct_sympForm_le`: symplectic Cauchy–Schwarz inequality $2 |\mathbf{u}^{\mathrm{T}}\Omega_\mu\mathbf{v}| \le \|\mathbf{u}\|^2 + \|\mathbf{v}\|^2$.
- `QuantumInformation.sympComplementProj`, `QuantumInformation.sympComplementProj_left`, `QuantumInformation.sympComplementProj_right`, `QuantumInformation.sympForm_mulVec_left_dotProduct_sympComplementProj`, `QuantumInformation.sympForm_mulVec_right_dotProduct_sympComplementProj`, `QuantumInformation.dotProduct_sympForm_mulVec_eq_add_sympComplementProj`, `QuantumInformation.sympComplementProj_props`: projection onto the $\Omega_\mu$-orthogonal complement of a non-degenerate two-dimensional symplectic subspace $\mathrm{span}\{\mathbf{x}, \mathbf{y}\}$ and its symplectic splitting law.
- `QuantumInformation.sympSplitMatrix`, `QuantumInformation.sympSplitMatrix_isSymm`, `QuantumInformation.sympSplitMatrix_quad`: symmetric covariance ansatz adapted to the symplectic subspace decomposition and its bilinear form identity.
- `QuantumInformation.GaussianState.le_quadForm`: Robertson–Schrödinger lower bound $\|\mathbf{w}^{\dagger}\Omega_\mu\mathbf{w}\| \le \mathrm{Re}(\mathbf{w}^{\dagger}\Gamma_\rho\mathbf{w})$.
- `QuantumInformation.GaussianState.exists_quadForm_lt_add`: $\varepsilon$-approximation of the symplectic lower bound by a bosonic Gaussian state on `μ`.
- `QuantumInformation.GaussianState.sInf_quadForm`: exact variational identity $\inf_{\rho \in \mathcal{GS}(\mu)} \mathrm{Re}(\mathbf{w}^{\dagger}\Gamma_\rho\mathbf{w}) = \|\mathbf{w}^{\dagger}\Omega_\mu\mathbf{w}\|$.

**Literature-linked results**

- *theorem, exact match* — Symplectic-complement projection and adapted real symmetric covariance ansatz for Lemma 3 of De Palma–Mari–Giovannetti–Holevo (2015). (2 declarations; De Palma, Mari, Giovannetti & Holevo 2015; Serafini 2017)
- *theorem, exact match* — Exact infimum inf_ρ Re(w† Γ_ρ w) = |w† Ω w| over Gaussian states (De Palma–Mari–Giovannetti–Holevo 2015, Lemma 3). (7 declarations; De Palma, Mari, Giovannetti & Holevo 2015; Serafini 2017)

**Sources**: Serafini 2017, *Quantum Continuous Variables: A Primer of Theoretical Methods*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [De Palma, Mari, Giovannetti & Holevo 2015](https://doi.org/10.1063/1.4921265), *Normal form decomposition for Gaussian-to-Gaussian superoperators*


### Symplectic Phase Space, Passive Unitary Isomorphism, and Pure Gaussian States

`PaperLib.InformationTheory.QuantumChannel.SymplecticPhaseSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/SymplecticPhaseSpace.lean) · 96 public theorems · 14 definitions · 1,298 lines

This module develops general continuous-variable phase-space algebra on arbitrary finite mode sets `μ` (`μ × Fin 2`), bridging interleaved mode coordinates with block $xp$-ordered coordinates (`Fin n ⊕ Fin n`), characterizing symplectic and passive (orthosymplectic) transformations, establishing the group correspondence $\mathrm{Sp}(\mu, \mathbb{R}) \cap \mathrm{O}(\mu, \mathbb{R}) \cong \mathrm{U}(\mu)$, proving characteristic-function injectivity and pure-state characterizations for `QuantumInformation.GaussianState`, and establishing noncommutative polynomial trace conservation laws under symmetry-commuting symplectic congruences.

**Main declarations**

- `QuantumInformation.gaussianCharFun_inj`, `QuantumInformation.GaussianState.ext_charFun`: uniqueness of symmetric covariance matrices and mean displacement vectors from their phase-space characteristic function.
- `QuantumInformation.phaseOrderEquiv`, `QuantumInformation.sympForm_submatrix_phaseOrderEquiv`, `QuantumInformation.modeDiag`, `QuantumInformation.modeSqueezingDiag`: coordinate equivalence `Fin n × Fin 2 ≃ Fin n ⊕ Fin n` connecting `sympForm (Fin n)` with `Matrix.symplecticJ n`, `Matrix.williamsonDiag`, and `Matrix.squeezingDiag`.
- `QuantumInformation.IsSymplecticMat`, `QuantumInformation.IsPassiveSymplecticMat`, `QuantumInformation.passiveOfUnitary`, `QuantumInformation.unitaryOfPassive`: symplectic and passive (orthosymplectic) matrices on `μ × Fin 2`, two-out-of-three characterizations, and the multiplicative correspondence between $\mathrm{U}(\mu)$ and passive symplectic matrices.
- `QuantumInformation.exists_modeWilliamsonDiag`, `QuantumInformation.GaussianState.exists_modeWilliamsonDiag_ge_one`, `QuantumInformation.exists_modeBlochMessiah`: mode-indexed Williamson normal form (with physical symplectic eigenvalue bound $\nu_i \ge 1$) and Bloch–Messiah Euler decomposition.
- `QuantumInformation.GaussianState.symplecticMap`, `QuantumInformation.GaussianState.IsPure`, `QuantumInformation.GaussianState.isPure_iff_isSymplecticMat`: affine symplectic action on Gaussian states and equivalence between purity $-\Gamma\Omega\Gamma\Omega = I$ and symplecticity of $\Gamma$.
- `QuantumInformation.phaseShiftBlock`, `QuantumInformation.u1PhaseRep`, `QuantumInformation.oneModeSqueezer`, `QuantumInformation.no_posDef_invariant_of_oneModeSqueezer`: single-mode phase rotations, multi-mode $\mathrm{U}(1)$ charge rotations, single-mode squeezers, and non-existence of squeezer-invariant positive-definite covariance matrices for $r \ne 0$.
- `QuantumInformation.trace_freeAlgebra_symplectic_congr`, `QuantumInformation.trace_pow_mul_symplectic_congr`, `QuantumInformation.trace_pow_mul_sympForm_mul_symplectic_congr`: noncommutative polynomial and power-trace conservation laws under symmetry-commuting symplectic congruences.

**Literature-linked results**

- *theorem, exact match* — Symplectic matrices, passive (orthosymplectic) transformations U(μ) ≃ Sp(μ) ∩ O(μ), pure Gaussian states, and squeezers. (14 declarations; Serafini 2017; Weedbrook, Pirandola, García-Patrón et al. 2012; Arvind, Dutta, Mukunda & Simon 1995)
- *theorem, exact match* — Gaussian characteristic-function injectivity, Sp∩O ≅ U correspondence, modewise Williamson and Bloch–Messiah theorems, and pure-state characterization. (9 declarations; Williamson 1936; Arvind, Dutta, Mukunda & Simon 1995; Weedbrook, Pirandola, García-Patrón et al. 2012; Braunstein & van Loock 2005)

**Sources**: Serafini 2017, *Quantum Continuous Variables: A Primer of Theoretical Methods*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [Weedbrook, Pirandola, García-Patrón et al. 2012](https://doi.org/10.1103/revmodphys.84.621), *Gaussian quantum information*; [Arvind, Dutta, Mukunda & Simon 1995](https://doi.org/10.1007/bf02848172), *The real symplectic groups in quantum mechanics and optics*; [Williamson 1936](https://doi.org/10.2307/2371062), *On the Algebraic Problem Concerning the Normal Forms of Linear Dynamical Systems*; [Braunstein & van Loock 2005](https://doi.org/10.1103/revmodphys.77.513), *Quantum information with continuous variables*


### Partial Trace, Kronecker Products, Channel Compatibility, and No-Cloning

`PaperLib.InformationTheory.QuantumChannel.Tensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/Tensor.lean) · 62 public theorems · 14 definitions · 1,477 lines

Tensor-product infrastructure for finite-dimensional quantum channels on matrix C⋆-algebras `CStarMatrix n n ℂ`:

1. **Partial trace maps**: `CStarMatrix.partialTraceRightLinearMap`, `CStarMatrix.partialTraceRightCP`, `CStarMatrix.partialTraceLeftLinearMap`, and `CStarMatrix.partialTraceLeftCP`, proved completely positive via explicit Kraus families and equipped with trace, Kronecker, identity, and Heisenberg-dual identities.
2. **Kronecker tensor product of CP maps**: `CompletelyPositiveMap.kroneckerLinearMap` and `CompletelyPositiveMap.kronecker`, proved completely positive via tensor-product Kraus operators, with matrix-unit, composition, linearity, and partial-trace compatibility laws.
3. **Product channels, compatibility, and no-cloning**: `QuantumInformation.QuantumChannel.partialTraceRight`, `QuantumInformation.QuantumChannel.partialTraceLeft`, `QuantumInformation.QuantumChannel.kronecker`, channel compatibility (`QuantumInformation.AreCompatibleChannels`) with post-processing closure, an unconditional proof of the no-cloning theorem (`QuantumInformation.not_areCompatibleChannels_id_self`), and explicit compatible and incompatible `Fin 2` qubit channel witnesses.

**Main declarations**

- `CStarMatrix.partialTraceRightLinearMap`, `CStarMatrix.partialTraceRightCP`, `CStarMatrix.partialTraceLeftLinearMap`, `CStarMatrix.partialTraceLeftCP`, `CStarMatrix.partialTraceRightCP_comp_dual_one`, `CStarMatrix.partialTraceLeftCP_comp_dual_one`, `CStarMatrix.dual_one_eq_of_forall_isDensityMatrix_partialTraceRight`, `CStarMatrix.dual_one_eq_of_forall_isDensityMatrix_partialTraceLeft`.
- `CompletelyPositiveMap.kroneckerLinearMap`, `CompletelyPositiveMap.kronecker`, `CompletelyPositiveMap.kronecker_comp`, `CompletelyPositiveMap.kronecker_id_id`, `CompletelyPositiveMap.partialTraceRightCP_comp_kronecker_of_isTracePreserving`, `CompletelyPositiveMap.partialTraceLeftCP_comp_kronecker_of_isTracePreserving`.
- `QuantumInformation.QuantumChannel.partialTraceRight`, `QuantumInformation.QuantumChannel.partialTraceLeft`, `QuantumInformation.QuantumChannel.kronecker`, `QuantumInformation.AreCompatibleChannels`, `QuantumInformation.not_areCompatibleChannels_id_self`, `QuantumInformation.QuantumChannel.pauliXConj`, `QuantumInformation.exists_compatibleChannels_fin_two`, `QuantumInformation.exists_distinct_incompatibleChannels_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Partial-trace and Kronecker tensor-product quantum channels on CStarMatrix algebras and channel compatibility. (12 declarations; Choi 1975; Heinosaari & Miyadera 2017; Watrous 2018)
- *theorem, exact match* — Tensor functoriality of quantum channels, channel compatibility symmetry, and non-self-compatibility of id (quantum no-broadcasting). (8 declarations; Heinosaari & Miyadera 2017; Heinosaari, Miyadera & Ziman 2016; Watrous 2018)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Heinosaari & Miyadera 2017](https://doi.org/10.1088/1751-8121/aa5f6b), *Incompatibility of quantum channels*; [Heinosaari, Miyadera & Ziman 2016](https://doi.org/10.1088/1751-8113/49/12/123001), *An invitation to quantum incompatibility*


### Unital Quantum Channels, Entropy Monotonicity, and Block-Uniform Dephasing

`PaperLib.InformationTheory.QuantumChannel.UnitalEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/UnitalEntropy.lean) · 47 public theorems · 8 definitions · 1,051 lines

Theory of unital quantum channels, entropy non-decrease under unital positive trace-preserving maps, complete orthogonal projection families and their block-uniform dephasing (pinching) channels, and continuity and local Lipschitz regularity of von Neumann entropy:

1. **Unital linear maps and quantum channels**: `QuantumInformation.IsUnital` and `QuantumInformation.QuantumChannel.IsUnital`, Heisenberg-dual and Kraus characterizations, equality of input and output dimensions for unital trace-preserving maps, and closure under identity, composition, and Kronecker tensor products.
2. **Von Neumann entropy monotonicity**: any positive, trace-preserving, unital linear map on `Matrix n n 𝕜` increases von Neumann entropy on positive semidefinite matrices and contracts Umegaki relative entropy with respect to `(Fintype.card n : ℝ)⁻¹ • 1`.
3. **Complete orthogonal projection families and block-uniform dephasing**: `Matrix.IsCompleteOrthProjFamily`, continuous functional calculus and explicit von Neumann entropy of block-scalar states, `Matrix.blockDephase`, `Matrix.blockDephaseLM`, and the unital quantum channel `QuantumInformation.QuantumChannel.blockDephase`.
4. **Continuity, positive-definite Lipschitz regularity, and sharpness**: continuity of `Matrix.vonNeumannEntropy` on Hermitian matrices, local Lipschitz bounds around the maximally mixed state `(Fintype.card n : ℝ)⁻¹ • 1`, and a `Fin 2` pure off-diagonal state whose entropy strictly increases under computational-basis dephasing.

**Main declarations**

- `QuantumInformation.IsUnital`, `QuantumInformation.isUnital_iff_isTracePreserving_dual`, `QuantumInformation.isUnital_schrodingerKrausMap_iff`, `QuantumInformation.card_eq_of_isTracePreserving_of_isUnital`, `QuantumInformation.QuantumChannel.IsUnital`, `QuantumInformation.QuantumChannel.vonNeumannEntropy_le_of_isUnital`, `QuantumInformation.QuantumChannel.relativeEntropy_inv_card_le_of_isUnital`.
- `Matrix.vonNeumannEntropy_le_of_unital_tracePreserving`, `Matrix.relativeEntropy_inv_card_smul_one_le_of_unital_tracePreserving`.
- `Matrix.IsCompleteOrthProjFamily`, `Matrix.IsCompleteOrthProjFamily.cfc_sum_smul`, `Matrix.IsCompleteOrthProjFamily.vonNeumannEntropy_sum_div_re_trace_smul`, `Matrix.blockDephase`, `Matrix.blockDephaseLM`, `QuantumInformation.QuantumChannel.blockDephase`.
- `Matrix.continuousOn_vonNeumannEntropy_unital_entropy`, `Matrix.exists_lipschitz_vonNeumannEntropy_inv_card_smul_one`, `Matrix.exists_lipschitz_vonNeumannEntropy_inv_card_smul_one_frobenius`, `QuantumInformation.exists_lipschitz_vonNeumannEntropy_inv_card_smul_one`, `Matrix.exists_pure_offDiag_vonNeumannEntropy_blockDephase_pos_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Unital quantum channels, complete orthogonal projection families, and block-uniform dephasing (pinching) maps. (6 declarations; Watrous 2018; Wilde 2017; Ohya & Petz 1993)
- *theorem, exact match* — Entropy non-decrease under unital PTP maps, relative-entropy contraction toward maximally mixed state, and pinching entropy increase. (7 declarations; Uhlmann 1977; Ohya & Petz 1993; Watrous 2018; Wilde 2017)
- *theorem, exact match* — Continuity and local Lipschitz bounds for von Neumann entropy in trace norm and Frobenius norm around the maximally mixed state. (4 declarations; Fannes 1973; Audenaert 2007)

**Sources**: Ohya & Petz 1993, *Quantum Entropy and Its Use*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Wilde 2017, *Quantum Information Theory*; [Bhatia 2009](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Uhlmann 1977](https://doi.org/10.1007/bf01609834), *Relative entropy and the Wigner-Yanase-Dyson-Lieb concavity in an interpolation theory*; [Fannes 1973](https://doi.org/10.1007/bf01646490), *A continuity property of the entropy density for spin lattice systems*; [Audenaert 2007](https://doi.org/10.1088/1751-8113/40/28/s18), *A sharp continuity estimate for the von Neumann entropy*


### Finite Fourier Transform and Weyl–Heisenberg Covariant Instruments

`PaperLib.InformationTheory.QuantumChannel.WeylCovariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumChannel/WeylCovariant.lean) · 49 public theorems · 8 definitions · 1,441 lines

Standard computational and Fourier-conjugate sharp POVMs on `ZMod d` for arbitrary positive dimension `d` (`[NeZero d]`), finite Fourier transform unitarity, Weyl–Heisenberg covariance and twirl identities, Weyl-covariant channels and uniqueness of their noise-weight distributions, Weyl–Heisenberg twirl-symmetrization of quantum instruments, and the classification of Weyl–Heisenberg covariant quantum instruments via positive operator-valued measures on `ZMod d` (`CaHeTo11`, Theorem 1).

**Main declarations**

- Standard and Fourier-conjugate bases & operators: `Matrix.stdProj`, `Matrix.stdProj_def`, `Matrix.stdProj_apply`, `Matrix.stdProj_eq_single`, `Matrix.isSharpPOVM_stdProj`, `Matrix.sum_rootOfUnity_mul`, `Matrix.fourierMatrix`, `Matrix.fourierMatrix_def`, `Matrix.fourierMatrix_apply`, `Matrix.fourierMatrix_conjTranspose_mul_self`, `Matrix.fourierMatrix_mul_conjTranspose_self`, `Matrix.fourierMatrix_mem_unitaryGroup`, `Matrix.fourierProj`, `Matrix.fourierProj_def`, `Matrix.fourierProj_apply`, `Matrix.posSemidef_fourierProj`, `Matrix.isSharpPOVM_fourierProj`, `Matrix.areMutuallyUnbiasedPOVMs_stdProj_fourierProj`.
- Weyl–Heisenberg covariance, Fourier relations, and channels: `Matrix.weylHeisenberg_conj_stdProj`, `Matrix.weylHeisenberg_conj_fourierProj`, `Matrix.weylHeisenberg_neg_swap_eq_fourier_conj`, `Matrix.weylHeisenberg_zero_left_eq_sum_stdProj`, `Matrix.stdProj_eq_sum_weylHeisenberg_zero_left`, `Matrix.weylHeisenberg_zero_right_eq_sum_fourierProj`, `Matrix.fourierProj_eq_sum_weylHeisenberg_zero_right`, `Matrix.sum_weylHeisenberg_conj_eq_card_smul`, `Matrix.weylCovariantChannel`, `Matrix.weylCovariantChannel_def`, `Matrix.weylCovariantChannel_apply`, `Matrix.weylCovariantChannel_injective`, `Matrix.depolarizingMap_eq_weylCovariantChannel`.
- Weyl–Heisenberg covariant instruments & classification: `Matrix.IsWeylCovariantInstrument`, `Matrix.isWeylCovariantInstrument_def`, `Matrix.isWeylCovariantInstrument_iff`, `Matrix.weylSymmetrizeInstrument`, `Matrix.weylSymmetrizeInstrument_def`, `Matrix.weylSymmetrizeInstrument_apply`, `Matrix.isQuantumInstrument_weylSymmetrizeInstrument`, `Matrix.isWeylCovariantInstrument_weylSymmetrizeInstrument`, `Matrix.isJointInstrument_weylSymmetrizeInstrument`, `Matrix.weylLOperator`, `Matrix.weylLOperator_def`, `Matrix.weylLOperator_apply`, `Matrix.weylLOperator_conjTranspose_mul_self`, `Matrix.weylLOperator_mul_conjTranspose_self`, `Matrix.weylLOperator_mem_unitaryGroup`, `Matrix.weylCovariantInstrumentOfMeasure`, `Matrix.weylCovariantInstrumentOfMeasure_def`, `Matrix.weylCovariantInstrumentOfMeasure_apply`, `Matrix.weylCovariantInstrumentOfMeasure_apply_eq_sum`, `Matrix.weylCovariantInstrumentOfMeasure_entry`, `Matrix.isWeylCovariantInstrument_weylCovariantInstrumentOfMeasure`, `Matrix.isQuantumInstrument_weylCovariantInstrumentOfMeasure_of`, `Matrix.weylCovariantInstrumentOfMeasure_adjointMap_one`, `Matrix.weylCovariantInstrumentOfMeasure_sum_eq_weylCovariantChannel`, `Matrix.eq_of_weylCovariantInstrumentOfMeasure_eq`, `Matrix.isWeylCovariantInstrument_iff_exists_measure`.

**Literature-linked results**

- *theorem, exact match* — Computational/Fourier sharp POVMs, Weyl twirl-symmetrization, and Carmeli–Heinosaari–Toigo parameterized Weyl-covariant instruments. (8 declarations; Carmeli, Heinosaari & Toigo 2011; Schwinger 1960)
- *theorem, exact match* — MUB property of standard and Fourier bases, Weyl twirl identity, and CaHeTo11 Theorem 1 classification of Weyl-covariant instruments. (9 declarations; Carmeli, Heinosaari & Toigo 2011; Haapasalo 2019; Schwinger 1960)

**Sources**: Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Carmeli, Heinosaari & Toigo 2011](https://doi.org/10.1088/1751-8113/44/28/285304), *Sequential measurements of conjugate observables*; [Schwinger 1960](https://doi.org/10.1073/pnas.46.4.570), *Unitary Operator Bases*; [Haapasalo 2019](https://doi.org/10.1007/s00023-019-00827-x), *Compatibility of Covariant Quantum Channels with Emphasis on Weyl Symmetry*


