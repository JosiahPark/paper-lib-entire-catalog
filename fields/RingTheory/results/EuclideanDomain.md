# Euclidean Domain

Area `PaperLib.RingTheory.EuclideanDomain` of DeepMind's PaperLib: 10 modules, 258 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DivisionChain` | 46 | Multi-Stage Division Chains, Quasi-Euclidean Rings, and Continued-Fraction Remainder Identities |
| `Filtration` | 6 | Motzkin's Exhaustion Criterion and Sublevel Filtration Formula |
| `GaussianBaseSet` | 28 | Base-$(1 + i)$ Digit-Ball Sets and Graves' Decompositions in the Gaussian Integers |
| `GaussianInt` | 8 | Motzkin's Minimal Euclidean Function and Filtration on the Gaussian Integers |
| `GaussianOctagon` | 46 | Octagonal Bounds, Snowflakes, and Doilies in the Gaussian Integers |
| `Int` | 8 | Motzkin's Minimal Euclidean Function and Filtration on the Integers |
| `MinimalEuclideanFunction` | 50 | Euclidean Functions, Multiplicative Normalization, and Motzkin's Minimal Euclidean Function |
| `MotzkinSet` | 21 | Motzkin's Filtration of a Commutative Ring |
| `Polynomial` | 9 | Motzkin's Minimal Euclidean Function and Filtration on Univariate Polynomial Rings |
| `SemiEuclidean` | 36 | Prime-Residue Motzkin Filtration and Semi-Euclidean Rings |

### Multi-Stage Division Chains, Quasi-Euclidean Rings, and Continued-Fraction Remainder Identities

`PaperLib.RingTheory.EuclideanDomain.DivisionChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/DivisionChain.lean) · 46 public theorems · 7 definitions · 671 lines

This module develops the general commutative-algebraic theory of finite multi-stage division chains, $k$-stage Euclidean functions, quasi-Euclidean rings, and their exact correspondence with Euler continuants of finite simple continued fractions:

1. **Multi-stage division chains**: `EuclideanDomain.divChainPair`, `EuclideanDomain.divChainPenult`, and `EuclideanDomain.divChainRem` execute a finite sequence of Euclidean division equations starting from $(a, b) \in R \times R$ along a quotient list $q = [q_1, \dots, q_k]$. We prove concatenation associativity (`divChainPair_append`), left and right scaling equivariance, invariance of the two-generator ideal `Ideal.span {a, b}` (`span_divChainPair`), and principality of `Ideal.span {a, b}` whenever a division chain terminates (`divChainRem = 0`).
2. **Quasi-Euclidean rings and $k$-stage Euclidean functions**: `EuclideanDomain.IsQuasiEuclidean` (every pair of nonzero elements admits a terminating division chain), `EuclideanDomain.IsQuasiEuclideanFunction` (pairwise ranking functions $\Phi : R \times R \to \mathbb{N}$), `EuclideanDomain.IsOmegaStageEuclideanFunction`, and `EuclideanDomain.IsKStageEuclideanFunction`. We prove the four-way characterization of quasi-Euclidean rings (`tfae_isQuasiEuclidean`), monotonicity across stage bounds, promotion of every $k$-stage Euclidean ring to a quasi-Euclidean ring, and Bezout principality of all two-generator (hence finitely generated) ideals in quasi-Euclidean rings.
3. **Exact continuant-remainder identity and rational approximation criterion**: for every nonempty quotient list $q_1 :: tl$ in a commutative ring $R$, `mul_continuant_sub_mul_continuant_cons_eq_divChainRem` establishes $a \cdot K(tl) - b \cdot K(q_1 :: tl) = (-1)^{|tl|} r_k$, yielding the fraction-field identity $\frac{a}{b} - \frac{K(q_1 :: tl)}{K(tl)} = (-1)^{k - 1} \frac{r_k}{b \cdot K(tl)}$, denominator divisibility for reduced continued-fraction representations, and automatic non-vanishing of the continuant denominator $K(tl)$ whenever a multiplicative Dedekind-Hasse-type norm strictly decreases at step $k$.

**Main declarations**

- `EuclideanDomain.divChainPair`, `EuclideanDomain.divChainPenult`, `EuclideanDomain.divChainRem`: terminal pair $(r_{k-1}, r_k)$, penultimate term $r_{k-1}$, and remainder $r_k$ of a finite division chain from $(a, b)$ along a quotient list.
- `EuclideanDomain.divChainPair_append`, `EuclideanDomain.span_divChainPair`, `EuclideanDomain.span_pair_eq_span_divChainPenult_of_divChainRem_eq_zero`: concatenation, ideal invariance, and terminating-chain principality.
- `EuclideanDomain.IsQuasiEuclidean`, `EuclideanDomain.IsQuasiEuclideanFunction`, `EuclideanDomain.IsOmegaStageEuclideanFunction`, `EuclideanDomain.IsKStageEuclideanFunction`: quasi-Euclidean and $k$-stage Euclidean predicates on commutative rings.
- `EuclideanDomain.tfae_isQuasiEuclidean`, `EuclideanDomain.IsKStageEuclideanFunction.isQuasiEuclidean`, `EuclideanDomain.IsQuasiEuclidean.fg_ideal_isPrincipal`: four-way equivalence for quasi-Euclidean rings, $k$-stage implication, and principality of finitely generated ideals.
- `EuclideanDomain.mul_continuant_sub_mul_continuant_cons_eq_divChainRem`, `EuclideanDomain.div_sub_continuant_div_eq`: exact ring and fraction-field identities linking division-chain remainders to Euler continuants.
- `EuclideanDomain.dvd_of_mul_continuant_eq_mul_continuant_cons`, `EuclideanDomain.continuant_ne_zero_of_mul_norm_lt`: denominator divisibility and automatic non-vanishing of continuant denominators on norm-decreasing steps.
- `EuclideanDomain.isQuasiEuclidean_int`, `EuclideanDomain.not_exists_terminating_divChain_le_two_two_five`: concrete integer witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Cooke's theorem that every finitely generated ideal of a quasi-Euclidean ring is principal (Bézout property) and establishes Euler continuant formulas for multi-stage division chains. (4 declarations; Cooke 1976; Cohen 1993)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cooke 1976](https://doi.org/10.1515/crll.1976.283-284.71), *A weakening of the euclidean property for integral domains and applications to algebraic number theory. II.*; [Samuel 1971](https://doi.org/10.1016/0021-8693(71)90110-4), *About Euclidean rings*


### Motzkin's Exhaustion Criterion and Sublevel Filtration Formula

`PaperLib.RingTheory.EuclideanDomain.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/Filtration.lean) · 6 public theorems · 0 definitions · 148 lines

This module connects $\mathbb{N}$-valued Euclidean functions and Motzkin's minimal Euclidean function $\phi_R$ (`EuclideanDomain.minimalEuclideanFunction`) on a commutative ring $R$ to Motzkin's derived filtration $(R_n)_{n \in \mathbb{N}}$ (`EuclideanDomain.motzkinSet`):

- **Stage containment**: for any Euclidean function $f : R \to \mathbb{N}$ on $R$, every element $x \in R$ lies in the shifted filtration stage $R_{f(x) + 1}$ (`EuclideanDomain.IsEuclideanFunction.mem_motzkinSet`).
- **Motzkin's exhaustion criterion**: whenever $(R_n)_{n \in \mathbb{N}}$ exhausts $R$, the first-entry map $x \mapsto \inf \{n \in \mathbb{N} \mid x \in R_{n + 1}\}$ is a Euclidean function on $R$ (`EuclideanDomain.isEuclideanFunction_sInf_motzkinSet`), so $R$ admits an $\mathbb{N}$-valued Euclidean function if and only if $\bigcup_{n \in \mathbb{N}} R_n = R$ (`EuclideanDomain.exists_isEuclideanFunction_iff_forall_exists_mem_motzkinSet`, `EuclideanDomain.exists_isEuclideanFunction_iff_iUnion_motzkinSet_eq_univ`).
- **Sublevel correspondence and filtration formula**: when $R$ admits a Euclidean function, the sublevel sets $\{x \in R \mid \phi_R(x) \le n\}$ coincide stage-by-stage with $R_{n + 1}$ (`EuclideanDomain.minimalEuclideanFunction_le_iff_mem_motzkinSet`), yielding the explicit filtration formula $\phi_R(x) = \inf \{n \in \mathbb{N} \mid x \in R_{n + 1}\}$ (`EuclideanDomain.minimalEuclideanFunction_eq_sInf_motzkinSet`).

**Main declarations**

- `EuclideanDomain.IsEuclideanFunction.mem_motzkinSet`: every Euclidean function $f : R \to \mathbb{N}$ satisfies $x \in R_{f(x) + 1}$ for all $x \in R$.
- `EuclideanDomain.isEuclideanFunction_sInf_motzkinSet`: if $(R_n)_{n \in \mathbb{N}}$ exhausts $R$, then $x \mapsto \inf \{n \in \mathbb{N} \mid x \in R_{n + 1}\}$ is a Euclidean function on $R$.
- `EuclideanDomain.exists_isEuclideanFunction_iff_forall_exists_mem_motzkinSet`, `EuclideanDomain.exists_isEuclideanFunction_iff_iUnion_motzkinSet_eq_univ`: Motzkin's exhaustion criterion characterizing when $R$ admits a Euclidean function.
- `EuclideanDomain.minimalEuclideanFunction_le_iff_mem_motzkinSet`: correspondence $\phi_R(x) \le n \iff x \in R_{n + 1}$ when $R$ admits a Euclidean function.
- `EuclideanDomain.minimalEuclideanFunction_eq_sInf_motzkinSet`: explicit formula $\phi_R(x) = \inf \{n \in \mathbb{N} \mid x \in R_{n + 1}\}$ when $R$ admits a Euclidean function.

**Literature-linked results**

- *theorem, exact match* — Proves Motzkin's theorem that a commutative ring admits a Euclidean function iff its Motzkin filtration exhausts the ring, in which case the minimal Euclidean function equals sInf {n | b ∈ R_{n+1}}. (4 declarations; Motzkin 1949; Samuel 1971)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*; [Samuel 1971](https://doi.org/10.1016/0021-8693(71)90110-4), *About Euclidean rings*


### Base-$(1 + i)$ Digit-Ball Sets and Graves' Decompositions in the Gaussian Integers

`PaperLib.RingTheory.EuclideanDomain.GaussianBaseSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/GaussianBaseSet.lean) · 28 public theorems · 2 definitions · 1,304 lines

This module defines the finite base-$(1 + i)$ digit-ball sets $B_n$ of Lenstra (`GaussianInt.baseOnePlusISet`) on `GaussianInt` and proves Graves' two disjoint octagonal decompositions using `PaperLib.RingTheory.EuclideanDomain.GaussianOctagon`:

- **Digit sets and symmetry**: allowed digit set $\{0, \pm 1, \pm i\}$ (`GaussianInt.baseDigits`), membership characterization of `GaussianInt.baseOnePlusISet`, monotonicity, invariance under unit multiplication and complex conjugation, and multiplication/division by $(1 + i)$ and $2^j$.
- **Snowflake decomposition (`GaussianInt.baseOnePlusISet_sdiff_zero_eq_biUnion_snowflakeSet`)**: $B_n \setminus \{0\} = \bigsqcup_{j=0}^{\lfloor n/2 \rfloor} 2^j S_{n - 2j}$.
- **Doily decomposition (`GaussianInt.baseOnePlusISet_sdiff_zero_eq_biUnion_doilySet`)**: $B_n \setminus \{0\} = \bigsqcup_{j=0}^n (1 + i)^j D_{n - j}$.

**Main declarations**

- `GaussianInt.baseDigits`: allowed $(1 + i)$-ary digits $\{0, \pm 1, \pm i\}$.
- `GaussianInt.baseOnePlusISet`: finite base-$(1 + i)$ set $B_n$ of sums $\sum_{j=0}^n v_j (1 + i)^j$ with $v_j \in \{0, \pm 1, \pm i\}$.
- `GaussianInt.baseOnePlusISet_sdiff_zero_eq_biUnion_snowflakeSet`, `GaussianInt.pairwiseDisjoint_two_pow_mul_snowflakeSet`: Graves' snowflake decomposition of $B_n \setminus \{0\}$.
- `GaussianInt.baseOnePlusISet_sdiff_zero_eq_biUnion_doilySet`, `GaussianInt.pairwiseDisjoint_one_add_i_pow_mul_doilySet`: Graves' doily decomposition of $B_n \setminus \{0\}$.

**Literature-linked results**

- *theorem, exact match* — Proves Graves's disjoint doily decomposition and octagonal enclosure of the base-(1 + i) digit-ball sets B_n in ℤ[i]. (4 declarations; Graves 2022)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Samuel 1971](https://doi.org/10.1016/0021-8693(71)90110-4), *About Euclidean rings*; [Lenstra 1976](https://doi.org/10.1007/bf01403131), *Euclidean number fields of large degree*; [Graves 2022](https://doi.org/10.1016/j.indag.2022.09.005), *The minimal Euclidean function on the Gaussian integers*


### Motzkin's Minimal Euclidean Function and Filtration on the Gaussian Integers

`PaperLib.RingTheory.EuclideanDomain.GaussianInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/GaussianInt.lean) · 8 public theorems · 0 definitions · 993 lines

This module proves Lenstra's characterization of Motzkin's derived filtration $(R_n(\mathbb{Z}[i]))_{n \in \mathbb{N}}$ (`EuclideanDomain.motzkinSet GaussianInt`) in terms of the base-$(1 + i)$ digit-ball sets $B_n$ (`GaussianInt.baseOnePlusISet`) using Graves' octagonal snowflakes and doilies (`GaussianInt.snowflakeSet`, `GaussianInt.doilySet`), yielding Motzkin's minimal Euclidean function $\phi_{\mathbb{Z}[i]}$ (`EuclideanDomain.minimalEuclideanFunction`) on the Gaussian integers:

- **Remainder containment (`GaussianInt.baseOnePlusISet_subset_motzkinSet_succ`)**: every element $b \in B_n$ belongs to `motzkinSet GaussianInt (n + 1)`, proved via Graves' doily decomposition $B_n \setminus \{0\} = \bigsqcup_{j=0}^n (1+i)^j D_{n-j}$ and Gauss nearest-integer division (`GaussianInt.gaussRem`), shifting remainders outside $B_{n-1}$ by units into $D_{n-1}$.
- **Sharp octagonal norm bounds and divisor lemma (`GaussianInt.mem_baseOnePlusISet_pred_of_mul`)**: every $d \in \mathrm{octagonalBound}\, m$ ($m \ge 1$) satisfies $\mathrm{Nm}(d) < 5 (w_{m-1} - 1)^2$ and $2\,\mathrm{Nm}(d) < 5 (w_m - 2)^2$, so dividing an octagonal bound by a non-unit factor $q$ preserves strict membership inside the preceding base-$(1+i)$ stage $B_{n-1}$.
- **Exact identification (`GaussianInt.motzkinSet_gaussianInt_eq_baseOnePlusISet`)**: `motzkinSet GaussianInt (n + 1) = baseOnePlusISet n` for every $n \in \mathbb{N}$, together with the evaluation formulas `GaussianInt.minimalEuclideanFunction_gaussianInt_le_iff` and `GaussianInt.minimalEuclideanFunction_gaussianInt_eq_sInf`.

**Main results**

- `GaussianInt.baseOnePlusISet_subset_motzkinSet_succ`: $B_n \subseteq R_{n+1}(\mathbb{Z}[i])$.
- `GaussianInt.mem_baseOnePlusISet_pred_of_mul`: divisor descent inside $B_n$ for non-unit multipliers.
- `GaussianInt.motzkinSet_succ_subset_baseOnePlusISet`: $R_{n+1}(\mathbb{Z}[i]) \subseteq B_n$.
- `GaussianInt.motzkinSet_gaussianInt_eq_baseOnePlusISet`: exact identity $R_{n+1}(\mathbb{Z}[i]) = B_n$ for all $n \in \mathbb{N}$.
- `GaussianInt.minimalEuclideanFunction_gaussianInt_le_iff`, `GaussianInt.minimalEuclideanFunction_gaussianInt_eq_sInf`: sublevel equivalence $\phi_{\mathbb{Z}[i]}(z) \le n \iff z \in B_n$ and explicit minimal-length formula.

**Literature-linked results**

- *theorem, exact match* — Proves Lenstra's formula R_{n+1}(ℤ[i]) = B_n characterizing Motzkin's filtration and minimal Euclidean function on the Gaussian integers via base-(1 + i) digit expansions. (5 declarations; Graves 2022; Motzkin 1949; Samuel 1971)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*; [Samuel 1971](https://doi.org/10.1016/0021-8693(71)90110-4), *About Euclidean rings*; [Graves 2022](https://doi.org/10.1016/j.indag.2022.09.005), *The minimal Euclidean function on the Gaussian integers*


### Octagonal Bounds, Snowflakes, and Doilies in the Gaussian Integers

`PaperLib.RingTheory.EuclideanDomain.GaussianOctagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/GaussianOctagon.lean) · 46 public theorems · 4 definitions · 498 lines

This module defines and analyzes the octagonal radius sequence $w_n$ (`GaussianInt.wSeq`), the octagonal lattice regions (`GaussianInt.octagonalBound`), the snowflake strata $S_n$ (`GaussianInt.snowflakeSet`), and the doily strata $D_n$ (`GaussianInt.doilySet`) on `GaussianInt`, establishing their symmetries, monotonicity, base cases, and the disjoint partition $S_n = D_n \sqcup (1 + i) D_{n-1}$ for $n \ge 1$.

**Main declarations**

- `GaussianInt.wSeq`: radius sequence with $w_{2k} = 2^{k+1} + 2^k$ and $w_{2k+1} = 2^{k+2}$.
- `GaussianInt.octagonalBound`: octagonal lattice region $\{z \in \mathbb{Z}[i] \mid \ell_\infty(z) \le w_n - 2 \land \ell_1(z) \le w_{n+1} - 3\}$.
- `GaussianInt.snowflakeSet`: snowflake stratum $S_n$ of elements in `octagonalBound n` with $2 \nmid \gcd(\mathrm{Re}(z), \mathrm{Im}(z))$.
- `GaussianInt.doilySet`: doily stratum $D_n$ of elements in `octagonalBound n` with $2 \nmid (\mathrm{Re}(z) + \mathrm{Im}(z))$.
- `GaussianInt.snowflakeSet_eq_doilySet_union`, `GaussianInt.disjoint_doilySet_one_add_i_mul`: disjoint partition $S_n = D_n \sqcup (1 + i) D_{n-1}$ for $n \ge 1$.

**Literature-linked results**

- *theorem, exact match* — Establishes recurrence identities for w_n and proves the disjoint snowflake-doily partition S_n = D_n ⊔ (1 + i) S_{n-1} inside octagonal bounds on ℤ[i]. (4 declarations; Graves 2022)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Samuel 1971](https://doi.org/10.1016/0021-8693(71)90110-4), *About Euclidean rings*; [Graves 2022](https://doi.org/10.1016/j.indag.2022.09.005), *The minimal Euclidean function on the Gaussian integers*


### Motzkin's Minimal Euclidean Function and Filtration on the Integers

`PaperLib.RingTheory.EuclideanDomain.Int` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/Int.lean) · 8 public theorems · 0 definitions · 245 lines

This module evaluates Motzkin's minimal Euclidean function $\phi_{\mathbb{Z}}$ and Motzkin's derived filtration $(R_n(\mathbb{Z}))_{n \in \mathbb{N}}$ on the ring of integers $\mathbb{Z}$ under the standard convention $\lfloor \log_2 0 \rfloor = 0$ (`Nat.log2 0 = 0`):

- **Centered Euclidean division and upper bound**: least-absolute-remainder division on $\mathbb{Z}$ producing remainders with $2 \lvert r \rvert \le \lvert b \rvert$ (`PaperLib.EuclideanDomain.exists_centered_div_mod_int`), verification that $x \mapsto \lfloor \log_2 \lvert x \rvert \rfloor$ is a Euclidean function on $\mathbb{Z}$ (`PaperLib.EuclideanDomain.isEuclideanFunction_int_log2_natAbs`), and the upper bound $\phi_{\mathbb{Z}}(x) \le \lfloor \log_2 \lvert x \rvert \rfloor$ (`PaperLib.EuclideanDomain.minimalEuclideanFunction_int_le_log2`).
- **Residue-counting lower bound**: pigeonhole bound showing that if every integer admits a remainder $r$ modulo $b \ne 0$ with $\lvert r \rvert < 2^n$, then surjectivity onto $\mathbb{Z}/\lvert b \rvert\mathbb{Z}$ forces $\lvert b \rvert < 2^{n+1}$ (`PaperLib.EuclideanDomain.natAbs_lt_two_pow_succ_of_forall_div_mod`), inductive propagation from $\phi_{\mathbb{Z}}(b) \le n$ to $\lvert b \rvert < 2^{n+1}$ (`PaperLib.EuclideanDomain.natAbs_lt_two_pow_succ_of_minimalEuclideanFunction_int_le`), and the matching lower bound $\lfloor \log_2 \lvert x \rvert \rfloor \le \phi_{\mathbb{Z}}(x)$ (`PaperLib.EuclideanDomain.log2_le_minimalEuclideanFunction_int`).
- **Exact evaluations on $\mathbb{Z}$**: Motzkin's binary logarithm formula $\phi_{\mathbb{Z}}(x) = \lfloor \log_2 \lvert x \rvert \rfloor$ (`PaperLib.EuclideanDomain.minimalEuclideanFunction_int_eq_log2`) and exact identification of every stage of Motzkin's filtration $R_n(\mathbb{Z}) = \{x \in \mathbb{Z} \mid \lvert x \rvert < 2^n\}$ (`PaperLib.EuclideanDomain.mem_motzkinSet_int_iff`).

**Main results**

- `PaperLib.EuclideanDomain.exists_centered_div_mod_int`: centered division $a = q b + r$ with $2 \lvert r \rvert \le \lvert b \rvert$ for $b \ne 0$ in $\mathbb{Z}$.
- `PaperLib.EuclideanDomain.isEuclideanFunction_int_log2_natAbs`: the binary logarithm $x \mapsto \lfloor \log_2 \lvert x \rvert \rfloor$ is a Euclidean function on $\mathbb{Z}$.
- `PaperLib.EuclideanDomain.minimalEuclideanFunction_int_le_log2`: upper bound $\phi_{\mathbb{Z}}(x) \le \lfloor \log_2 \lvert x \rvert \rfloor$ on $\mathbb{Z}$.
- `PaperLib.EuclideanDomain.natAbs_lt_two_pow_succ_of_forall_div_mod`: residue-counting bound $\lvert b \rvert < 2^{n+1}$ when remainders of magnitude $< 2^n$ cover $\mathbb{Z}$ modulo $b \ne 0$.
- `PaperLib.EuclideanDomain.natAbs_lt_two_pow_succ_of_minimalEuclideanFunction_int_le`, `PaperLib.EuclideanDomain.log2_le_minimalEuclideanFunction_int`: lower bound $\lfloor \log_2 \lvert x \rvert \rfloor \le \phi_{\mathbb{Z}}(x)$ on $\mathbb{Z}$.
- `PaperLib.EuclideanDomain.minimalEuclideanFunction_int_eq_log2`: Motzkin's formula $\phi_{\mathbb{Z}}(x) = \lfloor \log_2 \lvert x \rvert \rfloor$ for all $x \in \mathbb{Z}$.
- `PaperLib.EuclideanDomain.mem_motzkinSet_int_iff`: characterization $x \in R_n(\mathbb{Z}) \iff \lvert x \rvert < 2^n$ for all $n \in \mathbb{N}$ and $x \in \mathbb{Z}$.

**Sources**: [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*


### Euclidean Functions, Multiplicative Normalization, and Motzkin's Minimal Euclidean Function

`PaperLib.RingTheory.EuclideanDomain.MinimalEuclideanFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/MinimalEuclideanFunction.lean) · 50 public theorems · 4 definitions · 725 lines

This module develops the general theory of $\mathbb{N}$-valued Euclidean functions on commutative rings, their multiplicative normalization and promotion to `EuclideanDomain` on integral domains, field and integer separation witnesses, Motzkin's minimal Euclidean function, and Samuel's multiplicative growth inequalities:

- **Euclidean functions and invariances**: `EuclideanDomain.IsEuclideanFunction`, division extension to zero dividends (`EuclideanDomain.isEuclideanFunction_iff_forall`, `EuclideanDomain.IsEuclideanFunction.exists_div_mod`), invariance under unit multiplication, negation, ring isomorphisms, and post-composition with strictly monotone maps on $\mathbb{N}$.
- **Multiplicative normalization**: `EuclideanDomain.mulNorm` defined by $g(x) = \inf \{ f(x c) \mid c \in R \setminus \{0\} \}$, unit and sign invariance, attainment and monotonicity $g(a) \le g(a b)$, preservation of the Euclidean property on nontrivial domains (`EuclideanDomain.IsEuclideanFunction.mulNorm`), and canonical promotion to `EuclideanDomain` (`EuclideanDomain.IsEuclideanFunction.toEuclideanDomain`).
- **Field characterization and integer witnesses**: characterization of when the constant-zero map is Euclidean (`EuclideanDomain.isEuclideanFunction_const_zero_iff`, `EuclideanDomain.isEuclideanFunction_const_zero_iff_isField`), field witnesses, and positive and negative witnesses on $\mathbb{Z}$ (`EuclideanDomain.isEuclideanFunction_int_natAbs`, `EuclideanDomain.not_isEuclideanFunction_const_zero`).
- **Motzkin's minimal Euclidean function and Samuel's growth**: pointwise infimum `EuclideanDomain.minimalEuclideanFunction` ($\phi_R$), Motzkin's theorem that $\phi_R$ is itself Euclidean whenever $R$ admits a Euclidean function (`EuclideanDomain.isEuclideanFunction_minimalEuclideanFunction`), isomorphism and unit invariance, characterization of units via $\phi_R(b) = 0$ (`EuclideanDomain.minimalEuclideanFunction_eq_zero_iff`), sublevel recurrence characterization (`EuclideanDomain.minimalEuclideanFunction_le_iff`), and Samuel's multiplicative monotonicity and strict growth on non-units (`EuclideanDomain.minimalEuclideanFunction_le_mul_right`, `EuclideanDomain.minimalEuclideanFunction_lt_mul_right`, `EuclideanDomain.minimalEuclideanFunction_mul_eq_left_iff_isUnit`).

**Main declarations**

- `EuclideanDomain.IsEuclideanFunction`: predicate that $f : R \to \mathbb{N}$ admits Euclidean division on $R \setminus \{0\}$.
- `EuclideanDomain.mulNorm`: multiplicative normalization $x \mapsto \inf \{ f(x c) \mid c \in R \setminus \{0\} \}$.
- `EuclideanDomain.IsEuclideanFunction.mulNorm`, `EuclideanDomain.IsEuclideanFunction.toEuclideanDomain`: Euclidean preservation of `mulNorm` and promotion to `EuclideanDomain` on nontrivial integral domains.
- `EuclideanDomain.isEuclideanFunction_const_zero_iff`, `EuclideanDomain.isEuclideanFunction_const_zero_iff_isField`: characterization of rings on which $x \mapsto 0$ is Euclidean.
- `EuclideanDomain.minimalEuclideanFunction`: Motzkin's minimal Euclidean function $\phi_R$.
- `EuclideanDomain.isEuclideanFunction_minimalEuclideanFunction`: Motzkin's theorem that $\phi_R$ is Euclidean whenever $R$ admits a Euclidean function.
- `EuclideanDomain.minimalEuclideanFunction_eq_zero_iff`, `EuclideanDomain.minimalEuclideanFunction_le_iff`: unit characterization and sublevel recurrence for $\phi_R$.
- `EuclideanDomain.minimalEuclideanFunction_le_mul_right`, `EuclideanDomain.minimalEuclideanFunction_lt_mul_right`, `EuclideanDomain.minimalEuclideanFunction_mul_eq_left_iff_isUnit`: Samuel's multiplicative monotonicity and strict growth on non-units in domains without zero divisors.

**Literature-linked results**

- *theorem, exact match* — Proves Samuel's theorems that the minimal Euclidean function vanishes precisely on zero and units and satisfies strict growth φ_R(a) &lt; φ_R(ab) for non-units b. (3 declarations; Motzkin 1949; Samuel 1971)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*; [Samuel 1971](https://doi.org/10.1016/0021-8693(71)90110-4), *About Euclidean rings*


### Motzkin's Filtration of a Commutative Ring

`PaperLib.RingTheory.EuclideanDomain.MotzkinSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/MotzkinSet.lean) · 21 public theorems · 1 definitions · 264 lines

This module formalizes Motzkin's inductive filtration `(motzkinSet R n)_{n : ℕ}` of a commutative ring `R`, which stratifies elements according to the minimum number of division-with-remainder steps required to reach zero and underpins Motzkin's characterization of Euclidean domains and the minimal Euclidean function:

- Inductive definition of `EuclideanDomain.motzkinSet R : ℕ → Set R` with `A₀ = {0}` and `A_{n+1} = {b ∈ R | b = 0 ∨ ∀ a : R, ∃ q : R, ∃ r ∈ A_n, a = q * b + r}`, together with its unfolding and zero-membership API (`motzkinSet_def`, `motzkinSet_zero`, `motzkinSet_succ`, `mem_motzkinSet_zero_iff`, `mem_motzkinSet_succ_iff`, `zero_mem_motzkinSet`).
- Monotonicity of the filtration `A_m ⊆ A_n` for `m ≤ n` (`motzkinSet_mono`, `mem_motzkinSet_of_le`).
- Invariance under ring isomorphisms (`mem_motzkinSet_ringEquiv_iff`), unit multiples (`unit_mul_mem_motzkinSet_iff`, `mul_unit_mem_motzkinSet_iff`), and negation (`neg_mem_motzkinSet_iff`).
- Identification of the first stage `A₁ = {0} ∪ Rˣ` (`mem_motzkinSet_one_iff`, `mem_motzkinSet_one_iff_isUnit`) and unit membership in all positive stages (`IsUnit.mem_motzkinSet_succ`, `one_mem_motzkinSet_succ`).
- Nontrivial separation witnesses in `ℤ` (`one_mem_motzkinSet_int_one`, `two_not_mem_motzkinSet_int_one`, `two_mem_motzkinSet_int_two`, `exists_nontrivial_mem_motzkinSet`, `exists_nontrivial_not_mem_motzkinSet`).

**Main declarations**

- `EuclideanDomain.motzkinSet`: Motzkin's inductive filtration `ℕ → Set R` on a commutative ring.
- `EuclideanDomain.motzkinSet_mono`, `EuclideanDomain.mem_motzkinSet_of_le`: monotonicity of the Motzkin filtration.
- `EuclideanDomain.mem_motzkinSet_ringEquiv_iff`, `EuclideanDomain.unit_mul_mem_motzkinSet_iff`, `EuclideanDomain.mul_unit_mem_motzkinSet_iff`, `EuclideanDomain.neg_mem_motzkinSet_iff`: isomorphism and associate invariance.
- `EuclideanDomain.mem_motzkinSet_one_iff`, `EuclideanDomain.mem_motzkinSet_one_iff_isUnit`, `IsUnit.mem_motzkinSet_succ`, `EuclideanDomain.one_mem_motzkinSet_succ`: characterization of `motzkinSet R 1` via units.
- `EuclideanDomain.one_mem_motzkinSet_int_one`, `EuclideanDomain.two_not_mem_motzkinSet_int_one`, `EuclideanDomain.two_mem_motzkinSet_int_two`, `EuclideanDomain.exists_nontrivial_mem_motzkinSet`, `EuclideanDomain.exists_nontrivial_not_mem_motzkinSet`: strict filtration witnesses over `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Establishes monotonicity, unit-scaling invariance, and the first-stage characterization x ∈ R_1 ↔ x = 0 ∨ IsUnit x for Motzkin's filtration. (3 declarations; Motzkin 1949; Samuel 1971)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*; [Samuel 1971](https://doi.org/10.1016/0021-8693(71)90110-4), *About Euclidean rings*


### Motzkin's Minimal Euclidean Function and Filtration on Univariate Polynomial Rings

`PaperLib.RingTheory.EuclideanDomain.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/Polynomial.lean) · 9 public theorems · 0 definitions · 232 lines

This module evaluates Motzkin's minimal Euclidean function $\phi_{K[X]}$ and Motzkin's derived filtration $(R_n(K[X]))_{n \in \mathbb{N}}$ on the univariate polynomial ring $K[X]$ over an arbitrary field $K$, proving Motzkin's theorem that $\phi_{K[X]}$ coincides with polynomial degree:

- **Polynomial natural degree as a Euclidean function**: `Polynomial.natDegree` defines a Euclidean function on $K[X]$ (`PaperLib.EuclideanDomain.isEuclideanFunction_polynomial_natDegree`, `PaperLib.EuclideanDomain.exists_isEuclideanFunction_polynomial`), giving the upper bound $\phi_{K[X]}(p) \le \mathrm{natDegree}(p)$ (`PaperLib.EuclideanDomain.minimalEuclideanFunction_polynomial_le_natDegree`).
- **Monomial division degree lower bound**: if dividing every polynomial $a \in K[X]$ by a nonzero divisor $b \in K[X] \setminus \{0\}$ leaves a remainder of degree strictly less than $n$, testing on $a = X^n$ forces $\deg(b) \le n$ (`PaperLib.EuclideanDomain.degree_le_of_forall_div_mod_polynomial`), which inductively yields $\phi_{K[X]}(b) \le n \implies \deg(b) \le n$ (`PaperLib.EuclideanDomain.degree_le_of_minimalEuclideanFunction_polynomial_le`).
- **Motzkin's degree and filtration formulas**: $\phi_{K[X]}(p) = \deg(p)$ in $\mathbb{N} \cup \{-\infty\}$ for all $p \in K[X] \setminus \{0\}$ (`PaperLib.EuclideanDomain.minimalEuclideanFunction_polynomial_coe_eq_degree`), $\phi_{K[X]}(p) = \mathrm{natDegree}(p)$ for all $p \in K[X]$ (`PaperLib.EuclideanDomain.minimalEuclideanFunction_polynomial_eq_natDegree_of_ne_zero`, `PaperLib.EuclideanDomain.minimalEuclideanFunction_polynomial_eq_natDegree`), and $R_n(K[X]) = \{p \in K[X] \mid \deg(p) < n\}$ for all $n \in \mathbb{N}$ (`PaperLib.EuclideanDomain.mem_motzkinSet_polynomial_iff`).

**Main results**

- `PaperLib.EuclideanDomain.isEuclideanFunction_polynomial_natDegree`, `PaperLib.EuclideanDomain.exists_isEuclideanFunction_polynomial`: `Polynomial.natDegree` is a Euclidean function on $K[X]$ over any field $K$.
- `PaperLib.EuclideanDomain.minimalEuclideanFunction_polynomial_le_natDegree`: upper bound $\phi_{K[X]}(p) \le \mathrm{natDegree}(p)$.
- `PaperLib.EuclideanDomain.degree_le_of_forall_div_mod_polynomial`, `PaperLib.EuclideanDomain.degree_le_of_minimalEuclideanFunction_polynomial_le`: monomial division degree lower bound $\deg(b) \le n$ from bounded-degree remainders and from $\phi_{K[X]}(b) \le n$.
- `PaperLib.EuclideanDomain.minimalEuclideanFunction_polynomial_coe_eq_degree`, `PaperLib.EuclideanDomain.minimalEuclideanFunction_polynomial_eq_natDegree_of_ne_zero`, `PaperLib.EuclideanDomain.minimalEuclideanFunction_polynomial_eq_natDegree`: Motzkin's degree formula $\phi_{K[X]}(p) = \deg(p)$ for $p \ne 0$ and $\phi_{K[X]}(p) = \mathrm{natDegree}(p)$ for all $p \in K[X]$.
- `PaperLib.EuclideanDomain.mem_motzkinSet_polynomial_iff`: exact characterization $p \in R_n(K[X]) \iff \deg(p) < n$.

**Sources**: [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*


### Prime-Residue Motzkin Filtration and Semi-Euclidean Rings

`PaperLib.RingTheory.EuclideanDomain.SemiEuclidean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EuclideanDomain/SemiEuclidean.lean) · 36 public theorems · 4 definitions · 789 lines

This module develops the prime-residue Motzkin filtration `(primeMotzkinSet R n)_{n : ℕ}` and the theory of semi-Euclidean functions and rings, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Prime-residue Motzkin filtration and structural permanence**: `EuclideanDomain.primeMotzkinSet` inductively stratifies `R` by requiring only coprime residue classes modulo `b` to admit representatives from the previous stage. We establish monotonicity, isomorphism and unit invariance, coincidence with `motzkinSet` at stages `0` and `1`, and stage-by-stage inclusion `motzkinSet R n ⊆ primeMotzkinSet R n`.
2. **Continued-fraction representation and Dedekind divisor closure**: every coprime fraction `a / b` with `b ∈ E'_k \ {0}` admits an Euler-continuant representation of length `≤ k` whose numerator and denominator are unit multiples of `a` and `b` (`EuclideanDomain.exists_continuant_eq_unit_mul_of_mem_primeMotzkinSet`). Moreover, every ideal containing a nonzero element of `motzkinSet R k` is principal (`EuclideanDomain.isPrincipal_of_mem_motzkinSet_of_mem`), and on any Dedekind domain `primeMotzkinSet R k` is closed under divisibility away from zero (`EuclideanDomain.mem_primeMotzkinSet_of_dvd`).
3. **Semi-Euclidean functions, minimal semi-Euclidean function, and PID equivalence**: `EuclideanDomain.IsSemiEuclideanFunction` requires `f a = 0 ↔ a = 0` together with Euclidean division on nonzero coprime pairs. We prove the exhaustion criterion `⋃ j, E'_j = R`, construct `EuclideanDomain.minimalSemiEuclideanFunction` and identify it with the first-entry index into `primeMotzkinSet`, establish equivalence with `1`-stage Euclidean functions for multiplicative maps on PIDs, and exhibit the strict stage-`2` separation witness `1 + √(-5) ∈ E'_2 \ E_2` on `ℤ[√(-5)]` (`QuadraticAlgebra ℤ (-5) 0`).

**Main definitions**

- `EuclideanDomain.primeMotzkinSet`: prime-residue Motzkin filtration `ℕ → Set R`.
- `EuclideanDomain.IsSemiEuclideanFunction`: predicate that `f : R → ℕ` vanishes only at `0` and admits Euclidean division on nonzero coprime pairs.
- `EuclideanDomain.minimalSemiEuclideanFunction`: pointwise minimal semi-Euclidean function on `R`.

**Main results**

- `EuclideanDomain.primeMotzkinSet_mono`, `EuclideanDomain.mem_primeMotzkinSet_ringEquiv_iff`, `EuclideanDomain.unit_mul_mem_primeMotzkinSet_iff`, `EuclideanDomain.primeMotzkinSet_one_eq_motzkinSet_one`, `EuclideanDomain.motzkinSet_subset_primeMotzkinSet`: monotonicity, symmetries, stage-`1` coincidence, and inclusion `E_n ⊆ E'_n`.
- `EuclideanDomain.exists_continuant_eq_unit_mul_of_mem_primeMotzkinSet`: continued-fraction representation of length `≤ k` for coprime pairs with denominator in `E'_k \ {0}`.
- `EuclideanDomain.isPrincipal_of_mem_motzkinSet_of_mem`, `EuclideanDomain.isPrincipal_of_mem_motzkinSet_of_dvd_span`: principality of ideals containing or dividing nonzero elements of `motzkinSet R k`.
- `EuclideanDomain.mem_primeMotzkinSet_of_dvd`: divisor closure of `primeMotzkinSet R k` away from zero on Dedekind domains.
- `EuclideanDomain.exists_isSemiEuclideanFunction_iff_iUnion_primeMotzkinSet_eq_univ`, `EuclideanDomain.isSemiEuclideanFunction_minimalSemiEuclideanFunction`, `EuclideanDomain.minimalSemiEuclideanFunction_eq_sInf_primeMotzkinSet`: exhaustion criterion and minimal semi-Euclidean function theorem.
- `EuclideanDomain.forall_coprime_lt_iff_forall_principal_span_lt`, `EuclideanDomain.isSemiEuclideanFunction_iff_isKStageEuclideanFunction_one_of_pid`: equivalence of semi-Euclidean and `1`-stage Euclidean functions for multiplicative maps on PIDs.
- `EuclideanDomain.mem_primeMotzkinSet_two_sqrtNegFive`, `EuclideanDomain.not_mem_motzkinSet_two_sqrtNegFive`: strict separation `E_2 ⊂neq E'_2` on `QuadraticAlgebra ℤ (-5) 0`.

**Sources**: [Motzkin 1949](https://doi.org/10.1090/s0002-9904-1949-09344-8), *The Euclidean algorithm*; [Samuel 1967](https://zbmath.org/?q=an%3A0146.06402), *Théorie algébrique des nombres*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


