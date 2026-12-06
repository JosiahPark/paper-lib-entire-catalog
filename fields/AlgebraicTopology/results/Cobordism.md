# Cobordism

Area `PaperLib.AlgebraicTopology.Cobordism` of DeepMind's PaperLib: 23 modules, 1,496 public theorems, 385 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CollarAmalgamation/Basic` | 32 | Collared Topological Cobordisms, Pushout Amalgamation, and the Dagger Cobordism Category |
| `CollarAmalgamation/PeriodicSurgery` | 53 | Cyclic Collar Surgery Closure and Periodic Collar Tiling Recognition |
| `CollarAmalgamation/SingularLocus` | 33 | Collar-Singular Locus Additivity and Cobordism Endomorphism Monoid Embeddings |
| `CollarGluing` | 106 | Topological Collar Gluings, Restricted Defect Cospans, and Bar-to-Co-Čech Equivalences |
| `HandleTrading/Birth` | 29 | Cerf Elementary Birth and Chain/Boundary Rank Transitions |
| `HandleTrading/CancelSubcomplex` | 40 | Cancellation Subcomplex and Strong Deformation Retraction |
| `HandleTrading/SmaleTrade` | 34 | Elementary Morse Pair Cancellation and Smale Handle Trading |
| `HomotopyFieldTheory/BundleVerlinde` | 95 | Cohomological Crossed $G$-Algebras $K_\theta[G]$ and the Principal-$G$-Bundle Verlinde Formula |
| `HomotopyFieldTheory/BundleVerlindeExamples` | 14 | Worked Finite-Group Examples for Cohomological Crossed $G$-Algebras and Bundle Verlinde Formulas |
| `HomotopyFieldTheory/CrossedCocycle` | 49 | Normalized Crossed $2$-Cocycles and Surface Holonomy Pairings |
| `HomotopyFieldTheory/CrossedDirectSum` | 32 | Rescaled Direct Sums of Crossed $G$-Algebras and the Untwisted Group Algebra $K[G]$ |
| `HomotopyFieldTheory/CrossedGroupAlgebra` | 88 | Crossed $G$-Algebras, Structural Identities, and Nondegenerate Frobenius Pairings |
| `HomotopyFieldTheory/ExtendedFrobenius` | 94 | Turaev--Turner Extended Frobenius Algebras and the Semisimple 2D Verlinde Formula |
| `HomotopyFieldTheory/TwistedFrobeniusCoproduct` | 133 | Projective Regular Representations, Frobenius Coproducts, and Matrix Intertwiners |
| `MorseComplex` | 76 | Morse Chain Complexes, Morse Inequalities, and Two-Index Normal Forms |
| `OpenCollar` | 81 | Topological Open Collars and Asymptotic Frontier Partitions |
| `PontryaginThom` | 132 | Pointed Pontryagin–Thom Collapse, Cylinder Boundaries, and Radial Smash Transfer |
| `ThomStabilization` | 108 | Stiefel–Borel Frame Moduli, Madsen–Tillmann Thom Stabilization, and Lefschetz Transfer Degree |
| `TopologicalFieldTheory/CircleTrace` | 33 | Atiyah--Segal One-Dimensional Circle Traces, Dual-Pair Sewing, and Dimensional Reduction |
| `TopologicalFieldTheory/ConvolutionEnd` | 71 | Convolution Frobenius Algebras on Endomorphisms of Frobenius Monoid Objects |
| `TopologicalFieldTheory/DijkgraafWitten` | 54 | Finite-Group Dijkgraaf--Witten Theory, Group-Algebra Frobenius Traces, and Surface Holonomy Counts |
| `TopologicalFieldTheory/FrobeniusAlgebra` | 42 | Frobenius Coalgebra Handle Operators, Product Diagonalization, and the Khovanov Torus Formula |
| `TopologicalFieldTheory/HandleOperator` | 67 | Symmetric and Commutative Frobenius Monoid Objects, Handle Operators, and Closed Surfaces |

### Collared Topological Cobordisms, Pushout Amalgamation, and the Dagger Cobordism Category

`PaperLib.AlgebraicTopology.Cobordism.CollarAmalgamation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/CollarAmalgamation/Basic.lean) · 32 public theorems · 32 definitions · 674 lines

This module develops collared topological cobordisms $(X, L, R)$, pushout amalgamation $X_1 \sqcup_{H \times (0, 1)} X_2$ along a shared open cylinder, the dagger category `CollaredCobordismCat` of collar-preserving isomorphism classes with orientation reversal $[B]^\dagger = [B^{\mathrm{rev}}]$, iterated amalgamated composition $B^{\circ n}$, and open-cover subspace amalgamation recognition.

**Main declarations**

- `CollaredCobordism`, `CollaredCobordism.id`, `CollaredCobordism.reverse`, `CollaredCobordismIso`
- `AmalgamationRel`, `amalgamationSetoid`, `CollarAmalgamation`, `CollarAmalgamation.inl`, `CollarAmalgamation.inr`, `CollarAmalgamation.desc`, `CollarAmalgamation.isOpenEmbedding_inl`, `CollarAmalgamation.isOpenEmbedding_inr`
- `CollaredCobordism.comp`, `CollaredCobordism.idCompIso`, `CollaredCobordism.compIdIso`, `CollaredCobordism.idReverseIso`, `CollaredCobordism.compReverseIso`, `CollaredCobordism.compAssocIso`, `CollaredCobordismIso.compCongr`
- `collaredCobordismSetoid`, `CollaredCobordismCat`, `CollaredCobordismCat.instCategory`, `CollaredCobordism.toHom`, `CollaredCobordism.toEnd`, `CollaredCobordism.iterComp`, `CollaredCobordismCat.reverse`
- `CollaredCobordism.ofOpenSubspace`, `CollaredCobordism.subspaceAmalgamationHomeomorph`, `CollaredCobordism.subspaceCompIso`

**Literature-linked results**

- *theorem, close match* — Definitions of collared topological cobordisms, open-cylinder pushout amalgamation, cobordism composition, and the cobordism category with orientation-reversal dagger functor. (6 declarations; Milnor 1965; Atiyah 1988; Stong 1969)
- *theorem, close match* — Open topological embeddings of collar-amalgamated pieces, associativity and unit laws on isomorphism classes of collared cobordisms, and contravariant involutive dagger laws. (5 declarations; Milnor 1965; Hirsch 1976; Atiyah 1988)

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Stong 1969](https://doi.org/10.1515/9781400879977), *Notes on Cobordism Theory*; [Atiyah 1988](https://doi.org/10.1007/bf02698547), *Topological quantum field theory*


### Cyclic Collar Surgery Closure and Periodic Collar Tiling Recognition

`PaperLib.AlgebraicTopology.Cobordism.CollarAmalgamation.PeriodicSurgery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/CollarAmalgamation/PeriodicSurgery.lean) · 53 public theorems · 21 definitions · 925 lines

This module develops cyclic collar surgery closures $B^{\mathrm{cl}}$ identifying the incoming and outgoing open collars of a collared self-cobordism $B \colon H \to H$, periodic orbit quotients $X / \langle \tau^n \rangle$, $\mathbb{Z}$-periodic collar tilings (`IsPeriodicCollarTiling`), the recognition theorem $(B_0^{\circ n})^{\mathrm{cl}} \xrightarrow{\sim} X / \langle \tau^n \rangle$ for all $n > 0$, and concrete cylinder witnesses on `Bool × ℝ`. All constructions and theorems are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.ClosureStep`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.closureSetoid`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.surgeryClosure`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.surgeryClosureMk`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.surgeryClosureDesc`: cyclic surgery closure $B^{\mathrm{cl}}$ of a self-cobordism and its universal descent map.
- `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordismIso.surgeryClosureHomeomorph`: induced homeomorphism $B_1^{\mathrm{cl}} \xrightarrow{\sim} B_2^{\mathrm{cl}}$ for a collar-preserving cobordism isomorphism.
- `PaperLib.AlgebraicTopology.Cobordism.periodicOrbitSetoid`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient.mk`: periodic orbit quotient $X / \langle \tau^n \rangle$ of a self-homeomorphism $\tau \colon X \xrightarrow{\sim} X$.
- `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling`, `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling.shiftedCollar`, `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling.shiftedSlice`, `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling.multiSlice`, `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling.baseCobordism`, `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling.multiSliceCobordism`: $\mathbb{Z}$-periodic collar tilings and their associated base and multi-slice cobordisms.
- `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling.iterCompIso`, `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling.multiSliceClosureHomeomorph`, `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling.periodicSurgeryHomeomorph`: iterated amalgamation and periodic collar surgery recognition homeomorphisms.
- `PaperLib.AlgebraicTopology.Cobordism.realCylinderBaseCollar`, `PaperLib.AlgebraicTopology.Cobordism.realCylinderShift`: concrete cylinder base collar and unit vertical shift on `Bool × ℝ`.

**Main results**

- `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.isQuotientMap_surgeryClosureMk`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.continuous_surgeryClosureMk`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.surjective_surgeryClosureMk`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.surgeryClosure_ind`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.surgeryClosureMk_left_eq_right`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.surgeryClosureDesc_mk`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.surgeryClosureDesc_unique`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordism.continuous_surgeryClosureDesc`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordismIso.surgeryClosureHomeomorph_mk`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordismIso.surgeryClosureHomeomorph_refl`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordismIso.surgeryClosureHomeomorph_symm`, `PaperLib.AlgebraicTopology.Cobordism.CollaredCobordismIso.surgeryClosureHomeomorph_trans`
- `PaperLib.AlgebraicTopology.Cobordism.Homeomorph.zpow_add_apply`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient.isQuotientMap_mk`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient.continuous_mk`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient.surjective_mk`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient.ind`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient.mk_zpow`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient.mk_eq_mk_iff`, `PaperLib.AlgebraicTopology.Cobordism.PeriodicQuotient.isOpenMap_mk`
- `PaperLib.AlgebraicTopology.Cobordism.isPeriodicCollarTiling_iff` and the slice, openness, overlap, and recognition results in `PaperLib.AlgebraicTopology.Cobordism.IsPeriodicCollarTiling`: `shiftedCollar_apply`, `shiftedCollar_zero`, `shiftedCollar_one`, `shiftedCollar_add`, `range_shiftedCollar_add`, `mem_shiftedSlice_iff`, `shiftedSlice_zero`, `shiftedSlice_one`, `shiftedSlice_add`, `mem_multiSlice_iff`, `multiSlice_zero`, `multiSlice_one`, `multiSlice_succ`, `isOpen_baseSlice`, `range_baseCollar_subset`, `range_shiftedCollar_one_subset`, `iUnion_shiftedSlice`, `baseSlice_inter_shiftedSlice_one`, `mem_shiftedSlice_of_le_of_le`, `isOpen_shiftedSlice`, `isOpen_multiSlice`, `shiftedSlice_inter_succ`, `multiSlice_inter_shiftedSlice`, `range_baseCollar_subset_multiSlice`, `range_shiftedCollar_subset_multiSlice`, `multiSliceClosureHomeomorph_mk`
- `PaperLib.AlgebraicTopology.Cobordism.realCylinderBaseCollar_apply`, `PaperLib.AlgebraicTopology.Cobordism.realCylinderShift_apply`, `PaperLib.AlgebraicTopology.Cobordism.isPeriodicCollarTiling_realCylinder`, `PaperLib.AlgebraicTopology.Cobordism.not_isPeriodicCollarTiling_unitRealCylinder`, `PaperLib.AlgebraicTopology.Cobordism.exists_isPeriodicCollarTiling`, `PaperLib.AlgebraicTopology.Cobordism.exists_not_isPeriodicCollarTiling`

**Sources**: Munkres 2000, *Topology*; Hatcher 2002, *Algebraic topology*


### Collar-Singular Locus Additivity and Cobordism Endomorphism Monoid Embeddings

`PaperLib.AlgebraicTopology.Cobordism.CollarAmalgamation.SingularLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/CollarAmalgamation/SingularLocus.lean) · 33 public theorems · 4 definitions · 616 lines

This module defines the collar-singular locus $\mathrm{Sing}_H(X) \subseteq X$ of a topological space relative to a collar cross-section $H$, proves closedness, isolated-point membership, open-embedding invariance, and disjoint-union additivity $\mathrm{Sing}_H(B_1 \circ B_2) \simeq \mathrm{Sing}_H(B_1) \oplus \mathrm{Sing}_H(B_2)$ under cobordism amalgamation, deduces monoid-embedding criteria (`powersHom` injectivity) in $\mathrm{End}_{\mathcal{C}\mathrm{ob}}(H)$, and constructs the concrete witness `PaperLib.CollaredCobordism.boolPuncturedCobordism`. All theorems hold under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Cobordism.collarSingularSet`: points of $X$ lying in no open collar modeled on an open subset $U \subseteq H$.
- `PaperLib.Homeomorph.collarSingularEquiv`: restriction of a homeomorphism $e \colon X \xrightarrow{\sim} Y$ to a bijection $\mathrm{Sing}_H(X) \simeq \mathrm{Sing}_H(Y)$.
- `PaperLib.CollaredCobordism.collarSingularCompEquiv`: disjoint-union additivity bijection $\mathrm{Sing}_H(B_1) \oplus \mathrm{Sing}_H(B_2) \simeq \mathrm{Sing}_H(B_1 \circ B_2)$.
- `PaperLib.CollaredCobordism.boolPuncturedCobordism`: punctured cylinder self-cobordism over `Bool` with two isolated singular points.

**Main results**

- `PaperLib.Cobordism.mem_collarSingularSet_iff`, `PaperLib.Cobordism.notMem_collarSingularSet_iff`, `PaperLib.Cobordism.isOpen_compl_collarSingularSet`, `PaperLib.Cobordism.isClosed_collarSingularSet`, `PaperLib.Cobordism.mem_collarSingularSet_of_isOpen_singleton`, `PaperLib.Cobordism.collarSingularSet_prod_openUnitInterval`, `PaperLib.Cobordism.collarSingularSet_id_eq_empty`, `PaperLib.Cobordism.mem_collarSingularSet_openEmbedding_iff`, `PaperLib.Cobordism.preimage_collarSingularSet_of_isOpenEmbedding`
- `PaperLib.OpenCollar.notMem_collarSingularSet_of_isOpen`, `PaperLib.OpenCollar.notMem_collarSingularSet`, `PaperLib.OpenCollar.disjoint_range_collarSingularSet`
- `PaperLib.Homeomorph.coe_collarSingularEquiv`, `PaperLib.Homeomorph.coe_collarSingularEquiv_symm`, `PaperLib.Homeomorph.collarSingularEquiv_refl`, `PaperLib.Homeomorph.collarSingularEquiv_symm`, `PaperLib.Homeomorph.collarSingularEquiv_trans`, `PaperLib.Homeomorph.image_collarSingularSet`
- `PaperLib.CollaredCobordismIso.natCard_collarSingularSet_eq`
- `PaperLib.CollaredCobordism.coe_collarSingularCompEquiv_inl`, `PaperLib.CollaredCobordism.coe_collarSingularCompEquiv_inr`, `PaperLib.CollaredCobordism.collarSingularCompEquiv_symm_inl`, `PaperLib.CollaredCobordism.collarSingularCompEquiv_symm_inr`, `PaperLib.CollaredCobordism.finite_collarSingularSet_comp_iff`, `PaperLib.CollaredCobordism.natCard_collarSingularSet_comp`, `PaperLib.CollaredCobordism.finite_collarSingularSet_iterComp`, `PaperLib.CollaredCobordism.natCard_collarSingularSet_iterComp`
- `PaperLib.CollaredCobordism.injective_powersHom_of_invariant`, `PaperLib.CollaredCobordism.injective_powersHom_of_collarSingularSet`, `PaperLib.CollaredCobordism.injective_powersHom_iterComp`
- `PaperLib.CollaredCobordism.inr_mem_collarSingularSet_boolPuncturedCobordism`, `PaperLib.CollaredCobordism.collarSingularSet_boolPuncturedCobordism_eq_range_inr`, `PaperLib.CollaredCobordism.injective_powersHom_boolPuncturedCobordism`

**Sources**: Munkres 2000, *Topology*; Hatcher 2002, *Algebraic topology*


### Topological Collar Gluings, Restricted Defect Cospans, and Bar-to-Co-Čech Equivalences

`PaperLib.AlgebraicTopology.Cobordism.CollarGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/CollarGluing.lean) · 106 public theorems · 55 definitions · 977 lines

This module develops topological collar gluings $M = M_1 \cup_{M_0 \times \mathbb{R}} M_2$ via continuous height functions $f \colon M \to [-1, 1]$ trivialized over $(-1, 1)$, explicit type pushouts and restricted open-defect and pair-of-pants arrow cospans in `CategoryTheory.Arrow (Type u)`, and combinatorial collar decompositions with the simplicial degree-$k$ bar-to-co-Čech boundary equivalence and seam-boundary injectivity.

**Main declarations**

- `ClosedSymUnitInterval`, `OpenSymUnitInterval`, `OpenSymUnitInterval.symmHomeomorph`, `openSymUnitIntervalHomeomorphReal`, `CollarGluing`, `CollarGluing.seam`, `CollarGluing.leftPiece`, `CollarGluing.rightPiece`, `CollarGluing.collarBand`, `CollarGluing.isOpen_leftPieceSet`, `CollarGluing.isOpen_rightPieceSet`, `CollarGluing.isOpen_collarBandSet`, `CollarGluing.leftPieceSet_union_rightPieceSet`, `CollarGluing.leftPieceSet_inter_rightPieceSet`, `CollarGluing.collarBandHomeomorphReal`, `unitIntervalCollarGluing`, `productCollarGluing`.
- `TypePushout`, `TypePushout.inl`, `TypePushout.inr`, `TypePushout.glue`, `TypePushout.desc`, `TypePushout.isPushout`, `TypePushout.inlSumEquiv`, `collarDefectCospan`, `isRestricted_collarDefectCospan`, `pairOfPantsCospan`, `isRestricted_pairOfPantsCospan`.
- `CollarDecomposition`, `barCylinderPrefix`, `iteratedBarBoundary`, `cocechBoundary`, `barCylinderPrefixEquiv`, `iteratedBarBoundaryEquiv`, `cocechBoundaryEquiv`, `iteratedBarBoundaryEquivCocech`, `barCylinderPrefixMap`, `iteratedBarBoundaryMap`, `cocechNerveBoundaryMap`, `multiSeamBoundaryMap_comp_iteratedBarBoundaryEquiv`, `multiSeamBoundaryMap_comp_cocechBoundaryEquiv`, `cocechNerveBoundaryMap_comp_iteratedBarBoundaryEquivCocech`, `IsInjectiveCollarDecomposition`, `typePushout_inl_injective_of_isInjective`, `seamBoundaryMap_injective_of_isInjective`.

**Literature-linked results**

- *theorem, close match* — Definitions of bicollar gluings M = M_1 U_{M_0 x R} M_2, set-theoretic pushouts, collar-defect and pair-of-pants arrow cospans, and iterated bar vs. co-Cech boundary equivalences. (8 declarations; Brown 1962; Hirsch 1976; Goerss & Jardine 2009)
- *theorem, close match* — Open cover decomposition along topological bicollars, categorical pushout property, intertwining of iterated bar and co-Cech nerve boundaries, and seam-boundary injectivity. (5 declarations; Brown 1962; Hirsch 1976; Atiyah 1988)

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; Munkres 2000, *Topology*; [Brown 1962](https://doi.org/10.2307/1970177), *Locally Flat Imbeddings of Topological Manifolds*; [Atiyah 1988](https://doi.org/10.1007/bf02698547), *Topological quantum field theory*


### Cerf Elementary Birth and Chain/Boundary Rank Transitions

`PaperLib.AlgebraicTopology.Cobordism.HandleTrading.Birth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HandleTrading/Birth.lean) · 29 public theorems · 7 definitions · 445 lines

Building on `PaperLib.AlgebraicTopology.Cobordism.MorseComplex`, this module constructs Cerf elementary birth (`ChainComplex.cerfBirth`) directly on Mathlib chain complexes `ChainComplex (ModuleCat R) ℕ`, adjoining the canonical contractible two-index pair $D(k, 1)$ in degrees $(k, k + 1)$ over any ring $R$, together with its canonical inclusion, projection, chain-homotopy equivalence (`ChainComplex.cerfBirthHomotopyEquiv`), degreewise homology isomorphisms (`ChainComplex.cerfBirthHomologyIso`), and exact chain-rank and boundary-rank transitions over division rings.

**Main declarations**

- `ChainComplex.cerfBirth`, `ChainComplex.cerfBirthIncl`, `ChainComplex.cerfBirthProj`, `ChainComplex.cerfBirthHomotopy`, `ChainComplex.cerfBirthHomotopyEquiv`, `ChainComplex.cerfBirthHomologyIso`: Cerf elementary birth complex at index $k$ over any ring $R$, with explicit deformation retraction and homology isomorphisms $H_i(\mathrm{Birth}_k(C)) \cong H_i(C)$.
- `ChainComplex.boundaryRank_shift_self_of_chainRank_shift`, `ChainComplex.boundaryRank_eq_of_chainRank_shift_of_ne`: general boundary-rank shift lemmas for Betti-preserving two-degree chain-rank perturbations over a division ring $K$.
- `ChainComplex.bettiNumber_cerfBirth`, `ChainComplex.chainRank_cerfBirth`, `ChainComplex.chainRank_cerfBirth_self`, `ChainComplex.chainRank_cerfBirth_succ`, `ChainComplex.chainRank_cerfBirth_of_ne`, `ChainComplex.boundaryRank_cerfBirth_self`, `ChainComplex.boundaryRank_cerfBirth_of_ne`: Betti invariance and exact chain-rank and boundary-rank transitions of Cerf elementary birth.

**Literature-linked results**

- *theorem, close match* — Cerf elementary birth chain complex at index k, split inclusion/projection, chain-homotopy equivalence, and induced homology isomorphisms. (5 declarations; Cerf 1970; Milnor 1965)
- *theorem, close match* — Betti-number invariance and exact +1 increments in degrees k and k + 1 chain ranks and degree-k boundary rank under Cerf elementary birth. (5 declarations; Cerf 1970; Milnor 1965)

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Cerf 1970](https://doi.org/10.1007/bf02684687), *La stratification naturelle des espaces de fonctions différentiables réelles et le théorème de la pseudo-isotopie*


### Cancellation Subcomplex and Strong Deformation Retraction

`PaperLib.AlgebraicTopology.Cobordism.HandleTrading.CancelSubcomplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HandleTrading/CancelSubcomplex.lean) · 40 public theorems · 10 definitions · 646 lines

Building on `PaperLib.AlgebraicTopology.Cobordism.MorseComplex`, this module constructs the cancellation subcomplex `ChainComplex.cancelSubcomplex` associated with a $K$-linear functional $\varphi \colon C_k \to K$ over a division ring $K$, replacing $C_k$ by $\ker(\varphi)$ and $C_{k+1}$ by $\ker(\varphi \circ \partial_{k+1})$. Whenever a chain $v \in C_{k+1}$ satisfies $\varphi(\partial_{k+1}(v)) = 1$, the inclusion admits an explicit strong deformation retraction (`ChainComplex.cancelSubcomplexRetr`, `ChainComplex.cancelSubcomplexHomotopy`, `ChainComplex.cancelSubcomplexHomotopyEquiv`), inducing homology isomorphisms in all degrees and decrementing $c_k$, $c_{k+1}$, and $q_k$ by $1$.

**Main declarations**

- `LinearMap.exists_apply_eq_one`: existence of a $K$-linear functional $\varphi \colon M \to K$ with $\varphi(w) = 1$ for any nonzero vector $w \in M$ over a division ring $K$.
- `ChainComplex.cancelSubmodule`, `ChainComplex.cancelSubcomplexDiff`, `ChainComplex.cancelSubcomplex`, `ChainComplex.cancelSubcomplexIncl`: cancellation subcomplex associated with $\varphi \colon C_k \to K$ and its canonical chain inclusion.
- `ChainComplex.cancelRetrLinear`, `ChainComplex.cancelSubcomplexRetr`, `ChainComplex.cancelHomotopyHom`, `ChainComplex.cancelSubcomplexHomotopy`, `ChainComplex.cancelSubcomplexHomotopyEquiv`, `ChainComplex.cancelSubcomplexHomologyIso`: strong deformation retraction and homology isomorphisms $H_i(\mathrm{cancelSubcomplex}(C, k, \varphi)) \cong H_i(C)$ when $\varphi(\partial_{k+1}(v)) = 1$.
- `ChainComplex.bettiNumber_cancelSubcomplex`, `ChainComplex.chainRank_cancelSubcomplex_self`, `ChainComplex.chainRank_cancelSubcomplex_succ`, `ChainComplex.chainRank_cancelSubcomplex_of_ne`, `ChainComplex.boundaryRank_cancelSubcomplex_self`, `ChainComplex.boundaryRank_cancelSubcomplex_of_ne`: Betti invariance and exact chain-rank and boundary-rank transitions of `cancelSubcomplex`.

**Literature-linked results**

- *theorem, close match* — Cancellation subcomplex replacing C_k by ker(phi) and C_{k+1} by ker(phi o d_{k+1}), together with its strong deformation retraction and chain-homotopy equivalence. (6 declarations; Milnor 1965; Smale 1961)
- *theorem, close match* — Homology invariance and exact -1 decrements of c_k, c_{k+1}, and boundary rank q_k for elementary Morse cancellation subcomplexes. (5 declarations; Milnor 1965; Smale 1961)

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Smale 1961](https://doi.org/10.2307/1970239), *Generalized Poincare's Conjecture in Dimensions Greater Than Four*


### Elementary Morse Pair Cancellation and Smale Handle Trading

`PaperLib.AlgebraicTopology.Cobordism.HandleTrading.SmaleTrade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HandleTrading/SmaleTrade.lean) · 34 public theorems · 8 definitions · 490 lines

Flags: 1 formalization caveat

Building on `PaperLib.AlgebraicTopology.Cobordism.HandleTrading.Birth` and `PaperLib.AlgebraicTopology.Cobordism.HandleTrading.CancelSubcomplex`, this module formalizes elementary Morse pair cancellation (`PaperLib.ChainComplex.cancelPair`) and Smale's index-trading operation (`PaperLib.ChainComplex.smaleTrade`) on Mathlib chain complexes `ChainComplex (ModuleCat K) ℕ` over a division ring $K$ under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Elementary Morse pair cancellation** (`PaperLib.ChainComplex.cancelPair`): whenever $\partial_{k+1} \neq 0$, selects a witness pair `(cancelWitnessVec, cancelWitnessFunctional)` with $\varphi(\partial_{k+1}(v)) = 1$ and passes to `cancelSubcomplex`, yielding a canonical chain-homotopy equivalence (`PaperLib.ChainComplex.cancelPairHomotopyEquiv`), degreewise homology isomorphisms (`PaperLib.ChainComplex.cancelPairHomologyIso`), Betti invariance, and exact decrements of $c_k$, $c_{k+1}$, and $q_k$ by $1$ whenever $1 \le q_k(C)$.
2. **Smale's index-trading operation** (`PaperLib.ChainComplex.smaleTrade`): composes pair cancellation at index $k$ with Cerf elementary birth at index $k + 1$ to trade a generator of degree $k$ for a generator of degree $k + 2$ while preserving all homology groups, keeping $c_{k+1}$ unchanged, shifting unit-rank two-index $(k, k + 1)$ normal forms into $(k + 1, k + 2)$ normal form (`PaperLib.ChainComplex.IsTwoIndexComplex.smaleTrade_of_chainRank_eq_one`), and providing concrete rational witnesses.

**Main definitions**

- `PaperLib.ChainComplex.cancelWitnessVec`, `PaperLib.ChainComplex.cancelWitnessFunctional`: chosen cancellation witness vector and dual linear functional when $\partial_{k+1} \neq 0$.
- `PaperLib.ChainComplex.cancelPair`, `PaperLib.ChainComplex.cancelPairHomotopyEquiv`, `PaperLib.ChainComplex.cancelPairHomologyIso`: elementary Morse pair cancellation over a division ring $K$ and its canonical chain-homotopy equivalence and homology isomorphism.
- `PaperLib.ChainComplex.smaleTrade`, `PaperLib.ChainComplex.smaleTradeHomotopyEquiv`, `PaperLib.ChainComplex.smaleTradeHomologyIso`: Smale's index-trading operation composing degree-$k$ cancellation with degree-$(k + 1)$ Cerf birth, together with its homotopy equivalence and homology isomorphism.

**Main results**

- `PaperLib.ChainComplex.cancelWitnessVec_spec`, `PaperLib.ChainComplex.cancelWitnessFunctional_spec`: nonvanishing and dual normalization $\varphi(\partial_{k+1}(v)) = 1$ for the chosen cancellation witness pair.
- `PaperLib.ChainComplex.cancelPair_of_d_ne_zero`, `PaperLib.ChainComplex.cancelPair_of_d_eq_zero`, `PaperLib.ChainComplex.d_hom_ne_zero_of_one_le_boundaryRank`, `PaperLib.ChainComplex.instModuleFiniteCancelPair`, `PaperLib.ChainComplex.bettiNumber_cancelPair`, `PaperLib.ChainComplex.chainRank_cancelPair_self`, `PaperLib.ChainComplex.chainRank_cancelPair_succ`, `PaperLib.ChainComplex.chainRank_cancelPair_of_ne`, `PaperLib.ChainComplex.boundaryRank_cancelPair_self`, `PaperLib.ChainComplex.boundaryRank_cancelPair_of_ne`: branch characterizations, nonvanishing differential criterion, finite-dimensionality, Betti invariance, and exact rank decrements of `cancelPair`.
- `PaperLib.ChainComplex.instModuleFiniteSmaleTrade`, `PaperLib.ChainComplex.smaleTrade_of_d_eq_zero`, `PaperLib.ChainComplex.bettiNumber_smaleTrade`, `PaperLib.ChainComplex.chainRank_smaleTrade_self`, `PaperLib.ChainComplex.chainRank_smaleTrade_self_add_one`, `PaperLib.ChainComplex.chainRank_smaleTrade_add_two`, `PaperLib.ChainComplex.chainRank_smaleTrade_of_ne`, `PaperLib.ChainComplex.boundaryRank_smaleTrade_self`, `PaperLib.ChainComplex.boundaryRank_smaleTrade_succ`, `PaperLib.ChainComplex.one_le_boundaryRank_smaleTrade_succ`, `PaperLib.ChainComplex.boundaryRank_smaleTrade_of_ne`, `PaperLib.ChainComplex.boundaryRank_smaleTrade_top`, `PaperLib.ChainComplex.IsTwoIndexComplex.smaleTrade_of_chainRank_eq_one`: finite-dimensionality, degenerate reduction, Betti invariance, exact chain/boundary rank transitions, and two-index normal-form shift under `smaleTrade`.
- `PaperLib.ChainComplex.chainRank_cerfBirth_two_three_rat`, `PaperLib.ChainComplex.chainRank_cancelPair_two_three_rat`, `PaperLib.ChainComplex.chainRank_smaleTrade_two_three_rat`, `PaperLib.ChainComplex.isTwoIndexComplex_smaleTrade_two_one_rat`: concrete rational witnesses.

**Literature-linked results**

- *theorem, close match* — Elementary Morse pair cancellation and Smale's index-trading operation composing degree-k cancellation with degree-(k + 1) Cerf birth. (5 declarations; Smale 1961; Milnor 1965)
- *theorem, close match* — Betti invariance, chain-rank transition (decrementing c_k, preserving c_{k+1}, incrementing c_{k+2}), and shift of two-index (k, k + 1) normal forms to (k + 1, k + 2) under Smale handle trading. (7 declarations; Smale 1961; Milnor 1965; Cerf 1970)

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Smale 1961](https://doi.org/10.2307/1970239), *Generalized Poincare's Conjecture in Dimensions Greater Than Four*; [Cerf 1970](https://doi.org/10.1007/bf02684687), *La stratification naturelle des espaces de fonctions différentiables réelles et le théorème de la pseudo-isotopie*


### Cohomological Crossed $G$-Algebras $K_\theta[G]$ and the Principal-$G$-Bundle Verlinde Formula

`PaperLib.AlgebraicTopology.Cobordism.HomotopyFieldTheory.BundleVerlinde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HomotopyFieldTheory/BundleVerlinde.lean) · 95 public theorems · 15 definitions · 1,257 lines

This module equips `TauCeti.twistedMonoidAlgebra K G θ` ($K_\theta[G]$) with Turaev's cohomological crossed $G$-algebra structure over any commutative ring $K$ and group $G$ via the inner-conjugation action $\varphi_\beta(x) = u_\beta x u_\beta^*$ for **every** normalized factor set `TauCeti.IsFactorSet θ` (proved under standard Lean axioms), establishes unconditional two-sided Frobenius nondegeneracy and untwisted compatibility with `PaperLib.CrossedGroupAlgebra.monoidAlgebra` ($K[G]$) along `TauCeti.TwistedMonoidAlgebra.monoidAlgebraEquiv`, develops dual-basis Kronecker pairings and the inner-conjugation multi-handle commutator calculus, and proves the twisted HQFT principal-$G$-bundle Verlinde formula together with untwisted, trivial-holonomy, commuting-torus, symmetric, and abelian (`[CommGroup G]`) specializations.

**Main definitions**

- `PaperLib.TwistedMonoidAlgebra.coeff`, `PaperLib.TwistedMonoidAlgebra.sectorGrade`, `PaperLib.TwistedMonoidAlgebra.sectorLinearEquiv`, `PaperLib.TwistedMonoidAlgebra.crossedEta`, `PaperLib.TwistedMonoidAlgebra.dualOf`, `PaperLib.TwistedMonoidAlgebra.conjAct`: coordinate extraction, rank-$1$ homogeneous sectors $(K_\theta[G])_\alpha = K u_\alpha$ with $K \simeq_K (K_\theta[G])_\alpha$, Frobenius form $\eta^\theta(x, y) = (x y)_1$, dual basis $u_\alpha^*$, and inner-conjugation $G$-action $\varphi_\beta(x) = u_\beta x u_\beta^*$.
- `PaperLib.TwistedMonoidAlgebra.handleFactor`, `PaperLib.TwistedMonoidAlgebra.surfaceCocycle`, `PaperLib.TwistedMonoidAlgebra.handleElem`, `PaperLib.TwistedMonoidAlgebra.multiHandleElem`: inner handle cocycle factor $h_\theta(\alpha, \beta) = \theta(\alpha, \beta)\,\theta(\beta, \alpha)^{-1}\,\theta([\alpha, \beta], \beta\alpha)^{-1}$, accumulated surface cocycle $\langle \theta, u \rangle$, single-handle element $H_\theta(\alpha, \beta)$, and multi-handle element $W_\theta(u)$.
- `PaperLib.CrossedGroupAlgebra.twistedGroupAlgebra`, `PaperLib.CrossedGroupAlgebra.untwistedTwistedGroupAlgebra`: bundled cohomological crossed $G$-algebras $K_\theta[G]$ and $K_1[G]$ for every normalized factor set `TauCeti.IsFactorSet θ`.
- `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition`: principal-$G$-bundle HQFT Verlinde partition function $Z_{\mathrm{HQFT}}(\theta, \lambda, u)$.

**Main results**

- `PaperLib.TwistedMonoidAlgebra.iSup_sectorGrade`, `PaperLib.TwistedMonoidAlgebra.nondegenerate_crossedEta`, `PaperLib.TwistedMonoidAlgebra.isSymmetricFrobeniusFunctional_crossedTrace_crossedEta`, `PaperLib.TwistedMonoidAlgebra.conjAct_of`, `PaperLib.TwistedMonoidAlgebra.instIsCrossed`, `PaperLib.CrossedGroupAlgebra.instIsNondegenerateTwistedGroupAlgebra`: unconditional modular crossed $G$-algebra instances and Frobenius nondegeneracy for every `TauCeti.IsFactorSet θ`.
- `PaperLib.TwistedMonoidAlgebra.map_sectorGrade_monoidAlgebraEquiv`, `PaperLib.TwistedMonoidAlgebra.monoidAlgebra_crossedEta_monoidAlgebraEquiv`, `PaperLib.TwistedMonoidAlgebra.monoidAlgebraEquiv_conjAct`, `PaperLib.CrossedGroupAlgebra.not_isNondegenerate_untwistedTwistedGroupAlgebra_prod_zero`: untwisted compatibility between $K_1[G]$ and $K[G]$, and degenerate $(0, 0)$-rescaled product.
- `PaperLib.TwistedMonoidAlgebra.handleFactor_eq_cohomologicalHandleFactor_of_isCrossedComm`, `PaperLib.TwistedMonoidAlgebra.surfaceCocycle_append_of_isFactorSet`, `PaperLib.TwistedMonoidAlgebra.surfaceCocycle_eq_surfaceCocyclePairing_of_isCrossedComm`, `PaperLib.TwistedMonoidAlgebra.handleElem_eq_smul_of`, `PaperLib.TwistedMonoidAlgebra.handleElem_of_commute`, `PaperLib.TwistedMonoidAlgebra.multiHandleElem_eq_smul_of`, `PaperLib.TwistedMonoidAlgebra.multiHandleElem_append`, `PaperLib.CrossedGroupAlgebra.twistedGroupAlgebra_trace_multiHandleElem`: handle cocycle calculus, concatenation multiplicativity, comparison under crossed commutativity, and monodromy selection.
- `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_eq`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_of_eq_one`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_of_ne_one`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_replicate_one`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_singleton_of_commute`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_singleton_of_commute_of_symm`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_singleton_of_commGroup`: monodromy selection closed form, recovery of `PaperLib.ExtendedFrobeniusAlgebra.verlindePartition`, and commuting-torus / abelian phase evaluations.

**Literature-linked results**

- *theorem, exact match* — Turaev's cohomological crossed G-algebra K_θ[G] with inner conjugation x ↦ u_β x u_β*, handle cocycle factors, surface cocycle, handle elements, and the principal-G-bundle genus-g partition function. (10 declarations; Turaev 1999; Turaev 2010; Dijkgraaf & Witten 1990)
- *theorem, exact match* — Unconditional crossed G-algebra structure and Frobenius nondegeneracy on K_θ[G], handle cocycle calculus and crossed-commutative comparison, monodromy selection, and commuting-torus / abelian bundle Verlinde formulas. (11 declarations; Turaev 1999; Turaev 2010; Dijkgraaf & Witten 1990)

**Sources**: [Turaev 2010](https://doi.org/10.4171/086), *Homotopy Quantum Field Theory*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Turaev 1999](https://doi.org/10.48550/arxiv.math/9910010), *Homotopy field theory in dimension 2 and group-algebras*; [Dijkgraaf & Witten 1990](https://doi.org/10.1007/bf02096988), *Topological gauge theories and group cohomology*


### Worked Finite-Group Examples for Cohomological Crossed $G$-Algebras and Bundle Verlinde Formulas

`PaperLib.AlgebraicTopology.Cobordism.HomotopyFieldTheory.BundleVerlindeExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HomotopyFieldTheory/BundleVerlindeExamples.lean) · 14 public theorems · 0 definitions · 317 lines

This module provides concrete finite-group worked examples (all proved under standard Lean axioms) illustrating `PaperLib.AlgebraicTopology.Cobordism.HomotopyFieldTheory.BundleVerlinde` and `PaperLib.RepresentationTheory.ProjectiveRepresentation.Abelian` on $S_3$, $C_3$, $V_4$, and $Q_8$:

1. **Symmetric group $S_3$ (`Equiv.Perm (Fin 3)`)**: non-commutative multiplication and nontrivial inner-conjugation action in $K_1[S_3]$ over any nontrivial commutative semiring or ring $K$.
2. **Cyclic group $C_3$ (`Multiplicative (ZMod 3)`)**: nontrivial twisted crossed $C_3$-algebra $\mathbb{Z}_\theta[C_3]$ for `PaperLib.groupCohomology.cyclicThreeCrossedCocycle`, exhibiting twisted multiplication $u_g^2 = -u_{g^2}$ alongside trivial handle commutator elements $H_\theta(\alpha, \beta) = 1$ and unit handle trace.
3. **Klein four-group $V_4$ (`TauCeti.KleinFour`)**: evaluation of the Pauli cocycle handle element $H_{\alpha_{\mathrm{Klein}}}(e_1, e_2) = (-1_K) \cdot 1$, nontrivial abelian genus-$1$ torus Verlinde phase $-\lvert S \rvert \cdot 1_K$, and separation from the untwisted torus count.
4. **Quaternion group $Q_8$ (`QuaternionGroup 2`)**: non-abelian genus-$1$ monodromy obstruction ($Z_{\mathrm{HQFT}} = 0$ on $[(a(1), x a(0))]$ for every factor set) contrasted with flat total commutator holonomy at genus $2$ on $[(a(1), x a(0)), (a(1), x a(0))]$, yielding the twisted surface-cocycle Verlinde formula and untwisted $Z_{\mathrm{Ver}}(\lambda, 2)$ recovery.

**Main results**

- `PaperLib.TwistedMonoidAlgebra.untwisted_perm_mul_ne_comm`, `PaperLib.TwistedMonoidAlgebra.untwisted_perm_conjAct_ne_self`, `PaperLib.CrossedGroupAlgebra.untwistedTwistedGroupAlgebra_perm_conjAct_ne_self`: non-abelian multiplication and inner-conjugation witnesses on $S_3$ in $K_1[S_3]$.
- `PaperLib.TwistedMonoidAlgebra.handleElem_cyclicThreeCrossedCocycle`, `PaperLib.TwistedMonoidAlgebra.of_mul_of_cyclicThreeCrossedCocycle`, `PaperLib.CrossedGroupAlgebra.exists_nontrivial_twistedGroupAlgebra`, `PaperLib.CrossedGroupAlgebra.twistedGroupAlgebra_cyclicThree_handleElem_eq_one`: nontrivial twisted crossed $C_3$-algebra witness and handle element triviality for a symmetric $2$-coboundary.
- `PaperLib.TwistedMonoidAlgebra.handleElem_kleinFour`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_kleinFour_genus_one`, `PaperLib.CrossedGroupAlgebra.exists_nontrivial_bundleVerlindePartition_commGroup`: Klein four-group Pauli cocycle handle element and nontrivial abelian genus-$1$ Verlinde sum.
- `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_quaternionGroup_genus_one`, `PaperLib.CrossedGroupAlgebra.totalCommutatorHolonomy_quaternionGroup_genus_two`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_quaternionGroup_genus_two`, `PaperLib.CrossedGroupAlgebra.bundleVerlindePartition_quaternionGroup_genus_two_one`: quaternion-group genus-$1$ monodromy obstruction and genus-$2$ Verlinde evaluations.

**Literature-linked results**

- *theorem, close match* — Non-abelian S_3 untwisted crossed-algebra witnesses in K_1[S_3] and nontrivial twisted C_3 crossed-algebra realization with trivial handle elements. (7 declarations; Turaev 1999; Turaev 2010)
- *theorem, close match* — Klein four-group Pauli 2-cocycle genus-1 torus phase and quaternion-group Q_8 genus-1 monodromy obstruction vs. genus-2 flat-monodromy Verlinde evaluation. (7 declarations; Turaev 1999; Turaev 2010; Dijkgraaf & Witten 1990)

**Sources**: [Turaev 2010](https://doi.org/10.4171/086), *Homotopy Quantum Field Theory*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Turaev 1999](https://doi.org/10.48550/arxiv.math/9910010), *Homotopy field theory in dimension 2 and group-algebras*; [Dijkgraaf & Witten 1990](https://doi.org/10.1007/bf02096988), *Topological gauge theories and group cohomology*


### Normalized Crossed $2$-Cocycles and Surface Holonomy Pairings

`PaperLib.AlgebraicTopology.Cobordism.HomotopyFieldTheory.CrossedCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HomotopyFieldTheory/CrossedCocycle.lean) · 49 public theorems · 12 definitions · 658 lines

This module develops Turaev's curried normalized crossed $2$-cocycles $\theta : G \to G \to A$ for Homotopy Quantum Field Theory (HQFT), bridges $K^\times$-valued normalized $2$-cocycles with normalized factor sets (`TauCeti.IsFactorSet`), establishes their pointwise abelian group structure and conjugation-invariant $2$-coboundaries, provides concrete nontrivial $C_3$ and non-abelian $S_3$ witnesses, and defines surface handle commutator holonomies (`PaperLib.groupCohomology.totalCommutatorHolonomy`) and accumulated surface $2$-cocycle pairings (`PaperLib.groupCohomology.surfaceCocyclePairing`) together with their concatenation laws.

**Main definitions**

- `PaperLib.groupCohomology.IsConjInvariantTwoCochain`, `PaperLib.groupCohomology.IsCrossedCommTwoCochain`, `PaperLib.groupCohomology.IsNormalizedTwoCocycle`, `PaperLib.groupCohomology.IsNormalizedCrossedCocycle`: diagonal conjugation invariance, crossed commutativity, normalized multiplicative $2$-cocycles, and normalized crossed $2$-cocycles on curried $2$-cochains $\theta : G \to G \to A$.
- `PaperLib.groupCohomology.normalizedTwoCocycleSubgroup`, `PaperLib.groupCohomology.normalizedCrossedCocycleSubgroup`, `PaperLib.groupCohomology.twoCoboundary`: pointwise subgroups of normalized (crossed) $2$-cocycles and $2$-coboundaries of $1$-cochains.
- `PaperLib.groupCohomology.cyclicThreeCochain`, `PaperLib.groupCohomology.cyclicThreeCrossedCocycle`: concrete non-constant normalized crossed $2$-cocycle on $C_3$.
- `PaperLib.groupCohomology.cohomologicalHandleFactor`, `PaperLib.groupCohomology.totalCommutatorHolonomy`, `PaperLib.groupCohomology.surfaceCocyclePairing`: single-handle cocycle factors, total surface commutator holonomy, and accumulated $2$-cocycle evaluation along handle holonomy lists.

**Main results**

- `PaperLib.groupCohomology.instIsFactorSetOfIsNormalizedTwoCocycle`, `PaperLib.groupCohomology.isNormalizedTwoCocycle_iff_isFactorSet`, `PaperLib.groupCohomology.isNormalizedCrossedCocycle_iff_isFactorSet`: one-way typeclass instance and exact equivalences bridging `IsNormalizedTwoCocycle` and `IsNormalizedCrossedCocycle` with `TauCeti.IsFactorSet`.
- `PaperLib.groupCohomology.isNormalizedTwoCocycle_twoCoboundary`, `PaperLib.groupCohomology.isNormalizedCrossedCocycle_twoCoboundary`: $2$-coboundaries of normalized (conjugation-invariant) $1$-cochains are normalized (crossed) $2$-cocycles.
- `PaperLib.groupCohomology.exists_nontrivial_isNormalizedCrossedCocycle`, `PaperLib.groupCohomology.exists_not_isNormalizedTwoCocycle`, `PaperLib.groupCohomology.exists_not_isNormalizedCrossedCocycle`, `PaperLib.groupCohomology.exists_not_isConjInvariantTwoCochain`, `PaperLib.groupCohomology.exists_not_isCrossedCommTwoCochain`: nontrivial $C_3$ crossed $2$-cocycle and separating non-tautology witnesses on $C_3$ and $S_3$.
- `PaperLib.groupCohomology.surfaceCocyclePairing_append`, `PaperLib.groupCohomology.surfaceCocyclePairing_append_of_isFactorSet`: twisted concatenation laws for surface $2$-cocycle pairings.

**Literature-linked results**

- *theorem, exact match* — Normalized crossed 2-cocycles θ : G → G → A, 2-coboundaries, cohomological handle factors, commutator holonomy, and closed-surface cocycle pairings. (8 declarations; Turaev 1999; Turaev 2010; Dijkgraaf & Witten 1990)
- *theorem, exact match* — Factor-set equivalence for normalized 2-cocycles, crossed-cocycle property of coboundaries and the nontrivial ℤ/3ℤ witness, and handle-concatenation multiplicativity of surface cocycle pairings. (4 declarations; Turaev 1999; Turaev 2010)

**Sources**: [Turaev 2010](https://doi.org/10.4171/086), *Homotopy Quantum Field Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Turaev 1999](https://doi.org/10.48550/arxiv.math/9910010), *Homotopy field theory in dimension 2 and group-algebras*; [Dijkgraaf & Witten 1990](https://doi.org/10.1007/bf02096988), *Topological gauge theories and group cohomology*


### Rescaled Direct Sums of Crossed $G$-Algebras and the Untwisted Group Algebra $K[G]$

`PaperLib.AlgebraicTopology.Cobordism.HomotopyFieldTheory.CrossedDirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HomotopyFieldTheory/CrossedDirectSum.lean) · 32 public theorems · 7 definitions · 532 lines

This module constructs Turaev's binary and finite $S$-indexed rescaled direct sums of crossed $G$-algebras (`PaperLib.CrossedGroupAlgebra.prod` and `PaperLib.CrossedGroupAlgebra.pi`), proves preservation of nondegeneracy under unit rescaling weights $\lambda_s \in K^\times$, and establishes the canonical untwisted crossed $G$-algebra structure on the group algebra $K[G]$ (`MonoidAlgebra K G`) together with concrete non-abelian $S_3$ and degenerate rescaled realizations.

**Main definitions**

- `PaperLib.CrossedGroupAlgebra.prod`: binary rescaled direct sum of crossed $G$-algebras on $L_1 \times L_2$ with pairing weights $\lambda_1, \lambda_2 \in K$.
- `PaperLib.CrossedGroupAlgebra.piAct`, `PaperLib.CrossedGroupAlgebra.pi`: finite $S$-indexed rescaled direct sum of crossed $G$-algebras on $\prod_{s \in S} L^{(s)}$ with pairing weights $\lambda : S \to K$.
- `PaperLib.MonoidAlgebra.sectorGrade`, `PaperLib.MonoidAlgebra.crossedEta`, `PaperLib.MonoidAlgebra.conjAct`, `PaperLib.CrossedGroupAlgebra.monoidAlgebra`: canonical untwisted crossed $G$-algebra structure on the group algebra $K[G]$ (`MonoidAlgebra K G`).

**Main results**

- `PaperLib.CrossedGroupAlgebra.prod_trace_apply`, `PaperLib.CrossedGroupAlgebra.IsNondegenerate.prod`, `PaperLib.CrossedGroupAlgebra.not_isNondegenerate_prod_zero_left`: trace formula, preservation of nondegeneracy for $\lambda_1, \lambda_2 \in K^\times$, and degeneracy when a nontrivial factor has weight $0$ in `PaperLib.CrossedGroupAlgebra.prod`.
- `PaperLib.CrossedGroupAlgebra.pi_trace_apply`, `PaperLib.CrossedGroupAlgebra.IsNondegenerate.pi`: trace formula and preservation of nondegeneracy for $\lambda : S \to K^\times$ in `PaperLib.CrossedGroupAlgebra.pi`.
- `PaperLib.CrossedGroupAlgebra.iSup_monoidAlgebra_grade`, `PaperLib.CrossedGroupAlgebra.instIsNondegenerateMonoidAlgebra`: full sector span and unconditional Frobenius nondegeneracy of `PaperLib.CrossedGroupAlgebra.monoidAlgebra`.
- `PaperLib.CrossedGroupAlgebra.monoidAlgebra_perm_mul_ne_comm`, `PaperLib.CrossedGroupAlgebra.monoidAlgebra_perm_conjAct_ne_self`, `PaperLib.CrossedGroupAlgebra.exists_nontrivial_isCrossed`, `PaperLib.CrossedGroupAlgebra.exists_nontrivial_isNondegenerate`, `PaperLib.CrossedGroupAlgebra.not_isNondegenerate_prod_zero`, `PaperLib.CrossedGroupAlgebra.exists_nontrivial_not_isNondegenerate`: non-abelian $S_3$ and degenerate rescaled direct-sum witnesses.

**Literature-linked results**

- *theorem, exact match* — Binary and finite indexed rescaled direct sums of crossed G-algebras and the untwisted group algebra K[G] with conjugation action and trace pairing. (3 declarations; Turaev 1999; Turaev 2010)
- *theorem, exact match* — Preservation of Frobenius nondegeneracy under rescaled direct sums (with invertible weights) and noncommutativity witness for K[S₃]. (4 declarations; Turaev 1999; Turaev 2010)

**Sources**: [Turaev 2010](https://doi.org/10.4171/086), *Homotopy Quantum Field Theory*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Turaev 1999](https://doi.org/10.48550/arxiv.math/9910010), *Homotopy field theory in dimension 2 and group-algebras*


### Crossed $G$-Algebras, Structural Identities, and Nondegenerate Frobenius Pairings

`PaperLib.AlgebraicTopology.Cobordism.HomotopyFieldTheory.CrossedGroupAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HomotopyFieldTheory/CrossedGroupAlgebra.lean) · 88 public theorems · 21 definitions · 977 lines

This module develops Turaev's crossed $G$-algebras (`PaperLib.CrossedGroupAlgebra` and the modular `Prop` mixin classes `PaperLib.CrossedGroupAlgebra.IsMulGradedSubmodule`, `PaperLib.CrossedGroupAlgebra.IsCrossedFrobeniusForm`, `PaperLib.CrossedGroupAlgebra.IsConjGradedAction`, `PaperLib.CrossedGroupAlgebra.IsActionInvariantForm`, `PaperLib.CrossedGroupAlgebra.IsTwistedCommutative`, and `PaperLib.CrossedGroupAlgebra.IsCrossed`) on associative unital $K$-algebras over a commutative ring $K$, providing the algebraic target-sector foundation for $(1+1)$-dimensional Homotopy Quantum Field Theories (HQFTs) with target $K(G, 1)$.

**Main definitions**

- `PaperLib.CrossedGroupAlgebra`: bundled crossed $G$-algebras over a commutative ring $K$.
- `PaperLib.CrossedGroupAlgebra.IsMulGradedSubmodule`, `PaperLib.CrossedGroupAlgebra.IsCrossedFrobeniusForm`, `PaperLib.CrossedGroupAlgebra.IsConjGradedAction`, `PaperLib.CrossedGroupAlgebra.IsActionInvariantForm`, `PaperLib.CrossedGroupAlgebra.IsTwistedCommutative`, `PaperLib.CrossedGroupAlgebra.IsCrossed`: modular `Prop` axiom classes at their natural algebraic generality, together with `PaperLib.CrossedGroupAlgebra.mkOfClass`.
- `PaperLib.CrossedGroupAlgebra.crossedTrace`, `PaperLib.CrossedGroupAlgebra.trace`: the Frobenius trace (counit) functional $\varepsilon(x) = \eta(x, 1)$.
- `PaperLib.CrossedGroupAlgebra.IsMulGradedSubmodule.gradeOneSubalgebra`, `PaperLib.CrossedGroupAlgebra.gradeOneSubalgebra`, `PaperLib.CrossedGroupAlgebra.commRingGradeOneSubalgebra`: the neutral-sector commutative $K$-subalgebra $L_1 \le L$.
- `PaperLib.CrossedGroupAlgebra.actAlgEquiv`, `PaperLib.CrossedGroupAlgebra.actAlgEquivHom`, `PaperLib.CrossedGroupAlgebra.actLinearEquiv`, `PaperLib.CrossedGroupAlgebra.actLinearEquivHom`, `PaperLib.CrossedGroupAlgebra.IsConjGradedAction.sectorConjLinearEquiv`, `PaperLib.CrossedGroupAlgebra.sectorConjLinearEquiv`: conjugation automorphisms and homogeneous sector equivalences $L_\alpha \simeq_K L_{\beta\alpha\beta^{-1}}$.
- `PaperLib.CrossedGroupAlgebra.IsNondegenerate`: two-sided nondegeneracy of the crossed Frobenius bilinear pairing $\eta$.

**Main results**

- `PaperLib.CrossedGroupAlgebra.gradeOneSubalgebra_mul_comm`, `PaperLib.CrossedGroupAlgebra.IsTwistedCommutative.sub_act_mul_eq_zero_of_mem_one`, `PaperLib.CrossedGroupAlgebra.le_center_of_iSup_eq_top`: commutativity of $L_1$, Turaev's annihilation identity $(\varphi_\beta(z) - z) y = 0$, and centrality of $L_1$ when sectors span.
- `PaperLib.CrossedGroupAlgebra.eta_eq_trace_mul`, `PaperLib.CrossedGroupAlgebra.trace_mul_comm`, `PaperLib.CrossedGroupAlgebra.trace_eq_zero_of_ne_one`, `PaperLib.CrossedGroupAlgebra.trace_act`: product-trace identification, symmetry, non-neutral vanishing, and $G$-invariance of the trace.
- `PaperLib.CrossedGroupAlgebra.isNondegenerate_iff`, `PaperLib.CrossedGroupAlgebra.isNondegenerate_iff_nondegenerate`, `PaperLib.CrossedGroupAlgebra.isNondegenerate_iff_separatingLeft`, `PaperLib.CrossedGroupAlgebra.isNondegenerate_iff_separatingRight`, `PaperLib.CrossedGroupAlgebra.isNondegenerate_iff_isFrobeniusFunctional`, `PaperLib.CrossedGroupAlgebra.isNondegenerate_iff_isSymmetricFrobeniusFunctional`, `PaperLib.CrossedGroupAlgebra.isNondegenerate_iff_injective`: characterizations of nondegenerate crossed Frobenius pairings bridged to `LinearMap.Nondegenerate`, `LinearMap.SeparatingLeft`, `LinearMap.SeparatingRight`, `LinearMap.IsFrobeniusFunctional`, and `LinearMap.IsSymmetricFrobeniusFunctional`.

**Literature-linked results**

- *theorem, exact match* — Turaev's crossed G-algebras: G-grading, symmetric associative orthogonal Frobenius form η, conjugation-graded G-action, twisted commutativity a b = φ_g(b) a, neutral commutative Frobenius subalgebra L₁, and nondegeneracy. (10 declarations; Turaev 1999; Turaev 2000; Turaev 2010)
- *theorem, exact match* — Commutativity and centrality of the neutral sector L₁, trace representation η(a, b) = tr(ab), trace symmetry, and equivalence of nondegeneracy with symmetric Frobenius functionals. (5 declarations; Turaev 1999; Turaev 2010)

**Sources**: [Turaev 2010](https://doi.org/10.4171/086), *Homotopy Quantum Field Theory*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Turaev 1999](https://doi.org/10.48550/arxiv.math/9910010), *Homotopy field theory in dimension 2 and group-algebras*; [Turaev 2000](https://doi.org/10.48550/arxiv.math/0005291), *Homotopy field theory in dimension 3 and crossed group-categories*


### Turaev--Turner Extended Frobenius Algebras and the Semisimple 2D Verlinde Formula

`PaperLib.AlgebraicTopology.Cobordism.HomotopyFieldTheory.ExtendedFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HomotopyFieldTheory/ExtendedFrobenius.lean) · 94 public theorems · 15 definitions · 1,252 lines

This module formalizes Turaev--Turner extended Frobenius algebras over a commutative ring $K$ — the algebraic classifying structures of unoriented 2-dimensional topological quantum field theories with an involution and cross-cap (Möbius) element — together with their Euler handle elements, oriented and unoriented closed-surface partition functions, rescaled binary and finite products, split semisimple extended Frobenius algebras $K^S$, Turaev's untwisted 2D Verlinde formula, and its bridge to the untwisted Dijkgraaf--Witten partition function of closed orientable surfaces.

**Main definitions**

- `PaperLib.ExtendedFrobeniusAlgebra`: Turaev--Turner extended Frobenius algebra over a commutative ring $K$ with `counit`, finite dual basis `(leftBasis, rightBasis)`, `involution`, and `mobius` element satisfying $\phi(\theta x) = \theta x$ and $\sum_i \phi(e_i) f_i = \theta^2$.
- `PaperLib.ExtendedFrobeniusAlgebra.handleElem`, `PaperLib.ExtendedFrobeniusAlgebra.orientedSurfacePartition`, `PaperLib.ExtendedFrobeniusAlgebra.unorientedSurfacePartition`: Euler handle element and oriented and unoriented closed-surface partition functions.
- `PaperLib.ExtendedFrobeniusAlgebra.self`, `PaperLib.ExtendedFrobeniusAlgebra.selfNeg`, `PaperLib.ExtendedFrobeniusAlgebra.reindex`, `PaperLib.ExtendedFrobeniusAlgebra.prod`, `PaperLib.ExtendedFrobeniusAlgebra.pi`: rank-$1$ ground-ring extended Frobenius algebras, dual-basis reindexing, and binary and finite $S$-indexed rescaled products with square-root weights $\mu \in K^\times$.
- `PaperLib.ExtendedFrobeniusAlgebra.semisimple`, `PaperLib.ExtendedFrobeniusAlgebra.verlindeHandlePow`, `PaperLib.ExtendedFrobeniusAlgebra.verlindePartition`, `PaperLib.ExtendedFrobeniusAlgebra.unorientedVerlindePartition`, `PaperLib.ExtendedFrobeniusAlgebra.dijkgraafWittenWeights`: split semisimple extended Frobenius algebra $K^S$, oriented and unoriented Verlinde sums, and Dijkgraaf--Witten weights.

**Main results**

- `PaperLib.ExtendedFrobeniusAlgebra.handleElem_mul_mobius`, `PaperLib.ExtendedFrobeniusAlgebra.sum_involution_mul_leftBasis_mul_rightBasis`, `PaperLib.ExtendedFrobeniusAlgebra.unorientedSurfacePartition_succ_right`: Dyck's relation $w\theta = \theta^3$, twisted copairing law $\sum_i \phi(x e_i) f_i = \theta^2 x$, and reduction $Z_E(N_{g, k + 1}) = \varepsilon(\theta^{2g + k + 1})$.
- `PaperLib.ExtendedFrobeniusAlgebra.isFrobeniusFunctional_counit`, `PaperLib.ExtendedFrobeniusAlgebra.isSymmetricFrobeniusFunctional_counit`: bridges to `TauCeti`'s `LinearMap.IsFrobeniusFunctional` and `LinearMap.IsSymmetricFrobeniusFunctional`.
- `PaperLib.ExtendedFrobeniusAlgebra.exists_nontrivial_extendedFrobeniusAlgebra`, `PaperLib.ExtendedFrobeniusAlgebra.not_exists_extendedFrobeniusAlgebra_counit_zero`: `[Nontrivial]` witnesses and non-vanishing of the counit.
- `PaperLib.ExtendedFrobeniusAlgebra.orientedSurfacePartition_prod`, `PaperLib.ExtendedFrobeniusAlgebra.unorientedSurfacePartition_prod`, `PaperLib.ExtendedFrobeniusAlgebra.orientedSurfacePartition_pi`, `PaperLib.ExtendedFrobeniusAlgebra.unorientedSurfacePartition_pi`: surface partition functions of rescaled products.
- `PaperLib.ExtendedFrobeniusAlgebra.semisimple_eq_reindex_pi`, `PaperLib.ExtendedFrobeniusAlgebra.orientedSurfacePartition_semisimple`, `PaperLib.ExtendedFrobeniusAlgebra.unorientedSurfacePartition_semisimple`, `PaperLib.ExtendedFrobeniusAlgebra.unorientedVerlindePartition_eq`, `PaperLib.ExtendedFrobeniusAlgebra.verlindePartition_eq`, `PaperLib.ExtendedFrobeniusAlgebra.verlindePartition_sq_eq`, `PaperLib.ExtendedFrobeniusAlgebra.verlindePartition_dijkgraafWittenWeights_eq`: 2D Verlinde formula and bridge to `PaperLib.CategoryTheory.Groupoid.dijkgraafWittenPartition`.

**Literature-linked results**

- *theorem, exact match* — Turaev-Turner extended Frobenius algebras (with involution and Möbius/crosscap element θ satisfying φ(θx) = θx and ∑ φ(eᵢ)fᵢ = θ²) classifying unoriented 2D TQFTs, handle elements, oriented/unoriented surface invariants, semisimple decompositions, and 2D Dijkgraaf-Witten weights. (8 declarations; Turaev & Turner 2006; Kock 2003)
- *theorem, exact match* — Dyck's relation wθ = θ³, closed-form oriented and unoriented surface partition functions for semisimple extended Frobenius algebras, 2D Verlinde formulas, and Dijkgraaf-Witten weight specialization. (7 declarations; Turaev & Turner 2006; Dijkgraaf & Witten 1990)

**Sources**: [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Turaev 2010](https://doi.org/10.4171/086), *Homotopy Quantum Field Theory*; [Turaev & Turner 2006](https://doi.org/10.2140/agt.2006.6.1069), *Unoriented topological quantum field theory and link homology*; [Dijkgraaf & Witten 1990](https://doi.org/10.1007/bf02096988), *Topological gauge theories and group cohomology*


### Projective Regular Representations, Frobenius Coproducts, and Matrix Intertwiners

`PaperLib.AlgebraicTopology.Cobordism.HomotopyFieldTheory.TwistedFrobeniusCoproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/HomotopyFieldTheory/TwistedFrobeniusCoproduct.lean) · 133 public theorems · 27 definitions · 1,417 lines

This module develops the twisted Frobenius coalgebra structure, left and right-inverse regular projective representations, edge-mode gauge invariance, iterated tensor-chain factorization, and projective matrix-coefficient intertwiners on `TauCeti.twistedMonoidAlgebra k G α`.

**Main definitions**

- `PaperLib.TwistedMonoidAlgebra.leftMul`, `PaperLib.TwistedMonoidAlgebra.leftMulEquiv`, `PaperLib.TwistedMonoidAlgebra.rightInvMul`, `PaperLib.TwistedMonoidAlgebra.rightInvMulEquiv`, `PaperLib.TwistedMonoidAlgebra.gaugeAction`, `PaperLib.TwistedMonoidAlgebra.gaugeActionHom`: left/right-inverse regular projective representations ($\alpha$, $\alpha^{-1}$) and edge-mode gauge action $r(h) \otimes \ell(h)$.
- `PaperLib.TwistedMonoidAlgebra.casimirElem`, `PaperLib.TwistedMonoidAlgebra.rawCoproduct`, `PaperLib.TwistedMonoidAlgebra.rawCoalgebra`, `PaperLib.TwistedMonoidAlgebra.normTrace`, `PaperLib.TwistedMonoidAlgebra.coproduct`, `PaperLib.TwistedMonoidAlgebra.normalizedCoalgebra`: unnormalized and normalized special Frobenius coalgebra structures on $k_\alpha[G]$.
- `PaperLib.TwistedMonoidAlgebra.tensorChain`, `PaperLib.TwistedMonoidAlgebra.chainProd`, `PaperLib.TwistedMonoidAlgebra.chainCocycle`, `PaperLib.TwistedMonoidAlgebra.pureTensorChain`, `PaperLib.TwistedMonoidAlgebra.iterMul`, `PaperLib.TwistedMonoidAlgebra.tensorChainAddEquiv`, `PaperLib.TwistedMonoidAlgebra.iterRawCoproduct`, `PaperLib.TwistedMonoidAlgebra.iterCoproduct`, `PaperLib.TwistedMonoidAlgebra.site0LeftMul`, `PaperLib.TwistedMonoidAlgebra.bondGaugeOp`: $(n+1)$-site tensor chains, iterated coproducts, and bond gauge operators.
- `PaperLib.IsProjectiveRep.dualTensorMatrixCoeff`, `PaperLib.IsProjectiveRep.matrixCoeffMap`, `PaperLib.TwistedMonoidAlgebra.kleinEndAlgEquivTwisted`, `PaperLib.TwistedMonoidAlgebra.kleinMatrixAlgEquivTwisted`: matrix-coefficient intertwiners and explicit Klein-four Pauli algebra isomorphisms onto $\mathrm{End}_k(k \times k)$ and $M_2(k)$.

**Main results**

- `PaperLib.TwistedMonoidAlgebra.isProjectiveRep_leftMulEquiv`, `PaperLib.TwistedMonoidAlgebra.isProjectiveRep_rightInvMulEquiv`, `PaperLib.TwistedMonoidAlgebra.isFrobenius_rawCoalgebra`, `PaperLib.TwistedMonoidAlgebra.isFrobenius_normalizedCoalgebra`, `PaperLib.TwistedMonoidAlgebra.mul'_comp_coproduct`, `PaperLib.TwistedMonoidAlgebra.gaugeAction_comp_rawCoproduct`, `PaperLib.TwistedMonoidAlgebra.gaugeAction_comp_coproduct`: Frobenius coalgebra structure, special shrinkability, and gauge invariance.
- `PaperLib.TwistedMonoidAlgebra.iterRawCoproduct_factorization`, `PaperLib.TwistedMonoidAlgebra.iterCoproduct_factorization`, `PaperLib.TwistedMonoidAlgebra.iterMul_comp_iterCoproduct`, `PaperLib.TwistedMonoidAlgebra.bondGaugeOp_comp_iterCoproduct`: iterated tensor-chain factorization, shrinkability, and bond gauge invariance.
- `PaperLib.CrossedGroupAlgebra.twistedGroupAlgebra_trace_rTensor_rawCoproduct`, `PaperLib.CrossedGroupAlgebra.twistedGroupAlgebra_trace_lTensor_rawCoproduct`: counit identities for `PaperLib.CrossedGroupAlgebra.twistedGroupAlgebra`.
- `PaperLib.IsProjectiveRep.rawCoproduct_dualTensorMatrixCoeff_tmul`, `PaperLib.IsProjectiveRep.matrixCoeffMap_mem_center_of_isProjectiveIntertwining`, `PaperLib.TwistedMonoidAlgebra.kleinMatrixAlgEquivTwisted_symm_pauli`, `PaperLib.TwistedMonoidAlgebra.not_surjective_ringHom_matrix_fin_two`: coproduct contraction, intertwiner centrality, Pauli matrix isomorphism, and the commutative-cocycle obstruction.

**Literature-linked results**

- *theorem, close match* — Left/right regular projective representations, Casimir element, Frobenius coproduct and coalgebra structures on K_θ[G], iterated coproduct chains, matrix-coefficient intertwiners, and the Klein four-group Pauli matrix algebra isomorphism. (9 declarations; Kock 2003; Turaev 2010; Dijkgraaf & Witten 1990)
- *theorem, close match* — Frobenius relation and coassociativity for the raw and normalized coproducts on K_θ[G], iterated tensor-chain factorization, and centrality of projective intertwiner matrix coefficients. (7 declarations; Kock 2003; Turaev 2010)

**Sources**: [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Turaev 2010](https://doi.org/10.4171/086), *Homotopy Quantum Field Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Dijkgraaf & Witten 1990](https://doi.org/10.1007/bf02096988), *Topological gauge theories and group cohomology*


### Morse Chain Complexes, Morse Inequalities, and Two-Index Normal Forms

`PaperLib.AlgebraicTopology.Cobordism.MorseComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/MorseComplex.lean) · 76 public theorems · 10 definitions · 829 lines

This module develops chain-rank, Betti-number, and boundary-rank invariants directly on Mathlib chain complexes `ChainComplex (ModuleCat R) ℕ`, bridges `TauCeti.Algebra.Homology.ModuleCat.Finrank`, `TauCeti.Algebra.Homology.EulerCharacteristic.ChainComplex`, and `TauCeti.Algebra.Homology.ShortComplex.ModuleCat` to prove exact rank-nullity decompositions, weak and strong Morse inequalities, and the Euler–Poincaré identity over division rings, introduces the two-index $(k, k + 1)$ normal-form mixin class `ChainComplex.IsTwoIndexComplex` with handle balance, and constructs the canonical contractible complex `ChainComplex.twoIndexComplex`.

**Main declarations**

- `CategoryTheory.ShortComplex.finrank_eq_homology_add_range`: exact dimension decomposition of a `ShortComplex (ModuleCat K)` with finite-dimensional middle term.
- `ChainComplex.chainRank`, `ChainComplex.bettiNumber`, `ChainComplex.boundaryRank`: degree-$k$ chain rank, Betti number, and incoming boundary rank of a `ChainComplex (ModuleCat R) ℕ`, with isomorphism and homotopy invariance (`ChainComplex.chainRank_congr`, `ChainComplex.bettiNumber_eq_of_homology_iso`, `ChainComplex.bettiNumber_congr`, `ChainComplex.bettiNumber_eq_of_homotopyEquiv`, `ChainComplex.boundaryRank_congr`).
- `ChainComplex.chainRank_zero`, `ChainComplex.chainRank_succ`, `ChainComplex.chainRank_sub_bettiNumber`, `ChainComplex.bettiNumber_le_chainRank`, `ChainComplex.alternating_boundaryRank_eq`, `ChainComplex.strong_morse_inequality`, `ChainComplex.euler_poincare_identity`: exact Morse rank equations, weak and strong Morse inequalities, and the Euler–Poincaré identity over a division ring.
- `ChainComplex.IsTwoIndexComplex`, `ChainComplex.IsTwoIndexComplex.boundaryRank_eq_zero_of_ne`, `ChainComplex.IsTwoIndexComplex.chainRank_self_eq_boundaryRank`, `ChainComplex.IsTwoIndexComplex.chainRank_succ_eq_boundaryRank`, `ChainComplex.IsTwoIndexComplex.chainRank_succ_eq_self`, `ChainComplex.IsTwoIndexComplex.sum_chainRank_eq_two_mul`: two-index $(k, k + 1)$ normal-form mixin class and critical-point balance $\sum_{i=0}^N c_i(C) = 2 c_k(C)$.
- `ChainComplex.twoIndexComplex`, `ChainComplex.twoIndexContractingHomotopy`, `ChainComplex.isZero_homology_twoIndexComplex`, `ChainComplex.isTwoIndexComplex_twoIndexComplex`, `ChainComplex.singleDegreeComplex`: canonical contractible two-index $(k, k + 1)$ chain complex of multiplicity $l$, its contracting chain homotopy, and concrete rational witnesses.

**Literature-linked results**

- *theorem, exact match* — Definitions of degree-k chain rank, Betti number, incoming boundary rank, two-index (k, k + 1) normal-form chain complexes, and canonical contractible two-index models. (5 declarations; Milnor 1963; Milnor 1965)
- *theorem, exact match* — Weak and strong Morse inequalities, alternating rank telescoping, the Euler-Poincare alternating sum identity, and handle balance in acyclic two-index complexes. (5 declarations; Milnor 1963; Smale 1960; Milnor 1965)

**Sources**: [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Smale 1960](https://doi.org/10.1090/s0002-9904-1960-10386-2), *Morse inequalities for a dynamical system*


### Topological Open Collars and Asymptotic Frontier Partitions

`PaperLib.AlgebraicTopology.Cobordism.OpenCollar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/OpenCollar.lean) · 81 public theorems · 16 definitions · 788 lines

This module develops topological open collars $c \colon H \times (0, 1) \to X$ modeled on open product cylinders over arbitrary cross-section topological spaces $H$, functorial collar transport and orientation reversal, asymptotic left and right adherence boundaries inside the topological frontier, disjoint collar frontier partitions, compact-Hausdorff frontier decomposition, and concrete cylinder boundary witnesses on $\mathrm{Bool} \times [0, 1]$.

**Main declarations**

- `OpenUnitInterval`: the open real unit interval $(0, 1) \subseteq \mathbb{R}$ equipped with the Euclidean subspace topology, midpoint basepoint `OpenUnitInterval.midpoint`, `Inhabited` instance, and nontriviality `OpenUnitInterval.instNontrivial`.
- `OpenUnitInterval.symmHomeomorph`: orientation-reversing involutive self-homeomorphism $t \mapsto 1 - t$ of `OpenUnitInterval`.
- `OpenUnitInterval.subintervalHomeomorph`: affine rescaling homeomorphism from `OpenUnitInterval` onto $(\alpha, \beta) \subseteq (0, 1)$ for $0 \le \alpha < \beta \le 1$, with explicit forward formula $(1 - s)\alpha + s\beta$ and inverse $(t - \alpha)/(\beta - \alpha)$.
- `OpenCollar`: universe-polymorphic bundled open topological embedding $c \colon H \times (0, 1) \to X$, equipped with `FunLike` coercion, extensionality, and functorial constructors `OpenCollar.id`, `OpenCollar.postcomp`, `OpenCollar.mapTarget`, `OpenCollar.codRestrict`, and `OpenCollar.dual`.
- `OpenCollar.closureSet`, `OpenCollar.frontierSet`, `OpenCollar.leftBoundary`, `OpenCollar.rightBoundary`: collar image closure, topological frontier, and asymptotic adherence boundaries $\partial_- c = \bigcap_{\varepsilon > 0} \overline{c(H \times (0, \varepsilon))}$ and $\partial_+ c = \bigcap_{\varepsilon > 0} \overline{c(H \times (1 - \varepsilon, 1))}$.
- `OpenCollar.frontierSet_eq_leftBoundary_union_rightBoundary`: when $H$ is compact and $X$ is Hausdorff, $\mathrm{fr}_X(\mathrm{im}(c)) = \partial_- c \cup \partial_+ c$.
- `IsCollarBoundaryPartition`: disjoint asymptotic frontier partition $\mathrm{fr}_W(S) = \partial_- c_1 \cup \partial_+ c_2$ with $\partial_- c_1 \cap \partial_+ c_2 = \emptyset$.
- `unitCylinderCollar`, `isCollarBoundaryPartition_unitCylinder`, `not_isCollarBoundaryPartition_univ`: open cylinder collar on `Bool × unitInterval` witnessing satisfiability and non-triviality of `IsCollarBoundaryPartition`.

**Literature-linked results**

- *theorem, close match* — Bundled open collar embeddings H x (0, 1) -> X, orientation-reversed dual collars, asymptotic left/right adherence boundaries, and disjoint frontier partition predicate. (7 declarations; Brown 1962; Hirsch 1976)
- *theorem, close match* — Closedness of asymptotic collar boundaries, compact-Hausdorff decomposition of the collar frontier into left and right boundaries, and cylinder vs. non-partitioned witnesses. (5 declarations; Brown 1962; Hirsch 1976; Munkres 2000)

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; Munkres 2000, *Topology*; [Brown 1962](https://doi.org/10.2307/1970177), *Locally Flat Imbeddings of Topological Manifolds*


### Pointed Pontryagin–Thom Collapse, Cylinder Boundaries, and Radial Smash Transfer

`PaperLib.AlgebraicTopology.Cobordism.PontryaginThom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/PontryaginThom.lean) · 132 public theorems · 29 definitions · 1,185 lines

Flags: 2 formalization caveats

Point-set, topological, homotopy-theoretic, and Hilbert-geometric foundations of the Pontryagin–Thom collapse on Alexandroff one-point compactifications, built on `TauCeti.onePointCollapse` and `TauCeti.Topology.Compactification.OnePoint.Map`: ambient and pointed tubular collapse with zero-section preimage recovery and ambient isotopy invariance; closed cylinder boundary embeddings and two-torsion in graded modules over semirings with $1 + 1 = 0$; and radial unit-sphere collapse, polar quotient bijections, and smashed fiberwise Becker–Gottlieb transfers on complemented subspaces of real inner product spaces. All theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Cobordism.PontryaginThom.tubularCollapse`, `PaperLib.Cobordism.PontryaginThom.pointedOnePointCollapse`, `PaperLib.Cobordism.PontryaginThom.thomZeroSection`, `PaperLib.Cobordism.PontryaginThom.zeroSectionIncl`, `PaperLib.Cobordism.PontryaginThom.tubularCollapseContinuousMap`, `PaperLib.Cobordism.PontryaginThom.pointedOnePointCollapseContinuousMap`, `PaperLib.Cobordism.PontryaginThom.pointedOnePointCollapseHomeomorph`, `PaperLib.Cobordism.PontryaginThom.tubularCollapseHomotopyOfAmbientIsotopy`, `PaperLib.Cobordism.PontryaginThom.openUnitTube`: ambient and pointed Pontryagin–Thom collapse maps, bundle zero-section locus, induced compactification homeomorphisms, ambient isotopy homotopies, and the translated open interval tube.
- `PaperLib.Cobordism.PontryaginThom.cylinderInl`, `PaperLib.Cobordism.PontryaginThom.cylinderInr`, `PaperLib.Cobordism.PontryaginThom.cylinderDoubleBoundary`, `PaperLib.Cobordism.PontryaginThom.cylinderFlipHomeomorph`: closed cylinder boundary inclusions, coproduct double-boundary map, and interval reflection homeomorphism.
- `PaperLib.Cobordism.PontryaginThom.SpherePolesRel`, `PaperLib.Cobordism.PontryaginThom.spherePolesSetoid`, `PaperLib.Cobordism.PontryaginThom.unitSphereRadialProj`, `PaperLib.Cobordism.PontryaginThom.spherePontryaginThom`, `PaperLib.Cobordism.PontryaginThom.spherePontryaginThomInv`, `PaperLib.Cobordism.PontryaginThom.spherePontryaginThomQuotientEquiv`, `PaperLib.Cobordism.PontryaginThom.sphereZeroSectionMap`, `PaperLib.Cobordism.PontryaginThom.sphereCollapseProj`, `PaperLib.Cobordism.PontryaginThom.sphereBeckerGottliebMap`: radial unit-sphere collapse, polar equivalence relation and quotient bijection, and point-set sphere Becker–Gottlieb map.
- `PaperLib.Cobordism.PontryaginThom.MemOrthogonalSphere`, `PaperLib.Cobordism.PontryaginThom.OrthogonalSphereRel`, `PaperLib.Cobordism.PontryaginThom.orthogonalSphereSetoid`, `PaperLib.Cobordism.PontryaginThom.pontryaginThomSmashId`, `PaperLib.Cobordism.PontryaginThom.pontryaginThomSmashIdInv`, `PaperLib.Cobordism.PontryaginThom.beckerGottliebFibreMap`, `PaperLib.Cobordism.PontryaginThom.orthogonalQuotientEquiv`: orthogonal-complement sphere relation, smashed Pontryagin–Thom collapse, fiberwise Becker–Gottlieb map, and smash quotient bijection.

**Main results**

- `PaperLib.Cobordism.PontryaginThom.surjective_tubularCollapse_iff`, `PaperLib.Cobordism.PontryaginThom.tubularCollapse_comp`, `PaperLib.Cobordism.PontryaginThom.pointedOnePointCollapse_comp`, `PaperLib.Cobordism.PontryaginThom.preimage_thomZeroSection_tubularCollapse`, `PaperLib.Cobordism.PontryaginThom.continuous_tubularCollapse`, `PaperLib.Cobordism.PontryaginThom.continuous_pointedOnePointCollapse`, `PaperLib.Cobordism.PontryaginThom.homotopic_tubularCollapseContinuousMap_of_ambientIsotopy`, `PaperLib.Cobordism.PontryaginThom.homotopic_tubularCollapseContinuousMap_openUnitTube`, `PaperLib.Cobordism.PontryaginThom.not_continuous_tubularCollapse_closedInterval`: contravariant functoriality, zero-section preimage recovery, continuity, ambient isotopy invariance, and real-line homotopy/sharpness results.
- `PaperLib.Cobordism.PontryaginThom.disjoint_range_cylinderInl_cylinderInr`, `PaperLib.Cobordism.PontryaginThom.range_cylinderDoubleBoundary`, `PaperLib.Cobordism.PontryaginThom.isClosedEmbedding_cylinderDoubleBoundary`, `PaperLib.Cobordism.PontryaginThom.involutive_cylinderFlipHomeomorph`, `PaperLib.Cobordism.PontryaginThom.cylinderFlipHomeomorph_comp_cylinderDoubleBoundary`, `PaperLib.Cobordism.PontryaginThom.gradedModule_add_self_eq_zero`, `PaperLib.Cobordism.PontryaginThom.gradedModule_two_nsmul_eq_zero`, `PaperLib.Cobordism.PontryaginThom.gradedModule_neg_eq_self`, `PaperLib.Cobordism.PontryaginThom.zmodTwo_one_add_one_eq_zero`, `PaperLib.Cobordism.PontryaginThom.int_one_add_one_ne_zero`: closed cylinder boundary embedding, reflection equivariance, and two-torsion in graded modules over semirings with $1 + 1 = 0$ (together with $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Z}$ contrast witnesses).
- `PaperLib.Cobordism.PontryaginThom.norm_exp_smul_unitSphere`, `PaperLib.Cobordism.PontryaginThom.log_norm_exp_smul_unitSphere`, `PaperLib.Cobordism.PontryaginThom.spherePontryaginThomInv_spherePontryaginThom`, `PaperLib.Cobordism.PontryaginThom.surjective_spherePontryaginThom`, `PaperLib.Cobordism.PontryaginThom.spherePolesRel_iff_spherePontryaginThom_eq`, `PaperLib.Cobordism.PontryaginThom.injective_sphereZeroSectionMap`, `PaperLib.Cobordism.PontryaginThom.preimage_sphereBeckerGottliebMap_infty`: radial invertibility, polar quotient characterization, and sphere Becker–Gottlieb basepoint preimage.
- `PaperLib.Cobordism.PontryaginThom.pontryaginThomSmashIdInv_pontryaginThomSmashId_of_notMem`, `PaperLib.Cobordism.PontryaginThom.surjective_pontryaginThomSmashId`, `PaperLib.Cobordism.PontryaginThom.beckerGottliebFibreMap_onePointMap_subtype`, `PaperLib.Cobordism.PontryaginThom.beckerGottliebFibreMap_congr`, `PaperLib.Cobordism.PontryaginThom.beckerGottliebFibreMap_onePointMap_linearIsometryEquiv`, `PaperLib.Cobordism.PontryaginThom.pontryaginThomSmashId_eq_iff_orthogonalSphereRel`: subspace restriction, isometric equivariance, and smash quotient characterization.

**Literature-linked results**

- *theorem, exact match* — Pontryagin-Thom open tubular collapse maps, ambient-isotopy collapse homotopies, cylinder double-boundary embeddings, and radial sphere/subspace Becker-Gottlieb collapse maps. (8 declarations; Thom 1954; Stong 1969; Becker & Gottlieb 1975)
- *theorem, close match* — Continuity, zero-section transverse preimage recovery, and ambient-isotopy invariance of Pontryagin-Thom collapse, cylinder boundary closedness, and isometric equivariance of fiberwise Becker-Gottlieb maps. (7 declarations; Thom 1954; Stong 1969; Becker & Gottlieb 1975)

**Sources**: [Stong 1969](https://doi.org/10.1515/9781400879977), *Notes on Cobordism Theory*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Thom 1954](https://doi.org/10.1007/bf02566923), *Quelques propriétés globales des variétés différentiables*; [Becker & Gottlieb 1975](https://doi.org/10.1016/0040-9383(75)90029-4), *The transfer map and fiber bundles*


### Stiefel–Borel Frame Moduli, Madsen–Tillmann Thom Stabilization, and Lefschetz Transfer Degree

`PaperLib.AlgebraicTopology.Cobordism.ThomStabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/ThomStabilization.lean) · 108 public theorems · 45 definitions · 1,166 lines

Orthogonal-complement geometry of stabilized sphere-bundle subspaces in $\ell_2$ direct sums, block-diagonal stabilization on general linear groups and Stiefel–Borel frame moduli, injectivity and equivariance of the Madsen–Tillmann Thom stabilization map, and the Lefschetz–Dold–Puppe computation of the sphere transfer degree.

**Main declarations**

- `Cobordism.ThomStabilization.sphereBundleSubspace`, `Cobordism.ThomStabilization.orthogonalSphereBundleSubspaceEquiv`, `Cobordism.ThomStabilization.sphereBundleNorthPole`, `Cobordism.ThomStabilization.sphereBundleSouthPole`
- `Cobordism.ThomStabilization.matBlockEmbed`, `Cobordism.ThomStabilization.glBlockEmbed`, `Cobordism.ThomStabilization.frameExtendLinear`, `Cobordism.ThomStabilization.frameExtendLinearL2`, `Cobordism.ThomStabilization.glFrameAct`, `Cobordism.ThomStabilization.grassmannianDirectSumInclude`
- `Cobordism.ThomStabilization.BorelFrameModuli`, `Cobordism.ThomStabilization.borelClassifyingMap`, `Cobordism.ThomStabilization.StiefelBorelFrameModuli`, `Cobordism.ThomStabilization.borelStabilizationMap`, `Cobordism.ThomStabilization.FiberwiseThomQuotient`, `Cobordism.ThomStabilization.mtThetaStabilizationFibre`, `Cobordism.ThomStabilization.mtThetaStabilizationQuotientMap`
- `Cobordism.ThomStabilization.southPoleRadialField`, `Cobordism.ThomStabilization.northPoleRadialField`, `Cobordism.ThomStabilization.sphereEulerChar`, `ChainComplex.lefschetzTrace`, `ChainComplex.lefschetzTrace_eq_of_homotopy`, `Cobordism.ThomStabilization.doldPuppePullback`, `Cobordism.ThomStabilization.doldPuppeTransfer`, `Cobordism.ThomStabilization.sphereChainComplex`

**Literature-linked results**

- *theorem, close match* — Definitions of Borel and Stiefel-Borel frame moduli, fiberwise Madsen-Tillmann Thom stabilization maps, chain-complex Lefschetz trace, and Dold-Puppe transfer. (9 declarations; Galatius, Madsen, Tillmann & Weiss 2009; Becker & Gottlieb 1975)
- *theorem, close match* — Injectivity and O(d)-equivariance of the Madsen-Tillmann Thom stabilization map, homotopy invariance of the Lefschetz trace, and Poincare-Hopf/Dold-Puppe identification of the sphere transfer degree with chi(S^n) = 1 + (-1)^n. (7 declarations; Galatius, Madsen, Tillmann & Weiss 2009; Becker & Gottlieb 1975; Hatcher 2002)

**Sources**: [Stong 1969](https://doi.org/10.1515/9781400879977), *Notes on Cobordism Theory*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; Hatcher 2002, *Algebraic topology*; [Galatius, Madsen, Tillmann & Weiss 2009](https://doi.org/10.1007/s11511-009-0036-9), *The homotopy type of the cobordism category*; [Becker & Gottlieb 1975](https://doi.org/10.1016/0040-9383(75)90029-4), *The transfer map and fiber bundles*


### Atiyah--Segal One-Dimensional Circle Traces, Dual-Pair Sewing, and Dimensional Reduction

`PaperLib.AlgebraicTopology.Cobordism.TopologicalFieldTheory.CircleTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/TopologicalFieldTheory/CircleTrace.lean) · 33 public theorems · 3 definitions · 535 lines

This module develops the one-dimensional cobordism trace calculus of explicit exact duality pairings in monoidal, braided, and symmetric monoidal categories, together with two-to-one dimensional circle compactification on symmetric and commutative Frobenius monoid objects:

- Explicit unitor-associator expansion (`ExactPairing.rightMate_eq`) of the right adjoint mate `ExactPairing.rightMate`, and the local circle trace (`ExactPairing.circleTrace`) and local circle dimension (`ExactPairing.circleDim`) attached to an explicit `ExactPairing X Y` in any braided monoidal category without global rigidity assumptions.
- Unit normalization (`ExactPairing.circleTrace_unit`, `ExactPairing.circleDim_unit`), left and right scalar extraction (`ExactPairing.circleTrace_scalar_whiskerRight_comp`, `ExactPairing.circleTrace_comp_scalar_whiskerRight`, `ExactPairing.circleTrace_comp_whiskerLeft_scalar`), and preadditive/$R$-linear additivity (`ExactPairing.circleTrace_add`, `ExactPairing.circleTrace_zero`, `ExactPairing.circleTrace_neg`, `ExactPairing.circleTrace_sub`, `ExactPairing.circleTrace_sum`, `ExactPairing.circleTrace_smul`).
- Atiyah--Segal sewing cyclicity (`ExactPairing.circleTrace_comm`) across distinct exact pairings in symmetric monoidal categories, conjugation invariance (`ExactPairing.circleTrace_conj`, `ExactPairing.circleTrace_conj_inv`), isomorphism invariance of local circle dimension (`ExactPairing.circleDim_congr`), and agreement with the canonical spherical/pivotal trace and quantum dimension in symmetric rigid categories (`ExactPairing.circleTrace_eq_trace`, `ExactPairing.circleTrace_eq_rightTrace`, `ExactPairing.circleDim_eq_quantumDim`).
- Left-multiplication endomorphisms (`leftMulHom`) of monoid objects and two-to-one-dimensional circle compactification on symmetric (hence in particular commutative) Frobenius monoid objects: braiding-free circle trace (`circleTrace_of_isSymmetricFrobeniusMonObj`), evaluation of `leftMulHom` against the incoming punctured torus (`circleTrace_leftMulHom`, `circleTrace_leftMulHom_eq_inPuncturedSurface`), identification of the circle trace of the `g`-th handle power with the genus-`(g + 1)` closed-surface partition function (`circleTrace_handlePow`, `circleDim_of_isSymmetricFrobeniusMonObj`), and nontrivial witnesses in `ModuleCat ℚ` (`circleDim_ratProd_apply_one`, `not_nonempty_rigidCategory_moduleCat_rat`).

**Main definitions**

- `PaperLib.CategoryTheory.ExactPairing.circleTrace`: local circle trace (one-dimensional defect partition function) of an endomorphism with respect to an explicit exact pairing in a braided monoidal category.
- `PaperLib.CategoryTheory.ExactPairing.circleDim`: local circle dimension of an explicit exact pairing in a braided monoidal category.
- `PaperLib.CategoryTheory.leftMulHom`: left-multiplication endomorphism of a monoid object by a state morphism.

**Main results**

- `PaperLib.CategoryTheory.ExactPairing.rightMate_eq`: explicit unitor-associator formula for the right adjoint mate of a morphism between exact pairings.
- `PaperLib.CategoryTheory.ExactPairing.circleTrace_comm`, `PaperLib.CategoryTheory.ExactPairing.circleTrace_conj`, `PaperLib.CategoryTheory.ExactPairing.circleDim_congr`: Atiyah--Segal sewing cyclicity, conjugation invariance, and isomorphism invariance of local circle dimension.
- `PaperLib.CategoryTheory.ExactPairing.circleTrace_unit`, `PaperLib.CategoryTheory.ExactPairing.circleDim_unit`, `PaperLib.CategoryTheory.ExactPairing.circleTrace_scalar_whiskerRight_comp`: unit normalization and scalar extraction.
- `PaperLib.CategoryTheory.ExactPairing.circleTrace_eq_trace`, `PaperLib.CategoryTheory.ExactPairing.circleTrace_eq_rightTrace`, `PaperLib.CategoryTheory.ExactPairing.circleDim_eq_quantumDim`: comparison with canonical spherical/pivotal traces and quantum dimension in symmetric rigid categories.
- `PaperLib.CategoryTheory.circleTrace_of_isSymmetricFrobeniusMonObj`, `PaperLib.CategoryTheory.circleTrace_leftMulHom`, `PaperLib.CategoryTheory.circleTrace_leftMulHom_eq_inPuncturedSurface`, `PaperLib.CategoryTheory.circleTrace_handlePow`, `PaperLib.CategoryTheory.circleDim_of_isSymmetricFrobeniusMonObj`: circle compactification of symmetric and commutative Frobenius monoid objects.
- `PaperLib.CategoryTheory.circleDim_ratProd_apply_one`, `PaperLib.CategoryTheory.not_nonempty_rigidCategory_moduleCat_rat`: nontrivial evaluation witness in the non-rigid symmetric monoidal category `ModuleCat ℚ`.

**Literature-linked results**

- *theorem, exact match* — Categorical trace and quantum dimension defined from an exact duality pairing in a braided monoidal category. (3 declarations; Kock 2003; Etingof, Gelaki, Nikshych & Ostrik 2015)
- *theorem, exact match* — Cyclic invariance of categorical circle traces and dimensional-reduction formula relating 2D handle operators to 1D circle traces. (6 declarations; Atiyah 1988; Kock 2003; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Atiyah 1988](https://doi.org/10.1007/bf02698547), *Topological quantum field theory*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; Etingof, Gelaki, Nikshych & Ostrik 2015, *Tensor Categories*


### Convolution Frobenius Algebras on Endomorphisms of Frobenius Monoid Objects

`PaperLib.AlgebraicTopology.Cobordism.TopologicalFieldTheory.ConvolutionEnd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/TopologicalFieldTheory/ConvolutionEnd.lean) · 71 public theorems · 22 definitions · 1,497 lines

This module develops the convolution algebra $\mathrm{End}_{\mathrm{conv}}(B)$ on endomorphisms of an internal Frobenius monoid object $B$ in a monoidal or braided monoidal category, the braided Abrams--Kock theorem without ambient symmetry, the convolution trace and Frobenius transpose, multiplicity-free biproduct decompositions, the simple-current graded convolution isomorphism $\mathrm{End}_{\mathrm{conv}}(B) \cong k[G]$, and a concrete witness in $\mathrm{Rep}_{\mathbb{Q}}(C_2)$.

**Main definitions**

- `PaperLib.CategoryTheory.FrobConvEnd` (`instRing`, `instCommRing`, `instAlgebra`, `homLinearEquiv`), `PaperLib.CategoryTheory.frobTranspose`, `PaperLib.CategoryTheory.convTrace`, `PaperLib.CategoryTheory.convTraceSimple`, `PaperLib.CategoryTheory.convPairing`, `PaperLib.CategoryTheory.biproductProj`, `PaperLib.CategoryTheory.frobConvEndEquivPi`, `PaperLib.CategoryTheory.simpleCurrentConvEquiv`
- `PaperLib.CategoryTheory.zmodTwoGradedRep`, `PaperLib.CategoryTheory.zmodTwoGradedFrobObj`, `PaperLib.CategoryTheory.zmodTwoUnitEquiv`, `PaperLib.CategoryTheory.zmodTwoGradedConvEquiv`

**Main results**

- `PaperLib.CategoryTheory.isCommComonObj_of_braided_commFrobenius`, `PaperLib.CategoryTheory.isCommMonObj_of_braided_cocommFrobenius`, `PaperLib.CategoryTheory.frobTranspose_eq_leftMate`, `PaperLib.CategoryTheory.frobTranspose_frobTranspose`, `PaperLib.CategoryTheory.convPairing_eq_circleTrace`, `PaperLib.CategoryTheory.isSymmetricFrobeniusFunctional_convTrace`
- `PaperLib.CategoryTheory.frobTraceForm_nondegenerate_of_biproduct`, `PaperLib.CategoryTheory.isSymmetricFrobeniusFunctional_convTrace_of_biproduct`, `PaperLib.CategoryTheory.simpleCurrent_isIso_mul_comp`, `PaperLib.CategoryTheory.convTrace_eq_sq_mul_identityTrace`, `PaperLib.CategoryTheory.convTrace_eq_identityTrace_of_one`, `PaperLib.CategoryTheory.isSymmetricFrobeniusFunctional_convTrace_of_simpleCurrent`
- `PaperLib.CategoryTheory.convTrace_zmodTwoGraded_eq_identityTrace`, `PaperLib.CategoryTheory.isSymmetricFrobeniusFunctional_convTrace_zmodTwoGraded`, `PaperLib.CategoryTheory.nontrivial_frobConvEnd_zmodTwoGraded`

**Literature-linked results**

- *theorem, narrower than source* — Convolution Frobenius algebra End_conv(B), Frobenius transpose involution, and semisimple/simple-current trace functional. (5 declarations; Kock 2003; Abrams 1996)
- *theorem, narrower than source* — Braided Abrams-Kock commutativity/cocommutativity duality, involutivity of Frobenius transpose, and symmetric Frobenius convolution traces. (5 declarations; Kock 2003; Abrams 1996; Lam 1999)

**Sources**: [Abrams 1996](https://doi.org/10.1142/s0218216596000333), *Two-dimensional topological quantum field theories and Frobenius algebras*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Finite-Group Dijkgraaf--Witten Theory, Group-Algebra Frobenius Traces, and Surface Holonomy Counts

`PaperLib.AlgebraicTopology.Cobordism.TopologicalFieldTheory.DijkgraafWitten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/TopologicalFieldTheory/DijkgraafWitten.lean) · 54 public theorems · 12 definitions · 841 lines

This module formalizes the algebraic and combinatorial core of untwisted finite-group Dijkgraaf--Witten topological gauge theory in two dimensions:

- **Group-algebra Frobenius trace and Casimir element** (`PaperLib.MonoidAlgebra.identityTrace`, `PaperLib.MonoidAlgebra.dijkgraafWittenCasimir`): the identity-coefficient trace $\tau_{R,G}\!\left(\sum_{g \in G} r_g e_g\right) = r_1$ on $R[G]$, its cyclic trace identity $\tau_{R,G}(xy) = \tau_{R,G}(yx)$, coefficient recovery $a_g = \tau_{R,G}(a e_{g^{-1}}) = \tau_{R,G}(e_{g^{-1}} a)$, the unconditional symmetric Frobenius functional property on $R[G]$ for arbitrary (finite or infinite) groups $G$ (contrasted with failure of the augmentation counit for nontrivial groups), finite dual-basis expansions, $R[G]$-centrality and multiplication value $|G| \cdot 1_{R[G]}$ of $\Omega_{R,G} = \sum_{g \in G} e_g \otimes e_{g^{-1}}$, and categorical Maschke separability of $R[G]$ in $\mathrm{ModuleCat}\, R$ when $|G| \cdot 1_R$ is a unit (contrasted with non-separability of $\mathbb{F}_2[C_2] \cong \mathbb{F}_2[\varepsilon]$ in characteristic $2$).
- **Surface commutator holonomy and Dijkgraaf--Witten state sums** (`PaperLib.Group.surfaceHolonomy`, `PaperLib.Group.surfaceHolonomyFiber`, `PaperLib.Group.holonomyCount`, `PaperLib.Group.dijkgraafWittenCount`): the genus-$g$ commutator holonomy map $H_{G,g}(a_0, b_0, \dots, a_{g-1}, b_{g-1}) = \prod_{i=0}^{g-1} [a_i, b_i]$, equivariance under diagonal conjugation and class-function invariance of holonomy fiber cardinalities $N_{G,g}(w z w^{-1}) = N_{G,g}(z)$, connected-sum multiplicativity and group convolution gluing $N_{G, g_1 + g_2}(z) = \sum_{x \in G} N_{G,g_1}(x) N_{G,g_2}(x^{-1} z)$, low-genus specializations ($g = 0$ unit delta, $g = 1$ commuting-pair count on the $2$-torus) and total fiber partition $\sum_{z \in G} N_{G,g}(z) = |G|^{2g}$, exact closed-form evaluation $Z^{\mathrm{DW}}_G(g) = |G|^{2g}$ for finite commutative groups ($4^g$ for $C_2$), and non-abelian separation on $S_3$ ($Z^{\mathrm{DW}}_{S_3}(1) = 18 < 36$).

**Main definitions**

- `PaperLib.MonoidAlgebra.identityTrace`, `PaperLib.MonoidAlgebra.dijkgraafWittenCasimir`, `PaperLib.MonoidAlgebra.dijkgraafWittenCasimirElement`: the identity-coefficient linear trace $\tau_{R,G} : R[G] \to R$, unnormalized Casimir tensor $\Omega_{R,G} \in R[G] \otimes_R R[G]$, and normalized categorical Casimir element in `ModuleCat R`.
- `PaperLib.Group.surfaceHolonomy`, `PaperLib.Group.surfaceHolonomyFiber`, `PaperLib.Group.holonomyCount`, `PaperLib.Group.dijkgraafWittenCount`: genus-$g$ commutator holonomy, holonomy fibers, and unnormalized Dijkgraaf--Witten partition counts.
- `PaperLib.Group.diagConjTuple`, `PaperLib.Group.surfaceHolonomyFiberConjEquiv`: diagonal conjugation on holonomy tuples and the induced bijection between conjugate holonomy fibers.

**Main results**

- `PaperLib.MonoidAlgebra.identityTrace_mul_comm`, `PaperLib.MonoidAlgebra.isFrobeniusFunctional_identityTrace`, `PaperLib.MonoidAlgebra.isSymmetricFrobeniusFunctional_identityTrace`, `PaperLib.MonoidAlgebra.not_isFrobeniusFunctional_lift_one_of_nontrivial`: traciality and unconditional symmetric Frobenius nondegeneracy of $\tau_{R,G}$, contrasted with degeneracy of the augmentation counit for nontrivial groups.
- `PaperLib.MonoidAlgebra.sum_identityTrace_mul_single_inv_smul`, `PaperLib.MonoidAlgebra.sum_identityTrace_single_mul_smul`, `PaperLib.MonoidAlgebra.sum_mul_single_tmul_single_inv`, `PaperLib.MonoidAlgebra.mul_dijkgraafWittenCasimir`: dual-basis expansions, Casimir centrality, and multiplication evaluation $\mu(\Omega_{R,G}) = |G| \cdot 1_{R[G]}$.
- `PaperLib.MonoidAlgebra.isSeparableMonObj_monoidAlgebra_of_isUnit_card`, `PaperLib.MonoidAlgebra.isSeparableMonObj_monoidAlgebra_rat_zmodTwo`, `PaperLib.MonoidAlgebra.not_isSeparableMonObj_monoidAlgebra_zmodTwo_charTwo`: Maschke separability in `ModuleCat R` when $|G|$ is invertible in $R$ and characteristic-$2$ counterexample on $C_2$.
- `PaperLib.Group.surfaceHolonomy_diagConjTuple`, `PaperLib.Group.holonomyCount_conj`: diagonal conjugation equivariance and class-function law.
- `PaperLib.Group.surfaceHolonomy_append`, `PaperLib.Group.holonomyCount_add`, `PaperLib.Group.dijkgraafWittenCount_add`: connected-sum multiplicativity and sewing convolution formulas.
- `PaperLib.Group.dijkgraafWittenCount_one`, `PaperLib.Group.sum_holonomyCount`, `PaperLib.Group.dijkgraafWittenCount_of_commGroup`, `PaperLib.Group.dijkgraafWittenCount_zmodTwo`, `PaperLib.Group.dijkgraafWittenCount_perm_finThree_one`: torus commuting-pair identity, total fiber sum, finite abelian closed form, $C_2$ specialization, and non-abelian $S_3$ evaluation.

**Literature-linked results**

- *theorem, exact match* — Group-algebra Frobenius trace on k[G], handle/Casimir element, surface commutator holonomy map, and Dijkgraaf-Witten partition count. (7 declarations; Dijkgraaf & Witten 1990; Freed & Quinn 1993)
- *theorem, exact match* — Symmetry of identityTrace, centrality and Maschke separability of k[G], conjugacy invariance, and genus-gluing additivity of holonomy counts. (7 declarations; Dijkgraaf & Witten 1990; Freed & Quinn 1993)

**Sources**: [Dijkgraaf & Witten 1990](https://doi.org/10.1007/bf02096988), *Topological gauge theories and group cohomology*; [Freed & Quinn 1993](https://doi.org/10.1007/bf02096860), *Chern-Simons theory with finite gauge group*


### Frobenius Coalgebra Handle Operators, Product Diagonalization, and the Khovanov Torus Formula

`PaperLib.AlgebraicTopology.Cobordism.TopologicalFieldTheory.FrobeniusAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/TopologicalFieldTheory/FrobeniusAlgebra.lean) · 42 public theorems · 3 definitions · 665 lines

This module specializes two-dimensional topological field theory operators from abstract monoidal categories to algebras equipped with coalgebra structures over a commutative semiring `R`, proves direct-product Frobenius stability and additive surface-scalar diagonalization, and computes the closed-surface partition scalars of the Khovanov dual-numbers Frobenius algebra `R[ε]`:

- The handle linear map (`PaperLib.Coalgebra.handleMap`), Euler element (`PaperLib.Coalgebra.eulerElem`), and genus-`g` closed-surface partition scalar (`PaperLib.Coalgebra.surfaceScalar`) of an `R`-algebra and `R`-coalgebra `A`.
- Nondegeneracy (`PaperLib.Coalgebra.IsFrobenius.isFrobeniusFunctional_counit`) and commutative symmetry (`PaperLib.Coalgebra.IsFrobenius.isSymmetricFrobeniusFunctional_counit`) of the counit of a Frobenius coalgebra, left and right Euler-multiplication identities and centrality (`PaperLib.Coalgebra.eulerElem_mem_center`), iterated handle-power and genus-addition formulas (`PaperLib.Coalgebra.surfaceScalar_eq_counit_eulerElem_pow`, `PaperLib.Coalgebra.surfaceScalar_add`), and concrete `PaperLib.ModuleCat` bridges to `PaperLib.CategoryTheory.handleOp`, `PaperLib.CategoryTheory.eulerHom`, `PaperLib.CategoryTheory.handlePow`, and `PaperLib.CategoryTheory.closedSurfaceInvariant`.
- Direct-product Frobenius coalgebras (`PaperLib.Prod.instCoalgebraIsFrobenius`), componentwise decomposition of `PaperLib.Coalgebra.handleMap` and `PaperLib.Coalgebra.eulerElem`, additive diagonalization of `PaperLib.Coalgebra.surfaceScalar`, and evaluations on `R` and `R × R`.
- Explicit handle map, nilpotent Euler element `2 * ε`, sphere (`0`), torus (`2`), and higher-genus (`0` for `g + 2`) surface scalars in `PaperLib.Khovanov`, together with the `ModuleCat ℚ` structural contrast between the special separable algebra `ℚ × ℚ` and the non-special non-separable Khovanov dual-numbers algebra `ℚ[ε]`.

**Main definitions**

- `PaperLib.Coalgebra.handleMap`: handle linear map `μ ∘ Δ : A →ₗ[R] A` of an `R`-algebra and `R`-coalgebra `A`.
- `PaperLib.Coalgebra.eulerElem`: Euler element `W(1) = μ(Δ(1)) : A` of an `R`-algebra and `R`-coalgebra `A`.
- `PaperLib.Coalgebra.surfaceScalar`: genus-`g` closed-surface partition scalar `ε(W^g(1)) : R`.
- `PaperLib.Prod.instCoalgebraIsFrobenius`: direct-product Frobenius coalgebra instance on `A × B`.

**Main results**

- `PaperLib.Coalgebra.IsFrobenius.isFrobeniusFunctional_counit`, `PaperLib.Coalgebra.IsFrobenius.isSymmetricFrobeniusFunctional_counit`, `PaperLib.Coalgebra.handleMap_apply_eq_mul_eulerElem`, `PaperLib.Coalgebra.handleMap_apply_eq_eulerElem_mul`, `PaperLib.Coalgebra.eulerElem_mem_center`, `PaperLib.Coalgebra.handleMap_pow_apply_eq_mul_pow`, `PaperLib.Coalgebra.handleMap_pow_apply_eq_pow_mul`, `PaperLib.Coalgebra.handleMap_pow_one`, `PaperLib.Coalgebra.surfaceScalar_eq_counit_eulerElem_pow`, `PaperLib.Coalgebra.surfaceScalar_add`: Frobenius counit functional, Euler centrality, and power formulas.
- `PaperLib.ModuleCat.handleOp_hom`, `PaperLib.ModuleCat.eulerHom_apply_one`, `PaperLib.ModuleCat.handlePow_hom`, `PaperLib.ModuleCat.closedSurfaceInvariant_apply_one`: module-category bridges to categorical cobordism operators.
- `PaperLib.Coalgebra.handleMap_prod_apply`, `PaperLib.Coalgebra.eulerElem_prod`, `PaperLib.Coalgebra.surfaceScalar_prod`, `PaperLib.Coalgebra.handleMap_self`, `PaperLib.Coalgebra.eulerElem_self`, `PaperLib.Coalgebra.surfaceScalar_self`, `PaperLib.Coalgebra.eulerElem_self_prod`, `PaperLib.Coalgebra.surfaceScalar_self_prod`: direct-product decomposition and split rank-`2` invariants.
- `PaperLib.Khovanov.handleMap_apply`, `PaperLib.Khovanov.handleMap_one`, `PaperLib.Khovanov.handleMap_eps`, `PaperLib.Khovanov.eulerElem_eq`, `PaperLib.Khovanov.eulerElem_sq`, `PaperLib.Khovanov.handleMap_sq`, `PaperLib.Khovanov.surfaceScalar_zero`, `PaperLib.Khovanov.surfaceScalar_one`, `PaperLib.Khovanov.surfaceScalar_add_two`, `PaperLib.Khovanov.isCommFrobeniusMonObj_khovanov`, `PaperLib.Khovanov.not_isSpecialFrobeniusMonObj_khovanov`, `PaperLib.Khovanov.ratProd_and_khovanov_contrast`: Khovanov dual-numbers surface invariants and `ℚ`-contrast with `ℚ × ℚ`.

**Literature-linked results**

- *theorem, exact match* — Handle operator, Euler/window element mu(Delta(1)), and closed genus-g surface scalar epsilon(e^g). (3 declarations; Kock 2003; Abrams 1996)
- *theorem, exact match* — Centrality of the handle element, genus-g closed-surface scalar identity, and verification on Khovanov's Frobenius algebra. (6 declarations; Abrams 1996; Khovanov 2000; Kock 2003)

**Sources**: [Abrams 1996](https://doi.org/10.1142/s0218216596000333), *Two-dimensional topological quantum field theories and Frobenius algebras*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*


### Symmetric and Commutative Frobenius Monoid Objects, Handle Operators, and Closed Surfaces

`PaperLib.AlgebraicTopology.Cobordism.TopologicalFieldTheory.HandleOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cobordism/TopologicalFieldTheory/HandleOperator.lean) · 67 public theorems · 11 definitions · 1,097 lines

This module develops the categorical cobordism calculus of symmetric, commutative, and special Frobenius monoid objects, handle (window) operators, Euler morphisms, punctured surfaces, and genus-`g` closed-surface partition functions in monoidal, braided, and symmetric monoidal categories:

- Symmetric and commutative Frobenius monoid objects (`IsSymmetricFrobeniusMonObj`, `IsCommFrobeniusMonObj`) in braided monoidal categories, unit instances (`isSymmetricFrobeniusMonObj_unit`, `isCommFrobeniusMonObj_unit`), transport along monoid-comonoid isomorphisms (`IsSymmetricFrobeniusMonObj.of_iso`, `IsCommFrobeniusMonObj.of_iso`), symmetry of commutative Frobenius monoids (`IsCommFrobeniusMonObj.instIsSymmetricFrobeniusMonObj`), braiding invariance of Frobenius coevaluation (`one_comul_braiding`), and the Abrams--Kock equivalence between commutativity and cocommutativity in symmetric monoidal categories (`isCommMonObj_iff_isCommComonObj`).
- The handle operator (`handleOp`), Euler morphism (`eulerHom`), iterated handle powers (`handlePow`), outgoing and incoming genus-`g` punctured surface morphisms (`outPuncturedSurface`, `inPuncturedSurface`), and genus-`g` closed-surface partition functions (`closedSurfaceInvariant`) in arbitrary monoidal categories.
- Module-endomorphism and comodule-endomorphism laws of `handleOp`, centrality of `eulerHom` (`mul_handleOp_eq_whiskerLeft`, `mul_handleOp_eq_whiskerRight`, `handleOp_comul_eq_whiskerLeft`, `handleOp_comul_eq_whiskerRight`, `leftUnitor_inv_eulerHom_mul`, `rightUnitor_inv_eulerHom_mul`, `eulerHom_central`), genus-addition neck-cutting and cylinder-gluing identities (`handlePow_add`, `outPuncturedSurface_comp_inPuncturedSurface`, `outPuncturedSurface_tensor_gluing`), and sphere and torus evaluations (`closedSurfaceInvariant_zero`, `closedSurfaceInvariant_one_eq_coevaluation_evaluation`).
- Special Frobenius monoid objects (`IsSpecialFrobeniusMonObj`), genus independence of special Frobenius invariants, and explicit separable bimodule splittings for special and window-invertible Frobenius monoid objects (`separableSplittingOfIsSpecialFrobeniusMonObj`, `isSeparableMonObj_of_isSpecialFrobeniusMonObj`, `separableSplittingOfIsIsoHandleOp`, `isSeparableMonObj_of_isIso_handleOp`), together with `ModuleCat` coalgebra/commutativity helpers (`PaperLib.ModuleCat.isCommMonObj_of_commRing`, `PaperLib.ModuleCat.comonObjOfCoalgebra_comul_hom`, `PaperLib.ModuleCat.comonObjOfCoalgebra_counit_hom`) and nontrivial positive and negative separation witnesses in `ModuleCat ℚ`.

**Main definitions**

- `PaperLib.CategoryTheory.IsSymmetricFrobeniusMonObj`, `PaperLib.CategoryTheory.IsCommFrobeniusMonObj`, `PaperLib.CategoryTheory.IsSpecialFrobeniusMonObj`: symmetric, commutative, and special Frobenius monoid objects.
- `PaperLib.CategoryTheory.handleOp`, `PaperLib.CategoryTheory.eulerHom`, `PaperLib.CategoryTheory.handlePow`, `PaperLib.CategoryTheory.outPuncturedSurface`, `PaperLib.CategoryTheory.inPuncturedSurface`, `PaperLib.CategoryTheory.closedSurfaceInvariant`: handle operators, Euler morphisms, punctured surfaces, and closed-surface partition functions.
- `PaperLib.CategoryTheory.separableSplittingOfIsSpecialFrobeniusMonObj`, `PaperLib.CategoryTheory.separableSplittingOfIsIsoHandleOp`: explicit separable bimodule splittings of multiplication.

**Main results**

- `PaperLib.CategoryTheory.one_comul_braiding`, `PaperLib.CategoryTheory.isCommMonObj_iff_isCommComonObj`: braiding invariance of Frobenius coevaluation and the Abrams--Kock equivalence between commutativity and cocommutativity.
- `PaperLib.CategoryTheory.mul_handleOp_eq_whiskerLeft`, `PaperLib.CategoryTheory.mul_handleOp_eq_whiskerRight`, `PaperLib.CategoryTheory.handleOp_comul_eq_whiskerLeft`, `PaperLib.CategoryTheory.handleOp_comul_eq_whiskerRight`, `PaperLib.CategoryTheory.eulerHom_central`: module-endomorphism and comodule-endomorphism laws of `handleOp` and centrality of `eulerHom`.
- `PaperLib.CategoryTheory.outPuncturedSurface_comp_inPuncturedSurface`, `PaperLib.CategoryTheory.outPuncturedSurface_tensor_gluing`, `PaperLib.CategoryTheory.closedSurfaceInvariant_one_eq_coevaluation_evaluation`: neck-cutting, cylinder gluing, and genus-`1` partition function evaluation.
- `PaperLib.CategoryTheory.isSeparableMonObj_of_isSpecialFrobeniusMonObj`, `PaperLib.CategoryTheory.isSeparableMonObj_of_isIso_handleOp`: separability of special and window-invertible Frobenius monoid objects.
- `PaperLib.ModuleCat.isCommMonObj_of_commRing`, `PaperLib.ModuleCat.comonObjOfCoalgebra_comul_hom`, `PaperLib.ModuleCat.comonObjOfCoalgebra_counit_hom`: `ModuleCat` commutativity and coalgebra structure bridges.

**Literature-linked results**

- *theorem, exact match* — Categorical symmetric/commutative/special Frobenius monoid objects, handle/Euler morphisms, and punctured/closed surface cobordism operators. (8 declarations; Kock 2003; Abrams 1996)
- *theorem, exact match* — Equivalence of commutativity and cocommutativity for Frobenius monoids, gluing factorization, and separable splitting for special Frobenius objects. (5 declarations; Kock 2003; Abrams 1996)

**Sources**: [Abrams 1996](https://doi.org/10.1142/s0218216596000333), *Two-dimensional topological quantum field theories and Frobenius algebras*; [Kock 2003](https://doi.org/10.1017/cbo9780511615443), *Frobenius Algebras and 2D Topological Quantum Field Theories*; [Atiyah 1988](https://doi.org/10.1007/bf02698547), *Topological quantum field theory*


