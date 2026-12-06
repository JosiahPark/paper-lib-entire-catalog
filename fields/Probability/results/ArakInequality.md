# Arak Inequality

Area `PaperLib.Probability.ArakInequality` of DeepMind's PaperLib: 13 modules, 238 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompoundPoissonBounds` | 14 | Arak Compound Poisson Concentration Bounds and Structural Pillars |
| `Concentration` | 59 | Concentration Functions, Weighted-Sum Laws, and Companion Compound Poisson Distributions |
| `Esseen` | 3 | Multivariate Esseen Concentration Inequality |
| `FourierLevelSet` | 4 | Fourier Level-Set Extraction and Multidimensional Fejér Packing |
| `GapGeometry` | 26 | Long-Range Generalized Arithmetic Progression Geometry |
| `InverseLittlewoodOfford` | 13 | Optimal Inverse Littlewood–Offord Theory in Euclidean Space |
| `JohnContainment` | 1 | John-Type Symmetric Progression Containment in Euclidean Lattices |
| `JohnProgression` | 11 | John-Type Theorems and Proper Embeddings for Generalized Arithmetic Progressions |
| `Progressions` | 78 | Generalized Arithmetic Progressions, Convex GAPs, and Arak Approximation Functionals |
| `ProperRankReduction` | 1 | Proper Rank Reduction for Symmetric Generalized Arithmetic Progressions |
| `SymmGAPQuotient` | 21 | Quotient Lattices, Kernel Propagation, and Dilation Bounds for Symmetric GAPs |
| `SymmReduction` | 5 | Symmetrized Compound Poisson Reductions for Weighted Sums |
| `UnitCubeBound` | 2 | Arak's Unit-Cube GAP Structural Bound for Compound Poisson Distributions |

### Arak Compound Poisson Concentration Bounds and Structural Pillars

`PaperLib.Probability.ArakInequality.CompoundPoissonBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/CompoundPoissonBounds.lean) · 14 public theorems · 2 definitions · 1,472 lines

Establishes point-mass lower bounds, strict positivity, degenerate base cases, Arak's one-dimensional convex generalized arithmetic progression concentration inequality (`arak_compoundPoisson_cgap_bound`), and Arak's one-dimensional unit-cube generalized arithmetic progression structural bound (`arak_compoundPoisson_unitCube_bound`) together with their companion-law specializations (`concFunc_companionInfDivLaw_le_arakBeta`, `exists_unitCube_companionInfDivLaw_bound`) and totalization-free hypothesis-sharpness counterexamples unconditionally under standard Lean axioms for concentration functions of compound Poisson laws `TauCeti.Probability.compoundPoissonMeasure` and companion infinitely divisible laws `ProbabilityTheory.companionInfDivLaw`.

**Main definitions**

- None (all definitions are imported from `Concentration` and `Progressions`).

**Main results**

- Base cases and positivity bounds (under standard Lean axioms): `ProbabilityTheory.exp_neg_le_concFunc_compoundPoisson`, `ProbabilityTheory.concFunc_compoundPoisson_pos`, `ProbabilityTheory.abs_log_concFunc_compoundPoisson_le`, `ProbabilityTheory.exp_neg_le_concFunc_companionInfDivLaw`, `ProbabilityTheory.concFunc_companionInfDivLaw_pos`, `ProbabilityTheory.concFunc_compoundPoisson_dirac_zero`, `ProbabilityTheory.exists_unitCube_symmSpectralMeasure_single`.
- Arak--Zaitsev CGAP and unit-cube compound Poisson inequalities (under standard Lean axioms): `ProbabilityTheory.arak_compoundPoisson_cgap_bound`, `ProbabilityTheory.arak_compoundPoisson_unitCube_bound`.
- Companion compound Poisson corollaries (under standard Lean axioms): `ProbabilityTheory.concFunc_companionInfDivLaw_le_arakBeta`, `ProbabilityTheory.exists_unitCube_companionInfDivLaw_bound`.
- Hypothesis-sharpness witnesses (under standard Lean axioms): `ProbabilityTheory.arakBeta_dirac_zero`, `ProbabilityTheory.arakBeta_dirac_zero_and_concFunc_eq_one`, `ProbabilityTheory.exists_rate_not_concFunc_compoundPoisson_le_of_arakBeta_zero`.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Arak 1982](https://doi.org/10.1137/1126026), *On the Convergence Rate in Kolmogorov's Uniform Limit Theorem. I*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*


### Concentration Functions, Weighted-Sum Laws, and Companion Compound Poisson Distributions

`PaperLib.Probability.ArakInequality.Concentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/Concentration.lean) · 59 public theorems · 10 definitions · 976 lines

Flags: 1 formalization caveat

Foundational definitions and unconditional (Lean with standard axioms) APIs for multivariate Lévy concentration functions, covering inequalities, symmetrized weighted-sum distributions, tail and weighted-integral functionals, and companion compound Poisson distributions $H^b$.

**Main declarations**

- `ProbabilityTheory.concFunc`: Euclidean/seminormed concentration function $Q(F, \tau) = \sup_{x} F(\overline{B}(x, \tau / 2))$ with monotonicity, positivity, convolution contraction, marginal monotonicity, rescaling, and 1D / $d$-dimensional covering inequalities (`concFunc_le_mul_real`, `concFunc_le_mul_euclidean`, `concFunc_le_mul_euclidean_ceil`).
- `ProbabilityTheory.symmLaw`, `ProbabilityTheory.weightedSumLaw`, `ProbabilityTheory.weightedSumLawReal`, `ProbabilityTheory.symmTailProb`, `ProbabilityTheory.symmLambda`, `ProbabilityTheory.symmTruncMoment`, `ProbabilityTheory.symmSpectralMeasure`, `ProbabilityTheory.companionInfDivLaw`: symmetrization, i.i.d. weighted-sum distributions, tail/integral/truncated-moment functionals $p(\delta)$, $\lambda_d(u)$, $M(\tau)$, and companion compound Poisson laws $H^b$.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Arak 1982](https://doi.org/10.1137/1126026), *On the Convergence Rate in Kolmogorov's Uniform Limit Theorem. I*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*; [Esseen 1968](https://doi.org/10.1007/bf00531753), *On the concentration function of a sum of independent random variables*


### Multivariate Esseen Concentration Inequality

`PaperLib.Probability.ArakInequality.Esseen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/Esseen.lean) · 3 public theorems · 3 definitions · 990 lines

Proves the classical multivariate Esseen concentration inequality (both upper bound and reverse lower bound for nonnegative characteristic functions) strictly in Lean with standard axioms.

**Main declarations**

- `ProbabilityTheory.concFunc_le_integral_charFun_euclidean`: multivariate Esseen inequality $Q(F, \tau) \le C_d\,\tau^d \int_{\|t\| \le 1/\tau} |\widehat{F}(t)|\,dt$.
- `ProbabilityTheory.concFunc_le_integral_charFun_euclidean_scale`: scaled multivariate Esseen inequality over $\{\|t\| \le a / \tau\}$ for arbitrary $a > 0$.
- `ProbabilityTheory.integral_charFun_le_concFunc_euclidean`: reverse Esseen bound for probability measures with real nonnegative characteristic functions, $\tau^d \int_{\|t\| \le 1/\tau} (\widehat{F}(t)).\mathrm{re}\,dt \le C_d\,Q(F, \tau)$.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Esseen 1968](https://doi.org/10.1007/bf00531753), *On the concentration function of a sum of independent random variables*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*


### Fourier Level-Set Extraction and Multidimensional Fejér Packing

`PaperLib.Probability.ArakInequality.FourierLevelSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/FourierLevelSet.lean) · 4 public theorems · 1 definitions · 1,201 lines

Provides reusable Euclidean Fourier, Esseen–Jensen–Fubini, level-set extraction, quadratic torus-distance subadditivity, and multidimensional Fejér packing bounds on `EuclideanSpace ℝ (Fin d)`, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.concFunc_weightedSumLaw_le_integral_torusDist`: Esseen–Jensen–Fubini bound controlling `concFunc (weightedSumLaw μ a) 1` by the ball integral of `exp (-(4 * C₃) * ∑ k, torusDist ⟨u, a k⟩ ^ 2)`.
- `ProbabilityTheory.exists_levelSet_and_good_indices`: level-set extraction and Markov index selection from a lower bound on the torus-distance Laplace integral.
- `ProbabilityTheory.avg_torusDist_sq_sum_le`: quadratic subadditivity of the `S`-averaged squared torus distance for sums of vectors.
- `ProbabilityTheory.card_separated_le_of_avg_torusDist_sq_le`: multidimensional Fejér packing upper bound on `1`-separated finite sets whose pairwise differences have small `S`-averaged squared torus distance.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Arak 1982](https://doi.org/10.1137/1126026), *On the Convergence Rate in Kolmogorov's Uniform Limit Theorem. I*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*


### Long-Range Generalized Arithmetic Progression Geometry

`PaperLib.Probability.ArakInequality.GapGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/GapGeometry.lean) · 26 public theorems · 6 definitions · 1,247 lines

Reusable, paper-independent Euclidean and torsion-free generalized arithmetic progression (GAP) geometry machinery, proved strictly under standard Lean axioms.

**Main declarations**

- `Finset.iterSum`: iterated Minkowski sum $kA$ of a finite subset of an additive commutative group.
- `AddCommGroup.CenteredProgression.kProperCompressionBound`, `AddCommGroup.CenteredProgression.exists_isKProper_subset_le_dim`: $s$-proper compression of centered progressions in torsion-free abelian groups.
- `AddCommGroup.CenteredProgression.shrinkDiv`, `AddCommGroup.CenteredProgression.mem_shrinkDiv_toFinset_of_isKProper_two`: coordinatewise shrinking of a $2$-proper centered progression from $D$-fold multiples.
- `AddCommGroup.CenteredProgression.toSymmGAP`: conversion from `AddCommGroup.CenteredProgression` to `ProbabilityTheory.SymmGAP` preserving image, properness, and cardinality.
- `ProbabilityTheory.volume_iterSum_add_ball_ge`: directional volume growth of iterated Minkowski sums thickened by balls in $\mathbb{R}^d$.
- `ProbabilityTheory.volume_gap_le_of_subset_homogeneity`: volume transfer from a subset $Y \subseteq Q$ to a thickened centered progression $Q$ under a $3$-dilation cardinality bound.
- `ProbabilityTheory.exists_coarsened_proper_gap`: grid coarsening of a bounded-rank centered progression in $\mathbb{R}^d$ to a proper centered progression of controlled cardinality.
- `ProbabilityTheory.exists_long_range_proper_gap`: continuous long-range inverse Freiman theorem in $\mathbb{R}^d$.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao & Vu 2008](https://doi.org/10.1016/j.aim.2008.05.002), *John-type theorems for generalized arithmetic progressions and iterated sumsets*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*


### Optimal Inverse Littlewood–Offord Theory in Euclidean Space

`PaperLib.Probability.ArakInequality.InverseLittlewoodOfford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/InverseLittlewoodOfford.lean) · 13 public theorems · 2 definitions · 985 lines

This module proves the continuous optimal inverse Littlewood–Offord theorem of Nguyen and Vu (`nguyen_vu_optimal_inverse_littlewood_offord`) on Euclidean spaces `EuclideanSpace ℝ (Fin d)` together with its coordinatewise $\ell^\infty$-neighborhood corollary (`nguyen_vu_optimal_inverse_closedNhbdInf`), alongside base-case and hypothesis-sharpness results, all unconditionally under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.mem_closedNhbdInf_of_norm_sub_le`, `ProbabilityTheory.ncard_norm_sub_le_ncard_closedNhbdInf`: comparison between Euclidean $\tau$-neighborhoods and coordinatewise $\ell^\infty$ closed $\tau$-neighborhoods `closedNhbdInf`.
- `ProbabilityTheory.exists_proper_symmGAP_const_weight`: base case under standard Lean axioms constructing a proper symmetric GAP of rank at most $1$ and size at most $3$ whose image contains every term of a constant weight family.
- `ProbabilityTheory.weightedSumLaw_dirac_zero`, `ProbabilityTheory.concFunc_weightedSumLaw_dirac_zero`, `ProbabilityTheory.symmLaw_dirac_zero`: degenerate Dirac concentration identities under standard Lean axioms.
- `ProbabilityTheory.sepWeights`, `ProbabilityTheory.sepWeights_def`, `ProbabilityTheory.sepWeights_apply`, `ProbabilityTheory.ncard_sepWeights_norm_sub_le`, `ProbabilityTheory.sharpness_nguyen_vu_degenerate_dirac`, `ProbabilityTheory.not_nguyen_vu_without_nondegeneracy`: separated Euclidean weights and sharpness counterexamples under standard Lean axioms demonstrating that the symmetrized non-degeneracy hypothesis in the inverse Littlewood–Offord theorem cannot be omitted.
- `ProbabilityTheory.nguyen_vu_optimal_inverse_littlewood_offord`: continuous optimal inverse Littlewood–Offord theorem of Nguyen and Vu (*Adv. Math.* 226(6) (2011), 5298–5319), proved unconditionally under standard Lean axioms via `FourierLevelSet` and `GapGeometry`.
- `ProbabilityTheory.nguyen_vu_optimal_inverse_closedNhbdInf`: simultaneous Euclidean and coordinatewise $\ell^\infty$ (`closedNhbdInf`) approximation corollary.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Nguyen & Vu 2011](https://doi.org/10.1016/j.aim.2011.01.005), *Optimal inverse Littlewood–Offord theorems*; [Tao & Vu 2009](https://doi.org/10.4007/annals.2009.169.595), *Inverse Littlewood–Offord theorems and the condition number of random discrete matrices*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*


### John-Type Symmetric Progression Containment in Euclidean Lattices

`PaperLib.Probability.ArakInequality.JohnContainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/JohnContainment.lean) · 1 public theorems · 4 definitions · 600 lines

Proves Tao--Vu's John-type symmetric progression containment theorem (`ProbabilityTheory.exists_john_symmGAP_lattice_containment`) with explicit constant $c_1 = 2$ under standard Lean axioms, combining John's maximum-volume ellipsoid (`TauCeti`), Minkowski's second theorem on successive minima (`TauCeti`), and Babai/Mahler lattice basis reduction (`PaperLib.NumberTheory.GeometryOfNumbers.BabaiBasis`).

**Main declarations**

- `ProbabilityTheory.exists_john_symmGAP_lattice_containment`: for any compact convex symmetric body $V \subseteq \mathbb{R}^r$ with nonempty interior, any full-rank discrete $\mathbb{Z}$-lattice $\Lambda \subseteq \mathbb{R}^r$, and $t = (2 r)^{3r/2} > 0$, there exists a symmetric GAP $P$ of rank $l \le r$ with $\mathbb{R}$-linearly independent generators in $\Lambda \cap (r \cdot V)$ such that $\mathrm{Image}(P) \subseteq V \cap \Lambda \subseteq \mathrm{Image}(P^t) \subseteq t \cdot V$.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao & Vu 2008](https://doi.org/10.1016/j.aim.2008.05.002), *John-type theorems for generalized arithmetic progressions and iterated sumsets*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*


### John-Type Theorems and Proper Embeddings for Generalized Arithmetic Progressions

`PaperLib.Probability.ArakInequality.JohnProgression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/JohnProgression.lean) · 11 public theorems · 1 definitions · 672 lines

Proves the published John-type symmetric progression containment theorem and strong properness embedding theorem of Tao and Vu (*Adv. Math.* 219(2) (2008), 428--449, Theorems 1.6 and 1.8) under standard Lean axioms (by reduction to `JohnContainment` and `ProperRankReduction`), derives their integer-lattice finite convex-set and Arak $\gamma_{r,s} \le \beta_{r,m}$ corollaries, and establishes low-rank base cases and hypothesis-sharpness counterexamples.

**Main declarations**

- Base cases and sharpness witnesses (under standard Lean axioms): `ProbabilityTheory.johnDilate_pos`, `ProbabilityTheory.exists_john_symmGAP_rank_zero`, `ProbabilityTheory.exists_proper_symmGAP_rank_one`, `ProbabilityTheory.not_proper_symmGAP_zmod_two_dilate_two`, `ProbabilityTheory.not_john_symmGAP_unbounded_univ`.
- Tao--Vu generalized arithmetic progression theorems (under standard Lean axioms): `ProbabilityTheory.tao_vu_john_symmGAP`, `ProbabilityTheory.tao_vu_proper_symmGAP`.
- Integer-lattice and Arak functional corollaries: `ProbabilityTheory.tao_vu_john_symmGAP_inter`, `ProbabilityTheory.tao_vu_proper_symmGAP_one`, `ProbabilityTheory.exists_john_symmGAP_intLattice_of_finite`, `ProbabilityTheory.arakGamma_le_arakBeta_of_john`.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao & Vu 2008](https://doi.org/10.1016/j.aim.2008.05.002), *John-type theorems for generalized arithmetic progressions and iterated sumsets*; [Nguyen & Vu 2011](https://doi.org/10.1016/j.aim.2011.01.005), *Optimal inverse Littlewood–Offord theorems*


### Generalized Arithmetic Progressions, Convex GAPs, and Arak Approximation Functionals

`PaperLib.Probability.ArakInequality.Progressions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/Progressions.lean) · 78 public theorems · 17 definitions · 974 lines

Foundational definitions and unconditional (Lean with standard axioms) APIs for symmetric generalized arithmetic progressions (GAPs), convex generalized arithmetic progressions (CGAPs), closed neighborhoods, and Arak's infimal tail functionals $\beta_{r,m}$ and $\gamma_{r,s}$.

**Main declarations**

- `ProbabilityTheory.SymmGAP`: symmetric generalized arithmetic progressions in an additive commutative group with integer box, evaluation homomorphism, image, size, properness, dilation (`SymmGAP.dilate`, `SymmGAP.prod_dilate_le_mul_prod`), unit-cube GAPs (`SymmGAP.unitCube`), and coordinate-axis direct products (`SymmGAP.pi`).
- `ProbabilityTheory.closedNhbd`, `ProbabilityTheory.closedNhbdInf`, `ProbabilityTheory.IsCGAP`, `ProbabilityTheory.arakBeta`, `ProbabilityTheory.IsGAPProj`, `ProbabilityTheory.arakGamma`: closed $\tau$-neighborhoods, CGAPs $\mathcal{K}_{r,m}$, GAP projections $\mathcal{P}_{r,s}$, and Arak's infimal tail functionals $\beta_{r,m}(W, \tau)$ and $\gamma_{r,s}(W, \tau)$.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Arak 1982](https://doi.org/10.1137/1126026), *On the Convergence Rate in Kolmogorov's Uniform Limit Theorem. I*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*; [Tao & Vu 2008](https://doi.org/10.1016/j.aim.2008.05.002), *John-type theorems for generalized arithmetic progressions and iterated sumsets*


### Proper Rank Reduction for Symmetric Generalized Arithmetic Progressions

`PaperLib.Probability.ArakInequality.ProperRankReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/ProperRankReduction.lean) · 1 public theorems · 4 definitions · 766 lines

Proves Tao--Vu's proper rank-reduction theorem for symmetric generalized arithmetic progressions (GAPs) in torsion-free additive commutative groups (`ProbabilityTheory.exists_proper_symmGAP_of_torsionFree`) with explicit constant $c_2 = 4$, strictly under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.exists_proper_symmGAP_of_torsionFree`: every symmetric GAP $P$ of rank $r$ in a torsion-free additive commutative group $E$ and dilation factor $s \ge 1$ is contained in a symmetric GAP $Q$ of rank $l \le r$ whose $s$-dilate $Q^s$ is proper and whose size satisfies $|Q| \le \bigl(s (4 r)^{6 r}\bigr)^r |P|$.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao & Vu 2008](https://doi.org/10.1016/j.aim.2008.05.002), *John-type theorems for generalized arithmetic progressions and iterated sumsets*; [Nguyen & Vu 2011](https://doi.org/10.1016/j.aim.2011.01.005), *Optimal inverse Littlewood–Offord theorems*


### Quotient Lattices, Kernel Propagation, and Dilation Bounds for Symmetric GAPs

`PaperLib.Probability.ArakInequality.SymmGAPQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/SymmGAPQuotient.lean) · 21 public theorems · 7 definitions · 744 lines

Foundational lattice-quotient and dilation results for symmetric generalized arithmetic progressions (GAPs) in additive commutative groups and Euclidean spaces.

**Main declarations**

- `ProbabilityTheory.SymmGAP.size_dilate_le_ceil_pow_mul`: sharp dilation size bound $\mathrm{size}(P^C) \le \lceil 2C \rceil^r \mathrm{size}(P)$ in any additive commutative group.
- `ProbabilityTheory.SymmGAP.toEuc`, `ProbabilityTheory.SymmGAP.toEuc_injective`: canonical embedding $\mathbb{Z}^r \hookrightarrow \mathbb{R}^r$ and injectivity.
- `ProbabilityTheory.SymmGAP.mem_ker_of_toEuc_mem_span_real`: rational-to-real kernel propagation for homomorphisms $\Phi \colon \mathbb{Z}^r \to E$ into a torsion-free additive commutative group $E$.
- `ProbabilityTheory.SymmGAP.orthoSubspace`, `ProbabilityTheory.SymmGAP.orthoBasisPerp`, `ProbabilityTheory.SymmGAP.orthoProj`, `ProbabilityTheory.SymmGAP.orthoProjSection`, `ProbabilityTheory.SymmGAP.orthoProjLattice`, `ProbabilityTheory.SymmGAP.discreteTopology_orthoProjLattice`, `ProbabilityTheory.SymmGAP.isZLattice_orthoProjLattice`, `ProbabilityTheory.SymmGAP.exists_lift_orthoProj_le`: orthogonal quotient projection $\pi \colon \mathbb{R}^r \to \mathbb{R}^{r - d}$, discrete quotient $\mathbb{Z}$-lattice $\pi(\mathrm{span}_{\mathbb{Z}}(\{e_1,\dots,e_r\}))$, and bounded integer lifting.

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Tao & Vu 2008](https://doi.org/10.1016/j.aim.2008.05.002), *John-type theorems for generalized arithmetic progressions and iterated sumsets*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*


### Symmetrized Compound Poisson Reductions for Weighted Sums

`PaperLib.Probability.ArakInequality.SymmReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/SymmReduction.lean) · 5 public theorems · 2 definitions · 636 lines

Proves the symmetrized compound Poisson reductions of Eliseeva--Götze--Zaitsev and Götze--Zaitsev for weighted sums of i.i.d. random variables, strictly in Lean with standard axioms.

**Main declarations**

- `ProbabilityTheory.concFunc_weightedSumLaw_le_companion_tail`: tail-probability reduction $Q(F_a, \tau) \le C_d\,Q(H^{p(\tau/\varkappa)}, \varkappa)$ (Eliseeva--Götze--Zaitsev).
- `ProbabilityTheory.concFunc_weightedSumLaw_le_companion_tail_delta`: shifted-scale corollary $Q(F_a, \tau) \le C_d\,(1 + \lfloor \varkappa / \delta \rfloor)^d\,Q(H^{p(\tau/\varkappa)}, \delta)$.
- `ProbabilityTheory.concFunc_weightedSumLaw_le_companion_lambda`: weighted-integral reduction $Q(F_a, \tau) \le C_d\,\lambda^{-1}\,Q(H^{\lambda}, \varkappa)$ for $\lambda = \lambda_d(\tau/\varkappa) > 0$ (Götze--Zaitsev).
- `ProbabilityTheory.concFunc_weightedSumLawReal_le_companion_tail`, `ProbabilityTheory.concFunc_weightedSumLawReal_le_companion_lambda`: 1D specializations.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Arak 1982](https://doi.org/10.1137/1126026), *On the Convergence Rate in Kolmogorov's Uniform Limit Theorem. I*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*


### Arak's Unit-Cube GAP Structural Bound for Compound Poisson Distributions

`PaperLib.Probability.ArakInequality.UnitCubeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/ArakInequality/UnitCubeBound.lean) · 2 public theorems · 4 definitions · 926 lines

Proves Arak's unit-cube generalized arithmetic progression (GAP) structural bound for one-dimensional compound Poisson distributions unconditionally under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.concFunc_sq_le_symm`: symmetrization lower bound $Q(F, \delta)^2 \le Q(F \ast F^-, 2\delta)$ for any probability measure $F$ on $\mathbb{R}$.
- `ProbabilityTheory.exists_unitCube_compoundPoisson_bound`: Arak's unconditional unit-cube GAP structural bound for 1D compound Poisson distributions (with explicit constant $C = 30$).

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Arak 1982](https://doi.org/10.1137/1126026), *On the Convergence Rate in Kolmogorov's Uniform Limit Theorem. I*; [Arak & Zaitsev 1988](https://openalex.org/W1502210955), *Uniform limit theorems for sums of independent random variables*


