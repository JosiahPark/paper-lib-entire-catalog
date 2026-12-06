# Natural Gradient

Area `PaperLib.Optimization.NaturalGradient` of DeepMind's PaperLib: 7 modules, 274 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CirculantSpectral` | 25 | Spectral Circulant Linear Solvers and Normal-Equation Diagonalization on `ZMod N` |
| `EuclideanBessel` | 57 | Whole-Space Bessel-Potential Sobolev Spaces $H^s(E)$ and Fourier Multipliers |
| `EuclideanSobolevDuality` | 28 | Whole-Space Sobolev Duality, Band-Limited Truncation, and $W^{1,2}$ Identification |
| `FenchelMirror` | 22 | Infinite-Dimensional Fenchel–Legendre Mirror Duality and Preconditioned Descent |
| `PeriodicBessel` | 70 | Full Real-Order Periodic Sobolev Hilbert Spaces, Bessel Potentials, and Duality |
| `PeriodicSobolevDuality` | 31 | Periodic Sobolev Duality, Multiplier Isomorphisms, and Band-Limited Truncation |
| `SobolevMirror` | 41 | Sobolev Mirror Duality, Bessel Potential Mirror Maps, and Low-Pass Spectral Filtering |

### Spectral Circulant Linear Solvers and Normal-Equation Diagonalization on `ZMod N`

`PaperLib.Optimization.NaturalGradient.CirculantSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NaturalGradient/CirculantSpectral.lean) · 25 public theorems · 3 definitions · 478 lines

This module bridges Mathlib's circulant matrices `Matrix.circulant` on `ZMod N` (`[NeZero N]`) with the discrete Fourier transform `ZMod.dft` (`Mathlib.Analysis.Fourier.ZMod`) and cyclic convolution `ZMod.cyclicConv` (`PaperLib.Analysis.Fourier.CyclicPlancherel`).

**Main declarations**

- `ZMod.circulant_mulVec_eq_cyclicConv`: `(Matrix.circulant c).mulVec u = ZMod.cyclicConv c u`.
- `ZMod.dft_circulant_mulVec_apply`, `ZMod.dft_circulant_mulVec`: `ZMod.dft ((Matrix.circulant c).mulVec u) = ZMod.dft c * ZMod.dft u`.
- `ZMod.conjReflect`, `ZMod.dft_conjReflect`: reflected conjugate `m ↦ star (x (-m))` and its conjugate DFT identity `ZMod.dft (ZMod.conjReflect x) k = star (ZMod.dft x k)`.
- `ZMod.conjTranspose_circulant`, `ZMod.conjTranspose_circulant_mul_circulant`: Hermitian adjoint and normal-equation matrix `(Matrix.circulant x)ᴴ * Matrix.circulant x` as an explicit circulant matrix with nonnegative DFT eigenvalues `‖ZMod.dft x k‖ ^ 2`.
- `ZMod.circulant_mulVec_eq_iff_dft`, `ZMod.isUnit_circulant_of_dft_ne_zero`, `ZMod.inv_circulant_mulVec_eq_invDFT`: exact spectral characterization and closed-form inverse of invertible circulant linear systems via DFT scalar division.
- `ZMod.posDef_conjTranspose_circulant_mul_add`, `ZMod.inv_normalCirculant_add_mulVec_eq_invDFT`: positive definiteness and exact DFT-division inverse for regularized circulant normal matrices `(Matrix.circulant x)ᴴ * Matrix.circulant x + ε • 1`.

**Sources**: [Gray 2005](https://doi.org/10.1561/9781933019680), *Toeplitz and Circulant Matrices: A Review*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Golub & Pereyra 1973](https://doi.org/10.1137/0710036), *The Differentiation of Pseudo-Inverses and Nonlinear Least Squares Problems Whose Variables Separate*


### Whole-Space Bessel-Potential Sobolev Spaces $H^s(E)$ and Fourier Multipliers

`PaperLib.Optimization.NaturalGradient.EuclideanBessel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NaturalGradient/EuclideanBessel.lean) · 57 public theorems · 13 definitions · 1,049 lines

On a finite-dimensional real inner product space $E$ equipped with Lebesgue measure (`volume`), this module constructs the full real-order whole-space Bessel-potential Sobolev Hilbert spaces `Optimization.RealAngularSobolev E s` ($H^s(E)$ for arbitrary `s : ℝ`) in the angular-frequency Bochner–Plancherel representation `Lp.bochnerPlancherelEquiv E ℂ`.

**Main declarations**

- `Optimization.one_add_norm_sq_rpow_pos`: strict positivity `(1 + ‖ξ‖²) ^ s > 0`.
- `Optimization.RealAngularSobolev`, `Optimization.RealAngularSobolev.halfFourier_def`: real-order Sobolev Hilbert space $H^s(E)$ for `s : ℝ`, with angular-frequency Fourier representation `Optimization.RealAngularSobolev.fourier` satisfying `∫ ξ, (1 + ‖ξ‖²) ^ s * ‖u.fourier ξ‖² = ‖u‖²` and `u.fourier (-ξ) = star (u.fourier ξ)` a.e.
- `Optimization.RealAngularSobolev.toLower`, `Optimization.RealAngularSobolev.copyCLE`, `Optimization.RealAngularSobolev.toL2CLE`: continuous embeddings `H^{s₂}(E) →L[ℝ] H^{s₁}(E)` (`s₁ ≤ s₂`), order-equality transports, and isometric equivalence `Optimization.RealAngularSobolev E 0 ≃ₗᵢ[ℝ] Lp ℝ 2 volume`.
- `Optimization.RealAngularSobolev.mkAngularMultiplierCLM`, `Optimization.RealAngularSobolev.angularBesselEquiv`, `Optimization.RealAngularSobolev.angularLaplacianCLM`, `Optimization.RealAngularSobolev.angularBesselEquiv_one_eq_sub_laplacian`: general measurable even Fourier multipliers, spectral Bessel potentials `(I - Δ)^r : H^s(E) ≃ₗᵢ[ℝ] H^{s - 2r}(E)`, whole-space Laplacian `Δ : H^{s+2}(E) →L[ℝ] H^s(E)` with `F_B[Δu](ξ) = -‖ξ‖² F_B[u](ξ)` a.e., and `(I - Δ)^1 u = u - Δ u`.
- `Optimization.RealAngularSobolev.angularMultiplierCLE`, `Optimization.RealAngularSobolev.angularPreconditioned_norm_le`: general positive even Fourier multiplier isomorphisms with modewise inversion `d̂(ξ) = ĝ(ξ) / σ(ξ)` and spectral condition-number bound.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*


### Whole-Space Sobolev Duality, Band-Limited Truncation, and $W^{1,2}$ Identification

`PaperLib.Optimization.NaturalGradient.EuclideanSobolevDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NaturalGradient/EuclideanSobolevDuality.lean) · 28 public theorems · 9 definitions · 681 lines

This module develops the $H^s(E) \times H^{-s}(E)$ duality pairing, Riesz–Bessel isomorphism `(I - Δ)^s : H^s(E) ≃L[ℝ] H^{-s}(E)`, band-limited Fourier spectral truncation error bounds, exact isometric identification `TauCeti.W1p volume ⊤ 2 ≃ₗᵢ[ℝ] Optimization.RealAngularSobolev E 1`, and a concrete nonzero Gaussian witness `Optimization.angularGaussian s` for arbitrary real Sobolev order `s : ℝ`.

**Main declarations**

- `Optimization.RealAngularSobolev.angularDualPairing`, `Optimization.RealAngularSobolev.integral_fourier_eq_angularDualPairing`, `Optimization.RealAngularSobolev.abs_angularDualPairing_le`, `Optimization.RealAngularSobolev.angularBesselDualEquiv`, `Optimization.RealAngularSobolev.angularDualPairing_besselDualEquiv_self`, `Optimization.RealAngularSobolev.toL2CLE_angularBesselDualEquiv_symm_eq_invBochnerFourier`: continuous $L^2$ duality pairing between `Optimization.RealAngularSobolev E s` and `Optimization.RealAngularSobolev E (-s)`, Riesz–Bessel map `(I - Δ)^s`, and inverse Bochner–Plancherel synthesis of `(I - Δ)^{-s} v`.
- `Optimization.RealAngularSobolev.angularFreqTrunc`, `Optimization.RealAngularSobolev.norm_sub_angularFreqTrunc_le`, `Optimization.RealAngularSobolev.norm_sub_angularFreqTrunc_besselInv_le`: whole-space band-limited Fourier truncation operator `P_{\le K}` and `O(K^{-2s})` tail error bound for `(I - Δ)^{-s}`.
- `Optimization.RealAngularSobolev.ofW1pEquiv`, `Optimization.RealAngularSobolev.ofW1pEquiv_fourier_ae`: isometric linear equivalence `TauCeti.W1p (volume : Measure E) ⊤ 2 ≃ₗᵢ[ℝ] Optimization.RealAngularSobolev E 1`.
- `Optimization.angularGaussian`, `Optimization.angularGaussian_fourier_ae`, `Optimization.angularGaussian_ne_zero`: concrete non-degenerate Gaussian witness in `Optimization.RealAngularSobolev ℝ s` for all `s : ℝ`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*


### Infinite-Dimensional Fenchel–Legendre Mirror Duality and Preconditioned Descent

`PaperLib.Optimization.NaturalGradient.FenchelMirror` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NaturalGradient/FenchelMirror.lean) · 22 public theorems · 8 definitions · 528 lines

This module develops Fenchel–Legendre conjugates, inverse mirror maps, and mirror-descent updates on general (possibly infinite-dimensional) real normed and Hilbert spaces paired by a continuous bilinear form `B : X →L[ℝ] Y →L[ℝ] ℝ`.

**Main declarations**

- `Optimization.bilinFenchelConjugate`, `Optimization.realBilinFenchelConjugate`: extended-real and real-valued Fenchel–Legendre conjugates of `Φ : X → ℝ` with respect to `B`.
- `Optimization.bilin_le_add_bilinFenchelConjugate`, `Optimization.bilinFenchelConjugate_eq_of_hasFDerivAt`, `Optimization.realBilinFenchelConjugate_eq_of_hasFDerivAt`: Fenchel–Young inequality and exact attainment at a point where `B.flip y` is a Fréchet derivative of `Φ`.
- `Optimization.eq_of_strictConvexOn_of_hasFDerivAt`: injectivity of Fréchet derivatives for strictly convex functions.
- `Optimization.hasFDerivAt_realBilinFenchelConjugate_of_strongConvex`: infinite-dimensional inverse mirror map derivative `DΦ*(y₀) = B (g y₀)` and `(‖B‖ / μ)`-Lipschitz continuity for strongly convex `Φ` admitting a local right-inverse `g` to `DΦ`.
- `Optimization.quadraticPairingPotential`, `Optimization.hasFDerivAt_quadraticPairingPotential`, `Optimization.bilinFenchelConjugate_quadraticPairingPotential`, `Optimization.realBilinFenchelConjugate_quadraticPairingPotential`, `Optimization.hasFDerivAt_realBilinFenchelConjugate_quadraticPairingPotential`: closed-form Fenchel conjugate `Φ*(y) = (1 / 2) * B (A.symm y) y` and inverse mirror map `∇Φ*(y) = A.symm y` for a symmetric positive continuous linear equivalence `A : X ≃L[ℝ] Y`.
- `Optimization.bregmanDiv`, `Optimization.mirrorDescentStep`, `Optimization.mirrorDescentTrajectory`, `Optimization.mirrorDescentStep_quadraticPairing_eq`, `Optimization.isMinOn_bregmanProx_of_hasFDerivAt`: Bregman divergence, two-step mirror descent update, equivalence with preconditioned gradient descent, and variational Bregman optimality.
- `Optimization.strongDualPairing`, `Optimization.hasFDerivAt_realBilinFenchelConjugate_strongDual`: canonical evaluation pairing `X →L[ℝ] StrongDual ℝ X →L[ℝ] ℝ` and inverse mirror map differentiation on `StrongDual ℝ X`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*


### Full Real-Order Periodic Sobolev Hilbert Spaces, Bessel Potentials, and Duality

`PaperLib.Optimization.NaturalGradient.PeriodicBessel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NaturalGradient/PeriodicBessel.lean) · 70 public theorems · 14 definitions · 1,057 lines

Flags: 1 formalization caveat

This module constructs the full real-order periodic Sobolev Hilbert spaces `UnitAddTorus.PeriodicRealSobolev d L s` ($H^s_{\mathrm{per}}([0, L]^d)$ for arbitrary real order `s : ℝ`, dimension `d : ℕ`, and period `L > 0`, without zero-mean restriction), extending `UnitAddTorus.PeriodicSobolev` (`m : ℕ`).

**Main declarations**

- `UnitAddTorus.MemPeriodicRealSobolev`, `UnitAddTorus.PeriodicRealSobolev`: real-order periodic Sobolev Hilbert spaces $H^s_{\mathrm{per}}([0, L]^d)$ with squared norm `‖u‖² = L^d ∑_k (1 + |2π k / L|²)^s (c_k(u)² + s_k(u)²)`.
- `UnitAddTorus.PeriodicRealSobolev.complexCoeff`: complex Fourier coefficient `c_k(u) - i s_k(u)` and Parseval norm identity `norm_sq_eq_tsum_complexCoeff`.
- `UnitAddTorus.PeriodicRealSobolev.toLower`, `UnitAddTorus.PeriodicRealSobolev.ofNatSobolevCLE`: continuous inclusions `H^{s₂} →L[ℝ] H^{s₁}` (`s₁ ≤ s₂`) and isometric equivalence with `UnitAddTorus.PeriodicSobolev d L m` when `s = (m : ℝ)`.
- `UnitAddTorus.periodicBesselEquiv`: spectral Bessel potential isomorphism `(I - Δ)^r : H^s_{\mathrm{per}}([0, L]^d) ≃ₗᵢ[ℝ] H^{s - 2r}_{\mathrm{per}}([0, L]^d)` with inverse `periodicBesselEquiv d L (s - 2 * r) (-r)`, and `periodicBesselEquiv_one_eq_id_sub_laplacian` identifying `(I - Δ)^1` with `id - periodicLaplacianL`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*


### Periodic Sobolev Duality, Multiplier Isomorphisms, and Band-Limited Truncation

`PaperLib.Optimization.NaturalGradient.PeriodicSobolevDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NaturalGradient/PeriodicSobolevDuality.lean) · 31 public theorems · 6 definitions · 585 lines

This module develops general positive even Fourier multiplier isomorphisms, the continuous $H^s_{\mathrm{per}}([0, L]^d) \times H^{-s}_{\mathrm{per}}([0, L]^d)$ duality pairing, the Riesz–Bessel isomorphism `(I - Δ)^s : H^s_{\mathrm{per}} ≃L[ℝ] H^{-s}_{\mathrm{per}}`, band-limited Fourier truncation error bounds, and concrete nonzero periodic witnesses on `UnitAddTorus.PeriodicRealSobolev d L s`.

**Main declarations**

- `UnitAddTorus.periodicRealMultiplierCLE`, `UnitAddTorus.periodicRealPreconditioned_norm_le`: general positive even Fourier multiplier isomorphisms `H^{s₁}_per ≃L[ℝ] H^{s₂}_per` with modewise inversion `d̂(k) = ĝ(k) / σ(k)` and Sobolev preconditioning operator-norm bounds.
- `UnitAddTorus.periodicRealDualPairing`, `UnitAddTorus.periodicBesselDualEquiv`, `UnitAddTorus.periodicRealDualPairing_besselEquiv_self`: $L^2$ duality pairing between $H^s$ and $H^{-s}$ identifying `(I - Δ)^s` with the Riesz map.
- `UnitAddTorus.periodicRealFreqTrunc`, `UnitAddTorus.norm_sub_periodicRealFreqTrunc_besselInv_le`: band-limited Fourier truncation and high-frequency $O(K^{-2s})$ tail error bound for `(I - Δ)^{-s}`.
- `UnitAddTorus.periodicFreqSq_two_pi`, `UnitAddTorus.periodicConstant`, `UnitAddTorus.periodicConstant_ne_zero`, `UnitAddTorus.periodicBesselDualEquiv_symm_toL2`: `[0, 2π]^d` wavenumber specialization, nonzero constant periodic Sobolev witness, and Fourier synthesis of `(I - Δ)^{-s} v`.

**Sources**: [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Maz'ya 2011](https://doi.org/10.1007/978-3-642-15564-2), *Sobolev Spaces*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*


### Sobolev Mirror Duality, Bessel Potential Mirror Maps, and Low-Pass Spectral Filtering

`PaperLib.Optimization.NaturalGradient.SobolevMirror` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/NaturalGradient/SobolevMirror.lean) · 41 public theorems · 3 definitions · 647 lines

This module connects the general Fenchel–Legendre mirror descent framework (`PaperLib.Optimization.NaturalGradient.FenchelMirror`) with the real-order periodic Sobolev spaces `UnitAddTorus.PeriodicRealSobolev d L s` ($\mathbb{T}^d$) and whole-space Sobolev spaces `Optimization.RealAngularSobolev E s` ($\mathbb{R}^d$), and establishes the analytical low-pass spectral filter properties of the Bessel inverse multiplier `(1 + |\omega|^2)^{-s}`.

**Main declarations**

- `Optimization.besselLowPassFilter`, `Optimization.besselLowPassFilter_strictAntiOn`, `Optimization.tendsto_besselLowPassFilter_atTop`, `Optimization.tendsto_besselLowPassFilter_nhds_zero`: low-pass filter properties of `r ↦ (1 + r ^ 2) ^ (-s)` (`0 < s`): unit gain `1` at `r = 0`, strict monotone decay for `0 ≤ r`, limit `0` as `r → +∞`, and limit `1` as `r → 0`.
- `UnitAddTorus.periodicSobolevPotential`, `UnitAddTorus.hasFDerivAt_periodicSobolevPotential`, `UnitAddTorus.strictConvexOn_periodicSobolevPotential`, `UnitAddTorus.realBilinFenchelConjugate_periodicSobolevPotential`, `UnitAddTorus.hasFDerivAt_realBilinFenchelConjugate_periodicSobolevPotential`, `UnitAddTorus.periodicSobolevMirrorStep_eq`, `UnitAddTorus.periodicSobolevMirrorStep_complexCoeff`, `UnitAddTorus.periodicSobolevMirrorTrajectory_succ`: periodic Sobolev potential `Φ(u) = (1 / 2) ‖u‖_{H^s}^2`, Fréchet derivative `(I - Δ)^s u`, Fenchel conjugate `Φ*(y) = (1 / 2) ‖y‖_{H^{-s}}^2`, inverse mirror map `(I - Δ)^{-s} y`, and two-step Sobolev mirror descent equivalence on $\mathbb{T}^d$.
- `Optimization.RealAngularSobolev.angularSobolevPotential`, `Optimization.RealAngularSobolev.hasFDerivAt_angularSobolevPotential`, `Optimization.RealAngularSobolev.strictConvexOn_angularSobolevPotential`, `Optimization.RealAngularSobolev.realBilinFenchelConjugate_angularSobolevPotential`, `Optimization.RealAngularSobolev.hasFDerivAt_realBilinFenchelConjugate_angularSobolevPotential`, `Optimization.RealAngularSobolev.angularSobolevMirrorStep_eq`, `Optimization.RealAngularSobolev.angularSobolevMirrorStep_fourier_ae`, `Optimization.RealAngularSobolev.angularSobolevMirrorTrajectory_succ`: whole-space Sobolev potential, Fenchel conjugate, inverse mirror map, and Fourier-division equivalence on $E$.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Grafakos 2014](https://doi.org/10.1007/978-1-4939-1194-3), *Classical Fourier Analysis*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*


