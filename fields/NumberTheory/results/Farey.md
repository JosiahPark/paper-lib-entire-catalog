# Farey

Area `PaperLib.NumberTheory.Farey` of DeepMind's PaperLib: 17 modules, 876 public theorems, 75 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoxAsymptotics` | 36 | Quantitative Box Discrepancy and Subinterval Asymptotics for Farey Neighbors |
| `ClosestApproximation` | 61 | Closest Farey Approximation and Mediant Gap Bounds |
| `ContinuedFractionEquidistribution` | 8 | Farey–Gauss Equidistribution Bridge and Characteristic-Function Limits |
| `ContinuedFractionStats` | 9 | Continued-Fraction Tail Bounds and Orbit Cutoffs on Farey Sequences |
| `CylinderDiscrepancy` | 32 | Continued-Fraction Cylinder Counts and Total-Variation Discrepancy on Farey Sequences |
| `Discrepancy` | 39 | Consecutive-Denominator Identities, Franel–Möbius Discrepancy, and Uniform Equidistribution |
| `Dissection` | 56 | The Farey Mediant Dissection of the Unit Interval and Sharp Rational Approximation |
| `DyadicSubdivision` | 134 | Dyadic--Farey Subdivisions and Piecewise-Affine Transitions |
| `Equidistribution` | 15 | Equidistribution of Consecutive Farey Denominator Pairs |
| `Mediant` | 63 | Rational Mediants, Unimodular Adjacency, and Denominator Minimality |
| `ModularHyperbola` | 33 | Modular Hyperbola Boxes and Kloosterman Box Discrepancy |
| `MoebiusDilation` | 39 | Quotient and Dilation Möbius Inversion and Coprime Floor Triangles |
| `NeighborMeasure` | 110 | Farey Consecutive-Denominator Pairs and Neighbor Empirical Measures |
| `Neighbors` | 81 | Consecutive Farey Fractions, Neighbor Identities, and Telescoping Sums |
| `Sequence` | 77 | Classical Farey Sequences, Totient Cardinality, Quadratic Bounds, and Endpoints |
| `Subinterval` | 56 | Subinterval Farey Counting Functions and Quadratic Lower Bounds |
| `TotientAsymptotics` | 27 | Farey Triangle Measure and Weighted Euler-Totient Asymptotics |

### Quantitative Box Discrepancy and Subinterval Asymptotics for Farey Neighbors

`PaperLib.NumberTheory.Farey.BoxAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/BoxAsymptotics.lean) · 36 public theorems · 3 definitions · 1,092 lines

This module establishes the Boca--Cobeli--Zaharescu (2000) quantitative box-counting discrepancy and subinterval counting asymptotics for normalized consecutive Farey denominator pairs $\varpi_Q(r) = (q(r) / Q, q(\sigma_Q(r)) / Q)$ over arbitrary subintervals $[\alpha, \beta], [\alpha, \beta) \subseteq [0, 1]$:

- **Box-counting finsets and cardinalities**: `Rat.fareyNeighborBoxFinset` and `Rat.fareyNeighborBoxCard` counting fractions $r \in \mathcal{F}_{[0, 1)}(Q; I)$ with $\varpi_Q(r) \in R$, with membership, monotonicity, unit-square, and measure-bridge APIs;
- **Tonelli evaluation on half-open rectangles**: `MeasureTheory.fareyTriangleMeasure_real_Ioc_prod_Ioc` and `MeasureTheory.fareyTriangleMeasure_Ioc_prod_Ioc` identifying $m((u_1, v_1] \times (u_2, v_2])$ with $2 \int_{u_1}^{v_1} \max(0, \min(1, v_2) - \max(1 - t, u_2))\,dt$;
- **Quantitative BCZ box discrepancy**: $q$-fiber bijection to `Int.hyperbolaBoxFinset`, combined with the sharp logarithmic modular hyperbola discrepancy (`Int.abs_hyperbolaBoxCard_neg_one_sub_le_log`) and summed divisor-moment bound (`Nat.sum_Icc_card_divisors_sq_mul_sqrt_mul_log_add_one_sq_le_mul_sqrt`), giving `Rat.abs_fareyNeighborBoxCard_sub_le` with error $O(Q^{3/2} (\log Q + 1)^6)$;
- **Sub-box and subinterval counting limits**: `Rat.tendsto_fareyNeighborBoxCard_div_sq`, `Rat.tendsto_fareySubintervalCount_Icc_div_sq`, `Rat.tendsto_fareyClosedSubintervalCount_Icc_div_sq`, `Rat.tendsto_fareySubintervalCount_Ico_div_sq`, and `Rat.tendsto_fareyClosedSubintervalCount_Ico_div_sq`.

**Main declarations**

- `Rat.fareyNeighborBoxFinset`, `Rat.fareyNeighborBoxCard`
- `MeasureTheory.fareyNeighborMeasure_real_eq_fareyNeighborBoxCard_div`, `MeasureTheory.fareyTriangleMeasure_real_Ioc_prod_Ioc`, `MeasureTheory.fareyTriangleMeasure_Ioc_prod_Ioc`
- `Rat.abs_fareyNeighborBoxCard_sub_le`, `Rat.tendsto_fareyNeighborBoxCard_div_sq`
- `Rat.tendsto_fareySubintervalCount_Icc_div_sq`, `Rat.tendsto_fareyClosedSubintervalCount_Icc_div_sq`, `Rat.tendsto_fareySubintervalCount_Ico_div_sq`, `Rat.tendsto_fareyClosedSubintervalCount_Ico_div_sq`

**Literature-linked results**

- *theorem, exact match* — Formula for the Farey triangle measure evaluated on rectangular boxes in [0, 1]^2. (7 declarations; Augustin, Boca, Cobeli & Zaharescu 2001; Tenenbaum 2015)
- *theorem, exact match* — Box counts of normalized consecutive Farey denominator pairs, error estimates via modular hyperbolas, and subinterval density limits. (29 declarations; Augustin, Boca, Cobeli & Zaharescu 2001; Estermann 1961; Tenenbaum 2015)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Estermann 1961](https://doi.org/10.1112/s0025579300002187), *On Kloosterman's sum*


### Closest Farey Approximation and Mediant Gap Bounds

`PaperLib.NumberTheory.Farey.ClosestApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/ClosestApproximation.lean) · 61 public theorems · 4 definitions · 752 lines

Flags: 1 formalization caveat

This module constructs the canonical closest order-`n` Farey rational approximation `Rat.fareyApprox n α` of any real number `α : ℝ` (together with its reduced numerator `Rat.fareyApproxNum n α` and denominator `Rat.fareyApproxDen n α`), extending the consecutive Farey neighbor and mediant API of `PaperLib.NumberTheory.Farey.{Sequence,Mediant,Neighbors}` (which already exports `Rat.lt_mediant` and `Rat.mediant_lt`):

- **Strict Farey mediant gap estimates**: for consecutive Farey neighbors `r < r'` of order `n`, exact rational and real formulas `(mediant r r' : ℝ) - r = 1 / (r.den * (r.den + r'.den))` and `(r' : ℝ) - mediant r r' = 1 / (r'.den * (r.den + r'.den))`, together with the sharp upper bounds `≤ 1 / (r.den * (n + 1))` and `≤ 1 / (r'.den * (n + 1))` and the strict inequalities `< 1 / (r.den * n)` and `< 1 / (r'.den * n)`.
- **Unique Farey bracketing on `[0, 1)`**: `Rat.fareyBracket n x` picks the largest element of `Rat.fareyHalfOpenFinset n` not exceeding `x`, giving the unique `r ∈ fareyHalfOpenFinset n` such that `(r : ℝ) ≤ x < (fareySucc n r : ℝ)` whenever `1 ≤ n` and `x ∈ [0, 1)`.
- **Closest Farey approximation**: decomposing `α = ⌊α⌋ + Int.fract α`, `Rat.fareyApprox n α` returns `⌊α⌋` when `n = 0`, and otherwise returns `⌊α⌋ + r` when `Int.fract α` lies strictly below `mediant r (fareySucc n r)` and `⌊α⌋ + fareySucc n r` otherwise, where `r = fareyBracket n (Int.fract α)`.
- **Algebraic, arithmetic, and Diophantine properties**: reducedness and denominator bounds `1 ≤ fareyApproxDen n α ≤ max 1 n` (and `≤ n` for `1 ≤ n`), integer translation equivariance `fareyApprox n (α + k) = fareyApprox n α + k`, exact reproduction of Farey fractions and all rationals of denominator at most `n`, and the Dirichlet-type approximation inequalities `|α - fareyApprox n α| ≤ 1 / (fareyApproxDen n α * (n + 1)) < 1 / (fareyApproxDen n α * n)` and `|fareyApproxDen n α * α - fareyApproxNum n α| ≤ 1 / (n + 1) < 1 / n`.
- **Concrete witnesses**: explicit evaluations at orders `n = 2` and `n = 3`, including a mediant tie-breaking sharpness witness attaining equality at `1 / (n + 1)`.

**Main declarations**

- `Rat.IsConsecutiveFarey.mediant_sub_left`, `Rat.IsConsecutiveFarey.right_sub_mediant`, `Rat.IsConsecutiveFarey.mediant_sub_left_real`, `Rat.IsConsecutiveFarey.right_sub_mediant_real`, `Rat.IsConsecutiveFarey.mediant_sub_left_le_inv_den_mul_add_one`, `Rat.IsConsecutiveFarey.right_sub_mediant_le_inv_den_mul_add_one`, `Rat.IsConsecutiveFarey.mediant_sub_left_lt_inv_den_mul`, `Rat.IsConsecutiveFarey.right_sub_mediant_lt_inv_den_mul`: exact mediant gap identities and sharp/strict upper bounds for consecutive Farey fractions.
- `Rat.fareyBracket`, `Rat.existsUnique_mem_fareyHalfOpenFinset_le_lt_fareySucc`: unique left Farey bracket of `x ∈ [0, 1)`.
- `Rat.fareyApprox`, `Rat.fareyApproxNum`, `Rat.fareyApproxDen`: closest Farey rational approximant and its reduced numerator and denominator.
- `Rat.fareyApprox_add_intCast`, `Rat.fareyApproxNum_add_intCast`, `Rat.fareyApproxDen_add_intCast`: integer-shift equivariance.
- `Rat.fareyApprox_eq_of_fract_mem_fareyFinset`, `Rat.fareyApprox_of_mem_fareyFinset`, `Rat.fareyApprox_ratCast_of_den_le`: exact reproduction of Farey and bounded-denominator rationals.
- `Rat.abs_sub_fareyApprox_le`, `Rat.abs_sub_fareyApprox_lt`, `Rat.abs_fareyApproxDen_mul_sub_fareyApproxNum_le`, `Rat.abs_fareyApproxDen_mul_sub_fareyApproxNum_lt`: sharp and strict approximation bounds.

**Literature-linked results**

- *theorem, exact match* — Left Farey bracket map locating the consecutive Farey interval containing a real number in [0, 1). (9 declarations; Augustin, Boca, Cobeli & Zaharescu 2001; Hall 1970)
- *theorem, exact match* — Mediant error estimates and closest Farey rational approximations satisfying |q*x - p| &lt;= 1/(Q+1) and &lt; 1/q. (52 declarations; Hardy & Wright 2008; Khinchin 1963)

**Sources**: [Rockett & Szüsz 1992](https://doi.org/10.1142/1725), *Continued Fractions*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Hall 1970](https://doi.org/10.1112/jlms/s2-2.1.139), *A Note on Farey Series*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*


### Farey–Gauss Equidistribution Bridge and Characteristic-Function Limits

`PaperLib.NumberTheory.Farey.ContinuedFractionEquidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/ContinuedFractionEquidistribution.lean) · 8 public theorems · 1 definitions · 1,270 lines

This module establishes the asymptotic equidistribution bridge between Farey sequences $\mathcal{F}_Q = \mathrm{Rat.fareyFinset}\,Q$ and Lebesgue integrals on $[0, 1]$ for:

1. Bounded functions `H : ℝ → ℂ` that are continuous on every level-`k` open continued-fraction cylinder (`Rat.tendsto_sum_fareyFinset_div_integral_of_piecewiseContinuous`);
2. Continuous functions on `[0, 1]` and bounded continuous functions on `(0, 1]` (`Rat.tendsto_sum_fareyFinset_div_integral_of_continuousOn`, `Rat.tendsto_sum_fareyFinset_div_integral_of_continuousOn_Ioc`);
3. Functions of the first `k` partial quotients `(a_1(x), …, a_k(x))` and the `k`-th Gauss-map iterate `T^k(x)` (`Rat.tendsto_sum_fareyFinset_prefixDigits_tail_div_integral`, `Rat.tendsto_sum_fareyFinset_prefixDigits_div_integral`);
4. Joint functions of the Gauss-map orbit `(x, Tx, …, T^{k-1} x)` (`[BD1, Thm 3.1]` joint distribution of `[1/Tx, 1/x]`, etc.) and their characteristic functions (`Rat.tendsto_sum_fareyFinset_gaussMap_tuple_div_integral`, `Rat.tendsto_charFun_fareyFinset_prefixDigits_tail`).

**Public declarations** (extracted from source; the module docstring lists none)

`tendsto_sum_fareyFinset_div_integral_of_piecewiseContinuous`, `tendsto_sum_fareyFinset_div_integral_of_continuousOn`, `tendsto_sum_fareyFinset_div_integral_of_continuousOn_Ioc`, `tendsto_sum_fareyFinset_prefixDigits_tail_div_integral`, `tendsto_sum_fareyFinset_prefixDigits_div_integral`, `tendsto_sum_fareyFinset_gaussMap_tuple_div_integral`, `tendsto_charFun_fareyFinset_prefixDigits_tail`

**Literature-linked results**

- *theorem, exact match* — Weyl open-interval equidistribution and convergence of Farey averages over continued-fraction cylinders and prefix-digit tuples. (8 declarations; Rockett & Szüsz 1992; Jones, Thron & Waadeland 1982; Augustin, Boca, Cobeli & Zaharescu 2001)

**Sources**: [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Rockett & Szüsz 1992](https://doi.org/10.1142/1725), *Continued Fractions*; [Jones, Thron & Waadeland 1982](https://doi.org/10.1007/bfb0093301), *Analytic Theory of Continued Fractions*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*


### Continued-Fraction Tail Bounds and Orbit Cutoffs on Farey Sequences

`PaperLib.NumberTheory.Farey.ContinuedFractionStats` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/ContinuedFractionStats.lean) · 9 public theorems · 0 definitions · 1,218 lines

This module builds on `PaperLib.NumberTheory.Farey.CylinderDiscrepancy` to establish:

1. **Deterministic Gauss-orbit and digit cutoffs** (`Rat.gaussMap_iterate_eq_zero_of_den_le`, `Rat.cfDigit_eq_zero_of_den_le`, `Rat.gaussMap_iterate_eq_zero_of_mem_openCylinder`);
2. **Single-step and all-tail large-digit bounds on cylinders**, truncated partial-quotient sum bounds, logarithmic denominator concentration (`log q / log Q → 1`), and total Gauss-orbit length bounds (`Rat.card_farey_openCylinder_filter_cfDigit_ge_le`, `Rat.card_farey_openCylinder_filter_exists_cfDigit_ge_le`, `Rat.sum_farey_openCylinder_min_cfDigit_le`, `Rat.tendsto_card_fareyFinset_filter_den_le_rpow_div`, `Rat.tendsto_card_fareyFinset_filter_abs_log_den_div_sub_ge`, `Rat.sum_fareyFinset_gaussMap_orbit_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`gaussMap_iterate_eq_zero_of_den_le`, `cfDigit_eq_zero_of_den_le`, `gaussMap_iterate_eq_zero_of_mem_openCylinder`, `card_farey_openCylinder_filter_cfDigit_ge_le`, `card_farey_openCylinder_filter_exists_cfDigit_ge_le`, `sum_farey_openCylinder_min_cfDigit_le`, `tendsto_card_fareyFinset_filter_den_le_rpow_div`, `tendsto_card_fareyFinset_filter_abs_log_den_div_sub_ge`, `sum_fareyFinset_gaussMap_orbit_le`

**Literature-linked results**

- *theorem, close match* — Vanishing of late Gauss-map iterates on Farey fractions, large-digit cylinder bounds, and logarithmic denominator statistics. (9 declarations; Rockett & Szüsz 1992; Jones, Thron & Waadeland 1982; Augustin, Boca, Cobeli & Zaharescu 2001)

**Sources**: [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Rockett & Szüsz 1992](https://doi.org/10.1142/1725), *Continued Fractions*; [Jones, Thron & Waadeland 1982](https://doi.org/10.1007/bfb0093301), *Analytic Theory of Continued Fractions*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*


### Continued-Fraction Cylinder Counts and Total-Variation Discrepancy on Farey Sequences

`PaperLib.NumberTheory.Farey.CylinderDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/CylinderDiscrepancy.lean) · 32 public theorems · 4 definitions · 1,084 lines

This module develops reverse-Möbius parameterization of continued-fraction cylinders inside the order-$Q$ Farey sequence $\mathcal{F}_Q = \mathrm{Rat.fareyFinset}\,Q$, Möbius-inversion asymptotics for coprime linear triangles $C(A, B, Q)$, and quantitative single-cylinder and disjoint-family total-variation cylinder discrepancy bounds.

**Main declarations**

- `Rat.latticeTriangle`, `Rat.coprimeTriangle`, `Rat.cylinderMobiusRat`, `Rat.fareyCylinderCard`
- `Rat.cylinderMobiusRat_num_den`, `Rat.cylinderMobiusRat_den`, `Rat.gaussMap_iterate_cylinderMobiusRat`, `Rat.cfDigit_add_cylinderMobiusRat`, `Rat.mem_fareyFinset_inter_openCylinder_iff`, `Rat.fareyCylinderCard_eq_card_coprimeTriangle`
- `Rat.abs_card_coprimeTriangle_sub_le`, `Rat.abs_fareyCylinderCard_div_sub_volume_le`, `Rat.sum_abs_fareyCylinderCard_div_sub_volume_le`, `Rat.tendsto_fareyCylinderCard_div`

**Literature-linked results**

- *theorem, exact match* — Coprime lattice-point counting inside right triangles and quadratic upper/lower bounds on Farey cardinality. (16 declarations; Tenenbaum 2015; Augustin, Boca, Cobeli & Zaharescu 2001)
- *theorem, exact match* — Mobius matrix parametrizations of Gauss open cylinders and effective discrepancy bounds for Farey cylinder counts. (16 declarations; Khinchin 1963; Jones, Thron & Waadeland 1982)

**Sources**: [Rockett & Szüsz 1992](https://doi.org/10.1142/1725), *Continued Fractions*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Jones, Thron & Waadeland 1982](https://doi.org/10.1007/bfb0093301), *Analytic Theory of Continued Fractions*


### Consecutive-Denominator Identities, Franel–Möbius Discrepancy, and Uniform Equidistribution

`PaperLib.NumberTheory.Farey.Discrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/Discrepancy.lean) · 39 public theorems · 2 definitions · 618 lines

This module combines the consecutive-pair projection bijections and unimodular gap formulas of `PaperLib.NumberTheory.Farey.Mediant` and `PaperLib.NumberTheory.Farey.Neighbors` with the coprime floor-triangle Möbius inversion and fractional-part bounds of `PaperLib.NumberTheory.Farey.MoebiusDilation` to establish three main pillars of the analytic theory of Farey sequences $\mathcal{F}_N$:

- **Hall–Mikolás consecutive-denominator sum identities**: exact evaluation of $\sum_{(p, q) \in \mathcal{P}_N} f(p_{\mathrm{den}})$, $\sum_{(p, q) \in \mathcal{P}_N} f(q_{\mathrm{den}})$, and $\sum_{(p, q) \in \mathcal{P}_N} (f(p_{\mathrm{den}}) + f(q_{\mathrm{den}})) = 2 \sum_{q=1}^N \varphi(q) f(q)$ in any additive commutative monoid, together with the rational identities $\sum_{(p, q) \in \mathcal{P}_N} \frac{1}{p_{\mathrm{den}} q_{\mathrm{den}}} = 1$ (for $1 \le N$), $\sum_{(p, q) \in \mathcal{P}_N} (\frac{1}{p_{\mathrm{den}}} + \frac{1}{q_{\mathrm{den}}}) = 2 \sum_{q=1}^N \frac{\varphi(q)}{q}$, and $\sum_{(p, q) \in \mathcal{P}_N} (p_{\mathrm{den}} + q_{\mathrm{den}}) = 2 \sum_{q=1}^N q \varphi(q)$.
- **Empirical Farey counting function and discrepancy**: `Rat.fareyCount` ($A_N(x) = \#\{r \in \mathcal{F}_N : 0 < r \le x\}$) and `Rat.fareyDiscrepancy` ($D_N(x) = A_N(x) - x A_N(1)$), with boundary values, monotonicity, totient summatory formulas, and concrete evaluations at order $N = 3$.
- **Franel–Möbius fractional-part formula and uniform Weyl equidistribution**: identification $A_N(x) = |\mathcal{T}_N^*(x)|$ for $x \le 1$, quotient and Möbius floor-sum identities, the Franel–Möbius representation $D_N(x) = -\sum_{d=1}^N \mu(d) \sum_{m=1}^{\lfloor N / d \rfloor} \{m x\}$ on $[0, 1]$, uniform harmonic ($N H_N$) and logarithmic ($N (\log N + 1)$) discrepancy bounds, uniform convergence $A_N(x) / A_N(1) \to x$ on $[0, 1]$, and Weyl equidistribution $\#\{r \in \mathcal{F}_N : a \le r \le b\} / |\mathcal{F}_N| \to b - a$ for every subinterval $[a, b] \subseteq [0, 1]$.

**Main declarations**

- `Rat.sum_fareyConsecutivePairs_fst_den`, `Rat.sum_fareyConsecutivePairs_snd_den`, `Rat.sum_fareyConsecutivePairs_add_den`, `Rat.sum_fareyConsecutivePairs_add_den_mul`: general additive-monoid and semiring consecutive-denominator sum identities over `Rat.fareyConsecutivePairs N`.
- `Rat.sum_fareyConsecutivePairs_inv_mul_den`, `Rat.sum_fareyConsecutivePairs_inv_den_add_inv_den`, `Rat.sum_fareyConsecutivePairs_den_add_den`, `Rat.sum_fareyConsecutivePairs_cast_den_add_den`: rational and natural specializations of the Hall–Mikolás consecutive-denominator identities.
- `Rat.fareyCount`, `Rat.fareyCount_one`, `Rat.fareyCount_one_add_one`, `Rat.fareyDiscrepancy`: empirical Farey counting function $A_N(x)$ and discrepancy $D_N(x)$ with complete boundary, monotonicity, totient, and concrete witness APIs.
- `Rat.fareyCount_eq_card_coprimeFloorPairs`, `Rat.sum_Icc_fareyCount_div`, `Rat.intCast_fareyCount_eq_sum_moebius`, `Rat.fareyDiscrepancy_eq_neg_sum_moebius_fract`: coprime floor-triangle bridge and Franel–Möbius fractional-part discrepancy formula.
- `Rat.abs_fareyDiscrepancy_le_harmonic`, `Rat.abs_fareyDiscrepancy_le_log`: uniform harmonic and logarithmic discrepancy bounds on $[0, 1]$.
- `Rat.tendstoUniformlyOn_fareyCount_div`, `Rat.tendsto_fareyCount_div`, `Rat.card_fareyFinset_filter_Icc_add_fareyCount`, `Rat.tendsto_card_fareyFinset_filter_Icc_div`: uniform empirical distribution convergence on $[0, 1]$ and Weyl subinterval equidistribution.

**Literature-linked results**

- *theorem, exact match* — Sum identities and linear bounds for consecutive Farey denominators and reciprocal denominator products. (8 declarations; Hall 1970; Augustin, Boca, Cobeli & Zaharescu 2001)
- *theorem, exact match* — Farey discrepancy R_Q(x), Mobius fractional-part expansion, O(Q log Q) bound, and uniform equidistribution on [0, 1]. (31 declarations; Tenenbaum 2015; Apostol 1976)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hall 1970](https://doi.org/10.1112/jlms/s2-2.1.139), *A Note on Farey Series*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### The Farey Mediant Dissection of the Unit Interval and Sharp Rational Approximation

`PaperLib.NumberTheory.Farey.Dissection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/Dissection.lean) · 56 public theorems · 5 definitions · 745 lines

Flags: 1 formalization caveat

This module formalizes the Farey mediant dissection of `[0, 1]` attached to the Farey finite set `Rat.fareyFinset N` and derives Dirichlet's sharp rational approximation theorem constructively from sub-arc radius bounds:

- **Farey predecessors, mediant cutpoints, and arcs**: `Rat.fareyPred N r` selects the greatest element of `Rat.fareyFinset N` strictly below `r` (defaulting to `0` when empty), complementing `Rat.fareySucc` from `PaperLib.NumberTheory.Farey.Neighbors`, `Rat.fareyLeftCut N r` and `Rat.fareyRightCut N r` form the clamped mediant cutpoints in `ℚ`, and `Rat.fareyArc N r` forms the closed real interval `[fareyLeftCut N r, fareyRightCut N r] ⊆ ℝ`, with reflection symmetries under `r ↦ 1 - r` on `Rat.fareyFinset N` and concrete witnesses at order `N = 3`.
- **Boundary cutpoints and sharp sub-arc radius bounds**: explicit evaluations at `r = 0` and `r = 1` for `1 ≤ N`, consecutive-pair membership `(fareyPred N r, r) ∈ fareyConsecutivePairs N` and `(r, fareySucc N r) ∈ fareyConsecutivePairs N`, exact rational one-sided widths `1 / (r.den * ((fareyPred N r).den + r.den))` and `1 / (r.den * (r.den + (fareySucc N r).den))`, sharp two-sided bounds between `1 / (r.den * (r.den + N))` and `1 / (r.den * (N + 1))`, and the uniform radius estimate `|x - r| ≤ 1 / (r.den * (N + 1))` on `Rat.fareyArc N r`.
- **Exhaustive covering, interior disjointness, and Bochner integral partition**: for `1 ≤ N`, the closed Farey arcs cover `Set.Icc (0 : ℝ) 1`, satisfy `fareyRightCut N r ≤ fareyLeftCut N r'` for `r < r'` in `fareyFinset N` with equality iff `IsConsecutiveFarey N r r'`, have pairwise disjoint open interiors, have lengths summing to `1`, and partition Bochner interval integrals `∫ x in (0 : ℝ)..1, f x ∂μ` into sums over `r ∈ fareyFinset N`.
- **Dirichlet's sharp rational approximation via Farey dissection**: unit-interval Farey approximation on `[0, 1]`, integer-part shift witnesses `r₀ + ⌊x⌋` for arbitrary `x : ℝ`, and the sharp global approximation `|x - r| ≤ 1 / (r.den * (N + 1)) < 1 / r.den ^ 2` with `r.den ≤ N` (constructively recovering and sharpening `Real.exists_rat_abs_sub_le_and_den_le`).

**Main declarations**

- `Rat.fareyPred`, `Rat.fareyLeftCut`, `Rat.fareyRightCut`, `Rat.fareyArc`: Farey predecessors, rational mediant cutpoints, and closed real Farey arcs.
- `Rat.fareyPred_one_sub`, `Rat.fareySucc_one_sub`, `Rat.fareyLeftCut_one_sub`, `Rat.fareyRightCut_one_sub`: reflection identities under `r ↦ 1 - r` on `Rat.fareyFinset N`.
- `Rat.fareyRightCut_zero_right`, `Rat.fareyPred_one_right`, `Rat.fareyLeftCut_one_right`: boundary predecessors and cutpoints at `0` and `1`.
- `Rat.isConsecutiveFarey_fareyPred`, `Rat.sub_fareyLeftCut_eq`, `Rat.le_sub_fareyLeftCut`, `Rat.sub_fareyLeftCut_le`, `Rat.fareySucc_mem_fareyConsecutivePairs`, `Rat.fareyRightCut_sub_eq`, `Rat.le_fareyRightCut_sub`, `Rat.fareyRightCut_sub_le`, `Rat.abs_sub_le_of_mem_fareyArc`: consecutive adjacency, exact one-sided widths, and sharp two-sided and uniform radius bounds.
- `Rat.biUnion_fareyArc`, `Rat.fareyRightCut_le_fareyLeftCut`, `Rat.fareyRightCut_eq_fareyLeftCut_iff`, `Rat.pairwiseDisjoint_Ioo_fareyCut`, `Rat.pairwiseDisjoint_interior_fareyArc`, `Rat.sum_fareyRightCut_sub_fareyLeftCut`, `Rat.intervalIntegral_zero_one_eq_sum_fareyCut`, `Rat.intervalIntegral_volume_zero_one_eq_sum_fareyCut`: unit-interval covering, cutpoint ordering and adjacency equality criterion, interior disjointness, length sum, and Bochner integral decomposition.
- `Rat.exists_mem_fareyFinset_abs_sub_le`, `Rat.exists_mem_fareyFinset_add_floor_abs_sub_le`, `Rat.exists_rat_den_le_and_abs_sub_le_and_lt_one_div_den_sq`: Dirichlet's sharp rational approximation on `[0, 1]` and on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Farey predecessor map, mediant cutpoints, pairwise disjoint open Farey arcs covering [0, 1], and arc length estimates. (51 declarations; Davenport 1980; Montgomery & Vaughan 2006)
- *theorem, exact match* — Decomposition of [0, 1] interval integrals across Farey arcs and rational Diophantine approximation bounds. (5 declarations; Hardy & Wright 2008; Davenport 1980)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Dyadic--Farey Subdivisions and Piecewise-Affine Transitions

`PaperLib.NumberTheory.Farey.DyadicSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/DyadicSubdivision.lean) · 134 public theorems · 19 definitions · 969 lines

Flags: 1 formalization caveat

This module formalizes standard binary dyadic intervals on $\mathbb{N} \times \mathbb{N}$, unit reduced integer pairs and canonical rational pairs on $\mathbb{Z} \times \mathbb{Z}$, standard Farey intervals generated by recursive mediant subdivision from $((0, 1), (1, 1))$, unique orientation-preserving affine transition maps between standard dyadic intervals, and the intertwining correspondence between dyadic binary halving and Farey mediant insertion.

**Main declarations**

- **Euclidean midpoint**: `Rat.dyadicMidpoint`.
- **Standard dyadic intervals and binary halving**: `Nat.dyadicLeft`, `Nat.dyadicRight`, `Nat.dyadicLength`, `Nat.dyadicIcc`, `Nat.dyadicLeftHalf`, `Nat.dyadicRightHalf`, `Nat.dyadicRight_sub_dyadicLeft`, `Nat.dyadicLeft_lt_dyadicRight`, `Nat.dyadicIcc_dyadicLeftHalf_union_dyadicRightHalf`.
- **Rational valuation, canonical pairs, and unit reduced pairs**: `Int.pairToRat`, `Rat.reducedPair`, `Int.IsUnitReducedPair`, `Int.isUnitReducedPair_reducedPair_iff`, `Int.pairToRat_sub_pairToRat_of_areFareyNeighbors`, `Int.pairToRat_lt_of_areFareyNeighbors`, `Int.exists_isUnitReducedPair`, `Int.exists_not_isUnitReducedPair`.
- **Standard Farey intervals and level-$k$ subdivision**: `Int.IsStandardFareyInterval`, `Int.unitFareyInterval`, `Int.fareyLeftSubinterval`, `Int.fareyRightSubinterval`, `Int.fareyIntervalAt`, `Int.IsStandardFareyInterval.mediant_isUnitReducedPair`, `Int.IsStandardFareyInterval.leftSubinterval`, `Int.IsStandardFareyInterval.rightSubinterval`, `Int.isStandardFareyInterval_fareyIntervalAt`, `Int.exists_isStandardFareyInterval`, `Int.exists_not_isStandardFareyInterval`.
- **Dyadic affine transitions and Farey--dyadic tree correspondence**: `Nat.dyadicTransitionSlope`, `Nat.dyadicTransitionShift`, `Nat.dyadicTransitionMap`, `Nat.dyadicTransitionMap_dyadicLeft`, `Nat.dyadicTransitionMap_dyadicRight`, `Nat.eq_dyadicTransitionSlope_of_affine_endpoints`, `Nat.eq_dyadicTransitionShift_of_affine_endpoints`, `Nat.dyadicToFareyInterval`, `Nat.dyadicToFareyInterval_dyadicLeftHalf`, `Nat.dyadicToFareyInterval_dyadicRightHalf`.

**Literature-linked results**

- *theorem, exact match* — Unit reduced pairs, standard Farey intervals, mediant tree subdivision, and neighbor determinant identities. (69 declarations; Hardy & Wright 2008; Jones, Thron & Waadeland 1982)
- *theorem, exact match* — Dyadic midpoints, dyadic interval endpoints, affine transition maps, and tree isomorphism into standard Farey intervals. (65 declarations; Khinchin 1963; Jones, Thron & Waadeland 1982)

**Sources**: [Rockett & Szüsz 1992](https://doi.org/10.1142/1725), *Continued Fractions*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Jones, Thron & Waadeland 1982](https://doi.org/10.1007/bfb0093301), *Analytic Theory of Continued Fractions*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*


### Equidistribution of Consecutive Farey Denominator Pairs

`PaperLib.NumberTheory.Farey.Equidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/Equidistribution.lean) · 15 public theorems · 0 definitions · 372 lines

This module establishes the unconditional Boca--Cobeli--Zaharescu (2000) weak-$*$ equidistribution theorem for normalized consecutive Farey denominator pairs $\varpi_Q(r) = (q(r) / Q, q(\sigma_Q(r)) / Q)$ restricted to arbitrary closed subintervals $[\alpha, \beta] \subseteq [0, 1]$ with $\alpha < \beta$:

- **Weak-$*$ convergence in `ProbabilityMeasure (ℝ × ℝ)`**: `MeasureTheory.ProbabilityMeasure.tendsto_fareyNeighbor_Icc` and `MeasureTheory.ProbabilityMeasure.tendsto_fareyClosedNeighbor_Icc` showing that both the half-open and closed empirical neighbor probability measures converge weakly to `MeasureTheory.ProbabilityMeasure.fareyTriangle`;
- **Continuous and `ContinuousOn (closure fareyTriangle)` integral convergence**: `MeasureTheory.tendsto_integral_fareyNeighborMeasure_Icc_bcf`, `MeasureTheory.tendsto_integral_fareyClosedNeighborMeasure_Icc_bcf`, `MeasureTheory.isCompact_closure_fareyTriangle`, `MeasureTheory.integrable_fareyTriangleMeasure_of_continuousOn`, `MeasureTheory.integral_fareyTriangleMeasure`, `MeasureTheory.tendsto_integral_fareyNeighborMeasure_Icc_of_continuousOn`, `MeasureTheory.tendsto_integral_fareyClosedNeighborMeasure_Icc_of_continuousOn`, `MeasureTheory.tendsto_integral_fareyNeighborMeasure_Icc_of_continuous`, and `MeasureTheory.tendsto_integral_fareyClosedNeighborMeasure_Icc_of_continuous`;
- **Portmanteau continuity-set convergence**: `MeasureTheory.tendsto_fareyNeighborMeasure_Icc_of_null_frontier`, `MeasureTheory.tendsto_fareyNeighborMeasure_real_Icc_of_null_frontier`, `MeasureTheory.tendsto_fareyClosedNeighborMeasure_Icc_of_null_frontier`, and `MeasureTheory.tendsto_fareyClosedNeighborMeasure_real_Icc_of_null_frontier`.

**Main declarations**

- `MeasureTheory.ProbabilityMeasure.tendsto_fareyNeighbor_Icc`, `MeasureTheory.ProbabilityMeasure.tendsto_fareyClosedNeighbor_Icc`
- `MeasureTheory.isCompact_closure_fareyTriangle`, `MeasureTheory.integrable_fareyTriangleMeasure_of_continuousOn`, `MeasureTheory.integral_fareyTriangleMeasure`
- `MeasureTheory.tendsto_integral_fareyNeighborMeasure_Icc_bcf`, `MeasureTheory.tendsto_integral_fareyClosedNeighborMeasure_Icc_bcf`, `MeasureTheory.tendsto_integral_fareyNeighborMeasure_Icc_of_continuousOn`, `MeasureTheory.tendsto_integral_fareyClosedNeighborMeasure_Icc_of_continuousOn`, `MeasureTheory.tendsto_integral_fareyNeighborMeasure_Icc_of_continuous`, `MeasureTheory.tendsto_integral_fareyClosedNeighborMeasure_Icc_of_continuous`
- `MeasureTheory.tendsto_fareyNeighborMeasure_Icc_of_null_frontier`, `MeasureTheory.tendsto_fareyNeighborMeasure_real_Icc_of_null_frontier`, `MeasureTheory.tendsto_fareyClosedNeighborMeasure_Icc_of_null_frontier`, `MeasureTheory.tendsto_fareyClosedNeighborMeasure_real_Icc_of_null_frontier`

**Literature-linked results**

- *theorem, exact match* — Weak-* convergence of empirical consecutive Farey denominator probability measures, continuous integrals, and Portmanteau continuity sets. (15 declarations; Augustin, Boca, Cobeli & Zaharescu 2001; Boca, Cobeli & Zaharescu 2001; Montgomery & Vaughan 2006)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1515/crll.2001.049), *A conjecture of R. R. Hall on Farey points*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Rational Mediants, Unimodular Adjacency, and Denominator Minimality

`PaperLib.NumberTheory.Farey.Mediant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/Mediant.lean) · 63 public theorems · 4 definitions · 689 lines

This module develops the arithmetic and geometric theory of Farey adjacency and rational mediants on reduced rational numbers $\mathbb{Q}$, bridging the canonical reduced-pair formalism of `PaperLib.NumberTheory.Farey.DyadicSubdivision` (and `PaperLib.NumberTheory.Sieve.Basic`) with positive-bottom-row matrices in $\mathrm{SL}_2(\mathbb{Z})$, Euclidean Ford circle tangency from `PaperLib.NumberTheory.Modular.FordCircle`, and Cauchy--Haros denominator minimality:

- **Reduced-fraction reconstruction and injectivity**: `Rat.reducedPair_injective`, `Rat.num_div_eq_of_isCoprime`, and `Rat.den_div_eq_of_isCoprime` complement `Rat.reducedPair` from `PaperLib.NumberTheory.Farey.DyadicSubdivision`.
- **Rational Farey adjacency and symmetries**: `Rat.AreFareyNeighbors p q` characterizes unimodular determinant $q.\mathrm{num} \cdot p.\mathrm{den} - p.\mathrm{num} \cdot q.\mathrm{den} = 1$, proving strict ordering $p < q$, exact gap $q - p = 1 / (p.\mathrm{den} \cdot q.\mathrm{den})$, invariance under integer shifts, negation, reflection $x \mapsto 1 - x$, and positive inversion, together with concrete positive and negative witnesses.
- **Rational mediants and three-term neighbor identity**: `Rat.mediant p q` forms $(p.\mathrm{num} + q.\mathrm{num}) / (p.\mathrm{den} + q.\mathrm{den})$, establishing strict interleaving $p < \mathrm{mediant}(p, q) < q$ for $p < q$, coprimality and exact numerator and denominator formulas for Farey neighbors, sub-interval neighbor preservation, and the three-term identity showing that any $r$ with `AreFareyNeighbors p r` and `AreFareyNeighbors r q` satisfies $r = \mathrm{mediant}(p, q)$.
- **$\mathrm{SL}_2(\mathbb{Z})$ bijection and Ford circle tangency bridge**: `Rat.areFareyNeighborsEquivPosSL2Z` establishes the explicit equivalence between Farey neighbor pairs in $\mathbb{Q} \times \mathbb{Q}$ and matrices $\gamma \in \mathrm{SL}_2(\mathbb{Z})$ with $\gamma_{1, 0} > 0$ and $\gamma_{1, 1} > 0$, while `Rat.nonempty_sphere_fordCenter_inter_iff` characterizes tangency of distinct Euclidean Ford circles via unordered Farey adjacency.
- **Cauchy--Haros mediant denominator minimality**: unimodular barycentric expansion of any $r \in \mathbb{Q}$ relative to a Farey neighbor pair $(p, q)$, positivity of the barycentric integer coordinates for $p < r < q$, the sharp lower bound $p.\mathrm{den} + q.\mathrm{den} \le r.\mathrm{den}$, and uniqueness $r.\mathrm{den} = p.\mathrm{den} + q.\mathrm{den} \iff r = \mathrm{mediant}(p, q)$.

**Main declarations**

- `Rat.reducedPair_injective`, `Rat.num_div_eq_of_isCoprime`, `Rat.den_div_eq_of_isCoprime`: injectivity of `Rat.reducedPair` and reduced-quotient numerator/denominator recovery.
- `Rat.AreFareyNeighbors`, `Rat.areFareyNeighbors_iff_int`, `Rat.AreFareyNeighbors.lt`, `Rat.AreFareyNeighbors.sub_eq`, `Rat.areFareyNeighbors_add_intCast_iff`, `Rat.areFareyNeighbors_neg_iff`, `Rat.areFareyNeighbors_one_sub_iff`, `Rat.AreFareyNeighbors.inv`: rational Farey adjacency, interval width, and modular symmetries.
- `Rat.mediant`, `Rat.lt_mediant`, `Rat.mediant_lt`, `Rat.AreFareyNeighbors.num_mediant`, `Rat.AreFareyNeighbors.den_mediant`, `Rat.AreFareyNeighbors.left_mediant`, `Rat.AreFareyNeighbors.mediant_right`, `Rat.AreFareyNeighbors.eq_mediant_of_right`, `Rat.AreFareyNeighbors.exists_pos_mul_of_right`: rational mediant, reducedness for Farey neighbors, and three-term Farey neighbor identity.
- `Rat.AreFareyNeighbors.toSL2Z`, `Rat.areFareyNeighbors_of_sl2z`, `Rat.areFareyNeighborsEquivPosSL2Z`, `Rat.nonempty_sphere_fordCenter_inter_iff`: bijection with positive-bottom-row $\mathrm{SL}_2(\mathbb{Z})$ matrices and Ford circle tangency equivalence.
- `Rat.AreFareyNeighbors.num_eq_barycentric`, `Rat.AreFareyNeighbors.den_eq_barycentric`, `Rat.between_iff_pos_barycentric`, `Rat.AreFareyNeighbors.add_den_le_of_between`, `Rat.AreFareyNeighbors.den_eq_add_den_iff_eq_mediant`: Cauchy--Haros denominator minimality and mediant uniqueness on Farey intervals.

**Literature-linked results**

- *theorem, exact match* — Bijection between consecutive Farey pairs and positive SL2Z matrices together with Ford-sphere tangency equivalence. (13 declarations; Rockett & Szüsz 1992; Jones, Thron & Waadeland 1982)
- *theorem, exact match* — Farey-neighbor unimodularity, mediant denominator bounds, intermediate uniqueness, and barycentric interval coordinates. (50 declarations; Hardy & Wright 2008; Rockett & Szüsz 1992)

**Sources**: [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Rockett & Szüsz 1992](https://doi.org/10.1142/1725), *Continued Fractions*; [Jones, Thron & Waadeland 1982](https://doi.org/10.1007/bfb0093301), *Analytic Theory of Continued Fractions*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Modular Hyperbola Boxes and Kloosterman Box Discrepancy

`PaperLib.NumberTheory.Farey.ModularHyperbola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/ModularHyperbola.lean) · 33 public theorems · 3 definitions · 1,182 lines

This module formalizes rectangular lattice point counts on modular hyperbolas $x y \equiv c \pmod q$ and establishes the unconditional power-saving modular hyperbola box discrepancy estimate via Estermann's composite Kloosterman bound (`Int.norm_kloostermanSum_le_card_divisors` from `PaperLib.NumberTheory.Kloosterman.CompositeBound`), following:

- **Modular hyperbola boxes and cardinality**: `Int.hyperbolaBoxFinset` and `Int.hyperbolaBoxCard` counting $(x, y) \in \mathbb{Z}^2$ with $\lceil \alpha_1 \rceil \le x$, $x \le \lfloor \beta_1 \rfloor$, $\lceil \alpha_2 \rceil \le y \le \lfloor \beta_2 \rfloor$, and $x y \equiv c \pmod q$, together with empty-interval criteria and concrete witnesses modulo $5$.
- **Fourier orthogonality expansion**: `Int.hyperbolaBoxCard_eq_sum_kloostermanSum`, expressing `Int.hyperbolaBoxCard` for $q \ge 1$ and $\gcd(c, q) = 1$ via geometric exponential sums and `Int.kloostermanSum (-a) (-b * c) q` (without requiring $\alpha_j \le \beta_j$).
- **Interval lattice-point and exponential-cap estimates**: `Int.abs_card_Icc_ceil_floor_sub_le`, `Int.card_Icc_ceil_floor_le_add_one`, the shifted cap bound `Real.expSumCap_add_le`, the interval geometric-sum bridges `CircleMethod.norm_sum_Icc_ceil_floor_stdExp_le` and `CircleMethod.norm_sum_Icc_ceil_floor_stdExp_div_le`, and the divisor-grouped reciprocal cap bounds `Real.sum_Icc_expSumCap_div_le` and `Real.sum_filter_dvd_expSumCap_add_one_le`.
- **Conditional and unconditional box discrepancy bounds**: explicit logarithmic discrepancy bounds `Int.abs_hyperbolaBoxCard_sub_le_log_of_kloosterman_bound`, `Int.abs_hyperbolaBoxCard_sub_le_log`, and `Int.abs_hyperbolaBoxCard_neg_one_sub_le_log` ($\le 42\,\tau(q)^2 \sqrt{q}\,(\log q + 1)^2$), explicit power-saving constant `Real.hyperbolaDiscrepancyConst` (positive for $\varepsilon > 0$), conditional variants `Int.abs_hyperbolaBoxCard_sub_le_of_kloosterman_bound` and `Int.abs_hyperbolaBoxCard_neg_one_sub_le_of_kloosterman_bound`, unconditional power-saving theorems `Int.abs_hyperbolaBoxCard_sub_le` and `Int.abs_hyperbolaBoxCard_neg_one_sub_le` proving $|H_q(c; \alpha_1, \beta_1, \alpha_2, \beta_2) - \frac{\varphi(q)}{q^2} (\beta_1 - \alpha_1)(\beta_2 - \alpha_2)| \le C(\varepsilon)\, q^{1/2 + \varepsilon}$, and the summed divisor-moment estimates `Nat.sum_Icc_card_divisors_sq_mul_sqrt_mul_log_add_one_sq_le` and `Nat.sum_Icc_card_divisors_sq_mul_sqrt_mul_log_add_one_sq_le_mul_sqrt` ($\sum_{q=1}^Q \tau(q)^2 \sqrt{q}\,(\log q + 1)^2 \le Q^{3/2}(\log Q + 1)^6$).

**Main declarations**

- `Int.hyperbolaBoxFinset`, `Int.hyperbolaBoxCard`
- `Int.hyperbolaBoxCard_eq_sum_kloostermanSum`
- `Int.abs_card_Icc_ceil_floor_sub_le`, `Int.card_Icc_ceil_floor_le_add_one`
- `Real.expSumCap_add_le`, `CircleMethod.norm_sum_Icc_ceil_floor_stdExp_le`, `CircleMethod.norm_sum_Icc_ceil_floor_stdExp_div_le`
- `Real.sum_Icc_expSumCap_div_le`, `Real.sum_filter_dvd_expSumCap_add_one_le`
- `Real.hyperbolaDiscrepancyConst`, `Real.hyperbolaDiscrepancyConst_pos`
- `Int.abs_hyperbolaBoxCard_sub_le_log_of_kloosterman_bound`, `Int.abs_hyperbolaBoxCard_sub_le_log`, `Int.abs_hyperbolaBoxCard_neg_one_sub_le_log`, `Int.abs_hyperbolaBoxCard_sub_le_of_kloosterman_bound`, `Int.abs_hyperbolaBoxCard_neg_one_sub_le_of_kloosterman_bound`, `Int.abs_hyperbolaBoxCard_sub_le`, `Int.abs_hyperbolaBoxCard_neg_one_sub_le`
- `Nat.sum_Icc_card_divisors_sq_mul_sqrt_mul_log_add_one_sq_le_mul_sqrt`, `Nat.sum_Icc_card_divisors_sq_mul_sqrt_mul_log_add_one_sq_le`

**Literature-linked results**

- *theorem, exact match* — Fourier expansion of modular hyperbola box counts into Kloosterman sums and q^(1/2 + eps) Estermann discrepancy bounds. (10 declarations; Kloosterman 1926; Estermann 1961)
- *theorem, exact match* — Modular hyperbola boxes, geometric exponential-sum caps over intervals, and divisor-moment sum estimates. (23 declarations; Tenenbaum 2015; Davenport 1980)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Kloosterman 1926](https://doi.org/10.1007/bf02564120), *On the representation of numbers in the form ax2+by2+cz2+dt2*; [Estermann 1961](https://doi.org/10.1112/s0025579300002187), *On Kloosterman's sum*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Quotient and Dilation Möbius Inversion and Coprime Floor Triangles

`PaperLib.NumberTheory.Farey.MoebiusDilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/MoebiusDilation.lean) · 39 public theorems · 2 definitions · 685 lines

This module develops Möbius inversion for integer-quotient transforms $G(n) = \sum_{d=1}^n F(\lfloor n / d \rfloor)$ and real-dilation transforms $G(x) = \sum_{m=1}^{\lfloor x \rfloor} F(x / m)$ with values in an arbitrary additive commutative group, constructs the integer lattice floor triangle $\mathcal{T}_N(x) = \{(a, q) \in \mathbb{N}^2 : 1 \le q \le N,\; 1 \le a \le \lfloor q x \rfloor\}$ and its coprime Farey subtriangle $\mathcal{T}_N^*(x)$ of reduced pairs $\gcd(a, q) = 1$, proves greatest-common-divisor stratification and Möbius inversion for scale-invariant weights on $\mathcal{T}_N(x)$, and establishes the exact fractional-part discrepancy formula and uniform harmonic and logarithmic discrepancy bounds for $|\mathcal{T}_N^*(x)| - x |\mathcal{T}_N^*(1)|$.

**Main declarations**

- `ArithmeticFunction.eq_sum_Icc_moebius_smul_div`, `ArithmeticFunction.eq_sum_Icc_div_of_moebius`, `ArithmeticFunction.sum_Icc_div_eq_iff_moebius`, `ArithmeticFunction.sum_Icc_div_eq_iff_moebius_of_zero`, `ArithmeticFunction.sum_Icc_div_eq_iff_moebius_mul`: Möbius inversion for integer-quotient sums over `{1, …, n}` in additive commutative groups and rings, together with the zero-anchored all-`ℕ` equivalence.
- `ArithmeticFunction.eq_sum_Icc_floor_moebius_smul_div`, `ArithmeticFunction.eq_sum_Icc_floor_div_of_moebius`, `ArithmeticFunction.sum_Icc_floor_div_eq_iff_moebius`, `ArithmeticFunction.sum_Icc_floor_div_eq_iff_moebius_mul`: Möbius inversion for real-dilation sums over `{1, …, ⌊x⌋₊}` for `1 ≤ x`.
- `ArithmeticFunction.sum_Icc_moebius_mul_div_eq_one`, `ArithmeticFunction.sum_Icc_floor_moebius_mul_floor_div_eq_one`: the Meissel–Möbius identities $\sum_{d=1}^N \mu(d) \lfloor N / d \rfloor = 1$ for $1 \le N$ and $\sum_{m=1}^{\lfloor x \rfloor} \mu(m) \lfloor x / m \rfloor = 1$ for $1 \le x$.
- `Nat.floorPairs`, `Nat.coprimeFloorPairs`: the lattice floor triangle $\mathcal{T}_N(x)$ and its coprime Farey subtriangle $\mathcal{T}_N^*(x)$, with membership, monotonicity, cardinality, and concrete separation APIs.
- `Nat.sum_floorPairs_eq_sum_Icc_coprimeFloorPairs`, `Nat.sum_coprimeFloorPairs_eq_sum_moebius_floorPairs`: greatest-common-divisor stratification and Möbius inversion for scale-invariant weights $w(d a, d q) = w(a, q)$.
- `Nat.sum_Icc_card_coprimeFloorPairs`, `Nat.intCast_card_coprimeFloorPairs`, `Nat.card_coprimeFloorPairs_one`: cardinality specializations and totient sum evaluation at $x = 1$.
- `Nat.card_coprimeFloorPairs_sub_mul_one`, `Nat.abs_card_coprimeFloorPairs_sub_mul_one_le_harmonic`, `Nat.abs_card_coprimeFloorPairs_sub_mul_one_le_log`: exact fractional-part discrepancy identity and uniform bounds $N H_N$ and $N (\log N + 1)$ for $x \ge 0$.

**Literature-linked results**

- *theorem, exact match* — Finite-range Mobius inversion formulas for summatory dilations of arithmetic functions and floor-scaled transforms. (13 declarations; Apostol 1976; Montgomery & Vaughan 2006)
- *theorem, exact match* — Lattice pairs bounded by floor hyperbolas, coprime sifting via Mobius function, and asymptotic error bounds. (26 declarations; Tenenbaum 2015; Apostol 1976)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Farey Consecutive-Denominator Pairs and Neighbor Empirical Measures

`PaperLib.NumberTheory.Farey.NeighborMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/NeighborMeasure.lean) · 110 public theorems · 5 definitions · 1,301 lines

Flags: 2 formalization caveats

This module formalizes the normalized consecutive Farey denominator pair map $\varpi_Q$, the raw half-open and closed neighbor empirical measures $\rho_{Q, I}$ and $\overline{\rho}_{Q, I}$ on $\mathbb{R}^2$, their total probability completions $\rho_{Q, I}^{\mathrm{prob}}$ and $\overline{\rho}_{Q, I}^{\mathrm{prob}}$ defaulting to the normalized Lebesgue probability measure $m = 2\,\mathrm{vol}|_{\Omega}$ when the subinterval count vanishes, exact Bochner integration formulas, and closed-vs-half-open comparison bounds:

- **Normalized consecutive Farey denominator pairs**: `Rat.fareyDenPair` ($1 \mapsto (1/Q, 1)$ and $r \ne 1 \mapsto (q(r)/Q, q(\sigma_Q(r))/Q)$), component evaluation formulas, and support in the Farey triangle (`Rat.fareyDenPair_mem_fareyTriangle`);
- **Half-open vs closed slice comparisons**: `Rat.fareySlice_erase_one`, `Rat.fareySlice_eq_fareyHalfOpenSlice_of_notMem`, `Rat.fareySlice_eq_insert_one_of_mem`, and `Rat.fareyClosedSubintervalCount_le_fareySubintervalCount_add_one`;
- **Raw empirical neighbor measures**: `MeasureTheory.fareyNeighborMeasure` and `MeasureTheory.fareyClosedNeighborMeasure`, guarded at zero count, with evaluation, finite-measure, conditional probability-measure, Farey-triangle support, and witness theorems;
- **Total probability completions**: `MeasureTheory.ProbabilityMeasure.fareyNeighbor` and `MeasureTheory.ProbabilityMeasure.fareyClosedNeighbor`, agreeing with the raw empirical measures when the corresponding count is positive and defaulting to `MeasureTheory.ProbabilityMeasure.fareyTriangle` otherwise;
- **Bochner integration and closed-vs-half-open comparison bounds**: `MeasureTheory.integrable_fareyNeighborMeasure`, `MeasureTheory.integral_fareyNeighborMeasure`, `MeasureTheory.integrable_fareyClosedNeighborMeasure`, `MeasureTheory.integral_fareyClosedNeighborMeasure`, `MeasureTheory.abs_integral_fareyClosedNeighborMeasure_sub_le`, `MeasureTheory.abs_integral_fareyClosedNeighborMeasure_sub_bcf_le`, `MeasureTheory.abs_integral_toMeasure_fareyClosedNeighbor_sub_bcf_le`, and `MeasureTheory.abs_fareyClosedNeighborMeasure_real_sub_le`.

**Main declarations**

- `Rat.fareyDenPair`, `Rat.fareyDenPair_mem_fareyTriangle`, `Rat.fareySlice_erase_one`, `Rat.fareyClosedSubintervalCount_le_fareySubintervalCount_add_one`
- `MeasureTheory.fareyNeighborMeasure`, `MeasureTheory.fareyClosedNeighborMeasure`, `MeasureTheory.isFiniteMeasure_fareyNeighborMeasure`, `MeasureTheory.isProbabilityMeasure_fareyNeighborMeasure`, `MeasureTheory.isFiniteMeasure_fareyClosedNeighborMeasure`, `MeasureTheory.isProbabilityMeasure_fareyClosedNeighborMeasure`, `MeasureTheory.fareyNeighborMeasure_compl_fareyTriangle`, `MeasureTheory.fareyClosedNeighborMeasure_compl_fareyTriangle`
- `MeasureTheory.ProbabilityMeasure.fareyNeighbor`, `MeasureTheory.ProbabilityMeasure.fareyClosedNeighbor`, `MeasureTheory.ProbabilityMeasure.toMeasure_fareyNeighbor_of_pos`, `MeasureTheory.ProbabilityMeasure.toMeasure_fareyNeighbor_eq_fareyTriangle_of_eq_zero`, `MeasureTheory.ProbabilityMeasure.toMeasure_fareyClosedNeighbor_of_pos`, `MeasureTheory.ProbabilityMeasure.toMeasure_fareyClosedNeighbor_eq_fareyTriangle_of_eq_zero`
- `MeasureTheory.integral_fareyNeighborMeasure`, `MeasureTheory.integral_fareyClosedNeighborMeasure`, `MeasureTheory.abs_integral_fareyClosedNeighborMeasure_sub_le`, `MeasureTheory.abs_integral_fareyClosedNeighborMeasure_sub_bcf_le`, `MeasureTheory.abs_integral_toMeasure_fareyClosedNeighbor_sub_bcf_le`, `MeasureTheory.abs_fareyClosedNeighborMeasure_real_sub_le`

**Literature-linked results**

- *theorem, exact match* — Normalized Farey denominator pair map into the Farey triangle and comparison between half-open and closed subinterval counts. (22 declarations; Augustin, Boca, Cobeli & Zaharescu 2001; Boca, Cobeli & Zaharescu 2001)
- *theorem, exact match* — Discrete empirical probability measures for consecutive Farey denominators, continuous integral formulas, and frontier estimates. (88 declarations; Augustin, Boca, Cobeli & Zaharescu 2001; Montgomery & Vaughan 2006)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1515/crll.2001.049), *A conjecture of R. R. Hall on Farey points*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Consecutive Farey Fractions, Neighbor Identities, and Telescoping Sums

`PaperLib.NumberTheory.Farey.Neighbors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/Neighbors.lean) · 81 public theorems · 7 definitions · 1,055 lines

Flags: 2 formalization caveats

This module develops the consecutive neighbor theory of the classical order-$Q$ Farey sequence $\mathcal{F}(Q)$ directly on `ℚ`, `ℕ`, and `ℝ`:

- **Consecutive Farey pairs, immediate successor, Farey index, and half-open slices**: `Rat.IsConsecutiveFarey`, `Rat.fareySucc`, `Rat.fareyIndex`, `Rat.fareyHalfOpenSlice`, `Rat.fareyConsecutivePairs`, `Rat.fareyConsecutiveFstEquiv`, and `Rat.fareyConsecutiveSndEquiv`.
- **Unimodular determinant, gap law, and lowest-terms mediant**: equivalence between consecutive pairs and adjacent `Rat.fareyElem` terms, minimum-denominator barrier `Rat.den_add_le_den_of_areFareyNeighbors`, `Rat.IsConsecutiveFarey.areFareyNeighbors`, `Rat.IsConsecutiveFarey.areFareyNeighbors_reducedPair`, `Rat.IsConsecutiveFarey.lt_add_den`, `Rat.IsConsecutiveFarey.sub_eq_inv_mul_den`, `Rat.IsConsecutiveFarey.sub_le_inv`, and mediant properties via `Rat.mediant`.
- **Characterization of consecutive denominator pairs**: modular inverse relation `Rat.IsConsecutiveFarey.den_mul_num_modEq`, denominator-$1$ specialization `Rat.IsConsecutiveFarey.of_den_eq_one`, `Rat.existsUnique_isConsecutiveFarey_of_coprime`, and `Rat.exists_isConsecutiveFarey_den_eq_iff`.
- **Three-term Farey index recurrence and telescoping sums**: `Rat.IsConsecutiveFarey.fareyIndex_mul_den_eq_add_den`, `Rat.IsConsecutiveFarey.fareyIndex_mul_num_eq_add_num`, `Rat.IsConsecutiveFarey.mediant_eq_of_isConsecutiveFarey`, `Rat.sum_Ico_inv_mul_fareyElem_den`, `Rat.sum_range_inv_mul_fareyElem_den`, and `Rat.abs_sum_fareyHalfOpenSlice_inv_mul_den_sub_le`.

**Main declarations**

- `Rat.IsConsecutiveFarey`, `Rat.fareySucc`, `Rat.fareyIndex`, `Rat.fareyHalfOpenSlice`, `Rat.fareyConsecutivePairs`, `Rat.fareyConsecutiveFstEquiv`, `Rat.fareyConsecutiveSndEquiv`
- `Rat.isConsecutiveFarey_iff_exists_fareyElem`, `Rat.isConsecutiveFarey_fareySucc`, `Rat.injOn_fareySucc`, `Rat.den_add_le_den_of_areFareyNeighbors`, `Rat.isConsecutiveFarey_of_areFareyNeighbors_of_lt`, `Rat.isConsecutiveFarey_iff_areFareyNeighbors`, `Rat.isConsecutiveFarey_one_sub_iff`, `Rat.card_fareyConsecutivePairs`
- `Rat.IsConsecutiveFarey.areFareyNeighbors`, `Rat.IsConsecutiveFarey.areFareyNeighbors_reducedPair`, `Rat.IsConsecutiveFarey.isStandardFareyInterval`, `Rat.IsConsecutiveFarey.lt_add_den`, `Rat.IsConsecutiveFarey.sub_eq_inv_mul_den`, `Rat.IsConsecutiveFarey.sub_le_inv`
- `Rat.IsConsecutiveFarey.coprime_den`, `Rat.IsConsecutiveFarey.den_mul_num_modEq`, `Rat.existsUnique_isConsecutiveFarey_of_coprime`, `Rat.exists_isConsecutiveFarey_den_eq_iff`
- `Rat.IsConsecutiveFarey.fareyIndex_mul_den_eq_add_den`, `Rat.IsConsecutiveFarey.fareyIndex_mul_num_eq_add_num`, `Rat.IsConsecutiveFarey.mediant_eq_of_isConsecutiveFarey`, `Rat.sum_Ico_inv_mul_fareyElem_den`, `Rat.sum_range_inv_mul_fareyElem_den`, `Rat.abs_sum_fareyHalfOpenSlice_inv_mul_den_sub_le`

**Literature-linked results**

- *theorem, exact match* — Asymptotics of reciprocal consecutive Farey denominator sums and elementary Hall-type error estimates. (3 declarations; Hall 1970; Augustin, Boca, Cobeli & Zaharescu 2001)
- *theorem, exact match* — Consecutive Farey predicate, successor and index functions, linear modular congruences for neighbors, and consecutive-pair sets. (78 declarations; Apostol 1976; Boca, Cobeli & Zaharescu 2001)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Hall 1970](https://doi.org/10.1112/jlms/s2-2.1.139), *A Note on Farey Series*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1515/crll.2001.049), *A conjecture of R. R. Hall on Farey points*


### Classical Farey Sequences, Totient Cardinality, Quadratic Bounds, and Endpoints

`PaperLib.NumberTheory.Farey.Sequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/Sequence.lean) · 77 public theorems · 6 definitions · 952 lines

This module develops the foundational arithmetic and order structure of the classical Farey sequence $\mathcal{F}(Q)$ of order $Q \in \mathbb{N}$ on $[0, 1]$ and its half-open counterpart $\mathcal{F}_{[0, 1)}(Q)$ on $[0, 1)$ directly on canonical `ℚ` and `ℕ` carriers:

- **Half-open and closed Farey finite sets**: `Rat.fareyHalfOpenFinset` and `Rat.fareyFinset` with exact lowest-terms membership characterizations (`Rat.mem_fareyHalfOpenFinset`, `Rat.mem_fareyFinset`), monotonicity in $Q$, boundary handling at $Q = 0$, and concrete membership and non-membership witnesses;
- **Euler totient cardinality formulas**: `Rat.fareyCard`, `Rat.card_fareyHalfOpenFinset` ($\#\mathcal{F}_{[0, 1)}(Q) = \sum_{q=1}^Q \varphi(q)$), and `Rat.card_fareyFinset` ($\#\mathcal{F}(Q) = 1 + \sum_{q=1}^Q \varphi(q)$ for $Q \ge 1$);
- **Coprime lattice-rectangle and summatory totient bounds**: `Nat.mul_le_two_mul_card_coprime_Icc_product`, `Nat.sq_le_four_mul_sum_totient`, `Nat.quarter_mul_sq_le_sum_totient`, `Nat.sum_totient_le_sq`, and `Nat.sum_totient_le_sq_real` establishing $\frac{1}{4} Q^2 \le \sum_{q=1}^Q \varphi(q) \le Q^2$;
- **Sorted Farey enumeration and endpoints**: `Rat.fareyList`, `Rat.fareyElem` (extended by $0$ out of range), strict monotonicity (`Rat.sortedLT_fareyList`, `Rat.strictMonoOn_fareyElem`), and initial, second, and terminal terms ($0$, $1 / Q$, and $1$ for $Q \ge 1$);
- **Bounded-denominator bridge, reflection symmetry, and denominator fibers**: `Rat.coe_fareyFinset_eq_setOf_boundedDen`, `Rat.fareyFinset_eq_boundedDen_toFinset`, `Rat.one_sub_mem_fareyFinset_iff`, `Rat.fareyReflectEquiv`, `Rat.two_mul_sum_fareyFinset`, `Rat.sum_fareyFinset`, `Rat.fareyFinset_one`, `Rat.fareyFinset_two`, `Rat.fareyFinset_three`, `Rat.fareyFinset_succ_sdiff`, and denominator-fiber counts (`Rat.card_fareyFinset_sdiff_one_filter_den_eq`, `Rat.card_fareyFinset_sdiff_zero_filter_den_eq`, `Rat.card_fareyFinset_sdiff_zero`).

**Main declarations**

- `Nat.mul_le_two_mul_card_coprime_Icc_product`, `Nat.sq_le_four_mul_sum_totient`, `Nat.quarter_mul_sq_le_sum_totient`, `Nat.sum_totient_le_sq`, `Nat.sum_totient_le_sq_real`
- `Rat.fareyHalfOpenFinset`, `Rat.fareyFinset`, `Rat.fareyCard`, `Rat.fareyList`, `Rat.fareyElem`
- `Rat.mem_fareyHalfOpenFinset`, `Rat.mem_fareyFinset`, `Rat.coe_fareyFinset_eq_setOf_boundedDen`, `Rat.fareyFinset_eq_boundedDen_toFinset`, `Rat.card_fareyHalfOpenFinset`, `Rat.fareyCard_eq_sum_totient`, `Rat.card_fareyFinset`, `Rat.fareyReflectEquiv`, `Rat.two_mul_sum_fareyFinset`, `Rat.sum_fareyFinset`
- `Rat.sortedLT_fareyList`, `Rat.strictMonoOn_fareyElem`, `Rat.fareyList_getElem?_zero`, `Rat.fareyList_getElem?_one`, `Rat.fareyList_getLast?`, `Rat.fareyElem_zero`, `Rat.fareyElem_one`, `Rat.fareyElem_fareyCard`

**Literature-linked results**

- *theorem, exact match* — Farey sequence cardinality formula via cumulative Euler totient sums and elementary quadratic upper/lower bounds. (24 declarations; Apostol 1976; Tenenbaum 2015)
- *theorem, exact match* — Half-open and closed Farey sets, sorted Farey lists, reflection involution, and rational sum identities. (52 declarations; Apostol 1976; Khinchin 1963)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*


### Subinterval Farey Counting Functions and Quadratic Lower Bounds

`PaperLib.NumberTheory.Farey.Subinterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/Subinterval.lean) · 56 public theorems · 6 definitions · 725 lines

This module defines the closed subinterval slice $\mathcal{F}(Q; I)$, the half-open and closed subinterval Farey counting functions $N_I(Q)$ and $\overline{N}_I(Q)$, the quadratic constant $c_1(L) = \min(L / 64, L^2 / 784)$, unimodular linear combinations $x_{r_0, r_1}(m, n)$, and the primitive unimodular sector sets $\mathcal{W}_Q(r_0, r_1)$, and proves unconditional quadratic lower bounds on $N_I(Q)$ and $\overline{N}_I(Q)$ for every subset $I \subseteq \mathbb{R}$ containing a nondegenerate subinterval $(\alpha, \beta) \subseteq [0, 1]$.

**Main declarations**

- `Rat.fareySlice`, `Rat.fareySubintervalCount`, `Rat.fareyClosedSubintervalCount`, `Real.fareySubintervalConst`, `Rat.unimodularComb`, `Rat.unimodularSectorFinset`
- `Rat.reducedPair_unimodularComb`, `Rat.unimodularComb_num`, `Rat.unimodularComb_den`, `Rat.lt_unimodularComb`, `Rat.unimodularComb_lt`, `Rat.injOn_unimodularComb`, `Rat.unimodularSectorFinset_subset_fareyHalfOpenFinset`, `Rat.mul_le_card_unimodularSectorFinset`, `Rat.IsConsecutiveFarey.card_unimodularSectorFinset`
- `Rat.fareySubintervalCount_le_fareyClosedSubintervalCount`, `Rat.fareyClosedSubintervalCount_eq_fareySubintervalCount_of_forall_lt_one`, `Real.fareySubintervalConst_pos`, `Rat.length_div_mul_sq_le_fareySubintervalCount_Ioo`, `Rat.fareySubintervalConst_mul_sq_le_fareySubintervalCount`, `Rat.fareySubintervalConst_mul_sq_le_fareyClosedSubintervalCount`, `Rat.fareySubintervalConst_mul_sq_le_fareySubintervalCount_Ico`, `Rat.fareySubintervalConst_mul_sq_le_fareyClosedSubintervalCount_Icc`

**Literature-linked results**

- *theorem, exact match* — Unimodular linear combinations inside consecutive Farey arcs, sector embeddings, and quadratic cardinality lower bounds. (30 declarations; Augustin, Boca, Cobeli & Zaharescu 2001; Boca, Cobeli & Zaharescu 2001)
- *theorem, exact match* — Subinterval Farey slices, half-open and closed subinterval counts, and uniform quadratic density estimates. (26 declarations; Tenenbaum 2015; Hardy & Wright 2008)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1515/crll.2001.049), *A conjecture of R. R. Hall on Farey points*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Farey Triangle Measure and Weighted Euler-Totient Asymptotics

`PaperLib.NumberTheory.Farey.TotientAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Farey/TotientAsymptotics.lean) · 27 public theorems · 4 definitions · 809 lines

This module formalizes the planar Farey triangle $\Omega = \{(a, b) \in (0, 1]^2 : a + b > 1\}$, its normalized Lebesgue probability measure $m = 2\,\mathrm{vol}|_{\Omega}$ on $\mathbb{R}^2$ together with its axis-parallel box slice-integral formulas, Möbius divisor representations of $\varphi(q)$ and $\varphi(q) / q$, quantitative Möbius-inversion error bounds for weighted and unweighted Euler-totient sums over half-open denominator intervals $u Q < q \le v Q$, and Mertens's Euler-totient and Farey cardinality asymptotics:

- **Farey triangle and normalized Lebesgue measure**: `MeasureTheory.fareyTriangle`, `MeasureTheory.measurableSet_fareyTriangle`, `MeasureTheory.volume_box_inter_fareyTriangle_toReal`, `MeasureTheory.volume_fareyTriangle_eq` ($\mathrm{vol}(\Omega) = 1 / 2$), `MeasureTheory.fareyTriangleMeasure`, `MeasureTheory.fareyTriangleMeasure_box_toReal`, `MeasureTheory.isProbabilityMeasure_fareyTriangleMeasure`, and `MeasureTheory.ProbabilityMeasure.fareyTriangle`, together with positive and negative witnesses `(1, 1) ∈ fareyTriangle` and `(1 / 2, 1 / 2) ∉ fareyTriangle`;
- **Möbius divisor identities and quadratic tail bound**: `Nat.sum_divisors_moebius_mul_div`, `Nat.sum_divisors_moebius_div_self`, and `ArithmeticFunction.abs_sum_Icc_moebius_div_sq_sub_le` proving $|\sum_{d=1}^N \mu(d)/d^2 - 6/\pi^2| \le 1/N$ for $N \ge 1$;
- **Weighted and unweighted totient interval asymptotics**: `Nat.filter_Icc_eq_Ioc_floor`, `Nat.abs_sum_totient_div_Ioc_sub_le`, and `Nat.abs_sum_totient_Ioc_sub_le` over `Finset.Ioc ⌊u * Q⌋₊ ⌊v * Q⌋₊` for $Q \ge 1$ and $0 \le u \le v \le 1$;
- **Mertens's totient and Farey cardinality asymptotics**: `Nat.tendsto_sum_totient_div_sq`, `Rat.tendsto_fareyCard_div_sq`, and `Rat.tendsto_card_fareyFinset_div_sq` establishing $\lim_{Q\to\infty} N(Q)/Q^2 = \lim_{Q\to\infty} |\mathcal{F}_Q|/Q^2 = 3/\pi^2$.

**Main declarations**

- `MeasureTheory.fareyTriangle`, `MeasureTheory.mem_fareyTriangle`, `MeasureTheory.measurableSet_fareyTriangle`, `MeasureTheory.exists_mem_fareyTriangle`, `MeasureTheory.exists_not_mem_fareyTriangle`, `MeasureTheory.volume_box_inter_fareyTriangle_toReal`, `MeasureTheory.volume_fareyTriangle_eq`, `MeasureTheory.volume_real_fareyTriangle_eq`
- `MeasureTheory.fareyTriangleMeasure`, `MeasureTheory.fareyTriangleMeasure_apply`, `MeasureTheory.fareyTriangleMeasure_box_toReal`, `MeasureTheory.isProbabilityMeasure_fareyTriangleMeasure`, `MeasureTheory.ProbabilityMeasure.fareyTriangle`, `MeasureTheory.ProbabilityMeasure.toMeasure_fareyTriangle`
- `Nat.sum_divisors_moebius_mul_div`, `Nat.sum_divisors_moebius_div_self`, `ArithmeticFunction.abs_sum_Icc_moebius_div_sq_sub_le`
- `Nat.filter_Icc_eq_Ioc_floor`, `Nat.abs_sum_totient_div_Ioc_sub_le`, `Nat.abs_sum_totient_Ioc_sub_le`, `Nat.tendsto_sum_totient_div_sq`
- `Rat.tendsto_fareyCard_div_sq`, `Rat.tendsto_card_fareyFinset_div_sq`

**Literature-linked results**

- *theorem, exact match* — Lebesgue area and normalized probability measure supported on the Farey triangle {(x, y) in (0, 1]^2 : x + y > 1}. (18 declarations; Augustin, Boca, Cobeli & Zaharescu 2001; Tenenbaum 2015)
- *theorem, exact match* — Asymptotic totient summatory estimate sum phi(n) ~ (3 / pi^2) Q^2 and Farey cardinality limit. (9 declarations; Apostol 1976; Tenenbaum 2015)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Augustin, Boca, Cobeli & Zaharescu 2001](https://doi.org/10.1017/s0305004101005187), *The h-spacing distribution between Farey points*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


