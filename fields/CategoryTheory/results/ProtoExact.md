# Proto Exact

Area `PaperLib.CategoryTheory.ProtoExact` of DeepMind's PaperLib: 10 modules, 423 public theorems, 156 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 74 | Dyckerhoff–Kapranov Proto-Exact Categories |
| `DirectSum` | 56 | Exact Direct Sums and Combinatorial Proto-Exact Categories |
| `ExactFunctors` | 8 | Exact Functors and Product Proto-Exact Structures |
| `Examples` | 25 | Canonical Proto-Exact Categories: Pointed Sets, Quillen Exact Categories, and Separation |
| `Extensions` | 61 | Admissible Extensions and Admissible Subobjects in Proto-Exact Categories |
| `GrothendieckGroup` | 24 | Grothendieck Groups, Rank Functions, and Finiteness Conditions for Proto-Exact Categories |
| `Incidence` | 58 | Incidence Categories of Poset Families |
| `IncidenceKernels` | 12 | Kernels, Cokernels, Monomorphisms, and Epimorphisms in Incidence Categories |
| `IncidenceMonoidal` | 58 | Symmetric Monoidal Structure on Incidence Categories |
| `ProtoAbelian` | 47 | Binormal and Proto-Abelian Categories |

### Dyckerhoff–Kapranov Proto-Exact Categories

`PaperLib.CategoryTheory.ProtoExact.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/Basic.lean) · 74 public theorems · 12 definitions · 1,101 lines

This module formalizes the foundational theory of *proto-exact categories* introduced by Tobias Dyckerhoff and Mikhail Kapranov (*Higher Segal Spaces*, Lecture Notes in Mathematics, vol. 2244, Springer, 2019, §2.4; see also Chris Eppolito, Jaiung Jun, and Matt Szczesny, *Proto-exact categories of matroids, Hall algebras, and K-theory*, Mathematische Zeitschrift **296** (2020), 147–167) under standard Lean axioms.

**Main declarations**

- `CategoryTheory.ProtoExactStructure`: Dyckerhoff–Kapranov proto-exact structure on a pointed category `C`, with `IsInflation`, `IsDeflation`, `IsAdmissibleBicartesianSq`, and `IsConflation`.
- `CategoryTheory.Limits.isPullback_zero_iff_isLimit_kernelFork`, `CategoryTheory.Limits.isPushout_zero_iff_isColimit_cokernelCofork`: general pointed-category equivalence between pullback/pushout squares through a zero object and categorical kernels/cokernels.
- `CategoryTheory.ProtoExactStructure.tfae_isConflation`, `CategoryTheory.ProtoExactStructure.exists_isConflation_of_isInflation`, `CategoryTheory.ProtoExactStructure.exists_isConflation_of_isDeflation`, `CategoryTheory.ProtoExactStructure.isRegularMono_of_isInflation`, `CategoryTheory.ProtoExactStructure.mono_of_isInflation`, `CategoryTheory.ProtoExactStructure.isRegularEpi_of_isDeflation`, `CategoryTheory.ProtoExactStructure.epi_of_isDeflation`: kernel/cokernel characterizations of admissible conflations and categorical regularity of inflations and deflations.
- `CategoryTheory.ProtoExactStructure.IsAdmissibleBicartesianSq.paste_horiz`, `CategoryTheory.ProtoExactStructure.IsAdmissibleBicartesianSq.of_right`, `CategoryTheory.ProtoExactStructure.IsAdmissibleBicartesianSq.of_left`, `CategoryTheory.ProtoExactStructure.IsAdmissibleBicartesianSq.paste_vert`, `CategoryTheory.ProtoExactStructure.IsAdmissibleBicartesianSq.of_bot`, `CategoryTheory.ProtoExactStructure.IsAdmissibleBicartesianSq.of_top`: horizontal and vertical pasting and cancellation laws for admissible bi-Cartesian squares.
- `CategoryTheory.ProtoExactStructure.op`, `CategoryTheory.ProtoExactStructure.op_isConflation_iff`: opposite-category duality `(Cᵒᵖ, deflations.op, inflations.op)`.
- `CategoryTheory.ProtoExactStructure.IsClosedUnderAdmissibleBicartesian`, `CategoryTheory.ProtoExactStructure.fullSubcategory`, `CategoryTheory.ProtoExactStructure.fullSubcategoryOfSubobjectQuotient`: induced proto-exact structures on full subcategories closed under admissible pullbacks and pushouts, plus the subobject–quotient specialization.
- `CategoryTheory.ProtoExactStructure.discretePUnit`: canonical proto-exact structure on the pointed zero category `Discrete PUnit`.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Eppolito, Jun & Szczesny 2020](https://doi.org/10.1007/s00209-019-02429-z), *Proto-exact categories of matroids, Hall algebras, and K-theory*


### Exact Direct Sums and Combinatorial Proto-Exact Categories

`PaperLib.CategoryTheory.ProtoExact.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/DirectSum.lean) · 56 public theorems · 20 definitions · 784 lines

This module develops exact direct sums and combinatorial proto-exact categories on top of `PaperLib.CategoryTheory.ProtoExact.Basic`. An exact direct sum on a proto-exact category `(C, P)` is a symmetric monoidal structure whose unit is a zero object, whose tensor bifunctor is exact with respect to the product proto-exact structure, whose canonical injections and projections are jointly epimorphic and jointly monomorphic, and whose split admissible extensions decompose as tensor products. A proto-exact category with an exact direct sum is combinatorial when every admissible subobject of `S ⊗ T` and every admissible quotient of `S ⊗ T` decomposes as a tensor product of admissible subobjects or quotients of `S` and `T`.

**Main declarations**

- `CategoryTheory.ProtoExact.ExactDirectSum`: an exact direct sum structure on a pointed symmetric monoidal proto-exact category `(C, P)`, with canonical injections `inl`, `inr`, canonical projections `fst`, `snd`, exactness and naturality lemmas, admissible split extensions `admissibleExtensionInlSnd` and `admissibleExtensionInrFst`, additivity in the Grothendieck group `grothendieckGroup_of_tensor`, splitting isomorphisms `isoTensorOfSection` and `isoTensorOfRetraction`, pullback characterizations `isPullback_inl_of_decomp` and `isPullback_inr_of_decomp`, quotient compatibility `quotientTensorIso`, and complement isomorphisms `tensorComplementIso` and `quotientTensorComplementIso`.
- `CategoryTheory.ProtoExact.IsCombinatorial`: a combinatorial proto-exact structure extending `ExactDirectSum P`, together with the admissible subobject product order isomorphism `admissibleSubobjectProdOrderIso`, compatibility with `AdmissibleSubobject.admLe`, and the cofinitariness equivalence `isAdmissiblyCofinitary_tensor_iff`.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Szczesny 2012](https://doi.org/10.1093/imrn/rnr113), *Representations of Quivers Over F1 and Hall Algebras*


### Exact Functors and Product Proto-Exact Structures

`PaperLib.CategoryTheory.ProtoExact.ExactFunctors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/ExactFunctors.lean) · 8 public theorems · 12 definitions · 360 lines

This module develops exact functors between proto-exact categories, induced maps on Grothendieck groups, opposite exact functors, and componentwise product proto-exact structures `P.prod Q`, building on `PaperLib.CategoryTheory.ProtoExact.GrothendieckGroup`.

**Main declarations**

- `CategoryTheory.ProtoExact.ExactFunctor`: exact functors preserving zero objects, admissible monomorphisms, admissible epimorphisms, and admissible pullback squares, with `mapK0`, `id`, `comp`, `ofNatIso`, `op`, `fst`, `snd`, and `prod`.
- `CategoryTheory.ProtoExactStructure.isZero_prod_zero`, `CategoryTheory.ProtoExactStructure.prod`, `CategoryTheory.AdmissibleExtension.prod`: componentwise product proto-exact structures and product admissible extensions.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Szczesny 2012](https://doi.org/10.1093/imrn/rnr113), *Representations of Quivers Over F1 and Hall Algebras*


### Canonical Proto-Exact Categories: Pointed Sets, Quillen Exact Categories, and Separation

`PaperLib.CategoryTheory.ProtoExact.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/Examples.lean) · 25 public theorems · 11 definitions · 862 lines

This module constructs the canonical examples of Dyckerhoff–Kapranov proto-exact categories (*Higher Segal Spaces*, Lecture Notes in Mathematics, vol. 2244, Springer, 2019, Examples 2.4.3 and 2.4.4) and establishes strict separation between proto-exact categories and Quillen exact categories under standard Lean axioms:

1. **Pointed sets `Pointed.{u}` and finite pointed sets**:
- Zero object (`Pointed.instHasZeroObject`) and zero morphisms (`Pointed.instHasZeroMorphisms`) on `Pointed.{u}`.
- Pointed inflations `Pointed.protoInflations` (injective pointed maps) and pointed deflations `Pointed.protoDeflations` (surjective pointed maps that are injective outside the basepoint fiber $p^{-1}(\{z_0\})$).
- `Pointed.protoExactStructure`: the Dyckerhoff–Kapranov proto-exact structure on `Pointed.{u}`, together with explicit set-theoretic characterizations of admissible bi-Cartesian squares and admissible conflations, and its restriction `Pointed.finProtoExactStructure` to the full subcategory `(isFinitelyPresentable.{u} Pointed.{u}).FullSubcategory` of finite pointed sets (identified via `Pointed.equivUnderPUnit` and `Pointed.isFinitelyPresentable_iff_finite`).
2. **Quillen exact and abelian categories**:
- `TauCeti.ExactStructure.toProtoExactStructure`: every Quillen exact structure `E` on an additive category induces a canonical proto-exact structure whose inflations, deflations, and admissible conflations coincide with those of `E`.
- `CategoryTheory.ProtoExactStructure.abelian`: every abelian category `A` carries a canonical proto-exact structure whose inflations are `Mono`, whose deflations are `Epi`, and whose admissible conflations are short exact sequences.
3. **Non-additive separation**:
- Direct proof via Hom-set cardinalities (`|End(S⁰)| = 2`, `|Hom(S⁰, W₃)| = 3`) that neither `Pointed.{u}` nor `(isFinitelyPresentable.{u} Pointed.{u}).FullSubcategory` admits a `Preadditive` structure, rigorously separating proto-exact categories from Quillen exact categories.

**Main declarations**

- `Pointed.instHasZeroObject`, `Pointed.instHasZeroMorphisms`: canonical pointed-category instances on `Pointed.{u}`.
- `Pointed.protoInflations`, `Pointed.protoDeflations`, `Pointed.protoExactStructure`: the Dyckerhoff–Kapranov proto-exact structure on `Pointed.{u}`.
- `Pointed.protoExactStructure_isConflation_iff`: explicit exactness characterization ($i$ injective, $p$ surjective and injective outside $p^{-1}(\{z_0\})$, and $\mathrm{im}(i) = p^{-1}(\{z_0\})$).
- `Pointed.finProtoExactStructure`: restricted proto-exact structure on the full subcategory of finitely presentable (equivalently finite) pointed sets.
- `TauCeti.ExactStructure.toProtoExactStructure`, `TauCeti.ExactStructure.toProtoExactStructure_isConflation_iff`: canonical forgetful construction from Quillen exact structures to proto-exact structures.
- `CategoryTheory.ProtoExactStructure.abelian`, `CategoryTheory.ProtoExactStructure.abelian_isConflation_iff`: canonical proto-exact structure on an abelian category.
- `Pointed.not_nonempty_preadditive`, `Pointed.isEmpty_preadditive_finFullSubcategory`, `CategoryTheory.ProtoExactStructure.exists_nonPreadditive_locallyFinitelyPresentable`: strict non-preadditive separation witnesses.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Admissible Extensions and Admissible Subobjects in Proto-Exact Categories

`PaperLib.CategoryTheory.ProtoExact.Extensions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/Extensions.lean) · 61 public theorems · 24 definitions · 704 lines

This module develops admissible short exact sequences (`CategoryTheory.AdmissibleExtension`) and admissible subobject posets (`CategoryTheory.AdmissibleSubobject`) on top of `PaperLib.CategoryTheory.ProtoExact.Basic`.

**Main declarations**

- `CategoryTheory.ProtoExactStructure.admissibleMonos`, `CategoryTheory.ProtoExactStructure.admissibleEpis`, `CategoryTheory.ProtoExactStructure.ofAdmissible`, `CategoryTheory.ProtoExactStructure.mono_of_admissible`, `CategoryTheory.ProtoExactStructure.epi_of_admissible`: compatibility API and regularity lemmas for admissible monomorphisms and epimorphisms.
- `CategoryTheory.AdmissibleExtension`: admissible short exact sequences `A ↪ B ↠ C'`, together with kernel/cokernel universal properties, existence and uniqueness up to unique isomorphism of quotients and kernels (`AdmissibleExtension.exists_of_admissibleMono`, `AdmissibleExtension.quotIso`, `AdmissibleExtension.exists_of_admissibleEpi`, `AdmissibleExtension.kerIso`), zero-object criteria (`AdmissibleExtension.isZero_right_iff_isIso`, `AdmissibleExtension.isZero_left_iff_isIso`), duality (`AdmissibleExtension.op`), and extension equivalence classes (`AdmissibleExtension.Equiv`, `AdmissibleExtension.ExtSet`).
- `CategoryTheory.AdmissibleSubobject`: the subtype `{ S : Subobject M // P.admissibleMonos S.arrow }` equipped with `PartialOrder`, `BoundedOrder`, `AdmissibleSubobject.mk`, and the admissible-inclusion preorder `AdmissibleSubobject.admLe`.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Szczesny 2012](https://doi.org/10.1093/imrn/rnr113), *Representations of Quivers Over F1 and Hall Algebras*


### Grothendieck Groups, Rank Functions, and Finiteness Conditions for Proto-Exact Categories

`PaperLib.CategoryTheory.ProtoExact.GrothendieckGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/GrothendieckGroup.lean) · 24 public theorems · 13 definitions · 357 lines

This module develops isomorphism classes, the Grothendieck group `K₀(C, P)`, integer-valued rank functions, and admissible cofinitariness, simplicity, and uniseriality for proto-exact categories, building on `PaperLib.CategoryTheory.ProtoExact.Extensions`.

**Main declarations**

- `CategoryTheory.ProtoExact.IsoClass`, `CategoryTheory.ProtoExact.GrothendieckGroup`: isomorphism classes of objects and the Grothendieck group presented by admissible extensions.
- `CategoryTheory.ProtoExact.RankFunction`: integer-valued rank functions, monotonicity along admissible monomorphisms and epimorphisms, isomorphism detection under equal rank, and the partial order induced by a rank function on admissible subobjects (`RankFunction.admSubobjectPartialOrder`).
- `CategoryTheory.IsAdmissiblyCofinitary`, `CategoryTheory.IsAdmissiblySimple`, `CategoryTheory.IsAdmissiblyUniserial`: admissible finiteness, simplicity, and uniseriality.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Szczesny 2012](https://doi.org/10.1093/imrn/rnr113), *Representations of Quivers Over F1 and Hall Algebras*


### Incidence Categories of Poset Families

`PaperLib.CategoryTheory.ProtoExact.Incidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/Incidence.lean) · 58 public theorems · 28 definitions · 1,064 lines

This module develops the theory of incidence categories associated with families of partially ordered sets closed under admissible poset isomorphisms, finite disjoint unions, and convex subposets.

**Main declarations**

- `CategoryTheory.IncidencePosetFamily`: a family of posets equipped with an empty poset, binary disjoint unions, convex subposets, and a distinguished groupoid of poset isomorphisms closed under disjoint unions, restrictions to convex subposets, and canonical structural isomorphisms.
- `CategoryTheory.IncidencePosetFamily.ofFull`, `CategoryTheory.IncidencePosetFamily.finitePosets`: constructor for full poset families (where all order isomorphisms are admissible) and the canonical family of finite posets.
- `CategoryTheory.IncidenceCategory`: the incidence category of a poset family, whose morphisms `P ⟶ Q` consist of a down-set `domIdeal ⊆ P`, a down-set `imgIdeal ⊆ Q`, and an admissible order isomorphism `(domIdealᶜ : Set P) ≃o imgIdeal`, equipped with its `Category`, `HasZeroMorphisms`, and `HasZeroObject` instances and order-isomorphism lifting `isoOfOrderIso`.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Szczesny 2011](https://doi.org/10.1016/j.jpaa.2010.04.020), *Incidence categories*


### Kernels, Cokernels, Monomorphisms, and Epimorphisms in Incidence Categories

`PaperLib.CategoryTheory.ProtoExact.IncidenceKernels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/IncidenceKernels.lean) · 12 public theorems · 6 definitions · 548 lines

This module constructs explicit kernels and cokernels in `CategoryTheory.IncidenceCategory F` and characterizes monomorphisms (`Hom.domIdeal f = ∅`) and epimorphisms (`Hom.imgIdeal f = Set.univ`).

**Main declarations**

- `CategoryTheory.IncidenceCategory.kernelObj`, `CategoryTheory.IncidenceCategory.kernelι`, `CategoryTheory.IncidenceCategory.isLimitKernelFork`, `CategoryTheory.IncidenceCategory.instHasKernels`: explicit kernels in `IncidenceCategory F`.
- `CategoryTheory.IncidenceCategory.cokernelObj`, `CategoryTheory.IncidenceCategory.cokernelπ`, `CategoryTheory.IncidenceCategory.isColimitCokernelCofork`, `CategoryTheory.IncidenceCategory.instHasCokernels`: explicit cokernels in `IncidenceCategory F`.
- `CategoryTheory.IncidenceCategory.mono_iff_domIdeal_eq_empty`, `CategoryTheory.IncidenceCategory.epi_iff_imgIdeal_eq_univ`: characterizations of monomorphisms and epimorphisms via domain and image ideals.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Szczesny 2011](https://doi.org/10.1016/j.jpaa.2010.04.020), *Incidence categories*


### Symmetric Monoidal Structure on Incidence Categories

`PaperLib.CategoryTheory.ProtoExact.IncidenceMonoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/IncidenceMonoidal.lean) · 58 public theorems · 11 definitions · 1,322 lines

This module equips the incidence category `CategoryTheory.IncidenceCategory F` of any poset family `F : CategoryTheory.IncidencePosetFamily` with its canonical symmetric monoidal structure given by disjoint union of posets `F.sum` and monoidal unit `⟨F.empty⟩`.

**Main declarations**

- `CategoryTheory.IncidenceCategory.isLowerSet_sum_preimage`, `CategoryTheory.IncidenceCategory.sum_preimage_compl`, `CategoryTheory.IncidenceCategory.sumConvexSubEquiv`, `CategoryTheory.IncidenceCategory.clopenSumOrderIso`: order-theoretic and convex-subposet identifications for disjoint unions and clopen order ideals.
- `CategoryTheory.IncidencePosetFamily.clopenSumIso`, `CategoryTheory.IncidencePosetFamily.HasAdmissibleClopenDecomp`, `CategoryTheory.IncidencePosetFamily.hasAdmissibleClopenDecomp_ofFull`: admissibility of decompositions of a poset into complementary order ideals.
- `CategoryTheory.IncidenceCategory.tensorObj`, `CategoryTheory.IncidenceCategory.tensorUnit`, `CategoryTheory.IncidenceCategory.tensorHom`, `CategoryTheory.IncidenceCategory.associator`, `CategoryTheory.IncidenceCategory.leftUnitor`, `CategoryTheory.IncidenceCategory.rightUnitor`, `CategoryTheory.IncidenceCategory.braiding`: disjoint-union tensor product and structural isomorphisms in `IncidenceCategory F`.
- `CategoryTheory.IncidenceCategory.instMonoidalCategory`, `CategoryTheory.IncidenceCategory.instSymmetricCategory`: canonical `MonoidalCategory` and `SymmetricCategory` instances on `IncidenceCategory F`.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Szczesny 2011](https://doi.org/10.1016/j.jpaa.2010.04.020), *Incidence categories*


### Binormal and Proto-Abelian Categories

`PaperLib.CategoryTheory.ProtoExact.ProtoAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/ProtoExact/ProtoAbelian.lean) · 47 public theorems · 19 definitions · 920 lines

This module develops binormal categories, strict (normal) monomorphisms and epimorphisms, and the comparison between André proto-abelian categories and Dyckerhoff–Kapranov proto-abelian categories.

**Main declarations**

- `CategoryTheory.IsBinormal`: predicate expressing that a category with zero morphisms is both a normal mono category (`IsNormalMonoCategory`) and a normal epi category (`IsNormalEpiCategory`).
- `CategoryTheory.StrictMono`, `CategoryTheory.StrictEpi`: the morphism properties of normal monomorphisms and normal epimorphisms.
- `CategoryTheory.IsProtoAbelianAndre`: André's definition of a proto-abelian category via zero kernel/cokernel detection `(PA1)` and stability of strict epimorphisms under pullback along strict monomorphisms and of strict monomorphisms under pushout along strict epimorphisms `(PA2)`.
- `CategoryTheory.IsProtoAbelianPullback`: the pullback/pushout formulation of proto-abelianness requiring pullbacks of strict monomorphisms and pushouts of strict epimorphisms along arbitrary morphisms together with `(PA2)`.
- `CategoryTheory.IsProtoAbelianDK`, `CategoryTheory.IsProtoAbelianDK.protoExactStructure`: Dyckerhoff–Kapranov's definition of a proto-abelian category as a pointed category in which all monomorphisms and epimorphisms form a proto-exact structure.
- `CategoryTheory.IsProtoAbelianDK.isNormalMonoCategory`, `CategoryTheory.IsProtoAbelianDK.isNormalEpiCategory`, `CategoryTheory.IsProtoAbelianDK.isBinormal`: every Dyckerhoff–Kapranov proto-abelian category is binormal.
- `CategoryTheory.IsProtoAbelianAndre.protoExactStructure`, `CategoryTheory.IsProtoAbelianPullback.protoExactStructure`: every André proto-abelian category carries a canonical proto-exact structure whose admissible monomorphisms and epimorphisms are `StrictMono C` and `StrictEpi C`.
- `CategoryTheory.isProtoAbelianDK_iff_isProtoAbelianPullback`, `CategoryTheory.isProtoAbelianAndre_iff_isProtoAbelianDK_of_pa1`, `CategoryTheory.IsProtoAbelianAndre.protoExactStructure_eq_dk`: sharp equivalences between the proto-abelian notions in the presence of binormality, kernels, cokernels, and `(PA1)`, together with coincidence of the induced proto-exact structures.
- `CategoryTheory.isProtoAbelianDK_of_abelian`, `CategoryTheory.isProtoAbelianPullback_of_abelian`, `CategoryTheory.isProtoAbelianAndre_of_abelian`: canonical realization on every abelian category.

**Sources**: [Dyckerhoff & Kapranov 2019](https://doi.org/10.1007/978-3-030-27124-4), *Higher Segal Spaces*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [André 2009](https://doi.org/10.1142/s179374420900002x), *Slope filtrations*


