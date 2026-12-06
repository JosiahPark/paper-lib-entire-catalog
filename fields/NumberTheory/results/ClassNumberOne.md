# Class Number One

Area `PaperLib.NumberTheory.ClassNumberOne` of DeepMind's PaperLib: 8 modules, 197 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CMJValues` | 21 | Numerical Certification of the Thirteen Rational CM `j`-Invariants |
| `GenusObstruction` | 40 | Genus-Theory Obstructions, Prime Discriminants, and Hilbert Class Fields |
| `OrderClassification` | 46 | Imaginary Quadratic Orders of Picard Number One, Reduced Forms, and Singular Moduli |
| `Rabinowitsch` | 49 | Rabinowitsch's Criterion and Prime-Generating Quadratic Polynomials |
| `RationalCM` | 12 | Rational CM Elliptic Curves and Classification of Rational CM $j$-Invariants |
| `RationalCMExt` | 6 | Rational Elliptic Curves with Geometric Complex Multiplication |
| `RealQuadraticGauss` | 13 | Gauss's Real Quadratic Class Number One Conjecture |
| `SingularModuliValues` | 10 | Exact Class-Number-One Singular Moduli and Linear Hilbert Class Polynomials |

### Numerical Certification of the Thirteen Rational CM `j`-Invariants

`PaperLib.NumberTheory.ClassNumberOne.CMJValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassNumberOne/CMJValues.lean) · 21 public theorems · 3 definitions · 911 lines

This module defines the finite set `WeierstrassCurve.cmJInvariantsRat` of the thirteen rational singular moduli of imaginary quadratic orders of Picard number one and certifies, under standard Lean axioms, the exact value of `TauCeti.ModularForm.j (principalRoot n hn)` at all thirteen discriminants `n ∈ TauCeti.heegnerOrderDiscriminants = {3, 4, 7, 8, 11, 12, 16, 19, 27, 28, 43, 67, 163}`.

**Main declarations**

- `WeierstrassCurve.cmJInvariantsRat`, `WeierstrassCurve.cmJInvariantsRat_def`, `WeierstrassCurve.mem_cmJInvariantsRat`, `WeierstrassCurve.card_cmJInvariantsRat`, `WeierstrassCurve.zero_mem_cmJInvariantsRat`, `WeierstrassCurve.ofNat_1728_mem_cmJInvariantsRat`.
- `TauCeti.BinaryQuadraticForm.j_principalRoot_seven`, `TauCeti.BinaryQuadraticForm.j_principalRoot_eight`, `TauCeti.BinaryQuadraticForm.j_principalRoot_eleven`, `TauCeti.BinaryQuadraticForm.j_principalRoot_twelve`, `TauCeti.BinaryQuadraticForm.j_principalRoot_sixteen`, `TauCeti.BinaryQuadraticForm.j_principalRoot_nineteen`, `TauCeti.BinaryQuadraticForm.j_principalRoot_twenty_seven`, `TauCeti.BinaryQuadraticForm.j_principalRoot_twenty_eight`, `TauCeti.BinaryQuadraticForm.j_principalRoot_forty_three`, `TauCeti.BinaryQuadraticForm.j_principalRoot_sixty_seven`, `TauCeti.BinaryQuadraticForm.j_principalRoot_one_hundred_sixty_three`.
- `TauCeti.BinaryQuadraticForm.j_principalRoot_mem_cmJInvariantsRat`, `TauCeti.BinaryQuadraticForm.exists_mem_heegnerOrderDiscriminants_j_principalRoot_eq`, `TauCeti.BinaryQuadraticForm.injective_j_principalRoot_heegnerOrderDiscriminants`, `TauCeti.BinaryQuadraticForm.image_j_principalRoot_heegnerOrderDiscriminants`, `TauCeti.BinaryQuadraticForm.bijective_j_principalRoot_heegnerOrderDiscriminants`.

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*; [Gross & Zagier 1985](https://doi.org/10.1515/crll.1985.355.191), *On singular moduli*; [Heegner 1952](https://doi.org/10.1007/bf01174749), *Diophantische Analysis und Modulfunktionen*


### Genus-Theory Obstructions, Prime Discriminants, and Hilbert Class Fields

`PaperLib.NumberTheory.ClassNumberOne.GenusObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassNumberOne/GenusObstruction.lean) · 40 public theorems · 0 definitions · 727 lines

This module establishes the genus-theoretic obstructions to class number one in imaginary quadratic fields and the global class-field-theoretic characterizations of class number one for arbitrary number fields:

1. **Vanishing $2$-rank, unique ramified prime, and prime-discriminant classification**: for any number field $F$ with $h_F = 1$, the elementary $2$-rank of $\mathrm{Cl}(\mathcal{O}_F)$ vanishes (`NumberField.twoRank_classGroup_eq_zero_of_classNumber_eq_one`). For an imaginary quadratic field $K$ with $h_K = 1$, Gauss's $2$-rank formula forces a unique ramified rational prime (`NumberField.ncard_ramifiedPrimes_eq_one_of_classNumber_eq_one`, `NumberField.existsUnique_mem_ramifiedPrimes_of_classNumber_eq_one`), making $\mathrm{disc}(K)$ a negative prime discriminant in $\{-4, -8\} \cup \{-p : p \text{ prime}, p \equiv 3 \pmod 4\}$ (`NumberField.isPrimeDiscriminant_discr_of_classNumber_eq_one`, `NumberField.discr_eq_neg_four_or_neg_eight_or_neg_prime_of_classNumber_eq_one`) and forcing the squarefree radicand $d < 0$ into $\{-1, -2\} \cup \{-p : p \text{ prime}, p \equiv 3 \pmod 4\}$.
2. **Congruence and composite-radicand obstructions**: for squarefree $d < -2$ with $d \not\equiv 1 \pmod 4$ (in particular $d = -p$ for a prime $p \equiv 1 \pmod 4$), $2$ divides $h_{\mathbb{Q}(\sqrt{d})}$ and $h_{\mathbb{Q}(\sqrt{d})} \ge 2$. More generally, if squarefree $d < 0$ has $k$ distinct prime divisors, then $2^{k - 1} \mid h_{\mathbb{Q}(\sqrt{d})}$, and $2^k \mid h_{\mathbb{Q}(\sqrt{d})}$ when $d \equiv 3 \pmod 4$.
3. **Dyadic congruence and inertness of $2$ beyond $d = -7$**: if squarefree $d < -7$ satisfies $h_{\mathbb{Q}(\sqrt{d})} = 1$, then $d \equiv 5 \pmod 8$ ($|d| \equiv 3 \pmod 8$ prime) and the rational prime $2$ is inert in $\mathbb{Q}(\sqrt{d})$.
4. **Hilbert class field triviality for arbitrary number fields**: for every number field $F$, $h_F = 1$, $[H_F : F] = 1$, $H_F = \bot$, $\mathrm{Subsingleton}\;\mathrm{Gal}(H_F/F)$, and complete splitting of every nonzero prime ideal of $\mathcal{O}_F$ in $H_F$ are equivalent (`TauCeti.ClassFieldTheory.tfae_classNumber_eq_one_hilbertClassField`).

**Main declarations**

- `NumberField.twoRank_classGroup_eq_zero_of_classNumber_eq_one`: vanishing $2$-rank of $\mathrm{Cl}(\mathcal{O}_F)$ for any number field $F$ of class number $1$.
- `NumberField.ncard_ramifiedPrimes_eq_one_of_classNumber_eq_one`, `NumberField.existsUnique_mem_ramifiedPrimes_of_classNumber_eq_one`: unique ramified rational prime in an imaginary quadratic field of class number $1$.
- `NumberField.isPrimeDiscriminant_discr_of_classNumber_eq_one`, `NumberField.discr_eq_neg_four_or_neg_eight_or_neg_prime_of_classNumber_eq_one`: prime discriminant classification of $\mathrm{disc}(K)$ when $h_K = 1$.
- `NumberField.radicand_eq_neg_one_or_neg_two_or_neg_prime_of_classNumber_eq_one`, `QuadraticAlgebra.eq_neg_one_or_neg_two_or_neg_prime_of_classNumber_eq_one`: squarefree radicand classification for $h_{\mathbb{Q}(\sqrt{d})} = 1$.
- `QuadraticAlgebra.two_dvd_classNumber_of_lt_neg_two_of_mod_four_ne_one`, `QuadraticAlgebra.two_dvd_classNumber_neg_prime_of_mod_four_eq_one`: $2 \mid h_{\mathbb{Q}(\sqrt{d})}$ for $d < -2$ with $d \not\equiv 1 \pmod 4$ and for $d = -p$ with $p \equiv 1 \pmod 4$.
- `QuadraticAlgebra.two_pow_card_primeFactors_sub_one_dvd_classNumber`, `QuadraticAlgebra.two_pow_card_primeFactors_dvd_classNumber_of_mod_four_eq_three`: $2$-power divisibility of $h_{\mathbb{Q}(\sqrt{d})}$ from prime factors of $|d|$.
- `QuadraticAlgebra.mod_eight_eq_five_of_lt_neg_seven_of_classNumber_eq_one`, `QuadraticAlgebra.isMaximal_span_two_of_lt_neg_seven_of_classNumber_eq_one`, `QuadraticAlgebra.ncard_primesOver_two_eq_one_of_lt_neg_seven_of_classNumber_eq_one`: dyadic congruence $d \equiv 5 \pmod 8$ and inertness of $2$ for $d < -7$ with class number $1$.
- `TauCeti.ClassFieldTheory.tfae_classNumber_eq_one_hilbertClassField`: five-way equivalence characterizing $h_F = 1$ via the Hilbert class field $H_F$ of an arbitrary number field $F$.

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Gauss 1986](https://doi.org/10.1007/978-1-4939-7560-0), *Disquisitiones Arithmeticae*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*; [Baker 1966](https://doi.org/10.1112/s0025579300003971), *Linear forms in the logarithms of algebraic numbers*


### Imaginary Quadratic Orders of Picard Number One, Reduced Forms, and Singular Moduli

`PaperLib.NumberTheory.ClassNumberOne.OrderClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassNumberOne/OrderClassification.lean) · 46 public theorems · 3 definitions · 712 lines

This module formalizes the form-theoretic, ring-class-field, Hilbert-class-polynomial, and conductor-index characterizations of imaginary quadratic orders of Picard number one, together with the thirteen imaginary quadratic order discriminants of Picard number one and the Heegner–Stark end-to-end singular-modulus bridge for integer fourth-power $\gamma_2$-cubics:

1. **Reducedness of the principal form (`\label{lem:principal-form-reduced}`)**: for every positive integer $\Delta \in \mathbb{N}$ satisfying $(-\Delta) \equiv 0 \text{ or } 1 \pmod 4$, one has $\Delta \ge 3$, the principal form `BinaryQuadraticForm.principalForm (-\Delta)` is reduced and belongs to `primitiveReducedForms \Delta`, `#(primitiveReducedForms \Delta) \ge 1`, and `#(primitiveReducedForms \Delta) = 1` holds if and only if `primitiveReducedForms \Delta = {BinaryQuadraticForm.principalForm (-\Delta)}`.
2. **Equivalent characterizations of Picard number one (`\label{thm:order-picard-one-tfae}`)**: defines the upper-half-plane root `BinaryQuadraticForm.principalRoot` of the principal form of discriminant $-\Delta$, proves unconditional reality `(ModularForm.j (principalRoot \Delta h\Delta)).im = 0`, and establishes the seven-way equivalence (`BinaryQuadraticForm.tfae_card_pic_eq_one`) between `Nat.card (Pic (QuadraticOrder.numberFieldOrder (-\Delta) h\Delta)) = 1`, `#(primitiveReducedForms \Delta) = 1`, `primitiveReducedForms \Delta = {principalForm (-\Delta)}`, `Module.finrank (QuadraticAlgebra \mathbb{Q} (-\Delta) 0) (ringClassField ...) = 1`, `ringClassField (QuadraticOrder.numberFieldOrder (-\Delta) h\Delta) = \bot`, `(hilbertClassPolynomial \Delta).degree = 1`, and `hilbertClassPolynomial \Delta = X - C (ModularForm.j (principalRoot \Delta h\Delta))`.
3. **The thirteen order discriminants of Picard number one (`\label{def:heegner-order-discriminants}`, `\label{thm:thirteen-order-discriminants}`)**: defines `TauCeti.heegnerOrderDiscriminants` ($13$ elements) and `TauCeti.nonFundamentalOrderDiscriminants` ($\{12, 16, 27, 28\}$), proves their disjoint-union decomposition with `TauCeti.heegnerDiscriminants`, conductor-square factorizations, soundness of Picard number one across all $13$ discriminants (plus explicit class-number-two negative witnesses at $\Delta = 15, 20$), conductor classification for `intAddMulOrder K f` in quadratic fields with `n \in heegnerDiscriminants` ($f \in \{1, 2, 3\}$), unconditional small-discriminant completeness for $0 < \Delta < 51$, and conditional global order classification from field completeness.
4. **Heegner–Stark end-to-end bridge (`\label{prop:heegner-stark-bridge}`)**: connects integer cubics whose fourth-power Tschirnhaus transform equals $X^3 - \gamma_2(\tau_n) X - 16$ at the principal root $\tau_n$ ($n \ge 3$, $(-n) \equiv 1 \pmod 4$) to the unique singular value $v \in \{0, -32, -96, -960, -5280, -640320\}$, the six-pair correspondence $(n, v)$, class number one of $\mathbb{Q}(\sqrt{-n})$, the Euler–Rabinowitsch prime-generating property, and the linear Hilbert class polynomial $H_{-n}(X) = X - v^3$.

**Main declarations**

- `TauCeti.three_le_of_neg_emod_four_eq_zero_or_one`, `TauCeti.isReducedForm_principalForm_neg`, `TauCeti.principalForm_neg_mem_primitiveReducedForms`, `TauCeti.primitiveReducedForms_nonempty`, `TauCeti.one_le_card_primitiveReducedForms`, `TauCeti.card_primitiveReducedForms_eq_one_iff_eq_singleton_principalForm`.
- `TauCeti.BinaryQuadraticForm.principalRoot`, `TauCeti.BinaryQuadraticForm.im_j_principalRoot`, `TauCeti.BinaryQuadraticForm.tfae_card_pic_eq_one`, `TauCeti.BinaryQuadraticForm.card_pic_eq_one_iff_eq_singleton_principalForm`, `TauCeti.BinaryQuadraticForm.card_pic_eq_one_iff_ringClassField_eq_bot`, `TauCeti.BinaryQuadraticForm.card_pic_eq_one_iff_degree_hilbertClassPolynomial_eq_one`, `TauCeti.BinaryQuadraticForm.card_pic_eq_one_iff_hilbertClassPolynomial_eq_X_sub_C`.
- `TauCeti.heegnerOrderDiscriminants`, `TauCeti.nonFundamentalOrderDiscriminants`, `TauCeti.disjoint_heegnerDiscriminants_nonFundamentalOrderDiscriminants`, `TauCeti.heegnerDiscriminants_union_nonFundamentalOrderDiscriminants`, `TauCeti.heegnerOrderDiscriminants_sdiff_heegnerDiscriminants`, `TauCeti.isFundamentalDiscr_neg_iff_of_mem_heegnerOrderDiscriminants`, `TauCeti.exists_conductor_sq_mul_of_mem_nonFundamentalOrderDiscriminants`, `TauCeti.card_primitiveReducedForms_eq_one_of_mem_heegnerOrderDiscriminants`, `primitiveReducedForms_eq_singleton_principalForm_of_mem_heegnerOrderDiscriminants`, `TauCeti.card_pic_eq_one_of_mem_heegnerOrderDiscriminants`, `TauCeti.card_pic_eq_one_iff_mem_heegnerOrderDiscriminants_of_lt_fifty_one`, `card_pic_intAddMulOrder_eq_one_iff_mem_heegnerOrderDiscriminants`, `mem_conductor_set_of_card_pic_intAddMulOrder_eq_one`, `card_pic_intAddMulOrder_eq_one_iff_of_classNumber_eq_one_imp`.
- `existsUnique_gammaTwo_principalRoot_of_tschirnhausPolynomial_X_pow_four_eq`, `heegner_stark_bridge_of_tschirnhausPolynomial_X_pow_four_eq`.

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*; [Baker 1966](https://doi.org/10.1112/s0025579300003971), *Linear forms in the logarithms of algebraic numbers*; [Heegner 1952](https://doi.org/10.1007/bf01174749), *Diophantische Analysis und Modulfunktionen*


### Rabinowitsch's Criterion and Prime-Generating Quadratic Polynomials

`PaperLib.NumberTheory.ClassNumberOne.Rabinowitsch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassNumberOne/Rabinowitsch.lean) · 49 public theorems · 2 definitions · 714 lines

Flags: 1 formalization caveat

This module establishes the full bidirectional Rabinowitsch class-number-one criterion for imaginary quadratic fields of radicand $d \equiv 1 \pmod{4}$ and the resulting prime-generating characterization of the odd Heegner radicands:

1. **Rabinowitsch threshold and prime-generating predicate**: `Zsqrtd.rabinowitschBound` ($B(d) = \max(0, \lfloor(1 - d)/4\rfloor - 1)$) and `Zsqrtd.IsRabinowitschPrimeGenerating`, with decidability (`Zsqrtd.instDecidablePredIsRabinowitschPrimeGenerating`), interval equivalences, concrete evaluations at $-3, -7, -11, -19, -43, -67, -163$, and non-vacuity and non-tautology witnesses on $\mathbb{Z}$.
2. **Monotonicity, endpoint square identity, and small-prime modular obstruction**: strict monotonicity of `Zsqrtd.eulerRabinowitschPoly` on $[0, \infty)$, sharp lower and upper bounds on $[0, (1 - d)/4 - 2]$, the composite square value $e_d((1 - d)/4 - 1) = e_d(-(1 - d)/4) = ((1 - d)/4)^2$, equivalence with primality on the symmetric interval $[1 - (1 - d)/4, (1 - d)/4 - 2]$, and absence of modular roots of $X^2 - X + (1 - d)/4$ modulo any prime $p < (1 - d)/4$.
3. **Rabinowitsch's class-number-one theorem (both directions)**: using Minkowski's bound $\frac{2}{\pi}\sqrt{\lvert d \rvert} < \frac{1 - d}{4}$ for $d \le -7$ together with the Kummer–Dedekind classification of prime ideals above $p < (1 - d)/4$, we prove that inertness of all primes below $(1 - d)/4$ forces $\mathcal{O}_K$ to be a principal ideal domain, yielding the full equivalence `QuadraticAlgebra.tfae_classNumber_eq_one_rabinowitsch`, `QuadraticAlgebra.classNumber_eq_one_iff_isRabinowitschPrimeGenerating`, and the model-agnostic `NumberField.classNumber_eq_one_iff_isRabinowitschPrimeGenerating` for any imaginary quadratic field of discriminant $d \equiv 1 \pmod{4}$.
4. **Prime-generating characterization of the odd Heegner radicands**: verification of `Zsqrtd.IsRabinowitschPrimeGenerating` across `TauCeti.heegnerNumbers` with $-d \equiv 1 \pmod{4}$, Euler's polynomial $k^2 + k + 41$ on $[-40, 39]$ (and compositeness at $k = 40$), and the complete classification `Zsqrtd.isRabinowitschPrimeGenerating_iff_mem_of_gt_neg_fifty_one` identifying $\{-3, -7, -11, -19, -43\}$ among squarefree $d \in (-51, 0)$ with $d \equiv 1 \pmod{4}$.

**Main declarations**

- `Zsqrtd.rabinowitschBound`, `Zsqrtd.coe_rabinowitschBound_of_le_neg_three`, `Zsqrtd.rabinowitschBound_eq_zero_iff`, `Zsqrtd.rabinowitschBound_pos_iff`.
- `Zsqrtd.IsRabinowitschPrimeGenerating`, `Zsqrtd.instDecidablePredIsRabinowitschPrimeGenerating`, `Zsqrtd.isRabinowitschPrimeGenerating_iff_forall_int_le`, `Zsqrtd.isRabinowitschPrimeGenerating_iff_forall_symm`.
- `Zsqrtd.eulerRabinowitschPoly_lt_eulerRabinowitschPoly_of_lt`, `Zsqrtd.strictMonoOn_eulerRabinowitschPoly`, `Zsqrtd.ediv_four_le_eulerRabinowitschPoly`, `Zsqrtd.eulerRabinowitschPoly_le_sq_sub`, `Zsqrtd.eulerRabinowitschPoly_lt_sq`, `Zsqrtd.eulerRabinowitschPoly_sub_one_eq_sq`, `Zsqrtd.eulerRabinowitschPoly_neg_eq_sq`, `Zsqrtd.not_prime_eulerRabinowitschPoly_sub_one`, `Zsqrtd.not_dvd_sq_sub_add_ediv_four_of_isRabinowitschPrimeGenerating`, `Zsqrtd.not_dvd_sq_sub_sub_ediv_four_of_isRabinowitschPrimeGenerating`.
- `QuadraticAlgebra.isPrincipalIdealRing_of_isMaximal_span_natCast_of_lt`, `QuadraticAlgebra.classNumber_eq_one_of_isMaximal_span_natCast_of_lt`, `QuadraticAlgebra.isMaximal_span_natCast_of_isRabinowitschPrimeGenerating`, `QuadraticAlgebra.tfae_classNumber_eq_one_rabinowitsch`, `QuadraticAlgebra.classNumber_eq_one_iff_isRabinowitschPrimeGenerating`, `QuadraticAlgebra.classNumber_eq_one_iff_forall_prime_lt_isMaximal`, `NumberField.classNumber_eq_one_iff_isRabinowitschPrimeGenerating`.
- `Zsqrtd.isRabinowitschPrimeGenerating_neg_of_mem_heegnerNumbers`, `Zsqrtd.prime_sq_add_add_forty_one`, `Zsqrtd.not_prime_forty_sq_add_forty_add_forty_one`, `Zsqrtd.isRabinowitschPrimeGenerating_iff_mem_of_gt_neg_fifty_one`.

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Rabinowitsch 1913](https://doi.org/10.1515/crll.1913.142.153), *Eindeutigkeit der Zerlegung in Primzahlfaktoren in quadratischen Zahlkörpern*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*


### Rational CM Elliptic Curves and Classification of Rational CM $j$-Invariants

`PaperLib.NumberTheory.ClassNumberOne.RationalCM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassNumberOne/RationalCM.lean) · 12 public theorems · 2 definitions · 800 lines

Flags: 3 results depend on megatheorems

This module establishes the bidirectional algebraic-analytic bridge for geometric complex multiplication of elliptic curves over $\mathbb{Q}$ under standard Lean axioms, and derives from the Baker–Heegner–Stark completeness pillar the complete classification of rational CM $j$-invariants:

1. **Algebraic-analytic CM bridge and sharpness witnesses (`\label{prop:rational-cm-zfc-bridge}`)**:
- geometric isogeny and $j$-invariant invariance of `WeierstrassCurve.HasGeometricCM` over any field;
- unconditional necessity over $\mathbb{Q}$ (`exists_primitiveReducedForms_eq_one_of_hasGeometricCM` and `den_j_eq_one_of_hasGeometricCM`): every elliptic curve $E / \mathbb{Q}$ with geometric CM has $j(E) = j(\tau_{-\Delta}) \in \mathbb{Z}$ for some quadratic discriminant $-\Delta$ of Picard number one;
- unconditional sufficiency (`hasGeometricCM_of_j_mem_rationalCMJInvariants`): every elliptic curve $E / \mathbb{Q}$ with $j(E) \in \mathrm{rationalCMJInvariants}$ has geometric CM, via CM number-field descent for the $9$ fundamental discriminants and explicit rational $2$- and $3$-isogenies for the $4$ non-fundamental discriminants $\{12, 16, 27, 28\}$;
- concrete witnesses ($y^2 = x^3 + x$), a rational non-CM witness ($y^2 = x^3 - x + 1$, $j = -6912 / 23$), and a quadratic number-field sharpness witness at $\Delta = 15$ ($h(-15) = 2$) exhibiting a CM curve whose $j$-invariant is irrational.
2. **Complete classification of rational CM $j$-invariants (`\label{thm:rational-cm-j-invariants-iff}`)**: `@[megatheorem_corollary]` equivalence `E.HasGeometricCM ↔ E.j ∈ WeierstrassCurve.rationalCMJInvariants` for every elliptic curve $E / \mathbb{Q}$ (depending on `PaperLib.NumberTheory.ClassGroup.effective_imagQuad_classNumber_bounds.1`), together with exact set identification and cardinality $13$.

**Main declarations**

- `WeierstrassCurve.HasGeometricCM.of_geometric_isogeny`, `WeierstrassCurve.HasGeometricCM.of_isogeny`, `WeierstrassCurve.hasGeometricCM_iff_of_j_eq`, `WeierstrassCurve.exists_primitiveReducedForms_eq_one_of_hasGeometricCM`, `WeierstrassCurve.den_j_eq_one_of_hasGeometricCM`, `WeierstrassCurve.hasGeometricCM_of_j_mem_rationalCMJInvariants`, `WeierstrassCurve.hasGeometricCM_shortCurve_one_zero_rat`, `WeierstrassCurve.not_hasGeometricCM_shortCurve_neg_one_one_rat`, `WeierstrassCurve.exists_numberField_hasGeometricCM_j_notMem_rat`.
- `WeierstrassCurve.hasGeometricCM_rat_iff`, `WeierstrassCurve.setOf_hasGeometricCM_j_rat`, `WeierstrassCurve.ncard_setOf_hasGeometricCM_j_rat`.

**Sources**: [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*; [Baker 1966](https://doi.org/10.1112/s0025579300003971), *Linear forms in the logarithms of algebraic numbers*; [Gross & Zagier 1985](https://doi.org/10.1515/crll.1985.355.191), *On singular moduli*


### Rational Elliptic Curves with Geometric Complex Multiplication

`PaperLib.NumberTheory.ClassNumberOne.RationalCMExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassNumberOne/RationalCMExt.lean) · 6 public theorems · 1 definitions · 1,469 lines

Flags: 1 result depend on megatheorems

This module bridges geometric complex multiplication (`WeierstrassCurve.HasGeometricCM`) for elliptic curves over `ℚ` to the thirteen imaginary quadratic orders of Picard number one and the thirteen rational CM `j`-invariants `WeierstrassCurve.cmJInvariantsRat`:

1. **Invariance under `j`-equality (standard Lean axioms)**: over any field `F`, two elliptic curves with equal `j`-invariants simultaneously have or lack geometric complex multiplication (`WeierstrassCurve.hasGeometricCM_iff_of_j_eq`).
2. **Characterization via Picard number one (standard Lean axioms)**: an elliptic curve `W` over `ℚ` satisfies `W.HasGeometricCM` if and only if `(W.j : ℂ) = j(principalRoot n hn)` for some `-n < 0` with `#(TauCeti.primitiveReducedForms n) = 1` (`WeierstrassCurve.hasGeometricCM_iff_exists_pic_eq_one`). In particular, `W.j ∈ ℤ` (`WeierstrassCurve.exists_intCast_j_of_hasGeometricCM`), and every `W` with `W.j ∈ WeierstrassCurve.cmJInvariantsRat` has geometric complex multiplication (`WeierstrassCurve.hasGeometricCM_of_j_mem_cmJInvariantsRat`).
3. **Complete 13-value classification (`@[megatheorem_corollary]`)**: combining the unmarked Picard-number-one equivalence with `PaperLib.NumberTheory.ClassGroup.classNumberBounds_corollaries` yields `WeierstrassCurve.hasGeometricCM_iff_j_mem_cmJInvariantsRat` for elliptic curves over `ℚ`.

**Main declarations**

- `WeierstrassCurve.hasGeometricCM_iff_of_j_eq`, `WeierstrassCurve.hasGeometricCM_iff_exists_pic_eq_one`, `WeierstrassCurve.exists_intCast_j_of_hasGeometricCM`, `WeierstrassCurve.not_hasGeometricCM_of_j_eq_one_half`, `WeierstrassCurve.hasGeometricCM_of_j_mem_cmJInvariantsRat`, `WeierstrassCurve.hasGeometricCM_shortCurve_j_neg_heegner`, `WeierstrassCurve.hasGeometricCM_iff_j_mem_cmJInvariantsRat`.

**Sources**: [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*; [Gross & Zagier 1985](https://doi.org/10.1515/crll.1985.355.191), *On singular moduli*


### Gauss's Real Quadratic Class Number One Conjecture

`PaperLib.NumberTheory.ClassNumberOne.RealQuadraticGauss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassNumberOne/RealQuadraticGauss.lean) · 13 public theorems · 2 definitions · 363 lines

Flags: states conjecture(s)

This module formalizes Gauss's 1801 open conjecture that infinitely many real quadratic number fields have class number `1`, together with the canonical squarefree radicand classification of real quadratic fields and unconditional positive and negative witnesses:

1. **Real quadratic radicand classification**: any positive integer `d ≥ 2` that is `Squarefree` satisfies `¬ IsSquare (d : ℤ)` (`NumberField.not_isSquare_intCast_of_two_le_of_squarefree`), and every real quadratic number field `K` (`[K : ℚ] = 2` with `0 < NumberField.discr K`, or equivalently `[IsTotallyReal K]`) is `ℚ`-isomorphic to `QuadraticAlgebra ℚ (d : ℚ) 0` for a unique squarefree natural number `d ≥ 2` (`NumberField.existsUnique_pos_squarefree_algEquiv_of_zero_lt_discr`, `NumberField.existsUnique_pos_squarefree_algEquiv_of_isTotallyReal`).
2. **Real quadratic class-number-one radicands and Gauss's conjecture**: defines the predicate `NumberField.IsRealQuadraticClassNumberOneRadicand` on `d : ℕ` (`2 ≤ d ∧ Squarefree d` and `NumberField.classNumber (QuadraticAlgebra ℚ (d : ℚ) 0) = 1`) and Gauss's 1801 conjecture `NumberField.GaussRealQuadraticClassNumberOneConjecture` as infinitude of this set, along with cofinality characterizations in terms of both the radicand `d` and the field discriminant `NumberField.discr (QuadraticAlgebra ℚ (d : ℚ) 0)`.
3. **Unconditional concrete witnesses and non-tautology checks**: certifies class number `1` at `d = 2` (`discr = 8`) and `d = 5` (`discr = 5`) via Minkowski bounds, while refuting the predicate at `d = 1` (split algebra), `d = 4` (non-squarefree), and the genuine squarefree real quadratic field `d = 10` (`h(ℚ(√10)) > 1` via the non-principal ideal `(2, √10)`).

**Main declarations**

- `NumberField.not_isSquare_intCast_of_two_le_of_squarefree`: every squarefree natural number `d ≥ 2` is nonsquare over `ℤ`.
- `NumberField.existsUnique_pos_squarefree_algEquiv_of_isTotallyReal`, `NumberField.existsUnique_pos_squarefree_algEquiv_of_zero_lt_discr`: unique classification of real quadratic number fields by squarefree `d ≥ 2`.
- `NumberField.IsRealQuadraticClassNumberOneRadicand`, `NumberField.isRealQuadraticClassNumberOneRadicand_def`, `NumberField.isRealQuadraticClassNumberOneRadicand_iff`: class-number-one radicand predicate.
- `NumberField.GaussRealQuadraticClassNumberOneConjecture`, `NumberField.gaussRealQuadraticClassNumberOneConjecture_def`, `NumberField.gaussRealQuadraticClassNumberOneConjecture_iff_forall_le`, `NumberField.gaussRealQuadraticClassNumberOneConjecture_iff_forall_discr_le`: Gauss's 1801 real quadratic class number one conjecture and cofinality equivalences.
- `NumberField.isRealQuadraticClassNumberOneRadicand_two`, `NumberField.isRealQuadraticClassNumberOneRadicand_five`, `NumberField.not_isRealQuadraticClassNumberOneRadicand_one`, `NumberField.not_isRealQuadraticClassNumberOneRadicand_four`, `NumberField.not_isRealQuadraticClassNumberOneRadicand_ten`: positive and negative witnesses.

**Literature-linked results**

- *conjecture, exact match* — Gauss's real quadratic class-number-one conjecture asserting the existence of infinitely many squarefree integers d >= 2 for which Q(sqrt(d)) has class number 1. (1 declaration; Cohen & Lenstra 1984; Sarnak 1982)

**Sources**: [Gauss 1986](https://doi.org/10.1007/978-1-4939-7560-0), *Disquisitiones Arithmeticae*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen & Lenstra 1984](https://doi.org/10.1007/bfb0099440), *Heuristics on class groups of number fields*; [Sarnak 1982](https://doi.org/10.1016/0022-314x(82)90028-2), *Class numbers of indefinite binary quadratic forms*


### Exact Class-Number-One Singular Moduli and Linear Hilbert Class Polynomials

`PaperLib.NumberTheory.ClassNumberOne.SingularModuliValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassNumberOne/SingularModuliValues.lean) · 10 public theorems · 2 definitions · 692 lines

Flags: 1 formalization caveat

This module evaluates under standard Lean axioms the thirteen singular moduli $j(\tau_{-\Delta})$ attached to the imaginary quadratic orders of Picard number one ($\Delta \in \mathrm{heegnerOrderDiscriminants}$), together with their linear Hilbert class polynomials:

1. **Exact singular-modulus table and finite set (`\label{def:smv-rational-cm-j-invariants}`)**: defines `WeierstrassCurve.heegnerOrderJValue : ℕ → ℤ` mapping `{3, 4, 7, 8, 11, 12, 16, 19, 27, 28, 43, 67, 163}` to their classical singular moduli and `WeierstrassCurve.rationalCMJInvariants : Finset ℚ` of cardinality $13$, proving injectivity on `heegnerOrderDiscriminants` and exact image equality.
2. **Exact evaluation of the 13 class-number-one singular moduli (`\label{thm:smv-exact-class-number-one-singular-moduli}`)**: combines rational integrality of degree-one singular moduli (`complexMultiplication_ringClassField_corollaries`) with Weber's level-two Siegel cubic `(g_{(0, 1/2)}(\tau)^{12} + 16)^3 = j(\tau)\,g_{(0, 1/2)}(\tau)^{12}` and certified enclosures of $e^{\pi\sqrt{\Delta}}$ to prove unconditionally `j (principalRoot Δ hΔ) = heegnerOrderJValue Δ` and `hilbertClassPolynomial Δ = X - C (heegnerOrderJValue Δ)` for every `Δ ∈ heegnerOrderDiscriminants`.

**Main declarations**

- `WeierstrassCurve.heegnerOrderJValue`, `WeierstrassCurve.heegnerOrderJValue_def`, `WeierstrassCurve.heegnerOrderJValue_of_notMem`, `WeierstrassCurve.injOn_heegnerOrderJValue`, `WeierstrassCurve.rationalCMJInvariants`, `WeierstrassCurve.rationalCMJInvariants_def`, `WeierstrassCurve.mem_rationalCMJInvariants_iff`, `WeierstrassCurve.card_rationalCMJInvariants`, `WeierstrassCurve.image_heegnerOrderJValue`.
- `WeierstrassCurve.j_principalRoot_of_mem_heegnerOrderDiscriminants`, `WeierstrassCurve.hilbertClassPolynomial_of_mem_heegnerOrderDiscriminants`, `WeierstrassCurve.singularModulus_of_mem_heegnerOrderDiscriminants`.

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Gross & Zagier 1985](https://doi.org/10.1515/crll.1985.355.191), *On singular moduli*; [Heegner 1952](https://doi.org/10.1007/bf01174749), *Diophantische Analysis und Modulfunktionen*; [Stark 1967](https://doi.org/10.1307/mmj/1028999653), *A complete determination of the complex quadratic fields of class-number one*


