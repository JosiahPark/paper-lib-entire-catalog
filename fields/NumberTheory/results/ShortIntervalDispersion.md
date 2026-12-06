# Short Interval Dispersion

Area `PaperLib.NumberTheory.ShortIntervalDispersion` of DeepMind's PaperLib: 7 modules, 66 public theorems, 21 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BilinearBound` | 2 | Type I Bilinear Short-Interval Dispersion Bounds |
| `Defs` | 40 | Short-Interval Exponential Sums and Dyadic Dispersion Integrals |
| `DivisorPowerMoments` | 7 | Divisor-Power Moments, Mean-Value Inequalities, and Dyadic Interval Decompositions |
| `DyadicRationalShell` | 4 | Dyadic Rational-Shell Weighted Kernel Sums |
| `MikawaBounds` | 8 | Mikawa's Bilinear and Log-Weighted Short-Interval Dispersion Bounds |
| `RationalFrequencyMV` | 1 | Rational-Frequency Mean-Value Bounds Across Disjoint Dyadic Blocks |
| `ShortIntervalFourier` | 4 | Periodic Fourier Truncation of Dilated Short-Interval Exponential Sums |

### Type I Bilinear Short-Interval Dispersion Bounds

`PaperLib.NumberTheory.ShortIntervalDispersion.BilinearBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShortIntervalDispersion/BilinearBound.lean) · 2 public theorems · 6 definitions · 1,466 lines

Establishes Mikawa's unconditional Type I bilinear short-interval dispersion estimate across both dyadic regimes $0 < U \le \Delta$ and $\Delta < U$:

- **Sub-window regime ($0 < U \le \Delta$, `CircleMethod.dyadicBilinearExpSumMeanSquare_le_of_le`)**: reindexes the bilinear sum over $1 \le n \le \lfloor 2N + \Delta \rfloor_+ / \lceil U \rceil_+$, applies Cauchy–Schwarz in $n$, bounds $\sum d_5(n)^2$ by `sum_Icc_zeta_pow_sq_le`, and bounds the inner exponential sum in $L^\infty \cap L^1([N, 2N])$ via `norm_sum_Ioc_stdExp_le_expSumCap` and the rational-approximation reciprocal sums `sum_Icc_expSumCap_div_le` and `sum_Icc_expSumCap_const_le`.
- **Super-window regime ($\Delta < U$, `CircleMethod.exists_dyadicBilinearExpSumMeanSquare_le_of_lt`)**: removes the pairwise-disjoint endpoint transition strips $[M_1 n - \Delta, M_1 n)$ and $[(M_2 + 1) n - \Delta, (M_2 + 1) n)$, decouples the $t$-dependent $n$-interval on each dyadic shell $[V, 2V)$ via `exists_dyadic_Ico_decomp`, expands the unclipped short-interval sum via `integral_norm_sum_Ioc_div_sub_fourier_sq_le`, groups rational frequencies in $\mathbb{Q}$ by dyadic denominator shells $v \in [W, 2W)$, and applies `integral_norm_sum_stdExp_sq_le` together with the dual individual/mean-square divisor bounds.

**Main declarations**

- `CircleMethod.dyadicBilinearExpSumMeanSquare_le_of_le`: explicit Type I bound for $0 < U \le \Delta$.
- `CircleMethod.exists_dyadicBilinearExpSumMeanSquare_le_of_lt`: Type I bound for $\Delta < U$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Mikawa 1991](https://doi.org/10.21099/tkbjm/1496161564), *On prime twins*; [Deshouillers & Iwaniec 1982](https://doi.org/10.1007/bf01390728), *Kloosterman sums and Fourier coefficients of cusp forms*


### Short-Interval Exponential Sums and Dyadic Dispersion Integrals

`PaperLib.NumberTheory.ShortIntervalDispersion.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShortIntervalDispersion/Defs.lean) · 40 public theorems · 8 definitions · 463 lines

Layer (under standard Lean axioms) 3 definitions, algebraic identities, growth predicates, and elementary mean-square bounds for short-interval trigonometric sums $$S(c; \alpha, t, \Delta) := \sum_{t &lt; n \le t + \Delta} c(n)\,e(\alpha n)$$ and their dyadic bilinear, trilinear, and log-weighted bilinear mean-square integrals $J_1, J_2, J_3$ over $[N, 2N]$.

**Main declarations**

- **Short-interval exponential sums (`CircleMethod`)**: `CircleMethod.shortIntervalExpSum`, `CircleMethod.shortIntervalExpSum_eq_zero_of_add_lt_one`, `CircleMethod.shortIntervalExpSumMeanSquare`, linearity and finite-sum commutation lemmas, measurability and `IntervalIntegrable` instances, Cauchy–Schwarz finite-sum inequality `CircleMethod.shortIntervalExpSumMeanSquare_sum_le`, and elementary $L^1$ mean-square bound `CircleMethod.shortIntervalExpSumMeanSquare_le_mul_sum_sq`.
- **Dyadic dispersion integrals (`CircleMethod`)**: `CircleMethod.dyadicBilinearExpSumMeanSquare`, `CircleMethod.dyadicTrilinearExpSumMeanSquare`, `CircleMethod.dyadicWeightedBilinearExpSumMeanSquare`, and vanishing criteria for sub-unit dyadic scales (`CircleMethod.dyadicBilinearExpSumMeanSquare_eq_zero_of_lt_half`, `CircleMethod.dyadicWeightedBilinearExpSumMeanSquare_eq_zero_of_lt_one`).
- **Arithmetic sequence growth predicates (`CircleMethod`)**: `CircleMethod.IsLogBounded`, `CircleMethod.logTwoIndicator`, `CircleMethod.isLogBounded_logTwoIndicator`, `CircleMethod.not_isLogBounded_const_one`, `CircleMethod.dyadicWeightedBilinearExpSumMeanSquare_const_one_eq_logTwoIndicator`, `CircleMethod.IsDivisorPowerBounded`, and monotonicity/base witnesses.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Mikawa 1991](https://doi.org/10.21099/tkbjm/1496161564), *On prime twins*; [Deshouillers & Iwaniec 1982](https://doi.org/10.1007/bf01390728), *Kloosterman sums and Fourier coefficients of cusp forms*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Divisor-Power Moments, Mean-Value Inequalities, and Dyadic Interval Decompositions

`PaperLib.NumberTheory.ShortIntervalDispersion.DivisorPowerMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShortIntervalDispersion/DivisorPowerMoments.lean) · 7 public theorems · 0 definitions · 920 lines

Establishes foundational analytic and combinatorial bounds for Type I short-interval dispersion:

- Submultiplicativity $d_k(a b) \le d_k(a)\,d_k(b)$ (`CircleMethod.zeta_pow_mul_le`), harmonic first and second moments (`CircleMethod.sum_Icc_zeta_pow_div_le`, `CircleMethod.sum_Icc_zeta_pow_sq_div_le`), the Mardzhanishvili-type unweighted second moment (`CircleMethod.sum_Icc_zeta_pow_sq_le`), and the individual power majorant $d_5(n) \le C\,n^{1/4}$ (`CircleMethod.exists_zeta_pow_five_le_mul_rpow_quarter`).
- The continuous Montgomery–Vaughan exponential-polynomial mean-value inequality `CircleMethod.integral_norm_sum_stdExp_sq_le` deduced from the generalized Hilbert inequality.
- Binary-tree decomposition of integer intervals `Finset.Ico a b` into pairwise disjoint dyadic blocks with at most two blocks per scale (`CircleMethod.exists_dyadic_Ico_decomp`).

**Main declarations**

- `CircleMethod.zeta_pow_mul_le`, `CircleMethod.sum_Icc_zeta_pow_div_le`, `CircleMethod.sum_Icc_zeta_pow_sq_div_le`, `CircleMethod.sum_Icc_zeta_pow_sq_le`, `CircleMethod.exists_zeta_pow_five_le_mul_rpow_quarter`
- `CircleMethod.integral_norm_sum_stdExp_sq_le`
- `CircleMethod.exists_dyadic_Ico_decomp`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Mikawa 1991](https://doi.org/10.21099/tkbjm/1496161564), *On prime twins*


### Dyadic Rational-Shell Weighted Kernel Sums

`PaperLib.NumberTheory.ShortIntervalDispersion.DyadicRationalShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShortIntervalDispersion/DyadicRationalShell.lean) · 4 public theorems · 1 definitions · 1,165 lines

Establishes the arithmetic-progression divisor moments and the dyadic denominator-shell oscillatory kernel sum inequality underlying the super-window Type I dispersion bound:

- `CircleMethod.sum_Icc_dvd_norm_div_sq_le`: harmonic square bound $\left(\sum_{n \le M,\, v \mid n} \|g(n)\| / n\right)^2 \le C_5^2 v^{-3/2} (1 + \log M)^{10}$ for $d_5$-bounded $g$.
- `CircleMethod.sum_Ico_dvd_zeta_pow_sq_le`: dyadic progression moment $\sum_{v \in [W, 2W)} \sum_{n \in [V, 2V),\, v \mid n} d_5(n)^2 \le 4 V (1 + \log(4V))^{50}$.
- `CircleMethod.inv_mul_le_abs_rat_sub_div`: cross-multiplication rational separation $|(\xi : \mathbb{R}) - u / v| \ge (\xi.\mathrm{den} \cdot v)^{-1}$ for $\xi \neq u / v$.
- `CircleMethod.dyadic_rat_shell_weighted_sum_le`: bounds $(N + 4 W^2) \sum_{\xi \in S} \|\mathcal{K}(\xi)\|^2 \mu(\xi.\mathrm{den})$ across any finite set $S \subseteq \mathbb{Q} \setminus \{a / q\}$ with denominators in $[W, 2W)$ by combining off-nearest harmonic summation and injective floor-bucket nearest-numerator summation.

**Main declarations**

- `CircleMethod.sum_Icc_dvd_norm_div_sq_le`, `CircleMethod.sum_Ico_dvd_zeta_pow_sq_le`
- `CircleMethod.inv_mul_le_abs_rat_sub_div`
- `CircleMethod.dyadic_rat_shell_weighted_sum_le`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Mikawa 1991](https://doi.org/10.21099/tkbjm/1496161564), *On prime twins*; [Deshouillers & Iwaniec 1982](https://doi.org/10.1007/bf01390728), *Kloosterman sums and Fourier coefficients of cusp forms*


### Mikawa's Bilinear and Log-Weighted Short-Interval Dispersion Bounds

`PaperLib.NumberTheory.ShortIntervalDispersion.MikawaBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShortIntervalDispersion/MikawaBounds.lean) · 8 public theorems · 3 definitions · 1,294 lines

Proves Mikawa's Type I bilinear short-interval dispersion bound (Mikawa 1991, Lemma 6), Mikawa's log-weighted bilinear short-interval dispersion bound (Mikawa 1991, Lemma 8), and their constant-weight specializations, alongside the sub-unit base case and hypothesis-sharpness counterexamples.

**Main results**

- `CircleMethod.exists_dyadicBilinearExpSumMeanSquare_le`: Mikawa (1991), Lemma 6 (Type I bilinear short-interval dispersion bound for $J_1$).
- `CircleMethod.exists_dyadicWeightedBilinearExpSumMeanSquare_le`: Mikawa (1991), Lemma 8 (log-weighted bilinear short-interval dispersion bound for $J_3$ on $0 < U < \Delta$).
- `CircleMethod.exists_dyadicBilinearExpSumMeanSquare_const_one_le`: unweighted Type I specialization ($g = 1$).
- `CircleMethod.exists_dyadicWeightedBilinearExpSumMeanSquare_const_one_le`: constant-$1$ outer weight specialization on $1 < U < \Delta$ deduced via `CircleMethod.logTwoIndicator`.
- `CircleMethod.dyadicWeightedBilinearExpSumMeanSquare_le_of_lt_one`: sub-unit base case ($0 < U < 1$).
- `CircleMethod.not_exists_bilinear_bound_without_divisor_bound`, `CircleMethod.not_exists_weighted_bound_without_log_bound`, `CircleMethod.not_exists_bilinear_bound_at_N_eq_one`: sharpness counterexamples showing that neither `IsDivisorPowerBounded 5 g`, `IsLogBounded f`, nor $\Delta < N / 2$ can be dropped.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Mikawa 1991](https://doi.org/10.21099/tkbjm/1496161564), *On prime twins*


### Rational-Frequency Mean-Value Bounds Across Disjoint Dyadic Blocks

`PaperLib.NumberTheory.ShortIntervalDispersion.RationalFrequencyMV` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShortIntervalDispersion/RationalFrequencyMV.lean) · 1 public theorems · 2 definitions · 971 lines

Bounds the summed $L^2([N, 2N])$ mean square of unclipped dilated short-interval exponential sums $$\sum_{\ell \in \Lambda} \int_N^{2N} \left\|\sum_{n \in D_\ell} g(n) \sum_{\lfloor t \rfloor_+ / n &lt; m \le \lfloor t + \Delta \rfloor_+ / n} e(\alpha m n)\right\|^2 dt$$ across any finite family $\{D_\ell\}_{\ell \in \Lambda}$ of pairwise disjoint subsets of a dyadic shell $\mathrm{Ico}\,V\,(2V)$ ($1 \le V \le \frac{5N}{2U}$, $\Delta < U$), combining the periodic Fourier truncation (`integral_norm_sum_Ioc_div_sub_fourier_sq_le`), Montgomery–Vaughan's mean-value inequality (`integral_norm_sum_stdExp_sq_le`), and the dyadic denominator-shell kernel sum bound (`dyadic_rat_shell_weighted_sum_le`).

**Main declarations**

- `CircleMethod.sum_disjoint_blocks_unclipped_sq_le`: uniform mean-square bound over pairwise disjoint blocks $D_\ell \subseteq \mathrm{Ico}\,V\,(2V)$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Mikawa 1991](https://doi.org/10.21099/tkbjm/1496161564), *On prime twins*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Periodic Fourier Truncation of Dilated Short-Interval Exponential Sums

`PaperLib.NumberTheory.ShortIntervalDispersion.ShortIntervalFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ShortIntervalDispersion/ShortIntervalFourier.lean) · 4 public theorems · 1 definitions · 743 lines

Develops the $1$-periodic Fourier series expansion and quantitative $L^2([N, 2N])$ Parseval truncation bound for the unclipped dilated short-interval exponential sum $$\Phi(\alpha, \Delta, n; t) = \sum_{\lfloor t \rfloor_+ / n &lt; m \le \lfloor t + \Delta \rfloor_+ / n} e(\alpha m n).$$

**Main declarations**

- `CircleMethod.norm_integral_stdExp_le`, `CircleMethod.norm_integral_stdExp_le_min`: oscillatory integral bounds $\left\|\int_0^\Delta e(\beta w)\,dw\right\| \le \min(\Delta, \delta^{-1})$ for $|\beta| \ge \delta > 0$.
- `CircleMethod.measurable_sum_Ioc_div_stdExp`: measurability of $t \mapsto \Phi(\alpha, \Delta, n; t)$.
- `CircleMethod.integral_norm_sum_Ioc_div_sub_fourier_sq_le`: quantitative $L^2([N, 2N])$ bound on the Fourier truncation error at cutoff $R \ge 1$.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Mikawa 1991](https://doi.org/10.21099/tkbjm/1496161564), *On prime twins*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


