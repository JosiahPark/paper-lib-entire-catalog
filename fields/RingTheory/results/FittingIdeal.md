# Fitting Ideal

Area `PaperLib.RingTheory.FittingIdeal` of DeepMind's PaperLib: 5 modules, 113 public theorems, 2 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 10 | Finite-Family Convolution, Algebra Quotient Shift, and Symmetric Intertwined Submatrices |
| `Basic` | 19 | Span-Cardinality Vanishing, Prime Zero Loci, Graded Direct Products, and Annihilator Bounds |
| `Exact` | 12 | Exact Sequences, Square Presentations, and Scalar Restriction for Fitting Ideals |
| `McCoy` | 38 | McCoy's Rank Theorem, Compound-Matrix Minors, and Short Finite Free Resolutions |
| `Projective` | 34 | Projective Modules, Constant-Rank Criteria, and Idempotent Fitting Ideals |

### Finite-Family Convolution, Algebra Quotient Shift, and Symmetric Intertwined Submatrices

`PaperLib.RingTheory.FittingIdeal.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FittingIdeal/Algebra.lean) · 10 public theorems · 2 definitions · 1,191 lines

This module develops three results connecting module Fitting ideals (`TauCeti.fittingIdeal`) and submodule minor ideals (`Submodule.minorsIdeal`) to finite module families, finite commutative algebras, and symmetric presentation matrices over arbitrary commutative rings:

1. **Subsingleton Fitting ideals and finite-family graded convolution**: Any subsingleton $R$-module $M$ satisfies $\mathrm{Fitt}_k(M) = \top$ in every degree $k$ (`FittingIdeal.of_subsingleton`). For any finite nonempty index type $\iota$ and finite $R$-modules $(M_i)_{i \in \iota}$, the $k$-th Fitting ideal of $\prod_{i \in \iota} M_i$ and of $\bigoplus_{i \in \iota} M_i$ equals the supremum over multi-indices $j : \iota \to \mathbb{N}$ with $\sum_{i \in \iota} j_i = k$ of $\prod_{i \in \iota} \mathrm{Fitt}_{j_i}(M_i)$ (`FittingIdeal.pi`, `FittingIdeal.directSum`, `FittingIdeal.pi_eq_iSup`, `FittingIdeal.directSum_eq_iSup`).
2. **Pellikaan's algebra quotient Fitting shift**: For any commutative ring $R$ and module-finite commutative $R$-algebra $A$, quotienting $A$ by the $R$-submodule $R \cdot 1_A$ spanned by the multiplicative identity shifts all Fitting ideals downward by one degree: $\mathrm{Fitt}_{k + 1}^R(A) = \mathrm{Fitt}_k^R(A / R \cdot 1_A)$ (`FittingIdeal.quotient_span_one`, `FittingIdeal.quotient_range_linearMap`).
3. **Mond–Pellikaan symmetric intertwined submatrix identity**: For any symmetric matrix $S \in M_{(q + 2) \times (q + 2)}(R)$ intertwined with matrices $M_k \in M_{(q + 2) \times (q + 2)}(R)$ ($k \in \mathrm{Fin}(q + 1)$) satisfying $M_k S = S M_k^{\mathsf{T}}$ and $(M_k)_{i, 0} = \delta_{i, k + 1}$, the ideal of $q \times q$ minors of $S$ equals that of its bottom-right $(q + 1) \times (q + 1)$ principal submatrix (`Matrix.minorsIdeal_submatrix_succ_of_isSymm`), proved characteristic-freely over arbitrary commutative rings together with concrete witnesses and sharpness counterexamples over $\mathbb{Q}[X]$ (`FittingIdeal.quotient_span_one_ratPoly_witness`, `Matrix.minorsIdeal_submatrix_succ_diagonal_ratPoly_ne`).

**Main declarations**

- `FittingIdeal.of_subsingleton`, `FittingIdeal.pi`, `FittingIdeal.directSum`, `FittingIdeal.pi_eq_iSup`, `FittingIdeal.directSum_eq_iSup`
- `FittingIdeal.quotient_span_one`, `FittingIdeal.quotient_range_linearMap`
- `Matrix.minorsIdeal_submatrix_succ_of_isSymm`
- `FittingIdeal.quotient_span_one_ratPoly_witness`, `Matrix.minorsIdeal_submatrix_succ_diagonal_ratPoly_ne`

**Literature-linked results**

- *theorem, exact match* — Proves finite-family graded convolution of Fitting ideals for products and direct sums, quotient-ring presentation shifts, and symmetric intertwined submatrix minor identities. (6 declarations; Northcott 1976)

**Sources**: [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Fitting 1936](https://openalex.org/W2297449762), *Die Determinantenideale eines Moduls*


### Span-Cardinality Vanishing, Prime Zero Loci, Graded Direct Products, and Annihilator Bounds

`PaperLib.RingTheory.FittingIdeal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FittingIdeal/Basic.lean) · 19 public theorems · 0 definitions · 716 lines

This module develops foundational vanishing criteria, Zariski fiber descriptions, graded direct-product convolution identities, and annihilator multiplier bounds for submodule minor ideals (`Submodule.minorsIdeal`) and module Fitting ideals (`TauCeti.fittingIdeal`) over arbitrary commutative rings:

1. **Span-cardinality and ambient-rank vanishing, and prime zero-locus formula**: Whenever $N \le F$ lies in the span of a finite set $s \subseteq F$ with $|s| < p$, its ideal of $p \times p$ minors vanishes unconditionally (`Submodule.minorsIdeal_eq_bot_of_le_span_finset`), and in particular $N.\mathrm{minorsIdeal}(p) = \bot$ whenever $\mathrm{rank}_R(F) < p$ for a finite free module $F$ (`Submodule.minorsIdeal_eq_bot_of_finrank_lt`). Globally on $\mathrm{Spec}(R)$, the Zariski zero locus $\mathcal{V}(\mathrm{Fitt}_k(M))$ cuts out the primes $\mathfrak{p}$ at which the fiber $\kappa(\mathfrak{p}) \otimes_R M$ has dimension strictly greater than $k$ (`TauCeti.zeroLocus_fittingIdeal`).
2. **Graded direct-product convolution and finite-family multiplicativity**: For arbitrary modules $F, G$ and submodules $K \le F$, $L \le G$, the minor ideals of $K \times L$ satisfy $(K \times L).\mathrm{minorsIdeal}(p) = \sup_{a + b = p} K.\mathrm{minorsIdeal}(a) \cdot L.\mathrm{minorsIdeal}(b)$ (`Submodule.minorsIdeal_prod`), yielding $\mathrm{Fitt}_k(M \times N) = \sup_{i + j = k} \mathrm{Fitt}_i(M) \cdot \mathrm{Fitt}_j(N)$ (`TauCeti.fittingIdeal_prod`), finite-family multiplicativity of $\mathrm{Fitt}_0$ (`TauCeti.fittingIdeal_pi_zero`, `TauCeti.fittingIdeal_directSum_zero`), and the concrete evaluation of $\mathrm{Fitt}_k((\mathbb{Z}/2\mathbb{Z}) \times (\mathbb{Z}/6\mathbb{Z}))$ (`TauCeti.fittingIdeal_int_quotient_two_prod_six`).
3. **Eisenbud's annihilator multiplier inequalities**: Bordering coordinate minors establishes $\mathrm{Ann}_R(M) \cdot \mathrm{Fitt}_{k + 1}(M) \le \mathrm{Fitt}_k(M)$ (`TauCeti.annihilator_mul_fittingIdeal_succ_le`), $\mathrm{Ann}_R(M)^d \cdot \mathrm{Fitt}_{k + d}(M) \le \mathrm{Fitt}_k(M)$ (`TauCeti.annihilator_pow_mul_fittingIdeal_add_le`), and $\mathrm{Ann}_R(M)^{\mathrm{rank}_R(F) - k} \le \mathrm{Fitt}_k(M)$ (`TauCeti.annihilator_pow_le_fittingIdeal_of_surjective`).

**Main declarations**

- `Submodule.minorsIdeal_eq_bot_of_le_span_finset`, `Submodule.minorsIdeal_span_finset_eq_bot`, `Submodule.minorsIdeal_eq_bot_of_finrank_lt`
- `TauCeti.fittingIdeal_quotient_succ`, `TauCeti.fittingIdeal_quotient_of_one_le`, `TauCeti.mem_zeroLocus_fittingIdeal_iff`, `TauCeti.zeroLocus_fittingIdeal`
- `Submodule.minorsIdeal_mul_le_iff`, `Submodule.minorsIdeal_prod`, `Submodule.minorsIdeal_prod_eq_iSup`, `TauCeti.fittingIdeal_prod`, `TauCeti.fittingIdeal_prod_eq_iSup`, `TauCeti.fittingIdeal_pi_zero`, `TauCeti.fittingIdeal_directSum_zero`, `TauCeti.fittingIdeal_int_quotient_two_prod_six`
- `TauCeti.annihilator_mul_fittingIdeal_succ_le`, `TauCeti.annihilator_pow_mul_fittingIdeal_add_le`, `TauCeti.annihilator_pow_le_fittingIdeal_of_surjective`, `TauCeti.annihilator_pow_card_sub_le_fittingIdeal`

**Literature-linked results**

- *theorem, exact match* — Proves vanishing of minor ideals above generator counts, Zariski zero-locus description of Fitting ideals, graded product convolution, and annihilator-power inclusions. (9 declarations; Eisenbud 1995)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Fitting 1936](https://openalex.org/W2297449762), *Die Determinantenideale eines Moduls*


### Exact Sequences, Square Presentations, and Scalar Restriction for Fitting Ideals

`PaperLib.RingTheory.FittingIdeal.Exact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FittingIdeal/Exact.lean) · 12 public theorems · 0 definitions · 587 lines

This module develops the homological and scalar-restriction properties of submodule minor ideals (`Submodule.minorsIdeal`) and module Fitting ideals (`TauCeti.fittingIdeal`) over arbitrary commutative rings:

1. **Right-exact supermultiplicativity and exact multiplicativity for square presentations**: Along any right-exact sequence $M_1 \to M_2 \to M_3 \to 0$ of finite $R$-modules, $\mathrm{Fitt}_i(M_1) \cdot \mathrm{Fitt}_j(M_3) \le \mathrm{Fitt}_{i + j}(M_2)$ (`TauCeti.fittingIdeal_mul_le_of_exact`), with equality in degree zero when the sequence is short exact and $M_3$ admits a square finite free presentation (`TauCeti.fittingIdeal_zero_eq_mul_of_exact_of_ker_eq_range`, `TauCeti.fittingIdeal_zero_eq_span_mul_of_exact_quotient_span_singleton`), alongside an explicit short exact sequence over $\mathbb{Z}[X]$ witnessing strict inequality when $M_3$ lacks a square presentation (`TauCeti.exists_shortExact_strict_fittingIdeal_zero_mul`).
2. **Surjective scalar restriction and semilinear transport**: Along any surjective algebra map $R \to S$, $\mathrm{Fitt}_k^S(M)$ is the ideal extension of $\mathrm{Fitt}_k^R(M)$ (`TauCeti.fittingIdeal_eq_map_of_surjective_algebraMap`, `TauCeti.comap_fittingIdeal_of_surjective_algebraMap`, `TauCeti.fittingIdeal_quotientRing_eq_map`, `TauCeti.comap_fittingIdeal_quotientRing`), and Fitting ideals commute with semilinear module equivalences (`LinearEquiv.fittingIdeal_eq_map`, `LinearEquiv.fittingIdeal_eq_comap`).

**Main declarations**

- `Submodule.minorsIdeal_map_endomorphism_finrank`, `TauCeti.fittingIdeal_mul_le_of_exact`, `TauCeti.fittingIdeal_zero_mul_le_of_exact`, `TauCeti.fittingIdeal_zero_eq_mul_of_exact_of_ker_eq_range`, `TauCeti.fittingIdeal_zero_eq_span_mul_of_exact_quotient_span_singleton`, `TauCeti.exists_shortExact_strict_fittingIdeal_zero_mul`
- `TauCeti.fittingIdeal_eq_map_of_surjective_algebraMap`, `TauCeti.comap_fittingIdeal_of_surjective_algebraMap`, `TauCeti.fittingIdeal_quotientRing_eq_map`, `TauCeti.comap_fittingIdeal_quotientRing`, `LinearEquiv.fittingIdeal_eq_map`, `LinearEquiv.fittingIdeal_eq_comap`

**Literature-linked results**

- *theorem, exact match* — Proves supermultiplicativity of Fitting ideals along right-exact sequences, exact multiplicativity for square presentations, and image/preimage formulas under surjective ring homomorphisms. (7 declarations; Northcott 1976)

**Sources**: [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### McCoy's Rank Theorem, Compound-Matrix Minors, and Short Finite Free Resolutions

`PaperLib.RingTheory.FittingIdeal.McCoy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FittingIdeal/McCoy.lean) · 38 public theorems · 0 definitions · 837 lines

This file connects `Submodule.minorsIdeal` and `TauCeti.fittingIdeal` to compound matrices, McCoy's injectivity characterization for rectangular matrices and linear maps over arbitrary commutative rings, projective endomorphism determinants, and the invariant Fitting-ideal structure of short finite free resolutions.

**Main declarations**

- `Matrix.apply_mem_minorsIdeal_one_range`, `Matrix.minorsIdeal_one_range_eq_span_entries`, `Matrix.compound_mem_minorsIdeal_range`, `Matrix.minorsIdeal_range_eq_span_compound`, `Matrix.minorsIdeal_range_eq_minorsIdeal_one_compound`, `Matrix.minorsIdeal_range_vecMulLinear`: entrywise, compound-matrix (`Matrix.compound`), and row/column minor-ideal identities.
- `Matrix.mulVecLin_injective_of_annihilator_minorsIdeal_eq_bot`, `Matrix.annihilator_minorsIdeal_eq_bot_of_mulVecLin_injective`, `Matrix.mulVecLin_injective_iff_annihilator_minorsIdeal_eq_bot`, `Matrix.linearIndependent_col_iff_annihilator_minorsIdeal_eq_bot`, `Matrix.mccoy_col_tfae`, `Matrix.vecMul_injective_iff_annihilator_minorsIdeal_eq_bot`, `Matrix.linearIndependent_row_iff_annihilator_minorsIdeal_eq_bot`, `Matrix.mccoy_row_tfae`: McCoy's rank theorem for rectangular matrices over arbitrary commutative rings.
- `Ideal.annihilator_span_singleton_eq_bot_iff`, `LinearMap.injective_of_annihilator_minorsIdeal_range_eq_bot`, `LinearMap.annihilator_minorsIdeal_range_eq_bot_of_injective`, `LinearMap.injective_iff_annihilator_minorsIdeal_range_eq_bot`, `LinearMap.injective_iff_det_mem_nonZeroDivisors`, `LinearMap.injective_iff_projectiveDet_mem_nonZeroDivisors`: coordinate-free McCoy theorem and determinant specializations on finite free and finite projective modules.
- `LinearMap.minorsIdeal_range_eq_bot_of_finrank_lt`, `LinearMap.finrank_le_of_injective_free`, `TauCeti.fittingIdeal_eq_minorsIdeal_range_of_exact`, `TauCeti.fittingIdeal_eq_bot_of_short_free_resolution`, `TauCeti.annihilator_fittingIdeal_eq_bot_of_short_free_resolution`, `TauCeti.fittingIdeal_ne_bot_of_short_free_resolution`, `TauCeti.fittingIdeal_eq_bot_iff_lt_of_short_free_resolution`, `TauCeti.sub_finrank_eq_of_short_free_resolution`, `TauCeti.finrank_add_finrank_eq_of_short_free_resolution`, `TauCeti.exists_mem_nonZeroDivisors_fittingIdeal_zero_eq_span`: Fitting-ideal vanishing, faithfulness, Euler-characteristic uniqueness, and square regular generation for short finite free resolutions.
- `Matrix.mccoy_zmod_six_two_three_witness`, `Matrix.mccoy_zmod_six_two_four_witness`, `Module.subsingleton_dual_int_rat`, `LinearMap.minorsIdeal_one_range_algebraMap_int_rat`, `LinearMap.injective_and_annihilator_minorsIdeal_range_eq_top_int_rat`, `TauCeti.short_free_resolution_quotient_two_prod_int_witness`: named `[Nontrivial]` separation and sharpness witnesses over `ZMod 6` and `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves McCoy theorem characterizing column/row linear independence and injectivity of linear maps between finite free modules by triviality of the annihilator of maximal minors. (7 declarations; McCoy 1948)
- *theorem, exact match* — Proves rank and Fitting-ideal invariants of modules admitting a short finite free resolution. (4 declarations; Northcott 1976)

**Sources**: [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [McCoy 1948](https://doi.org/10.5948/9781614440086), *Rings and Ideals*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Projective Modules, Constant-Rank Criteria, and Idempotent Fitting Ideals

`PaperLib.RingTheory.FittingIdeal.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/FittingIdeal/Projective.lean) · 34 public theorems · 0 definitions · 964 lines

This module characterizes freeness over local rings, global constant-rank finite projectivity, and general finite projectivity (together with automatic finite presentation) of a finite module `M` over a commutative ring `R` purely in terms of its Fitting ideals `TauCeti.fittingIdeal R M k`. None of the converse criteria assume `Module.FinitePresentation R M` a priori: finite presentation is deduced from the Fitting-ideal hypotheses by Zariski localization-span descent of the relation submodule `LinearMap.ker π` across coordinate minors or telescoping idempotent differences.

**Main declarations**

- `Submodule.minorsIdeal_pi_eq_span`: coordinate-minor spanning formula for `N.minorsIdeal p` when `N ≤ (ι → R)`.
- `Module.free_and_finrank_eq_iff_nonempty_linearEquiv`: over a nontrivial commutative ring, a finite module is free of `finrank` equal to `r` if and only if it is linearly equivalent to `Fin r → R`.
- `TauCeti.local_free_rank_tfae`, `TauCeti.free_and_finrank_eq_iff_fittingIdeal`, `TauCeti.nonempty_linearEquiv_fin_fun_iff_fittingIdeal`: local ring characterization of freeness of rank `r` via Fitting ideals.
- `TauCeti.free_iff_forall_fittingIdeal_eq_bot_or_top`, `TauCeti.projective_iff_forall_fittingIdeal_eq_bot_or_top`, `TauCeti.local_free_tfae`: local ring characterization of freeness, projectivity, and flatness via two-valued (`⊥` or `⊤`) Fitting ideals.
- `TauCeti.fittingIdeal_eq_bot_of_forall_lt_rankAtStalk`, `TauCeti.fittingIdeal_eq_top_of_forall_rankAtStalk_le`, `TauCeti.fittingIdeal_eq_bot_of_lt_rankAtStalk`, `TauCeti.fittingIdeal_eq_top_of_rankAtStalk_le`: global vanishing and unit-ideal laws for Fitting ideals of finite flat and projective modules from stalk-rank bounds.
- `TauCeti.finitePresentation_and_projective_and_rankAtStalk_eq_of_fittingIdeal`, `TauCeti.constant_rank_projective_tfae`, `TauCeti.projective_and_rankAtStalk_eq_iff_fittingIdeal`: global constant-rank projectivity and automatic finite presentation from Fitting ideals without assuming finite presentation a priori.
- `TauCeti.zeroLocus_fittingIdeal_eq_lt_rankAtStalk`, `TauCeti.basicOpen_eq_rankAtStalk_le_of_fittingIdeal_eq_span_singleton`, `TauCeti.zeroLocus_one_sub_eq_rankAtStalk_le_of_fittingIdeal_eq_span_idempotent`, `TauCeti.isClopen_rankAtStalk_le_of_fittingIdeal_eq_span_idempotent`: rank-locus identifications and clopenness on `PrimeSpectrum R` for principal and idempotent-generated Fitting ideals.
- `TauCeti.projective_fittingIdeal_tfae`, `TauCeti.projective_iff_forall_exists_isIdempotentElem_fittingIdeal`, `TauCeti.projective_iff_forall_fg_and_isIdempotentElem_fittingIdeal`, `TauCeti.existsUnique_isIdempotentElem_fittingIdeal_eq_span`: general finite projectivity and automatic finite presentation via idempotent-generated Fitting ideals.
- `TauCeti.fittingIdeal_intProd_nonconstRank_zero`, `TauCeti.fittingIdeal_intProd_nonconstRank_one`, `TauCeti.fittingIdeal_intProd_nonconstRank_two`, `TauCeti.fittingIdeal_intProd_nonconstRank_add_two`, `TauCeti.fittingIdeal_intProd_nonconstRank_of_two_le`, `TauCeti.projective_intProd_nonconstRank`, `TauCeti.rankAtStalk_intProd_nonconstRank_fst`, `TauCeti.rankAtStalk_intProd_nonconstRank_snd`, `TauCeti.not_exists_rankAtStalk_eq_intProd_nonconstRank`, `TauCeti.not_isIdempotentElem_fittingIdeal_intQuotTwo_zero`, `TauCeti.not_projective_intQuotTwo`: concrete `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterizes freeness over local rings, global constant-rank finite projectivity, and general finite projectivity (with automatic finite presentation) in terms of Fitting ideals being 0, R, or generated by idempotents. (9 declarations; Eisenbud 1995)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*


