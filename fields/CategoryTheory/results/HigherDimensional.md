# Higher Dimensional

Area `PaperLib.CategoryTheory.HigherDimensional` of DeepMind's PaperLib: 21 modules, 696 public theorems, 424 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Biequivalence` | 38 | Biequivalences, Whitehead's Criterion, and Separation Witnesses |
| `DoubleCategory` | 59 | Strict Double Categories, Transpose Duality, and Canonical Models |
| `DoubleGroupoid` | 72 | Strict Double Groupoids, Coarse and Commuting Models, and the Core Groupoid |
| `DoubleGroupoidExtension` | 22 | Slim Frames, Pullback Double Groupoids, and Abelian Kernel Extensions |
| `GrayCategory/BoxCategory` | 4 | Box-Categories |
| `GrayCategory/LaxGray` | 41 | Lax, Pseudo, and Strict Gray-Categories |
| `GrayCategory/OplaxGray` | 20 | Oplax Gray-Categories and Yang–Baxter Coherence |
| `GrayCategory/OplaxTwoTrans` | 31 | Oplax $2$-Natural Transformations and Modifications |
| `GrayCategory/Sesquicategory` | 16 | Sesquicategories and Two-Categories via Interchange |
| `GrayCategory/TwoCatGray` | 19 | The Oplax Gray-Category of Small $2$-Categories |
| `GrayCategory/TwoCatLax` | 44 | Lax $2$-Natural Transformations and the Lax Gray-Category of Small $2$-Categories |
| `GrayCategory/TwoCatPseudo` | 37 | Pseudonatural Transformations and the Pseudo Gray-Category of Small $2$-Categories |
| `GrayCategory/TwoCatStrict` | 36 | Strict $2$-Natural Transformations and the Strict $3$-Category of Small $2$-Categories |
| `GrayCategory/TwoFunctor` | 33 | Strict $2$-Functors and the Category of Small $2$-Categories |
| `InternalEquivalence` | 36 | Internal Equivalences, Local Pseudofunctorial Properties, and Pointwise Strong Equivalences |
| `Quintet` | 59 | Quintet Double Categories, Pseudo Double Functors, Conjoints, Companions, and Tabulators |
| `Strictification` | 35 | Free Bicategory Normalization and Strictification via Induced Sub-Bicategories |
| `StructuredCospan` | 17 | Baez–Courser Structured Cospans and Their Double Categories |
| `TwoMonad/Basic` | 34 | Strict 2-Monads and Strict 2-Natural Transformations |
| `TwoMonad/PseudoAlgebra` | 36 | Pseudo-Algebras, Lax Morphisms, and Algebra 2-Cells for Strict 2-Monads |
| `Yoneda` | 7 | The Bicategorical Yoneda Lemma and Local Equivalence of the 2-Yoneda Embedding |

### Biequivalences, Whitehead's Criterion, and Separation Witnesses

`PaperLib.CategoryTheory.HigherDimensional.Biequivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/Biequivalence.lean) · 38 public theorems · 34 definitions · 1,073 lines

This module establishes the equivalence-relation operations (`refl`, `symm`, `trans`) on `TauCeti.Biequivalence`, proves Whitehead's theorem characterizing biequivalence pseudofunctors as biessentially surjective local equivalences, and constructs `[Nontrivial]` separation witnesses for each Whitehead condition.

**Main declarations**

- `TauCeti.Biequivalence.refl`, `TauCeti.Biequivalence.symm`, `TauCeti.Biequivalence.trans`: reflexivity, symmetry, and transitivity of biequivalences.
- `TauCeti.Biequivalence.isBiessSurj_functor`, `TauCeti.Biequivalence.isLocalEquivalence_functor`, `CategoryTheory.Pseudofunctor.biequivalenceOfBiessSurjOfLocalEquivalence`, `CategoryTheory.Pseudofunctor.isBiequivalence_iff`, `CategoryTheory.Pseudofunctor.isBiequivalence_iff_locallyFull_locallyFaithful_locallyEssSurj`: Whitehead's criterion for bicategories.
- `CategoryTheory.Pseudofunctor.discreteFinInclusion`, `CategoryTheory.Pseudofunctor.abelianForget2Cells`, `CategoryTheory.Pseudofunctor.singleObjIntProj`, `CategoryTheory.Pseudofunctor.singleObjIntProjProd`, `CategoryTheory.Pseudofunctor.singleObjIntIncl`, `CategoryTheory.Pseudofunctor.singleObjIntInclProd`: concrete `[Nontrivial]` witnesses separating biessential surjectivity, local faithfulness, local fullness, and local essential surjectivity.

**Sources**: [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*; [Gordon, Power & Street 1995](https://doi.org/10.1090/memo/0558), *Coherence for tricategories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Strict Double Categories, Transpose Duality, and Canonical Models

`PaperLib.CategoryTheory.HigherDimensional.DoubleCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/DoubleCategory.lean) · 59 public theorems · 31 definitions · 1,091 lines

This module develops strict double categories in the sense of Ehresmann, Grandis–Paré, and Shulman, their underlying horizontal and vertical strict bicategories, transpose and horizontal opposite dualities, and the commutative-square and binary-relation canonical models:

1. **Strict double categories and strict double functors**: `CategoryTheory.StrictDoubleCategory` equips a vertical category `D` with horizontal proarrows `Pro a b`, strict horizontal units `hId` and horizontal composition `hComp`, and 2-dimensional squares `Sq M u v M'` supporting vertical composition `vCompSq`, horizontal composition `hCompSq`, and the middle-four interchange law `interchange`, together with globular horizontal and vertical 2-cells (`GlobularHorSq`, `GlobularVerSq`) and `CategoryTheory.StrictDoubleFunctor` with identity and composition (`StrictDoubleFunctor.id`, `StrictDoubleFunctor.comp`).
2. **Horizontal and vertical strict bicategories, transpose duality, and canonical models**:
- `CategoryTheory.HorBicat` equips any strict double category with `Bicategory` and `Bicategory.Strict` instances whose 1-morphisms are proarrows and whose 2-morphisms are globular horizontal squares, with functorial action `StrictDoubleFunctor.toHorStrictPseudofunctor`.
- `CategoryTheory.TransposeDouble` exchanges vertical morphisms and proarrows, satisfies an involutive round-trip isomorphism (`TransposeDouble.doubleTransposeTo`, `TransposeDouble.doubleTransposeFrom`), and yields the vertical strict bicategory `CategoryTheory.VerBicat`, while `CategoryTheory.HorOpDouble` reverses horizontal proarrows.
- `CategoryTheory.SquareDouble` builds the locally discrete strict double category of commutative squares in any category `C`, and `CategoryTheory.RelDouble` builds the locally thin strict double category of types, functions, and binary relations.

**Main declarations**

- `CategoryTheory.StrictDoubleCategory`, `CategoryTheory.StrictDoubleCategory.GlobularHorSq`, `CategoryTheory.StrictDoubleCategory.GlobularVerSq`, `CategoryTheory.StrictDoubleFunctor`: strict double categories, globular 2-cells, and strict double functors.
- `CategoryTheory.HorBicat`, `CategoryTheory.StrictDoubleFunctor.toHorStrictPseudofunctor`, `CategoryTheory.TransposeDouble`, `CategoryTheory.VerBicat`, `CategoryTheory.StrictDoubleFunctor.toVerStrictPseudofunctor`, `CategoryTheory.HorOpDouble`: horizontal and vertical strict bicategories, transpose duality, and horizontal opposite duality.
- `CategoryTheory.SquareDouble`, `CategoryTheory.RelDouble`: commutative-square and relational strict double categories.

**Sources**: [Grandis & Paré 1999](https://www.numdam.org/item/CTGDC_1999__40_3_162_0/), *Limits in double categories*; [Grandis & Paré 2004](https://openalex.org/W2255305994), *Adjoint for double categories*; [Shulman 2008](https://doi.org/10.70930/tac/2m83wy59), *Framed bicategories and monoidal fibrations*; [Fiore, Paoli & Pronk 2008](https://doi.org/10.2140/agt.2008.8.1855), *Model structures on the category of small double categories*


### Strict Double Groupoids, Coarse and Commuting Models, and the Core Groupoid

`PaperLib.CategoryTheory.HigherDimensional.DoubleGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/DoubleGroupoid.lean) · 72 public theorems · 26 definitions · 1,265 lines

This module develops strict double groupoids in the sense of Ehresmann, Brown–Mackenzie, and Andruskiewitsch–Natale, their horizontal side groupoids, the filling and slimness conditions, the coarse and commuting-subgroupoid models, and the Brown–Mackenzie core groupoid under standard Lean axioms:

1. **Strict double groupoids and horizontal side groupoids**: `CategoryTheory.DoubleGroupoid` extends `StrictDoubleCategory` and `Groupoid` with horizontal proarrow inverses `hInv`, vertical square inverses `vInvSq`, and horizontal square inverses `hInvSq`. Proarrow inverses assemble into `Groupoid (HorGroupoid D)`, and every `StrictDoubleFunctor` between double groupoids automatically preserves `hInv`, `vInvSq`, and `hInvSq` (`StrictDoubleFunctor.mapPro_hInv`, `StrictDoubleFunctor.mapSq_vInvSq`, `StrictDoubleFunctor.mapSq_hInvSq`).
2. **Filling condition, slimness, coarse double groupoids, and commuting subgroupoids**: `DoubleGroupoid.HasFillingCondition` and `DoubleGroupoid.IsSlim` formalize corner filling and boundary-determined squares. `CategoryTheory.CoarseDouble` equips any object map `φ : V → H` between groupoids with a slim double groupoid of `PUnit` squares, yielding the universal comparison functor `DoubleGroupoid.toCoarse` together with `DoubleGroupoid.isSlim_iff_injective_toCoarse`. `CategoryTheory.SquareDouble` on a groupoid `G` is a slim double groupoid satisfying the filling condition, and `CategoryTheory.CommutingSubdouble` constructs the slim double groupoid of commuting squares between two wide subgroupoids `H, V : Subgroupoid G` together with its faithful inclusions into `SquareDouble G` and `CoarseDouble G G id`.
3. **Brown–Mackenzie core groupoid and wide subgroupoid intersection**: For any (not necessarily slim) double groupoid `D`, `CategoryTheory.CoreGroupoid D` forms a groupoid whose morphisms `x ⟶ y` are triples `(ver, hor, sq)` with `sq : Sq (hId x.as) (𝟙 x.as) ver hor`, equipped with projections `CoreGroupoid.verFunctor` and `CoreGroupoid.horFunctor` and functorial action `StrictDoubleFunctor.mapCore`. For `CommutingSubdouble H V hH hV`, every core morphism satisfies `α.ver.1 = α.hor.1`, inducing an explicit isomorphism `CommutingSubdouble.coreGrpdIsoInf` in `Grpd` with `(H ⊓ V).objs`.

**Main declarations**

- `CategoryTheory.DoubleGroupoid`, `CategoryTheory.DoubleGroupoid.HasFillingCondition`, `CategoryTheory.DoubleGroupoid.IsSlim`: strict double groupoids, corner filling, and slimness.
- `CategoryTheory.HorGroupoid`, `CategoryTheory.StrictDoubleFunctor.toHorFunctor`, `CategoryTheory.StrictDoubleFunctor.mapPro_hInv`, `CategoryTheory.StrictDoubleFunctor.mapSq_vInvSq`, `CategoryTheory.StrictDoubleFunctor.mapSq_hInvSq`: horizontal side groupoid and automatic preservation of horizontal and vertical inverses by strict double functors.
- `CategoryTheory.CoarseDouble`, `CategoryTheory.DoubleGroupoid.toCoarse`, `CategoryTheory.DoubleGroupoid.isSlim_iff_injective_toCoarse`, `CategoryTheory.SquareDouble.instDoubleGroupoid`, `CategoryTheory.CommutingSubdouble`: coarse, commutative-square, and commuting-subgroupoid double groupoids.
- `CategoryTheory.CoreGroupoid`, `CategoryTheory.CoreGroupoid.Hom`, `CategoryTheory.CoreGroupoid.instGroupoid`, `CategoryTheory.CoreGroupoid.verFunctor`, `CategoryTheory.CoreGroupoid.horFunctor`, `CategoryTheory.StrictDoubleFunctor.mapCore`, `CategoryTheory.CommutingSubdouble.coreHomEquiv`, `CategoryTheory.CommutingSubdouble.coreGrpdIsoInf`: Brown–Mackenzie core groupoid and its identification with the intersection of wide subgroupoids.

**Sources**: [Brown & Spencer 1976](https://openalex.org/W1482405718), *Double groupoids and crossed modules*; [Brown & Mackenzie 1992](https://doi.org/10.1016/0022-4049(92)90145-6), *Determination of a double Lie groupoid by its core diagram*; [Andruskiewitsch & Natale 2005](https://doi.org/10.1016/j.aim.2005.02.008), *Tensor categories attached to double groupoids*


### Slim Frames, Pullback Double Groupoids, and Abelian Kernel Extensions

`PaperLib.CategoryTheory.HigherDimensional.DoubleGroupoidExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/DoubleGroupoidExtension.lean) · 22 public theorems · 18 definitions · 890 lines

This module develops the slim frame of a strict double groupoid, pullback (induced) double groupoids along object maps, and non-slim abelian kernel extensions following Brown–Mackenzie (1992) and Andruskiewitsch–Natale (2009), under standard Lean axioms:

1. **Slim frame of a double groupoid (`DoubleFrame D`)**: `CategoryTheory.DoubleFrame` collapses parallel squares with fixed boundary `(M, u, v, M')` to propositional inhabitation `PLift (Nonempty (Sq M u v M'))`, producing a slim strict double groupoid equipped with a square-surjective strict double functor `DoubleFrame.proj`. A double groupoid `D` is slim if and only if `DoubleFrame.proj` is bijective on squares for every fixed boundary (`DoubleFrame.isSlim_iff_bijective_proj`), and every double groupoid admits a square section `DoubleFrame.Section` (`DoubleFrame.instNonemptySection`).
2. **Pullback double groupoids (`PullbackDouble π`)**: `CategoryTheory.PullbackDouble` pulls a strict double groupoid `D` back along an arbitrary map `π : E → D`, preserving slimness (`PullbackDouble.isSlim_of_isSlim`) and, when `π` is surjective, the corner filling condition (`PullbackDouble.hasFillingCondition_of_surjective`). Over a trivial bundle `Prod.fst : D × F → D`, lifts `PullbackDouble.CornerLift` of any fixed base square correspond bijectively to `F × F × F × F` (`PullbackDouble.prodCornerLiftEquiv`). Any section `σ : D → E` with `∀ x, π (σ x) = x` induces a strict double functor lift `PullbackDouble.sectionFunctor`, and pulling back `CommutingSubdouble H V hH hV` along `π : E → G` agrees strictly with `CommutingSubdouble` of the comapped subgroupoids on `InducedCategory G π` (`PullbackDouble.toComapCommutingSubdouble`, `PullbackDouble.fromComapCommutingSubdouble`).
3. **Abelian kernel extensions (`AbelianKernelDouble D K`)**: For any strict double groupoid `D` and additive commutative group `K`, `CategoryTheory.AbelianKernelDouble` multiplies each square set by `K` with additive vertical and horizontal composition (interchange holding via `add_add_add_comm`). We construct the projection `AbelianKernelDouble.proj`, zero section `AbelianKernelDouble.zeroSection`, fiber bijections `AbelianKernelDouble.sqFiberEquiv` and `AbelianKernelDouble.sqEquivOfIsSlim`, and establish non-slimness when `[Nonempty D] [Nontrivial K]` (`AbelianKernelDouble.not_isSlim`) alongside slimness when `D` is slim and `[Subsingleton K]` (`AbelianKernelDouble.isSlim_of_subsingleton`).

**Main declarations**

- `CategoryTheory.DoubleFrame`, `CategoryTheory.DoubleFrame.proj`, `CategoryTheory.DoubleFrame.isSlim_iff_bijective_proj`, `CategoryTheory.DoubleFrame.not_isSlim_iff_exists_not_injective_proj`, `CategoryTheory.DoubleFrame.Section`, `CategoryTheory.DoubleFrame.instNonemptySection`: slim frame of a double groupoid, square-bijectivity criterion for slimness, and sections.
- `CategoryTheory.PullbackDouble`, `CategoryTheory.PullbackDouble.proj`, `CategoryTheory.PullbackDouble.isSlim_of_isSlim`, `CategoryTheory.PullbackDouble.hasFillingCondition_of_surjective`, `CategoryTheory.PullbackDouble.CornerLift`, `CategoryTheory.PullbackDouble.prodCornerLiftEquiv`, `CategoryTheory.PullbackDouble.sectionFunctor`, `CategoryTheory.PullbackDouble.toComapCommutingSubdouble`, `CategoryTheory.PullbackDouble.fromComapCommutingSubdouble`: pullback double groupoids, trivial-bundle corner fibers, section lifts, and compatibility with commuting wide subgroupoids.
- `CategoryTheory.AbelianKernelDouble`, `CategoryTheory.AbelianKernelDouble.proj`, `CategoryTheory.AbelianKernelDouble.zeroSection`, `CategoryTheory.AbelianKernelDouble.sqFiberEquiv`, `CategoryTheory.AbelianKernelDouble.sqEquivOfIsSlim`, `CategoryTheory.AbelianKernelDouble.not_isSlim`, `CategoryTheory.AbelianKernelDouble.isSlim_of_subsingleton`: trivial abelian kernel double groupoid extensions and sharpness of non-slimness.

**Sources**: [Brown & Mackenzie 1992](https://doi.org/10.1016/0022-4049(92)90145-6), *Determination of a double Lie groupoid by its core diagram*; [Brown & Spencer 1976](https://openalex.org/W1482405718), *Double groupoids and crossed modules*; [Andruskiewitsch & Natale 2005](https://doi.org/10.1016/j.aim.2005.02.008), *Tensor categories attached to double groupoids*


### Box-Categories

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.BoxCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/BoxCategory.lean) · 4 public theorems · 11 definitions · 384 lines

Formalizes **box-categories** in the sense of Street and Morehouse: a sesquicategory of $0$-cells, $1$-cells, and $2$-cells enriched with $3$-cells (globes between parallel $2$-cells) carrying:

1. Vertical composition of $3$-cells along $2$-cells (`Category (α ⟶ α')` via `cellHomCategory`, eq. `(strict 3-cell composition)`).
2. Horizontal composition of $3$-cells along $1$-cells (`hComp₃`, `·₃`), forming a strict category on `(f, Γ)` for each pair of $0$-cells `A, B : C` (`hComp₃_id_left`, `hComp₃_id_right`, `hComp₃_assoc`, eq. `(strict 3-cell horizontal composition)`), preserving identities (`hComp₃_id`), and satisfying middle-four exchange with vertical $3$-cell composition (`middle_four_exchange₃`, eq. `(3-cell exchange law)`).
3. Left and right $1$-cell whiskering of $3$-cells (`◁₃`, `▷₃`) satisfying functoriality in both vertical and horizontal $3$-cell composition (eq. `(3-whiskering functoriality)`), whiskering algebra laws with `eqToHom` along $1$-cell units and associativity (eq. `(3-cell whiskering algebra laws)`), and the $3$-whiskering bialgebra law (eq. `(3-cell whiskering bialgebra law)`).
4. **Hom $2$-categories (`BoxCategory.homTwoCategory`)**: for each pair of $0$-cells `A, B : C`, the $1$-cells `A ⟶ B`, $2$-cells, and $3$-cells form a `TwoCategory` (defined as an `@[instance_reducible] def` to avoid an instance diamond with `Sesquicategory.homCategory`), together with concrete `[Nontrivial]` models (`BoxCategory.ofTwoCategory`, `BoxCategory.NonStrictTwoCatBox`, and `BoxCategory.not_twoCategory_nonStrictTwoCatBox`) witnessing that box-categories strictly generalize $2$-categories.

**Main declarations**

- `CategoryTheory.BoxCategory`, `CategoryTheory.BoxCategory.hComp₃`, `CategoryTheory.BoxCategory.whiskerLeft₃`, `CategoryTheory.BoxCategory.whiskerRight₃`.
- `CategoryTheory.BoxCategory.hComp₃_id_left`, `CategoryTheory.BoxCategory.hComp₃_id_right`, `CategoryTheory.BoxCategory.hComp₃_assoc`, `CategoryTheory.BoxCategory.middle_four_exchange₃`, `CategoryTheory.BoxCategory.whiskerLeft₃_hComp₃`, `CategoryTheory.BoxCategory.whiskerRight₃_hComp₃`.
- `CategoryTheory.BoxCategory.homTwoCategory`, `CategoryTheory.BoxCategory.ofTwoCategory`.
- `CategoryTheory.BoxCategory.NonStrictTwoCatBox`, `CategoryTheory.BoxCategory.not_twoCategory_nonStrictTwoCatBox`.

**Sources**: [Gordon, Power & Street 1995](https://doi.org/10.1090/memo/0558), *Coherence for tricategories*; [Crans 1999](https://doi.org/10.70930/tac/qd2gn9di), *A tensor product for Gray-categories*; [Gurski 2013](https://doi.org/10.1017/cbo9781139542333), *Coherence in Three-Dimensional Category Theory*


### Lax, Pseudo, and Strict Gray-Categories

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.LaxGray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/LaxGray.lean) · 41 public theorems · 21 definitions · 743 lines

Formalizes lax Gray-categories (`CategoryTheory.LaxGrayCategory`), pseudo Gray-categories (`CategoryTheory.PseudoGrayCategory`), strict $3$-categories (`CategoryTheory.StrictThreeCategory`), and a concrete three-object Heisenberg-type oplax Gray-category (`CategoryTheory.OplaxGrayCategory.NonStrictGray`) whose interchanger $3$-cells are non-invertible, separating oplax Gray-categories from pseudo Gray-categories and strict $3$-categories under standard Lean axioms.

**Main declarations**

- `CategoryTheory.LaxGrayCategory`, `CategoryTheory.LaxGrayCategory.laxInterchange`.
- `CategoryTheory.PseudoGrayCategory`, `CategoryTheory.PseudoGrayCategory.toLaxGrayCategory`.
- `CategoryTheory.StrictThreeCategory`, `CategoryTheory.StrictThreeCategory.toTwoCategory`, `CategoryTheory.StrictThreeCategory.ofTwoCategory`, `CategoryTheory.StrictThreeCategory.toPseudoGrayCategory`.
- `CategoryTheory.OplaxGrayCategory.NonStrictGray`, `CategoryTheory.OplaxGrayCategory.NonStrictGray.not_isIso_interchange_nonStrictGray`, `CategoryTheory.OplaxGrayCategory.NonStrictGray.not_pseudoGrayCategory_nonStrictGray`, `CategoryTheory.OplaxGrayCategory.NonStrictGray.not_strictThreeCategory_nonStrictGray`.

**Sources**: [Gordon, Power & Street 1995](https://doi.org/10.1090/memo/0558), *Coherence for tricategories*; [Crans 1999](https://doi.org/10.70930/tac/qd2gn9di), *A tensor product for Gray-categories*; [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Gurski 2013](https://doi.org/10.1017/cbo9781139542333), *Coherence in Three-Dimensional Category Theory*


### Oplax Gray-Categories and Yang–Baxter Coherence

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.OplaxGray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/OplaxGray.lean) · 20 public theorems · 4 definitions · 493 lines

Formalizes **oplax Gray-categories** (`CategoryTheory.OplaxGrayCategory`) and the Yang–Baxter coherence identity on top of `CategoryTheory.BoxCategory`:

1. **Oplax Gray-categories (`CategoryTheory.OplaxGrayCategory`)**: a box-category equipped with interchanger $3$-cells `interchange α β : (α ▷₂ g) ≫ (f' ◁₂ β) ⟶ (f ◁₂ β) ≫ (α ▷₂ g')` satisfying composite interchanger unit and binary laws, extremal and medial whiskering laws, and interchanger naturality in both indices.
2. **Derived ternary whiskered interchangers & Yang–Baxter coherence equation**: `interchangeLeft`, `interchangeRight`, `interchangeMedial` along $1$-cells, $3$-cell composite interchanger helpers, and the Yang–Baxter coherence identity `OplaxGrayCategory.yang_baxter` connecting `(α, β, γ)` along the compatible middle boundary `g'` on the left-hand side and `g` on the right-hand side.

**Main declarations**

- `CategoryTheory.OplaxGrayCategory`, `CategoryTheory.OplaxGrayCategory.interchange`.
- `CategoryTheory.OplaxGrayCategory.interchangeLeft`, `CategoryTheory.OplaxGrayCategory.interchangeRight`, `CategoryTheory.OplaxGrayCategory.interchangeMedial`, `CategoryTheory.OplaxGrayCategory.yang_baxter`.

**Sources**: [Crans 1999](https://doi.org/10.70930/tac/qd2gn9di), *A tensor product for Gray-categories*; [Gordon, Power & Street 1995](https://doi.org/10.1090/memo/0558), *Coherence for tricategories*; [Joyal & Street 1991](https://doi.org/10.1016/0001-8708(91)90003-p), *The geometry of tensor calculus, I*


### Oplax $2$-Natural Transformations and Modifications

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.OplaxTwoTrans` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/OplaxTwoTrans.lean) · 31 public theorems · 17 definitions · 765 lines

Formalizes oplax $2$-natural transformations (`CategoryTheory.OplaxTwoTrans`), modifications (`CategoryTheory.TwoModification`), and canonical oplax interchangers (`OplaxTwoTrans.interchange`) between strict $2$-functors (`CategoryTheory.TwoFunctor`):

1. **Oplax $2$-natural transformations (`OplaxTwoTrans`)**: vertical composition (`vcomp`), strict functor whiskerings (`whiskerLeft`, `whiskerRight`), `instCategoryTwoFunctor`, and round-trip bridges to Mathlib's `Oplax.OplaxTrans`.
2. **Modifications (`TwoModification`)**: vertical and horizontal $3$-cell compositions (`vcomp`, `hComp₃`), functor whiskerings (`whiskerLeft`, `whiskerRight`), vertical isomorphism lift (`isoMk`, `isIso_of_isIso_app`), and round-trip bridges to Mathlib's `Oplax.OplaxTrans.Modification`.
3. **Interchanger modifications (`OplaxTwoTrans.interchange`)**: canonical interchanger modification whose component at `A` is `β.nat (α.app A)`.

**Main declarations**

- `CategoryTheory.OplaxTwoTrans`, `CategoryTheory.OplaxTwoTrans.vcomp`, `CategoryTheory.OplaxTwoTrans.whiskerLeft`, `CategoryTheory.OplaxTwoTrans.whiskerRight`, `CategoryTheory.OplaxTwoTrans.toMathlib`, `CategoryTheory.OplaxTwoTrans.ofMathlib`, `CategoryTheory.OplaxTwoTrans.interchange`.
- `CategoryTheory.TwoModification`, `CategoryTheory.TwoModification.hComp₃`, `CategoryTheory.TwoModification.whiskerLeft`, `CategoryTheory.TwoModification.whiskerRight`, `CategoryTheory.TwoModification.isoMk`, `CategoryTheory.TwoModification.isIso_of_isIso_app`, `CategoryTheory.TwoModification.toMathlib`, `CategoryTheory.TwoModification.ofMathlib`.

**Sources**: [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Crans 1999](https://doi.org/10.70930/tac/qd2gn9di), *A tensor product for Gray-categories*


### Sesquicategories and Two-Categories via Interchange

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.Sesquicategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/Sesquicategory.lean) · 16 public theorems · 12 definitions · 516 lines

Formalizes sesquicategories and $2$-categories in the style of Street and Morehouse:

1. **Sesquicategories (`CategoryTheory.Sesquicategory`)**: a category of $0$-cells and $1$-cells equipped with vertical hom-categories of $2$-cells and left/right $1$-cell whiskering operations satisfying strict $2$-cell composition, $2$-whiskering functoriality, $2$-whiskering algebra laws (compatibilities with $1$-cell identity and composition modulo `eqToHom` reassociation), and the $2$-whiskering bialgebra law.
2. **$2$-Categories (`CategoryTheory.TwoCategory`)**: a sesquicategory satisfying the interchange law `(α ▷₂ g) ≫ (f' ◁₂ β) = (f ◁₂ β) ≫ (α ▷₂ g')`, together with derived horizontal composition `hComp₂`, proof that $(0\text{-cells}, 2\text{-cells})$ form a category (`hComp₂_id_left`, `hComp₂_id_right`, `hComp₂_assoc`), and the middle-four exchange law (`middle_four_exchange`).
3. **Strict bicategory bridge and separation witnesses**: conversions `TwoCategory.toBicategory` (with `Bicategory.Strict`) and `TwoCategory.ofStrictBicategory`, a canonical `TwoCategory` instance on `Cat.{v, u}`, and a concrete `[Nontrivial]` sesquicategory (`NonInterchangeSesqui`) witnessing that sesquicategories strictly generalize $2$-categories.

**Main declarations**

- `CategoryTheory.Sesquicategory`, `CategoryTheory.Sesquicategory.whiskerLeft`, `CategoryTheory.Sesquicategory.whiskerRight`.
- `CategoryTheory.TwoCategory`, `CategoryTheory.TwoCategory.hComp₂`, `CategoryTheory.TwoCategory.hComp₂_def`, `CategoryTheory.TwoCategory.hComp₂_id_left`, `CategoryTheory.TwoCategory.hComp₂_id_right`, `CategoryTheory.TwoCategory.hComp₂_assoc`, `CategoryTheory.TwoCategory.middle_four_exchange`.
- `CategoryTheory.TwoCategory.toBicategory`, `CategoryTheory.TwoCategory.instStrictToBicategory`, `CategoryTheory.TwoCategory.ofStrictBicategory`, `CategoryTheory.TwoCategory.cat`.
- `CategoryTheory.Sesquicategory.NonInterchangeSesqui`, `CategoryTheory.Sesquicategory.not_twoCategory_nonInterchangeSesqui`.

**Sources**: [Street 1996](https://doi.org/10.1016/s1570-7954(96)80019-2), *Categorical Structures*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


### The Oplax Gray-Category of Small $2$-Categories

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.TwoCatGray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/TwoCatGray.lean) · 19 public theorems · 21 definitions · 712 lines

Formalizes the canonical `Sesquicategory`, `BoxCategory`, and `OplaxGrayCategory` instances on `CategoryTheory.TwoCat` (re-exporting `TwoFunctor`, `OplaxTwoTrans`, and `TwoModification`), where `(OplaxGrayCategory.interchange α β).app A = β.nat (α.app A)` definitionally (`rfl`), together with an explicit universe-polymorphic separation witness proving that `TwoCat.{u}` is neither a `PseudoGrayCategory` nor a `StrictThreeCategory`.

**Main declarations**

- `CategoryTheory.TwoCat.instSesquicategoryTwoCat`, `CategoryTheory.TwoCat.instBoxCategoryTwoCat`, `CategoryTheory.TwoCat.instOplaxGrayCategoryTwoCat`.
- `CategoryTheory.TwoCat.whiskerLeft_twoCat_app`, `CategoryTheory.TwoCat.whiskerRight_twoCat_app`, `CategoryTheory.TwoCat.hComp₃_twoCat_app`, `CategoryTheory.TwoCat.whiskerLeft₃_twoCat_app`, `CategoryTheory.TwoCat.whiskerRight₃_twoCat_app`, `CategoryTheory.TwoCat.interchange_twoCat_app`.
- `CategoryTheory.TwoCat.not_isIso_interchange_twoCat`, `CategoryTheory.TwoCat.not_pseudoGrayCategory_twoCat`, `CategoryTheory.TwoCat.not_strictThreeCategory_twoCat`.

**Sources**: [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Crans 1999](https://doi.org/10.70930/tac/qd2gn9di), *A tensor product for Gray-categories*; [Gordon, Power & Street 1995](https://doi.org/10.1090/memo/0558), *Coherence for tricategories*; [Gurski 2013](https://doi.org/10.1017/cbo9781139542333), *Coherence in Three-Dimensional Category Theory*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


### Lax $2$-Natural Transformations and the Lax Gray-Category of Small $2$-Categories

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.TwoCatLax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/TwoCatLax.lean) · 44 public theorems · 29 definitions · 1,359 lines

Formalizes lax $2$-natural transformations (`CategoryTheory.LaxTwoTrans`), lax modifications (`CategoryTheory.LaxTwoModification`), and the canonical `LaxGrayCategory` structure on small strict $2$-categories (`CategoryTheory.TwoCatLax`):

1. **Lax $2$-natural transformations (`LaxTwoTrans`)**: component $1$-cells `app A` and reversed arrow-component $2$-cells `nat f : app A ≫ G.map f ⟶ F.map f ≫ app B`, equipped with vertical composition (`vcomp`), strict $2$-functor whiskerings (`whiskerLeft`, `whiskerRight`), round-trip bridges (`toMathlib`, `ofMathlib`) to Mathlib's `Oplax.LaxTrans`, and mutually inverse bridges (`PseudoTwoTrans.toLaxTwoTrans`, `LaxTwoTrans.toPseudoTwoTrans`) between pseudonatural transformations and vertically invertible lax $2$-natural transformations.
2. **Lax modifications and the lax interchanger (`LaxTwoModification`, `LaxTwoTrans.laxInterchange`)**: vertical and horizontal $3$-cell compositions (`vcomp`, `hComp₃`), strict $2$-functor whiskerings (`whiskerLeft`, `whiskerRight`), pointwise vertical isomorphism characterization (`isoMk`, `isIso_of_isIso_app`), round-trip bridges to Mathlib's `Oplax.LaxTrans.Modification`, and the canonical lax interchanger modification whose component at `A` is `β.nat (α.app A)`.
3. **The lax Gray-category `TwoCatLax.{u}`**: wrapper around `TwoCat.{u}` (with wrapped $1$-cells `TwoCatLax.Hom` avoiding hom-category instance diamonds with `OplaxTwoTrans`) carrying canonical `Sesquicategory`, `BoxCategory`, and `LaxGrayCategory` instances, together with explicit universe-polymorphic separation witnesses (`not_strict_whisker_exchange_twoCatLax`, `not_isIso_laxInterchange_twoCatLax`, `not_twoCategory_twoCatLax`).

**Main declarations**

- `CategoryTheory.LaxTwoTrans`, `CategoryTheory.LaxTwoTrans.id`, `CategoryTheory.LaxTwoTrans.vcomp`, `CategoryTheory.LaxTwoTrans.whiskerLeft`, `CategoryTheory.LaxTwoTrans.whiskerRight`, `CategoryTheory.LaxTwoTrans.toMathlib`, `CategoryTheory.LaxTwoTrans.ofMathlib`, `CategoryTheory.LaxTwoTrans.toPseudoTwoTrans`, `CategoryTheory.PseudoTwoTrans.toLaxTwoTrans`, `CategoryTheory.LaxTwoTrans.laxInterchange`.
- `CategoryTheory.LaxTwoModification`, `CategoryTheory.LaxTwoModification.hComp₃`, `CategoryTheory.LaxTwoModification.whiskerLeft`, `CategoryTheory.LaxTwoModification.whiskerRight`, `CategoryTheory.LaxTwoModification.isoMk`, `CategoryTheory.LaxTwoModification.isIso_of_isIso_app`, `CategoryTheory.LaxTwoModification.toMathlib`, `CategoryTheory.LaxTwoModification.ofMathlib`.
- `CategoryTheory.LaxTwoTrans.instCategoryLaxTwoTrans`, `CategoryTheory.instCategoryTwoFunctorLax`.
- `CategoryTheory.TwoCatLax`, `CategoryTheory.TwoCatLax.Hom`, `CategoryTheory.TwoCatLax.instSesquicategoryTwoCatLax`, `CategoryTheory.TwoCatLax.instBoxCategoryTwoCatLax`, `CategoryTheory.TwoCatLax.instLaxGrayCategoryTwoCatLax`.
- `CategoryTheory.TwoCatLax.not_strict_whisker_exchange_twoCatLax`, `CategoryTheory.TwoCatLax.not_isIso_laxInterchange_twoCatLax`, `CategoryTheory.TwoCatLax.not_twoCategory_twoCatLax`.

**Sources**: [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*; [Crans 1999](https://doi.org/10.70930/tac/qd2gn9di), *A tensor product for Gray-categories*


### Pseudonatural Transformations and the Pseudo Gray-Category of Small $2$-Categories

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.TwoCatPseudo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/TwoCatPseudo.lean) · 37 public theorems · 19 definitions · 677 lines

Formalizes pseudonatural transformations (`CategoryTheory.PseudoTwoTrans`) between strict $2$-functors and the canonical `PseudoGrayCategory` structure on small strict $2$-categories (`CategoryTheory.TwoCatPseudo`):

1. **Pseudonatural transformations (`PseudoTwoTrans`)**: oplax $2$-natural transformations whose arrow-component $2$-cells `nat f` are vertically invertible, equipped with vertical composition (`vcomp`), strict $2$-functor whiskerings (`whiskerLeft`, `whiskerRight`), and round-trip bridges (`toMathlib`, `ofMathlib`) to Mathlib's `Oplax.StrongTrans`.
2. **The pseudo Gray-category `TwoCatPseudo.{u}`**: wrapper around `TwoCat.{u}` (with wrapped $1$-cells `TwoCatPseudo.Hom` avoiding hom-category instance diamonds with `OplaxTwoTrans`) carrying canonical `Sesquicategory`, `BoxCategory`, `OplaxGrayCategory`, and `PseudoGrayCategory` instances with invertible interchangers `(OplaxGrayCategory.interchange α β).app A = β.nat (α.app A)`.
3. **Non-strictness separation (`not_strict_whisker_exchange_twoCatPseudo`, `not_strictThreeCategory_twoCatPseudo`)**: an explicit universe-polymorphic $2$-category with distinct isomorphic $1$-cells witnessing that `TwoCatPseudo.{u}` violates strict $2$-cell interchange and is not a `StrictThreeCategory`.

**Main declarations**

- `CategoryTheory.PseudoTwoTrans`, `CategoryTheory.PseudoTwoTrans.id`, `CategoryTheory.PseudoTwoTrans.vcomp`, `CategoryTheory.PseudoTwoTrans.whiskerLeft`, `CategoryTheory.PseudoTwoTrans.whiskerRight`, `CategoryTheory.PseudoTwoTrans.toMathlib`, `CategoryTheory.PseudoTwoTrans.ofMathlib`.
- `CategoryTheory.PseudoTwoTrans.instCategoryPseudoTwoTrans`, `CategoryTheory.instCategoryTwoFunctorPseudo`.
- `CategoryTheory.TwoCatPseudo`, `CategoryTheory.TwoCatPseudo.Hom`, `CategoryTheory.TwoCatPseudo.instSesquicategoryTwoCatPseudo`, `CategoryTheory.TwoCatPseudo.instBoxCategoryTwoCatPseudo`, `CategoryTheory.TwoCatPseudo.instOplaxGrayCategoryTwoCatPseudo`, `CategoryTheory.TwoCatPseudo.instPseudoGrayCategoryTwoCatPseudo`.
- `CategoryTheory.TwoCatPseudo.not_strict_whisker_exchange_twoCatPseudo`, `CategoryTheory.TwoCatPseudo.not_twoCategory_twoCatPseudo`, `CategoryTheory.TwoCatPseudo.not_strictThreeCategory_twoCatPseudo`.

**Sources**: [Gray 1974](https://doi.org/10.1007/bfb0061280), *Formal Category Theory: Adjointness for 2-Categories*; [Gordon, Power & Street 1995](https://doi.org/10.1090/memo/0558), *Coherence for tricategories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Crans 1999](https://doi.org/10.70930/tac/qd2gn9di), *A tensor product for Gray-categories*


### Strict $2$-Natural Transformations and the Strict $3$-Category of Small $2$-Categories

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.TwoCatStrict` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/TwoCatStrict.lean) · 36 public theorems · 15 definitions · 783 lines

Formalizes strict $2$-natural transformations (`CategoryTheory.StrictTwoTrans`) between strict $2$-functors and the canonical `TwoCategory` and `StrictThreeCategory` structures on small strict $2$-categories (`CategoryTheory.TwoCatStrict`):

1. **Strict $2$-natural transformations (`StrictTwoTrans`)**: component $1$-cells `app A` satisfying strict naturality `F.map f ≫ app B = app A ≫ G.map f` on $1$-cells and $2$-cell naturality modulo `eqToHom`, together with faithful embedding (`toOplax`) into `OplaxTwoTrans`, vertical composition (`vcomp`), and strict $2$-functor whiskerings (`whiskerLeft`, `whiskerRight`).
2. **Modification operations and strict interchanger (`StrictTwoTrans.hComp₃`, `modWhiskerLeft`, `modWhiskerRight`, `interchange`)**: transported modification operations whose interchanger reduces componentwise to `eqToHom (β.nat_eq (α.app A))`.
3. **The strict $3$-category `TwoCatStrict.{u}`**: wrapper around `TwoCat.{u}` (with wrapped $1$-cells `TwoCatStrict.Hom` avoiding hom-category instance diamonds with `OplaxTwoTrans`) carrying canonical `Sesquicategory`, `TwoCategory`, `BoxCategory`, `OplaxGrayCategory`, and `StrictThreeCategory` instances, plus separation showing `StrictTwoTrans.toOplax` is not surjective (`sepBeta` fails strict naturality).

**Main declarations**

- `CategoryTheory.StrictTwoTrans`, `CategoryTheory.StrictTwoTrans.toOplax`, `CategoryTheory.StrictTwoTrans.id`, `CategoryTheory.StrictTwoTrans.vcomp`, `CategoryTheory.StrictTwoTrans.whiskerLeft`, `CategoryTheory.StrictTwoTrans.whiskerRight`, `CategoryTheory.StrictTwoTrans.hComp₃`, `CategoryTheory.StrictTwoTrans.modWhiskerLeft`, `CategoryTheory.StrictTwoTrans.modWhiskerRight`, `CategoryTheory.StrictTwoTrans.interchange`.
- `CategoryTheory.StrictTwoTrans.instCategoryStrictTwoTrans`, `CategoryTheory.instCategoryTwoFunctorStrict`.
- `CategoryTheory.TwoCatStrict`, `CategoryTheory.TwoCatStrict.Hom`, `CategoryTheory.TwoCatStrict.instSesquicategoryTwoCatStrict`, `CategoryTheory.TwoCatStrict.instTwoCategoryTwoCatStrict`, `CategoryTheory.TwoCatStrict.instBoxCategoryTwoCatStrict`, `CategoryTheory.TwoCatStrict.instOplaxGrayCategoryTwoCatStrict`, `CategoryTheory.TwoCatStrict.instStrictThreeCategoryTwoCatStrict`.
- `CategoryTheory.StrictTwoTrans.not_surjective_toOplax`.

**Sources**: [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Kelly 2005](http://www.tac.mta.ca/tac/reprints/articles/10/tr10abs.html), *Basic concepts of enriched category theory*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


### Strict $2$-Functors and the Category of Small $2$-Categories

`PaperLib.CategoryTheory.HigherDimensional.GrayCategory.TwoFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/GrayCategory/TwoFunctor.lean) · 33 public theorems · 21 definitions · 481 lines

Formalizes strict $2$-functors (`CategoryTheory.TwoFunctor`) and the bundled category of small strict $2$-categories (`CategoryTheory.TwoCat`):

1. **Strict $2$-functors (`TwoFunctor`)**: strict homomorphisms between `TwoCategory` types preserving $1$-cell identities and compositions on the nose, with extensionality (`ext`), horizontal composition/unit preservation (`map_hComp₂`, `map_hId₂`), and round-trip bridges to Mathlib's `StrictPseudofunctor` and `OplaxFunctor`.
2. **Bundled `TwoCat.{u}` and universe-lifted `TwoCategory.ULiftHom₂`**: small $2$-categories in `Type u` with strict $2$-functors as morphisms (`instCategoryTwoCat` with `rfl` unit and associativity laws), terminal $2$-category `TwoCat.terminal`, `StrictBicat` bridges, `TwoCat.cat0`, and `[Nontrivial TwoCat.{u}]`.

**Main declarations**

- `CategoryTheory.TwoFunctor`, `CategoryTheory.TwoFunctor.id`, `CategoryTheory.TwoFunctor.comp`, `CategoryTheory.TwoFunctor.ext`, `CategoryTheory.TwoFunctor.map_hComp₂`, `CategoryTheory.TwoFunctor.map_hId₂`, `CategoryTheory.TwoFunctor.toStrictPseudofunctor`, `CategoryTheory.TwoFunctor.ofStrictPseudofunctor`.
- `CategoryTheory.TwoCat`, `CategoryTheory.TwoCat.of`, `CategoryTheory.TwoCat.terminal`, `CategoryTheory.TwoCat.terminalFunctor`, `CategoryTheory.TwoCat.toStrictBicat`, `CategoryTheory.TwoCat.ofStrictBicat`, `CategoryTheory.TwoCat.cat0`.

**Sources**: [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### Internal Equivalences, Local Pseudofunctorial Properties, and Pointwise Strong Equivalences

`PaperLib.CategoryTheory.HigherDimensional.InternalEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/InternalEquivalence.lean) · 36 public theorems · 23 definitions · 957 lines

This module develops the calculus of internal equivalences in bicategories, representable characterizations via postcomposition and precomposition hom-functors, local and global Whitehead properties of pseudofunctors, pseudofunctorial preservation and local-equivalence reflection of internal equivalences, and the pointwise mate-conjugation characterization of strong equivalences in functor bicategories `B ⥤ᵖ C`.

**Main declarations**

- `CategoryTheory.Bicategory.isEquivalence_iff_exists_quasiInverse`, `CategoryTheory.Bicategory.postcompEquivalence`, `CategoryTheory.Bicategory.precompEquivalence`: quasi-inverse characterization of `CategoryTheory.Bicategory.IsEquivalence` (imported from `PaperLib.CategoryTheory.Bicategory.Homotopy`) and explicit hom-category equivalences induced by postcomposition and precomposition with an internal adjoint equivalence.
- `CategoryTheory.Pseudofunctor.IsLocallyFaithful`, `CategoryTheory.Pseudofunctor.IsLocallyFull`, `CategoryTheory.Pseudofunctor.IsLocallyEssSurj`, `CategoryTheory.Pseudofunctor.IsLocalEquivalence`, `CategoryTheory.Pseudofunctor.IsBiessSurj`, `CategoryTheory.Pseudofunctor.IsBiequivalence`: local and global Whitehead conditions on a pseudofunctor `F : B ⥤ᵖ C` (disjoint from Grothendieck-topology local predicates on `1`-functors), with closure under `Pseudofunctor.id` and `Pseudofunctor.comp`.
- `CategoryTheory.Pseudofunctor.isEquivalence_of_map`, `CategoryTheory.Pseudofunctor.isEquivalence_map_iff`, `CategoryTheory.Pseudofunctor.nonempty_equivalence_obj_iff`: local-equivalence reflection of internal equivalences and object equivalences (complementing `Pseudofunctor.mapEquivalence` and `Pseudofunctor.map_isEquivalence` from `PaperLib.CategoryTheory.Bicategory.Homotopy`).
- `CategoryTheory.Pseudofunctor.StrongTrans.equivOfApp`, `CategoryTheory.Pseudofunctor.StrongTrans.isEquivalence_app`, `CategoryTheory.Pseudofunctor.StrongTrans.isEquivalence_iff`: pointwise characterization of strong equivalences in the functor bicategory `B ⥤ᵖ C` via mate conjugation.
- `CategoryTheory.Pseudofunctor.idCompEquiv`, `CategoryTheory.Pseudofunctor.compIdEquiv`, `CategoryTheory.Pseudofunctor.compAssocEquiv`, `CategoryTheory.Pseudofunctor.whiskerLeftEquiv`, `CategoryTheory.Pseudofunctor.whiskerRightEquiv`: unitor, associator, and whiskering equivalences for pseudofunctor composition.
- `CategoryTheory.Bicategory.isEquivalence_toLoc_iff`, `CategoryTheory.Bicategory.not_isEquivalence_natShiftEndo`, `CategoryTheory.Bicategory.exists_isEquivalence_and_not_natShiftTwoBicategory`: locally discrete internal-equivalence characterization and `[Nontrivial]` separation witnesses.

**Sources**: [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*; [Street 1996](https://doi.org/10.1016/s1570-7954(96)80019-2), *Categorical Structures*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


### Quintet Double Categories, Pseudo Double Functors, Conjoints, Companions, and Tabulators

`PaperLib.CategoryTheory.HigherDimensional.Quintet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/Quintet.lean) · 59 public theorems · 32 definitions · 1,481 lines

Develops: (1) `LaxQuintetDouble` (`K^□_lax`) and `OplaxQuintetDouble` (`K^□_oplax`) for a strict bicategory `K`, with `TransposeDouble (LaxQuintetDouble K) ≅ OplaxQuintetDouble K`; (2) `PseudoDoubleFunctor` between strict double categories, with `ofStrict`, `id`, `comp`, `transpose`, `horOp`, `toHorPseudofunctor`, and `toVerPseudofunctor`; (3) `DoubleConjoint`, `DoubleCompanion`, horizontal opposite duality, preservation under `PseudoDoubleFunctor`, and `mapHorOpConjointToCompanion`; (4) `VerticalTabulatorCone` and `IsVerticalTabulator` (Paré 2011, Definition 3.21) with `lift`, `liftSq`, and `uniqueIso`.

**Public declarations** (extracted from source; the module docstring lists none)

`LaxQuintetDouble`, `ofHom`, `toHom`, `OplaxQuintetDouble`, `ofHom`, `toHom`, `transposeIsoOplaxTo`, `transposeIsoOplaxFrom`, `PseudoDoubleFunctor`, `horComp₂Iso`, `mapGlobularHorSq`, `mapGlobularVerSq`, `transpose`, `horOp`, `ofStrict`, `id`, `StrictDoubleFunctor.toPseudoDoubleFunctor`, `toHorPseudofunctor`, `toVerPseudofunctor`, `comp`, `DoubleConjoint`, `DoubleCompanion`, `DoubleConjoint.toHorOpCompanion`, `DoubleCompanion.toHorOpConjoint`, `PseudoDoubleFunctor.mapCompanion`, `PseudoDoubleFunctor.mapConjoint`, `PseudoDoubleFunctor.mapHorOpConjointToCompanion`, `VerticalTabulatorCone`, `IsVerticalTabulator`, `lift`, `liftSq`, `uniqueIso`

**Sources**: [Grandis & Paré 1999](https://www.numdam.org/item/CTGDC_1999__40_3_162_0/), *Limits in double categories*; [Grandis & Paré 2004](https://openalex.org/W2255305994), *Adjoint for double categories*; [Paré 2012](https://openalex.org/W7095784058), *YONEDA THEORY FOR DOUBLE CATEGORIES*; [Shulman 2008](https://doi.org/10.70930/tac/2m83wy59), *Framed bicategories and monoidal fibrations*


### Free Bicategory Normalization and Strictification via Induced Sub-Bicategories

`PaperLib.CategoryTheory.HigherDimensional.Strictification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/Strictification.lean) · 35 public theorems · 12 definitions · 607 lines

This module establishes two complementary strictification mechanisms for bicategories:

1. **Free bicategory normalization biequivalence**: for every quiver `B`, the normalization pseudofunctor `FreeBicategory.normalize B : FreeBicategory B ⥤ᵖ LocallyDiscrete (Paths B)` and the path-inclusion pseudofunctor `FreeBicategory.inclusion B : LocallyDiscrete (Paths B) ⥤ᵖ FreeBicategory B` assemble into a constructive biequivalence `FreeBicategory.normalizeBiequivalence B` between `FreeBicategory B` and the strict locally discrete bicategory `LocallyDiscrete (Paths B)`. On any nonempty quiver (in particular on the `[Nontrivial]` two-vertex quiver `Discrete (Fin 2)`), `FreeBicategory B` is itself non-strict because `Hom.comp (Hom.id a) (Hom.id a) ≠ Hom.id a`.
2. **Image strictification along local equivalences and Yoneda strictification**: using the strictness of strict-target functor bicategories (`CategoryTheory.Pseudofunctor.StrongTrans.instStrict` and `StrongTrans.ext`, imported transitively from `PaperLib.CategoryTheory.Bicategory.Yoneda`), pulling back a target bicategory `D` along the object map of any pseudofunctor `J : B ⥤ᵖ D` defines the full induced bicategory `J.StrictifyOf := InducedBicategory D J.obj` together with a canonical factorization `J.toStrictifyOf : B ⥤ᵖ J.StrictifyOf` that is unconditionally biessentially surjective, is a local equivalence if and only if `J` is a local equivalence, and upgrades to an explicit biequivalence `J.strictifyOfBiequivalence : TauCeti.Biequivalence B J.StrictifyOf` whenever `[J.IsLocalEquivalence]` holds (inheriting `[Bicategory.Strict J.StrictifyOf]` from `[Bicategory.Strict D]`).

**Main declarations**

- `CategoryTheory.FreeBicategory.normalizeUnitStrongTrans`, `CategoryTheory.FreeBicategory.normalizeUnitEquiv`, `CategoryTheory.FreeBicategory.normalizeCounitStrongTrans`, `CategoryTheory.FreeBicategory.normalizeCounitEquiv`, `CategoryTheory.FreeBicategory.normalizeBiequivalence`: constructive normalization biequivalence between `FreeBicategory B` and `LocallyDiscrete (Paths B)`, together with `IsLocalEquivalence`, `IsBiessSurj`, and `IsBiequivalence` instances on `normalize B` and `inclusion B`.
- `CategoryTheory.FreeBicategory.not_strict`, `CategoryTheory.FreeBicategory.not_strict_discreteFin2`, `CategoryTheory.FreeBicategory.not_strict_and_strict_normalize`: non-strictness of `FreeBicategory B` for `[Nonempty B]` and `[Nontrivial]` separation from strict `LocallyDiscrete (Paths B)`.
- `CategoryTheory.Pseudofunctor.StrongTrans.eqToHom_as_app`: evaluation of `eqToHom` modifications between equal strong transformations at an object.
- `CategoryTheory.Pseudofunctor.StrictifyOf`, `CategoryTheory.Pseudofunctor.toStrictifyOf`, `CategoryTheory.Pseudofunctor.toStrictifyOf_comp_forget`, `CategoryTheory.Pseudofunctor.isBiessSurj_toStrictifyOf`, `CategoryTheory.Pseudofunctor.isLocalEquivalence_toStrictifyOf_iff`, `CategoryTheory.Pseudofunctor.strictifyOfBiequivalence`: induced-sub-bicategory image factorization and strictification biequivalence along any local equivalence `J : B ⥤ᵖ D`.
- `CategoryTheory.Bicategory.YonedaStrictification`, `CategoryTheory.Bicategory.toYonedaStrictification`, `CategoryTheory.Bicategory.yonedaStrictificationBiequivalence`: canonical strictification `Strict(B)` of any bicategory `B` pulled back along `Bicategory.yoneda`, equipped with `Bicategory.Strict (YonedaStrictification B)` and an explicit biequivalence `TauCeti.Biequivalence B (YonedaStrictification B)`.

**Sources**: [Power 1989](https://doi.org/10.1016/0022-4049(89)90113-8), *A general coherence result*; [Gordon, Power & Street 1995](https://doi.org/10.1090/memo/0558), *Coherence for tricategories*; [Street 1996](https://doi.org/10.1016/s1570-7954(96)80019-2), *Categorical Structures*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


### Baez–Courser Structured Cospans and Their Double Categories

`PaperLib.CategoryTheory.HigherDimensional.StructuredCospan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/StructuredCospan.lean) · 17 public theorems · 45 definitions · 1,379 lines

Building on `PaperLib.CategoryTheory.HigherCategory.HigherDimensional.PseudoDoubleCategory`, this module constructs Baez–Courser structured cospans `L(a) ⟶ x ⟵ L(b)` associated to a functor `L : A ⥤ X` and their pseudo, symmetric monoidal, and strict double categories under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Structured cospans and squares**: `PaperLib.CategoryTheory.StructuredCospan L a b` models a diagram `L.obj a ⟶ apex ⟵ L.obj b` in `X` for a functor `L : A ⥤ X`, with commutative double-cospan squares `PaperLib.CategoryTheory.StructuredCospan.Sq`, apex isomorphisms `PaperLib.CategoryTheory.StructuredCospan.ApexIso`, horizontal units `PaperLib.CategoryTheory.StructuredCospan.hId`, and pushout horizontal composition `PaperLib.CategoryTheory.StructuredCospan.hComp` when `[Limits.HasPushouts X]`.
2. **Pseudo and symmetric monoidal double categories `ℂsp(L)`**: `PaperLib.CategoryTheory.StructuredCospanDouble L` equips `A` with a `PseudoDoubleCategory` structure when `[Limits.HasPushouts X]`, and a full `SymmetricMonoidalDoubleCategory` structure (including vertical symmetric monoidal coherence, invertible/natural/coherent comparison squares, and Shulman's double-functor coherence laws) when `[Limits.HasFiniteColimits A] [Limits.HasFiniteColimits X] [Limits.PreservesFiniteColimits L]` (in particular, whenever `[L.IsLeftAdjoint]`, and concretely on `Type u`).
3. **Isomorphism-class strict double category `ℂsp_iso(L)`**: `PaperLib.CategoryTheory.StructuredCospanIsoDouble L` quotients structured cospans by apex isomorphism to form a strict double category (`PaperLib.CategoryTheory.StructuredCospanIsoDouble.instStrictDoubleCategory`).

**Main definitions**

- `PaperLib.CategoryTheory.StructuredCospan`, `PaperLib.CategoryTheory.StructuredCospan.hId`, `PaperLib.CategoryTheory.StructuredCospan.hComp`, `PaperLib.CategoryTheory.StructuredCospan.Sq`, `PaperLib.CategoryTheory.StructuredCospan.ApexIso`: structured cospans, horizontal units and pushout composition, commutative-cospan squares, and apex isomorphisms.
- `PaperLib.CategoryTheory.StructuredCospanDouble`, `PaperLib.CategoryTheory.StructuredCospanDouble.instPseudoDoubleCategory`, `PaperLib.CategoryTheory.StructuredCospanDouble.apexIsoEquivGlobularHorIso`, `PaperLib.CategoryTheory.StructuredCospanDouble.instSymmetricMonoidalDoubleCategory`, `PaperLib.CategoryTheory.StructuredCospanDouble.symmetricMonoidalOfIsLeftAdjoint`: the pseudo and symmetric monoidal double categories of structured cospans.
- `PaperLib.CategoryTheory.IsoStructuredCospan`, `PaperLib.CategoryTheory.StructuredCospanIsoDouble`, `PaperLib.CategoryTheory.StructuredCospanIsoDouble.instStrictDoubleCategory`: apex-isomorphism classes of structured cospans and their strict double category.
- `PaperLib.CategoryTheory.TypeStructuredCospanDouble`, `PaperLib.CategoryTheory.instSymmetricMonoidalTypeStructuredCospanDouble`: concrete symmetric monoidal double category of structured cospans of types.

**Sources**: [Baez & Courser 2019](https://doi.org/10.48550/arxiv.1911.04630), *Structured Cospans*; [Shulman 2008](https://doi.org/10.70930/tac/2m83wy59), *Framed bicategories and monoidal fibrations*


### Strict 2-Monads and Strict 2-Natural Transformations

`PaperLib.CategoryTheory.HigherDimensional.TwoMonad.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/TwoMonad/Basic.lean) · 34 public theorems · 11 definitions · 681 lines

This module develops strict composition laws for `StrictPseudofunctor`s across arbitrary universes, strict $2$-natural transformations (`CategoryTheory.StrictTwoNatTrans`) with their vertical composition, functorial whiskerings, horizontal composition, and middle-four interchange, and strict $2$-monads (`CategoryTheory.TwoMonad`) on strict bicategories (`Bicategory.Strict`) together with the identity strict $2$-monad (`CategoryTheory.TwoMonad.id`), proved under standard Lean axioms.

**Main declarations**

- `CategoryTheory.strictPseudofunctor_id_comp`, `CategoryTheory.strictPseudofunctor_comp_id`, `CategoryTheory.strictPseudofunctor_comp_assoc`: strict unitality and associativity for composition of `StrictPseudofunctor`s across arbitrary universes.
- `CategoryTheory.StrictTwoNatTrans`, `CategoryTheory.StrictTwoNatTrans.ext`, `CategoryTheory.StrictTwoNatTrans.id`, `CategoryTheory.StrictTwoNatTrans.vcomp`, `CategoryTheory.StrictTwoNatTrans.whiskerLeft`, `CategoryTheory.StrictTwoNatTrans.whiskerRight`, `CategoryTheory.StrictTwoNatTrans.hcomp`, `CategoryTheory.StrictTwoNatTrans.hcomp_eq`, `CategoryTheory.StrictTwoNatTrans.hcomp_vcomp`: strict $2$-natural transformations between `StrictPseudofunctor`s, vertical composition, whiskerings, and horizontal composition with Godement interchange.
- `CategoryTheory.TwoMonad`, `CategoryTheory.TwoMonad.obj`, `CategoryTheory.TwoMonad.map`, `CategoryTheory.TwoMonad.map₂`, `CategoryTheory.TwoMonad.id`: strict $2$-monads on a strict bicategory, functorial API lemmas, and the identity $2$-monad.

**Sources**: [Blackwell, Kelly & Power 1989](https://doi.org/10.1016/0022-4049(89)90160-6), *Two-dimensional monad theory*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


### Pseudo-Algebras, Lax Morphisms, and Algebra 2-Cells for Strict 2-Monads

`PaperLib.CategoryTheory.HigherDimensional.TwoMonad.PseudoAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/TwoMonad/PseudoAlgebra.lean) · 36 public theorems · 21 definitions · 1,346 lines

Building on `PaperLib.CategoryTheory.HigherDimensional.TwoMonad.Basic`, this module develops pseudo-algebras (`CategoryTheory.TwoMonad.PseudoAlgebra`) for a strict $2$-monad `T` on a strict bicategory `B`, promotion from strict algebras (`CategoryTheory.TwoMonad.PseudoAlgebra.ofStrict`), lax morphisms (`CategoryTheory.TwoMonad.LaxHom`), and algebra $2$-cells (`CategoryTheory.TwoMonad.LaxHom.Hom₂`). It establishes that `T.PseudoAlgebra`, lax morphisms, and algebra $2$-cells form a strict bicategory equipped with a strict forgetful pseudofunctor to `B`, and classifies pseudo-algebras for the identity $2$-monad `TwoMonad.id B` together with concrete `Cat.{0, 0}` separation witnesses.

**Main declarations**

- `CategoryTheory.TwoMonad.PseudoAlgebra`, `CategoryTheory.TwoMonad.PseudoAlgebra.ofStrict`: pseudo-algebras over a strict $2$-monad and promotion from strict algebras.
- `CategoryTheory.TwoMonad.LaxHom`, `CategoryTheory.TwoMonad.LaxHom.Hom₂`, `CategoryTheory.TwoMonad.LaxHom.instCategory`, `CategoryTheory.TwoMonad.LaxHom.eqToHom_cell₂`, `CategoryTheory.TwoMonad.LaxHom.whiskerLeft`, `CategoryTheory.TwoMonad.LaxHom.whiskerRight`, `CategoryTheory.TwoMonad.LaxHom.hcomp`: lax morphisms, $2$-cells, and strict $1$-composition.
- `CategoryTheory.TwoMonad.PseudoAlgebra.instBicategory`, `CategoryTheory.TwoMonad.PseudoAlgebra.instStrictBicategory`, `CategoryTheory.TwoMonad.PseudoAlgebra.forget`: strict bicategory structure on pseudo-algebras and the strict forgetful pseudofunctor.
- `CategoryTheory.TwoMonad.PseudoAlgebra.idUnitIsoAct`, `CategoryTheory.TwoMonad.PseudoAlgebra.id_isIso_act_of_strict`, `CategoryTheory.TwoMonad.codiscreteConstPseudoAlgebra`, `CategoryTheory.TwoMonad.codiscreteSwapPseudoAlgebra`, `CategoryTheory.TwoMonad.singleObjIntPseudoAlgebra`, `CategoryTheory.TwoMonad.singleObjIntZeroPseudoAlgebra`, `CategoryTheory.TwoMonad.singleObjIntNonIdLaxHom`, `CategoryTheory.TwoMonad.singleObjIntNonIdHom₂`: identity $2$-monad classification and `Cat.{0, 0}` separation witnesses.

**Sources**: [Blackwell, Kelly & Power 1989](https://doi.org/10.1016/0022-4049(89)90160-6), *Two-dimensional monad theory*; [Power 1989](https://doi.org/10.1016/0022-4049(89)90113-8), *A general coherence result*; [Lack 2010](https://doi.org/10.1007/978-1-4419-1524-5_4), *A 2-categories companion*


### The Bicategorical Yoneda Lemma and Local Equivalence of the 2-Yoneda Embedding

`PaperLib.CategoryTheory.HigherDimensional.Yoneda` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/HigherDimensional/Yoneda.lean) · 7 public theorems · 1 definitions · 127 lines

Building on the bicategorical Yoneda lemma in `PaperLib.CategoryTheory.Bicategory.Yoneda` (`yonedaEval`, `yonedaLift`, `yonedaLemmaUnitComponentIso`, `yonedaLemmaUnitIso`, `yonedaLemmaCounitIso`, `yonedaLemmaEquiv`, `yonedaMapFunctorCompEvalIso`, `yoneda_mapFunctor_isEquivalence`), this module packages the contravariant `2`-Yoneda pseudofunctor `Bicategory.yoneda : B ⥤ᵖ Bᵒᵖ ⥤ᵖ Cat` as a `Pseudofunctor.IsLocalEquivalence` (deducing conservativity on internal equivalences and object equivalences) and separates `IsLocalEquivalence` from `IsBiessSurj` and `IsBiequivalence` for `Bicategory.yoneda` on a `[Nontrivial]` bicategory.

**Main declarations**

- `CategoryTheory.Bicategory.instIsLocalEquivalenceYoneda`, `CategoryTheory.Bicategory.isEquivalence_yoneda_map_iff`, `CategoryTheory.Bicategory.nonempty_yoneda_obj_equivalence_iff`: local equivalence instance (from `yoneda_mapFunctor_isEquivalence`) and reflection of internal equivalences and object equivalences for `Bicategory.yoneda`.
- `CategoryTheory.Bicategory.constEmptyCatPseudofunctor`, `CategoryTheory.Bicategory.isLocalEquivalence_yoneda_discreteFin2`, `CategoryTheory.Bicategory.not_isBiessSurj_yoneda_discreteFin2`, `CategoryTheory.Bicategory.not_isBiequivalence_yoneda_discreteFin2`: `[Nontrivial]` separation witness showing that `Bicategory.yoneda` on `LocallyDiscrete (Discrete (Fin 2))` is a local equivalence that is neither biessentially surjective nor a biequivalence.

**Sources**: [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*; [Street 1996](https://doi.org/10.1016/s1570-7954(96)80019-2), *Categorical Structures*; [Johnson & Yau 2021](https://doi.org/10.1093/oso/9780198871378.001.0001), *2-Dimensional Categories*


