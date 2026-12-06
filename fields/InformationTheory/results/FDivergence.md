# F Divergence

Area `PaperLib.InformationTheory.FDivergence` of DeepMind's PaperLib: 16 modules, 418 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 41 | Csiszár and Ali–Silvey $f$-Divergences |
| `Bernoulli` | 34 | Binary and Bernoulli $f$-Divergences |
| `Collision` | 30 | Symmetric Collision Divergence |
| `Contraction` | 28 | Hellinger-$p$, Hockey-Stick Divergences, Strong Data Processing, and Contraction |
| `Convexity` | 7 | Strict Zero Characterization and Joint Convexity of $f$-Divergences |
| `Csiszar` | 33 | Csiszár's General $f$-Divergence, Perspective Integrals, and Kernel Decomposition |
| `Finite` | 35 | Finite-Alphabet $f$-Divergences, Convexity, and Proportional Minimization |
| `FiniteExt` | 16 | Finite-Alphabet $f$-Divergences and Asymptotic Range Bounds |
| `Kernel` | 8 | Kernel Disintegration and Bernoulli Monotonicity for $f$-Divergences |
| `KernelExt` | 10 | Kernel Disintegration and Randomized Data Processing for $f$-Divergences |
| `MutualInformation` | 42 | Csiszár $f$-Mutual Information, Data Processing, and Diagonal Extrema |
| `Perspective` | 33 | Perspective Csiszár $f$-Divergences on Arbitrary Probability Measures |
| `Tensorization` | 6 | $\chi^2$ SDPI Tensorisation and Binary Symmetric Channel Contraction |
| `TriangularDiscrimination` | 15 | Vincze–Le Cam Triangular Discrimination |
| `Variational` | 28 | Variational Duality, Event Bounds, and Nested Hölder Inequalities for $f$-Divergences |
| `VariationalDuality` | 52 | Variational Duality for Csiszár $f$-Divergences |

### Csiszár and Ali–Silvey $f$-Divergences

`PaperLib.InformationTheory.FDivergence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Basic.lean) · 41 public theorems · 6 definitions · 1,103 lines

Flags: 1 formalization caveat

This module develops measure-theoretic Csiszár / Ali–Silvey $f$-divergences $D_f(\mu \Vert \nu)$ valued in `ℝ≥0∞` for convex generators $f : (0, \infty) \to \mathbb{R}$ satisfying $f(1) = 0$.

**Main declarations**

- `InformationTheory.fDivSubgrad`, `InformationTheory.fDivSubgrad_spec`: canonical left-derivative subgradient of $f$ at $1$ and global supporting-line inequality on $(0, \infty)$.
- `InformationTheory.fDivAtZero`, `InformationTheory.tendsto_fDivAtZero`, `InformationTheory.fDivAtZero_ne_bot`: right-hand boundary limit $f(0^+) \in (-\infty, +\infty]$.
- `InformationTheory.fDivShifted`, `InformationTheory.fDivIntegrand`, `InformationTheory.measurable_fDivShifted`, `InformationTheory.lowerSemicontinuousOn_fDivShifted`, `InformationTheory.fDivShifted_eq_iSup_affine`: extended-nonnegative shifted integrand on `ℝ`, regularity, and countable rational supporting-envelope representation.
- `InformationTheory.fDiv`, `InformationTheory.lintegral_fDivShifted_eq_of_ac`, `InformationTheory.fDiv_eq_lintegral_of_subgrad`, `InformationTheory.fDiv_eq_lintegral_of_nonneg`: Csiszár $f$-divergence, subgradient invariance, and direct unshifted integral formula for nonnegative right-continuous generators.
- `InformationTheory.fDiv_eq_of_rnDeriv_comp_ae`, `InformationTheory.fDiv_trim_le`, `InformationTheory.fDiv_map_le`, `InformationTheory.fDiv_compProd_left`, `InformationTheory.fDiv_comp_right_le`, `InformationTheory.fDiv_eq_of_mutual_kernel`: likelihood-ratio law invariance, data-processing inequalities, and Blackwell kernel invariance.
- `InformationTheory.monotone_fDiv_trim`, `InformationTheory.tendsto_fDiv_trim_iSup`, `InformationTheory.tendsto_fDiv_trim_of_iSup_eq`: upward filtration monotonicity and convergence.
- `InformationTheory.fDiv_abs_sub_one_div_two`, `InformationTheory.fDiv_mul_log`, `InformationTheory.fDiv_sqrt_sub_one_sq`, `InformationTheory.fDiv_sub_one_sq`: exact bridges to `tvDist`, `klDiv`, `hellingerSq`, and `chiSqDiv`.
- `InformationTheory.exists_bool_fDiv_pos_lt_top`, `InformationTheory.exists_bool_fDiv_neg_log_eq_top`: Bernoulli non-vacuity and infinite-boundary witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Left-derivative subgradient at 1, boundary limit f(0⁺), nonnegative shifted generator f(t) - a(t - 1), and Csiszár / Ali-Silvey f-divergence D_f(μ ‖ ν). (5 declarations; Csiszár 1967; Ali & Silvey 1966; Liese & Vajda 2006)
- *theorem, exact match* — Data processing inequality under σ-algebra restriction, measurable maps, and Markov kernels; monotone convergence along generating filtrations; and exact recovery of total variation, KL, squared Hellinger, and Pearson χ² divergences. (9 declarations; Csiszár 1967; Ali & Silvey 1966; Liese & Vajda 2006; Sason & Verdú 2016)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Ali & Silvey 1966](https://doi.org/10.1111/j.2517-6161.1966.tb00626.x), *A General Class of Coefficients of Divergence of One Distribution from Another*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Binary and Bernoulli $f$-Divergences

`PaperLib.InformationTheory.FDivergence.Bernoulli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Bernoulli.lean) · 34 public theorems · 4 definitions · 677 lines

This module develops scalar binary Csiszár / Ali–Silvey $f$-divergences `InformationTheory.binaryFDiv` on `unitInterval`, establishing boundary and symmetry identities, bridges to `InformationTheory.binaryKL` and `InformationTheory.chiSqDiv`, Markov-kernel monotonicity, lower semicontinuity, and closedness of sublevel sets, closed sublevel interval endpoints `InformationTheory.binaryFDivSublevelInf` and `InformationTheory.binaryFDivSublevelSup`, threshold divergence `InformationTheory.thresholdFDiv` and one-sided inversion, binary Pinsker sublevel bounds, and closed-form Pearson $\chi^2$ sublevel endpoint formulas.

**Main declarations**

- `InformationTheory.binaryFDiv`, `InformationTheory.binaryFDiv_def`, `InformationTheory.binaryFDiv_self`, `InformationTheory.binaryFDiv_symm`, `InformationTheory.binaryFDiv_zero_right`, `InformationTheory.binaryFDiv_one_right`, `InformationTheory.binaryFDiv_mul_log`, `InformationTheory.binaryFDiv_sub_one_sq`, `InformationTheory.binaryFDiv_sub_one_sq_of_pos_of_lt_one`, `InformationTheory.binaryFDiv_of_pos_of_lt_one`: binary $f$-divergence on `unitInterval`, symmetry, boundary evaluations, interior decomposition, and KL / $\chi^2$ specializations.
- `InformationTheory.binaryFDiv_le_of_le_of_le`, `InformationTheory.binaryFDiv_le_of_le_of_le'`, `InformationTheory.monotoneOn_binaryFDiv_Ici`, `InformationTheory.antitoneOn_binaryFDiv_Iic`: Bernoulli monotonicity on `[q, 1]` and antitonicity on `[0, q]`.
- `InformationTheory.lowerSemicontinuous_binaryFDiv`, `InformationTheory.isClosed_binaryFDiv_sublevel`, `InformationTheory.binaryFDivSublevelInf`, `InformationTheory.binaryFDivSublevelSup`, `InformationTheory.binaryFDivSublevelInf_def`, `InformationTheory.binaryFDivSublevelSup_def`, `InformationTheory.binaryFDivSublevelInf_mem_Icc`, `InformationTheory.binaryFDivSublevelSup_mem_Icc`, `InformationTheory.binaryFDivSublevelInf_le_self`, `InformationTheory.self_le_binaryFDivSublevelSup`, `InformationTheory.binaryFDivSublevelInf_le_of_le`, `InformationTheory.le_binaryFDivSublevelSup_of_le`, `InformationTheory.binaryFDiv_binaryFDivSublevelInf_le`, `InformationTheory.binaryFDiv_binaryFDivSublevelSup_le`, `InformationTheory.mem_Icc_binaryFDivSublevel_iff`: lower semicontinuity and exact closed sublevel interval characterization.
- `InformationTheory.thresholdFDiv`, `InformationTheory.thresholdFDiv_def`, `InformationTheory.thresholdFDiv_of_le`, `InformationTheory.thresholdFDiv_of_gt`, `InformationTheory.le_of_binaryFDiv_le_of_lt_thresholdFDiv`: threshold divergence and one-sided inversion.
- `InformationTheory.abs_sub_le_sqrt_of_binaryFDiv_mul_log_le`, `InformationTheory.sub_sqrt_le_binaryFDivSublevelInf_mul_log`: binary Pinsker sublevel bounds.
- `InformationTheory.binaryFDivSublevelInf_sub_one_sq_quarter_half`, `InformationTheory.binaryFDivSublevelSup_sub_one_sq_quarter_half`: closed-form Pearson $\chi^2$ sublevel endpoint witnesses.

**Literature-linked results**

- *theorem, exact match* — Binary f-divergence d_f(p ‖ q), lower/upper sublevel interval endpoints, and one-sided threshold divergence. (4 declarations; Liese & Vajda 2006; Sason & Verdú 2016)
- *theorem, exact match* — Symmetry, binary KL and χ² specializations, closed-interval characterization of sublevel sets, and binary Pinsker bound. (5 declarations; Liese & Vajda 2006; Sason & Verdú 2016)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Symmetric Collision Divergence

`PaperLib.InformationTheory.FDivergence.Collision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Collision.lean) · 30 public theorems · 2 definitions · 842 lines

Flags: 1 formalization caveat

This module develops the symmetric collision divergence $D_{\mathrm{coll}}(\mu, \nu)$ on arbitrary measurable spaces, its convex Csiszár generator, its dominating-measure and `withDensity` representations, its exact midpoint Pearson $\chi^2$ and direct $f$-divergence bridges, endpoint characterizations, unconditional data-processing inequalities, and explicit discrete and continuous examples.

**Main declarations**

- `InformationTheory.collisionDivGen`, `InformationTheory.collisionDivGen_def`, `InformationTheory.collisionDivGen_zero`, `InformationTheory.collisionDivGen_one`, `InformationTheory.collisionDivGen_nonneg`, `InformationTheory.collisionDivGen_eq_sub_add_inv`, `InformationTheory.convexOn_collisionDivGen`, `InformationTheory.continuousOn_collisionDivGen_Ici`, `InformationTheory.measurable_collisionDivGen`: the convex collision divergence generator $f_{\mathrm{coll}}(t) = (t - 1)^2 / (2(t + 1))$ on $[0, \infty)$.
- `InformationTheory.collisionDiv`, `InformationTheory.collisionDiv_def`, `InformationTheory.collisionDiv_symm`, `InformationTheory.collisionDiv_self`, `InformationTheory.collisionDiv_nonneg`, `InformationTheory.collisionDiv_le_one`, `InformationTheory.collisionDiv_mem_Icc`: unconditional symmetric collision divergence taking values in $[0, 1]$ on probability measures.
- `InformationTheory.collisionDiv_eq_integral_of_ac`, `InformationTheory.collisionDiv_eq_one_sub_integral`, `InformationTheory.collisionDiv_eq_integral_of_withDensity`, `InformationTheory.collisionDiv_eq_one_sub_integral_of_withDensity`, `InformationTheory.collisionDiv_eq_integral_sub_of_withDensity`: dominating-measure invariance and explicit `withDensity` integral identities.
- `InformationTheory.ennreal_ofReal_collisionDiv_eq_chiSqDiv`, `InformationTheory.ennreal_ofReal_collisionDiv_eq_fDiv_midpoint`, `InformationTheory.ennreal_ofReal_collisionDiv_eq_fDiv_of_ac`: exact midpoint Pearson $\chi^2$ keystone bridge and direct $f$-divergence representation under absolute continuity.
- `InformationTheory.collisionDiv_eq_zero_iff`, `InformationTheory.collisionDiv_eq_one_iff`: characterizations of equality and mutual singularity for probability measures.
- `InformationTheory.collisionDiv_trim_le`, `InformationTheory.collisionDiv_map_le`, `InformationTheory.collisionDiv_comp_le`, `InformationTheory.collisionDiv_eq_of_mutual_kernel`: unconditional data-processing inequalities and Blackwell mutual-kernel invariance.
- `InformationTheory.collisionDiv_bernoulli_quarter_half`, `InformationTheory.collisionDiv_uniform_Icc_zero_two_one_three`: discrete Bernoulli and continuous Lebesgue-density examples in $(0, 1)$, plus orthogonal Dirac separation.

**Literature-linked results**

- *theorem, exact match* — Convex generator (t - 1)² / (2(t + 1)) and symmetric collision divergence integrated against μ + ν. (2 declarations; Topsøe 2000; Liese & Vajda 2006; Sason & Verdú 2016)
- *theorem, exact match* — Convexity of the generator, equality with midpoint χ² divergence, zero/unit characterizations (equality vs. mutual singularity), and Markov-kernel data processing inequality. (6 declarations; Topsøe 2000; Liese & Vajda 2006; Sason & Verdú 2016)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Topsøe 2000](https://doi.org/10.1109/18.850703), *Some inequalities for information divergence and related measures of discrimination*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Hellinger-$p$, Hockey-Stick Divergences, Strong Data Processing, and Contraction

`PaperLib.InformationTheory.FDivergence.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Contraction.lean) · 28 public theorems · 6 definitions · 1,083 lines

Flags: 1 formalization caveat

Hellinger-$p$ divergences ($p > 1$), generalized hockey-stick divergences $E_{\gamma,\zeta}$, SDPI contraction coefficients $\eta_\varphi(\mu, \kappa)$ and $\eta_\varphi(\kappa)$, and Dobrushin's contraction theorem $\eta_\varphi(\kappa) \le \vartheta(\kappa)$.

**Main declarations**

- Hellinger-$p$: `InformationTheory.hellingerDiv`, `InformationTheory.mul_hellingerDiv_add_one_eq_hellingerIntegral`, `InformationTheory.hellingerDiv_eq_div_sub_one_hellingerIntegral`, `InformationTheory.hellingerDiv_two_eq_chiSqDiv`, `InformationTheory.hellingerDiv_comp_right_le`, `InformationTheory.renyiDiv_ofReal_eq_log_hellingerDiv`.
- Hockey-stick: `InformationTheory.genHockeyStickDiv`, `InformationTheory.genHockeyStickDiv_eq_iSup`, `InformationTheory.genHockeyStickDiv_le_min`, `InformationTheory.genHockeyStickDiv_one_one_eq_tvDist`, `InformationTheory.genHockeyStickDiv_one_eq_tvDist_sub`, `InformationTheory.genHockeyStickDiv_comp_right_le`.
- SDPI & Dobrushin: `InformationTheory.fDivSDPIAt`, `InformationTheory.fDivSDPI`, `InformationTheory.fDiv_comp_right_le_mul_fDivSDPIAt`, `InformationTheory.fDiv_comp_right_le_mul_fDivSDPI`, `InformationTheory.fDiv_comp_right_le_dobrushinCoeff`, `InformationTheory.fDivSDPI_le_dobrushinCoeff`.

**Literature-linked results**

- *theorem, exact match* — Hellinger-p divergence, generalized hockey-stick divergence, input-dependent SDPI coefficient η_φ(μ, κ), and channel SDPI coefficient η_φ(κ). (4 declarations; Liese & Vajda 2006; Sason & Verdú 2016; Raginsky 2016; Polyanskiy & Wu 2017)
- *theorem, exact match* — Hellinger-Rényi bridge, SDPI contraction inequality, and Dobrushin's universal upper bound η_φ(κ) ≤ ϑ(κ) for all f-divergences. (6 declarations; Dobrushin 1956; Del Moral, Ledoux & Miclo 2003; Raginsky 2016; Polyanskiy & Wu 2017)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*; [Raginsky 2016](https://doi.org/10.1109/tit.2016.2549542), *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*; [Polyanskiy & Wu 2017](https://doi.org/10.1007/978-1-4939-7005-6_7), *Strong Data-Processing Inequalities for Channels and Bayesian Networks*; [Dobrushin 1956](https://doi.org/10.1137/1101006), *Central Limit Theorem for Nonstationary Markov Chains. I*; [Del Moral, Ledoux & Miclo 2003](https://doi.org/10.1007/s00440-003-0270-6), *On contraction properties of Markov kernels*


### Strict Zero Characterization and Joint Convexity of $f$-Divergences

`PaperLib.InformationTheory.FDivergence.Convexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Convexity.lean) · 7 public theorems · 0 definitions · 386 lines

This module establishes the measure-theoretic zero characterization and mixture convexity properties for Csiszár / Ali–Silvey $f$-divergences `InformationTheory.fDiv` on arbitrary measurable spaces:

1. **Strict zero characterization**: when a convex generator $f : (0, \infty) \to \mathbb{R}$ with $f(1) = 0$ admits a strict supporting line at $1$ (`HasStrictSupportingLineAtOne f`), $D_f(\mu \Vert \nu) = 0$ for probability measures $\mu, \nu$ holds if and only if $\mu = \nu$.
2. **Joint and marginal convexity**: for probability measures $\mu_1, \mu_2, \nu_1, \nu_2$ and convex weights $a, b \in \mathbb{R}_{\ge 0}$ with $a + b = 1$, $D_f(a \mu_1 + b \mu_2 \Vert a \nu_1 + b \nu_2) \le a D_f(\mu_1 \Vert \nu_1) + b D_f(\mu_2 \Vert \nu_2)$, yielding convexity in each argument as immediate corollaries as well as finite-mixture convexity.
3. **Concrete witnesses**: strict mixture gap and sharpness of the strict-supporting-line condition on `Bool`.

**Main declarations**

- `InformationTheory.fDiv_eq_zero_iff`: equality $D_f(\mu \Vert \nu) = 0 \iff \mu = \nu$ under `HasStrictSupportingLineAtOne f`.
- `InformationTheory.fDiv_smul_add_smul_le_add`: joint convexity of `fDiv` in $(\mu, \nu)$.
- `InformationTheory.fDiv_mix_left_le`, `InformationTheory.fDiv_mix_right_le`: convexity of `fDiv` in its first and second arguments separately.
- `InformationTheory.fDiv_finset_sum_le`: finite-mixture joint convexity of `fDiv`.
- `InformationTheory.exists_bool_fDiv_mix_strict_lt`, `InformationTheory.exists_bool_fDiv_flat_zero_of_ne`: concrete witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — D_f(μ ‖ ν) = 0 iff μ = ν under a strict supporting line at 1, and joint convexity of (μ, ν) ↦ D_f(μ ‖ ν). (5 declarations; Csiszár 1967; Ali & Silvey 1966; Liese & Vajda 2006)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Ali & Silvey 1966](https://doi.org/10.1111/j.2517-6161.1966.tb00626.x), *A General Class of Coefficients of Divergence of One Distribution from Another*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*


### Csiszár's General $f$-Divergence, Perspective Integrals, and Kernel Decomposition

`PaperLib.InformationTheory.FDivergence.Csiszar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Csiszar.lean) · 33 public theorems · 3 definitions · 1,316 lines

This module extends `PaperLib.InformationTheory.FDivergence.Basic` to Csiszár's general measure-theoretic $f$-divergence on arbitrary pairs of measures without assuming absolute continuity $\mu \ll \nu$. When the shifted generator $t \mapsto f(t) - a(t - 1)$ has a finite recession slope $f'(\infty) < \infty$ (as for reverse Kullback–Leibler divergence $f(t) = -\log t$, total variation $f(t) = \lvert t - 1\rvert / 2$, and squared Hellinger distance $f(t) = (\sqrt{t} - 1)^2$), Csiszár's $f$-divergence weights the singular mass $\mu_{\mathrm{s}}(\Omega)$ by the recession slope rather than defaulting to $+\infty$.

**Main declarations**

- `InformationTheory.fDivSubgrad_eq_of_hasDerivAt`: identifies `fDivSubgrad f` with the derivative at $1$ whenever a convex generator $f$ is differentiable at $1$.
- `InformationTheory.fDivRecession`, `InformationTheory.fDivRecession_eq_iSup_rat`: canonical shifted recession slope at $+\infty$ and its countable rational right-slope envelope.
- `InformationTheory.csiszarPerspective`, `InformationTheory.measurable_csiszarPerspective`, `InformationTheory.csiszarPerspective_smul`, `InformationTheory.csiszarPerspective_eq_iSup_affine`: nonnegative homogeneous perspective integrand on $\mathbb{R}^2$, measurability, positive homogeneity, and countable affine supremum representation.
- `InformationTheory.csiszarFDiv`, `InformationTheory.csiszarFDiv_of_ac`, `InformationTheory.csiszarFDiv_eq_lintegral_of_ac`, `InformationTheory.csiszarFDiv_eq_lintegral_add`: Csiszár's general $f$-divergence via Lebesgue decomposition and its invariance with respect to any dominating $\sigma$-finite measure $\xi$ (in particular $\xi = \mu + \nu$).
- `InformationTheory.csiszarFDiv_mul_log`, `InformationTheory.csiszarFDiv_neg_log`, `InformationTheory.csiszarFDiv_abs_sub_one_div_two`, `InformationTheory.csiszarFDiv_sqrt_sub_one_sq`, `InformationTheory.csiszarFDiv_sub_one_sq`: unconditional bridges (without $\mu \ll \nu$) to forward and reverse `klDiv`, `etvDist`, `hellingerSq`, and `chiSqDiv`.
- `InformationTheory.csiszarFDiv_trim_le`, `InformationTheory.csiszarFDiv_map_le`, `InformationTheory.csiszarFDiv_compProd_left`, `InformationTheory.csiszarFDiv_prod_right`, `InformationTheory.csiszarFDiv_comp_right_le`, `InformationTheory.csiszarFDiv_eq_of_mutual_kernel`: unconditional data-processing inequalities, Markov dilation invariance, and Blackwell invariance.
- `InformationTheory.measurable_csiszarFDiv_kernel`, `InformationTheory.csiszarFDiv_compProd_right`, `InformationTheory.csiszarFDiv_compProd_const_right`: measurability of fiberwise Csiszár $f$-divergences and conditional / prior-mixture decomposition for composition-product measures.
- `InformationTheory.csiszarFDiv_neg_log_bernoulli_half_one`, `InformationTheory.exists_bool_not_ac_csiszarFDiv_pos_lt_top`: non-absolutely-continuous Bernoulli witnesses on `Bool` where `fDiv` is `⊤` while `csiszarFDiv` is finite and positive.

**Literature-linked results**

- *theorem, exact match* — Recession slope f'(∞), positively homogeneous Csiszár perspective function, and Lebesgue-decomposed general f-divergence ∫ f(dμ/dν) dν + f'(∞) μ_s(Ω). (3 declarations; Csiszár 1967; Liese & Vajda 2006)
- *theorem, exact match* — Data processing inequalities and composition-product disintegration for general (possibly non-absolutely-continuous) Csiszár f-divergences. (5 declarations; Csiszár 1967; Liese & Vajda 2006)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*


### Finite-Alphabet $f$-Divergences, Convexity, and Proportional Minimization

`PaperLib.InformationTheory.FDivergence.Finite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Finite.lean) · 35 public theorems · 2 definitions · 930 lines

This module specializes measure-theoretic Csiszár / Ali–Silvey $f$-divergences (`fDiv`) to probability mass functions (`PMF V`), establishing discrete sum representations, U-shape monotonicity and convexity of `fDivShifted`, first-argument mixture convexity, strict zero characterization via strict supporting lines at unity, continuity and compact sublevel sets on supported simplex faces, and subset Jensen inequalities with proportional equality criteria.

**Main declarations**

- `InformationTheory.pmfFDiv`, `InformationTheory.pmfFDiv_def`, `InformationTheory.pmfFDiv_self`, `InformationTheory.pmfFDiv_of_not_support_subset`, `InformationTheory.pmfFDiv_eq_fDiv`, `InformationTheory.pmfFDiv_mul_log_eq_klDiv`, `InformationTheory.pmfFDiv_mul_log_eq_klDiv_toMeasure`: `PMF` $f$-divergence and KL bridges.
- `InformationTheory.pmfFDiv_eq_sum_fDivShifted`, `InformationTheory.pmfFDiv_eq_sum_fDivIntegrand`, `InformationTheory.pmfFDiv_real_sum_nonneg`, `InformationTheory.pmfFDiv_eq_ofReal_sum`: finite-sum representations and nonnegativity.
- `InformationTheory.antitoneOn_fDivShifted_Icc_zero_one`, `InformationTheory.monotoneOn_fDivShifted_Ici_one`, `InformationTheory.fDivShifted_convexOn_Ici`, `InformationTheory.pmfFDiv_le_of_between`, `InformationTheory.pmfFDiv_mix_le`: monotonicity, convexity, and betweenness contraction.
- `InformationTheory.HasStrictSupportingLineAtOne`, `InformationTheory.hasStrictSupportingLineAtOne_of_strictConvexOn`, `InformationTheory.pmfFDiv_eq_zero_iff`: strict supporting line and zero characterization.
- `InformationTheory.pmfFDiv_toPMF_eq_sum`, `InformationTheory.continuousOn_pmfFDiv_probDist`, `InformationTheory.isCompact_pmfFDiv_sublevel`: continuity and compact sublevels on `IsProbDist`.
- `InformationTheory.strictConvexOn_Ici_of_convexOn_Ici_of_strictConvexOn_Ioi`, `InformationTheory.sum_mul_f_div_le`, `InformationTheory.sum_mul_f_div_eq_iff`, `InformationTheory.sum_mul_fDivShifted_le`: subset Jensen inequalities and proportionality.
- `InformationTheory.pmfFDiv_sub_one_sq_fin_two_witness`, `InformationTheory.exists_bool_pmfFDiv_pos_lt_top`, `InformationTheory.exists_fin_three_proportional_min_witness`: concrete finite witnesses.

**Literature-linked results**

- *theorem, exact match* — Discrete probability-mass-function f-divergence and strict supporting-line condition at t = 1. (2 declarations; Csiszár 1967; Liese & Vajda 2006)
- *theorem, exact match* — Identification with measure-theoretic fDiv, discrete KL specialization, compact sublevel sets, and log-sum / Csiszár proportional-minimization inequality. (6 declarations; Csiszár 1967; Liese & Vajda 2006)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*


### Finite-Alphabet $f$-Divergences and Asymptotic Range Bounds

`PaperLib.InformationTheory.FDivergence.FiniteExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/FiniteExt.lean) · 16 public theorems · 3 definitions · 666 lines

This module specializes measure-theoretic Csiszár $f$-divergences (`InformationTheory.fDiv`) to finite measurable singleton spaces, establishes the universal asymptotic upper bound `InformationTheory.fDivMax` ($\mathsf{D}_m(f) = f(0^+) + \lim_{t \to \infty} f(t) / t$), and proves strict interior containment $D_f(\mu \Vert \nu) < \mathsf{D}_m(f)$ for absolutely continuous distributions on finite alphabets whenever $\mathsf{D}_m(f) > 0$.

**Main declarations**

- `InformationTheory.fDivAsymptoticSlope`, `InformationTheory.fDivMaxEReal`, `InformationTheory.fDivMax`: asymptotic slope $\lim_{t \to \infty} (f(t) - f(1)) / (t - 1)$ and upper range bound $\mathsf{D}_m(f) = f(0^+) + \lim_{t \to \infty} f(t) / t$ in `EReal` and `ℝ≥0∞`.
- `InformationTheory.fDivMax_eq_of_tendsto`, `InformationTheory.fDivMax_eq_top_of_tendsto`: exact evaluation of `fDivMax f` from the right-hand limit at `0` and linear growth rate at `∞`.
- `InformationTheory.fDiv_le_fDivMax`: universal upper bound $D_f(\mu \Vert \nu) \le \mathsf{D}_m(f)$ for all probability measures $\mu \ll \nu$ on any measurable space.
- `InformationTheory.fDiv_eq_ofReal_sum_of_ac`, `InformationTheory.fDiv_lt_top_of_ac`, `InformationTheory.fDiv_PMF_eq_ofReal_sum`: exact finite-alphabet summation formulas and finiteness for continuous convex generators on $[0, \infty)$.
- `InformationTheory.fDiv_lt_fDivMax_of_pos`: strict inequality $D_f(\mu \Vert \nu) < \mathsf{D}_m(f)$ on finite alphabets whenever $\mathsf{D}_m(f) > 0$.

**Literature-linked results**

- *theorem, exact match* — Asymptotic recession slope and universal maximum f-divergence value f(0⁺) + f'(∞). (3 declarations; Liese & Vajda 2006; Sason & Verdú 2016)
- *theorem, exact match* — Universal upper bound D_f(μ ‖ ν) ≤ f(0⁺) + f'(∞) and strict inequality for mutually absolutely continuous finite-alphabet distributions. (3 declarations; Liese & Vajda 2006; Sason & Verdú 2016)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Kernel Disintegration and Bernoulli Monotonicity for $f$-Divergences

`PaperLib.InformationTheory.FDivergence.Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Kernel.lean) · 8 public theorems · 0 definitions · 422 lines

This module establishes measurability and composition-product disintegration of Csiszár $f$-divergences along Markov and finite kernels, together with convexity of the canonical shifted integrand and one-sided monotonicity and parameter-inversion bounds for Bernoulli distributions.

**Main declarations**

- `InformationTheory.measurable_fDiv`: Borel measurability of `a ↦ fDiv f (κ a) (η a)` for finite kernels into a countably generated space (or from a countable space).
- `InformationTheory.fDiv_compProd_right`: kernel disintegration `fDiv f (μ ⊗ₘ κ) (μ ⊗ₘ η) = ∫⁻ a, fDiv f (κ a) (η a) ∂μ`.
- `InformationTheory.fDiv_compProd_prod`: product specialization `fDiv f (μ ⊗ₘ κ) (μ.prod Q) = ∫⁻ a, fDiv f (κ a) Q ∂μ`.
- `InformationTheory.fDivIntegrand_convex_comb`: convexity of `fDivIntegrand f` on `[0, ∞)`.
- `InformationTheory.fDiv_bernoulliMeasure_mono_left_of_le`: monotonicity of `q ↦ fDiv f (bernoulliMeasure true false q) (bernoulliMeasure true false p)` for `p ≤ q ≤ r`.
- `InformationTheory.fDiv_bernoulliMeasure_antitone_left_of_le`: antitonicity of `q ↦ fDiv f (bernoulliMeasure true false q) (bernoulliMeasure true false p)` for `r ≤ q ≤ p`.
- `InformationTheory.bernoulliMeasure_lt_of_fDiv_lt`: strict upper-tail parameter inversion `(r : ℝ) < q` from a strict Bernoulli $f$-divergence bound.
- `InformationTheory.exists_bernoulli_fDiv_strictMono_witness`: explicit non-vacuity witness on `Bool` for `f(t) = (t - 1) ^ 2`.

**Literature-linked results**

- *theorem, exact match* — Measurability of kernel f-divergences, composition-product disintegration formula, and one-sided monotonicity for Bernoulli laws. (5 declarations; Csiszár 1967; Liese & Vajda 2006; Fritz 2020)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Fritz 2020](https://doi.org/10.1016/j.aim.2020.107239), *A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics*


### Kernel Disintegration and Randomized Data Processing for $f$-Divergences

`PaperLib.InformationTheory.FDivergence.KernelExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/KernelExt.lean) · 10 public theorems · 1 definitions · 271 lines

This module develops randomized-kernel data-processing inequalities, Radon–Nikodym measurability and right-hand composition-product disintegration for Csiszár / Ali–Silvey $f$-divergences, and bounded-loss interval attainment for Rockafellar–Uryasev Expected Shortfall.

**Main declarations**

- `ProbabilityTheory.Kernel.randomized`, `ProbabilityTheory.Kernel.randomized_def`, `ProbabilityTheory.Kernel.randomized_apply`, `ProbabilityTheory.Kernel.randomized_compMeasure`, `InformationTheory.fDiv_randomized_comp_le`, `InformationTheory.fDiv_map_prod_le`: randomized Markov kernels induced by an auxiliary measure `ν` and a measurable map `Φ : X × U → Y`, pushforward representation, and randomized data-processing inequalities.
- `ProbabilityTheory.Kernel.fDiv_eq_lintegral_of_ac`, `ProbabilityTheory.Kernel.measurable_fDiv`, `InformationTheory.fDiv_compProd_right`, `InformationTheory.fDiv_compProd_prod_const`: Radon–Nikodym integral representation, kernel measurability under `CountableOrCountablyGenerated`, and right-hand composition-product disintegration for `fDiv`.
- `ProbabilityTheory.rvValueAtRisk_mem_Icc`, `ProbabilityTheory.rvExpectedShortfall_eq_sInf_Icc`: bounded-loss Value-at-Risk range containment and compact-interval Rockafellar–Uryasev variational attainment for `rvExpectedShortfall`.

**Literature-linked results**

- *theorem, exact match* — Randomized Markov kernel obtained by integrating a seed-indexed kernel family. (1 declaration; Csiszár 1967; Fritz 2020)
- *theorem, exact match* — Data processing inequality under randomized kernels and right-hand composition-product disintegration. (4 declarations; Csiszár 1967; Liese & Vajda 2006; Fritz 2020)
- *theorem, exact match* — Rockafellar-Uryasev variational infimum representation of Expected Shortfall (CVaR) restricted to the essential range interval of a bounded loss. (2 declarations; Rockafellar & Uryasev 2002)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Fritz 2020](https://doi.org/10.1016/j.aim.2020.107239), *A synthetic approach to Markov kernels, conditional independence and theorems on sufficient statistics*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Rockafellar & Uryasev 2002](https://doi.org/10.1109/cifer.2000.844598), *Conditional value-at-risk: optimization algorithms and applications*


### Csiszár $f$-Mutual Information, Data Processing, and Diagonal Extrema

`PaperLib.InformationTheory.FDivergence.MutualInformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/MutualInformation.lean) · 42 public theorems · 2 definitions · 1,134 lines

This module develops measure-theoretic $f$-mutual information `InformationTheory.fMutualInfo` and `InformationTheory.fMutualInfoRV` as the Csiszár $f$-divergence $D_f(\rho \Vert \rho_1 \otimes \rho_2)$ between a joint probability measure and the product of its marginals. It establishes coordinate-swap symmetry, exact bridges to Shannon mutual information, total variation, Pearson $\chi^2$, and squared Hellinger distance, measurable-map and Markov-kernel data-processing inequalities, conditional-kernel reduction on countable spaces to the diagonal coupling, explicit finite-sum representations, an unconditional atom-mass ceiling, sharp diagonal maximization under $\varphi$-concavity on $(0, 1]$, full-support $\chi^2$ diagonal invariance, and a convex non-$\varphi$-concave cubic witness exceeding the uniform diagonal value.

**Main declarations**

- `InformationTheory.fMutualInfo`, `InformationTheory.fMutualInfoRV`, `InformationTheory.fMutualInfo_zero`, `InformationTheory.fMutualInfo_prod`, `InformationTheory.fMutualInfo_swap`, `InformationTheory.fMutualInfoRV_comm`: definitions, zero/product vanishing, and coordinate-swap symmetry.
- `InformationTheory.fMutualInfo_mul_log`, `InformationTheory.fMutualInfo_abs_sub_one_div_two`, `InformationTheory.fMutualInfo_sub_one_sq`, `InformationTheory.fMutualInfo_sqrt_sub_one_sq`: canonical specialization bridges to `mutualInfo`, `probTvDist`, `chiSqDiv`, and `hellingerSq`.
- `InformationTheory.fMutualInfo_parallelComp_le`, `InformationTheory.fMutualInfo_kernel_fst_le`, `InformationTheory.fMutualInfo_kernel_snd_le`, `InformationTheory.fMutualInfo_map_prodMap_le`, `InformationTheory.fMutualInfoRV_comp_le`: Markov-kernel and measurable-map data-processing inequalities.
- `InformationTheory.absolutelyContinuous_fst_prod_snd`, `InformationTheory.fMutualInfo_le_self_fst`, `InformationTheory.fMutualInfo_eq_sum_of_support`, `InformationTheory.fMutualInfo_eq_sum_of_fintype`, `InformationTheory.fMutualInfo_map_diag_eq_sum`: countable/finite product absolute continuity, conditional-kernel diagonal dominance, and explicit finite-sum identities.
- `InformationTheory.secant_sub_zero_div_mono`, `InformationTheory.fMutualInfo_le_of_forall_fst_singleton_ge`, `InformationTheory.fMutualInfo_uniformOn_diag`, `InformationTheory.fMutualInfo_diag_le_of_concaveOn`, `InformationTheory.fMutualInfo_le_of_concaveOn_fin`: secant monotonicity, unconditional atom-mass ceiling, and sharp uniform diagonal bound under concavity of $\varphi(p) = p^2 (f(1/p) - f(0))$.
- `InformationTheory.probTvDist_fst_prod_snd_le_of_fin`, `InformationTheory.mutualInfo_le_ofReal_log_of_fin`, `InformationTheory.chiSqDiv_fst_prod_snd_le_of_fin`, `InformationTheory.chiSqDiv_diag_eq_of_forall_singleton_pos`, `InformationTheory.chiSqDiv_diag_dirac_finTwo`, `InformationTheory.fMutualInfo_cubic_finTwo_counterexample`: specializations to total variation, KL mutual information, Pearson $\chi^2$ invariance, and the non-concave cubic counterexample on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Measure-theoretic f-mutual information for joint measures and pairs of random variables. (2 declarations; Csiszár 1967; Liese & Vajda 2006; Sason & Verdú 2016)
- *theorem, exact match* — Symmetry, Shannon/χ² specializations, coordinate-wise data processing inequality, and finite-alphabet upper bounds log |X| and |X| - 1. (6 declarations; Csiszár 1967; Liese & Vajda 2006; Sason & Verdú 2016)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Perspective Csiszár $f$-Divergences on Arbitrary Probability Measures

`PaperLib.InformationTheory.FDivergence.Perspective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Perspective.lean) · 33 public theorems · 4 definitions · 1,190 lines

Flags: 1 formalization caveat

This module develops the full perspective (recession-completed) Csiszár $f$-divergence `InformationTheory.perspectiveFDiv` in `ℝ≥0∞` for arbitrary convex generators `f : (0, ∞) → ℝ` with `f 1 = 0`, removing the `μ ≪ ν` cutoff of `InformationTheory.fDiv` by integrating the positively homogeneous perspective integrand against a common dominating measure `μ + ν` and handling both boundary behaviors `f(0⁺)` and `f^*(0⁺) = lim_{u → ∞} f(u) / u`.

**Main declarations**

- `InformationTheory.fDivDual`, `InformationTheory.convexOn_fDivDual`, `InformationTheory.fDivRecessionSlope`, `InformationTheory.tendsto_fDivRecessionSlope`, `InformationTheory.fDivRecessionSlope_ne_bot`: the conjugate perspective generator `t ↦ t * f t⁻¹` and the recession slope `lim_{u → ∞} f(u) / u ∈ (-∞, +∞]`.
- `InformationTheory.perspectiveFDivIntegrand`, `InformationTheory.perspectiveFDivIntegrand_smul`, `InformationTheory.perspectiveFDivIntegrand_dual`, `InformationTheory.measurable_perspectiveFDivIntegrand`: positively homogeneous shifted perspective integrand on `ℝ × ℝ` and its symmetry under swapping `(p, q)` and `f ↔ fDivDual f`.
- `InformationTheory.perspectiveFDiv`, `InformationTheory.perspectiveFDiv_self`, `InformationTheory.perspectiveFDiv_eq_lintegral_of_subgrad`, `InformationTheory.perspectiveFDiv_eq_lintegral_of_ac`, `InformationTheory.perspectiveFDiv_eq_lintegral_of_nonneg`, `InformationTheory.perspectiveFDiv_dual`, `InformationTheory.perspectiveFDiv_eq_fDiv_of_ac`: measure-theoretic perspective $f$-divergence, subgradient and dominating-measure invariance, dual swap invariance, and coincidence with `fDiv` under `μ ≪ ν`.
- `InformationTheory.perspectiveFDiv_mul_log_eq_klDiv`, `InformationTheory.perspectiveFDiv_half_sqrt_sub_one_sq_eq_ehellingerSq`, `InformationTheory.perspectiveFDiv_jensenShannon_eq_jensenShannonDiv`: unconditional bridges to `klDiv`, `ehellingerSq`, and `jensenShannonDiv` for all probability measures.
- `InformationTheory.perspectiveFDiv_bernoulliMeasure`, `InformationTheory.exists_bool_perspectiveFDiv_interior_and_singular`: Bernoulli evaluation and evaluations on interior and mutually singular binary distributions.

**Literature-linked results**

- *theorem, exact match* — Csiszár dual generator f*(t) = t f(1/t), recession slope f*(0⁺), positively homogeneous perspective integrand, and dominating-measure perspective f-divergence. (4 declarations; Csiszár 1967; Liese & Vajda 2006; Sason & Verdú 2016)
- *theorem, exact match* — Convexity of f*, swap symmetry D_f(μ ‖ ν) = D_{f*}(ν ‖ μ), agreement with fDiv when μ ≪ ν, and exact formulas for KL, squared Hellinger, and Jensen-Shannon divergences. (6 declarations; Csiszár 1967; Liese & Vajda 2006; Sason & Verdú 2016)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Csiszár 1967](https://openalex.org/W3127518054), *Information-type measures of difference of probability distributions and indirect observation*; [Liese & Vajda 2006](https://doi.org/10.1109/tit.2006.881731), *On Divergences and Informations in Statistics and Information Theory*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### $\chi^2$ SDPI Tensorisation and Binary Symmetric Channel Contraction

`PaperLib.InformationTheory.FDivergence.Tensorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Tensorization.lean) · 6 public theorems · 2 definitions · 748 lines

Tensorisation of Pearson $\chi^2$ strong data-processing coefficients for parallel and finite product Markov kernels (`chiSqDiv_comp_prod_le`, `fDivSDPI_chiSq_pi_le`), together with the exact $\chi^2$ SDPI coefficient $(1 - 2\lambda)^2$ of the binary symmetric channel (`bscKernel`, `bsc_chiSq_sdpi`).

**Main declarations**

- `InformationTheory.chiSqDiv_comp_prod_le`: $\chi^2$ SDPI tensorisation for parallel kernel products `κ₁ ∥ₖ κ₂`.
- `InformationTheory.piKernelFin`, `InformationTheory.piKernelFin_apply`, `InformationTheory.fDivSDPI_chiSq_pi_le`: finite-product kernel `piKernelFin` and its $\chi^2$ SDPI tensorisation over `Fin n`.
- `InformationTheory.bscKernel`, `InformationTheory.bsc_chiSq_sdpi`: binary symmetric channel Markov kernel and its exact $\chi^2$ SDPI coefficient `ENNReal.ofReal ((1 - 2 * lam) ^ 2)`.

**Literature-linked results**

- *theorem, exact match* — Finite parallel product Markov kernel and binary symmetric channel BSC(λ) kernel. (2 declarations; Raginsky 2016; Polyanskiy & Wu 2017)
- *theorem, exact match* — Tensorization η_{χ²}(⊗_i κ_i) ≤ max_i η_{χ²}(κ_i) for parallel channels and exact contraction constant η_{χ²}(BSC(λ)) = (1 - 2λ)². (3 declarations; Raginsky 2016; Polyanskiy & Wu 2017; Calmon, Polyanskiy & Wu 2017)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Raginsky 2016](https://doi.org/10.1109/tit.2016.2549542), *Strong Data Processing Inequalities and Phi-Sobolev Inequalities for Discrete Channels*; [Polyanskiy & Wu 2017](https://doi.org/10.1007/978-1-4939-7005-6_7), *Strong Data-Processing Inequalities for Channels and Bayesian Networks*; [Calmon, Polyanskiy & Wu 2017](https://doi.org/10.1109/tit.2017.2782359), *Strong Data Processing Inequalities for Input Constrained Additive Noise Channels*


### Vincze–Le Cam Triangular Discrimination

`PaperLib.InformationTheory.FDivergence.TriangularDiscrimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/TriangularDiscrimination.lean) · 15 public theorems · 1 definitions · 541 lines

This module defines the Vincze–Le Cam **triangular discrimination** `InformationTheory.triangularDisc` between probability (or general finite) measures on arbitrary measurable spaces and develops its basic analytic, measure-theoretic, and bridge properties:

- `InformationTheory.triangularDisc`, `InformationTheory.triangularDisc_def`: defined via the strictly convex Csiszár generator `f_Δ(t) = (1 - t)^2 / (2 * (1 + t))` as `perspectiveFDiv (fun t ↦ (1 - t)^2 / (2 * (1 + t))) μ ν` in `ℝ≥0∞`.
- `InformationTheory.triangularDisc_comm`, `InformationTheory.triangularDisc_self`, `InformationTheory.triangularDisc_eq_lintegral`, `InformationTheory.triangularDisc_eq_ofReal_integral`: symmetry, diagonal vanishing, dominating-measure `lintegral` and real Lebesgue integral formulas `(1 / 2) * ∫ (p - q)^2 / (p + q) dξ`.
- `InformationTheory.triangularDisc_le_one`, `InformationTheory.triangularDisc_eq_zero_iff`, `InformationTheory.ehellingerSq_le_triangularDisc`: `[0, 1]` probability bounds, zero characterization, and the Le Cam lower bound `H^2(μ, ν) ≤ Δ(μ, ν)` (equivalently `hellingerSq ≤ 2 * Δ`).
- `InformationTheory.triangularDisc_bernoulliMeasure`, `InformationTheory.triangularDisc_dirac_ne`, `InformationTheory.exists_bool_triangularDisc_interior_and_singular`: closed-form Bernoulli evaluation, orthogonal Dirac attainment (`Δ = 1`), and non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`triangularDisc`, `triangularDisc_def`, `triangularDisc_self`, `triangularDisc_eq_lintegral`, `triangularDisc_comm`, `toReal_triangularDisc_eq_integral`, `triangularDisc_le_mass`, `triangularDisc_le_one`, `triangularDisc_ne_top`, `triangularDisc_eq_zero_iff`, `triangularDisc_le_two_mul_ehellingerSq`, `ehellingerSq_le_triangularDisc`, `triangularDisc_fintype`, `triangularDisc_bernoulliMeasure`, `triangularDisc_dirac_ne`, `exists_bool_triangularDisc_interior_and_singular`

**Literature-linked results**

- *theorem, exact match* — Vincze-Le Cam triangular discrimination defined as perspectiveFDiv with generator f_Δ(t) = (1 - t)² / (2(1 + t)). (1 declaration; Vincze 1981; Le Cam 1986; Topsøe 2000)
- *theorem, exact match* — Symmetry, unit upper bound, strict zero characterization, and sharp Le Cam-Topsøe sandwich inequalities H²(μ, ν) ≤ Δ(μ, ν) ≤ 2 H²(μ, ν). (5 declarations; Vincze 1981; Le Cam 1986; Topsøe 2000; Sason & Verdú 2016)

**Sources**: [Le Cam 1986](https://doi.org/10.1007/978-1-4612-4946-7), *Asymptotic Methods in Statistical Decision Theory*; [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Vincze 1981](https://doi.org/10.1016/b978-0-12-274460-0.50023-0), *On the Concept and Measure of Information Contained in an Observation*; [Topsøe 2000](https://doi.org/10.1109/18.850703), *Some inequalities for information divergence and related measures of discrimination*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Variational Duality, Event Bounds, and Nested Hölder Inequalities for $f$-Divergences

`PaperLib.InformationTheory.FDivergence.Variational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/Variational.lean) · 28 public theorems · 2 definitions · 917 lines

Auxiliary properties of `InformationTheory.fDivScalarConj` (from `PaperLib.InformationTheory.Divergence.FenchelWeakDuality`), weak variational duality, generalized inverses with variational formulas, event-probability bounds, and nested-norm Hölder / Rényi inequalities.

**Main declarations**

- `InformationTheory.monotone_fDivScalarConj`, `InformationTheory.fDivScalarConj_zero_of_monotoneOn`, `InformationTheory.fDivScalarConj_indicator_eq`, `InformationTheory.integral_toReal_fDivScalarConj_indicator`: monotonicity, zero evaluation, and indicator-integration lemmas for `InformationTheory.fDivScalarConj`.
- `InformationTheory.integral_sub_fenchel_le_fDiv`, `InformationTheory.integral_le_fDiv_add_integral_fDivScalarConj`, `InformationTheory.integral_sub_fenchel_le_fDiv_of_bdd`, `InformationTheory.fMutualInfo_variational_ge`.
- `InformationTheory.genLeftInv`, `InformationTheory.genDecrInv`, `InformationTheory.le_of_phi_le`, `InformationTheory.iInf_add_fDivScalarConj_div_eq`, `InformationTheory.iSup_add_fDivScalarConj_div_neg_eq`, `InformationTheory.measure_le_of_fDiv_incr`, `InformationTheory.measure_le_of_fDiv_incr_strictMono`, `InformationTheory.measure_le_genLeftInv_of_fDiv_incr`, `InformationTheory.measure_compl_ge_of_fDiv_decr`, `InformationTheory.measure_compl_ge_of_fDiv_decr_strictAnti`, `InformationTheory.measure_compl_ge_genDecrInv_of_fDiv_decr`.
- `InformationTheory.compProd_lintegral_le_nested_norm`, `InformationTheory.measure_le_prod_rpow_mul_ereal_exp_renyiDiv`, `InformationTheory.measure_le_prod_rpow_mul_exp_renyiDiv`.
- `InformationTheory.exists_bool_variational_duality_witness`, `InformationTheory.exists_bool_event_bound_witness`.

**Literature-linked results**

- *theorem, exact match* — Generalized left-continuous inverses for increasing and decreasing convex divergence profiles. (2 declarations; Broniatowski & Keziou 2006; Nguyen, Wainwright & Jordan 2010; Sason & Verdú 2016)
- *theorem, exact match* — Weak Fenchel variational lower bound for f-divergences and f-mutual information, event-probability bounds via generalized inverses, and Rényi change-of-measure inequality. (5 declarations; Broniatowski & Keziou 2006; Nguyen, Wainwright & Jordan 2010; Sason & Verdú 2016)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Broniatowski & Keziou 2006](https://doi.org/10.1556/sscmath.43.2006.4.2), *Minimization of φ-divergences on sets of signed measures*; [Nguyen, Wainwright & Jordan 2010](https://doi.org/10.1109/tit.2010.2068870), *Estimating Divergence Functionals and the Likelihood Ratio by Convex Risk Minimization*; [Sason & Verdú 2016](https://doi.org/10.1109/tit.2016.2603151), *f-Divergence Inequalities*


### Variational Duality for Csiszár $f$-Divergences

`PaperLib.InformationTheory.FDivergence.VariationalDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/FDivergence/VariationalDuality.lean) · 52 public theorems · 3 definitions · 861 lines

Flags: 1 formalization caveat

This module develops half-line Fenchel–Legendre conjugation on $[0, \infty)$ and the Broniatowski–Keziou variational duality theory for measure-theoretic Csiszár $f$-divergences $D_f(P \Vert Q)$ under standard Lean axioms.

**Main declarations**

- `InformationTheory.nonnegFenchelConjugate`, `InformationTheory.nonnegFenchelConjugateReal`, `InformationTheory.nonnegFenchelConjugate_eq_fenchelConjugate`: half-line Fenchel–Legendre conjugate $f_+^*(u) = \sup_{t \ge 0} (t u - f(t))$, real projection, and bridge to `TauCeti.fenchelConjugate`.
- `InformationTheory.lowerSemicontinuous_nonnegFenchelConjugate`, `InformationTheory.measurable_nonnegFenchelConjugateReal`, `InformationTheory.mul_sub_nonnegFenchelConjugateReal_le`, `InformationTheory.convexOn_nonnegFenchelConjugateReal`: lower semicontinuity, measurability, half-line Fenchel–Young inequality, and convexity on the effective domain.
- `InformationTheory.convexOn_mul_sub_le_of_hasDerivWithinAt`, `InformationTheory.nonnegFenchelConjugateReal_of_hasDerivWithinAt`, `InformationTheory.nonnegFenchelConjugateReal_deriv_eq`, `InformationTheory.sub_nonnegFenchelConjugateReal_deriv`: supporting-slope inequality and exact Legendre attainment for convex generators on $[0, \infty)$.
- `InformationTheory.nonnegFenchelConjugateReal_sub_one_sq_div_two`, `InformationTheory.nonnegFenchelConjugateReal_mul_log`: closed-form conjugates for $(t - 1)^2 / 2$ and $t \log t$.
- `InformationTheory.fDivDualDomain`, `InformationTheory.integral_sub_nonnegFenchelConjugateReal_le_integral_rnDeriv`, `InformationTheory.toReal_fDiv_eq_integral_rnDeriv`, `InformationTheory.integral_sub_nonnegFenchelConjugateReal_le_toReal_fDiv`, `InformationTheory.ofReal_integral_sub_nonnegFenchelConjugateReal_le_fDiv`: admissible dual domain, weak variational bound, and unshifted Bochner integral bridge.
- `InformationTheory.integral_deriv_rnDeriv_sub_nonnegFenchelConjugateReal`, `InformationTheory.isGreatest_fDivDualDomain_toReal_fDiv`, `InformationTheory.sSup_fDivDualDomain_eq_toReal_fDiv`, `InformationTheory.sSup_fDivDualDomain_eq_toReal_fDiv_of_differentiable`: exact attainment at $g^*(x) = f'((\mathrm{d}P / \mathrm{d}Q)(x))$ and variational supremum representation.
- `InformationTheory.fDiv_half_sub_one_sq_bernoulli_three_quarters_half`, `InformationTheory.fDiv_half_sub_one_sq_dirac_not_ac_sharpness`: Bernoulli attainment, strict suboptimality, and singular-measure sharpness witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Extended-real and real-valued half-line Fenchel-Legendre conjugates on [0, ∞) and admissible dual test-function domain. (3 declarations; Broniatowski & Keziou 2006; Nguyen, Wainwright & Jordan 2010)
- *theorem, exact match* — Weak duality, exact attainment at g = f'(dP/dQ), and strong Broniatowski-Keziou variational representation of D_f(P ‖ Q). (5 declarations; Broniatowski & Keziou 2006; Nguyen, Wainwright & Jordan 2010)

**Sources**: [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Broniatowski & Keziou 2006](https://doi.org/10.1556/sscmath.43.2006.4.2), *Minimization of φ-divergences on sets of signed measures*; [Nguyen, Wainwright & Jordan 2010](https://doi.org/10.1109/tit.2010.2068870), *Estimating Divergence Functionals and the Likelihood Ratio by Convex Risk Minimization*


