# Multiple Zeta — NielsenGenerating – ZetaStarOrder

Area `PaperLib.NumberTheory.MultipleZeta` of DeepMind's PaperLib: 96 modules, 2,511 public theorems, 697 definitions. This file is part 2 of 2 (36 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `NielsenGenerating` | 5 | Borwein--Bradley--Broadhurst Generating Function for Repeated-Unit Multiple Zeta Values |
| `NielsenIntegral` | 10 | Nielsen Polylogarithm Integral Representation and Stirling Expansions |
| `NielsenPowerSeries` | 6 | Formal Power-Series Reduction for Repeated-Unit Multiple Zeta Values |
| `OneTwoEval` | 14 | Evaluation of Zhao's Alternating $(1, \overline{2})$-Block Euler Sums |
| `OneTwoRecurrence` | 28 | Recurrence Theory and Positive-Axis Bounds for Alternating $(1, \overline{2})$-Block Sums |
| `OneTwoZeros` | 2 | Vanishing of Alternating $(1, \overline{2})$-Block Generating Polynomials at Negative Cubes |
| `PolylogIdentities` | 19 | Functional Equations and Special Values of Real Polylogarithms |
| `PosetIntegral` | 53 | Labeled Poset Integrals, Shuffle Splitting, and Vertex Peeling |
| `QBinomialDuality` | 4 | Multiple $q$-Binomial Duality and Cyclotomic Specialization |
| `QHarmonicLimit` | 22 | Cyclotomic Limits of Multiple $q$-Harmonic Sums |
| `QHarmonicSum` | 36 | Multiple $q$-Harmonic Sums at Roots of Unity |
| `QMultipleZeta` | 38 | Bradley--Zhao and Schlesinger--Zudilin $q$-Multiple Zeta Values and Duality Indices |
| `RacinetAnalyticPoint` | 7 | Analytic MZV Point in Racinet's Double Shuffle Scheme and Weight Scaling |
| `RacinetDualPolynomial` | 3 | Polynomial Algebra Structure on the Graded Dual $\mathcal{U}(L)^\vee$ |
| `RacinetEulerianIdempotent` | 4 | Eulerian Idempotent and Finite-Dimensional Weight Grading on `FormalMZVZeroAlgebra` |
| `RacinetLieBridge` | 52 | Infinitesimal Commutators, $\mathfrak{dm}_0$ Lie Closure, and Tangent Convolution |
| `RacinetMilnorMoore` | 1 | Graded Cartier–Milnor–Moore Isomorphism for $\mathsf{DM}_0$ |
| `RacinetPillar` | 19 | Racinet's Double Shuffle Action Pillar and Structural Consequences |
| `RacinetStructure` | 18 | Goncharov's Hopf Algebra Construction, $\mathsf{DM}_0$ Group Structure, and Base Cases |
| `RacinetTakeuchiAntipode` | 14 | Connected Weight Grading and Takeuchi's Antipode on $\mathcal{Z}^f_0$ |
| `RacinetTorsorSplitting` | 2 | $\mathsf{DM}_0$-Torsor Transitivity, Even Rational Point, and Splitting of $\mathcal{Z}^f$ |
| `RacinetWeightLift` | 1 | Weight-Homogeneous Exponential Lifts in Racinet's $\mathsf{DM}_0$ Scheme |
| `Regularization` | 19 | Harmonic Regularization Homomorphism, List Evaluation, and Euler's Depth-Two Formula |
| `RegularizedAsymptotics` | 8 | Harmonic Regularization Asymptotics and the Repeated-Unit Generating Series |
| `SeqHarmonicSum` | 25 | General Sequence Multiple Harmonic Sums and Star Sums |
| `ShuffleComparison` | 6 | Ihara--Kaneko--Zagier Regularization Comparison |
| `ShuffleRegularization` | 16 | Convergent Shuffle Relation and Algebraic Shuffle Regularization |
| `SingleTwoLimit` | 3 | Cyclotomic Limits for Single-Two-Rest-One Tuples |
| `SymmetricMultipleZeta` | 33 | Kaneko--Zagier Symmetric Multiple Zeta Values |
| `SymmetricShuffle` | 7 | Kaneko--Zagier Symmetric Shuffle Relation |
| `SymmetricShuffleMap` | 5 | Symmetric Shuffle Map and Hopf-Algebraic Absorption |
| `Trilogarithm` | 12 | Higher-Order Polylogarithms, Landen's Dilogarithm Identity, and Logarithmic Power Integrals |
| `UnifiedDoubleZeta` | 64 | Komori's Unified Double Zeta Function and the $\mathcal{Z}[\pi i]$ Quotient Equivalence |
| `UnifiedZetaValues` | 13 | Special Values of Komori's Unified Double Zeta Function |
| `ZetaStarBijection` | 24 | Constant-Sequence Evaluations, Order Reversal, and Bijection for Infinite MZSVs |
| `ZetaStarOrder` | 13 | Tail Series Formula, Finite-Endpoint Identity, and Convergence for Infinite MZSVs |

### Borwein--Bradley--Broadhurst Generating Function for Repeated-Unit Multiple Zeta Values

`PaperLib.NumberTheory.MultipleZeta.NielsenGenerating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/NielsenGenerating.lean) · 5 public theorems · 3 definitions · 808 lines

This module establishes absolute summability and the Borwein--Bradley--Broadhurst bivariate generating identity for repeated-unit multiple zeta values $\zeta(m + 2, \{1\}^n)$, both in its logarithmic Riemann zeta exponential form and in its Gamma-function ratio form $1 - \Gamma(1 - x)\,\Gamma(1 - y) / \Gamma(1 - (x + y))$ over the complex and real unit domains.

**Main declarations**

- `MultipleZeta.summable_norm_multipleZeta_cons_replicate_one_mul_pow`: absolute summability of the bivariate Borwein--Bradley--Broadhurst generating series for $\|x\| < 1$ and $\|y\| < 1$
- `MultipleZeta.hasSum_multipleZeta_cons_replicate_one_complex`, `MultipleZeta.hasSum_multipleZeta_cons_replicate_one_real`: complex and real generating identities in terms of the logarithmic Riemann zeta exponential series
- `MultipleZeta.hasSum_multipleZeta_cons_replicate_one_gamma`, `MultipleZeta.hasSum_multipleZeta_cons_replicate_one_gamma_real`: complex and real generating identities in terms of $\Gamma(1 - x)\,\Gamma(1 - y) / \Gamma(1 - (x + y))$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Borwein, Bradley, Broadhurst & Lisoněk 1998](https://doi.org/10.37236/1376), *Combinatorial Aspects of Multiple Zeta Values*; [Kölbig 1986](https://doi.org/10.1137/0517086), *Nielsen’s Generalized Polylogarithms*; [Adamchik 1997](https://doi.org/10.1016/s0377-0427(96)00167-7), *On Stirling numbers and Euler sums*


### Nielsen Polylogarithm Integral Representation and Stirling Expansions

`PaperLib.NumberTheory.MultipleZeta.NielsenIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/NielsenIntegral.lean) · 10 public theorems · 1 definitions · 523 lines

This module establishes the Stirling-number bridge between unsigned Stirling numbers of the first kind and repeated-unit multiple harmonic numbers, derives the Stirling power series expansion of the Nielsen generalized polylogarithm $S_{m, p}(z) = \mathrm{Li}_{m + 1, \{1\}^{p - 1}}(z)$ on the closed unit disk $\|z\| \le 1$, proves Bochner integrability and Nielsen's logarithmic integral representation $$S_{m, p}(z) = \frac{1}{(m - 1)!\, p!} \int_0^1 \frac{(-\log t)^{m - 1} (-\log(1 - t z))^p}{t}\, dt,$$ extracts the real-argument specialization for $x \in [-1, 1]$, and records boundary evaluations at $z = \pm 1$ in terms of multiple zeta values, alternating Euler sums, and $\pi^2$.

**Main declarations**

- `Nat.stirlingFirst_eq_factorial_mul_multipleHarmonicUnit`: identity $\genfrac{[}{]}{0pt}{}{j}{p} = (j - 1)!\, H_{j - 1}^{[p - 1]}$ for $j, p \ge 1$
- `MultipleZeta.summable_norm_stirlingFirst_mul_pow_div_factorial_mul_pow`, `MultipleZeta.hasSum_stirlingFirst_mul_pow_div_factorial_mul_pow`: absolute summability and Stirling series representation of $S_{m, p}(z)$ for $m, p \ge 1$ and $\|z\| \le 1$
- `MultipleZeta.integrableOn_nielsenPolylog_integrand`, `MultipleZeta.nielsenPolylog_eq_integral`, `MultipleZeta.nielsenPolylog_eq_integral_ofReal`: Bochner integrability and Nielsen's logarithmic integral formulas for complex $\|z\| \le 1$ and real $x \in [-1, 1]$
- `MultipleZeta.nielsenPolylog_one_eq_multipleZeta`, `MultipleZeta.nielsenPolylog_neg_one_eq_eulerSum`, `MultipleZeta.nielsenPolylog_one_one_one`, `MultipleZeta.nielsenPolylog_one_one_neg_one`: boundary evaluations at $\pm 1$ and explicit dilogarithm witnesses $S_{1, 1}(1) = \pi^2 / 6$ and $S_{1, 1}(-1) = -\pi^2 / 12$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Kölbig 1986](https://doi.org/10.1137/0517086), *Nielsen’s Generalized Polylogarithms*; [Adamchik 1997](https://doi.org/10.1016/s0377-0427(96)00167-7), *On Stirling numbers and Euler sums*; [Kölbig, Mignaco & Remiddi 1970](https://doi.org/10.1007/bf01940890), *On Nielsen's generalized polylogarithms and their numerical calculation*


### Formal Power-Series Reduction for Repeated-Unit Multiple Zeta Values

`PaperLib.NumberTheory.MultipleZeta.NielsenPowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/NielsenPowerSeries.lean) · 6 public theorems · 4 definitions · 913 lines

This module extracts formal bivariate power-series and finite polynomial coefficient expansions from the Borwein--Bradley--Broadhurst generating identity, proving unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that every repeated-unit multiple zeta value $\zeta(m + 2, \{1\}^n)$ lies in the $\mathbb{Q}$-subalgebra generated by $\{\mathrm{Re}\,\zeta(k + 2) : k \in \mathbb{N}\}$ and establishing the weight-$4$ evaluation $\zeta(3, 1) = \pi^4 / 360$.

**Main definitions**

- `PaperLib.MultipleZeta.bbbZetaSeries`: formal bivariate zeta exponent series $S_{\mathrm{BBB}} \in \mathbb{R}\llbracket X_0, X_1 \rrbracket$ with coefficient $-\binom{a + b}{a} \mathrm{Re}\,\zeta(a + b) / (a + b)$ at $X_0^a X_1^b$ for $a, b \ge 1$ and $0$ otherwise.

**Main results**

- `PaperLib.MultipleZeta.coeff_bbbZetaSeries`, `PaperLib.MultipleZeta.constantCoeff_bbbZetaSeries`: coefficient formula and vanishing constant term of `PaperLib.MultipleZeta.bbbZetaSeries`.
- `PaperLib.MultipleZeta.bbb_coeff_eq_sum_exp`, `PaperLib.MultipleZeta.mvPowerSeries_multipleZeta_cons_replicate_one`: finite polynomial expansion and formal bivariate power-series identity $\sum_{m, n \ge 0} \zeta(m + 2, \{1\}^n) X_0^{m+1} X_1^{n+1} = 1 - \exp(S_{\mathrm{BBB}})$.
- `PaperLib.MultipleZeta.multipleZeta_cons_replicate_one_mem_adjoin_riemannZeta`: $\mathbb{Q}$-algebra membership of $\zeta(m + 2, \{1\}^n)$ in single-variable Riemann zeta values.
- `PaperLib.MultipleZeta.multipleZeta_three_one`: explicit weight-$4$ evaluation $\zeta(3, 1) = \pi^4 / 360$.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Borwein, Bradley, Broadhurst & Lisoněk 1998](https://doi.org/10.37236/1376), *Combinatorial Aspects of Multiple Zeta Values*; [Kölbig 1986](https://doi.org/10.1137/0517086), *Nielsen’s Generalized Polylogarithms*; [Zagier 1994](https://doi.org/10.1007/978-3-0348-9112-7_23), *Values of Zeta Functions and Their Applications*


### Evaluation of Zhao's Alternating $(1, \overline{2})$-Block Euler Sums

`PaperLib.NumberTheory.MultipleZeta.OneTwoEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/OneTwoEval.lean) · 14 public theorems · 4 definitions · 1,304 lines

This module completes the analytic proof of Zhao's alternating Euler sum evaluation $$8^{\ell}\,\zeta(\{1, \overline{2}\}_{\ell}) = \zeta(\{3\}_{\ell}) \qquad (\ell \in \mathbb{N})$$ under standard Lean axioms, by identifying the generating series $$G(t) = \sum_{\ell = 0}^{\infty} (8t)^{\ell}\,\zeta(\{1, \overline{2}\}_{\ell})$$ with the repeated-three multiple zeta generating function $$\Phi(t) = \sum_{\ell = 0}^{\infty} \zeta(\{3\}_{\ell})\,t^{\ell} = \prod_{j = 1}^{\infty} \left(1 + \frac{t}{j^{3}}\right).$$

**Main declarations**

- `MultipleZeta.altOneTwoGen`, `MultipleZeta.altOneTwoGen_def`: complex generating series $G(t) = \sum_{\ell = 0}^{\infty} (8t)^{\ell}\,\zeta(\{1, \overline{2}\}_{\ell})$
- `MultipleZeta.altOneTwoGenReal`, `MultipleZeta.altOneTwoGenReal_def`, `MultipleZeta.ofReal_altOneTwoGenReal`, `MultipleZeta.altOneTwoGen_zero`, `MultipleZeta.altOneTwoGenReal_zero`: real restriction and evaluation at the origin
- `MultipleZeta.summable_norm_altOneTwo_mul_pow`: absolute convergence for every $t \in \mathbb{C}$
- `MultipleZeta.tendsto_altOneTwoPoly`, `MultipleZeta.tendsto_altOneTwoPolyReal`: convergence of the finite generating polynomials $S_{k}(t)$ to $G(t)$
- `MultipleZeta.hasFPowerSeriesAt_altOneTwoGen`, `MultipleZeta.differentiable_altOneTwoGen`: Taylor power series at $0$ and entireness of $G$
- `MultipleZeta.altOneTwoGen_neg_cube`: vanishing $G(-m^{3}) = 0$ for every $m \ge 1$
- `MultipleZeta.norm_altOneTwoGen_le_exp_of_norm_le_cube`: order-$1/3$ upper bound $\|G(t)\| \le \exp(5M)$ whenever $8\|t\| \le M^{3}$ ($M \ge 1$)
- `MultipleZeta.altOneTwoGen_eq_cubicZetaGen`: generating-function identity $G(t) = \Phi(t)$
- `MultipleZeta.eight_pow_mul_ascEulerSum_one_neg_two`: coefficient identity $8^{\ell}\,\zeta(\{1, \overline{2}\}_{\ell}) = \zeta(\{3\}_{\ell})$ for all $\ell \in \mathbb{N}$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Zhao 2010](https://doi.org/10.1515/crelle.2010.016), *On a conjecture of Borwein, Bradley and Broadhurst*; [Bailey, Borwein & Plouffe 1997](https://doi.org/10.1090/s0025-5718-97-00856-9), *On the rapid computation of various polylogarithmic constants*; [Borwein, Bradley, Broadhurst & Lisoněk 1998](https://doi.org/10.37236/1376), *Combinatorial Aspects of Multiple Zeta Values*


### Recurrence Theory and Positive-Axis Bounds for Alternating $(1, \overline{2})$-Block Sums

`PaperLib.NumberTheory.MultipleZeta.OneTwoRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/OneTwoRecurrence.lean) · 28 public theorems · 5 definitions · 1,033 lines

This module develops the exact second-order recurrence and positive-axis growth bounds for the finite alternating multiple harmonic sums $H_k(\{1, \overline{2}\}_\ell^{\mathrm{rev}})$ and their generating polynomials $$S_k(t) = \sum_{\ell = 0}^{k} (8t)^\ell H_k(\{1, \overline{2}\}_\ell^{\mathrm{rev}}).$$

**Main declarations**

- `MultipleZeta.multipleHarmonic_cons_succ`: one-step recurrence in the upper bound for `MultipleZeta.multipleHarmonic` on a nonempty index list
- `MultipleZeta.altOneTwoList`, `MultipleZeta.altOneTwoHarmonic`, `MultipleZeta.altOneTwoPolyReal`, `MultipleZeta.altOneTwoPoly`: alternating $(1, \overline{2})$-block index lists, finite partial sums, and generating polynomials
- `MultipleZeta.altOneTwoHarmonic_recurrence`, `MultipleZeta.altOneTwoPolyReal_recurrence`, `MultipleZeta.altOneTwoPoly_recurrence`: exact second-order recurrences
- `MultipleZeta.cubicPartialProd`: partial products $\prod_{j=1}^m (1 + t / j^3)$
- `MultipleZeta.altOneTwoPolyReal_pos_and_ratio`: positivity and invariant ratio bounds $1 + 2t/m^2 \le S_{2m}(t) / S_{2m-1}(t) \le 3 + 2t/m^2$ for all $m \ge 1$ and $t \ge 0$
- `MultipleZeta.altOneTwoPolyReal_even_le_poly_mul_cubicPartialProd`: uniform upper bound $S_{2m}(t) \le (2M^2 + 3M) \prod_{j=1}^m (1 + t / j^3)$ for $m \ge M$ when $(M - 1)^3 \le t \le M^3$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Zhao 2010](https://doi.org/10.1515/crelle.2010.016), *On a conjecture of Borwein, Bradley and Broadhurst*; [Borwein, Bradley, Broadhurst & Lisoněk 1998](https://doi.org/10.37236/1376), *Combinatorial Aspects of Multiple Zeta Values*


### Vanishing of Alternating $(1, \overline{2})$-Block Generating Polynomials at Negative Cubes

`PaperLib.NumberTheory.MultipleZeta.OneTwoZeros` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/OneTwoZeros.lean) · 2 public theorems · 5 definitions · 1,473 lines

This module proves that the finite alternating $(1, \overline{2})$-block generating polynomials $S_k(t)$ converge to $0$ as $k \to \infty$ at every negative cube $t = -m^3$ ($m \ge 1$).

**Main declarations**

- `MultipleZeta.tendsto_altOneTwoPolyReal_neg_cube`: $\lim_{k \to \infty} S_k(-m^3) = 0$ on $\mathbb{R}$ for every $m \ge 1$
- `MultipleZeta.tendsto_altOneTwoPoly_neg_cube`: $\lim_{k \to \infty} S_k(-m^3) = 0$ on $\mathbb{C}$ for every $m \ge 1$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Zhao 2010](https://doi.org/10.1515/crelle.2010.016), *On a conjecture of Borwein, Bradley and Broadhurst*; [Borwein, Bradley, Broadhurst & Lisoněk 1998](https://doi.org/10.37236/1376), *Combinatorial Aspects of Multiple Zeta Values*


### Functional Equations and Special Values of Real Polylogarithms

`PaperLib.NumberTheory.MultipleZeta.PolylogIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/PolylogIdentities.lean) · 19 public theorems · 0 definitions · 844 lines

This module develops higher-order differentiation, special zeta values, the duplication identity, Landen's dilogarithm and trilogarithm functional equations, and negative-axis inversion formulas for the real polylogarithm `MultipleZeta.polylog` and its analytic continuation `Real.boseEinsteinIntegral`:

- termwise differentiation $\frac{d}{dx}\mathrm{Li}_k(x) = \frac{\mathrm{Li}_{k-1}(x)}{x}$ for $k \ge 2$ and $x \in (-1, 1) \setminus \{0\}$, together with the specializations at $k = 3, 4$, the evaluation $\mathrm{Li}_4(1) = \pi^4 / 90$, the Riemann zeta identification $(\mathrm{Li}_k(1) : \mathbb{C}) = \zeta(k)$, and the identity $\mathrm{Li}_2(1)^2 = \frac{5}{2}\mathrm{Li}_4(1)$;
- the duplication identity $\mathrm{Li}_k(z) + \mathrm{Li}_k(-z) = 2^{1-k}\mathrm{Li}_k(z^2)$ and evaluations at $-1$, including $\mathrm{Li}_2(-1) = -\pi^2 / 12$ and $\mathrm{Li}_3(-1) = -\frac{3}{4}\mathrm{Li}_3(1)$;
- Landen's dilogarithm identity $\mathrm{Li}_2(z) + \mathrm{Li}_2(-z/(1-z)) = -\frac{1}{2}(\log(1-z))^2$ for $z \in (-1, 1/2]$;
- Landen's trilogarithm identity on $(0, 1/2]$ and the exact evaluation $\mathrm{Li}_3(1/2) = \frac{7}{8}\mathrm{Li}_3(1) - \frac{1}{2}\mathrm{Li}_2(1)\log 2 + \frac{1}{6}(\log 2)^3$;
- the real Bose--Einstein bridge $\mathrm{Li}_k^{\mathrm{BE}}(x) = \mathrm{Li}_k(x)$ for $k \ge 1$ and $|x| < 1$, integration-by-parts differentiation $\frac{d}{dx}\mathrm{Li}_k^{\mathrm{BE}}(x) = \frac{\mathrm{Li}_{k-1}^{\mathrm{BE}}(x)}{x}$ on $(-\infty, 1) \setminus \{0\}$ for $k \ge 2$, the negative-axis inversion formulas at weights $2$ and $3$, and the evaluation of $\mathrm{Li}_3^{\mathrm{BE}}(-3)$ in terms of $\mathrm{Li}_3(-1/3)$.

**Main declarations**

- `MultipleZeta.hasDerivAt_polylog_of_two_le`, `MultipleZeta.mul_deriv_polylog_of_two_le`, `MultipleZeta.hasDerivAt_polylog_three`, `MultipleZeta.hasDerivAt_polylog_four`: termwise differentiation of $\mathrm{Li}_k$ on $(-1, 1) \setminus \{0\}$ for $k \ge 2$.
- `MultipleZeta.polylog_four_one`, `MultipleZeta.polylog_one_eq_riemannZeta`, `MultipleZeta.polylog_two_one_sq`: evaluations at $z = 1$ and the $\zeta(2)^2 = \frac{5}{2}\zeta(4)$ relation.
- `MultipleZeta.polylog_add_polylog_neg`, `MultipleZeta.polylog_neg_one`, `MultipleZeta.polylog_two_neg_one`, `MultipleZeta.polylog_three_neg_one`: duplication identity and evaluations at $z = -1$.
- `MultipleZeta.polylog_two_landen`: Landen's dilogarithm identity on $(-1, 1/2]$.
- `MultipleZeta.polylog_three_landen`, `MultipleZeta.polylog_three_one_half`: Landen's trilogarithm identity on $(0, 1/2]$ and the exact evaluation of $\mathrm{Li}_3(1/2)$.
- `MultipleZeta.boseEinsteinIntegral_nat_eq_polylog`, `MultipleZeta.hasDerivAt_boseEinsteinIntegral_nat`: real Bose--Einstein bridge and shift-by-one differentiation on $(-\infty, 1) \setminus \{0\}$.
- `MultipleZeta.boseEinsteinIntegral_two_neg_add_inv`, `MultipleZeta.boseEinsteinIntegral_three_neg_sub_inv`, `MultipleZeta.boseEinsteinIntegral_three_neg_three`: negative-axis inversion formulas at weights $2$ and $3$ and the exact evaluation at $-3$.

**Sources**: [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Kölbig 1986](https://doi.org/10.1137/0517086), *Nielsen’s Generalized Polylogarithms*; [Borwein, Bradley, Broadhurst & Lisoněk 2000](https://doi.org/10.1090/s0002-9947-00-02616-7), *Special values of multiple polylogarithms*


### Labeled Poset Integrals, Shuffle Splitting, and Vertex Peeling

`PaperLib.NumberTheory.MultipleZeta.PosetIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/PosetIntegral.lean) · 53 public theorems · 11 definitions · 1,094 lines

Flags: 1 formalization caveat

This module develops Yamamoto-style multiple integrals attached to labeled finite partially ordered sets:

1. Open order polytopes $\Delta_X = \{t : X \to (0, 1) \mid y < x \implies t_x < t_y\}$ (`MultipleZeta.orderPolytope`) and complex-valued labeled poset integrals $\int_{\Delta_X} \prod_{x \in X} \Omega(\delta(x))(t_x)$ (`MultipleZeta.posetIntegral`), including empty and singleton evaluations, invariance under order isomorphisms, integrand congruence, and linearity at a single vertex.
2. Adjoining a relation $a < b$ between incomparable elements (`MultipleZeta.adjoinRel`, `MultipleZeta.adjoinPartialOrder`), preservation of extremal admissibility (`MultipleZeta.IsPosetAdmissible`, `MultipleZeta.IsPosetAdmissible.adjoinPartialOrder`), Lebesgue nullity of coordinate hyperplanes (`MultipleZeta.measure_diag_eq_zero`), and Yamamoto's general poset shuffle splitting identity (`MultipleZeta.posetIntegral_eq_add_adjoinPartialOrder`).
3. Disjoint-sum factorization on $X \oplus Y$ (`MultipleZeta.posetIntegral_sum`) and Fubini vertex-peeling reductions at fresh minimal and maximal `Option X` vertices (`MultipleZeta.optionMinOrder`, `MultipleZeta.posetIntegral_option_min`, `MultipleZeta.optionMaxOrder`, `MultipleZeta.posetIntegral_option_max`).
4. Canonical $(r + 1)$-poset multiple polylogarithm forms (`MultipleZeta.mplPosetForm`) and $3$-poset multiple mixed value forms (`MultipleZeta.mmvPosetForm`), together with unconditional integrability over $\Delta_X$ for all admissible finite posets (`MultipleZeta.integrableOn_mplPosetForm_orderPolytope`, `MultipleZeta.integrableOn_mmvPosetForm_orderPolytope`) and nontrivial antichain/chain witnesses.

**Main declarations**

- `MultipleZeta.orderPolytope`, `MultipleZeta.posetIntegral`: open order polytope $\Delta_X$ and associated complex labeled poset integral.
- `MultipleZeta.posetIntegral_of_isEmpty`, `MultipleZeta.posetIntegral_unique`, `MultipleZeta.posetIntegral_congr_orderIso`, `MultipleZeta.posetIntegral_congr_fun`, `MultipleZeta.posetIntegral_update_add`, `MultipleZeta.posetIntegral_update_const_mul`, `MultipleZeta.posetIntegral_update_sum`: boundary evaluations, order-isomorphism transport, 1-form congruence, and single-vertex linearity.
- `MultipleZeta.adjoinRel`, `MultipleZeta.adjoinPartialOrder`, `MultipleZeta.IsPosetAdmissible`, `MultipleZeta.IsPosetAdmissible.adjoinPartialOrder`, `MultipleZeta.measure_diag_eq_zero`, `MultipleZeta.posetIntegral_eq_add_adjoinPartialOrder`: relation adjoining, admissibility, diagonal measure-zero lemma, and general poset shuffle splitting.
- `MultipleZeta.posetIntegral_sum`, `MultipleZeta.optionMinOrder`, `MultipleZeta.posetIntegral_option_min`, `MultipleZeta.integral_Ioo_natCast_mul_pow`, `MultipleZeta.optionMaxOrder`, `MultipleZeta.posetIntegral_option_max`: disjoint-union product formula and minimal/maximal vertex-peeling Fubini reductions.
- `MultipleZeta.mplPosetForm`, `MultipleZeta.mmvPosetForm`, `MultipleZeta.integrableOn_orderPolytope_of_endpoint_bounds`, `MultipleZeta.integrableOn_mplPosetForm_orderPolytope`, `MultipleZeta.integrableOn_mmvPosetForm_orderPolytope`: canonical MPL and MMV 1-forms, general endpoint-redistribution criterion, and admissible poset integrability theorems.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Kaneko & Yamamoto 2018](https://doi.org/10.1007/s00029-018-0400-8), *A new integral–series identity of multiple zeta values and regularizations*; [Goncharov 1995](https://doi.org/10.1006/aima.1995.1045), *Geometry of Configurations, Polylogarithms, and Motivic Cohomology*; [Goncharov 1998](https://doi.org/10.4310/mrl.1998.v5.n4.a7), *Multiple polylogarithms, cyclotomy and modular complexes*


### Multiple $q$-Binomial Duality and Cyclotomic Specialization

`PaperLib.NumberTheory.MultipleZeta.QBinomialDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/QBinomialDuality.lean) · 4 public theorems · 2 definitions · 566 lines

This module establishes the Hessami Pilehrood--Hessami Pilehrood--Tauraso (HPT) multiple $q$-binomial duality theorem and its cyclotomic specialization at primitive roots of unity, proved unconditionally under standard Lean axioms:

- the HPT $q$-binomial duality identity `MultipleZeta.hpt_qBinom_duality` over an arbitrary field $K$ whenever $[k]_q \ne 0$ for all $1 \le k \le n$, proved via telescoping $q$-binomial sums and lexicographic induction on $(w, n)$;
- the cyclotomic $q$-binomial evaluations `MultipleZeta.qBinom_cyclotomic_sub_one_eq` and `MultipleZeta.qBinom_cyclotomic_sub_one` for primitive $n$-th roots of unity $\zeta$ ($n > 1$) and $0 \le k < n$;
- the cyclotomic duality representation `MultipleZeta.cyclotomicQHarmonic_eq_mixedMono` expressing $z_n(\mathbf{s}; \zeta)$ as a signed mixed-monotone multiple $q$-harmonic sum.

**Main results**

- `MultipleZeta.hpt_qBinom_duality`: the HPT $q$-binomial duality identity over an arbitrary field $K$.
- `MultipleZeta.qBinom_cyclotomic_sub_one_eq`, `MultipleZeta.qBinom_cyclotomic_sub_one`: cyclotomic evaluations of $\binom{n - 1}{k}_\zeta$ for $1 < n$ and $0 \le k < n$.
- `MultipleZeta.cyclotomicQHarmonic_eq_mixedMono`: cyclotomic mixed-monotone duality representation for $z_n(\mathbf{s}; \zeta)$.

**Sources**: [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Pilehrood, Pilehrood & Tauraso 2013](https://doi.org/10.1090/s0002-9947-2013-05980-6), *New properties of multiple harmonic sums modulo p and p-analogues of Leshchiner’s series*; [Hessami Pilehrood & Hessami Pilehrood 2014](https://doi.org/10.1007/s00605-014-0715-2), *On q-analogues of two-one formulas for multiple harmonic sums and multiple zeta star values*; [Bradley 2005](https://doi.org/10.1016/j.disc.2005.06.008), *Duality for finite multiple harmonic q-series*


### Cyclotomic Limits of Multiple $q$-Harmonic Sums

`PaperLib.NumberTheory.MultipleZeta.QHarmonicLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/QHarmonicLimit.lean) · 22 public theorems · 1 definitions · 538 lines

Flags: 1 formalization caveat

Analytic limiting theory of cyclotomic multiple $q$-harmonic sums $z_n(\mathbf{s}; e^{2\pi i / n})$ as $n \to \infty$ over $\mathbb{C}$:

- `MultipleZeta.cyclotomicQHarmonicLimit` $\xi(\mathbf{s})$ and basic API;
- asymptotic scalings $\binom{n + j}{k} \frac{k!}{n^k} \to 1$ and $n (1 - e^{2\pi i / n}) \to -2\pi i$, yielding uniform bounds on $|z_n(\{1\}^r; e^{2\pi i / n})|$ and exact limits for $\{1\}^r$, $\{2\}^r$, and $\{3\}^r$;
- chordal sine lower bound $\bigl|[k]_{e^{2\pi i / n}}\bigr| \ge \frac{2}{\pi} \min(k, n - k)$ ($1 \le k \le n - 1$) and reciprocal upper bounds;
- shared convergence, reflection, and reversal-shift tools for $q$-harmonic sequences;
- concrete depth-$1$ witnesses $\xi([1]) = -\pi i$, $\xi([2]) = \pi^2 / 3$, and $\xi([3]) = 0$.

**Main declarations**

- `MultipleZeta.cyclotomicQHarmonicLimit`, `MultipleZeta.cyclotomicQHarmonicLimit_def`, `MultipleZeta.cyclotomicQHarmonicLimit_eq_of_tendsto`, `MultipleZeta.cyclotomicQHarmonicLimit_nil`: cyclotomic limiting value $\xi(\mathbf{s})$ and API
- `MultipleZeta.tendsto_ringChoose_add_mul_factorial_div_pow`, `MultipleZeta.tendsto_choose_add_mul_factorial_div_pow`, `MultipleZeta.tendsto_natCast_mul_one_sub_exp_root`: asymptotic binomial and root scalings
- `MultipleZeta.norm_cyclotomicQHarmonic_replicate_one_le`, `MultipleZeta.tendsto_cyclotomicQHarmonic_replicate_one`, `MultipleZeta.cyclotomicQHarmonicLimit_replicate_one`, `MultipleZeta.tendsto_cyclotomicQHarmonic_replicate_two`, `MultipleZeta.cyclotomicQHarmonicLimit_replicate_two`, `MultipleZeta.tendsto_cyclotomicQHarmonic_replicate_three`, `MultipleZeta.cyclotomicQHarmonicLimit_replicate_three`: homogeneous bounds and exact limits
- `MultipleZeta.norm_qInt_exp_ge`, `MultipleZeta.inv_norm_qInt_exp_le`, `MultipleZeta.inv_norm_qInt_exp_le_of_le_half`: chordal sine bounds on cyclotomic $q$-integers
- `MultipleZeta.tendsto_zetaRoot_zpow_div_qInt_pow`, `MultipleZeta.qInt_sub_refl_term`, `MultipleZeta.seqHarmonicSum_eq_reverse_shift`: shared convergence and reflection-shift helpers
- `MultipleZeta.cyclotomicQHarmonicLimit_one_witness`, `MultipleZeta.cyclotomicQHarmonicLimit_two_witness`, `MultipleZeta.cyclotomicQHarmonicLimit_three_witness`: concrete depth-$1$ witnesses

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Bachmann, Takeyama & Tasaka 2018](https://doi.org/10.1112/s0010437x18007583), *Cyclotomic analogues of finite multiple zeta values*; [Zhao 2008](https://doi.org/10.1142/s1793042108001146), *Wolstenholme Type Theorem for Multiple Harmonic Sums*; [Zhao 2007](https://doi.org/10.1007/s11139-007-9025-9), *Multiple q-zeta functions and multiple q-polylogarithms*


### Multiple $q$-Harmonic Sums at Roots of Unity

`PaperLib.NumberTheory.MultipleZeta.QHarmonicSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/QHarmonicSum.lean) · 36 public theorems · 4 definitions · 526 lines

This module develops finite multiple $q$-harmonic sums $H_n(\mathbf{s}; \mathbf{t}; q)$ and multiple $q$-harmonic star sums $H_n^\star(\mathbf{s}; \mathbf{t}; q)$ over an arbitrary field $K$, their cyclotomic specializations $z_n(\mathbf{s}; \zeta)$ and $z_n^\star(\mathbf{s}; \zeta)$ at roots of unity, cyclotomic $q$-integer identities, and the exact closed binomial evaluation for homogeneous all-ones tuples $\{1\}^r$:

- algebraic definitions via `MultipleZeta.seqHarmonicSum`, `MultipleZeta.seqHarmonicStarSum`, and `QAnalogue.qInt`, together with boundary, singleton, right-append, monotone-tuple, and field homomorphism APIs;
- cyclotomic $q$-integer identities for primitive $n$-th roots of unity $\zeta$: nonvanishing of $[k]_\zeta$ for $1 \le k < n$, reflection $[n - k]_\zeta = -\zeta^{-k}[k]_\zeta$, and the root products $\prod_{k=1}^{n-1} (1 - \zeta^k) = n$ and $(1 - \zeta)^{n-1} \prod_{k=1}^{n-1} [k]_\zeta = n$;
- generating-polynomial coefficient identity relating $z_n(\{c\}^r; \zeta)$ to coefficients of $\prod_{k=1}^{n-1} ((1 - \zeta^k)^c + \zeta^{k(c-1)} X)$ and the exact formula for $z_n(\{1\}^r; \zeta)$;
- concrete evaluation witnesses at $n = 1$ and $n = 3$ over $\mathbb{C}$.

**Main declarations**

- `MultipleZeta.qHarmonicSum`, `MultipleZeta.qHarmonicStarSum`: multiple $q$-harmonic and $q$-harmonic star sums $H_n(\mathbf{s}; \mathbf{t}; q)$ and $H_n^\star(\mathbf{s}; \mathbf{t}; q)$ over a field $K$
- `MultipleZeta.cyclotomicQHarmonic`, `MultipleZeta.cyclotomicQHarmonicStar`: cyclotomic specializations $z_n(\mathbf{s}; \zeta)$ and $z_n^\star(\mathbf{s}; \zeta)$
- `MultipleZeta.qInt_ne_zero_of_isPrimitiveRoot`, `MultipleZeta.qInt_sub_of_pow_eq_one`, `MultipleZeta.prod_Icc_one_sub_pow_of_isPrimitiveRoot`, `MultipleZeta.prod_Icc_qInt_of_isPrimitiveRoot`: cyclotomic $q$-integer identities
- `MultipleZeta.cyclotomicQHarmonic_replicate_eq_coeff`: generating-polynomial coefficient bridge
- `MultipleZeta.cyclotomicQHarmonic_replicate_one`: closed form for $z_n(\{1\}^r; \zeta)$
- `MultipleZeta.cyclotomicQHarmonic_one_witness`, `MultipleZeta.cyclotomicQHarmonic_three_replicate_one_witness`: concrete witnesses over $\mathbb{C}$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Bachmann, Takeyama & Tasaka 2018](https://doi.org/10.1112/s0010437x18007583), *Cyclotomic analogues of finite multiple zeta values*; [Zhao 2007](https://doi.org/10.1007/s11139-007-9025-9), *Multiple q-zeta functions and multiple q-polylogarithms*; [Bradley 2005](https://doi.org/10.1016/j.disc.2005.06.008), *Duality for finite multiple harmonic q-series*


### Bradley--Zhao and Schlesinger--Zudilin $q$-Multiple Zeta Values and Duality Indices

`PaperLib.NumberTheory.MultipleZeta.QMultipleZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/QMultipleZeta.lean) · 38 public theorems · 9 definitions · 880 lines

Flags: 2 formalization caveats

This module develops two canonical real $q$-analogues of multiple zeta values together with the combinatorial index-duality involutions of Zagier and Zhao:

1. **Admissibility and duality indices**:
- `MultipleZeta.IsAdmissible`: admissibility for classical MZVs and Bradley--Zhao $q$MZVs ($k_i \ge 1$ for all $i$, and $k_1 \ge 2$ when nonempty).
- `MultipleZeta.IsSZAdmissible`: admissibility for Schlesinger--Zudilin $q$MZVs ($k_1 \ge 1$ when nonempty, allowing $k_i = 0$ for $i \ge 2$).
- `MultipleZeta.szDual` ($\mathbf{k}^\dagger$) and `MultipleZeta.mzvDual` ($\mathbf{k}^\vee$): the SZ-dual and MZV-dual indices, block decompositions, anti-homomorphism under concatenation, involutivity, weight preservation $\mathrm{wt}(\mathbf{k}^\vee) = \mathrm{wt}(\mathbf{k})$, and the shift compatibility $(\mathbf{k} - \mathbf{1})^\dagger = \mathbf{k}^\vee - \mathbf{1}$.
2. **Bradley--Zhao and Schlesinger--Zudilin $q$MZVs**:
- `MultipleZeta.bradleyZhaoQMZV`: $\zeta_q^{\mathrm{BZ}}(\mathbf{k}) = \sum_{m_1 > \dots > m_r > 0} \prod_{i=1}^r \frac{q^{m_i (k_i - 1)}}{(1 - q^{m_i})^{k_i}}$.
- `MultipleZeta.schlesingerZudilinQMZV`: $\zeta_q^{\mathrm{SZ}}(\mathbf{k}) = \sum_{m_1 > \dots > m_r > 0} \prod_{i=1}^r \frac{q^{m_i k_i}}{(1 - q^{m_i})^{k_i}}$.
- Absolute summability on $0 < q < 1$, nonnegativity/positivity, and the classical limit $\lim_{q \to 1^-} (1 - q)^{\mathrm{wt}(\mathbf{k})}\,\zeta_q^{\mathrm{BZ}}(\mathbf{k}) = \zeta(\mathbf{k})$.

**Main declarations**

- `MultipleZeta.IsAdmissible`, `MultipleZeta.IsSZAdmissible`
- `MultipleZeta.szDual`, `MultipleZeta.mzvDual`
- `MultipleZeta.szDual_szDual`, `MultipleZeta.mzvDual_mzvDual`, `MultipleZeta.sum_mzvDual`, `MultipleZeta.szDual_map_pred`
- `MultipleZeta.bradleyZhaoTerm`, `MultipleZeta.bradleyZhaoQMZV`, `MultipleZeta.schlesingerZudilinTerm`, `MultipleZeta.schlesingerZudilinQMZV`
- `MultipleZeta.summable_bradleyZhaoTerm`, `MultipleZeta.summable_schlesingerZudilinTerm`, `MultipleZeta.tendsto_bradleyZhaoQMZV_multipleZeta`

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Zhao 2007](https://doi.org/10.1007/s11139-007-9025-9), *Multiple q-zeta functions and multiple q-polylogarithms*; [Bradley 2005](https://doi.org/10.1016/j.disc.2005.06.008), *Duality for finite multiple harmonic q-series*; [Okuda & Takeyama 2007](https://doi.org/10.1007/s11139-007-9053-5), *On relations for the multiple q-zeta values*


### Analytic MZV Point in Racinet's Double Shuffle Scheme and Weight Scaling

`PaperLib.NumberTheory.MultipleZeta.RacinetAnalyticPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetAnalyticPoint.lean) · 7 public theorems · 4 definitions · 758 lines

This module constructs the canonical analytic multiple zeta value generating series $\Phi_{\mathrm{MZV}} \in \mathsf{DM}_{\pi^2 / 6}(\mathbb{R})$ from the regularized shuffle and harmonic homomorphisms (`MultipleZeta.shuffleReg`, `MultipleZeta.harmonicReg`, and the Ihara--Kaneko--Zagier comparison theorem `MultipleZeta.harmonicReg_eq_sum_shuffleReg_mul_replicate_one`), establishes general weight-scaling invariance of Racinet's double shuffle equations, and deduces the existence of a real point in $\mathsf{DM}_1(\mathbb{R})$ (Racinet 2002, §4; Ihara--Kaneko--Zagier 2006, §2--3). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.MultipleZeta.mzvSubalgebraSeries`: the shuffle-regularized MZV generating series in `DoubleShuffleSeries mzvSubalgebra` with coefficient $\zeta^{\mathrm{sh}}(\mathrm{rev}(w))$.
- `PaperLib.MultipleZeta.mzvDoubleShuffleSeries`: the real analytic MZV generating series in `DoubleShuffleSeries ℝ`.

**Main results**

- `PaperLib.MultipleZeta.isInDM_scaleSeries`, `PaperLib.MultipleZeta.isInDMLambda_scaleSeries`, `PaperLib.MultipleZeta.isInDMZero_scaleSeries`: closure of $\mathsf{DM}(R)$, $\mathsf{DM}_\mu(R)$, and $\mathsf{DM}_0(R)$ under weight scaling `scaleSeries t`.
- `PaperLib.MultipleZeta.isInDMLambda_mzvSubalgebraSeries`: membership of `mzvSubalgebraSeries` in $\mathsf{DM}_{\zeta(2)}(\mathcal{Z})$.
- `PaperLib.MultipleZeta.isInDMLambda_mzvDoubleShuffleSeries`: membership of `mzvDoubleShuffleSeries` in $\mathsf{DM}_{\pi^2 / 6}(\mathbb{R})$.
- `PaperLib.MultipleZeta.exists_isInDMLambda_real_one`: existence of a real point $\Phi_1 \in \mathsf{DM}_1(\mathbb{R})$.

**Sources**: [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*


### Polynomial Algebra Structure on the Graded Dual $\mathcal{U}(L)^\vee$

`PaperLib.NumberTheory.MultipleZeta.RacinetDualPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetDualPolynomial.lean) · 3 public theorems · 16 definitions · 931 lines

For any Lie subalgebra `L : LieSubalgebra ℚ IharaLie`, this module proves under standard Lean axioms that the graded dual `GradedDualUEA L` of the universal enveloping algebra of `L` is isomorphic as a commutative $\mathbb{Q}$-algebra to the multivariate polynomial ring `MvPolynomial (LieHomogeneousBasisIdx L) ℚ` over a homogeneous $\mathbb{Q}$-basis of $\bigoplus_{n \ge 1} L_n$.

**Main definitions**

- `PaperLib.MultipleZeta.LieHomogeneousBasisIdx`: homogeneous basis index type $\Sigma_{n \ge 0} \mathrm{Fin}(\dim_{\mathbb{Q}} L_n)$ for a Lie subalgebra `L ≤ IharaLie`.
- `PaperLib.MultipleZeta.gradedDualUEAMvPolyEquiv`: $\mathbb{Q}$-algebra isomorphism `GradedDualUEA L ≃ₐ[ℚ] MvPolynomial (LieHomogeneousBasisIdx L) ℚ`.

**Main results**

- `PaperLib.MultipleZeta.lieWeight_zero_eq_bot`: vanishing of `lieWeight L 0`.
- `PaperLib.MultipleZeta.one_le_weight_of_lieHomogeneousBasisIdx`: positivity of the weight component on `LieHomogeneousBasisIdx L`.
- `PaperLib.MultipleZeta.eval_zero_gradedDualUEAMvPolyEquiv`: compatibility of `gradedDualUEAMvPolyEquiv L` with the counit `GradedDualUEA.counit L` and evaluation at `0`.
- `\label{def:mz_racinet_dual_poly_idx}`: `PaperLib.MultipleZeta.LieHomogeneousBasisIdx`, `PaperLib.MultipleZeta.lieWeight_zero_eq_bot`, `PaperLib.MultipleZeta.one_le_weight_of_lieHomogeneousBasisIdx`.
- `\label{thm:mz_racinet_dual_poly_equiv}`: `PaperLib.MultipleZeta.gradedDualUEAMvPolyEquiv`, `PaperLib.MultipleZeta.eval_zero_gradedDualUEAMvPolyEquiv`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*


### Eulerian Idempotent and Finite-Dimensional Weight Grading on `FormalMZVZeroAlgebra`

`PaperLib.NumberTheory.MultipleZeta.RacinetEulerianIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetEulerianIdempotent.lean) · 4 public theorems · 7 definitions · 1,112 lines

Assuming universal closure of $\mathsf{DM}_0$ under the Ihara product `hmul : IsInDMZero (iharaMul univLeftSeries univRightSeries)`, this module constructs the first Eulerian idempotent on the connected graded Hopf algebra `FormalMZVZeroAlgebra` $= \mathcal{Z}^f / (\zeta^f(2))$:

1. **Truncated logarithm and exponential polynomial identities** (`expPoly_comp_logPoly_coeff`, `logPoly_add_mul_coeff`): derivative proofs in `Polynomial ℚ` and `Polynomial (Polynomial ℚ)` showing $\exp_n(\log_n(X)) \equiv 1 + X \pmod{X^{n+1}}$ and $\log_n(X + Y + XY) \equiv \log_n(X) + \log_n(Y) \pmod{\deg > n}$.
2. **Eulerian idempotent** (`eulerianIdemp`): $e_1 = \log^*(\mathrm{id}) = \sum_{k \ge 1} \frac{(-1)^{k-1}}{k} I^{*k}$, proved to preserve weight (`eulerianIdemp_mem_weight`), act as a derivation at `goncharovCounit` (`eulerianIdemp_mul`), and satisfy $\exp^*(e_1) = \mathrm{id}$ (`exp_eulerianIdemp_eq_id`).
3. **Weightwise finite-dimensionality** (`finite_formalMZVZeroWeight`): every weight slice `formalMZVZeroWeight n` is finite-dimensional over $\mathbb{Q}$.

**Main declarations**

- `PaperLib.MultipleZeta.eulerianIdemp`
- `PaperLib.MultipleZeta.eulerianIdemp_mem_weight`
- `PaperLib.MultipleZeta.eulerianIdemp_mul`
- `PaperLib.MultipleZeta.exp_eulerianIdemp_eq_id`
- `PaperLib.MultipleZeta.finite_formalMZVZeroWeight`

**Sources**: [Patras 1993](https://doi.org/10.5802/aif.1366), *La décomposition en poids des algèbres de Hopf*; [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*


### Infinitesimal Commutators, $\mathfrak{dm}_0$ Lie Closure, and Tangent Convolution

`PaperLib.NumberTheory.MultipleZeta.RacinetLieBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetLieBridge.lean) · 52 public theorems · 15 definitions · 1,170 lines

This module constructs the four-dimensional commutative $\mathbb{Q}$-algebra `DualPair` $\cong \mathbb{Q}[\varepsilon_1, \varepsilon_2] / (\varepsilon_1^2, \varepsilon_2^2)$ and derives two structural theorems unconditionally under standard Lean axioms from $\circledast$- closure of Racinet's $\mathsf{DM}_0$:

1. **Lie-algebra closure of $\mathfrak{dm}_0$ (`dm0Submodule_lie_mem_of_closed`)**: For every nonzero square-zero element $e \in \mathrm{DualPair}$ and $f \in \mathrm{IharaLie}$, the tangent series $1 + e f$ lies in $\mathsf{DM}_0(\mathrm{DualPair})$ if and only if $f \in \mathfrak{dm}_0$ (`isInDMZero_expEps_iff`). Computing the group commutator in `DualPair` yields $((1 + \varepsilon_2 g) \circledast (1 + \varepsilon_1 f))^{\circledast -1} \circledast ((1 + \varepsilon_1 f) \circledast (1 + \varepsilon_2 g)) = 1 + \varepsilon_1 \varepsilon_2 \{f, g\}$ (`iharaMul_expEps_commutator`). Combining this with Takeuchi's antipode (`isInDMZero_iharaInv_of_closed`) establishes closure of `dm0Submodule` under the Ihara Lie bracket (Racinet 2002, Theorem II and §3.3).
2. **Tangent functionals and convolution formula (`dm0TangentFunctional`, `dm0TangentFunctional_mul`, `dm0TangentFunctional_convMul`)**: Every $f \in \mathfrak{dm}_0$ defines a linear functional $\xi_f : \mathcal{Z}^f_0 \to_{\mathbb{Q}} \mathbb{Q}$ which is a derivation at `goncharovCounit` and satisfies $(\xi_f *_{\mathrm{conv}} \xi_g)(\zeta^f_0(w)) = (f g + D_f(g) \mid w)$ under Goncharov's coproduct.

**Main definitions**

- `PaperLib.MultipleZeta.DualPair`: the commutative $\mathbb{Q}$-algebra $\mathbb{Q}[\varepsilon_1, \varepsilon_2] / (\varepsilon_1^2, \varepsilon_2^2)$.
- `PaperLib.MultipleZeta.expEps`: tangent-point series $1 + e \cdot f$ in `DoubleShuffleSeries DualPair`.
- `PaperLib.MultipleZeta.dm0TangentFunctional`: tangent functional $\xi_f : \mathcal{Z}^f_0 \to_{\mathbb{Q}} \mathbb{Q}$ attached to $f \in \mathfrak{dm}_0$.

**Main results**

- `PaperLib.MultipleZeta.isInDMZero_expEps_iff`: tangent-point characterization of $\mathfrak{dm}_0$.
- `PaperLib.MultipleZeta.iharaMul_expEps_eps1_eps2`, `PaperLib.MultipleZeta.iharaMul_expEps_commutator`: infinitesimal Ihara product and commutator identities in `DualPair`.
- `PaperLib.MultipleZeta.dm0Submodule_lie_mem_of_closed`: closure of `dm0Submodule` under the Ihara Lie bracket from $\circledast$-closure.
- `PaperLib.MultipleZeta.dm0TangentFunctional_mul`, `PaperLib.MultipleZeta.dm0TangentFunctional_convMul`: derivation and convolution identities for tangent functionals.

**Sources**: [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*; [Cartier 2007](https://doi.org/10.1007/978-3-540-30308-4_12), *A Primer of Hopf Algebras*


### Graded Cartier–Milnor–Moore Isomorphism for $\mathsf{DM}_0$

`PaperLib.NumberTheory.MultipleZeta.RacinetMilnorMoore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetMilnorMoore.lean) · 1 public theorems · 9 definitions · 1,492 lines

Assuming universal closure of $\mathsf{DM}_0$ under the Ihara product `hmul : IsInDMZero (iharaMul univLeftSeries univRightSeries)`, this module establishes the graded Cartier–Milnor–Moore isomorphism between the affine coordinate ring `FormalMZVZeroAlgebra` $= \mathcal{Z}^f / (\zeta^f(2))$ and the graded dual `GradedDualUEA L` $= \mathcal{U}(L)^\vee$ of the universal enveloping algebra of any Lie subalgebra `L : LieSubalgebra ℚ IharaLie` with underlying submodule `dm0Submodule`:

1. **Enveloping pairing** (`ueaDualHom`, `ueaDualHom_injective`, `ueaWeightPairing`, `ueaWeightPairing_injective`, `ueaWeightPairing_surjective`): the Lie morphism from `L` to the convolution algebra of linear functionals on `FormalMZVZeroAlgebra` lifts to an injective `ℚ`-algebra homomorphism $\mathcal{U}(L) \to \mathrm{Hom}_{\mathbb{Q}}(\mathcal{Z}^f_0, \mathbb{Q})$, whose restriction to weight $n$ is a linear isomorphism $\mathcal{U}(L)_n \xrightarrow{\sim} (\mathcal{Z}^f_{0,n})^*$ via PBW filtration induction and the Eulerian idempotent `eulerianIdemp`.
2. **Cartier–Milnor–Moore algebra isomorphism** (`formalMZVZeroAlgEquivGradedDualUEA`): transposing the weight-$n$ pairing on finite-dimensional weight pieces yields a graded $\mathbb{Q}$-algebra isomorphism `FormalMZVZeroAlgebra ≃ₐ[ℚ] GradedDualUEA L`.

**Main declarations**

- `PaperLib.MultipleZeta.formalMZVZeroAlgEquivGradedDualUEA`
- `PaperLib.MultipleZeta.formalMZVZeroAlgEquivGradedDualUEA_apply_word_weight`

**Sources**: [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*


### Racinet's Double Shuffle Action Pillar and Structural Consequences

`PaperLib.NumberTheory.MultipleZeta.RacinetPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetPillar.lean) · 19 public theorems · 9 definitions · 1,335 lines

Flags: **1 megatheorem** (stated, not proved) · 19 results depend on megatheorems

This module isolates a single atomic peer-reviewed pillar of Racinet (*Doubles mélanges des polylogarithmes multiples aux racines de l'unité*, *Publ. Math. IHÉS* **95** (2002), 185–231, DOI: `10.1007/s102400200004`, Theorem I and §3.2):

- `PaperLib.MultipleZeta.isInDM_iharaMul_of_isInDMZero`: for every commutative $\mathbb{Q}$-algebra $R$, left Ihara multiplication by $G \in \mathsf{DM}_0(R)$ preserves Racinet's double shuffle scheme $\mathsf{DM}(R)$.

**Megatheorems (literature results taken as axioms)**

- `isInDM_iharaMul_of_isInDMZero` — Racinet's $\mathsf{DM}_0$ Action Theorem [Racinet 2002]

**Main definitions**

- `PaperLib.MultipleZeta.groupDoubleShuffleZeroSet`: Mathlib `Group` structure on `DoubleShuffleZeroSet R` under `iharaMul` and `iharaInv`.
- `PaperLib.MultipleZeta.dm0Lie`: Racinet's linearized double shuffle Lie subalgebra $\mathfrak{dm}_0 \le \mathrm{IharaLie}$.
- `PaperLib.MultipleZeta.goncharovComul`, `PaperLib.MultipleZeta.goncharovAntipode`, `PaperLib.MultipleZeta.goncharovCoalgebra`, `PaperLib.MultipleZeta.goncharovBialgebra`, `PaperLib.MultipleZeta.goncharovHopfAlgebra`: Goncharov's weight-graded commutative Hopf algebra on `FormalMZVZeroAlgebra`.
- `PaperLib.MultipleZeta.dm0GenThree`: explicit nonzero weight-$3$ Lie polynomial $[x, [x, y]] - [y, [x, y]] \in \mathfrak{dm}_0$.

**Main results**

- `PaperLib.MultipleZeta.isInDM_iharaMul_of_isInDMZero`: left $\mathsf{DM}_0$-action preserves $\mathsf{DM}$.
- `PaperLib.MultipleZeta.isInDMZero_iharaMul_and_iharaInv`, `PaperLib.MultipleZeta.isInDMZero_iharaMul`, `PaperLib.MultipleZeta.isInDMZero_iharaInv`.
- `PaperLib.MultipleZeta.dm0Submodule_lie_mem`, `PaperLib.MultipleZeta.mem_dm0Lie_iff`.
- `PaperLib.MultipleZeta.exists_formalMZVAlgebra_algEquiv_polyTensorUEADual`, `PaperLib.MultipleZeta.exists_formalMZVAlgebra_algEquiv_polyTensorDM0Dual`.
- `PaperLib.MultipleZeta.goncharovComul_apply_quot_ofWord`, `PaperLib.MultipleZeta.goncharovAntipode_apply_quot_ofWord`, `PaperLib.MultipleZeta.goncharovComul_mem_tensorWeight`, `PaperLib.MultipleZeta.exists_formalMZVAlgebra_algEquiv_mvPolynomial`, `PaperLib.MultipleZeta.nonempty_doubleShuffleLambdaSet`.
- `PaperLib.MultipleZeta.isInDMZero_iharaMul_base`, `PaperLib.MultipleZeta.dm0GenThree_spec`, `PaperLib.MultipleZeta.dm0Submodule_lie_mem_of_le_two`, `PaperLib.MultipleZeta.exists_nontrivial_dmZero_iharaMul_iharaInv`, `PaperLib.MultipleZeta.exists_ne_zero_not_isInDMLambda_iharaMul`, `PaperLib.MultipleZeta.bracket_ofWord_xy_dm0GenThree_not_mem_dm0Submodule`, `PaperLib.MultipleZeta.not_exists_formalMZVAlgebra_algEquiv_polyTensorUEADual_bot`.
- Corresponds 1-to-1 (`\label{sec:mz_racinet_pillar}`):
- `\label{thm:mz_racinet_pillar_dm0_action}`: `PaperLib.MultipleZeta.isInDM_iharaMul_of_isInDMZero`.
- `\label{thm:mz_racinet_pillar_dm0_closure}`: `PaperLib.MultipleZeta.isInDMZero_iharaMul_and_iharaInv`, `PaperLib.MultipleZeta.isInDMZero_iharaMul`, `PaperLib.MultipleZeta.isInDMZero_iharaInv`, `PaperLib.MultipleZeta.groupDoubleShuffleZeroSet`.
- `\label{thm:mz_racinet_pillar_dm0_lie}`: `PaperLib.MultipleZeta.dm0Submodule_lie_mem`, `PaperLib.MultipleZeta.dm0Lie`, `PaperLib.MultipleZeta.mem_dm0Lie_iff`.
- `\label{thm:mz_racinet_pillar_splitting}`: `PaperLib.MultipleZeta.exists_formalMZVAlgebra_algEquiv_polyTensorUEADual`, `PaperLib.MultipleZeta.exists_formalMZVAlgebra_algEquiv_polyTensorDM0Dual`.
- `\label{cor:mz_racinet_pillar_consequences}`: `PaperLib.MultipleZeta.goncharovComul`, `PaperLib.MultipleZeta.goncharovComul_apply_quot_ofWord`, `PaperLib.MultipleZeta.goncharovAntipode`, `PaperLib.MultipleZeta.goncharovAntipode_apply_quot_ofWord`, `PaperLib.MultipleZeta.goncharovCoalgebra`, `PaperLib.MultipleZeta.goncharovBialgebra`, `PaperLib.MultipleZeta.goncharovHopfAlgebra`, `PaperLib.MultipleZeta.goncharovComul_mem_tensorWeight`, `PaperLib.MultipleZeta.exists_formalMZVAlgebra_algEquiv_mvPolynomial`, `PaperLib.MultipleZeta.nonempty_doubleShuffleLambdaSet`.
- `\label{prop:mz_racinet_pillar_witnesses}`: `PaperLib.MultipleZeta.dm0GenThree`, `PaperLib.MultipleZeta.isInDMZero_iharaMul_base`, `PaperLib.MultipleZeta.dm0GenThree_spec`, `PaperLib.MultipleZeta.dm0Submodule_lie_mem_of_le_two`, `PaperLib.MultipleZeta.exists_nontrivial_dmZero_iharaMul_iharaInv`, `PaperLib.MultipleZeta.exists_ne_zero_not_isInDMLambda_iharaMul`, `PaperLib.MultipleZeta.bracket_ofWord_xy_dm0GenThree_not_mem_dm0Submodule`, `PaperLib.MultipleZeta.not_exists_formalMZVAlgebra_algEquiv_polyTensorUEADual_bot`.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Goncharov 1995](https://doi.org/10.1006/aima.1995.1045), *Geometry of Configurations, Polylogarithms, and Motivic Cohomology*


### Goncharov's Hopf Algebra Construction, $\mathsf{DM}_0$ Group Structure, and Base Cases

`PaperLib.NumberTheory.MultipleZeta.RacinetStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetStructure.lean) · 18 public theorems · 14 definitions · 745 lines

Derivations under standard Lean axioms for Racinet's double shuffle affine scheme $\mathsf{DM}_0$, the linearized double shuffle space $\mathfrak{dm}_0$, nonemptiness of $\mathsf{DM}_\mu(R)$, and Goncharov's weight-graded Hopf algebra structure on $\mathcal{Z}^f / (\zeta^f(2))$ (Racinet 2002, *Publ. Math. IHÉS* 95; Burgos Gil–Fresán, Proposition 3.418):

- **Group structure on $\mathsf{DM}_0(R)$ from Ihara closure**: `groupDoubleShuffleZeroSetOfClosed` equips `DoubleShuffleZeroSet R` with a genuine Mathlib `Group` structure under `iharaMul` $\circledast$ and `iharaInv` whenever `IsInDMZero` is closed under `iharaMul` and `iharaInv`.
- **Goncharov's weight-graded Hopf algebra on $\mathcal{Z}^f / (\zeta^f(2))$**:
- `goncharovCounit` (unconditional counit corresponding to $1 \in \mathsf{DM}_0(\mathbb{Q})$).
- `goncharovComulOfClosed`, `goncharovAntipodeOfClosed`, `goncharovCoalgebraOfClosed`, `goncharovBialgebraOfClosed`, `goncharovHopfAlgebraOfClosed`, and `goncharovComulOfClosed_mem_tensorWeight`: complete derivation of Goncharov's weight-graded commutative `HopfAlgebra ℚ` structure on `FormalMZVZeroAlgebra` from closure of universal $\mathsf{DM}_0$ series under `iharaMul` and `iharaInv`.
- `nonempty_doubleShuffleLambdaSet_of_algEquiv`: nonemptiness of $\mathsf{DM}_\mu(R)$ for every commutative $\mathbb{Q}$-algebra $R$ and $\mu \in R$ from an algebra isomorphism $\mathcal{Z}^f \simeqₐ[\mathbb{Q}] \mathbb{Q}[X] \otimes_{\mathbb{Q}} \mathcal{U}(L)^\vee$ sending $\zeta^f(2) \mapsto X \otimes 1$.
- **Unconditional base cases and sharpness counterexamples**:
- `iharaMul_one_mem_dmZero`: $1 \circledast 1 = 1 \in \mathsf{DM}_0(R)$ and $1^{\circledast -1} = 1 \in \mathsf{DM}_0(R)$.
- `dm0Weight_zero_one_two_eq_bot`: $\mathfrak{dm}_0$ vanishes in weights $0, 1, 2$.
- `iharaMul_coeff_x_y_of_isInDMLambda` and `not_isInDMLambda_iharaMul_of_ne_zero`: additivity of the $(x y)$-coefficient under $\circledast$ and failure of closure on $\mathsf{DM}_\mu(R)$ for $\mu \ne 0$.

**Main definitions**

- `PaperLib.MultipleZeta.groupDoubleShuffleZeroSetOfClosed`: conditional `Group` structure on `DoubleShuffleZeroSet R` under `iharaMul` and `iharaInv`.
- `PaperLib.MultipleZeta.formalMZVZeroTensorWeight`: weight-$n$ tensor-product subspace of `FormalMZVZeroAlgebra ⊗[ℚ] FormalMZVZeroAlgebra`.
- `PaperLib.MultipleZeta.univLeftSeries`, `PaperLib.MultipleZeta.univRightSeries`: left and right universal generating series.
- `PaperLib.MultipleZeta.goncharovCounit`, `PaperLib.MultipleZeta.goncharovComulOfClosed`, `PaperLib.MultipleZeta.goncharovAntipodeOfClosed`: Goncharov's counit, coproduct, and antipode.
- `PaperLib.MultipleZeta.goncharovCoalgebraOfClosed`, `PaperLib.MultipleZeta.goncharovBialgebraOfClosed`, `PaperLib.MultipleZeta.goncharovHopfAlgebraOfClosed`: `Coalgebra ℚ`, `Bialgebra ℚ`, and `HopfAlgebra ℚ` structures on `FormalMZVZeroAlgebra`.

**Main results**

- `PaperLib.MultipleZeta.goncharovComulOfClosed_coassoc`, `PaperLib.MultipleZeta.goncharovComulOfClosed_rTensor_counit`, `PaperLib.MultipleZeta.goncharovComulOfClosed_lTensor_counit`, `PaperLib.MultipleZeta.goncharovAntipodeOfClosed_rTensor_comul`, `PaperLib.MultipleZeta.goncharovAntipodeOfClosed_lTensor_comul`: Hopf algebra axioms for Goncharov's coproduct and antipode.
- `PaperLib.MultipleZeta.goncharovComulOfClosed_mem_tensorWeight`: weight-grading compatibility of Goncharov's coproduct.
- `PaperLib.MultipleZeta.nonempty_doubleShuffleLambdaSet_of_algEquiv`: nonemptiness of `DoubleShuffleLambdaSet R μ` from a tensor-polynomial decomposition of `FormalMZVAlgebra`.
- `PaperLib.MultipleZeta.iharaMul_one_mem_dmZero`, `PaperLib.MultipleZeta.dm0Weight_zero_one_two_eq_bot`, `PaperLib.MultipleZeta.iharaMul_coeff_x_y_of_isInDMLambda`, `PaperLib.MultipleZeta.not_isInDMLambda_iharaMul_of_ne_zero`: unconditional base cases and $\mu = 0$ sharpness counterexamples.
- `\label{prop:mz_racinet_base_and_sharpness}`: `PaperLib.MultipleZeta.iharaMul_one_mem_dmZero`, `PaperLib.MultipleZeta.dm0Weight_zero_one_two_eq_bot`, `PaperLib.MultipleZeta.iharaMul_coeff_x_y_of_isInDMLambda`, `PaperLib.MultipleZeta.not_isInDMLambda_iharaMul_of_ne_zero`.
- `\label{def:mz_racinet_yoneda_maps}`: `PaperLib.MultipleZeta.formalMZVZeroTensorWeight`, `PaperLib.MultipleZeta.univLeftSeries`, `PaperLib.MultipleZeta.univRightSeries`, `PaperLib.MultipleZeta.goncharovCounit`, `PaperLib.MultipleZeta.goncharovComulOfClosed`, `PaperLib.MultipleZeta.goncharovAntipodeOfClosed`.
- `\label{cor:mz_racinet_goncharov_hopf}`: `PaperLib.MultipleZeta.groupDoubleShuffleZeroSetOfClosed`, `PaperLib.MultipleZeta.goncharovCoalgebraOfClosed`, `PaperLib.MultipleZeta.goncharovBialgebraOfClosed`, `PaperLib.MultipleZeta.goncharovHopfAlgebraOfClosed`, `PaperLib.MultipleZeta.goncharovComulOfClosed_mem_tensorWeight`, `PaperLib.MultipleZeta.nonempty_doubleShuffleLambdaSet_of_algEquiv`.

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*; [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*


### Connected Weight Grading and Takeuchi's Antipode on $\mathcal{Z}^f_0$

`PaperLib.NumberTheory.MultipleZeta.RacinetTakeuchiAntipode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetTakeuchiAntipode.lean) · 14 public theorems · 9 definitions · 713 lines

This module proves unconditionally under standard Lean axioms that universal closure of Racinet's $\mathsf{DM}_0$ under the Ihara product $\circledast$ implies closure of $\mathsf{DM}_0(R)$ under Ihara inversion $(-)^{\circledast -1}$ for every commutative $\mathbb{Q}$-algebra $R$:

1. **Connected weight grading of `FormalMZVZeroAlgebra`**: `formalMZVZeroWeight 0` consists of rational scalar multiples of `1`, `goncharovCounit` vanishes on all positive weights, and the reduced Goncharov coproduct $\Delta(x) - x \otimes 1$ (resp. $\Delta(x) - 1 \otimes x$) on weight $n$ has left (resp. right) tensor factor in weights strictly less than $n$.
2. **Takeuchi's antipode lemma (`isInDMZero_iharaInv_of_univ_closed`, `isInDMZero_iharaInv_of_closed`)**: By weight recursion we construct left and right convolution inverses $S_L, S_R$ to the identity endomorphism in the convolution ring `WithConv (FormalMZVZeroAlgebra →ₗ[ℚ] FormalMZVZeroAlgebra)`. Associativity forces $S_L = S_R$, yielding a `HopfAlgebra ℚ` structure on `FormalMZVZeroAlgebra`. Mathlib's `HopfAlgebra.antipodeAlgHom` upgrades the antipode to a $\mathbb{Q}$-algebra endomorphism whose corepresented series is precisely `iharaInv univFormalMZVZeroSeries`. Base change along `dmZeroEquivAlgHom` then gives closure of `IsInDMZero` under `iharaInv` over every commutative $\mathbb{Q}$-algebra $R$.

**Main definitions**

- `PaperLib.MultipleZeta.formalMZVZeroWeightProjSub`: weight-$n$ projection onto the submodule `formalMZVZeroWeight n`.
- `PaperLib.MultipleZeta.formalMZVZeroWeightProj`: weight-$n$ projection endomorphism on `FormalMZVZeroAlgebra`.
- `PaperLib.MultipleZeta.formalMZVZeroWeightLt`: submodule spanned by weights strictly below `n`.

**Main results**

- `PaperLib.MultipleZeta.formalMZVZeroWeight_zero_eq_algebraMap`, `PaperLib.MultipleZeta.goncharovCounit_eq_zero_of_mem_weight_pos`, `PaperLib.MultipleZeta.formalMZVZeroWeightProj_zero`: connectedness of `FormalMZVZeroAlgebra`.
- `PaperLib.MultipleZeta.goncharovComulOfClosed_sub_tmul_one_mem`, `PaperLib.MultipleZeta.goncharovComulOfClosed_sub_one_tmul_mem`: strict weight drop for the reduced Goncharov coproduct.
- `PaperLib.MultipleZeta.isInDMZero_iharaInv_of_univ_closed`, `PaperLib.MultipleZeta.isInDMZero_iharaInv_of_closed`: closure of $\mathsf{DM}_0$ under `iharaInv` from universal $\circledast$-closure.

**Sources**: [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*; [Cartier 2007](https://doi.org/10.1007/978-3-540-30308-4_12), *A Primer of Hopf Algebras*; [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*


### $\mathsf{DM}_0$-Torsor Transitivity, Even Rational Point, and Splitting of $\mathcal{Z}^f$

`PaperLib.NumberTheory.MultipleZeta.RacinetTorsorSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetTorsorSplitting.lean) · 2 public theorems · 0 definitions · 1,394 lines

Assuming the single published action theorem that left Ihara multiplication by $\mathsf{DM}_0(R)$ preserves $\mathsf{DM}(R)$ for every commutative $\mathbb{Q}$-algebra $R$, this module proves:

1. **Torsor transitivity (`exists_dmZero_iharaMul_eq`)**: any two elements $H_1, H_2 \in \mathsf{DM}_\mu(R)$ differ by left Ihara action of some $G \in \mathsf{DM}_0(R)$, constructed weight-by-weight from `exists_dmZero_weight_lift`.
2. **Even rational point (`exists_even_isInDMLambda_rat_one`)**: starting from the real analytic point in $\mathsf{DM}_1(\mathbb{R})$ (`exists_isInDMLambda_real_one`), weight-by-weight rationalization and evenization produce an even rational point $\Phi_{\mathrm{even}} \in \mathsf{DM}_1(\mathbb{Q})$.
3. **Polynomial section (`exists_isInDMLambda_poly_X`)**: weight-scaling $\Phi_{\mathrm{even}}$ by $X^{|w|/2}$ yields $\Phi_X \in \mathsf{DM}_X(\mathbb{Q}[X])$.
4. **Splitting isomorphism (`exists_formalMZVAlgebra_algEquiv_polyTensorUEADual_of_action`)**: combines the torsor splitting $\mathcal{Z}^f \simeq \mathbb{Q}[X] \otimes_{\mathbb{Q}} \mathcal{Z}^f_0$ with `formalMZVZeroAlgEquivGradedDualUEA` to obtain a $\mathbb{Q}$-algebra isomorphism $\mathcal{Z}^f \simeq \mathbb{Q}[X] \otimes_{\mathbb{Q}} \mathcal{U}(L)^\vee$ sending $\zeta^f(2)$ to $X \otimes 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_dmZero_iharaMul_eq`, `exists_formalMZVAlgebra_algEquiv_polyTensorUEADual_of_action`

**Sources**: [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Furusho 2011](https://doi.org/10.4007/annals.2011.174.1.9), *Double shuffle relation for associators*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Weight-Homogeneous Exponential Lifts in Racinet's $\mathsf{DM}_0$ Scheme

`PaperLib.NumberTheory.MultipleZeta.RacinetWeightLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RacinetWeightLift.lean) · 1 public theorems · 1 definitions · 373 lines

Assuming universal $\mathsf{DM}_0$ group closure and the graded Cartier–Milnor–Moore isomorphism `formalMZVZeroAlgEquivGradedDualUEA`, this module constructs explicit group-like elements of $\mathsf{DM}_0(R)$ for any commutative $\mathbb{Q}$-algebra $R$ whose leading non-trivial homogeneous component in weight $n \ge 1$ is a prescribed $R$-linear combination of elements of the weight-$n$ Lie subspace $\mathfrak{dm}_{0, n}$.

**Main results**

- `PaperLib.MultipleZeta.exists_dmZero_weight_lift`: given a finite family of elements `f i ∈ lieWeight L n` ($n \ge 1$) and scalars `r i : R`, constructs `G : DoubleShuffleSeries R` with `IsInDMZero G`, vanishing on all words of length $1 \le |w| < n$, and equal to $\sum_i r_i f_i(w)$ on words of length $n$.

**Sources**: [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Harmonic Regularization Homomorphism, List Evaluation, and Euler's Depth-Two Formula

`PaperLib.NumberTheory.MultipleZeta.Regularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/Regularization.lean) · 19 public theorems · 5 definitions · 1,177 lines

Flags: 2 formalization caveats

This module constructs the Ihara--Kaneko--Zagier harmonic regularization polynomial homomorphism $\zeta^*(\cdot; T) : \mathfrak{H}^1 \to \mathcal{Z}[T]$, its constant-term specialization $\zeta^* : \mathfrak{H}^1 \to \mathcal{Z}$, the list-indexed evaluation $\zeta^*(k_1, \dots, k_r)$, and Euler's depth-two linear reduction formula:

1. **Canonical stuffle-polynomial coefficients** (`MultipleZeta.hoffmanStuffleCoeffs`): the unique $\mathbb{Q}$-linear decomposition $f = \sum_j w_j * y^{*j}$ ($w_j \in \mathfrak{H}^0$) for $f \in \mathfrak{H}^1$.
2. **Harmonic regularization maps**:
- `MultipleZeta.harmonicRegPoly`: $\zeta^*(\cdot; T) : \mathfrak{H} \to \mathcal{Z}[T]$, agreeing with $\zeta(f)$ on $\mathfrak{H}^0$, sending $y \mapsto T$, and multiplicative for `hoffmanStuffle` on $\mathfrak{H}^1$ (`MultipleZeta.harmonicRegPoly_stuffle`).
- `MultipleZeta.harmonicReg`: constant-term evaluation $\zeta^*(f) = \zeta^*(f; 0)$, satisfying `MultipleZeta.harmonicReg_stuffle` and uniqueness (`MultipleZeta.harmonicReg_unique`).
- `MultipleZeta.harmonicRegList`: list-indexed evaluation $\zeta^*(k_1, \dots, k_r)$, agreeing with `mzv` on admissible indices (`MultipleZeta.coe_harmonicRegList_of_admissible`) and with `harmonicReg` via `hoffmanEval` (`MultipleZeta.hoffmanEval_harmonicRegList`).
3. **Euler's depth-two linear reduction formula** (`MultipleZeta.two_mul_mzv_one_sub_one_add_mzv`, `MultipleZeta.two_mul_harmonicRegList_one_sub_one_add`): for $n \ge 3$, $2\,\zeta(1, n - 1) + \zeta(n) = n\,\zeta(n) - \sum_{j=2}^{n-2} \zeta(j)\,\zeta(n - j)$.

**Main declarations**

- `MultipleZeta.hoffmanStuffleCoeffs`
- `MultipleZeta.harmonicRegPoly`, `MultipleZeta.harmonicRegPoly_def`, `MultipleZeta.harmonicRegPoly_of_mem_hoffmanZero`, `MultipleZeta.harmonicRegPoly_one`, `MultipleZeta.harmonicRegPoly_hoffmanY`, `MultipleZeta.harmonicRegPoly_stuffle`
- `MultipleZeta.harmonicReg`, `MultipleZeta.harmonicReg_def`, `MultipleZeta.harmonicReg_of_mem_hoffmanZero`, `MultipleZeta.harmonicReg_one`, `MultipleZeta.harmonicReg_hoffmanY`, `MultipleZeta.harmonicReg_stuffle`, `MultipleZeta.harmonicReg_unique`
- `MultipleZeta.harmonicRegList`, `MultipleZeta.harmonicRegList_def`, `MultipleZeta.harmonicRegList_nil`, `MultipleZeta.harmonicRegList_singleton_one`, `MultipleZeta.coe_harmonicRegList_of_admissible`, `MultipleZeta.hoffmanEval_harmonicRegList`
- `MultipleZeta.two_mul_mzv_one_sub_one_add_mzv`, `MultipleZeta.two_mul_harmonicRegList_one_sub_one_add`

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*; [Hoffman 1992](https://doi.org/10.2140/pjm.1992.152.275), *Multiple harmonic series*


### Harmonic Regularization Asymptotics and the Repeated-Unit Generating Series

`PaperLib.NumberTheory.MultipleZeta.RegularizedAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/RegularizedAsymptotics.lean) · 8 public theorems · 2 definitions · 1,367 lines

This module establishes the analytic asymptotic bridge for the Ihara--Kaneko--Zagier harmonic regularization polynomial and the formal and analytic generating series for repeated unit indices $\zeta^*(\{1\}^n)$:

1. **Asymptotic bridge**:
- `MultipleZeta.tendsto_hoffmanEval_intervalMultipleHarmonicSum_sub_harmonicRegPoly`: for every $f \in \mathfrak{H}^1$, $$\zeta_{0, N}^{(\mathbb{R})}(f) - \zeta^*\bigl(f; H_{N-1}\bigr) \longrightarrow 0 \qquad (N \to \infty).$$
- `MultipleZeta.tendsto_hoffmanEval_intervalMultipleHarmonicSum_sub_log_add_gamma`: for every $f \in \mathfrak{H}^1$, $$\zeta_{0, N}^{(\mathbb{R})}(f) - \zeta^*\bigl(f; \log N + \gamma\bigr) \longrightarrow 0 \qquad (N \to \infty).$$
2. **Repeated-unit generating series**:
- `MultipleZeta.harmonicRegList_replicate_one_recurrence`: Newton--Girard recurrence $$(n + 1)\,\zeta^*\bigl(\{1\}^{n+1}\bigr) = \sum_{k=2}^{n+1} (-1)^{k-1}\,\zeta^*(k)\,\zeta^*\bigl(\{1\}^{n+1-k}\bigr).$$
- `MultipleZeta.powerSeries_harmonicRegList_replicate_one`: formal power series identity in $\mathcal{Z}[[X]]$: $$\sum_{n=0}^\infty \zeta^*\bigl(\{1\}^n\bigr)\,X^n = \exp\Biggl(\sum_{k=2}^\infty (-1)^{k-1}\frac{\zeta^*(k)}{k}\,X^k\Biggr).$$
- `MultipleZeta.hasSum_harmonicRegList_replicate_one_complex`: analytic generating series on $\|z\| < 1$: $$\sum_{n=0}^\infty \zeta^*\bigl(\{1\}^n\bigr)\,z^n = \frac{1}{e^{\gamma z}\,\Gamma(1 + z)}.$$

**Main declarations**

- `MultipleZeta.tendsto_hoffmanEval_intervalMultipleHarmonicSum_sub_harmonicRegPoly`
- `MultipleZeta.tendsto_hoffmanEval_intervalMultipleHarmonicSum_sub_log_add_gamma`
- `MultipleZeta.harmonicRegList_replicate_one_recurrence`
- `MultipleZeta.harmonicRegZetaSeries`
- `MultipleZeta.powerSeries_harmonicRegList_replicate_one`
- `MultipleZeta.hasSum_harmonicRegList_replicate_one_complex`

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*; [Borwein, Bradley, Broadhurst & Lisoněk 1998](https://doi.org/10.37236/1376), *Combinatorial Aspects of Multiple Zeta Values*


### General Sequence Multiple Harmonic Sums and Star Sums

`PaperLib.NumberTheory.MultipleZeta.SeqHarmonicSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/SeqHarmonicSum.lean) · 25 public theorems · 4 definitions · 649 lines

This module develops finite multiple harmonic sums $Z_n(f_1, \dots, f_r)$ and multiple harmonic star sums $Z_n^\star(f_1, \dots, f_r)$ associated to arbitrary finite lists of sequences $f_1, \dots, f_r : \mathbb{N} \to R$, establishing:

- recursive definitions, boundary and upper-endpoint step recurrences, depth-$1$ reductions, pointwise congruence on $\{1, \dots, n\}$, and compatibility with ring homomorphisms over any semiring $R$;
- equivalence with sums of products indexed by strictly antitone and antitone tuples $k : \mathrm{Fin}\,r \to \mathrm{Fin}\,n$ over any commutative semiring $R$;
- the Sakugawa--Seki antipode identity $\sum_{j=0}^{r} (-1)^j Z_n(\mathrm{fs}_{<j}) Z_n^\star((\mathrm{fs}_{\ge j})^{\mathrm{rev}}) = 0$ for nonempty sequence lists and the translation shift identities for $Z_n(\mathrm{fs}(\cdot + l))$ and $Z_n^\star(\mathrm{fs}(\cdot + l))$ over any commutative ring $R$, together with concrete evaluations over $\mathbb{Z}$.

**Main declarations**

- `MultipleZeta.seqHarmonicSum`, `MultipleZeta.seqHarmonicStarSum`: finite multiple harmonic sum $Z_n(f_1, \dots, f_r)$ and multiple harmonic star sum $Z_n^\star(f_1, \dots, f_r)$
- `MultipleZeta.seqHarmonicSum_succ`, `MultipleZeta.seqHarmonicStarSum_succ`, `MultipleZeta.seqHarmonicSum_congr`, `MultipleZeta.seqHarmonicStarSum_congr`, `MultipleZeta.seqHarmonicSum_map_ringHom`, `MultipleZeta.seqHarmonicStarSum_map_ringHom`: upper-endpoint recurrences, interval congruence, and ring-homomorphism compatibility
- `MultipleZeta.seqHarmonicSum_eq_sum_strictAnti`, `MultipleZeta.seqHarmonicStarSum_eq_sum_antitone`: representations as sums over strictly antitone and antitone tuples in $\mathrm{Fin}\,n$
- `MultipleZeta.sum_alternating_seqHarmonicSum_mul_seqHarmonicStarSum`, `MultipleZeta.sum_alternating_seqHarmonicStarSum_mul_seqHarmonicSum`: the Sakugawa--Seki antipode identities over commutative rings
- `MultipleZeta.seqHarmonicSum_shift`, `MultipleZeta.seqHarmonicStarSum_shift`: translation shift identities for sequence harmonic and star sums
- `MultipleZeta.seqHarmonicSum_three_id_sq`, `MultipleZeta.seqHarmonicStarSum_three_id_sq`: concrete depth-$2$ witnesses over $\mathbb{Z}$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Hoffman 1992](https://doi.org/10.2140/pjm.1992.152.275), *Multiple harmonic series*


### Ihara--Kaneko--Zagier Regularization Comparison

`PaperLib.NumberTheory.MultipleZeta.ShuffleComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/ShuffleComparison.lean) · 6 public theorems · 3 definitions · 1,458 lines

This module establishes the Ihara--Kaneko--Zagier comparison formulas relating the harmonic regularization homomorphism $\zeta^* : \mathfrak{H} \to \mathcal{Z}$ and the shuffle regularization homomorphism $\zeta^{\mathrm{sh}} : \mathfrak{H} \to \mathcal{Z}$ on trailing-$y$ extensions of convergent elements:

1. **Asymptotic shuffle factorization** (`MultipleZeta.tendsto_intervalMultipleHarmonicSum_shuffle_y_pow`): for every $w_0 \in \mathfrak{H}^0$ and $b \in \mathbb{N}$, $$\lim_{N \to \infty} \Bigl( \zeta_{0, N}^{(\mathbb{R})}(w_0 \mathbin{\mathrm{sh}} y^b)
- \zeta_{0, N}^{(\mathbb{R})}(w_0)\,\zeta_{0, N}^{(\mathbb{R})}(y^b) \Bigr) = 0.$$
2. **Polynomial and constant-term comparison identities** (`MultipleZeta.harmonicRegPoly_mul_hoffmanY_pow`, `MultipleZeta.harmonicReg_mul_hoffmanY_pow`, `MultipleZeta.harmonicReg_eq_sum_shuffleReg_mul_replicate_one`): for every $u \in \mathfrak{H}^0$ and $m \in \mathbb{N}$, $$\zeta^*(u \cdot y^m; T) = \sum_{a = 0}^{m} \zeta^{\mathrm{sh}}(u \cdot y^a)\,\zeta^*(y^{m - a}; T) \quad \text{in } \mathcal{Z}[T],$$ and at $T = 0$, $$\zeta^*(u \cdot y^m) = \sum_{a + b = m} \zeta^{\mathrm{sh}}(u \cdot y^a)\,\zeta^*\bigl(\{1\}^b\bigr) \quad \text{in } \mathcal{Z}.$$

**Main declarations**

- `MultipleZeta.harmonicReg_hoffmanY_pow`, `MultipleZeta.shuffleReg_hoffmanY_pow`
- `MultipleZeta.tendsto_intervalMultipleHarmonicSum_shuffle_y_pow`
- `MultipleZeta.harmonicRegPoly_mul_hoffmanY_pow`
- `MultipleZeta.harmonicReg_mul_hoffmanY_pow`, `MultipleZeta.harmonicReg_eq_sum_shuffleReg_mul_replicate_one`

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Racinet 2002](https://doi.org/10.1007/s102400200004), *Doubles mélanges des polylogarithmes multiples aux racines de l'unité*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*


### Convergent Shuffle Relation and Algebraic Shuffle Regularization

`PaperLib.NumberTheory.MultipleZeta.ShuffleRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/ShuffleRegularization.lean) · 16 public theorems · 12 definitions · 1,435 lines

This module establishes the shuffle product formula for convergent ascending multiple zeta values and constructs the Ihara--Kaneko--Zagier algebraic shuffle regularization homomorphism $\zeta^{\mathrm{sh}} : \mathfrak{H} \to \mathcal{Z}$:

1. **Convergent MZV shuffle relation** (`MultipleZeta.hoffmanEval_mzv_shuffle`, `MultipleZeta.mzvEvalSubalg_shuffle`): for all $f, g \in \mathfrak{H}^0$, $\zeta(f \mathbin{\mathrm{sh}} g) = \zeta(f)\,\zeta(g)$, proved via partial multiple harmonic coefficients $c_w(n)$ for words ending in $y$ (reversed $\mathfrak{H}^1$ words), their finite Cauchy-shuffle convolution identity, and passage to the limit $N \to \infty$.
2. **Shuffle regularization homomorphism** (`MultipleZeta.shuffleReg`, `MultipleZeta.shuffleReg_shuffle`, `MultipleZeta.shuffleReg_unique`): $\zeta^{\mathrm{sh}} : \mathfrak{H} \to \mathcal{Z}$ extending `mzvEvalSubalg` on $\mathfrak{H}^0$, sending $1 \mapsto 1$, $x \mapsto 0$, and $y \mapsto 0$, and satisfying $\zeta^{\mathrm{sh}}(f \mathbin{\mathrm{sh}} g) = \zeta^{\mathrm{sh}}(f)\, \zeta^{\mathrm{sh}}(g)$ for all $f, g \in \mathfrak{H}$. Also exports the canonical projection `MultipleZeta.shuffleRegProj` and the trailing-$y$ shuffle decomposition `MultipleZeta.mul_hoffmanY_pow_eq_sum_shuffleRegProj`.

**Main declarations**

- `MultipleZeta.hoffmanEval_mzv_shuffle`, `MultipleZeta.mzvEvalSubalg_shuffle`
- `MultipleZeta.shuffleRegProj`, `MultipleZeta.shuffleRegProj_mem_hoffmanZero`, `MultipleZeta.shuffleRegProj_of_mem_hoffmanZero`, `MultipleZeta.shuffleRegProj_shuffle`, `MultipleZeta.mul_hoffmanY_pow_eq_sum_shuffleRegProj`
- `MultipleZeta.shuffleReg`, `MultipleZeta.shuffleReg_def`, `MultipleZeta.shuffleReg_of_mem_hoffmanZero`, `MultipleZeta.shuffleReg_one`, `MultipleZeta.shuffleReg_hoffmanX`, `MultipleZeta.shuffleReg_hoffmanY`, `MultipleZeta.shuffleReg_shuffle`, `MultipleZeta.shuffleReg_unique`

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Hoffman 1997](https://doi.org/10.1006/jabr.1997.7127), *The Algebra of Multiple Harmonic Series*; [Zagier 1994](https://doi.org/10.1007/978-3-0348-9112-7_23), *Values of Zeta Functions and Their Applications*


### Cyclotomic Limits for Single-Two-Rest-One Tuples

`PaperLib.NumberTheory.MultipleZeta.SingleTwoLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/SingleTwoLimit.lean) · 3 public theorems · 3 definitions · 677 lines

Convergence of cyclotomic multiple $q$-harmonic sums $z_n(\{1\}^a, 2, \{1\}^b; e^{2\pi i / n})$ as $n \to \infty$ over $\mathbb{C}$ for every $a, b \in \mathbb{N}$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- grouping the outer sum by the index carrying weight $2$ and expanding the prefix and suffix subsums via `MultipleZeta.seqHarmonicSum_shift` and `MultipleZeta.qInt_sub_refl_term` from `PaperLib.NumberTheory.MultipleZeta.QHarmonicLimit`;
- midpoint splitting at $\lfloor n / 2 \rfloor$ combined with the uniform all-ones bound `MultipleZeta.norm_cyclotomicQHarmonic_replicate_one_le`, the chordal sine bound `MultipleZeta.inv_norm_qInt_exp_le_of_le_half`, and the logarithmic harmonic-sum bound to obtain a summable majorant $(1 + \log m)^{a + b} / m^2$;
- Tannery dominated convergence yielding existence of the limit and agreement with `MultipleZeta.cyclotomicQHarmonicLimit`, together with evaluations for $[2]$ and $[1, 2]$.

**Main results**

- `PaperLib.MultipleZeta.exists_tendsto_cyclotomicQHarmonic_replicate_one_two_replicate_one`: existence of the cyclotomic limit for $(\{1\}^a, 2, \{1\}^b)$ ($a, b \in \mathbb{N}$).
- `PaperLib.MultipleZeta.tendsto_cyclotomicQHarmonic_replicate_one_two_replicate_one`: convergence to `MultipleZeta.cyclotomicQHarmonicLimit`.
- `PaperLib.MultipleZeta.tendsto_cyclotomicQHarmonic_zero_two_zero`: evaluation for $(a, b) = (0, 0)$ matching $\xi([2]) = \pi^2 / 3$.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Bachmann, Takeyama & Tasaka 2018](https://doi.org/10.1112/s0010437x18007583), *Cyclotomic analogues of finite multiple zeta values*; [Zhao 2007](https://doi.org/10.1007/s11139-007-9025-9), *Multiple q-zeta functions and multiple q-polylogarithms*; [Zhao 2008](https://doi.org/10.1142/s1793042108001146), *Wolstenholme Type Theorem for Multiple Harmonic Sums*


### Kaneko--Zagier Symmetric Multiple Zeta Values

`PaperLib.NumberTheory.MultipleZeta.SymmetricMultipleZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/SymmetricMultipleZeta.lean) · 33 public theorems · 12 definitions · 980 lines

Flags: 2 formalization caveats

This module constructs the symmetric multiple zeta value $\mathbb{Q}$-algebra $\mathcal{Z}_{\mathcal{S}} = \mathcal{Z} / \pi^2 \mathcal{Z}$, the pre-quotient harmonic-regularized symmetric sum $\zeta_{\mathcal{S}}^*(k_1, \dots, k_r) \in \mathcal{Z}$, the symmetric multiple zeta values $\zeta_{\mathcal{S}}(k_1, \dots, k_r) \in \mathcal{Z}_{\mathcal{S}}$, and the symmetric Riemann zeta analogue $Z_{\mathcal{S}}(n) \in \mathcal{Z}_{\mathcal{S}}$, and establishes their fundamental evaluations and harmonic stuffle relation:

1. **Symmetric MZV quotient algebra**:
- `MultipleZeta.piSqInMzvSubalgebra`: $\pi^2 \in \mathcal{Z}$.
- `MultipleZeta.piSqIdeal`: the principal ideal $\pi^2 \mathcal{Z} \subseteq \mathcal{Z}$.
- `MultipleZeta.SymmetricMZVQuot`: $\mathcal{Z}_{\mathcal{S}} := \mathcal{Z} / \pi^2 \mathcal{Z}$ as a commutative $\mathbb{Q}$-algebra.
- `MultipleZeta.mkSymmetricMZV`: canonical surjective $\mathbb{Q}$-algebra homomorphism $\pi_{\mathcal{S}} : \mathcal{Z} \to \mathcal{Z}_{\mathcal{S}}$.
2. **Pre-quotient and quotient symmetric multiple zeta values**:
- `MultipleZeta.symmetricMZVPre`: $\zeta_{\mathcal{S}}^*(k_1, \dots, k_r) = \sum_{i=0}^r (-1)^{k_{i+1}+\dots+k_r} \zeta^*(k_1, \dots, k_i)\,\zeta^*(k_r, \dots, k_{i+1}) \in \mathcal{Z}$ (returning $0$ if some $k_j = 0$).
- `MultipleZeta.symmetricMultipleZeta`: $\zeta_{\mathcal{S}} = \pi_{\mathcal{S}} \circ \zeta_{\mathcal{S}}^* : \mathrm{List}\,\mathbb{N} \to \mathcal{Z}_{\mathcal{S}}$.
- `MultipleZeta.symmetricRiemannZeta`: $Z_{\mathcal{S}}(0) = -1/2$, $Z_{\mathcal{S}}(1) = 0$, and $Z_{\mathcal{S}}(n) = \pi_{\mathcal{S}}(\zeta(n))$ for $n \ge 2$.
3. **Vanishing and Kaneko's depth-two identity**:
- `MultipleZeta.riemannZeta_two_mul_mem_piSqIdeal`, `MultipleZeta.symmetricRiemannZeta_two_mul`: $Z_{\mathcal{S}}(2k) = 0$ for $k \ge 1$.
- `MultipleZeta.symmetricMultipleZeta_singleton`: $\zeta_{\mathcal{S}}(k) = 0$ for all $k \in \mathbb{N}$.
- `MultipleZeta.symmetricMultipleZeta_one_sub_one`: $\zeta_{\mathcal{S}}(1, n - 1) = n\,Z_{\mathcal{S}}(n)$ for $n \ge 2$.
4. **Harmonic stuffle relation**:
- `MultipleZeta.hoffmanSignedRev_stuffle`: $\rho(f * g) = \rho(f) * \rho(g)$ on $\mathfrak{H}^1$.
- `MultipleZeta.hoffmanEval_symmetricMZVPre_stuffle` and `MultipleZeta.hoffmanEval_symmetricMultipleZeta_stuffle`: $\zeta_{\mathcal{S}}^*(f * g) = \zeta_{\mathcal{S}}^*(f)\,\zeta_{\mathcal{S}}^*(g)$ in $\mathcal{Z}$ and $\zeta_{\mathcal{S}}(f * g) = \zeta_{\mathcal{S}}(f)\,\zeta_{\mathcal{S}}(g)$ in $\mathcal{Z}_{\mathcal{S}}$ for all $f, g \in \mathfrak{H}^1$.

**Main declarations**

- `MultipleZeta.piSqInMzvSubalgebra`, `MultipleZeta.piSqIdeal`, `MultipleZeta.SymmetricMZVQuot`, `MultipleZeta.mkSymmetricMZV`, `MultipleZeta.mkSymmetricMZVₐ`
- `MultipleZeta.symmetricMZVPre`, `MultipleZeta.symmetricMultipleZeta`, `MultipleZeta.symmetricRiemannZeta`
- `MultipleZeta.riemannZeta_two_mul_mem_piSqIdeal`, `MultipleZeta.symmetricRiemannZeta_two_mul`, `MultipleZeta.symmetricMultipleZeta_singleton`, `MultipleZeta.symmetricMultipleZeta_one_sub_one`
- `MultipleZeta.hoffmanSignedRev_stuffle`, `MultipleZeta.hoffmanEval_symmetricMZVPre_stuffle`, `MultipleZeta.hoffmanEval_symmetricMultipleZeta_stuffle`

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Bachmann, Takeyama & Tasaka 2018](https://doi.org/10.1112/s0010437x18007583), *Cyclotomic analogues of finite multiple zeta values*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Hoffman 2015](https://doi.org/10.2206/kyushujm.69.345), *Quasi-symmetric functions and mod p multiple harmonic sums*


### Kaneko--Zagier Symmetric Shuffle Relation

`PaperLib.NumberTheory.MultipleZeta.SymmetricShuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/SymmetricShuffle.lean) · 7 public theorems · 3 definitions · 810 lines

This module constructs the shuffle-regularized symmetric multiple zeta sum $\zeta_{\mathcal{S}}^{\mathrm{sh}} : \mathfrak{H} \to \mathcal{Z}$ and proves the repeated-unit cancellation modulo $\pi^2 \mathcal{Z}$, the congruence $\pi_{\mathcal{S}}(\zeta_{\mathcal{S}}^*(h)) = \pi_{\mathcal{S}}(\zeta_{\mathcal{S}}^{\mathrm{sh}}(h))$ on $\mathfrak{H}^1$, and the unconditional Kaneko--Zagier symmetric shuffle relation (`\label{thm:symmetric_mzv_double_shuffle}` part (d)):

1. **Shuffle-regularized symmetric sum**:
- `MultipleZeta.symmetricMZVShufflePre`: $\zeta_{\mathcal{S}}^{\mathrm{sh}} = \zeta^{\mathrm{sh}} \circ \Psi : \mathfrak{H} \to \mathcal{Z}$.
- `MultipleZeta.symmetricMZVShufflePre_shuffle`: $\zeta_{\mathcal{S}}^{\mathrm{sh}}(f \mathbin{\mathrm{sh}} g) = \zeta_{\mathcal{S}}^{\mathrm{sh}}(f\,\rho(g))$ in $\mathcal{Z}$ for all $f \in \mathfrak{H}$ and $g \in \mathfrak{H}^1$.
2. **Repeated-unit cancellation modulo $\pi^2 \mathcal{Z}$**:
- `MultipleZeta.mkSymmetricMZV_sum_replicate_one`: $\pi_{\mathcal{S}}\bigl(\sum_{a + b = c} (-1)^b\,\zeta^*(\{1\}^a)\,\zeta^*(\{1\}^b)\bigr) = \delta_{c, 0}$ in $\mathcal{Z}_{\mathcal{S}}$.
3. **Congruence and Kaneko--Zagier symmetric shuffle relation**:
- `MultipleZeta.mkSymmetricMZV_symmetricMZVPre_eq_shufflePre`: $\pi_{\mathcal{S}}(\zeta_{\mathcal{S}}^*(h)) = \pi_{\mathcal{S}}(\zeta_{\mathcal{S}}^{\mathrm{sh}}(h))$ for all $h \in \mathfrak{H}^1$.
- `MultipleZeta.hoffmanEval_symmetricMultipleZeta_shuffle`: $\zeta_{\mathcal{S}}(f \mathbin{\mathrm{sh}} g) = \zeta_{\mathcal{S}}(f\,\rho(g))$ in $\mathcal{Z}_{\mathcal{S}}$ for all $f, g \in \mathfrak{H}^1$.

**Main declarations**

- `MultipleZeta.symmetricMZVShufflePre`, `MultipleZeta.symmetricMZVShufflePre_shuffle`
- `MultipleZeta.mkSymmetricMZV_sum_replicate_one`
- `MultipleZeta.mkSymmetricMZV_symmetricMZVPre_eq_shufflePre`
- `MultipleZeta.hoffmanEval_symmetricMultipleZeta_shuffle`

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Bachmann, Takeyama & Tasaka 2018](https://doi.org/10.1112/s0010437x18007583), *Cyclotomic analogues of finite multiple zeta values*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*


### Symmetric Shuffle Map and Hopf-Algebraic Absorption

`PaperLib.NumberTheory.MultipleZeta.SymmetricShuffleMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/SymmetricShuffleMap.lean) · 5 public theorems · 7 definitions · 1,431 lines

This module constructs the word-deconcatenation symmetric shuffle map $\Psi : \mathfrak{H} \to \mathfrak{H}$ defined on words by $\Psi(w) = \sum_{u v = w} u \mathbin{\mathrm{sh}} \rho(v)$, and proves its Hopf-algebraic symmetry (`\label{thm:symmetric_mzv_double_shuffle}` part (d), step (ii)):

1. **Word deconcatenation and symmetric shuffle map**:
- `MultipleZeta.hoffmanWordDeconcat`: the word-level deconcatenation coproduct $\Delta_{\mathrm{deconc}}(w) = [(w_{\le i}, w_{> i})]_{0 \le i \le |w|}$.
- `MultipleZeta.hoffmanSymmetricShuffleMap`: the $\mathbb{Q}$-linear convolution $\Psi(w) = \sum_{u v = w} u \mathbin{\mathrm{sh}} \rho(v)$.
2. **Shuffle Hopf antipode, left $y$-derivation, and absorption**:
- Antipode axiom $\sum_{h_1 h_2 = h} h_1 \mathbin{\mathrm{sh}} S(h_2) = 0$ ($h \ne 1$) and absorption identity $\sum_{h_1 h_2 = h} h_1 \mathbin{\mathrm{sh}} (y \cdot (w_0 \mathbin{\mathrm{sh}} S(h_2))) = h \cdot (y \cdot w_0)$.
- `MultipleZeta.hoffmanSymmetricShuffleMap_shuffle`: $\Psi(f \mathbin{\mathrm{sh}} g) = \Psi(f\,\rho(g))$ in $\mathfrak{H}$ for all $f \in \mathfrak{H}$ and $g \in \mathfrak{H}^1$.

**Main declarations**

- `MultipleZeta.hoffmanWordDeconcat`, `MultipleZeta.hoffmanSymmetricShuffleMap`
- `MultipleZeta.hoffmanSymmetricShuffleMap_shuffle`

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Bachmann, Takeyama & Tasaka 2018](https://doi.org/10.1112/s0010437x18007583), *Cyclotomic analogues of finite multiple zeta values*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*


### Higher-Order Polylogarithms, Landen's Dilogarithm Identity, and Logarithmic Power Integrals

`PaperLib.NumberTheory.MultipleZeta.Trilogarithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/Trilogarithm.lean) · 12 public theorems · 0 definitions · 655 lines

This module develops calculus, special values, functional identities, and logarithmic power integrals for real polylogarithms $\mathrm{Li}_k$ on $[-1, 1]$ unconditionally under standard Lean axioms:

- termwise differentiation $\frac{d}{dx}\mathrm{Li}_{k+1}(x) = \frac{\mathrm{Li}_k(x)}{x}$ on $(-1, 1) \setminus \{0\}$ and $\mathrm{Li}_k'(0) = 1$ for $k \ge 1$;
- interval integration recurrences $\int_a^b \frac{\mathrm{Li}_k(x)}{x}\,dx = \mathrm{Li}_{k+1}(b) - \mathrm{Li}_{k+1}(a)$ for $k \ge 2$ and $\int_a^b \frac{\mathrm{Li}_k(-x)}{x}\,dx = \mathrm{Li}_{k+1}(-b) - \mathrm{Li}_{k+1}(-a)$ for $k \ge 1$ on $[0, 1]$, together with $\int_0^b \frac{-\log(1 - x)}{x}\,dx = \mathrm{Li}_2(b)$;
- boundary and special values $\mathrm{Li}_1(1/2) = \log 2$, $\mathrm{Li}_k(1) = \mathrm{Re}\,\zeta(k)$, and $\mathrm{Li}_k(-1) = -(1 - 2^{1-k})\,\mathrm{Re}\,\zeta(k)$ for $k \ge 2$;
- Landen's dilogarithm inversion identity $\mathrm{Li}_2(x) + \mathrm{Li}_2\!\bigl(-\frac{x}{1-x}\bigr) = -\frac{1}{2}\log^2(1 - x)$ for $x \in (0, 1/2]$;
- closed evaluations of the logarithmic power integrals $\int_0^1 \frac{\log(1 + x)^q}{x}\,dx$ ($q \ge 1$), $\int_0^1 \frac{\log(1 + x)^2}{x}\,dx = \frac{1}{4}\mathrm{Re}\,\zeta(3)$, and $\int_0^1 \frac{\log(1 - x)^2}{x}\,dx = 2\,\mathrm{Re}\,\zeta(3)$.

**Main results**

- `MultipleZeta.hasDerivAt_polylog_succ`, `MultipleZeta.hasDerivAt_polylog_at_zero`: derivatives of $\mathrm{Li}_{k+1}$ on $(-1, 1) \setminus \{0\}$ and $\mathrm{Li}_k$ at $0$
- `MultipleZeta.intervalIntegral_polylog_div`, `MultipleZeta.intervalIntegral_polylog_neg_div`, `MultipleZeta.intervalIntegral_neg_log_one_sub_div`: interval integration recurrences on $[0, 1]$
- `MultipleZeta.polylog_one_one_half`, `MultipleZeta.polylog_eq_riemannZeta_re`, `MultipleZeta.polylog_neg_one_eq`: special values at $1/2$, $1$, and $-1$
- `MultipleZeta.polylog_two_add_polylog_two_neg_div`: Landen's dilogarithm inversion identity
- `MultipleZeta.integral_log_one_add_pow_div_self`, `MultipleZeta.integral_log_one_add_sq_div_self`, `MultipleZeta.integral_log_one_sub_sq_div_self`: logarithmic power integrals on $[0, 1]$

**Sources**: Lewin 1981, *Polylogarithms and Associated Functions*


### Komori's Unified Double Zeta Function and the $\mathcal{Z}[\pi i]$ Quotient Equivalence

`PaperLib.NumberTheory.MultipleZeta.UnifiedDoubleZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/UnifiedDoubleZeta.lean) · 64 public theorems · 19 definitions · 1,122 lines

Constructs Komori's entire unified double zeta function $\zeta_U(s_1, s_2)$ on $\mathbb{C}^2$ via desingularized Mellin--Barnes strip pieces using `dslope` and Mathlib's entire factor `riemannZeta₁`, proves joint complex differentiability on all of $\mathbb{C}^2$, establishes the bridge $\zeta_U(s_1, s_2) = e^{\pi i(s_1 + s_2)} \zeta_2(s_2, s_1) + e^{\pi i s_2} \zeta(s_1)\zeta(s_2) + \zeta_2(s_1, s_2)$ away from the Euler--Zagier singular locus, and builds the polynomial extension $\mathcal{Z}[\pi i] \subseteq \mathbb{C}$, its unique $\mathcal{Z}$-basis decomposition, and the $\mathbb{Q}$-algebra isomorphism $\mathcal{Z}[\pi i] / (\pi i)\mathcal{Z}[\pi i] \simeq_{\mathbb{Q}} \mathcal{Z} / \pi^2\mathcal{Z}$.

**Main declarations**

- `MultipleZeta.unifiedExp`, `MultipleZeta.unifiedF₁`, `MultipleZeta.unifiedG₁`, `MultipleZeta.unifiedH₀`, `MultipleZeta.unifiedHOdd`: entire building blocks for the unified double zeta Mellin--Barnes continuation.
- `MultipleZeta.unifiedDoubleZetaMB`, `MultipleZeta.unifiedDoubleZetaMB_def`, `MultipleZeta.unifiedDoubleZeta`, `MultipleZeta.unifiedDoubleZeta_def`: Mellin--Barnes strip pieces and the global entire unified double zeta function $\zeta_U : \mathbb{C} \to \mathbb{C} \to \mathbb{C}$.
- `MultipleZeta.differentiable_unifiedDoubleZeta`: joint holomorphy of $(s_1, s_2) \mapsto \zeta_U(s_1, s_2)$ on all of $\mathbb{C}^2$.
- `MultipleZeta.unifiedDoubleZeta_eq_eulerZagierDoubleZeta`: analytic bridge expressing $\zeta_U(s_1, s_2)$ in terms of `eulerZagierDoubleZeta` and `riemannZeta`.
- `MultipleZeta.mzvPiISubalgebra`, `MultipleZeta.mzvToMzvPiI`, `MultipleZeta.piIInMzvPiI`, `MultipleZeta.piIMzvIdeal`, `MultipleZeta.UnifiedMZVQuot`, `MultipleZeta.mkUnifiedMZV`, `MultipleZeta.mkUnifiedMZVₐ`: the $\mathbb{Q}$-subalgebra $\mathcal{Z}[\pi i] \subseteq \mathbb{C}$ and its quotient $\mathcal{Z}[\pi i] / (\pi i)\mathcal{Z}[\pi i]$.
- `MultipleZeta.existsUnique_decomp_mzvPiISubalgebra`, `MultipleZeta.unifiedMZVQuotAlgEquiv`: unique $\mathcal{Z}$-decomposition $z = a + b \pi i$ ($a, b \in \mathcal{Z}$) and canonical $\mathbb{Q}$-algebra isomorphism $\mathcal{Z}[\pi i] / (\pi i) \simeq_{\mathbb{Q}} \mathcal{Z} / \pi^2 \mathcal{Z}$.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Komori 2021](https://doi.org/10.2748/tmj.20200226), *Finite multiple zeta values, symmetric multiple zeta values and unified multiple zeta functions*; [Furusho, Komori, Matsumoto & Tsumura 2017](https://doi.org/10.1353/ajm.2017.0002), *Desingularization of complex multiple zeta-functions*; [Akiyama, Egami & Tanigawa 2001](https://doi.org/10.4064/aa98-2-1), *Analytic continuation of multiple zeta-functions and their values at non-positive integers*


### Special Values of Komori's Unified Double Zeta Function

`PaperLib.NumberTheory.MultipleZeta.UnifiedZetaValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/UnifiedZetaValues.lean) · 13 public theorems · 9 definitions · 827 lines

Evaluates Komori's entire unified double zeta function $\zeta_{\mathcal{U}}(s_1, s_2)$ at non-positive first argument $s_1 = -a$ ($a \in \mathbb{N}$) unconditionally under standard Lean axioms, establishing the meromorphic Euler--Zagier specialization, the global entire formula in terms of `MultipleZeta.unifiedH₀`, integer specializations in $\mathcal{Z}[\pi i]$ and its quotients, and the matching finite multiple zeta evaluation in the Kaneko--Zagier ring.

**Main definitions**

- `PaperLib.MultipleZeta.komoriMixedZetaRat`: rational mixed zeta coefficients $c(a, b) \in \mathbb{Q}$.
- `PaperLib.MultipleZeta.unifiedDoubleZetaNegNatMzvPiI`: integer specialization $\zeta_{\mathcal{U}}(-a, b)$ viewed as an element of `MultipleZeta.mzvPiISubalgebra`.

**Main results**

- `PaperLib.MultipleZeta.eulerZagierDoubleZeta_neg_nat_left`: meromorphic formula for $\zeta_2(-a, s_2)$ away from `MultipleZeta.eulerZagierSingularSet`.
- `PaperLib.MultipleZeta.unifiedDoubleZeta_neg_nat_eq_sum_unifiedH₀`: global entire formula for $\zeta_{\mathcal{U}}(-a, s_2)$ on all of $\mathbb{C}$.
- `PaperLib.MultipleZeta.im_div_pi_unifiedDoubleZeta_neg_nat`, `PaperLib.MultipleZeta.mkUnifiedMZV_unifiedDoubleZeta_neg_nat`, `PaperLib.MultipleZeta.unifiedMZVQuotAlgEquiv_unifiedDoubleZeta_neg_nat`: integer specializations $\zeta_{\mathcal{U}}(-a, b)$ in $\mathcal{Z}[\pi i]$ and its quotients.
- `PaperLib.MultipleZeta.finiteMultipleZetaInt_neg_nat`: finite multiple zeta evaluation $\zeta_{\mathcal{A}}(-a, b) = c(a, b)$ in `MultipleZeta.KanekoZagierRing`.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Komori 2021](https://doi.org/10.2748/tmj.20200226), *Finite multiple zeta values, symmetric multiple zeta values and unified multiple zeta functions*; [Akiyama, Egami & Tanigawa 2001](https://doi.org/10.4064/aa98-2-1), *Analytic continuation of multiple zeta-functions and their values at non-positive integers*; [Furusho, Komori, Matsumoto & Tsumura 2017](https://doi.org/10.1353/ajm.2017.0002), *Desingularization of complex multiple zeta-functions*


### Constant-Sequence Evaluations, Order Reversal, and Bijection for Infinite MZSVs

`PaperLib.NumberTheory.MultipleZeta.ZetaStarBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/ZetaStarBijection.lean) · 24 public theorems · 3 definitions · 1,273 lines

This module builds on `PaperLib.NumberTheory.MultipleZeta.ZetaStarOrder` and `PaperLib.NumberTheory.MultipleZeta.HeightOneIdentity` to establish the constant-sequence evaluations, strict lexicographic order reversal, and bijection onto $(1, +\infty)$ for infinite multiple zeta-star values under standard Lean axioms:

- series expansion and telescoping product limit $F_m(s) \to A_s = \eta(\{s\}^\infty)$ for $s \ge 2$, strict inequality $F_m(s) < A_s$ for all $m \in \mathbb{N}$, exact evaluation $A_2 = 2$, sharp upper bound $A_s - 1 < (2^{s-1} - 1)^{-1}$ for $s \ge 3$, strict monotonicity $A_{s+1} < A_s$ for $s \ge 2$, and spine evaluation $U_r = \eta(2, \{1\}^r, 2, \{1\}^\infty) = (r + 2)\,\zeta(r + 3) \to +\infty$;
- strict finite-prefix lower bound $\zeta^\star(P) < \eta(P, k)$, pointwise comparison, tail bracketing by constant sequences, and strict lexicographic order reversal $\eta(k) < \eta(k')$ at the first differing coordinate $k'_r < k_r$;
- strict positivity $1 < \eta(k)$ for all $k \in \mathcal{T}$, greedy construction proving surjectivity onto $(1, +\infty)$, and the canonical equivalence `MultipleZeta.infMultipleZetaStarEquiv` between $\mathcal{T}$ and $(1, +\infty)$.

**Main declarations**

- `MultipleZeta.hasSum_infMultipleZetaStar_constSeq`, `MultipleZeta.tendsto_tailProdFactor_constSeq`, `MultipleZeta.tailProdFactor_lt_constSeq`, `MultipleZeta.infMultipleZetaStar_constSeq_two`, `MultipleZeta.one_lt_infMultipleZetaStar_constSeq`, `MultipleZeta.infMultipleZetaStar_constSeq_le_two`, `MultipleZeta.infMultipleZetaStar_constSeq_sub_one_lt`, `MultipleZeta.strictAnti_infMultipleZetaStar_constSeq`, `MultipleZeta.infMultipleZetaStar_spine_eq`, `MultipleZeta.tendsto_infMultipleZetaStar_spine_atTop`: constant-sequence evaluations $A_s$ and spine divergence $U_r \to +\infty$
- `MultipleZeta.multipleZetaStar_lt_infMultipleZetaStar`, `MultipleZeta.infMultipleZetaStar_le_of_forall_le`, `MultipleZeta.infMultipleZetaStar_lt_of_firstDiff`, `MultipleZeta.infMultipleZetaStar_prepend_lt_of_lt`, `MultipleZeta.infMultipleZetaStar_prepend_le_constSeq`, `MultipleZeta.infMultipleZetaStar_constSeq_le_prepend`, `MultipleZeta.strictAntiOn_infMultipleZetaStar`, `MultipleZeta.strictAntiOn_infMultipleZetaStar_lex`, `MultipleZeta.injOn_infMultipleZetaStar`: prefix-tail bounds and strict lexicographic order reversal on $\mathcal{T}$
- `MultipleZeta.one_lt_infMultipleZetaStar`, `MultipleZeta.surjOn_infMultipleZetaStar_Ioi`, `MultipleZeta.bijOn_infMultipleZetaStar_Ioi`, `MultipleZeta.infMultipleZetaStarEquiv`, `MultipleZeta.infMultipleZetaStarEquiv_apply`, `MultipleZeta.infMultipleZetaStarEquiv_symm_apply`: bijection $\eta : \mathcal{T} \xrightarrow{\sim} (1, +\infty)$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Hirose, Murahara & Onozuka 2024](https://doi.org/10.2969/jmsj/92569256), *Multiple zeta-star values for indices of infinite length*; [Ihara, Kajikawa, Ohno & Okuda 2011](https://doi.org/10.1016/j.jalgebra.2010.12.029), *Multiple zeta values vs. multiple zeta-star values*; [Hoffman 1992](https://doi.org/10.2140/pjm.1992.152.275), *Multiple harmonic series*


### Tail Series Formula, Finite-Endpoint Identity, and Convergence for Infinite MZSVs

`PaperLib.NumberTheory.MultipleZeta.ZetaStarOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MultipleZeta/ZetaStarOrder.lean) · 13 public theorems · 6 definitions · 1,348 lines

This module builds on `PaperLib.NumberTheory.MultipleZeta.InfiniteZetaStar` to establish the convergence and series expansion theory of infinite multiple zeta-star values under standard Lean axioms (see `PaperLib.NumberTheory.MultipleZeta.ZetaStarBijection` for the constant-sequence evaluations $A_s$, strict lexicographic order reversal, and bijection onto $(1, +\infty)$):

- summability and monotonicity of finite multiple zeta-star truncations and the finite-prefix tail decomposition $\zeta^\star(P, i, T) = \sum_{m=1}^\infty \Lambda_P(m) m^{-i} G(m, T)$;
- recurrence and convergence of the bounded tail sums $G(m, \{s\}^\ell) \to F_m(s)$ as $\ell \to \infty$;
- the infinite tail series identity $\eta(P, i, \{s\}^\infty) = \sum_{m=1}^\infty \Lambda_P(m) m^{-i} F_m(s)$ for all admissible tails ($s \ge 1$) and the finite-endpoint evaluation $\eta(P, i + 1, \{1\}^\infty) = \zeta^\star(P, i)$;
- general convergence $\zeta^\star(k_0, \dots, k_{r-1}) \to \eta(k)$ for every admissible infinite index sequence $k \in \mathcal{T}$.

**Main declarations**

- `MultipleZeta.one_le_multipleZetaStar`, `MultipleZeta.multipleZetaStar_le_of_forall_le`, `MultipleZeta.multipleZetaStar_lt_append_singleton`, `MultipleZeta.monotone_multipleZetaStar_trunc`: positivity, monotonicity, and comparison for finite MZSVs
- `MultipleZeta.boundedTailSum`, `MultipleZeta.multipleZetaStar_append_singleton_append`: finite tail sums $G(m, T)$ and prefix--pivot--tail decomposition
- `MultipleZeta.summable_prefixTailSum_div_pow_mul_tailProdFactor`, `MultipleZeta.hasSum_infMultipleZetaStar_tail`, `MultipleZeta.infMultipleZetaStar_prepend_snoc_constSeq`, `MultipleZeta.infMultipleZetaStar_prepend_succ_const_one`, `MultipleZeta.tendsto_multipleZetaStar_of_isAdmissibleInfIndex`: tail series formula, finite-endpoint identity, and convergence for all $k \in \mathcal{T}$

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Hirose, Murahara & Onozuka 2024](https://doi.org/10.2969/jmsj/92569256), *Multiple zeta-star values for indices of infinite length*; [Ihara, Kajikawa, Ohno & Okuda 2011](https://doi.org/10.1016/j.jalgebra.2010.12.029), *Multiple zeta values vs. multiple zeta-star values*; [Hoffman 1992](https://doi.org/10.2140/pjm.1992.152.275), *Multiple harmonic series*


