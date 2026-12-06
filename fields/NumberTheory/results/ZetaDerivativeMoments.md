# Zeta Derivative Moments

Area `PaperLib.NumberTheory.ZetaDerivativeMoments` of DeepMind's PaperLib: 6 modules, 102 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticBounds` | 5 | Quantitative Prime-Factor, Logarithmic Dirichlet Series, and Weighted Mean-Value Bounds |
| `Defs` | 62 | Discrete Zeta Derivative Moments and Kirila Dirichlet Polynomial Definitions |
| `GonekLandauPillar` | 7 | Gonek–Landau Uniform Explicit Formula and Rational Zero Exponential Sums |
| `KirilaBlocks` | 16 | Mertens Prime Reciprocal Estimates, Truncated Exponentials, and Kirila Block Bounds |
| `KirilaPillar` | 7 | Kirila's Sharp Upper Bound for Discrete Zeta Derivative Moments |
| `ZeroMeanValue` | 5 | Conditional Discrete Dirichlet Polynomial Mean-Value Inequalities over Zeta Zeros |

### Quantitative Prime-Factor, Logarithmic Dirichlet Series, and Weighted Mean-Value Bounds

`PaperLib.NumberTheory.ZetaDerivativeMoments.AnalyticBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaDerivativeMoments/AnalyticBounds.lean) · 5 public theorems · 0 definitions · 899 lines

This module establishes analytic upper bounds for distinct prime factor counts, logarithmic Dirichlet series, and weighted bilinear Dirichlet polynomial mean values on intervals $[T_1, T_2]$, under standard Lean axioms.

**Main declarations**

- `RiemannZeta.DerivativeMoments.exists_card_primeFactors_le_div_log_log`: quantitative prime-factor bound $\omega(n) \le (\log n / \log \log n)(1 + C / \log \log n)$ for $n \ge 3$.
- `RiemannZeta.DerivativeMoments.exists_tsum_log_pow_div_rpow_le`: logarithmic Dirichlet series bound $\sum_{n \ge 1} (\log n)^i / n^\sigma \le C / (\sigma - 1)^{i + 1}$ for $1 < \sigma \le 2$.
- `RiemannZeta.DerivativeMoments.exists_dirichlet_poly_bilinear_mean_value_sub_le`: bilinear mean-value theorem for Dirichlet polynomials on $[0, T]$.
- `RiemannZeta.DerivativeMoments.exists_weighted_dirichlet_poly_mean_value_sub_le`, `RiemannZeta.DerivativeMoments.exists_real_weighted_dirichlet_poly_mean_value_sub_le`: weighted bilinear mean-value theorem for Dirichlet polynomials on $[T_1, T_2]$ ($0 < T_1 \le T_2$).

**Literature-linked results**

- *theorem, exact match* — Mean-value bounds for Dirichlet polynomials and prime-factor divisor sums (5 declarations; Kirila 2020; Soundararajan 2009; Montgomery & Vaughan 1974)

**Sources**: [Kirila 2020](https://doi.org/10.1112/mtk.12008), *An Upper Bound for Discrete Moments of the Derivative of the Riemann Zeta-Function*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Discrete Zeta Derivative Moments and Kirila Dirichlet Polynomial Definitions

`PaperLib.NumberTheory.ZetaDerivativeMoments.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaDerivativeMoments/Defs.lean) · 62 public theorems · 13 definitions · 844 lines

Flags: 6 formalization caveats

This module defines the discrete moments of the derivative of the Riemann zeta function at nontrivial zeros, the asymmetric functional equation factor $\chi(s)$, the second von Mangoldt function $\Lambda_2(n)$, real truncated exponential polynomials, and the dyadic block parameters, weights, and Dirichlet polynomials used in Kirila's upper bounds for discrete moments of $\zeta'(\rho)$, under standard Lean axioms.

**Main declarations**

- `RiemannZeta.DerivativeMoments.zetaDerivMomentSum`, `RiemannZeta.DerivativeMoments.zetaDerivMoment`: multiplicity-weighted $2k$-th moment sum and normalized moment of $\zeta'(\rho)$ over zeros `0 < Im ρ ≤ T`.
- `RiemannZeta.DerivativeMoments.zetaChi`: asymmetric functional equation factor $\chi(s) = 2^s \pi^{s-1} \Gamma(1 - s) \sin(\pi s / 2)$ with reflection and functional equation identities.
- `RiemannZeta.DerivativeMoments.vonMangoldtTwo`, `RiemannZeta.DerivativeMoments.vonMangoldtReal`: second von Mangoldt function $\Lambda_2(n) = \sum_{d \mid n} \mu(d) (\log(n / d))^2$ and real-argument extension of $\Lambda$, with convolution identity, prime-power evaluations, and global upper bounds.
- `RiemannZeta.DerivativeMoments.truncExpReal`: real truncated exponential polynomials $E_r(x) = \sum_{k=0}^r x^k / k!$.
- `RiemannZeta.DerivativeMoments.kirilaAlpha`, `RiemannZeta.DerivativeMoments.kirilaJ`, `RiemannZeta.DerivativeMoments.kirilaLambda`, `RiemannZeta.DerivativeMoments.kirilaWeight`, `RiemannZeta.DerivativeMoments.kirilaDirichletSum`: dyadic block scales, cutoff index, prime/prime-square weights, and real Dirichlet polynomials with cosine and prime-power pair decompositions.

**Literature-linked results**

- *theorem, exact match* — Discrete moments of zeta'(rho) and asymmetric functional equation factor chi(s) (17 declarations; Gonek 1984; Gonek 1993)
- *theorem, exact match* — Second von Mangoldt function Lambda_2 and real-argument extension Lambda(x) (18 declarations; Gonek 1993; Rosser & Schoenfeld 1962)
- *theorem, related* — Truncated exponentials and dyadic smoothed Dirichlet-polynomial weights for upper-bound moment estimates (27 declarations; Soundararajan 2009; Gonek 1993)

**Sources**: [Gonek 1984](https://doi.org/10.1007/bf01403094), *Mean values of the Riemann zeta-function and its derivatives*; [Gonek 1993](https://doi.org/10.1090/conm/143/1210528), *An explicit formula of Landau and its applications to the theory of the zeta-function*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Gonek–Landau Uniform Explicit Formula and Rational Zero Exponential Sums

`PaperLib.NumberTheory.ZetaDerivativeMoments.GonekLandauPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaDerivativeMoments/GonekLandauPillar.lean) · 7 public theorems · 2 definitions · 634 lines

This module defines `nearestPrimePowerDist x`, the distance from `x : ℝ` to the nearest prime power `p ^ r ≠ x`, proves strict positivity, rational separation `1 / b ≤ ⟨a / b⟩`, diagonal evaluations, and `Ω(T log T)` growth sharpness in Lean with standard Lean axioms, proves the Gonek–Landau uniform explicit formula unconditionally under standard Lean axioms, and deduces under `RiemannHypothesis` the dyadic rational zero exponential sum estimate over `T < γ ≤ 2T`.

**Main declarations**

- `RiemannZeta.DerivativeMoments.nearestPrimePowerDist`, `RiemannZeta.DerivativeMoments.nearestPrimePowerDist_def`, `RiemannZeta.DerivativeMoments.nearestPrimePowerDist_pos`, `RiemannZeta.DerivativeMoments.inv_natCast_le_nearestPrimePowerDist_div`: distance to the nearest distinct prime power, strict positivity, and rational separation `1 / b ≤ ⟨a / b⟩`.
- `RiemannZeta.DerivativeMoments.gonek_kirila_landau_zero_exp_sum_diag`, `RiemannZeta.DerivativeMoments.not_gonek_landau_diag_isBigO_T`: exact diagonal evaluation `a = b` and unconditional failure of an `O(T)` bound at `a = b = 1`.
- `RiemannZeta.DerivativeMoments.gonek_landau_explicit_formula`: unconditional proof of the Gonek–Landau uniform explicit formula for `∑_{0 < γ ≤ T} x ^ ρ`.
- `RiemannZeta.DerivativeMoments.gonek_kirila_landau_zero_exp_sum`: conditional dyadic rational zero exponential sum bound under `RiemannHypothesis`.

**Literature-linked results**

- *theorem, exact match* — Gonek-Landau uniform explicit formula for sums of x^rho over critical-strip zeta zeros up to height T (1 declaration; Gonek 1993; Landau 1912; Kirila 2020)
- *theorem, exact match* — Distance to nearest prime power and uniform Gonek-Landau explicit formula estimates (6 declarations; Gonek 1993; Landau 1912; Kirila 2020)

**Sources**: [Gonek 1993](https://doi.org/10.1090/conm/143/1210528), *An explicit formula of Landau and its applications to the theory of the zeta-function*; [Landau 1912](https://doi.org/10.1007/bf01456808), *Über die Nullstellen der Zetafunktion*; [Kirila 2020](https://doi.org/10.1112/mtk.12008), *An Upper Bound for Discrete Moments of the Derivative of the Riemann Zeta-Function*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Mertens Prime Reciprocal Estimates, Truncated Exponentials, and Kirila Block Bounds

`PaperLib.NumberTheory.ZetaDerivativeMoments.KirilaBlocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaDerivativeMoments/KirilaBlocks.lean) · 16 public theorems · 1 definitions · 658 lines

This module proves interval prime reciprocal bounds, quadratic comparison inequalities for real truncated exponential polynomials `truncExpReal`, and dyadic block-length and weight upper bounds for Kirila's Dirichlet polynomial decomposition, under standard Lean axioms.

**Main declarations**

- `RiemannZeta.DerivativeMoments.abs_sum_Ioc_prime_one_div_sub_log_div_le`, `RiemannZeta.DerivativeMoments.sum_Ioc_prime_one_div_le_ten`, `RiemannZeta.DerivativeMoments.sum_Ioc_prime_one_div_le_ten_of_le_pow`: Mertens–Rosser–Schoenfeld prime reciprocal estimates over intervals $(y, z]$.
- `RiemannZeta.DerivativeMoments.one_sub_exp_neg_half_mul_exp_two_mul_le_truncExpReal_sq`, `RiemannZeta.DerivativeMoments.exp_two_mul_le_truncExpReal_sq`, `RiemannZeta.DerivativeMoments.exp_two_mul_le_two_mul_truncExpReal_sq`, `RiemannZeta.DerivativeMoments.not_exp_two_mul_le_truncExpReal_sq_without_factor`: quadratic exponential comparison bounds and sharpness witness for `truncExpReal`.
- `RiemannZeta.DerivativeMoments.two_le_kirilaJ`, `RiemannZeta.DerivativeMoments.kirilaAlpha_le`, `RiemannZeta.DerivativeMoments.lt_kirilaAlpha_kirilaJ`, `RiemannZeta.DerivativeMoments.kirilaAlpha_le_twenty_mul`, `RiemannZeta.DerivativeMoments.sum_kirilaAlpha_mul_ceil_le`, `RiemannZeta.DerivativeMoments.sum_kirilaAlpha_mul_ceil_le_half`, `RiemannZeta.DerivativeMoments.kirilaWeight_prime_le_one`, `RiemannZeta.DerivativeMoments.kirilaWeight_prime_sq_le_half`, `RiemannZeta.DerivativeMoments.kirilaWeight_le_one`: dyadic block-length and smoothing-weight bounds for Kirila's method.

**Literature-linked results**

- *theorem, exact match* — Mertens prime-reciprocal bounds, truncated exponential inequalities, and dyadic smoothing block estimates (16 declarations; Kirila 2020; Soundararajan 2009; Rosser & Schoenfeld 1962)

**Sources**: [Kirila 2020](https://doi.org/10.1112/mtk.12008), *An Upper Bound for Discrete Moments of the Derivative of the Riemann Zeta-Function*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Rosser & Schoenfeld 1962](https://doi.org/10.1215/ijm/1255631807), *Approximate formulas for some functions of prime numbers*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Kirila's Sharp Upper Bound for Discrete Zeta Derivative Moments

`PaperLib.NumberTheory.ZetaDerivativeMoments.KirilaPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaDerivativeMoments/KirilaPillar.lean) · 7 public theorems · 0 definitions · 1,418 lines

This module proves Kirila's conditional upper bound for the $2k$-th discrete moments of $\zeta'(\rho)$ over nontrivial zeros of the Riemann zeta function under standard Lean axioms (via the unconditionally proved Gonek–Landau explicit formula) and proves Kirila's pointwise smoothed Dirichlet-polynomial upper bound on $\lvert \zeta'(\rho) \rvert^2$ under standard Lean axioms, derives the unnormalized eighth-moment bound, prime-square cutoff shift, and initial-block large-values exceptional zero-count bound, and establishes the unconditional $k = 0$ base case and vertical-line $\mathrm{Re}(s) = 2$ sharpness under standard Lean axioms.

**Main declarations**

- `RiemannZeta.DerivativeMoments.kirila_zetaDerivMoment_upper_bound`: proving Kirila's sharp conditional upper bound $J_k(T) \ll_k (\log T)^{k(k+2)}$ for all $k > 0$ via `DiscreteMomentBound.kirila_zetaDerivMoment_upper_bound_proof`.
- `RiemannZeta.DerivativeMoments.kirila_deriv_riemannZeta_upper_bound`: Kirila's pointwise upper bound on $\lvert \zeta'(\rho) \rvert^2$ via smoothed dyadic Dirichlet polynomials, proved under standard Lean axioms via `PrimeSquareCutoff.kirila_pointwise_deriv_bound`.
- `RiemannZeta.DerivativeMoments.kirila_zetaDerivMomentSum_eighth_le`: deducing the unnormalized eighth-moment bound $S_4(T) \ll T (\log T)^{25}$ from the $k = 4$ normalized moment bound and the Riemann–von Mangoldt zero-counting remainder bound.
- `RiemannZeta.DerivativeMoments.kirila_deriv_riemannZeta_upper_bound_sub_log_two_pi`: transferring the prime-square cutoff in the pointwise derivative bound from $\log T$ to $\log(T / (2\pi))$ using Mertens interval prime reciprocal bounds (standard Lean axioms).
- `RiemannZeta.DerivativeMoments.kirila_large_values_zero_count_bound`: proving Kirila's initial-block large-values zero-count estimate from the Gonek–Landau rational zero exponential sum bound and Mertens prime reciprocal bounds.
- `RiemannZeta.DerivativeMoments.zetaDerivMoment_zero_upper_bound`: unconditional $k = 0$ upper bound $J_0(T) \le C (\log T)^0$ proved under standard Lean axioms.
- `RiemannZeta.DerivativeMoments.not_vertical_line_two_moment_super_poly`: sharpness theorem on the vertical line $\mathrm{Re}(s) = 2$ showing that discrete averages of $\lvert \zeta'(2 + in) \rvert^{2k}$ remain $O_k(1)$ and never grow as $(\log T)^{k(k+2)}$, proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Kirila's conditional sharp upper bound O((log T)^{k(k+2)}) for discrete 2k-th moments of zeta'(rho) assuming RH (1 declaration; Kirila 2020)
- *theorem, exact match* — Kirila's conditional pointwise Dirichlet-polynomial upper bound for |zeta'(rho)|^2 at critical-strip zeros assuming RH (1 declaration; Kirila 2020)
- *theorem, exact match* — Auxiliary large-values zero-count and discrete derivative moment upper bounds assuming RH (5 declarations; Kirila 2020; Soundararajan 2009)

**Sources**: [Kirila 2020](https://doi.org/10.1112/mtk.12008), *An Upper Bound for Discrete Moments of the Derivative of the Riemann Zeta-Function*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*


### Conditional Discrete Dirichlet Polynomial Mean-Value Inequalities over Zeta Zeros

`PaperLib.NumberTheory.ZetaDerivativeMoments.ZeroMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaDerivativeMoments/ZeroMeanValue.lean) · 5 public theorems · 0 definitions · 1,012 lines

This module establishes the Steinhaus polytorus Parseval identity for bivariate and univariate Dirichlet polynomials, proves divisor-weighted von Mangoldt reciprocal bounds in Lean with standard Lean axioms, and deduces from `gonek_kirila_landau_zero_exp_sum` the conditional bivariate and univariate discrete mean-value inequalities over nontrivial zeros `T < γ ≤ 2T` under `RiemannHypothesis`.

**Main declarations**

- `RiemannZeta.DerivativeMoments.sum_divisors_mul_Icc_vonMangoldt_div_le`: divisor-weighted von Mangoldt reciprocal bound `∑_{d₁ ∣ n} ∑_{1 ≤ d₂ ≤ M} Λ(d₁ d₂) / d₂ ≪ log(n M + 2)`, proved with standard Lean axioms.
- `RiemannZeta.DerivativeMoments.steinhaus_bivariate_integral_eq`: exact Parseval identity on the Steinhaus polytorus `ℕ → Circle` reducing the `L^2` norm of a bivariate Steinhaus polynomial to the sum of squared norms over reduced coprime pairs, proved with standard Lean axioms.
- `RiemannZeta.DerivativeMoments.steinhaus_univariate_integral_eq`: exact Parseval identity on `ℕ → Circle` for univariate Steinhaus Dirichlet polynomials, proved with standard Lean axioms.
- `RiemannZeta.DerivativeMoments.sum_Ioc_norm_bivariateDirichletPoly_sq_le`: conditional bivariate discrete Dirichlet polynomial mean-value inequality over `T < γ ≤ 2T` under `RiemannHypothesis`.
- `RiemannZeta.DerivativeMoments.sum_Ioc_norm_dirichletPoly_sq_le`: conditional univariate discrete Dirichlet polynomial mean-value inequality over `T < γ ≤ 2T` under `RiemannHypothesis`.

**Literature-linked results**

- *theorem, exact match* — Steinhaus-type bivariate Dirichlet polynomial mean-value inequalities and divisor sums (5 declarations; Montgomery & Vaughan 1974; Milinovich & Ng 2014)

**Sources**: [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Milinovich & Ng 2014](https://doi.org/10.1093/imrn/rnt028), *Lower Bounds for Moments of ζ′(ρ)*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*


