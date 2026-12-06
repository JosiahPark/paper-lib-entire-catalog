# Statistical Mechanics — SherringtonKirkpatrick – WellsInequality

Area `PaperLib.Probability.StatisticalMechanics` of DeepMind's PaperLib: 115 modules, 4,227 public theorems, 1,073 definitions. This file is part 2 of 2 (19 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SherringtonKirkpatrick` | 55 | Sherrington–Kirkpatrick Spin-Glass Model with Symmetric Matrix Couplings |
| `SherringtonKirkpatrickTAP` | 60 | Normalized GOE Coupling Bridge, Tilted Gibbs Measures, and TAP Free Energy for the SK Model |
| `SliceIsingModel` | 76 | Fixed- and Bounded-Magnetization Slice Ising Models and Hopfield Gram Ensembles |
| `SphericalSpinGlass` | 41 | Mixed Spherical Spin Glasses, Full RSB Concavity, and the Huang–Sellke Threshold |
| `StochasticSixVertex/Basic` | 110 | Stochastic Six-Vertex Quadrant Evolution, Sequential Tiling, Height Functions, and Base Cases |
| `StochasticSixVertex/Defs` | 97 | Stochastic Six-Vertex and Complemented Six-Vertex Coin Environments and Vertex Rules |
| `StochasticSixVertex/LimitShape` | 24 | Homogeneous Stochastic Six-Vertex Limit Shape and Convergence-in-Probability Transfer |
| `SubcriticalIsingCoding/BaseCases` | 25 | Base Cases, Symmetries, Peierls Bounds, and Sharpness Counterexamples |
| `SubcriticalIsingCoding/Defs` | 61 | Infinite-Volume Ising DLR Specifications, Finitary Coding Conditions, and Sign-Change Geodesics |
| `SubcriticalIsingCoding/PeriodicIsing` | 12 | Periodic Graph Ising DLR Existence and Subcritical Finitary Coding |
| `SubcriticalIsingCoding/Pillars` | 25 | Published Pillars: Subcritical Ising Finitary Coding and Planar Sign-Change Geodesics |
| `SupercriticalFK` | 30 | Supercritical Lattice Random-Cluster Surface Connectivity and Collapsed-Box Mixing |
| `TreeIsing` | 25 | Exact Zero-Field Ising Correlations and Precision Matrices on Finite Trees |
| `TwistedKasteleyn` | 53 | `GL(N, ℂ)`-Twisted Kasteleyn Matrices and Gauge Covariance |
| `UrbanRenewal` | 44 | Urban Renewal (Spider Move) and Unique Local Coupling for Finite Dimer Models |
| `VertexDilation` | 16 | Vertex-Dilation (Vertex Splitting / Contraction) Move for Finite Dimer Models |
| `WeightedFK` | 51 | Edge-Weighted Multigraph Fortuin–Kasteleyn Measures, Conditioning, and Edwards–Sokal Identity |
| `WeightedGraphEncoding` | 13 | Weighted-Graph Real-RAM Encoding and Empty-Graph Partition Program |
| `WellsInequality` | 29 | Wells' Inequality for Real-Valued Symmetric Spin Systems |

### Sherrington–Kirkpatrick Spin-Glass Model with Symmetric Matrix Couplings

`PaperLib.Probability.StatisticalMechanics.SherringtonKirkpatrick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SherringtonKirkpatrick.lean) · 55 public theorems · 7 definitions · 908 lines

Finite-volume Sherrington–Kirkpatrick (SK) spin-glass Hamiltonians, Boltzmann weights, partition functions, Gibbs probability measures, local cavity fields, single-spin update energy differences, and Gaussian Orthogonal Ensemble (GOE) coupling covariances on symmetric matrix couplings:

1. **Normalized GOE coupling matrix** (`ProbabilityTheory.skCouplingMatrix`): $J = n^{-1/2} G$, preserving symmetry (`IsHermitian`), continuity, and measurability.
2. **Matrix-coupled SK Hamiltonians** (`ProbabilityTheory.skMatrixHamiltonian` on Boolean spin configurations `V → Bool` and `ProbabilityTheory.skHamiltonianVec` on real vectors `V → ℝ`), bridging directly to the negated zero-field Ising Hamiltonian `-isingHamiltonian J 0 ω`. (The `skMatrix*` names avoid colliding with `ProbabilityTheory.skHamiltonian` and `ProbabilityTheory.skPartition` for i.i.d. array couplings in `PaperLib.Probability.SpinGlassConformalKPZ.ParisiFunctional`.)
3. **SK Boltzmann weights, partition functions, and Gibbs measures** (`ProbabilityTheory.skBoltzmannWeight`, `ProbabilityTheory.skMatrixPartition`, `ProbabilityTheory.skGibbsMeasure`), matching `isingBoltzmannWeight β J 0`, `isingPartition β J 0`, and `isingGibbsMeasure β J 0`, together with $\mathbb{Z}_2$ spin-flip invariance.
4. **Local cavity fields and spin-flip energy increments** (`ProbabilityTheory.skLocalField`, `ProbabilityTheory.skHamiltonianVec_update_sub`, `ProbabilityTheory.skHamiltonianVec_flip_sub`, `ProbabilityTheory.skMatrixHamiltonian_flip_single_sub`).
5. **GOE and SK entry covariances and Hamiltonian laws** (`ProbabilityTheory.integrable_mul_goe`, `ProbabilityTheory.integral_mul_goe`, `ProbabilityTheory.integrable_skCouplingMatrix_mul`, `ProbabilityTheory.integral_skCouplingMatrix_mul`, `ProbabilityTheory.hasLaw_skHamiltonianVec_skCouplingMatrix`, `ProbabilityTheory.hasLaw_skMatrixHamiltonian_skCouplingMatrix`, `ProbabilityTheory.integral_skMatrixHamiltonian_mul_skCouplingMatrix`).
6. **Nontrivial two-spin witness** (`ProbabilityTheory.exists_nontrivial_skCouplingMatrix_goe`) under `goeMatrixMeasure 2` and explicit non-zero couplings on `Fin 2`.

**Main declarations**

- `ProbabilityTheory.skCouplingMatrix`, `ProbabilityTheory.isHermitian_skCouplingMatrix`, `ProbabilityTheory.continuous_skCouplingMatrix`, `ProbabilityTheory.measurable_skCouplingMatrix`.
- `ProbabilityTheory.skMatrixHamiltonian`, `ProbabilityTheory.skMatrixHamiltonian_eq_neg_isingHamiltonian`, `ProbabilityTheory.skHamiltonianVec`, `ProbabilityTheory.skMatrixHamiltonian_eq_skHamiltonianVec`.
- `ProbabilityTheory.skBoltzmannWeight`, `ProbabilityTheory.skMatrixPartition`, `ProbabilityTheory.skGibbsMeasure`, `ProbabilityTheory.skBoltzmannWeight_eq_isingBoltzmannWeight`, `ProbabilityTheory.skMatrixPartition_eq_isingPartition`, `ProbabilityTheory.skGibbsMeasure_eq_isingGibbsMeasure`, `ProbabilityTheory.map_flipConfig_skGibbsMeasure`.
- `ProbabilityTheory.skLocalField`, `ProbabilityTheory.skHamiltonianVec_update_sub`, `ProbabilityTheory.skHamiltonianVec_flip_sub`, `ProbabilityTheory.skMatrixHamiltonian_flip_single_sub`.
- `ProbabilityTheory.integrable_mul_goe`, `ProbabilityTheory.integral_mul_goe`, `ProbabilityTheory.integrable_skCouplingMatrix_mul`, `ProbabilityTheory.integral_skCouplingMatrix_mul`, `ProbabilityTheory.hasLaw_skHamiltonianVec_skCouplingMatrix`, `ProbabilityTheory.hasLaw_skMatrixHamiltonian_skCouplingMatrix`, `ProbabilityTheory.integral_skMatrixHamiltonian_mul_skCouplingMatrix`.
- `ProbabilityTheory.exists_nontrivial_skCouplingMatrix_goe`.

**Sources**: [Panchenko 2013](https://doi.org/10.1007/978-1-4614-6289-7), *The Sherrington-Kirkpatrick Model*; [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Sherrington & Kirkpatrick 1975](https://doi.org/10.1103/physrevlett.35.1792), *Solvable Model of a Spin-Glass*; [Guerra & Toninelli 2002](https://doi.org/10.1007/s00220-002-0699-y), *The Thermodynamic Limit in Mean Field Spin Glass Models*; [Talagrand 2006](https://doi.org/10.4007/annals.2006.163.221), *The Parisi formula*


### Normalized GOE Coupling Bridge, Tilted Gibbs Measures, and TAP Free Energy for the SK Model

`PaperLib.Probability.StatisticalMechanics.SherringtonKirkpatrickTAP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SherringtonKirkpatrickTAP.lean) · 60 public theorems · 15 definitions · 892 lines

Flags: 5 formalization caveats

Finite-volume Thouless–Anderson–Palmer (TAP) functionals, exponentially tilted Gibbs measures, and coupling bridges for normalized Gaussian Orthogonal Ensemble (GOE) disorder laws in the Sherrington–Kirkpatrick (SK) spin-glass model:

1. **Normalized GOE coupling bridge**: pushforward identification of `normalizedGoeMatrixMeasure n` with `(goeMatrixMeasure n).map skCouplingMatrix` and non-degeneracy of the zero matrix for `1 ≤ n`.
2. **Tilted SK Gibbs measures**: exponential-tilt ensembles built on `isingGibbsMeasure 1 (β • A) y`, zero-field recovery of `skMatrixPartition` and `skGibbsMeasure`, exact `tanh` magnetization at `β = 0`, magnetization bounds in `[-1, 1]`, and PSD spin covariances with diagonal $\chi_{i, i} = 1 - m_i^2$.
3. **Spin binary entropy and TAP functional**: spin-coordinate binary entropy and its derivative on `(-1, 1)`, TAP free energy and stationarity residual with coordinate-derivative consistency and exact `β = 0` tilted-Gibbs stationarity, Onsager reaction shift and trace identity, TAP Hessian symmetry, zero-magnetization reductions, and general positive-definiteness criteria via the Euclidean operator norm.
4. **Vector magnetization and spin overlaps**: site-averaged magnetization and normalized full-system overlap built on `ProbabilityTheory.siteOverlap`.

**Main definitions**

- `PaperLib.ProbabilityTheory.tiltedSKPartition`, `PaperLib.ProbabilityTheory.tiltedSKFreeEnergy`, `PaperLib.ProbabilityTheory.tiltedSKGibbsMeasure`, `PaperLib.ProbabilityTheory.tiltedSKExpect`, `PaperLib.ProbabilityTheory.tiltedSKMagnetization`, `PaperLib.ProbabilityTheory.tiltedSKCovariance`: tilted SK partition function, free energy, Gibbs measure, expectation, magnetization, and covariance.
- `PaperLib.ProbabilityTheory.spinBinaryEntropy`, `PaperLib.ProbabilityTheory.tapFreeEnergy`, `PaperLib.ProbabilityTheory.tapEntropyHessDiag`, `PaperLib.ProbabilityTheory.tapOnsagerShift`, `PaperLib.ProbabilityTheory.tapHessian`, `PaperLib.ProbabilityTheory.tapInvHessian`, `PaperLib.ProbabilityTheory.tapStationarityResidual`: spin binary entropy, TAP free energy functional, Hessian, inverse Hessian, and stationarity residual.
- `PaperLib.ProbabilityTheory.vecMagnetization`, `PaperLib.ProbabilityTheory.spinOverlap`: vector magnetization and normalized full-system spin overlap.

**Main results**

- `PaperLib.ProbabilityTheory.normalizedGoeMatrixMeasure_eq_map_skCouplingMatrix`, `PaperLib.ProbabilityTheory.not_isNormalizedGOEMatrix_zero`: normalized GOE coupling bridge and zero-matrix exclusion.
- `PaperLib.ProbabilityTheory.tiltedSKPartition_pos`, `PaperLib.ProbabilityTheory.tiltedSKPartition_zero_field`, `PaperLib.ProbabilityTheory.tiltedSKGibbsMeasure_zero_field`, `PaperLib.ProbabilityTheory.tiltedSKMagnetization_zero_beta`, `PaperLib.ProbabilityTheory.abs_tiltedSKMagnetization_le_one`, `PaperLib.ProbabilityTheory.posSemidef_tiltedSKCovariance`, `PaperLib.ProbabilityTheory.tiltedSKCovariance_diag`: positivity, zero-field recovery, zero-temperature decoupling, magnetization bounds, and susceptibility identities.
- `PaperLib.ProbabilityTheory.hasDerivAt_spinBinaryEntropy`, `PaperLib.ProbabilityTheory.hasDerivAt_tapFreeEnergy_update`, `PaperLib.ProbabilityTheory.tapStationarityResidual_zero_beta_tiltedSKMagnetization`, `PaperLib.ProbabilityTheory.tapOnsagerShift_eq_trace_inv_diag`, `PaperLib.ProbabilityTheory.tapHessian_isHermitian`, `PaperLib.ProbabilityTheory.tapHessian_zero_mag`, `PaperLib.ProbabilityTheory.tapHessian_zero_beta_posDef`, `PaperLib.ProbabilityTheory.tapHessian_zero_mag_posDef_of_mul_l2_opNorm_lt`, `PaperLib.ProbabilityTheory.tapHessian_zero_mag_posDef_of_l2_opNorm_lt`: derivative, stationarity, trace, symmetry, and positive-definiteness results for the TAP functional.
- `PaperLib.ProbabilityTheory.vecMagnetization_eq_spinOverlap_ones`, `PaperLib.ProbabilityTheory.abs_vecMagnetization_le_one`, `PaperLib.ProbabilityTheory.abs_spinOverlap_le_one`, `PaperLib.ProbabilityTheory.tapOnsagerShift_eq_one_sub_spinOverlap_self`: vector magnetization and overlap identities.

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Panchenko 2013](https://doi.org/10.1007/978-1-4614-6289-7), *The Sherrington-Kirkpatrick Model*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Sherrington & Kirkpatrick 1975](https://doi.org/10.1103/physrevlett.35.1792), *Solvable Model of a Spin-Glass*; [Talagrand 2006](https://doi.org/10.4007/annals.2006.163.221), *The Parisi formula*; [Guerra 2003](https://doi.org/10.1007/s00220-002-0773-5), *Broken Replica Symmetry Bounds in the Mean Field Spin Glass Model*


### Fixed- and Bounded-Magnetization Slice Ising Models and Hopfield Gram Ensembles

`PaperLib.Probability.StatisticalMechanics.SliceIsingModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SliceIsingModel.lean) · 76 public theorems · 14 definitions · 908 lines

Flags: 1 formalization caveat

Canonical carriers and measure-theoretic API in `ProbabilityTheory` for finite-space exponential Gibbs measures, fixed- and bounded-magnetization slice Gibbs and Ising measures, slice conditioning, diagonal coupling invariance, normalized Wishart / Hopfield random Gram matrices, and concrete `d = 2, k = 1` / `2 × 2` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`gibbsExpWeight`, `gibbsExpWeight_def`, `gibbsExpWeight_apply`, `gibbsExpWeight_pos`, `gibbsExpWeight_zero`, `gibbsExpWeight_add_const`, `gibbsExpPartition`, `gibbsExpPartition_def`, `gibbsExpPartition_pos`, `gibbsExpPartition_zero`, `gibbsExpPartition_add_const`, `gibbsExpMeasure`, `gibbsExpMeasure_def`, `gibbsExpMeasure_real_apply`, `gibbsExpMeasure_real_singleton`, `gibbsExpMeasure_singleton`, `integral_gibbsExpMeasure`, `gibbsExpMeasure_add_const`, `cond_gibbsExpMeasure_finset`, `nonempty_bernoulliSlice_of_le`, `bernoulliSlicePartition`, `bernoulliSlicePartition_def`, `bernoulliSlicePartition_eq_sum`, `bernoulliSlicePartition_pos`, `bernoulliSliceGibbsMeasure`, `bernoulliSliceGibbsMeasure_def`, `bernoulliSliceGibbsMeasure_real_singleton`, `bernoulliSliceGibbsMeasure_singleton`, `bernoulliSliceGibbsMeasure_add_const`, `boundedBernoulliSlicePartition`, `boundedBernoulliSlicePartition_def`, `boundedBernoulliSlicePartition_eq_sum`, `boundedBernoulliSlicePartition_pos`, `boundedBernoulliSliceGibbsMeasure`, `boundedBernoulliSliceGibbsMeasure_def`, `boundedBernoulliSliceGibbsMeasure_real_singleton`, `boundedBernoulliSliceGibbsMeasure_singleton`, `boundedBernoulliSliceGibbsMeasure_add_const`, `sliceSubsetGibbsMeasure`, `sliceSubsetGibbsMeasure_def` …

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Sherrington & Kirkpatrick 1975](https://doi.org/10.1103/physrevlett.35.1792), *Solvable Model of a Spin-Glass*; [Ginibre 1970](https://doi.org/10.1007/bf01646537), *General formulation of Griffiths' inequalities*; [Chatterjee 2006](https://doi.org/10.1007/s00440-006-0029-y), *Stein’s method for concentration inequalities*


### Mixed Spherical Spin Glasses, Full RSB Concavity, and the Huang–Sellke Threshold

`PaperLib.Probability.StatisticalMechanics.SphericalSpinGlass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SphericalSpinGlass.lean) · 41 public theorems · 12 definitions · 640 lines

Mixed spherical $p$-spin glass Hamiltonians and mixture polynomials $\nu(q) = \sum_{k=2}^d \gamma_k^2 q^k$, their first and second derivatives, the full replica-symmetry-breaking (RSB) concavity condition on $(\nu'')^{-1/2}$, the Chen–Sen ground-state energy integral, and the Huang–Sellke extended variational functional and algorithmic threshold.

**Main declarations**

- `ProbabilityTheory.mixturePoly`, `ProbabilityTheory.mixturePolyDeriv`, `ProbabilityTheory.mixturePolyDeriv2`: the mixture polynomial $\nu(q) = \sum_{k=2}^d \gamma_k^2 q^k$ and its first and second formal derivatives, together with explicit evaluation formulas, nonnegativity, monotonicity, and strict positivity lemmas.
- `ProbabilityTheory.IsFullRSBMixture`: positivity of $\nu''$ and concavity of $(\nu'')^{-1/2}$ on $(0, 1]$.
- `ProbabilityTheory.pureSphericalHamiltonianPoly`, `ProbabilityTheory.mixedSphericalHamiltonianPoly`, `ProbabilityTheory.mixedSphericalHamiltonian`: multivariate polynomial representations and evaluation of pure and mixed spherical $p$-spin Hamiltonians, with degree bounds.
- `ProbabilityTheory.chenSenEnergy`: the Chen–Sen ground-state energy integral $\int_0^q \sqrt{\nu''(t)}\,dt$, with zero value, nonnegativity, and monotonicity.
- `ProbabilityTheory.huangSellkeRelaxedCDF`, `ProbabilityTheory.huangSellkeAdmissible`, `ProbabilityTheory.huangSellkeFunctional`, `ProbabilityTheory.huangSellkeExplicitThreshold`: relaxed cumulative distribution functions, admissible parameter pairs, the Huang–Sellke variational functional, and the explicit algorithmic threshold formula.
- `ProbabilityTheory.huangSellke_q1_eq_zero_of_deriv_eq`, `ProbabilityTheory.huangSellkeExplicitThreshold_zero`: vanishing of the overlap threshold $q_1$ when a higher-order spin term ($k \ge 3$) is present, and coincidence of the explicit threshold at $q_1 = 0$ with the Chen–Sen energy at $q = 1$.
- `ProbabilityTheory.mixturePolyDeriv2_pureThreeSpin`, `ProbabilityTheory.chenSenEnergy_pureThreeSpin_one`, `ProbabilityTheory.chenSenEnergy_pureThreeSpin_one_pos`, `ProbabilityTheory.isFullRSBMixture_mixedTwoFourSpin`, `ProbabilityTheory.mem_huangSellkeAdmissible_mixedTwoFourSpin`: explicit pure $3$-spin and mixed $(2,4)$-spin non-vacuity witnesses.

**Sources**: [Talagrand 2011](https://doi.org/10.1007/978-3-642-22253-5), *Mean Field Models for Spin Glasses*; [Panchenko 2013](https://doi.org/10.1007/978-1-4614-6289-7), *The Sherrington-Kirkpatrick Model*; [Talagrand 2006](https://doi.org/10.1007/s00440-005-0433-8), *Free energy of the spherical mean field model*; [Auffinger & Chen 2014](https://doi.org/10.1007/s00220-014-2254-z), *The Parisi Formula has a Unique Minimizer*; [Guerra 2003](https://doi.org/10.1007/s00220-002-0773-5), *Broken Replica Symmetry Bounds in the Mean Field Spin Glass Model*


### Stochastic Six-Vertex Quadrant Evolution, Sequential Tiling, Height Functions, and Base Cases

`PaperLib.Probability.StatisticalMechanics.StochasticSixVertex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/StochasticSixVertex/Basic.lean) · 110 public theorems · 24 definitions · 1,072 lines

Flags: 2 formalization caveats

Building on `PaperLib.Probability.StatisticalMechanics.StochasticSixVertex.Defs`, this module constructs the full-quadrant deterministic and probabilistic evolution of the inhomogeneous Stochastic Six-Vertex (S6V) and Complemented Stochastic Six-Vertex (CS6V) models:

1. **Quadrant edge occupancies and horizontal complementation**: recursive construction of CS6V and S6V vertical and horizontal edge occupancies (`PaperLib.ProbabilityTheory.cs6vVertEdge`, `PaperLib.ProbabilityTheory.cs6vHorizEdge`, `PaperLib.ProbabilityTheory.cs6vEdges`, `PaperLib.ProbabilityTheory.cs6vEmptyVert`, `PaperLib.ProbabilityTheory.cs6vEmptyHoriz`, `PaperLib.ProbabilityTheory.s6vVertEdge`, `PaperLib.ProbabilityTheory.s6vHorizEdge`, `PaperLib.ProbabilityTheory.s6vStepVert`, `PaperLib.ProbabilityTheory.s6vStepHoriz`), exact pathwise horizontal complementation, rectangle locality, and measurability.
2. **Sequential anti-diagonal tiling and Markov transition law**: explicit anti-diagonal Cantor enumeration `PaperLib.ProbabilityTheory.s6vSeqOrder : ℕ ≃ ℕ × ℕ` (`(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2), ...`), causal dependence of vertex inputs on strictly preceding sites, independence of the current coin from the entire prior history under `PaperLib.ProbabilityTheory.s6vMeasure`, and exact sequential six-vertex transition probabilities.
3. **Height functions, conservation laws, and Lipschitz regularity**: general-boundary CS6V height `PaperLib.ProbabilityTheory.cs6vBdryHeight` with rectangle flux conservation, empty-boundary CS6V height `PaperLib.ProbabilityTheory.cs6vHeight`, step-initial-data S6V height `PaperLib.ProbabilityTheory.s6vHeight`, pathwise identity `s6vHeight ω x y + cs6vHeight ω x y = y`, monotonicity, box locality, measurability, sharp upper/lower bounds, and `ℓ¹` `1`-Lipschitz continuity.
4. **Unconditional degenerate base cases**: deterministic and almost-sure exact evaluations when `b₂ ≡ 1` (`cs6vHeight = 0`, `s6vHeight = y`) and when `b₂ ≡ 0` (`cs6vHeight = min x y`, `s6vHeight = y - min x y` for arbitrary `b₁`).

**Main declarations**

- `PaperLib.ProbabilityTheory.cs6vVertEdge`, `PaperLib.ProbabilityTheory.cs6vHorizEdge`, `PaperLib.ProbabilityTheory.cs6vEdges`, `PaperLib.ProbabilityTheory.cs6vEmptyVert`, `PaperLib.ProbabilityTheory.cs6vEmptyHoriz`, `PaperLib.ProbabilityTheory.s6vStepVert`, `PaperLib.ProbabilityTheory.s6vStepHoriz`: quadrant edge occupancies and horizontal complementation.
- `PaperLib.ProbabilityTheory.s6vSeqOrder`, `PaperLib.ProbabilityTheory.indepFun_s6vSeqHistory_coin`, `PaperLib.ProbabilityTheory.s6vMeasure_real_seq_cs6vStep`, `PaperLib.ProbabilityTheory.s6vMeasure_real_seq_s6vStep`: anti-diagonal sequential tiling bijection, history-coin independence, and sequential Markov tiling laws.
- `PaperLib.ProbabilityTheory.cs6vBdryHeight`, `PaperLib.ProbabilityTheory.cs6vHeight`, `PaperLib.ProbabilityTheory.s6vHeight`, `PaperLib.ProbabilityTheory.s6vHeight_add_cs6vHeight`, `PaperLib.ProbabilityTheory.abs_cs6vHeight_sub_le`, `PaperLib.ProbabilityTheory.abs_s6vHeight_sub_le`: height functions, rectangle conservation, complementation, and `1`-Lipschitz bounds.
- `PaperLib.ProbabilityTheory.ae_cs6vHeight_eq_zero_of_b2_one`, `PaperLib.ProbabilityTheory.ae_s6vHeight_eq_of_b2_one`, `PaperLib.ProbabilityTheory.ae_cs6vHeight_eq_min_of_b2_zero`, `PaperLib.ProbabilityTheory.ae_s6vHeight_eq_sub_min_of_b2_zero`: unconditional base cases at `b₂ ≡ 1` and `b₂ ≡ 0` under standard Lean axioms.

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Bleher & Liechty 2013](https://doi.org/10.1090/crmm/032), *Random Matrices and the Six-Vertex Model*; [Borodin, Corwin & Gorin 2015](https://doi.org/10.1215/00127094-3166843), *Stochastic six-vertex model*; [Gwa & Spohn 1992](https://doi.org/10.1103/physrevlett.68.725), *Six-vertex model, roughened surfaces, and an asymmetric spin Hamiltonian*; [Aggarwal 2016](https://doi.org/10.1007/s11040-016-9235-8), *Convergence of the Stochastic Six-Vertex Model to the ASEP*


### Stochastic Six-Vertex and Complemented Six-Vertex Coin Environments and Vertex Rules

`PaperLib.Probability.StatisticalMechanics.StochasticSixVertex.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/StochasticSixVertex/Defs.lean) · 97 public theorems · 12 definitions · 843 lines

Flags: 1 formalization caveat

This module develops the probability-space and single-vertex combinatorial foundations of the inhomogeneous Stochastic Six-Vertex (S6V) model and Complemented Stochastic Six-Vertex (CS6V) model on the planar quadrant:

1. **Quadrant coin environment and lattice shifts**: `PaperLib.ProbabilityTheory.S6VCoinEnv` indexing two independent Boolean coins at each `0`-indexed lattice site `p = (i, j) : ℕ × ℕ` (representing `(i + 1, j + 1) ∈ ℤ_{≥ 1}²`), together with first-quadrant lattice translations `PaperLib.ProbabilityTheory.s6vShift`.
2. **Clamped Bernoulli coin laws and quadrant product measure**: `PaperLib.ProbabilityTheory.clampUnitProb`, single-coin law `PaperLib.ProbabilityTheory.s6vBernoulliMeasure`, single-site two-coin product law `PaperLib.ProbabilityTheory.s6vSiteMeasure`, full-quadrant product law `PaperLib.ProbabilityTheory.s6vMeasure`, mutual independence, finite-set restriction laws, and shift pushforwards.
3. **Admissible and bi-periodic weight fields**: `PaperLib.ProbabilityTheory.IsS6VWeightField` and `PaperLib.ProbabilityTheory.IsPeriodicS6VWeights`, shift invariance of `s6vMeasure` along period multiples, and `[Nontrivial]` positive and negative witnesses.
4. **Deterministic single-vertex rules and six-vertex transition weights**: `PaperLib.ProbabilityTheory.s6vVertexStep`, `PaperLib.ProbabilityTheory.cs6vVertexStep`, horizontal complementation, single-vertex flux conservation, `PaperLib.ProbabilityTheory.s6vVertexWeight`, `PaperLib.ProbabilityTheory.cs6vVertexWeight`, and exact pushforward probability identities under `PaperLib.ProbabilityTheory.s6vSiteMeasure`.

**Main declarations**

- `PaperLib.ProbabilityTheory.S6VCoinEnv`, `PaperLib.ProbabilityTheory.s6vShift`: quadrant coin environment and translation map.
- `PaperLib.ProbabilityTheory.clampUnitProb`, `PaperLib.ProbabilityTheory.s6vBernoulliMeasure`, `PaperLib.ProbabilityTheory.s6vSiteMeasure`, `PaperLib.ProbabilityTheory.s6vMeasure`: clamped `[0, 1]` parameter, single-coin law, single-site product coin law, and full quadrant product probability measure.
- `PaperLib.ProbabilityTheory.IsS6VWeightField`, `PaperLib.ProbabilityTheory.IsPeriodicS6VWeights`: `[0, 1]`-valued and `(I, J)`-bi-periodic parameter predicates with measure shift invariance.
- `PaperLib.ProbabilityTheory.s6vVertexStep`, `PaperLib.ProbabilityTheory.cs6vVertexStep`, `PaperLib.ProbabilityTheory.s6vVertexWeight`, `PaperLib.ProbabilityTheory.cs6vVertexWeight`: deterministic coin updates, horizontal complementation, single-vertex conservation, and six-vertex transition weights.

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Bleher & Liechty 2013](https://doi.org/10.1090/crmm/032), *Random Matrices and the Six-Vertex Model*; [Borodin, Corwin & Gorin 2015](https://doi.org/10.1215/00127094-3166843), *Stochastic six-vertex model*; [Gwa & Spohn 1992](https://doi.org/10.1103/physrevlett.68.725), *Six-vertex model, roughened surfaces, and an asymmetric spin Hamiltonian*; [Aggarwal 2016](https://doi.org/10.1007/s11040-016-9235-8), *Convergence of the Stochastic Six-Vertex Model to the ASEP*


### Homogeneous Stochastic Six-Vertex Limit Shape and Convergence-in-Probability Transfer

`PaperLib.Probability.StatisticalMechanics.StochasticSixVertex.LimitShape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/StochasticSixVertex/LimitShape.lean) · 24 public theorems · 1 definitions · 547 lines

Flags: 1 formalization caveat

This module formalizes the homogeneous limit shape profile for the step-initial-data stochastic six-vertex (S6V) model, convergence-in-probability to almost-sure limit identification, boundary base cases, and `(1, 1)` sharpness counterexamples.

**Main declarations**

- `PaperLib.ProbabilityTheory.s6vHomogLimitShape`, `PaperLib.ProbabilityTheory.s6vHomogLimitShape_def`, `PaperLib.ProbabilityTheory.s6vHomogLimitShape_nonneg`, `PaperLib.ProbabilityTheory.s6vHomogLimitShape_le_right`, `PaperLib.ProbabilityTheory.max_sub_zero_le_s6vHomogLimitShape`, `PaperLib.ProbabilityTheory.continuousOn_s6vHomogLimitShape`: guarded limit shape profile, `@[simp]` boundary laws, sandwich inequalities, and continuity on `[0, ∞) × [0, ∞)`.
- `PaperLib.ProbabilityTheory.tendsto_ae_s6vHeight_of_tendstoInMeasure`, `PaperLib.ProbabilityTheory.ae_tendsto_s6vHeight_eq_of_tendstoInMeasure`, `PaperLib.ProbabilityTheory.ae_forall_tendsto_s6vHeight_eq_of_tendstoInMeasure`: identification of an almost-sure limit from convergence in probability.
- `PaperLib.ProbabilityTheory.ae_tendsto_s6vHeight_b2_zero`, `PaperLib.ProbabilityTheory.tendstoInMeasure_s6vHeight_b2_zero`, `PaperLib.ProbabilityTheory.ae_tendsto_s6vHeight_homog_b2_zero`, `PaperLib.ProbabilityTheory.tendstoInMeasure_s6vHeight_homog_b2_zero`, `PaperLib.ProbabilityTheory.ae_tendsto_s6vHeight_b2_one`, `PaperLib.ProbabilityTheory.tendstoInMeasure_s6vHeight_b2_one`, `PaperLib.ProbabilityTheory.ae_tendsto_s6vHeight_homog_b2_one_of_b1_lt_one`, `PaperLib.ProbabilityTheory.tendstoInMeasure_s6vHeight_homog_b2_one_of_b1_lt_one`, `PaperLib.ProbabilityTheory.not_ae_tendsto_s6vHeight_homog_one_one`, `PaperLib.ProbabilityTheory.not_tendstoInMeasure_s6vHeight_homog_one_one`: boundary base cases and `(1, 1)` sharpness counterexamples.

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Bleher & Liechty 2013](https://doi.org/10.1090/crmm/032), *Random Matrices and the Six-Vertex Model*; [Borodin, Corwin & Gorin 2015](https://doi.org/10.1215/00127094-3166843), *Stochastic six-vertex model*; [Reshetikhin & Sridhar 2018](https://doi.org/10.1007/s00220-018-3253-2), *Limit Shapes of the Stochastic Six Vertex Model*; [Aggarwal 2019](https://doi.org/10.1007/s00220-019-03643-w), *Limit Shapes and Local Statistics for the Stochastic Six-Vertex Model*; [Gwa & Spohn 1992](https://doi.org/10.1103/physrevlett.68.725), *Six-vertex model, roughened surfaces, and an asymmetric spin Hamiltonian*


### Base Cases, Symmetries, Peierls Bounds, and Sharpness Counterexamples

`PaperLib.Probability.StatisticalMechanics.SubcriticalIsingCoding.BaseCases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SubcriticalIsingCoding/BaseCases.lean) · 25 public theorems · 4 definitions · 1,419 lines

This module establishes unconditional results (under standard Lean axioms) for infinite-volume Ising Dobrushin–Lanford–Ruelle (DLR) measures, finitary factor-of-i.i.d. codings, $+$-cluster percolation, and planar sign-change geodesics on $\mathbb{Z}^d$:

1. **Infinite-temperature ($\beta = 0$) DLR existence, uniqueness, and exact finitary coding**: `PaperLib.ProbabilityTheory.isIsingDLRMeasure_zero_beta`, `PaperLib.ProbabilityTheory.eq_bernoulliHomMeasure_of_isIsingDLRMeasure_zero_beta`, `PaperLib.ProbabilityTheory.existsUnique_isIsingDLRMeasure_zero_beta`, `PaperLib.ProbabilityTheory.zero_le_isingDLRBetaC`, `PaperLib.ProbabilityTheory.not_isIsingDLRMeasure_dirac`, `PaperLib.ProbabilityTheory.exists_zero_beta_site_finitary_coding`, and `PaperLib.ProbabilityTheory.exists_zero_beta_bond_finitary_coding`.
2. **Bipartite spin-flip involution and antiferromagnetic-ferromagnetic DLR duality**: `PaperLib.ProbabilityTheory.bipartiteSpinFlip`, `PaperLib.ProbabilityTheory.bipartiteSpinFlip_involutive`, `PaperLib.ProbabilityTheory.measurable_bipartiteSpinFlip`, and `PaperLib.ProbabilityTheory.isIsingDLRMeasure_map_bipartiteSpinFlip_iff`.
3. **Self-avoiding walk Peierls bound and finiteness $h_c(d, \beta) > -\infty$**: `PaperLib.ProbabilityTheory.measureReal_all_true_le_pow`, `PaperLib.ProbabilityTheory.intPlusPercolationProb_eq_zero_of_cond_le`, `PaperLib.ProbabilityTheory.intPlusPercolationProb_eq_zero_of_neg_field`, and `PaperLib.ProbabilityTheory.isingPlusCriticalField_ge_of_pos_beta`.
4. **Asymptotic decorrelation of finitary factors and sharpness on phase-coexistence mixtures**: `PaperLib.ProbabilityTheory.abs_cov_bool_le_of_finitary_coding`, `PaperLib.ProbabilityTheory.tendsto_cov_bool_axis_zero_of_finitary_coding`, `PaperLib.ProbabilityTheory.isingPhaseCoexistenceMixture`, and `PaperLib.ProbabilityTheory.not_exists_finitary_coding_isingPhaseCoexistenceMixture`.
5. **Planar U-shaped barrier sharpness counterexample for sign-change geodesics**: `PaperLib.ProbabilityTheory.planarDetourConfig` and `PaperLib.ProbabilityTheory.not_satisfiesIntBondGeodesicTail_planarDetourConfig`.

**Main definitions**

- `PaperLib.ProbabilityTheory.fairHalfUnit`: canonical fair Bernoulli parameter $1/2 \in [0, 1]$.
- `PaperLib.ProbabilityTheory.bipartiteSpinFlip`: coordinate-sum parity involution on `(Fin d → ℤ) → Bool`.
- `PaperLib.ProbabilityTheory.isingPhaseCoexistenceMixture`: symmetric translation-invariant mixture $\frac{1}{2} \delta_{\mathbf{true}} + \frac{1}{2} \delta_{\mathbf{false}}$.
- `PaperLib.ProbabilityTheory.planarDetourConfig`: U-shaped planar $+$-spin barrier configuration on $\mathbb{Z}^2$.

**Main results**

- `PaperLib.ProbabilityTheory.fairHalfUnit_def`, `PaperLib.ProbabilityTheory.coe_fairHalfUnit`, `PaperLib.ProbabilityTheory.isIsingDLRMeasure_zero_beta`, `PaperLib.ProbabilityTheory.eq_bernoulliHomMeasure_of_isIsingDLRMeasure_zero_beta`, `PaperLib.ProbabilityTheory.existsUnique_isIsingDLRMeasure_zero_beta`, `PaperLib.ProbabilityTheory.zero_le_isingDLRBetaC`, `PaperLib.ProbabilityTheory.not_isIsingDLRMeasure_dirac`, `PaperLib.ProbabilityTheory.exists_zero_beta_site_finitary_coding`, `PaperLib.ProbabilityTheory.exists_zero_beta_bond_finitary_coding`.
- `PaperLib.ProbabilityTheory.bipartiteSpinFlip_def`, `PaperLib.ProbabilityTheory.bipartiteSpinFlip_involutive`, `PaperLib.ProbabilityTheory.bipartiteSpinFlip_bipartiteSpinFlip`, `PaperLib.ProbabilityTheory.measurable_bipartiteSpinFlip`, `PaperLib.ProbabilityTheory.isIsingDLRMeasure_map_bipartiteSpinFlip_iff`.
- `PaperLib.ProbabilityTheory.measureReal_all_true_le_pow`, `PaperLib.ProbabilityTheory.intPlusPercolationProb_eq_zero_of_cond_le`, `PaperLib.ProbabilityTheory.intPlusPercolationProb_eq_zero_of_neg_field`, `PaperLib.ProbabilityTheory.isingPlusCriticalField_ge_of_pos_beta`.
- `PaperLib.ProbabilityTheory.abs_cov_bool_le_of_finitary_coding`, `PaperLib.ProbabilityTheory.tendsto_cov_bool_axis_zero_of_finitary_coding`, `PaperLib.ProbabilityTheory.isingPhaseCoexistenceMixture_def`, `PaperLib.ProbabilityTheory.instIsProbabilityMeasureIsingPhaseCoexistenceMixture`, `PaperLib.ProbabilityTheory.isLatticeSiteTransInvariant_isingPhaseCoexistenceMixture`, `PaperLib.ProbabilityTheory.not_exists_finitary_coding_isingPhaseCoexistenceMixture`.
- `PaperLib.ProbabilityTheory.planarDetourConfig_def`, `PaperLib.ProbabilityTheory.not_satisfiesIntBondGeodesicTail_planarDetourConfig`.

**Sources**: [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Grimmett 1999](https://doi.org/10.1007/978-3-662-03981-6), *Percolation*; [Peierls 1936](https://doi.org/10.1017/s0305004100019174), *On Ising's model of ferromagnetism*; [van den Berg & Steif 1999](https://doi.org/10.1214/aop/1022677456), *On the Existence and Nonexistence of Finitary Codings for a Class of Random Fields*; [Higuchi 1993](https://doi.org/10.1007/bf01199310), *Coexistence of infinite (*)-clusters II. Ising percolation in two dimensions*


### Infinite-Volume Ising DLR Specifications, Finitary Coding Conditions, and Sign-Change Geodesics

`PaperLib.Probability.StatisticalMechanics.SubcriticalIsingCoding.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SubcriticalIsingCoding/Defs.lean) · 61 public theorems · 24 definitions · 795 lines

Flags: 2 formalization caveats

This module establishes the foundational definitions and structural APIs for infinite-volume ferromagnetic Ising Dobrushin–Lanford–Ruelle (DLR) Gibbs measures on locally finite simple graphs, finitary factor-of-i.i.d. codings of site and bond random fields on $\mathbb{Z}^d$, and $+$-cluster percolation together with planar sign-change first-passage geodesics:

1. **Infinite-volume Ising single-site DLR specifications and critical $\beta_c(G)$**: `PaperLib.ProbabilityTheory.isingGraphNeighborSum`, `PaperLib.ProbabilityTheory.isingGraphCondProb`, `PaperLib.ProbabilityTheory.spinComplementMeasurableSpace`, `PaperLib.ProbabilityTheory.IsIsingDLRMeasure`, and the `EReal`-valued DLR uniqueness critical inverse temperature `PaperLib.ProbabilityTheory.isingDLRBetaC`.
2. **Finitary factor-of-i.i.d. determination, cone disjointness, and translation invariance**: `PaperLib.ProbabilityTheory.DeterminesOnFinset`, `PaperLib.ProbabilityTheory.DeterminesOnFinset.eq_of_eqOn`, `PaperLib.ProbabilityTheory.exploredPrefix`, `PaperLib.ProbabilityTheory.SatisfiesStretchedExpLookback`, `PaperLib.ProbabilityTheory.intBondEndpointSum`, `PaperLib.ProbabilityTheory.intBondDist`, `PaperLib.ProbabilityTheory.SatisfiesSiteConeDisjoint`, `PaperLib.ProbabilityTheory.SatisfiesBondConeDisjoint`, `PaperLib.ProbabilityTheory.IsLatticeSiteTransInvariant`, and `PaperLib.ProbabilityTheory.IsLatticeBondTransInvariant`.
3. **Plus-cluster percolation, critical external field $h_c(d, \beta)$, and sign-change geodesics**: `PaperLib.ProbabilityTheory.intPlusCluster`, `PaperLib.ProbabilityTheory.mem_intPlusCluster_self`, `PaperLib.ProbabilityTheory.mem_intPlusCluster_of_walk`, `PaperLib.ProbabilityTheory.InInfiniteIntPlusCluster`, `PaperLib.ProbabilityTheory.intPlusPercolationProb`, `PaperLib.ProbabilityTheory.isingPlusCriticalField`, `PaperLib.ProbabilityTheory.isingSignChangeWeight`, `PaperLib.ProbabilityTheory.isingSignChangeEdgeWeight`, `PaperLib.ProbabilityTheory.intWalkBondPassageTime`, `PaperLib.ProbabilityTheory.intBondPassageTime`, `PaperLib.ProbabilityTheory.IsIntBondGeodesic`, and `PaperLib.ProbabilityTheory.SatisfiesIntBondGeodesicTail`.

**Main definitions**

- `PaperLib.ProbabilityTheory.isingGraphNeighborSum`, `PaperLib.ProbabilityTheory.isingGraphCondProb`, `PaperLib.ProbabilityTheory.spinComplementMeasurableSpace`, `PaperLib.ProbabilityTheory.IsIsingDLRMeasure`, `PaperLib.ProbabilityTheory.isingDLRBetaC`.
- `PaperLib.ProbabilityTheory.DeterminesOnFinset`, `PaperLib.ProbabilityTheory.exploredPrefix`, `PaperLib.ProbabilityTheory.SatisfiesStretchedExpLookback`, `PaperLib.ProbabilityTheory.intBondEndpointSum`, `PaperLib.ProbabilityTheory.intBondDist`, `PaperLib.ProbabilityTheory.SatisfiesSiteConeDisjoint`, `PaperLib.ProbabilityTheory.SatisfiesBondConeDisjoint`, `PaperLib.ProbabilityTheory.IsLatticeSiteTransInvariant`, `PaperLib.ProbabilityTheory.IsLatticeBondTransInvariant`.
- `PaperLib.ProbabilityTheory.intPlusCluster`, `PaperLib.ProbabilityTheory.InInfiniteIntPlusCluster`, `PaperLib.ProbabilityTheory.intPlusPercolationProb`, `PaperLib.ProbabilityTheory.isingPlusCriticalField`, `PaperLib.ProbabilityTheory.isingSignChangeWeight`, `PaperLib.ProbabilityTheory.isingSignChangeEdgeWeight`, `PaperLib.ProbabilityTheory.intWalkBondPassageTime`, `PaperLib.ProbabilityTheory.intBondPassageTime`, `PaperLib.ProbabilityTheory.IsIntBondGeodesic`, `PaperLib.ProbabilityTheory.SatisfiesIntBondGeodesicTail`.

**Main results**

- `PaperLib.ProbabilityTheory.instLocallyFiniteLineGraph`, `PaperLib.ProbabilityTheory.isingGraphCondProb_pos`, `PaperLib.ProbabilityTheory.isingGraphCondProb_true_add_false`, `PaperLib.ProbabilityTheory.isingGraphCondProb_zero_beta`, `PaperLib.ProbabilityTheory.isingGraphCondProb_congr`, `PaperLib.ProbabilityTheory.measurable_isingGraphCondProb`, `PaperLib.ProbabilityTheory.isIsingDLRMeasure_unique_of_lt_isingDLRBetaC`.
- `PaperLib.ProbabilityTheory.DeterminesOnFinset.eq_of_eqOn`, `PaperLib.ProbabilityTheory.measurableSet_determinesOnFinset`.
- `PaperLib.ProbabilityTheory.mem_intPlusCluster_self`, `PaperLib.ProbabilityTheory.mem_intPlusCluster_of_walk`, `PaperLib.ProbabilityTheory.inInfiniteIntPlusCluster_iff_forall_exists_intL1Dist_ge`, `PaperLib.ProbabilityTheory.measurableSet_inInfiniteIntPlusCluster`, `PaperLib.ProbabilityTheory.intPlusPercolationProb_eq_zero_of_lt_isingPlusCriticalField`.

**Sources**: [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [van den Berg & Steif 1999](https://doi.org/10.1214/aop/1022677456), *On the Existence and Nonexistence of Finitary Codings for a Class of Random Fields*; [Higuchi 1993](https://doi.org/10.1007/bf01199310), *Coexistence of infinite (*)-clusters II. Ising percolation in two dimensions*


### Periodic Graph Ising DLR Existence and Subcritical Finitary Coding

`PaperLib.Probability.StatisticalMechanics.SubcriticalIsingCoding.PeriodicIsing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SubcriticalIsingCoding/PeriodicIsing.lean) · 12 public theorems · 6 definitions · 853 lines

Flags: **1 megatheorem** (stated, not proved)

This module unifies infinite-volume ferromagnetic Ising phase transitions and subcritical finitary factor-of-i.i.d. codings on connected locally finite $\mathbb{Z}^d$-periodic simple graphs ($d \ge 2$), covering both the nearest-neighbor integer lattice $\mathbb{G}_d$ and its line graph $L(\mathbb{G}_d)$ as canonical instances:

1. **Periodic lattice graph actions and graph-distance cone disjointness**: `PaperLib.ProbabilityTheory.PeriodicGraphAction`, `PaperLib.ProbabilityTheory.SatisfiesGraphConeDisjoint`, and `PaperLib.ProbabilityTheory.IsActionTransInvariant`.
2. **Unconditional infinite-volume Ising DLR existence (standard Lean axioms)**: `PaperLib.ProbabilityTheory.exists_isIsingDLRMeasure` on every countable locally finite simple graph for all $\beta, h \in \mathbb{R}$, proved via weak-$*$ compactness from `PaperLib.Probability.StatisticalMechanics.IsingSpecification`.
3. **Canonical periodic actions on $\mathbb{G}_d$ and $L(\mathbb{G}_d)$ (standard Lean axioms)**: `PaperLib.ProbabilityTheory.intLatticePeriodicAction`, `PaperLib.ProbabilityTheory.intLatticeLineGraphPeriodicAction`, `PaperLib.ProbabilityTheory.connected_intLatticeGraph_lineGraph`, and `PaperLib.ProbabilityTheory.intBondDist_le_two_mul_lineGraph_dist`.
4. **Published periodic-graph Ising phase-transition and subcritical finitary coding pillar**: `PaperLib.ProbabilityTheory.subcritical_periodic_ising_finitary_coding`.
5. **Infinite-temperature base case and hypothesis-sharpness witnesses (standard Lean axioms)**: `PaperLib.ProbabilityTheory.exists_zero_beta_periodic_finitary_coding`, `PaperLib.ProbabilityTheory.isingDLRBetaC_bot_eq_top`, `PaperLib.ProbabilityTheory.not_periodic_betaC_lt_top_of_disconnected`, and `PaperLib.ProbabilityTheory.not_periodic_betaC_lt_top_dim_zero`.

**Megatheorems (literature results taken as axioms)**

- `subcritical_periodic_ising_finitary_coding` — Periodic Graph Ising Phase Transition and Subcritical Finitary Coding [Peierls 1936; Martinelli & Olivieri 1994; van den Berg & Steif 1999; Ding, Song & Sun 2023]

**Main definitions**

- `PaperLib.ProbabilityTheory.PeriodicGraphAction`: free cocompact $\mathbb{Z}^d$-action by graph automorphisms on a simple graph $G$.
- `PaperLib.ProbabilityTheory.SatisfiesGraphConeDisjoint`: linear cone disjointness with respect to graph distance $d_G$.
- `PaperLib.ProbabilityTheory.IsActionTransInvariant`: invariance of a random field under a `PeriodicGraphAction`.
- `PaperLib.ProbabilityTheory.intLatticePeriodicAction`: canonical $\mathbb{Z}^d$-action on $\mathbb{G}_d$.
- `PaperLib.ProbabilityTheory.intLatticeLineGraphPeriodicAction`: canonical $\mathbb{Z}^d$-action on $L(\mathbb{G}_d)$.

**Main results**

- `PaperLib.ProbabilityTheory.exists_isIsingDLRMeasure` (standard Lean axioms).
- `PaperLib.ProbabilityTheory.connected_intLatticeGraph_lineGraph`, `PaperLib.ProbabilityTheory.intBondDist_le_two_mul_lineGraph_dist` (standard Lean axioms).
- `PaperLib.ProbabilityTheory.subcritical_periodic_ising_finitary_coding` (published megatheorem).
- `PaperLib.ProbabilityTheory.exists_zero_beta_periodic_finitary_coding`, `PaperLib.ProbabilityTheory.isingDLRBetaC_bot_eq_top`, `PaperLib.ProbabilityTheory.not_periodic_betaC_lt_top_of_disconnected`, `PaperLib.ProbabilityTheory.not_periodic_betaC_lt_top_dim_zero` (standard Lean axioms).

**Sources**: [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Peierls 1936](https://doi.org/10.1017/s0305004100019174), *On Ising's model of ferromagnetism*; [Martinelli & Olivieri 1994](https://doi.org/10.1007/bf02101929), *Approach to equilibrium of Glauber dynamics in the one phase region. I. The attractive case*; [van den Berg & Steif 1999](https://doi.org/10.1214/aop/1022677456), *On the Existence and Nonexistence of Finitary Codings for a Class of Random Fields*; [Ding, Song & Sun 2023](https://doi.org/10.1007/s00440-022-01132-1), *A new correlation inequality for Ising models with external fields*


### Published Pillars: Subcritical Ising Finitary Coding and Planar Sign-Change Geodesics

`PaperLib.Probability.StatisticalMechanics.SubcriticalIsingCoding.Pillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SubcriticalIsingCoding/Pillars.lean) · 25 public theorems · 5 definitions · 1,427 lines

Flags: **1 megatheorem** (stated, not proved) · 14 results depend on megatheorems

This module derives the site and bond subcritical Ising finitary-coding theorems on $\mathbb{Z}^d$ and its line graph $L(\mathbb{Z}^d)$ as `@[megatheorem_corollary]` consequences of the general periodic-graph Ising megatheorem `PaperLib.ProbabilityTheory.subcritical_periodic_ising_finitary_coding` together with unconditional infinite-volume Ising DLR existence (`PaperLib.ProbabilityTheory.exists_isIsingDLRMeasure`), states the planar Higuchi–Zhang sign-change geodesic megatheorem, derives downstream corollaries, and establishes unconditional (standard-Lean-axioms) DLR existence-uniqueness, one-dimensional base cases, and planar sharpness witnesses:

1. **Subcritical site Ising finiteness, zero-field phase coexistence, and finitary coding** (`@[megatheorem_corollary]`): `PaperLib.ProbabilityTheory.subcritical_site_ising_finitary_coding` (derived from `subcritical_periodic_ising_finitary_coding` on `intLatticePeriodicAction d` and `exists_isIsingDLRMeasure`).
2. **Subcritical bond Ising finiteness and finitary coding on $L(\mathbb{Z}^d)$** (`@[megatheorem_corollary]`): `PaperLib.ProbabilityTheory.subcritical_bond_ising_finitary_coding` (derived from `subcritical_periodic_ising_finitary_coding` on `intLatticeLineGraphPeriodicAction d`, `intBondDist_le_two_mul_lineGraph_dist`, and `exists_isIsingDLRMeasure`).
3. **Planar critical external field positivity and sign-change geodesic tails** (`megatheorem`): `PaperLib.ProbabilityTheory.higuchi_zhang_planar_sign_change_geodesic` (Higuchi 1993a, 1993b; Higuchi & Zhang 2000).
4. **Corollaries (`@[megatheorem_corollary]`, in `PaperLib.ProbabilityTheory`)**:
- Subcritical site/bond critical finiteness, finitary coding, translation invariance, and asymptotic decorrelation along coordinate axes: `isingDLRBetaC_site_lt_top`, `isingDLRBetaC_bond_lt_top`, `exists_site_finitary_coding_of_isIsingDLRMeasure_lt_betaC`, `isLatticeSiteTransInvariant_of_isIsingDLRMeasure_lt_betaC`, `tendsto_cov_bool_axis_zero_of_isIsingDLRMeasure_lt_betaC`, `exists_bond_finitary_coding_of_isIsingDLRMeasure_lt_betaC`.
- Unconditional negative-$\beta$ zero-field phase multiplicity refuting omission of $0 \le \beta$ in subcritical DLR uniqueness: `exists_neg_beta_lt_betaC_zero_field_nonunique`.
- Planar non-percolation and exponential linear-length sign-change geodesic tails for $|h| < h_c(2, \beta)$ and $h = 0$: `zero_lt_isingPlusCriticalField_two`, `intPlusPercolationProb_zero_field_eq_zero_two`, `satisfiesIntBondGeodesicTail_zero_field_two`, `satisfiesIntBondGeodesicTail_of_abs_lt_isingPlusCriticalField_two`, `exists_pos_field_intPlusPercolationProb_eq_zero_and_geodesicTail_two`.
5. **Unconditional theorems, base cases, and sharpness witnesses (standard Lean axioms)**:
- Site and bond DLR measure existence and subcritical uniqueness: `exists_isIsingDLRMeasure_site_of_lt_betaC`, `existsUnique_isIsingDLRMeasure_site_of_lt_betaC`, `exists_isIsingDLRMeasure_bond_of_lt_betaC`, `existsUnique_isIsingDLRMeasure_bond_of_lt_betaC`.
- General $|h| < h_c(2, \beta)$ non-percolation, one-dimensional non-percolation $h_c(1, \beta) = \top > 0$, and universal linear-length sign-change geodesics on $\mathbb{Z}$: `intPlusPercolationProb_eq_zero_of_abs_lt_isingPlusCriticalField_two`, `isingPlusCriticalField_one_eq_top`, `zero_lt_isingPlusCriticalField_one`, `satisfiesIntBondGeodesicTail_one`.
- Planar phase-coexistence mixture, checkerboard nontrivial geodesic witness, and escalating U-shaped detour sharpness witness: `satisfiesIntBondGeodesicTail_isingPhaseCoexistenceMixture`, `exists_nonconstant_dirac_satisfiesIntBondGeodesicTail_two`, `exists_measure_not_exists_satisfiesIntBondGeodesicTail_two`.

**Megatheorems (literature results taken as axioms)**

- `higuchi_zhang_planar_sign_change_geodesic` — Higuchi Critical Field Positivity and Higuchi–Zhang Planar Sign-Change Geodesics [Higuchi 1993; Higuchi & Zhang 2000]

**Main results**

- Megatheorem: `PaperLib.ProbabilityTheory.higuchi_zhang_planar_sign_change_geodesic`.
- Corollaries (`@[megatheorem_corollary]`): `PaperLib.ProbabilityTheory.subcritical_site_ising_finitary_coding`, `PaperLib.ProbabilityTheory.subcritical_bond_ising_finitary_coding`, `PaperLib.ProbabilityTheory.isingDLRBetaC_site_lt_top`, `PaperLib.ProbabilityTheory.isingDLRBetaC_bond_lt_top`, `PaperLib.ProbabilityTheory.exists_site_finitary_coding_of_isIsingDLRMeasure_lt_betaC`, `PaperLib.ProbabilityTheory.isLatticeSiteTransInvariant_of_isIsingDLRMeasure_lt_betaC`, `PaperLib.ProbabilityTheory.tendsto_cov_bool_axis_zero_of_isIsingDLRMeasure_lt_betaC`, `PaperLib.ProbabilityTheory.exists_bond_finitary_coding_of_isIsingDLRMeasure_lt_betaC`, `PaperLib.ProbabilityTheory.exists_neg_beta_lt_betaC_zero_field_nonunique`, `PaperLib.ProbabilityTheory.zero_lt_isingPlusCriticalField_two`, `PaperLib.ProbabilityTheory.intPlusPercolationProb_zero_field_eq_zero_two`, `PaperLib.ProbabilityTheory.satisfiesIntBondGeodesicTail_zero_field_two`, `PaperLib.ProbabilityTheory.satisfiesIntBondGeodesicTail_of_abs_lt_isingPlusCriticalField_two`, `PaperLib.ProbabilityTheory.exists_pos_field_intPlusPercolationProb_eq_zero_and_geodesicTail_two`.
- Unconditional theorems and witnesses (standard Lean axioms): `PaperLib.ProbabilityTheory.exists_isIsingDLRMeasure_site_of_lt_betaC`, `PaperLib.ProbabilityTheory.existsUnique_isIsingDLRMeasure_site_of_lt_betaC`, `PaperLib.ProbabilityTheory.exists_isIsingDLRMeasure_bond_of_lt_betaC`, `PaperLib.ProbabilityTheory.existsUnique_isIsingDLRMeasure_bond_of_lt_betaC`, `PaperLib.ProbabilityTheory.intPlusPercolationProb_eq_zero_of_abs_lt_isingPlusCriticalField_two`, `PaperLib.ProbabilityTheory.isingPlusCriticalField_one_eq_top`, `PaperLib.ProbabilityTheory.zero_lt_isingPlusCriticalField_one`, `PaperLib.ProbabilityTheory.satisfiesIntBondGeodesicTail_one`, `PaperLib.ProbabilityTheory.satisfiesIntBondGeodesicTail_isingPhaseCoexistenceMixture`, `PaperLib.ProbabilityTheory.exists_nonconstant_dirac_satisfiesIntBondGeodesicTail_two`, `PaperLib.ProbabilityTheory.exists_measure_not_exists_satisfiesIntBondGeodesicTail_two`.

**Sources**: [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Peierls 1936](https://doi.org/10.1017/s0305004100019174), *On Ising's model of ferromagnetism*; [Martinelli & Olivieri 1994](https://doi.org/10.1007/bf02101929), *Approach to equilibrium of Glauber dynamics in the one phase region. I. The attractive case*; [van den Berg & Steif 1999](https://doi.org/10.1214/aop/1022677456), *On the Existence and Nonexistence of Finitary Codings for a Class of Random Fields*; [Ding, Song & Sun 2023](https://doi.org/10.1007/s00440-022-01132-1), *A new correlation inequality for Ising models with external fields*; [Higuchi 1993](https://doi.org/10.1007/bf01199310), *Coexistence of infinite (*)-clusters II. Ising percolation in two dimensions*; [Higuchi & Zhang 2000](https://doi.org/10.1214/aop/1019160122), *On the speed of convergence for two-dimensional first passage Ising percolation*


### Supercritical Lattice Random-Cluster Surface Connectivity and Collapsed-Box Mixing

`PaperLib.Probability.StatisticalMechanics.SupercriticalFK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/SupercriticalFK.lean) · 30 public theorems · 15 definitions · 970 lines

Finite-volume nearest-neighbor subgraphs of $\mathbb{Z}^d$ (`Fin d → ℤ`), edge-weighted Fortuin–Kasteleyn ($q = 2$) surface-order box-to-box connectivity, collapsed-core vertex quotients of $\ell_\infty$ boxes, and collapsed-box weak-weak mixing for the ferromagnetic Ising model.

**Main declarations**

- `ProbabilityTheory.latticeSubgraphEdges`, `ProbabilityTheory.latticeSubgraphEnds`, `ProbabilityTheory.multiOpenGraph_latticeSubgraphEnds_true_adj`: finite-volume nearest-neighbor edge sets and endpoint maps on subsets of $\mathbb{Z}^d$.
- `ProbabilityTheory.latticeSetsConnected`, `ProbabilityTheory.latticeSetsConnected_mono`: open-cluster connectivity between subsets of $\mathbb{Z}^d$ and monotonicity as an upper event.
- `ProbabilityTheory.weightedFKMeasure_real_const_bool`: Dirac-mass evaluation of the weighted Fortuin–Kasteleyn measure at constant edge parameters $p \equiv 0$ or $p \equiv 1$.
- `ProbabilityTheory.HasLatticeFKSurfaceConnectivity`, `ProbabilityTheory.HasLatticeFKSurfaceConnectivity.mono`, `ProbabilityTheory.hasLatticeFKSurfaceConnectivity_one`, `ProbabilityTheory.not_hasLatticeFKSurfaceConnectivity_zero`: surface-order FK connectivity predicate, Holley/FKG monotonicity in $p \in [0, 1]$, unconditional truth at $p = 1$, and sharp refutation at $p = 0$ for $d \ge 1$.
- `ProbabilityTheory.latticeHalfCore`, `ProbabilityTheory.LatticeCollapsedVert`, `ProbabilityTheory.latticeCollapseVert`, `ProbabilityTheory.latticeCollapsedEnds`: collapsed-core quotient multigraph of the $\ell_\infty$ box $B^\infty_n(0) \subseteq \mathbb{Z}^d$.
- `ProbabilityTheory.multigraphIsingExpect_path_with_loops`: exact endpoint spin correlation $\tanh(\beta)^m$ on a 1D Ising path of length $m$ with arbitrary self-loops.
- `ProbabilityTheory.HasLatticeCollapsedWeakMixing`, `ProbabilityTheory.hasLatticeCollapsedWeakMixing_zero`, `ProbabilityTheory.not_hasLatticeCollapsedWeakMixing_one_of_pos`: collapsed-box weak-weak mixing predicate, unconditional truth at $\beta = 0$, and sharp refutation in dimension $d = 1$ for every $\beta > 0$ via exact 1D path correlations.

**Sources**: [Grimmett 2004](https://doi.org/10.1007/978-3-540-32891-9), *The Random-Cluster Model*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Fortuin & Kasteleyn 1972](https://doi.org/10.1016/0031-8914(72)90045-6), *On the random-cluster model*; [Edwards & Sokal 1988](https://doi.org/10.1103/physrevd.38.2009), *Generalization of the Fortuin-Kasteleyn-Swendsen-Wang representation and Monte Carlo algorithm*; [Fortuin, Kasteleyn & Ginibre 1971](https://doi.org/10.1007/bf01651330), *Correlation inequalities on some partially ordered sets*


### Exact Zero-Field Ising Correlations and Precision Matrices on Finite Trees

`PaperLib.Probability.StatisticalMechanics.TreeIsing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/TreeIsing.lean) · 25 public theorems · 8 definitions · 1,430 lines

Exact finite-volume statistical mechanics of zero-field Ising models supported on finite graphs and trees `G : SimpleGraph V`:

1. **Graph-supported Ising couplings and zero-field covariance**: `ProbabilityTheory.graphCouplingMatrix` embeds a pairwise interaction kernel `θ : V → V → ℝ` along the edges of `G : SimpleGraph V`, with zero-field spin expectation vanishing (`ProbabilityTheory.isingExpect_singleton_zero`) and positive-definite single-site spin covariance matrix (`ProbabilityTheory.posDef_isingSpinCovMatrix`).
2. **Leaf-peeling factorization and exact tree two-point correlations**: By induction on `Fintype.card V` peeling degree-one leaves on finite trees `G.IsTree`, `ProbabilityTheory.isingPartition_graphCouplingMatrix_eq_prod_cosh` evaluates the partition function $Z_G(\theta) = 2^{|V|} \prod_{e \in E(G)} \cosh(\theta_e)$, `ProbabilityTheory.isingExpect_mul_graphCouplingMatrix_eq_prod_tanh` establishes the exact path-product correlation $\langle \sigma_r \sigma_t \rangle = \prod_{e \in p} \tanh(\theta_e)$ along the unique path $p$ between $r$ and $t$, and `ProbabilityTheory.isingExpect_mul_graphCouplingMatrix_const` specializes to $\langle \sigma_r \sigma_t \rangle = \tanh(\theta_0)^{\mathrm{dist}_G(r, t)}$ for uniform couplings $\theta_0$.
3. **Exact tree inverse covariance (precision) matrix and Schur complement identity**: `ProbabilityTheory.treePrecisionMatrix` defines the Bethe precision matrix $P \in \mathbb{R}^{V \times V}$, `ProbabilityTheory.isingSpinCovMatrix_mul_treePrecisionMatrix` proves $C P = I$ on every finite tree, and `ProbabilityTheory.treeCovariance_submatrix_mulVec_rescaled` deduces the exact neighborhood regression identity relating the principal covariance submatrix on $V \setminus \{r\}$ and `ProbabilityTheory.treeRescaledParam` to the covariance column $C_{\cdot, r}$.
4. **Concrete finite-tree and non-tree cycle examples**: `ProbabilityTheory.fin4StarGraph` provides a concrete 4-vertex tree example verifying exact $\tanh$-power correlations and $C P = I$, while `⊤ : SimpleGraph (Fin 4)` ($K_4$) gives a concrete 3-regular non-tree counterexample where the tree correlation formula fails.

**Main declarations**

- `ProbabilityTheory.graphCouplingMatrix`, `ProbabilityTheory.graphCouplingMatrix_def`, `ProbabilityTheory.graphCouplingMatrix_symm`, `ProbabilityTheory.graphCouplingMatrix_diag`.
- `ProbabilityTheory.isingExpect_singleton_zero`, `ProbabilityTheory.isingSpinCov_singleton_zero_eq`, `ProbabilityTheory.isingSpinCovMatrix`, `ProbabilityTheory.posDef_isingSpinCovMatrix`.
- `ProbabilityTheory.isingPartition_graphCouplingMatrix_eq_prod_cosh`, `ProbabilityTheory.isingExpect_mul_graphCouplingMatrix_eq_prod_tanh`, `ProbabilityTheory.isingExpect_mul_graphCouplingMatrix_const`.
- `ProbabilityTheory.treePrecisionMatrix`, `ProbabilityTheory.treePrecisionMatrix_symm`, `ProbabilityTheory.isingSpinCovMatrix_mul_treePrecisionMatrix`, `ProbabilityTheory.treeRescaledParam`, `ProbabilityTheory.treeCovariance_submatrix_mulVec_rescaled`.
- `ProbabilityTheory.fin4StarGraph`, `ProbabilityTheory.isTree_fin4StarGraph`, `ProbabilityTheory.fin4StarGraph_cov_mul_precision`, `ProbabilityTheory.completeFour_isingExpect_ne_tanh`.

**Sources**: [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Dobruschin 1968](https://doi.org/10.1137/1113026), *The Description of a Random Field by Means of Conditional Probabilities and Conditions of Its Regularity*; [Ginibre 1970](https://doi.org/10.1007/bf01646537), *General formulation of Griffiths' inequalities*


### `GL(N, ℂ)`-Twisted Kasteleyn Matrices and Gauge Covariance

`PaperLib.Probability.StatisticalMechanics.TwistedKasteleyn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/TwistedKasteleyn.lean) · 53 public theorems · 6 definitions · 644 lines

Finite bipartite Kasteleyn operators twisted by a `GL(N, ℂ)`-valued connection, block-diagonal gauge matrices, full-matrix gauge conjugation and determinant invariance, half-determinant gauge covariance (including elementary single-vertex gauges, `SL(N, ℂ)` invariance, and `U(N)` modulus invariance), a bridge from `SimpleGraph.GroupConnection`, and a reduction to scalar Hadamard-twisted determinants for `N = 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`gaugeBlockDiag`, `gaugeBlockDiag_def`, `gaugeBlockDiag_apply`, `gaugeBlockDiag_eq_submatrix_blockDiagonal`, `gaugeBlockDiag_one`, `gaugeBlockDiag_mul`, `gaugeBlockDiag_det`, `twistedKasteleynBW`, `twistedKasteleynBW_def`, `twistedKasteleynBW_apply`, `twistedKasteleynWB`, `twistedKasteleynWB_def`, `twistedKasteleynWB_apply`, `twistedKasteleynFull`, `twistedKasteleynFull_def`, `twistedKasteleynFull_apply_inl_inl`, `twistedKasteleynFull_apply_inl_inr`, `twistedKasteleynFull_apply_inr_inl`, `twistedKasteleynFull_apply_inr_inr`, `twistedKasteleynFull_eq_submatrix_fromBlocks`, `gaugeTransformBipartite`, `gaugeTransformBipartite_def`, `gaugeTransformBipartite_apply`, `gaugeTransformBipartite_one`, `gaugeTransformBipartite_inv`, `twistedKasteleynBW_gaugeTransform`, `twistedKasteleynWB_gaugeTransform`, `twistedKasteleynFull_gaugeTransform`, `det_twistedKasteleynFull_gaugeTransform`, `twistedKasteleynBW_elementaryBlack_apply`, `twistedKasteleynWB_elementaryBlack_apply`, `twistedKasteleynBW_elementaryWhite_apply`, `twistedKasteleynWB_elementaryWhite_apply`, `det_twistedKasteleynBW_gaugeTransform`, `det_twistedKasteleynWB_gaugeTransform`, `det_twistedKasteleynBW_gaugeTransform_of_det_eq_one`, `det_twistedKasteleynWB_gaugeTransform_of_det_eq_one`, `norm_det_of_mem_unitaryGroup`, `norm_det_twistedKasteleynBW_gaugeTransform_of_unitary`, `norm_det_twistedKasteleynWB_gaugeTransform_of_unitary` …

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Kenyon 2011](https://doi.org/10.1214/10-aop596), *Spanning forests and the vector bundle Laplacian*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*


### Urban Renewal (Spider Move) and Unique Local Coupling for Finite Dimer Models

`PaperLib.Probability.StatisticalMechanics.UrbanRenewal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/UrbanRenewal.lean) · 44 public theorems · 29 definitions · 1,479 lines

This module proves the urban renewal (spider / square move) transformation and its unique external-edge-preserving local Markov coupling for finite weighted dimer models under standard Lean axioms:

1. **Graphs and weights**: for a graph `G₀` and a `SimpleGraph.SpiderSite` `(A, B, C, D)` lacking direct diamond edges in `G₀`, we construct `SimpleGraph.spiderExpandedGraph` on `V ⊕ Fin 4` with weights `ProbabilityTheory.spiderExpandedWeight` (`ν`, unit legs, inner diamond `(w, x, y, z)`) and `SimpleGraph.spiderContractedGraph` on `V` with weights `ProbabilityTheory.spiderContractedWeight` (`ν` and `(z/Δ, y/Δ, x/Δ, w/Δ)`, `Δ = w * z + x * y`).
2. **Partition function identity**: for `Δ ≠ 0`, `Z(G) = (w * z + x * y) * Z(G')` (`ProbabilityTheory.dimerPartitionFn_spiderExpanded`).
3. **Unique local coupling**: `ProbabilityTheory.spiderCouplingKernel` is nonnegative for `w, x, y, z ≥ 0`, `Δ > 0` (`ProbabilityTheory.spiderCouplingKernel_nonneg`) and row-stochastic for `Δ ≠ 0` (`ProbabilityTheory.sum_spiderCouplingKernel_eq_one`). It induces `ProbabilityTheory.spiderCoupling`, which has the expanded and contracted dimer marginals (`ProbabilityTheory.spiderCoupling_fst_marginal`, `ProbabilityTheory.spiderCoupling_snd_marginal`), preserves external edges (`ProbabilityTheory.spiderCoupling_support`), and is unique among external-edge-preserving couplings (`ProbabilityTheory.spiderCoupling_unique`).
4. **Concrete witness**: on `⊥ : SimpleGraph (Fin 4)` with `SimpleGraph.SpiderSite.emptyFour`, `Z(G_exp) = 1` (`ProbabilityTheory.dimerPartitionFn_spiderExpanded_emptyFour`) and `Z(G_con) = (w * z + x * y)⁻¹` (`ProbabilityTheory.dimerPartitionFn_spiderContracted_emptyFour`).

**Main declarations**

- `SimpleGraph.SpiderSite`, `SimpleGraph.SpiderSite.outer`, `SimpleGraph.SpiderSite.outer_injective`, `SimpleGraph.SpiderSite.emptyFour`.
- `SimpleGraph.spiderExpandedGraph`, `SimpleGraph.spiderExpandedGraph_adj`, `SimpleGraph.spiderContractedGraph`, `SimpleGraph.spiderContractedGraph_adj`.
- `ProbabilityTheory.spiderExpandedWeight`, `ProbabilityTheory.spiderContractedWeight`, `ProbabilityTheory.externalEdgesExpanded`, `ProbabilityTheory.externalEdgesContracted`.
- `ProbabilityTheory.spiderCouplingKernel`, `ProbabilityTheory.spiderCoupling`, `ProbabilityTheory.spiderCouplingKernel_nonneg`, `ProbabilityTheory.sum_spiderCouplingKernel_eq_one`, `ProbabilityTheory.dimerPartitionFn_spiderExpanded`, `ProbabilityTheory.dimerPartitionFn_spiderContracted_ne_zero_iff`, `ProbabilityTheory.spiderCoupling_nonneg`, `ProbabilityTheory.spiderCoupling_support`, `ProbabilityTheory.spiderCoupling_fst_marginal`, `ProbabilityTheory.spiderCoupling_snd_marginal`, `ProbabilityTheory.spiderCoupling_unique`.
- `ProbabilityTheory.dimerPartitionFn_spiderExpanded_emptyFour`, `ProbabilityTheory.dimerPartitionFn_spiderContracted_emptyFour`.

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*


### Vertex-Dilation (Vertex Splitting / Contraction) Move for Finite Dimer Models

`PaperLib.Probability.StatisticalMechanics.VertexDilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/VertexDilation.lean) · 16 public theorems · 4 definitions · 648 lines

This module formalizes the vertex-dilation (vertex splitting / contraction) local graph move for finite weighted dimer models under standard Lean axioms:

- **Vertex-dilation graph**: splitting a vertex `v` of a simple graph `G` into a length-2 path `v_L -- v -- v_R` (`SimpleGraph.vertexDilationGraph`), partitioning the incident edges of `v` between `v_L` and `v_R` according to a predicate `inLeft`.
- **Dilated edge weights**: assigning unit weight `1` to the two internal dilation edges and preserving all original edge weights (`ProbabilityTheory.vertexDilationWeight`).
- **Weight-preserving bijection and partition-function invariance**: constructing the explicit bijection `ProbabilityTheory.vertexDilationEquiv` between perfect matchings of `G` and of the dilated graph, proving exact weight preservation (`ProbabilityTheory.dimerWeight_vertexDilationEquiv`) and exact invariance of the dimer partition function (`ProbabilityTheory.dimerPartitionFn_vertexDilation`).

**Main declarations**

- `SimpleGraph.vertexDilationGraph`, `SimpleGraph.vertexDilationGraph_adj`, `SimpleGraph.vertexDilationGraph_adj_inl_inl`, `SimpleGraph.vertexDilationGraph_adj_inl_inr`, `SimpleGraph.vertexDilationGraph_adj_inr_inl`, `SimpleGraph.vertexDilationGraph_adj_inr_inr`.
- `ProbabilityTheory.vertexDilationWeight`, `ProbabilityTheory.vertexDilationWeight_def`, `ProbabilityTheory.vertexDilationWeight_inl_inl`, `ProbabilityTheory.vertexDilationWeight_inl_inr`, `ProbabilityTheory.vertexDilationWeight_inr_inl`, `ProbabilityTheory.vertexDilationWeight_inr_inr`.
- `ProbabilityTheory.vertexDilationEquiv`, `ProbabilityTheory.dimerWeight_vertexDilationEquiv`, `ProbabilityTheory.dimerPartitionFn_vertexDilation`, `ProbabilityTheory.dimerPartitionFn_vertexDilation_cycleGraph_four`.

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*


### Edge-Weighted Multigraph Fortuin–Kasteleyn Measures, Conditioning, and Edwards–Sokal Identity

`PaperLib.Probability.StatisticalMechanics.WeightedFK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/WeightedFK.lean) · 51 public theorems · 11 definitions · 964 lines

Edge-weighted Fortuin–Kasteleyn (FK) random-cluster measures on finite multigraphs `(V, E, ends)` with edge parameters `p : E → ℝ`: multigraph open subgraphs and component counts, single-edge-flip jumps and lattice supermodularity, Holley/FKG monotonicity, monotone boundary conditioning, exact deletion and vertex-contraction identities, the Edwards–Sokal multi-spin and two-point correlation identities at $q = 2$, $p_e = 1 - e^{-2 J_e}$, and concrete `Fin 2` witnesses.

**Main declarations**

- `ProbabilityTheory.multiOpenGraph`, `ProbabilityTheory.multiComponentCount`, `ProbabilityTheory.multiComponentCount_setCoord_false_le_true_add_one`, `ProbabilityTheory.multiComponentCount_add_le_sup_add_inf`.
- `ProbabilityTheory.weightedFKWeight`, `ProbabilityTheory.weightedFKPartition`, `ProbabilityTheory.weightedFKMeasure`, `ProbabilityTheory.holleyDominates_weightedFKWeight`, `ProbabilityTheory.isLogSupermodular_weightedFKWeight`, `ProbabilityTheory.holley_integral_weightedFKMeasure`, `ProbabilityTheory.fkg_integral_weightedFKMeasure`, `ProbabilityTheory.fkg_weightedFKMeasure_real_inter_isUpperSet`, `ProbabilityTheory.weightedFKMeasure_real_cond_allOpen_ge`, `ProbabilityTheory.weightedFKMeasure_real_cond_allClosed_le`, `ProbabilityTheory.weightedFKMeasure_cond_allClosed_eq_delete`, `ProbabilityTheory.weightedFKMeasure_cond_allOpen_eq_contract`.
- `ProbabilityTheory.fkIsingEdgeProb`, `ProbabilityTheory.fkEvenComponentEvent`, `ProbabilityTheory.fkEdgeSpinProd`, `ProbabilityTheory.fkMultiBoltzmannWeight`, `ProbabilityTheory.fkMultiIsingExpect`, `ProbabilityTheory.sum_isingSpinProd_mul_fkMultiBoltzmannWeight_eq_fk`, `ProbabilityTheory.fkMultiIsingExpect_isingSpinProd_eq_weightedFKMeasure_evenComponent`, `ProbabilityTheory.fkMultiIsingExpect_twoPoint_eq_weightedFKMeasure_reachable`.

**Sources**: [Grimmett 2004](https://doi.org/10.1007/978-3-540-32891-9), *The Random-Cluster Model*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Fortuin & Kasteleyn 1972](https://doi.org/10.1016/0031-8914(72)90045-6), *On the random-cluster model*; [Edwards & Sokal 1988](https://doi.org/10.1103/physrevd.38.2009), *Generalization of the Fortuin-Kasteleyn-Swendsen-Wang representation and Monte Carlo algorithm*; [Fortuin, Kasteleyn & Ginibre 1971](https://doi.org/10.1007/bf01651330), *Correlation inequalities on some partially ordered sets*


### Weighted-Graph Real-RAM Encoding and Empty-Graph Partition Program

`PaperLib.Probability.StatisticalMechanics.WeightedGraphEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/WeightedGraphEncoding.lean) · 13 public theorems · 2 definitions · 241 lines

This module defines the canonical structured randomized Real-RAM memory encoding of a vertex-weighted finite simple graph `(G, w)` with accuracy parameter `ε`, together with the deterministic counted-loop program computing the edgeless-graph hard-core partition function `∏ i : Fin n, (1 + w i)`.

**Main declarations**

- **Weighted-graph memory encoding**: `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_def`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_imem_zero`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_rmem_zero`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_randIdx`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_steps`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_rarr_zero`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_rarr_zero_fin`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_iarr_zero`, `PaperLib.Probability.StatisticalMechanics.encodeWeightedGraph_iarr_zero_fin`.
- **Empty-graph partition-function program**: `PaperLib.Probability.StatisticalMechanics.emptyGraphPartitionProg`, `PaperLib.Probability.StatisticalMechanics.emptyGraphPartitionProg_def`, `PaperLib.Probability.StatisticalMechanics.emptyGraphPartitionProg_isDeterministic`, `PaperLib.Probability.StatisticalMechanics.execStmt_emptyGraphPartitionProg`, `PaperLib.Probability.StatisticalMechanics.isRandMulApprox_emptyGraphPartitionProg`.

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*; [Weitz 2006](https://doi.org/10.1145/1132516.1132538), *Counting independent sets up to the tree threshold*


### Wells' Inequality for Real-Valued Symmetric Spin Systems

`PaperLib.Probability.StatisticalMechanics.WellsInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StatisticalMechanics/WellsInequality.lean) · 29 public theorems · 3 definitions · 1,465 lines

This module formalizes **Wells' inequality** (Bricmont–Lebowitz–Pfister 1981, Appendix) for finite product spin systems with symmetric, compactly supported, non-degenerate single-site probability measures `ν` on `ℝ` (`ν ≠ Measure.dirac 0`) and ferromagnetic polynomial interactions:

1. **Scaled Rademacher measures (`scaledRademacherMeasure`)**: the symmetric two-point probability measure `(1 / 2) (δ_{-a} + δ_a)` realized as the pushforward of `TauCeti.Probability.rademacherMeasure` under `x ↦ a * x`, together with its symmetry, compact support, integration formula, and rescaling invariance for `gksTiltMeasure`.
2. **Monomial GKS cone (`IsGKSMonomialConeFun`)**: finite nonnegative linear combinations of finite coordinate monomial products `∏ i ∈ s k, x i ^ p k i`, shown to embed into `IsGKSConeFun` and closed under algebraic operations and coordinate re-indexing.
3. **Wells' inequality (`wells_gksTiltMeasure_ge`, `wells_pi_ge`)**: for every symmetric, compactly supported probability measure `ν ≠ Measure.dirac 0` on `ℝ`, there exists a scale `a > 0` (depending only on `ν`) such that for every finite index type `ι` and any `H, F` in the monomial GKS cone, `∫ x, F x ∂gksTiltMeasure (fun _ ↦ scaledRademacherMeasure a) H ≤ ∫ x, F x ∂gksTiltMeasure (fun _ ↦ ν) H`.

**Main declarations**

- `ProbabilityTheory.scaledRademacherMeasure`, `ProbabilityTheory.scaledRademacherMeasure_def`, `ProbabilityTheory.scaledRademacherMeasure_eq`, `ProbabilityTheory.scaledRademacherMeasure_one`, `ProbabilityTheory.isCompact_support_scaledRademacherMeasure`, `ProbabilityTheory.integral_scaledRademacherMeasure`, `ProbabilityTheory.integrable_scaledRademacherMeasure`.
- `ProbabilityTheory.IsGKSMonomialConeFun` (`_def`, `_iff`, `.isGKSConeFun`, `.measurable`, `.bddOn_pi_Icc`, `.integrable_of_isCompact_support`, `.integrable_exp_of_isCompact_support`, `_zero`, `_const`, `_smul`, `_add`, `_sum`, `_mul`, `_pow`, `_prod`, `_proj`, `_pow_proj`, `_linearComb`, `.comp_reindex`).
- `ProbabilityTheory.integral_gksTiltMeasure_scaledRademacher`.
- `ProbabilityTheory.wells_gksTiltMeasure_ge`, `ProbabilityTheory.wells_pi_ge`, `ProbabilityTheory.wells_threePoint_twoSite_witness`.

**Sources**: [Simon 1993](https://doi.org/10.1515/9781400863433), *The Statistical Mechanics of Lattice Gases, Volume I*; [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Ginibre 1970](https://doi.org/10.1007/bf01646537), *General formulation of Griffiths' inequalities*; [Griffiths, Hurst & Sherman 1970](https://doi.org/10.1063/1.1665211), *Concavity of Magnetization of an Ising Ferromagnet in a Positive External Field*


