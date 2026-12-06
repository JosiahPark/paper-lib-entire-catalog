# Category

Area `PaperLib.Order.Category` of DeepMind's PaperLib: 8 modules, 601 public theorems, 198 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinRel` | 130 | The Category of Binary Relations, Preorder Factorizations, and Complete Preorders |
| `DcpoLimit` | 13 | Small Limits and Forgetful Limit Preservation for Directed-Complete Partial Orders |
| `FinLinOrd` | 131 | Category of Finite Linear Orders, Skeletal Finite Ordinals, and Fibers |
| `FrameColimit` | 62 | Saturated Word Sets, Small Colimits in Frames, and Small Limits in Locales |
| `FrameLimit` | 67 | Limits in Categories of Complete Lattices and Frames, Colimits of Locales, and Initial Frames |
| `FreeSemilattice` | 94 | Free Join-Semilattices with Bottom and the Finite-Powerset Monad |
| `InfLat` | 68 | The Category of Inflattices, Galois-Adjoint Duality, and Biproducts |
| `PosetColimit` | 36 | Small Colimits, Epimorphisms, and Retractions in Categories of Orders |

### The Category of Binary Relations, Preorder Factorizations, and Complete Preorders

`PaperLib.Order.Category.BinRel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Category/BinRel.lean) · 130 public theorems · 47 definitions · 1,074 lines

Develops the bundled concrete category `CategoryTheory.BinRelCat` of sets equipped with binary relations and relation homomorphisms, bound and order-axiom predicates on `Rel` and `BinRelCat`, full and faithful embeddings of `Preord` and `PartOrd` into `BinRelCat` with strict and up-to-isomorphism functor factorization theorems, complete preorders (`Order.IsCompletePreorder`), the concrete category `CategoryTheory.CompletePreordCat`, the contravariant functor `Set.completePreordFunctor`, and separating witnesses on `Set Bool` and `Fin 3`.

**Main declarations**

- `CategoryTheory.BinRelCat`, `CategoryTheory.BinRelCat.of`, `CategoryTheory.BinRelCat.coe_of`, `CategoryTheory.BinRelCat.Hom`, `CategoryTheory.BinRelCat.ofHom`, `CategoryTheory.BinRelCat.ext`, `CategoryTheory.BinRelCat.Iso.mk`, `CategoryTheory.BinRelCat.RelIsoOfIso`: concrete category of sets with a binary relation and relation homomorphisms.
- `Rel.HasMaximum`, `Rel.HasMinimum`, `Rel.HasRightBounds`, `Rel.HasLeftBounds`, `CategoryTheory.BinRelCat.IsReflexive`, `CategoryTheory.BinRelCat.IsTransitive`, `CategoryTheory.BinRelCat.IsSymmetric`, `CategoryTheory.BinRelCat.IsAntisymmetric`, `CategoryTheory.BinRelCat.HasMaximum`, `CategoryTheory.BinRelCat.HasMinimum`, `CategoryTheory.BinRelCat.HasRightBounds`, `CategoryTheory.BinRelCat.HasLeftBounds`.
- `Preord.toBinRelCat`, `PartOrd.toBinRelCat`, `CategoryTheory.BinRelCat.factorPreord`, `CategoryTheory.BinRelCat.exists_comp_preordToBinRelCat_eq_iff`, `CategoryTheory.BinRelCat.exists_comp_preordToBinRelCat_iso_iff`, `CategoryTheory.BinRelCat.factorPartOrd`, `CategoryTheory.BinRelCat.exists_comp_partOrdToBinRelCat_eq_iff`, `CategoryTheory.BinRelCat.exists_comp_partOrdToBinRelCat_iso_iff`.
- `Order.IsCompletePreorder`, `Order.isCompletePreorder_def`, `Order.isCompletePreorder_iff`, `Order.isCompletePreorder_iff_forall_exists_isLUB_range`, `Order.isCompletePreorder_iff_forall_exists_isGLB`, `Order.isCompletePreorder_iff_forall_exists_isGLB_range`.
- `Order.CompletePreordHom`, `CategoryTheory.CompletePreordCat`, `CategoryTheory.CompletePreordCat.toPreord`, `CategoryTheory.CompletePreordCat.toBinRelCat`, `CategoryTheory.CompletePreordCat.instFaithfulToPreord`, `CategoryTheory.CompletePreordCat.not_full_toPreord`, `Set.completePreordFunctor`.
- `CategoryTheory.BinRelCat.finThreePath`, `CategoryTheory.BinRelCat.finThreeStrictPath`, `CategoryTheory.BinRelCat.not_factors_finThreePath`, `CategoryTheory.CompletePreordCat.setBool`, `CategoryTheory.CompletePreordCat.indiscreteBool`, `CategoryTheory.CompletePreordCat.not_factors_partOrd_indiscreteBool`.

**Literature-linked results**

- *theorem, close match* — Fullness/faithfulness of Preord and PartOrd in BinRelCat, functor factorization characterizations via reflexivity/transitivity/antisymmetry, and equivalence of LUB- and GLB-completeness for preorders. (8 declarations; Adámek, Herrlich & Strecker 1990)

**Sources**: [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; Riehl 2017, *Category theory in context*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Small Limits and Forgetful Limit Preservation for Directed-Complete Partial Orders

`PaperLib.Order.Category.DcpoLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Category/DcpoLimit.lean) · 13 public theorems · 8 definitions · 476 lines

Establishes directed-completeness of `DirSupClosed` subsets (in particular Scott-closed sets and principal down-sets `Set.Iic`), constructs explicit compatible-section limit cones (`Order.DcpoCat.sectionsCone`), proves small completeness (`HasLimitsOfSize`, `HasFiniteLimits`) of `Order.DcpoCat.{u}`, defines the forgetful functor `Order.DcpoCat.forgetToPartOrd : Order.DcpoCat.{u} ⥤ PartOrd.{u}`, proves that both `forget Order.DcpoCat.{u}` and `Order.DcpoCat.forgetToPartOrd` preserve small and finite limits, characterizes monomorphisms in `Order.DcpoCat.{u}` as injective Scott-continuous maps, and records concrete examples.

**Main definitions**

- `Order.DcpoCat.Sections`, `Order.DcpoCat.sectionsCone`, `Order.DcpoCat.isLimitSectionsCone`, `Order.DcpoCat.isLimitForgetSectionsCone`: compatible sections of a diagram in `Order.DcpoCat` and explicit limit cones in `Order.DcpoCat.{u}` and `Type u`.
- `Order.DcpoCat.forgetToPartOrd`, `Order.DcpoCat.isLimitForgetToPartOrdSectionsCone`: forgetful functor `Order.DcpoCat.{u} ⥤ PartOrd.{u}` and its preserved section limit cone.
- `Order.DcpoCat.minTwoMulUnitInterval`: Scott-continuous endomorphism `x ↦ min (2 * x) 1` on `Set.Icc (0 : ℝ) 1`.

**Main results**

- `Order.DirSupClosed.isDirectedComplete`, `Order.IsDirectedComplete.subtype_of_dirSupClosed`, `Order.IsDirectedComplete.Iic`: directed-completeness for `DirSupClosed` subsets and principal down-sets `Set.Iic a`.
- `Order.DcpoCat.Sections.instPartialOrder`, `Order.DcpoCat.Sections.le_iff`, `Order.DcpoCat.Sections.instIsDirectedComplete`, `Order.DcpoCat.Sections.scottContinuous_proj`, `Order.DcpoCat.Sections.scottContinuous_lift`: order, dcpo structure, and Scott-continuity for compatible sections.
- `Order.DcpoCat.instHasLimitsOfShape`, `Order.DcpoCat.instHasLimitsOfSize`, `Order.DcpoCat.instHasFiniteLimits`, `Order.DcpoCat.instPreservesLimitsOfShapeForget`, `Order.DcpoCat.instPreservesLimitsOfSizeForget`, `Order.DcpoCat.instPreservesFiniteLimitsForget`: small completeness and forgetful limit preservation for `Order.DcpoCat.{u}`.
- `Order.DcpoCat.instPreservesLimitsOfShapeForgetToPartOrd`, `Order.DcpoCat.instPreservesLimitsOfSizeForgetToPartOrd`, `Order.DcpoCat.instPreservesFiniteLimitsForgetToPartOrd`, `Order.DcpoCat.mono_iff_injective`, `Order.DcpoCat.instPreservesMonomorphismsForget`: limit preservation for `forgetToPartOrd` and monomorphism characterization in `Order.DcpoCat.{u}`.
- `Order.DcpoCat.nontrivial_equalizer_min_double_unitInterval`, `Order.not_isDirectedComplete_Iio_real`: concrete examples of a nontrivial equalizer in `Order.DcpoCat.{0}` and a lower set failing directed-completeness.

**Literature-linked results**

- *theorem, exact match* — Construction of all small limits in DCPO via compatible sections with coordinatewise directed suprema, creation/preservation of limits by the forgetful functors to Set and Pos, and characterization of monomorphisms as injective Scott-continuous maps. (9 declarations; Abramsky & Jung 1994)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Riehl 2017, *Category theory in context*; Abramsky & Jung 1994, *Domain Theory*


### Category of Finite Linear Orders, Skeletal Finite Ordinals, and Fibers

`PaperLib.Order.Category.FinLinOrd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Category/FinLinOrd.lean) · 131 public theorems · 34 definitions · 1,058 lines

This module develops the bundled concrete category `PaperLib.FinLinOrd` ($\mathbf{Ord}_{<\omega}$) of finite linear orders (including the empty linear order) and monotone maps, its small skeletal category `PaperLib.FinOrdCat` ($\Delta_+$) of standard finite ordinals $[n]_+ = \{0, \dots, n - 1\}$ with the canonical skeletal equivalence `PaperLib.FinOrdCat.skeletalEquivalence`, binary ordinal sums (`PaperLib.FinOrdCat.osum`, `PaperLib.FinOrdCat.osumDesc`, `PaperLib.FinOrdCat.osumHom`), order-preserving fiber objects (`PaperLib.FinOrdCat.fiberObj`), and composable fiber restrictions (`PaperLib.FinOrdCat.compFiberRestr`), building on `PaperLib.Order.Hom.LexicographicFiber` under standard Lean axioms.

**Main definitions**

- `PaperLib.FinLinOrd`, `PaperLib.FinLinOrd.of`, `PaperLib.FinLinOrd.ofHom`, `PaperLib.FinLinOrd.isoMk`, `PaperLib.FinLinOrd.dual`, `PaperLib.FinLinOrd.dualEquiv`: concrete category of finite linear orders, forgetful/inclusion functors to `LinOrd` and `FinPartOrd` and from `NonemptyFinLinOrd`, and order-duality equivalence.
- `PaperLib.FinOrdCat`, `PaperLib.FinOrdCat.Carrier`, `PaperLib.FinOrdCat.toFinOrderIso`, `PaperLib.FinOrdCat.orderIsoOfIso`, `PaperLib.FinOrdCat.isoOfOrderIso`, `PaperLib.FinOrdCat.ofLinearOrder`, `PaperLib.FinOrdCat.ofLinearOrderIso`, `PaperLib.FinOrdCat.skeletalFunctor`, `PaperLib.FinOrdCat.skeletalEquivalence`, `PaperLib.FinOrdCat.empty`, `PaperLib.FinOrdCat.point`, `PaperLib.FinOrdCat.ofNat`: skeletal category $\Delta_+$ of finite ordinals, canonical representatives, initial/terminal objects, and skeletal inclusion into `PaperLib.FinLinOrd`.
- `PaperLib.FinOrdCat.osum`, `PaperLib.FinOrdCat.osumOrderIso`, `PaperLib.FinOrdCat.inlOsum`, `PaperLib.FinOrdCat.inrOsum`, `PaperLib.FinOrdCat.osumDesc`, `PaperLib.FinOrdCat.osumHom`: binary ordinal sums, summand inclusions, cross-dominated copairings, and bifunctoriality.
- `PaperLib.FinOrdCat.fiberObj`, `PaperLib.FinOrdCat.fiberOrderIso`, `PaperLib.FinOrdCat.fiberEmb`, `PaperLib.FinOrdCat.compFiberRestr`, `PaperLib.FinOrdCat.compFiberRestrRawOrderIso`, `PaperLib.FinOrdCat.compFiberRestrFiberOrderIso`: fiber objects, embeddings, and functorial fiber restrictions along composable morphisms in $\Delta_+$.

**Main results**

- `PaperLib.FinLinOrd.mono_iff_injective`, `PaperLib.FinLinOrd.epi_iff_surjective`, `PaperLib.FinLinOrd.isIso_iff_bijective`, `PaperLib.FinLinOrd.instBalanced`: characterizations of monomorphisms, epimorphisms, and isomorphisms in `PaperLib.FinLinOrd`, and balancedness.
- `PaperLib.FinOrdCat.instSubsingletonIso`, `PaperLib.FinOrdCat.iso_eq_refl`, `PaperLib.FinOrdCat.eq_id_of_isIso`, `PaperLib.FinOrdCat.eq_of_orderIso`, `PaperLib.FinOrdCat.skeletal`, `PaperLib.FinOrdCat.isSkeletonOf`, `PaperLib.FinOrdCat.mono_iff_injective`, `PaperLib.FinOrdCat.epi_iff_surjective`, `PaperLib.FinOrdCat.isIso_iff_bijective`, `PaperLib.FinOrdCat.instBalanced`: rigidity, skeletality, and balancedness of $\Delta_+$.
- `PaperLib.FinOrdCat.empty_osum`, `PaperLib.FinOrdCat.osum_empty`, `PaperLib.FinOrdCat.osum_hom_ext`, `PaperLib.FinOrdCat.eq_osumDesc_iff`, `PaperLib.FinOrdCat.exists_osum_comp_eq_iff`, `PaperLib.FinOrdCat.osumHom_id`, `PaperLib.FinOrdCat.osumHom_comp`: strict unit laws, joint epimorphicity, copairing universal property, and bifunctoriality for `PaperLib.FinOrdCat.osum`.
- `PaperLib.FinOrdCat.fiberObj_id`, `PaperLib.FinOrdCat.fiberObj_toPoint`, `PaperLib.FinOrdCat.fiberObj_fromEmpty`, `PaperLib.FinOrdCat.compFiberRestr_id`, `PaperLib.FinOrdCat.compFiberRestr_comp`, `PaperLib.FinOrdCat.fiberObj_compFiberRestr`, `PaperLib.FinOrdCat.fiberObj_osumHom_inl`, `PaperLib.FinOrdCat.fiberObj_osumHom_inr`: boundary fibers, functoriality of fiber restrictions, iterated fiber coherence, and summand fibers.

**Literature-linked results**

- *theorem, exact match* — Rigidity of finite linear orders, skeletality and equivalence of Δ_+ with FinLinOrd, initial/terminal objects, and balancedness (mono = injective, epi = surjective). (10 declarations; Riehl 2017)

**Sources**: [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


### Saturated Word Sets, Small Colimits in Frames, and Small Limits in Locales

`PaperLib.Order.Category.FrameColimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Category/FrameColimit.lean) · 62 public theorems · 12 definitions · 741 lines

This module constructs all small colimits in the category `Frm` ($\mathbf{Frm}$) of frames via saturated sets of formal finite-meet words over a small diagram $D : \mathcal{J} \to \mathbf{Frm}$ and the associated saturation closure operator `Frm.frmColimitCl` ($\mathrm{cl}_D$), and deduces by categorical duality that the category `Locale` ($\mathbf{Loc} = \mathbf{Frm}^{\mathrm{op}}$) of locales has all small limits. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Frm.FrmColimitWord`, `Frm.IsFrmColimitSaturated`, `Frm.shiftWordSet`, `Frm.frmColimitCl`, `Frm.frmColimitClosureOperator`: formal finite-meet words over a diagram of frames, saturated word sets, right-shifted word sets, and the saturation closure operator.
- `Frm.FrmColimitCarrier`, `Frm.FrmColimitCarrier.instCompleteLattice`, `Frm.FrmColimitCarrier.instFrame`, `Frm.FrmColimitCarrier.singleWordCarrier`, `Frm.FrmColimitCarrier.injHom`: the colimit frame of saturated word sets, principal single-word generators, and cocone injection frame homomorphisms.
- `Frm.frmColimitCocone`, `Frm.evalFrmColimitWord`, `Frm.frmCoconeDescHom`: the canonical colimit cocone, recursive word evaluation, and universal cocone-descent frame homomorphism.

**Main results**

- `Frm.IsFrmColimitSaturated.shiftWordSet`, `Frm.IsFrmColimitSaturated.append_mem_of_mem_frmColimitCl`, `Frm.FrmColimitCarrier.inf_frmColimitCl_le_of_append_mem`: right-shift invariance and the multiplicative closure law powering the infinite distributive law in `Frm.FrmColimitCarrier`.
- `Frm.FrmColimitCarrier.eq_iSup_singleWordCarrier`, `Frm.isFrmColimitSaturated_evalFrmColimitWord_le`, `Frm.frmCoconeDescHom_singleWordCarrier`, `Frm.isColimitFrmColimitCocone`: presentation by single-word generators and the universal colimit property of `Frm.frmColimitCocone`.
- `Frm.instHasColimitsOfShape`, `Frm.instHasColimits`, `Locale.instHasLimitsOfShape`, `Locale.instHasLimits`: existence of all small colimits in `Frm` and all small limits in `Locale`.
- `Frm.exists_isFrmColimitSaturated`, `Frm.exists_not_isFrmColimitSaturated`: non-vacuity witnesses showing both saturated and non-saturated word sets exist over the discrete power-set diagram.

**Literature-linked results**

- *theorem, exact match* — Small cocompleteness of Frm via generator-and-relation / saturated-word presentation and dual small completeness of Locale = Frm^op. (11 declarations; Picado & Pultr 2012)
- *theorem, close match* — Construction of coproducts and general colimits in the category of frames (products and limits of locales). (2 declarations; Dowker & Strauss 1976)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Dowker & Strauss 1976](https://doi.org/10.1007/bfb0080860), *Products and sums in the category of frames*


### Limits in Categories of Complete Lattices and Frames, Colimits of Locales, and Initial Frames

`PaperLib.Order.Category.FrameLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Category/FrameLimit.lean) · 67 public theorems · 22 definitions · 911 lines

Develops isomorphism reflection, explicit section-carrier limit cones, small completeness, and forgetful limit preservation for the categories `CompleteLat` of complete lattices and `Frm` of frames, deduces small cocompleteness of the opposite category `Locale` of locales, and characterizes the terminal and initial objects of `Frm` together with the resulting obstruction to preservation of empty colimits by `forget Frm` and `forget CompleteLat`.

**Main declarations**

- `CompleteLat.orderIsoOfBijective`, `CompleteLat.instReflectsIsomorphismsForget`, `CompleteLat.isIso_iff_bijective`: bijective complete lattice morphisms are order isomorphisms and isomorphisms in `CompleteLat`.
- `CompleteLat.CompleteLatLimitCarrier`, `CompleteLat.completeLatLimitCone`, `CompleteLat.isLimitCompleteLatLimitCone`, `CompleteLat.instHasLimitsOfShape`, `CompleteLat.instHasLimits`, `CompleteLat.instPreservesLimitsOfShapeForget`, `CompleteLat.instPreservesLimitsForget`: compatible-section limit carrier with coordinatewise suprema and infima, limit cones, small completeness of `CompleteLat`, and preservation of limits by `forget CompleteLat`.
- `Frm.instHasForgetToBddDistLat`, `Frm.forget_bddDistLat_lat_eq_forget_lat`, `Frm.orderIsoOfBijective`, `Frm.instReflectsIsomorphismsForget`, `Frm.isIso_iff_bijective`: forgetful functor `Frm ⥤ BddDistLat` compatible with `Frm ⥤ Lat`, and reflection of isomorphisms by `forget Frm`.
- `Frm.FrmLimitCarrier`, `Frm.frmLimitCone`, `Frm.isLimitFrmLimitCone`, `Frm.instHasLimitsOfShape`, `Frm.instHasLimits`, `Frm.instPreservesLimitsOfShapeForget`, `Frm.instPreservesLimitsForget`: compatible-section frame limit carrier with coordinatewise finite meets and arbitrary joins (and infima given by suprema of lower bounds in the carrier), limit cones, small completeness of `Frm`, and preservation of limits by `forget Frm`.
- `Locale.instHasColimitsOfShape`, `Locale.instHasColimits`: small cocompleteness of `Locale` by duality from `Frm`.
- `ULift.instHImp`, `ULift.instFrame`, `Frm.toTerminalHom`, `Frm.isTerminalPUnit`, `Frm.fromInitialFrameHom`, `Frm.frameHom_ulift_prop_ext`, `Frm.fromInitialHom`, `Frm.isInitialProp`, `Frm.instNontrivialProp`, `Frm.isEmpty_isInitial_forget_prop`, `Frm.not_preservesColimitsOfShape_empty_forget`: universe-lifted frame instances, terminal frame `PUnit`, initial two-element frame `ULift Prop`, nontriviality of the initial frame, and failure of `forget Frm` to preserve empty colimits.

**Literature-linked results**

- *theorem, exact match* — Coordinatewise compatible-section limits in CompleteLat and Frm, preservation of limits by forgetful functors, small cocompleteness of Locale, initial frame Ω = Prop (2-element chain), and terminal frame {∗}. (15 declarations; Picado & Pultr 2012)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Free Join-Semilattices with Bottom and the Finite-Powerset Monad

`PaperLib.Order.Category.FreeSemilattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Category/FreeSemilattice.lean) · 94 public theorems · 22 definitions · 1,022 lines

Constructs the free join-semilattice with bottom `FreeSemilatSup X` on any type `X : Type u` via finite subsets without requiring decidable equality, builds the free-forgetful adjunction `SemilatSupCat.free ⊣ forget SemilatSupCat`, identifies the induced finite-powerset monad `SemilatSupCat.finiteSetTypeMonad` on `Type u`, and proves explicitly that `forget SemilatSupCat` is monadic via an equivalence `SemilatSupCat ≌ finiteSetTypeMonad.Algebra`.

**Main declarations**

- `FreeSemilatSup`: carrier of finite subsets of `X` equipped with `SemilatticeSup` and `OrderBot`.
- `FreeSemilatSup.singleton`, `FreeSemilatSup.ofFinset`, `FreeSemilatSup.toFinset`, `FreeSemilatSup.equivFinset`, `FreeSemilatSup.map`, `FreeSemilatSup.join`, `FreeSemilatSup.lift`, `FreeSemilatSup.hom_ext`, `FreeSemilatSup.liftEquiv`: universal property and order isomorphism with `Finset X`.
- `SemilatSupCat.free`, `SemilatSupCat.adj`, `SemilatSupCat.finiteSetTypeMonad`, `SemilatSupCat.finiteSetTypeMonadEquivFinset`: free functor, free-forgetful adjunction, and finite-powerset monad on `Type u`.
- `SemilatSupCat.algebraToSemilatSup`, `SemilatSupCat.algebraEquiv`, `SemilatSupCat.instMonadicRightAdjointForget`: explicit equivalence between `SemilatSupCat` and Eilenberg-Moore algebras for `finiteSetTypeMonad`, yielding monadicity of `forget SemilatSupCat`.
- `SupBotHom.exists_ne_of_ne`, `SemilatSupCat.exists_hom_ne_of_ne`: separation of distinct elements by homomorphisms into any nontrivial join-semilattice with bottom.
- `FreeSemilatSup.natCard_eq_two_pow`, `FreeSemilatSup.cardinal_mk_of_infinite`, `FreeSemilatSup.cardinal_mk_eq_iff`, `FreeSemilatSup.nonempty_equiv_iff`, `SemilatSupCat.nonempty_iso_free_iff_nonempty_equiv`: cardinality formulas and rank rigidity for free join-semilattices.
- `SemilatSupCat.not_nonempty_iso_free_fin_three`, `SemilatSupCat.isoFreePUnitFinTwo`: non-freeness of `ULift (Fin 3)` and freeness of `ULift (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — The finite-powerset monad P_fin on Set and its Eilenberg–Moore equivalence with the category of join-semilattices with bottom (monadicity of forget SemilatSupCat). (8 declarations; Manes 1976)
- *theorem, exact match* — Separation property, cardinality |F(X)| = 2^|X| for finite X, isomorphism rank rigidity of free join-semilattices, and non-freeness of the 3-element chain. (5 declarations; Grätzer 2011)

**Sources**: [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Manes 1976](https://doi.org/10.1007/978-1-4612-9860-1), *Algebraic Theories*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### The Category of Inflattices, Galois-Adjoint Duality, and Biproducts

`PaperLib.Order.Category.InfLat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Category/InfLat.lean) · 68 public theorems · 34 definitions · 996 lines

Develops the category `Order.InfLat` of complete lattices and arbitrary-meet-preserving maps (`sInfHom`), establishes the Galois-adjoint duality `Order.InfLat.{u} ≌ (FormalTopology.SupLat.{u})ᵒᵖ` with the category of suplattices `FormalTopology.SupLat`, constructs arbitrary indexed biproducts (simultaneous categorical products and coproducts) in `Order.InfLat` via the coordinatewise complete lattice `∀ i, L i`, provides the corresponding indexed product and coproduct constructions for `FormalTopology.SupLat`, and includes concrete examples on `Set Bool`.

**Main definitions**

- `Order.InfLat`, `Order.InfLat.Hom`, `Order.InfLat.instCategory`, `Order.InfLat.ofHom`, `Order.InfLat.Iso.mk`, `Order.InfLat.orderIsoOfIso`: the category of complete lattices and arbitrary-meet-preserving maps (`sInfHom`).
- `Order.galoisLeftAdjoint`, `Order.galoisRightAdjoint`: canonical left and right Galois adjoints between `sInfHom` and `sSupHom`.
- `Order.InfLat.toSupLatOp`, `Order.InfLat.fromSupLatOp`, `Order.InfLat.equivSupLatOp`: contravariant Galois-adjoint duality `Order.InfLat.{u} ≌ (FormalTopology.SupLat.{u})ᵒᵖ`.
- `Order.InfLat.piObj`, `Order.InfLat.piProj`, `Order.InfLat.piLift`, `Order.InfLat.piFan`, `Order.InfLat.piInl`, `Order.InfLat.piDesc`, `Order.InfLat.piCofan`, `Order.InfLat.piBicone`, `Order.InfLat.piMap`: explicit coordinatewise products, coproducts, and biproducts in `Order.InfLat`.
- `Order.InfLat.supLatPiObj`, `Order.InfLat.supLatPiProj`, `Order.InfLat.supLatPiLift`, `Order.InfLat.supLatPiInl`, `Order.InfLat.supLatPiDesc`, `Order.InfLat.supLatPiMap`: explicit coordinatewise products and coproducts in `FormalTopology.SupLat`.
- `Order.InfLat.setBoolObj`, `Order.InfLat.notPreimageHom`, `Order.InfLat.notImageSupHom`, `Order.InfLat.constTruePreimageHom`: concrete examples on `Set Bool`.

**Main results**

- `Order.galoisConnection_galoisLeftAdjoint`, `Order.galoisLeftAdjoint_unique`, `Order.galoisLeftAdjoint_id`, `Order.galoisLeftAdjoint_comp`, `Order.galoisConnection_galoisRightAdjoint`, `Order.galoisRightAdjoint_unique`, `Order.galoisRightAdjoint_id`, `Order.galoisRightAdjoint_comp`, `Order.galoisRightAdjoint_galoisLeftAdjoint`, `Order.galoisLeftAdjoint_galoisRightAdjoint`: existence, uniqueness, contravariant functoriality, and mutual invertibility of Galois adjoints.
- `Order.InfLat.isZero_of_pUnit`, `Order.InfLat.instHasZeroObject`, `Order.InfLat.instHasZeroMorphisms`: zero object `PUnit` and zero morphisms in `Order.InfLat`.
- `Order.InfLat.isLimitPiFan`, `Order.InfLat.instHasProducts`, `Order.InfLat.isColimitPiCofan`, `Order.InfLat.instHasCoproducts`, `Order.InfLat.isBilimitPiBicone`, `Order.InfLat.instHasBiproductsOfShape`: arbitrary small biproducts in `Order.InfLat`.
- `Order.InfLat.isLimitSupLatPiFan`, `Order.InfLat.isColimitSupLatPiCofan`: limit fan and colimit cofan characterizations in `FormalTopology.SupLat`.
- `Order.InfLat.toSupLatOp_map_notPreimageHom`, `Order.InfLat.toSupLatOp_map_constTruePreimageHom`, `Order.InfLat.exists_nontrivial_duality_and_biproduct`: concrete examples of Galois duality and biproducts on `Set Bool`.

**Literature-linked results**

- *theorem, exact match* — Joyal–Tierney Galois-adjoint duality InfLat ≌ SupLat^op sending each sInf-preserving map to its unique sSup-preserving left adjoint. (8 declarations; Joyal & Tierney 1984)
- *theorem, exact match* — Existence of zero objects and arbitrary set-indexed biproducts in InfLat and SupLat via coordinatewise complete lattices. (8 declarations; Joyal & Tierney 1984)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Joyal & Tierney 1984](https://doi.org/10.1090/memo/0309), *An extension of the Galois theory of Grothendieck*


### Small Colimits, Epimorphisms, and Retractions in Categories of Orders

`PaperLib.Order.Category.PosetColimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Category/PosetColimit.lean) · 36 public theorems · 19 definitions · 816 lines

This module develops categorical order theory for `Preord`, `PartOrd`, `LinOrd`, and `NonemptyFinLinOrd`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Split monomorphisms out of finite nonempty linear orders**: every injective monotone map `f : N →o T` from a finite nonempty linear order `N` into any linear order `T` admits a monotone retraction `g : T →o N` (`OrderHom.exists_retraction_of_injective`, `LinOrd.exists_retraction_of_injective`, `NonemptyFinLinOrd.exists_isSplitMono_of_injective`).
2. **Monomorphisms and epimorphisms**: monomorphisms in `Preord`, `PartOrd`, and `LinOrd` are precisely injective monotone maps, and epimorphisms are precisely surjective monotone maps (`Preord.mono_iff_injective`, `Preord.epi_iff_surjective`, `PartOrd.mono_iff_function_injective`, `PartOrd.epi_iff_function_surjective`, `LinOrd.mono_iff_injective`, `LinOrd.epi_iff_surjective`).
3. **Small colimits in `Preord` and `PartOrd`**: explicit colimit cocones obtained by equipping the colimit in `Type u` with the smallest preorder making the cocone legs monotone (`Preord.ColimitCarrier`, `Preord.colimitCocone`, `Preord.isColimitColimitCocone`) and applying the antisymmetrization reflection `preordToPartOrd` (`PartOrd.antisymColimitCocone`, `PartOrd.isColimitAntisymColimitCocone`), establishing small cocompleteness (`Preord.hasColimits`, `PartOrd.hasColimits`), colimit preservation by `forget Preord`, and joint surjectivity of colimit cocones in both `Preord` and `PartOrd`.
4. **Sharpness and nontriviality examples**: `ℕ →o WithTop ℕ` has no monotone retraction (finiteness of `N` is necessary), `Empty →o Bool` has no retraction (nonemptiness of `N` is necessary), and binary coproducts of `PUnit` in `PartOrd` yield discrete two-point posets.

**Main definitions**

- `OrderHom.retractOfInjective`: explicit monotone retraction of an injective monotone map out of a finite nonempty linear order.
- `Preord.ColimitRel`, `Preord.ColimitCarrier`, `Preord.ColimitCarrier.instPreorder`, `Preord.ColimitCarrier.equivColimit`, `Preord.colimitCocone`: generated preorder relation, colimit carrier, and canonical colimit cocone in `Preord`.
- `PartOrd.toPreordToPartOrd`, `PartOrd.antisymColimitCocone`: inverse to the antisymmetrization counit and explicit colimit cocone in `PartOrd`.

**Main results**

- `OrderHom.exists_retraction_of_injective`, `LinOrd.exists_retraction_of_injective`, `LinOrd.exists_isSplitMono_of_injective`, `NonemptyFinLinOrd.exists_isSplitMono_of_injective`: monotone retractions and split monomorphisms out of finite nonempty linear orders.
- `Preord.mono_iff_injective`, `Preord.epi_iff_surjective`, `PartOrd.mono_iff_function_injective`, `PartOrd.epi_iff_function_surjective`, `LinOrd.mono_iff_injective`, `LinOrd.epi_iff_surjective`: characterizations of monomorphisms and epimorphisms in `Preord`, `PartOrd`, and `LinOrd`.
- `Preord.isColimitColimitCocone`, `Preord.hasColimits`, `Preord.preservesColimits_forget`, `Preord.jointly_surjective_of_isColimit`: small cocompleteness of `Preord`, colimit preservation by `forget Preord`, and joint surjectivity of colimit cocones.
- `PartOrd.isIso_counit_preordToPartOrd`, `PartOrd.isLeftAdjoint_preordToPartOrd`, `PartOrd.preservesColimits_preordToPartOrd`, `PartOrd.isColimitAntisymColimitCocone`, `PartOrd.hasColimits`, `PartOrd.jointly_surjective_of_isColimit`: small cocompleteness of `PartOrd` via antisymmetrization and joint surjectivity of colimit cocones.
- `OrderHom.not_exists_retraction_nat_withTop`, `OrderHom.not_exists_retraction_empty_bool`, `PartOrd.nontrivial`, `PartOrd.not_le_coprod_inl_inr`: sharpness and nontriviality results.

**Literature-linked results**

- *theorem, exact match* — Split monomorphisms out of finite nonempty chains and characterizations of monomorphisms (injective) and epimorphisms (surjective) in Preord, PartOrd, and LinOrd. (8 declarations; Adámek, Herrlich & Strecker 1990)
- *theorem, exact match* — Small cocompleteness of Preord (with forgetful preservation of colimits) and of the reflective subcategory PartOrd via the antisymmetrization left adjoint. (7 declarations; Adámek, Herrlich & Strecker 1990)

**Sources**: [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; Riehl 2017, *Category theory in context*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


