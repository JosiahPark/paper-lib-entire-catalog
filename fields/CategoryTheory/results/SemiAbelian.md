# Semi Abelian

Area `PaperLib.CategoryTheory.SemiAbelian` of DeepMind's PaperLib: 8 modules, 279 public theorems, 89 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicallyCoherent` | 21 | Algebraically Coherent Categories and Jointly Strongly Epimorphic Pairs |
| `BirkhoffCentral` | 36 | Birkhoff Subcategories and Janelidze--Kelly Categorical Galois Theory of Central Extensions |
| `HuqCommutator` | 80 | Huq Cooperation, the Huq Commutator, Normal Closure, and Iterated Commutators |
| `HuqDistributivity` | 22 | Distributivity of the Huq Commutator over Binary Joins |
| `InternalGroupoid` | 19 | Internal Reflexive Graphs and Internal Groupoids in Mal'tsev Categories |
| `SmithCommutator` | 54 | Smith--Pedicchio Commutators and Centralizing Double Equivalence Relations |
| `SmithIsHuq` | 36 | The Smith is Huq Condition in Semi-Abelian and Algebraically Coherent Categories |
| `ThreeSubobjects` | 11 | The Three Subobjects Lemma in Algebraically Coherent Semi-Abelian Categories |

### Algebraically Coherent Categories and Jointly Strongly Epimorphic Pairs

`PaperLib.CategoryTheory.SemiAbelian.AlgebraicallyCoherent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/SemiAbelian/AlgebraicallyCoherent.lean) · 21 public theorems · 13 definitions · 1,236 lines

This module develops jointly strongly epimorphic pairs of morphisms, finite limits and binary coproducts in categories of points `PtCat B`, coequalizers and pushouts in semi-abelian categories, and Cigoli--Gray--Van der Linden algebraically coherent categories, together with their key coproduct preservation theorem along `B ⟶ 0` and nontrivial positive (`GrpCat`, `ModuleCat R`, abelian categories) and negative (`MonCat`) witnesses.

**Main declarations**

- `CategoryTheory.IsJointlyStronglyEpi`, `CategoryTheory.isJointlyStronglyEpi_iff`, `CategoryTheory.IsJointlyStronglyEpi.symm`, `CategoryTheory.IsJointlyStronglyEpi.of_iso_target`, `CategoryTheory.isJointlyStronglyEpi_coprod_inl_inr`, `CategoryTheory.isJointlyStronglyEpi_iff_strongEpi_coprod_desc`, `CategoryTheory.IsJointlyStronglyEpi.hom_ext`: jointly strongly epimorphic pairs.
- `CategoryTheory.PtCat.mono_iff_mono_hom`, `CategoryTheory.PtCat.hasFiniteLimits`, `CategoryTheory.PtCat.preservesFiniteLimits_pullback`, `CategoryTheory.PtCat.hasBinaryCoproducts`: monomorphisms, finite limits, pullback limit-preservation, and binary coproducts in `PtCat B`.
- `CategoryTheory.IsSemiAbelian.hasCoequalizers`, `CategoryTheory.IsSemiAbelian.hasPushouts`: existence of coequalizers and pushouts in every semi-abelian category.
- `CategoryTheory.IsAlgebraicallyCoherent`, `CategoryTheory.isAlgebraicallyCoherent_iff`, `CategoryTheory.isAlgebraicallyCoherent_iff_preserves_jointlyStronglyEpi`, `CategoryTheory.IsAlgebraicallyCoherent.preservesBinaryCoproducts_pullback_zero`, `CategoryTheory.IsAlgebraicallyCoherent.isColimitBinaryCofanProd`: algebraically coherent categories and preservation of binary coproducts by change-of-base along `B ⟶ 0`.
- `CategoryTheory.isAlgebraicallyCoherent_of_abelian`, `ModuleCat.isAlgebraicallyCoherent`, `GrpCat.isAlgebraicallyCoherent`, `MonCat.not_isAlgebraicallyCoherent`, `CategoryTheory.exists_nontrivial_isAlgebraicallyCoherent`, `CategoryTheory.exists_nontrivial_not_isAlgebraicallyCoherent`: positive and negative `[Nontrivial]` witnesses.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Cigoli, Gray & Van der Linden 2015](https://doi.org/10.70930/tac/l546hee4), *Algebraically coherent categories*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*


### Birkhoff Subcategories and Janelidze--Kelly Categorical Galois Theory of Central Extensions

`PaperLib.CategoryTheory.SemiAbelian.BirkhoffCentral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/SemiAbelian/BirkhoffCentral.lean) · 36 public theorems · 8 definitions · 872 lines

This module develops regular pushouts of regular epimorphisms in Barr-exact Bourn-protomodular categories, Birkhoff subcategories, and the Janelidze--Kelly Galois theory of trivial, central, and normal extensions relative to a Birkhoff subcategory.

**Main declarations**

- `CategoryTheory.IsBarrExact.isRegularPushout_of_isPushout_of_isBournProtomodular`: in any Barr-exact Bourn-protomodular category, pushouts of regular epimorphisms along regular epimorphisms are regular pushouts.
- `CategoryTheory.ObjectProperty.IsClosedUnderRegularQuotients`, `CategoryTheory.ObjectProperty.IsBirkhoff`: closure under regular quotients and Birkhoff subcategories.
- `CategoryTheory.ObjectProperty.reflectiveOfQuotient`, `CategoryTheory.ObjectProperty.IsBirkhoff.isRegularEpi_unit`, `CategoryTheory.ObjectProperty.IsBirkhoff.isRegularPushout_unit`: reflector constructor from universal quotients, regular epimorphic units, and regular pushout naturality squares.
- `CategoryTheory.IsTrivialExtension`, `CategoryTheory.IsCentralExtension`, `CategoryTheory.IsNormalExtension`, `CategoryTheory.isCentralExtension_iff_isNormalExtension`: Janelidze--Kelly trivial, central, and normal extensions, pullback stability, joint-monomorphism and kernel-intersection characterizations, and the Janelidze--Kelly equivalence between central and normal extensions.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Janelidze, Pareigis & Tholen 2004](https://doi.org/10.1090/fic/043), *Galois Theory, Hopf Algebras, and Semiabelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Janelidze & Kelly 1994](https://doi.org/10.1016/0022-4049(94)90057-4), *Galois theory and a general notion of central extension*; [Bourn & Gran 2002](https://doi.org/10.1016/s0022-4049(02)00127-5), *Central extensions in semi-abelian categories*; [Gran 2001](https://doi.org/10.1016/s0022-4049(99)00092-4), *Central extensions and internal groupoids in Maltsev categories*


### Huq Cooperation, the Huq Commutator, Normal Closure, and Iterated Commutators

`PaperLib.CategoryTheory.SemiAbelian.HuqCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/SemiAbelian/HuqCommutator.lean) · 80 public theorems · 9 definitions · 1,192 lines

Develops Huq cooperation (`HuqCooperate`), subobject direct-image and normal-subobject calculus, the Huq commutator `huqComm`, `normalClosure` and the Mantovani--Metere ambient-change formula, iterated Huq commutators `iterHuqComm`, `IsAbelianObj`, `IsNilpotentObj`, and nontrivial witnesses on `ModuleCat.of ℤ ℤ` and `GrpCat.of (Equiv.Perm (Fin 3))`.

**Main declarations**

- `CategoryTheory.isNormalMono_id`, `CategoryTheory.isNormalMono_zero`, `CategoryTheory.NormalSubobject.instOrderTop`, `CategoryTheory.NormalSubobject.instOrderBot`, `CategoryTheory.NormalSubobject.instBoundedOrder`, `CategoryTheory.NormalSubobject.top_eq_mk_id`, `CategoryTheory.NormalSubobject.bot_eq_mk_zero`.
- `CategoryTheory.HuqCooperate`, `CategoryTheory.HuqCooperate.cooperator_unique`, `CategoryTheory.HuqCooperate.of_comp_regularEpi_left`, `CategoryTheory.HuqCooperate.of_comp_mono`.
- `CategoryTheory.Subobject.exists_top_of_regularEpi`, `CategoryTheory.Subobject.exists_bot`, `CategoryTheory.Subobject.exists_sup`, `CategoryTheory.Subobject.exists_eq_bot_iff_le_kernel`, `CategoryTheory.Subobject.exists_normal_of_regularEpi`, `CategoryTheory.SplitShortExact.sup_kernel_section_eq_top`, `CategoryTheory.Subobject.pullback_exists_eq_sup_kernel`.
- `CategoryTheory.huqComm`, `CategoryTheory.huqComm_le_ofKernel_iff`, `CategoryTheory.huqComm_le_iff`, `CategoryTheory.huqComm_eq_bot_iff`, `CategoryTheory.huqComm_symm`, `CategoryTheory.huqComm_mono`, `CategoryTheory.huqComm_le_inf_of_normal`, `CategoryTheory.exists_huqComm_of_regularEpi`.
- `CategoryTheory.normalClosure`, `CategoryTheory.isNormalMono_of_huqCooperate_id`, `CategoryTheory.normalClosure_toSubobject_eq_sup_huqComm`, `CategoryTheory.huqComm_map_eq_normalClosure`, `CategoryTheory.huqComm_map_toSubobject`.
- `CategoryTheory.iterHuqComm`, `CategoryTheory.IsAbelianObj`, `CategoryTheory.IsNilpotentObj`.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Mantovani & Metere 2010](https://doi.org/10.1016/j.jalgebra.2010.07.043), *Normalities and commutators*; [Huq 1968](https://doi.org/10.1093/qmath/19.1.363), *Commutator, nilpotency, and solvability in categories*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*


### Distributivity of the Huq Commutator over Binary Joins

`PaperLib.CategoryTheory.SemiAbelian.HuqDistributivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/SemiAbelian/HuqDistributivity.lean) · 22 public theorems · 8 definitions · 838 lines

This module proves that in a semi-abelian category where change-of-base along `0 : B ⟶ 0` in the fibration of points preserves binary coproducts—and in particular in every semi-abelian algebraically coherent category—Huq cooperation is closed under binary coproduct descents and binary subobject joins, and the Huq commutator (together with its iterated series `iterHuqComm`) distributes over binary joins of subobjects.

**Main declarations**

- `CategoryTheory.PtCat.prodPointFunctor`, `CategoryTheory.PtCat.isColimitBinaryCofanProdOfPreserves`: functor `A ↦ PtCat.prodPoint A B` and binary coproduct cocone of trivial product points when `PtCat.pullback (0 : B ⟶ 0)` preserves binary coproducts.
- `CategoryTheory.HuqCooperate.coprod_desc_of_preserves`, `CategoryTheory.HuqCooperate.coprod_desc`, `CategoryTheory.HuqCooperate.coprod_desc_right_of_preserves`, `CategoryTheory.HuqCooperate.coprod_desc_right`: Huq cooperation of `coprod.desc f f'` with `g`.
- `CategoryTheory.HuqCooperate.sup_of_preserves`, `CategoryTheory.HuqCooperate.sup`, `CategoryTheory.HuqCooperate.sup_right_of_preserves`, `CategoryTheory.HuqCooperate.sup_right`: Huq cooperation of `(X ⊔ Y).arrow` with `g`.
- `CategoryTheory.NormalSubobject.toSubobject_sup`: compatibility of `NormalSubobject.toSubobject` with binary joins in a semi-abelian category.
- `CategoryTheory.huqComm_sup_left_of_preserves`, `CategoryTheory.huqComm_sup_left`, `CategoryTheory.huqComm_sup_right_of_preserves`, `CategoryTheory.huqComm_sup_right`, `CategoryTheory.huqComm_sup_left_toSubobject_of_preserves`, `CategoryTheory.huqComm_sup_left_toSubobject`, `CategoryTheory.huqComm_sup_right_toSubobject_of_preserves`, `CategoryTheory.huqComm_sup_right_toSubobject`, `CategoryTheory.iterHuqComm_sup_of_preserves`, `CategoryTheory.iterHuqComm_sup`: distributivity of `huqComm` and `iterHuqComm` over binary joins.
- `CategoryTheory.exists_nontrivial_huqComm_sup_ne_bot`, `CategoryTheory.exists_nontrivial_huqCooperate_not_sup`, `CategoryTheory.exists_nontrivial_huqComm_inf_lt`: non-abelian `[Nontrivial]` witnesses on `Equiv.Perm (Fin 3)` exhibiting non-degenerate join distributivity, hypothesis sharpness of `HuqCooperate.sup`, and failure of dual meet distributivity.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Cigoli, Gray & Van der Linden 2015](https://doi.org/10.70930/tac/l546hee4), *Algebraically coherent categories*; [Huq 1968](https://doi.org/10.1093/qmath/19.1.363), *Commutator, nilpotency, and solvability in categories*


### Internal Reflexive Graphs and Internal Groupoids in Mal'tsev Categories

`PaperLib.CategoryTheory.SemiAbelian.InternalGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/SemiAbelian/InternalGroupoid.lean) · 19 public theorems · 11 definitions · 602 lines

Internal reflexive graphs, discrete fibrations, internal groupoids (`IsInternalGroupoid`), uniqueness of internal composition and inversion in Bourn-protomodular categories, internal groupoid structure on internal equivalence relations, Gran's regular quotient closure theorem, and positive and Eckmann--Hilton negative examples in `GrpCat.{0}`.

**Main declarations**

- `CategoryTheory.InternalReflGraph`, `CategoryTheory.InternalReflGraph.Hom`, `CategoryTheory.InternalReflGraph.instCategory`
- `CategoryTheory.InternalReflGraph.ofReflexivePair`, `CategoryTheory.InternalReflGraph.Hom.IsDiscreteFibration`
- `CategoryTheory.InternalReflGraph.IsInternalGroupoid`, `CategoryTheory.IsInternalEqRel.isInternalGroupoid`
- `CategoryTheory.InternalReflGraph.bourn_isIso_of_mono_of_fac`, `CategoryTheory.InternalReflGraph.bourn_isIso_of_mono_units`, `CategoryTheory.InternalReflGraph.bourn_units_hom_ext`
- `CategoryTheory.InternalReflGraph.IsInternalGroupoid.comp_unique`, `CategoryTheory.InternalReflGraph.IsInternalGroupoid.inv_unique`, `CategoryTheory.InternalReflGraph.IsInternalGroupoid.of_regularEpi_hom`
- `CategoryTheory.exists_nontrivial_isInternalGroupoid`, `CategoryTheory.exists_nontrivial_not_isInternalGroupoid`

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Gran 1999](https://doi.org/10.1016/s0022-4049(98)00112-1), *Internal categories in Mal'cev categories*; [Gran 2001](https://doi.org/10.1016/s0022-4049(99)00092-4), *Central extensions and internal groupoids in Maltsev categories*; [Bourn 1991](https://doi.org/10.1007/bfb0084212), *Normalization equivalence, kernel equivalence and affine categories*


### Smith--Pedicchio Commutators and Centralizing Double Equivalence Relations

`PaperLib.CategoryTheory.SemiAbelian.SmithCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/SemiAbelian/SmithCommutator.lean) · 54 public theorems · 10 definitions · 1,115 lines

Bounded order on `EffEqRel A`, explicit normalization $I_R = [\ker(r_1) \gg r_2]$, centralizing double equivalence relations and Bourn--Gran connectors, the Barr--Kock pullback theorem for vertical quotients, Pedicchio's universal connector quotient `smithComm`, the iterated commutator `iterSmithComm` ($\nabla_A^{[k]}$), and witnesses on $\mathbb{Z}$ and $S_3$.

**Main declarations**

- `CategoryTheory.EffEqRel.instOrderBot`, `CategoryTheory.EffEqRel.instBoundedOrder`, `CategoryTheory.IsKernelPair.isLimitKernelFork_comp`, `CategoryTheory.effEqRelOrderIsoNormalSubobject_mk_eq_kernel_comp`: bounded order on `EffEqRel A` and explicit normalization formula.
- `CategoryTheory.IsCentralizingDoubleRel`, `CategoryTheory.SmithCentralize`, `CategoryTheory.IsSmithConnector`, `CategoryTheory.HasSmithConnector`, `CategoryTheory.smithCentralize_iff_hasSmithConnector`, `CategoryTheory.IsCentralizingDoubleRel.uniqueUpToIso`: centralizing double equivalence relations and the Bourn--Gran connector theorem.
- `CategoryTheory.IsCentralizingDoubleRel.isPullback_fst_quot`, `CategoryTheory.IsCentralizingDoubleRel.isPullback_snd_quot`, `CategoryTheory.IsCentralizingDoubleRel.exists_vertical_quotients_isPullback`: Barr--Kock pullback theorem for vertical quotients.
- `CategoryTheory.smithComm`, `CategoryTheory.smithComm_mk_le_ofKernelPair_iff`, `CategoryTheory.smithComm_eq_bot_iff`, `CategoryTheory.iterSmithComm`: Pedicchio's universal connector commutator and its iterated chain $\nabla_A^{[k]}$.

**Sources**: [Smith 1976](https://doi.org/10.1007/bfb0095447), *Mal'cev Varieties*; [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Pedicchio 1995](https://doi.org/10.1006/jabr.1995.1321), *A Categorical Approach to Commutator Theory*; [Bourn & Gran 2002](https://doi.org/10.1007/s000120200003), *Centrality and connectors in Maltsev categories*


### The Smith is Huq Condition in Semi-Abelian and Algebraically Coherent Categories

`PaperLib.CategoryTheory.SemiAbelian.SmithIsHuq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/SemiAbelian/SmithIsHuq.lean) · 36 public theorems · 17 definitions · 1,445 lines

This module develops the relationship between the Smith--Pedicchio commutator of effective equivalence relations and the Huq commutator of their normalizations in semi-abelian categories:

1. **Unconditional forward direction**: centralizing double relations and relative Smith connectors induce Huq cooperation of kernel normalizations, yielding `[I_R, I_S] ≤ I_{[R, S]_Smith}`.
2. **Unconditional indiscrete case (`⊤ = ∇_A`)**: `R.SmithCentralize ⊤ ↔ HuqCooperate I_R (𝟙 A)`, `I_{[R, ⊤]_Smith} = [I_R, ⊤]`, and `I_{∇_A^{[k]}} = γ^k_A(⊤)(⊤)` in every semi-abelian category.
3. **The `SmithIsHuq` condition**: characterizes `(SH)` via Huq cooperation, `[R, S]_Smith = ⊥ ↔ [I_R, I_S] = ⊥`, and `I_{[R, S]_Smith} = [I_R, I_S]`, with criteria for kernel pairs `Eq(f)`.
4. **Cigoli--Gray--Van der Linden theorem**: every algebraically coherent semi-abelian category satisfies `SmithIsHuq` (including abelian categories, `ModuleCat R`, and `GrpCat`).
5. **Witnesses**: exhibits `[Nontrivial]` semi-abelian categories both satisfying (`GrpCat.{0}`) and failing (`TriAlg`, hence also failing algebraic coherence) `SmithIsHuq`.

**Main declarations**

- `CategoryTheory.IsCentralizingDoubleRel.huqCooperate_kernel_comp`, `CategoryTheory.HasRelativeSmithConnector.huqCooperate_kernel_comp`, `CategoryTheory.huqComm_le_normalization_smithComm`: `[I_R, I_S] ≤ I_{[R, S]_Smith}`.
- `CategoryTheory.hasSmithConnector_prod_right_of_huqCooperate`, `CategoryTheory.EffEqRel.smithCentralize_top_right_iff`, `CategoryTheory.normalization_smithComm_top_right`, `CategoryTheory.normalization_iterSmithComm`.
- `CategoryTheory.SmithIsHuq`, `CategoryTheory.smithIsHuq_iff_smithComm_eq_bot`, `CategoryTheory.SmithIsHuq.normalization_smithComm`, `CategoryTheory.smithIsHuq_iff_normalization_smithComm_eq_huqComm`, `CategoryTheory.SmithIsHuq.smithCentralize_ofKernelPair_iterSmithComm_iff`.
- `CategoryTheory.IsAlgebraicallyCoherent.smithIsHuq`, `CategoryTheory.smithIsHuq_of_abelian`, `ModuleCat.smithIsHuq`, `GrpCat.smithIsHuq`: algebraic coherence implies `SmithIsHuq`.
- `CategoryTheory.exists_nontrivial_smithIsHuq`, `CategoryTheory.exists_nontrivial_isSemiAbelian_not_smithIsHuq`, `CategoryTheory.exists_nontrivial_isSemiAbelian_not_isAlgebraicallyCoherent`.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Smith 1976](https://doi.org/10.1007/bfb0095447), *Mal'cev Varieties*; [Martins-Ferreira & Van der Linden 2010](https://doi.org/10.1007/s10485-010-9231-2), *A Note on the "Smith is Huq" Condition*; [Bourn 2004](https://doi.org/10.70930/tac/cfqg9wx0), *Commutator theory in strongly protomodular categories*; [Mantovani & Metere 2010](https://doi.org/10.1016/j.jalgebra.2010.07.043), *Normalities and commutators*


### The Three Subobjects Lemma in Algebraically Coherent Semi-Abelian Categories

`PaperLib.CategoryTheory.SemiAbelian.ThreeSubobjects` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/SemiAbelian/ThreeSubobjects.lean) · 11 public theorems · 13 definitions · 1,348 lines

This module establishes two cornerstone results of Cigoli--Gray--Van der Linden for algebraically coherent semi-abelian categories, together with non-abelian and hypothesis-sharpness witnesses in `GrpCat`:

1. **Pullback preservation of binary coproducts along split epimorphisms**: for every split epimorphism `f : X ⟶ Y`, `PtCat.pullback f : PtCat Y ⥤ PtCat X` preserves binary coproducts.
2. **The Three Subobjects Lemma**: for all normal subobjects `X, Y, Z` of an object `A`, `[[X, Y], Z] ≤ [[Y, Z], X] ⊔ [[Z, X], Y]`, together with the vanishing form, the derived commutator bound `[K, [⊤, ⊤]] ≤ [⊤, [K, ⊤]]`, and the iterated commutator bound `[K, γ^n_⊤(⊤)] ≤ γ^{n+1}_⊤(K)`.
3. **Nontrivial and hypothesis-sharpness witnesses**: a non-abelian `[Nontrivial]` positive and summand-sharpness witness on `GrpCat.of (Equiv.Perm (Fin 3))` (`X = A₃ = [⊤, ⊤]`, `Y = ⊤`, `Z = ⊤` giving `[[X, Y], Z] = X ≠ ⊥`, `[[Y, Z], X] = ⊥`, `[[Z, X], Y] = X ≠ ⊥`), and a `[Nontrivial]` normality-sharpness counterexample on `GrpCat.of (Equiv.Perm (Fin 5))` showing that normality of `X, Y, Z` cannot be omitted.

**Main declarations**

- `CategoryTheory.IsAlgebraicallyCoherent.preservesBinaryCoproducts_pullback_of_splitEpi`, `CategoryTheory.IsAlgebraicallyCoherent.preservesBinaryCoproducts_pullback_of_isSplitEpi`: change-of-base along any split epimorphism preserves binary coproducts of points.
- `CategoryTheory.huqComm_huqComm_eq_bot_of_isAlgebraicallyCoherent`, `CategoryTheory.huqComm_huqComm_le_sup`, `CategoryTheory.huqComm_huqComm_toSubobject_le_sup`: vanishing, normal-subobject, and subobject forms of the Three Subobjects Lemma in semi-abelian algebraically coherent categories.
- `CategoryTheory.huqComm_derived_le_of_isAlgebraicallyCoherent`, `CategoryTheory.huqComm_iterHuqComm_top_le_of_isAlgebraicallyCoherent`: derived and iterated Huq commutator bounds for normal subobjects.
- `CategoryTheory.HasThreeSubobjectsProperty`, `CategoryTheory.hasThreeSubobjectsProperty_iff`, `CategoryTheory.IsAlgebraicallyCoherent.hasThreeSubobjectsProperty`: the Three Subobjects Property predicate, simp characterization, and automatic validity on every object of a semi-abelian algebraically coherent category.
- `CategoryTheory.exists_nontrivial_huqComm_huqComm_le_sup`, `CategoryTheory.exists_nontrivial_subobject_not_huqComm_huqComm_le_sup`: positive non-abelian and summand-sharpness witness on `S₃`, and normality-sharpness counterexample on `S₅`.

**Sources**: [Borceux & Bourn 2004](https://doi.org/10.1007/978-1-4020-1962-3), *Mal’cev, Protomodular, Homological and Semi-Abelian Categories*; [Janelidze, Pareigis & Tholen 2004](https://doi.org/10.1090/fic/043), *Galois Theory, Hopf Algebras, and Semiabelian Categories*; [Huq 1968](https://doi.org/10.1093/qmath/19.1.363), *Commutator, nilpotency, and solvability in categories*; [Mantovani & Metere 2010](https://doi.org/10.1016/j.jalgebra.2010.07.043), *Normalities and commutators*; [Janelidze, Márki & Tholen 2002](https://doi.org/10.1016/s0022-4049(01)00103-7), *Semi-abelian categories*


