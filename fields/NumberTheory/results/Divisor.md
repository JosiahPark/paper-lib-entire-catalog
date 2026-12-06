# Divisor

Area `PaperLib.NumberTheory.Divisor` of DeepMind's PaperLib: 28 modules, 981 public theorems, 159 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bounded` | 101 | Bounded Divisor Sets, Complementary Symmetry, and Difference-of-Squares Factorizations |
| `CompositeSequence/Basic` | 52 | Composite Integers, Eventually Prime-Free Sequences, and Floor Bridges |
| `CompositeSequence/ExponentialCovering` | 34 | Exponential Covering Systems and Compositeness Certificates |
| `CompositeSequence/GeneralizedFermat` | 18 | Generalized Fermat Numbers, Primover Divisors, and Proth's Theorem |
| `CompositeSequence/ModularPeriod` | 32 | Modular Power Periodicity, Quotient Certificates, and Composite Floor Quotients |
| `CompositeSequence/SierpinskiRiesel` | 21 | Sierpiński, Riesel, and Brier Numbers |
| `DirichletHyperbolaShiu/DavenportAbundantDensity` | 46 | Davenport's Theorem for Abundant and $k$-Free Abundant Integers: Analytic Preliminaries |
| `DirichletHyperbolaShiu/DavenportNaturalDensity` | 26 | Davenport's Natural-Density Theorems for Abundant and $k$-Free Abundant Integers |
| `DirichletHyperbolaShiu/DirichletHyperbolaHooley` | 33 | Dirichlet's Hyperbola Method, Hooley Divisor Concentration, and Squarefree Density |
| `DirichletWirsingDivisorK/PiltzDivisorMoments` | 33 | Piltz Divisor Hyperbola Asymptotics, Ramanujan's Fourth Moment, Wigert Order, and SHC/CA Numbers |
| `NumericalSemigroup/DeepGenusBound` | 5 | Exponential Tail Bound for Numerical Semigroups Above Three Multiplicities |
| `NumericalSemigroup/DepthThreeCount` | 8 | Enumeration of Depth-Three Semigroups and Zhai's Asymptotic Genus Theorem |
| `NumericalSemigroup/EffectivityDist` | 6 | O'Dorney's Asymptotic Effectivity Distribution Theorem |
| `NumericalSemigroup/EffectivityStep` | 8 | Semigroup-Tree Effectivity Excess and Exponential Bad-Fiber Bounds |
| `NumericalSemigroup/KunzChainBound` | 5 | Transfer-Matrix Chain Bounds for Kunz Reflection Pairs |
| `NumericalSemigroup/KunzCoordinate` | 13 | Kunz Coordinates and Exponential Tail Bounds Above Five Multiplicities |
| `NumericalSemigroup/ZhaoSummability` | 9 | Summability of Zhao's Depth-Three Golden-Ratio Weight Series |
| `ProgressionLcm/Basic` | 52 | Least Common Multiples of Arithmetic Progressions and Farhi's Lower Bound |
| `ProgressionLcm/BatemanAsymptotic` | 11 | Dirichlet's Theorem in Chebyshev Form and the Bateman–Kalb–Stenger Asymptotic |
| `RamanujanSumDivisorBounds/KluyverDirichletDivisors` | 24 | Ramanujan Sums, Kluyver–Hölder Evaluations, Dirichlet's Hyperbola Method, and Divisor Bounds |
| `SquarefreeCore` | 46 | Canonical Square-Free Decompositions and Partitions of Real Square Roots |
| `StrongDivisibility/Basic` | 44 | Strong Divisibility Sequences, Rank of Apparition, and Generalized Binomial Coefficients |
| `StrongDivisibility/RowlandMatrix` | 40 | Rowland's Digit Matrices and $p$-Adic Valuation Generating Polynomials |
| `Supernatural/AsymptoticEquiv` | 93 | Asymptotic Equivalence and Baer–Steinitz Types of Supernatural Numbers |
| `UnitaryDivisorRegulatorInterop/UnitaryMobiusBridge` | 104 | Unitary Divisor Poset, Unitary Möbius Convolution Algebra, and `2^{ω(n)}` 2-Torsion Bridges |
| `WeightedGcd/Basic` | 51 | Weighted Greatest Common Divisors |
| `WeightedGcd/Reduction` | 55 | Recursive, Euclidean, and Suffix-GCD Reductions for Weighted GCDs |
| `WigertBound` | 11 | Explicit Multiplicative and Wigert Upper Bounds on the Divisor Function |

### Bounded Divisor Sets, Complementary Symmetry, and Difference-of-Squares Factorizations

`PaperLib.NumberTheory.Divisor.Bounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/Bounded.lean) · 101 public theorems · 8 definitions · 944 lines

This module develops the theory of bounded divisor sets of natural numbers, the truncated divisor-counting function $d_{\le i}(k)$, the complementary divisor involution $d \mapsto k / d$, balanced divisors $\min(d, k / d) > i$, strictly increasing divisor pairs $d < n / d$, and positive difference-of-squares representations $b^2 = a^2 + n$.

**Main declarations**

- `Nat.divisorsLe`, `Nat.countDivisorsLe`: positive divisors of $k$ at most $i$ and $d_{\le i}(k)$, with membership, monotonicity, saturation, step recursion, and `countDivisorsLe_five_fifteen`.
- `Nat.divisorsCompLe`, `Nat.divisorsBothGt`: complementary-bounded divisors $k / d \le i$ and central balanced divisors $\min(d, k / d) > i$, with involution identities `Nat.image_div_divisorsLe` and `Nat.card_divisorsCompLe_eq_countDivisorsLe`.
- `Nat.disjoint_divisorsLe_divisorsCompLe`, `Nat.divisors_eq_union_of_sq_lt`, `Nat.two_mul_countDivisorsLe_le_card_divisors`, `Nat.card_divisorsBothGt_eq`, `Nat.card_divisorsBothGt_cast_int`, `Nat.card_divisorsBothGt_cast_rat`, `Nat.not_card_divisorsBothGt_cast_int_two_four`: three-way divisor partition for $i^2 < k$, guarded signed/rational formulas, and sharpness at $i = 2, k = 4$.
- `Nat.divisorsLt`, `Nat.card_divisors_eq_two_mul_card_divisorsLt_add`, `Nat.two_mul_card_divisorsLt_eq_card_divisors`, `Nat.card_divisors_eq_two_pow_card_primeFactors`, `Nat.card_divisorsLt_eq_two_pow_pred`, `Nat.even_card_divisorsLt_of_squarefree_of_even`: strictly increasing divisor pairs $d < n / d$, square-parity criteria, and squarefree formulas.
- `Nat.diffSqPairs`, `Nat.diffSqPairsEquiv`, `Nat.diffSqPairsFstEquiv`, `Nat.card_diffSqPairs`, `Nat.card_diffSqPairs_of_squarefree_of_even`, `Nat.card_diffSqPairs_of_odd`, `Nat.card_diffSqPairs_of_squarefree_of_odd`, `Nat.sum_card_divisorsBothGt_shifted_sq`, `Nat.even_card_divisorsLt_add_card_diffSqPairs`, `Nat.even_card_divisorsLt_add_sum_card_divisorsBothGt`: positive difference-of-squares pairs $b^2 = a^2 + n$ ($0 < a < b$), same-parity and first-coordinate bijections, shifted-square balanced-divisor summation, and squarefree parity corollaries for $n \ge 3$.

**Sources**: [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*


### Composite Integers, Eventually Prime-Free Sequences, and Floor Bridges

`PaperLib.NumberTheory.Divisor.CompositeSequence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/CompositeSequence/Basic.lean) · 52 public theorems · 3 definitions · 482 lines

This module provides reusable, domain-agnostic infrastructure for composite natural numbers and integers, eventually prime-free integer sequences, polymorphic ordered-field floor bridges to Euclidean division, and elementary factorial divisibility and growth bounds.

**Main declarations**

- `PaperLib.Nat.IsComposite`, `PaperLib.Nat.isComposite_iff`, `PaperLib.Nat.instDecidableIsComposite`, `PaperLib.Nat.IsComposite.one_lt`, `PaperLib.Nat.IsComposite.not_prime`, `PaperLib.Nat.IsComposite.ne_zero`, `PaperLib.Nat.IsComposite.ne_one`, `PaperLib.Nat.IsComposite.pos`, `PaperLib.Nat.IsComposite.four_le`, `PaperLib.Nat.isComposite_iff_exists_mul`, `PaperLib.Nat.isComposite_of_dvd_of_lt`, `PaperLib.Nat.isComposite_of_mul`, `PaperLib.Nat.isComposite_of_prime_dvd_of_lt`, `PaperLib.Nat.isComposite_div_of_dvd_mul_of_lt`, and explicit positive/negative witnesses (`0`, `1`, `2`, `3`, `4`, `6`, `9`).
- `PaperLib.Int.IsComposite`, `PaperLib.Int.isComposite_iff`, `PaperLib.Int.IsComposite.one_lt`, `PaperLib.Int.IsComposite.not_prime`, `PaperLib.Int.IsComposite.pos`, `PaperLib.Int.IsComposite.four_le`, `PaperLib.Int.isComposite_natCast_iff`, `PaperLib.Int.isComposite_iff_exists_mul`, `PaperLib.Int.isComposite_of_dvd_of_lt`, `PaperLib.Int.isComposite_of_mul`, `PaperLib.Int.isComposite_of_natPrime_dvd_of_lt`, and explicit witnesses (`-2`, `0`, `1`, `2`, `3`, `4`).
- `PaperLib.Nat.IsEventuallyPrimeFree`, `PaperLib.Nat.isEventuallyPrimeFree_iff`, `PaperLib.Nat.isEventuallyPrimeFree_iff_forall_ge`, `PaperLib.Nat.isEventuallyPrimeFree_iff_eventually`, `PaperLib.Nat.IsEventuallyPrimeFree.finite_prime`, `PaperLib.Nat.IsEventuallyPrimeFree.finite_prime_pos`, `PaperLib.Nat.isEventuallyPrimeFree_of_finite_prime_of_eventually_one_lt`, `PaperLib.Nat.isEventuallyPrimeFree_pow_div_iff_finite_prime`, and positive/negative witnesses.
- `PaperLib.Nat.floor_pow_div_eq_div`, `PaperLib.Int.floor_div_eq_ediv`: polymorphic ordered-semifield and ordered-field floor bridges connecting `⌊(n : K) ^ t / d⌋₊` and `⌊(a : K) / b⌋` to exact Euclidean division in `ℕ` and `ℤ`.
- `PaperLib.Int.emod_dvd_factorial_pred`, `PaperLib.Nat.lt_factorial_pred`, `PaperLib.Nat.sq_le_factorial_pred`: factorial divisibility and growth bounds for `(p - 1)!`.

**Literature-linked results**

- *theorem, exact match* — Theorems, asymptotic bounds, and structural characterizations proved in `PaperLib.NumberTheory.Divisor.CompositeSequence.Basic` covering purely composite integer sequences, proper-divisor certificates, algebraic difference-of-powers factorizations, and finite covering congruences. (52 declarations; Sierpiński 1960; Filaseta, Finch & Kozek 2008; Schinzel 1967)

**Sources**: [Crandall & Pomerance 2005](https://doi.org/10.1007/0-387-28979-8), *Prime Numbers*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Riesel 1994](https://doi.org/10.1007/978-1-4612-0251-6), *Prime Numbers and Computer Methods for Factorization*; [Sierpiński 1960](https://doi.org/10.5169/seals-20713), *Sur un problème concernant les nombres*; [Filaseta, Finch & Kozek 2008](https://doi.org/10.1016/j.jnt.2008.02.004), *On powers associated with Sierpiński numbers, Riesel numbers and Polignac's conjecture*; [Schinzel 1967](https://doi.org/10.4064/aa-13-1-91-101), *Reducibility of polynomials and covering systems of congruences*


### Exponential Covering Systems and Compositeness Certificates

`PaperLib.NumberTheory.Divisor.CompositeSequence.ExponentialCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/CompositeSequence/ExponentialCovering.lean) · 34 public theorems · 4 definitions · 732 lines

This module bridges finite covering systems on `Fin M` to global covering systems of `ℤ`, develops the core divisibility lemma for arithmetic progressions of exponential sequences `(A * m + B) * b ^ k + c`, provides a kernel-fast decidable exponential covering table checker `PaperLib.Nat.checkExpCoverTable` pairing congruence classes with `Nat.PocklingtonCert` primality certificates and `PaperLib.Nat.fastPowMod` modular arithmetic, and proves soundness theorems yielding compositeness in `ℤ` and `ℕ` as well as direct bridges to `PaperLib.Nat.IsSierpinskiNumber` and `PaperLib.Nat.IsRieselNumber`.

**Main declarations**

- `PaperLib.Int.CongruenceClass.coversAllInt_of_coversAllFin`, `PaperLib.Int.CongruenceClass.coversAllInt_iff_coversAllFin`, `PaperLib.Int.CongruenceClass.isCoveringSystem_of_coversAllFin`: finite-to-global covering system bridges when `0 < M` and every modulus divides `M`.
- `PaperLib.Int.CongruenceClass.checkCoversLinear`, `PaperLib.Int.CongruenceClass.checkCoversRange`, `PaperLib.Int.CongruenceClass.checkCoversAllFin`, `PaperLib.Int.CongruenceClass.checkCoversAllFin_eq_true_iff`, `PaperLib.Int.CongruenceClass.coversAllFin_of_checkCoversAllFin`, `PaperLib.Int.CongruenceClass.coversAllInt_of_checkCoversAllFin`, `PaperLib.Int.CongruenceClass.isCoveringSystem_of_checkCoversAllFin`: kernel-fast boolean checker for `CoversAllFin S M` and its soundness theorems.
- `PaperLib.Int.dvd_mul_pow_add_of_modEq`: fundamental covering divisibility criterion showing `(p : ℤ) ∣ (A * m + B) * (b : ℤ) ^ k + c` from `b ^ modb ≡ 1 [MOD p]`, `(p : ℤ) ∣ β * (b : ℤ) ^ a + c`, `(p : ℤ) ∣ A`, `(p : ℤ) ∣ B - β`, and `k ≡ a [ZMOD modb]`.
- `PaperLib.Nat.checkExpCoverTable`, `PaperLib.Nat.checkExpCoverTable_nil`, `PaperLib.Nat.isCoveringSystem_of_checkExpCoverTable`: decidable checker for exponential covering tables `(a, modb, p, β, cert)` using `PaperLib.Nat.fastPowMod` and `Nat.checkPocklingtonCert`.
- `PaperLib.Int.dvd_of_checkExpCoverTable`, `PaperLib.Nat.dvd_of_checkExpCoverTable`, `PaperLib.Int.isComposite_of_checkExpCoverTable`, `PaperLib.Int.isComposite_of_checkExpCoverTable_entry_lt`, `PaperLib.Nat.isComposite_add_of_checkExpCoverTable`, `PaperLib.Nat.isComposite_add_of_checkExpCoverTable_entry_lt`, `PaperLib.Nat.isComposite_sub_one_of_checkExpCoverTable`, `PaperLib.Nat.isComposite_sub_one_of_checkExpCoverTable_entry_lt`, `PaperLib.Nat.isSierpinskiNumber_of_checkExpCoverTable`, `PaperLib.Nat.isSierpinskiNumber_of_checkExpCoverTable_entry_lt`, `PaperLib.Nat.isRieselNumber_of_checkExpCoverTable`, `PaperLib.Nat.isRieselNumber_of_checkExpCoverTable_entry_lt`: soundness theorems for prime divisibility, compositeness in `ℤ` and `ℕ`, and Sierpiński / Riesel numbers.
- Positive and negative witnesses including `PaperLib.Nat.isSierpinskiNumber_78557` and sharpness counterexamples (`PaperLib.Nat.expCover_value_eq_prime_sharp`, `PaperLib.Nat.expCover_missing_class_sharp`).

**Literature-linked results**

- *theorem, exact match* — Theorems, asymptotic bounds, and structural characterizations proved in `PaperLib.NumberTheory.Divisor.CompositeSequence.ExponentialCovering` covering finite covering systems of congruences, multiplicative-order periodic prime-divisor certificates, and purely composite exponential progressions k * b^n + c. (34 declarations; Schinzel 1967; Znám 1969; Choi 1971; Filaseta, Finch & Kozek 2008)

**Sources**: [Crandall & Pomerance 2005](https://doi.org/10.1007/0-387-28979-8), *Prime Numbers*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Schinzel 1967](https://doi.org/10.4064/aa-13-1-91-101), *Reducibility of polynomials and covering systems of congruences*; [Znám 1969](https://doi.org/10.1007/bf01350740), *On exactly covering systems of arithmetic sequences*; [Choi 1971](https://doi.org/10.1090/s0025-5718-1971-0297692-7), *Covering the Set of Integers by Congruence Classes of Distinct Moduli*; [Filaseta, Finch & Kozek 2008](https://doi.org/10.1016/j.jnt.2008.02.004), *On powers associated with Sierpiński numbers, Riesel numbers and Polignac's conjecture*


### Generalized Fermat Numbers, Primover Divisors, and Proth's Theorem

`PaperLib.NumberTheory.Divisor.CompositeSequence.GeneralizedFermat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/CompositeSequence/GeneralizedFermat.lean) · 18 public theorems · 1 definitions · 347 lines

This module develops basic arithmetic, divisor multiplicative-order rigidity, and primover properties of generalized Fermat numbers $F_n(a) = a^{2^n} + 1$, together with Proth's primality theorem for integers of the form $P = k 2^n + 1$ with $k$ odd and $k < 2^n$:

1. **Generalized Fermat numbers (`PaperLib.Nat.genFermatNumber`)**: $F_n(a) = a^{2^n} + 1$, specializing at $a = 2$ to `Nat.fermatNumber n`, with recurrence $F_{n+1}(a) = (F_n(a) - 1)^2 + 1$, parity, and strict monotonicity for $a > 1$.
2. **Divisor order rigidity & primover criterion**: every divisor $d > 2$ of $F_n(a)$ is coprime to $a$ and has multiplicative order $\mathrm{ord}_d(a) = 2^{n+1}$; consequently every odd divisor $d > 1$ of $F_n(a)$ is primover to base $a$ and satisfies $2^{n+1} \mid d - 1$.
3. **Proth's theorem (`PaperLib.Nat.proth_primality`, `PaperLib.Nat.proth_primality_iff`)**: if $P = k 2^n + 1$ with $k$ odd and $k < 2^n$, then $a^{(P - 1) / 2} \equiv -1 \pmod{P}$ for some $a$ implies $P$ is prime (and is equivalent to $P$ being prime whenever $\left(\frac{a}{P}\right) = -1$), with concrete witnesses (`13`, `41`) and a sharpness counterexample (`91 = 45 * 2^1 + 1` with base `10`).

**Main declarations**

- `PaperLib.Nat.genFermatNumber`, `PaperLib.Nat.genFermatNumber_zero`, `PaperLib.Nat.genFermatNumber_two_eq`, `PaperLib.Nat.one_le_genFermatNumber`, `PaperLib.Nat.two_le_genFermatNumber`, `PaperLib.Nat.genFermatNumber_pos`, `PaperLib.Nat.genFermatNumber_ne_zero`, `PaperLib.Nat.genFermatNumber_ne_one`, `PaperLib.Nat.genFermatNumber_succ`, `PaperLib.Nat.odd_genFermatNumber_of_even`, `PaperLib.Nat.even_genFermatNumber_of_odd`, `PaperLib.Nat.genFermatNumber_strictMono`, `PaperLib.Nat.genFermatNumber_mono`.
- `PaperLib.Nat.orderOf_zmod_eq_of_dvd_genFermatNumber`, `PaperLib.Nat.isPrimover_of_dvd_genFermatNumber`, `PaperLib.Nat.dvd_sub_one_of_dvd_genFermatNumber`.
- `PaperLib.Nat.proth_primality`, `PaperLib.Nat.proth_primality_iff`, `PaperLib.Nat.not_prime_91_proth_sharpness`.

**Literature-linked results**

- *theorem, exact match* — Theorems, asymptotic bounds, and structural characterizations proved in `PaperLib.NumberTheory.Divisor.CompositeSequence.GeneralizedFermat` covering pairwise coprimality of generalized Fermat numbers b^(2^n) + 1, elite primes, and purely composite generalized Fermat multiplier sequences. (18 declarations; Dubner & Keller 1995; Sierpiński 1960; Filaseta, Finch & Kozek 2008)

**Sources**: [Riesel 1994](https://doi.org/10.1007/978-1-4612-0251-6), *Prime Numbers and Computer Methods for Factorization*; [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Crandall & Pomerance 2005](https://doi.org/10.1007/0-387-28979-8), *Prime Numbers*; [Dubner & Keller 1995](https://doi.org/10.1090/s0025-5718-1995-1270618-1), *Factors of Generalized Fermat Numbers*; [Sierpiński 1960](https://doi.org/10.5169/seals-20713), *Sur un problème concernant les nombres*; [Filaseta, Finch & Kozek 2008](https://doi.org/10.1016/j.jnt.2008.02.004), *On powers associated with Sierpiński numbers, Riesel numbers and Polignac's conjecture*


### Modular Power Periodicity, Quotient Certificates, and Composite Floor Quotients

`PaperLib.NumberTheory.Divisor.CompositeSequence.ModularPeriod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/CompositeSequence/ModularPeriod.lean) · 32 public theorems · 12 definitions · 770 lines

This module develops reusable machinery for modular power periodicity (`PaperLib.Nat.HasPowModPeriod`), fast fuel-bounded binary modular exponentiation (`PaperLib.Nat.fastPowMod`) with exact quotient-modulus reduction, binomial-coefficient periodicity criteria (`PaperLib.Nat.checkPowModPeriod`), exponent-divisibility inheritance for floor-quotient sequences (`PaperLib.Nat.IsEventuallyPrimeFree.of_pow_div_dvd`), bounded power-remainder compositeness criteria (`PaperLib.Nat.isComposite_pow_div_of_modEq_pow_dvd`), and certified finite residue-class reduction (`PaperLib.Nat.isEventuallyPrimeFree_pow_div_of_cert`).

**Main declarations**

- `PaperLib.Nat.HasPowModPeriod`, `PaperLib.Nat.hasPowModPeriod_iff`, `PaperLib.Nat.HasPowModPeriod.pos`, `PaperLib.Nat.HasPowModPeriod.add_period`, `PaperLib.Nat.HasPowModPeriod.add_mul_period`, `PaperLib.Nat.HasPowModPeriod.pow_mod_eq_mod`, `PaperLib.Nat.hasPowModPeriod_self`, `PaperLib.Nat.hasPowModPeriod_of_dvd_right`, `PaperLib.Nat.hasPowModPeriod_of_dvd_period`, `PaperLib.Nat.hasPowModPeriod_of_dvd_choose`, `PaperLib.Nat.HasPowModPeriod.pow_div_mod_eq`, `PaperLib.Nat.HasPowModPeriod.dvd_pow_div_iff`, and witnesses.
- `PaperLib.Nat.fastPowMod`, `PaperLib.Nat.fastPowMod_eq_pow_mod`, `PaperLib.Nat.pow_div_mod_eq_fastPowMod_div`, `PaperLib.Nat.checkPowModPeriod`, `PaperLib.Nat.hasPowModPeriod_of_checkPowModPeriod`: structurally recursive binary modular exponentiation and decidable binomial periodicity certification.
- `PaperLib.Nat.sub_mul_sum_geom_eq_sub_pow`, `PaperLib.Nat.isComposite_pow_div_of_modEq_pow`, `PaperLib.Nat.isComposite_pow_div_of_modEq_pow_dvd`, `PaperLib.Nat.isComposite_pow_div_of_sq_mod`, `PaperLib.Nat.isComposite_pow_div_of_cube_mod`, `PaperLib.Nat.isComposite_pow_div_of_dvd_mod`, `PaperLib.Int.isComposite_pow_ediv_of_modEq_pow`: difference-of-powers floor-quotient identities and compositeness criteria in `ℕ` and `ℤ`.
- `PaperLib.Nat.IsEventuallyPrimeFree.of_pow_div_dvd`, `PaperLib.Nat.finite_prime_pow_div_of_dvd`: exponent-divisibility inheritance for `n ↦ n ^ t / d`.
- `PaperLib.Nat.isqrt`, `PaperLib.Nat.isSquareBool`, `PaperLib.Nat.isSquareBool_eq_true_iff`, `PaperLib.Nat.cbrt`, `PaperLib.Nat.isCubeBool`, `PaperLib.Nat.isCubeBool_eq_true_iff`, `PaperLib.Nat.checkPowDivResidue`, `PaperLib.Nat.checkPowDivRange`, `PaperLib.Nat.checkPowDivRange_spec`, `PaperLib.Nat.isEventuallyPrimeFree_pow_div_of_all_residues`, `PaperLib.Nat.isEventuallyPrimeFree_pow_div_of_cert`: fast certified residue-class reduction with concrete test witnesses `(t, d) = (6, 56)` and `(18, 252)`.

**Literature-linked results**

- *theorem, close match* — Theorems, asymptotic bounds, and structural characterizations proved in `PaperLib.NumberTheory.Divisor.CompositeSequence.ModularPeriod` covering binary modular exponentiation, integer square and cube roots, algebraic power factorizations, and modular-period compositeness certificates. (32 declarations; Filaseta, Finch & Kozek 2008; Schinzel 1967; Choi 1971)

**Sources**: [Crandall & Pomerance 2005](https://doi.org/10.1007/0-387-28979-8), *Prime Numbers*; [Riesel 1994](https://doi.org/10.1007/978-1-4612-0251-6), *Prime Numbers and Computer Methods for Factorization*; [Filaseta, Finch & Kozek 2008](https://doi.org/10.1016/j.jnt.2008.02.004), *On powers associated with Sierpiński numbers, Riesel numbers and Polignac's conjecture*; [Schinzel 1967](https://doi.org/10.4064/aa-13-1-91-101), *Reducibility of polynomials and covering systems of congruences*; [Choi 1971](https://doi.org/10.1090/s0025-5718-1971-0297692-7), *Covering the Set of Integers by Congruence Classes of Distinct Moduli*


### Sierpiński, Riesel, and Brier Numbers

`PaperLib.NumberTheory.Divisor.CompositeSequence.SierpinskiRiesel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/CompositeSequence/SierpinskiRiesel.lean) · 21 public theorems · 3 definitions · 192 lines

This module defines Sierpiński, Riesel, and Brier numbers via `PaperLib.Nat.IsComposite`, establishes their basic structural properties (oddness, positivity, non-truncation of `k * 2 ^ n - 1`, bridges to `PaperLib.Nat.IsEventuallyPrimeFree`, and `ℤ`-compositeness characterizations), and records elementary negative witnesses at `k = 3`.

**Main declarations**

- `PaperLib.Nat.IsSierpinskiNumber`, `PaperLib.Nat.isSierpinskiNumber_iff`, `PaperLib.Nat.IsSierpinskiNumber.odd`, `PaperLib.Nat.IsSierpinskiNumber.pos`, `PaperLib.Nat.IsSierpinskiNumber.isComposite`, `PaperLib.Nat.IsSierpinskiNumber.isEventuallyPrimeFree`, `PaperLib.Nat.isSierpinskiNumber_iff_int`: odd integers `k` for which `k * 2 ^ n + 1` is composite for every `n : ℕ`.
- `PaperLib.Nat.IsRieselNumber`, `PaperLib.Nat.isRieselNumber_iff`, `PaperLib.Nat.IsRieselNumber.odd`, `PaperLib.Nat.IsRieselNumber.pos`, `PaperLib.Nat.IsRieselNumber.one_le_mul_two_pow`, `PaperLib.Nat.IsRieselNumber.isComposite`, `PaperLib.Nat.IsRieselNumber.isEventuallyPrimeFree`, `PaperLib.Nat.isRieselNumber_iff_int`: odd integers `k` for which `k * 2 ^ n - 1` is composite for every `n : ℕ`.
- `PaperLib.Nat.IsBrierNumber`, `PaperLib.Nat.isBrierNumber_iff`, `PaperLib.Nat.IsBrierNumber.isSierpinskiNumber`, `PaperLib.Nat.IsBrierNumber.isRieselNumber`, `PaperLib.Nat.IsBrierNumber.odd`, `PaperLib.Nat.IsBrierNumber.pos`: integers that are simultaneously Sierpiński and Riesel numbers.
- `PaperLib.Nat.not_isSierpinskiNumber_three`, `PaperLib.Nat.not_isRieselNumber_three`, `PaperLib.Nat.not_isBrierNumber_three`: concrete negative witnesses at `k = 3`.

**Literature-linked results**

- *theorem, exact match* — Theorems, asymptotic bounds, and structural characterizations proved in `PaperLib.NumberTheory.Divisor.CompositeSequence.SierpinskiRiesel` covering Sierpinski numbers k * 2^n + 1, Riesel numbers k * 2^n - 1, and Brier simultaneous Sierpinski-Riesel multipliers. (21 declarations; Sierpiński 1960; Filaseta, Finch & Kozek 2008; Choi 1971)

**Sources**: [Ribenboim 1996](https://doi.org/10.1007/978-1-4612-0759-7), *The New Book of Prime Number Records*; [Riesel 1994](https://doi.org/10.1007/978-1-4612-0251-6), *Prime Numbers and Computer Methods for Factorization*; [Crandall & Pomerance 2005](https://doi.org/10.1007/0-387-28979-8), *Prime Numbers*; [Sierpiński 1960](https://doi.org/10.5169/seals-20713), *Sur un problème concernant les nombres*; [Filaseta, Finch & Kozek 2008](https://doi.org/10.1016/j.jnt.2008.02.004), *On powers associated with Sierpiński numbers, Riesel numbers and Polignac's conjecture*; [Choi 1971](https://doi.org/10.1090/s0025-5718-1971-0297692-7), *Covering the Set of Integers by Congruence Classes of Distinct Moduli*


### Davenport's Theorem for Abundant and $k$-Free Abundant Integers: Analytic Preliminaries

`PaperLib.NumberTheory.Divisor.DirichletHyperbolaShiu.DavenportAbundantDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/DirichletHyperbolaShiu/DavenportAbundantDensity.lean) · 46 public theorems · 5 definitions · 1,227 lines

This module develops the finite prime-power truncation and CRT concentration machinery for Harold Davenport's theorem (1933) on the natural asymptotic density distribution of the abundancy index $I(n) = \sigma_1(n) / n$, both unrestricted and restricted to $k$-free integers ($k \ge 2$), using standard Lean axioms (with the natural-density and witness corollaries developed downstream in `DavenportNaturalDensity`):

1. **Truncated prime-factor models and Parseval mean-square identity**: finite prime-power truncations `cappedAbundancy` over `Nat.primesLE`, periodic distribution functions `truncAbundantDensity` and `truncKFreeAbundantDensity`, limiting distributions `abundantDistribution` and `kFreeAbundantDistribution`, and the exact Parseval mean-square identity `finiteCharFun_parseval_meanSquare` on $[-T, T]$.
2. **Odd-prime product injectivity and CRT concentration**: injectivity of $S \mapsto \prod_{p \in S} (1 + 1/p)$ over finite sets of odd primes (`oddPrime_prod_abundancy_injective`), quantitative Chinese Remainder concentration bounds over prime-interval tails (`exists_crt_cutoff`, `truncKFreeAbundantDensity_sub_lt`), and continuity of `abundantDistribution`.

**Main declarations**

- `cappedAbundancy`, `cappedAbundancy_le_abundancyIndex`, `cappedAbundancy_mono_left`, `cappedAbundancy_mono_right`: $(y, A)$-truncated abundancy index over `Nat.primesLE y`.
- `truncAbundantDensity`, `truncKFreeAbundantDensity`, `hasNaturalDensity_truncAbundant`, `hasNaturalDensity_truncKFreeAbundant`: periodic truncated abundancy tail probabilities and their natural densities.
- `abundantDistribution`, `kFreeAbundantDistribution`: Davenport's limiting abundancy distribution $D(t)$ and $k$-free distribution $D_k(t)$.
- `finiteCharFun_parseval_meanSquare`: exact Parseval mean-square identity on $[-T, T]$ for finite exponential sums.
- `oddPrime_prod_abundancy_injective`, `exists_crt_cutoff`, `truncKFreeAbundantDensity_sub_lt`, `continuous_abundantDistribution`: injectivity of odd-prime abundancy products, quantitative CRT cutoff and concentration bounds, and continuity of `abundantDistribution`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*; [Behrend 1933](https://openalex.org/W2597972135), *Über numeri abundantes*; [Erdős 1934](https://doi.org/10.1112/jlms/s1-9.4.278), *On the Density of the Abundant Numbers*


### Davenport's Natural-Density Theorems for Abundant and $k$-Free Abundant Integers

`PaperLib.NumberTheory.Divisor.DirichletHyperbolaShiu.DavenportNaturalDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/DirichletHyperbolaShiu/DavenportNaturalDensity.lean) · 26 public theorems · 0 definitions · 798 lines

Completes Harold Davenport's (1933) natural asymptotic density theorems for the abundancy index $I(n) = \sigma_1(n) / n$ on top of `DavenportAbundantDensity`:

1. Divisor-tail decomposition and Markov $L^1$ bound `sum_Icc_abundancyIndex_sub_cappedAbundancy_le`.
2. Cauchy convergence (`tendsto_truncKFreeAbundantDensity`) and continuity (`continuous_kFreeAbundantDistribution`) of `kFreeAbundantDistribution k` ($k \ge 2$).
3. Natural densities (`hasNaturalDensity_abundancyIndex_ge`, `hasNaturalDensity_abundant`, `hasNaturalDensity_nat_abundant`, `hasNaturalDensity_perfect_zero`, `hasNaturalDensity_kFree_abundancyIndex_ge`, `hasNaturalDensity_kFreeAbundant`) and bounds $1/12 \le D(2) \le \pi^2/6 - 1$ and $1/300 \le D_k(2) \le 1/\mathrm{Re}\,\zeta(k) < 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`sum_Icc_abundancyIndex_sub_cappedAbundancy_le`, `tendsto_truncKFreeAbundantDensity`, `kFreeAbundantDistribution_nonneg`, `kFreeAbundantDistribution_le_one`, `kFreeAbundantDistribution_antitone`, `continuous_kFreeAbundantDistribution`, `hasNaturalDensity_abundancyIndex_ge`, `hasNaturalDensity_abundancyIndex_gt`, `hasNaturalDensity_abundancyIndex_eq`, `hasNaturalDensity_abundant`, `hasNaturalDensity_nat_abundant`, `hasNaturalDensity_perfect_zero`, `hasNaturalDensity_perfect`, `hasNaturalDensity_kFree_abundancyIndex_ge`, `hasNaturalDensity_kFree_abundancyIndex_gt`, `hasNaturalDensity_kFree_abundancyIndex_eq`, `hasNaturalDensity_kFreeAbundant`, `hasNaturalDensity_kFree_nat_abundant`, `one_div_twelve_le_abundantDistribution_two`, `abundantDistribution_two_le_piSqOverSix_sub_one`, `abundantDistribution_two_pos`, `abundantDistribution_two_lt_one`, `one_div_threeHundred_le_kFreeAbundantDistribution_two`, `kFreeAbundantDistribution_le_inv_zeta`, `kFreeAbundantDistribution_two_pos`, `kFreeAbundantDistribution_two_lt_one`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Behrend 1933](https://openalex.org/W2597972135), *Über numeri abundantes*; [Erdős 1934](https://doi.org/10.1112/jlms/s1-9.4.278), *On the Density of the Abundant Numbers*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*


### Dirichlet's Hyperbola Method, Hooley Divisor Concentration, and Squarefree Density

`PaperLib.NumberTheory.Divisor.DirichletHyperbolaShiu.DirichletHyperbolaHooley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/DirichletHyperbolaShiu/DirichletHyperbolaHooley.lean) · 33 public theorems · 2 definitions · 817 lines

This module develops quantitative divisor-summatory asymptotics, Hooley-style dyadic divisor concentration bounds, and natural asymptotic densities for squarefree and $k$-free integers using standard Lean axioms:

1. **Dirichlet's two-term divisor summatory asymptotic**: uniform $6\sqrt{x}$ error bound around $x \log x + (2\gamma - 1)x$.
2. **Summatory $\sigma_1$, abundancy average, and Hooley divisor concentration**: $\pi^2 x^2 / 12$ asymptotic for $\sum_{n \le x} \sigma_1(n)$, sharp $O(\log x)$ error bound around $(\pi^2 / 6) x$ for $\sum_{n \le x} I(n)$, and Hooley's dyadic divisor concentration function $\Delta(n) = \sup_{y > 0} \#\{d \mid n : y < d \le 2y\}$ satisfying $\sum_{1 \le n \le \lfloor x \rfloor} \Delta(n)^2 \le 4 x (1 + \log x)^2$, together with exact evaluations $\Delta(6) = 2$, $\Delta(12) = 2$, and $\Delta(60) = 3$.
3. **Natural density, squarefree density $6 / \pi^2$, and $k$-free density $1 / \zeta(k)$**: general `HasNaturalDensity` API, periodic and scaling invariance, explicit $3\sqrt{x}$ error bound for squarefree counts, asymptotic densities for `Squarefree` and `Nat.IsKFree k` ($k \ge 2$), and the concrete witness `hasNaturalDensity_even`.

**Main declarations**

- `dirichletHyperbola_divisorSummatory_twoEuler`: Dirichlet's $6\sqrt{x}$ remainder bound for $\sum_{1 \le n \le \lfloor x \rfloor} \sigma_0(n)$.
- `summatorySigma_piSqOverTwelve_error`, `summatoryAbundancy_piSqOverSix_error`, `isBigO_summatoryAbundancy_piSqOverSix`: explicit mean-value remainder bounds and $O(\log x + 1)$ asymptotic for $\sigma_1$ and $I(n) = \sigma_1(n) / n$.
- `hooleyDelta`, `card_filter_Ioc_divisors_le_hooleyDelta`, `hooleyDelta_mul_le_mul_sigma_zero`, `hooleyDivisorConcentration`, `isBigO_hooleyDivisorConcentration`: Hooley's dyadic divisor concentration function $\Delta(n)$ and quadratic mean bound $4x(1 + \log x)^2$.
- `HasNaturalDensity`, `hasNaturalDensity_periodic`, `hasNaturalDensity_image_mul`, `hasNaturalDensity_even`: natural asymptotic density predicate and structural API.
- `squarefreeDensity_sixOverPiSq_mobius`, `hasAsymptoticDensity_kFree`, `hasAsymptoticDensity_squarefree`: quantitative squarefree remainder $3\sqrt{x}$ and natural densities $1 / \mathrm{Re}\,\zeta(k)$ and $6 / \pi^2$.

**Sources**: [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hooley 1979](https://doi.org/10.1112/plms/s3-38.1.115), *On a new technique and its applications to the theory of numbers*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Piltz Divisor Hyperbola Asymptotics, Ramanujan's Fourth Moment, Wigert Order, and SHC/CA Numbers

`PaperLib.NumberTheory.Divisor.DirichletWirsingDivisorK.PiltzDivisorMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/DirichletWirsingDivisorK/PiltzDivisorMoments.lean) · 33 public theorems · 12 definitions · 1,477 lines

Develops four multiplicative number theory results under standard Lean axioms:

1. **Dirichlet's hyperbola asymptotic**: explicit $O(\sqrt{x})$ bound, `IsBigO` form, and the link between `ArithmeticFunction.divisorError` and `Nat.sum_Icc_card_divisors_hyperbola`.
2. **Inductive Piltz $k$-fold divisor asymptotic**: for $k \ge 1$, a degree-$(k-1)$ polynomial $P \in \mathbb{R}[X]$ with leading coefficient $1/(k-1)!$ such that $\sum_{n \le x} d_k(n) = x P(\log x) + O_k(x^{1-1/k}(\log x)^{k-2})$, proved by induction via asymmetric hyperbola splitting at $a = x^{k/(k+1)}$, $b = x^{1/(k+1)}$.
3. **Ramanujan's divisor-square fourth moment**: $\sigma_0^2 = \tau_4 * \mu_{\square}$, $\sum d(n)^2 n^{-s} = \zeta(s)^4 / \zeta(2s)$ on $\mathrm{Re}(s) > 1$, and $\sum_{n \le x} d(n)^2 = \pi^{-2} x (\log x)^3 + O(x (\log x)^2)$.
4. **Wigert maximal order, SHC, and CA API**: two-sided Wigert order along highly composite numbers, prime-power characterization and monotonicity for `IsSuperiorHighlyCompositeAt`, `IsSuperiorHighlyComposite`, and `Nat.IsColossallyAbundant`, plus concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`dirichletHyperbola_divisorError_sqrtBound`, `dirichletHyperbola_divisorError_isBigO_sqrt`, `dirichletHyperbola_divisorSum_explicit`, `piltzKFoldDivisor_polyLogAsymptotic_induction`, `piltzKFoldDivisor_polyLogAsymptotic_ge_two`, `sqStretchMoebius`, `sqStretchMoebius_def`, `sqStretchMoebius_apply`, `sqStretchMoebius_apply_sq`, `sqStretchMoebius_apply_of_not_isSquare`, `isMultiplicative_sqStretchMoebius`, `divisorSquare_eq_piltzFour_mul_sqStretchMoebius`, `divisorSquare_LSeries_eq_zetaPowFour_div_zetaTwo`, `ramanujanDivisorSquareSum_logCubedOverPiSq`, `ramanujanDivisorSquareSum_tendsto`, `wigertDivisor_log_maximalOrder`, `IsSuperiorHighlyCompositeAt`, `isSuperiorHighlyCompositeAt_def`, `isSuperiorHighlyCompositeAt_iff`, `IsSuperiorHighlyCompositeAt.pos`, `IsSuperiorHighlyCompositeAt.ne_zero`, `IsSuperiorHighlyCompositeAt.le_div_rpow`, `not_isSuperiorHighlyCompositeAt_zero`, `IsSuperiorHighlyComposite`, `isSuperiorHighlyComposite_def`, `isSuperiorHighlyComposite_iff`, `IsSuperiorHighlyComposite.pos`, `IsSuperiorHighlyComposite.ne_zero`, `not_isSuperiorHighlyComposite_zero`, `IsSuperiorHighlyCompositeAt.isHighlyComposite`, `IsSuperiorHighlyComposite.isHighlyComposite`, `IsSuperiorHighlyCompositeAt.factorization_iff`, `IsSuperiorHighlyCompositeAt.factorization_antitone`, `IsSuperiorHighlyComposite.factorization_antitone`, `colossallyAbundant_factorization_antitone`, `highlyComposite_superiorColossallyAbundant_wit`

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ramanujan 1915](https://doi.org/10.1112/plms/s2_14.1.347), *Highly Composite Numbers*; [Alaoglu & Erdös 1944](https://doi.org/10.1090/s0002-9947-1944-0011087-2), *On Highly Composite and Similar Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Exponential Tail Bound for Numerical Semigroups Above Three Multiplicities

`PaperLib.NumberTheory.Divisor.NumericalSemigroup.DeepGenusBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/NumericalSemigroup/DeepGenusBound.lean) · 5 public theorems · 1 definitions · 872 lines

This module defines `PaperLib.AddSubmonoid.deepSemigroupsOfGenus g`, the set of numerical semigroups `S` of genus `g` whose conductor satisfies `3 m(S) < c(S)`, and proves Zhai's exponential tail estimate `|deepSemigroupsOfGenus g| ≤ 306 (g + 1)^3 (323 / 200)^g`, establishing `|deepSemigroupsOfGenus g| / φ^g → 0` as `g → ∞`.

**Main definitions**

- `PaperLib.AddSubmonoid.deepSemigroupsOfGenus`: numerical semigroups `S` of genus `g` satisfying `3 m(S) < c(S)`.

**Main results**

- `PaperLib.AddSubmonoid.closure_two_odd_mem_deepSemigroupsOfGenus`: for every `g ≥ 4`, `⟨2, 2g + 1⟩ ∈ deepSemigroupsOfGenus g`.
- `PaperLib.AddSubmonoid.ncard_conductor_three_four_multiplicity_le`: for every `g : ℕ`, `|{S ∈ 𝒮_g | 3 m(S) < c(S) ≤ 5 m(S)}| ≤ 300 (g + 1)^3 (323 / 200)^g`.
- `PaperLib.AddSubmonoid.ncard_deepSemigroupsOfGenus_le`, `PaperLib.AddSubmonoid.tendsto_ncard_deepSemigroupsOfGenus_div_goldenRatio_pow`: exponential bound `306 (g + 1)^3 (323 / 200)^g` on `deepSemigroupsOfGenus g` and `o(φ^g)` decay.

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [Kaplan 2012](https://doi.org/10.1016/j.jpaa.2011.10.038), *Counting numerical semigroups by genus and some cases of a question of Wilf*


### Enumeration of Depth-Three Semigroups and Zhai's Asymptotic Genus Theorem

`PaperLib.NumberTheory.Divisor.NumericalSemigroup.DepthThreeCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/NumericalSemigroup/DepthThreeCount.lean) · 8 public theorems · 4 definitions · 1,218 lines

This module defines `PaperLib.AddSubmonoid.depthThreeSemigroupsOfGenus g`, the stratum of numerical semigroups `S` of genus `g` satisfying `c(S) ≤ 3 m(S)`, establishes Zhao's exact Fibonacci fiber enumeration across `(M, (L, U₀) ∈ zhaoConfigSet M)`, and combines dominated convergence for `summable_zhaoWeight` with `tendsto_ncard_deepSemigroupsOfGenus_div_goldenRatio_pow` to prove Zhai's asymptotic genus theorem `N(g) / φ^g → (φ / √5) * (1 + ∑' M, zhaoWeight M) > 0`.

**Main definitions**

- `PaperLib.AddSubmonoid.depthThreeSemigroupsOfGenus`: numerical semigroups `S` of genus `g` whose conductor satisfies `S.numericalConductor ≤ 3 * S.numericalMultiplicity`.

**Main results**

- `PaperLib.AddSubmonoid.ordinaryNumericalSemigroup_mem_depthThreeSemigroupsOfGenus`, `PaperLib.AddSubmonoid.numericalSemigroupsOfGenus_eq_union_depthThree_deep`, `PaperLib.AddSubmonoid.disjoint_depthThree_deepSemigroupsOfGenus`: base witness and disjoint partition `𝒮_g = depthThreeSemigroupsOfGenus g ∪ deepSemigroupsOfGenus g`.
- `PaperLib.AddSubmonoid.ncard_depthThreeSemigroupsOfGenus`: exact Fibonacci-weighted enumeration of `depthThreeSemigroupsOfGenus g`.
- `PaperLib.AddSubmonoid.tendsto_ncard_depthThreeSemigroupsOfGenus_div_goldenRatio_pow`, `PaperLib.AddSubmonoid.zhai_genusCount_tendsto`, `PaperLib.AddSubmonoid.zhai_genusCount_limit_pos`: Zhai's asymptotic genus limit and positivity of the limiting constant.

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [Zhao 2010](https://doi.org/10.1007/s00233-009-9190-9), *Constructing numerical semigroups of a given genus*; [Bras-Amorós 2008](https://doi.org/10.1007/s00233-007-9014-8), *Fibonacci-like behavior of the number of numerical semigroups of a given genus*


### O'Dorney's Asymptotic Effectivity Distribution Theorem

`PaperLib.NumberTheory.Divisor.NumericalSemigroup.EffectivityDist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/NumericalSemigroup/EffectivityDist.lean) · 6 public theorems · 1 definitions · 1,327 lines

This module defines `PaperLib.AddSubmonoid.zhaiLimitConstant`, proves that the total semigroup-tree effectivity excess across genus `g` is `o(φ^g)`, derives the approximate one-step histogram recurrence `t(g + 1, j) = ∑_{h = j + 1}^{g + 1} t(g, h) + o(φ^g)`, establishes a bounded `-φ⁻¹` linear contraction bound on `ℕ`, proves pointwise convergence `t(g, j) / φ^g → zhaiLimitConstant * φ^{-(j + 2)}` for every `j : ℕ`, and upgrades pointwise convergence via the exact first-moment identity `∑_{h=0}^{g+1} h * t(g, h) = N(g + 1)` to O'Dorney's full `ℓ¹` asymptotic distribution theorem.

**Main definitions**

- `PaperLib.AddSubmonoid.zhaiLimitConstant`: Zhai's explicit asymptotic genus constant `(φ / √5) * (1 + ∑' M : ℕ, zhaoWeight M)`.

**Main results**

- `PaperLib.AddSubmonoid.tendsto_sum_effectivityStepExcess_div_goldenRatio_pow`: `(∑_{S ∈ 𝒮_g} ∑_{e ∈ eg(S)} effectivityStepExcess S e) / φ^g → 0` as `g → ∞`.
- `PaperLib.AddSubmonoid.zhaiLimitConstant_pos`, `PaperLib.AddSubmonoid.tendsto_genusCount_div_goldenRatio_pow`: strict positivity and genus-count asymptotic limit `N(g) / φ^g → zhaiLimitConstant`.
- `PaperLib.AddSubmonoid.tendsto_effectivityCount_div_goldenRatio_pow`: pointwise effectivity limit `t(g, j) / φ^g → zhaiLimitConstant * φ^{-(j + 2)}` for every `j : ℕ`.
- `PaperLib.AddSubmonoid.odorney_effectivity_l1_tendsto`: O'Dorney's normalized `ℓ¹` limit `φ^{-g} ∑_{h=0}^∞ |t(g, h) - zhaiLimitConstant * φ^{g - (h + 2)}| → 0`.

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [Zhao 2010](https://doi.org/10.1007/s00233-009-9190-9), *Constructing numerical semigroups of a given genus*; [Kaplan 2012](https://doi.org/10.1016/j.jpaa.2011.10.038), *Counting numerical semigroups by genus and some cases of a question of Wilf*


### Semigroup-Tree Effectivity Excess and Exponential Bad-Fiber Bounds

`PaperLib.NumberTheory.Divisor.NumericalSemigroup.EffectivityStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/NumericalSemigroup/EffectivityStep.lean) · 8 public theorems · 3 definitions · 1,120 lines

This module defines `PaperLib.AddSubmonoid.effectivityStepExcess S e`, the number of newly created effective minimal generators `(eraseMinimalGenerator S e).numericalEffectivity - {s ∈ S.effectiveGenerators | e < s}.ncard` along a semigroup-tree edge `(S, e)`, proves that for every non-ordinary numerical semigroup `S ≠ S_g` the only candidate extra effective generator of `S \ {e}` is `e + m(S)` (`effectivityStepExcess S e ≤ 1`), establishes a deterministic Kunz zero-pair criterion forcing `effectivityStepExcess S e = 0`, and proves exponential fiber bounds for both the small-remainder bad fibers lacking Kunz zero-pairs and the large-remainder depth-three stratum.

**Main definitions**

- `PaperLib.AddSubmonoid.effectivityStepExcess`: excess child effectivity `h(S \ {e}) - |{s ∈ eg(S) | e < s}|` along a semigroup-tree edge `(S, e)`.

**Main results**

- `PaperLib.AddSubmonoid.effectivityStepExcess_top_one`, `PaperLib.AddSubmonoid.ncard_effectiveGenerators_gt_add_effectivityStepExcess`, `PaperLib.AddSubmonoid.effectivityStepExcess_le_one_of_ne_ordinary`: base evaluation at `(⊤, 1)`, additive decomposition of child effectivity, and the universal `≤ 1` bound away from `ordinaryNumericalSemigroup g`.
- `PaperLib.AddSubmonoid.effectiveGenerator_eq_apery_of_ne_ordinary`, `PaperLib.AddSubmonoid.effectivityStepExcess_eq_zero_of_zero_pair`: Apéry representation of effective generators and deterministic vanishing of `effectivityStepExcess S e` whenever `r = e % m(S)` admits a Kunz-zero pair `a + b = r` or an `r`-avoiding Kunz-zero pair `a + b = m(S) + r`.
- `PaperLib.AddSubmonoid.ncard_bad_smallM_fiber_le`, `PaperLib.AddSubmonoid.ncard_largeM_depthThree_le`: exponential bounds on small-remainder bad fibers and the large-remainder depth-three stratum.

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [Kaplan 2012](https://doi.org/10.1016/j.jpaa.2011.10.038), *Counting numerical semigroups by genus and some cases of a question of Wilf*


### Transfer-Matrix Chain Bounds for Kunz Reflection Pairs

`PaperLib.NumberTheory.Divisor.NumericalSemigroup.KunzChainBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/NumericalSemigroup/KunzChainBound.lean) · 5 public theorems · 24 definitions · 1,381 lines

This module establishes the finite-state transfer-matrix bounds along stride-`a₁` residue chains for Kunz reflection pairs in conductor-multiplicity ratios `D ∈ {3, 4}`. Using four-step rational sub-eigenvector dominance and `120`-th power rational certificates at base `323 / 200 < φ`, we prove that the rescaled pair-chain partition function `(z⁻¹)^g * Z_A(z) * Z_B(z)` (`z = 3 / 5` when `D = 3` and `9 g ≤ 20 m`, and `z = 5 / 8` when `20 m ≤ 9 g` or `D = 4`) is uniformly bounded by `8 * (323 / 200)^g`.

**Main definitions**

- `PaperLib.AddSubmonoid.kunzPairChainSetA`: admissible Type-A reflection-pair tuples on `Fin P₁` with stride-`a₁` Kunz subadditivity and head positivity constraints below `a₁`.
- `PaperLib.AddSubmonoid.kunzPairChainSetB`: admissible Type-B reflection-pair tuples on `Fin P₂` with stride-`a₁` Kunz subadditivity and head positivity constraints below `a₁`.

**Main results**

- `PaperLib.AddSubmonoid.prod_kunzPairChain_D3_hi_le`, `PaperLib.AddSubmonoid.prod_kunzPairChain_D3_lo_le`, `PaperLib.AddSubmonoid.prod_kunzPairChain_D4_le`: uniform `8 * (323 / 200)^g` bounds across all three `(D, z)` regimes.

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*


### Kunz Coordinates and Exponential Tail Bounds Above Five Multiplicities

`PaperLib.NumberTheory.Divisor.NumericalSemigroup.KunzCoordinate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/NumericalSemigroup/KunzCoordinate.lean) · 13 public theorems · 1 definitions · 1,228 lines

Flags: 1 formalization caveat

This module formalizes the Kunz coordinate function `PaperLib.AddSubmonoid.kunzCoord S r` (`1 ≤ r < m(S)`) of a numerical semigroup `S : AddSubmonoid ℕ`, proves Selmer's genus identity and Kunz's subadditivity inequalities directly in Kunz coordinates, establishes uniqueness of a numerical semigroup from its multiplicity and Kunz coordinates, and proves that the number of numerical semigroups of genus `g` satisfying `5 m(S) < c(S)` is at most `6 (g + 1)^2 (8 / 5)^g`, hence `o(φ^g)` as `g → ∞`.

**Main definitions**

- `PaperLib.AddSubmonoid.kunzCoord`: the Kunz coordinate `d_r(S)` at residue `r`, defined as the least `q : ℕ` such that `(q + 1) m(S) + r ∈ S`.

**Main results**

- `PaperLib.AddSubmonoid.add_one_kunzCoord_mul_add_mem`, `PaperLib.AddSubmonoid.kunzCoord_le_of_add_one_mul_add_mem`, `PaperLib.AddSubmonoid.mul_add_notMem_iff_le_kunzCoord`, `PaperLib.AddSubmonoid.kunzCoord_ordinaryNumericalSemigroup`, `PaperLib.AddSubmonoid.kunzCoord_closure_two_odd`: residue-gap characterization and exact evaluations on ordinary and `⟨2, 2g + 1⟩` semigroups.
- `PaperLib.AddSubmonoid.sum_Ico_kunzCoord_add_one_eq_numericalGenus`, `PaperLib.AddSubmonoid.eq_of_numericalMultiplicity_eq_of_kunzCoord_eq`, `PaperLib.AddSubmonoid.kunzCoord_add_le`, `PaperLib.AddSubmonoid.kunzCoord_add_sub_le`, `PaperLib.AddSubmonoid.frobenius_kunzCoord_constraints`: Selmer's genus formula, injectivity of `(m(S), kunzCoord S)`, Kunz's subadditivity inequalities, and Frobenius-anchor pair bounds.
- `PaperLib.AddSubmonoid.sum_pi_frob_reflection_le`, `PaperLib.AddSubmonoid.ncard_conductor_gt_five_mul_multiplicity_le`, `PaperLib.AddSubmonoid.tendsto_ncard_conductor_gt_five_mul_div_goldenRatio_pow`: reflection block-factorization bound, exponential bound `6 (g + 1)^2 (8 / 5)^g` for `5 m(S) < c(S)`, and `o(φ^g)` decay.

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Selmer 1977](https://doi.org/10.1515/crll.1977.293-294.1), *On the linear diophantine problem of Frobenius*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*; [Kaplan 2012](https://doi.org/10.1016/j.jpaa.2011.10.038), *Counting numerical semigroups by genus and some cases of a question of Wilf*


### Summability of Zhao's Depth-Three Golden-Ratio Weight Series

`PaperLib.NumberTheory.Divisor.NumericalSemigroup.ZhaoSummability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/NumericalSemigroup/ZhaoSummability.lean) · 9 public theorems · 10 definitions · 1,046 lines

This module defines Zhao's finite configuration set `PaperLib.AddSubmonoid.zhaoConfigSet M` and asymptotic golden-ratio weight `PaperLib.AddSubmonoid.zhaoWeight M` parameterizing numerical semigroups `S` of conductor `2 m(S) + M + 1` (`1 ≤ M ≤ m(S) - 1`), and proves `Summable zhaoWeight`.

**Main definitions**

- `PaperLib.AddSubmonoid.zhaoConfigSet`: finite set of admissible gap-residue pairs `(L, U₀)` in `Finset.Icc 1 M` for Frobenius remainder `M`.
- `PaperLib.AddSubmonoid.zhaoWeight`: asymptotic golden-ratio weight `∑_{(L, U₀) ∈ zhaoConfigSet M} φ^{-(M + |L| + |U₀|)}`.

**Main results**

- `PaperLib.AddSubmonoid.mem_zhaoConfigSet`, `PaperLib.AddSubmonoid.zhaoConfigSet_zero`, `PaperLib.AddSubmonoid.zhaoConfigSet_one`: membership characterization and base evaluations.
- `PaperLib.AddSubmonoid.zhaoWeight_zero`, `PaperLib.AddSubmonoid.zhaoWeight_one`, `PaperLib.AddSubmonoid.zhaoWeight_nonneg`: evaluations at `0` and `1` and nonnegativity.
- `PaperLib.AddSubmonoid.zhaoWeight_le`, `PaperLib.AddSubmonoid.summable_zhaoWeight`: explicit exponential bound `zhaoWeight M ≤ 2 * M * (99 / 100)^M` and summability over `M : ℕ`.

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Zhao 2010](https://doi.org/10.1007/s00233-009-9190-9), *Constructing numerical semigroups of a given genus*; [Zhai 2013](https://doi.org/10.1007/s00233-012-9456-5), *Fibonacci-like growth of numerical semigroups of a given genus*


### Least Common Multiples of Arithmetic Progressions and Farhi's Lower Bound

`PaperLib.NumberTheory.Divisor.ProgressionLcm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/ProgressionLcm/Basic.lean) · 52 public theorems · 5 definitions · 985 lines

Flags: 1 formalization caveat

This module defines the least common multiple of a finite arithmetic progression on `ℕ` and `ℤ`, the coprime reciprocal mean governing the Bateman–Kalb–Stenger asymptotic growth constant, and the progression Chebyshev prime-logarithm function, together with their core arithmetic API and Farhi's unconditional exponential lower bound, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Nat.progressionLcm`: least common multiple $L_{a,b,n} = \mathrm{lcm}(a, a + b, \dots, a + nb)$ with divisibility, monotonicity, coprimality, and $p$-adic valuation APIs.
- `PaperLib.Nat.coprimeRecipMean`: mean reciprocal $M(r) = \frac{1}{\varphi(r)} \sum_{\substack{1 \le i \le r \\ \gcd(i, r) = 1}} \frac{1}{i}$ of reduced residues modulo $r$.
- `PaperLib.Int.progressionLcm`, `PaperLib.Int.progressionLcmIcc`: $0$-indexed and $1$-indexed integer-parameter progression least common multiples.
- `PaperLib.Chebyshev.thetaProgression`: progression Chebyshev prime-logarithm function $\theta(x; k, \ell)$.

**Main results**

- `PaperLib.Nat.prod_progression_dvd_factorial_mul_progressionLcm`, `PaperLib.Nat.mul_pow_pred_le_progressionLcm`, `PaperLib.Nat.mul_zpow_sub_one_le_progressionLcm`: Farhi's $p$-adic divisibility lemma and universal exponential lower bound $L_{a,b,n} \ge a (b + 1)^{n - 1}$.
- `PaperLib.Chebyshev.thetaProgression_le_thetaIntMod`, `PaperLib.Chebyshev.thetaProgression_eq_thetaIntMod_of_lt`, `PaperLib.Chebyshev.thetaProgression_eq_thetaMod_of_lt`, `PaperLib.Chebyshev.thetaProgression_le_log_progressionLcm`: comparison bridges to `Chebyshev.thetaIntMod`, `Chebyshev.thetaMod`, and $\log L_{\ell, k, n}$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Divisor.ProgressionLcm.Basic (Least Common Multiples of Arithmetic Progressions and Farhi's Lower Bound). (15 declarations; Farhi 2006; Bateman, Kalb & Stenger 2002; Nair 1982)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Divisor.ProgressionLcm.Basic (Least Common Multiples of Arithmetic Progressions and Farhi's Lower Bound). (15 declarations; Farhi 2006; Bateman, Kalb & Stenger 2002; Nair 1982)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Divisor.ProgressionLcm.Basic (Least Common Multiples of Arithmetic Progressions and Farhi's Lower Bound). (15 declarations; Farhi 2006; Bateman, Kalb & Stenger 2002; Nair 1982)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Divisor.ProgressionLcm.Basic (Least Common Multiples of Arithmetic Progressions and Farhi's Lower Bound). (7 declarations; Farhi 2006; Bateman, Kalb & Stenger 2002; Nair 1982)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Farhi 2006](https://doi.org/10.1016/j.jnt.2006.10.017), *Nontrivial lower bounds for the least common multiple of some finite sequences of integers*; [Bateman, Kalb & Stenger 2002](https://doi.org/10.2307/2695513), *A Limit Involving Least Common Multiples: 10797*; [Nair 1982](https://doi.org/10.1080/00029890.1982.11995398), *On Chebyshev-Type Inequalities for Primes*


### Dirichlet's Theorem in Chebyshev Form and the Bateman–Kalb–Stenger Asymptotic

`PaperLib.NumberTheory.Divisor.ProgressionLcm.BatemanAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/ProgressionLcm/BatemanAsymptotic.lean) · 11 public theorems · 0 definitions · 983 lines

This module bridges Dirichlet's prime number theorem in arithmetic progressions (via `TauCeti`'s Chebotarev prime-counting theorem over `ℚ`) to the modular and progression Chebyshev functions `Chebyshev.thetaMod`, `Chebyshev.thetaIntMod`, and `PaperLib.Chebyshev.thetaProgression`, and establishes the Bateman–Kalb–Stenger logarithmic asymptotic for the least common multiple of a coprime arithmetic progression on `ℕ` and `ℤ`, together with the sharpness counterexample at $a = 0, b = 1$, proved under standard Lean axioms.

**Main results**

- `PaperLib.Chebyshev.tendsto_thetaMod_div`, `PaperLib.Chebyshev.tendsto_thetaIntMod_div`, `PaperLib.Chebyshev.tendsto_thetaProgression_div`: Dirichlet's prime number theorem in Chebyshev form, $\vartheta(x; q, a) / x \to 1 / \varphi(q)$ and $\theta(x; q, \ell) / x \to 1 / \varphi(q)$.
- `PaperLib.Nat.tendsto_log_progressionLcm_div`, `PaperLib.Nat.isEquivalent_log_progressionLcm`: Bateman–Kalb–Stenger asymptotic $\log L_{a,b,n} \sim b M(b) n$ for coprime positive natural numbers $a, b$.
- `PaperLib.Int.tendsto_log_progressionLcmIcc_div`, `PaperLib.Int.isEquivalent_log_progressionLcmIcc`, `PaperLib.Int.tendsto_log_progressionLcm_div`, `PaperLib.Int.isEquivalent_log_progressionLcm`, `PaperLib.Int.isEquivalent_log_progressionLcm_of_two_le`: integer-parameter versions for $1$-indexed and $0$-indexed progressions.
- `PaperLib.Int.not_isEquivalent_log_progressionLcm_zero_one`: sharpness counterexample showing that the $0$-indexed integer asymptotic fails at $a = 0, b = 1$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in Divisor.ProgressionLcm.BatemanAsymptotic (Dirichlet's Theorem in Chebyshev Form and the Bateman–Kalb–Stenger Asymptotic). (11 declarations; Farhi 2006; Bateman, Kalb & Stenger 2002; Nair 1982)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Farhi 2006](https://doi.org/10.1016/j.jnt.2006.10.017), *Nontrivial lower bounds for the least common multiple of some finite sequences of integers*; [Bateman, Kalb & Stenger 2002](https://doi.org/10.2307/2695513), *A Limit Involving Least Common Multiples: 10797*; [Nair 1982](https://doi.org/10.1080/00029890.1982.11995398), *On Chebyshev-Type Inequalities for Primes*


### Ramanujan Sums, Kluyver–Hölder Evaluations, Dirichlet's Hyperbola Method, and Divisor Bounds

`PaperLib.NumberTheory.Divisor.RamanujanSumDivisorBounds.KluyverDirichletDivisors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/RamanujanSumDivisorBounds/KluyverDirichletDivisors.lean) · 24 public theorems · 1 definitions · 1,015 lines

This module develops classical analytic and arithmetic identities for Ramanujan's trigonometric sums and the divisor functions `σ₀` (divisor count `τ`) and `σ₁` (sum of divisors `σ`), all proved under standard Lean axioms:

1. **Ramanujan's trigonometric sum** `ramanujanTrigSum q n`: real-integer-valuedness, multiplicativity in coprime moduli, and identification with unit-group sums.
2. **Kluyver's Möbius formula** (`kluyver_ramanujanSum_mobiusFormula`) and **Hölder's closed form** (`ramanujanTrigSum_eq_holder`), together with **Carmichael orthogonality** (`ramanujanTrigSum_carmichael_orthogonality`) and discrete convolution orthogonality (`sum_ramanujanTrigSum_mul_sub`), bundled in `ramanujanSum_orthogonality_holderEval`.
3. **Dirichlet's hyperbola method** (`sum_divisorCount_eq_hyperbola`) yielding explicit `O(√x)` and `O(x log x)` asymptotics for `∑_{n ≤ x} τ(n)` and `∑_{n ≤ x} σ(n)` (`abs_sum_divisorCount_sub_mainTerm_le`, `abs_sum_divisorSum_sub_mainTerm_le`, and `dirichletHyperbola_divisorAverage_eulerGamma`).
4. **Subpolynomial divisor bound** (`exists_divisorCount_le_rpow`): for every `ε > 0`, there is `C > 0` with `τ(n) ≤ C * n ^ ε` for all `n ≥ 1`.
5. **Concrete evaluations**: `ramanujanTrigSum_twelve_two`, `ramanujanTrigSum_twelve_four`, `sum_divisorCount_six`, and `sum_divisorSum_four`.

**Public declarations** (extracted from source; the module docstring lists none)

`ramanujanTrigSum`, `ramanujanTrigSum_def`, `ramanujanTrigSum_zero_left`, `ramanujanTrigSum_one_left`, `ramanujanTrigSum_zero_right`, `ramanujanTrigSum_neg_right`, `ramanujanTrigSum_eq_sum_units`, `ramanujanTrigSum_im_eq_zero`, `exists_int_eq_ramanujanTrigSum`, `ramanujanTrigSum_mul_of_coprime`, `kluyver_ramanujanSum_mobiusFormula`, `kluyver_ramanujanSum_nat`, `ramanujanTrigSum_eq_holder`, `ramanujanTrigSum_carmichael_orthogonality`, `sum_ramanujanTrigSum_mul_sub`, `ramanujanSum_orthogonality_holderEval`, `sum_divisorCount_eq_hyperbola`, `abs_sum_divisorCount_sub_mainTerm_le`, `abs_sum_divisorSum_sub_mainTerm_le`, `dirichletHyperbola_divisorAverage_eulerGamma`, `exists_divisorCount_le_rpow`, `ramanujanTrigSum_twelve_two`, `ramanujanTrigSum_twelve_four`, `sum_divisorCount_six`, `sum_divisorSum_four`

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Kluyver 1906](https://openalex.org/W3019476696), *Some formulae concerning the integers less than n and prime to n*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*


### Canonical Square-Free Decompositions and Partitions of Real Square Roots

`PaperLib.NumberTheory.Divisor.SquarefreeCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/SquarefreeCore.lean) · 46 public theorems · 5 definitions · 429 lines

Every positive integer $n$ admits a unique factorization $n = b(n)^2 a(n)$ into a positive square-root multiplicity $b(n)$ and a square-free core $a(n)$, extended at $n = 0$ by $b(0) = 0$ and $a(0) = 1$. Grouping $\{1, \dots, N\}$ by square-free core partitions the set of real square roots $\{\sqrt{1}, \dots, \sqrt{N}\}$ into pairwise disjoint families of positive integer multiples of $\sqrt{\ell}$ indexed by square-free integers $\ell \in \{1, \dots, N\}$.

**Main definitions**

- `PaperLib.Nat.sqfreeRoot`: largest square factor root $b(n) = \max\{k \le n : k^2 \mid n\}$.
- `PaperLib.Nat.sqfreeCore`: canonical square-free core $a(n)$, equal to $1$ at $0$ and $n / b(n)^2$ for $n > 0$.
- `PaperLib.Nat.sqfreeCoresUpTo`: finite set of square-free cores appearing in $\{1, \dots, N\}$.
- `PaperLib.Nat.sqfreeMultiplicityFinset`: positive multiplicities $k$ with $k^2 \ell \le N$ attached to a square-free core $\ell$.
- `PaperLib.Real.sqrtMultiplesFinset`: finite set of real multiples $k\sqrt{\ell}$ indexed by `PaperLib.Nat.sqfreeMultiplicityFinset N l`.

**Main results**

- `PaperLib.Nat.sqfreeRoot_sq_mul_sqfreeCore`, `PaperLib.Nat.squarefree_sqfreeCore`, `PaperLib.Nat.sq_mul_squarefree_iff`: existence, square-freeness, and uniqueness of the decomposition $n = b(n)^2 a(n)$.
- `PaperLib.Nat.rat_squarefreePart_natCast`: compatibility with `TauCeti`'s `Rat.squarefreePart` on nonzero natural numbers.
- `PaperLib.Nat.sqfreeCoresUpTo_eq_filter_squarefree`: the set of square-free cores in $\{1, \dots, N\}$ equals the square-free integers in $\{1, \dots, N\}$.
- `PaperLib.Real.sqrt_natCast_eq_sqfreeRoot_mul_sqrt_sqfreeCore`: $\sqrt{n} = b(n)\sqrt{a(n)}$.
- `PaperLib.Real.pairwiseDisjoint_sqrtMultiplesFinset`, `PaperLib.Real.iUnion_sqrtMultiplesFinset_eq_image_sqrt`, `PaperLib.Real.disjUnion_sqrtMultiplesFinset_eq_image_sqrt`, `PaperLib.Real.biUnion_sqrtMultiplesFinset_eq_image_sqrt`: disjoint partition of $\{\sqrt{1}, \dots, \sqrt{N}\}$ by square-free cores.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Besicovitch 1940](https://doi.org/10.1112/jlms/s1-15.1.3), *On the Linear Independence of Fractional Powers of Integers*; [Niven 1956](https://doi.org/10.5948/9781614440116), *Irrational Numbers*


### Strong Divisibility Sequences, Rank of Apparition, and Generalized Binomial Coefficients

`PaperLib.NumberTheory.Divisor.StrongDivisibility.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/StrongDivisibility/Basic.lean) · 44 public theorems · 6 definitions · 699 lines

Flags: 3 formalization caveats

This module develops the reusable arithmetic theory of integer strong divisibility sequences, ranks of apparition, Knuth--Wilf divisibility characterizations, Legendre-type $p$-adic valuation formulas for $C$-orials, and integrality and $p$-adic valuations of $C$-nomial and $C$-multinomial coefficients:

1. **Strong divisibility sequences**: `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq` for sequences `C : ℕ → ℤ` non-vanishing on $n \ge 1$ with $\gcd(C_m, C_n) = |C_{\gcd(m, n)}|$ for $m, n \ge 1$, together with divisibility monotonicity `IsStrongDivisibilitySeq.dvd_of_dvd` and bridges `IsStrongDivisibilitySeq.of_nat_isStrongDvdSequence` and `IsStrongDivisibilitySeq.nat_isStrongDvdSequence` to `Nat.IsStrongDvdSequence`.
2. **Rank of apparition and Knuth--Wilf characterization**: `PaperLib.StrongDivisibility.apparition` defined as $r(m) = \inf \{j > 0 \mid m \mid C_j\}$ (taking value $0$ when no positive index is divisible by $m$), basic boundary and divisibility properties, and the Knuth--Wilf characterizations `IsStrongDivisibilitySeq.dvd_iff_apparition_dvd` and `IsStrongDivisibilitySeq.not_dvd_of_apparition_eq_zero`.
3. **$C$-orials and Legendre-type valuation formulas**: `PaperLib.StrongDivisibility.corial` ($[n]_C! = \prod_{j=1}^n C_j$), multiple counting `PaperLib.StrongDivisibility.countMultiples` with `IsStrongDivisibilitySeq.countMultiples_eq_div_apparition`, and the finite and infinite Legendre-type $p$-adic valuation formulas `IsStrongDivisibilitySeq.padicValInt_corial_finset` and `IsStrongDivisibilitySeq.padicValInt_corial_tsum`.
4. **$C$-nomial and $C$-multinomial coefficients**: `PaperLib.StrongDivisibility.cnomial` and `PaperLib.StrongDivisibility.cmultinomial`, exact divisibility of $C$-orials by products of smaller $C$-orials (`IsStrongDivisibilitySeq.corial_mul_corial_dvd_corial` and `IsStrongDivisibilitySeq.prod_corial_dvd_corial`), non-vanishing, $p$-adic valuation formulas (`IsStrongDivisibilitySeq.padicValInt_cnomial` and `IsStrongDivisibilitySeq.padicValInt_cmultinomial`), two-variable identification `PaperLib.StrongDivisibility.cmultinomial_finTwo_eq_cnomial`, and concrete Fibonacci witnesses.

**Main declarations**

- `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq`, `PaperLib.StrongDivisibility.isStrongDivisibilitySeq_def`, `PaperLib.StrongDivisibility.isStrongDivisibilitySeq_iff`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.ne_zero`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.gcd_eq`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.dvd_of_dvd`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.of_nat_isStrongDvdSequence`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.nat_isStrongDvdSequence`.
- `PaperLib.StrongDivisibility.apparition`, `PaperLib.StrongDivisibility.apparition_def`, `PaperLib.StrongDivisibility.apparition_eq_zero_iff`, `PaperLib.StrongDivisibility.apparition_pos_iff`, `PaperLib.StrongDivisibility.dvd_apply_apparition`, `PaperLib.StrongDivisibility.apparition_le`, `PaperLib.StrongDivisibility.not_dvd_of_lt_apparition`, `PaperLib.StrongDivisibility.apparition_one`, `PaperLib.StrongDivisibility.apparition_dvd_of_dvd`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.dvd_iff_apparition_dvd`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.not_dvd_of_apparition_eq_zero`.
- `PaperLib.StrongDivisibility.corial`, `PaperLib.StrongDivisibility.corial_def`, `PaperLib.StrongDivisibility.corial_zero`, `PaperLib.StrongDivisibility.corial_succ`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.corial_ne_zero`, `PaperLib.StrongDivisibility.countMultiples`, `PaperLib.StrongDivisibility.countMultiples_def`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.countMultiples_eq_div_apparition`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.padicValInt_corial_finset`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.padicValInt_corial_tsum`.
- `PaperLib.StrongDivisibility.cnomial`, `PaperLib.StrongDivisibility.cnomial_def`, `PaperLib.StrongDivisibility.cnomial_of_le`, `PaperLib.StrongDivisibility.cnomial_of_gt`, `PaperLib.StrongDivisibility.cnomial_zero_right`, `PaperLib.StrongDivisibility.cnomial_self`, `PaperLib.StrongDivisibility.cnomial_symm`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.corial_mul_corial_dvd_corial`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.cnomial_mul_denom`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.cnomial_ne_zero`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.padicValInt_cnomial`, `PaperLib.StrongDivisibility.cmultinomial`, `PaperLib.StrongDivisibility.cmultinomial_def`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.prod_corial_dvd_corial`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.cmultinomial_mul_denom`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.cmultinomial_ne_zero`, `PaperLib.StrongDivisibility.IsStrongDivisibilitySeq.padicValInt_cmultinomial`, `PaperLib.StrongDivisibility.cmultinomial_finTwo_eq_cnomial`, `PaperLib.StrongDivisibility.isStrongDivisibilitySeq_fib`, `PaperLib.StrongDivisibility.apparition_fib_two`, `PaperLib.StrongDivisibility.cnomial_fib_five_two`.

**Literature-linked results**

- *theorem, exact match* — Proves Knuth-Wilf divisibility characterizations, Legendre-type p-adic valuation formulas for C-orials, and integrality and p-adic valuation identities for C-nomial and C-multinomial coefficients. (44 declarations; Knuth & Wilf 1989)

**Sources**: [Everest, van der Poorten, Shparlinski & Ward 2003](https://doi.org/10.1090/surv/104), *Recurrence Sequences*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Knuth & Wilf 1989](https://doi.org/10.1515/crll.1989.396.212), *The power of a prime that divides a generalized binomial coefficient*


### Rowland's Digit Matrices and $p$-Adic Valuation Generating Polynomials

`PaperLib.NumberTheory.Divisor.StrongDivisibility.RowlandMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/StrongDivisibility/RowlandMatrix.lean) · 40 public theorems · 8 definitions · 1,444 lines

Flags: 1 formalization caveat

This module formalizes Rowland's universal $2 \times 2$ and $k \times k$ base-$p$ digit matrices $M_p(d)$ and $M_{p,k}(d)$, the ordinary and supplemental binomial/multinomial $p$-adic valuation generating polynomials $T_p(n, X)$, $T_{p,k}(n, X)$, and $T_{p,k,\lambda}(n, X)$ in $\mathbb{Z}[X]$, Rowland's matrix product identities, and the $(R, p)$-regularity of digit-matrix product sequences:

- `PaperLib.NumberTheory.StrongDivisibility.binomialValPoly`, `PaperLib.NumberTheory.StrongDivisibility.multinomialValPoly`, `PaperLib.NumberTheory.StrongDivisibility.supplementalMultinomialPoly`: the generating polynomials $T_p(n, X) = \sum_{m=0}^n X^{v_p\binom{n}{m}}$, $T_{p,k}(n, X) = \sum_{m_0 + \dots + m_{k-1} = n} X^{v_p\binom{n}{m_0, \dots, m_{k-1}}}$, and $T_{p,k,\lambda}(n, X) = X^{\lambda + v_p(n!/(n-\lambda)!)} T_{p,k}(n - \lambda, X)$ for $n \ge \lambda$ (and $0$ for $n < \lambda$).
- `PaperLib.NumberTheory.StrongDivisibility.boundedDigitTupleCount` and `PaperLib.NumberTheory.StrongDivisibility.boundedDigitTupleCount_eq_alternating_sum`: the count of $k$-tuples in $\{0, \dots, p-1\}^k$ summing to $s$ and its inclusion-exclusion alternating binomial formula.
- `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix2`, `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix`, `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix_two_eq_rowlandMatrix2`, and `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix_zero_mulVec_single`: Rowland's $2 \times 2$ and $k \times k$ digit matrices $M_p(d)$ and $M_{p,k}(d)$, their specialization at $k = 2$, and the eigenvector relation $M_{p,k}(0) e_0 = e_0$.
- `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd` and `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProdPadded`: matrix products along the base-$p$ expansion of $n$ and zero-padded base-$p$ blocks.
- `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd_rowlandMatrix_mulVec_single`, `PaperLib.NumberTheory.StrongDivisibility.multinomialValPoly_eq_matrixProd`, `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd_rowlandMatrix2_mulVec_one_zero`, and `PaperLib.NumberTheory.StrongDivisibility.binomialValPoly_eq_matrixProd`: Rowland's matrix product identities expressing $T_{p,k,\lambda}(n, X)$, $T_{p,k}(n, X)$, and $T_p(n, X)$ as base-$p$ digit matrix products.
- `PaperLib.NumberTheory.StrongDivisibility.isKRegular_dotProduct_digitMatrixProd`, `PaperLib.NumberTheory.StrongDivisibility.isKRegular_multinomialValPoly`, and `PaperLib.NumberTheory.StrongDivisibility.isKRegular_binomialValPoly`: `(R, p)`-regularity of digit-matrix product sequences over commutative Noetherian rings and of the valuation generating polynomials.

**Main declarations**

- `PaperLib.NumberTheory.StrongDivisibility.binomialValPoly`, `PaperLib.NumberTheory.StrongDivisibility.binomialValPoly_def`, `PaperLib.NumberTheory.StrongDivisibility.binomialValPoly_zero`
- `PaperLib.NumberTheory.StrongDivisibility.multinomialValPoly`, `PaperLib.NumberTheory.StrongDivisibility.multinomialValPoly_def`, `PaperLib.NumberTheory.StrongDivisibility.multinomialValPoly_zero`, `PaperLib.NumberTheory.StrongDivisibility.multinomialValPoly_two_eq_binomialValPoly`
- `PaperLib.NumberTheory.StrongDivisibility.supplementalMultinomialPoly`, `PaperLib.NumberTheory.StrongDivisibility.supplementalMultinomialPoly_def`, `PaperLib.NumberTheory.StrongDivisibility.supplementalMultinomialPoly_of_lt`, `PaperLib.NumberTheory.StrongDivisibility.supplementalMultinomialPoly_of_le`, `PaperLib.NumberTheory.StrongDivisibility.supplementalMultinomialPoly_zero_index`
- `PaperLib.NumberTheory.StrongDivisibility.boundedDigitTupleCount`, `PaperLib.NumberTheory.StrongDivisibility.boundedDigitTupleCount_def`, `PaperLib.NumberTheory.StrongDivisibility.boundedDigitTupleCount_eq_alternating_sum`
- `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix2`, `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix2_def`, `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix`, `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix_def`, `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix_two_eq_rowlandMatrix2`, `PaperLib.NumberTheory.StrongDivisibility.rowlandMatrix_zero_mulVec_single`
- `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd`, `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd_def`, `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd_zero`, `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd_mul_add`, `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProdPadded`, `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd_pow_mul_add`
- `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd_rowlandMatrix_mulVec_single`, `PaperLib.NumberTheory.StrongDivisibility.multinomialValPoly_eq_matrixProd`, `PaperLib.NumberTheory.StrongDivisibility.digitMatrixProd_rowlandMatrix2_mulVec_one_zero`, `PaperLib.NumberTheory.StrongDivisibility.binomialValPoly_eq_matrixProd`
- `PaperLib.NumberTheory.StrongDivisibility.isKRegular_dotProduct_digitMatrixProd`, `PaperLib.NumberTheory.StrongDivisibility.isKRegular_supplementalMultinomialPoly`, `PaperLib.NumberTheory.StrongDivisibility.isKRegular_multinomialValPoly`, `PaperLib.NumberTheory.StrongDivisibility.isKRegular_binomialValPoly`

**Literature-linked results**

- *theorem, close match* — Proves inclusion-exclusion formulas for bounded digit-tuple counts, base-p digit-matrix product representations of multinomial and binomial valuation generating polynomials, and (Z[X], p)-regularity. (40 declarations; Allouche & Shallit 1992; Fine 1947; Knuth & Wilf 1989)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*; [Fine 1947](https://doi.org/10.2307/2304500), *Binomial Coefficients Modulo a Prime*; [Knuth & Wilf 1989](https://doi.org/10.1515/crll.1989.396.212), *The power of a prime that divides a generalized binomial coefficient*


### Asymptotic Equivalence and Baer–Steinitz Types of Supernatural Numbers

`PaperLib.NumberTheory.Divisor.Supernatural.AsymptoticEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/Supernatural/AsymptoticEquiv.lean) · 93 public theorems · 13 definitions · 930 lines

This module develops prime spectra, asymptotic equivalence (also called Baer–Steinitz equivalence), and the quotient poset/monoid of Baer–Steinitz types for supernatural numbers (`TauCeti.Supernatural`).

**Main declarations**

- `PaperLib.NumberTheory.Supernatural.primeSpectrum`: the set of primes dividing a supernatural number (`s p ≠ 0`).
- `PaperLib.NumberTheory.Supernatural.finitePrimeSpectrum`: the set of primes with positive finite exponent.
- `PaperLib.NumberTheory.Supernatural.infinitePrimeSpectrum`: the set of primes with infinite exponent (`s p = ⊤`).
- `PaperLib.NumberTheory.Supernatural.disjoint_finitePrimeSpectrum_infinitePrimeSpectrum`, `PaperLib.NumberTheory.Supernatural.finitePrimeSpectrum_union_infinitePrimeSpectrum`, `PaperLib.NumberTheory.Supernatural.finitePrimeSpectrum_eq_sdiff`: disjoint partition of `primeSpectrum`.
- `PaperLib.NumberTheory.Supernatural.AsymptoticEquiv`, `PaperLib.NumberTheory.Supernatural.asymptoticSetoid`: asymptotic equivalence `∃ m n : ℕ+, ofNat m * s = ofNat n * t` and its `Setoid`.
- `PaperLib.NumberTheory.Supernatural.asymptoticEquiv_iff`, `PaperLib.NumberTheory.Supernatural.asymptoticEquiv_iff_infinitePrimeSpectrum`: primewise characterization of asymptotic equivalence.
- `PaperLib.NumberTheory.Supernatural.not_asymptoticEquiv_of_almostDisjoint`: almost-disjointness criterion for non-equivalence of supernatural numbers with infinite prime spectra.
- `PaperLib.NumberTheory.BaerType`: the quotient of `Supernatural` by `asymptoticSetoid`, equipped with `CommMonoid`, `SemilatticeSup`, `OrderBot`, `OrderTop`, `PartialOrder`, and `IsOrderedMonoid` instances.
- `PaperLib.NumberTheory.BaerType.mk_le_mk_iff`, `PaperLib.NumberTheory.BaerType.le_iff_exists_rep_le`: characterizations of the Baer partial order.
- `PaperLib.NumberTheory.BaerType.infinitePrimeSpectrum`, `PaperLib.NumberTheory.BaerType.HasFinitePrimeSpectrum`, `PaperLib.NumberTheory.BaerType.HasInfiniteFinitePrimeSpectrum`: type-level spectral invariants.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Baer 1937](https://doi.org/10.1215/s0012-7094-37-00308-9), *Abelian groups without elements of finite order*


### Unitary Divisor Poset, Unitary Möbius Convolution Algebra, and `2^{ω(n)}` 2-Torsion Bridges

`PaperLib.NumberTheory.Divisor.UnitaryDivisorRegulatorInterop.UnitaryMobiusBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/UnitaryDivisorRegulatorInterop/UnitaryMobiusBridge.lean) · 104 public theorems · 16 definitions · 1,345 lines

Flags: 2 formalization caveats

Building on `PaperLib.NumberTheory.ArithmeticFunction.UnitaryDivisors`, this module develops the algebraic, inversion, order-theoretic, and elementary abelian 2-group structures associated with unitary divisors ($d \parallel n$, meaning $d \mid n$ and $\gcd(d, n / d) = 1$) under standard Lean axioms:

1. **Commutative multiplicative unitary-convolution algebra, twist distributivity & exact inverses**:
- `unitaryMultiplicativeSubmonoid`: the submonoid of multiplicative arithmetic functions inside `ArithmeticFunction.UnitaryAlgebra R` (`[CommSemiring R]`).
- `unitaryConvolution_commAssoc_monoid`: commutative associative unital monoid structure of unitary convolution `⊛` on `ArithmeticFunction R` and on `unitaryMultiplicativeSubmonoid R` (with explicit non-instance `unitaryConvolutionMonoid`).
- `unitaryPointwiseMul` and `unitaryPointwiseMul_unitaryMul_of_isMultiplicative`: pointwise product and **multiplicative twist distributivity** $h \odot (f \circledast g) = (h \odot f) \circledast (h \odot g)$ for any multiplicative $h$, inducing the ring homomorphism `unitaryPointwiseMulRingHom` on `UnitaryAlgebra R`.
- `unitaryInv`: $n \mapsto \mu^*(n) f(n)$ (`[CommRing R]`), with exact inverse laws $f \circledast f^{*-1} = 1$, $f^{*-1} \circledast f = 1$, involution $(f^{*-1})^{*-1} = f$, and group structure `unitaryMultiplicativeCommGroup`.
- `unitaryAlgebra_isUnit_iff_isUnit_apply_one`: general unit criterion in `UnitaryAlgebra R` ($f$ is a unit iff $f(1)$ is a unit in $R$), proved constructively by `unitaryRecInvFun`.
2. **Unitary Möbius inversion, multiplicativity inheritance & unitary totient / divisor identities**:
- `unitaryMobius_inversion_iff` and `unitaryMobius_inversion_symm_iff`: pointwise unitary Möbius inversion over `[CommRing R]`.
- `unitaryMul_zeta_isMultiplicative_iff`: multiplicativity inheritance under $\cdot \circledast \zeta$.
- Convolution and prime-power identities for $\varphi^*$, $\tau^*$, $\sigma_k^*$, and $\lambda$ (`ArithmeticFunction.liouville`), Euler-product formulas, comparisons $\varphi \le \varphi^*$ and $\sigma_k^* \le \sigma_k$, and exact prime-power splitting laws.
3. **Boolean-lattice order isomorphism & `2^{ω(n)}` elementary abelian 2-group structure**:
- `unitaryDivisors_card_eq_two_pow_primeFactors`: $\#\mathcal{D}^*(n) = 2^{\omega(n)}$, $\#\mathcal{A}^*(n) = 2^{\omega(n)}$, and binomial sum `unitaryDivisors_sum_choose_card`.
- Divisibility ↔ subset inclusion (`unitaryDivisors_dvd_iff_primeFactors_subset`), relation and order isomorphisms (`unitaryDivisorsDvdRelIso`, `UnitaryDivisorPoset`, `unitaryDivisorsOrderIso`), complement duality, and $\gcd$/$\mathrm{lcm}$ correspondence.
- `unitarySymmDiff`: symmetric-difference product $ab / \gcd(a, b)^2$, prime-factor correspondence with `symmDiff`, exponent-$2$ / Klein-four structure, and explicit isomorphism with $(\mathcal{P}(n) \to \mathbb{Z}/2\mathbb{Z})$ (`unitaryDivisorsEquivZModTwo`, `unitaryExactDivisorMulEquivZModTwo`, `unitaryZModTwo_card`).
4. **Concrete non-vacuity witnesses**: Explicit evaluations, symmetric differences, and Klein-four witnesses at $n = 12, 30, 36$.

**Public declarations** (extracted from source; the module docstring lists none)

`unitaryMultiplicativeSubmonoid`, `unitaryMultiplicativeSubmonoid_def`, `unitaryMultiplicativeSubmonoid_mem_iff`, `unitaryMultiplicativeSubmonoid_of_mem_iff`, `unitaryConvolutionMonoid`, `unitaryConvolutionMonoid_mul`, `unitaryConvolutionMonoid_one`, `unitaryConvolution_commAssoc_monoid`, `unitaryPointwiseMul`, `unitaryPointwiseMul_def`, `unitaryPointwiseMul_apply`, `unitaryPointwiseMul_comm`, `unitaryPointwiseMul_assoc`, `unitaryPointwiseMul_zeta_right`, `unitaryPointwiseMul_zeta_left`, `unitaryPointwiseMul_one_right`, `unitaryPointwiseMul_one_left`, `unitaryPointwiseMul_add`, `unitaryPointwiseMul_zero`, `unitaryPointwiseMul_isMultiplicative`, `unitaryPointwiseMul_unitaryMul_of_isMultiplicative`, `unitaryPointwiseMulRingHom`, `unitaryPointwiseMulRingHom_apply`, `unitaryInv`, `unitaryInv_def`, `unitaryInv_apply`, `unitaryInv_eq_unitaryPointwiseMul`, `unitaryInv_isMultiplicative`, `unitaryMul_unitaryInv`, `unitaryInv_unitaryMul`, `unitaryInv_unitaryInv`, `unitaryInv_isUnit`, `unitaryMultiplicativeSubmonoid_isUnit`, `unitaryMultiplicativeCommGroup`, `unitaryMultiplicativeCommGroup_inv_apply`, `unitaryRecInvFun`, `unitaryRecInvFun_zero`, `unitaryRecInvFun_one`, `unitaryRecInvFun_apply_ne`, `unitaryRecInv` …

**Sources**: [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Cohen 1960](https://doi.org/10.1007/bf01180473), *Arithmetical functions associated with the unitary divisors of an integer*; [Hall & Tenenbaum 1988](https://doi.org/10.1017/cbo9780511566004), *Divisors*


### Weighted Greatest Common Divisors

`PaperLib.NumberTheory.Divisor.WeightedGcd.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/WeightedGcd/Basic.lean) · 51 public theorems · 5 definitions · 883 lines

Flags: 2 formalization caveats

This module develops the foundational theory of weighted greatest common divisors (`PaperLib.Nat.wgcd` and `PaperLib.Int.wgcd`) and weighted normalization (`PaperLib.Nat.IsWeightedNormalized` and `PaperLib.Int.IsWeightedNormalized`) for finite families indexed by `[Fintype ι]` with weight vector `w : ι → ℕ`:

- **Natural-number weighted GCD (`PaperLib.Nat.wgcd`)**: defined computably as `0` when the auxiliary greatest common divisor `Finset.univ.gcd (fun i ↦ if w i = 0 then 0 else x i)` vanishes, and otherwise as the largest divisor `d` of `m` satisfying `d ^ w i ∣ x i` for all `i`.
- **Universal divisibility and order properties**: unconditional characterization `d ∣ PaperLib.Nat.wgcd w x ↔ ∀ i, d ^ w i ∣ x i` (`PaperLib.Nat.dvd_wgcd_iff`), vanishing criterion (`PaperLib.Nat.wgcd_eq_zero_iff`), positivity (`PaperLib.Nat.wgcd_pos_iff`, `PaperLib.Nat.wgcd_pos_of_ne_zero`), greatest-element property (`PaperLib.Nat.isGreatest_wgcd`), prime-maximality criterion (`PaperLib.Nat.wgcd_eq_of_pow_dvd_of_not_pow_dvd`), unit-weight specialization (`PaperLib.Nat.wgcd_ones`), and equivalence invariance (`PaperLib.Nat.wgcd_comp_equiv`).
- **Prime-valuation and prime-factorization formulas**: exact formulas for `padicValNat p (wgcd w x)` (`PaperLib.Nat.padicValNat_wgcd`, `PaperLib.Nat.padicValNat_wgcd_of_ne_zero`), `(wgcd w x).factorization p` (`PaperLib.Nat.factorization_wgcd`), and the prime-power product representations (`PaperLib.Nat.wgcd_eq_prod_of_primeFactors_subset`, `PaperLib.Nat.wgcd_eq_prod_primeFactors`).
- **LCM-power reduction**: reduction of weighted divisibility and weighted GCDs to ordinary GCDs via `m = \mathrm{lcm}_i w_i` (`PaperLib.Nat.dvd_wgcd_iff_pow_lcm_dvd_gcd`, `PaperLib.Nat.wgcd_pow_lcm_dvd_gcd`, `PaperLib.Nat.padicValNat_wgcd_eq_div_lcm`).
- **Weighted homogeneity and normalization**: `PaperLib.Nat.wgcd_mul_pow`, `PaperLib.Nat.isWeightedNormalized_div_wgcd`, `PaperLib.Nat.eq_wgcd_of_eq_mul_pow_of_isWeightedNormalized`, and the integer extension `PaperLib.Int.wgcd`, `PaperLib.Int.IsWeightedNormalized`, `PaperLib.Int.weightedSmul`, `PaperLib.Int.dvd_wgcd_iff`, `PaperLib.Int.wgcd_pos_iff`, `PaperLib.Int.isGreatest_wgcd`, `PaperLib.Int.wgcd_weightedSmul`, `PaperLib.Int.isWeightedNormalized_ediv_wgcd`, and `PaperLib.Int.eq_wgcd_of_eq_weightedSmul_of_isWeightedNormalized`.

**Main definitions**

- `PaperLib.Nat.wgcd`, `PaperLib.Nat.IsWeightedNormalized`: computable weighted GCD and weighted normalization predicate on `ℕ`
- `PaperLib.Int.wgcd`, `PaperLib.Int.IsWeightedNormalized`, `PaperLib.Int.weightedSmul`: integer weighted GCD, weighted normalization predicate, and weighted scalar action on `ℤ`

**Main results**

- `PaperLib.Nat.wgcd_def`, `PaperLib.Nat.isWeightedNormalized_iff`: equational and equivalence characterizations of `PaperLib.Nat.wgcd` and `PaperLib.Nat.IsWeightedNormalized`
- `PaperLib.Nat.wgcd_zero_right`, `PaperLib.Nat.wgcd_zero_left`, `PaperLib.Nat.wgcd_of_isEmpty`, `PaperLib.Nat.dvd_wgcd_iff`, `PaperLib.Nat.pow_dvd_of_dvd_wgcd`, `PaperLib.Nat.wgcd_pow_dvd`, `PaperLib.Nat.wgcd_eq_zero_iff`, `PaperLib.Nat.wgcd_pos_iff`, `PaperLib.Nat.wgcd_pos_of_ne_zero`, `PaperLib.Nat.isGreatest_wgcd`, `PaperLib.Nat.wgcd_eq_iff`, `PaperLib.Nat.wgcd_eq_iff_of_pos`, `PaperLib.Nat.wgcd_eq_of_pow_dvd_of_not_pow_dvd`, `PaperLib.Nat.wgcd_ones`, `PaperLib.Nat.wgcd_comp_equiv`, `PaperLib.Nat.wgcd_dvd_gcd`, `PaperLib.Nat.wgcd_eq_one_iff`: universal divisibility, order, and invariance properties on `ℕ`
- `PaperLib.Nat.padicValNat_wgcd`, `PaperLib.Nat.padicValNat_wgcd_of_ne_zero`, `PaperLib.Nat.factorization_wgcd`, `PaperLib.Nat.wgcd_eq_prod_of_primeFactors_subset`, `PaperLib.Nat.wgcd_eq_prod_primeFactors`: $p$-adic valuation and prime-factorization formulas
- `PaperLib.Nat.dvd_wgcd_iff_pow_lcm_dvd_gcd`, `PaperLib.Nat.wgcd_pow_lcm_dvd_gcd`, `PaperLib.Nat.padicValNat_wgcd_eq_div_lcm`: $\mathrm{lcm}$-exponent reduction to ordinary `Finset.gcd`
- `PaperLib.Nat.wgcd_mul_pow`, `PaperLib.Nat.isWeightedNormalized_div_wgcd`, `PaperLib.Nat.eq_wgcd_of_eq_mul_pow_of_isWeightedNormalized`: weighted homogeneity, normalization, and uniqueness on `ℕ`
- `PaperLib.Int.wgcd_def`, `PaperLib.Int.wgcd_natAbs`, `PaperLib.Int.wgcd_natCast`, `PaperLib.Int.wgcd_neg`, `PaperLib.Int.isWeightedNormalized_iff`, `PaperLib.Int.weightedSmul_apply`, `PaperLib.Int.weightedSmul_one`, `PaperLib.Int.weightedSmul_mul`, `PaperLib.Int.wgcd_zero_right`, `PaperLib.Int.dvd_wgcd_iff`, `PaperLib.Int.natCast_dvd_wgcd_iff`, `PaperLib.Int.pow_dvd_wgcd`, `PaperLib.Int.wgcd_pos_iff`, `PaperLib.Int.wgcd_pos_of_ne_zero`, `PaperLib.Int.isGreatest_wgcd`, `PaperLib.Int.wgcd_ones`, `PaperLib.Int.wgcd_comp_equiv`, `PaperLib.Int.wgcd_weightedSmul`, `PaperLib.Int.weightedSmul_wgcd_ediv`, `PaperLib.Int.isWeightedNormalized_ediv_wgcd`, `PaperLib.Int.eq_wgcd_of_eq_weightedSmul_of_isWeightedNormalized`: integer weighted GCD, weighted scalar action, and unique primitive normalization

**Literature-linked results**

- *theorem, exact match* — Weighted greatest common divisors, prime-valuation characterizations, and weighted normalizations (51 declarations; Dolgachev 1982)

**Sources**: [Dolgachev 1982](https://doi.org/10.1007/bfb0101508), *Weighted projective varieties*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Recursive, Euclidean, and Suffix-GCD Reductions for Weighted GCDs

`PaperLib.NumberTheory.Divisor.WeightedGcd.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/WeightedGcd/Reduction.lean) · 55 public theorems · 3 definitions · 885 lines

This module develops factorization-free reductions for weighted greatest common divisors (`PaperLib.Nat.wgcd` and `PaperLib.Int.wgcd`):

- **Coordinate-deletion recursion**: deleting any coordinate `i : Fin (n + 1)` reduces `wgcd w x` to the two-variable weighted GCD `wgcd ![1, w i] ![wgcd (w ∘ i.succAbove) (x ∘ i.succAbove), x i]` (`PaperLib.Nat.wgcd_eq_pair_succAbove`, `PaperLib.Int.wgcd_eq_pair_succAbove`), yielding unit-weight binary evaluations (`PaperLib.Nat.wgcd_pair_eq_gcd_of_ones`, `PaperLib.Int.wgcd_pair_eq_gcd_of_ones`) and iterated binary evaluation (`PaperLib.Nat.wgcd_eq_pair_last`, `PaperLib.Nat.wgcd_eq_pair_zero`, `PaperLib.Int.wgcd_eq_pair_last`, `PaperLib.Int.wgcd_eq_pair_zero`, `PaperLib.Int.wgcd_three_eq_iterated`).
- **Binary symmetries, sign invariance, subtraction, and Euclidean reductions**: swap symmetry (`PaperLib.Nat.wgcd_pair_swap`, `PaperLib.Int.wgcd_pair_swap`), unit and sign invariance (`PaperLib.Int.wgcd_unit_mul`, `PaperLib.Int.wgcd_pair_unit_mul`, `PaperLib.Int.wgcd_pair_neg_left`, `PaperLib.Int.wgcd_pair_neg_right`, `PaperLib.Int.wgcd_pair_neg_neg`, `PaperLib.Int.wgcd_pair_abs`), weighted subtraction and $\mathrm{gcd}$ replacements (`PaperLib.Int.wgcd_pair_sub_right_of_le`, `PaperLib.Int.wgcd_pair_sub_left_of_le`, `PaperLib.Int.wgcd_pair_sub_left_rev_of_le`, `PaperLib.Int.wgcd_pair_gcd_left_of_le`, `PaperLib.Int.wgcd_pair_gcd_right_of_le`, `PaperLib.Int.wgcd_pair_sub_mul_left_of_le`), left and right weighted Euclidean reductions (`PaperLib.Int.wgcd_pair_emod_left_of_le`, `PaperLib.Int.wgcd_pair_gcd_emod_right_of_le`, `PaperLib.Int.wgcd_pair_sub_mul_right_of_coprime`, `PaperLib.Int.wgcd_pair_emod_right_of_coprime`), and the exact $p$-adic valuation criterion (`PaperLib.Int.wgcd_pair_sub_mul_right_iff_padicValNat`).
- **Leading-$\mathrm{gcd}$ replacement, suffix-$\mathrm{gcd}$ chains, and weight sorting**: replacing `x 0` by the total $\mathrm{gcd}$ under monotone weights (`PaperLib.Int.wgcd_update_zero_gcd`), integer and natural suffix-$\mathrm{gcd}$ chains (`PaperLib.Int.suffixGcd`, `PaperLib.Int.absSuffixGcd`, `PaperLib.Nat.suffixGcd`), divisibility and monotonicity along suffix chains (`PaperLib.Int.suffixGcd_dvd_of_le`, `PaperLib.Int.monotone_suffixGcd`, `PaperLib.Int.monotone_absSuffixGcd`, `PaperLib.Nat.suffixGcd_dvd_of_le`, `PaperLib.Nat.monotone_suffixGcd`), and arbitrary-weight reduction via `Tuple.sort` (`PaperLib.Int.wgcd_sort_suffixGcd`, `PaperLib.Int.wgcd_sort_absSuffixGcd`, `PaperLib.Nat.wgcd_sort_suffixGcd`).

**Main definitions**

- `PaperLib.Int.suffixGcd`: suffix-$\mathrm{gcd}$ tuple of an integer family, preserving the final coordinate
- `PaperLib.Int.absSuffixGcd`: nonnegative absolute suffix-$\mathrm{gcd}$ tuple of an integer family
- `PaperLib.Nat.suffixGcd`: suffix-$\mathrm{gcd}$ tuple of a natural-number family

**Main results**

- `PaperLib.Nat.wgcd_subtype_pos_weight`, `PaperLib.Nat.wgcd_eq_pair_succAbove`, `PaperLib.Nat.wgcd_pair_eq_gcd_of_ones`, `PaperLib.Nat.wgcd_pair_swap`, `PaperLib.Nat.wgcd_eq_pair_last`, `PaperLib.Nat.wgcd_eq_pair_zero`, `PaperLib.Int.wgcd_subtype_pos_weight`, `PaperLib.Int.wgcd_eq_pair_succAbove`, `PaperLib.Int.wgcd_pair_eq_gcd_of_ones`, `PaperLib.Int.wgcd_pair_swap`, `PaperLib.Int.wgcd_eq_pair_last`, `PaperLib.Int.wgcd_eq_pair_zero`, `PaperLib.Int.wgcd_three_eq_iterated`: coordinate-deletion recursion and iterated binary evaluation
- `PaperLib.Int.wgcd_unit_mul`, `PaperLib.Int.wgcd_pair_unit_mul`, `PaperLib.Int.wgcd_pair_neg_left`, `PaperLib.Int.wgcd_pair_neg_right`, `PaperLib.Int.wgcd_pair_neg_neg`, `PaperLib.Int.wgcd_pair_abs`: unit and sign invariance
- `PaperLib.Int.wgcd_pair_sub_right_of_le`, `PaperLib.Int.wgcd_pair_sub_left_of_le`, `PaperLib.Int.wgcd_pair_sub_left_rev_of_le`, `PaperLib.Int.wgcd_pair_gcd_left_of_le`, `PaperLib.Int.wgcd_pair_gcd_right_of_le`, `PaperLib.Int.wgcd_pair_sub_mul_left_of_le`, `PaperLib.Int.wgcd_pair_emod_left_of_le`, `PaperLib.Int.wgcd_pair_gcd_emod_right_of_le`, `PaperLib.Int.wgcd_pair_sub_mul_right_of_coprime`, `PaperLib.Int.wgcd_pair_emod_right_of_coprime`, `PaperLib.Int.wgcd_pair_sub_mul_right_iff_padicValNat`: weighted subtraction, Euclidean reductions, and $p$-adic valuation characterization
- `PaperLib.Int.wgcd_update_zero_gcd`, `PaperLib.Int.suffixGcd_def`, `PaperLib.Int.suffixGcd_last`, `PaperLib.Int.suffixGcd_of_lt`, `PaperLib.Int.suffixGcd_nonneg_of_lt`, `PaperLib.Int.suffixGcd_dvd_of_le`, `PaperLib.Int.suffixGcd_pos`, `PaperLib.Int.wgcd_suffixGcd`, `PaperLib.Int.monotone_suffixGcd`, `PaperLib.Int.absSuffixGcd_def`, `PaperLib.Int.absSuffixGcd_last`, `PaperLib.Int.absSuffixGcd_nonneg`, `PaperLib.Int.absSuffixGcd_dvd_of_le`, `PaperLib.Int.absSuffixGcd_pos`, `PaperLib.Int.wgcd_absSuffixGcd`, `PaperLib.Int.monotone_absSuffixGcd`, `PaperLib.Int.wgcd_sort_suffixGcd`, `PaperLib.Int.wgcd_sort_absSuffixGcd`: integer suffix-$\mathrm{gcd}$ chains and weight sorting
- `PaperLib.Nat.suffixGcd_def`, `PaperLib.Nat.suffixGcd_last`, `PaperLib.Nat.suffixGcd_dvd_of_le`, `PaperLib.Nat.suffixGcd_pos`, `PaperLib.Nat.wgcd_suffixGcd`, `PaperLib.Nat.monotone_suffixGcd`, `PaperLib.Nat.wgcd_sort_suffixGcd`: natural-number suffix-$\mathrm{gcd}$ chains and weight sorting

**Literature-linked results**

- *theorem, exact match* — Recursive, Euclidean, and suffix-GCD reductions for weighted greatest common divisors (55 declarations; Beshaj, Gutierrez & Shaska 2020; Dolgachev 1982)

**Sources**: [Beshaj, Gutierrez & Shaska 2020](https://doi.org/10.1016/j.jnt.2019.12.012), *Weighted greatest common divisors and weighted heights*; [Dolgachev 1982](https://doi.org/10.1007/bfb0101508), *Weighted projective varieties*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Explicit Multiplicative and Wigert Upper Bounds on the Divisor Function

`PaperLib.NumberTheory.Divisor.WigertBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Divisor/WigertBound.lean) · 11 public theorems · 3 definitions · 354 lines

This module establishes explicit, fully effective upper bounds on the natural-number divisor-count function `n.divisors.card` (`τ(n)`):

1. For every `ε > 0` and every `n : ℕ`, `(n.divisors.card : ℝ) ≤ divisorRpowBoundConst ε * n ^ ε` with explicit constant `divisorRpowBoundConst ε = ((2 ^ ε) / (2 ^ ε - 1)) ^ (⌊2 ^ (1 / ε)⌋₊ + 1)` via prime-power multiplicativity and Bernoulli's inequality.
2. Optimizing `ε = (3 / 4) / log (log x)` yields an effective Wigert-type sub-polynomial bound `(x.divisors.card : ℝ) ≤ exp ((4 / 5) * log x / log (log x))` for all `x ≥ wigertThreshold` (`⌈exp (exp 400)⌉₊`), together with the global all-`x ≥ 3` bound with constant `400`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Nat.divisorRpowBoundConst`: explicit multiplicative constant `((2 ^ ε) / (2 ^ ε - 1)) ^ (⌊2 ^ (1 / ε)⌋₊ + 1)` for the `O_ε(n ^ ε)` divisor bound.
- `PaperLib.Nat.wigertThreshold`, `PaperLib.Nat.wigertGlobalConst`: explicit threshold `⌈exp (exp 400)⌉₊` and global constant `400` for effective Wigert divisor bounds.

**Main results**

- `PaperLib.Nat.divisorRpowBoundConst_pos`: strict positivity of `divisorRpowBoundConst ε` for `0 < ε`.
- `PaperLib.Nat.card_divisors_le_divisorRpowBoundConst_mul_rpow`: for all `0 < ε` and `x : ℕ`, `(x.divisors.card : ℝ) ≤ divisorRpowBoundConst ε * (x : ℝ) ^ ε`.
- `PaperLib.Nat.card_divisors_le_exp_four_fifths_log_div_log_log`: effective Wigert bound `(x.divisors.card : ℝ) ≤ exp ((4 / 5) * log x / log (log x))` for `x ≥ wigertThreshold`.
- `PaperLib.Nat.card_divisors_le_exp_global`: global Wigert-type bound `(x.divisors.card : ℝ) ≤ exp (400 * log x / log (log x))` for all `x ≥ 3`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


