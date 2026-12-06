# Partition

Area `PaperLib.Combinatorics.Partition` of DeepMind's PaperLib: 13 modules, 401 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Boltzmann` | 30 | Boltzmann Measures on Integer Partitions |
| `ColoredAsymptotic` | 21 | Saddle-Point Asymptotics for $t$-Colored Partitions and the Hardy–Ramanujan Formula |
| `DistinctUnimodal` | 17 | Distinct-Parts Generating Polynomials and Unimodality |
| `EulerLog` | 21 | Euler Partition Generating Function: Logarithmic Series, Circle Decay, and Fourier Inversion |
| `EulerSaddle` | 6 | Saddle-Point Asymptotics and Uniform Partition Ratio Bounds |
| `LogAsymptotic` | 18 | Boltzmann Log-Partition Function and Weak Hardy–Ramanujan Asymptotics |
| `MultiPartition` | 35 | Multi-Partitions, Lagrange–Vandermonde Box Isolation, and Inductive Raising-Operator Spanning |
| `PartMultiplicity` | 54 | Part Multiplicities, the Fine–Stanley Identity, and Sign-Reversing Involutions |
| `Restricted` | 42 | Subset-Restricted Partitions, Fixed-Length Bounds, and Extremal Asymptotics |
| `SaddlePoint` | 24 | Saddle-Point Moments, Asymptotics, and Cosine-Sum Lower Bounds for Partitions |
| `SunConjecture` | 41 | Unitless Partitions, Strict Growth, and Sun's Perfect-Power Conjecture |
| `TruncatedRegularConjectures` | 87 | Truncated Linear Inequality Conjectures for Regular and Distinct Partitions |
| `UpperBound` | 5 | Monotonicity, Sub-Fibonacci Bounds, and Apostol's Upper Bound for Partition Numbers |

### Boltzmann Measures on Integer Partitions

`PaperLib.Combinatorics.Partition.Boltzmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/Boltzmann.lean) · 30 public theorems · 6 definitions · 801 lines

Flags: 2 formalization caveats

Fristedt's (1993) Boltzmann conditioning device for integer partitions on `Σ n : ℕ, Nat.Partition n`: Euler's partition product, Boltzmann and uniform measures with exact conditioning, independent geometric part multiplicities, weighted characteristic products, and lattice Fourier inversion.

**Main declarations**

- `Nat.Partition.boltzmannZ`, `boltzmannZ_pos`, `multipliable_boltzmannZ`, `hasSum_boltzmannWeight_exp`, `tsum_card_partition_mul_exp`: Euler's partition product.
- `Nat.Partition.boltzmannMeasure`, `uniformMeasure`, `cond_boltzmannMeasure_size_comap_eq_uniform`, `cond_integral_boltzmannMeasure_size`: Boltzmann/uniform measures and exact conditioning.
- `Nat.Partition.multiplicity`, `multiplicity_zero`, `multiplicity_eq_zero_of_lt`, `sum_toFinset_mul_multiplicity`, `hasLaw_multiplicity_boltzmannMeasure`, `iIndepFun_multiplicity_boltzmannMeasure`: independent geometric part multiplicities.
- `Nat.Partition.boltzmannCharFunFactor_ne_zero`, `multipliable_boltzmannCharFunFactor`, `integral_exp_weighted_boltzmannMeasure`, `integral_size_eq_fourier_inversion`: characteristic product and lattice Fourier inversion.
- `Nat.Partition.boltzmannMeasure_nonvacuity_witness`: non-vacuity witness for `boltzmannMeasure 1`.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.Boltzmann: Fristedt's Boltzmann conditioning measure on integer partitions, Euler's partition product, independent geometric part multiplicities, and lattice Fourier inversion. (33 declarations; Fristedt 1993; Vershik 1996; Erdős & Lehner 1941)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Fristedt 1993](https://doi.org/10.1090/s0002-9947-1993-1094553-1), *The Structure of Random Partitions of Large Integers*; [Vershik 1996](https://doi.org/10.1007/bf02509449), *Statistical mechanics of combinatorial partitions, and their limit shapes*; [Erdős & Lehner 1941](https://doi.org/10.1215/s0012-7094-41-00826-8), *The distribution of the number of summands in the partitions of a positive integer*


### Saddle-Point Asymptotics for $t$-Colored Partitions and the Hardy–Ramanujan Formula

`PaperLib.Combinatorics.Partition.ColoredAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/ColoredAsymptotic.lean) · 21 public theorems · 8 definitions · 1,479 lines

Flags: 2 formalization caveats

This module proves, under standard Lean axioms, the quantitative saddle-point asymptotic formula with relative error $O(m^{-1/2})$ for `Combinatorics.weightedPartitionCount (fun _ ↦ t) m` ($t \ge 1$), together with explicit specializations to $t = 1$ (Hardy–Ramanujan's asymptotic for `Fintype.card n.Partition`), $t = 2$, and $t = 3$.

**Public declarations** (extracted from source; the module docstring lists none)

`coloredPartitionMainTerm`, `coloredPartitionMainTerm_def`, `coloredPartitionMainTerm_zero_left`, `coloredPartitionMainTerm_zero_right`, `coloredPartitionMainTerm_pos`, `coloredPartitionMainTerm_one`, `coloredPartitionMainTerm_two`, `coloredPartitionMainTerm_three`, `isBigO_weightedPartitionCount_const_sub`, `isEquivalent_weightedPartitionCount_const`, `exists_relError_weightedPartitionCount_const`, `isBigO_relError_rpow_neg_quarter_add`, `isBigO_weightedPartitionCount_const_two_sub`, `isBigO_weightedPartitionCount_const_three_sub`, `weightedPartitionCount_const_two_two`, `hardyRamanujanMainTerm`, `hardyRamanujanMainTerm_def`, `hardyRamanujanMainTerm_zero`, `hardyRamanujanMainTerm_pos`, `hardyRamanujanMainTerm_eq_coloredPartitionMainTerm_one`, `isBigO_card_partition_sub`, `isEquivalent_card_partition`, `exists_relError_card_partition`

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.ColoredAsymptotic: quantitative saddle-point asymptotics for multicolored integer partitions and the Hardy-Ramanujan asymptotic formula. (22 declarations; Hardy & Ramanujan 1918; Meinardus 1953; Rademacher 1938)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulaae in Combinatory Analysis*; [Meinardus 1953](https://doi.org/10.1007/bf01180268), *Asymptotische Aussagen über Partitionen*; [Rademacher 1938](https://doi.org/10.1112/plms/s2-43.4.241), *On the Partition Function p(n)*


### Distinct-Parts Generating Polynomials and Unimodality

`PaperLib.Combinatorics.Partition.DistinctUnimodal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/DistinctUnimodal.lean) · 17 public theorems · 10 definitions · 974 lines

This module develops the distinct-parts generating polynomial `Polynomial.distinctPartsPoly R m := ∏ i ∈ Finset.Icc 1 m, (1 + X ^ i)` over commutative semirings, its combinatorial interpretations via subset sums and integer partitions into distinct bounded parts, its palindromicity and self-reciprocity, Proctor's type-$B_m$ linear-algebraic proof of the Dynkin–Hughes–Proctor unimodality theorem, and the extension to products `∏ i ∈ Finset.Icc 1 m, (1 + X ^ i) ^ e i` with nonincreasing exponent sequences via the Andrews–Stanley product theorem:

- Algebraic, combinatorial, and reciprocal API for `Polynomial.distinctPartsPoly`: zero/successor recurrences, coefficient mapping, constant term, monicity, degree `m * (m + 1) / 2` over nontrivial commutative semirings, evaluation `2 ^ m` at `1`, subset-sum and `Nat.Partition` enumerative formulas, `IsPalindromicAt`, and `IsSelfReciprocal`.
- The Dynkin–Hughes–Proctor theorem (`Polynomial.isLefschetzAt_distinctPartsPoly`, `Polynomial.isUnimodalFin_distinctPartsPoly`) over any ordered commutative semiring, proved via type-$B_m$ raising and lowering operators on `Finset (Fin m) → ℝ`, the principal $\mathfrak{sl}_2$ sum-of-squares identity on homogeneous weight subspaces, and dimension monotonicity from `LinearMap.finrank_le_finrank_of_injective`.
- Unimodality of `∏ i ∈ Finset.Icc 1 m, (1 + X ^ i) ^ e i` for antitone exponents `e` on `Finset.Icc 1 m` (`Polynomial.isLefschetzAt_prod_one_add_X_pow_of_antitone`), together with a concrete example (`distinctPartsPoly ℤ 4` at degree `10`) and a counterexample (`(1 + X) * (1 + X ^ 3)` at degree `4`) showing sharpness of exponent monotonicity.

**Main declarations**

- `Polynomial.distinctPartsPoly`: generating polynomial `∏ i ∈ Finset.Icc 1 m, (1 + X ^ i)`.
- `Polynomial.natDegree_distinctPartsPoly`, `Polynomial.monic_distinctPartsPoly`, `Polynomial.eval_one_distinctPartsPoly`: degree, monicity, and evaluation at `1`.
- `Polynomial.coeff_distinctPartsPoly_eq_card_powerset`, `Polynomial.coeff_distinctPartsPoly_eq_card_partition`: subset-sum and distinct-parts partition interpretations of `(distinctPartsPoly R m).coeff k`.
- `Polynomial.isPalindromicAt_distinctPartsPoly`, `Polynomial.isSelfReciprocal_distinctPartsPoly`: palindromicity at `m * (m + 1) / 2` and self-reciprocity.
- `Polynomial.isLefschetzAt_distinctPartsPoly`, `Polynomial.isUnimodalFin_distinctPartsPoly`: the Dynkin–Hughes–Proctor unimodality theorem over ordered commutative semirings.
- `Polynomial.isLefschetzAt_prod_one_add_X_pow_of_antitone`: Lefschetz unimodality of `∏ i ∈ Finset.Icc 1 m, (1 + X ^ i) ^ e i` for nonincreasing exponent sequences.
- `Polynomial.isLefschetzAt_ten_distinctPartsPoly_four`, `Polynomial.not_isLefschetzAt_four_one_add_X_mul_one_add_X_cube`: concrete degree-`10` example and exponent-monotonicity sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.DistinctUnimodal: distinct-parts generating polynomials, Proctor's linear-algebraic proof of Dynkin-Hughes-Proctor unimodality, and antitone exponent product unimodality. (17 declarations; Stanley 1980; Proctor 1982)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 1980](https://doi.org/10.1137/0601021), *Weyl Groups, the Hard Lefschetz Theorem, and the Sperner Property*; [Proctor 1982](https://doi.org/10.1080/00029890.1982.11995524), *Solution of Two Difficult Combinatorial Problems with Linear Algebra*


### Euler Partition Generating Function: Logarithmic Series, Circle Decay, and Fourier Inversion

`PaperLib.Combinatorics.Partition.EulerLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/EulerLog.lean) · 21 public theorems · 6 definitions · 1,281 lines

Flags: 3 formalization caveats

Establishes the elementary analytic foundation for Euler's integer-partition generating function $P(z) = \sum_{n = 0}^\infty p(n) z^n = \exp(L_1(z))$ on the open unit disc $|z| < 1$, requiring no modular forms or Dedekind eta function, under standard Lean axioms only.

**Main declarations**

- `Nat.Partition.eulerLog`, `Nat.Partition.eulerLog_def`, `Nat.Partition.eulerEval`, `Nat.Partition.eulerEval_def`: the logarithmic generating series $L_1(z) = \sum_{m \ge 1} \frac{\sigma_1(m)}{m} z^m$ and partition generating series $P(z) = \sum_{n \ge 0} p(n) z^n$.
- `Nat.Partition.analyticOnNhd_eulerLog`, `Nat.Partition.im_eulerLog_ofReal`, `Nat.Partition.eulerEval_eq_exp`, `Nat.Partition.re_eulerEval_pos`, `Nat.Partition.im_eulerEval_ofReal`: analyticity on the open unit disc and the exponential identity $P(z) = \exp(L_1(z))$.
- `Nat.Partition.norm_eulerEval_le`: exact closed-form circle decay inequality on $\|P(r e^{i\theta})\|$.
- `Nat.Partition.eulerMean`, `Nat.Partition.eulerMean_def`, `Nat.Partition.eulerVar`, `Nat.Partition.eulerVar_def`, `Nat.Partition.deriv_eulerLog_circle_zero`, `Nat.Partition.iteratedDeriv_two_eulerLog_circle_zero`, `Nat.Partition.norm_iteratedDeriv_three_eulerLog_circle_le`, `Nat.Partition.norm_eulerLog_circle_sub_quad_le`: tilted cumulant series, uniform $O((1 - r)^{-4})$ third-derivative bound, and quadratic Taylor approximation along circles.
- `Nat.Partition.card_partition_mul_pow_eq_integral`: lattice Fourier inversion expressing $p(m) r^m$ as a circle integral of $P(r e^{i\theta})$.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.EulerLog: analyticity, logarithmic divisor series, tilted cumulants, circle decay bounds, and Cauchy-Fourier inversion for Euler's partition generating function. (21 declarations; Hayman 1956; Erdős 1942; Hardy & Ramanujan 1918)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Erdős 1942](https://doi.org/10.2307/1968802), *On an Elementary Proof of Some Asymptotic Formulas in the Theory of Partitions*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulaae in Combinatory Analysis*


### Saddle-Point Asymptotics and Uniform Partition Ratio Bounds

`PaperLib.Combinatorics.Partition.EulerSaddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/EulerSaddle.lean) · 6 public theorems · 2 definitions · 1,489 lines

Develops the elementary Hayman saddle-point analysis of Euler's integer-partition generating function on the open unit disc, building on `PaperLib.Combinatorics.Partition.EulerLog` under standard Lean axioms only (requiring no modular forms or Dedekind eta function).

**Main declarations**

- `Nat.Partition.exists_abs_eulerMean_sub_le`, `Nat.Partition.tendsto_eulerVar_mul_pow`: quantitative asymptotics $a(e^{-d}) = \pi^2 / (6 d^2) + O(d^{-1})$ and $d^3 b(e^{-d}) \to \pi^2 / 3$ as $d \searrow 0$.
- `Nat.Partition.exists_integral_norm_eulerEval_le`: $L^1$ circle-integral bound $\int_{-\pi}^{\pi} \|P(r e^{i\theta})\|\, d\theta \le C\,\mathrm{Re}(P(r)) / \sqrt{b(r)}$ as $r \nearrow 1$.
- `Nat.Partition.card_partition_div_uniform_cutoff`: uniform ratio asymptotic $p(n - s) / p(n) = (1 + o(1)) e^{-s \pi / \sqrt{6 n}}$ uniformly for $0 \le s \le n^{2/3}$.
- `Nat.Partition.card_partition_div_le_two_mul_exp`, `Nat.Partition.exists_card_partition_div_le_exp`: global exponential upper bound $p(n - s) / p(n) \le C e^{-s \pi / \sqrt{6 n}}$ for all $s \le n$.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.EulerSaddle: Hayman saddle-point circle asymptotics and uniform exponential partition ratio bounds without modular forms. (6 declarations; Hayman 1956; Erdős 1942; DeSalvo & Pak 2014)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Erdős 1942](https://doi.org/10.2307/1968802), *On an Elementary Proof of Some Asymptotic Formulas in the Theory of Partitions*; [DeSalvo & Pak 2014](https://doi.org/10.1007/s11139-014-9599-y), *Log-concavity of the partition function*


### Boltzmann Log-Partition Function and Weak Hardy–Ramanujan Asymptotics

`PaperLib.Combinatorics.Partition.LogAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/LogAsymptotic.lean) · 18 public theorems · 1 definitions · 1,243 lines

This module establishes the monotonicity and small-size evaluations of the integer partition function `p(n) = Fintype.card (Nat.Partition n)`, the series representation and small-parameter Riemann-sum asymptotic `t log Z(t) → π² / 6` (`t → 0⁺`) of Euler's partition generating function `Nat.Partition.boltzmannZ`, the explicit Hardy–Ramanujan upper bound `p(n) ≤ exp(π √(2n / 3))`, and the weak Hardy–Ramanujan asymptotic `log p(n) ~ π √(2n / 3)` via Chebyshev concentration of `Nat.Partition.boltzmannMeasure` at the calibrated saddle point `Nat.Partition.saddlePoint`.

**Main declarations**

- `Nat.Partition.card_partition_mono`, `Nat.Partition.card_partition_two`, `Nat.Partition.card_partition_three`, `Nat.Partition.two_le_card_partition`, `Nat.Partition.log_card_partition_pos`: monotonicity and strict positivity of partition counts.
- `Nat.Partition.log_boltzmannZ`, `Nat.Partition.integrableOn_neg_log_one_sub_exp_neg`, `Nat.Partition.integral_Ioi_neg_log_one_sub_exp_neg`, `Nat.Partition.mul_log_boltzmannZ_le`, `Nat.Partition.integral_Ioi_le_mul_log_boltzmannZ`, `Nat.Partition.tendsto_mul_log_boltzmannZ`: series expansion, integral evaluation, Riemann-sum bounds, and `t → 0⁺` limit of `t log Z(t)`.
- `Nat.Partition.card_partition_le_exp`, `Nat.Partition.log_card_partition_le`: explicit Hardy–Ramanujan upper bounds valid for all `n : ℕ`.
- `Nat.Partition.tendsto_log_card_partition_div_sqrt`, `Nat.Partition.isEquivalent_log_card_partition`, `Nat.Partition.tendsto_log_card_partition_floor_div`, `Nat.Partition.tendsto_log_card_partition_floor_mul_div`: weak Hardy–Ramanujan log-asymptotics.
- `Nat.Partition.logAsymptotic_nonvacuity_witness`: concrete non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.LogAsymptotic: monotonicity, Riemann-sum asymptotics of the Boltzmann log-partition function, and weak Hardy-Ramanujan logarithmic asymptotics. (18 declarations; Erdős 1942; Hardy & Ramanujan 1918; Fristedt 1993)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Andrews & Eriksson 2004](https://doi.org/10.1017/cbo9781139167239), *Integer Partitions*; [Erdős 1942](https://doi.org/10.2307/1968802), *On an Elementary Proof of Some Asymptotic Formulas in the Theory of Partitions*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulaae in Combinatory Analysis*; [Fristedt 1993](https://doi.org/10.1090/s0002-9947-1993-1094553-1), *The Structure of Random Partitions of Large Integers*


### Multi-Partitions, Lagrange–Vandermonde Box Isolation, and Inductive Raising-Operator Spanning

`PaperLib.Combinatorics.Partition.MultiPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/MultiPartition.lean) · 35 public theorems · 10 definitions · 715 lines

Flags: 1 formalization caveat

This module develops the combinatorics of $r$-partitions (`MultiPartition r := Fin r → YoungDiagram`), the Lagrange–Vandermonde box-isolation theorem over arbitrary fields, and the inductive raising-operator spanning and dual lowering-operator separation theorems on $r$-partition-indexed vector spaces.

**Main declarations**

- `MultiPartition`, `MultiPartition.size`, `MultiPartition.empty`, `MultiPartition.size_empty`, `MultiPartition.size_eq_zero_iff`, `MultiPartition.HasSingleBoxAdd`, `MultiPartition.HasSingleBoxAdd.size_eq_succ`, `MultiPartition.singleBoxExtensions`, `MultiPartition.mem_singleBoxExtensions_iff`, `MultiPartition.finite_singleBoxExtensions`, `MultiPartition.boxWeight`
- `MultiPartition.lagrangeIsolationPoly`, `MultiPartition.mem_span_positivePowerSum_of_inj_ne_zero`: Lagrange interpolation with zero constant term isolating each individual vector $v_{i_0}$ from positive power sums $\sum_j w_j^m v_j$ ($1 \le m \le |\iota|$).
- `MultiPartition.raisingWord`, `MultiPartition.loweringWord`, `MultiPartition.mem_span_raisingWord_of_singleBoxAdd`, `MultiPartition.eq_of_forall_loweringWord_eq`: inductive spanning of degree-$d$ subspaces by positive-mode raising words and dual uniqueness under adjoint lowering words with nondegenerate bilinear pairings.
- `MultiPartition.exists_singleBoxAdd_r2_d2`: concrete nontrivial witness for $r = 2$, $d = 2$ with distinct nonzero box weights and explicit degree-2 basis isolation.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.MultiPartition: combinatorics of r-partitions, Lagrange-Vandermonde box isolation, and inductive raising and lowering operator spanning. (35 declarations; Ariki & Koike 1994; Brundan & Kleshchev 2009; Fayers 2005)

**Sources**: [Mathas 1999](https://doi.org/10.1090/ulect/015), *Iwahori-Hecke Algebras and Schur Algebras of the Symmetric Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Ariki & Koike 1994](https://doi.org/10.1006/aima.1994.1057), *A Hecke Algebra of (Z/rZ)Sn and Construction of Its Irreducible Representations*; [Brundan & Kleshchev 2009](https://doi.org/10.1007/s00222-009-0204-8), *Blocks of cyclotomic Hecke algebras and Khovanov-Lauda algebras*; [Fayers 2005](https://doi.org/10.1016/j.aim.2005.07.017), *Weights of multipartitions and representations of Ariki–Koike algebras*


### Part Multiplicities, the Fine–Stanley Identity, and Sign-Reversing Involutions

`PaperLib.Combinatorics.Partition.PartMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/PartMultiplicity.lean) · 54 public theorems · 10 definitions · 726 lines

This module develops multiset surgery operations on integer partitions (`Nat.Partition`), part-multiplicity totals across unrestricted and lower-threshold-restricted partitions, the multi-copy part-removal bijection, the Fine–Stanley theorem equating total occurrences of part `k` with total frequent distinct part counts across `Nat.Partition n`, and the cancellation principle for sign-reversing involutions on finite sets.

**Main declarations**

- `Nat.Partition.add`, `Nat.Partition.replicateParts`: direct sum of integer partitions via multiset sum of parts, and the uniform block `(k^m)` of `m` copies of `k`.
- `Nat.Partition.partitionWithCountGeEquiv`, `Nat.Partition.card_filter_count_ge_eq_card_partition`: bijection removing `m` copies of a positive part `k` from `{p : n.Partition // m ≤ p.parts.count k}` onto `(n - m * k).Partition`.
- `Nat.Partition.upperPartition`, `Nat.Partition.lowerPartition`, `Nat.Partition.upper_add_lower_sum`, `Nat.Partition.upper_parts_add_lower_parts`: threshold decomposition of `p : n.Partition` at cutoff `r : ℕ` into parts `≥ r` and parts `< r`.
- `Nat.Partition.partCount`, `Nat.Partition.frequentDistinctCount`, `Nat.Partition.partCountSum`, `Nat.Partition.restrictedPartCountSum`, `Nat.Partition.partCountSum_eq_sum_card_partition`, `Nat.Partition.sum_mul_partCountSum`: part multiplicities, frequent distinct part counts, part-multiplicity sums, partition-count expansion, and total-size identity.
- `Nat.Partition.fineStanleyEquiv`, `Nat.Partition.sum_partCount_eq_sum_frequentDistinctCount`, `Nat.Partition.sum_count_parts_eq_sum_card_filter_count_ge`: explicit block-exchange bijection and the Fine–Stanley identity, together with concrete evaluations `Nat.Partition.card_partition_four` and `Nat.Partition.partCountSum_one_four`.
- `Finset.sum_eq_card_fixedPoints_of_signReversing`, `Finset.sum_eq_zero_of_fixedPointFree_signReversing`: cancellation principle for sign-reversing involutions on finite sets.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.PartMultiplicity: part-multiplicity totals, threshold partition decompositions, the Fine-Stanley block-exchange identity, and sign-reversing involutions. (54 declarations; Gessel & Viennot 1985; Erdős & Lehner 1941)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Andrews & Eriksson 2004](https://doi.org/10.1017/cbo9781139167239), *Integer Partitions*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*; [Erdős & Lehner 1941](https://doi.org/10.1215/s0012-7094-41-00826-8), *The distribution of the number of summands in the partitions of a positive integer*


### Subset-Restricted Partitions, Fixed-Length Bounds, and Extremal Asymptotics

`PaperLib.Combinatorics.Partition.Restricted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/Restricted.lean) · 42 public theorems · 3 definitions · 1,449 lines

This module develops subset-restricted partition counts (`Nat.Partition.restrictedCount`), fixed-length partition counts (`Nat.Partition.exactPartsCount`), initial-segment extremality, and quantitative Szekeres and Dixmier–Nicolas logarithmic asymptotics:

- **Subset-restricted counts (`restrictedCount`)**: basic evaluations, subset and additive-shift monotonicity, disjoint convolution $p_{A \cup B}(n) = \sum_{j=0}^{n} p_A(j) p_B(n - j)$, and polynomial upper bounds $(n + 1)^{|A \setminus \{0\}|}$ and $(n + 1)^{\lfloor n / L \rfloor}$.
- **Fixed-length counts (`exactPartsCount`) and Ferrers conjugation**: stars-and-bars counts for weak/positive compositions, $\binom{n - 1}{k - 1} \le k!\, p_k(n) \le \binom{n + \binom{k}{2} - 1}{k - 1}$, $p_{\{1, \dots, k\}}(n) = p_k(n + k)$, and part shifts.
- **Initial-segment extremality and asymptotics**: initial segments maximize $p_A(n)$ for fixed $|A \setminus \{0\}|$, yielding uniform Szekeres and Dixmier–Nicolas $\sqrt{n}$-scale bounds.

**Main declarations**

- `Nat.Partition.restrictedCount`, `Nat.Partition.restrictedCount_eq_card_restricted`, `Nat.Partition.restrictedCount_union_eq_sum`, `Nat.Partition.restrictedCount_insert_one_eq_sum`, `Nat.Partition.restrictedCount_le_pow_ncard`, `Nat.Partition.restrictedCount_le_pow_div`.
- `Nat.Partition.exactPartsCount`, `Nat.Partition.ncard_weakCompositions_fin`, `Nat.Partition.ncard_posCompositions_fin`, `Nat.Partition.choose_le_factorial_mul_exactPartsCount`, `Nat.Partition.factorial_mul_exactPartsCount_le_choose`, `Nat.Partition.restrictedCount_Icc_one_eq_card_parts_le`, `Nat.Partition.restrictedCount_Icc_one_eq_exactPartsCount`, `Nat.Partition.exactPartsCount_sub_le_restrictedCount_Icc`.
- `Nat.Partition.restrictedCount_le_restrictedCount_Icc_ncard`, `Nat.Partition.restrictedCount_finset_le_Icc`, `Nat.Partition.restrictedCount_le_restrictedCount_Icc_inter`.
- `Nat.Partition.exists_log_restrictedCount_Icc_sqrt_bounds_uniform`, `Nat.Partition.exists_log_restrictedCount_Icc_sqrt_bounds`, `Nat.Partition.exists_log_restrictedCount_Icc_ceil_sqrt_le`, `Nat.Partition.exists_le_log_restrictedCount_Icc_ceil_sqrt_floor_mul_uniform`, `Nat.Partition.exists_le_log_restrictedCount_Icc_ceil_sqrt_floor_mul`, `Nat.Partition.restricted_nonvacuity_witness`.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.Restricted: subset-restricted and fixed-length partition counts, initial-segment extremality, and Szekeres logarithmic asymptotics. (42 declarations; Szekeres 1951; Canfield 1996; Erdős 1942)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Szekeres 1951](https://doi.org/10.1093/qmath/2.1.85), *An asymptotic formula in the theory of partitions*; [Canfield 1996](https://doi.org/10.37236/1321), *From Recursions to Asymptotics: On Szekeres' Formula for the Number of Partitions*; [Erdős 1942](https://doi.org/10.2307/1968802), *On an Elementary Proof of Some Asymptotic Formulas in the Theory of Partitions*


### Saddle-Point Moments, Asymptotics, and Cosine-Sum Lower Bounds for Partitions

`PaperLib.Combinatorics.Partition.SaddlePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/SaddlePoint.lean) · 24 public theorems · 5 definitions · 884 lines

Flags: 3 formalization caveats

This module develops the mean and variance of partition size under the Boltzmann measure `Nat.Partition.boltzmannMeasure t`, their quantitative `t → 0⁺` asymptotics via antitone Riemann-sum bounds, the unique positive saddle-point calibration `Nat.Partition.saddlePoint` solving `μ(t_n) = n` with `t_n ~ π / √(6n)`, and the uniform trigonometric lower bound on `∑_{k=1}^K (1 - cos(k θ))`.

**Main declarations**

- `Nat.Partition.boltzmannMean`, `Nat.Partition.boltzmannVar`, `Nat.Partition.saddlePoint`: mean and variance of partition size under `boltzmannMeasure t`, and the calibrated saddle-point parameter `t_n`.
- `Nat.Partition.integral_size_boltzmannMeasure`, `Nat.Partition.variance_size_boltzmannMeasure`: exact expectation and variance identities.
- `Nat.Partition.isBigO_boltzmannMean_sub`, `Nat.Partition.isBigO_boltzmannVar_sub`, `Nat.Partition.tendsto_sq_mul_boltzmannMean`, `Nat.Partition.tendsto_cube_mul_boltzmannVar`: quantitative `t → 0⁺` moment asymptotics.
- `Nat.Partition.existsUnique_boltzmannMean_eq`, `Nat.Partition.saddlePoint_pos`, `Nat.Partition.boltzmannMean_saddlePoint`, `Nat.Partition.tendsto_saddlePoint_zero`, `Nat.Partition.isEquivalent_saddlePoint`: existence, uniqueness, and asymptotic of `t_n`.
- `Nat.Partition.exists_pos_le_sum_one_sub_cos`: uniform trigonometric lower bound.
- `Nat.Partition.saddlePoint_nonvacuity_witness`: non-vacuity witness for `saddlePoint 1`.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.SaddlePoint: Boltzmann partition-size mean and variance asymptotics, unique saddle-point calibration, and uniform trigonometric minor-arc lower bounds. (24 declarations; Fristedt 1993; Vershik 1996; Hayman 1956)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Fristedt 1993](https://doi.org/10.1090/s0002-9947-1993-1094553-1), *The Structure of Random Partitions of Large Integers*; [Vershik 1996](https://doi.org/10.1007/bf02509449), *Statistical mechanics of combinatorial partitions, and their limit shapes*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*


### Unitless Partitions, Strict Growth, and Sun's Perfect-Power Conjecture

`PaperLib.Combinatorics.Partition.SunConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/SunConjecture.lean) · 41 public theorems · 6 definitions · 802 lines

Flags: states conjecture(s)

This module develops the enumerative combinatorics and formal generating series of unitless partitions (integer partitions with no parts of size `1`), establishes the first-difference identity and strict monotonicity of Euler's partition function `p(n)` on `Set.Ici 1` together with a telescoping largest-part power series identity for `p(n) - 1`, and formulates Zhi-Wei Sun's open perfect-power and squarefree-power conjectures for `p(n)`:

- **Unitless partitions (`unitless`, `unitlessCount`)**: A partition `p : n.Partition` is unitless when every part has size at least `2` (`mem_unitless_iff`), equivalently `1 ∉ p.parts` (`mem_unitless_iff_one_notMem`). Their count `unitlessCount n` satisfies `unitlessCount 0 = 1`, `unitlessCount 1 = 0`, and `1 ≤ unitlessCount n` for all `n ≥ 2` (`one_le_unitlessCount`).
- **First-difference identity, strict monotonicity, and cumulative sums**: Splitting `(n + 1).Partition` according to whether `1` occurs as a part yields `p(n + 1) = p(n) + unitlessCount (n + 1)` (`card_partition_succ_eq_add_unitlessCount`) and `unitlessCount (n + 1) = p(n + 1) - p(n)` (`unitlessCount_succ_eq_sub`). Consequently, `1 ≤ p(n)` (`one_le_card_partition`), `n ≤ p(n)` (`le_card_partition`), `p` is strictly increasing on `{n | 1 ≤ n}` (`strictMonoOn_card_partition`, `card_partition_lt_card_partition_iff`, `card_partition_le_card_partition_iff`), and summing `unitlessCount` over `[1, n]` recovers `p(n) - 1` (`one_add_sum_Icc_unitlessCount`, `sum_Icc_unitlessCount_eq_card_partition_sub_one`), yielding exact small-`n` evaluations up to `n = 10` (`unitlessCount_values_le_ten`).
- **Unitless generating series and largest-part telescoping series**: The formal power series `unitlessSeries R` satisfies `(1 - X) * partitionSeries R = unitlessSeries R` (`one_sub_X_mul_partitionSeries`), admits Euler's infinite product `∏' i : ℕ, ∑' j : ℕ, X ^ ((i + 2) * j)` (`hasProd_unitlessSeries`, `unitlessSeries_eq_tprod`), and connects to the largest-part telescoping series `∑' i : ℕ, X ^ (i + 2) * ∏ j ∈ range (i + 2), (1 - X ^ (j + 1))⁻¹` converging in `PowerSeries.WithPiTopology` to `∑_{n ≥ 0} (p(n) - 1) X^n` (`hasSum_X_pow_mul_prod_invOfUnit_card_partition_sub_one`).
- **Zhi-Wei Sun's perfect-power conjecture (`SunPowerConjectureAt`, `SunSquareConjecture`, `SunPowerConjecture`)**: Canonical `Prop` predicates for Zhi-Wei Sun's conjecture (2013/2021) that `p(n)` is never a perfect `k`-th power (`k ≥ 2`) for any `n > 1` (and the `k = 2` case independently posed by Tewodros Amdeberhan, 2017), together with natural-number and `IsSquare` reformulations, exponent-divisibility and prime-exponent reductions, and boundary sharpness at `k = 1` and `n ∈ {0, 1}`.

**Main declarations**

- `Nat.Partition.unitless`, `Nat.Partition.mem_unitless_iff`, `Nat.Partition.mem_unitless_iff_one_notMem`, `Nat.Partition.unitlessCount`, `Nat.Partition.unitlessCount_zero`, `Nat.Partition.unitlessCount_one`, `Nat.Partition.one_le_unitlessCount`: unitless partitions and their basic cardinality properties.
- `Nat.Partition.card_partition_succ_eq_add_unitlessCount`, `Nat.Partition.unitlessCount_succ_eq_sub`, `Nat.Partition.one_le_card_partition`, `Nat.Partition.le_card_partition`, `Nat.Partition.strictMonoOn_card_partition`, `Nat.Partition.card_partition_lt_card_partition_iff`, `Nat.Partition.card_partition_le_card_partition_iff`, `Nat.Partition.one_add_sum_Icc_unitlessCount`, `Nat.Partition.sum_Icc_unitlessCount_eq_card_partition_sub_one`, `Nat.Partition.unitlessCount_values_le_ten`: first-difference recurrence, strict growth on `Set.Ici 1`, cumulative identity, and exact evaluations for `2 ≤ n ≤ 10`.
- `Nat.Partition.unitlessSeries`, `Nat.Partition.one_sub_X_mul_partitionSeries`, `Nat.Partition.partitionSeries_mul_one_sub_X`, `Nat.Partition.hasProd_unitlessSeries`, `Nat.Partition.unitlessSeries_eq_tprod`, `Nat.Partition.hasSum_X_pow_mul_prod_invOfUnit_card_partition_sub_one`: formal power series and infinite product/series identities.
- `Nat.Partition.SunPowerConjectureAt`, `Nat.Partition.sunPowerConjectureAt_iff_nat`, `Nat.Partition.sunPowerConjectureAt_zero`, `Nat.Partition.SunPowerConjectureAt.of_dvd`, `Nat.Partition.SunSquareConjecture`, `Nat.Partition.sunSquareConjecture_iff_not_isSquare`, `Nat.Partition.SunSquareConjecture.sunPowerConjectureAt_of_even`, `Nat.Partition.SunPowerConjecture`, `Nat.Partition.sunPowerConjecture_iff_forall_gt_one`, `Nat.Partition.sunPowerConjecture_iff_forall_prime`, `Nat.Partition.SunPowerConjecture.sunSquareConjecture`, `Nat.Partition.not_sunPowerConjectureAt_one`, `Nat.Partition.card_partition_zero_eq_one_pow`, `Nat.Partition.card_partition_one_eq_one_pow`: Sun's perfect-power conjecture predicates, reductions, and boundary sharpness.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.SunConjecture: unitless integer partitions, first-difference strict monotonicity of Euler's partition function, largest-part telescoping series, and Zhi-Wei Sun's perfect-power conjectures. (41 declarations; Ono 2000; Merca, Ono & Tsai 2025; Chen, Jia & Wang 2018)
- *conjecture, close match* — Open parameterized conjecture of Zhi-Wei Sun asserting at exponent k that no integer partition number above index one is a perfect k-th power. (1 declaration; Merca, Ono & Tsai 2025; Ono 2000; Chen, Jia & Wang 2018)
- *conjecture, close match* — Open Sun-Amdeberhan square partition conjecture asserting that no integer partition number above index one is a perfect square. (1 declaration; Merca, Ono & Tsai 2025; Ono 2000; Chen, Jia & Wang 2018)
- *conjecture, exact match* — Zhi-Wei Sun's open perfect-power partition conjecture asserting that no integer partition number above index one is a nontrivial perfect power. (1 declaration; Merca, Ono & Tsai 2025; Ono 2000; Chen, Jia & Wang 2018)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Andrews & Eriksson 2004](https://doi.org/10.1017/cbo9781139167239), *Integer Partitions*; [Ono 2000](https://doi.org/10.2307/121118), *Distribution of the Partition Function Modulo m*; [Merca, Ono & Tsai 2025](https://doi.org/10.56082/annalsarscimath.2025.1.95), *Do perfect powers repel partition numbers*; [Chen, Jia & Wang 2018](https://doi.org/10.1090/tran/7707), *Higher order Turán inequalities for the partition function*


### Truncated Linear Inequality Conjectures for Regular and Distinct Partitions

`PaperLib.Combinatorics.Partition.TruncatedRegularConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/TruncatedRegularConjectures.lean) · 87 public theorems · 24 definitions · 1,244 lines

Flags: states conjecture(s)

This module defines canonical partition-counting functions, periodic and polygonal indicator sequences, and open conjectures of Ballantine and Merca (2023) concerning truncated linear inequalities for Euler's partition function `p(n)`, the `6`-regular partition function `b_6(n)`, and the count `Q_2(n)` of partitions into distinct parts avoiding `±2 (mod 6)`. Together with the open conjectures, this module proves unconditional base-case families, conditional double inequalities and cross-conjecture implications, and counterexamples refuting two raw strictness thresholds in favor of their sharp generating-series support bounds under standard Lean axioms.

**Main declarations**

- `Nat.Partition.regularCount`, `Nat.Partition.distinctAvoidingTwoModSix`, `Nat.Partition.distinctAvoidingTwoModSixCount`: counts of `ℓ`-regular partitions and of partitions into distinct parts congruent to `0, 1, 3, 5 (mod 6)`.
- `Nat.Partition.triangularRho`, `Nat.Partition.sixPentagonalIndicator`, `Nat.Partition.octagonalSignedIndicator`, `Nat.Partition.oblongRhoIndicator`: the periodic weight `ρ_k` and signed polygonal indicator sequences `α_n`, `β_n`, and `γ_n`.
- `Nat.Partition.truncatedOblongPartitionSum`, `Nat.Partition.truncatedTriangularRegularSum`, `Nat.Partition.truncatedPentagonalRegularDiff`, `Nat.Partition.truncatedSymPentagonalRegularDiff`, `Nat.Partition.truncatedPentagonalDistinctDiff`, `Nat.Partition.truncatedSymPentagonalDistinctDiff`: truncated convolution sums and differences.
- `Nat.Partition.BallantineMercaEulerConjecture`, `Nat.Partition.BallantineMercaEulerModThreeConjecture`, `Nat.Partition.BallantineMercaRegularPentagonalConjecture`, `Nat.Partition.BallantineMercaRegularSymPentagonalRawConjecture`, `Nat.Partition.BallantineMercaRegularSymPentagonalConjecture`, `Nat.Partition.BallantineMercaRegularTriangularRawConjecture`, `Nat.Partition.BallantineMercaRegularTriangularConjecture`, `Nat.Partition.BallantineMercaDistinctPentagonalConjecture`, `Nat.Partition.BallantineMercaDistinctSymPentagonalConjecture`: canonical open-conjecture predicates (together with the two raw strictness-threshold formulations).
- `Nat.Partition.not_ballantineMercaRegularSymPentagonalRawConjecture`, `Nat.Partition.not_ballantineMercaRegularTriangularRawConjecture`, `Nat.Partition.ballantineMercaRegularSymPentagonalConjecture_of_pentagonal`, `Nat.Partition.ballantineMercaDistinctSymPentagonalConjecture_of_pentagonal`: disproofs of the two raw strictness thresholds and conditional implications under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.TruncatedRegularConjectures: truncated polygonal convolution sums for Euler, six-regular, and modulo-six distinct partitions, threshold counterexamples, and open conjectures of Ballantine and Merca. (87 declarations; Ballantine & Merca 2023; Yao 2024; Andrews & Merca 2012)
- *conjecture, exact match* — Open conjecture of Ballantine and Merca on alternating truncated oblong-shifted sums of Euler's partition function bounding distinct partitions avoiding plus or minus two modulo six. (1 declaration; Ballantine & Merca 2023; Andrews & Merca 2012; Yao 2024)
- *conjecture, close match* — Open modulo-three generating-series truncation conjecture of Ballantine and Merca comparing oblong-shifted sums of Euler's partition function with distinct partitions avoiding plus or minus two modulo six. (1 declaration; Ballantine & Merca 2023; Andrews & Merca 2012; Yao 2024)
- *conjecture, exact match* — Open asymmetric pentagonal truncation conjecture of Ballantine and Merca for six-regular partition counts. (1 declaration; Ballantine & Merca 2023; Yao 2024; Andrews & Merca 2012)
- *conjecture, close match* — Open symmetric pentagonal truncation conjecture of Ballantine and Merca for six-regular partition counts with sharp leading-omitted-exponent strictness threshold. (1 declaration; Ballantine & Merca 2023; Yao 2024; Andrews & Merca 2012)
- *conjecture, close match* — Open triangular truncation conjecture of Ballantine and Merca for six-regular partition counts against signed octagonal indicators. (1 declaration; Ballantine & Merca 2023; Yao 2024; Andrews & Merca 2012)
- *conjecture, exact match* — Open asymmetric pentagonal truncation positivity conjecture of Ballantine and Merca for distinct partitions avoiding plus or minus two modulo six. (1 declaration; Ballantine & Merca 2023; Andrews & Merca 2012)
- *conjecture, exact match* — Open symmetric pentagonal truncation positivity conjecture of Ballantine and Merca for distinct partitions avoiding plus or minus two modulo six. (1 declaration; Ballantine & Merca 2023; Andrews & Merca 2012)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Andrews & Eriksson 2004](https://doi.org/10.1017/cbo9781139167239), *Integer Partitions*; [Ballantine & Merca 2023](https://doi.org/10.1007/s13398-023-01492-w), *6-regular partitions: new combinatorial properties, congruences, and linear inequalities*; [Andrews & Merca 2012](https://doi.org/10.1016/j.jcta.2012.05.001), *The truncated pentagonal number theorem*; [Yao 2024](https://doi.org/10.1016/j.jcta.2024.105903), *Proof of a conjecture of Ballantine and Merca on truncated sums of 6-regular partitions*


### Monotonicity, Sub-Fibonacci Bounds, and Apostol's Upper Bound for Partition Numbers

`PaperLib.Combinatorics.Partition.UpperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Partition/UpperBound.lean) · 5 public theorems · 0 definitions · 1,370 lines

This module establishes elementary and analytic upper bounds for the integer partition function $p(n) = \mathrm{Fintype.card}\ n.\mathrm{Partition}$:

- **Monotonicity and sub-Fibonacci recurrence** (`Nat.card_partition_mono`, `Nat.card_partition_le_add_pred`, `Nat.card_partition_lt_sum_range`): prepending a part of size `1` shows `p(n)` is monotone; pairing opposite-sign terms $k = \pm 2m$ with $k = \pm (2m + 1)$ in Euler's pentagonal recurrence yields $p(n + 2) \le p(n + 1) + p(n)$ and hence $p(n) < \sum_{j = 0}^{n - 1} p(j)$ for all $n \ge 3$.
- **Apostol's elementary-analytic upper bound** (`Nat.card_partition_lt_pi_div_sqrt_mul_exp`): for every $n \ge 1$, $$p(n) &lt; \frac{\pi}{\sqrt{6n}} \exp\Bigl(\pi \sqrt{\frac{2n}{3}}\Bigr).$$ For $n \ge 2$, setting $t = \pi / \sqrt{6n}$, Boltzmann Fourier inversion reduces $p(n)$ to an integral over $[-\pi, \pi]$ of $\|(e^{-(t - i\theta)}; e^{-(t - i\theta)})_\infty^{-1}\|$. On the major arc $|\theta| \le 2t$, Dedekind-eta modular inversion reduces the integral to a Gaussian integral; on the minor arc $2t \le |\theta| \le \pi$, termwise comparison in the logarithmic expansion bounds the integrand uniformly away from the real-axis peak.
- **Concrete witness** (`Nat.card_partition_bounds_witness`): exact partition counts for $n = 0, \dots, 5$, strict sub-Fibonacci and range-sum gaps, sharpness at $n = 2$, and explicit instances of Apostol's bound.

**Main declarations**

- `Nat.card_partition_mono`
- `Nat.card_partition_le_add_pred`
- `Nat.card_partition_lt_sum_range`
- `Nat.card_partition_lt_pi_div_sqrt_mul_exp`
- `Nat.card_partition_bounds_witness`

**Literature-linked results**

- *theorem, close match* — Combinatorial identities, bounds, and structural theorems proved in PaperLib.Combinatorics.Partition.UpperBound: monotonicity, sub-Fibonacci pentagonal recurrence bounds, and Apostol's analytic upper bound for partition numbers. (5 declarations; de Azevedo Pribitkin 2007; Hardy & Ramanujan 1918; Rademacher 1938)

**Sources**: [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [de Azevedo Pribitkin 2007](https://doi.org/10.1007/s11139-007-9022-z), *Simple upper bounds for partition functions*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulaae in Combinatory Analysis*; [Rademacher 1938](https://doi.org/10.1112/plms/s2-43.4.241), *On the Partition Function p(n)*


