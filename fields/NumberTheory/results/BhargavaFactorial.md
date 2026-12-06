# Bhargava Factorial

Area `PaperLib.NumberTheory.BhargavaFactorial` of DeepMind's PaperLib: 12 modules, 186 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BandZeroBound` | 2 | Vertical-Line and Critical-Strip Zero Bounds for Trapezoidal Contour Weights |
| `Carlitz` | 16 | The Carlitz Factorial, Monic Degree Products, and Digital Stirling Identities |
| `EulerKronecker` | 12 | Euler–Kronecker Constants and Pólya–Ostrowski Norm Recurrence Dirichlet Series |
| `Factorial` | 52 | Bhargava Factorial Ideals, Recurrence Cocycles, and Integer Specializations |
| `FunctionFieldZeta` | 10 | Function-Field Pólya Norm Recurrence, Rational Zeta Function, and Periodic Poles |
| `Ordering` | 20 | Greedy p-Orderings and Bhargava Valuations over Dedekind Domains |
| `OstrowskiIdeal` | 19 | Ostrowski Ideals, Principality Criterion, and the Pólya–Ostrowski Group |
| `PolyaFactorial` | 16 | Pólya–Ostrowski Factorial Ideals over Dedekind Domains |
| `PrimeError` | 7 | Unconditional Quantitative Error Term in the Prime Ideal Theorem |
| `Stirling` | 4 | Lamoureux's Number-Field Stirling Formula and Optimal Vandermonde Energy Asymptotics |
| `TrapezoidalWeight` | 15 | Trapezoidal Contour Weights and Bilateral Laplace Bounds |
| `VandermondeEnergy` | 13 | Vandermonde Energy Ideals and Optimal Subsets |

### Vertical-Line and Critical-Strip Zero Bounds for Trapezoidal Contour Weights

`PaperLib.NumberTheory.BhargavaFactorial.BandZeroBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/BandZeroBound.lean) · 2 public theorems · 3 definitions · 790 lines

This module establishes the unconditional vertical-line integral estimate along $\mathrm{Re}(s) = -\tfrac{1}{2}$ and the unconditional critical-strip zero sum bound for the Dedekind zeta function $\zeta_K(s)$ against the bilateral Laplace transform of `Real.trapezoidalContourWeight`, combining zero-free regions, horizontal-band zero counts, and exceptional Siegel-zero separation.

**Main declarations**

- `NumberField.trapezoidalBandBound`: explicit zero-count envelope $C_{\mathrm{LO}} (\log(|d_K|) + [K : \mathbb{Q}] \log(|t| + 3))$.
- `NumberField.trapezoidalVertLineBound`: unconditional bound on the vertical contour integral along $\mathrm{Re}(s) = -\tfrac{1}{2}$ weighted by `Real.trapezoidalContourWeight`.
- `NumberField.tsum_criticalStrip_zero_trapezoidal_le`: unconditional bound on the critical-strip zero sum of $\zeta_K(s)$ weighted by `bilatLaplace (Real.trapezoidalContourWeight a b c 1)`.

**Literature-linked results**

- *theorem, close match* — Proves vertical-line integral bounds on Re(s) = -1/2 and convergent critical-strip zero sums weighted by bilateral Laplace transforms of trapezoidal cutoffs. (2 declarations; Lagarias, Montgomery & Odlyzko 1979)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*


### The Carlitz Factorial, Monic Degree Products, and Digital Stirling Identities

`PaperLib.NumberTheory.BhargavaFactorial.Carlitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/Carlitz.lean) · 16 public theorems · 2 definitions · 1,025 lines

Over a finite field $F$ of cardinality $q = \lvert F \rvert$ and polynomial ring $A = F[X]$, this module formalizes Carlitz's degree products $D_i = \prod_{\deg a = i,\,a\text{ monic}} a$, the Carlitz factorial $\Pi_A(n) = \prod_{i \ge 0} D_i^{n_i}$ ($n = \sum_{i \ge 0} n_i q^i$), the identification $[n]!_{A,A} = (\Pi_A(n))$ with the Pólya--Ostrowski factorial ideal, the local irreducible valuations $v_P(\Pi_A(n)) = w_{q^{\deg P}}(n)$, Carlitz's carry recurrence $\Pi_A(n+1) / \Pi_A(n) = \prod_{j=1}^{v_q(n+1)} (X^{q^j} - X)$, and exact degree formulas including the extreme digital phases $n = q^m$ and $n = q^m - 1$.

**Main declarations**

- `Polynomial.carlitzMonicProd`, `Polynomial.carlitzMonicProd_def`, `Polynomial.carlitzMonicProd_zero`, `Polynomial.carlitzMonicProd_monic`, `Polynomial.carlitzMonicProd_ne_zero`, `Polynomial.natDegree_carlitzMonicProd`, `Polynomial.carlitzMonicProd_succ`: the Carlitz product $D_i$ of all monic polynomials of degree $i$, its degree $i q^i$, and the recurrence $D_{i+1} = (X^{q^{i+1}} - X) D_i^q$.
- `Polynomial.carlitzFactorial`, `Polynomial.carlitzFactorial_def`, `Polynomial.carlitzFactorial_zero`, `Polynomial.carlitzFactorial_monic`, `Polynomial.carlitzFactorial_ne_zero`, `Polynomial.carlitzFactorial_succ`, `Polynomial.emultiplicity_irreducible_carlitzFactorial`, `Polynomial.bhargavaFactorial_polynomial_univ`: the Carlitz factorial $\Pi_A(n)$, its carry recurrence, irreducible valuations, and equality $[n]!_{F[X],F[X]} = (\Pi_A(n))$.
- `Polynomial.natDegree_carlitzFactorial`, `Polynomial.natDegree_carlitzFactorial_pow_card`, `Polynomial.natDegree_carlitzFactorial_pow_card_sub_one`: exact degree expansion of $\Pi_A(n)$ and evaluations at the extreme digital phases $q^m$ and $q^m - 1$.

**Literature-linked results**

- *theorem, exact match* — Proves that (Pi_A(n)) equals the Pólya–Ostrowski/Bhargava factorial ideal of F_q[X] together with irreducible valuations, Carlitz's carry recurrence, and exact degree formulas. (16 declarations; Carlitz 1935; Bhargava 1997; Bhargava 2000)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Carlitz 1935](https://doi.org/10.1215/s0012-7094-35-00114-4), *On certain functions connected with polynomials in a Galois field*; [Bhargava 2000](https://doi.org/10.1080/00029890.2000.12005273), *The Factorial Function and Generalizations*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*


### Euler–Kronecker Constants and Pólya–Ostrowski Norm Recurrence Dirichlet Series

`PaperLib.NumberTheory.BhargavaFactorial.EulerKronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/EulerKronecker.lean) · 12 public theorems · 2 definitions · 700 lines

This module defines the Euler--Kronecker constant $\gamma_K$ of a number field $K$ as the constant term in the Laurent expansion of $\zeta_K'(s) / \zeta_K(s)$ at $s = 1$, proves $\gamma_{\mathbb{Q}} = \gamma$, establishes the two-term Laurent expansion \[ \zeta(s)\left(-\frac{\zeta_K'(s)}{\zeta_K(s)}\right) = \frac{1}{(s - 1)^2} + \frac{\gamma - \gamma_K}{s - 1} + O(1) \] near $s = 1$, defines the Pólya--Ostrowski logarithmic norm recurrence $b_K(n) = \log \mathrm{Nm}_{K/\mathbb{Q}}([n]!_{\mathcal{O}_K}[n-1]!_{\mathcal{O}_K}^{-1})$, identifies $b_K = 1 \star \Lambda_K$ as the Dirichlet divisor sum of the ideal von Mangoldt coefficients, and proves $\sum_{n \ge 1} b_K(n) n^{-s} = \zeta(s)(-\zeta_K'(s)/\zeta_K(s))$ for $\mathrm{Re}(s) > 1$.

**Main declarations**

- `NumberField.eulerKroneckerConstant`, `NumberField.eulerKroneckerConstant_def`, `NumberField.tendsto_neg_logDeriv_dedekindZeta_sub`, `NumberField.eulerKroneckerConstant_rat`, `NumberField.isBigO_riemannZeta_mul_neg_logDeriv_dedekindZeta_sub`: the Euler--Kronecker constant $\gamma_K$, its evaluation $\gamma_{\mathbb{Q}} = \gamma$, and the Laurent expansion of $\zeta(s)(-\zeta_K'(s)/\zeta_K(s))$ at $s = 1$.
- `NumberField.polyaLogRecurrence`, `NumberField.polyaLogRecurrence_def`, `NumberField.polyaLogRecurrence_zero`, `NumberField.polyaLogRecurrence_nonneg`, `NumberField.polyaLogRecurrence_eq_sum_primeVonMangoldtCoeff`, `NumberField.sum_Icc_polyaLogRecurrence_eq_log_absNorm`, `NumberField.sum_Icc_polyaLogRecurrence_eq_sum_primePsi`, `NumberField.LSeriesHasSum_polyaLogRecurrence`, `NumberField.LSeries_polyaLogRecurrence_eq`: the Pólya--Ostrowski norm recurrence $b_K(n)$, divisor-sum and Chebyshev-$\psi_K$ partial-sum identities, and Dirichlet series identity on $\mathrm{Re}(s) > 1$.

**Literature-linked results**

- *theorem, close match* — Establishes gamma_Q = gamma, the two-term Laurent expansion of -zeta(s) zeta_K'(s) / zeta_K(s) at s = 1, and the Dirichlet convolution identity with the number-field von Mangoldt function. (12 declarations; Ihara 2007; Bhargava 1997)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Ihara 2007](https://doi.org/10.1007/978-0-8176-4532-8_5), *On the Euler-Kronecker constants of global fields and primes with small norms*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*


### Bhargava Factorial Ideals, Recurrence Cocycles, and Integer Specializations

`PaperLib.NumberTheory.BhargavaFactorial.Factorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/Factorial.lean) · 52 public theorems · 8 definitions · 631 lines

This module defines the Bhargava factorial ideal $[n]!_{S,R}$, the local recurrence cocycle $a_{S,\mathfrak{p}}(n)$, the global recurrence ideal $\mathfrak{r}_{S,R}(n)$, and their invertible fractional-ideal units, together with affine-image invariance and the specialization to integer Bhargava factorials $n!_S$ (including $n!_{\mathbb{Z}} = n!$ and $n!_{a\mathbb{Z}+b} = a^n n!$ for $a \ge 1$).

**Main declarations**

- `IsDedekindDomain.bhargavaFactorial`, `IsDedekindDomain.bhargavaCocycle`, `IsDedekindDomain.bhargavaRecurrenceIdeal`, `IsDedekindDomain.bhargavaFactorialUnit`, `IsDedekindDomain.bhargavaRecurrenceUnit`: the factorial ideal $[n]!_{S,R}$, recurrence cocycle $a_{S,\mathfrak{p}}(n)$, recurrence ideal $\mathfrak{r}_{S,R}(n)$, and invertible fractional-ideal units with telescoping product identities.
- `IsDedekindDomain.isPOrdering_image_affine`, `IsDedekindDomain.bhargavaVal_image_affine`, `IsDedekindDomain.bhargavaFactorial_image_affine`: affine scaling and translation invariance.
- `Int.heightOneSpectrum`, `Int.primesEquivHeightOneSpectrum`, `Int.bhargavaFactorial`, `Int.multiplicity_bhargavaFactorial`, `Int.bhargavaFactorial_div_eq_finprod`, `Int.bhargavaFactorial_univ`, `Int.bhargavaFactorial_affine`: rational-prime correspondence and the integer Bhargava factorial $n!_S$.

**Literature-linked results**

- *theorem, exact match* — Proves Bhargava's generalized binomial-ideal divisibility, affine-transformation invariance, and specializations n!_Z = n! and n!_{a Z + b} = a^n n!. (52 declarations; Bhargava 1997; Bhargava 2000)

**Sources**: [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*; [Bhargava 2000](https://doi.org/10.1080/00029890.2000.12005273), *The Factorial Function and Generalizations*


### Function-Field Pólya Norm Recurrence, Rational Zeta Function, and Periodic Poles

`PaperLib.NumberTheory.BhargavaFactorial.FunctionFieldZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/FunctionFieldZeta.lean) · 10 public theorems · 3 definitions · 660 lines

This module defines the degree-weighted Pólya--Ostrowski recurrence $b_A(n) = \deg([n]!_A [n-1]!_A^{-1})$ for a Dedekind domain $A$ over a finite constant field $F$ ($q = \lvert F \rvert$), establishes the exact formula $b_{F[X]}(n) = \sum_{j \ge 1,\, q^j \mid n} q^j$ from Carlitz's carry recurrence, defines the rational zeta function $\zeta_{F[X]}(s) = \sum_{I \ne 0} \mathrm{Nm}(I)^{-s} = (1 - q^{1-s})^{-1}$, proves the Dirichlet series identity \[ \sum_{n \ge 1} \frac{b_{F[X]}(n)}{n^s} = \frac{\zeta(s)}{\log q}\left(-\frac{\zeta'_{F[X]}(s)}{\zeta_{F[X]}(s)}\right) \qquad (\mathrm{Re}(s) > 1), \] and characterizes the periodic vertical pole line $s = 1 + \frac{2\pi i k}{\log q}$ ($k \in \mathbb{Z}$).

**Main declarations**

- `IsDedekindDomain.polyaDegreeRecurrence`, `IsDedekindDomain.polyaDegreeRecurrence_def`, `IsDedekindDomain.polyaDegreeRecurrence_zero`, `IsDedekindDomain.polyaDegreeRecurrence_mul_log_eq`: the degree-weighted Pólya--Ostrowski recurrence $b_A(n)$ and its relation to the logarithmic norm recurrence.
- `Polynomial.polyaDegreeRecurrence_eq_sum_pow`, `Polynomial.functionFieldZeta`, `Polynomial.functionFieldZeta_def`, `Polynomial.functionFieldZeta_eq_tsum_monic`, `Polynomial.neg_logDeriv_functionFieldZeta`, `Polynomial.LSeriesHasSum_polyaDegreeRecurrence`, `Polynomial.LSeries_polyaDegreeRecurrence_eq`, `Polynomial.functionFieldZeta_pole_translate`: explicit divisor-sum evaluation of $b_{F[X]}(n)$, the rational zeta function $\zeta_{F[X]}(s)$, the Dirichlet series identity on $\mathrm{Re}(s) > 1$, and the periodic pole characterization.

**Literature-linked results**

- *theorem, close match* — Proves the exact q-power divisor sum formula for the degree recurrence and identifies its Dirichlet series with -zeta(s) zeta'_{F_q[X]}(s) / (log q * zeta_{F_q[X]}(s)). (10 declarations; Carlitz 1935; Bhargava 1997)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Carlitz 1935](https://doi.org/10.1215/s0012-7094-35-00114-4), *On certain functions connected with polynomials in a Galois field*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*


### Greedy p-Orderings and Bhargava Valuations over Dedekind Domains

`PaperLib.NumberTheory.BhargavaFactorial.Ordering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/Ordering.lean) · 20 public theorems · 4 definitions · 507 lines

Flags: 1 formalization caveat

This module develops Bhargava's theory of $\mathfrak{p}$-orderings and local Bhargava valuations $\nu_{S,\mathfrak{p}}(n)$ for an arbitrary subset $S$ of a Dedekind domain $R$, including existence of greedy $\mathfrak{p}$-orderings on infinite subsets, monic-polynomial upper bounds, independence of the chosen $\mathfrak{p}$-ordering, monotonicity in $n$, subset antitonicity, the Vandermonde determinant valuation bound, and finite prime support.

**Main declarations**

- `IsDedekindDomain.IsPOrdering`, `IsDedekindDomain.isPOrdering_def`, `IsDedekindDomain.isPOrdering_iff`, `IsDedekindDomain.IsPOrdering.mem`, `IsDedekindDomain.IsPOrdering.maximal_intValuation`, `IsDedekindDomain.IsPOrdering.prod_sub_ne_zero`, `IsDedekindDomain.IsPOrdering.injective`, `IsDedekindDomain.exists_isPOrdering`: greedy $\mathfrak{p}$-orderings and their existence on infinite subsets.
- `IsDedekindDomain.bhargavaVal`, `IsDedekindDomain.bhargavaVal_def`, `IsDedekindDomain.bhargavaVal_eq_zero_of_not_infinite`, `IsDedekindDomain.bhargavaVal_zero`, `IsDedekindDomain.bhargavaVal_eq_of_isPOrdering`, `IsDedekindDomain.intValuation_prod_eq_exp_neg_bhargavaVal`, `IsDedekindDomain.prod_sub_mem_pow_bhargavaVal`: the canonical local valuation $\nu_{S,\mathfrak{p}}(n)$ and Bhargava's independence theorem.
- `IsDedekindDomain.exists_notMem_pow_succ_eval_of_monic`, `IsDedekindDomain.exists_count_eval_le_bhargavaVal_of_monic`, `IsDedekindDomain.le_bhargavaVal_of_forall_mem_pow_eval_of_monic`: monic-polynomial upper bounds on $\mathfrak{p}$-adic valuations.
- `IsDedekindDomain.bhargavaVal_mono`, `IsDedekindDomain.bhargavaVal_anti_set`, `IsDedekindDomain.sum_bhargavaVal_le_count_det_vandermonde`, `IsDedekindDomain.hasFiniteMulSupport_bhargavaVal`: monotonicity, subset antitonicity, Vandermonde determinant lower bound, and finite prime support.

**Literature-linked results**

- *theorem, exact match* — Proves existence of greedy p-orderings on infinite subsets, Bhargava's theorem that nu_{S, p}(n) is independent of the choice of p-ordering, Vandermonde bounds, and finite prime support. (20 declarations; Bhargava 1997; Bhargava 2000)

**Sources**: [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*; [Bhargava 2000](https://doi.org/10.1080/00029890.2000.12005273), *The Factorial Function and Generalizations*


### Ostrowski Ideals, Principality Criterion, and the Pólya–Ostrowski Group

`PaperLib.NumberTheory.BhargavaFactorial.OstrowskiIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/OstrowskiIdeal.lean) · 19 public theorems · 5 definitions · 424 lines

This module defines the Ostrowski ideals $\Pi_q(R) = \prod_{\#(R/\mathfrak{p}) = q} \mathfrak{p}$ of a Dedekind domain $R$ with finite residue quotients, proves the finite-norm factorization $[n]!_{R,R} = \prod_{q=2}^n \Pi_q(R)^{w_q(n)}$, establishes the Pólya--Ostrowski principality criterion ($[n]!_{R,R}$ is principal for all $n$ iff $\Pi_q(R)$ is principal for all $q \ge 2$), defines the Pólya--Ostrowski subgroup $\mathrm{Po}(R) \le \mathrm{Cl}(R)$ generated by the ideal classes $[\Pi_q(R)]$, and specializes these results to rings of integers $\mathcal{O}_K$ of number fields.

**Main declarations**

- `IsDedekindDomain.ostrowskiProduct`, `IsDedekindDomain.ostrowskiProduct_def`, `IsDedekindDomain.hasFiniteMulSupport_ostrowskiProduct`, `IsDedekindDomain.ostrowskiProduct_eq_top_of_lt_two`, `IsDedekindDomain.ostrowskiProduct_zero`, `IsDedekindDomain.ostrowskiProduct_one`, `IsDedekindDomain.ostrowskiProduct_ne_bot`, `IsDedekindDomain.count_ostrowskiProduct`: the Ostrowski ideal $\Pi_q(R)$ and its prime-ideal multiplicities.
- `IsDedekindDomain.bhargavaFactorial_univ_eq_prod_ostrowskiProduct`, `IsDedekindDomain.forall_isPrincipal_bhargavaFactorial_univ_iff`: finite-norm Ostrowski factorization and the Pólya--Ostrowski principality criterion.
- `IsDedekindDomain.polyaSubgroup`, `IsDedekindDomain.polyaSubgroup_def`, `IsDedekindDomain.mem_polyaSubgroup_ostrowskiProduct`, `IsDedekindDomain.mem_polyaSubgroup_bhargavaFactorial_univ`, `IsDedekindDomain.polyaSubgroup_eq_bot_iff`: the Pólya--Ostrowski subgroup of `ClassGroup R` and its triviality characterization.
- `IsDedekindDomain.bhargavaVal_ringOfIntegers_univ`, `IsDedekindDomain.bhargavaCocycle_ringOfIntegers_univ`, `IsDedekindDomain.bhargavaFactorial_ringOfIntegers_univ`, `IsDedekindDomain.ostrowskiProduct_ringOfIntegers`, `IsDedekindDomain.bhargavaFactorial_ringOfIntegers_univ_eq_prod_ostrowskiProduct`, `IsDedekindDomain.forall_isPrincipal_bhargavaFactorial_ringOfIntegers_univ_iff`, `NumberField.polyaSubgroup`, `NumberField.polyaGroup`: specializations to number-field rings of integers $\mathcal{O}_K$.

**Literature-linked results**

- *theorem, exact match* — Proves the Ostrowski factorization [n]!_{R, R} = prod_q Pi_q(R)^(w_q(n)) and the Pólya–Ostrowski criterion characterizing Pólya fields via principality of all Ostrowski ideals. (19 declarations; Cahen & Chabert 1996; Bhargava 1997)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*


### Pólya–Ostrowski Factorial Ideals over Dedekind Domains

`PaperLib.NumberTheory.BhargavaFactorial.PolyaFactorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/PolyaFactorial.lean) · 16 public theorems · 1 definitions · 537 lines

This module develops the Pólya--Ostrowski theory of Bhargava factorials for the full ring $S = R$ of a Dedekind domain $R$ with finite residue quotients, proving that $\nu_{R,\mathfrak{p}}(n) = w_{q_{\mathfrak{p}}}(n)$ via base-$q_{\mathfrak{p}}$ uniformizer $\mathfrak{p}$-orderings, where $q_{\mathfrak{p}} = \#(R/\mathfrak{p})$ and $w_q(n) = \sum_{j=1}^n \lfloor n / q^j \rfloor$ is the Legendre weight.

**Main declarations**

- `Nat.legendreWeight`, `Nat.legendreWeight_def`, `Nat.legendreWeight_zero_right`, `Nat.legendreWeight_zero_left`, `Nat.legendreWeight_one_left`, `Nat.legendreWeight_eq_zero_of_lt`, `Nat.legendreWeight_self`, `Nat.legendreWeight_mono`, `Nat.legendreWeight_eq_sum_Icc_of_le`, `Nat.legendreWeight_succ`, `Nat.legendreWeight_succ_sub`, `Nat.legendreWeight_sub_pred`: Legendre weights $w_q(n) = \sum_{j=1}^{n} \lfloor n / q^j \rfloor$ and their recurrence differences.
- `Ring.HasFiniteQuotients.of_ringEquiv`: transport of finite residue quotients along a ring isomorphism.
- `IsDedekindDomain.bhargavaVal_univ_eq_legendreWeight`, `IsDedekindDomain.bhargavaCocycle_univ_eq`, `IsDedekindDomain.bhargavaFactorial_univ_eq_finprod_legendreWeight`, `IsDedekindDomain.bhargavaFactorialUnit_univ_eq_finprod`: Pólya--Ostrowski prime valuation, recurrence cocycle, and prime-power factorization of $[n]!_{R,R}$ via base-$q$ uniformizer $\mathfrak{p}$-orderings.

**Literature-linked results**

- *theorem, exact match* — Proves that for the full Dedekind domain S = R with finite residue fields, the local Bhargava valuation at p equals the Legendre weight w_{N(p)}(n). (16 declarations; Bhargava 1997; Bhargava 2000)

**Sources**: [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*; [Bhargava 2000](https://doi.org/10.1080/00029890.2000.12005273), *The Factorial Function and Generalizations*


### Unconditional Quantitative Error Term in the Prime Ideal Theorem

`PaperLib.NumberTheory.BhargavaFactorial.PrimeError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/PrimeError.lean) · 7 public theorems · 2 definitions · 572 lines

This module proves unconditionally (under standard Lean axioms only) the Prime Ideal Theorem with quantitative error term `ψ_K(x) = x + O_K(x / (log x)^2)` for every number field `K`, together with its concrete bound for `2 ≤ x` and rational specialization to `Chebyshev.psi` over `ℚ`.

**Main declarations**

- `NumberField.primePsi_eq_of_ringEquiv`: invariance of `TauCeti.primePsi K Set.univ` under a ring isomorphism `K₁ ≃+* K₂`.
- `Rat.primePsi_univ_eq_chebyshevPsi`: identification `TauCeti.primePsi ℚ Set.univ x = Chebyshev.psi x`.
- `NumberField.isBigO_primePsi_sub_id_div_log_sq`: unconditional asymptotic error term `(fun x : ℝ ↦ TauCeti.primePsi K Set.univ x - x) =O[Filter.atTop] fun x : ℝ ↦ x / Real.log x ^ 2`.
- `NumberField.exists_abs_primePsi_sub_le_div_log_sq`: concrete quantitative bound `∃ C > 0, ∀ x : ℝ, 2 ≤ x → |TauCeti.primePsi K Set.univ x - x| ≤ C * x / Real.log x ^ 2`.
- `Rat.isBigO_primePsi_sub_id_div_log_sq`, `Rat.isBigO_chebyshevPsi_sub_id_div_log_sq`, `Rat.exists_abs_chebyshevPsi_sub_le_div_log_sq`: rational specializations over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves the unconditional quantitative Prime Ideal Theorem psi_K(x) = x + O_K(x / (log x)^2) for every number field K and its rational Chebyshev specialization. (7 declarations; Lagarias, Montgomery & Odlyzko 1979; Ihara 2007)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*; [Ihara 2007](https://doi.org/10.1007/978-0-8176-4532-8_5), *On the Euler-Kronecker constants of global fields and primes with small norms*


### Lamoureux's Number-Field Stirling Formula and Optimal Vandermonde Energy Asymptotics

`PaperLib.NumberTheory.BhargavaFactorial.Stirling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/Stirling.lean) · 4 public theorems · 0 definitions · 1,145 lines

This module proves unconditionally (under standard Lean axioms) Lamoureux's two-term Stirling formula for the norm of the Pólya--Ostrowski factorial ideal of a number field $K$: \[ \log \mathrm{Nm}_{K/\mathbb{Q}}([n]!_{\mathcal{O}_K}) = n \log n + (\gamma - \gamma_K - 1) n + o_K(n), \] together with the Byszewski--Frączyk--Szumowicz asymptotic for the Vandermonde energy ideal $\mathcal{E}(T)$ of $n$-optimal subsets $T \subset \mathcal{O}_K$ ($\lvert T \rvert = n + 1$): \[ \log \mathrm{Nm}_{K/\mathbb{Q}}(\mathcal{E}(T)) = n^2 \log n - \left(\frac{3}{2} + \gamma_K - \gamma\right) n^2 + o_K(n^2). \]

**Main declarations**

- `NumberField.hasIntegral_primePsi_sub_id_div_sq`, `NumberField.integral_Ioi_primePsi_sub_id_div_sq`: integrability of $(\psi_K(u) - u) / u^2$ on $(1, \infty)$ and its exact Abel--Mellin evaluation $\int_1^\infty \frac{\psi_K(u) - u}{u^2}\,\mathrm{d}u = -\gamma_K - 1$.
- `NumberField.isLittleO_log_absNorm_bhargavaFactorial_univ`: Lamoureux's two-term Stirling formula $\log \mathrm{Nm}([n]!_{\mathcal{O}_K}) - (n \log n + (\gamma - \gamma_K - 1)n) = o_K(n)$.
- `NumberField.isLittleO_log_absNorm_vandermondeEnergy_optimal`: the Barnes-level Stirling formula $\log \mathrm{Nm}(\mathcal{E}(T)) - (n^2 \log n - (\frac{3}{2} + \gamma_K - \gamma)n^2) = o_K(n^2)$ for any sequence of $n$-optimal subsets $T_n \subset \mathcal{O}_K$ of size $n + 1$.

**Literature-linked results**

- *theorem, close match* — Proves the two-term number-field Stirling asymptotic log Nm([n]!_{O_K}) = n log n + (gamma - gamma_K - 1) n + o_K(n) and the corresponding Vandermonde energy asymptotic on optimal subsets. (4 declarations; Bhargava 1997; Ihara 2007)

**Sources**: [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*; [Ihara 2007](https://doi.org/10.1007/978-0-8176-4532-8_5), *On the Euler-Kronecker constants of global fields and primes with small norms*


### Trapezoidal Contour Weights and Bilateral Laplace Bounds

`PaperLib.NumberTheory.BhargavaFactorial.TrapezoidalWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/TrapezoidalWeight.lean) · 15 public theorems · 1 definitions · 335 lines

This module defines the piecewise-linear trapezoidal contour weight `Real.trapezoidalContourWeight` on `[a, d] ⊆ [0, 1]` and proves its continuity, support, exact bilateral Laplace transform, vertical-strip decay estimates, admissibility for smoothed Mellin--Laplace explicit formulas, and exponential-weighting bounds on the negative real axis.

**Main declarations**

- `Real.trapezoidalContourWeight`, `Real.trapezoidalContourWeight_def`: piecewise-linear trapezoidal cutoff equal to `1` on `[b, c]` and supported in `[a, d]`.
- `Real.trapezoidalContourWeight_nonneg`, `Real.trapezoidalContourWeight_le_one`, `Real.continuous_trapezoidalContourWeight`, `Real.trapezoidalContourWeight_eq_zero_of_notMem`, `Real.trapezoidalContourWeight_eq_one_of_mem`: pointwise bounds, continuity, support, and plateau value.
- `Real.bilatLaplace_trapezoidalContourWeight`, `Real.re_bilatLaplace_trapezoidalContourWeight_zero_nonneg`, `Real.re_bilatLaplace_trapezoidalContourWeight_zero_le`: closed-form bilateral Laplace transform for `s ≠ 0` and mass bounds at `s = 0`.
- `Real.norm_bilatLaplace_trapezoidalContourWeight_le_div`, `Real.norm_bilatLaplace_trapezoidalContourWeight_le_div_sq`, `Real.norm_bilatLaplace_trapezoidalContourWeight_le`, `Real.isAdmissibleContourWeight_trapezoidalContourWeight`: `O(|s|⁻¹)` and `O(|s|⁻²)` decay bounds and contour-weight admissibility.
- `Real.mul_re_bilatLaplace_trapezoidalContourWeight_neg_le`, `Real.le_mul_re_bilatLaplace_trapezoidalContourWeight_neg`: two-sided exponential comparison at `-L` for `L > 0`.

**Literature-linked results**

- *theorem, close match* — Establishes continuity, exact bilateral Laplace transform evaluation, quadratic vertical decay O(1 / |s|^2), and explicit-formula admissibility of trapezoidal weights. (15 declarations; Lagarias, Montgomery & Odlyzko 1979)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Lagarias, Montgomery & Odlyzko 1979](https://doi.org/10.1007/bf01390234), *A bound for the least prime ideal in the Chebotarev Density Theorem*


### Vandermonde Energy Ideals and Optimal Subsets

`PaperLib.NumberTheory.BhargavaFactorial.VandermondeEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/BhargavaFactorial/VandermondeEnergy.lean) · 13 public theorems · 3 definitions · 415 lines

This module defines the Vandermonde energy ideal $\mathcal{E}(T)$ of a finite subset $T$ of a commutative ring $R$, proves universal divisibility by squared Barnes products of Bhargava factorials over any Dedekind domain $R$, establishes the Byszewski--Frączyk--Szumowicz characterization of $n$-optimal subsets, and exhibits optimal and non-optimal witnesses over $\mathbb{Z}$.

**Main declarations**

- `IsDedekindDomain.vandermondeEnergyIdeal`, `IsDedekindDomain.vandermondeEnergyIdeal_def`, `IsDedekindDomain.vandermondeEnergyIdeal_empty`, `IsDedekindDomain.vandermondeEnergyIdeal_singleton`, `IsDedekindDomain.vandermondeEnergyIdeal_pair`, `IsDedekindDomain.vandermondeEnergyIdeal_ne_bot`, `IsDedekindDomain.vandermondeEnergyIdeal_eq_span_det_sq`: Vandermonde energy ideal $\mathcal{E}(T) = \left(\prod_{x \ne y \in T}(x - y)\right)$ and its squared Vandermonde determinant representation.
- `IsDedekindDomain.IsOptimalEnergySubset`, `IsDedekindDomain.isOptimalEnergySubset_def`, `IsDedekindDomain.prod_bhargavaFactorial_sq_dvd_vandermondeEnergyIdeal`, `IsDedekindDomain.isOptimalEnergySubset_iff`: universal factorial-square divisibility and the Byszewski--Frączyk--Szumowicz optimality criterion.
- `Int.isOptimalEnergySubset_range`, `Int.isOptimalEnergySubset_zero_one`, `Int.isOptimalEnergySubset_zero_one_two`, `Int.not_isOptimalEnergySubset_zero_one_three`: $n$-optimal sets $\{0, 1, \dots, n\}$ and the negative witness $\{0, 1, 3\}$ over $\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Proves universal divisibility of the Vandermonde energy ideal by squared products of Bhargava factorials and characterizes optimal subsets attaining equality. (13 declarations; Bhargava 1997; Bhargava 2000)

**Sources**: [Cahen & Chabert 1996](https://doi.org/10.1090/surv/048), *Integer-Valued Polynomials*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bhargava 1997](https://doi.org/10.1515/crll.1997.490.101), *P-orderings and polynomial functions on arbitrary subsets of Dedekind rings*; [Bhargava 2000](https://doi.org/10.1080/00029890.2000.12005273), *The Factorial Function and Generalizations*


