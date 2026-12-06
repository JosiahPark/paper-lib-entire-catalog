# Sieve Methods

Area `PaperLib.NumberTheory.SieveMethods` of DeepMind's PaperLib: 12 modules, 986 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BilinearProgressionSum` | 52 | Hyperbolic Bilinear Progression Sums and the Bombieri–Vinogradov Theorem |
| `VaughanDispersion/AdditiveMinorArcs` | 72 | Additive Minor-Arc Exponential Sums and Vaughan's Bilinear Estimate |
| `VaughanDispersion/BombieriVinogradovAssembly` | 85 | Bombieri–Vinogradov Bilinear Scale Assembly, Variance Bridge, and the $x^{1/2}$ Barrier |
| `VaughanDispersion/CharacterOrthogonality` | 93 | Dirichlet Character Orthogonality, Plancherel Dispersion, and Conductor Reduction |
| `VaughanDispersion/CoprimeTotientSums` | 80 | Euler Totient Supermultiplicativity, Conductor Rearrangement, and Coprime Defect Bounds |
| `VaughanDispersion/DiscreteVariableSeparation` | 87 | Exact Dyadic Prefix Variable Separation for Hyperbolic Bilinear Sums |
| `VaughanDispersion/DivisorMomentBounds` | 117 | Divisor Moment Bounds, von Mangoldt $L^2$ Energy, and Dyadic Hyperbolic Partitions |
| `VaughanDispersion/MultiplicativeLargeSieve` | 61 | Multiplicative Large Sieve, Gauss-Sum Reduction, and Bilinear Dispersion |
| `VaughanDispersion/ProgressionHyperbola` | 77 | Arithmetic-Progression Hyperbola Method and Unconditional Type I Equidistribution |
| `VaughanDispersion/SiegelWalfiszInput` | 76 | Siegel–Walfisz Character-Sum Input, Small-Conductor Transfer, and Progression Reductions |
| `VaughanDispersion/TruncatedDirichletRing` | 99 | Truncated Dirichlet Convolution Ring and Vaughan–Heath-Brown Identities |
| `VaughanMangoldtSplit` | 87 | Vaughan's Identity, Unconditional Type I Equidistribution, and Minor-Arc Sums |

### Hyperbolic Bilinear Progression Sums and the Bombieri–Vinogradov Theorem

`PaperLib.NumberTheory.SieveMethods.BilinearProgressionSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/BilinearProgressionSum.lean) · 52 public theorems · 3 definitions · 1,483 lines

Synthesizes R. C. Vaughan (*C. R. Acad. Sci. Paris Sér. A* **285** (1977), A981–A983) and H. Davenport (*Multiplicative Number Theory*, 3rd ed., GTM **74**, 2000, Ch. 28) in five sections:

1. Shell dispersion: `DiscreteVariableSeparation.hyperbolic_multiplicative_largeSieve_transfer`, `MultiplicativeLargeSieve.multiplicative_large_sieve_sharp`, `CoprimeTotientSums.sum_Ioc_dyadic_inv_totient_mul_le`, and `BombieriVinogradovAssembly.davenportBoxFactor_le_three_regime`.
2. Type II dispersion: `bilinearProgressionDispersion`, `largeConductorBilinearDispersion`, `TruncatedDirichletRing.mangoldtHigh`, and `TruncatedDirichletRing.typeIIKernel` (`L = 5`).
3. Assembly: `SiegelWalfiszInput.smallConductorErrorSum` and `Chebyshev.maxPsiModError`.
4. Equidistribution & BDH: `SiegelWalfiszInput.maxPsiLinearError`, `maxThetaLinearError`, `Chebyshev.maxThetaModError`, `Chebyshev.maxPsiModErrorInterval`, `Chebyshev.exists_bombieri_vinogradov_psiIntMod`, `BombieriVinogradovAssembly.weightedModulusVariance`.
5. Barriers: `DivisorMomentBounds.hyperbolicRegion`, `Q = 2 N`, `D > √x`, `U = 1`, `4 ∣ n - 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`hyperbolicShellCharDispersion`, `hyperbolicShellCharDispersion_def`, `hyperbolicShellCharDispersion_zero_right`, `hyperbolicShellCharDispersion_self`, `hyperbolicShellCharDispersion_zero_scale`, `hyperbolicShellCharDispersion_nonneg`, `hyperbolicShellCharDispersion_mono_right`, `filter_Ioc_div_mul_le_eq`, `davenportWeighted_hyperbolicShell_le`, `hyperbolicShellCharDispersion_dyadic_le_boxFactor`, `hyperbolicShellCharDispersion_dyadic_le_three_regime`, `hyperbolicShellCharDispersion_eq_sum_dyadicConductor`, `hyperbolicShellCharDispersion_le_dyadicConductorMajorant`, `bilinearProgressionDispersion`, `bilinearProgressionDispersion_def`, `bilinearProgressionDispersion_zero_Q`, `bilinearProgressionDispersion_one_Q`, `bilinearProgressionDispersion_zero_N`, `bilinearProgressionDispersion_nonneg`, `vaughanTypeII_eq_bilinearSeq_on_Icc`, `largeConductorBilinearDispersion`, `largeConductorBilinearDispersion_def`, `largeConductorBilinearDispersion_zero_Q`, `largeConductorBilinearDispersion_self`, `largeConductorBilinearDispersion_nonneg`, `bilinearProgressionDispersion_le_largeConductor_at_one`, `sum_Ioc_primitive_bilinearTwistedSum_le_sum_shells`, `largeConductorBilinearDispersion_le_majorant`, `vaughanTypeII_largeConductorDispersion_le_envelope`, `vaughan_typeI_discrepancy_sum_le`, `norm_twistedSum_le_totient_mul_natModMaxDiscrepancy`, `vaughan_davenport_dispersion_decomposition`, `vaughan_davenport_bombieriVinogradov_vonMangoldt`, `abs_coprimeProgDiscrepancy_le_natModMaxDiscrepancy`, `vaughan_davenport_bombieriVinogradov_progressionSum`, `vaughan_davenport_bombieriVinogradov_maxPsiModError`, `vaughan_davenport_bombieriVinogradov_maxPsiLinearError`, `vaughan_davenport_bombieriVinogradov_theta`, `maxPsiLinearError_le_maxPsiModErrorInterval`, `exists_bombieriVinogradov_four_observables` …

**Literature-linked results**

- *theorem, close match* — Establishes hyperbolic shell dispersion bounds, Type II bilinear progression variance estimates, and the Bombieri-Vinogradov theorem. (52 declarations; Heath-Brown 1982; Fouvry 1984; Fouvry & Iwaniec 1980)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Heath-Brown 1982](https://doi.org/10.4153/cjm-1982-095-9), *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*; [Fouvry 1984](https://doi.org/10.1007/bf02392198), *Autour du théorème de Bombieri-Vinogradov*; [Fouvry & Iwaniec 1980](https://doi.org/10.1112/s0025579300010032), *On a theorem of Bombieri–Vinogradov type*


### Additive Minor-Arc Exponential Sums and Vaughan's Bilinear Estimate

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.AdditiveMinorArcs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/AdditiveMinorArcs.lean) · 72 public theorems · 7 definitions · 1,401 lines

Formalizes R. C. Vaughan's (1977) minor-arc exponential-sum estimates and H. Davenport's (Ch. 24, 28) linear, logarithmic, reciprocal-distance, and bilinear trigonometric bounds:

1. `addPhase`, `distInt`: $e(x) = \exp(2\pi i x)$, nearest-integer norm $\|x\|$, and Jordan's bounds $2 \|x\| \le |\sin(\pi x)|$ and $4 \|x\| \le \|1 - e(x)\|$.
2. `minorArcCap`, `linearPhaseSum`, `logPhaseSum`: geometric cancellation $(2 \|\theta\|)^{-1}$ and Abel summation for logarithmic phase sums.
3. `bijOn_zmod_affine_Ioc`, `sum_Ioc_min_inv_two_mul_distInt_le`, `sum_Icc_min_inv_two_mul_distInt_le`, `sum_Icc_min_div_inv_two_mul_distInt_le`: modular spacing and block/global reciprocal sums under $|\alpha - a/q| \le q^{-2}$, $\gcd(a, q) = 1$.
4. `rectBilinearPhaseSum`, `norm_rectBilinearPhaseSum_sq_le_min`, `norm_rectBilinearPhaseSum_sq_le_of_rat_approx`: Vaughan's Cauchy–Schwarz bilinear dispersion bound and explicit minor-arc saving.
5. Rational evaluations ($\theta = 1/2, 1/3, 1/4$), saving witness, and sharpness counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`addPhase`, `addPhase_def`, `addPhase_zero`, `addPhase_intCast`, `addPhase_one`, `addPhase_add`, `addPhase_neg`, `norm_addPhase`, `star_addPhase`, `addPhase_add_intCast`, `norm_one_sub_addPhase`, `distInt`, `distInt_def`, `distInt_nonneg`, `distInt_le_half`, `distInt_le_abs_sub_int`, `exists_int_distInt_eq`, `distInt_add_intCast`, `distInt_zero`, `distInt_intCast`, `distInt_neg`, `distInt_add_le`, `distInt_eq_zero_iff`, `le_distInt_of_mem_Icc`, `two_mul_distInt_le_abs_sin_pi_mul`, `four_mul_distInt_le_norm_one_sub_addPhase`, `minorArcCap`, `minorArcCap_def`, `minorArcCap_of_distInt_eq_zero`, `minorArcCap_of_distInt_ne_zero`, `minorArcCap_nonneg`, `minorArcCap_le_left`, `minorArcCap_le_inv_two_mul_distInt`, `minorArcCap_mono_left`, `min_le_minorArcCap`, `linearPhaseSum`, `linearPhaseSum_def`, `linearPhaseSum_self`, `linearPhaseSum_eq_zero_of_le`, `one_sub_addPhase_mul_linearPhaseSum` …

**Literature-linked results**

- *theorem, close match* — Proves Jordan trigonometric lower bounds, reciprocal-distance sums over arithmetic progressions, and Vaughan's minor-arc bilinear exponential-sum estimate. (72 declarations; Heath-Brown 1982; Montgomery & Vaughan 2006)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Heath-Brown 1982](https://doi.org/10.4153/cjm-1982-095-9), *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Bombieri–Vinogradov Bilinear Scale Assembly, Variance Bridge, and the $x^{1/2}$ Barrier

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.BombieriVinogradovAssembly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/BombieriVinogradovAssembly.lean) · 85 public theorems · 14 definitions · 1,308 lines

Formalizes the analytic assembly of the Bombieri–Vinogradov theorem following H. Davenport, *Multiplicative Number Theory*, 3rd ed., GTM 74, Springer (2000), Ch. 28, §§4–5, building on R. C. Vaughan (*C. R. Acad. Sci. Paris Sér. A* **285** (1977), A981–A983; Davenport Ch. 24):

1. **Davenport's Three-Regime Hyperbola Bound**: $\mathcal{B}(D, M, K) \le x/D + x/\sqrt{U} + x/\sqrt{V} + D\sqrt{x}$ via exact radical dominance $\sqrt{a + b^2} \le \sqrt{a} + b$.
2. **Dyadic Conductor and Bilinear Scale Summation**: finite geometric summation over $D_j = Q_0 2^j \le Q$ and $M_i = U 2^i$, plus logarithmic step-count bounds.
3. **Explicit Parameter Optimization ($B = A + L + 1$)**: closed-form constants $C, C' > 0$ bounding Type II, Type I, and small-$x$ envelopes by $O_{A, L}(x (\log x)^{-A})$ for all $x \ge 3$ and $0 < Q \le x^{1/2}(\log x)^{-B}$.
4. **Barban–Davenport–Halberstam $L^2$ Variance Bridge**: $L^1$–$L^\infty$ interpolation to $\sum_{q \le Q} \varphi(q) E(q)^2 \le 2 C x^2 (\log x)^{-(A-1)}$, dual Cauchy–Schwarz, and the elementary Chebyshev progression bound for $\psi(N; q, a)$.
5. **Sanity Evaluations, Witnesses, and Sharpness**: concrete values ($B(2, 5) = 8$, $\mathcal{B}(1, 1, 1) = 2$, $\mathcal{B}(2, 4, 4) = 16$, $\mathcal{B}(3, 16, 16) = 400/3$), non-vacuity witnesses, and unconditional failures above $D = \sqrt{x}$, at $U = 1$, and for $\psi(N; q, 1)$ over $N < q \le 2N$ ($\ge N / 2$).

**Main declarations**

- In `namespace NumberTheory.SieveMethods.VaughanDispersion.BombieriVinogradovAssembly`:
- `davenportBoxFactor`, `sqrt_add_sq_mul_sqrt_add_sq_le`, `davenportBoxFactor_le_unscaled`, `davenportBoxFactor_le_three_regime`
- `dyadicConductorSum`, `dyadicConductorSum_le_majorant`, `sum_davenportBoxFactor_dyadic_le`, `dyadicBilinearScaleSum`, `dyadicBilinearScaleSum_le`
- `bvExponent`, `bvConductorCutoff`, `bvScaleCutoff`, `typeIIEnvelope_at_bvParams_le`, `typeIRemainderEnvelope_at_bvParams_le`, `bombieriVinogradov_parameter_optimization`
- `weightedModulusVariance`, `bdh_variance_le_of_l1_dispersion`, `l1_dispersion_sq_le_totient_harmonic_mul_bdh_variance`, `chebyshevPsiProg`, `chebyshevPsiProg_le_elementary`
- `mul_sqrt_le_davenportBoxFactor_diag`, `not_exists_polylog_saving_above_sqrt_barrier`, `le_davenportBoxFactor_unit_left`, `not_exists_polylog_saving_at_unit_cutoff`, `half_mul_le_sum_Ioc_chebyshevPsiProg_one_error`, `not_exists_polylog_progression_bound_at_two_mul`

**Literature-linked results**

- *theorem, close match* — Proves Davenport's three-regime hyperbola bound, dyadic bilinear scale summation, and variance-to-max-discrepancy assembly for Bombieri-Vinogradov. (85 declarations; Fouvry 1984; Fouvry & Iwaniec 1980; Heath-Brown 1982)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Greaves 2001](https://doi.org/10.1007/978-3-662-04658-6), *Sieves in Number Theory*; [Fouvry 1984](https://doi.org/10.1007/bf02392198), *Autour du théorème de Bombieri-Vinogradov*; [Fouvry & Iwaniec 1980](https://doi.org/10.1112/s0025579300010032), *On a theorem of Bombieri–Vinogradov type*; [Heath-Brown 1982](https://doi.org/10.4153/cjm-1982-095-9), *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*


### Dirichlet Character Orthogonality, Plancherel Dispersion, and Conductor Reduction

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.CharacterOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/CharacterOrthogonality.lean) · 93 public theorems · 17 definitions · 1,336 lines

For $f : \mathbb{N} \to \mathbb{C}$ on a finite set $S \subseteq \mathbb{N}$ and modulus $q \ge 1$, the distribution of $f$ across $u \in (\mathbb{Z}/q\mathbb{Z})^\times$ relative to $\varphi(q)^{-1} \sum_{n \in S,\, (n, q) = 1} f(n)$ is governed by Dirichlet characters modulo $q$ (H. Davenport, *Multiplicative Number Theory*, 3rd ed., GTM 74, Springer, 2000, Chs. 4, 24, 28; R. C. Vaughan, *C. R. Acad. Sci. Paris Sér. A* 285 (1977), A981–A983):

1. **Discrepancy and dispersion**: `classSum`, `coprimeTotal`, `classDiscrepancy`, `dispersionL2`, `maxClassDiscrepancy`, `natModMaxDiscrepancy`, and real wrappers `realClassSum` through `realMaxClassDiscrepancy`.
2. **Fourier inversion and Plancherel**: dual orthogonality on $(\mathbb{Z}/q\mathbb{Z})^\times$, inversion for `classSum` and `classDiscrepancy`, the $L^1$ bound on `maxClassDiscrepancy`, the Plancherel identity for `dispersionL2`, and the uncentered second-moment decomposition.
3. **Conductor reduction and outer-$r$ bilinear factorization**: pointwise identity $\chi(n) = \mathbf{1}_{(n, q/d) = 1}\,\chi^*(n)$, `coprimeRestrict`, the divisor-primitive bijection, outer-$r$ modulus rearrangement over $2 \le q \le Q$, and multiplicative separation of $(m k, r) = 1$ for `bilinearTwistedSum` and `bilinearSeq`.
4. **Sanity checks and sharpness witnesses**: explicit evaluations at $q = 3, 4$, sharpness of subtracting $\chi = 1$ at $q = 3$, upper-bound equality at $q = 4$, and an imprimitive character modulo $6$ witnessing $\chi(2) = 0 \ne \chi^*(2)$.

**Main declarations**

- **Section 1**: `classSum`, `coprimeTotal`, `isUnit_natCast_zmod_iff_coprime`, `classDiscrepancy`, `dispersionL2`, `maxClassDiscrepancy`, `sq_maxClassDiscrepancy_le_dispersionL2`, `dispersionL2_le_totient_mul_sq_maxClassDiscrepancy`, `natModMaxDiscrepancy`, `realDispersionL2`.
- **Section 2**: `twistedSum`, `twistedSum_one`, `apply_unit_inv_eq_star`, `classSum_eq_inv_totient_mul_sum_twistedSum`, `classDiscrepancy_eq_inv_totient_mul_sum_nonprincipal`, `maxClassDiscrepancy_le_inv_totient_mul_sum_nonprincipal`, `dispersionL2_eq_inv_totient_mul_sum_nonprincipal`.
- **Section 3**: `conductor_pos`, `ne_one_iff_one_lt_conductor`, `conductor_mul_quotient`, `coprimeRestrict`, `apply_natCast_eq_coprimeIndicator_mul_primitiveCharacter`, `sum_nonprincipal_eq_sum_divisors_primitive`, `sum_Icc_divisors_erase_one_eq_sum_outer_quotient`, `bilinearTwistedSum`, `sum_Icc_inv_totient_nonprincipal_bilinearTwistedSum_le`.
- **Section 4**: `dispersionL2_indicatorOneSeq_mod_three`, `uncentered_ne_dispersionL2_const_one_mod_three`, `dispersionL2_altModFourSeq`, `exists_imprimitive_mod_six_apply_two_ne_primitive`.

**Literature-linked results**

- *theorem, close match* — Establishes Dirichlet character orthogonality, Plancherel L2 dispersion identities, and reduction from composite moduli to primitive conductors. (93 declarations; Montgomery & Vaughan 2006; Fouvry & Iwaniec 1980)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Fouvry & Iwaniec 1980](https://doi.org/10.1112/s0025579300010032), *On a theorem of Bombieri–Vinogradov type*


### Euler Totient Supermultiplicativity, Conductor Rearrangement, and Coprime Defect Bounds

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.CoprimeTotientSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/CoprimeTotientSums.lean) · 80 public theorems · 2 definitions · 1,273 lines

In the Bombieri–Vinogradov dispersion argument (H. Davenport, *Multiplicative Number Theory*, 3rd ed., GTM 74, Springer, 2000, Ch. 24 & Ch. 28; R. C. Vaughan, *C. R. Acad. Sci. Paris* 285 (1977), A981–A983), twisted prime sums modulo composite $q \le Q$ are reduced to primitive characters $\chi^* \bmod d$ across conductors $d \mid q$ ($d > 1$) via four arithmetic pillars:

1. **Euler-totient supermultiplicativity and conductor quotients**: the exact identity $\varphi(a b)\,\varphi(\gcd(a, b)) = \varphi(a)\,\varphi(b)\,\gcd(a, b)$, supermultiplicativity $\varphi(a)\,\varphi(b) \le \varphi(a b)$ (strict for $a, b \ge 1$ iff $\gcd(a, b) > 1$), and $\varphi(q)^{-1} \le \varphi(d)^{-1}\,\varphi(q / d)^{-1}$ for $d \mid q$ ($q \ge 1$).
2. **Square-root bound and squarefree divisor expansion**: $n \le 2\,\varphi(n)^2$ for $n \ge 1$ (unique equality at $n = 2$), $\varphi(n)^{-1} \le 2 / \sqrt{n}$, the convergent tail $\sum_{d=1}^K (d\,\varphi(d))^{-1} \le 6$, and $k / \varphi(k) = \sum_{d \mid k,\, \mu^2(d) = 1} \varphi(d)^{-1}$ for $k \ge 1$.
3. **Cumulative reciprocal-totient sums and Davenport rearrangement**: two-sided bounds $\log(R + 1) \le \mathrm{recipTotientSum}(R) \le 12 (\log R + 1)$, the double-modulus conductor rearrangement inequality, and two-sided dyadic conductor-shell bridges between $\varphi(d)^{-1}$ and $(1 / D)\,(d / \varphi(d))$ on $D < d \le \min(2 D, Q)$.
4. **Non-coprime prime-power defect bounds**: exact prime-factor evaluation and logarithmic upper bounds $\sum_{1 \le n \le N,\, \gcd(n, q) > 1} \Lambda(n) \le \log q \, (\lfloor \log_2 N \rfloor + 1) \le 2 \log(q + 1) \log(N + 2)$ ($q \ge 1$), plus character level-change error bounds, small-modulus checks at $q \in \{2, 4, 6, 12\}$, and sharpness counterexamples.

**Main declarations**

- **Supermultiplicativity & conductor-quotient bounds**: `totient_eq_self_iff`, `totient_lt_self_iff`, `totient_mul_totient_gcd`, `totient_mul_eq_div_gcd_mul`, `totient_mul_ge`, `totient_mul_eq_iff`, `totient_mul_lt_iff`, `prod_totient_le_totient_prod`, `totient_mul_gcd_quotient_eq`, `totient_mul_div_le`, `totient_mul_div_eq_iff`, `totient_mul_div_lt_iff`, `inv_totient_le_mul_inv_totient_div`.
- **Square-root bound & squarefree expansion**: `le_totient_sq_of_odd`, `lt_totient_sq_of_odd_of_one_lt`, `two_pow_le_two_mul_totient_sq`, `le_two_mul_totient_sq`, `eq_two_mul_totient_sq_iff`, `inv_totient_le_sqrt_two_div_sqrt`, `inv_totient_le_two_div_sqrt`, `sum_Icc_two_inv_mul_sqrt_le`, `sum_Icc_one_inv_mul_sqrt_le`, `sum_Icc_inv_mul_totient_le_six`, `totient_prod_primes`, `div_totient_eq_prod_primeFactors`, `div_totient_eq_sum_filter_squarefree`, `div_totient_le_sum_divisors`.
- **Cumulative reciprocal-totient sums & conductor rearrangement**: `recipTotientSum`, `recipTotientSum_def`, `recipTotientSum_zero`, `recipTotientSum_one`, `recipTotientSum_succ`, `recipTotientSum_nonneg`, `recipTotientSum_pos`, `recipTotientSum_mono`, `sum_Icc_inv_le_log_add_one`, `recipTotientSum_le_six_mul`, `recipTotientSum_le`, `log_add_one_le_recipTotientSum`, `sum_Icc_divisors_gt_one_eq`, `sum_inv_totient_mul_divisors_le_tight`, `sum_inv_totient_mul_divisors_le`, `inv_totient_le_one_div_mul_div_totient`, `one_div_two_mul_div_totient_le_inv_totient`, `sum_Ioc_dyadic_inv_totient_mul_le`, `sum_Ioc_dyadic_inv_totient_mul_ge`.
- **Coprime prime-power defect & character level change**: `coprimeMangoldtDefect`, `coprimeMangoldtDefect_def`, `coprimeMangoldtDefect_zero_right`, `coprimeMangoldtDefect_one_right`, `coprimeMangoldtDefect_one_left`, `coprimeMangoldtDefect_nonneg`, `coprimeMangoldtDefect_eq_sum_primeFactors`, `sum_vonMangoldt_filter_one_lt_gcd_le_mul_natLog`, `sum_vonMangoldt_filter_one_lt_gcd_le`, `sum_vonMangoldt_filter_one_lt_gcd_le_two_mul_log`, `changeLevel_sub_eq_zero_of_gcd_eq_one`, `norm_changeLevel_sub_le_one_of_one_lt_gcd`, `norm_sum_vonMangoldt_changeLevel_sub_le_defect`, `norm_sum_vonMangoldt_changeLevel_sub_le`.
- **Small-parameter checks, witnesses & sharpness**: `totient_four`, `totient_six`, `totient_twelve`, `totient_mul_two_three_eq`, `totient_mul_two_two_lt`, `totient_mul_six_four_lt`, `totient_conductor_twelve_four_eq`, `totient_conductor_twelve_six_lt`, `two_eq_two_mul_totient_two_sq`, `recipTotientSum_two`, `recipTotientSum_four`, `recipTotientSum_six`, `recipTotientSum_twelve`, `coprimeMangoldtDefect_six_six`, `totient_mul_ne_of_one_lt_gcd`, `totient_two_mul_two_ne`, `exists_totient_mul_ne`, `not_forall_le_mul_totient_sq_of_lt_two`, `exists_gt_mul_totient_sq_of_lt_two`, `not_forall_inv_totient_le_div_sqrt_of_lt_sqrt_two`, `exists_recipTotientSum_gt`, `exists_pos_coprimeMangoldtDefect_and_rearrangement`.

**Literature-linked results**

- *theorem, close match* — Proves Euler-totient supermultiplicativity, gcd-quotient totient identities, dyadic inverse-totient sum bounds, and coprime omission estimates. (80 declarations; Montgomery & Vaughan 2006; Fouvry 1984)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Fouvry 1984](https://doi.org/10.1007/bf02392198), *Autour du théorème de Bombieri-Vinogradov*


### Exact Dyadic Prefix Variable Separation for Hyperbolic Bilinear Sums

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.DiscreteVariableSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/DiscreteVariableSeparation.lean) · 87 public theorems · 10 definitions · 1,346 lines

This module develops the exact combinatorial binary-tree variable-separation identity decoupling the discrete hyperbolic summation domain $m k \le N$ (equivalently $k < \min(K, \lfloor N/m\rfloor) + 1$ for $1 \le m$ and $k \le K$) into disjoint Cartesian rectangles indexed by dyadic tree depth $s < r$ and binary prefix quotient $t < 2^{r - 1 - s}$, together with $L^2$ fiber energy conservation and a general bilinear Large Sieve transfer theorem with zero truncation error.

**Main declarations**

- In `namespace NumberTheory.SieveMethods.VaughanDispersion.DiscreteVariableSeparation`:
- `dyadicLeftBlock`, `prefixBitActive`, `dyadicPrefixUnion`, `existsUnique_prefixBitActive_dyadicLeftBlock`, `dyadicPrefixUnion_eq_range`
- `dyadicDepth`, `hyperbolicBilinearSum`, `hyperbolicTwistedSum`, `leftFiberCoeff`, `rightBlockCoeff`, `hyperbolicBilinearSum_eq_rect_sum`
- `sum_norm_sq_leftFiberCoeff_le`, `sum_norm_sq_rightBlockCoeff_le`, `hyperbolic_largeSieve_transfer`, `hyperbolic_multiplicative_largeSieve_transfer`
- `modThreeCharFamily`, `hyperbolicIndicatorMatrix`, `not_exists_rank_one_hyperbolic_indicator`

**Literature-linked results**

- *theorem, close match* — Establishes exact dyadic prefix variable separation on discrete hyperbolas, fiber L2 energy conservation, and bilinear large-sieve transfer. (87 declarations; Heath-Brown 1982; Fouvry 1984)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Heath-Brown 1982](https://doi.org/10.4153/cjm-1982-095-9), *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*; [Fouvry 1984](https://doi.org/10.1007/bf02392198), *Autour du théorème de Bombieri-Vinogradov*


### Divisor Moment Bounds, von Mangoldt $L^2$ Energy, and Dyadic Hyperbolic Partitions

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.DivisorMomentBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/DivisorMomentBounds.lean) · 117 public theorems · 8 definitions · 1,317 lines

Foundational arithmetic moment estimates, coefficient $L^1$/$L^2$ energy bounds, and dyadic hyperbolic domain decompositions for Vaughan's four-part partition of $\Lambda$ and bilinear progression dispersion (following R. C. Vaughan 1977 and H. Davenport 2000, Chapters 24 and 28):

1. **Harmonic sums and cumulative divisor moments**: Real-valued harmonic partial sums `harmonicSum`, the divisor counting function `divisorCount` ($\tau(n)$), global submultiplicativity `divisorCount_mul_le`, the general Dirichlet divisor-switching identity `sum_Icc_sum_divisors_eq`, and the explicit first and second cumulative moment bounds `sum_Icc_divisorCount_le` and `sum_Icc_divisorCount_sq_le`.
2. **Von Mangoldt and Vaughan-weight $L^1$ and $L^2$ energy bounds**: Cumulative $L^1$ and $L^2$ energies `mangoldtEnergyL1` and `mangoldtEnergyL2` of the von Mangoldt function, elementary Dirichlet-floor and Chebyshev bounds (`sum_Icc_vonMangoldt_mul_div_eq_sum_log`, `sum_Icc_log_le_pred_mul_log`, `sum_Icc_log_le`, `sum_Icc_vonMangoldt_mul_div_le`, `mangoldtEnergyL1_le_linear`, `mangoldtEnergyL2_le`), general $L^2$ energy domination lemmas (`sum_Icc_sq_le_of_abs_le_log`, `sum_Icc_sq_le_of_abs_le_divisorCount`, `sum_Icc_sq_le_of_abs_le_divisorCount_mul_log`), and dyadic shell $L^2$ estimates (`sum_Ioc_divisorCount_sq_le`, `sum_Ioc_vonMangoldt_sq_le`, `sum_Ioc_sq_le_of_abs_le_log`, `sum_Ioc_sq_le_of_abs_le_divisorCount`).
3. **Dyadic hyperbolic scale partition**: Pairwise disjoint dyadic shells `dyadicShell U j` covering $(U, M]$ in at most $\lfloor \log_2(M / U) \rfloor + 1$ scales, together with the exact decomposition `sum_hyperbolicRegion_eq_sum_dyadicShell` and `sum_hyperbolicRegion_eq_sum_dyadicScale` of any bilinear sum over $\{(m, k) : U < m \land V < k \land m k \le N\}$ into at most $\lfloor \log_2 N \rfloor + 1$ disjoint dyadic $m$-shells, plus the single-scale Cauchy–Schwarz energy bound `sq_sum_dyadicShell_mul_le`.
4. **Small-parameter evaluations and sharpness counterexamples**: Exact evaluations at $N \in \{1, 2, 3, 4, 6\}$ (`divisorCount_two`, `divisorCount_three`, `divisorCount_four`, `divisorCount_six`, `sum_Icc_divisorCount_eval_small`, `sum_Icc_divisorCount_sq_eval_small`, `harmonicSum_two`, `harmonicSum_three`, `harmonicSum_four`, `harmonicSum_six`, `hyperbolicRegion_witness_six`), superlinear lower bounds `mul_log_sub_le_sum_Icc_divisorCount` and `mul_sq_log_add_one_sub_one_le_sum_Icc_divisorCount_sq` refuting any global linear $C N$ majorant (`not_exists_linear_bound_sum_Icc_divisorCount`, `not_exists_linear_bound_sum_Icc_divisorCount_sq`), and failure of strict multiplicativity $\tau(a b) = \tau(a)\,\tau(b)$ without coprimality (`divisorCount_two_mul_two_ne`, `divisorCount_mul_self_prime_lt`, `not_forall_divisorCount_mul_eq`).

**Public declarations** (extracted from source; the module docstring lists none)

`harmonicSum`, `harmonicSum_def`, `harmonicSum_zero`, `harmonicSum_one`, `harmonicSum_succ`, `harmonicSum_nonneg`, `harmonicSum_pos`, `harmonicSum_mono`, `harmonicSum_eq_harmonic`, `harmonicSum_le`, `log_add_one_le_harmonicSum`, `divisorCount`, `divisorCount_def`, `divisorCount_zero`, `divisorCount_one`, `divisorCount_prime`, `divisorCount_prime_pow`, `divisorCount_pos`, `divisorCount_eq_zero_iff`, `divisorCount_le_self`, `divisorCount_eq_sum_divisors_one`, `cast_divisorCount_eq_sum_divisors`, `divisorCount_mul_of_coprime`, `divisorCount_mul_le`, `sum_Icc_sum_divisors_eq`, `sum_Icc_divisorCount_eq_sum_div`, `sum_Icc_divisorCount_le_mul_harmonicSum`, `sum_Icc_divisorCount_le`, `sum_Icc_divisorCount_div_le_harmonicSum_sq`, `sum_Icc_divisorCount_div_le`, `sum_Icc_divisorCount_sq_eq`, `sum_Icc_divisorCount_sq_le_mul_harmonicSum_cube`, `sum_Icc_divisorCount_sq_le`, `mangoldtEnergyL1`, `mangoldtEnergyL1_def`, `mangoldtEnergyL1_zero`, `mangoldtEnergyL1_one`, `mangoldtEnergyL1_succ`, `mangoldtEnergyL1_nonneg`, `mangoldtEnergyL1_mono` …

**Literature-linked results**

- *theorem, close match* — Proves cumulative divisor second-moment bounds, von Mangoldt L1 and L2 energy estimates, and dyadic hyperbolic domain decompositions. (117 declarations; Montgomery & Vaughan 2006; Heath-Brown 1982)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Heath-Brown 1982](https://doi.org/10.4153/cjm-1982-095-9), *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*


### Multiplicative Large Sieve, Gauss-Sum Reduction, and Bilinear Dispersion

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.MultiplicativeLargeSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/MultiplicativeLargeSieve.lean) · 61 public theorems · 2 definitions · 1,321 lines

This module develops the single-modulus and multi-modulus multiplicative large sieve for Dirichlet character polynomials following H. Davenport, *Multiplicative Number Theory*, 3rd ed., Chapters 27 and 28, together with R. C. Vaughan's bilinear character-sum dispersion framework:

- **Dirichlet and additive character polynomials**: `charPoly` and `addCharPoly` on half-open natural-number intervals `(M₀, M₀ + N]`, their linearity, interval-splitting identities, trivial Cauchy–Schwarz benchmarks, and conductor reduction `charPoly_primitiveCharacter_of_coprime` for sequences supported coprimely to the modulus.
- **Single-modulus orthogonality, progression variance, and Bessel bound**: exact character Plancherel identity `single_modulus_orthogonality`, mean-subtracted progression variance identity `progression_variance_eq_sum_ne_one`, residue-fiber bound `card_Ioc_filter_zmod_eq_le`, and the single-modulus Bessel inequality `single_modulus_bessel_bound`.
- **Primitive Gauss-sum Fourier expansion and Davenport's local bound**: unit-group Gauss-sum representation `primitive_char_gaussSum_expansion` and exponential representation `primitive_char_exp_expansion` of primitive characters, polynomial norm identity `mul_norm_charPoly_sq_of_isPrimitive`, and Davenport's additive-to-multiplicative reduction `davenport_primitive_to_additive_bound` (with exact equality at `q = 1` and explicit prime-modulus deficit identity `davenport_prime_modulus_identity`).
- **Multi-modulus and decoupled rectangular bilinear multiplicative large sieve**: sharp `(N + Q^2)` bound `multiplicative_large_sieve_sharp`, Davenport `(N + π Q^2)` bound `multiplicative_large_sieve`, sub-range `(Q₀, Q]` and unweighted variants, and decoupled rectangular bilinear bounds `bilinear_multiplicative_large_sieve_of_one_le`, `bilinear_multiplicative_large_sieve_sharp`, `bilinear_multiplicative_large_sieve`, `bilinear_multiplicative_large_sieve_unweighted`, and `bilinear_double_sum_large_sieve`.
- **Small-parameter evaluations and sharpness counterexamples**: exact evaluations at `Q = 1, 2, 3`, prime-modulus primitive character count `card_primitive_of_prime` (`p - 2`), failure of Davenport's local bound without the primitive filter at `q = 2, N = 2` (`not_davenport_bound_without_primitive_filter`), and quadratic `Q^2`-growth witness at `N = 1` (`sum_prime_sub_two_le_single_term_lhs`, `exists_single_term_lhs_gt`).

**Main declarations**

- `charPoly`, `addCharPoly`, `charPoly_primitiveCharacter_of_coprime`
- `single_modulus_orthogonality`, `progression_variance_eq_sum_ne_one`, `single_modulus_bessel_bound`
- `norm_gaussSum_sq_of_isPrimitive`, `gaussSum_inv_stdAddChar_ne_zero`, `primitive_char_gaussSum_expansion`, `primitive_char_exp_expansion`, `davenport_primitive_to_additive_bound`
- `multiplicative_large_sieve_sharp`, `multiplicative_large_sieve`, `bilinear_multiplicative_large_sieve`, `bilinear_multiplicative_large_sieve_unweighted`
- `not_davenport_bound_without_primitive_filter`, `sum_prime_sub_two_le_single_term_lhs`, `exists_single_term_lhs_gt`

**Literature-linked results**

- *theorem, close match* — Establishes single-modulus and multi-modulus multiplicative large-sieve inequalities via Gauss-sum reduction and primitive character transfer. (61 declarations; Montgomery & Vaughan 2006; Fouvry & Iwaniec 1980)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Fouvry & Iwaniec 1980](https://doi.org/10.1112/s0025579300010032), *On a theorem of Bombieri–Vinogradov type*


### Arithmetic-Progression Hyperbola Method and Unconditional Type I Equidistribution

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.ProgressionHyperbola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/ProgressionHyperbola.lean) · 77 public theorems · 6 definitions · 1,316 lines

This module develops the elementary arithmetic-progression hyperbola method in `ZMod q` and proves unconditional residue-class equidistribution estimates (requiring zero Dirichlet $L$-function input) for both unweighted Type I bilinear sums and Vaughan's logarithmic Type I progression sums, following R. C. Vaughan (1977, *C. R. Acad. Sci. Paris* 285, A981–A983) and H. Davenport (2000, *Multiplicative Number Theory*, 3rd ed., GTM 74, Springer, Ch. 24 and Ch. 28):

1. **Progression sums, hyperbolic convolution unfolding, and coprime modular inversion**: `progressionSum`, `coprimeAvg`, residue-class partition over `ZMod q` and `(ZMod q)ˣ`, `progressionSum_mul_eq`, coprime modular reduction `mul_natCast_eq_iff_coprime_and_eq_inv_mul`, vanishing of non-coprime divisor fibers `filter_mul_eq_empty_of_not_coprime` and `sum_filter_mul_eq_zero_of_not_coprime`, and the reduced hyperbola formula `progressionSum_mul_eq_of_isUnit`.
2. **Exact congruence lattice counting and unweighted Type I equidistribution**: the closed-form interval congruence count `card_filter_Icc_zmod_eq`, the uniform $\le 1$ lattice-point discrepancy `abs_card_filter_Icc_zmod_sub_div_le`, `typeIUnweightedProg`, and unconditional Type I equidistribution against $(x / q) \sum_{(m, q) = 1} \alpha_m / m$, across residue classes, and against `coprimeAvg`.
3. **Logarithmic progression counting and Vaughan's logarithmic Type I sum**: `logProgressionSum`, consecutive-block telescoping comparison `abs_logProgressionSum_sub_le` and `abs_logProgressionSum_sub_avg_le`, `typeILogProg`, and unconditional equidistribution of `typeILogProg` and `progressionSum ⇑(f * ArithmeticFunction.log)`.
4. **Small-parameter evaluations, non-vacuity witnesses, and sharpness counterexamples**: exact evaluations on $\mu$ and $\Lambda$ at $(q = 3, N = 6)$ and $(q = 4, N = 8)$, failure of coprime modular inversion at non-unit residue class $a = 2 \pmod{4}$, and the cutoff barrier $M = \lfloor x \rfloor_+$ explaining why Type I cutoffs require $M = o(x / \varphi(q))$.

**Main declarations**

- `progressionSum`, `coprimeAvg`, `progressionSum_mul_eq`, `progressionSum_mul_eq_of_isUnit`
- `card_filter_Icc_zmod_eq`, `abs_card_filter_Icc_zmod_sub_div_le`
- `typeIUnweightedProg`, `abs_typeIUnweightedProg_sub_main_le`, `abs_typeIUnweightedProg_sub_coprimeAvg_le`
- `logProgressionSum`, `abs_logProgressionSum_sub_avg_le`
- `typeILogProg`, `abs_typeILogProg_sub_main_le`, `abs_typeILogProg_sub_le`
- `progressionSum_mul_ne_coprime_sum_mod_four`, `sum_Icc_abs_moebius_ge`

**Literature-linked results**

- *theorem, close match* — Proves unconditional Type I and logarithmic Type I residue-class equidistribution bounds via the progression hyperbola method. (77 declarations; Heath-Brown 1982; Fouvry 1984)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Greaves 2001](https://doi.org/10.1007/978-3-662-04658-6), *Sieves in Number Theory*; [Heath-Brown 1982](https://doi.org/10.4153/cjm-1982-095-9), *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*; [Fouvry 1984](https://doi.org/10.1007/bf02392198), *Autour du théorème de Bombieri-Vinogradov*


### Siegel–Walfisz Character-Sum Input, Small-Conductor Transfer, and Progression Reductions

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.SiegelWalfiszInput` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/SiegelWalfiszInput.lean) · 76 public theorems · 13 definitions · 1,490 lines

Small-conductor Siegel–Walfisz input and progression main-term reductions for the Vaughan-identity proof of the Bombieri–Vinogradov theorem (R. C. Vaughan, *C. R. Acad. Sci. Paris Sér. A* **285** (1977), A981–A983; H. Davenport, *Multiplicative Number Theory*, 3rd ed., GTM **74**, Springer, 2000, Chapters 22, 24, and 28).

**Main results**

- **Siegel–Walfisz character-sum bounds and primitive transfer**: `SiegelWalfiszBound`, `nonempty_siegelWalfiszBound`, `classicalSiegelWalfiszBound`, `norm_sum_vonMangoldt_le_primitiveCharacter_add`, `exists_norm_sum_vonMangoldt_small_conductor_le`.
- **Small-conductor average Bombieri–Vinogradov contribution**: `smallConductorErrorSum`, `smallConductorErrorSum_le_sum_primitive`, `exists_smallConductorErrorSum_le_of_bound`, `exists_smallConductorErrorSum_rpow_le`, `exists_smallConductorErrorSum_cutoff_le`.
- **Progression main-term equivalence and prime-power stripping**: `psiProg`, `thetaProg`, `piProg`, `exists_abs_sum_maxPsiLinearError_sub_le`, `psiProg_sub_thetaProg_bounds`, `sum_maxThetaModError_le_of_sum_maxPsiModError_le`, `piProg_natCast_eq_thetaProg_div_log_add_sum`.
- **Concrete evaluations and principal-character sharpness**: `psiProg_six_six_five`, `psiProg_nine_four_one_sub_thetaProg`, `imprimitive_discrepancy_mod_six_two_four_eight`, `smallConductorErrorSum_two_three_six_pos`, `not_exists_principal_poly_decay`, `not_exists_principal_mod_three_siegelWalfisz`.

**Literature-linked results**

- *theorem, close match* — Establishes primitive-to-imprimitive Siegel-Walfisz character-sum transfer and small-conductor Bombieri-Vinogradov progression reductions. (76 declarations; Montgomery & Vaughan 2006; Fouvry & Iwaniec 1980)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Fouvry & Iwaniec 1980](https://doi.org/10.1112/s0025579300010032), *On a theorem of Bombieri–Vinogradov type*


### Truncated Dirichlet Convolution Ring and Vaughan–Heath-Brown Identities

`PaperLib.NumberTheory.SieveMethods.VaughanDispersion.TruncatedDirichletRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanDispersion/TruncatedDirichletRing.lean) · 99 public theorems · 15 definitions · 1,295 lines

This module develops the algebraic and combinatorial theory of cutoff and tail projections on the Dirichlet convolution ring `ArithmeticFunction R`, Vaughan's four-part partition of the von Mangoldt function `ArithmeticFunction.vonMangoldt`, Heath-Brown's $k$-fold resolvent identity, bilinear summatory decompositions over arbitrary real modules and over `ℂ`, and sharp support boundary witnesses (following R. C. Vaughan 1977, *C. R. Acad. Sci. Paris* 285, A981–A983, and H. Davenport 2000, *Multiplicative Number Theory*, 3rd ed., GTM 74, Springer, Ch. 24 and Ch. 28).

**Main declarations**

- **Cutoff and tail operators**: `truncLe`, `truncGt`, `truncLeLinearMap`, `truncGtLinearMap`, `truncLe_truncLe`, `truncLe_add_truncGt`, `truncLe_eq_zero_of_lt_one`, `truncGt_truncGt`, `truncLe_mul_truncLe_apply_eq_zero_of_gt`, `truncGt_mul_truncGt_apply_eq_zero_of_le`.
- **Vaughan's truncated kernels and four-part ring identity**: `mangoldtLow`, `mangoldtHigh`, `moebiusLow`, `moebiusHigh`, `typeIKernel`, `typeIIKernel`, `typeIIKernel_eq_one_sub`, `vonMangoldt_eq_four_part`, `vonMangoldt_eq_davenport_four_part`, `vonMangoldt_apply_of_gt`.
- **Support, low-range cancellation, and magnitude bounds**: `typeIKernel_eq_zero_of_gt`, `abs_typeIKernel_le_log`, `typeIKernel_mul_zeta_apply_of_le`, `typeIIKernel_eq_zero_of_le`, `abs_typeIIKernel_le_divisors_card`, `abs_typeIIKernel_le_divisors_card_sub_one`.
- **Heath-Brown's $k$-fold resolvent identity**: `resolventDefect`, `one_sub_resolventDefect_pow`, `vonMangoldt_eq_heathBrown`, `vonMangoldt_eq_heathBrown_one`, `vonMangoldt_eq_heathBrown_two`, `exists_fin_prod_gt_of_resolventDefect_pow_ne_zero`, `resolventDefect_pow_eq_zero_of_le`.
- **Summatory four-part and three-part decompositions**: `sumTypeZero`, `sumTypeILog`, `sumTypeIConv`, `sumTypeII`, `sum_Icc_vonMangoldt_smul_eq_four_part`, `sum_Ioc_vonMangoldt_smul_eq_three_part`, `sum_Icc_vonMangoldt_mul_complex_eq_four_part`, `sum_Ioc_vonMangoldt_mul_complex_eq_three_part`.
- **Small-parameter evaluations and sharpness counterexamples**: concrete values of `typeIKernel` and `typeIIKernel` at $(U, V) = (2, 2)$ and $(3, 3)$ on $1 \le n \le 6$, failure of the three-term formula at $(n, U, V) = (2, 3, 3)$ (`vonMangoldt_two_ne_three_part_at_three_three`), prime boundary sharpness (`typeIIKernel_prime_of_gt`), and quadratic resolvent boundary sharpness (`resolventDefect_two_sq_eq_zero_of_lt_nine`, `resolventDefect_two_sq_nine`).

**Literature-linked results**

- *theorem, exact match* — Proves Vaughan's four-part von Mangoldt decomposition, Heath-Brown's k-fold resolvent identity, and bilinear summatory decompositions. (99 declarations; Heath-Brown 1982; Montgomery & Vaughan 2006)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Greaves 2001](https://doi.org/10.1007/978-3-662-04658-6), *Sieves in Number Theory*; [Heath-Brown 1982](https://doi.org/10.4153/cjm-1982-095-9), *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Vaughan's Identity, Unconditional Type I Equidistribution, and Minor-Arc Sums

`PaperLib.NumberTheory.SieveMethods.VaughanMangoldtSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SieveMethods/VaughanMangoldtSplit.lean) · 87 public theorems · 23 definitions · 1,494 lines

Synthesis of R. C. Vaughan's bilinear partition of `ArithmeticFunction.vonMangoldt` (R. C. Vaughan, *C. R. Acad. Sci. Paris Sér. A* **285** (1977), A981–A983; H. Davenport, *Multiplicative Number Theory*, 3rd ed., GTM 74, Springer, 2000, Ch. 24 and Ch. 28), bridging `VaughanIdentity` (`ArithmeticFunction.vonMangoldt_eq_vaughan_decomp`, `ArithmeticFunction.moebiusTrunc`, `ArithmeticFunction.vonMangoldtTrunc`, `ArithmeticFunction.vaughanWeightA`, `ArithmeticFunction.vaughanWeightB`, `ArithmeticFunction.vonMangoldtRem`) with `TruncatedDirichletRing` (`vonMangoldt_eq_four_part`, `vonMangoldt_eq_heathBrown`, `sumTypeZero`, `sumTypeIConv`, `sumTypeILog`, `sumTypeII`), `ProgressionHyperbola` (`progressionSum`, `coprimeAvg`, `typeIUnweightedProg`, `typeILogProg`), `AdditiveMinorArcs` (`addPhase`, `minorArcCap`, `linearPhaseSum`, `logPhaseSum`), `DivisorMomentBounds` (`divisorCount`, `mangoldtEnergyL1`, `mangoldtEnergyL2`, `dyadicScale`), and `CoprimeTotientSums` (`coprimeMangoldtDefect`, `norm_sum_vonMangoldt_changeLevel_sub_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`truncMoebius`, `truncMoebius_def`, `truncMoebius_zero`, `truncMoebius_apply`, `truncVonMangoldt`, `truncVonMangoldt_def`, `truncVonMangoldt_zero`, `truncVonMangoldt_apply`, `truncMulLog`, `truncMulLog_def`, `truncMulLog_zero_left`, `vaughanTypeIRight`, `vaughanTypeIRight_def`, `vaughanTypeIRight_zero_left`, `vaughanTypeILog`, `vaughanTypeILog_def`, `vaughanTypeILog_zero`, `moebiusTailConv`, `moebiusTailConv_def`, `vonMangoldtTail`, `vonMangoldtTail_def`, `vonMangoldtTail_apply`, `vaughanTypeII`, `vaughanTypeII_def`, `truncMoebius_eq_moebiusTrunc`, `truncVonMangoldt_eq_vonMangoldtTrunc`, `truncMulLog_eq_vaughanWeightA`, `truncMulLog_eq_typeIKernel`, `moebiusTailConv_eq_vaughanWeightB`, `vonMangoldtTail_eq_vonMangoldtRem`, `vonMangoldt_eq_nat_four_part`, `vonMangoldt_apply_three_part_of_gt`, `vonMangoldt_apply_three_part_diag_of_gt`, `abs_truncMulLog_le_divisorCount_mul_log`, `vaughan_kernels_support_and_bounds`, `progFourPartZero`, `progFourPartZero_def`, `progFourPartZero_zero_cutoff`, `progFourPartTypeIUnweighted`, `progFourPartTypeIUnweighted_def` …

**Literature-linked results**

- *theorem, close match* — Establishes Vaughan's von Mangoldt decomposition, unconditional Type I equidistribution, and minor-arc exponential-sum bounds. (87 declarations; Heath-Brown 1982; Montgomery & Vaughan 2006; Fouvry 1984)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Heath-Brown 1982](https://doi.org/10.4153/cjm-1982-095-9), *Prime Numbers in Short Intervals and a Generalized Vaughan Identity*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Fouvry 1984](https://doi.org/10.1007/bf02392198), *Autour du théorème de Bombieri-Vinogradov*


