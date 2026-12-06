# Monoidal — TangentCategory – YangBaxterDimension

Area `PaperLib.CategoryTheory.Monoidal` of DeepMind's PaperLib: 178 modules, 8,077 public theorems, 2,872 definitions. This file is part 3 of 3 (27 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TangentCategory/AdditiveBundle` | 35 | Additive Bundles in a Category |
| `TangentCategory/AnchoredBundle` | 110 | Anchored Bundles and Prolongations in Tangent Categories |
| `TangentCategory/Basic` | 65 | Tangent Categories and Cartesian Tangent Categories |
| `TangentCategory/DifferentialBundle` | 105 | Differential Bundles and Pre-Differential Bundles in Tangent Categories |
| `TangentCategory/DisplayDifferentialBundle` | 99 | Display Differential Bundles, Pullbacks, and the Dual Bundle Category |
| `TangentCategory/DisplaySystem` | 58 | Tangent Display Systems and Tangent Submersions |
| `TangentCategory/Functor` | 24 | Tangent Functors and Tangent Natural Transformations |
| `TangentCategory/HilbertReverseTangent` | 14 | Reverse Tangent Category Structure on Finite-Dimensional Real Hilbert Spaces |
| `TangentCategory/HilbertTangent` | 43 | Finite-Dimensional Real Hilbert Spaces as a Tangent, Dagger, and Reverse Derivative Category |
| `TangentCategory/InfinitesimalObject` | 57 | Infinitesimal Objects in Symmetric Monoidal Categories |
| `TangentCategory/InfinitesimalObjectExamples` | 16 | Concrete Examples and Rigidity for Infinitesimal Objects |
| `TangentCategory/Lift` | 51 | Lifts for the Tangent Weak Comonad |
| `TangentCategory/NonSingularFunctor` | 35 | Non-Singular Equalizer Endofunctor on Lifts and Monad Refutation |
| `TangentCategory/NonSingularLift` | 33 | Non-Singular Lifts in Tangent Categories |
| `TangentCategory/Preadditive` | 29 | Discrete and Preadditive Cartesian Tangent Categories |
| `TangentCategory/ReverseTangentCategory` | 20 | Reverse Tangent Categories, Dual Functor Involution, and Discrete Instances |
| `TraceClass` | 55 | Trace-Class Morphisms and Nuclear Objects in Closed Symmetric Monoidal Categories |
| `Traced` | 20 | Traced Symmetric Monoidal Categories, Compact Closed Uniqueness, and Conway Operators |
| `Transparent` | 77 | Double Braiding, Braided Centralizers, Transparent Objects, and the Müger Center |
| `UnitsObj` | 59 | Slice Base-Change Descent and Internal Group Objects of Two-Sided Units |
| `WittGroup/Basic` | 61 | The Witt Group of a Rigid Braided Monoidal Category |
| `WittGroup/Ring` | 18 | The Witt Ring of a Rigid Symmetric Monoidal Category |
| `WittGroup/SemiRing` | 80 | The Characteristic-Free Witt Semi-Ring and Skew-Symmetric Bilinear Forms |
| `WittGroup/Semisimple` | 21 | Classification of Quadratic Objects and the Witt Group of a Braided Fusion Category |
| `WittGroup/SemisimpleRing` | 33 | The Witt Ring of a Symmetric Fusion Category via the Grothendieck Ring Modulo 2 |
| `WittGroup/SimpleScalars` | 35 | Braided Evaluation Scalars, Symmetric Simple Classes, and Orthogonal Splitting |
| `YangBaxterDimension` | 85 | Categorical Yang–Baxter Equations, Braid Representations, Rigid Duals, and Quantum Dimensions |

### Additive Bundles in a Category

`PaperLib.CategoryTheory.Monoidal.TangentCategory.AdditiveBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/AdditiveBundle.lean) · 35 public theorems · 7 definitions · 393 lines

This module formalizes **additive bundles** (commutative monoid objects in slice categories represented via chosen self-pullbacks) following Rosický (1984) and Cockett–Cruttwell (2014).

**Main declarations**

- `CategoryTheory.AdditiveBundle`: an additive bundle `(total, base, proj, zero, two, fst, snd, add)` over a base object in a category `C`.
- `CategoryTheory.AdditiveBundle.fiberAdd`, `CategoryTheory.AdditiveBundle.fiberAddCommMonoid`: fiberwise addition on `{ f : W ⟶ B.total // f ≫ B.proj = b }` and its `AddCommMonoid` structure.
- `CategoryTheory.AdditiveBundle.ofHasPullback`: constructor from a chosen `[HasPullback proj proj]` instance.
- `CategoryTheory.AdditiveBundle.Hom`, `CategoryTheory.AdditiveBundle.instCategory`, `CategoryTheory.AdditiveBundle.totalFunctor`, `CategoryTheory.AdditiveBundle.baseFunctor`: additive bundle morphisms, the category `AdditiveBundle C`, and its forgetful functors.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Rosický 1984](https://openalex.org/W2528926815), *Abstract tangent functors*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*


### Anchored Bundles and Prolongations in Tangent Categories

`PaperLib.CategoryTheory.Monoidal.TangentCategory.AnchoredBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/AnchoredBundle.lean) · 110 public theorems · 26 definitions · 1,283 lines

This module formalizes **anchored bundles**, their morphisms and category structure, canonical tangent and trivial anchored bundle constructions, **first and second prolongations** (together with the generalized lift and the two canonical lift structures on the first prolongation), and explicit positive and negative sharpness witnesses in `AddCommGrpCat.{u}`, following Mackenzie (2005) and MacAdam (Ch. 3, §3.4).

**Main declarations**

- `PaperLib.CategoryTheory.TangentCategory.AnchoredBundle`, `AnchoredBundle.anchorHom`, `AnchoredBundle.zero_anchor`: anchored bundles `(A, anchor)` over a differential bundle, viewing the anchor as a differential bundle morphism over `𝟙 base`, and zero-section compatibility.
- `PaperLib.CategoryTheory.TangentCategory.AnchoredBundle.Hom`, `AnchoredBundle.instCategory`, `AnchoredBundle.toDifferentialBundleFunctor`, `AnchoredBundle.totalFunctor`, `AnchoredBundle.baseFunctor`: anchored bundle morphisms, the category `AnchoredBundle C`, and its forgetful functors (`toDifferentialBundleFunctor` and `totalFunctor` are faithful and reflect isomorphisms).
- `PaperLib.CategoryTheory.TangentCategory.tangentAnchoredBundle`, `PaperLib.CategoryTheory.TangentCategory.tangentAnchoredBundleFunctor`, `PaperLib.CategoryTheory.TangentCategory.trivialAnchorBundle`, `PaperLib.CategoryTheory.TangentCategory.trivialAnchorFunctor`, `PaperLib.CategoryTheory.TangentCategory.baseAdjTangentAnchoredBundle`: canonical tangent and trivial anchored bundles, their fully faithful embeddings into `AnchoredBundle C`, and the reflection adjunction `AnchoredBundle.baseFunctor C ⊣ tangentAnchoredBundleFunctor C`.
- `PaperLib.CategoryTheory.TangentCategory.FirstProlongation`, `FirstProlongation.lift`, `FirstProlongation.map`, `FirstProlongation.genLift`, `FirstProlongation.liftOne`, `FirstProlongation.liftTwo`, `FirstProlongation.genLift_liftOne`, `PaperLib.CategoryTheory.TangentCategory.SecondProlongation`, `SecondProlongation.lift`, `SecondProlongation.map`, `PaperLib.CategoryTheory.TangentCategory.tangentFirstProlongation`, `PaperLib.CategoryTheory.TangentCategory.tangentSecondProlongation`: first and second `T`-pullback prolongations, induced prolongation maps, the generalized lift `genLift`, the two canonical lifts `liftOne` and `liftTwo` on the first prolongation, and canonical prolongations of `tangentAnchoredBundle X`.
- `PaperLib.CategoryTheory.TangentCategory.intTangentAnchoredBundle`, `PaperLib.CategoryTheory.TangentCategory.intTangentFirstProlongation`, `PaperLib.CategoryTheory.TangentCategory.intTangentSecondProlongation`, `PaperLib.CategoryTheory.TangentCategory.intTangentAnchoredBundle_nontrivial`, `PaperLib.CategoryTheory.TangentCategory.not_anchor_comm_proj_zero_intTangentAnchoredBundle`, `PaperLib.CategoryTheory.TangentCategory.zero_anchor_lift_comm_not_anchor_proj`: universe-polymorphic non-degenerate positive witness (with inhabited first and second prolongations) and sharpness witnesses in `AddCommGrpCat.{u}`.

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Burke & Cockett 2019](https://doi.org/10.48550/arxiv.1904.06594), *Involution algebroids: a generalisation of Lie algebroids for tangent categories*; [Martínez 2007](https://doi.org/10.3842/sigma.2007.050), *Lie Algebroids in Classical Mechanics and Optimal Control*; [de León, Marrero & Martínez 2005](https://doi.org/10.1088/0305-4470/38/24/r01), *Lagrangian submanifolds and dynamics on Lie algebroids*


### Tangent Categories and Cartesian Tangent Categories

`PaperLib.CategoryTheory.Monoidal.TangentCategory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/Basic.lean) · 65 public theorems · 11 definitions · 703 lines

This module formalizes **tangent categories** (**TC.1**–**TC.3**) and **Cartesian tangent categories** following Rosický (1984) and Cockett–Cruttwell (2014), using diagrammatic composition order `≫` and `PaperLib.CategoryTheory.Functor.iter`.

**Main declarations**

- `CategoryTheory.isPullback_map_of_preservesWidePullback`: bridge from preserving wide pullbacks indexed by `Fin 2` to preserving binary self-pullback squares.
- `CategoryTheory.TangentCategory`: tangent category structure `(T, p, zero, T₂, π₀, π₁, add, ℓ, c)` with finite-pullback preservation (`preservesWidePullback`) and universal lift `isPullback_μ`.
- `CategoryTheory.TangentCategory.additiveBundle`, `CategoryTheory.TangentCategory.appliedAdditiveBundle`, `CategoryTheory.TangentCategory.cBundleIso`, `CategoryTheory.TangentCategory.ellBundleHom`, `CategoryTheory.TangentCategory.μ`: additive bundle packaging of `T` and `T(p)`, flip isomorphism `c`, vertical lift bundle map `ℓ`, and universal lift morphism `μ`.
- `CategoryTheory.CartesianTangentCategory`: Cartesian tangent categories and product comparison compatibility (`isIso_prodComparison_T₂`, `preservesFiniteProducts_T₂`, `p_prodComparison`, `zero_prodComparison`, `ℓ_prodComparison`, `c_prodComparison`, `add_prodComparison`).

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Rosický 1984](https://openalex.org/W2528926815), *Abstract tangent functors*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*


### Differential Bundles and Pre-Differential Bundles in Tangent Categories

`PaperLib.CategoryTheory.Monoidal.TangentCategory.DifferentialBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/DifferentialBundle.lean) · 105 public theorems · 25 definitions · 931 lines

This module formalizes **pre-differential bundles** (lifts equipped with a chosen splitting of the canonical natural idempotent `e = p ∘ λ`) and **differential bundles** (non-singular pre-differential bundles admitting `T`-pullback powers of the bundle projection) in a tangent category `C`, following Cockett–Cruttwell (2018) and MacAdam (Ch. 2, §2.4).

**Main declarations**

- `CategoryTheory.TangentCategory.PreDifferentialBundle`, `total`, `liftMap`, `Hom`, `Hom.baseHom`, `Hom.proj_comm`, `Hom.zero_comm`, `Hom.existsUnique_baseHom`, `instCategory`, `toLiftFunctor`, `totalFunctor`, `baseFunctor`: pre-differential bundles, their morphisms, the unique induced base map, the category `PreDifferentialBundle C`, and its forgetful functors.
- `CategoryTheory.TangentCategory.DifferentialBundle`, `instIsNonSingular`, `preserves_two`, `zero_liftMap`, `liftMap_map_proj`, `Hom`, `instCategory`, `toPreDifferentialBundleFunctor`, `toLiftFunctor`, `totalFunctor`, `baseFunctor`: differential bundles, their categories, forgetful functors, and core structural identities.
- `CategoryTheory.TangentCategory.tangentDifferentialBundle`, `tangentDifferentialBundleFunctor`, `trivialDifferentialBundle`, `trivialDifferentialBundleFunctor`: canonical tangent and trivial (zero-rank) differential bundles and their functoriality.
- `CategoryTheory.TangentCategory.intTangentDifferentialBundle`, `intTangentDifferentialBundle_nontrivial`, `zeroPreDifferentialBundleInt`, `not_isNonSingular_zeroPreDifferentialBundleInt`, `not_exists_differentialBundle_zeroPreDifferentialBundleInt`, `not_exists_differentialBundle_zeroLiftInt`: universe-polymorphic non-degenerate positive witness and singular pre-differential bundle sharpness witness in `AddCommGrpCat.{u}`.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Cockett & Cruttwell 2016](https://doi.org/10.48550/arxiv.1606.08379), *Differential bundles and fibrations for tangent categories*; [MacAdam 2021](https://doi.org/10.1007/s10485-020-09617-7), *Vector Bundles and Differential Bundles in the Category of Smooth Manifolds*; [Ching 2024](https://doi.org/10.1007/s10485-024-09786-9), *A Characterization of Differential Bundles in Tangent Categories*


### Display Differential Bundles, Pullbacks, and the Dual Bundle Category

`PaperLib.CategoryTheory.Monoidal.TangentCategory.DisplayDifferentialBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/DisplayDifferentialBundle.lean) · 99 public theorems · 38 definitions · 1,460 lines

This module formalizes **display differential bundles** ($\mathrm{DBun}_D(C)$), **pullbacks of display differential bundles**, and the **dual category of display differential bundles** ($\mathrm{DBun}_D^\circ(C)$) relative to a tangent display system `D` in a tangent category `C`, following Cockett–Cruttwell (2018) and Cruttwell–Lemay (2024). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.Hom`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.instCategory`, and forgetful functors (`DisplayDifferentialBundle.toPreDifferentialBundleFunctor`, `toLiftFunctor`, `totalFunctor`, `baseFunctor`).
- `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.toDifferentialBundle`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.toDifferentialBundleFunctor`, `PaperLib.CategoryTheory.TangentCategory.tangentDisplayDifferentialBundle`, `PaperLib.CategoryTheory.TangentCategory.tangentDisplayDifferentialBundleFunctor`, `PaperLib.CategoryTheory.TangentCategory.trivialDisplayDifferentialBundle`, `PaperLib.CategoryTheory.TangentCategory.trivialDisplayDifferentialBundleFunctor`.
- `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pbObj`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pullback`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pullbackZero`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pullbackLift`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pullbackMap`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pullbackLiftHom`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pullbackIdIso`.
- `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.Hom`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.Hom.ofProjComm`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.compLift`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.instCategory`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.baseFunctor`.

**Main results**

- `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.ext`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.hom_ext`, and faithfulness, fullness, and isomorphism reflection of the forgetful functors to pre-differential bundles, lifts, and total objects.
- `PaperLib.CategoryTheory.TangentCategory`: `hasWidePullback_of_isTangentDisplayClass`, `preservesWidePullback_of_isTangentDisplayClass`, `DisplayDifferentialBundle.zero_liftMap`, `DisplayDifferentialBundle.liftMap_map_proj`, `tangentDisplayDifferentialBundleFunctor_comp_baseFunctor`, `trivialDisplayDifferentialBundleFunctor_comp_baseFunctor`.
- `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.isPullback_pb`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pbFst_mem`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.preserves_pb`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.pullbackLift_coassoc`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.isNonSingular_pullback`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.existsUnique_pullbackLiftHom`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.instIsIsoPullbackMap`.
- `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.Hom.back_proj`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.Hom.back_zero`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.pullback_eq`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.Hom.ext`.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Cockett & Cruttwell 2016](https://doi.org/10.48550/arxiv.1606.08379), *Differential bundles and fibrations for tangent categories*; [Cruttwell & Lemay 2023](https://doi.org/10.48550/arxiv.2308.01131), *Reverse Tangent Categories*


### Tangent Display Systems and Tangent Submersions

`PaperLib.CategoryTheory.Monoidal.TangentCategory.DisplaySystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/DisplaySystem.lean) · 58 public theorems · 7 definitions · 898 lines

This module formalizes **weak pullbacks**, **weak `T`-pullbacks**, **tangent submersions**, and **tangent display systems** (including **retractive** and **proper** display systems) in a tangent category under standard Lean axioms, following Cockett–Cruttwell (2018) and Adámek–Hébert–Sousa (2009).

**Main definitions**

- `CategoryTheory.TangentCategory.IsWeakPullback`: weak pullback squares (`CommSq` admitting at least one lift from every cone).
- `CategoryTheory.IsWeakTPullback`: weak `T`-pullback squares (weak pullbacks preserved by every iterate `iter T n`).
- `CategoryTheory.IsTangentSubmersion`: tangent submersions `f : A ⟶ B` (whose `p`-naturality square is a weak `T`-pullback), together with `CategoryTheory.IsTangentSubmersion.morphismProperty`.
- `CategoryTheory.IsTangentDisplayClass`: tangent display systems (classes `D : MorphismProperty C` closed under `T`, admitting pullbacks, stable under base change, and `T`-stable under reindexing), together with `CategoryTheory.IsTangentDisplayClass.IsRetractive` and `CategoryTheory.IsTangentDisplayClass.IsProper`.

**Main results**

- Closure of weak pullbacks and weak `T`-pullbacks under transposition, horizontal/vertical pasting, left cancellation against jointly monic pairs or pullbacks, split-epimorphism comparison (`CategoryTheory.TangentCategory.IsWeakPullback.isSplitEpi_lift`), retracts, and square isomorphisms.
- Closure of tangent submersions under identities, composition, isomorphisms, retracts, `T`-pullbacks, and `T.map`, yielding `CategoryTheory.IsTangentDisplayClass.ofTangentSubmersion`.
- Concrete non-vacuous witnesses: `CategoryTheory.IsTangentDisplayClass.isomorphisms`, `CategoryTheory.IsTangentDisplayClass.ofDiscrete`, `CategoryTheory.IsTangentDisplayClass.ofPreadditiveCartesian` (characterizing tangent submersions as split epimorphisms), and `CategoryTheory.IsTangentDisplayClass.addCommGrpCat` with strict separation witnesses `CategoryTheory.not_isIso_addCommGrpCat_p`, `CategoryTheory.IsTangentDisplayClass.not_isProper_isomorphisms_addCommGrpCat`, and `CategoryTheory.not_isTangentSubmersion_addCommGrpCat_two_smul`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Cockett & Cruttwell 2016](https://doi.org/10.48550/arxiv.1606.08379), *Differential bundles and fibrations for tangent categories*; [Adámek & Velebil 2008](https://doi.org/10.70930/tac/1l2a3egp), *Analytic functors and weak pullbacks*; [Adámek, Hébert & Sousa 2009](https://doi.org/10.1007/s10485-008-9153-4), *The Orthogonal Subcategory Problem and the Small Object Argument*


### Tangent Functors and Tangent Natural Transformations

`PaperLib.CategoryTheory.Monoidal.TangentCategory.Functor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/Functor.lean) · 24 public theorems · 9 definitions · 538 lines

This module formalizes **tangent functors** (lax, strong, strict, and Cartesian), their composition, and **tangent natural transformations** following Rosický (1984) and Cockett–Cruttwell (2014).

**Main declarations**

- `CategoryTheory.TangentFunctor`: lax tangent functors `(F, α)` between tangent categories, with induced fibered-square comparison `CategoryTheory.TangentFunctor.α₂`, compatibility `CategoryTheory.TangentFunctor.map_μ` with `μ`, identity `CategoryTheory.TangentFunctor.id`, composition `CategoryTheory.TangentFunctor.comp`, and the canonical tangent endofunctor `CategoryTheory.TangentFunctor.ofTangent`.
- `CategoryTheory.IsStrongTangentFunctor`, `CategoryTheory.IsStrictTangentFunctor`, `CategoryTheory.IsCartesianTangentFunctor`: strong, strict, and Cartesian tangent functors, including closure under identity and composition, strength of `CategoryTheory.TangentFunctor.ofTangent`, and invertibility of `α₂` for strong tangent functors.
- `CategoryTheory.TangentNatTrans`, `CategoryTheory.TangentNatTrans.instCategoryTangentFunctor`: tangent natural transformations and the category structure on `TangentFunctor C D`.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Rosický 1984](https://openalex.org/W2528926815), *Abstract tangent functors*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*


### Reverse Tangent Category Structure on Finite-Dimensional Real Hilbert Spaces

`PaperLib.CategoryTheory.Monoidal.TangentCategory.HilbertReverseTangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/HilbertReverseTangent.lean) · 14 public theorems · 12 definitions · 1,129 lines

Constructs the Hilbert-space orthogonal dual bundle functor `hilbDualFun`, proves pullback invertibility `isIso_hilbDualFun_pullbackMap_back`, establishes strict involutivity `dualBundle_dualBundle`, constructs the unit and counit natural isomorphisms `unitIso` and `counitIso`, and equips `PaperLib.CategoryTheory.FinHilbCat.{u}` (with tangent submersions) with the canonical `ReverseTangentCategory` instance `instReverseTangentCategory` (following Cruttwell–Lemay, 2024). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.FinHilbCat.dualBundle`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualMap`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualFun`: orthogonal dual display bundle and functor to dual differential bundles on `FinHilbCat.{u}`.
- `PaperLib.CategoryTheory.FinHilbCat.unitIso`, `PaperLib.CategoryTheory.FinHilbCat.counitIso`, `PaperLib.CategoryTheory.FinHilbCat.instReverseTangentCategory`: unit and counit natural isomorphisms and canonical reverse tangent category structure on `FinHilbCat.{u}`.

**Main results**

- `PaperLib.CategoryTheory.FinHilbCat.dualBundle_base`, `PaperLib.CategoryTheory.FinHilbCat.dualBundle_total`, `PaperLib.CategoryTheory.FinHilbCat.dualBundle_proj`, `PaperLib.CategoryTheory.FinHilbCat.dualBundle_zero`: projection, zero-section, base, and total space identities for `dualBundle`.
- `PaperLib.CategoryTheory.FinHilbCat.hilbDualMap_baseMap`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualMap_back_f`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualMap_id`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualMap_comp`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualFun_obj`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualFun_map_baseMap`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualFun_map_back_f`, `PaperLib.CategoryTheory.FinHilbCat.hilbDualFun_comp_baseFunctor`: functoriality, explicit backward morphism formulas, and base-functor compatibility of `hilbDualFun`.
- `PaperLib.CategoryTheory.FinHilbCat.isIso_hilbDualFun_pullbackMap_back`, `PaperLib.CategoryTheory.FinHilbCat.dualBundle_dualBundle`: pullback invertibility and strict involutivity of `dualBundle`.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Cruttwell & Lemay 2023](https://doi.org/10.48550/arxiv.2308.01131), *Reverse Tangent Categories*; [Cockett & Cruttwell 2016](https://doi.org/10.48550/arxiv.1606.08379), *Differential bundles and fibrations for tangent categories*


### Finite-Dimensional Real Hilbert Spaces as a Tangent, Dagger, and Reverse Derivative Category

`PaperLib.CategoryTheory.Monoidal.TangentCategory.HilbertTangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/HilbertTangent.lean) · 43 public theorems · 23 definitions · 653 lines

Constructs `PaperLib.CategoryTheory.FinHilbCat` as the full subcategory of `TauCeti.HilbertCat.{0, u} ℝ` consisting of finite-dimensional real Hilbert spaces, its Cartesian monoidal structure via orthogonal `L²` direct sums, its compatible Cartesian left-additive structure over the inherited preadditive structure, explicit pullbacks via kernel submodules, the Hilbert-space adjoint dagger involution `DaggerCategory`, the canonical `CartesianReverseDerivativeCategory` structure with linear reverse derivative `linRevDeriv f = snd A B ≫ f†` and `linearDagger f = f†`, and the canonical tangent category, proper display system, and non-singularity characterization. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.isFinDimHilbert`, `PaperLib.CategoryTheory.FinHilbCat`, `PaperLib.CategoryTheory.FinHilbCat.of`, `PaperLib.CategoryTheory.FinHilbCat.space`, `PaperLib.CategoryTheory.FinHilbCat.unitObj`, `PaperLib.CategoryTheory.FinHilbCat.toHilbertCat`, `PaperLib.CategoryTheory.FinHilbCat.ofCLM`, `PaperLib.CategoryTheory.FinHilbCat.ofMatrix`: full subcategory of finite-dimensional real Hilbert spaces and continuous linear / matrix morphisms.
- `PaperLib.CategoryTheory.FinHilbCat.prodObj`, `PaperLib.CategoryTheory.FinHilbCat.fstCLM`, `PaperLib.CategoryTheory.FinHilbCat.sndCLM`, `PaperLib.CategoryTheory.FinHilbCat.pairCLM`, `PaperLib.CategoryTheory.FinHilbCat.terminalLimitCone`, `PaperLib.CategoryTheory.FinHilbCat.binaryProductLimitCone`, `PaperLib.CategoryTheory.FinHilbCat.instCartesianMonoidalCategory`, `PaperLib.CategoryTheory.FinHilbCat.instCartesianLeftAdditiveCategory`: orthogonal `L²` Cartesian products and diamond-free left-additive structure.
- `PaperLib.CategoryTheory.FinHilbCat.pullbackSubmodule`, `PaperLib.CategoryTheory.FinHilbCat.pullbackObj`, `PaperLib.CategoryTheory.FinHilbCat.pullbackFst`, `PaperLib.CategoryTheory.FinHilbCat.pullbackSnd`, `PaperLib.CategoryTheory.FinHilbCat.instHasPullbacks`: explicit pullbacks via kernel submodules.
- `PaperLib.CategoryTheory.FinHilbCat.instDaggerCategory`, `PaperLib.CategoryTheory.FinHilbCat.linRevDeriv`, `PaperLib.CategoryTheory.FinHilbCat.instCartesianReverseDerivativeCategory`: Hilbert-space adjoint dagger category and canonical Cartesian reverse derivative category structure.
- `PaperLib.CategoryTheory.FinHilbCat.instTangentCategory`, `PaperLib.CategoryTheory.FinHilbCat.instIsTangentDisplayClass`, `PaperLib.CategoryTheory.FinHilbCat.instIsProper`: preadditive Cartesian tangent structure and proper tangent display system.

**Main results**

- `PaperLib.CategoryTheory.FinHilbCat.hom_ext_apply`, `PaperLib.CategoryTheory.FinHilbCat.hom_ext`, `PaperLib.CategoryTheory.FinHilbCat.tensorObj_inner_apply`: morphism extensionality and orthogonal inner-product decomposition.
- `PaperLib.CategoryTheory.FinHilbCat.pullback_comm`, `PaperLib.CategoryTheory.FinHilbCat.toHilbertCat_map_dagger`, `PaperLib.CategoryTheory.FinHilbCat.dagger_hom`, `PaperLib.CategoryTheory.FinHilbCat.pullback_fst_snd_dagger_sum`: pullback commutativity, Hilbert-space adjoint identities, and orthogonal pullback projection identity.
- `PaperLib.CategoryTheory.FinHilbCat.dagger_fst`, `PaperLib.CategoryTheory.FinHilbCat.dagger_snd`, `PaperLib.CategoryTheory.FinHilbCat.dagger_inlCart`, `PaperLib.CategoryTheory.FinHilbCat.dagger_inrCart`, `PaperLib.CategoryTheory.FinHilbCat.dagger_lift`, `PaperLib.CategoryTheory.FinHilbCat.dagger_tensorHom`, `PaperLib.CategoryTheory.FinHilbCat.dagger_toUnit`: dagger identities for Cartesian projections, injections, pairing, tensor products, and terminal maps.
- `PaperLib.CategoryTheory.FinHilbCat.linRevDeriv_def`, `PaperLib.CategoryTheory.FinHilbCat.revDeriv_eq_linRevDeriv`, `PaperLib.CategoryTheory.FinHilbCat.linearDagger_eq_dagger`: definitional unfolding of `linRevDeriv` and identification of the reverse-derivative linear dagger with the Hilbert-space adjoint.
- `PaperLib.CategoryTheory.FinHilbCat.splitIdemp_coassoc`, `PaperLib.CategoryTheory.FinHilbCat.liftMap_eq_ofPreadditiveCartesian`, `PaperLib.CategoryTheory.FinHilbCat.isNonSingular_lift_splitIdemp`: split-idempotent characterization of display differential bundles and non-singular lifts.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Cruttwell & Lemay 2023](https://doi.org/10.48550/arxiv.2308.01131), *Reverse Tangent Categories*; [Cockett, Cruttwell, Gallagher et al. 2020](https://doi.org/10.4230/lipics.csl.2020.18), *Reverse Derivative Categories*; [Cockett & Cruttwell 2016](https://doi.org/10.48550/arxiv.1606.08379), *Differential bundles and fibrations for tangent categories*


### Infinitesimal Objects in Symmetric Monoidal Categories

`PaperLib.CategoryTheory.Monoidal.TangentCategory.InfinitesimalObject` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/InfinitesimalObject.lean) · 57 public theorems · 27 definitions · 1,161 lines

This module formalizes **infinitesimal objects** (**IO.1**–**IO.5**) in a symmetric monoidal category following Cockett–Cruttwell (2014) and MacAdam (2023), together with their universal pushout-power and colift API, iterated tensor-left colimit coherence, and the trivial unit witness. Concrete non-trivial `ModuleCat.{u} R` and `Type u` rigidity witnesses are developed in `PaperLib.CategoryTheory.Monoidal.TangentCategory.InfinitesimalObjectExamples`.

**Main declarations**

- `CategoryTheory.pushoutPower`, `CategoryTheory.pushoutCopair`, `CategoryTheory.pushoutSwap`, `CategoryTheory.pushoutAddLeft`, `CategoryTheory.pushoutAddRight`, `CategoryTheory.tensorRightCopair`, `CategoryTheory.tensorLeftCopair`: `n`-fold pushout powers `D(n)` of a pointed object `zero : 𝟙_ C ⟶ D` and their binary/ternary universal operations.
- `CategoryTheory.InfinitesimalObject`: structure packaging `(D, zero, counit, mul, coadd)` satisfying **IO.1**–**IO.5** and tensor-right preservation of pushout powers and the universal colift coequalizer.
- `CategoryTheory.InfinitesimalObject.colift`, `CategoryTheory.InfinitesimalObject.isPushout_colift`, `CategoryTheory.InfinitesimalObject.isPushoutOfIsColimitColift`, `CategoryTheory.InfinitesimalObject.mul_counit`: universal colift morphism `D ⊗ D ⟶ D(2)`, its equivalence with a pushout square, and multiplicativity of the counit.
- `CategoryTheory.tensorPower`, `CategoryTheory.iterTensorLeftIso`, `CategoryTheory.tensorLeftTensorRightIso`, `CategoryTheory.isColimitIterTensorLeftOfRight`, `CategoryTheory.InfinitesimalObject.isColimitIterTensorLeftWidePushout`, `CategoryTheory.InfinitesimalObject.isColimitIterTensorLeftColift`: iterated tensor-left monoidal coherence and colimit preservation for `D⊗^k ⊗ (-)` and `(-) ⊗ Y`.
- `CategoryTheory.InfinitesimalObject.unit`, `CategoryTheory.InfinitesimalObject.unit_isIso_zero`: trivial infinitesimal object on the monoidal unit `𝟙_ C`.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*; [Leung 2017](https://doi.org/10.70930/tac/4fxr6zrg), *Classifying Tangent Structures using Weil Algebras*; [Garner 2018](https://doi.org/10.1016/j.aim.2017.10.039), *An embedding theorem for tangent categories*


### Concrete Examples and Rigidity for Infinitesimal Objects

`PaperLib.CategoryTheory.Monoidal.TangentCategory.InfinitesimalObjectExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/InfinitesimalObjectExamples.lean) · 16 public theorems · 5 definitions · 461 lines

This module constructs concrete non-trivial infinitesimal objects in `ModuleCat.{u} R` for any commutative ring `R`, proves non-degeneracy and strict idempotency over nontrivial rings, and establishes the rigidity of infinitesimal objects in `Type u` (every infinitesimal object in `Type u` has a subsingleton underlying type and an isomorphism zero section).

**Main definitions**

- `CategoryTheory.moduleCatZero`, `CategoryTheory.moduleCatCounit`, `CategoryTheory.moduleCatMul`, `CategoryTheory.moduleCatCoadd`, `CategoryTheory.moduleCatInfinitesimalObject`: non-trivial infinitesimal object structure on `ModuleCat.of R (R × R)` for any commutative ring `R`.

**Main results**

- `CategoryTheory.not_isIso_moduleCatInfinitesimalObject_zero`, `CategoryTheory.moduleCatInfinitesimalObject_counit_zero_ne_id`: non-degeneracy and strict idempotency of `counit ≫ zero` over any nontrivial commutative ring `R`.
- `CategoryTheory.subsingleton_of_infinitesimalObject_type`, `CategoryTheory.isIso_zero_of_infinitesimalObject_type`: rigidity of infinitesimal objects in `Type u`.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*; [Leung 2017](https://doi.org/10.70930/tac/4fxr6zrg), *Classifying Tangent Structures using Weil Algebras*; [Garner 2018](https://doi.org/10.1016/j.aim.2017.10.039), *An embedding theorem for tangent categories*


### Lifts for the Tangent Weak Comonad

`PaperLib.CategoryTheory.Monoidal.TangentCategory.Lift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/Lift.lean) · 51 public theorems · 24 definitions · 1,236 lines

This module develops **lifts** (associative coalgebras for the tangent weak comonad `(T, ℓ)`) in a tangent category `C`, their canonical natural idempotent `e = p ∘ λ`, creation of `T`-limits in `Lift C`, and the induced tangent category structure on `Lift C`, following Rosický (1984), Grabowski–Rotkiewicz (2009), Wisbauer (2013), and Cockett–Cruttwell (2014).

**Main declarations**

- `CategoryTheory.TangentCategory.weakComonad`: the tangent weak comonad `(T, ℓ)` on any tangent category `C`.
- `CategoryTheory.TangentCategory.Lift`: the category `(weakComonad C).Coalgebra` of lifts in `C`, with forgetful functor `Lift.forget`, free lift functor `Lift.free`, canonical coalgebra natural transformation `Lift.lambdaNat`, trivial lifts `Lift.trivial`, `Lift.trivialFunctor`, and the natural idempotent `Lift.naturalIdempotent`.
- `CategoryTheory.TangentCategory.Lift.tangentEndofunctor`, `CategoryTheory.TangentCategory.Lift.freeTangentEndofunctorIso`, `CategoryTheory.TangentCategory.Lift.isLimitOfForgetIsLimit`, `CategoryTheory.TangentCategory.Lift.liftCone`, `CategoryTheory.TangentCategory.Lift.isLimitOfPreservesT`, `CategoryTheory.TangentCategory.Lift.preservesLimit_tangentEndofunctor`, `CategoryTheory.TangentCategory.Lift.preservesLimit_tangentEndofunctor_iter`, `CategoryTheory.TangentCategory.Lift.isPullback_of_preserves_T`: the lifted tangent endofunctor and creation of `T`-limits in `Lift C`.
- `CategoryTheory.TangentCategory.Lift.instTangentCategory`: the tangent category structure on `Lift C`, together with explicit field reduction lemmas (`instTangentCategory_T`, etc.).

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Rosický 1984](https://openalex.org/W2528926815), *Abstract tangent functors*; [Grabowski & Rotkiewicz 2009](https://doi.org/10.1016/j.geomphys.2009.06.009), *Higher vector bundles and multi-graded symplectic manifolds*; [Wisbauer 2007](https://doi.org/10.1007/s10485-007-9076-5), *Algebras Versus Coalgebras*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*


### Non-Singular Equalizer Endofunctor on Lifts and Monad Refutation

`PaperLib.CategoryTheory.Monoidal.TangentCategory.NonSingularFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/NonSingularFunctor.lean) · 35 public theorems · 26 definitions · 1,195 lines

This module constructs the **non-singular equalizer endofunctor** on `Lift C` for a tangent category `C` admitting `T`-equalizers of `(liftIdemp E, freeIdemp E)` (`HasNonSingularEqualizers`), following MacAdam (Ch. 2, §2.3), together with explicit witnesses in `AddCommGrpCat.{u}` refuting the claim that this endofunctor forms an idempotent monad on `Lift C`.

**Main declarations**

- `CategoryTheory.TangentCategory.Lift.HasNonSingularEqualizers`, `CategoryTheory.TangentCategory.Lift.hasNonSingularEqualizersOfHasEqualizers`, `CategoryTheory.TangentCategory.Lift.nonSingularObj`, `CategoryTheory.TangentCategory.Lift.nonSingularIncl`, `CategoryTheory.TangentCategory.Lift.nonSingularEqualizerFork`, `CategoryTheory.TangentCategory.Lift.isLimitNonSingularEqualizerForkIter`, `CategoryTheory.TangentCategory.Lift.isLimitNonSingularEqualizerFork`, `CategoryTheory.TangentCategory.Lift.isNonSingular_nonSingularObj`, `CategoryTheory.TangentCategory.Lift.nonSingularMap`: chosen `T`-equalizer objects and lifts in `(free C).obj E.A`.
- `CategoryTheory.TangentCategory.Lift.nonSingularFunctor`, `CategoryTheory.TangentCategory.Lift.nonSingularUnit`, `CategoryTheory.TangentCategory.Lift.isIso_nonSingularUnit_app_iff`, `CategoryTheory.TangentCategory.Lift.nonSingularMult`, `CategoryTheory.TangentCategory.Lift.nonSingularMult_left_unit`, `CategoryTheory.TangentCategory.Lift.nonSingularMult_assoc`, `CategoryTheory.TangentCategory.Lift.nonSingularFunctor_map_unit_of_isNonSingular`, `CategoryTheory.TangentCategory.Lift.nonSingularMult_right_unit_iff`, `CategoryTheory.TangentCategory.Lift.preservesLimitsOfShape_nonSingularFunctor`, `CategoryTheory.TangentCategory.Lift.preservesFiniteLimits_nonSingularFunctor`: the equalizer endofunctor `Lift C ⥤ Lift C`, its unit and inverse-unit multiplication candidate (satisfying left unit and associativity, and right unit on non-singular lifts), and finite-limit preservation.
- `CategoryTheory.TangentCategory.Lift.freeLiftInt`, `CategoryTheory.TangentCategory.Lift.isNonSingular_freeLiftInt`, `CategoryTheory.TangentCategory.Lift.isNonSingular_trivialLiftInt`, `CategoryTheory.TangentCategory.Lift.freeLiftInt_a_ne_zero`, `CategoryTheory.TangentCategory.Lift.zeroLiftInt`, `CategoryTheory.TangentCategory.Lift.not_isNonSingular_zeroLiftInt`, `CategoryTheory.TangentCategory.Lift.hasNonSingularEqualizersAddCommGrpCat`, `CategoryTheory.TangentCategory.Lift.nonempty_iso_nonSingularObj_zeroLiftInt`, `CategoryTheory.TangentCategory.Lift.id_ne_zero_nonSingularObj_zeroLiftInt`, `CategoryTheory.TangentCategory.Lift.hom_f_eq_zero_of_zeroLiftInt`, `CategoryTheory.TangentCategory.Lift.nonSingularFunctor_map_nonSingularUnit_zeroLiftInt_ne`, `CategoryTheory.TangentCategory.Lift.not_exists_monad_nonSingularFunctor`, `CategoryTheory.TangentCategory.Lift.not_exists_idempotentMonad_nonSingularObj_iso`: positive and negative witnesses in `AddCommGrpCat.{u}` and formal refutations of the idempotent-monad claim.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Grabowski & Rotkiewicz 2009](https://doi.org/10.1016/j.geomphys.2009.06.009), *Higher vector bundles and multi-graded symplectic manifolds*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*; [Cockett & Cruttwell 2016](https://doi.org/10.48550/arxiv.1606.08379), *Differential bundles and fibrations for tangent categories*


### Non-Singular Lifts in Tangent Categories

`PaperLib.CategoryTheory.Monoidal.TangentCategory.NonSingularLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/NonSingularLift.lean) · 33 public theorems · 17 definitions · 802 lines

This module develops **non-singular lifts** in a tangent category `C` following Grabowski–Rotkiewicz (2009) and MacAdam (Ch. 2, §2.3): the non-singular fork `(T(e_E), e_{F(E)})` of a lift `E`, the `T`-equalizer non-singularity predicate `IsNonSingular`, monicity and isomorphism invariance, the full subcategory `NonSingularLift C`, presentation of non-singular lifts as `T`-equalizers inside `(free C).obj E.A`, and closure under trivial lifts, free lifts, `tangentEndofunctor`, and `T`-limits in `Lift C`.

**Main declarations**

- `CategoryTheory.TangentCategory.Lift.freeIdemp`, `CategoryTheory.TangentCategory.Lift.liftIdemp`, `CategoryTheory.TangentCategory.Lift.nonSingularFork`, `CategoryTheory.TangentCategory.Lift.IsNonSingular`, `CategoryTheory.TangentCategory.Lift.NonSingularLift`: the non-singular fork of a lift, the `T`-equalizer non-singularity predicate, monicity of non-singular lifts, closure under isomorphisms, and the full subcategory `NonSingularLift C` of non-singular lifts.
- `CategoryTheory.TangentCategory.Lift.nonSingularLiftFork`, `CategoryTheory.TangentCategory.Lift.isLimitNonSingularLiftForkIter`: every non-singular lift `E` presents `E` as a `T`-equalizer inside `(free C).obj E.A` in `Lift C`.
- `CategoryTheory.TangentCategory.Lift.isNonSingular_trivial`, `CategoryTheory.TangentCategory.Lift.isNonSingular_free`, `CategoryTheory.TangentCategory.Lift.isNonSingular_tangentEndofunctor`, `CategoryTheory.TangentCategory.Lift.isNonSingular_isLimit`, `CategoryTheory.TangentCategory.Lift.isNonSingular_liftCone`, `CategoryTheory.TangentCategory.Lift.isNonSingular_isEqualizer`, `CategoryTheory.TangentCategory.Lift.isNonSingular_isBinaryProduct`, `CategoryTheory.TangentCategory.Lift.isNonSingular_isTerminal`: closure of non-singular lifts under trivial lifts, free lifts, `tangentEndofunctor`, and `T`-limits in `Lift C`.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Grabowski & Rotkiewicz 2009](https://doi.org/10.1016/j.geomphys.2009.06.009), *Higher vector bundles and multi-graded symplectic manifolds*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*; [Cockett & Cruttwell 2016](https://doi.org/10.48550/arxiv.1606.08379), *Differential bundles and fibrations for tangent categories*


### Discrete and Preadditive Cartesian Tangent Categories

`PaperLib.CategoryTheory.Monoidal.TangentCategory.Preadditive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/Preadditive.lean) · 29 public theorems · 19 definitions · 666 lines

This module constructs canonical non-vacuous examples of tangent categories and tangent functors:

1. **Discrete tangent categories**: `CategoryTheory.TangentCategory.discrete C` on an arbitrary category `C` (with `T = 𝟭 C`), `CategoryTheory.TangentCategory.discrete_cartesian`, and the strict tangent functor upgrade `CategoryTheory.TangentFunctor.ofDiscrete F` for any functor `F : C ⥤ D`.
2. **Preadditive Cartesian tangent categories**: the diagonal product endofunctor `CategoryTheory.diagEndofunctor C` (`X ↦ X ⊗ X`), preservation of all limits (`CategoryTheory.instPreservesLimitsOfSizeDiagEndofunctor`), and the canonical nontrivial tangent structure `CategoryTheory.TangentCategory.ofPreadditiveCartesian C` on any preadditive Cartesian monoidal category `C`.
3. **Concrete witness in `AddCommGrpCat.{u}`**: `CategoryTheory.addCommGrpCatTangent`, `CategoryTheory.addCommGrpCatTangent_cartesian`, and the explicit nontriviality witness `CategoryTheory.addCommGrpCatTangent_nontrivial` showing `add ≠ π₀` and `c ≠ 𝟙` on `ULift.{u} ℤ`.

**Public declarations** (extracted from source; the module docstring lists none)

`discrete`, `discrete_def`, `discrete_T`, `discrete_p`, `discrete_zero`, `discrete_T₂`, `discrete_π₀`, `discrete_π₁`, `discrete_add`, `discrete_ℓ`, `discrete_c`, `discrete_cartesian`, `TangentFunctor.ofDiscrete`, `TangentFunctor.ofDiscrete_def`, `TangentFunctor.ofDiscrete_toFunctor`, `TangentFunctor.ofDiscrete_α_app`, `diagEndofunctor`, `diagEndofunctor_def`, `diagEndofunctor_obj`, `diagEndofunctor_map`, `TangentCategory.ofPreadditiveCartesian`, `TangentCategory.ofPreadditiveCartesian_T`, `TangentCategory.ofPreadditiveCartesian_p_app`, `TangentCategory.ofPreadditiveCartesian_zero_app`, `TangentCategory.ofPreadditiveCartesian_π₀_app`, `TangentCategory.ofPreadditiveCartesian_π₁_app`, `TangentCategory.ofPreadditiveCartesian_add_app`, `TangentCategory.ofPreadditiveCartesian_ℓ_app`, `TangentCategory.ofPreadditiveCartesian_c_app`, `TangentCategory.ofPreadditiveCartesian_cartesian`, `addCommGrpCatTangent`, `addCommGrpCatTangent_def`, `addCommGrpCatTangent_cartesian`, `addCommGrpCatTangent_nontrivial`

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Rosický 1984](https://openalex.org/W2528926815), *Abstract tangent functors*; [Cockett & Cruttwell 2014](https://doi.org/10.1007/s10485-013-9312-0), *Differential Structure, Tangent Structure, and SDG*


### Reverse Tangent Categories, Dual Functor Involution, and Discrete Instances

`PaperLib.CategoryTheory.Monoidal.TangentCategory.ReverseTangentCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TangentCategory/ReverseTangentCategory.lean) · 20 public theorems · 9 definitions · 1,207 lines

This module formalizes **reverse tangent categories** following Cruttwell–Lemay (2024): the contravariant/dual involution equivalence between display differential bundles `DisplayDifferentialBundle C D` and the dual bundle category `DualDifferentialBundle C D`, its canonical reverse tangent bundle functor `C ⥤ DualDifferentialBundle C D`, forced preservation of fiber zero objects, and the discrete reverse tangent category instance. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.zeroHom`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.projHom`: zero-section and projection bundle morphisms between trivial display bundles and `E`.
- `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.dualFunOp`: the induced dual-direction fibration functor `DualDifferentialBundle C D ⥤ DisplayDifferentialBundle C D`.
- `PaperLib.CategoryTheory.TangentCategory.ReverseTangentCategory`, `PaperLib.CategoryTheory.TangentCategory.reverseTangentBundleFunctor`: reverse tangent category typeclass and canonical reverse tangent bundle functor `C ⥤ DualDifferentialBundle C D`.
- `PaperLib.CategoryTheory.TangentCategory.ReverseTangentCategory.discrete`: canonical reverse tangent category structure on any discrete tangent category with pullbacks.

**Main results**

- `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.hom_trivial_eq_zeroHom`, `PaperLib.CategoryTheory.TangentCategory.DisplayDifferentialBundle.hom_to_trivial_eq_projHom`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.dual_hom_from_trivial_unique`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.dual_hom_to_trivial_unique`: initiality and terminality of trivial display bundles in fibers over a fixed base.
- `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.isIso_liftPullback_of_isIso`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.isIso_compLift_of_isIso`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.isIso_back_of_isIso`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.dualFunOp_obj`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.isIso_dualBack_baseMap`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.pullbackMap_comp_dualFunOp_map`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.dualFunOp_map_baseHom`, `PaperLib.CategoryTheory.TangentCategory.DualDifferentialBundle.dualFunOp_comp_baseFunctor`: isomorphism invariance, pullback relation, and base-functor compatibility of `dualFunOp`.
- `PaperLib.CategoryTheory.TangentCategory.reverseTangentBundleFunctor_comp_baseFunctor`, `PaperLib.CategoryTheory.TangentCategory.isIso_dualFun_trivial_proj`, `PaperLib.CategoryTheory.TangentCategory.instIsIsoDualFunTrivialProj`, `PaperLib.CategoryTheory.TangentCategory.dualFun_map_zeroHom`: base sectioning and forced preservation of fiber zero objects.
- `PaperLib.CategoryTheory.TangentCategory.isIso_proj_of_discrete`: invertibility of bundle projections in a discrete tangent category.

**Sources**: [Kock 2006](https://doi.org/10.1017/cbo9780511550812), *Synthetic Differential Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Cruttwell & Lemay 2023](https://doi.org/10.48550/arxiv.2308.01131), *Reverse Tangent Categories*; [Cockett & Cruttwell 2016](https://doi.org/10.48550/arxiv.1606.08379), *Differential bundles and fibrations for tangent categories*


### Trace-Class Morphisms and Nuclear Objects in Closed Symmetric Monoidal Categories

`PaperLib.CategoryTheory.Monoidal.TraceClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TraceClass.lean) · 55 public theorems · 11 definitions · 969 lines

In a closed symmetric monoidal category `C`, every object `X` has an internal dual `internalDual X := (ihom X).obj (𝟙_ C)`, a dual-tensor comparison `dualTensorComparison X Y : internalDual X ⊗ Y ⟶ (ihom X).obj Y`, and a double-dual evaluation map `toDoubleDual X : X ⟶ internalDual (internalDual X)`. A morphism `f : X ⟶ Y` is *trace-class* (`IsTraceClass f`) if it is classified by a global element `η : 𝟙_ C ⟶ internalDual X ⊗ Y` via the composite `X ⟶ X ⊗ 𝟙_ C ⟶ X ⊗ (internalDual X ⊗ Y) ⟶ (X ⊗ internalDual X) ⊗ Y ⟶ 𝟙_ C ⊗ Y ⟶ Y`, equivalently `MonoidalClosed.curry' f = η ≫ dualTensorComparison X Y`.

**Main declarations**

- `MonoidalClosed.internalDual`, `MonoidalClosed.dualTensorComparison`, `MonoidalClosed.toDoubleDual`: internal dual, dual-tensor comparison, and double-dual morphism.
- `MonoidalClosed.IsTraceClassClassifier`, `MonoidalClosed.IsTraceClass`, `MonoidalClosed.isTraceClass_iff_exists_curry'`, `MonoidalClosed.isTraceClass_iff_exists_uncurry`: trace-class morphisms and adjunction characterizations.
- `MonoidalClosed.IsTraceClass.comp_left`, `MonoidalClosed.IsTraceClass.comp_right`, `MonoidalClosed.IsTraceClass.tensorHom`, `MonoidalClosed.IsTraceClass.id_of_exactPairing`, `MonoidalClosed.IsTraceClass.id_unit`, `MonoidalClosed.IsTraceClass.zero`: two-sided tensor ideal, exact-pairing, unit, and zero-morphism closure.
- `MonoidalClosed.dualComparison`, `MonoidalClosed.dualComparison_naturality`, `MonoidalClosed.IsTraceClass.dual`, `MonoidalClosed.IsTraceClass.map`, `MonoidalClosed.dualTraceClassLift`, `MonoidalClosed.dualComparison_comp_dualTraceClassLift`, `MonoidalClosed.dualTraceClassLift_comp_dualComparison`: dualization, functorial preservation, and the canonical diagonal lift for strong monoidal functors.
- `MonoidalClosed.IsBasicNuclear`, `MonoidalClosed.IsNuclear`, `MonoidalClosed.ihomMapFactorOfClassifier`, `MonoidalClosed.ihomMapFactorOfClassifier_comp_dualTensorComparison`, `MonoidalClosed.dualTensorComparison_comp_ihomMapFactorOfClassifier`, `MonoidalClosed.isIso_dualTensorComparison_of_sequentialColimit`: nuclearity, classifier factorization of `(ihom P).map f`, and invertibility of `dualTensorComparison P M` on sequential trace-class colimits.
- `MonoidalClosed.isTraceClass_id_unit_type`, `MonoidalClosed.isTraceClass_id_int_moduleCat`, `MonoidalClosed.isTraceClass_type_const`, `MonoidalClosed.not_isTraceClass_id_bool`: positive and negative separation witnesses in `Type 0` and `ModuleCat ℤ`.

**Literature-linked results**

- *theorem, exact match* — Definitions of internal duals, the canonical comparison map X^* ⊗ Y ⟶ [X, Y], trace-class morphisms (factoring through 1_C ⟶ X^* ⊗ Y), and basic nuclear objects. (9 declarations; Abramsky, Blute & Panangaden 1999; Higgs & Rowe 1989; Kelly & Laplaza 1980)
- *theorem, exact match* — Two-sided tensor-ideal closure of trace-class morphisms, equivalence of trace-class identity with strong dualizability, preservation under symmetric monoidal functors, nuclearity via trace-class sequential colimits, and failure on Bool in Type. (9 declarations; Abramsky, Blute & Panangaden 1999; Higgs & Rowe 1989; Kelly & Laplaza 1980; Selinger 2010)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Abramsky, Blute & Panangaden 1999](https://doi.org/10.1016/s0022-4049(98)00106-6), *Nuclear and trace ideals in tensored ∗-categories*; [Higgs & Rowe 1989](https://doi.org/10.1016/0022-4049(89)90028-5), *Nuclearity in the category of complete semilattices*; [Kelly & Laplaza 1980](https://doi.org/10.1016/0022-4049(80)90101-2), *Coherence for compact closed categories*; [Selinger 2010](https://doi.org/10.1007/978-3-642-12821-9_4), *A survey of graphical languages for monoidal categories*


### Traced Symmetric Monoidal Categories, Compact Closed Uniqueness, and Conway Operators

`PaperLib.CategoryTheory.Monoidal.Traced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/Traced.lean) · 20 public theorems · 9 definitions · 935 lines

This module develops the theory of **traced symmetric monoidal categories** in the sense of Joyal–Street–Verity and Hasegawa:

1. **Traced symmetric monoidal categories (`CategoryTheory.TracedSymmetricCategory`)**: the six-axiom axiomatization (`trace`, `tightening_left`, `tightening_right`, `sliding`, `vanishing_tensor`, `superposing`, `yanking`), extensionality (`TracedSymmetricCategory.ext`), derived unit-vanishing (`vanishing_unit`, `trace_id_unit`), isomorphism conjugation (`trace_conj`), trace-preserving braided strong monoidal functors (`Functor.PreservesTrace`), and binary product categories (`TracedSymmetricCategory.prodOf`).
2. **Compact closed categories and uniqueness of trace**: the canonical trace `compactClosedTrace` on any symmetric right rigid category (`ofRightRigid`), together with Hasegawa's uniqueness theorem showing that every trace on a symmetric right rigid category coincides with `compactClosedTrace` (`tracedSymmetricCategory_eq_ofRightRigid`, `tracedSymmetricCategory_unique_of_rightRigid`).
3. **Conway operators and Hasegawa's bijection**: parametrized fixed-point operators (`CategoryTheory.ConwayOperator`) on Cartesian monoidal categories and the strict bijection `conwayOperatorEquivTracedSymmetricCategory : ConwayOperator C ≃ TracedSymmetricCategory C` of Hasegawa (1997, Theorem 3.1).

**Main declarations**

- `CategoryTheory.TracedSymmetricCategory`, `CategoryTheory.TracedSymmetricCategory.ext`, `CategoryTheory.TracedSymmetricCategory.vanishing_unit`, `CategoryTheory.TracedSymmetricCategory.vanishing_unit_whiskerRight`, `CategoryTheory.TracedSymmetricCategory.trace_id_tensorUnit`, `CategoryTheory.TracedSymmetricCategory.trace_id_unit`, `CategoryTheory.TracedSymmetricCategory.trace_conj`, `CategoryTheory.TracedSymmetricCategory.trace_conj_symm`, `CategoryTheory.TracedSymmetricCategory.prodOf`.
- `CategoryTheory.Functor.PreservesTrace`, `CategoryTheory.Functor.PreservesTrace.preservesTrace_iff`, `CategoryTheory.Functor.PreservesTrace.map_trace_of_eqToHom`, `CategoryTheory.Functor.PreservesTrace.map_trace_strict`.
- `CategoryTheory.compactClosedTrace`, `CategoryTheory.TracedSymmetricCategory.ofRightRigid`, `CategoryTheory.tracedSymmetricCategory_eq_ofRightRigid`, `CategoryTheory.tracedSymmetricCategory_unique_of_rightRigid`.
- `CategoryTheory.ConwayOperator`, `CategoryTheory.ConwayOperator.ext`, `CategoryTheory.TracedSymmetricCategory.ofConwayOperator`, `CategoryTheory.ConwayOperator.ofTracedSymmetricCategory`, `CategoryTheory.conwayOperatorEquivTracedSymmetricCategory`.

**Literature-linked results**

- *theorem, exact match* — Axiomatization of traced symmetric monoidal categories, trace-preserving functors, canonical compact-closed trace, uniform parameterized Conway fixed-point operators on Cartesian categories, and Hasegawa's mutual equivalence. (9 declarations; Joyal, Street & Verity 1996; Hasegawa 2008; Selinger 2010)
- *theorem, exact match* — Vanishing and conjugation invariance of categorical traces, uniqueness of trace on compact closed categories, and round-trip invertibility of Hasegawa's trace/Conway-operator correspondence. (7 declarations; Joyal, Street & Verity 1996; Hasegawa 2008; Hasegawa, Hofmann & Plotkin 2008)

**Sources**: [Turaev & Virelizier 2017](https://doi.org/10.1007/978-3-319-49834-8), *Monoidal Categories and Topological Field Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Joyal, Street & Verity 1996](https://doi.org/10.1017/s0305004100074338), *Traced monoidal categories*; [Hasegawa 2008](https://doi.org/10.1017/s0960129508007184), *On traced monoidal closed categories*; [Selinger 2010](https://doi.org/10.1007/978-3-642-12821-9_4), *A survey of graphical languages for monoidal categories*; [Hasegawa, Hofmann & Plotkin 2008](https://doi.org/10.1007/978-3-540-78127-1_20), *Finite Dimensional Vector Spaces Are Complete for Traced Symmetric Monoidal Categories*


### Double Braiding, Braided Centralizers, Transparent Objects, and the Müger Center

`PaperLib.CategoryTheory.Monoidal.Transparent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/Transparent.lean) · 77 public theorems · 12 definitions · 815 lines

In a braided monoidal category `C`, the double-braiding (monodromy) automorphism `monodromy X Y = β_ X Y ≪≫ β_ Y X` measures the failure of `β_ Y X` to invert `β_ X Y`. This module develops the monodromy and braided-centralization calculus (four-way `List.TFAE` equivalence, symmetry, unit/tensor/isomorphism permanence, functorial transport and reflection, and closure under exact pairings and left/right duals), proves that `braidedCentralizer` spans a replete braided monoidal full subcategory and forms a self-adjoint antitone Galois connection stabilizing at triple centralizers, equips the Müger center `MuegerCenter C` with `SymmetricCategory`, constructs the faithful strong monoidal reverse-braided Drinfeld lift `Center.ofReverseBraided C : C ⥤ Center C` with `(Center.ofBraided C).obj X = (Center.ofReverseBraided C).obj X ↔ IsTransparent X`, and gives `[Nontrivial]` separation witnesses in `Center (Action (Type 0) (Multiplicative (ZMod 2)))`.

**Main declarations**

- `CategoryTheory.BraidedCategory.monodromy`: the double-braiding automorphism `β_ X Y ≪≫ β_ Y X : X ⊗ Y ≅ X ⊗ Y`, with naturality and unit triviality APIs.
- `CategoryTheory.BraidedCategory.BraidedCentralizes`: braided centralization `(monodromy X Y).hom = 𝟙 (X ⊗ Y)`, with four-way `List.TFAE` equivalences, symmetry, tensor/iso permanence, functorial transport/reflection, and closure under `ExactPairing`, `Xᘁ`, and `ᘁX`.
- `CategoryTheory.BraidedCategory.braidedCentralizer`: the braided centralizer on `ObjectProperty C`, with `IsMonoidal`, `IsClosedUnderIsomorphisms`, self-adjoint antitone `GaloisConnection`, lattice laws, and triple-centralizer stabilization.
- `CategoryTheory.IsTransparent`, `CategoryTheory.muegerCenterProp`, `CategoryTheory.MuegerCenter`: transparent objects, the Müger-center object property (`= braidedCentralizer ⊤`), its symmetric monoidal full subcategory, and characterization of `SymmetricCategory C`.
- `CategoryTheory.Center.ofReverseBraidedObj`, `CategoryTheory.Center.ofReverseBraided`, `CategoryTheory.isTransparent_iff_ofBraided_eq_ofReverseBraided`: the faithful strong monoidal reverse-braided Drinfeld lift and the exact Drinfeld equalizer theorem for transparency.
- `CategoryTheory.Center.twistedUnitCenterObj`, `CategoryTheory.Center.regularSwapCenterObj`, `CategoryTheory.Center.boolSwapCenterObj`: concrete separation witnesses in `Center (Action (Type 0) (Multiplicative (ZMod 2)))`.

**Literature-linked results**

- *theorem, exact match* — Definitions of double-braiding monodromy, braided centralization, Muger centralizers, transparent objects, the symmetric Muger center subcategory Z_2(C), and braided lift into the Drinfeld center. (8 declarations; Müger 2003; Drinfeld, Gelaki, Nikshych & Ostrik 2010; Etingof, Gelaki, Nikshych & Ostrik 2015)
- *theorem, exact match* — Naturality of monodromy, fourfold equivalence of braided centralization criteria, symmetry and monoidal closure of Muger centralizers, and preservation under braided equivalences. (8 declarations; Müger 2003; Drinfeld, Gelaki, Nikshych & Ostrik 2010; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Turaev & Virelizier 2017](https://doi.org/10.1007/978-3-319-49834-8), *Monoidal Categories and Topological Field Theory*; [Müger 2003](https://doi.org/10.1112/s0024611503014187), *On the Structure of Modular Categories*; [Drinfeld, Gelaki, Nikshych & Ostrik 2010](https://doi.org/10.1007/s00029-010-0017-z), *On braided fusion categories I*


### Slice Base-Change Descent and Internal Group Objects of Two-Sided Units

`PaperLib.CategoryTheory.Monoidal.UnitsObj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/UnitsObj.lean) · 59 public theorems · 14 definitions · 846 lines

This module develops two categorical constructions for internal semigroup, monoid, and group objects in Cartesian monoidal categories and slice categories:

1. **Slice base-change `Hom`-isomorphisms and effective-epimorphism unit descent**: postcomposition with `pullback.fst f g` identifies slice morphisms into `Over.mk (pullback.snd f g)` with slice morphisms into `Over.mk f`, upgrades to a `MulEquiv` of convolution `Hom`-semigroups when `Over.mk f` is a `SemigroupObj`, and descends any compatible `MonObj` structure on `Over.mk (pullback.snd f g)` along an effective epimorphism `g : S ⟶ X` whenever `pullback.fst f g` is an epimorphism.
2. **Internal group object of two-sided units**: the fiber product of `(μ, swap ≫ μ)` along `(η, η)` represents `T ↦ (T ⟶ M)ˣ`, carries a canonical `GrpObj` structure making `unitsObjVal M` a monoid-object morphism, and for commutative `M` is a commutative group object canonically isomorphic to `pullback μ[M] η[M]`.
3. **Separating `[Nontrivial]` witnesses in `Type 0`**: on `(ℤ : Type 0)` under multiplication, `(𝟙_ (Type 0) ⟶ PaperLib.CategoryTheory.MonObj.unitsObj ℤ) ≃* ℤˣ` is nontrivial (`-1 ≠ 1`), whereas `PaperLib.CategoryTheory.MonObj.unitsObjVal ℤ` is not an isomorphism since `0 : ℤ` is not a unit.

**Main definitions**

- `PaperLib.CategoryTheory.Over.pullbackHomEquiv`, `PaperLib.CategoryTheory.Over.pullbackHomMulEquiv`: slice base-change `Hom`-bijection and convolution `Hom`-semigroup isomorphism.
- `PaperLib.CategoryTheory.Over.descendOne`, `PaperLib.CategoryTheory.Over.descendMonObj`: effective-epimorphism descent of unit morphisms and `MonObj` structures in slice categories.
- `PaperLib.CategoryTheory.MonObj.yonedaGrpUnits`, `PaperLib.CategoryTheory.MonObj.unitsObj`, `PaperLib.CategoryTheory.MonObj.unitsObjVal`, `PaperLib.CategoryTheory.MonObj.unitsObjInvVal`, `PaperLib.CategoryTheory.MonObj.unitsObjHomEquiv`, `PaperLib.CategoryTheory.MonObj.unitsObjGrpObj`, `PaperLib.CategoryTheory.MonObj.unitsObjMulEquiv`, `PaperLib.CategoryTheory.MonObj.commUnitsObjIso`: the presheaf of two-sided units, the representing internal group object `unitsObj M`, and its simplification for commutative `M`.
- `PaperLib.CategoryTheory.MonObj.ofType`, `PaperLib.CategoryTheory.MonObj.tensorUnitHomMulEquiv`, `PaperLib.CategoryTheory.MonObj.unitsObjTypeMulEquiv`: internal `MonObj` structure on a multiplicative monoid in `Type u` and global-points identifications.

**Main results**

- `PaperLib.CategoryTheory.Over.coequalizes_pullback_one_fst`, `PaperLib.CategoryTheory.Over.eq_descendOne_of_comp_left`, `PaperLib.CategoryTheory.Over.descendOne_one_mul`, `PaperLib.CategoryTheory.Over.descendOne_mul_one`, `PaperLib.CategoryTheory.Over.monObjMkPullbackSnd_descendMonObj`: effective-epimorphism descent equations and pullback recovery for slice monoid objects.
- `PaperLib.CategoryTheory.MonObj.unitsObjVal_mul_invVal`, `PaperLib.CategoryTheory.MonObj.unitsObjInvVal_mul_val`, `PaperLib.CategoryTheory.MonObj.isMonHom_unitsObjVal`, `PaperLib.CategoryTheory.MonObj.isCommMonObj_unitsObj`: unit identities, monoid-morphism property of `unitsObjVal`, and commutativity preservation for `unitsObj`.
- `PaperLib.CategoryTheory.MonObj.unitsObjTypeMulEquiv_symm_neg_one_ne_one_int`, `PaperLib.CategoryTheory.MonObj.nontrivial_hom_unitsObj_int`, `PaperLib.CategoryTheory.MonObj.nontrivial_unitsObj_int`, `PaperLib.CategoryTheory.MonObj.not_isIso_unitsObjVal_int`: nontriviality and non-isomorphism witnesses on `(ℤ : Type 0)`.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### The Witt Group of a Rigid Braided Monoidal Category

`PaperLib.CategoryTheory.Monoidal.WittGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/WittGroup/Basic.lean) · 61 public theorems · 46 definitions · 1,371 lines

This module formalizes quadratic objects, weakly symmetric objects, the hyperbolic construction, and the Witt group `WittGroup C` of a right-rigid braided preadditive monoidal category `C`.

**Main declarations**

- `CategoryTheory.MonoidalCategory.formToRightDual`, `CategoryTheory.MonoidalCategory.formToRightDualLinearEquiv`, `CategoryTheory.MonoidalCategory.IsSymmetricForm`, `CategoryTheory.MonoidalCategory.IsNonsingularForm`: bilinear forms, symmetry, non-singularity, and right-dual transposes.
- `CategoryTheory.MonoidalCategory.formToRightDual_braiding_comp`, `CategoryTheory.MonoidalCategory.isSymmetricForm_iff_drinfeldIso_comp_mate`: symmetry via the Drinfeld isomorphism `TauCeti.drinfeldIso` and right adjoint mates.
- `CategoryTheory.MonoidalCategory.IsWeaklySymmetricObj`, `CategoryTheory.MonoidalCategory.isWeaklySymmetricObj_iff_drinfeldIso_rightDual`, `CategoryTheory.MonoidalCategory.isWeaklySymmetricObj_rightDual_iff`: weakly symmetric objects and closure under isomorphisms, right duals, biproducts, and braided strong monoidal functors.
- `CategoryTheory.MonoidalCategory.QuadraticObj`, `CategoryTheory.MonoidalCategory.QuadraticObj.Iso`, `CategoryTheory.MonoidalCategory.QuadraticObj.isWeaklySymmetric`, `CategoryTheory.MonoidalCategory.QuadraticObj.zero`, `CategoryTheory.MonoidalCategory.QuadraticObj.neg`, `CategoryTheory.MonoidalCategory.QuadraticObj.orthSum`, `CategoryTheory.MonoidalCategory.QuadraticObj.hyperbolic`, `CategoryTheory.MonoidalCategory.QuadraticObj.orthSumNegIsoHyperbolic`: non-singular quadratic objects, isometries, orthogonal sums, hyperbolic objects, and `Q ⊥ (-Q) ≅ H(Q.obj)` when `2` is invertible.
- `CategoryTheory.MonoidalCategory.WittGroup`, `CategoryTheory.MonoidalCategory.WittGroup.mk`, `CategoryTheory.MonoidalCategory.WittGroup.lift`, `CategoryTheory.MonoidalCategory.WittGroup.mk_eq_mk_iff`, `CategoryTheory.MonoidalCategory.WittGroup.mk_eq_zero_iff`, `CategoryTheory.MonoidalCategory.WittGroup.mapAddMonoidHom`, `CategoryTheory.MonoidalCategory.WittGroup.addEquivOfBraidedEquivalence`, `CategoryTheory.MonoidalCategory.WittGroup.nsmul_two_eq_zero_of_sq_eq_neg_one`, `CategoryTheory.MonoidalCategory.WittGroup.nsmul_two_eq_zero_of_isPrimitiveRoot_four`: the Witt group, universal property, Witt equivalence, braided functoriality, and 2-torsion.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Balmer 2005](https://doi.org/10.1007/978-3-540-27855-9_11), *Witt Groups*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Quebbemann, Scharlau & Schulte 1979](https://doi.org/10.1016/0021-8693(79)90126-1), *Quadratic and hermitian forms in additive and abelian categories*; [Fröhlich & McEvett 1969](https://doi.org/10.1016/0021-8693(69)90018-0), *Forms over rings with involution*


### The Witt Ring of a Rigid Symmetric Monoidal Category

`PaperLib.CategoryTheory.Monoidal.WittGroup.Ring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/WittGroup/Ring.lean) · 18 public theorems · 19 definitions · 1,006 lines

This module equips the Witt group `CategoryTheory.MonoidalCategory.WittGroup C` of a right rigid, symmetric, preadditive, monoidal-preadditive category `C` (with a zero object and binary biproducts) with its canonical commutative ring structure induced by the symmetric tensor product of non-singular symmetric bilinear forms.

**Main declarations**

- `CategoryTheory.MonoidalCategory.tensorForm`: the symmetric tensor product `b₁ ⊗_sym b₂ : (M ⊗ N) ⊗ (M ⊗ N) ⟶ 𝟙_ C` of two bilinear forms `b₁` and `b₂`.
- `CategoryTheory.MonoidalCategory.IsSymmetricForm.tensor` and `CategoryTheory.MonoidalCategory.IsNonsingularForm.tensor`: symmetry and non-singularity of `tensorForm`, via `CategoryTheory.MonoidalCategory.formToRightDual_tensorForm`.
- `CategoryTheory.MonoidalCategory.QuadraticObj.one` and `CategoryTheory.MonoidalCategory.QuadraticObj.tensor`: the unit quadratic object `(𝟙_ C, (λ_ (𝟙_ C)).hom)` and the tensor product of non-singular quadratic objects, together with associativity, commutativity, unitor, distributivity, and hyperbolic absorption isometries (`CategoryTheory.MonoidalCategory.QuadraticObj.hyperbolicTensorIso`).
- `CategoryTheory.MonoidalCategory.WittGroup.instCommRing`: the `CommRing (WittGroup C)` instance extending `WittGroup.instAddCommGroup`, with `@[simp]` lemmas `WittGroup.mk_one` and `WittGroup.mk_tensor`.
- `CategoryTheory.MonoidalCategory.WittGroup.mapRingHom` and `CategoryTheory.MonoidalCategory.WittGroup.ringEquivOfSymmetricEquivalence`: ring functoriality for braided (symmetric) additive strong monoidal functors and monoidal equivalences.
- `CategoryTheory.MonoidalCategory.wittGroup_fgModuleCat_rat_one_ne_zero`, `CategoryTheory.MonoidalCategory.instNontrivialWittGroupFGModuleCatRat`, and `CategoryTheory.MonoidalCategory.wittGroup_fgModuleCat_rat_one_add_one_ne_zero`: concrete non-vacuity and sharpness witnesses showing `WittGroup (FGModuleCat.{0} ℚ)` is nontrivial and `(1 : WittGroup (FGModuleCat.{0} ℚ)) + 1 ≠ 0`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Balmer 2005](https://doi.org/10.1007/978-3-540-27855-9_11), *Witt Groups*; [Quebbemann, Scharlau & Schulte 1979](https://doi.org/10.1016/0021-8693(79)90126-1), *Quadratic and hermitian forms in additive and abelian categories*; [Fröhlich & McEvett 1969](https://doi.org/10.1016/0021-8693(69)90018-0), *Forms over rings with involution*


### The Characteristic-Free Witt Semi-Ring and Skew-Symmetric Bilinear Forms

`PaperLib.CategoryTheory.Monoidal.WittGroup.SemiRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/WittGroup/SemiRing.lean) · 80 public theorems · 12 definitions · 962 lines

This module develops the characteristic-free Witt semi-ring `QuadraticIsoClass C` of isometry classes of non-singular symmetric bilinear forms in a right-rigid symmetric preadditive monoidal category `C` (without quotienting by hyperbolic objects), together with skew-symmetric bilinear forms, parity rules under orthogonal sum and tensor product, and the unconditional unit-braiding identity.

**Main declarations**

- `CategoryTheory.MonoidalCategory.braiding_tensorUnit_tensorUnit`, `CategoryTheory.MonoidalCategory.braiding_inv_tensorUnit_tensorUnit`: in any braided monoidal category `C`, `(β_ (𝟙_ C) (𝟙_ C)).hom = 𝟙 (𝟙_ C ⊗ 𝟙_ C)` unconditionally.
- `CategoryTheory.MonoidalCategory.AreEquivalentForms`, `CategoryTheory.MonoidalCategory.braiding_tensorForm_comp`, `CategoryTheory.MonoidalCategory.areEquivalentForms_tensorForm_comm`, `CategoryTheory.MonoidalCategory.areEquivalentForms_tensorForm_assoc`, `CategoryTheory.MonoidalCategory.areEquivalentForms_unit_tensorForm`, `CategoryTheory.MonoidalCategory.areEquivalentForms_tensorForm_unit`: isometry equivalence of arbitrary bilinear forms and monoidal coherence for general `tensorForm`.
- `CategoryTheory.MonoidalCategory.IsSkewSymmetricForm`, `CategoryTheory.MonoidalCategory.orthSumForm`, `CategoryTheory.MonoidalCategory.IsSymmetricForm.orthSum`, `CategoryTheory.MonoidalCategory.IsSkewSymmetricForm.orthSum`, `CategoryTheory.MonoidalCategory.IsNonsingularForm.orthSum`, `CategoryTheory.MonoidalCategory.IsSkewSymmetricForm.tensor_symm_of_skew`, `CategoryTheory.MonoidalCategory.IsSymmetricForm.tensor_skew`, `CategoryTheory.MonoidalCategory.IsSkewSymmetricForm.tensor_symm`, `CategoryTheory.MonoidalCategory.isSkewSymmetricForm_iff_isSymmetricForm`: skew-symmetric bilinear forms, orthogonal sums, tensor-product parity rules, and characteristic-2 coincidence.
- `CategoryTheory.MonoidalCategory.instCommSemiringQuadraticIsoClass`, `CategoryTheory.MonoidalCategory.QuadraticIsoClass.toWittGroupRingHom`, `CategoryTheory.MonoidalCategory.QuadraticIsoClass.toWittGroupRingHom_surjective`, `CategoryTheory.MonoidalCategory.QuadraticIsoClass.mapRingHom`, `CategoryTheory.MonoidalCategory.QuadraticIsoClass.ringEquivOfSymmetricEquivalence`: the commutative semi-ring structure on `QuadraticIsoClass C`, its canonical projection to `WittGroup C`, and symmetric monoidal functoriality.
- `CategoryTheory.MonoidalCategory.QuadraticIsoClass.finrankHom`, `CategoryTheory.MonoidalCategory.instNontrivialQuadraticIsoClassFGModuleCat`, `CategoryTheory.MonoidalCategory.not_exists_one_add_eq_zero_fgModuleCat`, `CategoryTheory.MonoidalCategory.symplecticForm`, `CategoryTheory.MonoidalCategory.not_isSymmetricForm_symplecticForm_rat`, `CategoryTheory.MonoidalCategory.isSymmetricForm_symplecticForm_zmodTwo`: concrete non-vacuity, strict semi-ring non-invertibility, and characteristic-dependent symmetry separation on `FGModuleCat`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Fröhlich & McEvett 1969](https://doi.org/10.1016/0021-8693(69)90018-0), *Forms over rings with involution*; [Quebbemann, Scharlau & Schulte 1979](https://doi.org/10.1016/0021-8693(79)90126-1), *Quadratic and hermitian forms in additive and abelian categories*


### Classification of Quadratic Objects and the Witt Group of a Braided Fusion Category

`PaperLib.CategoryTheory.Monoidal.WittGroup.Semisimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/WittGroup/Semisimple.lean) · 21 public theorems · 8 definitions · 768 lines

This module classifies non-singular symmetric quadratic objects and computes the Witt group of a braided fusion category `C` over an algebraically closed field `k` with `2` invertible:

- Every non-singular symmetric quadratic object `Q : QuadraticObj C` decomposes up to isometry as an orthogonal sum `H(L) ⊥ orthSumList S` of a hyperbolic object `H(L)` and a duplicate-free orthogonal sum of symmetric simple classes `S` (`QuadraticObj.exists_iso_hyperbolic_orthSumList`).
- Every non-symmetric self-dual simple class (in particular every symplectic class `d_s = -1`) occurs with even multiplicity (`QuadraticObj.even_simpleMultiplicities_of_not_isSymmetricSimpleClass`), and the underlying object `Q.obj` determines `Q` up to isometry (`QuadraticObj.nonempty_iso_of_obj_iso`).
- The classes `WittGroup.mk s.quadraticObj` for `s : SymmetricSimpleClasses C` form a `ZMod 2`-basis of `WittGroup C` (`wittGroupBasis`), inducing an explicit `ZMod 2`-linear equivalence `wittGroupEquivSymmSimple` with `SymmetricSimpleClasses C → ZMod 2` and `Nat.card (WittGroup C) = 2 ^ Nat.card (SymmetricSimpleClasses C)`.

**Main declarations**

- `orthSumList`, `QuadraticObj.orthSumSelfIsoHyperbolic`, `QuadraticObj.exists_iso_hyperbolic_orthSumList`, `QuadraticObj.simpleMultiplicities_dual`, `QuadraticObj.even_simpleMultiplicities_of_not_isSymmetricSimpleClass`, `QuadraticObj.nonempty_iso_of_obj_iso`.
- `CategoryTheory.MonoidalCategory.wittGroupToSymmSimpleFinsupp`, `CategoryTheory.MonoidalCategory.symmSimpleFinsuppToWittGroup`, `CategoryTheory.MonoidalCategory.wittGroupAddEquivSymmSimpleFinsupp`, `CategoryTheory.MonoidalCategory.wittGroupBasis`, `CategoryTheory.MonoidalCategory.wittGroupAddEquivSymmSimple`, `CategoryTheory.MonoidalCategory.wittGroupEquivSymmSimple`, `CategoryTheory.MonoidalCategory.natCard_wittGroup`.

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Quebbemann, Scharlau & Schulte 1979](https://doi.org/10.1016/0021-8693(79)90126-1), *Quadratic and hermitian forms in additive and abelian categories*; [Etingof, Nikshych & Ostrik 2005](https://doi.org/10.4007/annals.2005.162.581), *On fusion categories*; [Drinfeld, Gelaki, Nikshych & Ostrik 2010](https://doi.org/10.1007/s00029-010-0017-z), *On braided fusion categories I*; [Ng & Schauenburg 2006](https://doi.org/10.1016/j.aim.2006.07.017), *Frobenius–Schur indicators and exponents of spherical categories*


### The Witt Ring of a Symmetric Fusion Category via the Grothendieck Ring Modulo 2

`PaperLib.CategoryTheory.Monoidal.WittGroup.SemisimpleRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/WittGroup/SemisimpleRing.lean) · 33 public theorems · 9 definitions · 609 lines

For a braided fusion category `C` over an algebraically closed field `k` with `2` invertible, `WittGroup C` embeds additively into the coordinate space `SimpleClasses C →₀ ZMod 2` (and hence into `SimpleClasses C → ZMod 2` when `SimpleClasses C` is finite) and into the modulo-2 Grothendieck ring `SplitK0 C ⊗[ℤ] ZMod 2`, with a canonical left-inverse additive projection killing all simple classes outside `SymmetricSimpleClasses C`.

**Main declarations**

- `CategoryTheory.MonoidalCategory.wittToSplitK0ModTwoFinsupp`, `CategoryTheory.MonoidalCategory.splitK0ModTwoFinsuppToWitt`, `CategoryTheory.MonoidalCategory.wittToSplitK0ModTwo`, `CategoryTheory.MonoidalCategory.splitK0ModTwoToWitt`: coordinate-space embedding and left-inverse projection between `WittGroup C` and `SimpleClasses C →₀ ZMod 2` (respectively `SimpleClasses C → ZMod 2`).
- `CategoryTheory.MonoidalCategory.splitK0TensorZModTwoEquivFinsupp`, `CategoryTheory.MonoidalCategory.splitK0TensorZModTwoEquivFun`: canonical `ℤ`-linear equivalences identifying `SplitK0 C ⊗[ℤ] ZMod 2` with `SimpleClasses C →₀ ZMod 2` (respectively `SimpleClasses C → ZMod 2`).
- `CategoryTheory.MonoidalCategory.wittEmbedSplitK0ModTwo`, `CategoryTheory.MonoidalCategory.splitK0ModTwoProj`: additive embedding `WittGroup C →+ (SplitK0 C ⊗[ℤ] ZMod 2)` and its left-inverse projection killing non-symmetric simple classes.
- `CategoryTheory.MonoidalCategory.witt_mul_eq_proj_embed_mul`: multiplication in `WittGroup C` for a symmetric fusion category equals `p (embed x * embed y)` in `SplitK0 C ⊗[ℤ] ZMod 2`.
- `CategoryTheory.MonoidalCategory.wittGroup_fgModuleCat_algClosureRat_natCard` and `CategoryTheory.MonoidalCategory.instNontrivialWittGroupFGModuleCatAlgClosureRat`: concrete non-vacuity witnesses for `FGModuleCat.{0} (AlgebraicClosure ℚ)`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Deligne 2002](https://doi.org/10.17323/1609-4514-2002-2-2-227-248), *Catégories tensorielles*; [Quebbemann, Scharlau & Schulte 1979](https://doi.org/10.1016/0021-8693(79)90126-1), *Quadratic and hermitian forms in additive and abelian categories*


### Braided Evaluation Scalars, Symmetric Simple Classes, and Orthogonal Splitting

`PaperLib.CategoryTheory.Monoidal.WittGroup.SimpleScalars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/WittGroup/SimpleScalars.lean) · 35 public theorems · 14 definitions · 829 lines

This module develops the foundational structural tools for the Witt group `WittGroup C` of a braided fusion category `C` over an algebraically closed field `k`:

- Self-dual simple classes (`IsSelfDualClass`), chosen simple evaluation morphisms (`simpleEval`, `simpleEvalDual`, `selfDualForm`), and the braided-evaluation scalar `d_s : kˣ` (`braidedEvalScalar`), satisfying `d_s * d_{s*} = 1 ↔ IsWeaklySymmetricObj s.repr` and the self-dual dichotomy `d_s = ±1` under weak symmetry.
- Symmetric simple classes (`IsSymmetricSimpleClass`, `SymmetricSimpleClasses`), characterized as self-dual simple classes with `d_s = 1`, with uniqueness of the non-singular symmetric form on a simple representative up to isometry over an algebraically closed field.
- The canonical `ZMod 2`-module structure on `WittGroup C` when `x + x = 0` (in particular when `k` contains a square root of `-1` and `2` is invertible).
- Categorical orthogonal complement splitting (`QuadraticObj.orthSplitIso`), hyperbolic dual symmetry (`QuadraticObj.hyperbolicRightDualIso`), and right-dual simple multiplicities (`simpleMultiplicities_rightDual`).

**Main declarations**

- `CategoryTheory.MonoidalCategory.IsSelfDualClass`, `CategoryTheory.MonoidalCategory.simpleEval`, `CategoryTheory.MonoidalCategory.braidedEvalScalar`, `CategoryTheory.MonoidalCategory.braidedEvalScalar_mul_dual_eq_one_iff`, `CategoryTheory.MonoidalCategory.braidedEvalScalar_eq_one_or_neg_one_of_isSelfDual`.
- `CategoryTheory.MonoidalCategory.IsSymmetricSimpleClass`, `CategoryTheory.MonoidalCategory.SymmetricSimpleClasses`, `CategoryTheory.MonoidalCategory.isSymmetricSimpleClass_iff`, `CategoryTheory.MonoidalCategory.QuadraticObj.nonempty_iso_symmetricSimple_of_iso`.
- `CategoryTheory.MonoidalCategory.WittGroup.zmodTwoModuleOfAddSelf`, `CategoryTheory.MonoidalCategory.WittGroup.zmodTwoModuleOfExistsSqNegOne`, `CategoryTheory.MonoidalCategory.WittGroup.zmodTwoModuleOfIsAlgClosed`.
- `CategoryTheory.MonoidalCategory.QuadraticObj.hyperbolicRightDualIso`, `CategoryTheory.MonoidalCategory.QuadraticObj.orthSplitIso`, `CategoryTheory.MonoidalCategory.simpleMultiplicities_rightDual`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Ng & Schauenburg 2006](https://doi.org/10.1016/j.aim.2006.07.017), *Frobenius–Schur indicators and exponents of spherical categories*; [Joyal & Street 1993](https://doi.org/10.1006/aima.1993.1055), *Braided Tensor Categories*; [Quebbemann, Scharlau & Schulte 1979](https://doi.org/10.1016/0021-8693(79)90126-1), *Quadratic and hermitian forms in additive and abelian categories*


### Categorical Yang–Baxter Equations, Braid Representations, Rigid Duals, and Quantum Dimensions

`PaperLib.CategoryTheory.Monoidal.YangBaxterDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/YangBaxterDimension.lean) · 85 public theorems · 18 definitions · 1,443 lines

This module develops foundational results connecting braided, balanced, ribbon, rigid, pivotal, and spherical monoidal categories with Artin braid group representations and classical linear-algebraic traces, proved under standard Lean axioms.

**Main results**

- `PaperLib.CategoryTheory.Braided.RigidTrace.braiding_satisfies_yangBaxter`: the categorical Yang–Baxter equation derived from the hexagon identities and naturality of the braiding, together with its isomorphism and inverse-braiding forms and left-associated variant.
- `PaperLib.CategoryTheory.Braided.RigidTrace.doubleBraiding` and `PaperLib.CategoryTheory.Braided.RigidTrace.symmetricBalancedCategory`: double-braiding naturality, canonical trivial balanced structure on a symmetric monoidal category, and twist–braiding identities.
- `PaperLib.CategoryTheory.Braided.RigidTrace.YangBaxterOperator`, `PaperLib.CategoryTheory.Braided.RigidTrace.artinBraid3Rep`, and `PaperLib.CategoryTheory.Braided.RigidTrace.artinBraidRep`: Yang–Baxter operators on an object `V` and the induced 3-strand and general `n`-strand Artin braid group representations `TauCeti.BraidGroup n →* CategoryTheory.Aut (tensorPower V n)`.
- `PaperLib.CategoryTheory.Braided.RigidTrace.unique_rightDual_iso`, `PaperLib.CategoryTheory.Braided.RigidTrace.unique_leftDual_iso`, `PaperLib.CategoryTheory.Braided.RigidTrace.rightDualTensorIso_eval_compat`, `PaperLib.CategoryTheory.Braided.RigidTrace.rightDualTensorIso_coeval_compat`, and `PaperLib.CategoryTheory.Braided.RigidTrace.tensorRightAdjunction` / `tensorLeftAdjunction`: uniqueness of duals up to unique pairing-preserving isomorphism, monoidal contravariance of duals, and tensor–dual adjunction API.
- `PaperLib.CategoryTheory.Braided.RigidTrace.symmetricDualCategoricalTrace`, `PaperLib.CategoryTheory.Braided.RigidTrace.symmetricDualQuantumDim`, and `PaperLib.CategoryTheory.Braided.RigidTrace.categoricalTrace_cyclicity_and_multiplicativity`: categorical trace and quantum dimension in symmetric and ribbon categories, cyclicity, tensor multiplicativity, isomorphism and dual invariance, unit normalization, and agreement with `TauCeti.trace` and `TauCeti.quantumDim`.
- `PaperLib.CategoryTheory.Braided.RigidTrace.finiteDimVec_categoricalTrace_eq_linearTrace`: exact identification of the categorical trace and quantum dimension in `FGModuleCat 𝕜` with `LinearMap.trace`, `Matrix.trace`, and `Module.finrank`, together with explicit non-vacuity witnesses in `FGModuleCat ℚ`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Joyal & Street 1993](https://doi.org/10.1006/aima.1993.1055), *Braided Tensor Categories*; [Joyal, Street & Verity 1996](https://doi.org/10.1017/s0305004100074338), *Traced monoidal categories*; [Barrett & Westbury 1999](https://doi.org/10.1006/aima.1998.1800), *Spherical Categories*


