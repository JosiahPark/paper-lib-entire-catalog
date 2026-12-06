# Regular Sequence

Area `PaperLib.Computability.RegularSequence` of DeepMind's PaperLib: 9 modules, 194 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 52 | Bounded $k$-Kernels and $(R, k)$-Regular Sequences |
| `BasicExt` | 36 | `k`-Regular Sequences: Definition, Functoriality, and Noetherian Closure |
| `Closure` | 15 | Closure Properties, Shifts, Finite Modifications, and Dyadic Recurrences |
| `Convolution` | 16 | Finite-Range Equivalence, Affine Decimations, and Cauchy Convolution for Regular Sequences |
| `Growth` | 5 | Polynomial Growth Bounds for `(ℤ, k)`-Regular Sequences |
| `GrowthExt` | 14 | Entry-Sum Matrix Norms, Polynomial Growth Bounds, and Exponential Non-Regularity |
| `LinearRep` | 36 | Linear Representations, Kronecker Multiplication, and Subword-Sum Counting |
| `ModularReduction` | 14 | Integral Kernel Spans, Modular Automaticity Reductions, and Power Subsequences |
| `PartialSums` | 6 | Partial Sums and Finite Differences of Regular Sequences |

### Bounded $k$-Kernels and $(R, k)$-Regular Sequences

`PaperLib.Computability.RegularSequence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/Basic.lean) · 52 public theorems · 6 definitions · 1,131 lines

This module develops Allouche–Shallit $(R, k)$-regular sequences on top of `TauCeti.kernel` (`TauCeti.Computability.AutomaticSequence.Kernel`) and bridges `Computability.IsRegularSequence` (`PaperLib.Computability.RegularSequence.BasicExt`):

- `PaperLib.Computability.boundedKernel`: the $E$-bounded $k$-kernel $\{n \mapsto s(k^e n + r) \mid e \le E,\; r < k^e\}$ of a sequence `s : ℕ → Δ`.
- `PaperLib.Computability.IsKRegular`: a sequence `s : ℕ → M` into an `R`-module is `(R, k)`-regular if `Submodule.span R (TauCeti.kernel k s)` is finitely generated (`Submodule.FG`), coinciding with `Computability.IsRegularSequence` via `PaperLib.Computability.isKRegular_iff_isRegularSequence`.
- **One-step and finite-exponent characterizations**: `PaperLib.Computability.isKRegular_of_oneStep_boundedKernel`, `PaperLib.Computability.isKRegular_iff_exists_boundedKernel`, and `PaperLib.Computability.isKRegular_iff_exists_linearCombination`.
- **Algebraic closure without Noetherian hypotheses**: over any commutative ring `R` (via Hilbert's basis theorem on finitely generated subrings), `(R, k)`-regular sequences into an `R`-module are closed under addition, subtraction, scalar multiplication, finite sums, kernel elements, and arbitrary affine decimations `n ↦ s (m * n + c)`. Sequences `ℕ → R` form an `R`-submodule `PaperLib.Computability.isKRegularSubmodule`, subring `PaperLib.Computability.isKRegularSubring`, and `R`-subalgebra `PaperLib.Computability.isKRegularSubalgebra`, and are functorial under ring homomorphisms (`PaperLib.Computability.IsKRegular.map_ringHom`).
- **Automaticity bridge and separating witnesses**: `PaperLib.Computability.IsAutomatic.isKRegular`, `PaperLib.Computability.isKRegular_iff_isAutomatic_of_finite`, `PaperLib.Computability.isKRegular_natCast`, `PaperLib.Computability.not_isKRegular_nat_id`, `PaperLib.Computability.not_isKRegular_pow_int`, and `PaperLib.Computability.not_isKRegular_two_pow_sq`.

**Main definitions**

- `PaperLib.Computability.boundedKernel`
- `PaperLib.Computability.IsKRegular`
- `PaperLib.Computability.isKRegularSubmodule`
- `PaperLib.Computability.isKRegularSubring`
- `PaperLib.Computability.isKRegularSubalgebra`

**Main results**

- `PaperLib.Computability.isKRegular_iff_isRegularSequence`
- `PaperLib.Computability.boundedKernel_zero`, `PaperLib.Computability.boundedKernel_succ`, `PaperLib.Computability.kernel_eq_iUnion_boundedKernel`, `PaperLib.Computability.finite_boundedKernel`
- `PaperLib.Computability.span_boundedKernel_eq_span_kernel_of_oneStep`, `PaperLib.Computability.isKRegular_of_oneStep_boundedKernel`, `PaperLib.Computability.IsKRegular.exists_boundedKernel_span_eq`, `PaperLib.Computability.isKRegular_iff_exists_boundedKernel`, `PaperLib.Computability.isKRegular_iff_exists_linearCombination`
- `PaperLib.Computability.IsKRegular.add`, `PaperLib.Computability.IsKRegular.neg`, `PaperLib.Computability.IsKRegular.sub`, `PaperLib.Computability.IsKRegular.smul`, `PaperLib.Computability.IsKRegular.mul`, `PaperLib.Computability.IsKRegular.pow`, `PaperLib.Computability.IsKRegular.finset_sum`, `PaperLib.Computability.IsKRegular.finset_prod`, `PaperLib.Computability.IsKRegular.map_ringHom`
- `PaperLib.Computability.IsKRegular.of_mem_kernel`, `PaperLib.Computability.IsKRegular.comp_pow_mul_add`, `PaperLib.Computability.IsKRegular.comp_mul_add`, `PaperLib.Computability.IsKRegular.comp_add_right`, `PaperLib.Computability.IsKRegular.comp_add_one`
- `PaperLib.Computability.IsAutomatic.isKRegular`, `PaperLib.Computability.IsKRegular.isAutomatic_of_finite`, `PaperLib.Computability.isKRegular_iff_isAutomatic_of_finite`
- `PaperLib.Computability.isKRegular_natCast`, `PaperLib.Computability.isKRegular_natCast_int`, `PaperLib.Computability.not_isAutomatic_natCast_int`, `PaperLib.Computability.not_isKRegular_nat_id`, `PaperLib.Computability.not_isKRegular_pow_int`, `PaperLib.Computability.not_isKRegular_two_pow`, `PaperLib.Computability.not_isKRegular_two_pow_sq`

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; Eilenberg 1974, *Automata, Languages, and Machines, Vol. A*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*


### `k`-Regular Sequences: Definition, Functoriality, and Noetherian Closure

`PaperLib.Computability.RegularSequence.BasicExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/BasicExt.lean) · 36 public theorems · 1 definitions · 519 lines

This module introduces `Computability.IsRegularSequence k R a`, formalizing Allouche and Shallit's notion of a `k`-regular sequence with values in an `R`-module `M`: a sequence `a : ℕ → M` is `k`-regular over `R` if its `k`-kernel `TauCeti.kernel k a` spans a finitely generated `R`-submodule of `ℕ → M`.

**Main declarations**

- `Computability.IsRegularSequence`: `k`-regularity predicate `(Submodule.span R (kernel k a)).FG`.
- `Computability.isRegularSequence_iff`, `Computability.isRegularSequence_iff_exists_finset_subset`, `Computability.isRegularSequence_one`, `Computability.isRegularSequence_const`, `Computability.IsRegularSequence.of_isAutomatic`.
- `Computability.IsRegularSequence.comp_semilinear`, `Computability.IsRegularSequence.comp_linearMap`, `Computability.IsRegularSequence.map_ringHom`, `Computability.IsRegularSequence.neg`, `Computability.IsRegularSequence.const_smul`.
- `Computability.isRegularSequence_of_kernel_subset_fg`, `Computability.isRegularSequence_iff_exists_fg_kernel_subset`, `Computability.isRegularSequence_iff_exists_fg_invariant`.
- `Computability.IsRegularSequence.add`, `Computability.IsRegularSequence.sub`, `Computability.IsRegularSequence.finset_sum`, `Computability.isRegularSequence_pow_iff`.
- `Computability.IsRegularSequence.comp_add_one`, `Computability.IsRegularSequence.comp_add_right`, `Computability.IsRegularSequence.comp_add_left`, `Computability.IsRegularSequence.shiftRightPad`, `Computability.isRegularSequence_shiftRightPad_iff`, `Computability.IsRegularSequence.comp_sub`, `Computability.isRegularSequence_comp_sub_iff`, `Computability.isRegularSequence_comp_add_right_iff`, `Computability.isRegularSequence_comp_add_left_iff`, `Computability.IsRegularSequence.comp_mul_add`, `Computability.IsRegularSequence.comp_mul_left`, `Computability.IsRegularSequence.comp_mul_right`.
- `Computability.isRegularSequence_of_finite_ne`, `Computability.IsRegularSequence.of_finite_ne`, `Computability.isRegularSequence_congr_of_finite_ne`, `Computability.isRegularSequence_congr_of_eventually_eq`.
- `Computability.isRegularSequence_natCastIntSeq`, `Computability.not_isAutomatic_natCastIntSeq`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*; [Allouche & Shallit 2003](https://doi.org/10.1016/s0304-3975(03)00090-2), *The ring of k-regular sequences, II*


### Closure Properties, Shifts, Finite Modifications, and Dyadic Recurrences

`PaperLib.Computability.RegularSequence.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/Closure.lean) · 15 public theorems · 2 definitions · 414 lines

This module develops structural closure properties of `(R, k)`-regular sequences over left-Noetherian rings on top of `PaperLib.Computability.RegularSequence.Basic`:

- `PaperLib.Computability.isKRegular_iff_exists_submodule_fg`: over a left-Noetherian ring `R` and any `k : ℕ`, a sequence `s : ℕ → M` is `(R, k)`-regular iff it lies in a finitely generated `R`-submodule of `ℕ → M` closed under all decimations `b ↦ (n ↦ b (k * n + d))` (`d < k`).
- `PaperLib.Computability.regularSubmodule`, `PaperLib.Computability.mem_regularSubmodule`, `PaperLib.Computability.IsKRegular.add_of_isNoetherianRing`, `PaperLib.Computability.IsKRegular.sub_of_isNoetherianRing`, `PaperLib.Computability.IsKRegular.finset_sum_of_isNoetherianRing`: module closure of `(R, k)`-regular sequences over left-Noetherian rings and the commutative-ring submodule of regular sequences into an arbitrary module.
- `PaperLib.Computability.IsKRegular.comp_add_one_of_isNoetherianRing`, `PaperLib.Computability.IsKRegular.comp_add_of_isNoetherianRing`, `PaperLib.Computability.isKRegular_comp_add_iff`, `PaperLib.Computability.IsKRegular.shiftRightPad`, `PaperLib.Computability.isKRegular_shiftRightPad_iff`: forward and right-padded backward shift invariance.
- `PaperLib.Computability.isKRegular_congr_of_finite_ne`, `PaperLib.Computability.isKRegular_congr_of_eventually_eq`: invariance under modifying finitely many terms.
- `PaperLib.Computability.isKRegular_of_dyadic_recurrence`, `PaperLib.Computability.isKRegular_two_multiplicity`, `PaperLib.Computability.isKRegular_two_multiplicity_succ`: dyadic block-recurrence criterion and `(ℤ, 2)`-regularity of the `2`-adic valuation.

**Main definitions**

- `PaperLib.Computability.regularSubmodule`

**Main results**

- `PaperLib.Computability.isKRegular_iff_exists_submodule_fg`
- `PaperLib.Computability.mem_regularSubmodule`
- `PaperLib.Computability.IsKRegular.add_of_isNoetherianRing`, `PaperLib.Computability.IsKRegular.sub_of_isNoetherianRing`, `PaperLib.Computability.IsKRegular.finset_sum_of_isNoetherianRing`
- `PaperLib.Computability.IsKRegular.comp_add_one_of_isNoetherianRing`, `PaperLib.Computability.IsKRegular.comp_add_of_isNoetherianRing`, `PaperLib.Computability.isKRegular_comp_add_iff`, `PaperLib.Computability.IsKRegular.shiftRightPad`, `PaperLib.Computability.isKRegular_shiftRightPad_iff`
- `PaperLib.Computability.isKRegular_congr_of_finite_ne`, `PaperLib.Computability.isKRegular_congr_of_eventually_eq`
- `PaperLib.Computability.isKRegular_of_dyadic_recurrence`, `PaperLib.Computability.isKRegular_two_multiplicity`, `PaperLib.Computability.isKRegular_two_multiplicity_succ`

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*; [Allouche & Shallit 2003](https://doi.org/10.1016/s0304-3975(03)00090-2), *The ring of k-regular sequences, II*


### Finite-Range Equivalence, Affine Decimations, and Cauchy Convolution for Regular Sequences

`PaperLib.Computability.RegularSequence.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/Convolution.lean) · 16 public theorems · 0 definitions · 643 lines

This module extends `PaperLib.Computability.RegularSequence.Basic` and `PaperLib.Computability.RegularSequence.Closure` with:

- **Finite-range automaticity equivalence**: for `2 ≤ k`, a `(ℤ, k)`-regular sequence with finite range (in particular, valued in a finite additive commutative group) is `k`-automatic (`PaperLib.Computability.IsKRegular.isAutomatic_of_finite_range`, `PaperLib.Computability.isKRegular_iff_isAutomatic_of_finite_range`, `PaperLib.Computability.IsKRegular.isAutomatic_of_finite_target`).
- **Homomorphisms, pointwise products, and affine decimations**: post-composition with `M →ₗ[R] N` or `M →+ N` (`PaperLib.Computability.IsKRegular.comp_linearMap`, `PaperLib.Computability.IsKRegular.comp_hom`), pointwise scalar/ring multiplication (`PaperLib.Computability.IsKRegular.const_smul`, `PaperLib.Computability.IsKRegular.pointwise_smul`, `PaperLib.Computability.IsKRegular.mul_int`), and closure under arbitrary affine decimations `n ↦ s (m * n + c)` (`PaperLib.Computability.IsKRegular.comp_mul_add_of_isNoetherianRing`, `PaperLib.Computability.IsKRegular.comp_mul_left`, `PaperLib.Computability.IsKRegular.comp_mul_right`).
- **Cauchy convolution closure via Cartier operators**: over any commutative ring `A` and any nonzero radix `k`, `(ℤ, k)`-regular sequences are closed under `TauCeti.cauchyConv`, finite `Finset`-indexed Cauchy products, and iterated Cauchy powers (`PaperLib.Computability.IsKRegular.cauchyConv`, `PaperLib.Computability.IsKRegular.finsetProd_cauchyConv`, `PaperLib.Computability.IsKRegular.cauchyPow`).
- **Separating witnesses**: `PaperLib.Computability.isKRegular_two_id_sub_thueMorseSign` and `PaperLib.Computability.isKRegular_cauchyConv_const_one_int`.

**Main results**

- `PaperLib.Computability.IsKRegular.isAutomatic_of_finite_range`, `PaperLib.Computability.isKRegular_iff_isAutomatic_of_finite_range`, `PaperLib.Computability.IsKRegular.isAutomatic_of_finite_target`
- `PaperLib.Computability.IsKRegular.comp_linearMap`, `PaperLib.Computability.IsKRegular.comp_hom`, `PaperLib.Computability.IsKRegular.const_smul`, `PaperLib.Computability.IsKRegular.pointwise_smul`, `PaperLib.Computability.IsKRegular.mul_int`
- `PaperLib.Computability.IsKRegular.comp_mul_add_of_isNoetherianRing`, `PaperLib.Computability.IsKRegular.comp_mul_left`, `PaperLib.Computability.IsKRegular.comp_mul_right`
- `PaperLib.Computability.IsKRegular.cauchyConv`, `PaperLib.Computability.IsKRegular.finsetProd_cauchyConv`, `PaperLib.Computability.IsKRegular.cauchyPow`
- `PaperLib.Computability.isKRegular_two_id_sub_thueMorseSign`, `PaperLib.Computability.isKRegular_cauchyConv_const_one_int`

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*; [Allouche & Shallit 2003](https://doi.org/10.1016/s0304-3975(03)00090-2), *The ring of k-regular sequences, II*; [Becker 1994](https://doi.org/10.1006/jnth.1994.1093), *k-Regular Power Series and Mahler-Type Functional Equations*


### Polynomial Growth Bounds for `(ℤ, k)`-Regular Sequences

`PaperLib.Computability.RegularSequence.Growth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/Growth.lean) · 5 public theorems · 0 definitions · 258 lines

This module proves the Allouche–Shallit polynomial growth bound for `k`-regular sequences (`k ≥ 2`) valued in any normed abelian group `M`, built directly on top of `PaperLib.Computability.IsKRegular` from `PaperLib.Computability.RegularSequence.Basic`:

- `PaperLib.Computability.isKRegular_exists_norm_le_mul_pow`: `∃ B C, 0 ≤ B ∧ ∀ n ≥ 1, ‖a n‖ ≤ B * n ^ C`.
- `PaperLib.Computability.isKRegular_exists_norm_le_mul_pow_add_one`: `∃ B C, 0 ≤ B ∧ ∀ n, ‖a n‖ ≤ B * (n + 1) ^ C`.
- `PaperLib.Computability.isKRegular_exists_isBigO_pow`: `∃ C, a =O[Filter.atTop] fun n ↦ (n : ℝ) ^ C`.
- `PaperLib.Computability.isKRegular_exists_abs_le_mul_pow_int`: integer specialization `|(a n : ℝ)| ≤ B * n ^ C` for `n ≥ 1`.
- `PaperLib.Computability.not_isKRegular_int_two_pow`: exponential separation witness showing `n ↦ (2 : ℤ) ^ n` is not `(ℤ, k)`-regular for any `k ≥ 2`, while `2 ≤ k` cannot be omitted.

**Main results**

- `PaperLib.Computability.isKRegular_exists_norm_le_mul_pow`
- `PaperLib.Computability.isKRegular_exists_norm_le_mul_pow_add_one`
- `PaperLib.Computability.isKRegular_exists_isBigO_pow`
- `PaperLib.Computability.isKRegular_exists_abs_le_mul_pow_int`
- `PaperLib.Computability.not_isKRegular_int_two_pow`

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*


### Entry-Sum Matrix Norms, Polynomial Growth Bounds, and Exponential Non-Regularity

`PaperLib.Computability.RegularSequence.GrowthExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/GrowthExt.lean) · 14 public theorems · 1 definitions · 315 lines

This module establishes the polynomial growth bound for `k`-regular sequences over seminormed Noetherian rings (`2 ≤ k`) on top of `PaperLib.Computability.RegularSequence.LinearRep`, and derives the exponential non-regularity witness `n ↦ (2 ^ n : ℤ)` together with its base-`1` sharpness.

**Main declarations**

- `Computability.matrixSumNorm`, `Computability.matrixSumNorm_def`, `Computability.matrixSumNorm_nonneg`, `Computability.matrixSumNorm_zero`, `Computability.matrixSumNorm_mul_le`, `Computability.norm_dotProduct_mulVec_le`, `Computability.matrixSumNorm_evalMat_le`.
- `Computability.RegularLinearRep.norm_eval_le_rpow`, `Computability.RegularLinearRep.isBigO_rpow`, `Computability.IsRegularSequence.norm_le_rpow`, `Computability.IsRegularSequence.isBigO_rpow`, `Computability.IsRegularSequence.abs_int_le_rpow`, `Computability.IsRegularSequence.isBigO_rpow_int`.
- `Computability.not_isRegularSequence_two_pow`, `Computability.isRegularSequence_one_two_pow`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*


### Linear Representations, Kronecker Multiplication, and Subword-Sum Counting

`PaperLib.Computability.RegularSequence.LinearRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/LinearRep.lean) · 36 public theorems · 12 definitions · 972 lines

This module develops the matrix-linear-representation theory of `k`-regular sequences over Noetherian rings on top of `PaperLib.Computability.RegularSequence.Basic`.

**Main declarations**

- `Computability.RegularLinearRep`, `Computability.RegularLinearRep.evalMat`, `Computability.RegularLinearRep.eval`, `Computability.RegularLinearRep.const`.
- `Computability.RegularLinearRep.isRegularSequence`, `Computability.IsRegularSequence.exists_regularLinearRep`, `Computability.isRegularSequence_iff_exists_regularLinearRep`.
- `Computability.RegularLinearRep.kronecker`, `Computability.RegularLinearRep.evalMat_kronecker`, `Computability.RegularLinearRep.eval_kronecker`, `Computability.IsRegularSequence.mul`, `Computability.IsRegularSequence.pow`, `Computability.IsRegularSequence.finset_prod`, `Computability.regularSubring`.
- `Computability.orderedSumCount`, `Computability.orderedSumCount_nil`, `Computability.isRegularSequence_orderedSumCount`.
- `Computability.exists_regularLinearRep_natCast_dim_two`, `Computability.isRegularSequence_sq_intSeq`, `Computability.not_isAutomatic_sq_intSeq`, `Computability.isRegularSequence_orderedSumCount_parity`, `Computability.orderedSumCount_parity_one`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*


### Integral Kernel Spans, Modular Automaticity Reductions, and Power Subsequences

`PaperLib.Computability.RegularSequence.ModularReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/ModularReduction.lean) · 14 public theorems · 1 definitions · 465 lines

This module extends `PaperLib.Computability.RegularSequence.Basic` with integral-rational regularity equivalence, Allouche–Shallit modular reductions, power-subsequence eventual periodicity for $k$-automatic sequences, and modular non-regularity criteria:

- `PaperLib.Computability.isKRegular_rat_iff_int`: a sequence `n ↦ (x n : ℚ)` is `(ℚ, k)`-regular if and only if `x : ℕ → ℤ` is `(ℤ, k)`-regular.
- `PaperLib.Computability.IsKRegular.isAutomatic_modCast`, `PaperLib.Computability.IsKRegular.isAutomatic_modCast_rat`, `PaperLib.Computability.IsKRegular.isAutomatic_emod`, `PaperLib.Computability.IsKRegular.isAutomatic_natMod`, `PaperLib.Computability.IsKRegular.isAutomatic_natMod_rat`: for `2 ≤ k` and `m ≥ 1`, reducing a `(ℤ, k)`- or `(ℚ, k)`-regular integer sequence modulo `m` produces a `k`-automatic sequence in `ZMod m`, `ℤ`, or `ℕ`.
- `PaperLib.Computability.IsAutomatic.isEventuallyPeriodicSeq_pow_one`, `PaperLib.Computability.IsAutomatic.isEventuallyPeriodicSeq_pow`, `PaperLib.Computability.IsAutomatic.isEventuallyPeriodicSeq_pow_mul`: for `2 ≤ k` and `0 < r`, every `k`-automatic sequence `a : ℕ → Δ` is eventually periodic along `n ↦ a (k ^ n)`, `n ↦ a ((k ^ r) ^ n)`, and `n ↦ a (k ^ (r * n))`.
- `PaperLib.Computability.not_isKRegular_int_of_not_isAutomatic_natMod`, `PaperLib.Computability.not_isKRegular_rat_of_not_isAutomatic_natMod`: modular automaticity criteria for non-regularity, illustrated by positive (`PaperLib.Computability.isAutomatic_two_natCast_mod`), sharpness (`PaperLib.Computability.not_isAutomatic_two_natCast_zmodZero`), and indicator (`PaperLib.Computability.not_isKRegular_int_two_pow_sq_indicator`) witnesses.

**Main declarations**

- `PaperLib.Computability.isKRegular_rat_iff_int`
- `PaperLib.Computability.IsKRegular.isAutomatic_modCast`, `PaperLib.Computability.IsKRegular.isAutomatic_modCast_rat`, `PaperLib.Computability.IsKRegular.isAutomatic_emod`, `PaperLib.Computability.IsKRegular.isAutomatic_natMod`, `PaperLib.Computability.IsKRegular.isAutomatic_natMod_rat`
- `PaperLib.Computability.IsAutomatic.isEventuallyPeriodicSeq_pow_one`, `PaperLib.Computability.IsAutomatic.isEventuallyPeriodicSeq_pow`, `PaperLib.Computability.IsAutomatic.isEventuallyPeriodicSeq_pow_mul`
- `PaperLib.Computability.not_isKRegular_int_of_not_isAutomatic_natMod`, `PaperLib.Computability.not_isKRegular_rat_of_not_isAutomatic_natMod`, `PaperLib.Computability.isAutomatic_two_natCast_mod`, `PaperLib.Computability.not_isAutomatic_two_natCast_zmodZero`, `PaperLib.Computability.not_isKRegular_int_two_pow_sq_indicator`

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*; [Allouche & Shallit 2003](https://doi.org/10.1016/s0304-3975(03)00090-2), *The ring of k-regular sequences, II*


### Partial Sums and Finite Differences of Regular Sequences

`PaperLib.Computability.RegularSequence.PartialSums` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/RegularSequence/PartialSums.lean) · 6 public theorems · 2 definitions · 180 lines

This module proves the partial-sum closure theorem of Allouche and Shallit (1992, Theorem 2.5) for `(R, k)`-regular sequences over a left-Noetherian ring `R` on top of `PaperLib.Computability.RegularSequence.Closure`:

- Given a sequence `s : ℕ → M` into an `R`-module, its partial-sum sequence is `partialSum s n = ∑ j ∈ Finset.range n, s j`.
- Over any left-Noetherian ring `R`, `partialSum s` is `(R, k)`-regular if and only if `s` is `(R, k)`-regular (`PaperLib.Computability.isKRegular_partialSum_iff` and `PaperLib.Computability.isKRegular_partialSum`).

**Main declarations**

- `PaperLib.Computability.partialSum`, `PaperLib.Computability.partialSum_def`, `PaperLib.Computability.partialSum_zero`, `PaperLib.Computability.partialSum_succ`, `PaperLib.Computability.partialSum_succ_sub_self`: partial-sum operator on `ℕ → M` and basic telescoping identities.
- `PaperLib.Computability.isKRegular_partialSum`, `PaperLib.Computability.isKRegular_partialSum_iff`: closure of `(R, k)`-regular sequences under partial sums and equivalence via first differences over a left-Noetherian ring.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Allouche & Shallit 1992](https://doi.org/10.1016/0304-3975(92)90001-v), *The ring of k-regular sequences*


