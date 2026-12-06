# Plane Partition

Area `PaperLib.Combinatorics.PlanePartition` of DeepMind's PaperLib: 8 modules, 189 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BipartiteMajor` | 55 | Gaussian $q$-Binomial Positivity and Garsia–Gessel Bipartite Standardisation |
| `MacMahonHayman` | 21 | MacMahon Generating Series: Logarithmic Expansion, Circle Decay, and Cumulant Series |
| `MacMahonIntegral` | 16 | MacMahon Log-Generating Function and Circle Integral for Plane Partitions |
| `MacMahonLog` | 5 | MacMahon Log-Generating Function Asymptotics for Plane Partitions |
| `MacMahonSaddle` | 5 | Near-Saddle Asymptotics and Shifted Ratio Bounds for MacMahon's Generating Series |
| `StanleyTrace` | 35 | Bender--Knuth Correspondence and Stanley's Plane Partition Trace Generating Identity |
| `Trace` | 41 | Main-Diagonal Trace, Horizontal Level Slicing, and Frobenius Coordinates of Plane Partitions |
| `WrightAsymptotics` | 11 | Wright's Asymptotic Formula and Saddle-Point Bound for Plane Partitions |

### Gaussian $q$-Binomial Positivity and Garsia–Gessel Bipartite Standardisation

`PaperLib.Combinatorics.PlanePartition.BipartiteMajor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePartition/BipartiteMajor.lean) · 55 public theorems · 17 definitions · 1,328 lines

Positivity, exact degree, specialization at $X = 1$, and cyclotomic product identities for Gaussian $q$-binomial polynomials $\binom{n}{k}_X$; the bipartite permutation major-index numerator polynomials `Equiv.Perm.biMajorPoly` and `Equiv.Perm.majAscentPoly`; and the Garsia–Gessel standardisation bijections and rational generating-series identities for weak and strict bipartite partitions of length $n$.

**Main declarations**

- `QAnalogue.coeff_polyQBinom_nonneg`, `QAnalogue.eval_one_polyQBinom`, `QAnalogue.pos_coeff_polyQBinom_of_le`, `QAnalogue.coeff_polyQBinom_eq_zero_of_gt`, `QAnalogue.coeff_polyQBinom_top`, `QAnalogue.polyQBinom_mul_prod_one_sub_X_pow`.
- `Equiv.Perm.biMajorPoly`, `Equiv.Perm.majAscentPoly`, small-$n$ evaluations (`n ≤ 3`), `Equiv.Perm.coeff_biMajorPoly_nonneg`, `Equiv.Perm.coeff_majAscentPoly_nonneg`, `Equiv.Perm.coeff_zero_biMajorPoly`, `Equiv.Perm.biMajorPoly_ne_zero`, `Equiv.Perm.majAscentPoly_ne_zero`, `Equiv.Perm.eval_one_biMajorPoly`, `Equiv.Perm.eval_one_majAscentPoly`, `Equiv.Perm.natDegree_biMajorPoly`, `Equiv.Perm.biMajorPoly_two_ne_majAscentPoly_two`.
- `Combinatorics.IsWeakBipartiteTuple`, `Combinatorics.IsStrictBipartiteTuple`, `Combinatorics.bipartiteWeight`, `Combinatorics.weakBipartiteStandardEquiv`, `Combinatorics.bipartiteWeight_eq_of_weakBipartiteStandardEquiv`, `Combinatorics.strictBipartiteStandardEquiv`, `Combinatorics.bipartiteWeight_eq_of_strictBipartiteStandardEquiv`, `Combinatorics.antitoneTupleDiffEquiv`, `Combinatorics.antitoneTupleSeries`, `Combinatorics.mul_antitoneTupleSeries`, `Combinatorics.weakBipartiteSeries`, `Combinatorics.strictBipartiteSeries`, `Combinatorics.mul_weakBipartiteSeries`, `Combinatorics.mul_strictBipartiteSeries`, `Combinatorics.exists_strictBipartiteTuple`, `Combinatorics.exists_weakBipartite_not_strict`.

**Literature-linked results**

- *theorem, exact match* — Gaussian q-binomial coefficient positivity and cyclotomic product identities together with the Garsia-Gessel rational generating-function formulas for bipartite major-index statistics. (55 declarations; Garsia & Gessel 1979; Stanley 1997)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Garsia & Gessel 1979](https://doi.org/10.1016/0001-8708(79)90046-x), *Permutation statistics and partitions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### MacMahon Generating Series: Logarithmic Expansion, Circle Decay, and Cumulant Series

`PaperLib.Combinatorics.PlanePartition.MacMahonHayman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePartition/MacMahonHayman.lean) · 21 public theorems · 5 definitions · 1,439 lines

Establishes the analytic foundation for saddle-point asymptotics of MacMahon's plane-partition generating function `PowerSeries.macMahonSeries ℝ` on the open unit disc $\rho = 1$: the convergent logarithmic series $\mathrm{macMahonLog}(z) = \sum_{m \ge 1} \frac{\sigma_2(m)}{m} z^m$, its exponential representation $M(z) = \exp(\mathrm{macMahonLog}(z))$ on $\|z\| < 1$, circle continuity, positivity, and polar Cauchy integral formula, a closed-form circle decay inequality, exact divisor-sum series representations and positivity for the mean `macMahonMean` and variance `macMahonVar`, circle derivatives at $0$, and a uniform $O((1 - r)^{-5})$ third-derivative bound along circles $|z| = r$.

**Main declarations**

- `PlanePartition.macMahonLog`, `PlanePartition.macMahonLog_def`, `PlanePartition.analyticOnNhd_macMahonLog`, `PlanePartition.im_macMahonLog_ofReal`: the convergent logarithmic series $\sum_{m \ge 1} \frac{\sigma_2(m)}{m} z^m$ on the open unit disc.
- `PlanePartition.macMahonSeries_onOpenDisc`, `PlanePartition.one_le_radius_macMahonSeries`, `PlanePartition.evalAt_macMahonSeries_eq_exp`, `PlanePartition.evalAt_macMahonSeries_pos`, `PlanePartition.continuous_evalAt_macMahonSeries_circle`, `PlanePartition.coeff_macMahonSeries_eq_polar_integral`: convergence on the open unit disc, exponential identity, positivity, circle continuity, and polar Cauchy integral formula.
- `PlanePartition.norm_evalAt_macMahonSeries_le`: closed-form circle decay bound on $\|M(r e^{i\theta})\|$.
- `PlanePartition.macMahonMean`, `PlanePartition.macMahonMean_def`, `PlanePartition.macMahonVar`, `PlanePartition.macMahonVar_def`, `PlanePartition.macMahonMean_eq`, `PlanePartition.macMahonVar_eq`, `PlanePartition.macMahonVar_pos`: tilted cumulants, exact series identities, and strict positivity.
- `PlanePartition.deriv_macMahonLog_circle_zero`, `PlanePartition.iteratedDeriv_two_macMahonLog_circle_zero`, `PlanePartition.norm_iteratedDeriv_three_macMahonLog_circle_le`: circle derivatives at `0` and uniform $O((1 - r)^{-5})$ third-derivative bound along circles $|z| = r$.

**Literature-linked results**

- *theorem, close match* — Analyticity of the logarithmic MacMahon series, exponential identity for MacMahon's generating function, polar Cauchy integral representation, and circle-decay estimates. (21 declarations; Hayman 1956; Wright 1931; Andrews 1984)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Wright 1931](https://doi.org/10.1093/qmath/os-2.1.177), *Asymptotic Partition Formulae*


### MacMahon Log-Generating Function and Circle Integral for Plane Partitions

`PaperLib.Combinatorics.PlanePartition.MacMahonIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePartition/MacMahonIntegral.lean) · 16 public theorems · 4 definitions · 1,498 lines

This module develops the analytic machinery underlying the saddle-point (circle-method) analysis of the plane partition counting function $pp(n) = \mathrm{card}\{\pi : \mathrm{volume}(\pi) = n\}$. Working strictly under standard Lean axioms, it defines the complex MacMahon log-generating function $$F(z) = \sum_{k=1}^{\infty} (-k) \log(1 - e^{-k z})$$ on the right half-plane $\mathrm{Re}(z) > 0$, proves the Cauchy/Fourier circle integral representation $$pp(n) = \frac{1}{2\pi} \int_{-\pi}^{\pi} \exp\bigl(n(t + i\theta) + F(t + i\theta)\bigr)\,d\theta$$ for every $t > 0$, establishes a global cubic Taylor approximation in $\theta$ along $\mathrm{Re}(z) = t$ controlled by the real derivative series $g_1(t), g_2(t), g_3(t)$, derives asymptotic expansions and explicit bounds for $g_1, g_2, g_3$ in terms of $\zeta(3)$, and proves an explicit minor-arc exponential decay bound for $|\theta| \in [t^{7/4}, \pi]$.

**Main declarations**

- `PlanePartition.macMahonLogC`, `PlanePartition.macMahonLogC_def`, `PlanePartition.macMahonLogC_ofReal`, `PlanePartition.cexp_macMahonLogC_eq_tprod`: complex MacMahon log-generating function, real-axis specialization, and product identity.
- `PlanePartition.natCard_volume_eq_integral`: Fourier/Cauchy circle integral formula for $pp(n)$.
- `PlanePartition.macMahonD1`, `PlanePartition.macMahonD2`, `PlanePartition.macMahonD3` (and `_def` lemmas): real derivative series along $\mathrm{Re}(z) = t > 0$.
- `PlanePartition.norm_macMahonLogC_taylor_sub_le`: global cubic Taylor remainder bound in $\theta$.
- `PlanePartition.exists_abs_macMahonD1_add_le`, `PlanePartition.exists_abs_macMahonD2_sub_le`, `PlanePartition.macMahonD2_pos`, `PlanePartition.macMahonD3_le`: asymptotics, positivity, and explicit upper bound for the derivative series.
- `PlanePartition.norm_cexp_macMahonLogC_sub_le`, `PlanePartition.norm_cexp_macMahonLogC_minor_arc_le`: pointwise and minor-arc exponential decay bounds.

**Literature-linked results**

- *theorem, close match* — Periodicity, Euler-product exponentiation, exact circle-integral formula for plane-partition counts, third-order Taylor remainder bounds, and minor-arc exponential decay. (16 declarations; Wright 1931; Hayman 1956; Andrews 1984)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Wright 1931](https://doi.org/10.1093/qmath/os-2.1.177), *Asymptotic Partition Formulae*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*


### MacMahon Log-Generating Function Asymptotics for Plane Partitions

`PaperLib.Combinatorics.PlanePartition.MacMahonLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePartition/MacMahonLog.lean) · 5 public theorems · 19 definitions · 1,487 lines

This module establishes the exact $t \to 0^+$ asymptotic expansion of the real MacMahon log-generating function $$g(t) := \sum_{k=0}^{\infty} -(k + 1)\log\!\left(1 - e^{-(k+1)t}\right) = \frac{\zeta(3)}{t^2} + \frac{1}{12}\log t + \zeta'(-1) + o(1)$$ unconditionally under standard Lean axioms.

**Main declarations**

- `PlanePartition.macMahonLogReal`, `PlanePartition.macMahonLogReal_def`, `PlanePartition.summable_macMahonLogReal`: the real MacMahon log-generating series and its summability for $t > 0$.
- `PlanePartition.deriv_riemannZeta_neg_one_eq_eulerMaclaurin`: the Euler–Maclaurin integral representation of $\mathrm{Re}\,\zeta'(-1)$.
- `PlanePartition.tendsto_sum_mul_log_sub`: the asymptotic expansion of $\sum_{k=1}^N k \log k$ with Glaisher–Kinkelin constant $1/12 - \mathrm{Re}\,\zeta'(-1)$.
- `PlanePartition.tendsto_macMahonLogReal_sub`: the full $t \to 0^+$ asymptotic expansion of `macMahonLogReal t`.

**Literature-linked results**

- *theorem, exact match* — Singular t -> 0+ asymptotic expansion of the real MacMahon log-generating function involving zeta(3)/t^2, (1/12) log t, and zeta'(-1). (5 declarations; Wright 1931; Andrews 1984)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Wright 1931](https://doi.org/10.1093/qmath/os-2.1.177), *Asymptotic Partition Formulae*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*


### Near-Saddle Asymptotics and Shifted Ratio Bounds for MacMahon's Generating Series

`PaperLib.Combinatorics.PlanePartition.MacMahonSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePartition/MacMahonSaddle.lean) · 5 public theorems · 3 definitions · 1,436 lines

Proves the quantitative mean and variance asymptotics for `PlanePartition.macMahonMean` and `PlanePartition.macMahonVar` at $r = e^{-d}$ as $d \searrow 0$, establishes the direct saddle-point asymptotic equivalence for plane-partition counts `Nat.card {π : PlanePartition // π.volume = n}` via Cauchy's polar integral and local cubic Taylor approximation, and deduces the uniform shifted-coefficient ratio bound and $L^1$ circle-integral bound.

**Main declarations**

- `PlanePartition.exists_abs_macMahonMean_sub_le`, `PlanePartition.tendsto_macMahonVar_mul_pow`: quantitative asymptotics for `macMahonMean` and `macMahonVar` as $r = e^{-d} \nearrow 1$.
- `PlanePartition.isEquivalent_natCard_volume_hayman`: near-saddle asymptotic equivalence for plane-partition counts `Nat.card {π : PlanePartition // π.volume = n}`.
- `PlanePartition.eventually_natCard_volume_sub_div_le`: uniform shifted-coefficient ratio bound for plane-partition counts.
- `PlanePartition.exists_integral_norm_evalAt_macMahonSeries_le`: $L^1$ circle-integral bound $\int_{-\pi}^{\pi} \|M(r e^{i\theta})\| \, d\theta \le C M(r) / \sqrt{b(r)}$ as $r \nearrow 1$.

**Literature-linked results**

- *theorem, close match* — Near-saddle asymptotics for the MacMahon mean and variance series and Hayman-type saddle-point asymptotic equivalence for plane-partition volume counts. (5 declarations; Hayman 1956; Wright 1931)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Wright 1931](https://doi.org/10.1093/qmath/os-2.1.177), *Asymptotic Partition Formulae*


### Bender--Knuth Correspondence and Stanley's Plane Partition Trace Generating Identity

`PaperLib.Combinatorics.PlanePartition.StanleyTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePartition/StanleyTrace.lean) · 35 public theorems · 18 definitions · 1,037 lines

This module constructs the Bender--Knuth bijection between plane partitions and finitely supported bipartite multiplicity arrays via horizontal level slicing, Frobenius coordinates, and the dual-order Robinson--Schensted--Knuth correspondence, and proves Stanley's bivariate plane-partition trace generating function identity:

1. **Slice--Frobenius tableau bijection (`PlanePartition.sliceFrobeniusEquiv`)**: bijects plane partitions with pairs `(P, Q)` of reverse column-strict tableaux of common shape (`IsTableauRows` over `(ℕ+)ᵒᵈ` and `ℕᵒᵈ`), recording $q_r(\mu^{(k)}(\pi)) = a_r(\mu^{(k)}(\pi)) + 1$ in $P$ and $p_r(\mu^{(k)}(\pi)) = b_r(\mu^{(k)}(\pi))$ in $Q$.
2. **Dual-order RSK and Bender--Knuth bijections (`PlanePartition.dualRSKEquiv`, `PlanePartition.benderKnuthEquiv`)**: bijects finitely supported arrays $M : (\mathbb{N}_+ \times \mathbb{N}) \to_0 \mathbb{N}$ with reverse column-strict tableau pairs preserving marginal multiplicities, transporting `π.trace` to $\sum_{u, v} M_\pi(u, v)$ and `π.volume` to $\sum_{u, v} M_\pi(u, v)(u + v)$.
3. **Stanley's bivariate trace series (`PlanePartition.traceGeneratingSeries`, `PlanePartition.stanleyFactor`)**: proves the finite-cutoff coefficient identity $[x^i][a^j] \prod_{m < N} (1 - a x^{m + 1})^{-(m + 1)} = c_{i, j}$ for $i \le N$, formal infinite-product convergence in `PowerSeries.WithPiTopology`, and $a = 1$ specialization recovering `PlanePartition.generatingSeries`.

**Main declarations**

- `PlanePartition.sliceFrobeniusEquiv`, `PlanePartition.lt_length_getD_fst_sliceFrobeniusEquiv`, `PlanePartition.lt_length_getD_snd_sliceFrobeniusEquiv`, `PlanePartition.getElem_getD_fst_sliceFrobeniusEquiv`, `PlanePartition.getElem_getD_snd_sliceFrobeniusEquiv`, `PlanePartition.dualRSKEquiv`, `PlanePartition.count_fst_dualRSKEquiv`, `PlanePartition.count_snd_dualRSKEquiv`.
- `PlanePartition.benderKnuthEquiv`, `PlanePartition.benderKnuthEquiv_bot`, `PlanePartition.trace_eq_sum_benderKnuthEquiv`, `PlanePartition.volume_eq_sum_benderKnuthEquiv`.
- `PlanePartition.traceGeneratingSeries`, `PlanePartition.coeff_coeff_traceGeneratingSeries`, `PlanePartition.constantCoeff_traceGeneratingSeries`, `PlanePartition.stanleyFactor`, `PlanePartition.coeff_coeff_traceGeneratingSeries_eq_prod`, `PlanePartition.hasProd_stanleyFactor`, `PlanePartition.tprod_stanleyFactor`, `PlanePartition.sum_range_coeff_coeff_traceGeneratingSeries`, `PlanePartition.hasSum_coeff_traceGeneratingSeries`, `PlanePartition.tsum_coeff_traceGeneratingSeries`.

**Literature-linked results**

- *theorem, exact match* — Volume and main-diagonal trace preservation under the Bender-Knuth bijection and Stanley's infinite-product formula for the bivariate trace-volume generating function. (35 declarations; Bender & Knuth 1972; Stanley 1973; Stembridge 1990)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bender & Knuth 1972](https://doi.org/10.1016/0097-3165(72)90007-6), *Enumeration of plane partitions*; [Stanley 1973](https://doi.org/10.1016/0097-3165(73)90063-0), *The conjugate trace and trace of a plane partition*; [Stembridge 1990](https://doi.org/10.1016/0001-8708(90)90070-4), *Nonintersecting paths, pfaffians, and plane partitions*


### Main-Diagonal Trace, Horizontal Level Slicing, and Frobenius Coordinates of Plane Partitions

`PaperLib.Combinatorics.PlanePartition.Trace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePartition/Trace.lean) · 41 public theorems · 12 definitions · 859 lines

This module develops the main-diagonal trace statistic on plane partitions, the order isomorphism with finitely supported antitone chains of $2$-dimensional Young diagrams via horizontal level slicing, the inclusion characterization and bundled `Fin`-indexed coordinate equivalence for Frobenius coordinates on `YoungDiagram`, and exact small-volume and fixed-trace enumerations:

1. **Main-diagonal trace (`PlanePartition.trace`)**: sums the diagonal entries $\pi(i, i)$ over the finite support of a plane partition $\pi$, vanishing if and only if $\pi = \bot$ (`PlanePartition.trace_eq_zero_iff`), bounded by `π.volume` (`PlanePartition.trace_le_volume`), coinciding with the size of the central Okounkov--Reshetikhin--Vafa diagonal slice `(π.diagSlice 0).card` (`PlanePartition.trace_eq_card_diagSlice_zero`), and cutting out finite joint `(volume, trace)` fibers (`PlanePartition.finite_volume_and_trace_eq`).
2. **Horizontal level slicing (`PlanePartition.heightSlice`, `PlanePartition.heightSliceEquiv`)**: slices a plane partition horizontally at height $k$ into the Young diagram $\{(i, j) \in \mathbb{N}^2 \mid k < \pi(i, j)\}$, establishing an explicit order isomorphism `PlanePartition.heightSliceEquiv` onto finitely supported antitone chains of Young diagrams (`PlanePartition.IsAntitoneDiagramChain`) and decomposing `π.volume` into slice cardinalities (`PlanePartition.volume_eq_finsum_card_heightSlice`) and `π.trace` into slice Durfee square side lengths (`PlanePartition.trace_eq_finsum_durfee_heightSlice`).
3. **Frobenius inclusion order and bundled coordinates (`YoungDiagram.FrobeniusCoord`, `YoungDiagram.frobeniusEquiv`)**: characterizes containment $\mu \le \nu$ of Young diagrams via Durfee square side lengths and pointwise bounds on `YoungDiagram.frobeniusArm` and `YoungDiagram.frobeniusLeg` (`YoungDiagram.le_iff_durfee_and_frobenius`), and packages the strictly decreasing arm and leg tuples on `Fin d` into `YoungDiagram.FrobeniusCoord` via the computable equivalence `YoungDiagram.frobeniusEquiv`.
4. **Small-volume and fixed-trace benchmarks**: establishes $|\mathrm{PP}_4| = 13$ (`PlanePartition.natCard_volume_four`), $|\mathrm{PP}_5| = 24$ (`PlanePartition.natCard_volume_five`), and $|\{\pi \mid |\pi| = 4 \wedge \mathrm{tr}(\pi) = 2\}| = 6$ (`PlanePartition.natCard_volume_four_trace_two`).

**Main declarations**

- `PlanePartition.trace`, `PlanePartition.trace_mono`, `PlanePartition.trace_le_volume`, `PlanePartition.trace_eq_zero_iff`, `PlanePartition.trace_pos_iff`, `PlanePartition.trace_eq_sum_range_of_forall_eq_zero`, `PlanePartition.trace_eq_sum_range_of_fitsInBox`, `PlanePartition.trace_eq_finsum`, `PlanePartition.trace_eq_card_diagSlice_zero`, `PlanePartition.finite_volume_and_trace_eq`, `PlanePartition.instFiniteVolumeTraceSubtype`.
- `PlanePartition.heightSlice`, `PlanePartition.mem_heightSlice`, `PlanePartition.antitone_heightSlice`, `PlanePartition.heightSlice_eq_bot_of_volume_le`, `PlanePartition.finite_heightSlice_support`, `PlanePartition.IsAntitoneDiagramChain`, `PlanePartition.heightSliceEquiv`, `PlanePartition.volume_eq_sum_range_card_heightSlice`, `PlanePartition.volume_eq_finsum_card_heightSlice`, `PlanePartition.trace_eq_sum_range_durfee_heightSlice`, `PlanePartition.trace_eq_finsum_durfee_heightSlice`.
- `YoungDiagram.le_iff_durfee_and_frobenius`, `YoungDiagram.FrobeniusCoord`, `YoungDiagram.frobeniusEquiv`, `YoungDiagram.durfee_frobeniusEquiv_symm`, `YoungDiagram.frobeniusArm_frobeniusEquiv_symm`, `YoungDiagram.frobeniusLeg_frobeniusEquiv_symm`, `YoungDiagram.card_frobeniusEquiv_symm`.
- `PlanePartition.natCard_volume_four`, `PlanePartition.natCard_volume_five`, `PlanePartition.natCard_volume_four_trace_two`.

**Literature-linked results**

- *theorem, close match* — Order isomorphism between plane partitions and finitely supported antitone chains of Young diagrams, Durfee-square trace identities, and Frobenius coordinate bijections. (41 declarations; Stanley 1973; Bender & Knuth 1972; Andrews 1984)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 1973](https://doi.org/10.1016/0097-3165(73)90063-0), *The conjugate trace and trace of a plane partition*; [Bender & Knuth 1972](https://doi.org/10.1016/0097-3165(72)90007-6), *Enumeration of plane partitions*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*


### Wright's Asymptotic Formula and Saddle-Point Bound for Plane Partitions

`PaperLib.Combinatorics.PlanePartition.WrightAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanePartition/WrightAsymptotics.lean) · 11 public theorems · 2 definitions · 1,370 lines

This module defines Wright's (1931) asymptotic expression $W(n)$ for the number $pp(n)$ of plane partitions of volume $n \in \mathbb{N}$, establishes positivity and Dirichlet series identities for $\zeta(3)$, proves an unconditional elementary saddle-point upper bound $$pp(n) \le \exp\!\left(3\,\zeta(3)^{1/3}\left(\frac{n}{2}\right)^{2/3}\right)$$ for all $n \in \mathbb{N}$ (showing in particular that no positive power $(n/2)^\alpha$ with $\alpha > 0$ can appear in the prefactor of $pp(n)$), and proves Wright's full asymptotic formula $pp(n) \sim W(n)$ unconditionally under standard Lean axioms together with its `Asymptotics.IsEquivalent` corollary.

**Main declarations**

- `PlanePartition.wrightAsymptotic`, `PlanePartition.wrightAsymptotic_def`, `PlanePartition.wrightAsymptotic_pos`: Wright's asymptotic function $W(n)$ and its positivity for $n \ge 1$.
- `PlanePartition.re_riemannZeta_three_eq_tsum`, `PlanePartition.im_riemannZeta_three`, `PlanePartition.one_lt_re_riemannZeta_three`, `PlanePartition.re_riemannZeta_three_pos`: Dirichlet series identity and positivity of $\zeta(3)$.
- `PlanePartition.natCard_volume_le_exp`: unconditional elementary saddle-point exponential upper bound for $pp(n)$ for all $n \in \mathbb{N}$.
- `PlanePartition.tendsto_natCard_volume_div_exp_mul_rpow_zero`, `PlanePartition.not_tendsto_natCard_volume_div_exp_mul_rpow_one`: unconditional failure of any positive polynomial prefactor $(n/2)^\alpha$ ($\alpha > 0$) in the asymptotic growth of $pp(n)$.
- `PlanePartition.wright_planePartition_asymptotic`, `PlanePartition.isEquivalent_natCard_volume_wrightAsymptotic`: Wright's asymptotic theorem $pp(n) / W(n) \to 1$ and its `Asymptotics.IsEquivalent` formulation.

**Literature-linked results**

- *theorem, exact match* — Positivity of zeta(3), elementary saddle-point upper bounds, and Wright's asymptotic equivalence for the number of plane partitions of n. (11 declarations; Wright 1931; Hayman 1956; Andrews 1984)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Wright 1931](https://doi.org/10.1093/qmath/os-2.1.177), *Asymptotic Partition Formulae*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*


