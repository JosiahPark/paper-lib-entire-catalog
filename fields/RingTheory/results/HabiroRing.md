# Habiro Ring

Area `PaperLib.RingTheory.HabiroRing` of DeepMind's PaperLib: 16 modules, 740 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 48 | Cyclotomic Completions and Formal Power-Series Expansions of the Habiro Ring |
| `BressoudPositivity` | 40 | Integer-Indexed $q$-Pochhammer Symbols, Bressoud Polynomials, and Positivity Conjecture |
| `Cyclotomic` | 22 | Cyclotomic Factorizations and Power Divisibility of $q$-Analogues |
| `Defs` | 82 | Habiro Ideals, Level Quotients, and the Habiro Ring |
| `DivisibilityCompletion` | 57 | Divisibility-Tower $(X^m - 1)$-Adic Completions and Cofinality Isomorphism |
| `NumberField` | 49 | Arithmetic Specializations of the Habiro Ring, Root-of-Unity Evaluations, and Number Fields |
| `PositivityTransforms` | 35 | Berkovich–Warnaar Positivity-Preserving Transformations |
| `QAnalogue` | 98 | Characteristic-Free $q$-Analogues and Finite $q$-Pochhammer Symbols |
| `QBinomIdentities` | 33 | Gaussian $q$-Binomial Summation Identities and Root-of-Unity Evaluations |
| `QBinomialInt` | 48 | Integer-Indexed Gaussian $q$-Binomial Coefficients and Positivity |
| `QChuVandermonde` | 22 | Triangular Integers, $q$-Chu–Vandermonde, and Burge's Lemma |
| `QDeRham` | 61 | Coordinate $q$-de Rham Complexes, $q$-Hodge Filtrations, and Regular-Sequence Localizations |
| `QDividedPower` | 42 | Twisted $q$-Divided Powers and Rank-$1$ $q$-PD Envelopes |
| `QFallingFactorial` | 48 | Twisted $q$-Falling Factorials and Algebraic $q$-Derivatives |
| `QLucas` | 14 | The $q$-Lucas Theorem and Cyclotomic Divisibility of $q$-Binomial Coefficients |
| `QMultinomial` | 41 | Characteristic-Free Gaussian $q$-Multinomial Coefficients |

### Cyclotomic Completions and Formal Power-Series Expansions of the Habiro Ring

`PaperLib.RingTheory.HabiroRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/Basic.lean) · 48 public theorems · 10 definitions · 760 lines

For a commutative ring `A` and every integer $m \ge 1$, the cyclotomic polynomial power $\Phi_m(X)^k$ divides the universal Habiro polynomial $(X; X)_{m k}$ in $A[X]$. Consequently, the Habiro ideals $I_n(A) = ((X; X)_n)$ satisfy $I_{m k}(A) \subseteq (\Phi_m(X))^k$ (and in particular $I_k(A) \subseteq (X - 1)^k$), inducing a canonical $A[X]$-algebra homomorphism \[ \iota_m : \mathcal{H}_A \longrightarrow \widehat{A[X]}_{(\Phi_m(X))} \] from the Habiro ring `HabiroRing` into the $(\Phi_m(X))$-adic completion of $A[X]$ sending the distinguished parameter $q$ to $X$.

**Main declarations**

- `HabiroRing.pochhammerIdeal_mul_le_cyclotomic_pow`, `HabiroRing.pochhammerIdeal_le_X_sub_one_pow`: cyclotomic ideal inclusions $I_{m k}(A) \subseteq (\Phi_m(X))^k$ ($m \ge 1$) and $I_k(A) \subseteq (X - 1)^k$ in $A[X]$.
- `HabiroRing.levelToCyclotomicPow`, `HabiroRing.cyclotomicCompletionMap`: finite-level quotient maps $Q_{m k}(A) \to_{\mathrm{Alg}} A[X] / (\Phi_m(X))^k$ and the $m$-th cyclotomic completion homomorphism $\iota_m : \mathcal{H}_A \to_{\mathrm{Alg}} \widehat{A[X]}_{(\Phi_m(X))}$.
- `AdicCompletion.quotientLift_evalₐ_coherent`: coherence of quotient-lifted $A$-algebra maps along `AdicCompletion.evalₐ`.
- `HabiroRing.adicCompletionXToPowerSeries`, `HabiroRing.powerSeriesTruncQuotientAlgHom`, `HabiroRing.powerSeriesToAdicCompletionX`, `HabiroRing.adicCompletionXAlgEquivPowerSeries`: mutually inverse $A$-algebra homomorphisms and canonical $A$-algebra isomorphism $\widehat{A[X]}_{(X)} \simeq_{\mathrm{Alg}} A\llbracket T \rrbracket$.
- `HabiroRing.taylorShiftToAdicCompletionX`, `HabiroRing.adicCompletionXToTaylorShift`, `HabiroRing.taylorAdicCompletionAlgEquiv`: Taylor shift $A$-algebra homomorphisms and canonical $A$-algebra isomorphism $\widehat{A[X]}_{(X - r)} \simeq_{\mathrm{Alg}} A\llbracket T \rrbracket$.
- `HabiroRing.toPowerSeriesAtOne`: the $(q - 1)$-adic formal power-series expansion $\iota_1^{\mathrm{ps}} : \mathcal{H}_A \to_{\mathrm{Alg}} A\llbracket T \rrbracket$ centered at $q = 1$.

**Literature-linked results**

- *theorem, exact match* — Cyclotomic completion homomorphism ℋ_A → AdicCompletion (Φ_m(X)) A[X], formal power-series identification, and Taylor expansion map at q = 1. (5 declarations; Habiro 2004)
- *theorem, exact match* — Ideal inclusions ((X;X)_{mk}) ≤ (Φ_m(X)^k) and Taylor expansion compatibility modulo (X - 1)^k. (3 declarations; Habiro 2004)

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Habiro 2004](https://doi.org/10.2977/prims/1145475444), *Cyclotomic Completions of Polynomial Rings*


### Integer-Indexed $q$-Pochhammer Symbols, Bressoud Polynomials, and Positivity Conjecture

`PaperLib.RingTheory.HabiroRing.BressoudPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/BressoudPositivity.lean) · 40 public theorems · 8 definitions · 682 lines

Flags: 1 formalization caveat

This module develops negative-index finite $q$-Pochhammer symbols $(a; q)_{-n} = (a/q; q^{-1})_n^{-1}$ over fields, Bressoud's alternating $q$-binomial polynomial family $G(N, M, \alpha, \beta, K, q)$, the geometric sum $\sum_{i = 0}^{n - 1} 4^i = (4^n - 1)/3$, and the canonical statement of Bressoud's generalized Borwein positivity conjecture (`QAnalogue.BressoudPositivityConjecture`, stated as a `Prop` predicate under standard Lean axioms following the `RiemannHypothesis` pattern), together with positive witnesses and boundary-sharpness disproofs at $K = 2$.

**Main declarations**

- `QAnalogue.qPochhammerZ`: integer-indexed finite $q$-Pochhammer symbol over any field `K`, extending `QAnalogue.qPochhammer` to negative indices via $(a; q)_{-n} = (a/q; q^{-1})_n^{-1}$.
- `QAnalogue.bressoudExpRat`, `QAnalogue.bressoudExp`: rational and integer Bressoud quadratic exponent $K j \bigl((\alpha + \beta) j + (\alpha - \beta)\bigr) / 2$.
- `QAnalogue.bressoudG`, `QAnalogue.polyBressoudG`: Bressoud's generalized Borwein alternating sum $G(N, M, \alpha, \beta, K, q)$ over any commutative ring and its universal polynomial lift in $R[X]$.
- `QAnalogue.fourPowSum`: the exact geometric sum $\sum_{i = 0}^{n - 1} 4^i = (4^n - 1) / 3$ in $\mathbb{N}$.
- `QAnalogue.IsBressoudAdmissible`, `QAnalogue.BressoudPositivityConjecture`: canonical admissibility predicate (with strict inequalities at $K = 2$) and Bressoud's generalized Borwein positivity conjecture predicate.
- `QAnalogue.polyBressoudG_two_two_one_one_two_eq`, `QAnalogue.hasNonnegCoeffs_polyBressoudG_two_two_one_one_two`, `QAnalogue.hasNonnegCoeffs_polyBressoudG_three_two_one_two_three`, `QAnalogue.not_hasNonnegCoeffs_polyBressoudG_two_two_half_half_two`, `QAnalogue.not_hasNonnegCoeffs_polyBressoudG_two_two_three_halves_two`: unconditional positive admissible witnesses and $K = 2$ boundary-sharpness disproofs.

**Literature-linked results**

- *theorem, exact match* — Negative-index finite q-Pochhammer symbols, Bressoud's alternating q-binomial polynomials, and admissibility predicate. (4 declarations; Bressoud 1996; Gasper & Rahman 2004)
- *theorem, exact match* — Bressoud's (1996) generalized Borwein conjecture asserting nonnegativity of all coefficients of G(N, M, α, β, K, q) for admissible parameters. (1 declaration; Bressoud 1996)
- *theorem, exact match* — Explicit positive verification cases and non-admissible counterexample illustrating sharpness of Bressoud's admissibility condition. (3 declarations; Bressoud 1996)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Bressoud 1996](https://doi.org/10.37236/1262), *The Borwein Conjecture and Partitions with Prescribed Hook Differences*


### Cyclotomic Factorizations and Power Divisibility of $q$-Analogues

`PaperLib.RingTheory.HabiroRing.Cyclotomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/Cyclotomic.lean) · 22 public theorems · 0 definitions · 327 lines

Over an arbitrary commutative ring, polynomial $q$-integers $[m]_X$ and universal Habiro $q$-Pochhammer symbols $(X; X)_n$ factor explicitly into products of cyclotomic polynomials $\Phi_d(X)$: \[ [m]_X = \prod_{\substack{d \mid m \\ d \ne 1}} \Phi_d(X) \quad (m \ge 1), \qquad (X; X)_n = (-1)^n \prod_{d = 1}^n \Phi_d(X)^{\lfloor n / d \rfloor}. \] At prime powers $p^\alpha$, this specializes to $\Phi_p(X) = [p]_X$, $\Phi_{p^{k + 1}}(X) = [p]_{X^{p^k}}$, and $[p^\alpha]_X = \prod_{k = 1}^\alpha \Phi_{p^k}(X)$. Furthermore, the principal ideals generated by $(X; X)_n$ and by powers of $X^m - 1$ (and hence of $\Phi_m(X)$) are mutually cofinal under divisibility: $(X^m - 1)^k$ and $\Phi_m(X)^k$ divide $(X; X)_n$ whenever $m \ge 1$ and $k m \le n$, while $(X; X)_n$ divides $(X^{n!} - 1)^n$ for every $n \in \mathbb{N}$. These divisibility relations underpin both the cyclotomic completion maps and the $(X^m - 1)$-adic cofinality isomorphism of the Habiro ring.

**Main declarations**

- `QAnalogue.expand_polyQInt`, `QAnalogue.expand_polyQPochhammer`: compatibility of `QAnalogue.polyQInt` and `QAnalogue.polyQPochhammer` with `Polynomial.expand`.
- `QAnalogue.polyQInt_eq_prod_cyclotomic`, `QAnalogue.qInt_eq_prod_eval_cyclotomic`, `QAnalogue.qInt_eq_prod_aeval_cyclotomic`, `QAnalogue.cyclotomic_dvd_polyQInt`: cyclotomic product factorizations and divisibility for polynomial and ring-valued $q$-integers.
- `QAnalogue.cyclotomic_prime_eq_polyQInt`, `QAnalogue.cyclotomic_prime_pow_succ_eq_expand_polyQInt`, `QAnalogue.eval_cyclotomic_prime_pow_succ`, `QAnalogue.aeval_cyclotomic_prime_pow_succ`, `QAnalogue.polyQInt_prime_pow_eq_prod_cyclotomic`, `QAnalogue.qInt_prime_pow_eq_prod_eval_cyclotomic`: prime and prime-power cyclotomic identities.
- `QAnalogue.pow_sub_one_eq_mul_qInt`, `QAnalogue.qPochhammer_pow_sub_one_pow_dvd`, `QAnalogue.X_pow_sub_one_pow_dvd_polyQPochhammer`, `QAnalogue.qPochhammer_dvd_pow_factorial_sub_one_pow`, `QAnalogue.polyQPochhammer_dvd_X_pow_factorial_sub_one_pow`: mutual power divisibility between $q^m - 1$ (respectively $X^m - 1$) and $(q; q)_n$ (respectively $(X; X)_n$).
- `QAnalogue.polyQPochhammer_eq_neg_one_pow_mul_prod_cyclotomic`, `QAnalogue.qPochhammer_self_eq_neg_one_pow_mul_prod_eval_cyclotomic`, `QAnalogue.qPochhammer_self_eq_neg_one_pow_mul_prod_aeval_cyclotomic`, `QAnalogue.cyclotomic_pow_dvd_polyQPochhammer`, `QAnalogue.eval_cyclotomic_pow_dvd_qPochhammer`: cyclotomic product formulas and cyclotomic power divisibility for $(X; X)_n$ and $(q; q)_n$.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free cyclotomic factorizations of [m]_X and (X; X)_n and divisibility Φ_d(X)^k | (X; X)_{dk}. (5 declarations; Habiro 2004; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Habiro 2004](https://doi.org/10.2977/prims/1145475444), *Cyclotomic Completions of Polynomial Rings*


### Habiro Ideals, Level Quotients, and the Habiro Ring

`PaperLib.RingTheory.HabiroRing.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/Defs.lean) · 82 public theorems · 20 definitions · 769 lines

For a commutative ring `A`, the Habiro ring $\mathcal{H}_A = \varprojlim_n A[q] / ((q; q)_n)$ is the projective limit of the principal polynomial quotients $Q_n(A) = A[X] / ((X; X)_n)$ along the canonical divisibility tower $((X; X)_n) \subseteq ((X; X)_m)$ ($m \le n$). Because every cyclotomic power $\Phi_m(X)^k$ divides $(X; X)_{m k}$, elements of $\mathcal{H}_A$ behave as analytic functions simultaneously admitting formal Taylor expansions at all roots of unity.

**Main declarations**

- `HabiroRing.pochhammerIdeal`, `HabiroRing.LevelQuotient`, `HabiroRing.mkLevel`, `HabiroRing.transitionMap`: the principal Habiro ideals $I_n(A) = ((X; X)_n) \subseteq A[X]$, finite-level quotients $Q_n(A) = A[X] / I_n(A)$, quotient projections, and transition $A[X]$-algebra homomorphisms $\tau_{m, n} : Q_n(A) \to_{\mathrm{Alg}} Q_m(A)$ ($m \le n$).
- `HabiroRing.threadSubalgebra`, `HabiroRing.pnatThreadSubalgebra`: $A[X]$-subalgebras of coherent projective threads indexed by $\mathbb{N}$ and by $\mathbb{N}_+$.
- `HabiroRing`, `HabiroRing.evalLevel`, `HabiroRing.pnatLimitAlgEquiv`: the Habiro ring $\mathcal{H}_A$, its level-$n$ evaluation $A[X]$-algebra maps, and its canonical $A[X]$-algebra isomorphism with the $\mathbb{N}_+$-indexed projective limit.
- `HabiroRing.liftRingHom`, `HabiroRing.liftAlgHom`: universal lifting properties of $\mathcal{H}_A$ for compatible families of ring and $A$-algebra homomorphisms into $Q_n(A)$.
- `HabiroRing.mapLevelRingHom`, `HabiroRing.mapRingHom`, `HabiroRing.mapRingEquiv`: covariant base-change functoriality of $Q_n(A)$ and $\mathcal{H}_A$ along ring homomorphisms and ring equivalences.
- `HabiroRing.q`, `HabiroRing.polyQInvApprox`, `HabiroRing.qInv`, `HabiroRing.qUnit`, `HabiroRing.isUnit_q`: the distinguished generator $q \in \mathcal{H}_A$, its explicit level-$n$ polynomial inverse approximants, and its bundled unit structure in $\mathcal{H}_A^\times$.
- `HabiroRing.seriesPartialSum`, `HabiroRing.series`: partial sums and convergent infinite Habiro series $\sum_{k = 0}^\infty c_k(q) (q; q)_k \in \mathcal{H}_A$.

**Literature-linked results**

- *theorem, exact match* — Habiro ideals ((X;X)_n), level quotients, projective-limit Habiro ring ℋ_A, universal property, functoriality, unit q, and convergent Habiro series. (9 declarations; Habiro 2004)
- *theorem, exact match* — Invertibility of q in ℋ_A via q⁻¹ = ∑ (q; q)_n and finite-sum truncation of Habiro series at each level. (4 declarations; Habiro 2004)

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Habiro 2004](https://doi.org/10.2977/prims/1145475444), *Cyclotomic Completions of Polynomial Rings*


### Divisibility-Tower $(X^m - 1)$-Adic Completions and Cofinality Isomorphism

`PaperLib.RingTheory.HabiroRing.DivisibilityCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/DivisibilityCompletion.lean) · 57 public theorems · 16 definitions · 787 lines

Beyond the sequential limit $\mathcal{H}_A = \varprojlim_{n \in \mathbb{N}} A[X] / ((X; X)_n)$ over finite $q$-Pochhammer ideals, the Habiro ring over a commutative ring `A` admits a canonical presentation as the projective limit of the $(X^m - 1)$-adic completions $\widehat{A[X]}_{(X^m - 1)}$ indexed by the divisibility poset $(\mathbb{N}_+, \mid)$.

**Main declarations**

- `AdicCompletion.ofIdealLe`, `AdicCompletion.ofIdealEq`: canonical `R`-algebra homomorphisms and equivalences between adic completions of a commutative ring `R` along ideal inclusions $I \le J$ and equalities $I = J$.
- `HabiroRing.powSubOneIdeal`, `HabiroRing.PowSubOneCompletion`: principal ideals $J_m(A) = (X^m - 1) \subseteq A[X]$ and $(X^m - 1)$-adic completions $\widehat{A[X]}_{(X^m - 1)}$.
- `HabiroRing.levelToPowSubOnePow`, `HabiroRing.powSubOneCompletionMap`, `HabiroRing.powSubOneTransitionMap`: finite-level projections, $(X^m - 1)$-adic completion maps $\widehat{\pi}_m$, and divisibility transition maps $\rho_{m, n}$.
- `HabiroRing.divisibilityCompletionSubalgebra`, `HabiroRing.DivisibilityCompletionLimit`, `HabiroRing.evalDivisibility`: projective-limit $A[X]$-algebra $\varprojlim_{m \in (\mathbb{N}_+, \mid)} \widehat{A[X]}_{(X^m - 1)}$ and coordinate evaluations.
- `HabiroRing.toDivisibilityCompletionLimit`, `HabiroRing.divisibilityLevelMap`, `HabiroRing.ofDivisibilityCompletionLimit`, `HabiroRing.divisibilityCompletionAlgEquiv`: mutually inverse $A[X]$-algebra homomorphisms and canonical cofinality isomorphism.
- `HabiroRing.cyclotomicCompletionOneAlgEquiv`, `HabiroRing.powSubOneCompletionOneAlgEquiv`, `HabiroRing.powSubOneCompletionOneAlgEquiv_powSubOneCompletionMap`, `HabiroRing.taylorAdicCompletionAlgEquiv_one_cyclotomicCompletionMap`, `HabiroRing.taylorAdicCompletionAlgEquiv_one_powSubOneCompletionMap`: $m = 1$ completion identifications and compatibility bridges to `HabiroRing.toPowerSeriesAtOne`.

**Literature-linked results**

- *theorem, exact match* — (X^m - 1)-adic completions, divisibility-indexed inverse limit, and canonical algebra isomorphism with HabiroRing A. (5 declarations; Habiro 2004)
- *theorem, exact match* — Mutual cofinality inclusions ((X; X)_{mk}) ≤ ((X^m - 1)^k) and ((X^{n!} - 1)^n) ≤ ((X; X)_n). (2 declarations; Habiro 2004)

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Habiro 2004](https://doi.org/10.2977/prims/1145475444), *Cyclotomic Completions of Polynomial Rings*


### Arithmetic Specializations of the Habiro Ring, Root-of-Unity Evaluations, and Number Fields

`PaperLib.RingTheory.HabiroRing.NumberField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/NumberField.lean) · 49 public theorems · 10 definitions · 636 lines

Every root of unity $\zeta$ ($\zeta^m = 1$, $m \ge 1$) in any commutative $A$-algebra $B$ over a commutative ring `A` induces both an exact finite-sum $A$-algebra evaluation homomorphism $\mathrm{ev}_\zeta : \mathcal{H}_A \to_{\mathrm{Alg}} B$ and a formal $(q - \zeta)$-adic Taylor expansion $\tau_\zeta : \mathcal{H}_A \to_{\mathrm{Alg}} B\llbracket T \rrbracket$ sending $q \mapsto \zeta + T$. Both maps are independent of the chosen exponent $m \ge 1$ satisfying $\zeta^m = 1$, evaluate infinite Habiro series $\sum_{k = 0}^\infty c_k(q) (q; q)_k$ as finite polynomial sums of length $m$, and recover `HabiroRing.toPowerSeriesAtOne` at $\zeta = 1 \in A$. Specializing $\mathrm{ev}_\zeta$ to $\zeta = 1 \in A$ yields the canonical augmentation $\varepsilon_A : \mathcal{H}_A \to_{\mathrm{Alg}} A$, which splits the scalar algebra map $A \to \mathcal{H}_A$ and establishes nontriviality of `HabiroRing` whenever `A` is nontrivial.

**Main declarations**

- `HabiroRing.evalAtRoot`, `HabiroRing.augmentation`: root-of-unity $A$-algebra evaluation $\mathrm{ev}_\zeta : \mathcal{H}_A \to_{\mathrm{Alg}} B$ and canonical augmentation $\varepsilon_A : \mathcal{H}_A \to_{\mathrm{Alg}} A$ at $q = 1$.
- `HabiroRing.algebraMap_injective`, `HabiroRing.augmentation_surjective`, `HabiroRing.instNontrivial`: splitting of scalars $A \to \mathcal{H}_A$ and nontriviality of $\mathcal{H}_A$.
- `HabiroRing.taylorAtRootStep`, `HabiroRing.taylorAtRoot`: truncated and full formal $(q - \zeta)$-adic Taylor expansion $\tau_\zeta : \mathcal{H}_A \to_{\mathrm{Alg}} B\llbracket T \rrbracket$ at an $m$-th root of unity $\zeta \in B$.
- `HabiroRing.evalCyclotomicQuotient`: universal cyclotomic quotient specialization $\overline{\iota}_m : \mathcal{H}_A \to_{\mathrm{Alg}} A[X] / (\Phi_m(X))$.
- `HabiroRing.kontsevichSeries`, `HabiroRing.kontsevichSeries_not_mem_range_algebraMap`: Kontsevich's Pochhammer series $\kappa_A = \sum_{k = 0}^\infty (q; q)_k$ and non-constant series witness in $\mathcal{H}_{\mathbb{Z}}$.
- `HabiroRing.IsAdmissibleInversionParam`, `HabiroRing.canonicalInversionParam`, `HabiroRing.NumberFieldBaseRing`, `HabiroRing.NumberFieldHabiroRing`: admissible inversion parameters $\Delta \in \mathbb{Z}$, canonical parameter $6 \cdot \mathrm{discr}(F)$, localized rings of integers $\mathcal{O}_F[1/\Delta]$, and number-field Habiro rings $\mathcal{H}_{\mathcal{O}_F[1/\Delta]}$.

**Literature-linked results**

- *theorem, exact match* — Root-of-unity evaluations, formal Taylor expansions at roots of unity, Kontsevich series, and number-field Habiro ring. (7 declarations; Habiro 2004; Neukirch 1999)
- *theorem, exact match* — Finite-sum evaluation of Habiro series at roots of unity, non-polynomiality of Kontsevich's series, and nontriviality of number-field Habiro rings. (4 declarations; Habiro 2004)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Habiro 2004](https://doi.org/10.2977/prims/1145475444), *Cyclotomic Completions of Polynomial Rings*


### Berkovich–Warnaar Positivity-Preserving Transformations

`PaperLib.RingTheory.HabiroRing.PositivityTransforms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/PositivityTransforms.lean) · 35 public theorems · 6 definitions · 1,109 lines

This module develops the three Berkovich–Warnaar positivity-preserving polynomial and semiring transformation kernels $C_{L, k}(q)$, $W_{L, k}(q)$, and $O_{L, k}(q)$ together with their universal polynomial lifts, fundamental $q$-binomial evaluation identities, linear-combination transformation theorems, and coefficient-nonnegativity corollaries over ordered commutative rings.

**Main declarations**

- `QAnalogue.cTransform`, `QAnalogue.wTransform`, `QAnalogue.oTransform`, `QAnalogue.polyCTransform`, `QAnalogue.polyWTransform`, `QAnalogue.polyOTransform`: the Berkovich–Warnaar $C$, $W$, and $O$ transformation kernels and their polynomial lifts in $R[X]$.
- `QAnalogue.sum_wTransform_mul_qBinomZ`, `QAnalogue.sum_oTransform_mul_qBinomZ`, `QAnalogue.sum_cTransform_mul_qBinomZ`: the three fundamental $q$-binomial transformation identities over any commutative semiring.
- `QAnalogue.sum_cTransform_mul_sum`, `QAnalogue.sum_wTransform_mul_sum`, `QAnalogue.sum_oTransform_mul_sum`: linear-combination transformation identities over any commutative semiring.
- `QAnalogue.hasNonnegCoeffs_polyCTransform`, `QAnalogue.hasNonnegCoeffs_polyWTransform`, `QAnalogue.hasNonnegCoeffs_polyOTransform`, `QAnalogue.hasNonnegCoeffs_sum_polyCTransform`, `QAnalogue.hasNonnegCoeffs_sum_polyWTransform`, `QAnalogue.hasNonnegCoeffs_sum_polyOTransform`: coefficient nonnegativity of the kernels and positivity preservation for admissible linear combinations.
- `QAnalogue.polyWTransform_two_one_eq`, `QAnalogue.polyOTransform_three_one_eq`: concrete positive evaluations of the transformation kernels.

**Literature-linked results**

- *theorem, exact match* — Berkovich-Warnaar transformation kernels C, W, O and their universal polynomial lifts. (6 declarations; Berkovich & Warnaar 2005)
- *theorem, exact match* — Positivity of the three kernels, exact q-binomial summation formulas, and positivity preservation for linear combinations. (9 declarations; Berkovich & Warnaar 2005)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Berkovich & Warnaar 2005](https://doi.org/10.1090/s0002-9947-04-03680-3), *Positivity preserving transformations for q-binomial coefficients*


### Characteristic-Free $q$-Analogues and Finite $q$-Pochhammer Symbols

`PaperLib.RingTheory.HabiroRing.QAnalogue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QAnalogue.lean) · 98 public theorems · 9 definitions · 961 lines

Over an arbitrary semiring or commutative ring, standard $q$-analogues must be formulated without dividing by $1 - q$ or by $q$-factorials, since $1 - q$ and the cyclotomic polynomials specialize to zero at roots of unity. This module develops the characteristic-free algebra of $q$-integers, $q$-factorials, Gaussian $q$-binomial coefficients, signed $q$-integers, finite $q$-Pochhammer symbols, and their universal polynomial specializations in $R[X]$.

**Main declarations**

- `QAnalogue.qInt`, `QAnalogue.qFactorial`, `QAnalogue.qBinom`: characteristic-free $q$-integers $[n]_q$, $q$-factorials $[n]_q!$, and Gaussian $q$-binomial coefficients $\binom{n}{k}_q$ over a semiring.
- `QAnalogue.polyQInt`, `QAnalogue.polyQFactorial`, `QAnalogue.polyQBinom`: universal polynomial specializations $[n]_X$, $[n]_X!$, and $\binom{n}{k}_X$ in $R[X]$.
- `QAnalogue.signedQInt`: signed $q$-integers $[n]_q$ for $n \in \mathbb{Z}$ and $q \in A^\times$ over a ring $A$.
- `QAnalogue.qPochhammer`, `QAnalogue.polyQPochhammer`: finite $q$-Pochhammer symbols $(a; q)_n$ over a commutative ring and the universal Habiro polynomial $(X; X)_n \in R[X]$.
- `QAnalogue.monic_polyQInt`, `QAnalogue.monic_polyQFactorial`, `QAnalogue.monic_neg_one_pow_mul_polyQPochhammer`, `QAnalogue.isRegular_polyQPochhammer`, `QAnalogue.natDegree_polyQInt`, `QAnalogue.natDegree_polyQFactorial`, `QAnalogue.natDegree_polyQPochhammer`: monicity, regularity, and exact degree formulas over commutative rings.

**Literature-linked results**

- *theorem, exact match* — Denominator-free q-integers, q-factorials, Gaussian q-binomials, signed q-integers, finite q-Pochhammer symbols, and universal polynomial lifts. (9 declarations; Kassel 1995; Kac & Cheung 2002; Gasper & Rahman 2004)
- *theorem, exact match* — Fundamental q-Pascal recurrences, symmetry, factorial identity, and monicity/regularity of universal polynomial lifts. (6 declarations; Kassel 1995; Kac & Cheung 2002)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*


### Gaussian $q$-Binomial Summation Identities and Root-of-Unity Evaluations

`PaperLib.RingTheory.HabiroRing.QBinomIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QBinomIdentities.lean) · 33 public theorems · 1 definitions · 1,377 lines

This module extends the characteristic-free Gaussian $q$-binomial theory of `PaperLib.RingTheory.HabiroRing.QAnalogue` with integer-indexed $q$-binomial coefficients, root-of-unity nonvanishing and Radford's $q$-Lucas theorem, general $q$-binomial inversion and summation identities, and specialized identities at primitive $n$-th roots of unity.

**Main declarations**

- `QAnalogue.zqBinom`: integer-bottom Gaussian $q$-binomial coefficient $\binom{n}{m}_q$ for $n \in \mathbb{N}$ and $m \in \mathbb{Z}$, vanishing for $m < 0$.
- `QAnalogue.qInt_eq_zero_iff_pow_eq_one`, `QAnalogue.IsPrimitiveRoot.qInt_ne_zero`, `QAnalogue.IsPrimitiveRoot.qFactorial_ne_zero`, `QAnalogue.IsPrimitiveRoot.natCast_ne_zero`, `QAnalogue.qBinom_eq_qFactorial_div`, `QAnalogue.qBinom_eq_qFactorial_div_of_pred`, `QAnalogue.IsPrimitiveRoot.qBinom_eq_zero`, `QAnalogue.IsPrimitiveRoot.qBinom_radford_lucas`: root-of-unity criteria, factorial-ratio evaluation, vanishing of intermediate $q$-binomials, and Radford's $q$-Lucas theorem over integral domains and fields.
- `QAnalogue.qBinom_eq_pow_mul_qBinom_inv`, `QAnalogue.sum_neg_one_pow_mul_qBinom_eq_zero`, `QAnalogue.qBinom_mul_zqBinom_sub`, `QAnalogue.qBinom_mul_qBinom_sub`, `QAnalogue.sum_neg_one_pow_mul_qBinom_mul_qBinom_add`, `QAnalogue.sum_qBinom_triple_eq_qBinom_mul`, `QAnalogue.one_sub_pow_mul_qBinom_add`, `QAnalogue.sum_neg_one_pow_sub_mul_qBinom_mul_qBinom_add`: general $q$-binomial inversion, three-term product, and alternating summation identities.
- `QAnalogue.IsPrimitiveRoot.neg_one_pow_mul_pow_mul_qBinom_pred_eq_one`, `QAnalogue.neg_one_pow_mul_qBinom_pred_ne_one_of_not_primitive`, `QAnalogue.IsPrimitiveRoot.neg_one_pow_mul_pow_mul_qBinom_add_sub_pred`, `QAnalogue.IsPrimitiveRoot.sum_qBinom_sub_mul_qBinom_add_sub`, `QAnalogue.IsPrimitiveRoot.sum_neg_one_pow_mul_qBinom_add_sub`, `QAnalogue.IsPrimitiveRoot.sum_neg_one_pow_mul_qBinom_add_sub_mul_qBinom`: primitive $n$-th root of unity identities, alternating summation formulas, and sharpness and concrete witnesses on $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Integer-second-argument extension of Gaussian q-binomial coefficients. (1 declaration; Radford 2011; Kassel 1995)
- *theorem, exact match* — Radford's root-of-unity q-Lucas identity, alternating q-binomial orthogonality, and primitive-root evaluations. (4 declarations; Radford 2011; Kassel 1995; Sagan 1992)

**Sources**: [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Sagan 1992](https://doi.org/10.1016/0001-8708(92)90046-n), *Congruence properties of q-analogs*


### Integer-Indexed Gaussian $q$-Binomial Coefficients and Positivity

`PaperLib.RingTheory.HabiroRing.QBinomialInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QBinomialInt.lean) · 48 public theorems · 4 definitions · 807 lines

This module extends characteristic-free Gaussian $q$-binomial coefficients $\binom{n}{k}_q$ from $\mathbb{N} \times \mathbb{N}$ to $\mathbb{Z} \times \mathbb{Z}$ by zero-padding outside $0 \le v \le u$, introduces integer-indexed trinomial factor products $\binom{L}{m}_q \binom{L - m}{n}_q$, establishes coefficient nonnegativity in $R[X]$ via `Polynomial.HasNonnegCoeffs`, and proves three core algebraic identities over any commutative ring without inverting $q$ or $1 - q$: Prodinger's two-step recurrence, the finite Cauchy $q$-binomial theorem, and Burge's $v = 1$ alternating identity.

**Main declarations**

- `QAnalogue.qBinomZ`, `QAnalogue.polyQBinomZ`: integer-indexed Gaussian $q$-binomial coefficients $\binom{u}{v}_q$ over any semiring and their universal polynomial lift $\binom{u}{v}_X \in R[X]$.
- `QAnalogue.qTrinomPair`, `QAnalogue.polyQTrinomPair`: integer-indexed trinomial factor products $\binom{L}{m}_q \binom{L - m}{n}_q$ and their polynomial lift in $R[X]$.
- `QAnalogue.qBinomZ_sub_self`, `QAnalogue.qBinomZ_recurrence`, `QAnalogue.qBinomZ_recurrence_dual`, `QAnalogue.qTrinomPair_natCast_eq_qMultinom`: unconditional symmetry, $q$-Pascal recurrences for $(u, v) \ne (0, 0)$, and multinomial matching.
- `QAnalogue.hasNonnegCoeffs_polyQInt`, `QAnalogue.hasNonnegCoeffs_polyQFactorial`, `QAnalogue.hasNonnegCoeffs_polyQBinom`, `QAnalogue.hasNonnegCoeffs_polyQBinomZ`, `QAnalogue.hasNonnegCoeffs_polyQMultinom`, `QAnalogue.hasNonnegCoeffs_polyQTrinomPair`, `QAnalogue.hasNonnegCoeffs_qBinomZ_of_hasNonnegCoeffs`, `QAnalogue.hasNonnegCoeffs_qBinomZ_X_pow`: polynomial coefficient nonnegativity.
- `QAnalogue.prodinger_recurrence`, `QAnalogue.sum_qBinom_mul_pow_choose_two`, `QAnalogue.qPochhammer_sq_sq_eq_mul_neg`, `QAnalogue.sum_neg_one_pow_mul_qBinomZ_sq_eq_qBinomZ_sq`: Prodinger's recurrence, the finite Cauchy $q$-binomial theorem, the $q$-Pochhammer duplication identity, and Burge's $v = 1$ alternating sum identity over any commutative ring.

**Literature-linked results**

- *theorem, exact match* — ℤ × ℤ Gaussian q-binomial coefficients and trinomial factor pairs with universal polynomial lifts. (4 declarations; Andrews 1984; Berkovich & Warnaar 2005)
- *theorem, exact match* — Coefficient nonnegativity of Gaussian q-binomials and q-multinomials, Prodinger's recurrence, and alternating squared identity. (6 declarations; Andrews 1984; Berkovich & Warnaar 2005)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Berkovich & Warnaar 2005](https://doi.org/10.1090/s0002-9947-04-03680-3), *Positivity preserving transformations for q-binomial coefficients*


### Triangular Integers, $q$-Chu–Vandermonde, and Burge's Lemma

`PaperLib.RingTheory.HabiroRing.QChuVandermonde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QChuVandermonde.lean) · 22 public theorems · 1 definitions · 864 lines

This module builds the integer-indexed Gaussian $q$-binomial algebra underlying Burge's binary transform: triangular integers $T(j) = j(j + 1) / 2$, unconditional $q$-binomial regrouping identities over any semiring, the finite $q$-Chu–Vandermonde identity over any commutative semiring, and Burge's quadratic summation lemma in universal shifted polynomial, bilateral field, and one-sided semiring forms, together with positive and sharpness concrete witnesses.

**Main declarations**

- `QAnalogue.triInt`, `QAnalogue.two_mul_triInt`, `QAnalogue.triInt_nonneg`: triangular integers $T(j) = j(j + 1) / 2 \ge 0$ for $j \in \mathbb{Z}$.
- `QAnalogue.qBinomZ_mul_qBinomZ_add`, `QAnalogue.qBinomZ_mul_qBinomZ_eq`, `QAnalogue.qBinomZ_mul_qBinomZ_sub`: unconditional $q$-binomial regrouping identities over any semiring.
- `QAnalogue.sum_qBinomZ_cauchy`, `QAnalogue.sum_qBinomZ_cauchy_eq_Icc`, `QAnalogue.sum_qBinomZ_cauchy_dual`: the finite $q$-Chu–Vandermonde identity over any commutative semiring.
- `QAnalogue.burge_poly_shifted`, `QAnalogue.burge_sum_bilateral`, `QAnalogue.burge_sum_range`, `QAnalogue.burge_sum_zero`: Burge's summation identity in universal shifted polynomial, unrestricted bilateral field, and one-sided semiring forms.
- `QAnalogue.burge_sum_range_pos_witness`, `QAnalogue.not_burge_sum_range_neg_exp_witness`: positive evaluation of `QAnalogue.burge_sum_range` and sharpness witness for its one-sided range constraint $j + \alpha \le 0 \lor \beta \le j$.

**Literature-linked results**

- *theorem, exact match* — Triangular integer j(j + 1)/2 for j ∈ ℤ. (1 declaration; Burge 1993; Gasper & Rahman 2004)
- *theorem, exact match* — Finite q-Chu-Vandermonde convolution identities and Burge's quadratic summation lemma in polynomial and bilateral forms. (5 declarations; Gasper & Rahman 2004; Burge 1993)

**Sources**: [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Burge 1993](https://doi.org/10.1016/0097-3165(93)90057-f), *Restricted partition pairs*


### Coordinate $q$-de Rham Complexes, $q$-Hodge Filtrations, and Regular-Sequence Localizations

`PaperLib.RingTheory.HabiroRing.QDeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QDeRham.lean) · 61 public theorems · 10 definitions · 1,259 lines

Over an arbitrary commutative ring $R$ with a parameter $q \in R$, the multivariable coordinate $q$-de Rham complex on $R[x_1, \dots, x_n]$ is built from characteristic-free Jackson $q$-partial derivatives $\partial_{q, i}$ sending $c x^s \mapsto c [s_i]_q x^{s - e_i}$, intertwined with the coordinate $q$-scaling endomorphisms $\sigma_{q, i}(x_j) = q^{\delta_{i, j}} x_j$. Because the $q$-partial derivatives commute pairwise, the alternating exterior $q$-differential squares to zero and yields an $\mathbb{N}$-indexed cochain complex `QAnalogue.qDeRhamComplex` in `ModuleCat R` specializing at $q = 1$ to the classical coordinate de Rham complex.

**Main declarations**

- `QAnalogue.mvQScale`, `QAnalogue.mvQScale_comm`, `QAnalogue.mvQScale_one_param`: coordinate $q$-scaling endomorphism $\sigma_{q, i}$ on `MvPolynomial σ R`, pairwise commutativity, and specialization at $q = 1$.
- `QAnalogue.mvQDeriv`, `QAnalogue.mvQDeriv_mul_sub_one_mul_X`, `QAnalogue.mvQDeriv_mul`, `QAnalogue.mvQDeriv_comm`, `QAnalogue.mvQDeriv_one_param`: division-free multivariable Jackson $q$-partial derivatives on `MvPolynomial σ R`, difference equation, twisted $q$-Leibniz rule, pairwise commutativity, and $q = 1$ specialization to `MvPolynomial.pderiv`.
- `QAnalogue.qDeRhamForm`, `QAnalogue.qDeRhamDiff`, `QAnalogue.qDeRhamDiff_comp_qDeRhamDiff`, `QAnalogue.qDeRhamComplex`: coordinate $q$-de Rham $k$-forms, alternating $q$-differential satisfying $d^2 = 0$, and the bundled `CochainComplex (ModuleCat R) ℕ`.
- `QAnalogue.qHodgeFiltrationSubmodule`, `QAnalogue.qDeRhamDiff_mapsTo_qHodgeFiltration`, `QAnalogue.qHodgeFiltrationSubmodule_antitone`, `QAnalogue.qHodgeFiltrationSubmodule_of_nonpos`, `QAnalogue.qHodgeFiltrationSubmodule_one_param`, `QAnalogue.qHodgeFiltrationComplex`, `QAnalogue.qHodgeFiltrationIncl`: Raksit's coordinate $q$-Hodge filtration, its differential stability, antitonicity, exhaustiveness, classical Hodge specialization at $q = 1$, and bundled filtered subcomplexes.
- `QAnalogue.polyQAntideriv`, `QAnalogue.polyQDeriv_comp_polyQAntideriv`, `QAnalogue.polyQAntideriv_comp_polyQDeriv`, `QAnalogue.polyQDeriv_eq_zero_iff`: rank-$1$ algebraic $q$-antiderivative and $q$-Poincaré lemma.
- `Localization.away_inter_eq_of_isRegular_quotient`, `Localization.range_awayToAwayRight_inter_range_awayToAwayLeft_eq_range_algebraMap`: regular-sequence localization intersection $R[a^{-1}] \cap R[b^{-1}] = R$ inside $R[(a b)^{-1}]$.
- `QAnalogue.polyQInt_prime_pow_eq_prod_range_cyclotomic`, `QAnalogue.qInt_dvd_qInt_pow_sub`, `QAnalogue.qInt_prime_pow_dvd_sub_pow_of_frobenius`, `QAnalogue.isRegular_quotient_C_of_monic`: range-indexed prime-power cyclotomic factorization and Frobenius prime-power $q$-integer divisibility induction.

**Literature-linked results**

- *theorem, exact match* — Coordinate q-scaling, multivariable Jackson q-partial derivatives, coordinate q-de Rham complex, and q-Hodge filtration. (8 declarations; Scholze 2017; Bhatt & Scholze 2022; Kac & Cheung 2002)
- *theorem, exact match* — Commutativity of Jackson q-partials, d_q² = 0, differential stability of the q-Hodge filtration, and regular-sequence localization intersection. (5 declarations; Scholze 2017; Bhatt & Scholze 2022)

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Scholze 2017](https://doi.org/10.5802/afst.1563), *Canonical q-deformations in arithmetic geometry*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Twisted $q$-Divided Powers and Rank-$1$ $q$-PD Envelopes

`PaperLib.RingTheory.HabiroRing.QDividedPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QDividedPower.lean) · 42 public theorems · 6 definitions · 695 lines

In $q$-de Rham cohomology and prismatic cohomology over $\mathbb{Z}[q]$, classical divided powers $(x - y)^d / d!$ deform to twisted $q$-divided powers $\widetilde{\gamma}_q^d(x - y) = (x - y)_{q, d} / [d]_q!$ characterized over arbitrary commutative rings by the characteristic-free step recurrence $[d + 1]_q \gamma_{d + 1} = \gamma_d (x - q^d y)$ with $\gamma_0 = 1$. Over rings where $q$-factorials $[d]_q!$ are invertible (such as algebras over the localization $S_q(R)^{-1} R[X]$ away from the monic regular submonoid $S_q(R)$ generated by polynomial $q$-factorials $[d]_X!$), twisted $q$-divided powers admit a canonical realization together with $(q - 1)^d$-scaled $q$-Hodge divided powers $\eta_q^d(x - y) = (q - 1)^d \widetilde{\gamma}_q^d(x - y)$ and generate the rank-$1$ $q$-divided power and $q$-Hodge subalgebras.

**Main declarations**

- `QAnalogue.IsTwistedQDividedPowerSeq`: `Prop`-valued mixin class asserting that $\gamma : \mathbb{N} \to D$ satisfies $\gamma_0 = 1$ and $[d + 1]_q \gamma_{d + 1} = \gamma_d (x - q^d y)$, together with factorial recovery `QAnalogue.IsTwistedQDividedPowerSeq.qFactorial_mul` and uniqueness `QAnalogue.IsTwistedQDividedPowerSeq.eq_of_isRegular` over $[d]_q!$-regular rings.
- `QAnalogue.qFactorialSubmonoid`: the multiplicative submonoid $S_q(R) \subseteq R[X]$ generated by all polynomial $q$-factorials $[d]_X!$, whose elements are monic and regular.
- `QAnalogue.twistedQDividedPower`: the canonical twisted $q$-divided power $\widetilde{\gamma}_q^d(x - y) = ([d]_q!)^{-1} (x - y)_{q, d}$ (totalized via `Ring.inverse`), satisfying Cauchy's twisted $q$-Vandermonde addition `QAnalogue.twistedQDividedPower_sub_add`, product linearization `QAnalogue.twistedQDividedPower_mul_twistedQDividedPower`, classical $q = 1$ specialization to `DividedPowers.OfInvertibleFactorial.dpow`, and compatibility with `QAnalogue.polyQDeriv`.
- `QAnalogue.qHodgeDividedPower`: the $(q - 1)^d$-scaled $q$-Hodge divided power $\eta_q^d(x - y) = (q - 1)^d \widetilde{\gamma}_q^d(x - y)$, its Pochhammer and factorial clearances, unit-Pochhammer bridge `QAnalogue.sub_one_pow_mul_ringInverse_qPochhammer_mul_qFallingFactorial`, and product linearization `QAnalogue.qHodgeDividedPower_mul_qHodgeDividedPower`.
- `QAnalogue.rankOneQPDSubalgebra`, `QAnalogue.rankOneQHodgeSubalgebra`, `QAnalogue.rankOneQPDSubalgebra_toSubmodule_eq_span`: the rank-$1$ $q$-divided power and $q$-Hodge $R$-subalgebras inside an $R$-algebra $D$, their inclusion relation when $q \in D^{q\text{-}\mathrm{pd}}_R(x, y)$, and $R$-linear generation over $R[y]$.

**Literature-linked results**

- *theorem, exact match* — Twisted q-divided power sequences, q-factorial multiplicative set, twisted and q-Hodge divided powers, and rank-1 q-PD / q-Hodge subalgebras. (6 declarations; Scholze 2017; Bhatt & Scholze 2022)
- *theorem, exact match* — Multiplicative multiplication rules for twisted and q-Hodge divided powers and spanning/inclusion theorems for rank-1 q-PD envelopes. (5 declarations; Scholze 2017; Bhatt & Scholze 2022)

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Scholze 2017](https://doi.org/10.5802/afst.1563), *Canonical q-deformations in arithmetic geometry*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*


### Twisted $q$-Falling Factorials and Algebraic $q$-Derivatives

`PaperLib.RingTheory.HabiroRing.QFallingFactorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QFallingFactorial.lean) · 48 public theorems · 5 definitions · 871 lines

In $q$-de Rham cohomology and prismatic cohomology over $\mathbb{Z}[q]$, ordinary powers $(x - y)^d$ deform to characteristic-free twisted $q$-falling factorials $(x - y)_{q, d} = \prod_{i = 0}^{d - 1} (x - q^i y)$, while the formal derivative deforms to the algebraic Jackson $q$-derivative $\partial_{q, X}$ intertwined with the $q$-scaling endomorphism $\sigma_q(X) = q X$. This module develops the algebraic identities of twisted $q$-falling factorials, polynomial $q$-scaling and Jackson $q$-derivatives, univariate polynomial lifts of $(x - y)_{q, d}$ in both variables, $q$-Newton basis inversion, Cauchy's twisted $q$-Vandermonde addition formula, and product linearization.

**Main declarations**

- `QAnalogue.qFallingFactorial`: the twisted $q$-falling factorial $(x - y)_{q, d} = \prod_{i = 0}^{d - 1} (x - q^i y)$ over a commutative ring.
- `QAnalogue.qFallingFactorial_eq_sum_qBinom`, `QAnalogue.pow_eq_sum_qFallingFactorial`: Gauss's $q$-binomial expansion of $(x - y)_{q, n}$ and the inverse $q$-Newton basis expansion of $x^m$ around $y$.
- `QAnalogue.polyQScale`, `QAnalogue.polyQDeriv`: the $q$-scaling $A$-algebra endomorphism $\sigma_q : A[X] \to_{\mathrm{Alg}} A[X]$ and the algebraic Jackson $q$-derivative $\partial_{q, X} : A[X] \to_A A[X]$.
- `QAnalogue.one_sub_mul_X_mul_polyQDeriv`, `QAnalogue.polyQDeriv_mul`, `QAnalogue.polyQDeriv_mul'`: the fundamental difference relation $(1 - q) X \partial_{q, X}(f) = f - \sigma_q(f)$ and the twisted $q$-Leibniz rules.
- `QAnalogue.polyQFallingFactorialX`, `QAnalogue.polyQFallingFactorialY`, `QAnalogue.polyQDeriv_polyQFallingFactorialX_succ`, `QAnalogue.polyQDeriv_polyQFallingFactorialY_succ`: univariate polynomial lifts of $(x - y)_{q, d}$ in the first and second variables and their Jackson $q$-derivatives.
- `QAnalogue.qBinom_mul_qBinom_add`, `QAnalogue.qFallingFactorial_sub_add`, `QAnalogue.qFallingFactorial_pow_mul_self`, `QAnalogue.qFallingFactorial_mul_qFallingFactorial`: the three-term Gaussian $q$-binomial identity, Cauchy's twisted $q$-Vandermonde addition formula, shifted diagonal evaluation, and product linearization.

**Literature-linked results**

- *theorem, exact match* — Twisted q-falling factorials, q-scaling endomorphism, and algebraic Jackson q-derivative on polynomials. (5 declarations; Kac & Cheung 2002; Scholze 2017)
- *theorem, exact match* — Finite q-binomial expansion of (x - y)_{q,d}, twisted Leibniz rule, q-derivative lowering formula, and multiplication law. (5 declarations; Kac & Cheung 2002; Scholze 2017)

**Sources**: [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Scholze 2017](https://doi.org/10.5802/afst.1563), *Canonical q-deformations in arithmetic geometry*


### The $q$-Lucas Theorem and Cyclotomic Divisibility of $q$-Binomial Coefficients

`PaperLib.RingTheory.HabiroRing.QLucas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QLucas.lean) · 14 public theorems · 1 definitions · 1,133 lines

This module proves the characteristic-free $q$-Lucas congruence (Fray 1967, Olive 1965, Désarménien 1982, Cai 2001, Hu–Sun 2001) for the universal polynomial Gaussian $q$-binomial coefficients `QAnalogue.polyQBinom` modulo the $n$-th cyclotomic polynomial `Polynomial.cyclotomic n R`, over an arbitrary commutative ring `R`: \[ \binom{a n + b}{c n + d}_X \equiv \binom{a}{c} \binom{b}{d}_X \pmod{\Phi_n(X)} \qquad (a, c \in \mathbb{N},\ 0 \le b, d &lt; n). \] We first prove the evaluation identity at any primitive $n$-th root of unity $\zeta$ in a field via the $q$-binomial theorem (`QAnalogue.qFallingFactorial_eq_sum_qBinom`), deduce divisibility in $\mathbb{Z}[X]$ from $\Phi_n(X) = \mathrm{minpoly}_{\mathbb{Z}}(\zeta)$, and transfer to every commutative ring $R$ by base change along $\mathbb{Z} \to R$.

**Main declarations**

- `QAnalogue.qBinom_mul_add_of_isPrimitiveRoot`: $q$-Lucas evaluation identity at any primitive $n$-th root of unity in a field.
- `QAnalogue.cyclotomic_dvd_polyQBinom_mul_add_sub`: characteristic-free $q$-Lucas congruence modulo $\Phi_n(X)$ in $R[X]$.
- `QAnalogue.cyclotomic_dvd_polyQBinom_mul_sub_ite`, `QAnalogue.cyclotomic_dvd_polyQBinom_mul_add_one_sub`, `QAnalogue.cyclotomic_dvd_polyQBinom_two_mul_add_one_sub`, `QAnalogue.cyclotomic_dvd_polyQBinom_mul_sub_one_mul`: cyclotomic congruences for $\binom{a n}{k}_X$, $\binom{a n + 1}{k}_X$, $\binom{2 n + 1}{k}_X$, and $\binom{a n - 1}{j - 1}_X$.
- `QAnalogue.laurentQBinom`: signed-upper-index Gaussian $q$-binomial coefficient in `LaurentPolynomial R`, with full API and `QAnalogue.cyclotomic_toLaurent_dvd_laurentQBinom_mul_add_sub`.
- `QAnalogue.polyQInt_dvd_polyQInt_mul_polyQBinom_two_mul`: $q$-ballot divisibility $[k]_X \mid [d]_X \binom{2 k}{k + d}_X$ in $R[X]$ for $1 \le d \le k$.

**Literature-linked results**

- *theorem, exact match* — Signed-integer-indexed Gaussian q-binomial coefficient in the Laurent polynomial ring R[T; T⁻¹]. (1 declaration; Fray 1967; Sagan 1992; Liu & Petrov 2020)
- *theorem, exact match* — Primitive-root and characteristic-free cyclotomic q-Lucas congruences for natural and signed-integer q-binomial coefficients. (3 declarations; Fray 1967; Sagan 1992; Liu & Petrov 2020)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Fray 1967](https://doi.org/10.1215/s0012-7094-67-03452-7), *Congruence properties of ordinary and q-binomial coefficients*; [Sagan 1992](https://doi.org/10.1016/0001-8708(92)90046-n), *Congruence properties of q-analogs*; [Liu & Petrov 2020](https://doi.org/10.1016/j.aam.2020.102003), *Congruences on sums of q-binomial coefficients*


### Characteristic-Free Gaussian $q$-Multinomial Coefficients

`PaperLib.RingTheory.HabiroRing.QMultinomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HabiroRing/QMultinomial.lean) · 41 public theorems · 2 definitions · 585 lines

Over an arbitrary semiring, Gaussian $q$-multinomial coefficients $\binom{a_1 + \cdots + a_r}{a_1, \ldots, a_r}_q$ cannot be defined by dividing by $q$-factorials, since $[k]_q!$ vanishes at roots of unity and in positive characteristic. This module constructs characteristic-free $q$-multinomial coefficients recursively from Gaussian $q$-binomial coefficients, establishes their denominator-cleared $q$-factorial identity, append decomposition, specialization at $q = 1$, and full permutation invariance over any semiring, and proves monicity, regularity, and exact degree formulas for the universal polynomials $\binom{\sum l}{l}_X$ and their power substitutions $\binom{\sum l}{l}_{X^m}$.

**Main declarations**

- `QAnalogue.qMultinom`: characteristic-free Gaussian $q$-multinomial coefficient $\binom{a_1 + \cdots + a_r}{a_1, \ldots, a_r}_q$ over a semiring `A`.
- `QAnalogue.qMultinom_mul_prod_qFactorial`, `QAnalogue.qMultinom_append`, `QAnalogue.qMultinom_one_left_mul_prod_factorial`, `QAnalogue.qMultinom_perm`, `QAnalogue.qMultinom_reverse`: denominator-cleared $q$-factorial identity, list-append decomposition, $q = 1$ specialization, and permutation invariance.
- `QAnalogue.polyQMultinom`: universal polynomial $q$-multinomial coefficient $\binom{\sum l}{l}_X \in R[X]$ over a semiring `R`.
- `QAnalogue.monic_polyQBinom`, `QAnalogue.isRegular_polyQBinom`, `QAnalogue.natDegree_polyQBinom`, `QAnalogue.monic_polyQMultinom`, `QAnalogue.isRegular_polyQMultinom`, `QAnalogue.natDegree_polyQMultinom`, `QAnalogue.two_mul_natDegree_polyQMultinom`, `QAnalogue.monic_qMultinom_X_pow`, `QAnalogue.natDegree_qMultinom_X_pow`: monicity, regularity (under additive cancellation), and exact degree formulas for polynomial $q$-binomial and $q$-multinomial coefficients.
- `QAnalogue.qMultinom_X_pow_eight_one_two`, `QAnalogue.qMultinom_X_pow_eight_one_one_one`, `QAnalogue.qMultinom_X_pow_four_one_two`, `QAnalogue.not_monic_qMultinom_X_pow_zero`: concrete polynomial witnesses and sharpness of $m > 0$ for monicity of $\binom{\sum l}{l}_{X^m}$.

**Literature-linked results**

- *theorem, exact match* — Recursive denominator-free Gaussian q-multinomial coefficients and universal polynomial lift. (2 declarations; Andrews 1984; Gasper & Rahman 2004)
- *theorem, exact match* — Factorial product identity, full permutation symmetry, monicity, and exact degree 2 deg = (∑ a_i)² - ∑ a_i². (4 declarations; Andrews 1984; Gasper & Rahman 2004)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*; [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*


