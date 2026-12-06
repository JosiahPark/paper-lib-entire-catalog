# Prime Clusters

Area `PaperLib.NumberTheory.PrimeClusters` of DeepMind's PaperLib: 6 modules, 112 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdmissibleForms` | 29 | Admissible Families of Linear Forms, Greedy-Mertens Extraction, and Dickson's Conjectures |
| `CompositeVaughan` | 1 | Composite-Modulus Vaughan Character-Sum Mean Value |
| `LandauPageBombieri` | 5 | Landau–Page Exceptional-Modulus Bombieri–Vinogradov Equidistribution |
| `LandauPageExceptional` | 1 | Landau–Page Exceptional-Modulus Theorem |
| `MaynardClusters` | 6 | Maynard's Dense Prime Clusters Megatheorem and Removal of Admissibility |
| `WellDistributed` | 70 | Dyadic Progression Counts, Linear-Form Totients, and Maynard's Well-Distribution Hypothesis |

### Admissible Families of Linear Forms, Greedy-Mertens Extraction, and Dickson's Conjectures

`PaperLib.NumberTheory.PrimeClusters.AdmissibleForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeClusters/AdmissibleForms.lean) · 29 public theorems · 6 definitions · 732 lines

Flags: states conjecture(s)

This module develops admissible families of integer linear forms $L_i(n) = u_i n + v_i$ and admissible shift families $n + a_i$, connects admissibility to local congruence solution counts `Int.linearFormSolutionCount`, proves the greedy residue-sifting and Mertens third theorem extraction of admissible subfamilies of cardinality $\gg s / \log s$ from $s \ge 5$ pairwise distinct coprime linear forms, and formulates Dickson's prime clusters conjecture alongside its quantitative refinement with unconditional base cases and non-admissibility sharpness results.

**Main declarations**

- `Int.IsAdmissibleLinearForms`: admissibility of $k$ integer linear forms $L_i(n) = u_i n + v_i$ ($1 \le u_i$ and local prime avoidance modulo every prime $p$).
- `Int.IsAdmissibleLinearForms.isCoprime`, `Int.IsAdmissibleLinearForms.comp`, `Int.isAdmissibleLinearForms_iff_linearFormSolutionCount_lt`, `Int.exists_not_dvd_of_isCoprime_of_lt`: coprimality necessity, index pullback, equivalence with $\rho(p) < p$, and automatic prime avoidance for $p > k$.
- `Nat.IsAdmissibleShifts`, `Nat.isAdmissibleShifts_iff_isAdmissibleLinearForms`, `Nat.IsAdmissibleShifts.comp`, `Nat.IsAdmissibleShifts.add_const`, `Nat.isAdmissibleShifts_one`: admissible shift families $n + a_i$ and their basic closure properties.
- `Nat.isAdmissibleShifts_zero_two_six`, `Nat.not_isAdmissibleShifts_zero_one`, `Int.not_isAdmissibleLinearForms_two_four`: positive and negative admissibility benchmarks.
- `Int.exists_admissible_subfamily_of_coprime`: greedy-Mertens extraction of an admissible subfamily of size $\ell \ge c s / \log s$ from $s \ge 5$ pairwise distinct coprime linear forms.
- `Nat.DicksonPrimeClustersConjecture`, `Nat.QuantitativeDicksonConjecture`: qualitative and quantitative Dickson prime cluster conjectures, paired with `Nat.dicksonPrimeClustersConjecture_of_quantitativeDicksonConjecture`, `Nat.frequently_prime_add_const`, `Nat.exists_prime_shifts_of_one_le_delta`, `Nat.not_forall_prime_add_zero_one`, and `Nat.not_frequently_forall_prime_add_zero_one`.

**Literature-linked results**

- *conjecture, exact match* — Qualitative shift form of Dickson's prime clusters conjecture for injective admissible shift families. (1 declaration; Hardy & Littlewood 1923; Bateman & Horn 1962)
- *conjecture, exact match* — Quantitative Dickson conjecture asserting simultaneous prime values along admissible shifts of logarithmic length below polynomial thresholds. (1 declaration; Maynard 2016; Bateman & Horn 1962)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.AdmissibleForms (Admissible Families of Linear Forms, Greedy-Mertens Extraction, and Dickson's Conjectures). (15 declarations; Maynard 2016; Maynard 2014)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.AdmissibleForms (Admissible Families of Linear Forms, Greedy-Mertens Extraction, and Dickson's Conjectures). (14 declarations; Maynard 2016; Maynard 2014)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Littlewood 1923](https://doi.org/10.1007/bf02403921), *Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes*; [Bateman & Horn 1962](https://doi.org/10.1090/s0025-5718-1962-0148632-7), *A Heuristic Asymptotic Formula Concerning the Distribution of Prime Numbers*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Composite-Modulus Vaughan Character-Sum Mean Value

`PaperLib.NumberTheory.PrimeClusters.CompositeVaughan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeClusters/CompositeVaughan.lean) · 1 public theorems · 0 definitions · 1,184 lines

This module proves the composite-modulus Vaughan mean-value estimate for primitive twisted Chebyshev sums $\psi(Z, \chi)$ over arbitrary intervals of conductors $d \in [D_1, D_2]$: combining Vaughan's four-term decomposition (`DirichletCharacter.vonMangoldt_sum_eq_vaughan`), the Pólya–Vinogradov bound on small conductors, and the composite hyperbolic bilinear Large Sieve (`LargeSieve.hyperbolicBilinear_largeSieve_le`) yields $\sum_{d=D_1}^{D_2} \varphi(d)^{-1} \sum_{\chi\text{ prim mod }d} \|\psi(Z, \chi)\| \le C_{\mathrm{BV}} (\log Z)^6 (Z / D_1 + Z^{5/6} + D_2 \sqrt{Z})$.

**Main declarations**

- `Chebyshev.exists_sum_composite_primitive_psiTwist_le`: composite-modulus Vaughan mean-value bound for primitive `Chebyshev.psiTwist` sums.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.CompositeVaughan (Composite-Modulus Vaughan Character-Sum Mean Value). (1 declaration; Maynard 2016; Davenport 1980; Montgomery & Vaughan 1973)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 1973](https://doi.org/10.1112/s0025579300004708), *The large sieve*


### Landau–Page Exceptional-Modulus Bombieri–Vinogradov Equidistribution

`PaperLib.NumberTheory.PrimeClusters.LandauPageBombieri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeClusters/LandauPageBombieri.lean) · 5 public theorems · 0 definitions · 1,309 lines

This module combines the Landau–Page exceptional-modulus theorem (`PaperLib.DirichletCharacter.exists_landauPage_exceptional_modulus`) with the composite-modulus Vaughan mean-value estimate (`Chebyshev.exists_sum_composite_primitive_psiTwist_le`) to establish unconditional Landau–Page Bombieri–Vinogradov equidistribution theorems under standard Lean axioms for `Chebyshev.maxPsiModError` (for $y \ge \sqrt{x}$) and `Nat.maxPrimeCountingModError` (for $z \ge x$) over moduli $1 \le q \le Q$ coprime to the exceptional prime $B$ (either $B = 1$ or prime $B > \log\log x$), together with the elementary totient-ratio bound $|\varphi(B)/B - 1| \le 1/B$ and the general exponential-saving window bound for $0 \le \theta < 1/2$, $1 \le C_z$, $\beta_1, \beta_2 \ge 0$, $Q \le x^\theta (\log x)^{\beta_1}$, and $x \le z \le C_z x (\log x)^{\beta_2}$.

**Main results**

- `PaperLib.Chebyshev.maxPsiModError_le_sum_primitive`: general composite-modulus character-orthogonality and conductor-reduction bound for `Chebyshev.maxPsiModError`.
- `PaperLib.Chebyshev.exists_landauPage_coprime_sum_maxPsiModError_le`: Landau–Page Bombieri–Vinogradov mean-value bound for `Chebyshev.maxPsiModError` over $1 \le q \le Q$ with $(q, B) = 1$ and $y \ge \sqrt{x}$.
- `PaperLib.Nat.abs_totient_div_self_sub_one_le_inv`: elementary bound $|\varphi(B)/B - 1| \le 1/B$ whenever $B = 1$ or $B$ is prime.
- `PaperLib.Nat.exists_landauPage_coprime_sum_maxPrimeCountingModError_le`: Landau–Page Bombieri–Vinogradov mean-value bound for `Nat.maxPrimeCountingModError` over $1 \le q \le Q$ with $(q, B) = 1$ and $z \ge x$.
- `PaperLib.Nat.exists_landauPage_coprime_rpow_window_le`: exponential-saving bound $O(x \exp(-c\sqrt{\log x}))$ for `Nat.maxPrimeCountingModError` over $1 \le q \le x^\theta (\log x)^{\beta_1}$ with $(q, B) = 1$ and $x \le z \le C_z x (\log x)^{\beta_2}$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.LandauPageBombieri (Landau–Page Exceptional-Modulus Bombieri–Vinogradov Equidistribution). (5 declarations; Maynard 2016; Davenport 1980; Montgomery & Vaughan 1973)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 1973](https://doi.org/10.1112/s0025579300004708), *The large sieve*


### Landau–Page Exceptional-Modulus Theorem

`PaperLib.NumberTheory.PrimeClusters.LandauPageExceptional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeClusters/LandauPageExceptional.lean) · 1 public theorems · 0 definitions · 889 lines

This module proves the Landau–Page real-zero uniqueness theorem and largest-prime-factor exceptional modulus avoidance for Dirichlet $L$-functions and twisted Chebyshev sums `Chebyshev.psiTwist`, under standard Lean axioms.

**Main results**

- `PaperLib.DirichletCharacter.exists_landauPage_exceptional_modulus`: for sufficiently large $x$, there is an integer $B \in [1, \exp(c_1 \sqrt{\log x})]$ — either $B = 1$ or a prime $B > \log\log x$ — such that every primitive Dirichlet character $\chi$ modulo $d \in [3, \exp(c_1 \sqrt{\log x})]$ coprime to $B$ satisfies $\|\psi(y, \chi)\| \le C_{\mathrm{LP}} y \exp(-c_{\mathrm{LP}} \sqrt{\log y})$ for all $y \ge \sqrt{x}$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.LandauPageExceptional (Landau–Page Exceptional-Modulus Theorem). (1 declaration; Maynard 2016; Davenport 1980; Montgomery & Vaughan 1973)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 1973](https://doi.org/10.1112/s0025579300004708), *The large sieve*


### Maynard's Dense Prime Clusters Megatheorem and Removal of Admissibility

`PaperLib.NumberTheory.PrimeClusters.MaynardClusters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeClusters/MaynardClusters.lean) · 6 public theorems · 0 definitions · 581 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module registers James Maynard's sieve theorem for dense prime clusters in well-distributed subsets (J. Maynard, *Dense clusters of primes in subsets*, Compos. Math. 152 (2016), 1517–1554, Theorem 3.1) as the canonical missing-pillar megatheorem `Int.maynard_dense_clusters`, alongside:

1. **Unmarked base cases and hypothesis-sharpness counterexamples under standard Lean axioms** (zero `.megatheoremAx` dependencies):
- the unconditional empty-set base case `Int.maynard_dense_clusters_empty_set` showing that the cluster lower bound holds unconditionally for $\mathcal{A} = \emptyset$ and any $C, c > 0$;
- sharpness of admissibility `Int.not_maynard_dense_clusters_of_zero_one_shifts` showing that dropping `Int.IsAdmissibleLinearForms` refutes the positive cluster lower bound on $\mathcal{A} = \mathbb{Z}$ for the consecutive shift family $(n, n + 1)$ whenever $x \ge 3$ and the threshold exceeds $1$ (or equals $2$);
- sharpness of injectivity `Int.not_maynard_dense_clusters_of_const_form` showing that dropping `Function.Injective` refutes the positive cluster lower bound on $\mathcal{A} = \mathbb{Z}$ for a repeated constant linear form $L_i(n) = u_0 n + v_0$ whenever $C^{-1} \delta \log k > 1$.
2. **Canonical megatheorem pillar**: `Int.maynard_dense_clusters`.
3. **Standard corollaries** (all tagged `@[megatheorem_corollary]`):
- `Int.maynard_dense_clusters_int`: integer-endpoint specialization of `Int.maynard_dense_clusters` for $x \in \mathbb{Z}$ with $2 \le x$;
- `Int.maynard_dense_clusters_of_coprime`: removal of admissibility for pairwise distinct coprime linear forms via `Int.exists_admissible_subfamily_of_coprime`, delivering both the explicit $(\log x)^k e^{C_1 k}$ denominator bound and the $\exp(C_1 (\log x)^\alpha)$ denominator bound;
- `Int.maynard_dense_clusters_of_coprime_int`: integer-endpoint specialization of `Int.maynard_dense_clusters_of_coprime` for $x \in \mathbb{Z}$ with $2 \le x$.

**Megatheorems (literature results taken as axioms)**

- `maynard_dense_clusters` — Maynard's dense prime clusters theorem [Maynard 2016]

**Main declarations**

- `Int.maynard_dense_clusters_empty_set`, `Int.not_maynard_dense_clusters_of_zero_one_shifts`, `Int.not_maynard_dense_clusters_of_const_form`
- `Int.maynard_dense_clusters`
- `Int.maynard_dense_clusters_int`, `Int.maynard_dense_clusters_of_coprime`, `Int.maynard_dense_clusters_of_coprime_int`

**Literature-linked results**

- *theorem, exact match* — Maynard's dense prime clusters sieve theorem for admissible families of linear forms in well-distributed integer subsets. (1 declaration; Maynard 2016)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.MaynardClusters (Maynard's Dense Prime Clusters Megatheorem and Removal of Admissibility). (6 declarations; Maynard 2016; Maynard 2014)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


### Dyadic Progression Counts, Linear-Form Totients, and Maynard's Well-Distribution Hypothesis

`PaperLib.NumberTheory.PrimeClusters.WellDistributed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PrimeClusters/WellDistributed.lean) · 70 public theorems · 9 definitions · 954 lines

Flags: 1 formalization caveat

This module develops the counting functions over dyadic integer intervals $[x, 2x)$, linear-form Euler totient ratios $\varphi_L(q) = \varphi(q u) / \varphi(u)$, prime-value counts along affine linear forms $L_i(n) = u_i n + v_i$, prime-cluster multiplicity counts, and Maynard's well- distribution predicate (`Int.IsMaynardWellDistributed`) for Bombieri--Vinogradov-type level-of- distribution hypotheses in arithmetic progressions.

**Main declarations**

- `Int.dyadicFinset`, `Int.dyadicCount`, `Int.dyadicModCount`: finite dyadic slice $\mathcal{A} \cap [x, 2x)$, its cardinality $\mathcal{A}[x]$, and its residue-class count $\mathcal{A}[x; q, a]$, together with exact integer specializations, residue-class partition sums, and uniform discrepancy bounds on $\mathbb{Z}$.
- `Nat.linearFormTotient`: the linear-form totient ratio $\varphi_u(q) = \varphi(q u) / \varphi(u)$, with exact divisibility $\varphi(u) \mid \varphi(q u)$, positivity, real-quotient casting, super- multiplicative lower bound $\varphi(q) \le \varphi_u(q)$, and coprime evaluation.
- `Int.linearFormPrimeCount`, `Int.linearFormPrimeModCount`: prime-hit counts $\mathcal{P}_{L, \mathcal{A}}[x]$ and $\mathcal{P}_{L, \mathcal{A}}[x; q, a]$ for an affine linear form $L(n) = u n + v$ taking values in a set $P \subseteq \mathbb{N}$.
- `Int.primeClusterValues`, `Int.primeClusterCount`: distinct prime values in $\{u_0 n + v_0, \dots, u_{k - 1} n + v_{k - 1}\} \cap P$ at $n \in \mathbb{Z}$ and the dyadic cluster count of integers $n \in \mathcal{A} \cap [x, 2x)$ achieving multiplicity at least $m$.
- `Int.IsMaynardWellDistributed`: Maynard's three-part well-distribution predicate for $(\mathcal{A}, \mathcal{P}, \mathcal{L}, B, x, \theta)$ with constant $C_H$, together with constant monotonicity, subfamily restriction, and unconditional verification of the progression conditions (1) and (3) for $\mathcal{A} = \mathbb{Z}$ at $\theta = 1 / 3$ (`Int.univ_dyadicModCount_wellDistributed`).
- `Int.isMaynardWellDistributed_empty`, `Int.one_le_primeClusterCount_of_sum_pos`, `Int.primeClusterCount_zero_one_shifts_eq_zero`, `Int.primeClusterCount_const_form_eq_zero`: base cases under standard Lean axioms and sharpness counterexamples showing the necessity of both admissibility and distinctness of linear forms in prime-cluster lower bounds.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.WellDistributed (Dyadic Progression Counts, Linear-Form Totients, and Maynard's Well-Distribution Hypothesis). (15 declarations; Maynard 2016; Maynard 2014)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.WellDistributed (Dyadic Progression Counts, Linear-Form Totients, and Maynard's Well-Distribution Hypothesis). (15 declarations; Maynard 2016; Maynard 2014)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.WellDistributed (Dyadic Progression Counts, Linear-Form Totients, and Maynard's Well-Distribution Hypothesis). (15 declarations; Maynard 2016; Maynard 2014)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.WellDistributed (Dyadic Progression Counts, Linear-Form Totients, and Maynard's Well-Distribution Hypothesis). (15 declarations; Maynard 2016; Maynard 2014)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PrimeClusters.WellDistributed (Dyadic Progression Counts, Linear-Form Totients, and Maynard's Well-Distribution Hypothesis). (10 declarations; Maynard 2016; Maynard 2014)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2016](https://doi.org/10.1112/s0010437x16007296), *Dense clusters of primes in subsets*; [Maynard 2014](https://doi.org/10.4007/annals.2015.181.1.7), *Small gaps between primes*


