# Legendre Symbol

Area `PaperLib.NumberTheory.LegendreSymbol` of DeepMind's PaperLib: 23 modules, 712 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CubicCharacterSum` | 20 | Legendre Cubic Character Sums over Finite Fields |
| `Eisenstein` | 23 | Eisenstein's Sine Product Formula and Modulo-$3$ Character Identities |
| `GaussSum` | 31 | Primitive-Root Square Sums, Quadratic Gauss Sums, and Cohen's Discriminant Gauss Sum Theorem |
| `JacobiSymbol` | 22 | Signed Jacobi Reciprocity and Complete Polynomial Jacobi Character Sums |
| `KroneckerReciprocity` | 35 | Signed Odd Parts, Uniqueness, and General Quadratic Reciprocity for the Kronecker Symbol |
| `LegendreMoments` | 29 | Power Moments of Legendre Elliptic Frobenius Traces |
| `PaleyClique` | 37 | Paley Graphs, Monochromatic Square-Difference Sets, and Ramsey Logarithmic Bounds |
| `PaleyCliques` | 12 | Four-Clique Counts of Paley Graphs (Evans–Pulham–Sheehan Theorem) |
| `PaleySeidel` | 35 | The Paley Seidel Adjacency Matrix and Its Spectral Norm |
| `PaleySquareClique` | 32 | Clique Numbers of Square-Order Paley Graphs |
| `PaleySrg` | 8 | Strongly Regular Parameters, Edge Count, and Triangle Count of Paley Graphs |
| `PaleyTwoSquares` | 13 | Two-Squares Uniqueness for Primes Congruent to `1` Modulo `4` |
| `PartialSumRange` | 85 | Legendre Symbol Partial Sums, Exact DFT Variance, Range Bounds, and Prefix-Sum Recurrences |
| `PrimePowerSquares` | 11 | Squares Modulo Prime Powers and Polynomial Congruence Roots |
| `QuadraticCovering` | 4 | Quadratic Residue Covering Sets Modulo Almost All Primes |
| `QuadraticDiffSum` | 20 | Quadratic Polynomial Character Sums over Finite Fields |
| `QuadraticResiduePattern` | 31 | Conrad's Quadratic Residue Pattern Equidistribution Bound |
| `QuadraticWeilBound` | 11 | The Weil Bound for Quadratic Character Sums over Finite Fields |
| `RedeiSymbol` | 88 | Rédei–Amano Triple Quadratic Residue Symbols and Reciprocity |
| `SarkozyConjecture` | 58 | Finite-Field Roots-of-Unity Finsets, Sumset Decompositions, and Sárközy's Conjecture |
| `Stepanov` | 43 | Stepanov Auxiliary Polynomials, Character Multiplicity Bounds, and Square-Value Obstructions |
| `ZimmertSet` | 28 | Zimmert Sets for Bianchi Groups |
| `Zolotarev` | 36 | Zolotarev's Permutation-Sign Criterion and the Frobenius–Zolotarev Theorem |

### Legendre Cubic Character Sums over Finite Fields

`PaperLib.NumberTheory.LegendreSymbol.CubicCharacterSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/CubicCharacterSum.lean) · 20 public theorems · 1 definitions · 406 lines

This module develops division multiplicativity, $[-1, 1]$ value bounds, and ring-isomorphism invariance for the quadratic character on a finite field, together with the Legendre cubic character sum $S(d) = \sum_{s \in F} \chi_F(s(s - 1)(d s - 1))$, its degenerate evaluations at $d = 0$ and $d = 1$, its inversion law $S(d^{-1}) = \chi_F(d) S(d)$, supersingular vanishing $S(2) = 0$ when $|F| \equiv 3 \pmod{4}$, the symmetric double character-sum identity, and the discriminant-weighted expansion of $S(d)^2$.

**Main declarations**

- `mul_legendreCubic_eq_symm`: symmetric polynomial identity expressing $f_d(x) f_d(y)$ in terms of $x + y$ and $x y$ for $f_d(x) = x(x - 1)(d x - 1)$.
- `FiniteField.quadraticChar_div`, `FiniteField.quadraticChar_le_one`, `FiniteField.neg_one_le_quadraticChar`: division multiplicativity and $[-1, 1]$ value bounds for `quadraticChar F`.
- `FiniteField.quadraticChar_ringEquiv`, `FiniteField.quadraticCharFun_ringEquiv`: invariance of `quadraticChar` and `quadraticCharFun` under ring isomorphisms between finite fields.
- `FiniteField.legendreCubicCharSum`: the Legendre cubic character sum $\sum_{s \in F} \chi_F(s(s - 1)(d s - 1))$ over a finite field $F$, with unfolding lemma `FiniteField.legendreCubicCharSum_def` and ring-isomorphism invariance `FiniteField.legendreCubicCharSum_ringEquiv`.
- `FiniteField.legendreCubicCharSum_inv`, `FiniteField.quadraticChar_neg_one_of_card_mod_four_eq_three`, `FiniteField.legendreCubicCharSum_two_of_card_mod_four_eq_three`: inversion law at $d^{-1}$ and supersingular vanishing at $d = 2$ when $|F| \equiv 3 \pmod{4}$.
- `FiniteField.legendreCubicCharSum_zero`, `FiniteField.legendreCubicCharSum_one`: degenerate evaluations at $d = 0$ and $d = 1$ in odd characteristic.
- `FiniteField.sum_quadraticChar_mul_self_mul`, `FiniteField.sum_quadraticChar_mul_linear_of_ne_zero`, `FiniteField.sum_quadraticChar_mul_linear`: character sums of binary quadratic linear products $\sum_{u \in F} \chi_F(u(d u + c))$.
- `FiniteField.sum_quadraticChar_symm_inner`, `FiniteField.sum_sum_quadraticChar_symm_cubic`, `FiniteField.sum_prod_add_mul_eq_sum_one_add_quadraticChar_disc`, `FiniteField.legendreCubicCharSum_sq_eq_sum_disc`: inner and double symmetric character sums, elementary symmetric discriminant fiber formula, and square expansion of `legendreCubicCharSum`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Birch 1968](https://doi.org/10.1112/jlms/s1-43.1.57), *How the Number of Points of An Elliptic Curve Over a Fixed Prime Field Varies*


### Eisenstein's Sine Product Formula and Modulo-$3$ Character Identities

`PaperLib.NumberTheory.LegendreSymbol.Eisenstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/Eisenstein.lean) · 23 public theorems · 0 definitions · 515 lines

This module establishes Eisenstein's classical trigonometric product formula for the Legendre symbol modulo an odd prime $p$, together with its specializations modulo $3$, cyclotomic root-of-unity identities over arbitrary rings and fields, the complete three-cycle vanishing identity, and sharpness counterexamples showing necessity of the odd-prime and primitive-root hypotheses.

**Main declarations**

- `ZMod.legendreSym_eq_prod_sin`, `ZMod.legendreSym_eq_prod_sin_Icc`, `ZMod.legendreSym_eq_prod_sin_complex`, `ZMod.legendreSym_eq_prod_sin_Icc_complex`: Eisenstein's sine product formula for the Legendre symbol modulo an odd prime $p$.
- `ZMod.legendreSym_three_eq_ite`, `ZMod.legendreSym_three_eq_one_iff`, `ZMod.legendreSym_three_eq_neg_one_iff`, `ZMod.legendreSym_three_eq_zero_iff`, `ZMod.legendreSym_three_add_three`, `ZMod.legendreSym_three_neg`, `ZMod.legendreSym_three_cycle_sum`, `ZMod.legendreSym_three_eq_sin_div_sin`: modulo-$3$ Legendre symbol evaluations, periodicity, parity, cycle vanishing, and sine formula.
- `ZMod.legendreSym_three_mul_sub_sq_of_sq_add_add_one`, `ZMod.legendreSym_three_mul_sub_inv_of_sq_add_add_one`, `ZMod.legendreSym_three_eq_sub_inv_div_of_sq_add_add_one`, `IsPrimitiveRoot.legendreSym_three_eq_sub_inv`, `ZMod.legendreSym_three_eq_exp_sub_inv`, `ZMod.legendreSym_three_eq_exp_sub_star`: cyclotomic root-of-unity formulas for $\left(\frac{j}{3}\right)$ over rings, fields, and $\mathbb{C}$.
- `ZMod.legendreSym_five_two_eq_prod_sin`, `ZMod.legendreSym_three_eq_exp_sub_star_witness`, `ZMod.legendreSym_two_one_ne_prod_sin`, `ZMod.legendreSym_two_two_ne_prod_sin_Icc`, `ZMod.legendreSym_three_zmod_three_ne_sub_inv_div`: positive and sharpness witnesses.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lemmermeyer 2000](https://doi.org/10.1007/978-3-662-12893-0), *Reciprocity Laws*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Primitive-Root Square Sums, Quadratic Gauss Sums, and Cohen's Discriminant Gauss Sum Theorem

`PaperLib.NumberTheory.LegendreSymbol.GaussSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/GaussSum.lean) · 31 public theorems · 4 definitions · 971 lines

This module establishes Gauss's product evaluations for $\sum_{x=0}^{2r} \zeta^{x^2}$ at primitive $(2r+1)$-th roots of unity over arbitrary fields, defines the quadratic Gauss sum `ZMod.quadGaussSum` and proves Gauss's exact sign determination modulo odd integers, evaluates Legendre, odd-squarefree Jacobi, and dyadic (`ZMod.χ₄`, `ZMod.χ₈`, `ZMod.χ₈'`) character Gauss sums, classifies fundamental discriminants into the four signed odd-squarefree forms via `TauCeti.Multiquadratic.oddPrimeDiscriminant`, and proves Cohen's exact Gauss sum theorem $\tau(\chi_D) = D^{1/2}$ (together with its general shift formula) for `TauCeti.kroneckerChar` and `TauCeti.kroneckerSym`.

**Main declarations**

- `IsPrimitiveRoot.sum_pow_sq_eq_prod_odd`, `IsPrimitiveRoot.sum_pow_sq_eq_prod_Icc`: product evaluations of $\sum_{x=0}^{2r} \zeta^{x^2}$ at a primitive $(2r+1)$-th root of unity $\zeta$ in any field.
- `ZMod.quadGaussSum`, `ZMod.quadGaussSum_def`, `ZMod.quadGaussSum_eq_sum_stdAddChar`, `ZMod.conj_mul_quadGaussSum_of_odd`: quadratic Gauss sum $G(a, m)$ and its norm-square law for odd moduli.
- `ZMod.quadGaussSum_one_of_odd_eq_I_pow`, `ZMod.quadGaussSum_one_of_odd`, `ZMod.quadGaussSum_one_of_odd_eq_oddPrimeDiscriminant_cpow`: Gauss's exact sign determination for $G(1, m)$ at odd $m$.
- `ZMod.crtCrossMap`, `ZMod.crtCrossMap_def`, `ZMod.castHom_fst_crtCrossMap`, `ZMod.castHom_snd_crtCrossMap`, `ZMod.bijective_crtCrossMap`, `ZMod.stdAddChar_crtCrossMap`: CRT cross-product bijection `ZMod m₁ × ZMod m₂ → ZMod (m₁ * m₂)` and multiplicativity of `ZMod.stdAddChar`.
- `ZMod.sum_legendreSym_mul_stdAddChar_prime`, `ZMod.quadGaussSum_prime`, `ZMod.sum_legendreSym_mul_stdAddChar_prime_eq`, `ZMod.gaussSum_quadraticChar_stdAddChar`, `ZMod.sum_jacobiSym_mul_stdAddChar_of_squarefree`: exact Gauss sum evaluations for Legendre characters at odd primes and Jacobi symbols at odd squarefree moduli.
- `ZMod.sum_χ₄_mul_stdAddChar`, `ZMod.sum_χ₈_mul_stdAddChar`, `ZMod.sum_χ₈'_mul_stdAddChar`: explicit Gauss sums of the primitive dyadic quadratic characters modulo $4$ and $8$.
- `Int.IsFundamentalDiscr.exists_odd_squarefree_cases`, `Int.IsFundamentalDiscr.modEq_four`: four-branch classification of fundamental discriminants via `oddPrimeDiscriminant` and congruence modulo $4$.
- `TauCeti.sum_kroneckerSym_mul_stdAddChar_of_isFundamentalDiscr`, `TauCeti.gaussSum_kroneckerChar_stdAddChar_of_isFundamentalDiscr`, `TauCeti.sum_kroneckerSym_mul_stdAddChar_mul_of_isFundamentalDiscr`: Cohen's exact evaluation $(D : \mathbb{C})^{1/2}$ of the Kronecker Gauss sum of a fundamental discriminant $D$ and its general shift formula for all $a : \mathbb{Z}$.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lemmermeyer 2000](https://doi.org/10.1007/978-3-662-12893-0), *Reciprocity Laws*


### Signed Jacobi Reciprocity and Complete Polynomial Jacobi Character Sums

`PaperLib.NumberTheory.LegendreSymbol.JacobiSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/JacobiSymbol.lean) · 22 public theorems · 2 definitions · 386 lines

This module extends `TauCeti.NumberTheory.LegendreSymbol.JacobiSymbol` in two directions:

1. **Signed Jacobi reciprocity, prime-divisor squareness, and exponent periodicity** (`jacobiSym`): companion signed quadratic reciprocity laws for $d \equiv 3 \pmod 4$ and for products $g A \equiv 1 \pmod 4$, the local-to-global evaluation $J(x \mid n) = 1$ when $x$ reduces to a nonzero square modulo every prime divisor of $n$, and exponent period-$2$ stabilization $J(x \mid p)^{\alpha + 2} = J(x \mid p)^\alpha$ for $\alpha \ge 1$.
2. **Complete and prime-power polynomial Jacobi character sums** (`Polynomial`): for an arbitrary integer polynomial $P \in \mathbb{Z}[X]$, we define the complete Jacobi character sum $S_P(q) = \sum_{a = 1}^{q} J(P(a) \mid q)$ and the prime-power local factor $S_P(p, \alpha) = \sum_{a = 1}^{p^\alpha} J(P(a) \mid p)^\alpha$, establish residue-system shift invariance and the `ZMod q` sum representation, prove Chinese Remainder Theorem multiplicativity over coprime moduli and the prime-factorization product formula, and derive the prime-power valuation-parity recurrence $S_P(p, \alpha + 2) = p^2 S_P(p, \alpha)$ together with its odd and positive-even exponent reductions.

**Main declarations**

- `jacobiSym.eq_mul_natAbs_of_emod_four_eq_three`: for $d \equiv 3 \pmod 4$ and odd $k$, $J(d \mid k) = \chi_4(k) J(k \mid |d|)$.
- `jacobiSym.eq_neg_natAbs_of_emod_four_eq_three`: for $d \equiv 3 \pmod 4$ and $k \equiv 3 \pmod 4$, $J(d \mid k) = -J(k \mid |d|)$.
- `jacobiSym.neg_of_mul_emod_four_eq_one`: for $g A \equiv 1 \pmod 4$, $J(-A \mid g) = J(g \mid |A|)$.
- `jacobiSym.eq_one_of_forall_prime_dvd`: if $x$ is a nonzero square in $\mathrm{ZMod}\,p$ for every prime $p \mid n$, then $J(x \mid n) = 1$.
- `jacobiSym.pow_add_two`: for $\alpha \ge 1$, $J(x \mid p)^{\alpha + 2} = J(x \mid p)^\alpha$.
- `Polynomial.completeJacobiSum`: complete Jacobi character sum $S_P(q) = \sum_{a = 1}^{q} J(P(a) \mid q)$ of $P \in \mathbb{Z}[X]$ modulo $q$.
- `Polynomial.primePowerJacobiSum`: prime-power Jacobi character sum factor $S_P(p, \alpha) = \sum_{a = 1}^{p^\alpha} J(P(a) \mid p)^\alpha$.
- `Polynomial.jacobiSym_eval_emod`: congruence invariance of $J(P(n) \mid q)$ in $n \bmod q$.
- `Polynomial.completeJacobiSum_eq_sum_zmod`: `ZMod q` summation formula for `P.completeJacobiSum q` when `NeZero q`.
- `Polynomial.completeJacobiSum_mul_of_coprime`: Chinese Remainder Theorem multiplicativity $S_P(q_1 q_2) = S_P(q_1) S_P(q_2)$ for coprime $q_1, q_2$.
- `Polynomial.completeJacobiSum_eq_prod_primeFactors`: prime-factorization decomposition of $S_P(q)$ into `primePowerJacobiSum` factors for $q \ne 0$.
- `Polynomial.primePowerJacobiSum_add_two`, `Polynomial.primePowerJacobiSum_two_mul_add_one`, `Polynomial.primePowerJacobiSum_two_mul_add_two`: prime-power valuation-parity recurrence and odd and positive-even exponent reductions.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lemmermeyer 2000](https://doi.org/10.1007/978-3-662-12893-0), *Reciprocity Laws*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Signed Odd Parts, Uniqueness, and General Quadratic Reciprocity for the Kronecker Symbol

`PaperLib.NumberTheory.LegendreSymbol.KroneckerReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/KroneckerReciprocity.lean) · 35 public theorems · 1 definitions · 469 lines

This module introduces the signed odd part `Int.oddPart` of an integer, establishes complete left multiplicativity of `TauCeti.kroneckerSym` away from the denominator `-1` and the axiomatic uniqueness characterization of the Kronecker symbol on nonzero denominators, and proves the general quadratic reciprocity law for `TauCeti.kroneckerSym` on arbitrary nonzero integers together with its positive-argument specialization, negative-pair sharpness witness, denominator periodicity modulo `4 * a` on odd integers, and supplementary evaluation at `-2`.

**Main declarations**

- `Int.oddPart`: the signed odd part `a / 2 ^ (a.natAbs.factorization 2)` of an integer `a : ℤ`.
- `Int.two_pow_mul_oddPart`, `Int.odd_oddPart`, `Int.oddPart_of_odd`, `Int.oddPart_mul`, `Int.oddPart_two_pow_mul_of_odd`: structural and multiplicative properties of `Int.oddPart`.
- `TauCeti.kroneckerSym_mul_left_of_ne_neg_one_kronecker_reciprocity`: complete multiplicativity of `kroneckerSym` in the numerator for any denominator `b ≠ -1`.
- `TauCeti.eq_kroneckerSym_of_mul_right`: uniqueness of `kroneckerSym` among right-multiplicative functions matching its values at `-1`, `2`, and odd primes.
- `TauCeti.kroneckerSym_reciprocity`: general quadratic reciprocity for `kroneckerSym a b` on arbitrary nonzero integers `a, b : ℤ`, including the archimedean sign when `a < 0 ∧ b < 0`.
- `TauCeti.kroneckerSym_reciprocity_of_pos`, `TauCeti.exists_kroneckerSym_ne_unsigned_reciprocity`: unsigned reciprocity when `0 < a ∨ 0 < b` and sharpness at `a = -1, b = -1`.
- `TauCeti.kroneckerSym_reciprocity_odd_nat`, `TauCeti.kroneckerSym_congr_right_of_odd`, `TauCeti.kroneckerSym_neg_two_left`, `TauCeti.kroneckerSym_neg_two_of_odd`: odd-natural reciprocity, denominator periodicity modulo `4 * a`, and the supplementary law at `-2`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lemmermeyer 2000](https://doi.org/10.1007/978-3-662-12893-0), *Reciprocity Laws*


### Power Moments of Legendre Elliptic Frobenius Traces

`PaperLib.NumberTheory.LegendreSymbol.LegendreMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/LegendreMoments.lean) · 29 public theorems · 1 definitions · 960 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module develops the Legendre elliptic Frobenius trace $a_p(t)$ over prime fields $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$, its identification with TauCeti's Weierstrass Frobenius trace on the Legendre curve $y^2 = x(x - 1)(x - t)$, the Hasse bound $|a_p(t)| \le 2\sqrt{p}$, exact base-case moment formulas under standard Lean axioms (for $m = 1$, odd $m$ at $p \equiv 3 \pmod{4}$, and $m = 2$), sharpness and nontriviality witnesses under standard Lean axioms, and the canonical Birch / Katz / Ono–Saad–Saikia higher-moment `megatheorem` together with its `@[megatheorem_corollary]` limit theorems.

**Megatheorems (literature results taken as axioms)**

- `legendreTrace_moment_isLittleO` — Birch / Katz / Ono–Saad–Saikia power-moment theorem for Legendre elliptic Frobenius traces [Birch 1968; Ono, Saad & Saikia 2023; Katz 1990]

**Main definitions**

- `FiniteField.legendreTrace`: the Legendre elliptic Frobenius trace $a_p(t) := -\sum_{x \in \mathbb{Z}/p\mathbb{Z}} \chi_{\mathbb{F}_p}(x(x - 1)(x - t))$.

**Main results**

- `FiniteField.legendreTrace_def`: definitional expansion of `FiniteField.legendreTrace`.
- `FiniteField.legendreTrace_eq_frobeniusTrace`: exact equality $a_p(t) = (\mathrm{freyCurve}\;1\;(-t)).\mathrm{frobeniusTrace}$ for every prime $p$ and all $t \in \mathbb{Z}/p\mathbb{Z}$ (including $p = 2$ and singular parameters $t \in \{0, 1\}$).
- `FiniteField.abs_legendreTrace_le_two_mul_sqrt`: unconditional Hasse bound $|a_p(t)| \le 2\sqrt{p}$ via `WeierstrassCurve.frobeniusTrace_sq_le_four_mul_card`.
- `FiniteField.legendreTrace_zero`, `FiniteField.legendreTrace_one`, `FiniteField.legendreTrace_one_sub`, `FiniteField.legendreTrace_eq_neg_legendreCubicCharSum`, `FiniteField.legendreTrace_eq_neg_quadraticChar_mul_legendreCubicCharSum`: degenerate evaluations, $t \mapsto 1 - t$ symmetry, and exact links to `FiniteField.legendreCubicCharSum`.
- `FiniteField.sum_legendreTrace_univ`, `FiniteField.sum_legendreTrace_erase_zero_one`, `FiniteField.sum_legendreTrace_pow_odd_of_mod_four_eq_three`, `FiniteField.sum_legendreTrace_sq_univ`, `FiniteField.sum_legendreTrace_sq`: unconditional moment identities under standard Lean axioms ($m = 1$, odd $m$ when $p \equiv 3 \pmod{4}$, and $m = 2$).
- `FiniteField.sum_legendreTrace_sq_zmod_two_ne`, `FiniteField.sum_legendreTrace_sq_ne_sq`, `FiniteField.not_sum_legendreTrace_sq_isLittleO`, `FiniteField.sum_legendreTrace_zmod_five_witness`, `FiniteField.sum_legendreTrace_pow_three_zmod_seven`: sharpness and concrete nontriviality witnesses under standard Lean axioms ($p = 2$ failure, non-vanishing subleading terms, necessity of subtracting the Catalan leading term, and explicit evaluations on `ZMod 5` and `ZMod 7`).
- `FiniteField.filter_primes_gt_three_neBot`, `FiniteField.filter_primes_mod_three_eq_one_neBot`, `FiniteField.filter_primes_mod_three_eq_two_neBot`: `Filter.NeBot` witnesses under standard Lean axioms ensuring non-vacuity of the asymptotic prime filters.
- `FiniteField.legendreTrace_moment_isLittleO`: canonical `megatheorem` for the higher power moments of $a_p(t)$ over $t \notin \{0, 1\}$.
- `FiniteField.legendreTrace_moment_isLittleO_odd`, `FiniteField.legendreTrace_moment_isLittleO_even`, `FiniteField.tendsto_sum_legendreTrace_pow_div_atTop`, `FiniteField.tendsto_sum_legendreTrace_pow_div_atTop_mod_three_eq_one`, `FiniteField.tendsto_sum_legendreTrace_pow_div_atTop_mod_three_eq_two`, `FiniteField.tendsto_sum_legendreTrace_univ_pow_div_atTop`, `FiniteField.tendsto_sum_legendreTrace_univ_pow_div_atTop_mod_three_eq_one`, `FiniteField.tendsto_sum_legendreTrace_univ_pow_div_atTop_mod_three_eq_two`: `@[megatheorem_corollary]` asymptotic ratio limits over $t \notin \{0, 1\}$ and all $t \in \mathbb{Z}/p\mathbb{Z}$, including residue-class restrictions $p \equiv 1, 2 \pmod{3}$.

**Literature-linked results**

- *theorem, exact match* — Literature megatheorem for the odd and even power moments of the Legendre elliptic Frobenius trace a_p(t) over F_p \ {0, 1} as p -> infty over primes p > 3. (1 declaration; Birch 1968; Ono, Saad & Saikia 2023; Katz 1990)
- *theorem, close match* — Unconditional base-case moment formulas, Hasse bound, sharpness and concrete witnesses under standard Lean axioms, and normalized asymptotic limit corollaries. (29 declarations; Birch 1968; Ono, Saad & Saikia 2023; Katz 1990)

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Birch 1968](https://doi.org/10.1112/jlms/s1-43.1.57), *How the Number of Points of An Elliptic Curve Over a Fixed Prime Field Varies*; [Ono, Saad & Saikia 2023](https://doi.org/10.4310/pamq.2023.v19.n1.a14), *Distribution of values of Gaussian hypergeometric functions*; [Katz 1990](https://doi.org/10.1515/9781400882434), *Exponential Sums and Differential Equations*


### Paley Graphs, Monochromatic Square-Difference Sets, and Ramsey Logarithmic Bounds

`PaperLib.NumberTheory.LegendreSymbol.PaleyClique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/PaleyClique.lean) · 37 public theorems · 4 definitions · 579 lines

This module develops the Paley graph on finite fields of cardinality congruent to $1 \pmod{4}$, monochromatic square-difference subsets over arbitrary fields, and Erdős–Szekeres logarithmic lower bounds for cliques and independent sets in Paley graphs, together with Dirichlet's infinitude of primes congruent to $1 \pmod{8}$:

1. **Paley graphs**: `FiniteField.paleyGraph` for finite fields `F` with `Fintype.card F % 4 = 1`, adjacency characterizations via squares and `quadraticChar`, complement adjacency, and ring-isomorphism functoriality `FiniteField.paleyGraphIso`.
2. **Monochromatic square-difference subsets**: `FiniteField.IsMonochromaticSquareDiffSet`, subset closure, ring-isomorphism invariance, equivalence with cliques or independent sets of the Paley graph, and the finite-field pairwise difference-product square property `FiniteField.IsMonochromaticSquareDiffSet.isSquare_mul_sub`.
3. **Erdős–Szekeres logarithmic Ramsey lower bounds**: existence of monochromatic square-difference subsets of size `k` whenever `SimpleGraph.cliqueRamsey k k ≤ Fintype.card F` or `4 ^ (k - 1) ≤ Fintype.card F`, the canonical witness `FiniteField.paleyMonochromaticSet`, and the unconditional bounds `Nat.log 4 (Fintype.card F) + 1 ≤ #A` and `Real.log (Fintype.card F : ℝ) / (2 * Real.log 2) ≤ (#A : ℝ)`.
4. **Infinitely many primes `p ≡ 1 (mod 8)`**: `Nat.exists_prime_gt_and_mod_eight_eq_one`, `Nat.frequently_prime_mod_eight_eq_one`, and `Nat.frequently_atTop_prime_and_mod_eight_eq_one`.
5. **Concrete `[Nontrivial]` witnesses**: positive clique and independent-set witnesses `{0, 1}` and `{0, 2}` and negative witness `{0, 1, 2}` on `ZMod 5`.

**Main declarations**

- `FiniteField.ringChar_ne_two_of_card_mod_four_eq_one`: finite fields with `|F| ≡ 1 (mod 4)` have characteristic different from `2`.
- `FiniteField.paleyGraph`, `FiniteField.paleyGraph_def`, `FiniteField.paleyGraph_adj_iff`, `FiniteField.paleyGraph_adj_iff_quadraticChar_eq_one`, `FiniteField.paleyGraph_compl_adj_iff`, `FiniteField.paleyGraph_compl_adj_iff_quadraticChar_eq_neg_one`, `FiniteField.paleyGraphIso`: Paley graph on finite fields with `|F| ≡ 1 (mod 4)` and its API.
- `FiniteField.IsMonochromaticSquareDiffSet`, `FiniteField.isMonochromaticSquareDiffSet_def`, `FiniteField.isMonochromaticSquareDiffSet_iff`, `FiniteField.isMonochromaticSquareDiffSet_empty`, `FiniteField.isMonochromaticSquareDiffSet_singleton`, `FiniteField.IsMonochromaticSquareDiffSet.subset`, `FiniteField.isMonochromaticSquareDiffSet_map_ringEquiv`, `FiniteField.isMonochromaticSquareDiffSet_iff_isClique_or_isIndepSet_paleyGraph`, `FiniteField.IsMonochromaticSquareDiffSet.of_isClique_paleyGraph`, `FiniteField.IsMonochromaticSquareDiffSet.of_isIndepSet_paleyGraph`, `FiniteField.IsMonochromaticSquareDiffSet.isSquare_mul_sub`, `FiniteField.IsMonochromaticSquareDiffSet.quadraticChar_mul_sub_eq_one`: monochromatic square-difference subsets and pairwise difference-product squares.
- `FiniteField.exists_isMonochromaticSquareDiffSet_of_cliqueRamsey_le`, `FiniteField.exists_isMonochromaticSquareDiffSet_of_four_pow_le`, `FiniteField.paleyMonochromaticSet`, `FiniteField.paleyMonochromaticSet_spec`, `FiniteField.isMonochromaticSquareDiffSet_paleyMonochromaticSet`, `FiniteField.card_paleyMonochromaticSet`, `FiniteField.natLog_four_add_one_le_card_paleyMonochromaticSet`, `FiniteField.log_div_two_mul_log_two_lt_card_paleyMonochromaticSet`, `FiniteField.log_div_two_mul_log_two_le_card_paleyMonochromaticSet`, `FiniteField.exists_isMonochromaticSquareDiffSet_card_ge_log`: Ramsey existence and logarithmic lower bounds for monochromatic square-difference subsets.
- `Nat.exists_prime_gt_and_mod_eight_eq_one`, `Nat.frequently_prime_mod_eight_eq_one`, `Nat.frequently_atTop_prime_and_mod_eight_eq_one`: Dirichlet infinitude of primes `p ≡ 1 (mod 8)`.
- `FiniteField.isClique_paleyGraph_zmod_five_pair`, `FiniteField.isMonochromaticSquareDiffSet_zmod_five_pair`, `FiniteField.isIndepSet_paleyGraph_zmod_five_pair`, `FiniteField.isMonochromaticSquareDiffSet_zmod_five_nonSquare_pair`, `FiniteField.not_isMonochromaticSquareDiffSet_zmod_five_triple`, `FiniteField.exists_nontrivial_isMonochromaticSquareDiffSet_separation`: concrete `[Nontrivial]` separation witnesses on `ZMod 5`.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Blokhuis 1984](https://doi.org/10.1016/1385-7258(84)90036-2), *On subsets of GF(q2) with square differences*


### Four-Clique Counts of Paley Graphs (Evans–Pulham–Sheehan Theorem)

`PaperLib.NumberTheory.LegendreSymbol.PaleyCliques` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/PaleyCliques.lean) · 12 public theorems · 4 definitions · 1,303 lines

This module establishes the Evans–Pulham–Sheehan (1981) exact `4`-clique count for Paley graphs over finite fields `F` with `|F| ≡ 1 (mod 4)`:

1. **Reduction to ordered adjacent pairs in `N(0) ∩ N(1)`**: `FiniteField.twentyFour_mul_card_cliqueFinset_four_paleyGraph` and `FiniteField.fortyEight_mul_card_cliqueFinset_four_paleyGraph`.
2. **Evans–Pulham–Sheehan `4`-clique formula**: character-weight expansion, bijection `{t : Fˣ // (t + t⁻¹)² = 4u} ≃ √u × √(u - 1)`, quartic Jacobi-sum evaluation in `𝓞 (CyclotomicField 4 ℚ)`, and general / prime / `ZMod p` `4`-clique formulas.
3. **Concrete `[Nontrivial]` and sharpness witnesses**: evaluations at `ZMod 5`, `ZMod 13`, `ZMod 17`, exact `75`-clique count at `|F| = 25`, and a `GaloisField 5 2` sharpness witness showing `Nat.Prime (Fintype.card F)` cannot be dropped from `FiniteField.card_cliqueFinset_four_paleyGraph_of_prime`.

**Main declarations**

- `FiniteField.twentyFour_mul_card_cliqueFinset_four_paleyGraph`, `FiniteField.fortyEight_mul_card_cliqueFinset_four_paleyGraph`, `FiniteField.card_cliqueFinset_four_paleyGraph_exists`, `FiniteField.card_cliqueFinset_four_paleyGraph_of_prime`, `FiniteField.card_cliqueFinset_four_paleyGraph_zmod`, `FiniteField.card_cliqueFinset_four_paleyGraph_zmod_of_sq_add_sq`.
- `FiniteField.card_cliqueFinset_four_paleyGraph_zmod_five`, `FiniteField.card_cliqueFinset_four_paleyGraph_zmod_thirteen`, `FiniteField.card_cliqueFinset_four_paleyGraph_zmod_seventeen`, `FiniteField.card_cliqueFinset_four_paleyGraph_of_card_eq_twentyFive`, `FiniteField.not_card_cliqueFinset_four_paleyGraph_formula_at_twentyFive`, `FiniteField.exists_field_card_twentyFive_sharpness`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Evans, Pulham & Sheehan 1981](https://doi.org/10.1016/0095-8956(81)90054-x), *On the number of complete subgraphs contained in certain graphs*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### The Paley Seidel Adjacency Matrix and Its Spectral Norm

`PaperLib.NumberTheory.LegendreSymbol.PaleySeidel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/PaleySeidel.lean) · 35 public theorems · 1 definitions · 568 lines

For a finite field `F`, this module defines the Paley Seidel matrix `FiniteField.paleySeidelMatrix F : Matrix F F ℝ` with entries $C_{x, y} = -\chi_F(x - y)$, establishes its adjacency-matrix relation to `FiniteField.paleyGraph`, proves its row/column sum vanishing and quadratic conference identities $C^{\mathsf{T}} C = q I - J$ (in odd characteristic) and $C^2 = q I - J$ (when $|F| \equiv 1 \pmod{4}$), and determines its exact Euclidean operator norm $\|C\|_{2 \to 2} = \sqrt{|F|}$.

**Main declarations**

- `FiniteField.paleySeidelMatrix`, `FiniteField.paleySeidelMatrix_def`, `FiniteField.paleySeidelMatrix_apply`, `FiniteField.paleySeidelMatrix_diag`, `FiniteField.paleySeidelMatrix_ringEquiv`, `FiniteField.isSymm_paleySeidelMatrix`, `FiniteField.isHermitian_paleySeidelMatrix`, `FiniteField.paleySeidelMatrix_transpose_of_card_mod_four_eq_three`, `FiniteField.paleySeidelMatrix_eq_neg_one_of_adj`, `FiniteField.paleySeidelMatrix_eq_one_of_ne_not_adj`, `FiniteField.paleySeidelMatrix_eq_ite`, `FiniteField.paleySeidelMatrix_eq_sub_adjMatrix`: definition, symmetry/skew-symmetry, and Seidel adjacency characterization.
- `FiniteField.sum_paleySeidelMatrix_row`, `FiniteField.sum_paleySeidelMatrix_col`, `FiniteField.paleySeidelMatrix_mulVec_one`, `FiniteField.one_vecMul_paleySeidelMatrix`, `FiniteField.paleySeidelMatrix_mul_of_one`, `FiniteField.of_one_mul_paleySeidelMatrix`, `FiniteField.sum_quadraticChar_sub_mul_sub`, `FiniteField.paleySeidelMatrix_transpose_mul_self`, `FiniteField.paleySeidelMatrix_mul_self`, `FiniteField.paleySeidelMatrix_mul_self_of_card_mod_four_eq_three`, `FiniteField.paleySeidelMatrix_pow_three`: row/column sums, character correlation, and quadratic/cubic conference identities.
- `FiniteField.norm_sq_toEuclideanLin_paleySeidelMatrix`, `FiniteField.norm_toEuclideanLin_paleySeidelMatrix_apply_le`, `FiniteField.norm_toEuclideanLin_paleySeidelMatrix_apply_eq_of_sum_eq_zero`, `FiniteField.norm_toEuclideanCLM_paleySeidelMatrix_le`, `FiniteField.norm_toEuclideanCLM_paleySeidelMatrix`, `FiniteField.norm_toContinuousLinearMap_toEuclideanLin_paleySeidelMatrix`, `FiniteField.l2_opNorm_paleySeidelMatrix`: exact Euclidean norm identity and spectral operator norm $\sqrt{|F|}$.
- `FiniteField.paleySeidelMatrix_zmod_five_mul_self`, `FiniteField.norm_toEuclideanCLM_paleySeidelMatrix_zmod_five`, `FiniteField.not_isSymm_paleySeidelMatrix_zmod_three`, `FiniteField.norm_toEuclideanCLM_paleySeidelMatrix_zmod_three`, `FiniteField.paleySeidelMatrix_zmod_two_mulVec_one_ne_zero`, `FiniteField.norm_toEuclideanCLM_paleySeidelMatrix_zmod_two`: concrete witnesses on `ZMod 5`, `ZMod 3`, and `ZMod 2`.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Seidel 1968](https://doi.org/10.1016/0024-3795(68)90008-6), *Strongly regular graphs with (-1, 1, 0) adjacency matrix having eigenvalue 3*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Clique Numbers of Square-Order Paley Graphs

`PaperLib.NumberTheory.LegendreSymbol.PaleySquareClique` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/PaleySquareClique.lean) · 32 public theorems · 3 definitions · 731 lines

This module determines the exact clique and independence numbers of Paley graphs over finite fields of odd-square cardinality `|F| = m ^ 2` (`Odd m`), together with the induced square-unit subconstituent graph on common neighbors of `0` and `1`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.FiniteField.paleyGraphIsoCompl`: self-complementary graph isomorphism `paleyGraph F hF ≃g (paleyGraph F hF)ᶜ` given by multiplication by a non-square.
- `PaperLib.FiniteField.paleySquareUnitSet`: the set `{u : F | u ≠ 0 ∧ u ≠ 1 ∧ IsSquare u ∧ IsSquare (u - 1)}`.
- `PaperLib.FiniteField.paleySquareUnitSubgraph`: the subgraph of `FiniteField.paleyGraph F hF` induced on `PaperLib.FiniteField.paleySquareUnitSet F`.

**Main results**

- `PaperLib.FiniteField.card_mod_four_eq_one_of_card_eq_sq`: parity of odd-square field cardinalities.
- `PaperLib.FiniteField.paleyGraph_isVertexTransitive`: vertex-transitivity of `FiniteField.paleyGraph`.
- `PaperLib.FiniteField.exists_not_isSquare_of_card_mod_four_eq_one`: existence of a non-square element.
- `PaperLib.FiniteField.paleyGraphIsoCompl_apply`, `PaperLib.FiniteField.paleyGraphIsoCompl_symm_apply`: evaluation laws for `paleyGraphIsoCompl`.
- `PaperLib.FiniteField.cliqueNum_paleyGraph_eq_indepNum`, `PaperLib.FiniteField.cliqueNum_paleyGraph_sq_le`, `PaperLib.FiniteField.cliqueNum_paleyGraph_le_sqrt`: clique-coclique square-root upper bound.
- `PaperLib.FiniteField.exists_paleyGraph_clique_card_eq_of_card_eq_sq`, `PaperLib.FiniteField.cliqueNum_paleyGraph_of_card_eq_sq`, `PaperLib.FiniteField.indepNum_paleyGraph_of_card_eq_sq`: exact clique and independence numbers for odd-square order.
- `PaperLib.FiniteField.mem_paleySquareUnitSet_iff`, `PaperLib.FiniteField.ne_zero_of_mem_paleySquareUnitSet`, `PaperLib.FiniteField.ne_one_of_mem_paleySquareUnitSet`, `PaperLib.FiniteField.isSquare_of_mem_paleySquareUnitSet`, `PaperLib.FiniteField.isSquare_sub_one_of_mem_paleySquareUnitSet`, `PaperLib.FiniteField.mem_paleySquareUnitSet_of_ne`, `PaperLib.FiniteField.paleySquareUnitSet_eq_inter_neighborSet`, `PaperLib.FiniteField.paleySquareUnitSubgraph_adj_iff`, `PaperLib.FiniteField.isClique_paleySquareUnitSubgraph_iff`, `PaperLib.FiniteField.card_le_cliqueNum_sub_two_of_square_one_clique`, `PaperLib.FiniteField.card_le_sub_two_of_square_one_clique`, `PaperLib.FiniteField.cliqueNum_paleySquareUnitSubgraph_le`, `PaperLib.FiniteField.cliqueNum_paleySquareUnitSubgraph_le_sqrt_sub_two`, `PaperLib.FiniteField.cliqueNum_paleySquareUnitSubgraph_eq`, `PaperLib.FiniteField.exists_square_one_sub_clique_card_eq`: induced square-unit subgraph API and exact sub-clique bounds.
- `PaperLib.FiniteField.cliqueNum_paleyGraph_gf9`, `PaperLib.FiniteField.indepNum_paleyGraph_gf9`, `PaperLib.FiniteField.cliqueNum_paleySquareUnitSubgraph_gf9`, `PaperLib.FiniteField.cliqueNum_paleyGraph_gf25`, `PaperLib.FiniteField.indepNum_paleyGraph_gf25`, `PaperLib.FiniteField.cliqueNum_paleySquareUnitSubgraph_gf25`: exact evaluations on `GaloisField 3 2` and `GaloisField 5 2`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Blokhuis 1984](https://doi.org/10.1016/1385-7258(84)90036-2), *On subsets of GF(q2) with square differences*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Strongly Regular Parameters, Edge Count, and Triangle Count of Paley Graphs

`PaperLib.NumberTheory.LegendreSymbol.PaleySrg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/PaleySrg.lean) · 8 public theorems · 0 definitions · 216 lines

This module establishes the strongly regular graph parameters, exact edge count, and exact triangle count of `FiniteField.paleyGraph F hF` for any finite field `F` with `|F| ≡ 1 (mod 4)`:

1. **Arithmetic and character preliminaries**: `FiniteField.card_ge_five_of_card_mod_four_eq_one`, `FiniteField.quadraticChar_neg_one_of_card_mod_four_eq_one`, and `FiniteField.sum_quadraticChar_sub_eq_zero`.
2. **Strongly regular parameters**: `FiniteField.isSRGWith_paleyGraph` showing that `paleyGraph F hF` is strongly regular with parameters `(|F|, (|F| - 1)/2, (|F| - 5)/4, (|F| - 1)/4)`.
3. **Edge and triangle counts**: `FiniteField.four_mul_card_edgeFinset_paleyGraph` and `FiniteField.fortyEight_mul_card_cliqueFinset_three_paleyGraph`.

**Main declarations**

- `FiniteField.card_ge_five_of_card_mod_four_eq_one`, `FiniteField.quadraticChar_neg_one_of_card_mod_four_eq_one`, `FiniteField.sum_quadraticChar_sub_eq_zero`.
- `FiniteField.isSRGWith_paleyGraph`.
- `FiniteField.four_mul_card_edgeFinset_paleyGraph`.
- `FiniteField.fortyEight_mul_card_cliqueFinset_three_paleyGraph`, `FiniteField.card_cliqueFinset_three_paleyGraph_zmod_five`, `FiniteField.card_cliqueFinset_three_paleyGraph_zmod_thirteen`.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Seidel 1968](https://doi.org/10.1016/0024-3795(68)90008-6), *Strongly regular graphs with (-1, 1, 0) adjacency matrix having eigenvalue 3*


### Two-Squares Uniqueness for Primes Congruent to `1` Modulo `4`

`PaperLib.NumberTheory.LegendreSymbol.PaleyTwoSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/PaleyTwoSquares.lean) · 13 public theorems · 1 definitions · 221 lines

Flags: 1 formalization caveat

This module proves uniqueness of the representation `x² + y² = p` for primes `p ≡ 1 (mod 4)` via unique factorization in `GaussianInt`, defines the canonical positive even second coordinate `Nat.paleySumSqY p`, provides its specification and `@[simp]` API, and records concrete evaluations at `p = 5` and `p = 13`.

**Main declarations**

- `Nat.Prime.sq_eq_sq_of_sq_add_sq`, `Nat.Prime.fst_sq_eq_sq_of_sq_add_sq`, `Nat.Prime.existsUnique_sq_add_sq_even`.
- `Nat.paleySumSqY` (`paleySumSqY_def`, `paleySumSqY_of_not`, `paleySumSqY_spec`, `paleySumSqY_pos`, `paleySumSqY_even`, `paleySumSqY_sq_add`, `paleySumSqY_eq_iff`, `paleySumSqY_sq_eq_of_sq_add_sq`).
- `Nat.paleySumSqY_five`, `Nat.paleySumSqY_thirteen`: concrete witnesses at `p = 5` and `p = 13`.

**Sources**: [Lemmermeyer 2000](https://doi.org/10.1007/978-3-662-12893-0), *Reciprocity Laws*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Legendre Symbol Partial Sums, Exact DFT Variance, Range Bounds, and Prefix-Sum Recurrences

`PaperLib.NumberTheory.LegendreSymbol.PartialSumRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/PartialSumRange.lean) · 85 public theorems · 12 definitions · 1,448 lines

Flags: states conjecture(s)

Shifted Legendre symbol prefix sums $\Psi_p(a, t) = \sum_{j=0}^{t} \chi_{\mathbb{F}_p}(a + j)$ and moving interval sums $\Phi_p(u, L) = \sum_{t=0}^{L-1} \chi_{\mathbb{F}_p}(u - t)$ over $\mathbb{Z}/p\mathbb{Z}$:

1. Sharp prime-modulus Pólya–Vinogradov bound (`DirichletCharacter.norm_sum_Ioc_le_sqrt_mul_log_of_prime`).
2. `ZMod.legendrePartialSum` & `ZMod.legendreIntervalSum`, $p$-periodicity, $a = 0$ reflection, and interval image `Finset.Icc` (`ZMod.image_legendrePartialSum_range_eq_Icc`).
3. Exact DFT and variance `ZMod.legendrePartialSumVariance_eq` ($(p^2 - 1)/(12p)$) and `ZMod.sum_inv_four_mul_sin_sq_eq`.
4. Sárközy–Sokolovskiĭ lower bounds ($\mathrm{range} \ge \sqrt{p}/2$ and $\max |\Psi_p| \ge \sqrt{(p^2 - 1)/(12p)} \ge \sqrt{p}/4 \ge \sqrt{p}/(2\pi)$), Pólya–Vinogradov upper bounds ($\le \sqrt{p}\,\log p$), and $p = 2$ sharpness.
5. `ZMod.legendrePartialSumFiber`, pigeonhole bound (`ZMod.exists_card_legendrePartialSumFiber_ge_div_polyaVinogradov`), canonical open conjectures (`ZMod.PrefixSumRecurrenceConjecture`, `ZMod.PrefixSumRecurrenceAtZero`, `ZMod.StrongPrefixSumRecurrenceConjecture`), and unconditional $p = 5, 7$ evaluations.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_sum_Ioc_le_sqrt_mul_log_of_prime`, `legendrePartialSum`, `legendrePartialSum_def`, `legendrePartialSum_zero`, `legendrePartialSum_succ`, `legendrePartialSum_eq_sum_range`, `legendrePartialSum_eq_sum_legendreSym`, `legendrePartialSum_sub_of_le`, `abs_legendrePartialSum_succ_sub_le`, `legendrePartialSum_pred_prime`, `legendrePartialSum_add_prime`, `periodic_legendrePartialSum`, `legendrePartialSum_mod_prime`, `legendrePartialSum_zero_pred_sub`, `legendreIntervalSum`, `legendreIntervalSum_def`, `legendreIntervalSum_zero`, `legendreIntervalSum_succ`, `legendreIntervalSum_succ_eq_legendrePartialSum`, `legendrePartialSum_eq_legendreIntervalSum`, `legendreIntervalSum_prime`, `legendreIntervalSum_add_prime`, `legendrePartialSumMax`, `legendrePartialSumMin`, `legendrePartialSumRange`, `legendrePartialSumMaxAbs`, `legendrePartialSumMax_def`, `legendrePartialSumMin_def`, `legendrePartialSumRange_def`, `legendrePartialSumMaxAbs_def`, `legendrePartialSumMin_le_of_lt`, `le_legendrePartialSumMax_of_lt`, `legendrePartialSumMin_le`, `le_legendrePartialSumMax`, `exists_lt_legendrePartialSum_eq_max`, `exists_lt_legendrePartialSum_eq_min`, `legendrePartialSumMin_le_zero`, `zero_le_legendrePartialSumMax`, `legendrePartialSumMin_le_legendrePartialSumMax`, `coe_legendrePartialSumRange` …

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Burgess 1957](https://doi.org/10.1112/s0025579300001157), *The distribution of quadratic residues and non-residues*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Squares Modulo Prime Powers and Polynomial Congruence Roots

`PaperLib.NumberTheory.LegendreSymbol.PrimePowerSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/PrimePowerSquares.lean) · 11 public theorems · 0 definitions · 327 lines

This module develops two groups of results on congruences modulo prime powers, proved unconditionally under standard Lean axioms:

1. **Squares in $\mathbb{Z}/p^e\mathbb{Z}$ and squarefree discriminants (`ZMod`)**: equivalence between `IsSquare (a : ZMod m)` and solvability of $x^2 \equiv a \pmod{m}$; Hensel lifting for odd prime powers (`ZMod.isSquare_intCast_prime_pow_iff`), characterizing squares modulo $p^e$ ($e \ge 1$, $p \nmid a$) via $\left(\frac{a}{p}\right) = 1$; dyadic lifting (`ZMod.isSquare_intCast_two_pow_forall_iff_modEq_eight`, `ZMod.isSquare_intCast_two_pow_forall_iff_exists`), characterizing odd integers that are squares modulo $2^e$ for all $e \ge 1$ by $a \equiv 1 \pmod 8$; and criteria for squarefree integers modulo $8$, $2^e$, and $p^2$ (`ZMod.isSquare_eight_iff_modEq_one_of_squarefree`, `ZMod.isSquare_intCast_two_pow_forall_iff_modEq_eight_of_squarefree`, `ZMod.not_isSquare_eight_of_squarefree`, `ZMod.isSquare_intCast_two_pow_forall_iff_of_squarefree`, `ZMod.not_isSquare_prime_sq_of_squarefree`).
2. **Global-to-prime-power roots of integer polynomials (`Polynomial`)**: Chinese Remainder Theorem reduction of solvability of $f(x) \equiv 0 \pmod{m}$ for all $m > 0$ to solvability modulo every prime power $p^e$ ($e \ge 1$) (`Polynomial.exists_root_zmod_forall_pos_iff_prime_pow`), and a valuation pigeonhole obstruction showing that if none of $g_i$ ($i \in \iota$) has a root modulo $p^k$, then $\prod_i g_i$ has no root modulo $p^{k |\iota|}$ (`Polynomial.not_exists_root_zmod_pow_mul`).

**Main results**

- `ZMod.isSquare_intCast_iff_modEq`: `IsSquare (a : ZMod m)` iff $\exists x,\ x^2 \equiv a \pmod m$.
- `ZMod.isSquare_intCast_prime_pow_iff`: for an odd prime $p \nmid a$ and $e \ge 1$, `IsSquare (a : ZMod (p ^ e))` iff `legendreSym p a = 1`.
- `ZMod.isSquare_intCast_two_pow_forall_iff_modEq_eight`: an odd integer $a$ is a square modulo $2^e$ for all $e \ge 1$ iff $a \equiv 1 \pmod 8$.
- `ZMod.isSquare_intCast_two_pow_forall_iff_exists`: an odd integer $a$ is a square modulo $2^e$ for all $e \ge 1$ iff $\exists m \in \mathbb{Z},\ a = 8 m + 1$.
- `ZMod.isSquare_eight_iff_modEq_one_of_squarefree`: a squarefree integer $a$ is a square modulo $8$ iff $a \equiv 1 \pmod 8$.
- `ZMod.isSquare_intCast_two_pow_forall_iff_modEq_eight_of_squarefree`: a squarefree integer $a$ is a square modulo $2^e$ for all $e \ge 1$ iff $a \equiv 1 \pmod 8$.
- `ZMod.not_isSquare_eight_of_squarefree`: a squarefree integer $a \neq 1$ not of the form $8m + 1$ ($m \neq 0$) is not a square modulo $8$.
- `ZMod.isSquare_intCast_two_pow_forall_iff_of_squarefree`: a squarefree integer $a \neq 1$ is a square modulo $2^e$ for all $e \ge 1$ iff $\exists m \neq 0,\ a = 8 m + 1$.
- `ZMod.not_isSquare_prime_sq_of_squarefree`: if $p$ is an odd prime, $a$ is squarefree, and `legendreSym p a ≠ 1`, then $a$ is not a square modulo $p^2$.
- `Polynomial.exists_root_zmod_forall_pos_iff_prime_pow`: CRT reduction of polynomial roots modulo all positive integers to all positive prime powers.
- `Polynomial.not_exists_root_zmod_pow_mul`: if no $g_i$ has a root modulo $p^k$, then $\prod_i g_i$ has no root modulo $p^{k |\iota|}$.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Quadratic Residue Covering Sets Modulo Almost All Primes

`PaperLib.NumberTheory.LegendreSymbol.QuadraticCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/QuadraticCovering.lean) · 4 public theorems · 3 definitions · 619 lines

This module proves the Filaseta--Richman characterization of finite sets of nonzero integers that contain at least one quadratic residue modulo every prime not dividing their product: a finite family `a : ι → ℤ` of nonzero integers contains a square modulo every prime `p` not dividing `∏ i, a i` if and only if some odd-cardinality subfamily has a square product in `ℤ`.

**Main results**

- `ZMod.exists_isSquare_mod_prime_iff_exists_odd_card_isSquare_prod`: Filaseta--Richman characterization for finite indexed families `a : ι → ℤ`.
- `ZMod.exists_isSquare_mod_prime_finset_iff_exists_odd_card_isSquare_prod`: `Finset`-indexed version of the characterization.
- `ZMod.exists_isSquare_mod_prime_mul_triple`: classical `{a, b, a * b}` covering triple corollary for primes not dividing `a * b * (a * b)`.
- `ZMod.exists_prime_not_isSquare_two_three`: sharpness witness `{2, 3}`, showing that some prime `p ∉ {2, 3}` has neither `2` nor `3` as a quadratic residue modulo `p`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lemmermeyer 2000](https://doi.org/10.1007/978-3-662-12893-0), *Reciprocity Laws*; [Filaseta & Richman 1989](https://doi.org/10.18926/mjou/33242), *Sets Which Contain a Quadratic Residue Modulo p for Almost All p*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Quadratic Polynomial Character Sums over Finite Fields

`PaperLib.NumberTheory.LegendreSymbol.QuadraticDiffSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/QuadraticDiffSum.lean) · 20 public theorems · 0 definitions · 585 lines

This module develops explicit evaluations of complete quadratic-character sums for quadratic and quartic polynomials over finite fields of odd characteristic, together with double difference-of-squares character sums and square-value level-set counts. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `FiniteField.sum_quadraticChar_sq_sub`, `FiniteField.sum_quadraticChar_sq_sub_of_ne_zero`, `FiniteField.sum_quadraticChar_sq_sub_four`, `FiniteField.sum_quadraticChar_sq_add`, `FiniteField.sum_quadraticChar_mul_add_self`: complete quadratic-character sums of $x^2 - c$, $x^2 + c$, and $x(x + c)$.
- `FiniteField.sum_sum_quadraticChar_sq_sub_sq_sub`, `FiniteField.sum_sum_quadraticChar_sq_sub_sq_sub_of_ne_zero`, `FiniteField.sum_sum_quadraticChar_sq_sub_sq_sub_four`: bivariate difference-of-squares character sums $\sum_{a, b \in F} \chi_F((a^2 - b^2)^2 - c)$.
- `FiniteField.sum_quadraticChar_pow_four_sub_sq_of_card_mod_four_eq_three`, `FiniteField.sum_quadraticChar_pow_four_sub_four_of_card_mod_four_eq_three`: quartic character sums $\sum_{x \in F} \chi_F(x^4 - c^2)$ and $\sum_{x \in F} \chi_F(x^4 - 4)$ when $|F| \equiv 3 \pmod{4}$.
- `FiniteField.two_mul_card_filter_quadraticChar_sq_sub_eq_one`, `FiniteField.two_mul_card_filter_ne_zero_quadraticChar_sq_sub_eq_one`, `FiniteField.two_mul_card_filter_ne_zero_isSquare_sq_sub`: doubled level-set counts for $x^2 - c$ when $c \neq 0$ is a square.
- `FiniteField.sum_quadraticChar_sq_sub_four_zmod_five`, `FiniteField.sum_sum_quadraticChar_sq_sub_sq_sub_four_zmod_five`, `FiniteField.two_mul_card_filter_ne_zero_isSquare_sq_sub_zmod_five`, `FiniteField.sum_quadraticChar_pow_four_sub_four_zmod_five_ne`, `FiniteField.sum_quadraticChar_pow_four_sub_four_zmod_seven`, `FiniteField.sum_sum_quadraticChar_sq_sub_sq_sub_four_zmod_seven`, `FiniteField.two_mul_card_filter_ne_zero_isSquare_sq_sub_zmod_seven`: concrete witnesses on `ZMod 5` and `ZMod 7`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*


### Conrad's Quadratic Residue Pattern Equidistribution Bound

`PaperLib.NumberTheory.LegendreSymbol.QuadraticResiduePattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/QuadraticResiduePattern.lean) · 31 public theorems · 3 definitions · 990 lines

This module develops finite binary pattern counting on boolean lists (`PaperLib.Nat.listWordCount`), the Legendre-symbol quadratic residue binary word `b^{(q)}` modulo a prime `q` (`PaperLib.ZMod.quadResSeq`), and a self-contained proof, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), of Conrad's quadratic residue pattern equidistribution bound via the Weil character sum inequality (`ZMod.norm_sum_mulChar_prod_add_le` from `PaperLib.NumberTheory.ExponentialSum.PerelmuterSum`).

**Main declarations**

- `PaperLib.Nat.listWordCount`, `PaperLib.Nat.listWordCount_def`, `PaperLib.Nat.listWordCount_nil_left`, `PaperLib.Nat.listWordCount_cons_nil`, `PaperLib.Nat.listWordCount_self`, `PaperLib.Nat.listWordCount_singleton`, `PaperLib.Nat.listWordCount_le`, `PaperLib.Nat.listWordCount_eq_zero_of_lt`, `PaperLib.Nat.listWordCount_eq_card_filter_take_drop`, `PaperLib.Nat.one_le_listWordCount_iff_isInfix`: contiguous pattern occurrence counter on `List Bool` and its API.
- `PaperLib.Nat.sum_Icc_two_choose_mul_sub_one`: weighted tail binomial identity `∑ m ∈ Finset.Icc 2 n, n.choose m * (m - 1) = (n - 2) * 2 ^ (n - 1) + 1` for `2 ≤ n`.
- `PaperLib.ZMod.quadResSeq`, `PaperLib.ZMod.quadResSeq_def`, `PaperLib.ZMod.quadResSeq_length`, `PaperLib.ZMod.quadResSeq_length_add_one`, `PaperLib.ZMod.quadResSeq_getElem`, `PaperLib.ZMod.quadResSeq_getElem?`: quadratic residue binary word `b^{(q)}` of length `q - 1` modulo a prime `q`.
- `PaperLib.ZMod.quadResIndicator`, `PaperLib.ZMod.quadResIndicator_def`, `PaperLib.ZMod.quadResIndicator_nonneg`, `PaperLib.ZMod.quadResIndicator_le_one`, `PaperLib.ZMod.quadResIndicator_le_half_of_boundary`, `PaperLib.ZMod.sum_quadResIndicator_interior`, `PaperLib.ZMod.sum_quadResIndicator_eq_expand`, `PaperLib.ZMod.abs_sum_quadraticChar_prod_add_le`: pattern-indicator function on `ZMod q`, boundary separation, and subset expansion bounded via `ZMod.norm_sum_mulChar_prod_add_le`.
- `PaperLib.ZMod.abs_listWordCount_quadResSeq_sub_le_binom`, `PaperLib.ZMod.abs_listWordCount_quadResSeq_sub_le`, `PaperLib.ZMod.abs_listWordCount_quadResSeq_sub_lt`, `PaperLib.ZMod.listWordCount_quadResSeq_eq_of_length_one`, `PaperLib.ZMod.listWordCount_quadResSeq_length_one`, `PaperLib.ZMod.pos_listWordCount_quadResSeq_of_lt`: Conrad's equidistribution bounds, exact length-one equality, and positive pattern-occurrence criterion.
- `PaperLib.ZMod.quadResSeq_nineteen`, `PaperLib.ZMod.counterexample_even_prime_two`, `PaperLib.ZMod.counterexample_empty_word_mod_three`: `q = 19` evaluation and hypothesis-necessity counterexamples (`q ≠ 2` and `1 ≤ w.length`).

**Literature-linked results**

- *theorem, exact match* — Equidistribution bound |N_q(w) - q / 2^k| = O(k √q) for length-k quadratic residue/nonresidue patterns modulo primes via Weil's character sum estimate. (30 declarations; Peralta 1992; Montgomery & Vaughan 2006)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Peralta 1992](https://doi.org/10.1090/s0025-5718-1992-1106978-9), *On the Distribution of Quadratic Residues and Nonresidues Modulo a Prime Number*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### The Weil Bound for Quadratic Character Sums over Finite Fields

`PaperLib.NumberTheory.LegendreSymbol.QuadraticWeilBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/QuadraticWeilBound.lean) · 11 public theorems · 0 definitions · 835 lines

Over a finite field $F$ of odd characteristic with quadratic character $\chi_F$, this module establishes the Hasse--Weil character-sum bounds for polynomial evaluations $\sum_{a \in F} \chi_F(f(a))$ unconditionally under standard Lean axioms.

**Main results**

- `FiniteField.abs_sum_quadraticChar_eval_add_leadingCoeff_le_of_even_squarefree`: refined even-degree Hasse--Weil bound including $\chi_F(\mathrm{lc}(D))$ with factor $\deg D - 2$.
- `FiniteField.abs_sum_quadraticChar_eval_le_of_odd_squarefree`: odd-degree squarefree Hasse--Weil bound with factor $\deg D - 1$.
- `FiniteField.abs_sum_quadraticChar_eval_le_of_squarefree`: uniform squarefree Hasse--Weil bound with factor $\deg D - 1$ for all $\deg D \ge 1$.
- `FiniteField.exists_squarefree_mul_sq`, `FiniteField.exists_eq_C_mul_sq_iff_isSquare_leadingCoeff_inv_mul`: squarefree-square decomposition of nonzero polynomials and leading-coefficient criterion for $c g^2$.
- `FiniteField.abs_sum_quadraticChar_eval_le_of_not_exists_eq_C_mul_sq`, `FiniteField.abs_sum_quadraticChar_eval_le_of_not_isSquare_leadingCoeff_inv_mul`, `FiniteField.abs_sum_quadraticChar_eval_le_of_monic_not_isSquare`: the general Weil bound for quadratic character sums of polynomials not of the form $c g^2$.
- `FiniteField.sum_quadraticChar_eval_of_natDegree_eq_one`, `FiniteField.sum_quadraticChar_C_mul_X_sq`, `FiniteField.lt_abs_sum_quadraticChar_C_mul_X_sq_of_not_isSquare`: exact degree-$1$ vanishing, evaluation on $c X^2$, and strict violation of the naive non-square bound when $c$ is a non-square in $F$.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*


### Rédei–Amano Triple Quadratic Residue Symbols and Reciprocity

`PaperLib.NumberTheory.LegendreSymbol.RedeiSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/RedeiSymbol.lean) · 88 public theorems · 9 definitions · 1,001 lines

This module formalizes the arithmetic of admissible Rédei prime pairs and triples, integer solutions of the Rédei–Amano ternary quadratic Diophantine equation $x^2 - p_1 y^2 - p_2 w^2 = 0$, the Rédei resultant and half-resultant, compatible triple solution pairs, the reduction of the Rédei element $\theta_{p_1, p_2} = x_2 + y_2 \sqrt{p_1}$ modulo a prime ideal above $p_3$, and Rédei's $(2\ 3)$-reciprocity law $[(p_1), (p_2), (p_3)]_2 = [(p_1), (p_3), (p_2)]_2$.

**Main definitions**

- `PaperLib.NumberTheory.IsRedeiPrimePair`: admissible pairs $(p_1, p_2)$ of distinct primes congruent to $1$ modulo $4$ with mutual Jacobi symbols equal to $1$, bridged to `TauCeti.kroneckerSym`.
- `PaperLib.NumberTheory.IsRedeiSolution`: primitive normalized integer solutions $(x, y, w)$ of $x^2 - p_1 y^2 - p_2 w^2 = 0$ with $2 \mid y$ and $(x - y) \bmod 4 = 1$.
- `PaperLib.NumberTheory.IsRedeiPrimeTriple`: pairwise admissible Rédei prime triples $(p_1, p_2, p_3)$.
- `PaperLib.NumberTheory.redeiResultant`, `PaperLib.NumberTheory.redeiHalfResultant`: the resultant $x_2 y_3 - x_3 y_2$ and half-resultant $x_2 \lfloor y_3 / 2 \rfloor - x_3 \lfloor y_2 / 2 \rfloor$.
- `PaperLib.NumberTheory.IsCompatibleRedeiTripleSolutions`: odd-divisor coprimality compatibility for pairs of Rédei solutions over $(p_1, p_2)$ and $(p_1, p_3)$.
- `PaperLib.NumberTheory.redeiModSqrt`, `PaperLib.NumberTheory.redeiThetaMod`, `PaperLib.NumberTheory.tripleQuadraticSymbol`: modular square-root representative, mod-$p_3$ Rédei element, and the triple quadratic residue symbol.

**Main results**

- `PaperLib.NumberTheory.IsRedeiPrimePair.of_jacobiSym_left`, `PaperLib.NumberTheory.IsRedeiPrimePair.symm`, `PaperLib.NumberTheory.IsRedeiPrimePair.kroneckerSym_left`, `PaperLib.NumberTheory.IsRedeiPrimePair.kroneckerSym_right`: symmetry, quadratic reciprocity reduction, and Kronecker symbol evaluation for admissible pairs.
- `PaperLib.NumberTheory.IsRedeiSolution.odd_fst`, `PaperLib.NumberTheory.IsRedeiSolution.odd_third`, `PaperLib.NumberTheory.IsRedeiSolution.coprime_snd_third`, `PaperLib.NumberTheory.IsRedeiSolution.snd_ne_zero`, `PaperLib.NumberTheory.IsRedeiSolution.snd_prime_mod_eight`, `PaperLib.NumberTheory.IsRedeiSolution.coprime_fst_snd`, `PaperLib.NumberTheory.IsRedeiSolution.gcd_snd_right`, `PaperLib.NumberTheory.IsRedeiSolution.jacobiSym_snd_eq_jacobiSym_two`, `PaperLib.NumberTheory.IsRedeiSolution.jacobiSym_half_snd_eq_one`: parity, coprimality, mod-$8$, and quadratic-residue invariants ($J(y / 2 \mid p_2) = 1$) of Rédei solutions.
- `PaperLib.NumberTheory.redeiResultant_eq_two_mul_half`, `PaperLib.NumberTheory.redeiResultant_mul_conj`, `PaperLib.NumberTheory.redeiHalfResultant_mul_conj`, `PaperLib.NumberTheory.jacobiSym_redeiResultant_eq_half`, `PaperLib.NumberTheory.jacobiSym_two_eq_of_even_halfResultant`, `PaperLib.NumberTheory.redeiHalfResultant_ne_zero`: norm-elimination identities, non-vanishing, and $2$-adic parity reciprocity for the resultant and half-resultant.
- `PaperLib.NumberTheory.redeiModSqrt_sq`, `PaperLib.NumberTheory.sq_mul_redeiThetaMod`, `PaperLib.NumberTheory.tripleQuadraticSymbol_eq_jacobiSym_redeiResultant`, `PaperLib.NumberTheory.tripleQuadraticSymbol_eq_kroneckerSym_halfResultant`, `PaperLib.NumberTheory.tripleQuadraticSymbol_mem_pair`, `PaperLib.NumberTheory.tripleQuadraticSymbol_sq`: bridges between `tripleQuadraticSymbol`, `redeiResultant`, and `TauCeti.kroneckerSym`, together with $\pm 1$-valuedness.
- `PaperLib.NumberTheory.jacobiSym_redeiResultant_symm`, `PaperLib.NumberTheory.tripleQuadraticSymbol_symm_23`: Rédei's $(2\ 3)$-reciprocity theorem.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Finite-Field Roots-of-Unity Finsets, Sumset Decompositions, and Sárközy's Conjecture

`PaperLib.NumberTheory.LegendreSymbol.SarkozyConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/SarkozyConjecture.lean) · 58 public theorems · 5 definitions · 852 lines

Flags: states conjecture(s)

This module develops reusable Layer 3 infrastructure for multiplicative roots-of-unity finsets `Z_d(F)` over finite fields, nontrivial additive sumset decompositions, and Sárközy's open conjecture on the additive indecomposability of nonzero quadratic residues modulo primes `p > 3`:

1. **Roots-of-unity and nonzero-square finsets**: `FiniteField.rootsOfUnityFinset F d` (the finset of solutions to `z ^ d = 1` in a finite field `F`), membership and coercion API, boundary cases (`d = 0`, `d = 1`, `d = |F| - 1`), multiplicative closure and divisibility monotonicity, ring-isomorphism equivariance, exact cyclic-group cardinality `|Z_d(F)| = Nat.gcd d (|F| - 1)` (and `|Z_d(F)| = d` when `d ∣ |F| - 1`), and `FiniteField.nonzeroSquaresFinset F` (the finset of nonzero squares in `F`), its multiplicative and `quadraticChar` API, its identification with `Finset.univ.erase 0` in characteristic `2`, and its identification with `Z_{(|F| - 1) / 2}(F)` in odd characteristic.
2. **Nontrivial sumset decompositions**: `FiniteField.HasNontrivialSumsetDecomp S` (existence of finsets `A, B` with `2 ≤ A.card`, `2 ≤ B.card`, and `(A : Set α) + (B : Set α) = (S : Set α)`), `Finset` sumset equivalence under `[DecidableEq α]`, commutativity WLOG ordering `|A| ≤ |B|`, `AddEquiv` invariance, left-cancellative cardinality obstruction (`S.card < 2`), and the explicit full-unit-group decomposition `Z_{p - 1}(ZMod p) = {0, (p - 1)/2} + {1, ..., (p - 1)/2}` for every prime `p ≥ 5`.
3. **Sárközy's Conjecture** (open standard Lean axioms `Prop`, following the `Mathlib` `RiemannHypothesis` pattern): `FiniteField.SarkozyConjectureAt p` (defined directly on `FiniteField.nonzeroSquaresFinset (ZMod p)`) and `FiniteField.SarkozyConjecture`, `_def` / `_iff` / nonzero-square / roots-of-unity (`p ≠ 2`) / quadratic-character reformulations, unconditional base cases at `p = 2`, `p = 3`, `p = 5`, and `p = 7` (via cardinality `< 2`, Cauchy–Davenport, and the sum-balance obstruction on `{1, 2, 4} ⊆ ZMod 7`), sharpness witnesses (`Z_2(ZMod 3)` and `Z_4(ZMod 5) = {0, 2} + {1, 2}`), and the standard Lean axioms conditional consequence for nonzero squares.

**Main declarations**

- `FiniteField.rootsOfUnityFinset`, `FiniteField.rootsOfUnityFinset_def`, `FiniteField.mem_rootsOfUnityFinset_iff`, `FiniteField.coe_rootsOfUnityFinset`, `FiniteField.one_mem_rootsOfUnityFinset`, `FiniteField.zero_notMem_rootsOfUnityFinset`, `FiniteField.ne_zero_of_mem_rootsOfUnityFinset`, `FiniteField.rootsOfUnityFinset_zero`, `FiniteField.rootsOfUnityFinset_one`, `FiniteField.rootsOfUnityFinset_subset_of_dvd`, `FiniteField.mul_mem_rootsOfUnityFinset`, `FiniteField.inv_mem_rootsOfUnityFinset`, `FiniteField.rootsOfUnityFinset_map_ringEquiv`, `FiniteField.rootsOfUnityFinset_card_sub_one_eq_univ_erase_zero`, `FiniteField.card_rootsOfUnityFinset_eq_gcd`, `FiniteField.card_rootsOfUnityFinset_of_dvd`, `FiniteField.mem_rootsOfUnityFinset_half_iff_isSquare`, `FiniteField.coe_rootsOfUnityFinset_half`, `FiniteField.mem_rootsOfUnityFinset_half_iff_quadraticChar_eq_one`, `FiniteField.card_rootsOfUnityFinset_half`: finite-field roots-of-unity finsets and their algebraic, enumerative, and quadratic-residue API.
- `FiniteField.nonzeroSquaresFinset`, `FiniteField.nonzeroSquaresFinset_def`, `FiniteField.mem_nonzeroSquaresFinset_iff`, `FiniteField.coe_nonzeroSquaresFinset`, `FiniteField.one_mem_nonzeroSquaresFinset`, `FiniteField.zero_notMem_nonzeroSquaresFinset`, `FiniteField.ne_zero_of_mem_nonzeroSquaresFinset`, `FiniteField.mul_mem_nonzeroSquaresFinset`, `FiniteField.inv_mem_nonzeroSquaresFinset`, `FiniteField.nonzeroSquaresFinset_map_ringEquiv`, `FiniteField.mem_nonzeroSquaresFinset_iff_quadraticChar_eq_one`, `FiniteField.nonzeroSquaresFinset_eq_univ_erase_zero_of_char_two`, `FiniteField.nonzeroSquaresFinset_eq_rootsOfUnityFinset_half`, `FiniteField.card_nonzeroSquaresFinset_of_char_two`, `FiniteField.card_nonzeroSquaresFinset_of_char_ne_two`: finite-field nonzero-square finsets, multiplicative and quadratic-character API, and identification with `rootsOfUnityFinset` in odd characteristic.
- `FiniteField.HasNontrivialSumsetDecomp`, `FiniteField.hasNontrivialSumsetDecomp_def`, `FiniteField.hasNontrivialSumsetDecomp_iff`, `FiniteField.hasNontrivialSumsetDecomp_iff_finset`, `FiniteField.HasNontrivialSumsetDecomp.symm`, `FiniteField.HasNontrivialSumsetDecomp.map_addEquiv`, `FiniteField.hasNontrivialSumsetDecomp_map_addEquiv_iff`, `FiniteField.two_le_card_of_hasNontrivialSumsetDecomp`, `FiniteField.not_hasNontrivialSumsetDecomp_of_card_lt_two`, `FiniteField.add_Icc_eq_rootsOfUnityFinset_pred`, `FiniteField.hasNontrivialSumsetDecomp_rootsOfUnityFinset_pred_of_five_le`, `FiniteField.not_hasNontrivialSumsetDecomp_zmod_three_units`: nontrivial additive sumset decompositions and the full-unit-group decomposition for primes `p ≥ 5`.
- `FiniteField.SarkozyConjectureAt`, `FiniteField.sarkozyConjectureAt_def`, `FiniteField.sarkozyConjectureAt_iff`, `FiniteField.sarkozyConjectureAt_iff_isSquare`, `FiniteField.sarkozyConjectureAt_iff_rootsOfUnity`, `FiniteField.sarkozyConjectureAt_iff_quadraticChar`, `FiniteField.SarkozyConjecture`, `FiniteField.sarkozyConjecture_def`, `FiniteField.sarkozyConjecture_iff`, `FiniteField.sarkozyConjecture_iff_rootsOfUnity`, `FiniteField.sarkozyConjectureAt_two`, `FiniteField.sarkozyConjectureAt_three`, `FiniteField.sarkozyConjectureAt_five`, `FiniteField.sarkozyConjectureAt_seven`, `FiniteField.hasNontrivialSumsetDecomp_zmod_five_units`, `FiniteField.not_add_eq_nonzeroSquares_of_sarkozyConjecture`: canonical standard Lean axioms formulation of Sárközy's conjecture, unconditional small-prime base cases, sharpness witnesses, and conditional consequence.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Sárközy 2012](https://doi.org/10.4064/aa155-1-4), *On additive decompositions of the set of quadratic residues modulo p*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Stepanov Auxiliary Polynomials, Character Multiplicity Bounds, and Square-Value Obstructions

`PaperLib.NumberTheory.LegendreSymbol.Stepanov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/Stepanov.lean) · 43 public theorems · 4 definitions · 980 lines

This module develops Hasse-derivative Frobenius vanishing on $X^q$-compositions and radical-clearing identities, non-squareness criteria for odd-degree and separable polynomials, two-variable non-vanishing of Stepanov auxiliary polynomials, Stepanov's multiplicity bound for quadratic-character level sets over finite fields, quantitative universal nonzero square-value existence over large finite fields of odd characteristic, and the extremal degree-$(q - 2)$ square-value obstruction when $q \equiv 3 \pmod{4}$.

**Main declarations**

- `Polynomial.card_mul_le_natDegree_of_forall_X_sub_C_pow_dvd`: root-multiplicity degree bound $M |S| \le \deg W$ over an integral domain.
- `Polynomial.hasseDeriv_comp_X_pow_card`, `Polynomial.hasseDeriv_comp_X_pow_card_mul`: vanishing of $\partial^{(k)}(g(X^q))$ for $1 \le k < q = |F|$ and the resulting Frobenius Leibniz rule.
- `Polynomial.exists_mul_hasseDeriv_pow_mul_X_pow_eq`: radical-clearing factorization $f^k \partial^{(k)}(f^E X^j) = f^E B$ with $\deg B \le k \deg f + j$.
- `Polynomial.not_isSquare_of_odd_natDegree`, `Polynomial.Separable.not_isSquare_of_one_le_natDegree`: odd-degree and positive-degree separable polynomials are not squares.
- `Polynomial.pow_card_eq_comp_X_pow_card`, `Polynomial.eq_of_eval_X_pow_eq`, `Polynomial.natDegree_coeff_mul_le`, `Polynomial.coeff_sum_monomial_fin`: Frobenius power composition $f^{|F|} = f(X^{|F|})$, uniqueness of $X^Q$-evaluations under $X$-degree $< Q$, coefficientwise $X$-degree product bound, and coefficients of finite monomial sums.
- `Polynomial.stepanov_two_var_ne_zero`, `Polynomial.stepanov_aux_poly_ne_zero`: non-vanishing of bivariate and block-expanded Stepanov auxiliary polynomials over odd-order finite fields.
- `Polynomial.stepanovU`, `Polynomial.stepanovV`, `Polynomial.stepanovAuxPoly`, `Polynomial.stepanovLowPoly`: Stepanov coefficient, auxiliary, and reduced low-degree polynomials, together with `_def`, `@[simp, grind =]` linearity lemmas, degree bounds, and the Hasse-jet specialization identity `Polynomial.stepanovLowPoly_eval_eq`.
- `Polynomial.stepanov_card_mul_le_of_forall_pow_eq`, `Polynomial.stepanov_card_mul_le_of_forall_quadraticChar_eq`: Stepanov multiplicity bounds for Euler-power fibers and quadratic-character level sets.
- `Polynomial.four_mul_card_filter_quadraticChar_eq_one_ge`, `Polynomial.exists_ne_zero_ne_one_isSquare_eval_of_cubic_le_card`: quantitative lower bound on quadratic-residue values and universal existence of $a \notin \{0, 1\}$ with $f(a)$ a nonzero square when $4 d^3 + 10 d^2 + 12 d + 4 \le |F|$.
- `Polynomial.X_sub_C_mul_X_sub_C_mul_eq_X_pow_card_sub_X`, `Polynomial.sub_mul_eval_eq_neg_one_of_natDegree_eq_card_sub_two`, `Polynomial.eval_eq_neg_eval_of_natDegree_eq_card_sub_two`, `Polynomial.not_exists_ne_isSquare_eval_of_natDegree_eq_card_sub_two`: extremal degree-$(q - 2)$ factorization $X^q - X$, opposite non-root values, and impossibility of two distinct nonzero square values when $q \equiv 3 \pmod{4}$.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Stepanov 1969](https://doi.org/10.1070/im1969v003n05abeh000834), *On the number of points of a hyperelliptic curve over a finite prime field*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*


### Zimmert Sets for Bianchi Groups

`PaperLib.NumberTheory.LegendreSymbol.ZimmertSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/ZimmertSet.lean) · 28 public theorems · 1 definitions · 401 lines

For a negative discriminant $D = -d < 0$ ($d = |D| \in \mathbb{N}$) of an imaginary quadratic field $\mathbb{Q}(\sqrt{D})$, Zimmert (1973) introduced the finite set $Z_d \subset \mathbb{N}$ of positive integers $n \neq 2$ satisfying $4 n^2 + 3 \le d$, $\left(\frac{-d}{p}\right) = -1$ for every odd prime $p \mid n$, and $n$ odd whenever $d \not\equiv 3 \pmod{8}$ (equivalently $D = -d \not\equiv 5 \pmod{8}$, so that $2$ is not inert in $\mathbb{Q}(\sqrt{D})$). For a squarefree integer $m > 0$, the field $\mathbb{Q}(\sqrt{-m})$ has $d = m$ when $m \equiv 3 \pmod{4}$ and $d = 4m$ when $m \equiv 1, 2 \pmod{4}$, and the cardinality of $Z_d$ yields a lower bound for the first Betti number (and rank of the free quotient) of the Bianchi group $\mathrm{PSL}_2(\mathcal{O}_{\mathbb{Q}(\sqrt{D})})$.

**Main declarations**

- `Nat.zimmertSet`: the Zimmert set $Z_d$ attached to $d = |D| \in \mathbb{N}$.
- `Nat.zimmertSet_def`, `Nat.mem_zimmertSet_iff`: definitional and membership API.
- `Nat.zimmertSet_finite`: finiteness of $Z_d$ via $n \le \lfloor \sqrt{(d - 3)/4} \rfloor$.
- `Nat.mem_zimmertSet_of_dvd`, `Nat.mul_mem_zimmertSet`: divisor closure (excluding $2$) and multiplicative closure within the bound $4 (ab)^2 + 3 \le d$.
- `Nat.one_mem_zimmertSet_iff`, `Nat.prime_mem_zimmertSet_iff`, `Nat.three_mem_zimmertSet_iff`, `Nat.four_mem_zimmertSet_iff`: exact membership criteria for $1$, odd primes, $3$, and $4$.
- `Nat.zimmertSet_eq_empty_of_lt_seven`, `Nat.zimmertSet_eq_singleton_one`, `Nat.zimmertSet_eq_ite_of_lt_thirtyNine`, `Nat.zimmertSet_eq_pair_one_three`, `Nat.zimmertSet_eq_singleton_one_of_lt_sixtySeven`: exact classification of $Z_d$ for all $d < 67$.
- `Nat.zimmertSet_forty`, `Nat.zimmertSet_fortyThree`, `Nat.zimmertSet_fortySeven`, `Nat.zimmertSet_sixtySeven`, `Nat.zimmertSet_seventyOne`, `Nat.zimmertSet_seventyNine`, `Nat.zimmertSet_eightyThree`: concrete nontrivial witnesses at genuine negative fundamental discriminants separating the arithmetic congruence conditions at $p = 3$ and $p = 2$.

**Sources**: [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Elstrodt, Grunewald & Mennicke 1998](https://doi.org/10.1007/978-3-662-03626-6), *Groups Acting on Hyperbolic Space*; [Grunewald & Schwermer 1981](https://doi.org/10.1016/0021-8693(81)90206-4), *Free non-abelian quotients of SL2 over orders of imaginary quadratic numberfields*


### Zolotarev's Permutation-Sign Criterion and the Frobenius–Zolotarev Theorem

`PaperLib.NumberTheory.LegendreSymbol.Zolotarev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LegendreSymbol/Zolotarev.lean) · 36 public theorems · 4 definitions · 658 lines

This module formalizes Zolotarev's permutation-sign homomorphism on `ZMod n`, translation parity on odd finite additive groups, Zolotarev's lemma for odd primes, and the Frobenius–Zolotarev theorem identifying the permutation sign of multiplication modulo any odd positive integer with the Jacobi symbol without appealing to quadratic reciprocity:

1. **Cycle lengths and evenness of translations on odd finite additive groups** (`Equiv.Perm`, `ZMod`): for any finite group `A` written additively and `b : A`, every disjoint cycle in `(Equiv.addRight b).cycleFactorsFinset` has support cardinality dividing `Fintype.card A`; when `Fintype.card A` is odd (in particular on `ZMod m` for odd `m`), both `Equiv.addRight b` and `Equiv.addLeft b` have permutation sign `1`.
2. **Unit left-multiplication permutations and Zolotarev's sign homomorphism** (`ZMod`): `ZMod.mulLeftPerm n : (ZMod n)ˣ →* Equiv.Perm (ZMod n)`, its restriction `ZMod.mulLeftNeZeroPerm n u` to `{x : ZMod n // x ≠ 0}`, and Zolotarev's homomorphism `ZMod.zolotarevHom n : (ZMod n)ˣ →* ℤˣ` given by `Equiv.Perm.sign ∘ ZMod.mulLeftPerm n`.
3. **Zolotarev's lemma for odd primes**: if `p ≠ 2` is prime and `g : (ZMod p)ˣ` has multiplicative order `p - 1`, then `ZMod.mulLeftPerm p g` is a single `(p - 1)`-cycle of sign `-1`; hence `ZMod.zolotarevHom p` is surjective with index-`2` kernel equal to `{u | IsSquare u}`, and its coercion to `ℤ` agrees with `quadraticChar (ZMod p)` and `legendreSym p`.
4. **Frobenius–Zolotarev theorem on odd moduli**: mixed-radix decomposition on `ZMod b₁ × ZMod b₂` proves denominator multiplicativity of `ZMod.zolotarevHom` across arbitrary odd positive factors `b₁, b₂`, yielding `(ZMod.zolotarevHom n u : ℤ) = jacobiSym (u : ZMod n).val n` and `(ZMod.zolotarevHom n (ZMod.unitOfIsCoprime a ha) : ℤ) = jacobiSym a n` for every odd `n`, accompanied by concrete sharpness witnesses at `n = 2`, `n = 4`, and `n = 15`.

**Main declarations**

- `Equiv.Perm.support_card_dvd_card_of_mem_cycleFactorsFinset_addRight`, `Equiv.Perm.sign_addRight_of_odd_card`, `Equiv.Perm.sign_addLeft_of_odd_card`: cycle-length divisibility and evenness of translations on odd-cardinality finite additive groups.
- `ZMod.support_card_dvd_of_mem_cycleFactorsFinset_addRight`, `ZMod.sign_addRight_of_odd`, `ZMod.sign_addLeft_of_odd`: modular specializations of translation cycle-length divisibility and parity on `ZMod m`.
- `ZMod.mulLeftPerm`, `ZMod.mulLeftNeZeroPerm`, `ZMod.zolotarevHom`: unit left-multiplication permutations on `ZMod n` and `{x : ZMod n // x ≠ 0}` and Zolotarev's sign homomorphism.
- `ZMod.isCycle_mulLeftPerm_of_orderOf_eq`, `ZMod.card_support_mulLeftPerm_of_orderOf_eq`, `ZMod.zolotarevHom_eq_neg_one_of_orderOf_eq`, `ZMod.zolotarevHom_surjective`, `ZMod.mem_ker_zolotarevHom_iff_isSquare`, `ZMod.index_ker_zolotarevHom`, `ZMod.coe_zolotarevHom_prime_eq_quadraticChar`, `ZMod.coe_zolotarevHom_unitOfIsCoprime_prime`, `ZMod.coe_zolotarevHom_unitOfCoprime_prime`: Zolotarev's lemma for odd primes.
- `ZMod.zolotarevHom_mul_of_odd`, `ZMod.coe_zolotarevHom_unitOfIsCoprime_eq_jacobiSym`, `ZMod.coe_zolotarevHom_unitOfCoprime_eq_jacobiSym`, `ZMod.coe_zolotarevHom_eq_jacobiSym_val`: Frobenius–Zolotarev odd-modulus multiplicativity and Jacobi-symbol evaluation.
- `ZMod.sign_addRight_one_zmod_two`, `ZMod.not_surjective_zolotarevHom_two`, `ZMod.zolotarevHom_four_neg_one`, `ZMod.coe_zolotarevHom_four_sharpness`, `ZMod.zolotarevHom_fifteen_two`, `ZMod.zolotarevHom_fifteen_two_sharpness`: concrete composite-modulus and even-modulus sharpness witnesses.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Lemmermeyer 2000](https://doi.org/10.1007/978-3-662-12893-0), *Reciprocity Laws*; [Brunyate & Clark 2014](https://doi.org/10.1007/s11139-014-9635-y), *Extending the Zolotarev-Frobenius approach to quadratic reciprocity*


