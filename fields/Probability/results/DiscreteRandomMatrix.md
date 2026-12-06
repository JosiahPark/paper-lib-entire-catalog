# Discrete Random Matrix

Area `PaperLib.Probability.DiscreteRandomMatrix` of DeepMind's PaperLib: 4 modules, 205 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 135 | Point-Mass Anti-Concentration, Random Matrix Ensembles, and Smallest Singular Values |
| `FiniteLocalRing` | 57 | Discrete Random Matrix Ensembles and Fourier Estimates over Finite Local Rings |
| `Singularity` | 7 | Bourgain--Vu--Wood Exponential Singularity Bound for Discrete Random Matrices |
| `SmallestSingularValue` | 6 | Jain--Sah--Sawhney Smallest Singular Value Tail for Discrete Random Matrices |

### Point-Mass Anti-Concentration, Random Matrix Ensembles, and Smallest Singular Values

`PaperLib.Probability.DiscreteRandomMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DiscreteRandomMatrix/Basic.lean) · 135 public theorems · 14 definitions · 1,464 lines

Flags: 1 formalization caveat

This module develops the shared Layer 3 measure-theoretic and matrix-analytic foundations for discrete random matrix theory, connecting point-mass anti-concentration (`MeasureTheory.maxPointMass`, `ProbabilityTheory.maxPointMassRV`), real Bernoulli laws (`ProbabilityTheory.realBernoulliMeasure` and its bridge to `ProbabilityTheory.bernoulliMeasure`), independent and concentration-bounded random matrix and vector ensembles (`ProbabilityTheory.IsIIDMatrix`, `ProbabilityTheory.IsIndepBoundedMatrix`), single-variable conditioning bounds, and the variational smallest singular value (`Matrix.smallestSingularValue`) together with its operator SVD identification and unconditional $n = 1, 2$ base cases.

**Main declarations**

- `MeasureTheory.maxPointMass`, `MeasureTheory.maxPointMass_def`, `MeasureTheory.measureReal_singleton_le_maxPointMass`, `MeasureTheory.maxPointMass_le_iff`, `MeasureTheory.maxPointMass_le_one`, `MeasureTheory.maxPointMass_dirac`, `MeasureTheory.maxPointMass_pos_of_finset`: supremum point mass $|\mu|_\infty = \sup_a \mu(\{a\})$ of a measure $\mu$ and strict positivity for finitely supported probability measures.
- `MeasureTheory.atomicSet`, `MeasureTheory.countable_atomicSet`, `MeasureTheory.measurableSet_atomicSet`, `MeasureTheory.measure_singleton_diff_atomicSet`: the countable set of atoms $\{a \mid \mu(\{a\}) > 0\}$ of a finite measure.
- `ProbabilityTheory.maxPointMassRV`, `ProbabilityTheory.maxPointMassRV_def`, `ProbabilityTheory.maxPointMassRV_eq_iSup`, `ProbabilityTheory.measureReal_eq_le_maxPointMassRV`, `ProbabilityTheory.maxPointMassRV_le_one`, `ProbabilityTheory.maxPointMassRV_affine`: point-mass concentration $|\xi|_\infty = \sup_a \mathbb{P}(\xi = a)$ of a random variable and its invariance under non-degenerate affine maps.
- `ProbabilityTheory.IsIIDMatrix`, `ProbabilityTheory.iidMatrixMeasure`, `ProbabilityTheory.iidMatrixVar`, `ProbabilityTheory.isIIDMatrix_iidMatrixMeasure`, `ProbabilityTheory.IsIndepBoundedMatrix`, `ProbabilityTheory.IsIIDMatrix.isIndepBoundedMatrix`, `ProbabilityTheory.IsIndepBoundedMatrix.mono`, `ProbabilityTheory.IsIIDMatrix.submatrix_prod`, `ProbabilityTheory.IsIndepBoundedMatrix.submatrix_prod`: random matrix ensembles $M_n(\mu)$ and $M_n(p)$, canonical product-space realization, monotonicity, and principal submatrix stability.
- `ProbabilityTheory.IsIIDVec`, `ProbabilityTheory.iidVecMeasure`, `ProbabilityTheory.IsIndepBoundedVec`: random vector ensembles and row/column extractions.
- `ProbabilityTheory.realBernoulliMeasure`, `ProbabilityTheory.realBernoulliMeasure_coe_unitInterval`, `ProbabilityTheory.isProbabilityMeasure_realBernoulliMeasure`, `ProbabilityTheory.realBernoulliMeasure_compl_zero_one`, `ProbabilityTheory.maxPointMass_realBernoulliMeasure`, `ProbabilityTheory.maxPointMass_realBernoulliMeasure_half`, `ProbabilityTheory.maxPointMass_bernoulliMeasure`: real-parameter Bernoulli law $\mathrm{Ber}(p) = p_+ \delta_1 + (1 - p)_+ \delta_0$ on $\mathbb{R}$, exact bridge to Mathlib's `ProbabilityTheory.bernoulliMeasure (1 : ℝ) 0 p`, and maximum point mass formulas.
- `ProbabilityTheory.IndepFun.measureReal_mem_and_eq_le_of_forall_mem`, `ProbabilityTheory.IndepFun.measureReal_mem_and_eq_le`, `ProbabilityTheory.IndepFun.measureReal_eq_le`, `ProbabilityTheory.IndepFun.one_sub_mul_le_measureReal_mem_and_ne`: single-variable point-mass conditioning bounds for independent random variables.
- `Matrix.smallestSingularValue`, `Matrix.smallestSingularValue_mul_norm_le`, `Matrix.exists_norm_eq_one_and_eq_smallestSingularValue`, `Matrix.smallestSingularValue_eq_zero_iff_det_eq_zero`, `Matrix.smallestSingularValue_pos_iff_isUnit`, `Matrix.lipschitzWith_smallestSingularValue`, `Matrix.continuous_smallestSingularValue`, `Matrix.measurable_smallestSingularValue`, `Matrix.norm_inv_mulVec_le`, `Matrix.abs_dotProduct_inv_mulVec_le`, `Matrix.smallestSingularValue_eq_singularValues_sub_one`: variational smallest singular value $\sigma_{\min}(M) = \inf_{\|v\|_2 = 1} \|M v\|_2$, Lipschitz continuity, inverse operator bounds, and identification with `(toEuclideanLin M).singularValues (n - 1)` for $n \ge 1$.
- `Matrix.smallestSingularValue_fin_one`, `ProbabilityTheory.measureReal_smallestSingularValue_fin_one_le_eq`, `ProbabilityTheory.IsIndepBoundedMatrix.measureReal_det_fin_one_eq_zero_le`, `ProbabilityTheory.IsIIDMatrix.measureReal_det_fin_one_eq_zero`, `ProbabilityTheory.IsIndepBoundedMatrix.measureReal_det_fin_two_eq_zero_le`, `ProbabilityTheory.measureReal_det_iidMatrixVar_fin_two_realBernoulliMeasure_half`: standard Lean axioms $n = 1$ and $n = 2$ singularity and smallest singular value base cases and exact fair $\{0, 1\}$-Bernoulli evaluation $\mathbb{P}(\det M_2 = 0) = 5 / 8$.

**Literature-linked results**

- *theorem, close match* — Affine invariance and conditioning bounds for point-mass concentration, SVD characterization of the smallest singular value, and low-dimensional base cases. (135 declarations; Tao 2012; Bourgain, Vu & Wood 2009; Tikhomirov 2020)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Bourgain, Vu & Wood 2009](https://doi.org/10.1016/j.jfa.2009.04.016), *On the singularity probability of discrete random matrices*; [Tikhomirov 2020](https://doi.org/10.4007/annals.2020.191.2.6), *Singularity of random Bernoulli matrices*


### Discrete Random Matrix Ensembles and Fourier Estimates over Finite Local Rings

`PaperLib.Probability.DiscreteRandomMatrix.FiniteLocalRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DiscreteRandomMatrix/FiniteLocalRing.lean) · 57 public theorems · 20 definitions · 1,190 lines

Flags: 1 formalization caveat

This module provides paper-independent infrastructure for discrete random matrix ensembles over finite rings and finite local rings, building on `PMF.uniformFintype`, `ProbabilityTheory.pmfTvDist`, and `TauCeti.elementarySubgroup`.

**Main declarations**

- `Matrix.specialLinearSubgroup`, `Matrix.elementarySubgroup_le_specialLinearSubgroup`: image of `SL_n(R)` inside `GL_n(R)` and the inclusion `E_n(R) ≤ SL_n(R)`.
- `ProbabilityTheory.iidMatrixPMF`, `ProbabilityTheory.uniformMatrixPMF`, `ProbabilityTheory.haarSubgroupPMF`, `ProbabilityTheory.haarElementaryPMF`, `ProbabilityTheory.haarSLPMF`: i.i.d., uniform, and subgroup Haar matrix ensembles with left/right invariance and Haar absorption laws.
- `ZMod.residueFieldEquivPrime`, `ZMod.card_residueField_primePow`, `ZMod.ringChar_residueField_primePow`, `ZMod.subring_eq_top`, `ZMod.card_addSubgroup_primePow`: residue field, subring triviality, and additive subgroup count `a + 1` of `ZMod (p ^ a)`.
- `ProbabilityTheory.NotConcentratedModMaximalIdeal`, `ProbabilityTheory.NotAffineProperSubring`: entry-distribution non-degeneracy conditions modulo the maximal ideal and off affine translates of proper subrings, together with the `ℓ^2`-norm and unit-difference characterizations.
- `ProbabilityTheory.pmfAddCharExpect`, `ProbabilityTheory.maxNonUnitFourierNorm`, `ProbabilityTheory.polyOverExpSet`, `ProbabilityTheory.polyOverExpSup`, `ProbabilityTheory.kConstantUpperBound`: additive-character Fourier expectations on finite rings and polynomial-over-exponential constant bounds.
- `ProbabilityTheory.SingleMatrixLocalRingEst`, `ProbabilityTheory.SingleMatrixZModRectEst`, `ProbabilityTheory.LvovLocalRingUniversalityHypothesis`: quantitative single-matrix universality estimate predicates and the named conditional hypothesis corresponding to Theorem 1.1(C) of Lvov (2026).

**Literature-linked results**

- *theorem, close match* — Haar invariance and absorption for matrix ensembles over finite rings, additive subgroup structure of Z / p^a Z, and Plancherel/Fourier total-variation bounds. (57 declarations; Diaconis & Shahshahani 1981; Vershynin 2018; Bourgain, Vu & Wood 2009)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Diaconis & Shahshahani 1981](https://doi.org/10.1007/bf00535487), *Generating a random permutation with random transpositions*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Bourgain, Vu & Wood 2009](https://doi.org/10.1016/j.jfa.2009.04.016), *On the singularity probability of discrete random matrices*


### Bourgain--Vu--Wood Exponential Singularity Bound for Discrete Random Matrices

`PaperLib.Probability.DiscreteRandomMatrix.Singularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DiscreteRandomMatrix/Singularity.lean) · 7 public theorems · 0 definitions · 210 lines

Unconditional formalization from standard Lean axioms and sharpness theory for the Bourgain--Vu--Wood exponential singularity theorem (Bourgain--Vu--Wood 2010, *J. Funct. Anal.* 258, 559--603, Theorem 1.4 / Corollary 3.3). Under uniform point-mass anti-concentration $|\xi_{i,j}|_\infty \le p_0 < 1$ and mutual independence of the $n^2$ entries, the singularity probability $\mathbb{P}(\det M_n = 0)$ decays exponentially in $n$ without any moment, centering, or identical-distribution assumption.

**Main declarations**

- `ProbabilityTheory.bourgain_vu_wood_singularity_bound`: theorem stating that for every $p_0 \in (0, 1)$ there exist $\delta \in (0, 1)$ and $n_0 \ge 1$ such that $\mathbb{P}(\det M = 0) \le \delta^n$ for all $n \ge n_0$, all $p \le p_0$, and all random matrices satisfying `IsIndepBoundedMatrix P M p`.
- `ProbabilityTheory.bourgain_vu_wood_singularity_bound_half`, `ProbabilityTheory.bourgain_vu_wood_submatrix_singularity_bound`, `ProbabilityTheory.bourgain_vu_wood_iid_singularity_bound`: specializations to $p_0 = 1/2$, $k \times k$ submatrices ($n_0 \le k \le n$), and identically distributed ensembles with `maxPointMass μ < 1`.
- `ProbabilityTheory.measureReal_det_iidMatrixVar_dirac_zero_eq_one`, `ProbabilityTheory.not_exists_singularity_decay_at_p_one`: sharpness theorems (under standard Lean axioms) refuting exponential singularity decay at the degenerate endpoint $p_0 = 1$.
- `ProbabilityTheory.exists_repeatedRow_singularity_without_indep`: sharpness theorem (under standard Lean axioms) constructing a repeated-row ensemble with $|\xi_{i,j}|_\infty = 1/2$ and row-wise mutually independent entries whose singularity probability equals $1$ for every $n \ge 2$.

**Literature-linked results**

- *theorem, exact match* — Bourgain-Vu-Wood exponential singularity bound for random matrices with independent anti-concentrated entries, together with endpoint and dependent-row sharpness counterexamples. (7 declarations; Bourgain, Vu & Wood 2009; Kahn, Komlós & Szemerédi 1995; Tikhomirov 2020)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Bourgain, Vu & Wood 2009](https://doi.org/10.1016/j.jfa.2009.04.016), *On the singularity probability of discrete random matrices*; [Kahn, Komlós & Szemerédi 1995](https://doi.org/10.1090/s0894-0347-1995-1260107-2), *On the Probability That a Random +-1-Matrix Is Singular*; [Tikhomirov 2020](https://doi.org/10.4007/annals.2020.191.2.6), *Singularity of random Bernoulli matrices*


### Jain--Sah--Sawhney Smallest Singular Value Tail for Discrete Random Matrices

`PaperLib.Probability.DiscreteRandomMatrix.SmallestSingularValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/DiscreteRandomMatrix/SmallestSingularValue.lean) · 6 public theorems · 0 definitions · 292 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

Canonical Layer 3 megatheorem formalization and standard Lean axioms optimality theory for the Jain--Sah--Sawhney smallest singular value theorem (Jain--Sah--Sawhney 2021, *Geom. Funct. Anal.* 31, 1160--1218, Theorem 1.4). For an $n \times n$ random matrix $M$ with independent and identically distributed entries drawn from a finitely supported Borel probability measure $\mu$ on $\mathbb{R}$ satisfying $|\mu|_\infty < 1$, the lower tail $\mathbb{P}(\sigma_{\min}(M) \le t / \sqrt{n})$ is bounded by $C t + (1 + \varepsilon)^n |\mu|_\infty^n$, achieving the sharp exponential base $|\mu|_\infty$.

**Megatheorems (literature results taken as axioms)**

- `jain_sah_sawhney_smallest_singular_value` — Jain--Sah--Sawhney smallest singular value tail bound for discrete random matrices [Jain, Sah & Sawhney 2021; Tikhomirov 2020; Bourgain, Vu & Wood 2009]

**Main declarations**

- `ProbabilityTheory.jain_sah_sawhney_smallest_singular_value`: canonical `megatheorem` bounding $\mathbb{P}(\sigma_{\min}(M) \le t / \sqrt{n}) \le C t + (1 + \varepsilon)^n |\mu|_\infty^n$ for finitely supported laws $\mu$ with `maxPointMass μ < 1`.
- `ProbabilityTheory.jain_sah_sawhney_exp_tail`, `ProbabilityTheory.jain_sah_sawhney_singularity_rate`, `ProbabilityTheory.jain_sah_sawhney_realBernoulliMeasure_half`: `@[megatheorem_corollary]` consequences giving a fixed exponential decay rate $C t + e^{-c n}$, the sharp singularity bound $\mathbb{P}(\det M = 0) \le (1 + \varepsilon)^n |\mu|_\infty^n$ at $t = 0$, and the fair $\{0, 1\}$-Bernoulli specialization $C t + ((1 + \varepsilon) / 2)^n$.
- `ProbabilityTheory.maxPointMass_pow_le_measureReal_det_eq_zero_realBernoulliMeasure`, `ProbabilityTheory.maxPointMass_pow_le_measureReal_smin_le_zero_realBernoulliMeasure`, `ProbabilityTheory.not_exists_suboptimal_base_jain_sah_sawhney`: standard Lean axioms zero-row lower bounds $|\mu|_\infty^n = (1 - p)^n \le \mathbb{P}(\det M = 0) = \mathbb{P}(\sigma_{\min}(M) \le 0)$ for $\mu = \mathrm{Ber}(p)$ ($p \in (0, 1/2]$) and refutation of any base $\theta |\mu|_\infty$ with $\theta < 1$.

**Literature-linked results**

- *theorem, exact match* — Jain-Sah-Sawhney smallest singular value lower-tail bound with optimal exponential base maxPointMass(mu) for discrete i.i.d. random matrices. (1 declaration; Jain, Sah & Sawhney 2021; Tikhomirov 2020; Bourgain, Vu & Wood 2009)
- *theorem, close match* — Exponential-tail, singularity-rate, and fair-Bernoulli consequences of the Jain-Sah-Sawhney smallest singular value bound. (3 declarations; Jain, Sah & Sawhney 2021; Tikhomirov 2020; Bourgain, Vu & Wood 2009)
- *theorem, close match* — Zero-row Bernoulli lower bounds demonstrating optimality of the base maxPointMass(mu) in the smallest singular value tail. (3 declarations; Jain, Sah & Sawhney 2021; Tikhomirov 2020; Bourgain, Vu & Wood 2009)

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Jain, Sah & Sawhney 2021](https://doi.org/10.1007/s00039-021-00580-6), *Singularity of discrete random matrices*; [Tikhomirov 2020](https://doi.org/10.4007/annals.2020.191.2.6), *Singularity of random Bernoulli matrices*; [Bourgain, Vu & Wood 2009](https://doi.org/10.1016/j.jfa.2009.04.016), *On the singularity probability of discrete random matrices*


