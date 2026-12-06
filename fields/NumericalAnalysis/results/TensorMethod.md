# Tensor Method

Area `PaperLib.NumericalAnalysis.TensorMethod` of DeepMind's PaperLib: 9 modules, 264 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CombTensorNetwork/Basic` | 41 | Comb Tensor Networks, Binary Quantization, and seq(BF) Equivalence |
| `CombTensorNetwork/Fourier` | 44 | Dyadic QTT-DFT Factorization and Spectral Low-Pass Filters for Comb Tensor Networks |
| `CombTensorNetwork/Mpo` | 28 | QTT Matrix-Product Operators, Exact Shift MPO, Branchwise MPO Action, and QTT-DFT MPO |
| `CombTensorNetwork/Operators` | 25 | Comb Tensor Network Algebraic Operations, Kronecker Products, and Quantization Bridges |
| `CombTensorNetwork/SparseSupport` | 8 | Sparse-Support and PML Boundary-Layer QTT Rank Bounds |
| `HOSVDTensorTrain/DeLathauwerHosvd` | 19 | De Lathauwer Full HOSVD and Hackbusch Truncated HOSVD Quasi-Optimality |
| `HOSVDTensorTrain/OseledetsTensorTrain` | 10 | Oseledets Tensor-Train SVD, Orthogonal Minimal Cores, and Infimal Quasi-Optimality |
| `TuckerTensorTrain/HosvdQuasiOpt` | 48 | Mode-k Matricization, Tucker Mode Products, and Truncated HOSVD Quasi-Optimality |
| `TuckerTensorTrain/TtSvdRank` | 41 | Tensor-Train Orthogonalization, Minimal Unfolding Ranks, and TT-SVD Bounds |

### Comb Tensor Networks, Binary Quantization, and seq(BF) Equivalence

`PaperLib.NumericalAnalysis.TensorMethod.CombTensorNetwork.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/CombTensorNetwork/Basic.lean) · 41 public theorems · 28 definitions · 1,390 lines

Foundational mathematical theory of quantized tensor trains (QTT), 2D and 3D comb tensor networks (CTNs), the constructive `seq(BF)` isomorphism between 2D CTNs and length-`2L` QTT chains, storage complexity bounds, and nontrivial rank-1 separation witnesses inside `namespace PaperLib.CombTensorNetwork`.

**Main declarations**

- `PaperLib.CombTensorNetwork.binaryIndexEquiv`: MSB-to-LSB bijection `Fin (2 ^ L) ≃ (Fin L → Fin 2)`.
- `PaperLib.CombTensorNetwork.evalQtt1D`: evaluation of a length-`L` QTT decomposition on `Fin (2 ^ L)`.
- `PaperLib.CombTensorNetwork.CombTensor2D`, `PaperLib.CombTensorNetwork.CombTensor3D`: 2D and 3D comb tensor networks over a commutative semiring, with `eval`, `qttBranchVec`, and `factor₁`/`factor₂`/`factor₃`.
- `PaperLib.CombTensorNetwork.seqBFIndex`, `PaperLib.CombTensorNetwork.seqBFRank`, `PaperLib.CombTensorNetwork.CombTensor2D.toQttSeqBF`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_toQttSeqBF`, `PaperLib.CombTensorNetwork.CombTensor2D.ofQttSeqBF`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_ofQttSeqBF`: constructive two-way equivalence between 2D CTNs and `seq(BF)`-ordered length-`2L` QTT chains.
- `PaperLib.CombTensorNetwork.CombTensor2D.storageCount`, `PaperLib.CombTensorNetwork.CombTensor3D.storageCount`, `PaperLib.CombTensorNetwork.AdmitsCombRanks2D`, `PaperLib.CombTensorNetwork.AdmitsCombRanks3D`, `PaperLib.CombTensorNetwork.CombTensor2D.storageCount_le`, `PaperLib.CombTensorNetwork.CombTensor3D.storageCount_le`: exact scalar parameter counts and `O(d R_max^3 + d L R_max^2)` storage bounds.
- `PaperLib.CombTensorNetwork.CombTensor2D.const`, `PaperLib.CombTensorNetwork.CombTensor3D.const`, `PaperLib.CombTensorNetwork.exists_admitsCombRanks2D_one`, `PaperLib.CombTensorNetwork.exists_admitsCombRanks3D_one`, `PaperLib.CombTensorNetwork.not_admitsCombRanks2D_one_identity`, `PaperLib.CombTensorNetwork.not_admitsCombRanks3D_one_diag`: rank-1 and separation witnesses.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Chepiga & White 2019](https://doi.org/10.1103/physrevb.99.235426), *Comb tensor networks*; [Khoromskij 2011](https://doi.org/10.1007/s00365-011-9131-1), *O(dlog N)-Quantics Approximation of N-d Tensors in High-Dimensional Numerical Modeling*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Dyadic QTT-DFT Factorization and Spectral Low-Pass Filters for Comb Tensor Networks

`PaperLib.NumericalAnalysis.TensorMethod.CombTensorNetwork.Fourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/CombTensorNetwork/Fourier.lean) · 44 public theorems · 16 definitions · 1,474 lines

Flags: 2 formalization caveats

Mathematical infrastructure for quantized tensor-train (QTT) discrete Fourier transforms and separable three-dimensional spectral low-pass filtering on `2^L`-point grids:

1. **Dyadic binary indexing and phase factorization (`DyadicPhase`)**: `dyadicBit`, `dyadicNat`, `dyadicFrac`, and exact dyadic factorizations (`dyadic_phase_factorization` and `dyadic_idft_phase_factorization`) of the `2^L`-point DFT and IDFT phases under bit-reversal pairing `(i_ℓ, \hat{i}_{L - 1 - ℓ})`.
2. **Chebyshev–Lobatto nodes and Lagrange basis (`ChebyshevLobatto`)**: `chebyshevLobattoNode` on `[0, 1]` and `chebyshevLagrangeBasis` via Mathlib's `Lagrange.basis`, with monotonicity, nodal Kronecker property, and partition of unity.
3. **QTT-DFT cores, exactness, and uniform convergence (`QttDft`)**: `qttDftKernel`, `qttDftLeftCore`, `sum_qttDftKernel_eq_qttDftLeftCore`, `qttDftApprox`, exactness for `L = 1` (`qttDftApprox_one_eq_dft`) and zero frequency (`qttDftApprox_zero_freq_eq_one`), and uniform entrywise convergence `tendsto_qttDftApprox_dft` as the QTT rank `M → ∞` via Cauchy–Rolle remainders and the Chebyshev–Lobatto Lebesgue bound.
4. **Periodic spectral filters and 3D $\ell^2$-contraction (`SpectralFilters`)**: `periodicFreqDist`, `gaussianFilter`, `sigmoidFilter`, `spectralFilter3D` via `ZMod.piDFT` and `ZMod.piIDFT`, and the Plancherel $\ell^2$-contraction theorem `sum_norm_sq_spectralFilter3D_le`.

**Main declarations**

- `PaperLib.CombTensorNetwork.dyadicBit`, `PaperLib.CombTensorNetwork.dyadicNat`, `PaperLib.CombTensorNetwork.dyadicNat_dyadicBit`, `PaperLib.CombTensorNetwork.dyadicFrac`, `PaperLib.CombTensorNetwork.dyadicFrac_def`, `PaperLib.CombTensorNetwork.dyadicFrac_last`, `PaperLib.CombTensorNetwork.dyadicFrac_castSucc`, `PaperLib.CombTensorNetwork.dyadicFrac_mem_Ico`, `PaperLib.CombTensorNetwork.dyadic_phase_factorization`, `PaperLib.CombTensorNetwork.dyadic_idft_phase_factorization`.
- `PaperLib.CombTensorNetwork.chebyshevLobattoNode`, `PaperLib.CombTensorNetwork.chebyshevLobattoNode_def`, `PaperLib.CombTensorNetwork.chebyshevLobattoNode_zero`, `PaperLib.CombTensorNetwork.chebyshevLobattoNode_last`, `PaperLib.CombTensorNetwork.chebyshevLobattoNode_strictMono`, `PaperLib.CombTensorNetwork.chebyshevLobattoNode_mem_Icc`, `PaperLib.CombTensorNetwork.chebyshevLagrangeBasis`, `PaperLib.CombTensorNetwork.eval_chebyshevLagrangeBasis_node`, `PaperLib.CombTensorNetwork.sum_eval_chebyshevLagrangeBasis_eq_one`.
- `PaperLib.CombTensorNetwork.qttDftKernel`, `PaperLib.CombTensorNetwork.qttDftLeftCore`, `PaperLib.CombTensorNetwork.sum_qttDftKernel_eq_qttDftLeftCore`, `PaperLib.CombTensorNetwork.qttDftApprox`, `PaperLib.CombTensorNetwork.qttDftApprox_def`, `PaperLib.CombTensorNetwork.qttDftApprox_one_eq_dft`, `PaperLib.CombTensorNetwork.qttDftApprox_zero_freq_eq_one`, `PaperLib.CombTensorNetwork.tendsto_qttDftApprox_dft`.
- `PaperLib.CombTensorNetwork.periodicFreqDist`, `PaperLib.CombTensorNetwork.gaussianFilter`, `PaperLib.CombTensorNetwork.gaussianFilter_eq_of_pos`, `PaperLib.CombTensorNetwork.gaussianFilter_pos`, `PaperLib.CombTensorNetwork.gaussianFilter_nonneg`, `PaperLib.CombTensorNetwork.gaussianFilter_le_one`, `PaperLib.CombTensorNetwork.sigmoidFilter`, `PaperLib.CombTensorNetwork.sigmoidFilter_eq_of_pos`, `PaperLib.CombTensorNetwork.sigmoidFilter_pos`, `PaperLib.CombTensorNetwork.sigmoidFilter_nonneg`, `PaperLib.CombTensorNetwork.sigmoidFilter_lt_one`, `PaperLib.CombTensorNetwork.spectralFilter3D`, `PaperLib.CombTensorNetwork.sum_norm_sq_spectralFilter3D_le`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Trefethen 2000](https://doi.org/10.1137/1.9780898719598), *Spectral Methods in MATLAB*; [Dolgov, Khoromskij & Savostyanov 2012](https://doi.org/10.1007/s00041-012-9227-4), *Superfast Fourier Transform Using QTT Approximation*; [Khoromskij 2011](https://doi.org/10.1007/s00365-011-9131-1), *O(dlog N)-Quantics Approximation of N-d Tensors in High-Dimensional Numerical Modeling*; [Chepiga & White 2019](https://doi.org/10.1103/physrevb.99.235426), *Comb tensor networks*


### QTT Matrix-Product Operators, Exact Shift MPO, Branchwise MPO Action, and QTT-DFT MPO

`PaperLib.NumericalAnalysis.TensorMethod.CombTensorNetwork.Mpo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/CombTensorNetwork/Mpo.lean) · 28 public theorems · 25 definitions · 1,208 lines

Theory of QTT matrix-product operators (`QttMpo`), branchwise MPO contraction (`QttMpo.applyBranch`, `CombTensor2D.applyMpoBranch₁`/`₂`, `CombTensor3D.applyMpoBranch₁`/`₂`/`₃`), Kazeev–Khoromskij rank-2 forward shift MPO (`shiftMpo`) and directional CTN shift/finite-difference operators, and degree-`M` QTT-DFT MPO (`qttDftMpo`) inside `namespace PaperLib.CombTensorNetwork`.

**Main declarations**

- `PaperLib.CombTensorNetwork.QttMpo`, `PaperLib.CombTensorNetwork.QttMpo.slice`, `PaperLib.CombTensorNetwork.QttMpo.suffixMat`, `PaperLib.CombTensorNetwork.QttMpo.eval`, `PaperLib.CombTensorNetwork.QttMpo.applyBranch`, `PaperLib.CombTensorNetwork.QttMpo.qttBranchVec_applyBranch`.
- `PaperLib.CombTensorNetwork.CombTensor2D.applyMpoBranch₁`, `PaperLib.CombTensorNetwork.CombTensor2D.applyMpoBranch₂`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_applyMpoBranch₁`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_applyMpoBranch₂`, `PaperLib.CombTensorNetwork.CombTensor3D.applyMpoBranch₁`, `PaperLib.CombTensorNetwork.CombTensor3D.applyMpoBranch₂`, `PaperLib.CombTensorNetwork.CombTensor3D.applyMpoBranch₃`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_applyMpoBranch₁`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_applyMpoBranch₂`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_applyMpoBranch₃`.
- `PaperLib.CombTensorNetwork.shiftMpoRank`, `PaperLib.CombTensorNetwork.shiftMpo`, `PaperLib.CombTensorNetwork.shiftMpo_eval`, `PaperLib.CombTensorNetwork.CombTensor2D.shiftX`, `PaperLib.CombTensorNetwork.CombTensor2D.shiftY`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_shiftX`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_shiftY`, `PaperLib.CombTensorNetwork.CombTensor2D.deltaX`, `PaperLib.CombTensorNetwork.CombTensor2D.deltaY`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_deltaX`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_deltaY`, `PaperLib.CombTensorNetwork.CombTensor3D.shiftX`, `PaperLib.CombTensorNetwork.CombTensor3D.shiftY`, `PaperLib.CombTensorNetwork.CombTensor3D.shiftZ`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_shiftX`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_shiftY`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_shiftZ`, `PaperLib.CombTensorNetwork.CombTensor3D.deltaX`, `PaperLib.CombTensorNetwork.CombTensor3D.deltaY`, `PaperLib.CombTensorNetwork.CombTensor3D.deltaZ`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_deltaX`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_deltaY`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_deltaZ`.
- `PaperLib.CombTensorNetwork.qttDftMpoRank`, `PaperLib.CombTensorNetwork.qttDftMpo`, `PaperLib.CombTensorNetwork.eval_qttDftMpo_bitRev`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Kazeev & Khoromskij 2012](https://doi.org/10.1137/100820479), *Low-Rank Explicit QTT Representation of the Laplace Operator and Its Inverse*; [Dolgov, Khoromskij & Savostyanov 2012](https://doi.org/10.1007/s00041-012-9227-4), *Superfast Fourier Transform Using QTT Approximation*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Chan, Keselman, Nakatani et al. 2016](https://doi.org/10.1063/1.4955108), *Matrix product operators, matrix product states, and ab initio density matrix renormalization group algorithms*; [Chepiga & White 2019](https://doi.org/10.1103/physrevb.99.235426), *Comb tensor networks*


### Comb Tensor Network Algebraic Operations, Kronecker Products, and Quantization Bridges

`PaperLib.NumericalAnalysis.TensorMethod.CombTensorNetwork.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/CombTensorNetwork/Operators.lean) · 25 public theorems · 20 definitions · 1,132 lines

Algebraic operations for comb tensor networks (CTNs) and quantized tensor trains (QTTs) over binary-quantized grids `Fin (2 ^ L)` inside `namespace PaperLib.CombTensorNetwork`:

1. **Binary quantization bridges**: `binaryIndexEquiv_val_eq_dyadicBit`, `dyadicNat_binaryIndexEquiv`, `bitRevEquiv`, and `finTwoPowEquivZMod`, linking `PaperLib.NumericalAnalysis.TensorMethod.CombTensorNetwork.Basic` (`binaryIndexEquiv`) and `PaperLib.NumericalAnalysis.TensorMethod.CombTensorNetwork.Fourier` (`dyadicBit`, `dyadicNat`, `ZMod.piDFT`).
2. **Elementwise Hadamard product, scalar scaling, and direct-sum addition**: `branchHadamard`, `CombTensor2D.hadamard`, `CombTensor3D.hadamard`, `CombTensor2D.smul`, `CombTensor3D.smul`, `branchSumRank`, `branchAdd`, `CombTensor2D.add`, `CombTensor3D.add`, `CombTensor2D.sub`, `CombTensor3D.sub`, with exact evaluation identities.
3. **Kronecker products of 1D QTTs and single-branch filter multiplication**: `CombTensor2D.ofQttProd`, `CombTensor3D.ofQttProd`, and `CombTensor3D.hadamardBranch₁`/₂/₃.

**Main definitions**

- `PaperLib.CombTensorNetwork.bitRevEquiv`, `PaperLib.CombTensorNetwork.finTwoPowEquivZMod`.
- `PaperLib.CombTensorNetwork.branchHadamard`, `PaperLib.CombTensorNetwork.CombTensor2D.hadamard`, `PaperLib.CombTensorNetwork.CombTensor3D.hadamard`, `PaperLib.CombTensorNetwork.CombTensor2D.smul`, `PaperLib.CombTensorNetwork.CombTensor3D.smul`.
- `PaperLib.CombTensorNetwork.branchSumRank`, `PaperLib.CombTensorNetwork.branchIdxEquiv`, `PaperLib.CombTensorNetwork.branchSumCore`, `PaperLib.CombTensorNetwork.branchAdd`, `PaperLib.CombTensorNetwork.CombTensor2D.add`, `PaperLib.CombTensorNetwork.CombTensor2D.sub`, `PaperLib.CombTensorNetwork.CombTensor3D.add`, `PaperLib.CombTensorNetwork.CombTensor3D.sub`.
- `PaperLib.CombTensorNetwork.CombTensor2D.ofQttProd`, `PaperLib.CombTensorNetwork.CombTensor3D.ofQttProd`, `PaperLib.CombTensorNetwork.CombTensor3D.hadamardBranch₁`, `PaperLib.CombTensorNetwork.CombTensor3D.hadamardBranch₂`, `PaperLib.CombTensorNetwork.CombTensor3D.hadamardBranch₃`.

**Main results**

- `PaperLib.CombTensorNetwork.binaryIndexEquiv_val_eq_dyadicBit`, `PaperLib.CombTensorNetwork.dyadicNat_binaryIndexEquiv`, `PaperLib.CombTensorNetwork.binaryIndexEquiv_bitRevEquiv`, `PaperLib.CombTensorNetwork.bitRevEquiv_bitRevEquiv`, `PaperLib.CombTensorNetwork.finTwoPowEquivZMod_val`, `PaperLib.CombTensorNetwork.finTwoPowEquivZMod_symm_val`.
- `PaperLib.CombTensorNetwork.suffixMat_branchHadamard`, `PaperLib.CombTensorNetwork.qttBranchVec_branchHadamard`, `PaperLib.CombTensorNetwork.evalQtt1D_branchHadamard`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_hadamard`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_hadamard`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_smul`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_smul`.
- `PaperLib.CombTensorNetwork.branchSumRank_last`, `PaperLib.CombTensorNetwork.branchSumRank_lt`, `PaperLib.CombTensorNetwork.qttBranchVec_branchAdd`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_add`, `PaperLib.CombTensorNetwork.CombTensor2D.eval_sub`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_add`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_sub`.
- `PaperLib.CombTensorNetwork.CombTensor2D.eval_ofQttProd`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_ofQttProd`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_hadamardBranch₁`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_hadamardBranch₂`, `PaperLib.CombTensorNetwork.CombTensor3D.eval_hadamardBranch₃`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Chepiga & White 2019](https://doi.org/10.1103/physrevb.99.235426), *Comb tensor networks*; [Li 2021](https://doi.org/10.1088/2516-1075/abe192), *Expressibility of comb tensor network states (CTNS) for the P-cluster and the FeMo-cofactor of nitrogenase*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Khoromskij 2011](https://doi.org/10.1007/s00365-011-9131-1), *O(dlog N)-Quantics Approximation of N-d Tensors in High-Dimensional Numerical Modeling*


### Sparse-Support and PML Boundary-Layer QTT Rank Bounds

`PaperLib.NumericalAnalysis.TensorMethod.CombTensorNetwork.SparseSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/CombTensorNetwork/SparseSupport.lean) · 8 public theorems · 3 definitions · 435 lines

Theory of quantized tensor-train (QTT) representations for sparsely supported grid vectors and two-sided perfectly matched layer (PML) boundary-layer profiles on `Fin (2 ^ L)` inside `namespace PaperLib.CombTensorNetwork`.

**Main declarations**

- `PaperLib.CombTensorNetwork.qttBasis`, `PaperLib.CombTensorNetwork.qttBasis_def`, `PaperLib.CombTensorNetwork.evalQtt1D_qttBasis`: rank-1 length-`L` QTT representation of a scaled standard basis vector `c • e_{i₀}` on `Fin (2 ^ L)`.
- `PaperLib.CombTensorNetwork.qttOfFinsetRank`, `PaperLib.CombTensorNetwork.qttOfFinset`, `PaperLib.CombTensorNetwork.evalQtt1D_qttOfFinset`: explicit length-`L` QTT construction for a vector supported in a finite set `S : Finset (Fin (2 ^ L))` with bond ranks bounded by `max S.card 1`.
- `PaperLib.CombTensorNetwork.exists_qtt_of_support_subset`: any vector supported in `S` admits a length-`L` QTT decomposition with endpoint bond ranks `1` and all bond ranks at most `max S.card 1`.
- `PaperLib.CombTensorNetwork.exists_qtt_of_pml_support`: two-sided PML boundary-layer QTT rank bound `≤ max (2 * Npml) 1` for vectors supported in `[0, Npml) ∪ [2 ^ L - Npml, 2 ^ L)`.

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Khoromskij 2011](https://doi.org/10.1007/s00365-011-9131-1), *O(dlog N)-Quantics Approximation of N-d Tensors in High-Dimensional Numerical Modeling*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Kazeev & Khoromskij 2012](https://doi.org/10.1137/100820479), *Low-Rank Explicit QTT Representation of the Laplace Operator and Its Inverse*


### De Lathauwer Full HOSVD and Hackbusch Truncated HOSVD Quasi-Optimality

`PaperLib.NumericalAnalysis.TensorMethod.HOSVDTensorTrain.DeLathauwerHosvd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/HOSVDTensorTrain/DeLathauwerHosvd.lean) · 19 public theorems · 5 definitions · 825 lines

Numerical-multilinear theory of higher-order singular value decomposition (HOSVD), unrestricted Tucker characterizations, and Hackbusch's truncated HOSVD `√d`-quasi-optimality for finite multiway tensors `((k : Fin d) → Fin (n k)) → R` inside `namespace PaperLib.NumericalAnalysis.TensorMethod`, proved under standard Lean axioms directly over the canonical upstream carriers `Matrix.modeUnfold`, `Matrix.TuckerDecomp`, `PaperLib.Matrix.IsHOSVD`, `PaperLib.Matrix.IsAllOrthogonal`, `PaperLib.Matrix.IsModeOrdered`, `PaperLib.Matrix.modeSliceNorm`, and `Matrix.singularValue`.

**Main definitions**

- `modeKMatricization`: `R`-linear equivalence wrapping `Matrix.modeUnfold k` (with `_def`, `_apply`, and `_symm_apply`).
- `truncatedHOSVD`: orthogonal truncated HOSVD Tucker approximation at target rank profile `r` (with `truncatedHOSVD_def` and `isOrthogonal_truncatedHOSVD`).
- `hosvdModeTailSq`: mode-`k` squared singular-value tail `∑_{j = r k}^{n k - 1} σ_j(T_{(k)})²` (with `hosvdModeTailSq_def`).

**Main results**

- **De Lathauwer full HOSVD & Frobenius energy preservation**: `sum_norm_sq_of_isHOSVD`, `frobeniusNorm_of_isHOSVD`, `exists_deLathauwerHOSVD`, and `exists_deLathauwerHOSVD_real` (bundling `PaperLib.Matrix.IsHOSVD`, singular-value slice-norm identity, cross-HOSVD slice-norm uniqueness, and Frobenius energy preservation).
- **Hackbusch truncated HOSVD & infimal `√d`-quasi-optimality**: `hosvdModeTailSq_le_sq_frobeniusNorm_sub`, `sum_hosvdModeTailSq_le_mul_sInf_sq`, `truncatedHOSVD_sqrtD_norm_sInf`, and `truncatedHOSVD_quasiOptimality_sqrtD`.
- **Multilinear unfolding-rank subadditivity & unrestricted Tucker characterizations**: `rank_modeUnfold_add_le`, `rank_modeUnfold_le_iff_exists_orthogonal_tuckerDecomp_min`, `rank_modeUnfold_le_iff_exists_orthogonal_tuckerDecomp_of_le`, `rank_modeUnfold_le_iff_exists_tuckerDecomp`, and `sInf_frobeniusNorm_sub_rank_le_eq_tucker`.

**Literature-linked results**

- *theorem, exact match* — Proves existence of De Lathauwer's all-orthogonal ordered HOSVD, equivalence between multilinear unfolding ranks and Tucker decompositions, and Hackbusch's sqrt(d) Frobenius quasi-optimality of truncated HOSVD. (6 declarations; De Lathauwer, De Moor & Vandewalle 2000; Kolda & Bader 2009; Hackbusch 2012; Tucker 1966)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Tucker 1966](https://doi.org/10.1007/bf02289464), *Some Mathematical Notes on Three-Mode Factor Analysis*


### Oseledets Tensor-Train SVD, Orthogonal Minimal Cores, and Infimal Quasi-Optimality

`PaperLib.NumericalAnalysis.TensorMethod.HOSVDTensorTrain.OseledetsTensorTrain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/HOSVDTensorTrain/OseledetsTensorTrain.lean) · 10 public theorems · 0 definitions · 257 lines

Infimal `sInf` quasi-optimality, best-approximation attainment, and minimal left- and right-orthogonal core representations for Oseledets's sequential Tensor-Train Singular Value Decomposition (TT-SVD) on real finite multiway coordinate tensors `((k : Fin (d + 1)) → Fin (n k)) → ℝ`.

**Main results**

- `hasTTRankAtMost_iff_exists_ttCore`: direct equivalence between prefix bipartition unfolding rank bounds (`Matrix.HasTTRankAtMost`) and bundled `TensorTrainCore` representations.
- `ttSvd_exactUnfoldingRankCores`, `ttSvd_exactUnfoldingRankCores_rightOrthogonal`: existence of left-orthogonal and right-orthogonal exact minimal-rank `TensorTrainCore` factorizations whose bond dimensions equal the prefix unfolding ranks for every nonzero real tensor.
- `ttSvd_sq_quasiOptimality_sInf`, `ttSvd_quasiOptimality_sInf`, `ttSvd_quasiOptimality_sInf_admitsTTWithRanks`, `ttSvd_quasiOptimality_sInf_ttCore`: infimal squared and `√d` Frobenius-norm quasi-optimality bounds over prefix-rank, TT-admissibility, and bundled-core classes.
- `exists_ttCore_attaining_sInf`, `sInf_frobeniusNorm_eq_zero_iff_hasTTRankAtMost`: attainment of the infimal best TT-rank-`≤ r` Frobenius approximation error by a bundled `TensorTrainCore`, and closedness characterization of zero infimal error.
- `oseledetsTensorTrain_exactRank_quasiOpt`: combined Oseledets TT-SVD exact-rank, minimal-core, and infimal/pointwise `√d`-quasi-optimality theorem.

**Literature-linked results**

- *theorem, exact match* — Proves left- and right-orthogonal minimal TT-core realizations of exact unfolding ranks, attainment of best low-TT-rank Frobenius approximation, and Oseledets's sqrt(d) TT-SVD quasi-optimality theorem. (6 declarations; Oseledets 2011; Hackbusch 2012; Golub & Van Loan 2013)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*


### Mode-k Matricization, Tucker Mode Products, and Truncated HOSVD Quasi-Optimality

`PaperLib.NumericalAnalysis.TensorMethod.TuckerTensorTrain.HosvdQuasiOpt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/TuckerTensorTrain/HosvdQuasiOpt.lean) · 48 public theorems · 6 definitions · 1,387 lines

This module develops a unified numerical-multilinear API inside `namespace PaperLib.NumericalAnalysis.TensorMethod` for finite multiway coordinate arrays `((i : Fin d) → Fin (n i)) → R`, bridging the matrix-tensor unfolding, contraction, and HOSVD primitives in `PaperLib.LinearAlgebra.TensorProduct`:

1. **Mode-`k` matricization (`modeMatricization`, `modeMatricizationIsometry`)**: bundles `Matrix.modeUnfold k` as an `R`-linear equivalence onto `Matrix (Fin (n k)) ((j : {j // j ≠ k}) → Fin (n j)) R`, establishes rank-one outer-product factorization, proves `[RCLike 𝕜]` squared Frobenius norm and sesquilinear inner-product preservation, and constructs the isometric `WithLp 2` linear equivalence `modeMatricizationIsometry` under the Frobenius norm.
2. **Tucker `k`-mode matrix multiplication (`modeProduct`)**: wraps `Matrix.modeProd`, proves linearity (`modeProduct_zero`, `modeProduct_add`, `modeProduct_smul`, `modeProduct_outerProd`), establishes the same-mode and off-mode matricization formulas (`modeMatricization_modeProduct`, `modeMatricization_modeProduct_ne`) and mixed-product associativity (`modeProduct_mixed_assoc_same`, `modeProduct_mixed_assoc_comm`), and proves Frobenius and `[RCLike 𝕜]` unitary invariance (`modeProduct_frobeniusInner_isometry`, `modeProduct_frobenius_isometry`, `unitary_modeProduct_sum_normSq`).
3. **Truncated HOSVD error and quasi-optimality**: establishes modewise singular-value tail bounds (`hosvd_tail_error_sq_le`, `hosvd_tail_error_le`), De Lathauwer--De Moor--Vandewalle `√d`-quasi-optimality (`hosvd_quasiOptimality_sqrtOrder`, `hosvd_quasiOptimality_tucker`, `hosvd_quasiOptimality_bestTucker`), exact low-rank recovery (`hosvd_exact_of_rank_le`), and relative-error bounds (`hosvd_relError_le_sqrtOrder`).

**Main definitions**

- `PaperLib.NumericalAnalysis.TensorMethod.modeMatricization`: bundled `R`-linear equivalence for mode-`k` matricization of an order-`d` tensor.
- `PaperLib.NumericalAnalysis.TensorMethod.modeMatricizationIsometry`: `𝕜`-linear isometric equivalence from `WithLp 2` tensors to matrices with the Frobenius norm.
- `PaperLib.NumericalAnalysis.TensorMethod.modeProduct`: Tucker `k`-mode matrix--tensor product along mode `k`.
- `PaperLib.NumericalAnalysis.TensorMethod.modeProductLinearMap`: bundled `R`-linear map induced by `modeProduct`.

**Main results**

- `PaperLib.NumericalAnalysis.TensorMethod.modeMatricization_outerProd`, `PaperLib.NumericalAnalysis.TensorMethod.modeMatricization_frobeniusInner`, `PaperLib.NumericalAnalysis.TensorMethod.modeMatricization_frobeniusNorm`, `PaperLib.NumericalAnalysis.TensorMethod.modeMatricization_sum_normSq`.
- `PaperLib.NumericalAnalysis.TensorMethod.modeProduct_outerProd`, `PaperLib.NumericalAnalysis.TensorMethod.modeMatricization_modeProduct`, `PaperLib.NumericalAnalysis.TensorMethod.modeMatricization_modeProduct_ne`, `PaperLib.NumericalAnalysis.TensorMethod.modeProduct_mixed_assoc_same`, `PaperLib.NumericalAnalysis.TensorMethod.modeProduct_mixed_assoc_comm`, `PaperLib.NumericalAnalysis.TensorMethod.modeProduct_frobeniusInner_isometry`, `PaperLib.NumericalAnalysis.TensorMethod.modeProduct_frobenius_isometry`, `PaperLib.NumericalAnalysis.TensorMethod.unitary_modeProduct_sum_normSq`.
- `PaperLib.NumericalAnalysis.TensorMethod.hosvd_tail_error_sq_le`, `PaperLib.NumericalAnalysis.TensorMethod.hosvd_tail_error_le`, `PaperLib.NumericalAnalysis.TensorMethod.hosvd_quasiOptimality_sqrtOrder`, `PaperLib.NumericalAnalysis.TensorMethod.hosvd_quasiOptimality_tucker`, `PaperLib.NumericalAnalysis.TensorMethod.hosvd_quasiOptimality_bestTucker`, `PaperLib.NumericalAnalysis.TensorMethod.hosvd_exact_of_rank_le`, `PaperLib.NumericalAnalysis.TensorMethod.hosvd_relError_le_sqrtOrder`.

**Literature-linked results**

- *theorem, exact match* — Proves mixed associativity and commutativity of mode products, unitary Frobenius invariance, singular-value tail error bounds, exactness below multilinear rank, and sqrt(d) quasi-optimality against best Tucker approximations. (9 declarations; De Lathauwer, De Moor & Vandewalle 2000; Kolda & Bader 2009; Hackbusch 2012; Tucker 1966)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [Tucker 1966](https://doi.org/10.1007/bf02289464), *Some Mathematical Notes on Three-Mode Factor Analysis*


### Tensor-Train Orthogonalization, Minimal Unfolding Ranks, and TT-SVD Bounds

`PaperLib.NumericalAnalysis.TensorMethod.TuckerTensorTrain.TtSvdRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TensorMethod/TuckerTensorTrain/TtSvdRank.lean) · 41 public theorems · 10 definitions · 1,307 lines

Bundled unit-boundary tensor-train (TT) core representations `TensorTrainCore` on heterogeneous multiway arrays `((k : Fin d) → Fin (n k)) → R`, left- and right-orthogonality of TT cores with exact real orthogonalization sweeps via column-space orthonormal factorization, the exact prefix-unfolding rank characterization of minimal TT ranks over arbitrary fields, and the equivalence bridge between `TensorTrain.AdmitsTTWithRanks` and `Matrix.HasTTRankAtMost` / `Matrix.ttSvdApprox` with Frobenius error and `√d`-quasi-optimality bounds.

**Main definitions**

- `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.cores`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.eval`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.storageCount`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.reverse`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.ofOuterProd`.
- `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.IsLeftOrthogonal`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.IsRightOrthogonal`.
- `PaperLib.NumericalAnalysis.TensorMethod.ttExtendRanks`.

**Main results**

- `PaperLib.NumericalAnalysis.TensorMethod.admitsTTWithRanks_iff_exists_ttCore`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.admitsTTWithRanks_eval`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.storageCount_le_mul_sq`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.eval_reverse`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.storageCount_reverse`, `PaperLib.NumericalAnalysis.TensorMethod.TensorTrainCore.eval_ofOuterProd`.
- `PaperLib.NumericalAnalysis.TensorMethod.isRightOrthogonal_iff_reverse_isLeftOrthogonal`, `PaperLib.NumericalAnalysis.TensorMethod.isLeftOrthogonal_reverse_iff`, `PaperLib.NumericalAnalysis.TensorMethod.isRightOrthogonal_reverse_iff`, `PaperLib.NumericalAnalysis.TensorMethod.exists_leftOrthogonal_ttCore`, `PaperLib.NumericalAnalysis.TensorMethod.exists_rightOrthogonal_ttCore`.
- `PaperLib.NumericalAnalysis.TensorMethod.admitsTTWithRanks_iff_rank_prefixUnfolding_le`, `PaperLib.NumericalAnalysis.TensorMethod.exists_minimal_ttCore_of_ne_zero`, `PaperLib.NumericalAnalysis.TensorMethod.rank_prefixUnfolding_le_of_ttCore`, `PaperLib.NumericalAnalysis.TensorMethod.admitsTTWithRanks_of_hasTTRank`, `PaperLib.NumericalAnalysis.TensorMethod.exists_ttCore_of_hasTTRank`.
- `PaperLib.NumericalAnalysis.TensorMethod.rank_prefixUnfolding_eq_rank_bipartitionUnfold`, `PaperLib.NumericalAnalysis.TensorMethod.hasTTRankAtMost_iff_admitsTTWithRanks`, `PaperLib.NumericalAnalysis.TensorMethod.admitsTTWithRanks_ttSvdApprox`, `PaperLib.NumericalAnalysis.TensorMethod.exists_ttCore_ttSvdApprox`, `PaperLib.NumericalAnalysis.TensorMethod.ttSvd_frobenius_error_le`, `PaperLib.NumericalAnalysis.TensorMethod.ttSvd_quasiOptimality_sqrt`, `PaperLib.NumericalAnalysis.TensorMethod.ttSvd_quasiOptimality_sqrt_ttCore`, `PaperLib.NumericalAnalysis.TensorMethod.ttSvdApprox_eq_self_of_admitsTTWithRanks`.

**Literature-linked results**

- *theorem, exact match* — Proves quadratic-in-rank storage bounds, existence of left- and right-orthogonal TT core sweeps, exact prefix-unfolding rank characterization of minimal TT ranks, and TT-SVD Frobenius error and quasi-optimality bounds. (8 declarations; Oseledets 2011; Hackbusch 2012; Kolda & Bader 2009)

**Sources**: [Hackbusch 2012](https://doi.org/10.1007/978-3-642-28027-6), *Tensor Spaces and Numerical Tensor Calculus*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Oseledets 2011](https://doi.org/10.1137/090752286), *Tensor-Train Decomposition*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


