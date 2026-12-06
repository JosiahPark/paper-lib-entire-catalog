# Free Probability

Area `PaperLib.Probability.FreeProbability` of DeepMind's PaperLib: 28 modules, 1,258 public theorems, 259 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicPoisson` | 41 | Algebraic Poisson Probability Space and Symmetric-Tensor Quantization |
| `BooleanConvolution/Basic` | 47 | Analytic Boolean Convolution and the Reciprocal Cauchy Transform |
| `BooleanConvolution/Entropy` | 30 | Boolean Entropy, Boolean Fisher Information, and Relative Information Functionals |
| `BooleanConvolution/Maassen` | 13 | Maassen Representation and Boundary Support Criteria for Boolean Convolution |
| `BooleanConvolution/OperatorLaw` | 47 | Vector States, Spectral Laws, and the Operator–Boolean Convolution Theorem |
| `BooleanConvolution/RealPower` | 79 | Continuous Boolean Convolution Powers, Symmetric Squares, and the Boolean Central Limit Flow |
| `CumulantInterop/TransformFockBridge` | 37 | Noncrossing Cumulant, Voiculescu `R`/`S`-Transform, and Fock-Space Interoperability Bridges |
| `Even` | 53 | Even Random Variables, Square Free Cumulants, and R-Diagonal Adjoint Products |
| `FockHilbert` | 54 | Hilbert Full Fock Space, Cuntz–Toeplitz Operators, and Left Matrix Action |
| `FockSpace` | 71 | Full Fock Space Operators, Cuntz–Toeplitz Algebra, and Free Field Realizations |
| `FreeBernoulli` | 24 | Free Bernoulli Moments, Symmetric Rademacher Elements, and Free Arcsine Sums |
| `HaarUnitary` | 60 | Haar Unitary Elements, Group Symmetries, Polar R-Diagonality, and Conjugation Freeness |
| `Infinitesimal/Asymptotic` | 63 | Asymptotic Freeness and Asymptotic Infinitesimal Freeness |
| `Infinitesimal/Basic` | 70 | Infinitesimal Free Probability: Dual-Number Bridge, Independence, and Infinitesimal Elements |
| `Infinitesimal/Boolean` | 52 | Infinitesimal Boolean Independence and Infinitesimal Boolean Cumulants |
| `Infinitesimal/Cumulant` | 66 | Infinitesimal Free Cumulants, Février–Nica Characterization, and Infinitesimal Series |
| `Infinitesimal/RDiagonal` | 44 | Infinitesimal R-Diagonal and Infinitesimally Even Elements |
| `LehnerSpectralEdge` | 23 | Matrix-Valued Semicircular Pencil Operators and Lehner's Spectral Edge Formula |
| `MarchenkoPastur` | 15 | Voiculescu and $R$-Transforms of the Marchenko–Pastur Law |
| `QGaussian/ConditionalExpectation` | 35 | Traciality, $q$-Hermite Wick Identification, and BKS97 Conditional Expectations |
| `QGaussian/FockSpace` | 64 | The $q$-Deformed Fock Space |
| `QGaussian/Measure` | 29 | Univariate and Bivariate $q$-Gaussian Probability Measures and Poisson Kernel |
| `QGaussian/Operators` | 41 | Bounded Creation, Annihilation, and $q$-Gaussian Field Operators |
| `QGaussian/QHermite` | 36 | Continuous and Rescaled $q$-Hermite Polynomials |
| `QGaussian/Wick` | 32 | Wick Products, Cyclic & Separating Vacuum, and BKS97 Theorem 2.13 Uniqueness |
| `STransform` | 27 | Boxed S-Series and Multiplicativity of Voiculescu's S-Series |
| `SingletonDecomposition` | 10 | Singleton-Root Decomposition of Boxed Convolution |
| `StarProbabilitySpace` | 95 | Unital Algebraic $*$-Probability Spaces, Triple Norms, and Word Cauchy–Schwarz Bounds |

### Algebraic Poisson Probability Space and Symmetric-Tensor Quantization

`PaperLib.Probability.FreeProbability.AlgebraicPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/AlgebraicPoisson.lean) · 41 public theorems · 9 definitions · 1,304 lines

Flags: 1 formalization caveat

This module develops the algebraic Poisson functional on noncommutative $*$-polynomials over a unital complex $*$-algebra `A` together with its symmetric-tensor quantization $\lambda_M$, exponential Fock-Poisson representation, Bernoulli approximation limit, moment-growth bounds, and concrete matrix witnesses:

1. **Symmetric tensor power star and product weight $\omega^{\otimes M}$**: constructs the conjugate-linear involution `tensorPowerStar` on `TensorPower ℂ M A`, proves its involutivity, unit, product-reversing, and symmetry-preserving properties, defines the product functional `tensorPowerFunctional`, and proves positivity on algebraic squares (`tensorPowerFunctional_star_mul_self_nonneg`) for any `TauCeti.StarPositiveFunctional A` via Gram matrices and Schur's Hadamard product theorem (`Matrix.PosSemidef.hadamard`).
2. **Symmetric-tensor Poisson quantization $\lambda_M$**: defines `lambdaTensor`, establishes its symmetry, $*$-compatibility, normalization, and Lie-homomorphism identity `lambdaTensor_lie`, defines `poissonMomentSum`, proves the finite-particle contraction formula `tensorPowerFunctional_prod_lambdaTensor` using `Finpartition.sum_fiberPartition_smul`, and derives the Poisson exponential series `hasSum_poisson_tensorPowerFunctional_prod_lambdaTensor`.
3. **Bernoulli approximation limit**: defines `bernoulliPoissonMomentApprox` and proves convergence to the Poisson moment sum (`tendsto_bernoulliPoissonMomentApprox` and `tendsto_bernoulliPoissonMomentApprox_one`) via `Nat.tendsto_descFactorial_div_pow`.
4. **Abstract algebraic Poisson $*$-probability space and moment growth**: constructs `poissonWordLinearMap`, proves positivity (`poissonWordLinearMap_star_mul_self_nonneg`) from the Fock-Poisson sum, packages `poissonStarProbabilitySpace`, proves the connected two-point identity `poissonStarProbabilitySpace_connectedTwoPoint`, and establishes $C^*$-algebra triple-norm and Bell-number moment-growth bounds (`norm_poissonMomentSum_le_prod_tripleNorm`, `hasMomentGrowth_poissonStarProbabilitySpace_of_cstar`).
5. **Non-vacuity and sharpness witnesses**: verifies noncommutativity, moments, and moment growth on $M_2(\mathbb{C})$ (`algebraicPoisson_matrix_witness`) and shows non-traciality for the $(0, 0)$-entry vector state (`not_isTracial_poissonStarProbabilitySpace_entryZero`).

**Public declarations** (extracted from source; the module docstring lists none)

`tensorPowerStar`, `tensorPowerStar_def`, `tensorPowerStar_tprod`, `tensorPowerStar_involutive`, `tensorPowerStar_one`, `tensorPowerStar_mul`, `tensorPowerStar_mem_symmetricTensors`, `tensorPowerFunctional`, `tensorPowerFunctional_def`, `tensorPowerFunctional_tprod`, `tensorPowerFunctional_one`, `tensorPowerFunctional_star_mul_self_nonneg`, `lambdaTensor`, `lambdaTensor_def`, `lambdaTensor_apply`, `lambdaTensor_mem_symmetricTensors`, `lambdaTensor_star`, `lambdaTensor_one`, `lambdaTensor_lie`, `poissonMomentSum`, `poissonMomentSum_def`, `poissonMomentSum_zero`, `poissonMomentSum_one`, `poissonMomentSum_two`, `tensorPowerFunctional_prod_lambdaTensor`, `hasSum_poisson_tensorPowerFunctional_prod_lambdaTensor`, `bernoulliPoissonMomentApprox`, `bernoulliPoissonMomentApprox_def`, `tendsto_bernoulliPoissonMomentApprox`, `tendsto_bernoulliPoissonMomentApprox_one`, `poissonWordLinearMap`, `poissonWordLinearMap_def`, `poissonWordLinearMap_list_prod_withStar`, `poissonWordLinearMap_one`, `poissonWordLinearMap_X`, `poissonWordLinearMap_star_X`, `poissonWordLinearMap_list_prod_X`, `poissonWordLinearMap_X_mul_X`, `poissonWordLinearMap_hasSum_tensorPowerFunctional`, `poissonWordLinearMap_star_mul_self_nonneg` …

**Literature-linked results**

- *theorem, close match* — Proves positivity, exponential tensor-power series identities, Bernoulli-to-Poisson moment convergence, C*-moment growth bounds, and matrix non-traciality witnesses. (41 declarations; Speicher 1994; Biane 1998)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*; [Biane 1998](https://doi.org/10.1007/pl00004363), *Processes with free increments*


### Analytic Boolean Convolution and the Reciprocal Cauchy Transform

`PaperLib.Probability.FreeProbability.BooleanConvolution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/BooleanConvolution/Basic.lean) · 47 public theorems · 5 definitions · 939 lines

Flags: 2 formalization caveats

This module develops the analytic theory of Boolean convolution on Borel probability measures on `ℝ` via the Cauchy transform `G_μ(z) = ∫ (z - x)⁻¹ dμ(x)` and its reciprocal `F_μ(z) = 1 / G_μ(z)` (equivalently the self-energy `K_μ(z) = z - F_μ(z)`), building directly on `Mathlib.MeasureTheory.resolventTransform`, `TauCeti.MeasureTheory.Measure.ResolventTransform`, and `TauCeti.Analysis.Complex.Pick`.

**Main declarations**

- `PaperLib.ProbabilityTheory.cauchyTransform`: the Cauchy transform `G_μ(z) = -resolventTransform μ z = ∫ x, (z - x)⁻¹ ∂μ`.
- `PaperLib.ProbabilityTheory.recipCauchyTransform`: the reciprocal Cauchy transform `F_μ(z) = (G_μ(z))⁻¹`.
- `PaperLib.ProbabilityTheory.selfEnergy`: the Boolean self-energy (Speicher–Woroudi $K$-transform) `K_μ(z) = z - F_μ(z)`.
- `PaperLib.ProbabilityTheory.im_cauchyTransform_neg`, `PaperLib.ProbabilityTheory.im_recipCauchyTransform_ge`, `PaperLib.ProbabilityTheory.im_selfEnergy_le_zero`: Pick-class and half-plane inequalities.
- `PaperLib.ProbabilityTheory.cauchyTransform_map_affine`, `PaperLib.ProbabilityTheory.recipCauchyTransform_map_affine`: exact covariance under real affine pushforwards `x ↦ a + b * x` (`b ≠ 0`).
- `PaperLib.ProbabilityTheory.existsUnique_isProbabilityMeasure_cauchyTransform_eq`: characterization of Cauchy transforms of Borel probability measures among holomorphic functions `G : ℂ → ℂ` with `Im G(z) ≤ 0` on `ℂ⁺` and `i y G(i y) → 1` as `y → +∞`.
- `PaperLib.ProbabilityTheory.existsUnique_isProbabilityMeasure_recipCauchyTransform_eq`: reciprocal characterization via Pick functions `F` on `ℂ⁺` with `Im F(z) ≥ Im z` and `F(i y) / (i y) → 1`.
- `PaperLib.ProbabilityTheory.booleanConv`: the Boolean convolution `μ ⊎ ν` of two probability measures, uniquely characterized by `F_{μ ⊎ ν}(z) = F_μ(z) + F_ν(z) - z` (equivalently `K_{μ ⊎ ν} = K_μ + K_ν`, with uniqueness helper `PaperLib.ProbabilityTheory.eq_booleanConv_of_recipCauchyTransform`).
- `PaperLib.ProbabilityTheory.booleanConvPow`: the `n`-fold Boolean convolution power `μ^{⊎ n}` (`n : ℕ`), characterized by `F_{μ^{⊎ n}}(z) = n F_μ(z) - (n - 1) z`.
- `PaperLib.ProbabilityTheory.booleanConv_comm`, `PaperLib.ProbabilityTheory.booleanConv_assoc`, `PaperLib.ProbabilityTheory.booleanConv_dirac_zero`, `PaperLib.ProbabilityTheory.booleanConvPow_zero`, `PaperLib.ProbabilityTheory.booleanConvPow_one`, `PaperLib.ProbabilityTheory.booleanConvPow_add`, `PaperLib.ProbabilityTheory.booleanConvPow_map_mul`: algebraic and dilation identities.

**Literature-linked results**

- *theorem, exact match* — Nevanlinna-Pick analyticity and imaginary-part bounds, Stieltjes uniqueness, existence and commutativity/associativity of additive Boolean convolution, and K-transform additivity. (47 declarations; Speicher & Woroudi 1997; Maassen 1992; Franz 2009)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*; [Franz 2009](https://doi.org/10.1512/iumj.2009.58.3578), *Monotone and boolean convolutions for non-compactly supported probability measures*


### Boolean Entropy, Boolean Fisher Information, and Relative Information Functionals

`PaperLib.Probability.FreeProbability.BooleanConvolution.Entropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/BooleanConvolution/Entropy.lean) · 30 public theorems · 8 definitions · 529 lines

Flags: 2 formalization caveats

This module defines the Boolean logarithmic entropy `\Gamma(\mu) = \int \log |x|\,d\mu(x)`, the extended-real exponential `erealExp`, the squared-variable Boolean Fisher information kernel `K^{(2)}(u, v) = (\log u - \log v) / (u - v)` on `(0, \infty)^2` together with its Stieltjes integral representation `\int_0^\infty (u + s)^{-1} (v + s)^{-1}\,ds`, the Boolean Fisher information `\Psi(\mu) = \Psi^{(2)}(\mu^{(2)})`, and the relative Boolean entropy and Fisher information with respect to the symmetric Rademacher distribution.

**Main declarations**

- `PaperLib.ProbabilityTheory.HasFiniteBooleanEntropy`, `PaperLib.ProbabilityTheory.booleanEntropy`, `PaperLib.ProbabilityTheory.erealExp`: logarithmic integrability, Boolean entropy `\Gamma(\mu) \in [-\infty, \infty)`, and extended-real exponential `\exp(\Gamma(\mu))`.
- `PaperLib.ProbabilityTheory.hasFiniteIntegral_max_log_abs_of_integrable_sq`, `PaperLib.ProbabilityTheory.hasFiniteBooleanEntropy_of_booleanEntropy_ne_bot`: positive-part moment domination and finiteness extraction from `\Gamma(\mu) \ne -\infty`.
- `PaperLib.ProbabilityTheory.booleanEntropy_rademacherMeasure`, `PaperLib.ProbabilityTheory.booleanEntropy_dirac`, `PaperLib.ProbabilityTheory.hasFiniteBooleanEntropy_map_mul`, `PaperLib.ProbabilityTheory.booleanEntropy_map_mul`: exact evaluations and dilation scaling.
- `PaperLib.ProbabilityTheory.fisherKernel2`, `PaperLib.ProbabilityTheory.fisherKernel2_eq_lintegral`, `PaperLib.ProbabilityTheory.booleanFisherInfoSq`, `PaperLib.ProbabilityTheory.booleanFisherInfo`: the Boolean Fisher kernel on `[0, \infty)^2`, its Stieltjes integral identity, and `\Psi^{(2)}` / `\Psi`.
- `PaperLib.ProbabilityTheory.booleanFisherInfoSq_dirac`, `PaperLib.ProbabilityTheory.booleanFisherInfo_rademacherMeasure`, `PaperLib.ProbabilityTheory.booleanFisherInfo_map_mul`: Dirac evaluation, Rademacher normalization `\Psi(\mathbf{b}) = 1`, and homogeneous scaling `\Psi(D_c\mu) = c^{-2}\Psi(\mu)`.
- `PaperLib.ProbabilityTheory.relBooleanEntropy`, `PaperLib.ProbabilityTheory.relBooleanFisherInfo`: relative Boolean entropy and relative Boolean Fisher information with respect to Rademacher.

**Literature-linked results**

- *theorem, close match* — Finiteness under second moments, dilation equivariance of Boolean entropy and Fisher information, Dirac and Rademacher evaluations, and normalization of relative functionals. (30 declarations; Voiculescu 1993; Voiculescu 1994; Speicher & Woroudi 1997)

**Sources**: [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu 1993](https://doi.org/10.1007/bf02100050), *The analogues of entropy and of Fisher's information measure in free probability theory, I*; [Voiculescu 1994](https://doi.org/10.1007/bf01231539), *The analogues of entropy and of Fisher's information measure in free probability theory, II*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*


### Maassen Representation and Boundary Support Criteria for Boolean Convolution

`PaperLib.Probability.FreeProbability.BooleanConvolution.Maassen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/BooleanConvolution/Maassen.lean) · 13 public theorems · 1 definitions · 616 lines

Flags: 1 formalization caveat

This module develops the Maassen map `ρ ↦ Φ(ρ)` assigning to each Borel probability measure `ρ` on `ℝ` the unique Borel probability measure `μ = Φ(ρ)` whose reciprocal Cauchy transform satisfies `F_μ(z) = z - G_ρ(z)` (equivalently `K_μ(z) = G_ρ(z)`) on the upper half-plane `ℂ⁺`, together with:

1. Exact first and second moments `∫ x dμ = 0` and `∫ x^2 dμ = 1` for every `μ = Φ(ρ)`, and the canonical symmetric Bernoulli witness `Φ(δ_0) = symBernoulli`.
2. Conjugacy under normalized Boolean powers: `D_{1/√n} (Φ(ρ)^{⊎ n}) = Φ(D_{1/√n} ρ)`.
3. Elementary Stieltjes–Perron boundary vanishing and simple-pole atom extraction criteria (used to analyze atomic measures and spectral gaps in Boolean convolution).

**Main declarations**

- `PaperLib.ProbabilityTheory.maassenMeasure`: the Maassen image `Φ(ρ)` characterized by `F_{Φ(ρ)}(z) = z - G_ρ(z)` on `ℂ⁺`.
- `PaperLib.ProbabilityTheory.recipCauchyTransform_maassenMeasure`, `PaperLib.ProbabilityTheory.eq_maassenMeasure_of_recipCauchyTransform`, `PaperLib.ProbabilityTheory.selfEnergy_maassenMeasure`: analytic characterizations of `Φ(ρ)`.
- `PaperLib.ProbabilityTheory.recipCauchyTransform_symBernoulli`, `PaperLib.ProbabilityTheory.maassenMeasure_dirac_zero`: explicit evaluation `F_b(z) = z - z⁻¹` and `Φ(δ_0) = symBernoulli`.
- `PaperLib.ProbabilityTheory.normalizedBooleanPow_maassenMeasure`: conjugacy `(booleanConvPow (maassenMeasure ρ) n).map ((1 / √n) * ·) =` `maassenMeasure (ρ.map ((1 / √n) * ·))`.
- `PaperLib.ProbabilityTheory.integrable_sq_maassenMeasure`, `PaperLib.ProbabilityTheory.integral_id_maassenMeasure`, `PaperLib.ProbabilityTheory.integral_sq_maassenMeasure`: every `Φ(ρ)` has finite second moment with mean `0` and variance `1`.
- `PaperLib.ProbabilityTheory.measure_Icc_eq_zero_of_continuousOn_cauchyTransform_im_zero`: if `G_μ` extends continuously to `[a, b] × [0, d]` with zero imaginary part on `[a, b]`, then `μ([a, b]) = 0`.
- `PaperLib.ProbabilityTheory.measureReal_singleton_eq_inv_deriv_of_recipCauchyTransform_hasDerivAt` states that if `F_μ` extends to `F` with `F(ξ) = 0` and `HasDerivAt F d ξ` (`d > 0`), then `μ.real {ξ} = d⁻¹`.

**Literature-linked results**

- *theorem, exact match* — Self-energy characterization K_mu = G_rho, centered unit-variance moment identities, normalized Boolean power invariance, and boundary atom/interval criteria for Maassen measures. (13 declarations; Maassen 1992; Speicher & Woroudi 1997; Belinschi & Nica 2007)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*; [Belinschi & Nica 2007](https://doi.org/10.1016/j.aim.2007.06.015), *Eta-series and a Boolean Bercovici-Pata bijection for bounded k-tuples*


### Vector States, Spectral Laws, and the Operator–Boolean Convolution Theorem

`PaperLib.Probability.FreeProbability.BooleanConvolution.OperatorLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/BooleanConvolution/OperatorLaw.lean) · 47 public theorems · 11 definitions · 1,265 lines

This module develops the operator-algebraic realization of analytic Boolean convolution for bounded self-adjoint operators on a complex Hilbert space `H`. Given a vector `ξ : H` and a bounded self-adjoint operator `X : H →L[ℂ] H`, the vector state `φ_ξ(T) = ⟪ξ, T ξ⟫_ℂ` and the diagonal spectral measure `spectralLaw X hX ξ = (X.realSpectralPVM hX).diag ξ` satisfy the moment identity `∫ x ^ k d(spectralLaw X hX ξ) = φ_ξ(X ^ k)` for all `k : ℕ`, with topological support contained in `[-‖X‖, ‖X‖]`. Using the convergent resolvent power series at infinity and analytic continuation on `ℂ⁺`, we establish moment uniqueness for bounded-support finite Borel measures on `ℝ`, deduce covariance of `spectralLaw` under real scalar multiplication, negation, parity symmetry, and squaring, and prove Speicher–Woroudi's theorem: the spectral law of the sum of Boolean independent self-adjoint operators in a unit vector state is the Boolean convolution of their individual spectral laws. Finally, we construct an explicit non-commuting pair of Boolean independent self-adjoint operators on `EuclideanSpace ℂ (Fin 3)` with Rademacher spectral laws.

**Main declarations**

- `PaperLib.ProbabilityTheory.vectorState`: the vector functional `T ↦ ⟪ξ, T ξ⟫_ℂ` on `H →L[ℂ] H`.
- `PaperLib.ProbabilityTheory.spectralLaw`: the real spectral distribution `(X.realSpectralPVM hX).diag ξ` of a bounded self-adjoint operator `X` in the vector `ξ`.
- `PaperLib.ProbabilityTheory.isProbabilityMeasure_spectralLaw`, `PaperLib.ProbabilityTheory.spectralLaw_compl_Icc_norm_eq_zero`, `PaperLib.ProbabilityTheory.isBounded_support_spectralLaw`, `PaperLib.ProbabilityTheory.spectralLaw_zero`: normalization, compact support in `[-‖X‖, ‖X‖]`, and evaluation at `0`.
- `PaperLib.ProbabilityTheory.integrable_pow_spectralLaw`, `PaperLib.ProbabilityTheory.integral_ofReal_pow_spectralLaw`, `PaperLib.ProbabilityTheory.ofReal_integral_pow_spectralLaw`: integrability and operator-moment identities.
- `PaperLib.ProbabilityTheory.eq_of_moments_eq_of_isBounded_support`: finite Borel measures on `ℝ` with bounded support and equal moments coincide.
- `PaperLib.ProbabilityTheory.spectralLaw_smul_real`, `PaperLib.ProbabilityTheory.spectralLaw_neg`, `PaperLib.ProbabilityTheory.isNegInvariant_spectralLaw_iff`, `PaperLib.ProbabilityTheory.spectralLaw_sq`: pushforward and symmetry laws for `spectralLaw`.
- `PaperLib.ProbabilityTheory.nonUnitalAlgebra_adjoin_singleton_eq_toNonUnitalSubalgebra`, `PaperLib.ProbabilityTheory.isBooleanIndependentElements_vectorState_iff`, `PaperLib.ProbabilityTheory.IsBooleanIndependentElements.smul_real`: star-subalgebra equivalence and scalar rescaling stability for Boolean independent self-adjoint operators.
- `PaperLib.ProbabilityTheory.hasSum_selfEnergy_spectralLaw`, `PaperLib.ProbabilityTheory.selfEnergy_spectralLaw_sum`, `PaperLib.ProbabilityTheory.spectralLaw_add`, `PaperLib.ProbabilityTheory.spectralLaw_sum_eq_booleanConvPow`: Boolean cumulant expansion of the self-energy and Speicher–Woroudi's operator–Boolean convolution theorem.
- `PaperLib.ProbabilityTheory.booleanSwapVec`, `PaperLib.ProbabilityTheory.booleanSwapLeft`, `PaperLib.ProbabilityTheory.booleanSwapRight`, `PaperLib.ProbabilityTheory.isBooleanIndependentElements_booleanSwap`, `PaperLib.ProbabilityTheory.spectralLaw_booleanSwapLeft`, `PaperLib.ProbabilityTheory.spectralLaw_booleanSwapRight`: concrete non-commuting Boolean independent Rademacher operators on `EuclideanSpace ℂ (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Compact-support moment uniqueness for spectral laws, Speichers's operator-sum theorem identifying the spectral law of a sum of Boolean-independent self-adjoint operators with Boolean convolution, and explicit noncommuting Rademacher witnesses. (47 declarations; Speicher & Woroudi 1997; Franz 2009)

**Sources**: [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*; [Franz 2009](https://doi.org/10.1512/iumj.2009.58.3578), *Monotone and boolean convolutions for non-compactly supported probability measures*


### Continuous Boolean Convolution Powers, Symmetric Squares, and the Boolean Central Limit Flow

`PaperLib.Probability.FreeProbability.BooleanConvolution.RealPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/BooleanConvolution/RealPower.lean) · 79 public theorems · 9 definitions · 1,450 lines

Flags: 4 formalization caveats

This module develops continuous Boolean convolution powers `μ^{⊎ t}` (`0 ≤ t`), finite-family Boolean convolution `⊎_{i ∈ A} μ_i`, symmetric square pushforwards `μ^{(2)} = μ.map (· ^ 2)` and negative-axis Stieltjes calculus on `[0, ∞)`, the inverse Maassen representation `Φ⁻¹` on centered unit-variance laws `P_{0,1}(ℝ)` with fourth-moment identities, and the continuous-time Boolean central limit flow `μ_t = D_{t^{-1/2}}(μ^{⊎ t})` converging weakly to the Rademacher law as `t → +∞`.

**Main declarations**

- `PaperLib.ProbabilityTheory.symBernoulli_eq_rademacherMeasure`, `PaperLib.ProbabilityTheory.isNegInvariant_booleanConv`: bridge identifying `symBernoulli` with `TauCeti.Probability.rademacherMeasure` and symmetry preservation under Boolean convolution.
- `PaperLib.ProbabilityTheory.booleanConvRealPow`: continuous Boolean convolution power `μ^{⊎ t}` (`0 ≤ t`) characterized by `F_{μ^{⊎ t}}(z) = z - t * K_μ(z)` on `ℂ⁺`, with `booleanConvRealPow_add`, `booleanConvRealPow_mul`, `booleanConvRealPow_map_mul`, and `isNegInvariant_booleanConvRealPow`.
- `PaperLib.ProbabilityTheory.finsetBooleanConv`: finite-set Boolean convolution `⊎_{i ∈ A} μ_i` over any `Finset ι`, with `selfEnergy_finsetBooleanConv`, `finsetBooleanConv_insert`, `finsetBooleanConv_union`, and `finsetBooleanConv_const`.
- `PaperLib.ProbabilityTheory.sqMap`, `PaperLib.ProbabilityTheory.cauchyTransform_eq_mul_cauchyTransform_sqMap`, `PaperLib.ProbabilityTheory.sqMap_booleanConv`, `PaperLib.ProbabilityTheory.sqMap_finsetBooleanConv`: square pushforward `x ↦ x ^ 2` and `(μ ⊎ ν)^{(2)} = μ^{(2)} ⊎ ν^{(2)}` for symmetric laws.
- `PaperLib.ProbabilityTheory.negCauchy`, `PaperLib.ProbabilityTheory.negSelfEnergy`, `PaperLib.ProbabilityTheory.monotoneOn_negSelfEnergy`, `PaperLib.ProbabilityTheory.booleanConvRealPow_Iio_zero`, `PaperLib.ProbabilityTheory.negCauchy_booleanConvRealPow`: negative-axis Stieltjes transform and self-energy for laws supported on `[0, ∞)` and preservation of `[0, ∞)` support.
- `PaperLib.ProbabilityTheory.maassenInvMeasure`: inverse Maassen map `Φ⁻¹(μ)` for `μ ∈ P_{0,1}(ℝ)` with `maassenMeasure_maassenInvMeasure`, `maassenInvMeasure_maassenMeasure`, and fourth-moment identities `integrable_sq_maassenInvMeasure`, `integral_id_maassenInvMeasure`, `integral_sq_maassenInvMeasure`, `sub_one_sub_sq_integral_cube_nonneg`.
- `PaperLib.ProbabilityTheory.booleanCLTFlow`, `PaperLib.ProbabilityTheory.booleanCLTFlowProb`, `PaperLib.ProbabilityTheory.booleanCLTFlow_booleanCLTFlow`, `PaperLib.ProbabilityTheory.booleanCLTFlow_maassenMeasure`, `PaperLib.ProbabilityTheory.tendsto_booleanCLTFlowProb`: the Boolean central limit semigroup and weak convergence to `TauCeti.Probability.rademacherMeasure`.

**Literature-linked results**

- *theorem, exact match* — Universal Boolean infinite divisibility and semigroup laws for mu^(uplus t), Maassen bijection invertibility on centered unit-variance laws, and weak convergence of the Boolean CLT flow to the Rademacher law. (79 declarations; Speicher & Woroudi 1997; Belinschi & Bercovici 2004; Belinschi & Nica 2007; Maassen 1992)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*; [Speicher & Woroudi 1997](https://doi.org/10.1090/fic/012/13), *Boolean convolution*; [Belinschi & Bercovici 2004](https://doi.org/10.1007/s00209-004-0671-y), *Atoms and regularity for measures in a partially defined free convolution semigroup*; [Maassen 1992](https://doi.org/10.1016/0022-1236(92)90055-n), *Addition of freely independent random variables*; [Belinschi & Nica 2007](https://doi.org/10.1016/j.aim.2007.06.015), *Eta-series and a Boolean Bercovici-Pata bijection for bounded k-tuples*


### Noncrossing Cumulant, Voiculescu `R`/`S`-Transform, and Fock-Space Interoperability Bridges

`PaperLib.Probability.FreeProbability.CumulantInterop.TransformFockBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/CumulantInterop/TransformFockBridge.lean) · 37 public theorems · 2 definitions · 829 lines

This module establishes cross-stack bridges between noncrossing partition free cumulants (`TauCeti.freeCumulant`), full Fock-space creation and annihilation operators (`ProbabilityTheory.fockCoordCreation`, `ProbabilityTheory.fockCoordAnnihilation`, `ProbabilityTheory.fockField`), Voiculescu's formal `R`-series (`TauCeti.rSeries`) and boxed `S`-series (`TauCeti.sSeries`, `PowerSeries.boxedSSeries`), classical free probability laws (semicircular, free Bernoulli, and free Poisson / Marchenko–Pastur), and polar decompositions linking `TauCeti.IsCircular` with `ProbabilityTheory.IsHaarUnitary`.

**Main declarations**

- `Probability.FreeProbability.CumulantInterop.fockInner_fockAnnihilation_left`, `Probability.FreeProbability.CumulantInterop.fockInner_fockField_symm`, `Probability.FreeProbability.CumulantInterop.fockInner_fockCoordField_symm`, `Probability.FreeProbability.CumulantInterop.fockCreationAnnihilation_semicircle_moments`, `Probability.FreeProbability.CumulantInterop.semicircle_freeCumulant_eq_ite_two`, `Probability.FreeProbability.CumulantInterop.isSemicircular_iff_rSeries_eq`, `Probability.FreeProbability.CumulantInterop.isSemicircular_iff_momentSeries_quadratic`: formal self-adjointness of `ℓ + ℓ*` with respect to the Fock word pairing, Catalan even moments, noncrossing free cumulants `κ_n = δ_{n,2}`, and `R`-series / quadratic moment-series characterizations of semicircular elements.
- `Probability.FreeProbability.CumulantInterop.reciprocalCauchySeries`, `Probability.FreeProbability.CumulantInterop.reciprocalCauchyInverseSeries`, `reciprocalCauchyInverseSeries_mul_freeCumulantSeries`, `Probability.FreeProbability.CumulantInterop.rTransform_from_tauCeti_freeCumulants`: formal reciprocal Cauchy series `U(X) = X · M(X)`, its compositional inverse `U^{⟨-1⟩}(X)`, Voiculescu's identity `U^{⟨-1⟩}(X) (1 + X R(X)) = X`, and characterizations of Voiculescu's `R`-transform from `TauCeti.freeCumulant`.
- `Probability.FreeProbability.CumulantInterop.rTransform_sTransform_lagrange_duality`, `Probability.FreeProbability.CumulantInterop.eq_sSeries_iff_mul_rSeries_subst_eq_one`, `Probability.FreeProbability.CumulantInterop.eq_rSeries_iff_mul_sSeries_subst_eq_one`, `Probability.FreeProbability.CumulantInterop.hasBernoulliMoments_rSeries_quadratic`, `Probability.FreeProbability.CumulantInterop.isSemicircular_add_algebraMap_sSeries_quadratic`, `Probability.FreeProbability.CumulantInterop.freePoisson_marchenkoPastur_cumulants`: formal Lagrange functional-inverse duality `S(X) R(X S(X)) = 1` and `R(X) S(X R(X)) = 1` between Voiculescu's `R`-series and `S`-series, recovering free Bernoulli, shifted semicircle, and Marchenko–Pastur / free Poisson transforms and cumulants.
- `Probability.FreeProbability.CumulantInterop.isCircular_iff_isRDiagonal_and_determining`, `Probability.FreeProbability.CumulantInterop.isFreePoisson_mul_star_of_isCircular`, `Probability.FreeProbability.CumulantInterop.circular_haarUnitary_polar_bridge`, `Probability.FreeProbability.CumulantInterop.isCircular_mul_of_isStarFreelyIndependentElements`: `R`-diagonal characterization of circular elements, Marchenko–Pastur norm-square laws, and Voiculescu's polar decomposition equivalence between circular elements and star-free products of Haar unitaries with self-adjoint semicircular or quarter-circular radial parts.

**Literature-linked results**

- *theorem, exact match* — Proves semicircle, Marchenko-Pastur, Bernoulli, circular, and Haar-unitary polar bridges between Fock-space operators, noncrossing free cumulants, and formal R- and S-series. (37 declarations; Voiculescu 1986; Speicher 1994; Haagerup & Larsen 2000)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Voiculescu 1986](https://doi.org/10.1016/0022-1236(86)90062-5), *Addition of certain non-commuting random variables*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*; [Haagerup & Larsen 2000](https://doi.org/10.1006/jfan.2000.3610), *Brown's Spectral Distribution Measure for R-Diagonal Elements in Finite von Neumann Algebras*


### Even Random Variables, Square Free Cumulants, and R-Diagonal Adjoint Products

`PaperLib.Probability.FreeProbability.Even` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/Even.lean) · 53 public theorems · 10 definitions · 1,012 lines

Parity-symmetric (even) noncommutative random variables over commutative rings, their odd-cumulant characterization, closure under scaling, negation, and free sums, and the rotated interval-pairing bijection on `NC(2 * n)` evaluating cumulants of `a * star a` (`R`-diagonal `a`) and `a ^ 2` (even `a`, without `StarRing`).

**Main declarations**

- `ProbabilityTheory.IsEvenElement`, `ProbabilityTheory.evenFreeCumulantSeries`, `TauCeti.rDiagonalSeries`: even elements, even cumulant series, and `R`-diagonal series.
- `ProbabilityTheory.isEvenElement_iff_freeCumulant_two_mul_add_one`, `TauCeti.IsFreelyIndependent.isEvenElement_sum`: odd-cumulant criterion and free-sum closure.
- `TauCeti.NoncrossingPartition.pairComap`, `TauCeti.NoncrossingPartition.evenBlockSupPairEquiv`, `TauCeti.freeCumulant_mul_pair_eq_sum`: adjacent-pair pullback, product-of-pairs cumulant formula, and rotated bijection `{σ ∈ NC(2 * n) // σ ⊔ τ_n = ⊤ ∧ ∀ D ∈ σ.1.parts, Even #D} ≃ NC(n)`.
- `TauCeti.IsRDiagonal.freeCumulantSeries_mul_star`, `TauCeti.IsRDiagonal.rDiagonalSeries_eq_iff`: cumulants, series, and symmetry of `a * star a` and `star a * a` for `R`-diagonal `a`.
- `ProbabilityTheory.IsEvenElement.freeCumulantSeries_sq`, `ProbabilityTheory.IsEvenElement.momentSeries_sq`, `TauCeti.IsSemicircular.freeCumulant_sq_const`, `TauCeti.isRDiagonal_iff_of_isSelfAdjoint`: square boxed-convolution formulas, semicircular square cumulants, and selfadjoint `R`-diagonal degeneracy.

**Literature-linked results**

- *theorem, exact match* — Proves odd-cumulant characterizations of even elements, closure under free addition, and noncrossing pairing formulas for free cumulants of squares and R-diagonal adjoint products. (53 declarations; Nica & Speicher 1996; Haagerup & Larsen 2000)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Nica & Speicher 1996](https://doi.org/10.1353/ajm.1996.0034), *On the multiplication of free N-tuples of noncommutative random variables*; [Haagerup & Larsen 2000](https://doi.org/10.1006/jfan.2000.3610), *Brown's Spectral Distribution Measure for R-Diagonal Elements in Finite von Neumann Algebras*


### Hilbert Full Fock Space, Cuntz–Toeplitz Operators, and Left Matrix Action

`PaperLib.Probability.FreeProbability.FockHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/FockHilbert.lean) · 54 public theorems · 16 definitions · 926 lines

Hilbert-space full Fock space `lp (fun _ : List (Fin n) ↦ ℂ) 2` and matrix-valued full Fock Hilbert space `lp (fun _ : Fin m × List (Fin n) ↦ ℂ) 2`, isometric vacuum embedding, bounded left and right creation and annihilation operators, Cuntz–Toeplitz relations, left–right commutation identities, and left matrix multiplication operators `A ⊗ 1`.

**Main declarations**

- `ProbabilityTheory.FockHilbert`, `ProbabilityTheory.MatrixFockHilbert`: the scalar and `m × m` matrix-valued `ℓ²` full Fock Hilbert spaces over `Fin n`.
- `ProbabilityTheory.fockMatrixVacuumEmb`: isometric vacuum embedding `EuclideanSpace ℂ (Fin m) →L[ℂ] MatrixFockHilbert m n`.
- `ProbabilityTheory.fockMatrixLeftCreation`, `ProbabilityTheory.fockMatrixLeftAnnihilation`, `ProbabilityTheory.fockMatrixRightCreation`, `ProbabilityTheory.fockMatrixRightAnnihilation`: bounded left and right creation/annihilation operators, adjoint identities, Cuntz–Toeplitz relations, and left–right commutation identities.
- `ProbabilityTheory.fockMatrixMul`: left matrix multiplication operator `A ⊗ 1` on `MatrixFockHilbert m n`, algebraic homomorphism properties, Hilbert-space adjoint identity `(A ⊗ 1)* = Aᴴ ⊗ 1`, positivity for positive semidefinite `A`, and upper quadratic-form bound by `maxEigenvalue`.

**Literature-linked results**

- *theorem, close match* — Proves isometric norms, adjointness, Cuntz-Toeplitz projection identities, left-right commutation relations, and Hermitian spectral bounds on matrix-valued full Fock space. (54 declarations; Cuntz 1977; Lehner 1999)

**Sources**: [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Cuntz 1977](https://doi.org/10.1007/bf01625776), *Simple C*-algebra generated by isometries*; [Lehner 1999](https://doi.org/10.1353/ajm.1999.0022), *Computing norms of free operators with matrix coefficients*


### Full Fock Space Operators, Cuntz–Toeplitz Algebra, and Free Field Realizations

`PaperLib.Probability.FreeProbability.FockSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/FockSpace.lean) · 71 public theorems · 16 definitions · 998 lines

Flags: 1 formalization caveat

Voiculescu's operator model on the algebraic full Fock space `FreeAlgebra R ι` over a commutative semiring or ring `R`, with word basis `FreeAlgebra.basisFreeMonoid R ι` and vacuum vector `1`.

**Main declarations**

- `ProbabilityTheory.fockAugmentation`, `ProbabilityTheory.fockVacuumExpectation`: vacuum augmentation `FreeAlgebra R ι →ₐ[R] R` (`FreeAlgebra.lift R 0`) and normalized vacuum expectation `T ↦ fockAugmentation R ι (T 1)` on `Module.End R (FreeAlgebra R ι)`.
- `ProbabilityTheory.fockCreation`, `ProbabilityTheory.fockCoordCreation`, `ProbabilityTheory.fockAnnihilation`, `ProbabilityTheory.fockCoordAnnihilation`, `ProbabilityTheory.fockField`, `ProbabilityTheory.fockCoordField`, `ProbabilityTheory.fockFreePoisson`: left creation, annihilation, field, and gauge-Poisson operators on `FreeAlgebra R ι`.
- `ProbabilityTheory.fockAnnihilation_mul_fockCreation`, `ProbabilityTheory.fockVacuumProj`, `ProbabilityTheory.fockInner`: Cuntz–Toeplitz composition relations, idempotent vacuum projection `1 - ∑ i, ℓ_i * ℓ_i*`, symmetric diagonal word pairing, formal adjointness, and non-traciality witness.
- `ProbabilityTheory.fockPureOp`, `ProbabilityTheory.fockWickBlockWeight`, `ProbabilityTheory.fockVacuumExpectation_prod_fockPureOp`, `ProbabilityTheory.freeCumulant_fockPureOp`, `ProbabilityTheory.fockToeplitzSubalgebra`, `ProbabilityTheory.isFreelyIndependent_fockToeplitzSubalgebra`, `ProbabilityTheory.isSemicircularSystem_fockField`, `ProbabilityTheory.isFreePoisson_fockFreePoisson`, `ProbabilityTheory.isFreelyIndependentElements_fockFreePoisson`: Fock Wick pairing formula, free cumulants of pure operators, free independence of coordinate Toeplitz subalgebras `R⟨ℓ_i, ℓ_i*⟩`, semicircular systems, and free Poisson realizations.

**Literature-linked results**

- *theorem, exact match* — Proves Cuntz-Toeplitz relations, noncrossing Wick expectation and cumulant formulas, semicircular system freeness, two-mode circular realizations, and free Poisson laws. (71 declarations; Voiculescu 1986; Speicher 1994; Cuntz 1977)

**Sources**: [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu 1986](https://doi.org/10.1016/0022-1236(86)90062-5), *Addition of certain non-commuting random variables*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*; [Cuntz 1977](https://doi.org/10.1007/bf01625776), *Simple C*-algebra generated by isometries*


### Free Bernoulli Moments, Symmetric Rademacher Elements, and Free Arcsine Sums

`PaperLib.Probability.FreeProbability.FreeBernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/FreeBernoulli.lean) · 24 public theorems · 6 definitions · 697 lines

This module defines algebraic Bernoulli moments and symmetric Rademacher elements in unital algebras equipped with linear expectation functionals, computes the rational moment series and Voiculescu $S$-series of Bernoulli variables, and proves that sums of two freely independent symmetric Rademacher or symmetric Bernoulli idempotent elements have central-binomial moments matching the rescaled arcsine distribution on $[0, 2]$.

**Main declarations**

- `ProbabilityTheory.HasBernoulliMoments`: algebraic Bernoulli moment predicate $\varphi(1) = 1 \wedge \forall n \ne 0,\, \varphi(a^n) = \alpha c^n$, with `ProbabilityTheory.hasBernoulliMoments_iff`, `IsIdempotentElem.hasBernoulliMoments`, `ProbabilityTheory.HasBernoulliMoments.smul`, and `ProbabilityTheory.exists_hasBernoulliMoments_and_not`.
- `ProbabilityTheory.IsSymmetricRademacher`: algebraic symmetric Rademacher predicate $\varphi(1) = 1 \wedge u^2 = 1 \wedge \varphi(u) = 0$, with `ProbabilityTheory.isSymmetricRademacher_iff`, parity moment evaluations, `ProbabilityTheory.IsSymmetricRademacher.neg`, `ProbabilityTheory.isSymmetricRademacher_two_smul_sub_one`, and `ProbabilityTheory.exists_isSymmetricRademacher_and_not`.
- `ProbabilityTheory.HasBernoulliMoments.one_sub_C_mul_X_mul_momentSeries`, `ProbabilityTheory.HasBernoulliMoments.sSeries_eq`, and `ProbabilityTheory.HasBernoulliMoments.C_add_X_mul_sSeries`: rational moment series and $S$-series identities for Bernoulli elements.
- `ProbabilityTheory.IsSymmetricRademacher.apply_add_pow_two_mul_add_one`, `ProbabilityTheory.IsSymmetricRademacher.apply_add_pow_two_mul`, `ProbabilityTheory.apply_add_pow_of_isIdempotentElem_free`, and `ProbabilityTheory.integral_two_mul_pow_arcsineMeasure`: central-binomial moments for free Rademacher and symmetric Bernoulli sums and their arcsine integral realization over $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves rational moment and S-series identities for Bernoulli elements and evaluates moments of freely independent sums of symmetric Rademacher and idempotent elements against the arcsine law. (24 declarations; Voiculescu 1986; Nica & Speicher 1996)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*; [Voiculescu 1986](https://doi.org/10.1016/0022-1236(86)90062-5), *Addition of certain non-commuting random variables*; [Nica & Speicher 1996](https://doi.org/10.1353/ajm.1996.0034), *On the multiplication of free N-tuples of noncommutative random variables*


### Haar Unitary Elements, Group Symmetries, Polar R-Diagonality, and Conjugation Freeness

`PaperLib.Probability.FreeProbability.HaarUnitary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/HaarUnitary.lean) · 60 public theorems · 8 definitions · 1,036 lines

Haar unitaries in unital `⋆`-algebras over commutative semirings and rings, universal `⋆`-word laws, group symmetries, Laurent models on `AddMonoidAlgebra R ℤ`, `R`-diagonality with signed Catalan cumulants, polar `R`-diagonality, and `ℤ`-freeness of conjugates without traciality.

**Main declarations**

- `ProbabilityTheory.IsHaarUnitary`, `ProbabilityTheory.IsHaarUnitary.toUnitary`, `ProbabilityTheory.IsHaarUnitary.toUnits`, `Unitary.prod_map_bool_ite`, `ProbabilityTheory.IsHaarUnitary.starDistribution_eq`: Haar unitaries and universal `⋆`-law.
- `ProbabilityTheory.IsHaarUnitary.star`, `ProbabilityTheory.IsHaarUnitary.zpow_of_ne_zero`, `TauCeti.IsFreelyIndependent.isHaarUnitary_mul_of_mem_unitary`, `AddMonoidAlgebra.groupStarRing`, `ProbabilityTheory.laurentIdFunctional`, `ProbabilityTheory.exists_isHaarUnitary_and_not`: group permanence and Laurent witnesses.
- `ProbabilityTheory.IsHaarUnitary.isRDiagonal`, `ProbabilityTheory.IsHaarUnitary.rDiagonalSeries`, `ProbabilityTheory.IsHaarUnitary.rDiagonalDeterminingSequence`, `TauCeti.IsFreelyIndependent.isRDiagonal_mul_right`, `TauCeti.IsFreelyIndependent.rDiagonalSeries_mul_of_isSelfAdjoint`: `R`-diagonality and polar products.
- `ProbabilityTheory.conjUnitPowSubalgebra`, `TauCeti.IsFreelyIndependent.apply_zpow_mul_zpow_neg`, `TauCeti.IsFreelyIndependent.conjUnitPowSubalgebra`: expectation invariance and `ℤ`-freeness of integer-power conjugated subalgebras without traciality.

**Literature-linked results**

- *theorem, exact match* — Proves star-word characterizations, closure under free unitary multiplication, Laurent Haar-unitary realizations, R-diagonality with Catalan determining series, and freeness of unitarily conjugated subalgebras. (60 declarations; Voiculescu 1991; Haagerup & Larsen 2000)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Voiculescu 1991](https://doi.org/10.1007/bf01245072), *Limit laws for random matrices and free products*; [Haagerup & Larsen 2000](https://doi.org/10.1006/jfan.2000.3610), *Brown's Spectral Distribution Measure for R-Diagonal Elements in Finite von Neumann Algebras*


### Asymptotic Freeness and Asymptotic Infinitesimal Freeness

`PaperLib.Probability.FreeProbability.Infinitesimal.Asymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/Infinitesimal/Asymptotic.lean) · 63 public theorems · 7 definitions · 944 lines

Asymptotic moment convergence, asymptotic freeness, and asymptotic infinitesimal freeness in varying unital algebras over a commutative topological ring `R`:

1. Infinitesimal criteria (`isInfinitesimalFreeElements_jointDistribution_iff`, `isInfinitesimalFreeElements_iff_freeCumulant_eq_zero`) via Tseng's dual-number bridge.
2. `TendstoInInfinitesimalMoments`, functoriality, polynomial convergence/substitutions, limit normalization, `*`-moment compatibility, and `existsUnique_tendstoInInfinitesimalMoments`.
3. `IsAsymptoticallyFree`, `IsAsymptoticallyInfinitesimallyFree`, realization equivalences, functoriality, and subsingletons.
4. Noncrossing moment–cumulant criteria (`ncBlockCumulant`, `ncFreeMomentSum`, `ncInfFreeMomentSum`, `isAsymptoticallyFree_of_tendsto_sum_nc`, `isAsymptoticallyInfinitesimallyFree_of_tendsto_sum_nc`).
5. Positive `DualNumber ℚ` / `ℚ` witness and `Polynomial ℚ` / `ℚ` separation witness.

**Main declarations**

- `PaperLib.ProbabilityTheory.isInfinitesimalFreeElements_jointDistribution_iff`, `PaperLib.ProbabilityTheory.isInfinitesimalFree_adjoin_of_freeCumulant_eq_zero`, `PaperLib.ProbabilityTheory.isInfinitesimalFreeElements_iff_freeCumulant_eq_zero`.
- `PaperLib.ProbabilityTheory.TendstoInInfinitesimalMoments`, `PaperLib.ProbabilityTheory.TendstoInInfinitesimalMoments.tendsto_infJointDistribution`, `PaperLib.ProbabilityTheory.TendstoInInfinitesimalMoments.subst`, `PaperLib.ProbabilityTheory.TendstoInInfinitesimalMoments.apply'_one_eq_zero`, `PaperLib.ProbabilityTheory.existsUnique_tendstoInInfinitesimalMoments`.
- `PaperLib.ProbabilityTheory.IsAsymptoticallyFree`, `PaperLib.ProbabilityTheory.isAsymptoticallyFree_iff_exists_algebra`, `PaperLib.ProbabilityTheory.IsAsymptoticallyInfinitesimallyFree`, `PaperLib.ProbabilityTheory.isAsymptoticallyInfinitesimallyFree_iff_exists_algebra`, `PaperLib.ProbabilityTheory.ncBlockCumulant`, `PaperLib.ProbabilityTheory.ncFreeMomentSum`, `PaperLib.ProbabilityTheory.ncInfFreeMomentSum`, `PaperLib.ProbabilityTheory.isAsymptoticallyFree_of_tendsto_sum_nc`, `PaperLib.ProbabilityTheory.isAsymptoticallyInfinitesimallyFree_of_tendsto_sum_nc`, `PaperLib.ProbabilityTheory.exists_isAsymptoticallyInfinitesimallyFree_dualNumber`, `exists_isAsymptoticallyFree_and_not_isAsymptoticallyInfinitesimallyFree` (in `PaperLib.ProbabilityTheory`).

**Literature-linked results**

- *theorem, related* — Convergence in infinitesimal moments and ordinary moments for noncommutative random variable tuples. (13 declarations; Shlyakhtenko 2018; Belinschi & Shlyakhtenko 2012)
- *theorem, related* — Convergence in infinitesimal moments and ordinary moments for noncommutative random variable tuples. (12 declarations; Shlyakhtenko 2018; Belinschi & Shlyakhtenko 2012)
- *theorem, related* — Cumulant characterization and stability of asymptotic freeness and asymptotic infinitesimal freeness. (13 declarations; Shlyakhtenko 2018; Belinschi & Shlyakhtenko 2012; Voiculescu 1991)
- *theorem, related* — Cumulant characterization and stability of asymptotic freeness and asymptotic infinitesimal freeness. (13 declarations; Shlyakhtenko 2018; Belinschi & Shlyakhtenko 2012; Voiculescu 1991)
- *theorem, related* — Cumulant characterization and stability of asymptotic freeness and asymptotic infinitesimal freeness. (12 declarations; Shlyakhtenko 2018; Belinschi & Shlyakhtenko 2012; Voiculescu 1991)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Shlyakhtenko 2018](https://doi.org/10.1512/iumj.2018.67.7294), *Free probability of type B and asymptotics of finite-rank perturbations of random matrices*; [Belinschi & Shlyakhtenko 2012](https://doi.org/10.1353/ajm.2012.0003), *Free probability of type B : analytic interpretation and applications*; [Voiculescu 1991](https://doi.org/10.1007/bf01245072), *Limit laws for random matrices and free products*


### Infinitesimal Free Probability: Dual-Number Bridge, Independence, and Infinitesimal Elements

`PaperLib.Probability.FreeProbability.Infinitesimal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/Infinitesimal/Basic.lean) · 70 public theorems · 9 definitions · 1,067 lines

Core algebraic foundations of infinitesimal free probability following Belinschi–Shlyakhtenko (2012), Février–Nica (2010), and Tseng's dual-number / upper-triangular Toeplitz bridge (2022).

**Main declarations**

- `PaperLib.ProbabilityTheory.dualFunctionalPair`, `PaperLib.ProbabilityTheory.DualToeplitz.dualAlgebraMap`, `PaperLib.ProbabilityTheory.DualToeplitz.dualAlgebra`, `PaperLib.ProbabilityTheory.dualMatrixFunctional`, `PaperLib.ProbabilityTheory.dualSubalgebra`, `PaperLib.ProbabilityTheory.dualNonUnitalSubalgebra`: dual-number bridge for functionals and unital / non-unital subalgebras.
- `PaperLib.ProbabilityTheory.IsInfinitesimalFree`, `PaperLib.ProbabilityTheory.IsInfinitesimalFreeElements`, `PaperLib.ProbabilityTheory.IsStarInfinitesimalFreeElements`: infinitesimal free independence for subalgebras, elements, and `*`-elements, with functoriality and subsingleton lemmas.
- `PaperLib.ProbabilityTheory.isInfinitesimalFree_iff_dualMatrix`: Tseng's dual-number characterization identifying infinitesimal freeness of `B` for `(φ, φ')` with ordinary `TauCeti.IsFreelyIndependent` of `dualSubalgebra ∘ B` for `dualMatrixFunctional φ φ'`.
- `PaperLib.ProbabilityTheory.IsInfinitesimalFree.apply'_mul_of_ne`, `PaperLib.ProbabilityTheory.IsInfinitesimalFreeElements.apply'_mul_of_ne`: infinitesimal mixed-moment product rule `φ' (a * b) = φ' a * φ b + φ a * φ' b`.
- `PaperLib.ProbabilityTheory.IsInfinitesimalElement`, `PaperLib.ProbabilityTheory.IsInfinitesimalElement.smul`, `PaperLib.ProbabilityTheory.IsInfinitesimalElement.neg`, `PaperLib.ProbabilityTheory.isInfinitesimalElement_zero`, `PaperLib.ProbabilityTheory.IsInfinitesimalElement.momentSeries_eq_one`, `PaperLib.ProbabilityTheory.IsInfinitesimalElement.freeCumulant_const_eq_zero`, `PaperLib.ProbabilityTheory.IsInfinitesimalElement.freeCumulantSeries_eq_one`, `PaperLib.ProbabilityTheory.IsInfinitesimalElement.rSeries_eq_zero`, `PaperLib.ProbabilityTheory.isInfinitesimalElement_iff_freeCumulant_eq_zero`: infinitesimal elements and vanishing of their positive-order free cumulants.
- `PaperLib.ProbabilityTheory.exists_isInfinitesimalElement_dualNumber`, `PaperLib.ProbabilityTheory.exists_not_isInfinitesimalElement_dualNumber`, `PaperLib.ProbabilityTheory.exists_isInfinitesimalFree_dualNumber`, `PaperLib.ProbabilityTheory.exists_isFreelyIndependent_and_not_isInfinitesimalFree`: non-vacuity, non-tautology, and separation witnesses.

**Literature-linked results**

- *theorem, related* — Dual-number functional pairs, Toeplitz matrix maps, and definitions of infinitesimal freeness and *-freeness. (15 declarations; Février & Nica 2010; Belinschi & Shlyakhtenko 2012; Voiculescu, Dykema & Nica 1992)
- *theorem, related* — Dual-number functional pairs, Toeplitz matrix maps, and definitions of infinitesimal freeness and *-freeness. (15 declarations; Février & Nica 2010; Belinschi & Shlyakhtenko 2012; Voiculescu, Dykema & Nica 1992)
- *theorem, related* — Equivalence between infinitesimal freeness and ordinary freeness over dual numbers, functoriality, and alternating centered-product vanishing. (14 declarations; Février & Nica 2010; Belinschi & Shlyakhtenko 2012; Shlyakhtenko 2018)
- *theorem, related* — Equivalence between infinitesimal freeness and ordinary freeness over dual numbers, functoriality, and alternating centered-product vanishing. (14 declarations; Février & Nica 2010; Belinschi & Shlyakhtenko 2012; Shlyakhtenko 2018)
- *theorem, related* — Equivalence between infinitesimal freeness and ordinary freeness over dual numbers, functoriality, and alternating centered-product vanishing. (12 declarations; Février & Nica 2010; Belinschi & Shlyakhtenko 2012; Shlyakhtenko 2018)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Février & Nica 2010](https://doi.org/10.1016/j.jfa.2009.10.010), *Infinitesimal non-crossing cumulants and free probability of type B*; [Belinschi & Shlyakhtenko 2012](https://doi.org/10.1353/ajm.2012.0003), *Free probability of type B : analytic interpretation and applications*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Shlyakhtenko 2018](https://doi.org/10.1512/iumj.2018.67.7294), *Free probability of type B and asymptotics of finite-rank perturbations of random matrices*


### Infinitesimal Boolean Independence and Infinitesimal Boolean Cumulants

`PaperLib.Probability.FreeProbability.Infinitesimal.Boolean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/Infinitesimal/Boolean.lean) · 52 public theorems · 15 definitions · 1,441 lines

This module develops the algebraic and combinatorial theory of infinitesimal Boolean independence and infinitesimal Boolean cumulants following Perales–Tseng (2021) and the upper-triangular Toeplitz / dual-number framework of `PaperLib.Probability.FreeProbability.Infinitesimal.Basic`.

**Main declarations**

- `PaperLib.ProbabilityTheory.IsInfinitesimalBooleanIndependent` and `PaperLib.ProbabilityTheory.IsInfinitesimalBooleanIndependentElements`: infinitesimal Boolean independence for non-unital subalgebras and elements, with functoriality (`mono`, `comp`, `map`, `comap`) and subsingleton stability.
- `PaperLib.ProbabilityTheory.isInfinitesimalBooleanIndependent_iff_dualMatrix`: Perales–Tseng upper-triangular Toeplitz equivalence reducing infinitesimal Boolean independence to ordinary Boolean independence over `DualNumber R`.
- `PaperLib.ProbabilityTheory.infBooleanCumulant` and `PaperLib.ProbabilityTheory.infPartitionBooleanCumulant`: infinitesimal Boolean cumulants $\beta'_s$ and their Leibniz partition extension $\partial \beta_\pi$.
- `PaperLib.ProbabilityTheory.fst_booleanCumulant_dualFunctionalPair`, `PaperLib.ProbabilityTheory.snd_booleanCumulant_dualFunctionalPair`, and `PaperLib.ProbabilityTheory.snd_partitionBooleanCumulant_dualFunctionalPair`: dual-number bridge extracting ordinary and infinitesimal Boolean cumulants from `dualFunctionalPair φ φ'`.
- `PaperLib.ProbabilityTheory.apply'_prod_eq_sum_infPartitionBooleanCumulant` and `PaperLib.ProbabilityTheory.infBooleanCumulant_eq_of_forall_apply'_prod_eq_sum`: infinitesimal Boolean moment–cumulant formula and uniqueness.
- `PaperLib.ProbabilityTheory.infBooleanCumulant_fiberProd` and `PaperLib.ProbabilityTheory.infBooleanCumulant_mul_pair_eq_sum`: infinitesimal Boolean cumulants with products as arguments.
- `PaperLib.ProbabilityTheory.IsInfinitesimalBooleanIndependent.infBooleanCumulant_eq_zero`, `PaperLib.ProbabilityTheory.isInfinitesimalBooleanIndependent_iff_infBooleanCumulant_eq_zero`, `PaperLib.ProbabilityTheory.IsInfinitesimalBooleanIndependent.infBooleanCumulant_sum`, `PaperLib.ProbabilityTheory.IsInfinitesimalBooleanIndependent.infBooleanCumulant_add`, `PaperLib.ProbabilityTheory.IsInfinitesimalBooleanIndependentElements.infBooleanCumulant_sum`, and `PaperLib.ProbabilityTheory.IsInfinitesimalBooleanIndependentElements.infBooleanCumulant_add`: mixed-cumulant characterization and additivity.
- `exists_isInfinitesimalBooleanIndependent_and_not_isInfinitesimalFree` and `exists_isBooleanIndependent_and_not_isInfinitesimalBooleanIndependent` (in `PaperLib.ProbabilityTheory`): non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, related* — Infinitesimal Boolean independence predicates and infinitesimal Boolean cumulants via dual-number bridges. (16 declarations; Perales & Tseng 2021; Celestino, Perales & Ebrahimi-Fard 2021)
- *theorem, related* — Infinitesimal Boolean independence predicates and infinitesimal Boolean cumulants via dual-number bridges. (16 declarations; Perales & Tseng 2021; Celestino, Perales & Ebrahimi-Fard 2021)
- *theorem, related* — Infinitesimal Boolean independence predicates and infinitesimal Boolean cumulants via dual-number bridges. (16 declarations; Perales & Tseng 2021; Celestino, Perales & Ebrahimi-Fard 2021)
- *theorem, related* — Toeplitz dual-matrix equivalence, Leibniz mixed-moment identities, and infinitesimal Boolean moment–cumulant inversion. (4 declarations; Perales & Tseng 2021; Celestino, Perales & Ebrahimi-Fard 2021; Speicher 1994)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Perales & Tseng 2021](https://doi.org/10.1142/s0219025721500193), *On operator-valued infinitesimal Boolean and monotone independence*; [Celestino, Perales & Ebrahimi-Fard 2021](https://doi.org/10.4171/dm/838), *Relations between infinitesimal non-commutative cumulants*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*


### Infinitesimal Free Cumulants, Février–Nica Characterization, and Infinitesimal Series

`PaperLib.Probability.FreeProbability.Infinitesimal.Cumulant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/Infinitesimal/Cumulant.lean) · 66 public theorems · 7 definitions · 1,309 lines

The theory of infinitesimal free cumulants following Février–Nica (2010), Belinschi–Shlyakhtenko (2012), and Tseng's dual-number bridge (2022).

**Main declarations**

- `PaperLib.ProbabilityTheory.infPartitionEval`, `PaperLib.ProbabilityTheory.infPartitionEval_eq_snd_prod`, `PaperLib.ProbabilityTheory.infPartitionMoment`, `PaperLib.ProbabilityTheory.snd_partitionMoment_dualFunctionalPair`: Leibniz partition evaluation and infinitesimal block moments.
- `PaperLib.ProbabilityTheory.infFreeCumulant`, `PaperLib.ProbabilityTheory.infPartitionCumulant`, `PaperLib.ProbabilityTheory.fst_freeCumulant_dualFunctionalPair`, `PaperLib.ProbabilityTheory.snd_freeCumulant_dualFunctionalPair`, `PaperLib.ProbabilityTheory.snd_partitionCumulant_dualFunctionalPair`: infinitesimal free cumulants and their dual-number bridge to `TauCeti.freeCumulant`.
- `PaperLib.ProbabilityTheory.apply'_prod_eq_sum_infPartitionCumulant`, `PaperLib.ProbabilityTheory.apply'_pow_card_eq_sum_infPartitionCumulant`, `PaperLib.ProbabilityTheory.infFreeCumulant_eq_of_forall_apply'_prod_eq_sum`: infinitesimal moment–cumulant formula and uniqueness.
- `PaperLib.ProbabilityTheory.infFreeCumulant_fiberProd`, `PaperLib.ProbabilityTheory.infFreeCumulant_mul_pair_eq_sum`, `PaperLib.ProbabilityTheory.infFreeCumulant_star_comp_rev`, `PaperLib.ProbabilityTheory.isSelfAdjoint_infFreeCumulant_const`: products as arguments and adjoint reversal.
- `PaperLib.ProbabilityTheory.IsInfinitesimalFree.infFreeCumulant_eq_zero`, `PaperLib.ProbabilityTheory.isInfinitesimalFree_of_freeCumulant_eq_zero`, `PaperLib.ProbabilityTheory.isInfinitesimalFree_iff_freeCumulant_eq_zero`, `PaperLib.ProbabilityTheory.IsInfinitesimalFree.infFreeCumulant_sum`, `PaperLib.ProbabilityTheory.IsInfinitesimalFree.infFreeCumulant_add`, `PaperLib.ProbabilityTheory.IsInfinitesimalFreeElements.infFreeCumulant_sum`, `PaperLib.ProbabilityTheory.IsInfinitesimalFreeElements.infFreeCumulant_add`: Février–Nica characterization and additivity of infinitesimal free cumulants.
- `PaperLib.ProbabilityTheory.infRSeries`, `PaperLib.ProbabilityTheory.infCauchyRecipSeries`, `PaperLib.ProbabilityTheory.IsInfinitesimalElement.infFreeCumulant_const_eq_apply_pow`, `PaperLib.ProbabilityTheory.IsInfinitesimalElement.infCauchyRecipSeries_eq`, `PaperLib.ProbabilityTheory.IsInfinitesimalFree.apply'_prod_eq_zero_of_nonUnitalSubalgebra`, `IsInfinitesimalFree.apply'_prod_comp_eq_zero_of_isInfinitesimalElement`, `IsInfinitesimalFreeElements.apply'_prod_eq_zero_of_isInfinitesimalElement`: infinitesimal formal series and infinitesimal-element properties (all in `PaperLib.ProbabilityTheory`).
- `PaperLib.ProbabilityTheory.exists_infFreeCumulant_witness_dualNumber`, `PaperLib.ProbabilityTheory.exists_infFreeCumulant_const_ne_zero_polynomial`: non-vacuity witnesses.

**Literature-linked results**

- *theorem, related* — Leibniz differential partition evaluations, infinitesimal non-crossing cumulants, and Möbius inversion on NC(n). (14 declarations; Février & Nica 2010; Speicher 1994)
- *theorem, related* — Leibniz differential partition evaluations, infinitesimal non-crossing cumulants, and Möbius inversion on NC(n). (14 declarations; Février & Nica 2010; Speicher 1994)
- *theorem, related* — Leibniz differential partition evaluations, infinitesimal non-crossing cumulants, and Möbius inversion on NC(n). (14 declarations; Février & Nica 2010; Speicher 1994)
- *theorem, related* — Moment–cumulant Leibniz identity, products as arguments, adjoint symmetries, and Février–Nica vanishing characterization. (12 declarations; Février & Nica 2010; Belinschi & Shlyakhtenko 2012; Celestino, Perales & Ebrahimi-Fard 2021)
- *theorem, related* — Moment–cumulant Leibniz identity, products as arguments, adjoint symmetries, and Février–Nica vanishing characterization. (12 declarations; Février & Nica 2010; Belinschi & Shlyakhtenko 2012; Celestino, Perales & Ebrahimi-Fard 2021)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Février & Nica 2010](https://doi.org/10.1016/j.jfa.2009.10.010), *Infinitesimal non-crossing cumulants and free probability of type B*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*; [Belinschi & Shlyakhtenko 2012](https://doi.org/10.1353/ajm.2012.0003), *Free probability of type B : analytic interpretation and applications*; [Celestino, Perales & Ebrahimi-Fard 2021](https://doi.org/10.4171/dm/838), *Relations between infinitesimal non-commutative cumulants*


### Infinitesimal R-Diagonal and Infinitesimally Even Elements

`PaperLib.Probability.FreeProbability.Infinitesimal.RDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/Infinitesimal/RDiagonal.lean) · 44 public theorems · 10 definitions · 1,477 lines

The algebraic and combinatorial theory of infinitesimal `R`-diagonal elements and infinitesimally even elements in an infinitesimal `*`-probability space `(A, φ, φ')` over a commutative ring `R`, following Mingo–Tseng (arXiv:2308.02064, §4) and Février–Nica (2010).

**Main declarations**

- `PaperLib.ProbabilityTheory.IsInfinitesimalRDiagonal`, `PaperLib.ProbabilityTheory.infRDiagonalDeterminingSequence`, `PaperLib.ProbabilityTheory.isInfinitesimalRDiagonal_iff_of_isSelfAdjoint`: infinitesimal `R`-diagonal elements, their determining sequences, and symmetries.
- `PaperLib.ProbabilityTheory.IsInfinitesimallyEven`, `PaperLib.ProbabilityTheory.isInfinitesimallyEven_iff_infFreeCumulant_two_mul_add_one`, `PaperLib.ProbabilityTheory.IsInfinitesimalFree.isInfinitesimallyEven_sum`: infinitesimally even elements, odd-cumulant characterization, and closure under infinitesimal free sums.
- `PaperLib.ProbabilityTheory.infFreeCumulant_mul_star_const_eq_sum_pair`, `PaperLib.ProbabilityTheory.infFreeCumulant_star_mul_const_eq_sum_pair`, `PaperLib.ProbabilityTheory.IsInfinitesimalRDiagonal.infFreeCumulant_mul_star_const`, `PaperLib.ProbabilityTheory.IsInfinitesimalRDiagonal.infFreeCumulant_star_mul_const`: adjoint-product infinitesimal free cumulant formulas.
- `PaperLib.ProbabilityTheory.IsInfinitesimalFree.isInfinitesimalRDiagonal_mul_right`, `PaperLib.ProbabilityTheory.IsInfinitesimalFree.isInfinitesimalRDiagonal_mul_left`, `PaperLib.ProbabilityTheory.IsStarInfinitesimalFreeElements.isInfinitesimalRDiagonal_mul`: closure of infinitesimal `R`-diagonality under multiplication by infinitesimally free `*`-elements.
- `PaperLib.ProbabilityTheory.exists_isInfinitesimalRDiagonal_matrix`, `PaperLib.ProbabilityTheory.exists_isInfinitesimallyEven_polynomial`: non-vacuity and non-tautology witnesses.

**Literature-linked results**

- *theorem, related* — Infinitesimal R-diagonal and infinitesimally even predicates together with alternating determining cumulant sequences. (14 declarations; Mingo & Tseng 2024; Février & Nica 2010; Nica, Shlyakhtenko & Speicher 2001)
- *theorem, related* — Infinitesimal R-diagonal and infinitesimally even predicates together with alternating determining cumulant sequences. (14 declarations; Mingo & Tseng 2024; Février & Nica 2010; Nica, Shlyakhtenko & Speicher 2001)
- *theorem, related* — Infinitesimal R-diagonal and infinitesimally even predicates together with alternating determining cumulant sequences. (14 declarations; Mingo & Tseng 2024; Février & Nica 2010; Nica, Shlyakhtenko & Speicher 2001)
- *theorem, related* — Adjoint-product cumulant expansions over NC(n) and closure of infinitesimal R-diagonality under free products. (2 declarations; Mingo & Tseng 2024; Haagerup & Larsen 2000; Février & Nica 2010)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Mingo & Tseng 2024](https://doi.org/10.1016/j.jfa.2024.110591), *Infinitesimal operators and the distribution of anticommutators and commutators*; [Février & Nica 2010](https://doi.org/10.1016/j.jfa.2009.10.010), *Infinitesimal non-crossing cumulants and free probability of type B*; [Nica, Shlyakhtenko & Speicher 2001](https://doi.org/10.4153/cjm-2001-015-6), *R-Diagonal Elements and Freeness With Amalgamation*; [Haagerup & Larsen 2000](https://doi.org/10.1006/jfan.2000.3610), *Brown's Spectral Distribution Measure for R-Diagonal Elements in Finite von Neumann Algebras*


### Matrix-Valued Semicircular Pencil Operators and Lehner's Spectral Edge Formula

`PaperLib.Probability.FreeProbability.LehnerSpectralEdge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/LehnerSpectralEdge.lean) · 23 public theorems · 4 definitions · 1,061 lines

Flags: 3 formalization caveats

Matrix-valued semicircular pencil operators `x = a₀ ⊗ 1 + ∑ j, aⱼ ⊗ (Lⱼ + Lⱼ*)` on `MatrixFockHilbert m n`, self-adjointness, Rayleigh-quotient right and left spectral edges, equivalence with the real operator spectrum extrema, Lehner's transform `Z ↦ Z + a₀ + ∑ j, aⱼ Z⁻¹ aⱼ`, and Lehner's exact variational formulas for the right and left spectral edges, together with the `n = 0` and `n = m = 1` special cases.

**Main declarations**

- `ProbabilityTheory.fockMatrixSemicircularOp`: self-adjoint matrix-valued semicircular pencil operator `a₀ ⊗ 1 + ∑ j, aⱼ ⊗ (Lⱼ + Lⱼ*)`.
- `ProbabilityTheory.fockMatrixRightEdge`, `ProbabilityTheory.fockMatrixLeftEdge`: Rayleigh-quotient right and left spectral edges and negation duality.
- `ProbabilityTheory.isGreatest_spectrum_fockMatrixRightEdge`, `ProbabilityTheory.fockMatrixRightEdge_eq_sSup_spectrum`, `ProbabilityTheory.isLeast_spectrum_fockMatrixLeftEdge`, `ProbabilityTheory.fockMatrixLeftEdge_eq_sInf_spectrum`: identification of the spectral edges with the extrema of `spectrum ℝ (fockMatrixSemicircularOp a₀ a)`.
- `ProbabilityTheory.lehnerTransform`, `ProbabilityTheory.fockMatrixRightEdge_eq_sInf`, `ProbabilityTheory.fockMatrixLeftEdge_eq_sSup`: Lehner's transform and exact infimum/supremum formulas for the right and left spectral edges.
- `ProbabilityTheory.fockMatrixRightEdge_fin_zero`, `ProbabilityTheory.fockMatrixLeftEdge_fin_zero`, `ProbabilityTheory.fockMatrixRightEdge_semicircular_one`, `ProbabilityTheory.fockMatrixLeftEdge_semicircular_one`: special cases for `n = 0` and `n = m = 1` (`±2`).

**Literature-linked results**

- *theorem, exact match* — Proves self-adjointness, spectral-extremum characterizations of the right and left edges, and Lehner's variational formula over positive-definite matrices. (23 declarations; Lehner 1999)

**Sources**: [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Lehner 1999](https://doi.org/10.1353/ajm.1999.0022), *Computing norms of free operators with matrix coefficients*


### Voiculescu and $R$-Transforms of the Marchenko–Pastur Law

`PaperLib.Probability.FreeProbability.MarchenkoPastur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/MarchenkoPastur.lean) · 15 public theorems · 1 definitions · 418 lines

Evaluates the Voiculescu transform `φ_ν(z) = F_ν⁻¹(z) - z` and free $R$-transform `R_ν(w) = φ_ν(1 / w)` of the Marchenko–Pastur distribution `TauCeti.Probability.marchenkoPastur y` (`y : ℝ≥0`), its real extension `marchenkoPasturMeasure q` (`0 ≤ q`), and positive dilations `(marchenkoPasturMeasure q).map (fun x ↦ a * x)` (`0 < a`), together with free additive convolution `freeAddConv μ _`. On truncated Stolz cones `uhpTruncCone α β`, `φ_{μ_{MP, q}}(z) = (1 - q / z)⁻¹`, `φ_{(μ_{MP, q})_*(a ·)}(z) = a * (1 - q * a / z)⁻¹`, and `φ_{μ ⊞ (μ_{MP, q})_*(a ·)}(z) = φ_μ(z) + a * (1 - q * a / z)⁻¹`; dually on small lower-half-plane Stolz cones, `R_{μ_{MP, q}}(w) = (1 - q * w)⁻¹`. Proofs use only standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.voiculescuTransform_marchenkoPastur`, `ProbabilityTheory.voiculescuTransform_marchenkoPasturMeasure`: Voiculescu transform `(1 - q / z)⁻¹` on truncated Stolz cones.
- `ProbabilityTheory.rTransform_marchenkoPasturMeasure_of_one_div_mem`, `ProbabilityTheory.rTransform_marchenkoPasturMeasure`, `ProbabilityTheory.rTransform_marchenkoPasturMeasure_inv_mul_I`: free $R$-transform `(1 - q * w)⁻¹`.
- `ProbabilityTheory.voiculescuTransform_marchenkoPasturMeasure_map_mul`, `ProbabilityTheory.rTransform_marchenkoPasturMeasure_map_mul`, `ProbabilityTheory.voiculescuTransform_freeAddConv_marchenkoPastur`, `ProbabilityTheory.voiculescuTransform_freeAddConv_marchenkoPastur_map_mul`, `ProbabilityTheory.rTransform_freeAddConv_marchenkoPastur_map_mul`: positive dilations and free additive convolution with a (scaled) Marchenko–Pastur law.
- `ProbabilityTheory.voiculescuTransform_marchenkoPasturMeasure_zero`, `ProbabilityTheory.freeAddConv_marchenkoPasturMeasure_zero`, `ProbabilityTheory.freeAddConv_marchenkoPasturMeasure_zero_map_mul`, `ProbabilityTheory.voiculescuTransform_marchenkoPasturMeasure_one_mul_I`, `ProbabilityTheory.rTransform_marchenkoPasturMeasure_one_inv_mul_I`: `q = 0` (`δ₁`) base cases and `q = 1` witnesses.

**Literature-linked results**

- *theorem, exact match* — Evaluates the Voiculescu transform and free R-transform of the Marchenko-Pastur distribution, its positive dilations, and its free additive convolutions. (15 declarations; Marčenko & Pastur 1967; Voiculescu 1986; Speicher 1994)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Hiai & Petz 2006](https://doi.org/10.1090/surv/077), *The Semicircle Law, Free Random Variables and Entropy*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Marčenko & Pastur 1967](https://doi.org/10.1070/sm1967v001n04abeh001994), *Distribution of eigenvalues for some sets of random matrices*; [Voiculescu 1986](https://doi.org/10.1016/0022-1236(86)90062-5), *Addition of certain non-commuting random variables*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*


### Traciality, $q$-Hermite Wick Identification, and BKS97 Conditional Expectations

`PaperLib.Probability.FreeProbability.QGaussian.ConditionalExpectation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/QGaussian/ConditionalExpectation.lean) · 35 public theorems · 3 definitions · 874 lines

This module develops the noncommutative probabilistic structure of the $q$-Gaussian $C^*$-algebra $\Gamma_q(\mathcal{H})$ for $-1 \le q < 1$ in `namespace PaperLib.ProbabilityTheory`, following Bożejko–Kümmerer–Speicher (1997):

1. **Traciality of the vacuum state**: `qVacuumExpectation_star`, `qVacuumExpectation_real_of_isSelfAdjoint`, and `qVacuumExpectation_comm` proving $\mathbb{E}(A B) = \mathbb{E}(B A)$ for all $A, B \in \Gamma_q(\mathcal{H})$.
2. **$q$-Hermite Wick identification and moments**: `qWick_replicate` ($\Psi(f^{\otimes n}) = H_n(X_f \mid q)$ for $\|f\| = 1$), `qVacuumExpectation_aeval_qHermite_mul` ($\mathbb{E}(H_n(X_f \mid q)\, H_m(X_g \mid q)) = \delta_{n, m} \langle f, g \rangle^n [n]_q!$), `qVacuumExpectation_aeval_eq_integral` identifying the vacuum distribution of $X_f$ with the univariate $q$-Gaussian measure $\nu_q$, and `qVacuumExpectation_aeval_mul_aeval_eq_integral` identifying the joint moments of $(X_f, X_g)$ with $\mu_{q, \langle f, g\rangle}$.
3. **BKS97 Theorem 2.13 noncommutative conditional expectation**: `qGaussianSubalgPre`, `qGaussianSubCStarAlg`, `IsQNoncommCondExp`, uniqueness `IsQNoncommCondExp.unique`, and the explicit Wick projection formula `isQNoncommCondExp_qWick`: $\mathbb{E}(\Psi(g_1 \otimes \cdots \otimes g_m) \mid \mathcal{A}_K) = \Psi(P_K g_1 \otimes \cdots \otimes P_K g_m)$.

**Main declarations**

- `PaperLib.ProbabilityTheory.qVacuumExpectation_star`, `PaperLib.ProbabilityTheory.qVacuumExpectation_real_of_isSelfAdjoint`, `PaperLib.ProbabilityTheory.qVacuumExpectation_comm`.
- `PaperLib.ProbabilityTheory.aeval_ring_qHermite_add_two`, `PaperLib.ProbabilityTheory.isSelfAdjoint_aeval_map_ofReal`, `PaperLib.ProbabilityTheory.aeval_map_ofReal_mem_starSubalgebra`, `PaperLib.ProbabilityTheory.qWick_replicate`, `PaperLib.ProbabilityTheory.qVacuumExpectation_aeval_qHermite_mul`, `PaperLib.ProbabilityTheory.qVacuumExpectation_aeval_qHermite_sq`, `PaperLib.ProbabilityTheory.integrable_of_continuous_qGaussianMeasure`, `PaperLib.ProbabilityTheory.integrable_of_continuous_qBivariateMeasure`, `PaperLib.ProbabilityTheory.qVacuumExpectation_aeval_eq_integral`, `PaperLib.ProbabilityTheory.qVacuumExpectation_aeval_mul_aeval_eq_integral`.
- `PaperLib.ProbabilityTheory.qGaussianSubalgPre`, `PaperLib.ProbabilityTheory.qGaussianSubCStarAlg`, `PaperLib.ProbabilityTheory.hasOrthogonalProjection_span_range`, `PaperLib.ProbabilityTheory.IsQNoncommCondExp`, `PaperLib.ProbabilityTheory.IsQNoncommCondExp.unique`, `PaperLib.ProbabilityTheory.isQNoncommCondExp_qWick`, `PaperLib.ProbabilityTheory.eq_qWick_map_starProjection_of_isQNoncommCondExp`.

**Literature-linked results**

- *theorem, close match* — Identifies vacuum expectations of q-Hermite polynomials with univariate and bivariate q-Gaussian integrals and proves existence, uniqueness, and second-quantized Wick-projection action of q-Gaussian conditional expectations. (35 declarations; Bożejko, Kümmerer & Speicher 1997; Bożejko & Speicher 1991; Ismail, Stanton & Viennot 1987)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Bożejko, Kümmerer & Speicher 1997](https://doi.org/10.1007/s002200050084), *q-Gaussian Processes: Non-commutative and Classical Aspects*; [Bożejko & Speicher 1991](https://doi.org/10.1007/bf02100275), *An example of a generalized Brownian motion*; [Ismail, Stanton & Viennot 1987](https://doi.org/10.1016/s0195-6698(87)80046-x), *The Combinatorics of q-Hermite polynomials and the Askey-Wilson Integral*


### The $q$-Deformed Fock Space

`PaperLib.Probability.FreeProbability.QGaussian.FockSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/QGaussian/FockSpace.lean) · 64 public theorems · 28 definitions · 1,073 lines

Flags: 2 formalization caveats

Complete theory of the $q$-deformed Fock space $\Gamma_q(\mathcal{H})$ and its creation, annihilation, and $q$-Gaussian field operators over an arbitrary real inner product space $\mathcal{H}$ for $-1 \le q < 1$, following Bożejko–Speicher (1991) and Bożejko–Kümmerer–Speicher (1997). The Hilbert complexification $\mathcal{H}_{\mathbb{C}}$ is realized by the canonical `WithLp 2 (TauCeti.Complexification H)` carrier, and permutation inversion counts are given by `PaperLib.Equiv.Perm.invCount`.

**Main declarations**

- `PaperLib.ProbabilityTheory.finStrictPairs`, `PaperLib.ProbabilityTheory.permInvCode`, `PaperLib.ProbabilityTheory.invCount_mul_left_inv_eq_hamming`, `PaperLib.ProbabilityTheory.walsh_fourier_perm_nonneg`, `PaperLib.ProbabilityTheory.walsh_fourier_perm_pos`: the strict pair hypercube, pair-comparison inversion code, Hamming-distance characterization of `PaperLib.Equiv.Perm.invCount`, and the Walsh–Fourier positive-definiteness and strict positivity inequalities for the kernel $(\sigma, \tau) \mapsto q^{|\sigma^{-1}\tau|}$.
- `PaperLib.ProbabilityTheory.QTensorPower`, `PaperLib.ProbabilityTheory.permTensorAction`, `PaperLib.ProbabilityTheory.qSymmOp`: left-associated complex tensor powers, unitary permutation representations, and the positive self-adjoint $q$-symmetrization operator $P_q^{(n)}$.
- `PaperLib.ProbabilityTheory.QFockPre`, `PaperLib.ProbabilityTheory.QFockSpace`, `PaperLib.ProbabilityTheory.qVacuum`, `PaperLib.ProbabilityTheory.qPureTensor`, `PaperLib.ProbabilityTheory.inner_qPureTensor`: the pre-Hilbert algebraic $q$-Fock space, its Hilbert completion $\Gamma_q(\mathcal{H})$, unit vacuum vector $\Phi$, elementary tensor vectors $f_1 \otimes \cdots \otimes f_n$, and the $q$-deformed inner product formula.
- Bounded creation, annihilation, and $q$-Gaussian field operators on $\Gamma_q(\mathcal{H})$ are constructed in `PaperLib.Probability.FreeProbability.QGaussian.Operators`.

**Literature-linked results**

- *theorem, close match* — Proves strict positivity of the q-symmetrization operator for |q| &lt; 1 via Walsh-Fourier expansion of inversion Hamming distances, establishing separation and Hilbert-space completion of the q-deformed Fock space. (64 declarations; Bożejko & Speicher 1991; Bożejko, Kümmerer & Speicher 1997)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Bożejko & Speicher 1991](https://doi.org/10.1007/bf02100275), *An example of a generalized Brownian motion*; [Bożejko, Kümmerer & Speicher 1997](https://doi.org/10.1007/s002200050084), *q-Gaussian Processes: Non-commutative and Classical Aspects*


### Univariate and Bivariate $q$-Gaussian Probability Measures and Poisson Kernel

`PaperLib.Probability.FreeProbability.QGaussian.Measure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/QGaussian/Measure.lean) · 29 public theorems · 6 definitions · 1,444 lines

Flags: 2 formalization caveats

This module constructs the univariate and bivariate $q$-Gaussian probability measures for `|q| < 1` and `|ρ| < 1` in `namespace PaperLib.ProbabilityTheory`, proves exact orthogonality of continuous and rescaled $q$-Hermite polynomials, and establishes the bivariate Poisson kernel bilinear expansion and full-box topological support:

1. **The $q$-Gaussian angular density and univariate measure**: `qGaussianThetaDensity`, `qGaussianThetaMeasure`, `qGaussianMeasure`, nonnegativity, strict positivity on `(0, π)`, continuity, evenness, `π`-periodicity, Jacobi triple-product Fourier expansion (`qPochhammerInf_theta_fourier`), continuous $q$-Hermite orthogonality on `[0, π]` (`integral_continuousQHermite_mul_qGaussianThetaDensity`), compact support, and rescaled $q$-Hermite orthogonality (`integral_qHermite_mul_qHermite_qGaussianMeasure`).
2. **Bivariate $q$-Poisson kernel and bivariate $q$-Gaussian measure**: `qPoissonKernelTheta`, strict positivity and uniform positive lower/upper bounds, joint continuity, bilinear series expansion (`hasSum_qPoissonKernelTheta`), `qBivariateThetaMeasure`, `qBivariateMeasure`, mixed rescaled $q$-Hermite moments (`integral_qHermite_mul_qHermite_qBivariateMeasure`), and the full-box support theorem (`nonneg_on_box_of_ae_nonneg_qBivariateMeasure`).

**Main declarations**

- `PaperLib.ProbabilityTheory.qGaussianThetaDensity`, `PaperLib.ProbabilityTheory.qGaussianThetaDensity_def`, `PaperLib.ProbabilityTheory.qGaussianThetaDensity_nonneg`, `PaperLib.ProbabilityTheory.qGaussianThetaDensity_pos`, `PaperLib.ProbabilityTheory.continuous_qGaussianThetaDensity`, `PaperLib.ProbabilityTheory.qGaussianThetaDensity_even`, `PaperLib.ProbabilityTheory.qGaussianThetaDensity_periodic`, `PaperLib.ProbabilityTheory.qPochhammerInf_theta_fourier`, `PaperLib.ProbabilityTheory.integral_continuousQHermite_mul_qGaussianThetaDensity`.
- `PaperLib.ProbabilityTheory.qGaussianThetaMeasure`, `PaperLib.ProbabilityTheory.qGaussianThetaMeasure_def`, `PaperLib.ProbabilityTheory.qGaussianMeasure`, `PaperLib.ProbabilityTheory.qGaussianMeasure_def`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_qGaussianThetaMeasure`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_qGaussianMeasure`, `PaperLib.ProbabilityTheory.qGaussianMeasure_compl_Icc_eq_zero`, `PaperLib.ProbabilityTheory.integral_qHermite_mul_qHermite_qGaussianMeasure`, `PaperLib.ProbabilityTheory.integral_qHermite_sq_qGaussianMeasure`.
- `PaperLib.ProbabilityTheory.qPoissonKernelTheta`, `PaperLib.ProbabilityTheory.qPoissonKernelTheta_def`, `PaperLib.ProbabilityTheory.qPoissonKernelTheta_pos`, `PaperLib.ProbabilityTheory.exists_pos_le_qPoissonKernelTheta`, `PaperLib.ProbabilityTheory.continuous_qPoissonKernelTheta`, `PaperLib.ProbabilityTheory.exists_qPoissonKernelTheta_le`, `PaperLib.ProbabilityTheory.hasSum_qPoissonKernelTheta`.
- `PaperLib.ProbabilityTheory.qBivariateThetaMeasure`, `PaperLib.ProbabilityTheory.qBivariateThetaMeasure_def`, `PaperLib.ProbabilityTheory.qBivariateMeasure`, `PaperLib.ProbabilityTheory.qBivariateMeasure_def`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_qBivariateThetaMeasure`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_qBivariateMeasure`, `PaperLib.ProbabilityTheory.qBivariateMeasure_compl_box_eq_zero`, `PaperLib.ProbabilityTheory.integral_qHermite_mul_qHermite_qBivariateMeasure`, `PaperLib.ProbabilityTheory.nonneg_on_box_of_ae_nonneg_qBivariateMeasure`.

**Literature-linked results**

- *theorem, close match* — Proves Jacobi-type Fourier expansions of infinite q-Pochhammer products, normalization and compact support on [-2/sqrt(1-q), 2/sqrt(1-q)], orthogonality of q-Hermite polynomials, and bivariate Mehler-kernel cross-moment identities. (29 declarations; Bożejko, Kümmerer & Speicher 1997; Ismail, Stanton & Viennot 1987)

**Sources**: [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Bożejko, Kümmerer & Speicher 1997](https://doi.org/10.1007/s002200050084), *q-Gaussian Processes: Non-commutative and Classical Aspects*; [Ismail, Stanton & Viennot 1987](https://doi.org/10.1016/s0195-6698(87)80046-x), *The Combinatorics of q-Hermite polynomials and the Askey-Wilson Integral*


### Bounded Creation, Annihilation, and $q$-Gaussian Field Operators

`PaperLib.Probability.FreeProbability.QGaussian.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/QGaussian/Operators.lean) · 41 public theorems · 13 definitions · 788 lines

Flags: 4 formalization caveats

Bounded creation ($a_f^*$), annihilation ($a_f$), and self-adjoint $q$-Gaussian field operators ($X_f = a_f + a_f^*$) on the $q$-deformed Fock space $\Gamma_q(\mathcal{H})$ for $-1 \le q < 1$, together with the $q$-commutation relation, formal adjointness, $\mathbb{R}$-linearity, and the vacuum expectation functional $\mathbb{E}(T) = \langle \Phi, T \Phi \rangle_q$, following Bożejko–Speicher (1991) and Bożejko–Kümmerer–Speicher (1997).

**Main declarations**

- `PaperLib.ProbabilityTheory.qCreate`, `PaperLib.ProbabilityTheory.qAnnih`, `PaperLib.ProbabilityTheory.qField`: bounded creation, annihilation, and self-adjoint $q$-Gaussian field operators on `QFockSpace q H` for $-1 \le q < 1$ (totalized to `0` outside $[-1, 1)$).
- `PaperLib.ProbabilityTheory.qAnnih_mul_qCreate_sub`: the $q$-commutation relation $a_f a_g^* - q\, a_g^* a_f = \langle f, g \rangle I$.
- `PaperLib.ProbabilityTheory.star_qCreate`, `PaperLib.ProbabilityTheory.star_qAnnih`, `PaperLib.ProbabilityTheory.isSelfAdjoint_qField`: adjointness of creation and annihilation operators and self-adjointness of $X_f$.
- `PaperLib.ProbabilityTheory.qVacuumExpectation`, `PaperLib.ProbabilityTheory.qVacuumExpectation_qField_mul_qField`: the vacuum expectation state $\mathbb{E}$ on $\mathcal{B}(\Gamma_q(\mathcal{H}))$ and its covariance identity $\mathbb{E}(X_f X_g) = \langle f, g \rangle$.

**Literature-linked results**

- *theorem, close match* — Proves the q-commutation relation a_f a_g^* - q a_g^* a_f = &lt;f, g> 1, operator norm bounds 1 / sqrt(1 - q) for 0 &lt;= q &lt; 1 and 1 for -1 &lt;= q &lt; 0, adjointness of creation and annihilation, and self-adjointness and covariance of q-Gaussian field operators. (41 declarations; Bożejko & Speicher 1991; Bożejko, Kümmerer & Speicher 1997)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Bożejko & Speicher 1991](https://doi.org/10.1007/bf02100275), *An example of a generalized Brownian motion*; [Bożejko, Kümmerer & Speicher 1997](https://doi.org/10.1007/s002200050084), *q-Gaussian Processes: Non-commutative and Classical Aspects*


### Continuous and Rescaled $q$-Hermite Polynomials

`PaperLib.Probability.FreeProbability.QGaussian.QHermite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/QGaussian/QHermite.lean) · 36 public theorems · 2 definitions · 1,313 lines

This module develops the algebraic and analytic theory of the rescaled $q$-Hermite polynomials $H_n(x \mid q)$ and the unrescaled continuous $q$-Hermite polynomials $h_n(x \mid q)$ in `namespace PaperLib.ProbabilityTheory`:

1. **Positivity for $|q| < 1$**: strict positivity of `[n]_q`, `[n]_q!`, and `(q; q)_n` over `ℝ` for `|q| < 1` (`qInt_pos_of_abs_lt_one`, `qFactorial_pos_of_abs_lt_one`, `qPochhammer_self_pos_of_abs_lt_one`).
2. **Rescaled $q$-Hermite polynomials**: `qHermite q n` over `[CommRing R]` satisfying $H_0 = 1$, $H_1 = X$, $H_{n+2} = X H_{n+1} - [n+1]_q H_n$, with monicity, exact degree, leading coefficient, homomorphism naturality, and the `R`-module basis span theorem (`exists_eq_sum_qHermite`, `span_qHermite_eq_top`).
3. **Unrescaled continuous $q$-Hermite polynomials**: `continuousQHermite q n` satisfying $h_0 = 1$, $h_1 = 2 X$, $h_{n+2} = 2 X h_{n+1} - (1 - q^{n+1}) h_n$, trigonometric cosine expansion over `ℂ` (`eval_cos_continuousQHermite`), scaling bridge to `qHermite` over `ℝ` for `q < 1` (`eval_qHermite_eq_eval_continuousQHermite_div`), uniform linear growth bound on `[-1, 1]` for `|q| < 1` (`exists_bound_eval_continuousQHermite`), and the 5-term algebraic Poisson kernel polynomial recurrence identity (`continuousQHermite_five_term_poisson_identity`).

**Main declarations**

- `PaperLib.ProbabilityTheory.qInt_pos_of_abs_lt_one`, `PaperLib.ProbabilityTheory.qFactorial_pos_of_abs_lt_one`, `PaperLib.ProbabilityTheory.qPochhammer_self_pos_of_abs_lt_one`.
- `PaperLib.ProbabilityTheory.qHermite`, `PaperLib.ProbabilityTheory.qHermite_def`, `PaperLib.ProbabilityTheory.qHermite_zero`, `PaperLib.ProbabilityTheory.qHermite_one`, `PaperLib.ProbabilityTheory.qHermite_add_two`, `PaperLib.ProbabilityTheory.X_mul_qHermite_succ`, `PaperLib.ProbabilityTheory.X_mul_qHermite`, `PaperLib.ProbabilityTheory.qHermite_monic`, `PaperLib.ProbabilityTheory.natDegree_qHermite`, `PaperLib.ProbabilityTheory.degree_qHermite`, `PaperLib.ProbabilityTheory.leadingCoeff_qHermite`, `PaperLib.ProbabilityTheory.map_qHermite`, `PaperLib.ProbabilityTheory.eval_qHermite_add_two`, `PaperLib.ProbabilityTheory.aeval_qHermite_add_two`, `PaperLib.ProbabilityTheory.exists_eq_sum_qHermite`, `PaperLib.ProbabilityTheory.span_qHermite_eq_top`.
- `PaperLib.ProbabilityTheory.continuousQHermite`, `PaperLib.ProbabilityTheory.continuousQHermite_def`, `PaperLib.ProbabilityTheory.continuousQHermite_zero`, `PaperLib.ProbabilityTheory.continuousQHermite_one`, `PaperLib.ProbabilityTheory.continuousQHermite_add_two`, `PaperLib.ProbabilityTheory.map_continuousQHermite`, `PaperLib.ProbabilityTheory.eval_continuousQHermite_add_two`, `PaperLib.ProbabilityTheory.eval_cos_continuousQHermite`, `PaperLib.ProbabilityTheory.eval_qHermite_eq_eval_continuousQHermite_div`, `PaperLib.ProbabilityTheory.exists_bound_eval_continuousQHermite`, `PaperLib.ProbabilityTheory.continuousQHermite_five_term_poisson_identity`, `PaperLib.ProbabilityTheory.continuousQHermite_qBinom_orthog_sum`, `PaperLib.ProbabilityTheory.summable_continuousQHermite_poisson_series`, `PaperLib.ProbabilityTheory.continuousQHermite_poisson_series_step`, `PaperLib.ProbabilityTheory.tendsto_continuousQHermite_poisson_series_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes degree, monicity, basis-spanning, rescaling correspondence between probabilistic and continuous q-Hermite polynomials, uniform Chebyshev-interval bounds, and convergence of the Poisson-Mehler bilinear generating series. (36 declarations; Ismail, Stanton & Viennot 1987; Bożejko, Kümmerer & Speicher 1997)

**Sources**: [Ismail 2005](https://doi.org/10.1017/cbo9781107325982), *Classical and Quantum Orthogonal Polynomials in One Variable*; [Ismail, Stanton & Viennot 1987](https://doi.org/10.1016/s0195-6698(87)80046-x), *The Combinatorics of q-Hermite polynomials and the Askey-Wilson Integral*; [Bożejko, Kümmerer & Speicher 1997](https://doi.org/10.1007/s002200050084), *q-Gaussian Processes: Non-commutative and Classical Aspects*


### Wick Products, Cyclic & Separating Vacuum, and BKS97 Theorem 2.13 Uniqueness

`PaperLib.Probability.FreeProbability.QGaussian.Wick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/QGaussian/Wick.lean) · 32 public theorems · 11 definitions · 1,098 lines

Wick (normal-ordered) operators $\Psi(f_1 \otimes \cdots \otimes f_n)$ on $\Gamma_q(\mathcal{H})$ for $-1 \le q < 1$, the $q$-Gaussian $C^*$-algebra $\Gamma_q(H)$ generated by the field operators $\{X_f \mid f \in H\}$, right creation/annihilation/field operators $r_f^*, r_f, Y_f$ commuting with $\Gamma_q(H)$, the cyclic and separating property of the vacuum vector $\Phi$, and the uniqueness of the Wick expansion (Bożejko–Kümmerer–Speicher 1997, Theorem 2.13).

**Main declarations**

- `PaperLib.ProbabilityTheory.qWick`, `PaperLib.ProbabilityTheory.qWick_nil`, `PaperLib.ProbabilityTheory.qWick_cons`, `PaperLib.ProbabilityTheory.qWick_qVacuum`, `PaperLib.ProbabilityTheory.qWick_mem_qGaussianAlgPre`: the Wick operator $\Psi(f_1 \otimes \cdots \otimes f_n)$ defined inductively by the Wick recursion, satisfying $\Psi(f_1 \otimes \cdots \otimes f_n)\Phi = f_1 \otimes \cdots \otimes f_n$ and lying in the $q$-Gaussian $*$-algebra.
- `PaperLib.ProbabilityTheory.qGaussianAlgPre`, `PaperLib.ProbabilityTheory.qGaussianCStarAlg`: the $*$-subalgebra and $C^*$-subalgebra of $\mathcal{B}(\Gamma_q(H))$ generated by the field operators $\{X_f \mid f \in H\}$.
- `PaperLib.ProbabilityTheory.qReverseOp`, `PaperLib.ProbabilityTheory.qRightCreate`, `PaperLib.ProbabilityTheory.qRightAnnih`, `PaperLib.ProbabilityTheory.qRightField`: the unitary tensor-reversal involution $\mathcal{R}$ on $\Gamma_q(H)$ and the right creation, annihilation, and field operators $Y_g = \mathcal{R} X_g \mathcal{R}$.
- `PaperLib.ProbabilityTheory.qField_mul_qRightField`, `PaperLib.ProbabilityTheory.qGaussianCStarAlg_separating`: commutation of $\{X_f\}$ with $\{Y_g\}$, yielding separatingness of the vacuum vector $\Phi$ for the $q$-Gaussian $C^*$-algebra $\Gamma_q(H)$ when $-1 \le q < 1$.
- `PaperLib.ProbabilityTheory.qGaussianCStarAlg_ext_qVacuum`, `PaperLib.ProbabilityTheory.qWick_unique_of_apply_qVacuum`: BKS97 Theorem 2.13 uniqueness: an operator $T \in \Gamma_q(H)$ is uniquely determined by $T\Phi$, and in particular if $T\Phi = \Psi(f_1 \otimes \cdots \otimes f_n)\Phi$ then $T = \Psi(f_1 \otimes \cdots \otimes f_n)$.

**Literature-linked results**

- *theorem, close match* — Proves commutation between left and right q-field operators, cyclicity and separating property of the vacuum vector for the q-Gaussian C*-algebra, and uniqueness and recursive expansion of Wick operators. (32 declarations; Bożejko, Kümmerer & Speicher 1997; Bożejko & Speicher 1991)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Bożejko, Kümmerer & Speicher 1997](https://doi.org/10.1007/s002200050084), *q-Gaussian Processes: Non-commutative and Classical Aspects*; [Bożejko & Speicher 1991](https://doi.org/10.1007/bf02100275), *An example of a generalized Brownian motion*


### Boxed S-Series and Multiplicativity of Voiculescu's S-Series

`PaperLib.Probability.FreeProbability.STransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/STransform.lean) · 27 public theorems · 1 definitions · 483 lines

This module develops the formal boxed $S$-series $\mathcal{S}_f(X)$ attached to a univariate formal power series $f \in R\llbracket X \rrbracket$ with invertible linear coefficient, identifies Voiculescu's formal $S$-series $S_{\varphi, a}(X)$ with the boxed $S$-series of the free cumulant series $C_{\varphi, a}(X)$, proves multiplicativity of both the boxed $S$-series under scalar boxed convolution and Voiculescu's $S$-series on freely independent algebras and elements, evaluates the boxed $S$-series of $1 + X$, the zeta series $\zeta(X)$, and the noncrossing Möbius series $\mu_{\mathrm{NC}}(X)$, and derives the rational generating series of free Poisson elements.

**Main declarations**

- `PowerSeries.boxedSSeries`: formal boxed $S$-series $\mathcal{S}_f(X)$ obtained by shifting the compositional inverse of $f(X) - f(0)$ for `IsUnit (coeff 1 f)`, with `PowerSeries.isUnit_coeff_one_sub_C_constantCoeff`, `PowerSeries.boxedSSeries_def`, `PowerSeries.coeff_boxedSSeries`, `PowerSeries.X_mul_boxedSSeries`, `PowerSeries.constantCoeff_boxedSSeries`, `PowerSeries.isUnit_boxedSSeries`, `PowerSeries.subst_X_mul_boxedSSeries`, `PowerSeries.X_mul_boxedSSeries_subst`, `PowerSeries.sub_one_subst_X_mul_boxedSSeries`, `PowerSeries.X_mul_boxedSSeries_subst_sub_one`, `PowerSeries.eq_boxedSSeries_of_subst_X_mul_eq`, `PowerSeries.eq_boxedSSeries_iff`, and `TauCeti.sSeries_eq_boxedSSeries_freeCumulantSeries`.
- `PowerSeries.boxedSSeries_boxedConvolution`, `PowerSeries.boxedSSeries_one_add_X`, `PowerSeries.coeff_invOfUnit_C_add_X`, `PowerSeries.boxedSSeries_mk_one`, `PowerSeries.coeff_boxedSSeries_mk_one`, `PowerSeries.boxedSSeries_mobius`, `TauCeti.IsFreelyIndependent.sSeries_mul_s_transform`, `TauCeti.IsFreelyIndependentElements.sSeries_mul_s_transform`, and `TauCeti.sSeries_smul`: multiplicativity and special evaluations of boxed and Voiculescu $S$-series.
- `TauCeti.IsFreePoisson.one_sub_C_mul_X_mul_rSeries`, `TauCeti.IsFreePoisson.one_sub_C_mul_X_mul_freeCumulantSeries`, `TauCeti.IsFreePoisson.sSeries_eq`, `TauCeti.IsFreePoisson.C_add_X_mul_sSeries`, and `TauCeti.IsFreePoisson.coeff_sSeries`: rational transforms and $S$-series coefficients of free Poisson elements.

**Literature-linked results**

- *theorem, exact match* — Proves compositional-inverse identities, multiplicativity of the boxed S-series under noncrossing boxed convolution and free multiplication, and explicit free Poisson S-series. (27 declarations; Nica & Speicher 1997; Speicher 1994)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Nica & Speicher 1997](https://doi.org/10.1023/a:1008643104945), *A “Fourier Transform” for Multiplicative Functions on Non-Crossing Partitions*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*


### Singleton-Root Decomposition of Boxed Convolution

`PaperLib.Probability.FreeProbability.SingletonDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/SingletonDecomposition.lean) · 10 public theorems · 10 definitions · 982 lines

Flags: 1 formalization caveat

Auxiliary singleton-root formal power series $E_{f, g}(X) \in R\llbracket X \rrbracket$ for $f, g \in R\llbracket X \rrbracket$ over a commutative ring $R$ and the three singleton-root identities for scalar boxed convolution $f \boxtimes g$ over noncrossing partitions: $f(E_{f, g}(X)) = f \boxtimes g$, $g(E_{g, f}(X)) = f \boxtimes g$, and $E_{f, g}(X) \, E_{g, f}(X) = X (f \boxtimes g - 1)$.

**Main declarations**

- `PowerSeries.boxedSingletonSeries`: singleton-root power series $E_{f, g}(X)$, with `PowerSeries.boxedSingletonSeries_def`, `PowerSeries.constantCoeff_boxedSingletonSeries`, `PowerSeries.coeff_boxedSingletonSeries_succ`, `PowerSeries.coeff_boxedSingletonSeries_of_ne_zero`, and `PowerSeries.coeff_one_boxedSingletonSeries`.
- `PowerSeries.subst_boxedSingletonSeries_left`, `PowerSeries.subst_boxedSingletonSeries_right`, and `PowerSeries.boxedSingletonSeries_mul_symm`: compositional and product decompositions of $f \boxtimes g$ for normalized formal power series ($f(0) = g(0) = 1$).
- `PowerSeries.boxedSingletonSeries_one_add_X_left`, `PowerSeries.boxedSingletonSeries_one_add_X`: evaluations at the boxed-convolution unit $1 + X$.

**Literature-linked results**

- *theorem, exact match* — Proves left and right compositional factorization and multiplicative symmetry of the singleton-root series for noncrossing boxed convolution. (10 declarations; Nica & Speicher 1997; Speicher 1994)

**Sources**: [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Mingo & Speicher 2017](https://doi.org/10.1007/978-1-4939-6942-5), *Free Probability and Random Matrices*; [Nica & Speicher 1997](https://doi.org/10.1023/a:1008643104945), *A “Fourier Transform” for Multiplicative Functions on Non-Crossing Partitions*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*


### Unital Algebraic $*$-Probability Spaces, Triple Norms, and Word Cauchy–Schwarz Bounds

`PaperLib.Probability.FreeProbability.StarProbabilitySpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/FreeProbability/StarProbabilitySpace.lean) · 95 public theorems · 31 definitions · 1,083 lines

This module defines unital algebraic $*$-probability spaces `ProbabilityTheory.StarProbabilitySpace` as normalized positive $\mathbb{C}$-linear functionals on unital complex $*$-algebras, connects them to `StarAlgebra.IsState`, `TauCeti.StarPositiveFunctional` (both algebraic and Hilbert-space GNS constructions), `TauCeti.partitionMoment`, and `TauCeti.freeCumulant`, develops traciality, faithfulness, the GNS $L^2$-seminorm `omegaL2Seminorm`, and the triple norm `tripleNorm`, establishes multi-factor Cauchy–Schwarz word bounds for GNS-bounded elements and $C^*$-algebras, defines the exponential moment-growth predicate `HasMomentGrowth` and state-preserving $*$-isomorphisms `IsStatePreservingStarEquiv`, and provides explicit witnesses over $\mathbb{C}$ and $M_2(\mathbb{C})$.

**Main declarations**

- `ProbabilityTheory.StarProbabilitySpace`: unital complex $*$-algebra paired with a normalized positive functional (`φ 1 = 1`, `0 ≤ φ (star a * a)`), together with `FunLike`, `LinearMapClass`, `ext`, `isState`, `toStarPositiveFunctional`, `ofIsState`, `comp`, `ofStarAlgHom`, the algebraic and Hilbert-completed GNS bridges (`gns`, `classMap`, `representation`, `cyclicVector`, `hilbertGNS`, `hilbertClassMap`, `hilbertCyclicVector`, `boundedSubalgebra`, `boundedRepresentation`), and moments/cumulants (`moment`, `wordMoment`, `partitionMoment`, `freeCumulant`).
- `ProbabilityTheory.IsTracialFunctional`, `ProbabilityTheory.StarProbabilitySpace.IsTracial`, `ProbabilityTheory.IsFaithfulFunctional`, `ProbabilityTheory.StarProbabilitySpace.IsFaithful`, `ProbabilityTheory.isFaithfulFunctional_iff_nullSubmodule_eq_bot`, `ProbabilityTheory.IsFaithfulFunctional.injective_representation`: traciality and faithfulness predicates and GNS characterizations.
- `ProbabilityTheory.omegaL2Seminorm`, `ProbabilityTheory.tripleNorm`, `ProbabilityTheory.norm_map_mul_word_mul_le`, `ProbabilityTheory.norm_map_word_le_prod_tripleNorm`, `ProbabilityTheory.norm_map_mul_word_mul_le_of_cstar`, `ProbabilityTheory.norm_map_word_le_prod_tripleNorm_of_cstar`: the GNS $L^2$-seminorm, the triple norm `max ‖a‖ (max ‖φ.classMap (star a)‖ ‖φ.classMap a‖)`, and multi-factor Cauchy–Schwarz word estimates for GNS-bounded families and $C^*$-algebras.
- `ProbabilityTheory.HasMomentGrowth`, `ProbabilityTheory.IsStatePreservingStarEquiv`: exponential moment-growth bounds on generator words and state-preserving $*$-equivalences preserving moments, word moments, and partition moments.
- `ProbabilityTheory.complexStarProbabilitySpace`, `ProbabilityTheory.matrixNormalizedTraceSpace`, `ProbabilityTheory.matrixEntryZeroSpace`: canonical witnesses on $\mathbb{C}$ and $M_2(\mathbb{C})$ separating tracial faithful spaces from non-tracial non-faithful vector states.

**Literature-linked results**

- *theorem, close match* — Proves Cauchy-Schwarz inequalities, GNS inner-product and faithfulness characterizations, triple-norm word-moment bounds, invariance under state-preserving star-isomorphisms, and matrix trace/entry state properties. (95 declarations; Voiculescu 1986; Speicher 1994; Cuntz 1977)

**Sources**: [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Kadison & Ringrose 1992](https://doi.org/10.1007/978-1-4612-2968-1), *Fundamentals of the Theory of Operator Algebras*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu 1986](https://doi.org/10.1016/0022-1236(86)90062-5), *Addition of certain non-commuting random variables*; [Speicher 1994](https://doi.org/10.1007/bf01459754), *Multiplicative functions on the lattice of non-crossing partitions and free convolution*; [Cuntz 1977](https://doi.org/10.1007/bf01625776), *Simple C*-algebra generated by isometries*


