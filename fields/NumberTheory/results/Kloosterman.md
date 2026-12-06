# Kloosterman

Area `PaperLib.NumberTheory.Kloosterman` of DeepMind's PaperLib: 17 modules, 326 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryCongruence` | 7 | 2-Adic Congruences for Binary Kloosterman Sums Modulo 8 and Modulo 16 |
| `BinaryKloosterman` | 47 | Characteristic-Two Traces, Subtraces, and Binary Kloosterman Sums |
| `CompositeBound` | 9 | Estermann's Composite-Modulus Kloosterman Bound |
| `Defs` | 77 | Polymorphic Kloosterman, Twisted Kloosterman, and Salié Sums |
| `DiscriminantSum` | 21 | Quadratic Discriminant Folding, Salié's Formula, and Kloosterman Fourth Moments |
| `HyperKloosterman` | 28 | Deligne–Mordell Hyper-Kloosterman Sums and Gauss-Sum Plancherel Theory |
| `LaurentStepanov/AuxPoly` | 10 | Artin–Schreier Stepanov Auxiliary Polynomials and Non-Vanishing |
| `LaurentStepanov/EvenBound` | 8 | Stepanov Trace-Fiber Multiplicity and Kloosterman Bounds over Even Extensions |
| `LaurentStepanov/TracePoly` | 16 | Kloosterman Frobenius Trace Polynomials and Pole-Cleared Hasse Derivatives |
| `PrimePowerBound` | 14 | Sharp Prime-Power Kloosterman Bounds, Universal Divisor Estimate, and Dyadic Sharpness Witness |
| `StationaryPhase` | 34 | Prime-Power Kloosterman Sums: Stationary Phase and Exact Evaluations |
| `SubfieldZero` | 6 | Subfield Zeros of Binary Kloosterman Sums |
| `TeichmullerSum` | 11 | Teichmüller Sum Decompositions and 2-Adic Divisibility in Characteristic Two |
| `WeilBound/CarlitzChar` | 23 | Carlitz's Kloosterman Polynomial Character and Exact Degree-Sum Collapse |
| `WeilBound/ExtensionIdentity` | 6 | Trace-Lift Decomposition, Newton's Recurrence, and Carlitz's Extension Identity |
| `WeilBound/SharpBound` | 5 | Archimedean Riemann Hypothesis and Weil's Sharp Kloosterman Bound |
| `WeilBound/TwistedBound` | 4 | Weil's Sharp Bound for Multiplicatively Twisted Kloosterman Sums over Finite Fields |

### 2-Adic Congruences for Binary Kloosterman Sums Modulo 8 and Modulo 16

`PaperLib.NumberTheory.Kloosterman.BinaryCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/BinaryCongruence.lean) · 7 public theorems · 10 definitions · 917 lines

Over a finite field $F$ of characteristic $2$ with $m = [F : \mathbb{F}_2]$ ($|F| = 2^m$), lifting $\mathcal{K}_{2^m}(a)$ into $W_2(F)$ as $2^m - 2 \sum_{x \in F^\times} \tau(\mathrm{Tr}_{2^m}(x^{-1} + a x))$ characterizes divisibility of $\mathcal{K}_{2^m}(a)$ by $8$ ($m \ge 3$) and by $16$ ($m \ge 4$), under standard Lean axioms.

**Main declarations**

- `FiniteField.eight_dvd_binaryKloostermanSum_iff`, `FiniteField.not_eight_dvd_binaryKloostermanSum_one_of_binaryDegree_eq_two`
- `FiniteField.sixteen_dvd_binaryKloostermanSum_iff`, `FiniteField.absTrace_eq_zero_and_subtrace_eq_zero_of_dvd_binaryKloostermanSum`
- `FiniteField.binaryKloostermanSum_one_of_binaryDegree_eq_four`, `FiniteField.exists_subtrace_ne_zero_of_dvd_binaryKloostermanSum_of_binaryDegree_eq_three`, `FiniteField.exists_subtrace_ne_zero_of_dvd_binaryKloostermanSum_galoisField_two_three`

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Charpin, Helleseth & Zinoviev 2007](https://doi.org/10.1016/j.jcta.2006.06.002), *The divisibility modulo 24 of Kloosterman sums on GF(2^m), m odd*; [Charpin, Helleseth & Zinoviev 2009](https://doi.org/10.1016/j.disc.2008.11.010), *Divisibility properties of classical binary Kloosterman sums*


### Characteristic-Two Traces, Subtraces, and Binary Kloosterman Sums

`PaperLib.NumberTheory.Kloosterman.BinaryKloosterman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/BinaryKloosterman.lean) · 47 public theorems · 5 definitions · 802 lines

This module develops the degree `FiniteField.binaryDegree` of a characteristic-$2$ field over its prime subfield $\mathbb{Z}/2\mathbb{Z}$, the characteristic-$2$ absolute trace sum $\mathrm{Tr}_{2^t}(a) = \sum_{0 \le i < t} a^{2^i}$ (`FiniteField.absTrace`), the quadratic subtrace $\mathrm{S}_{2^t}(a) = \sum_{0 \le i < j < t} a^{2^i + 2^j}$ (`FiniteField.subtrace`), the canonical binary additive character $x \mapsto (-1)^{\mathrm{Tr}_{F/\mathbb{F}_2}(x)}$ (`FiniteField.binaryAddChar`), and the integer-valued binary Kloosterman sum $\mathcal{K}_{2^m}(a) = 1 + \sum_{x \in F^\times} (-1)^{\mathrm{Tr}_{F/\mathbb{F}_2}(x^{-1} + a x)}$ (`FiniteField.binaryKloostermanSum`), together with bridges to `AddChar.kloostermanSum`, Frobenius and ring-isomorphism invariance, the unit first moment, modulo-$4$ divisibility for $[F : \mathbb{F}_2] \ge 2$, and exact evaluations in degrees $1$ and $2$. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteField.binaryDegree`, `FiniteField.binaryDegree_eq_finrank`, `FiniteField.card_eq_two_pow_binaryDegree`, `FiniteField.binaryDegree_pos`, `FiniteField.binaryDegree_ringEquiv`, `FiniteField.binaryDegree_eq_mul_finrank`, `FiniteField.binaryDegree_dvd_of_algebra`, `FiniteField.binaryDegree_zmod_two`, `FiniteField.binaryDegree_galoisField`: canonical degree over $\mathbb{Z}/2\mathbb{Z}$ without requiring an ambient `Algebra (ZMod 2) F` instance.
- `FiniteField.absTrace`, `FiniteField.subtrace`, `FiniteField.absTrace_add`, `FiniteField.absTrace_sq_eq_self`, `FiniteField.absTrace_binaryDegree_eq_zero_or_one`, `FiniteField.algebraMap_trace_zmod_two_eq_absTrace`, `FiniteField.subtrace_sq_eq_self`, `FiniteField.subtrace_binaryDegree_eq_zero_or_one`: characteristic-$2$ absolute trace and quadratic subtrace sums with prime-subfield idempotence and `Algebra.trace` bridge.
- `FiniteField.binaryAddChar`, `FiniteField.binaryAddChar_apply`, `FiniteField.binaryAddChar_sq`, `FiniteField.binaryAddChar_ne_one`, `FiniteField.binaryAddChar_comp_trace`, `FiniteField.binaryKloostermanSum`, `FiniteField.binaryKloostermanSum_eq_one_add_kloostermanSum`, `FiniteField.binaryKloostermanSum_def`, `FiniteField.intCast_binaryKloostermanSum_eq_one_add_kloostermanSum`: canonical binary additive character and binary Kloosterman sum with `AddChar.kloostermanSum` bridges over $\mathbb{Z}$ and $\mathbb{C}$.
- `FiniteField.binaryKloostermanSum_zero`, `FiniteField.binaryKloostermanSum_sq`, `FiniteField.binaryKloostermanSum_ringEquiv`, `FiniteField.sum_units_binaryKloostermanSum`, `FiniteField.four_dvd_binaryKloostermanSum`, `FiniteField.binaryKloostermanSum_zmod_two_one`, `FiniteField.not_four_dvd_binaryKloostermanSum_zmod_two_one`, `FiniteField.binaryKloostermanSum_one_of_binaryDegree_eq_two`, `FiniteField.binaryKloostermanSum_eq_zero_of_binaryDegree_eq_two`: symmetries, unit first moment, modulo-$4$ divisibility for $[F : \mathbb{F}_2] \ge 2$, sharpness at $\mathbb{F}_2$, and complete degree-$2$ evaluation.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Charpin, Helleseth & Zinoviev 2007](https://doi.org/10.1016/j.jcta.2006.06.002), *The divisibility modulo 24 of Kloosterman sums on GF(2^m), m odd*; [Charpin, Helleseth & Zinoviev 2009](https://doi.org/10.1016/j.disc.2008.11.010), *Divisibility properties of classical binary Kloosterman sums*; [Carlitz 1969](https://doi.org/10.4064/aa-16-2-179-194), *Kloosterman sums and finite field extensions*


### Estermann's Composite-Modulus Kloosterman Bound

`PaperLib.NumberTheory.Kloosterman.CompositeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/CompositeBound.lean) · 9 public theorems · 0 definitions · 293 lines

This module establishes Estermann's universal composite-modulus Kloosterman bound via coprime Chinese-remainder factorization (`Int.kloostermanSum_mul_of_coprime`), unit-scaling invariance and multiplicativity of the three-term greatest common divisor $\gcd(a, b, c)$, and induction across coprime prime-power factorizations on top of `PrimePowerBound` and `WeilBound`:

- **Three-term gcd invariance and multiplicativity**: `Nat.gcd_intGcd_mul_coprime_left_eq`, `Nat.gcd_intGcd_mul_coprime_sq_right_eq`, `Nat.gcd_intGcd_mul_of_modEq`, and `Nat.gcd_intGcd_mul_of_coprime`.
- **Refined universal composite Kloosterman bound**: `Int.norm_kloostermanSum_le_dyadic_two_pow_primeFactors`, showing $\Vert S(a, b; c) \Vert \le \sqrt{2}^{\mathbf{1}_{32 \mid c}}\,2^{\omega(c)}$ $\times \sqrt{\gcd(a, b, c)}\sqrt{c}$ for every $c \ge 1$ and $a, b \in \mathbb{Z}$.
- **Sharper $32 \nmid c$ / odd-modulus bound and Estermann's divisor-count bound**: `Int.norm_kloostermanSum_le_two_pow_primeFactors_of_not_dvd`, `Int.norm_kloostermanSum_le_two_pow_primeFactors_of_odd`, and `Int.norm_kloostermanSum_le_card_divisors` ($\Vert S(a, b; c) \Vert \le \tau(c)\sqrt{\gcd(a, b, c)}\sqrt{c}$).
- **Sharpness of the dyadic obstruction**: `Int.not_forall_norm_kloostermanSum_le_two_pow_primeFactors` witnessed at $(64, 1, 9)$.

**Main declarations**

- `Nat.gcd_intGcd_mul_coprime_left_eq`, `Nat.gcd_intGcd_mul_coprime_sq_right_eq`, `Nat.gcd_intGcd_mul_of_modEq`, `Nat.gcd_intGcd_mul_of_coprime`
- `Int.norm_kloostermanSum_le_dyadic_two_pow_primeFactors`, `Int.norm_kloostermanSum_le_two_pow_primeFactors_of_not_dvd`, `Int.norm_kloostermanSum_le_two_pow_primeFactors_of_odd`, `Int.norm_kloostermanSum_le_card_divisors`
- `Int.not_forall_norm_kloostermanSum_le_two_pow_primeFactors`

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Estermann 1961](https://doi.org/10.1112/s0025579300002187), *On Kloosterman's sum*; [Kloosterman 1926](https://doi.org/10.1007/bf02564120), *On the representation of numbers in the form ax2+by2+cz2+dt2*


### Polymorphic Kloosterman, Twisted Kloosterman, and Salié Sums

`PaperLib.NumberTheory.Kloosterman.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/Defs.lean) · 77 public theorems · 4 definitions · 1,006 lines

Canonical polymorphic `AddChar` and `MulChar` theory of Kloosterman sums, multiplicatively twisted Kloosterman sums, and Salié sums over finite-unit commutative rings and finite fields, together with bridges to `AddChar.untwistedKloostermanSum`, `AddChar.twistedKloostermanSum`, and `Int.kloostermanSum` (`PaperLib.NumberTheory.Sieve.Kloosterman`), symmetries, functoriality, product-ring and Chinese-remainder multiplicativity, Frobenius invariance, finite-field degenerate evaluations, first and second moments, and multiplicative Mellin / Gauss-sum convolution identities.

**Main declarations**

- `MulChar.compMulEquiv`, `AddChar.kloostermanSum`, `AddChar.mulCharKloostermanSum`, `AddChar.salieSum`, `AddChar.kloostermanSum_eq_untwistedKloostermanSum`, `AddChar.mulCharKloostermanSum_eq_twistedKloostermanSum`, `ZMod.kloostermanSum_stdAddChar_eq_intKloostermanSum`: domain transport of multiplicative characters and polymorphic Kloosterman, twisted Kloosterman, and Salié sums with bridges over `ℂ` and `ZMod c`.
- `AddChar.mulCharKloostermanSum_comm`, `AddChar.kloostermanSum_comm`, `AddChar.salieSum_comm`, `AddChar.mulCharKloostermanSum_mul_unit_left`, `AddChar.mulCharKloostermanSum_unit_left`, `AddChar.kloostermanSum_mul_unit_swap`, `AddChar.kloostermanSum_unit_left`, `AddChar.salieSum_unit_left`, `AddChar.mulCharKloostermanSum_inv_left`, `AddChar.kloostermanSum_inv_left`, `AddChar.mulCharKloostermanSum_neg`, `AddChar.kloostermanSum_neg`, `AddChar.star_mulCharKloostermanSum_of_norm_eq_one`, `AddChar.star_mulCharKloostermanSum`, `AddChar.star_mulCharKloostermanSum_eq_comm`, `AddChar.star_kloostermanSum_of_norm_eq_one`, `AddChar.star_kloostermanSum`, `AddChar.im_kloostermanSum_eq_zero`, `AddChar.norm_mulCharKloostermanSum_le_card_units`, `AddChar.norm_kloostermanSum_le_card_units`, `AddChar.kloostermanSum_ringEquiv`, `AddChar.mulCharKloostermanSum_ringEquiv`, `AddChar.salieSum_ringEquiv`, `RingHom.map_kloostermanSum`, `RingHom.map_mulCharKloostermanSum`, `AddChar.kloostermanSum_prod`, `AddChar.mulCharKloostermanSum_prod`, `Int.kloostermanSum_mul_of_coprime_sq`, `AddChar.mulCharKloostermanSum_pow_char`, `AddChar.mulCharKloostermanSum_comp_frobenius_symm_pow_char`, `AddChar.kloostermanSum_pow_char`, `AddChar.salieSum_pow_char`: symmetries, conjugation, reality, triangle inequality, ring transport, product-ring and CRT multiplicativity, and Frobenius.
- `Fintype.sum_eq_zero_add_sum_units`, `gaussSum_eq_sum_units`, `AddChar.kloostermanSum_zero_zero_field`, `AddChar.mulCharKloostermanSum_zero_zero_of_ne_one`, `AddChar.kloostermanSum_zero_right`, `AddChar.kloostermanSum_zero_left`, `AddChar.mulCharKloostermanSum_zero_right`, `AddChar.mulCharKloostermanSum_zero_left`, `AddChar.sum_mulCharKloostermanSum_left`, `AddChar.sum_kloostermanSum_left`, `AddChar.sum_kloostermanSum_right`, `AddChar.sum_unit_kloostermanSum_right`, `AddChar.sum_norm_mulCharKloostermanSum_sq_right`, `AddChar.sum_unit_norm_kloostermanSum_sq`, `AddChar.sum_prod_norm_mulCharKloostermanSum_sq`, `AddChar.sum_prod_norm_kloostermanSum_sq`, `AddChar.sum_prod_units_norm_kloostermanSum_sq`, `AddChar.sum_prod_units_norm_mulCharKloostermanSum_sq_of_ne_one`, `AddChar.sum_prod_ne_zero_norm_kloostermanSum_sq`, `AddChar.sum_prod_ne_zero_norm_mulCharKloostermanSum_sq_of_ne_one`, `AddChar.sum_unit_mulChar_mul_kloostermanSum_eq_gaussSum_sq`, `AddChar.card_sub_one_mul_kloostermanSum_eq_sum_gaussSum_sq`: finite-field sum splitting, Gauss-sum unit reduction, degenerate values, first and second moments, Mellin and Gauss-sum Fourier identities, and `ZMod 5` witnesses.

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Kloosterman 1926](https://doi.org/10.1007/bf02564120), *On the representation of numbers in the form ax2+by2+cz2+dt2*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*; [Estermann 1961](https://doi.org/10.1112/s0025579300002187), *On Kloosterman's sum*


### Quadratic Discriminant Folding, Salié's Formula, and Kloosterman Fourth Moments

`PaperLib.NumberTheory.Kloosterman.DiscriminantSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/DiscriminantSum.lean) · 21 public theorems · 1 definitions · 895 lines

Over a finite field $F$ of odd characteristic, the fibers of the rational Laurent phase $u \mapsto a u + b u^{-1}$ ($a, b \in F^\times$) over $s \in F$ are governed by the quadratic discriminant $\Delta(s) = s^2 - 4 a b$, folding the untwisted Kloosterman sum into a character sum twisted by `quadraticChar F`. Twisting instead by `quadraticChar F` yields Salié's sum `AddChar.salieSum`, whose fibers over $t = w + w^{-1}$ satisfy $\sum_{w + w^{-1} = t} \chi_F(w) = \chi_F(t + 2) + \chi_F(t - 2)$, collapsing Salié's sum to zero when $a b$ is a non-square and to $\chi_F(a)\,g(\chi_F, \psi)\,(\psi(2 r) + \psi(-2 r))$ when $a b = r^2$, with unconditional bound $\|T(\psi; a, b)\| \le 2\sqrt{|F|}$. Over arbitrary finite fields (including characteristic $2$), counting the inversive-additive shift quadruples $u + v = x + y$, $u^{-1} + v^{-1} = x^{-1} + y^{-1}$ in $(F^\times)^4$ yields the exact fourth moments of Kloosterman sums, exhibiting the characteristic-$2$ jump between $2|F|^3 - 3|F|^2 - 3|F| - 1$ ($\mathrm{char}(F) \ne 2$) and $2|F|^3 - 2|F|^2 - 3|F| - 1$ ($\mathrm{char}(F) = 2$).

**Main declarations**

- `AddChar.kloostermanSum_eq_sum_quadraticChar_discriminant`, `AddChar.kloostermanSum_eq_sum_quadraticChar_discriminant_complex`: quadratic discriminant folding $K(\psi; a, b) = \sum_{s \in F} \chi_F(s^2 - 4 a b)\,\psi(s)$ for $a, b \ne 0$ and `ringChar F ≠ 2`.
- `AddChar.sum_quadraticChar_fiber_add_inv`, `AddChar.salieSum_eq_zero_of_not_isSquare`, `AddChar.salieSum_eq_zero_of_quadraticChar_eq_neg_one`, `AddChar.salieSum_eq_of_mul_eq_sq`, `AddChar.salieSum_eq_of_mul_eq_sq_complex`, `AddChar.norm_salieSum_le_two_mul_sqrt_card`: Salié's fiber identity, non-square vanishing, closed-form Gauss-sum evaluation on squares, and unconditional $2\sqrt{|F|}$ bound.
- `Units.inversiveShiftQuadruples`, `Units.card_inversiveShiftQuadruples_of_char_ne_two`, `Units.card_inversiveShiftQuadruples_of_char_eq_two`, `Units.card_inversiveShiftQuadruples`, `AddChar.sum_prod_norm_kloostermanSum_pow_four`, `AddChar.sum_unit_norm_kloostermanSum_pow_four_of_char_ne_two`, `AddChar.sum_unit_norm_kloostermanSum_pow_four_of_char_eq_two`, `AddChar.sum_unit_norm_kloostermanSum_pow_four`: inversive shift quadruple counting and exact Kloosterman fourth moments across all characteristics, with `ZMod 2`, `ZMod 3`, and `ZMod 5` witnesses.

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Estermann 1961](https://doi.org/10.1112/s0025579300002187), *On Kloosterman's sum*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*; [Kloosterman 1926](https://doi.org/10.1007/bf02564120), *On the representation of numbers in the form ax2+by2+cz2+dt2*


### Deligne–Mordell Hyper-Kloosterman Sums and Gauss-Sum Plancherel Theory

`PaperLib.NumberTheory.Kloosterman.HyperKloosterman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/HyperKloosterman.lean) · 28 public theorems · 2 definitions · 662 lines

Canonical polymorphic theory of $k$-dimensional hyper-Kloosterman sums $\mathrm{Kl}_k(\psi; c) = \sum_{u_1 \cdots u_k = c} \psi(u_1 + \dots + u_k)$ over commutative rings with finite unit group and finite fields:

- the multiplicative torus fiber `Units.hyperbolaFinset k c`, its coordinate-permutation stability, inductive decomposition, and exact cardinality $|R^\times|^{k-1}$ ($k \ge 1$);
- `AddChar.hyperKloostermanSum`, low-dimensional specializations ($k = 0, 1, 2$, identifying $\mathrm{Kl}_2(\psi; c) = K(\psi; 1, c)$), coordinate-permutation invariance, functorial ring transport, complex conjugation, inductive multiplicative convolution, and product-ring multiplicativity;
- finite-field multiplicative Mellin transform $\sum_x \chi(x)\,\mathrm{Kl}_k(\psi; x) = g(\chi, \psi)^k$, Fourier inversion, Plancherel second-moment identity $(|F| - 1) \sum_{c \in F^\times} \|\mathrm{Kl}_k(\psi; c)\|^2 = (|F| - 2)|F|^k + 1$, root-mean-square bounds, and Mordell's individual bound $\|\mathrm{Kl}_k(\psi; c)\| \le |F|^{(k+1)/2} / \sqrt{|F| - 1}$.

**Main declarations**

- `Units.hyperbolaFinset`, `Units.hyperbolaFinset_def`, `Units.mem_hyperbolaFinset`, `Units.comp_perm_mem_hyperbolaFinset_iff`, `Units.map_perm_hyperbolaFinset`, `Units.card_hyperbolaFinset`: $(k - 1)$-dimensional multiplicative hyperbola fiber in $(R^\times)^k$.
- `AddChar.hyperKloostermanSum`, `AddChar.hyperKloostermanSum_def`, `AddChar.hyperKloostermanSum_zero`, `AddChar.hyperKloostermanSum_one`, `AddChar.hyperKloostermanSum_two`, `AddChar.hyperKloostermanSum_one_left`, `AddChar.hyperKloostermanSum_eq_sum_comp_perm`, `AddChar.hyperKloostermanSum_ringEquiv`, `RingHom.map_hyperKloostermanSum`, `AddChar.star_hyperKloostermanSum`: polymorphic hyper-Kloosterman sums, low-dimensional evaluations, and functoriality.
- `AddChar.hyperKloostermanSum_succ`, `AddChar.hyperKloostermanSum_prod`, `AddChar.sum_mulChar_mul_hyperKloostermanSum_eq_gaussSum_pow`, `AddChar.card_sub_one_mul_hyperKloostermanSum_eq_sum_gaussSum_pow`, `AddChar.card_sub_one_mul_hyperKloostermanSum_eq_neg_one_pow_add`, `AddChar.card_sub_one_mul_sum_norm_hyperKloostermanSum_sq`, `AddChar.sqrt_avg_norm_hyperKloostermanSum_sq_eq`, `AddChar.sqrt_avg_norm_hyperKloostermanSum_sq_le`, `AddChar.sqrt_avg_norm_hyperKloostermanSum_sq_lt`, `AddChar.norm_hyperKloostermanSum_le_sqrt_div`, `AddChar.norm_hyperKloostermanSum_le_rpow`: multiplicative convolution, product-ring multiplicativity, Mellin–Gauss Fourier identities, exact Parseval formula, root-mean-square bounds, and Mordell's bound.

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Deligne 1977](https://doi.org/10.1007/bfb0091523), *Applications de la formule des traces aux sommes trigonométriques*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*


### Artin–Schreier Stepanov Auxiliary Polynomials and Non-Vanishing

`PaperLib.NumberTheory.Kloosterman.LaurentStepanov.AuxPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/LaurentStepanov/AuxPoly.lean) · 10 public theorems · 5 definitions · 539 lines

This module defines the Artin–Schreier Stepanov auxiliary polynomials $W(X)$ and $\widetilde{W}(X)$ built from `Polynomial.kloostermanTracePoly` and `Polynomial.shiftedKloostermanTracePoly`, establishes their degree bounds and shift relation, and proves their non-vanishing over finite fields of prime characteristic $p$ via Artin–Schreier irreducibility over $E(X, Y)$ and determinant evaluation at $(X, X^Q)$.

**Main declarations**

- `Polynomial.artinSchreierAuxPoly`, `Polynomial.artinSchreierAuxPoly_def`, `Polynomial.shiftedArtinSchreierAuxPoly`, `Polynomial.shiftedArtinSchreierAuxPoly_def`: Artin–Schreier Stepanov auxiliary polynomials with `_def` expansions and additive `@[simp]` APIs.
- `Polynomial.shiftedArtinSchreierAuxPoly_eq_X_pow_mul`, `Polynomial.natDegree_artinSchreierAuxPoly_le`: monomial shift relation and degree bound.
- `Polynomial.artinSchreierAuxPoly_ne_zero`, `Polynomial.shiftedArtinSchreierAuxPoly_ne_zero`: non-vanishing when $b \neq 0$ and $p(K + 1) < |E|$.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*


### Stepanov Trace-Fiber Multiplicity and Kloosterman Bounds over Even Extensions

`PaperLib.NumberTheory.Kloosterman.LaurentStepanov.EvenBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/LaurentStepanov/EvenBound.lean) · 8 public theorems · 2 definitions · 567 lines

This module combines the pole-cleared Hasse-derivative jets (`TracePoly`) and Artin–Schreier auxiliary polynomial non-vanishing (`AuxPoly`) to establish Stepanov's trace-fiber multiplicity bounds and $O_p(|E|^{1/2})$ Kloosterman sum estimates over even-degree finite fields $|E| = p^{2m}$ in arbitrary prime characteristic $p$, together with a concrete characteristic-$2$ witness over $\mathbb{F}_4$.

**Main declarations**

- `FiniteField.card_mul_le_of_forall_frobeniusTrace_eq`, `FiniteField.card_le_of_forall_frobeniusTrace_eq_even`, `FiniteField.card_filter_frobeniusTrace_le`, `FiniteField.abs_card_filter_frobeniusTrace_sub_le`: one-sided and two-sided Stepanov multiplicity bounds for Frobenius-trace fibers of $a x + b x^{-1}$.
- `FiniteField.norm_sum_units_of_factors_frobeniusTrace_le`, `FiniteField.norm_sum_kloosterman_addChar_even_le`, `FiniteField.norm_sum_filter_ne_zero_kloosterman_addChar_even_le`: $8 p^4 \sqrt{|E|}$ Kloosterman sum bounds over even-degree finite fields $|E| = p^{2m}$.
- `FiniteField.exists_even_char_two_kloosterman_addChar_ne_zero`: concrete `[Nontrivial]` witness in characteristic $2$ over $\mathbb{F}_4$.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*


### Kloosterman Frobenius Trace Polynomials and Pole-Cleared Hasse Derivatives

`PaperLib.NumberTheory.Kloosterman.LaurentStepanov.TracePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/LaurentStepanov/TracePoly.lean) · 16 public theorems · 2 definitions · 327 lines

This module develops the pole-cleared Kloosterman Frobenius trace polynomials $H(X)$ and $\widetilde{H}(X) = X^{p^d - p^{d-1}} H(X)$ over commutative semirings and finite fields of arbitrary prime characteristic $p$, their degree bounds, evaluations on $E^\times$, characteristic-$p$ Artin–Schreier telescoping identities, and recursive pole-cleared Hasse-derivative jets for $\widetilde{H}$ and $\widetilde{H}^j$.

**Main declarations**

- `Polynomial.kloostermanTracePoly`, `Polynomial.kloostermanTracePoly_def`, `Polynomial.shiftedKloostermanTracePoly`, `Polynomial.shiftedKloostermanTracePoly_def`: pole-cleared Frobenius trace polynomials $H(X)$ and $\widetilde{H}(X)$ with `_def` expansions, `@[simp, grind =]` base cases, and `map_*` functoriality.
- `Polynomial.natDegree_kloostermanTracePoly_le`, `Polynomial.natDegree_shiftedKloostermanTracePoly_le`, `Polynomial.eval_zero_shiftedKloostermanTracePoly`: degree bounds and vanishing at $0$.
- `Polynomial.eval_kloostermanTracePoly`, `Polynomial.eval_shiftedKloostermanTracePoly`, `Polynomial.kloostermanTracePoly_pow_sub_shiftedKloostermanTracePoly`, `Polynomial.shiftedKloostermanTracePoly_pow_sub`: evaluations on $E^\times$ and characteristic-$p$ Artin–Schreier polynomial identities.
- `Polynomial.exists_X_pow_mul_hasseDeriv_shiftedKloostermanTracePoly_eq`, `Polynomial.exists_eval_eq_pow_mul_hasseDeriv_shiftedKloostermanTracePoly_pow`: pole-cleared Hasse-derivative polynomial jets of $\widetilde{H}$ and $\widetilde{H}^j$.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*


### Sharp Prime-Power Kloosterman Bounds, Universal Divisor Estimate, and Dyadic Sharpness Witness

`PaperLib.NumberTheory.Kloosterman.PrimePowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/PrimePowerBound.lean) · 14 public theorems · 2 definitions · 934 lines

Sharp archimedean upper bounds for odd and dyadic prime-power Kloosterman sums, universal divisor-count bounds $\tau(p^m)\,\gcd(a, b, p^m)^{1/2}\,p^{m/2}$, and the explicit modulo-$64$ dyadic sharpness evaluation $S(1, 9; 64) = 16\sqrt{2}\cos(\pi / 16) > 16$, building on `PaperLib.NumberTheory.Kloosterman.StationaryPhase`.

**Main declarations**

- `Int.norm_kloostermanSum_odd_prime_pow_le_of_not_dvd`, `Int.norm_kloostermanSum_prime_pow_le_of_prime_bound`, `Int.norm_kloostermanSum_odd_prime_pow_le_of_prime_bound`: sharp odd prime-power bound $2\sqrt{\gcd(\gcd(a, b), p^m)}\,\sqrt{p^m}$ via common-$p$ induction.
- `Int.kloostermanSum_two_pow_even_diag`, `Int.kloostermanSum_two_pow_even_of_unit_mul_sq`, `Int.norm_kloostermanSum_sixteen_le`, `Int.norm_kloostermanSum_two_pow_le_of_not_dvd`, `Int.norm_kloostermanSum_two_pow_le`, `Int.norm_kloostermanSum_two_pow_le_two_of_le_four`: exact evaluation of even dyadic Kloosterman sums ($m = 2k \ge 6$), unconditional dyadic bound $2\sqrt{2}\sqrt{\gcd(\gcd(a, b), 2^m)}\,\sqrt{2^m}$, and sharper constant $2$ for $m \le 4$.
- `Int.norm_kloostermanSum_two_pow_le_card_divisors`, `Int.norm_kloostermanSum_prime_pow_le_card_divisors_of_prime_bound`: universal divisor-count bound $\tau(p^m)\sqrt{\gcd(\gcd(a, b), p^m)}\,\sqrt{p^m}$ for all primes $p$ and $m$.
- `Int.kloostermanSum_one_nine_sixtyFour`, `Int.kloostermanSum_one_nine_sixtyFour_eq_sqrt_two_mul_cos`, `Int.sixteen_lt_norm_kloostermanSum_one_nine_sixtyFour`: exact closed forms and strict lower bound $\|S(1, 9; 64)\| > 16 = 2\sqrt{64}$.

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Estermann 1961](https://doi.org/10.1112/s0025579300002187), *On Kloosterman's sum*; [Kloosterman 1926](https://doi.org/10.1007/bf02564120), *On the representation of numbers in the form ax2+by2+cz2+dt2*


### Prime-Power Kloosterman Sums: Stationary Phase and Exact Evaluations

`PaperLib.NumberTheory.Kloosterman.StationaryPhase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/StationaryPhase.lean) · 34 public theorems · 2 definitions · 1,027 lines

Elementary $p$-adic stationary-phase reduction, congruence vanishing criteria, evaluations modulo $4$ and $8$, Hensel square-root lifting, and Salié's closed forms for `Int.kloostermanSum`.

**Main declarations**

- `ZMod.stdExpChar_mul_of_mul_eq`, `ZMod.isUnit_intCast_prime_pow_of_not_dvd`, `ZMod.card_ker_unitsMap_prime_pow_sub`, `ZMod.card_fiber_unitsMap_prime_pow_sub`, `ZMod.exists_unit_mul_sq_eq_of_prime_pow`.
- `Int.kloostermanSum_prime_mul_prime_pow`, `Int.kloostermanSum_prime_mul_prime_pow_one_ne`, `Int.kloostermanSum_prime_pow_eq_zero_of_dvd_left`, `Int.kloostermanSum_prime_pow_eq_zero_of_dvd_right`.
- `Int.kloostermanSum_eq_sum_stationary`, `Int.kloostermanSum_prime_pow_eq_sum_stationary_cosets`, `Int.kloostermanSum_sq_modulus_eq_sum_lifts`, `Int.kloostermanSum_prime_pow_eq_zero_of_not_exists_unit_sq`, `Int.kloostermanSum_prime_pow_eq_zero_of_not_exists_int_sq_modEq`, `Int.kloostermanSum_prime_pow_eq_zero_of_jacobiSym_eq_neg_one`, `Int.kloostermanSum_two_pow_eq_zero_of_emod_four_ne`, `Int.kloostermanSum_two_pow_eq_zero_of_mul_emod_eight_ne_one`.
- `Int.kloostermanSum_four_of_odd`, `Int.kloostermanSum_four_eq_of_odd`, `Int.norm_kloostermanSum_four_le`, `Int.kloostermanSum_eight_of_odd`, `Int.kloostermanSum_eight_eq_of_odd`, `Int.norm_kloostermanSum_eight_le`.
- `Int.quadUnit`, `Int.norm_gaussSum_quadraticChar_prime`, `Int.kloostermanSum_odd_prime_pow_even`, `Int.kloostermanSum_odd_prime_pow_even_eq_cos`, `Int.kloostermanSum_odd_prime_pow_even_of_unit_sq_half`, `Int.kloostermanSum_odd_prime_pow_odd`, `Int.kloostermanSum_odd_prime_pow_odd_eq_cos_of_mod_four_eq_one`, `Int.kloostermanSum_odd_prime_pow_odd_eq_sin_of_mod_four_eq_three`.

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Estermann 1961](https://doi.org/10.1112/s0025579300002187), *On Kloosterman's sum*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Kloosterman 1926](https://doi.org/10.1007/bf02564120), *On the representation of numbers in the form ax2+by2+cz2+dt2*


### Subfield Zeros of Binary Kloosterman Sums

`PaperLib.NumberTheory.Kloosterman.SubfieldZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/SubfieldZero.lean) · 6 public theorems · 1 definitions · 528 lines

This module proves the characterization of zeros of binary Kloosterman sums over proper field extensions due to Lisoněk and Moisio (*Designs, Codes and Cryptography* 59 (2011), 223–230). For a proper extension $E / K$ of finite fields of characteristic $2$ ($[E : K] > 1$) and a nonzero element $a \in K^\times$, the completed binary Kloosterman sum $\mathcal{K}_{|E|}(a)$ vanishes if and only if $[E : \mathbb{F}_2] = 4$ and $a = 1$. All declarations are proved under standard Lean axioms.

**Main declarations**

- `FiniteField.binaryDegree_eq_four_and_eq_one_of_binaryKloostermanSum_algebraMap_eq_zero`: if $1 < [E : K]$, $a \in K^\times$, and $\mathcal{K}_{|E|}(\iota_{K/E}(a)) = 0$, then $[E : \mathbb{F}_2] = 4$ and $a = 1$.
- `FiniteField.binaryKloostermanSum_one_of_binaryDegree_eq_four_ext`: conversely, for every finite field $E$ of characteristic $2$ with $[E : \mathbb{F}_2] = 4$, $\mathcal{K}_{16}(1) = 0$.
- `FiniteField.binaryKloostermanSum_algebraMap_eq_zero_iff`: complete equivalence $\mathcal{K}_{|E|}(\iota_{K/E}(a)) = 0 \iff [E : \mathbb{F}_2] = 4 \wedge a = 1$ for $1 < [E : K]$ and $a \in K^\times$.
- `FiniteField.binaryKloostermanSum_ne_zero_of_binaryDegree_ne_four_of_mem_proper_subfield`: nonvanishing of $\mathcal{K}_{|E|}(\iota_{K/E}(a))$ whenever $[E : \mathbb{F}_2] \neq 4$, $1 < [E : K]$, and $a \in K^\times$.
- `FiniteField.exists_ne_one_binaryKloostermanSum_eq_zero_of_binaryDegree_eq_two`, `FiniteField.exists_ne_one_binaryKloostermanSum_galoisField_two_two_eq_zero`: sharpness of $1 < [E : K]$ at $[E : K] = 1$ over any degree-$2$ characteristic-$2$ finite field (and concretely $\mathrm{GF}(2^2)$), where a nonzero element $a \neq 1$ satisfies $\mathcal{K}_4(a) = 0$.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lisoněk & Moisio 2011](https://doi.org/10.1007/s10623-010-9457-x), *On zeros of Kloosterman sums*


### Teichmüller Sum Decompositions and 2-Adic Divisibility in Characteristic Two

`PaperLib.NumberTheory.Kloosterman.TeichmullerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/TeichmullerSum.lean) · 11 public theorems · 0 definitions · 791 lines

Over a commutative ring $R$ of characteristic $2$, the ring of $2$-typical Witt vectors $W(R) = \mathrm{WittVector}\ 2\ R$ lifts characteristic-$2$ arithmetic to characteristic $0$ via the multiplicative Teichmüller representative $\tau : R \to W(R)$. While $\tau$ is multiplicative, its failure to be additive is governed by the Witt addition polynomials.

**Main declarations**

- `WittVector.two_pow_dvd_of_coeff_eq_zero`: over a finite field `F` of characteristic `2`, if `w.coeff k = 0` for all `k < n`, then `(2 : WittVector 2 F) ^ n ∣ w`.
- `WittVector.two_pow_dvd_intCast_iff`: over any nontrivial commutative ring `F` of characteristic `2`, `(2 : WittVector 2 F) ^ n ∣ (z : WittVector 2 F) ↔ (2 : ℤ) ^ n ∣ z`.
- `WittVector.add_teichmuller_coeff_zero`, `WittVector.add_teichmuller_coeff_one`, `WittVector.add_teichmuller_coeff_two`: explicit Witt components `0`, `1`, `2` of `X + WittVector.teichmuller 2 a` in characteristic `2`.
- `WittVector.four_mul_sub_four_mul_teichmuller_dvd_eight`, `WittVector.four_mul_sum_teichmuller_sub_four_mul_teichmuller_sum_dvd_eight`: modulo-$8$ congruences between `4 * w` and `4 * WittVector.teichmuller 2 (w.coeff 0)` and for finite sums.
- `WittVector.sum_teichmuller_coeffs`: Witt components `0`, `1`, `2` of `∑ i : Fin n, WittVector.teichmuller 2 (f i)` in characteristic `2`.
- `WittVector.teichmuller_sum_decomp_mod_eight`, `WittVector.teichmuller_sum_decomp_mod_four`: modulo-$8$ and modulo-$4$ decompositions of `WittVector.teichmuller 2 (∑ i : Fin n, f i)`.
- `WittVector.teichmuller_sum_ones_zmod_two_sharpness`: concrete sharpness verification over `ZMod 2` demonstrating that both the order-$2$ and order-$4$ Teichmüller correction terms are nonzero and essential.

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Charpin, Helleseth & Zinoviev 2007](https://doi.org/10.1016/j.jcta.2006.06.002), *The divisibility modulo 24 of Kloosterman sums on GF(2^m), m odd*; [Charpin, Helleseth & Zinoviev 2009](https://doi.org/10.1016/j.disc.2008.11.010), *Divisibility properties of classical binary Kloosterman sums*


### Carlitz's Kloosterman Polynomial Character and Exact Degree-Sum Collapse

`PaperLib.NumberTheory.Kloosterman.WeilBound.CarlitzChar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/WeilBound/CarlitzChar.lean) · 23 public theorems · 5 definitions · 469 lines

Flags: 1 formalization caveat

This module defines the multiplicative submonoid $\mathcal{M}^\times(R) \subseteq R[X]$ of monic polynomials with nonzero constant term, Carlitz's multiplicative polynomial character $\Lambda : \mathcal{M}^\times(F) \to S$ (extended by $0$ outside $\mathcal{M}^\times(F)$ and packaged as a `MonoidHom`), and the degree-$m$ polynomial character sums $S_m = \sum_{f \in \mathcal{M}^\times(F),\, \deg f = m} \Lambda(f)$ over a finite field $F$, establishing their exact collapse $S_0 = 1$, $S_1 = K(\psi; a, b)$, $S_2 = |F|$, and $S_m = 0$ for all $m \ge 3$, together with concrete `[Nontrivial]` witnesses over `ZMod 5`.

**Main declarations**

- `Polynomial.monicNonzeroConstSubmonoid`, `Polynomial.mem_monicNonzeroConstSubmonoid_iff`, `Polynomial.X_sub_C_mem_monicNonzeroConstSubmonoid_iff`, `Polynomial.exists_zmod_five_monicNonzeroConstSubmonoid_witness`: submonoid $\mathcal{M}^\times(R)$ and membership API.
- `Polynomial.carlitzKloostermanChar`, `Polynomial.carlitzKloostermanChar_def`, `Polynomial.carlitzKloostermanChar_mul`, `Polynomial.carlitzKloostermanCharHom`: Carlitz's multiplicative Kloosterman polynomial character $\Lambda$.
- `Polynomial.monicNonzeroConstDegreeFinset`, `Polynomial.carlitzDegreeSum`, `Polynomial.carlitzDegreeSum_zero`, `Polynomial.carlitzDegreeSum_one`, `Polynomial.carlitzDegreeSum_two`, `Polynomial.carlitzDegreeSum_of_three_le`, `Polynomial.exists_zmod_five_carlitzDegreeSum_witness`: exact degree-sum collapse and witnesses.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Carlitz 1969](https://doi.org/10.4064/aa-16-2-179-194), *Kloosterman sums and finite field extensions*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*


### Trace-Lift Decomposition, Newton's Recurrence, and Carlitz's Extension Identity

`PaperLib.NumberTheory.Kloosterman.WeilBound.ExtensionIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/WeilBound/ExtensionIdentity.lean) · 6 public theorems · 2 definitions · 754 lines

This module establishes the irreducible-polynomial trace-lift decomposition of finite-extension Kloosterman sums, Newton's convolution recurrence via formal Euler products and logarithmic differentiation in $\mathbb{C}[[X]]$, and Carlitz's extension identity $K_E(\psi \circ \mathrm{Tr}_{E/F}; a, b) = -(\alpha^n + \beta^n)$ over finite extensions $E/F$ of degree $n \ge 1$.

**Main declarations**

- `Polynomial.monicIrredNonzeroConstFinset`, `Polynomial.mem_monicIrredNonzeroConstFinset_iff`: finite set of monic irreducible polynomials over `F` with nonzero constant term and degree at most `N`.
- `AddChar.kloostermanSum_comp_trace_eq_sum`, `AddChar.kloostermanSum_comp_trace_eq_of_finrank_eq`: irreducible trace-lift decomposition and degree-only invariance.
- `Polynomial.newton_recurrence_carlitzDegreeSum`, `Polynomial.one_add_mul_X_add_mul_X_sq_eq_iff`, `AddChar.kloostermanSum_comp_trace_eq_neg_pow_add_pow`: Newton's recurrence, quadratic factorization equivalence, and Carlitz's extension identity.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*; [Carlitz 1969](https://doi.org/10.4064/aa-16-2-179-194), *Kloosterman sums and finite field extensions*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*


### Archimedean Riemann Hypothesis and Weil's Sharp Kloosterman Bound

`PaperLib.NumberTheory.Kloosterman.WeilBound.SharpBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/WeilBound/SharpBound.lean) · 5 public theorems · 0 definitions · 218 lines

This module combines Carlitz's extension identity (`PaperLib.NumberTheory.Kloosterman.WeilBound.ExtensionIdentity`) with Stepanov's even-extension estimate (`PaperLib.NumberTheory.Kloosterman.LaurentStepanov.EvenBound`) to establish the exact Frobenius-root modulus $|\alpha| = |\beta| = \sqrt{|F|}$, Weil's sharp $2\sqrt{|F|}$ bound over arbitrary finite fields, and the prime-modulus Weil bound $\|S(a, b; p)\| \le 2\sqrt{\gcd(\gcd(a, b), p)}\,\sqrt{p}$.

**Main declarations**

- `AddChar.exists_kloostermanSum_roots`, `AddChar.norm_eq_sqrt_card_of_kloostermanSum_roots`: existence and exact modulus $\sqrt{|F|}$ of the Frobenius inverse roots $\alpha, \beta$.
- `AddChar.norm_kloostermanSum_le_two_mul_sqrt_card`: Weil's bound $\|K(\psi; a, b)\| \le 2\sqrt{|F|}$ over finite fields.
- `Int.norm_kloostermanSum_prime_le_two_mul_sqrt_gcd`, `Int.norm_kloostermanSum_prime_le_of_not_dvd`: Weil's prime-modulus Kloosterman bounds.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Carlitz 1969](https://doi.org/10.4064/aa-16-2-179-194), *Kloosterman sums and finite field extensions*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*


### Weil's Sharp Bound for Multiplicatively Twisted Kloosterman Sums over Finite Fields

`PaperLib.NumberTheory.Kloosterman.WeilBound.TwistedBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Kloosterman/WeilBound/TwistedBound.lean) · 4 public theorems · 3 definitions · 987 lines

This module proves Weil's sharp bound $$ \|K(\psi, \chi; a, b)\| \le 2\sqrt{|F|} $$ for multiplicatively twisted Kloosterman sums over an arbitrary finite field $F$, for every nontrivial additive character $\psi : F \to \mathbb{C}^\times$ ($\psi \ne 1$), every multiplicative character $\chi : F \to \mathbb{C}$, and all parameters $(a, b) \neq (0, 0)$ in $F \times F$, under standard Lean axioms.

**Main declarations**

- `AddChar.norm_mulCharKloostermanSum_le_two_mul_sqrt_card`: Weil's $2\sqrt{|F|}$ bound for `AddChar.mulCharKloostermanSum`.
- `AddChar.witness_zmod_five_mulCharKloostermanSum_bound`: active non-degenerate witness over `ZMod 5` with nontrivial $\chi$, $\psi$, $a = 1$, $b \ne 0$, and $K(\psi, \chi; 1, b) \ne 0$.
- `AddChar.sharpness_mulCharKloostermanSum_zero_zero_zmod_eleven`: sharpness witness at $(a, b) = (0, 0)$ over `ZMod 11`, where $\|K(\psi_{11}, \mathbf{1}; 0, 0)\| = 10 > 2\sqrt{11}$.
- `AddChar.sharpness_mulCharKloostermanSum_one_left_zmod_eleven`: sharpness witness at $\psi = 1$ over `ZMod 11`, where $\|K(1, \mathbf{1}; 1, 1)\| = 10 > 2\sqrt{11}$.

**Sources**: [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*; [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Deligne 1977](https://doi.org/10.1007/bfb0091523), *Applications de la formule des traces aux sommes trigonométriques*


