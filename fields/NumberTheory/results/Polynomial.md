# Polynomial

Area `PaperLib.NumberTheory.Polynomial` of DeepMind's PaperLib: 37 modules, 1,102 public theorems, 184 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CanonicalNumberSystem/Basic` | 81 | Polynomial Canonical Number Systems: Block Sums, Uniqueness, Shift, Roots, and Power Composition |
| `CanonicalNumberSystem/NegativeBase` | 93 | Negative-Base Radix Representations of Integers |
| `CanonicalNumberSystem/PenneyReduction` | 36 | Penney-Type Base Conversion via Pure Power Binomials |
| `CohnPerronDumasCapelli/DumasCapelliIrreducibility` | 24 | Dumas's `p`-adic Newton Polygon Criterion, Vahlen–Capelli, Perron, and Osada Irreducibility |
| `CoveringPolynomial/Basic` | 39 | Signed-Ternary Covering Polynomial Evaluation Sets over Commutative Rings and Prime Fields |
| `CoveringPolynomial/Pillar` | 4 | Breuillard–Varjú Covering Polynomial Theorem and Corollaries |
| `FiniteFieldDescartes` | 21 | Strong Finite-Field Descartes Rule Conjecture |
| `HoradamPolynomial/Basic` | 43 | Horadam Polynomials and Characteristic-$p$ Factorizations |
| `HoradamPolynomial/Discriminant` | 28 | Discriminants and Separability of Horadam Polynomials |
| `IntValuedIrreducibility/IntValuedBasis` | 36 | Integer-Valued Polynomials, Pólya's Binomial Basis, and Non-Noetherian Structure |
| `IntValuedIrreducibility/IntValuedPrufer` | 10 | Prüfer Domain Structure, Skolem Property, and Two-Generator Ideals of `Int(ℤ)` |
| `IntValuedIrreducibility/PolyaCohnPerron` | 27 | Pólya–Bhargava Fixed Divisors and Dominant-Coefficient Irreducibility in `ℤ[X]` |
| `IntegerChebyshev/Basic` | 83 | Integer Chebyshev Constants, Classical Interval Evaluation, and Quadratic Folding |
| `IntegerChebyshev/EnclosureBounds` | 19 | Interval Enclosures, Calibration Upper Bounds, and the Hilbert–Gorshkov–Aparicio Lower Bound |
| `IntegerChebyshev/LogPotential` | 78 | Extended Logarithmic Potentials, Coprime Resultants, and Uniform Cell Potentials |
| `IntegerChebyshev/MinimumPrinciple` | 9 | Riemann-Sphere Minimum Principle for Weighted Logarithmic Potential Differences |
| `KroneckerPolynomial/Basic` | 60 | Kronecker Polynomials, Divisibility Criteria, and Borwein Multiples |
| `KroneckerPolynomial/BlanksbyMontgomery` | 9 | Blanksby--Montgomery Effective Kronecker Gap |
| `KroneckerPolynomial/HornerCert` | 11 | Certified Horner-Tree Obstruction for Newman Polynomial Divisors |
| `KroneckerPolynomial/Newman` | 53 | Newman Polynomials, Root Annulus, Cyclotomic Multiples, and Hare–Mossinghoff Obstructions |
| `KroneckerPolynomial/RootCert` | 20 | Analytic Disjoint-Disc Root Certification, Scaled Integer Evaluation, and Chunked Bit Checks |
| `LacunaryPolynomial` | 75 | Lacunary Polynomial Splitting, Voutier's Corollary 2 Height Gap, and Effective Gap Criteria |
| `ModularRoots/Asymptotics` | 17 | Asymptotic Reciprocal Root-Sum Bounds via Finite Euler Products |
| `ModularRoots/Basic` | 44 | Modular Root Counting for Univariate and Multivariate Integral Polynomials |
| `ModularRoots/PolynomialTotient` | 51 | Generalized Multivariate Polynomial Totients |
| `ModularRoots/SchmidtStewart` | 12 | Hensel Lifting, Schmidt--Stewart Bounds, and Sharp Small-Degree Root Estimates |
| `ModularRoots/ThueLemma` | 14 | Thue's Lemma and Least Nonnegative Modular Residues |
| `NewmanPolynomial/Basic` | 37 | Newman Polynomials: Structure, Evaluation Bounds, Binary Digits, and Exponent Gaps |
| `NewmanPolynomial/DigitUniqueness` | 17 | Digit Uniqueness for Integer Polynomials Evaluated at Integer Bases |
| `Voutier/Chebyshev30` | 12 | Chebyshev's 30-Identity and Explicit Prime Bounds |
| `Voutier/ConfluentVandermonde` | 15 | Generalized Confluent Vandermonde Determinant and Hadamard Inequality |
| `Voutier/Interpolation` | 1 | Laurent–Voutier Master Interpolation Determinant Inequality |
| `Voutier/InterpolationForms` | 2 | Laurent–Voutier Interpolation Determinant Inequalities (Form 1 and Form 2) |
| `Voutier/LargeDegree` | 1 | Voutier's Corollary 2 for Degree `d ≥ 10` and Full Strong Induction |
| `Voutier/NonReciprocal` | 10 | Reductions for Voutier's Corollary 2: Non-Units, Non-Reciprocal Polynomials, and Prime Powers |
| `Voutier/Rodrigues` | 9 | Discrete Rodrigues Legendre Polynomials for Voutier's Bound |
| `Voutier/SmallDegree` | 1 | Voutier's Corollary 2 for Small Reciprocal Degrees `d ∈ {4, 6, 8}` |

### Polynomial Canonical Number Systems: Block Sums, Uniqueness, Shift, Roots, and Power Composition

`PaperLib.NumberTheory.Polynomial.CanonicalNumberSystem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/CanonicalNumberSystem/Basic.lean) · 81 public theorems · 10 definitions · 954 lines

Flags: 2 formalization caveats

This module develops the foundational algebraic theory of polynomial canonical number systems over $\mathbb{Z}[X]$, together with coefficient-restricted block polynomials over arbitrary associative rings:

1. **Block polynomials over an associative ring**: the coefficient-membership predicate `PaperLib.Polynomial.MemCoeffs` over any ring $R$, and the exact coefficient, `degree`, `natDegree`, and nonvanishing laws for block sums $\sum_{j=0}^n f_j X^{j d}$ when $\deg(f_j) < d$.
2. **Polynomial canonical number systems over $\mathbb{Z}[X]$**: the canonical digit set `PaperLib.Polynomial.cnsDigits` $D_p = \{0, \dots, |p(0)| - 1\}$, non-negative bounded-coefficient polynomials `PaperLib.Polynomial.MemCNSCoeffs`, finite digit representations `PaperLib.Polynomial.HasCNSRep`, canonical polynomial representatives `PaperLib.Polynomial.IsCNSPoly` and `PaperLib.Polynomial.cnsPoly`, the set of representable integers `PaperLib.Polynomial.cnsRepresentable`, uniqueness of bounded-coefficient representatives modulo $p$, and minimal representation length `PaperLib.Polynomial.cnsLen`.
3. **Low-digit shift formulas**: constant-term vanishing of `cnsPoly p (q * p.eval 0)`, length lower bound $2 \le \ell_p(q p(0))$ for $q \ne 0$, and preservation of representability, canonical polynomials (shifted by $C(r)$), and representation lengths under adding any digit $r \in D_p$.
4. **Simple complex roots criterion**: the complex zero locus `PaperLib.Polynomial.complexRoots`, complex separability `PaperLib.Polynomial.HasSimpleComplexRoots`, characterization via root multiplicities, and verification of `PaperLib.Polynomial.IsCNSPoly` by evaluation on all complex roots of a monic separable base polynomial.
5. **Power composition $p(X^k)$**: invariance of `PaperLib.Polynomial.cnsDigits`, functoriality of `PaperLib.Polynomial.IsCNSPoly`, `PaperLib.Polynomial.cnsRepresentable`, and `PaperLib.Polynomial.cnsPoly` under $X \mapsto X^k$, the length transformation $\ell_{p(X^k)}(z) = k (\ell_p(z) - 1) + 1$, its congruence $\ell_{p(X^k)}(z) \equiv 1 \pmod k$, and explicit interleaved-zero digit witnesses.

**Main definitions**

- `PaperLib.Polynomial.MemCoeffs`, `PaperLib.Polynomial.cnsDigits`, `PaperLib.Polynomial.MemCNSCoeffs`, `PaperLib.Polynomial.HasCNSRep`, `PaperLib.Polynomial.IsCNSPoly`, `PaperLib.Polynomial.cnsRepresentable`, `PaperLib.Polynomial.cnsPoly`, `PaperLib.Polynomial.cnsLen`, `PaperLib.Polynomial.complexRoots`, `PaperLib.Polynomial.HasSimpleComplexRoots`.

**Main results**

- `PaperLib.Polynomial.coeff_sum_mul_X_pow`, `PaperLib.Polynomial.memCoeffs_sum_mul_X_pow`, `PaperLib.Polynomial.degree_sum_mul_X_pow`, `PaperLib.Polynomial.natDegree_sum_mul_X_pow`, `PaperLib.Polynomial.sum_mul_X_pow_ne_zero`.
- `PaperLib.Polynomial.eq_of_memCNSCoeffs_of_dvd_sub`, `PaperLib.Polynomial.IsCNSPoly.unique`, `PaperLib.Polynomial.cnsPoly_eq_zero_iff`, `PaperLib.Polynomial.cnsLen_eq_natDegree_add_one`, `PaperLib.Polynomial.hasCNSRep_cnsLen_toNat_coeff`, `PaperLib.Polynomial.coeff_cnsPoly_cnsLen_sub_one_ne_zero`, `PaperLib.Polynomial.HasCNSRep.natCast_eq_coeff_cnsPoly`.
- `PaperLib.Polynomial.two_le_cnsLen_mul_eval_zero`, `PaperLib.Polynomial.coeff_zero_cnsPoly_mul_eval_zero`, `PaperLib.Polynomial.cnsRepresentable_mul_eval_zero_add`, `PaperLib.Polynomial.cnsPoly_mul_eval_zero_add`, `PaperLib.Polynomial.cnsLen_mul_eval_zero_add`, `PaperLib.Polynomial.exists_hasCNSRep_mul_eval_zero_add`, `PaperLib.Polynomial.cnsRepresentable_mul_abs_eval_zero_add`.
- `PaperLib.Polynomial.hasSimpleComplexRoots_iff_rootMultiplicity_le_one`, `PaperLib.Polynomial.hasSimpleComplexRoots_iff_rootMultiplicity_eq_one`, `PaperLib.Polynomial.isCNSPoly_of_aeval_complexRoots`, `PaperLib.Polynomial.cnsRepresentable_of_aeval_complexRoots`, `PaperLib.Polynomial.cnsPoly_eq_of_aeval_complexRoots`.
- `PaperLib.Polynomial.Monic.comp_X_pow`, `PaperLib.Polynomial.cnsDigits_comp_X_pow`, `PaperLib.Polynomial.isCNSPoly_comp_X_pow`, `PaperLib.Polynomial.cnsRepresentable_subset_comp_X_pow`, `PaperLib.Polynomial.cnsPoly_comp_X_pow`, `PaperLib.Polynomial.cnsLen_comp_X_pow`, `PaperLib.Polynomial.cnsLen_comp_X_pow_modEq`, `PaperLib.Polynomial.HasCNSRep.comp_X_pow`.

**Literature-linked results**

- *theorem, close match* — Block-sum coefficient preservation and behavior of canonical number system representations and lengths under power composition p(X^d). (4 declarations; Kátai & Kovács 1981)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Kovács 1981](https://doi.org/10.1007/bf01895142), *Canonical number systems in algebraic number fields*; [Kátai & Kovács 1981](https://doi.org/10.1007/bf01904880), *Canonical number systems in imaginary quadratic fields*


### Negative-Base Radix Representations of Integers

`PaperLib.NumberTheory.Polynomial.CanonicalNumberSystem.NegativeBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/CanonicalNumberSystem/NegativeBase.lean) · 93 public theorems · 8 definitions · 1,393 lines

For an integer radix $-b$ with $b \in \mathbb{N}$ and $b > 1$, every integer $z \in \mathbb{Z}$ admits a unique canonical expansion $$z = \sum_{j = 0}^{\ell - 1} u_j (-b)^j$$ with $\ell \ge 1$, digits $u_j \in \{0, \dots, b - 1\}$, and $(\ell = 1 \lor u_{\ell - 1} \ne 0)$ (no leading zeros except for the single-digit representation $[0]$ of $0$). Positive integers are precisely the nonzero integers of odd digit length, negative integers are precisely those of even digit length, and each digit-length stratum forms a contiguous integer interval partitioned into $b - 1$ contiguous sub-intervals by the leading digit.

**Main definitions**

- `PaperLib.Int.negRadixDiv`, `PaperLib.Int.negRadixMod`: Euclidean quotient and remainder upon division by $-b$, satisfying $z = (-b) \cdot \mathrm{negRadixDiv}(b, z) + \mathrm{negRadixMod}(b, z)$ and $\mathrm{negRadixMod}(b, z) < b$ for $1 \le b$.
- `PaperLib.Int.negRadixDigitsAux`, `PaperLib.Int.negRadixDigits`: little-endian digit list of $z \in \mathbb{Z}$ in base $-b$, with `[0]` at $z = 0$ and nonzero leading digit for $z \ne 0$.
- `PaperLib.Int.negRadixPoly`: canonical digit polynomial $\sum_{j = 0}^{\ell - 1} u_j X^j \in \mathbb{Z}[X]$ evaluating to $z$ at $-b$.
- `PaperLib.Int.negRadixLen`, `PaperLib.Int.negRadixLead`: canonical base-$(-b)$ digit length and most significant digit of $z \in \mathbb{Z}$.

**Main results**

- `PaperLib.Int.eq_neg_mul_negRadixDiv_add_negRadixMod`, `PaperLib.Int.negRadixMod_lt`, `PaperLib.Int.ofDigits_negRadixDigits`, `PaperLib.Int.negRadixDigits_unique`: existence and uniqueness of canonical base-$(-b)$ representations.
- `PaperLib.Int.negRadixLen_eq_two_mul_add_one_iff`, `PaperLib.Int.negRadixLen_eq_two_mul_iff`, `PaperLib.Int.odd_negRadixLen_iff`, `PaperLib.Int.even_negRadixLen_iff`, `PaperLib.Int.range_negRadixLen`, `PaperLib.Int.monotoneOn_negRadixLen`, `PaperLib.Int.antitoneOn_negRadixLen`: contiguous interval characterizations, sign--parity laws, surjectivity onto $\{1, 2, \dots\}$, and ray monotonicity.
- `PaperLib.Int.negRadixDigits_max_pos`, `PaperLib.Int.negRadixDigits_min_pos_succ`, `PaperLib.Int.negRadixDigits_min_neg`, `PaperLib.Int.negRadixDigits_max_neg`, `PaperLib.Int.negRadixLead_mono_of_pos`, `PaperLib.Int.negRadixLead_anti_of_neg`: explicit extremal expansions and fixed-length monotonicity of `PaperLib.Int.negRadixLead`.
- `PaperLib.Int.negRadixLen_add_le_or_eq_add_two`, `PaperLib.Int.negRadixLen_natCast_add_one`, `PaperLib.Int.negRadixLen_neg_natCast_add_one`, `PaperLib.Int.exists_negRadixLen_mul`: sharp addition, unit-step, and multiplication length laws.

**Literature-linked results**

- *theorem, close match* — Division-with-remainder identity for negative radices and exact length recurrences for positive and negative integers. (4 declarations; Kátai & Kovács 1981)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Kátai & Kovács 1981](https://doi.org/10.1007/bf01904880), *Canonical number systems in imaginary quadratic fields*


### Penney-Type Base Conversion via Pure Power Binomials

`PaperLib.NumberTheory.Polynomial.CanonicalNumberSystem.PenneyReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/CanonicalNumberSystem/PenneyReduction.lean) · 36 public theorems · 2 definitions · 831 lines

This module bridges negative-base radix representations of rational integers (`PaperLib.Int.negRadixDigits`, `PaperLib.Int.negRadixPoly`, `PaperLib.Int.negRadixLen`, `PaperLib.Int.negRadixLead`) with polynomial canonical number systems over $\mathbb{Z}[X]$, and establishes the general Penney base-conversion reduction modulo monic divisors of pure power binomials $X^d + c$:

1. **Negative-radix bridge for $X + b$**: for every integer radix $-b$ with $b > 1$, the linear polynomial $X + C(b) \in \mathbb{Z}[X]$ has canonical digit set $\{0, \dots, b - 1\}$, canonically represents every integer $z \in \mathbb{Z}$ (`cnsRepresentable = Set.univ`), and has unique canonical representative polynomial `PaperLib.Int.negRadixPoly b z` and minimal representation length `PaperLib.Int.negRadixLen b z`.
2. **Leading-digit $p$-length**: the leading-digit length functional `PaperLib.Polynomial.cnsLeadLen` $\lambda_{p, -c}(z) = \ell_p(\mathrm{lead}_{-c}(z))$, together with its evaluation at $0$, single-digit evaluations, representability extension below $c$, and uniform positivity bound $1 \le \lambda_{p, -c}(z)$.
3. **Vieta constant-term identity and root simplicity**: for $1 \le c$ and $1 \le d$, every divisor $p \in \mathbb{Z}[X]$ of $X^d + c$ has simple complex roots (`PaperLib.Polynomial.HasSimpleComplexRoots`); every monic divisor satisfies $|p(0)|^d = c^{\mathrm{natDegree}(p)}$; and when $|p(0)| > 1$ and $\mathrm{natDegree}(p) < d$, one has $|p(0)| < c$.
4. **General Penney base-conversion theorem**: equivalence of the multiple-only and full digit-block length bounds below $c$, and for any monic divisor $p \mid (X^d + c)$ with $|p(0)| > 1$, $\mathrm{natDegree}(p) < d$, representable multiples $q |p(0)|$ below $c$, and block lengths bounded by $d$, full integer representability $Z_p = \mathbb{Z}$, block-sum decomposition of `cnsPoly p z`, and the exact length formula $\ell_p(z) = d (\ell_{-c}(z) - 1) + \lambda_{p, -c}(z)$.
5. **Block-width obstruction benchmark**: the monic separable polynomial `PaperLib.Polynomial.penneyObstructionPoly` $p(X) = X^2 + 4X + 8$ dividing $X^4 + 64$ satisfies $8q \in Z_p$ and $\ell_p(8q) = 4$ for $1 \le q \le 6$, whereas $56 = 8 \cdot 7 \in Z_p$ has canonical polynomial $X^6 + 4X^5 + 7X^4 + X^2 + 4X$ of length $\ell_p(56) = 7 > 4$.

**Main definitions**

- `PaperLib.Polynomial.cnsLeadLen`, `PaperLib.Polynomial.penneyObstructionPoly`.

**Main results**

- `PaperLib.Polynomial.cnsDigits_X_add_C`, `PaperLib.Polynomial.isCNSPoly_X_add_C_negRadixPoly`, `PaperLib.Polynomial.cnsRepresentable_X_add_C`, `PaperLib.Polynomial.cnsPoly_X_add_C`, `PaperLib.Polynomial.cnsLen_X_add_C`, `PaperLib.Polynomial.hasCNSRep_X_add_C_negRadixDigits`.
- `PaperLib.Polynomial.cnsLeadLen_zero`, `PaperLib.Polynomial.cnsLeadLen_natCast_of_lt`, `PaperLib.Polynomial.cnsLeadLen_natCast_of_mem_cnsDigits`, `PaperLib.Polynomial.natCast_mem_cnsRepresentable_of_lt`, `PaperLib.Polynomial.one_le_cnsLeadLen`.
- `PaperLib.Polynomial.hasSimpleComplexRoots_X_pow_add_C`, `PaperLib.Polynomial.hasSimpleComplexRoots_of_dvd_X_pow_add_C`, `PaperLib.Polynomial.natAbs_eval_zero_pow_eq_pow_natDegree`, `PaperLib.Polynomial.natAbs_eval_zero_lt_of_dvd_X_pow_add_C`.
- `PaperLib.Polynomial.forall_lt_cnsRepresentable_and_cnsLen_le_iff`, `PaperLib.Polynomial.isCNSPoly_sum_negRadixDigits_of_dvd_X_pow_add_C`, `PaperLib.Polynomial.mem_cnsRepresentable_of_dvd_X_pow_add_C`, `PaperLib.Polynomial.cnsRepresentable_eq_univ_of_dvd_X_pow_add_C`, `PaperLib.Polynomial.cnsPoly_eq_sum_negRadixDigits_of_dvd_X_pow_add_C`, `PaperLib.Polynomial.cnsLen_eq_of_dvd_X_pow_add_C`, `PaperLib.Polynomial.penney_cns_reduction`, `PaperLib.Polynomial.penney_cns_reduction_of_mul_natAbs`.
- `PaperLib.Polynomial.monic_penneyObstructionPoly`, `PaperLib.Polynomial.hasSimpleComplexRoots_penneyObstructionPoly`, `PaperLib.Polynomial.natAbs_eval_zero_penneyObstructionPoly`, `PaperLib.Polynomial.mul_penneyObstructionPoly`, `PaperLib.Polynomial.penneyObstructionPoly_dvd_X_pow_four_add_C`, `PaperLib.Polynomial.cnsRepresentable_and_cnsLen_penneyObstructionPoly_eight_mul`, `PaperLib.Polynomial.cnsRepresentable_penneyObstructionPoly_fifty_six`, `PaperLib.Polynomial.cnsPoly_penneyObstructionPoly_fifty_six`, `PaperLib.Polynomial.cnsLen_penneyObstructionPoly_fifty_six`.

**Literature-linked results**

- *theorem, close match* — Bridge between linear CNS X + b and negative-base digits and Penney base-conversion reduction modulo divisors of pure power binomials. (4 declarations; Kátai & Kovács 1981)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Kátai & Kovács 1981](https://doi.org/10.1007/bf01904880), *Canonical number systems in imaginary quadratic fields*


### Dumas's `p`-adic Newton Polygon Criterion, Vahlen–Capelli, Perron, and Osada Irreducibility

`PaperLib.NumberTheory.Polynomial.CohnPerronDumasCapelli.DumasCapelliIrreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/CohnPerronDumasCapelli/DumasCapelliIrreducibility.lean) · 24 public theorems · 1 definitions · 1,000 lines

This module develops classical and `p`-adic irreducibility criteria for univariate polynomials, built on canonical `Mathlib` and `TauCeti` carriers under standard Lean axioms. For odd-degree and odd-prime-power binomials, see `Mathlib.FieldTheory.KummerExtension` (`irreducible_X_pow_sub_C_iff_forall_prime_of_odd` and `irreducible_X_pow_sub_C_iff_of_prime_pow_of_ne_two`).

**Main definitions**

- `PaperLib.NumberTheory.Polynomial.intPadicAddValuation`: the induced `p`-adic additive valuation `ℤ → WithTop ℝ` obtained by restricting `TauCeti.padicRealValuation p` along `Int.castRingHom ℚ_[p]`.

**Main results**

- `PaperLib.NumberTheory.Polynomial.padicRealValuation_of_ne_zero`, `PaperLib.NumberTheory.Polynomial.padicRealValuation_natCast`, `PaperLib.NumberTheory.Polynomial.padicRealValuation_intCast`, and `PaperLib.NumberTheory.Polynomial.padicRealValuation_ratCast`: evaluation bridges for `TauCeti.padicRealValuation p` on nonzero `p`-adic, natural, integer, and rational arguments.
- `PaperLib.NumberTheory.Polynomial.intPadicAddValuation_apply`, `PaperLib.NumberTheory.Polynomial.intPadicAddValuation_of_ne_zero`, `PaperLib.NumberTheory.Polynomial.intPadicAddValuation_natCast`, `PaperLib.NumberTheory.Polynomial.intPadicAddValuation_p`, `PaperLib.NumberTheory.Polynomial.intPadicAddValuation_eq_top_iff`, and `PaperLib.NumberTheory.Polynomial.intPadicAddValuation_nonneg`: semantic API for `PaperLib.NumberTheory.Polynomial.intPadicAddValuation`.
- `PaperLib.NumberTheory.Polynomial.dumas_padicNewtonPolygon_mul`: Dumas's `p`-adic Minkowski-sum theorem for Newton polygons and additivity of Newton slope multisets with respect to `TauCeti.padicRealValuation p`.
- `PaperLib.NumberTheory.Polynomial.dumas_newtonPolygon_minkowskiSum_irreducible`: Dumas's `p`-adic Newton polygon irreducibility theorem in `ℚ_[p][X]` for a single primitive segment of slope `-m / n` with `Nat.Coprime m n`.
- `PaperLib.NumberTheory.Polynomial.dumas_irreducible_rat`, `PaperLib.NumberTheory.Polynomial.dumas_irreducible_int`, and `PaperLib.NumberTheory.Polynomial.eisenstein_irreducible_of_dumas`: rational, integral, and classical Eisenstein specializations.
- `PaperLib.NumberTheory.Polynomial.capelli_twoPow_irreducible_iff`, `PaperLib.NumberTheory.Polynomial.sophieGermain_binomial_factorization`, `PaperLib.NumberTheory.Polynomial.not_irreducible_X_pow_four_add_four`, `PaperLib.NumberTheory.Polynomial.irreducible_X_pow_four_add_two_rat`, and `PaperLib.NumberTheory.Polynomial.irreducible_X_pow_six_sub_two_rat`: two-power specialization of the Vahlen–Capelli criterion (`TauCeti.X_pow_sub_C_irreducible_iff_forall_prime`), Sophie Germain's factorization and `4 ∣ n` sharpness counterexample, and concrete rational binomials.
- `PaperLib.NumberTheory.Polynomial.perron_dominantCoeff_irreducible` and `PaperLib.NumberTheory.Polynomial.perron_dominantCoeff_irreducible_rat`: Perron's (1907) dominant-next-coefficient irreducibility criterion in `ℤ[X]` and `ℚ[X]`.
- `PaperLib.NumberTheory.Polynomial.osada_primeConstant_irreducible` and `PaperLib.NumberTheory.Polynomial.osada_primeConstant_irreducible_rat`: Osada's (1987) prime-constant-term irreducibility criterion in `ℤ[X]` and `ℚ[X]`.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Signed-Ternary Covering Polynomial Evaluation Sets over Commutative Rings and Prime Fields

`PaperLib.NumberTheory.Polynomial.CoveringPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/CoveringPolynomial/Basic.lean) · 39 public theorems · 6 definitions · 1,199 lines

This module develops the foundational theory of degree-$n$ signed-ternary polynomial evaluation sets $P_n(a) \subseteq R$ over commutative rings and finite prime fields $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$, working entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Evaluation sets and polynomial characterization**: `PaperLib.Polynomial.signedTernaryEvalSet`, the equivalence with evaluations of polynomials of `natDegree ≤ n` with coefficients in $\{-1, 0, 1\}$, and prime-field specialization.
2. **Algebraic and cardinality properties**: base case $P_0(a) = \{-1, 0, 1\}$, negation symmetry $-P_n(a) = P_n(a)$, monotonicity in $n$, additive/affine step recurrences, block decomposition $P_{m+k+1}(a) = P_m(a) + a^{m+1} P_k(a)$, and the upper bound $|P_n(a)| \le 3^{n+1}$.
3. **Unconditional prime-field covering and zero-collision bounds**: the half-size covering criterion ($|P_m(a)| > p / 2 \implies P_{2m+1}(a) = \mathbb{F}_p$), root-counting bound on the collision set `PaperLib.Polynomial.signedTernaryCollisionSet`, and super-square-root growth at scale $n_1 = \lfloor \frac{1}{2} \log p \rfloor_+$.
4. **Convergent prime-reciprocal sets**: `PaperLib.Polynomial.IsConvergentPrimeReciprocalSet`, indicator and bounded-partial-sum equivalences, and closure under finite sets and subsets.
5. **Small-prime witnesses and sharpness obstructions**: covering witnesses at $p = 2, 3, 5$, failure at $a \in \{0, 1, -1\}$, and the logarithmic degree lower bound $n \ge \frac{\log p}{\log 3} - 1$.

**Main definitions**

- `PaperLib.Polynomial.signedTernaryEvalSet`: degree-$n$ signed-ternary evaluation set $P_n(a)$ in a commutative ring $R$.
- `PaperLib.Polynomial.signedTernaryCollisionSet`: set of $a \in \mathbb{Z}/p\mathbb{Z}$ for which the evaluation map on $\{-1, 0, 1\}^{n+1}$ fails to be injective.
- `PaperLib.Polynomial.IsConvergentPrimeReciprocalSet`: predicate on $T \subseteq \mathbb{N}$ asserting all elements are prime and $\sum_{p \in T} 1 / p < \infty$.

**Main results**

- `PaperLib.Polynomial.mem_signedTernaryEvalSet_iff_exists_polynomial`: polynomial characterization of $P_n(a)$.
- `PaperLib.Polynomial.signedTernaryEvalSet_add_add_one`, `PaperLib.Polynomial.ncard_signedTernaryEvalSet_le`: block decomposition and $3^{n+1}$ bound.
- `PaperLib.Polynomial.signedTernaryEvalSet_eq_univ_of_half_lt_ncard`: half-size covering criterion over $\mathbb{F}_p$.
- `PaperLib.Polynomial.ncard_signedTernaryCollisionSet_le`, `PaperLib.Polynomial.ncard_signedTernaryCollisionSet_halfLog_le`: unconditional zero-collision bounds over $\mathbb{F}_p$.
- `PaperLib.Polynomial.isConvergentPrimeReciprocalSet_iff_bddAbove_finset_sum`: partial-sum characterization of convergent prime-reciprocal sets.
- `PaperLib.Polynomial.not_exists_signedTernaryEvalSet_eq_univ_of_mem_zero_one_neg_one`, `PaperLib.Polynomial.not_exists_signedTernaryEvalSet_eq_univ_of_lt_inv_log_three`: sharpness obstructions.

**Literature-linked results**

- *theorem, related* — Polynomial characterization, algebraic recurrences, half-size covering, zero-collision root-counting bounds, small-prime witnesses, and sharpness obstructions under standard Lean axioms. (10 declarations; Lidl & Niederreiter 1997)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Breuillard–Varjú Covering Polynomial Theorem and Corollaries

`PaperLib.NumberTheory.Polynomial.CoveringPolynomial.Pillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/CoveringPolynomial/Pillar.lean) · 4 public theorems · 0 definitions · 223 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

This module states the Breuillard–Varjú covering polynomial theorem over finite prime fields as an atomic peer-reviewed megatheorem (`PaperLib.Polynomial.breuillard_varju_covering_polynomial`) and derives its fixed-degree floor, unit-group restriction, and logarithmic-constant monotonicity corollaries (`@[megatheorem_corollary]`).

**Megatheorems (literature results taken as axioms)**

- `breuillard_varju_covering_polynomial` — Breuillard–Varjú covering polynomial theorem [Lidl & Niederreiter 1997]

**Main results**

- `PaperLib.Polynomial.breuillard_varju_covering_polynomial`: Breuillard–Varjú (2022) Theorem 2 and Proposition 13, asserting the existence of a convergent prime-reciprocal exceptional set $T$ such that for every $\varepsilon > 0$ and all sufficiently large primes $p \notin T$, at least $(1 - \varepsilon) p$ elements $a \in \mathbb{F}_p$ satisfy $P_n(a) = \mathbb{F}_p$ for some $n \le 10 \log p$.
- `PaperLib.Polynomial.covering_polynomial_corollaries`: unified corollary sharing the exceptional prime set $T$ from `PaperLib.Polynomial.breuillard_varju_covering_polynomial`, bundling the fixed-degree floor form, unit-group restriction, and logarithmic-constant monotonicity.
- `PaperLib.Polynomial.breuillard_varju_covering_polynomial_floor`, `PaperLib.Polynomial.breuillard_varju_covering_polynomial_units`, `PaperLib.Polynomial.breuillard_varju_covering_polynomial_mono`: standalone corollaries for the three conclusions.

**Literature-linked results**

- *theorem, related* — Megatheorem pillar and corollaries for E. Breuillard and P. P. Varjú (2022), Theorem 2 and Proposition 13, Probab. Theory Relat. Fields 184, 85-113, DOI: 10.1007/s00440-022-01122-z. (5 declarations; Lidl & Niederreiter 1997)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Strong Finite-Field Descartes Rule Conjecture

`PaperLib.NumberTheory.Polynomial.FiniteFieldDescartes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/FiniteFieldDescartes.lean) · 21 public theorems · 4 definitions · 440 lines

Flags: states conjecture(s)

Canonical open-conjecture `Prop` predicate and unconditional boundary results for the strong finite-field Descartes rule over prime-order subgroups of $(\mathbb{Z}/p\mathbb{Z})^\times$ (Li and Wu, 2026; Malavolta and Rosen, 2026).

**Main declarations**

- `PaperLib.ZMod.sparseSubgroupPoly`, `PaperLib.ZMod.sparseSubgroupPoly_def`, `PaperLib.ZMod.eval_sparseSubgroupPoly`, `PaperLib.ZMod.sparseSubgroupPoly_zero`, `PaperLib.ZMod.orderSubgroup`, `PaperLib.ZMod.orderSubgroup_def`, `PaperLib.ZMod.mem_orderSubgroup`, `PaperLib.ZMod.instDecidablePredMemOrderSubgroup`, `PaperLib.ZMod.orderSubgroup_eq_zpowers`, `PaperLib.ZMod.natCard_orderSubgroup_eq`, `PaperLib.ZMod.card_orderSubgroup_eq`, `PaperLib.ZMod.exists_orderOf_eq_of_dvd`.
- `PaperLib.ZMod.StrongFiniteFieldDescartesRuleFor`, `PaperLib.ZMod.strongFiniteFieldDescartesRuleFor_def`, `PaperLib.ZMod.strongFiniteFieldDescartesRuleFor_iff`, `PaperLib.ZMod.StrongFiniteFieldDescartesRuleFor.mono`, `PaperLib.ZMod.StrongFiniteFieldDescartesRule`, `PaperLib.ZMod.strongFiniteFieldDescartesRule_def`, `PaperLib.ZMod.strongFiniteFieldDescartesRule_iff`, `PaperLib.ZMod.StrongFiniteFieldDescartesRule.exists_eval_ne_zero`.
- `PaperLib.ZMod.card_roots_sparseSubgroupPoly_le_zero_of_k_eq_one`, `PaperLib.ZMod.card_roots_sparseSubgroupPoly_le_one_of_k_eq_two`, `PaperLib.ZMod.not_strongFiniteFieldDescartesRuleFor_of_one_le_delta`, `PaperLib.ZMod.strongFiniteFieldDescartesRuleFor_nonpos_delta`, `PaperLib.ZMod.strongFiniteFieldDescartesRuleFor_of_one_le_eps`, `PaperLib.ZMod.not_strongFiniteFieldDescartesRuleFor_of_nonpos_eps_of_pos_delta`.

**Literature-linked results**

- *conjecture, exact match* — Parameterized strong finite-field Descartes rule StrongFiniteFieldDescartesRuleFor(eps, delta): k-sparse polynomials with k &lt;= q^delta have at most eps*q roots in order-q subgroup. (1 declaration; Li & Wu 2026; Malavolta & Rosen 2026)
- *conjecture, exact match* — Strong finite-field Descartes rule conjecture (Li-Wu / Malavolta-Rosen): existence of constants eps in (0, 1) and delta > 0 satisfying StrongFiniteFieldDescartesRuleFor(eps, delta). (1 declaration; Li & Wu 2026; Malavolta & Rosen 2026)
- *theorem, close match* — Sparse subgroup polynomials, small-sparsity root bounds (k &lt;= 2), conjecture monotonicity, PIT consequence, and (eps, delta) boundary sharpness. (15 declarations; Li & Wu 2026; Malavolta & Rosen 2026; Kelley 2016; Baker & Lorscheid 2020)
- *theorem, exact match* — Prime-order q-torsion multiplicative subgroups of (Z/pZ)^x, cyclic generators, and cardinality equalities. (6 declarations; Lidl & Niederreiter 1994; Mullen & Panario 2013; Bourgain, Katz & Tao 2004)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Li & Wu 2026](https://doi.org/10.4230/lipics.itcs.2026.95), *Identity Testing for Circuits with Exponentiation Gates*; [Malavolta & Rosen 2026](https://doi.org/10.48550/arxiv.2606.08662), *Uncertainty Principles for the Number Theoretic Transform*; [Kelley 2016](https://doi.org/10.1112/s1461157016000334), *Roots of sparse polynomials over a finite field*; [Baker & Lorscheid 2020](https://doi.org/10.1016/j.jalgebra.2020.10.024), *Descartes' rule of signs, Newton polygons, and polynomials over hyperfields*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*


### Horadam Polynomials and Characteristic-$p$ Factorizations

`PaperLib.NumberTheory.Polynomial.HoradamPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/HoradamPolynomial/Basic.lean) · 43 public theorems · 5 definitions · 1,262 lines

This module develops the algebraic theory of the **Horadam polynomials** `PaperLib.Polynomial.horadamPolyW f g n` ($W_n(f, g)$) and `PaperLib.Polynomial.horadamPolyw f g n` ($w_n(f, g)$) over an arbitrary commutative ring `R`, defined as the Fibonacci-type and Lucas-type sequences satisfying $X_{n+2} = f \cdot X_{n+1} + g \cdot X_n$ with initial values $(W_0, W_1) = (0, 1)$ and $(w_0, w_1) = (2, f)$.

**Main definitions**

- `PaperLib.Polynomial.horadamPolyW`, `PaperLib.Polynomial.horadamPolyw`: Fibonacci-type and Lucas-type Horadam polynomials over an arbitrary commutative ring.

**Main results**

- `PaperLib.Polynomial.horadamPolyW_def`, `PaperLib.Polynomial.horadamPolyw_def`, `PaperLib.Polynomial.map_horadamPolyW`, `PaperLib.Polynomial.map_horadamPolyw`: identifications with Lucas sequences and coefficient base change.
- `PaperLib.Polynomial.horadamPolyW_X_one_eq_fibonacciPoly`, `PaperLib.Polynomial.horadamPolyW_X_neg_one_eq_chebyshevS`, `PaperLib.Polynomial.horadamPolyW_two_X_neg_one_eq_chebyshevU`, `PaperLib.Polynomial.horadamPolyw_X_neg_one_eq_chebyshevC`, `PaperLib.Polynomial.horadamPolyw_two_X_neg_one_eq_two_mul_chebyshevT`: bridges to Fibonacci (`Polynomial.fibonacciPoly`) and Chebyshev (`Polynomial.Chebyshev.S`, `U`, `C`, `T`) polynomials.
- `PaperLib.Polynomial.horadamPolyW_prime_pow_of_odd`, `PaperLib.Polynomial.horadamPolyW_two_pow`, `PaperLib.Polynomial.horadamPolyw_prime_pow`, `PaperLib.Polynomial.horadamPolyW_prime_pow_mul`, `PaperLib.Polynomial.horadamPolyw_prime_pow_mul`: universal characteristic-$p$ Frobenius factorizations.
- `PaperLib.Polynomial.dvd_horadamPolyW_sub_of_odd`, `PaperLib.Polynomial.dvd_horadamPolyW_sub_of_even`, `PaperLib.Polynomial.dvd_two_mul_horadamPolyW_sub_of_even`, `PaperLib.Polynomial.dvd_horadamPolyW_sub_of_even_of_invertible`, `PaperLib.Polynomial.dvd_horadamPolyW_sub_of_even_field`: Flórez–Higuita–Ramírez congruences modulo $f^2 + 4g$.
- `PaperLib.Polynomial.horadamPolyW_succ_eq_sum`, `PaperLib.Polynomial.exists_coeff_horadamPolyW_eq_sum`, `PaperLib.Polynomial.dvd_horadamPolyW_of_even`, `PaperLib.Polynomial.isCoprime_horadamPolyW_of_odd_of_isCoprime`, `PaperLib.Polynomial.isCoprime_horadamPolyW_of_odd`, `PaperLib.Polynomial.horadamPolyW_two_mul_add_one`, `PaperLib.Polynomial.horadamPolyW_two_mul_charTwo`, `PaperLib.Polynomial.horadamPolyW_two_mul_add_one_charTwo`: binomial expansion, parity divisibility/coprimality, and characteristic-$2$ squaring.
- `PaperLib.Polynomial.natDegree_horadamPolyW_linear`, `PaperLib.Polynomial.leadingCoeff_horadamPolyW_linear`, `PaperLib.Polynomial.natDegree_horadamPolyw_linear`, `PaperLib.Polynomial.leadingCoeff_horadamPolyw_linear`, `PaperLib.Polynomial.natDegree_horadamPolyW_one_linear`, `PaperLib.Polynomial.leadingCoeff_horadamPolyW_one_linear`: degree and leading-coefficient formulas over integral domains.

**Literature-linked results**

- *theorem, close match* — Proves recursive, functorial, Chebyshev-bridge, and characteristic-p Frobenius factorization identities for Horadam polynomials. (43 declarations; Horadam 1965; Horadam & Mahon 1985; Hoggatt & Long 1974; Hoggatt & Bicknell 1973)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Horadam & Mahon 1985](https://doi.org/10.1080/00150517.1985.12429849), *Pell and Pell-Lucas Polynomials*; [Hoggatt & Long 1974](https://doi.org/10.1080/00150517.1974.12430744), *Divisibility Properties of Generalized Fibonacci Polynomials*; [Hoggatt & Bicknell 1973](https://doi.org/10.1080/00150517.1973.12430825), *Roots of Fibonacci Polynomials*


### Discriminants and Separability of Horadam Polynomials

`PaperLib.NumberTheory.Polynomial.HoradamPolynomial.Discriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/HoradamPolynomial/Discriminant.lean) · 28 public theorems · 3 definitions · 1,256 lines

This module establishes the affine composition law for polynomial discriminants, closed-form discriminants for the rescaled Chebyshev polynomials `Polynomial.Chebyshev.C` and `Polynomial.Chebyshev.S` over arbitrary commutative rings, the Flórez–Higuita–Ramírez discriminant formulas for the Horadam polynomials `PaperLib.Polynomial.horadamPolyW (C a * X + C c) (C b) m` and `PaperLib.Polynomial.horadamPolyw (C a * X + C c) (C b) m` over integral domains, exact discriminants for `Polynomial.fibonacciPoly`, and field-level separability and squarefreeness criteria.

**Main results**

- `PaperLib.Polynomial.discr_comp_C_mul_X_add_C`, `PaperLib.Polynomial.discr_comp_C_mul_X`: affine composition laws `(p.comp (C a * X + C c)).discr = a ^ (p.natDegree * (p.natDegree - 1)) * p.discr` over any integral domain.
- `PaperLib.Polynomial.Chebyshev.derivative_C`, `PaperLib.Polynomial.Chebyshev.derivative_C_natCast`, `PaperLib.Polynomial.Chebyshev.X_sq_sub_four_mul_derivative_S_int`, `PaperLib.Polynomial.Chebyshev.X_sq_sub_four_mul_derivative_S`, `PaperLib.Polynomial.Chebyshev.resultant_S_succ_S`, `PaperLib.Polynomial.Chebyshev.resultant_C_S`: derivative and resultant identities for the rescaled Chebyshev polynomials `Chebyshev.C` and `Chebyshev.S`.
- `PaperLib.Polynomial.Chebyshev.discr_C_natCast`, `PaperLib.Polynomial.Chebyshev.mul_sq_discr_S_natCast`, `PaperLib.Polynomial.Chebyshev.discr_S_natCast`: exact discriminants of `Chebyshev.C R m` (`1 ≤ m`) and `Chebyshev.S R (m - 1)` (`1 ≤ m` in `m ^ 2`-scaled form and `3 ≤ m` directly) over any commutative ring `R`.
- `PaperLib.Polynomial.mul_sq_discr_horadamPolyW_linear`, `PaperLib.Polynomial.discr_horadamPolyW_linear`, `PaperLib.Polynomial.discr_horadamPolyw_linear`: Flórez–Higuita–Ramírez discriminant formulas for linear `f = C a * X + C c` and constant `g = C b` over integral domains.
- `PaperLib.Polynomial.mul_sq_discr_fibonacciPoly`, `PaperLib.Polynomial.discr_fibonacciPoly`: exact discriminants of `fibonacciPoly R m` over any commutative ring `R`.
- `PaperLib.Polynomial.separable_horadamPolyW_linear`, `PaperLib.Polynomial.squarefree_horadamPolyW_linear`, `PaperLib.Polynomial.separable_horadamPolyw_linear`, `PaperLib.Polynomial.squarefree_horadamPolyw_linear`, `PaperLib.Polynomial.separable_fibonacciPoly`, `PaperLib.Polynomial.squarefree_fibonacciPoly`: separability and squarefreeness over fields when `2 ≠ 0`, `a ≠ 0`, `b ≠ 0`, and `m ≠ 0` in `K`, together with `CharP` specializations `PaperLib.Polynomial.separable_horadamPolyW_linear_of_charP`, `PaperLib.Polynomial.squarefree_horadamPolyW_linear_of_charP`, `PaperLib.Polynomial.separable_horadamPolyw_linear_of_charP`, `PaperLib.Polynomial.squarefree_horadamPolyw_linear_of_charP`, `PaperLib.Polynomial.separable_fibonacciPoly_of_charP`, and `PaperLib.Polynomial.squarefree_fibonacciPoly_of_charP`.

**Literature-linked results**

- *theorem, close match* — Establishes affine composition laws for polynomial discriminants, closed-form Flórez-Higuita-Ramírez discriminant formulas for Horadam and Fibonacci polynomials, and separability criteria. (26 declarations; Flórez, Higuita & Ramírez 2018; Horadam 1965; Horadam & Mahon 1985; Hoggatt & Bicknell 1973)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Flórez, Higuita & Ramírez 2018](https://arxiv.org/abs/1808.01264), *The resultant, the discriminant, and the derivative of generalized Fibonacci polynomials*; [Horadam 1965](https://doi.org/10.1080/00150517.1965.12431416), *Basic Properties of a Certain Generalized Sequence of Numbers*; [Horadam & Mahon 1985](https://doi.org/10.1080/00150517.1985.12429849), *Pell and Pell-Lucas Polynomials*; [Hoggatt & Bicknell 1973](https://doi.org/10.1080/00150517.1973.12430825), *Roots of Fibonacci Polynomials*


### Integer-Valued Polynomials, Pólya's Binomial Basis, and Non-Noetherian Structure

`PaperLib.NumberTheory.Polynomial.IntValuedIrreducibility.IntValuedBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/IntValuedIrreducibility/IntValuedBasis.lean) · 36 public theorems · 9 definitions · 671 lines

This module formalizes the ring `Int(ℤ)` of integer-valued rational polynomials, Pólya's binomial `ℤ`-basis theorem via forward-difference Newton interpolation, and basic ring-theoretic obstructions (`¬ IsNoetherianRing`, `¬ IsBezout`, `¬ UniqueFactorizationMonoid`, and fraction field `RatFunc ℚ`) under standard Lean axioms.

**Main definitions**

- `PaperLib.NumberTheory.Polynomial.intValuedSubring`: the `ℤ`-subalgebra `Int(ℤ) ⊆ ℚ[X]` of rational polynomials taking integer values on `ℤ`.
- `PaperLib.NumberTheory.Polynomial.intValuedEval`: evaluation homomorphism `ev_n : intValuedSubring →ₐ[ℤ] ℤ` at `n : ℤ`.
- `PaperLib.NumberTheory.Polynomial.ofIntPoly`: canonical inclusion `ℤ[X] →ₐ[ℤ] intValuedSubring`.
- `PaperLib.NumberTheory.Polynomial.fwdDiffPoly`: forward-difference `ℚ`-linear endomorphism `Δ f(X) = f(X + 1) - f(X)` on `ℚ[X]`.
- `PaperLib.NumberTheory.Polynomial.intValuedBinomialBasis`: Pólya's free `ℤ`-module basis of `intValuedSubring` by binomial polynomials `Ring.choose X k`.
- `PaperLib.NumberTheory.Polynomial.intValuedDegreeLE`: bounded-degree `ℤ`-submodules of `intValuedSubring`.

**Main results**

- `PaperLib.NumberTheory.Polynomial.intValued_binomialPoly_zBasis` and `PaperLib.NumberTheory.Polynomial.intValued_existsUnique_binomial_expansion`: Pólya's free `ℤ`-module basis theorem with Newton forward-difference coordinates at `0`.
- `PaperLib.NumberTheory.Polynomial.finrank_intValuedDegreeLE`, `PaperLib.NumberTheory.Polynomial.two_smul_ringChoose_X_two`, and `PaperLib.NumberTheory.Polynomial.X_sq_binomial_expansion`: every bounded-degree stage `intValuedDegreeLE d` is finite and free of `ℤ`-rank `d + 1`, with explicit degree-`2` binomial expansions.
- `PaperLib.NumberTheory.Polynomial.exists_pos_clear_denom`, `PaperLib.NumberTheory.Polynomial.exists_pos_clear_denom_finset`, and `PaperLib.NumberTheory.Polynomial.intValued_modEq_of_denom`: denominator clearing and `p`-adic local constancy.
- `PaperLib.NumberTheory.Polynomial.not_isNoetherianRing_intValuedSubring`, `PaperLib.NumberTheory.Polynomial.not_isBezout_intValuedSubring`, `PaperLib.NumberTheory.Polynomial.not_uniqueFactorizationMonoid_intValuedSubring`, and `PaperLib.NumberTheory.Polynomial.isFractionRing_intValuedSubring`: structural obstructions and fraction field `RatFunc ℚ`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Prüfer Domain Structure, Skolem Property, and Two-Generator Ideals of `Int(ℤ)`

`PaperLib.NumberTheory.Polynomial.IntValuedIrreducibility.IntValuedPrufer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/IntValuedIrreducibility/IntValuedPrufer.lean) · 10 public theorems · 1 definitions · 1,303 lines

This module establishes the ideal-theoretic structure of the ring `Int(ℤ)` of integer-valued rational polynomials (`PaperLib.NumberTheory.Polynomial.intValuedSubring` from `PaperLib.NumberTheory.Polynomial.IntValuedIrreducibility.IntValuedBasis`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): inductive `p`-adic indicator polynomials, Prüfer invertibility and its canonical equivalent consequences (integral closure, ideal lattice distributivity, Chinese remainder theorem, valuation-ring localizations, and ideal flatness), Schur's prime-divisor lemma, the Skolem property, and the Gilmer–Smith two-generator theorem.

**Main results**

- `PaperLib.NumberTheory.Polynomial.exists_intValued_primePow_indicator`: inductive construction of `p`-adic indicator polynomials modulo `p^N` on `c + p^k ℤ`.
- `PaperLib.NumberTheory.Polynomial.intValuedSubring_prufer_fg_isUnit`: every nonzero finitely generated ideal of `intValuedSubring` is invertible as a fractional ideal in `RatFunc ℚ`.
- `PaperLib.NumberTheory.Polynomial.intValuedSubring_isIntegrallyClosed`: `intValuedSubring` is integrally closed in its field of fractions.
- `PaperLib.NumberTheory.Polynomial.intValuedSubring_ideal_inf_sup_distrib`: the ideal lattice of `intValuedSubring` is distributive (`I ⊓ (J ⊔ K) = (I ⊓ J) ⊔ (I ⊓ K)`).
- `PaperLib.NumberTheory.Polynomial.intValuedSubring_chineseRemainder`: finite Chinese remainder theorem for pairwise-compatible ideals of `intValuedSubring`.
- `PaperLib.NumberTheory.Polynomial.intValuedSubring_localization_valuationRing`: every prime localization of `intValuedSubring` is a valuation ring.
- `PaperLib.NumberTheory.Polynomial.intValuedSubring_flat_ideal`: every ideal of `intValuedSubring` is a flat module.
- `PaperLib.NumberTheory.Polynomial.schur_exists_prime_gt_dvd_eval`: Schur's theorem on arbitrarily large prime divisors of values of nonconstant integer polynomials.
- `PaperLib.NumberTheory.Polynomial.intValuedSubring_skolem`: Skolem's theorem that finite families generating `ℤ` pointwise generate the unit ideal in `intValuedSubring`.
- `PaperLib.NumberTheory.Polynomial.intValuedSubring_two_generated`: the Gilmer–Smith theorem that every finitely generated ideal of `intValuedSubring` is `2`-generated.

**Sources**: [Elliott 2006](https://doi.org/10.1016/j.jpaa.2005.09.003), *Binomial rings, integer-valued polynomials, and λ-rings*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Pólya–Bhargava Fixed Divisors and Dominant-Coefficient Irreducibility in `ℤ[X]`

`PaperLib.NumberTheory.Polynomial.IntValuedIrreducibility.PolyaCohnPerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/IntValuedIrreducibility/PolyaCohnPerron.lean) · 27 public theorems · 2 definitions · 1,218 lines

This module develops two classical arithmetic theories for univariate integer polynomials under standard Lean axioms: Pólya–Bhargava fixed divisors with generalized factorials, and dominant- coefficient / prime-value / Newton-polygon irreducibility criteria in `ℤ[X]`.

**Main definitions**

- `PaperLib.NumberTheory.Polynomial.fixedDivisorNat`: the nonnegative fixed divisor `d(f) : ℕ` of an integer polynomial `f : ℤ[X]`, defined as the absolute norm of its value ideal.

**Main results**

- `PaperLib.NumberTheory.Polynomial.span_fixedDivisorNat`, `PaperLib.NumberTheory.Polynomial.dvd_fixedDivisorNat_iff`, and `PaperLib.NumberTheory.Polynomial.C_inv_mul_map_mem_intValued_iff_dvd_fixedDivisorNat`: principal value-ideal generation, divisibility, and membership in `intValuedSubring`.
- `PaperLib.NumberTheory.Polynomial.bhargavaFactorial_dvd_of_fixed_subset`, `PaperLib.NumberTheory.Polynomial.bhargavaFactorial_affine_dvd_of_fixed`, `PaperLib.NumberTheory.Polynomial.fixedDivisorNat_dvd_factorial_mul_content`, `PaperLib.NumberTheory.Polynomial.fixedDivisorNat_dvd_factorial_of_isPrimitive`, and `PaperLib.NumberTheory.Polynomial.fixedDivisor_factorial_polya`: Bhargava's subset-factorial fixed-divisor theorem and Pólya's factorial bound.
- `PaperLib.NumberTheory.Polynomial.perron_root_count_lt_one`, `PaperLib.NumberTheory.Polynomial.perron_irreducible_of_dominantCoeff`, and `PaperLib.NumberTheory.Polynomial.perronCohn_irreducibility_dominantCoeff`: Perron's Rouché root distribution and dominant-coefficient irreducibility theorem.
- `PaperLib.NumberTheory.Polynomial.murty_root_norm_lt_of_re_nonneg`, `PaperLib.NumberTheory.Polynomial.murty_irreducible_of_prime_eval`, and `PaperLib.NumberTheory.Polynomial.cohn_base_irreducible_of_prime`: Murty's right half-plane root bound and prime-value criterion, and Cohn's base-`b` theorem (`b ≥ 3`).
- `PaperLib.NumberTheory.Polynomial.dumas_newtonPolygon_irreducible_int`: Dumas's `p`-adic Newton polygon irreducibility criterion in `ℤ[X]`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Rudin 1987, *Real and Complex Analysis*


### Integer Chebyshev Constants, Classical Interval Evaluation, and Quadratic Folding

`PaperLib.NumberTheory.Polynomial.IntegerChebyshev.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/IntegerChebyshev/Basic.lean) · 83 public theorems · 9 definitions · 1,166 lines

Flags: 1 formalization caveat

This module develops the analytical and algebraic foundations of classical (monic) and integer Chebyshev constants on subsets of `ℝ`:

1. **Submultiplicative Fekete convergence**: for any sequence `a : ℕ → ℝ` that is nonnegative and submultiplicative (`a (m + n) ≤ a m * a n`) for indices `≥ 1`, the `n`-th roots `(a n) ^ (n⁻¹)` converge as `n → ∞` to `sInf ((fun n ↦ (a n) ^ (n⁻¹)) '' Set.Ici 1)`, handling vanishing and strictly positive infima uniformly.
2. **Uniform polynomial norms and Chebyshev constants**: the supremum norms `polySupNorm K P` for `P : ℝ[X]` and `intPolySupNorm K P` for `P : ℤ[X]`, together with the degree-`n` extremal sequences `monicChebyshevSeq K n`, `intChebyshevSeq K n` and asymptotic constants `monicChebyshevConstant K`, `integerChebyshevConstant K`.
3. **Convergence, monotonicity, comparison, and classical interval evaluation**: Fekete convergence of `monicChebyshevSeq` and `intChebyshevSeq`, single-polynomial upper bounds and universal lower-bound criteria, set inclusion monotonicity, the comparison `monicChebyshevConstant K ≤ integerChebyshevConstant K` when `monicChebyshevConstant K ≤ 1`, and exact evaluation `monicChebyshevConstant (Set.Icc a b) = (b - a) / 4` via monic Chebyshev polynomials of the first kind.
4. **Reflection symmetry and quadratic folding**: the involutive ring automorphism `reflectOneSub : ℤ[X] ≃+* ℤ[X]` (`P ↦ P(1 - X)`), the injective composition homomorphism `compQuadFold : ℤ[X] →+* ℤ[X]` (`R ↦ R(X(1 - X))`) whose range is precisely the fixed subring `{P : ℤ[X] | reflectOneSub P = P}`, and the exact quadratic folding identity `integerChebyshevConstant (Set.Icc 0 1) ^ 2 = integerChebyshevConstant (Set.Icc 0 (1 / 4))`.

**Main declarations**

- `PaperLib.IntegerChebyshev.tendsto_rpow_inv_sInf_of_submultiplicative`: multiplicative Fekete limit lemma for nonnegative submultiplicative sequences on `Set.Ici 1`.
- `PaperLib.IntegerChebyshev.polySupNorm`, `PaperLib.IntegerChebyshev.intPolySupNorm`: uniform supremum norms of real and integer polynomials on `K : Set ℝ`.
- `PaperLib.IntegerChebyshev.monicChebyshevSeq`, `PaperLib.IntegerChebyshev.monicChebyshevConstant`: classical degree-`n` monic Chebyshev quantities and asymptotic Chebyshev constant `t_ℝ(K)`.
- `PaperLib.IntegerChebyshev.intChebyshevSeq`, `PaperLib.IntegerChebyshev.integerChebyshevConstant`: degree-`n` integer Chebyshev quantities and asymptotic integer Chebyshev constant `t_ℤ(K)`.
- `PaperLib.IntegerChebyshev.monicChebyshevConstant_le_integerChebyshevConstant`: comparison inequality `t_ℝ(K) ≤ t_ℤ(K)` on nonempty compact `K` when `t_ℝ(K) ≤ 1`.
- `PaperLib.IntegerChebyshev.monicChebyshevSeq_Icc`, `PaperLib.IntegerChebyshev.monicChebyshevConstant_Icc`: exact evaluation `M_n([a, b]) = 2 ((b - a) / 4)^n` (`1 ≤ n`) and `t_ℝ([a, b]) = (b - a) / 4`.
- `PaperLib.IntegerChebyshev.reflectOneSub`, `PaperLib.IntegerChebyshev.quadFoldPoly`, `PaperLib.IntegerChebyshev.compQuadFold`, `PaperLib.IntegerChebyshev.mem_range_compQuadFold_iff`: invariant subring characterization of reflection-symmetric integer polynomials as polynomials in `X(1 - X)`.
- `PaperLib.IntegerChebyshev.integerChebyshevConstant_unitInterval_sq`, `PaperLib.IntegerChebyshev.integerChebyshevConstant_unitInterval_eq_sqrt`: exact quadratic folding identities `t_ℤ([0, 1])^2 = t_ℤ([0, 1/4])` and `t_ℤ([0, 1]) = √(t_ℤ([0, 1/4]))`.

**Literature-linked results**

- *theorem, exact match* — Fekete's lemma for submultiplicative sequences, existence of classical and integer Chebyshev limits, evaluation t_R([a, b]) = (b - a)/4, and unit-interval symmetry t_Z([0, 1]) >= 1/4. (83 declarations; Fekete 1923; Borwein & Erdélyi 1996; Habsieger & Salvy 1997)

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*; [Borwein & Erdélyi 1996](https://doi.org/10.1090/s0025-5718-96-00702-8), *The integer Chebyshev problem*; [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Habsieger & Salvy 1997](https://doi.org/10.1090/s0025-5718-97-00829-6), *On integer Chebyshev polynomials*


### Interval Enclosures, Calibration Upper Bounds, and the Hilbert–Gorshkov–Aparicio Lower Bound

`PaperLib.NumberTheory.Polynomial.IntegerChebyshev.EnclosureBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/IntegerChebyshev/EnclosureBounds.lean) · 19 public theorems · 6 definitions · 733 lines

This module establishes the general polynomial interval enclosure inequalities and concrete unit interval bounds for the integer Chebyshev constant `PaperLib.IntegerChebyshev.integerChebyshevConstant`:

1. **Monotone root-product and coefficient-discrepancy interval enclosures**: upper bounds on `‖R.eval (w : ℂ)‖` across `w ∈ Set.Icc (t - H) (t + H)` in terms of products of shifted root distances `‖(t : ℂ) - ρ‖ + H`, together with a triangle-inequality perturbation bound `PaperLib.IntegerChebyshev.coeffDiscrepancyBound` for approximate root factorizations on `Set.Icc (t - H) (t + H) ∩ Set.Icc (-r) r`.
2. **Single- and two-factor calibration upper bounds**: exact evaluation of the uniform norms of `X(1 - X)` and `X^2(1 - X)^2(2X - 1)` on `Set.Icc 0 1`, yielding `integerChebyshevConstant (Set.Icc 0 1) ≤ 1 / 2` and `integerChebyshevConstant (Set.Icc 0 1) ≤ (Real.sqrt 5)⁻¹`.
3. **Hilbert–Gorshkov–Aparicio endpoint lower bound**: the Blaschke–Joukowsky and maximum modulus principle proof that `(Real.sqrt 2 - 1) ^ n ≤ intPolySupNorm (Set.Icc 0 1) P` for every nonzero `P : ℤ[X]` of degree at most `n` (`1 ≤ n`), whence `Real.sqrt 2 - 1 ≤ integerChebyshevConstant (Set.Icc 0 1)`.

**Main declarations**

- `PaperLib.IntegerChebyshev.norm_eval_prod_sub_le_of_mem_Icc`, `PaperLib.IntegerChebyshev.norm_eval_split_le_of_mem_Icc`, `PaperLib.IntegerChebyshev.norm_eval_complex_le_of_mem_Icc`, `PaperLib.IntegerChebyshev.abs_eval_real_le_of_mem_Icc`: monotone root-product interval enclosures for split, complex, and real polynomials on `Set.Icc (t - H) (t + H)`.
- `PaperLib.IntegerChebyshev.coeffDiscrepancyBound`, `PaperLib.IntegerChebyshev.norm_eval_sub_le_coeffDiscrepancyBound`, `PaperLib.IntegerChebyshev.norm_eval_le_approx_prod_add_coeffDiscrepancyBound`: coefficient-discrepancy perturbation bounds for approximate linear factorizations.
- `PaperLib.IntegerChebyshev.intPolySupNorm_unitInterval_quadFoldPoly`, `PaperLib.IntegerChebyshev.integerChebyshevConstant_unitInterval_le_one_half`: degree-`2` upper bound `t_ℤ([0, 1]) ≤ 1 / 2`.
- `PaperLib.IntegerChebyshev.degreeFiveAuxPoly`, `PaperLib.IntegerChebyshev.intPolySupNorm_unitInterval_degreeFiveAuxPoly`, `PaperLib.IntegerChebyshev.integerChebyshevConstant_unitInterval_le_inv_sqrt_five`: degree-`5` upper bound `t_ℤ([0, 1]) ≤ 1 / √5`.
- `PaperLib.IntegerChebyshev.sqrt_two_sub_one_pow_le_intPolySupNorm_unitInterval`, `PaperLib.IntegerChebyshev.sqrt_two_sub_one_le_integerChebyshevConstant_unitInterval`: the unconditional Hilbert–Gorshkov–Aparicio lower bound `√2 - 1 ≤ t_ℤ([0, 1])`.

**Literature-linked results**

- *theorem, close match* — Resultant integrality lower bounds and explicit rational polynomial witnesses bounding the integer Chebyshev constant of the unit interval. (19 declarations; Borwein & Erdélyi 1996; Habsieger & Salvy 1997; Borwein & Erdélyi 1995)

**Sources**: [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Borwein & Erdélyi 1996](https://doi.org/10.1090/s0025-5718-96-00702-8), *The integer Chebyshev problem*; [Habsieger & Salvy 1997](https://doi.org/10.1090/s0025-5718-97-00829-6), *On integer Chebyshev polynomials*; [Borwein, Pinner & Pritsker 2003](https://doi.org/10.1090/s0025-5718-03-01477-7), *Monic integer Chebyshev problem*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*


### Extended Logarithmic Potentials, Coprime Resultants, and Uniform Cell Potentials

`PaperLib.NumberTheory.Polynomial.IntegerChebyshev.LogPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/IntegerChebyshev/LogPotential.lean) · 78 public theorems · 13 definitions · 1,459 lines

Flags: 5 formalization caveats

Potential-theoretic and arithmetic infrastructure for integer Chebyshev problems on compact real intervals in extended real arithmetic $[-\infty, \infty)$: extended logarithmic norms and potentials with affine linearity in finite measures and exact $L^1(\mu)$-integrability characterization of $U_\mu(z) > -\infty$; the Fubini root-average identity, orthogonal projection contraction onto $[a, b]$, and circle-average harmonicity off $[a, b]$; nonvanishing and logarithmic Poisson bounds for resultants of non-associated irreducible integer polynomials; and the closed-form unimodal potential of the normalized uniform Lebesgue measure on $[a, b]$.

**Main declarations**

- `PaperLib.IntegerChebyshev.erealLogNorm`, `PaperLib.IntegerChebyshev.posLogNorm`, `PaperLib.IntegerChebyshev.negLogNorm`, `PaperLib.IntegerChebyshev.extLogPotential`, `PaperLib.IntegerChebyshev.realLogPotential`, `PaperLib.IntegerChebyshev.integrable_log_norm_sub_and_eq_of_extLogPotential_ne_bot`, `PaperLib.IntegerChebyshev.extLogPotential_eq_coe_realLogPotential_of_integrable`, `PaperLib.IntegerChebyshev.extLogPotential_eq_coe_realLogPotential_of_notMem`.
- `PaperLib.IntegerChebyshev.normLogLead`, `PaperLib.IntegerChebyshev.rootPotentialAvg`, `PaperLib.IntegerChebyshev.rootLogEvalAvg`, `PaperLib.IntegerChebyshev.extLogIntegral_poly_eq`, `PaperLib.IntegerChebyshev.mul_normLogLead_add_rootPotentialAvg_le_log`, `PaperLib.IntegerChebyshev.mul_normLogLead_add_rootPotentialAvg_prod_pow`.
- `PaperLib.IntegerChebyshev.projIccReal`, `PaperLib.IntegerChebyshev.norm_projIccReal_sub_le`, `PaperLib.IntegerChebyshev.norm_sub_projIccReal_le_norm_sub`, `PaperLib.IntegerChebyshev.extLogPotential_projIccReal_le`, `PaperLib.IntegerChebyshev.continuousOn_realLogPotential`, `PaperLib.IntegerChebyshev.circleAverage_realLogPotential_eq`.
- `PaperLib.IntegerChebyshev.resultant_ne_zero_of_irreducible_not_associated`, `PaperLib.IntegerChebyshev.one_le_abs_resultant_of_irreducible_not_associated`, `PaperLib.IntegerChebyshev.eval_map_ne_zero_of_irreducible_not_associated`, `PaperLib.IntegerChebyshev.mul_normLogLead_add_rootLogEvalAvg_eq_log_resultant`, `PaperLib.IntegerChebyshev.zero_le_mul_normLogLead_add_rootLogEvalAvg`.
- `PaperLib.IntegerChebyshev.uniformCellMeasure`, `PaperLib.IntegerChebyshev.cellPotentialAux`, `PaperLib.IntegerChebyshev.cellPotential`, `PaperLib.IntegerChebyshev.extLogPotential_uniformCellMeasure_ne_bot`, `PaperLib.IntegerChebyshev.extLogPotential_uniformCellMeasure_ofReal`, `PaperLib.IntegerChebyshev.realLogPotential_uniformCellMeasure_ofReal`, `PaperLib.IntegerChebyshev.strictAntiOn_cellPotential_Iic`, `PaperLib.IntegerChebyshev.strictMonoOn_cellPotential_Ici`, `PaperLib.IntegerChebyshev.cellPotential_midpoint`, `PaperLib.IntegerChebyshev.cellPotential_clamp_le`, `PaperLib.IntegerChebyshev.isLeast_cellPotential_Icc`.

**Literature-linked results**

- *theorem, close match* — Fubini reciprocity for logarithmic potentials and polynomial root measures, resultant identity for root log-evaluation averages, and closed-form evaluation of uniform cell potentials. (79 declarations; Ransford 1995; Saff & Totik 1997; Fekete 1923)

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*


### Riemann-Sphere Minimum Principle for Weighted Logarithmic Potential Differences

`PaperLib.NumberTheory.Polynomial.IntegerChebyshev.MinimumPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/IntegerChebyshev/MinimumPrinciple.lean) · 9 public theorems · 4 definitions · 1,256 lines

Formalization of the minimum principle on $\mathbb{C}$ for weighted logarithmic potential differences $$A(z) = U_\mu(z) - \sum_{j \in J} c_j \log|Q_j(z)| \in [-\infty, +\infty]$$ associated to a Borel probability measure $\mu$ supported on $[a, b] \subseteq \mathbb{R}$ and a finite family of nonzero complex polynomials $Q_j \in \mathbb{C}[X]$ of degrees $d_j \ge 1$ with nonnegative weights $c_j \ge 0$ satisfying the degree-budget condition $\sum_{j \in J} c_j d_j \le 1$, assuming $U_\mu(\rho) > -\infty$ at every active root $\rho$ of $Q_j$ ($c_j > 0$).

**Main declarations**

- `PaperLib.IntegerChebyshev.weightedPotentialDiff`: extended-real weighted potential difference $A(z) = U_\mu(z) - \sum_j c_j \log|Q_j(z)|$, with `weightedPotentialDiff_def`, `weightedPotentialDiff_zero_weights`, `weightedPotentialDiff_eq_top_of_eval_eq_zero`, and `weightedPotentialDiff_eq_coe_of_ne_bot_of_forall_ne_zero`.
- `PaperLib.IntegerChebyshev.min_sInf_Icc_neg_sum_le_weightedPotentialDiff`: the Riemann-sphere minimum principle $\min\{\inf_{x \in [a, b]} A(x),\, -\sum_j c_j \log|a_j|\} \le A(z)$ for all $z \in \mathbb{C}$.
- `PaperLib.IntegerChebyshev.le_weightedPotentialDiff_of_forall_mem_Icc`: ergonomic real-threshold formulation deducing $(m : \mathrm{EReal}) \le A(z)$ on $\mathbb{C}$ from $(m : \mathrm{EReal}) \le A(x)$ on $[a, b]$ and $m \le -\sum_j c_j \log|a_j|$.
- `PaperLib.IntegerChebyshev.exists_weightedPotentialDiff_lt_min_of_gt_one`: concrete sharpness witness showing that the minimum principle fails at $z = 100$ when the degree-budget bound $\sum_j c_j d_j \le 1$ is violated ($\sum_j c_j d_j = 2$).
- `PaperLib.IntegerChebyshev.neg_one_le_weightedPotentialDiff_uniformCellMeasure_zero_one` and `PaperLib.IntegerChebyshev.weightedPotentialDiff_uniformCellMeasure_zero_one_half`: intended-domain non-vacuity and sharpness check on `uniformCellMeasure 0 1` with $Q_0(X) = X$, $Q_1(X) = X - 1$, and weights $c_0 = c_1 = 1/2$, attaining the global minimum $-1$ at $z = 1/2$ despite on-interval logarithmic singularities at $0$ and $1$.

**Literature-linked results**

- *theorem, close match* — Minimum principle for weighted logarithmic potentials under the degree-budget constraint sum c_j deg Q_j &lt;= 1, asymptotic behavior at infinity, and degree-budget sharpness counterexample. (9 declarations; Saff & Totik 1997; Borwein & Erdélyi 1996; Borwein, Pinner & Pritsker 2003)

**Sources**: [Ransford 1995](https://doi.org/10.1017/cbo9780511623776), *Potential Theory in the Complex Plane*; [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Saff & Totik 1997](https://doi.org/10.1007/978-3-662-03329-6), *Logarithmic Potentials with External Fields*; [Borwein & Erdélyi 1996](https://doi.org/10.1090/s0025-5718-96-00702-8), *The integer Chebyshev problem*; [Borwein, Pinner & Pritsker 2003](https://doi.org/10.1090/s0025-5718-03-01477-7), *Monic integer Chebyshev problem*


### Kronecker Polynomials, Divisibility Criteria, and Borwein Multiples

`PaperLib.NumberTheory.Polynomial.KroneckerPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/KroneckerPolynomial/Basic.lean) · 60 public theorems · 5 definitions · 987 lines

This module develops the theory of Kronecker polynomials (monic integer polynomials whose complex roots lie in the closed unit disk), Kronecker's theorem on roots of unity, cyclotomic factorization, the divisibility characterization of Kronecker polynomials with nonzero constant term, restricted-coefficient integer polynomials (including Newman and Borwein polynomials), and lacunary Borwein multiples of cyclotomic products and Kronecker polynomials.

**Main definitions**

- `PaperLib.Polynomial.IsKronecker`: monic integer polynomials whose complex roots lie in the closed unit disk.
- `PaperLib.Polynomial.HasCoeffsIn`: nonzero polynomials over a semiring whose coefficients up to the natural degree lie in a given subset.
- `PaperLib.Polynomial.IsBorweinPoly`: nonzero integer polynomials with coefficients in `{-1, 0, 1}` and nonzero constant term.
- `PaperLib.Polynomial.IsNewmanPoly`: nonzero integer polynomials with coefficients in `{0, 1}` and constant term `1`.

**Main results**

- `PaperLib.Polynomial.isKronecker_def`, `PaperLib.Polynomial.isKronecker_iff`, `PaperLib.Polynomial.IsKronecker.monic`, `PaperLib.Polynomial.IsKronecker.ne_zero`, `PaperLib.Polynomial.IsKronecker.norm_le_one_of_isRoot`, `PaperLib.Polynomial.isKronecker_one`, `PaperLib.Polynomial.isKronecker_X`, `PaperLib.Polynomial.IsKronecker.mul`, `PaperLib.Polynomial.IsKronecker.pow`, `PaperLib.Polynomial.isKronecker_prod`, `PaperLib.Polynomial.isKronecker_cyclotomic`, `PaperLib.Polynomial.isKronecker_X_pow_sub_one`, `PaperLib.Polynomial.IsKronecker.of_monic_dvd`, `PaperLib.Polynomial.isKronecker_X_sub_one`, `PaperLib.Polynomial.not_isKronecker_X_sub_two`: API, closure, and witness lemmas for Kronecker polynomials.
- `PaperLib.Polynomial.IsKronecker.exists_pow_eq_one_of_aeval_eq_zero`, `PaperLib.Polynomial.IsKronecker.isPrimitiveRoot_of_aeval_eq_zero`: Kronecker's theorem that every nonzero complex root of a Kronecker polynomial is a root of unity.
- `PaperLib.Polynomial.IsKronecker.exists_eq_X_pow_mul_prod_cyclotomic`, `PaperLib.Polynomial.IsKronecker.exists_eq_prod_cyclotomic`: cyclotomic factorization of Kronecker polynomials in `ℤ[X]`.
- `PaperLib.Polynomial.cyclotomic_dvd_comp_X_pow`, `PaperLib.Polynomial.isKronecker_tfae`, `PaperLib.Polynomial.not_X_dvd_X_pow_sub_one_pow`: cyclotomic power-composition divisibility and the equivalence between being a Kronecker polynomial, dividing `K.comp (X ^ t)` for some `t > 1`, and dividing `(X ^ N - 1) ^ s` for some `N > 1`, `s ≥ 1` (for monic `K : ℤ[X]` with `K.coeff 0 ≠ 0`), together with a sharpness witness at `K = X`.
- `PaperLib.Polynomial.hasCoeffsIn_def`, `PaperLib.Polynomial.hasCoeffsIn_iff`, `PaperLib.Polynomial.isBorweinPoly_def`, `PaperLib.Polynomial.isBorweinPoly_iff`, `PaperLib.Polynomial.isNewmanPoly_def`, `PaperLib.Polynomial.isNewmanPoly_iff`, `PaperLib.Polynomial.IsNewmanPoly.isBorweinPoly`: API, closure, and witness lemmas for restricted-coefficient, Borwein, and Newman polynomials.
- `PaperLib.Polynomial.prod_X_pow_sub_one_eq_sum_powerset`, `PaperLib.Polynomial.monic_prod_X_pow_sub_one`, `PaperLib.Polynomial.isBorweinPoly_prod_X_pow_sub_one`: powerset expansion and Borwein property for strictly lacunary products `∏ s, (X ^ N s - 1)`.
- `PaperLib.Polynomial.prod_cyclotomic_pow_dvd_prod_X_pow_sub_one`, `PaperLib.Polynomial.exists_borwein_prod_X_pow_sub_one_of_prod_cyclotomic_pow`, `PaperLib.Polynomial.IsKronecker.exists_dvd_isBorweinPoly`, `PaperLib.Polynomial.not_exists_isBorweinPoly_of_coeff_zero_eq_zero`: explicit lacunary Borwein multiples of cyclotomic products and of Kronecker polynomials with nonzero constant term, with sharpness at zero constant term.

**Sources**: [Borwein 2002](https://doi.org/10.1007/978-0-387-21652-2), *Computational Excursions in Analysis and Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Kronecker 1857](https://doi.org/10.1515/crll.1857.53.173), *Zwei Sätze über Gleichungen mit ganzzahligen Coefficienten*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Borwein, Erdélyi & Kós 1999](https://doi.org/10.1112/s0024611599011831), *Littlewood-Type Problems on [0,1]*; [Odlyzko & Poonen 1993](https://doi.org/10.5169/seals-60430), *Zeros of polynomials with 0, 1 coefficients*


### Blanksby--Montgomery Effective Kronecker Gap

`PaperLib.NumberTheory.Polynomial.KroneckerPolynomial.BlanksbyMontgomery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/KroneckerPolynomial/BlanksbyMontgomery.lean) · 9 public theorems · 1 definitions · 1,165 lines

Flags: 1 formalization caveat

This module proves Hadamard's column $\ell^2$ determinant inequality for complex matrices via positive-semidefinite Gram matrices and establishes Blanksby and Montgomery's unconditional effective Kronecker gap theorem under standard Lean axioms.

**Main definitions**

- `PaperLib.Polynomial.blanksbyMontgomeryConst`: the effective gap threshold $1 + (30 n^2 \log(6 n))^{-1}$ for degree bound $n$.

**Main results**

- `PaperLib.Matrix.norm_det_sq_le_prod_sum_norm_sq`: Hadamard's determinant inequality $\|\det B\|^2 \le \prod_j \sum_i \|B_{ij}\|^2$ for any $B \in M_{m \times m}(\mathbb{C})$.
- `PaperLib.Polynomial.blanksbyMontgomeryConst_def`, `PaperLib.Polynomial.one_lt_blanksbyMontgomeryConst`, `PaperLib.Polynomial.blanksbyMontgomeryConst_pos`, `PaperLib.Polynomial.log_blanksbyMontgomeryConst_pos`, `PaperLib.Polynomial.blanksbyMontgomeryConst_strictAntiOn`: unfolding, positivity, and strict antitonicity of the threshold constant for $n \ge 1$.
- `PaperLib.Polynomial.exists_root_norm_ge_blanksbyMontgomery_of_not_isRootOfUnity`: every nonzero algebraic integer $\alpha \in \mathbb{C}$ of degree at most $n$ is either a root of unity or has a Galois conjugate $\beta$ satisfying $\|\beta\| \ge 1 + (30 n^2 \log(6 n))^{-1}$.
- `PaperLib.Polynomial.isRootOfUnity_or_exists_conj_norm_ge_blanksbyMontgomery`, `PaperLib.Polynomial.exists_root_norm_ge_blanksbyMontgomery_of_monic_aeval_eq_zero`: corollaries at the exact minimal-polynomial degree and for monic integer polynomials.

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Borwein 2002](https://doi.org/10.1007/978-0-387-21652-2), *Computational Excursions in Analysis and Number Theory*; [Blanksby & Montgomery 1971](https://doi.org/10.4064/aa-18-1-355-369), *Algebraic integers near the unit circle*; [Kronecker 1857](https://doi.org/10.1515/crll.1857.53.173), *Zwei Sätze über Gleichungen mit ganzzahligen Coefficienten*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Certified Horner-Tree Obstruction for Newman Polynomial Divisors

`PaperLib.NumberTheory.Polynomial.KroneckerPolynomial.HornerCert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/KroneckerPolynomial/HornerCert.lean) · 11 public theorems · 6 definitions · 752 lines

This module develops reusable certification infrastructure bridging binary bit-level divisibility checks, invariant-set Hare–Mossinghoff obstructions, and balanced `BVec` Horner-prefix certificates:

1. **Binary bit-product bridge**: equivalence between `PaperLib.Polynomial.natBitsPoly n` and `intListToPoly` on `n.testBit`, plus blockwise `checkProdBitsBlock` certification of Newman divisors (`PaperLib.Polynomial.isNewmanPoly_and_dvd_natBitsPoly_of_checkProdBitsBlocks`).
2. **Invariant-set Hare–Mossinghoff criterion**: general closure-based non-existence criterion for Newman multiples (`PaperLib.Polynomial.not_exists_isNewmanPoly_aeval_zero_of_invariant_set` and `PaperLib.Polynomial.not_exists_isNewmanPoly_dvd_of_invariant_set`).
3. **`BVec` Hare–Mossinghoff certificate checker & soundness**: subtree-factoring `PaperLib.Polynomial.BVec.allIdx_pair`, integer $\ell^1$ norm `PaperLib.Polynomial.polyL1Z`, monic remainder step `PaperLib.Polynomial.remModMonicStep`, perturbation bound `PaperLib.Polynomial.norm_eval_sub_le_of_norm_le`, pure-`ℤ` checker (`PaperLib.Polynomial.checkHMBranch`, `PaperLib.Polynomial.checkHMLeaf`, `PaperLib.Polynomial.checkHMHeader`), and soundness `PaperLib.Polynomial.not_exists_isNewmanPoly_dvd_of_hmCert`.

**Main definitions**

- `PaperLib.Polynomial.polyL1Z`, `PaperLib.Polynomial.remModMonicStep`
- `PaperLib.Polynomial.checkHMBranch`, `PaperLib.Polynomial.checkHMLeaf`, `PaperLib.Polynomial.checkHMHeader`

**Main results**

- `PaperLib.Polynomial.natBitsPoly_eq_intListToPoly_ofFn`, `PaperLib.Polynomial.dvd_natBitsPoly_of_checkProdBitsBlocks`, `PaperLib.Polynomial.isNewmanPoly_and_dvd_natBitsPoly_of_checkProdBitsBlocks`
- `PaperLib.Polynomial.not_exists_isNewmanPoly_aeval_zero_of_invariant_set`, `PaperLib.Polynomial.not_exists_isNewmanPoly_dvd_of_invariant_set`
- `PaperLib.Polynomial.BVec.allIdx_pair`, `PaperLib.Polynomial.polyL1Z_nil`, `PaperLib.Polynomial.polyL1Z_cons`, `PaperLib.Polynomial.intListToPoly_remModMonicStep`, `PaperLib.Polynomial.norm_eval_sub_le_of_norm_le`, `PaperLib.Polynomial.not_exists_isNewmanPoly_dvd_of_hmCert`

**Sources**: [Borwein 2002](https://doi.org/10.1007/978-0-387-21652-2), *Computational Excursions in Analysis and Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Hare & Mossinghoff 2014](https://doi.org/10.1216/rmj-2014-44-1-113), *Negative Pisot and Salem numbers as roots of Newman polynomials*; [Odlyzko & Poonen 1993](https://doi.org/10.5169/seals-60430), *Zeros of polynomials with 0, 1 coefficients*


### Newman Polynomials, Root Annulus, Cyclotomic Multiples, and Hare–Mossinghoff Obstructions

`PaperLib.NumberTheory.Polynomial.KroneckerPolynomial.Newman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/KroneckerPolynomial/Newman.lean) · 53 public theorems · 8 definitions · 957 lines

Flags: 1 formalization caveat

This module develops structural properties and divisibility obstructions for Newman polynomials (`PaperLib.Polynomial.IsNewmanPoly`, nonzero integer polynomials with coefficients in `{0, 1}` and constant term `1`):

1. **Positivity, monicity, reversal, and real-root obstruction**: monicity, closure under `Polynomial.reverse`, lower bound `1 ≤ N.aeval r` for `0 ≤ r`, and non-divisibility by any polynomial with a nonnegative real root.
2. **Odlyzko–Poonen root annulus**: `Real.goldenRatio⁻¹ < ‖α‖ < Real.goldenRatio` for every complex root `α` of a Newman polynomial, with witnesses at `-1` and `2`.
3. **Dubickas cyclotomic multiplier theorem**: sparse geometric multipliers preserve Newman polynomials, yielding Newman multiples of `f * ∏ d ∈ S, cyclotomic d ℤ ^ b d` whenever `0 ∉ S` and `1 ∉ S`.
4. **Negative Pisot and negative Salem numbers**: `PaperLib.Real.IsNegativePisot`, `PaperLib.Real.IsNegativeSalem`, Galois-conjugate characterizations, and witnesses at `-Real.goldenRatio` and `-salemBeta1`.
5. **Binary encoding and modular filters**: `PaperLib.Polynomial.natBitsPoly` and `PaperLib.Polynomial.eval_dvd_eval_of_dvd`.
6. **Hare–Mossinghoff bounded-disk and Horner-prefix framework**: `PaperLib.Polynomial.hareMossinghoffDisk`, `PaperLib.Polynomial.monicZeroOnePolys`, `PaperLib.Polynomial.hareMossinghoffSet`, `PaperLib.Polynomial.hareMossinghoffTotalSet`, `PaperLib.Polynomial.hareMossinghoffRec`, disk escape lemmas, Horner equivalence, and stabilization obstruction.

**Main definitions**

- `PaperLib.Real.IsNegativePisot`, `PaperLib.Real.IsNegativeSalem`.
- `PaperLib.Polynomial.natBitsPoly`.
- `PaperLib.Polynomial.hareMossinghoffDisk`, `PaperLib.Polynomial.monicZeroOnePolys`, `PaperLib.Polynomial.hareMossinghoffSet`, `PaperLib.Polynomial.hareMossinghoffTotalSet`, `PaperLib.Polynomial.hareMossinghoffRec`.

**Main results**

- `PaperLib.Polynomial.IsNewmanPoly.coeff_natDegree_eq_one`, `PaperLib.Polynomial.IsNewmanPoly.monic`, `PaperLib.Polynomial.IsNewmanPoly.reverse_isNewmanPoly`, `PaperLib.Polynomial.IsNewmanPoly.aeval_pos_of_nonneg`, `PaperLib.Polynomial.not_exists_isNewmanPoly_dvd_of_aeval_nonneg_eq_zero`, `PaperLib.Polynomial.not_exists_isNewmanPoly_dvd_X`.
- `PaperLib.Polynomial.IsNewmanPoly.norm_lt_goldenRatio_of_aeval_eq_zero`, `PaperLib.Polynomial.IsNewmanPoly.inv_goldenRatio_lt_norm_of_aeval_eq_zero`, `PaperLib.Polynomial.IsNewmanPoly.inv_goldenRatio_lt_norm_lt_goldenRatio`, `PaperLib.Polynomial.not_exists_isNewmanPoly_aeval_two`.
- `PaperLib.Polynomial.IsNewmanPoly.mul_sum_X_pow_mul_isNewmanPoly`, `PaperLib.Polynomial.prod_cyclotomic_dvd_sum_X_pow_mul`, `PaperLib.Polynomial.exists_isNewmanPoly_dvd_mul_prod_cyclotomic`, `PaperLib.Polynomial.exists_isNewmanPoly_dvd_prod_cyclotomic`, `PaperLib.Polynomial.not_exists_isNewmanPoly_dvd_cyclotomic_one`.
- `PaperLib.Real.isNegativePisot_def`, `PaperLib.Real.isNegativePisot_iff`, `PaperLib.Real.isNegativeSalem_def`, `PaperLib.Real.isNegativeSalem_iff`.
- `PaperLib.Polynomial.coeff_natBitsPoly`, `PaperLib.Polynomial.eval_two_natBitsPoly`, `PaperLib.Polynomial.natBitsPoly_isNewmanPoly_of_odd`, `PaperLib.Polynomial.natDegree_natBitsPoly_of_ne_zero`, `PaperLib.Polynomial.natBitsPoly_injective`, `PaperLib.Polynomial.eval_dvd_eval_of_dvd`.
- `PaperLib.Polynomial.not_mem_hareMossinghoffDisk_mul`, `PaperLib.Polynomial.not_mem_hareMossinghoffDisk_mul_add_one`, `PaperLib.Polynomial.hareMossinghoffRec_eq_hareMossinghoffSet`, `PaperLib.Polynomial.hareMossinghoffRec_eq_of_succ_eq`, `PaperLib.Polynomial.not_exists_isNewmanPoly_aeval_zero_of_hareMossinghoffSet_eq`, `PaperLib.Polynomial.not_exists_isNewmanPoly_dvd_of_hareMossinghoffSet_eq`.

**Sources**: [Borwein 2002](https://doi.org/10.1007/978-0-387-21652-2), *Computational Excursions in Analysis and Number Theory*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Odlyzko & Poonen 1993](https://doi.org/10.5169/seals-60430), *Zeros of polynomials with 0, 1 coefficients*; [Borwein, Erdélyi & Kós 1999](https://doi.org/10.1112/s0024611599011831), *Littlewood-Type Problems on [0,1]*; [Hare & Mossinghoff 2014](https://doi.org/10.1216/rmj-2014-44-1-113), *Negative Pisot and Salem numbers as roots of Newman polynomials*


### Analytic Disjoint-Disc Root Certification, Scaled Integer Evaluation, and Chunked Bit Checks

`PaperLib.NumberTheory.Polynomial.KroneckerPolynomial.RootCert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/KroneckerPolynomial/RootCert.lean) · 20 public theorems · 14 definitions · 1,216 lines

This module provides certified root-localization and Mahler-measure bounds for complex and integer polynomials, together with balanced binary trees and chunked bit-level divisibility checkers.

**Main definitions**

- `PaperLib.Polynomial.homEvalZ`, `PaperLib.Polynomial.derivCoeffsZ`: overflow-free homogenized integer evaluation and formal derivative on `List ℤ`.
- `PaperLib.Polynomial.checkRootProxZ`, `PaperLib.Polynomial.checkPairSepZ`, `PaperLib.Polynomial.checkNoPosRootZ`, `PaperLib.Polynomial.checkNormBoundsZ`, `PaperLib.Polynomial.disjointDiscCertBool`: pure-`ℤ` Newton-step root-proximity, pairwise disc separation, positive-root exclusion, modulus-bound, and bundled disjoint-disc certificate checks.
- `PaperLib.Polynomial.BVec`, `PaperLib.Polynomial.BVec.isFull`, `PaperLib.Polynomial.BVec.get`, `PaperLib.Polynomial.BVec.allIdx`: balanced binary tree container with $O(\log N)$ indexing and shallow-depth universal quantification.
- `PaperLib.Polynomial.checkRangeTree`, `PaperLib.Polynomial.chunks16Get`, `PaperLib.Polynomial.checkProdBitsBlock`: binary-tree range verification, 16-coefficient chunk lookup, and blockwise convolution bit certification.

**Main results**

- `PaperLib.Polynomial.exists_root_norm_mul_le_natDegree_mul`, `PaperLib.Polynomial.roots_eq_of_disjoint_discs`, `PaperLib.Polynomial.mahlerMeasure_bounds_of_disjoint_discs`, `PaperLib.Polynomial.no_pos_real_roots_of_disjoint_discs`: analytic Newton-step root-proximity inequality, exact multiset root identification from disjoint discs, two-sided Mahler measure bounds, and positive real-root exclusion.
- `PaperLib.Polynomial.homEvalZ_nil`, `PaperLib.Polynomial.homEvalZ_spec`, `PaperLib.Polynomial.derivCoeffsZ_nil`, `PaperLib.Polynomial.intListToPoly_derivCoeffsZ`, `PaperLib.Polynomial.exists_root_of_checkRootProxZ`, `PaperLib.Polynomial.disjointDiscCert_mahlerMeasure_bounds`, `PaperLib.Polynomial.disjointDiscCert_no_pos_real_roots`: correctness of homogenized integer evaluation, list derivatives, and certified disjoint-disc Mahler measure and root-exclusion checks.
- `PaperLib.Polynomial.BVec.isFull_leaf`, `PaperLib.Polynomial.BVec.isFull_pair`, `PaperLib.Polynomial.BVec.get_leaf`, `PaperLib.Polynomial.BVec.allIdx_eq_true_iff`, `PaperLib.Polynomial.checkRangeTree_eq_true_iff`, `PaperLib.Polynomial.chunks16Get_nil`, `PaperLib.Polynomial.coeff_intListToPoly_flatten`, `PaperLib.Polynomial.coeff_mul_eq_testBit_of_checkProdBitsBlocks`, `PaperLib.Polynomial.dvd_of_checkProdBitsBlocks`: soundness and completeness of balanced tree quantification, range checking, chunked polynomial lookup, and Newman-polynomial divisibility.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Borwein 2002](https://doi.org/10.1007/978-0-387-21652-2), *Computational Excursions in Analysis and Number Theory*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; Rudin 1987, *Real and Complex Analysis*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Hare & Mossinghoff 2014](https://doi.org/10.1216/rmj-2014-44-1-113), *Negative Pisot and Salem numbers as roots of Newman polynomials*


### Lacunary Polynomial Splitting, Voutier's Corollary 2 Height Gap, and Effective Gap Criteria

`PaperLib.NumberTheory.Polynomial.LacunaryPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/LacunaryPolynomial.lean) · 75 public theorems · 5 definitions · 1,453 lines

This module formalizes height-based splitting for lacunary integer polynomials over arbitrary fields of characteristic zero:

1. **Integer-polynomial height & degree-threshold split**: `PaperLib.Polynomial.natAbsMax`, `PaperLib.Polynomial.lacunaryLow`, and `PaperLib.Polynomial.lacunaryHigh`.
2. **Weil-height lacunary splitting**: for $\alpha \in F^\times$ algebraic over $\mathbb{Q}$ and $P = P_0 + X^r P_1$ with $P_0 = 0 \lor \deg P_0 < r$, a gap $\log(\#\mathrm{supp}(P) - 1) + \log H(P) < (r - \deg P_0)\, h(\alpha)$ forces $P(\alpha) = 0 \iff P_0(\alpha) = 0 \land P_1(\alpha) = 0$.
3. **Voutier's Corollary 2 height lower bound**: `PaperLib.NumberField.voutierHeightLowerBound` (exact $d \le 2$ bounds) and `PaperLib.NumberField.voutierSimpleLowerBound` (Voutier 1996 Corollary 2), proved for all $d \ge 2$ in `PaperLib.NumberField.voutier_cor2_log_mahlerMeasure_gt` via `PaperLib.NumberTheory.Polynomial.Voutier.LargeDegree`, and paired with sharpness theorems.
4. **Effective lacunary gap criteria**: unconditional splitting and nonvanishing corollaries for `PaperLib.NumberField.voutierSimpleLowerBound` plus concrete nonvanishing and counterexample results on $\mathbb{Q}(\sqrt{5})$ and $\mathbb{Q}(i)$.

**Main definitions**

- `PaperLib.Polynomial.natAbsMax`, `PaperLib.Polynomial.lacunaryLow`, `PaperLib.Polynomial.lacunaryHigh`: naive coefficient height and lower/upper degree-threshold splittings of integer polynomials.
- `PaperLib.NumberField.voutierHeightLowerBound`, `PaperLib.NumberField.voutierSimpleLowerBound`: Voutier's degree-dependent and simplified Corollary 2 logarithmic Weil-height lower-bound functions.

**Main results**

- `PaperLib.Polynomial.sub_mul_absLogHeight₁_le_of_aeval_add_X_pow_mul_eq_zero`, `PaperLib.Polynomial.aeval_add_X_pow_mul_eq_zero_iff_of_absLogHeight₁`, `PaperLib.Polynomial.aeval_add_X_pow_mul_eq_zero_iff_of_lt_mul_absLogHeight₁`, `PaperLib.Polynomial.aeval_eq_iff_aeval_lacunaryLow_and_lacunaryHigh` (plus `natAbsMax_*`, `lacunaryLow_*`, `lacunaryHigh_*` API).
- Unconditional small-degree Voutier bounds (`_ratCast`, `_of_natDegree_le_one`, `PaperLib.NumberField.goldenRatio_le_mahlerMeasure_of_natDegree_eq_two`, `_of_natDegree_le_two`, `PaperLib.NumberField.voutier_cor2_log_mahlerMeasure_gt_of_natDegree_eq_two`), the full unconditional theorem `PaperLib.NumberField.voutier_cor2_log_mahlerMeasure_gt`, sharpness theorems (`absLogHeight₁_*`, `exists_absLogHeight₁_lt_of_no_degree_bound`, `log_mahlerMeasure_two_lt_voutier_cor2`), and height-form corollaries.
- `PaperLib.Polynomial.aeval_add_X_pow_mul_eq_zero_iff_of_natDegree_le_two`, `PaperLib.Polynomial.aeval_add_X_pow_ne_zero_of_natDegree_le_two`, `PaperLib.Polynomial.lacunary_nonvanishing_X_pow_add_X_add_one_goldenRatio`, `PaperLib.Polynomial.exists_aeval_add_X_pow_mul_eq_zero_of_isOfFinOrder`, and effective Voutier gap criteria (`_of_voutierSimple`, `_of_voutierSimple_of_lt`, `_of_div_voutierSimple_lt`, `aeval_eq_iff_lacunaryLow_and_lacunaryHigh_of_voutierSimple`, `aeval_add_X_pow_mul_eq_zero_iff_of_numberField_voutierSimple`, `aeval_add_X_pow_ne_zero_of_voutierSimple`).

**Literature-linked results**

- *theorem, exact match* — Proves unconditionally under standard Lean axioms Voutier's Corollary 2 effective height lower bound log M(alpha) > 2 / (log(3 * d))^3 for every nonzero non-root-of-unity algebraic number alpha of degree d >= 2. (1 declaration; Voutier 1996)
- *theorem, close match* — Proves unconditional Weil-height lacunary splitting inequalities, unconditional degree d &lt;= 2 cases and golden-ratio sharpness of Voutier's height bound, and effective gap criteria forcing P(alpha) = 0 iff P_0(alpha) = P_1(alpha) = 0. (74 declarations; Voutier 1996; Dobrowolski 1979)

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*


### Asymptotic Reciprocal Root-Sum Bounds via Finite Euler Products

`PaperLib.NumberTheory.Polynomial.ModularRoots.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/ModularRoots/Asymptotics.lean) · 17 public theorems · 1 definitions · 1,304 lines

This module establishes finite Euler-product upper bounds for nonnegative multiplicative functions and combines them with the local prime-power estimates of `PaperLib.NumberTheory.Polynomial.ModularRoots.SchmidtStewart` to prove logarithmic upper bounds on the univariate reciprocal modular root sums $\sum_{1 \le r \le X} n_f(r) / r$ and the bivariate quadratic reciprocal common-root sums $\sum_{1 \le r \le X} n_{f,g}(r) / r^2$.

**Main declarations**

- `PaperLib.Nat.sum_Icc_multiplicative_le_exp_primesLE`: finite Euler-product exponential bound for any nonnegative multiplicative arithmetic function over `Finset.Icc 1 M`.
- `PaperLib.Nat.sum_primesLE_inv_sq_lt_one`, `PaperLib.Nat.sum_Icc_primesLE_inv_sq_lt_one`: telescoping upper bounds $\sum_{p \le M} p^{-2} < 1$ (and $\le 1$) over primes.
- `PaperLib.Nat.sum_Icc_multiplicative_le_rpow_log`: logarithmic power bound $\sum_{1 \le r \le \lfloor X \rfloor_+} \psi(r) \le e^{6\kappa + A} (\log X)^\kappa$ for nonnegative multiplicative functions satisfying prime-power bounds $\sum_{e=1}^E \psi(p^e) \le \kappa / p + A / p^2$.
- `PaperLib.Polynomial.rootSumExp`, `PaperLib.Polynomial.rootSumExp_def`, `PaperLib.Polynomial.rootSumExp_one`, `PaperLib.Polynomial.rootSumExp_two`, `PaperLib.Polynomial.rootSumExp_three`, `PaperLib.Polynomial.rootSumExp_of_four_le`: logarithmic exponent $\chi(D)$ matching the sharp degree exponent $D$ for $D \in \{1, 2, 3\}$ and taking the non-sharp Schmidt--Stewart value $D^2$ for $D \ge 4$.
- `PaperLib.Polynomial.sum_Icc_modRootCount_div_le`: for each degree $D \ge 1$, there exists $C > 0$ such that every monic polynomial $f \in \mathbb{Z}[X]$ of degree $D$ and every $X \ge 2$ satisfy $\sum_{1 \le r \le \lfloor X \rfloor_+} n_f(r) / r \le C (\log X)^{\chi(D)}$.
- `PaperLib.MvPolynomial.commonModRootCount_prime_sq_sum_le`, `PaperLib.MvPolynomial.commonModRootCount_prime_pow_sum_le`: prime-power fiber estimates at $p, p^2$ and over all $p^e$ ($1 \le e \le E$) for bivariate quadratic systems with coprime nonzero leading coefficients.
- `PaperLib.MvPolynomial.sum_Icc_commonModRootCount_div_sq_le`: uniform $O((\log X)^2)$ upper bound for $\sum_{1 \le r \le \lfloor X \rfloor_+} n_{f,g}(r) / r^2$ over bivariate quadratic pairs $f = f_0 X_0^2 + \tilde{f}$, $g = g_0 X_1^2 + \tilde{g}$ with coprime nonzero $f_0, g_0$.
- Concrete evaluations: `PaperLib.Polynomial.rootSumExp_four`, `PaperLib.Polynomial.sum_Icc_modRootCount_X_sq_sub_one_div_three`, `PaperLib.Polynomial.sum_Icc_modRootCount_X_sq_sub_one_div_le`, `PaperLib.MvPolynomial.sum_Icc_commonModRootCount_X_sq_sub_one_div_sq_three`.

**Literature-linked results**

- *theorem, close match* — Proves finite Euler-product bounds for nonnegative multiplicative functions and polylogarithmic upper bounds on ∑_{r ≤ x} ρ_f(r)/r and bivariate common modular root sums. (16 declarations; Stewart 1991; Hooley 1964; Schmidt & Stewart 1997)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x), *On the Number of Solutions of Polynomial Congruences and Thue Equations*; [Hooley 1964](https://doi.org/10.1112/s0025579300003466), *On the distribution of the roots of polynomial congruences*; [Schmidt & Stewart 1997](https://doi.org/10.1090/s0002-9947-97-01547-x), *Congruences, Trees, and p-adic Integers*


### Modular Root Counting for Univariate and Multivariate Integral Polynomials

`PaperLib.NumberTheory.Polynomial.ModularRoots.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/ModularRoots/Basic.lean) · 44 public theorems · 3 definitions · 998 lines

This module develops foundational congruence root counting infrastructure modulo $r \in \mathbb{N}$ for univariate polynomials $f \in \mathbb{Z}[X]$ and pairs of multivariate polynomials $f, g \in \mathbb{Z}[X_i]_{i \in \sigma}$ (`PaperLib.Polynomial.modRootCount`, `PaperLib.Polynomial.modRootFiberCount`, and `PaperLib.MvPolynomial.commonModRootCount`), guarded at $0$.

**Main declarations**

- `PaperLib.Polynomial.modRootCount`, `PaperLib.Polynomial.modRootCount_def`, `PaperLib.Polynomial.modRootCount_zero`, `PaperLib.Polynomial.modRootCount_one`, `PaperLib.Polynomial.modRootCount_eq_card_zmod`, `PaperLib.Polynomial.modRootCount_eq_card_range`, `PaperLib.Polynomial.modRootCount_le`: modular root count $\#\{x \in \mathbb{Z}/r\mathbb{Z} : f(x) \equiv 0 \pmod r\}$ (with value $0$ at $r = 0$), finite-range description, and trivial upper bound.
- `PaperLib.Polynomial.modRootCount_mul_of_coprime`, `PaperLib.Polynomial.modRootCount_prod_primeFactors_pow`: Chinese Remainder Theorem multiplicativity and prime-power factorization of `PaperLib.Polynomial.modRootCount`.
- `PaperLib.Polynomial.modRootCount_comp_X_add_C`, `PaperLib.Polynomial.modRootCount_taylor`: translation invariance of modular root counts under $X \mapsto X + c$ and Taylor shift.
- `PaperLib.Polynomial.map_intCastRingHom_zmod_ne_zero_iff`, `PaperLib.Polynomial.map_intCastRingHom_zmod_ne_zero_of_monic`, `PaperLib.Polynomial.modRootCount_prime_le_of_degree_le`: nonvanishing of $f \bmod r$ and Lagrange's degree bound modulo primes.
- `PaperLib.Polynomial.modRootFiberCount`, `PaperLib.Polynomial.modRootFiberCount_def`, `PaperLib.Polynomial.modRootFiberCount_zero_left`, `PaperLib.Polynomial.modRootFiberCount_eq_card_zmod`, `PaperLib.Polynomial.modRootFiberCount_eq_card_castHom`, `PaperLib.Polynomial.modRootFiberCount_congr`, `PaperLib.Polynomial.modRootFiberCount_le`, `PaperLib.Polynomial.modRootCount_prime_pow_eq_sum_modRootFiberCount`, `PaperLib.Polynomial.modRootCount_prime_pow_eq_sum_range_modRootFiberCount`: prime-power fiber root count $|\mathcal{F}_{e,k}(f; x_0)|$ above $x_0 \bmod p^k$ (guarded to $0$ at $p = 0$), compatibility with `ZMod.castHom`, fiber upper bound $p^{e-k}$, and fiberwise decomposition of `PaperLib.Polynomial.modRootCount f (p ^ e)`.
- `PaperLib.Polynomial.modRootFiberCount_eq_pow_of_le`, `PaperLib.Polynomial.modRootFiberCount_le_modRootCount_of_le`, `PaperLib.Polynomial.modRootFiberCount_eq_modRootCount`: specialization of `PaperLib.Polynomial.modRootFiberCount` under $f(x_0 + p^k X) = p^m h(X)$ across the regimes $e \le m$, $m \le k$, and $m = k$.
- `PaperLib.Polynomial.modRootCount_prime_pow_dvd_le`, `PaperLib.Polynomial.modRootCount_prime_pow_le_mul_prime`, `PaperLib.Polynomial.modRootCount_eq_one_of_monic_degree_one`: divisor fiber bounds for prime-power moduli and exact root count for monic degree-one polynomials.
- `PaperLib.Polynomial.modRootCount_X_sq_sub_one_eight`, `PaperLib.Polynomial.modRootCount_X_sq_add_one_three`, `PaperLib.Polynomial.modRootCount_X_sq_sub_one_fifteen`, `PaperLib.Polynomial.modRootFiberCount_X_sq_sub_one_two_one_two`, `PaperLib.Polynomial.modRootFiberCount_X_sq_sub_one_three_one_two`: concrete univariate root-count and prime-power fiber witnesses.
- `PaperLib.MvPolynomial.commonModRootCount`, `PaperLib.MvPolynomial.commonModRootCount_def`, `PaperLib.MvPolynomial.commonModRootCount_zero`, `PaperLib.MvPolynomial.commonModRootCount_one`, `PaperLib.MvPolynomial.commonModRootCount_eq_card_zmod`, `PaperLib.MvPolynomial.commonModRootCount_le`: common modular root count for pairs in $\mathbb{Z}[X_i]_{i \in \sigma}$ and trivial bound.
- `PaperLib.MvPolynomial.commonModRootCount_mul_of_coprime`, `PaperLib.MvPolynomial.commonModRootCount_prod_primeFactors_pow`, `PaperLib.MvPolynomial.commonModRootCount_bind₁_add_C`, `PaperLib.MvPolynomial.commonModRootCount_fin_two_bind₁_add_C`, `PaperLib.MvPolynomial.commonModRootCount_rename_swap`, `PaperLib.MvPolynomial.commonModRootCount_fin_two_le_sum_modRootCount`, `PaperLib.MvPolynomial.commonModRootCount_X_sq_sub_one_three`: CRT multiplicativity, prime-power decomposition, multivariate and bivariate translation invariance, variable swap invariance, fibered sum bound in two variables, and a concrete bivariate witness.

**Literature-linked results**

- *theorem, exact match* — Proves Chinese-remainder multiplicativity of univariate and multivariate modular root counts, Lagrange prime degree bounds, and prime-power fiber decompositions. (44 declarations; Stewart 1991; Hooley 1964)

**Sources**: [Ireland & Rosen 1982](https://doi.org/10.1007/978-1-4757-1779-2), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x), *On the Number of Solutions of Polynomial Congruences and Thue Equations*; [Hooley 1964](https://doi.org/10.1112/s0025579300003466), *On the distribution of the roots of polynomial congruences*


### Generalized Multivariate Polynomial Totients

`PaperLib.NumberTheory.Polynomial.ModularRoots.PolynomialTotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/ModularRoots/PolynomialTotient.lean) · 51 public theorems · 6 definitions · 1,396 lines

This module develops generalized Euler totient functions associated with finite systems of multivariate integer polynomials $F \subseteq \mathbb{Z}[X_i]_{i \in \sigma}$, extending `PaperLib.NumberTheory.Polynomial.ModularRoots.Basic` (`PaperLib.MvPolynomial.commonModRootCount`) following Csizmázia and Tóth (2025, Theorem 2.1) together with the strong polynomial totient $\phi_F$ and prime-power inclusion–exclusion relations.

**Main declarations**

- `PaperLib.MvPolynomial.sysZeroCount`, `PaperLib.MvPolynomial.sysZeroCount_def`, `PaperLib.MvPolynomial.sysZeroCount_zero`, `PaperLib.MvPolynomial.sysZeroCount_one`, `PaperLib.MvPolynomial.sysZeroCount_eq_card_zmod`, `PaperLib.MvPolynomial.sysZeroCount_empty`, `PaperLib.MvPolynomial.sysZeroCount_pair`, `PaperLib.MvPolynomial.sysZeroCount_le`, `PaperLib.MvPolynomial.sysZeroCount_mul_of_coprime`, `PaperLib.MvPolynomial.sysZeroCount_prod_primeFactors_pow`: simultaneous modular root count, bridge to `PaperLib.MvPolynomial.commonModRootCount`, CRT multiplicativity, and prime-power factorization.
- `PaperLib.MvPolynomial.sysUnionRootCount`, `PaperLib.MvPolynomial.sysUnionRootCount_def`, `PaperLib.MvPolynomial.sysUnionRootCount_zero`, `PaperLib.MvPolynomial.sysUnionRootCount_one_of_nonempty`, `PaperLib.MvPolynomial.sysUnionRootCount_eq_card_zmod`, `PaperLib.MvPolynomial.sysUnionRootCount_empty`, `PaperLib.MvPolynomial.sysUnionRootCount_le`: union modular root count and boundary evaluations.
- `PaperLib.MvPolynomial.sysWeakTotient`, `PaperLib.MvPolynomial.sysWeakTotient_def`, `PaperLib.MvPolynomial.sysWeakTotient_zero`, `PaperLib.MvPolynomial.sysWeakTotient_one`, `PaperLib.MvPolynomial.sysWeakTotient_eq_card_zmod`, `PaperLib.MvPolynomial.sysWeakTotient_empty`, `PaperLib.MvPolynomial.sysWeakTotient_le`, `PaperLib.MvPolynomial.sysWeakTotientFun`, `PaperLib.MvPolynomial.sysWeakTotientFun_apply`, `PaperLib.MvPolynomial.isMultiplicative_sysWeakTotientFun`: weak polynomial totient and multiplicative `ArithmeticFunction ℕ` wrapper.
- `PaperLib.MvPolynomial.sysStrongTotient`, `PaperLib.MvPolynomial.sysStrongTotient_def`, `PaperLib.MvPolynomial.sysStrongTotient_zero`, `PaperLib.MvPolynomial.sysStrongTotient_one`, `PaperLib.MvPolynomial.sysStrongTotient_eq_card_zmod`, `PaperLib.MvPolynomial.sysStrongTotient_empty`, `PaperLib.MvPolynomial.sysStrongTotient_le`, `PaperLib.MvPolynomial.sysStrongTotient_le_sysWeakTotient`, `PaperLib.MvPolynomial.sysStrongTotient_eq_sysWeakTotient_prod`, `PaperLib.MvPolynomial.sysStrongTotientFun`, `PaperLib.MvPolynomial.sysStrongTotientFun_apply`, `PaperLib.MvPolynomial.isMultiplicative_sysStrongTotientFun`: strong polynomial totient, comparison and product-polynomial reduction to `sysWeakTotient`, and multiplicative `ArithmeticFunction ℕ` wrapper.
- `PaperLib.MvPolynomial.sysWeakTotient_mul_of_coprime`, `PaperLib.MvPolynomial.sysStrongTotient_mul_of_coprime`, `PaperLib.MvPolynomial.sysWeakTotient_prime_pow`, `PaperLib.MvPolynomial.sysStrongTotient_prime_pow`, `PaperLib.MvPolynomial.sysWeakTotient_mul_prod_primeFactors`, `PaperLib.MvPolynomial.sysStrongTotient_mul_prod_primeFactors`, `PaperLib.MvPolynomial.cast_sysWeakTotient_eq_mul_prod`, `PaperLib.MvPolynomial.cast_sysStrongTotient_eq_mul_prod`: CRT multiplicativity, prime-power closed forms, integer clearing forms, and Euler product formulas over any characteristic-zero field.
- `PaperLib.MvPolynomial.sysUnionRootCount_eq_sum_sysZeroCount`, `PaperLib.MvPolynomial.sysStrongTotient_prime_pow_eq_sum_sysWeakTotient`, `PaperLib.MvPolynomial.sysWeakTotient_prime_pow_eq_sum_sysStrongTotient`: inclusion–exclusion identities relating union and simultaneous root counts and prime-power weak and strong totients.
- Concrete witnesses and boundary sharpness: `PaperLib.MvPolynomial.sysWeakTotient_singleton_X`, `PaperLib.MvPolynomial.sysStrongTotient_singleton_X`, `PaperLib.MvPolynomial.sysStrongTotient_bivariate_fifteen`, `PaperLib.MvPolynomial.sysWeakTotient_bivariate_fifteen`, `PaperLib.MvPolynomial.sysStrongTotient_empty_prime_ne_sum_weak`.

**Literature-linked results**

- *theorem, close match* — Proves Chinese-remainder multiplicativity of simultaneous zero counts and strong/weak polynomial totients, Euler prime-power factor formulas, and Möbius/Dirichlet convolution identities. (51 declarations; Stewart 1991; Hooley 1964)

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Ireland & Rosen 1982](https://doi.org/10.1007/978-1-4757-1779-2), *A Classical Introduction to Modern Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x), *On the Number of Solutions of Polynomial Congruences and Thue Equations*; [Hooley 1964](https://doi.org/10.1112/s0025579300003466), *On the distribution of the roots of polynomial congruences*


### Hensel Lifting, Schmidt--Stewart Bounds, and Sharp Small-Degree Root Estimates

`PaperLib.NumberTheory.Polynomial.ModularRoots.SchmidtStewart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/ModularRoots/SchmidtStewart.lean) · 12 public theorems · 0 definitions · 1,318 lines

This module extends `PaperLib.NumberTheory.Polynomial.ModularRoots.Basic` with prime-power congruence lifting and upper bounds on `PaperLib.Polynomial.modRootCount f (p ^ e)` for integral polynomials $f \in \mathbb{Z}[X]$ and primes $p$.

**Main declarations**

- `PaperLib.Polynomial.existsUnique_lift_mod_prime_pow`, `PaperLib.Polynomial.modRootCount_prime_pow_eq_of_forall_deriv_ne_zero`: simple-root Hensel lifting modulo prime powers $p^{k+1}$ ($k \ge 1$) and prime-power invariance `PaperLib.Polynomial.modRootCount f (p ^ e) = PaperLib.Polynomial.modRootCount f p` when every root modulo $p$ has $p \nmid f'(x)$.
- `PaperLib.Polynomial.modRootCount_prime_pow_le_schmidtStewart`, `PaperLib.Polynomial.schmidtStewart_exponent_eq_floor`, `PaperLib.Polynomial.modRootCount_prime_pow_le_schmidtStewart_floor`: the general Schmidt--Stewart bound `PaperLib.Polynomial.modRootCount f (p ^ e) ≤ D * p ^ ((D - 1) * e / D)` for degree-$D$ polynomials not vanishing modulo $p$, together with the real floor identity `⌊((D - 1 : ℝ) / D) * e⌋₊`.
- `PaperLib.Polynomial.modRootCount_prime_pow_le_two_of_degree_two`, `PaperLib.Polynomial.modRootCount_prime_pow_le_pow_pred_of_degree_two`: sharp quadratic bounds depending on whether $p \nmid \Delta_f$ (`≤ 2`) or $p \mid \Delta_f$ (`≤ p ^ (e - 1)`), valid for all primes including $p = 2$ and $p \mid \mathrm{lc}(f)$.
- `PaperLib.Polynomial.modRootCount_prime_pow_cubic_sum_le`: sharp cubic local reciprocal sum bound over $p, p^2, p^3$ via Hasse-derivative Taylor lifting, valid for all primes including $p = 2, 3$ and $p \mid \mathrm{lc}(f)$.
- `PaperLib.Polynomial.modRootCount_X_pow_prime_pow`, `PaperLib.Polynomial.modRootCount_X_sq_nine`, `PaperLib.Polynomial.modRootCount_X_cube_twentySeven`, `PaperLib.Polynomial.modRootCount_X_cube_sum_three`: sharpness formula for $X^D$ modulo $p^e$ and concrete witnesses at $p = 3$ and $D = 2, 3$.

**Literature-linked results**

- *theorem, exact match* — Proves Hensel unique prime-power lifting at nonvanishing derivatives, the Schmidt-Stewart prime-power root bound d · p^{e - ⌈e/d⌉} for nonzero-discriminant polynomials, and sharp quadratic/cubic bounds. (12 declarations; Schmidt & Stewart 1997; Stewart 1991; Hooley 1964)

**Sources**: [Ireland & Rosen 1982](https://doi.org/10.1007/978-1-4757-1779-2), *A Classical Introduction to Modern Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Schmidt & Stewart 1997](https://doi.org/10.1090/s0002-9947-97-01547-x), *Congruences, Trees, and p-adic Integers*; [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x), *On the Number of Solutions of Polynomial Congruences and Thue Equations*; [Hooley 1964](https://doi.org/10.1112/s0025579300003466), *On the distribution of the roots of polynomial congruences*


### Thue's Lemma and Least Nonnegative Modular Residues

`PaperLib.NumberTheory.Polynomial.ModularRoots.ThueLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/ModularRoots/ThueLemma.lean) · 14 public theorems · 1 definitions · 380 lines

This module formalizes Thue's pigeonhole congruence lemma and its least-nonnegative-residue minimum formulation using `ZMod.val` on integer casts `((n : ℤ) : ZMod m).val`:

1. **Least nonnegative residue API**: characterization `PaperLib.ZMod.intCast_val_modEq` of `((n : ℤ) : ZMod m).val`, uniqueness `PaperLib.ZMod.val_intCast_eq_of_lt`, and coprime nonvanishing `PaperLib.ZMod.val_intCast_pos_of_coprime`.
2. **Pigeonhole congruence**: `PaperLib.Int.exists_thue_pigeonhole_congruence` establishes the box-counting bound `(m.sqrt + 1) * ((m - 1).sqrt + 1) > m` and produces nonzero `(x, y)` with `x.natAbs ≤ m.sqrt`, `y.natAbs ≤ (m - 1).sqrt`, and `a * x ≡ y [ZMOD m]`.
3. **Thue's lemma**: `PaperLib.Int.exists_thue_congruence`, `PaperLib.ZMod.exists_thue_val_intCast_lt_sqrt`, `PaperLib.ZMod.thue_min_val_intCast_lt_sqrt`, and `PaperLib.ZMod.thue_min_val_intCast_pos` establish `min_{1 ≤ |x| ≤ √m} ((a * x : ℤ) : ZMod m).val < √m` for every `m ≥ 2` and `a : ℤ`, with positive residue whenever `IsCoprime a m`.
4. **Sharpness checks**: `PaperLib.ZMod.thue_sharpness_noncoprime_four` and `PaperLib.ZMod.thue_sharpness_modulus_one` (with a local square-modulus sanity `example`).

**Main declarations**

- `PaperLib.ZMod.intCast_val_modEq`, `PaperLib.ZMod.val_intCast_eq_of_lt`, `PaperLib.ZMod.val_intCast_pos_of_coprime`: least nonnegative residue characterization, uniqueness, and coprime positivity.
- `PaperLib.Int.exists_thue_pigeonhole_congruence`, `PaperLib.Int.exists_thue_congruence`: pigeonhole congruence modulo `m` and Thue's coprime integer congruence.
- `PaperLib.ZMod.thueSearchDomain`, `PaperLib.ZMod.thueSearchDomain_def`, `PaperLib.ZMod.mem_thueSearchDomain_natAbs_iff`, `PaperLib.ZMod.mem_thueSearchDomain_iff`, `PaperLib.ZMod.thueSearchDomain_nonempty`: finite search domain `{x : ℤ | 1 ≤ |x| ≤ √m}`.
- `PaperLib.ZMod.exists_thue_val_intCast_lt_sqrt`, `PaperLib.ZMod.thue_min_val_intCast_lt_sqrt`, `PaperLib.ZMod.thue_min_val_intCast_pos`: existential and minimum forms of Thue's inequality.
- `PaperLib.ZMod.thue_sharpness_noncoprime_four`, `PaperLib.ZMod.thue_sharpness_modulus_one`: hypothesis-sharpness checks.

**Literature-linked results**

- *theorem, exact match* — Proves Thue's congruence lemma via box pigeonhole counting and its least-positive ZMod-residue formulation together with square and non-coprime sharpness checks. (14 declarations; Stewart 1991; Hooley 1964)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1982](https://doi.org/10.1007/978-1-4757-1779-2), *A Classical Introduction to Modern Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x), *On the Number of Solutions of Polynomial Congruences and Thue Equations*; [Hooley 1964](https://doi.org/10.1112/s0025579300003466), *On the distribution of the roots of polynomial congruences*


### Newman Polynomials: Structure, Evaluation Bounds, Binary Digits, and Exponent Gaps

`PaperLib.NumberTheory.Polynomial.NewmanPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/NewmanPolynomial/Basic.lean) · 37 public theorems · 1 definitions · 796 lines

This module develops the foundational structural, arithmetic, and multiplicative theory of Newman polynomials (`PaperLib.Polynomial.IsNewmanPoly`, defined in `PaperLib.NumberTheory.Polynomial.KroneckerPolynomial.Basic` as nonzero integer polynomials with coefficients in $\{0, 1\}$ and constant term $1$, with monicity and reversal invariance proved in `PaperLib.NumberTheory.Polynomial.KroneckerPolynomial.Newman`):

1. **Structural API**: $\{0, 1\}$-coefficient extraction, leading coefficient $1$, binomials $X^r + 1$ ($r \ge 1$), lacunary geometric sums $\sum_{j=0}^{r} X^{jk}$ ($k \ge 1$), degree preservation under reversal (`Polynomial.reverse`), and shifted-sum closure (`shift_add` and `sum_shift`).
2. **Evaluation bounds and congruence**: lower and upper bounds on $p(b)$ for integer bases $b \ge 1$ and $b \ge 2$ (`b ^ p.natDegree ≤ p.eval b`, strictness for positive degree, `(b - 1) * p.eval b < b ^ (p.natDegree + 1)`, and the real bound `(p.eval b : ℝ) < b / (b - 1) * b ^ p.natDegree`), positivity for $b \ge 0$, and the congruence `p.eval b ≡ 1 [ZMOD b]`.
3. **Base-$b$ digit characterization**: equivalence between $n = p(b)$ ($b \ge 2$, $n \in \mathbb{N}$) and $n > 0$, $n \equiv 1 \pmod{b}$, with all base-$b$ digits in $\{0, 1\}$; binary consequences for odd and even integers and powers of $2$ times Newman values.
4. **Exponent gap sets and multiplication**: `PaperLib.Polynomial.exponentGaps` capturing positive differences between support exponents, disjointness criterion `IsNewmanPoly (s * t) ↔ Disjoint (exponentGaps s) (exponentGaps t)`, degree-gap sufficiency, shift-sum divisibility helpers (`sum_X_pow_mul_eq_mul_of_forall_eq_mul` and its evaluation and divisibility forms), and positive/negative witnesses.

**Main definitions**

- `PaperLib.Polynomial.exponentGaps`: the finite set of positive exponent differences between distinct nonzero terms of a polynomial.

**Main results**

- `PaperLib.Polynomial.IsNewmanPoly.coeff_eq_zero_or_one`, `PaperLib.Polynomial.IsNewmanPoly.leadingCoeff_eq_one`, `PaperLib.Polynomial.isNewmanPoly_X_pow_add_one`, `PaperLib.Polynomial.not_isNewmanPoly_X_pow_zero_add_one`, `PaperLib.Polynomial.isNewmanPoly_geomSum`, `PaperLib.Polynomial.not_isNewmanPoly_geomSum_zero`, `PaperLib.Polynomial.IsNewmanPoly.natDegree_reverse`, `PaperLib.Polynomial.IsNewmanPoly.shift_add`, `PaperLib.Polynomial.IsNewmanPoly.natDegree_shift_add`, `PaperLib.Polynomial.IsNewmanPoly.sum_shift`, `PaperLib.Polynomial.IsNewmanPoly.natDegree_sum_shift`, `PaperLib.Polynomial.IsNewmanPoly.sum_shift_of_natDegree_lt`.
- `PaperLib.Polynomial.IsNewmanPoly.eval_ge_pow`, `PaperLib.Polynomial.IsNewmanPoly.pow_lt_eval_of_natDegree_pos`, `PaperLib.Polynomial.IsNewmanPoly.eval_mul_sub_one_lt`, `PaperLib.Polynomial.IsNewmanPoly.eval_lt_div_sub_one_mul_pow`, `PaperLib.Polynomial.IsNewmanPoly.eval_modEq_one`, `PaperLib.Polynomial.IsNewmanPoly.eval_pos`.
- `PaperLib.Polynomial.exists_isNewmanPoly_eval_eq_iff`, `PaperLib.Polynomial.exists_isNewmanPoly_eval_two_of_odd`, `PaperLib.Polynomial.not_exists_isNewmanPoly_eval_two_of_even`, `PaperLib.Polynomial.not_exists_isNewmanPoly_eval_two_of_even_int`, `PaperLib.Polynomial.exists_pow_mul_isNewmanPoly_eval_two`.
- `PaperLib.Polynomial.exponentGaps_def`, `PaperLib.Polynomial.mem_exponentGaps_iff`, `PaperLib.Polynomial.exponentGaps_one`, `PaperLib.Polynomial.exponentGaps_X_pow_add_one`, `PaperLib.Polynomial.pos_of_mem_exponentGaps`, `PaperLib.Polynomial.le_natDegree_of_mem_exponentGaps`, `PaperLib.Polynomial.IsNewmanPoly.mul_isNewmanPoly_iff_disjoint_exponentGaps`, `PaperLib.Polynomial.IsNewmanPoly.mul_isNewmanPoly_of_natDegree_lt`, `PaperLib.Polynomial.sum_X_pow_mul_eq_mul_of_forall_eq_mul`, `PaperLib.Polynomial.eval_sum_X_pow_mul_eq_mul_of_forall_eq_mul`, `PaperLib.Polynomial.dvd_sum_X_pow_mul_of_forall_dvd`, `PaperLib.Polynomial.eval_dvd_eval_sum_X_pow_mul_of_forall_dvd`, `PaperLib.Polynomial.isNewmanPoly_X_pow_three_add_one_mul_X_add_one`, `PaperLib.Polynomial.not_isNewmanPoly_X_add_one_mul_self`.

**Literature-linked results**

- *theorem, close match* — Characterizes when products of Newman polynomials remain Newman polynomials via disjointness of exponent gaps and establishes degree-separated product closure. (6 declarations; Borwein 2002; Odlyzko & Poonen 1993; Borwein & Choi 2001)

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Borwein 2002](https://doi.org/10.1007/978-0-387-21652-2), *Computational Excursions in Analysis and Number Theory*; [Odlyzko & Poonen 1993](https://doi.org/10.5169/seals-60430), *Zeros of polynomials with 0, 1 coefficients*; [Borwein & Choi 2001](https://doi.org/10.1090/s0002-9947-01-02859-8), *Explicit merit factor formulae for Fekete and Turyn polynomials*


### Digit Uniqueness for Integer Polynomials Evaluated at Integer Bases

`PaperLib.NumberTheory.Polynomial.NewmanPolynomial.DigitUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/NewmanPolynomial/DigitUniqueness.lean) · 17 public theorems · 0 definitions · 567 lines

This module establishes uniqueness of base-$b$ polynomial representations for integer polynomials whose coefficients lie in consecutive or asymmetric small digit alphabets, together with specializations for base $3$ and for Newman and Borwein polynomials.

**Main results**

- `PaperLib.Polynomial.eq_of_eval_eq_of_coeff_mem_Ico`, `PaperLib.Polynomial.eq_of_eval_eq_of_hasCoeffsIn_Ico`: consecutive-digit uniqueness in arbitrary base $b \ge 2$ over $[n, n + b) \cap \mathbb{Z}$.
- `PaperLib.Polynomial.eq_of_eval_three_eq_of_coeff_mem_Ico`, `PaperLib.Polynomial.eq_of_eval_three_eq_of_coeff_mem_consecutive`, `PaperLib.Polynomial.eq_of_eval_three_eq_of_hasCoeffsIn_Ico`, `PaperLib.Polynomial.IsNewmanPoly.eq_of_eval_eq`: base-$3$ specializations for $\{n, n + 1, n + 2\}$ and uniqueness of Newman polynomials evaluated at $b \ge 2$.
- `PaperLib.Polynomial.eq_of_eval_eq_of_coeff_mem_Ico_zero_neg_one`, `PaperLib.Polynomial.eq_of_eval_eq_of_hasCoeffsIn_Ico_zero_neg_one`: asymmetric-alphabet uniqueness in base $b \ge 3$ comparing $[0, b - 1) \cap \mathbb{Z}$ against $[-1, b) \cap \mathbb{Z}$.
- `PaperLib.Polynomial.eq_of_eval_three_eq_of_coeff_le_natDegree_mem_zero_one_neg_one_two`, `PaperLib.Polynomial.eq_of_eval_three_eq_of_coeff_mem_zero_one_neg_one_two`, `PaperLib.Polynomial.eq_of_eval_three_eq_of_hasCoeffsIn_zero_one_neg_one_two`, `PaperLib.Polynomial.IsNewmanPoly.eq_of_eval_three_eq_of_coeff_mem`, `PaperLib.Polynomial.IsNewmanPoly.eq_of_eval_eq_of_isBorweinPoly`: base-$3$ uniqueness comparing $\{0, 1\}$ against $\{-1, 0, 1, 2\}$, and consequences for Newman and Borwein polynomials.
- `PaperLib.Polynomial.digitUniqueness_witness_one_two_three`, `PaperLib.Polynomial.digitUniqueness_witness_newman_base_three`, `PaperLib.Polynomial.digitUniqueness_sharpness_X_sub_one_C_two`, `PaperLib.Polynomial.digitUniqueness_sharpness_width_succ`: positive witnesses in base $3$ (including the zero-excluding alphabet $\{1, 2, 3\}$) and sharpness counterexamples at interval width $b + 1$.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of integer polynomials with coefficients in consecutive intervals evaluated at base b >= 2, specializing to base-3 identification of Newman and Borwein polynomials and width sharpness. (5 declarations; Borwein 2002; Borwein & Mossinghoff 2002; Dubickas & Jankauskas 2009)

**Sources**: [Borwein & Erdélyi 1995](https://doi.org/10.1007/978-1-4612-0793-1), *Polynomials and Polynomial Inequalities*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Borwein 2002](https://doi.org/10.1007/978-0-387-21652-2), *Computational Excursions in Analysis and Number Theory*; [Borwein & Mossinghoff 2002](https://doi.org/10.1090/s0025-5718-02-01460-6), *Newman polynomials with prescribed vanishing and integer sets with distinct subset sums*; [Dubickas & Jankauskas 2009](https://doi.org/10.1090/s0025-5718-08-02138-8), *On Newman polynomials which divide no Littlewood polynomial*


### Chebyshev's 30-Identity and Explicit Prime Bounds

`PaperLib.NumberTheory.Polynomial.Voutier.Chebyshev30` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/Voutier/Chebyshev30.lean) · 12 public theorems · 4 definitions · 1,258 lines

This module proves elementary tight Stirling bounds for `log (n!)` and Chebyshev's classic 30-identity bounds for the Chebyshev functions `ψ` and `θ`, together with a discrete Abel summation identity for `∑ p ≤ X, p * log p` and explicit linear bounds on `θ` used in the asymptotic regime of Voutier's Corollary 2 lower bound for the Mahler measure.

**Main results**

- `PaperLib.NumberField.Voutier.log_factorial_le_stirling` and `PaperLib.NumberField.Voutier.log_factorial_ge_stirling`: for all `n ≥ 1`, `(n + 1 / 2) * log n - n + 3 / 4 ≤ log (n!) ≤ (n + 1 / 2) * log n - n + 1`.
- `PaperLib.NumberField.Voutier.chebC30`: Chebyshev's constant `log 2 / 2 + log 3 / 3 + log 5 / 5 - log 30 / 30 ≈ 0.921292`.
- `PaperLib.NumberField.Voutier.psi_le_cheb30`, `PaperLib.NumberField.Voutier.theta_le_cheb30`, and `PaperLib.NumberField.Voutier.theta_ge_cheb30`: explicit Chebyshev-30 bounds on `ψ` and `θ`.
- `PaperLib.NumberField.Voutier.sum_primesLE_mul_log`: discrete Abel identity `∑ p ∈ primesLE X, p * log p = X * θ X - ∑ n < X, θ n`.
- `PaperLib.NumberField.Voutier.sum_primes_Ioc_bounds`: explicit linear bounds for `P = (primesLE X).filter (fun p => Y < p)` when `2400 ≤ X` and `300 ≤ Y`.

**Literature-linked results**

- *theorem, close match* — Proves elementary Stirling bounds and Chebyshev period-30 explicit estimates on psi, theta, prime counts, and prime sums on (Y, X] for X >= 2400 and Y >= 300. (12 declarations; Voutier 1996)

**Sources**: [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*


### Generalized Confluent Vandermonde Determinant and Hadamard Inequality

`PaperLib.NumberTheory.Polynomial.Voutier.ConfluentVandermonde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/Voutier/ConfluentVandermonde.lean) · 15 public theorems · 5 definitions · 939 lines

This module establishes the matrix-algebra foundation for Voutier's confluent Vandermonde interpolation determinant (1996, §§3–4):

1. **Exact confluent Vandermonde determinant (`det_cvMat`)**: for any block list `L` of `(a, m)` pairs over a commutative ring `R`, the generalized confluent Vandermonde matrix with binomial rows `C(j, u) * a^(j - u)` (`0 ≤ u < m`) has exact determinant `∏_{block p < block q} (a_q - a_p)^(m_p * m_q)`.
2. **Discrete Rodrigues row-reduction (`det_rodriguesCVMatGen`, `det_rodriguesCVMat`)**: over any field of characteristic zero (and in particular `ℂ`), replacing the binomial rows `C(j, u) * a^(j - u)` by the discrete Rodrigues rows `Q_{N, u}(j) * a^(j - u)` (for nonzero nodes `a ≠ 0`) is a unit lower-triangular row operation and preserves the determinant.
3. **Hadamard's row-norm inequality (`hadamard_row_sq`)**: `‖det B‖^2 ≤ ∏ i, ∑ j, ‖B i j‖^2` for complex square matrices, proved directly via eigenvalues of `B * Bᴴ` and AM–GM.

**Public declarations** (extracted from source; the module docstring lists none)

`cvRowData`, `cvLen`, `cvRowData_length`, `cvProd`, `cvMat`, `det_cvMat`, `rodriguesCVMat`, `det_rodriguesCVMat`, `hadamard_row_sq`, `cvLen_append`, `cvLen_map_const`, `cvLen_flatMap`, `cvRowData_fst_ne_zero`, `rodriguesCVMat_apply`, `prod_cvRowData`, `cvProd_append`, `list_prod_finRange`, `cvProd_finRange_map`, `norm_list_prod_complex`, `norm_cvProd_flatMap_ge`

**Literature-linked results**

- *theorem, close match* — Proves the confluent Vandermonde determinant formula, its Rodrigues-conditioned invariance, Hadamard's row-norm inequality, and supporting list-product identities. (15 declarations; Voutier 1996)

**Sources**: [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*


### Laurent–Voutier Master Interpolation Determinant Inequality

`PaperLib.NumberTheory.Polynomial.Voutier.Interpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/Voutier/Interpolation.lean) · 1 public theorems · 0 definitions · 1,028 lines

This module combines the generalized confluent Vandermonde determinant and Hadamard's inequality (`PaperLib.NumberTheory.Polynomial.Voutier.ConfluentVandermonde`) with Minkowski's discriminant lower bound and Fermat's congruence `f(X^p) ≡ f(X)^p (mod p)` to establish the master interpolation determinant inequality (`interpolation_master_ineq`) used in Voutier's proof (1996, §§3–4).

**Public declarations** (extracted from source; the module docstring lists none)

`interpolation_master_ineq`

**Literature-linked results**

- *theorem, close match* — Proves the master confluent interpolation determinant inequality combining Frobenius divisibility, Mahler's discriminant bound, and Hadamard's inequality. (1 declaration; Voutier 1996)

**Sources**: [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*


### Laurent–Voutier Interpolation Determinant Inequalities (Form 1 and Form 2)

`PaperLib.NumberTheory.Polynomial.Voutier.InterpolationForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/Voutier/InterpolationForms.lean) · 2 public theorems · 0 definitions · 858 lines

This module deduces the two explicit logarithmic lower bounds on `log M(α)` used in Voutier's proof (1996, §§3–4) from `interpolation_master_ineq`:

1. **`confluent_vandermonde_form1`**: the general-degree inequality using `cosh t ≤ exp |t|` and the uniform Rodrigues `ℓ²`-bound (`rodriguesPoly_sum_sq_le`), used for all `d ≥ 12`.
2. **`confluent_vandermonde_form2`**: the refined finite-degree inequality using Young's supermultiplicativity (`cosh(w u) ≤ (cosh u)^w`), exact Rodrigues `ℓ²`-norms (`rodriguesPoly_sum_sq_eq`), and exact hyperbolic summation `∑_{j=0}^{N-1} cosh((2j - (N-1)) y) = sinh(N y) / sinh(y)`, used for `d = 10`.

**Public declarations** (extracted from source; the module docstring lists none)

`confluent_vandermonde_form1`, `confluent_vandermonde_form2`

**Literature-linked results**

- *theorem, close match* — Proves Form 1 (uniform Mahler-measure bound) and Form 2 (sharp hyperbolic sine/cosine bound for reciprocal units) of the confluent interpolation inequality. (2 declarations; Voutier 1996)

**Sources**: [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*


### Voutier's Corollary 2 for Degree `d ≥ 10` and Full Strong Induction

`PaperLib.NumberTheory.Polynomial.Voutier.LargeDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/Voutier/LargeDegree.lean) · 1 public theorems · 3 definitions · 1,497 lines

This module completes the unconditional proof of Voutier's Corollary 2 lower bound `2 / (Real.log (3 * d)) ^ 3 < Real.log (TauCeti.mahlerMeasure α)` for every nontorsion algebraic element `α` of degree `d ≥ 2`:

- **Degree `d = 10`**: proved via `confluent_vandermonde_form2` with `m = 5`, `P = {5, 7, 11, 13, 17}`, `N = 100`, and `L₀ = 50833 / 1000000`.
- **Degrees `12 ≤ d ≤ 5 * 10^14`**: proved via `confluent_vandermonde_form1` using exact factorials for `d = 12, 14` and seven finite interval regimes with explicit prime sets `primeSet k` (`k ∈ {7, 10, 14, 20, 45, 100}`) and `Chebyshev30.log_factorial_le_stirling`.
- **Asymptotic regime `d ≥ 5 * 10^14`**: proved via `confluent_vandermonde_form1` combined with the explicit Chebyshev prime-sum bounds `Chebyshev30.sum_primes_Ioc_bounds` at `X = ⌊7 L² / log L⌋`, `Y = X / 8`, `m = ⌊4 L / log L⌋` (`L = log(3 d)`).
- **Master induction** (`voutier_cor2_log_mahlerMeasure_gt_of_d2`): strong induction on `d = (minpoly ℚ α).natDegree`, reducing non-units, non-reciprocal elements, and prime-power degree drops (`deg(α ^ p) < deg(α)`) via `NonReciprocal`, degrees `4, 6, 8` via `SmallDegree`, and all remaining even degrees `d ≥ 10` via the regimes above.

**Public declarations** (extracted from source; the module docstring lists none)

`voutier_cor2_log_mahlerMeasure_gt_of_d2`

**Literature-linked results**

- *theorem, exact match* — Proves Voutier's Corollary 2 lower bound log M(alpha) > 2 / (log(3 * d))^3 for all degrees d >= 2 by strong induction from the quadratic base case d = 2. (1 declaration; Voutier 1996)

**Sources**: [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*


### Reductions for Voutier's Corollary 2: Non-Units, Non-Reciprocal Polynomials, and Prime Powers

`PaperLib.NumberTheory.Polynomial.Voutier.NonReciprocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/Voutier/NonReciprocal.lean) · 10 public theorems · 0 definitions · 1,012 lines

This module proves the structural reductions for Voutier's Corollary 2 Mahler-measure lower bound `2 / (log (3 * d)) ^ 3 < log M(α)` under standard Lean axioms:

1. **Non-unit algebraic numbers**: for any algebraic `α ≠ 0` whose `primitiveMinpoly α` is not monic or has constant term `|f(0)| ≠ 1`, we have `M(α) ≥ 2`, giving `log M(α) ≥ log 2 > 2 / (log (3 * d)) ^ 3` whenever `d ≥ 2`.
2. **Non-reciprocal algebraic units (Blaschke-product argument)**: if `α ≠ 0` is algebraic, not a root of unity, and `f = primitiveMinpoly α` is monic with `|f(0)| = 1` and `f ≠ C (f(0)) * f.reverse`, then `f` has no roots on the unit circle and the maximum modulus principle applied to a normalized Blaschke-product difference yields `2 * M(α) ^ 2 - M(α) - 2 ≥ 0`, hence `M(α) ≥ (1 + √17) / 4 > 32 / 25`, and `log M(α) > 2 / (log (3 * d)) ^ 3` when `d ≥ 3`.
3. **Reciprocal parity**: every irreducible reciprocal polynomial `f = C (f(0)) * f.reverse` of degree `d ≥ 2` with `|f(0)| = 1` has even degree and `f(0) = 1`.
4. **Prime-power degree reduction**: if `deg(α ^ p) < deg(α)` for a prime `p`, then either `log M(α) ≥ log 2 > 2 / (log (3 * d)) ^ 3` or there exists a nontorsion algebraic element `β` of strictly smaller degree `2 ≤ deg(β) < deg(α)` with `M(β) ≤ M(α)`.

**Main results**

- All results below live in `namespace PaperLib.NumberTheory.Polynomial.Voutier` and are proved under standard Lean axioms:
- `PaperLib.NumberTheory.Polynomial.Voutier.two_div_log_three_mul_cube_lt_log_two`: `2 / (log (3 * d)) ^ 3 < log 2` for `d ≥ 2`.
- `PaperLib.NumberTheory.Polynomial.Voutier.abs_coeff_zero_le_mahlerMeasure`: `|(primitiveMinpoly α).coeff 0| ≤ M(α)` for algebraic `α`.
- `PaperLib.NumberTheory.Polynomial.Voutier.two_le_mahlerMeasure_of_nonUnit`: `2 ≤ M(α)` for non-unit algebraic `α ≠ 0`.
- `PaperLib.NumberTheory.Polynomial.Voutier.two_div_log_three_mul_cube_lt_log_of_nonUnit`: `2 / (log (3 * d)) ^ 3 < log M(α)` for non-unit algebraic `α` of degree `d ≥ 2`.
- `PaperLib.NumberTheory.Polynomial.Voutier.` `two_mul_mahlerMeasure_sq_sub_sub_two_nonneg_of_ne_reverse`: Blaschke-product quadratic bound `0 ≤ 2 * M(α) ^ 2 - M(α) - 2` for non-reciprocal algebraic units `α ≠ 0` that are not roots of unity.
- `PaperLib.NumberTheory.Polynomial.Voutier.` `one_add_sqrt_seventeen_div_four_le_mahlerMeasure_of_ne_reverse`: exact radical lower bound `(1 + √17) / 4 ≤ M(α)` for non-reciprocal algebraic units `α ≠ 0`.
- `PaperLib.NumberTheory.Polynomial.Voutier.mahlerMeasure_gt_nonReciprocal_of_ne_reverse`: rational lower bound `32 / 25 < M(α)` for non-reciprocal algebraic units `α ≠ 0`.
- `PaperLib.NumberTheory.Polynomial.Voutier.two_div_log_three_mul_cube_lt_log_of_nonReciprocal`: `2 / (log (3 * d)) ^ 3 < log M(α)` for non-reciprocal algebraic units of degree `d ≥ 3`.
- `PaperLib.NumberTheory.Polynomial.Voutier.even_and_coeff_zero_eq_one_of_reciprocal`: `Even d` and `(primitiveMinpoly α).coeff 0 = 1` for reciprocal algebraic units of degree `d ≥ 2`.
- `PaperLib.NumberTheory.Polynomial.Voutier.exists_smaller_degree_of_natDegree_pow_prime_lt`: prime-power degree reduction when `deg(α ^ p) < deg(α)`.

**Literature-linked results**

- *theorem, close match* — Proves non-unit Mahler-measure bounds M(alpha) >= 2, Blaschke-product non-reciprocal lower bounds 2 * M(alpha)^2 - M(alpha) - 2 >= 0, (1 + sqrt(17))/4 &lt;= M(alpha), and M(alpha) > 32/25, even degree and constant term 1 for reciprocal units, and prime-power degree reduction. (10 declarations; Smyth 1971; Voutier 1996)

**Sources**: [Smyth 1971](https://doi.org/10.1112/blms/3.2.169), *On the Product of the Conjugates outside the unit circle of an Algebraic Integer*; [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*


### Discrete Rodrigues Legendre Polynomials for Voutier's Bound

`PaperLib.NumberTheory.Polynomial.Voutier.Rodrigues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/Voutier/Rodrigues.lean) · 9 public theorems · 5 definitions · 951 lines

This module defines the discrete Rodrigues Legendre polynomials `Q_{N, u}(X) = (1 / C(2u, u)) * Δ^u (C(X, u) * C(X - N, u))` in `ℚ[X]` and establishes their four key properties used in the Laurent / Voutier confluent Vandermonde interpolation determinant:

1. **Degree and leading coefficient**: `deg Q_{N, u} = u` and leading coefficient `1 / u!`, so `Q_{N, u} = C(X, u) + ∑_{r < u} c_r C(X, r)` (unit lower-triangular change of basis).
2. **Parity symmetry**: `Q_{N, u}(N - 1 - x) = (-1)^u Q_{N, u}(x)`.
3. **Exact `ℓ²`-norm**: `∑_{j=0}^{N-1} Q_{N, u}(j)^2 = C(N + u, 2u + 1) / C(2u, u)` via `u`-fold summation by parts and the Chu–Vandermonde identity.
4. **Uniform `ℓ²`-bound**: `∑_{j=0}^{N-1} Q_{N, u}(j)^2 ≤ (u!)^2 / ((2u)! (2u + 1)!) * N^(2u+1)`.

**Public declarations** (extracted from source; the module docstring lists none)

`binomPoly`, `binomPoly_natDegree`, `binomPoly_leadingCoeff`, `eval_binomPoly_nat`, `rodriguesPoly`, `rodriguesPoly_zero`, `rodriguesPoly_symm`, `rodriguesPoly_deg_and_lc`, `rodriguesPoly_sum_sq_eq`, `rodriguesPoly_sum_sq_le`, `exists_rodriguesPoly_eq_binomPoly_add`

**Literature-linked results**

- *theorem, close match* — Proves symmetry, exact L2 norm identity, upper norm bound, and unipotent binomial basis expansion for discrete Rodrigues polynomials. (6 declarations; Voutier 1996)

**Sources**: [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*


### Voutier's Corollary 2 for Small Reciprocal Degrees `d ∈ {4, 6, 8}`

`PaperLib.NumberTheory.Polynomial.Voutier.SmallDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Polynomial/Voutier/SmallDegree.lean) · 1 public theorems · 33 definitions · 1,492 lines

This module proves Voutier's Corollary 2 lower bound `2 / (log (3 * d)) ^ 3 < log M(α)` under standard Lean axioms for every nontorsion reciprocal unit `α` of degree `d ∈ {4, 6, 8}`:

1. **Newton's power-sum identities** proved directly by induction on the multiset of complex roots.
2. **Reciprocal power-sum bound**: via superadditivity of `x ↦ exp (k * x) + exp (-(k * x)) - 2` on `[0, ∞)`, every monic reciprocal polynomial `f` of degree `d` satisfies `|s_k| ≤ d - 2 + M(α) ^ k + M(α) ^ (-k)` for all `k ≥ 1`.
3. **Finite kernel-verified elimination**: for `d ∈ {4, 6, 8}` (`M_4 = 57/50`, `M_6 = 109/100`, `M_8 = 213/200`), the Newton recurrence with `|s_k| ≤ B_{d,k}` (`1 ≤ k ≤ 24`) leaves only 12 / 35 / 97 explicit products of cyclotomic polynomials `Φ_n` (`deg Φ_n ≤ 8`), forcing `IsOfFinOrder α`, contradiction.

**Public declarations** (extracted from source; the module docstring lists none)

`two_div_log_three_mul_cube_lt_log_of_natDegree_mem_four_six_eight`

**Literature-linked results**

- *theorem, close match* — Proves Voutier's Corollary 2 lower bound log M(alpha) > 2 / (log(3 * d))^3 for all nontorsion algebraic elements of degree d in {4, 6, 8}. (1 declaration; Voutier 1996)

**Sources**: [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*


