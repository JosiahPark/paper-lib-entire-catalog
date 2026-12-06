# Sparse Random Matrix

Area `PaperLib.Probability.SparseRandomMatrix` of DeepMind's PaperLib: 7 modules, 106 public theorems, 19 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FiniteFieldAtom` | 8 | Finite-Field Rademacher Anti-Concentration and Kernel Union Bounds |
| `FiniteFieldHalasz` | 14 | Finite-Field Torus Level Sets and Sparse Halász Inequalities |
| `FiniteFieldSubvector` | 2 | Structured Subvector Counting over Finite Rings via Sequential Peeling |
| `LazyWalk` | 59 | Lazy Random Walks, LCD Small-Ball Smoothing, and Matrix-Vector Lower Tails |
| `OperatorNormTail` | 4 | Operator-Norm Upper Tails for Sparse Centered Random Matrices |
| `RademacherSignedSum` | 7 | Rademacher Signed and Spread Zero-Sum Counts over Prime Fields |
| `SparseMatrixDiscrepancy` | 12 | Volumetric Nets, Light-Pair Tails, and Heavy-Block Discrepancy for Sparse Matrices |

### Finite-Field Rademacher Anti-Concentration and Kernel Union Bounds

`PaperLib.Probability.SparseRandomMatrix.FiniteFieldAtom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SparseRandomMatrix/FiniteFieldAtom.lean) · 8 public theorems · 1 definitions · 816 lines

Anti-concentration and union-bound estimates linking finite-field Rademacher maximum atom probabilities, $\mu$-lazy product measures, structured bad subvector sets, and uniform Boolean-cube matrix kernel probabilities over odd prime fields $\mathbb{F}_p$.

**Main results**

- `PaperLib.ProbabilityTheory.rademacherMaxProb_le_restrict`: monotonicity of `rademacherMaxProb` under restriction to any coordinate subset `I : Finset (Fin s)`.
- `PaperLib.ProbabilityTheory.lazyRademacherProb_eq_measureReal_pi`: equivalence between the combinatorial `lazyRademacherProb` and the real probability under the product measure `Measure.pi` of `lazyMeasure μ`.
- `PaperLib.ProbabilityTheory.rademacherMaxProb_le_of_not_mem_badSubvectorSet`: finite-field Halász anti-concentration bound for vectors with large support lying outside `badSubvectorSet`.
- `PaperLib.ProbabilityTheory.badSubvectorSet_antitone_t`, `PaperLib.ProbabilityTheory.badSubvectorSet_eq_empty_at_prime`: antitonicity of `badSubvectorSet` in the spread threshold `t` and emptiness at `t = p` when `2 * k < p`.
- Independent-row matrix kernel bound and column-submatrix marginal invariance under `uniformBoolCubeMeasure`: `PaperLib.ProbabilityTheory.uniformBoolCubeMeasure_real_rademacherBoolMatrix_mulVec_zmod_eq_zero_le` and `PaperLib.ProbabilityTheory.uniformBoolCubeMeasure_real_colSubmatrix`.
- `PaperLib.ProbabilityTheory.rademacherKernel_exists_support_ge_zmod_ker_le`: dyadic shell union bound for the probability that a uniform `h × s` Rademacher matrix annihilates some vector of support at least `s₁` in `ZMod p`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*; [Kahn, Komlós & Szemerédi 1995](https://doi.org/10.1090/s0894-0347-1995-1260107-2), *On the Probability That a Random +-1-Matrix Is Singular*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


### Finite-Field Torus Level Sets and Sparse Halász Inequalities

`PaperLib.Probability.SparseRandomMatrix.FiniteFieldHalasz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SparseRandomMatrix/FiniteFieldHalasz.lean) · 14 public theorems · 2 definitions · 1,485 lines

Quantitative torus level-set bounds and discrete Fourier anti-concentration inequalities over prime fields `ZMod p` for sums of independent $\mu$-lazy discrete random variables, proved under standard Lean axioms:

1. **Finite-field torus level sets (`torusLevelSet`)**: level sets of the squared torus energy $\sum_{j=1}^n \|r a_j / p\|_{\mathbb{T}}^2$ in `ZMod p`, strict sub-full cardinality bounds `card_torusLevelSet_lt_prime` and `card_torusLevelSet_two_mul_lt_prime` for odd primes `p ≠ 2`, Cauchy–Davenport contraction `card_torusLevelSet_le_of_lt_prime` and `card_torusLevelSet_le_of_le_two_mul`, and discrete Fourier bounds `card_torusLevelSet_le_fourier`, `card_torusLevelSet_two_mul_le`, and `card_torusLevelSet_le`.
2. **Finite-field $\mu$-lazy Halász inequalities (`maxAtomProbZMod_lazyRV_le`)**: quantitative point-mass bounds for linear combinations $\sum_{j=1}^n \mathrm{round}(\xi_j) a_j = q$ in `ZMod p` of mutually independent $\mu$-lazy random variables ($\mu \in (0, 1/2]$) in terms of the raw Rademacher signed zero-sum count `rademacherSignedSumCount` (`maxAtomProbZMod_lazyRV_le_of_lt_prime`, `maxAtomProbZMod_lazyRV_le`), together with the parameterized $\beta$-spread corollary `maxAtomProbZMod_lazyRV_le_spread`.

**Main definitions**

- `PaperLib.ProbabilityTheory.torusLevelSet`: finite-field torus level set in `ZMod p`.

**Main results**

- `PaperLib.ProbabilityTheory.torusLevelSet_def`, `PaperLib.ProbabilityTheory.mem_torusLevelSet_iff`, `PaperLib.ProbabilityTheory.zero_mem_torusLevelSet`, `PaperLib.ProbabilityTheory.torusLevelSet_mono`.
- `PaperLib.ProbabilityTheory.card_torusLevelSet_lt_prime`, `PaperLib.ProbabilityTheory.card_torusLevelSet_two_mul_lt_prime`, `PaperLib.ProbabilityTheory.card_torusLevelSet_le_of_lt_prime`, `PaperLib.ProbabilityTheory.card_torusLevelSet_le_of_le_two_mul`, `PaperLib.ProbabilityTheory.card_torusLevelSet_le_fourier`, `PaperLib.ProbabilityTheory.card_torusLevelSet_two_mul_le`, `PaperLib.ProbabilityTheory.card_torusLevelSet_le`.
- `PaperLib.ProbabilityTheory.maxAtomProbZMod_lazyRV_le_of_lt_prime`, `PaperLib.ProbabilityTheory.maxAtomProbZMod_lazyRV_le`, `PaperLib.ProbabilityTheory.maxAtomProbZMod_lazyRV_le_spread`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


### Structured Subvector Counting over Finite Rings via Sequential Peeling

`PaperLib.Probability.SparseRandomMatrix.FiniteFieldSubvector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SparseRandomMatrix/FiniteFieldSubvector.lean) · 2 public theorems · 3 definitions · 633 lines

Combinatorial counting bounds for vectors $a \in (\mathbb{Z}/p\mathbb{Z})^n$ whose coordinate restrictions exhibit abnormally large $\delta$-spread Rademacher zero-sum counts:

1. **Bad subvector set (`badSubvectorSet`)**: vectors $a \in (\mathbb{Z}/p\mathbb{Z})^n$ with support size at least $s_1$ such that every subset $I \subseteq \{1, \dots, n\}$ containing at least $s_2$ nonzero coordinates of $a$ has $\delta$-spread Rademacher zero-sum count at least $t \cdot 2^{2k} |I|^{2k} / p$, together with `mem_badSubvectorSet_iff`.
2. **Sequential coordinate peeling bound (`card_badSubvectorSet_le`)**: upper bound $|\mathrm{badSubvectorSet}(p, n, k, s_1, s_2, \delta, t)| \le (2 / \delta)^n (s_2 / s_1)^{2k - 1} p^n t^{-n + s_2}$ for $p \ge 1$, $\delta > 0$, $1 \le k$, $1 \le s_2 \le s_1 \le n$, and $1 \le t \le p$.

**Main declarations**

- `PaperLib.ProbabilityTheory.badSubvectorSet`, `PaperLib.ProbabilityTheory.mem_badSubvectorSet_iff`, `PaperLib.ProbabilityTheory.card_badSubvectorSet_le`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Kahn, Komlós & Szemerédi 1995](https://doi.org/10.1090/s0894-0347-1995-1260107-2), *On the Probability That a Random +-1-Matrix Is Singular*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


### Lazy Random Walks, LCD Small-Ball Smoothing, and Matrix-Vector Lower Tails

`PaperLib.Probability.SparseRandomMatrix.LazyWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SparseRandomMatrix/LazyWalk.lean) · 59 public theorems · 5 definitions · 1,243 lines

Flags: 2 formalization caveats

Probability measures, random-variable and random-matrix predicates, and anti-concentration / lower-tail estimates for $\mu$-lazy discrete distributions ($\mu \in [0, 1]$), taking values in $\{-1, 0, 1\}$ with probabilities $\mu/2$, $1 - \mu$, and $\mu/2$:

1. **Measures (`lazyIntMeasure`, `lazyMeasure`)**: the discrete probability measures on `ℤ` and `ℝ`, singleton evaluation, almost-everywhere support in `{-1, 0, 1}`, integration, raw moments, and characteristic functions.
2. **Predicates (`IsLazyRV`, `IsLazyMatrix`)**: $\mu$-lazy random variables and independent $m \times n$ $\mu$-lazy matrices on a probability space, moments through order $4$, characteristic functions, row-wise and row-level mutual independence, and matrix transposition.
3. **Maximal atom probability (`lazyMaxAtomProb`)**: supremum of point-mass probabilities for integer-weighted sums of independent $\mu$-lazy random variables.
4. **Anti-concentration and lower-tail inequalities**: cosine-torus exponential decay `abs_one_sub_add_mul_cos_le_exp`, Rudelson–Vershynin LCD small-ball concentration `levyConc_sum_lazyRV_le`, and the fourth-moment Laplace matrix-vector lower tail `IsLazyMatrix.measureReal_norm_mulVec_le`.
5. **Non-vacuity and sharpness witnesses**: concrete `[Nontrivial]` positive and negative witnesses on `Fin 2` and `Fin 2 × Fin 2`.

**Main declarations**

- `ProbabilityTheory.lazyIntMeasure`, `ProbabilityTheory.lazyIntMeasure_def`, `ProbabilityTheory.isProbabilityMeasure_lazyIntMeasure`, `ProbabilityTheory.lazyIntMeasure_singleton`, `ProbabilityTheory.integral_lazyIntMeasure`, `ProbabilityTheory.lazyIntMeasure_ae_mem`.
- `ProbabilityTheory.lazyMeasure`, `ProbabilityTheory.lazyMeasure_def`, `ProbabilityTheory.lazyMeasure_eq_map_intCast`, `ProbabilityTheory.isProbabilityMeasure_lazyMeasure`, `ProbabilityTheory.lazyMeasure_singleton`, `ProbabilityTheory.integral_lazyMeasure`, `ProbabilityTheory.integral_pow_lazyMeasure`, `ProbabilityTheory.charFun_lazyMeasure`.
- `ProbabilityTheory.IsLazyRV`, `ProbabilityTheory.isLazyRV_def`, `ProbabilityTheory.isLazyRV_iff`, `ProbabilityTheory.IsLazyRV.isProbabilityMeasure`, `ProbabilityTheory.IsLazyRV.measurable`, `ProbabilityTheory.IsLazyRV.hasLaw`, `ProbabilityTheory.IsLazyRV.ae_mem`, `ProbabilityTheory.IsLazyRV.abs_le_one_ae`, `ProbabilityTheory.IsLazyRV.integral_eq_zero`, `ProbabilityTheory.IsLazyRV.integral_sq_eq`, `ProbabilityTheory.IsLazyRV.integral_pow_three_eq_zero`, `ProbabilityTheory.IsLazyRV.integral_pow_four_eq`, `ProbabilityTheory.IsLazyRV.charFun_eq`.
- `ProbabilityTheory.IsLazyMatrix`, `ProbabilityTheory.isLazyMatrix_def`, `ProbabilityTheory.isLazyMatrix_iff`, `ProbabilityTheory.IsLazyMatrix.entry_isLazyRV`, `ProbabilityTheory.IsLazyMatrix.iIndepFun_row_entries`, `ProbabilityTheory.IsLazyMatrix.iIndepFun_rows`, `ProbabilityTheory.IsLazyMatrix.transpose`.
- `ProbabilityTheory.lazyMaxAtomProb`, `ProbabilityTheory.lazyMaxAtomProb_def`, `ProbabilityTheory.lazyMaxAtomProb_nonneg`, `ProbabilityTheory.lazyMaxAtomProb_le_one`, `ProbabilityTheory.measureReal_sum_lazyRV_eq_le_lazyMaxAtomProb`.
- `ProbabilityTheory.abs_one_sub_add_mul_cos_le_exp`, `ProbabilityTheory.levyConc_sum_lazyRV_le`, `ProbabilityTheory.IsLazyMatrix.measureReal_norm_mulVec_le`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*


### Operator-Norm Upper Tails for Sparse Centered Random Matrices

`PaperLib.Probability.SparseRandomMatrix.OperatorNormTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SparseRandomMatrix/OperatorNormTail.lean) · 4 public theorems · 2 definitions · 1,475 lines

High-probability upper tail estimates for the $\ell^2$ operator norm $\|M\|$ of $n \times n$ centered random matrices $M$ with mutually independent entries satisfying $|M_{i, j}| \le 1$ almost surely, $\mathbb{E}[M_{i, j}] = 0$, $\mathbb{E}[|M_{i, j}|] \le \mu$, and $\mathbb{E}[M_{i, j}^2] \le \mu$ in the sparse regime $\mu \ge 2 \log n / n$:

1. **Kahn--Szemer\'edi dyadic bucketing**: decomposing coordinates of unit-ball net vectors above $\sqrt{\mu / n}$ into dyadic shells and bounding heavy-rectangle sums under row/column $\ell^1$ and `NoHeavyBlock` regularity.
2. **Main upper-tail theorems**: `exists_const_measureReal_l2_opNorm_ge_le` and its specialization `IsLazyMatrix.exists_const_measureReal_l2_opNorm_ge_le` to independent $\mu$-lazy matrices.
3. **Non-vacuity and sharpness witnesses**: concrete `[Nontrivial]` positive and negative witnesses on `Fin 2 × Fin 2`.

**Main declarations**

- `ProbabilityTheory.exists_const_measureReal_l2_opNorm_ge_le`: exponential upper tail $\mathbb{P}(C \sqrt{n \mu} \le \|M\|) \le \exp(-c n \mu)$ for centered sparse independent random matrices with bounded entries.
- `ProbabilityTheory.IsLazyMatrix.exists_const_measureReal_l2_opNorm_ge_le`: specialization to independent $\mu$-lazy random matrices.
- `ProbabilityTheory.exists_nontrivial_l2_opNorm_tail_witness`, `ProbabilityTheory.not_isLazyMatrix_allOnes_fin_two`: concrete `[Nontrivial]` positive and negative witnesses on `Fin 2 × Fin 2`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Bandeira & van Handel 2016](https://doi.org/10.1214/15-aop1025), *Sharp nonasymptotic bounds on the norm of random matrices with independent entries*; [Latała 2004](https://doi.org/10.1090/s0002-9939-04-07800-1), *Some estimates of norms of random matrices*


### Rademacher Signed and Spread Zero-Sum Counts over Prime Fields

`PaperLib.Probability.SparseRandomMatrix.RademacherSignedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SparseRandomMatrix/RademacherSignedSum.lean) · 7 public theorems · 2 definitions · 360 lines

Quantitative enumeration and combinatorial tail bounds for $2k$-tuples of Rademacher signs and coordinate indices whose signed linear combination vanishes in `ZMod p`:

1. **Unrestricted signed zero-sum count (`rademacherSignedSumCount`)**: exact count of pairs $(\varepsilon, \mathrm{idx}) \in \{\pm 1\}^{2k} \times \{1, \dots, n\}^{2k}$ satisfying $\sum_{r=1}^{2k} \varepsilon_r a_{\mathrm{idx}(r)} = 0$ in `ZMod p`, trivial upper bound `rademacherSignedSumCount_le`, and normalization at $k = 0$ (`rademacherSignedSumCount_zero_k`).
2. **Spread signed zero-sum count (`rademacherSpreadSumCount`)**: restriction to tuples whose coordinate tuple hits at least $(1 + \beta) k$ distinct indices, comparison `rademacherSpreadSumCount_le_signed`, normalization `rademacherSpreadSumCount_zero_k`, and the combinatorial spread tail bound `rademacherSignedSumCount_le_spread`.

**Main declarations**

- `ProbabilityTheory.rademacherSignedSumCount`, `ProbabilityTheory.rademacherSignedSumCount_def`, `ProbabilityTheory.rademacherSignedSumCount_le`, `ProbabilityTheory.rademacherSignedSumCount_zero_k`.
- `ProbabilityTheory.rademacherSpreadSumCount`, `ProbabilityTheory.rademacherSpreadSumCount_def`, `ProbabilityTheory.rademacherSpreadSumCount_le_signed`, `ProbabilityTheory.rademacherSpreadSumCount_zero_k`, `ProbabilityTheory.rademacherSignedSumCount_le_spread`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Halász 1977](https://doi.org/10.1007/bf02018403), *Estimates for the concentration function of combinatorial number theory and probability*; [Kahn, Komlós & Szemerédi 1995](https://doi.org/10.1090/s0894-0347-1995-1260107-2), *On the Probability That a Random +-1-Matrix Is Singular*


### Volumetric Nets, Light-Pair Tails, and Heavy-Block Discrepancy for Sparse Matrices

`PaperLib.Probability.SparseRandomMatrix.SparseMatrixDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SparseRandomMatrix/SparseMatrixDiscrepancy.lean) · 12 public theorems · 4 definitions · 830 lines

Reusable concentration and discrepancy components for centered $n \times n$ random matrices $M$ with independent bounded entries ($|M_{i, j}| \le 1$, $\mathbb{E}[M_{i, j}] = 0$, $\mathbb{E}[|M_{i, j}|] \le \mu$, $\mathbb{E}[M_{i, j}^2] \le \mu$):

1. **Volumetric `1/4`-net and bilinear operator-norm reduction**: `exists_quarter_net_closedBall` and `l2_opNorm_le_two_mul_sup_net`.
2. **Light-pair concentration**: `sparseLightPairs` and `measureReal_sparse_net_light_pairs_le`, controlling $\sum_{|y_i x_j| \le \sqrt{\mu / n}} y_i x_j M_{i, j}$ over a net via Bennett's inequality.
3. **Row and column $\ell^1$ sums**: `measureReal_sparse_row_col_l1_le`, bounding the probability that any row or column $\ell^1$ sum exceeds $5 n \mu$.
4. **Heavy-block discrepancy**: `sparseBlockAbsSum`, `sparseHeavyThreshold`, `NoHeavyBlock`, and `measureReal_sparse_heavy_block_le`, controlling large-deviation rectangular submatrix sums via exponential tilting.
5. **Non-vacuity and sharpness witnesses**: concrete `[Nontrivial]` positive and negative witnesses on `Fin 2 × Fin 2`.

**Main declarations**

- `ProbabilityTheory.exists_sparse_quarter_net_closedBall`, `ProbabilityTheory.l2_opNorm_le_two_mul_sup_net`.
- `ProbabilityTheory.sparseLightPairs`, `ProbabilityTheory.sparseLightPairs_def`, `ProbabilityTheory.measureReal_sparse_net_light_pairs_le`.
- `ProbabilityTheory.measureReal_sparse_row_col_l1_le`.
- `ProbabilityTheory.sparseBlockAbsSum`, `ProbabilityTheory.sparseBlockAbsSum_def`, `ProbabilityTheory.sparseHeavyThreshold`, `ProbabilityTheory.sparseHeavyThreshold_def`, `ProbabilityTheory.NoHeavyBlock`, `ProbabilityTheory.noHeavyBlock_def`, `ProbabilityTheory.noHeavyBlock_iff`, `ProbabilityTheory.measureReal_sparse_heavy_block_le`.

**Sources**: [Vershynin 2018](https://doi.org/10.1017/9781108231596), *High-Dimensional Probability: An Introduction with Applications in Data Science*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*; [Bandeira & van Handel 2016](https://doi.org/10.1214/15-aop1025), *Sharp nonasymptotic bounds on the norm of random matrices with independent entries*; [Latała 2004](https://doi.org/10.1090/s0002-9939-04-07800-1), *Some estimates of norms of random matrices*; [Rudelson & Vershynin 2008](https://doi.org/10.1016/j.aim.2008.01.010), *The Littlewood–Offord problem and invertibility of random matrices*


