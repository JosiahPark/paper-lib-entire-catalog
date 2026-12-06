# Rat

Area `PaperLib.Data.Rat` of DeepMind's PaperLib: 9 modules, 601 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CantorSeries` | 59 | Cantor Factorial Series, Finite Factorial Digits, and Rationality Criterion |
| `DyadicDensity` | 17 | Topological Density and Dyadic Convexity of Unit Dyadic Rationals |
| `DyadicExpansion` | 65 | Sequential Dyadic Exponent and Finitely Supported Binary Digit Expansions |
| `DyadicRing` | 86 | The Ring of Dyadic Rationals, Canonical Embeddings, Unit Group, and Odd Divisibility |
| `DyadicUnit` | 56 | Dyadic Rational Unit Intervals, Denominator Divisibility, and Sequential Evaluation |
| `FactorialBlockOrder` | 63 | Carry-Free Addition, Support Isolation, and the Strict Two-Sided Block Order |
| `FactorialDigits` | 100 | Two-Sided Alternating Factorial Basis and Canonical Digit Representations |
| `Interval` | 84 | Outward-Rounded Rational and Scaled Fixed-Point Interval Arithmetic |
| `RadixExpansion` | 71 | Repeating Base-`b` Radix Expansions of Rational Numbers |

### Cantor Factorial Series, Finite Factorial Digits, and Rationality Criterion

`PaperLib.Data.Rat.CantorSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/CantorSeries.lean) · 59 public theorems · 8 definitions · 997 lines

Flags: 1 formalization caveat

This module develops telescoping factorial tail bounds, the infinite Cantor series `∑'_{k > N} k / (k + 1)! = 1 / (N + 1)!`, finite alternating factorial expansions on `Set.Ioc (0 : ℚ) 1` together with the explicit dyadic support bound from `2 ^ n ∣ (2 * n)!`, unsigned Cantor mixed-radix digit vectors `PaperLib.IsCantorDigits` on `ℚ` (`≃ Set.Ico (0 : ℚ) 1`), infinite non-eventually-maximal Cantor sequences `PaperLib.IsCantorSeq` on `ℝ` (`≃ Set.Ico (0 : ℝ) 1`), and Cantor's criterion characterizing rationality by eventual vanishing of digits.

**Main definitions**

- `PaperLib.IsCantorDigits`, `PaperLib.cantorDigitsEval`, `PaperLib.cantorDigitsEquivUnitIco`: finitely supported unsigned Cantor digit vectors `d : ℕ →₀ ℕ` (`∀ k, d k ≤ k`), rational evaluation `∑ k, d k / (k + 1)!`, and equivalence with `Set.Ico (0 : ℚ) 1`.
- `PaperLib.IsCantorSeq`, `PaperLib.cantorSeqEval`, `PaperLib.cantorSeqEquivRealIco`: infinite non-eventually-maximal Cantor sequences `a : ℕ → ℕ`, real evaluation `∑' k, a k / (k + 1)!`, and equivalence with `Set.Ico (0 : ℝ) 1`.

**Main results**

- `PaperLib.cantorTail_hasSum`, `PaperLib.cantorFull_hasSum`: exact unconditional sums `∑'_{k > N} k / (k + 1)! = 1 / (N + 1)!` and `∑'_{k : ℕ} k / (k + 1)! = 1` in `ℝ`.
- `PaperLib.two_pow_dvd_two_mul_factorial`, `PaperLib.forall_mem_factorialDomNeg_of_den_dvd_two_pow`, `PaperLib.finiteFactorialExpansion_exists_of_mem_Ioc`: divisibility `2 ^ n ∣ (2 * n)!`, explicit dyadic negative-index support bounds, and finite alternating factorial expansions on `Set.Ioc (0 : ℚ) 1`.
- `PaperLib.existsUnique_isCantorDigits_of_mem_Ico`, `PaperLib.existsUnique_isCantorSeq_of_mem_Ico`: existence and uniqueness of unsigned Cantor expansions on `Set.Ico (0 : ℚ) 1` and `Set.Ico (0 : ℝ) 1`.
- `PaperLib.isCantorSeq_eq_rat_iff_eventually_zero`: a valid Cantor sequence evaluates to a rational in `[0, 1)` if and only if its digits are eventually zero.

**Literature-linked results**

- *theorem, narrower than source* — Existence and uniqueness of factorial-base Cantor digit expansions on [0, 1) over ℚ and ℝ under non-eventual-maximality. (8 declarations; Galambos 1976)
- *theorem, narrower than source* — Cantor's rationality criterion specialized to the factorial base qₙ = n + 1: a non-eventually-maximal Cantor series evaluates to a rational iff its digits eventually vanish. (1 declaration; Hančl & Tijdeman 2004)
- *theorem, related* — Finite alternating factorial expansions of dyadic unit rationals and telescoping tail bounds in the factorial base. (4 declarations; Serbenyuk 2017)

**Sources**: [Galambos 1976](https://doi.org/10.1007/bfb0081642), *Representations of Real Numbers by Infinite Series*; [Hančl & Tijdeman 2004](https://doi.org/10.1515/crll.2004.038), *On the irrationality of Cantor series*; [Serbenyuk 2017](https://doi.org/10.15407/mag13.01.057), *Continuous Functions with Complicated Local Structure Defined in Terms of Alternating Cantor Series Representation of Numbers*


### Topological Density and Dyadic Convexity of Unit Dyadic Rationals

`PaperLib.Data.Rat.DyadicDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/DyadicDensity.lean) · 17 public theorems · 1 definitions · 226 lines

This module establishes the topological closure and subspace density in `ℝ` of the open and half-open dyadic unit rational sets `Rat.dyadicUnitOpen` and `Rat.dyadicUnitIoc`, together with their closure under midpoints and dyadic-weighted convex combinations and the midpoint algebra on `Rat.dyadicUnitOpen`, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.dyadicUnitMidpoint`: the commutative idempotent midpoint operation `(x, y) ↦ (x + y) / 2` on the subtype `Rat.dyadicUnitOpen`.

**Main results**

- `PaperLib.closure_dyadicUnitOpen_real_eq_Icc`, `PaperLib.closure_dyadicUnitIoc_real_eq_Icc`: the closures in `ℝ` of the images of `Rat.dyadicUnitOpen` and `Rat.dyadicUnitIoc` equal `Set.Icc (0 : ℝ) 1`.
- `PaperLib.dyadicUnitOpen_denseIn_realIoo`, `PaperLib.dyadicUnitIoc_denseIn_realIoc`, `PaperLib.dyadicUnitOpen_denseIn_realIoc`: subspace density in `(0, 1)` and `(0, 1]`.
- `PaperLib.dyadicUnitOpen_midpoint_mem`, `PaperLib.dyadicUnitOpen_dyadicConvex_mem`, `PaperLib.dyadicUnitIoc_dyadicConvex_mem`: midpoint and dyadic convex-combination closure of `Rat.dyadicUnitOpen` and `Rat.dyadicUnitIoc`.

**Literature-linked results**

- *theorem, related* — Terminating binary fractions in the unit interval approximate every real in [0, 1] and are closed under midpoints and dyadic convex combinations. (7 declarations; Hardy, Wright, Heath-Brown & Silverman 2008)

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; Bourbaki 1966, *Elements of mathematics. General topology. Part 2*


### Sequential Dyadic Exponent and Finitely Supported Binary Digit Expansions

`PaperLib.Data.Rat.DyadicExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/DyadicExpansion.lean) · 65 public theorems · 7 definitions · 794 lines

This module develops the canonical sequential exponent expansion and finitely supported binary digit representation of dyadic rational numbers in the open unit interval `Rat.dyadicUnitOpen`:

1. **Canonical sequential dyadic expansions**: existence and uniqueness of a dyadic exponent list evaluating to any `r ∈ Rat.dyadicUnitOpen` (`Rat.existsUnique_isDyadicSeq_dyadicSeqEval_eq`), the totalized canonical expansion `Rat.dyadicSeq`, the explicit equivalence `Rat.dyadicSeqEquiv` between `Rat.dyadicUnitOpen` and `{s : List ℕ // Rat.IsDyadicSeq s}`, and exact formulas on reciprocal powers `1 / 2 ^ n` and dyadic halving `r / 2`.
2. **Leading exponents and structural operations**: the leading dyadic exponent `Rat.dyadicLeadExp`, head-tail decomposition, prefix subtraction under list concatenation, peeling the leading reciprocal power from expansions of length at least `2`, prepending smaller positive exponents, and order reversal `y.dyadicLeadExp ≤ x.dyadicLeadExp` for `x ≤ y` in `Rat.dyadicUnitOpen`.
3. **Finitely supported binary digit sequences**: the `Prop`-valued mixin class `Rat.IsDyadicBinSeq` of `{0, 1}`-valued sequences vanishing at `0` with nonempty finite unit support, the indicator sequence `Rat.dyadicBinSeq`, `[Nontrivial]` positive and negative witnesses, and the last unit index `Rat.dyadicLastIdx`.
4. **Finite binary sums and unconditional real series**: evaluation of `Rat.dyadicSeqEval` as a `Finset` sum on duplicate-free lists, support-cardinality identities, finite binary sum over `Finset.Icc 1 r.dyadicLastIdx`, unique unconditional real `HasSum` representation, and the explicit equivalence `Rat.dyadicBinSeqEquiv` between `Rat.dyadicUnitOpen` and `{b : ℕ → ℕ // Rat.IsDyadicBinSeq b}`.

**Main declarations**

- `Rat.existsUnique_isDyadicSeq_dyadicSeqEval_eq`, `Rat.dyadicSeq`, `Rat.dyadicSeq_eq_iff`, `Rat.IsDyadicSeq.dyadicSeq_dyadicSeqEval`, `Rat.dyadicSeqEquiv`, `Rat.dyadicSeq_one_div_two_pow`, `Rat.dyadicSeq_div_two`: canonical sequential dyadic expansion and bijection with `Rat.IsDyadicSeq`.
- `Rat.dyadicLeadExp`, `Rat.dyadicSeq_eq_cons_tail`, `Rat.sub_dyadicSeqEval_of_dyadicSeq_eq_append`, `Rat.dyadicSeq_sub_one_div_two_pow_of_dyadicSeq_eq`, `Rat.one_div_two_pow_dyadicLeadExp_le`, `Rat.dyadicSeq_one_div_two_pow_add`, `Rat.dyadicLeadExp_le_dyadicLeadExp`: leading exponent, prefix peeling, prepending, and order reversal.
- `Rat.IsDyadicBinSeq`, `Rat.dyadicBinSeq`, `Rat.instNontrivialSubtypeIsDyadicBinSeq`, `Rat.dyadicLastIdx`: dyadic binary digit sequences, indicator construction, non-vacuity witnesses, and last unit index.
- `Rat.sum_toFinset_one_div_two_pow_eq_dyadicSeqEval`, `Rat.eq_sum_Icc_dyadicBinSeq_div_two_pow`, `Rat.hasSum_dyadicBinSeq_div_two_pow`, `Rat.existsUnique_isDyadicBinSeq_hasSum`, `Rat.tsum_dyadicBinSeq_div_two_pow`, `Rat.dyadicBinSeqEquiv`: finite binary sums, unique convergent real binary series, and bijection with `Rat.IsDyadicBinSeq`.

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*


### The Ring of Dyadic Rationals, Canonical Embeddings, Unit Group, and Odd Divisibility

`PaperLib.Data.Rat.DyadicRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/DyadicRing.lean) · 86 public theorems · 6 definitions · 778 lines

This module equips Lean's `Dyadic` type $\mathbb{D} = \mathbb{Z}[1/2]$ with its full Mathlib algebraic, order-theoretic, and arithmetic API. All results are proved unconditionally under standard Lean axioms:

1. **Ordered integral domain structure and canonical embeddings**: injectivity of `Dyadic.toRat` and `Dyadic.toReal`, the `CommRing`, `IsStrictOrderedRing`, `IsDomain`, and `CharZero` instances on `Dyadic` (definitionally compatible with `AddCommGroup Dyadic` and `LinearOrder Dyadic` from `Mathlib.Data.Dyadic.Basic`), bundled ring homomorphisms `Dyadic.toRatRingHom` and `Dyadic.toRealRingHom`, faithful torsion-free `Dyadic`-algebra structures on `ℚ` and `ℝ`, and `Invertible (2 : Dyadic)` with inverse `Dyadic.step 1`.
2. **Range, generated subring, and order density**: characterizations of `Set.range Dyadic.toRat` as fractions $m / 2^k$, integer-scaled powers $m \cdot 2^p$, rationals with `q.den ∣ 2 ^ k` (or `q.den = 2 ^ k`), and `Subring.closure {(2⁻¹ : ℚ)}`, identification of `Set.range Dyadic.toReal` with `Subring.closure {(2⁻¹ : ℝ)}`, and strict order density of `Dyadic` in `ℚ` and `ℝ` together with topological density `Dyadic.denseRange_toReal`.
3. **Unique odd factorization, unit group, invertible matrices, and odd divisibility**: unique factorization $d = m \cdot 2^p$ (`Odd m`) of nonzero dyadic rationals, the signed power-of-two characterization of `IsUnit (d : Dyadic)` via `Dyadic.twoPow` and `|d.toRat| = 2 ^ p`, the determinant criterion for invertible matrices over `Dyadic`, equivalence of divisibility in `Dyadic` and `ℤ` by odd integers (`Dyadic.dvd_intCast_iff_of_odd`), and odd GCD invariance under powers of $2$ (`Dyadic.int_gcd_mul_two_pow_of_odd`, `Dyadic.odd_int_gcd_right`).

**Main definitions**

- `Dyadic.toReal`, `Dyadic.toRatOrderEmbedding`, `Dyadic.toRatRingHom`, `Dyadic.toRealRingHom`: canonical real evaluation, order embedding into `ℚ`, and bundled ring homomorphisms.
- `Dyadic.instIsDomain`, `Dyadic.instCharZero`, `Dyadic.instAlgebraRat`, `Dyadic.instAlgebraReal`, `Dyadic.instFaithfulSMulRat`, `Dyadic.instFaithfulSMulReal`: integral domain, characteristic zero, and faithful torsion-free `Dyadic`-algebra structures on `ℚ` and `ℝ`.
- `Dyadic.step`, `Dyadic.instInvertibleTwo`, `Dyadic.twoPow`: dyadic grid units $2^{-p}$, invertibility of `2 : Dyadic`, and the canonical power-of-two unit family `ℤ → Dyadicˣ`.

**Main results**

- `Dyadic.toRat_injective`, `Dyadic.toReal_injective`: injectivity of the canonical embeddings into `ℚ` and `ℝ`.
- `Dyadic.range_toRat_eq_div_two_pow`, `Dyadic.range_toRat_eq_mul_two_zpow`, `Dyadic.mem_range_toRat_iff_den_dvd_two_pow`, `Dyadic.mem_range_toRat_iff_exists_den_eq_two_pow`, `Dyadic.range_toRat_eq_closure`, `Dyadic.range_toReal_eq_closure`: image and generated-subring characterizations in `ℚ` and `ℝ`.
- `Dyadic.exists_toReal_btwn`, `Dyadic.exists_toRat_btwn`, `Dyadic.denseRange_toReal`: strict order density and topological density of dyadic rationals.
- `Dyadic.eq_and_eq_of_odd_mul_two_zpow`, `Dyadic.existsUnique_odd_mul_two_zpow`, `Dyadic.isUnit_iff_exists_toRat_abs_eq_two_zpow`, `Dyadic.isUnit_iff_exists_eq_twoPow_or_neg`, `Dyadic.isUnit_of_pos_iff`, `Dyadic.isUnit_matrix_iff_exists_toRat_abs_det_eq_two_zpow`: unique odd factorization and unit characterizations in `Dyadic` and matrix rings over `Dyadic`.
- `Dyadic.dvd_intCast_iff_of_odd`, `Dyadic.div_mem_range_toRat_iff_dvd_of_odd`, `Dyadic.exists_toRat_eq_div_iff_dvd_of_odd`, `Dyadic.odd_int_gcd_right`, `Dyadic.int_gcd_mul_two_pow_of_odd`: odd-denominator integrality, divisibility, and GCD invariance.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Dyadic Rational Unit Intervals, Denominator Divisibility, and Sequential Evaluation

`PaperLib.Data.Rat.DyadicUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/DyadicUnit.lean) · 56 public theorems · 4 definitions · 791 lines

This module develops the arithmetic, order-theoretic, and combinatorial foundations of dyadic rational numbers in the open unit interval $\mathbb{Q}_2 = \{k / 2^n \mid 0 < k < 2^n\}$ (`Rat.dyadicUnitOpen`) and half-open unit interval $\mathbb{Q}_2^1 = \mathbb{Q}_2 \cup \{1\}$ (`Rat.dyadicUnitIoc`):

1. **Unit-interval characterizations and Layer-2 bridges**: identification with integer dyadic-grid rationals $m \cdot 2^{-p}$ ($m, p \in \mathbb{Z}$) in $(0, 1)$ and $(0, 1]$ and with `Dyadic.toRat` images of `Set.Ioo (0 : Dyadic) 1` and `Set.Ioc (0 : Dyadic) 1`, and four-way equivalence (`Rat.dyadicUnitOpen_tfae`) linking membership in `Rat.dyadicUnitOpen` to `2^n`-denominator divisibility (`TauCeti.Data.Rat.NumDenDvd`), cyclic dyadic grid subgroups `AddSubgroup.zmultiples` (`TauCeti.Data.Rat.ZMultiples`), and exact positive prime-power denominators `q.den = 2 ^ m`.
2. **Restricted arithmetic closure and complementation**: closure of `Rat.dyadicUnitOpen` under addition when `q + r < 1`, positive subtraction, multiplication, dyadic halving, and unit complementation `1 - r` (with reduced numerator and denominator formulas given by `Rat.num_one_sub` in `TauCeti.Data.Rat.AbcTriple` and `Rat.ofNat_sub_den` in `Mathlib.Data.Rat.Lemmas`).
3. **Archimedean dyadic step bounds and density**: reciprocal power estimates `Archimedean.exists_one_div_two_pow_lt` over any Archimedean linearly ordered semifield, rational step specialization `Rat.exists_add_one_div_two_pow_lt`, and order density of `Rat.dyadicUnitOpen` in `[0, 1]` over any Archimedean linearly ordered field.
4. **Sequential dyadic exponent lists and rational evaluation**: the `Prop`-valued mixin class `Rat.IsDyadicSeq` of nonempty, positive, strictly increasing exponent lists, recursive evaluation `Rat.dyadicSeqEval`, geometric tail bounds, injectivity on strictly increasing lists, and range in `Rat.dyadicUnitOpen`.

**Main declarations**

- `Rat.dyadicUnitOpen`, `Rat.dyadicUnitIoc`, `Rat.dyadicUnitOpen_eq_setOf_exists_int_mul_two_zpow`, `Rat.dyadicUnitIoc_eq_setOf_exists_int_mul_two_zpow`, `Rat.dyadicUnitOpen_eq_image_toRat_Ioo`, `Rat.dyadicUnitIoc_eq_image_toRat_Ioc`: dyadic rational subsets of `(0, 1)` and `(0, 1]` and their integer dyadic-grid and `Dyadic.toRat` interval characterizations.
- `Rat.mem_dyadicUnitOpen_iff_den_dvd_two_pow`, `Rat.mem_dyadicUnitOpen_iff_mem_zmultiples`, `Rat.mem_dyadicUnitOpen_iff_exists_den_eq_two_pow`, `Rat.dyadicUnitOpen_tfae`: denominator divisibility, dyadic `AddSubgroup.zmultiples` grid, and prime-power denominator equivalences.
- `Rat.add_mem_dyadicUnitOpen`, `Rat.sub_mem_dyadicUnitOpen`, `Rat.div_two_mem_dyadicUnitOpen`, `Rat.mul_mem_dyadicUnitOpen`, `Rat.one_sub_mem_dyadicUnitOpen`, `Rat.one_sub_mem_dyadicUnitOpen_iff`: restricted arithmetic closure and unit complementation.
- `Archimedean.exists_one_div_two_pow_lt`, `Rat.exists_add_one_div_two_pow_lt`, `Rat.exists_mem_dyadicUnitOpen_btwn`: Archimedean dyadic step bounds and order density in `[0, 1]`.
- `Rat.IsDyadicSeq`, `Rat.dyadicSeqEval`, `Rat.dyadicSeqEval_lt_one_div_two_pow`, `Rat.dyadicSeqEval_injective_of_pairwise`, `Rat.IsDyadicSeq.dyadicSeqEval_mem_dyadicUnitOpen`: dyadic exponent sequences, rational evaluation, geometric tail bound, injectivity, and unit-open range.

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*


### Carry-Free Addition, Support Isolation, and the Strict Two-Sided Block Order

`PaperLib.Data.Rat.FactorialBlockOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/FactorialBlockOrder.lean) · 63 public theorems · 1 definitions · 903 lines

This module develops carry-free rational addition and bounded `ℕ`-linear combinations on canonical two-sided alternating factorial digits (`PaperLib.Data.Rat.FactorialDigits`), establishes quantitative upward and downward support-isolation bounds controlled by factorials and reciprocal factorials, and constructs the strict two-sided block partial order `Rat.factorialPrec` on `ℚ` together with its finite block-sum preservation laws.

**Main declarations**

- `Rat.isFactorialDigits_sum_of_le`, `Rat.isFactorialDigits_nsmul_of_le`: closure of `Rat.IsFactorialDigits` under coordinatewise-bounded finite sums and `ℕ`-multiples.
- `Rat.factorialDigits_add_of_le`, `Rat.factorialDigits_add_of_disjoint`, `Rat.factorialDigits_sum_of_le`, `Rat.factorialDigits_sum_of_pairwiseDisjoint`, `Rat.factorialDigits_natCast_mul_add_natCast_mul`: binary, finite-sum, and unit-digit linear carry-free digit formulas and support-domain union/invariance laws.
- `Rat.forall_mem_factorialDomPos_intCast_iff_factorial_dvd`, `Rat.abs_lt_one_div_factorial_of_factorialDom`, `Rat.factorialDomPos_eq_empty_and_lt_neg_of_abs_le`, `Rat.factorialDomPos_eq_empty_and_lt_neg_natCast_mul`: upward factorial divisibility and downward reciprocal-factorial support-isolation bounds.
- `Rat.factorialPrec`, `Rat.instIsStrictOrderFactorialPrec`, `Rat.disjoint_factorialDom_of_factorialPrec`, `Rat.min'_factorialDomNeg_sum_of_factorialPrec`, `Rat.factorialPrec_sum_of_max'_lt_min'`, `Rat.factorialPrec_of_lt_of_succ`: strict two-sided block partial order on `ℚ`, concrete witnesses, and binary/finite block-sum preservation.

**Sources**: [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*; [Galambos 1976](https://doi.org/10.1007/bfb0081642), *Representations of Real Numbers by Infinite Series*


### Two-Sided Alternating Factorial Basis and Canonical Digit Representations

`PaperLib.Data.Rat.FactorialDigits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/FactorialDigits.lean) · 100 public theorems · 17 definitions · 1,070 lines

This module formalizes the two-sided alternating factorial representation of rational numbers `ℚ`, establishing bounded finitely supported digit sequences on `ℤ`, reciprocal-factorial telescoping identities and fractional bounds, uniqueness and existence of canonical factorial digits, the canonical bijection with `ℚ`, and support-domain characterizations bridging reduced denominators (`TauCeti.Data.Rat.NumDenDvd`) and cyclic additive subgroups generated by reciprocal factorials (`TauCeti.Data.Rat.ZMultiples`).

**Main declarations**

- `Rat.factorialBasis`, `Rat.IsFactorialDigits`, `Rat.isFactorialDigits_add_of_le`, `Rat.isFactorialDigits_add_of_disjoint`, `Rat.factorialSupportBound`: alternating factorial weights on `ℤ`, bounded digit mixin class (`∀ t : ℤ, d t ≤ t.natAbs`), addition closure, and support bound.
- `Rat.factorialDigitsEval`, `Rat.factorialDigitsEvalAddMonoidHom`, `Rat.factorialDigitsEvalNeg`, `Rat.factorialDigitsEvalPos`, `Rat.factorialDigitsEvalInt`: full, fractional-part, and integer-part evaluations on `ℤ →₀ ℕ`.
- `Rat.div_factorial_succ_eq_sub`, `Rat.sum_Icc_div_factorial_succ`, `Rat.abs_neg_term_le_div_factorial`: reciprocal-factorial telescoping identities and term bound.
- `Rat.factorialDigits`, `Rat.factorialDigitsEquiv`: canonical two-sided alternating factorial digit sequence of `q : ℚ` and canonical equivalence `{d : ℤ →₀ ℕ // IsFactorialDigits d} ≃ ℚ`.
- `Rat.factorialDom`, `Rat.factorialDomNeg`, `Rat.factorialDomPos`, `Rat.den_dvd_factorial_iff_forall_mem_factorialDomNeg`, `Rat.mem_zmultiples_inv_factorial_iff_forall_mem_factorialDomNeg`, `Rat.den_dvd_factorial_tfae`: factorial support domains and three-way equivalence for `q.den ∣ N!` and `q ∈ ℤ · (N!)⁻¹`.

**Sources**: [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*; [Galambos 1976](https://doi.org/10.1007/bfb0081642), *Representations of Real Numbers by Infinite Series*; [Serbenyuk 2017](https://doi.org/10.15407/mag13.01.057), *Continuous Functions with Complicated Local Structure Defined in Terms of Alternating Cantor Series Representation of Numbers*


### Outward-Rounded Rational and Scaled Fixed-Point Interval Arithmetic

`PaperLib.Data.Rat.Interval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/Interval.lean) · 84 public theorems · 45 definitions · 968 lines

Computable, verified real-number enclosure interval arithmetic in two complementary representations, together with decidable 1D and 2D rational domain coverage checkers:

1. **Exact rational intervals (`RatInterval`)**: closed intervals `[lo, hi]` with rational endpoints and invariant `lo ≤ hi`, enclosing reals via `RatInterval.mem`, with exact interval arithmetic (`singleton`, `add`, `neg`, `sub`, `mul`, `inv?`, `div?`, `pow`, `min`, `max`, `posPart`, `abs`), widening (`mem_of_le`), and rational-exponent power enclosure lemmas (`mem_rpow_of_pow_le`, `mem_rpow_neg_of_pow_le`).
2. **Proof-free integer-scaled fixed-point intervals (`ScaledInterval`)**: proof-free pairs `⟨lo, hi⟩ : ℤ × ℤ` representing `[lo / S, hi / S]` at scale `S : ℕ` for fast kernel reduction (`by decide`). Provides outward-rounded integer division (`floorDiv`, `ceilDiv`), structurally recursive integer $q$-th roots (`natRootFloor`, `natRootCeil`), outward-rounded operations (`ofRat`, `ofInt`, `add`, `neg`, `sub`, `mul`, `inv?`, `div?`, `sq`, `pow`, `min`, `max`, `posPart`, `abs`, `sqrt?`, `rpowRat?`), and decidable order predicates (`isPos`, `isNonneg`, `isNeg`, `lt`), each with a real-enclosure soundness theorem.
3. **Rational domain coverage checkers (`Rat.coversIcc`, `Rat.coversBox`)**: decidable boolean checkers verifying 1D segment coverage of `[a, b]` and 2D strip coverage of `[a, b] × [c, d]`, with soundness theorems `Rat.mem_of_coversIcc` and `Rat.mem_of_coversBox`.

**Main declarations**

- `RatInterval`, `RatInterval.mem`, `RatInterval.mem_lo`, `RatInterval.mem_hi`, `RatInterval.nonempty`, `RatInterval.mem_of_le`, `RatInterval.singleton`, `RatInterval.add`, `RatInterval.neg`, `RatInterval.sub`, `RatInterval.mul`, `RatInterval.inv?`, `RatInterval.div?`, `RatInterval.pow`, `RatInterval.min`, `RatInterval.max`, `RatInterval.posPart`, `RatInterval.abs`, `RatInterval.mem_rpow_of_pow_le`, `RatInterval.mem_rpow_neg_of_pow_le`.
- `ScaledInterval`, `ScaledInterval.mem`, `ScaledInterval.floorDiv`, `ScaledInterval.ceilDiv`, `ScaledInterval.natRootFloor`, `ScaledInterval.natRootCeil`, `ScaledInterval.ofRat`, `ScaledInterval.ofInt`, `ScaledInterval.add`, `ScaledInterval.neg`, `ScaledInterval.sub`, `ScaledInterval.mul`, `ScaledInterval.inv?`, `ScaledInterval.div?`, `ScaledInterval.sq`, `ScaledInterval.pow`, `ScaledInterval.min`, `ScaledInterval.max`, `ScaledInterval.posPart`, `ScaledInterval.abs`, `ScaledInterval.sqrt?`, `ScaledInterval.rpowRat?`, `ScaledInterval.isPos`, `ScaledInterval.isNonneg`, `ScaledInterval.isNeg`, `ScaledInterval.lt`.
- `Rat.coversIcc`, `Rat.mem_of_coversIcc`, `Rat.coversBox`, `Rat.mem_of_coversBox`.

**Sources**: [Moore, Kearfott & Cloud 2009](https://doi.org/10.1137/1.9780898717716), *Introduction to Interval Analysis*; [Neumaier 1990](https://doi.org/10.1017/cbo9780511526473), *Interval Methods for Systems of Equations*; [Tucker 2011](https://doi.org/10.1515/9781400838974), *Validated Numerics: A Short Introduction to Rigorous Computations*


### Repeating Base-`b` Radix Expansions of Rational Numbers

`PaperLib.Data.Rat.RadixExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Rat/RadixExpansion.lean) · 71 public theorems · 9 definitions · 1,009 lines

Flags: 1 formalization caveat

This module formalizes repeating base-`b` positional radix expansions of rational numbers $x \in \mathbb{Q}$ in integer bases $b \ge 2$:

1. **Fractional remainders and digits**: recursive remainder sequence `Rat.radixRem` ($r_0(b, x) = \{x\}$, $r_{k+1}(b, x) = \{b \, r_k(b, x)\}$) and base-`b` digit sequence `Rat.radixDigit` ($d_k(b, x) = |\lfloor b \, r_k(b, x) \rfloor|$), digit and remainder bounds, closed-form shift and floor-modulo formulas $r_k(b, x) = \{b^k x\}$ and $d_k(b, x) = |\lfloor b^{k+1} x \rfloor \bmod b|$, and integer quotient specialization $d_k(b, q / p) = \lfloor b^{k+1} q / p \rfloor \bmod b$.
2. **Finite telescoping identity and real series convergence**: the exact rational decomposition $x = \lfloor x \rfloor + \sum_{k=0}^{N-1} d_k(b, x) / b^{k+1} + r_N(b, x) / b^N$ and unconditional real `HasSum` / `tsum` convergence.
3. **Terminating expansions, $b$-coprime denominator reduction, and multiplicative order**: characterization of terminating expansions (`Rat.IsTerminatingRadix`) via vanishing remainders, $b^N$-divisibility of `x.den`, and triviality of the $b$-coprime part `Rat.radixCoprimePart`, eventual periodicity equivalence with $\mathrm{den}(x) \mid b^s (b^T - 1)$, identification of the base-`b` period set `Rat.radixPeriodSet` with multiples of $\mathrm{ord}_{\mathrm{den}(x)^{(b)}}(b)$, exact period equality `Rat.repeatingCycleLen_eq_orderOf`, reduced-fraction period invariance, and coprime LCM and divisibility laws.
4. **Preperiod, repetend, and the rational repetend identity**: minimal preperiod `Rat.radixPreperiod`, repetend `Rat.repetend`, vanishing on terminating rationals, the exact rational identity $b^s x = \lfloor b^s x \rfloor + c_b(x) / (b^T - 1)$, unit-fraction formulas for $\gcd(p, b) = 1$ with $p \ge 2$, and concrete base-$10$ evaluations on $1/7$ and $1/2$.

**Main definitions**

- `Rat.radixRem`: recursive fractional base-`b` remainder sequence $r_k(b, x) = \{b^k x\}$.
- `Rat.radixDigit`: $k$-th fractional base-`b` digit $d_k(b, x) = |\lfloor b \, r_k(b, x) \rfloor|$.
- `Rat.IsTerminatingRadix`: predicate that the base-`b` digit sequence of $x$ is eventually zero.
- `Rat.radixCoprimePart`: the $b$-coprime part $n^{(b)} = n / \prod_{p \mid b} p^{v_p(n)}$ of $n \in \mathbb{N}$.
- `Rat.radixPeriodSet`: the set $\mathcal{P}_b(x)$ of positive eventual periods of the base-`b` digits of $x$.
- `Rat.repeatingCycleLen`: repeating base-`b` cycle length $l_b(x)$ ($1$ if terminating, $\min \mathcal{P}_b(x)$ otherwise).
- `Rat.radixPreperiod`: minimal preperiod $s_b(x)$ from which the base-`b` digits repeat with period $l_b(x)$.
- `Rat.repetend`: integer value $c_b(x)$ of the repeating block of length $l_b(x)$ starting at $s_b(x)$.

**Main results**

- `Rat.radixDigit_lt`, `Rat.mul_radixRem_eq`, `Rat.radixRem_eq_fract_pow_mul`, `Rat.radixDigit_eq_floor_mod`, `Rat.radixDigit_natCast_div`: digit bounds, Euclidean step recurrence, and closed-form remainder and floor-modulo formulas.
- `Rat.eq_floor_add_sum_radixDigit_add_radixRem`, `Rat.hasSum_radixDigit`, `Rat.cast_eq_floor_add_tsum_radixDigit`, `Rat.hasSum_radixDigit_shift`: finite telescoping identity and unconditional real series convergence.
- `Rat.forall_ge_radixDigit_add_eq_iff_radixRem_eq`, `Rat.radixRem_add_eq_iff_den_dvd`, `Rat.isTerminatingRadix_iff_exists_radixRem_eq_zero`, `Rat.isTerminatingRadix_iff_den_dvd_pow`, `Rat.isTerminatingRadix_iff_radixCoprimePart_eq_one`: periodicity and terminating-expansion characterizations.
- `Rat.mem_radixPeriodSet_iff_orderOf_dvd`, `Rat.repeatingCycleLen_eq_orderOf`, `Rat.repeatingCycleLen_one_div_of_coprime`, `Rat.repeatingCycleLen_div_eq_of_coprime`, `Rat.repeatingCycleLen_one_div_mul_of_coprime`, `Rat.repeatingCycleLen_one_div_dvd_of_dvd`: multiplicative-order characterization and arithmetic laws for the repeating cycle length.
- `Rat.pow_mul_eq_floor_add_repetend_div`, `Rat.one_div_eq_repetend_div_of_coprime`, `Rat.mul_repetend_one_div_eq_of_coprime`, `Rat.repetend_one_div_eq_div_of_coprime`, `Rat.repetend_one_div_pos_of_coprime`: exact rational repetend identity and unit-fraction formulas.
- `Rat.repeatingCycleLen_ten_one_div_seven`, `Rat.repetend_ten_one_div_seven`, `Rat.repeatingCycleLen_ten_one_div_two`, `Rat.repetend_ten_one_div_two`, `Rat.not_isTerminatingRadix_ten_one_div_seven`: concrete base-$10$ evaluations.

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*


