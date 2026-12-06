# Mul Char

Area `PaperLib.NumberTheory.MulChar` of DeepMind's PaperLib: 8 modules, 364 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 92 | Transport, External Products, Parity, and Dedekind Independence of Multiplicative Characters |
| `BilinearSum` | 30 | Bilinear Character Sums, Vinogradov's Inequality, and Roots-of-Unity Sumsets |
| `DavenportHasse` | 53 | The Davenport–Hasse Relations via Monic Polynomial $L$-Series |
| `DiagonalCharacterSum` | 10 | Diagonal Multiplicative Character Sums over Finite Fields |
| `GaloisTrace` | 51 | Galois Traces of Multiplicative Characters, Hölder–Möbius Formulas, and Orbit Orthogonality |
| `MultiJacobi` | 42 | Multivariable Jacobi Sums, Diagonal Hypersurface Point Counts, and Weil Bounds |
| `Orthogonality` | 78 | Column Orthogonality, Multiplicative Fourier Analysis, and Subgroup Annihilators |
| `WeilPolynomialBound` | 8 | Weil's Polynomial Character Sum Bound and Quadratic Polynomial Evaluations |

### Transport, External Products, Parity, and Dedekind Independence of Multiplicative Characters

`PaperLib.NumberTheory.MulChar.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MulChar/Basic.lean) · 92 public theorems · 14 definitions · 979 lines

Foundational Layer 3 theory for multiplicative characters `MulChar M R` from commutative monoids into commutative monoids with zero and commutative rings, building directly upon `Mathlib.NumberTheory.MulChar.{Basic,Lemmas,Duality}`, `TauCeti.NumberTheory.MulChar.{Basic,Lemmas,Real}`, and `TauCeti.LinearAlgebra.LinearIndependent.MonoidHom`:

1. **Unit-reflecting domain pullback and multiplicative equivalences**: pulling back `χ : MulChar N R` along a unit-reflecting monoid homomorphism `f : M →* N` (`[IsLocalHom f]`) produces `MulChar.compLocal`, bundled as `MulChar.compLocalMonoidHom`, preserving character operations, unit homomorphisms, quadraticity, coefficient post-composition, and character order when `Units.map f` is surjective. Along a multiplicative equivalence `e : M ≃* N`, covariant transport gives `MulChar.congrMulEquiv : MulChar M R ≃* MulChar N R`. The non-unit obstruction witness `MulChar.not_exists_mulChar_comp_intCast_rat` shows that unit reflection cannot be omitted (`ℤ → ℚ` at `n = 2`).
2. **External tensor products on binary and finite products of monoids**: `MulChar.prod`, `MulChar.prodFst`, and `MulChar.prodSnd` assemble into the computable multiplicative equivalence `MulChar.prodMulEquiv : (MulChar M₁ R × MulChar M₂ R) ≃* MulChar (M₁ × M₂) R` with order formula `MulChar.orderOf_prod`. Over finite indexed families `M : ι → Type*`, `MulChar.pi` and coordinate extraction `MulChar.piEval` assemble into `MulChar.piMulEquiv : (∀ i, MulChar (M i) R) ≃* MulChar (∀ i, M i) R`.
3. **Even and odd multiplicative characters and parity structure**: over a commutative monoid `M` with `[HasDistribNeg M]`, `MulChar.IsEven` (`χ (-1) = 1`) and `MulChar.IsOdd` (`χ (-1) = -1`) satisfy sign-group closure laws, dichotomy over reduced commutative rings (`MulChar.isEven_or_isOdd`), disjointness away from characteristic two (`MulChar.not_isEven_and_isOdd`, `MulChar.isOdd_iff_not_isEven`), the subgroup `MulChar.evenSubgroup M R`, the explicit coset bijection `MulChar.evenEquivOddOfIsOdd`, index `2` (`MulChar.index_evenSubgroup_of_isOdd`), and `2 * Nat.card (evenSubgroup M R) = Nat.card (MulChar M R)` (`MulChar.two_mul_natCard_evenSubgroup`), together with `[Nontrivial]` witnesses on `ZMod 3` and `ZMod 5`.
4. **Dedekind linear independence of multiplicative characters**: over an integral domain `R`, distinct multiplicative characters `MulChar M R` are `R`-linearly independent both as functions `M → R` (`MulChar.linearIndependent_mulChar`) and on `Mˣ → R` (`MulChar.linearIndependent_mulChar_units`), yielding the unit-group cardinality bound `MulChar.natCard_mulChar_le_units` (`Nat.card (MulChar M R) ≤ Nat.card Mˣ` without requiring `M` to be finite, witnessed on `MulChar ℤ ℤ`), finite-set sum determination (`MulChar.finset_eq_of_forall_sum_apply_eq`, `MulChar.finset_eq_of_forall_unit_sum_apply_eq`), and unordered pair determination (`MulChar.eq_and_eq_or_eq_and_eq_of_add_eq_add`).

**Main declarations**

- `MonoidHom.instIsLocalHomId`, `MulEquiv.instIsLocalHomToMonoidHom`: `IsLocalHom` instances for identity monoid homomorphisms and `MulEquiv.toMonoidHom`.
- `MulChar.compLocal`, `MulChar.compLocalMonoidHom`, `MulChar.congrMulEquiv`, `MulChar.not_exists_mulChar_comp_intCast_rat`: unit-reflecting domain pullback, multiplicative congruence equivalence, order preservation, and sharpness counterexample.
- `MulChar.prod`, `MulChar.prodFst`, `MulChar.prodSnd`, `MulChar.prodMulEquiv`, `MulChar.orderOf_prod`, `MulChar.pi`, `MulChar.piEval`, `MulChar.piMulEquiv`: binary and finite indexed external tensor products of multiplicative characters.
- `MulChar.IsEven`, `MulChar.IsOdd`, `MulChar.evenSubgroup`, `MulChar.evenEquivOddOfIsOdd`, `MulChar.index_evenSubgroup_of_isOdd`, `MulChar.two_mul_natCard_evenSubgroup`, `MulChar.isOdd_quadraticChar_zmod_three`, `MulChar.exists_isOdd_and_not_isEven_zmod_three`, `MulChar.exists_ne_one_and_isEven_and_not_isOdd_zmod_five`: parity predicates, subgroup, coset bijection, index and cardinality formulas, and finite-field witnesses.
- `MulChar.toMonoidHom_injective`, `MulChar.linearIndependent_mulChar`, `MulChar.linearIndependent_mulChar_units`, `MulChar.natCard_mulChar_le_units`, `MulChar.natCard_mulChar_int_int`, `MulChar.finset_eq_of_forall_sum_apply_eq`, `MulChar.finset_eq_of_forall_unit_sum_apply_eq`, `MulChar.eq_and_eq_or_eq_and_eq_of_add_eq_add`: Dedekind linear independence, unit-cardinality bound, infinite-domain witness, and sum-determination theorems.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*


### Bilinear Character Sums, Vinogradov's Inequality, and Roots-of-Unity Sumsets

`PaperLib.NumberTheory.MulChar.BilinearSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MulChar/BilinearSum.lean) · 30 public theorems · 2 definitions · 719 lines

Flags: states conjecture(s)

Reusable Layer 3 theory for bilinear multiplicative character sums over rings and finite fields, establishing Vinogradov's classical square-root cancellation bound, its canonical corollary for sumsets inside proper subgroups of roots of unity, and the open bilinear character-sum cancellation conjecture:

1. **Bilinear multiplicative character sums (`MulChar.bilinearSum`)**: over any commutative monoid `R` with addition and any commutative semiring `S`, `χ.bilinearSum A B = ∑ a ∈ A, ∑ b ∈ B, χ (a + b)`, with complete algebraic API (`bilinearSum_def`, empty/singleton evaluation, commutativity under `[AddCommMagma R]`, disjoint-union additivity, constant-one evaluation, complex conjugation, and the trivial triangle-inequality bound `‖χ.bilinearSum A B‖ ≤ |A| · |B|` under `[Finite Rˣ]`).
2. **Vinogradov's bilinear character-sum estimate over finite fields**: for any finite field `F` and nontrivial complex character `χ ≠ 1`, shifted inner-product orthogonality `∑ b : F, χ (a₁ + b) * star (χ (a₂ + b)) = if a₁ = a₂ then |F| - 1 else -1` (`MulChar.sum_mul_star_add_eq`) yields the exact second moment `∑ b : F, ‖∑ a ∈ A, χ (a + b)‖ ^ 2 = |A| · (|F| - |A|)` (`MulChar.sum_norm_sum_add_sq_eq`), the refined squared Cauchy–Schwarz bound `‖χ.bilinearSum A B‖ ^ 2 ≤ |A| · |B| · (|F| - |A|)` (`MulChar.norm_bilinearSum_sq_le`), Vinogradov's inequality `‖χ.bilinearSum A B‖ ≤ √(|F| · |A| · |B|)` (`MulChar.norm_bilinearSum_le_sqrt_card_mul`), and its prime-field specialization `MulChar.norm_bilinearSum_zmod_le_sqrt`.
3. **Roots-of-unity sumset corollary**: combining subgroup annihilators (`MulChar.annihilatorFinset`) with Vinogradov's estimate shows that whenever `d ∣ |F| - 1` with `d < |F| - 1`, there exists a nontrivial character `χ ≠ 1` equal to `1` on all `d`-th roots of unity (`MulChar.exists_ne_one_apply_eq_one_of_pow_eq_one`), forcing `|A| · |B| ≤ |F|` whenever `A + B ⊆ {x ∈ F | x ^ d = 1}` (`MulChar.card_mul_card_le_card_of_add_pow_eq_one`, `MulChar.card_mul_card_le_of_add_pow_eq_one_zmod`).
4. **Open bilinear character-sum conjecture, unconditional `ε ≥ 1/2` range, and witnesses**: defines the canonical open predicate `MulChar.BilinearSumNontrivialConjecture` (standard Lean axioms `Prop`), proves unconditional strict cancellation whenever `|A| · |B| > |F|` (`MulChar.norm_bilinearSum_lt_card_mul_card_of_card_lt`) and for all exponents `ε ≥ 1/2` (`MulChar.bilinearSumNontrivial_of_half_le`), derives the conditional roots-of-unity sumset consequence (`MulChar.exists_card_le_rpow_of_bilinearSumNontrivialConjecture`), and exhibits concrete `[Nontrivial]` cancellation and hypothesis-sharpness witnesses on `ZMod 5` and `ZMod 11`.

**Main declarations**

- `MulChar.bilinearSum`, `MulChar.bilinearSum_def`, `MulChar.bilinearSum_empty_left`, `MulChar.bilinearSum_empty_right`, `MulChar.bilinearSum_singleton_left`, `MulChar.bilinearSum_singleton_right`, `MulChar.bilinearSum_comm`, `MulChar.bilinearSum_union_left`, `MulChar.bilinearSum_union_right`, `MulChar.bilinearSum_eq_card_mul_card_of_forall_eq_one`, `MulChar.star_bilinearSum`, `MulChar.norm_bilinearSum_le_card_mul_card`: bilinear character sum definition, algebraic API, and trivial bound.
- `MulChar.sum_mul_star_add_eq`, `MulChar.sum_norm_sum_add_sq_eq`, `MulChar.norm_bilinearSum_sq_le`, `MulChar.norm_bilinearSum_le_sqrt_card_mul`, `MulChar.norm_bilinearSum_zmod_le_sqrt`: shifted orthogonality, exact second moment, and Vinogradov's bilinear character-sum inequality over finite fields and prime fields.
- `MulChar.exists_ne_one_apply_eq_one_of_pow_eq_one`, `MulChar.card_mul_card_le_card_of_add_pow_eq_one`, `MulChar.card_mul_card_le_of_add_pow_eq_one_zmod`: annihilator existence and Vinogradov bound for sumsets contained in proper subgroups of roots of unity.
- `MulChar.BilinearSumNontrivialConjecture`, `MulChar.bilinearSumNontrivialConjecture_def`, `MulChar.bilinearSumNontrivialConjecture_iff`, `MulChar.norm_bilinearSum_lt_card_mul_card_of_card_lt`, `MulChar.norm_bilinearSum_zmod_lt_card_mul_card_of_card_lt`, `MulChar.bilinearSumNontrivial_of_half_le`, `MulChar.exists_card_le_rpow_of_bilinearSumNontrivialConjecture`: open bilinear cancellation conjecture, unconditional `|A| · |B| > |F|` and `ε ≥ 1/2` theorems, and conditional sumset bound.
- `MulChar.exists_norm_bilinearSum_lt_card_mul_card_zmod_five`, `MulChar.exists_norm_bilinearSum_one_gt_sqrt_zmod_five`, `MulChar.exists_card_mul_card_gt_of_add_pow_four_eq_one_zmod_five`, `MulChar.exists_norm_bilinearSum_eq_card_mul_card_zmod_five`, `MulChar.exists_norm_bilinearSum_eq_card_mul_card_zmod_eleven`: concrete `[Nontrivial]` cancellation and sharpness witnesses on `ZMod 5` and `ZMod 11`.

**Literature-linked results**

- *conjecture, exact match* — Open bilinear character-sum cancellation conjecture asserting nontrivial cancellation ||S_chi(A, B)|| &lt; |A| |B| for all large primes p and sets A, B of cardinality exceeding p^epsilon. (1 declaration; Burgess 1962; Granville & Soundararajan 2006)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Burgess 1962](https://doi.org/10.1112/plms/s3-12.1.179), *On Character Sums and Primitive Roots*; [Granville & Soundararajan 2006](https://doi.org/10.1090/s0894-0347-06-00536-4), *Large character sums: Pretentious characters and the Pólya-Vinogradov theorem*; [Burgess 1963](https://doi.org/10.1112/plms/s3-13.1.524), *On Character Sums and L-Series. II*; [Duke, Friedlander & Iwaniec 1997](https://doi.org/10.1007/s002220050135), *Bilinear forms with Kloosterman fractions*


### The Davenport–Hasse Relations via Monic Polynomial $L$-Series

`PaperLib.NumberTheory.MulChar.DavenportHasse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MulChar/DavenportHasse.lean) · 53 public theorems · 9 definitions · 991 lines

Given a finite-dimensional field extension `E / K`, `χ : MulChar K R` lifts along `Algebra.norm K` to `χ.normLift E : MulChar E R`, and `ψ : AddChar A R` lifts along `Algebra.trace A B` to `ψ.traceLift B : AddChar B R`. Over a finite field `K`, twisting monic polynomials `f ∈ K[X]` by `monicPolyWeight χ ψ f = χ((-1) ^ deg f · f(0)) · ψ(-coeff_{deg f - 1}(f))` yields a formal power series `monicLSeries χ ψ ∈ R⟦X⟧` that collapses to `1 + C (gaussSum χ ψ) * X` when `χ ≠ 1 ∨ ψ ≠ 1`. Equating its characteristic-free formal logarithmic derivative with the Euler product over monic irreducibles and partitioning `E` by `minpoly K` proves `-gaussSum (χ.normLift E) (ψ.traceLift E) = (-gaussSum χ ψ) ^ [E : K]` over any integral domain `R`, implying the Davenport–Hasse Jacobi sum relation when `ringChar R ≠ ringChar K` and `χ₁ * χ₂ ≠ 1`.

**Main declarations**

- `MulChar.normLift`, `MulChar.normLiftMonoidHom`: norm lift of multiplicative characters along a finite-dimensional field extension `E / K`, with injectivity, order, and quadraticity invariance.
- `AddChar.traceLift`: trace lift of additive characters along an algebra extension `B / A`, with injectivity and primitivity invariance over finite fields.
- `Polynomial.monicOfDegreeFinset`: the `Finset K[X]` of monic polynomials of natural degree `d` over a nontrivial finite commutative ring `K`, of cardinality `#K ^ d`.
- `MulChar.monicPolyWeight`, `MulChar.monicLSeries`, `MulChar.monicLSeries_eq_one_add_gaussSum`: twisted monic polynomial weight, formal $L$-series, and linear collapse `1 + C g(χ, ψ) * X`.
- `MulChar.neg_one_pow_mul_gaussSum_pow_eq_sum_divisors`, `MulChar.normLift_mul_traceLift_eq_monicPolyWeight_minpoly`: irreducible divisor-sum identity and tower formula for lifted Gauss-sum terms.
- `MulChar.gaussSum_normLift_traceLift`, `MulChar.neg_gaussSum_normLift_traceLift`, `MulChar.jacobiSum_normLift`, `MulChar.neg_jacobiSum_normLift`, `MulChar.jacobiSum_normLift_charZero`, `MulChar.jacobiSum_normLift_complex`: the Davenport–Hasse relations for Gauss sums and Jacobi sums, with `[Nontrivial]` and sharpness witnesses.

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Davenport & Hasse 1935](https://doi.org/10.1515/crll.1935.172.151), *Die Nullstellen der Kongruenzzetafunktionen in gewissen zyklischen Fällen*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*


### Diagonal Multiplicative Character Sums over Finite Fields

`PaperLib.NumberTheory.MulChar.DiagonalCharacterSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MulChar/DiagonalCharacterSum.lean) · 10 public theorems · 1 definitions · 814 lines

This module builds on canonical multivariable Jacobi sums (`PaperLib.NumberTheory.MulChar.MultiJacobi`) and multiplicative character orthogonality (`PaperLib.NumberTheory.MulChar.Orthogonality`) to prove elementary Weil bounds for affine, homogeneous invariant, and homogeneous twisted diagonal multiplicative character sums over finite fields:

1. **Affine presentation and uniform Weil bound for multivariable Jacobi sums**: `MulChar.multiJacobiSum_snoc_eq_sum` identifies `MulChar.multiJacobiSum (Fin.snoc χ η)` with the unconstrained affine convolution $\sum_{v \in F^k} (\prod_i \chi_i(v_i))\,\eta(1 - \sum_i v_i)$, `MulChar.multiJacobiSum_snoc_of_eq_one` eliminates any trivial coordinate character, and `MulChar.norm_multiJacobiSum_snoc_le` gives $\|J(\chi_0, \dots, \chi_{k-1}, \eta)\| \le |F|^{k/2}$ whenever $\eta \ne 1$ (without requiring any $\chi_i$ or their product to be nontrivial).
2. **Twisted power-fiber dichotomy**: `MulChar.sum_pow_fiber_eq_zero_or_exists` shows that for every $d \ge 1$ and multiplicative character $\psi : F \to \mathbb{C}$, either $\sum_{x^d = u} \psi(x) = 0$ for all $u \in F$, or $\psi(x) = \psi_0(x^d)$ for some $\psi_0$ with $\sum_{x^d = u} \psi(x) = \sum_{\chi \in X_d} (\psi_0 \chi)(u)$ over `MulChar.torsionFinset F ℂ d`.
3. **Weil bounds for diagonal character sums**:
- Affine diagonal expansion and bounds (`MulChar.sum_diagonal_add_const_eq_sum_multiJacobiSum`, `MulChar.norm_sum_diagonal_add_const_le`, `MulChar.norm_sum_diagonal_add_const_le_pow_sub_one`).
- Homogeneous diagonal sums invariant on $d$-th powers (`MulChar.norm_sum_diagonal_of_pow_eq_one_le`).
- Homogeneous twisted diagonal sums (`MulChar.norm_sum_diagonal_mul_prod_le`, `MulChar.norm_sum_diagonal_mul_prod_le_pow`).

**Main declarations**

- `MulChar.multiJacobiSum_snoc_eq_sum`, `MulChar.multiJacobiSum_snoc_of_eq_one`, `MulChar.norm_multiJacobiSum_snoc_le`
- `MulChar.sum_pow_fiber_eq_zero_or_exists`
- `MulChar.sum_diagonal_add_const_eq_sum_multiJacobiSum`, `MulChar.norm_sum_diagonal_add_const_le`, `MulChar.norm_sum_diagonal_add_const_le_pow_sub_one`
- `MulChar.norm_sum_diagonal_of_pow_eq_one_le`
- `MulChar.norm_sum_diagonal_mul_prod_le`, `MulChar.norm_sum_diagonal_mul_prod_le_pow`

**Sources**: [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*


### Galois Traces of Multiplicative Characters, Hölder–Möbius Formulas, and Orbit Orthogonality

`PaperLib.NumberTheory.MulChar.GaloisTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MulChar/GaloisTrace.lean) · 51 public theorems · 6 definitions · 966 lines

Flags: 1 formalization caveat

This module develops primitive-root coprime power sums and the arithmetic and $\ell^2$ theory of `MulChar.galoisOrbit` and `MulChar.galoisTrace` (`TauCeti.NumberTheory.MulChar.GaloisOrbit`) over arbitrary integral domains without fixing an ambient cyclotomic field:

1. **Primitive-root coprime power sums**: for $m \ge 1$, a primitive $m$-th root $\zeta$ in an integral domain $R$, and $k \in \mathbb{N}$, divisor partitioning and Möbius inversion give the Kluyver–Ramanujan formula $\sum_{0 \le r < m,\, \gcd(r, m)=1} \zeta^{k r} = \sum_{d \mid \gcd(k, m)} d\,\mu(m/d)$ and Hölder's evaluation $\mu(m/\gcd(k, m))\,(\varphi(m)/\varphi(m/\gcd(k, m)))$.
2. **Hölder–Möbius unit evaluation and rational integrality**: for $\chi \in \mathcal{X}(M, R)$ with finite $M^\times$ and domain $R$, $\mathrm{Tr}_{\mathrm{Gal}}(\chi)$ vanishes outside $M^\times$ and evaluates at $u \in M^\times$ ($d_u = \mathrm{ord}(\chi(u)) \mid \mathrm{ord}(\chi)$) to $\mu(d_u)\,(\varphi(\mathrm{ord}(\chi))/\varphi(d_u))$, lifting canonically to `MulChar.intGaloisTrace` in $\mathbb{Z}$.
3. **Inversion symmetry, row sums, and orbit orthogonality**: Galois traces are invariant under $\chi \mapsto \chi^{-1}$ and $u \mapsto u^{-1}$, have row sum $|M^\times|\,\mathbf{1}_{\chi=1}$, and satisfy $\sum_{x \in M} \mathrm{Tr}_{\mathrm{Gal}}(\chi)(x)\,\mathrm{Tr}_{\mathrm{Gal}}(\psi)(x) = \varphi(\mathrm{ord}(\chi))\,|M^\times|\,\mathbf{1}_{\psi \in \mathcal{O}(\chi)}$.

**Main declarations**

- `IsPrimitiveRoot.sum_divisors_coprime_pow_eq_sum_range`, `IsPrimitiveRoot.sum_range_pow_eq_ite`, `IsPrimitiveRoot.sum_coprime_pow_eq_sum_divisors_moebius`, `IsPrimitiveRoot.sum_coprime_pow_eq_moebius`, `IsPrimitiveRoot.sum_primitiveRoots_eq_moebius`, `IsPrimitiveRoot.totient_div_gcd_dvd_totient`, `IsPrimitiveRoot.sum_coprime_pow_eq_holder`: primitive-root divisor partition, Kluyver–Ramanujan formula, Möbius primitive-root sum, and Hölder evaluation.
- `MulChar.galoisOrbit_one`, `MulChar.galoisTrace_of_not_isUnit`, `MulChar.galoisTrace_one_char`, `MulChar.galoisTrace_eq_sum_coprime`, `MulChar.orderOf_apply_unit_dvd_orderOf`, `MulChar.galoisTrace_unit_eq_holder`, `MulChar.galoisTrace_unit_eq_sum_divisors`, `MulChar.galoisTrace_of_isPrimitiveRoot`, `MulChar.galoisTrace_of_apply_eq_one`, `MulChar.galoisTrace_eq_zero_of_not_squarefree`: orbit/trace unit formulas and specializations.
- `MulChar.intGaloisTrace`, `MulChar.intGaloisTrace_def`, `MulChar.intGaloisTrace_unit`, `MulChar.intCast_intGaloisTrace`, `MulChar.galoisTrace_mem_range_intCast`: canonical integer Galois trace and universal rational integrality.
- `MulChar.galoisOrbit_inv`, `MulChar.galoisTrace_inv`, `MulChar.galoisTrace_unit_inv`, `MulChar.sum_galoisTrace_eq_ite`, `MulChar.sum_galoisTrace_mul_of_notMem`, `MulChar.sum_galoisTrace_mul_of_mem`, `MulChar.sum_galoisTrace_mul_eq_ite`, `MulChar.sum_galoisTrace_sq`, `MulChar.sum_intGaloisTrace_mul`, `MulChar.sum_norm_galoisTrace_sq`, `MulChar.zmodFiveQuarticChar`, `MulChar.exists_zmod_five_intGaloisTrace_pos_neg_zero`: inversion symmetry, row sums, second-moment orbit orthogonality, and `ZMod 5` quartic character witness.

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*


### Multivariable Jacobi Sums, Diagonal Hypersurface Point Counts, and Weil Bounds

`PaperLib.NumberTheory.MulChar.MultiJacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MulChar/MultiJacobi.lean) · 42 public theorems · 6 definitions · 955 lines

Multivariable Jacobi fiber sums over finite commutative rings, inductive recurrences, Gauss–Jacobi factorization, Weil archimedean norms, and character-sum point-count formulas and Hasse–Weil bounds for affine diagonal hypersurfaces over finite fields:

1. **Multivariable Jacobi fiber sums, symmetry, functoriality, unit rescaling, and recurrences**: for $c \in A$ and $\chi_1, \dots, \chi_m \in \mathrm{MulChar}(A, R)$ over a finite commutative ring $A$, `MulChar.multiJacobiFiber c χ` sums $\prod_i \chi_i(x_i)$ over $\sum_i x_i = c$, specializing to `MulChar.multiJacobiSum` ($c = 1$) and `MulChar.homogJacobiSum` ($c = 0$), with $S_m$-symmetry, ring-homomorphism and `star` equivariance, unit rescaling, binary compatibility with `jacobiSum`, homogeneous evaluation across generic ($\prod_i \chi_i \neq 1$) and resonant ($\prod_i \chi_i = 1$) tuples, and the universal inductive recurrence.
2. **Multivariable Gauss–Jacobi factorization and Weil archimedean norms**: over a finite field $F$ of cardinality $q = |F|$, generic tuples ($\prod_i \chi_i \neq 1$) satisfy $g(\prod_i \chi_i, \psi)\,J(\chi) = \prod_i g(\chi_i, \psi)$ for every $\psi$, while resonant nontrivial tuples ($\chi_i \neq 1$, $\prod_i \chi_i = 1$, $m \ge 2$) satisfy $J(\chi_1, \dots, \chi_m) = -\chi_m(-1)\,J(\chi_1, \dots, \chi_{m-1})$ and $\prod_i g(\chi_i, \psi) = \chi_m(-1)\,q\,J(\chi_1, \dots, \chi_{m-1})$ ($\psi \neq 1$). Over $\mathbb{C}$, nontrivial tuples have norm $q^{(m-1)/2}$ (generic) or $q^{(m-2)/2}$ and homogeneous norm $(q - 1)\,q^{(m-2)/2}$ (resonant), with bound $|J(\chi)| \le q^{(m-1)/2}$.
3. **Weil point-count expansion and Hasse–Weil bounds for affine diagonal hypersurfaces**: for $a_i \in F^\times$, $d_i \ge 1$, and $b \in F$, `MulChar.diagonalPointCount a d b` expands via `MulChar.nontrivialTorsionFinset` and `MulChar.multiJacobiFiber`, giving the inhomogeneous ($b \neq 0$) and homogeneous ($b = 0$, $m \ge 2$, via `MulChar.diagonalResonantCount`) Hasse–Weil bounds, illustrated on `ZMod 5`.

**Main declarations**

- `MulChar.multiJacobiFiber`, `MulChar.multiJacobiSum`, `MulChar.homogJacobiSum`, `MulChar.diagonalPointCount`, `MulChar.diagonalResonantFinset`, `MulChar.diagonalResonantCount`: multivariable Jacobi fiber, unit-hyperplane, and homogeneous sums, affine diagonal solution counts, and resonant character-tuple finsets and counts.
- `MulChar.multiJacobiFiber_perm`, `MulChar.multiJacobiFiber_ringHomComp`, `MulChar.map_multiJacobiFiber`, `MulChar.star_multiJacobiFiber`, `MulChar.multiJacobiFiber_mul_unit`, `MulChar.multiJacobiFiber_unit_eq`, `MulChar.multiJacobiSum_two`, `MulChar.homogJacobiSum_eq_zero_of_prod_ne_one`, `MulChar.homogJacobiSum_of_prod_eq_one`, `MulChar.multiJacobiSum_succ`: symmetry, functoriality, unit rescaling, binary compatibility, homogeneous evaluation, and inductive recurrence.
- `MulChar.gaussSum_prod_mul_multiJacobiSum`, `MulChar.multiJacobiSum_of_prod_eq_one`, `MulChar.prod_gaussSum_of_prod_eq_one`, `MulChar.norm_multiJacobiSum_of_prod_ne_one`, `MulChar.norm_multiJacobiSum_of_prod_eq_one`, `MulChar.norm_homogJacobiSum_of_prod_eq_one`, `MulChar.norm_multiJacobiSum_le`: multivariable Gauss–Jacobi factorizations, resonant reductions, and Weil archimedean norm equalities and bounds.
- `MulChar.card_nontrivialTorsionFinset_complex`, `MulChar.diagonalPointCount_eq`, `MulChar.abs_diagonalPointCount_sub_le_of_ne_zero`, `MulChar.abs_diagonalPointCount_zero_sub_le`, `MulChar.diagonalPointCount_conic_zmod_five`, `MulChar.abs_diagonalPointCount_conic_zmod_five_le`: nontrivial torsion count, exact Jacobi-sum point-count expansion, inhomogeneous and homogeneous Hasse–Weil bounds, and `ZMod 5` witnesses.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*


### Column Orthogonality, Multiplicative Fourier Analysis, and Subgroup Annihilators

`PaperLib.NumberTheory.MulChar.Orthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MulChar/Orthogonality.lean) · 78 public theorems · 8 definitions · 951 lines

Flags: 1 formalization caveat

Dual-group column orthogonality, multiplicative Fourier–Plancherel analysis on unit groups, subgroup annihilator coset indicators, and finite-field power-residue root-multiplicity formulas for `MulChar M R` over commutative monoids `M` with finite unit group `Mˣ` (without requiring `M` itself to be finite):

1. **Dual-group order equality, unit separation, and column orthogonality under `[Finite Mˣ]`**: noncanonical isomorphism `MulChar M R ≃* Mˣ`, unit separation, and untwisted/tagged column orthogonality in `finsum` and `Finset.univ` forms, witnessed on the infinite ring `ℤ`.
2. **Multiplicative Fourier transform, unit convolution, inversion, and Parseval–Plancherel**: module-valued `MulChar.fourierTransform`, `MulChar.unitConv`, convolution multiplicativity over any commutative ring, module-valued Fourier inversion, and complex Parseval–Plancherel formulas.
3. **Subgroup annihilators, power-torsion duality, and finite-field root-multiplicity formulas**: `MulChar.annihilatorMulEquiv`, `MulChar.annihilatorFinset` coset indicators, $n$-torsion power indicators, and uniform finite-field root-multiplicity formulas across $u = 0$ and $u \neq 0$.

**Main declarations**

- `MulChar.nonempty_mulEquiv_units`, `MulChar.natCard_eq_natCard_units`, `MulChar.exists_apply_unit_ne_one`, `MulChar.exists_apply_ne_of_units_ne`, `MulChar.exists_apply_ne_one`: dual-group isomorphism, cardinality equality, and unit separation.
- `MulChar.finsum_apply_eq_ite`, `MulChar.sum_apply_eq_ite`, `MulChar.finsum_mul_inv_apply`, `MulChar.sum_mul_inv_apply_unit`, `MulChar.finsum_apply_int_eq_ite`: untwisted and tagged column orthogonality (`finsum` and `Finset.univ`) and infinite-ring `ℤ` witness.
- `MulChar.fourierTransform`, `MulChar.unitConv`, `MulChar.fourierTransform_unitConv`, `MulChar.finsum_smul_fourierTransform`, `MulChar.eq_inv_card_units_smul_fourierTransform`, `MulChar.finsum_fourierTransform_mul_conj`, `MulChar.finsum_norm_fourierTransform_sq`: multiplicative Fourier transform, unit convolution, inversion, and Parseval–Plancherel formulas.
- `MulChar.annihilatorSubgroup`, `MulChar.annihilatorMulEquiv`, `MulChar.annihilatorFinset`, `MulChar.sum_annihilatorFinset`, `MulChar.torsionSubgroup`, `MulChar.torsionFinset`, `MulChar.nontrivialTorsionFinset`, `MulChar.sum_torsionFinset`, `MulChar.card_torsionFinset_complex`, `MulChar.card_filter_pow_eq_one_add_sum_torsionFinset_erase`, `MulChar.card_toFinset_pow_eq_one_add_sum_torsionFinset_erase`: subgroup annihilators, $n$-th power indicators, and uniform finite-field root-multiplicity identities.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Weil's Polynomial Character Sum Bound and Quadratic Polynomial Evaluations

`PaperLib.NumberTheory.MulChar.WeilPolynomialBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MulChar/WeilPolynomialBound.lean) · 8 public theorems · 7 definitions · 1,477 lines

This module proves Weil's square-root bound for multiplicative character sums with polynomial arguments over arbitrary finite fields (`[Field F] [Fintype F]`) under standard Lean axioms, together with its specialization to quadratic characters and the exact closed-form evaluation for quadratic polynomials in odd characteristic:

1. **Weil's multiplicative character sum bound (`MulChar.norm_sum_eval_le_of_not_exists_pow`)**: for $\psi \in \mathrm{MulChar}(F, \mathbb{C})$ of order $m > 1$, a monic $f \in F[X]$ of positive degree with $\neg \exists g \in F[X],\; f = g^m$, and $d$ the number of distinct roots of $f$ in $\overline{F}$, every $a \in F$ satisfies $\|\sum_{c \in F} \psi(a\,f(c))\| \le (d - 1)\sqrt{|F|}$, giving the degree corollary `MulChar.norm_sum_eval_le_natDegree_sub_one` and the quadratic bound `MulChar.abs_sum_quadraticChar_eval_le_of_not_isSquare`.
2. **Exact quadratic polynomial character sum (`MulChar.sum_quadraticChar_quadratic`)**: for $\mathrm{char}(F) \neq 2$, $a \neq 0$, and $b, c \in F$, completing the square and counting points on $y^2 - z^2 = b^2 - 4 a c$ yields $(|F| - 1)\,\eta(a)$ when $b^2 - 4 a c = 0$ and $-\eta(a)$ when $b^2 - 4 a c \neq 0$.
3. **Finite-field witnesses (`ZMod 5` and `ZMod 2`)**: positive evaluations (`MulChar.witness_weil_poly_zmod_five`) and sharpness counterexamples for both the non-$m$-th-power hypothesis (`MulChar.witness_weil_poly_pow_counterexample_zmod_five`) and odd characteristic (`MulChar.witness_sum_quadraticChar_char_two_counterexample`).

**Main declarations**

- `MulChar.norm_sum_eval_le_of_not_exists_pow`: Weil's polynomial character sum bound $(d - 1)\sqrt{|F|}$ in terms of distinct roots in `AlgebraicClosure F`.
- `MulChar.norm_sum_eval_le_natDegree_sub_one`: degree corollary $(\mathrm{natDegree}(f) - 1)\sqrt{|F|}$.
- `MulChar.orderOf_quadraticChar`: exact order `2` of `quadraticChar F` when `ringChar F ≠ 2`.
- `MulChar.abs_sum_quadraticChar_eval_le_of_not_isSquare`: Weil's bound for `quadraticChar F` on monic non-square polynomials in odd characteristic.
- `MulChar.sum_quadraticChar_quadratic`: exact evaluation of $\sum_x \eta(a x^2 + b x + c)$.
- `MulChar.witness_weil_poly_zmod_five`, `MulChar.witness_weil_poly_pow_counterexample_zmod_five`, `MulChar.witness_sum_quadraticChar_char_two_counterexample`: finite-field witnesses.

**Sources**: [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Buratti & Pasotti 2009](https://doi.org/10.1016/j.ffa.2008.12.007), *Combinatorial designs and the theorem of Weil on multiplicative character sums*; [Kumar, Helleseth & Calderbank 1995](https://doi.org/10.1109/18.370147), *An upper bound for Weil exponential sums over Galois rings and applications*


