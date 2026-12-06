# Option

Area `PaperLib.Data.Option` of DeepMind's PaperLib: 5 modules, 523 public theorems, 114 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FlatDomain` | 133 | Flat CPO, Free Pointed Adjunction, Strength, Traversable, and Beck Distributive Law on `Option` |
| `OptionElgotTrace` | 118 | Option Kleisli Categories, Distributive Sums, Elgot Iteration, and Partial Traces |
| `PointedSmashAlgebra` | 86 | Pointed Option Types, Wedge Sums, Smash Products, Kleisli Partiality, and Free Pointed Algebras |
| `SegalSmashBridge` | 93 | Interoperability Bridge: Pointed `Option` Types, Smash Products, and `SegalGammaOp` |
| `SeparationFrameKleisli` | 93 | Option-Valued Partial Commutative Monoids, Frame-Preserving Updates, and Kleisli Laws |

### Flat CPO, Free Pointed Adjunction, Strength, Traversable, and Beck Distributive Law on `Option`

`PaperLib.Data.Option.FlatDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Option/FlatDomain.lean) · 133 public theorems · 18 definitions · 1,424 lines

This module formalizes domain-theoretic, categorical, and monadic structures on `Option` under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Option.FlatDomain.OptionFlatLe`, `PaperLib.Data.Option.FlatDomain.optionFlatPartialOrder`, `PaperLib.Data.Option.FlatDomain.optionFlatOrderBot`, `PaperLib.Data.Option.FlatDomain.optionFlatOmegaCPO`: flat pointed information order and `ω`-complete partial order on `Option α` (kept explicit rather than global instances), with order embedding `optionFlatPartEmbedding` into `Part α`.
- `PaperLib.Data.Option.FlatDomain.optionKleisliComp`, `PaperLib.Data.Option.FlatDomain.optionFlatKleeneChain`, `PaperLib.Data.Option.FlatDomain.optionFlatKleeneLfp`: Kleisli composition and Kleene least fixed points for `ω`-Scott-continuous functionals on `α → Option β`.
- `PaperLib.Data.Option.FlatDomain.optionPointedAdjunction`: explicit free-pointed-object adjunction `typeToPointed ⊣ CategoryTheory.forget Pointed`.
- `PaperLib.Data.Option.FlatDomain.optionStrength`, `PaperLib.Data.Option.FlatDomain.optionStrengthCo`, `PaperLib.Data.Option.FlatDomain.optionDistribute`, `PaperLib.Data.Option.FlatDomain.optionTCompositeBind`, `PaperLib.Data.Option.FlatDomain.optionTMapMonad`, `PaperLib.Data.Option.FlatDomain.optionTReaderTEquiv`, `PaperLib.Data.Option.FlatDomain.optionRecover`, `PaperLib.Data.Option.FlatDomain.optionTRecover`: tensorial strength/costrength, canonical Beck distributive law, `OptionT` composite bind and `ReaderT` equivalence, and exception recovery.

**Main results**

- `PaperLib.Data.Option.FlatDomain.optionFlat_dcpo`, `PaperLib.Data.Option.FlatDomain.optionFlat_isCompact`, `PaperLib.Data.Option.FlatDomain.optionBind_scottContinuous`, `PaperLib.Data.Option.FlatDomain.optionFlat_kleeneLfp_fixed`, `PaperLib.Data.Option.FlatDomain.optionFlat_park_induction`, `PaperLib.Data.Option.FlatDomain.optionFlatOrder_directedSup_bindContinuous`: directed completeness, compactness, Scott and `ω`-Scott continuity of `Option.map`, `Option.bind`, and Kleisli composition, and Kleene least fixed points with Park induction.
- `PaperLib.Data.Option.FlatDomain.optionPointed_universal_unique`: universal property and uniqueness of the free pointed morphism `Option.elim`.
- `PaperLib.Data.Option.FlatDomain.option_sequence_eq_traverse_id`, `PaperLib.Data.Option.FlatDomain.option_traverse_naturality`, `PaperLib.Data.Option.FlatDomain.option_traverse_comp`, `PaperLib.Data.Option.FlatDomain.optionDistribute_join_monad`, `PaperLib.Data.Option.FlatDomain.optionT_compositeBind_eq_optionT_bind`, `PaperLib.Data.Option.FlatDomain.optionT_pure_run`, `PaperLib.Data.Option.FlatDomain.optionT_bind_run`, `PaperLib.Data.Option.FlatDomain.optionRecover_bind_after_failure_ne_none`, `PaperLib.Data.Option.FlatDomain.optionMonad_applicativeDistributive_laws`: universe-polymorphic traversal and sequencing laws, all four Beck distributive-law axioms, `OptionT`/`ReaderT` commutativity, and recovery algebra with negative sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Flat DCPO / omega-CPO order on Option, Scott continuity of Kleisli bind/composition, Kleene least fixed point, and Park fixed-point induction. (7 declarations; Handbook of logic in computer science. V 1994; Davey & Priestley 2002; Winskel 1993)
- *theorem, close match* — Moggi tensorial strength for the Maybe/Option monad, Beck distributive laws over applicative functors, McBride–Paterson traversal laws, and OptionT/ReaderT equivalence. (8 declarations; Moggi 1991; Beck 1969; McBride & Paterson 2008)

**Sources**: Handbook of logic in computer science. V 1994, *Handbook of logic in computer science. Vol. 3: Semantic structures*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Gunter 1992, *Semantics of Programming Languages: Structures and Techniques*; Winskel 1993, *The Formal Semantics of Programming Languages*; Riehl 2017, *Category Theory in Context*; [Moggi 1991](https://doi.org/10.1016/0890-5401(91)90052-4), *Notions of computation and monads*; [Beck 1969](https://doi.org/10.1007/bfb0083084), *Distributive laws*; [McBride & Paterson 2008](https://doi.org/10.1017/s0956796807006326), *Applicative programming with effects*


### Option Kleisli Categories, Distributive Sums, Elgot Iteration, and Partial Traces

`PaperLib.Data.Option.OptionElgotTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Option/OptionElgotTrace.lean) · 118 public theorems · 26 definitions · 1,444 lines

Algebraic and categorical theory of partial computations modeled by `Option` under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Option.OptionElgotTrace.kleisliComp`, `kleisliLift`, `kleisliCopair`, `kleisliSumMap`, `kleisliProdLeft`: Kleisli composition, total lifting, sum copairing, sum bifunctoriality, and left tensorial strength on `Option`.
- `PaperLib.Data.Option.OptionElgotTrace.prodSumDistribEquiv`, `sumAssocEquiv`, `sumCommEquiv`, `sumEmptyEquiv`: canonical distributive and symmetric monoidal sum equivalences.
- `PaperLib.Data.Option.OptionElgotTrace.optionPointed`, `kleisliHomEquivPointedHom`, `optionPointedFunctor`, `pointedOptionFunctor`, `kleisliOptionEquivPointed`: pointed partial-map embedding and full categorical equivalence `KleisliCat Option ≌ Pointed`.
- `PaperLib.Data.Option.OptionElgotTrace.elgotStep`, `elgotContinue`, `elgotContinueIter`, `elgotHaltsAt`, `elgotHalts`, `elgotIter`, `elgotLeastStep`: guarded Elgot iteration and its bridge to `Option.iterate`.
- `PaperLib.Data.Option.OptionElgotTrace.partialTrace`: Arbib–Manes partial-sum trace operator.
- `PaperLib.Data.Option.OptionElgotTrace.countdownBody`: concrete countdown loop body.

**Main results**

- `PaperLib.Data.Option.OptionElgotTrace.kleisliCopair_unique`, `prodSumDistribEquiv_naturality`, `kleisliProdLeft_copair`: universal property of Kleisli coproducts and distributive naturality.
- `PaperLib.Data.Option.OptionElgotTrace.optionPointedFunctor_essSurj`, `kleisliOptionEquivPointed`: categorical equivalence between `KleisliCat Option` and `Pointed`.
- `PaperLib.Data.Option.OptionElgotTrace.least_elgotStep_iff_continueIter_bind`, `elgotIter_eq_some_iff_continueIter`, `elgotIter_le_of_prefixpoint`: equivalence with terminating `Option.iterate` steps and least pre-fixpoint minimality.
- `PaperLib.Data.Option.OptionElgotTrace.elgotIter_fixpoint`, `elgotIter_naturality`, `elgotIter_codiagonal`, `elgotIter_uniformity`, `elgotIter_kleisli_uniformity`, `elgotIter_dinaturality`, `elgotIter_bekic`, `optionSum_elgotIteration_conwayAxioms`: Bloom–Ésik Elgot monad laws, strong Kleisli uniformity, Conway dinaturality, and Bekić pairing.
- `PaperLib.Data.Option.OptionElgotTrace.partialTrace_natural_left`, `partialTrace_natural_right`, `partialTrace_dinatural`, `partialTrace_vanishing_empty`, `partialTrace_vanishing_sum`, `partialTrace_superposing`, `partialTrace_yanking`: all seven Joyal–Street–Verity trace axioms.
- `PaperLib.Data.Option.OptionElgotTrace.countdownBody_halts_exact`, `selfLoop_fixpoint_not_unique`, `elgotIter_partialDomain_uniformity_counterexample`: non-vacuity and sharpness results.

**Literature-linked results**

- *theorem, exact match* — Elgot iteration operator in Kleisli(Option) satisfying the Conway iteration and Bekić laws, plus the partial-domain uniformity counterexample. (11 declarations; Elgot 1975; Bloom & Ésik 1993)
- *theorem, exact match* — Joyal–Street–Verity traced cocartesian monoidal structure on Kleisli(Option) satisfying vanishing, superposing, naturality, dinaturality, and yanking. (6 declarations; Joyal, Street & Verity 1996)

**Sources**: [Manes & Arbib 1986](https://doi.org/10.1007/978-1-4612-4962-7), *Algebraic Approaches to Program Semantics*; [Moggi 1991](https://doi.org/10.1016/0890-5401(91)90052-4), *Notions of computation and monads*; [Bloom & Ésik 1993](https://doi.org/10.1007/978-3-642-78034-9), *Iteration Theories*; [Elgot 1975](https://doi.org/10.1016/s0049-237x(08)71949-9), *Monadic Computation And Iterative Algebraic Theories*; [Joyal, Street & Verity 1996](https://doi.org/10.1017/s0305004100074338), *Traced monoidal categories*


### Pointed Option Types, Wedge Sums, Smash Products, Kleisli Partiality, and Free Pointed Algebras

`PaperLib.Data.Option.PointedSmashAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Option/PointedSmashAlgebra.lean) · 86 public theorems · 36 definitions · 1,356 lines

This module develops the unified categorical, monoidal, and algebraic theory of pointed types `Pointed.{u}`, free pointed types `typeToPointed` (`Option` pointed at `none`), wedge sums, smash products, internal pointed homs, partial functions `PartialFun.{u}`, and the Maybe/Option monad `ofTypeMonad Option.{u}` under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Option.PointedSmashAlgebra.WedgeSum`, `wedgeInl`, `wedgeInr`, `wedgeDesc`, `wedgeCofan`, `wedgeMap`: wedge sums of pointed types and their universal mediating morphisms.
- `PaperLib.Data.Option.PointedSmashAlgebra.typeToPointedCoreMonoidal`, `typeToPointedMonoidal`, `typeToPointedBraided`: strong symmetric monoidal structure on `typeToPointed` from `(Type u, ×, PUnit)` to `(Pointed.{u}, ∧, Option PUnit)`.
- `PaperLib.Data.Option.PointedSmashAlgebra.pointedToOptionAlgebra`, `optionAlgebraToPointed`, `optionAlgebraEquivPointed`: equivalence between Eilenberg--Moore algebras of `ofTypeMonad Option.{u}` and `Pointed.{u}`.
- `PaperLib.Data.Option.PointedSmashAlgebra.smashLeftDistribWedge`, `smashRightDistribWedge`, `smashCurryEquiv`: explicit left and right distributivity of the smash product over wedge sums and pointed smash-hom currying.
- `PaperLib.Data.Option.PointedSmashAlgebra.optionKleisliHomEquivPointedHom`, `optionKleisliToPointed`, `pointedToOptionKleisli`, `optionKleisliEquivPointed`, `optionKleisliEquivPartialFun`: equivalences identifying `KleisliCat Option.{u}` with `Pointed.{u}` and `PartialFun.{u}`.
- `PaperLib.Data.Option.PointedSmashAlgebra.wedgeOptionEquiv`, `smashOptionEquiv`, `predOptKleisli`: explicit equivalences with `Option` and the predecessor Kleisli morphism.

**Main results**

- `PaperLib.Data.Option.PointedSmashAlgebra.isColimitWedgeCofan`, `wedgeSumIsoCoprod`: the wedge sum is the binary coproduct in `Pointed.{u}`.
- `PaperLib.Data.Option.PointedSmashAlgebra.optionPointed_wedgeCoproduct_smashMonoidal`: unites wedge coproducts, Boolean identification of the smash unit (`smashUnitIsoBool`), strong symmetric monoidality of `typeToPointed`, and the Eilenberg--Moore equivalence.
- `PaperLib.Data.Option.PointedSmashAlgebra.smashProduct_distributesOver_wedgeSum`: unites left and right smash-over-wedge distributivity, braiding compatibility, `IsMonoidalDistrib Pointed.{u}`, and closed unit/counit triangle coherence.
- `PaperLib.Data.Option.PointedSmashAlgebra.optionKleisli_equiv_partialFunCategory`: unites the Kleisli--pointed hom bijection, full faithfulness and essential surjectivity of `optionKleisliToPointed`, and equivalences with `Pointed.{u}`, `PartialFun.{u}`, and `Kleisli (ofTypeMonad Option.{u})`.
- `PaperLib.Data.Option.PointedSmashAlgebra.card_wedgeOption_finTwo_finThree`, `not_iso_wedgeSum_smash_finTwo_finThree`, `not_iso_wedgeSum_smash_finThree_self`: concrete finite-type cardinality separations between wedge sums and smash products.

**Literature-linked results**

- *theorem, close match* — Wedge coproducts, lax/oplax monoidal functor Type -> Pointed, smash-over-wedge distributivity, and smash-hom currying adjunction. (7 declarations; Hatcher 2002; May 1972; Riehl 2017)
- *theorem, exact match* — Canonical equivalences identifying Pointed with Eilenberg–Moore algebras of Option, and Kleisli(Option) with Pointed and PartialFun. (3 declarations; Riehl 2017; Moggi 1991; Manes & Arbib 1986)

**Sources**: Riehl 2017, *Category Theory in Context*; [Borceux 1994](https://www.cambridge.org/9780521441780), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; Hatcher 2002, *Algebraic topology*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Manes & Arbib 1986](https://doi.org/10.1007/978-1-4612-4962-7), *Algebraic Approaches to Program Semantics*; [Moggi 1991](https://doi.org/10.1016/0890-5401(91)90052-4), *Notions of computation and monads*


### Interoperability Bridge: Pointed `Option` Types, Smash Products, and `SegalGammaOp`

`PaperLib.Data.Option.SegalSmashBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Option/SegalSmashBridge.lean) · 93 public theorems · 15 definitions · 1,389 lines

This module establishes the interoperability bridge between pointed `Option` types `Pointed.of (none : Option α)` with their symmetric monoidal smash product in `Pointed` (from `TauCeti.CategoryTheory.Category.Pointed.Smash.Basic`) and Segal's skeletal category `SegalGammaOp` of finite pointed sets `k_+ = Fin (k + 1)` with its smash product and middle-four interchange coherence (from `PaperLib.AlgebraicTopology.SegalGammaSet.MonoidSmash`).

**Main definitions**

- `PaperLib.Data.Option.SegalSmashBridge.optionPointed`, `optionPointedMap`, `optionPointedIso`, `optionPointedFunctor`: free pointed `Option` carrier and functor `Type u ⥤ Pointed.{u}`.
- `PaperLib.Data.Option.SegalSmashBridge.optionFinEquivFinSucc`, `optionFinPointedIso`, `optionPUnitPointedIso`, `optionEmptyPointedIso`: canonical identifications `(Fin n)_+ ≅ n_+` in `Pointed`.
- `PaperLib.Data.Option.SegalSmashBridge.optionSmashIso`: universe-polymorphic symmetric monoidal isomorphism `optionPointed α ⊗ optionPointed β ≅ optionPointed (α × β)`.
- `PaperLib.Data.Option.SegalSmashBridge.segalGammaOpUnitToPointedIso`, `segalGammaOpSmashToPointedIso`: canonical monoidal comparison isomorphisms for `SegalGammaOp.toPointedFunctor`.
- `PaperLib.Data.Option.SegalSmashBridge.pointedSmashMiddleFour`: universe-polymorphic middle-four interchange isomorphism `(A ⊗ B) ⊗ (C ⊗ D) ≅ (A ⊗ C) ⊗ (B ⊗ D)` in `Pointed.{u}`.

**Main results**

- `PaperLib.Data.Option.SegalSmashBridge.optionPointed_isZero_of_isEmpty`, `toPointed_isoOfNonzeroEquiv`, `toPointed_mapIso_isoOfNonzeroEquiv`: zero-object characterization and naturality under nonzero bijections.
- `PaperLib.Data.Option.SegalSmashBridge.optionSmashIso_naturality`, `optionSmashIso_associator`, `optionSmashIso_leftUnitor`, `optionSmashIso_rightUnitor`, `optionSmashIso_braiding`: symmetric monoidal coherence of `optionSmashIso` with `α_`, `λ_`, `ρ_`, `β_`.
- `PaperLib.Data.Option.SegalSmashBridge.segalGammaOpSmashToPointedIso_naturality`, `segalGammaOpSmashToPointedIso_leftUnitor`, `segalGammaOpSmashToPointedIso_rightUnitor`, `segalGammaOpSmashToPointedIso_braiding`, `segalGammaOpSmashToPointedIso_associator`, `segalGammaOp_toPointedOption_smashCompat`: monoidal coherence for `SegalGammaOp.toPointedFunctor` and exact compatibility with `optionSmashIso`.
- `PaperLib.Data.Option.SegalSmashBridge.pointedSmashMiddleFour_naturality`, `pointedSmashMiddleFour_optionSmash`, `segalSmashMiddleFour_pointedSmash_interchange`: coherence of `pointedSmashMiddleFour` and its exact agreement with `SegalGammaOp.smashMiddleFour`.

**Literature-linked results**

- *theorem, close match* — Isomorphism between Segal's finite pointed sets in Gamma^op (Fin (n+1) and smash tensoring) and Pointed.{u} via Option, with middle-four interchange coherence. (7 declarations; Segal 1974; May 1972)

**Sources**: [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; Hatcher 2002, *Algebraic topology*; Riehl 2017, *Category Theory in Context*


### Option-Valued Partial Commutative Monoids, Frame-Preserving Updates, and Kleisli Laws

`PaperLib.Data.Option.SeparationFrameKleisli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Option/SeparationFrameKleisli.lean) · 93 public theorems · 19 definitions · 1,287 lines

Develops `Option`-valued partial commutative monoids (`PartialCommMonoidOpt`) in the Calcagno–O'Hearn–Yang resource-algebra style together with cancellative PCMs, the resource extension preorder, separation-logic connectives (`optEmp`, `optSepConj`, `optSepWand`), frame-preserving updates and the update modality (`bupd`) with full frame-rule soundness, concrete finite disjoint-map heap and fractional-permission `(0, 1]` PCMs, the universal free-pointed-object property of `Option`, and pure/`OptionT` Kleisli and exception-transformer laws. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Option.SeparationFrameKleisli.PartialCommMonoidOpt`, `PaperLib.Data.Option.SeparationFrameKleisli.CancellativePCMOpt`: `Option`-valued partial commutative monoids and their cancellative specialization.
- `PaperLib.Data.Option.SeparationFrameKleisli.pcmExtends`: resource extension preorder.
- `PaperLib.Data.Option.SeparationFrameKleisli.optEmp`, `PaperLib.Data.Option.SeparationFrameKleisli.optSepConj`, `PaperLib.Data.Option.SeparationFrameKleisli.optSepWand`: separation-logic assertions.
- `PaperLib.Data.Option.SeparationFrameKleisli.FramePreservingUpdate`, `PaperLib.Data.Option.SeparationFrameKleisli.bupd`: frame-preserving updates and the basic update modality.
- `PaperLib.Data.Option.SeparationFrameKleisli.finmapPCMOpt`, `PaperLib.Data.Option.SeparationFrameKleisli.FracPermOpt`, `PaperLib.Data.Option.SeparationFrameKleisli.fracPermPCMOpt`: finite disjoint-map heap and fractional-permission `(0, 1]` PCMs.
- `PaperLib.Data.Option.SeparationFrameKleisli.optionKleisliComp`, `PaperLib.Data.Option.SeparationFrameKleisli.optionCatch`, `PaperLib.Data.Option.SeparationFrameKleisli.optionTKleisliComp`, `PaperLib.Data.Option.SeparationFrameKleisli.optionTLift`, `PaperLib.Data.Option.SeparationFrameKleisli.optionTCatch`: pure and `OptionT` Kleisli composition, lifting, and exception handling.

**Main results**

- `PaperLib.Data.Option.SeparationFrameKleisli.optSepWand_curry_iff`, `PaperLib.Data.Option.SeparationFrameKleisli.optSepConj_wand_mp`: commutative monoid and residuation laws for separation-logic connectives.
- `PaperLib.Data.Option.SeparationFrameKleisli.framePreservingUpdate_sepConj`, `PaperLib.Data.Option.SeparationFrameKleisli.bupd_frame_rule`: soundness of the separation-logic frame rule for frame-preserving updates and `bupd`.
- `PaperLib.Data.Option.SeparationFrameKleisli.pcm_disjointHeap_framePreservingUpdate`: mutation, deallocation, and fresh-key allocation frame-preserving update laws on finite disjoint heaps.
- `PaperLib.Data.Option.SeparationFrameKleisli.fracPerm_split`, `PaperLib.Data.Option.SeparationFrameKleisli.fracPerm_fullPerm_exclusive`: fractional-permission splitting and full-permission exclusivity.
- `PaperLib.Data.Option.SeparationFrameKleisli.option_freePointed_existsUnique`, `PaperLib.Data.Option.SeparationFrameKleisli.optionKleisli_exceptionTransformer_laws`: universal property of `Option` as a free pointed object and pure/`OptionT` Kleisli and exception-transformer laws.

**Literature-linked results**

- *theorem, close match* — Partial commutative monoids via Option, BI separating conjunction & magic wand adjunction, Iris-style frame-preserving updates, basic update modality, and finite-map heap PCM. (9 declarations; Ishtiaq & O’Hearn 2001; Jung, Swasey, Sieczkowski et al. 2015; Jung, Krebbers, Jourdan et al. 2018)
- *theorem, close match* — Moggi Kleisli exception-handling and OptionT monad transformer laws. (4 declarations; Moggi 1991)

**Sources**: [Ishtiaq & O’Hearn 2001](https://doi.org/10.1145/360204.375719), *BI as an assertion language for mutable data structures*; [Jung, Swasey, Sieczkowski et al. 2015](https://doi.org/10.1145/2676726.2676980), *Iris: Monoids and Invariants as an Orthogonal Basis for Concurrent Reasoning*; [Jung, Krebbers, Jourdan et al. 2018](https://doi.org/10.1017/s0956796818000151), *Iris from the ground up: A modular foundation for higher-order concurrent separation logic*; [Moggi 1991](https://doi.org/10.1016/0890-5401(91)90052-4), *Notions of computation and monads*; [Boyland 2003](https://doi.org/10.1007/3-540-44898-5_4), *Checking Interference with Fractional Permissions*; [Bornat, Calcagno, O’Hearn & Parkinson 2005](https://doi.org/10.1145/1040305.1040327), *Permission accounting in separation logic*


