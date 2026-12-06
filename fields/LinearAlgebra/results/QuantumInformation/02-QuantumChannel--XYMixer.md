# Quantum Information — QuantumChannel – XYMixer

Area `PaperLib.LinearAlgebra.QuantumInformation` of DeepMind's PaperLib: 123 modules, 6,353 public theorems, 1,213 definitions. This file is part 2 of 2 (44 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `QuantumChannel/Defs` | 124 | Quantum Channels, Operations, Instruments, and the Choi–Jamiołkowski Isomorphism |
| `QuantumChannel/DiamondNorm` | 19 | The Diamond Norm for Finite-Dimensional Quantum Superoperators |
| `QuantumChannel/DiamondNormSDP` | 13 | Choi Semidefinite Programming Duality and Density-Matrix Attainment for the Diamond Norm |
| `QuantumChannel/HilbertSchmidtNorm` | 46 | Hilbert–Schmidt Norm, Induced $2 \to 2$ Norm, and Adjoint for Quantum Superoperators |
| `QuantumChannel/NaturalRep` | 61 | Normalized Choi States, Kraus/Stinespring Forms, and Natural Representations of Channels |
| `QuantumChannel/ReducedChannel` | 55 | Reduced Quantum Channels, Diamond Distance, and Haar Average-Case Distance |
| `QuantumCircuit/AmplitudeEstimation` | 54 | Grover Amplitude Amplification, MLQAE Fisher Information, and Normalized DFT Scaling |
| `QuantumCircuit/Gates` | 121 | Elementary Quantum Gates, Controlled Operators, Multi-Qubit Circuits, and State Preparation |
| `QuantumCircuit/HadamardTest` | 63 | Hadamard Test Circuits, Basis-Overlap Extraction, and Ancilla Entanglement |
| `QuantumCircuit/QFTCircuit` | 57 | Unitary DFT Operators, Gate-Level QFT Circuit, and 2D/Tensor-Field QFT |
| `QuantumCircuitComplexity` | 84 | Elementary Gate Complexity, Bitmask Operators, Block Encodings, and the Hadamard Test |
| `QuantumGates` | 88 | Multi-Qubit Controlled-X Gates, Qudit SUM/DFT Operators, and Ripple-Carry Adders |
| `QuantumInstrument` | 34 | Quantum Channels, Dual Maps, Depolarizing Channels, and Quantum Instruments |
| `QuantumSignalProcessing` | 40 | Quantum Signal Processing and Parity-Constrained Polynomials |
| `QuantumState` | 46 | Multi-Qubit Pure-State Operator Actions, Rank-One Projectors, and Canonical States |
| `QuantumTangentKernel` | 37 | Quantum Neural Tangent Kernels and Non-Asymptotic McDiarmid Concentration |
| `QuantumWalkSVD/PhaseEstimation` | 19 | Quantum Fourier Transform, Phase Estimation, and QPE Singular Vector Transition |
| `QuantumWalkSVD/ReflectionWalk` | 37 | Szegedy Reflection Walks and Exact Singular Vector Transition |
| `QuantumWalkSVD/Schmidt` | 39 | Pure-State Matrices, Frobenius Norm, Rectangular SVD, Schmidt Decomposition, and Swap Test |
| `QuantumWalkSVD/WeightedKyFan` | 31 | Complex Stiefel Frames, Complex Ky Fan Trace Principle, and Weighted Ky Fan Optimization |
| `QubitGates` | 108 | Multi-Qubit Quantum Gate Matrices and Pauli Strings |
| `QuditFourier` | 25 | Qudit Tensor Spaces, Quantum Fourier Transform, and GHZ States |
| `RandomizedMeasurement` | 43 | Randomized Pauli Measurement Distributions and Classical Shadow Datasets |
| `RobertsonSchrodinger` | 43 | Quantum Covariance Calculus, Deviation Decomposition, and Robertson–Schrödinger Uncertainty |
| `SegreAvoiding` | 29 | Segre-Avoiding Subspaces and Entangled Orthonormal Bases |
| `ShallowCircuit` | 52 | Shallow Quantum Circuits, Geometric Locality, and Lightcone Bounds |
| `SingleQubitStabilizer` | 88 | Single-Qubit Stabilizer States, Classical Shadows, and SWAP–Pauli Identities |
| `SiteSwap` | 80 | Site Permutation Operators, Swap Gates, and Heisenberg Spin-Exchange Identities |
| `SparseBlockEncoding` | 23 | Approximate, Exact, and Sparse-Oracle Matrix Block Encodings |
| `SpinChain/Basic` | 63 | Quantum Spin-Chain Hilbert Spaces, Local Operator Embeddings, and Support Algebra |
| `SpinChain/Dynamics` | 64 | Time-Dependent Unitary Propagators, Time-Reversal Duality, and Duhamel Formula |
| `SpinChain/LiebRobinson` | 69 | One-Dimensional Nearest-Neighbor Lieb–Robinson Bounds |
| `SpinChain/Superoperator` | 39 | Partial-Trace Twirling Channels and Support Projection Superoperators |
| `StabilizerRenyi` | 41 | Stabilizer Purity, Second Stabilizer Rényi Entropy, and Faithfulness |
| `StabilizerState` | 46 | Multi-Qubit Stabilizer States, Clifford Unitaries, and the $W_n$ Non-Stabilizer Theorem |
| `SubspaceSuboptimality` | 112 | Suboptimality Ratio of Subspace-Restricted Projective Measurements |
| `TangentLieAlgebra` | 16 | Skew-Hermitian Lie Algebra, Lie–Trotter Formulas, and Tangent Lie Subalgebras |
| `TensorEntanglement` | 60 | Bipartite and Multipartite Tensor Separability and Entanglement |
| `ThueMorseCircuit` | 14 | Thue–Morse Parity Functions and Reversible CNOT vs. Toffoli Compilation |
| `TraceDistance` | 12 | Quantum Trace Distance and Density Operator Spectral Decomposition |
| `UnitaryControllability` | 13 | Surjectivity of $\exp$, Lie Controllability, and Alternating-Unitary Reachability |
| `UnitaryEvolution` | 44 | Unitary Time-Evolution, Spectral Operator Norm, and Unistochastic Transition Matrices |
| `WeakValue` | 53 | Quantum Weak Values and Two-Level Bloch Sphere Geometry |
| `XYMixer` | 65 | Two-Qubit XY Exchange Hamiltonians, Complete-Graph XY Mixers, and Trotterized Product Mixers |

### Quantum Channels, Operations, Instruments, and the Choi–Jamiołkowski Isomorphism

`PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumChannel/Defs.lean) · 124 public theorems · 12 definitions · 1,467 lines

Foundational matrix-algebraic theory of finite-dimensional quantum operations and quantum channels over $\mathbb{C}$:

1. **Choi–Jamiołkowski isomorphism**: `PaperLib.QuantumChannel.choiMatrix`, `PaperLib.QuantumChannel.choiEquiv`, `PaperLib.QuantumChannel.apply_eq_sum_choiMatrix`, linearity (`choiMatrix_zero`, `choiMatrix_add`, `choiMatrix_sub`, `choiMatrix_neg`, `choiMatrix_smul`, `choiMatrix_real_smul`, `choiMatrix_sum`), and `PaperLib.QuantumChannel.choiMatrix_id`.
2. **Ancilla-identity amplification**: `PaperLib.QuantumChannel.tensorId`, Kronecker product action (`PaperLib.QuantumChannel.tensorId_kronecker`), partial-trace commutation (`PaperLib.QuantumChannel.partialTraceLeft_tensorId`, `PaperLib.QuantumChannel.trace_tensorId`), functoriality (`PaperLib.QuantumChannel.tensorId_id`, `PaperLib.QuantumChannel.tensorId_comp`), and linearity in $\Phi$.
3. **Hermitian-preserving maps**: `PaperLib.QuantumChannel.IsHermitianPreserving`, `PaperLib.QuantumChannel.IsHermitianPreserving.map_conjTranspose`, Choi-matrix Hermiticity (`PaperLib.QuantumChannel.isHermitianPreserving_iff_isHermitian_choiMatrix`), `PaperLib.QuantumChannel.IsHermitianPreserving.tensorId`, and closure under `0`, `+`, `-`, `neg`, real scalar multiplication, `id`, `comp`, and `Finset.sum`.
4. **Completely positive maps**: `PaperLib.QuantumChannel.IsCompletelyPositive`, Choi's theorem (`PaperLib.QuantumChannel.isCompletelyPositive_iff_choiMatrix_posSemidef`), Kraus representations (`PaperLib.QuantumChannel.isCompletelyPositive_iff_exists_kraus`, `PaperLib.QuantumChannel.isCompletelyPositive_iff_exists_kraus_mul_conjTranspose`), arbitrary-universe ancilla stabilization (`PaperLib.QuantumChannel.IsCompletelyPositive.tensorId`), positivity (`PaperLib.QuantumChannel.IsCompletelyPositive.posSemidef`), Hermiticity preservation (`PaperLib.QuantumChannel.IsCompletelyPositive.isHermitianPreserving`), and convex-cone closure.
5. **Trace-preserving and trace-non-increasing maps**: `PaperLib.QuantumChannel.IsTracePreserving`, `PaperLib.QuantumChannel.isTracePreserving_iff_partialTraceRight_choiMatrix`, `PaperLib.QuantumChannel.IsTraceNonIncreasing`, and `PaperLib.QuantumChannel.IsHermitianPreserving.isTraceNonIncreasing_iff_partialTraceRight_le`.
6. **Quantum operations, channels, and instruments**: `PaperLib.QuantumChannel.IsCPTN`, `PaperLib.QuantumChannel.IsCPTP`, `PaperLib.QuantumChannel.isCPTN_iff_choiMatrix`, `PaperLib.QuantumChannel.isCPTP_iff_choiMatrix`, `PaperLib.QuantumChannel.convex_setOf_isCPTN`, `PaperLib.QuantumChannel.convex_setOf_isCPTP`, `PaperLib.QuantumChannel.isCPTN_sum_smul`, `PaperLib.QuantumChannel.isCPTP_sum_smul`, `PaperLib.QuantumChannel.IsCPTN.comp`, `PaperLib.QuantumChannel.IsCPTP.comp`, `PaperLib.QuantumChannel.IsQuantumInstrument`, and `PaperLib.QuantumChannel.isQuantumInstrument_iff_isTracePreserving`.
7. **Concrete `Fin 2` witnesses**: `PaperLib.QuantumChannel.isCPTP_id`, `transposeMap_isHermitianPreserving_isTracePreserving_not_isCompletelyPositive`, and `PaperLib.QuantumChannel.exists_nontrivial_isQuantumInstrument_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`choiMatrix`, `choiMatrix_def`, `choiMatrix_apply`, `choiMatrix_zero`, `choiMatrix_add`, `choiMatrix_sub`, `choiMatrix_neg`, `choiMatrix_smul`, `choiMatrix_real_smul`, `choiMatrix_sum`, `choiMatrix_id`, `choiMatrix_id_apply`, `apply_eq_sum_choiMatrix`, `apply_eq_sum_choiMatrix_apply`, `choiEquiv`, `choiEquiv_apply`, `choiEquiv_symm_apply`, `tensorId`, `tensorId_def`, `tensorId_apply`, `tensorId_zero`, `tensorId_add`, `tensorId_sub`, `tensorId_neg`, `tensorId_smul`, `tensorId_real_smul`, `tensorId_sum`, `tensorId_id`, `tensorId_comp`, `tensorId_kronecker`, `partialTraceLeft_tensorId`, `trace_tensorId`, `IsHermitianPreserving`, `isHermitianPreserving_def`, `isHermitianPreserving_iff`, `IsHermitianPreserving.apply`, `IsHermitianPreserving.map_conjTranspose`, `isHermitianPreserving_iff_map_conjTranspose`, `isHermitianPreserving_iff_isHermitian_choiMatrix`, `tensorId_conjTranspose` …

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Jamiołkowski 1972](https://doi.org/10.1016/0034-4877(72)90011-0), *Linear transformations which preserve trace and positive semidefiniteness of operators*; [Kraus 1971](https://doi.org/10.1016/0003-4916(71)90108-4), *General state changes in quantum theory*


### The Diamond Norm for Finite-Dimensional Quantum Superoperators

`PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.DiamondNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumChannel/DiamondNorm.lean) · 19 public theorems · 2 definitions · 778 lines

Flags: 1 formalization caveat

Theory of the Kitaev–Watrous diamond norm (completely bounded trace norm) $\|\Phi\|_\diamond$ for finite-dimensional complex linear superoperators $\Phi : M_A(\mathbb{C}) \to M_B(\mathbb{C})$ under standard Lean axioms:

1. **Diamond norm over the trace-norm unit ball and norm axioms**: `PaperLib.QuantumChannel.diamondNorm`, `PaperLib.QuantumChannel.diamondNorm_def`, `PaperLib.QuantumChannel.bddAbove_diamondNorm_set`, `PaperLib.QuantumChannel.diamondNorm_nonneg`, `PaperLib.QuantumChannel.diamondNorm_zero`, `PaperLib.QuantumChannel.diamondNorm_neg`, `PaperLib.QuantumChannel.diamondNorm_smul`, `PaperLib.QuantumChannel.diamondNorm_real_smul`, `PaperLib.QuantumChannel.diamondNorm_add_le`, `PaperLib.QuantumChannel.traceNorm_tensorId_le_diamondNorm_of_traceNorm_le_one`, `PaperLib.QuantumChannel.traceNorm_tensorId_le_diamondNorm_mul`, `PaperLib.QuantumChannel.traceNorm_tensorId_le_diamondNorm`, `PaperLib.QuantumChannel.traceNorm_apply_le_diamondNorm_mul`, `PaperLib.QuantumChannel.diamondNorm_eq_zero_iff`, `PaperLib.QuantumChannel.diamondNorm_comp_le`, and `PaperLib.QuantumChannel.exists_traceNorm_le_one_diamondNorm_eq`.
2. **Variational trace norm and pure-state Choi compression**: `PaperLib.QuantumChannel.IsHermitian.hermTraceInner_le_traceNorm`, `PaperLib.QuantumChannel.IsHermitian.exists_hermTraceInner_eq_traceNorm`, and `PaperLib.QuantumChannel.traceNorm_sqrt_kronecker_choiMatrix_le_diamondNorm`.
3. **Concrete `Fin 2` separation witness for non-Hermitian-preserving maps**: `exists_not_isHermitianPreserving_sSup_isDensityMatrix_lt_diamondNorm_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`diamondNorm`, `diamondNorm_def`, `bddAbove_diamondNorm_set`, `diamondNorm_nonneg`, `diamondNorm_zero`, `diamondNorm_neg`, `diamondNorm_smul`, `diamondNorm_real_smul`, `diamondNorm_add_le`, `traceNorm_tensorId_le_diamondNorm_of_traceNorm_le_one`, `traceNorm_tensorId_le_diamondNorm_mul`, `traceNorm_tensorId_le_diamondNorm`, `traceNorm_apply_le_diamondNorm_mul`, `diamondNorm_eq_zero_iff`, `exists_traceNorm_le_one_diamondNorm_eq`, `diamondNorm_comp_le`, `IsHermitian.hermTraceInner_le_traceNorm`, `IsHermitian.exists_hermTraceInner_eq_traceNorm`, `traceNorm_sqrt_kronecker_choiMatrix_le_diamondNorm`, `exists_not_isHermitianPreserving_sSup_isDensityMatrix_lt_diamondNorm_fin_two`

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Kitaev 1997](https://doi.org/10.1070/rm1997v052n06abeh002155), *Quantum computations: algorithms and error correction*; [Aharonov, Kitaev & Nisan 1998](https://doi.org/10.1145/276698.276708), *Quantum circuits with mixed states*; [Watrous 2009](https://zbmath.org/1213.81047), *Semidefinite programs for completely bounded norms*


### Choi Semidefinite Programming Duality and Density-Matrix Attainment for the Diamond Norm

`PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.DiamondNormSDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumChannel/DiamondNormSDP.lean) · 13 public theorems · 5 definitions · 1,443 lines

Flags: 1 formalization caveat

Theory of the Choi semidefinite program, polar block-state weak duality, Slater strong duality, and Watrous's bipartite density-matrix characterization of the diamond norm $\|\Phi\|_\diamond$ for Hermitian-preserving superoperators $\Phi : M_A(\mathbb{C}) \to M_B(\mathbb{C})$ under standard Lean axioms:

1. **Choi semidefinite program, polar block-state weak duality, and primal feasibility**: `PaperLib.QuantumChannel.diamondSDPVal`, `PaperLib.QuantumChannel.diamondSDPVal_def`, `PaperLib.QuantumChannel.diamondNorm_le_of_choi_decomp`, and `PaperLib.QuantumChannel.IsHermitianPreserving.exists_choi_posSemidef_decomp`.
2. **Slater strong duality, primal attainment, and Watrous density-matrix characterization**: `PaperLib.QuantumChannel.IsHermitianPreserving.diamondNorm_eq_diamondSDPVal`, `PaperLib.QuantumChannel.IsHermitianPreserving.exists_diamondSDP_optimal`, `PaperLib.QuantumChannel.diamondNorm_le_diamondSDPVal`, `PaperLib.QuantumChannel.IsHermitianPreserving.diamondNorm_eq_sSup_isDensityMatrix`, and `PaperLib.QuantumChannel.IsHermitianPreserving.exists_densityMatrix_diamondNorm_eq`.
3. **Quantum operations, quantum channels, ancilla stabilization, and `Fin 2` benchmarks**: `PaperLib.QuantumChannel.IsCPTN.diamondNorm_le_one`, `PaperLib.QuantumChannel.IsCPTP.diamondNorm_eq_one`, `PaperLib.QuantumChannel.IsHermitianPreserving.traceNorm_tensorId_le_diamondNorm`, `PaperLib.QuantumChannel.diamondNorm_id_fin_two`, and `PaperLib.QuantumChannel.diamondNorm_transposeMap_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`diamondSDPVal`, `diamondSDPVal_def`, `diamondNorm_le_of_choi_decomp`, `IsHermitianPreserving.exists_choi_posSemidef_decomp`, `IsHermitianPreserving.diamondNorm_eq_diamondSDPVal`, `IsHermitianPreserving.exists_diamondSDP_optimal`, `IsHermitianPreserving.diamondNorm_eq_sSup_isDensityMatrix`, `IsHermitianPreserving.exists_densityMatrix_diamondNorm_eq`, `diamondNorm_le_diamondSDPVal`, `IsCPTN.diamondNorm_le_one`, `IsCPTP.diamondNorm_eq_one`, `IsHermitianPreserving.traceNorm_tensorId_le_diamondNorm`, `diamondNorm_id_fin_two`, `diamondNorm_transposeMap_fin_two`

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Watrous 2009](https://zbmath.org/1213.81047), *Semidefinite programs for completely bounded norms*


### Hilbert–Schmidt Norm, Induced $2 \to 2$ Norm, and Adjoint for Quantum Superoperators

`PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.HilbertSchmidtNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumChannel/HilbertSchmidtNorm.lean) · 46 public theorems · 4 definitions · 681 lines

Flags: 1 formalization caveat

Finite-dimensional Hilbert–Schmidt geometry for complex matrices and linear superoperators $T : M_\alpha(\mathbb{C}) \to M_\beta(\mathbb{C})$ under standard Lean axioms:

1. **Matrix Hilbert–Schmidt norm**: `PaperLib.QuantumChannel.hsNorm`, `PaperLib.QuantumChannel.hsNorm_def`, `PaperLib.QuantumChannel.hsNorm_eq_frobenius`, `PaperLib.QuantumChannel.hsNorm_sq_eq_sum`, `PaperLib.QuantumChannel.hsNorm_sq_eq_re_trace`, `PaperLib.QuantumChannel.hsNorm_eq_sqrt_re_trace`, `PaperLib.QuantumChannel.hsNorm_nonneg`, `PaperLib.QuantumChannel.hsNorm_zero`, `PaperLib.QuantumChannel.hsNorm_neg`, `PaperLib.QuantumChannel.hsNorm_smul`, `PaperLib.QuantumChannel.hsNorm_add_le`, `PaperLib.QuantumChannel.hsNorm_eq_zero_iff`, `PaperLib.QuantumChannel.hsNorm_conjTranspose`, `PaperLib.QuantumChannel.hsNorm_single`, Cauchy–Schwarz `PaperLib.QuantumChannel.norm_trace_conjTranspose_mul_le`, and variational duality `PaperLib.QuantumChannel.hsNorm_le_of_forall_inner_le`, `PaperLib.QuantumChannel.hsNorm_eq_sSup_inner`.
2. **Induced Hilbert–Schmidt ($2 \to 2$) superoperator norm**: `PaperLib.QuantumChannel.hsOpNorm`, `PaperLib.QuantumChannel.hsOpNorm_def`, `PaperLib.QuantumChannel.bddAbove_hsOpNorm_set`, `PaperLib.QuantumChannel.hsOpNorm_nonneg`, `PaperLib.QuantumChannel.hsOpNorm_zero`, `PaperLib.QuantumChannel.hsOpNorm_neg`, `PaperLib.QuantumChannel.hsOpNorm_smul`, `PaperLib.QuantumChannel.hsOpNorm_add_le`, `PaperLib.QuantumChannel.hsNorm_apply_le_hsOpNorm_mul`, `PaperLib.QuantumChannel.hsOpNorm_le_iff`, `PaperLib.QuantumChannel.hsOpNorm_comp_le`, `PaperLib.QuantumChannel.hsOpNorm_eq_zero_iff`, `PaperLib.QuantumChannel.hsOpNorm_id`, and the matrix-unit energy bound `PaperLib.QuantumChannel.sum_hsNorm_sq_single_le`.
3. **Hilbert–Schmidt adjoint**: `PaperLib.QuantumChannel.hsAdjoint`, `PaperLib.QuantumChannel.hsAdjoint_def`, `PaperLib.QuantumChannel.hsAdjoint_apply`, `PaperLib.QuantumChannel.trace_conjTranspose_hsAdjoint_mul`, `PaperLib.QuantumChannel.trace_conjTranspose_mul_hsAdjoint`, `PaperLib.QuantumChannel.hsAdjoint_unique`, `PaperLib.QuantumChannel.hsAdjoint_hsAdjoint`, algebraic identities (`hsAdjoint_zero`, `hsAdjoint_id`, `hsAdjoint_add`, `hsAdjoint_smul`, `hsAdjoint_comp`), adjoint norm invariance `PaperLib.QuantumChannel.hsOpNorm_hsAdjoint`, Hermitian-preserving compatibility (`PaperLib.QuantumChannel.IsHermitianPreserving.hsAdjoint`, `PaperLib.QuantumChannel.IsHermitianPreserving.trace_hsAdjoint_mul`), and two-sided multiplication (`PaperLib.QuantumChannel.leftRightMul`, `PaperLib.QuantumChannel.hsAdjoint_leftRightMul`).

**Public declarations** (extracted from source; the module docstring lists none)

`hsNorm`, `hsNorm_def`, `hsNorm_eq_frobenius`, `hsNorm_sq_eq_sum`, `hsNorm_nonneg`, `hsNorm_sq_eq_re_trace`, `hsNorm_eq_sqrt_re_trace`, `hsNorm_zero`, `hsNorm_neg`, `hsNorm_smul`, `hsNorm_add_le`, `hsNorm_eq_zero_iff`, `hsNorm_conjTranspose`, `hsNorm_single`, `norm_trace_conjTranspose_mul_le`, `hsNorm_le_of_forall_inner_le`, `hsNorm_eq_sSup_inner`, `hsOpNorm`, `hsOpNorm_def`, `bddAbove_hsOpNorm_set`, `hsOpNorm_nonneg`, `hsNorm_apply_le_hsOpNorm_mul`, `hsOpNorm_le_iff`, `hsOpNorm_zero`, `hsOpNorm_neg`, `hsOpNorm_smul`, `hsOpNorm_add_le`, `hsOpNorm_comp_le`, `hsOpNorm_eq_zero_iff`, `hsOpNorm_id`, `sum_hsNorm_sq_single_le`, `hsAdjoint`, `hsAdjoint_def`, `hsAdjoint_apply`, `trace_conjTranspose_hsAdjoint_mul`, `trace_conjTranspose_mul_hsAdjoint`, `hsAdjoint_unique`, `hsAdjoint_hsAdjoint`, `hsAdjoint_zero`, `hsAdjoint_id` …

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


### Normalized Choi States, Kraus/Stinespring Forms, and Natural Representations of Channels

`PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.NaturalRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumChannel/NaturalRep.lean) · 61 public theorems · 12 definitions · 816 lines

Flags: 2 formalization caveats

Foundational matrix representations of finite-dimensional linear superoperators and quantum channels:

1. **Maximally entangled and normalized Choi states** (`PaperLib.QuantumChannel.maxEntangledVec`, `PaperLib.QuantumChannel.maxEntangledState`, `PaperLib.QuantumChannel.choiState`): the normalized maximally entangled state $|\Phi\rangle\langle\Phi|$ on $A \times A$, the identity $\rho_{C_\Phi} = (\mathrm{id}_A \otimes \Phi)(|\Phi\rangle\langle\Phi|)$, positivity equivalence, and unit-trace density-matrix property for CPTP maps.
2. **Kraus ($M_a X M_a^*$) and Stinespring dilation representations** (`PaperLib.QuantumChannel.IsKrausRep`, `PaperLib.QuantumChannel.IsStinespringForm`): equivalence between Kraus representations and Stinespring dilations via `Matrix.partialTraceRight`, trace-preservation characterizations $\sum_a M_a^* M_a = I$ and $V^* V = I$, and existence for completely positive maps.
3. **Row-major vectorization and natural (Liouville) superoperator matrix** (`PaperLib.QuantumChannel.vectorizeMatrix`, `PaperLib.QuantumChannel.unvectorizeMatrix`, `PaperLib.QuantumChannel.vectorizeEquiv`, `PaperLib.QuantumChannel.naturalRep`, `PaperLib.QuantumChannel.dualNaturalRep`): isomorphism $M_{A \times B}(R) \simeq (A \times B \to R)$, `vectorizeMatrix_mul_mul` ($|L X M\rangle = (L \otimes M^{\mathsf{T}})|X\rangle$), functoriality (`naturalRep_id`, `naturalRep_comp`, `naturalRep_injective`), Kraus sum $\widehat{\Phi} = \sum_a M_a \otimes M_a^*$, and identification $\widehat{\Phi}^* = \widehat{\Phi^\dagger}$ for Hermitian-preserving maps.
4. **Concrete `Fin 2` witnesses**: dephasing CPTP witness instantiating Kraus, Stinespring, normalized Choi, and natural representations simultaneously, and a non-Hermitian-preserving witness $i\,\mathrm{id}$ showing that Hermitian preservation is necessary for $\widehat{\Phi}^* = \widehat{\Phi^\dagger}$.

**Main declarations**

- `PaperLib.QuantumChannel.maxEntangledVec`, `PaperLib.QuantumChannel.maxEntangledState`, `PaperLib.QuantumChannel.choiState`, `PaperLib.QuantumChannel.choiState_eq_tensorId_maxEntangledState`, `PaperLib.QuantumChannel.choiState_posSemidef_iff`, `PaperLib.QuantumChannel.choiState_isDensityMatrix_of_isCPTP`.
- `PaperLib.QuantumChannel.IsKrausRep`, `PaperLib.QuantumChannel.isCompletelyPositive_iff_exists_isKrausRep`, `PaperLib.QuantumChannel.IsKrausRep.isTracePreserving_iff`, `PaperLib.QuantumChannel.IsStinespringForm`, `PaperLib.QuantumChannel.krausOfStinespring`, `PaperLib.QuantumChannel.stinespringOfKraus`, `PaperLib.QuantumChannel.isStinespringForm_iff_isKrausRep`, `PaperLib.QuantumChannel.isCompletelyPositive_iff_exists_isStinespringForm`, `PaperLib.QuantumChannel.IsStinespringForm.isTracePreserving_iff`.
- `PaperLib.QuantumChannel.vectorizeMatrix`, `PaperLib.QuantumChannel.unvectorizeMatrix`, `PaperLib.QuantumChannel.unvectorizeMatrix_eq_unflattenBipartite`, `PaperLib.QuantumChannel.vectorizeEquiv`, `PaperLib.QuantumChannel.vectorizeMatrix_mul_mul`, `PaperLib.QuantumChannel.naturalRep`, `PaperLib.QuantumChannel.naturalRep_mulVec_vectorize`, `PaperLib.QuantumChannel.naturalRep_id`, `PaperLib.QuantumChannel.naturalRep_comp`, `PaperLib.QuantumChannel.naturalRep_injective`, `PaperLib.QuantumChannel.IsKrausRep.naturalRep_eq_sum_kronecker`, `PaperLib.QuantumChannel.dualNaturalRep`, `PaperLib.QuantumChannel.IsHermitianPreserving.dualNaturalRep_eq_naturalRep_adjointMap`, `PaperLib.QuantumChannel.IsHermitianPreserving.dualNaturalRep_mulVec_vectorize`.
- `PaperLib.QuantumChannel.exists_kraus_stinespring_naturalRep_witness_fin_two`, `PaperLib.QuantumChannel.not_isHermitianPreserving_dualNaturalRep_ne_fin_two`.

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on 𝐶*-algebras*; [Kraus 1971](https://doi.org/10.1016/0003-4916(71)90108-4), *General state changes in quantum theory*


### Reduced Quantum Channels, Diamond Distance, and Haar Average-Case Distance

`PaperLib.LinearAlgebra.QuantumInformation.QuantumChannel.ReducedChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumChannel/ReducedChannel.lean) · 55 public theorems · 10 definitions · 916 lines

Flags: 2 formalization caveats

Foundations for multipartite reduced quantum channels, unitary channel conjugation, the diamond distance, the Fubini–Study / Bures angle between density matrices, and the Haar-averaged infidelity distance between finite-dimensional quantum channels, proved under standard Lean axioms.

**Main declarations**

- **Unitary channels and trace-norm bridge**: `PaperLib.QuantumChannel.unitaryMap`, `PaperLib.QuantumChannel.unitaryMap_def`, `PaperLib.QuantumChannel.unitaryMap_apply`, `PaperLib.QuantumChannel.unitaryMap_one`, `PaperLib.QuantumChannel.unitaryMap_mul`, `PaperLib.QuantumChannel.isCPTP_unitaryMap`, and `PaperLib.QuantumChannel.traceNorm_eq_schattenNorm_one`.
- **Multipartite subset partial trace and reduced channels**: `PaperLib.QuantumChannel.subsetEquiv`, `PaperLib.QuantumChannel.partialTraceCompl`, `PaperLib.QuantumChannel.trace_partialTraceCompl`, `PaperLib.QuantumChannel.posSemidef_partialTraceCompl`, `PaperLib.QuantumChannel.isDensityMatrix_partialTraceCompl`, `PaperLib.QuantumChannel.isCPTP_partialTraceCompl`, `PaperLib.QuantumChannel.insertMaxMixed`, `PaperLib.QuantumChannel.trace_insertMaxMixed`, `PaperLib.QuantumChannel.isCPTP_insertMaxMixed`, `PaperLib.QuantumChannel.partialTraceCompl_insertMaxMixed`, `PaperLib.QuantumChannel.reducedChannel`, `PaperLib.QuantumChannel.isCPTP_reducedChannel`, `PaperLib.QuantumChannel.reducedChannel_id`, `PaperLib.QuantumChannel.reducedChannelNe`, `PaperLib.QuantumChannel.isCPTP_reducedChannelNe`, `PaperLib.QuantumChannel.reducedChannelNe_id`, `PaperLib.QuantumChannel.reducedChannelGt`, `PaperLib.QuantumChannel.isCPTP_reducedChannelGt`, and `PaperLib.QuantumChannel.reducedChannelGt_id`.
- **Diamond distance, Fubini–Study distance, and Haar average-case distance**: `PaperLib.QuantumChannel.diamondDist`, `PaperLib.QuantumChannel.diamondDist_nonneg`, `PaperLib.QuantumChannel.diamondDist_self`, `PaperLib.QuantumChannel.diamondDist_comm`, `PaperLib.QuantumChannel.diamondDist_eq_zero_iff`, `PaperLib.QuantumChannel.diamondDist_triangle`, `PaperLib.QuantumChannel.fubiniStudyDist`, `PaperLib.QuantumChannel.fubiniStudyDist_nonneg`, `PaperLib.QuantumChannel.fubiniStudyDist_le_pi_div_two`, `PaperLib.QuantumChannel.fubiniStudyDist_comm`, `PaperLib.QuantumChannel.fubiniStudyDist_self`, `PaperLib.QuantumChannel.fubiniStudyDist_eq_zero_iff`, `PaperLib.QuantumChannel.averageDist`, `PaperLib.QuantumChannel.averageDist_eq_of_unit_vec`, `PaperLib.QuantumChannel.averageDist_comm`, `PaperLib.QuantumChannel.averageDist_nonneg`, `PaperLib.QuantumChannel.averageDist_nonneg_of_isCPTP`, `PaperLib.QuantumChannel.averageDist_self`, `PaperLib.QuantumChannel.averageDist_self_of_isCPTP`, and `PaperLib.QuantumChannel.averageDist_le_one`.
- **Non-vacuity witness**: `PaperLib.QuantumChannel.exists_unitaryMap_reducedChannel_fin_two`.

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Uhlmann 1976](https://doi.org/10.1016/0034-4877(76)90060-4), *The “transition probability” in the state space of a ∗-algebra*; [Nielsen 2002](https://doi.org/10.1016/s0375-9601(02)01272-0), *A simple formula for the average gate fidelity of a quantum dynamical operation*


### Grover Amplitude Amplification, MLQAE Fisher Information, and Normalized DFT Scaling

`PaperLib.LinearAlgebra.QuantumInformation.QuantumCircuit.AmplitudeEstimation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumCircuit/AmplitudeEstimation.lean) · 54 public theorems · 14 definitions · 1,480 lines

This module formalizes circuit-level Grover amplitude amplification for general target subspaces, concrete state-amplitude amplification on `Fin 2 × Fin N`, exact Fisher information and Cramér–Rao variance lower bounds for Suzuki et al. (2020) Maximum-Likelihood Quantum Amplitude Estimation (MLQAE) across exponential and consecutive schedules, unconditional Brassard–Høyer–Mosca–Tapp (2000) amplitude-estimation error bounds for normalized quantum states, normalized DFT scaling, and the $n = 1$ Hadamard/Bell sensitivity-maximum witness.

**Main declarations**

- `PaperLib.QuantumCircuit.grover_amplitude_amplification_pow`, `PaperLib.QuantumCircuit.grover_amplitude_amplification_phased_pow`, `PaperLib.QuantumCircuit.grover_amplitude_amplification_cos_flipped_pow`, `PaperLib.QuantumCircuit.grover_amplitude_amplification_flag_pow`: exact $m$-iterate Grover amplitude amplification formulas and target measurement probabilities across both `sin`/`cos` and Dirac phase conventions.
- `PaperLib.QuantumCircuit.amplitudeState`, `PaperLib.QuantumCircuit.amplitudePrepUnitary`, `PaperLib.QuantumCircuit.stateReflectionOp`, `PaperLib.QuantumCircuit.targetOracleKeepOp`, `PaperLib.QuantumCircuit.targetOracleFlipOp`, `PaperLib.QuantumCircuit.groverAmplitudeOp`, `PaperLib.QuantumCircuit.groverAmplitudeFlipOp`, `PaperLib.QuantumCircuit.grover_amplitude_state_pow`, `PaperLib.QuantumCircuit.grover_amplitude_state_sin_pow`, `PaperLib.QuantumCircuit.grover_amplitude_state_flip_cos_pow`: concrete instantiation on `Fin 2 × Fin N` for normalized amplitude vectors `(x : Fin N → ℂ)` with `‖x k‖ = cos θ_k` or `sin θ_k`.
- `PaperLib.QuantumCircuit.mlqaeSingleLevelMeasure`, `PaperLib.QuantumCircuit.mlqaeScheduleMeasure`, `PaperLib.QuantumCircuit.fisherInfo_mlqaeSingleLevelMeasure`, `PaperLib.QuantumCircuit.fisherInfo_mlqaeScheduleMeasure`, `PaperLib.QuantumCircuit.fisherInfo_mlqaeScheduleMeasure_amplitude`, `PaperLib.QuantumCircuit.variance_ge_mlqaeScheduleMeasure`: exact MLQAE Bernoulli Fisher information in $\theta$ and amplitude $a = \sin^2 \theta$ and the Cramér–Rao variance lower bound.
- `PaperLib.QuantumCircuit.expSchedule`, `PaperLib.QuantumCircuit.consecSchedule`, `PaperLib.QuantumCircuit.fisherInfo_mlqae_expSchedule_ge`, `PaperLib.QuantumCircuit.variance_ge_mlqae_expSchedule`, `PaperLib.QuantumCircuit.fisherInfo_mlqae_consecSchedule_ge`, `PaperLib.QuantumCircuit.variance_ge_mlqae_consecSchedule`: specializations to exponential and consecutive Grover schedules.
- `PaperLib.QuantumCircuit.amplitudeEstimation_normalizedState`, `PaperLib.QuantumCircuit.amplitudeEstimation_coord_sqrt`, `PaperLib.QuantumCircuit.dftCoeff`, `PaperLib.QuantumCircuit.dftCoeff_approx_error_le`, `PaperLib.QuantumCircuit.bellMaxSensitivity_le`, `PaperLib.QuantumCircuit.bellState_max_amplitude_sensitivity`: unconditional QAE wrapper, normalized DFT error scaling, and the $n = 1$ Bell/Hadamard witness.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Grover 1997](https://doi.org/10.1103/physrevlett.79.325), *Quantum Mechanics Helps in Searching for a Needle in a Haystack*; [Brassard, Høyer, Mosca & Tapp 2002](https://doi.org/10.1090/conm/305/05215), *Quantum amplitude amplification and estimation*; [Suzuki, Uno, Raymond et al. 2020](https://doi.org/10.1007/s11128-019-2565-2), *Amplitude estimation without phase estimation*


### Elementary Quantum Gates, Controlled Operators, Multi-Qubit Circuits, and State Preparation

`PaperLib.LinearAlgebra.QuantumInformation.QuantumCircuit.Gates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumCircuit/Gates.lean) · 121 public theorems · 28 definitions · 1,151 lines

Flags: 1 formalization caveat

Reusable quantum-circuit gate library on `PaperLib.LinearAlgebra.QuantumInformation` and `PaperLib.Computability.QuantumQuery`: single-qubit matrices (`phaseSDagMat`, `u1Mat`, `rxMat`, `ryMat`, `rzMat`), unitary lifting (`unitaryOfMatrix`, `hadamardEquiv`, `phaseSDagEquiv`, `u1Equiv`, `pauliXEquiv`, `rxEquiv`, `ryEquiv`, `rzEquiv`), tensor/controlled operators (`tensorState`, `tensorLeftOp`, `tensorRightOp`, `controlledOp`, `controlledMat`, `bellStateOp`), multi-qubit gates (`qubitGateOp`, `qubitControlledOp`, `qubitSwapOp`, `bellCircuitQubit`), complex state preparation (`globalPhaseOp`, `statePrepUnitary`), and separation witnesses. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.QuantumCircuit.phaseSDagMat`, `PaperLib.QuantumCircuit.u1Mat`, `PaperLib.QuantumCircuit.rxMat`, `PaperLib.QuantumCircuit.ryMat`, `PaperLib.QuantumCircuit.rzMat`: elementary $2 \times 2$ single-qubit unitary matrices with additive composition laws (`u1Mat_add`, `rxMat_add`, `ryMat_add`, `rzMat_add`) and $\mathrm{U}(2)$ membership proofs.
- `PaperLib.QuantumCircuit.unitaryOfMatrix`, `PaperLib.QuantumCircuit.hadamardEquiv`, `PaperLib.QuantumCircuit.phaseSDagEquiv`, `PaperLib.QuantumCircuit.u1Equiv`, `PaperLib.QuantumCircuit.pauliXEquiv`, `PaperLib.QuantumCircuit.rxEquiv`, `PaperLib.QuantumCircuit.ryEquiv`, `PaperLib.QuantumCircuit.rzEquiv`: unitary lifting to `EuclideanSpace ℂ ι ≃ₗᵢ[ℂ] EuclideanSpace ℂ ι`, basis evaluations, and bridges to `QuantumInformation.pauliXLinearIsometryEquiv` and `QuantumQuery.planeRotation`.
- `PaperLib.QuantumCircuit.tensorState`, `PaperLib.QuantumCircuit.tensorLeftOp`, `PaperLib.QuantumCircuit.tensorRightOp`, `PaperLib.QuantumCircuit.controlledOp`, `PaperLib.QuantumCircuit.controlledMat`, `PaperLib.QuantumCircuit.bellStateOp`: tensor extensions, block-diagonal controlled unitaries (`controlledMat_eq_fromBlocks`, `unitaryOfMatrix_controlledMat`), and the two-qubit Bell entangler.
- `PaperLib.QuantumCircuit.qubitSplitEquiv`, `PaperLib.QuantumCircuit.qubitSplitTwoEquiv`, `PaperLib.QuantumCircuit.qubitGateOp`, `PaperLib.QuantumCircuit.qubitControlledOp`, `PaperLib.QuantumCircuit.qubitSwapOp`, `PaperLib.QuantumCircuit.bellCircuitQubit`: sitewise and controlled multi-qubit gates on `QuantumInformation.QubitSpace n` and the three-CNOT decomposition `qubitSwapOp_eq_three_cnots`.
- `PaperLib.QuantumCircuit.globalPhaseOp`, `PaperLib.QuantumCircuit.phaseFactor`, `PaperLib.QuantumCircuit.statePrepUnitary`: global-phase normalization and arbitrary complex state preparation extending `QuantumQuery.unitaryFromZeroReal`, plus non-commutativity and entanglement separation witnesses.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Barenco, Bennett, Cleve et al. 1995](https://doi.org/10.1103/physreva.52.3457), *Elementary gates for quantum computation*


### Hadamard Test Circuits, Basis-Overlap Extraction, and Ancilla Entanglement

`PaperLib.LinearAlgebra.QuantumInformation.QuantumCircuit.HadamardTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumCircuit/HadamardTest.lean) · 63 public theorems · 7 definitions · 901 lines

This module develops the real and imaginary Hadamard test circuits on `EuclideanSpace ℂ (Fin 2 × ι)` over `PaperLib.QuantumCircuit` gates, ancilla measurement probabilities, basis-overlap extraction via unpreparation and basis permutation (`basisSwapOp`), and the target-basis ancilla-entangling operator $\mathcal{K}_k$ (`entangleBasisOp`). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.QuantumCircuit.ancillaProb`: ancilla measurement probability $\sum_i \|v_{(b, i)}\|^2$ on `EuclideanSpace ℂ (Fin 2 × ι)`, with nonnegativity and normalization `ancillaProb_zero_add_one`.
- `PaperLib.QuantumCircuit.hadamardTestRealOp`, `PaperLib.QuantumCircuit.hadamardTestImagOp`: real and imaginary Hadamard test circuits, exact output states `hadamardTestRealOp_tensorState_zero` and `hadamardTestImagOp_tensorState_zero`, and exact probability formulas recovering $\mathrm{Re}\langle \psi, U\psi\rangle$ and $\mathrm{Im}\langle \psi, U\psi\rangle$ via $1 - 2 P(|1\rangle) = 2 P(|0\rangle) - 1$.
- `PaperLib.QuantumCircuit.basisSwapOp`, `PaperLib.QuantumCircuit.basisOverlapUnitary_apply`: basis permutation and unpreparation circuit recovering $\mathrm{Re}(\psi_k)$ and $\mathrm{Im}(\psi_k)$.
- `PaperLib.QuantumCircuit.entangleBasisOp`, `PaperLib.QuantumCircuit.entangleHadamardAncillaOp`: target-basis ancilla-entangling operator $\mathcal{K}_k$ and composition with Hadamard test circuits.
- `PaperLib.QuantumCircuit.not_two_mul_ancillaProb_one_sub_one_eq_re_inner`, `PaperLib.QuantumCircuit.exists_hadamardTestImagOp_fin_two_counterexample`: separation and sign witnesses on `Fin 2`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Cleve, Ekert, Macchiavello & Mosca 1998](https://doi.org/10.1098/rspa.1998.0164), *Quantum algorithms revisited*; [Aharonov, Jones & Landau 2008](https://doi.org/10.1007/s00453-008-9168-0), *A Polynomial Quantum Algorithm for Approximating the Jones Polynomial*


### Unitary DFT Operators, Gate-Level QFT Circuit, and 2D/Tensor-Field QFT

`PaperLib.LinearAlgebra.QuantumInformation.QuantumCircuit.QFTCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumCircuit/QFTCircuit.lean) · 57 public theorems · 26 definitions · 1,463 lines

This module lifts the 1D and 2D unitary discrete Fourier transform matrices from `PaperLib.Analysis.Fourier.CircularConvolution2D` to `EuclideanSpace ℂ` linear isometry equivalences (`unitaryDFT1DOp`, `unitaryDFT2DOp`, `tensorFieldDFTOp`), constructs the canonical big-endian bitstring equivalence `bitstringFinEquiv : (Fin n → Bool) ≃ Fin (2 ^ n)`, builds the explicit gate-by-gate $n$-qubit Quantum Fourier Transform circuit (`qftRotationBlock`, `qftNoSwapCircuitOp`, `qubitBitReverseOp`, `qftCircuitOp`) from `PaperLib.QuantumCircuit` gates, and proves the exact equivalence `qftCircuitOp_eq_qftQubitPositiveOp`. It also develops 2D and tensor-field qubit QFTs (`qft2DCircuitOp`, `tensorFieldQFTCircuitOp`) with channel-wise action and zero-padded channel preservation.

**Main declarations**

- `PaperLib.QuantumCircuit.unitaryDFT1DOp`, `PaperLib.QuantumCircuit.unitaryDFT1DOp_symm_eq_qftUnitary`: Hilbert-space lifting of `Matrix.unitaryDFT1D` (negative phase $e^{-2\pi i j k / N}$) whose adjoint equals `QuantumQuery.qftUnitary` (positive phase $e^{+2\pi i j k / N}$).
- `PaperLib.QuantumCircuit.unitaryDFT2DOp`, `PaperLib.QuantumCircuit.unitaryDFT2DOp_eq_tensorLeftOp_trans_tensorRightOp`, `PaperLib.QuantumCircuit.tensorFieldDFTOp`: 2D and tensor-field unitary DFT operators.
- `PaperLib.QuantumCircuit.bitstringFinEquiv`, `PaperLib.QuantumCircuit.qftQubitPositiveOp`, `PaperLib.QuantumCircuit.qftQubitNegativeOp`: big-endian bitstring indexing and conjugated qubit QFTs.
- `PaperLib.QuantumCircuit.seqComposeOp`, `PaperLib.QuantumCircuit.qftRotationBlock`, `PaperLib.QuantumCircuit.qftNoSwapCircuitOp`, `PaperLib.QuantumCircuit.qubitBitReverseOp`, `PaperLib.QuantumCircuit.qftCircuitOp`: explicit gate-level $n$-qubit QFT circuit and swap decomposition.
- `PaperLib.QuantumCircuit.qftCircuitOp_eq_qftQubitPositiveOp`, `PaperLib.QuantumCircuit.qftCircuitOp_symm_eq_qftQubitNegativeOp`, `PaperLib.QuantumCircuit.qftNoSwapCircuitOp_comp_bitReverse`, `PaperLib.QuantumCircuit.qftCircuitOp_two_ne_qftQubitNegativeOp_two`: exact gate-level correctness proof, SWAP-free classical reordering theorem, and $n = 2$ phase-sign separation witness.
- `PaperLib.QuantumCircuit.qft2DCircuitOp`, `PaperLib.QuantumCircuit.tensorFieldState`, `PaperLib.QuantumCircuit.tensorFieldQFTCircuitOp`: 2D product-register and zero-padded tensor-field QFTs.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Shor 1997](https://doi.org/10.1137/s0097539795293172), *Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer*; [Cleve, Ekert, Macchiavello & Mosca 1998](https://doi.org/10.1098/rspa.1998.0164), *Quantum algorithms revisited*


### Elementary Gate Complexity, Bitmask Operators, Block Encodings, and the Hadamard Test

`PaperLib.LinearAlgebra.QuantumInformation.QuantumCircuitComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumCircuitComplexity.lean) · 84 public theorems · 16 definitions · 1,335 lines

This module formalizes elementary `{U₁, CX}` quantum circuits and gate counts, bitmask-flip permutation unitaries, an explicit two-qubit `(1, 1)`-block-encoding circuit for `|0⟩⟨1|`, and the general Hadamard test circuit for estimating transition matrix elements $\langle \psi, O \varphi \rangle$:

1. **Universal `{U₁, CX}` gate set (`ElementaryGateOp`)**: single-qubit unitaries `U ∈ unitaryGroup Bool ℂ` and controlled-NOT (`CX`) gates on `n` qubits, gate counters `singleQubitCount`, `cnotCount`, and `elemGateCount`, matrix semantics `singleQubitMatrix`, `cxMatrix`, `elemGateMatrix`, and `elemCircuitMatrix`, unitarity theorems, and agreement with `QuantumInformation.cnotOp` on `QubitSpace n`.
2. **Bitmask-flip permutation unitaries**: `bitMaskFlipOp` ($V_j |k\rangle = |k \oplus j\rangle$) and its realization `bitMaskFlipCircuit` using at most `n` single-qubit `pauliXBool` gates and `0` `CX` gates.
3. **Explicit two-qubit `(1, 1)`-block-encoding of `|0⟩⟨1|`**: `zeroKetBraOneCircuit` with `1` single-qubit gate, `1` `CX` gate, and total gate count `2`, yielding an exact `IsExactBlockEncoding false 1` of `Matrix.single false true (1 : ℂ)` along `finTwoBoolEquiv`.
4. **Hadamard test circuit and transition amplitudes**: `phaseThetaBool`, `hadamardTestOp`, and `hadamardTestProb`, proving unitarity (`hadamardTestOp_mem_unitaryGroup`), the exact probability formula `hadamardTestProb_eq`, real/imaginary-part extraction at `θ = 0` and `θ = -π / 2`, and the approximation bound `norm_scale_mul_hadamardTest_sub_inner_le` for any `(scale, ε')`-block-encoding of `O`.
5. **Concrete examples**: separation of `|0⟩⟨1|` from `|1⟩⟨0|` for `zeroKetBraOneCircuit`, Hadamard test evaluation at identity operators for `θ = 0` and `θ = π`, and a single-qubit `rotYBool` gate circuit example.

**Main declarations**

- `QuantumInformation.ElementaryGateOp`, `QuantumInformation.singleQubitCount`, `QuantumInformation.cnotCount`, `QuantumInformation.elemGateCount`, `QuantumInformation.elemGateCount_eq_singleQubitCount_add_cnotCount`, `QuantumInformation.singleQubitMatrix`, `QuantumInformation.cxMatrix`, `QuantumInformation.elemGateMatrix`, `QuantumInformation.elemCircuitMatrix`.
- `QuantumInformation.bitMaskFlipOp`, `QuantumInformation.bitMaskFlipCircuit`, `QuantumInformation.elemCircuitMatrix_bitMaskFlipCircuit`.
- `QuantumInformation.finTwoBoolEquiv`, `QuantumInformation.zeroKetBraOneCircuit`, `QuantumInformation.zeroKetBraOneCircuit_isExactBlockEncoding`.
- `QuantumInformation.phaseThetaBool`, `QuantumInformation.hadamardTestOp`, `QuantumInformation.hadamardTestOp_mem_unitaryGroup`, `QuantumInformation.hadamardTestProb`, `QuantumInformation.hadamardTestProb_eq`, `QuantumInformation.two_mul_hadamardTestProb_zero_sub_one`, `QuantumInformation.two_mul_hadamardTestProb_neg_half_pi_sub_one`, `QuantumInformation.norm_scale_mul_hadamardTest_sub_inner_le`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Barenco, Bennett, Cleve et al. 1995](https://doi.org/10.1103/physreva.52.3457), *Elementary gates for quantum computation*; [Gilyén, Su, Low & Wiebe 2019](https://doi.org/10.1145/3313276.3316366), *Quantum singular value transformation and beyond: exponential improvements for quantum matrix arithmetics*


### Multi-Qubit Controlled-X Gates, Qudit SUM/DFT Operators, and Ripple-Carry Adders

`PaperLib.LinearAlgebra.QuantumInformation.QuantumGates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumGates.lean) · 88 public theorems · 32 definitions · 1,117 lines

This module formalizes multi-qubit controlled-$X$ gates on `QubitSpace n`, qudit Hilbert spaces, modular SUM gates, and the discrete Fourier transform (DFT) on `QuditSpace d`, and a typed quantum gate circuit representation with gate-counting and functional verification of an $n$-bit quantum ripple-carry adder (`rcaCircuit`):

1. Multi-qubit positive/negative controlled-$X$ bitstring involutions (`ctrlCond`, `ctrlFlipEquiv`) and unitary operators (`multiControlledX`), with specializations `cnotOp` ($\mathrm{CX}$), `zeroCnotOp` ($0$-controlled $\mathrm{CX}$), `toffoliOp` ($\mathrm{CCX}$), and `ckxOp` ($\mathrm{C}^k X$).
2. Qudit Hilbert spaces `QuditSpace d = EuclideanSpace ℂ (ZMod d)`, computational basis kets `quditKet`, modular addition gates `quditSumEquiv` and `quditSumOp`, and the discrete Fourier transform `quditDFTOp` with inner-product preservation and basis ket evaluation.
3. Concrete gate syntax `QuantumGateOp n`, unitary semantics `gateOpUnitary` and `circuitUnitary`, gate counters `countCX`, `countToffoli`, and `countMCX`, and the $3k$-qubit quantum ripple-carry adder `rcaCircuit k` with exact Toffoli, $\mathrm{CX}$, and decomposed $\mathrm{CX}$ counts ($3k - 2$, $2k - 1$, and $20k - 13$) and basis-state addition correctness.

**Main declarations**

- `QuantumInformation.ctrlCond`, `QuantumInformation.ctrlFlipEquiv`, `QuantumInformation.multiControlledX`, `QuantumInformation.cnotOp`, `QuantumInformation.zeroCnotOp`, `QuantumInformation.toffoliOp`, `QuantumInformation.ckxOp`.
- `QuantumInformation.QuditSpace`, `QuantumInformation.quditKet`, `QuantumInformation.quditSumEquiv`, `QuantumInformation.quditSumOp`, `QuantumInformation.quditDFTOp`, `QuantumInformation.quditDFTOp_quditKet`, `QuantumInformation.quditDFTOp_quditKet_zero`.
- `QuantumInformation.QuantumGateOp`, `QuantumInformation.gateOpUnitary`, `QuantumInformation.circuitUnitary`, `QuantumInformation.countCX`, `QuantumInformation.countToffoli`, `QuantumInformation.countMCX`.
- `QuantumInformation.rcaCircuit`, `QuantumInformation.rcaInitBits`, `QuantumInformation.rcaOutBits`, `QuantumInformation.rcaCircuit_countToffoli`, `QuantumInformation.rcaCircuit_countCX`, `QuantumInformation.rcaCircuit_decomposedCX`, `QuantumInformation.rcaCircuit_ket`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Barenco, Bennett, Cleve et al. 1995](https://doi.org/10.1103/physreva.52.3457), *Elementary gates for quantum computation*; [Cleve & Watrous 2000](https://doi.org/10.1109/sfcs.2000.892140), *Fast parallel circuits for the quantum Fourier transform*


### Quantum Channels, Dual Maps, Depolarizing Channels, and Quantum Instruments

`PaperLib.LinearAlgebra.QuantumInformation.QuantumInstrument` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumInstrument.lean) · 34 public theorems · 10 definitions · 993 lines

This module develops finite-dimensional quantum channels (completely positive trace-preserving linear maps), Hilbert–Schmidt dual superoperators in the Heisenberg picture, Kraus-form superoperators, the depolarizing channel, quantum instruments, POVM compatibility, and Lüders' measurement instrument, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Block-operator positivity (`LinearMap.blockOp`), complete positivity of superoperators (`QuantumInformation.IsCompletelyPositiveSuperop`), positivity preservation, and Kraus superoperators (`QuantumInformation.krausLinearSuperop`).
2. Hilbert–Schmidt dual superoperators (`QuantumInformation.superopDual`), trace-preserving maps (`QuantumInformation.IsTracePreservingSuperop`), quantum channels (`QuantumInformation.IsOperatorChannel`), and pullback of POVMs under dual channels (`QuantumInformation.IsOperatorPOVM.superopDual`).
3. The depolarizing channel (`QuantumInformation.operatorDepolarizingChannel`), complete positivity and trace preservation for $t \in [0, 1]$ (and $t \in [-\frac{1}{3}, 1]$ in dimension $2$), and its Heisenberg dual action.
4. Quantum instruments (`QuantumInformation.IsOperatorInstrument`), POVM-compatible instruments (`QuantumInformation.IsCompatibleOperatorInstrument`), Lüders' instrument (`QuantumInformation.ludersInstrument`), and concrete non-vacuity and separation witnesses.

**Main definitions**

- `LinearMap.blockOp`: the block linear operator on $\ell^2(\mathrm{Fin}\,k; H)$ associated with a $k \times k$ family of endomorphisms.
- `QuantumInformation.IsCompletelyPositiveSuperop`, `QuantumInformation.krausLinearSuperop`: complete positivity of linear superoperators and Kraus-form superoperators.
- `QuantumInformation.superopDual`, `QuantumInformation.IsTracePreservingSuperop`, `QuantumInformation.IsOperatorChannel`: Heisenberg-picture Hilbert–Schmidt dual superoperators, trace preservation, and quantum channels.
- `QuantumInformation.operatorDepolarizingChannel`: the depolarizing superoperator $\Gamma^t_H$.
- `QuantumInformation.IsOperatorInstrument`, `QuantumInformation.IsCompatibleOperatorInstrument`, `QuantumInformation.ludersInstrument`: finite-outcome quantum instruments, POVM compatibility, and Lüders' measurement instrument.

**Main results**

- `QuantumInformation.IsCompletelyPositiveSuperop.isPositive`, `QuantumInformation.isCompletelyPositiveSuperop_krausLinearSuperop`: positivity preservation and complete positivity of Kraus-form superoperators.
- `QuantumInformation.trace_mul_superopDual`, `QuantumInformation.isTracePreservingSuperop_iff_superopDual_one`, `QuantumInformation.IsCompletelyPositiveSuperop.superopDual`, `QuantumInformation.IsOperatorPOVM.superopDual`: Hilbert–Schmidt duality, trace-preservation characterization via unitality of the dual, positivity of duals, and POVM pullback.
- `QuantumInformation.superopDual_depolarizingChannel`, `QuantumInformation.isOperatorChannel_operatorDepolarizingChannel`, `QuantumInformation.isQuantumChannel_depolarizingChannel_qubit`: self-duality and channel validity of the depolarizing map in arbitrary finite dimension ($t \in [0, 1]$) and in the qubit regime ($t \in [-1/3, 1]$).
- `QuantumInformation.IsOperatorInstrument.sum_isQuantumChannel`, `QuantumInformation.isOperatorInstrument_ludersInstrument`, `QuantumInformation.isCompatibleInstrument_ludersInstrument`: marginal channel law and POVM compatibility of Lüders' instrument.

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Kraus 1983](https://openalex.org/W607634573), *States, Effects, and Operations: Fundamental Notions of Quantum Theory*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Davies & Lewis 1970](https://doi.org/10.1007/bf01647093), *An operational approach to quantum probability*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*


### Quantum Signal Processing and Parity-Constrained Polynomials

`PaperLib.LinearAlgebra.QuantumInformation.QuantumSignalProcessing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumSignalProcessing.lean) · 40 public theorems · 6 definitions · 1,009 lines

This module formalizes single-qubit Quantum Signal Processing (QSP) over `ℂ[X]` under standard Lean axioms:

1. **Polynomial conjugation and parity**: `polyConj` (coefficientwise complex conjugation on `Polynomial ℂ`) and `HasParity p k` (asserting that all nonzero coefficients of `p` have degree congruent to `k` modulo `2`), with full algebraic and evaluation APIs.
2. **Quantum Signal Processing (`exists_qspCircuitMatrix_eq_iff`)**: For the signal unitary $U(t) = \begin{pmatrix} t & \sqrt{1-t^2} \\ \sqrt{1-t^2} & -t \end{pmatrix}$ ($|t| \le 1$) and phase sequence $\Phi = (\phi_0, \dots, \phi_d) \in \mathbb{R}^{d+1}$, $$U_\Phi(t) = (-i)^d e^{i\phi_0 Z} \prod_{j=1}^d \bigl[U(t) e^{i\phi_j Z}\bigr] = \begin{pmatrix} p(t) & -q(t)\sqrt{1-t^2} \\ q^*(t)\sqrt{1-t^2} & p^*(t) \end{pmatrix}$$ for all $t \in [-1, 1]$ if and only if $\deg(p) \le d$, $\deg(q) \le d - 1$ ($q = 0$ when $d = 0$), $p$ has parity $d \bmod 2$, $q$ has parity $(d - 1) \bmod 2$, and $|p(t)|^2 + (1 - t^2)|q(t)|^2 = 1$ for all $t \in [-1, 1]$.

**Main declarations**

- `QuantumInformation.polyConj`, `QuantumInformation.HasParity`.
- `QuantumInformation.qspSignalMatrix`, `QuantumInformation.qspCircuitMatrix`, `QuantumInformation.qspPolyPair`, `QuantumInformation.qspTargetMatrix`, `QuantumInformation.exists_qspCircuitMatrix_eq_iff`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Low & Chuang 2017](https://doi.org/10.1103/physrevlett.118.010501), *Optimal Hamiltonian Simulation by Quantum Signal Processing*; [Gilyén, Su, Low & Wiebe 2019](https://doi.org/10.1145/3313276.3316366), *Quantum singular value transformation and beyond: exponential improvements for quantum matrix arithmetics*


### Multi-Qubit Pure-State Operator Actions, Rank-One Projectors, and Canonical States

`PaperLib.LinearAlgebra.QuantumInformation.QuantumState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumState.lean) · 46 public theorems · 8 definitions · 550 lines

This module develops the linear action of `n`-qubit matrices on `QubitSpace n`, rank-one pure-state density projectors, and canonical multi-qubit benchmark states under standard Lean axioms:

1. Matrix linear action `matAction` on `QubitSpace n`, computational-basis evaluation, adjoint inner-product pairing, and unitary norm preservation.
2. Rank-one outer-product projectors `ketProj`, Hermiticity, positive semidefiniteness, trace, and unitary equivariance.
3. Canonical multi-qubit states (`ketZero`, `ketPlus`, `tState`, `tensorKet`, `tStatePow`, `maxEntangledState`), normalization, and tensor-product compatibility.

**Main definitions**

- `PaperLib.QuantumInformation.matAction`, `PaperLib.QuantumInformation.ketProj`.
- `PaperLib.QuantumInformation.ketZero`, `PaperLib.QuantumInformation.ketPlus`, `PaperLib.QuantumInformation.tState`, `PaperLib.QuantumInformation.tensorKet`, `PaperLib.QuantumInformation.tStatePow`, `PaperLib.QuantumInformation.maxEntangledState`.

**Main results**

- `PaperLib.QuantumInformation.matAction_mul`, `PaperLib.QuantumInformation.inner_matAction_left`, `PaperLib.QuantumInformation.norm_matAction_of_mem_unitaryGroup`, `PaperLib.QuantumInformation.isNormalizedState_matAction_of_mem_unitaryGroup`.
- `PaperLib.QuantumInformation.ketProj_isHermitian`, `PaperLib.QuantumInformation.ketProj_posSemidef`, `PaperLib.QuantumInformation.trace_ketProj`, `PaperLib.QuantumInformation.ketProj_matAction`, `PaperLib.QuantumInformation.trace_ketProj_mul`.
- `PaperLib.QuantumInformation.inner_tensorKet`, `PaperLib.QuantumInformation.norm_tensorKet`, `PaperLib.QuantumInformation.matAction_tensorMat_tensorKet`, `PaperLib.QuantumInformation.ketProj_tensorKet`, `PaperLib.QuantumInformation.isNormalizedState_tStatePow`, `PaperLib.QuantumInformation.maxEntangledState_eq_sum_tensorKet`, `PaperLib.QuantumInformation.isNormalizedState_maxEntangledState`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Multi-Qubit Pure-State Operator Actions, Rank-One Projectors, and Canonical States. (46 declarations; Nielsen & Chuang 2010)

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*


### Quantum Neural Tangent Kernels and Non-Asymptotic McDiarmid Concentration

`PaperLib.LinearAlgebra.QuantumInformation.QuantumTangentKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumTangentKernel.lean) · 37 public theorems · 10 definitions · 1,377 lines

Flags: 5 formalization caveats

This module develops the Quantum Neural Tangent Kernel (QNTK) on layered parameterized multi-qubit circuits (`PaperLib.LinearAlgebra.QuantumInformation.ParameterizedCircuit`):

1. **QNN output, gradient vector, empirical QNTK, and analytic QNTK** (`QNNObservableAndQNTK`): `QuantumInformation.qnnOutput`, `QuantumInformation.qnnPartialDeriv`, `QuantumInformation.qnnGrad`, `QuantumInformation.qnnFeatureMap`, `QuantumInformation.empiricalQNTK`, `QuantumInformation.qnnInitMeasure`, `QuantumInformation.analyticQNTKOf`, `QuantumInformation.analyticQNTK`, and the exact single-qubit `Z_k` expectation identity under a `pauliXOp k` rotation.
2. **Light-cone bounded differences and McDiarmid concentration** (`QNTKConcentration`): `QuantumInformation.qntkBoundedDiffConst`, `QuantumInformation.hasBoundedDifferences_empiricalQNTK`, `QuantumInformation.measureReal_abs_empiricalQNTK_sub_analyticQNTKOf_ge_le`, `QuantumInformation.measureReal_abs_empiricalQNTK_sub_analyticQNTK_ge_le`, and asymptotic convergence in probability under light-cone scaling and uniform lower-bounded kernel normalization `0 < c_K ≤ |N_K m|`.
3. **Non-vacuity and sharpness witnesses** (`Witnesses`): a non-constant 2-qubit concentration witness, a discrete counterexample proving the two-sided exponential prefactor `2` cannot be replaced by `1` for any exponent constant `c > 0`, and a scaling counterexample showing asymptotic convergence fails when `N_K m = 1 / m`.

**Main declarations**

- `QuantumInformation.qnnOutput`, `QuantumInformation.qnnPartialDeriv`, `QuantumInformation.qnnGrad`, `QuantumInformation.qnnFeatureMap`, `QuantumInformation.empiricalQNTK`, `QuantumInformation.qnnInitMeasure`, `QuantumInformation.analyticQNTKOf`, `QuantumInformation.analyticQNTK`, `QuantumInformation.inner_qnnFeatureMap_eq_empiricalQNTK`, `QuantumInformation.expectationValue_pauliZOp_pauliRotOp_pauliXOp_ket_zero`.
- `QuantumInformation.qntkBoundedDiffConst`, `QuantumInformation.hasBoundedDifferences_empiricalQNTK`, `QuantumInformation.measureReal_abs_empiricalQNTK_sub_analyticQNTKOf_ge_le`, `QuantumInformation.measureReal_abs_empiricalQNTK_sub_analyticQNTK_ge_le`, `QuantumInformation.tendsto_measureReal_abs_empiricalQNTK_sub_analyticQNTK_zero`.
- `QuantumInformation.exists_nontrivial_qntk_concentration_witness`, `QuantumInformation.exists_discrete_empiricalQNTK_violating_unit_exp_prefactor`, `QuantumInformation.exists_unbounded_empiricalQNTK_failing_convergence_of_inv_norm`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Liu, Tacchino, Glick et al. 2022](https://doi.org/10.1103/prxquantum.3.030323), *Representation Learning via Quantum Neural Tangent Kernels*; [Bravyi, Hastings & Verstraete 2006](https://doi.org/10.1103/physrevlett.97.050401), *Lieb-Robinson Bounds and the Generation of Correlations and Topological Quantum Order*


### Quantum Fourier Transform, Phase Estimation, and QPE Singular Vector Transition

`PaperLib.LinearAlgebra.QuantumInformation.QuantumWalkSVD.PhaseEstimation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumWalkSVD/PhaseEstimation.lean) · 19 public theorems · 7 definitions · 1,496 lines

This module develops the $t$-qubit quantum Fourier transform $F_t$, the quantum phase estimation circuit $U_{\mathrm{PE}}(W, t)$ for a unitary operator $W$, the signed phase angle decomposition $\tilde{\theta}_m$, and the finite-precision QPE singular vector transition circuit $U_{\mathrm{SVT}}(W, t)$ together with its $O(\varepsilon)$ non-dyadic approximation error bound.

**Main declarations**

- `PaperLib.QuantumInformation.qftMatrix`, `PaperLib.QuantumInformation.qftMatrix_def`, `PaperLib.QuantumInformation.qftMatrix_apply`, `PaperLib.QuantumInformation.qftMatrix_mem_unitaryGroup`.
- `PaperLib.QuantumInformation.qpeControlledPow`, `PaperLib.QuantumInformation.qpeControlledPow_def`, `PaperLib.QuantumInformation.qpeControlledPow_apply`, `PaperLib.QuantumInformation.qpeControlledPow_mem_unitaryGroup`.
- `PaperLib.QuantumInformation.qpeUnitary`, `PaperLib.QuantumInformation.qpeUnitary_def`, `PaperLib.QuantumInformation.qpeUnitary_apply`, `PaperLib.QuantumInformation.qpeUnitary_mem_unitaryGroup`, `PaperLib.QuantumInformation.qpePhaseAmp`, `PaperLib.QuantumInformation.qpePhaseAmp_def`, `PaperLib.QuantumInformation.qpeUnitary_mulVec_zero_eigenvector`.
- `PaperLib.QuantumInformation.signedPhaseAngle`, `PaperLib.QuantumInformation.signedPhaseAngle_def`, `PaperLib.QuantumInformation.qpeControlledPhase`, `PaperLib.QuantumInformation.qpeControlledPhase_def`, `PaperLib.QuantumInformation.qpeControlledPhase_apply`, `PaperLib.QuantumInformation.qpeControlledPhase_mem_unitaryGroup`.
- `PaperLib.QuantumInformation.qpeSingularVectorStep`, `PaperLib.QuantumInformation.qpeSingularVectorStep_def`, `PaperLib.QuantumInformation.qpeSingularVectorStep_mem_unitaryGroup`, `PaperLib.QuantumInformation.qpeSingularVectorStep_error_bound`.
- `PaperLib.QuantumInformation.qpeSingularVectorStep_sub_mulVec_left_counterexample`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Cleve & Watrous 2000](https://doi.org/10.1109/sfcs.2000.892140), *Fast parallel circuits for the quantum Fourier transform*; [Barenco, Ekert, Suominen & Törmä 1996](https://doi.org/10.1103/physreva.54.139), *Approximate quantum Fourier transform and decoherence*; [Szegedy 2004](https://doi.org/10.1109/focs.2004.53), *Quantum speed-up of Markov chain based algorithms*


### Szegedy Reflection Walks and Exact Singular Vector Transition

`PaperLib.LinearAlgebra.QuantumInformation.QuantumWalkSVD.ReflectionWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumWalkSVD/ReflectionWalk.lean) · 37 public theorems · 9 definitions · 1,163 lines

Flags: 3 formalization caveats

This module develops finite-dimensional Szegedy reflection walks ($W = R_N R_M$ with $R_M = 2 M M^H - I$), two-dimensional invariant singular subspaces with eigenbasis $|\lambda^\pm\rangle$ and eigenvalues $e^{\mp i \chi}$ ($\chi = 2\arccos(\sigma/s)$), and the exact unitary singular vector transition $U \in \mathrm{U}(\alpha)$ mapping $M u_k \mapsto N v_k$.

**Main declarations**

- `PaperLib.QuantumInformation.reflectSubspace`, `PaperLib.QuantumInformation.reflectSubspace_def`, `PaperLib.QuantumInformation.reflectSubspace_apply`, `PaperLib.QuantumInformation.reflectSubspace_isHermitian`, `PaperLib.QuantumInformation.reflectSubspace_mul_self`, `PaperLib.QuantumInformation.reflectSubspace_mem_unitaryGroup`, `PaperLib.QuantumInformation.reflectSubspace_mulVec_isometry`, `PaperLib.QuantumInformation.reflectSubspace_mulVec_orthogonal`, `PaperLib.QuantumInformation.reflectionWalk`, `PaperLib.QuantumInformation.reflectionWalk_def`, `PaperLib.QuantumInformation.reflectionWalk_apply`, `PaperLib.QuantumInformation.reflectionWalk_mem_unitaryGroup`.
- `PaperLib.QuantumInformation.reflectionWalk_mulVec_left`, `PaperLib.QuantumInformation.reflectionWalk_mulVec_right`, `PaperLib.QuantumInformation.singularValue_div_le_one`, `PaperLib.QuantumInformation.singularValue_div_mem_Icc`, `PaperLib.QuantumInformation.singularWalkBasis1`, `PaperLib.QuantumInformation.singularWalkBasis1_def`, `PaperLib.QuantumInformation.singularWalkBasis1_apply`, `PaperLib.QuantumInformation.singularWalkBasis2`, `PaperLib.QuantumInformation.singularWalkBasis2_def`, `PaperLib.QuantumInformation.singularWalkBasis2_apply`, `PaperLib.QuantumInformation.singularWalkBasis_orthonormal`, `PaperLib.QuantumInformation.reflectionWalk_mulVec_basis1`, `PaperLib.QuantumInformation.reflectionWalk_mulVec_basis2`, `PaperLib.QuantumInformation.reflectionWalk_mulVec_basis_rotation`, `PaperLib.QuantumInformation.singularWalkEigenvectorPlus`, `PaperLib.QuantumInformation.singularWalkEigenvectorPlus_def`, `PaperLib.QuantumInformation.singularWalkEigenvectorPlus_apply`, `PaperLib.QuantumInformation.singularWalkEigenvectorMinus`, `PaperLib.QuantumInformation.singularWalkEigenvectorMinus_def`, `PaperLib.QuantumInformation.singularWalkEigenvectorMinus_apply`, `PaperLib.QuantumInformation.singularWalkEigenvectors_orthonormal`, `PaperLib.QuantumInformation.reflectionWalk_mulVec_eigenvectorPlus`, `PaperLib.QuantumInformation.reflectionWalk_mulVec_eigenvectorMinus`, `PaperLib.QuantumInformation.isometry_mulVec_left_eq_eigenvectors`, `PaperLib.QuantumInformation.isometry_mulVec_right_eq_eigenvectors`.
- `PaperLib.QuantumInformation.singularSubspace_dot_eq_zero_of_ne`, `PaperLib.QuantumInformation.singularSubspace_pairwise_orthogonal`, `PaperLib.QuantumInformation.singularVectorTransitionUnitary`, `PaperLib.QuantumInformation.singularVectorTransitionUnitary_def`, `PaperLib.QuantumInformation.singularVectorTransitionUnitary_mem_unitaryGroup`, `PaperLib.QuantumInformation.singularVectorTransitionUnitary_mulVec`, `PaperLib.QuantumInformation.singularVectorTransitionUnitary_conj_mulVec`.

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Szegedy 2004](https://doi.org/10.1109/focs.2004.53), *Quantum speed-up of Markov chain based algorithms*


### Pure-State Matrices, Frobenius Norm, Rectangular SVD, Schmidt Decomposition, and Swap Test

`PaperLib.LinearAlgebra.QuantumInformation.QuantumWalkSVD.Schmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumWalkSVD/Schmidt.lean) · 39 public theorems · 9 definitions · 1,226 lines

This module develops finite-dimensional matrix and quantum-information foundations for quantum singular value estimation and bipartite state analysis:

1. **Pure-state rank-one operators and Frobenius norm**: `PaperLib.Matrix.pureStateMatrix` (`ψ ψᴴ`), Hermiticity, positive semidefiniteness, trace norm identity, and density-matrix certification, alongside `PaperLib.Matrix.frobeniusNormSq` and `PaperLib.Matrix.hilbertSchmidtNorm` with trace characterization `‖A‖_F^2 = Re tr(Aᴴ * A)`.
2. **Rectangular diagonal matrices and rectangular unitary SVD**: `PaperLib.Matrix.singularDiagonal` via `Fintype.equivFin` and `PaperLib.Matrix.exists_unitary_rect_svd` over any `[RCLike 𝕜]` (`ℝ` or `ℂ`), giving `A = U * singularDiagonal ι κ σ * Vᴴ`, entrywise singular-vector expansion, column orthonormality, and `PaperLib.Matrix.frobeniusNormSq_eq_sum_singularValues_sq`.
3. **Bipartite Schmidt decomposition**: `PaperLib.QuantumInformation.exists_schmidt_decomposition` for any normalized state `ψ : ι × κ → ℂ`.
4. **Partial trace of vectorized operators**: `PaperLib.Matrix.partialTraceRight_pureStateMatrix_bipartite`, `PaperLib.Matrix.partialTraceLeft_pureStateMatrix_vec`, `PaperLib.Matrix.partialTraceRight_pureStateMatrix_vec`, and Hermitian specializations `PaperLib.Matrix.IsHermitian.partialTraceLeft_pureStateMatrix_vec` (`R ^ 2`) and `PaperLib.Matrix.IsHermitian.partialTraceRight_pureStateMatrix_vec` (`(R ^ 2)ᵀ`).
5. **Multi-qubit destructive swap test**: `PaperLib.QuantumInformation.QubitBasis`, `PaperLib.QuantumInformation.xorBits`, `PaperLib.QuantumInformation.bitInnerSign`, `PaperLib.QuantumInformation.destructiveSwapTestUnitary`, `PaperLib.QuantumInformation.destructiveSwapTestProb`, unitarity (`PaperLib.QuantumInformation.destructiveSwapTestUnitary_mem_unitaryGroup`), probability axioms, and the SWAP expectation theorem `PaperLib.QuantumInformation.destructiveSwapTest_expectation_eq_trace` (`𝔼[(-1)^{x · w}] = tr(σ τ)`), together with a concrete `Fin 2` partial-trace conjugation separation theorem.

**Main declarations**

- `PaperLib.Matrix.pureStateMatrix`, `PaperLib.Matrix.pureStateMatrix_def`, `PaperLib.Matrix.pureStateMatrix_apply`, `PaperLib.Matrix.pureStateMatrix_isHermitian`, `PaperLib.Matrix.pureStateMatrix_posSemidef`, `PaperLib.Matrix.trace_pureStateMatrix`, `PaperLib.Matrix.isDensityMatrix_pureStateMatrix`.
- `PaperLib.Matrix.frobeniusNormSq`, `PaperLib.Matrix.hilbertSchmidtNorm`, `PaperLib.Matrix.frobeniusNormSq_def`, `PaperLib.Matrix.hilbertSchmidtNorm_def`, `PaperLib.Matrix.frobeniusNormSq_apply`, `PaperLib.Matrix.frobeniusNormSq_nonneg`, `PaperLib.Matrix.hilbertSchmidtNorm_nonneg`, `PaperLib.Matrix.hilbertSchmidtNorm_sq`, `PaperLib.Matrix.frobeniusNormSq_eq_re_trace_conjTranspose_mul_self`.
- `PaperLib.Matrix.singularDiagonal`, `PaperLib.Matrix.singularDiagonal_def`, `PaperLib.Matrix.singularDiagonal_apply`, `PaperLib.Matrix.exists_unitary_rect_svd`, `PaperLib.Matrix.frobeniusNormSq_eq_sum_singularValues_sq`.
- `PaperLib.Matrix.partialTraceRight_pureStateMatrix_bipartite`, `PaperLib.Matrix.partialTraceLeft_pureStateMatrix_bipartite`, `PaperLib.Matrix.partialTraceLeft_pureStateMatrix_vec`, `PaperLib.Matrix.partialTraceRight_pureStateMatrix_vec`, `PaperLib.Matrix.partialTraceRight_pureStateMatrix_vec_eq_transpose_mul_map_star`, `PaperLib.Matrix.IsHermitian.partialTraceLeft_pureStateMatrix_vec`, `PaperLib.Matrix.IsHermitian.partialTraceRight_pureStateMatrix_vec`, `PaperLib.Matrix.IsHermitian.partialTraceRight_pureStateMatrix_vec_eq_map_star`.
- `PaperLib.QuantumInformation.exists_schmidt_decomposition`, `PaperLib.QuantumInformation.QubitBasis`, `PaperLib.QuantumInformation.xorBits`, `PaperLib.QuantumInformation.bitInnerSign`, `PaperLib.QuantumInformation.destructiveSwapTestUnitary`, `PaperLib.QuantumInformation.destructiveSwapTestProb`, `PaperLib.QuantumInformation.destructiveSwapTestProb_apply`, `PaperLib.QuantumInformation.destructiveSwapTestUnitary_mem_unitaryGroup`, `PaperLib.QuantumInformation.destructiveSwapTestProb_nonneg`, `PaperLib.QuantumInformation.sum_destructiveSwapTestProb_eq_one`, `PaperLib.QuantumInformation.destructiveSwapTest_expectation_eq_trace`, `PaperLib.QuantumInformation.partialTrace_vec_hermitian_conj_separation_fin_two`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Reinsch 1970](https://doi.org/10.1007/bf02163027), *Singular value decomposition and least squares solutions*; [Horodecki, Horodecki, Horodecki & Horodecki 2009](https://doi.org/10.1103/revmodphys.81.865), *Quantum entanglement*


### Complex Stiefel Frames, Complex Ky Fan Trace Principle, and Weighted Ky Fan Optimization

`PaperLib.LinearAlgebra.QuantumInformation.QuantumWalkSVD.WeightedKyFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuantumWalkSVD/WeightedKyFan.lean) · 31 public theorems · 6 definitions · 1,388 lines

Flags: 1 formalization caveat

This module establishes the complex Stiefel manifold `PaperLib.Matrix.complexStiefelSet`, the complex Hermitian Ky Fan trace inequality and attainment principle, and the weighted Ky Fan variational framework (`PaperLib.QuantumInformation.weightedBasisDensity`, `PaperLib.QuantumInformation.weightedSpectralObjective`, `PaperLib.QuantumInformation.weightedSpectralCost`, and `PaperLib.QuantumInformation.topSpectralProjector`) for variational quantum singular-value and spectral subspace recovery.

**Main declarations**

- `PaperLib.Matrix.complexStiefelSet`, `PaperLib.Matrix.complexStiefelSet_def`, `PaperLib.Matrix.mem_complexStiefelSet_iff`, `PaperLib.Matrix.IsHermitian.conjTranspose_mul_mul`: the complex Stiefel manifold `St(ι, κ, ℂ) = {V : Matrix ι κ ℂ | Vᴴ * V = 1}` and Hermitian congruence under rectangular frames.
- `PaperLib.Matrix.IsHermitian.re_trace_conjTranspose_mul_le_sum_eigenvalues₀`, `PaperLib.Matrix.IsHermitian.exists_mem_complexStiefelSet_re_trace_eq_sum_eigenvalues₀`: complex Ky Fan trace upper bound `Re tr(Vᴴ * H * V) ≤ ∑ i : Fin k, λᵢ(H)` over `St(ι, Fin k, ℂ)` and exact attainment by the leading `k` columns of `hH.eigenvectorUnitary`.
- `PaperLib.QuantumInformation.weightedBasisDensity`, `PaperLib.QuantumInformation.weightedBasisDensity_def`, `PaperLib.QuantumInformation.weightedBasisDensity_apply`, `PaperLib.QuantumInformation.weightedBasisDensity_isDensityMatrix`: the normalized weighted basis density matrix `Φ * diag(q_i / ∑ j, q_j) * Φᴴ` and proof that it is a density matrix when `Φ ∈ St(ι, Fin L, ℂ)`, `0 ≤ q`, and `0 < ∑ j, q j`.
- `PaperLib.QuantumInformation.weightedSpectralObjective`, `PaperLib.QuantumInformation.weightedSpectralObjective_def`, `PaperLib.QuantumInformation.weightedSpectralCost`, `PaperLib.QuantumInformation.weightedSpectralCost_def`, `PaperLib.QuantumInformation.weightedSpectralCost_eq_sum`, `PaperLib.QuantumInformation.weightedSpectralObjective_eq_sum_mul_cost`, `PaperLib.QuantumInformation.sum_mul_weightedSpectralCost_eq_objective`: weighted Ky Fan objective `L_{ρ, Φ, q}(U)`, normalized trace cost `C_{ρ, Φ, q}(U)`, and their exact scaling relation.
- `PaperLib.QuantumInformation.topSpectralProjector`, `PaperLib.QuantumInformation.topSpectralProjector_def`, `PaperLib.QuantumInformation.topSpectralProjector_apply`, `PaperLib.QuantumInformation.weightedSpectralObjective_le_sum_mul_eigenvalues₀`, `PaperLib.QuantumInformation.exists_unitary_weightedSpectralObjective_eq`, `PaperLib.QuantumInformation.eq_eigenvalues₀_of_weightedSpectralObjective_eq`, `PaperLib.QuantumInformation.signalProjector_eq_of_weightedSpectralObjective_eq`, `PaperLib.QuantumInformation.range_toEuclideanLin_eq_of_weightedSpectralObjective_eq`, `PaperLib.QuantumInformation.isEigenvector_of_weightedSpectralObjective_eq`: global upper bound, unitary attainment, individual Rayleigh-quotient recovery for strictly decreasing positive weights, top-`L` spectral projector recovery under a spectral gap, and individual eigenvector recovery.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Fan 1949](https://doi.org/10.1073/pnas.35.11.652), *On a Theorem of Weyl Concerning Eigenvalues of Linear Transformations I*


### Multi-Qubit Quantum Gate Matrices and Pauli Strings

`PaperLib.LinearAlgebra.QuantumInformation.QubitGates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QubitGates.lean) · 108 public theorems · 20 definitions · 1,131 lines

This module develops single-qubit and multi-qubit quantum gate matrices on `Matrix Bool Bool ℂ` and `Matrix (Fin n → Bool) (Fin n → Bool) ℂ` under standard Lean axioms, building on `Cslib.Quantum.Qubits`, `Cslib.Quantum.ket`, `Cslib.Tensor.piKronecker`, and single-qubit matrices from `CslibFrontier`:

1. Multi-qubit Hilbert space `QubitSpace`, computational basis kets `ket`, normalization predicate `IsNormalizedState`, single-bit flip `bitFlip`, finite Kronecker products `piKronecker`, and canonical equivalences `boolEquivFinTwo` and `splitBitEquiv`.
2. Single-qubit gate matrices (`pauliSingleMat`, `hadamardBoolMat`, `phaseSMat`, `tGateMat`) with bridges to `Cslib.Quantum.pauliX`, `Cslib.Quantum.pauliY`, `Cslib.Quantum.pauliZ`, and `Cslib.Quantum.Gate.hadamardMatrix`, Hermiticity, involution, and unitarity.
3. Multi-qubit site embeddings and tensor operations (`qubitEmbedMat`, `pauliStringMat`, `tensorMat`), two-qubit and multi-qubit controlled gates (`cnotMat`, `czMat`, `multiCtrlZMat`, `toffoliMat`), algebraic relations, and unitarity.

**Main definitions**

- `PaperLib.QuantumInformation.QubitSpace`, `PaperLib.QuantumInformation.ket`, `PaperLib.QuantumInformation.IsNormalizedState`, `PaperLib.QuantumInformation.bitFlip`, `PaperLib.QuantumInformation.piKronecker`, `PaperLib.QuantumInformation.boolEquivFinTwo`, `PaperLib.QuantumInformation.splitBitEquiv`.
- `PaperLib.QuantumInformation.pauliSingleMat`, `PaperLib.QuantumInformation.hadamardBoolMat`, `PaperLib.QuantumInformation.phaseSMat`, `PaperLib.QuantumInformation.tGateMat`.
- `PaperLib.QuantumInformation.qubitEmbedMat`, `PaperLib.QuantumInformation.pauliStringMat`, `PaperLib.QuantumInformation.tensorMat`, `PaperLib.QuantumInformation.cnotMat`, `PaperLib.QuantumInformation.czMat`, `PaperLib.QuantumInformation.multiCtrlZMat`, `PaperLib.QuantumInformation.toffoliMat`.

**Main results**

- `PaperLib.QuantumInformation.pauliSingleMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.hadamardBoolMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.phaseSMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.tGateMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.tGateMat_mul_self`.
- `PaperLib.QuantumInformation.qubitEmbedMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.pauliStringMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.tensorMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.cnotMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.czMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.multiCtrlZMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.toffoliMat_mem_unitaryGroup`, `PaperLib.QuantumInformation.toffoliMat_eq_hadamard_mul_multiCtrlZMat`, `PaperLib.QuantumInformation.tGateMat_ne_phaseSMat_and_not_isHermitian`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Multi-Qubit Quantum Gate Matrices and Pauli Strings. (108 declarations; Nielsen & Chuang 2010; Gottesman 1997)

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Gottesman 1997](https://doi.org/10.48550/arxiv.quant-ph/9705052), *Stabilizer Codes and Quantum Error Correction*


### Qudit Tensor Spaces, Quantum Fourier Transform, and GHZ States

`PaperLib.LinearAlgebra.QuantumInformation.QuditFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/QuditFourier.lean) · 25 public theorems · 7 definitions · 603 lines

Flags: 1 formalization caveat

This module develops multi-qudit Hilbert space tensor bridges, diagonal phase unitaries, the single-qudit Quantum Fourier Transform on $\ell^2(\mathbb{Z}/d\mathbb{Z}, \mathbb{C})$, and $n$-qudit Greenberger–Horne–Zeilinger (GHZ) states:

- Tensor product bridges between indexed tensor products $\bigotimes_{i \in \iota} \ell^2(X_i, \mathbb{C})$ and multi-qudit Hilbert spaces $\ell^2(\prod_{i \in \iota} X_i, \mathbb{C})$, together with tensor products of unitary operators.
- Complex $d$-th roots of unity, diagonal phase unitaries on $\ell^2(\mathbb{Z}/d\mathbb{Z}, \mathbb{C})$, and the single-qudit Quantum Fourier Transform.
- $n$-qudit Greenberger–Horne–Zeilinger (GHZ) states in coordinate and tensor-product form.

**Main definitions**

- `QuantumInformation.quditTensorEquiv`: canonical $\mathbb{C}$-linear equivalence between $\bigotimes_{i \in \iota} \ell^2(X_i, \mathbb{C})$ and $\ell^2(\prod_{i \in \iota} X_i, \mathbb{C})$.
- `QuantumInformation.tensorLinearIsometryEquiv`: tensor product of factorwise unitary operators (`LinearIsometryEquiv`) on multi-qudit Hilbert spaces.
- `QuantumInformation.rootOfUnityPow`: continuous complex $d$-th root-of-unity exponential $\exp(2\pi i r / d)$.
- `QuantumInformation.diagPhaseUnitaryZMod`: diagonal phase gate on $\ell^2(\mathbb{Z}/d\mathbb{Z}, \mathbb{C})$ acting by $\exp(2\pi i \theta(k) / d)$.
- `QuantumInformation.qftUnitary`: single-qudit Quantum Fourier Transform unitary on $\ell^2(\mathbb{Z}/d\mathbb{Z}, \mathbb{C})$.
- `QuantumInformation.quditGHZ`, `QuantumInformation.quditGHZTensor`: $n$-qudit GHZ state in coordinate and indexed tensor-product form.

**Main results**

- `QuantumInformation.quditTensorEquiv_def`, `QuantumInformation.quditTensorEquiv_tprod_apply`, `QuantumInformation.quditTensorEquiv_symm_single`, `QuantumInformation.quditTensorEquiv_tprod_single`, `QuantumInformation.inner_quditTensorEquiv_tprod`: coordinate, basis, and inner-product factorization laws for `quditTensorEquiv`.
- `QuantumInformation.tensorLinearIsometryEquiv_eq_piTensorProduct_map`, `QuantumInformation.tensorLinearIsometryEquiv_tprod_apply`, `QuantumInformation.tensorLinearIsometryEquiv_single_apply`: compatibility of `tensorLinearIsometryEquiv` with `PiTensorProduct.map`, pure tensors, and computational basis vectors.
- `QuantumInformation.rootOfUnityPow_def`, `QuantumInformation.rootOfUnityPow_zero`, `QuantumInformation.rootOfUnityPow_add`, `QuantumInformation.rootOfUnityPow_neg`, `QuantumInformation.rootOfUnityPow_natCast_mul_self`, `QuantumInformation.rootOfUnityPow_zmod_val`, `QuantumInformation.rootOfUnityPow_intCast`, `QuantumInformation.norm_rootOfUnityPow`, `QuantumInformation.star_rootOfUnityPow`: algebraic, periodicity, unit-modulus, conjugation, and `ZMod.stdAddChar` bridge properties of `rootOfUnityPow`.
- `QuantumInformation.diagPhaseUnitaryZMod_apply`, `QuantumInformation.diagPhaseUnitaryZMod_single`, `QuantumInformation.qftUnitary_apply`, `QuantumInformation.qftUnitary_single`: coordinate and computational-basis action of `diagPhaseUnitaryZMod` and `qftUnitary`.
- `QuantumInformation.quditGHZ_def`, `QuantumInformation.quditGHZTensor_def`, `QuantumInformation.quditTensorEquiv_quditGHZTensor`, `QuantumInformation.isNormalizedState_quditGHZ`: tensor-bridge identification and unit-norm proof for $n$-qudit GHZ states.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Cleve & Watrous 2000](https://doi.org/10.1109/sfcs.2000.892140), *Fast parallel circuits for the quantum Fourier transform*; [Barenco, Ekert, Suominen & Törmä 1996](https://doi.org/10.1103/physreva.54.139), *Approximate quantum Fourier transform and decoherence*


### Randomized Pauli Measurement Distributions and Classical Shadow Datasets

`PaperLib.LinearAlgebra.QuantumInformation.RandomizedMeasurement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/RandomizedMeasurement.lean) · 43 public theorems · 12 definitions · 826 lines

This module constructs the discrete probability distributions arising from randomized local Pauli measurements (classical shadows) on an arbitrary finite qubit index set `V`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- the single-shot state measurement distribution `PaperLib.QuantumInformation.stateShadowProb` and `PaperLib.QuantumInformation.stateShadowPMF` over multi-qubit product stabilizer outcomes, together with exact classical shadow unbiasedness for Hermitian matrices and observable expectations;
- the single-shot channel and unitary measurement distributions `PaperLib.QuantumInformation.channelShadowProb`, `PaperLib.QuantumInformation.channelShadowPMF`, and `PaperLib.QuantumInformation.unitaryShadowPMF` over pairs of uniformly prepared product stabilizer inputs and randomized Pauli measurement outcomes, together with input-conditional and full process shadow unbiasedness;
- the i.i.d. `N`-sample product distribution `PaperLib.QuantumInformation.iidPMF` and its specializations `PaperLib.QuantumInformation.stateShadowDatasetPMF` and `PaperLib.QuantumInformation.channelShadowDatasetPMF` to shadow datasets of size `N`.

**Main definitions**

- `PaperLib.QuantumInformation.StateShadowSample`, `PaperLib.QuantumInformation.stateShadowProb`, `PaperLib.QuantumInformation.stateShadowPMF`: single-shot randomized Pauli measurement sample space, Born-rule probabilities, and probability mass function for a quantum state.
- `PaperLib.QuantumInformation.ChannelShadowSample`, `PaperLib.QuantumInformation.channelShadowProb`, `PaperLib.QuantumInformation.channelShadowPMF`, `PaperLib.QuantumInformation.unitaryShadowPMF`: single-shot sample space, joint probabilities, and probability mass functions for CPTP channels and unitary conjugation channels.
- `PaperLib.QuantumInformation.StateShadowDataset`, `PaperLib.QuantumInformation.ChannelShadowDataset`, `PaperLib.QuantumInformation.iidPMF`, `PaperLib.QuantumInformation.stateShadowDatasetPMF`, `PaperLib.QuantumInformation.channelShadowDatasetPMF`: `N`-sample i.i.d. product distributions and state/channel classical shadow datasets.

**Main results**

- `PaperLib.QuantumInformation.stateShadowProb_nonneg`, `PaperLib.QuantumInformation.sum_stateShadowProb_eq_re_trace`, `PaperLib.QuantumInformation.sum_stateShadowProb`, `PaperLib.QuantumInformation.stateShadowProb_le_one`, `PaperLib.QuantumInformation.stateShadowPMF_apply`: positivity, unit normalization, and mass evaluation for state shadow measurements.
- `PaperLib.QuantumInformation.sum_stateShadowProb_smul_prodSnapshot`, `PaperLib.QuantumInformation.sum_stateShadowProb_smul_trace_snapshot`, `PaperLib.QuantumInformation.sum_stateShadowProb_mul_trace_snapshot`, `PaperLib.QuantumInformation.multiQubit_shadow_inversion_dual`: classical shadow unbiasedness and dual shadow inversion for Hermitian states, operators, and observables.
- `PaperLib.QuantumInformation.channelShadowProb_nonneg`, `PaperLib.QuantumInformation.sum_channelShadowProb_snd`, `PaperLib.QuantumInformation.sum_channelShadowProb`, `PaperLib.QuantumInformation.channelShadowProb_le_one`, `PaperLib.QuantumInformation.channelShadowPMF_apply`, `PaperLib.QuantumInformation.unitaryShadowPMF_apply`: positivity, input marginal, and unit normalization for channel and unitary shadow measurements.
- `PaperLib.QuantumInformation.sum_channelShadowProb_smul_prodSnapshot_snd`, `PaperLib.QuantumInformation.sum_channelShadowProb_process_unbiased`: input-conditional and full process shadow unbiasedness for CPTP channels.
- `PaperLib.QuantumInformation.iidPMF_apply`, `PaperLib.QuantumInformation.iidPMF_apply_toReal`, `PaperLib.QuantumInformation.iidPMF_zero`, `PaperLib.QuantumInformation.iidPMF_map_eval`, `PaperLib.QuantumInformation.stateShadowDatasetPMF_apply`, `PaperLib.QuantumInformation.stateShadowDatasetPMF_apply_toReal`, `PaperLib.QuantumInformation.channelShadowDatasetPMF_apply`, `PaperLib.QuantumInformation.channelShadowDatasetPMF_apply_toReal`: product evaluation, zero-shot base case, and single-coordinate marginals for i.i.d. shadow datasets.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Huang, Kueng & Preskill 2020](https://doi.org/10.1038/s41567-020-0932-7), *Predicting many properties of a quantum system from very few measurements*


### Quantum Covariance Calculus, Deviation Decomposition, and Robertson–Schrödinger Uncertainty

`PaperLib.LinearAlgebra.QuantumInformation.RobertsonSchrodinger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/RobertsonSchrodinger.lean) · 43 public theorems · 1 definitions · 642 lines

This module develops the operator calculus of symmetrized quantum covariance, the decomposition of inner products of shifted deviation vectors into real covariance and imaginary commutator parts, the Robertson–Schrödinger and Robertson–Heisenberg uncertainty relations (including their canonical commutation relation specializations), and the resulting quantum Cauchy–Schwarz covariance inequalities and variance sum identities:

1. Symmetry of anticommutators of symmetric operators, pure imaginarity of commutator expectation inner products, symmetry and bundled $\mathbb{R}$-bilinearity of quantum covariance (`covarianceBilin`), vanishing of covariance with the identity operator and shift invariance under real identity multiples in normalized states, reduction of quantum covariance for commuting observables and uncentered second-moment self-covariance, and the decomposition of the deviation inner product $\langle \Delta_\psi A\,\psi, \Delta_\psi B\,\psi \rangle_{\mathbb{C}}$ into its real part $\mathrm{Cov}_\psi(A, B)$ and imaginary part $\frac{1}{2}\mathrm{Im}\langle \psi, [A, B]\psi \rangle_{\mathbb{C}}$.
2. The Robertson–Schrödinger uncertainty inequality $\mathrm{Cov}_\psi(A, B)^2 + \frac{1}{4}\|\langle \psi, [A, B]\psi \rangle_{\mathbb{C}}\|^2 \le \mathrm{Var}_\psi(A)\,\mathrm{Var}_\psi(B)$, the Robertson–Heisenberg variance and standard-deviation uncertainty bounds, and their canonical commutation relation (CCR) specializations when $[A, B]\psi = ic\psi$ for $c \in \mathbb{R}$.
3. The quantum Cauchy–Schwarz covariance bounds, reduction of the Robertson–Schrödinger left-hand side for commuting observables, vanishing of covariance with zero-variance (sharp) observables, the two-observable variance sum and difference identities $\mathrm{Var}_\psi(A \pm B) = \mathrm{Var}_\psi(A) + \mathrm{Var}_\psi(B) \pm 2\,\mathrm{Cov}_\psi(A, B)$, and variance additivity for uncorrelated observables.

**Main declarations**

- `QuantumInformation.isSymmetric_anticommutatorOp`: the anticommutator $\{A, B\}$ of two symmetric operators is symmetric.
- `QuantumInformation.re_inner_commutatorOp_eq_zero`, `QuantumInformation.norm_sq_inner_commutatorOp_eq_im_sq`: for symmetric operators $A$ and $B$, $\langle \psi, [A, B]\psi \rangle_{\mathbb{C}}$ has zero real part and squared modulus equal to the square of its imaginary part.
- `QuantumInformation.covariance_comm`, `QuantumInformation.covariance_self`: symmetry $\mathrm{Cov}_\psi(A, B) = \mathrm{Cov}_\psi(B, A)$ and self-covariance identity $\mathrm{Cov}_\psi(A, A) = \mathrm{Var}_\psi(A)$ for a symmetric observable in a normalized state.
- `QuantumInformation.covariance_add_left`, `QuantumInformation.covariance_add_right`, `QuantumInformation.covariance_sub_left`, `QuantumInformation.covariance_sub_right`, `QuantumInformation.covariance_neg_left`, `QuantumInformation.covariance_neg_right`, `QuantumInformation.covariance_real_smul_left`, `QuantumInformation.covariance_real_smul_right`, `QuantumInformation.covariance_smul_left`, `QuantumInformation.covariance_smul_right`, `QuantumInformation.covarianceBilin`: $\mathbb{R}$-bilinearity of quantum covariance in both operator arguments and its bundled $\mathbb{R}$-bilinear form.
- `QuantumInformation.IsNormalizedState.covariance_id_right`, `QuantumInformation.IsNormalizedState.covariance_id_left`, `QuantumInformation.IsNormalizedState.covariance_add_ofReal_smul_id_left`, `QuantumInformation.IsNormalizedState.covariance_add_ofReal_smul_id_right`, `QuantumInformation.IsNormalizedState.covariance_add_smul_id_left`, `QuantumInformation.IsNormalizedState.covariance_add_smul_id_right`: vanishing of quantum covariance with the identity operator $\mathrm{id}_H$ and shift invariance under real scalar multiples of $\mathrm{id}_H$ in any normalized state.
- `QuantumInformation.covariance_eq_expectationValue_comp_sub_mul_of_commutatorOp_eq_zero`, `QuantumInformation.covariance_self_eq_expectationValue_comp_self_sub_sq`: product-expectation formula for the covariance of commuting operators and unconditional uncentered second-moment formula for self-covariance.
- `QuantumInformation.inner_deviationOp_add_swap`, `QuantumInformation.inner_deviationOp_sub_swap`, `QuantumInformation.re_inner_deviationOp_eq_covariance`, `QuantumInformation.im_inner_deviationOp_eq_half_im_commutatorOp`, `QuantumInformation.norm_sq_inner_deviationOp_eq`: decomposition of the deviation inner product $\langle \Delta_\psi A\,\psi, \Delta_\psi B\,\psi \rangle_{\mathbb{C}}$ and its squared modulus into covariance and commutator terms.
- `QuantumInformation.robertson_schrodinger_uncertainty`: the Robertson–Schrödinger uncertainty inequality.
- `QuantumInformation.heisenberg_variance_uncertainty`, `QuantumInformation.heisenberg_stdDev_uncertainty`: the Robertson–Heisenberg variance and standard-deviation uncertainty inequalities.
- `QuantumInformation.robertson_schrodinger_uncertainty_of_commutatorOp_eq_smul`, `QuantumInformation.heisenberg_stdDev_uncertainty_of_commutatorOp_eq_smul`: canonical commutation relation (CCR) specializations of the Robertson–Schrödinger and Robertson–Heisenberg uncertainty inequalities.
- `QuantumInformation.covariance_sq_le_variance_mul_variance`, `QuantumInformation.abs_covariance_le_stdDev_mul_stdDev`, `QuantumInformation.robertson_schrodinger_lhs_eq_covariance_sq_of_commute`: quantum Cauchy–Schwarz covariance bounds and commuting observable reduction.
- `QuantumInformation.covariance_eq_zero_of_variance_eq_zero_left`, `QuantumInformation.covariance_eq_zero_of_variance_eq_zero_right`: vanishing of covariance when either observable has zero variance.
- `QuantumInformation.variance_add_eq_add_two_mul_covariance`, `QuantumInformation.variance_sub_eq_sub_two_mul_covariance`, `QuantumInformation.variance_add_eq_add_of_covariance_eq_zero`, `QuantumInformation.variance_sub_eq_add_of_covariance_eq_zero`: variance identities for the sum and difference of two symmetric observables in a normalized state, including orthogonal variance additivity when $\mathrm{Cov}_\psi(A, B) = 0$.

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Robertson 1929](https://doi.org/10.1103/physrev.34.163), *The Uncertainty Principle*


### Segre-Avoiding Subspaces and Entangled Orthonormal Bases

`PaperLib.LinearAlgebra.QuantumInformation.SegreAvoiding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SegreAvoiding.lean) · 29 public theorems · 6 definitions · 532 lines

This module develops the theory of completely entangled (Segre-avoiding) linear subspaces in bipartite and multipartite tensor spaces under standard Lean axioms:

1. **Segre cones and Segre-avoiding subspaces**: Defines `QuantumInformation.bipartiteSegreCone`, `QuantumInformation.IsSegreAvoiding`, `QuantumInformation.bipartitionSegreCone`, and `QuantumInformation.IsMultipartiteSegreAvoiding`, together with `_def`, `_iff`, and set-intersection characterizations.
2. **Orthonormal bases of entangled vectors**: Proves `QuantumInformation.IsSegreAvoiding.isBipartiteEntangled_of_ne_zero`, `QuantumInformation.IsSegreAvoiding.exists_orthonormalBasis_isBipartiteEntangled`, `QuantumInformation.IsMultipartiteSegreAvoiding.isMultipartiteEntangled_of_ne_zero`, and `QuantumInformation.IsMultipartiteSegreAvoiding` `.exists_orthonormalBasis_isMultipartiteEntangled`: every nonzero vector in a Segre-avoiding subspace is entangled, and every finite-dimensional Segre-avoiding subspace admits an orthonormal basis consisting exclusively of unit-norm entangled vectors.
3. **Explicit `(d₁ - 1)(d₂ - 1)`-dimensional anti-diagonal zero-sum Segre-avoiding subspaces**: Constructs `QuantumInformation.antiDiagonalSliceMap` and `QuantumInformation.antiDiagonalZeroSumSubspace` in `H₁ ⊗[ℂ] H₂`, proves Segre avoidance via polynomial multiplication in `ℂ[X]` (`QuantumInformation.isSegreAvoiding_antiDiagonalZeroSumSubspace`), establishes the exact dimension formula `(d₁ - 1) * (d₂ - 1)` (`QuantumInformation.finrank_antiDiagonalZeroSumSubspace`), and exhibits concrete Segre-avoiding subspace witnesses on two-qubit and two-qutrit complex Euclidean spaces.

**Main declarations**

- `QuantumInformation.bipartiteSegreCone`, `QuantumInformation.IsSegreAvoiding`, `QuantumInformation.bipartitionSegreCone`, `QuantumInformation.IsMultipartiteSegreAvoiding`: bipartite and bipartition Segre cones and Segre-avoiding subspace predicates.
- `QuantumInformation.IsSegreAvoiding.exists_orthonormalBasis_isBipartiteEntangled`, `QuantumInformation.IsMultipartiteSegreAvoiding.exists_orthonormalBasis_isMultipartiteEntangled`: existence of entangled orthonormal bases in finite-dimensional Segre-avoiding subspaces.
- `QuantumInformation.antiDiagonalSliceMap`, `QuantumInformation.antiDiagonalZeroSumSubspace`, `QuantumInformation.isSegreAvoiding_antiDiagonalZeroSumSubspace`, `QuantumInformation.finrank_antiDiagonalZeroSumSubspace`, `QuantumInformation.exists_orthonormalBasis_antiDiagonalZeroSumSubspace`: explicit `(d₁ - 1)(d₂ - 1)`-dimensional Segre-avoiding subspace and its entangled orthonormal basis.

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Parthasarathy 2004](https://doi.org/10.1007/bf02829441), *On the maximal dimension of a completely entangled subspace for finite level quantum systems*; [Horodecki, Horodecki, Horodecki & Horodecki 2009](https://doi.org/10.1103/revmodphys.81.865), *Quantum entanglement*


### Shallow Quantum Circuits, Geometric Locality, and Lightcone Bounds

`PaperLib.LinearAlgebra.QuantumInformation.ShallowCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/ShallowCircuit.lean) · 52 public theorems · 23 definitions · 1,067 lines

This module formalizes shallow quantum circuits on an arbitrary finite qubit register `V : Type*`, operator support predicates on computational-basis matrices `Matrix (V → Bool) (V → Bool) ℂ`, geometric locality relative to an interaction graph `G : SimpleGraph V`, lightcone cardinality bounds, and the Heisenberg causal lightcone theorem:

1. Two-qubit gates (`TwoQubitGate`), their two-element support (`TwoQubitGate.support`), special unitarity (`TwoQubitGate.IsSU4`), and full-register unitary embedding (`TwoQubitGate.embed`), including unitarity and commutativity of disjointly supported gates.
2. Computational-basis matrix support (`IsQubitSupportedOn`), closure under monotonicity, identity, linear combinations, multiplication, conjugate transpose, and conjugation by two-qubit gates.
3. Parallel circuit layers (`CircuitLayer`), quantum circuits (`QuantumCircuit`), depth, gate-set membership (`QuantumCircuit.IsOverGateSet`), $\mathrm{SU}(4)$ circuits (`QuantumCircuit.IsSU4Circuit`), and ancilla-assisted implementation (`ImplementsWithAncilla`).
4. Geometric locality (`IsGeoLocal`), graph-distance lightcones (`lightcone`, `lightconeFinset`), the exponential ball bound `card_lightconeFinset_le`, the Heisenberg causal lightcone bound `QuantumCircuit.conj_isQubitSupportedOn_lightcone`, the extended ancilla graph `extendedGraph`, the $k$-dimensional lattice graph `latticeGraph`, and a concrete non-trivial $\mathrm{SU}(4)$ circuit witness on a $1$-dimensional lattice.

**Main declarations**

- `QuantumInformation.TwoQubitGate`, `QuantumInformation.TwoQubitGate.support`, `QuantumInformation.TwoQubitGate.IsSU4`, `QuantumInformation.TwoQubitGate.embed`, `QuantumInformation.TwoQubitGate.embed_mem_unitaryGroup`, `QuantumInformation.TwoQubitGate.embed_mul_comm_of_disjoint`, `QuantumInformation.TwoQubitGate.embed_conj_eq_self_of_disjoint`, `QuantumInformation.TwoQubitGate.embed_conj_isQubitSupportedOn`.
- `QuantumInformation.IsQubitSupportedOn`, `QuantumInformation.isQubitSupportedOn_iff`, `QuantumInformation.isQubitSupportedOn_mono`, `QuantumInformation.isQubitSupportedOn_one`, `QuantumInformation.isQubitSupportedOn_add`, `QuantumInformation.isQubitSupportedOn_smul`, `QuantumInformation.isQubitSupportedOn_mul`, `QuantumInformation.isQubitSupportedOn_conjTranspose`, `QuantumInformation.isQubitSupportedOn_embed`.
- `QuantumInformation.CircuitLayer`, `QuantumInformation.CircuitLayer.unitary`, `QuantumInformation.CircuitLayer.unitary_mem_unitaryGroup`, `QuantumInformation.QuantumCircuit`, `QuantumInformation.QuantumCircuit.depth`, `QuantumInformation.QuantumCircuit.unitary`, `QuantumInformation.QuantumCircuit.unitary_mem_unitaryGroup`, `QuantumInformation.QuantumCircuit.IsOverGateSet`, `QuantumInformation.QuantumCircuit.IsSU4Circuit`, `QuantumInformation.ImplementsWithAncilla`.
- `QuantumInformation.TwoQubitGate.IsGeoLocal`, `QuantumInformation.CircuitLayer.IsGeoLocal`, `QuantumInformation.QuantumCircuit.IsGeoLocal`, `QuantumInformation.lightcone`, `QuantumInformation.lightconeFinset`, `QuantumInformation.card_lightconeFinset_le`, `QuantumInformation.CircuitLayer.conj_isQubitSupportedOn_step`, `QuantumInformation.QuantumCircuit.conj_isQubitSupportedOn_lightcone`.
- `QuantumInformation.extendedGraph`, `QuantumInformation.extendedGraph_adj_iff`, `QuantumInformation.degree_extendedGraph_le`, `QuantumInformation.latticeGraph`, `QuantumInformation.latticeGraph_adj_iff`, `QuantumInformation.degree_latticeGraph_le`, `QuantumInformation.nonTrivialSU4LatticeCircuit`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Bravyi, Hastings & Verstraete 2006](https://doi.org/10.1103/physrevlett.97.050401), *Lieb-Robinson Bounds and the Generation of Correlations and Topological Quantum Order*


### Single-Qubit Stabilizer States, Classical Shadows, and SWAP–Pauli Identities

`PaperLib.LinearAlgebra.QuantumInformation.SingleQubitStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SingleQubitStabilizer.lean) · 88 public theorems · 14 definitions · 909 lines

This module develops the six single-qubit stabilizer pure states $|0\rangle, |1\rangle, |+\rangle, |-\rangle, |+i\rangle, |-i\rangle$, their density matrices and inverted classical-shadow snapshots, the multi-qubit product stabilizer states and exact classical-shadow inversion identity on arbitrary finite qubit sets `V`, and the single-qubit Pauli and bipartite SWAP operator identities. All proofs use standard Lean axioms.

**Main declarations**

- `QuantumInformation.SingleQubitStabilizer`, `QuantumInformation.SingleQubitStabilizer.vec`, `QuantumInformation.SingleQubitStabilizer.density`, `QuantumInformation.SingleQubitStabilizer.snapshot`, `QuantumInformation.sum_density_singleQubitStabilizer`, `QuantumInformation.avg_density_singleQubitStabilizer`, `QuantumInformation.singleQubit_shadow_inversion`: single-qubit stabilizer states, 1-design average, classical shadow snapshots, and exact shadow inversion.
- `QuantumInformation.SingleQubitStabilizer.prodVec`, `QuantumInformation.SingleQubitStabilizer.prodDensity`, `QuantumInformation.SingleQubitStabilizer.prodSnapshot`, `QuantumInformation.sum_prodDensity`, `QuantumInformation.multiQubit_shadow_inversion`: multi-qubit product stabilizer states, product snapshots, and multi-qubit shadow inversion.
- `QuantumInformation.PauliLabel`, `QuantumInformation.PauliLabel.mat`, `QuantumInformation.PauliLabel.siteMat`, `QuantumInformation.PauliLabel.siteMat_X_eq_pauliSiteX`, `QuantumInformation.PauliLabel.siteMat_Y_eq_pauliSiteY`, `QuantumInformation.PauliLabel.siteMat_Z_eq_pauliSiteZ`: Pauli labels and site-lifted Paulis.
- `QuantumInformation.swapQubits`, `QuantumInformation.swapBipartite`, `QuantumInformation.swapAll`, `QuantumInformation.swapAll_mul_kronecker_mul_swapAll`, `QuantumInformation.swapBipartite_eq_pauli_sum`: intra-register, bipartite, and global SWAP operators and the SWAP–Pauli identity.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Huang, Kueng & Preskill 2020](https://doi.org/10.1038/s41567-020-0932-7), *Predicting many properties of a quantum system from very few measurements*; [Gottesman 1997](https://doi.org/10.48550/arxiv.quant-ph/9705052), *Stabilizer Codes and Quantum Error Correction*


### Site Permutation Operators, Swap Gates, and Heisenberg Spin-Exchange Identities

`PaperLib.LinearAlgebra.QuantumInformation.SiteSwap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SiteSwap.lean) · 80 public theorems · 8 definitions · 877 lines

This module formalizes site permutation operators `sitePermOp`, qubit-pair swap operators `siteSwapOp`, and the Heisenberg spin-exchange Hamiltonian `heisenbergSpinOp` on the $n$-qubit Hilbert space `QubitSpace n = EuclideanSpace ℂ (Fin n → Bool)`:

1. The symmetric-group unitary representation `sitePermOp` and bundled group homomorphism `sitePermHom : Equiv.Perm (Fin n) →* (QubitSpace n →ₗ[ℂ] QubitSpace n)ˣ`, together with unitarity (`inner_sitePermOp`, `norm_sitePermOp`), computational basis action (`sitePermOp_ket`), faithfulness (`sitePermOp_injective`, `sitePermHom_injective`), disjoint commutation (`sitePermOp_comm_of_disjoint`), and sitewise Pauli intertwining relations.
2. The transposition swap operator `siteSwapOp a b = sitePermOp (Equiv.swap a b)`, involution and symmetry laws (`siteSwapOp_comp_self`, `isSymmetric_siteSwapOp`), disjoint commutation (`siteSwapOp_comm_of_disjoint`), braid and Yang–Baxter relations (`siteSwapOp_braid`, `siteSwapOp_braid_left`, `siteSwapOp_yangBaxter`), and nontriviality (`siteSwapOp_ne_id`).
3. The Heisenberg spin-exchange operator `heisenbergSpinOp a b = X_a X_b + Y_a Y_b + Z_a Z_b`, the Pauli permutation identity `siteSwapOp a b = (1 / 2 : ℂ) • (LinearMap.id + heisenbergSpinOp a b)` for $a \ne b$ (`siteSwapOp_eq_pauli`), the quadratic identity `heisenbergSpinOp a b * heisenbergSpinOp a b = 3 • id - 2 • heisenbergSpinOp a b` (`heisenbergSpinOp_mul_self`), sharpness witnesses at $a = b$, and two-qubit triplet ($+1$) and singlet ($-3$) eigenstates (`twoQubitTripletState`, `twoQubitSingletState`).

**Main declarations**

- `QuantumInformation.sitePermOp`, `QuantumInformation.sitePermOp_def`, `QuantumInformation.sitePermOp_apply`, `QuantumInformation.sitePermOp_one`, `QuantumInformation.sitePermOp_mul`, `QuantumInformation.sitePermOp_ket`, `QuantumInformation.sitePermOp_injective`, `QuantumInformation.sitePermHom`, `QuantumInformation.coe_sitePermHom_apply`, `QuantumInformation.sitePermHom_injective`, `QuantumInformation.inner_sitePermOp`, `QuantumInformation.norm_sitePermOp`, `QuantumInformation.sitePermLinearIsometryEquiv`, `QuantumInformation.sitePermOp_comm_of_disjoint`: symmetric-group representation on `QubitSpace n`.
- `QuantumInformation.siteSwapOp`, `QuantumInformation.siteSwapOp_def`, `QuantumInformation.siteSwapOp_apply`, `QuantumInformation.siteSwapOp_self`, `QuantumInformation.siteSwapOp_symm`, `QuantumInformation.siteSwapOp_comp_self`, `QuantumInformation.siteSwapOp_ket`, `QuantumInformation.siteSwapOp_comm_of_disjoint`, `QuantumInformation.siteSwapOp_braid`, `QuantumInformation.siteSwapOp_braid_left`, `QuantumInformation.siteSwapOp_yangBaxter`, `QuantumInformation.siteSwapOp_ne_id`: site-swap operators, symmetric-group relations, and nontriviality.
- `QuantumInformation.heisenbergSpinOp`, `QuantumInformation.heisenbergSpinOp_def`, `QuantumInformation.heisenbergSpinOp_apply`, `QuantumInformation.heisenbergSpinOp_symm`, `QuantumInformation.heisenbergSpinOp_self`, `QuantumInformation.siteSwapOp_eq_pauli`, `QuantumInformation.heisenbergSpinOp_eq_siteSwapOp`, `QuantumInformation.heisenbergSpinOp_mul_self`, `QuantumInformation.twoQubitTripletState`, `QuantumInformation.twoQubitSingletState`: Heisenberg spin-exchange operator, Pauli permutation identity, quadratic eigenvalue polynomial, and triplet/singlet spectral decomposition.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Horodecki, Horodecki, Horodecki & Horodecki 2009](https://doi.org/10.1103/revmodphys.81.865), *Quantum entanglement*; [Dicke 1954](https://doi.org/10.1103/physrev.93.99), *Coherence in Spontaneous Radiation Processes*


### Approximate, Exact, and Sparse-Oracle Matrix Block Encodings

`PaperLib.LinearAlgebra.QuantumInformation.SparseBlockEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SparseBlockEncoding.lean) · 23 public theorems · 3 definitions · 564 lines

This module extends `QuantumInformation.topLeftBlock` and `QuantumInformation.IsUnitaryBlockEncoding` from `PaperLib.LinearAlgebra.QuantumInformation.BlockEncoding` with approximate and exact $(\alpha, \varepsilon)$-block-encodings and canonical sparse-oracle unitary dilations on multi-qubit registers:

1. **Block-extraction linearity, post-selection action, and contraction**: `topLeftBlock_zero`, `topLeftBlock_add`, `topLeftBlock_sub`, `topLeftBlock_neg`, `topLeftBlock_mulVec_eq`, and the general Euclidean operator-norm bound `l2_opNorm_topLeftBlock_le`.
2. **General $(\alpha, \varepsilon)$-block-encodings and exact block-encodings**: `IsBlockEncoding` and `IsExactBlockEncoding` formalize approximate and exact unitary dilations $\lVert A - s \cdot \mathrm{topLeftBlock}_{a_0}(U) \rVert \le \varepsilon$, including entrywise characterizations, positive rescaling (`IsExactBlockEncoding.inv_smul`), spectral-norm bounds (`IsBlockEncoding.l2_opNorm_le`, `IsExactBlockEncoding.l2_opNorm_le`), post-selection norm-squared identity (`IsExactBlockEncoding.ancilla_postselect_norm_sq`), and equivalence with `IsUnitaryBlockEncoding` when `0 < scale`.
3. **Sparse-oracle block encodings**: `sparseBlockEncoding` constructs the canonical unitary block encoding $(I_2 \otimes D_s \otimes I_{2^n})(I_2 \otimes O_c) O_A (I_2 \otimes D_s \otimes I_{2^n})$ from a column-index oracle $O_c$ and entry-rotation oracle $O_A$, proving unitarity (`sparseBlockEncoding_mem_unitaryGroup`), the $(0^{m+1})$-ancilla amplitude sum formula (`sparseBlockEncoding_entry_sum`), exact $(2^m, 0)$-block-encoding under unique sparse column indexing (`isExactBlockEncoding_sparse`), concrete multi-qubit witnesses, and a sharpness counterexample showing entry double-counting when distinct sparsity indices collide.

**Main declarations**

- `QuantumInformation.topLeftBlock_mulVec_eq`, `QuantumInformation.l2_opNorm_topLeftBlock_le`.
- `QuantumInformation.IsBlockEncoding`, `QuantumInformation.IsExactBlockEncoding`, `QuantumInformation.IsExactBlockEncoding.entry_eq`, `QuantumInformation.isExactBlockEncoding_of_entry_eq`, `QuantumInformation.IsExactBlockEncoding.inv_smul`, `QuantumInformation.IsBlockEncoding.l2_opNorm_le`, `QuantumInformation.IsExactBlockEncoding.l2_opNorm_le`, `QuantumInformation.IsExactBlockEncoding.ancilla_postselect_norm_sq`, `QuantumInformation.isExactBlockEncoding_iff_isUnitaryBlockEncoding`.
- `QuantumInformation.sparseBlockEncoding`, `QuantumInformation.sparseBlockEncoding_mem_unitaryGroup`, `QuantumInformation.sparseBlockEncoding_entry_sum`, `QuantumInformation.isExactBlockEncoding_sparse`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gilyén, Su, Low & Wiebe 2019](https://doi.org/10.1145/3313276.3316366), *Quantum singular value transformation and beyond: exponential improvements for quantum matrix arithmetics*; [Low & Chuang 2017](https://doi.org/10.1103/physrevlett.118.010501), *Optimal Hamiltonian Simulation by Quantum Signal Processing*


### Quantum Spin-Chain Hilbert Spaces, Local Operator Embeddings, and Support Algebra

`PaperLib.LinearAlgebra.QuantumInformation.SpinChain.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SpinChain/Basic.lean) · 63 public theorems · 15 definitions · 1,415 lines

This module develops finite-dimensional quantum spin-chain Hilbert spaces `SpinChainSpace N d := EuclideanSpace ℂ (Fin N → Fin d)` of $N$ sites with $d$-state local degrees of freedom, bounded linear operator algebras `SpinChainOp N d`, canonical embeddings of subset-supported (`embedSubsetOp`) and single-site (`embedSiteOp`) operators, the support predicate `IsSupportedOn`, and the discrete Weyl–Heisenberg unitary family `weylUnitary`.

**Main definitions**

- `PaperLib.QuantumInformation.LocalSpace`, `PaperLib.QuantumInformation.LocalOp`, `PaperLib.QuantumInformation.SpinChainSpace`, `PaperLib.QuantumInformation.SpinChainOp`: single-site and $N$-site qudit Hilbert spaces and operator algebras.
- `PaperLib.QuantumInformation.chainKet`, `PaperLib.QuantumInformation.spliceCfg`, `PaperLib.QuantumInformation.embedSubsetOp`, `PaperLib.QuantumInformation.embedSiteOp`, `PaperLib.QuantumInformation.IsSupportedOn`: computational basis kets, subset and sitewise operator embeddings, and the support predicate.
- `PaperLib.QuantumInformation.weylUnitary`: unitary Weyl–Heisenberg shift-and-phase operators on any site subset `ω : Finset (Fin N)` for `[NeZero d]`.

**Main results**

- `PaperLib.QuantumInformation.ext_chainKet`, `PaperLib.QuantumInformation.matrixElem_mul`, `PaperLib.QuantumInformation.matrixElem_adjoint`: matrix-element calculus in the computational basis.
- `PaperLib.QuantumInformation.norm_embedSubsetOp`, `PaperLib.QuantumInformation.norm_embedSiteOp`, `PaperLib.QuantumInformation.IsSupportedOn.commute_of_disjoint`, `PaperLib.QuantumInformation.IsSupportedOn.lie_eq_zero_of_disjoint`: isometricity of local embeddings and disjoint-support commutation.
- `PaperLib.QuantumInformation.exists_noncommuting_site_ops_spinChain`: concrete non-commutativity witness on a 3-site qubit chain `SpinChainSpace 3 2`.

**Sources**: [Lieb & Robinson 1972](https://doi.org/10.1007/bf01645779), *The finite group velocity of quantum spin systems*; [Nachtergaele & Sims 2006](https://doi.org/10.1007/s00220-006-1556-1), *Lieb-Robinson Bounds and the Exponential Clustering Theorem*


### Time-Dependent Unitary Propagators, Time-Reversal Duality, and Duhamel Formula

`PaperLib.LinearAlgebra.QuantumInformation.SpinChain.Dynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SpinChain/Dynamics.lean) · 64 public theorems · 8 definitions · 935 lines

This module develops time-dependent quantum spin-chain dynamics via Dyson series propagators: the Liouvillian superoperator `liouvillian`, Schrödinger propagator `schrodingerProp`, backward propagator `backwardSchrodingerProp`, Heisenberg evolution `heisenbergEvol`, and two-time superoperator propagator `superProp`.

**Main definitions**

- `PaperLib.QuantumInformation.liouvillian`, `PaperLib.QuantumInformation.liouvillianRLM`: the commutator superoperator $\mathcal{L}_H(t)(B) = i[H(t), B]$ with norm bound and Jacobi identity.
- `PaperLib.QuantumInformation.schrodingerProp`, `PaperLib.QuantumInformation.backwardSchrodingerProp`, `PaperLib.QuantumInformation.heisenbergEvol`, `PaperLib.QuantumInformation.superProp`: unitary time-ordered propagators in the Schrödinger, Heisenberg, and superoperator pictures.

**Main results**

- `PaperLib.QuantumInformation.backwardSchrodingerProp_rev_eq_schrodingerProp_adjoint`, `PaperLib.QuantumInformation.heisenbergEvol_eq_superProp_rev`: time-reversal duality expressing $\alpha_H(T)(A) = \mathcal{U}_{H_{\mathrm{rev}}}(T, 0)(A)$ for $H_{\mathrm{rev}}(t) = H(T - t)$.
- `PaperLib.QuantumInformation.superProp_duhamel`: interaction-picture Duhamel formula for $\mathcal{U}_{H_0 + W}(t, s)$.
- `PaperLib.QuantumInformation.projSuperop_superProp_comm_of_decoupled`: commutation of $\mathcal{P}_\omega$ with decoupled dynamics across $\omega \sqcup \omega^c$.
- `PaperLib.QuantumInformation.superProp_mem_of_closed_invariant`: invariance of any closed real subspace under $\mathcal{U}_H(t, s)$ when $\mathcal{L}_H(r)$ preserves it.

**Literature-linked results**

- *theorem, close match* — Proves spatial support preservation of Dyson propagators and commutation with support projections for decoupled Hamiltonians. (2 declarations; Bravyi, Hastings & Verstraete 2006; Nachtergaele & Sims 2006)

**Sources**: [Nachtergaele & Sims 2006](https://doi.org/10.1007/s00220-006-1556-1), *Lieb-Robinson Bounds and the Exponential Clustering Theorem*; [Bravyi, Hastings & Verstraete 2006](https://doi.org/10.1103/physrevlett.97.050401), *Lieb-Robinson Bounds and the Generation of Correlations and Topological Quantum Order*


### One-Dimensional Nearest-Neighbor Lieb–Robinson Bounds

`PaperLib.LinearAlgebra.QuantumInformation.SpinChain.LiebRobinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SpinChain/LiebRobinson.lean) · 69 public theorems · 13 definitions · 1,242 lines

This module specializes time-dependent spin-chain dynamics to one-dimensional nearest-neighbor chains (`NearestNeighborChain`), establishes the exact field-removal unitary transformation (`fieldRemovalUnitary`), proves the local integral inequality (`lrRevWeight_succ_le_integral`), and derives the factorial and exponential Lieb–Robinson bounds (`liebRobinson_factorial`, `liebRobinson_exp`) as well as the linear-response commutator bound (`liebRobinson_linearResponse`).

**Main definitions**

- `PaperLib.QuantumInformation.geSites`, `PaperLib.QuantumInformation.leSites`, `PaperLib.QuantumInformation.ltSites`: interval site subsets $\{i \in \mathrm{Fin}\,N \mid k \le i\}$, $\{i \mid i \le k\}$, and $\{i \mid i < k\}$.
- `PaperLib.QuantumInformation.lrWeight`, `PaperLib.QuantumInformation.lrRevWeight`: operator-norm spread weights $f_x(k, t) = \lVert \mathcal{P}_{\ge k}(\alpha_H(t)(A_x)) \rVert$ and the horizon-$T$ reversed weight $f_{x,T}(k, s) = \lVert \mathcal{P}_{\ge k}(\mathcal{U}_{H_{\mathrm{rev}}}(s, 0)(A_x)) \rVert$.
- `PaperLib.QuantumInformation.NearestNeighborChain`: $N$-site $d$-state nearest-neighbor chain with continuous self-adjoint bond interactions $\lVert H_{j,j+1}(t) \rVert \le J$ and static on-site fields $-\sum_j h_j \iota_j(\hat{s}_j)$.
- `PaperLib.QuantumInformation.NearestNeighborChain.fieldRemovalUnitary`: product unitary $W(t) = \prod_j \exp(i h_j t \iota_j(\hat{s}_j))$ removing all static on-site fields.

**Main results**

- `PaperLib.QuantumInformation.NearestNeighborChain.lrRevWeight_succ_le_integral`, `PaperLib.QuantumInformation.NearestNeighborChain.lrWeight_succ_le_integral_of_const`: local integral step $f_{x,T}(j+1, s) \le 4J \int_0^s f_{x,T}(k, u)\,\mathrm{d}u$.
- `PaperLib.QuantumInformation.nested_integral_factorial_bound`, `PaperLib.QuantumInformation.pow_div_factorial_le_exp_mul_sub`: nested Gronwall-factorial induction and exponential light-cone estimate.
- `PaperLib.QuantumInformation.liebRobinson_factorial`, `PaperLib.QuantumInformation.liebRobinson_exp`, `PaperLib.QuantumInformation.liebRobinson_linearResponse`: conventional Lieb–Robinson bounds with velocity $v_{\mathrm{LR}} = 4eJ$.
- `PaperLib.QuantumInformation.exists_nonvacuous_nearestNeighborChain`: concrete 4-site qubit chain witness verifying non-triviality and non-commuting local evolution.

**Literature-linked results**

- *theorem, exact match* — Proves the factorial series and exponential Lieb-Robinson light-cone bounds for one-dimensional nearest-neighbor quantum spin chains. (3 declarations; Lieb & Robinson 1972; Nachtergaele & Sims 2006; Bravyi, Hastings & Verstraete 2006)

**Sources**: [Lieb & Robinson 1972](https://doi.org/10.1007/bf01645779), *The finite group velocity of quantum spin systems*; [Nachtergaele & Sims 2006](https://doi.org/10.1007/s00220-006-1556-1), *Lieb-Robinson Bounds and the Exponential Clustering Theorem*; [Bravyi, Hastings & Verstraete 2006](https://doi.org/10.1103/physrevlett.97.050401), *Lieb-Robinson Bounds and the Generation of Correlations and Topological Quantum Order*


### Partial-Trace Twirling Channels and Support Projection Superoperators

`PaperLib.LinearAlgebra.QuantumInformation.SpinChain.Superoperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SpinChain/Superoperator.lean) · 39 public theorems · 6 definitions · 1,083 lines

This module defines the partial-trace channel `partialTraceChannel` ($\Phi_\omega$) and complementary support projection superoperator `projSuperop` ($\mathcal{P}_\omega = \mathrm{id} - \Phi_\omega$) for any site subset $\omega \subseteq \mathrm{Fin}\,N$ on an $N$-site $d$-state spin chain.

**Main definitions**

- `PaperLib.QuantumInformation.partialTraceChannel`, `PaperLib.QuantumInformation.partialTraceCLM`: partial-trace channel $\Phi_\omega$ tracing out sites in $\omega$.
- `PaperLib.QuantumInformation.projSuperop`, `PaperLib.QuantumInformation.projCLM`: complementary support projection superoperator $\mathcal{P}_\omega(A) = A - \Phi_\omega(A)$ isolating terms acting non-trivially inside $\omega$.

**Main results**

- `PaperLib.QuantumInformation.partialTraceChannel_eq_weylTwirl`: representation of $\Phi_\omega(A)$ as the uniform average over the discrete Weyl–Heisenberg unitary group on $\omega$.
- `PaperLib.QuantumInformation.norm_partialTraceChannel_le`, `PaperLib.QuantumInformation.norm_projSuperop_le`: operator-norm bounds $\lVert \Phi_\omega(A) \rVert \le \lVert A \rVert$ and $\lVert \mathcal{P}_\omega(A) \rVert \le 2\lVert A \rVert$.
- `PaperLib.QuantumInformation.isSupportedOn_partialTraceChannel`, `PaperLib.QuantumInformation.projSuperop_eq_zero_of_disjoint`, `PaperLib.QuantumInformation.lie_projSuperop_of_subset`, `PaperLib.QuantumInformation.projSuperop_projSuperop_of_subset`: algebraic and support properties of $\Phi_\omega$ and $\mathcal{P}_\omega$.
- `PaperLib.QuantumInformation.projSuperop_unitary_conj`, `PaperLib.QuantumInformation.norm_projSuperop_unitary_conj`, `PaperLib.QuantumInformation.projSuperop_prod_unitary_conj`, `PaperLib.QuantumInformation.norm_projSuperop_prod_unitary_conj`: invariance of $\mathcal{P}_\omega$ and $\lVert \mathcal{P}_\omega(\cdot) \rVert$ under local unitary transformations supported on $\omega$ or $\omega^c$.

**Literature-linked results**

- *theorem, close match* — Proves idempotence and unitary-conjugation operator-norm bounds for partial-trace support projection superoperators. (2 declarations; Bravyi, Hastings & Verstraete 2006)

**Sources**: [Bravyi, Hastings & Verstraete 2006](https://doi.org/10.1103/physrevlett.97.050401), *Lieb-Robinson Bounds and the Generation of Correlations and Topological Quantum Order*; [Nachtergaele & Sims 2006](https://doi.org/10.1007/s00220-006-1556-1), *Lieb-Robinson Bounds and the Exponential Clustering Theorem*


### Stabilizer Purity, Second Stabilizer Rényi Entropy, and Faithfulness

`PaperLib.LinearAlgebra.QuantumInformation.StabilizerRenyi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/StabilizerRenyi.lean) · 41 public theorems · 5 definitions · 1,104 lines

Flags: 1 formalization caveat

This module develops the theory of multi-qubit unsigned Pauli expectation coefficients, their Walsh–Parseval second-moment identity, the stabilizer purity $\Xi_2(\psi)$ and second stabilizer Rényi entropy $M_2(\psi)$ on `QubitSpace n` (Leone, Oliviero & Hamma, *Phys. Rev. Lett.* 128 (2022), 050402), sharp universal upper and lower bounds on normalized pure states, the faithfulness theorem characterizing `IsStabilizerState ψ` as `stabilizerPurity ψ = 1` (equivalently `stabilizerRenyiTwo ψ = 0`), non-Clifford gate witness criteria, and explicit evaluations on computational basis kets, uniform plus product states, and the single-qubit $\pi/8$ magic state `tState`.

**Main declarations**

- `QuantumInformation.pauliStringExpectation`, `QuantumInformation.pauliStringExpectation_false_false`, `QuantumInformation.im_pauliStringExpectation`, `QuantumInformation.norm_pauliStringExpectation_le`, `QuantumInformation.sum_norm_sq_pauliStringExpectation`: unsigned $n$-qubit Pauli expectations, reality, Cauchy–Schwarz bound, and Parseval identity $\sum_{x, z} |c_\psi(x, z)|^2 = 2^n \|\psi\|^4$.
- `QuantumInformation.stabilizerPurity`, `QuantumInformation.stabilizerRenyiTwo`, `QuantumInformation.stabilizerPurity_smul_of_norm_eq_one`, `QuantumInformation.stabilizerRenyiTwo_smul_of_norm_eq_one`, `QuantumInformation.stabilizerPurity_unitaryAct_of_mem_cliffordGroup`, `QuantumInformation.stabilizerRenyiTwo_unitaryAct_of_mem_cliffordGroup`: stabilizer purity $\Xi_2(\psi)$, second stabilizer Rényi entropy $M_2(\psi)$, and global phase and Clifford invariance.
- `QuantumInformation.stabilizerPurity_le_one`, `QuantumInformation.two_div_two_pow_add_one_le_stabilizerPurity`, `QuantumInformation.stabilizerPurity_pos`, `QuantumInformation.stabilizerRenyiTwo_nonneg`, `QuantumInformation.stabilizerRenyiTwo_le_logb`, `QuantumInformation.stabilizerRenyiTwo_le_nat_sub_one_add_logb`: sharp universal bounds on $\Xi_2(\psi)$ and $M_2(\psi)$ for normalized pure states.
- `QuantumInformation.stabilizerPurity_eq_one_iff_isStabilizerState`, `QuantumInformation.stabilizerRenyiTwo_eq_zero_iff_isStabilizerState`, `QuantumInformation.stabilizerRenyiTwo_pos_iff_not_isStabilizerState`, `QuantumInformation.not_mem_cliffordGroup_of_stabilizerRenyiTwo_pos`: faithfulness theorem and non-Clifford witness criterion.
- `QuantumInformation.stabilizerRenyiTwo_ket`, `QuantumInformation.stabilizerRenyiTwo_plusProductState`, `QuantumInformation.tState`, `QuantumInformation.isNormalizedState_tState`, `QuantumInformation.stabilizerPurity_tState`, `QuantumInformation.stabilizerRenyiTwo_tState`, `QuantumInformation.not_isStabilizerState_tState`: explicit evaluations on $|x\rangle$, $|+\rangle^{\otimes n}$, and $|T\rangle$.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Leone, Oliviero & Hamma 2022](https://doi.org/10.1103/physrevlett.128.050402), *Stabilizer Rényi Entropy*; [Gottesman 1997](https://doi.org/10.48550/arxiv.quant-ph/9705052), *Stabilizer Codes and Quantum Error Correction*


### Multi-Qubit Stabilizer States, Clifford Unitaries, and the $W_n$ Non-Stabilizer Theorem

`PaperLib.LinearAlgebra.QuantumInformation.StabilizerState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/StabilizerState.lean) · 46 public theorems · 10 definitions · 840 lines

Flags: 1 formalization caveat

This module develops multi-qubit Pauli stabilizer subgroups, stabilizer states, the $n$-qubit Clifford group, Clifford preparability, and the $n$-qubit $W_n$ state on `QubitSpace n` under standard Lean axioms (Gottesman 1997; Nielsen & Chuang, §10.5; Bravyi & Gosset, *Phys. Rev. Lett.* 116, 250501 (2016)). We prove Clifford invariance of stabilizer states, show that $W_2$ is Clifford-preparable and a stabilizer state, and prove that for $n \ge 3$ the Pauli stabilizer of $W_n$ has order $2$ ($\{+I, -Z^{\otimes n}\}$), so $W_n$ is neither a stabilizer state nor Clifford-preparable.

**Main declarations**

- `QuantumInformation.oneHotBitstring`, `QuantumInformation.oneHotKet`, `QuantumInformation.wState`, `QuantumInformation.card_filter_oneHotBitstring`, `QuantumInformation.wState_apply_oneHotBitstring`, `QuantumInformation.wState_apply_of_ne_oneHotBitstring`, `QuantumInformation.wState_apply_eq_ite`, `QuantumInformation.isNormalizedState_wState`, `QuantumInformation.bornProb_wState_oneHotBitstring`, `QuantumInformation.bornProb_wState_of_ne_oneHotBitstring`, `QuantumInformation.bornProb_wState_eq_ite`: one-hot bitstrings, kets, and $W_n$.
- `QuantumInformation.toEuclideanLin_pauliNMat_apply`, `QuantumInformation.pauliStabilizer`, `QuantumInformation.IsStabilizerState`, `QuantumInformation.two_pow_le_natCard_pauliStabilizer_of_isStabilizerState`, `QuantumInformation.IsCliffordUnitary`, `QuantumInformation.isCliffordUnitary_iff_forall_exists_circle_smul`, `QuantumInformation.isCliffordUnitary_of_pauliSite`, `QuantumInformation.cliffordQubitGroup`, `QuantumInformation.pauliQubitGroup_le_cliffordQubitGroup`, `QuantumInformation.IsCliffordPreparable`: Pauli stabilizers, stabilizer states, and $\mathrm{Cl}_n$.
- `QuantumInformation.isStabilizerState_ket_false`, `QuantumInformation.isCliffordPreparable_ket_false`, `QuantumInformation.IsStabilizerState.clifford_smul`, `QuantumInformation.IsCliffordPreparable.isStabilizerState`, `QuantumInformation.pauliXX_mem_pauliStabilizer_wState_two`, `QuantumInformation.pauliYY_mem_pauliStabilizer_wState_two`, `QuantumInformation.isCliffordPreparable_wState_two`, `QuantumInformation.isStabilizerState_wState_two`, `QuantumInformation.mem_pauliStabilizer_wState_iff`, `QuantumInformation.natCard_pauliStabilizer_wState`, `QuantumInformation.not_isStabilizerState_wState`, `QuantumInformation.not_isCliffordPreparable_wState`: Clifford invariance, $W_2$ preparability, and the $n \ge 3$ non-stabilizer theorem for $W_n$.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Gottesman 1997](https://doi.org/10.48550/arxiv.quant-ph/9705052), *Stabilizer Codes and Quantum Error Correction*; [Bravyi & Gosset 2016](https://doi.org/10.1103/physrevlett.116.250501), *Improved Classical Simulation of Quantum Circuits Dominated by Clifford Gates*


### Suboptimality Ratio of Subspace-Restricted Projective Measurements

`PaperLib.LinearAlgebra.QuantumInformation.SubspaceSuboptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/SubspaceSuboptimality.lean) · 112 public theorems · 19 definitions · 1,495 lines

Flags: 1 formalization caveat

Finite-dimensional Hilbert-space infrastructure for rank-one projective measurements, nonselective projective measurement channels, the Hilbert–Schmidt (Frobenius) selective Procrustes identity, subspace-supported operators and restriction/lifting, aligned orthogonal-complement extensions, ambient and subspace-restricted projective measurement optima, the subspace suboptimality ratio $R(n, r)$, and Conjecture 5 of Senen-Cerda (2024).

**Main declarations**

- `QuantumInformation.conjOp`, `QuantumInformation.conjUnitary`, `QuantumInformation.toFinsupp`, `QuantumInformation.IsRankOnePMFamily`, `QuantumInformation.ofOrthonormalBasis`, `QuantumInformation.exists_unit_eq_rankOne_of_isStarProjection_finrank_one`, `QuantumInformation.isProjectiveMeasurement_toFinsupp`, `QuantumInformation.rankOne_sandwich_eq_trace_mul`, `QuantumInformation.trace_mul_rankOne_mul_rankOne`
- `QuantumInformation.pmChannel`, `QuantumInformation.isPositive_pmChannel`, `QuantumInformation.trace_pmChannel`, `QuantumInformation.isDensityOperator_pmChannel`, `QuantumInformation.trace_mul_pmChannel_comm`, `QuantumInformation.re_trace_mul_pmChannel_nonneg`, `QuantumInformation.re_trace_mul_pmChannel_le_one`, `QuantumInformation.re_trace_mul_pmChannel_eq_sum_mul`, `QuantumInformation.frobeniusNormSq`, `QuantumInformation.frobeniusNormSq_nonneg`, `QuantumInformation.frobeniusNormSq_sub_rankOne_proj`, `QuantumInformation.sum_born_mul_frobeniusNormSq_sub`
- `QuantumInformation.IsSupportedOnSubspace`, `QuantumInformation.restrictSubmodule`, `QuantumInformation.liftSubmodule`, `QuantumInformation.liftSubmodule_restrictSubmodule`, `QuantumInformation.isPositive_restrictSubmodule`, `QuantumInformation.trace_restrictSubmodule`, `QuantumInformation.isDensityOperator_restrictSubmodule`, `QuantumInformation.trace_mul_liftSubmodule`, `QuantumInformation.subspaceExtendPM`, `QuantumInformation.re_trace_mul_pmChannel_subspaceExtendPM`
- `QuantumInformation.ambientPMOpt`, `QuantumInformation.subspacePMOpt`, `QuantumInformation.subspacePMOpt_le_ambientPMOpt`, `QuantumInformation.ambientPMOpt_map_linearIsometryEquiv`, `QuantumInformation.subspacePMOpt_map_linearIsometryEquiv`, `QuantumInformation.subspacePMOpt_top_eq_ambientPMOpt`, `QuantumInformation.subspacePMOpt_eq_ambientPMOpt_of_finrank_eq_one`, `QuantumInformation.inv_finrank_le_subspacePMOpt`
- `QuantumInformation.subspaceSuboptimalityRatio`, `QuantumInformation.ambientPMOpt_le_subspaceSuboptimalityRatio_mul`, `QuantumInformation.re_trace_mul_pmChannel_le_subspaceSuboptimalityRatio_mul`, `QuantumInformation.SubspacePMSuboptimalityConjecture`, `QuantumInformation.exists_subspaceSuboptimality_fin_two_witness`

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Senen-Cerda 2024](https://doi.org/10.48550/arxiv.2412.12413), *The suboptimality ratio of projective measurements restricted to low-rank subspaces*


### Skew-Hermitian Lie Algebra, Lie–Trotter Formulas, and Tangent Lie Subalgebras

`PaperLib.LinearAlgebra.QuantumInformation.TangentLieAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/TangentLieAlgebra.lean) · 16 public theorems · 3 definitions · 883 lines

This module develops the Lie-algebraic and Banach-algebra exponential foundations for unitary quantum control under standard Lean axioms:

1. The real Lie subalgebra $\mathfrak{u}(d)$ (`skewHermitianLieSubalgebra d`) of skew-Hermitian $d \times d$ complex matrices under the commutator Lie bracket $[X, Y] = XY - YX$, together with the embedding $A \mapsto -i A$ from Hermitian Hamiltonians into $\mathfrak{u}(d)$ and the exponential map $\exp : \mathfrak{u}(d) \to U(d)$.
2. Compatibility of `Matrix.toEuclideanCLM` with the matrix exponential (`toEuclideanCLM_exp`).
3. The Lie–Trotter product formula $\lim_{k \to \infty} (\exp(\frac{t}{k} X) \exp(\frac{t}{k} Y))^k = \exp(t(X + Y))$ and the commutator product formula $\lim_{k \to \infty} (\exp(\sqrt{t/k}\,X)\exp(\sqrt{t/k}\,Y)\exp(-\sqrt{t/k}\,X) \exp(-\sqrt{t/k}\,Y))^k = \exp(t[X, Y])$ on $\mathrm{Mat}_{d \times d}(\mathbb{C})$.
4. The tangent Lie set `tangentLieSet H` of a subset $H \subseteq \mathrm{Mat}_{d \times d}(\mathbb{C})$ and the real Lie subalgebra structure `tangentLieSubalgebra G` on the tangent set of $\overline{G}$ for any submonoid $G$.

**Main declarations**

- `QuantumInformation.skewHermitianLieSubalgebra`, `QuantumInformation.mem_skewHermitianLieSubalgebra_iff`, `QuantumInformation.neg_I_smul_mem_skewHermitianLieSubalgebra`, `QuantumInformation.isHermitian_I_smul_of_mem_skewHermitian`, `QuantumInformation.exp_mem_unitaryGroup_of_mem_skewHermitian`, `QuantumInformation.unitaryEvolution_eq_exp_smul_neg_I`: real Lie subalgebra $\mathfrak{u}(d)$ of skew-Hermitian matrices and its connection to `unitaryEvolution`.
- `QuantumInformation.toEuclideanCLM_exp`: commutation of `Matrix.toEuclideanCLM` with `NormedSpace.exp`.
- `QuantumInformation.tangentLieSet`, `QuantumInformation.mem_tangentLieSet_iff`, `QuantumInformation.tendsto_trotter_exp`, `QuantumInformation.tendsto_commutator_exp`, `QuantumInformation.tangentLieSubalgebra`, `QuantumInformation.mem_tangentLieSubalgebra_iff`, `QuantumInformation.exp_mem_closure_of_mem_tangentLieSubalgebra`, `QuantumInformation.neg_I_smul_mem_tangentLieSubalgebra`: tangent Lie subalgebra of a closed submonoid via Lie–Trotter and commutator product formulas.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Jurdjevic & Sussmann 1972](https://doi.org/10.1016/0022-0396(72)90035-6), *Control systems on Lie groups*


### Bipartite and Multipartite Tensor Separability and Entanglement

`PaperLib.LinearAlgebra.QuantumInformation.TensorEntanglement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/TensorEntanglement.lean) · 60 public theorems · 5 definitions · 692 lines

This module develops bipartite, full, and subset-bipartition separability and entanglement on binary tensor products `H₁ ⊗[𝕜] H₂` and finite indexed tensor products `⨂[𝕜] i : ι, H i` under standard Lean axioms:

1. **Algebraic bipartite and full separability**: Defines `QuantumInformation.IsBipartiteSeparable`, `QuantumInformation.IsBipartiteEntangled`, and `QuantumInformation.IsSeparable` (via `PiTensorProduct.segreCone`) over general commutative semirings, together with `_def` and `_iff` characterizations, closure under zero, pure tensors, scalar multiplication, and factorwise linear maps, and invariance under local linear equivalences, tensor-factor swaps, and index reindexings.
2. **Hilbert-space entanglement, bipartition hierarchy, and Bell criterion**: Over `𝕜 = ℝ` or `𝕜 = ℂ`, establishes invariance under local linear isometric equivalences, defines `QuantumInformation.IsBipartitionSeparable` and `QuantumInformation.IsMultipartiteEntangled`, proves the bipartition hierarchy `QuantumInformation.IsBipartitionSeparable.of_isSeparable` and `QuantumInformation.IsMultipartiteEntangled.not_isSeparable`, proves the binary equivalence `QuantumInformation.isMultipartiteEntangled_finTwo_iff`, derives the orthonormal rank-two Bell criterion `QuantumInformation.isBipartiteEntangled_tmul_add_tmul`, and exhibits concrete separable and entangled witnesses on two-qubit complex Euclidean spaces.

**Main declarations**

- `QuantumInformation.IsBipartiteSeparable`, `QuantumInformation.IsBipartiteEntangled`, `QuantumInformation.IsSeparable`, `QuantumInformation.IsBipartitionSeparable`, `QuantumInformation.IsMultipartiteEntangled`: bipartite, full, and subset-bipartition separability and entanglement predicates.
- `QuantumInformation.IsBipartitionSeparable.of_isSeparable`, `QuantumInformation.IsMultipartiteEntangled.not_isSeparable`, `QuantumInformation.isMultipartiteEntangled_finTwo_iff`: bipartition hierarchy and `Fin 2` bipartite/multipartite entanglement equivalence.
- `QuantumInformation.isBipartiteEntangled_tmul_add_tmul`, `QuantumInformation.exists_isBipartiteEntangled_euclideanSpace_fin_two`, `QuantumInformation.exists_isMultipartiteEntangled_pi_euclideanSpace_fin_two`: orthonormal rank-two Bell criterion and two-qubit witnesses.

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horodecki, Horodecki, Horodecki & Horodecki 2009](https://doi.org/10.1103/revmodphys.81.865), *Quantum entanglement*; [Parthasarathy 2004](https://doi.org/10.1007/bf02829441), *On the maximal dimension of a completely entangled subspace for finite level quantum systems*


### Thue–Morse Parity Functions and Reversible CNOT vs. Toffoli Compilation

`PaperLib.LinearAlgebra.QuantumInformation.ThueMorseCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/ThueMorseCircuit.lean) · 14 public theorems · 6 definitions · 368 lines

This module relates little-endian binary decoding `bitNat` to the binary Thue–Morse parity sequence (`thueMorse (bitNat v) = Fin.foldl k xor false`), constructs an ancilla-free, Toffoli-free `k`-bit reversible CNOT circuit (`thueMorseCNOTCircuit k`) computing Thue–Morse parity directly on `k + 1` qubits, builds explicit 2-bit and 3-bit De Morgan Boolean parity circuits (`thueMorse2ParityCircuit`, `thueMorse3ParityCircuit`), and proves a strict Toffoli gate-count separation between direct CNOT synthesis and generic Bennett compilation of De Morgan parity circuits under standard Lean axioms.

**Main declarations**

- `bitNat`, `bitNat_lt_two_pow`, `thueMorse_bitNat_eq_foldl_xor`.
- `thueMorseCNOTCircuit`, `elemCircuitIsClassical_thueMorseCNOTCircuit`, `elemCountCX_thueMorseCNOTCircuit`, `elemCountToffoli_thueMorseCNOTCircuit`, `thueMorseCNOTCircuit_ket`.
- `thueMorse2ParityCircuit`, `size_thueMorse2ParityCircuit`, `eval_thueMorse2ParityCircuit`, `thueMorse3ParityCircuit`, `size_thueMorse3ParityCircuit`, `eval_thueMorse3ParityCircuit`, and `thueMorseParity_reversible_separation`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural properties for Thue-Morse binary parity, Toffoli-free sequential CNOT parity circuits, and reversible Toffoli-count separation. (14 declarations; Allouche & Shallit 2003; Bennett 1973; Barenco, Bennett, Cleve et al. 1995; Nielsen & Chuang 2010)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Bennett 1973](https://doi.org/10.1147/rd.176.0525), *Logical Reversibility of Computation*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Barenco, Bennett, Cleve et al. 1995](https://doi.org/10.1103/physreva.52.3457), *Elementary gates for quantum computation*


### Quantum Trace Distance and Density Operator Spectral Decomposition

`PaperLib.LinearAlgebra.QuantumInformation.TraceDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/TraceDistance.lean) · 12 public theorems · 1 definitions · 800 lines

This module formalizes the trace distance $D(\rho, \sigma) = \frac{1}{2}\|\rho - \sigma\|_1$ on finite-dimensional complex inner product spaces $H$, establishes its metric, unitary invariance, and joint convexity properties, derives the exact pure-state formula $D(|\psi\rangle\langle\psi|, |\varphi\rangle\langle\varphi|) = \sqrt{1 - |\langle \psi, \varphi \rangle_{\mathbb{C}}|^2}$, proves the spectral rank-one convex decomposition of density operators, and deduces the universal diameter bound $D(\rho, \sigma) \le 1$ together with sharpness for orthogonal pure states.

**Main declarations**

- `QuantumInformation.traceDistance`, `QuantumInformation.traceDistance_def`: the trace distance $D(\rho, \sigma) = \frac{1}{2}\|\rho - \sigma\|_1$ defined via the nuclear seminorm `TauCeti.UnitarilyInvariantSeminorm.nuclear`.
- `QuantumInformation.traceDistance_nonneg`, `QuantumInformation.traceDistance_self`, `QuantumInformation.traceDistance_symm`, `QuantumInformation.traceDistance_triangle`, `QuantumInformation.traceDistance_eq_zero_iff`: metric axioms for `traceDistance`.
- `QuantumInformation.traceDistance_linearIsometryEquiv_conj`: invariance of `traceDistance` under unitary conjugation $U \circ (\cdot) \circ U^*$.
- `QuantumInformation.traceDistance_sum_le`: subadditivity / joint convexity of `traceDistance` under nonnegative real linear combinations.
- `QuantumInformation.traceDistance_rankOne_eq_sqrt`, `QuantumInformation.traceDistance_rankOne_of_inner_eq_zero`: closed-form pure-state trace distance $\sqrt{1 - |\langle \psi, \varphi \rangle_{\mathbb{C}}|^2}$ and unit distance for orthogonal unit vectors.
- `QuantumInformation.IsDensityOperator.exists_spectral_rankOne_sum`: spectral decomposition of a density operator $\rho$ as a convex combination of orthonormal rank-one projections.
- `QuantumInformation.IsDensityOperator.traceDistance_le_one`: universal bound $D(\rho, \sigma) \le 1$ for density operators.

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Horodecki, Horodecki, Horodecki & Horodecki 2009](https://doi.org/10.1103/revmodphys.81.865), *Quantum entanglement*


### Surjectivity of $\exp$, Lie Controllability, and Alternating-Unitary Reachability

`PaperLib.LinearAlgebra.QuantumInformation.UnitaryControllability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/UnitaryControllability.lean) · 13 public theorems · 7 definitions · 1,366 lines

This module establishes the Lie-algebraic controllability and pure-state reachability theory for alternating unitary evolutions generated by two Hermitian Hamiltonians $A, B \in \mathrm{Mat}_{d \times d}(\mathbb{C})$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Surjectivity of $\exp : \mathfrak{u}(d) \to U(d)$ via continuous functional calculus on unitary operators, and path-connectedness of $U(d)$.
2. The exact Lie controllability equivalence characterizing when $\mathrm{LieSpan}_{\mathbb{R}}\{-iA, -iB\} = \mathfrak{u}(d)$ in terms of density in $U(d)$ of the submonoid (equivalently subgroup) generated by $\{U_A(\gamma), U_B(\beta)\}$, together with generator-sign invariance.
3. Depth-$p$ alternating-unitary circuits, transitivity of $U(d)$ on unit vectors, universal pure-state reachability, orthogonal-projector fidelity reachability, and a 2D non-vacuity control benchmark.

**Main definitions**

- `QuantumInformation.alternatingUnitary`: depth-$p$ alternating-unitary circuit $U_B(\beta_{p-1}) U_A(\gamma_{p-1}) \cdots U_B(\beta_0) U_A(\gamma_0)$.

**Main results**

- `QuantumInformation.exists_skewHermitian_exp_eq_of_mem_unitaryGroup`: surjectivity of $\exp : \mathfrak{u}(d) \to U(d)$.
- `QuantumInformation.isPathConnected_unitary`: path-connectedness of $U(d)$.
- `QuantumInformation.lieSpan_I_smul_eq_neg_I_smul`: sign invariance of the generated real Lie subalgebra.
- `QuantumInformation.lieSubalgebra_eq_skewHermitian_iff_closure_eq_unitaryGroup`, `QuantumInformation.lieSubalgebra_eq_skewHermitian_iff_dense_subgroup`: Jurdjevic–Sussmann exact Lie controllability equivalence for two-Hamiltonian unitary control.
- `QuantumInformation.alternatingUnitary_zero`, `QuantumInformation.alternatingUnitary_succ`, `QuantumInformation.alternatingUnitary_mem_unitaryGroup`: base, step, and unitarity lemmas for `QuantumInformation.alternatingUnitary`.
- `QuantumInformation.exists_unitaryGroup_toEuclideanLin_eq`: transitivity of $U(d)$ on the unit sphere of `EuclideanSpace ℂ (Fin d)`.
- `QuantumInformation.exists_alternatingUnitary_norm_sub_le`, `QuantumInformation.exists_alternatingUnitary_projector_ge`, `QuantumInformation.exists_alternatingUnitary_projector_ge_of_mulVec`: universal pure-state and orthogonal-projector fidelity reachability.
- `QuantumInformation.span_twoByTwoControls_eq_skewHermitian`: 2D control non-vacuity benchmark.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Jurdjevic & Sussmann 1972](https://doi.org/10.1016/0022-0396(72)90035-6), *Control systems on Lie groups*


### Unitary Time-Evolution, Spectral Operator Norm, and Unistochastic Transition Matrices

`PaperLib.LinearAlgebra.QuantumInformation.UnitaryEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/UnitaryEvolution.lean) · 44 public theorems · 4 definitions · 599 lines

This module develops foundational analytic and algebraic infrastructure for finite-dimensional unitary quantum control under standard Lean axioms:

1. One-parameter unitary time-evolution matrices $U_A(t) = \exp(-i t A)$ generated by Hermitian Hamiltonians $A \in \mathrm{Mat}_{d \times d}(\mathbb{C})$, including the one-parameter group law, adjoint-inverse identities, membership in the unitary group $U(d)$, and $\ell^2$ norm and inner-product preservation on $\mathbb{C}^d$.
2. The induced spectral ($\ell^2 \to \ell^2$) operator norm $\|M\|_2$ (`opNorm2`) on complex matrices, submultiplicativity, unitary norm bounds, entrywise bounds, generator differentiation of $t \mapsto U_A(t)$, and the operator-norm Lipschitz bound $\|U_A(t) - U_A(s)\|_2 \le \|A\|_2 |t - s|$.
3. Unistochastic transition matrices $P(U)_{ij} = |U_{ij}|^2$, Birkhoff double stochasticity for unitary $U$, $\ell_\infty$ contractivity of doubly stochastic matrices, single-layer transition Lipschitz stability $|(P(U)v)_i - (P(V)v)_i| \le 2 \|U - V\|_2$, and a 2D Pauli-$X$ non-vacuity benchmark (`unistochasticMatrix_pauliX_lipschitz`).

**Main declarations**

- `QuantumInformation.unitaryEvolution`, `QuantumInformation.unitaryEvolution_def`, `QuantumInformation.unitaryEvolution_zero`, `QuantumInformation.unitaryEvolution_add`, `QuantumInformation.unitaryEvolution_conjTranspose`, `QuantumInformation.unitaryEvolution_mul_conjTranspose`, `QuantumInformation.unitaryEvolution_conjTranspose_mul`, `QuantumInformation.unitaryEvolution_mem_unitaryGroup`, `QuantumInformation.norm_toEuclideanLin_unitaryEvolution`: unitary time-evolution matrix exponential $e^{-itA}$ and its group and isometric properties.
- `QuantumInformation.opNorm2`, `QuantumInformation.opNorm2_def`, `QuantumInformation.opNorm2_nonneg`, `QuantumInformation.opNorm2_mul_le`, `QuantumInformation.norm_toEuclideanLin_le`, `QuantumInformation.opNorm2_unitary_le_one`, `QuantumInformation.opNorm2_unitaryEvolution_sub_le`: spectral operator norm on `Matrix (Fin d) (Fin d) ℂ` and Lipschitz stability of unitary flows.
- `QuantumInformation.unistochasticMatrix`, `QuantumInformation.unistochasticMatrix_apply`, `QuantumInformation.unistochasticMatrix_mem_doublyStochastic`, `QuantumInformation.abs_unistochasticMatrix_mulVec_sub_le_of_abs_le`, `QuantumInformation.abs_unistochasticMatrix_mulVec_sub_le`, `QuantumInformation.abs_mulVec_sub_le_of_doublyStochastic`, `QuantumInformation.unistochasticMatrix_pauliX_lipschitz`: unistochastic transition matrices, double stochasticity, $\ell_\infty$ contractivity, and transition Lipschitz bounds.

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Horn 1954](https://doi.org/10.2307/2372705), *Doubly Stochastic Matrices and the Diagonal of a Rotation Matrix*; [Jurdjevic & Sussmann 1972](https://doi.org/10.1016/0022-0396(72)90035-6), *Control systems on Lie groups*


### Quantum Weak Values and Two-Level Bloch Sphere Geometry

`PaperLib.LinearAlgebra.QuantumInformation.WeakValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/WeakValue.lean) · 53 public theorems · 4 definitions · 695 lines

This module develops two-state quantum weak values on general complex inner product spaces and the Bloch-sphere geometry of single-qubit Pauli and projector weak values, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. For $A : H \to_{\mathbb{C}} H$ and $\psi_{\mathrm{out}}, \psi_{\mathrm{in}} \in H$, the quantum weak value $A_w(\psi_{\mathrm{out}}, \psi_{\mathrm{in}}) = \langle \psi_{\mathrm{out}}, A\psi_{\mathrm{in}} \rangle_{\mathbb{C}} / \langle \psi_{\mathrm{out}}, \psi_{\mathrm{in}} \rangle_{\mathbb{C}}$ (`weakValue`), its operator linearity, projective ray invariance, diagonal reduction to `complexExpectation` on normalized states, conjugate symmetry for symmetric operators, and unitary invariance.
2. Unconditional orthonormal-basis transition-weight completeness identities expressing `complexExpectation A ψ` as the Born-weighted sum of postselected or preselected weak values, Parseval transition-weight normalization, and two-state superposition identities for `expectationValue A (ψ₁ ± ψ₂)`.
3. Unnormalized and unit Bloch vectors (`blochVec`, `blochUnitVec`) and pure-state Bloch projectors (`blochProjector`) on `EuclideanSpace ℂ (Fin 2)` via `TauCeti.pauli`, spinor coordinate and overlap identities, the Bloch-sphere formula for Pauli and general two-level weak values, the arctangent geometric-phase formula for `(weakValue (blochProjector r) ξOut ξIn).arg`, and concrete non-real and super-spectral single-qubit witnesses.

**Main definitions**

- `QuantumInformation.weakValue`: two-state quantum weak value $\langle \psi_{\mathrm{out}}, A\psi_{\mathrm{in}} \rangle_{\mathbb{C}} / \langle \psi_{\mathrm{out}}, \psi_{\mathrm{in}} \rangle_{\mathbb{C}}$.
- `QuantumInformation.blochVec`, `QuantumInformation.blochUnitVec`: unnormalized and normalized Bloch vectors on `EuclideanSpace ℂ (Fin 2)`.
- `QuantumInformation.blochProjector`: pure-state Bloch projector $\Pi_r = \frac{1}{2}(\mathrm{id} + \sigma_r)$.

**Main results**

- `QuantumInformation.weakValue_def`, `QuantumInformation.weakValue_apply`, `QuantumInformation.weakValue_zero`, `QuantumInformation.weakValue_id`, `QuantumInformation.weakValue_add`, `QuantumInformation.weakValue_smul_op`, `QuantumInformation.weakValue_smul_left`, `QuantumInformation.weakValue_smul_right`, `QuantumInformation.weakValue_self_eq_complexExpectation`, `QuantumInformation.weakValue_comm_of_isSymmetric`, `QuantumInformation.weakValue_conj_linearIsometryEquiv`.
- `QuantumInformation.weakValue_mul_inner`, `QuantumInformation.weakValue_mul_norm_inner_sq_left`, `QuantumInformation.weakValue_mul_norm_inner_sq_right`, `QuantumInformation.sum_weakValue_mul_norm_inner_sq_left`, `QuantumInformation.sum_weakValue_mul_norm_inner_sq_right`, `QuantumInformation.sum_norm_inner_sq_orthonormalBasis`, `QuantumInformation.expectationValue_add_state_eq_weakValue`, `QuantumInformation.expectationValue_sub_state_eq_weakValue`.
- `QuantumInformation.blochVec_smul`, `QuantumInformation.blochVec_apply_zero`, `QuantumInformation.blochVec_apply_zero'`, `QuantumInformation.blochVec_apply_one`, `QuantumInformation.blochVec_apply_one'`, `QuantumInformation.blochVec_apply_two`, `QuantumInformation.inner_toEuclideanLin_pauli_self`, `QuantumInformation.blochVec_dotProduct`, `QuantumInformation.blochVec_dotProduct_self`, `QuantumInformation.blochUnitVec_smul`, `QuantumInformation.IsNormalizedState.blochUnitVec_eq_blochVec`, `QuantumInformation.blochUnitVec_dotProduct_self`, `QuantumInformation.two_mul_norm_inner_sq_eq_blochVec`, `QuantumInformation.norm_inner_sq_eq_blochUnitVec`, `QuantumInformation.one_add_blochUnitVec_dotProduct_pos_of_inner_ne_zero`, `QuantumInformation.inner_ne_zero_iff_one_add_blochUnitVec_dotProduct_ne_zero`, `QuantumInformation.inner_ne_zero_iff_one_add_blochUnitVec_dotProduct_pos`, `QuantumInformation.isSymmetric_blochProjector`, `QuantumInformation.blochProjector_comp_self`.
- `QuantumInformation.weakValue_pauli`, `QuantumInformation.re_weakValue_pauli`, `QuantumInformation.im_weakValue_pauli`, `QuantumInformation.weakValue_two_level_observable`, `QuantumInformation.weakValue_blochProjector`, `QuantumInformation.arg_weakValue_blochProjector`.
- `QuantumInformation.weakValue_pauliX_nonreal_witness`, `QuantumInformation.im_weakValue_pauliX_nonreal_witness_ne_zero`, `QuantumInformation.weakValue_pauliZ_anomalous_witness`: concrete single-qubit witnesses.

**Literature-linked results**

- *theorem, exact match* — Operator linearity, projective ray invariance, diagonal expectation reduction, and unitary invariance of weakValue, Born-weighted postselection/preselection completeness identities, two-level Pauli/projector Bloch weak-value formulas, and geometric-phase argument identity. (53 declarations; Dressel, Malik, Miatto et al. 2014; Nielsen & Chuang 2010)

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Dressel, Malik, Miatto et al. 2014](https://doi.org/10.1103/revmodphys.86.307), *Colloquium: Understanding quantum weak values: Basics and applications*


### Two-Qubit XY Exchange Hamiltonians, Complete-Graph XY Mixers, and Trotterized Product Mixers

`PaperLib.LinearAlgebra.QuantumInformation.XYMixer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/QuantumInformation/XYMixer.lean) · 65 public theorems · 10 definitions · 1,274 lines

Flags: 2 formalization caveats

Continuous-time and Trotterized XY exchange mixers on `QubitSpace n` and `QubitSpace (m * n)`:

1. Two-qubit XY exchange (`xyExchangeOp`), graph XY Hamiltonians (`xyGraphHamiltonian`), and complete-graph generators (`completeXYHamiltonian`, `normalizedCompleteXYHamiltonian`), with Hermiticity, `fixedWeightSubspace n k` invariance, one-hot matrix elements, and exact spectrum.
2. Continuous-time evolution (`unitaryEvolutionOp`) and the complete-graph XY block mixer (`completeXYBlockMixer`), with group law, unitarity, submodule invariance, and eigenphases.
3. Multi-register product mixers (`completeXYProductMixer`), single-edge XY rotations (`xyEdgeUnitary`), matching-layered Trotter mixers (`completeXYTrotterBlockMixer`, `completeXYTrotterProductMixer`), and the general one-hot column $\ell^1$ lower bound (`one_le_sum_norm_inner_qubitOneHotKet`), with witnesses on `QubitSpace 4` and `QubitSpace 3`.

**Main declarations**

- `QuantumInformation.xyExchangeOp`, `QuantumInformation.xyGraphHamiltonian`, `QuantumInformation.completeXYHamiltonian`, `QuantumInformation.normalizedCompleteXYHamiltonian`, `QuantumInformation.normalizedCompleteXYHamiltonian_uniformOneHotState`, `QuantumInformation.normalizedCompleteXYHamiltonian_oneHotDev`.
- `QuantumInformation.unitaryEvolutionOp`, `QuantumInformation.inner_unitaryEvolutionOp`, `QuantumInformation.unitaryEvolutionOp_mapsTo_submodule`, `QuantumInformation.unitaryEvolutionOp_eigenvector`, `QuantumInformation.completeXYBlockMixer`.
- `QuantumInformation.completeXYProductMixer`, `QuantumInformation.inner_productOneHotKet_completeXYProductMixer_eq_prod`, `QuantumInformation.xyEdgeUnitary`, `QuantumInformation.completeXYTrotterBlockMixer`, `QuantumInformation.completeXYTrotterProductMixer`, `QuantumInformation.one_le_sum_norm_inner_qubitOneHotKet`, `QuantumInformation.tendsto_completeXYTrotterBlockMixer`, `QuantumInformation.tendsto_inner_qubitOneHotKet_completeXYTrotterBlockMixer`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hadfield, Wang, O'Gorman et al. 2019](https://doi.org/10.3390/a12020034), *From the Quantum Approximate Optimization Algorithm to a Quantum Alternating Operator Ansatz*; [Farhi, Goldstone & Gutmann 2014](https://doi.org/10.48550/arxiv.1411.4028), *A Quantum Approximate Optimization Algorithm*; [Dicke 1954](https://doi.org/10.1103/physrev.93.99), *Coherence in Spontaneous Radiation Processes*


