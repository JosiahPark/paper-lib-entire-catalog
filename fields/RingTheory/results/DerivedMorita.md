# Derived Morita

Area `PaperLib.RingTheory.DerivedMorita` of DeepMind's PaperLib: 26 modules, 566 public theorems, 298 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveEnvelope` | 60 | Projectivization of Additive Closures, Bounded Homotopy Lift, and Central Idempotent Loci |
| `Beilinson` | 41 | Beilinson's Lemma on Shifted Morphism Bijectivity and Triangulated Equivalences |
| `BoundedFgDerived/Center` | 30 | Morita Lifts Across Derived Levels and Central Actions on Tilting Complexes |
| `BoundedFgDerived/Witness` | 11 | Zero-Ring Separation, Rickard Base Cases, and Sharpness Counterexamples |
| `CompactMilnor` | 12 | Compactness of `A[0]` and Milnor Compact Factorization in `D(Mod-A)` |
| `DGDerivedCompare` | 26 | Comparison Between Right DG Modules Over `Cᵐᵒᵖ` and `D(Mod-C)` |
| `DGHomotopyLift` | 8 | Descent Utilities for `TauCeti.DGHomotopyCategory.lift` |
| `DerivedCompact` | 5 | Homology Representation of `C[0]` and Compactness of Perfect Complexes |
| `HomotopySplitting` | 21 | Countable Homotopy Splitting and Semiring-Linear Derived Categories |
| `KProjectiveDG` | 18 | K-Projective Differential Graded Right Modules and Cell Resolutions |
| `KaroubiTriangulated` | 12 | Balmer–Schlichting Karoubi Equivalence of Triangulated Categories |
| `KellerEquivalence` | 10 | Keller's Derived Tensor Functor and Derived Equivalence Criterion |
| `KellerTiltingProof` | 2 | Proof of Rickard–Keller Derived Category Equivalences from a Tilting Complex |
| `PerfectEquivalence` | 40 | Equivalence $K^b(\mathrm{proj}\text{-}A) \simeq \mathrm{Perf}(A)$ and Regular Generator |
| `Rickard` | 52 | Rickard–Keller Derived Morita Pillars, Multi-Level Equivalences, and Center Invariance |
| `RickardDescent` | 3 | Descent of Derived Equivalences to Perfect Complexes (Rickard Pillar 3) |
| `RickardTiltingProof` | 1 | Proof of the Rickard–Keller Tilting-to-Derived-Morita Equivalence |
| `TiltingComplex/Invariants` | 18 | Derived Morita Invariants, Division-Ring Rigidity, and Concrete Witnesses |
| `TiltingComplex/Morita` | 24 | Equivalence Relation, `Perf` Comparison, Classical Morita Lift, and Converse Realization |
| `TiltingDGModel` | 16 | Tilting DG Endomorphism Model and Derived Tensor Equivalences |
| `TwistedTotalization` | 43 | Totalization of Twisted Complexes over Cochain Complexes |
| `TwistedTriangulated` | 18 | Triangulated Totalization of Twisted Complexes into Bounded Homotopy Categories |
| `UpperTriangularAPR` | 19 | APR Two-Term Tilting Complex and Strictly Silting Separation over $T_2(K)$ |
| `UpperTriangularProjective/Defs` | 27 | Upper-Triangular $2 \times 2$ Matrix Algebra, Center, and Idempotent Projectives |
| `UpperTriangularProjective/GrothendieckGroup` | 20 | Projective Grothendieck Group Isomorphisms for $T_2(K)$ and $K \times K$ |
| `UpperTriangularProjective/Projective` | 29 | Indecomposable Projectives $P_1, P_2$ and Morphism Spaces over $T_2(K)$ |

### Projectivization of Additive Closures, Bounded Homotopy Lift, and Central Idempotent Loci

`PaperLib.RingTheory.DerivedMorita.AdditiveEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/AdditiveEnvelope.lean) · 60 public theorems · 19 definitions · 1,004 lines

For an object `M` of a preadditive category `C` with finite biproducts and endomorphism ring `Γ = End M`, `TauCeti.projectivizationFunctor M` restricts `Hom(M, -)` to `add(M)` with values in `TauCeti.finiteProjectiveModules Γᵐᵒᵖ`. This module establishes: (1) zero-object, biproduct, and Karoubian closure for `proj-A` and `add(M)` plus `TauCeti.finiteProjectiveRegularObj`; (2) `TauCeti.additiveClosureSelfObj`, `TauCeti.projectivizationFunctorSelfIso`, `R`-linearity of `preadditiveCoyonedaObj` and `projectivizationFunctor`, and `TauCeti.projectivizationEquivalence`; (3) the triangulated `R`-linear bounded homotopy lift `TauCeti.boundedHomotopyProjectivization` and single-complex generator isomorphism; (4) `CategoryTheory.Functor.pullbackCatCenterRingHom`, center isomorphisms `TauCeti.finiteProjectiveCatCenterRingEquiv` and `TauCeti.additiveClosureCatCenterRingEquiv`, the split surjection from `Z(K^b(proj-A))` to `Z(A)`, and thick closure of `CategoryTheory.CatCenter.zeroLocus` for shift-commuting central idempotents; and (5) nontriviality over `ℤ` and sharpness of `[IsIdempotentComplete C]` over `ℤ × ℤ`.

**Main declarations**

- `TauCeti.finiteProjectiveRegularObj`, `TauCeti.additiveClosureSelfObj`, `TauCeti.projectivizationFunctorSelfIso`, `TauCeti.projectivizationEquivalence`, `TauCeti.boundedHomotopyProjectivization`, `TauCeti.boundedHomotopyProjectivizationSingleSelfIso`: regular generator, `R`-linear projectivization, and triangulated bounded homotopy lift.
- `TauCeti.HomotopyCategory.Bounded.instLinearSingleFunctor`, `CategoryTheory.Functor.pullbackCatCenterRingHom`, `TauCeti.finiteProjectiveCatCenterRingEquiv`, `TauCeti.additiveClosureCatCenterRingEquiv`, `TauCeti.centerToBoundedProjectiveCatCenterRingHom`, `TauCeti.boundedProjectiveCatCenterToCenterRingHom`, `CategoryTheory.CatCenter.zeroLocus`, `CategoryTheory.CatCenter.app_eq_zero_of_triangEnvelope`, `TauCeti.prodFstCenterElem`: `K`-linearity of `singleFunctor`, center pullbacks, projective/additive-closure centers, split surjection, and zero loci.
- `TauCeti.not_isZero_finiteProjectiveRegularObj_int`, `TauCeti.instNontrivialCatCenterFiniteProjectiveInt`, `TauCeti.not_isIdempotentComplete_finiteFreeModulesProdInt`, `TauCeti.not_essSurj_projectivizationFunctor_finiteFreeProdInt`: nontriviality and sharpness.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*


### Beilinson's Lemma on Shifted Morphism Bijectivity and Triangulated Equivalences

`PaperLib.RingTheory.DerivedMorita.Beilinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/Beilinson.lean) · 41 public theorems · 10 definitions · 939 lines

This module formalizes Beilinson's full-faithfulness and triangulated equivalence criterion for triangulated functors between triangulated categories. Given a functor `F : C ⥤ D` commuting with `ℤ`-shifts, we study pairs `(X, Y)` of objects in `C` for which the canonical shifted morphism maps `F.shiftedHomMap X Y n : (X ⟶ Y⟦n⟧) → (F.obj X ⟶ (F.obj Y)⟦n⟧)` are bijective for every `n : ℤ`.

**Main declarations**

- `CategoryTheory.ObjectProperty.IsClassicalTriangulatedGenerator.nonempty`: every classical triangulated generator of a pretriangulated category is nonempty.
- `CategoryTheory.Functor.shiftedHomMap`, `CategoryTheory.Functor.shiftedHomAddMonoidHom`: canonical shifted morphism map and its bundled additive-group homomorphism.
- `CategoryTheory.Functor.IsShiftedHomBijective`, `CategoryTheory.Functor.IsShiftedHomBijective.map_bijective`: shifted morphism bijectivity across all `n : ℤ` and degree-`0` bijectivity on `X ⟶ Y`.
- `CategoryTheory.Functor.leftShiftedHomBijectiveLocus`, `CategoryTheory.Functor.rightShiftedHomBijectiveLocus`, `CategoryTheory.Functor.isShiftedHomBijective_of_triangEnvelope`: left/right Beilinson loci, their triangulated and retract closure instances, and two-variable propagation to `triangEnvelope`.
- `CategoryTheory.Functor.beilinsonFullyFaithfulOnTriangEnvelope`, `CategoryTheory.Functor.beilinsonFullyFaithful`, `CategoryTheory.Functor.essImage_eq_triangEnvelope_map`, `CategoryTheory.Functor.beilinsonEquivalenceTriangEnvelope`, `CategoryTheory.Functor.beilinsonEquivalence`, `CategoryTheory.Functor.beilinsonEquivalenceOfGenerator`: Beilinson full faithfulness, essential image equality, and triangulated (and `R`-linear) equivalences.
- `CategoryTheory.Functor.isShiftedHomBijective_iff_map_bijective_of_isPretilting`: degree-`0` reduction for pretilting objects.
- `CategoryTheory.Functor.isShiftedHomBijective_id_single_int_bounded`, `CategoryTheory.Functor.map_bijective_Qh_bounded_single_zmod_two`, `CategoryTheory.Functor.not_isShiftedHomBijective_Qh_bounded_single_zmod_two`, `CategoryTheory.Functor.exists_nontrivial_isShiftedHomBijective`, `CategoryTheory.Functor.exists_nontrivial_not_isShiftedHomBijective`: positive nontriviality and negative sharpness witnesses on `K^b(Mod-ℤ)` and `D^b(Mod-ℤ)`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier–Mukai Transforms in Algebraic Geometry*; [Gelfand & Manin 2003](https://doi.org/10.1007/978-3-662-12492-5), *Methods of Homological Algebra*; [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Beilinson 1978](https://doi.org/10.1007/bf01681436), *Coherent sheaves on Pⁿ and problems of linear algebra*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*


### Morita Lifts Across Derived Levels and Central Actions on Tilting Complexes

`PaperLib.RingTheory.DerivedMorita.BoundedFgDerived.Center` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/BoundedFgDerived/Center.lean) · 30 public theorems · 7 definitions · 484 lines

This module lifts classical Morita equivalences, `R`-algebra isomorphisms, and matrix equivalences across `D(Mod-A)`, `D^b(Mod-A)`, and `D^b_{fg}(Mod-A)`, establishes Noetherianity of opposite finite-dimensional algebras and upper-triangular `2 × 2` matrix algebras `T₂(K)`, builds the canonical central action `Z(A) → Z(End(T))` on `K^b(proj-A)`, proves its bijectivity on the regular generator `A[0]` and faithfulness on central idempotents for tilting complexes, and deduces the connectedness obstruction against a tilting complex on `K × K` with opposite endomorphism ring `K`.

**Main declarations**

- `PaperLib.Triangulated.LinearTriangulatedEquivalence.ofMoritaEquivalenceUnbounded`, `PaperLib.Triangulated.LinearTriangulatedEquivalence.ofMoritaEquivalenceBounded`, `PaperLib.Triangulated.LinearTriangulatedEquivalence.ofMoritaEquivalenceBoundedFg`, `TauCeti.matrixOpRingEquiv`, `TauCeti.matrixOpAlgEquiv`, `TauCeti.isNoetherianRing_mop_of_finite`, `TauCeti.instIsNoetherianRingUpperTriangularTwo`, `TauCeti.exists_tilting_of_algEquiv`, `TauCeti.exists_tilting_of_isMoritaEquivalent`, `TauCeti.exists_tilting_matrix`.
- `TauCeti.subringCenterToBoundedProjectiveEndCenterRingHom`, `TauCeti.centerToBoundedProjectiveEndCenterAlgHom`, `TauCeti.centerToBoundedProjectiveEndCenterAlgHom_regular_bijective`, `TauCeti.centerToBoundedProjectiveEndCenterAlgHom_eq_zero_iff_of_isIdempotentElem`, `TauCeti.not_exists_tilting_prod_self_to_field`.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [König & Zimmermann 1998](https://doi.org/10.1007/bfb0096366), *Derived Equivalences for Group Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*


### Zero-Ring Separation, Rickard Base Cases, and Sharpness Counterexamples

`PaperLib.RingTheory.DerivedMorita.BoundedFgDerived.Witness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/BoundedFgDerived/Witness.lean) · 11 public theorems · 0 definitions · 486 lines

This module establishes (under standard Lean axioms) non-equivalence with zero rings across all four derived levels, (under standard Lean axioms) Rickard base-case witnesses (self-equivalence, `ℤ` vs `M₂(ℤ)`, division-ring pretilting rigidity, and APR central-action bijectivity over `T₂(K)`), and (under standard Lean axioms) hypothesis-sharpness counterexamples separating silting from tilting and pretilting from tilting generation.

**Main declarations**

- `TauCeti.not_isDerivedMoritaEquivalent_of_nontrivial_of_subsingleton`, `TauCeti.not_isUnboundedDerivedEquivalent_of_nontrivial_of_subsingleton`, `TauCeti.not_isBoundedDerivedEquivalent_of_nontrivial_of_subsingleton`, `TauCeti.not_isBoundedFgDerivedEquivalent_of_nontrivial_of_subsingleton`.
- `TauCeti.rickard_baseCase_self`, `TauCeti.rickard_baseCase_matrix_two_int`, `TauCeti.nonempty_algEquiv_of_isPretilting_divisionRing`, `TauCeti.rickard_baseCase_divisionRing_iff`, `TauCeti.centerToBoundedProjectiveEndCenterAlgHom_aprTilting_bijective`.
- `TauCeti.rickard_sharpness_silting_not_tilting`, `TauCeti.rickard_sharpness_pretilting_not_generating`.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [König & Zimmermann 1998](https://doi.org/10.1007/bfb0096366), *Derived Equivalences for Group Rings*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*; [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*


### Compactness of `A[0]` and Milnor Compact Factorization in `D(Mod-A)`

`PaperLib.RingTheory.DerivedMorita.CompactMilnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/CompactMilnor.lean) · 12 public theorems · 6 definitions · 1,165 lines

This module establishes the compactness and Milnor sequential-colimit factorization machinery used in Rickard's descent of derived equivalences to perfect complexes:

- `TauCeti.RickardDescent.evalH0` and `TauCeti.RickardDescent.evalH0_bijective`: natural additive bijection `(A[0] ⟶ Y) ≃ H⁰(Y)` in `D(Mod-A)`.
- `TauCeti.RickardDescent.IsCompactIn` and `TauCeti.RickardDescent.HasConstCoprodCompactness`: coproduct compactness for `A[0]` (both countable and `Type u`-indexed), equivalence transport, and constant-coproduct compactness in `D(Mod-B)` and `D^b(Mod-B)`.
- `TauCeti.RickardDescent.exists_retract_bounded_projective_of_isCompactIn_nat`: every `ℕ`-compact object of `D(Mod-B)` is a retract of `Q(P)` for a bounded complex `P` of projective `B`-modules, via Milnor short exact sequences for canonical (`truncLE`) and stupid (`stupidTrunc`) towers.

**Main declarations**

- `TauCeti.RickardDescent.evalH0`, `TauCeti.RickardDescent.evalH0_bijective`, `TauCeti.RickardDescent.IsCompactIn`, `TauCeti.RickardDescent.HasConstCoprodCompactness`, `TauCeti.RickardDescent.isCompactIn_nat_single_regular`, `TauCeti.RickardDescent.isCompactIn_type_single_regular`, `TauCeti.RickardDescent.isCompactIn_of_equiv`, `TauCeti.RickardDescent.hasConstCoprodCompactness_of_isCompactIn`, `TauCeti.RickardDescent.hasConstCoprodCompactness_of_boundedEquiv`, `TauCeti.RickardDescent.exists_retract_bounded_projective_of_isCompactIn_nat`.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Bökstedt & Neeman 1993](https://openalex.org/W196115567), *Homotopy limits in triangulated categories*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*


### Comparison Between Right DG Modules Over `Cᵐᵒᵖ` and `D(Mod-C)`

`PaperLib.RingTheory.DerivedMorita.DGDerivedCompare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/DGDerivedCompare.lean) · 26 public theorems · 27 definitions · 1,400 lines

This module constructs the triangulated comparison between right DG modules over an ordinary ring `Cᵐᵒᵖ` (concentrated in degree `0` with zero differential) and the unbounded derived category `DerivedCategory (ModuleCat.{u} C)`, proving localizing generation of `D(Mod-C)` by `C[0]`.

**Main declarations**

- `TauCeti.DGDerivedCompare.trivialOpDGAlgebra`: `Cᵐᵒᵖ` viewed as a DG `R₀`-algebra in degree `0`.
- `TauCeti.DGDerivedCompare.toCochainFunctor`, `TauCeti.DGDerivedCompare.toHomotopyFunctor`, `TauCeti.DGDerivedCompare.toDerivedFunctor`: exact `R₀`-linear triangulated coproduct-preserving comparison functors from right DG `Cᵐᵒᵖ`-modules to `Ch(Mod-C)`, `K(Mod-C)`, and `D(Mod-C)`.
- `TauCeti.DGDerivedCompare.isIso_toDerivedFunctor_map_of_isQuasiIsoClosed`: closed quasi-isomorphisms become isomorphisms in `D(Mod-C)`.
- `TauCeti.DGDerivedCompare.eq_top_of_localizing_derived`: every `Type u`-coproduct-closed isomorphism-closed triangulated subcategory of `D(Mod-C)` containing `C[0]` is `⊤`.

**Sources**: [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Keller 2007](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### Descent Utilities for `TauCeti.DGHomotopyCategory.lift`

`PaperLib.RingTheory.DerivedMorita.DGHomotopyLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/DGHomotopyLift.lean) · 8 public theorems · 3 definitions · 303 lines

This module provides descent utilities for functors lifted along `dgClosedToHomotopy R` to `DGHomotopyCategory R C`: descending natural isomorphisms, proving natural transformation equality on closed objects, and lifting `Additive`, `Linear R`, `CommShift ℤ`, and `Discrete J`-colimit preservation.

**Main declarations**

- `TauCeti.DGDerivedCompare.natIsoLift`, `TauCeti.DGDerivedCompare.natTrans_ext_dgClosed`
- `TauCeti.DGDerivedCompare.additiveLift`, `TauCeti.DGDerivedCompare.linearLift`
- `TauCeti.DGDerivedCompare.liftCommShiftIso`, `TauCeti.DGDerivedCompare.commShiftLift`
- `TauCeti.DGDerivedCompare.preservesColimitsOfShape_of_dgClosedCompIso`, `TauCeti.DGDerivedCompare.preservesColimitsOfShapeLift`

**Sources**: [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*


### Homology Representation of `C[0]` and Compactness of Perfect Complexes

`PaperLib.RingTheory.DerivedMorita.DerivedCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/DerivedCompact.lean) · 5 public theorems · 5 definitions · 613 lines

This module constructs the natural additive isomorphism `(C[0] ⟶ X) ≃+ H⁰(X)` in `DerivedCategory (ModuleCat.{u} C)`, proves that derived homology preserves `Type u`-indexed coproducts, and deduces that every perfect complex in `D(Mod-C)` is compact with respect to `Type u`-indexed coproducts.

**Main declarations**

- `TauCeti.DGDerivedCompare.evalOneHomologyZero`: natural additive homomorphism `(C[0] ⟶ X) →+ H⁰(X)` evaluating on `1 ∈ H⁰(C[0])`.
- `TauCeti.DGDerivedCompare.regularSingleHomAddEquiv`: natural additive isomorphism `(C[0] ⟶ X) ≃+ H⁰(X)`.
- `TauCeti.DGDerivedCompare.homologyFunctor_preservesColimitsOfShape_discrete`: derived homology `Hⁿ` preserves `Type u`-indexed coproducts.
- `TauCeti.DGDerivedCompare.coproductHomMap`, `TauCeti.DGDerivedCompare.IsCompactDerived`: compactness predicate in `D(Mod-C)` with respect to `Type u`-indexed coproducts.
- `TauCeti.DGDerivedCompare.isCompact_of_isPerfect`: every perfect complex in `D(Mod-C)` is compact.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Bökstedt & Neeman 1993](https://openalex.org/W196115567), *Homotopy limits in triangulated categories*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*


### Countable Homotopy Splitting and Semiring-Linear Derived Categories

`PaperLib.RingTheory.DerivedMorita.HomotopySplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/HomotopySplitting.lean) · 21 public theorems · 5 definitions · 776 lines

This module proves Bökstedt–Neeman idempotent completeness from countable coproducts in pretriangulated categories, transfers coproducts and idempotent completeness to unbounded homotopy and derived categories, generalizes `R`-linear enrichment of categorical centers, additive localizations, shifts, and derived categories from rings to arbitrary semirings `R` (`rfl`-equal to Mathlib's `[Ring R]` instances), and proves nontriviality and idempotent-splitting witnesses on `HomotopyCategory (ModuleCat.{0} ℤ) (.up ℤ)` and `DerivedCategory (ModuleCat.{0} ℤ)`.

**Main declarations**

- `CategoryTheory.Pretriangulated.isIdempotentComplete_of_hasCoproductsOfShape_nat`, `HomotopyCategory.instPreservesColimitDiscreteQuotient`, `HomotopyCategory.instPreservesColimitsOfShapeDiscreteQuotient`, `HomotopyCategory.instHasCoproductsOfShape`, `HomotopyCategory.instIsIdempotentComplete`: Bökstedt–Neeman idempotent splitting and unbounded homotopy coproducts.
- `CategoryTheory.Localization.preservesCoproduct_of_hasRightCalculusOfFractions`, `CategoryTheory.Localization.preservesCoproductsOfShape_of_hasRightCalculusOfFractions`, `CategoryTheory.Localization.hasCoproductsOfShape_of_hasRightCalculusOfFractions`, `DerivedCategory.instPreservesColimitsOfShapeDiscreteQh`, `DerivedCategory.instPreservesColimitsOfShapeDiscreteQ`, `DerivedCategory.instHasCoproductsOfShape`, `DerivedCategory.instIsIdempotentComplete`: coproducts in right-fraction localizations and `DerivedCategory C` under `AB4`.
- `CategoryTheory.Linear.toCatCenterOfSemiring`, `CategoryTheory.Linear.ofRingMorphismOfSemiring`, `CategoryTheory.Localization.linearOfSemiring`, `CategoryTheory.Localization.functor_linear_of_semiring`, `CategoryTheory.Localization.functor_linear_iff_of_semiring`, `CategoryTheory.Shift.linear_of_localization_of_semiring`, `DerivedCategory.instLinearOfSemiring`, `DerivedCategory.instFunctorLinearQhOfSemiring`, `DerivedCategory.instFunctorLinearQOfSemiring`, `DerivedCategory.instFunctorLinearShiftOfSemiring`, `DerivedCategory.instFunctorLinearSingleOfSemiring`: semiring-linear centers, localizations, shifts, and derived categories.
- `HomotopyCategory.not_isZero_singleFunctor_int`, `HomotopyCategory.instNontrivialEndSingleFunctorInt`, `HomotopyCategory.exists_nontrivial_idempotent_split_singleFunctor_biprod_int`, `DerivedCategory.not_isZero_singleFunctor_int`, `DerivedCategory.instNontrivialEndSingleFunctorInt`, `DerivedCategory.exists_nontrivial_idempotent_split_singleFunctor_biprod_int`: nontriviality and nontrivial idempotent-splitting witnesses on `K(Mod-ℤ)` and `D(Mod-ℤ)`.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bökstedt & Neeman 1993](https://openalex.org/W196115567), *Homotopy limits in triangulated categories*


### K-Projective Differential Graded Right Modules and Cell Resolutions

`PaperLib.RingTheory.DerivedMorita.KProjectiveDG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/KProjectiveDG.lean) · 18 public theorems · 22 definitions · 1,492 lines

For a differential graded `R`-algebra `(A, 𝒜, d)` (regarded as a curved DG algebra of curvature zero), this module develops the triangulated homotopy category `K(A)` of right DG `A`-modules, its K-projective full triangulated subcategory `K_p(A)`, the degree-zero Yoneda identification `Hom_{K(A)}(A, M) ≃ₗ[R] H⁰(M)`, compactness of the free rank-one module `A` in `K(A)`, and the explicit Keller cell resolution theorem showing that every localizing subcategory of `K(A)` containing `A` contains all of `K_p(A)`.

**Main declarations**

- `TauCeti.DGKProjective.IsAcyclicDG`: acyclicity of an object of `K(A)`.
- `TauCeti.DGKProjective.IsKProjectiveDG`: left orthogonality to acyclic DG modules.
- `TauCeti.DGKProjective.freeObj`, `TauCeti.DGKProjective.freeHomotopyObj`, `TauCeti.DGKProjective.freeKProjectiveObj`: the free rank-one right DG module `A` in the closed, homotopy, and K-projective categories.
- `TauCeti.DGKProjective.freeHomLinearEquivCohomologyZero`: `R`-linear isomorphism `(freeHomotopyObj ⟶ M) ≃ₗ[R] H⁰(M)`.
- `TauCeti.DGKProjective.isPretilting_freeKProjectiveObj`: pretilting criterion when `Hᵖ(A) = ⊥` for `p ≠ 0`.
- `TauCeti.DGKProjective.exists_quasiIso_cellResolution`: explicit Milnor-telescope cell resolution of any right DG module inside any localizing subcategory containing `A`.
- `TauCeti.DGKProjective.isKProjectiveDG_le_of_localizing`: `K_p(A)` is contained in every `Type u`-coproduct-closed isomorphism-closed triangulated subcategory containing `A`.

**Sources**: [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*


### Balmer–Schlichting Karoubi Equivalence of Triangulated Categories

`PaperLib.RingTheory.DerivedMorita.KaroubiTriangulated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/KaroubiTriangulated.lean) · 12 public theorems · 9 definitions · 1,050 lines

We prove two general results on triangulated categories and idempotent completion:

1. **Balmer–Schlichting retract theorem for distinguished triangles**: in any pretriangulated category, a retract of a distinguished triangle is distinguished (`distinguished_of_retract`).
2. **Triangulated equivalence from a span of dense fully faithful functors**: given a span of fully faithful `R`-linear triangulated functors `F₁ : 𝒯 ⥤ 𝒟₁` and `F₂ : 𝒯 ⥤ 𝒟₂` from a pretriangulated category `𝒯` into idempotent-complete `R`-linear triangulated categories `𝒟₁, 𝒟₂` with binary biproducts, such that `F₁.obj g` and `F₂.obj g` are classical triangulated generators of `𝒟₁` and `𝒟₂`, the Karoubi extensions yield an `R`-linear triangulated equivalence `𝒟₁ ≌ 𝒟₂` (`karoubiSpanEquivalence`).

**Main declarations**

- `TauCeti.distinguished_of_retract`: a retract of a distinguished triangle is distinguished.
- `TauCeti.retractClosure_isTriangulated`: the retract closure of a triangulated subcategory in an idempotent-complete pretriangulated category with binary biproducts is triangulated.
- `TauCeti.karoubiSpanEquivalence`: the `R`-linear triangulated equivalence `𝒟₁ ≌ 𝒟₂` induced by a span of fully faithful `R`-linear triangulated functors hitting classical generators.

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Balmer & Schlichting 2001](https://doi.org/10.1006/jabr.2000.8529), *Idempotent Completion of Triangulated Categories*


### Keller's Derived Tensor Functor and Derived Equivalence Criterion

`PaperLib.RingTheory.DerivedMorita.KellerEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/KellerEquivalence.lean) · 10 public theorems · 13 definitions · 1,493 lines

Given a differential graded `(Γ, B)`-bimodule `X`, tensoring on the right by `X` descends to a triangulated `R₀`-linear coproduct-preserving functor `tensorBimoduleHomotopyFunctor X : DGHomotopyCat hΓ ⥤ DGHomotopyCat hB`. When `B = Cᵐᵒᵖ` with the trivial DG structure, composing with the K-projective inclusion and `toDerivedFunctor R₀ C` yields `derivedTensorFunctor X : KProjectiveCat hΓ ⥤ DerivedCategory (ModuleCat.{u} C)`.

**Main declarations**

- `TauCeti.DGKeller.tensorBimoduleClosedFunctor`, `TauCeti.DGKeller.tensorBimoduleHomotopyFunctor`
- `TauCeti.DGKeller.freeTensorBimoduleIso`, `TauCeti.DGKeller.derivedTensorFunctor`
- `TauCeti.DGKeller.derivedTensorFunctorFreeIso`, `TauCeti.DGKeller.isEquivalence_derivedTensorFunctor`

**Sources**: [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Keller 2007](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Toën 2006](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*


### Proof of Rickard–Keller Derived Category Equivalences from a Tilting Complex

`PaperLib.RingTheory.DerivedMorita.KellerTiltingProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/KellerTiltingProof.lean) · 2 public theorems · 10 definitions · 1,423 lines

Given a tilting complex `T ∈ K^b(proj-B)` and an `R`-algebra isomorphism `φ : A ≃ₐ[R] (End T)ᵐᵒᵖ` over an arbitrary commutative ring `R : Type w`, this module proves all three derived-category equivalences of Rickard–Keller:

1. **Unbounded derived equivalence** (`D(Mod-A) ≌ D(Mod-B)`): transferred from `unboundedEquivOfTiltingBase` over the center `R₀ := Subring.center B : Type u` to `R`-linearity via the canonical central homomorphism `R → R₀`.
2. **Bounded derived equivalence** (`D^b(Mod-A) ≌ D^b(Mod-B)`): proved by characterizing bounded complexes via boundedness of shifted Hom-groups from `C[0]` (and hence from any perfect complex) and restricting the unbounded equivalence along `DerivedCategory.TStructure.t.bounded`.
3. **Bounded finitely generated derived equivalence** (`D^b_{fg}(Mod-A) ≌ D^b_{fg}(Mod-B)` when `A` and `B` are left Noetherian): proved by finite perfect approximation of objects in `D^b_{fg}(Mod-C)` (using finite generation of cohomology, finite biproducts of shifted `C[0]`, and the octahedral axiom) together with upper Hom-amplitude of perfect complexes.

**Main declarations**

- `TauCeti.RickardTilting.unboundedEquivOfTilting`, `TauCeti.RickardTilting.unboundedEquivOfTiltingRegularIso`: the `R`-linear triangulated unbounded derived equivalence `D(Mod-A) ≌ D(Mod-B)` sending `A[0]` to `T`.
- `TauCeti.RickardTilting.restrictLinearTriangulatedEquivalence`: generic full-subcategory restriction of an `R`-linear triangulated equivalence.
- `TauCeti.RickardTilting.rickardKeller_derivedCategoryEquivalences_of_tilting_proof`: complete proof under standard Lean axioms of `TauCeti.rickardKeller_derivedCategoryEquivalences_of_tilting`.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*


### Equivalence $K^b(\mathrm{proj}\text{-}A) \simeq \mathrm{Perf}(A)$ and Regular Generator

`PaperLib.RingTheory.DerivedMorita.PerfectEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/PerfectEquivalence.lean) · 40 public theorems · 13 definitions · 1,069 lines

For an associative unital ring `A`, we construct `TauCeti.boundedProjectiveToDerived A` and `TauCeti.boundedProjectiveToPerfect A`, prove `K`-projectivity of bounded projective representatives, and establish the (`R`-linear) triangulated equivalence `TauCeti.boundedProjectiveEquivPerfect A`. Via countable-coproduct Eilenberg-swindle splitting in `K(Mod-A)` and cone-truncation induction, we prove unconditional retract stability of `DerivedDeRham.IsPerfect A` in `D(Mod-A)`, yielding idempotent completeness and finite biproducts on `Perf(A)` and `K^b(proj-A)`. Built on `TauCeti.finiteProjectiveRegularObj A`, we show `A[0]` is a classical tilting generator in both categories with `Perf(A) = thick_{D(Mod-A)}(A[0])`, construct `A ≃ₐ[R] (End(A[0]))ᵐᵒᵖ` with evaluation-at-`1` inverses, and give separating witnesses over `ℤ` (`(ℤ/2ℤ)[0] ∈ Perf(ℤ)`) and `ℚ` (`(ℕ →₀ ℚ)[0] ∉ Perf(ℚ)`).

**Main declarations**

- `TauCeti.boundedProjectiveToDerived`, `TauCeti.essImage_boundedProjectiveToDerived`, `TauCeti.boundedProjectiveToPerfect`, `TauCeti.boundedProjectiveEquivPerfect`, `TauCeti.perfectSingleFunctor`, `TauCeti.boundedProjectiveToPerfectSingleIso`: derived embedding and (`R`-linear) triangulated equivalence `K^b(proj-A) ≌ Perf(A)`.
- `TauCeti.DerivedDeRham.instIsStableUnderRetractsIsPerfect`, `TauCeti.DerivedDeRham.instIsIdempotentCompleteFullSubcategoryIsPerfect`, `TauCeti.instIsIdempotentCompleteBoundedFiniteProjectiveModules`: retract stability and Karoubian closure of `Perf(A)` and `K^b(proj-A)`.
- `TauCeti.boundedProjectiveRegularGenerator`, `TauCeti.perfectRegularGenerator`, `TauCeti.isTilting_boundedProjectiveRegularGenerator`, `TauCeti.isTilting_perfectRegularGenerator`, `TauCeti.isPerfect_eq_triangEnvelope_single_regular`, `TauCeti.perfectRegularEndOpAlgEquiv`, `TauCeti.boundedProjectiveRegularEndOpAlgEquiv`: regular tilting generators and opposite endomorphism `R`-algebra equivalences.
- `TauCeti.isPerfect_single_zmod_two_int`, `TauCeti.isPerfect_single_zmod_two_int_and_not_projective`, `TauCeti.projective_finsupp_rat`, `TauCeti.not_isPerfect_single_finsupp_rat`: separating witnesses over `ℤ` and `ℚ`.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*; [Bökstedt & Neeman 1993](https://openalex.org/W196115567), *Homotopy limits in triangulated categories*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*


### Rickard–Keller Derived Morita Pillars, Multi-Level Equivalences, and Center Invariance

`PaperLib.RingTheory.DerivedMorita.Rickard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/Rickard.lean) · 52 public theorems · 4 definitions · 966 lines

Flags: 18 results depend on megatheorems

Canonical Rickard–Keller derived Morita pillars—comprising the proved theorems in Lean with standard axioms `TauCeti.rickardKeller_derivedEquivalence_of_tilting` (Pillar 1) and `TauCeti.rickard_isDerivedMoritaEquivalent_of_derivedEquivalence` (Pillar 3) together with the single `megatheorem` pillar `TauCeti.rickardKeller_derivedCategoryEquivalences_of_tilting` (Pillar 2)—and their `@[megatheorem_corollary]` consequences uniting `K^b(proj)`, `Perf`, `D^b(Mod)`, `D(Mod)`, and (in the left Noetherian case) `D^b_{fg}(Mod)`, transfers of projective `K₀` and central-idempotent connectedness invariants, eight-way division-ring derived rigidity, Rickard's center invariance theorem (`Z(A) ≃ₐ[R] Z(End T)` and `Z(A) ≃ₐ[R] Z(B)`), commutative derived Morita rigidity, and unmarked (under standard Lean axioms) center-sharpness witnesses.

**Main declarations**

- Proved (under standard Lean axioms) pillars: `TauCeti.rickardKeller_derivedEquivalence_of_tilting` (Pillar 1), `TauCeti.rickard_isDerivedMoritaEquivalent_of_derivedEquivalence` (Pillar 3).
- Canonical `megatheorem` pillar: `TauCeti.rickardKeller_derivedCategoryEquivalences_of_tilting` (Pillar 2).
- Multi-level equivalences & `List.TFAE`: `TauCeti.isDerivedMoritaEquivalent_iff_exists_tilting`, `TauCeti.isDerivedMoritaEquivalent_iff_exists_perfect_tilting`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.ofTilting`, `TauCeti.isUnboundedDerivedEquivalent_iff_isDerivedMoritaEquivalent`, `TauCeti.isBoundedDerivedEquivalent_iff_isDerivedMoritaEquivalent`, `TauCeti.isBoundedFgDerivedEquivalent_iff_isDerivedMoritaEquivalent`, `TauCeti.isBoundedFgDerivedEquivalent_mop_iff_exists_tilting_end`, `TauCeti.tfae_rickard_derivedMorita`, `TauCeti.tfae_rickard_derivedMorita_noetherian`.
- Invariants & division-ring rigidity: `PaperLib.RingTheory.Morita.IsUnboundedDerivedEquivalent.nonempty_splitK0Equiv`, `PaperLib.RingTheory.Morita.IsBoundedDerivedEquivalent.nonempty_splitK0Equiv`, `PaperLib.RingTheory.Morita.IsBoundedFgDerivedEquivalent.nonempty_splitK0Equiv`, `PaperLib.RingTheory.Morita.IsUnboundedDerivedEquivalent.nonempty_exactK0Equiv`, `PaperLib.RingTheory.Morita.IsBoundedDerivedEquivalent.nonempty_exactK0Equiv`, `PaperLib.RingTheory.Morita.IsBoundedFgDerivedEquivalent.nonempty_exactK0Equiv`, `not_isUnboundedDerivedEquivalent_of_nontrivial_center_idempotent`, `not_isBoundedDerivedEquivalent_of_nontrivial_center_idempotent`, `not_isBoundedFgDerivedEquivalent_of_nontrivial_center_idempotent`, `not_isBoundedFgDerivedEquivalent_prod`, `not_isBoundedFgDerivedEquivalent_upperTriangularTwo_prod`, `not_isBoundedFgDerivedEquivalent_int_prod_int`, `tfae_divisionRing_allDerivedEquivalences`.
- Center invariance & commutative rigidity: `centerToBoundedProjectiveEndCenterAlgEquiv`, `subringCenterToBoundedProjectiveEndCenterRingHom_bijective`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.nonempty_subringCenterRingEquiv`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.nonempty_centerAlgEquiv`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.nonempty_centerAlgEquiv`, `PaperLib.RingTheory.Morita.IsUnboundedDerivedEquivalent.nonempty_centerAlgEquiv`, `PaperLib.RingTheory.Morita.IsBoundedDerivedEquivalent.nonempty_centerAlgEquiv`, `PaperLib.RingTheory.Morita.IsBoundedFgDerivedEquivalent.nonempty_centerAlgEquiv`, `isDerivedMoritaEquivalent_iff_nonempty_algEquiv_of_commRing`, `tfae_commRing_derivedMorita`, `tfae_commRing_derivedMorita_noetherian`, `not_isDerivedMoritaEquivalent_int_rat`.
- Center sharpness: `not_surjective_centerToBoundedProjectiveEndCenterAlgHom_strictlySilting`, `not_injective_centerToBoundedProjectiveEndCenterAlgHom_prodFstProj`.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [König & Zimmermann 1998](https://doi.org/10.1007/bfb0096366), *Derived Equivalences for Group Rings*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [König 1991](https://doi.org/10.1016/0022-4049(91)90029-2), *Tilting complexes, perpendicular categories and recollements of derived module categories of rings*


### Descent of Derived Equivalences to Perfect Complexes (Rickard Pillar 3)

`PaperLib.RingTheory.DerivedMorita.RickardDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/RickardDescent.lean) · 3 public theorems · 2 definitions · 1,236 lines

This module proves Rickard's descent theorem: an `R`-linear triangulated equivalence between `D(Mod-A)` and `D(Mod-B)`, between `D^b(Mod-A)` and `D^b(Mod-B)`, or (when `A` and `B` are left Noetherian) between `D^b_{fg}(Mod-A)` and `D^b_{fg}(Mod-B)` restricts to an `R`-linear triangulated equivalence `Perf(A) ≌ Perf(B)` and hence yields `IsDerivedMoritaEquivalent R A B`.

**Main declarations**

- `TauCeti.isDerivedMoritaEquivalent_of_unbounded`: unbounded derived equivalence implies derived Morita equivalence.
- `TauCeti.isDerivedMoritaEquivalent_of_bounded`: bounded derived equivalence implies derived Morita equivalence.
- `TauCeti.isDerivedMoritaEquivalent_of_boundedFg`: bounded finitely generated derived equivalence over left Noetherian rings implies derived Morita equivalence.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*; [Bökstedt & Neeman 1993](https://openalex.org/W196115567), *Homotopy limits in triangulated categories*


### Proof of the Rickard–Keller Tilting-to-Derived-Morita Equivalence

`PaperLib.RingTheory.DerivedMorita.RickardTiltingProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/RickardTiltingProof.lean) · 1 public theorems · 21 definitions · 1,263 lines

Given a commutative ring `R`, `R`-algebras `A` and `B`, a tilting complex `T ∈ K^b(proj-B)`, and an `R`-algebra isomorphism `φ : A ≃ₐ[R] (End T)ᵐᵒᵖ`, we construct an `R`-linear triangulated equivalence `K^b(proj-A) ≌ K^b(proj-B)` following the Rickard–Keller tilting construction.

**Main declarations**

- `TauCeti.rickardKeller_derivedEquivalence_of_tilting_proof`: pure-proof in Lean with standard axioms of `TauCeti.rickardKeller_derivedEquivalence_of_tilting`.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [König & Zimmermann 1998](https://doi.org/10.1007/bfb0096366), *Derived Equivalences for Group Rings*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*; [Bondal & Kapranov 1991](https://doi.org/10.1070/sm1991v070n01abeh001253), *Enhanced Triangulated Categories*; [Balmer & Schlichting 2001](https://doi.org/10.1006/jabr.2000.8529), *Idempotent Completion of Triangulated Categories*


### Derived Morita Invariants, Division-Ring Rigidity, and Concrete Witnesses

`PaperLib.RingTheory.DerivedMorita.TiltingComplex.Invariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/TiltingComplex/Invariants.lean) · 18 public theorems · 5 definitions · 449 lines

We prove projective Grothendieck group invariance (`SplitK0` and `ExactK0`), central-idempotent connectedness invariance (`not_isDerivedMoritaEquivalent_of_nontrivial_center_idempotent` and `not_isDerivedMoritaEquivalent_prod`), unconditional division-ring derived Morita rigidity (`tfae_divisionRing_derivedMorita`), and concrete positive and negative separation witnesses over `ℤ`, `ℝ`, `ℂ`, and `ℍ[ℝ]`.

**Main declarations**

- `TauCeti.splitToExactProjectiveK0Equiv`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.splitK0Equiv`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.exactK0Equiv`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.nonempty_splitK0Equiv`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.nonempty_exactK0Equiv`: projective `K₀` invariance.
- `TauCeti.not_isDerivedMoritaEquivalent_of_nontrivial_center_idempotent`, `TauCeti.not_isDerivedMoritaEquivalent_prod`: central-idempotent connectedness invariance.
- `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.nonempty_algEquiv_of_divisionRing`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.toAlgEquivOfDivisionRing`, `TauCeti.isDerivedMoritaEquivalent_iff_nonempty_algEquiv_of_divisionRing`, `TauCeti.isDerivedMoritaEquivalent_iff_isMoritaEquivalent_of_divisionRing`, `TauCeti.tfae_divisionRing_derivedMorita`: unconditional division-ring derived Morita rigidity.
- `TauCeti.not_isDerivedMoritaEquivalent_int_prod_int`, `TauCeti.isDerivedMoritaEquivalent_matrix_two_real`, `TauCeti.not_isDerivedMoritaEquivalent_real_complex`, `TauCeti.not_isDerivedMoritaEquivalent_real_quaternion`: concrete separation witnesses.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [König & Zimmermann 1998](https://doi.org/10.1007/bfb0096366), *Derived Equivalences for Group Rings*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*


### Equivalence Relation, `Perf` Comparison, Classical Morita Lift, and Converse Realization

`PaperLib.RingTheory.DerivedMorita.TiltingComplex.Morita` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/TiltingComplex/Morita.lean) · 24 public theorems · 19 definitions · 729 lines

We establish that `R`-linear derived Morita equivalence is an equivalence relation across arbitrary universes, prove its equivalence with `R`-linear triangulated equivalences `Perf(A) ≌ Perf(B)`, transport tilting complexes and endomorphism algebras along derived equivalences, prove `R`-linearity of derived and projective-restriction functors over arbitrary semirings `R`, lift classical Morita equivalences (including matrix Morita equivalences `A ≃_{der, R} M_n(A)`) to derived Morita equivalences, and construct the converse Rickard–Keller tilting realizations `ofTiltingRealization` and `ofPerfectTiltingRealization`.

**Main declarations**

- `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.refl`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.symm`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.trans`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.refl`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.symm`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.trans`: equivalence-relation structure across arbitrary universes.
- `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.toPerfectEquivalence`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.ofPerfectEquivalence`, `TauCeti.isDerivedMoritaEquivalent_iff_exists_perfect_equiv`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.tiltingObj`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.isTilting_tiltingObj`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.endOpAlgEquiv`, `TauCeti.isTilting_perfectEquivalence_obj_regular`, `TauCeti.perfectEquivalenceEndOpAlgEquiv`: `Perf` comparison and tilting complex transport.
- `CategoryTheory.Functor.instLinearMapDerivedCategoryOfSemiring`, `CategoryTheory.Functor.instLinearMapBoundedDerivedCategoryOfSemiring`, `CategoryTheory.Equivalence.instLinearFiniteProjectiveModulesEquivalenceFunctor`, `CategoryTheory.Equivalence.instLinearMapDerivedCategoryFunctorOfSemiring`, `CategoryTheory.Equivalence.instLinearMapBoundedDerivedCategoryFunctorOfSemiring`: semiring-linear derived and projective restriction instances.
- `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.ofMoritaEquivalence`, `IsMoritaEquivalent.isDerivedMoritaEquivalent`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.ofAlgEquiv`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.of_algEquiv`, `TauCeti.moritaEquivalenceMatrixOfCommSemiring`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.matrix`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.matrix`, `PaperLib.RingTheory.Morita.TiltingRealization.equivBoundedProjectiveOfAlgEquiv`, `PaperLib.RingTheory.Morita.TiltingRealization.equivPerfectOfAlgEquiv`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.ofTiltingRealization`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.of_tiltingRealization`, `PaperLib.RingTheory.Morita.DerivedMoritaEquivalence.ofPerfectTiltingRealization`, `PaperLib.RingTheory.Morita.IsDerivedMoritaEquivalent.of_perfectTiltingRealization`: classical Morita/matrix lifts and converse tilting realizations.

**Sources**: [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [König & Zimmermann 1998](https://doi.org/10.1007/bfb0096366), *Derived Equivalences for Group Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Rickard 1989](https://doi.org/10.1112/jlms/s2-39.3.436), *Morita Theory for Derived Categories*


### Tilting DG Endomorphism Model and Derived Tensor Equivalences

`PaperLib.RingTheory.DerivedMorita.TiltingDGModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/TiltingDGModel.lean) · 16 public theorems · 20 definitions · 1,212 lines

Given a commutative base ring `R₀ : Type u`, `R₀`-algebras `A, B : Type u`, a tilting complex `T ∈ K^b(proj-B)`, and `φ₀ : A ≃ₐ[R₀] (End T)ᵐᵒᵖ`, this module builds Keller's nonpositive truncated DG endomorphism algebra `Γ := τ_{≤ 0} DGEnd_{R₀}(P)` (`tiltingDGEnd`), the degree-`0` algebra map `tiltingDGEndToEndAlgHom : Γ →ₐ[R₀] End T` inducing `H⁰(Γ) ≃ₗ[R₀] End T`, the DG bimodules `tiltingBimoduleP` and `tiltingBimoduleA`, and their free-generator comparison lemmas.

**Public declarations** (extracted from source; the module docstring lists none)

`tiltingRepComplex`, `tiltingRepHomotopyIso`, `tiltingRepDerivedIso`, `dgEnd_proj_eq_lof`, `cohomologyGrading_dgEnd_eq_bot_of_ne_zero`, `tiltingDGEnd`, `tiltingDGEndDiff`, `tiltingDGEnd_isDGAlgebra`, `cohomologyGrading_tiltingDGEnd_eq_bot_of_ne_zero`, `tiltingDGEnd_coeff_eq_zero_of_pos`, `tiltingDGEnd_coeff_zero_mem_dgCycles`, `tiltingDGEndDegreeZeroHom`, `tiltingDGEndToCochainEndAlgHom`, `tiltingDGEndToEndAlgHom`, `boundedProjectiveToDerived_map_tiltingDGEndToEndAlgHom`, `tiltingDGEndToEndAlgHom_eq_zero_of_mem_grading_ne`, `tiltingDGEndToEndAlgHom_diff`, `linearEquivOfSurjectiveEqKer`, `freeObjCohomologyZeroEquivOfLinearMap`, `tiltingDGEndCohomologyZeroEquivEnd`, `tiltingDGEndCohomologyZeroEquivEnd_mk`, `dgEndActLinearMap`, `dgEndActLinearMap_lof_of`, `dgEndLeftModule`, `mkDGBimodule`, `tiltingBimoduleP`, `tiltingDGEndToOpAlgHom`, `tiltingBimoduleA`, `derivedTensorBimodulePFreeIso`, `derivedTensorBimoduleAFreeIso`, `derivedTensorFunctor_map_freeEnd_conj`, `freeKProjectiveEndEquivEnd`, `freeObj_cyclesDeg_zero_mem_grading`, `freeKProjective_hom_eq_closedHomFromFree`, `freeKProjectiveEndEquivEnd_closedHomFromFree`, `toCochainVal_toCochainObjOfCochainObjIso_inv`

**Sources**: [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Keller 2007](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Toën 2006](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*


### Totalization of Twisted Complexes over Cochain Complexes

`PaperLib.RingTheory.DerivedMorita.TwistedTotalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/TwistedTotalization.lean) · 43 public theorems · 17 definitions · 1,107 lines

For an `R`-linear preadditive category `V` with finite biproducts, we construct the totalization DG functor

**Main declarations**

- `TauCeti.dgAdditiveClosureToCochainComplex`: DG functor evaluating formal finite direct sums of cochain complexes as degreewise biproducts.
- `TauCeti.dgTwistedToCochainComplex`: DG functor perturbing the differential of a cochain complex by a Maurer–Cartan degree-one cochain.
- `TauCeti.dgTwistedComplexToCochainComplex`: totalization DG functor from twisted complexes of cochain complexes to cochain complexes.
- `TauCeti.dgHomotopyToHomotopyCategory`: explicit quasi-inverse `H⁰(Ch(V)) ⥤ K(V)` to `TauCeti.homotopyCategoryToDGHomotopyCategory`.
- `TauCeti.totHomotopyFunctor`: fully faithful `R`-linear totalization functor on homotopy categories.

**Sources**: [Gelfand & Manin 2003](https://doi.org/10.1007/978-3-662-12492-5), *Methods of Homological Algebra*; [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Bondal & Kapranov 1991](https://doi.org/10.1070/sm1991v070n01abeh001253), *Enhanced Triangulated Categories*; [Keller 2007](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### Triangulated Totalization of Twisted Complexes into Bounded Homotopy Categories

`PaperLib.RingTheory.DerivedMorita.TwistedTriangulated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/TwistedTriangulated.lean) · 18 public theorems · 10 definitions · 1,209 lines

This module equips `TauCeti.totHomotopyFunctor` with its `ℤ`-shift compatibility (`CommShift ℤ`) and proves that it is a triangulated functor (`IsTriangulated`), by constructing:

1. the canonical shift isomorphism `totShiftIso : totObj (P⟦n⟧) ≅ (totObj P)⟦n⟧`, compatible with the DG shift comparisons `fromShift`, `toShift`, and `shiftAddHom`;
2. the canonical cone isomorphism `totConeIso : totObj (cone u) ≅ mappingCone (totMap u)` via Mathlib's universal mapping cone morphisms `mappingCone.lift` and `mappingCone.desc`, yielding the triangle isomorphism `totConeTriangleIso`;
3. the bounded totalization functor `totBoundedFunctor` sending `H⁰(pretr(C))` into `Kᵇ(V)` for any DG functor `F : C ⟶ Ch(V)` landing in bounded cochain complexes, preserving `R`-linear, `CommShift ℤ`, triangulated, and (when `F` is quasi-fully faithful) fully faithful structure.

**Main declarations**

- `TauCeti.totShiftIso`: canonical degreewise shift isomorphism `totObj (P⟦n⟧) ≅ (totObj P)⟦n⟧`.
- `TauCeti.instCommShiftTotHomotopyFunctor`: `ℤ`-shift compatibility of `totHomotopyFunctor`.
- `TauCeti.totConeIso` and `TauCeti.totConeTriangleIso`: canonical cone and distinguished triangle isomorphisms identifying totalized DG cones with mapping cones in `K(V)`.
- `TauCeti.instIsTriangulatedTotHomotopyFunctor`: triangulated functor structure on `totHomotopyFunctor`.
- `TauCeti.totBoundedFunctor`: bounded `R`-linear triangulated totalization functor `H⁰(pretr(C)) ⥤ Kᵇ(V)` together with its full-faithfulness criteria for quasi-fully faithful DG functors.

**Sources**: [Gelfand & Manin 2003](https://doi.org/10.1007/978-3-662-12492-5), *Methods of Homological Algebra*; [Yekutieli 2019](https://doi.org/10.1017/9781108292825), *Derived Categories*; [Bondal & Kapranov 1991](https://doi.org/10.1070/sm1991v070n01abeh001253), *Enhanced Triangulated Categories*; [Keller 2007](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### APR Two-Term Tilting Complex and Strictly Silting Separation over $T_2(K)$

`PaperLib.RingTheory.DerivedMorita.UpperTriangularAPR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/UpperTriangularAPR.lean) · 19 public theorems · 15 definitions · 1,152 lines

Over every field $K$, the bounded homotopy category $K^b(\mathrm{proj}\text{-}T_2(K))$ of finitely generated projective left modules over the upper-triangular $2 \times 2$ matrix algebra $T_2(K)$ exhibits both genuine two-term Auslander--Platzeck--Reiten (APR) tilting and the strict separation between tilting and silting objects:

1. **Auslander--Platzeck--Reiten two-term tilting complex $T_{\mathrm{APR}} = P_2[0] \oplus C(u)$**: lifting `HomotopyCategory.twoTerm (upperTriangularProjIncl K)` into $K^b(\mathrm{proj}\text{-}T_2(K))$ as `TauCeti.aprConeComplex K`, the biproduct `TauCeti.aprTiltingComplex K` is a tilting object (`TauCeti.isTilting_aprTiltingComplex`) whose cone summand has non-projective zeroth cohomology $P_2 / u(P_1)$ (`TauCeti.not_projective_quotient_upperTriangularProjIncl`), is not isomorphic to any single-degree complex $Q[0]$ (`TauCeti.isEmpty_aprTiltingComplex_iso_single`), and has opposite endomorphism $K$-algebra isomorphic to $T_2(K)$ (`TauCeti.aprTiltingEndOpAlgEquiv`).
2. **Strictly silting complex $S = P_1[-1] \oplus P_2[0]$**: `TauCeti.strictlySiltingComplex K` is a silting object in $K^b(\mathrm{proj}\text{-}T_2(K))$ (`TauCeti.isSilting_strictlySiltingComplex`) whose opposite endomorphism $K$-algebra is isomorphic to $K \times K$ (`TauCeti.strictlySiltingEndOpAlgEquiv`), whereas its degree-$(-1)$ shifted morphism space $\mathrm{Hom}(S, S[-1])$ is canonically $1$-dimensional over $K$ (`TauCeti.strictlySiltingHomShiftNegOneLinearEquiv`), so $S$ is neither pretilting nor tilting (`TauCeti.not_isPretilting_strictlySiltingComplex`, `TauCeti.not_isTilting_strictlySiltingComplex`).

**Main declarations**

- `TauCeti.aprConeComplex`, `TauCeti.aprTiltingComplex`, `TauCeti.isPretilting_aprTiltingComplex`, `TauCeti.isTilting_aprTiltingComplex`, `TauCeti.not_projective_quotient_upperTriangularProjIncl`, `TauCeti.isEmpty_aprTiltingComplex_iso_single`, `TauCeti.aprTiltingEndOpAlgEquiv`: two-term APR cone and tilting complexes, tilting proof, non-projectivity of $P_2 / u(P_1)$, non-single-degree witness, and opposite endomorphism $K$-algebra equivalence $T_2(K) \simeq_{\mathrm{Alg}/K} \mathrm{End}(T_{\mathrm{APR}})^{\mathrm{op}}$.
- `TauCeti.not_isDerivedMoritaEquivalent_upperTriangularTwo_prod`: over any field $K$, $T_2(K)$ and $K \times K$ are not derived Morita equivalent over $K$ despite having isomorphic projective Grothendieck groups $\mathbb{Z}^2$.
- `TauCeti.strictlySiltingComplex`, `TauCeti.isPresilting_strictlySiltingComplex`, `TauCeti.isSilting_strictlySiltingComplex`, `TauCeti.strictlySiltingHomShiftNegOneLinearEquiv`, `TauCeti.instNontrivialHomStrictlySiltingShiftNegOne`, `TauCeti.not_isPretilting_strictlySiltingComplex`, `TauCeti.not_isTilting_strictlySiltingComplex`, `TauCeti.strictlySiltingEndOpAlgEquiv`: strictly silting complex, silting proof, one-dimensional negative-shift morphism space, failure of pretilting and tilting, and opposite endomorphism $K$-algebra equivalence $K \times K \simeq_{\mathrm{Alg}/K} \mathrm{End}(S)^{\mathrm{op}}$.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Zimmermann 2014](https://doi.org/10.1007/978-3-319-07968-4), *Representation Theory: A Homological Algebra Point of View*; [Auslander, Platzeck & Reiten 1979](https://doi.org/10.1090/s0002-9947-1979-0530043-2), *Coxeter Functors Without Diagrams*; [Aihara & Iyama 2012](https://doi.org/10.1112/jlms/jdr055), *Silting mutation in triangulated categories*


### Upper-Triangular $2 \times 2$ Matrix Algebra, Center, and Idempotent Projectives

`PaperLib.RingTheory.DerivedMorita.UpperTriangularProjective.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/UpperTriangularProjective/Defs.lean) · 27 public theorems · 10 definitions · 449 lines

Over a commutative semiring or ring $K$, the upper-triangular $2 \times 2$ matrix $K$-algebra $T_2(K) \subseteq M_2(K)$ provides the foundational algebraic model for Rickard--Keller derived Morita separation:

1. **Matrix units and center**: `TauCeti.upperTriangularTwoSubalgebra K` cuts out upper-triangular $2 \times 2$ matrices (`M 1 0 = 0`) with carrier `TauCeti.UpperTriangularTwo K`, primitive orthogonal idempotents `TauCeti.upperTriangularIdemOne K` ($e_1$) and `TauCeti.upperTriangularIdemTwo K` ($e_2$), and strictly upper-triangular unit `TauCeti.upperTriangularUnitOneTwo K` ($e_{12}$). Its center is canonically $K$-algebra isomorphic to $K$ (`TauCeti.upperTriangularTwoCenterAlgEquiv`) and over any integral domain has only trivial idempotents (`TauCeti.isIdempotentElem_center_upperTriangularTwo_iff`), in contrast to the nontrivial central idempotent `TauCeti.prodFstCenterElem A₁ A₂` in $Z(A_1 \times A_2)$.
2. **Idempotent projective summands**: for any ring $A$ and orthogonal idempotents $e_1 + e_2 = 1$, `TauCeti.rightIdemSubmodule e₁` cuts out the finitely generated projective left ideal $A e_1$, decomposes the regular object `TauCeti.finiteProjectiveRegularObj A` into a biproduct (`TauCeti.rightIdemRegularIsoBiprod`), satisfies `TauCeti.rightIdem_hom_eq_zero` when $e_1 A e_2 = \{0\}$, and identifies $\mathrm{End}_A(A e) \simeq_{\mathrm{Alg}/K} K$ whenever the corner subalgebra $e A e$ is $1$-dimensional (`TauCeti.rightIdemEndAlgEquiv`).

**Main declarations**

- `Subring.instAlgebraCenter`, `TauCeti.upperTriangularTwoSubalgebra`, `TauCeti.UpperTriangularTwo`, `TauCeti.upperTriangularIdemOne`, `TauCeti.upperTriangularIdemTwo`, `TauCeti.upperTriangularUnitOneTwo`, `TauCeti.upperTriangularTwoCenterAlgEquiv`, `TauCeti.isIdempotentElem_center_upperTriangularTwo_iff`, `TauCeti.prodFstCenterElem_ne_zero`, `TauCeti.prodFstCenterElem_ne_one`: $T_2(K)$, matrix units, center $K$-algebra equivalence, and central connectedness vs. $A_1 \times A_2$.
- `TauCeti.rightIdemSubmodule`, `TauCeti.rightIdemPairDecomp`, `TauCeti.finiteProjective_rightIdemSubmodule`, `TauCeti.rightIdemRegularIsoBiprod`, `TauCeti.rightIdem_hom_eq_zero`, `TauCeti.rightIdemEndAlgEquiv`: right-multiplication idempotent left ideals, biproduct decompositions, morphism vanishing, and $1$-dimensional corner endomorphism equivalences.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Lam 1991](https://doi.org/10.1007/978-1-4684-0406-7), *A First Course in Noncommutative Rings*


### Projective Grothendieck Group Isomorphisms for $T_2(K)$ and $K \times K$

`PaperLib.RingTheory.DerivedMorita.UpperTriangularProjective.GrothendieckGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/UpperTriangularProjective/GrothendieckGroup.lean) · 20 public theorems · 13 definitions · 516 lines

Over any field $K$, Krull--Schmidt uniqueness in $\mathrm{proj}\text{-}T_2(K)$ and $\mathrm{proj}\text{-}(K \times K)$ identifies both split projective Grothendieck groups with $\mathbb{Z} \times \mathbb{Z}$ (`TauCeti.splitK0FiniteProjectiveUpperTriangularEquiv`, `TauCeti.splitK0FiniteProjectiveProdFieldEquiv`), hence with one another in both the split and exact Grothendieck group frameworks (`TauCeti.splitK0FiniteProjectiveUpperTriangularEquivProdField`, `TauCeti.exactK0FiniteProjectiveUpperTriangularEquivProdField`). Combined with the rational central idempotent contrast `TauCeti.exists_nontrivial_center_idempotent_prod_rat`, this furnishes the $K_0$-theoretic and central-connectedness components of the canonical derived Morita separating example.

**Main declarations**

- `TauCeti.additiveClosure_finiteProjectiveRegularObj`: every finitely generated projective $A$-module lies in the additive closure of `TauCeti.finiteProjectiveRegularObj A`.
- `TauCeti.upperTriangularSplitK0Invariant`, `TauCeti.splitK0FiniteProjectiveUpperTriangularEquiv`: $K_0(\mathrm{proj}\text{-}T_2(K)) \simeq_+ \mathbb{Z} \times \mathbb{Z}$.
- `TauCeti.prodFieldProjOne`, `TauCeti.prodFieldProjTwo`, `TauCeti.prodFieldSplitK0Invariant`, `TauCeti.splitK0FiniteProjectiveProdFieldEquiv`: $K_0(\mathrm{proj}\text{-}(K \times K)) \simeq_+ \mathbb{Z} \times \mathbb{Z}$.
- `TauCeti.splitK0FiniteProjectiveUpperTriangularEquivProdField`, `TauCeti.exactK0FiniteProjectiveUpperTriangularEquivProdField`, `TauCeti.exists_nontrivial_center_idempotent_prod_rat`: combined split/exact projective Grothendieck group isomorphisms and rational central-idempotent witness.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Indecomposable Projectives $P_1, P_2$ and Morphism Spaces over $T_2(K)$

`PaperLib.RingTheory.DerivedMorita.UpperTriangularProjective.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DerivedMorita/UpperTriangularProjective/Projective.lean) · 29 public theorems · 13 definitions · 474 lines

Over any field $K$, the left ideals $P_1 = T_2(K) e_1$ (`TauCeti.upperTriangularProjOne K`, $\dim_K P_1 = 1$) and $P_2 = T_2(K) e_2$ (`TauCeti.upperTriangularProjTwo K`, $\dim_K P_2 = 2$) decompose the regular module $T_2(K) \cong P_1 \oplus P_2$ in $\mathrm{proj}\text{-}T_2(K)$ (`TauCeti.upperTriangularRegularIsoBiprod`), have $1$-dimensional endomorphism $K$-algebras isomorphic to $K$ (`IsLocalRing`), satisfy $\mathrm{Hom}_{T_2(K)}(P_2, P_1) = \{0\}$ (`TauCeti.hom_upperTriangularProjTwo_projOne_eq_zero`), and admit a $1$-dimensional morphism space $\mathrm{Hom}_{T_2(K)}(P_1, P_2) = K \cdot u$ (`TauCeti.upperTriangularHomOneTwoLinearEquiv`) generated by right multiplication by $e_{12}$ (`TauCeti.upperTriangularProjIncl`), which is a left minimal `TauCeti.additiveClosure`-approximation of $P_1$ by $P_2$ (`TauCeti.isLeftMinimalApproximation_upperTriangularProjIncl`).

**Main declarations**

- `TauCeti.upperTriangularProjOneSubmodule`, `TauCeti.upperTriangularProjTwoSubmodule`, `TauCeti.upperTriangularProjOneLinearEquiv`, `TauCeti.upperTriangularProjTwoLinearEquiv`, `TauCeti.upperTriangularProjOne`, `TauCeti.upperTriangularProjTwo`, `TauCeti.upperTriangularRegularIsoBiprod`: indecomposable projectives $P_1, P_2$ and direct-sum decomposition $T_2(K) \cong P_1 \oplus P_2$.
- `TauCeti.finrank_upperTriangularProjOne`, `TauCeti.finrank_upperTriangularProjTwo`, `TauCeti.upperTriangularProjInclLinearMap`, `TauCeti.upperTriangularProjIncl`, `TauCeti.upperTriangularProjOneEndAlgEquiv`, `TauCeti.upperTriangularProjTwoEndAlgEquiv`, `TauCeti.upperTriangularHomOneTwoLinearEquiv`, `TauCeti.hom_upperTriangularProjTwo_projOne_eq_zero`, `TauCeti.isLeftMinimalApproximation_upperTriangularProjIncl`: dimensions, endomorphism and morphism spaces, non-membership in `additiveClosure P_2`, and left minimal approximation property.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Happel 1988](https://openalex.org/W6997065410), *Triangulated Categories in the Representation Theory of Finite Dimensional Algebras*; [Auslander, Platzeck & Reiten 1979](https://doi.org/10.1090/s0002-9947-1979-0530043-2), *Coxeter Functors Without Diagrams*


