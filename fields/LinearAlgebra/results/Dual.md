# Dual

Area `PaperLib.LinearAlgebra.Dual` of DeepMind's PaperLib: 8 modules, 376 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DiagonalPairing` | 44 | Diagonal Dual Pairings, Evaluation Bases, and Intertwined Linear Equivalences |
| `FinitaryEnd/Basic` | 95 | Finitary Linear Maps, Division-Ring Transvections, and Dual-Tensor Rings |
| `FinitaryEnd/TensorHom` | 18 | Half-Finite Hom–Tensor Equivalences and Minimal-Rank Tensor Separation |
| `FinitaryEnd/Trace` | 18 | Traces of Finitary Endomorphisms |
| `Orientation` | 40 | Dual Orientations, Exact Sequence Duality, and Bilinear Discriminants |
| `OrthogonalBipolarFarkas/DualPairingFredholm` | 69 | Dual Pairings, Weak-* Bipolar Closure, Codimension Duality, and the Fredholm Alternative |
| `QuotientPrimal` | 32 | Quotient Primal Spaces and Dual Coannihilators |
| `SplitExact` | 60 | Dualization of Split Short Exact Sequences |

### Diagonal Dual Pairings, Evaluation Bases, and Intertwined Linear Equivalences

`PaperLib.LinearAlgebra.Dual.DiagonalPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dual/DiagonalPairing.lean) · 44 public theorems · 10 definitions · 819 lines

This module develops an explicit diagonal-pairing criterion certifying that a linear map $\psi : U^\vee \to_K W$ from a dual vector space to a primal vector space is an isomorphism, together with bijectivity invariance across intertwined homomorphisms and vanishing criteria for canonical submodule-to-quotient compositions:

1. Over any commutative semiring `R`, bijectivity invariance and induced linear equivalences for dual-to-primal `R`-linear maps intertwined by `R`-linear equivalences on domain duals and codomains (`PaperLib.Module.Dual.bijective_of_intertwined_iff`, `PaperLib.Module.Dual.intertwinedEquivOfBijective`).
2. Over any ring `R`, the canonical submodule-to-quotient composite homomorphism `PaperLib.Submodule.compositeQuotMap` ($S_1 \hookrightarrow V \twoheadrightarrow V / S_2$), its kernel and vanishing characterizations (`PaperLib.Submodule.ker_compositeQuotMap`, `PaperLib.Submodule.map_ker_compositeQuotMap`, `PaperLib.Submodule.compositeQuotMap_eq_zero_iff_le`), and over any division ring `K`, diagonal vanishing on injective families of equidimensional subspaces of a finite-dimensional vector space (`PaperLib.Submodule.compositeQuotMap_eq_zero_iff`, `PaperLib.Submodule.compositeQuotMap_ne_zero_of_ne`).
3. Over any field `K` and finite index type `ι`, the `Prop`-valued mixin class `PaperLib.Module.Dual.IsDiagonalDualPairing` certifying $\dim_K U = \dim_K W = |\iota|$ and $\mathrm{ev}_B(j)(\psi(\mathrm{ev}_A(i))) \ne 0 \iff i = j$, linear independence of evaluation families, dual evaluation bases via Mathlib's `basisOfLinearIndependentOfCardEqFinrank'`, coordinate extraction formulas, bijectivity, the induced linear equivalence `PaperLib.Module.Dual.diagonalPairingLinearEquiv`, and the subspace-quotient criterion `PaperLib.Module.Dual.isDiagonalDualPairing_of_compositeQuotMap`.
4. Over any field `K`, bijectivity, finite-dimensionality, and dimension transfer across intertwined diagonal dual pairings (`PaperLib.Module.Dual.bijective_of_intertwined_diagonal`, `PaperLib.Module.Dual.intertwinedLinearEquiv`), together with bijectivity transfer and induced linear equivalences along injective dual-space restrictions (`PaperLib.Module.Dual.bijective_of_injective_intertwined`, `PaperLib.Module.Dual.bijective_of_injective_intertwined_diagonal`, `PaperLib.Module.Dual.restrictedLinearEquiv`).

**Main definitions**

- `PaperLib.Module.Dual.intertwinedEquivOfBijective`: bundled `R`-linear equivalence `Module.Dual R U ≃ₗ[R] W` induced by intertwining with a bijective map.
- `PaperLib.Submodule.compositeQuotMap`: canonical composite map `S₁ →ₗ[R] V ⧸ S₂`.
- `PaperLib.Module.Dual.IsDiagonalDualPairing`: `Prop`-valued mixin class certifying a diagonal dual pairing on finite-dimensional vector spaces over a field `K`.
- `PaperLib.Module.Dual.IsDiagonalDualPairing.dualBasisLeft`, `PaperLib.Module.Dual.IsDiagonalDualPairing.dualBasisRight`: dual evaluation bases of `Module.Dual K U` and `Module.Dual K W`.
- `PaperLib.Module.Dual.diagonalPairingLinearEquiv`, `PaperLib.Module.Dual.intertwinedLinearEquiv`, `PaperLib.Module.Dual.restrictedLinearEquiv`: bundled `K`-linear equivalences `Module.Dual K U ≃ₗ[K] W` from diagonal dual pairings, intertwined pairings, and injective restrictions.

**Main results**

- `PaperLib.Module.Dual.bijective_of_intertwined_iff`: bijectivity invariance across intertwined dual-to-primal `R`-linear maps.
- `PaperLib.Submodule.ker_compositeQuotMap`, `PaperLib.Submodule.map_ker_compositeQuotMap`, `PaperLib.Submodule.compositeQuotMap_eq_zero_iff_le`, `PaperLib.Submodule.compositeQuotMap_eq_zero_iff`, `PaperLib.Submodule.compositeQuotMap_ne_zero_of_ne`: kernel and vanishing characterizations of `PaperLib.Submodule.compositeQuotMap`.
- `PaperLib.Module.Dual.isDiagonalDualPairing_iff`, `PaperLib.Module.Dual.isDiagonalDualPairing_fin_iff`, `PaperLib.Module.Dual.isDiagonalDualPairing_of_factored_eval`, `PaperLib.Module.Dual.linearIndependent_left_of_isDiagonalDualPairing`, `PaperLib.Module.Dual.linearIndependent_right_of_isDiagonalDualPairing`, `PaperLib.Module.Dual.IsDiagonalDualPairing.eval_eq_repr_mul`, `PaperLib.Module.Dual.IsDiagonalDualPairing.apply_eq_repr_mul`, `PaperLib.Module.Dual.bijective_of_isDiagonalDualPairing`, `PaperLib.Module.Dual.isDiagonalDualPairing_of_compositeQuotMap`: characterizations, linear independence, coordinate extraction, bijectivity, and subspace-quotient criterion for diagonal dual pairings.
- `PaperLib.Module.Dual.bijective_of_intertwined_diagonal`, `PaperLib.Module.Dual.finiteDimensional_left_of_intertwined_diagonal`, `PaperLib.Module.Dual.finiteDimensional_right_of_intertwined_diagonal`, `PaperLib.Module.Dual.finrank_left_of_intertwined_diagonal`, `PaperLib.Module.Dual.finrank_right_of_intertwined_diagonal`, `PaperLib.Module.Dual.finrank_eq_of_intertwined_diagonal`, `PaperLib.Module.Dual.bijective_of_injective_intertwined`, `PaperLib.Module.Dual.bijective_of_injective_intertwined_diagonal`: bijectivity and dimension transfer under intertwined diagonal pairings and injective dual restrictions.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Finitary Linear Maps, Division-Ring Transvections, and Dual-Tensor Rings

`PaperLib.LinearAlgebra.Dual.FinitaryEnd.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dual/FinitaryEnd/Basic.lean) · 95 public theorems · 24 definitions · 1,369 lines

This module develops finitary (finitely generated range / finite-rank) linear maps over rings and division rings, right transvections and balanced dual-tensor rings over division rings, dual-tensor non-unital algebras over fields, and separation witnesses on $\mathbb{Q}^{(\mathbb{N})}$.

**Main definitions**

- `PaperLib.LinearMap.IsFinitary`: predicate that a linear map has finitely generated range.
- `PaperLib.Module.End.rightTransvection`: rank-one right transvection $u \mapsto v \cdot f(u)$ over a division ring (or ring).
- `PaperLib.Module.End.finitarySubring`, `PaperLib.Module.End.subspaceFinitarySubring`: non-unital subrings of finitary and $\Phi$-generated endomorphisms over a division ring.
- `PaperLib.Module.End.DualTensorRing`, `PaperLib.Module.End.DualTensorRing.equivBalanced`, `PaperLib.Module.End.DualTensorRing.tmul`, `PaperLib.Module.End.DualTensorRing.toEnd`, `PaperLib.Module.End.DualTensorRing.toSubspaceFinitary`, `PaperLib.Module.End.dualTensorRingEquivSubspaceFinitary`, `PaperLib.Module.End.dualTensorRingEquivFinitary`: the balanced dual-tensor non-unital ring and its canonical isomorphisms onto finitary endomorphism subrings.
- `PaperLib.Module.End.finitarySubalgebra`, `PaperLib.Module.End.subspaceFinitarySubalgebra`: non-unital subalgebras of finitary and $\Phi$-generated endomorphisms over a field.
- `PaperLib.Module.End.DualTensorAlgebra`, `PaperLib.Module.End.DualTensorAlgebra.equivTensor`, `PaperLib.Module.End.DualTensorAlgebra.tmul`, `PaperLib.Module.End.DualTensorAlgebra.toEnd`, `PaperLib.Module.End.DualTensorAlgebra.toSubspaceFinitary`, `PaperLib.Module.End.dualTensorAlgebraEquivFinitary`, `PaperLib.Module.End.dualTensorAlgebraEquivFullFinitary`: the dual-tensor non-unital algebra over a field and its canonical algebra isomorphisms onto finitary endomorphism subalgebras.

**Main results**

- `PaperLib.LinearMap.isFinitary_zero`, `PaperLib.LinearMap.IsFinitary.add`, `PaperLib.LinearMap.IsFinitary.neg`, `PaperLib.LinearMap.IsFinitary.sub`, `PaperLib.LinearMap.IsFinitary.comp_left`, `PaperLib.LinearMap.IsFinitary.comp_right`, `PaperLib.LinearMap.IsFinitary.smul`, `PaperLib.LinearMap.isFinitary_iff_finite_quotientKer`, `PaperLib.LinearMap.isFinitary_smulRight`: closure and quotient characterization of finitary linear maps.
- `PaperLib.Module.End.rightTransvection_mul_rightTransvection`, `PaperLib.Module.End.rightTransvection_eq_zero_iff`, `PaperLib.Module.End.finrank_range_rightTransvection_le_one`, `PaperLib.Module.End.finrank_range_eq_one_iff_exists_rightTransvection`: calculus and rank-one characterization of right transvections over division rings.
- `PaperLib.Module.End.subspaceFinitarySubring_eq_addSubgroupClosure`, `PaperLib.Module.End.subspaceFinitarySubring_le_finitarySubring`, `PaperLib.Module.End.subspaceFinitarySubring_top_eq_finitarySubring`, `PaperLib.Module.End.DualTensorRing.toSubspaceFinitary_bijective`: additive closure and ring-isomorphism structure theorems over division rings.
- `PaperLib.Module.End.subspaceFinitarySubalgebra_eq_span`, `PaperLib.Module.End.subspaceFinitarySubalgebra_le_finitarySubalgebra`, `PaperLib.Module.End.subspaceFinitarySubalgebra_top_eq_finitarySubalgebra`, `PaperLib.Module.End.exists_apply_eq_one_of_ne_bot`, `PaperLib.Module.End.DualTensorAlgebra.toSubspaceFinitary_bijective`: linear-span characterization and non-unital algebra isomorphism over fields.
- `PaperLib.Module.End.not_isFinitary_id_finsupp_nat_rat`, `PaperLib.Module.End.finitarySubalgebra_finsupp_nat_rat_ne_top`, `PaperLib.Module.End.subspaceFinitarySubalgebra_lt_finitarySubalgebra_finsupp`: properness and separation witnesses on $\mathbb{N} \to_0 \mathbb{Q}$.

**Sources**: [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Half-Finite Hom–Tensor Equivalences and Minimal-Rank Tensor Separation

`PaperLib.LinearAlgebra.Dual.FinitaryEnd.TensorHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dual/FinitaryEnd/TensorHom.lean) · 18 public theorems · 2 definitions · 502 lines

This module establishes the half-finite Hom–tensor equivalences over an arbitrary commutative semiring (requiring finite projectivity only on the right-hand factors) together with minimal-rank pure-tensor decompositions and separation lemmas for linear maps over a field:

1. **Half-finite Hom–tensor equivalence**: over any `[CommSemiring R]` and arbitrary `R`-modules `M` and `P`, when `Q` is finitely generated and projective (`[Module.Finite R Q] [Module.Projective R Q]`), the canonical map `TensorProduct.rTensorHomToHomRTensor (.id R) M P Q` is an equivalence `PaperLib.TensorProduct.rTensorHomEquivHomRTensorRight`: `(M →ₗ[R] P) ⊗[R] Q ≃ₗ[R] (M →ₗ[R] P ⊗[R] Q)`, proved by retracting `Q` onto `Fin n → R` via `Module.Finite.exists_comp_eq_id_of_projective`. Combined with `PaperLib.Module.Finite.linearMap_of_projective`, `PaperLib.Module.Projective.linearMap`, and `TensorProduct.lTensorHomEquivHomLTensor`, this yields `PaperLib.TensorProduct.rightFiniteHomTensorHomEquiv`: `(M →ₗ[R] P) ⊗[R] (N →ₗ[R] Q) ≃ₗ[R] (M ⊗[R] N →ₗ[R] P ⊗[R] Q)` whenever `N` and `Q` are finite projective `R`-modules, with no finiteness or projectivity hypotheses on `M` or `P`.
2. **Minimal-rank tensor decomposition and separation over a field**: `PaperLib.TensorProduct.tmul_eq_zero_iff_of_field` (derived from `TauCeti.tmul_ne_zero`), `PaperLib.TensorProduct.exists_linearIndependent_sum_tmul` expressing any `z : U ⊗[K] V` as a finite sum `∑ i : Fin r, u i ⊗ₜ[K] v i` with both `u` and `v` linearly independent, the rank minimality bound `PaperLib.TensorProduct.le_of_linearIndependent_sum_tmul`, and the two pointwise separation lemmas `PaperLib.LinearMap.eq_zero_of_sum_tmul_apply_eq_zero` and `PaperLib.LinearMap.eq_zero_of_sum_smul_eq_zero`.
3. **Non-vacuity witnesses on `ℕ →₀ ℚ` and `Fin 2 → ℚ`**: infinite-dimensionality of `ℕ →₀ ℚ` (`PaperLib.TensorProduct.not_finite_nat_finsupp_rat`), together with concrete examples witnessing `PaperLib.TensorProduct.rightFiniteHomTensorHomEquiv` on `((ℕ →₀ ℚ) ⊗[ℚ] (Fin 2 → ℚ)) →ₗ[ℚ] ((ℕ →₀ ℚ) ⊗[ℚ] (Fin 2 → ℚ))` and the minimal rank-2 pure tensor `e₀ ⊗ₜ d₀ + e₁ ⊗ₜ d₁` in `(ℕ →₀ ℚ) ⊗[ℚ] (Fin 2 → ℚ)`.

**Main definitions**

- `PaperLib.TensorProduct.rTensorHomEquivHomRTensorRight`: half-finite Hom–tensor equivalence on the right factor without finiteness or projectivity hypotheses on `M` or `P`.
- `PaperLib.TensorProduct.rightFiniteHomTensorHomEquiv`: right-finite Hom–tensor equivalence `(M →ₗ[R] P) ⊗[R] (N →ₗ[R] Q) ≃ₗ[R] (M ⊗[R] N →ₗ[R] P ⊗[R] Q)`.

**Main results**

- `PaperLib.TensorProduct.bijective_rTensorHomToHomRTensor_right`: bijectivity of `TensorProduct.rTensorHomToHomRTensor (.id R) M P Q` for finite projective `Q`.
- `PaperLib.Module.Finite.linearMap_of_projective`, `PaperLib.Module.Projective.linearMap`: finite projectivity of `N →ₗ[R] Q` from finite projectivity of `N` and `Q`.
- `PaperLib.TensorProduct.bijective_homTensorHomMap_right`: bijectivity of `TensorProduct.homTensorHomMap (.id R) M N P Q` for finite projective `N` and `Q`.
- `PaperLib.TensorProduct.tmul_eq_zero_iff_of_field`, `PaperLib.TensorProduct.exists_linearIndependent_sum_tmul`, `PaperLib.TensorProduct.le_of_linearIndependent_sum_tmul`: vanishing of pure tensors, minimal-rank bi-independent pure-tensor decomposition, and rank minimality over a field.
- `PaperLib.LinearMap.eq_zero_of_sum_tmul_apply_eq_zero`, `PaperLib.LinearMap.eq_zero_of_sum_smul_eq_zero`: pointwise linear-map separation over a field or commutative semiring.
- `PaperLib.TensorProduct.not_finite_nat_finsupp_rat`: infinite-dimensionality of `ℕ →₀ ℚ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Traces of Finitary Endomorphisms

`PaperLib.LinearAlgebra.Dual.FinitaryEnd.Trace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dual/FinitaryEnd/Trace.lean) · 18 public theorems · 3 definitions · 447 lines

Over any field $K$ and $K$-vector space $V$ of arbitrary (possibly infinite) dimension, the dual-tensor algebra isomorphism `PaperLib.Module.End.dualTensorAlgebraEquivFullFinitary` identifies `PaperLib.Module.End.DualTensorAlgebra K V ⊤` with `PaperLib.Module.End.finitarySubalgebra K V`. Transporting the intrinsic evaluation contraction `contractRight K V : V ⊗[K] Module.Dual K V →ₗ[K] K` across `(PaperLib.Module.End.dualTensorAlgebraEquivFullFinitary).symm` defines a coordinate-free $K$-linear trace `PaperLib.Module.End.finitaryTrace : PaperLib.Module.End.finitarySubalgebra K V →ₗ[K] K` without any finite-dimensionality hypothesis on $V$.

**Main definitions**

- `PaperLib.Module.End.finitaryTrace`: coordinate-free $K$-linear trace on `PaperLib.Module.End.finitarySubalgebra K V`.

**Main results**

- `PaperLib.Module.End.mul_mem_finitarySubalgebra_left`, `PaperLib.Module.End.mul_mem_finitarySubalgebra_right`: two-sided ideal closure of `PaperLib.Module.End.finitarySubalgebra K V` inside `Module.End K V`.
- `PaperLib.Module.End.finitaryTrace_def`, `PaperLib.Module.End.finitaryTrace_dualTensorAlgebra`, `PaperLib.Module.End.finitaryTrace_dualTensorAlgebra_tmul`, `PaperLib.Module.End.finitaryTrace_smulRight`, `PaperLib.Module.End.finitaryTrace_subspaceFinitary_tmul`: definitional unfolding and evaluation on dual tensors and rank-one generators.
- `PaperLib.Module.End.finitaryTrace_comp_comm`, `PaperLib.Module.End.finitaryTrace_mul_left`, `PaperLib.Module.End.finitaryTrace_mul_comm`: rectangular and endomorphism cyclicity of `PaperLib.Module.End.finitaryTrace` when at least one factor is finitary.
- `PaperLib.Module.End.finitaryTrace_eq_trace`, `PaperLib.Module.End.finitaryTrace_eq_trace_of_range_le`, `PaperLib.Module.End.finitaryTrace_eq_trace_range`: agreement of `PaperLib.Module.End.finitaryTrace` with `LinearMap.trace` on finite-dimensional spaces and finite-dimensional subspaces containing the range.
- `PaperLib.Module.End.isIdempotentElem_finitarySubalgebra_iff`, `PaperLib.Module.End.finitaryTrace_eq_zero_of_isNilpotent`, `PaperLib.Module.End.finitaryTrace_of_isIdempotentElem`: characterization of idempotents, vanishing on nilpotent finitary endomorphisms, and rank formula for idempotent finitary endomorphisms.
- `PaperLib.Module.End.finitaryTrace_rankTwoProj_finsupp_nat_rat`, `PaperLib.Module.End.finitaryTrace_shift_commutator_finsupp_nat_rat`: infinite-dimensional non-vacuity witnesses on $\mathbb{N} \to_0 \mathbb{Q}$ separating `PaperLib.Module.End.finitaryTrace` from `LinearMap.trace` and witnessing nonzero trace on a finitary commutator of non-finitary shifts.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*


### Dual Orientations, Exact Sequence Duality, and Bilinear Discriminants

`PaperLib.LinearAlgebra.Dual.Orientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dual/Orientation.lean) · 40 public theorems · 7 definitions · 920 lines

This module develops the orientation calculus of linear dual modules over commutative rings and strictly linearly ordered commutative rings:

1. **Dual basis transition determinants**: for finite bases `b` and `b'` of an `R`-module `M`, the transition matrix between `b.dualBasis` and `b'.dualBasis` in `Module.Dual R M` is the transpose of `b'.toMatrix b`, giving `b.dualBasis.det b'.dualBasis = b'.det b` (`PaperLib.Module.Basis.dualBasis_det_dualBasis`), `b.det b' * b.dualBasis.det b'.dualBasis = 1` (`PaperLib.Module.Basis.det_mul_dualBasis_det`), and the ordered-ring orientation comparisons `PaperLib.Module.Basis.dualBasis_orientation_eq_iff` and `PaperLib.Module.Basis.dualBasis_orientation_eq_neg_iff`.
2. **Dual orientations and contravariant functoriality**: for a finite free `R`-module `M` and `hι : Fintype.card ι = Module.finrank R M`, `PaperLib.Orientation.dual` assigns to `o` its canonical dual orientation on `Module.Dual R M` (retaining both signs in rank zero), bundled as `PaperLib.Orientation.dualEquiv`, with contravariant naturality `PaperLib.Orientation.dual_map` and `PaperLib.Orientation.map_dualMap_dual`, reindexing `PaperLib.Orientation.reindex_dual`, bidual reflexivity `PaperLib.Orientation.map_evalEquiv`, and product compatibility `PaperLib.Orientation.dual_prod`.
3. **Koszul sign law for dualized short exact sequences**: for a short exact sequence `0 → A → B → C → 0` with finite free outer terms of ranks `m` and `n`, the dual sequence `0 → C^* → B^* → A^* → 0` is short exact (`LinearMap.dualMap_injective_of_surjective`, `LinearMap.exact_lcomp_of_exact_of_surjective`, `PaperLib.LinearMap.dualMap_surjective_of_projective`), and dualizing `Orientation.ofExact` introduces the Koszul sign `(-1) ^ (m * n)` (`PaperLib.Orientation.dual_ofExact`), witnessed non-vacuously at `m = n = 1` over `ℤ` (`PaperLib.Orientation.dual_ofExact_inl_snd_int_eq_neg`).
4. **Bilinear discriminant criterion**: for an `R`-bilinear form `B : M →ₗ[R] M →ₗ[R] R` whose left evaluation is an equivalence `eB : M ≃ₗ[R] Module.Dual R M`, the Gram determinant in any basis `b` is a unit (`PaperLib.LinearMap.isUnit_gram_det_of_equiv`), and `eB` maps *every* orientation `o` to `o.dual` iff the Gram determinant is positive (`PaperLib.Orientation.map_eq_dual_iff_gram_det_pos`) and to `-o.dual` iff it is negative (`PaperLib.Orientation.map_eq_neg_dual_iff_gram_det_neg`), witnessed on `ℤ × ℤ` by `PaperLib.LinearMap.intEuclideanBilin` and `PaperLib.LinearMap.intLorentzBilin`.

**Main definitions**

- `PaperLib.Orientation.dual`: canonical dual orientation on `Module.Dual R M`.
- `PaperLib.Orientation.dualEquiv`: equivalence between orientations of `M` and `Module.Dual R M`.
- `PaperLib.LinearMap.intEuclideanBilin`, `PaperLib.LinearMap.intEuclideanEquiv`: standard Euclidean `ℤ`-bilinear pairing on `ℤ × ℤ` and its musical equivalence.
- `PaperLib.LinearMap.intLorentzBilin`, `PaperLib.LinearMap.intLorentzEquiv`: Lorentzian `ℤ`-bilinear pairing on `ℤ × ℤ` and its musical equivalence.

**Main results**

- `PaperLib.Module.Basis.dualBasis_det_dualBasis`, `PaperLib.Module.Basis.det_mul_dualBasis_det`, `PaperLib.Module.Basis.dualBasis_orientation_eq_iff`, `PaperLib.Module.Basis.dualBasis_orientation_eq_neg_iff`: dual basis transition determinants and orientation comparisons.
- `PaperLib.Orientation.dual_eq_smul_dualBasis_orientation`, `PaperLib.Orientation.dual_basis_orientation`, `PaperLib.Orientation.dual_neg`, `PaperLib.Orientation.dual_units_smul`, `PaperLib.Orientation.signBasis_dual`: algebraic and sign properties of dual orientations.
- `PaperLib.Orientation.dual_map`, `PaperLib.Orientation.map_dualMap_dual`, `PaperLib.Orientation.reindex_dual`, `PaperLib.Orientation.map_evalEquiv`, `PaperLib.Orientation.dual_prod`: functoriality, biduality, and product compatibility.
- `PaperLib.LinearMap.dualMap_surjective_of_projective`, `PaperLib.Orientation.dual_ofExact`, `PaperLib.Orientation.dual_ofExact_of_even`: dual short exactness and Koszul sign law.
- `PaperLib.LinearMap.isUnit_gram_det_of_equiv`, `PaperLib.Orientation.map_eq_dual_iff_gram_det_pos`, `PaperLib.Orientation.map_eq_neg_dual_iff_gram_det_neg`: bilinear discriminant criterion.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Dual Pairings, Weak-* Bipolar Closure, Codimension Duality, and the Fredholm Alternative

`PaperLib.LinearAlgebra.Dual.OrthogonalBipolarFarkas.DualPairingFredholm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dual/OrthogonalBipolarFarkas/DualPairingFredholm.lean) · 69 public theorems · 10 definitions · 1,244 lines

This module develops the algebraic and weak-topology duality theory of bilinear pairings via Mathlib's `Submodule.orthogonalBilin`, dual annihilators, codimension identities, the index-zero and finite-dimensional Fredholm alternative, and the Erdős–Kaplansky bidual rank jump, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearAlgebra.Dual.pairingWeakClosedOrderIso`: order-reversing isomorphism between `WeakBilin B`-closed subspaces of `M` and `WeakBilin B.flip`-closed subspaces of `N`.
- `PaperLib.LinearAlgebra.Dual.dualWeakClosedOrderIso`: order-reversing isomorphism between subspaces of `V` and weak-* closed subspaces of `Module.Dual K V`.
- `PaperLib.LinearAlgebra.Dual.perfectPairingOrderIso`: order-reversing lattice isomorphism `Submodule K M ≃o (Submodule K N)ᵒᵈ` induced by a perfect pairing `B`.

**Main results**

- `PaperLib.LinearAlgebra.Dual.closure_weakBilin_eq_orthogonalBilin_bipolar`, `PaperLib.LinearAlgebra.Dual.isClosed_weakBilin_iff_bipolar`: weak bipolar closure theorem for bilinear pairings over a `T1Space` field `K`, and its weak-* specialization `PaperLib.LinearAlgebra.Dual.closure_weakStar_eq_dualAnnihilator_dualCoannihilator`.
- `PaperLib.LinearAlgebra.Dual.doubleAnnihilator_perfectPairing_latticeAnti`, `PaperLib.LinearAlgebra.Dual.perfectPairingOrderIso_eval_eq_orderIsoFiniteDimensional`: combined weak-* bipolar closure, perfect-pairing lattice anti-isomorphism, and agreement with `Subspace.orderIsoFiniteDimensional` for reflexive spaces.
- `PaperLib.LinearAlgebra.Dual.finrank_dualAnnihilator_eq_finrank_quotient`, `PaperLib.LinearAlgebra.Dual.finrank_quotient_dualCoannihilator_eq_finrank`, `PaperLib.LinearAlgebra.Dual.finrank_orthogonalBilin_of_isPerfPair`, `PaperLib.LinearAlgebra.Dual.dual_prodEquiv_quotient_of_isCompl`: codimension duality formulas and split-exact dual product decompositions.
- `PaperLib.LinearAlgebra.Dual.range_ker_dualCoannihilator_solvability`, `PaperLib.LinearAlgebra.Dual.algebraicFredholmAlternative_tfae`, `PaperLib.LinearAlgebra.Dual.fredholmAlternative_indexZero_tfae`, `PaperLib.LinearAlgebra.Dual.fredholmAlternative_finiteDim_tfae`: transpose solvability duality and the index-zero and finite-dimensional Fredholm alternatives.
- `PaperLib.LinearAlgebra.Dual.erdosKaplansky_bidual_lift_rank_jump`, `PaperLib.LinearAlgebra.Dual.erdosKaplansky_bidual_rank_jump`, `PaperLib.LinearAlgebra.Dual.transposeRange_eq_kerAnnihilator_finiteDim`: Erdős–Kaplansky strict bidual rank jump and combined finite-dimensional transpose duality.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Trèves 2006](https://openalex.org/W1533055209), *Topological Vector Spaces, Distributions and Kernels*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Quotient Primal Spaces and Dual Coannihilators

`PaperLib.LinearAlgebra.Dual.QuotientPrimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dual/QuotientPrimal.lean) · 32 public theorems · 12 definitions · 626 lines

This module studies the quotient primal module `(T^* / K)^*` associated to a submodule `K ≤ T^*` of the dual module `T^*` of a module `T`, together with its canonical evaluation restriction `p_K : T → K^*` (`PaperLib.Submodule.quotientPrimalProjection`) factored through `Submodule.dualRestrict` over any commutative semiring `K₀`, dual retractions `r_{K,s} : T → (T^* / K)^*` (`PaperLib.Submodule.quotientPrimalRetraction`), dual kernel projections `ρ_{K,s} : T^* → K` (`PaperLib.Submodule.dualKerProjectionOfSection`), and quotient double-annihilator evaluation maps `e_W : T → T^{**} / W^{\perp\perp}` (`PaperLib.Submodule.quotientDualAnnihilatorEval`) over any commutative ring `K₀`. When `T` is reflexive (`Module.IsReflexive`), we construct the injective quotient primal inclusion `j_K : (T^* / K)^* ↪ T`, establish the bundled linear equivalence `PaperLib.Submodule.quotientPrimalEquivDualCoannihilator` onto `Submodule.dualCoannihilator` and middle exactness of `(T^* / K)^* → T → K^*`, and assemble the primal section `σ_{K,s} : K^* → T` and biproduct linear equivalence `PaperLib.Submodule.quotientPrimalProdEquivOfSection` induced by any linear section of `Submodule.mkQ`. Over a field, we identify the kernel of `e_W` with `W`, prove surjectivity of `p_K` for finite-dimensional `K ≤ T^*` without ambient finiteness on `T`, and establish `Module.finrank` identities when `T` is finite-dimensional. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Submodule.quotientPrimalProjection`: canonical `K₀`-linear evaluation restriction `p_K : T →ₗ[K₀] Module.Dual K₀ K` over a commutative semiring `K₀`.
- `PaperLib.Submodule.quotientPrimalRetraction`, `PaperLib.Submodule.dualKerProjectionOfSection`: dual retractions `r_{K,s} : T → (T^* / K)^*` and complementary dual kernel projections `ρ_{K,s} : T^* → K` induced by a `K₀`-linear section `s : T^* / K → T^*` of `Submodule.mkQ` over a commutative ring `K₀`.
- `PaperLib.Submodule.quotientDualAnnihilatorEval`: canonical `K₀`-linear evaluation map `e_W : T → T^{**} / W^{\perp\perp}` modulo the double `Submodule.dualAnnihilator` of `W ≤ T`.
- `PaperLib.Submodule.quotientPrimalInclusion`, `PaperLib.Submodule.quotientPrimalEquivDualCoannihilator`: injective inclusion `j_K : (T^* / K)^* ↪ T` for a reflexive module `T` and linear equivalence onto `K.dualCoannihilator`.
- `PaperLib.Submodule.quotientPrimalSection`, `PaperLib.Submodule.quotientPrimalProdEquivOfSection`: dual splitting section `σ_{K,s} : K^* → T` and bundled biproduct equivalence `T ≃ₗ[K₀] (T^* / K)^* × K^*` from a linear section of `Submodule.mkQ`.

**Main results**

- `PaperLib.Submodule.ker_quotientPrimalProjection_eq_dualCoannihilator`, `PaperLib.Submodule.ker_quotientDualAnnihilatorEval`: kernel characterizations of `p_K` and `e_W` via `Submodule.dualCoannihilator`.
- `PaperLib.Submodule.map_evalEquiv_dualCoannihilator`, `PaperLib.Submodule.range_quotientPrimalInclusion_eq_dualCoannihilator`, `PaperLib.Submodule.exact_quotientPrimalInclusion_quotientPrimalProjection`: reflexivity coannihilator transport and middle exactness of `(T^* / K)^* → T → K^*`.
- `PaperLib.Submodule.surjective_quotientPrimalProjection_of_section`, `PaperLib.Submodule.quotientPrimalInclusion_comp_retraction_add_section_comp_projection`: split surjectivity of `p_K` and idempotent splitting decomposition of `LinearMap.id` on `T`.
- `PaperLib.Submodule.ker_quotientDualAnnihilatorEval_eq_self`, `PaperLib.Submodule.surjective_quotientPrimalProjection`, `PaperLib.Submodule.finrank_dual_quotient_add`, `PaperLib.Submodule.finrank_dual_quotient`: field-level evaluation kernel, surjectivity of `p_K` for finite-dimensional `K ≤ T^*`, and `Module.finrank` identities.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Dualization of Split Short Exact Sequences

`PaperLib.LinearAlgebra.Dual.SplitExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Dual/SplitExact.lean) · 60 public theorems · 5 definitions · 943 lines

This module develops the algebraic theory of split short exact sequences of modules and their contravariant dualization under $\mathrm{Hom}_R(-, R)$:

- over any semiring $R$, the `Prop`-valued mixin classes `PaperLib.Module.Dual.IsSplitShortExact` and `PaperLib.Module.Dual.IsOrthogonalSplitShortExact` for diagrams $0 \to K \xrightarrow{\iota} A \xrightarrow{\pi} Q \to 0$ equipped with a retraction $\tau : A \to K$ and a section $\sigma : Q \to A$, automatic orthogonality $\tau(\sigma(q)) = 0$ whenever $K$ or $A$ satisfies additive cancellation (`IsCancelAdd`, and hence over any ring $R$), and non-degenerate `[Nontrivial R]` positive and negative witnesses on $R \times R$;
- over any commutative semiring $R$, contravariant dualization of sections, retractions, and split decompositions yielding full short exactness of $0 \to Q^\vee \xrightarrow{\pi^\vee} A^\vee \xrightarrow{\iota^\vee} K^\vee \to 0$, preservation of orthogonal split short exactness under `Module.Dual.transpose`, and the explicit $R$-linear biproduct isomorphism `PaperLib.Module.Dual.splitDualProdEquiv` ($A^\vee \simeq_R Q^\vee \times K^\vee$, specialized over a commutative ring to `PaperLib.Module.Dual.splitDualProdEquivOfRing` without an explicit orthogonality hypothesis);
- over any commutative semiring $R$, specialization at $K = R$ via generator evaluation $\mathrm{ev}_{\iota(1)} : A^\vee \to R$, exactness of $Q^\vee \xrightarrow{\pi^\vee} A^\vee \xrightarrow{\mathrm{ev}_{\iota(1)}} R$, the base-semiring dual biproduct isomorphism `PaperLib.Module.Dual.splitRingDualProdEquiv` ($A^\vee \simeq_R Q^\vee \times R$), and concrete range and evaluation witnesses on $R \times R$.

**Main definitions**

- `PaperLib.Module.Dual.IsSplitShortExact`: mixin predicate on $(\iota, \pi, \tau, \sigma)$ over a semiring $R$ asserting $\tau \circ \iota = \mathrm{id}_K$, $\pi \circ \sigma = \mathrm{id}_Q$, $\pi(\iota(k)) = 0$, and $\iota(\tau(a)) + \sigma(\pi(a)) = a$.
- `PaperLib.Module.Dual.IsOrthogonalSplitShortExact`: refinement of `PaperLib.Module.Dual.IsSplitShortExact` adding the cross-vanishing law $\tau(\sigma(q)) = 0$, automatic under `[IsCancelAdd K]` or `[IsCancelAdd A]` via `PaperLib.Module.Dual.IsSplitShortExact.toIsOrthogonalSplitShortExact`.
- `PaperLib.Module.Dual.splitDualProdEquiv`, `PaperLib.Module.Dual.splitDualProdEquivOfRing`, `PaperLib.Module.Dual.splitRingDualProdEquiv`: explicit $R$-linear dual biproduct equivalences $A^\vee \simeq_R Q^\vee \times K^\vee$ and $A^\vee \simeq_R Q^\vee \times R$.

**Main results**

- `PaperLib.Module.Dual.dual_injective_of_section`, `PaperLib.Module.Dual.transpose_surjective_of_retraction`, `PaperLib.Module.Dual.transpose_comp_section_add_transpose_comp_retraction`, `PaperLib.Module.Dual.mem_range_transpose_iff_of_split`, `PaperLib.Module.Dual.exact_transpose_transpose_of_split`, `PaperLib.Module.Dual.IsSplitShortExact.exact_transpose`: exactness and operator decomposition of the dual sequence $0 \to Q^\vee \xrightarrow{\pi^\vee} A^\vee \xrightarrow{\iota^\vee} K^\vee \to 0$.
- `PaperLib.Module.Dual.IsOrthogonalSplitShortExact.transpose`: preservation of orthogonal split short exactness under transposition.
- `PaperLib.Module.Dual.dual_surjective_of_retraction`, `PaperLib.Module.Dual.dual_exact_of_split`, `PaperLib.Module.Dual.exact_transpose_of_split`: generator evaluation exactness for split extensions $0 \to R \xrightarrow{\iota} A \xrightarrow{\pi} Q \to 0$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


