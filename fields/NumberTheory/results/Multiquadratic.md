# Multiquadratic

Area `PaperLib.NumberTheory.Multiquadratic` of DeepMind's PaperLib: 15 modules, 308 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompositumDiscriminant` | 12 | Subfield-Product Discriminant Formula and Biquadratic Specializations |
| `DedekindZeta/DirichletConvolution` | 2 | Dirichlet Convolution Identities for Multiquadratic Dedekind Zeta Coefficients |
| `DedekindZeta/Factorization` | 18 | Analytic, Meromorphic, and Residue Factorizations of Multiquadratic Dedekind Zeta Functions |
| `DedekindZeta/LocalCounts` | 28 | Quadratic Subfield Characters and Local Decomposition Counts in Multiquadratic Fields |
| `IntegralBasis/Defs` | 17 | Subfield-Integer Lattices and $2$-Power Conductor Containment in Multiquadratic Fields |
| `IntegralBasis/ExplicitBasis` | 15 | Explicit $\mathbb{Z}$-Bases and Trace-Pairing Discriminants of Subfield-Integer Lattices |
| `IntegralBasis/IndexFormula` | 17 | Universal Index Formula, Biquadratic Dichotomy, and Shared-Ramification Witness |
| `KurodaFormula/Basic` | 18 | Kuroda's Multiquadratic Class Number Formulas and Herglotz's Biquadratic Specializations |
| `KurodaFormula/ComplexExamples` | 22 | Worked Imaginary and CM Biquadratic Evaluations of Kuroda's and Herglotz's Formulas |
| `KurodaFormula/RealExamples` | 17 | Worked Totally Real Biquadratic Evaluations of Kuroda's and Herglotz's Formulas |
| `Monogenicity` | 56 | Common Index Divisors and Monogenicity of Multiquadratic Number Fields |
| `Signature` | 49 | Quadratic Subfields, Character Bijection, and Archimedean Signatures of Multiquadratic Fields |
| `UnitIndex/Biquadratic` | 6 | Kubota's Sharp Biquadratic Unit-Index Bounds and Witnesses |
| `UnitIndex/Defs` | 23 | Brauer–Kuroda Identities and the Herglotz–Kuroda Subfield Unit Subgroup |
| `UnitIndex/Regulator` | 8 | Finiteness, Universal $2$-Power Divisibility, and Walsh–Hadamard Regulator Identities |

### Subfield-Product Discriminant Formula and Biquadratic Specializations

`PaperLib.NumberTheory.Multiquadratic.CompositumDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/CompositumDiscriminant.lean) · 12 public theorems · 0 definitions · 681 lines

For a finite Galois extension $K / \mathbb{Q}$ whose Galois group has exponent dividing $2$, this module establishes the unsigned and signed subfield-product discriminant formulas $ \lvert \mathrm{discr}(K) \rvert = \prod_{F \in \mathrm{quadraticSubfields}(\mathbb{Q}, K)} \lvert \mathrm{discr}(F) \rvert, \qquad \mathrm{discr}(K) = \prod_{F \in \mathrm{quadraticSubfields}(\mathbb{Q}, K)} \mathrm{discr}(F), $ by combining the global Artin conductor--discriminant product over complex characters of $\mathrm{Gal}(K / \mathbb{Q})$ with the character--subfield bijection of `PaperLib.NumberTheory.Multiquadratic.Signature` and the archimedean sign parity of real and imaginary quadratic subfields. We then deduce the radical subset-product discriminant formula, the biquadratic three-factor formula $\mathrm{discr}(\mathbb{Q}(x, y)) = \mathrm{discr}(\mathbb{Q}(x)) \mathrm{discr}(\mathbb{Q}(y)) \mathrm{discr}(\mathbb{Q}(x y))$, and the worked shared-ramification discriminants $\mathrm{discr}(\mathbb{Q}(i, \sqrt{2})) = 256$ and $\mathrm{discr}(\mathbb{Q}(\sqrt{2}, \sqrt{3})) = 2304$.

**Main declarations**

- `TauCeti.Multiquadratic.absNorm_conductor_finitePart_of_finrank_eq_two`: for any quadratic number field $F / \mathbb{Q}$, the norm of the finite part of `abelianConductor ℚ F` equals $\lvert \mathrm{discr}(F) \rvert$.
- `TauCeti.Multiquadratic.natAbs_discr_eq_prod_quadraticSubfields`, `TauCeti.Multiquadratic.discr_eq_prod_quadraticSubfields`: unsigned and signed subfield-product discriminant formulas across all degrees $[K : \mathbb{Q}] = 2^n$ ($n \ge 0$).
- `TauCeti.Multiquadratic.numberField_adjoin_of_sq_eq`, `TauCeti.Multiquadratic.discr_adjoin_sq_eq`, `TauCeti.Multiquadratic.discr_adjoin_range_eq_prod_nonempty_finset`, `TauCeti.Multiquadratic.discr_biquadratic_eq_mul`: radical-presentation and biquadratic discriminant specializations.
- `TauCeti.Multiquadratic.discr_adjoin_I_sqrt_two`, `TauCeti.Multiquadratic.finiteDimensional_adjoin_sqrt_two_three`, `TauCeti.Multiquadratic.discr_adjoin_sqrt_two_three`, `TauCeti.Multiquadratic.exists_biquadratic_shared_ramification_witness`, `TauCeti.Multiquadratic.exists_totallyReal_biquadratic_witness`: worked shared-ramification discriminants ($256$ and $2304$) and active `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the conductor-discriminant product formula expressing the discriminant of any multiquadratic number field as the product of the discriminants of its quadratic subfields. (5 declarations; Washington 1997; Narkiewicz 2004; Hasse 1952)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Hasse 1952](https://doi.org/10.1515/9783112471388), *Über die Klassenzahl abelscher Zahlkörper*


### Dirichlet Convolution Identities for Multiquadratic Dedekind Zeta Coefficients

`PaperLib.NumberTheory.Multiquadratic.DedekindZeta.DirichletConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/DedekindZeta/DirichletConvolution.lean) · 2 public theorems · 0 definitions · 340 lines

For an arbitrary finite Galois number field $K / \mathbb{Q}$ whose Galois group $\mathrm{Gal}(K / \mathbb{Q})$ has exponent dividing $2$, this module establishes the exact multiplicative Dirichlet convolution factorization of the ideal-counting arithmetic function `TauCeti.normCoeff K 1` in `ArithmeticFunction ℂ` across all rational primes (including $p = 2$ and all ramified primes): `normCoeff K 1 = ζ * ∏ F, toArithmeticFunction (quadFieldChar F.2 ·)` and the subfield convolution relation `normCoeff K 1 * ζ ^ (#Φ) = ζ * ∏ F, normCoeff F.1 1`.

**Main declarations**

- `TauCeti.Multiquadratic.normCoeff_one_eq_zeta_mul_prod_quadFieldChar`: exact Dirichlet convolution factorization of `normCoeff K 1` into `ζ` and the quadratic subfield characters.
- `TauCeti.Multiquadratic.normCoeff_one_mul_zeta_pow_eq_zeta_mul_prod`: subfield Dirichlet convolution identity relating `normCoeff K 1` to `∏ F, normCoeff F.1 1`.

**Literature-linked results**

- *theorem, close match* — Expresses the ideal-norm arithmetic function of a multiquadratic number field as the Dirichlet convolution of the constant function 1 with all nontrivial quadratic subfield characters. (2 declarations; Washington 1997; Hasse 1952; Lemmermeyer 1994)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Hasse 1952](https://doi.org/10.1515/9783112471388), *Über die Klassenzahl abelscher Zahlkörper*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*


### Analytic, Meromorphic, and Residue Factorizations of Multiquadratic Dedekind Zeta Functions

`PaperLib.NumberTheory.Multiquadratic.DedekindZeta.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/DedekindZeta/Factorization.lean) · 18 public theorems · 0 definitions · 500 lines

For an arbitrary finite Galois number field $K / \mathbb{Q}$ whose Galois group $\mathrm{Gal}(K / \mathbb{Q})$ has exponent dividing $2$, this module lifts the Dirichlet convolution identity for `normCoeff K 1` to:

1. Analytic factorizations of $\zeta_K(s)$ on $\mathrm{Re}(s) > 1$ into $\zeta(s) \prod_F L(s, \chi_{D_F})$ and the Brauer–Kuroda subfield product relations.
2. Meromorphic continuation factorizations of `TauCeti.LFunctions.dedekindZetaC K` as punctured germs at every $s \in \mathbb{C}$ and pointwise equalities at every $s \neq 1$.
3. Exact complex and real simple-pole residue factorizations at $s = 1$.
4. Biquadratic ($[K : \mathbb{Q}] = 4$) and radical-compositum ($\mathbb{Q}(\sqrt{d_1}, \dots, \sqrt{d_n})$) specializations together with concrete non-vacuity and non-tautology witnesses.

**Main declarations**

- `TauCeti.Multiquadratic.dedekindZeta_eq_riemannZeta_mul_prod_LFunction`, `TauCeti.Multiquadratic.dedekindZeta_mul_riemannZeta_pow_eq_riemannZeta_mul_prod`, `TauCeti.Multiquadratic.dedekindZeta_mul_riemannZeta_pow_sub_one_eq_prod`: analytic Dedekind zeta factorizations on $\mathrm{Re}(s) > 1$.
- `TauCeti.Multiquadratic.dedekindZetaC_eventuallyEq_riemannZeta_mul_prod_LFunction`, `TauCeti.Multiquadratic.dedekindZetaC_eq_riemannZeta_mul_prod_LFunction`, `TauCeti.Multiquadratic.dedekindZetaC_eq_dedekindZeta_of_one_lt_re`, `TauCeti.Multiquadratic.dedekindZetaC_mul_riemannZeta_pow_eq_riemannZeta_mul_prod`, `TauCeti.Multiquadratic.dedekindZetaC_mul_riemannZeta_pow_sub_one_eq_prod`, `TauCeti.Multiquadratic.dedekindZetaC_mul_riemannZeta_pow_sub_one_eventuallyEq_prod`: meromorphic continuation factorizations across $\mathbb{C}$.
- `TauCeti.Multiquadratic.dedekindZeta_residue_eq_prod_LFunction_one`, `TauCeti.Multiquadratic.dedekindZeta_residue_eq_prod_dedekindZeta_residue`: complex and real residue factorizations at $s = 1$.
- `TauCeti.Multiquadratic.dedekindZeta_mul_riemannZeta_sq_eq_prod_of_finrank_eq_four`, `TauCeti.Multiquadratic.dedekindZetaC_mul_riemannZeta_sq_eq_prod_of_finrank_eq_four`, `TauCeti.Multiquadratic.dedekindZeta_adjoin_range_eq_riemannZeta_mul_prod_nonemptyFinset`, `TauCeti.Multiquadratic.dedekindZeta_residue_adjoin_range_eq_prod_nonemptyFinset`, `TauCeti.Multiquadratic.instIsGaloisAdjoinISqrtFive`, `TauCeti.Multiquadratic.biquadratic_adjoin_I_sqrt_five_dedekindZeta_witness`, `TauCeti.Multiquadratic.not_exponent_dvd_two_zmod_four_witness`: biquadratic and radical specializations with concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Artin factorization of the Dedekind zeta function of a multiquadratic field into the Riemann zeta function and quadratic subfield L-functions, along with the resulting residue product formula. (5 declarations; Washington 1997; Narkiewicz 2004; Hasse 1952; Lemmermeyer 1994)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Hasse 1952](https://doi.org/10.1515/9783112471388), *Über die Klassenzahl abelscher Zahlkörper*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*


### Quadratic Subfield Characters and Local Decomposition Counts in Multiquadratic Fields

`PaperLib.NumberTheory.Multiquadratic.DedekindZeta.LocalCounts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/DedekindZeta/LocalCounts.lean) · 28 public theorems · 2 definitions · 652 lines

For an arbitrary finite Galois number field $K / \mathbb{Q}$ whose Galois group $\mathrm{Gal}(K / \mathbb{Q})$ has exponent dividing $2$, this module constructs the primitive complex quadratic Dirichlet character $\chi_{D_F}$ (`TauCeti.Multiquadratic.quadFieldChar`) attached to each quadratic subfield $F \subseteq K$, establishes intrinsic ramification-index and residue-degree bounds at all rational primes (including $e_2 \mid 4$ above $p = 2$), counts unramified, split, inert, and ramified quadratic subfields via $\mathbb{F}_2$-hyperplanes in $\mathrm{Gal}(K / \mathbb{Q})$, and derives the formal local Euler-factor identities in `PowerSeries ℂ`.

**Main declarations**

- `TauCeti.Multiquadratic.quadFieldChar`, `TauCeti.Multiquadratic.quadFieldChar_def`, `TauCeti.Multiquadratic.quadFieldChar_eq_fundamentalDiscriminantCharCast`, `TauCeti.Multiquadratic.quadFieldChar_apply`, `TauCeti.Multiquadratic.quadFieldChar_ne_one`, `TauCeti.Multiquadratic.quadFieldChar_isQuadratic`, `TauCeti.Multiquadratic.isPrimitive_quadFieldChar`, `TauCeti.Multiquadratic.conductor_quadFieldChar`, `TauCeti.Multiquadratic.quadFieldChar_prime_eq_zero_iff`, `TauCeti.Multiquadratic.quadFieldChar_prime_eq_one_iff`, `TauCeti.Multiquadratic.quadFieldChar_prime_eq_neg_one_iff`: primitive complex quadratic Dirichlet characters and their prime splitting criteria.
- `TauCeti.Multiquadratic.instFintypeQuadraticSubfield`, `TauCeti.Multiquadratic.quadraticSubfieldEquivIndexTwoSubgroup`, `TauCeti.Multiquadratic.card_quadraticSubfield`, `TauCeti.Multiquadratic.ramificationIdx_dvd_four_of_liesOver_two`, `TauCeti.Multiquadratic.ramificationIdx_mem_finset_of_liesOver_two`, `TauCeti.Multiquadratic.inertiaDeg_mem_finset_of_exponent_dvd_two`, `TauCeti.Multiquadratic.ramificationIdx_dvd_two_of_ne_two`, `TauCeti.Multiquadratic.ramificationIdx_mem_finset_of_ne_two`, `TauCeti.Multiquadratic.card_quadraticSubfield_unramified`, `TauCeti.Multiquadratic.card_quadraticSubfield_split`, `TauCeti.Multiquadratic.card_quadraticSubfield_inert`, `TauCeti.Multiquadratic.card_quadraticSubfield_ramified`: Galois hyperplane correspondence, intrinsic ramification/inertia bounds, and local decomposition counts.
- `TauCeti.Multiquadratic.one_sub_X_pow_inertiaDeg_pow_eq`, `TauCeti.Multiquadratic.inv_one_sub_X_pow_inertiaDeg_pow_eq`: formal local Euler-factor identities in `PowerSeries ℂ`.

**Literature-linked results**

- *theorem, close match* — Counts unramified, split, inert, and ramified quadratic subfields at each rational prime and proves the local Euler-factor identity. (6 declarations; Washington 1997; Hasse 1952; Lemmermeyer 1994)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Hasse 1952](https://doi.org/10.1515/9783112471388), *Über die Klassenzahl abelscher Zahlkörper*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*


### Subfield-Integer Lattices and $2$-Power Conductor Containment in Multiquadratic Fields

`PaperLib.NumberTheory.Multiquadratic.IntegralBasis.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/IntegralBasis/Defs.lean) · 17 public theorems · 2 definitions · 301 lines

For a Galois number field $K / \mathbb{Q}$ with quadratic subfield set $\mathcal{Q}(K)$ (`TauCeti.Multiquadratic.quadraticSubfields ℚ K`), this module defines the additive subfield-integer sum lattice $S(K) := \sum_{F \in \mathcal{Q}(K)} \mathcal{O}_F \subseteq \mathcal{O}_K$ (`subfieldIntegerSum K`) and the multiplicatively generated subring $R_{\mathrm{sub}}(K) := \mathbb{Z}\bigl[\bigcup_{F \in \mathcal{Q}(K)} \mathcal{O}_F\bigr] \subseteq \mathcal{O}_K$ (`subfieldIntegerSubring K`), establishes membership characterizations, low-degree evaluations, and $\mathbb{Q}$-isomorphism transport, and proves $2^{n-1}$-conductor containment $2^{n-1} \mathcal{O}_K \subseteq S(K)$, full $\mathbb{Z}$-rank $2^n$, and finiteness of $\mathcal{O}_K / S(K)$ for every multiquadratic number field $K$ of degree $2^n$ ($n \ge 1$).

**Main declarations**

- `TauCeti.Multiquadratic.subfieldIntegerSum`, `TauCeti.Multiquadratic.subfieldIntegerSubring`, `TauCeti.Multiquadratic.subfieldIntegerSum_def`, `TauCeti.Multiquadratic.subfieldIntegerSubring_def`, `TauCeti.Multiquadratic.mem_subfieldIntegerSum_iff`, `TauCeti.Multiquadratic.subfieldIntegerSum_le_subfieldIntegerSubring`, `TauCeti.Multiquadratic.map_subfieldIntegerSum`, `TauCeti.Multiquadratic.map_subfieldIntegerSubring`: $S(K)$, $R_{\mathrm{sub}}(K)$, membership, inclusion, and $\mathbb{Q}$-isomorphism transport.
- `TauCeti.Multiquadratic.two_pow_smul_mem_subfieldIntegerSum`, `TauCeti.Multiquadratic.two_pow_smul_top_le_subfieldIntegerSum`, `TauCeti.Multiquadratic.finrank_subfieldIntegerSum`, `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSum_pos`, `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSum_ne_zero`: $2^{n-1}$-conductor containment, full $\mathbb{Z}$-rank $2^n$, and positivity of $[\mathcal{O}_K : S(K)]$.

**Literature-linked results**

- *theorem, close match* — Establishes the 2-power exponent bound, full Z-rank, and finite positive index of the quadratic-subfield integer sum. (4 declarations; Narkiewicz 2004; Williams 1970)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Williams 1970](https://doi.org/10.4153/cmb-1970-094-8), *Integers of Biquadratic Fields*


### Explicit $\mathbb{Z}$-Bases and Trace-Pairing Discriminants of Subfield-Integer Lattices

`PaperLib.NumberTheory.Multiquadratic.IntegralBasis.ExplicitBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/IntegralBasis/ExplicitBasis.lean) · 15 public theorems · 3 definitions · 484 lines

For every quadratic number field $F / \mathbb{Q}$, this module constructs a canonical half-discriminant integral generator $\omega_F = \frac{D_F + \sqrt{D_F}}{2} \in \mathcal{O}_F$ (`canonicalQuadraticGen`) and classifies all integral basis generators $\{1, \omega\}$ of $\mathcal{O}_F$. For a multiquadratic number field $K / \mathbb{Q}$ of degree $2^n$ ($n \ge 1$), combining $\{1\}$ with any choice of quadratic basis generators $\{\omega_F\}_{F \in \mathcal{Q}(K)}$ yields an explicit $\mathbb{Z}$-basis (`subfieldIntegerBasis`) of the subfield-integer sum lattice $S(K) = \sum_{F \in \mathcal{Q}(K)} \mathcal{O}_F$ whose rational trace-pairing discriminant equals $2^{2(n 2^{n-1} + 1 - 2^n)} \mathrm{discr}(K)$.

**Main declarations**

- `TauCeti.Multiquadratic.subfieldIntegerLatticeExponent_eq_of_two_le`: algebraic rewrite $n 2^{n-1} + 1 - 2^n = (n - 2) 2^{n-1} + 1$ for $n \ge 2$.
- `TauCeti.Multiquadratic.exists_canonical_quadratic_basis`, `TauCeti.Multiquadratic.canonicalQuadraticGen`, `TauCeti.Multiquadratic.canonicalQuadraticGen_def`, `TauCeti.Multiquadratic.span_canonicalQuadraticGen`: canonical half-discriminant generators for arbitrary quadratic number fields and classification of integral basis generators.
- `TauCeti.Multiquadratic.subfieldIntegerBasisFamily`, `TauCeti.Multiquadratic.subfieldIntegerBasisFamily_def`, `TauCeti.Multiquadratic.subfieldIntegerBasisFamily_mem`, `TauCeti.Multiquadratic.span_subfieldIntegerBasisFamily`, `TauCeti.Multiquadratic.linearIndependent_subfieldIntegerBasisFamily`, `TauCeti.Multiquadratic.subfieldIntegerBasis`, `TauCeti.Multiquadratic.coe_subfieldIntegerBasis_apply`: explicit $\mathbb{Z}$-basis $\{1\} \cup \{\omega_F\}_{F \in \mathcal{Q}(K)}$ of $S(K)$.
- `TauCeti.Multiquadratic.discr_subfieldIntegerBasisFamily`, `TauCeti.Multiquadratic.discr_subfieldIntegerBasis`, `TauCeti.Multiquadratic.discr_subfieldIntegerBasis_eq_intCast`, `TauCeti.Multiquadratic.discr_subfieldIntegerBasis_of_two_le`: exact trace-pairing discriminant formulas for `subfieldIntegerBasis`.

**Literature-linked results**

- *theorem, close match* — Proves linear independence, spanning, and the explicit discriminant formula for the canonical subfield-integer Z-basis. (5 declarations; Williams 1970; Narkiewicz 2004)

**Sources**: [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Pohst & Zassenhaus 1989](https://doi.org/10.1017/cbo9780511661952), *Algorithmic Algebraic Number Theory*; [Williams 1970](https://doi.org/10.4153/cmb-1970-094-8), *Integers of Biquadratic Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*


### Universal Index Formula, Biquadratic Dichotomy, and Shared-Ramification Witness

`PaperLib.NumberTheory.Multiquadratic.IntegralBasis.IndexFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/IntegralBasis/IndexFormula.lean) · 17 public theorems · 2 definitions · 678 lines

Building on the explicit $\mathbb{Z}$-basis and discriminant formula in `PaperLib.NumberTheory.Multiquadratic.IntegralBasis.ExplicitBasis`, this module proves the universal index formula $[\mathcal{O}_K : S(K)] = 2^{n 2^{n-1} + 1 - 2^n}$ for every multiquadratic number field $K / \mathbb{Q}$ of degree $2^n$ ($n \ge 1$), deduces that $S(K) \neq \mathcal{O}_K$ for all $n \ge 2$ and $[\mathcal{O}_K : S(K)] = 2$ for every biquadratic field, proves the biquadratic dichotomy $[\mathcal{O}_K : R_{\mathrm{sub}}(K)] \in \{1, 2\}$ with $R_{\mathrm{sub}}(K) = \mathcal{O}_K$ whenever two quadratic subfields have coprime discriminants, and constructs the shared-ramification witness $K = \mathbb{Q}(\sqrt{2}, \sqrt{3})$ with $[\mathcal{O}_K : R_{\mathrm{sub}}(K)] = 2$ and explicit integer $\frac{\sqrt{2} + \sqrt{6}}{2} \in \mathcal{O}_K \setminus \mathbb{Z}[\sqrt{2}, \sqrt{3}]$.

**Main declarations**

- `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSum`, `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSum_of_two_le`, `TauCeti.Multiquadratic.one_lt_cardQuot_subfieldIntegerSum_of_two_le`, `TauCeti.Multiquadratic.subfieldIntegerSum_ne_top_of_two_le`, `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSum_of_finrank_eq_two`, `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSum_of_finrank_eq_four`: universal index formula $[\mathcal{O}_K : S(K)] = 2^{n 2^{n-1} + 1 - 2^n}$ and low-degree specializations.
- `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSubring_dvd_two_of_finrank_eq_four`, `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSubring_mem_of_finrank_eq_four`, `TauCeti.Multiquadratic.subfieldIntegerSubring_eq_top_of_finrank_eq_four_of_isCoprime`, `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSubring_eq_one_of_finrank_eq_four_of_isCoprime`: biquadratic index divisibility and coprime-discriminant generation $R_{\mathrm{sub}}(K) = \mathcal{O}_K$.
- `TauCeti.Multiquadratic.BiquadraticSqrtTwoThree`, `TauCeti.Multiquadratic.exponent_aut_biquadraticSqrtTwoThree_dvd_two`, `TauCeti.Multiquadratic.subfieldIntegerSubring_toSubmodule_biquadraticSqrtTwoThree`, `TauCeti.Multiquadratic.cardQuot_subfieldIntegerSubring_biquadraticSqrtTwoThree`, `TauCeti.Multiquadratic.subfieldIntegerSubring_biquadraticSqrtTwoThree_ne_top`, `TauCeti.Multiquadratic.halfSqrtTwoAddSqrtSix`, `TauCeti.Multiquadratic.halfSqrtTwoAddSqrtSix_def`, `TauCeti.Multiquadratic.coe_halfSqrtTwoAddSqrtSix`, `TauCeti.Multiquadratic.halfSqrtTwoAddSqrtSix_notMem_subfieldIntegerSubring`: shared-ramification witness $\mathbb{Q}(\sqrt{2}, \sqrt{3})$ and explicit non-membership of $\frac{\sqrt{2} + \sqrt{6}}{2}$.

**Literature-linked results**

- *theorem, close match* — Computes the exact index of the quadratic-subfield integer sum, proves equality with O_K for coprime biquadratic discriminants, and verifies the strict index in Q(sqrt(2), sqrt(3)). (5 declarations; Williams 1970; Narkiewicz 2004)

**Sources**: [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ribenboim 2001](https://doi.org/10.1007/978-0-387-21690-4), *Classical Theory of Algebraic Numbers*; [Williams 1970](https://doi.org/10.4153/cmb-1970-094-8), *Integers of Biquadratic Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*


### Kuroda's Multiquadratic Class Number Formulas and Herglotz's Biquadratic Specializations

`PaperLib.NumberTheory.Multiquadratic.KurodaFormula.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/KurodaFormula/Basic.lean) · 18 public theorems · 0 definitions · 542 lines

Combining Dirichlet's analytic class number formula for $K$ and for every quadratic subfield $F \in \mathcal{Q}(K)$ (`TauCeti.Multiquadratic.quadraticSubfields ℚ K`) with the Brauer–Kuroda Dedekind zeta residue factorization, the subfield-product discriminant formula, the archimedean signature and imaginary-subfield counts, and the Walsh–Hadamard regulator identities yields Kuroda's exact integer class number formulas for totally real and totally complex multiquadratic number fields, together with Herglotz's biquadratic specializations.

**Main declarations**

- `dedekindZeta_residue_eq_prod_quadraticSubfields`, `sqrt_abs_discr_eq_prod_quadraticSubfields`, `torsionOrder_dvd_of_intermediateField`, `torsionOrder_subfield_eq_two_of_torsionOrder_eq_two`, `torsionOrder_eq_two_iff_forall_sq_ne`, `torsionOrder_eq_two_iff_forall_quadraticSubfields`.
- `regulator_mul_classNumber_of_isTotallyReal`, `kuroda_classNumber_of_isTotallyReal`.
- `kuroda_classNumber_of_isTotallyComplex`, `kuroda_classNumber_of_isTotallyComplex_of_torsionOrder_eq_two`, `kuroda_classNumber_of_isTotallyComplex_of_forall_sq_ne`.
- `herglotz_classNumber_of_isTotallyReal`, `mem_quadraticSubfields_iff_of_adjoin_pair_eq_top`, `herglotz_classNumber_biquadratic_of_isTotallyReal`, `herglotz_classNumber_of_isTotallyComplex`, `herglotz_classNumber_biquadratic_of_isTotallyComplex`, `herglotz_classNumber_of_isTotallyComplex_of_torsionOrder_eq_two`, `herglotz_classNumber_of_isTotallyComplex_of_forall_sq_ne`.

**Literature-linked results**

- *theorem, exact match* — Proves Kuroda's and Herglotz's class number formulas for totally real and totally complex multiquadratic and biquadratic number fields. (7 declarations; Kuroda 1950; Kubota 1956; Lemmermeyer 1994; Hasse 1952)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Kuroda 1950](https://doi.org/10.1017/s0027763000022777), *Über die Klassenzahlen algebraischer Zahlkörper*; [Kubota 1956](https://doi.org/10.1017/s0027763000000088), *Über den bizyklischen biquadratischen Zahlkörper*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*; [Hasse 1952](https://doi.org/10.1515/9783112471388), *Über die Klassenzahl abelscher Zahlkörper*


### Worked Imaginary and CM Biquadratic Evaluations of Kuroda's and Herglotz's Formulas

`PaperLib.NumberTheory.Multiquadratic.KurodaFormula.ComplexExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/KurodaFormula/ComplexExamples.lean) · 22 public theorems · 2 definitions · 724 lines

Complete worked evaluations of Herglotz's imaginary biquadratic class number formula on the three CM biquadratic fields $\mathbb{Q}(i, \sqrt{5})$, $\mathbb{Q}(i, \sqrt{2}) = \mathbb{Q}(\zeta_8)$, and $\mathbb{Q}(i, \sqrt{3}) = \mathbb{Q}(\zeta_{12})$ (including the explicit unit $\eta = \frac{(1 + \sqrt{3})(1 + i)}{2}$ realizing $Q(\mathbb{Q}(i, \sqrt{3})) = 2$), together with the torsion-minimal witness $\mathbb{Q}(\sqrt{-2}, \sqrt{3})$ ($w(K) = 2$).

**Main declarations**

- `classNumber_adjoin_sqrt_five`, `classNumber_adjoin_I`, `classNumber_adjoin_I_mul_sqrt_five`, `torsionOrder_adjoin_I_sqrt_five`, `unitIndex_adjoin_I_sqrt_five`, `classNumber_adjoin_I_sqrt_five`, `isPrincipalIdealRing_adjoin_I_sqrt_five`.
- `classNumber_adjoin_I_mul_sqrt_two`, `torsionOrder_adjoin_I_sqrt_two`, `isPrincipalIdealRing_adjoin_I_sqrt_two`, `classNumber_adjoin_I_sqrt_two`, `unitIndex_adjoin_I_sqrt_two`.
- `adjoin_I_sqrt_three_eq_adjoin_exp_twelve`, `isCyclotomicExtension_adjoin_I_sqrt_three`, `numberField_adjoin_I_sqrt_three`, `isGalois_adjoin_I_sqrt_three`, `aut_exponent_dvd_two_adjoin_I_sqrt_three`, `classNumber_adjoin_I_mul_sqrt_three`, `torsionOrder_adjoin_I_sqrt_three`, `unitIndex_adjoin_I_sqrt_three`, `classNumber_adjoin_I_sqrt_three`, `isPrincipalIdealRing_adjoin_I_sqrt_three`, `unitAdjoinISqrtThree`, `coe_unitAdjoinISqrtThree`, `sq_coe_unitAdjoinISqrtThree`.
- `exists_torsionMinimal_imaginary_biquadratic_witness`.

**Literature-linked results**

- *theorem, close match* — Computes Hasse unit indices and class numbers for imaginary biquadratic fields including Q(i, sqrt(5)) and Q(i, sqrt(3)), deducing that O_{Q(i, sqrt(3))} is a PID. (5 declarations; Kubota 1956; Lemmermeyer 1994; Kuroda 1950)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Kubota 1956](https://doi.org/10.1017/s0027763000000088), *Über den bizyklischen biquadratischen Zahlkörper*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*; [Kuroda 1950](https://doi.org/10.1017/s0027763000022777), *Über die Klassenzahlen algebraischer Zahlkörper*


### Worked Totally Real Biquadratic Evaluations of Kuroda's and Herglotz's Formulas

`PaperLib.NumberTheory.Multiquadratic.KurodaFormula.RealExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/KurodaFormula/RealExamples.lean) · 17 public theorems · 2 definitions · 348 lines

Small-discriminant quadratic class-number helpers and the complete worked totally real biquadratic evaluation on $\mathbb{Q}(\sqrt{2}, \sqrt{3})$ (`BiquadraticSqrtTwoThree`): $h(\mathbb{Q}(\sqrt{2})) = h(\mathbb{Q}(\sqrt{3})) = h(\mathbb{Q}(\sqrt{6})) = 1$, $Q(\mathbb{Q}(\sqrt{2}, \sqrt{3})) = 4$, $h(\mathbb{Q}(\sqrt{2}, \sqrt{3})) = 1$, together with the explicit units $\eta_1 = \frac{\sqrt{2} + \sqrt{6}}{2}$ and $\eta_2 = \sqrt{2} + \sqrt{3}$.

**Main declarations**

- `adjoin_integralSqrt_eq_top`, `classNumber_adjoin_sq_eq_one_of_le_nine`, `classNumber_adjoin_lift_eq`, `norm_quadratic_of_sq_int`.
- `classNumber_eq_one_of_sq_eq_six`, `classNumber_adjoin_sqrt_two`, `classNumber_adjoin_sqrt_three`, `classNumber_adjoin_sqrt_six`.
- `unitIndex_biquadraticSqrtTwoThree`, `classNumber_biquadraticSqrtTwoThree`, `isPrincipalIdealRing_biquadraticSqrtTwoThree`.
- `firstUnitBiquadraticSqrtTwoThree`, `firstUnitBiquadraticSqrtTwoThree_def`, `coe_firstUnitBiquadraticSqrtTwoThree`, `sq_coe_firstUnitBiquadraticSqrtTwoThree`.
- `secondUnitBiquadraticSqrtTwoThree`, `secondUnitBiquadraticSqrtTwoThree_def`, `coe_secondUnitBiquadraticSqrtTwoThree`, `sq_coe_secondUnitBiquadraticSqrtTwoThree`.

**Literature-linked results**

- *theorem, close match* — Computes the unit index and class number of Q(sqrt(2), sqrt(3)) via Kuroda's formula and deduces that its ring of integers is a principal ideal domain. (5 declarations; Kubota 1956; Lemmermeyer 1994; Kuroda 1950)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Kubota 1956](https://doi.org/10.1017/s0027763000000088), *Über den bizyklischen biquadratischen Zahlkörper*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*; [Kuroda 1950](https://doi.org/10.1017/s0027763000022777), *Über die Klassenzahlen algebraischer Zahlkörper*


### Common Index Divisors and Monogenicity of Multiquadratic Number Fields

`PaperLib.NumberTheory.Multiquadratic.Monogenicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/Monogenicity.lean) · 56 public theorems · 1 definitions · 929 lines

Whenever a rational prime $p$ splits completely in a number field $K / \mathbb{Q}$ of degree $[K : \mathbb{Q}] > p$, all $[K : \mathbb{Q}]$ prime ideals of $\mathcal{O}_K$ above $(p)$ have residue degree $1$, whereas $\mathbb{F}_p[X]$ contains only $p$ monic linear polynomials. By Dedekind's index theorem, $p$ divides $[\mathcal{O}_K : \mathbb{Z}[\theta]]$ for every integral primitive element $\theta \in \mathcal{O}_K$, making $p$ a common index divisor of $K$ and ruling out monogenicity ($\forall \theta \in \mathcal{O}_K,\, \mathbb{Z}[\theta] \ne \mathcal{O}_K$).

**Main declarations**

- `TauCeti.NumberField.IntegralPrimitiveElement.mapRingEquiv`, `TauCeti.NumberField.isCommonIndexDivisor_congr`, `TauCeti.NumberField.isMonogenic_congr`: transport of integral primitive elements, their indices, common index divisors, and monogenicity across field ring isomorphisms.
- `TauCeti.NumberField.not_isMonogenic_iff_forall_adjoin_ne_top`, `TauCeti.NumberField.primesOverOfInertiaDeg_one_eq_univ_of_ncard_primesOver_eq_finrank`, `TauCeti.NumberField.ncard_primesOverOfInertiaDeg_one_eq_finrank`: order-level negation of `IsMonogenic` and residue-degree-one prime count under complete splitting.
- `TauCeti.NumberField.isCommonIndexDivisor_of_lt_finrank_of_ncard_primesOver_eq_finrank`, `TauCeti.NumberField.not_isMonogenic_of_lt_finrank_of_ncard_primesOver_eq_finrank`, `TauCeti.NumberField.adjoin_ne_top_of_lt_finrank_of_ncard_primesOver_eq_finrank`: general splitting obstruction to monogenicity for any number field $K$.
- `TauCeti.Multiquadratic.numberField_adjoin_range_of_sq_int`, `TauCeti.Multiquadratic.isCommonIndexDivisor_of_forall_legendreSym_eq_one`, `TauCeti.Multiquadratic.not_isMonogenic_of_forall_legendreSym_eq_one`, `TauCeti.Multiquadratic.isCommonIndexDivisor_adjoin_range_of_forall_legendreSym_eq_one`, `TauCeti.Multiquadratic.not_isMonogenic_adjoin_range_of_forall_legendreSym_eq_one`: odd-prime Legendre-symbol common-index-divisor and non-monogenicity theorems for multiquadratic fields.
- `TauCeti.Multiquadratic.isCommonIndexDivisor_two_of_forall_mod_eight_eq_one`, `TauCeti.Multiquadratic.not_isMonogenic_of_forall_mod_eight_eq_one`, `TauCeti.Multiquadratic.isCommonIndexDivisor_two_adjoin_range_of_forall_mod_eight_eq_one`, `TauCeti.Multiquadratic.not_isMonogenic_adjoin_range_of_forall_mod_eight_eq_one`, `TauCeti.Multiquadratic.not_isMonogenic_adjoin_range_of_coprime_squarefree_mod_eight_eq_one`: dyadic ($p = 2$) common-index-divisor and non-monogenicity theorems for multiquadratic fields with $d_i \equiv 1 \pmod 8$.
- `TauCeti.Multiquadratic.isCommonIndexDivisor_three_adjoin_sqrt_seven_thirteen`, `TauCeti.Multiquadratic.not_isMonogenic_adjoin_sqrt_seven_thirteen`, `TauCeti.Multiquadratic.isCommonIndexDivisor_two_adjoin_sqrt_seventeen_thirtythree`, `TauCeti.Multiquadratic.not_isMonogenic_adjoin_sqrt_seventeen_thirtythree`: concrete real biquadratic non-monogenicity witnesses $\mathbb{Q}(\sqrt{7}, \sqrt{13})$ and $\mathbb{Q}(\sqrt{17}, \sqrt{33})$ (together with model-independent `ℚ⟮r₁, r₂⟯ = ⊤` forms).
- `TauCeti.Multiquadratic.adjoin_I_sqrt_two_eq_adjoin_exp_eight`, `TauCeti.Multiquadratic.isCyclotomicExtension_adjoin_I_sqrt_two`, `TauCeti.Multiquadratic.isMonogenic_adjoin_I_sqrt_two`, `TauCeti.Multiquadratic.exists_biquadratic_isMonogenic`, `TauCeti.Multiquadratic.exists_biquadratic_not_isMonogenic`: identification $\mathbb{Q}(i, \sqrt{2}) = \mathbb{Q}(\zeta_8)$, cyclotomic monogenicity, prime-splitting counts at $2$ and $3$, and biquadratic monogenicity separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the total-splitting common index divisor obstruction to monogenicity, establishes non-monogenicity of Q(sqrt(7), sqrt(13)) and Q(sqrt(17), sqrt(33)), and proves monogenicity of Q(i, sqrt(2)). (9 declarations; Gaál 2019; Gaál, Pethö & Pohst 1991; Engstrom 1930)

**Sources**: [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Gaál 2019](https://doi.org/10.1007/978-3-030-23865-0), *Diophantine Equations and Power Integral Bases*; [Gaál, Pethö & Pohst 1991](https://doi.org/10.1016/0022-314x(91)90090-x), *On the resolution of index form equations in biquadratic number fields, I*; [Engstrom 1930](https://doi.org/10.1090/s0002-9947-1930-1501535-0), *On the common index divisors of an algebraic field*


### Quadratic Subfields, Character Bijection, and Archimedean Signatures of Multiquadratic Fields

`PaperLib.NumberTheory.Multiquadratic.Signature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/Signature.lean) · 49 public theorems · 8 definitions · 1,125 lines

For a finite Galois extension $L / K$ in characteristic $\neq 2$ whose Galois group $\mathrm{Gal}(L / K)$ has exponent dividing $2$, we define `TauCeti.Multiquadratic.quadraticSubfields` (of cardinality $[L : K] - 1$), construct the Pontryagin-duality bijection `TauCeti.Multiquadratic.nontrivialCharEquivQuadraticSubfields` between nontrivial complex characters of $\mathrm{Gal}(L / K)$ and quadratic intermediate fields, and establish the archimedean signature dichotomy, real/imaginary subfield sign counts, additive Dirichlet unit-rank decomposition, and roots-of-unity classification ($w(K) \mid 24$, realized sharply by $\mathbb{Q}(i, \sqrt{2}, \sqrt{-3}) = \mathbb{Q}(\zeta_{24})$) for multiquadratic number fields $K / \mathbb{Q}$.

**Main declarations**

- `TauCeti.Multiquadratic.isAbelianGalois_of_exponent_dvd_two`: a Galois extension whose Galois group has exponent dividing $2$ is abelian Galois.
- `TauCeti.Multiquadratic.quadraticSubfields`, `TauCeti.Multiquadratic.mem_quadraticSubfields_iff`, `TauCeti.Multiquadratic.quadraticSubfieldsEquivSubtype`, `TauCeti.Multiquadratic.card_quadraticSubfields`, `TauCeti.Multiquadratic.nonemptyFinsetEquivQuadraticSubfields`: the canonical `Finset` of quadratic intermediate fields of a finite Galois extension and its cardinality and subset-product equivalences.
- `TauCeti.Multiquadratic.sq_eq_one_of_exponent_dvd_two`, `TauCeti.Multiquadratic.exponent_monoidHom_dvd_two`, `TauCeti.Multiquadratic.card_monoidHom_eq_card_of_exponent_dvd_two`, `TauCeti.Multiquadratic.card_aut_monoidHom_eq_finrank`, `TauCeti.Multiquadratic.charOfIndexTwo`, `TauCeti.Multiquadratic.indexTwoSubgroupEquivNontrivialChar`, `TauCeti.Multiquadratic.card_subgroup_index_eq_two`, `TauCeti.Multiquadratic.card_subgroup_le_and_index_eq_two`, `TauCeti.Multiquadratic.nontrivialCharEquivQuadraticSubfields`, `TauCeti.Multiquadratic.nontrivialCharEquivQuadraticSubfieldsMem`: elementary abelian $2$-group character group structure, index-$2$ subgroup count $|G| - 1$, and explicit equivalences between nontrivial complex characters of $\mathrm{Gal}(L / K)$ and quadratic subfields of $L / K$.
- `TauCeti.Multiquadratic.isTotallyReal_or_isTotallyComplex`, `TauCeti.Multiquadratic.exists_complexConj_fixingSubgroup`, `TauCeti.Multiquadratic.isTotallyReal_iff_forall_quadraticSubfields`, `TauCeti.Multiquadratic.isTotallyReal_iff_forall_discr_pos`, `TauCeti.Multiquadratic.isTotallyComplex_iff_exists_quadraticSubfields`, `TauCeti.Multiquadratic.isTotallyComplex_iff_exists_discr_neg`, `TauCeti.Multiquadratic.two_mul_card_filter_discr_neg_eq_finrank`, `TauCeti.Multiquadratic.two_mul_card_filter_discr_pos_add_two_eq_finrank`, `TauCeti.Multiquadratic.discr_pos_of_four_le_finrank`, `TauCeti.Multiquadratic.units_rank_eq_sum_quadraticSubfields`, `TauCeti.Multiquadratic.torsionOrder_eq_two_of_isTotallyReal`, `TauCeti.Multiquadratic.torsionOrder_dvd_twenty_four`, `TauCeti.Multiquadratic.torsionOrder_mem_finset`, `TauCeti.Multiquadratic.adjoin_I_sqrt_two_sqrt_neg_three_eq_adjoin_exp_twenty_four`, `TauCeti.Multiquadratic.torsionOrder_adjoin_I_sqrt_two_sqrt_neg_three`: archimedean signature, subfield sign counts, discriminant positivity in degree $\ge 4$, additive unit-rank formula, torsion-order divisibility $w(K) \mid 24$, and maximal cyclotomic triquadratic realization $w(\mathbb{Q}(i, \sqrt{2}, \sqrt{-3})) = 24$.

**Literature-linked results**

- *theorem, close match* — Determines the real quadratic subfield count, additive unit-rank decomposition, and the sharp divisibility w_K | 24 attained by Q(zeta_24) = Q(i, sqrt(2), sqrt(-3)). (5 declarations; Washington 1997; Hasse 1952; Lemmermeyer 1994)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Fröhlich & Taylor 1991](https://doi.org/10.1017/cbo9781139172165), *Algebraic Number Theory*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Hasse 1952](https://doi.org/10.1515/9783112471388), *Über die Klassenzahl abelscher Zahlkörper*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*


### Kubota's Sharp Biquadratic Unit-Index Bounds and Witnesses

`PaperLib.NumberTheory.Multiquadratic.UnitIndex.Biquadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/UnitIndex/Biquadratic.lean) · 6 public theorems · 0 definitions · 428 lines

For biquadratic number fields $K / \mathbb{Q}$ ($[K : \mathbb{Q}] = 4$, $\mathrm{Gal}(K / \mathbb{Q}) \cong C_2 \times C_2$), this module proves Kubota's sharp unit-index bounds: $Q(K) \mid 2$ ($Q(K) \in \{1, 2\}$) in the totally complex signature and $Q(K) \mid 4$ ($Q(K) \in \{1, 2, 4\}$, excluding $Q(K) = 8$) in the totally real signature, together with active `[Nontrivial]` witnesses in both signatures ($\mathbb{Q}(i, \sqrt{2})$ and $\mathbb{Q}(\sqrt{2}, \sqrt{3})$).

**Main declarations**

- `TauCeti.Multiquadratic.unitIndex_dvd_two_of_isTotallyComplex_of_finrank_eq_four`, `TauCeti.Multiquadratic.unitIndex_mem_finset_of_isTotallyComplex_of_finrank_eq_four`: Kubota's imaginary biquadratic bound $Q(K) \mid 2$ ($Q(K) \in \{1, 2\}$).
- `TauCeti.Multiquadratic.unitIndex_dvd_four_of_isTotallyReal_of_finrank_eq_four`, `TauCeti.Multiquadratic.unitIndex_mem_finset_of_isTotallyReal_of_finrank_eq_four`: Kubota's totally real biquadratic bound $Q(K) \mid 4$ ($Q(K) \in \{1, 2, 4\}$).
- `TauCeti.Multiquadratic.exists_totallyComplex_biquadratic_unitIndex_witness`, `TauCeti.Multiquadratic.exists_totallyReal_biquadratic_unitIndex_witness`: active `[Nontrivial]` witnesses in both biquadratic signatures.

**Literature-linked results**

- *theorem, exact match* — Proves that the unit index of an imaginary biquadratic field divides 2 (hence lies in {1, 2}) and that of a totally real biquadratic field divides 4 (hence lies in {1, 2, 4}). (6 declarations; Kubota 1956; Kuroda 1950; Lemmermeyer 1994)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Kubota 1956](https://doi.org/10.1017/s0027763000000088), *Über den bizyklischen biquadratischen Zahlkörper*; [Kuroda 1950](https://doi.org/10.1017/s0027763000022777), *Über die Klassenzahlen algebraischer Zahlkörper*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*


### Brauer–Kuroda Identities and the Herglotz–Kuroda Subfield Unit Subgroup

`PaperLib.NumberTheory.Multiquadratic.UnitIndex.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/UnitIndex/Defs.lean) · 23 public theorems · 6 definitions · 447 lines

For an elementary abelian $2$-extension $L / K$ of degree $2^n$ ($n \ge 1$), index-$2$ subgroups of $\mathrm{Gal}(L / K)$ yield the Brauer–Kuroda group-ring, trace, and norm relations across `TauCeti.Multiquadratic.quadraticSubfields`. For multiquadratic $K / \mathbb{Q}$, we define `subfieldUnitHom`, `subfieldUnitSubgroup` ($E_{\mathrm{sub}}(K)$), `unitIndex` ($Q(K)$), and `fullUnitIndex` ($Q_{\mathrm{full}}(K)$), prove isomorphism invariance, low-degree evaluations, the second-isomorphism relation, and the Brauer–Kuroda unit-power theorem $u^{2^{n - 1}} \in E_{\mathrm{sub}}(K)$.

**Main declarations**

- `TauCeti.Multiquadratic.card_subgroup_index_eq_two_and_mem_one`, `TauCeti.Multiquadratic.card_subgroup_index_eq_two_and_mem_of_ne_one`, `TauCeti.Multiquadratic.sum_subgroup_index_eq_two_monoidAlgebra`, `TauCeti.Multiquadratic.sum_trace_quadraticSubfields`, `TauCeti.Multiquadratic.prod_norm_quadraticSubfields`: hyperplane incidence counts and the Brauer–Kuroda group-ring, trace, and norm identities across `quadraticSubfields K L`.
- `TauCeti.Multiquadratic.subfieldUnitHom`, `TauCeti.Multiquadratic.subfieldUnitSubgroup`, `TauCeti.Multiquadratic.unitIndex`, `TauCeti.Multiquadratic.fullUnitIndex`, `TauCeti.Multiquadratic.unitIndex_congr`, `TauCeti.Multiquadratic.fullUnitIndex_congr`, `TauCeti.Multiquadratic.fullUnitIndex_eq_unitIndex_mul_relIndex`, `TauCeti.Multiquadratic.fullUnitIndex_eq_unitIndex_of_isTotallyReal`, `TauCeti.Multiquadratic.pow_mem_subfieldUnitSubgroup`: subfield unit subgroup $E_{\mathrm{sub}}(K)$, Herglotz–Kuroda indices $Q(K)$, $Q_{\mathrm{full}}(K)$, and unit squares.

**Literature-linked results**

- *theorem, close match* — Establishes norm-product and trace-sum identities across quadratic subfields, relates the full and Kuroda unit indices, and shows that a 2-power of every unit lies in the subfield unit subgroup. (5 declarations; Kuroda 1950; Kubota 1956; Lemmermeyer 1994)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Kuroda 1950](https://doi.org/10.1017/s0027763000022777), *Über die Klassenzahlen algebraischer Zahlkörper*; [Kubota 1956](https://doi.org/10.1017/s0027763000000088), *Über den bizyklischen biquadratischen Zahlkörper*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*


### Finiteness, Universal $2$-Power Divisibility, and Walsh–Hadamard Regulator Identities

`PaperLib.NumberTheory.Multiquadratic.UnitIndex.Regulator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Multiquadratic/UnitIndex/Regulator.lean) · 8 public theorems · 1 definitions · 605 lines

For a multiquadratic number field $K / \mathbb{Q}$ of degree $2^n$ ($n \ge 1$), this module proves that `subfieldUnitSubgroup K` and `subfieldUnitSubgroup K ⊔ NumberField.Units.torsion K` have finite index in $\mathcal{O}_K^\times$, establishes the universal $2$-power divisibility $Q(K) \mid 2^{(n - 1) r(K)}$ together with the extremal-index characterization `unitIndex_dvd_and_eq_iff_pow_mem`, and proves the Walsh–Hadamard regulator identities $Q(K) R(K) = 2^{n(2^{n - 1} - 1)} \prod_{F \in \mathcal{Q}(K)} R(F)$ (totally real) and $Q(K) R(K) = 2^{2^{n - 1} + (n - 1) 2^{n - 2} - n} \prod_{F \in \mathcal{Q}(K)} R(F)$ (totally complex).

**Main declarations**

- `TauCeti.Multiquadratic.unitIndex_dvd_and_eq_iff_pow_mem`: divisibility $Q(K) \mid m^{r(K)}$ and extremal-index $m$-th-power characterization when every $u \in \mathcal{O}_K^\times$ satisfies $u^m \in E_{\mathrm{sub}}(K) \cdot \mu(K)$.
- `TauCeti.Multiquadratic.unitIndex_dvd_two_pow_mul_rank`, `TauCeti.Multiquadratic.unitIndex_pos`, `TauCeti.Multiquadratic.finiteIndex_subfieldUnitSubgroup_sup_torsion`, `TauCeti.Multiquadratic.finiteIndex_subfieldUnitSubgroup`, `TauCeti.Multiquadratic.fullUnitIndex_pos`: universal $2$-power divisibility $Q(K) \mid 2^{(n - 1) r(K)}$ and finite-index / positivity results for $E_{\mathrm{sub}}(K)$.
- `TauCeti.Multiquadratic.unitIndex_mul_regulator_of_isTotallyReal`, `TauCeti.Multiquadratic.unitIndex_mul_regulator_of_isTotallyComplex`: Walsh–Hadamard regulator identities in totally real and totally complex signatures.

**Literature-linked results**

- *theorem, exact match* — Proves finite index and 2-power divisibility of the Kuroda unit index together with the regulator identity for totally real and totally complex multiquadratic fields. (5 declarations; Kuroda 1950; Kubota 1956; Lemmermeyer 1994; Hasse 1952)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Marcus 1977](https://doi.org/10.1007/978-1-4684-9356-6), *Number Fields*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Kuroda 1950](https://doi.org/10.1017/s0027763000022777), *Über die Klassenzahlen algebraischer Zahlkörper*; [Kubota 1956](https://doi.org/10.1017/s0027763000000088), *Über den bizyklischen biquadratischen Zahlkörper*; [Lemmermeyer 1994](https://doi.org/10.4064/aa-66-3-245-260), *Kuroda's class number formula*; [Hasse 1952](https://doi.org/10.1515/9783112471388), *Über die Klassenzahl abelscher Zahlkörper*


