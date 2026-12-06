# Critical Line Moments

Area `PaperLib.NumberTheory.CriticalLineMoments` of DeepMind's PaperLib: 21 modules, 224 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Balasubramanian` | 12 | Balasubramanian's Critical-Line Second-Moment Theorem and Segment Remainders |
| `BalasubramanianMoment` | 7 | Extensions of Balasubramanian's Critical-Line Second-Moment Error Estimate |
| `Defs` | 43 | Critical-Line Second Moments of the Riemann Zeta Function: Definitions and Basic Properties |
| `GaussianCutoff` | 10 | The Gaussian-Mellin Cutoff and Diagonal Contour Shift |
| `GaussianMellin` | 1 | Gaussian-Mellin Dirichlet Expansion and Critical-Line Second Moment |
| `GaussianStirling` | 10 | Odd Completed-Zeta Contour Shift and Second-Order Stirling Cancellation |
| `JacobsLadder` | 25 | Jacob's Ladders on the Critical Line |
| `LaplaceMellin` | 1 | The Kober–Atkinson Laplace Second-Moment Asymptotic |
| `MeanSquareZeta/CutoffPointwise` | 1 | Pointwise Gaussian-Mellin Dirichlet Decomposition on the Critical Line |
| `MeanSquareZeta/CutoffProfile` | 6 | Higher-Order Decay, Time Derivatives, and Sharp Diagonal Shift for the Gaussian-Mellin Cutoff |
| `MeanSquareZeta/GaussianOffDiagonal` | 1 | Gaussian-Windowed Off-Diagonal Mean-Square Integral Bounds |
| `MeanSquareZeta/GaussianWindowSums` | 9 | Gaussian Time-Smoothing Windows and Coarse Off-Diagonal Majorants |
| `MeanSquareZeta/LogRatioPhase` | 10 | Near-Diagonal Logarithmic Phase Sums and Van der Corput Bounds |
| `MeanSquareZeta/SingleGaussianSeries` | 3 | Single-Gaussian Off-Diagonal Series and Region Decomposition |
| `MeanSquareZeta/SmoothedSecondMoment` | 2 | Gaussian-Smoothed Second Moment and Dyadic Balasubramanian Bound |
| `MellinContour` | 20 | Mellin Contour Shifts and Zeta Pole Regularizations |
| `Moments` | 18 | Critical-Line Second Moments of the Riemann Zeta Function |
| `OffDiagonalSum` | 3 | Off-Diagonal Oscillatory Integral and Double-Sum Estimate |
| `ReverseIteration` | 26 | Reverse Iteration of Jacob's Ladders and Disconnected Critical-Line Sets |
| `SecondMomentOmega` | 6 | Good's Critical-Line Second-Moment Omega Theorem |
| `ZetaFactorization` | 10 | Moser's $\zeta$-Factorization Formulas |

### Balasubramanian's Critical-Line Second-Moment Theorem and Segment Remainders

`PaperLib.NumberTheory.CriticalLineMoments.Balasubramanian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/Balasubramanian.lean) · 12 public theorems · 0 definitions · 456 lines

This module formalizes Balasubramanian's $O(T^{1/3 + \delta})$ remainder theorem for the critical-line mean square of $\zeta(1/2 + it)$ in `namespace RiemannZeta`, together with:

1. **Unconditional base-case and sharpness results** (under standard Lean axioms):
- `RiemannZeta.exists_zetaMeanSq_le_mul_log_sq`: unconditional $O(T (\log T)^2)$ upper bound on `zetaMeanSq T` via Ingham's fourth-moment bound and AM–GM / Cauchy–Schwarz;
- `RiemannZeta.atkinsonMain_sub_hardyLittlewoodMain`: exact identity `atkinsonMain T - hardyLittlewoodMain T = (1 - Real.eulerMascheroniConstant) * T`;
- `RiemannZeta.not_balasubramanian_secondMoment_at_two`: hypothesis-sharpness witness showing the $O(T^{1/3 + \delta})$ asymptotic fails along $\mathrm{Re}(s) = 2$ for all $\delta \le 2/3$;
- `RiemannZeta.not_atkinsonMain_sub_hardyLittlewoodMain_isBigO`: hypothesis-sharpness witness showing the $O(T^{1/3 + \delta})$ asymptotic ($\delta < 2/3$) distinguishes the Atkinson and Hardy–Littlewood linear constants.
2. **Balasubramanian's critical-line second-moment theorem** (R. Balasubramanian, 1978):
- `RiemannZeta.riemannZeta_balasubramanian_secondMoment`: $\int_0^T \lvert \zeta(1/2 + it) \rvert^2\,dt = T \log T + (2\gamma - 1 - \log(2\pi)) T + O(T^{1/3 + \delta})$ for every $\delta > 0$, proved constructively via Gaussian-Mellin cutoff contour shifting, oscillatory integration by parts, van der Corput near-diagonal exponential-sum bounds, and dyadic Gaussian smoothing.
3. **Corollaries for Jacob's ladder reverse-iteration segments**:
- `RiemannZeta.isBigO_integral_criticalLine_revIter_sub` and `RiemannZeta.isBigO_integral_criticalLine_revIter_one_sub` (the $O(T^{1/3 + \delta})$ almost-linear increment bound on $[\overset{r-1}{T}, \overset{r}{T}]$);
- `RiemannZeta.isEquivalent_integral_criticalLine_revIter`, `RiemannZeta.isEquivalent_integral_criticalLine_revIter_mul_self`, and `RiemannZeta.isEquivalent_integral_criticalLine_revIter_one`;
- `RiemannZeta.tendsto_avg_integral_criticalLine_revIter_one_scaled` and `RiemannZeta.tendsto_avg_integral_criticalLine_revIter_one_mul`.

**Main declarations**

- `RiemannZeta.exists_zetaMeanSq_le_mul_log_sq`, `RiemannZeta.atkinsonMain_sub_hardyLittlewoodMain`, `RiemannZeta.not_balasubramanian_secondMoment_at_two`, `RiemannZeta.not_atkinsonMain_sub_hardyLittlewoodMain_isBigO`
- `RiemannZeta.riemannZeta_balasubramanian_secondMoment`
- `RiemannZeta.isBigO_integral_criticalLine_revIter_sub`, `RiemannZeta.isBigO_integral_criticalLine_revIter_one_sub`, `RiemannZeta.isEquivalent_integral_criticalLine_revIter`, `RiemannZeta.isEquivalent_integral_criticalLine_revIter_mul_self`, `RiemannZeta.isEquivalent_integral_criticalLine_revIter_one`, `RiemannZeta.tendsto_avg_integral_criticalLine_revIter_one_scaled`, `RiemannZeta.tendsto_avg_integral_criticalLine_revIter_one_mul`

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*; [Moser 2012](https://doi.org/10.1134/s0081543812010178), *Jacob’s ladders, the structure of the Hardy-Littlewood integral and some new class of nonlinear integral equations*


### Extensions of Balasubramanian's Critical-Line Second-Moment Error Estimate

`PaperLib.NumberTheory.CriticalLineMoments.BalasubramanianMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/BalasubramanianMoment.lean) · 7 public theorems · 0 definitions · 347 lines

Flags: 3 results depend on megatheorems

This module extends `PaperLib.NumberTheory.CriticalLineMoments.Balasubramanian` (`RiemannZeta.riemannZeta_balasubramanian_secondMoment` and `RiemannZeta.atkinsonMain_sub_hardyLittlewoodMain`) with unconditional vertical-line bounds and sharpness counterexamples for arbitrary $\sigma > 1$ and $\theta < 1$ under standard Lean axioms, together with `@[megatheorem_corollary]` extensions for exponents $a \ge 1/3$, $o(T^{1/2})$, and short-shift increments.

**Main declarations**

- `RiemannZeta.norm_riemannZeta_add_mul_I_le_of_one_lt_re`, `RiemannZeta.integral_norm_riemannZeta_add_mul_I_sq_le_of_one_lt_re`: unconditional uniform pointwise and mean-square bounds on every vertical line $\sigma > 1$ under standard Lean axioms.
- `RiemannZeta.not_secondMoment_powerError_of_one_lt_re`: sharpness witness showing that shifting off the critical line to any $\sigma > 1$ violates any $O(T^\theta)$ ($\theta < 1$) remainder relative to `hardyLittlewoodMain`, proved under standard Lean axioms.
- `RiemannZeta.not_atkinsonMain_sub_hardyLittlewoodMain_isBigO_rpow_lt_one`: unconditional witness that `atkinsonMain T - hardyLittlewoodMain T = (1 - γ) T` is not $O(T^\theta)$ for any $\theta < 1$.
- `RiemannZeta.zetaMeanSq_sub_hardyLittlewoodMain_isBigO_of_ge`, `RiemannZeta.zetaMeanSq_sub_hardyLittlewoodMain_isLittleO_sqrt`, `RiemannZeta.zetaMeanSq_add_sub_zetaMeanSq_isBigO`: `@[megatheorem_corollary]` analytic consequences.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*; [Heath-Brown 1979](https://doi.org/10.1112/plms/s3-38.3.385), *The Fourth Power Moment of the Riemann Zeta Function*


### Critical-Line Second Moments of the Riemann Zeta Function: Definitions and Basic Properties

`PaperLib.NumberTheory.CriticalLineMoments.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/Defs.lean) · 43 public theorems · 10 definitions · 1,417 lines

Flags: 1 formalization caveat

This module establishes the core definitions, elementary growth bounds, integrability, differentiability, monotonicity, and cutoff tail estimates for the second moment and weighted Laplace second moment of $\zeta(1/2 + it)$ on the critical line, under standard Lean axioms.

**Main declarations**

- `RiemannZeta.zetaMeanSq`: the unweighted critical-line mean square $\int_0^T \lvert \zeta(1/2 + it) \rvert^2 \, dt$.
- `RiemannZeta.zetaLaplaceSq`: the Laplace-weighted critical-line mean square $\int_0^\infty \lvert \zeta(1/2 + it) \rvert^2 e^{-\delta t} \, dt$.
- `RiemannZeta.zetaLaplaceMoment`: the first-moment Laplace integral $\int_0^\infty t \lvert \zeta(1/2 + it) \rvert^2 e^{-\delta t} \, dt$.
- `RiemannZeta.zetaCutoffLaplace`: the truncated Laplace integral $\int_0^{\mu(x)} \lvert \zeta(1/2 + it) \rvert^2 e^{-(2/x) t} \, dt$ appearing in Moser's nonlinear integral equation for Jacob's ladders.
- `RiemannZeta.atkinsonMain`, `RiemannZeta.hardyLittlewoodMain`: the main asymptotic profiles of the Atkinson/Kober and Hardy–Littlewood critical-line second-moment formulas.
- `RiemannZeta.IsAdmissibleLadderCutoff`, `RiemannZeta.standardLadderCutoff`: admissible cutoff functions $\mu(y) > 7 y \log y$ and the canonical instance $\mu(y) = 8 y \log y$, plus unconditional sharpness counterexamples.
- `RiemannZeta.IsZetaAdmissibleOn`, `RiemannZeta.intervalMean`: the class $\tilde{C}_0[a, b]$ of continuous, nonnegative, non-identically-zero functions on $[a, b]$ and their interval mean.
- `RiemannZeta.norm_riemannZeta_half_add_mul_I_sq_eq_hardyZ_sq`, `RiemannZeta.norm_riemannZeta_half_add_mul_I_le`, `RiemannZeta.strictMonoOn_zetaMeanSq`, `RiemannZeta.integrableOn_norm_riemannZeta_sq_mul_exp`, `RiemannZeta.hasDerivAt_zetaLaplaceSq`, `RiemannZeta.zetaLaplaceSq_secant_le_deriv`, `RiemannZeta.deriv_le_zetaLaplaceSq_secant`, `RiemannZeta.hasDerivAt_zetaCutoffLaplace`, `RiemannZeta.zetaLaplaceSq_sub_zetaCutoffLaplace_isBigO`, `RiemannZeta.zetaLaplaceMoment_sub_cutoff_isBigO`: foundational analytic properties under standard Lean axioms.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Moser 2012](https://doi.org/10.1134/s0081543812010178), *Jacob’s ladders, the structure of the Hardy-Littlewood integral and some new class of nonlinear integral equations*


### The Gaussian-Mellin Cutoff and Diagonal Contour Shift

`PaperLib.NumberTheory.CriticalLineMoments.GaussianCutoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/GaussianCutoff.lean) · 10 public theorems · 3 definitions · 1,289 lines

This module constructs the Gaussian-Mellin smoothing cutoff $$\Phi(u) = \frac{1}{2\pi} \int_{-\infty}^\infty u^{-(1 + iy)} \frac{e^{(1 + iy)^2}}{1 + iy}\,dy$$ for $u > 0$, evaluates its derivative explicitly as a log-normal density via Gaussian Fourier inversion, establishes positivity, the sharp upper bound $\Phi(u) \le 1$, monotonicity, and rapid decay $\Phi(u) \ll_A \min(1, u^{-A})$ for all $A \ge 0$, and shifts the diagonal sum $D(t) = 2 \sum_{n \ge 1} n^{-1} \Phi(2\pi n^2 / t)$ across the double pole at $w = 0$ to obtain $\log t + 2\gamma - \log(2\pi) + O(t^{-1/2})$ for $t > 0$ together with its integral over $[t_0, T]$ ($0 < t_0 \le T$), proved unconditionally under standard Lean axioms.

**Main declarations**

- `PaperLib.RiemannZeta.gaussianCutoff`: Gaussian-Mellin vertical-line cutoff $\Phi(u)$.
- `PaperLib.RiemannZeta.gaussianCutoff_eq_ofReal_re`, `PaperLib.RiemannZeta.hasDerivAt_gaussianCutoff_re`, `PaperLib.RiemannZeta.re_gaussianCutoff_nonneg`, `PaperLib.RiemannZeta.re_gaussianCutoff_le_one`, `PaperLib.RiemannZeta.exists_re_gaussianCutoff_le`: real-valuedness, log-normal derivative, bounds $0 \le \Phi(u) \le 1$, and $\min(1, u^{-A})$ decay of $\Phi(u)$.
- `PaperLib.RiemannZeta.diagonalCutoffSum`, `PaperLib.RiemannZeta.exists_diagonalCutoffSum_sub_main_le`, `PaperLib.RiemannZeta.continuousOn_diagonalCutoffSum`, `PaperLib.RiemannZeta.exists_integral_diagonalCutoffSum_sub_hardyLittlewoodMain_le`: continuity on $(0, \infty)$, pointwise asymptotic for $t > 0$, and $[t_0, T]$ integral matching `hardyLittlewoodMain`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*


### Gaussian-Mellin Dirichlet Expansion and Critical-Line Second Moment

`PaperLib.NumberTheory.CriticalLineMoments.GaussianMellin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/GaussianMellin.lean) · 1 public theorems · 1 definitions · 877 lines

This module completes the unconditional proof of the Hardy–Littlewood–Ingham second-moment asymptotic (`RiemannZeta.zetaMeanSq_sub_hardyLittlewoodMain_isBigO`) from standard Lean axioms:

1. **Gamma-ratio replacement on $\mathrm{Re}(w) = 1$**: combining the central-window second-order Stirling estimate (`norm_gammaRatio_one_add_mul_I_sub_cpow_le`) on $\lvert y \rvert \le \sqrt{t} / 10$ with the Gaussian tail $e^{-y^2 / 2} \le e^{-t / 200}$ on $\lvert y \rvert > \sqrt{t} / 10$ approximates the completed-zeta integral on $\mathrm{Re}(w) = 1$ by the Dirichlet-series integral up to $O(t^{-1})$.
2. **Dirichlet-series expansion**: expanding $\zeta(s + 1 + iy)\,\zeta(1 - s + 1 + iy)$ absolutely on $\mathrm{Re}(s + 1 + iy) = 3/2 > 1$ and interchanging summation and integration via Fubini identifies the approximated vertical integral with `diagonalCutoffSum t` plus four times the real part of `∑' p, offDiagonalCutoffTerm p t`.
3. **Time integration over $[0, T]$**: integrating the $O(t^{-2}) + O(t^{-1})$ pointwise error yields $O(\log T)$, while `exists_integral_diagonalCutoffSum_sub_hardyLittlewoodMain_le` gives `hardyLittlewoodMain T + O(T^{1/2})` and `exists_norm_integral_tsum_offDiagonalCutoffTerm_le` bounds the oscillatory off-diagonal integral by $O(T^{1/2}\log T)$.

**Main declarations**

- `RiemannZeta.zetaMeanSq_sub_hardyLittlewoodMain_isBigO`: unconditional proof that `zetaMeanSq T - hardyLittlewoodMain T = O(T ^ (1/2) * log T)` as `T → ∞`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*


### Odd Completed-Zeta Contour Shift and Second-Order Stirling Cancellation

`PaperLib.NumberTheory.CriticalLineMoments.GaussianStirling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/GaussianStirling.lean) · 10 public theorems · 4 definitions · 1,475 lines

This module proves the two analytic-continuation and Gamma-factor inputs for the Gaussian-Mellin approximate functional equation on the critical line $s = \frac{1}{2} + it$:

1. **Symmetric odd contour shift**: shifting the odd kernel $$H_t(w) = \frac{\Lambda(s + w)\,\Lambda(1 - s + w)}{\Gamma_{\mathbb{R}}(s)\,\Gamma_{\mathbb{R}}(1 - s)} \frac{e^{w^2}}{w}, \qquad s = \frac{1}{2} + it$$ on $[-1, 1] \times [-R, R]$ partitioned horizontally at $y = \pm t / 2$ isolates the central simple pole $w = 0$ (with residue $\lvert \zeta(1/2 + it) \rvert^2$) from the shifted poles of $\Lambda(s + w)\Lambda(1 - s + w)$ at $\pm 1/2 \pm it$ (crushed by $e^{-t^2}$ to $O(t^{-2})$), giving $$\left\lvert \zeta\!\left(\frac{1}{2} + it\right) \right\rvert^2 = \mathrm{Re}\!\left(\frac{1}{\pi}\int_{-\infty}^{\infty} H_t(1 + iy)\,dy\right) + O(t^{-2}).$$
2. **Second-order Stirling cancellation**: using the $O(\lvert z \rvert^{-2})$ complex Stirling bound (`Nat.ExplicitPrimeAbundancy.norm_logGamma_sub_asymp_le_of_re_pos`), conjugate symmetry on $s = \frac{1}{2} + it$ cancels the $O(t^{-1})$ linear/quadratic log-Gamma remainder terms $(y + iy^2)/(4t)$ identically between $\Gamma_{\mathbb{R}}(s + 1 + iy)/\Gamma_{\mathbb{R}}(s)$ and $\Gamma_{\mathbb{R}}(1 - s + 1 + iy)/\Gamma_{\mathbb{R}}(1 - s)$, approximating their product by $(t / (2\pi))^{1 + iy}$ up to $O((1 + \lvert y \rvert^3) / t)$ on $\lvert y \rvert \le \sqrt{t} / 10$.

**Main declarations**

- `RiemannZeta.critPt`: critical-line point $1/2 + it$.
- `RiemannZeta.completedMomentIntegrand`: symmetric Gaussian-damped completed-zeta kernel $H_t(w)$.
- `RiemannZeta.exists_norm_zeta_sq_sub_completedMomentIntegral_le`: contour-shift identity up to $O(t^{-2})$ for $t \ge 200$.
- `RiemannZeta.gammaRatio`: symmetric Gamma ratio on $s = 1/2 + it$.
- `RiemannZeta.norm_gammaRatio_one_add_mul_I_sub_cpow_le`: second-order Stirling approximation on $\lvert y \rvert \le \sqrt{t} / 10$.
- `RiemannZeta.exists_norm_gammaRatio_one_add_mul_I_le`: global polynomial bound on $\mathrm{Re}(w) = 1$.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*


### Jacob's Ladders on the Critical Line

`PaperLib.NumberTheory.CriticalLineMoments.JacobsLadder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/JacobsLadder.lean) · 25 public theorems · 3 definitions · 922 lines

Flags: 2 formalization caveats

This module constructs Jacob's ladders $\varphi(T; \mu)$ and $\varphi_1(T; \mu) = \frac{1}{2}\varphi(T; \mu)$ for admissible cutoff functions $\mu$ satisfying `IsAdmissibleLadderCutoff μ`, establishes unconditional (under standard Lean axioms) uniqueness, Intermediate Value Theorem existence, strict monotonicity, and local inverse differentiation, and derives the global asymptotic properties:

- Global existence and divergence $\varphi_1(T) \to \infty$ as $T \to \infty$.
- Moser's almost-exact representation of the Hardy–Littlewood integral: $\int_0^T \lvert \zeta(1/2 + it) \rvert^2\,dt = \varphi_1(T)\log\varphi_1(T) + (\gamma - \log 2\pi)\varphi_1(T) + c_0 + O((\log T)/T)$.
- Asymptotic identity $\varphi_1(T) \sim T$ and Moser's complementary-function formula $T - \varphi_1(T) \sim (1 - \gamma) T / \log T \sim (1 - \gamma)\pi(T)$ as $T \to \infty$.

**Main declarations**

- `RiemannZeta.jacobsLadderCutoffStart`, `RiemannZeta.jacobsLadderBase`, `RiemannZeta.jacobsLadder`: canonical Jacob's ladder definitions under standard Lean axioms.
- `RiemannZeta.jacobsLadderBase_eq_of_eq`, `RiemannZeta.exists_jacobsLadderBase_of_between`, `RiemannZeta.strictMonoOn_jacobsLadder_of_mem`, `RiemannZeta.hasDerivAt_jacobsLadder_of_strict`: unconditional uniqueness, IVT existence, monotonicity, and inverse derivative formula under standard Lean axioms.
- `RiemannZeta.eventually_jacobsLadderBase_spec`, `RiemannZeta.tendsto_jacobsLadder_atTop`, `RiemannZeta.exists_jacobsLadder_threshold`: global eventual well-posedness and strict monotonicity.
- `RiemannZeta.zetaMeanSq_sub_atkinsonMain_jacobsLadder_isBigO`: Moser's representation of the Hardy–Littlewood integral via $\varphi_1(T)$.
- `RiemannZeta.jacobsLadder_isEquivalent_id`, `RiemannZeta.id_sub_jacobsLadder_isEquivalent_div_log`, `RiemannZeta.id_sub_jacobsLadder_isEquivalent_primeCounting`: $\varphi_1(T) \sim T$ and $T - \varphi_1(T) \sim (1 - \gamma) T / \log T \sim (1 - \gamma) \pi(\lfloor T \rfloor)$.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Moser 2012](https://doi.org/10.1134/s0081543812010178), *Jacob’s ladders, the structure of the Hardy-Littlewood integral and some new class of nonlinear integral equations*; [Moser 2010](https://doi.org/10.1134/s0001434610090142), *Jacob’s ladders and the almost exact asymptotic representation of the Hardy-Littlewood integral*; [Moser 2017](https://doi.org/10.1134/s0081543817030105), *Jacob’s ladders, factorization, and metamorphoses as an appendix to the Riemann functional equation for ζ(s) on the critical line*


### The Kober–Atkinson Laplace Second-Moment Asymptotic

`PaperLib.NumberTheory.CriticalLineMoments.LaplaceMellin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/LaplaceMellin.lean) · 1 public theorems · 6 definitions · 1,061 lines

This module proves the Kober–Atkinson asymptotic formula for the Laplace transform `RiemannZeta.zetaLaplaceSq` of $\lvert \zeta(1/2 + it) \rvert^2$ as $\delta \to 0^+$ under standard Lean axioms, following Titchmarsh (*The Theory of the Riemann Zeta-Function*, §7.15):

1. Functional-equation decomposition of $\lvert \zeta(1/2 + it) \rvert^2 e^{-\delta t}$ on $s = 1/2 + it$ into oscillatory and exponentially damped Mellin kernels.
2. Lipschitz $O(\delta)$ regularity at $\delta = 0$ for the exponentially damped side integrals on $(0, \infty)$.
3. Periodicity bridge on $\mathrm{Re}(s) = 2$ identifying $z_\delta = 2\pi(\sin\delta + i\cos\delta)$ with $w_\delta = z_\delta - 2\pi i = 4\pi\sin(\delta/2)e^{-i\delta/2}$ via `RiemannZeta.integral_two_line_zeta_sq_eq_tsum`.
4. Leftward shift of the $w_\delta$ contour to $\mathrm{Re}(s) = -5/4$ across $s = 1, 0, -1$, extracting $(\gamma - \log(2\pi\delta)) / \delta + c_0 + O(\delta\log(1/\delta))$.

**Main declarations**

- `RiemannZeta.exists_zetaLaplaceSq_sub_main_isBigO`: Kober–Atkinson Laplace second-moment asymptotic on the critical line.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*; [Atkinson 1939](https://doi.org/10.1093/qmath/os-10.1.122), *The mean value of the zeta-function on the critical line*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*


### Pointwise Gaussian-Mellin Dirichlet Decomposition on the Critical Line

`PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta.CutoffPointwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/MeanSquareZeta/CutoffPointwise.lean) · 1 public theorems · 1 definitions · 747 lines

This module proves the pointwise `O(1 / t)` Gaussian-Mellin Dirichlet-series decomposition of `‖ζ(1/2 + it)‖^2` for `t ≥ 200`, expressing `‖ζ(1/2 + it)‖^2` as `diagonalCutoffSum t` plus four times the real part of `∑' p, offDiagonalCutoffTerm p t` up to `O(1 / t)`.

**Main declarations**

- `RiemannZeta.exists_abs_zeta_sq_sub_cutoffSums_le`: pointwise `O(1 / t)` decomposition of `‖ζ(1/2 + it)‖^2` into `diagonalCutoffSum t + 4 * (∑' p, offDiagonalCutoffTerm p t).re` for all `t ≥ 200`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*


### Higher-Order Decay, Time Derivatives, and Sharp Diagonal Shift for the Gaussian-Mellin Cutoff

`PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta.CutoffProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/MeanSquareZeta/CutoffProfile.lean) · 6 public theorems · 4 definitions · 1,034 lines

This module (in namespace `PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta`) establishes the cutoff regularity, arbitrary-order polynomial decay, and diagonal contour-shift estimates needed for the smoothed critical-line second moment under standard Lean axioms:

1. **Higher-order decay and time derivatives of the Gaussian-Mellin cutoff**: proves `(gaussianCutoff u).re ≤ C * min 1 (u ^ (-A))` for all `A ≥ 0` and `u > 0`, defines the time weight `cutoffTimeWeight K t = (gaussianCutoff (K / t)).re` together with its first two explicit `t`-derivatives `cutoffTimeDeriv1` and `cutoffTimeDeriv2`, proves continuity of `cutoffTimeDeriv2`, and establishes uniform `min(1, (K / t) ^ (-A))` decay bounds on both derivatives for every `A ≥ 0`.
2. **Sharp `O(t ^ (-3/4))` diagonal contour shift**: shifts the vertical Mellin integral for `diagonalCutoffSum t` from `Re(w) = 1` across the double pole at `w = 0` to `Re(w) = -3/4`, upgrading the diagonal remainder to `O(t ^ (-3/4))` for all `t ≥ 10`.

**Main declarations**

- `cutoffTimeWeight`, `cutoffTimeDeriv1`, `cutoffTimeDeriv2`: real time-cutoff profile and its first two derivatives.
- `hasDerivAt_cutoffTimeWeight`, `hasDerivAt_cutoffTimeDeriv1`, `continuousAt_cutoffTimeDeriv2`, `exists_cutoffTimeDeriv_bounds`: derivative formulas, continuity of the second derivative, and `min(1, (K / t) ^ (-A))` decay bounds for every `A ≥ 0`.
- `exists_re_gaussianCutoff_rpow_le`: `O(min(1, u ^ (-A)))` polynomial decay of `gaussianCutoff` for every `A ≥ 0`.
- `exists_diagonalCutoffSum_sub_main_three_quarters_le`: `O(t ^ (-3/4))` asymptotic for `diagonalCutoffSum t`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*


### Gaussian-Windowed Off-Diagonal Mean-Square Integral Bounds

`PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta.GaussianOffDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/MeanSquareZeta/GaussianOffDiagonal.lean) · 1 public theorems · 0 definitions · 855 lines

This module integrates the off-diagonal Dirichlet series `∑' p, offDiagonalCutoffTerm p t` against the smooth indicator window `gaussianWindow A B G t` on `[T₁ / 2, 3 * T₁]` via two-stage oscillatory integration by parts:

1. **First-stage integration by parts**: decomposes each oscillatory integral `∫ t in (T₁ / 2)..(3 * T₁)` into an exterior Gaussian boundary term (damped by `exp (-L₁ ^ 2 / 2)`), a cutoff-derivative middle integral involving `cutoffTimeDeriv1`, and the difference `singleGaussianTerm T₁ B G p - singleGaussianTerm T₁ A G p` of two single-Gaussian series bounded in `SingleGaussianSeries.lean`.
2. **Second-stage integration by parts on the cutoff-derivative integral**: integrates the `cutoffTimeDeriv1` middle term by parts a second time using `hasDerivAt_cutoffTimeDeriv1` and bounds all pieces by `O(log T₁)` via the second-order coarse majorant in `GaussianWindowSums.lean`.

**Main declarations**

- `RiemannZeta.exists_norm_integral_offDiag_gaussianWindow_le`: subconvex bound `O(√(T₁ * L₁ / G) * log T₁ + T₁ ^ (1 / 12) * log T₁ + G * T₁ ^ (-1 / 2) * log T₁)` for the Gaussian-windowed off-diagonal integral on `[T₁ / 2, 3 * T₁]`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*


### Gaussian Time-Smoothing Windows and Coarse Off-Diagonal Majorants

`PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta.GaussianWindowSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/MeanSquareZeta/GaussianWindowSums.lean) · 9 public theorems · 2 definitions · 1,428 lines

Flags: 2 formalization caveats

This module constructs the Gaussian-convolved indicator window `gaussianWindow A B G t` on `[A, B]` with transition scale `G > 0` and establishes the coarse first- and second-order frequency-weighted majorant sums over `1 ≤ m < n` needed to control integration-by-parts boundary, derivative, and tail errors in the smoothed second moment:

1. **Gaussian window calculus and tail estimates**: defines `gaussianWindow A B G t = (√π)⁻¹ * ∫ u in ((t - B) / G)..((t - A) / G), exp (-(u ^ 2))`, proves `0 ≤ gaussianWindow A B G t ≤ 1`, computes its exact derivative as a difference of two Gaussians centered at `A` and `B` with `L¹` norm at most `2`, and proves `√2 * exp (-L₀ ^ 2 / 2)` exterior decay and interior `1 - √2 * exp (-L₀ ^ 2 / 2)` plateau lower bounds.
2. **Coarse first- and second-order off-diagonal majorant sums**: bounds both `∑_{p.1 < p.2} (mn) ^ (-1/2) * ω⁻¹ * min(1, (X / mn) ^ 2) ≪ X ^ (1/2) * log X` and `X⁻¹ * ∑_{p.1 < p.2} (mn) ^ (-1/2) * ω⁻² * min(1, (X / mn) ^ 2) ≪ log X` uniformly across finite boxes `range B ×ˢ range B` for `X ≥ 10`.

**Main declarations**

- `RiemannZeta.gaussianWindow`, `RiemannZeta.gaussianWindowDeriv`: Gaussian-smoothed indicator window and its explicit two-Gaussian derivative.
- `RiemannZeta.gaussianWindow_nonneg`, `RiemannZeta.gaussianWindow_le_one`, `RiemannZeta.hasDerivAt_gaussianWindow`, `RiemannZeta.integral_abs_gaussianWindowDeriv_le`: positivity, unit upper bound, derivative formula, and `L¹` variation bound.
- `RiemannZeta.gaussianWindow_le_of_dist_ge`, `RiemannZeta.one_sub_le_gaussianWindow`: exterior Gaussian tail upper bound and interior plateau lower bound.
- `RiemannZeta.exists_coarse_offDiag_sum_bounds`: uniform first-order (`ω⁻¹`) and second-order (`ω⁻²`) off-diagonal majorant bounds on `X ≥ 10`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*


### Near-Diagonal Logarithmic Phase Sums and Van der Corput Bounds

`PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta.LogRatioPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/MeanSquareZeta/LogRatioPhase.lean) · 10 public theorems · 3 definitions · 1,380 lines

Flags: 1 formalization caveat

This module analyzes the near-diagonal oscillatory sums arising from Gaussian time-smoothing of off-diagonal Dirichlet series:

1. **Smooth derivative-scale certificate for the logarithmic ratio phase**: for `logRatioPhase t₀ r x = (t₀ / (2π)) * log ((x + r) / x)` on `[B, B + h]` (`1 ≤ r ≤ B`, `0 ≤ h ≤ B`), establishes `CircleMethod.HasSmoothDerivScale` with derivative scale `A = t₀ * r / (2π * B ^ 2)` and constants `c₁(j) = j! / 4 ^ (j + 1)`, `c₂(j) = j!` independent of `t₀, r, B, h`.
2. **Uniform partial-sum van der Corput bound on dyadic blocks**: applies `CircleMethod.norm_sum_stdExp_le_half_half_of_hasSmoothDerivScale` to obtain a uniform bound `C_vdc * (√(t₀ * r / M₁) + M₁ ^ 2 / (t₀ * r))` on all partial sums over `(M₁, m]` with `M₁ ≤ m ≤ 2 * M₁`.
3. **Bounded total variation and near-diagonal double-sum estimate**: proves monotonicity of `x ↦ √(x * (x + r)) * log ((x + r) / x)`, bounds the total variation of the Gaussian-weighted near-diagonal amplitude by `O(1 / r)` on each dyadic block, and sums over dyadic blocks and shifts `r` to bound `∑ p ∈ nearDiagFinset N₀ η, nearDiagExactTerm t₀ G p` by `C * (1 + log N₀) * (√(t₀ * η) + N₀ ^ 2 / t₀)` for all `t₀ > 0`, `G : ℝ`, `1 ≤ N₀`, and `0 < η ≤ 1 / 4`.

**Main declarations**

- In `namespace PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta`:
- `logRatioPhase`, `logRatioPhase_def`, `cpow_mul_I_eq_stdExp_logRatioPhase`, `hasSmoothDerivScale_logRatioPhase`, `exists_norm_sum_Ioc_stdExp_logRatioPhase_le`: logarithmic ratio phase and uniform dyadic partial-sum van der Corput bound.
- `nearDiagExactTerm`, `nearDiagExactTerm_def`, `nearDiagFinset`, `nearDiagFinset_def`, `exists_norm_sum_nearDiagFinset_le`: Gaussian-smoothed off-diagonal terms on 1-indexed pairs `(m, n)` (`1 ≤ m < n`) and general near-diagonal double-sum bound.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*


### Single-Gaussian Off-Diagonal Series and Region Decomposition

`PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta.SingleGaussianSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/MeanSquareZeta/SingleGaussianSeries.lean) · 3 public theorems · 1 definitions · 1,367 lines

This module evaluates and bounds the off-diagonal oscillatory integral weighted against a single Gaussian transition kernel centered at `t₀ ∈ [3 * T₁ / 4, 9 * T₁ / 4]`:

1. **Shifted Gaussian Fourier transform and tail moments**: evaluates `∫ t : ℝ, (n / m) ^ (i * t) * (√π * G)⁻¹ * exp (-((t - t₀) ^ 2 / G ^ 2))` via `fourierIntegral_gaussian` and bounds both the first absolute moment `|t - t₀|` and the exterior complement integral on `(Ioc a b)ᶜ`.
2. **Cutoff freezing and three-region series bound**: freezes `cutoffTimeWeight K t` at `t = t₀` via the mean value theorem, extends `[T₁ / 2, 3 * T₁]` to `ℝ` to obtain `nearDiagExactTerm t₀ G p`, and splits `p : ℕ × ℕ` into `nearDiagFinset ⌊t₀ ^ (13 / 24)⌋₊ (L₁ / G)` (bounded by van der Corput), the high-frequency region `ω > L₁ / G`, and the large-index cutoff tail `p.1 ≥ ⌊t₀ ^ (13 / 24)⌋₊`.

**Main declarations**

- `RiemannZeta.singleGaussianTerm`: off-diagonal integral on `[T₁ / 2, 3 * T₁]` against a single Gaussian transition kernel centered at `t₀`.
- `RiemannZeta.min_inv_sq_cutoff_le`: monotone upper bound comparing `(2 * π * m * n / s) ^ (-2)` with `(X / (m * n)) ^ 2` on `0 < s ≤ X`.
- `RiemannZeta.exists_norm_tsum_singleGaussianTerm_le`: absolute summability and subconvex bound for `∑' p, singleGaussianTerm T₁ t₀ G p`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*


### Gaussian-Smoothed Second Moment and Dyadic Balasubramanian Bound

`PaperLib.NumberTheory.CriticalLineMoments.MeanSquareZeta.SmoothedSecondMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/MeanSquareZeta/SmoothedSecondMoment.lean) · 2 public theorems · 1 definitions · 1,281 lines

This module completes the unconditional proof of Balasubramanian's `O(T ^ (1 / 3 + δ))` asymptotic formula for the critical-line mean square of the Riemann zeta function:

1. **Gaussian-windowed second-moment asymptotic on `[T₁ / 2, 3 * T₁]`**: combines the pointwise `O(1 / t)` Dirichlet decomposition (`CutoffPointwise.lean`), the sharp `O(t ^ (-3 / 4))` diagonal contour shift (`CutoffProfile.lean`), and the subconvex windowed off-diagonal integral bound (`GaussianOffDiagonal.lean`) to approximate `∫ t in (T₁ / 2)..(3 * T₁), gaussianWindow A B G t * ‖ζ(1/2 + it)‖^2` by `∫ t in (T₁ / 2)..(3 * T₁), gaussianWindow A B G t * (log t + 2γ - log(2π))`.
2. **Smooth sandwiching of the dyadic block `[T₁, 2 * T₁]`**: brackets `1_{[T₁, 2 * T₁]}` between inner and outer Gaussian windows `W_-` and `W_+` with transition scale `G = T₁ ^ (1 / 3 + ε)` and width `Δ = G * L₁`, controlling exterior tails via nonnegativity of `‖ζ‖^2` and the coarse `O(T₁ * log T₁)` bound from `hardyLittlewood_ingham_secondMoment`.
3. **Dyadic telescoping from `[T₁, 2 * T₁]` to `[0, T]`**: sums the dyadic differences `E(T / 2 ^ m) - E(T / 2 ^ (m + 1))` down to a compact base interval `[T_base, 2 * T_base]` to obtain `zetaMeanSq T - hardyLittlewoodMain T = O(T ^ (1 / 3 + δ))`.

**Main declarations**

- `RiemannZeta.exists_abs_windowed_zeta_sq_sub_mainDensity_le`: Gaussian-windowed critical-line mean-square asymptotic on `[T₁ / 2, 3 * T₁]`.
- `RiemannZeta.zetaMeanSq_sub_hardyLittlewoodMain_isBigO_one_third_add`: unconditional `O(T ^ (1 / 3 + δ))` bound for `zetaMeanSq T - hardyLittlewoodMain T` for every `δ > 0`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Balasubramanian 1978](https://doi.org/10.1112/plms/s3-36.3.540), *An Improvement on a Theorem of Titchmarsh on the Mean Square of |ζ(12+it)|*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*


### Mellin Contour Shifts and Zeta Pole Regularizations

`PaperLib.NumberTheory.CriticalLineMoments.MellinContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/MellinContour.lean) · 20 public theorems · 3 definitions · 944 lines

This module develops reusable complex-analytic pole regularizations of the Riemann zeta function at $s = 1$, simple- and double-pole Cauchy residue formulas on closed rectangles, holomorphic Mellin inversion for the Gamma function on $\mathrm{Re}(s) = 2$, and vertical contour shifts for $\Gamma(s)\zeta(s)^2 e^{-sL}$ across the poles at $s = 1, 0, -1$.

**Main declarations**

- `RiemannZeta.zetaReg`, `RiemannZeta.zetaMulSubOne`: entire regularizations of $\zeta(s) - (s - 1)^{-1}$ and $(s - 1)\zeta(s)$ across $s = 1$.
- `RiemannZeta.rectInt_congr_on_Icc_of_ne`, `RiemannZeta.rectInt_div_sub_eq`, `RiemannZeta.rectInt_div_sub_sq_eq`: rectangular boundary congruence and Cauchy residue formulas for $F(z) / (z - p)$ and $F(z) / (z - p)^2$.
- `RiemannZeta.exists_rpow_mul_exp_neg_le`, `RiemannZeta.exists_norm_Gamma_mul_zeta_sq_le_on_strip`: polynomial-exponential decay and strip growth bounds for $\Gamma(s)\zeta(s)^2$.
- `RiemannZeta.mellinZetaSqIntegrand`, `RiemannZeta.integral_two_line_zeta_sq_eq_tsum`, `RiemannZeta.integral_two_sub_half_mellinZetaSqIntegrand`, `RiemannZeta.integral_half_sub_neg_half_mellinZetaSqIntegrand`, `RiemannZeta.integral_neg_half_sub_neg_five_fourths_mellinZetaSqIntegrand`: Dirichlet-series Mellin evaluation on $\mathrm{Re}(s) = 2$ and vertical contour shifts across $s = 1, 0, -1$.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*


### Critical-Line Second Moments of the Riemann Zeta Function

`PaperLib.NumberTheory.CriticalLineMoments.Moments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/Moments.lean) · 18 public theorems · 1 definitions · 1,048 lines

This module establishes the two classical analytic-number-theory second-moment theorems for $\zeta(1/2 + it)$ on the critical line (`RiemannZeta.hardyLittlewood_ingham_secondMoment` and `RiemannZeta.kober_atkinson_laplaceSecondMoment`) unconditionally under standard Lean axioms, accompanies them with base-case and hypothesis-sharpness theorems at $\sigma = 2$, and derives the asymptotic consequences for `zetaMeanSq`, `zetaLaplaceSq`, `zetaLaplaceMoment`, and `zetaCutoffLaplace`.

**Main declarations**

- `RiemannZeta.hardyLittlewood_ingham_secondMoment`: Hardy–Littlewood / Ingham asymptotic formula $\int_0^T \lvert \zeta(1/2 + it) \rvert^2\,dt = T \log T + (2\gamma - 1 - \log 2\pi) T + O(T^{1/2}\log T)$.
- `RiemannZeta.kober_atkinson_laplaceSecondMoment`: Kober / Atkinson asymptotic formula $\int_0^\infty \lvert \zeta(1/2 + it) \rvert^2 e^{-\delta t}\,dt = (\gamma - \log(2\pi\delta))/\delta + c_0 + O(\delta\log(1/\delta))$ as $\delta \to 0^+$.
- `RiemannZeta.norm_riemannZeta_two_add_mul_I_le`, `RiemannZeta.integral_norm_riemannZeta_two_sq_le`, `RiemannZeta.laplace_norm_riemannZeta_two_sq_le`, `RiemannZeta.not_hardyLittlewood_secondMoment_at_two`, `RiemannZeta.not_kober_atkinson_at_two`: unconditional ($\sigma = 2$) base-case bounds and hypothesis-sharpness counterexamples under standard Lean axioms.
- `RiemannZeta.koberAtkinsonConst`, `RiemannZeta.zetaMeanSq_isBigO_mul_log`, `RiemannZeta.zetaMeanSq_isEquivalent`, `RiemannZeta.tendsto_zetaMeanSq_atTop`, `RiemannZeta.zetaLaplaceMoment_sub_main_isBigO`, `RiemannZeta.zetaLaplaceMoment_isEquivalent`, `RiemannZeta.zetaCutoffLaplace_sub_atkinsonMain_isBigO`, `RiemannZeta.tendsto_zetaCutoffLaplace_atTop`, `RiemannZeta.two_mul_deriv_zetaCutoffLaplace_sub_log_isBigO_one`, `RiemannZeta.tendsto_two_mul_deriv_zetaCutoffLaplace_sub_log`, `RiemannZeta.deriv_zetaCutoffLaplace_isEquivalent`: asymptotic consequences under standard Lean axioms.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*; [Atkinson 1939](https://doi.org/10.1093/qmath/os-10.1.122), *The mean value of the zeta-function on the critical line*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*


### Off-Diagonal Oscillatory Integral and Double-Sum Estimate

`PaperLib.NumberTheory.CriticalLineMoments.OffDiagonalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/OffDiagonalSum.lean) · 3 public theorems · 1 definitions · 1,187 lines

This module bounds the time-integrated off-diagonal Dirichlet series terms arising in the Gaussian-Mellin second-moment decomposition of $\lvert \zeta(1/2 + it) \rvert^2$:

1. Integration by parts on $\int_{10}^T (n/m)^{it} \Phi(2\pi mn / t)\,dt$ for $1 \le m < n$, exploiting nonnegativity and monotonicity of $t \mapsto \Phi(2\pi mn / t)$ to avoid any logarithmic loss in the cutoff derivative integral.
2. Splitting $1 \le m < n$ into far off-diagonal ($n \ge 2m$) and near-diagonal ($m < n < 2m$) regimes to establish the $O(T^{1/2}\log T)$ double-sum bound and interchange summation with integration over $[10, T]$.

**Main declarations**

- `RiemannZeta.offDiagonalCutoffTerm`: individual off-diagonal $(p.1 < p.2)$ smoothed Dirichlet term at height $t$.
- `RiemannZeta.continuousOn_tsum_offDiagonalCutoffTerm`: continuity of the off-diagonal double sum on $[10, \infty)$.
- `RiemannZeta.exists_norm_integral_tsum_offDiagonalCutoffTerm_le`: $O(T^{1/2}\log T)$ bound on the $[10, T]$ integral of `∑' p, offDiagonalCutoffTerm p t`.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*; [Heath-Brown 1978](https://doi.org/10.1112/s0025579300009414), *The mean value theorem for the Riemann zeta-function*


### Reverse Iteration of Jacob's Ladders and Disconnected Critical-Line Sets

`PaperLib.NumberTheory.CriticalLineMoments.ReverseIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/ReverseIteration.lean) · 26 public theorems · 2 definitions · 1,086 lines

Flags: 1 formalization caveat

This module constructs Moser's reverse-iterated Jacob's ladder sequence $\overset{k}{T}$ (`jacobsLadderRevIter μ k T`), establishes unconditional (under standard Lean axioms) uniqueness, Intermediate Value Theorem existence, strict monotonicity, and continuity, and proves Moser's asymptotic properties:

- Strictly expansive eventual growth $\varphi_1(T) < T$ and $T < \overset{1}{T}$ (using $\gamma < 2/3 < 1$).
- First-order asymptotics $\overset{k}{T} \sim T$ and adjacent-iterate separation $\overset{r+1}{T} - \overset{r}{T} \sim (1 - \gamma) T / \log T \sim (1 - \gamma) \pi(T)$.
- Reverse-image identity $\varphi_1([\overset{k}{T}, \overset{k}{\wideparen{T + U}}]) = [\overset{k-1}{T}, \overset{k-1}{\wideparen{T + U}}]$, component length bound $\overset{k}{\wideparen{T + U}} - \overset{k}{T} = o(T / \log T)$ for $U = o(T / \log T)$, gap distance $\overset{k}{T} - \overset{k-1}{\wideparen{T + U}} \sim (1 - \gamma) \pi(T)$, and strict disjoint ordering of the disconnected union $\bigcup_{r=0}^k [\overset{r}{T}, \overset{r}{\wideparen{T + U}}]$.

**Main declarations**

- `RiemannZeta.jacobsLadderRevStep`, `RiemannZeta.jacobsLadderRevIter`: canonical reverse Jacob's ladder step and $k$-fold iteration under standard Lean axioms.
- `RiemannZeta.jacobsLadderRevStep_eq_of_eq`, `RiemannZeta.exists_jacobsLadderRevStep_of_between`, `RiemannZeta.jacobsLadder_jacobsLadderRevStep_of_eq`, `RiemannZeta.jacobsLadderRevStep_jacobsLadder_of_eq`, `RiemannZeta.strictMonoOn_jacobsLadderRevStep_of_mem`, `RiemannZeta.continuousAt_jacobsLadderRevStep_of_strict`: unconditional uniqueness, IVT existence, inverse laws, monotonicity, and continuity under standard Lean axioms.
- `RiemannZeta.jacobsLadder_lt_id`, `RiemannZeta.id_lt_jacobsLadderRevStep`: eventual strict expansiveness $\varphi_1(T) < T < \overset{1}{T}$.
- `RiemannZeta.exists_jacobsLadderRevIter_threshold`, `RiemannZeta.jacobsLadderRevIter_isEquivalent_id`, `RiemannZeta.jacobsLadderRevIter_segment_length_isLittleO`, `RiemannZeta.jacobsLadderRevIter_gap_isEquivalent_div_log`, `RiemannZeta.jacobsLadderRevIter_gap_isEquivalent_primeCounting`, `RiemannZeta.eventually_jacobsLadderRevIter_disjoint`: Moser's disconnected-set laws.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Moser 2012](https://doi.org/10.1134/s0081543812010178), *Jacob’s ladders, the structure of the Hardy-Littlewood integral and some new class of nonlinear integral equations*; [Moser 2010](https://doi.org/10.1134/s0001434610090142), *Jacob’s ladders and the almost exact asymptotic representation of the Hardy-Littlewood integral*; [Moser 2017](https://doi.org/10.1134/s0081543817030105), *Jacob’s ladders, factorization, and metamorphoses as an appendix to the Riemann functional equation for ζ(s) on the critical line*


### Good's Critical-Line Second-Moment Omega Theorem

`PaperLib.NumberTheory.CriticalLineMoments.SecondMomentOmega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/SecondMomentOmega.lean) · 6 public theorems · 0 definitions · 295 lines

This module proves Good's (1977) $\Omega(T^{1/4})$ lower bound for the critical-line second-moment error term $E(T) = \int_0^T \lvert \zeta(1/2 + it) \rvert^2\,dt - H(T)$ unconditionally under standard Lean axioms, establishes general $\Omega$/little-$o$ and power-exponent terminal properties, and derives quantitative lower-bound consequences.

**Main results**

- `RiemannZeta.good_secondMoment_omega`: Good's (1977) theorem that $E(T) = \int_0^T \lvert \zeta(1/2 + it) \rvert^2\,dt - H(T)$ is not $o(T^{1/4})$ as $T \to \infty$, i.e., $E(T) = \Omega(T^{1/4})$, proved under standard Lean axioms.
- `RiemannZeta.exists_pos_frequently_lt_norm_iff_not_isLittleO`, `RiemannZeta.not_isBigO_rpow_of_not_isLittleO_rpow`, `RiemannZeta.hardyLittlewoodMain_isEquivalent_mul_log`: general $\Omega$-characterization, exponent-terminal criterion, and main-term asymptotic proved under standard Lean axioms.
- `RiemannZeta.exists_pos_frequently_le_abs_zetaMeanSq_sub_hardyLittlewoodMain`, `RiemannZeta.not_zetaMeanSq_sub_hardyLittlewoodMain_isBigO_of_lt_quarter`: quantitative lower-bound and terminal-exponent consequences.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Good 1977](https://doi.org/10.1007/bf01403049), *Ein Ω-Resultat für das quadratische Mittel der Riemannschen Zetafunktion auf der kritischen Linie*; [Ingham 1928](https://doi.org/10.1112/plms/s2-27.1.273), *Mean-Value Theorems in the Theory of the Riemann Zeta-Function*; [Atkinson 1949](https://doi.org/10.1007/bf02395027), *The mean-value of the Riemann zeta function*


### Moser's $\zeta$-Factorization Formulas

`PaperLib.NumberTheory.CriticalLineMoments.ZetaFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CriticalLineMoments/ZetaFactorization.lean) · 10 public theorems · 4 definitions · 958 lines

Flags: 2 formalization caveats

This module formalizes Moser's $\hat{H}$ $\zeta$-factorization operator (`(3.3)`–`(3.6)`), constructing `zetaFactorizationAlphaSeed` ($d(U, T, k; f)$), `zetaFactorizationBetaSeed` ($e(U, T, k)$, independent of $f$), and the forward-iterated points $\alpha_r^k = \varphi_1^{k-r}(d)$ ($0 \le r \le k$) and $\beta_r^k = \varphi_1^{k-r}(e)$ ($1 \le r \le k$) under standard Lean axioms, proving the exact derivative-ratio identity via the Mean Value Theorem on $\varphi_1^k$, and deriving Moser's uniform asymptotic $\zeta$-factorization formula: $$ \prod_{r=1}^k \left\lvert \frac{\zeta(1/2 + i\alpha_r^k)}{\zeta(1/2 + i\beta_r^k)} \right\rvert^2 = \left\{ 1 + O\!\left(\frac{1}{\log T}\right) \right\} \frac{F(U, T; f)}{f(\alpha_0^k)} = \left\{ 1 + O\!\left(\frac{\log\log T}{\log T}\right) \right\} \frac{F(U, T; f)}{f(\alpha_0^k)}. $$

**Main declarations**

- `RiemannZeta.zetaFactorizationBetaSeed`, `RiemannZeta.zetaFactorizationBeta`, `RiemannZeta.zetaFactorizationAlphaSeed`, `RiemannZeta.zetaFactorizationAlpha`: canonical definitions of $e(U, T, k)$, $\beta_r^k$, $d(U, T, k; f)$, and $\alpha_r^k$ in Lean with standard axioms.
- `RiemannZeta.zetaFactorization_exact_of_seeds`: unconditional exact product identity on valid seeds under standard Lean axioms.
- `RiemannZeta.zetaFactorization_uniform`, `RiemannZeta.zetaFactorization_isBigO_logLog_div_log`, `RiemannZeta.zetaFactorization_isEquivalent`: Moser's $\zeta$-factorization formulas uniformly over $1 \le k \le k_0$, $0 < U \le U_0(T) = o(T / \log T)$, and all $f \in \tilde{C}_0[T, T + U]$.

**Sources**: Titchmarsh 1986, *The Theory of the Riemann Zeta-Function*; [Ivić 1985](https://openalex.org/W1561406496), *The Riemann Zeta-Function: Theory and Applications*; [Moser 2017](https://doi.org/10.1134/s0081543817030105), *Jacob’s ladders, factorization, and metamorphoses as an appendix to the Riemann functional equation for ζ(s) on the critical line*; [Moser 2012](https://doi.org/10.1134/s0081543812010178), *Jacob’s ladders, the structure of the Hardy-Littlewood integral and some new class of nonlinear integral equations*; [Moser 2010](https://doi.org/10.1134/s0001434610090142), *Jacob’s ladders and the almost exact asymptotic representation of the Hardy-Littlewood integral*


