# Sites

Area `PaperLib.CategoryTheory.Sites` of DeepMind's PaperLib: 24 modules, 928 public theorems, 324 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BeilinsonComparison` | 19 | Beilinson's Lemma, the Comparison Lemma, and Dense Preorder Sheaf Equivalences |
| `CdStructure` | 35 | Completely Decomposable Structures, Grothendieck Topologies, and Density Filtrations |
| `ColimCoequalizer` | 56 | Sieve Colimits as Coequalizers and Universal Coproduct Bases |
| `CoveringFlat/Basic` | 37 | Covering-Flat Functors and Morphisms of Sites: Core Theory |
| `CoveringFlat/Examples` | 15 | Covering-Flat Functors and Morphisms of Sites: Separation Witnesses |
| `DenseAtomic` | 62 | Consistent Topologies, Double-Negation Density, Booleanity, and Atomic Ore Sites |
| `EpimorphicSite` | 14 | Jointly Epimorphic Sieves and the Mac Lane--Moerdijk Epimorphic Site |
| `GeometricMorphism` | 42 | Geometric Morphisms, Geometric Transformations, and Site Functors |
| `Giraud` | 7 | Giraud's Theorem and the Canonical Topology of a Grothendieck Topos |
| `GiraudAxioms` | 9 | Giraud's Axioms, Stably Exact Forks, and Sheaf Necessity |
| `HeytingSieve/Basic` | 49 | Bi-Heyting Sieves, Subfunctors, and Pullback Frame Homomorphisms |
| `HeytingSieve/LawvereTierney` | 66 | Universal Closure Operators, Closed Sieves, and Lawvere–Tierney Triality |
| `LocalPoint` | 35 | Points of Sites, Covering-Flat Pullback, and Focal Local Sites |
| `LocallyConstant` | 15 | Locally Constant Objects Over a Site or Topos |
| `OrbitSite/Basic` | 70 | Cofinal Open Subgroups, the Orbit Site, and Atomic Sheaf Characterization |
| `OrbitSite/DiscreteModule` | 61 | Discrete Skew-Group Modules and Artin's Equivalence on the Orbit Site |
| `OrbitSite/DiscreteRing` | 53 | Discrete Group Actions, Commutative $G$-Rings, and Structure Sheaves on the Orbit Site |
| `RigidTopology/Basic` | 23 | Johnstone's Essential Presheaf Characterization of Rigid Grothendieck Topologies |
| `RigidTopology/Irreducible` | 53 | Irreducible Objects, Rigid Grothendieck Topologies, Comparison, and Karoubi Morita Equivalence |
| `RigidTopology/Subtopos` | 79 | Geometric Embeddings, Subtoposes, and the Grothendieck–Tierney Bijection |
| `RingedSite` | 26 | Very Concrete Categories and Ringed Sites |
| `SubsheafLattice/Basic` | 64 | Subpresheaf Nuclei, Frames of Subsheaves, and Categorical Subobjects |
| `SubsheafLattice/OpenClosed` | 23 | Open and Closed Complementary Grothendieck Topologies of a Subterminal Presheaf |
| `SupTopology` | 15 | Supremum Grothendieck Topologies on Frames and Dense-to-Sup Sheaf Equivalence |

### Beilinson's Lemma, the Comparison Lemma, and Dense Preorder Sheaf Equivalences

`PaperLib.CategoryTheory.Sites.BeilinsonComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/BeilinsonComparison.lean) · 19 public theorems · 13 definitions · 717 lines

This module formalizes Beilinson's site-theoretic comparison criterion (Beilinson 2012, §2.1, Proposition 1), derives Grothendieck's Comparison Lemma as a direct corollary, and applies Beilinson's criterion to dense morphisms between forcing preorders. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Functor.HasBeilinsonProperty`: Beilinson's finite-cospan covering-refinement property for `F : C ⥤ D` into a site `(D, K)`.
- `CategoryTheory.Functor.sheafInducedTopologyEquivOfHasBeilinsonProperty`, `CategoryTheory.Functor.sheafEquivInducedTopologyOfHasBeilinsonProperty`, `CategoryTheory.Functor.sheafEquivInducedTopologyOfHasBeilinsonPropertyTypes`: Beilinson's sheaf equivalences between `Sheaf (F.inducedTopology K) A` and `Sheaf K A` (and `Type w`).
- `CategoryTheory.Functor.sheafComparisonEquiv`: Grothendieck's Comparison Lemma sheaf equivalence via Beilinson's property.
- `Monotone.sheafDenseEquivOfDenseMorphism`, `Monotone.sheafDenseEquivOfDenseMorphismTypes`: sheaf equivalence along a dense compatibility-reflecting monotone map of preorders.

**Main results**

- `CategoryTheory.Functor.hasBeilinsonProperty_def`, `CategoryTheory.Functor.hasBeilinsonProperty_iff`, `CategoryTheory.Functor.HasBeilinsonProperty.of_arrows`: definitional characterizations and universe-polymorphic constructor for `HasBeilinsonProperty`.
- `CategoryTheory.Functor.HasBeilinsonProperty.isCoverDense`, `CategoryTheory.Functor.HasBeilinsonProperty.isLocallyFull`, `CategoryTheory.Functor.mem_inducedTopology_iff_of_hasBeilinsonProperty`: Beilinson's Lemma for cover-density, local fullness, and induced topologies.
- `CategoryTheory.Functor.hasBeilinsonProperty_of_full_of_isCoverDense`, `CategoryTheory.Functor.comparison_mem_inducedTopology_iff`: Comparison Lemma via `HasBeilinsonProperty`.
- `Monotone.hasBeilinsonProperty_dense`, `Monotone.inducedTopology_dense_eq_dense`, `Monotone.isDenseSubsite_dense`: dense-site comparison for forcing preorders.
- `CategoryTheory.Functor.hasBeilinsonProperty_id`, `CategoryTheory.GrothendieckTopology.not_equiv_sheaf_without_coverDense_finTwo`: positive identity witness and `[Nontrivial]` sharpness witness on `Fin 2` showing cover-density cannot be omitted.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*


### Completely Decomposable Structures, Grothendieck Topologies, and Density Filtrations

`PaperLib.CategoryTheory.Sites.CdStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/CdStructure.lean) · 35 public theorems · 16 definitions · 588 lines

Following Voevodsky, this module develops completely decomposable structures (`CdStructure`) on an arbitrary category `C`, their distinguished squares (`CdSquare`) up to square isomorphism (`CdSquare.IsIsoEquiv`), the complete lattice of cd-structures, the associated Grothendieck topology `CdStructure.topology` generated by initial-object empty sieves and two-arrow square coverings, additivity `(P₁ ⊔ P₂).topology = P₁.topology ⊔ P₂.topology`, inductively generated simple coverings (`CdStructure.SimpleCovers`), completeness (`CdStructure.IsComplete`), cartesianness (`CdStructure.IsCartesian`), and decreasing morphism density structures (`DensityStructure`) with local finite-dimensionality (`DensityStructure.IsLocallyFiniteDim`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.CdSquare`, `CategoryTheory.CdSquare.IsCartesian`, `CategoryTheory.CdSquare.coveringPresieve`, `CategoryTheory.CdSquare.IsIsoEquiv`: commutative squares over an object, cartesianness, two-morphism covering presieves, and square isomorphism equivalence.
- `CategoryTheory.CdStructure`, `CategoryTheory.CdStructure.ofSquares`, `CategoryTheory.CdStructure.precoverage`, `CategoryTheory.CdStructure.topology`: cd-structures closed under square isomorphism, generated cd-structures, generating precoverages, and associated Grothendieck topologies.
- `CategoryTheory.CdStructure.compPresieve`, `CategoryTheory.CdStructure.SimpleCovers`, `CategoryTheory.CdStructure.IsComplete`, `CategoryTheory.CdStructure.IsCartesian`: composed presieves, inductively generated simple coverings, completeness, and cartesianness of cd-structures.
- `CategoryTheory.DensityStructure`, `CategoryTheory.DensityStructure.IsLocallyFiniteDim`, `CategoryTheory.DensityStructure.trivial`, `CategoryTheory.DensityStructure.indiscrete`: decreasing morphism density filtrations, local finite-dimensionality, and canonical examples.

**Main results**

- `CategoryTheory.Precoverage.toGrothendieck_sup`: join additivity `(J₁ ⊔ J₂).toGrothendieck = J₁.toGrothendieck ⊔ J₂.toGrothendieck` for precoverages.
- `CategoryTheory.CdSquare.IsIsoEquiv.refl`, `CategoryTheory.CdSquare.IsIsoEquiv.symm`, `CategoryTheory.CdSquare.IsIsoEquiv.trans`, `CategoryTheory.CdSquare.IsIsoEquiv.generate_coveringPresieve_eq`: equivalence relation and generated-sieve invariance for isomorphic squares.
- `CategoryTheory.CdStructure.instCompleteLattice`, `CategoryTheory.CdStructure.topology_mono`, `CategoryTheory.CdStructure.topology_sup`: complete lattice structure on cd-structures and monotonicity and join additivity `(P₁ ⊔ P₂).topology = P₁.topology ⊔ P₂.topology`.
- `CategoryTheory.CdStructure.SimpleCovers.generate_mem_topology`, `CategoryTheory.CdStructure.IsComplete.mem_topology_iff`, `CategoryTheory.CdStructure.isComplete_bot`, `CategoryTheory.CdStructure.isCartesian_bot`, `CategoryTheory.CdStructure.IsCartesian.sup`: covering property of simple coverings, characterization of covering sieves for complete cd-structures, completeness of `⊥` under strict initial objects, and cartesianness of `⊥` and joins.
- `CategoryTheory.DensityStructure.antitone`, `CategoryTheory.DensityStructure.isLocallyFiniteDim_trivial`, `CategoryTheory.DensityStructure.not_isLocallyFiniteDim_indiscrete_walkingParallelPair`: antitonicity of density filtrations and sharpness of local finite-dimensionality.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Voevodsky 2010](https://doi.org/10.1016/j.jpaa.2009.11.004), *Homotopy theory of simplicial sheaves in completely decomposable topologies*; [Voevodsky 2010](https://doi.org/10.1016/j.jpaa.2009.11.005), *Unstable motivic homotopy categories in Nisnevich and cdh-topologies*


### Sieve Colimits as Coequalizers and Universal Coproduct Bases

`PaperLib.CategoryTheory.Sites.ColimCoequalizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/ColimCoequalizer.lean) · 56 public theorems · 23 definitions · 1,454 lines

This module characterizes colimit sieves (`Sieve.EffectiveEpimorphic`) and their isomorphism invariance, identifies the diagram colimit of `Sieve.ofArrows A f` (and singleton sieves) with the coequalizer of pairwise fiber products over coproducts, introduces universal (pullback-stable) coproducts (`HasUniversalCoproductsOfShape`, `HasUniversalCoproducts`), proves pullback distributivity over universal coproducts, constructs the universal effective epimorphic coproduct pretopology generating `Sheaf.canonicalTopology C`, and records positive (`Type u`) and negative (`ModuleCat ℤ`) witnesses.

**Main declarations**

- Colimit sieves & isomorphism invariance: `Sieve.effectiveEpimorphic_iff_isIso_colimitDesc`, `Sieve.effectiveEpimorphic_iff_isIso_colimitDesc'`, `Sieve.effectiveEpimorphic_pullback_iff_of_isIso`, `Sieve.effectiveEpimorphic_iff_forall_pullback_of_isIso`.
- Sieve colimits as coequalizers: `Limits.sievePairLeft`, `Limits.sievePairRight`, `Limits.coconeToCofork`, `Limits.coforkToCocone`, `Limits.isColimitEquivCoconeToCofork`, `Limits.isColimitEquivCoforkToCocone`, `Limits.isColimitSieveArrowsEquivCofork`, `Limits.hasColimit_sieveArrows_iff_hasCoequalizer`, `Limits.sieveArrowsColimitIsoCoequalizer`, `Limits.isColimitSieveSingletonEquivCofork`, `Limits.sieveSingletonColimitIsoCoequalizer`.
- Universal coproducts & pullback distributivity: `Limits.HasUniversalCoproductsOfShape`, `Limits.HasUniversalCoproducts`, `Limits.hasUniversalCoproductsOfShape_iff_forall_isIso_sigmaDesc`, `Limits.hasUniversalCoproductsOfShape_of_finitaryPreExtensive`, `Limits.isIso_sigmaDesc_pullbackMap`, `Limits.sigmaPullbackIsoPullbackDesc`, `Limits.isIso_sigmaDesc_pullbackMap_prod`, `Limits.sigmaPullbackIsoPullbackSigma`.
- Canonical coproduct basis: `Sieve.ofArrows_effectiveEpimorphic_iff_sigmaDesc`, `effectiveEpi_sigmaDesc_iff_effectiveEpiFamily`, `Sieve.ofArrows_universallyEffectiveEpimorphic_iff_sigmaDesc`, `universalEffectiveEpi_sigmaDesc_iff_universalEffectiveEpiFamily`, `Sheaf.ofArrows_mem_canonicalTopology_iff_universalEffectiveEpi_sigmaDesc`, `Sheaf.mem_canonicalTopology_iff_exists_ofArrows_sigmaDesc`, `Pretopology.universalEffectiveEpiCoproduct`, `Pretopology.universalEffectiveEpiCoproduct_toGrothendieck_eq_canonicalTopology`.
- Witnesses: `Types.instHasUniversalCoproductsOfShape`, `Types.instHasUniversalCoproducts`, `exists_nontrivial_universalEffectiveEpiCoproduct`, `exists_moduleCat_int_pullback_coprod_not_iso`, `not_hasUniversalCoproductsOfShape_moduleCat_int_bool`, `not_hasUniversalCoproducts_moduleCat_int`, `not_finitaryPreExtensive_moduleCat_int`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Carboni, Lack & Walters 1993](https://doi.org/10.1016/0022-4049(93)90035-r), *Introduction to extensive and distributive categories*


### Covering-Flat Functors and Morphisms of Sites: Core Theory

`PaperLib.CategoryTheory.Sites.CoveringFlat.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/CoveringFlat/Basic.lean) · 37 public theorems · 10 definitions · 753 lines

This module develops Karoubi--Grothendieck covering-flat functors and morphisms of sites directly on Mathlib's `Sieve`, `GrothendieckTopology`, `StructuredArrow`, `RepresentablyFlat`, `CoverPreserving`, `CompatiblePreserving`, and `Functor.IsContinuous` infrastructure, using only standard Lean axioms.

**Main definitions**

- `CategoryTheory.Functor.nonemptyStructuredSieve`, `CategoryTheory.Functor.coneObjsStructuredSieve`, `CategoryTheory.Functor.coneMapsStructuredSieve`, `CategoryTheory.Functor.coneStructuredSieve`: the four local cofiltering sieves on `X : D` associated to a functor `G : C ⥤ D` (nonemptiness, common refinements, equalizing refinements, and local cones over an arbitrary diagram `D₀ : I ⥤ StructuredArrow X G`).
- `CategoryTheory.Cone.structuredArrowMapComp`, `CategoryTheory.Cone.structuredArrowMapCompInv`: canonical base-change cone reindexing between `(D₀ ⋙ StructuredArrow.map f) ⋙ StructuredArrow.map p` and `D₀ ⋙ StructuredArrow.map (p ≫ f)`.
- `CategoryTheory.Functor.IsCoveringFlat`: typeclass stating that `G : C ⥤ D` is covering-flat for a Grothendieck topology `K` on `D`.
- `CategoryTheory.Functor.IsSiteMorphism`: typeclass extending `G.IsContinuous J K` and `G.IsCoveringFlat K` for morphisms of sites `(D, K) → (C, J)`.

**Main results**

- `CategoryTheory.Functor.coneStructuredSieve_mem`, `CategoryTheory.Functor.isCoveringFlat_iff_forall_finCategory_coneStructuredSieve_mem_of_size`, `CategoryTheory.Functor.isCoveringFlat_iff_forall_finCategory_coneStructuredSieve_mem`: equivalence between `G.IsCoveringFlat K` and `K`-local existence of cones over every finite diagram `D₀ : I ⥤ StructuredArrow X G`.
- `CategoryTheory.Functor.IsCoveringFlat.of_representablyFlat`, `CategoryTheory.Functor.isCoveringFlat_trivial_iff_representablyFlat`, `CategoryTheory.Functor.isCoveringFlat_bot_iff_representablyFlat`, `CategoryTheory.Functor.isCoveringFlat_discrete`, `CategoryTheory.Functor.isCoveringFlat_top`, `CategoryTheory.Functor.isCoveringFlat_id`, `CategoryTheory.Functor.IsCoveringFlat.mono`, `CategoryTheory.Functor.IsCoveringFlat.of_iso`, `CategoryTheory.Functor.IsCoveringFlat.iff_of_iso`, `CategoryTheory.Functor.IsCoveringFlat.comp`: relation to representable flatness, extreme topologies, monotonicity in `K`, invariance under natural isomorphism, and closure under cover-preserving composition.
- `CategoryTheory.Functor.compatiblePreserving_of_isCoveringFlat`, `CategoryTheory.Functor.isContinuous_of_coverPreserving_of_isCoveringFlat`, `CategoryTheory.Functor.isContinuous_iff_coverPreserving_of_isCoveringFlat`: every `K`-covering-flat functor satisfies `CompatiblePreserving K G`, reducing `(J, K)`-continuity to `CoverPreserving J K G`.
- `CategoryTheory.Functor.isSiteMorphism_iff_coverPreserving_and_isCoveringFlat`, `CategoryTheory.Functor.IsSiteMorphism.comp`, `CategoryTheory.Functor.IsSiteMorphism.iff_of_iso`, `CategoryTheory.Functor.isSiteMorphism_trivial_iff`: characterization and permanence properties of morphisms of sites.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Covering-Flat Functors and Morphisms of Sites: Separation Witnesses

`PaperLib.CategoryTheory.Sites.CoveringFlat.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/CoveringFlat/Examples.lean) · 15 public theorems · 5 definitions · 342 lines

This module constructs an explicit finite, `[Nontrivial]` site-theoretic separation witness over `CategoryTheory.BoolDiscrete` and `WithTop BoolDiscrete`, proved under standard Lean axioms, demonstrating that covering-flat morphisms of sites strictly generalize representably flat functors:

- `CategoryTheory.discreteBoolToWithTop : Discrete Bool ⥤ WithTop BoolDiscrete` is a morphism of sites from `(WithTop BoolDiscrete, withTopDiscreteBoolTopology)` to `(Discrete Bool, GrothendieckTopology.trivial (Discrete Bool))` for a strictly intermediate Grothendieck topology satisfying `⊥ < withTopDiscreteBoolTopology < ⊤`,
- yet `StructuredArrow ⊤ discreteBoolToWithTop` is empty, so `discreteBoolToWithTop` is neither representably flat nor covering-flat for the trivial topology on `WithTop BoolDiscrete`.

**Main definitions**

- `CategoryTheory.BoolDiscrete`: two-element wrapper around `Bool` equipped with the discrete equality partial order `a ≤ b ↔ a = b`.
- `CategoryTheory.discreteBoolToWithTop`: canonical inclusion functor `Discrete Bool ⥤ WithTop BoolDiscrete`.
- `CategoryTheory.withTopDiscreteBoolToTop`: canonical arrow `(b : WithTop BoolDiscrete) ⟶ ⊤`.
- `CategoryTheory.withTopDiscreteBoolTopology`: joint-covering Grothendieck topology on `WithTop BoolDiscrete` whose covering sieves on `⊤` are those containing both `withTopDiscreteBoolToTop ⟨true⟩` and `withTopDiscreteBoolToTop ⟨false⟩`, and whose only covering sieve on each coerced element is `⊤`.
- `CategoryTheory.withTopBoolNonTopSieve`: the covering sieve on `⊤` consisting of all morphisms with non-top domain.

**Main results**

- `CategoryTheory.BoolDiscrete.eq_coe_of_hom`: every morphism `Y ⟶ (b : WithTop BoolDiscrete)` forces `Y = (b : WithTop BoolDiscrete)`.
- `CategoryTheory.instIsCoveringFlatDiscreteBoolToWithTop`, `CategoryTheory.coverPreserving_discreteBoolToWithTop`, `CategoryTheory.instIsSiteMorphismDiscreteBoolToWithTop`, `CategoryTheory.instIsContinuousDiscreteBoolToWithTop`: `discreteBoolToWithTop` is covering-flat, cover-preserving, continuous, and a morphism of sites for `withTopDiscreteBoolTopology`.
- `CategoryTheory.not_representablyFlat_discreteBoolToWithTop`, `CategoryTheory.not_isCoveringFlat_trivial_discreteBoolToWithTop`, `CategoryTheory.not_isSiteMorphism_trivial_discreteBoolToWithTop`: negative sharpness witnesses showing that `discreteBoolToWithTop` fails representable flatness and trivial-topology covering-flatness.
- `CategoryTheory.bot_lt_withTopDiscreteBoolTopology`, `CategoryTheory.withTopDiscreteBoolTopology_lt_top`: strict intermediate bounds `⊥ < withTopDiscreteBoolTopology < ⊤`.
- `CategoryTheory.exists_nontrivial_isSiteMorphism_and_not_representablyFlat`: existential `[Nontrivial]` separation theorem combining the positive and negative witnesses.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Caramello 2018](https://doi.org/10.1093/oso/9780198758914.001.0001), *Theories, Sites, Toposes: Relating and studying mathematical theories through topos-theoretic 'bridges'*


### Consistent Topologies, Double-Negation Density, Booleanity, and Atomic Ore Sites

`PaperLib.CategoryTheory.Sites.DenseAtomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/DenseAtomic.lean) · 62 public theorems · 5 definitions · 805 lines

This module develops consistent Grothendieck topologies, the double-negation Lawvere–Tierney modality characterizing `GrothendieckTopology.dense` as the maximum consistent topology, the Freyd–Barr Booleanity theorem for closed sieves, and the right Ore equivalence between pullback stability of nonempty sieves and atomic–dense coincidence, proved under standard Lean axioms:

1. **Consistent Grothendieck topologies**: `CategoryTheory.GrothendieckTopology.IsConsistent` expresses that the empty sieve `⊥` never covers any object (`∀ X : C, (⊥ : Sieve X) ∉ J X`). The trivial topology `⊥` is consistent, consistency is downward-closed (`IsConsistent.of_le`), and `⊤` is inconsistent on any nonempty category (`not_isConsistent_top`, `isConsistent_top_iff_isEmpty`), with sharp characterization on subsingleton object types (`eq_top_iff_not_isConsistent_of_subsingleton`) and `[Nontrivial]` witnesses on `Fin 2` (`finTwoZeroBotTopology`).
2. **Double-negation Lawvere–Tierney modality and maximum consistent characterization**: `CategoryTheory.Presheaf.LawvereTierney.doubleNeg` packages `S ↦ Sᶜᶜ` on `Functor.sieves C` via Heyting pseudocomplement laws and corresponds to `GrothendieckTopology.dense` under `GrothendieckTopology.orderIsoLawvereTierney`, identifying `(GrothendieckTopology.dense).close S` with `Sᶜᶜ` (`dense_close`) and dense covering sieves via `Sᶜ = ⊥` and `Sᶜᶜ = ⊤`. Moreover, `GrothendieckTopology.dense` is consistent and `isConsistent_tfae` proves the three-way equivalence between `J.IsConsistent`, `∀ X, J.close (⊥ : Sieve X) = ⊥`, and `J ≤ GrothendieckTopology.dense`.
3. **Freyd–Barr Booleanity characterization**: `CategoryTheory.GrothendieckTopology.ClosedSieve.instCompleteBooleanAlgebraDense` equips `(GrothendieckTopology.dense).ClosedSieve X` with a diamond-free `CompleteBooleanAlgebra` instance extending `ClosedSieve.instFrame` (with explicit order isomorphism `ClosedSieve.denseOrderIsoRegular` to `Heyting.Regular (Sieve X)`). Conversely, `eq_dense_iff_isConsistent_and_forall_sup_compl_eq_top` and `eq_dense_iff_isConsistent_and_forall_isCompl_compl` characterize `GrothendieckTopology.dense` uniquely as the consistent Grothendieck topology whose closed-sieve frames are Boolean, with `[Nontrivial]` separation witnesses on `Fin 2`.
4. **Right Ore condition, atomic–dense coincidence, and finite non-Ore separation**: `CategoryTheory.rightOreCondition_iff_pullback_ne_bot` equates `GrothendieckTopology.RightOreCondition C` with pullback stability of nonempty sieves, `GrothendieckTopology.mem_atomic_iff_ne_bot` and `GrothendieckTopology.atomic_eq_dense` identify `GrothendieckTopology.atomic hro` with `GrothendieckTopology.dense`, groupoids and cofiltered (or empty) categories satisfy the right Ore condition with `atomic = dense = ⊥` on groupoids, and `WithTop BoolDiscrete` furnishes a finite `[Nontrivial]` non-Ore poset category where nonempty sieves fail pullback stability while `⊥ < GrothendieckTopology.dense < ⊤`.

**Main definitions**

- `CategoryTheory.GrothendieckTopology.IsConsistent`: typeclass asserting that the empty sieve `⊥` never covers any object `X : C` (`∀ X : C, (⊥ : Sieve X) ∉ J X`).
- `CategoryTheory.GrothendieckTopology.finTwoZeroBotTopology`: intermediate inconsistent Grothendieck topology on `Fin 2` in which every sieve covers `0` while only `⊤` covers `1`.
- `CategoryTheory.Presheaf.LawvereTierney.doubleNeg`: the double-negation Lawvere–Tierney modality `S ↦ Sᶜᶜ` on `Functor.sieves C`.
- `CategoryTheory.GrothendieckTopology.ClosedSieve.instCompleteBooleanAlgebraDense`: complete Boolean algebra instance on `(GrothendieckTopology.dense).ClosedSieve X`.
- `CategoryTheory.GrothendieckTopology.ClosedSieve.denseOrderIsoRegular`: order isomorphism `(GrothendieckTopology.dense).ClosedSieve X ≃o Heyting.Regular (Sieve X)`.
- `CategoryTheory.GrothendieckTopology.ClosedSieve.finTwoBotClosedSieve`: `⊥`-closed sieve on `(1 : Fin 2)` generated by `0 ⟶ 1`, witnessing failure of Booleanity for `⊥`.

**Main results**

- `CategoryTheory.GrothendieckTopology.IsConsistent.of_le`, `CategoryTheory.GrothendieckTopology.isConsistent_top_iff_isEmpty`, `CategoryTheory.GrothendieckTopology.eq_top_iff_not_isConsistent_of_subsingleton`, `CategoryTheory.GrothendieckTopology.exists_not_isConsistent_and_lt_top_finTwo`: downward closure of consistency, characterization of `⊤` consistency and subsingleton categories, and `[Nontrivial]` separation on `Fin 2`.
- `CategoryTheory.GrothendieckTopology.mem_dense_iff_compl_eq_bot`, `CategoryTheory.GrothendieckTopology.mem_dense_iff_compl_compl_eq_top`, `CategoryTheory.GrothendieckTopology.dense_close`, `CategoryTheory.GrothendieckTopology.toLawvereTierney_dense`, `CategoryTheory.GrothendieckTopology.instIsConsistentDense`, `CategoryTheory.GrothendieckTopology.isConsistent_tfae`, `CategoryTheory.GrothendieckTopology.isConsistent_iff_le_dense`: identification of `GrothendieckTopology.dense` with double negation and its characterization as the unique maximum consistent topology.
- `CategoryTheory.GrothendieckTopology.eq_dense_iff_isConsistent_and_forall_sup_compl_eq_top`, `CategoryTheory.GrothendieckTopology.eq_dense_iff_isConsistent_and_forall_isCompl_compl`, `CategoryTheory.GrothendieckTopology.ClosedSieve.exists_closedSieve_bot_finTwo_sup_compl_lt_top`: Freyd–Barr Booleanity equivalence and `[Nontrivial]` non-Boolean separation on `Fin 2`.
- `CategoryTheory.rightOreCondition_iff_pullback_ne_bot`, `CategoryTheory.GrothendieckTopology.atomic_eq_dense`, `CategoryTheory.rightOreCondition_of_isCofilteredOrEmpty`, `CategoryTheory.rightOreCondition_of_groupoid`, `CategoryTheory.GrothendieckTopology.dense_eq_bot_of_groupoid`, `CategoryTheory.GrothendieckTopology.atomic_eq_bot_of_groupoid`, `CategoryTheory.not_rightOreCondition_withTopBoolDiscrete`, `CategoryTheory.exists_sieve_ne_bot_and_pullback_eq_bot_withTopBoolDiscrete`, `CategoryTheory.bot_lt_dense_withTopBoolDiscrete`, `CategoryTheory.dense_lt_top_withTopBoolDiscrete`: right Ore equivalence, atomic–dense coincidence, groupoid and cofiltered cases, and finite non-Ore separation on `WithTop BoolDiscrete`.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Caramello 2018](https://doi.org/10.1093/oso/9780198758914.001.0001), *Theories, Sites, Toposes: Relating and studying mathematical theories through topos-theoretic 'bridges'*


### Jointly Epimorphic Sieves and the Mac Lane--Moerdijk Epimorphic Site

`PaperLib.CategoryTheory.Sites.EpimorphicSite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/EpimorphicSite.lean) · 14 public theorems · 3 definitions · 385 lines

This module defines jointly epimorphic sieves (`CategoryTheory.Sieve.IsJointlyEpimorphic`), constructs Mac Lane--Moerdijk's epimorphic Grothendieck topology `CategoryTheory.GrothendieckTopos.epimorphicTopology` on a `v`-small generating full subcategory `InducedCategory ℰ G` of a category satisfying Giraud's axioms, characterizes `Sheaf.canonicalTopology ℰ` via jointly epimorphic sieves, proves that `epimorphicTopology` equals `(inducedFunctor G).inducedTopology (Sheaf.canonicalTopology ℰ)`, and exhibits `(InducedCategory ℰ G, epimorphicTopology)` as a `1`-hypercover dense subsite of `(ℰ, Sheaf.canonicalTopology ℰ)`.

**Main declarations**

- `CategoryTheory.Sieve.IsJointlyEpimorphic`, `CategoryTheory.Sieve.isJointlyEpimorphic_of_effectiveEpimorphic`, `CategoryTheory.Sieve.isJointlyEpimorphic_iff_epi_sigmaDesc`.
- `CategoryTheory.GrothendieckTopos.SieveArrows`, `CategoryTheory.GrothendieckTopos.epimorphicTopology`, `CategoryTheory.GrothendieckTopos.mem_epimorphicTopology_iff_isJointlyEpimorphic`, `CategoryTheory.GrothendieckTopos.mem_epimorphicTopology_iff`, `CategoryTheory.GrothendieckTopos.mem_epimorphicTopology_iff_functorPushforward_mem`.
- `CategoryTheory.SatisfiesGiraudAxioms.mem_canonicalTopology_iff_isJointlyEpimorphic`, `CategoryTheory.SatisfiesGiraudAxioms.isDenseSubsite_epimorphicTopology`, `CategoryTheory.SatisfiesGiraudAxioms.epimorphicTopology_eq_inducedTopology`, `CategoryTheory.SatisfiesGiraudAxioms.isOneHypercoverDense_epimorphicTopology`, `CategoryTheory.SatisfiesGiraudAxioms.isEquivalence_sheafPushforward_epimorphicTopology`.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*


### Geometric Morphisms, Geometric Transformations, and Site Functors

`PaperLib.CategoryTheory.Sites.GeometricMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/GeometricMorphism.lean) · 42 public theorems · 25 definitions · 1,270 lines

This module develops geometric morphisms between categories, geometric transformations (2-cells), local and totally connected geometric morphisms, and the geometric morphisms on sheaf topoi induced by morphisms of sites and comorphisms of sites, proved under standard Lean axioms:

1. **Geometric morphisms and geometric transformations**: `GeometricMorphism ℰ ℱ` packages a finite-limit-preserving inverse image functor `f.inverseImage : ℱ ⥤ ℰ` left adjoint to a direct image functor `f.directImage : ℰ ⥤ ℱ`, together with identity, composition, conversion from `GeometricEmbedding`, and `GeometricTrans f g` (natural transformations `f.inverseImage ⟶ g.inverseImage`, forming a category structure on `GeometricMorphism ℰ ℱ` and admitting mates `GeometricTrans.conjugate : g.directImage ⟶ f.directImage`).
2. **Local and totally connected geometric morphisms**: `GeometricMorphism.IsLocal` characterizes geometric morphisms whose direct image has a right adjoint and whose inverse image is fully faithful; `GeometricMorphism.IsTotallyConnected` characterizes geometric morphisms whose inverse image has a finite-limit-preserving left adjoint and is fully faithful (equivalently having isomorphic counit `f^* ⋙ f_! ⟶ 𝟙 ℱ`, via `isTotallyConnected_iff_exists_counit_iso`).
3. **Morphisms of sites**: for a morphism of sites `f : C ⥤ D` (`[f.IsSiteMorphism J K]`), `Functor.sheafPullback_preservesFiniteLimits_of_isCoveringFlat` proves that `f.sheafPullback` preserves finite limits by showing the comparison morphism `f.op.lan (lim Q₀) ⟶ lim (f.op.lan Q₀)` is locally bijective for `K` using `Functor.coneStructuredSieve_mem`, yielding `Functor.IsSiteMorphism.toGeometricMorphism`.
4. **Comorphisms of sites**: for a cocontinuous functor `G : C ⥤ D` (`[G.IsCocontinuous J K]`), `Functor.sheafPullbackCocontinuous` defines the pullback `Sheaf K A ⥤ Sheaf J A` left adjoint to `G.sheafPushforwardCocontinuous A J K`, preserves finite limits, yields `Functor.IsCocontinuous.toGeometricMorphism`, and is canonically isomorphic to `G.sheafPushforwardContinuous` when `G` is both continuous and cocontinuous.

**Main definitions**

- `CategoryTheory.GeometricMorphism`, `CategoryTheory.GeometricMorphism.id`, `CategoryTheory.GeometricMorphism.comp`, `CategoryTheory.GeometricEmbedding.toGeometricMorphism`: geometric morphisms and their basic constructors.
- `CategoryTheory.GeometricTrans`, `CategoryTheory.GeometricTrans.conjugate`, `CategoryTheory.GeometricMorphism.instCategory`: 2-cells between geometric morphisms.
- `CategoryTheory.GeometricMorphism.IsLocal`, `CategoryTheory.GeometricMorphism.IsTotallyConnected`: local and totally connected geometric morphisms.
- `CategoryTheory.Functor.IsSiteMorphism.toGeometricMorphism`, `CategoryTheory.Functor.IsSiteMorphism.sheafPullbackCompPresheafToSheafIso`: geometric morphism induced by a morphism of sites.
- `CategoryTheory.Functor.sheafPullbackCocontinuous`, `CategoryTheory.Functor.sheafAdjunctionPullbackCocontinuous`, `CategoryTheory.Functor.IsCocontinuous.toGeometricMorphism`, `CategoryTheory.Functor.sheafPullbackCocontinuousIsoPushforwardContinuous`: geometric morphism induced by a cocontinuous functor (comorphism of sites).

**Main results**

- `CategoryTheory.GeometricMorphism.isLocal_iff_full_faithful`: characterization of local geometric morphisms via full faithfulness of `inverseImage`.
- `CategoryTheory.Adjunction.Triple.isIso_counit_iff_isIso_unit`: equivalence between counit isomorphism of `G ⊣ H` and unit isomorphism of `F ⊣ G` in an adjoint triple `F ⊣ G ⊣ H`.
- `CategoryTheory.GeometricMorphism.isTotallyConnected_iff_exists_counit_iso`: equivalence between unit isomorphism of `f^* ⊣ f_*` and counit isomorphism of `f_! ⊣ f^*` for totally connected geometric morphisms.
- `CategoryTheory.Functor.sheafPullback_preservesFiniteLimits_of_isCoveringFlat`: finite-limit preservation of sheaf pullback along a morphism of sites between small categories.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; Johnstone 1977, *Topos Theory*


### Giraud's Theorem and the Canonical Topology of a Grothendieck Topos

`PaperLib.CategoryTheory.Sites.Giraud` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/Giraud.lean) · 7 public theorems · 8 definitions · 921 lines

This module completes the proof of Giraud's Theorem (`CategoryTheory.isGrothendieckTopos_iff_satisfiesGiraudAxioms`) for arbitrary locally `v`-small categories `ℰ : Type u`, `[Category.{v} ℰ]` with finite limits, and proves the canonical-topology sheaf equivalence `ℰ ≌ Sheaf (Sheaf.canonicalTopology ℰ) (Type v)`:

1. **Sufficiency (Restricted Yoneda equivalence)**: For a `v`-small generating set `G : I → ℰ`, `CategoryTheory.GrothendieckTopos.restrictedYonedaEquiv` constructs the equivalence `ℰ ≌ Sheaf (epimorphicTopology hG G hsep) (Type v)` by forming exact quotients of equivalence relations in `ℰ`.
2. **Giraud's Theorem and canonical-topology equivalence**: `CategoryTheory.isGrothendieckTopos_iff_satisfiesGiraudAxioms`, `CategoryTheory.SatisfiesGiraudAxioms.canonicalSheafEquiv`, and `CategoryTheory.SatisfiesGiraudAxioms.inducedCanonicalSheafEquiv`.
3. **Witnesses**: `CategoryTheory.Types.isGrothendieckTopos`, `CategoryTheory.Types.satisfiesGiraudAxioms`, `CategoryTheory.not_satisfiesGiraudAxioms_moduleCat_int`, and `CategoryTheory.not_isGrothendieckTopos_moduleCat_int`.

**Main declarations**

- `CategoryTheory.GrothendieckTopos.restrictedYonedaEquiv`.
- `CategoryTheory.isGrothendieckTopos_iff_satisfiesGiraudAxioms`.
- `CategoryTheory.SatisfiesGiraudAxioms.canonicalSheafEquiv`, `CategoryTheory.SatisfiesGiraudAxioms.inducedCanonicalSheafEquiv`.
- `CategoryTheory.Types.isGrothendieckTopos`, `CategoryTheory.Types.satisfiesGiraudAxioms`, `CategoryTheory.not_satisfiesGiraudAxioms_moduleCat_int`, `CategoryTheory.not_isGrothendieckTopos_moduleCat_int`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Giraud's Axioms, Stably Exact Forks, and Sheaf Necessity

`PaperLib.CategoryTheory.Sites.GiraudAxioms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/GiraudAxioms.lean) · 9 public theorems · 6 definitions · 703 lines

This module defines exact and stably exact forks, Giraud's axioms (`SatisfiesGiraudAxioms.{v}`), and Grothendieck topoi (`IsGrothendieckTopos.{v}`), proves Mac Lane--Moerdijk's epimorphism theorem and `Regular` / `Balanced` instances from Giraud's axioms, proves equivalence invariance of Giraud's axioms, and verifies that `Sheaf J (Type v)` satisfies Giraud's axioms for every `v`-small site `(C, J)`.

**Main declarations**

- `CategoryTheory.IsExactFork`, `CategoryTheory.IsStablyExactFork`, `CategoryTheory.isExactFork_of_isRegularEpi_of_isKernelPair`, `CategoryTheory.isKernelPair_pullback`.
- `CategoryTheory.SatisfiesGiraudAxioms`, `CategoryTheory.IsGrothendieckTopos`.
- `CategoryTheory.SatisfiesGiraudAxioms.universalEffectiveEpi_of_epi`, `CategoryTheory.SatisfiesGiraudAxioms.regular`, `CategoryTheory.SatisfiesGiraudAxioms.balanced`.
- `CategoryTheory.SatisfiesGiraudAxioms.of_equivalence`.
- `CategoryTheory.Types.isVanKampenColimit_of_isColimit_cofan`, `CategoryTheory.Sheaf.satisfiesGiraudAxioms`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Carboni, Lack & Walters 1993](https://doi.org/10.1016/0022-4049(93)90035-r), *Introduction to extensive and distributive categories*


### Bi-Heyting Sieves, Subfunctors, and Pullback Frame Homomorphisms

`PaperLib.CategoryTheory.Sites.HeytingSieve.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/HeytingSieve/Basic.lean) · 49 public theorems · 7 definitions · 432 lines

This module develops the intuitionistic and co-intuitionistic lattice structure on sieves and subfunctors:

- **Bi-Heyting (`CompleteDistribLattice`) structure on `Sieve X` and `Subfunctor F`**: explicit Heyting implication `Sieve.himp` (`(S ⇨ T) f ↔ ∀ g, S (g ≫ f) → T (g ≫ f)`) and co-Heyting difference `Sieve.sdiff'` (`Sieve.generate (fun _ f ↦ T f ∧ ¬ S f)`) extend the canonical `CompleteLattice (Sieve X)` without lattice diamonds. Pullback along `u : W ⟶ X` commutes with `⇨` and `ᶜ` (`Sieve.pullback_himp`, `Sieve.pullback_compl`) and assembles into a frame homomorphism `Sieve.pullbackFrameHom u : FrameHom (Sieve X) (Sieve W)`. Parallel explicit operations equip `Subfunctor F` with a diamond-free `CompleteDistribLattice` structure for any `F : C ⥤ Type w`, and `Sieve.orderIsoSubfunctorYoneda X : Sieve X ≃o Subfunctor (yoneda.obj X)` intertwines all lattice, Heyting, and co-Heyting operations.
- **Intuitionistic and co-Heyting separation witnesses on `Fin 2`**: explicit witnesses on `Sieve (1 : Fin 2)` prove that excluded middle fails (`S ⊔ Sᶜ < ⊤`) and that co-Heyting difference does not commute with pullback (`(T \ S).pullback u ≠ T.pullback u \ S.pullback u`).

**Main declarations**

- `CategoryTheory.Sieve.himp`, `CategoryTheory.Sieve.sdiff'`, `CategoryTheory.Sieve.instCompleteDistribLattice`, `CategoryTheory.Sieve.mem_himp_iff_pullback_le`, `CategoryTheory.Sieve.mem_compl_iff_pullback_eq_bot`, `CategoryTheory.Sieve.compl_eq_bot_iff`, `CategoryTheory.Sieve.sdiff_eq_generate`, `CategoryTheory.Sieve.pullback_himp`, `CategoryTheory.Sieve.pullback_compl`, `CategoryTheory.Sieve.pullbackFrameHom`: bi-Heyting structure and pullback frame homomorphisms on `Sieve X`.
- `CategoryTheory.Subfunctor.himp`, `CategoryTheory.Subfunctor.sdiff'`, `CategoryTheory.Subfunctor.instCompleteDistribLattice`, `CategoryTheory.Sieve.orderIsoSubfunctorYoneda`: bi-Heyting structure on `Subfunctor F` and canonical isomorphism `Sieve X ≃o Subfunctor (yoneda.obj X)`.
- `CategoryTheory.Sieve.finTwoBotArrowSieve`, `CategoryTheory.Sieve.exists_sieve_sup_compl_lt_top`, `CategoryTheory.Sieve.exists_sieve_pullback_sdiff_ne`: intuitionistic and co-Heyting separation witnesses on `Fin 2`.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; Borceux 1994, *Handbook of Categorical Algebra: Volume 3, Sheaf Theory*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Universal Closure Operators, Closed Sieves, and Lawvere–Tierney Triality

`PaperLib.CategoryTheory.Sites.HeytingSieve.LawvereTierney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/HeytingSieve/LawvereTierney.lean) · 66 public theorems · 14 definitions · 684 lines

This module builds on the bi-Heyting structure of `Sieve X` from `PaperLib.CategoryTheory.Sites.HeytingSieve.Basic` to establish the order-isomorphic triality between Grothendieck topologies, universal closure operators on sieves, and Lawvere–Tierney topologies on the subobject classifier presheaf `Functor.sieves C`:

- **Dense characterization and `Functor.sieves` instances**: `Sieve.compl_eq_bot_iff_mem_dense` identifies `Sᶜ = ⊥` with membership in `GrothendieckTopology.dense X`, and `Functor.instCompleteDistribLatticeSievesObj` and `Functor.instNontrivialSievesObj` expose the bi-Heyting structure on `(Functor.sieves C).obj X`.
- **Universal closure operators and the frame of `J`-closed sieves**: `GrothendieckTopology.UniversalClosureOperator C` bundles families of closure operators on `Sieve X` commuting with pullback, proves automatic preservation of `⊤` and binary `⊓`, and establishes `GrothendieckTopology.orderIsoUniversalClosureOperator C`. Closedness under `J` is stable under `⊤`, `⊓`, `sInf`, and `⇨` (`GrothendieckTopology.IsClosed.himp`), making `GrothendieckTopology.ClosedSieve J X` an `Order.Frame` with Galois insertion `GrothendieckTopology.giClose J X` and surjective frame homomorphism `GrothendieckTopology.closeFrameHom J X`.
- **Lawvere–Tierney topologies and triality**: `Presheaf.LawvereTierney C` axiomatizes Lawvere–Tierney modalities on `Functor.sieves C` via truth preservation, idempotence, and binary-meet preservation, deduces monotonicity and inflationarity automatically (`Presheaf.LawvereTierney.monotone_app`, `Presheaf.LawvereTierney.le_app`), and establishes `GrothendieckTopology.UniversalClosureOperator.orderIsoLawvereTierney C` and `GrothendieckTopology.orderIsoLawvereTierney C`, with `[Nontrivial]` witnesses on `Fin 2`.

**Main declarations**

- `CategoryTheory.Sieve.compl_eq_bot_iff_mem_dense`, `CategoryTheory.Functor.instCompleteDistribLatticeSievesObj`, `CategoryTheory.Functor.instNontrivialSievesObj`: dense-sieve characterization and bi-Heyting instances on `(Functor.sieves C).obj X`.
- `CategoryTheory.GrothendieckTopology.UniversalClosureOperator`, `CategoryTheory.GrothendieckTopology.orderIsoUniversalClosureOperator`, `CategoryTheory.GrothendieckTopology.IsClosed.himp`, `CategoryTheory.GrothendieckTopology.ClosedSieve`, `CategoryTheory.GrothendieckTopology.giClose`, `CategoryTheory.GrothendieckTopology.closeFrameHom`, `CategoryTheory.GrothendieckTopology.closeFrameHom_surjective`: universal closure operators and the frame of `J`-closed sieves.
- `CategoryTheory.Presheaf.LawvereTierney`, `CategoryTheory.Presheaf.LawvereTierney.monotone_app`, `CategoryTheory.Presheaf.LawvereTierney.le_app`, `CategoryTheory.GrothendieckTopology.UniversalClosureOperator.orderIsoLawvereTierney`, `CategoryTheory.GrothendieckTopology.orderIsoLawvereTierney`, `CategoryTheory.GrothendieckTopology.instNontrivial`: Lawvere–Tierney topologies, triality order isomorphisms, and nontriviality of `GrothendieckTopology C` on nonempty categories.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; Borceux 1994, *Handbook of Categorical Algebra: Volume 3, Sheaf Theory*; [Tierney 1972](https://doi.org/10.1007/bfb0073963), *Sheaf theory and the continuum hypothesis*


### Points of Sites, Covering-Flat Pullback, and Focal Local Sites

`PaperLib.CategoryTheory.Sites.LocalPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/LocalPoint.lean) · 35 public theorems · 11 definitions · 961 lines

This module develops finite-limit preservation for cofiltered categories of elements, functorial pullback of points along covering-flat functors and morphisms of sites, and the terminal-point and right-adjoint characterizations of local sites directly on Mathlib's `Functor.Elements`, `GrothendieckTopology.Point`, `GrothendieckTopology.IsLocalSite`, `Sheaf.Γ`, and covering-flat site-morphism infrastructure, proved unconditionally under standard Lean axioms:

1. **Cofiltered categories of elements and finite-limit preservation**: For an arbitrary category `C` with finite limits (with no smallness assumption on `C`) and any functor `F : C ⥤ Type w`, `PaperLib.CategoryTheory.Functor.preservesFiniteLimits_of_isCofiltered_elements` constructs `PreservesFiniteLimits F` directly from cofilteredness of `F.Elements` by preserving terminal objects, binary products, and equalizers, yielding the biconditional `PaperLib.CategoryTheory.Functor.isCofiltered_elements_iff_nonempty_preservesFiniteLimits` alongside `[Nontrivial]` constant-functor witnesses (`PaperLib.CategoryTheory.not_preservesTerminal_const_bool` and `PaperLib.CategoryTheory.not_isCofiltered_elements_const_bool`).
2. **Pullback of points along covering-flat functors and morphisms of sites**: Generalizing `GrothendieckTopology.Point.comap` from `[RepresentablyFlat F]` to `[F.IsCoveringFlat K]`, `PaperLib.CategoryTheory.Functor.IsCoveringFlat.isCofiltered_comp_elements` shows that `(F ⋙ Φ.fiber).Elements` is cofiltered for every `Φ : K.Point.{w}`, assembling into `PaperLib.CategoryTheory.GrothendieckTopology.Point.comapOfIsCoveringFlat`, `PaperLib.CategoryTheory.GrothendieckTopology.Point.comapOfIsSiteMorphism`, and the category-of-points functor `PaperLib.CategoryTheory.GrothendieckTopology.Point.comapSiteMorphismFunctor` with identity and composition coherence, skyscraper and stalk compatibilities, subcanonical representable-stalk bridges (`TauCeti.CategoryTheory.Sites.Point.Representable`), and a `[Nontrivial]` pullback witness along `discreteBoolToWithTop` where `¬ RepresentablyFlat discreteBoolToWithTop`.
3. **Terminal focal points and right-adjoint characterization of local sites**: Every point of a site with terminal object assigns a singleton fiber to `⊤_ C` (`PaperLib.CategoryTheory.GrothendieckTopology.Point.uniqueFiberObjTerminal`), making `IsLocalSite.point.{w} J` terminal in `J.Point.{w}` (`PaperLib.CategoryTheory.GrothendieckTopology.IsLocalSite.isTerminalPoint`). Moreover, on any subcanonical site with terminal object and weak sheafification of `Type v`-presheaves, existence of a right adjoint to `Sheaf.Γ J (Type v)` forces `J.IsLocalSite` (`PaperLib.CategoryTheory.GrothendieckTopology.isLocalSite_of_globalSections_isLeftAdjoint`), yielding the three-way equivalence `PaperLib.CategoryTheory.GrothendieckTopology.isLocalSite_tfae` on small subcanonical sites and separating local from non-local subcanonical sites on `(WithTop BoolDiscrete, withTopDiscreteBoolTopology)`.

**Main definitions**

- All definitions below live in `PaperLib.CategoryTheory`:
- `GrothendieckTopology.Point.comapOfIsCoveringFlat`, `GrothendieckTopology.Point.comapOfIsSiteMorphism`: pullback of a site point along a covering-flat cover-preserving functor or morphism of sites.
- `GrothendieckTopology.Point.skyscraperSheafFunctorCompSheafPushforwardContinuousOfIsCoveringFlat`, `GrothendieckTopology.Point.sheafFiberComapOfIsCoveringFlatIso`, `GrothendieckTopology.Point.sheafFiberComapOfIsSiteMorphismIso`, `GrothendieckTopology.Point.yonedaCompSheafFiberComapOfIsCoveringFlatIso`, `GrothendieckTopology.Point.yonedaCompSheafFiberComapOfIsSiteMorphismIso`: skyscraper, stalk, and representable-stalk compatibility isomorphisms under covering-flat point pullback.
- `GrothendieckTopology.Point.comapSiteMorphismFunctor`: contravariant pullback functor `K.Point.{w} ⥤ J.Point.{w}` induced by a morphism of sites.
- `GrothendieckTopology.Point.uniqueFiberObjTerminal`: canonical singleton witness on `Φ.fiber.obj (⊤_ C)` without local smallness assumptions.
- `GrothendieckTopology.IsLocalSite.isTerminalPoint`: terminality of `IsLocalSite.point.{w} J` in `J.Point.{w}`.
- `withTopBoolPoint`, `instHasTerminalWithTopBoolDiscrete`, `instSubcanonicalWithTopDiscreteBoolTopology`: two distinct focal points and subcanonical terminal-object instances on `(WithTop BoolDiscrete, withTopDiscreteBoolTopology)`.

**Main results**

- All theorems and lemmas below live in `PaperLib.CategoryTheory`:
- `Functor.nonempty_unique_obj_of_isTerminal_of_isCofiltered_elements`, `Functor.preservesTerminal_of_isCofiltered_elements`, `Functor.preservesBinaryProducts_of_isCofiltered_elements`, `Functor.preservesEqualizers_of_isCofiltered_elements`, `Functor.preservesFiniteLimits_of_isCofiltered_elements`, `Functor.isCofiltered_elements_iff_nonempty_preservesFiniteLimits`, `not_preservesTerminal_const_bool`, `not_preservesFiniteLimits_const_bool`, `not_isCofiltered_elements_const_bool`, `exists_nontrivial_isCofiltered_elements_and_not`: finite-limit preservation from cofiltered categories of elements without smallness assumptions, and `[Nontrivial]` witnesses.
- `Functor.IsCoveringFlat.isCofiltered_comp_elements`, `GrothendieckTopology.Point.comapOfIsCoveringFlat_fiber`, `GrothendieckTopology.Point.comapOfIsSiteMorphism_def`, `GrothendieckTopology.Point.comapOfIsSiteMorphism_fiber`, `GrothendieckTopology.Point.comapSiteMorphismFunctor_def`, `GrothendieckTopology.Point.comapSiteMorphismFunctor_obj_fiber`, `GrothendieckTopology.Point.comapSiteMorphismFunctor_map_hom`, `GrothendieckTopology.Point.comapSiteMorphismFunctor_id`, `GrothendieckTopology.Point.comapSiteMorphismFunctor_comp`, `withTopBoolPoint_fiber`, `withTopBoolPoint_true_ne_false`, `comapSiteMorphismFunctor_discreteBoolToWithTop_ne`: functoriality and nontrivial separation for covering-flat pullback of points.
- `GrothendieckTopology.Point.nonempty_unique_fiber_obj_terminal`, `GrothendieckTopology.Point.subsingleton_fiber_obj_terminal`, `GrothendieckTopology.Point.nonempty_fiber_obj_terminal`, `GrothendieckTopology.isLocalSite_iff_jointly_surjective_coyoneda_terminal`, `GrothendieckTopology.isLocalSite_iff_exists_point_fiber_iso_shrinkCoyoneda`, `GrothendieckTopology.isLocalSite_of_globalSections_isLeftAdjoint`, `GrothendieckTopology.isLocalSite_tfae`, `GrothendieckTopology.isLocalSite_iff_globalSections_isLeftAdjoint`, `GrothendieckTopology.isLocalSite_iff_exists_fullyFaithful_rightAdjoint_globalSections`, `not_isLocalSite_withTopDiscreteBoolTopology`, `not_isLeftAdjoint_globalSections_withTopDiscreteBoolTopology`, `isEmpty_hom_withTopBoolPoint`, `isEmpty_isTerminal_point_withTopDiscreteBoolTopology`: fiber-functor and global-sections right-adjoint characterizations of local sites, and subcanonical non-local witnesses.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*


### Locally Constant Objects Over a Site or Topos

`PaperLib.CategoryTheory.Sites.LocallyConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/LocallyConstant.lean) · 15 public theorems · 4 definitions · 592 lines

This module defines locally constant objects in slice categories `Over B` (SGA 4 IX Déf. 2.0) as objects trivialized on a jointly epimorphic covering family `{U j ⟶ B}` with fiber types `I j` allowed to vary with `j`, establishes their pullback stability in any category with pullbacks, universal coproducts, and pullback-stable epimorphisms (and in particular in any Giraud topos), proves invariance under categorical equivalences (including canonical and restricted Yoneda sheaf equivalences), shows that every object in `Type w` over `B` is locally constant, and exhibits a non-locally-constant open subsheaf over the Sierpiński topos `Sheaf (⊥ : GrothendieckTopology Bool) (Type 0)`.

**Main declarations**

- `IsLocallyConstantOver`, `isLocallyConstantOver_iff`, `isLocallyConstantOver_const`, `isLocallyConstantOver_id`, `IsLocallyConstantOver.of_iso`, `IsLocallyConstantOver.pullback`, `IsLocallyConstantOver.pullback_of_giraud`, `isLocallyConstantOver_mapOver_iff_of_equivalence`, `isLocallyConstantOver_giraudCanonicalSheafEquiv_iff`, `isLocallyConstantOver_giraudRestrictedYonedaEquiv_iff`, `isLocallyConstantOver_prod_type`, `isLocallyConstantOver_type`, `sierpinskiTerminalSheaf`, `sierpinskiOpenSheaf`, `sierpinskiOpenHom`, and `not_isLocallyConstantOver_sierpinskiOpenSheaf`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural properties for locally constant objects in slice categories over sites, universal pullback stability, Giraud specialization, equivalence invariance, and examples. (15 declarations; Artin, Grothendieck & Verdier 1972; Mac Lane & Moerdijk 1992; Vistoli 2004)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Vistoli 2004](https://doi.org/10.48550/arxiv.math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


### Cofinal Open Subgroups, the Orbit Site, and Atomic Sheaf Characterization

`PaperLib.CategoryTheory.Sites.OrbitSite.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/OrbitSite/Basic.lean) · 70 public theorems · 17 definitions · 1,211 lines

This module develops the orbit site $(\mathcal{O}_G, J_{\mathrm{at}})$ of a topological group $G$ equipped with a cofinal system $\mathcal{H}$ of open subgroups, together with the right Ore condition, site-equivalence continuity, and equalizer characterization of atomic sheaves:

1. **Cofinal systems of open subgroups (`CategoryTheory.IsCofinalOpenSubgroups`)**: A set $\mathcal{H}$ of subgroups of $G$ consists of open subgroups and refines every open subgroup of $G$, ensuring nonemptiness (`IsCofinalOpenSubgroups.nonempty`), downward directedness under finite intersections (`IsCofinalOpenSubgroups.exists_le_inf`), and refinement under conjugation by group elements (`IsCofinalOpenSubgroups.exists_le_map_conj_inv`).
2. **Orbit category (`CategoryTheory.OrbitObj`)**: Objects are pairs $\langle H, h_H \rangle$ with $H \in \mathcal{H}$ representing the discrete transitive left $G$-sets $G / H$, and morphisms $H \longrightarrow K$ are $G$-equivariant maps $(G / H) \to[G] (G / K)$. The constructor `OrbitObj.ofConj` maps $g \in N_G(H, K)$ (satisfying $g H g^{-1} \le K$) to $x H \mapsto x g^{-1} K$, surjects onto $H \longrightarrow K$ (`OrbitObj.surjective_ofConj`), and satisfies `OrbitObj.ofConj_eq_iff` ($g_1 g_2^{-1} \in K$).
3. **Right Ore condition and atomic topology**: `OrbitObj.rightOreCondition` verifies the right Ore condition on `OrbitObj G ℋ` for any topological group $G$ with cofinal open subgroups $\mathcal{H}$, yielding `OrbitObj.atomicTopology G ℋ`, and `isContinuous_atomic_of_equivalence` shows that any equivalence of right Ore categories induces continuous functors for their atomic topologies.
4. **Atomic sheaf characterization**: For any right Ore category $\mathcal{C}$, `Presieve.isSheaf_atomic_iff` and its bundled counterparts (`Presheaf.isSheaf_atomic_iff_type`, `Presheaf.isSheaf_atomic_iff_addCommGrpCat`, `Presheaf.isSheaf_atomic_iff_ringCat`, `Presheaf.isSheaf_atomic_iff_commRingCat`) characterize sheaves for the atomic topology as presheaves sending every morphism $f : U \to V$ to an injective map whose image consists precisely of sections equalized by all parallel pairs $u, v : W \to U$ with $u \gg f = v \gg f$.
5. **Directed colimits over cofinal open subgroups (`CategoryTheory.OrbitColimit`)**: For any presheaf $P : \mathcal{O}_G^{\mathrm{op}} \to \mathbf{Type}$, `OrbitColimit P` forms the quotient of $\bigsqcup_{H \in \mathcal{H}} P(G/H)$ along inclusion transitions, carries a canonical left $G$-action via `OrbitObj.ofConj g⁻¹`, and for atomic sheaves satisfies $P(G/H) \simeq (\mathrm{colim}\, P)^H$ (`OrbitColimit.fixedPointsEquiv`).

**Main declarations**

- `CategoryTheory.IsCofinalOpenSubgroups`, `CategoryTheory.isCofinalOpenSubgroups_iff`, `CategoryTheory.IsCofinalOpenSubgroups.nonempty`, `CategoryTheory.IsCofinalOpenSubgroups.exists_le_inf`, `CategoryTheory.IsCofinalOpenSubgroups.exists_le_map_conj_inv`, `CategoryTheory.IsCofinalOpenSubgroups.exists_le_conj_mem`, `CategoryTheory.instIsCofinalOpenSubgroupsOpenSubgroups`.
- `CategoryTheory.OrbitObj`, `CategoryTheory.OrbitObj.inclHom`, `CategoryTheory.OrbitObj.ofConj`, `CategoryTheory.OrbitObj.ofConj_eq_iff`, `CategoryTheory.OrbitObj.surjective_ofConj`, `CategoryTheory.OrbitObj.exists_ofConj_eq`, `CategoryTheory.OrbitObj.cosetSmulVal`.
- `CategoryTheory.OrbitObj.rightOreCondition`, `CategoryTheory.OrbitObj.atomicTopology`, `CategoryTheory.OrbitObj.mem_atomicTopology_iff`, `CategoryTheory.isContinuous_atomic_of_equivalence`.
- `CategoryTheory.Presieve.isSheaf_atomic_iff_forall_singleton`, `CategoryTheory.Presieve.isSheaf_atomic_iff`, `CategoryTheory.Presheaf.isSheaf_atomic_iff_type`, `CategoryTheory.Presheaf.isSheaf_atomic_iff_addCommGrpCat`, `CategoryTheory.Presheaf.isSheaf_atomic_iff_ringCat`, `CategoryTheory.Presheaf.isSheaf_atomic_iff_commRingCat`.
- `CategoryTheory.orbitColimitRel`, `CategoryTheory.orbitColimitSetoid`, `CategoryTheory.OrbitColimit`, `CategoryTheory.OrbitColimit.mk`, `CategoryTheory.OrbitColimit.lift`, `CategoryTheory.OrbitColimit.lift₂`, `CategoryTheory.OrbitColimit.const`, `CategoryTheory.OrbitColimit.fixedPointsEquiv`, `CategoryTheory.OrbitColimit.map`.
- `CategoryTheory.sheafOfModulesEquivOfAtomicEquivalence`.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*


### Discrete Skew-Group Modules and Artin's Equivalence on the Orbit Site

`PaperLib.CategoryTheory.Sites.OrbitSite.DiscreteModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/OrbitSite/DiscreteModule.lean) · 61 public theorems · 36 definitions · 1,488 lines

This module develops discrete modules over the skew group ring $A * G$ (`SkewMonoidAlgebra A G`), the category `CategoryTheory.DiscreteSkewModCat` of discrete $AG$-modules, the ring sheaf `CategoryTheory.OrbitSite.ringSheaf` on $(\mathcal{O}_G, J_{\mathrm{at}})$, and Artin's equivalence (`CategoryTheory.discreteSkewModEquivSheafOfModules`) between `DiscreteSkewModCat G A` and `SheafOfModules (OrbitSite.ringSheaf G ℋ A)`:

**Main declarations**

- `CategoryTheory.IsDiscreteSkewModule`, `CategoryTheory.isDiscreteSkewModule_iff`, `SkewMonoidAlgebra.inducedModule`, `SkewMonoidAlgebra.inducedDistribMulAction`, `SkewMonoidAlgebra.moduleOfSemilinear`, `SkewMonoidAlgebra.fixedSubgroup`.
- `CategoryTheory.DiscreteSkewModCat`, `CategoryTheory.OrbitSite.ringSheaf`, `CategoryTheory.SkewOrbitColimit`, `CategoryTheory.discreteSkewModToSheafOfModules`, `CategoryTheory.sheafOfModulesToDiscreteSkewMod`, `CategoryTheory.discreteSkewModEquivSheafOfModules`.
- `CategoryTheory.exists_nontrivial_discreteSkewMod_swap`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Discrete Group Actions, Commutative $G$-Rings, and Structure Sheaves on the Orbit Site

`PaperLib.CategoryTheory.Sites.OrbitSite.DiscreteRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/OrbitSite/DiscreteRing.lean) · 53 public theorems · 24 definitions · 1,241 lines

This module develops discrete group actions (`CategoryTheory.IsDiscreteAction`), commutative-ring directed colimits over cofinal open subgroups (`CategoryTheory.CommRingOrbitColimit`), the category `CategoryTheory.DiscreteCommRingCat` of commutative rings with discrete semiring $G$-actions, and Artin's equivalence (`CategoryTheory.discreteCommRingEquivSheaf`) between `DiscreteCommRingCat G` and sheaves of commutative rings on $(\mathcal{O}_G, J_{\mathrm{at}})$:

1. **Discrete group actions (`CategoryTheory.IsDiscreteAction`)**: An action of a topological group $G$ on $A$ is discrete when every stabilizer $\mathrm{Stab}_G(a)$ is open in $G$, equivalently (when $A$ has the discrete topology and $G$ is a topological group) when the action map $G \times A \to A$ is continuous (`CategoryTheory.isDiscreteAction_iff_continuous`).
2. **Commutative-ring colimits over cofinal open subgroups**: `CommRingOrbitColimit ℱ` equips `OrbitColimit (ℱ ⋙ forget CommRingCat)` with a commutative ring structure and a discrete `MulSemiringAction` of $G$, satisfying $\mathcal{F}(G/H) \hookrightarrow (\mathrm{colim}\, \mathcal{F})^H$ as an equality when $\mathcal{F}$ is a sheaf for `OrbitObj.atomicTopology`.
3. **Artin's equivalence for discrete commutative $G$-rings**: The forward functor `discreteCommRingToSheaf` sends $A$ to $G/H \mapsto A^H$, the backward functor `sheafToDiscreteCommRing` takes the directed colimit $\varinjlim_{H \in \mathcal{H}} \mathcal{F}(G/H)$, and `discreteCommRingUnitIso` and `discreteCommRingCounitIso` assemble into `discreteCommRingEquivSheaf`.
4. **Non-vacuity witness**: Coordinate swap on $\mathbb{Z} \times \mathbb{Z}$ under $\mathrm{Multiplicative}(\mathbb{Z}/2\mathbb{Z})$ gives a nontrivial `DiscreteCommRingCat` object (`SwapIntPair`) with strictly smaller fixed subring at $\top$ than at $\bot$ (`exists_nontrivial_discreteCommRing_swap`).

**Main declarations**

- `CategoryTheory.IsDiscreteAction`, `CategoryTheory.isDiscreteAction_iff`, `CategoryTheory.isDiscreteAction_iff_continuousSMul`, `CategoryTheory.isDiscreteAction_iff_continuous`, `CategoryTheory.IsDiscreteAction.exists_le_stabilizer`, `CategoryTheory.IsDiscreteAction.exists_mem_fixedPoints`, `CategoryTheory.OrbitColimit.instIsDiscreteAction`.
- `CategoryTheory.CommRingOrbitColimit`.
- `CategoryTheory.DiscreteCommRingCat`, `CategoryTheory.OrbitSite.commRingPresheaf`, `CategoryTheory.OrbitSite.commRingSheaf`, `CategoryTheory.discreteCommRingToSheaf`, `CategoryTheory.sheafToDiscreteCommRing`, `CategoryTheory.discreteCommRingEquivSheaf`.
- `CategoryTheory.SwapIntPair`, `CategoryTheory.exists_nontrivial_discreteCommRing_swap`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Johnstone's Essential Presheaf Characterization of Rigid Grothendieck Topologies

`PaperLib.CategoryTheory.Sites.RigidTopology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/RigidTopology/Basic.lean) · 23 public theorems · 16 definitions · 738 lines

This PaperLib module bridges rigid Grothendieck topologies and Grothendieck--Tierney subtoposes to establish Johnstone's characterization of rigid topologies on idempotent-complete (Cauchy-complete) small sites, proved under standard Lean axioms, together with a sharpness counterexample on the two-element monoid with zero `SingleObj (WithZero Unit)`:

1. **Essential presheaf geometric embeddings from full embeddings**: for any fully faithful functor `φ : D ⥤ C` between small categories in the same universe, `CategoryTheory.Functor.FullyFaithful.presheafGeometricEmbedding` packages precomposition along `φ.op` and right Kan extension `φ.op.ran` into an essential geometric embedding `(Dᵒᵖ ⥤ Type u) ↪ (Cᵒᵖ ⥤ Type u)` whose essential-image subtopos is an essential presheaf subtopos and whose induced Grothendieck topology consists of the sieves containing all morphisms out of objects in the image of `φ` (`mem_inducedTopology_presheafGeometricEmbedding_iff`), making the induced topology rigid with every `φ.obj d` irreducible.
2. **Necessity on arbitrary small sites**: when `J` is a rigid Grothendieck topology on a small category `C`, `CategoryTheory.GrothendieckTopology.IsRigid.isEssential_toGeometricEmbedding`, `CategoryTheory.GrothendieckTopology.IsRigid.isEssential_toSubtopos`, and `CategoryTheory.GrothendieckTopology.IsRigid.isEssentialPresheaf_toSubtopos` show that `J.toSubtopos` is an essential presheaf subtopos of `Cᵒᵖ ⥤ Type u`.
3. **Johnstone's characterization on Cauchy-complete sites**: when `C` is idempotent-complete (`[IsIdempotentComplete C]`), any essential geometric embedding `(Dᵒᵖ ⥤ Type u) ↪ (Cᵒᵖ ⥤ Type u)` has inverse image naturally isomorphic to precomposition along `φ.op` for a fully faithful functor `φ : D ⥤ C` (`CategoryTheory.GeometricEmbedding.IsEssential.exists_fullyFaithful_iso_whiskeringLeft`), yielding `CategoryTheory.GrothendieckTopology.isRigid_of_isEssentialPresheaf_toSubtopos` and the full equivalence `CategoryTheory.GrothendieckTopology.isRigid_iff_isEssentialPresheaf_toSubtopos`.
4. **Sharpness of `[IsIdempotentComplete C]`**: `SingleObj (WithZero Unit)` is not idempotent-complete (`CategoryTheory.not_isIdempotentComplete_singleObj_withZero_unit`), and the Grothendieck topology `CategoryTheory.GrothendieckTopology.withZeroUnitTopology` corresponding to fixed points of the non-split zero idempotent cuts out an essential presheaf subtopos equivalent to `(Discrete Unit)ᵒᵖ ⥤ Type 0` (`isEssentialPresheaf_withZeroUnitTopology`) while failing to be rigid (`not_isRigid_withZeroUnitTopology`).

**Main definitions**

- `CategoryTheory.Functor.FullyFaithful.presheafGeometricEmbedding`: the essential geometric embedding `(Dᵒᵖ ⥤ Type u) ↪ (Cᵒᵖ ⥤ Type u)` induced by a fully faithful functor `φ : D ⥤ C`, with inverse image `(Functor.whiskeringLeft Dᵒᵖ Cᵒᵖ (Type u)).obj φ.op` and direct image `φ.op.ran`.
- `CategoryTheory.GrothendieckTopology.withZeroUnitTopology`: the Grothendieck topology on the one-object category `SingleObj (WithZero Unit)` whose covering sieves are those containing the zero endomorphism `0`.

**Main results**

- `CategoryTheory.GeometricEmbedding.inducedTopology_eq_of_iso_inverseImage`, `CategoryTheory.GeometricEmbedding.inducedTopology_ofEquivalence_comp`, `CategoryTheory.GeometricEmbedding.toSubtopos_inducedTopology_eq_essImageSubtopos`: invariance of `inducedTopology` under natural isomorphism of inverse images and precomposition with categorical equivalences, and identification of `f.inducedTopology.toSubtopos` with `f.essImageSubtopos`.
- `CategoryTheory.Functor.FullyFaithful.presheafGeometricEmbedding_inverseImage`, `CategoryTheory.Functor.FullyFaithful.presheafGeometricEmbedding_directImage`, `CategoryTheory.Functor.FullyFaithful.presheafGeometricEmbedding_adj`, `CategoryTheory.Functor.FullyFaithful.isEssential_presheafGeometricEmbedding`, `CategoryTheory.Functor.FullyFaithful.isEssentialPresheaf_essImageSubtopos`, `CategoryTheory.Functor.FullyFaithful.mem_inducedTopology_presheafGeometricEmbedding_iff`, `CategoryTheory.Functor.FullyFaithful.isIrreducible_inducedTopology_obj`, `CategoryTheory.Functor.FullyFaithful.isRigid_inducedTopology_presheafGeometricEmbedding`: the geometric embedding induced by a fully faithful functor `φ : D ⥤ C` is essential, cuts out an essential presheaf subtopos, and induces a rigid topology in which every `φ.obj d` is irreducible.
- `CategoryTheory.GrothendieckTopology.IsRigid.isEssential_toGeometricEmbedding`, `CategoryTheory.GrothendieckTopology.IsRigid.isEssential_toSubtopos`, `CategoryTheory.GrothendieckTopology.IsRigid.isEssentialPresheaf_toSubtopos`: every rigid Grothendieck topology on a small category defines an essential presheaf subtopos.
- `CategoryTheory.GeometricEmbedding.IsEssential.exists_fullyFaithful_iso_whiskeringLeft`: on a Cauchy-complete small category `C`, every essential geometric embedding `(Dᵒᵖ ⥤ Type u) ↪ (Cᵒᵖ ⥤ Type u)` has inverse image naturally isomorphic to precomposition along `φ.op` for a fully faithful functor `φ : D ⥤ C`.
- `CategoryTheory.GrothendieckTopology.isRigid_of_isEssentialPresheaf_toSubtopos`, `CategoryTheory.GrothendieckTopology.isRigid_iff_isEssentialPresheaf_toSubtopos`: Johnstone's characterization that on a Cauchy-complete small category `C`, `J.IsRigid` holds if and only if `J.toSubtopos.IsEssentialPresheaf`.
- `CategoryTheory.not_isIdempotentComplete_singleObj_withZero_unit`, `CategoryTheory.GrothendieckTopology.withZeroUnitTopology_def`, `CategoryTheory.GrothendieckTopology.mem_withZeroUnitTopology_iff`, `CategoryTheory.GrothendieckTopology.isEssentialPresheaf_withZeroUnitTopology`, `CategoryTheory.GrothendieckTopology.not_isRigid_withZeroUnitTopology`, `CategoryTheory.GrothendieckTopology.exists_isEssentialPresheaf_not_isRigid_withZero_unit`: sharpness counterexample showing `[IsIdempotentComplete C]` cannot be dropped.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*


### Irreducible Objects, Rigid Grothendieck Topologies, Comparison, and Karoubi Morita Equivalence

`PaperLib.CategoryTheory.Sites.RigidTopology.Irreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/RigidTopology/Irreducible.lean) · 53 public theorems · 16 definitions · 769 lines

This module develops $J$-irreducible objects and rigid Grothendieck topologies on arbitrary sites directly on Mathlib's `Sieve`, `GrothendieckTopology`, `ObjectProperty`, `IsDenseSubsite`, `Sheaf`, and `Idempotents.Karoubi` infrastructure, proved under standard Lean axioms.

**Main definitions**

- `CategoryTheory.GrothendieckTopology.IsIrreducible`, `CategoryTheory.GrothendieckTopology.irreducibleProp`, `CategoryTheory.GrothendieckTopology.instIsClosedUnderIsomorphismsIrreducibleProp`, `CategoryTheory.GrothendieckTopology.irreducibleSieve`: $J$-irreducible objects, the isomorphism-closed full-subcategory property, and the sieve generated by morphisms from $J$-irreducible objects.
- `CategoryTheory.GrothendieckTopology.IsRigid`: rigidity predicate requiring `J.irreducibleSieve X ∈ J X` for every `X : C`.
- `CategoryTheory.GrothendieckTopology.IsRigid.sheafEquivPresheafIrreducible`, `CategoryTheory.GrothendieckTopology.IsRigid.sheafEquivPresheafIrreducibleFunctorIso`, `CategoryTheory.GrothendieckTopology.IsRigid.sheafEquivPresheafIrreducibleInverseIso`, `CategoryTheory.GrothendieckTopology.IsRigid.presheafToSheafCompEquivIsoWhiskeringLeft`, `CategoryTheory.GrothendieckTopology.IsRigid.presheafToSheafIsoWhiskeringLeftCompInverse`, `CategoryTheory.GrothendieckTopology.IsRigid.lanAdjunctionPresheafToSheaf`: comparison equivalence and Kan-extension adjunctions for sheaves on a rigid small site.
- `CategoryTheory.Idempotents.instIsIdempotentCompleteOfHasEqualizers`, `CategoryTheory.Idempotents.Karoubi.opFunctor`, `CategoryTheory.Idempotents.Karoubi.opInverse`, `CategoryTheory.Idempotents.Karoubi.opEquivalence`, `CategoryTheory.Idempotents.Karoubi.instIsEquivalenceWhiskeringLeftToKaroubiOp`, `CategoryTheory.Idempotents.Karoubi.presheafEquivalence`: opposite Karoubi equivalence, Karoubi Morita equivalence of presheaf categories, and non-instance compatibility aliases.

**Main results**

- `CategoryTheory.GrothendieckTopology.isIrreducible_def`, `CategoryTheory.GrothendieckTopology.isIrreducible_iff`, `CategoryTheory.GrothendieckTopology.IsIrreducible.id_mem`, `CategoryTheory.GrothendieckTopology.isIrreducible_iff_forall_id_mem`, `CategoryTheory.GrothendieckTopology.IsIrreducible.bot_notMem`, `CategoryTheory.GrothendieckTopology.IsIrreducible.of_le`, `CategoryTheory.GrothendieckTopology.IsIrreducible.of_iso`, `CategoryTheory.GrothendieckTopology.isIrreducible_iff_of_iso`, `CategoryTheory.GrothendieckTopology.isIrreducible_bot`, `CategoryTheory.GrothendieckTopology.not_isIrreducible_top`, `CategoryTheory.GrothendieckTopology.irreducibleProp_def`, `CategoryTheory.GrothendieckTopology.irreducibleProp_iff`, `CategoryTheory.GrothendieckTopology.irreducibleSieve_def`, `CategoryTheory.GrothendieckTopology.mem_irreducibleSieve_iff`, `CategoryTheory.GrothendieckTopology.coverByImage_irreducibleProp_ι`, `CategoryTheory.GrothendieckTopology.irreducibleSieve_eq_top_of_isIrreducible`, `CategoryTheory.GrothendieckTopology.irreducibleSieve_eq_bot_of_forall_not_isIrreducible`: characterization, permanence, boundary values, and extreme sieves of $J$-irreducible objects.
- `CategoryTheory.GrothendieckTopology.isRigid_def`, `CategoryTheory.GrothendieckTopology.isRigid_iff`, `CategoryTheory.GrothendieckTopology.isRigid_iff_isCoverDense`, `CategoryTheory.GrothendieckTopology.IsRigid.isCoverDense`, `CategoryTheory.GrothendieckTopology.isRigid_bot`, `CategoryTheory.GrothendieckTopology.isRigid_top`, `CategoryTheory.GrothendieckTopology.not_isRigid_of_isConsistent_of_forall_not_isIrreducible`, `CategoryTheory.GrothendieckTopology.isIrreducible_iff_of_equivalence`, `CategoryTheory.GrothendieckTopology.isRigid_iff_of_equivalence`, `CategoryTheory.GrothendieckTopology.isIrreducible_inducedTopology_iff_of_equivalence`, `CategoryTheory.GrothendieckTopology.isRigid_inducedTopology_iff_of_equivalence`, `CategoryTheory.GrothendieckTopology.isRigid_inverse_inducedTopology_iff`: cover-density characterization, extreme topologies, non-rigidity obstruction, and invariance under site equivalences.
- `CategoryTheory.GrothendieckTopology.isIrreducible_dense_iff_forall_isSplitEpi`, `CategoryTheory.GrothendieckTopology.not_isRigid_dense_of_forall_exists_not_isSplitEpi`: split-epimorphism characterization of `dense`-irreducible objects and non-rigidity criterion.
- `CategoryTheory.GrothendieckTopology.restrictedTopology_irreducibleProp_ι`, `CategoryTheory.GrothendieckTopology.inducedTopology_irreducibleProp_ι`, `CategoryTheory.GrothendieckTopology.IsRigid.isDenseSubsite_irreducibleProp_ι`, `CategoryTheory.GrothendieckTopology.IsRigid.sheafEquivPresheafIrreducible_functor_obj`, `CategoryTheory.GrothendieckTopology.IsRigid.sheafEquivPresheafIrreducible_functor_map`, `CategoryTheory.GrothendieckTopology.IsRigid.isRightAdjoint_presheafToSheaf`: triviality of the induced topology on `J`-irreducible objects, dense-subsite inclusion, comparison action, and right-adjointness of sheafification.
- `CategoryTheory.Idempotents.isIdempotentComplete_of_hasEqualizers`, `CategoryTheory.Idempotents.Karoubi.toKaroubi_op_comp_opInverse`, `CategoryTheory.Idempotents.Karoubi.isEquivalence_whiskeringLeft_toKaroubi_op`, `CategoryTheory.Idempotents.Karoubi.presheafEquivalence_functor`, `CategoryTheory.Idempotents.Karoubi.presheafEquivalence_functor_obj`, `CategoryTheory.Idempotents.Karoubi.presheafEquivalence_functor_map`: idempotent completeness from equalizers, Karoubi functor-category equivalence, and presheaf equivalence action.
- `CategoryTheory.GrothendieckTopology.forall_exists_not_isSplitEpi_orderDual_nat`, `CategoryTheory.GrothendieckTopology.not_isIrreducible_dense_orderDual_nat`, `CategoryTheory.GrothendieckTopology.not_isRigid_dense_orderDual_nat`, `CategoryTheory.GrothendieckTopology.bot_lt_dense_orderDual_nat`, `CategoryTheory.GrothendieckTopology.bot_ne_dense_orderDual_nat`, `CategoryTheory.GrothendieckTopology.exists_isConsistent_not_isRigid_orderDual_nat`, `CategoryTheory.GrothendieckTopology.isIrreducible_dense_finTwo_zero`, `CategoryTheory.GrothendieckTopology.not_isIrreducible_dense_finTwo_one`, `CategoryTheory.GrothendieckTopology.isRigid_dense_finTwo`, `CategoryTheory.GrothendieckTopology.exists_isRigid_and_bot_lt_and_lt_top_finTwo`: `[Nontrivial]` separation witnesses on `ℕᵒᵈ` and `Fin 2`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Caramello 2018](https://doi.org/10.1093/oso/9780198758914.001.0001), *Theories, Sites, Toposes: Relating and studying mathematical theories through topos-theoretic 'bridges'*


### Geometric Embeddings, Subtoposes, and the Grothendieck–Tierney Bijection

`PaperLib.CategoryTheory.Sites.RigidTopology.Subtopos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/RigidTopology/Subtopos.lean) · 79 public theorems · 31 definitions · 1,200 lines

This module develops geometric embeddings between categories, the poset of subtoposes of a category, essentiality and presheaf-topos predicates, permanence across chains, equivalences, and slice categories, and the Grothendieck–Tierney order anti-isomorphism between subtoposes of a presheaf category `Cᵒᵖ ⥤ Type u` and Grothendieck topologies on a small category `C`, proved under standard Lean axioms:

1. **Geometric embeddings and essentiality**: `GeometricEmbedding T E` packages a finite-limit-preserving inverse image functor `E ⥤ T` left adjoint to a fully faithful direct image functor `T ⥤ E`, with equivalence, identity, and composition constructors (`GeometricEmbedding.ofEquivalence`, `GeometricEmbedding.id`, `GeometricEmbedding.comp`) and essentiality (`GeometricEmbedding.IsEssential`, i.e.\ `f.inverseImage.IsRightAdjoint`).
2. **Subtoposes and presheaf toposes**: `ObjectProperty.IsSubtopos` and `Subtopos E` organize replete full reflective subcategories with left-exact reflectors under objectwise inclusion, together with `Subtopos.IsEssential`, `IsPresheafTopos`, and `Subtopos.IsEssentialPresheaf`.
3. **Chain descent, essential image correspondence, equivalence transport, and slices**: `GeometricEmbedding.IsEssential.of_comp` descends essentiality along composite embeddings, yielding `Subtopos.isEssential_restrict_of_le` and `Subtopos.isEssentialPresheaf_restrict_of_le` on restricted subtoposes `Subtopos.restrict`; `GeometricEmbedding.essImageSubtopos` and `GeometricEmbedding.mapSubtopos` identify and push forward essential-image subtoposes; `Equivalence.subtoposOrderIso` transports subtoposes across equivalences; and `GeometricEmbedding.over` lifts geometric embeddings to slice categories `Over A`.
4. **Grothendieck–Tierney bijection on presheaf categories**: for a small category `C`, `GeometricEmbedding.inducedTopology` defines the Grothendieck topology inverting sieve inclusions `S.functorInclusion` under `f.inverseImage`, `GeometricEmbedding.essImage_iff_isSheaf_inducedTopology` identifies `f.directImage.essImage` with `f.inducedTopology`-sheaves, and `Subtopos.orderIsoGrothendieckTopologyOp C` establishes `Subtopos (Cᵒᵖ ⥤ Type u) ≃o (GrothendieckTopology C)ᵒᵈ`.

**Main definitions**

- `CategoryTheory.GeometricEmbedding`, `CategoryTheory.GeometricEmbedding.ofEquivalence`, `CategoryTheory.GeometricEmbedding.id`, `CategoryTheory.GeometricEmbedding.comp`, `CategoryTheory.GeometricEmbedding.IsEssential`: geometric embeddings, basic constructors, and essentiality (`f.inverseImage.IsRightAdjoint`).
- `CategoryTheory.ObjectProperty.IsSubtopos`, `CategoryTheory.Subtopos`, `CategoryTheory.Subtopos.reflector`, `CategoryTheory.Subtopos.adj`, `CategoryTheory.Subtopos.toGeometricEmbedding`, `CategoryTheory.Subtopos.IsEssential`: subtoposes of a category, chosen left-exact reflectors, canonical embeddings, and essentiality.
- `CategoryTheory.IsPresheafTopos`, `CategoryTheory.Subtopos.IsEssentialPresheaf`: presheaf topos and essential presheaf subtopos predicates.
- `CategoryTheory.Subtopos.restrict`, `CategoryTheory.Subtopos.equivRestrict`, `CategoryTheory.GeometricEmbedding.essImageSubtopos`, `CategoryTheory.GeometricEmbedding.equivEssImageSubtopos`, `CategoryTheory.GeometricEmbedding.mapSubtopos`, `CategoryTheory.Equivalence.subtoposOrderIso`, `CategoryTheory.GeometricEmbedding.over`: subtopos restriction, essential-image subtoposes, pushforwards, equivalence transport, and slice geometric embeddings.
- `CategoryTheory.GeometricEmbedding.inducedTopology`, `CategoryTheory.GeometricEmbedding.equivSheafInducedTopology`, `CategoryTheory.GrothendieckTopology.toSubtopos`, `CategoryTheory.GrothendieckTopology.toGeometricEmbedding`, `CategoryTheory.Subtopos.orderIsoGrothendieckTopologyOp`: induced Grothendieck topologies, sheaf subtoposes, and the Grothendieck–Tierney order isomorphism.

**Main results**

- `CategoryTheory.Subtopos.isEssential_iff_forall_adj`, `CategoryTheory.Subtopos.IsEssential.of_adj`, `CategoryTheory.Subtopos.IsEssential.top`: reflector-independence of `Subtopos.IsEssential` and essentiality of the maximal subtopos `⊤`.
- `CategoryTheory.GeometricEmbedding.IsEssential.of_comp`, `CategoryTheory.Subtopos.equivRestrict`, `CategoryTheory.Subtopos.isEssential_restrict_of_le`, `CategoryTheory.Subtopos.isEssentialPresheaf_restrict_of_le`: essentiality descent along composite geometric embeddings and preservation under subtopos restriction.
- `CategoryTheory.GeometricEmbedding.isSubtopos_essImage`, `CategoryTheory.GeometricEmbedding.equivEssImageSubtopos`, `CategoryTheory.GeometricEmbedding.isEssential_essImageSubtopos_iff`, `CategoryTheory.GeometricEmbedding.isPresheafTopos_essImageSubtopos_iff`, `CategoryTheory.GeometricEmbedding.isEssentialPresheaf_essImageSubtopos_iff`, `CategoryTheory.GeometricEmbedding.mapSubtopos_mono`, `CategoryTheory.GeometricEmbedding.isEssential_of_mapSubtopos`, `CategoryTheory.GeometricEmbedding.isEssentialPresheaf_of_mapSubtopos`: essential-image subtopos correspondence and reflection of essentiality along pushforwards.
- `CategoryTheory.Equivalence.isEssential_subtoposOrderIso_iff`, `CategoryTheory.Equivalence.isPresheafTopos_subtoposOrderIso_iff`, `CategoryTheory.Equivalence.isEssentialPresheaf_subtoposOrderIso_iff`: invariance of essentiality and presheaf-topos status under equivalence transport.
- `CategoryTheory.GeometricEmbedding.isIso_map_functorInclusion_iff`, `CategoryTheory.GeometricEmbedding.essImage_iff_isSheaf_inducedTopology`, `CategoryTheory.GeometricEmbedding.equivSheafInducedTopology`, `CategoryTheory.GrothendieckTopology.isClosedUnderIsomorphisms_isSheaf`, `CategoryTheory.GrothendieckTopology.instIsClosedUnderIsomorphismsIsSheaf`, `CategoryTheory.GrothendieckTopology.inducedTopology_toGeometricEmbedding`, `CategoryTheory.GrothendieckTopology.inducedTopology_toSubtopos`, `CategoryTheory.GrothendieckTopology.le_iff_toSubtopos_le`, `CategoryTheory.Subtopos.toSubtopos_inducedTopology`, `CategoryTheory.Subtopos.instNontrivialPresheaf`, `CategoryTheory.Subtopos.nontrivial_finTwo`, `CategoryTheory.Subtopos.instNontrivialFinTwo`: replete closure of `J`-sheaves, sheaf characterization of the essential image, round-trip identities, order reversal, and nontriviality of `Subtopos (Cᵒᵖ ⥤ Type u)`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Caramello 2018](https://doi.org/10.1093/oso/9780198758914.001.0001), *Theories, Sites, Toposes: Relating and studying mathematical theories through topos-theoretic 'bridges'*


### Very Concrete Categories and Ringed Sites

`PaperLib.CategoryTheory.Sites.RingedSite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/RingedSite.lean) · 26 public theorems · 13 definitions · 527 lines

This module develops very concrete categories (`CategoryTheory.VeryConcreteCategory`), ringed sites (`CategoryTheory.RingedSite`), morphisms of ringed sites (`CategoryTheory.RingedSite.Hom`), the induced pushforward--pullback adjunction on categories of sheaves of modules over ringed sites, and concrete positive and negative witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.VeryConcreteCategory`: a category equipped with a faithful, conservative forgetful functor to `Type v` preserving `v`-small limits and `v`-small filtered colimits, together with canonical instances for `Type v`, `AddCommGrpCat.{v}`, `CommRingCat.{v}`, and `ModuleCat.{v} R`.
- `CategoryTheory.RingedSite`: a category `C` equipped with a Grothendieck topology `topology` and a structure sheaf `struct` of commutative rings.
- `CategoryTheory.RingedSite.toRingCatSheaf` and `CategoryTheory.RingedSite.Module`: the underlying sheaf of rings and the category of sheaves of modules over a ringed site.
- `CategoryTheory.RingedSite.Hom` and `CategoryTheory.RingedSite.instCategoryRingedSite`: morphisms of ringed sites and their category structure.
- `CategoryTheory.RingedSite.Hom.pushforward`, `CategoryTheory.RingedSite.Hom.pullback`, and `CategoryTheory.RingedSite.Hom.pullbackPushforwardAdjunction`: pushforward, pullback, and the pullback--pushforward adjunction on sheaves of modules along a morphism of ringed sites.
- `CategoryTheory.RingedSite.point`: the point ringed site associated to a commutative ring.

**Main results**

- `CategoryTheory.instVeryConcreteCategoryType`, `CategoryTheory.instVeryConcreteCategoryAddCommGrpCat`, `CategoryTheory.instVeryConcreteCategoryCommRingCat`, `CategoryTheory.instVeryConcreteCategoryModuleCat`: standard algebraic categories are very concrete.
- `CategoryTheory.not_reflectsIsomorphisms_forget_topCat`: for every universe `u`, the forgetful functor `TopCat.{u} ⥤ Type u` does not reflect isomorphisms.
- `CategoryTheory.instHasSheafComposeForget₂RingCat`: postcomposition with `forget₂ CommRingCat.{w} RingCat.{w}` preserves sheaves on every ringed site.
- `CategoryTheory.RingedSite.Hom.instIsRightAdjointPushforward`: for `w`-small ringed sites, module pushforward along any morphism of ringed sites is a right adjoint.
- `CategoryTheory.RingedSite.pointIntModuleAbelian`: the category of sheaves of modules over `RingedSite.point.{0} ℤ` is abelian.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0070714), *Théorie des Topos et Cohomologie Etale des Schémas (SGA 4), Tome 2*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Subpresheaf Nuclei, Frames of Subsheaves, and Categorical Subobjects

`PaperLib.CategoryTheory.Sites.SubsheafLattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/SubsheafLattice/Basic.lean) · 64 public theorems · 10 definitions · 728 lines

This module extends sieve closure from representable presheaves to arbitrary presheaves `F : Cᵒᵖ ⥤ Type w` and constructs the frame of `J`-closed subpresheaves, identifying it with subsheaves and categorical `Subobject`s when `F` is a `J`-sheaf:

- **Unconditional frame nucleus on `Subfunctor F` and `Subfunctor.ClosedSubfunctor J F`**: without assuming `F` is a sheaf or `J`-separated, `Subfunctor.sheafify J` is inflationary, monotone (`Subfunctor.sheafify_mono`), idempotent (`Subfunctor.sheafify_idem`), and preserves `⊤` and binary `⊓` (`Subfunctor.sheafify_top`, `Subfunctor.sheafify_inf`), assembling into `Subfunctor.closureOperator J F`. Closedness (`Subfunctor.IsClosed J`) is stable under `⊤`, `⊓`, `sInf`, and Heyting implication (`Subfunctor.IsClosed.himp`), making `Subfunctor.ClosedSubfunctor J F` an `Order.Frame` with Galois insertion `Subfunctor.giSheafify J F` and surjective frame homomorphism `Subfunctor.sheafifyFrameHom J F`. Under `GrothendieckTopology.dense`, `Subfunctor.ClosedSubfunctor` is a `CompleteBooleanAlgebra` (`Subfunctor.ClosedSubfunctor.instCompleteBooleanAlgebraDense`).
- **Subsheaves, categorical `Subobject`s, and Yoneda compatibility**: for a `J`-sheaf `F`, `Subfunctor.isClosed_iff_isSheaf` equates `G.IsClosed J` with `Presieve.IsSheaf J G.toFunctor`. At arbitrary universe `w`, `Sheaf.mono_iff_mono_hom` shows that `sheafToPresheaf J (Type w)` preserves and reflects monomorphisms without `HasSheafify`, yielding `Subfunctor.ClosedSubfunctor.orderIsoSubobjectSheaf ℱ : Subfunctor.ClosedSubfunctor J ℱ.obj ≃o Subobject ℱ`. On `yoneda.obj X`, `Sieve.orderIsoSubfunctorYoneda_close` intertwines `J.close` with `Subfunctor.sheafify J` and restricts to `GrothendieckTopology.ClosedSieve.orderIsoClosedSubfunctorYoneda J X`.

**Main declarations**

- `CategoryTheory.Subfunctor.mem_sheafify_iff`, `CategoryTheory.Subfunctor.pullback_sieveOfSection`, `CategoryTheory.Subfunctor.sieveOfSection_top`, `CategoryTheory.Subfunctor.sieveOfSection_inf`, `CategoryTheory.Subfunctor.sheafify_mono`, `CategoryTheory.Subfunctor.sheafify_idem`, `CategoryTheory.Subfunctor.sheafify_top`, `CategoryTheory.Subfunctor.sheafify_inf`, `CategoryTheory.Subfunctor.closureOperator`: unconditional frame-nucleus laws on `Subfunctor F`.
- `CategoryTheory.Subfunctor.IsClosed`, `CategoryTheory.Subfunctor.IsClosed.himp`, `CategoryTheory.Subfunctor.ClosedSubfunctor`, `CategoryTheory.Subfunctor.ClosedSubfunctor.instFrame`, `CategoryTheory.Subfunctor.giSheafify`, `CategoryTheory.Subfunctor.sheafifyFrameHom`, `CategoryTheory.Subfunctor.sheafifyFrameHom_surjective`, `CategoryTheory.Subfunctor.ClosedSubfunctor.instCompleteBooleanAlgebraDense`: `J`-closed subpresheaves, frame structure, surjective sheafification `FrameHom`, and dense Booleanity.
- `CategoryTheory.Subfunctor.isClosed_iff_isSheaf`, `CategoryTheory.Sheaf.mono_iff_mono_hom`, `CategoryTheory.Subfunctor.ClosedSubfunctor.orderIsoSubobjectSheaf`, `CategoryTheory.Sieve.orderIsoSubfunctorYoneda_close`, `CategoryTheory.GrothendieckTopology.ClosedSieve.orderIsoClosedSubfunctorYoneda`: subsheaves, categorical `Subobject`s in `Sheaf J (Type w)`, and representable compatibility.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; Borceux 1994, *Handbook of Categorical Algebra: Volume 3, Sheaf Theory*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Open and Closed Complementary Grothendieck Topologies of a Subterminal Presheaf

`PaperLib.CategoryTheory.Sites.SubsheafLattice.OpenClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/SubsheafLattice/OpenClosed.lean) · 23 public theorems · 6 definitions · 487 lines

This module develops the Artin–Grothendieck open and closed complementary Grothendieck topologies associated to a subterminal presheaf `U : Subfunctor ((Functor.const Cᵒᵖ).obj PUnit)`:

- **Pullback-invariant subterminal sieves**: `PaperLib.CategoryTheory.Subfunctor.subterminalSieve` associates to each object `X : C` the sieve of arrows `f : Y ⟶ X` with `PUnit.unit ∈ U.obj (op Y)`, satisfying `(subterminalSieve U X).pullback u = subterminalSieve U W`.
- **Open and closed Grothendieck topologies and closure formulas**: `PaperLib.CategoryTheory.GrothendieckTopology.openOfSubterminal` and `PaperLib.CategoryTheory.GrothendieckTopology.closedOfSubterminal` have explicit closures `subterminalSieve U X ⇨ S` and `subterminalSieve U X ⊔ S`, and their joins with any `J : GrothendieckTopology C` have explicit closures `subterminalSieve U X ⇨ J.close S` and `J.close (subterminalSieve U X ⊔ S)`.
- **Artin–Grothendieck complementary meet and join identities and `Fin 2` separation**: `(J ⊔ openOfSubterminal U) ⊓ (J ⊔ closedOfSubterminal U) = J` for every `J` and `U`, specializing to `openOfSubterminal U ⊓ closedOfSubterminal U = ⊥`, together with the complementary join `openOfSubterminal U ⊔ closedOfSubterminal U = ⊤`. On `Fin 2`, `PaperLib.CategoryTheory.Subfunctor.finTwoBotSubterminal` produces four pairwise distinct Grothendieck topologies `⊥`, `openOfSubterminal U`, `closedOfSubterminal U`, `⊤`.

**Main definitions**

- `PaperLib.CategoryTheory.Subfunctor.subterminalSieve`: pullback-invariant sieve on `X` associated to a subterminal presheaf `U`.
- `PaperLib.CategoryTheory.GrothendieckTopology.openOfSubterminal`, `PaperLib.CategoryTheory.GrothendieckTopology.closedOfSubterminal`: open and closed Grothendieck topologies associated to a subterminal presheaf `U`.
- `PaperLib.CategoryTheory.Subfunctor.finTwoBotSubterminal`: canonical nontrivial subterminal presheaf on the walking arrow category `Fin 2`.

**Main results**

- `PaperLib.CategoryTheory.Subfunctor.subterminalSieve_apply`, `PaperLib.CategoryTheory.Subfunctor.pullback_subterminalSieve`, `PaperLib.CategoryTheory.Subfunctor.subterminalSieve_eq_top_of_mem`, `PaperLib.CategoryTheory.Subfunctor.subterminalSieve_top`, `PaperLib.CategoryTheory.Subfunctor.subterminalSieve_bot`: membership, pullback invariance, and extremal evaluations of `subterminalSieve`.
- `PaperLib.CategoryTheory.GrothendieckTopology.mem_openOfSubterminal_iff`, `PaperLib.CategoryTheory.GrothendieckTopology.mem_closedOfSubterminal_iff`: covering criteria for `openOfSubterminal U` and `closedOfSubterminal U`.
- `PaperLib.CategoryTheory.GrothendieckTopology.close_openOfSubterminal`, `PaperLib.CategoryTheory.GrothendieckTopology.close_closedOfSubterminal`, `PaperLib.CategoryTheory.GrothendieckTopology.close_sup_openOfSubterminal`, `PaperLib.CategoryTheory.GrothendieckTopology.close_sup_closedOfSubterminal`: explicit universal closure formulas for `openOfSubterminal U`, `closedOfSubterminal U`, and their joins with `J`.
- `PaperLib.CategoryTheory.GrothendieckTopology.openOfSubterminal_top`, `PaperLib.CategoryTheory.GrothendieckTopology.openOfSubterminal_bot`, `PaperLib.CategoryTheory.GrothendieckTopology.closedOfSubterminal_top`, `PaperLib.CategoryTheory.GrothendieckTopology.closedOfSubterminal_bot`: extremal evaluations of `openOfSubterminal` and `closedOfSubterminal`.
- `PaperLib.CategoryTheory.GrothendieckTopology.sup_openOfSubterminal_inf_sup_closedOfSubterminal`, `PaperLib.CategoryTheory.GrothendieckTopology.openOfSubterminal_inf_closedOfSubterminal`, `PaperLib.CategoryTheory.GrothendieckTopology.openOfSubterminal_sup_closedOfSubterminal`: Artin–Grothendieck complementary meet and join identities.
- `PaperLib.CategoryTheory.Subfunctor.mem_finTwoBotSubterminal_obj`, `PaperLib.CategoryTheory.Subfunctor.subterminalSieve_finTwoBotSubterminal_zero`, `PaperLib.CategoryTheory.Subfunctor.subterminalSieve_finTwoBotSubterminal_one`, `PaperLib.CategoryTheory.GrothendieckTopology.openOfSubterminal_sup_closedOfSubterminal_finTwo`, `PaperLib.CategoryTheory.GrothendieckTopology.pairwise_ne_finTwoBotSubterminal`: explicit sieve evaluations and four-element separation on `Fin 2`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Supremum Grothendieck Topologies on Frames and Dense-to-Sup Sheaf Equivalence

`PaperLib.CategoryTheory.Sites.SupTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Sites/SupTopology.lean) · 15 public theorems · 5 definitions · 392 lines

Given any frame `H : Type u` (`[Order.Frame H]`) viewed as a preorder category, this module constructs the **supremum (canonical join) Grothendieck topology** `supTopology H`, in which a sieve `S : Sieve h` covers `h : H` iff `sSup {y : H | ∃ hy : y ≤ h, S (homOfLE hy)} = h`, and establishes its order-theoretic, consistency, and sheaf-equivalence API unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Supremum Grothendieck topology on frames**: membership characterizations via `sSup`, indexed `iSup`, `Sieve.ofArrows`, and `Sieve.generate`, together with the failure of consistency (`¬ (supTopology H).IsConsistent`) since `⊥ : Sieve ⊥` covers `⊥ : H`.
2. **Dense-to-sup sheaf equivalence for complete Boolean algebras**: for any `[CompleteBooleanAlgebra B]`, the full and faithful inclusion `CategoryTheory.subtypeNeBotInclusion B : {b : B // b ≠ ⊥} ⥤ B` is `supTopology B`-cover-dense, exhibits `({b : B // b ≠ ⊥}, dense)` as a dense subsite of `(B, supTopology B)`, identifies the induced topology with `dense`, and induces a canonical equivalence of sheaf categories `Sheaf dense A ≌ Sheaf (supTopology B) A` (with a `Type w` specialization under `UnivLE.{u, w}`).
3. **Concrete `[Nontrivial]` witnesses on `Bool`**: explicit covering, non-consistency, and `Type 0`-sheaf equivalence instantiations on `Bool`.

**Main definitions**

- `CategoryTheory.GrothendieckTopology.supTopology`: the supremum (canonical join) Grothendieck topology on a frame `H`.
- `CategoryTheory.subtypeNeBotInclusion`: canonical full and faithful inclusion `{b : B // b ≠ ⊥} ⥤ B` for a Boolean algebra `B`.
- `CategoryTheory.GrothendieckTopology.instIsDenseSubsiteSubtypeNeBotInclusionDenseSup`: dense subsite structure exhibiting `({b : B // b ≠ ⊥}, dense)` inside `(B, supTopology B)`.
- `CategoryTheory.GrothendieckTopology.sheafDenseEquivSupTopology`, `CategoryTheory.GrothendieckTopology.sheafDenseEquivSupTopologyTypes`, `CategoryTheory.GrothendieckTopology.sheafDenseEquivSupTopologyBool`: canonical sheaf category equivalences `Sheaf dense A ≌ Sheaf (supTopology B) A` and specializations to `Type w` and `Bool`.

**Main results**

- `CategoryTheory.GrothendieckTopology.supTopology_def`, `CategoryTheory.GrothendieckTopology.mem_supTopology_iff`, `CategoryTheory.GrothendieckTopology.mem_supTopology_iff_iSup`, `CategoryTheory.GrothendieckTopology.ofArrows_mem_supTopology_iff`, `CategoryTheory.GrothendieckTopology.sieve_generate_mem_supTopology_iff`: sieve, indexed-arrow, and presieve-generation characterizations of `supTopology H`.
- `CategoryTheory.GrothendieckTopology.bot_mem_supTopology_bot`, `CategoryTheory.GrothendieckTopology.not_isConsistent_supTopology`: inconsistency of `supTopology H` for every frame `H`.
- `CategoryTheory.subtypeNeBotInclusion_def`, `CategoryTheory.subtypeNeBotInclusion_obj`, `CategoryTheory.instFullSubtypeNeBotInclusion`, `CategoryTheory.instFaithfulSubtypeNeBotInclusion`, `CategoryTheory.isCoverDense_subtypeNeBotInclusion_supTopology`: fullness, faithfulness, and `supTopology B`-cover-density of `subtypeNeBotInclusion B`.
- `CategoryTheory.GrothendieckTopology.functorPushforward_subtypeNeBotInclusion_mem_iff`, `CategoryTheory.GrothendieckTopology.inducedTopology_subtypeNeBotInclusion_supTopology`, `CategoryTheory.GrothendieckTopology.sheafDenseEquivSupTopology_inverse_obj_obj`, `CategoryTheory.GrothendieckTopology.sheafDenseEquivSupTopologyTypes_inverse_obj_obj`: pushforward characterization of `dense`, identification of the induced topology with `dense`, and inverse restriction formulas.
- `CategoryTheory.GrothendieckTopology.mem_supTopology_bool_true_iff`, `CategoryTheory.GrothendieckTopology.not_isConsistent_supTopology_bool`: concrete `[Nontrivial]` witnesses on `Bool`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*


