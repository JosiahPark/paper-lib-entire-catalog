# Endomorphism

Area `PaperLib.LinearAlgebra.Endomorphism` of DeepMind's PaperLib: 9 modules, 371 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AscentDescent` | 69 | Operator Ascent, Descent, Taylor's Equality Theorem, and Drazin Splittings |
| `CayleyTransform` | 92 | Involutive Endomorphisms, Cayley Transforms, and Skew-Adjoint Isometry Duality |
| `InvariantFlag` | 62 | Finite Invariant Filtrations, Unipotent Subgroups, and Graded Spectral Factorization |
| `MiddleConvolution/Composition` | 11 | Functoriality and Composition of Algebraic Middle Convolution |
| `MiddleConvolution/Defs` | 52 | Dettweiler--Reiter Algebraic Middle Convolution |
| `PrimarySubmoduleCount` | 20 | Primary Modules and Birkhoff--Macdonald Submodule Counting |
| `SubmoduleTypeCount` | 13 | Similarity Class Types and Invariant Flag Polynomials |
| `Subquotient` | 36 | Induced Quotient and Subquotient Endomorphisms |
| `SubspaceChainPoly` | 16 | Subspace Pair Chains and Aggarwal--Ram Polynomiality |

### Operator Ascent, Descent, Taylor's Equality Theorem, and Drazin Splittings

`PaperLib.LinearAlgebra.Endomorphism.AscentDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/AscentDescent.lean) · 69 public theorems · 3 definitions · 832 lines

Iterating a linear endomorphism $f \in \mathrm{End}_R(M)$ produces an ascending chain of kernels $\ker(f^0) \le \ker(f^1) \le \ker(f^2) \le \cdots$ and a descending chain of images $\mathrm{im}(f^0) \ge \mathrm{im}(f^1) \ge \mathrm{im}(f^2) \ge \cdots$. While either chain can stabilize alone on an infinite-dimensional module (as witnessed by unilateral shifts on $\mathbb{N} \to_0 R$), simultaneous stabilization forces their minimal stabilization indices in $\mathbb{N}_\infty$ to coincide and characterizes algebraic Drazin invertibility in the endomorphism ring $\mathrm{End}_R(M)$.

**Main declarations**

- `Module.End.HasFiniteAscent.natCast_toNat_ascent`, `Module.End.HasFiniteAscent.hasAscentAt_toNat_ascent`, `Module.End.HasFiniteAscent.toNat_ascent_le_iff`, `Module.End.lt_ker_pow_succ_of_lt_ascent`, `Module.End.HasFiniteDescent.natCast_toNat_descent`, `Module.End.HasFiniteDescent.hasDescentAt_toNat_descent`, `Module.End.HasFiniteDescent.toNat_descent_le_iff`, `Module.End.range_pow_succ_lt_of_lt_descent`, `Module.End.injective_iff_ascent_eq_zero`, `Module.End.surjective_iff_descent_eq_zero`, `Module.End.HasFiniteAscent.bijective_of_surjective`, `Module.End.HasFiniteDescent.bijective_of_injective`, `Module.End.ascent_le_finrank`, `Module.End.toNat_ascent_le_finrank`, `Module.End.descent_le_finrank`, `Module.End.toNat_descent_le_finrank`.
- `Module.End.toNat_ascent_eq_toNat_descent`, `Module.End.isCompl_ker_pow_toNat_ascent_range_pow_toNat_ascent`, `Module.End.pow_restrict_ker_pow_toNat_ascent_eq_zero`, `Module.End.restrictRangePowAscentEquiv`: finite-index Taylor equality and canonical Fitting core-nilpotent splitting.
- `Module.End.fittingDrazinInverse`, `Module.End.isDrazinInverseOf_fittingDrazinInverse`, `Module.End.isDrazinInvertible_iff_hasFiniteAscent_and_hasFiniteDescent`, `Module.End.isDrazinInvertible_iff_ascent_lt_top_and_descent_lt_top`, `Module.End.drazinInverse_eq_fittingDrazinInverse`, `Module.End.natCast_drazinIndex_eq_ascent`, `Module.End.drazinIndex_eq_toNat_ascent`, `Module.End.natCast_drazinIndex_eq_descent`, `Module.End.drazinIndex_eq_toNat_descent`, `Module.End.isCompl_ker_pow_drazinIndex_range_pow_drazinIndex`, `Module.End.range_drazinInverse`, `Module.End.ker_drazinInverse`, `Module.End.drazinSpectralIdempotent_eq_projection`, `Module.End.isGroupInvertible_iff_ascent_le_one_and_descent_le_one`, `Module.End.isGroupInvertible_iff_ker_sq_eq_and_range_sq_eq`, `Module.End.isGroupInvertible_iff_isCompl_ker_range`.
- `Module.End.surjective_finsuppLeftShift`, `Module.End.injective_finsuppRightShift`, `Module.End.not_hasFiniteAscent_finsuppLeftShift`, `Module.End.not_hasFiniteDescent_finsuppRightShift`, `Module.End.not_isDrazinInvertible_finsuppLeftShift`, `Module.End.not_isDrazinInvertible_finsuppRightShift`, `Module.End.intTripleIndexTwoEndo`: asymmetric shift and index-`2` Drazin endomorphism witnesses.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Taylor 1966](https://doi.org/10.1007/bf02052483), *Theorems on ascent, descent, nullity and defect of linear operators*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Involutive Endomorphisms, Cayley Transforms, and Skew-Adjoint Isometry Duality

`PaperLib.LinearAlgebra.Endomorphism.CayleyTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/CayleyTransform.lean) · 92 public theorems · 11 definitions · 936 lines

Over an associative unital ring $R$ with $2 \in R^\times$ and a left $R$-module $M$, two rational correspondences translate nonlinear multiplicative constraints in $\mathrm{End}_R(M)$ into linear ones without power-series exponentials or logarithms:

1. **Signed reflections and the idempotent–involution bijection**: `Module.End.signedReflection` ($e \mapsto 2 e - 1$) sends idempotents to involutions over any ring $R$, and under `Invertible (2 : R)` (`TauCeti.invertibleTwoModuleEnd`), `Module.End.evenProj` ($s \mapsto \frac{1}{2}(1 + s)$) furnishes `Module.End.idempotentInvolutionEquiv`, identifies $\ker(s_e - 1) = \mathrm{im}(e)$ and $\ker(s_e + 1) = \ker(e)$, and preserves centralizers, while collapsing $0, 1$, and `Module.End.zmodTwoFstIdempotent` in characteristic $2$.
2. **Proof-guarded Cayley transforms**: `Module.End.cayleyTransform` ($(1 + f)(1 - f)^{-1}$) and `Module.End.invCayleyTransform` ($(u - 1)(1 + u)^{-1}$), guarded by `IsUnit`, form mutually inverse bijections (`Module.End.cayleyTransformEquiv`) when $2 \in R^\times$, invert via $\mathcal{C}(f)^{-1} = \mathcal{C}(-f)$, preserve centralizers and all iterated kernels/ranges, and restrict to `Module.End.cayleyNilpotentUnipotentEquiv`.
3. **Skew-adjoint to isometry duality**: Over a commutative ring $R$ with `Invertible (2 : R)` and any $R$-bilinear form $B : M \to_R M \to_R R$, $\mathcal{C}(f)$ preserves $B$ iff $f$ is $B$-skew-adjoint (`Module.End.forall_bilin_cayleyTransform_eq_iff_skewAdjoint`), witnessed on $(\mathbb{Z}/5\mathbb{Z})^2$ by `zmodFiveSkewEndo` and `zmodFiveNonSkewEndo`.

**Main declarations**

- `Module.End.signedReflection`, `Module.End.evenProj`, `Module.End.idempotentInvolutionEquiv`, `Module.End.ker_signedReflection_sub_one`, `Module.End.ker_signedReflection_add_one`, `Module.End.commute_signedReflection_iff`, `Module.End.zmodTwoFstIdempotent`, `Module.End.not_injective_signedReflection_zmodTwo`.
- `Module.End.cayleyTransform`, `Module.End.invCayleyTransform`, `Module.End.cayleyTransformEquiv`, `Module.End.isUnit_cayleyTransform_iff`, `Module.End.cayleyTransform_mul_cayleyTransform_neg`, `Module.End.commute_cayleyTransform_iff`, `Module.End.cayleyTransform_sub_one_pow`, `Module.End.ker_cayleyTransform_sub_one_pow`, `Module.End.range_cayleyTransform_sub_one_pow`, `Module.End.cayleyNilpotentUnipotentEquiv`, `Module.End.zmodThreeShearEndo`.
- `Module.End.forall_bilin_cayleyTransform_eq_iff_skewAdjoint`, `Module.End.forall_bilin_eq_iff_invCayleyTransform_skewAdjoint`, `Module.End.zmodFiveDotBilin`, `Module.End.zmodFiveSkewEndo`, `Module.End.zmodFiveNonSkewEndo`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*


### Finite Invariant Filtrations, Unipotent Subgroups, and Graded Spectral Factorization

`PaperLib.LinearAlgebra.Endomorphism.InvariantFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/InvariantFlag.lean) · 62 public theorems · 11 definitions · 893 lines

Iterating subquotient passage (`PaperLib.LinearAlgebra.Endomorphism.Subquotient`) along an exhaustive monotone `n`-step filtration `F : Fin (n + 1) → Submodule R M` yields nilpotency, unipotent group structure, polynomial annihilation, and spectral multiplicativity theorems:

1. **Semiring nilpotency of strictly filtration-lowering operators**: over any semiring `R`, every strictly `F`-lowering endomorphism (`f(F_{i+1}) ⊆ F_i`) along an exhaustive monotone `n`-step filtration preserves `F` and satisfies `f ^ n = 0` (`IsStrictlyFiltrationLowering.pow_eq_zero`).
2. **Filtration-step endomorphisms and the filtration-unipotent subgroup**: over any ring `R`, `Module.End.filtrationStepEnd` packages the `n` step subquotient endomorphisms of an `F`-preserving operator, while `F`-unipotent operators (`f x - x ∈ F_i` on `F_{i+1}`) satisfy `(f - 1) ^ n = 0`, invert via the explicit geometric sum `∑ k ∈ Finset.range n, (1 - f) ^ k` (`IsFiltrationUnipotent.toUnits`), and form `LinearMap.GeneralLinearGroup.flagUnipotentSubgroup`.
3. **Graded polynomial annihilation and spectral factorization**: over any commutative ring `R`, if polynomials `p_i ∈ R[X]` annihilate the step endomorphisms `f.filtrationStepEnd F hf i`, then `∏ i, p_i` annihilates `f` (`Module.End.aeval_prod_eq_zero_of_filtrationStepEnd`); over fields on finite-dimensional vector spaces, `charpoly`, `trace`, and `det` factor across the `n` step subquotients.
4. **Concrete integral filtration witnesses**: on `ℤ × ℤ` with `Module.End.intProdStdFiltration`, the upper-triangular shear `Module.End.intProdFlagShear` is `F`-unipotent with `(u - 1) ^ 2 = 0` and `u - 1 ≠ 0`, whereas `Module.End.intProdSwapEndo` fails to preserve `F`.

**Main declarations**

- `Module.End.IsExhaustiveFiltration`, `Module.End.PreservesFiltration`, `Module.End.IsStrictlyFiltrationLowering`, `Module.End.IsFiltrationUnipotent`, `Module.End.filtrationStepEnd`: finite filtration predicates and step subquotient endomorphisms.
- `Module.End.IsStrictlyFiltrationLowering.preservesFiltration`, `Module.End.IsStrictlyFiltrationLowering.pow_eq_zero`, `Module.End.IsFiltrationUnipotent.toUnits`, `Module.End.mem_flagUnipotentSubgroup_iff_isFiltrationUnipotent`: semiring nilpotency bound, explicit geometric-series unit, and `F`-unipotent subgroup of `(End R M)ˣ`.
- `Module.End.aeval_prod_eq_zero_of_filtrationStepEnd`, `Module.End.aeval_prod_X_sub_C_eq_zero_of_sub_smul_mem`, `Module.End.charpoly_eq_prod_filtrationStepEnd`, `Module.End.trace_eq_sum_filtrationStepEnd`, `Module.End.det_eq_prod_filtrationStepEnd`: graded polynomial annihilator product and flag factorization of `charpoly`, `trace`, and `det`.
- `Module.End.intProdStdFiltration`, `Module.End.intProdFlagShear`, `Module.End.intProdSwapEndo`, `Module.End.not_isExhaustiveFiltration_bot_intProd`, `Module.End.not_isStrictlyFiltrationLowering_id_intProd`: concrete `2`-step filtration witnesses on `ℤ × ℤ`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Functoriality and Composition of Algebraic Middle Convolution

`PaperLib.LinearAlgebra.Endomorphism.MiddleConvolution.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/MiddleConvolution/Composition.lean) · 11 public theorems · 6 definitions · 423 lines

This module proves functoriality of Dettweiler--Reiter middle convolution under tuple equivalence and establishes the additive composition theorem for algebraic middle convolutions over arbitrary fields without finite-dimensionality assumptions:

1. **Functoriality under tuple equivalence**: `Module.End.mcTupleEquivOfTupleEquiv` lifts any `TupleEquiv B C` to `TupleEquiv (mcEnd B μ) (mcEnd C μ)` with `@[simp]` evaluation lemma `Module.End.mcTupleEquivOfTupleEquiv_apply`.
2. **Explicit composition map and additive composition for nonzero parameters**: `Module.End.convCompMap` (`Φ v = ∑ j, convEnd B μ₁ j (v j)`) descends via `Module.End.convCompQuotMap` to the explicit equivalence `Module.End.mcCompEquiv : TupleEquiv (mcEnd (mcEnd B μ₁) μ₂) (mcEnd B (μ₁ + μ₂))` whenever `[NeZero r]`, `HasStarCond B`, `HasDoubleStarCond B`, `μ₁ ≠ 0`, and `μ₂ ≠ 0`, with `@[simp]` evaluation `Module.End.mcCompEquiv_apply` on quotient cosets.
3. **General composition and inversion**: `Module.End.mcAddEquiv` (all parameters `μ₁, μ₂ : K`) and `Module.End.mcNegCompEquiv` (`TupleEquiv (mcEnd (mcEnd B μ) (-μ)) B`).

**Main declarations**

- `Module.End.mcTupleEquivOfTupleEquiv`, `Module.End.mcTupleEquivOfTupleEquiv_apply`: functoriality of middle convolution under `TupleEquiv`.
- `Module.End.convCompMap`, `Module.End.convCompMap_apply`, `Module.End.convCompMap_surjective`, `Module.End.convCompQuotMap`, `Module.End.convCompQuotMap_apply`: the linear composition map `Φ : (Fin r → (Fin r → V)) →ₗ[R] (Fin r → V)` and its quotient descent.
- `Module.End.mcCompEquiv`, `Module.End.mcCompEquiv_apply`: explicit composition equivalence for nonzero parameters `μ₁, μ₂ ≠ 0`.
- `Module.End.mcAddEquiv`, `Module.End.mcNegCompEquiv`: general parameter addition and inversion equivalences.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Dettweiler & Reiter 2000](https://doi.org/10.1006/jsco.2000.0382), *An Algorithm of Katz and its Application to the Inverse Galois Problem*; [Dettweiler & Reiter 2007](https://doi.org/10.1016/j.jalgebra.2007.08.029), *Middle convolution of Fuchsian systems and the construction of rigid differential systems*


### Dettweiler--Reiter Algebraic Middle Convolution

`PaperLib.LinearAlgebra.Endomorphism.MiddleConvolution.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/MiddleConvolution/Defs.lean) · 52 public theorems · 15 definitions · 968 lines

This module develops the linear-algebraic foundations of Dettweiler--Reiter middle convolution for finite tuples `B : Fin r → Module.End R V` of module endomorphisms over an arbitrary commutative ring `R` (and arbitrary modules `V` without finite-dimensionality assumptions):

1. **Tuple equivalence, irreducibility, and convolution conditions `(∗)` and `(∗∗)`**: `Module.End.TupleEquiv`, `Module.End.IsIrreducibleTuple`, `Module.End.HasStarCond`, and `Module.End.HasDoubleStarCond`, together with equivalence-transfer lemmas.
2. **Convolution operators and middle convolution space**: `Module.End.convEnd` acting on `Fin r → V` by `u ↦ Pi.single j (μ • u j + ∑ i, B i (u i))`, the invariant submodules `Module.End.convKernel`, `Module.End.convSumKer`, and `Module.End.convSubmodule`, the quotient `Module.End.MiddleConvSpace`, and the induced tuple `Module.End.mcEnd`.
3. **Vanishing parameter, preservation of `(∗)`, `(∗∗)`, and irreducibility**: `Module.End.mcZeroEquiv` (`mcEnd B 0` is equivalent to `B` under `[NeZero r]` and `(∗∗)`), `Module.End.HasDoubleStarCond.mcEnd` (over `[CommRing R]`), `Module.End.HasStarCond.mcEnd` and `Module.End.IsIrreducibleTuple.mcEnd` (over `[Field K]`).
4. **Non-vacuity and sharpness witnesses on `Fin 2 → ℂ`**: `Module.End.nilpotentShiftTuple`, `Module.End.exists_irred_star_doubleStar_nontrivial_mc`, and `Module.End.exists_not_hasDoubleStarCond_and_isEmpty_tupleEquiv_mcZero`.

**Main declarations**

- `Module.End.TupleEquiv`, `Module.End.TupleEquiv.refl`, `Module.End.TupleEquiv.symm`, `Module.End.TupleEquiv.trans`: intertwining equivalence of endomorphism tuples.
- `Module.End.IsIrreducibleTuple`, `Module.End.HasStarCond`, `Module.End.HasDoubleStarCond`: irreducibility and Dettweiler--Reiter conditions `(∗)` and `(∗∗)`.
- `Module.End.convEnd`, `Module.End.convKernel`, `Module.End.convSumKer`, `Module.End.convSubmodule`, `Module.End.MiddleConvSpace`, `Module.End.mcEnd`: middle convolution endomorphisms and quotient space.
- `Module.End.mcZeroEquiv`, `Module.End.HasDoubleStarCond.mcEnd`, `Module.End.HasStarCond.mcEnd`, `Module.End.IsIrreducibleTuple.mcEnd`: algebraic properties of middle convolution.
- `Module.End.nilpotentShiftTuple`, `Module.End.exists_irred_star_doubleStar_nontrivial_mc`, `Module.End.exists_not_hasDoubleStarCond_and_isEmpty_tupleEquiv_mcZero`: concrete witnesses.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Dettweiler & Reiter 2000](https://doi.org/10.1006/jsco.2000.0382), *An Algorithm of Katz and its Application to the Inverse Galois Problem*; [Dettweiler & Reiter 2007](https://doi.org/10.1016/j.jalgebra.2007.08.029), *Middle convolution of Fuchsian systems and the construction of rigid differential systems*


### Primary Modules and Birkhoff--Macdonald Submodule Counting

`PaperLib.LinearAlgebra.Endomorphism.PrimarySubmoduleCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/PrimarySubmoduleCount.lean) · 20 public theorems · 10 definitions · 946 lines

This module develops $f$-primary torsion modules $M_{f, \lambda}$ over $F[X]$ indexed by Young diagrams $\lambda$ and proves the Birkhoff--Macdonald polynomial formula counting $F[X]$-submodules of $M_{f, \lambda}$ isomorphic to $M_{f, \mu}$ over a finite field $F$.

**Main declarations**

- `Module.End.PrimaryModule`: the canonical $f$-primary $F[X]$-module $\prod_{i < \lambda'_1} F[X] / (f^{\lambda_i})$.
- `Module.End.PrimaryModule.equivPi`, `Module.End.PrimaryModule.finrank_eq`, `Module.End.PrimaryModule.finiteDimensional`, `Module.End.PrimaryModule.isTorsion`, `Module.End.PrimaryModule.smul_pow_rowLen_eq_zero`, `Module.End.PrimaryModule.le_of_injective`, `Module.End.PrimaryModule.eq_of_linearEquiv`: structural API and uniqueness of partitions.
- `Module.End.primarySubmodPoly`, `Module.End.card_primarySubmod_eq_eval`: the universal Birkhoff--Macdonald polynomial $\alpha_\lambda(\mu; X) \in \mathbb{Z}[X]$ and the finite-field counting theorem $|F|^{\deg f} \mapsto \alpha_\lambda(\mu; |F|^{\deg f})$.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Birkhoff 1935](https://doi.org/10.1112/plms/s2-38.1.385), *Subgroups of Abelian Groups*


### Similarity Class Types and Invariant Flag Polynomials

`PaperLib.LinearAlgebra.Endomorphism.SubmoduleTypeCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/SubmoduleTypeCount.lean) · 13 public theorems · 11 definitions · 913 lines

This module develops Green's similarity class types for linear endomorphisms over a field, proves existence, conjugation invariance, and dimension consistency, and proves that over finite fields the number of descending endomorphism-invariant flags of prescribed dimensions is a universal integer polynomial in the field cardinality depending only on the similarity class type and the dimension list.

**Main declarations**

- `Module.End.PrimaryModule.exists_unique_subdiagram_of_submodule`: every $F[X]$-submodule of a primary module $M_{f, \lambda}$ ($f$ irreducible) is isomorphic to $M_{f, \mu}$ for a unique Young diagram $\mu$.
- `Module.End.SimilarityClassType`, `Module.End.SimilarityClassType.totalDim`, `Module.End.HasSimilarityClassType`: Green's similarity class types as multisets of pairs $(d, \lambda)$ with $d \in \mathbb{N}_{>0}$ and nonempty Young diagram $\lambda$.
- `Module.End.exists_hasSimilarityClassType`, `Module.End.hasSimilarityClassType_of_linearEquiv`, `Module.End.totalDim_eq_finrank_of_hasSimilarityClassType`: existence, intertwining invariance, and dimension identity $\mathrm{totalDim}(\tau) = \dim_F V$.
- `Module.End.invariantFlags`, `Module.End.invariantFlagPoly`, `Module.End.card_invariantFlags_eq_eval_invariantFlagPoly`: descending $\Delta$-invariant flags, the universal invariant flag polynomial $P_{\tau, \mathbf{d}}(X) \in \mathbb{Z}[X]$, and the finite-field counting theorem $|\mathrm{Flags}(\Delta, \mathbf{d})| = P_{\tau, \mathbf{d}}(|F|)$.
- `Module.End.natCard_invariantFlags_zero_zmod_two_fin_two`, `Module.End.natCard_invariantFlags_zero_zmod_two_fin_two_empty`: concrete examples over $\mathbb{F}_2^2$.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics, Volume 1*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Green 1955](https://doi.org/10.1090/s0002-9947-1955-0072878-2), *The Characters of the Finite General Linear Groups*; [Birkhoff 1935](https://doi.org/10.1112/plms/s2-38.1.385), *Subgroups of Abelian Groups*


### Induced Quotient and Subquotient Endomorphisms

`PaperLib.LinearAlgebra.Endomorphism.Subquotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/Subquotient.lean) · 36 public theorems · 4 definitions · 443 lines

When a linear endomorphism `f : Module.End R M` preserves a submodule `P ≤ M` without admitting an `f`-invariant direct-sum complement, `f` need not decompose into Peirce corners, yet it canonically descends to a quotient endomorphism `f.quotientEnd P hP` on `M ⧸ P` and, for a second `f`-invariant submodule `Q ≤ M`, to a subquotient endomorphism `f.subquotientEnd P Q hP hQ` on `Q ⧸ P.comap Q.subtype`.

**Main declarations**

- `Module.End.quotientEnd`, `Module.End.mapsTo_comap_subtype`, `Module.End.subquotientEnd`: induced quotient and subquotient endomorphisms over arbitrary rings.
- `Module.End.subquotientEnd_zero`, `Module.End.subquotientEnd_one`, `Module.End.subquotientEnd_add`, `Module.End.subquotientEnd_mul`, `Module.End.subquotientEnd_pow`, `Module.End.subquotientEnd_neg`, `Module.End.subquotientEnd_sub`, `Module.End.subquotientEnd_smul`, `Module.End.subquotientEnd_aeval`: algebraic and polynomial functoriality of `subquotientEnd`.
- `Module.End.subquotientQuotientMapEquiv`, `Module.End.subquotientQuotientMapEquiv_comp_subquotientEnd`, `Module.End.conjRingEquiv_subquotientQuotientMapEquiv_subquotientEnd`, `Module.End.subquotientTopEquiv`, `Module.End.subquotientTopEquiv_comp_subquotientEnd`, `Module.End.conjRingEquiv_subquotientTopEquiv_subquotientEnd`: quotient-image and top-submodule first-isomorphism equivalences and intertwining laws.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Subspace Pair Chains and Aggarwal--Ram Polynomiality

`PaperLib.LinearAlgebra.Endomorphism.SubspaceChainPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Endomorphism/SubspaceChainPoly.lean) · 16 public theorems · 5 definitions · 745 lines

This module proves the unconditional endomorphism dimension identity $\dim_F(W + \Delta(W)) + \dim_F(W \cap \Delta^{-1}(W)) = 2 \dim_F W$, defines the set of subspace pair chains `Module.End.subspacePairChain` with prescribed subspace and preimage-intersection dimensions, and establishes the Aggarwal--Ram polynomiality theorem: over any finite field $F$, the number of subspace pair chains for an endomorphism $\Delta$ of similarity class type $\tau$ equals the evaluation at $|F|$ of a universal integer polynomial `Module.End.subspacePairChainPoly` depending only on $\tau$ and the dimension-pair list.

**Main declarations**

- `Module.End.sup_map_le_iff_le_inf_comap`, `Module.End.finrank_sup_map_add_finrank_inf_comap`, `Module.End.finrank_inf_comap_eq_finrank_iff`: preimage-intersection equivalence and the unconditional dimension identity $\dim_F(W + \Delta(W)) + \dim_F(W \cap \Delta^{-1}(W)) = 2 \dim_F W$.
- `Module.End.subspacePairChain`, `Module.End.mem_subspacePairChain`, `Module.End.subspacePairChain_nil`, `Module.End.subspacePairChain_eq_empty_of_lt`, `Module.End.subspacePairChain_eq_empty_of_step_lt`, `Module.End.subspacePairChain_eq_empty_of_finrank_lt`, `Module.End.subspacePairChainEquivInvariantFlags`: subspace pair chains, admissibility vanishing lemmas, and identification of the diagonal case with `Module.End.invariantFlags`.
- `Module.End.subspacePairChainPoly`, `Module.End.subspacePairChainPoly_nil`, `Module.End.subspacePairChainPoly_of_not_admissible`, `Module.End.subspacePairChainPoly_of_eq`, `Module.End.subspacePairChainPoly_rec`, `Module.End.card_subspacePairChain_eq_eval`: the universal Aggarwal--Ram polynomial and the finite-field counting theorem $|\mathcal{C}(\Delta, \mathbf{p})| = Q_{\tau, \mathbf{p}}(|F|)$.
- `Module.End.natCard_subspacePairChain_zero_zmod_two_fin_two_diag`, `Module.End.natCard_subspacePairChain_zero_zmod_two_fin_two_offdiag`, `Module.End.natCard_subspacePairChain_nilpotent_zmod_two_fin_two`: concrete diagonal, vanishing, and non-invariant witnesses over $\mathbb{F}_2^2$.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics, Volume 1*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Green 1955](https://doi.org/10.1090/s0002-9947-1955-0072878-2), *The Characters of the Finite General Linear Groups*


