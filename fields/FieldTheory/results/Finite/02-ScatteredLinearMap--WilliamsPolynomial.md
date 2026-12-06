# Finite — ScatteredLinearMap – WilliamsPolynomial

Area `PaperLib.FieldTheory.Finite` of DeepMind's PaperLib: 80 modules, 2,660 public theorems, 400 definitions. This file is part 2 of 2 (16 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ScatteredLinearMap` | 36 | Scattered Linear Endomorphisms, Gow–Quinlan Kernel Bounds, and Lunardon–Polverino Maps |
| `SelfDualBasis` | 6 | Self-Dual Bases of Finite Field Extensions and the Seroussi–Lempel Theorem |
| `SelfDualPolynomial` | 26 | Involutive Conjugate-Reciprocal and Self-Dual Polynomials over Quadratic Finite Fields |
| `SmallFieldSieve` | 5 | Primitive Normal Basis Sieve Verification for Small Finite Fields |
| `SquarefreeCount` | 66 | Enumeration of Monic and Monic Squarefree Polynomials |
| `SubfieldLattice` | 39 | The Divisor Lattice of Intermediate Extensions and Relative Hilbert's Theorem 90 |
| `SumFree` | 17 | Sum-Free Functions, Zero-Sum Subspaces, and Carlet's Conjecture over Finite Fields |
| `SumFree/Basic` | 68 | Sum-Free Functions over Finite Vector Spaces and Carlet's Conjecture |
| `SumFree/Carlitz` | 41 | Skipped-Row Moore Determinants and Carlitz's Reciprocal Power-Sum Formula |
| `SumFree/DicksonMatrix` | 10 | Dickson Matrices, Moore Intertwining, and Cubic Shift Separation |
| `TraceAdjointEquiv` | 44 | Trace Adjoints, $\mathrm{\Gamma L}_2$-Equivalence, and Graph Stabilizers Over Finite Fields |
| `TraceDual` | 45 | Trace-Dual Reconstruction, Kernel Counting, and Linearized Composition Quotients |
| `TraceQuadraticForm` | 39 | Trace Quadratic Bilinear Forms over Finite Fields and Matrix Rank Bounds |
| `WarningTheorem` | 21 | Warning's Second Theorem on Polynomial Zero Loci over Finite Fields |
| `WilliamsCubic` | 8 | Characteristic-2 Cubic Root-Counting over Finite Fields (Williams's Criterion) |
| `WilliamsPolynomial` | 20 | Williams's Cubic Polynomial Sequence and Characteristic-2 Cubic Factorization |

### Scattered Linear Endomorphisms, Gow–Quinlan Kernel Bounds, and Lunardon–Polverino Maps

`PaperLib.FieldTheory.Finite.ScatteredLinearMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/ScatteredLinearMap.lean) · 36 public theorems · 7 definitions · 751 lines

For a field extension $E / F$, an $F$-linear endomorphism $f : E \to_F E$ is **scattered** (Blokhuis–Lavrauw 2000; Sheekey 2016) if $f(x) / x = f(y) / y$ ($x, y \in E^\times$) implies $x / y \in F$, and left or right $K$-partially scattered over an intermediate field $K$ (Longobardi–Zanella 2021) when the implication factors through $K$. Over finite fields, $f$ is scattered iff every point of the projective linear set $L_{U_f}$ has weight $1$, iff $|L_{U_f}| = (|E| - 1) / (|F| - 1)$, implying Sheekey's rank bound $\mathrm{rank}_F(a \cdot \mathrm{id}_E + b \cdot f) \ge [E : F] - 1$ for every nonzero $(a, b) \in E^2$. This module also establishes the Gow–Quinlan Frobenius kernel dimension bound and scatteredness of the classical pseudoregulus and Lunardon–Polverino families. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `LinearMap.IsScattered`, `LinearMap.IsLeftPartiallyScattered`, `LinearMap.IsRightPartiallyScattered`: scattered and left/right $K$-partially scattered $F$-linear endomorphisms of a field extension $E / F$.
- `FiniteField.frobeniusIterLinearMap`: the $k$-th iterated $|F|$-power Frobenius endomorphism $x \mapsto x^{|F|^k}$ as an $F$-linear map $E \to_F E$.
- `FiniteField.pseudoregulusLinearMap`, `FiniteField.lunardonPolverinoLinearMap`: the classical pseudoregulus ($x \mapsto x^{|F|^s}$) and Lunardon–Polverino ($x \mapsto x^{|F|^{[E : F] - (s \bmod [E : F])}} + \delta x^{|F|^s}$) families.

**Main results**

- `LinearMap.isScattered_iff_forall_mul`, `LinearMap.isScattered_iff_left_and_right`: multiplicative reformulations and intermediate-field decomposition of scatteredness.
- `LinearMap.isScattered_iff_forall_linearSetWeight_eq_one`, `LinearMap.isScattered_iff_ncard_linearSet_eq`: Blokhuis–Lavrauw weight-$1$ and maximum-cardinality characterizations of scattered endomorphisms.
- `LinearMap.finrank_ker_add_smul_le_one_of_isScattered`, `LinearMap.finrank_range_add_smul_ge_of_isScattered`: Sheekey's MRD pencil kernel and rank bounds.
- `FiniteField.eq_zero_of_forall_sum_frobeniusIter_eq_zero`, `FiniteField.finrank_ker_sum_frobeniusIter_le`: coefficient uniqueness and the Gow–Quinlan kernel dimension bound for $\sigma$-linearized operators $\sum_{i=0}^d a_i \sigma_{J i}$.
- `FiniteField.isScattered_pseudoregulusLinearMap`, `FiniteField.isScattered_lunardonPolverinoLinearMap`: scatteredness criteria for the pseudoregulus and Lunardon–Polverino families, together with concrete `ZMod 3` witnesses.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Self-Dual Bases of Finite Field Extensions and the Seroussi–Lempel Theorem

`PaperLib.FieldTheory.Finite.SelfDualBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SelfDualBasis.lean) · 6 public theorems · 1 definitions · 1,087 lines

This module develops self-dual bases for field extensions and proves the Seroussi–Lempel characterization of their existence over finite fields, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Self-dual bases (`Module.Basis.IsSelfDual`)**: an $F$-basis $b = (b_0, \dots, b_{m-1})$ of a field extension $E / F$ is self-dual when its trace Gram matrix `Algebra.traceMatrix F b` equals the identity matrix $I_m$, i.e., $\mathrm{Tr}_{E/F}(b_i b_j) = \delta_{i,j}$. Self-duality is preserved under basis reindexing, and with respect to a self-dual basis the field trace pairing $\mathrm{Tr}_{E/F}(xy)$ agrees with the standard dot product of coordinate vectors `b.equivFun x ⬝ᵥ b.equivFun y`.
2. **Seroussi–Lempel existence theorem (`FiniteField.exists_isSelfDualBasis_iff`)**: a finite field extension $E / F$ admits a self-dual $F$-basis if and only if either $|F|$ is even or both $|F|$ and $[E : F]$ are odd. The proof analyzes the Frobenius action on the discriminant $\Delta = \det(\sigma_j(v_i))$ in an algebraic closure of $E$, constructs orthonormal bases in characteristic $2$ by induction on non-alternating subspaces (handling isotropic orthogonal complements via rank-$3$ frame rotations), and normalizes diagonalized trace forms in odd characteristic using two-square representations over $\mathbb{F}_q$.
3. **Concrete separation witnesses**: $\mathbb{F}_9 / \mathbb{F}_3$ ($q = 3$ odd, $m = 2$ even) admits no self-dual basis, while $\mathbb{F}_4 / \mathbb{F}_2$ ($q = 2$ even) admits a self-dual basis.

**Main definitions**

- `Module.Basis.IsSelfDual`: predicate asserting `Algebra.traceMatrix F b = 1` for an $F$-basis `b : Module.Basis (Fin m) F E`.

**Main results**

- `Module.Basis.isSelfDual_iff`: unfolding equivalence `b.IsSelfDual F ↔ Algebra.traceMatrix F b = 1`.
- `Module.Basis.IsSelfDual.reindex`: invariance of self-duality under `Module.Basis.reindex`.
- `Module.Basis.IsSelfDual.trace_mul_eq_dotProduct`: trace-to-dot-product identity `Algebra.trace F E (x * y) = b.equivFun x ⬝ᵥ b.equivFun y`.
- `FiniteField.exists_isSelfDualBasis_iff`: Seroussi–Lempel (1980) necessary and sufficient condition for existence of a self-dual basis of a finite field extension $E / F$.
- `FiniteField.not_exists_isSelfDualBasis_zmod3_gf9`: nonexistence witness over $\mathbb{F}_3$ for $\mathrm{GaloisField}\,3\,2$.
- `FiniteField.exists_isSelfDualBasis_zmod2_gf4`: existence witness over $\mathbb{F}_2$ for $\mathrm{GaloisField}\,2\,2$.

**Literature-linked results**

- *theorem, exact match* — Seroussi–Lempel theorem: a finite field extension E / F admits a self-dual (trace-orthonormal) F-basis if and only if |F| is even or both |F| and [E : F] are odd. (3 declarations; Seroussi & Lempel 1980)

**Sources**: [Seroussi & Lempel 1980](https://doi.org/10.1137/0209059), *Factorization of Symmetric Matrices and Trace-Orthogonal Bases in Finite Fields*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Involutive Conjugate-Reciprocal and Self-Dual Polynomials over Quadratic Finite Fields

`PaperLib.FieldTheory.Finite.SelfDualPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SelfDualPolynomial.lean) · 26 public theorems · 4 definitions · 1,073 lines

Flags: 1 formalization caveat

This module develops the theory of conjugate-reciprocal polynomials $f \mapsto \tilde{f}$, $\sigma$-self-dual polynomials over fields equipped with an involutive automorphism $\sigma$, exact enumeration of monic $\sigma$-self-dual polynomials over quadratic finite fields $|E| = q^2$, and Zieve's permutation criterion for $X^r h(X^{q - 1})$ with self-dual $h$:

1. **Conjugate-reciprocal and $\sigma$-self-dual polynomials (`Polynomial.mapReverse`, `Polynomial.IsConjSelfDual`)**: for a ring endomorphism $\sigma : R \to R$ and $f \in R[X]$, `f.mapReverse σ := (f.map σ).reverse` reverses the $\sigma$-conjugated coefficients of $f$. Over a field $E$, `mapReverse` is multiplicative, satisfies `(f.mapReverse σ).eval x = x ^ f.natDegree * (f.map σ).eval x⁻¹` for $x \neq 0$ (and `x ^ f.natDegree * σ (f.eval x)` on the norm-one locus $x \, \sigma(x) = 1$), preserves degree and is involutive whenever $f(0) \neq 0$ and $\sigma$ is involutive. A polynomial $f \in E[X]$ is $\sigma$-self-dual (`Polynomial.IsConjSelfDual σ f`) if `f.mapReverse σ = C c * f` for some $c \neq 0$; any nonzero $\sigma$-self-dual polynomial has $f(0) \neq 0$ and $c \, \sigma(c) = 1$, and every product $\prod_{y \in Y} (X - y)$ with $y \, \sigma(y) = 1$ is $\sigma$-self-dual.
2. **Exact enumeration over $\mathbb{F}_{q^2}$ (`FiniteField.monicConjSelfDualSet`, `FiniteField.natCard_monicConjSelfDualSet`, `FiniteField.natCard_monicConjSelfDualSet_dvd`)**: when $|E| = q^2$ and $\sigma(a) = a^q$, the set of monic $\sigma$-self-dual polynomials of degree $t$ has cardinality $1$ for $t = 0$ and $(q + 1) q^{t - 1}$ for $t \ge 1$ (using multiplicative Hilbert's Theorem 90 at the middle coefficient when $t$ is even), and the subset divisible by $\prod_{y \in Y} (X - y)$ ($Y \subseteq \mu_{q + 1}(E)$) has cardinality $|\mathcal{M}_{t - |Y|}|$ for $|Y| \le t$ and $0$ for $|Y| > t$.
3. **Zieve's self-dual permutation criterion and binomial specialization**: for $|E| = q^2$, $r > 0$, and nonzero $\sigma$-self-dual $h \in E[X]$ coprime to $X^{q + 1} - 1$, the polynomial $X^r h(X^{q - 1})$ permutes $E$ if and only if $\gcd(r, q - 1) = 1$ and $\gcd(r - \deg h, q + 1) = 1$. Specializing to $h(X) = 1 + a X^l$ with $a^{q + 1} = 1$ and $l > 0$ shows that $X^r (1 + a X^{l (q - 1)})$ permutes $E$ if and only if $\gcd(r, q - 1) = 1$, $\gcd(r - l, q + 1) = 1$, and $(-a)^{(q + 1) / \gcd(q + 1, l)} \neq 1$.

**Main declarations**

- `Polynomial.mapReverse`, `Polynomial.mapReverse_def`, `Polynomial.mapReverse_zero`, `Polynomial.mapReverse_C`, `Polynomial.natDegree_mapReverse_le`, `Polynomial.coeff_mapReverse`, `Polynomial.mapReverse_mul`, `Polynomial.natDegree_mapReverse_of_coeff_zero_ne_zero`, `Polynomial.mapReverse_mapReverse_of_coeff_zero_ne_zero`, `Polynomial.mapReverse_C_mul`, `Polynomial.eval_mapReverse_of_ne_zero`, `Polynomial.eval_mapReverse_of_mul_map_eq_one`: conjugate-reciprocal polynomial and its degree, coefficient, multiplicative, and evaluation laws.
- `Polynomial.IsConjSelfDual`, `Polynomial.isConjSelfDual_iff`, `Polynomial.IsConjSelfDual.coeff_zero_ne_zero`, `Polynomial.IsConjSelfDual.norm_unit_eq_one`, `Polynomial.IsConjSelfDual.mul`, `Polynomial.mapReverse_X_sub_C_of_mul_map_eq_one`, `Polynomial.isConjSelfDual_X_sub_C`, `Polynomial.isConjSelfDual_prod_X_sub_C`: $\sigma$-self-dual polynomials, norm-one multiplier condition, multiplicative closure, and root-of-unity linear products.
- `FiniteField.monicConjSelfDualSet`, `FiniteField.natCard_monicConjSelfDualSet`, `FiniteField.natCard_monicConjSelfDualSet_dvd`: enumeration of monic $\sigma$-self-dual polynomials and divisibility-restricted subsets over $|E| = q^2$.
- `FiniteField.isPermutation_X_pow_mul_comp_X_pow_sub_one_of_isConjSelfDual_iff`, `FiniteField.isPermutation_X_pow_mul_one_add_C_mul_X_pow_sub_one_iff`: Zieve's self-dual permutation criterion and binomial specialization.

**Literature-linked results**

- *theorem, close match* — Zieve's permutation criterion for polynomials of the form X^r h(X^{q-1}) over F_{q^2} when h is conjugate-self-dual (mapping the norm-one subgroup to itself). (2 declarations; Zieve 2008)

**Sources**: [Zieve 2008](https://doi.org/10.1090/s0002-9939-08-09767-0), *On some permutation polynomials over $\mathbb {F}_q$ of the form $x^r h(x^{(q-1)/d})$*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Primitive Normal Basis Sieve Verification for Small Finite Fields

`PaperLib.FieldTheory.Finite.SmallFieldSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SmallFieldSieve.lean) · 5 public theorems · 11 definitions · 1,231 lines

This module defines the computable unfactored and factored Cohen--Huczynska sieve certificate checkers `PaperLib.FiniteField.unfactoredSieveCert` and `PaperLib.FiniteField.factoredSieveCert`, proves their soundness over arbitrary universe-polymorphic finite field extensions `E / F`, and verifies all `144` unfactored and `19` factored small-base, small-degree cases `(q, n)` below the Cohen--Huczynska asymptotic cutoff `n < nCut(q)` (excluding `(4, 3)`, `(3, 4)`, and `(5, 4)`), completely under standard Lean axioms.

**Main declarations**

- `PaperLib.FiniteField.unfactoredSieveCert`, `PaperLib.FiniteField.unfactoredSieveCert_def`, `PaperLib.FiniteField.exists_isMFree_and_isGFree_of_unfactoredSieveCert`: computable unfactored prime-count and polynomial-degree sieve certificate and its soundness.
- `PaperLib.FiniteField.factoredSieveCert`, `PaperLib.FiniteField.factoredSieveCert_def`, `PaperLib.FiniteField.exists_isMFree_and_isGFree_of_factoredSieveCert`: computable factored prime-list and polynomial-degree sieve certificate and its soundness (covering both nonempty and empty complementary irreducible sets `I₀`).
- `PaperLib.FiniteField.exists_isMFree_and_isGFree_of_small_base_small_finrank`: existence of a simultaneously `(|E| - 1)`-free and `(X^[E:F] - 1)`-free element for all `Nat.card F ≤ 24`, `3 ≤ Module.finrank F E < nCut(Nat.card F)`, excluding `(4, 3)`, `(3, 4)`, and `(5, 4)`.

**Sources**: [COHEN & HUCZYNSKA 2003](https://doi.org/10.1112/s0024610702003782), *THE PRIMITIVE NORMAL BASIS THEOREM – WITHOUT A COMPUTER*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Enumeration of Monic and Monic Squarefree Polynomials

`PaperLib.FieldTheory.Finite.SquarefreeCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SquarefreeCount.lean) · 66 public theorems · 8 definitions · 835 lines

Over any nontrivial finite semiring `R` of cardinality `q = Nat.card R`, there are `q ^ d` monic polynomials of natural degree `d`, parametrized by their lower-degree coefficients in `Fin d → R`. Over any field `K` (of arbitrary characteristic, including characteristic `2`), every monic polynomial `P ∈ K[X]` factors uniquely as `P = A ^ 2 * B` with `A, B` monic and `B` squarefree. Grouping this decomposition by `k = A.natDegree` over a finite field `K` yields the convolution identity `∑ k ∈ Finset.range (n / 2 + 1), q ^ k * monicSquarefreeCount K (n - 2 * k) = q ^ n`, from which telescoping the `k ≥ 1` tail establishes `monicSquarefreeCount K n = q ^ n - q ^ (n - 1)` for every `n ≥ 2` together with exact rational and real density formulas. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Polynomial.monicsOfDegree`, `Polynomial.monicDegreeCount`, `Polynomial.monicsFinset`, `Polynomial.monicsOfDegreeEquivFin`: the set, `Nat.card` count, canonical `Finset`, and lower-degree coefficient bijection `Fin d → R` for monic polynomials of natural degree `d`.
- `Polynomial.monicSquarefreesOfDegree`, `Polynomial.monicSquarefreeCount`, `Polynomial.monicSquarefreesFinset`: the set, `Nat.card` count, and canonical `Finset` of monic squarefree polynomials of natural degree `d` over a commutative semiring `R`.
- `Polynomial.monicSqMulSquarefreeEquiv`: degree-graded sigma equivalence between triples `(k, A, B)` with `A ∈ monicsOfDegree K k`, `B ∈ monicSquarefreesOfDegree K (n - 2 * k)` and `monicsOfDegree K n` via `(k, A, B) ↦ A ^ 2 * B`.

**Main results**

- `Polynomial.finite_monicsOfDegree`, `Polynomial.monicDegreeCount_eq_natCard_pow`, `Polynomial.monicDegreeCount_eq_card_pow`, `Polynomial.card_monicsFinset_eq_natCard_pow`, `Polynomial.card_monicsFinset_eq_card_pow`: finiteness and exact cardinality `q ^ d` over nontrivial semirings.
- `Polynomial.monicSquarefreesOfDegree_one_eq_monicsOfDegree`, `Polynomial.monicSquarefreesOfDegree_one`, `Polynomial.monicSquarefreeCount_one`: degree-`1` characterization over integral domains (`X + C a`, count `Nat.card R`).
- `Polynomial.existsUnique_monic_sq_mul_squarefree`, `Polynomial.Monic.two_mul_natDegree_add_natDegree_of_sq_mul_eq`: unique decomposition `P = A ^ 2 * B` with `A, B` monic and `B` squarefree over an arbitrary field `K`, and its degree identity `2 * A.natDegree + B.natDegree = P.natDegree`.
- `Polynomial.sum_natCard_pow_mul_monicSquarefreeCount`, `Polynomial.monicSquarefreeCount_add_natCard_pow_pred`, `Polynomial.monicSquarefreeCount_of_two_le`, `Polynomial.card_monicSquarefreesFinset_of_two_le`, `Polynomial.monicSquarefreeCount_eq_card_pow_sub_of_two_le`, `Polynomial.card_monicSquarefreesFinset_eq_card_pow_sub_of_two_le`: boundary counts, convolution identity, additive recurrence, and closed formula `q ^ n - q ^ (n - 1)` for `2 ≤ n`.
- `Polynomial.ratCast_monicSquarefreeCount_of_two_le`, `Polynomial.realCast_monicSquarefreeCount_of_two_le`, `Polynomial.ratCast_monicSquarefreeCount`, `Polynomial.realCast_monicSquarefreeCount`, `Polynomial.ratCast_monicSquarefreeCount_eq_card_of_two_le`, `Polynomial.realCast_monicSquarefreeCount_eq_card_of_two_le`, `Polynomial.ratCast_monicSquarefreeCount_eq_card`, `Polynomial.realCast_monicSquarefreeCount_eq_card`: multiplicative formulas in `ℚ` and `ℝ` both for `2 ≤ n` and uniformly for all `n : ℕ`.
- `Polynomial.monicSquarefreeCount_zmod_two_one`, `Polynomial.monicSquarefreeCount_zmod_two_one_ne_sub`, `Polynomial.monicSquarefreeCount_zmod_two_two`, `Polynomial.monicSquarefreeCount_zmod_three_three`, `Polynomial.monicDegreeCount_punit_one`, `Polynomial.monicDegreeCount_punit_one_ne_natCard_pow`, `Polynomial.X_sq_sub_one_mem_monicSquarefreesOfDegree_rat`, `Polynomial.X_sq_sub_one_notMem_monicIrreduciblesOfDegree_rat`, `Polynomial.X_sq_mem_monicsOfDegree_rat`, `Polynomial.X_sq_notMem_monicSquarefreesOfDegree_rat`: concrete finite-field evaluations and threshold/nontriviality/inclusion separation examples.

**Literature-linked results**

- *theorem, exact match* — Exact enumeration of monic squarefree polynomials of degree n ≥ 2 over F_q as q^n - q^{n-1} (density 1 - 1/q), proved via unique square-times-squarefree factorization. (7 declarations; Rosen 2002)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### The Divisor Lattice of Intermediate Extensions and Relative Hilbert's Theorem 90

`PaperLib.FieldTheory.Finite.SubfieldLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SubfieldLattice.lean) · 39 public theorems · 3 definitions · 679 lines

This module develops the intermediate-field lattice and relative trace/norm fiber theory of field extensions over finite fields, building directly on `Mathlib.FieldTheory.Finite.*`, `TauCeti.FieldTheory.Finite.Frobenius`, `TauCeti.FieldTheory.Finite.FrobeniusFixed`, `TauCeti.FieldTheory.Finite.EulerCriterion`, and `TauCeti.FieldTheory.Galois.FixedField`:

1. **Frobenius-power intermediate fields (`IntermediateField.frobeniusPow`)**: over any finite base field `K` of cardinality `q = Nat.card K` and any field extension `L / K` (not assumed finite), `IntermediateField.frobeniusPow K L d` is the intermediate field `{x : L | x ^ q ^ d = x}` fixed by the `d`-th iterate of the `q`-power Frobenius, with boundary identifications `frobeniusPow K L 0 = ⊤`, `frobeniusPow K L 1 = ⊥`, divisibility monotonicity `frobeniusPow_le_of_dvd`, and a concrete separation witness on `GaloisField 2 2` over `ZMod 2`.
2. **Frobenius characterization and degree rigidity (`IntermediateField.mem_iff_pow_natCard_pow_finrank`, `IntermediateField.le_iff_finrank_dvd`, `IntermediateField.eq_iff_finrank_eq`)**: when `L` is finite (without requiring a redundant `[Finite K]` binder when `K` does not appear through `frobeniusPow`), every intermediate field `E` of `L / K` equals `frobeniusPow K L [E : K]`, inclusion `E₁ ≤ E₂` is equivalent to `[E₁ : K] ∣ [E₂ : K]`, and intermediate fields are uniquely determined by their `K`-degrees (`IntermediateField.finrank_injective`).
3. **Divisor-lattice classification, `gcd`/`lcm` degree laws, and linear disjointness (`IntermediateField.intermediateFieldEquivDivisors`, `IntermediateField.finrank_inf_eq_gcd`, `IntermediateField.finrank_sup_eq_lcm`, `IntermediateField.linearDisjoint_iff_coprime`)**: for arbitrary `d : ℕ`, `frobeniusPow K L d = frobeniusPow K L (Nat.gcd d [L : K])` has degree `Nat.gcd d [L : K]` and cardinality `q ^ Nat.gcd d [L : K]`; `E ↦ [E : K]` and `d ↦ frobeniusPow K L d` define mutually inverse bijections between `IntermediateField K L` and `(Module.finrank K L).divisors` intertwining `≤` with divisibility; intersections and composita have degrees `gcd` and `lcm`; and `E₁.LinearDisjoint E₂` holds iff `Nat.Coprime [E₁ : K] [E₂ : K]`.
4. **Relative trace surjectivity and Frobenius Hilbert's Theorem 90 (`FiniteField.trace_surjective`, `FiniteField.trace_eq_zero_iff_exists_pow_natCard_sub`, `FiniteField.norm_eq_one_iff_exists_units_pow_natCard_sub_one`)**: for any field extension `L / K` with `L` finite, `Algebra.trace K L` is surjective with kernel of `K`-dimension `[L : K] - 1` and uniform trace fibers of size `q ^ ([L : K] - 1)`; additive Hilbert 90 identifies `ker(Tr_{L/K})` with the image of `y ↦ y ^ q - y` with fiber cardinality `q` on the kernel and `0` outside; and multiplicative Hilbert 90 identifies norm-one elements with `(q - 1)`-st powers of units in `Lˣ`, with nonzero norm fibers of size `(q ^ n - 1) / (q - 1)`.

**Main declarations**

- `IntermediateField.frobeniusPow`: the `d`-th Frobenius-power intermediate field `{x : L | x ^ Nat.card K ^ d = x}` over a finite field `K`.
- `IntermediateField.frobeniusPow_zero`, `IntermediateField.frobeniusPow_one`, `IntermediateField.frobeniusPow_le_of_dvd`: boundary evaluations at `0` and `1` and divisibility monotonicity.
- `IntermediateField.mem_iff_pow_natCard_pow_finrank`, `IntermediateField.frobeniusPow_finrank`, `IntermediateField.le_iff_finrank_dvd`, `IntermediateField.eq_iff_finrank_eq`, `IntermediateField.finrank_injective`: Frobenius characterization and degree rigidity of intermediate fields when `L` is finite.
- `IntermediateField.frobeniusPow_eq_gcd`, `IntermediateField.finrank_frobeniusPow`, `IntermediateField.natCard_frobeniusPow`, `IntermediateField.intermediateFieldEquivDivisors`, `IntermediateField.natCard_intermediateField`: general `gcd` degree/cardinality formulas and the order-preserving bijection with `(Module.finrank K L).divisors`.
- `IntermediateField.finrank_inf_eq_gcd`, `IntermediateField.finrank_sup_eq_lcm`, `IntermediateField.linearDisjoint_iff_coprime`: `gcd`/`lcm` degree laws and coprime-degree characterization of linear disjointness.
- `FiniteField.trace_surjective`, `FiniteField.finrank_ker_trace`, `FiniteField.natCard_ker_trace`, `FiniteField.natCard_trace_fiber`: surjectivity, kernel dimension, and uniform fiber cardinality of `Algebra.trace K L`.
- `FiniteField.trace_eq_zero_iff_exists_pow_natCard_sub`, `FiniteField.natCard_pow_natCard_sub_fiber`, `FiniteField.norm_eq_one_iff_exists_units_pow_natCard_sub_one`, `FiniteField.units_norm_eq_one_iff_exists_pow_natCard_sub_one`, `FiniteField.natCard_norm_fiber_of_ne_zero`: Frobenius additive and multiplicative Hilbert's Theorem 90 and exact fiber counts.

**Literature-linked results**

- *theorem, exact match* — Divisor-lattice classification of intermediate fields of finite field extensions via Frobenius fixed loci, together with exact trace and norm fiber cardinalities. (9 declarations; Lidl & Niederreiter 1997)
- *theorem, exact match* — Additive and multiplicative Hilbert's Theorem 90 for cyclic Frobenius extensions of finite fields (ker Tr = im(Frob - id) and ker N = im(Frob / id)). (3 declarations; Lang 2002)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Sum-Free Functions, Zero-Sum Subspaces, and Carlet's Conjecture over Finite Fields

`PaperLib.FieldTheory.Finite.SumFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SumFree.lean) · 17 public theorems · 4 definitions · 565 lines

This module develops foundational definitions and structural results for higher-order sum-free functions and zero-sum $\mathbb{F}_2$-subspaces over finite fields of characteristic $2$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Higher-order sum-free functions (`FiniteField.IsSumFreeOrder`) and zero-sum subspaces (`FiniteField.IsZeroSumSubspace`)**: formalizes $k$-th order sum-freedom via nonvanishing of pointwise sums over $k$-dimensional $\mathbb{F}_2$-affine subspaces and zero-sum $\mathbb{F}_2$-subspaces via vanishing of reciprocal sums $\sum_{0 \ne u \in E} u^{-1} = 0$, together with ring-isomorphism invariance and finiteness APIs.
2. **Affine coset reciprocal nonvanishing and zero-sum equivalence**: using the nodal subspace polynomial $P_E(X) = \prod_{u \in E} (X - u)$ (`Submodule.subspacePolynomial`) and its formal derivative in characteristic $2$, proves that for any $\mathbb{F}_2$-subspace $E$ of a characteristic-$2$ field $K$ and any $a \notin E$, $$\sum_{u \in E} (a + u)^{-1} = \frac{\prod_{0 \ne v \in E} v}{P_E(a)} \ne 0,$$ and deduces that the binary multiplicative inverse function $x \mapsto x^{-1}$ is not $k$-th order sum-free on $K$ if and only if $K$ contains a $k$-dimensional zero-sum subspace.
3. **Carlet's Conjecture (`FiniteField.CarletSumFreeConjecture`)**: states Carlet's open conjecture for `GaloisField 2 n` ($3 \le k \le n - 3$), its equivalent zero-sum subspace formulation, and boundary dimension results ($k = 1$ and $k = \dim_{\mathbb{F}_2}(K) \ge 2$).

**Main definitions**

- `FiniteField.IsSumFreeOrder`: $k$-th order sum-freedom of a map `f : K → K` over `ZMod 2`.
- `FiniteField.IsZeroSumSubspace`: zero-sum $\mathbb{F}_2$-linear subspaces $\sum_{u \in E} u^{-1} = 0$.
- `FiniteField.zmodLinearEquiv`: `ZMod 2`-linear equivalence induced by a ring isomorphism.
- `FiniteField.CarletSumFreeConjecture`: canonical open-conjecture predicate asserting that `x ↦ x⁻¹` on `GaloisField 2 n` is not $k$-th order sum-free for $3 \le k \le n - 3$.

**Main results**

- `FiniteField.isSumFreeOrder_iff_exists_add`: coset characterization of $k$-th order sum-freedom.
- `FiniteField.isZeroSumSubspace_iff_sum_ne_zero`, `FiniteField.isZeroSumSubspace_map_ringEquiv`: nonzero-element reciprocal sum characterization and ring-isomorphism invariance.
- `FiniteField.sum_inv_add_eq_div_eval_subspacePolynomial`, `FiniteField.sum_inv_add_ne_zero_of_notMem`: explicit affine coset reciprocity identity and nonvanishing off $E$.
- `FiniteField.not_isSumFreeOrder_inv_iff_exists_isZeroSumSubspace`, `FiniteField.carletSumFreeConjecture_iff_exists_isZeroSumSubspace`: zero-sum subspace characterization for $x \mapsto x^{-1}$ and Carlet's conjecture.
- `FiniteField.not_isZeroSumSubspace_of_finrank_eq_one`, `FiniteField.isSumFreeOrder_inv_one`, `FiniteField.isZeroSumSubspace_top_of_finrank_ge_two`: $1$-dimensional obstruction, $1$-st order sum-freedom of $x \mapsto x^{-1}$, and top-space zero-sum property in dimension $\ge 2$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Sum-Free Functions over Finite Vector Spaces and Carlet's Conjecture

`PaperLib.FieldTheory.Finite.SumFree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SumFree/Basic.lean) · 68 public theorems · 7 definitions · 969 lines

Flags: 3 formalization caveats · states conjecture(s)

Let $F$ be a field and let $V$ be a finite $F$-vector space. A map $f : V \to W$ into an additive commutative monoid $W$ is *$k$-th order sum-free* over $F$ (`PaperLib.AffineSubspace.IsSumFree F k f`) if $\sum_{x \in A} f(x) \neq 0$ for every nonempty $k$-dimensional $F$-affine subspace $A \subseteq V$. This module develops $k$-th order sum-free maps, their relation to almost perfect nonlinear (APN) maps (`Function.IsAPN`), reciprocal power maps $g_s(x) = (x^s)^{-1}$ ($0^{-1} = 0$), non-sum-free order sets $\mathcal{K}(E / F)$ and $\mathcal{K}_n$, and Carlet's binary inverse sum-freedom conjecture.

**Main declarations**

- `PaperLib.AffineSubspace.IsSumFree`, `PaperLib.AffineSubspace.isSumFree_iff_forall_submodule`, `PaperLib.AffineSubspace.isSumFree_comp_affineEquiv_iff`, `PaperLib.AffineSubspace.isSumFree_comp_linearEquiv_iff`, `PaperLib.AffineSubspace.isSumFree_comp_injective`, `PaperLib.AffineSubspace.isSumFree_of_finrank_lt`: $k$-th order sum-free maps, coset characterization, equivalence invariance, and dimension bound.
- `PaperLib.AffineSubspace.isSumFree_zero_iff`, `PaperLib.AffineSubspace.isSumFree_zmod_two_one_iff_injective`, `PaperLib.AffineSubspace.isSumFree_zmod_two_one_iff_bijective`, `PaperLib.AffineSubspace.isSumFree_zmod_two_two_iff_isAPN`, `PaperLib.AffineSubspace.isSumFree_finrank_iff`, `PaperLib.AffineSubspace.isSumFree_finrank_eval_iff_coeff_ne_zero`, `PaperLib.AffineSubspace.isSumFree_finrank_eval_iff_natDegree_eq`: characterizations at orders $0, 1, 2, \dim_F V$ and for polynomials over finite fields.
- `PaperLib.FiniteField.invPowFun`, `PaperLib.FiniteField.mulInvFun`, `PaperLib.FiniteField.invPowFun_eq_pow`, `PaperLib.FiniteField.mulInvFun_eq_pow`, `PaperLib.FiniteField.isSumFree_invPowFun_iff_of_algEquiv`: reciprocal power maps, monomial representations, and `AlgEquiv` invariance.
- `PaperLib.FiniteField.nonSumFreeOrders`, `PaperLib.FiniteField.nonSumFreeOrders_congr`, `PaperLib.FiniteField.binaryNonSumFreeOrders`, `PaperLib.FiniteField.nonSumFreeOrders_zmod_two_eq`, `PaperLib.FiniteField.binaryNonSumFreeOrders_two`: $q$-ary and binary non-sum-free order sets and canonical field-isomorphism transfer.
- `PaperLib.FiniteField.carletInverseSumFreeConjectureAt`, `PaperLib.FiniteField.carletInverseSumFreeConjecture`: Carlet's binary inverse sum-freedom conjecture at degree $n$ and for all odd $n \ge 7$.

**Literature-linked results**

- *conjecture, exact match* — Carlet's binary inverse sum-freedom conjecture asserting that for every odd n ≥ 7, the set of non-sum-free orders of x ↦ x⁻¹ on F_{2^n} over F_2 is {3, 4, ..., n - 3}. (3 declarations; Carlet 2024; Carlet & Hou 2025)
- *theorem, exact match* — Low-order and top-order characterizations of sum-freedom: 1st-order bijectivity, equivalence of 2nd-order sum-freedom over F_2 with almost perfect nonlinearity (APN), and top-order maximal-degree criterion. (10 declarations; Carlet 2025; Carlet 2024)
- *theorem, exact match* — Power-sum vanishing lemma over finite fields: ∑_{x ∈ F} x^i equals 0 for 0 ≤ i ≤ |F| - 2 and -1 for i = |F| - 1. (4 declarations; Lidl & Niederreiter 1994)

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Carlet 2025](https://doi.org/10.1007/s00145-025-09538-5), *Two Generalizations of Almost Perfect Nonlinearity*; [Carlet 2024](https://doi.org/10.1007/s10623-024-01531-6), *On the vector subspaces of F_{2^n} over which the multiplicative inverse function sums to zero*; [Carlet & Hou 2025](https://doi.org/10.1007/s10623-025-01712-x), *More on the sum-freedom of the multiplicative inverse function*


### Skipped-Row Moore Determinants and Carlitz's Reciprocal Power-Sum Formula

`PaperLib.FieldTheory.Finite.SumFree.Carlitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SumFree/Carlitz.lean) · 41 public theorems · 4 definitions · 1,371 lines

Flags: 4 formalization caveats

Let $F$ be a finite field of cardinality $q := |F|$ and let $R$ be a commutative $F$-algebra. For $k \ge 0$, $0 \le i \le k$, and $x = (x_0, \dots, x_{k-1}) \in R^k$, the $i$-th skipped-row Frobenius Moore matrix $\mathrm{M}_{q, k, i}(x)$ omits the $q^i$-th Frobenius power row from the $(k + 1) \times k$ tower $(x_c^{q^r})_{0 \le r \le k,\, 0 \le c < k}$, with determinant $\Delta_{q, i}(x) = \det(\mathrm{M}_{q, k, i}(x))$.

**Main declarations**

- `PaperLib.Matrix.frobeniusMooreSkipMatrix`, `PaperLib.Matrix.frobeniusMooreSkipDet`, `PaperLib.RingHom.map_frobeniusMooreSkipDet`, `PaperLib.MvPolynomial.mooreSkipDetPoly`, `PaperLib.MvPolynomial.aeval_mooreSkipDetPoly`: skipped-row Frobenius Moore matrices, determinants, and universal polynomials.
- `PaperLib.Matrix.frobeniusMooreSkipMatrix_last`, `PaperLib.Matrix.frobeniusMooreSkipDet_last`, `PaperLib.Matrix.frobeniusMooreSkipDet_zero`, `PaperLib.Matrix.frobeniusMooreSkipMatrix_mul`, `PaperLib.Matrix.frobeniusMooreSkipDet_mul`, `PaperLib.Matrix.frobeniusMooreDet_cons`, `PaperLib.Matrix.frobeniusMooreDet_eq_prod_linearForms`, `PaperLib.FiniteField.linearIndependent_iff_frobeniusMooreDet_ne_zero`, `PaperLib.Matrix.prod_add_smul_mul_frobeniusMooreDet`, `PaperLib.Matrix.prod_add_smul_eq_frobeniusMooreDet_div`, `PaperLib.Submodule.eval_subspacePolynomial_span_range_eq_frobeniusMooreDet_div`: boundary identities, column equivariance, Laplace cofactor expansion, linear independence criterion, and subspace product formulas.
- `PaperLib.FiniteField.carlitzIndexFinset`, `PaperLib.FiniteField.sum_inv_add_smul_eq_frobeniusMooreSkipDet_zero_div`, `PaperLib.FiniteField.carlitz_sum_inv_pow_succ_eq`, `PaperLib.FiniteField.carlitz_sum_inv_pow_succ_fractionRing_eq`, `PaperLib.FiniteField.sum_inv_pow_add_smul_eq_pow_of_le_card_sub_one`, `PaperLib.FiniteField.sum_inv_pow_add_smul_ne_zero_of_le_card_sub_one`, `PaperLib.FiniteField.sum_erase_zero_inv_pow_smul_eq_zero_of_lt`, `PaperLib.FiniteField.sum_filter_mem_inv_pow_eq_zero_of_lt`, `PaperLib.FiniteField.sum_erase_zero_inv_pow_card_sub_one_eq`, `PaperLib.FiniteField.sum_filter_mem_inv_pow_card_sub_one_eq_of_basis`: Carlitz's reciprocal power-sum formula and subspace reciprocal power-sum identities.

**Literature-linked results**

- *theorem, exact match* — Moore's factorization of the q-Moore determinant into linear forms, the F-linear independence criterion, and Moore-determinant quotient evaluation of subspace polynomials. (6 declarations; Moore 1896; Lidl & Niederreiter 1994)
- *theorem, exact match* — Skipped-row Moore determinants and Carlitz's generating-series identity for reciprocal power sums over affine cosets y + span_F(x), together with the pure-power collapse for 1 ≤ s ≤ q - 1. (9 declarations; Carlitz 1935; Carlet & Hou 2025)
- *theorem, exact match* — Vanishing of punctured-subspace reciprocal power sums for 1 ≤ s &lt; q - 1 and the canonical s = q - 1 formula relating ∑_{0 ≠ u ∈ E} u^{-(q-1)} to the skipped-row Moore determinant Δ_{q,1}(v). (6 declarations; Carlet & Hou 2025; Carlitz 1935)

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Carlitz 1935](https://doi.org/10.1215/s0012-7094-35-00114-4), *On certain functions connected with polynomials in a Galois field*; [Moore 1896](https://doi.org/10.1090/s0002-9904-1896-00337-2), *A two-fold generalization of Fermat's theorem*; [Carlet & Hou 2025](https://doi.org/10.1007/s10623-025-01712-x), *More on the sum-freedom of the multiplicative inverse function*


### Dickson Matrices, Moore Intertwining, and Cubic Shift Separation

`PaperLib.FieldTheory.Finite.SumFree.DicksonMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/SumFree/DicksonMatrix.lean) · 10 public theorems · 0 definitions · 410 lines

Let $F$ be a finite field of cardinality $q := \lvert F \rvert$ and let $E / F$ be a finite field extension of degree $n := [E : F]$. Associated to a coefficient tuple $c = (c_0, \dots, c_{n-1}) \in E^n$ is the $q$-linearized polynomial operator $L_c(x) = \sum_{j=0}^{n-1} c_j x^{q^j}$ and the $n \times n$ (right-shifted) Dickson matrix `PaperLib.FiniteField.dicksonMatrix q c` from `PaperLib.FieldTheory.Finite.PlanarFunction.DicksonMatrix`: $$D_{q, n}(c) = \bigl(c_{j - i}^{q^i}\bigr)_{0 \le i, j &lt; n}.$$

**Main declarations**

- `PaperLib.FiniteField.dicksonMatrix_zero_row`, `PaperLib.FiniteField.map_dicksonMatrix`: initial-row and semiring-homomorphism functoriality for `PaperLib.FiniteField.dicksonMatrix`.
- `PaperLib.Matrix.dicksonMatrix_mul_frobeniusMooreMatrix`, `PaperLib.Matrix.frobeniusMooreDet_sum_pow_card`: fundamental factorization of $D_{|F|, n}(c) \cdot \mathrm{M}_{|F|, n}(v)$ and determinant multiplicativity for `Matrix.frobeniusMooreDet` over degree-$n$ field extensions.
- `PaperLib.MvPolynomial.aeval_mooreDetPoly`: evaluation of `MvPolynomial.mooreDetPoly` to `Matrix.frobeniusMooreDet`.
- `PaperLib.FiniteField.bijective_sum_pow_card_iff_det_dicksonMatrix_ne_zero`, `PaperLib.FiniteField.bijective_sum_pow_card_finrank_iff_det_dicksonMatrix_ne_zero`: Dickson's linearized bijectivity criterion in explicit summation form.
- `PaperLib.FiniteField.exists_root_cubic_of_finrank_zmod_two_eq_three`, `PaperLib.FiniteField.exists_galoisField_two_three_root_cubic`, `PaperLib.FiniteField.dicksonMatrix_leftShift_separation`: cubic root inhabitation over degree-$3$ extensions of $\mathbb{F}_2$ and two-way separation between `PaperLib.FiniteField.dicksonMatrix` and the left-shifted Frobenius matrix.

**Literature-linked results**

- *theorem, close match* — Evaluation of the universal Moore determinant polynomial MvPolynomial.mooreDetPoly at a tuple in a commutative F-algebra recovers Matrix.frobeniusMooreDet. (1 declaration; Moore 1896; Lidl & Niederreiter 1994)
- *theorem, exact match* — Initial-row and functoriality laws for PaperLib.FiniteField.dicksonMatrix, Frobenius Moore matrix intertwining D_q(c) M_q(v) = M_q(L_c(v)), Dickson's determinant criterion for bijectivity of linearized maps, and cubic binary shift-direction separation. (7 declarations; Dickson 1896; Wu & Liu 2013; Lidl & Niederreiter 1994)

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Wu & Liu 2013](https://doi.org/10.1016/j.ffa.2013.03.003), *Linearized polynomials over finite fields revisited*; [Csajbók, Marino, Polverino & Zullo 2018](https://doi.org/10.1016/j.ffa.2018.11.009), *A characterization of linearized polynomials with maximum kernel*; [Moore 1896](https://doi.org/10.1090/s0002-9904-1896-00337-2), *A two-fold generalization of Fermat's theorem*; [Dickson 1896](https://doi.org/10.2307/1967217), *The Analytic Representation of Substitutions on a Power of a Prime Number of Letters with a Discussion of the Linear Group*


### Trace Adjoints, $\mathrm{\Gamma L}_2$-Equivalence, and Graph Stabilizers Over Finite Fields

`PaperLib.FieldTheory.Finite.TraceAdjointEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/TraceAdjointEquiv.lean) · 44 public theorems · 9 definitions · 837 lines

For a field extension $E / F$ with $E$ finite, `Algebra.trace F E` identifies $E$ with `Module.Dual F E` and defines the trace adjoint `f.traceAdjoint : E →ₗ[F] E` of every $F$-linear endomorphism $f : E \to_F E$. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Trace self-duality and trace adjoints**: nondegeneracy and bijectivity of `Algebra.traceForm F E`, the canonical `F`-linear equivalence `FiniteField.traceDualEquiv`, the trace adjoint `LinearMap.traceAdjoint`, involutive anti-automorphism laws on `E →ₗ[F] E`, and the explicit Frobenius-monomial adjoint formula.
2. **Projective linear-set invariance**: equality of point weights $w_{G_{f^\top}}(P) = w_{G_f}(P)$ and projective $F$-linear sets $L_{G_{f^\top}} = L_{G_f}$ in $\mathbb{P}_E(E \times E)$ via trace-symplectic orthogonality.
3. **Planar $\mathrm{\Gamma L}_2(E)$-equivalence and adjoint invariance**: the semilinear action `LinearMap.semilinearVecMap` of $\mathrm{GL}_2(E) \rtimes \mathrm{Aut}(E)$ on $E \times E$, `LinearMap.GammaLEquiv`, its pointwise functional-equation and prime-subfield Frobenius characterizations, and preservation of $\mathrm{\Gamma L}_2(E)$-equivalence under trace adjoints.
4. **Graph stabilizers, $\mathrm{\Gamma L}$-classes, and separations**: the $2 \times 2$ matrix graph stabilizer subring `LinearMap.graphStabilizer`, ring-isomorphism and cardinality invariance under `LinearMap.GammaLEquiv`, the $\mathrm{\Gamma L}$-class count `Projectivization.gammaLClass`, and explicit separations over `GaloisField 3 2` / `ZMod 3`.

**Main definitions**

- `FiniteField.traceDualEquiv`: canonical $F$-linear isomorphism `E ≃ₗ[F] Module.Dual F E` induced by `Algebra.traceForm F E`.
- `LinearMap.traceAdjoint`: the trace adjoint $f^\top : E \to_F E$ of $f : E \to_F E$.
- `LinearMap.semilinearVecMap`: natural planar semilinear map $\Psi_{M, \tau} : E \times E \to E \times E$.
- `LinearMap.GammaLEquiv`: $\mathrm{\Gamma L}_2(E)$-equivalence of $F$-linear endomorphisms via $\Psi_{M, \tau}(G_f) = G_g$.
- `LinearMap.graphStabilizer`: the $2 \times 2$ matrix graph stabilizer subring of `f`.
- `LinearMap.GammaLEquiv.graphStabilizerRingEquiv`: induced ring isomorphism between graph stabilizers of $\mathrm{\Gamma L}_2(E)$-equivalent endomorphisms.
- `Projectivization.gammaLClass`: the $\mathrm{\Gamma L}$-class count of a subset $L \subseteq \mathbb{P}_E(E \times E)$.

**Main results**

- `FiniteField.bijective_traceForm`, `LinearMap.trace_mul_traceAdjoint`, `LinearMap.eq_traceAdjoint_iff`: bijectivity of the trace pairing and uniqueness of `LinearMap.traceAdjoint`.
- `LinearMap.traceAdjoint_id`, `LinearMap.traceAdjoint_zero`, `LinearMap.traceAdjoint_add`, `LinearMap.traceAdjoint_neg`, `LinearMap.traceAdjoint_sub`, `LinearMap.traceAdjoint_smul`, `LinearMap.traceAdjoint_comp`, `LinearMap.traceAdjoint_traceAdjoint`: involutive $F$-linear anti-automorphism laws for `LinearMap.traceAdjoint`.
- `LinearMap.traceAdjoint_apply_of_forall_pow`, `LinearMap.traceAdjoint_monomial_pow`, `LinearMap.traceAdjoint_monomial_pow_of_le`: Frobenius-monomial adjoint formulas.
- `LinearMap.linearSetWeight_graph_traceAdjoint`, `LinearMap.linearSet_graph_traceAdjoint`: projective weight and linear-set invariance $L_{G_{f^\top}} = L_{G_f}$.
- `LinearMap.semilinearVecMap_comp`, `LinearMap.bijective_semilinearVecMap`, `LinearMap.equivalence_gammaLEquiv`, `LinearMap.gammaLEquiv_iff_forall`, `LinearMap.gammaLEquiv_iff_exists_pow_ringChar`, `LinearMap.GammaLEquiv.traceAdjoint`: composition/bijectivity of $\Psi_{M, \tau}$, equivalence laws, finite-field functional characterizations, and adjoint invariance under $\mathrm{\Gamma L}_2(E)$-equivalence.
- `LinearMap.GammaLEquiv.natCard_graphStabilizer_eq`, `Projectivization.two_le_gammaLClass_of_not_gammaLEquiv`, `Projectivization.two_le_gammaLClass_of_not_gammaLEquiv_traceAdjoint`: stabilizer cardinality invariance and lower bounds on $\mathrm{\Gamma L}$-class counts.
- `LinearMap.traceAdjoint_frobenius_galoisField_three_two`, `LinearMap.zero_gammaLEquiv_id_galoisField_three_two`, `LinearMap.not_frobenius_gammaLEquiv_id_galoisField_three_two`: separations over `GaloisField 3 2` / `ZMod 3`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Trace-Dual Reconstruction, Kernel Counting, and Linearized Composition Quotients

`PaperLib.FieldTheory.Finite.TraceDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/TraceDual.lean) · 45 public theorems · 3 definitions · 749 lines

This module develops trace-dual functional representation, finite-field linear-combination kernel counting, the field-trace linearized polynomial, subspace-polynomial derivatives and image dimensions, and linearized composition quotients over finite fields, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Trace-dual reconstruction and functional representation (`PaperLib.Module.Basis.sum_trace_mul_smul_traceDual`, `PaperLib.Module.Basis.sum_smul_trace_mul_traceDual`, `PaperLib.Module.Basis.eq_sum_traceDual_of_trace_mul_eq`, `PaperLib.Algebra.traceFormLinearEquiv`, `PaperLib.Algebra.traceTupleRepr`, `PaperLib.Algebra.exists_coeffs_trace_mul_eq`)**: for any finite separable field extension $F / B$ and any finite basis $b$ of $F$ over $B$, every element $x \in F$ reconstructs from its trace pairings against $b$ along the trace-dual basis `b.traceDual`. Packaging the pairing $x \mapsto \mathrm{Tr}_{F/B}(\theta x)$ with the explicit trace-dual inverse gives a linear isomorphism `PaperLib.Algebra.traceFormLinearEquiv B F : F ≃ₗ[B] Module.Dual B F`, unique trace representation for arbitrary $B$-linear functionals and tuple-valued maps `PaperLib.Algebra.traceTupleRepr`, and an annihilator-span coefficient representation for trace functionals.
2. **Finite-field linear-combination kernel counting (`PaperLib.Fintype.finrank_ker_linearCombination_add_finrank_span`, `PaperLib.Fintype.natCard_ker_linearCombination_mul_natCard_span`, `PaperLib.Fintype.natCard_ker_linearCombination_eq_pow_sub`, `PaperLib.Fintype.exists_ne_zero_linearCombination_eq_zero_of_finrank_lt`)**: rank–nullity and cardinality laws for `Fintype.linearCombination K v` over any field (resp. finite field) $K$.
3. **Field-trace linearized polynomial and subspace polynomial image dimension (`PaperLib.FiniteField.traceLinearizedPoly`, `PaperLib.Submodule.coeff_one_subspacePolynomial`, `PaperLib.Submodule.coeff_one_subspacePolynomial_ne_zero`, `PaperLib.Submodule.finrank_ker_evalLinearMap_subspacePolynomial`, `PaperLib.Submodule.finrank_range_evalLinearMap_subspacePolynomial`)**: reusing `Polynomial.tracePoly`, `PaperLib.FiniteField.traceLinearizedPoly B F` is the $|B|$-linearized lift $\sum_{i = 0}^{[F:B] - 1} X^{|B|^i} \in F[X]$ evaluating to $\mathrm{algebraMap}\,B\,F\,(\mathrm{Tr}_{F/B}(x))$, with degree $|B|^{[F:B] - 1}$, monicity, first coefficient $1$, and image $\mathrm{range}(\mathrm{algebraMap}\,B\,F)$ of $B$-dimension $1$. For any finite-dimensional $F$-subspace $W \subseteq K$, $P_W'(X) = \mathrm{C}(\mathrm{coeff}_1\,P_W)$ with $\mathrm{coeff}_1\,P_W \neq 0$, and the $F$-linear evaluation map of $P_W$ has kernel $W$ and image of $F$-dimension $[K : F] - \dim_F W$.
4. **Linearized composition quotients (`PaperLib.Polynomial.IsQLinearized.divByMonic_comp_C_mul`, `PaperLib.Polynomial.IsQLinearized.eval_divByMonic_comp_C_mul_of_eval_eq_zero`)**: for any $|F|$-linearized polynomial $L$ and monic $Q$, $Q$ divides $L \circ (u Q)$ and at every root $a$ of $Q$ the quotient $((L \circ (u Q)) /ₘ Q)(a)$ equals $\mathrm{coeff}_1(L) \cdot u$.

**Main definitions**

- `PaperLib.Algebra.traceFormLinearEquiv`: the $B$-linear isomorphism $F \simeq_B \mathrm{Hom}_B(F, B)$ induced by $(x, y) \mapsto \mathrm{Tr}_{F/B}(x y)$ with explicit trace-dual inverse.
- `PaperLib.Algebra.traceTupleRepr`: trace representative in $F$ for the $k$-th coordinate of a $B$-linear map $F \to_B (\sigma \to B)$.
- `PaperLib.FiniteField.traceLinearizedPoly`: the $|B|$-linearized trace polynomial $\sum_{i = 0}^{[F:B] - 1} X^{|B|^i} \in F[X]$.

**Main results**

- `PaperLib.Module.Basis.sum_trace_mul_smul_traceDual`, `PaperLib.Module.Basis.sum_smul_trace_mul_traceDual`, `PaperLib.Module.Basis.eq_sum_traceDual_of_trace_mul_eq`, `PaperLib.Algebra.existsUnique_trace_mul_eq`, `PaperLib.Algebra.trace_traceTupleRepr_mul`, `PaperLib.Algebra.exists_coeffs_trace_mul_eq`: trace-dual reconstruction, functional representation, and trace-annihilator linear dependence.
- `PaperLib.Fintype.finrank_ker_linearCombination_add_finrank_span`, `PaperLib.Fintype.natCard_ker_linearCombination_mul_natCard_span`, `PaperLib.Fintype.natCard_ker_linearCombination_eq_pow_sub`, `PaperLib.Fintype.exists_ne_zero_linearCombination_eq_zero_of_finrank_lt`: linear-combination kernel dimension and cardinality laws.
- `PaperLib.FiniteField.eval_traceLinearizedPoly_eq_algebraMap_trace`, `PaperLib.FiniteField.natDegree_traceLinearizedPoly`, `PaperLib.FiniteField.monic_traceLinearizedPoly`, `PaperLib.FiniteField.coeff_one_traceLinearizedPoly`, `PaperLib.FiniteField.finrank_range_evalLinearMap_traceLinearizedPoly`, `PaperLib.FiniteField.finrank_ker_evalLinearMap_traceLinearizedPoly`: evaluation, degree, monicity, image, and kernel dimensions of `traceLinearizedPoly`.
- `PaperLib.Submodule.derivative_subspacePolynomial`, `PaperLib.Submodule.coeff_one_subspacePolynomial`, `PaperLib.Submodule.coeff_one_subspacePolynomial_ne_zero`, `PaperLib.Submodule.ker_evalLinearMap_subspacePolynomial`, `PaperLib.Submodule.finrank_ker_evalLinearMap_subspacePolynomial`, `PaperLib.Submodule.finrank_range_evalLinearMap_subspacePolynomial`: subspace polynomial derivative, nonvanishing linear coefficient, and kernel/image dimensions.
- `PaperLib.Polynomial.IsQLinearized.comp_C_mul_eval_zero`, `PaperLib.Polynomial.IsQLinearized.dvd_comp_C_mul`, `PaperLib.Polynomial.IsQLinearized.modByMonic_comp_C_mul`, `PaperLib.Polynomial.IsQLinearized.divByMonic_comp_C_mul`, `PaperLib.Polynomial.IsQLinearized.eval_divByMonic_comp_C_mul_of_eval_eq_zero`, `PaperLib.Submodule.eval_divByMonic_comp_C_mul_subspacePolynomial`, `PaperLib.FiniteField.eval_divByMonic_traceLinearizedPoly_comp_C_mul_subspacePolynomial`: linearized composition quotients and root evaluation identities.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Trace Quadratic Bilinear Forms over Finite Fields and Matrix Rank Bounds

`PaperLib.FieldTheory.Finite.TraceQuadraticForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/TraceQuadraticForm.lean) · 39 public theorems · 5 definitions · 836 lines

Given a prime $p$, a field extension $F / \mathbb{F}_p$ (`[Fact p.Prime]`, `[Algebra (ZMod p) F]`), and a coefficient tuple $c : \mathrm{Fin}\,(d + 1) \to F$, this module constructs the $\mathbb{F}_p$-bilinear trace quadratic form \[ B_c(x, y) := 2^{-1}\,\mathrm{Tr}_{F/\mathbb{F}_p}\!\left( \sum_{i=0}^{d} c_i \left(x^{p^i} y + x y^{p^i}\right) \right) \] and its symmetric Gram matrix $M_c \in M_\iota(\mathbb{F}_p)$ with respect to an $\mathbb{F}_p$-basis of $F$, and establishes the Delsarte--McEliece / trace-quadratic rank lower bound when $p \ne 2$ and $F$ is finite. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FiniteField.traceQuadBilin`, `FiniteField.traceQuadBilinLinearMap`: symmetric $\mathbb{F}_p$-bilinear trace quadratic form and its $\mathbb{F}_p$-linear dependence on $c$.
- `FiniteField.traceQuadMatrix`, `FiniteField.traceQuadMatrixLinearMap`: basis Gram matrix and its $\mathbb{F}_p$-linear dependence on $c$.

**Main results**

- `LinearMap.BilinForm.rank_toMatrix_eq_card_sub_finrank_ker`, `FiniteField.rank_traceQuadMatrix`, `FiniteField.rank_traceQuadMatrix_eq_finrank_sub`, `FiniteField.rank_traceQuadMatrix_le_finrank`: bilinear-form matrix rank / kernel dimension identity and upper bound.
- `FiniteField.traceQuadBilin_isSymm`, `FiniteField.traceQuadBilin_of_two_eq`, `FiniteField.traceQuadBilin_self`, `FiniteField.traceQuadMatrix_isSymm`, `FiniteField.dotProduct_traceQuadMatrix_mulVec_left_right`, `FiniteField.dotProduct_traceQuadMatrix_mulVec`: symmetry, characteristic-$2$ collapse, and evaluation identities.
- `FiniteField.trace_pow_prime_eq`, `FiniteField.trace_pow_prime_pow_eq`, `FiniteField.finrank_ker_traceQuadBilin_le`, `FiniteField.sub_le_rank_traceQuadMatrix`, `FiniteField.sub_four_le_rank_traceQuadMatrix`: Frobenius invariance of trace, kernel dimension upper bound $\le 2d$, and rank lower bound $[F : \mathbb{F}_p] - 2d$.
- `FiniteField.traceQuadMatrix_ne_zero_of_ne_zero`, `FiniteField.traceQuadBilin_ne_zero_of_ne_zero`, `FiniteField.traceQuadMatrix_eq_zero_iff`, `FiniteField.traceQuadMatrix_injective`, `FiniteField.traceQuadBilin_injective`, `FiniteField.natCard_range_traceQuadMatrix`: injectivity and exact image cardinality when $2 d < [F : \mathbb{F}_p]$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Warning's Second Theorem on Polynomial Zero Loci over Finite Fields

`PaperLib.FieldTheory.Finite.WarningTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/WarningTheorem.lean) · 21 public theorems · 2 definitions · 875 lines

This module proves Ewald Warning's second theorem on the cardinality of common zero loci of multivariate polynomial systems over finite fields, unconditionally under standard Lean axioms.

**Main results**

- `MvPolynomial.totalDegree_aeval_le_of_forall_le_one`: pulling back a multivariate polynomial along a family of polynomials of total degree at most `1` does not increase `totalDegree`.
- `MvPolynomial.pow_sub_le_natCard_solutions_of_sum_lt`, `MvPolynomial.pow_sub_le_card_solutions_of_sum_lt`: Warning's second theorem for finite families indexed by `s : Finset ι` (`Nat.card` and `Fintype.card` formulations).
- `MvPolynomial.pow_sub_le_card_solutions_of_fintype_sum_lt`, `MvPolynomial.pow_sub_le_natCard_solutions_of_fintype_sum_lt`, `MvPolynomial.pow_sub_le_card_solutions_of_constantCoeff_eq_zero`, `MvPolynomial.pow_sub_le_natCard_solutions_of_constantCoeff_eq_zero`, `MvPolynomial.pow_sub_le_card_solutions`, `MvPolynomial.pow_sub_le_natCard_solutions`, `MvPolynomial.pow_sub_le_card_solutions_of_add_lt`, `MvPolynomial.pow_sub_le_natCard_solutions_of_add_lt`: `Fintype`-indexed, zero-constant-term, unary, and binary specializations.
- `MvPolynomial.zpow_sub_le_card_solutions_of_sum_le`, `MvPolynomial.zpow_sub_le_card_solutions_of_totalDegree_le`, `MvPolynomial.zpow_sub_le_fintypeCard_solutions_of_totalDegree_le`, `MvPolynomial.zpow_sub_le_card_solutions_of_constantCoeff_eq_zero`: uniform `zpow` lower bounds `(Nat.card K : R) ^ ((Nat.card σ : ℤ) - (d : ℤ))` in a strict linearly ordered semifield `R` (such as `ℚ` or `ℝ`) for arbitrary degree bounds `d : ℕ`.
- `MvPolynomial.sum_totalDegree_X_castLE`, `MvPolynomial.natCard_solutions_X_castLE`, `MvPolynomial.card_solutions_X_castLE`, `MvPolynomial.card_solutions_sum_sq_fin_three_zmod_three`, `MvPolynomial.card_solutions_indef_quad_fin_three_zmod_three`, `MvPolynomial.card_solutions_sum_sq_fin_two_zmod_three`: coordinate-hyperplane sharpness for all `d ≤ n` and concrete quadratic witnesses over `ZMod 3`.

**Sources**: [Warning 1935](https://doi.org/10.1007/bf02940715), *Bemerkung zur vorstehenden Arbeit von Herrn Chevalley*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Characteristic-2 Cubic Root-Counting over Finite Fields (Williams's Criterion)

`PaperLib.FieldTheory.Finite.WilliamsCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/WilliamsCubic.lean) · 8 public theorems · 0 definitions · 818 lines

This module establishes Williams's cubic root-counting trichotomy over finite fields of characteristic $2$ and cardinality $2^n$ ($n \ge 1$) for depressed cubics $X^3 + X + a$ ($a \neq 0$), building directly on `PaperLib.FieldTheory.Finite.WilliamsPolynomial` and `PaperLib.FieldTheory.Finite.QuadraticWalsh`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Frobenius equivariance of `Polynomial.williamsPoly`**: over any commutative semiring $R$ of characteristic $2$, evaluating `williamsPoly k` commutes with squaring (`FiniteField.eval_williamsPoly_pow_two`) and with $2^r$-th powers (`FiniteField.eval_williamsPoly_pow_two_pow`).
2. **Williams's characteristic-$2$ cubic root-counting trichotomy**: over any finite field $K$ of characteristic $2$ and cardinality $2^n$ ($n \ge 1$), for every $a \neq 0$ in $K$, the multiset `(X ^ 3 + X + C a : K[X]).roots` satisfies:
- `(X ^ 3 + X + C a : K[X]).roots.card = 1` iff `relTrace 2 1 n (a⁻¹ + 1) = 1` (and, given `[Algebra (ZMod 2) K]`, iff `Algebra.trace (ZMod 2) K (a⁻¹ + 1) = 1`);
- `(X ^ 3 + X + C a : K[X]).roots.card = 3` iff `(williamsPoly n).eval a = 0`;
- `(X ^ 3 + X + C a : K[X]).roots.card = 0` iff `relTrace 2 1 n (a⁻¹ + 1) ≠ 1 ∧ (williamsPoly n).eval a ≠ 0` (and, given `[Algebra (ZMod 2) K]`, iff `Algebra.trace (ZMod 2) K (a⁻¹ + 1) ≠ 1 ∧ (williamsPoly n).eval a ≠ 0`).
3. **Irreducibility criterion at $a = 1$**: when $|K| = 2^m$ and $3 \nmid m$, the equation $z^3 + z + 1 = 0$ has no solution in $K$ (`FiniteField.no_roots_X_cube_add_X_add_one_of_not_dvd`).

**Main results**

- `FiniteField.eval_williamsPoly_pow_two`, `FiniteField.eval_williamsPoly_pow_two_pow`: Frobenius equivariance of `Polynomial.williamsPoly` in characteristic $2$.
- `FiniteField.card_roots_X_cube_add_X_add_C_eq_one_iff`, `FiniteField.card_roots_X_cube_add_X_add_C_eq_one_iff_trace`: unique-root criterion for $X^3 + X + a$ over $\mathbb{F}_{2^n}$.
- `FiniteField.card_roots_X_cube_add_X_add_C_eq_three_iff`: three-distinct-roots criterion $p_n(a) = 0$.
- `FiniteField.card_roots_X_cube_add_X_add_C_eq_zero_iff`, `FiniteField.card_roots_X_cube_add_X_add_C_eq_zero_iff_trace`: no-root criterion over $\mathbb{F}_{2^n}$.
- `FiniteField.no_roots_X_cube_add_X_add_one_of_not_dvd`: nonexistence of roots of $z^3 + z + 1$ in $\mathbb{F}_{2^m}$ when $3 \nmid m$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Williams's Cubic Polynomial Sequence and Characteristic-2 Cubic Factorization

`PaperLib.FieldTheory.Finite.WilliamsPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/WilliamsPolynomial.lean) · 20 public theorems · 2 definitions · 583 lines

This module develops Williams's recursively defined polynomial sequence $p_k(X)$ and associated exponent sequence $m_k = (2^k - (-1)^k) / 3$ (K. S. Williams, *Note on cubics over $\mathrm{GF}(2^n)$ and $\mathrm{GF}(3^n)$*, J. Number Theory 7 (1975), 361–365), together with the explicit factorization of depressed cubics $X^3 + X + a$ over the algebraic closure of a field of characteristic $2$:

1. **Williams's polynomial sequence (`Polynomial.williamsPoly`)**: the recursive sequence $p_0(X) = 0$, $p_1(X) = p_2(X) = X$, and $p_{k+3}(X) = p_{k+2}(X) + X^{2^k} p_{k+1}(X)$ over an arbitrary semiring $R$, commuting with coefficient ring homomorphisms (`Polynomial.map_williamsPoly`).
2. **Williams's exponent sequence (`Polynomial.williamsExp`) and evaluation identity**: the sequence $m_0 = 0$, $m_1 = 1$, $m_{k+2} = 2^k + m_k$, satisfying $m_k + m_{k+1} = 2^k$, $3 m_k + (-1)^k = 2^k$, oddness for $k \ge 1$, and Williams's characteristic-$2$ identity $t^{(m_k + 1)/2} p_k(t + t^{-1}) = (t + 1)(t^{m_k} + 1)$ (`Polynomial.williamsPoly_eval_add_inv`).
3. **Characteristic-$2$ cubic splitting over `AlgebraicClosure K` (`FiniteField.exists_cubic_split_algClosure`)**: for any nonzero $a \in K$ with $\mathrm{char}(K) = 2$, choosing $t, y, \omega \in \overline{K}$ with $t + t^{-1} = a$, $y^3 = t$, and $\omega^2 + \omega + 1 = 0$ yields pairwise distinct roots $r_j = \omega^j y + (\omega^j y)^{-1}$ ($j = 0, 1, 2$) such that $X^3 + X + a = (X - r_0)(X - r_1)(X - r_2)$ in $\overline{K}[X]$.

**Main declarations**

- `Polynomial.williamsPoly`, `Polynomial.williamsPoly_def`, `Polynomial.williamsPoly_zero`, `Polynomial.williamsPoly_one`, `Polynomial.williamsPoly_two`, `Polynomial.williamsPoly_add_three`, `Polynomial.williamsPoly_three`, `Polynomial.map_williamsPoly`
- `Polynomial.williamsExp`, `Polynomial.williamsExp_def`, `Polynomial.williamsExp_zero`, `Polynomial.williamsExp_one`, `Polynomial.williamsExp_two`, `Polynomial.williamsExp_add_two`, `Polynomial.williamsExp_add_adjacent`, `Polynomial.three_mul_williamsExp_add_neg_one_pow`, `Polynomial.three_mul_williamsExp_eq`, `Polynomial.odd_williamsExp`, `Polynomial.williamsPoly_eval_add_inv`
- `FiniteField.add_inv_eq_add_inv_iff`, `FiniteField.charTwo_sq_ne_one`, `FiniteField.exists_cubic_split_algClosure`

**Literature-linked results**

- *theorem, exact match* — Williams's recursive polynomial sequence p_k(X), companion exponents m_k = (2^k - (-1)^k)/3, characteristic-2 evaluation identity at t + t^{-1}, and splitting of depressed cubics X^3 + X + a over the algebraic closure. (6 declarations; Williams 1975)

**Sources**: [Williams 1975](https://doi.org/10.1016/0022-314x(75)90038-4), *Note on cubics over GF(2n) and GF(3n)*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


