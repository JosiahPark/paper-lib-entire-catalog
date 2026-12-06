# Regular

Area `PaperLib.RingTheory.Regular` of DeepMind's PaperLib: 8 modules, 218 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ColonPower` | 36 | Colon Ideals of Powers of Weakly Quasi-Regular Sequences |
| `Extension` | 19 | Polynomial Module McCoy Theorem and Adic Completion Permanence for Regular Sequences |
| `Homology` | 19 | Homological Acyclicity and Derived Tensor Vanishing for Regular Sequences |
| `LinearType` | 12 | Micali's Linear-Type Theorem, Adic Separatedness Converse, and Idealization Counterexample |
| `Permutability` | 38 | Permutability of Regular Sequences, Subsequence Characterizations, and Graded Modules |
| `QuasiRegular/Basic` | 34 | Quasi-Regular Sequences, Associated Graded Presentations, and Normal Flatness |
| `QuasiRegular/Matsumura` | 20 | Matsumura's Quasi-Regularity Theorem for Weakly Regular Sequences |
| `Transformation` | 40 | Multiplicative Slot Factorizations, Exponentiation, and Triangular Transformations |

### Colon Ideals of Powers of Weakly Quasi-Regular Sequences

`PaperLib.RingTheory.Regular.ColonPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Regular/ColonPower.lean) · 36 public theorems · 0 definitions · 501 lines

For a commutative ring $R$ and a nonempty finite sequence $r = (r_1, \dots, r_n)$ generating $I = (r_1, \dots, r_n) \subseteq R$, this module proves that whenever $r$ is weakly $R$-quasi-regular (in particular, whenever $r$ is weakly $R$-regular), the colon ideal of any positive power $I^{k+1}$ with respect to $I$ satisfies $(I^{k+1} :_R I) = I^k$.

**Main declarations**

- `RingTheory.Sequence.IsWeaklyQuasiRegular.mem_ofList_pow_smul_top_of_getElem_smul_mem`, `RingTheory.Sequence.IsWeaklyQuasiRegular.mem_ofList_pow_smul_top_iff_forall_mem`, `RingTheory.Sequence.IsWeaklyRegular.mem_ofList_pow_smul_top_of_getElem_smul_mem`, `RingTheory.Sequence.IsWeaklyRegular.mem_ofList_pow_smul_top_iff_forall_mem`
- `Ideal.colon_singleton_ofList_pow_succ_of_isWeaklyQuasiRegular`, `Ideal.colon_ofList_pow_succ_of_isWeaklyQuasiRegular`, `Ideal.colon_ofList_pow_succ_of_isWeaklyRegular`, `Ideal.colon_sq_ofList_of_isWeaklyQuasiRegular`, `Ideal.colon_sq_ofList_of_isWeaklyRegular`, `Ideal.colon_pow_three_ofList_of_isWeaklyQuasiRegular`, `Ideal.colon_pow_three_ofList_of_isWeaklyRegular`
- `Ideal.colon_le_pow_of_le_pow_succ_of_isWeaklyQuasiRegular`, `Ideal.colon_le_pow_of_le_pow_succ_of_isWeaklyRegular`, `Ideal.colon_le_of_le_sq_of_ofList_of_isWeaklyQuasiRegular`, `Ideal.colon_le_of_le_sq_of_ofList`, `Ideal.colon_le_sq_of_le_pow_three_of_ofList_of_isWeaklyQuasiRegular`, `Ideal.colon_le_sq_of_le_pow_three_of_ofList`
- `Ideal.colon_ofList_ofFn_pow_succ_of_isWeaklyQuasiRegular`, `Ideal.colon_ofList_ofFn_pow_succ_of_isWeaklyRegular`, `Ideal.colon_sq_ofList_ofFn_of_isWeaklyQuasiRegular`, `Ideal.colon_sq_ofList_ofFn`, `Ideal.colon_pow_three_ofList_ofFn_of_isWeaklyQuasiRegular`, `Ideal.colon_pow_three_ofList_ofFn`, `Ideal.colon_le_of_le_sq_of_ofList_ofFn`, `Ideal.colon_le_sq_of_le_pow_three_of_ofList_ofFn`, `Ideal.colon_span_range_pow_succ_of_isWeaklyQuasiRegular`, `Ideal.colon_span_range_pow_succ_of_isWeaklyRegular`, `Ideal.colon_sq_span_range`, `Ideal.colon_pow_three_span_range`, `Ideal.colon_le_of_le_sq_of_span_range`, `Ideal.colon_le_sq_of_le_pow_three_of_span_range`
- `Ideal.colon_pow_succ_ofList_two_int`, `Ideal.colon_sq_ofList_two_int`, `Ideal.not_colon_pow_three_ofList_two_zmod_four`, `Ideal.not_colon_sq_ofList_four_zmod_eight`, `Ideal.not_colon_sq_ofList_nil_int`

**Literature-linked results**

- *theorem, exact match* — Colon-power identity (I^{d+1} :_M r_i) = I^d M and (I^{d+1} : I) = I^d for nonempty weakly quasi-regular and weakly regular sequences (6 declarations; Bruns & Herzog 1998)
- *theorem, close match* — Form-ring freeness and power-colon equalities for quasi-regular sequences (2 declarations; Valabrega & Valla 1978)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Valabrega & Valla 1978](https://doi.org/10.1017/s0027763000018225), *Form rings and regular sequences*


### Polynomial Module McCoy Theorem and Adic Completion Permanence for Regular Sequences

`PaperLib.RingTheory.Regular.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Regular/Extension.lean) · 19 public theorems · 4 definitions · 595 lines

This module develops polynomial-module and `I`-adic completion extension / descent properties for regular elements, weakly regular sequences, and regular sequences over commutative rings:

- **McCoy's theorem and sequence permanence on `PolynomialModule R M`** (`PolynomialModule.isSMulRegular_iff_torsionBySet_eq_bot`, `PolynomialModule.isSMulRegular_iff_forall_coeff_smul_eq_zero`, `PolynomialModule.isWeaklyRegular_map_C_iff`, `PolynomialModule.isWeaklyRegular_iff`, `PolynomialModule.isRegular_map_C_iff`, `PolynomialModule.isRegular_iff`, `PolynomialModule.isWeaklyRegular_map_C_append_X`, `PolynomialModule.isRegular_map_C_append_X_iff`): characterization of `M[X]`-regular polynomials in `R[X]` by vanishing simultaneous coefficient torsion on `M`, two-way transfer of weak and strict sequence regularity between `M` and `M[X]`, and extension by the indeterminate `X`.
- **Adic completion permanence and faithfully flat descent** (`IsSMulRegular.adicCompletion_of_finite`, `RingTheory.Sequence.IsWeaklyRegular.adicCompletion_of_finite`, `RingTheory.Sequence.IsWeaklyRegular.adicCompletion_map_algebraMap_of_finite`, `AdicCompletion.isSMulRegular_iff_of_le_jacobson`, `AdicCompletion.isWeaklyRegular_iff_of_le_jacobson`, `AdicCompletion.isRegular_iff_of_le_jacobson`, and maximal-ideal local specializations): flat ascent of regular elements and weakly regular sequences to `AdicCompletion I M` for finitely generated modules over Noetherian rings, and two-way faithfully flat descent when `I` lies in the Jacobson radical.

**Main declarations**

- `PolynomialModule.isSMulRegular_iff_forall_coeff_smul_eq_zero`, `PolynomialModule.isSMulRegular_iff_torsionBySet_eq_bot`, `PolynomialModule.isSMulRegular_ring_iff`, `PolynomialModule.isSMulRegular_X`, `PolynomialModule.isWeaklyRegular_map_C_iff`, `PolynomialModule.isWeaklyRegular_iff`, `PolynomialModule.isRegular_map_C_iff`, `PolynomialModule.isRegular_iff`, `PolynomialModule.isWeaklyRegular_map_C_append_X`, `PolynomialModule.isRegular_map_C_append_X_iff`
- `IsSMulRegular.adicCompletion_of_finite`, `RingTheory.Sequence.IsWeaklyRegular.adicCompletion_map_algebraMap_of_finite`, `RingTheory.Sequence.IsWeaklyRegular.adicCompletion_of_finite`, `AdicCompletion.isSMulRegular_iff_of_le_jacobson`, `AdicCompletion.isWeaklyRegular_iff_of_le_jacobson`, `AdicCompletion.isRegular_iff_of_le_jacobson`, `AdicCompletion.isSMulRegular_iff_of_le_maximalIdeal`, `AdicCompletion.isWeaklyRegular_iff_of_le_maximalIdeal`, `AdicCompletion.isRegular_iff_of_le_maximalIdeal`

**Literature-linked results**

- *theorem, exact match* — McCoy zero-divisor theorem on M[X], polynomial extension of regular sequences by X, and faithfully flat descent/ascent of regular sequences to I-adic completions (6 declarations; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Northcott 1968](https://doi.org/10.1017/cbo9780511565922), *Lessons on Rings, Modules and Multiplicities*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Homological Acyclicity and Derived Tensor Vanishing for Regular Sequences

`PaperLib.RingTheory.Regular.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Regular/Homology.lean) · 19 public theorems · 11 definitions · 740 lines

This module develops the homological properties of regular elements and weakly regular sequences over commutative rings:

- **Short exact sequence reduction and transfer of weak regularity** (`Submodule.mapQ_ofList_injective_of_isWeaklyRegular`, `Submodule.mapQ_ofList_surjective`, `Submodule.mapQ_ofList_exact_of_isWeaklyRegular`, `RingTheory.Sequence.IsWeaklyRegular.of_shortExact_left_right`, `RingTheory.Sequence.IsWeaklyRegular.of_shortExact_mid_right`): for any short exact sequence `0 → A → B → C → 0` of `R`-modules and `rs : List R`, weak regularity of `rs` on `C` keeps the reduced sequence modulo `Ideal.ofList rs • ⊤` short exact, and weak regularity transfers from `(A, C)` to `B` and from `(B, C)` to `A`.
- **Acyclicity of chain complexes modulo weakly regular sequences** (`ChainComplex.quotOfList`, `ChainComplex.isWeaklyRegular_range_d`, `ChainComplex.exactAt_succ_quotOfList`, `ChainComplex.quotOfListHomologyZeroEquiv`, `ChainComplex.exactAt_quotOfList_of_surjective_d_one_zero`): weak-regularity transfer to boundary submodules and positive-degree exactness of quotient complexes for `ℕ`-indexed chain complexes in `ModuleCat.{v} R` that are exact in positive degrees with `rs` weakly regular on every `C_k` and on `H_0(C)`.
- **Derived tensor (`Tor`) calculation and vanishing** (`ModuleCat.isZero_Tor_add_two_quotSMulTop`, `ModuleCat.torOneQuotSMulTopLinearEquiv`, `ModuleCat.isZero_Tor_add_two_quotient_span_singleton`, `ModuleCat.torOneQuotientSpanSingletonLinearEquiv`, `ModuleCat.isZero_Tor_one_quotient_span_singleton_iff`, `ModuleCat.isZero_Tor_succ_quotient_ofList_of_flat`, `ModuleCat.isZero_Tor_succ_quotient_ofList_of_flat_of_ring`, `ModuleCat.isZero_Tor_succ_quotient_ofList`): vanishing of `Tor_{k+2}^R(F ⧸ x F, M)` and the connecting-morphism isomorphism `Tor_1^R(F ⧸ x F, M) ≃ₗ[R] Submodule.torsionBy R (F ⊗[R] M) x` for flat `F` and `F`-regular `x`, specialized to `R ⧸ Ideal.span {x}`, together with positive `Tor` vanishing `Tor_{k+1}^R(F ⧸ I F, M) = 0` and `Tor_{k+1}^R(R ⧸ I, M) = 0` for mutually weakly regular sequences.
- **Concrete `[Nontrivial]` `Tor_1` witnesses** over `ℤ` (`ModuleCat.nontrivial_tor_one_int_quotient_two_self`, `ModuleCat.isZero_tor_one_int_quotient_two_three`).

**Main declarations**

- `Submodule.mapQ_ofList_surjective`, `Submodule.mapQ_ofList_exact_of_isWeaklyRegular`, `Submodule.mapQ_ofList_injective_of_isWeaklyRegular`, `RingTheory.Sequence.IsWeaklyRegular.of_shortExact_left_right`, `RingTheory.Sequence.IsWeaklyRegular.of_shortExact_mid_right`
- `ChainComplex.quotOfList`, `ChainComplex.quotOfList_def`, `ChainComplex.quotOfList_X`, `ChainComplex.quotOfList_d`, `ChainComplex.isWeaklyRegular_range_d`, `ChainComplex.exactAt_succ_quotOfList`, `ChainComplex.quotOfListHomologyZeroEquiv`, `ChainComplex.exactAt_quotOfList_of_surjective_d_one_zero`
- `ModuleCat.isZero_Tor_add_two_quotSMulTop`, `ModuleCat.torOneQuotSMulTopLinearEquiv`, `ModuleCat.isZero_Tor_add_two_quotient_span_singleton`, `ModuleCat.torOneQuotientSpanSingletonLinearEquiv`, `ModuleCat.isZero_Tor_one_quotient_span_singleton_iff`, `ModuleCat.isZero_Tor_succ_quotient_ofList_of_flat`, `ModuleCat.isZero_Tor_succ_quotient_ofList_of_flat_of_ring`, `ModuleCat.isZero_Tor_succ_quotient_ofList`
- `ModuleCat.nontrivial_tor_one_int_quotient_two_self`, `ModuleCat.isZero_tor_one_int_quotient_two_three`

**Literature-linked results**

- *theorem, exact match* — Exactness of (- ⊗ R/(r)) on M-regular short exact sequences, acyclicity of C/(r)C, and Tor_i^R(R/(r₁,…,r_n), M) = 0 (i ≥ 1) when r is R- and M-regular (6 declarations; Matsumura 1987)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Micali's Linear-Type Theorem, Adic Separatedness Converse, and Idealization Counterexample

`PaperLib.RingTheory.Regular.LinearType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Regular/LinearType.lean) · 12 public theorems · 5 definitions · 852 lines

Building on `PaperLib.RingTheory.Regular.QuasiRegular`, this module proves Micali's theorem that every ideal generated by an arbitrary-length weakly $R$-regular sequence is of linear type (`SymmetricAlgebra R I ≃ₐ[R] reesAlgebra I`), establishes Matsumura's adic separatedness converse for weakly quasi-regular sequences along with its Noetherian Jacobson-radical and local-ring equivalences, and formalizes the divisible idealization counterexample $A = \mathbb{Z} \ltimes (\mathbb{Q} / \mathbb{Z})$ in which `[(2, 0)]` is quasi-regular yet a zero-divisor.

**Main declarations**

- `RingTheory.Sequence.IsWeaklyRegular.mem_linearSyzygyIdeal_of_isHomogeneous`, `RingTheory.Sequence.IsWeaklyRegular.isLinearType`, `RingTheory.Sequence.IsWeaklyRegular.symmetricEquivReesAlgebra`
- `RingTheory.Sequence.IsWeaklyQuasiRegular.quotSMulTop_of_cons`, `RingTheory.Sequence.IsWeaklyQuasiRegular.isWeaklyRegular_of_iInf_pow_smul_eq_bot`, `RingTheory.Sequence.isWeaklyRegular_iff_isWeaklyQuasiRegular_of_subset_jacobson_annihilator`, `RingTheory.Sequence.isRegular_iff_isQuasiRegular_of_subset_jacobson_annihilator`, `IsLocalRing.isWeaklyRegular_iff_isWeaklyQuasiRegular_of_subset_maximalIdeal`, `IsLocalRing.isRegular_iff_isQuasiRegular_of_subset_maximalIdeal`
- `RingTheory.Sequence.RatModInt`, `RingTheory.Sequence.DivisibleIdealization`, `RingTheory.Sequence.mem_ofList_inl_two_pow_iff`, `RingTheory.Sequence.isQuasiRegular_inl_two_trivSqZeroExt_ratModInt`, `RingTheory.Sequence.not_isWeaklyRegular_inl_two_trivSqZeroExt_ratModInt`

**Literature-linked results**

- *theorem, exact match* — Micali's theorem: every ideal generated by a weakly R-regular sequence of arbitrary finite length is of linear type (2 declarations; Micali 1964)
- *theorem, exact match* — Equivalence of regular and quasi-regular sequences over Noetherian local rings via Krull intersection, and failure on non-Noetherian ℤ ⋉ (ℚ/ℤ) (5 declarations; Matsumura 1987)

**Sources**: [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Micali 1964](https://doi.org/10.5802/aif.173), *Sur les algèbres universelles*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Permutability of Regular Sequences, Subsequence Characterizations, and Graded Modules

`PaperLib.RingTheory.Regular.Permutability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Regular/Permutability.lean) · 38 public theorems · 3 definitions · 935 lines

Sequential regularity of a list of ring elements on a module depends in general on the order of its entries, even over Noetherian polynomial domains. This module develops the unconditional and graded permutability theory of `RingTheory.Sequence.IsWeaklyRegular` and `RingTheory.Sequence.IsRegular` over arbitrary commutative rings and modules:

1. **Adjacent transpositions**: For a weakly `M`-regular (or `M`-regular) sequence `u ++ a :: b :: v`, swapping the adjacent pair `a, b` preserves weak `M`-regularity (or `M`-regularity) if and only if `b` is regular on `M ⧸ (Ideal.ofList u • ⊤)` (`IsWeaklyRegular.swap_pair_iff`, `IsRegular.swap_pair_iff`, `IsWeaklyRegular.cons_swap_iff`, `IsRegular.cons_swap_iff`, `IsWeaklyRegular.append_swap_iff`, `IsRegular.append_swap_iff`).
2. **Subsequence characterization of permutability (Stacks Tag `07DW`)**: Over any commutative ring `R` and any `R`-module `M`, every permutation of `rs : List R` is weakly `M`-regular (respectively `M`-regular) if and only if every order-preserving sublist of `rs` is weakly `M`-regular (respectively `M`-regular) (`forall_perm_isWeaklyRegular_iff_forall_sublist`, `forall_perm_isRegular_iff_forall_sublist`).
3. **Graded permutability on bounded-below modules without Noetherian or finiteness hypotheses**: For a commutative ring `R` with `k`-submodules `𝒜 : ℕ → Submodule k R` acting compatibly by degree shifts on an internally `ℤ`-graded `R`-module `M = ⨁ i, ℳ i` whose homogeneous pieces vanish below some integer `b₀`, any weakly `M`-regular sequence of homogeneous elements of strictly positive degrees remains weakly `M`-regular under all permutations and all sublists, and when `M` is nontrivial properness `(⊤ : Submodule R M) ≠ Ideal.ofList rs • ⊤` holds automatically (`IsWeaklyRegular.of_perm_of_bddBelow_graded`, `top_ne_ofList_smul_of_bddBelow_graded`, `isRegular_iff_isWeaklyRegular_of_bddBelow_graded`, `IsRegular.of_perm_of_bddBelow_graded`), with direct specializations to internally `ℕ`-graded modules (`of_perm_of_natGraded`) and internally `ℕ`-graded commutative rings (`of_perm_of_gradedRing`).
4. **Three-variable polynomial obstruction and bivariate graded witness**: In `MvPolynomial (Fin 3) ℤ`, the inhomogeneous sequence `[X 0 - 1, X 0 * X 1, X 0 * X 2]` is regular with quotient isomorphic to `ℤ` (`isRegular_mvPolynomial_fin_three_inhomogeneous`, `mvPolynomialFinThreeQuotEquiv`), whereas neither the permuted sequence `[X 0 * X 1, X 0 * X 2, X 0 - 1]` nor its length-`2` sublist `[X 0 * X 1, X 0 * X 2]` is weakly regular (`exists_isRegular_and_perm_not_isWeaklyRegular`). Conversely, on `MvPolynomial (Fin 2) ℤ`, positive-degree homogeneity guarantees regularity of every permutation of `[X 0, X 1]` (`forall_perm_isRegular_mvPolynomial_fin_two`, `exists_forall_perm_isRegular_mvPolynomial_fin_two`).

**Main declarations**

- `Ideal.ofList_eq_of_perm`: permutation invariance of `Ideal.ofList`.
- `RingTheory.Sequence.IsWeaklyRegular.swap_pair_iff`, `RingTheory.Sequence.IsRegular.swap_pair_iff`, `RingTheory.Sequence.IsWeaklyRegular.cons_swap_iff`, `RingTheory.Sequence.IsRegular.cons_swap_iff`, `RingTheory.Sequence.IsWeaklyRegular.append_swap_iff`, `RingTheory.Sequence.IsRegular.append_swap_iff`: adjacent-transposition criteria for weakly regular and regular sequences.
- `RingTheory.Sequence.isWeaklyRegular_cons_of_forall_sublist_concat`, `RingTheory.Sequence.forall_perm_isWeaklyRegular_iff_forall_sublist`, `RingTheory.Sequence.forall_perm_isRegular_iff_forall_sublist`: equivalence between permutation invariance and sublist regularity over arbitrary rings and modules.
- `Submodule.isHomogeneous_ofList_smul_top`: homogeneity of `Ideal.ofList s • ⊤` generated by homogeneous elements acting on a `ℤ`-decomposed module.
- `RingTheory.Sequence.IsWeaklyRegular.of_perm_of_bddBelow_graded`, `RingTheory.Sequence.IsWeaklyRegular.sublist_of_bddBelow_graded`, `RingTheory.Sequence.top_ne_ofList_smul_of_bddBelow_graded`, `RingTheory.Sequence.isRegular_iff_isWeaklyRegular_of_bddBelow_graded`, `RingTheory.Sequence.IsRegular.of_perm_of_bddBelow_graded`, `RingTheory.Sequence.IsRegular.sublist_of_bddBelow_graded`: permutability, sublist stability, and automatic properness on bounded-below `ℤ`-graded modules.
- `RingTheory.Sequence.IsWeaklyRegular.of_perm_of_natGraded`, `RingTheory.Sequence.IsWeaklyRegular.sublist_of_natGraded`, `RingTheory.Sequence.top_ne_ofList_smul_of_natGraded`, `RingTheory.Sequence.isRegular_iff_isWeaklyRegular_of_natGraded`, `RingTheory.Sequence.IsRegular.of_perm_of_natGraded`, `RingTheory.Sequence.IsRegular.sublist_of_natGraded`, `RingTheory.Sequence.IsWeaklyRegular.of_perm_of_gradedRing`, `RingTheory.Sequence.IsWeaklyRegular.sublist_of_gradedRing`, `RingTheory.Sequence.top_ne_ofList_smul_of_gradedRing`, `RingTheory.Sequence.isRegular_iff_isWeaklyRegular_of_gradedRing`, `RingTheory.Sequence.IsRegular.of_perm_of_gradedRing`, `RingTheory.Sequence.IsRegular.sublist_of_gradedRing`: specializations to internally `ℕ`-graded modules and internally `ℕ`-graded commutative rings (`M = R`).
- `RingTheory.Sequence.isRegular_mvPolynomial_fin_three_inhomogeneous`, `RingTheory.Sequence.mvPolynomialFinThreeQuotEquiv`, `RingTheory.Sequence.not_isWeaklyRegular_mvPolynomial_fin_three_pair`, `RingTheory.Sequence.not_isWeaklyRegular_mvPolynomial_fin_three_perm`, `RingTheory.Sequence.exists_isRegular_and_perm_not_isWeaklyRegular`, `RingTheory.Sequence.forall_perm_isRegular_mvPolynomial_fin_two`, `RingTheory.Sequence.exists_forall_perm_isRegular_mvPolynomial_fin_two`: explicit `[Nontrivial]` separation counterexample in `MvPolynomial (Fin 3) ℤ` and positive graded witness in `MvPolynomial (Fin 2) ℤ`.

**Literature-linked results**

- *theorem, exact match* — Permutability and sublist regularity of positive-degree homogeneous regular sequences on bounded-below ℤ-graded modules, contrasted with inhomogeneous permutation failure in ℚ[x, y, z] (5 declarations; Matsumura 1987)
- *theorem, exact match* — Automatic non-triviality M ≠ IM and permutation/subsequence stability of homogeneous regular sequences (2 declarations; Bruns & Herzog 1998)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Quasi-Regular Sequences, Associated Graded Presentations, and Normal Flatness

`PaperLib.RingTheory.Regular.QuasiRegular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Regular/QuasiRegular/Basic.lean) · 34 public theorems · 7 definitions · 727 lines

For a finite sequence $r = (r_1, \dots, r_n)$ in a commutative ring $R$ generating $I = (r_1, \dots, r_n)$ and an $R$-module $M$, this module defines weak quasi-regularity and quasi-regularity (`RingTheory.Sequence.IsWeaklyQuasiRegular`, `RingTheory.Sequence.IsQuasiRegular`), constructs the canonical $(R / I)$-algebra presentation `Ideal.AssociatedGraded.mvPolynomialEval` of $\mathrm{gr}_I(R)$, and establishes the zero-relation criterion, associated graded polynomial isomorphism, conormal freeness, and Hironaka normal flatness along $I$.

**Main declarations**

- `RingTheory.Sequence.evalMonomial`, `RingTheory.Sequence.IsWeaklyQuasiRegular`, `RingTheory.Sequence.IsQuasiRegular`, `RingTheory.Sequence.isWeaklyQuasiRegular_iff_eq_zero`
- `Ideal.AssociatedGraded.mvPolynomialEval`, `Ideal.AssociatedGraded.mvPolynomialEval_surjective`, `RingTheory.Sequence.isWeaklyQuasiRegular_ring_iff_bijective_mvPolynomialEval`, `RingTheory.Sequence.IsWeaklyQuasiRegular.associatedGradedAlgEquiv`, `RingTheory.Sequence.IsWeaklyQuasiRegular.gradedPieceBasis`, `RingTheory.Sequence.IsWeaklyQuasiRegular.cotangentBasis`, `RingTheory.Sequence.IsWeaklyQuasiRegular.isNormallyFlat`

**Literature-linked results**

- *theorem, exact match* — Characterization of weakly R-quasi-regular sequences by bijectivity of the canonical presentation (R/I)[X₁,…,X_n] → gr_I(R) (1 declaration; Valabrega & Valla 1978)
- *theorem, close match* — Hironaka normal flatness: freeness of I^d/I^{d+1} over R/I for ideals generated by quasi-regular sequences (1 declaration; Hironaka 1964)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Valabrega & Valla 1978](https://doi.org/10.1017/s0027763000018225), *Form rings and regular sequences*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*


### Matsumura's Quasi-Regularity Theorem for Weakly Regular Sequences

`PaperLib.RingTheory.Regular.QuasiRegular.Matsumura` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Regular/QuasiRegular/Matsumura.lean) · 20 public theorems · 4 definitions · 467 lines

For a finite sequence $r = (r_1, \dots, r_n)$ in a commutative ring $R$ and an $R$-module $M$, this module develops multi-index extension and restriction helpers on appended sequences `rs' ++ [b]` and proves Matsumura's theorems that every weakly $M$-regular (resp. $M$-regular) sequence is unconditionally weakly $M$-quasi-regular (resp. $M$-quasi-regular), together with Matsumura's power-regularity theorem for $b^j$ on $M / (r')^k M$ and concrete `[Nontrivial]` witnesses over $\mathbb{Z}$.

**Main declarations**

- `RingTheory.Sequence.finCastAppend`, `RingTheory.Sequence.finLastAppend`, `RingTheory.Sequence.extendSnoc`, `RingTheory.Sequence.restrictInit`, `RingTheory.Sequence.sum_degree_append_le`
- `RingTheory.Sequence.IsWeaklyRegular.isWeaklyQuasiRegular`, `RingTheory.Sequence.IsWeaklyRegular.isSMulRegular_quotient_ofList_pow`, `RingTheory.Sequence.IsRegular.isQuasiRegular`
- `RingTheory.Sequence.isQuasiRegular_two_int`, `RingTheory.Sequence.not_isQuasiRegular_zero_int`

**Literature-linked results**

- *theorem, exact match* — Matsumura's Theorem 16.2: every (weakly) M-regular sequence is (weakly) M-quasi-regular, and the last element b is regular on M / I'^d M for all d ≥ 0 (3 declarations; Matsumura 1987)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Multiplicative Slot Factorizations, Exponentiation, and Triangular Transformations

`PaperLib.RingTheory.Regular.Transformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Regular/Transformation.lean) · 40 public theorems · 3 definitions · 918 lines

This module develops the unconditional transformation calculus of regular elements, weakly regular sequences (`RingTheory.Sequence.IsWeaklyRegular`), and regular sequences (`RingTheory.Sequence.IsRegular`) over an arbitrary commutative ring `R` and `R`-module `M`, without Noetherian, local, or finiteness hypotheses:

1. **Multiplicative quotient short exact sequence and modulo reduction**:
- `QuotSMulTop.mulInl` and `QuotSMulTop.mulProj`: canonical `R`-linear maps `M ⧸ a M →ₗ[R] M ⧸ (a * b) M` (`mk m ↦ mk (b • m)`) and `M ⧸ (a * b) M →ₗ[R] M ⧸ b M` (`mk x ↦ mk x`), satisfying `QuotSMulTop.mulProj_surjective`, `QuotSMulTop.exact_mulInl_mulProj`, and `QuotSMulTop.mulInl_injective_of_isSMulRegular`.
- `QuotSMulTop.map_injective_of_exact_of_isSMulRegular`: short exact sequences `0 → A → B → C → 0` remain short exact modulo `c` whenever `c` is `C`-regular.
2. **Kaplansky's multiplicative-slot equivalence**:
- `RingTheory.Sequence.isWeaklyRegular_append_mul_iff`, `RingTheory.Sequence.isWeaklyRegular_mul_cons_iff`, and `RingTheory.Sequence.isWeaklyRegular_append_mul_singleton_iff`: `u ++ (a * b) :: v` is weakly `M`-regular if and only if both `u ++ a :: v` and `u ++ b :: v` are weakly `M`-regular.
- `RingTheory.Sequence.IsRegular.append_mul`, `RingTheory.Sequence.IsRegular.or_of_append_mul`, `RingTheory.Sequence.isRegular_append_mul_iff_of_top_ne_smul`, `RingTheory.Sequence.isRegular_append_mul_iff_of_mem_ideal`, `RingTheory.Sequence.isRegular_append_mul_iff_of_mem_jacobson_annihilator`, and `IsLocalRing.isRegular_append_mul_iff_of_mem_maximalIdeal`: sharp properness criteria and equivalences for `M`-regular sequences.
3. **Unconditional bidirectional power permanence**:
- `RingTheory.Sequence.powList`: entrywise exponentiation `(r₁ ^ e₁, …, rₙ ^ eₙ)` of a list `rs : List R` along `e : Fin rs.length → ℕ`.
- `Ideal.ofList_pow_le_ofList_powList`, `Ideal.smul_top_powList_eq_top_iff`, `RingTheory.Sequence.isWeaklyRegular_powList_iff`, and `RingTheory.Sequence.isRegular_powList_iff`: for positive exponents `∀ i, e i ≠ 0`, both module-expansion properness `(r ^ e) M = M ↔ (r) M = M` and (weak) `M`-regularity are unconditionally invariant.
- `RingTheory.Sequence.isWeaklyRegular_map_pow_iff`, `RingTheory.Sequence.isRegular_map_pow_iff`, and `RingTheory.Sequence.IsWeaklyRegular.isSMulRegular_quotient_powList_pow`: uniform-power equivalences for `rs.map (· ^ k)` (`k ≠ 0`) and regularity of `b ^ j` on `M ⧸ (r ^ e) M` when `rs ++ [b]` is weakly `M`-regular.
4. **Unit-diagonal lower-triangular shear invariance**:
- `Ideal.ofList_take_eq_of_triangular` and `Ideal.ofList_eq_of_triangular`: equality of all prefix ideals `(s₁, …, sₖ) = (r₁, …, rₖ)` under `sᵢ - uᵢ rᵢ ∈ (r₁, …, rᵢ₋₁)` (`IsUnit uᵢ`).
- `RingTheory.Sequence.isWeaklyRegular_iff_of_triangular`, `RingTheory.Sequence.isRegular_iff_of_triangular`, `RingTheory.Sequence.isWeaklyRegular_append_add_cons_iff`, and `RingTheory.Sequence.isRegular_append_add_cons_iff`: invariance under general unit-triangular shears and elementary prefix shears.
5. **Concrete `[Nontrivial]` transformation and separation witnesses**:
- Over `ℤ`: `Int.isRegular_one_mul_two`, `Int.isWeaklyRegular_singleton_one`, `Int.not_isRegular_singleton_one`, and `Int.not_isWeaklyRegular_two_four`.
- Over `MvPolynomial (Fin 2) ℤ`: `MvPolynomial.isRegular_X_zero_sq_X_one_cube_add_sq` for `[X 0 ^ 2, X 1 ^ 3 + X 0 ^ 2]`.

**Main declarations**

- `QuotSMulTop.mulInl`, `QuotSMulTop.mulProj`, `QuotSMulTop.mulProj_surjective`, `QuotSMulTop.exact_mulInl_mulProj`, `QuotSMulTop.mulInl_injective_of_isSMulRegular`, `QuotSMulTop.map_injective_of_exact_of_isSMulRegular`.
- `RingTheory.Sequence.isWeaklyRegular_mul_cons_iff`, `RingTheory.Sequence.isWeaklyRegular_append_mul_iff`, `RingTheory.Sequence.isWeaklyRegular_append_mul_singleton_iff`, `RingTheory.Sequence.IsRegular.append_mul`, `RingTheory.Sequence.IsRegular.or_of_append_mul`, `RingTheory.Sequence.isRegular_append_mul_iff_of_top_ne_smul`, `RingTheory.Sequence.isRegular_append_mul_iff_of_mem_ideal`, `RingTheory.Sequence.isRegular_append_mul_iff_of_mem_jacobson_annihilator`, `IsLocalRing.isRegular_append_mul_iff_of_mem_maximalIdeal`.
- `RingTheory.Sequence.powList`, `Ideal.ofList_pow_le_ofList_powList`, `Ideal.smul_top_powList_eq_top_iff`, `RingTheory.Sequence.isWeaklyRegular_powList_iff`, `RingTheory.Sequence.isRegular_powList_iff`, `RingTheory.Sequence.isWeaklyRegular_map_pow_iff`, `RingTheory.Sequence.isRegular_map_pow_iff`, `RingTheory.Sequence.IsWeaklyRegular.isSMulRegular_quotient_powList_pow`.
- `Ideal.ofList_take_eq_of_triangular`, `Ideal.ofList_eq_of_triangular`, `RingTheory.Sequence.isWeaklyRegular_iff_of_triangular`, `RingTheory.Sequence.isRegular_iff_of_triangular`, `RingTheory.Sequence.isWeaklyRegular_append_add_cons_iff`, `RingTheory.Sequence.isRegular_append_add_cons_iff`.
- `Int.isRegular_one_mul_two`, `Int.isWeaklyRegular_singleton_one`, `Int.not_isRegular_singleton_one`, `Int.not_isWeaklyRegular_two_four`, `MvPolynomial.isRegular_X_zero_sq_X_one_cube_add_sq`.

**Literature-linked results**

- *theorem, exact match* — Product rule (rs ++ [y*z] regular iff rs ++ [y] and rs ++ [z] regular), exponentiation invariance (r₁^{e₁},…,r_n^{e_n}), and triangular ideal-combination invariance of regular sequences (7 declarations; Bruns & Herzog 1998)
- *theorem, close match* — Homological/multiplicative properties and power stability of codimension / M-sequences (1 declaration; Auslander & Buchsbaum 1958)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Northcott 1968](https://doi.org/10.1017/cbo9780511565922), *Lessons on Rings, Modules and Multiplicities*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Auslander & Buchsbaum 1958](https://doi.org/10.2307/1970159), *Codimension and Multiplicity*


