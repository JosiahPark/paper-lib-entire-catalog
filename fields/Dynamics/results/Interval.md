# Interval

Area `PaperLib.Dynamics.Interval` of DeepMind's PaperLib: 27 modules, 805 public theorems, 141 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasinDensity` | 9 | Global Interval Attraction and Topological Density of Attracting Basins |
| `ChristoffelGapMap` | 43 | Christoffel Gap Map Foundations, Trapping Interval, and Rotation Number |
| `ChristoffelPartition` | 11 | Christoffel Symbolic Dynamics and Half-Line Covering for Riccati–Möbius Gap Maps |
| `ContractiveGapMap` | 73 | Contractive Riccati–Möbius Gap Maps and Vanishing-Discount Periodic Expansions |
| `CoppelConvergence` | 9 | Coppel's Convergence Theorem for Interval Self-Maps |
| `Covering` | 60 | Interval Covering Relations, Exact Subinterval Pullbacks, and Itinerary Forcing |
| `FareyMap` | 39 | The Farey Interval Map, Inverse Branches, and Quadratic Irrationality of Periodic Orbits |
| `Horseshoe/Basic` | 32 | Topological Interval Horseshoes, Symbolic Coding Loci, and Metric Li--Yorke Chaos |
| `Horseshoe/LiYorke` | 11 | Uncountable Scrambled Sets, Period-Three Chaos, and Concrete Witnesses for Interval Horseshoes |
| `Horseshoe/SymbolicEntropy` | 7 | Symbolic Compactness, Minimal Periods, and Entropy Bounds for Interval Horseshoes |
| `KoebeDistortion` | 16 | Cross-Ratio Expansion, Koebe Distortion, and One-Sided Singer Bounds |
| `LiYorkeChaos` | 9 | Li--Yorke Period-Three Chaos Theorem |
| `LogisticErgodic` | 23 | Ergodicity, Circle Semiconjugacy, Density Bridge, and Moments of the Full Logistic Map |
| `NonpostcriticalHyperbolic` | 10 | Countable-Critical Null Pullback and Hyperbolicity of Non-Postcritical Periodic Points |
| `PeriodThreeEntropy` | 4 | Golden-Ratio Topological Entropy Lower Bound for Period-Three Interval Maps |
| `PiecewiseMonotone` | 61 | Piecewise Monotone Interval Maps, Lap Numbers, Misiurewicz–Szlenk Growth, and Total Variation |
| `Rearrangement/Defs` | 59 | Interval Rearrangement Ensembles: Schemes, Positivity, Cycle Balance, and Duality |
| `Rearrangement/Induction` | 78 | Elementary Rauzy--Veech--Teplinsky Induction Steps and Scheme Duality |
| `Rearrangement/PhaseSpace` | 34 | Interval Rearrangement Phase Spaces, Piecewise Shift Maps, and Benchmark Witnesses |
| `Rearrangement/TwoArc` | 51 | Two-Arc Cycles, Spatial Arc Lists, and Interval Exchange / Rotational Schemes |
| `RepellerMeasureZero` | 2 | Lebesgue Nullity of Critical-Free Interval Repellers and Basin Complements |
| `Schwarzian` | 49 | Schwarzian Derivatives, Negative Schwarzian Closure, and Singer's Theorem |
| `Sharkovskii/Coppel` | 19 | Sharkovskii Order Extensions, Coppel's Theorem, and Dyadic Cascades |
| `Sharkovskii/FullForcing` | 8 | Full Sharkovsky's Theorem via Štefan Odd-Cycle Realization |
| `Sharkovskii/StefanCycle` | 19 | Štefan Odd-Cycle Forcing and Sharkovskii Sharpness Realizations |
| `UnimodalMap` | 58 | Canonical Unimodal Models: Dyadic Exactness, Topological Entropy, and Arcsine Measure |
| `VellekoopBerglund` | 11 | Vellekoop--Berglund Theorem: Transitivity Implies Devaney Chaos on Real Intervals |

### Global Interval Attraction and Topological Density of Attracting Basins

`PaperLib.Dynamics.Interval.BasinDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/BasinDensity.lean) · 9 public theorems · 0 definitions · 1,225 lines

This module establishes global finite-time trapping into an invariant interval $[a, b]$ and topological density of open attracting basins for smooth one-dimensional maps on $\mathbb{R}$ with negative Schwarzian derivative:

1. **Global attraction of invariant trapping intervals**: if $f : \mathbb{R} \to \mathbb{R}$ is continuous, preserves $[a, b]$, and satisfies $x < f(x) \le b$ on $(-\infty, a]$ and $a \le f(x) < x$ on $[b, \infty)$, then every forward orbit enters $[a, b]$ in finite time, and every periodic point lies in $[a, b]$.
2. **Topological density of attracting basins**: if $f : \mathbb{R} \to \mathbb{R}$ has negative Schwarzian on $\mathbb{R}$ and bounded displacement $|f(x) - x| \le M$, and $U \subseteq \mathbb{R}$ is a backward-invariant open basin containing all critical points of $f$ whose orbits eventually enter a set $V$ bounded away from $[a, b] \setminus U$, with $[a, b] \setminus U$ also bounded away from all forward critical orbits, then $U$ is dense in $\mathbb{R}$.

**Main declarations**

- `Dynamics.orbit_enters_Icc`, `Dynamics.periodicPt_mem_Icc`: finite-time entry into an invariant trapping interval $[a, b]$ and containment of all periodic points in $[a, b]$.
- `Dynamics.HasNegSchwarzianOn.dense_basin`: topological density of the open basin $U$ in $\mathbb{R}$.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Singer 1978](https://doi.org/10.1137/0135020), *Stable Orbits and Bifurcation of Maps of the Interval*; [Lyubich 1989](https://doi.org/10.1017/s0143385700005307), *Non-existence of wandering intervals and structure of topological attractors of one dimensional dynamical systems: 1. The case of negative Schwarzian derivative*


### Christoffel Gap Map Foundations, Trapping Interval, and Rotation Number

`PaperLib.Dynamics.Interval.ChristoffelGapMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/ChristoffelGapMap.lean) · 43 public theorems · 6 definitions · 1,364 lines

This module develops the foundations under standard Lean axioms of the threshold-switched scalar Riccati–Möbius gap map $T_z(x) = \varphi_1(x)$ ($x > z$) and $\varphi_0(x) = x + 1$ ($x \le z$) for $\theta > 0$ on $[0, \infty)$, following Dance–Silander (2019):

1. **Christoffel central words, threshold intervals, and Sturmian points**: `Dynamics.IsChristoffelCentralWord`, `Dynamics.christoffelInterval`, `Dynamics.IsRiccatiSturmianPoint`, strict endpoint ordering `Dynamics.riccatiFixedPt_zero_one_lt_one_zero`, separation $y_1 < y_{01p}$ `Dynamics.riccatiFixedPt_active_lt_zero_one_cons`, and interval nonemptiness `Dynamics.christoffelInterval_nonempty`.
2. **Trapping interval, degree-1 lexicographic lift, and Poincaré rotation number**: forward invariance and finite-time entry into $[\varphi_1(z), z + 1]$, active-step counting function `Dynamics.riccatiActCount`, Fekete Poincaré rotation number `Dynamics.riccatiRotNum`, exact floor/ceiling discrepancy bounds (`riccatiRotNum_lower_bounds`, `riccatiRotNum_upper_bounds`), strict range $(0, 1)$, antitone monotonicity, continuity on $(y_1, \infty)$, and surjectivity onto $(0, 1)$.

**Main declarations**

- `Dynamics.IsChristoffelCentralWord`, `Dynamics.christoffelInterval`, `Dynamics.IsRiccatiSturmianPoint`, `Dynamics.riccatiFixedPt_zero_one_lt_one_zero`, `Dynamics.riccatiFixedPt_active_lt_zero_one_cons`, `Dynamics.christoffelInterval_nonempty`.
- `Dynamics.riccatiActCount`, `Dynamics.riccatiRotNum`, `Dynamics.thresholdStep_mem_trap`, `Dynamics.thresholdOrbit_mem_trap`, `Dynamics.exists_thresholdOrbit_mem_trap`, `Dynamics.riccatiRotNum_lower_bounds`, `Dynamics.riccatiRotNum_upper_bounds`, `Dynamics.riccatiRotNum_mem_Ioo`, `Dynamics.riccatiRotNum_antitone`, `Dynamics.continuousOn_riccatiRotNum`, `Dynamics.exists_riccatiRotNum_eq`.

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Dance & Silander 2017](https://arxiv.org/abs/1703.10010), *Optimal Policies for Observing Time Series and Related Restless Bandit Problems*; [Morse & Hedlund 1940](https://doi.org/10.2307/2371431), *Symbolic Dynamics II. Sturmian Trajectories*


### Christoffel Symbolic Dynamics and Half-Line Covering for Riccati–Möbius Gap Maps

`PaperLib.Dynamics.Interval.ChristoffelPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/ChristoffelPartition.lean) · 11 public theorems · 0 definitions · 1,317 lines

This module develops the symbolic dynamics and half-line regime decomposition for the threshold-switched scalar Riccati–Möbius gap map $T_z(x) = \varphi_1(x)$ ($x > z$) and $\varphi_0(x) = x + 1$ ($x \le z$) for $\theta > 0$ on $[0, \infty)$:

1. **Rational rotation plateau characterization**: for coprime $a, b \ge 1$ with central word $p = \mathrm{centralWord}\,a\,b$, we prove $\rho(T_z) = b / (a + b) \iff z \in [y_{01p}, y_{10p}]$, together with exact diagonal periodic itineraries (`Dynamics.riccati_diagonal_itinerary_of_mem_christoffelInterval`), global eventual periodicity (`Dynamics.riccati_eventually_periodic_of_mem_christoffelInterval`), and tail coalescence at the exceptional right endpoint (`Dynamics.riccati_exceptional_itinerary_at_one_zero_christoffel`).
2. **Irrational rotation characterization & half-line covering**: irrational $\rho(T_z) \in (0, 1)$ forces `Dynamics.IsRiccatiSturmianPoint`, yielding the covering `Dynamics.riccati_halfLine_partition` of $[0, \infty)$ by $[0, y_1)$, $\{y_1\}$, Christoffel intervals $[y_{01p}, y_{10p})$, exceptional right endpoints $\{y_{10p}\}$, and Sturmian points, together with separation at $y_1$.
3. **Examples and separation lemmas**: small Christoffel central words (`[]`, `[false]`, `[false, true, false]`), non-centrality of `[true, false]`, and non-membership of $y_1$ in Christoffel intervals and Sturmian points.

**Main declarations**

- `Dynamics.riccatiRotNum_eq_div_iff_mem_Icc`
- `Dynamics.riccati_diagonal_itinerary_of_mem_christoffelInterval`
- `Dynamics.riccati_eventually_periodic_of_mem_christoffelInterval`
- `Dynamics.riccati_exceptional_itinerary_at_one_zero_christoffel`
- `Dynamics.riccati_halfLine_partition`
- `Dynamics.isChristoffelCentralWord_nil`, `Dynamics.isChristoffelCentralWord_false`, `Dynamics.isChristoffelCentralWord_false_true_false`, `Dynamics.not_isChristoffelCentralWord_true_false`, `Dynamics.not_mem_christoffelInterval_active_fixedPt`, `Dynamics.not_isRiccatiSturmianPoint_active_fixedPt`

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Morse & Hedlund 1940](https://doi.org/10.2307/2371431), *Symbolic Dynamics II. Sturmian Trajectories*


### Contractive Riccati–Möbius Gap Maps and Vanishing-Discount Periodic Expansions

`PaperLib.Dynamics.Interval.ContractiveGapMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/ContractiveGapMap.lean) · 73 public theorems · 11 definitions · 953 lines

Flags: 1 formalization caveat

This module develops two reusable components for threshold-switched interval dynamics and Abelian vanishing-discount asymptotics:

1. **Scalar Riccati–Möbius maps and Cayley conjugacy**: `Dynamics.cayleyUnit` on $[0, \infty)$, `Dynamics.riccatiPassive`, `Dynamics.riccatiActive`, `Dynamics.riccatiBranch`, `Dynamics.riccatiWord`, Lipschitz bounds $(1 / (\theta + 1)^2)^{|w|_1}$, unique fixed points `Dynamics.riccatiFixedPt`, closed-form $y_1$, cyclic-shift periodic orbits, and uniform exponential contraction on compacts.
2. **Threshold-switched trajectories & vanishing-discount Laurent expansions**: `Dynamics.thresholdStep`, `Dynamics.thresholdOrbit`, `Dynamics.thresholdAction` (eventual all-active geometric convergence for $z < y_1$ and critical itineraries at $z = y_1$), Abelian limits as $\beta \to 1^-$ for zero-mean $n$-periodic sequences and summable perturbations, gain/bias Laurent expansions, uniform convergence on compacts, and concrete $\theta = 1$ / period-$2$ `[Nontrivial]` witnesses.

**Main declarations**

- `Dynamics.cayleyUnit`, `Dynamics.cayleyUnitInv`, `Dynamics.cayleyUnit_bijOn`, `Dynamics.riccatiPassive`, `Dynamics.riccatiActive`, `Dynamics.riccatiBranch`, `Dynamics.riccatiWord`, `Dynamics.abs_riccatiActive_sub_le`, `Dynamics.abs_riccatiWord_sub_le`, `Dynamics.contractingWith_riccatiWord`, `Dynamics.riccatiFixedPt`, `Dynamics.riccatiWord_riccatiFixedPt`, `Dynamics.eq_riccatiFixedPt_of_isFixedPt`
- `Dynamics.riccatiFixedPt_active_eq`, `Dynamics.riccatiActive_lt_fixedPt_iff`, `Dynamics.riccatiBranch_riccatiFixedPt_cons`, `Dynamics.riccatiBranch_riccatiFixedPt_rotate`, `Dynamics.abs_sub_riccatiFixedPt_rotate_le`, `Dynamics.exists_uniform_exp_decay_riccatiFixedPt_rotate`, `Dynamics.thresholdStep`, `Dynamics.thresholdOrbit`, `Dynamics.thresholdAction`, `Dynamics.riccati_eventually_active_and_exp_decay_of_lt_fixedPt`, `Dynamics.riccati_thresholdAction_at_fixedPt_active`, `Dynamics.riccati_thresholdAction_at_fixedPt_passive`
- `Dynamics.tendsto_tsum_periodic_centered`, `Dynamics.tendsto_tsum_summable_pow`, `Dynamics.tendsto_vanishingDiscount_bias`, `Dynamics.tendsto_vanishingDiscount_gain`, `Dynamics.tendstoUniformlyOn_tsum_geom_pow`, `Dynamics.tendstoUniformlyOn_vanishingDiscount_bias_and_continuousOn`, `Dynamics.riccatiFixedPt_one_active`, `Dynamics.abs_riccatiActive_one_sub_le`, `Dynamics.tendsto_vanishingDiscount_periodTwo_witness`

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Dance & Silander 2017](https://arxiv.org/abs/1703.10010), *Optimal Policies for Observing Time Series and Related Restless Bandit Problems*


### Coppel's Convergence Theorem for Interval Self-Maps

`PaperLib.Dynamics.Interval.CoppelConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/CoppelConvergence.lean) · 9 public theorems · 0 definitions · 460 lines

This module establishes Coppel's 1955 convergence theorem for continuous self-maps of closed intervals in densely ordered conditionally complete linear orders equipped with the order topology, extending `PaperLib.Dynamics.coppel_tfae` from `PaperLib.Dynamics.Interval.Sharkovskii.Coppel` with global orbit convergence under standard Lean axioms:

1. **Orbit limits are fixed points**: if the forward orbit $(f^{[n]}(x))_{n \ge 0}$ of a point $x \in [a, b]$ under a continuous self-map $f$ of $[a, b]$ converges to $p$, then $p \in \mathrm{Fix}(f) \cap [a, b]$ (`Dynamics.mem_fixedPoints_inter_Icc_of_tendsto_iterate`).
2. **Strict orbit separation**: when $\mathrm{Fix}(f^{[2]}) \cap [a, b] = \mathrm{Fix}(f) \cap [a, b]$, every $x \in [a, b]$ with $x < f(x)$ satisfies $x < f^{[n]}(x)$ for all $n \ge 1$ (`Dynamics.lt_iterate_of_lt_apply_of_fixedPoints_sq_eq`), and dually $f(x) < x$ implies $f^{[n]}(x) < x$ for all $n \ge 1$ (`Dynamics.iterate_lt_of_apply_lt_of_fixedPoints_sq_eq`).
3. **Coppel's convergence theorem and TFAE extension**: under the no-period-$2$ condition $\mathrm{Fix}(f^{[2]}) \cap [a, b] = \mathrm{Fix}(f) \cap [a, b]$, every forward orbit starting in $[a, b]$ converges to a fixed point in $[a, b]$ (`Dynamics.tendsto_iterate_of_fixedPoints_sq_eq`), yielding both the equivalence `Dynamics.coppel_tendsto_iff_fixedPoints_sq_eq` and the extended five-way equivalence `Dynamics.coppel_convergence_tfae`.
4. **Concrete witnesses on $\mathbb{R}$**: convergence of every orbit in $[0, 1]$ for the oscillating affine contraction $x \mapsto (1 - x) / 2$ (`Dynamics.tendsto_iterate_one_sub_div_two`) and the nonlinear logistic map $x \mapsto 2x(1 - x)$ (`Dynamics.tendsto_iterate_logistic_two`), together with the sharpness involution $x \mapsto 1 - x$ (`Dynamics.not_tendsto_iterate_one_sub_zero`).

**Main declarations**

- `Dynamics.mem_fixedPoints_inter_Icc_of_tendsto_iterate`
- `Dynamics.lt_iterate_of_lt_apply_of_fixedPoints_sq_eq`
- `Dynamics.iterate_lt_of_apply_lt_of_fixedPoints_sq_eq`
- `Dynamics.tendsto_iterate_of_fixedPoints_sq_eq`
- `Dynamics.coppel_tendsto_iff_fixedPoints_sq_eq`
- `Dynamics.coppel_convergence_tfae`
- `Dynamics.tendsto_iterate_one_sub_div_two`
- `Dynamics.tendsto_iterate_logistic_two`
- `Dynamics.not_tendsto_iterate_one_sub_zero`

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Coppel 1955](https://doi.org/10.1017/s030500410002990x), *The solution of equations by iteration*


### Interval Covering Relations, Exact Subinterval Pullbacks, and Itinerary Forcing

`PaperLib.Dynamics.Interval.Covering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Covering.lean) · 60 public theorems · 4 definitions · 761 lines

Flags: 2 formalization caveats

This module develops one-dimensional topological covering relations, exact subinterval pullbacks, fixed-point duality, and symbolic itinerary forcing on preorders and densely ordered conditionally complete linear orders equipped with the order topology:

1. **Set and closed-interval covering relations**: `Dynamics.CoversInterval` ($J \subseteq f(I)$) on arbitrary types and `Dynamics.IntervalCovers` ($[a, b] \xrightarrow{f} [c, d]$) on preorders, functoriality under inclusion, composition, iteration, and semiconjugacy, and intermediate-value endpoint criteria via `Set.uIcc`.
2. **Block--Coppel exact subinterval pullback**: `Dynamics.IntervalCovers.exists_exact_subinterval` refines any continuous covering $[a, b] \xrightarrow{f} [c, d]$ to a compact subinterval $[a', b'] \subseteq [a, b]$ with $f([a', b']) = [c, d]$ and exact endpoint matching.
3. **One-dimensional fixed-point duality**: compactness and nonemptiness of $\mathrm{Fix}(f) \cap [a, b]$ for continuous self-maps of $[a, b]$, extremal fixed points `Dynamics.minFixedPtIcc` and `Dynamics.maxFixedPtIcc` with strict sign separation on $[a, x_{\min})$ and $(x_{\max}, b]$, and fixed-point existence under self-covering $[a, b] \xrightarrow{f} [a, b]$.
4. **Finite covering chains, periodic cycles, and infinite itineraries**: exact subinterval pullbacks along finite covering chains (`Dynamics.exists_subinterval_of_chain_intervalCovers`), periodic-orbit forcing along closed covering cycles (`Dynamics.exists_periodic_orbit_of_cycle_intervalCovers`), and infinite itinerary realization via Cantor's compact intersection property (`Dynamics.exists_infinite_itinerary_of_intervalCovers`).
5. **Concrete sharpness and non-vacuity witnesses**: expanding versus contracting linear maps on $[0, 1] \subseteq \mathbb{R}$, the step self-map `Dynamics.discontinuousStepWitness` with empty fixed-point set on $[0, 1]$, and `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `Dynamics.IntervalCovers`, `Dynamics.IntervalCovers.coversInterval`, `Dynamics.intervalCovers_iff_coversInterval`: closed-interval covering relation bridging `Dynamics.CoversInterval`.
- `Dynamics.coversInterval_of_image_eq`, `Dynamics.CoversInterval.iterate_add`, `Dynamics.IntervalCovers.mono`, `Dynamics.IntervalCovers.comp`, `Dynamics.IntervalCovers.iterate_add`: functoriality properties.
- `Dynamics.intervalCovers_of_subset_uIcc`, `Dynamics.intervalCovers_of_le_of_le`, `Dynamics.intervalCovers_of_ge_of_ge`: intermediate-value endpoint criteria for interval covering.
- `Dynamics.IntervalCovers.exists_exact_subinterval`: Block--Coppel exact subinterval pullback.
- `Dynamics.nonempty_fixedPoints_inter_Icc_of_mapsTo`, `Dynamics.isCompact_fixedPoints_inter_Icc`, `Dynamics.minFixedPtIcc`, `Dynamics.maxFixedPtIcc`, `Dynamics.isLeast_minFixedPtIcc`, `Dynamics.isGreatest_maxFixedPtIcc`, `Dynamics.lt_apply_of_mem_Ico_minFixedPtIcc`, `Dynamics.apply_lt_of_mem_Ioc_maxFixedPtIcc`, `Dynamics.exists_least_greatest_fixedPt_Icc`, `Dynamics.IntervalCovers.nonempty_fixedPoints_inter_Icc`, `Dynamics.IntervalCovers.exists_isFixedPt_mem_Icc`: one-dimensional fixed-point duality.
- `Dynamics.exists_subinterval_of_chain_intervalCovers`, `Dynamics.exists_periodic_orbit_of_cycle_intervalCovers`, `Dynamics.exists_infinite_itinerary_of_intervalCovers`: finite chain pullback, periodic-cycle forcing, and infinite itinerary realization.
- `Dynamics.intervalCovers_mul_two_zero_one`, `Dynamics.not_intervalCovers_div_two_zero_one`, `Dynamics.discontinuousStepWitness`, `Dynamics.fixedPoints_discontinuousStepWitness_inter_Icc_eq_empty`, `Dynamics.exists_coversInterval_real`, `Dynamics.exists_not_coversInterval_real`, `Dynamics.exists_intervalCovers_real`, `Dynamics.exists_not_intervalCovers_real`: concrete sharpness and `[Nontrivial]` witnesses on $\mathbb{R}$.

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Ruette 2017](https://doi.org/10.1090/ulect/067), *Chaos on the Interval*; [Alsedà, Llibre & Misiurewicz 2000](https://doi.org/10.1142/4205), *Combinatorial Dynamics and Entropy in Dimension One*


### The Farey Interval Map, Inverse Branches, and Quadratic Irrationality of Periodic Orbits

`PaperLib.Dynamics.Interval.FareyMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/FareyMap.lean) · 39 public theorems · 7 definitions · 792 lines

Develops the classical Farey interval map $F : [0, 1] \to [0, 1]$, defined by $F(x) = x / (1 - x)$ for $x < 1 / 2$ and $F(x) = (1 - x) / x$ for $x \ge 1 / 2$, together with its two inverse M\"obius branches $L(x) = x / (x + 1)$ (`Dynamics.fareyLeft`) and $R(x) = 1 / (x + 1)$ (`Dynamics.fareyRight`):

1. **Ordered-field API**: piecewise evaluation, $[0, 1]$-invariance, right-inverse identities $F(L(x)) = x$ and $F(R(x)) = x$ on $[0, 1]$, strict monotonicity of $L$ and strict antitonicity of $R$ on $[0, \infty)$, and agreement with `GenContFract.gaussMap` on $(1 / 2, 1]$.
2. **Fixed points, $2$-cycles, and contraction of $R$ over $\mathbb{R}$**: $\varphi^{-1} = (\sqrt{5} - 1) / 2$ is a fixed point of $F$ and $R$, $\{1/\sqrt{2}, \sqrt{2}-1\}$ is a minimal period-$2$ orbit of $F$, $|R'(x)| = (1 + x)^{-2} < 1$ on $(0, 1]$, and $R^{[s]}(x) \to \varphi^{-1}$ for every $x \ge 0$.
3. **Quadratic irrationality of periodic orbits**: by rational denominator descent under $F$ on $(0, 1]$ and M\"obius word encoding in $\{L, R\}$, every periodic point $x \in (0, 1]$ of $F$ is a real quadratic irrational (`Real.IsQuadraticIrrational x`), whereas $0$ is a rational fixed point and $1$ is strictly preperiodic ($F^{[k]}(1) = 0$ for all $k \ge 1$).

**Main declarations**

- `Dynamics.fareyLeft`, `Dynamics.fareyRight`, `Dynamics.fareyMap`: the Farey inverse branches and Farey interval map over any strict ordered field.
- `Dynamics.fareyMap_fareyLeft`, `Dynamics.fareyMap_fareyRight`, `Dynamics.mapsTo_fareyMap_Icc`, `Dynamics.fareyMap_eq_gaussMap_of_half_lt`: interval invariance, branch inversion, and Gauss map identification on $(1/2, 1]$.
- `Dynamics.fareyMap_goldenRatio_inv`, `Dynamics.fareyRight_goldenRatio_inv`, `Dynamics.minimalPeriod_fareyMap_inv_sqrt_two`, `Dynamics.hasDerivAt_fareyRight`, `Dynamics.abs_deriv_fareyRight_lt_one`, `Dynamics.tendsto_iterate_fareyRight`: golden-ratio fixed point, period-$2$ cycle, derivative contraction, and global attraction of $R$ on $[0, \infty)$.
- `Dynamics.not_isPeriodicPt_fareyMap_of_rat`, `Dynamics.irrational_of_isPeriodicPt_fareyMap`, `Dynamics.isQuadraticIrrational_of_isPeriodicPt_fareyMap`: denominator-descent irrationality and quadratic irrationality of every periodic point of `fareyMap` in $(0, 1]$.
- `Dynamics.not_irrational_zero_isFixedPt_fareyMap`, `Dynamics.not_isPeriodicPt_one_fareyMap`, `Dynamics.fareyMap_half_ne_gaussMap_half`: boundary and sharpness lemmas.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Lagarias & Tresser 1995](https://doi.org/10.1147/rd.393.0283), *A walk along the branches of the extended Farey Tree*; [Prellberg & Slawny 1992](https://doi.org/10.1007/bf01060077), *Maps of intervals with indifferent fixed points: Thermodynamic formalism and phase transitions*


### Topological Interval Horseshoes, Symbolic Coding Loci, and Metric Li--Yorke Chaos

`PaperLib.Dynamics.Interval.Horseshoe.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Horseshoe/Basic.lean) · 32 public theorems · 6 definitions · 399 lines

This module introduces the foundational definitions and basic structural properties for topological interval horseshoes, symbolic coding loci, itinerary maps, and metric Li--Yorke chaos:

1. **Symbolic coding loci**: `Dynamics.horseshoeCodingSet`, its intersection-of-preimages representation (`Dynamics.horseshoeCodingSet_eq_iInter`), and forward invariance under $f$ (`Dynamics.mapsTo_horseshoeCodingSet`).
2. **Topological interval horseshoes and itinerary semiconjugacy**: `Dynamics.IsIntervalHorseshoe` and its accessors (`disjoint`, `continuousOn`, `intervalCovers`, `le`), unique symbol assignment (`Dynamics.IsIntervalHorseshoe.existsUnique_mem_Icc`), the itinerary map `Dynamics.IsIntervalHorseshoe.itineraryMap`, and the shift semiconjugacy identity `Dynamics.IsIntervalHorseshoe.itineraryMap_semiconj` into `Dynamics.oneSidedShift`.
3. **Metric Li--Yorke chaos**: `Dynamics.IsMetricLiYorkePair`, `Dynamics.IsScrambledSet`, and `Dynamics.IsLiYorkeChaoticOn` on pseudometric spaces, together with irreflexivity and symmetry, topological conjugacy invariance across compact forward-invariant subsets (`Dynamics.isMetricLiYorkePair_iff_of_homeomorph_compact`, `Dynamics.isLiYorkeChaoticOn_iff_of_homeomorph_compact`), and iterate descent from $f^{[m]}$ ($m \ge 1$) to $f$ (`Dynamics.IsMetricLiYorkePair.of_iterate`, `Dynamics.IsScrambledSet.of_iterate`, `Dynamics.IsLiYorkeChaoticOn.of_iterate`).

**Main declarations**

- `Dynamics.horseshoeCodingSet`, `Dynamics.horseshoeCodingSet_eq_iInter`, `Dynamics.mapsTo_horseshoeCodingSet`: symbolic coding locus of an indexed family of closed intervals and its forward invariance.
- `Dynamics.IsIntervalHorseshoe`, `Dynamics.IsIntervalHorseshoe.existsUnique_mem_Icc`, `Dynamics.IsIntervalHorseshoe.itineraryMap`, `Dynamics.IsIntervalHorseshoe.itineraryMap_spec`, `Dynamics.IsIntervalHorseshoe.itineraryMap_eq_iff`, `Dynamics.IsIntervalHorseshoe.itineraryMap_semiconj`: topological $\iota$-horseshoes and the itinerary semiconjugacy onto `Dynamics.oneSidedShift`.
- `Dynamics.IsMetricLiYorkePair`, `Dynamics.IsScrambledSet`, `Dynamics.IsLiYorkeChaoticOn`: metric Li--Yorke pairs, scrambled sets, and Li--Yorke chaos on a subset.
- `Dynamics.not_isMetricLiYorkePair_self`, `Dynamics.IsMetricLiYorkePair.ne`, `Dynamics.IsMetricLiYorkePair.symm`, `Dynamics.isMetricLiYorkePair_comm`: irreflexivity and symmetry of metric Li--Yorke pairs.
- `Dynamics.isMetricLiYorkePair_iff_of_homeomorph_compact`, `Dynamics.isLiYorkeChaoticOn_iff_of_homeomorph_compact`, `Dynamics.IsMetricLiYorkePair.of_iterate`, `Dynamics.IsScrambledSet.of_iterate`, `Dynamics.IsLiYorkeChaoticOn.of_iterate`: compact conjugacy invariance and iterate descent.

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Ruette 2017](https://doi.org/10.1090/ulect/067), *Chaos on the Interval*; [Li & Yorke 1975](https://doi.org/10.2307/2318254), *Period Three Implies Chaos*; [Misiurewicz 1979](https://openalex.org/W121157521), *Horseshoes for mappings of the interval*


### Uncountable Scrambled Sets, Period-Three Chaos, and Concrete Witnesses for Interval Horseshoes

`PaperLib.Dynamics.Interval.Horseshoe.LiYorke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Horseshoe/LiYorke.lean) · 11 public theorems · 4 definitions · 702 lines

This module establishes Li--Yorke chaos for interval horseshoes on $\mathbb{R}$, the Li--Yorke period-three chaos and positive topological entropy theorem, and concrete non-degenerate witnesses:

1. **Uncountable scrambled sets for interval horseshoes**: any nontrivial $\iota$-horseshoe for $f^{[m]}$ ($m \ge 1$) inside $F \subseteq \mathbb{R}$ forces Li--Yorke chaos of $f$ on $F$ (`Dynamics.IsIntervalHorseshoe.isLiYorkeChaoticOn_of_iterate`, together with its $m = 1$ and `Fin 2` specializations `Dynamics.IsIntervalHorseshoe.isLiYorkeChaoticOn` and `Dynamics.IsIntervalHorseshoe.isLiYorkeChaoticOn_fin_two_of_iterate`).
2. **Li--Yorke period-three chaos and topological entropy**: any point $x_0 \in [u, w]$ of minimal period $3$ for a continuous map $f : \mathbb{R} \to \mathbb{R}$ with $f(x_0), f^{[2]}(x_0) \in [u, w]$—or for a continuous interval self-map $f$ of $[u, w]$—induces a `Fin 2`-horseshoe for $f^{[3]}$ inside $[u, w]$ (`Dynamics.exists_horseshoe_iterate_three_of_minimalPeriod_three`, `Dynamics.exists_horseshoe_iterate_three_of_minimalPeriod_three_of_mapsTo`), hence $h_{\mathrm{top}}(f; [u, w]) \ge (\log 2) / 3 > 0$ and Li--Yorke chaos on $[u, w]$ (`Dynamics.le_coverEntropy_and_isLiYorkeChaoticOn_of_minimalPeriod_three`, `Dynamics.le_coverEntropy_and_isLiYorkeChaoticOn_of_minimalPeriod_three_of_mapsTo`).
3. **Concrete `[Nontrivial]` witnesses**: positive and negative witnesses on $\mathbb{R}$ for `Dynamics.IsIntervalHorseshoe` and `Dynamics.IsLiYorkeChaoticOn` using the three-fold sawtooth map on $[0, 1]$ and the identity map.

**Main declarations**

- `Dynamics.IsIntervalHorseshoe.isLiYorkeChaoticOn_of_iterate`, `Dynamics.IsIntervalHorseshoe.isLiYorkeChaoticOn`, `Dynamics.IsIntervalHorseshoe.isLiYorkeChaoticOn_fin_two_of_iterate`: uncountable scrambled sets and Li--Yorke chaos from interval horseshoes of $f^{[m]}$ and $f$.
- `Dynamics.exists_horseshoe_iterate_three_of_minimalPeriod_three`, `Dynamics.exists_horseshoe_iterate_three_of_minimalPeriod_three_of_mapsTo`: `Fin 2`-horseshoes for $f^{[3]}$ forced by a period-three orbit.
- `Dynamics.le_coverEntropy_and_isLiYorkeChaoticOn_of_minimalPeriod_three`, `Dynamics.le_coverEntropy_and_isLiYorkeChaoticOn_of_minimalPeriod_three_of_mapsTo`: combined $(\log 2) / 3$ topological entropy lower bound and Li--Yorke chaos from minimal period $3$.
- `Dynamics.exists_isIntervalHorseshoe_real`, `Dynamics.exists_not_isIntervalHorseshoe_real`, `Dynamics.exists_isLiYorkeChaoticOn_real`, `Dynamics.exists_not_isLiYorkeChaoticOn_real`: `[Nontrivial]` positive and negative witnesses on $\mathbb{R}$.

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Ruette 2017](https://doi.org/10.1090/ulect/067), *Chaos on the Interval*; [Li & Yorke 1975](https://doi.org/10.2307/2318254), *Period Three Implies Chaos*; [Misiurewicz 1979](https://openalex.org/W121157521), *Horseshoes for mappings of the interval*


### Symbolic Compactness, Minimal Periods, and Entropy Bounds for Interval Horseshoes

`PaperLib.Dynamics.Interval.Horseshoe.SymbolicEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Horseshoe/SymbolicEntropy.lean) · 7 public theorems · 0 definitions · 301 lines

This module develops the symbolic dynamics, periodic-orbit forcing, and Bowen--Dinaburg topological entropy lower bounds for topological interval horseshoes:

1. **Compactness and continuity of symbolic coding**: when the index type $\iota$ is finite, the coding locus `Dynamics.horseshoeCodingSet` is compact (`Dynamics.IsIntervalHorseshoe.isCompact_horseshoeCodingSet`) and the itinerary map `Dynamics.IsIntervalHorseshoe.itineraryMap` into the product space $\mathbb{N} \to \iota$ is continuous (`Dynamics.IsIntervalHorseshoe.continuous_itineraryMap`).
2. **Surjectivity and realization of all minimal periods**: over a densely ordered conditionally complete linear order, `Dynamics.IsIntervalHorseshoe.itineraryMap` is surjective (`Dynamics.IsIntervalHorseshoe.surjective_itineraryMap`), `Dynamics.horseshoeCodingSet` is nonempty whenever $\iota$ is nonempty (`Dynamics.IsIntervalHorseshoe.nonempty_horseshoeCodingSet`), and every minimal period $n \ge 1$ is realized in `Dynamics.horseshoeCodingSet` when `[Nontrivial ι]` (`Dynamics.IsIntervalHorseshoe.exists_minimalPeriod`).
3. **Topological entropy lower bounds**: any finite nonempty $\iota$-horseshoe for $f^{[m]}$ ($m \ge 1$) inside $F$ on a metric space inducing the order topology forces $(\log |\iota|) / m \le h_{\mathrm{top}}(f; F)$ (`Dynamics.IsIntervalHorseshoe.le_coverEntropy_of_iterate`, with $m = 1$ specialization `Dynamics.IsIntervalHorseshoe.le_coverEntropy`).

**Main declarations**

- `Dynamics.IsIntervalHorseshoe.isCompact_horseshoeCodingSet`, `Dynamics.IsIntervalHorseshoe.continuous_itineraryMap`: compactness of the coding locus and continuity of the itinerary map for finite index types.
- `Dynamics.IsIntervalHorseshoe.surjective_itineraryMap`, `Dynamics.IsIntervalHorseshoe.nonempty_horseshoeCodingSet`, `Dynamics.IsIntervalHorseshoe.exists_minimalPeriod`: surjectivity of symbolic coding, nonemptiness of the coding locus, and realization of all minimal periods $n \ge 1$.
- `Dynamics.IsIntervalHorseshoe.le_coverEntropy_of_iterate`, `Dynamics.IsIntervalHorseshoe.le_coverEntropy`: Bowen--Dinaburg topological entropy lower bounds for interval horseshoes of iterates $f^{[m]}$ and of $f$.

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Ruette 2017](https://doi.org/10.1090/ulect/067), *Chaos on the Interval*; [Misiurewicz 1979](https://openalex.org/W121157521), *Horseshoes for mappings of the interval*; [Misiurewicz & Szlenk 1980](https://doi.org/10.4064/sm-67-1-45-63), *Entropy of piecewise monotone mappings*; [Block, Guckenheimer, Misiurewicz & Young 1980](https://doi.org/10.1007/bfb0086977), *Periodic points and topological entropy of one dimensional maps*


### Cross-Ratio Expansion, Koebe Distortion, and One-Sided Singer Bounds

`PaperLib.Dynamics.Interval.KoebeDistortion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/KoebeDistortion.lean) · 16 public theorems · 2 definitions · 1,256 lines

Flags: 1 formalization caveat

This module develops cross-ratio expansion and macroscopic Koebe bounded and Lebesgue measure distortion for $C^3$ interval maps with nonpositive Schwarzian derivative, Singer's one-sided attracting fixed-point multiplier bound, and concrete Möbius and positive-Schwarzian cubic sharpness witnesses.

**Main declarations**

- `Dynamics.crossRatio`, `Dynamics.absCrossRatio`: four-point cross-ratios on $\mathbb{R}$, with Möbius invariance (`Dynamics.crossRatio_moebius`, `Dynamics.absCrossRatio_moebius`).
- `Dynamics.crossRatio_le_absCrossRatio_of_hasNonposSchwarzianOn`: cross-ratio expansion for $C^3$ noncritical maps on $[x_1, x_4]$ with nonpositive Schwarzian derivative.
- `Dynamics.HasNonposSchwarzianOn.koebeDistortion`, `Dynamics.HasNonposSchwarzianOn.measure_preimage_le_of_koebe`, `Dynamics.HasNonposSchwarzianOn.measure_image_le_of_koebe`: macroscopic Koebe bounded distortion and bidirectional Lebesgue measure distortion on subintervals with $\delta$-space in the image.
- `Dynamics.HasNegSchwarzianOn.deriv_lt_one_of_fixedPt_gt`, `Dynamics.HasNegSchwarzianOn.deriv_lt_one_of_fixedPt_lt`: Singer's one-sided attracting fixed-point multiplier bound ($0 < f'(q) < 1$).
- `Dynamics.koebeDistortion_moebius_witness`, `Dynamics.exists_crossRatio_gt_absCrossRatio_of_posSchwarzian`: concrete Möbius equality and positive-Schwarzian cubic sharpness witnesses.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [de Melo & van Strien 1989](https://doi.org/10.2307/1971516), *A Structure Theorem in One Dimensional Dynamics*; [de Melo & van Strien 1988](https://doi.org/10.1090/s0273-0979-1988-15633-9), *One-dimensional dynamics: The Schwarzian derivative and beyond*


### Li--Yorke Period-Three Chaos Theorem

`PaperLib.Dynamics.Interval.LiYorkeChaos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/LiYorkeChaos.lean) · 9 public theorems · 4 definitions · 806 lines

This module formalizes the complete Li--Yorke (1975) "Period Three Implies Chaos" theorem for continuous interval self-maps on $\mathbb{R}$, building directly on the covering-chain period forcing of `PaperLib.Dynamics.IntervalMap.Sharkovskii` and the topological horseshoe scrambled-set machinery of `PaperLib.Dynamics.Interval.Horseshoe.LiYorke`.

**Main declarations**

- `Dynamics.IsLiYorkeChaosOn` (`_def`, `_iff`, `IsLiYorkeChaosOn.isLiYorkeChaoticOn`): full Li--Yorke chaos predicate on a subset $F \subseteq X$ of a pseudometric space, requiring periodic points of every minimal period $k \ge 1$ in $F$ and an uncountable scrambled set $S \subseteq F$ containing no periodic points whose trajectories remain frequently separated from every periodic point in $F$.
- `Dynamics.isMetricLiYorkePair_iff_liminf_limsup`: equivalence between `Dynamics.IsMetricLiYorkePair` and $\liminf_{n \to \infty} d(f^n x, f^n y) = 0 < \limsup_{n \to \infty} d(f^n x, f^n y)$ for bounded trajectories.
- `Dynamics.frequently_le_dist_iff_lt_limsup`: equivalence between frequent $\delta$-separation and $0 < \limsup_{n \to \infty} d(f^n x, f^n p)$ for bounded trajectories.
- `Dynamics.exists_minimalPeriod_of_liYorkeTriple`: existence of points of every minimal period $k \ge 1$ in $[L, U]$ from a Li--Yorke period-three inequality $f^3(x_0) \le x_0 < f(x_0) < f^2(x_0)$ (or its reversal).
- `Dynamics.isLiYorkeChaosOn_of_liYorkeTriple`: **Li--Yorke Period-Three Theorem**, proving `Dynamics.IsLiYorkeChaosOn f (Set.Icc L U)` from a continuous self-map of $[L, U]$ satisfying the Li--Yorke triple inequality.
- `Dynamics.exists_isLiYorkeChaosOn_real`, `Dynamics.exists_not_isLiYorkeChaosOn_real`: `[Nontrivial]` positive and negative witnesses on $[0, 1] \subseteq \mathbb{R}$.

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Ruette 2017](https://doi.org/10.1090/ulect/067), *Chaos on the Interval*; [Li & Yorke 1975](https://doi.org/10.2307/2318254), *Period Three Implies Chaos*


### Ergodicity, Circle Semiconjugacy, Density Bridge, and Moments of the Full Logistic Map

`PaperLib.Dynamics.Interval.LogisticErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/LogisticErgodic.lean) · 23 public theorems · 1 definitions · 441 lines

Trigonometric factor semiconjugacy $s : \mathbb{S} \to [0, 1]$, $s(y) = \sin^2(\pi y) = (1 - \cos(2 \pi y)) / 2$, from the angle-doubling circle endomorphism $E_2(z) = 2 \cdot z$ (`Dynamics.circleMulMap 2`) onto the full logistic map $L_4(x) = 4 x (1 - x)$ (`Dynamics.fullLogisticMap`), yielding ergodicity of $L_4$ with respect to the arcsine probability measure (`Dynamics.arcsineMeasure`), identification of `Dynamics.arcsineMeasure` with `TauCeti.Probability.arcsineMeasure` and its explicit Lebesgue density $(\pi \sqrt{x(1 - x)})^{-1}$ on $(0, 1)$, exact centered moments and one-step autocorrelation under $\mu_{\mathrm{arc}}$, and sharpness witnesses demonstrating failure of ergodicity for `id` and `logisticMap 0`.

**Main declarations**

- `Dynamics.circleToLogisticMap`, `Dynamics.circleToLogisticMap_def`, `Dynamics.circleToLogisticMap_coe`, `Dynamics.circleToLogisticMap_coe_eq_one_sub_cos`, `Dynamics.continuous_circleToLogisticMap`, `Dynamics.measurable_circleToLogisticMap`, `Dynamics.circleToLogisticMap_mem_Icc`, `Dynamics.circleToLogisticMap_neg`, `Dynamics.two_mul_circleToLogisticMap_sub_one`, `Dynamics.semiconj_circleToLogisticMap`
- `Dynamics.measurePreserving_circleToLogisticMap`, `Dynamics.ergodic_fullLogisticMap_arcsineMeasure`, `Dynamics.ergodic_logisticFour_arcsineMeasure`
- `Dynamics.map_two_mul_sub_one_arcsineMeasure`, `Dynamics.arcsineMeasure_eq_tauCeti`, `Dynamics.arcsineMeasure_eq_withDensity`, `Dynamics.measurePreserving_one_sub_arcsineMeasure`
- `Dynamics.two_mul_fullLogisticMap_sub_one`, `Dynamics.integral_two_mul_sub_one_arcsineMeasure`, `Dynamics.integral_two_mul_sub_one_sq_arcsineMeasure`, `Dynamics.integral_two_mul_sub_one_pow_four_arcsineMeasure`, `Dynamics.integral_two_mul_sub_one_sq_mul_fullLogisticMap_arcsineMeasure`
- `Dynamics.not_ergodic_id_arcsineMeasure`, `Dynamics.not_ergodic_logisticMap_zero_arcsineMeasure`

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Ulam & von Neumann 1947](https://openalex.org/W1528589873), *On Combination of Stochastic and Deterministic Processes*; [Lasota & Mackey 1994](https://doi.org/10.1007/978-1-4612-4286-4), *Chaos, Fractals, and Noise*


### Countable-Critical Null Pullback and Hyperbolicity of Non-Postcritical Periodic Points

`PaperLib.Dynamics.Interval.NonpostcriticalHyperbolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/NonpostcriticalHyperbolic.lean) · 10 public theorems · 0 definitions · 1,263 lines

This module establishes two foundational measure-theoretic and hyperbolic estimates for smooth one-dimensional maps on $\mathbb{R}$:

1. **Countable-critical null-set pullback**: under any $C^1$ map $f : \mathbb{R} \to \mathbb{R}$ whose critical set $\{x \in \mathbb{R} \mid f'(x) = 0\}$ is countable, the preimage $f^{-1}(N)$ of every Lebesgue null set $N \subseteq \mathbb{R}$ has Lebesgue measure zero.
2. **Hyperbolicity of non-postcritical periodic points**: under a $C^3$ map $f : \mathbb{R} \to \mathbb{R}$ with negative Schwarzian derivative and bounded displacement $|f(x) - x| \le M$, every periodic point $q$ whose orbit avoids critical points and stays at positive distance from all forward critical orbits satisfies $|(f^{[p]})'(q)| > 1$.

**Main declarations**

- `Dynamics.measure_preimage_inter_Icc_eq_zero`, `Dynamics.measure_preimage_eq_zero_of_countable_crit`: local noncritical and countable-critical preimages of Lebesgue null sets under $C^1$ maps have Lebesgue measure zero.
- `Dynamics.HasNegSchwarzianOn.exists_crit_of_bdd_disp`: every globally defined $C^3$ map with negative Schwarzian derivative and bounded displacement admits a critical point.
- `Dynamics.HasNegSchwarzianOn.one_lt_abs_deriv_iterate_of_not_postcritical`: Singer's repelling multiplier bound $|(f^{[p]})'(q)| > 1$ for periodic points outside the postcritical closure.
- `Dynamics.hasNegSchwarzianOn_conj_neg`, `Dynamics.deriv_conj_neg`, `Dynamics.iterate_conj_neg`: Schwarzian, derivative, and iterate conjugacy identities under spatial reflection $x \mapsto -f(-x)$.
- `Dynamics.iterate_differentiableAt`, `Dynamics.iterate_crit_back`, `Dynamics.iterate_disp_bound`: differentiability, critical-point pullback, and linear displacement growth for iterates.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Singer 1978](https://doi.org/10.1137/0135020), *Stable Orbits and Bifurcation of Maps of the Interval*; [de Melo & van Strien 1989](https://doi.org/10.2307/1971516), *A Structure Theorem in One Dimensional Dynamics*


### Golden-Ratio Topological Entropy Lower Bound for Period-Three Interval Maps

`PaperLib.Dynamics.Interval.PeriodThreeEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/PeriodThreeEntropy.lean) · 4 public theorems · 7 definitions · 635 lines

This module establishes the sharp Block--Guckenheimer--Misiurewicz--Young (BGMY) topological entropy lower bound for continuous real interval maps admitting a point of minimal period $3$, together with non-vacuity and sharpness witnesses under standard Lean axioms:

1. **Globally continuous maps**: if $f : \mathbb{R} \to \mathbb{R}$ is continuous and $x_0 \in [u, w]$ has minimal period $3$ with $f(x_0), f^{[2]}(x_0) \in [u, w]$, then $\log \varphi \le h_{\mathrm{top}}(f; [u, w])$, where $\varphi = (1 + \sqrt{5}) / 2$ is the golden ratio (`Dynamics.le_coverEntropy_goldenRatio_of_minimalPeriod_three`).
2. **Interval self-maps**: if $f$ is continuous on $[u, w]$ with $f([u, w]) \subseteq [u, w]$ and $x_0 \in [u, w]$ has minimal period $3$, then $\log \varphi \le h_{\mathrm{top}}(f; [u, w])$ (`Dynamics.le_coverEntropy_goldenRatio_of_minimalPeriod_three_of_mapsTo`).
3. **Concrete witnesses**: the piecewise-affine period-$3$ map $x \mapsto \min(x + 1, 4 - 2x)$ on $[0, 2]$ attains minimal period $3$ at $x_0 = 0$ and satisfies the $\log \varphi$ lower bound (`Dynamics.exists_minimalPeriod_three_coverEntropy_ge_log_goldenRatio_real`), whereas the identity map on $[0, 2]$ has nonpositive topological entropy and fails the bound (`Dynamics.exists_continuous_not_le_coverEntropy_goldenRatio_real`).

**Main declarations**

- `Dynamics.le_coverEntropy_goldenRatio_of_minimalPeriod_three`: $\log \varphi$ entropy lower bound for globally continuous real maps with a period-$3$ orbit inside $[u, w]$.
- `Dynamics.le_coverEntropy_goldenRatio_of_minimalPeriod_three_of_mapsTo`: $\log \varphi$ entropy lower bound for continuous interval self-maps of $[u, w]$ with a period-$3$ point.
- `Dynamics.exists_minimalPeriod_three_coverEntropy_ge_log_goldenRatio_real`: concrete period-$3$ witness on $[0, 2]$.
- `Dynamics.exists_continuous_not_le_coverEntropy_goldenRatio_real`: sharpness witness via the identity map on $[0, 2]$.

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Ruette 2017](https://doi.org/10.1090/ulect/067), *Chaos on the Interval*; [Štefan 1977](https://doi.org/10.1007/bf01614086), *A theorem of Šarkovskii on the existence of periodic orbits of continuous endomorphisms of the real line*; [Block, Guckenheimer, Misiurewicz & Young 1980](https://doi.org/10.1007/bfb0086977), *Periodic points and topological entropy of one dimensional maps*


### Piecewise Monotone Interval Maps, Lap Numbers, Misiurewicz–Szlenk Growth, and Total Variation

`PaperLib.Dynamics.Interval.PiecewiseMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/PiecewiseMonotone.lean) · 61 public theorems · 7 definitions · 1,205 lines

Theory of piecewise monotone maps on closed intervals `[a, b]`, finite lap subdivisions, extended and natural-valued lap numbers, strict alternation lower bounds, strict-lap fiber multiplicity bounds, Misiurewicz–Szlenk submultiplicativity under composition and iteration, Fekete convergence of the lap growth rate, total variation identities for piecewise monotone real maps, and the topologist's sine curve `x ↦ x * sin (1 / x)` as a continuous map with infinite lap number.

**Main declarations**

- `Dynamics.IsLapSubdivision`, `Dynamics.isLapSubdivision_def`, `Dynamics.isLapSubdivision_iff`, `Dynamics.IsLapSubdivision.isIntervalSubdivision`, `Dynamics.IsLapSubdivision.isMonotoneOnSet`
- `Dynamics.IsPiecewiseMonotoneOnIcc`, `Dynamics.isPiecewiseMonotoneOnIcc_def`, `Dynamics.isPiecewiseMonotoneOnIcc_iff`
- `Dynamics.eLapNumber`, `Dynamics.eLapNumber_def`, `Dynamics.eLapNumber_le_of_isLapSubdivision`, `Dynamics.one_le_eLapNumber`
- `Dynamics.lapNumber`, `Dynamics.lapNumber_def`, `Dynamics.coe_lapNumber_eq_eLapNumber`, `Dynamics.lapNumber_le_of_isLapSubdivision`, `Dynamics.eLapNumber_eq_top`, `Dynamics.lapNumber_eq_zero_of_not_isPiecewiseMonotoneOnIcc`
- `Dynamics.eLapNumber_lt_top_iff`, `Dynamics.eLapNumber_ne_top_iff`, `Dynamics.IsPiecewiseMonotoneOnIcc.le`, `Dynamics.IsPiecewiseMonotoneOnIcc.one_le_lapNumber`, `Dynamics.IsPiecewiseMonotoneOnIcc.exists_isLapSubdivision`, `Dynamics.not_isPiecewiseMonotoneOnIcc_of_not_le`, `Dynamics.not_isPiecewiseMonotoneOnIcc_of_lt`, `Dynamics.eLapNumber_eq_top_of_lt`, `Dynamics.eLapNumber_eq_one_iff`, `Dynamics.lapNumber_eq_one_iff`, `Dynamics.eLapNumber_self`, `Dynamics.lapNumber_self`
- `Dynamics.eLapNumber_orderIso_comp`, `Dynamics.eLapNumber_orderIso_dual_comp`, `Dynamics.lapNumber_orderIso_comp`, `Dynamics.lapNumber_orderIso_dual_comp`
- `Dynamics.le_of_strictMono_alternating_isLapSubdivision`, `Dynamics.le_eLapNumber_of_strictMono_alternating`, `Dynamics.le_lapNumber_of_strictMono_alternating`
- `Dynamics.finite_fiber_inter_Icc_of_strict_laps`, `Dynamics.ncard_fiber_inter_Icc_le_of_strict_laps`
- `Dynamics.eLapNumber_comp_le`, `Dynamics.IsPiecewiseMonotoneOnIcc.comp`, `Dynamics.lapNumber_comp_le`
- `Dynamics.IsPiecewiseMonotoneOnIcc.iterate`, `Dynamics.lapNumber_iterate_add_le`, `Dynamics.lapNumber_iterate_le_pow`
- `Dynamics.lapGrowthRate`, `Dynamics.lapGrowthRate_def`, `Dynamics.lapGrowthRate_nonneg`, `Dynamics.lapGrowthRate_le_log_lapNumber`, `Dynamics.tendsto_log_lapNumber_div_atTop`
- `Dynamics.eVariationOn_eq_sum_of_isLapSubdivision`, `Dynamics.IsLapSubdivision.boundedVariationOn`, `Dynamics.IsPiecewiseMonotoneOnIcc.boundedVariationOn`, `Dynamics.eVariationOn_le_two_mul_lapNumber`, `Dynamics.toReal_eVariationOn_le_two_mul_lapNumber`
- `Dynamics.topologistSineMul`, `Dynamics.topologistSineMul_def`, `Dynamics.topologistSineMul_zero`, `Dynamics.topologistSineMul_of_ne_zero`, `Dynamics.continuous_topologistSineMul`, `Dynamics.not_isPiecewiseMonotoneOnIcc_topologistSineMul`, `Dynamics.eLapNumber_topologistSineMul_eq_top`, `Dynamics.exists_isLapSubdivision_real`, `Dynamics.exists_not_isLapSubdivision_real`, `Dynamics.exists_isPiecewiseMonotoneOnIcc_real`, `Dynamics.exists_not_isPiecewiseMonotoneOnIcc_real`

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Alsedà, Llibre & Misiurewicz 2000](https://doi.org/10.1142/4205), *Combinatorial Dynamics and Entropy in Dimension One*; [Misiurewicz & Szlenk 1980](https://doi.org/10.4064/sm-67-1-45-63), *Entropy of piecewise monotone mappings*


### Interval Rearrangement Ensembles: Schemes, Positivity, Cycle Balance, and Duality

`PaperLib.Dynamics.Interval.Rearrangement.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Rearrangement/Defs.lean) · 59 public theorems · 13 definitions · 489 lines

This module develops the foundational combinatorics, linear endpoint constraints, cycle-balance positivity criterion, and duality involution for interval rearrangement ensembles (IREs). An interval rearrangement scheme on an alphabet $\mathcal{A}$ is a permutation $\sigma$ of the doubled alphabet $\bar{\mathcal{A}} = \mathcal{A} \times \{\mathrm{b}, \mathrm{e}\}$ of interval beginnings and endings. An endpoint vector $x \colon \bar{\mathcal{A}} \to \mathbb{R}$ is allowed by $\sigma$ when every interval has equal beginning width $x_{\sigma(\alpha\mathrm{b})} - x_{\alpha\mathrm{b}}$ and ending width $x_{\alpha\mathrm{e}} - x_{\sigma(\alpha\mathrm{e})}$, and positive when all such widths are strictly positive. Two-arc cycle structure and disjoint-union phase spaces are developed in `PaperLib.Dynamics.Interval.Rearrangement.TwoArc` and `PaperLib.Dynamics.Interval.Rearrangement.PhaseSpace`.

**Main declarations**

- `Dynamics.IRSide`, `Dynamics.IRSide.flip`, `Dynamics.IRSide.flip_flip`, `Dynamics.instFintypeIRSide`, `Dynamics.card_irSide`: the two endpoint sides (beginning `b` and ending `e`), their involution, and cardinality $2$.
- `Dynamics.IRLabel`, `Dynamics.IRScheme`, `Dynamics.flipLabelPerm`, `Dynamics.instDecidableEqQuotientSameCycle`, `Dynamics.instFintypeQuotientSameCycle`: the doubled alphabet $\bar{\mathcal{A}} = \mathcal{A} \times \{\mathrm{b}, \mathrm{e}\}$, IRE schemes as permutations of $\bar{\mathcal{A}}$, the side-flipping involution permutation, and finite cycle quotient instances.
- `Dynamics.ireLength`, `Dynamics.IsAllowedIREndpoints`, `Dynamics.IsPositiveIRE`, `Dynamics.IsPositiveIRScheme`, `Dynamics.IREEndpointPositive`, `Dynamics.IsPositiveIRE.endpointPositive`, `Dynamics.isPositiveIRScheme_iff_exists_pos_cycle_balance`: interval lengths, allowed and positive endpoint vectors, affine cone invariances, and the linear cycle-balance criterion over finite alphabets.
- `Dynamics.dualIRScheme`, `Dynamics.dualIRScheme_apply_b`, `Dynamics.dualIRScheme_apply_e`, `Dynamics.dualIRScheme_dualIRScheme`, `Dynamics.dualIRScheme_involutive`, `Dynamics.symm_dualIRScheme_apply`: the scheme duality involution $\sigma^* = \sigma \circ \tau_{\mathrm{flip}}$ and its action on inverse steps.
- `Dynamics.unitSwapScheme`, `Dynamics.unitSwapEndpoints`, `Dynamics.isPositiveIRE_unitSwapScheme`, `Dynamics.isPositiveIRScheme_unitSwapScheme`, `Dynamics.not_isPositiveIRScheme_one`: concrete positive and non-positive IRE witnesses demonstrating that scheme positivity is not preserved by duality alone.
- Classical interval exchange and interval rearrangement theory following M. Keane, *Math. Z.* 141 (1975), 25--31; G. Rauzy, *Acta Arith.* 34 (1979), 315--328; W. A. Veech, *Ann. of Math.* 115 (1982), 201--242; A. Teplinsky, *Ukrainian Math. J.* 75 (2023), 282--304; and A. Teplinsky, *Ukrainian Math. J.* 76 (2024), 501--521. Matches:
- `\label{sec:dyn-ire-defs}`: interval rearrangement schemes, positivity, and duality.
- `\label{def:dyn-ire-scheme}`: `Dynamics.IRSide`, `Dynamics.IRSide.flip`, `Dynamics.IRLabel`, `Dynamics.IRScheme`, `Dynamics.flipLabelPerm`.
- `\label{def:dyn-ire-allowed-positive}`: `Dynamics.ireLength`, `Dynamics.IsAllowedIREndpoints`, `Dynamics.IsPositiveIRE`, `Dynamics.IsPositiveIRScheme`, `Dynamics.IREEndpointPositive`.
- `\label{prop:dyn-ire-cone}`: `Dynamics.IsAllowedIREndpoints.add_const`, `Dynamics.IsAllowedIREndpoints.smul`, `Dynamics.IsAllowedIREndpoints.add`, `Dynamics.IsPositiveIRE.endpointPositive`, `Dynamics.IsPositiveIRE.add_const`, `Dynamics.IsPositiveIRE.smul_pos`, `Dynamics.IsPositiveIRE.add`, `Dynamics.not_isPositiveIRScheme_of_fixed_b`, `Dynamics.not_isPositiveIRScheme_of_fixed_e`.
- `\label{thm:dyn-ire-cycle-balance}`: `Dynamics.isPositiveIRScheme_iff_exists_pos_cycle_balance`, `Dynamics.IsAllowedIREndpoints.sum_signed_ireLength_sameCycle_eq_zero`.
- `\label{def:dyn-ire-duality}`: `Dynamics.dualIRScheme`.
- `\label{prop:dyn-ire-duality-props}`: `Dynamics.dualIRScheme_dualIRScheme`, `Dynamics.dualIRScheme_involutive`, `Dynamics.symm_dualIRScheme_apply`.
- `\label{prop:dyn-ire-unit-witness}`: `Dynamics.unitSwapScheme`, `Dynamics.unitSwapEndpoints`, `Dynamics.isPositiveIRE_unitSwapScheme`, `Dynamics.isPositiveIRScheme_unitSwapScheme`, `Dynamics.dualIRScheme_unitSwapScheme`, `Dynamics.not_isPositiveIRScheme_one`.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Viana & Oliveira 2016](https://doi.org/10.1017/cbo9781316422601), *Foundations of Ergodic Theory*; [Keane 1975](https://doi.org/10.1007/bf01236981), *Interval exchange transformations*; [Rauzy 1979](https://doi.org/10.4064/aa-34-4-315-328), *Échanges d'intervalles et transformations induites*; [Veech 1982](https://doi.org/10.2307/1971391), *Gauss Measures for Transformations on the Space of Interval Exchange Maps*; [Boshernitzan & Kornfeld 1995](https://doi.org/10.1017/s0143385700009652), *Interval translation mappings*


### Elementary Rauzy--Veech--Teplinsky Induction Steps and Scheme Duality

`PaperLib.Dynamics.Interval.Rearrangement.Induction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Rearrangement/Induction.lean) · 78 public theorems · 20 definitions · 715 lines

This module develops elementary induction steps of Rauzy--Veech type on interval rearrangement schemes (`Dynamics.IRScheme`), their domains (`Dynamics.IsDefinedIRStep`), target ranges (`Dynamics.IsTargetIRStep`), endpoint applicability (`Dynamics.IsApplicableIRStep`), forward and inverse step operations (`Dynamics.applyIRStep` and `Dynamics.invApplyIRStep`), the domain-to-range scheme bijection (`Dynamics.irStepEquiv`), and the time-reversing scheme duality identity conjugating each inverse step by `Dynamics.dualIRScheme`.

**Main declarations**

- `Dynamics.IRStepKind`, `Dynamics.IRStepKind.dual`, `Dynamics.instFintypeIRStepKind`, `Dynamics.card_irStepKind`, `Dynamics.IRElemStep`, `Dynamics.IRElemStep.dual`, `Dynamics.instFintypeIRElemStep`: the four elementary induction step kinds (`rb`, `re`, `lb`, `le`), elementary steps on distinct letters $\alpha \neq \beta$, and their duality involutions.
- `Dynamics.IsDefinedIRStep`, `Dynamics.IsTargetIRStep`, `Dynamics.IsApplicableIRStep`, `Dynamics.isDefinedIRStep_dual_dualIRScheme_iff`, `Dynamics.isApplicableIRStep_iff_ireLength_lt`: combinatorial domain and target predicates, endpoint applicability inequalities, and length-comparison characterization on allowed endpoints.
- `Dynamics.applyIRStep`, `Dynamics.invApplyIRStep`, `Dynamics.irStepEquiv`, `Dynamics.isTargetIRStep_applyIRStep`, `Dynamics.isDefinedIRStep_invApplyIRStep`, `Dynamics.invApplyIRStep_applyIRStep`, `Dynamics.applyIRStep_invApplyIRStep`, `Dynamics.applyIRStep_rb_ne`, `Dynamics.applyIRStep_re_ne`, `Dynamics.applyIRStep_lb_ne`, `Dynamics.applyIRStep_le_ne`: forward and inverse scheme actions, piecewise evaluation formulas, and the domain-to-target equivalence.
- `Dynamics.isDefinedIRStep_dual_iff`, `Dynamics.applyIRStep_dual_dualIRScheme_applyIRStep`, `Dynamics.invApplyIRStep_eq_dual_applyIRStep_dual`, `Dynamics.irStepEquiv_symm_eq_dual`, `Dynamics.invApplyIRStep_rb_eq_dual`, `Dynamics.invApplyIRStep_re_eq_dual`, `Dynamics.invApplyIRStep_lb_eq_dual`, `Dynamics.invApplyIRStep_le_eq_dual`: time-reversing duality between inverse steps and dual steps.
- `Dynamics.fin3ExchangeScheme`, `Dynamics.fin3ExchangeEndpoints`, `Dynamics.isPositiveIRE_fin3ExchangeScheme`, `Dynamics.isApplicableIRStep_fin3ExchangeScheme`, `Dynamics.applyIRStep_fin3ExchangeScheme_ne`, `Dynamics.isPositiveIRScheme_applyIRStep_fin3ExchangeScheme`: concrete two- and three-interval witnesses realizing both degenerate and nontrivial positivity-preserving induction steps.
- Classical Rauzy--Veech induction and interval rearrangement theory following G. Rauzy, *Acta Arith.* 34 (1979), 315--328; W. A. Veech, *Ann. of Math.* 115 (1982), 201--242; and A. Teplinsky, *Interval Rearrangement Ensembles*, *Ukrainian Math. J.* 75 (2023), 282--304 (Section 7, Proposition 3, Theorem 1). Matches (`\label{sec:dyn-ire-induction}`, `\label{def:dyn-ire-step-kinds}`, `\label{def:dyn-ire-step-domain-applicability}`, `\label{prop:dyn-ire-applicability-lengths}`, `\label{def:dyn-ire-step-action}`, `\label{thm:dyn-ire-step-bijection}`, `\label{thm:dyn-ire-step-time-reversal}`, `\label{prop:dyn-ire-step-witnesses}`).

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Viana & Oliveira 2016](https://doi.org/10.1017/cbo9781316422601), *Foundations of Ergodic Theory*; [Rauzy 1979](https://doi.org/10.4064/aa-34-4-315-328), *Échanges d'intervalles et transformations induites*; [Veech 1982](https://doi.org/10.2307/1971391), *Gauss Measures for Transformations on the Space of Interval Exchange Maps*; [Teplinsky 2023](https://doi.org/10.1007/s11253-023-02199-2), *Interval Rearrangement Ensembles*


### Interval Rearrangement Phase Spaces, Piecewise Shift Maps, and Benchmark Witnesses

`PaperLib.Dynamics.Interval.Rearrangement.PhaseSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Rearrangement/PhaseSpace.lean) · 34 public theorems · 12 definitions · 666 lines

This module develops spatial endpoint ordering along two-arc cycles, the disjoint-union phase space $\bigsqcup_{c} J_c$ (`Dynamics.IRPhaseSpace`), the partitions into beginning intervals (`Dynamics.ireBeginInterval`) and ending intervals (`Dynamics.ireEndInterval`), unique-label membership lookup, the piecewise linear shift map (`Dynamics.ireShiftMap`), its inverse (`Dynamics.ireShiftInvMap`), and concrete `Fin 2` / `Fin 3` benchmark witnesses.

**Main declarations**

- `Dynamics.strictMono_eval_cycleTopArc`, `Dynamics.strictMono_eval_cycleBotArc`, `Dynamics.cycleFirstB_lt_cycleRightE`, `Dynamics.cycleFirstB_le_and_apply_le_cycleRightE_of_mk_b`, `Dynamics.cycleFirstB_le_apply_and_le_cycleRightE_of_mk_e`: spatial monotonicity and endpoint containment along two-arc cycles under `Dynamics.IREEndpointPositive`.
- `Dynamics.ireCycleSegment`, `Dynamics.IRPhaseSpace`, `Dynamics.irPhaseSpace_ext`, `Dynamics.ireBeginInterval`, `Dynamics.ireEndInterval`, `Dynamics.pairwiseDisjoint_ireBeginInterval`, `Dynamics.iUnion_ireBeginInterval_eq_univ`, `Dynamics.existsUnique_mem_ireBeginInterval`, `Dynamics.mem_ireBeginInterval_unique`, `Dynamics.pairwiseDisjoint_ireEndInterval`, `Dynamics.iUnion_ireEndInterval_eq_univ`, `Dynamics.existsUnique_mem_ireEndInterval`, `Dynamics.mem_ireEndInterval_unique`: disjoint-union phase space, partitions, and unique-label lookup.
- `Dynamics.ireShiftMap`, `Dynamics.ireShiftInvMap`, `Dynamics.ireShiftMap_apply_of_mem_ireBeginInterval`, `Dynamics.ireShiftInvMap_apply_of_mem_ireEndInterval`, `Dynamics.ireShiftInvMap_ireShiftMap`, `Dynamics.ireShiftMap_ireShiftInvMap`, `Dynamics.bijective_ireShiftMap`, `Dynamics.ireShiftEquiv`: piecewise linear shift map, inverse, bijectivity, and bundled equivalence on `Dynamics.IRPhaseSpace`.
- `Dynamics.fin2ExchangeScheme`, `Dynamics.fin2ExchangeEndpoints`, `Dynamics.fin2ExchangeDualEndpoints`, `Dynamics.isRotationalIRScheme_fin2ExchangeScheme`: positive `Fin 2` rotational IET witness.
- `Dynamics.fin3NonPosTwoArcScheme`, `Dynamics.isTwoArcIRScheme_fin3NonPosTwoArcScheme`, `Dynamics.not_isPositiveIRScheme_fin3NonPosTwoArcScheme`: `Fin 3` two-arc non-positive sharpness witness.
- Classical interval exchange and interval rearrangement theory following M. Keane, *Math. Z.* 141 (1975), 25--31; G. Rauzy, *Acta Arith.* 34 (1979), 315--328; W. A. Veech, *Ann. of Math.* 115 (1982), 201--242; A. Teplinsky, *Ukrainian Math. J.* 75 (2023), 282--304; and A. Teplinsky, *Ukrainian Math. J.* 76 (2024), 501--521. Matches (`\label{sec:dyn-ire-phasespace}`, `\label{prop:dyn-ire-endpoint-ordering}`, `\label{def:dyn-ire-phasespace}`, `\label{thm:dyn-ire-partitions}`, `\label{thm:dyn-ire-shift-bijection}`, `\label{prop:dyn-ire-benchmarks}`).

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Viana & Oliveira 2016](https://doi.org/10.1017/cbo9781316422601), *Foundations of Ergodic Theory*; [Keane 1975](https://doi.org/10.1007/bf01236981), *Interval exchange transformations*; [Teplinsky 2023](https://doi.org/10.1007/s11253-023-02199-2), *Interval Rearrangement Ensembles*; [Rauzy 1979](https://doi.org/10.4064/aa-34-4-315-328), *Échanges d'intervalles et transformations induites*


### Two-Arc Cycles, Spatial Arc Lists, and Interval Exchange / Rotational Schemes

`PaperLib.Dynamics.Interval.Rearrangement.TwoArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Rearrangement/TwoArc.lean) · 51 public theorems · 14 definitions · 726 lines

This module develops the topological two-arc condition on cycles of an interval rearrangement scheme $\sigma$, canonical extremal endpoints of two-arc cycles, ordered spatial lists of beginning and ending labels (`Dynamics.cycleTopArc` and `Dynamics.cycleBotArc`), and interval exchange (`Dynamics.IsIETScheme`) and rotational (`Dynamics.IsRotationalIRScheme`) schemes.

**Main declarations**

- `Dynamics.IsTwoArcIRCycle`, `Dynamics.IsTwoArcIRScheme`, `Dynamics.isTwoArcIRCycle_iff_existsUnique_transition`: two-arc cycle and scheme predicates.
- `Dynamics.cycleLastB`, `Dynamics.cycleFirstB`, `Dynamics.cycleLastE`, `Dynamics.cycleRightE`, `Dynamics.cycleLastB_spec`, `Dynamics.cycleLastB_eq`, `Dynamics.cycleFirstB_spec`, `Dynamics.cycleFirstB_eq`, `Dynamics.cycleLastE_eq`, `Dynamics.cycleRightE_eq`: canonical extremal labels of a two-arc cycle and their uniqueness theorems.
- `Dynamics.cycleTopArc`, `Dynamics.cycleBotArc`, `Dynamics.cycleTopArc_ne_nil`, `Dynamics.cycleBotArc_ne_nil`, `Dynamics.nodup_cycleTopArc`, `Dynamics.nodup_cycleBotArc`, `Dynamics.cycleTopArc_getElem_zero`, `Dynamics.cycleTopArc_getElem_last`, `Dynamics.cycleBotArc_getElem_zero`, `Dynamics.cycleBotArc_getElem_last`, `Dynamics.cycleTopArc_step`, `Dynamics.cycleBotArc_step`, `Dynamics.mem_cycleTopArc_iff`, `Dynamics.mem_cycleBotArc_iff`, `Dynamics.isTwoArcIRCycle_iff_exists_arcs`: ordered spatial arcs.
- `Dynamics.IsIETScheme`, `Dynamics.IsRotationalIRScheme`, `Dynamics.isRotationalIRScheme_dual_iff`: interval exchange and rotational IRE schemes.
- `Dynamics.fin2AlternatingScheme`, `Dynamics.isPositiveIRScheme_fin2AlternatingScheme`, `Dynamics.not_isTwoArcIRScheme_fin2AlternatingScheme`, `Dynamics.isIETScheme_unitSwapScheme`, `Dynamics.not_isRotationalIRScheme_unitSwapScheme`: separating scheme witnesses.
- Classical interval exchange and interval rearrangement theory following M. Keane, *Math. Z.* 141 (1975), 25--31; G. Rauzy, *Acta Arith.* 34 (1979), 315--328; W. A. Veech, *Ann. of Math.* 115 (1982), 201--242; A. Teplinsky, *Ukrainian Math. J.* 75 (2023), 282--304; and A. Teplinsky, *Ukrainian Math. J.* 76 (2024), 501--521. Matches.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Viana & Oliveira 2016](https://doi.org/10.1017/cbo9781316422601), *Foundations of Ergodic Theory*; [Keane 1975](https://doi.org/10.1007/bf01236981), *Interval exchange transformations*; [Teplinsky 2023](https://doi.org/10.1007/s11253-023-02199-2), *Interval Rearrangement Ensembles*; [Teplinsky 2024](https://doi.org/10.1007/s11253-024-02334-7), *Rotational Interval Exchange Transformations*


### Lebesgue Nullity of Critical-Free Interval Repellers and Basin Complements

`PaperLib.Dynamics.Interval.RepellerMeasureZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/RepellerMeasureZero.lean) · 2 public theorems · 0 definitions · 598 lines

This module establishes Lebesgue measure-zero theorems for compact invariant critical-free repellers and global basin complements under smooth one-dimensional maps on $\mathbb{R}$ with negative Schwarzian derivative:

1. **Lebesgue nullity of critical-free repellers**: if $f : \mathbb{R} \to \mathbb{R}$ has negative Schwarzian on $\mathbb{R}$ and bounded displacement $|f(x) - x| \le M$, and $U \subseteq \mathbb{R}$ is a backward-invariant open basin containing all critical points of $f$ whose orbits eventually enter an open set $V$ strictly separated from $K = [a, b] \setminus U$ and from all forward critical orbits, then $\mathrm{volume}(K) = 0$.
2. **Global Lebesgue nullity of basin complements**: if $U$ is also forward-invariant, then $\mathrm{volume}(\mathbb{R} \setminus U) = 0$.

**Main declarations**

- `Dynamics.HasNegSchwarzianOn.measure_repeller_eq_zero`: Lebesgue nullity $\mathrm{volume}([a, b] \setminus U) = 0$ of compact invariant critical-free repellers.
- `Dynamics.HasNegSchwarzianOn.measure_compl_basin_eq_zero`: global Lebesgue nullity $\mathrm{volume}(U^c) = 0$ of the complement of the attracting basin.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [de Melo & van Strien 1989](https://doi.org/10.2307/1971516), *A Structure Theorem in One Dimensional Dynamics*; [Lyubich 1989](https://doi.org/10.1017/s0143385700005307), *Non-existence of wandering intervals and structure of topological attractors of one dimensional dynamical systems: 1. The case of negative Schwarzian derivative*


### Schwarzian Derivatives, Negative Schwarzian Closure, and Singer's Theorem

`PaperLib.Dynamics.Interval.Schwarzian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Schwarzian.lean) · 49 public theorems · 4 definitions · 853 lines

Flags: 1 formalization caveat

This module develops the totalized Schwarzian derivative over nontrivially normed fields, bridges its complex specialization to `TauCeti.schwarzian`, proves the $C^3$ cocycle chain rule, Möbius vanishing and postcomposition invariance, and composition/iterate closure of negative and nonpositive Schwarzian predicates on $\mathbb{R}$, establishes Singer's derivative minimum principle, branch fixed-point bounds, and attracting periodic basin obstruction on compact intervals, and exhibits quadratic negative-Schwarzian families and a positive-Schwarzian cubic sharpness witness.

**Main declarations**

- `Dynamics.schwarzian`, `Dynamics.schwarzian_def`, `Dynamics.schwarzian_of_deriv_eq_zero`, `Dynamics.schwarzian_congr_nhds`, `Dynamics.schwarzian_eq_common_denom`: totalized Schwarzian derivative over a nontrivially normed field, critical vanishing, germ congruence, and common denominator formula.
- `Dynamics.HasNegSchwarzianOn`, `Dynamics.HasNonposSchwarzianOn`: $C^3$ negative and nonpositive Schwarzian predicates on subsets of $\mathbb{R}$, with monotonicity, composition, and iterate closure.
- `Dynamics.schwarzian_complex_eq`, `Dynamics.schwarzian_comp`, `Dynamics.schwarzian_moebius`, `Dynamics.schwarzian_moebius_comp`: complex bridge to `TauCeti.schwarzian`, $C^3$ cocycle chain rule, and Möbius invariance on $\mathbb{R}$.
- `Dynamics.HasNegSchwarzianOn.not_isLocalMin_abs_deriv`, `Dynamics.HasNegSchwarzianOn.min_abs_deriv_lt`, `Dynamics.HasNegSchwarzianOn.ncard_fixedPoints_inter_Icc_le_three`, `Dynamics.HasNegSchwarzianOn.ncard_fixedPoints_inter_Icc_le_one`, `Dynamics.HasNegSchwarzianOn.exists_critical_pt_of_periodic_attracting`: Singer's derivative minimum principle, branch fixed-point bounds, and attracting periodic point obstruction.
- `Dynamics.schwarzian_quadratic`, `Dynamics.hasNegSchwarzianOn_quadratic`, `Dynamics.cubicPosSchwarzianWitness`, `Dynamics.exists_hasNegSchwarzianOn_univ`, `Dynamics.exists_not_hasNegSchwarzianOn_Icc`, `Dynamics.exists_not_hasNonposSchwarzianOn_Icc`: quadratic negative-Schwarzian family, positive Schwarzian cubic sharpness witness, and non-vacuity/non-tautology witnesses.

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Singer 1978](https://doi.org/10.1137/0135020), *Stable Orbits and Bifurcation of Maps of the Interval*; [de Melo & van Strien 1988](https://doi.org/10.1090/s0273-0979-1988-15633-9), *One-dimensional dynamics: The Schwarzian derivative and beyond*


### Sharkovskii Order Extensions, Coppel's Theorem, and Dyadic Cascades

`PaperLib.Dynamics.Interval.Sharkovskii.Coppel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Sharkovskii/Coppel.lean) · 19 public theorems · 0 definitions · 660 lines

Arithmetic extensions of the Sharkovskii order and foundational one-dimensional periodic-orbit forcing on densely ordered conditionally complete linear orders equipped with the order topology under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `Dynamics.dyadicValuation`, `Dynamics.oddPart`, `Dynamics.SharkovskiiLe`, `Dynamics.SharkovskiiLt`, and `Dynamics.SharkovskiiPos` from `PaperLib.Dynamics.IntervalMap.Sharkovskii`:

1. **Sharkovskii order laws and iterate minimal periods**: doubling formulas for `Dynamics.dyadicValuation` and `Dynamics.oddPart` (`PaperLib.Dynamics.dyadicValuation_two_mul`, `PaperLib.Dynamics.oddPart_two_mul`), comparisons on odd integers and powers of two (`PaperLib.Dynamics.sharkovskiiLe_iff_le_of_odd`, `PaperLib.Dynamics.sharkovskiiLe_two_pow_iff`, `PaperLib.Dynamics.sharkovskiiLt_two_pow_of_one_lt_oddPart`), doubling invariance (`PaperLib.Dynamics.sharkovskiiLe_two_mul_iff`), iterate minimal-period reduction (`PaperLib.Dynamics.mem_periodicPts_iterate_and_minimalPeriod`), and even-period dyadic descent (`PaperLib.Dynamics.minimalPeriod_eq_of_minimalPeriod_iterate_two_pow`).
2. **Coppel's theorem and power-of-two cascades**: equivalence of absence of non-fixed periodic points, absence of period-$2$ points (`PaperLib.Dynamics.fixedPoints_sq_inter_Icc_eq_iff_forall_minimalPeriod_ne_two`), and step-two monotonicity (`PaperLib.Dynamics.periodicPts_inter_Icc_eq_fixedPoints_iff_fixedPoints_sq`, `PaperLib.Dynamics.fixedPoints_sq_inter_Icc_eq_iff_step`, `PaperLib.Dynamics.periodicPts_inter_Icc_eq_fixedPoints_iff_step`, `PaperLib.Dynamics.coppel_tfae`), together with the divisibility and order forms of the power-of-two Sharkovskii cascade (`PaperLib.Dynamics.exists_minimalPeriod_two_pow_of_dvd`, `PaperLib.Dynamics.exists_minimalPeriod_of_sharkovskiiLe_two_pow`).
3. **Turbulent triples, period-three forcing, and dyadic $2^j \cdot 3$ cascades**: realization of every minimal period $n \ge 1$ from a turbulent triple (`PaperLib.Dynamics.exists_minimalPeriod_of_turbulent_triple`) or a point of minimal period $3$ (`PaperLib.Dynamics.exists_minimalPeriod_of_minimalPeriod_eq_three`), and the dyadic $2^j \cdot 3$ cascades (`PaperLib.Dynamics.exists_minimalPeriod_two_pow_mul_odd_of_two_pow_mul_three`, `PaperLib.Dynamics.exists_minimalPeriod_of_minimalPeriod_two_pow_mul_three`).

**Main results**

- `PaperLib.Dynamics.dyadicValuation_two_mul`, `PaperLib.Dynamics.oddPart_two_mul`, `PaperLib.Dynamics.sharkovskiiLe_iff_le_of_odd`, `PaperLib.Dynamics.sharkovskiiLe_two_pow_iff`, `PaperLib.Dynamics.sharkovskiiLt_two_pow_of_one_lt_oddPart`, `PaperLib.Dynamics.sharkovskiiLe_two_mul_iff`
- `PaperLib.Dynamics.mem_periodicPts_iterate_and_minimalPeriod`, `PaperLib.Dynamics.minimalPeriod_eq_of_minimalPeriod_iterate_two_pow`
- `PaperLib.Dynamics.fixedPoints_sq_inter_Icc_eq_iff_forall_minimalPeriod_ne_two`, `PaperLib.Dynamics.periodicPts_inter_Icc_eq_fixedPoints_iff_fixedPoints_sq`, `PaperLib.Dynamics.fixedPoints_sq_inter_Icc_eq_iff_step`, `PaperLib.Dynamics.periodicPts_inter_Icc_eq_fixedPoints_iff_step`, `PaperLib.Dynamics.coppel_tfae`, `PaperLib.Dynamics.exists_minimalPeriod_two_pow_of_dvd`, `PaperLib.Dynamics.exists_minimalPeriod_of_sharkovskiiLe_two_pow`
- `PaperLib.Dynamics.exists_minimalPeriod_of_turbulent_triple`, `PaperLib.Dynamics.exists_minimalPeriod_of_minimalPeriod_eq_three`, `PaperLib.Dynamics.exists_minimalPeriod_two_pow_mul_odd_of_two_pow_mul_three`, `PaperLib.Dynamics.exists_minimalPeriod_of_minimalPeriod_two_pow_mul_three`

**Literature-linked results**

- *theorem, exact match* — Proves Sharkovskii order doubling invariance, tier comparisons, and iterate minimal-period descent identities. (8 declarations; Sharkovsky 1995; Block & Coppel 1992; Alsedà, Llibre & Misiurewicz 2000)
- *theorem, exact match* — Proves Coppel's periodic-point characterization and the power-of-two Sharkovskii cascade. (7 declarations; Coppel 1955; Block & Coppel 1992; Sharkovsky 1995)
- *theorem, exact match* — Proves turbulent-triple periodic forcing, the Li–Yorke period-three forcing theorem, and the dyadic 2^j * 3 Sharkovskii cascades. (4 declarations; Li & Yorke 1975; Sharkovsky 1995; Block & Coppel 1992)

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Alsedà, Llibre & Misiurewicz 2000](https://doi.org/10.1142/4205), *Combinatorial Dynamics and Entropy in Dimension One*; [Sharkovsky 1995](https://doi.org/10.1142/s0218127495000934), *Coexistence of Cycles of a Continuous Map of the Line into Itself*; [Coppel 1955](https://doi.org/10.1017/s030500410002990x), *The solution of equations by iteration*; [Li & Yorke 1975](https://doi.org/10.2307/2318254), *Period Three Implies Chaos*


### Full Sharkovsky's Theorem via Štefan Odd-Cycle Realization

`PaperLib.Dynamics.Interval.Sharkovskii.FullForcing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Sharkovskii/FullForcing.lean) · 8 public theorems · 7 definitions · 1,250 lines

Complete topological realization of Sharkovsky's periodic-orbit hierarchy on densely ordered conditionally complete linear orders equipped with the order topology, extending `PaperLib.Dynamics.Interval.Sharkovskii.Coppel` and `PaperLib.Dynamics.Interval.Sharkovskii.StefanCycle`:

1. **Minimal-odd-period Štefan cycle theorem**: if a continuous self-map $f$ of $[a, b]$ ($a \le b$) admits a point of minimal odd period $2r + 1 \ge 3$ ($r \ge 1$) that is minimal among all odd periods $\ge 3$ realized in $[a, b]$, then either $f$ or its order-dual map on $\alpha^{\mathrm{op}}$ admits a Štefan cycle (`Dynamics.IsStefanCycle`) of period $2r + 1$ inside $[a, b]$ (`Dynamics.exists_isStefanCycle_or_dual_of_minimal_odd_period`).
2. **Odd-period Sharkovskii forcing**: every continuous self-map of $[a, b]$ ($a \le b$) admitting a point of odd minimal period $m \ge 3$ in $[a, b]$ realizes every minimal period $n \ge 1$ with $m \preceq_S n$ (`Dynamics.exists_minimalPeriod_of_sharkovskiiLe_of_odd`).
3. **Full Sharkovsky's theorem**: if $a \le b$, $f$ is continuous on $[a, b]$, $f([a, b]) \subseteq [a, b]$, $x_0 \in [a, b]$ has minimal period $m \ge 1$ under $f$, and $m \preceq_S n$ ($n \ge 1$), then there exists $y \in [a, b]$ of minimal period $n$ under $f$ (`Dynamics.exists_minimalPeriod_of_sharkovskiiLe_of_continuousOn`), with unit-interval specialization (`Dynamics.exists_minimalPeriod_of_sharkovskiiLe_unitInterval`).
4. **Sharpness and `[Nontrivial]` witnesses**: full minimal-period spectrum $\{n \mid n \ge 1\}$ of the tent map on $[0, 1]$, sharpness of `Dynamics.periodFourSharpnessMap` at level $4$, a generic `[Nontrivial]` sharpness witness at level $1$, and a discontinuous self-map of $[0, 1]$ with minimal period $3$ and no fixed points.

**Main declarations**

- `Dynamics.exists_isStefanCycle_or_dual_of_minimal_odd_period`
- `Dynamics.exists_minimalPeriod_of_sharkovskiiLe_of_odd`
- `Dynamics.exists_minimalPeriod_of_sharkovskiiLe_of_continuousOn`
- `Dynamics.exists_minimalPeriod_of_sharkovskiiLe_unitInterval`
- `Dynamics.exists_minimalPeriod_tentMap_unitInterval`
- `Dynamics.periodFourSharpnessMap_sharpness`
- `Dynamics.exists_const_sharpness_of_nontrivial`
- `Dynamics.exists_discontinuous_minimalPeriod_three_and_not_one`

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Alsedà, Llibre & Misiurewicz 2000](https://doi.org/10.1142/4205), *Combinatorial Dynamics and Entropy in Dimension One*; [Ruette 2017](https://doi.org/10.1090/ulect/067), *Chaos on the Interval*; [Sharkovsky 1995](https://doi.org/10.1142/s0218127495000934), *Coexistence of Cycles of a Continuous Map of the Line into Itself*; [Štefan 1977](https://doi.org/10.1007/bf01614086), *A theorem of Šarkovskii on the existence of periodic orbits of continuous endomorphisms of the real line*


### Štefan Odd-Cycle Forcing and Sharkovskii Sharpness Realizations

`PaperLib.Dynamics.Interval.Sharkovskii.StefanCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/Sharkovskii/StefanCycle.lean) · 19 public theorems · 5 definitions · 715 lines

Štefan odd-cycle periodic-orbit forcing on densely ordered conditionally complete linear orders equipped with the order topology, together with concrete real-interval sharpness realizations for the Sharkovskii hierarchy, building on `PaperLib.Dynamics.Interval.Sharkovskii.Coppel`:

1. **Štefan cycles and odd-cycle forcing**: the predicate `Dynamics.IsStefanCycle` encoding the canonical alternating orbit order $z_{2r} < z_{2r-2} < \dots < z_2 < z_0 < z_1 < z_3 < \dots < z_{2r-1}$ of an odd period $2r + 1$ ($r \ge 1$), and Štefan's forcing theorem (`Dynamics.IsStefanCycle.exists_minimalPeriod_of_sharkovskiiLe`), realizing every minimal period $n \ge 1$ with $2r + 1 \preceq_S n$ inside $[z_{2r}, z_{2r-1}]$ via interval covering cycles.
2. **Sharpness realizations and `[Nontrivial]` witnesses**: explicit continuous real-interval maps realizing exact minimal-period sets $\{1\}$ (`Dynamics.minimalPeriodSet_sq_Icc_zero_one`), $\{1, 2\}$ (`Dynamics.minimalPeriodSet_one_sub_Icc_zero_one`), and $\{1, 2, 4\}$ (`Dynamics.periodFourSharpnessMap`, `Dynamics.minimalPeriodSet_periodFourSharpnessMap_Icc_zero_three`), together with positive and negative witnesses for `Dynamics.IsStefanCycle` on $\mathbb{R}$.

**Main declarations**

- `Dynamics.IsStefanCycle`, `Dynamics.IsStefanCycle.exists_minimalPeriod_of_sharkovskiiLe`
- `Dynamics.minimalPeriodSet_sq_Icc_zero_one`, `Dynamics.minimalPeriodSet_one_sub_Icc_zero_one`
- `Dynamics.periodFourSharpnessMap`, `Dynamics.continuous_periodFourSharpnessMap`, `Dynamics.image_periodFourSharpnessMap_Icc_zero_three`, `Dynamics.minimalPeriodSet_periodFourSharpnessMap_Icc_zero_three`
- `Dynamics.exists_isStefanCycle_real`, `Dynamics.exists_not_isStefanCycle_real`

**Sources**: [Block & Coppel 1992](https://doi.org/10.1007/bfb0084762), *Dynamics in One Dimension*; [Alsedà, Llibre & Misiurewicz 2000](https://doi.org/10.1142/4205), *Combinatorial Dynamics and Entropy in Dimension One*; [Štefan 1977](https://doi.org/10.1007/bf01614086), *A theorem of Šarkovskii on the existence of periodic orbits of continuous endomorphisms of the real line*; [Sharkovsky 1995](https://doi.org/10.1142/s0218127495000934), *Coexistence of Cycles of a Continuous Map of the Line into Itself*


### Canonical Unimodal Models: Dyadic Exactness, Topological Entropy, and Arcsine Measure

`PaperLib.Dynamics.Interval.UnimodalMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/UnimodalMap.lean) · 58 public theorems · 7 definitions · 992 lines

Dynamical, ergodic, and entropy profile of the full symmetric tent map $T(x) = 1 - |2x - 1|$ (`Dynamics.tentMap`) and the logistic family $L_\mu(x) = \mu x(1 - x)$ (`Dynamics.logisticMap`, `Dynamics.fullLogisticMap`) on $[0, 1]$, building on `PaperLib.Dynamics.IntervalMap.TentLogistic` and bridging $T$ to $L_4$ via the Ulam–von Neumann order-preserving homeomorphism `Dynamics.ulamHomeomorphIcc` ($h(x) = \sin^2(\pi x / 2)$) and the arcsine invariant probability measure $\mu_{\mathrm{arc}} = h_*(\lambda|_{[0, 1]})$ (`Dynamics.arcsineMeasure`).

**Main declarations**

- `Dynamics.tentMapIcc`, `Dynamics.tentMap_iterate_dyadic`, `Dynamics.lapNumber_tentMap_iterate`, `Dynamics.lapGrowthRate_tentMap`
- `Dynamics.exists_tentMap_iterate_image_eq_Icc`, `Dynamics.isTopologicallyMixing_tentMapIcc`, `Dynamics.ncard_fixedPoints_tentMap_iterate_inter_Icc`, `Dynamics.closure_periodicPts_tentMap_inter_Icc`, `Dynamics.isLiYorkeChaoticOn_tentMap`, `Dynamics.measurePreserving_tentMap_restrict_Icc`, `Dynamics.coverEntropy_le_log_of_lipschitz_Icc`, `Dynamics.coverEntropy_tentMap_Icc`
- `Dynamics.logisticFourIcc`, `Dynamics.mapsTo_logisticMap_Icc_iff`, `Dynamics.hasNegSchwarzianOn_logisticMap`, `Dynamics.deriv_logisticMap_eq_zero_iff`
- `Dynamics.ulamInvMap`, `Dynamics.ulamOrderIsoIcc`, `Dynamics.ulamHomeomorphIcc`, `Dynamics.semiconj_ulamHomeomorphIcc`, `Dynamics.arcsineMeasure`
- `Dynamics.exists_logisticFour_iterate_image_eq_Icc`, `Dynamics.isTopologicallyMixing_logisticFourIcc`, `Dynamics.ncard_fixedPoints_logisticFour_iterate_inter_Icc`, `Dynamics.closure_periodicPts_logisticFour_inter_Icc`, `Dynamics.isLiYorkeChaoticOn_logisticFour`, `Dynamics.coverEntropy_logisticFour_Icc`, `Dynamics.instIsProbabilityMeasureArcsineMeasure`, `Dynamics.arcsineMeasure_Icc`, `Dynamics.measurePreserving_logisticFour_arcsineMeasure`

**Sources**: [de Melo & van Strien 1993](https://doi.org/10.1007/978-3-642-78043-1), *One-Dimensional Dynamics*; [Devaney 2018](https://doi.org/10.4324/9780429502309), *An Introduction to Chaotic Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Ulam & von Neumann 1947](https://openalex.org/W1528589873), *On Combination of Stochastic and Deterministic Processes*


### Vellekoop--Berglund Theorem: Transitivity Implies Devaney Chaos on Real Intervals

`PaperLib.Dynamics.Interval.VellekoopBerglund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Interval/VellekoopBerglund.lean) · 11 public theorems · 0 definitions · 1,418 lines

This module establishes the Vellekoop--Berglund theorem (*Amer. Math. Monthly* **101**(4), 1994, 353--355): on any nondegenerate real interval $I \subseteq \mathbb{R}$, a continuous topologically transitive self-map $f : I \to I$ automatically has dense periodic points and sensitive dependence on initial conditions, and therefore is Devaney chaotic if and only if it is continuous and topologically transitive.

**Main declarations**

- `Dynamics.isTopologicallyTransitive_iff_exists_pos_of_noIsolatedPoints`: equivalence between `n : ℕ` and `1 ≤ n` hitting times in `Dynamics.IsTopologicallyTransitive` on Hausdorff spaces without isolated points (`[PerfectSpace X]`).
- `Dynamics.isTopologicallyTransitive_iff_isPointTransitive_of_noIsolatedPoints`: equivalence between topological transitivity and existence of a dense orbit on second-countable Baire $T_1$ spaces without isolated points.
- `Dynamics.dense_periodicPts_of_isTopologicallyTransitive_interval`: density of periodic points for any continuous topologically transitive self-map of a nondegenerate real interval.
- `Dynamics.hasSensitiveDependence_of_isTopologicallyTransitive_interval`: sensitive dependence on initial conditions for any continuous topologically transitive self-map of a nondegenerate real interval.
- `Dynamics.isMetricDevaneyChaotic_iff_isTopologicallyTransitive_interval`, `Dynamics.isMetricDevaneyChaotic_iff_isTopologicallyTransitive_Icc`, `Dynamics.isMetricDevaneyChaoticOn_iff_isTopologicallyTransitive_interval`: the Vellekoop--Berglund characterization of Devaney chaos on arbitrary nondegenerate intervals and closed intervals $[a, b]$ ($a < b$).
- `Dynamics.isTopologicallyTransitive_tentMapIcc`, `Dynamics.not_isTopologicallyTransitive_id_unitIcc`, `Dynamics.not_isMetricDevaneyChaotic_id_unitIcc`, `Dynamics.exists_noninterval_transitive_not_chaotic`: positive and sharpness witnesses.

**Sources**: [Ruette 2017](https://doi.org/10.1090/ulect/067), *Chaos on the Interval*; [Devaney 2018](https://doi.org/10.4324/9780429502309), *An Introduction to Chaotic Dynamical Systems*; [Vellekoop & Berglund 1994](https://doi.org/10.1080/00029890.1994.11996955), *On Intervals, Transitivity = Chaos*; [Banks, Brooks, Cairns et al. 1992](https://doi.org/10.1080/00029890.1992.11995856), *On Devaney's Definition of Chaos*


