# Compound Poisson

Area `PaperLib.Probability.CompoundPoisson` of DeepMind's PaperLib: 3 modules, 66 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 35 | Compound Poisson Processes, Jump Times, and Independent Families |
| `JumpDifferential` | 12 | Piecewise Carathéodory Linear Jump-ODEs, Metzler Positivity, and Jump-Grönwall Stability |
| `Moment` | 19 | Exponential Product Moments and Small-Interval Bounds for Compound Poisson Families |

### Compound Poisson Processes, Jump Times, and Independent Families

`PaperLib.Probability.CompoundPoisson.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CompoundPoisson/Basic.lean) · 35 public theorems · 9 definitions · 1,142 lines

Flags: 1 formalization caveat

This module develops foundational pathwise and probabilistic infrastructure for compound Poisson processes and finite families of independent compound Poisson drivers on top of `PaperLib.Probability.LevyProcess.ConvSemigroup` and `TauCeti.Probability`:

1. **Poisson counting processes (`ProbabilityTheory.IsPoissonCountingProcess`)**: characterizes rate-$r$ càdlàg Poisson counting processes $(N_t)_{t \in \mathbb{R}_{\ge 0}}$ on a probability space $(\Omega, P)$ via initial vanishing, monotone right-continuous paths, stationary Poisson marginals and increments, and increment independence against the full past history. Proves every-path càdlàg regularity, joint independence of finite increment partitions, almost-sure unit jump sizes (`poissonCountingJumpTime` strict monotonicity), and `poissonCountingProcess` instantiation on `unitExpSeqLaw`.
2. **Jump arrival times (`ProbabilityTheory.poissonCountingJumpTime`)**, **compound Poisson paths (`ProbabilityTheory.compoundPoissonPath`)**, and **Poisson random jump measures (`ProbabilityTheory.poissonJumpMeasure`)**: defines jump times $\tau_k = \inf\{t \ge 0 \mid k + 1 \le N_t\}$, establishes the equivalence $k < N_t \iff \tau_k \le t$ on bounded intervals, proves compound Poisson marginal laws `HasLaw (compoundPoissonPath N Y t) (compoundPoissonMeasure (r * t) μ) P`, and matches $\mathbb{E}[N_t(U)] = r t\,\mu(U \setminus \{0\})$.
3. **Independent compound Poisson families (`ProbabilityTheory.IsIndepCompoundPoissonFamily`) and canonical realization (`ProbabilityTheory.canonicalCompoundPoissonMeasure`)**: bundles $d$ independent compound Poisson processes $(N_j, Y_j)_{j \in \iota}$, proves almost-sure pairwise disjointness of jump times across distinct coordinates, constructs the concrete product-space realization `canonicalCompoundPoissonMeasure`, and records positive and negative witnesses.

**Main declarations**

- `ProbabilityTheory.IsPoissonCountingProcess`, `ProbabilityTheory.isPoissonCountingProcess_iff`, `ProbabilityTheory.isPoissonCountingProcess_poissonCountingProcess`.
- `ProbabilityTheory.IsPoissonCountingProcess.isCadlag`, `ProbabilityTheory.IsPoissonCountingProcess.iIndepFun_increments`, `ProbabilityTheory.IsPoissonCountingProcess.ae_strictMonoOn_poissonCountingJumpTime`.
- `ProbabilityTheory.poissonCountingJumpTime`, `ProbabilityTheory.poissonCountingJumpTime_le_iff_of_lt`, `ProbabilityTheory.measurable_poissonCountingJumpTime`.
- `ProbabilityTheory.compoundPoissonPath`, `ProbabilityTheory.hasLaw_compoundPoissonPath`.
- `ProbabilityTheory.poissonJumpMeasure`, `ProbabilityTheory.jumpIntensityMeasure`, `ProbabilityTheory.integral_poissonJumpMeasure_eq`.
- `ProbabilityTheory.IsIndepCompoundPoissonFamily`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.ae_disjoint_poissonCountingJumpTimes`.
- `ProbabilityTheory.canonicalCompoundPoissonMeasure`, `ProbabilityTheory.canonicalCounting`, `ProbabilityTheory.canonicalJumps`, `ProbabilityTheory.isIndepCompoundPoissonFamily_canonical`.

**Literature-linked results**

- *theorem, close match* — Proves joint increment independence, almost-sure unit jumps, compound Poisson marginal laws, Campbell jump-measure expectations, and almost-sure disjointness of jump times across independent coordinates. (35 declarations; Kingman 1967; Watanabe 1964)

**Sources**: [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Kallenberg 2002](https://doi.org/10.1007/978-1-4757-4015-8), *Foundations of Modern Probability*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*; [Watanabe 1964](https://doi.org/10.4099/jjm1924.34.0_53), *On discontinuous additive functionals and Lévy measures of a Markov process*


### Piecewise Carathéodory Linear Jump-ODEs, Metzler Positivity, and Jump-Grönwall Stability

`PaperLib.Probability.CompoundPoisson.JumpDifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CompoundPoisson/JumpDifferential.lean) · 12 public theorems · 2 definitions · 1,275 lines

This module develops deterministic piecewise-continuous Carathéodory linear differential equations with finitely many jump times $a < \tau_0 < \tau_1 < \dots < \tau_{m-1} \le b$:

1. **Piecewise Carathéodory linear jump-ODE well-posedness (`ODE.piecewiseJumpLinearSol`)**: given measurable essentially integrable coefficients $A \in L^1([a, b], \mathcal{L}(E))$, sorted jump times $\tau : \mathrm{Fin}\, m \to (a, b]$, and operators $B_k \in \mathcal{L}(E)$, constructs recursively the unique right-continuous path solving $$x(t) = x_0 + \int_a^t A(s)(x(s))\,ds + \sum_{\tau_k \le t} B_k\bigl(x(\tau_k-)\bigr),$$ establishes its left limits $x(\tau_k-)$, piecewise integrability, and uniqueness among all jump-integral solutions.
2. **Metzler positivity preservation (`ODE.piecewiseJumpLinearSol_mem_nonnegOrthant`)**: proves orthant invariance $x_0 \ge 0 \implies x(t) \ge 0$ on `EuclideanSpace ℝ ι` for measurable Metzler drift operators ($A_{ij}(t) \ge 0$ a.e. for $i \ne j$) and orthant-preserving jump maps $I + B_k$, using the negative-part energy $\sum_i (\min(x_i(t), 0))^2$ and $L^1$ Grönwall.
3. **Piecewise Grönwall and jump stability (`ODE.norm_sub_le_of_jump_integral_eq`)**: establishes a sharp pathwise stability estimate across continuous segments and jump instants for arbitrary jump-integral evolutions on a Banach space, yielding a priori jump-product bounds and perturbation bounds for jump-ODEs and numerical discretizations.
4. **Non-vacuity and sharpness witnesses**: concrete $2$-dimensional Metzler jump-ODE preserving the nonnegative orthant alongside a negative-off-diagonal counterexample leaving the orthant.

**Main declarations**

- `ODE.isCaratheodoryLipschitzOn_linear_sub`.
- `ODE.piecewiseJumpLinearSol`, `ODE.piecewiseJumpLinearSol_initial`, `ODE.piecewiseJumpLinearLeftVal`, `ODE.piecewiseJumpLinearSol_eq_add_intervalIntegral`, `ODE.tendsto_nhdsLT_piecewiseJumpLinearSol`, `ODE.eqOn_piecewiseJumpLinearSol_of_eq`.
- `ODE.mem_nonnegOrthant_of_caratheodory_metzler`, `ODE.piecewiseJumpLinearSol_mem_nonnegOrthant`.
- `ODE.norm_sub_le_of_jump_integral_eq`, `ODE.norm_piecewiseJumpLinearSol_le`.
- `ODE.metzlerTwoDimPositiveWitness`, `ODE.nonMetzlerLeavesOrthantWitness`.

**Literature-linked results**

- *theorem, close match* — Proves integral-equation well-posedness and left-limit existence for piecewise linear jump-ODEs, nonnegative-orthant preservation for Metzler drifts and orthant-preserving jumps, and piecewise Gronwall stability. (12 declarations; Miller 1975; Pachpatte 1973)

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Farina & Rinaldi 2000](https://doi.org/10.1002/9781118033029), *Positive Linear Systems: Theory and Applications*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Miller 1975](https://doi.org/10.1090/s0002-9904-1975-13643-3), *Differential inequalities and Carathéodory functions*; [Pachpatte 1973](https://doi.org/10.1016/0022-247x(73)90014-0), *A note on Gronwall-Bellman inequality*


### Exponential Product Moments and Small-Interval Bounds for Compound Poisson Families

`PaperLib.Probability.CompoundPoisson.Moment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CompoundPoisson/Moment.lean) · 19 public theorems · 0 definitions · 1,208 lines

This module proves pathwise integrability and exact exponential product moment formulas for compound Poisson jump products and finite independent compound Poisson families:

1. **Product expectations of jump factors (`ProbabilityTheory.integral_prod_range_eq_exp`)**: if $N$ is a rate-$r$ Poisson counting process independent of an i.i.d. jump sequence $(Y_k)_{k \in \mathbb{N}}$ with common law $\mu$ and $f : E \to \mathbb{R}$ is measurable and $\mu$-integrable, then $\prod_{k < N_t} f(Y_k)$ is integrable and $$\mathbb{E}\Bigl[\prod_{k &lt; N_t} f(Y_k)\Bigr] = \exp\bigl(r t (\mathbb{E}[f(Y_0)] - 1)\bigr).$$ Also proves integrability and exponential bounds for nonnegative observables $0 \le f$.
2. **Small-interval increment-indicator × horizon-weight bounds (`ProbabilityTheory.integral_prod_indicator_increments_mul_prod_range_le`, `ProbabilityTheory.integral_indicator_one_le_sub_mul_prod_range_le`, `ProbabilityTheory.integral_indicator_two_intervals_mul_prod_range_le`)**: splitting $N_T$ across any monotone partition $0 = a_0 \le a_1 \le \dots \le a_m = T$ and selecting a subset $S$ of disjoint subintervals, proves that when $f \ge 1$ is $\mu$-integrable with $c := \int f\,d\mu$, $$\mathbb{E}\Bigl[\prod_{i \in S} \mathbf{1}_{\{1 \le N_{a_{i+1}} - N_{a_i}\}} \prod_{k &lt; N_T} f(Y_k)\Bigr] \le \Bigl(\prod_{i \in S} r (a_{i+1} - a_i) c\Bigr) \exp\bigl(r T (c - 1)\bigr).$$
3. **Multidimensional coordinatewise product bounds (`ProbabilityTheory.IsIndepCompoundPoissonFamily.iIndepFun_pair`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integrable_prod_prod_range`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integral_prod_prod_range_eq_exp`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integral_prod_prod_range_le_exp`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integral_prod_indicator_sub_le`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integral_two_intervals_prod_le`)**: lifts the univariate identities and one- and two-interval bounds to products over $j \in \iota$ for any `IsIndepCompoundPoissonFamily N Y r μ P`, plus positive and sharpness witnesses (`ProbabilityTheory.integral_prod_range_dirac_two_witness`, `ProbabilityTheory.not_integrable_prod_range_of_not_integrable`).

**Main declarations**

- `ProbabilityTheory.integrable_prod_range`, `ProbabilityTheory.integral_prod_range_eq_exp`, `ProbabilityTheory.integral_prod_range_le_exp`.
- `ProbabilityTheory.IsPoissonCountingProcess.iIndepFun_three_increments`, `ProbabilityTheory.IsPoissonCountingProcess.iIndepFun_five_increments`, `ProbabilityTheory.integral_prod_indicator_increments_mul_prod_range_le`, `ProbabilityTheory.integral_indicator_one_le_sub_mul_prod_range_le`, `ProbabilityTheory.integral_indicator_two_intervals_mul_prod_range_le`.
- `ProbabilityTheory.IsIndepCompoundPoissonFamily.iIndepFun_pair`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integrable_prod_prod_range`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integral_prod_prod_range_eq_exp`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integral_prod_prod_range_le_exp`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integral_prod_indicator_sub_le`, `ProbabilityTheory.IsIndepCompoundPoissonFamily.integral_two_intervals_prod_le`.
- `ProbabilityTheory.integral_prod_range_dirac_two_witness`, `ProbabilityTheory.not_integrable_prod_range_of_not_integrable`.

**Literature-linked results**

- *theorem, close match* — Proves exact exponential product-moment formulas exp(r t (E[f(Y_0)] - 1)) and small-interval increment-indicator product upper bounds for univariate and independent multidimensional compound Poisson families. (19 declarations; Kingman 1967; Watanabe 1964)

**Sources**: [Kingman 1992](https://doi.org/10.1093/oso/9780198536932.001.0001), *Poisson Processes*; [Applebaum 2009](https://doi.org/10.1017/cbo9780511809781), *Lévy Processes and Stochastic Calculus*; [Brémaud 1981](https://doi.org/10.1007/978-1-4684-9477-8), *Point Processes and Queues*; [Kingman 1967](https://doi.org/10.2140/pjm.1967.21.59), *Completely random measures*; [Watanabe 1964](https://doi.org/10.4099/jjm1924.34.0_53), *On discontinuous additive functionals and Lévy measures of a Markov process*


