# Beatty

Area `PaperLib.NumberTheory.Beatty` of DeepMind's PaperLib: 10 modules, 326 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 48 | Natural-Number Beatty Sequences, Rayleigh Inversion, Fraenkel Pairs, and Generalized Mex |
| `Characteristic` | 20 | Characteristic Functions of Beatty Sequences and Sturmian Equivalence |
| `HofstadterG` | 8 | Hofstadter's G-Sequence and the Gault–Clint / Granville–Rasson Theorem |
| `Inhomogeneous` | 45 | Inhomogeneous Beatty Sequences, Natural-Number Partitions, and Fraenkel's Conjecture |
| `Rationality` | 5 | Graham's Rationality Theorem for Inhomogeneous Beatty Partitions |
| `Repetition` | 39 | Repetition Multiplicities in Beatty Sequences and Möbius Slope Reduction |
| `SkolemBang` | 25 | Positive Beatty Sets, Fractional-Part Membership, and the Skolem–Bang Theorem |
| `SortJoin` | 38 | Sortjoin of Bounded-Below Integer Sequences and Beatty Multiplicity Decompositions |
| `Wythoff` | 45 | Classical Wythoff Sequences, Iterated Compositions, and the Wythoff Swap Involution |
| `Zeckendorf` | 53 | The Fibonacci Predecessor Shift and Wythoff–Zeckendorf Correspondence |

### Natural-Number Beatty Sequences, Rayleigh Inversion, Fraenkel Pairs, and Generalized Mex

`PaperLib.NumberTheory.Beatty.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/Basic.lean) · 48 public theorems · 5 definitions · 730 lines

Flags: 1 formalization caveat

This module builds directly on Mathlib's `beattySeq`, `Real.HolderConjugate`, `Irrational.beattySeq_symmDiff_beattySeq_pos`, and `Real.goldenRatio` to provide natural-number Beatty sequences, explicit ceiling inversion formulas for complementary Rayleigh partitions, Fraenkel's one-parameter family of complementary irrational Beatty pairs, and the generalized `b`-gap minimum excludant `Nat.mexGap`.

**Main declarations**

- `Nat.mexGap`: the generalized $b$-gap minimum excludant $\mathrm{mex}_b(S)$ of a finite set $S \subset \mathbb{N}$, defined as the least $t \in \mathbb{N}$ not covered by any interval $[u, u + b)$ with $u \in S$.
- `Nat.mexGap_not_covered`, `Nat.exists_covered_of_lt_mexGap`, `Nat.mexGap_eq_iff`, `Nat.mexGap_mono`, `Nat.mexGap_le_of_not_covered`, `Nat.lt_mexGap_iff`, `Nat.mexGap_int_window_iff`, `Nat.mexGap_one_notMem`, `Nat.mem_of_lt_mexGap_one`, `Nat.mexGap_one_eq_iff`: full characterization, monotonicity, and $b = 1$ classical mex API.
- `Beatty.natSeq`: the natural-number Beatty sequence $m \mapsto \lfloor m r \rfloor_+$.
- `Beatty.disjoint_natSeq_pos`, `Beatty.natSeq_pos_union`, `Beatty.existsUnique_natSeq_pos`: Rayleigh's partition theorem on $\mathbb{N}_{>0}$ for irrational Hölder conjugate pairs.
- `Beatty.natSeq_eq_iff_ceil`, `Beatty.index`, `Beatty.index_spec`, `Beatty.index_eq_iff`, `Beatty.index_natSeq_left`, `Beatty.index_natSeq_right`, `Beatty.index_comm`: explicit ceiling inversion formula for complementary Beatty sequences.
- `Beatty.fraenkelAlpha`, `Beatty.fraenkelBeta`: Fraenkel's complementary irrational numbers $\alpha_a = (2 - a + \sqrt{a^2 + 4})/2$ and $\beta_a = \alpha_a + a$ for $a \in \mathbb{N}$.
- `Beatty.fraenkelAlpha_one`, `Beatty.fraenkelBeta_one`, `Beatty.holderConjugate_fraenkel`, `Beatty.irrational_fraenkelAlpha`, `Beatty.irrational_fraenkelBeta`, `Beatty.natSeq_fraenkelBeta`, `Beatty.natSeq_fraenkelAlpha_eq_mex`: specialization to the golden ratio, irrationality, Hölder conjugacy, shift relation, and recursive mex characterization.

**Literature-linked results**

- *theorem, exact match* — Proves explicit Rayleigh ceiling inversion, complementary partition properties of Fraenkel pairs, and minimum-excludant gap characterizations. (48 declarations; Fraenkel 1969; Stolarsky 1976)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*; [Fraenkel 1969](https://doi.org/10.4153/cjm-1969-002-7), *The Bracket Function and Complementary Sets of Integers*; [Stolarsky 1976](https://doi.org/10.4153/cmb-1976-071-6), *Beatty Sequences, Continued Fractions, and Certain Shift Operators*


### Characteristic Functions of Beatty Sequences and Sturmian Equivalence

`PaperLib.NumberTheory.Beatty.Characteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/Characteristic.lean) · 20 public theorems · 2 definitions · 507 lines

This module develops the Allouche--Shallit characteristic indicator function $\chi_\alpha(n) := \lfloor (n + 1)\alpha \rfloor_+ - \lfloor n\alpha \rfloor_+$ of a Beatty sequence on $\mathbb{N}$ (and its integer analogue $\chi_\alpha^{\mathbb{Z}}$ on $\mathbb{Z}$), its equivalence with lower mechanical Sturmian words, telescoping interval summation formulas, the Allouche--Shallit indicator theorem linking $\chi_{1/\beta}$ to membership in $\{\lfloor k\beta \rfloor_+ : k > 0\}$, and exact interval counting. All results are proved under standard Lean axioms.

**Main declarations**

- `Beatty.charFun`: the natural-number Beatty characteristic function $\chi_\alpha(n) = \lfloor (n + 1)\alpha \rfloor_+ - \lfloor n\alpha \rfloor_+$.
- `Beatty.charFun_def`, `Beatty.charFun_zero`, `Beatty.charFun_zero_of_lt_one`, `Beatty.charFun_eq_natSeq_sub`, `Beatty.charFun_eq_zero_or_one`, `Beatty.charFun_eq_one_iff_lt`, `Beatty.charFun_eq_one_iff_lowerSturmian`: basic values, $\{0, 1\}$-valuedness for $0 \le \alpha < 1$, and equivalence with `List.lowerSturmian`.
- `Beatty.sum_charFun_Icc`, `Beatty.sum_charFun_range`, `Beatty.sum_charFun_Ico`: telescoping sum identities recovering `Beatty.natSeq` on `Finset.Icc 1 m`, `Finset.range m`, and `Finset.Ico a b`.
- `Beatty.charFun_inv_eq_one_iff`, `Beatty.charFun_inv_eq_zero_iff`, `Beatty.card_natSeq_Ico_eq`, `Beatty.card_natSeq_Icc_eq`: Allouche--Shallit indicator theorem for irrational $\beta > 1$ and exact count of Beatty terms in $[a, b)$ and $[1, m]$.
- `Beatty.charFunInt`, `Beatty.charFunInt_def`, `Beatty.charFunInt_zero`, `Beatty.charFunInt_natCast`, `Beatty.charFunInt_inv_eq_one_iff`: integer characteristic function and its agreement with `Beatty.charFun` and Beatty membership on positive integers.
- `Beatty.charFunInt_goldenRatio_zero_counterexample`, `Beatty.charFun_inv_goldenRatio_values`: sharpness counterexample at $n = 0$ for $\beta = \varphi$ and concrete values for $n = 0, \dots, 5$.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of Beatty characteristic functions with lower mechanical Sturmian words, telescoping interval sums, and reciprocal-slope membership criteria. (20 declarations; Allouche & Shallit 2003; Stolarsky 1976)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Fraenkel 1969](https://doi.org/10.4153/cjm-1969-002-7), *The Bracket Function and Complementary Sets of Integers*; [Stolarsky 1976](https://doi.org/10.4153/cmb-1976-071-6), *Beatty Sequences, Continued Fractions, and Certain Shift Operators*


### Hofstadter's G-Sequence and the Gault–Clint / Granville–Rasson Theorem

`PaperLib.NumberTheory.Beatty.HofstadterG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/HofstadterG.lean) · 8 public theorems · 2 definitions · 352 lines

This module defines Hofstadter's nested recursive sequence $G(0) = 0$, $G(n + 1) = n + 1 - G(G(n))$ (OEIS A005206) as a well-founded total function on $\mathbb{N}$ together with its invariant $G(n) \le n$, proves the closed-form Beatty representation $G(n) = \lfloor (n + 1) / \varphi \rfloor_+ = \lfloor (n + 1)(\varphi - 1) \rfloor_+$ due to Gault–Clint (1988) and Granville–Rasson (1988), deduces monotonicity and unit-step increments $G(n + 1) - G(n) \le 1$, and establishes the initial values for $n = 0, \dots, 8$.

**Main declarations**

- `Beatty.hofstadterG`: Hofstadter's recursive sequence $G : \mathbb{N} \to \mathbb{N}$.
- `Beatty.hofstadterG_zero`, `Beatty.hofstadterG_succ`, `Beatty.hofstadterG_le`: base value, defining nested recurrence, and upper bound $G(n) \le n$.
- `Beatty.hofstadterG_eq_floor`, `Beatty.hofstadterG_eq_natSeq`: Gault–Clint / Granville–Rasson closed-form theorem $G(n) = \lfloor (n + 1) / \varphi \rfloor_+ = B_{\varphi - 1}^+(n + 1)$.
- `Beatty.hofstadterG_monotone`, `Beatty.hofstadterG_succ_sub_le_one`: monotonicity and consecutive-difference bound $G(n + 1) - G(n) \le 1$.
- `Beatty.hofstadterG_values`: explicit evaluations for $n = 0, \dots, 8$.

**Literature-linked results**

- *theorem, close match* — Proves the closed-form golden-ratio Beatty identity G(n) = floor((n + 1) / phi) together with monotonicity and unit-step increment bounds. (8 declarations; Stolarsky 1976; Fraenkel 1969)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Stolarsky 1976](https://doi.org/10.4153/cmb-1976-071-6), *Beatty Sequences, Continued Fractions, and Certain Shift Operators*; [Fraenkel 1969](https://doi.org/10.4153/cjm-1969-002-7), *The Bracket Function and Complementary Sets of Integers*


### Inhomogeneous Beatty Sequences, Natural-Number Partitions, and Fraenkel's Conjecture

`PaperLib.NumberTheory.Beatty.Inhomogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/Inhomogeneous.lean) · 45 public theorems · 7 definitions · 1,381 lines

Flags: states conjecture(s)

This module develops the general theory of inhomogeneous Beatty sequences $n \mapsto \lfloor \alpha n + \beta \rfloor$ and exact partitions of $\mathbb{N}$ into $k$ inhomogeneous Beatty sequences. We establish the automatic slope bound $\alpha_i > 1$ for $k \ge 2$, unique representation on $\mathbb{N}$, exact prefix counting formulas, the reciprocal-density identity $\sum_i \alpha_i^{-1} = 1$, the fractional-part intercept identity, the intercept bound $\beta_i \le \alpha_i$, the fractional-part membership criterion for $N \ge 1$, the balancedness and asymptotic letter densities of the associated partition word over $\mathrm{Fin}\,k$, Fraenkel's $(k, 2)$-power family, Fraenkel's conjecture for $k \ge 3$, and the $k = 2$ golden-ratio counterexample demonstrating sharpness of $k \ge 3$.

**Main declarations**

- `Beatty.inhomogSeq`: the inhomogeneous Beatty sequence $n \mapsto \lfloor \alpha n + \beta \rfloor$.
- `Beatty.PartitionsNat`: predicate that $(\alpha, \beta) \in \mathbb{R}^k \times \mathbb{R}^k$ partitions $\mathbb{N}$ via its inhomogeneous Beatty sequences.
- `Beatty.one_lt_of_partitionsNat`, `Beatty.existsUnique_of_partitionsNat`, `Beatty.partitionsNat_of_existsUnique`: automatic slope bound $\alpha_i > 1$ ($k \ge 2$) and unique-representation equivalence.
- `Beatty.setOf_inhomogSeq_lt_eq_coe_range`, `Beatty.natCast_card_range_ceil_sub_div`, `Beatty.sum_ceil_sub_div_eq_of_partitionsNat`, `Beatty.sum_neg_floor_sub_div_eq_of_partitionsNat`, `Beatty.sum_inv_eq_one_of_partitionsNat`, `Beatty.sum_fract_sub_div_eq_of_partitionsNat`, `Beatty.beta_le_alpha_of_partitionsNat`, `Beatty.mem_range_inhomogSeq_iff_fract_lt`: exact prefix counting, density sum, fractional-part identity, intercept upper bound, and fractional-part membership characterization for $N \ge 1$.
- `Beatty.partitionWord`, `Beatty.partitionWord_eq_iff`, `Beatty.partitionWord_eq_iff_fract_lt`, `Beatty.partitionWord_inhomogSeq`, `Beatty.abs_card_filter_partitionWord_sub_le_one`, `Beatty.tendsto_card_filter_partitionWord_div`: balanced coding word of a Beatty partition and its asymptotic letter densities $\alpha_i^{-1}$.
- `Beatty.twoPowerSlope`, `Beatty.twoPowerHalfIntercept`, `Beatty.partitionsNat_twoPowerSlope`: Fraenkel's $(k, 2)$-power Beatty partition of $\mathbb{N}$.
- `Beatty.FraenkelConjectureAt`, `Beatty.FraenkelConjecture`, `Beatty.exists_irrational_partitionsNat_two`, `Beatty.not_fraenkelConjectureAt_two`: Fraenkel's conjecture and its $k = 2$ irrational sharpness counterexample under standard Lean axioms.

**Literature-linked results**

- *conjecture, exact match* — Formalizes Fraenkel's conjecture at multiplicity k asserting that any partition of N into k inhomogeneous Beatty sequences with strictly increasing slopes has dyadic slopes. (1 declaration; Fraenkel 1973; Graham 1973; Tijdeman 2000)
- *conjecture, exact match* — Formalizes Fraenkel's (1973) conjecture asserting uniqueness of dyadic slopes for partitions of N into k >= 3 inhomogeneous Beatty sequences with distinct moduli. (1 declaration; Fraenkel 1973; Graham 1973; Tijdeman 2000)
- *theorem, exact match* — Establishes prefix counting formulas, the reciprocal-slope density sum identity sum 1/alpha_i = 1, fractional-part intercept identities, and explicit realization of Fraenkel's dyadic partition. (45 declarations; Fraenkel 1973; Graham 1973; Tijdeman 2000)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*; [Fraenkel 1973](https://doi.org/10.1016/0097-3165(73)90059-9), *Complementing and exactly covering sequences*; [Graham 1973](https://doi.org/10.1016/0097-3165(73)90084-8), *Covering the positive integers by disjoint sets of the form {[n alpha + beta]: n = 1, 2, ...}*; [Tijdeman 2000](https://doi.org/10.1016/s0012-365x(99)00411-2), *Fraenkel's conjecture for six sequences*


### Graham's Rationality Theorem for Inhomogeneous Beatty Partitions

`PaperLib.NumberTheory.Beatty.Rationality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/Rationality.lean) · 5 public theorems · 3 definitions · 1,185 lines

This module proves Graham's (1973) rationality theorem: in any partition of $\mathbb{N}$ into $k \ge 3$ inhomogeneous Beatty sequences $n \mapsto \lfloor \alpha_i n + \beta_i \rfloor$ with pairwise distinct positive slopes $\alpha_i > 0$, every slope $\alpha_i$ is rational. Combining Kronecker's torus approximation theorem with the fractional-part membership characterization and fractional-part sum invariant of Beatty partitions reduces any putative irrational reciprocal slope to a $\mathbb{Q}$-rank-$1$ system with nonzero integer coefficients summing to zero, whose point-by-point jump cancellations and finite root-of-unity sums force a contradiction modulo a common denominator. We also construct the $k = 3$ golden-ratio counterexample with repeated slopes $\alpha = (\varphi, 2\varphi^2, 2\varphi^2)$, showing that pairwise distinctness of the slopes is indispensable at $k = 3$.

**Main declarations**

- `Beatty.not_irrational_of_partitionsNat`, `Beatty.exists_rat_of_partitionsNat`: Graham's rationality theorem for partitions of $\mathbb{N}$ into $k \ge 3$ inhomogeneous Beatty sequences with pairwise distinct positive slopes under standard Lean axioms.
- `Beatty.not_irrational_of_strictMono_partitionsNat`, `Beatty.exists_rat_of_strictMono_partitionsNat`: specialization to strictly increasing positive slopes $0 < \alpha_0 < \dots < \alpha_{k - 1}$ for $k \ge 3$.
- `Beatty.exists_irrational_partitionsNat_three_noninjective`: $k = 3$ irrational Beatty partition of $\mathbb{N}$ with non-distinct positive slopes $\alpha = (\varphi, 2\varphi^2, 2\varphi^2)$, demonstrating sharpness of the injectivity hypothesis `Function.Injective α`.

**Literature-linked results**

- *theorem, exact match* — Proves Graham's (1973) theorem that in any partition of N into k >= 3 inhomogeneous Beatty sequences with pairwise distinct positive slopes, every slope is rational. (5 declarations; Graham 1973; Fraenkel 1973)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Graham 1973](https://doi.org/10.1016/0097-3165(73)90084-8), *Covering the positive integers by disjoint sets of the form {[n alpha + beta]: n = 1, 2, ...}*; [Fraenkel 1973](https://doi.org/10.1016/0097-3165(73)90059-9), *Complementing and exactly covering sequences*


### Repetition Multiplicities in Beatty Sequences and Möbius Slope Reduction

`PaperLib.NumberTheory.Beatty.Repetition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/Repetition.lean) · 39 public theorems · 6 definitions · 918 lines

This module develops the multiplicity theory of Beatty sequences $n \mapsto \lfloor n \alpha \rfloor_+$ for slopes $0 < \alpha < 1$, where values repeat either $k$ or $k + 1$ times when $1 / (k + 1) < \alpha < 1 / k$, together with the Möbius and continued-fraction reduction transforming the $(k + 1)$-repetition locus into a genuine Beatty sequence of slope $\beta > 1$ and the $k$-repetition locus into its Rayleigh complement.

**Main declarations**

- `Beatty.fiber`, `Beatty.mem_fiber_iff`, `Beatty.coe_fiber_eq`, `Beatty.multiplicity`, `Beatty.multiplicity_eq_ncard`: positive-index fiber and multiplicity of $t \in \mathbb{N}$ in `Beatty.natSeq α`.
- `Beatty.multiplicity_zero`, `Beatty.multiplicity_zero_eq`, `Beatty.multiplicity_pos_eq_floor_sub`: exact floor formulas for multiplicities at $t = 0$ and $t > 0$.
- `Beatty.multiplicity_eq_or_succ`, `Beatty.infinite_multiplicity_eq`, `Beatty.infinite_multiplicity_eq_succ`: dichotomy of multiplicities $\{k, k + 1\}$ and infinitude of both value sets for any real $\alpha$ with $1 / (k + 1) < \alpha < 1 / k$.
- `Beatty.stepSlope`, `Beatty.iterStepSlope`, `Beatty.twoTailCF`, `Beatty.iterCF`, `Beatty.iterCF_eq_iterStepSlope`: Möbius step slope $\alpha / (1 - \alpha)$, iterated slope $\alpha / (1 - k \alpha)$, and recursive continued-fraction expansion $-1 + 1 / (2 - \cdots - 1 / (1 - \alpha))$.
- `Beatty.inv_stepSlope`, `Beatty.irrational_stepSlope`, `Beatty.one_lt_iterStepSlope`, `Beatty.irrational_iterStepSlope`: reciprocal shift, irrationality preservation, and $\beta > 1$ criterion.
- `Beatty.multiplicity_eq_multiplicity_stepSlope_add_one`, `Beatty.multiplicity_eq_succ_iff_stepSlope`, `Beatty.multiplicity_zero_stepSlope`, `Beatty.multiplicity_eq_succ_iff_mem_natSeq`, `Beatty.compl_multiplicity_eq_natSeq`: one-step and $k$-step multiplicity reductions identifying the $(k + 1)$-repetition and $k$-repetition sets with complementary Beatty sequences.
- `Beatty.inv_sqrt_five_bounds`, `Beatty.irrational_inv_sqrt_five`, `Beatty.iterStepSlope_inv_sqrt_five_two`, `Beatty.iterCF_inv_sqrt_five_one`, `Beatty.multiplicity_zero_one_witness`, `Beatty.multiplicity_four_witness`: concrete non-vacuity and sharpness witnesses at $\alpha = 1 / \sqrt{5}$, $k = 2$.

**Literature-linked results**

- *theorem, close match* — Proves two-valued {k, k + 1} fiber multiplicities when 1/(k + 1) &lt; alpha &lt; 1/k and identifies the high- and low-multiplicity loci with a complementary Rayleigh pair. (39 declarations; Fraenkel 1969; Stolarsky 1976)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Fraenkel 1969](https://doi.org/10.4153/cjm-1969-002-7), *The Bracket Function and Complementary Sets of Integers*; [Stolarsky 1976](https://doi.org/10.4153/cmb-1976-071-6), *Beatty Sequences, Continued Fractions, and Certain Shift Operators*


### Positive Beatty Sets, Fractional-Part Membership, and the Skolem–Bang Theorem

`PaperLib.NumberTheory.Beatty.SkolemBang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/SkolemBang.lean) · 25 public theorems · 1 definitions · 950 lines

This module develops the set-level theory of positive natural-number Beatty sets `Beatty.posSet α = {⌊k α⌋₊ : k ≥ 1}`, establishing dilation inclusions, prefix counting bounds, Rayleigh complementation on `ℕ_{>0}`, the explicit floor witness `⌊(N + 1) / α⌋₊`, the irrational fractional-part membership criterion `N ∈ posSet α ↔ 1 - 1 / α < Int.fract (N / α)`, the **Skolem–Bang disjointness theorem** (Skolem 1957, Bang 1957), and **Bang's inclusion theorem** (Bang 1957), together with concrete non-dilation golden-ratio inclusions and rational sharpness counterexamples.

**Main declarations**

- `Beatty.posSet`: the positive Beatty set `{⌊k α⌋₊ : k ∈ ℕ, 0 < k} ⊆ ℕ` associated with `α : ℝ`.
- `Beatty.pos_of_mem_posSet`, `Beatty.zero_notMem_posSet`, `Beatty.natSeq_mem_posSet`, `Beatty.posSet_mul_subset`, `Beatty.card_Icc_filter_mem_posSet_le`, `Beatty.card_Icc_filter_mem_posSet_lt`, `Beatty.disjoint_posSet_of_holderConjugate`, `Beatty.posSet_union_of_holderConjugate`, `Beatty.mem_posSet_compl_iff_of_holderConjugate`: positivity, integer dilation inclusions, prefix counting bounds, and Rayleigh partition on `ℕ_{>0}`.
- `Beatty.notMem_posSet_of_le`, `Beatty.floor_succ_div_eq_of_natSeq_eq`, `Beatty.floor_succ_div_pos_of_mem_posSet`, `Beatty.natSeq_floor_succ_div_eq_of_mem_posSet`, `Beatty.mem_posSet_iff_fract`: upper-bound exclusion, explicit `⌊(N + 1) / α⌋₊` witness recovery, and the fractional-part membership criterion for irrational `α > 1`.
- `Beatty.disjoint_posSet_iff`: the **Skolem–Bang disjointness theorem** characterizing `Disjoint (posSet α) (posSet β)` for irrational `α > 1` and `β > 1` by the existence of positive integers `r, s > 0` with `r / α + s / β = 1`.
- `Beatty.posSet_subset_posSet_iff`: **Bang's inclusion theorem** characterizing `posSet β ⊆ posSet γ` for irrational `β > 1` and `γ > 1` by the existence of positive integers `r, s > 0` with `r * (1 - 1 / γ) + s / β = 1`.
- `Beatty.posSet_goldenRatio_pow_three_subset`, `Beatty.not_exists_rat_goldenRatio_pow_three_eq_mul`, `Beatty.not_exists_nat_goldenRatio_pow_three_eq_mul`, `Beatty.disjoint_posSet_two_mul_goldenRatio_three_mul_sq`, `Beatty.not_disjoint_posSet_three_three_halves`, `Beatty.not_disjoint_posSet_two_self`: concrete non-dilation golden-ratio witnesses and rational sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves irrational fractional-part membership criteria together with the Skolem–Bang disjointness theorem and Bang's inclusion characterization for homogeneous Beatty sets. (25 declarations; Fraenkel 1969; Graham 1973; Fraenkel 1973)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Fraenkel 1969](https://doi.org/10.4153/cjm-1969-002-7), *The Bracket Function and Complementary Sets of Integers*; [Graham 1973](https://doi.org/10.1016/0097-3165(73)90084-8), *Covering the positive integers by disjoint sets of the form {[n alpha + beta]: n = 1, 2, ...}*; [Fraenkel 1973](https://doi.org/10.1016/0097-3165(73)90059-9), *Complementing and exactly covering sequences*


### Sortjoin of Bounded-Below Integer Sequences and Beatty Multiplicity Decompositions

`PaperLib.NumberTheory.Beatty.SortJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/SortJoin.lean) · 38 public theorems · 6 definitions · 493 lines

Flags: 1 formalization caveat

This module formalizes the sortjoin operation $a \star b$ of two integer sequences with finite prefix counts (the nondecreasing merge of their terms with multiplicity), proves uniqueness of nondecreasing sequences from their fiber multiplicities, establishes commutativity, associativity, and iterated sortjoin with $\mathbb{N}$ ($\mathbb{Z}_{\{0\}}^k$), and connects $k$-fold Beatty multiplicities to $D \star \mathbb{Z}_{\{0\}}^k$.

**Main declarations**

- `Beatty.HasFinitePrefix`, `Beatty.prefixCountSeq`, `Beatty.fiberCountSeq`: finite-prefix condition, cumulative count $\#\{i : a_i \le t\}$, and fiber multiplicity $\#\{i : a_i = t\}$.
- `Beatty.le_iff_lt_prefixCountSeq`, `Beatty.eq_of_monotone_of_prefixCountSeq_eq`, `Beatty.eq_of_monotone_of_fiberCountSeq_eq`: uniqueness of monotone sequences from cumulative counts or fiber multiplicities.
- `Beatty.sortJoin`, `Beatty.sortJoin_le_iff`, `Beatty.sortJoin_monotone`, `Beatty.hasFinitePrefix_sortJoin`, `Beatty.prefixCountSeq_sortJoin`, `Beatty.fiberCountSeq_sortJoin`, `Beatty.sortJoin_comm`, `Beatty.sortJoin_assoc`, `Beatty.sortJoin_eq_iff`: canonical sortjoin sequence $a \star b$ and its full algebraic API.
- `Beatty.sortJoinIter`, `Beatty.sortJoinIter_id`, `Beatty.sortJoinNat`, `Beatty.fiberCountSeq_sortJoinNat`, `Beatty.sortJoinNat_eq_iff`: iterated self-sortjoin $a^{\star (m + 1)}$ and sortjoin with $k$ copies of $\mathbb{N}$ ($d \star \mathbb{Z}_{\{0\}}^k$).
- `Beatty.natSeq_succ_eq_sortJoinNat`: sortjoin representation of positive-index Beatty sequences with slope $1 / (k + 1) < \alpha < 1 / k$.

**Literature-linked results**

- *theorem, close match* — Proves commutativity and associativity of sortjoin, fiber-multiplicity uniqueness of nondecreasing sequences, and k-fold Beatty multiplicity decompositions. (38 declarations; Fraenkel 1969; Stolarsky 1976)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Fraenkel 1969](https://doi.org/10.4153/cjm-1969-002-7), *The Bracket Function and Complementary Sets of Integers*; [Stolarsky 1976](https://doi.org/10.4153/cmb-1976-071-6), *Beatty Sequences, Continued Fractions, and Certain Shift Operators*


### Classical Wythoff Sequences, Iterated Compositions, and the Wythoff Swap Involution

`PaperLib.NumberTheory.Beatty.Wythoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/Wythoff.lean) · 45 public theorems · 1 definitions · 611 lines

This module develops the arithmetic theory of the classical Wythoff sequences $a(n) = \lfloor n \varphi \rfloor_+$ (`Beatty.natSeq Real.goldenRatio n`), $b(n) = \lfloor n \varphi^2 \rfloor_+$ (`Beatty.natSeq (Real.goldenRatio ^ 2) n`), and $B_{\varphi - 1}^+(n) = \lfloor n (\varphi - 1) \rfloor_+$ (`Beatty.natSeq (Real.goldenRatio - 1) n`), building directly on `Beatty.natSeq`, `Beatty.index`, `Beatty.fraenkelAlpha_one`, `Beatty.fraenkelBeta_one`, and `Real.goldenRatio` (Berlekamp, Conway, and Guy, *Winning Ways for Your Mathematical Plays*, Academic Press, 1982; Silber, *Fibonacci Quarterly* **14** (1976), 289--294; Kimberling, *American Mathematical Monthly* **101** (1994), 430--438).

**Main declarations**

- `Beatty.holderConjugate_goldenRatio`, `Beatty.irrational_goldenRatio_sq`, `Beatty.natSeq_goldenRatio_sq`, `Beatty.disjoint_natSeq_goldenRatio`, `Beatty.natSeq_goldenRatio_union`, `Beatty.existsUnique_natSeq_goldenRatio`, `Beatty.le_natSeq_goldenRatio`, `Beatty.natSeq_goldenRatio_sub_one`: Rayleigh complementarity, shift identity $b(n) = a(n) + n$, and conjugate sequence $B_{\varphi - 1}^+(n) = a(n) - n$.
- `Beatty.natSeq_goldenRatio_comp_self`, `Beatty.natSeq_goldenRatio_comp_self_add_one`, `Beatty.natSeq_goldenRatio_comp_sq`, `Beatty.natSeq_goldenRatio_comp_sq_add_one`, `Beatty.natSeq_goldenRatio_sq_comp_self`, `Beatty.natSeq_goldenRatio_sq_comp_sq`: classical iterated Wythoff composition identities.
- `Beatty.natSeq_goldenRatio_pred_of_pred_eq_natSeq`, `Beatty.natSeq_goldenRatio_of_pred_eq_natSeq`, `Beatty.natSeq_goldenRatio_diff_of_pred_eq_natSeq`, `Beatty.natSeq_goldenRatio_pred_of_pred_eq_sq`, `Beatty.natSeq_goldenRatio_of_pred_eq_sq`, `Beatty.natSeq_goldenRatio_diff_of_pred_eq_sq`, `Beatty.natSeq_goldenRatio_diff_mem`, `Beatty.natSeq_goldenRatio_sq_diff_eq`, `Beatty.natSeq_goldenRatio_sq_diff_mem`: first-difference and predecessor-index formulas for $a$ and $b$.
- `Beatty.wythoffSwap`, `Beatty.wythoffSwap_involutive`, `Beatty.wythoffSwap_bijective`, `Beatty.wythoffSwap_eq_of_mem_natSeq_goldenRatio`, `Beatty.wythoffSwap_eq_of_mem_natSeq_goldenRatio_sq`, `Beatty.wythoffSwap_eq_ite_floor`, `Beatty.wythoffSwap_sub_self_bijective`: the classical Wythoff swap involution on $\mathbb{N}$ and its signed difference bijection $\mathbb{N} \to \mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Proves complementary partition, difference identity b(n) - a(n) = n, fourfold composition formulas, and involution properties of the classical Wythoff sequences. (45 declarations; Berlekamp, Conway & Guy 2018; Stolarsky 1976; Fraenkel 1969)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*; [Stolarsky 1976](https://doi.org/10.4153/cmb-1976-071-6), *Beatty Sequences, Continued Fractions, and Certain Shift Operators*; [Fraenkel 1969](https://doi.org/10.4153/cjm-1969-002-7), *The Bracket Function and Complementary Sets of Integers*


### The Fibonacci Predecessor Shift and Wythoff–Zeckendorf Correspondence

`PaperLib.NumberTheory.Beatty.Zeckendorf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Beatty/Zeckendorf.lean) · 53 public theorems · 1 definitions · 888 lines

Building on the Carlitz–Knuth Fibonacci successor shift `Nat.fibSuccShift` ($\sigma(n) = \sum_{k \in Z(n)} F_{k + 1}$) and the natural-number Beatty infrastructure `Beatty.natSeq`, this module introduces the companion Fibonacci predecessor shift `Nat.fibPredShift` ($\tau(n) = \sum_{k \in Z(n)} F_{k - 1}$) and establishes the classical Wythoff–Zeckendorf correspondence linking the complementary golden-ratio Beatty sequences $\lfloor n \varphi \rfloor_+$ and $\lfloor n \varphi^2 \rfloor_+$ directly to Zeckendorf combinatorics.

**Main declarations**

- `Nat.fibPredShift`: the Fibonacci predecessor-shift operator $\tau(n) := \sum_{k \in Z(n)} F_{k - 1}$, satisfying $\sigma(n) = n + \tau(n)$, $\tau(\sigma(n)) = n$, monotonicity, unit-or-zero step increments, and exact evaluations on $F_k$, $F_{2 m} - 1$, and $F_{2 m + 1} - 1$.
- `List.IsZeckendorfRep.sum_pow_goldenConj_bounds`, `List.IsZeckendorfRep.neg_goldenConj_sq_lt_sum_pow`, `List.IsZeckendorfRep.sum_pow_goldenConj_lt_neg`, `Nat.fibSuccShift_sub_goldenRatio_mul`, `Nat.goldenRatio_sub_two_lt_fibSuccShift_sub_mul`, `Nat.fibSuccShift_sub_goldenRatio_mul_lt`: sharp alternating $\psi^k$ bounds and discrepancy bounds $\varphi - 2 < \sigma(m) - \varphi m < \varphi - 1$.
- `Beatty.natSeq_goldenRatio_succ`, `Beatty.natSeq_goldenRatio_of_pos`, `Beatty.natSeq_inv_goldenRatio_succ`, `Beatty.natSeq_inv_goldenRatio_eq_sub`, `Beatty.natSeq_goldenRatio_sq_succ`, `Beatty.natSeq_goldenRatio_sq_eq_fibSuccShift`: closed-form Zeckendorf-shift formulas for the Beatty sequences of $\varphi$, $\varphi^{-1}$, and $\varphi^2$, with carry-absorbing identities `Nat.fibPredShift_fibSuccShift_add_one` and `Nat.fibSuccShift_fibSuccShift_add_one`.
- `Beatty.mem_natSeq_goldenRatio_pos_iff`, `Beatty.mem_natSeq_goldenRatio_sq_pos_iff`: Silber–Carlitz–Scoville–Hoggatt characterization of positive lower and upper Wythoff numbers by the parity of their least Zeckendorf index `x.zeckendorf.getLast?`.
- `Beatty.natSeq_goldenRatio_fib_odd`, `Beatty.natSeq_goldenRatio_sq_fib_odd`, `Beatty.natSeq_goldenRatio_fib_even`, `Beatty.natSeq_goldenRatio_sq_fib_even`: explicit Fibonacci and shifted-Fibonacci Wythoff pairs at odd and even Fibonacci indices.

**Literature-linked results**

- *theorem, exact match* — Establishes the Wythoff–Zeckendorf correspondence characterizing the complementary golden-ratio Beatty sequences via trailing zeros of Zeckendorf representations and Fibonacci shift operators. (53 declarations; Brown 1964; Stolarsky 1976; Fraenkel 1969)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Brown 1964](https://doi.org/10.1080/00150517.1964.12431482), *Zeckendorf's Theorem and Some Applications*; [Stolarsky 1976](https://doi.org/10.4153/cmb-1976-071-6), *Beatty Sequences, Continued Fractions, and Certain Shift Operators*; [Fraenkel 1969](https://doi.org/10.4153/cjm-1969-002-7), *The Bracket Function and Complementary Sets of Integers*


