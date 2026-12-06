# Dirichlet Character

Area `PaperLib.NumberTheory.DirichletCharacter` of DeepMind's PaperLib: 16 modules, 646 public theorems, 124 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BombieriPrimeSum` | 13 | Bombieri's Prime-Sum Sieve Bound Under Exceptional Real Zeros |
| `Decomposition` | 75 | Exact-Divisor Splitting, Chinese Remainder Multiplicativity, and Atkin–Lehner Twists |
| `GaussSum` | 27 | Twisted Multiplicativity and Reduction of General Dirichlet Gauss Sums |
| `HalfIntervalSum` | 19 | Half-Interval Coprime Sums and Berndt's $L(2, \chi_D)$ Character Sum Formula |
| `IsNestedPeriodicMatrix/Basic` | 83 | Nested Periodic Matrices, Complex Conjugate Pair Sums, and Periodic Transforms |
| `JacobiSum` | 34 | Composite-Modulus Jacobi Sums and Gauss–Jacobi Factorization |
| `NonPrincipalKernel` | 7 | Non-Principal Dirichlet Character Exponential Kernel |
| `OddSquareSum` | 35 | Smoothed Odd-Squarefree Sums, Vertical Jacobi Characters, and Möbius–Pólya–Vinogradov Bounds |
| `PoissonSummation` | 15 | Poisson Summation for Primitive Characters, Discrete Large Sieve, and Siegel's Lower Bound |
| `PrimitiveCount` | 64 | Conductor Stratification and Möbius Enumeration of Primitive Dirichlet Characters |
| `QuadraticFamily` | 80 | Quadratic Families of Odd Squarefree Conductors and Katz–Sarnak $n$-Level Densities |
| `QuadraticPrimeSum` | 35 | Smoothed Quadratic Prime Character Sums Under the Generalized Riemann Hypothesis |
| `QuadraticSmoothSum` | 9 | Soundararajan's Smoothed Odd-Squarefree Quadratic Character Sum Asymptotic |
| `RamanujanPrimePower` | 49 | Prime-Power Evaluation, Triangle Bounds, and $p$-Euler Factor Series for Ramanujan Sums |
| `RamanujanSum` | 53 | Ramanujan Sums, Kluyver–Ramanujan Expansion, and Hölder's Formula |
| `RealPrimitive` | 48 | Quasiperiods, Real-Valued Primitive Characters, Fundamental Discriminants, and Root Numbers |

### Bombieri's Prime-Sum Sieve Bound Under Exceptional Real Zeros

`PaperLib.NumberTheory.DirichletCharacter.BombieriPrimeSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/BombieriPrimeSum.lean) · 13 public theorems · 4 definitions · 1,190 lines

Unconditional explicit upper bounds on prime sums twisted by a nonprincipal primitive quadratic Dirichlet character `χ mod q` having a real zero `β ∈ (1 / 2, 1)` of `L(s, χ)`:

1. **Unweighted prime-reciprocal sieve bound**: for `x ≥ y ≥ C₁ q ^ B₁`, `∑_{y ≤ p ≤ x} (1 + Re(χ(p))) / p ≤ C₀ min{1, 1 - β} (log(x / y) + 1)`, proved by dyadic decomposition combining Chebyshev's prime bound in the non-exceptional regime with the Deuring–Selberg quadratic-field prime sieve (`PaperLib.NumberTheory.ClassFieldHecke.HeckeAnalytic.deuring_prime_dyadic_bound_rat`) applied to the primitive ray class character of `ℚ` attached to `χ`.
2. **Bombieri's log-squared weighted prime sum**: for `η > 0`, `K ≥ 1`, and `N₀ = exp(K / (300 η)) ≥ C₁ q ^ B₁`, `N₁ = exp(40 K / η)`, `∑_{N₀ ≤ p ≤ N₁} p⁻¹ (log p)² (1 + Re(χ(p)) p^{β - 1})² ≤ C_B (K³ / η²) min{1, (1 - β) / η}`.
3. **Base cases and sharpness**: positivity and linear `(1 - β) log p` upper bound when `χ(p) = -1`, non-vanishing constant `½ (log 2)²` at the ramified prime `p = 2` for the primitive quadratic character `χ₈ mod 8`, and absence of `(1 - β)` suppression for the principal character `χ₀ mod 1`.

**Main declarations**

- `DirichletCharacter.exists_bombieri_prime_sum_bounds`: existential form of Bombieri's unweighted and weighted prime-sum sieve bounds under a real zero `β ∈ (1 / 2, 1)`.
- `DirichletCharacter.bombieriThresholdConst`, `DirichletCharacter.bombieriThresholdExp`, `DirichletCharacter.bombieriPrimeSumConst`, `DirichletCharacter.bombieriWeightedPrimeSumConst`, `DirichletCharacter.bombieri_one_add_char_prime_sum_le`, `DirichletCharacter.bombieri_weighted_prime_sum_le`: named constants and projections.
- `DirichletCharacter.one_add_char_rpow_pos_and_le_of_eq_neg_one`: local suppression bound `0 < 1 + Re(χ(p)) p^{β - 1} ≤ (1 - β) log p` when `χ(p) = -1`.
- `DirichletCharacter.ramified_prime_two_kronecker_eight_const`: ramified prime `p = 2` witness for the primitive quadratic character `χ₈ mod 8`.
- `DirichletCharacter.principal_char_one_add_eq_two`: principal character `χ₀ mod 1` witness.

**Literature-linked results**

- *theorem, close match* — Proves unweighted and weighted upper bounds proportional to min(1, 1 - beta) on prime sums of 1 + Re(chi(p)) under a real zero beta of L(s, chi). (3 declarations; Friedlander & Iwaniec 2010; Iwaniec & Sarnak 2000; Hoffstein & Lockhart 1994; Bombieri 1965)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Cojocaru & Murty 2005](https://doi.org/10.1017/cbo9780511615993), *An Introduction to Sieve Methods and Their Applications*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Iwaniec & Sarnak 2000](https://doi.org/10.1007/s11856-000-1275-9), *The non-vanishing of central values of automorphic L-functions and Landau-Siegel zeros*; [Bombieri 1965](https://doi.org/10.1112/s0025579300005313), *On the large sieve*; [Hoffstein & Lockhart 1994](https://doi.org/10.2307/2118543), *Coefficients of Maass Forms and the Siegel Zero*


### Exact-Divisor Splitting, Chinese Remainder Multiplicativity, and Atkin–Lehner Twists

`PaperLib.NumberTheory.DirichletCharacter.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/Decomposition.lean) · 75 public theorems · 15 definitions · 973 lines

This module develops the multiplicative decomposition theory of $R$-valued Dirichlet characters modulo $N \in \mathbb{N}$ over an arbitrary commutative monoid with zero $R$:

1. **Exact-divisor components and equivalence**: for $Q \parallel N$ (`TauCeti.Nat.IsExactDivisor`), restricting $\chi$ along the unit embeddings from $(\mathbb{Z}/N\mathbb{Z})^\times \simeq (\mathbb{Z}/Q\mathbb{Z})^\times \times (\mathbb{Z}/(N/Q)\mathbb{Z})^\times$ defines `DirichletCharacter.exactDivisorFst` and `DirichletCharacter.exactDivisorSnd`, assembling into `DirichletCharacter.exactDivisorMulEquiv` and recovering `TauCeti.primeToPart` on primitive characters.
2. **Chinese Remainder product and equivalence**: for coprime $m, n \in \mathbb{N}$, `DirichletCharacter.chineseRemainderProd` forms $\chi_1 \boxtimes \chi_2$ modulo $mn$, agrees with `DirichletCharacter.mul` along $\mathrm{lcm}(m, n) = mn$, evaluates as $(a, b) \mapsto \chi_1(a)\,\chi_2(b)$ along `(ZMod.chineseRemainder h).symm` across all residues (including non-units), and upgrades to `DirichletCharacter.chineseRemainderMulEquiv`.
3. **Conductor and primitivity factorization**: for $Q \parallel N$, the component conductors equal $\gcd(f(\chi), Q)$ and $\gcd(f(\chi), N / Q)$ and multiply to $f(\chi)$, characterizing primitivity of $\chi$ and yielding multiplicativity of conductors and primitivity across coprime moduli for both `DirichletCharacter.chineseRemainderProd` and `DirichletCharacter.mul`.
4. **Atkin–Lehner partial character involution**: precomposing on units with `TauCeti.Nat.IsExactDivisor.unitsInvPart` defines `DirichletCharacter.atkinLehner`, inverting the $Q$-component while fixing the $(N/Q)$-component, parity, factoring divisors, conductors, and primitivity, with composite-level fixed and non-fixed primitive witnesses at $N = 15$, $Q = 5$.

**Main declarations**

- `DirichletCharacter.exactDivisorFst`, `DirichletCharacter.exactDivisorSnd`, `DirichletCharacter.exactDivisorMulEquiv`: exact-divisor character components and splitting.
- `DirichletCharacter.chineseRemainderProd`, `DirichletCharacter.chineseRemainderMulEquiv`: Chinese Remainder character product and equivalence across coprime moduli.
- `DirichletCharacter.conductor_exactDivisorFst_mul_snd`, `DirichletCharacter.conductor_exactDivisorFst`, `DirichletCharacter.conductor_exactDivisorSnd`, `DirichletCharacter.isPrimitive_iff_exactDivisor`, `DirichletCharacter.conductor_chineseRemainderProd`, `DirichletCharacter.isPrimitive_chineseRemainderProd_iff`: conductor and primitivity splitting.
- `DirichletCharacter.atkinLehner`, `DirichletCharacter.conductor_atkinLehner`, `DirichletCharacter.factorsThrough_atkinLehner_iff`, `DirichletCharacter.isPrimitive_atkinLehner_iff`: Atkin–Lehner character involution.
- `DirichletCharacter.exists_atkinLehner_five_fifteen_eq`, `DirichletCharacter.exists_isPrimitive_and_atkinLehner_five_fifteen_eq`, `DirichletCharacter.exists_isPrimitive_and_atkinLehner_five_fifteen_ne`: composite-level witnesses at $N = 15$, $Q = 5$.

**Literature-linked results**

- *theorem, close match* — Proves preservation of conductor, factorization modulus, primitivity, and parity under Atkin-Lehner twists of Dirichlet characters. (5 declarations; Atkin & Lehner 1970; Montgomery & Vaughan 2006)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Atkin & Lehner 1970](https://doi.org/10.1007/bf01359701), *Hecke operators on Γ₀(m)*


### Twisted Multiplicativity and Reduction of General Dirichlet Gauss Sums

`PaperLib.NumberTheory.DirichletCharacter.GaussSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/GaussSum.lean) · 27 public theorems · 6 definitions · 960 lines

This module determines the shifted Dirichlet Gauss sums $g(\chi, e_{N, a}) = \sum_{x \in \mathbb{Z}/N\mathbb{Z}} \chi(x)\,e^{2\pi i a x / N}$ for arbitrary (possibly imprimitive) complex Dirichlet characters $\chi$ modulo $N \ge 1$ and arbitrary integer shifts $a \in \mathbb{Z}$:

1. **Twisted Chinese Remainder multiplicativity**: for coprime $m, n \ge 1$, $g(\chi_1 \boxtimes \chi_2, e_{mn, a}) = \chi_1(n)\,\chi_2(m)\,g(\chi_1, e_{m, a})\, g(\chi_2, e_{n, a})$, yielding twisted multiplicativity along exact divisors $Q \parallel N$.
2. **Complete reduction of general shifted Gauss sums**: writing $f = f(\chi)$, $q = N / f$, $g = \gcd(a, N)$, and $N_1 = N / g$, $g(\chi, e_{N, a})$ expands over $d \mid q$ with $(q / d) \mid a$, vanishes when $f \nmid N_1$, and reduces for $f \mid N_1$ to $\frac{\varphi(N)}{\varphi(N_1)}\,\mu(N_1 / f)\,\chi^\ast(N_1 / f)\,(\chi^\ast)^{-1}(a / g)\, g(\chi^\ast)$.
3. **Unshifted imprimitive Gauss sum formula and norm**: at $a = 1$, $g(\chi) = \mu(N / f)\,\chi^\ast(N / f)\,g(\chi^\ast)$, so $g(\chi) \neq 0$ iff $N / f$ is squarefree and coprime to $f$ (giving $\lvert g(\chi) \rvert = \sqrt{f}$), with composite imprimitive witnesses at $N = 12$ and $N = 8$.

**Main declarations**

- `DirichletCharacter.instNeZeroConductor`, `DirichletCharacter.instNeZeroDivConductor`: nonzero-modulus instances for $f(\chi)$ and $N / f(\chi)$.
- `DirichletCharacter.gaussSum_chineseRemainderProd_mulShift_stdAddChar`, `DirichletCharacter.gaussSum_chineseRemainderProd_stdAddChar`, `DirichletCharacter.gaussSum_mulShift_stdAddChar_eq_exactDivisorFst_mul_snd`, `DirichletCharacter.gaussSum_stdAddChar_eq_exactDivisorFst_mul_snd`: Chinese Remainder and exact-divisor multiplicativity of Gauss sums.
- `DirichletCharacter.gaussSum_mulShift_stdAddChar_intCast_eq_sum_divisors`, `DirichletCharacter.gaussSum_mulShift_stdAddChar_intCast_eq_zero_of_not_dvd`, `DirichletCharacter.gaussSum_mulShift_stdAddChar_intCast_of_dvd`, `DirichletCharacter.gaussSum_mulShift_stdAddChar_intCast_eq_ite`, `DirichletCharacter.gaussSum_mulShift_stdAddChar_eq_ite`, `DirichletCharacter.gaussSum_mulShift_stdAddChar_intCast_of_coprime_div_conductor`: complete reduction and Ramanujan-sum factorization of shifted Gauss sums.
- `DirichletCharacter.gaussSum_stdAddChar_eq_moebius_mul_primitiveCharacter`, `DirichletCharacter.gaussSum_stdAddChar_ne_zero_iff`, `DirichletCharacter.norm_gaussSum_stdAddChar_of_ne_zero`, `DirichletCharacter.norm_gaussSum_stdAddChar_eq_ite`, `DirichletCharacter.exists_imprimitive_twelve_gaussSum_ne_zero`, `DirichletCharacter.exists_imprimitive_eight_gaussSum_eq_zero`: unshifted imprimitive Gauss sums, norms, and composite-modulus witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves twisted multiplicativity of shifted Gauss sums, the Mobius reduction formula for imprimitive characters, and exact nonvanishing and norm formulas. (6 declarations; Montgomery & Vaughan 2006; Davenport 1980; Apostol 1976)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Half-Interval Coprime Sums and Berndt's $L(2, \chi_D)$ Character Sum Formula

`PaperLib.NumberTheory.DirichletCharacter.HalfIntervalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/HalfIntervalSum.lean) · 19 public theorems · 1 definitions · 974 lines

This module develops two complementary arithmetic theories on $[1, \lfloor n/2 \rfloor]$:

1. **Half-interval coprime integer sums (`Nat.halfIntervalCoprimeSum`)**: Defines $S(n) = \sum_{1 \le a \le \lfloor n/2 \rfloor,\, \gcd(a, n) = 1} a$ and establishes exact closed-form identities for $8 S(n)$ via Möbius inversion in every congruence class modulo $4$:
- for odd $n$: $8 S(n) = n \varphi(n) - \prod_{p \mid n} (1 - p)$;
- for $4 \mid n$: $8 S(n) = n \varphi(n)$;
- for $n > 2$ with $2 \mid n$ and $4 \nmid n$: $8 S(n) = n \varphi(n) - 2 \prod_{p \mid n} (1 - p)$ (sharp at $n = 2$);
- for any fundamental discriminant $D \neq 1$: $8 S(\lvert D \rvert) = \lvert D \rvert \varphi(\lvert D \rvert) - \mu(\lvert D \rvert) \varphi(\lvert D \rvert)$.
2. **Berndt's $L(2, \chi_D)$ formula (`DirichletCharacter.sum_Icc_half_kroneckerSym_mul`)**: For every positive fundamental discriminant $D > 1$ with primitive quadratic Kronecker character $\chi_D$, relates the weighted half-interval sum $\sum_{a=1}^{\lfloor D/2 \rfloor} \left(\frac{D}{a}\right) a$ to $L(2, \chi_D)$ via the $k = 2$ periodic Bernoulli Fourier expansion (`Bernoulli.hasSum_exp_div_intCast_pow`) evaluated at $a / D$ and $a / D + 1 / 2$ together with Cohen's discriminant Gauss sum theorem (`TauCeti.sum_kroneckerSym_mul_stdAddChar_mul_of_isFundamentalDiscr`), yielding exact evaluations of $L(2, \chi_5)$ and $L(2, \chi_8)$.

**Main declarations**

- `Nat.halfIntervalCoprimeSum`, `Nat.halfIntervalCoprimeSum_def`, `Nat.halfIntervalCoprimeSum_zero`, `Nat.halfIntervalCoprimeSum_one`, `Nat.halfIntervalCoprimeSum_two`: half-interval coprime sum and base-case simp rules.
- `Nat.eight_mul_halfIntervalCoprimeSum_of_odd`, `Nat.eight_mul_halfIntervalCoprimeSum_of_four_dvd`, `Nat.eight_mul_halfIntervalCoprimeSum_of_two_dvd_not_four_dvd`, `Nat.eight_mul_halfIntervalCoprimeSum_of_isFundamentalDiscr`: exact closed forms for `8 * halfIntervalCoprimeSum n`.
- `DirichletCharacter.LFunction_two_im_eq_zero`, `DirichletCharacter.LFunction_two_re_pos`, `DirichletCharacter.LFunction_two_eq_LSeries`, `DirichletCharacter.LFunction_two_eulerProduct_hasProd`: $L(2, \chi_D)$ analytic and Euler product API for `TauCeti.Multiquadratic.fundamentalDiscriminantCharCast ℂ D hD`.
- `DirichletCharacter.sum_Icc_half_kroneckerSym_mul`, `DirichletCharacter.sum_Icc_half_kroneckerSym_mul_re`: Berndt's $L(2, \chi_D)$ character sum formula for fundamental discriminants $D > 1$ in complex and real forms.
- `Nat.halfIntervalCoprimeSum_two_eq_one`, `Nat.halfIntervalCoprimeSum_nine`, `Nat.halfIntervalCoprimeSum_twelve`, `DirichletCharacter.LFunction_two_kronecker_five`, `DirichletCharacter.LFunction_two_kronecker_eight`: concrete positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves closed-form formulas for 8 S(n), Berndt's half-interval Kronecker character-sum identity, and exact values of L(2, chi_5) and L(2, chi_8). (5 declarations; Berndt 1976; Apostol 1976; Montgomery & Vaughan 2006)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Berndt 1976](https://doi.org/10.5169/seals-48188), *Classical theorems on quadratic residues*


### Nested Periodic Matrices, Complex Conjugate Pair Sums, and Periodic Transforms

`PaperLib.NumberTheory.DirichletCharacter.IsNestedPeriodicMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/IsNestedPeriodicMatrix/Basic.lean) · 83 public theorems · 45 definitions · 947 lines

Foundational definitions, index sets, and algebraic identities for Nested Periodic Matrices (NPMs), Complex Conjugate Pair Sums (CCPS), Complex Conjugate Periodic Transforms (CCPT), and Orthogonal CCPT (OCCPT):

1. **Coprime residue sets and divisor-totient equivalences**: `NestedPeriodicMatrix.coprimeSet` ($U_L$), `NestedPeriodicMatrix.strictCoprimeHalfSet` ($\hat{U}_L$), `NestedPeriodicMatrix.upperCoprimeHalfSet` ($\tilde{U}_L$), `NestedPeriodicMatrix.ccpsIndexSet`, ordered divisor and coprime embeddings `NestedPeriodicMatrix.divisorOrderEmb`, `NestedPeriodicMatrix.coprimeOrderEmb`, `NestedPeriodicMatrix.halfCoprimeOrderEmb`, and the canonical divisor-totient index equivalence `NestedPeriodicMatrix.divisorIndexEquiv` ($\sum_{d \mid N} \varphi(d) = N$).
2. **Periodic extensions and Nested Periodic Matrix (NPM) structure**: `NestedPeriodicMatrix.extendPeriodic`, `NestedPeriodicMatrix.signalMinimalPeriod`, `NestedPeriodicMatrix.assembleNPM`, `NestedPeriodicMatrix.IsNestedPeriodicMatrix`, `NestedPeriodicMatrix.divisorSubspace`, and a non-degenerate $N = 2$ witness.
3. **DFT, circular downshift, Ramanujan sequence, and RPT primitives**: `NestedPeriodicMatrix.dftAtom`, `NestedPeriodicMatrix.dftVec`, `NestedPeriodicMatrix.dftSynthMatrix`, `NestedPeriodicMatrix.dftAnalysis`, `NestedPeriodicMatrix.circDownshift`, `NestedPeriodicMatrix.ramanujanSeq`, `NestedPeriodicMatrix.ccsSubspace`, `NestedPeriodicMatrix.dftNPMBlock`, `NestedPeriodicMatrix.dftNPMMatrix`, `NestedPeriodicMatrix.rptBlock`, and `NestedPeriodicMatrix.rptMatrix`.
4. **Complex Conjugate Pair Sums (`ccps1` and `ccps2`)**: `NestedPeriodicMatrix.ccpsScale`, `NestedPeriodicMatrix.ccps1`, `NestedPeriodicMatrix.ccps2`, `NestedPeriodicMatrix.ccps1Vec`, `NestedPeriodicMatrix.ccps2Vec`, and `NestedPeriodicMatrix.ccpsSubspace`.
5. **CCPT and OCCPT transforms and circular convolution**: `NestedPeriodicMatrix.ccsFreqAt`, `NestedPeriodicMatrix.ccpt1GenBlock`, `NestedPeriodicMatrix.ccpt1Block`, `NestedPeriodicMatrix.ccpt1Matrix`, `NestedPeriodicMatrix.ccpt2GenBlock`, `NestedPeriodicMatrix.ccpt2Block`, `NestedPeriodicMatrix.ccpt2Matrix`, `NestedPeriodicMatrix.occptGenBlock`, `NestedPeriodicMatrix.occptBlock`, `NestedPeriodicMatrix.occptMatrix`, `NestedPeriodicMatrix.occptColWeight`, `NestedPeriodicMatrix.occptCoeff0`, `NestedPeriodicMatrix.occptCoeff1`, `NestedPeriodicMatrix.occptSynth`, and `NestedPeriodicMatrix.circConv`.

**Main declarations**

- `NestedPeriodicMatrix.coprimeSet`, `NestedPeriodicMatrix.strictCoprimeHalfSet`, `NestedPeriodicMatrix.upperCoprimeHalfSet`, `NestedPeriodicMatrix.ccpsIndexSet`, `NestedPeriodicMatrix.card_coprimeSet`, `NestedPeriodicMatrix.two_mul_card_strictCoprimeHalfSet`, `NestedPeriodicMatrix.card_strictCoprimeHalfSet`.
- `NestedPeriodicMatrix.divisorOrderEmb`, `NestedPeriodicMatrix.sum_totient_divisorOrderEmb`, `NestedPeriodicMatrix.divisorIndexEquiv`, `NestedPeriodicMatrix.coprimeOrderEmb`, `NestedPeriodicMatrix.halfCoprimeOrderEmb`.
- `NestedPeriodicMatrix.extendPeriodic`, `NestedPeriodicMatrix.signalMinimalPeriod`, `NestedPeriodicMatrix.assembleNPM`, `NestedPeriodicMatrix.IsNestedPeriodicMatrix`, `NestedPeriodicMatrix.divisorSubspace`, `NestedPeriodicMatrix.exists_isNestedPeriodicMatrix_nontrivial`.
- `NestedPeriodicMatrix.dftAtom`, `NestedPeriodicMatrix.dftVec`, `NestedPeriodicMatrix.dftSynthMatrix`, `NestedPeriodicMatrix.dftAnalysis`, `NestedPeriodicMatrix.circDownshift`, `NestedPeriodicMatrix.ramanujanSeq`, `NestedPeriodicMatrix.ccsSubspace`, `NestedPeriodicMatrix.dftNPMBlock`, `NestedPeriodicMatrix.dftNPMMatrix`, `NestedPeriodicMatrix.rptBlock`, `NestedPeriodicMatrix.rptMatrix`.
- `NestedPeriodicMatrix.ccpsScale`, `NestedPeriodicMatrix.ccps1`, `NestedPeriodicMatrix.ccps2`, `NestedPeriodicMatrix.ccps1Vec`, `NestedPeriodicMatrix.ccps2Vec`, `NestedPeriodicMatrix.ccpsSubspace`.
- `NestedPeriodicMatrix.ccsFreqAt`, `NestedPeriodicMatrix.exists_ccsFreqAt_pair`, `NestedPeriodicMatrix.ccpt1GenBlock`, `NestedPeriodicMatrix.ccpt1Block`, `NestedPeriodicMatrix.ccpt1Matrix`, `NestedPeriodicMatrix.ccpt2GenBlock`, `NestedPeriodicMatrix.ccpt2Block`, `NestedPeriodicMatrix.ccpt2Matrix`, `NestedPeriodicMatrix.occptGenBlock`, `NestedPeriodicMatrix.occptBlock`, `NestedPeriodicMatrix.occptMatrix`, `NestedPeriodicMatrix.occptColWeight`, `NestedPeriodicMatrix.occptCoeff0`, `NestedPeriodicMatrix.occptCoeff1`, `NestedPeriodicMatrix.occptSynth`, `NestedPeriodicMatrix.circConv`.

**Literature-linked results**

- *theorem, close match* — Establishes totient cardinalities of coprime index sets, orthogonal CCPT column weights, circular convolution formulas, and nontrivial Nested Periodic Matrix witnesses. (4 declarations; Tenneti & Vaidyanathan 2015; Vaidyanathan 2014; Vaidyanathan 2014)

**Sources**: [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Sivaramakrishnan 2018](https://doi.org/10.1201/9781315139463), *Classical Theory of Arithmetic Functions*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Tenneti & Vaidyanathan 2015](https://doi.org/10.1109/tsp.2015.2434318), *Nested Periodic Matrices and Dictionaries: New Signal Representations for Period Estimation*; [Vaidyanathan 2014](https://doi.org/10.1109/tsp.2014.2331617), *Ramanujan Sums in the Context of Signal Processing-Part I: Fundamentals*; [Vaidyanathan 2014](https://doi.org/10.1109/tsp.2014.2331624), *Ramanujan Sums in the Context of Signal Processing-Part II: FIR Representations and Applications*


### Composite-Modulus Jacobi Sums and Gauss–Jacobi Factorization

`PaperLib.NumberTheory.DirichletCharacter.JacobiSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/JacobiSum.lean) · 34 public theorems · 10 definitions · 929 lines

This module develops the theory of Jacobi sums $J(\chi, \psi) = \sum_{x \in \mathbb{Z}/N\mathbb{Z}} \chi(x)\,\psi(1 - x)$ for Dirichlet characters modulo an arbitrary positive integer $N$ (`[NeZero N]`):

1. **Chinese Remainder multiplicativity and unit-inversion symmetry**: across coprime moduli $m$ and $n$, `jacobiSum` factors multiplicatively under `DirichletCharacter.chineseRemainderProd` and splits along exact divisors $Q \parallel N$ into its `exactDivisorFst` and `exactDivisorSnd` components; for every $\chi \in \mathcal{X}(R, N)$, $J(\chi, \chi^{-1}) = \chi(-1)\,J(1, \chi^{-1})$.
2. **Principal Jacobi sum and Nagell's simultaneous-unit totient**: $J(1, 1)$ counts residues $x \in \mathbb{Z}/N\mathbb{Z}$ such that both $x$ and $1 - x$ are units, evaluates at prime powers $p^k$ ($k \ge 1$) to $p^{k - 1}(p - 2)$, factors over $p \in N.\mathrm{primeFactors}$ as $\prod_{p \mid N} p^{v_p(N) - 1}(p - 2)$, and vanishes in characteristic zero if and only if $N$ is even.
3. **Composite-modulus Gauss–Jacobi factorization, Möbius evaluations, and norm**: over any integral domain $R$, when $\chi \psi$ is primitive modulo $N$, the additive convolution $\sum_{x \in \mathbb{Z}/N\mathbb{Z}} \chi(x)\,\psi(t - x)$ vanishes at every non-unit $t \notin (\mathbb{Z}/N\mathbb{Z})^\times$, yielding $g(\chi \psi, e)\,J(\chi, \psi) = g(\chi, e)\, g(\psi, e)$ for every additive character $e$. Consequently, for primitive $\chi$, $J(1, \chi) = \mu(N)$ and $J(\chi, \chi^{-1}) = \chi(-1)\,\mu(N)$; when $\chi$, $\psi$, and $\chi \psi$ are all primitive modulo $N$, $J(\chi, \psi)\,J(\chi^{-1}, \psi^{-1}) = N$ and (over $\mathbb{C}$) $\lVert J(\chi, \psi) \rVert = \sqrt{N}$, witnessed at composite moduli $N = 9$, $12$, $15$, and $35$.

**Main declarations**

- `DirichletCharacter.jacobiSum_eq_sum_units`, `DirichletCharacter.jacobiSum_chineseRemainderProd`, `DirichletCharacter.jacobiSum_eq_exactDivisorFst_mul_snd`: unit-group expansion, Chinese Remainder multiplicativity, and exact-divisor splitting of Jacobi sums.
- `DirichletCharacter.jacobiSum_inv_right`, `DirichletCharacter.jacobiSum_inv_left`: universal unit-inversion symmetry $J(\chi, \chi^{-1}) = \chi(-1)\,J(1, \chi^{-1})$.
- `DirichletCharacter.jacobiSum_one_one_eq_card_filter`, `DirichletCharacter.jacobiSum_one_one_prime_pow`, `DirichletCharacter.card_isUnit_and_isUnit_one_sub`, `DirichletCharacter.jacobiSum_one_one`, `DirichletCharacter.jacobiSum_one_one_int`, `DirichletCharacter.jacobiSum_one_one_eq_zero_iff`, `DirichletCharacter.jacobiSum_one_one_int_eq_zero_iff`: counting characterization, prime-power evaluation, prime-factor product formula, and parity vanishing criterion for $J(1, 1)$.
- `DirichletCharacter.sum_mul_sub_of_isUnit`, `DirichletCharacter.sum_mul_sub_eq_zero_of_isPrimitive_mul`, `DirichletCharacter.gaussSum_mul_jacobiSum_of_isPrimitive_mul`, `DirichletCharacter.jacobiSum_eq_gaussSum_mul_gaussSum_div_of_isPrimitive_mul`: unit-fiber scaling, non-unit convolution vanishing, and composite-modulus Gauss–Jacobi factorization.
- `DirichletCharacter.IsPrimitive.jacobiSum_one_right`, `DirichletCharacter.jacobiSum_one_right_of_isPrimitive`, `DirichletCharacter.jacobiSum_inv_right_of_isPrimitive`: Möbius evaluations $J(1, \chi) = \mu(N)$ and $J(\chi, \chi^{-1}) = \chi(-1)\,\mu(N)$ for primitive characters.
- `DirichletCharacter.jacobiSum_mul_jacobiSum_inv_of_isPrimitive_addChar`, `DirichletCharacter.jacobiSum_mul_jacobiSum_inv_of_isPrimitive`, `DirichletCharacter.star_jacobiSum`, `DirichletCharacter.conj_jacobiSum`, `DirichletCharacter.norm_jacobiSum_sq_of_isPrimitive`, `DirichletCharacter.norm_jacobiSum_of_isPrimitive`: inverse product, complex conjugation, and $\sqrt{N}$ norm evaluation when $\chi$, $\psi$, and $\chi \psi$ are primitive, together with composite-modulus witnesses at $N = 9, 12, 15, 35$.

**Literature-linked results**

- *theorem, close match* — Proves Chinese Remainder and exact-divisor multiplicativity for composite-modulus Jacobi sums and proves |J(chi, psi)| = sqrt(N) when chi, psi, and chi * psi are primitive. (5 declarations; Ireland & Rosen 1990; Montgomery & Vaughan 2006)

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Non-Principal Dirichlet Character Exponential Kernel

`PaperLib.NumberTheory.DirichletCharacter.NonPrincipalKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/NonPrincipalKernel.lean) · 7 public theorems · 1 definitions · 327 lines

This module defines and evaluates the normalized non-principal Dirichlet character exponential kernel modulo `L`, $$K(L, N_0, k) := \frac{1}{\varphi(L)} \sum_{\substack{\psi \bmod L \\ \psi \neq 1}} \psi(N_0) \sum_{u \in (\mathbb{Z}/L\mathbb{Z})^\times} \overline{\psi(u)}\,e_L(k u),$$ where $e_L(x) = e^{2\pi i x / L}$ is the standard additive character on `ZMod L`. Under standard Lean axioms (in namespace `PaperLib.DirichletCharacter`), we establish its degenerate vanishing for `L = 0, 1, 2` and non-coprime shifts `(L, N_0)`, its closed-form evaluation in terms of a complex exponential and Ramanujan's integer sum `ZMod.intRamanujanSum`, the uniform norm bound `≤ 2`, and periodicity modulo `L` in `k`.

**Main definitions**

- `PaperLib.DirichletCharacter.nonPrincipalExpKernel`: normalized sum over non-principal Dirichlet characters modulo `L` weighted against `ZMod.stdAddChar` at shift `k`.

**Main results**

- `PaperLib.DirichletCharacter.nonPrincipalExpKernel_zero_left`, `PaperLib.DirichletCharacter.nonPrincipalExpKernel_one_left`, `PaperLib.DirichletCharacter.nonPrincipalExpKernel_two_left`: vanishing at moduli `L = 0, 1, 2`.
- `PaperLib.DirichletCharacter.nonPrincipalExpKernel_eq_zero_of_not_coprime`: vanishing whenever `¬ Nat.Coprime L N₀`.
- `PaperLib.DirichletCharacter.nonPrincipalExpKernel_eq_exp_sub_ramanujanSum`: closed-form identity `K(L, N₀, k) = exp(2π i k N₀ / L) - c_L^ℤ(k) / φ(L)` for `L ≥ 1` and `Coprime L N₀`.
- `PaperLib.DirichletCharacter.norm_nonPrincipalExpKernel_le`: uniform bound `‖K(L, N₀, k)‖ ≤ 2`.
- `PaperLib.DirichletCharacter.nonPrincipalExpKernel_add_mul_left`: periodicity in `k` modulo `L`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


### Smoothed Odd-Squarefree Sums, Vertical Jacobi Characters, and Möbius–Pólya–Vinogradov Bounds

`PaperLib.NumberTheory.DirichletCharacter.OddSquareSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/OddSquareSum.lean) · 35 public theorems · 6 definitions · 1,004 lines

Develops smoothed sums over odd squarefree conductors $d \ge 1$, explicit Schwartz bump test functions supported in the dyadic window $(1, 2)$, odd-square Euler factors, vertical Jacobi Dirichlet characters modulo $2n$, and the Möbius squarefree decomposition and Pólya–Vinogradov imprimitive smoothed tail bounds under standard Lean axioms.

**Main definitions**

- `PaperLib.DirichletCharacter.oddSquarefreeSmoothSum`: smoothed sum $\sum_{d \text{ odd squarefree}} f(d)\,\Phi(d / X)$.
- `PaperLib.DirichletCharacter.schwartzBumpIooOneTwo`: explicit smooth nonnegative nonzero Schwartz bump function supported inside $(1, 2)$.
- `PaperLib.DirichletCharacter.oddSquareEulerFactor`: local Euler factor $\prod_{p \mid n} \frac{p}{p + 1}$.
- `PaperLib.DirichletCharacter.jacobiOddCharInt`, `PaperLib.DirichletCharacter.jacobiEvenChar`: integer Jacobi character modulo $n$ and induced complex quadratic Dirichlet character modulo $2n$.

**Main results**

- `PaperLib.DirichletCharacter.summable_oddSquarefreeSmoothSum_of_support_subset_Ioo`, `PaperLib.DirichletCharacter.oddSquarefreeSmoothSum_eq_sum_upTo_of_support_subset_Ioo`, `PaperLib.DirichletCharacter.oddSquarefreeSmoothSum_eq_sum_dyadic_of_support_subset_Ioo`, `PaperLib.DirichletCharacter.summable_oddSquarefree_mul_schwartz_of_poly_bound`: compact-support and polynomial-growth Schwartz summability for smoothed odd-squarefree series.
- `PaperLib.DirichletCharacter.integral_schwartz_pos_of_nonneg_of_ne_zero`, `PaperLib.DirichletCharacter.fourier_postcomp_ofReal_zero`, `PaperLib.DirichletCharacter.integral_schwartzBumpIooOneTwo_pos`: positivity and zero-frequency Fourier transform of real Schwartz weights.
- `PaperLib.DirichletCharacter.oddSquareEulerFactor_pos`, `PaperLib.DirichletCharacter.oddSquareEulerFactor_le_one`, `PaperLib.DirichletCharacter.jacobiEvenChar_natCast`, `PaperLib.DirichletCharacter.jacobiEvenChar_eq_one_iff_isSquare`: positivity of Euler factors and square characterization via `PaperLib.DirichletCharacter.jacobiEvenChar`.
- `PaperLib.DirichletCharacter.tsum_inv_add_sq_le`, `PaperLib.DirichletCharacter.tsum_inv_add_pow_four_le`, `PaperLib.DirichletCharacter.tsum_abs_schwartz_div_le`, `PaperLib.DirichletCharacter.sum_moebius_divisors_complex`, `PaperLib.DirichletCharacter.oddSquarefreeSmoothSum_ofReal_eq_double_tsum`, `PaperLib.DirichletCharacter.norm_tsum_imprimitive_mul_schwartz_le`: telescoping bounds, Möbius squarefree expansion, and Pólya–Vinogradov imprimitive tail bounds.

**Literature-linked results**

- *theorem, close match* — Proves square detection via vertical Jacobi characters, Mobius squarefree expansion of smoothed sums, and Polya-Vinogradov imprimitive tail bounds. (4 declarations; Soundararajan 2000; Montgomery & Vaughan 2006; Davenport 1980)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Soundararajan 2000](https://doi.org/10.2307/2661390), *Nonvanishing of Quadratic Dirichlet L-Functions at s = 1/2*


### Poisson Summation for Primitive Characters, Discrete Large Sieve, and Siegel's Lower Bound

`PaperLib.NumberTheory.DirichletCharacter.PoissonSummation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/PoissonSummation.lean) · 15 public theorems · 2 definitions · 971 lines

This module develops three core analytic tools for Dirichlet characters under standard Lean axioms:

1. **Poisson summation for primitive complex Dirichlet characters and Fourier tail decay**:
- `Real.exists_one_add_abs_pow_mul_norm_fourier_le`: rapid polynomial decay $(1 + \lvert x \rvert)^k \lVert \mathcal{F} f(x) \rVert \le C$ for smooth compactly supported functions $f : \mathbb{R} \to E$.
- `DirichletCharacter.tsum_mul_schwartz_eq_gaussSum_mul_tsum`: for a primitive character $\chi \pmod{q}$ ($q \ge 1$), smooth compactly supported $W : \mathbb{R} \to \mathbb{C}$, and $N > 0$, $\sum_{n \in \mathbb{Z}} \chi(n)\,W(n / N) = \frac{N\,\tau(\chi)}{q} \sum_{m \in \mathbb{Z}} \overline{\chi(m)}\,\mathcal{F} W(m N / q)$, together with its real-valued test function specialization `DirichletCharacter.tsum_mul_ofReal_schwartz_eq_gaussSum_mul_tsum`.
- `DirichletCharacter.exists_norm_tsum_fourier_tail_le`: quantitative Fourier tail bound $\sum_{\lvert m \rvert > M} \lVert \mathcal{F} W(m r) \rVert \le C\,r^{-A}\,\max(1, M)^{1 - A}$ for $A \ge 2$, $r > 0$, and $M \ge 0$.
2. **All-characters discrete large sieve inequality and divisor power bound**:
- `DirichletCharacter.sum_norm_sum_Icc_sq_le` and `DirichletCharacter.sum_norm_sum_subset_Icc_sq_le`: $\sum_{\chi \pmod{q}} \bigl\lvert \sum_{n \in s} a_n \chi(n) \bigr\rvert^2 \le (N + q) \sum_{\substack{n \in s \\ \gcd(n, q) = 1}} \lvert a_n \rvert^2$ for $s \subseteq [1, N]$.
- `Nat.exists_card_divisors_le_mul_rpow`: sub-polynomial divisor bound $\tau(n) \le C\,n^\sigma$ for every $\sigma > 0$ and $n \ge 1$.
3. **Siegel's lower bound on $L(1, \chi)$**:
- `DirichletCharacter.exists_pos_mul_rpow_le_LFunction_one_of_isQuadratic` and `DirichletCharacter.exists_pos_mul_rpow_le_LFunction_one_of_real`: for every $\varepsilon > 0$, there exists $C > 0$ such that every primitive quadratic (equivalently real-valued) complex Dirichlet character $\chi$ of modulus $q > 1$ satisfies $C\,q^{-\varepsilon} \le \mathrm{Re}\,L(1, \chi) \le \lVert L(1, \chi) \rVert$ and $\mathrm{Im}\,L(1, \chi) = 0$.
4. **Non-vacuity and sharpness witnesses**:
- Concrete witnesses at $q = 3$ and $q = 4$, divisor-bound sharpness at $\sigma = 0$, and sharpness of $1 < q$ in Siegel's lower bound at $q = 1$ (where $L(1, 1) = \zeta(1) < 0$).

**Main declarations**

- `Real.exists_one_add_abs_pow_mul_norm_fourier_le`
- `DirichletCharacter.tsum_mul_schwartz_eq_gaussSum_mul_tsum`
- `DirichletCharacter.tsum_mul_ofReal_schwartz_eq_gaussSum_mul_tsum`
- `DirichletCharacter.exists_norm_tsum_fourier_tail_le`
- `DirichletCharacter.sum_norm_sum_Icc_sq_le`
- `DirichletCharacter.sum_norm_sum_subset_Icc_sq_le`
- `Nat.exists_card_divisors_le_mul_rpow`
- `DirichletCharacter.exists_pos_mul_rpow_le_LFunction_one_of_isQuadratic`
- `DirichletCharacter.exists_pos_mul_rpow_le_LFunction_one_of_real`

**Literature-linked results**

- *theorem, exact match* — Proves twisted Poisson summation via Gauss sums, the discrete large sieve, the divisor bound d(n) &lt;&lt; n^epsilon, and Siegel's theorem L(1, chi) >>_epsilon q^(-epsilon). (6 declarations; Siegel 1935; Bombieri 1965; Davenport 1980; Montgomery & Vaughan 2006)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Siegel 1935](https://doi.org/10.4064/aa-1-1-83-86), *Über die Classenzahl quadratischer Zahlkörper*; [Bombieri 1965](https://doi.org/10.1112/s0025579300005313), *On the large sieve*


### Conductor Stratification and Möbius Enumeration of Primitive Dirichlet Characters

`PaperLib.NumberTheory.DirichletCharacter.PrimitiveCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/PrimitiveCount.lean) · 64 public theorems · 7 definitions · 739 lines

Every $R$-valued Dirichlet character $\chi$ at a positive modulus $N \ge 1$ (`[NeZero N]`) has a unique conductor $f(\chi) \mid N$ and arises by level-raising from a unique primitive character $\chi^\ast$ modulo $f(\chi)$. This module packages that canonical decomposition into a set bijection over the divisors of $N$ and establishes the enumeration theory of primitive Dirichlet characters via Möbius inversion and Chinese Remainder multiplicativity:

1. **Primitive character set, count, finite set, and arithmetic function**: defines `DirichletCharacter.primitiveSet`, `DirichletCharacter.primitiveCard`, `DirichletCharacter.primitiveFinset` (over integral domains), and the integer-valued arithmetic function `DirichletCharacter.intPrimitiveCardArithFun` alongside `ArithmeticFunction.totient`.
2. **Conductor stratification bijection and divisor-sum identity**: constructs `DirichletCharacter.conductorStratificationEquiv` over arbitrary commutative monoids with zero for $N \ge 1$, deducing $\sum_{d \mid N} \psi_{\mathrm{prim}}(R, d) = \lvert\mathcal{X}(R, N)\rvert$ over integral domains, $\sum_{d \mid N} \psi_{\mathrm{prim}}(R, d) = \varphi(N)$ when $R$ contains enough roots of unity of order $\exp((\mathbb{Z}/N\mathbb{Z})^\times)$, and its unconditional specialization to $R = \mathbb{C}$.
3. **Möbius formula, coprime multiplicativity, and prime-power closed forms**: proves $\Psi_{\mathrm{prim}} \ast \zeta = \varphi$ and $\Psi_{\mathrm{prim}} = \varphi \ast \mu$ in `ArithmeticFunction ℤ`, restricts `DirichletCharacter.chineseRemainderMulEquiv` to `DirichletCharacter.primitiveChineseRemainderEquiv` to obtain coprime multiplicativity of `DirichletCharacter.primitiveCard` over any commutative monoid with zero, and derives the exact prime and prime-power formulas $\psi_{\mathrm{prim}}(\mathbb{C}, p) = p - 2$ and $\psi_{\mathrm{prim}}(\mathbb{C}, p^k) = \varphi(p^k) - \varphi(p^{k-1}) = p^{k-2}(p - 1)^2$ for $k \ge 2$.
4. **Existence characterization and composite witnesses**: establishes the equivalence (`iff`s and `List.TFAE`) between existence of a primitive complex Dirichlet character modulo $N \ge 1$, positivity $\psi_{\mathrm{prim}}(\mathbb{C}, N) > 0$, $N \not\equiv 2 \pmod{4}$, and $v_2(N) \neq 1$, together with explicit composite-modulus evaluations at $N = 6, 12, 15$.

**Main declarations**

- `ArithmeticFunction.totient`, `ArithmeticFunction.isMultiplicative_totient`: Euler's totient function packaged in `ArithmeticFunction ℕ`.
- `DirichletCharacter.primitiveSet`, `DirichletCharacter.primitiveCard`, `DirichletCharacter.primitiveFinset`, `DirichletCharacter.intPrimitiveCardArithFun`: primitive character subset, cardinality, finite set, and integer arithmetic function.
- `DirichletCharacter.conductorStratificationEquiv`, `DirichletCharacter.sum_divisors_primitiveCard`, `DirichletCharacter.sum_divisors_primitiveCard_eq_totient`, `DirichletCharacter.sum_divisors_primitiveCard_complex`: conductor stratification equivalence and divisor-sum identities.
- `DirichletCharacter.intPrimitiveCardArithFun_mul_zeta`, `DirichletCharacter.intPrimitiveCardArithFun_eq_totient_mul_moebius`, `DirichletCharacter.int_primitiveCard_complex_eq_sum_moebius_mul_totient`, `DirichletCharacter.int_primitiveCard_complex_eq_sum_moebius_div_mul_totient`: Dirichlet convolution and Möbius inversion formulas.
- `DirichletCharacter.primitiveChineseRemainderEquiv`, `DirichletCharacter.primitiveCard_mul_of_coprime`, `DirichletCharacter.isMultiplicative_intPrimitiveCardArithFun`, `DirichletCharacter.primitiveCard_complex_prime`, `DirichletCharacter.primitiveCard_complex_prime_pow`: Chinese Remainder multiplicativity and prime-power closed forms.
- `DirichletCharacter.exists_isPrimitive_complex_tfae`, `DirichletCharacter.exists_isPrimitive_complex_iff_mod_four_ne_two`, `DirichletCharacter.primitiveCard_complex_six`, `DirichletCharacter.primitiveCard_complex_twelve`, `DirichletCharacter.primitiveCard_complex_fifteen`: congruence characterization of moduli admitting primitive complex characters and composite witnesses.

**Literature-linked results**

- *theorem, close match* — Proves that primitive complex Dirichlet characters modulo N exist if and only if N is not congruent to 2 modulo 4, with explicit evaluations at N = 6, 12, 15. (4 declarations; Apostol 1976; Montgomery & Vaughan 2006; McCarthy 1986)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*


### Quadratic Families of Odd Squarefree Conductors and Katz–Sarnak $n$-Level Densities

`PaperLib.NumberTheory.DirichletCharacter.QuadraticFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/QuadraticFamily.lean) · 80 public theorems · 14 definitions · 816 lines

Constructs the quadratic Dirichlet character family $\{\chi_{8d}\}$ indexed by odd squarefree natural numbers $d$, together with its finite conductor windows, growing prime sums, Katz–Sarnak $n$-level densities, and consequences under standard Lean axioms of `GeneralizedRiemannHypothesis`.

**Main definitions**

- `PaperLib.DirichletCharacter.IsOddSquarefree`, `PaperLib.DirichletCharacter.oddSquarefreeUpTo`, `PaperLib.DirichletCharacter.oddSquarefreeDyadic`: odd squarefree integers and full/dyadic conductor windows.
- `PaperLib.DirichletCharacter.quadraticCharEight`: real primitive even quadratic Dirichlet characters $\chi_{8d}$ modulo $8d$ over arbitrary commutative rings.
- `PaperLib.DirichletCharacter.primesUpTo`, `PaperLib.DirichletCharacter.primeSumTerm`, `PaperLib.DirichletCharacter.primeSumOfFinset`, `PaperLib.DirichletCharacter.primeSumTrunc`, `PaperLib.DirichletCharacter.primeSumTsum`: growing explicit-formula prime sums over primes $p \le X^\sigma$ and over all primes.
- `PaperLib.DirichletCharacter.IsAdmissibleZeroTuple`, `PaperLib.DirichletCharacter.IsSignedAdmissibleZeroTuple`, `PaperLib.DirichletCharacter.admissibleZeroTuples`, `PaperLib.DirichletCharacter.katzSarnakNLevelDensity`: admissible zero tuples and Katz–Sarnak $n$-level densities.

**Main results**

- `PaperLib.DirichletCharacter.oddSquarefreeDyadic_nonempty_iff`, `PaperLib.DirichletCharacter.isFundamentalDiscr_eight_mul_iff`: exact characterization of nonempty dyadic odd-squarefree windows and fundamental discriminants $8d$.
- `PaperLib.DirichletCharacter.quadraticCharEight_intCast`, `PaperLib.DirichletCharacter.quadraticCharEight_prime_eq_legendreSym`, `PaperLib.DirichletCharacter.quadraticCharEight_isQuadratic`, `PaperLib.DirichletCharacter.quadraticCharEight_even`, `PaperLib.DirichletCharacter.conductor_quadraticCharEight`, `PaperLib.DirichletCharacter.isPrimitive_quadraticCharEight`, `PaperLib.DirichletCharacter.quadraticCharEight_ne_one`: Kronecker/Legendre evaluations, quadraticity, even parity, conductor $8d$, primitivity, and non-principality of $\chi_{8d}$.
- `PaperLib.DirichletCharacter.summable_primeSumTerm_of_support_le`, `PaperLib.DirichletCharacter.primeSumTsum_eq_primeSumTrunc`, `PaperLib.DirichletCharacter.primeSumTrunc_eq_of_le`: compact-support summability, exact truncation, and stabilization of prime sums.
- `PaperLib.DirichletCharacter.card_admissibleZeroTuples`, `PaperLib.DirichletCharacter.katzSarnakNLevelDensity_zero`, `PaperLib.DirichletCharacter.katzSarnakNLevelDensity_one`, `PaperLib.DirichletCharacter.katzSarnakNLevelDensity_nonneg`, `PaperLib.DirichletCharacter.katzSarnakNLevelDensity_even_neg`, `PaperLib.DirichletCharacter.katzSarnakNLevelDensity_const_one`: combinatorial and structural identities for $n$-level densities.
- `PaperLib.DirichletCharacter.riemannHypothesis_quadraticCharEight_of_grh`, `PaperLib.DirichletCharacter.criticalStrip_zero_eq_half_add_im_mul_I_of_grh`, `PaperLib.DirichletCharacter.quadraticCharEight_LFunction_ne_zero_of_half_lt_re_of_grh`, `PaperLib.DirichletCharacter.quadraticCharEight_LFunction_pos_of_grh`, `PaperLib.DirichletCharacter.quadraticCharEight_LFunction_nonneg_half_of_grh`: critical-line zero localization and real-axis positivity under `GeneralizedRiemannHypothesis`.

**Literature-linked results**

- *theorem, close match* — Establishes critical-line zero localization and positivity/nonvanishing of L(s, chi_(8d)) under GRH. (4 declarations; Katz & Sarnak 1999; Rubinstein 2001; Gao 2014; Soundararajan 2000)

**Sources**: [Katz & Sarnak 1999](https://doi.org/10.1090/coll/045), *Random Matrices, Frobenius Eigenvalues, and Monodromy*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Katz & Sarnak 1999](https://doi.org/10.1090/s0273-0979-99-00766-1), *Zeroes of zeta functions and symmetry*; [Rubinstein 2001](https://doi.org/10.1215/s0012-7094-01-10916-2), *Low-lying zeros of L-functions and random matrix theory*; [Gao 2014](https://doi.org/10.1093/imrn/rns261), *n-Level Density of the Low-lying Zeros of Quadratic Dirichlet L-Functions*; [Entin, Roditty-Gershon & Rudnick 2013](https://doi.org/10.1007/s00039-013-0241-8), *Low-lying Zeros of Quadratic Dirichlet L-Functions, Hyper-elliptic Curves and Random Matrix Theory*; [Soundararajan 2000](https://doi.org/10.2307/2661390), *Nonvanishing of Quadratic Dirichlet L-Functions at s = 1/2*


### Smoothed Quadratic Prime Character Sums Under the Generalized Riemann Hypothesis

`PaperLib.NumberTheory.DirichletCharacter.QuadraticPrimeSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/QuadraticPrimeSum.lean) · 35 public theorems · 4 definitions · 1,339 lines

Develops the dyadic smooth bump weight `dyadicBumpIooOneTwo` supported on $(1, 2)$ and equal to $1$ on $[5/4, 7/4]$, evaluates the Mellin transform $\widehat{\Phi}(1)$ as the interval integral $\int_1^2 \Phi(t)\,dt$, defines the smoothed prime character sum `quadraticPrimeLogSum c Φ X` over odd primes $q$ twisted by $\chi_{8q}(c)$, and proves under `GeneralizedRiemannHypothesis` the asymptotic bound for general $C^2$ compactly supported test functions and for `dyadicBumpIooOneTwo`, together with concrete non-vacuity and cancellation witnesses, under standard Lean axioms.

**Main declarations**

- **Dyadic smooth bump function and Mellin evaluation**: `DirichletCharacter.dyadicBumpIooOneTwo`, `DirichletCharacter.dyadicBumpIooOneTwo_def`, `DirichletCharacter.dyadicBumpIooOneTwo_contDiff`, `DirichletCharacter.dyadicBumpIooOneTwo_nonneg`, `DirichletCharacter.dyadicBumpIooOneTwo_le_one`, `DirichletCharacter.support_dyadicBumpIooOneTwo`, `DirichletCharacter.dyadicBumpIooOneTwo_eq_one_of_mem_Icc`, `DirichletCharacter.dyadicBumpIooOneTwoSchwartz`, `DirichletCharacter.mellin_ofReal_eq_intervalIntegral`, `DirichletCharacter.mellin_dyadicBumpIooOneTwo_one`, `DirichletCharacter.half_le_integral_dyadicBumpIooOneTwo`, `DirichletCharacter.integral_dyadicBumpIooOneTwo_pos`.
- **Smoothed quadratic prime character sums**: `DirichletCharacter.quadraticPrimeLogSum`, `DirichletCharacter.quadraticPrimeLogSum_def`, `DirichletCharacter.quadraticPrimeLogSum_zero_weight`, `DirichletCharacter.quadraticPrimeLogSum_eq_zero_of_lt_three_halves`, `DirichletCharacter.quadraticPrimeLogSum_eq_sum_quadraticCharEight`, `DirichletCharacter.quadraticPrimeLogSum_eq_tsum`, `DirichletCharacter.summable_quadraticPrimeLogSum_term`.
- **Conditional GRH asymptotic**: `DirichletCharacter.exists_abs_quadraticPrimeLogSum_sub_le`, `DirichletCharacter.exists_abs_quadraticPrimeLogSum_dyadicBump_sub_le`.
- **Non-vacuity and cancellation witnesses**: `DirichletCharacter.quadraticPrimeLogSum_dyadicBump_one_two`, `DirichletCharacter.quadraticPrimeLogSum_dyadicBump_three_two`, `DirichletCharacter.quadraticPrimeLogSum_dyadicBump_seven_two`, `DirichletCharacter.mainTerm_dyadicBump_one_pos`, `DirichletCharacter.tendsto_quadraticPrimeLogSum_dyadicBump_div_one`, `DirichletCharacter.tendsto_quadraticPrimeLogSum_dyadicBump_div_three_zero`.

**Literature-linked results**

- *theorem, close match* — Proves GRH-conditional asymptotics separating square main terms (c = 1) from non-square cancellation (c = 3) for smoothed prime sums twisted by chi_(8q). (4 declarations; Rubinstein 2001; Gao 2014; Entin, Roditty-Gershon & Rudnick 2013; Soundararajan 2000)

**Sources**: [Katz & Sarnak 1999](https://doi.org/10.1090/coll/045), *Random Matrices, Frobenius Eigenvalues, and Monodromy*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Rubinstein 2001](https://doi.org/10.1215/s0012-7094-01-10916-2), *Low-lying zeros of L-functions and random matrix theory*; [Gao 2014](https://doi.org/10.1093/imrn/rns261), *n-Level Density of the Low-lying Zeros of Quadratic Dirichlet L-Functions*; [Entin, Roditty-Gershon & Rudnick 2013](https://doi.org/10.1007/s00039-013-0241-8), *Low-lying Zeros of Quadratic Dirichlet L-Functions, Hyper-elliptic Curves and Random Matrix Theory*; [Soundararajan 2000](https://doi.org/10.2307/2661390), *Nonvanishing of Quadratic Dirichlet L-Functions at s = 1/2*


### Soundararajan's Smoothed Odd-Squarefree Quadratic Character Sum Asymptotic

`PaperLib.NumberTheory.DirichletCharacter.QuadraticSmoothSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/QuadraticSmoothSum.lean) · 9 public theorems · 1 definitions · 1,095 lines

Establishes Soundararajan's smoothed odd-squarefree character sum asymptotic (Soundararajan, *Ann. of Math.* **152** (2000), Lemma 2.1) for the real primitive quadratic Dirichlet character family $\{\chi_{8d}\}$, together with explicit evaluations of the main term at $n = 1$ and $n = 9$ and non-square cancellation at $n = 3$.

**Main declarations**

- **Soundararajan's smoothed character sum asymptotic**: `DirichletCharacter.exists_abs_oddSquarefreeSmoothSum_quadraticCharEight_sub_le`, `DirichletCharacter.exists_abs_oddSquarefreeSmoothSum_quadraticCharEight_sub_riemannZeta_le`, `DirichletCharacter.exists_abs_oddSquarefreeSmoothSum_quadraticCharEight_sub_le_of_support_Ioo`.
- **Explicit evaluations and asymptotic limits**: `DirichletCharacter.oddSquareEulerFactor_nine`, `DirichletCharacter.mainTerm_schwartzBumpIooOneTwo_one_pos`, `DirichletCharacter.mainTerm_schwartzBumpIooOneTwo_nine_pos`, `DirichletCharacter.tendsto_oddSquarefreeSmoothSum_div_one`, `DirichletCharacter.tendsto_oddSquarefreeSmoothSum_div_nine`, `DirichletCharacter.tendsto_oddSquarefreeSmoothSum_div_three_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves Soundararajan's smoothed odd-squarefree quadratic character sum asymptotic, extracting positive main terms for squares n = 1, 9 and cancellation at n = 3. (6 declarations; Soundararajan 2000; Rubinstein 2001; Gao 2014)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Soundararajan 2000](https://doi.org/10.2307/2661390), *Nonvanishing of Quadratic Dirichlet L-Functions at s = 1/2*; [Rubinstein 2001](https://doi.org/10.1215/s0012-7094-01-10916-2), *Low-lying zeros of L-functions and random matrix theory*; [Gao 2014](https://doi.org/10.1093/imrn/rns261), *n-Level Density of the Low-lying Zeros of Quadratic Dirichlet L-Functions*


### Prime-Power Evaluation, Triangle Bounds, and $p$-Euler Factor Series for Ramanujan Sums

`PaperLib.NumberTheory.DirichletCharacter.RamanujanPrimePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/RamanujanPrimePower.lean) · 49 public theorems · 0 definitions · 636 lines

Develops triangle and Euler-totient bounds, exact prime-power evaluations via $p$-adic valuations, and general $p$-Euler factor telescoping sums and infinite series for `ZMod.ramanujanSum` and `ZMod.intRamanujanSum`:

1. **Triangle and totient bounds**: `‖ZMod.ramanujanSum N a‖ ≤ N.totient` (hence `≤ N`) and `|ZMod.intRamanujanSum N a| ≤ N.totient` (hence `≤ N`), with explicit equality and strict witnesses at `N = 4` and nonzero strict witness at `N = 12`.
2. **Prime-power evaluation and $p$-adic invariance**: divisibility evaluation of `c_{p^k}(a)` for all `a : ℤ` (`k ≥ 1`), $p$-adic invariance `c_{p^k}(a) = c_{p^k}(p^{v_p(a)})`, the `padicValNat` Hölder formula, and the three valuation regimes `k ≤ v_p(a)`, `k = v_p(a) + 1`, and `v_p(a) + 1 < k` for `a ≠ 0`.
3. **General $p$-Euler factor telescoping sums and infinite series**: for any ring `R`, `f : ℕ → R`, prime `p`, and `a ≠ 0`, `f (p ^ k) * c_{p^k}(a)` vanishes for `k > v_p(a) + 1` and telescopes via $\varphi(p^{k+1}) + p^k = p^{k+1}$ to `∑ k ∈ Finset.Iic (padicValNat p a), (p ^ k : R) * (f (p ^ k) - f (p ^ (k + 1)))`, yielding unconditional `HasSum`, `Summable`, `tsum`, and `Tendsto` formulas over topological rings `R` (plus `ℂ` specializations) and `a = 0` divergence in `ℂ`.

**Main declarations**

- Bounds & witnesses: `ZMod.norm_ramanujanSum_le_totient`, `ZMod.norm_ramanujanSum_le`, `ZMod.abs_intRamanujanSum_le_totient`, `ZMod.abs_intRamanujanSum_le`, `ZMod.exists_norm_ramanujanSum_eq_totient_and_lt_totient`, `ZMod.exists_abs_intRamanujanSum_eq_totient_and_lt_totient`, `ZMod.norm_ramanujanSum_twelve_two`.
- Prime-power formulas: `ZMod.intRamanujanSum_prime_pow_ite_dvd`, `ZMod.ramanujanSum_prime_pow_ite_dvd`, `ZMod.intRamanujanSum_prime_pow_eq_padicValNat`, `ZMod.intRamanujanSum_prime_pow_eq_holder_padicValNat`, `ZMod.intRamanujanSum_prime_pow_of_le_padicValNat`, `ZMod.intRamanujanSum_prime_pow_succ_padicValNat`, `ZMod.intRamanujanSum_prime_pow_of_gt_succ_padicValNat`, `ZMod.intRamanujanSum_prime_pow_ite_padicValNat` (and `ZMod.ramanujanSum_prime_pow_*`).
- Euler-factor series: `ZMod.mul_intRamanujanSum_prime_pow_eq_zero_of_gt`, `ZMod.sum_Iic_mul_intRamanujanSum_prime_pow_eq_*`, `ZMod.sum_range_mul_intRamanujanSum_prime_pow_eq_*`, `ZMod.hasSum_mul_intRamanujanSum_prime_pow`, `ZMod.summable_mul_intRamanujanSum_prime_pow`, `ZMod.tsum_mul_intRamanujanSum_prime_pow_*`, `ZMod.tendsto_sum_range_mul_intRamanujanSum_prime_pow` (with `ZMod.ramanujanSum` complex corollaries), and `ZMod.not_summable_intRamanujanSum_prime_pow_zero`, `ZMod.not_summable_ramanujanSum_prime_pow_zero`.

**Literature-linked results**

- *theorem, close match* — Proves |c_N(a)| &lt;= phi(N), telescoping partial sums, and exact p-Euler factor series expansions for Ramanujan sums over prime powers. (6 declarations; McCarthy 1986; Sivaramakrishnan 2018; Hardy & Wright 2008)

**Sources**: [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Sivaramakrishnan 2018](https://doi.org/10.1201/9781315139463), *Classical Theory of Arithmetic Functions*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*


### Ramanujan Sums, Kluyver–Ramanujan Expansion, and Hölder's Formula

`PaperLib.NumberTheory.DirichletCharacter.RamanujanSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/RamanujanSum.lean) · 53 public theorems · 5 definitions · 799 lines

This module develops Ramanujan's trigonometric sum $c_N(a) = g(1, e_{N, a}) = \sum_{u \in (\mathbb{Z}/N\mathbb{Z})^\times} e^{2\pi i a u / N}$ on `ZMod N` alongside its combinatorial integer divisor-sum counterpart $c_N^{\mathbb{Z}}(a) = \sum_{d \mid \gcd(a, N)} d\,\mu(N / d) \in \mathbb{Z},$ establishing basic symmetries, divisor-sum orthogonality, the Kluyver–Ramanujan identity $c_N(a) = c_N^{\mathbb{Z}}(a)$ (hence integrality and coprime Möbius evaluation), modulus multiplicativity across coprime levels, Hölder's closed-form formula $c_N(a) = \mu\!\left(\frac{N}{\gcd(a, N)}\right) \frac{\varphi(N)}{\varphi(N / \gcd(a, N))},$ and the convolution idempotence and Carmichael–Parseval $\ell^2$ identities over `ZMod N`.

**Main declarations**

- `ZMod.ramanujanSum`, `ZMod.ramanujanSum_def`, `ZMod.ramanujanSum_eq_sum_units`, `ZMod.ramanujanSum_eq_sum_coprime`: Ramanujan's trigonometric sum $c_N(a)$ defined as the shifted principal Dirichlet Gauss sum `gaussSum 1 (ZMod.stdAddChar.mulShift a)`, together with its unit and coprime-representative expansions.
- `ZMod.intRamanujanSum`, `ZMod.intRamanujanSum_def`, `ZMod.intRamanujanSum_zero_left`, `ZMod.intRamanujanSum_one_left`: integer divisor-sum expansion $c_N^{\mathbb{Z}}(a)$.
- `ZMod.ramanujanSum_zero`, `ZMod.ramanujanSum_modOne`, `ZMod.ramanujanSum_unit_mul`, `ZMod.ramanujanSum_mul_unit`, `ZMod.ramanujanSum_neg`, `ZMod.star_ramanujanSum`, `ZMod.conj_ramanujanSum`, `ZMod.ramanujanSum_im`, `ZMod.dft_one_dirichletCharacter`: basic symmetries, reality, and discrete Fourier transform identification on `ZMod N`.
- `ZMod.sum_divisors_ramanujanSum`, `ZMod.sum_divisors_attach_ramanujanSum`, `ZMod.sum_divisors_intRamanujanSum`: divisor-sum orthogonality $\sum_{d \mid N} c_d(a) = N \mathbf{1}_{N \mid a}$.
- `ZMod.ramanujanSum_intCast_eq_intRamanujanSum`, `ZMod.ramanujanSum_natCast_eq_intRamanujanSum`, `ZMod.ramanujanSum_eq_intRamanujanSum_val`, `ZMod.ramanujanSum_of_isUnit`, `ZMod.ramanujanSum_one`, `DirichletCharacter.gaussSum_one_stdAddChar`: Kluyver–Ramanujan identity, integrality, and evaluation at units.
- `ZMod.intRamanujanSum_mul_of_coprime`, `ZMod.ramanujanSum_mul_of_coprime`: multiplicativity in coprime moduli.
- `ZMod.intRamanujanSum_eq_holder`, `ZMod.ramanujanSum_intCast_eq_holder`, `ZMod.ramanujanSum_natCast_eq_holder`, `ZMod.ramanujanSum_eq_holder`, `ZMod.ramanujanSum_prime`: Hölder's closed-form formula (using `Nat.totient_dvd_of_dvd`) and prime-modulus specialization.
- `ZMod.sum_ramanujanSum_mul_sub`, `ZMod.sum_ramanujanSum_sq`, `ZMod.sum_norm_ramanujanSum_sq`, `ZMod.sum_ramanujanSum`: convolution idempotence, Carmichael–Parseval identity, and complete residue-system sum, accompanied by composite-modulus witnesses at $N = 12$.

**Literature-linked results**

- *theorem, exact match* — Proves the Kluyver-Ramanujan divisor-sum identity, Holder's totient-Mobius evaluation, Parseval norm-squared sum, and identification with shifted principal Gauss sums. (6 declarations; Hardy & Wright 2008; Apostol 1976; McCarthy 1986; Vaidyanathan 2014)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [McCarthy 1986](https://doi.org/10.1007/978-1-4613-8620-9), *Introduction to Arithmetical Functions*; [Sivaramakrishnan 2018](https://doi.org/10.1201/9781315139463), *Classical Theory of Arithmetic Functions*; [Vaidyanathan 2014](https://doi.org/10.1109/tsp.2014.2331617), *Ramanujan Sums in the Context of Signal Processing-Part I: Fundamentals*


### Quasiperiods, Real-Valued Primitive Characters, Fundamental Discriminants, and Root Numbers

`PaperLib.NumberTheory.DirichletCharacter.RealPrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DirichletCharacter/RealPrimitive.lean) · 48 public theorems · 3 definitions · 901 lines

Classical infrastructure for Dirichlet character quasiperiods, real-valued (quadratic) complex characters, the Kronecker–fundamental discriminant classification of primitive quadratic characters, and Gauss's sign determination for global root numbers:

1. **Quasiperiods and conductors**: `DirichletCharacter.IsQuasiperiod χ d` encodes a positive integer $d$ modulo which $\chi$ is invariant on integers coprime to $n$ (without requiring $d \mid n$). For $n \ne 0$, `IsQuasiperiod χ d ↔ 0 < d ∧ χ.conductor ∣ d`, intersecting with $d \mid n$ recovers `FactorsThrough`, and the conductor is the least quasiperiod (`TFAE`).
2. **Real-valued / quadratic complex characters**: 5-way `TFAE` for `MulChar.IsQuadratic` modulo any $n \in \mathbb{N}$ ($\chi^{-1} = \chi$, conjugation invariance, real values, `{0, 1, -1}`).
3. **Kronecker–fundamental discriminant classification**: over any commutative ring $R$ with $2 \ne 0$ and any $q \ne 0$, every primitive quadratic $\chi \in \mathcal{X}(R, q)$ (including $q = 1$, $D = 1$) corresponds uniquely to `χ.associatedFundamentalDiscr := if χ.Even then q else -q`, a fundamental discriminant with $|D| = q$ and $\chi(n) = (D / n)$ for all $n \in \mathbb{Z}$.
4. **Gauss's sign determination and root numbers**: using `TauCeti.gaussSum_kroneckerChar_stdAddChar_of_isFundamentalDiscr`, every primitive quadratic complex $\chi$ modulo $q \ne 0$ satisfies $\tau(\chi) = i^{a(\chi)} q^{1/2}$ and $\varepsilon(\chi) = 1$, alongside `‖χ.rootNumber‖ = 1` for arbitrary primitive $\chi$.
5. **Witnesses**: positive witnesses at $q = 1, 3, 4, 8$ (even and odd), plus negative/sharpness witnesses at $q = 4$ (imprimitive principal character, quasiperiod $3 \nmid 4$, $\varepsilon = 0$) and $q = 5$ (primitive odd quartic character, non-real, $\varepsilon \ne 1$).

**Main declarations**

- `IsQuasiperiod`, `isQuasiperiod_def`, `isQuasiperiod_iff`, `isQuasiperiod_self`, `isQuasiperiod_conductor`, `conductor_dvd_of_isQuasiperiod`, `isPrimitive_iff_forall_isQuasiperiod`, `isPrimitive_tfae_quasiperiod`.
- `isQuadratic_iff_inv_eq_self`, `isQuadratic_iff_forall_conj_eq`, `isQuadratic_iff_forall_im_eq_zero`, `im_apply_eq_zero_of_isQuadratic`, `isQuadratic_tfae`.
- `associatedFundamentalDiscr`, `associatedFundamentalDiscr_def`, `natAbs_associatedFundamentalDiscr`, `pos_associatedFundamentalDiscr_iff_even`, `neg_associatedFundamentalDiscr_iff_odd`, `sign_associatedFundamentalDiscr`, `isFundamentalDiscr_associatedFundamentalDiscr`, `apply_intCast_eq_kroneckerSym`, `eq_changeLevel_kroneckerChar_associatedFundamentalDiscr`, `associatedFundamentalDiscr_unique`, `existsUnique_isFundamentalDiscr_of_isPrimitive_of_isQuadratic`.
- `norm_rootNumber_of_isPrimitive`, `rootNumber_kroneckerChar_eq_one`, `gaussSum_eq_I_pow_mul_sqrt_of_isQuadratic_of_isPrimitive`, `rootNumber_eq_one_of_isQuadratic_of_isPrimitive`.

**Literature-linked results**

- *theorem, exact match* — Identifies the conductor as the least quasiperiod and proves Gauss's theorem that every primitive real quadratic (and Kronecker) Dirichlet character has global root number 1. (4 declarations; Davenport 1980; Montgomery & Vaughan 2006; Ireland & Rosen 1990)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


