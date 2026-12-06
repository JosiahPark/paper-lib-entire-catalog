# Flat Exponential Sum

Area `PaperLib.NumberTheory.FlatExponentialSum` of DeepMind's PaperLib: 11 modules, 245 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChirpColumns` | 20 | Shifted Quadratic Progressions and Chirp Sensing Columns |
| `ChirpConstruction` | 22 | Explicit Sub-Coherence Quadratic-Chirp Restricted Isometry Matrices |
| `ChirpPhaseFoundations` | 15 | Quadratic-Phase Additive-Energy Bounds and Reciprocal Dissociativity |
| `ComplexRIP` | 64 | Complex Restricted Isometry Property, Real Block Embedding, and Mutual Coherence |
| `DilationMeasureEnergy` | 25 | Dilation Additive Energy and Probability-Measure Convolution Bounds over Prime Fields |
| `FlatChirpBound` | 9 | Flat Exponential-Sum Cancellation for Quadratic Chirp Dictionaries |
| `FlatRIP` | 8 | Flat Restricted Isometry Property and Dyadic-Shell Lifting to Full RIP |
| `GridPowerIneq` | 17 | Product-Grid Sumset Power Inequality |
| `QuadraticDispersion` | 12 | High-Moment Quadratic-Phase Dispersion under Reciprocal Dissociativity |
| `ThinFourierIteration` | 31 | Thin Fourier Iteration and Symmetric Residue Interval Bounds |
| `TuranPowerSums` | 22 | Turán Power Sums, Thin Fourier Sets, and Explicit Coherence Bounds |

### Shifted Quadratic Progressions and Chirp Sensing Columns

`PaperLib.NumberTheory.FlatExponentialSum.ChirpColumns` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/ChirpColumns.lean) · 20 public theorems · 9 definitions · 876 lines

Flags: 1 formalization caveat

This module constructs the explicit reciprocally $m$-dissociative polynomial progression $\{x^2 + U x : 1 \le x \le L\} \subseteq \mathbb{Z}/p\mathbb{Z}$ and the normalized quadratic-chirp column dictionary $u_{a,b}(x) = p^{-1/2} e_p(a x^2 + b x)$, evaluating off-diagonal inner products in closed form via quadratic Gauss sums:

1. **Shifted Quadratic Polynomial Progressions**: explicit construction of $\{x^2 + U x : 1 \le x \le L\} \subseteq \mathbb{Z}/p\mathbb{Z}$ with $L = \lfloor p^\alpha \rfloor$, $\alpha = \frac{1}{8m^2}$, and $U = L^{4m - 1}$, proving exact cardinality $L$ and reciprocal $m$-dissociativity for all primes $p \ge (2m)^{8m^2}$.
2. **Quadratic Chirp Columns & Gauss-Sum Inner Products**: normalized chirp columns $u_{a,b}(x) = p^{-1/2} e_p(a x^2 + b x)$, unit $\ell^2$ norm, same-chirp orthogonality, exact evaluation of off-diagonal inner products via quadratic Gauss sums, mutual coherence $1 / \sqrt{p}$, and exact reduction of disjoint flat inner-product sums to Legendre-weighted quadratic-phase sums.

**Main declarations**

- `FlatExponentialSum.chirpPolyAlpha`, `FlatExponentialSum.chirpPolyLen`, `FlatExponentialSum.chirpPolyShift`, `FlatExponentialSum.chirpPolyMap`, `FlatExponentialSum.chirpPolySet`, `FlatExponentialSum.card_chirpPolySet`, `FlatExponentialSum.isReciprocalDissociative_chirpPolySet`: explicit dissociative polynomial set.
- `FlatExponentialSum.chirpCol`, `FlatExponentialSum.chirpMatrix`, `FlatExponentialSum.chirpGaussPhase`, `FlatExponentialSum.cvecL2Norm_chirpCol`, `FlatExponentialSum.isUnitNormCols_chirpMatrix`, `FlatExponentialSum.cvecInner_chirpCol_of_ne`, `FlatExponentialSum.isCoherenceBounded_chirpMatrix`, `FlatExponentialSum.norm_sum_cvecInner_chirpCol_eq`: chirp columns and Gauss-sum identities.

**Literature-linked results**

- *theorem, close match* — Chirp column vectors, reciprocal-dissociative polynomial index sets, Gauss-phase cancellation, and uniform coherence bounds. (20 declarations; Mixon 2015; Bandeira, Fickus, Mixon & Moreira 2016; Welch 1974; Bourgain 2005)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Mixon 2015](https://doi.org/10.1007/978-3-319-16042-9_13), *Explicit Matrices with the Restricted Isometry Property: Breaking the Square-Root Bottleneck*; [Bandeira, Fickus, Mixon & Moreira 2016](https://doi.org/10.1007/s00365-015-9310-6), *Derandomizing Restricted Isometries via the Legendre Symbol*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*; [Bourgain 2005](https://doi.org/10.1007/s00039-005-0500-4), *Estimates on exponential sums related to the Diffie–Hellman Distributions*


### Explicit Sub-Coherence Quadratic-Chirp Restricted Isometry Matrices

`PaperLib.NumberTheory.FlatExponentialSum.ChirpConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/ChirpConstruction.lean) · 22 public theorems · 10 definitions · 1,146 lines

Flags: 1 formalization caveat

This module completes the explicit construction of deterministic Restricted Isometry Property (RIP) matrices breaking the $\sqrt{n}$ coherence barrier via quadratic-chirp dictionaries over prime fields:

1. **Quadratic-Scale Base-$2M$ Digit Cubes ($\beta = \frac{1}{16 m^2}$)**: `paperDigitBeta`, `paperDigitM`, `paperDigitR`, and `paperDigitSet`, proving exact cardinality, difference-set expansion $|B - B| \ge p^{\beta / 5} |B|$ (`card_sub_paperDigitSet_ge`), and subcubic additive energy $E(S, S) \le p^{-\beta / 50} |S|^3$ above $p^{1/3}$ (`hasSubcubicEnergy_paperDigitSet` and `exists_prime_threshold_paperDigitSet`).
2. **Explicit Bertrand-Padded Chirp Matrices**: `largestPrimeLe`, `bourgainM`, `bourgainEps`, `bourgainColParam`, and `bourgainRIPMatrix`, giving a closed-form $n \times N$ complex matrix selecting the first $N$ columns of the prime-$p$ quadratic-chirp dictionary and padding $n - p$ zero rows.
3. **Main RIP Theorem and Sub-$k^2$ Row-Count Bound**: `exists_n0_bourgainRIPMatrix` and `exists_bourgain_rip_matrix` (both complex RIP and realified `Matrix.IsRestrictedIsometry`), together with `exists_subquadratic_rows_rip_matrix` constructing explicit $n \times N$ RIP matrices of order $k \in [N^{1/2 - \varepsilon_0'}, N^{1/2 + \varepsilon_0'}]$ with $n \le k^{2 - \varepsilon_0'}$ and distortion $\delta < \sqrt{2} - 1$.

**Main declarations**

- `FlatExponentialSum.paperDigitBeta`, `FlatExponentialSum.paperDigitM`, `FlatExponentialSum.paperDigitR`, `FlatExponentialSum.paperDigitSet`, `FlatExponentialSum.card_paperDigitSet`, `FlatExponentialSum.card_paperDigitSet_bounds`, `FlatExponentialSum.card_sub_paperDigitSet_ge`, `FlatExponentialSum.hasSubcubicEnergy_paperDigitSet`, `FlatExponentialSum.exists_prime_threshold_paperDigitSet`: quadratic-scale digit-cube estimates.
- `FlatExponentialSum.largestPrimeLe`, `FlatExponentialSum.bourgainM`, `FlatExponentialSum.bourgainEps`, `FlatExponentialSum.bourgainColParam`, `FlatExponentialSum.bourgainRIPMatrix`: explicit chirp RIP matrix construction.
- `FlatExponentialSum.bourgainEps_pos`, `FlatExponentialSum.exists_n0_bourgainRIPMatrix`, `FlatExponentialSum.exists_bourgain_rip_matrix`, `FlatExponentialSum.exists_subquadratic_rows_rip_matrix`, `FlatExponentialSum.chirpConstruction_witness`: main RIP theorems and witness.

**Literature-linked results**

- *theorem, close match* — Base-p digit parameter sets with subcubic additive energy and large prime thresholds. (10 declarations; Bourgain, Katz & Tao 2004; Tao & Vu 2006; Bourgain, Glibichuk & Konyagin 2006)
- *theorem, close match* — Explicit deterministic complex RIP matrices with subquadratic row count and unrestricted column dimension. (12 declarations; Mixon 2015; Candès 2008; Candes & Tao 2005; Bandeira, Fickus, Mixon & Moreira 2016)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Bourgain, Glibichuk & Konyagin 2006](https://doi.org/10.1112/s0024610706022721), *Estimates for the number of sums and products and for exponential sums in fields of prime order*; [Mixon 2015](https://doi.org/10.1007/978-3-319-16042-9_13), *Explicit Matrices with the Restricted Isometry Property: Breaking the Square-Root Bottleneck*; [Candès 2008](https://doi.org/10.1016/j.crma.2008.03.014), *The restricted isometry property and its implications for compressed sensing*; [Candes & Tao 2005](https://doi.org/10.1109/tit.2005.858979), *Decoding by Linear Programming*; [Bandeira, Fickus, Mixon & Moreira 2016](https://doi.org/10.1007/s00365-015-9310-6), *Derandomizing Restricted Isometries via the Legendre Symbol*


### Quadratic-Phase Additive-Energy Bounds and Reciprocal Dissociativity

`PaperLib.NumberTheory.FlatExponentialSum.ChirpPhaseFoundations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/ChirpPhaseFoundations.lean) · 15 public theorems · 8 definitions · 910 lines

This module establishes the Fourier-analytic moment inequalities and reciprocal-sum multiplicity bounds over $\mathbb{Z}/p\mathbb{Z}$ underlying flat exponential-sum estimates:

1. **Additive Character Parseval & Moment Bounds**: unit norm, conjugation, Parseval's identity for rescaled Fourier transforms over $\mathbb{Z}/p\mathbb{Z}$, the bilinear quadratic-phase additive-energy inequality $$\left|\sum_{b_1 \in B_1} \sum_{b_2 \in B_2} e_p(\theta(b_1 - b_2)^2)\right| \le |B_1|^{1/2} E(B_1, B_1)^{1/8} |B_2|^{1/2} E(B_2, B_2)^{1/8} p^{1/8},$$ and the fourth-moment Fourier-convolution inequality on subsets of $\mathbb{Z}/p\mathbb{Z}$.
2. **Reciprocal $m$-Dissociativity & Fiber Multiplicity Bounds**: the reciprocal-sum uniqueness predicate on subsets of $\mathbb{Z}/p\mathbb{Z}$ together with its zero-fiber bound $\lambda(0) \le k! |A_2|^k$ and second-moment bound $\sum_{\xi} \lambda(\xi)^2 \le (2k)! |A_2|^{2k}$.

**Main declarations**

- `FlatExponentialSum.norm_stdAddChar`, `FlatExponentialSum.conj_stdAddChar`, `FlatExponentialSum.parseval_stdAddChar_mul`, `FlatExponentialSum.norm_quadPhase_sum_le_addEnergy`, `FlatExponentialSum.norm_fourier_fourthMoment_pow_four_le`: Parseval identity, quadratic-phase additive-energy inequality, and fourth-moment Fourier-convolution inequality.
- `FlatExponentialSum.IsReciprocalDissociative`, `FlatExponentialSum.exists_perm_of_fiber_card_eq`, `FlatExponentialSum.reciprocalDiffFiber`, `FlatExponentialSum.reciprocalDiffCount`, `FlatExponentialSum.sum_reciprocalDiffCount`, `FlatExponentialSum.reciprocalDiffCount_zero_le`, `FlatExponentialSum.sum_sq_reciprocalDiffCount_le`: reciprocal dissociativity and fiber bounds.

**Literature-linked results**

- *theorem, close match* — Quadratic-phase Cauchy-Schwarz additive-energy bounds and fourth-moment estimates under reciprocal dissociativity. (15 declarations; Bourgain 2005; Bourgain, Glibichuk & Konyagin 2006; Bourgain, Katz & Tao 2004)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Bourgain 2005](https://doi.org/10.1007/s00039-005-0500-4), *Estimates on exponential sums related to the Diffie–Hellman Distributions*; [Bourgain, Glibichuk & Konyagin 2006](https://doi.org/10.1112/s0024610706022721), *Estimates for the number of sums and products and for exponential sums in fields of prime order*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*


### Complex Restricted Isometry Property, Real Block Embedding, and Mutual Coherence

`PaperLib.NumberTheory.FlatExponentialSum.ComplexRIP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/ComplexRIP.lean) · 64 public theorems · 14 definitions · 811 lines

This module develops the Euclidean $\ell_2$ norm and sesquilinear inner product on finite complex coordinate spaces, $k$-sparse complex vectors, unit-norm column systems, mutual coherence, the Complex Restricted Isometry Property (`Matrix.IsComplexRestrictedIsometry`), zero-row and column-submatrix invariance, the $2m \times 2n$ real block embedding (`Matrix.realifyRIP`) into `Matrix.IsRestrictedIsometry`, and the Gershgorin coherence-to-RIP bound (`Matrix.isComplexRestrictedIsometry_of_isCoherenceBounded`).

**Main declarations**

- `Matrix.cvecL2NormSq`, `Matrix.cvecL2Norm`, `Matrix.cvecInner`, `Matrix.IsComplexSparseVec`, `Matrix.cvecSparseSupport`: complex $\ell_2$ geometry and sparsity predicates.
- `Matrix.IsUnitNormCols`, `Matrix.IsCoherenceBounded`, `Matrix.columnCoherence`: unit-norm columns and mutual coherence parameter $\mu = \max_{r \ne s} |\langle u_r, u_s \rangle|$.
- `Matrix.IsComplexRestrictedIsometry`, `Matrix.padZeroRows`, `Matrix.submatrixCols`: complex RIP and structural preservation under zero-row padding and injective column selection.
- `Matrix.realifyRIP`, `Matrix.IsComplexRestrictedIsometry.isRestrictedIsometry_realifyRIP`: replacing each entry $a + i b$ by $\begin{psmallmatrix} a & b \\ -b & a \end{psmallmatrix}$ transfers complex RIP of order $k$ and constant $\delta$ to real `Matrix.IsRestrictedIsometry` of the same order $k$ and constant $\delta$.
- `Matrix.isComplexRestrictedIsometry_of_isCoherenceBounded`, `Matrix.isComplexRestrictedIsometry_of_columnCoherence`: unit-norm column matrices with coherence $\mu$ satisfy complex RIP of order $k \ge 1$ with constant $(k - 1) \mu$.
- `Matrix.complexRIP_witness_identity_two`: concrete nontrivial witness on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Unit-norm columns, column coherence parameters, and mutual-coherence bounds. (16 declarations; Welch 1974; Candès 2008; Mixon 2015)
- *theorem, exact match* — Complex restricted isometry property, real embedding preserving l2 norms and sparsity, and coherence-to-RIP Gershgorin criteria. (48 declarations; Candes & Tao 2005; Candès 2008; Bandeira, Fickus, Mixon & Moreira 2016)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*; [Candès 2008](https://doi.org/10.1016/j.crma.2008.03.014), *The restricted isometry property and its implications for compressed sensing*; [Mixon 2015](https://doi.org/10.1007/978-3-319-16042-9_13), *Explicit Matrices with the Restricted Isometry Property: Breaking the Square-Root Bottleneck*; [Candes & Tao 2005](https://doi.org/10.1109/tit.2005.858979), *Decoding by Linear Programming*; [Bandeira, Fickus, Mixon & Moreira 2016](https://doi.org/10.1007/s00365-015-9310-6), *Derandomizing Restricted Isometries via the Legendre Symbol*


### Dilation Additive Energy and Probability-Measure Convolution Bounds over Prime Fields

`PaperLib.NumberTheory.FlatExponentialSum.DilationMeasureEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/DilationMeasureEnergy.lean) · 25 public theorems · 12 definitions · 1,411 lines

Discrete `L¹`/`L²` norms, additive convolution, set/measure dilations, and probability measures on `ZMod p`, proving unconditional prime-field dilation additive energy and probability-measure convolution bounds with explicit saving exponent `bourgainExp = 1 / 6`.

**Main declarations**

- `FlatExponentialSum.zmodL1Norm`, `FlatExponentialSum.zmodL2Norm`, `FlatExponentialSum.zmodConv`, `FlatExponentialSum.zmodIndicator`, `FlatExponentialSum.zmodDilateSet`, `FlatExponentialSum.zmodDilateMeasure`, `FlatExponentialSum.IsZModProbMeasure`.
- `FlatExponentialSum.zmodL2Norm_zmodConv_le_l1_mul_l2`, `FlatExponentialSum.zmodL2Norm_zmodConv_le_l2_mul_l1`, `FlatExponentialSum.zmodL1Norm_zmodDilateMeasure`, `FlatExponentialSum.zmodL2Norm_zmodDilateMeasure`, `FlatExponentialSum.zmodL2Norm_zmodConv_zmodIndicator_sq`.
- `FlatExponentialSum.bourgainExp`, `FlatExponentialSum.bourgainExp_pos`, `FlatExponentialSum.exists_dilation_addEnergy_sum_bound`.
- `FlatExponentialSum.exists_probMeasure_indicator_conv_l2_bound`, `FlatExponentialSum.exists_probMeasure_dilation_conv_l2_bound`, `FlatExponentialSum.dilationMeasureEnergy_witness_zmod5`.

**Literature-linked results**

- *theorem, close match* — ZMod p convolution Young inequalities, dilated indicator L2-energy bounds, and Bourgain additive-energy contraction estimates. (25 declarations; Bourgain, Glibichuk & Konyagin 2006; Bourgain, Katz & Tao 2004; Tao & Vu 2006)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Bourgain, Glibichuk & Konyagin 2006](https://doi.org/10.1112/s0024610706022721), *Estimates for the number of sums and products and for exponential sums in fields of prime order*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*


### Flat Exponential-Sum Cancellation for Quadratic Chirp Dictionaries

`PaperLib.NumberTheory.FlatExponentialSum.FlatChirpBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/FlatChirpBound.lean) · 9 public theorems · 3 definitions · 1,142 lines

Flags: 1 formalization caveat

This module proves polynomial cancellation for bilinear sums of inner products between disjoint subsets $\Omega_1, \Omega_2 \subseteq \mathcal{A} \times \mathcal{B}$ of size at most $\sqrt{p}$ in the quadratic chirp dictionary over $\mathbb{Z}/p\mathbb{Z}$, assuming $\mathcal{A}$ has size at most $p^\alpha$ and is reciprocally $m$-dissociative while $\mathcal{B}$ has subcubic additive energy on all subsets of size at least $p^{1/3}$.

**Main declarations**

- `FlatExponentialSum.HasSubcubicEnergyAboveCubeRoot`: subset additive-energy hypothesis $\forall S \subseteq \mathcal{B},\, |S| \ge p^{1/3} \implies E(S, S) \le p^{-\gamma} |S|^3$.
- `FlatExponentialSum.flatChirpExp`: flat chirp saving exponent $\varepsilon_1 = \frac{c_0 \gamma}{20} - \frac{43 \alpha}{m}$ with $c_0 = \frac{1}{6}$.
- `FlatExponentialSum.quadPhaseBilinearSum`, `FlatExponentialSum.norm_quadPhaseBilinearSum_comm`: Legendre-weighted bilinear quadratic-phase sum and its swap symmetry.
- `FlatExponentialSum.exists_flat_chirp_sum_bound`: polynomial saving bound $\left|\sum_{p_1 \in \Omega_1} \sum_{p_2 \in \Omega_2} \langle u_{p_1}, u_{p_2}\rangle\right| \le p^{1/2 - \varepsilon_1}$ for all primes $p \ge p_0$.

**Literature-linked results**

- *theorem, close match* — Quadratic-phase bilinear sums and nontrivial power-saving bounds on sets satisfying subcubic additive energy above p^(1/3). (9 declarations; Bourgain 2005; Bourgain, Glibichuk & Konyagin 2006; Mixon 2015)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Bourgain 2005](https://doi.org/10.1007/s00039-005-0500-4), *Estimates on exponential sums related to the Diffie–Hellman Distributions*; [Bourgain, Glibichuk & Konyagin 2006](https://doi.org/10.1112/s0024610706022721), *Estimates for the number of sums and products and for exponential sums in fields of prime order*; [Mixon 2015](https://doi.org/10.1007/978-3-319-16042-9_13), *Explicit Matrices with the Restricted Isometry Property: Breaking the Square-Root Bottleneck*


### Flat Restricted Isometry Property and Dyadic-Shell Lifting to Full RIP

`PaperLib.NumberTheory.FlatExponentialSum.FlatRIP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/FlatRIP.lean) · 8 public theorems · 7 definitions · 1,327 lines

This module formalizes the Flat Restricted Isometry Property (`Matrix.IsFlatRestrictedIsometry`) and the uniform disjoint flat-vector bound (`Matrix.IsUniformDisjointFlatBounded`), proving that controlling inner products solely between disjoint `{0, 1}`-valued column sums of support size at most `k` suffices (for `k ≥ 2 ^ 10`) to certify the full Complex Restricted Isometry Property of order `2 * s * k` with logarithmic overhead `44 * s * δ * log k` (and `44 * s * √δ * log k` under mutual coherence `μ ≤ 1 / k`).

**Main declarations**

- `Matrix.IsFlatRestrictedIsometry`, `Matrix.isFlatRestrictedIsometry_def`: Flat-RIP predicate requiring unit-norm columns and `‖⟨∑_{J₁} u_j, ∑_{J₂} u_j⟩‖ ≤ δ √(|J₁| |J₂|)` on disjoint sets of size `≤ k`.
- `Matrix.IsUniformDisjointFlatBounded`, `Matrix.isUniformDisjointFlatBounded_def`: uniform disjoint flat inner-product bound `‖⟨∑_{J₁} u_j, ∑_{J₂} u_j⟩‖ ≤ δ k`.
- `Matrix.IsFlatRestrictedIsometry.norm_cvecInner_disjoint_le`: bilinear disjoint-support bound `22 * s * δ * log k * ‖x‖_2 * ‖y‖_2` on supports of size `≤ s * k`.
- `Matrix.IsFlatRestrictedIsometry.isComplexRestrictedIsometry`: Flat-RIP of order `k ≥ 2 ^ 10` and constant `δ` implies Complex RIP of order `2 * s * k` with constant `44 * s * δ * log k`.
- `Matrix.isFlatRestrictedIsometry_of_coherence_and_uniform`: coherence `μ ≤ 1 / k` plus uniform disjoint flat bound `δ k` implies Flat-RIP with constant `√δ`.
- `Matrix.isComplexRestrictedIsometry_of_coherence_and_flat`: coherence `μ ≤ 1 / k` plus uniform disjoint flat bound `δ k` (`k ≥ 2 ^ 10`, `s ≥ 1`) implies Complex RIP of order `2 * s * k` with constant `44 * s * √δ * log k`.
- `Matrix.flatRIP_witness_identity`: concrete nontrivial witness at `k = 2 ^ 10`.

**Literature-linked results**

- *theorem, exact match* — Flat RIP bilinear inner-product bounds on disjoint sparse supports and derivation of RIP from coherence plus flat bounds. (8 declarations; Mixon 2015; Candès 2008; Bandeira, Fickus, Mixon & Moreira 2016; Welch 1974)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Mixon 2015](https://doi.org/10.1007/978-3-319-16042-9_13), *Explicit Matrices with the Restricted Isometry Property: Breaking the Square-Root Bottleneck*; [Candès 2008](https://doi.org/10.1016/j.crma.2008.03.014), *The restricted isometry property and its implications for compressed sensing*; [Bandeira, Fickus, Mixon & Moreira 2016](https://doi.org/10.1007/s00365-015-9310-6), *Derandomizing Restricted Isometries via the Legendre Symbol*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*


### Product-Grid Sumset Power Inequality

`PaperLib.NumberTheory.FlatExponentialSum.GridPowerIneq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/GridPowerIneq.lean) · 17 public theorems · 10 definitions · 1,344 lines

For integers `2 ≤ M` and `r : ℕ`, let `gridBox M r = {0, …, M - 1} ^ r ⊆ (Fin r → ℤ)` be the discrete `r`-dimensional cube of side length `M`, and let `τ_M = gridSumsetExp M ∈ (1 / 2, 1)` be the unique real solution of `(1 / M) ^ (2 * τ) + ((M - 1) / M) ^ τ = 1`. This module proves that every pair of finite subsets `A, B ⊆ gridBox M r` satisfies the sharp sumset power inequality `(#A * #B) ^ τ_M ≤ #(A + B)`, together with the quantitative lower bound `4 / 5 ≤ (2 * τ_M - 1) * (log (2 * M) / log 2)` for `2 ^ 15 ≤ M`.

**Main declarations**

- `FlatExponentialSum.gridBox`, `FlatExponentialSum.gridBox_def`, `FlatExponentialSum.card_gridBox`: the integer product grid `{0, …, M - 1} ^ r` and its size.
- `FlatExponentialSum.gridSumsetExp`, `FlatExponentialSum.gridSumsetExp_def`, `FlatExponentialSum.gridSumsetExp_mem_Ioo`, `FlatExponentialSum.gridSumsetExp_eq_spec`, `FlatExponentialSum.gridSumsetExp_unique`, `FlatExponentialSum.two_mul_gridSumsetExp_sub_one_ge`: the product-grid sumset exponent `τ_M` and its asymptotic lower bound.
- `FlatExponentialSum.IsURPath`, `FlatExponentialSum.isURPath_def`, `FlatExponentialSum.ur_path_power_ineq`, `FlatExponentialSum.max_conv_upper_power_ineq`, `FlatExponentialSum.max_conv_power_ineq`: ordered UR-path and unordered max-convolution power inequalities.
- `FlatExponentialSum.card_add_gridBox_ge`: the product-grid sumset power inequality `(#A * #B) ^ gridSumsetExp M ≤ #(A + B)`.
- `FlatExponentialSum.gridPowerIneq_witness`: concrete non-vacuity witness on `Fin 2 → ℤ`.

**Literature-linked results**

- *theorem, close match* — Up-right grid paths, grid-sumset exponent equation, max-convolution power inequalities, and sumset lower bounds |A + A| >= |A|^(1 + eps). (17 declarations; Tao & Vu 2006; Ruzsa 1992; Bourgain, Glibichuk & Konyagin 2006)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Ruzsa 1992](https://doi.org/10.1007/bf02454387), *Arithmetical progressions and the number of sums*; [Bourgain, Glibichuk & Konyagin 2006](https://doi.org/10.1112/s0024610706022721), *Estimates for the number of sums and products and for exponential sums in fields of prime order*


### High-Moment Quadratic-Phase Dispersion under Reciprocal Dissociativity

`PaperLib.NumberTheory.FlatExponentialSum.QuadraticDispersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/QuadraticDispersion.lean) · 12 public theorems · 6 definitions · 1,423 lines

Flags: 1 formalization caveat

This module establishes trilinear dispersion estimates over $\mathbb{Z}/p\mathbb{Z}$ for quadratic phase sums $$T_{a_1}(A_2, B) = \sum_{b_1 \in B} \sum_{a_2 \in A_2} \sum_{b_2 \in \Omega_2(a_2)} \psi(a_1, a_2) \, e_p\!\left(\frac{(b_1 - b_2)^2}{4(a_1 - a_2)}\right),$$ where $A$ is reciprocally $m$-dissociative, $A_2 \subseteq A$ has size $|A_2| \ge p^{\gamma/2}$, $|\Omega_2(a_2)| \le M_2$ with $|A_2| M_2 \le 2\sqrt{p}$, and $B \subseteq \mathbb{Z}/p\mathbb{Z}$ satisfies $p^{1/2 - 6\alpha} \le |B| \le \sqrt{p}$ and small difference-set doubling $|B - B| \le p^{28\alpha} |B|$.

**Main declarations**

- `FlatExponentialSum.paramSlice`: vertical slice $\Omega(a) = \{b : (a, b) \in \Omega\}$.
- `FlatExponentialSum.dispersionExp`: polynomial saving exponent $\varepsilon_2 = \frac{c_0 \gamma}{20} - \frac{42 \alpha}{m}$ with $c_0 = \frac{1}{6}$.
- `FlatExponentialSum.weightedQuadPhaseTrilinearSum`, `FlatExponentialSum.quadPhaseTrilinearSum`: bounded-weight and Legendre-weighted trilinear quadratic-phase sums.
- `FlatExponentialSum.exists_weightedQuadPhaseTrilinearSum_bound`, `FlatExponentialSum.exists_quadPhaseTrilinearSum_bound`: high-moment trilinear dispersion bounds $|T_{a_1}(A_2, B)| \le |B| p^{1/2 - \varepsilon_2}$.

**Literature-linked results**

- *theorem, close match* — Weighted quadratic-phase trilinear exponential sums over parameter slices and dispersion-based cancellation bounds. (12 declarations; Bourgain 2005; Bourgain, Glibichuk & Konyagin 2006; Mixon 2015)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Bourgain 2005](https://doi.org/10.1007/s00039-005-0500-4), *Estimates on exponential sums related to the Diffie–Hellman Distributions*; [Bourgain, Glibichuk & Konyagin 2006](https://doi.org/10.1112/s0024610706022721), *Estimates for the number of sums and products and for exponential sums in fields of prime order*; [Mixon 2015](https://doi.org/10.1007/978-3-319-16042-9_13), *Explicit Matrices with the Restricted Isometry Property: Breaking the Square-Root Bottleneck*


### Thin Fourier Iteration and Symmetric Residue Interval Bounds

`PaperLib.NumberTheory.FlatExponentialSum.ThinFourierIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/ThinFourierIteration.lean) · 31 public theorems · 16 definitions · 1,426 lines

Flags: 1 formalization caveat

Additive exponential `addExp`, normalized Fourier bias modulo $N$, modular inverse reciprocity, and the dyadic prime-inverse residue iteration $r + s p^{-1} \bmod q$ with distinctness, zero-shift collision witness, iterative Fourier bias bound, and symmetric residue interval bounds.

**Main declarations**

- `FlatExponentialSum.addExp`, `FlatExponentialSum.multisetFourierBias`, `FlatExponentialSum.finsetFourierBias`, `FlatExponentialSum.modInvNat`, `FlatExponentialSum.modInv_reciprocity`.
- `FlatExponentialSum.iteratedResidueMultiset`, `FlatExponentialSum.iteratedResidueFinset`, `FlatExponentialSum.iteratedResidue_nodup`, `FlatExponentialSum.multisetFourierBias_iterated_le`, `FlatExponentialSum.ne_zero_of_mem_iteratedResidueFinset`, `FlatExponentialSum.iteratedResidue_not_nodup_of_zero_mem`.
- `FlatExponentialSum.symmIntervalFull`, `FlatExponentialSum.symmIntervalNonzero`, `FlatExponentialSum.multisetFourierBias_symmIntervalFull_le`, `FlatExponentialSum.multisetFourierBias_symmIntervalFull_fifteen_le`, `FlatExponentialSum.multisetFourierBias_symmInterval_fifteen_le`, `FlatExponentialSum.thinFourierIteration_witness`.

**Literature-linked results**

- *theorem, exact match* — Fourier bias norms, modular inversion reciprocity, iterated residue sets, and exponential cancellation on symmetric intervals. (31 declarations; Bourgain, Glibichuk & Konyagin 2006; Bourgain 2005; Bourgain, Katz & Tao 2004)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Bourgain, Glibichuk & Konyagin 2006](https://doi.org/10.1112/s0024610706022721), *Estimates for the number of sums and products and for exponential sums in fields of prime order*; [Bourgain 2005](https://doi.org/10.1007/s00039-005-0500-4), *Estimates on exponential sums related to the Diffie–Hellman Distributions*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*


### Turán Power Sums, Thin Fourier Sets, and Explicit Coherence Bounds

`PaperLib.NumberTheory.FlatExponentialSum.TuranPowerSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FlatExponentialSum/TuranPowerSums.lean) · 22 public theorems · 4 definitions · 1,265 lines

This module formalizes Turán's power-sum maximum `turanPowerMax`, the normalized Vandermonde-type power matrix `turanMatrix`, and the exact bridge identifying the column mutual coherence of `turanMatrix N z` on unit-circle tuples with $n^{-1} M_{N - 1}(z)$ together with its complex and realified Restricted Isometry Property consequences. Combining the dyadic residue iteration with explicit prime-counting bounds, we establish the single-iteration and two-iteration explicit thin Fourier residue set constructions modulo primes $N$, as well as the unconditional explicit complex unit-tuple construction for Turán's problem and its low-coherence RIP matrix corollaries.

**Main declarations**

- `FlatExponentialSum.turanPowerMax`, `FlatExponentialSum.turanMatrix`: Turán power-sum maximum and normalized power matrix.
- `FlatExponentialSum.isUnitNormCols_turanMatrix`, `FlatExponentialSum.columnCoherence_turanMatrix`, `FlatExponentialSum.isComplexRestrictedIsometry_turanMatrix`, `FlatExponentialSum.isRestrictedIsometry_realifyRIP_turanMatrix`, `FlatExponentialSum.turanPowerMax_residueRoots_eq`: Turán-to-coherence and RIP bridge.
- `FlatExponentialSum.exists_oneIter_thinFourier_set`, `FlatExponentialSum.exists_twoIter_thinFourier_set`, `FlatExponentialSum.exists_twoIter_thinFourier_set_simple`: explicit one-step and two-step thin Fourier residue sets modulo primes.
- `FlatExponentialSum.exists_turan_unitTuple`, `FlatExponentialSum.exists_turan_unitTuple_simple`, `FlatExponentialSum.exists_turan_unitTuple_inv_nat`, `FlatExponentialSum.exists_turan_coherence_rip_matrix`, `FlatExponentialSum.turanPowerSums_witness`: explicit Turán unit tuples and RIP matrices.

**Literature-linked results**

- *theorem, exact match* — Existence of one- and two-step iterated thin Fourier-bias residue sets in finite prime fields. (3 declarations; Bourgain 2005; Bourgain, Glibichuk & Konyagin 2006)
- *theorem, exact match* — Turan power-sum maximum, column coherence of unit-modulus Turan matrices, and coherence-to-RIP constructions. (19 declarations; Montgomery 1994; Mixon 2015; Welch 1974)

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Bourgain 2005](https://doi.org/10.1007/s00039-005-0500-4), *Estimates on exponential sums related to the Diffie–Hellman Distributions*; [Bourgain, Glibichuk & Konyagin 2006](https://doi.org/10.1112/s0024610706022721), *Estimates for the number of sums and products and for exponential sums in fields of prime order*; [Montgomery 1994](https://doi.org/10.1090/cbms/084), *Ten Lectures on the Interface between Analytic Number Theory and Harmonic Analysis*; [Mixon 2015](https://doi.org/10.1007/978-3-319-16042-9_13), *Explicit Matrices with the Restricted Isometry Property: Breaking the Square-Root Bottleneck*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*


