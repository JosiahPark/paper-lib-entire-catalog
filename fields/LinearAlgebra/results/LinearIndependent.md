# Linear Independent

Area `PaperLib.LinearAlgebra.LinearIndependent` of DeepMind's PaperLib: 12 modules, 500 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 49 | Algebraic, Polynomial, Frobenius, and Character Criteria for Linear Independence |
| `Basic` | 47 | Injective Reindexing, Block Concatenations, Retracted Coproducts, and Filtration-Adapted Bases |
| `GeneralLinearGroup/Functoriality` | 53 | Contragredient Duality, Scalar Extension and Restriction, and Monoidal Functoriality |
| `GeneralPosition` | 68 | General Position in Coordinate Spaces and Field-Tower Extraction Estimates |
| `GrassmannSteinitzMatroid/RepresentableMatroidIngleton` | 34 | Vector Matroid Rank, Orthogonal Dual Rank Identity, Minor Permanence, and Ingleton's Inequality |
| `LinearPMap/Comp` | 38 | Range and Maximal Composition of Partial Linear Maps |
| `LinearPMap/Invariant` | 28 | Lattice of Invariant Submodules and Algebraic Properties of Restrictions |
| `LinearPMap/LinearEquiv` | 41 | Transport and Conjugation of Partial Linear Maps Along Linear Equivalences |
| `LinearPMap/Pow` | 40 | Iterates and Smooth Core of a Partial Linear Endomorphism |
| `LinearPMap/Shift` | 24 | Algebraic Perturbations, Scalar Shifts, and Scalar Restriction of Partial Linear Maps |
| `NatSpan` | 62 | Free Additive Cones, Weight Dominance Partial Orders, and List Combination Rigidity |
| `RealInterval` | 16 | Linearly Independent Real Families in Open Intervals |

### Algebraic, Polynomial, Frobenius, and Character Criteria for Linear Independence

`PaperLib.LinearAlgebra.LinearIndependent.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/Algebra.lean) · 49 public theorems · 0 definitions · 939 lines

This module extends `TauCeti.LinearAlgebra.LinearIndependent.{Algebra, Polynomial, Frobenius, MonoidHom}` with two-way characterizations, scalar-tower product equivalences, set-indexed `LinearIndepOn` counterparts, and sharpness counterexamples. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.Algebra.linearIndependent_of_linearIndependent_smul_of_mem_span`, `PaperLib.Algebra.linearIndependent_of_linearIndependent_smul_of_algebraMap_mem_span`, `PaperLib.Algebra.linearIndependent_smul_iff_of_basis`, `PaperLib.Algebra.linearIndependent_mul_iff_of_basis`, `PaperLib.Algebra.not_linearIndependent_quotientSpanX`
- `PaperLib.LinearIndependent.restrict_scalars_polynomial`, `PaperLib.LinearIndependent.X_smul_eq_zero_of_mem_span_polynomial`, `PaperLib.LinearIndependent.X_smul_eq_zero_of_mem_span_polynomial_iff`, `PaperLib.LinearIndependent.eq_zero_of_mem_span_of_eq_X_smul_polynomial`, `PaperLib.LinearIndependent.polynomial_iff`, `PaperLib.LinearIndependent.polynomial_iff'`, `PaperLib.LinearIndependent.X_pow_smul_iff`
- `PaperLib.LinearIndependent.of_pow_expChar_pow_add`, `PaperLib.LinearIndepOn.of_pow_expChar_pow`, `PaperLib.LinearIndependent.pow_expChar_pow_iff_of_isSeparable`, `PaperLib.LinearIndependent.pow_expChar_pow_iff_of_bijective_frobenius`, `PaperLib.LinearIndependent.linearIndependent_zmodTwo_one_X_and_sq`, `PaperLib.LinearIndependent.linearIndependent_expandTwoRange_one_X_and_not_sq`
- `PaperLib.MonoidHom.sum_smul_apply_eq_iff`, `PaperLib.MonoidHom.sum_smul_apply_eq_zero_iff`, `PaperLib.MonoidHom.finset_eq_iff_forall_sum_apply_eq`, `PaperLib.MonoidHom.add_eq_add_iff_of_two_ne_zero`, `PaperLib.MonoidHom.subset_singleton_one_of_forall_sum_apply_eq_card`, `PaperLib.MonoidHom.forall_sum_apply_eq_card_iff_subset_singleton_one`, `PaperLib.MonoidHom.eq_singleton_one_of_forall_sum_apply_eq_card`, `PaperLib.MonoidHom.one_ne_id_zmodTwo_and_add_self_eq`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Injective Reindexing, Block Concatenations, Retracted Coproducts, and Filtration-Adapted Bases

`PaperLib.LinearAlgebra.LinearIndependent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/Basic.lean) · 47 public theorems · 5 definitions · 938 lines

This module develops four foundational constructions on linearly independent families and vector spans extending `TauCeti.LinearAlgebra.LinearIndependent.{Basic,Fin,Coprod,Filtration}` under standard Lean axioms:

1. **Subset and global reindexing**: equality of iterated-image and composed-family spans (`PaperLib.Submodule.span_image_image`), two-way reindexing criteria over nontrivial semirings (`PaperLib.LinearIndepOn.comp_iff`, `PaperLib.LinearIndependent.comp_iff`), the subset coordinate isomorphism `PaperLib.LinearIndepOn.repr`, and the explicit `R`-linear coordinate transport `PaperLib.LinearIndepOn.imageOfInjOnReprEquiv` intertwining `PaperLib.LinearIndepOn.repr` along `Equiv.Set.imageOfInjOn`.
2. **Finite tuple block concatenations**: three-block span decompositions (`PaperLib.Submodule.span_range_fin_append_right`, `PaperLib.Submodule.span_range_fin_append_left`), the explicit two-block coordinate isomorphism `PaperLib.LinearIndependent.finAppendReprEquiv` onto `(Fin p → R) × (Fin q → R)` together with its `Module.finrank` and `Module.rank` formulas under `[StrongRankCondition R]`, three-block associativity (`PaperLib.LinearIndependent.fin_append_assoc`), the five-condition three-block independence criterion (`PaperLib.LinearIndependent.fin_append_three`), and tail block deletion (`PaperLib.LinearIndependent.fin_append_tail`).
3. **Coproduct splittings from linear sections and retractions**: kernel containment and span-section disjointness (`PaperLib.Submodule.span_range_le_ker`, `PaperLib.Submodule.disjoint_span_range_range_of_retraction`), exact coproduct kernel decomposition (`PaperLib.LinearMap.ker_coprod_finsuppLinearCombination`), two-way injectivity criteria for arbitrary and finite index types (`PaperLib.LinearMap.injective_coprod_finsuppLinearCombination_iff`, `PaperLib.LinearMap.injective_coprod_linearCombination_iff`), submodule complementarity when `Submodule.span R (Set.range X) = LinearMap.ker D` (`PaperLib.Submodule.isCompl_span_range_range_of_span_eq_ker`), and explicit `R`-linear coproduct-section isomorphisms (`PaperLib.LinearIndependent.coprodSectionEquiv`, `PaperLib.LinearIndependent.fintypeCoprodSectionEquiv`).
4. **Filtration-adapted independent generating subfamilies**: relative Zorn-inductive extension from an initial independent subset `s₀ ⊆ t` across a finite monotone index filtration (`PaperLib.LinearIndepOn.exists_inter_span_eq_of_subset`), together with finite-ambient `Set.ncard` and `Finset.card` dimension and filtration step-increment identities.

**Main definitions**

- `PaperLib.LinearIndepOn.imageOfInjOnReprEquiv`: explicit `R`-linear coordinate transport `(s →₀ R) ≃ₗ[R] (↥(f '' s) →₀ R)` induced by `Equiv.Set.imageOfInjOn`.
- `PaperLib.LinearIndepOn.repr`: canonical `R`-linear coordinate isomorphism `Submodule.span R (v '' s) ≃ₗ[R] (s →₀ R)` for `LinearIndepOn R v s`.
- `PaperLib.LinearIndependent.finAppendReprEquiv`: explicit block-coordinate isomorphism `Submodule.span R (Set.range (Fin.append x y)) ≃ₗ[R] (Fin p → R) × (Fin q → R)`.
- `PaperLib.LinearIndependent.coprodSectionEquiv`, `PaperLib.LinearIndependent.fintypeCoprodSectionEquiv`: explicit coproduct-section `R`-linear isomorphisms `((ι →₀ R) × B) ≃ₗ[R] E` and `((ι → R) × B) ≃ₗ[R] E`.

**Main results**

- `PaperLib.Submodule.span_image_image`, `PaperLib.LinearIndepOn.comp_iff`, `PaperLib.LinearIndependent.comp_iff`, `PaperLib.LinearIndepOn.imageOfInjOnReprEquiv_repr`, `PaperLib.LinearIndepOn.imageOfInjOnReprEquiv_symm_repr`: iterated-image span identity, two-way subset and global reindexing characterizations, and coordinate-transport intertwining along `Equiv.Set.imageOfInjOn`.
- `PaperLib.Submodule.span_range_fin_append_right`, `PaperLib.Submodule.span_range_fin_append_left`, `PaperLib.LinearIndependent.finrank_span_range_fin_append`, `PaperLib.LinearIndependent.rank_span_range_fin_append`, `PaperLib.LinearIndependent.fin_append_assoc`, `PaperLib.LinearIndependent.fin_append_three`, `PaperLib.LinearIndependent.fin_append_tail`: three-block `Fin.append` span laws, rank/finrank formulas, associativity, three-block characterization, and first-block deletion.
- `PaperLib.Submodule.span_range_le_ker`, `PaperLib.Submodule.disjoint_span_range_range_of_retraction`, `PaperLib.LinearMap.ker_coprod_finsuppLinearCombination`, `PaperLib.LinearMap.injective_coprod_finsuppLinearCombination_iff`, `PaperLib.LinearMap.injective_coprod_linearCombination_iff`, `PaperLib.Submodule.isCompl_span_range_range_of_span_eq_ker`, `PaperLib.Submodule.span_range_sup_range_eq_top_of_span_eq_ker`, `PaperLib.Submodule.span_range_inf_range_eq_bot_of_span_eq_ker`, `PaperLib.LinearIndependent.sub_section_mem_span_of_span_eq_ker`: coproduct kernel decomposition, two-way injectivity criteria, and complementary submodule splitting.
- `PaperLib.LinearIndepOn.exists_inter_span_eq_of_subset`, `PaperLib.LinearIndepOn.ncard_eq_finrank_span`, `PaperLib.LinearIndepOn.ncard_inter_eq_finrank_span`, `PaperLib.LinearIndepOn.ncard_inter_sdiff_add_finrank_span`, `PaperLib.LinearIndepOn.exists_finset_inter_span_eq_of_subset`, `PaperLib.LinearIndepOn.card_eq_finrank_span`, `PaperLib.LinearIndepOn.card_inter_eq_finrank_span`, `PaperLib.LinearIndepOn.card_inter_sdiff_add_finrank_span`: relative filtration-adapted basis extension and finite-index dimension and step-increment identities.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Contragredient Duality, Scalar Extension and Restriction, and Monoidal Functoriality

`PaperLib.LinearAlgebra.LinearIndependent.GeneralLinearGroup.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/GeneralLinearGroup/Functoriality.lean) · 53 public theorems · 10 definitions · 850 lines

This module establishes the variance, scalar-extension and scalar-restriction functoriality, and monoidal product and tensor-product homomorphisms of the coordinate-free general linear group `LinearMap.GeneralLinearGroup R M` of an $R$-module $M$, without imposing finite generation on the ambient modules:

1. **Contragredient and dual opposite representations**: over any commutative semiring $R$ and $R$-module $M$, we construct the contravariant dual opposite homomorphism `PaperLib.LinearMap.GeneralLinearGroup.dualOppositeHom` sending $g \mapsto \mathrm{op}(g^*)$ and the covariant contragredient homomorphism `PaperLib.LinearMap.GeneralLinearGroup.contragredient` sending $g \mapsto (g^{-1})^*$, prove canonical evaluation pairing invariance (`contragredient_apply_apply`) and bidual evaluation intertwining (`contragredient_contragredient_comp_eval`), upgrade both maps to group isomorphisms `contragredientEquiv` and `dualOppositeEquiv` when $M$ is reflexive (`[Module.IsReflexive R M]`) with conjugation formula `congrLinearEquiv_evalEquiv`, and verify compatibility with `SpecialLinearGroup.dualMap` over finitely generated free modules (`contragredient_toGeneralLinearGroup`).
2. **Scalar extension and restriction of scalars**: over any commutative semiring $R$, (not necessarily commutative) $R$-algebra $A$, and $R$-module $M$, we construct `PaperLib.LinearMap.GeneralLinearGroup.glBaseChangeHom R A M` via `Module.End.baseChangeHom`, establish scalar-tower coherence along $R \to A \to B$ (`congrLinearEquiv_cancelBaseChange_glBaseChangeHom`), prove purity injectivity when $x \mapsto 1 \otimes_R x$ is injective (`glBaseChangeHom_injective_of_mk_injective`) and deduce injectivity on free modules along injective algebra maps (`glBaseChangeHom_injective_of_free`), and show preservation of unipotence over rings (`IsUnipotent.glBaseChangeHom`). Conversely, for semirings $R$ and $S$ acting compatibly on $N$, we construct `PaperLib.LinearMap.GeneralLinearGroup.restrictScalarsHom R`, prove injectivity, tower composition (`restrictScalarsHom_comp`), and unipotence invariance (`isUnipotent_restrictScalarsHom_iff`).
3. **Direct-product and external tensor-product functoriality**: building on `LinearMap.GeneralLinearGroup.prodMap` and `LinearMap.GeneralLinearGroup.tensorProduct`, we package the binary product homomorphism `PaperLib.LinearMap.GeneralLinearGroup.prodMapHom`, the arbitrary indexed direct-product homomorphism `PaperLib.LinearMap.GeneralLinearGroup.piMapHom` (with choice-free signature injectivity `piMapHom_injective`), a concrete non-surjectivity witness `swapProdGL` on $\mathbb{Q} \times \mathbb{Q}$ (`swapProdGL_notMem_range_prodMapHom`, `not_surjective_prodMapHom_rat`), and the external tensor-product homomorphism `PaperLib.LinearMap.GeneralLinearGroup.tensorProductHom` together with braided symmetry conjugation (`congrLinearEquiv_comm_tensorProductHom`) and unipotence witnesses over $\mathbb{Z}$ and $\mathbb{Q}$.

**Main definitions**

- `PaperLib.LinearMap.GeneralLinearGroup.dualOppositeHom`, `PaperLib.LinearMap.GeneralLinearGroup.contragredient`: dual opposite and contragredient group homomorphisms into $\mathrm{GL}_R(M^*)^{\mathrm{op}}$ and $\mathrm{GL}_R(M^*)$.
- `PaperLib.LinearMap.GeneralLinearGroup.contragredientEquiv`, `PaperLib.LinearMap.GeneralLinearGroup.dualOppositeEquiv`: reflexive contragredient and dual opposite group isomorphisms.
- `PaperLib.LinearMap.GeneralLinearGroup.glBaseChangeHom`, `PaperLib.LinearMap.GeneralLinearGroup.restrictScalarsHom`: scalar extension and restriction of scalars group homomorphisms on $\mathrm{GL}$.
- `PaperLib.LinearMap.GeneralLinearGroup.prodMapHom`, `PaperLib.LinearMap.GeneralLinearGroup.piMapHom`, `PaperLib.LinearMap.GeneralLinearGroup.tensorProductHom`: binary product, indexed direct product, and external tensor-product group homomorphisms.
- `PaperLib.LinearMap.GeneralLinearGroup.swapProdGL`: coordinate-swap automorphism in $\mathrm{GL}_{\mathbb{Q}}(\mathbb{Q} \times \mathbb{Q})$.

**Main results**

- `PaperLib.LinearMap.GeneralLinearGroup.unop_dualOppositeHom_eq_contragredient_inv`, `PaperLib.LinearMap.GeneralLinearGroup.contragredient_apply_apply`, `PaperLib.LinearMap.GeneralLinearGroup.contragredient_inv_apply_inv_apply`, `PaperLib.LinearMap.GeneralLinearGroup.contragredient_contragredient_comp_eval`, `PaperLib.LinearMap.GeneralLinearGroup.contragredient_contragredient_inv_comp_eval`: canonical evaluation pairing invariance and bidual evaluation intertwining.
- `PaperLib.LinearMap.GeneralLinearGroup.congrLinearEquiv_evalEquiv`, `PaperLib.LinearMap.GeneralLinearGroup.IsUnipotent.contragredient`, `PaperLib.LinearMap.GeneralLinearGroup.contragredient_toGeneralLinearGroup`: reflexive bidual conjugation, unipotence preservation, and $\mathrm{SL}_R(M)$ transpose compatibility.
- `PaperLib.LinearMap.GeneralLinearGroup.congrLinearEquiv_cancelBaseChange_glBaseChangeHom`, `PaperLib.LinearMap.GeneralLinearGroup.glBaseChangeHom_injective_of_mk_injective`, `PaperLib.LinearMap.GeneralLinearGroup.glBaseChangeHom_injective_of_free`, `PaperLib.LinearMap.GeneralLinearGroup.IsUnipotent.glBaseChangeHom`, `PaperLib.LinearMap.GeneralLinearGroup.restrictScalarsHom_injective`, `PaperLib.LinearMap.GeneralLinearGroup.restrictScalarsHom_comp`, `PaperLib.LinearMap.GeneralLinearGroup.isUnipotent_restrictScalarsHom_iff`: base-change tower coherence, purity injectivity, faithfulness, and unipotence permanence.
- `PaperLib.LinearMap.GeneralLinearGroup.prodMapHom_injective`, `PaperLib.LinearMap.GeneralLinearGroup.piMapHom_injective`, `PaperLib.LinearMap.GeneralLinearGroup.swapProdGL_notMem_range_prodMapHom`, `PaperLib.LinearMap.GeneralLinearGroup.not_surjective_prodMapHom_rat`, `PaperLib.LinearMap.GeneralLinearGroup.congrLinearEquiv_comm_tensorProductHom`, `PaperLib.LinearMap.GeneralLinearGroup.not_isUnipotent_swapProdGL`, `PaperLib.LinearMap.GeneralLinearGroup.exists_ne_one_isUnipotent_glBaseChangeHom_int_rat`: product faithfulness, non-surjectivity and non-unipotence witnesses on $\mathbb{Q} \times \mathbb{Q}$, braided tensor symmetry compatibility, and integral-to-rational unipotent shear extension.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### General Position in Coordinate Spaces and Field-Tower Extraction Estimates

`PaperLib.LinearAlgebra.LinearIndependent.GeneralPosition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/GeneralPosition.lean) · 68 public theorems · 5 definitions · 905 lines

This module develops structural characterizations, permanence equivalences, subspace and hyperplane intersection bounds, explicit basis and moment-curve constructions, and strictly monotone field-tower extraction estimates on top of `TauCeti.InGeneralPosition` and `TauCeti.LinearAlgebra.LinearIndependent.Extraction`.

**Main declarations**

- `TauCeti.inGeneralPosition_def`, `TauCeti.inGeneralPosition_zero`, `TauCeti.inGeneralPosition_of_card_lt`, `TauCeti.inGeneralPosition_one_iff`, `TauCeti.inGeneralPosition_one_iff_apply`, `TauCeti.inGeneralPosition_two_iff_det_ne_zero`: unfolding characterization, vacuous cardinality regimes, and low-dimensional criteria.
- `TauCeti.InGeneralPosition.comp_equiv_iff`, `TauCeti.InGeneralPosition.comp_linearEquiv`, `TauCeti.InGeneralPosition.smul_iff`, `TauCeti.InGeneralPosition.map_iff`, `TauCeti.InGeneralPosition.comp_matrix_iff`, `TauCeti.InGeneralPosition.mulVec_iff`: exact permanence equivalences under reindexing, linear automorphisms, rescaling, scalar extensions, and nonsingular matrix actions.
- `TauCeti.inGeneralPosition_iff_forall_finset_card_eq`, `TauCeti.InGeneralPosition.linearIndependent_of_subset_card_eq`, `TauCeti.InGeneralPosition.linearIndependent_of_card_le`, `TauCeti.inGeneralPosition_iff_forall_finset_card_le`: finset characterizations and linear independence of subfamilies of size at most `n`.
- `TauCeti.InGeneralPosition.span_eq_top`, `TauCeti.InGeneralPosition.basisOfCardEq`, `TauCeti.InGeneralPosition.basisOfInjective`, `TauCeti.InGeneralPosition.forall_dotProduct_eq_zero_iff`, `TauCeti.InGeneralPosition.not_forall_mem_of_ne_top`, `TauCeti.InGeneralPosition.card_lt_of_forall_mem`, `TauCeti.InGeneralPosition.card_le_finrank_of_forall_mem`: spanning and basis promotion for `n`-element subfamilies, triviality of common orthogonal complements, and proper-subspace / hyperplane intersection bounds.
- `TauCeti.basisOneOptionPiSingleNe`, `TauCeti.vandermondeVec`, `TauCeti.inGeneralPosition_vandermondeVec`, `TauCeti.inGeneralPosition_vandermondeVec_iff`, `TauCeti.inGeneralPosition_vandermondeVec_iff_of_card_le`, `TauCeti.inGeneralPosition_vandermondeVec_iff_of_infinite`, `TauCeti.inGeneralPosition_vandermondeVec_two_iff`: coordinate-plus-sum basis and general position along the Vandermonde moment curve.
- `LinearIndependent.div_ceil_card_le_finrank`, `TauCeti.exists_strictMono_linearIndependent_comp_of_le`, `TauCeti.exists_strictMono_linearIndependent_comp_of_lt_finrank_span`, `TauCeti.exists_strictMono_linearIndependent_comp_finrank_mul`, `Fin.nsmul_sum_le_sum_of_monotone`, `TauCeti.exists_strictMono_linearIndependent_comp_finrank_mul_nsmul_sum_le`, `TauCeti.exists_strictMono_linearIndependent_comp_finrank_mul_sum_le_div`, `TauCeti.exists_strictMono_linearIndependent_comp_finrank_mul_prod_and_sum_le`: ceiling-division span bound, strictly monotone prefix-bounded extraction, and additive/joint multiplicative-and-additive field-tower extraction estimates.
- `TauCeti.exists_inGeneralPosition_fin_two_rat`, `TauCeti.exists_not_inGeneralPosition_fin_two_rat`, `TauCeti.exists_inGeneralPosition_fin_three_rat`, `TauCeti.exists_not_inGeneralPosition_fin_three_rat`: concrete non-vacuity and non-tautology witnesses in `Fin 2 → ℚ` and `Fin 3 → ℚ`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Matoušek 2010](https://doi.org/10.1090/stml/053), *Thirty-three Miniatures: Mathematical and Algorithmic Applications of Linear Algebra*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Vector Matroid Rank, Orthogonal Dual Rank Identity, Minor Permanence, and Ingleton's Inequality

`PaperLib.LinearAlgebra.LinearIndependent.GrassmannSteinitzMatroid.RepresentableMatroidIngleton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/GrassmannSteinitzMatroid/RepresentableMatroidIngleton.lean) · 34 public theorems · 3 definitions · 1,039 lines

This module develops four interconnected foundational results linking finite-dimensional linear algebra, Grassmann–Steinitz exchange, representable matroid minors and duality, and Ingleton's four-subspace inequality. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.LinearAlgebra.LinearIndependent.vectorMatroidRank`: finite-subset dimension rank function `Module.finrank K ↥(Submodule.span K (v '' (S : Set α)))`.
- `PaperLib.LinearAlgebra.LinearIndependent.subspaceCoordRank`: coordinate projection rank `Module.finrank K ↥(Submodule.map (LinearMap.funLeft K K (Subtype.val : S → ι)) W)`.

**Main results**

- `PaperLib.LinearAlgebra.LinearIndependent.vectorMatroidRank_eq_card_iff_linearIndepOn`, `PaperLib.LinearAlgebra.LinearIndependent.vectorMatroidRank_submodular`, `PaperLib.LinearAlgebra.LinearIndependent.steinitz_basis_exchange`: independence characterization, submodularity, and Grassmann–Steinitz basis exchange.
- `PaperLib.LinearAlgebra.LinearIndependent.vectorMatroidRank_delete_eq`, `PaperLib.LinearAlgebra.LinearIndependent.vectorMatroidRank_contract_add`, `PaperLib.LinearAlgebra.LinearIndependent.vectorMatroid_contract_rk_eq`, `PaperLib.LinearAlgebra.LinearIndependent.vectorMatroid_minor_isRepresentableOver`: deletion and quotient-projection contraction rank laws and minor permanence.
- `PaperLib.LinearAlgebra.LinearIndependent.dotOrthogonal_rowSpan_eq_ker`, `PaperLib.LinearAlgebra.LinearIndependent.subspaceCoordRank_rowSpan_eq_vectorMatroidRank`, `PaperLib.LinearAlgebra.LinearIndependent.orthogonalComplement_dualMatroidRank`, `PaperLib.LinearAlgebra.LinearIndependent.vectorMatroid_ker_eq_dual_rowSpan`: orthogonal complement duality for coordinate projections and matrix-kernel vector matroids.
- `PaperLib.LinearAlgebra.LinearIndependent.ingletonInequality_fourSubspaces`, `PaperLib.LinearAlgebra.LinearIndependent.ingletonInequality_vectorMatroidRank`, `PaperLib.LinearAlgebra.LinearIndependent.ingletonInequality_isRepresentableOver_matroid`, `PaperLib.LinearAlgebra.LinearIndependent.vamosMatroid_violates_ingleton`, `PaperLib.LinearAlgebra.LinearIndependent.not_satisfiesIngleton_vamosMatroid`, `PaperLib.LinearAlgebra.LinearIndependent.not_isRepresentableOver_vamosMatroid_anyDivisionRing`: Ingleton's inequality over division rings and universal non-representability of `V₈`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Range and Maximal Composition of Partial Linear Maps

`PaperLib.LinearAlgebra.LinearIndependent.LinearPMap.Comp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/LinearPMap/Comp.lean) · 38 public theorems · 3 definitions · 501 lines

This module develops the range submodule, constructive maximal partial composition, and identity partial endomorphism for partially defined (semi)linear maps (`LinearPMap`).

**Main definitions**

- `PaperLib.LinearPMap.range`: the range submodule `LinearMap.range f.toFun` of `f : E →ₛₗ.[σ] F` for surjective `σ`.
- `PaperLib.LinearPMap.pcomp`: constructive maximal partial composition `pcomp g f : E →ₛₗ.[ρ] G` on `Submodule.map f.domain.subtype (g.domain.comap f.toFun)`.
- `PaperLib.LinearPMap.id`: the identity partial endomorphism `(LinearMap.id : E →ₗ[R] E).toPMap ⊤`.

**Main results**

- `PaperLib.LinearPMap.mem_range`, `PaperLib.LinearPMap.range_mono`, `PaperLib.LinearPMap.toPMap_range`, `PaperLib.LinearPMap.graph_map_snd_eq_range'`, `PaperLib.LinearPMap.inverse_domain_eq_range`, `PaperLib.LinearPMap.inverse_range_eq_domain`: membership, monotonicity, restriction, graph projection, and inverse laws for `range`.
- `PaperLib.LinearPMap.mem_pcomp_domain`, `PaperLib.LinearPMap.pcomp_apply`, `PaperLib.LinearPMap.pcomp_apply_mk`, `PaperLib.LinearPMap.pcomp_eq_comp`, `PaperLib.LinearPMap.pcomp_assoc`: domain, evaluation, compatibility, and associativity laws for maximal partial composition.
- `PaperLib.LinearPMap.id_domain`, `PaperLib.LinearPMap.id_apply`, `PaperLib.LinearPMap.id_graph`, `PaperLib.LinearPMap.id_ker`, `PaperLib.LinearPMap.id_range`, `PaperLib.LinearPMap.id_pcomp`, `PaperLib.LinearPMap.pcomp_id`: properties and identity laws of `PaperLib.LinearPMap.id`.
- `PaperLib.LinearPMap.pcomp_zero`, `PaperLib.LinearPMap.zero_pcomp`, `PaperLib.LinearPMap.pcomp_bot`, `PaperLib.LinearPMap.bot_pcomp`, `PaperLib.LinearPMap.pcomp_mono`, `PaperLib.LinearPMap.mem_ker_pcomp`, `PaperLib.LinearPMap.ker_le_ker_pcomp`, `PaperLib.LinearPMap.mem_graph_pcomp`: boundary, order, kernel, and graph laws for maximal partial composition.
- `PaperLib.LinearPMap.exists_pcomp_domain_lt_and_zero_pcomp_ne`: non-vacuity witness on `ℤ × ℤ` over `ℤ` exhibiting strict domain shrinkage `⊥ < (pcomp g f).domain < f.domain` and failure of left annihilation `pcomp (0 : (ℤ × ℤ) →ₗ.[ℤ] (ℤ × ℤ)) f ≠ 0`.

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Lattice of Invariant Submodules and Algebraic Properties of Restrictions

`PaperLib.LinearAlgebra.LinearIndependent.LinearPMap.Invariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/LinearPMap/Invariant.lean) · 28 public theorems · 0 definitions · 413 lines

For a partially defined linear endomorphism `A : E →ₗ.[R] E`, `TauCeti` defines invariance of a submodule `U` (`A.IsInvariant U`, meaning `A (dom A ∩ U) ⊆ U`) and the restriction `A.restrict hUV : U →ₛₗ.[σ] V`. Unlike the everywhere-defined case (`Module.End.invtSubmodule`), invariant submodules of a partial linear map are closed under arbitrary infima (`⊥`, `⊤`, `⊓`, `sInf`, `⨅`), negation, scalar multiplication, domain restriction, and scalar shifts, whereas binary suprema `U ⊔ V` require a domain-splitting hypothesis `A.domain ⊓ (U ⊔ V) ≤ (A.domain ⊓ U) ⊔ (A.domain ⊓ V)` (satisfied automatically by modularity whenever `U ≤ A.domain` or `V ≤ A.domain`).

**Main results**

- `PaperLib.LinearPMap.isInvariant_bot`, `PaperLib.LinearPMap.isInvariant_top`, `PaperLib.LinearPMap.isInvariant_ker`, `PaperLib.LinearPMap.isInvariant_domain_iff`: invariance of `⊥`, `⊤`, `A.ker`, and characterization of invariance of `A.domain`.
- `PaperLib.LinearPMap.IsInvariant.inf`, `PaperLib.LinearPMap.isInvariant_sInf`, `PaperLib.LinearPMap.isInvariant_iInf`: closure of `LinearPMap.IsInvariant` under binary and arbitrary infima.
- `PaperLib.LinearPMap.IsInvariant.sup_of_inf_le`, `PaperLib.LinearPMap.IsInvariant.sup_of_le_domain_left`, `PaperLib.LinearPMap.IsInvariant.sup_of_le_domain_right`: closure under binary suprema when the domain splits across `U ⊔ V`, and modularity corollaries when one summand lies in `A.domain`.
- `PaperLib.LinearPMap.isInvariant_neg_iff`, `PaperLib.LinearPMap.IsInvariant.smul`, `PaperLib.LinearPMap.IsInvariant.mono_op`, `PaperLib.LinearPMap.IsInvariant.domRestrict`, `PaperLib.LinearPMap.isInvariant_subScalar_iff`: invariance under operator operations and scalar shifts.
- `PaperLib.LinearPMap.exists_isInvariant_not_sup`: counterexample on `Fin 3 → ℤ` with `A.IsInvariant U`, `A.IsInvariant V`, and `¬ A.IsInvariant (U ⊔ V)`.
- `PaperLib.LinearPMap.restrict_domainPow`, `PaperLib.LinearPMap.mem_restrict_domainPow`: iterated domains of the restriction to an invariant submodule.
- `PaperLib.LinearPMap.neg_apply_mem_of_apply_mem`, `PaperLib.LinearPMap.restrict_neg`, `PaperLib.LinearPMap.restrict_neg_of_apply_mem`, `PaperLib.LinearPMap.smul_apply_mem_of_apply_mem`, `PaperLib.LinearPMap.restrict_smul`, `PaperLib.LinearPMap.restrict_smul_of_mem`, `PaperLib.LinearPMap.ker_restrict`, `PaperLib.LinearPMap.restrict_mono`, `PaperLib.LinearPMap.restrict_subScalar`, `PaperLib.LinearPMap.restrict_subScalar'`: submodule-pair closure and algebraic and order laws of `LinearPMap.restrict`.

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*


### Transport and Conjugation of Partial Linear Maps Along Linear Equivalences

`PaperLib.LinearAlgebra.LinearIndependent.LinearPMap.LinearEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/LinearPMap/LinearEquiv.lean) · 41 public theorems · 3 definitions · 525 lines

This module defines the pushforward transport `PaperLib.LinearPMap.congr e₁ e₂ A` of a semilinear partial map `A : E →ₛₗ.[σ] F` along linear equivalences `e₁ : E ≃ₗ[R] E'` and `e₂ : F ≃ₗ[S] F'`, together with the similarity conjugation `PaperLib.LinearPMap.conj e A := congr e e A` of a partial endomorphism `A : E →ₗ.[R] E`, and establishes their algebraic, order-theoretic, and spectral invariants. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearPMap.congr`: pushforward of a semilinear partial map `A : E →ₛₗ.[σ] F` along `e₁ : E ≃ₗ[R] E'` and `e₂ : F ≃ₗ[S] F'`, with domain `A.domain.comap e₁.symm.toLinearMap` and action `x' ↦ e₂ (A (e₁.symm x'))`.
- `PaperLib.LinearPMap.congrOrderIso`: bundled order isomorphism `(E →ₛₗ.[σ] F) ≃o (E' →ₛₗ.[σ] F')` induced by `congr e₁ e₂`.
- `PaperLib.LinearPMap.conj`: similarity conjugation `congr e e A` of a partial linear endomorphism along `e : E ≃ₗ[R] E'`.

**Main results**

- `PaperLib.LinearPMap.congr_domain_eq_map`, `PaperLib.LinearPMap.congr_apply_map`, `PaperLib.LinearPMap.congr_refl`, `PaperLib.LinearPMap.congr_trans`, `PaperLib.LinearPMap.congr_symm_congr`, `PaperLib.LinearPMap.congr_le_congr_iff`, `PaperLib.LinearPMap.congrOrderIso_refl`, `PaperLib.LinearPMap.congrOrderIso_trans`: domain, intertwining evaluation, functoriality, and order-isomorphism laws for transport.
- `PaperLib.LinearPMap.congr_graph`, `PaperLib.LinearPMap.ker_congr`, `PaperLib.LinearPMap.range_congr`, `PaperLib.LinearPMap.inverse_congr`, `PaperLib.LinearPMap.toPMap_congr`, `PaperLib.LinearPMap.conj_domainPow`, `PaperLib.LinearPMap.conj_subScalar`: transport of graphs, kernels, ranges, partial inverses, submodule restrictions, iterated domains, and scalar shifts.
- `PaperLib.LinearPMap.exists_conj_prodComm_domain_ne_and_eq`: non-vacuity witness on `ℤ × ℤ` for domain movement and inverse conjugation under `LinearEquiv.prodComm ℤ ℤ ℤ`.

**Sources**: [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Iterates and Smooth Core of a Partial Linear Endomorphism

`PaperLib.LinearAlgebra.LinearIndependent.LinearPMap.Pow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/LinearPMap/Pow.lean) · 40 public theorems · 3 definitions · 541 lines

For a partially defined linear endomorphism `A : E →ₗ.[R] E`, `TauCeti` constructs the decreasing sequence of iterated domains `A.domainPow n` (`D(A^n)`). This module constructs the corresponding partial linear iterates `PaperLib.LinearPMap.iter A n` (`A^n`) with exact domain `A.domainPow n`, relates them directly to `PaperLib.LinearPMap.id` and maximal partial composition `PaperLib.LinearPMap.pcomp`, establishes the additive and multiplicative laws for iterated domains and partial iterates, and defines the smooth core `PaperLib.LinearPMap.smoothCore A` (`D^\infty(A) = \bigcap_{n \ge 0} D(A^n)`).

**Main definitions**

- `PaperLib.LinearPMap.iter`: the `n`-th partial iterate `iter A n : E →ₗ.[R] E` with domain `A.domainPow n`.
- `PaperLib.LinearPMap.smoothCore`: the smooth core `⨅ n : ℕ, A.domainPow n` of `A`.
- `PaperLib.LinearPMap.smoothCoreEnd`: the canonical everywhere-defined linear endomorphism induced by `A` on `smoothCore A`.

**Main results**

- `PaperLib.LinearPMap.toPMap_top_domainPow`, `PaperLib.LinearPMap.domainPow_zero_op`, `PaperLib.LinearPMap.domainPow_bot_succ`, `PaperLib.LinearPMap.domainPow_neg`, `PaperLib.LinearPMap.domainPow_mono`: behavior of iterated domains under global maps, zero, bottom, negation, and graph inclusion.
- `PaperLib.LinearPMap.iter_zero_eq_id`, `PaperLib.LinearPMap.iter_succ_eq_pcomp`, `PaperLib.LinearPMap.iter_succ_eq_pcomp'`, `PaperLib.LinearPMap.mem_domainPow_add`, `PaperLib.LinearPMap.iter_add_apply`, `PaperLib.LinearPMap.iter_add_eq_pcomp`, `PaperLib.LinearPMap.domainPow_mul`, `PaperLib.LinearPMap.iter_mul`, `PaperLib.LinearPMap.iter_mono`, `PaperLib.LinearPMap.toPMap_top_iter`: addition, maximal-composition, multiplication, monotonicity, and global-map compatibility laws for partial iterates.
- `PaperLib.LinearPMap.isInvariant_smoothCore`, `PaperLib.LinearPMap.le_smoothCore_of_isInvariant`, `PaperLib.LinearPMap.IsInvariant.le_smoothCore_iff`, `PaperLib.LinearPMap.coe_smoothCoreEnd_pow_apply`: invariance and maximality of the smooth core and compatibility of powers of `smoothCoreEnd A` with `iter A`.
- `PaperLib.LinearPMap.exists_domainPow_strict_chain`, `PaperLib.LinearPMap.exists_smoothCore_nontrivial`: nontrivial witnesses on `ℤ × ℤ`.

**Sources**: [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Hille & Phillips 1996](https://doi.org/10.1090/coll/031), *Functional Analysis and Semi-groups*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*


### Algebraic Perturbations, Scalar Shifts, and Scalar Restriction of Partial Linear Maps

`PaperLib.LinearAlgebra.LinearIndependent.LinearPMap.Shift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/LinearPMap/Shift.lean) · 24 public theorems · 0 definitions · 430 lines

This module develops the algebraic calculus of domain-preserving perturbations `LinearPMap.perturb`, scalar shifts `LinearPMap.subScalar` and their domain-bundled counterparts `LinearPMap.smulSub`, and scalar restriction `LinearPMap.restrictScalars` for partially defined linear maps. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.LinearPMap.perturb_zero`, `PaperLib.LinearPMap.vadd_eq_perturb`, `PaperLib.LinearPMap.perturb_perturb`, `PaperLib.LinearPMap.perturb_right_injective`, `PaperLib.LinearPMap.mem_graph_perturb`: additive action laws, injectivity in the perturbation argument, and graph characterization of `LinearPMap.perturb`.
- `PaperLib.LinearPMap.subScalar_eq_perturb`, `PaperLib.LinearPMap.mem_ker_subScalar`, `PaperLib.LinearPMap.map_ker_smulSub`, `PaperLib.LinearPMap.smulSub_injective_iff_ker_subScalar_eq_bot`, `PaperLib.LinearPMap.range_smulSub_eq_range_subScalar`, `PaperLib.LinearPMap.mem_graph_subScalar`, `PaperLib.LinearPMap.subScalar_mono`, `PaperLib.LinearPMap.subScalar_le_subScalar_iff`, `PaperLib.LinearPMap.domainPow_subScalar`: spectral kernel, range, and graph bridges between `subScalar` and `smulSub`, order monotonicity, and invariance of iterated domains under scalar shifts.
- `PaperLib.LinearPMap.restrictScalars_self`, `PaperLib.LinearPMap.restrictScalars_trans`, `PaperLib.LinearPMap.restrictScalars_zero`, `PaperLib.LinearPMap.restrictScalars_bot`, `PaperLib.LinearPMap.restrictScalars_le_iff`, `PaperLib.LinearPMap.ker_restrictScalars`, `PaperLib.LinearPMap.domainPow_restrictScalars`, `PaperLib.LinearPMap.inverse_restrictScalars`: functoriality and preservation of order, kernels, iterated domains, and partial inverses under `restrictScalars`.
- `PaperLib.LinearPMap.exists_nontrivial_mem_ker_subScalar`, `PaperLib.LinearPMap.exists_nontrivial_inverse_restrictScalars_rat_int`: non-vacuity witnesses on `ℤ × ℤ` and `ℚ × ℚ` for eigenspace kernels of `subScalar` and partial inversion under `restrictScalars`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Schmüdgen 2012](https://doi.org/10.1007/978-94-007-4753-1), *Unbounded Self-adjoint Operators on Hilbert Space*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Free Additive Cones, Weight Dominance Partial Orders, and List Combination Rigidity

`PaperLib.LinearAlgebra.LinearIndependent.NatSpan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/NatSpan.lean) · 62 public theorems · 3 definitions · 954 lines

This module extends `TauCeti.LinearAlgebra.LinearIndependent.NatSpan` and `TauCeti.LinearAlgebra.LinearIndependent.NonnegCombination` with the height calculus and simple generator recovery in free `ℕ`-cones, pointedness and the weight dominance partial order with order-interval and convolution-fiber finiteness and nonemptiness criteria, characteristic-zero list-combination rigidity up to multiset permutation, and scalar restriction of linear independence from `ℤ` to `ℕ`.

**Main definitions**

- `PaperLib.LinearIndependent.NatSpanLe`: the translation-invariant weight cone dominance relation `NatSpanLe hv μ lam` defined by `lam - μ ∈ Submodule.span ℕ (Set.range v)`.
- `PaperLib.LinearIndependent.natSpanPartialOrder`: `PartialOrder M` induced by `NatSpanLe hv`.

**Main results**

- `PaperLib.LinearIndependent.natSpanHeight_def`, `PaperLib.LinearIndependent.natSpanHeight_nsmul`, `PaperLib.LinearIndependent.natSpanHeight_pos_iff`, `PaperLib.LinearIndependent.natSpanHeight_ne_zero_iff`, `PaperLib.LinearIndependent.one_le_natSpanHeight_iff`: unfolding, `ℕ`-homogeneity, and strict positivity criteria for `LinearIndependent.natSpanHeight`.
- `PaperLib.LinearIndependent.repr_apply_le_natSpanHeight`, `PaperLib.LinearIndependent.one_le_natSpanHeight_of_repr_apply_ne_zero`, `PaperLib.LinearIndependent.card_support_repr_le_natSpanHeight`: coordinate and support-cardinality bounds against `LinearIndependent.natSpanHeight`.
- `PaperLib.LinearIndependent.natSpanHeight_eq_one_iff`, `PaperLib.LinearIndependent.existsUnique_eq_of_natSpanHeight_eq_one`, `PaperLib.LinearIndependent.natSpanHeight_eq_one_iff_existsUnique`, `PaperLib.LinearIndependent.bijective_generator_natSpanHeight_one`: recovery of the simple generators `v i` as the unique elements of height `1` in `Submodule.span ℕ (Set.range v)`.
- `PaperLib.List.sum_map_mem_span_nat`, `PaperLib.Finset.sum_mem_span_nat`, `PaperLib.LinearIndependent.repr_sum_map_list`, `PaperLib.LinearIndependent.natSpanHeight_sum_map_list`, `PaperLib.LinearIndependent.natSpanHeight_sum_finset`, `PaperLib.LinearIndependent.natSpanHeight_sum_fin`, `PaperLib.LinearIndependent.exists_list_sum_map_eq_of_natSpanHeight`, `PaperLib.LinearIndependent.finite_natSpanHeight_eq`, `PaperLib.LinearIndependent.finite_natSpanHeight_lt`: list-word and finite-sequence realizations of cone elements, exact sequence-length height formulas, and finiteness of exact-height slices and strict height sublevel sets for finite index types.
- `PaperLib.Submodule.mem_span_nat_range_neg_iff`, `PaperLib.Submodule.coe_span_nat_range_neg`, `PaperLib.LinearIndependent.inf_neg_natSpan_eq_bot`, `PaperLib.LinearIndependent.disjoint_natSpan_neg`: negation duality `C(-v) = -C(v)` and pointedness of `Submodule.span ℕ (Set.range v)` expressed as lattice disjointness from `Submodule.span ℕ (Set.range (-v))`.
- `PaperLib.LinearIndependent.natSpanLe_def`, `PaperLib.LinearIndependent.natSpanLe_iff`, `PaperLib.LinearIndependent.natSpanLe_refl`, `PaperLib.LinearIndependent.NatSpanLe.trans`, `PaperLib.LinearIndependent.NatSpanLe.antisymm`, `PaperLib.LinearIndependent.natSpanPartialOrder_le_def`, `PaperLib.LinearIndependent.natSpanLe_add_right_iff`, `PaperLib.LinearIndependent.natSpanLe_add_left_iff`, `PaperLib.LinearIndependent.natSpanLe_neg_iff`, `PaperLib.LinearIndependent.zero_natSpanLe_iff`, `PaperLib.LinearIndependent.natSpanLe_zero_iff`, `PaperLib.LinearIndependent.natSpanLe_sub_generator`, `PaperLib.LinearIndependent.natSpanLe_add_generator`: basic laws for `NatSpanLe` and `natSpanPartialOrder`.
- `PaperLib.LinearIndependent.natSpanHeight_sub_trans`, `PaperLib.LinearIndependent.lt_natSpanHeight_sub_of_ne`, `PaperLib.LinearIndependent.finite_pairs_natSpanLe`, `PaperLib.Submodule.nonempty_pairs_sub_mem_natSpan_iff`, `PaperLib.LinearIndependent.nonempty_pairs_natSpanLe_iff`, `PaperLib.LinearIndependent.nonempty_pairs_natSpanLe_iff_natSpanLe`, `PaperLib.LinearIndependent.finite_natSpanLe_interval`, `PaperLib.LinearIndependent.finite_natSpanLe_natSpanHeight_le`: height additivity along dominance chains, finiteness and exact nonemptiness criteria for translated negative-cone convolution fibers, unconditional finiteness of order intervals for arbitrary index types `ι`, and bounded-height lower-set finiteness for finite `ι`.
- `PaperLib.LinearIndependent.to_nat`, `PaperLib.LinearIndependent.sum_map_eq_zero_iff`, `PaperLib.LinearIndependent.sum_map_eq_nsmul_iff`, `PaperLib.LinearIndependent.sum_map_eq_natCast_smul_iff`, `PaperLib.LinearIndependent.sum_map_eq_iff`, `PaperLib.LinearIndependent.sum_map_eq_sum_map_iff_perm`, `PaperLib.LinearIndependent.inf_closure_range_neg_eq_bot`, `PaperLib.LinearIndependent.disjoint_closure_range_neg`, `PaperLib.LinearIndependent.neg_notMem_closure_range`, `PaperLib.LinearIndependent.nsmul_notMem_addSubmonoidClosure_range_neg`: `ℤ` → `ℕ` restriction of linear independence, characteristic-zero list-sum and multiset-permutation rigidity (with scoped `@[simp]` lemmas over `ℕ` and `ℤ`), and trivial intersection of positive and negative additive submonoid closures.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Linearly Independent Real Families in Open Intervals

`PaperLib.LinearAlgebra.LinearIndependent.RealInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearIndependent/RealInterval.lean) · 16 public theorems · 0 definitions · 370 lines

This module constructs `K`-linearly independent families in `ℝ` over any countable semiring or division ring `K` acting on `ℝ` (in particular `K = ℚ`) with entries prescribed in arbitrary nonempty open intervals `Set.Ioo (l i) (u i)`, via the continuum-cardinality gap between `Set.Ioo a b` and countable `K`-spans. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Real.exists_mem_Ioo_not_mem_of_countable`: every nonempty open interval `Set.Ioo a b` contains a real number avoiding any countable set `s : Set ℝ`.
- `Real.exists_mem_Ioo_not_mem_span`, `Real.exists_mem_Ioo_not_mem_span_of_countable`: every nonempty open interval `Set.Ioo a b` contains a real number outside the `K`-span of any countably indexed family or countable subset, for any countable semiring `K` acting on `ℝ`.
- `Real.exists_linearIndependent_snoc_mem_Ioo`: one-step `Fin.snoc` extension of a `K`-linearly independent finite tuple inside `Set.Ioo a b` over a countable division ring `K`.
- `Real.exists_linearIndependent_mem_Ioo_fin`, `Real.exists_linearIndependent_mem_Ioo`: existence of `K`-linearly independent families on `Fin n` and on any countable index type `ι` with `v i ∈ Set.Ioo (l i) (u i)` whenever `l i < u i`.
- `Real.exists_strictMono_linearIndependent_mem_Ioo`, `Real.exists_strictMono_linearIndependent_nat_mem_Ioo`: existence of strictly increasing `K`-linearly independent `Fin n`-tuples and `ℕ`-sequences inside any nonempty open interval `Set.Ioo a b`.
- `Real.linearIndependent_rat_one_pair_of_notMem_range`, `Real.exists_mem_Ioo_linearIndependent_rat_one_pair`, `Real.exists_strictMono_linearIndependent_rat_mem_Ioo_three`, `Real.not_linearIndependent_rat_pair_mem_Ioo`, `Real.not_exists_mem_Ioo_not_mem_span_real`, `Real.not_exists_linearIndependent_real_pair_mem_Ioo`, `Real.not_linearIndependent_int_snoc_two_one`, `Real.not_exists_mem_Ioo_not_mem_span_id`: concrete positive and hypothesis-sharpness examples over `ℚ`, `ℝ`, and `ℤ`.

**Sources**: [Kuczma 2009](https://doi.org/10.1007/978-3-7643-8749-5), *An Introduction to the Theory of Functional Equations and Inequalities*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


