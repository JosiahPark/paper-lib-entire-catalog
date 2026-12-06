# Anti Concentration

Area `PaperLib.Probability.AntiConcentration` of DeepMind's PaperLib: 21 modules, 500 public theorems, 59 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ComplexLittlewoodOfford` | 36 | Complex Littlewood–Offord Anti-Concentration for Rademacher Sums |
| `EsseenConcentration` | 17 | Multivariate Lévy Ball Concentration and Esseen Inequalities on Euclidean Space |
| `EsseenSmallBall` | 17 | Esseen Small-Ball Smoothing, Exponential Tilts, and Inverse Littlewood–Offord |
| `FiniteFieldRademacher` | 8 | Finite-Field Littlewood--Offord Anticoncentration for Rademacher Sums |
| `GaussianCylinder` | 17 | Gaussian Cylinder Comparison and Integer-Box Linear Projection Anti-Concentration |
| `InverseLittlewoodOfford` | 6 | Inverse Littlewood--Offord Structure for Finite-Field Lazy Rademacher Walks |
| `KestenPointConcentration` | 20 | Kesten's Point-Concentration Inequality |
| `KolmogorovRogozin` | 38 | Interval Lévy Concentration and the Kolmogorov–Rogozin–Petrov Inequality |
| `LazyRademacherWalk` | 22 | Finite-Field Lazy Rademacher Walks |
| `LazySymmetrization` | 36 | Lazy Symmetrized Distributions and Zeroed-Out Symmetric Block Matrices |
| `LeastCommonDenom` | 91 | Least Common Denominator, Lévy Concentration, Tensorization, and Volumetric Nets |
| `LinearSmallBall` | 6 | Berry–Esseen Small-Ball Bounds for Linear Combinations of Independent Random Variables |
| `LogConcave` | 33 | Quantitative Log-Concave and Independent-Sum Anti-Concentration |
| `MatrixLCD` | 36 | Matrix, Subspace, and Weighted Essential Least Common Denominators |
| `MaxDensity` | 34 | Maximum of Density, Rogozin's Convolution Theorem, and Ball's Linear-Form Bounds |
| `PoissonBinomial` | 21 | Fourier Anti-Concentration for Poisson–Binomial Distributions |
| `PoissonBinomialCurvature` | 12 | Log-Concavity, Mode Localization, and Discrete Curvature for Poisson–Binomial Laws |
| `RademacherLinear` | 9 | Linear Forms of Independent Rademacher Variables: Anti-Concentration and Extremal Bounds |
| `RudelsonVershynin` | 4 | Rudelson–Vershynin Small-Ball Inequality via Brascamp–Lieb |
| `SubvectorLCDNet` | 29 | Subvector Least Common Denominator Bounds and Rudelson–Vershynin Nets |
| `SymmetricBeta` | 8 | Symmetric Beta Tail Anti-Concentration and Spherical Projections |

### Complex Littlewood–Offord Anti-Concentration for Rademacher Sums

`PaperLib.Probability.AntiConcentration.ComplexLittlewoodOfford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/ComplexLittlewoodOfford.lean) · 36 public theorems · 2 definitions · 982 lines

This module develops real and complex small-ball anti-concentration inequalities for Rademacher linear forms on the finite Boolean hypercube `ProbabilityTheory.uniformBoolCubeMeasure` and on the infinite Rademacher sequence space `ProbabilityTheory.rademacherMeasure`.

**Main declarations**

- `ProbabilityTheory.rademacherBoolSign`, `ProbabilityTheory.rademacherBoolSign_def`, `ProbabilityTheory.rademacherCoeff_eq`, `ProbabilityTheory.rademacherMeasure_eq_infinitePi`: Boolean sign `±1` API and exposed bridges for `ProbabilityTheory.rademacherCoeff` and `ProbabilityTheory.rademacherMeasure`.
- `ProbabilityTheory.ncard_boolCube_rademacherSum_mem_le_choose`, `ProbabilityTheory.littlewood_offord_real_rademacher_mem_le`, `ProbabilityTheory.littlewood_offord_real_rademacher_Ico_le`, `ProbabilityTheory.littlewood_offord_real_rademacher_Ioc_le`, `ProbabilityTheory.littlewood_offord_real_rademacher_abs_sub_lt_le`, `ProbabilityTheory.littlewood_offord_real_rademacher_abs_sub_le_one`: Sperner anti-concentration bounds for real `±1` Rademacher sums falling into intervals of width `< 2 r` and radius-`1` balls under step lower bound `1 / √2`.
- `ProbabilityTheory.littlewood_offord_complex_ball_le`, `ProbabilityTheory.littlewood_offord_complex_ball_le_of_le`, `ProbabilityTheory.littlewood_offord_complex_ball_smul_le_of_le`: complex Littlewood–Offord small-ball inequalities with bound `2 √2 / √(|S| + 1)`.
- `ProbabilityTheory.measurePreserving_restrict_rademacherMeasure`, `ProbabilityTheory.rademacherSplitEquiv`, `ProbabilityTheory.measurePreserving_rademacherSplitEquiv`, `ProbabilityTheory.rademacherMeasure_complex_ball_le`, `ProbabilityTheory.rademacherMeasure_complex_ball_sub_measurable_le`, `ProbabilityTheory.rademacherMeasure_complex_ball_sub_prefix_le`, `ProbabilityTheory.rademacherMeasure_tsum_complex_ball_le`: finite-coordinate projections and block-splitting of `ProbabilityTheory.rademacherMeasure`, yielding conditioned complex Littlewood–Offord bounds for finite blocks and convergent infinite Rademacher series.
- `ProbabilityTheory.littlewood_offord_complex_fin2_witness`, `ProbabilityTheory.littlewood_offord_complex_zero_sharpness_witness`, `ProbabilityTheory.rademacherMeasure_complex_ball_sub_measurable_witness`: concrete `[Nontrivial]` positive and hypothesis-sharpness witnesses.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Erdős 1945](https://doi.org/10.1090/s0002-9904-1945-08454-7), *On a lemma of Littlewood and Offord*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


### Multivariate Lévy Ball Concentration and Esseen Inequalities on Euclidean Space

`PaperLib.Probability.AntiConcentration.EsseenConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/EsseenConcentration.lean) · 17 public theorems · 3 definitions · 1,365 lines

This file develops the extended-diameter Lévy ball concentration function `ProbabilityTheory.levyConcBall` on `EuclideanSpace ℝ (Fin d)` together with volumetric subcube covering bounds and both directions of the multivariate Esseen Fourier-analytic small-ball inequalities via the tensor-product Bartlett window and Euclidean Fejér kernel.

**Main declarations**

- `ProbabilityTheory.levyConcBall`: supremum `sup_{x ∈ ℝ^d} F(B̄(x, r.toReal / 2))` of closed-ball `F.real`-measures of diameter `r : ℝ≥0∞` (with `F.real Set.univ` at `r = ⊤`), together with `ProbabilityTheory.levyConcBall_def`, `ProbabilityTheory.levyConcBall_top`, `ProbabilityTheory.levyConcBall_coe`, `ProbabilityTheory.levyConcBall_ofReal_of_nonneg`, `ProbabilityTheory.levyConcBall_nonneg`, `ProbabilityTheory.levyConcBall_le_one`, `ProbabilityTheory.measureReal_closedBall_le_levyConcBall`, `ProbabilityTheory.levyConcBall_le_of_forall`, `ProbabilityTheory.levyConcBall_mono`, `ProbabilityTheory.levyConcBall_dirac`, `ProbabilityTheory.levyConcBall_map_smul`, and `ProbabilityTheory.levyConcBall_eq_levyConcVec`.
- `ProbabilityTheory.levyConcBall_le_mul_ceil_pow`: volumetric subcube covering inequality bounding `levyConcBall F (ENNReal.ofReal μ)` by `(max 1 ⌈√d⌉)^d * ⌈μ / lam⌉^d * levyConcBall F (ENNReal.ofReal lam)`.
- `ProbabilityTheory.levyConcBall_le_esseen`: multivariate Esseen upper bound for `levyConcBall F (ENNReal.ofReal τ)` in terms of the `L¹` integral of `‖MeasureTheory.charFun F t‖` over `{t : EuclideanSpace ℝ (Fin d) | ‖t.ofLp‖ ≤ τ⁻¹}`.
- `ProbabilityTheory.reverseEsseenConst`, `ProbabilityTheory.reverseEsseenConst_pos`, and `ProbabilityTheory.esseen_integral_le_levyConcBall`: reverse Esseen inequality bounding `τ^d * ∫_{‖t.ofLp‖ ≤ τ⁻¹} (charFun F t).re` by `reverseEsseenConst d * levyConcBall F (ofReal τ)` when `charFun F` is real and nonnegative.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Esseen 1968](https://doi.org/10.1007/bf00531753), *On the concentration function of a sum of independent random variables*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*


### Esseen Small-Ball Smoothing, Exponential Tilts, and Inverse Littlewood–Offord

`PaperLib.Probability.AntiConcentration.EsseenSmallBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/EsseenSmallBall.lean) · 17 public theorems · 0 definitions · 1,450 lines

Fourier-analytic small-ball inequalities, exponentially tilted Esseen bounds, symmetrized characteristic-function decay, and the Rudelson–Vershynin inverse Littlewood–Offord and small-ball / large-deviation decorrelation theorems for sub-Gaussian random vectors.

**Main declarations**

- `ProbabilityTheory.measureReal_abs_sub_le_of_charFun`, `ProbabilityTheory.levyConc_le_integral_charFun`, `ProbabilityTheory.measureReal_abs_sub_le_and_ge_tilted_esseen`, `ProbabilityTheory.measureReal_abs_sub_le_and_inner_ge_tilted_esseen`.
- `ProbabilityTheory.HasColEntryLaw.hasSubgaussianMGF_inner`, `ProbabilityTheory.HasColEntryLaw.integrable_exp_inner`, `ProbabilityTheory.HasColEntryLaw.integral_exp_inner_le`, `ProbabilityTheory.HasColEntryLaw.isSubgaussianUnitVar_inner`.
- `ProbabilityTheory.abs_cos_pi_le_one_sub_two_torusDist_sq`, `ProbabilityTheory.IsSubgaussianUnitVar.prod_integral_abs_cos_two_pi_le_exp_of_forall_torusNorm`, `ProbabilityTheory.prod_integral_abs_cos_two_pi_le_exp_of_forall_torusNorm`, `ProbabilityTheory.prod_integral_abs_cos_two_pi_le_exp_neg_inf_torusNorm_sq`, `ProbabilityTheory.norm_integral_cexp_tilted_inner_le_of_forall_torusNorm`, `ProbabilityTheory.exists_const_tilted_charFun_bound`.
- `ProbabilityTheory.exists_rv_inverse_littlewood_offord`, `ProbabilityTheory.exists_linear_small_ball_large_dev_neg_corr`, `ProbabilityTheory.exists_nontrivial_esseen_small_ball_witness`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Esseen 1968](https://doi.org/10.1007/bf00531753), *On the concentration function of a sum of independent random variables*; [Tao & Vu 2009](https://doi.org/10.4007/annals.2009.169.595), *Inverse Littlewood–Offord theorems and the condition number of random discrete matrices*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


### Finite-Field Littlewood--Offord Anticoncentration for Rademacher Sums

`PaperLib.Probability.AntiConcentration.FiniteFieldRademacher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/FiniteFieldRademacher.lean) · 8 public theorems · 2 definitions · 682 lines

Elementary discrete Fourier-analytic anticoncentration bounds for Rademacher linear combinations $\sum_{i \in I} \varepsilon_i v_i$ over an odd prime field $\mathbb{F}_q$. For any nonempty subset $I$ of size $|I| \le q$ and nonzero steps $v_i \in \mathbb{F}_q^\times$, every point mass is bounded by $6 |I|^{-1/2}$ (strengthening the classical $129 |I|^{-1/2}$ bound).

**Main declarations**

- `ProbabilityTheory.card_filter_rademacherSum_zmod_le`: Boolean-cube anticoncentration bound $6 |I|^{-1/2}$ over `ZMod q` for arbitrary nonzero steps.
- `ProbabilityTheory.card_filter_rademacherSum_zmod_pow_le`: specialization to power steps $i \mapsto a^i$ ($a \in \mathbb{F}_q^\times$).
- `ProbabilityTheory.measureReal_rademacherSum_zmod_eq_le`: fair coin-flip `Measure.infinitePi` corollary on `α → Bool`.
- `ProbabilityTheory.measureReal_rademacherSum_zmod_pow_eq_le`: `Measure.infinitePi` corollary for power steps $i \mapsto a^i$.
- `ProbabilityTheory.exists_nontrivial_rademacherSum_zmod_witness`, `ProbabilityTheory.exists_rademacherSum_zmod_violates_of_empty`, `ProbabilityTheory.exists_rademacherSum_zmod_violates_of_zero_coeff`, `ProbabilityTheory.exists_rademacherSum_zmod_violates_of_card_gt`: joint non-vacuity and sharpness witnesses for `1 ≤ I.card`, `v i ≠ 0`, and `I.card ≤ q`.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Erdős 1945](https://doi.org/10.1090/s0002-9904-1945-08454-7), *On a lemma of Littlewood and Offord*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*; [Tao & Vu 2009](https://doi.org/10.4007/annals.2009.169.595), *Inverse Littlewood–Offord theorems and the condition number of random discrete matrices*


### Gaussian Cylinder Comparison and Integer-Box Linear Projection Anti-Concentration

`PaperLib.Probability.AntiConcentration.GaussianCylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/GaussianCylinder.lean) · 17 public theorems · 5 definitions · 1,462 lines

This module establishes two geometric anti-concentration results in finite-dimensional Euclidean space:

1. **Gaussian difference bound and cylinder comparison**: for the normalized Gaussian measure $\gamma_k = \mathcal{N}(0, (2\pi)^{-1} I_k)$ with Lebesgue density $x \mapsto e^{-\pi \|x\|_2^2}$, we prove $\gamma_k(A)^2 \le \gamma_k(A - A)$ for every measurable set $A \subseteq \mathbb{R}^k$, and deduce a geometric comparison inequality controlling $\gamma_{k+2}(S)$ for any measurable set $S \subseteq \mathbb{R}^{k+2}$ whose difference set avoids the punctured cylinder $\Gamma_{2\sqrt{k}, 16} \setminus \Gamma_{2\sqrt{k}, s}$.
2. **Integer-box linear projection anti-concentration**: for a $2d \times (n-d)$ real matrix $H$ whose $(2d-k)$-th singular value satisfies $\sigma_{2d-k}(H) \ge c_0 \sqrt{n} / 16$, we bound the fraction of integer vectors $x \in \prod_{i} B_i$ satisfying $\|H x\|_2 \le n$ via spectral projection, the Cauchy–Binet formula, and unit-cube volume packing.

**Main declarations**

- `ProbabilityTheory.stdGaussianMeasure`: the normalized Gaussian product measure $\mathcal{N}(0, (2\pi)^{-1} I_k)$ on `Fin k → ℝ`.
- `ProbabilityTheory.gaussianCylinder`: the Euclidean cylinder $\Gamma_{r_1, r_2} \subseteq \mathbb{R}^{k+2}$.
- `ProbabilityTheory.gaussianCylinderFiber`: the shifted $k$-dimensional fiber $F_y(S; a, b) \subseteq \mathbb{R}^k$ of a set $S \subseteq \mathbb{R}^{k+2}$.
- `ProbabilityTheory.stdGaussianMeasure_sq_le_diff`: $\gamma_k(A)^2 \le \gamma_k(A - A)$ for measurable $A$.
- `ProbabilityTheory.gaussian_cylinder_comparison` and `ProbabilityTheory.exists_diff_mem_gaussianCylinder_of_lt`: geometric cylinder comparison bound and its contrapositive existence statement.
- `ProbabilityTheory.card_integerBox_mulVec_le_of_singularValue`: unconditional integer-box small-ball bound valid for all $c_0 > 0$.
- `ProbabilityTheory.card_integerBox_mulVec_le_of_singularValue_of_le_one`: specialization for $0 < c_0 \le 1$.
- `ProbabilityTheory.counterexample_integerBox_mulVec_large_c0`: sharpness counterexample showing that the single-term $(C n / (d c_0 N))^{2d-k}$ bound fails for arbitrarily large $c_0$.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ball 1986](https://doi.org/10.1090/s0002-9939-1986-0840631-0), *Cube slicing in R^n*; [Chernozhukov, Chetverikov & Kato 2014](https://doi.org/10.1007/s00440-014-0565-9), *Comparison and anti-concentration bounds for maxima of Gaussian random vectors*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


### Inverse Littlewood--Offord Structure for Finite-Field Lazy Rademacher Walks

`PaperLib.Probability.AntiConcentration.InverseLittlewoodOfford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/InverseLittlewoodOfford.lean) · 6 public theorems · 2 definitions · 1,274 lines

Subvector conditioning, greedy half-maximum neighborhood compression, and sublevel-set doubling Fourier parameter comparison following Campos--Jenssen--Michelen--Sahasrabudhe for $\mu$-lazy Rademacher walks over prime fields $\mathbb{F}_p$.

**Main declarations**

- `ProbabilityTheory.lazyRademacherMaxProb_le_restrict_zero`: conditioning on $\iota \setminus T$ gives $\rho_\mu(v) \le \mathbb{P}(X_\mu(v|_T) = 0)$.
- `ProbabilityTheory.exists_subset_lazyRademacherNeighborhood`: greedy neighborhood compression extracting $T \subseteq \iota$ with $|T| \le (2/\mu)\log(\rho_\mu(v)^{-1})$, $|\{i \in \iota : v_i \notin N_\mu(v|_T)\}| \le (2/\mu)\log(\rho_\mu(v)^{-1})$, and $|N_\mu(v|_T)| \le 256 / \rho_\mu(v)$.
- `ProbabilityTheory.exists_lazyRademacherMaxProb_param_fourier`, `ProbabilityTheory.exists_rademacherMaxProb_param_fourier`: Fourier parameter comparison $\rho_\mu(v) \le c\,\rho_\nu(v)$ ($\mu \in (0, 1]$) and $\rho_1(v) \le c\,\rho_\nu(v)$ via dyadic energy sublevel doubling and Cauchy--Davenport.
- `ProbabilityTheory.exists_nontrivial_lazyRademacherNeighborhood_witness`, `ProbabilityTheory.exists_rademacherMaxProb_violates_fourier_of_zero`: non-vacuity and sharpness witnesses under standard Lean axioms.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao & Vu 2009](https://doi.org/10.4007/annals.2009.169.595), *Inverse Littlewood–Offord theorems and the condition number of random discrete matrices*; [Nguyen & Vu 2011](https://doi.org/10.1016/j.aim.2011.01.005), *Optimal inverse Littlewood–Offord theorems*


### Kesten's Point-Concentration Inequality

`PaperLib.Probability.AntiConcentration.KestenPointConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/KestenPointConcentration.lean) · 20 public theorems · 3 definitions · 1,443 lines

Pointwise anti-concentration bounds for sums of independent real-valued random variables under standard Lean axioms:

1. **Point concentration `levyConc X P 0`**: characterization as `⨆ x, P.real {ω | X ω = x}`, invariance under almost everywhere equality, pushforward laws, and nonzero scaling, plus the tightness-and-compactness interval reduction `exists_pos_levyConcInterval_le_single` and `exists_pos_levyConcInterval_le`.
2. **Fourier point-probability bound for uniform discrete sums**: explicit bound `card_filter_sum_fin_eq_le` for the cardinality of solutions in `Fin m → Fin N` to `∑ i, (k i : ℕ) = s` with constant `kestenFourierConst = √2 * π + 2`.
3. **Kesten's point-concentration theorem**: the bound `levyConc (∑ i, X i) P 0 ≤ kestenPointConst * (p / √((1 - p) * m))` for `1 ≤ m` and `0 < p < 1`, together with the existential universal-constant form and the atomless case `p = 0`.
4. **Non-vacuity and sharpness witnesses**: two-summand uniform Rademacher witness and sharpness witnesses for `p = 1` and `m = 0`.

**Main declarations**

- `ProbabilityTheory.levyConc_zero_eq_iSup`, `ProbabilityTheory.measureReal_eq_le_levyConc_zero`, `ProbabilityTheory.levyConc_zero_le_of_forall`, `ProbabilityTheory.levyConc_zero_congr_ae`, `ProbabilityTheory.levyConc_zero_id_map`, `ProbabilityTheory.levyConc_zero_congr_map`, `ProbabilityTheory.IdentDistrib.levyConc_zero_eq`, `ProbabilityTheory.levyConc_zero_const_mul`, `ProbabilityTheory.exists_pos_levyConcInterval_le_single`, `ProbabilityTheory.exists_pos_levyConcInterval_le`.
- `ProbabilityTheory.kestenFourierConst`, `ProbabilityTheory.kestenFourierConst_pos`, `ProbabilityTheory.card_filter_sum_fin_eq_le`.
- `ProbabilityTheory.kestenPointConst`, `ProbabilityTheory.kestenPointConst_pos`, `ProbabilityTheory.iIndepFun.levyConc_zero_sum_le`, `ProbabilityTheory.exists_kesten_point_anticoncentration`, `ProbabilityTheory.iIndepFun.levyConc_zero_sum_eq_zero`.
- `ProbabilityTheory.kestenPoint_rademacher_fin2_witness`, `ProbabilityTheory.kestenPoint_sharpness_witnesses`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Kesten 1969](https://doi.org/10.7146/math.scand.a-10950), *A Sharper Form of the Doeblin–Lévy–Kolmogorov–Rogozin Inequality for Concentration Functions*; [Rogozin 1961](https://doi.org/10.1137/1106010), *On the Increase of Dispersion of Sums of Independent Random Variables*


### Interval Lévy Concentration and the Kolmogorov–Rogozin–Petrov Inequality

`PaperLib.Probability.AntiConcentration.KolmogorovRogozin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/KolmogorovRogozin.lean) · 38 public theorems · 3 definitions · 1,044 lines

Fourier-analytic anti-concentration bounds for sums of independent real-valued random variables under standard Lean axioms, parametrized by closed-interval length:

1. **Interval Lévy concentration** (`ProbabilityTheory.levyConcInterval`): unconditional identity `levyConcInterval X P L = levyConc X P (L / 2)` for all `L : ℝ`, basic bounds, law/affine symmetries, and convolution / subset-sum contraction under independence.
2. **Esseen Fourier reduction and symmetrization**: the `charFun` interval-integral bound `levyConcInterval_le_integral_norm_charFun` and symmetrized product tail bound `one_sub_levyConcInterval_le_prod_measureReal_gt`.
3. **Multi-scale Kolmogorov–Rogozin–Kesten–Petrov inequality**: explicit positive universal constant `kolmogorovRogozinConst = 16 * √2 * π`, unconditional multiplicative `√D` bounds and guarded `D ^ (-1/2)` bounds over `Finset ι`, `[Fintype ι]`, and `Fin M`, existential universal constant packaging, and scale-free single-scale (`l_j = L`) corollaries.
4. **Non-vacuity and sharpness witnesses**: two-summand uniform Rademacher witness on `Bool × Bool` with `D = 1 > 0`, and a zero-dispersion sharpness witness showing `0 < D` is essential.

**Main declarations**

- `ProbabilityTheory.levyConcInterval`, `ProbabilityTheory.levyConcInterval_eq_levyConc`, `ProbabilityTheory.IndepFun.levyConcInterval_add_le`, `ProbabilityTheory.iIndepFun.levyConcInterval_sum_subset_le`.
- `ProbabilityTheory.levyConcInterval_le_integral_norm_charFun`, `ProbabilityTheory.one_sub_levyConcInterval_le_prod_measureReal_gt`.
- `ProbabilityTheory.kolmogorovRogozinConst`, `ProbabilityTheory.kolmogorovRogozinConst_pos`, `ProbabilityTheory.iIndepFun.levyConcInterval_sum_mul_sqrt_le`, `ProbabilityTheory.iIndepFun.levyConcInterval_sum_le_rpow_neg_half`, `ProbabilityTheory.exists_kolmogorov_rogozin_petrov`, `ProbabilityTheory.exists_kolmogorov_rogozin_petrov_fin`, `ProbabilityTheory.iIndepFun.levyConcInterval_sum_mul_sqrt_one_sub_le`, `ProbabilityTheory.iIndepFun.levyConcInterval_sum_le_one_sub_rpow_neg_half`.
- `ProbabilityTheory.kolmogorovRogozin_rademacher_fin2_witness`, `ProbabilityTheory.kolmogorovRogozin_zero_dispersion_sharpness_witness`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rogozin 1961](https://doi.org/10.1137/1106010), *On the Increase of Dispersion of Sums of Independent Random Variables*; [Kesten 1969](https://doi.org/10.7146/math.scand.a-10950), *A Sharper Form of the Doeblin–Lévy–Kolmogorov–Rogozin Inequality for Concentration Functions*; [Esseen 1968](https://doi.org/10.1007/bf00531753), *On the concentration function of a sum of independent random variables*


### Finite-Field Lazy Rademacher Walks

`PaperLib.Probability.AntiConcentration.LazyRademacherWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/LazyRademacherWalk.lean) · 22 public theorems · 10 definitions · 637 lines

Discrete Fourier analysis, symmetry, unimodality at zero, and Gaussian-comparison monotonicity for $\mu$-lazy Rademacher walks $\sum_{i \in \iota} \xi_i v_i$ over a prime field $\mathbb{F}_p$, where $\xi_i \in \{0, 1, -1\}$ takes value $0$ with probability $1 - \mu$ and values $\pm 1$ each with probability $\mu / 2$.

**Main declarations**

- `ProbabilityTheory.lazyTernaryCoeff`, `ProbabilityTheory.lazyTernaryWeight`: the ternary step alphabet $\{0, 1, -1\}$ and $\mu$-lazy weight distribution $(1 - \mu, \mu / 2, \mu / 2)$.
- `ProbabilityTheory.lazyRademacherProb`, `ProbabilityTheory.lazyRademacherMaxProb`, `ProbabilityTheory.rademacherMaxProb`, `ProbabilityTheory.lazyRademacherNeighborhood`: point mass, maximum atom probability, classical Rademacher maximum atom probability, and half-maximum neighborhood $N_\mu(w)$ over `ZMod p`.
- `ProbabilityTheory.lazyRademacherProb_fourier`: exact discrete Fourier formula on `ZMod p` with factors $1 - 2\mu \sin^2(\pi (v_i \xi)/p)$.
- `ProbabilityTheory.lazyRademacherProb_nonneg`, `ProbabilityTheory.sum_lazyRademacherProb_eq_one`, `ProbabilityTheory.lazyRademacherProb_neg`, `ProbabilityTheory.lazyRademacherProb_zero_empty`, `ProbabilityTheory.lazyRademacherProb_le_zero`, `ProbabilityTheory.lazyRademacherMaxProb_eq_zero`: nonnegativity, normalization, sign-flip symmetry, empty-index evaluation, and unimodality at `0` for `0 ≤ μ ≤ 1 / 2`.
- `ProbabilityTheory.rademacherMaxProb_eq_card_div`, `ProbabilityTheory.rademacherMaxProb_le_lazyRademacherMaxProb`: Boolean-cube characterization and comparison $\rho_1(v) \le \rho_\mu(v)$ for $\mu \in (0, 1/8]$ over odd prime fields.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*; [Tao & Vu 2009](https://doi.org/10.4007/annals.2009.169.595), *Inverse Littlewood–Offord theorems and the condition number of random discrete matrices*


### Lazy Symmetrized Distributions and Zeroed-Out Symmetric Block Matrices

`PaperLib.Probability.AntiConcentration.LazySymmetrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/LazySymmetrization.lean) · 36 public theorems · 5 definitions · 633 lines

Paper-independent probability and matrix infrastructure for symmetrized differences, lazy and truncated lazy symmetrized laws, active-interval probability lower bounds for unit-variance sub-Gaussian distributions, characteristic-function nonnegativity, and zeroed-out symmetric block matrices, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.symmDiffMeasure`, `ProbabilityTheory.symmDiffMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasureSymmDiffMeasure`, `ProbabilityTheory.symmDiffMeasure_map_neg`, `ProbabilityTheory.integral_symmDiffMeasure_cexp_eq_normSq`, `ProbabilityTheory.integral_symmDiffMeasure_cos_eq_normSq`, `ProbabilityTheory.integral_symmDiffMeasure_cos_nonneg`.
- `ProbabilityTheory.symmIntervalProb`, `ProbabilityTheory.symmIntervalProb_def`, `ProbabilityTheory.symmIntervalProb_nonneg`, `ProbabilityTheory.symmIntervalProb_le_one`, `ProbabilityTheory.one_div_128_pow_four_le_symmIntervalProb`, `ProbabilityTheory.symmIntervalProb_rademacherMeasure_eq_half`, `ProbabilityTheory.one_div_128_le_symmIntervalProb_rademacherMeasure`, `ProbabilityTheory.symmIntervalProb_dirac_zero`.
- `ProbabilityTheory.lazySymmMeasure`, `ProbabilityTheory.lazySymmMeasure_def`, `ProbabilityTheory.isProbabilityMeasure_lazySymmMeasure`, `ProbabilityTheory.lazySymmMeasure_eq_add`, `ProbabilityTheory.integral_lazySymmMeasure_cos_eq`, `ProbabilityTheory.integral_lazySymmMeasure_cos_ge`, `ProbabilityTheory.integral_lazySymmMeasure_cos_nonneg`, `ProbabilityTheory.lazySymmMeasure_map_neg`.
- `ProbabilityTheory.truncLazySymmMeasure`, `ProbabilityTheory.truncLazySymmMeasure_def`, `ProbabilityTheory.isProbabilityMeasure_truncLazySymmMeasure`, `ProbabilityTheory.truncLazySymmMeasure_eq_add`, `ProbabilityTheory.truncLazySymmMeasure_real_ne_zero`, `ProbabilityTheory.truncLazySymmMeasure_map_neg`.
- `Matrix.zeroedOutBlockMatrix`, `Matrix.zeroedOutBlockMatrix_def`, `Matrix.zeroedOutBlockMatrix_apply_inl_inl`, `Matrix.zeroedOutBlockMatrix_apply_inl_inr`, `Matrix.zeroedOutBlockMatrix_apply_inr_inl`, `Matrix.zeroedOutBlockMatrix_apply_inr_inr`, `Matrix.isSymm_zeroedOutBlockMatrix`, `Matrix.zeroedOutBlockMatrix_mulVec`, `Matrix.zeroedOutBlockMatrix_mulVec_inl`, `Matrix.zeroedOutBlockMatrix_mulVec_inr`, `Matrix.zeroedOutBlockMatrix_witness`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*; [Rudelson & Vershynin 2009](https://doi.org/10.1002/cpa.20294), *Smallest singular value of a random rectangular matrix*


### Least Common Denominator, Lévy Concentration, Tensorization, and Volumetric Nets

`PaperLib.Probability.AntiConcentration.LeastCommonDenom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/LeastCommonDenom.lean) · 91 public theorems · 7 definitions · 1,450 lines

Flags: 3 formalization caveats

Reusable anti-concentration infrastructure for linear and vector random walks in Euclidean space:

1. Distance to the nearest integer `torusDist` and Euclidean torus distance `torusNorm`, with subadditivity, Lipschitz continuity, and Euclidean norm comparison.
2. The Rudelson–Vershynin Least Common Denominator `leastCommonDenom` and subvector Least Common Denominator `subvectorLCD`, Dirichlet pigeonhole nonemptiness, rescaling, coordinate-bound lower bounds, parameter antitonicity, and explicit `[Nontrivial]` unit-vector witnesses in `ℝ²`.
3. Scalar and vector Lévy concentration functions `levyConc` and `levyConcVec`, convolution contraction under independence, and Laplace-transform tensorization bounds for sums of squares of independent real random variables.
4. Volumetric `ε`-net existence and cardinality bounds on closed balls, unit spheres, and arbitrary linear subspaces of `EuclideanSpace ℝ (Fin n)`.

**Main declarations**

- `ProbabilityTheory.torusDist`, `ProbabilityTheory.torusNorm`: distance to `ℤ` and `ℤ^ι`.
- `ProbabilityTheory.leastCommonDenom`, `ProbabilityTheory.restrictVec`, `ProbabilityTheory.subvectorLCD`: Least Common Denominator and subvector LCD.
- `ProbabilityTheory.leastCommonDenom_set_nonempty`, `ProbabilityTheory.leastCommonDenom_ge_inv_two_max_abs`: Dirichlet nonemptiness and `L^∞` lower bound for the Least Common Denominator.
- `ProbabilityTheory.levyConc`, `ProbabilityTheory.levyConcVec`: scalar and vector Lévy concentration functions, with `levyConc_add_indep_le` and `levyConcVec_add_indep_le`.
- `ProbabilityTheory.iIndepFun.measureReal_sum_sq_le_of_threshold`, `ProbabilityTheory.iIndepFun.measureReal_sum_sq_le_of_small_ball`: single-scale and multi-scale small-ball tensorization for sums of squares of independent random variables.
- `ProbabilityTheory.exists_net_closedBall_euclidean`, `ProbabilityTheory.exists_net_unitSphere_euclidean`, `ProbabilityTheory.exists_net_closedBall_submodule`: volumetric `ε`-nets in Euclidean balls, spheres, and linear subspaces.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*; [Rudelson & Vershynin 2009](https://doi.org/10.1002/cpa.20294), *Smallest singular value of a random rectangular matrix*


### Berry–Esseen Small-Ball Bounds for Linear Combinations of Independent Random Variables

`PaperLib.Probability.AntiConcentration.LinearSmallBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/LinearSmallBall.lean) · 6 public theorems · 0 definitions · 576 lines

This module derives quantitative one-dimensional small-ball (anti-concentration) inequalities for weighted linear combinations $\sum_{k \in \iota} a_k \xi_k$ of mutually independent centered real random variables with unit variance lower bound and uniform third absolute moment bound, following the classical Berry–Esseen argument (Rudelson–Vershynin, Corollary 2.9).

**Main declarations**

- `ProbabilityTheory.measureReal_abs_sum_mul_sub_le_of_berryEsseen`: pointwise small-ball bound with the sharp cubic Lyapunov ratio $\sum_k |a_k|^3 / \|a\|_2^3$.
- `ProbabilityTheory.measureReal_abs_sum_mul_sub_le_l3_div_l2`: corollary with the linear $\ell^3 / \ell^2$ norm ratio $\|a\|_3 / \|a\|_2$.
- `ProbabilityTheory.iSup_measureReal_abs_sum_mul_sub_le_of_berryEsseen`: uniform Lévy concentration bound over all centers $v \in \mathbb{R}$ with the cubic Lyapunov ratio.
- `ProbabilityTheory.iSup_measureReal_abs_sum_mul_sub_le_l3_div_l2`: uniform Lévy concentration bound over all centers $v \in \mathbb{R}$ with the linear ratio $\|a\|_3 / \|a\|_2$.
- `ProbabilityTheory.exists_berryEsseen_smallBall_witness`: nontrivial intended-domain witness using independent Rademacher random variables.
- `ProbabilityTheory.exists_berryEsseen_smallBall_sharpness_counterexample`: sharpness check showing that dropping the unit lower bound on the variances invalidates both small-ball bounds.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Esseen 1968](https://doi.org/10.1007/bf00531753), *On the concentration function of a sum of independent random variables*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


### Quantitative Log-Concave and Independent-Sum Anti-Concentration

`PaperLib.Probability.AntiConcentration.LogConcave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/LogConcave.lean) · 33 public theorems · 0 definitions · 1,463 lines

Quantitative small-ball and interval anti-concentration bounds for 1D log-concave probability densities, log-concave probability measures, and finite sums of mutually independent random variables with log-concave or uniform-interval marginals (Bobkov–Chistyakov 2015, Section 2 / Proposition 2.1):

1. **Pointwise supremum vs. variance**: for any 1D log-concave probability density `φ : ℝ → ℝ` and any `m : ℝ`, `φ m ^ 2 * Var[id; μ_φ] ≤ 1` (`IsLogConcaveDensity.sq_mul_variance_le_one`), proved by shift-rescaling to `h 0 = 1` and comparing first and second half-line moments against exponential densities via convexity of superlevel crossings.
2. **Bobkov–Chistyakov interval anti-concentration**: every 1D log-concave probability measure `μ` satisfies `0 < Var[id; μ]` and, for any `x : ℝ` and `t ≥ 0`, `μ.real (Set.Icc x (x + t)) ≤ t / √(Var[id; μ] + t ^ 2 / 12)` (`IsLogConcaveMeasure.measureReal_Icc_le`), obtained by convolving `μ` with the uniform density on `[-t / 2, t / 2]` (variance `t ^ 2 / 12`) and applying the supremum bound at `m = x + t / 2`. Derived ball bounds give `μ.real {z | |z - b| ≤ t} ≤ 2 * t / √(Var[id; μ])` and the strict `< t` variant.
3. **Independent finite-sum corollaries**: for mutually independent real random variables `(X_i)_{i ∈ s}` with log-concave or `Uniform[a_i, b_i]` laws (`a_i < b_i`), closure under convolution (`IsLogConcaveMeasure.piMeasureConv`) yields explicit `L^2`-standard-deviation anti-concentration bounds for `∑ i ∈ s, X_i` and weighted combinations `∑ i ∈ s, c_i * X_i` allowing zero weights `c_i = 0` provided `0 < ∑ i ∈ s, c_i ^ 2 * (b_i - a_i) ^ 2`.
4. **Non-vacuity and sharpness witnesses**: standard Gaussian `stdGaussian ℝ`, exact equality at `0` for the one-sided exponential density `e^{-x} 1_{[0, ∞)}`, `Fin 2` weighted uniform-interval sums, zero-coefficient sharpness, and a bimodal non-log-concave counterexample.

**Main declarations**

- `MeasureTheory.IsLogConcaveDensity.sq_mul_variance_le_one`, `MeasureTheory.IsLogConcaveDensity.le_inv_sqrt_variance`.
- `MeasureTheory.IsLogConcaveMeasure.memLp_id_two`, `MeasureTheory.IsLogConcaveMeasure.variance_id_pos`, `ProbabilityTheory.variance_id_cond_Icc`, `MeasureTheory.pdf.IsUniform.variance_Icc`, `MeasureTheory.pdf.IsUniform.isLogConcaveMeasure_map_Icc`, `MeasureTheory.IsLogConcaveMeasure.measureReal_Icc_le`, `MeasureTheory.IsLogConcaveMeasure.measureReal_Icc_le_div_sqrt_variance`, `MeasureTheory.IsLogConcaveMeasure.measureReal_abs_sub_le_le`, `MeasureTheory.IsLogConcaveMeasure.measureReal_abs_sub_lt_le`.
- `ProbabilityTheory.iIndepFun.isLogConcaveMeasure_map_sum`, `ProbabilityTheory.iIndepFun.measureReal_sum_mem_Icc_le_of_isLogConcaveMeasure`, `ProbabilityTheory.iIndepFun.measureReal_sum_abs_sub_le_le_of_isLogConcaveMeasure`, `ProbabilityTheory.iIndepFun.measureReal_sum_abs_sub_lt_le_of_isLogConcaveMeasure`, `ProbabilityTheory.iIndepFun.measureReal_sum_mul_abs_sub_le_le_of_isLogConcaveMeasure`, `ProbabilityTheory.iIndepFun.measureReal_sum_mul_abs_sub_lt_le_of_isLogConcaveMeasure`, `ProbabilityTheory.iIndepFun.variance_sum_of_isUniform_Icc`, `ProbabilityTheory.iIndepFun.variance_sum_mul_of_isUniform_Icc`, `ProbabilityTheory.iIndepFun.measureReal_sum_mem_Icc_le_of_isUniform_Icc`, `ProbabilityTheory.iIndepFun.measureReal_sum_abs_sub_le_le_of_isUniform_Icc`, `ProbabilityTheory.iIndepFun.measureReal_sum_abs_sub_lt_le_of_isUniform_Icc`, `ProbabilityTheory.iIndepFun.measureReal_sum_abs_sub_le_le_of_isUniform_Icc_sum`, `ProbabilityTheory.iIndepFun.measureReal_sum_abs_sub_lt_le_of_isUniform_Icc_sum`, `ProbabilityTheory.iIndepFun.measureReal_sum_mul_abs_sub_le_le_of_isUniform_Icc`, `ProbabilityTheory.iIndepFun.measureReal_sum_mul_abs_sub_lt_le_of_isUniform_Icc`, `ProbabilityTheory.iIndepFun.measureReal_sum_mul_abs_sub_le_le_of_isUniform_Icc_sum`, `ProbabilityTheory.iIndepFun.measureReal_sum_mul_abs_sub_lt_le_of_isUniform_Icc_sum`.
- Witnesses: `ProbabilityTheory.logConcave_stdGaussian_real_witness`, `ProbabilityTheory.oneSidedExpPDF_sq_mul_variance_eq_one_witness`, `ProbabilityTheory.uniform_Icc_fin2_weighted_sum_witness`, `ProbabilityTheory.uniform_Icc_zero_coeff_sharpness_witness`, `ProbabilityTheory.bimodal_non_logConcave_counterexample_witness`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Carbery & Wright 2001](https://doi.org/10.4310/mrl.2001.v8.n3.a1), *Distributional and L^q norm inequalities for polynomials over convex bodies in R^n*; [Ball 1986](https://doi.org/10.1090/s0002-9939-1986-0840631-0), *Cube slicing in R^n*


### Matrix, Subspace, and Weighted Essential Least Common Denominators

`PaperLib.Probability.AntiConcentration.MatrixLCD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/MatrixLCD.lean) · 36 public theorems · 3 definitions · 812 lines

This module develops the matrix, subspace, and weighted essential Least Common Denominators (LCD) in Euclidean space, built on the Euclidean torus distance `ProbabilityTheory.torusNorm` and the positive logarithm `Real.posLog`.

**Main declarations**

- `ProbabilityTheory.matrixLCD`: essential LCD of a real `m × n` matrix `V` with parameters `L₀, α₀`, together with nonnegativity, zero/negation invariance, nonemptiness, infimum characterizations, parameter antitonicity, positive rescaling, spectral-norm lower bound `ProbabilityTheory.div_le_matrixLCD`, and strict positivity `ProbabilityTheory.matrixLCD_pos`.
- `ProbabilityTheory.subspaceLCD`: essential LCD of a subspace `E : Submodule ℝ (EuclideanSpace ℝ (Fin n))`, with nonemptiness, infimum characterizations, antitonicity in both `α₀` and `E`, the lower bound `L₀ / α₀ ≤ subspaceLCD L₀ α₀ E`, positivity, and isometric identification `ProbabilityTheory.matrixLCD_eq_subspaceLCD_of_isOrthonormalFrame`.
- `ProbabilityTheory.weightedMatrixLCD`: weighted essential LCD for a tuple of vectors with positive weights `t`, with nonemptiness, infimum characterizations, parameter antitonicity, and two-sided equivalence with `matrixLCD` under `Matrix.IsAlmostOrthogonal` (`ProbabilityTheory.weightedMatrixLCD_bounds_of_isAlmostOrthogonal` and `ProbabilityTheory.weightedMatrixLCD_bounds_quarter`).
- `ProbabilityTheory.matrixLCD_one_witness`, `ProbabilityTheory.subspaceLCD_top_witness`, `ProbabilityTheory.weightedMatrixLCD_basis_witness`: concrete positive and sharpness witnesses on `ℝ²`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Rudelson & Vershynin 2009](https://doi.org/10.1002/cpa.20294), *Smallest singular value of a random rectangular matrix*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


### Maximum of Density, Rogozin's Convolution Theorem, and Ball's Linear-Form Bounds

`PaperLib.Probability.AntiConcentration.MaxDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/MaxDensity.lean) · 34 public theorems · 5 definitions · 806 lines

Flags: 2 formalization caveats

Defines `MeasureTheory.Measure.maxDensity` and `ProbabilityTheory.maxDensity` (`⊤` when non-AC) and proves Rogozin's convolution theorem (B. A. Rogozin, *Theory Probab. Appl.* 32 (1987), 48–56), Hensley's variance-density bound (D. Hensley, *Proc. Amer. Math. Soc.* 73 (1979), 95–100), and Ball's linear-form bounds (K. Ball, *Proc. Amer. Math. Soc.* 97 (1986), 465–473).

**Public declarations** (extracted from source; the module docstring lists none)

`maxDensity`, `maxDensity_def`, `maxDensity_of_absolutelyContinuous`, `maxDensity_of_not_absolutelyContinuous`, `maxDensity_le_iff`, `maxDensity_withDensity`, `maxDensity_withDensity_ofReal_le`, `maxDensity_uniformMeasure`, `maxDensity_dirac`, `maxDensity_conv_le`, `maxDensity`, `maxDensity_def`, `maxDensity_of_hasPDF`, `maxDensity_of_not_hasPDF`, `maxDensity_eq_map_maxDensity`, `HasLaw.maxDensity_eq`, `maxDensity_congr_ae`, `maxDensity_congr_identDistrib`, `maxDensity_le_iff`, `maxDensity_le_ofReal_iff`, `maxDensity_withDensity_ofReal_le`, `maxDensity_affine`, `maxDensity_const_mul`, `maxDensity_neg`, `maxDensity_add_const`, `maxDensity_sub_const`, `IndepFun.maxDensity_add_le_left`, `IndepFun.maxDensity_add_le_right`, `IndepFun.maxDensity_add_le`, `maxDensity_sum_le_uniform`, `maxDensity_sum_le_uniform_pi`, `le_maxDensity_of_variance_pos`, `maxDensity_linearForm_uniform_le`, `one_le_maxDensity_linearForm_uniform`, `maxDensity_linearForm_uniform_fin1`, `maxDensity_linearForm_uniform_fin2`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Ball 1986](https://doi.org/10.1090/s0002-9939-1986-0840631-0), *Cube slicing in R^n*; [Rogozin 1961](https://doi.org/10.1137/1106010), *On the Increase of Dispersion of Sums of Independent Random Variables*; [Rudelson & Vershynin 2014](https://doi.org/10.1093/imrn/rnu243), *Small Ball Probabilities for Linear Images of High-Dimensional Distributions*


### Fourier Anti-Concentration for Poisson–Binomial Distributions

`PaperLib.Probability.AntiConcentration.PoissonBinomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/PoissonBinomial.lean) · 21 public theorems · 2 definitions · 692 lines

Standard Lean axioms Fourier-analytic anti-concentration bounds for `TauCeti.Probability.poissonBinomialMeasure p` and for counts of independent measurable events:

1. **Variance and standard deviation**: `poissonBinomialVar` (`∑ i, p_i (1 - p_i)`) and `poissonBinomialStdDev` (`√(poissonBinomialVar p)`), linked to the variance of the real-cast Poisson–binomial law (`TauCeti.Probability.variance_id_map_cast_poissonBinomialMeasure`).
2. **Fourier inversion and characteristic-modulus decay**: exact orthogonality on `[0, 1]`, Fourier inversion for singleton point masses `(poissonBinomialMeasure p).real {k}`, the Bernoulli characteristic-factor identity `‖(1 - p) + p e^{2π i θ}‖² = 1 - 4 p (1 - p) sin²(π θ)`, exponential upper bound `exp(-2 σ² sin²(π θ))`, and reduction to `2 ∫₀^{1/2}`.
3. **Non-asymptotic anti-concentration bounds**: universal multiplicative bound `σ · P({k}) ≤ √π / (2 √2)` via Jordan's inequality and the Gaussian integral, guarded division bound `P({k}) ≤ (√π / (2 √2)) / σ` for `0 < σ`, and corollaries for counts of independent events via `ProbabilityTheory.iIndepFun.hasLaw_card_filter_mem`.
4. **Asymptotically sharp bound**: for every `ε > 0`, a uniform threshold `σ₀ > 0` above which `σ · P({k}) ≤ 1 / √(2π) + ε` (and `P({k}) ≤ (1 / √(2π) + ε) / σ`), proved via continuity of `Real.sinc` near `0` and exponential tail decay away from `0`.
5. **Non-vacuity and sharpness witnesses**: concrete `Fin 2` non-degenerate witness `p = ![1/2, 1/3]` and zero-variance sharpness witness `p = fun _ ↦ 0` demonstrating the necessity of `0 < σ`.

**Main declarations**

- `ProbabilityTheory.poissonBinomialVar`, `ProbabilityTheory.poissonBinomialVar_def`, `ProbabilityTheory.poissonBinomialVar_nonneg`, `ProbabilityTheory.poissonBinomialVar_eq_variance`, `ProbabilityTheory.poissonBinomialVar_pos_iff`.
- `ProbabilityTheory.poissonBinomialStdDev`, `ProbabilityTheory.poissonBinomialStdDev_def`, `ProbabilityTheory.poissonBinomialStdDev_nonneg`, `ProbabilityTheory.sq_poissonBinomialStdDev`, `ProbabilityTheory.poissonBinomialStdDev_pos_iff`.
- `ProbabilityTheory.integral_zero_one_cexp_two_pi_sub`, `ProbabilityTheory.poissonBinomialMeasure_real_singleton_eq_integral_charFun`, `ProbabilityTheory.norm_sq_one_sub_add_mul_cexp_two_pi`, `ProbabilityTheory.norm_charFun_map_cast_poissonBinomialMeasure_le`, `ProbabilityTheory.poissonBinomialMeasure_real_singleton_le_two_mul_integral_exp_sin_sq`.
- `ProbabilityTheory.poissonBinomialStdDev_mul_measureReal_singleton_le`, `ProbabilityTheory.poissonBinomialMeasure_real_singleton_le_div_stdDev`, `ProbabilityTheory.iIndepFun.stdDev_mul_measureReal_card_filter_mem_le`, `ProbabilityTheory.iIndepFun.measureReal_card_filter_mem_le_div_stdDev`.
- `ProbabilityTheory.exists_stdDev_ge_poissonBinomialStdDev_mul_measureReal_singleton_le`, `ProbabilityTheory.exists_stdDev_ge_poissonBinomialMeasure_real_singleton_le`.
- `ProbabilityTheory.poissonBinomial_anticoncentration_fin2_witness`, `ProbabilityTheory.poissonBinomial_anticoncentration_zero_sharpness_witness`.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Darroch 1964](https://doi.org/10.1214/aoms/1177703287), *On the Distribution of the Number of Successes in Independent Trials*; [Samuels 1965](https://doi.org/10.1214/aoms/1177699998), *On the Number of Successes in Independent Trials*; [Esseen 1968](https://doi.org/10.1007/bf00531753), *On the concentration function of a sum of independent random variables*


### Log-Concavity, Mode Localization, and Discrete Curvature for Poisson–Binomial Laws

`PaperLib.Probability.AntiConcentration.PoissonBinomialCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/PoissonBinomialCurvature.lean) · 12 public theorems · 2 definitions · 912 lines

Standard Lean axioms results establishing discrete log-concavity, integer-mean mode localization, Chebyshev modal lower bounds, and Fourier-analytic finite-difference and discrete curvature bounds for `TauCeti.Probability.poissonBinomialMeasure p`.

**Main declarations**

- `ProbabilityTheory.poissonBinomialMeasure_real_singleton_logConcave`
- `ProbabilityTheory.poissonBinomialMeasure_real_singleton_le_of_local_mode`
- `ProbabilityTheory.isDiscreteMode_poissonBinomialMeasure_of_sum_eq`
- `ProbabilityTheory.sum_poissonBinomialMeasure_real_singleton`
- `ProbabilityTheory.sum_mul_poissonBinomialMeasure_real_singleton`
- `ProbabilityTheory.sum_sq_sub_mean_mul_poissonBinomialMeasure_real_singleton`
- `ProbabilityTheory.poissonBinomialMeasure_real_singleton_ge_of_sum_eq`
- `ProbabilityTheory.abs_poissonBinomialMeasure_add_one_sub_sub_one_le`
- `ProbabilityTheory.abs_poissonBinomialMeasure_sub_avg_le`
- `ProbabilityTheory.poissonBinomialMeasure_sq_sub_mul_le`
- `ProbabilityTheory.poissonBinomialMeasure_ratio_gap_le_of_sum_eq`
- `ProbabilityTheory.poissonBinomialCurvature_heterogeneous_witness`

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*; [Darroch 1964](https://doi.org/10.1214/aoms/1177703287), *On the Distribution of the Number of Successes in Independent Trials*; [Samuels 1965](https://doi.org/10.1214/aoms/1177699998), *On the Number of Successes in Independent Trials*


### Linear Forms of Independent Rademacher Variables: Anti-Concentration and Extremal Bounds

`PaperLib.Probability.AntiConcentration.RademacherLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/RademacherLinear.lean) · 9 public theorems · 0 definitions · 680 lines

This module bridges `ProbabilityTheory.rademacherProductMeasure` and `ProbabilityTheory.uniformBoolCubeMeasure`, proves reflection symmetry of linear Rademacher forms $\langle v, \varepsilon\rangle$, computes exact second moments and fourth-moment Khintchine bounds, establishes unconditional Paley–Zygmund two-sided and one-sided anti-concentration inequalities for every threshold $t \in [0, 1]$, and evaluates the exact extremal probabilities on $\mathbb{R}^6$ at the normalized all-ones vector $v = (1/\sqrt{6}, \dots, 1/\sqrt{6})$. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ProbabilityTheory.rademacherProductMeasure_eq_uniformBoolCubeMeasure`, `PaperLib.ProbabilityTheory.rademacherProductMeasure_map_neg`, `PaperLib.ProbabilityTheory.rademacherLinear_oneSided_ge_half_twoSided`: identification of `rademacherProductMeasure` with `uniformBoolCubeMeasure`, invariance under bitwise negation, and comparison between one-sided and two-sided tail probabilities.
- `PaperLib.ProbabilityTheory.integral_inner_rademacherEuclideanVec_sq`, `PaperLib.ProbabilityTheory.integral_inner_rademacherEuclideanVec_pow_four_le`: second-moment identity $\mathbb{E}[\langle v, \varepsilon\rangle^2] = \|v\|_2^2$ and fourth-moment bound $\mathbb{E}[\langle v, \varepsilon\rangle^4] \le 3\|v\|_2^4$.
- `PaperLib.ProbabilityTheory.rademacherLinear_twoSided_antiConcentration`, `PaperLib.ProbabilityTheory.rademacherLinear_oneSided_antiConcentration`, `PaperLib.ProbabilityTheory.rademacherLinear_half_antiConcentration`: unconditional Paley–Zygmund lower bounds $(1 - t^2)^2 / 3$ (two-sided) and $(1 - t^2)^2 / 6$ (one-sided) for all $t \in [0, 1]$, with the specialization $t = 1/2$ giving $3/32$.
- `PaperLib.ProbabilityTheory.rademacherLinear_fin6_extremal`: exact values $7/32$ (two-sided) and $7/64$ (one-sided) on `Fin 6` for $v = (1/\sqrt{6}, \dots, 1/\sqrt{6})$.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Montgomery-Smith 1990](https://doi.org/10.1090/s0002-9939-1990-1013975-0), *The Distribution of Rademacher Sums*; [Keller & Klein 2022](https://doi.org/10.1016/j.aim.2022.108558), *Proof of Tomaszewski's conjecture on randomly signed sums*; [Erdős 1945](https://doi.org/10.1090/s0002-9904-1945-08454-7), *On a lemma of Littlewood and Offord*


### Rudelson–Vershynin Small-Ball Inequality via Brascamp–Lieb

`PaperLib.Probability.AntiConcentration.RudelsonVershynin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/RudelsonVershynin.lean) · 4 public theorems · 1 definitions · 782 lines

This module proves the continuous small-ball inequality of Rudelson–Vershynin (2015, Theorem 1.1) for linear combinations of independent real random variables with linearly bounded Lévy concentration, via Keith Ball's rank-one Brascamp–Lieb cube-slicing argument: if `a : Fin n → Ω → ℝ` are independent measurable real random variables satisfying `levyConcentration μ (a j) ε ≤ K * ε` for all `j` and `ε > 0`, and `u : Fin n → ℝ` is a unit vector (`∑ j, u j ^ 2 = 1`), then for every `ε > 0`, $$\mu\!\left(\left\{\omega : \left|\sum_j a_j(\omega) u_j\right| \le \varepsilon\right\}\right) \le e^{1/2} K \varepsilon \le 2 K \varepsilon,$$ and the same bound holds for `levyConcentration μ (fun ω ↦ ∑ j, a j ω * u j) ε`. Since `Real.exp (1 / 2) ≤ 2`, both bounds also hold unconditionally with constant `2` under standard Lean axioms via `ProbabilityTheory.measureReal_abs_sum_mul_le_two_of_levyConcentration` and `ProbabilityTheory.levyConcentration_sum_mul_le_two`.

**Main declarations**

- `ProbabilityTheory.measureReal_abs_sum_mul_le_of_levyConcentration`: small-ball bound `μ.real {ω | |∑ j, a j ω * u j| ≤ ε} ≤ Real.exp (1 / 2) * K * ε` for independent measurable random variables with uniform linear Lévy concentration bound `K`.
- `ProbabilityTheory.levyConcentration_sum_mul_le`: Lévy concentration bound `levyConcentration μ (fun ω ↦ ∑ j, a j ω * u j) ε ≤ Real.exp (1 / 2) * K * ε`.
- `ProbabilityTheory.measureReal_abs_sum_mul_le_two_of_levyConcentration`: constant-`2` small-ball bound `μ.real {ω | |∑ j, a j ω * u j| ≤ ε} ≤ 2 * K * ε`.
- `ProbabilityTheory.levyConcentration_sum_mul_le_two`: constant-`2` Lévy concentration bound `levyConcentration μ (fun ω ↦ ∑ j, a j ω * u j) ε ≤ 2 * K * ε`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rudelson & Vershynin 2014](https://doi.org/10.1093/imrn/rnu243), *Small Ball Probabilities for Linear Images of High-Dimensional Distributions*; [Ball 1986](https://doi.org/10.1090/s0002-9939-1986-0840631-0), *Cube slicing in R^n*


### Subvector Least Common Denominator Bounds and Rudelson–Vershynin Nets

`PaperLib.Probability.AntiConcentration.SubvectorLCDNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/SubvectorLCDNet.lean) · 29 public theorems · 4 definitions · 926 lines

Reusable anti-concentration and net-approximation infrastructure building on `PaperLib.Probability.AntiConcentration.LeastCommonDenom`:

1. **LCD attainment and unnormalized subvector LCD**:
- `ProbabilityTheory.torusNorm_leastCommonDenom_le`: closedness-attainment bound `torusNorm (D • v) ≤ min (γ * ‖D • v‖₂) √(α n)` for `D = leastCommonDenom α γ v`.
- `ProbabilityTheory.unnormSubvectorLCD`: unnormalized subvector LCD `inf_{|I| ≥ (1 - 2μ)n} leastCommonDenom α γ (restrictVec I v)` (`eq:Dhat-def`), together with monotonicity, attainment `unnormSubvectorLCD_exists_min`, and comparison bridges to the normalized `ProbabilityTheory.subvectorLCD`.
2. **Flat-subset lower bounds (`\label{lem:LwO-application}`)**:
- `ProbabilityTheory.unnormSubvectorLCD_ge_of_flat_subset`: `(2 κ₁)⁻¹ √n` lower bound for flat coordinates of cardinality `d`.
- `ProbabilityTheory.subvectorLCD_ge_of_flat_subset`: `(κ₀ / (2 κ₁)) √(d / 2)` lower bound for the normalized `subvectorLCD`.
3. **Rudelson–Vershynin net `G_ε` (`\label{eq:Gepsdef}`, `\label{fact:RVnetsize}`, `\label{lem:RVnetapprox}`)**:
- `ProbabilityTheory.rvLatticePts`, `ProbabilityTheory.rvEmbed`, `ProbabilityTheory.rvNet`, unit-norm property `mem_rvNet_norm_eq_one`, approximation `rvNet_approx`, cardinality bound `rvNet_card_le`, internal subset net `rvNet_approx_subset`, and a `[Nontrivial]` witness in `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `ProbabilityTheory.torusNorm_leastCommonDenom_le`.
- `ProbabilityTheory.unnormSubvectorLCD`, `ProbabilityTheory.unnormSubvectorLCD_exists_min`, `ProbabilityTheory.subvectorLCD_le_unnormSubvectorLCD`, `ProbabilityTheory.mul_unnormSubvectorLCD_le_subvectorLCD`.
- `ProbabilityTheory.unnormSubvectorLCD_ge_of_flat_subset`, `ProbabilityTheory.subvectorLCD_ge_of_flat_subset`.
- `ProbabilityTheory.rvLatticePts`, `ProbabilityTheory.rvEmbed`, `ProbabilityTheory.rvNet`, `ProbabilityTheory.mem_rvNet_norm_eq_one`, `ProbabilityTheory.rvNet_approx`, `ProbabilityTheory.rvNet_card_le`, `ProbabilityTheory.rvNet_approx_subset`, `ProbabilityTheory.rvNet_nontrivial_witness`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*; [Rudelson & Vershynin 2009](https://doi.org/10.1002/cpa.20294), *Smallest singular value of a random rectangular matrix*


### Symmetric Beta Tail Anti-Concentration and Spherical Projections

`PaperLib.Probability.AntiConcentration.SymmetricBeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AntiConcentration/SymmetricBeta.lean) · 8 public theorems · 0 definitions · 455 lines

This module establishes explicit dimension-free anti-concentration bounds for symmetric Beta distributions $\mathrm{Beta}\!\left(\frac{d-1}{2}, \frac{d-1}{2}\right)$ and their induced one-dimensional linear projections on Euclidean unit spheres $\mathbb{S}^{d-1}$ for all $d \ge 2$:

1. **Midpoint symmetry**: `ProbabilityTheory.regularizedIncompleteBeta_symm_half` proves $I_{1/2}(a, a) = 1/2$ for every $a > 0$ from the reflection identity $I_x(a, b) = 1 - I_{1-x}(b, a)$.
2. **Stirling lower bound for the central Beta function**: `ProbabilityTheory.le_beta_self_of_one_le` combines continuous Stirling bounds (`PaperLib.Analysis.SpecialFunctions.StirlingGamma`) to bound $B(a, a) = \Gamma(a)^2 / \Gamma(2a)$ from below for $a \ge 1$.
3. **Symmetric Beta tail anti-concentration**: `ProbabilityTheory.betaSymmHalfAntiConcentration` proves that for every $d \ge 2$, $$ \mathbb{P}_{X \sim \mathrm{Beta}((d-1)/2, (d-1)/2)} \!\left(X > \frac{1}{2} + \frac{1}{2\sqrt{d}}\right) \ge \frac{1}{2} - \frac{e^{1/12}}{\sqrt{2\pi}} > 0. $$
4. **Spherical projection corollary**: `ProbabilityTheory.uniformSphereMeasure_inner_antiConcentration` deduces $\mathbb{P}_{u \sim \mathcal{U}(\mathbb{S}^{d-1})}(\langle v, u\rangle \ge 1/\sqrt{d}) \ge 1/2 - e^{1/12}/\sqrt{2\pi}$ for every unit vector $v$ in a real inner product space of dimension $d \ge 2$.

**Main declarations**

- `ProbabilityTheory.regularizedIncompleteBeta_symm_half`
- `ProbabilityTheory.le_beta_self_of_one_le`
- `ProbabilityTheory.regularizedIncompleteBeta_half_add_inv_two_sqrt_le`
- `ProbabilityTheory.betaSymmHalfAntiConcentration`
- `ProbabilityTheory.half_sub_exp_one_div_twelve_div_sqrt_two_pi_pos`
- `ProbabilityTheory.uniformSphereMeasure_inner_antiConcentration`
- `ProbabilityTheory.betaSymmHalfAntiConcentration_dim_two_witness`
- `ProbabilityTheory.betaSymmHalfAntiConcentration_above_one_sharp`

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Rudelson & Vershynin 2014](https://doi.org/10.1093/imrn/rnu243), *Small Ball Probabilities for Linear Images of High-Dimensional Distributions*; [Ball 1986](https://doi.org/10.1090/s0002-9939-1986-0840631-0), *Cube slicing in R^n*


