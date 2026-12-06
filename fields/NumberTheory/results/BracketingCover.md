# Bracketing Cover

Area `PaperLib.NumberTheory.BracketingCover` of DeepMind's PaperLib: 11 modules, 635 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 151 | Bracketing Covers for Axis-Parallel Boxes: Foundations |
| `Bounds` | 34 | General-Dimension Bracketing Bounds, Errata Refutation, and the Optimality Conjecture |
| `DeltaCover` | 22 | $\delta$-Covers and Covering Numbers for Axis-Parallel Set Systems |
| `Discrepancy` | 78 | Normalized Discrepancy and Inverse Star Discrepancy Bounds |
| `Geometry` | 54 | Bracketing Covers: Extremal Brackets, Coordinate Scaling, and Unanchored Covers |
| `GridEval` | 55 | Certification Criteria and Exact Evaluations for $\kappa(\delta, 2)$ |
| `InverseBounds` | 13 | Unconditional Upper and Lower Inverse Star Discrepancy Bounds |
| `LogBounds` | 54 | Quantitative Logarithmic Bounds, Alternating Series, and Dyadic Riemann Sums |
| `NonEqGrid` | 102 | Non-Equidistant Grid Bracketing Covers |
| `SharpUpperBound` | 24 | Sharp Dimensional-Induction and Stirling Upper Bounds for Bracketing Covers |
| `VcInverseBound` | 48 | VC-Dimension Bounds and HNWW Inverse Discrepancy Bounds |

### Bracketing Covers for Axis-Parallel Boxes: Foundations

`PaperLib.NumberTheory.BracketingCover.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/Basic.lean) · 151 public theorems · 25 definitions · 1,064 lines

Flags: 1 formalization caveat

Foundational theory of $\delta$-brackets, finite $\delta$-bracketing covers, `ENat`-valued bracketing numbers $N_{[\,]}(\mathcal{F}, \delta) \in \mathbb{N}_\infty$, and bracketing entropy for anchored boxes $\mathcal{C}_d = \{[0, x) : x \in [0, 1]^d\}$ and unanchored boxes $\mathcal{R}_d = \{[x, y) : x, y \in [0, 1]^d\}$ inside $[0, 1]^d \subset \mathbb{R}^d$.

**Main declarations**

- `closedUnitCube`, `closedBox`, `anchoredBox`, `anchoredBoxes`, `unanchoredBoxes`: closed unit cube $[0, 1]^d$, closed boxes $[x, y]$, anchored half-open boxes $[0, x)$ reusing `NumberTheory.Discrepancy.axisBox`, and the families $\mathcal{C}_d$ and $\mathcal{R}_d$.
- `cornerVolume`, `boxVolume`, `volume_real_axisBox_eq_boxVolume`, `volume_real_anchoredBox`: unconditional coordinate-product and Lebesgue volume bridges.
- `setSystemBracket`, `setBracketWeight`, `IsSetDeltaBracket`, `IsSetBracketingCover`, `setBracketingNumber`, `setBracketingEntropy`: set-system $\delta$-brackets, covers, `ℕ∞` bracketing numbers, and entropy.
- `IsSetDeltaBracket.isL1Bracket_indicator`, `bracketingNumber_indicator_le_setBracketingNumber`: bridge to `ProbabilityTheory.IsL1Bracket` and `ProbabilityTheory.bracketingNumber`.
- `bracketWeight`, `IsDeltaBracket`, `IsBracketingCoverOn`, `IsBracketingCover`, `bracketingNumberOn`, `bracketingNumber`, `bracketingEntropy`: corner-space $\delta$-brackets, covers, `ℕ∞` bracketing numbers, and nontrivial witnesses on `Fin 2 → ℝ`.
- `exists_isSetBracketingCover_anchoredBoxes_of_isBracketingCover`, `exists_isBracketingCover_of_isSetBracketingCover_anchoredBoxes`, `bracketingNumber_eq_setBracketingNumber_anchoredBoxes`, `bracketingEntropy_eq_setBracketingEntropy_anchoredBoxes`: unconditional equivalence between corner-space and set-system bracketing covers of $\mathcal{C}_d$.
- `prod_sub_prod_le_sum_sub`, `gridLower`, `gridUpper`, `equidistantGridCover`, `isBracketingCover_equidistantGridCover`, `bracketingNumber_ne_top_of_pos`, `bracketingNumber_le_ceil_pow`: telescoping product bound, equidistant grid cover, and finiteness for $\delta > 0$.

**Literature-linked results**

- *theorem, close match* — Finiteness of bracketing numbers and equidistant grid upper bound ceil(d / delta)^d for anchored boxes. (3 declarations; Gnewuch 2007)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Gnewuch 2007](https://doi.org/10.1016/j.jco.2007.08.003), *Bracketing numbers for axis-parallel boxes and applications to geometric discrepancy*


### General-Dimension Bracketing Bounds, Errata Refutation, and the Optimality Conjecture

`PaperLib.NumberTheory.BracketingCover.Bounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/Bounds.lean) · 34 public theorems · 3 definitions · 911 lines

Flags: states conjecture(s)

General-dimension volume-ratio lower bounds, dimensional-induction factorial upper bounds, refutation of the literal misprint in Gnewuch (2008) Eq. (4), and the canonical open asymptotic optimality conjecture together with its unconditional proof in dimension $d = 1$.

**Main declarations**

- `box_prod_pow_sub_le_bracketWeight_pow`: elementary AM--GM box-power inequality $\prod_{i=1}^d (v_i^d - u_i^d) \le (V_v - V_u)^d$ for $d \ge 1$ and $0 \le u \le v$.
- `one_le_card_mul_pow_of_isBracketingCover`, `inv_pow_le_bracketingNumber_toNat`, `inv_pow_le_setBracketingNumber_anchoredBoxes_toNat`: zero-loss volume-ratio lower bound $\delta^{-d} \le N_{[\,]}(\mathcal{C}_d, \delta)$ for all $d \ge 1$ and $\delta > 0$.
- `bracketingLowerBoundConst`, `lower_bound_bracketingNumber_of_nonneg`, `lower_bound_bracketingNumber`, `lower_bound_setBracketingNumber_anchoredBoxes`, `lower_bound_setBracketingNumber_anchoredBoxes_dim_two`: classical weakened lower bound $\delta^{-d}(1 - c_d \delta) \le N_{[\,]}(\mathcal{C}_d, \delta)$ with $c_d = d^d (d - 1)$.
- `exists_isBracketingCover_card_le_factorial_bound`, `bracketingNumber_toNat_le_factorial_bound`, `setBracketingNumber_anchoredBoxes_toNat_le_factorial_bound`: dimensional-induction factorial upper bound $N_{[\,]}(\mathcal{C}_d, \delta) \le \frac{1}{d!}(d/\delta + 2d - 1)^d$.
- `bracketingNumber_sub_le_bigO`, `setBracketingNumber_anchoredBoxes_sub_le_bigO`, `setBracketingNumber_anchoredBoxes_sub_isBigO`, `bracketingNumber_toNat_le_two_pow_mul`, `setBracketingNumber_anchoredBoxes_toNat_le_two_pow_mul`, `bracketingNumber_toNat_le_pow_mul_inv_add_one_pow`: asymptotic and non-asymptotic factorial upper-bound corollaries for all $d \ge 1$ and $\delta \in (0, 1]$.
- `not_bracketingNumber_le_literal_rhs_dim_one_of_pos`, `not_bracketingNumber_le_literal_rhs_dim_one`, `not_bracketingNumber_le_literal_rhs_dim_two`: machine-checked counterexamples refuting the literal $(\delta + 1)^{-d}$ misprint in Gnewuch (2008) Eq. (4).
- `AsymptoticBracketingNumberConjecture`, `IsAsymptoticallyOptimalBracketingCover`, `isAsymptoticallyOptimalBracketingCover_equidistantGridCover_one`, `asymptoticBracketingNumberConjecture_one`: canonical (under standard Lean axioms) open asymptotic optimality conjecture, cover criterion, and unconditional proof in dimension $d = 1$.

**Literature-linked results**

- *conjecture, exact match* — Open asymptotic optimality conjecture for the leading constant of anchored-box delta-bracketing numbers in general dimension d. (1 declaration; Gnewuch 2007)
- *theorem, close match* — Volume-ratio lower bound on bracketing numbers and unconditional proof of asymptotic optimality in dimension 1. (3 declarations; Gnewuch 2007)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Gnewuch 2007](https://doi.org/10.1016/j.jco.2007.08.003), *Bracketing numbers for axis-parallel boxes and applications to geometric discrepancy*


### $\delta$-Covers and Covering Numbers for Axis-Parallel Set Systems

`PaperLib.NumberTheory.BracketingCover.DeltaCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/DeltaCover.lean) · 22 public theorems · 4 definitions · 851 lines

Theory of finite $\delta$-covers $\Gamma \subseteq \mathcal{F}$ (with implicit empty set $\emptyset \in \Gamma \cup \{\emptyset\}$), `ENat`-valued covering numbers $N(\mathcal{F}, \delta) \in \mathbb{N}_\infty$, two-sided cardinality relations between covering numbers and bracketing numbers $N_{[\,]}(\mathcal{F}, \delta)$, sharpness of the empty-set shift, and the quadratic reduction from unanchored boxes $\mathcal{R}_d$ to anchored boxes $\mathcal{C}_d$ via coordinate reflection.

**Main declarations**

- `setBracketWeight_eq_volume_real_sdiff`: equivalence between `setBracketWeight U V` and `volume.real (V \ U)` for measurable $U \subseteq V$ with finite upper measure.
- `IsSetDeltaCover`, `isSetDeltaCover_def`, `isSetDeltaCover_iff`, `IsSetDeltaCover.mono_delta`, `isSetDeltaCover_iff_volume_real_sdiff`: finite $\delta$-covers of set systems in $\mathbb{R}^d$.
- `setCoveringNumber`, `setCoveringNumber_def`, `setCoveringNumber_le_card`, `setCoveringNumber_ne_top_iff`, `exists_isSetDeltaCover_card_eq`, `setCoveringNumber_anti_delta`: `ℕ∞`-valued $\delta$-covering number and basic API.
- `exists_isSetDeltaCover_of_isSetBracketingCover`, `setCoveringNumber_le_two_mul_setBracketingNumber`, `exists_isSetBracketingCover_of_strict_deltaCover`, `exists_isSetBracketingCover_of_isSetDeltaCover_of_empty_mem`, `exists_isSetBracketingCover_of_isSetDeltaCover`, `two_mul_setBracketingNumber_le_setCoveringNumber_add_one_mul`: two-sided inequalities linking $\delta$-covers and $\delta$-bracketing covers.
- `exists_setCoveringNumber_two_mul_bracketing_gt`: concrete one-dimensional subfamily of $\mathcal{C}_1$ containing $\emptyset$ showing that the empty-set shift in the quadratic upper bound cannot be omitted.
- `exists_isSetDeltaCover_unanchoredBoxes_of_anchoredBoxes`, `setCoveringNumber_unanchoredBoxes_le_sq`, `setCoveringNumber_anchoredBoxes_le_unanchoredBoxes`, `setCoveringNumber_anchoredBoxes_ne_top_of_pos`, `setCoveringNumber_unanchoredBoxes_ne_top_of_pos`: quadratic unanchored-to-anchored reduction for $\delta$-covers (Gnewuch, 2008) and unconditional finiteness for $\delta > 0$.

**Literature-linked results**

- *theorem, close match* — Two-sided comparisons between covering and bracketing numbers and quadratic unanchored-vs-anchored covering bound. (3 declarations; Doerr, Gnewuch & Srivastav 2005)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Doerr, Gnewuch & Srivastav 2005](https://doi.org/10.1016/j.jco.2005.05.002), *Bounds and constructions for the star-discrepancy via δ-covers*


### Normalized Discrepancy and Inverse Star Discrepancy Bounds

`PaperLib.NumberTheory.BracketingCover.Discrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/Discrepancy.lean) · 78 public theorems · 8 definitions · 966 lines

Flags: 1 formalization caveat

Normalized local, set-system, star, and extreme discrepancy bridged directly to `NumberTheory.Discrepancy`, together with minimal star discrepancy, `ENat`-valued inverse star discrepancy $n^*_\infty(\varepsilon, d) \in \mathbb{N}_\infty$, deterministic bracketing sandwich bounds, the conditional HNWW implication, strict Bernoulli MGF and Hoeffding tail bounds, and the unconditional bracketing-entropy upper bound on $n^*_\infty(\varepsilon, d)$ without any $+1$ loss.

**Main declarations**

- `normLocalDiscrepancy`, `normLocalDiscrepancy_eq_sub`, `abs_normLocalDiscrepancy_eq`, `abs_normLocalDiscrepancy_le_one`: normalized local discrepancy $\lambda^d(B) - A(P, B) / n = -\Delta(P, B) / n$ reusing `Discrepancy.localDiscrepancy` (matching `BracketingCover2D.tex`; differs by a global sign from `BracketingCover.tex`, so absolute values and one-sided bracket inequalities coincide).
- `discrepancy`, `starDiscrepancy`, `extremeDiscrepancy`, `starDiscrepancy_eq_linfStarDiscrepancy_div`, `extremeDiscrepancy_eq_linfExtremeDiscrepancy_div`, `starDiscrepancy_le_extremeDiscrepancy`, `extremeDiscrepancy_le_two_pow_mul_star`.
- `minStarDiscrepancy`, `invStarDiscrepancy`, `invStarDiscrepancy_eq_top_of_neg`, `invStarDiscrepancy_ne_top_iff`, `exists_minStarDiscrepancy_le_of_ne_top`, `invStarDiscrepancy_eq_one_of_one_le`: `ℕ∞`-valued inverse star discrepancy (no `0` junk for $\varepsilon < 0$).
- `normLocalDiscrepancy_le_add_of_subset`, `neg_normLocalDiscrepancy_le_add_of_subset`, `abs_normLocalDiscrepancy_le_max_add`, `abs_normLocalDiscrepancy_le_max_abs_add`, `discrepancy_le_of_isSetBracketingCover`, `starDiscrepancy_le_add_of_isBracketingCover`, `starDiscrepancy_le_of_isBracketingCover`: deterministic sandwich bounds.
- `invStarDiscrepancy_le_ceil_of_minStarDiscrepancy_le`, `invStarDiscrepancy_toNat_le_ceil_of_minStarDiscrepancy_le`: conditional HNWW implication.
- `unitCubeMeasure`, `sampleCubeMeasure`, `exists_mem_closedUnitCube_notMem_of_measure_lt_one`, `bernoulli_mgf_lt_exp_sq_div_eight`, `integral_exp_mul_indicator_sub_lt`, `measureReal_normLocalDiscrepancy_gt_lt`, `measureReal_neg_normLocalDiscrepancy_gt_lt`, `measure_normLocalDiscrepancy_gt_lt`, `measure_neg_normLocalDiscrepancy_gt_lt`.
- `exists_starDiscrepancy_le_of_isBracketingCover`, `invStarDiscrepancy_le_ceil_bracketingEntropy`, `invStarDiscrepancy_le_ceil_setBracketingEntropy`, `invStarDiscrepancy_ne_top_of_pos`, `invStarDiscrepancy_toNat_le_ceil_bracketingEntropy`, `invStarDiscrepancy_toNat_le_ceil_setBracketingEntropy`.
- `starDiscrepancy_singleton_half`, `minStarDiscrepancy_one_one`, `invStarDiscrepancy_half_one`, `one_lt_invStarDiscrepancy_third_one`, `invStarDiscrepancy_neg_one_eq_top`: witnesses.

**Literature-linked results**

- *theorem, close match* — Bracketing-entropy Hoeffding upper bound on inverse star discrepancy and exact one-point one-dimensional evaluations. (4 declarations; Gnewuch 2007)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Heinrich, Novak, Wasilkowski & Woźniakowski 2001](https://doi.org/10.4064/aa96-3-7), *The inverse of the star-discrepancy depends linearly on the dimension*; [Gnewuch 2007](https://doi.org/10.1016/j.jco.2007.08.003), *Bracketing numbers for axis-parallel boxes and applications to geometric discrepancy*


### Bracketing Covers: Extremal Brackets, Coordinate Scaling, and Unanchored Covers

`PaperLib.NumberTheory.BracketingCover.Geometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/Geometry.lean) · 54 public theorems · 4 definitions · 942 lines

Geometric foundations for axis-parallel bracketing covers of $[0, 1]^d$: exact characterization of the volume-maximizing corner $\delta$-bracket containing a point $z \in [0, 1]^d$, coordinatewise clamping and scaling invariance of `bracketingNumberOn` in $\mathbb{N}_\infty$, and the quadratic comparison between anchored ($\mathcal{C}_d$) and unanchored ($\mathcal{R}_d$) box bracketing numbers.

**Main declarations**

- `optLowerCorner`, `cornerVolume_optLowerCorner`, `bracketWeight_optLowerCorner`, `isDeltaBracket_optLowerCorner`, `boxVolume_optLowerCorner`, `boxVolume_optLowerCorner_eq_rpow_sub`, `boxVolume_optLowerCorner_mul_le`, `boxVolume_le_bracketWeight`: extremal lower corner $x(z, \delta) = (1 - \delta / V_z)^{1/d} z$, weight/volume formulas, and power-product bounds.
- `boxVolume_rpow_inv_add_cornerVolume_rpow_inv_le`, `boxVolume_rpow_inv_add_cornerVolume_rpow_inv_eq_iff`, `boxVolume_le_boxVolume_optLowerCorner`, `boxVolume_le_optLowerCorner_of_mem_closedBox`, `boxVolume_eq_boxVolume_optLowerCorner_iff`, `boxVolume_eq_optLowerCorner_of_mem_closedBox_iff`, `eq_of_isDeltaBracket_zero_of_mem_closedBox`, `boxVolume_eq_zero_of_cornerVolume_zero`, `exists_nonunique_optBox_dim_one`, `exists_zero_isDeltaBracket_of_cornerVolume_le`: box Brunn--Minkowski inequality, maximality, sharp uniqueness ($\delta = 0$ and $0 < \delta \le V_z$), dimension-one non-uniqueness, and boundary regime $V_z \le \delta \le 1$.
- `coordScale`, `scaleFactor`, `coordScale_closedBox`, `cornerVolume_coordScale`, `bracketWeight_coordScale`, `boxVolume_coordScale`, `prod_min_sub_prod_min_le`, `bracketWeight_inf_le`, `exists_isBracketingCoverOn_coordScale`, `bracketingNumberOn_coordScale_le`, `bracketingNumberOn_coordScale`: diagonal scaling, clamping weight monotonicity, and exact `ENat` scaling invariance.
- `prod_sub_prod_le_prod_sub_prod_add`, `boxVolume_sub_boxVolume_le_bracketWeight_add`, `exists_isSetBracketingCover_anchoredBoxes_of_unanchoredBoxes`, `exists_isBracketingCover_of_isSetBracketingCover_unanchoredBoxes`, `exists_isSetBracketingCover_unanchoredBoxes_of_isBracketingCover`, `setBracketingNumber_anchoredBoxes_le_unanchoredBoxes`, `setBracketingNumber_unanchoredBoxes_le_bracketingNumber_sq`, `setBracketingNumber_unanchoredBoxes_le_sq`, `setBracketingNumber_unanchoredBoxes_ne_top_of_pos`: algebraic difference splitting and unconditional `ENat` comparison between $\mathcal{C}_d$ and $\mathcal{R}_d$.

**Literature-linked results**

- *theorem, close match* — Membership of optimal lower corners and quadratic comparison between unanchored and anchored bracketing numbers. (3 declarations; Gnewuch 2007)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Gnewuch 2007](https://doi.org/10.1016/j.jco.2007.08.003), *Bracketing numbers for axis-parallel boxes and applications to geometric discrepancy*


### Certification Criteria and Exact Evaluations for $\kappa(\delta, 2)$

`PaperLib.NumberTheory.BracketingCover.GridEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/GridEval.lean) · 55 public theorems · 5 definitions · 590 lines

Algebraic (radical and rational-power) and elementary analytic certification criteria for the two-dimensional non-equidistant grid stopping index $\kappa(\delta, 2)$, together with exact evaluations of $\kappa(1/N, 2)$ for $N = 2, \dots, 20$ and exact stopping indices and grid-cover cardinalities $|\mathcal{G}_\delta| = (\kappa(\delta, 2) + 1)^2$ at all eight benchmark scales of Gnewuch (2008): $\delta \in \{0.25, 0.1, 0.05, 0.01, 0.005, 0.001, 0.0005, 0.0001\}$.

**Main declarations**

- `nonEqGridSeq_two_sub_mul_sqrt_pow`, `nonEqGridSeq_two_le_iff_sqrt`, `nonEqGridSeq_two_le_iff_pow`, `nonEqGridSeq_two_inv_even_le_iff`, `nonEqGridSeq_two_inv_odd_le_iff`, `nonEqGridKappa_two_eq_of_pow_bounds`: radical identity, square-root and rational-power threshold equivalences, integer specializations for $\delta = 1/N$, and polynomial-power certification criterion for $\kappa(\delta, 2) = m$.
- `nonEqGridKappa2Real`, `nonEqGridKappaArg_two_eq`, `nonEqGridKappa_two_eq_ceil_real`, `nonEqGridKappa_two_eq_iff_real`: closed form $F(\delta) = 2 \ln(1 + \sqrt{1 - \delta}) / (-\ln(1 - \delta))$.
- `kappa2ULo`, `kappa2UHi`, `kappa2Lower`, `kappa2Upper`, `kappa2Lower_lt_nonEqGridKappa2Real`, `nonEqGridKappa2Real_lt_kappa2Upper`, `nonEqGridKappa_two_eq_of_rational_bounds`, `card_nonEqGridCells_two_eq_of_kappa_eq`: certified degree-3 rational brackets $F_{\mathrm{lo}}(\delta) < F(\delta) < F_{\mathrm{hi}}(\delta)$ on $(0, 1/2]$.
- `nonEqGridKappa_two_inv_2` through `nonEqGridKappa_two_inv_20`: exact values of $\kappa(1/N, 2)$ for $N = 2, \dots, 20$ certified via `nonEqGridKappa_two_eq_of_pow_bounds`.
- `nonEqGridKappa_two_0_25` through `nonEqGridKappa_two_0_0001` and `card_nonEqGridCells_two_0_25` through `card_nonEqGridCells_two_0_0001`: exact stopping indices and cell-cover cardinalities at all eight Section 6 benchmark scales.

**Literature-linked results**

- *theorem, close match* — Algebraic certification criterion and exact cardinalities of 2D non-equidistant grid covers across benchmark scales. (4 declarations; Doerr, Gnewuch & Srivastav 2005)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Doerr, Gnewuch & Srivastav 2005](https://doi.org/10.1016/j.jco.2005.05.002), *Bounds and constructions for the star-discrepancy via δ-covers*


### Unconditional Upper and Lower Inverse Star Discrepancy Bounds

`PaperLib.NumberTheory.BracketingCover.InverseBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/InverseBounds.lean) · 13 public theorems · 0 definitions · 1,130 lines

Unconditional upper and lower bounds for minimal star discrepancy $d^*_\infty(n, d)$ and `ENat`-valued inverse star discrepancy $n^*_\infty(\varepsilon, d) \in \mathbb{N}_\infty$:

- Half-open vs. closed unit cube equivalence for star discrepancy and `minStarDiscrepancy`;
- Unconditional Heinrich--Novak--Wasilkowski--Woźniakowski (HNWW) upper bounds $d^*_\infty(n, d) \le C \sqrt{d / n}$ and $n^*_\infty(\varepsilon, d) \le C d \varepsilon^{-2}$ derived from the dimension-optimal expected star discrepancy bound;
- Unconditional Hinrichs--Steinerberger linear lower bound $n^*_\infty(\varepsilon, d) \ge c d \varepsilon^{-1}$ for $d \ge 1$ and small $\varepsilon > 0$, via exponential tilting on fibers of the anchored-box trace and Sauer--Shelah--Perles;
- Fixed-dimension Hammersley inverse upper bound $n^*_\infty(\varepsilon, d) \le C_d \varepsilon^{-1} (1 + \log \varepsilon^{-1})^{d - 1}$;
- Concrete positive, lower-bound, and $\varepsilon \le 1$ guard sharpness witnesses.

**Main declarations**

- `NumberTheory.BracketingCover.exists_unitCube_starDiscrepancy_le_add`, `NumberTheory.BracketingCover.minStarDiscrepancy_eq_sInf_unitCube`, `NumberTheory.BracketingCover.exists_unitCube_starDiscrepancy_lt_of_minStarDiscrepancy_lt`: equivalence between point configurations in $[0, 1)^d$ and $[0, 1]^d$.
- `NumberTheory.BracketingCover.exists_minStarDiscrepancy_le_sqrt_div`, `NumberTheory.BracketingCover.exists_invStarDiscrepancy_le_ceil_mul_dim_div_sq`, `NumberTheory.BracketingCover.exists_invStarDiscrepancy_le_mul_dim_div_sq`: unconditional HNWW upper bounds $d^*_\infty(n, d) \le C\sqrt{d/n}$ and $n^*_\infty(\varepsilon, d) \le C d \varepsilon^{-2}$.
- `NumberTheory.BracketingCover.exists_mul_dim_div_le_invStarDiscrepancy_toNat`, `NumberTheory.BracketingCover.exists_mul_dim_div_le_invStarDiscrepancy`: unconditional Hinrichs--Steinerberger linear lower bound $c d \varepsilon^{-1} \le n^*_\infty(\varepsilon, d)$.
- `NumberTheory.BracketingCover.exists_invStarDiscrepancy_le_mul_inv_mul_log_pow`: fixed-dimension Hammersley inverse star discrepancy upper bound.
- `NumberTheory.BracketingCover.invStarDiscrepancy_three_fourths_two_le`, `NumberTheory.BracketingCover.invStarDiscrepancy_half_two_le`, `NumberTheory.BracketingCover.one_lt_invStarDiscrepancy_half_two`, `NumberTheory.BracketingCover.not_invStarDiscrepancy_toNat_le_mul_dim_div_sq_unbounded_eps`: concrete positive, lower-bound, and $\varepsilon \le 1$ guard sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Unconditional HNWW upper bound O(d / epsilon^2), linear-in-dimension lower bound Omega(d / epsilon), and logarithmic-factor inverse star discrepancy bounds. (4 declarations; Heinrich, Novak, Wasilkowski & Woźniakowski 2001)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Heinrich, Novak, Wasilkowski & Woźniakowski 2001](https://doi.org/10.4064/aa96-3-7), *The inverse of the star-discrepancy depends linearly on the dimension*


### Quantitative Logarithmic Bounds, Alternating Series, and Dyadic Riemann Sums

`PaperLib.NumberTheory.BracketingCover.LogBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/LogBounds.lean) · 54 public theorems · 2 definitions · 602 lines

Elementary sharp inequalities and asymptotic estimates for the real natural logarithm, supporting bracketing-cover cardinality analyses and general analytic number theory.

**Main declarations**

- `neg_div_one_sub_le_log_one_sub`, `neg_sub_sq_le_log_one_sub`, `abs_log_one_sub_add_le_sq`, `inv_log_one_sub_add_inv_nonneg`, `inv_log_one_sub_add_inv_le_one`, `abs_inv_log_one_sub_add_inv_le_one`, `isBigO_inv_log_one_sub_add_inv`, `isBigO_log_one_sub_add`, `abs_log_one_sub_div_add_one_le`, `abs_div_log_one_sub_add_one_le`: explicit inequalities, `(0, 1)` reciprocal bounds, ratios, and $O$-bounds for $\ln(1 - \delta)$.
- `div_le_one_sub_rpow_inv`, `one_sub_rpow_inv_le_div`, `log_one_sub_rpow_inv_sub_nonneg`, `log_one_sub_rpow_inv_sub_le`, `abs_log_one_sub_rpow_inv_sub_le`, `isBigO_log_one_sub_rpow_inv`: root-difference and asymptotic bounds for $\ln(1 - (1 - \delta)^{1/d})$ ($d \ge 1$).
- `sub_sq_div_two_le_log_one_add`, `log_one_add_le_sub_sq_div_two_add_cube`, `inv_sub_inv_two_mul_sq_le_log_one_add_inv`, `log_one_add_inv_le_inv`, `inv_add_one_le_log_one_add_inv`, `abs_log_one_add_inv_sub_inv_le`, `hasSum_log_one_add_alternating`, `hasSum_log_one_add_inv_alternating`, `hasSum_log_one_add_inv_tail`, `log_one_add_inv_eq_inv_sub_inv_sq_mul_tsum`: polynomial bounds and alternating Mercator series for $\ln(1 + x)$ and $\ln(1 + 1/h)$.
- `weightedLogSum`, `weightedLogSum_def`, `weightedLogSum_zero`, `weightedLogSum_one`, `half_le_weightedLogSum`, `weightedLogSum_le_half_add`, `abs_weightedLogSum_sub_half_le`, `tendsto_weightedLogSum`, `dyadicLogSum`, `dyadicLogSum_def`, `dyadicLogSum_zero`, `dyadicLogSum_eq_weightedLogSum`, `half_le_dyadicLogSum`, `dyadicLogSum_le_half_add`, `abs_dyadicLogSum_sub_half_le`, `tendsto_dyadicLogSum`: weighted and dyadic logarithmic Riemann sums and convergence to $1/2$.
- `log_two_gt_069314718`, `log_two_lt_069314719`, `two_mul_log_two_gt_1386294`, `two_mul_log_two_lt_1386295`, `two_mul_log_two_sq_gt_1921812`, `two_mul_log_two_sq_lt_1921813`, `one_lt_two_mul_log_two`, `two_mul_log_two_lt_sq`: certified decimal enclosures and comparison inequalities for $\ln 2$, $2 \ln 2$, $(2 \ln 2)^2$.
- `log_div_le_sum_inv_Ico`, `log_add_one_div_le_sum_inv_Icc`, `log_le_sum_inv_Icc`, `sum_inv_Icc_le_log_div`, `sum_Icc_inv_le_one_add_log`, `weightedLogSum_le_half_add_log`: harmonic interval telescoping bounds and sharpened $O((\ln N)/N^2)$ bound for `weightedLogSum`.

**Literature-linked results**

- *theorem, close match* — Sharp two-sided bounds on log(1 - x), harmonic-sum logarithmic bounds, and weighted logarithmic sum estimates. (4 declarations; Doerr, Gnewuch & Srivastav 2005)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Doerr, Gnewuch & Srivastav 2005](https://doi.org/10.1016/j.jco.2005.05.002), *Bounds and constructions for the star-discrepancy via δ-covers*


### Non-Equidistant Grid Bracketing Covers

`PaperLib.NumberTheory.BracketingCover.NonEqGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/NonEqGrid.lean) · 102 public theorems · 12 definitions · 977 lines

Construction and analysis of the non-equidistant grid cover $\mathcal{G}_\delta$ of Doerr, Gnewuch, and Srivastav (2005) on $[0, 1]^d$ ($d \ge 2$, $\delta \in (0, 1)$), achieving $|\mathcal{G}_\delta| = (\kappa(\delta, d) + 1)^d$ with leading constant $\bigl(\frac{d}{d - 1} \ln d\bigr)^d$ (for $d = 2$, $(2 \ln 2)^2 \approx 1.921812$).

**Main declarations**

- `nonEqGridRatio`, `nonEqGridSeq`, `nonEqGridSeq_one`, `nonEqGridSeq_two_succ_eq`, `nonEqGridSeq_eq_div`, `nonEqGridSeq_eq_geom`, `nonEqGridSeq_sub_succ`, `strictAnti_nonEqGridSeq`, `nonEqGridSeq_le_iff_le_pow`: ratio $q = (1 - \delta)^{-(d - 1)/d}$ and recursive sequence $x_0 = 1$, $x_{i + 1} = (x_i - \delta) q$.
- `nonEqGridKappaArg`, `nonEqGridKappa`, `kappa2D`, `nonEqGridKappa_eq_ceil`, `nonEqGridSeq_le_iff_le_kappa`, `isLeast_nonEqGridKappa`, `one_le_nonEqGridKappa`, `nonEqGridSeq_nonEqGridKappa_le`, `lt_nonEqGridSeq_nonEqGridKappa_sub_one`, `nonEqGridKappa_eq_of_bounds`: stopping index $\kappa(\delta, d) = \min\{i : x_i \le \delta\}$.
- `div_one_sub_rpow_inv_eq_geom_sum`, `mul_one_sub_lt_div_one_sub_rpow_inv`, `div_one_sub_rpow_inv_lt`, `log_sub_log_lt_log_one_sub_rpow_inv`, `log_one_sub_rpow_inv_lt_sub_log`: strict algebraic/logarithmic bounds on $\delta / (1 - (1 - \delta)^{1/d})$.
- `nonEqGridKappaArg_lt`, `lt_nonEqGridKappaArg`, `nonEqGridKappa_le_ceil`, `nonEqGridKappa_lt_add_one`, `lt_nonEqGridKappa`, `abs_nonEqGridKappa_sub_le`, `isBigO_nonEqGridKappa_sub`, `tendsto_mul_nonEqGridKappa`, `tendsto_nonEqGridKappa_div`, `tendsto_nonEqGridKappa_div_ceil`: sharp bounds, $O(1)$ remainder, and quotient limits.
- `nonEqGridCoord`, `nonEqGridCoord_succ_eq_max`, `nonEqGridCoord_two_succ_eq_max`, `nonEqGridPoints1D`, `card_nonEqGridPoints1D`, `nonEqGrid`, `card_nonEqGrid`: clamped 1D coordinates and $d$-dimensional grid $\Gamma_\delta$.
- `nonEqGridCellLower`, `nonEqGridCellUpper`, `nonEqGridCell`, `injective_nonEqGridCell`, `nonEqGridCells`, `card_nonEqGridCells`, `tendsto_pow_mul_card_nonEqGridCells`: cell cover $\mathcal{G}_\delta$ and exact cardinality $(\kappa(\delta, d) + 1)^d$.
- `prod_add_mul_one_sub_sub_one_sub_mul_prod_le`, `bracketWeight_nonEqGridCell_le`, `isDeltaBracket_of_mem_nonEqGridCells`, `exists_fin_nonEqGridCoord_succ_le_and_le`, `exists_mem_nonEqGridCells_le_and_le`, `closedUnitCube_subset_biUnion_nonEqGridCells`, `isBracketingCover_nonEqGridCells`, `bracketingNumber_le_card_nonEqGridCells`, `bracketingNumber_le_nonEqGridKappa_add_one_pow`, `setBracketingNumber_anchoredBoxes_le_nonEqGridKappa_add_one_pow`: weight bound, cover validity, and `ℕ∞`/`.toNat` bracketing number bounds.

**Literature-linked results**

- *theorem, close match* — Verification that the non-equidistant grid forms a valid delta-bracketing cover of size (kappa(delta, d) + 1)^d. (3 declarations; Doerr, Gnewuch & Srivastav 2005)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Doerr, Gnewuch & Srivastav 2005](https://doi.org/10.1016/j.jco.2005.05.002), *Bounds and constructions for the star-discrepancy via δ-covers*


### Sharp Dimensional-Induction and Stirling Upper Bounds for Bracketing Covers

`PaperLib.NumberTheory.BracketingCover.SharpUpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/SharpUpperBound.lean) · 24 public theorems · 1 definitions · 649 lines

Sharp factorial upper bounds $N_{[\,]}(\mathcal{C}_d, \delta) \le \frac{d^d}{d!}(\delta^{-1}+1)^d$ and $N_{[\,]}(\mathcal{R}_d, \delta) \le \bigl(\frac{d^d}{d!}(2\delta^{-1}+1)^d\bigr)^2$ obtained by refined coordinate slicing (Gnewuch, 2008), matching $\delta$-covering number bounds, and Stirling exponential upper bounds with explicit $\sqrt{2 \pi d}$ factors. For convenience, the weaker scaled corollaries with factor $c_s = \max(1, (11/10)^{s - 101}) \ge 1$ are also recorded.

**Main declarations**

- `exists_isBracketingCover_card_le_sharp`, `bracketingNumber_toNat_le_sharp`, `setBracketingNumber_anchoredBoxes_toNat_le_sharp`, `inv_pow_le_setBracketingNumber_anchoredBoxes_le_sharp`, `setCoveringNumber_anchoredBoxes_toNat_le_sharp`: sharp dimensional-induction upper bounds (and two-sided anchored-box estimate) for corner-space brackets, anchored boxes $\mathcal{C}_d$, and anchored-box $\delta$-covers.
- `setBracketingNumber_unanchoredBoxes_toNat_le_sharp`, `setCoveringNumber_unanchoredBoxes_toNat_le_sharp`: sharp quadratic upper bounds for unanchored boxes $\mathcal{R}_d$.
- `gpwConstant`, `gpwConstant_def`, `one_le_gpwConstant`, `gpwConstant_pos`, `gpwConstant_eq_one_of_le`, `gpwConstant_eq_zpow_of_ge`, `setBracketingNumber_anchoredBoxes_toNat_le_gpw`, `setBracketingNumber_unanchoredBoxes_toNat_le_gpw`: auxiliary factor $c_s \ge 1$ and the corresponding weaker scaled corollaries.
- `pow_div_factorial_le_exp_div_sqrt_two_pi_mul`, `pow_div_factorial_le_exp`, `pow_div_factorial_le_exp_nat`, `bracketingNumber_toNat_le_exp_stirling`, `setBracketingNumber_anchoredBoxes_toNat_le_exp_stirling`, `setBracketingNumber_unanchoredBoxes_toNat_le_exp_stirling`, `setBracketingNumber_anchoredBoxes_toNat_le_exp`, `setBracketingNumber_unanchoredBoxes_toNat_le_exp`, `setCoveringNumber_anchoredBoxes_toNat_le_exp_stirling`, `setCoveringNumber_unanchoredBoxes_toNat_le_exp_stirling`: Stirling-type exponential upper bounds for anchored and unanchored axis-parallel boxes.

**Literature-linked results**

- *theorem, close match* — Gnewuch's sharp dimensional-induction and Stirling upper bounds for anchored and unanchored box bracketing and covering numbers. (4 declarations; Gnewuch 2007)

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Gnewuch 2007](https://doi.org/10.1016/j.jco.2007.08.003), *Bracketing numbers for axis-parallel boxes and applications to geometric discrepancy*


### VC-Dimension Bounds and HNWW Inverse Discrepancy Bounds

`PaperLib.NumberTheory.BracketingCover.VcInverseBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BracketingCover/VcInverseBound.lean) · 48 public theorems · 9 definitions · 1,471 lines

VC-dimension bounds under standard Lean axioms for the canonical axis-aligned box classes `anchoredBoxes d`, `unanchoredBoxes d`, and `periodicBoxes d`, countable rational approximation theorems, base-case and sharpness results (`d = 0, 1` and `ε = 0`), the canonical Heinrich--Novak--Wasilkowski--Woźniakowski (2001) theorem relating VC-dimension to QMC discrepancy on probability spaces (proved unconditionally under standard Lean axioms via Haussler packing and Dudley chaining), and inverse discrepancy bounds for star, extreme, and periodic $L_\infty$-discrepancies.

**Main declarations**

- `NumberTheory.BracketingCover.periodicBoxes`: family of periodic boxes $\prod_{i=1}^d I(x_i, y_i)$ for $\mathbf{x}, \mathbf{y} \in [0, 1)^d$.
- `NumberTheory.BracketingCover.hasVCDimLe_anchoredBoxes`, `NumberTheory.BracketingCover.hasVCDimLe_unanchoredBoxes`, `NumberTheory.BracketingCover.hasVCDimLe_periodicBoxes`: VC-dimension upper bounds `d`, `2 * d`, and `⌈48 * d * log (d + 2)⌉₊` proved under standard Lean axioms.
- `NumberTheory.BracketingCover.anchoredBoxesRat`, `NumberTheory.BracketingCover.unanchoredBoxesRat`, `NumberTheory.BracketingCover.periodicBoxesRat`, `NumberTheory.BracketingCover.discrepancy_anchoredBoxesRat_eq`, `NumberTheory.BracketingCover.discrepancy_unanchoredBoxesRat_eq`, `NumberTheory.BracketingCover.discrepancy_periodicBoxesRat_eq`: countable rational box classes with matching VC bounds and supremum discrepancy.
- `NumberTheory.BracketingCover.minExtremeDiscrepancy`, `NumberTheory.BracketingCover.invExtremeDiscrepancy`, `NumberTheory.BracketingCover.minPeriodicDiscrepancy`, `NumberTheory.BracketingCover.invPeriodicDiscrepancy`: minimal and inverse $L_\infty$ extreme and periodic discrepancies on $[0, 1)^d$.
- `NumberTheory.BracketingCover.invStarDiscrepancy_zero_dim`, `NumberTheory.BracketingCover.minStarDiscrepancy_le_half_div_one`, `NumberTheory.BracketingCover.invStarDiscrepancy_one_le_ceil`, `NumberTheory.BracketingCover.half_div_le_minStarDiscrepancy`, `NumberTheory.BracketingCover.invStarDiscrepancy_zero_eq_top`, `NumberTheory.BracketingCover.not_hnww_without_hasVCDimLe`, `NumberTheory.BracketingCover.not_hnww_vc_zero`: base-case and sharpness witnesses proved under standard Lean axioms.
- `NumberTheory.BracketingCover.hnww_exists_qmc_discrepancy_le_of_hasVCDimLe`: Heinrich--Novak--Wasilkowski--Woźniakowski (2001, Theorem 4) existence bound proved under standard Lean axioms.
- `NumberTheory.BracketingCover.exists_qmc_starDiscrepancy_le`, `NumberTheory.BracketingCover.exists_qmc_extremeDiscrepancy_le`, `NumberTheory.BracketingCover.exists_qmc_periodicDiscrepancy_le`, `NumberTheory.BracketingCover.hnww_star_discrepancy_bound`, `NumberTheory.BracketingCover.hnww_extreme_discrepancy_bound`, `NumberTheory.BracketingCover.hnww_periodic_discrepancy_bound`: consequences for star (`C d ε⁻²`), extreme (`C d ε⁻²`), and periodic (`C d log (d + 1) ε⁻²`) inverse discrepancies.

**Literature-linked results**

- *theorem, close match* — HNWW VC-dimension quasi-Monte Carlo discrepancy theorem and resulting bounds for star, extreme, and periodic discrepancy. (4 declarations; Heinrich, Novak, Wasilkowski & Woźniakowski 2001)

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Heinrich, Novak, Wasilkowski & Woźniakowski 2001](https://doi.org/10.4064/aa96-3-7), *The inverse of the star-discrepancy depends linearly on the dimension*


