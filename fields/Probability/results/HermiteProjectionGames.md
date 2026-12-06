# Hermite Projection Games

Area `PaperLib.Probability.HermiteProjectionGames` of DeepMind's PaperLib: 6 modules, 104 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CoordinateZeroReduction` | 12 | Coordinate-Zero Decomposition and Strip Bounds on Standard Gaussian Space |
| `HermiteChaosProj` | 39 | Degree-`k` Hermite Chaos Projectors and Hermite Projection Games |
| `HermiteGame` | 17 | Hermite Projection Games on Standard Gaussian Space |
| `MatrixGrothendieck` | 18 | Matrix Cut Value, SDP Value, and the Real Grothendieck Constant |
| `OperatorValue` | 16 | Operator Grothendieck Values on Measure Spaces |
| `SdpAsymptotic` | 2 | Asymptotic SDP Value of Hermite Projection Games |

### Coordinate-Zero Decomposition and Strip Bounds on Standard Gaussian Space

`PaperLib.Probability.HermiteProjectionGames.CoordinateZeroReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HermiteProjectionGames/CoordinateZeroReduction.lean) · 12 public theorems · 2 definitions · 604 lines

This file establishes Fubini decompositions splitting off coordinate `0` of `EuclideanSpace ℝ (Fin (m + 1))` under `stdGaussian (EuclideanSpace ℝ (Fin (m + 1)))`, evaluates degree-1 and degree-3 Hermite norms of functions depending only on coordinate `0`, and proves the strip `L²` concentration inequality for degree-3 Hermite chaos projections.

**Main declarations**

- `ProbabilityTheory.splitStdGaussianZero`, `ProbabilityTheory.measurePreserving_splitStdGaussianZero`, `ProbabilityTheory.measurePreserving_coord_zero`: measure-preserving decomposition of `stdGaussian (EuclideanSpace ℝ (Fin (m + 1)))` along coordinate `0`.
- `ProbabilityTheory.hermiteOneCoeff_succ_eq_zero_of_eq_coord_zero`: vanishing of transverse degree-1 Hermite coefficients for functions depending only on coordinate `0`.
- `ProbabilityTheory.norm_hermiteProj_three_sq_of_eq_coord_zero`: exact degree-3 Hermite energy of functions depending only on coordinate `0`.
- `ProbabilityTheory.integral_indicator_abs_coord_zero_mul_hermiteProj_three_sq_le` and `ProbabilityTheory.norm_hermiteProj_three_sq_le_of_eq_zero_outside_strip`: strip concentration inequality for degree-3 Hermite chaos projections.

**Literature-linked results**

- *theorem, close match* — Gaussian Fubini decomposition along coordinate zero, vanishing of higher-coordinate degree-one Hermite coefficients for first-coordinate functions, and strip truncation bounds for degree-three Hermite chaos projections. (12 declarations; Mossel, O'Donnell & Oleszkiewicz 2010)

**Sources**: [Mossel, O'Donnell & Oleszkiewicz 2010](https://doi.org/10.4007/annals.2010.171.295), *Noise stability of functions with low influences: Invariance and optimality*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Degree-`k` Hermite Chaos Projectors and Hermite Projection Games

`PaperLib.Probability.HermiteProjectionGames.HermiteChaosProj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HermiteProjectionGames/HermiteChaosProj.lean) · 39 public theorems · 15 definitions · 1,288 lines

This file constructs the degree-`k` Hermite chaos subspaces `ProbabilityTheory.hermiteChaosSubspace` and orthogonal projectors `ProbabilityTheory.hermiteProj` (`Π_k`) on `Lp ℝ 2 (stdGaussian (EuclideanSpace ℝ (Fin n)))`, together with bounded-coefficient Hermite projection games `ProbabilityTheory.hermiteGame` (`A = ∑' k, c k • Π_k`) and their induced operators `ProbabilityTheory.hermiteGameOp : Lp ℝ ⊤ γ →L[ℝ] Lp ℝ 1 γ`.

**Main declarations**

- `ProbabilityTheory.stdGaussianHermiteBasis`: orthonormal multi-index Hermite Hilbert basis of `Lp ℝ 2 (stdGaussian (EuclideanSpace ℝ (Fin n)))`.
- `ProbabilityTheory.hermiteChaosSubspace`, `ProbabilityTheory.hermiteProj`: finite-dimensional degree-`k` Hermite chaos subspace and orthogonal projector `Π_k`, with explicit expansion `hermiteProj_eq_sum`, Parseval identity `hasSum_norm_sq_hermiteProj`, and explicit degree-1 and univariate degree-3 evaluations.
- `ProbabilityTheory.hermiteProj_comp_orthogonal`: rotation equivariance of `Π_k` for all `T : Matrix.orthogonalGroup (Fin n) ℝ`.
- `ProbabilityTheory.exists_orthogonal_hermiteProj_one_eq_smul_coord`: alignment of `Π_1 f` with coordinate `0` by an orthogonal matrix `T ∈ O(n)`.

**Literature-linked results**

- *theorem, close match* — Mutual orthogonality, idempotence, Parseval completeness, and orthogonal-group equivariance of degree-k Hermite chaos projectors on standard Gaussian space, plus rotational alignment of degree-one projections with a single coordinate. (39 declarations; Mossel, O'Donnell & Oleszkiewicz 2010)

**Sources**: [Mossel, O'Donnell & Oleszkiewicz 2010](https://doi.org/10.4007/annals.2010.171.295), *Noise stability of functions with low influences: Invariance and optimality*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*


### Hermite Projection Games on Standard Gaussian Space

`PaperLib.Probability.HermiteProjectionGames.HermiteGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HermiteProjectionGames/HermiteGame.lean) · 17 public theorems · 6 definitions · 537 lines

This file defines bounded-coefficient Hermite projection games `ProbabilityTheory.hermiteGame` (`A = ∑' k, c k • Π_k`) on `Lp ℝ 2 (stdGaussian (EuclideanSpace ℝ (Fin n)))`, induces the corresponding operators `ProbabilityTheory.hermiteGameOp : Lp ℝ ⊤ γ →L[ℝ] Lp ℝ 1 γ`, and proves:

- `ProbabilityTheory.hermiteGameVal_comp_orthogonal` (`\label{lem:rotation-invariant}`): orthogonal invariance `val_A(f ∘ T, g ∘ T) = val_A(f, g)` for all `T ∈ O(n)`.
- `ProbabilityTheory.abs_hermiteGameVal_sub_le` (`\label{lem:value-stability}`): `L²` value stability `|val_A(f, g) - val_A(ftilde, g)| ≤ ‖A‖ * ‖f - ftilde‖`.
- `ProbabilityTheory.abs_inner_hermiteProj_sub_le`: inner-product stability for degree-`k` Hermite projectors `Π_k`.

**Public declarations** (extracted from source; the module docstring lists none)

`eq_of_forall_hermiteProj_eq`, `hermiteGame`, `opNorm_hermiteGame_le`, `hermiteProj_hermiteGame`, `hasSum_inner_hermiteGame`, `hermiteGame_rotateLp`, `hermiteGame_single`, `hermiteGame_one`, `lpTopToTwo`, `coeFn_lpTopToTwo`, `lpTwoToOne`, `coeFn_lpTwoToOne`, `hermiteGameOp`, `hermiteGameVal`, `hermiteGameVal_def`, `operatorBilin_hermiteGameOp_eq_hermiteGameVal`, `rotateLp_boundedMeasurableToLpTwo`, `hermiteGameVal_comp_orthogonal`, `hermiteGameVal_comp_orthogonal_fn`, `abs_hermiteGameVal_sub_le`, `norm_boundedMeasurableToLpTwo_le_one`, `abs_inner_hermiteProj_sub_le`

**Literature-linked results**

- *theorem, close match* — Spectral-norm bounds, orthogonal-group rotational invariance, and Cauchy-Schwarz stability estimates for Hermite projection game operators and bilinear forms on standard Gaussian space. (17 declarations; Mossel, O'Donnell & Oleszkiewicz 2010; Braverman, Makarychev, Makarychev & Naor 2013)

**Sources**: [Mossel, O'Donnell & Oleszkiewicz 2010](https://doi.org/10.4007/annals.2010.171.295), *Noise stability of functions with low influences: Invariance and optimality*; [Braverman, Makarychev, Makarychev & Naor 2013](https://doi.org/10.1017/fmp.2013.4), *The Grothendieck constant is strictly smaller than Krivine's bound*; [Peccati & Taqqu 2011](https://doi.org/10.1007/978-88-470-1679-8), *Wiener Chaos: Moments, Cumulants and Diagrams*


### Matrix Cut Value, SDP Value, and the Real Grothendieck Constant

`PaperLib.Probability.HermiteProjectionGames.MatrixGrothendieck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HermiteProjectionGames/MatrixGrothendieck.lean) · 18 public theorems · 3 definitions · 460 lines

This file defines the classical `±1` cut value `Matrix.cutVal`, the unit-sphere Hilbert-space SDP value `Matrix.sdpVal`, and the real Grothendieck constant `Real.grothendieckConstant` (`K_G`), and proves `Matrix.abs_sum_sum_mul_mul_le_cutVal`, `Matrix.sdpVal_eq_innerProductSup`, `1 ≤ Real.grothendieckConstant ≤ 8`, and the rectangular matrix Grothendieck inequality `Real.rect_matrix_sdpVal_le_grothendieckConstant_mul_cutVal`.

**Main declarations**

- `Matrix.cutVal`: classical `±1` cut supremum of a finite real matrix.
- `Matrix.sdpVal`: unit-sphere Hilbert-space SDP supremum of a finite real matrix.
- `Matrix.abs_sum_sum_mul_mul_le_cutVal`: multilinearity bound on `[-1, 1]`.
- `Matrix.sdpVal_eq_innerProductSup`: identification of `Matrix.sdpVal` with `Matrix.innerProductSup`.
- `Real.grothendieckConstant`: the real Grothendieck constant `K_G`.
- `Real.one_le_grothendieckConstant`, `Real.grothendieckConstant_le_eight`: `1 ≤ K_G ≤ 8`.
- `Real.rect_matrix_sdpVal_le_grothendieckConstant_mul_cutVal`: rectangular Grothendieck inequality.

**Literature-linked results**

- *theorem, close match* — Boundedness of matrix cut and SDP sets, equivalence of unit-ball and unit-sphere SDP values, elementary upper bound K_G &lt;= 8, and square-to-rectangular Grothendieck inequality extension. (17 declarations; Krivine 1979; Braverman, Makarychev, Makarychev & Naor 2013)

**Sources**: [Krivine 1979](https://doi.org/10.1016/0001-8708(79)90017-3), *Constantes de Grothendieck et fonctions de type positif sur les sphères*; [Braverman, Makarychev, Makarychev & Naor 2013](https://doi.org/10.1017/fmp.2013.4), *The Grothendieck constant is strictly smaller than Krivine's bound*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*


### Operator Grothendieck Values on Measure Spaces

`PaperLib.Probability.HermiteProjectionGames.OperatorValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HermiteProjectionGames/OperatorValue.lean) · 16 public theorems · 5 definitions · 1,209 lines

This file defines the classical `±1` value `MeasureTheory.operatorVal` and coordinatewise Hilbert-space SDP value `MeasureTheory.operatorSdp` for bounded linear operators `A : Lp ℝ ⊤ μ →L[ℝ] Lp ℝ 1 μ` on an arbitrary measure space `(Ω, μ)`, proves the operator Grothendieck inequality `MeasureTheory.operatorSdp_le_grothendieckConstant_mul_operatorVal`, and proves sharpness `Real.grothendieckConstant_le_of_forall_operatorSdp_le` across all measure spaces and bounded operators `L∞(μ) →L[ℝ] L¹(μ)`.

**Main declarations**

- `MeasureTheory.boundedMeasurableToLpTop`: embedding of bounded measurable functions into `Lp ℝ ⊤ μ`.
- `MeasureTheory.operatorBilin`, `MeasureTheory.operatorVal`, `MeasureTheory.operatorSdp`: classical `±1` value and Hilbert-space SDP value of `A : Lp ℝ ⊤ μ →L[ℝ] Lp ℝ 1 μ`.
- `MeasureTheory.summable_and_tsum_operatorBilin_le`: absolute/unconditional summability and `K_G * operatorVal A` bound for the coordinatewise Hilbert series.
- `MeasureTheory.operatorSdp_le_grothendieckConstant_mul_operatorVal`: `operatorSdp A ≤ Real.grothendieckConstant * operatorVal A`.
- `Real.grothendieckConstant_le_of_forall_operatorSdp_le`: sharpness of `Real.grothendieckConstant`.

**Literature-linked results**

- *theorem, close match* — Integrability and L^1-L^infinity bounds for operator bilinear forms, finite-dimensional Euclidean inner-product lower bounds on operator SDP values, and measure-space Grothendieck ratio bounds. (16 declarations; Krivine 1979; Braverman, Makarychev, Makarychev & Naor 2013)

**Sources**: [Krivine 1979](https://doi.org/10.1016/0001-8708(79)90017-3), *Constantes de Grothendieck et fonctions de type positif sur les sphères*; [Braverman, Makarychev, Makarychev & Naor 2013](https://doi.org/10.1017/fmp.2013.4), *The Grothendieck constant is strictly smaller than Krivine's bound*; [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*


### Asymptotic SDP Value of Hermite Projection Games

`PaperLib.Probability.HermiteProjectionGames.SdpAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HermiteProjectionGames/SdpAsymptotic.lean) · 2 public theorems · 3 definitions · 1,115 lines

This file proves the spectral-norm upper bound and asymptotic limit for the semidefinite programming relaxation value `operatorSdp (hermiteGameOp n c hcb)` of bounded-coefficient Hermite projection games `A = ∑' k, c k • Π_k` (`ProbabilityTheory.tendsto_operatorSdp_hermiteGame`, `\label{lem:sdp-value}`), using the Efron–Stein inequality (`TauCeti.Probability.efronStein`) on multilinear Gaussian chaos tensors.

**Public declarations** (extracted from source; the module docstring lists none)

`operatorSdp_hermiteGameOp_le`, `tendsto_operatorSdp_hermiteGame`

**Literature-linked results**

- *theorem, close match* — Spectral-norm upper bound and high-dimensional asymptotic limit sup_k |c_k| for the semidefinite relaxation value of bounded-coefficient Hermite projection games on standard Gaussian space. (2 declarations; Mossel, O'Donnell & Oleszkiewicz 2010; Braverman, Makarychev, Makarychev & Naor 2013)

**Sources**: [Mossel, O'Donnell & Oleszkiewicz 2010](https://doi.org/10.4007/annals.2010.171.295), *Noise stability of functions with low influences: Invariance and optimality*; [Braverman, Makarychev, Makarychev & Naor 2013](https://doi.org/10.1017/fmp.2013.4), *The Grothendieck constant is strictly smaller than Krivine's bound*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


