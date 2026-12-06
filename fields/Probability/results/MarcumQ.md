# Marcum Q

Area `PaperLib.Probability.MarcumQ` of DeepMind's PaperLib: 3 modules, 34 public theorems, 1 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 21 | Marcum Q-Function |
| `ComplexGaussian` | 5 | Proper Complex Gaussian Detection Tails via Marcum $Q_1$ |
| `Diagonal` | 8 | Diagonal Identities for the First-Order Marcum Q-Function |

### Marcum Q-Function

`PaperLib.Probability.MarcumQ.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarcumQ/Basic.lean) · 21 public theorems · 1 definitions · 404 lines

Flags: 1 formalization caveat

Reusable foundations in Lean with standard Lean axioms for the first-order Marcum $Q$-function $Q_1(a, b)$, defined as the upper-tail probability of a noncentral $\chi^2$ random variable with $2$ degrees of freedom and noncentrality parameter $a^2$ above $b^2$ (and $1$ for $b < 0$): $$ Q_1(a, b) = \begin{cases} 1 - F_{\chi^2_2(a^2)}(b^2), & b \ge 0, \\ 1, & b &lt; 0. \end{cases} $$

**Main declarations**

- `ProbabilityTheory.marcumQ1`: the first-order Marcum $Q$-function $Q_1(a, b)$.
- `ProbabilityTheory.marcumQ1_def`, `ProbabilityTheory.marcumQ1_of_nonneg`, `ProbabilityTheory.marcumQ1_of_neg`, `ProbabilityTheory.marcumQ1_eq_measureReal_Ioi`: defining cases and upper-tail measure representation.
- `ProbabilityTheory.marcumQ1_nonneg`, `ProbabilityTheory.marcumQ1_le_one`: unit-interval bounds $0 \le Q_1(a, b) \le 1$.
- `ProbabilityTheory.marcumQ1_zero_right`, `ProbabilityTheory.marcumQ1_zero_left`: boundary values $Q_1(a, 0) = 1$ and $Q_1(0, b) = \exp(-b^2 / 2)$ for $b \ge 0$.
- `ProbabilityTheory.hasSum_marcumQ1`, `ProbabilityTheory.marcumQ1_eq_tsum`: Poisson–Erlang series representation for $b \ge 0$.
- `ProbabilityTheory.marcumQ1_eq_integral_besselI0_of_nonneg`, `ProbabilityTheory.marcumQ1_eq_integral_besselI0`: modified Bessel integral representation on $(b, \infty)$ for $a \ge 0$ and $b \ge 0$.
- `ProbabilityTheory.continuous_marcumQ1_right`, `ProbabilityTheory.measurable_marcumQ1`, `ProbabilityTheory.measurable_marcumQ1_left`, `ProbabilityTheory.measurable_marcumQ1_right`, `ProbabilityTheory.strictAntiOn_marcumQ1_right`, `ProbabilityTheory.strictMonoOn_marcumQ1_left`: continuity in $b$, joint and marginal measurability, and strict monotonicity in each argument.
- `ProbabilityTheory.marcumQ1_zero_sqrt_two_mul_log_two`, `ProbabilityTheory.exp_neg_sq_div_two_lt_marcumQ1`: concrete evaluation and strict lower bound witnesses.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Brychkov 2008](https://doi.org/10.1201/9781584889571), *Handbook of Special Functions*; [Sun, Baricz & Zhou 2010](https://doi.org/10.1109/tit.2009.2039048), *On the Monotonicity, Log-Concavity, and Tight Bounds of the Generalized Marcum and Nuttall Q-Functions*; [Corazza & Ferrari 2002](https://doi.org/10.1109/tit.2002.804113), *New bounds for the Marcum Q-function*; [Sun & Baricz 2008](https://doi.org/10.1016/j.amc.2008.04.009), *Inequalities for the generalized Marcum Q-function*


### Proper Complex Gaussian Detection Tails via Marcum $Q_1$

`PaperLib.Probability.MarcumQ.ComplexGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarcumQ/ComplexGaussian.lean) · 5 public theorems · 0 definitions · 180 lines

Upper-tail probability identities in Lean with standard Lean axioms for coordinates of proper complex Gaussian random vectors $Z \sim \mathcal{CN}(m, C)$ with positive coordinate variance $\mathrm{Re}(C_{ii}) > 0$, expressing both modulus tails $\mathbb{P}(\|Z_i\| > t)$ and squared-modulus tails $\mathbb{P}(\|Z_i\|^2 > T)$ in terms of `ProbabilityTheory.marcumQ1`.

**Main declarations**

- `ProbabilityTheory.HasLaw.norm_eval_properComplexGaussian_tail`: upper-tail probability $\mathbb{P}(\|Z_i\| > t) = Q_1(\|m_i\| / \sqrt{\mathrm{Re}(C_{ii}) / 2},\, t / \sqrt{\mathrm{Re}(C_{ii}) / 2})$ for $t \ge 0$.
- `ProbabilityTheory.HasLaw.normSq_eval_properComplexGaussian_tail`: squared-modulus tail probability $\mathbb{P}(\|Z_i\|^2 > T) = Q_1(\sqrt{2 \|m_i\|^2 / \mathrm{Re}(C_{ii})},\, \sqrt{2 T / \mathrm{Re}(C_{ii})})$ for $T \ge 0$.
- `ProbabilityTheory.HasLaw.normSq_eval_properComplexGaussian_tail_centered`: centered exponential specialization $\mathbb{P}(\|Z_i\|^2 > T) = \exp(-T / \mathrm{Re}(C_{ii}))$ when $m_i = 0$ and $T \ge 0$.
- `ProbabilityTheory.HasLaw.normSq_eval_properComplexGaussian_tail_lt_of_norm_lt`: strict monotonicity of squared-modulus tail probabilities in the coordinate mean modulus $\|m_i\|$ for $T > 0$ and $\mathrm{Re}(C_{ii}) > 0$.
- `ProbabilityTheory.properComplexGaussian_finTwo_tail_witness`: concrete two-dimensional proper complex Gaussian witness evaluating the tail probability at $Q_1(\sqrt{2}, 1)$ and verifying the strict lower bound $\exp(-1 / 2) < Q_1(\sqrt{2}, 1)$.

**Sources**: [Muirhead 1982](https://doi.org/10.1002/9780470316559), *Aspects of Multivariate Statistical Theory*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Goodman 1963](https://doi.org/10.1214/aoms/1177704250), *Statistical Analysis Based on a Certain Multivariate Complex Gaussian Distribution (An Introduction)*; [Khatri 1965](https://doi.org/10.1214/aoms/1177700274), *Classical Statistical Analysis Based on a Certain Multivariate Complex Gaussian Distribution*; [Sun, Baricz & Zhou 2010](https://doi.org/10.1109/tit.2009.2039048), *On the Monotonicity, Log-Concavity, and Tight Bounds of the Generalized Marcum and Nuttall Q-Functions*


### Diagonal Identities for the First-Order Marcum Q-Function

`PaperLib.Probability.MarcumQ.Diagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/MarcumQ/Diagonal.lean) · 8 public theorems · 0 definitions · 222 lines

Establishes the identification between `ProbabilityTheory.marcumQ 1` and `ProbabilityTheory.marcumQ1`, Brychkov's closed-form identity along the diagonal $a = b \ge 0$, the sharp sign-boundary behavior for $a < 0$, and the Laplace–Bessel tail change-of-variables identity for $Q_1(\sqrt{2u}, \sqrt{2u})$.

**Main declarations**

- `ProbabilityTheory.marcumQ_one_eq_marcumQ1`: exact agreement `marcumQ 1 a b = marcumQ1 a b`.
- `ProbabilityTheory.marcumQ1_self`: Brychkov's diagonal identity $Q_1(a, a) = (\exp(-a^2) I_0(a^2) + 1) / 2$ for $a \ge 0$.
- `ProbabilityTheory.marcumQ1_neg_self`, `ProbabilityTheory.marcumQ1_self_of_neg`, `ProbabilityTheory.marcumQ1_zero_self`: sign-symmetry, negative-half-line, and origin cases.
- `ProbabilityTheory.marcumQ_one_self`: diagonal identity for `ProbabilityTheory.marcumQ 1`.
- `ProbabilityTheory.exp_mul_marcumQ1_sqrt_eq_integral`, `ProbabilityTheory.exp_mul_marcumQ_one_sqrt_eq_integral`: integral identity connecting $e^u Q_1(\sqrt{2u}, \sqrt{2u})$ with $\int_u^\infty I_0(2\sqrt{ut}) e^{-t}\,\mathrm{d}t$.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Temme 1996](https://doi.org/10.1002/9781118032572), *Special Functions*; [Brychkov 2008](https://doi.org/10.1201/9781584889571), *Handbook of Special Functions*; [Sun, Baricz & Zhou 2010](https://doi.org/10.1109/tit.2009.2039048), *On the Monotonicity, Log-Concavity, and Tight Bounds of the Generalized Marcum and Nuttall Q-Functions*; [Baricz 2009](https://doi.org/10.1016/j.jmaa.2009.06.055), *Tight bounds for the generalized Marcum Q-function*


