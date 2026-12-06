# Minpoly

Area `PaperLib.FieldTheory.Minpoly` of DeepMind's PaperLib: 6 modules, 193 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Charpoly` | 33 | Left-Multiplication Characteristic Polynomials, Minimal-Polynomial Powers, and Relative Invariants |
| `EulerTrace` | 40 | Euler's Trace Identities, Quotient-Polynomial Bases, and Monogenic Complementary Modules |
| `Mobius` | 55 | Linear-Fractional (Möbius) Transformations of Minimal Polynomials |
| `Reciprocal` | 23 | Minimal Polynomials of Units, Inverses, Reciprocal Elements, and Affine Shifts |
| `Resultant` | 26 | Additive and Multiplicative Resultant Elimination Polynomials |
| `Tschirnhaus` | 16 | Tschirnhaus Resultant Formula for Polynomial Images of Algebraic Elements |

### Left-Multiplication Characteristic Polynomials, Minimal-Polynomial Powers, and Relative Invariants

`PaperLib.FieldTheory.Minpoly.Charpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Minpoly/Charpoly.lean) · 33 public theorems · 0 definitions · 684 lines

Flags: 1 formalization caveat

Let `R → S → L` be a tower of rings with `R` and `S` commutative, where `S` is finite free over `R` and `L` is equipped with a finite `S`-basis. In the tower basis of `L` over `R`, left multiplication by `algebraMap S L s` (`s : S`) acts by identical diagonal blocks equal to the left-multiplication matrix of `s` on `S` over `R`, so its characteristic polynomial over `R` equals the characteristic polynomial of `s` on `S` raised to the `S`-rank of `L`.

**Main declarations**

- `Matrix.charmatrix_blockDiagonal`, `Matrix.charmatrix_blockDiagonal'`, `Matrix.charpoly_blockDiagonal`, `Matrix.charpoly_blockDiagonal'`: characteristic matrices and characteristic polynomials of homogeneous and dependent block-diagonal matrices factor as products over the diagonal blocks.
- `Algebra.smulTower'_leftMulMatrix_algebraMap`, `Algebra.charpoly_leftMulMatrix_smulTower`, `Algebra.charpoly_leftMulMatrix_smulTower'`, `Algebra.charpoly_lmul_algebraMap_of_basis`, `Algebra.charpoly_lmul_algebraMap`: left multiplication by `algebraMap S L s` in a tower basis `bS.smulTower bL` (or `bS.smulTower' bL`) and the power law `(Algebra.lmul R L (algebraMap S L s)).charpoly = (Algebra.lmul R S s).charpoly ^ Module.finrank S L`.
- `Algebra.charpoly_lmul_eq_minpoly_pow`, `minpoly.natDegree_mul_finrank_adjoin`, `minpoly.natDegree_dvd_finrank`, `IntermediateField.finrank_adjoin_simple_coe`, `IntermediateField.charpoly_lmul_coe`, `IntermediateField.charpoly_lmul_aeval_gen`: for any finite field extension `L / K` and `α : L`, `(Algebra.lmul K L α).charpoly = minpoly K α ^ Module.finrank K⟮α⟯ L` and `(minpoly K α).natDegree * Module.finrank K⟮α⟯ L = Module.finrank K L`, together with ambient restriction to finite-dimensional intermediate fields `E : IntermediateField K L`.
- `Algebra.rootSet_charpoly_lmul`, `Algebra.aroots_charpoly_lmul`, `Algebra.card_aroots_charpoly_lmul`, `Algebra.separable_charpoly_lmul_iff`, `Algebra.irreducible_charpoly_lmul_iff`: root-set invariance, root-multiset multiplicity scaling by `[L : K⟮α⟯]`, and characterizations of when `(Algebra.lmul K L α).charpoly` is separable or irreducible.
- `Algebra.charpoly_lmul_eq_minpoly_iff`, `Algebra.adjoin_singleton_eq_top_iff_natDegree_minpoly_eq`, `Algebra.charpoly_lmul_eq_minpoly_iff_adjoin_singleton_eq_top`, `Algebra.charpoly_lmul_eq_minpoly_iff_natDegree_eq`, `IntermediateField.adjoin_simple_eq_top_tfae`: four-way equivalence characterizing primitive elements `K⟮α⟯ = ⊤` via `Algebra.adjoin K {α} = ⊤`, `(minpoly K α).natDegree = Module.finrank K L`, and `(Algebra.lmul K L α).charpoly = minpoly K α`.
- `IntermediateField.AdjoinSimple.norm_gen_eq_coeff_zero_minpoly`, `IntermediateField.AdjoinSimple.norm_gen_eq_ite`, `Algebra.norm_eq_neg_one_pow_mul_coeff_zero_pow`, `Algebra.norm_eq_sign_mul_minpoly_coeff_zero_pow`, `Algebra.trace_eq_neg_finrank_adjoin_mul_coeff_minpoly`, `Algebra.trace_eq_zero_of_charP_dvd_finrank_adjoin`: relative norm and trace formulas in terms of the coefficients of `minpoly K α` and vanishing of `Algebra.trace K L α` when `char(K)` divides `[L : K⟮α⟯]`.
- `Algebra.charpoly_lmul_galoisField_two_witness`, `Algebra.charpoly_lmul_ratFunc_inseparable_witness`: concrete `[Nontrivial]` witnesses for separable primitive/non-primitive elements in `GaloisField 2 2 / ZMod 2` and an inseparable degree-`2` intermediate element in `RatFunc (ZMod 2) / (ZMod 2)⟮X ^ 4⟯` with `charpoly = minpoly ^ 2` and `trace = 0`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*


### Euler's Trace Identities, Quotient-Polynomial Bases, and Monogenic Complementary Modules

`PaperLib.FieldTheory.Minpoly.EulerTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Minpoly/EulerTrace.lean) · 40 public theorems · 2 definitions · 835 lines

For a commutative ring `R`, a commutative `R`-algebra `S`, and an integral element `x : S`, Mathlib defines the quotient polynomial `minpolyDiv R x : S[X]` obtained by dividing `(minpoly R x).map (algebraMap R S)` by `X - C x`. We construct `PowerBasis.minpolyDivBasis` directly from the coefficients of `minpolyDiv R pb.gen` without any separability or domain hypothesis on `R` or `S`, relate it over separable field extensions to `pb.basis.traceDual`, deduce Euler's Kronecker-delta trace identities, polynomial subleading-coefficient extraction, boundary degree-`n` trace formulas, and Lagrange trace expansions (for `PowerBasis K L`, primitive elements, and simple extensions `K⟮α⟯`), together with Dedekind's three-way characterization of the complementary module of any monogenic subalgebra `A[α]` over an integrally closed domain `A`.

**Main declarations**

- **Quotient-polynomial bases**: `PowerBasis.minpolyDivBasis`, `PowerBasis.minpolyDivBasis_def`, `PowerBasis.minpolyDivBasis_apply`, `PowerBasis.coe_minpolyDivBasis`, `PowerBasis.span_coeff_minpolyDiv_fin`, `PowerBasis.linearIndependent_coeff_minpolyDiv`, `PowerBasis.traceDual_basis_eq_smul_minpolyDivBasis`, `PowerBasis.minpolyDivBasis_eq_smul_traceDual`, `PowerBasis.trace_minpolyDivBasis_mul_pow_div_derivative_minpoly`.
- **Euler's trace formulas**: `IsSeparable.aeval_derivative_minpoly_ne_zero`, `PowerBasis.trace_gen_pow_div_derivative_minpoly`, `PowerBasis.trace_gen_pow_div_derivative_minpoly_eq_zero`, `PowerBasis.trace_gen_pow_sub_one_div_derivative_minpoly`, `PowerBasis.trace_inv_derivative_minpoly`, `PowerBasis.trace_aeval_div_derivative_minpoly`, `PowerBasis.trace_gen_pow_dim_div_derivative_minpoly_eq_neg_nextCoeff`, `PowerBasis.trace_gen_pow_dim_div_derivative_minpoly`, `IntermediateField.AdjoinSimple.trace_gen_pow_div_derivative_minpoly`, `IntermediateField.AdjoinSimple.trace_aeval_div_derivative_minpoly`, `IntermediateField.AdjoinSimple.trace_gen_pow_natDegree_div_derivative_minpoly_eq_neg_nextCoeff`, `IntermediateField.AdjoinSimple.trace_gen_pow_natDegree_div_derivative_minpoly`, `Algebra.trace_pow_div_derivative_minpoly`, `Algebra.trace_pow_div_derivative_minpoly_eq_zero`, `Algebra.trace_pow_finrank_sub_one_div_derivative_minpoly`, `Algebra.trace_inv_derivative_minpoly`, `Algebra.trace_aeval_div_derivative_minpoly`, `Algebra.trace_pow_finrank_div_derivative_minpoly_eq_neg_nextCoeff`, `Algebra.trace_pow_finrank_div_derivative_minpoly`.
- **Lagrange trace expansions**: `PowerBasis.eq_sum_trace_mul_coeff_minpolyDiv_smul_pow`, `PowerBasis.eq_sum_trace_mul_pow_smul_coeff_minpolyDiv`, `Algebra.eq_sum_trace_mul_coeff_minpolyDiv_smul_pow`, `Algebra.eq_sum_trace_mul_pow_smul_coeff_minpolyDiv`, `Algebra.aeval_derivative_minpoly_mul_eq_sum_trace_smul_coeff_minpolyDiv`.
- **Monogenic complementary modules & witnesses**: `Algebra.mem_traceDual_adjoin_singleton_tfae`, `Algebra.forall_trace_mul_mem_range_iff_forall_lt_natDegree`, `Algebra.forall_trace_mul_mem_range_iff_aeval_derivative_minpoly_mul_mem_adjoin`, `Algebra.forall_lt_trace_mul_mem_range_iff_aeval_derivative_minpoly_mul_mem_adjoin`, `Algebra.mem_dualSubmodule_adjoin_singleton_iff`, `Algebra.dualSubmodule_adjoin_singleton_eq_inv_derivative_minpoly_smul`, `Algebra.dualSubmodule_adjoin_singleton_eq_map_mulLeft_inv_derivative_minpoly`, `Algebra.euler_trace_and_complementary_module_quad_rat_witness`.

**Sources**: Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*


### Linear-Fractional (Möbius) Transformations of Minimal Polynomials

`PaperLib.FieldTheory.Minpoly.Mobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Minpoly/Mobius.lean) · 55 public theorems · 3 definitions · 946 lines

Flags: 4 formalization caveats

This module develops homogeneous Möbius polynomial transforms (`PaperLib.Polynomial.mobiusTransformBounded`, `PaperLib.Polynomial.mobiusTransform`), linear-fractional images (`PaperLib.Algebra.mobiusEval`) in arbitrary (possibly noncommutative) unital algebras, and the exact minimal-polynomial formula under invertible `GL₂(K)` linear-fractional transformations, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Polynomial.mobiusTransformBounded`: degree-`N` homogeneous Möbius transform sending `p : R[X]` to `∑ j ∈ Finset.range (N + 1), C (p.coeff j) * (C d * X - C b) ^ j * (-C c * X + C a) ^ (N - j)`.
- `PaperLib.Polynomial.mobiusTransform`: intrinsic-degree homogeneous Möbius transform `mobiusTransformBounded a b c d p.natDegree p`.
- `PaperLib.Algebra.mobiusEval`: linear-fractional image `(algebraMap R A a * x + algebraMap R A b) *` `Ring.inverse (algebraMap R A c * x + algebraMap R A d)` in any unital `R`-algebra `A`.

**Main results**

- `PaperLib.Polynomial.mobiusTransformBounded_map`, `PaperLib.Polynomial.natDegree_mobiusTransformBounded_le`, `PaperLib.Polynomial.coeff_mobiusTransformBounded_self`: linearity, base change, degree bound, and top-degree coefficient formula, together with specializations `mobiusTransform_id`, `mobiusTransform_reverse`, `mobiusTransform_shift`, and `mobiusTransform_scale`.
- `PaperLib.Algebra.aeval_mobiusTransformBounded_mul_pow`, `PaperLib.Algebra.mobiusEval_inv_restore`: commutation identities, clearing-denominators evaluation identity, and inverse restoration law.
- `PaperLib.IntermediateField.adjoin_mobiusEval_eq`, `PaperLib.minpoly.isIntegral_mobiusEval_iff`, `PaperLib.minpoly.mobiusEval`, `PaperLib.minpoly.natDegree_mobiusEval`: simple intermediate field invariance, integrality equivalence, exact minimal-polynomial formula, and unconditional degree invariance, plus the concrete `ℚ`-algebra example `PaperLib.minpoly.adjoinRoot_X_sq_add_one_mobiusEval_rat`.

**Sources**: [Cox 2012](https://doi.org/10.1002/9781118218457), *Galois Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*


### Minimal Polynomials of Units, Inverses, Reciprocal Elements, and Affine Shifts

`PaperLib.FieldTheory.Minpoly.Reciprocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Minpoly/Reciprocal.lean) · 23 public theorems · 0 definitions · 489 lines

Flags: 4 formalization caveats

This module develops minimal-polynomial formulas for multiplicative inverses of units and nonzero division-ring elements, reciprocal and self-reciprocal minimal polynomial characterizations, odd-degree domain rigidity, and unconditional root-scaling and affine-shift formulas over fields.

**Main declarations**

- `minpoly.isIntegral_inv_units_of_isUnit_coeff_zero`, `minpoly.natDegree_inv_units_of_isUnit_coeff_zero`: integrality and degree invariance of unit inverses over arbitrary commutative rings when `(minpoly R (u : A)).coeff 0` is a unit.
- `minpoly.inv_units_of_linearIndependent`, `minpoly.inv_units_of_isIntegrallyClosed`, `minpoly.inv_units`, `minpoly.inv_of_ne_zero`: explicit reversal formulas for minimal polynomials of unit and division-ring inverses across free power bases, torsion-free algebras over integrally closed domains, and arbitrary algebras over fields.
- `minpoly.inv_units_eq_self_iff`, `minpoly.isSelfReciprocal_units_iff`, `minpoly.eq_X_add_one_of_isSelfReciprocal_of_odd`, `minpoly.units_eq_neg_one_of_isSelfReciprocal_of_odd`: reciprocal and self-reciprocal minimal polynomial criteria and odd-degree domain rigidity.
- `minpoly.isIntegral_smul_iff`, `minpoly.smul`, `minpoly.smul_add_algebraMap`: unconditional root-scaling and affine-shift minimal polynomial formulas over fields.
- `minpoly.adjoinRoot_X_sq_add_one_selfReciprocal_rat`, `minpoly.adjoinRoot_X_sq_sub_two_not_selfReciprocal_rat`: concrete `ℚ`-algebra witnesses over `AdjoinRoot` separating self-reciprocal and non-self-reciprocal unit minimal polynomials.

**Sources**: [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Additive and Multiplicative Resultant Elimination Polynomials

`PaperLib.FieldTheory.Minpoly.Resultant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Minpoly/Resultant.lean) · 26 public theorems · 3 definitions · 900 lines

Flags: 2 formalization caveats

For arbitrary polynomials `f, g : R[X]` over a commutative ring `R`, this module constructs the additive and multiplicative resultant elimination polynomials `Polynomial.addResultant f g` (`f ⊞ g`) and `Polynomial.mulResultant f g` (`f ⊠ g`, via the homogenized reversal `Polynomial.homogRev g`):

1. **Base change, split root-product factorizations, monicity, and exact degree**: for monic `f` and `g`, both `f.addResultant g` and `f.mulResultant g` commute with arbitrary ring homomorphisms `R →+* S`, factor over split integral domains into products of `X - C (a + b)` and `X - C (a * b)` across the roots of `f` and `g`, and are monic of exact degree `f.natDegree * g.natDegree` over every commutative ring `R` (transferred universally via `Polynomial.induction_of_Splits_of_injective_of_surjective`).
2. **Universal annihilation in commutative algebras**: whenever `f : R[X]` is monic and `x, y : A` satisfy `aeval x f = 0` and `aeval y g = 0` in any commutative `R`-algebra `A`, Bézout's resultant identity (`Polynomial.exists_mul_add_mul_eq_C_resultant`) yields `aeval (x + y) (f.addResultant g) = 0` and `aeval (x * y) (f.mulResultant g) = 0`, whence `minpoly K (x + y) ∣ (minpoly K x).addResultant (minpoly K y)` and `minpoly K (x * y) ∣ (minpoly K x).mulResultant (minpoly K y)` over any field `K`.
3. **Exact minimal-polynomial criteria in field extensions and biquadratic witnesses**: for algebraic elements `α, β` of a field extension `L / K`, equality `minpoly K (α + β) = (minpoly K α).addResultant (minpoly K β)` (and analogously for `α * β`) is equivalent both to `[K⟮α + β⟯ : K] = deg(minpoly K α) * deg(minpoly K β)` and to maximal compositum degree `[K⟮α⟯ ⊔ K⟮β⟯ : K] = [K⟮α⟯ : K] * [K⟮β⟯ : K]` together with primitive generation `K⟮α + β⟯ = K⟮α⟯ ⊔ K⟮β⟯`. Over `ℚ`, `(X ^ 2 - 2).addResultant (X ^ 2 - 3) = X ^ 4 - 10 * X ^ 2 + 1` is irreducible and equals `minpoly ℚ (√2 + √3)`, whereas `(X ^ 2 - 2).mulResultant (X ^ 2 - 3) = (X ^ 2 - 6) ^ 2` is reducible and strictly larger in degree than `minpoly ℚ (√2 * √3) = X ^ 2 - 6`.

**Main declarations**

- `Polynomial.addResultant`, `Polynomial.homogRev`, `Polynomial.mulResultant`: additive and multiplicative resultant elimination polynomials over any commutative ring `R`, with `_def`, `Polynomial.natDegree_homogRev_le`, `Polynomial.eval_C_homogRev`, `Polynomial.map_homogRev_of_natDegree_eq`, `Polynomial.map_homogRev`, `Polynomial.map_addResultant`, and `Polynomial.map_mulResultant`.
- `Polynomial.addResultant_eq_prod_roots`, `Polynomial.mulResultant_eq_prod_roots`, `Polynomial.Monic.addResultant`, `Polynomial.Monic.natDegree_addResultant`, `Polynomial.Monic.mulResultant`, `Polynomial.Monic.natDegree_mulResultant`: split root-product formulas, monicity, and exact degree `f.natDegree * g.natDegree` over arbitrary commutative rings.
- `Polynomial.aeval_add_addResultant_eq_zero`, `Polynomial.aeval_mul_mulResultant_eq_zero`, `minpoly.add_dvd_addResultant`, `minpoly.mul_dvd_mulResultant`: universal annihilation of sums and products in commutative algebras and minimal-polynomial divisibility.
- `minpoly.eq_addResultant_iff_finrank_eq`, `minpoly.eq_addResultant_tfae`, `minpoly.eq_mulResultant_iff_finrank_eq`, `minpoly.eq_mulResultant_tfae`: exact minimal-polynomial characterizations for `α + β` and `α * β` in field extensions.
- `Polynomial.addResultant_X_sq_sub_two_X_sq_sub_three`, `Polynomial.mulResultant_X_sq_sub_two_X_sq_sub_three`, `Polynomial.binary_resultant_sqrt_two_sqrt_three_witness`: concrete `[Nontrivial]` biquadratic computations and witnesses over `ℚ` and `ℝ`.

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*; [Tignol 2001](https://doi.org/10.1142/9789812384904), *Galois' Theory of Algebraic Equations*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Tschirnhaus Resultant Formula for Polynomial Images of Algebraic Elements

`PaperLib.FieldTheory.Minpoly.Tschirnhaus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Minpoly/Tschirnhaus.lean) · 16 public theorems · 0 definitions · 413 lines

Let `L / K` be a field extension, let `α : L` be algebraic over `K`, and let `P : K[X]`. Evaluating `P` on the left-multiplication matrix of `α` on `K⟮α⟯` identifies the characteristic polynomial of `Algebra.lmul K K⟮α⟯ (Polynomial.aeval (AdjoinSimple.gen K α) P)` with the Tschirnhaus transform `(minpoly K α).tschirnhausPolynomial P = Res_X(minpoly K α, Y - P(X))` (`Polynomial.tschirnhausPolynomial` from `TauCeti.RingTheory.Polynomial.Tschirnhaus`). Combining this resultant identity with the characteristic-polynomial power law from `PaperLib.FieldTheory.Minpoly.Charpoly` yields `(minpoly K α).tschirnhausPolynomial P = minpoly K (aeval α P) ^ (K⟮aeval α P⟯.relfinrank K⟮α⟯)` without any separability or ambient finite-dimensionality hypothesis.

**Main declarations**

- `Polynomial.aeval_tschirnhausPolynomial_eq_zero`, `minpoly.dvd_tschirnhausPolynomial`: universal annihilation of `aeval x P` by `f.tschirnhausPolynomial P` for monic `f` over any commutative ring and divisibility `minpoly K (aeval x P) ∣ (minpoly K x).tschirnhausPolynomial P` over commutative `K`-algebras.
- `IntermediateField.charpoly_lmul_aeval_gen_eq_tschirnhausPolynomial`, `minpoly.tschirnhausPolynomial_eq_pow`, `minpoly.tschirnhausPolynomial_eq_pow_of_adjoin_eq_top`: identifies the characteristic polynomial of `P(α)` on `K⟮α⟯` with `(minpoly K α).tschirnhausPolynomial P` and proves the minimal-polynomial power formula.
- `minpoly.rootSet_aeval_eq`, `minpoly.rootSet_aeval_eq_image`: identifies the root set of `minpoly K (aeval α P)` in any commutative domain `E` over `K` with that of `(minpoly K α).tschirnhausPolynomial P` and (when `minpoly K α` splits) with `(fun r ↦ aeval r P) '' (minpoly K α).rootSet E`.
- `minpoly.tschirnhausPolynomial_eq_minpoly_iff_adjoin_eq`, `minpoly.tschirnhausPolynomial_eq_minpoly_iff_natDegree_eq`, `minpoly.irreducible_tschirnhausPolynomial_iff_adjoin_eq`, `minpoly.tschirnhausPolynomial_eq_minpoly_tfae`, `IsSeparable.tschirnhausPolynomial_eq_minpoly_tfae`, `IsSeparable.tschirnhausAdmissible_minpoly_iff_adjoin_eq`, `IsSeparable.tschirnhausPolynomial_eq_minpoly_iff_tschirnhausAdmissible`, `IsSeparable.tschirnhausPolynomial_eq_minpoly_iff_separable`: four-way general and six-way separable equivalences for `(minpoly K α).tschirnhausPolynomial P = minpoly K (aeval α P)`.
- `Polynomial.tschirnhaus_sqrt_two_witness`: concrete `[Nontrivial]` witness over `ℚ` and `ℝ` exhibiting both admissible (`X + 1`) and non-admissible (`X ^ 2`) Tschirnhaus transforms of `minpoly ℚ (Real.sqrt 2)`.

**Sources**: [Tignol 2001](https://doi.org/10.1142/9789812384904), *Galois' Theory of Algebraic Equations*; [Cox 2012](https://doi.org/10.1002/9781118218457), *Galois Theory*; [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


