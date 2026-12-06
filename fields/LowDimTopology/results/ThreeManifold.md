# Three Manifold

Area `PaperLib.LowDimTopology.ThreeManifold` of DeepMind's PaperLib: 13 modules, 648 public theorems, 195 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HeegaardLensTorsionLinking/HeegaardLensLinking` | 45 | Heegaard Genus, Lens-Space Torsion Linking Forms, and Classification |
| `LensHeegaardSplittingInterop/FrontierCurveBridge` | 71 | Lens Space Heegaard Frontier Identifications, Order-One Sphere Gluing, and Curve Homology Bridge |
| `LensReidemeisterTorsion/FranzLensClassification` | 17 | Lens Space Linking Form, Franz Independence Lemma, and Reidemeister Torsion Classification |
| `MappingTorus` | 36 | Topology, Structural Homeomorphisms, and Fundamental Group of Mapping Tori |
| `MappingTorusRank` | 11 | Fundamental Group Finite Generation and Rank Bounds for Mapping Tori |
| `SeifertOrbifoldAlexander/SeifertOrbifoldAlexander` | 104 | Seifert-Fibered Orbifold Euler Invariants, Presentations, and Alexander Norm |
| `SolidTorusNeighborhood/Automorphism` | 117 | Core Homotopy Type, Framing Symmetries, and the Meridian-Stabilizing Parabolic Group |
| `SolidTorusNeighborhood/CoreOrientation` | 35 | Core-Derivative Orientation Calculus in the Three-Sphere |
| `SolidTorusNeighborhood/HopfLink` | 32 | The Standard Hopf Link and Its Solid-Torus Link Neighborhood |
| `SolidTorusNeighborhood/HopfShell` | 33 | Concentric Torus Shell, Homotopy Type, and Preferred Framing of the Hopf Link |
| `SolidTorusNeighborhood/LinkExterior` | 12 | Link Exterior Frontier Decomposition, Half-Radius Interior Placement, and Reindexing |
| `SolidTorusNeighborhood/RadialCollar` | 91 | Radial Scaling, Collar Decompositions, and Shrunken Knot Exteriors |
| `ThurstonSeminorm` | 44 | Surface Complexity, Lattice Seminorms, and the Thurston Seminorm |

### Heegaard Genus, Lens-Space Torsion Linking Forms, and Classification

`PaperLib.LowDimTopology.ThreeManifold.HeegaardLensTorsionLinking.HeegaardLensLinking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/HeegaardLensTorsionLinking/HeegaardLensLinking.lean) · 45 public theorems · 29 definitions · 1,282 lines

Flags: 1 formalization caveat

This module develops the integral symplectic algebra of genus-`g` Heegaard splittings on Mathlib's canonical symplectic group `Matrix.symplecticGroup (Fin g) ℤ`, stabilization and connected-sum subadditivity, genus-one lens spaces `L(p, q)` together with their fundamental groups and Seifert–Poincaré torsion linking forms, Whitehead's quadratic-residue homotopy classification, and the Bonahon–Brody handlebody classification.

**Main definitions**

- `PaperLib.LowDimTopology.ThreeManifold.HeegaardGluing`: genus-`g` Heegaard gluing matrices in `Matrix.symplecticGroup (Fin g) ℤ`, block accessors, `heegaardPresentationMap`, and `heegaardFirstHomology`.
- `PaperLib.LowDimTopology.ThreeManifold.IsHandlebodyMatrix`, `PaperLib.LowDimTopology.ThreeManifold.HandlebodyEquiv`: meridian-preserving lower block-triangular symplectic matrices and handlebody equivalence.
- `PaperLib.LowDimTopology.ThreeManifold.s3Gluing`, `PaperLib.LowDimTopology.ThreeManifold.heegaardConnectedSum`, `PaperLib.LowDimTopology.ThreeManifold.heegaardStabilize`: connected sums and stabilization of Heegaard gluing matrices.
- `PaperLib.LowDimTopology.ThreeManifold.lensSpaceGluing`, `PaperLib.LowDimTopology.ThreeManifold.lensSpaceLinkingForm`, `PaperLib.LowDimTopology.ThreeManifold.Genus1ExtendedEquiv`: genus-one lens space gluing matrices, the Seifert–Poincaré torsion linking form `ℤ/pℤ × ℤ/pℤ → ℚ/ℤ`, and extended genus-one handlebody equivalence.

**Main results**

- `PaperLib.LowDimTopology.ThreeManifold.mem_symplecticGroup_g1_iff_det`: genus-one characterization `M ∈ Matrix.symplecticGroup (Fin 1) ℤ ↔ M.det = 1`.
- `PaperLib.LowDimTopology.ThreeManifold.firstHomology_finrank_le`, `PaperLib.LowDimTopology.ThreeManifold.firstHomology_fg`: rank and generator bounds for `H₁`.
- `PaperLib.LowDimTopology.ThreeManifold.heegaardStabilization_connectedSum_subadd`: stabilization invariance, connected-sum homology product, and presentation-genus subadditivity.
- `PaperLib.LowDimTopology.ThreeManifold.lensSpace_piOne_iso_firstHomology`: agreement between `π₁(TauCeti.LensSpace p ![1, q])` and `H₁` of `lensSpaceGluing`.
- `PaperLib.LowDimTopology.ThreeManifold.lensSpace_torsionLinkingForm_qOverP`: explicit formula, symmetry, bi-additivity, and nondegeneracy of `lensSpaceLinkingForm`.
- `PaperLib.LowDimTopology.ThreeManifold.lensSpace_homotopyClass_quadraticResidue`: Whitehead's quadratic-residue criterion for oriented and unoriented linking-form isometries.
- `PaperLib.LowDimTopology.ThreeManifold.genus1ExtendedEquiv_lensSpace_iff`: Bonahon–Brody classification `q₂ ≡ ±q₁^{±1} (mod p)` of genus-one lens-space gluing matrices.
- Concrete separations for `L(5, 1)` vs `L(5, 2)`, `L(7, 1)` vs `L(7, 2)`, and `L(7, 1)` vs `L(7, 3)`.

**Literature-linked results**

- *theorem, close match* — Symplectic Heegaard gluing matrices in Sp(2g, Z), handlebody equivalence, stabilization, connected sum, and subadditivity g(M1 # M2) &lt;= g(M1) + g(M2). (7 declarations; Hempel 2004; Saveliev 1999)
- *theorem, exact match* — Seifert torsion linking form on H_1(L(p, q)) ~= Z/pZ, Whitehead's quadratic-residue homotopy classification, and explicit L(5,1) vs L(5,2) and L(7,1) vs L(7,2), L(7,3) witnesses. (8 declarations; Whitehead 1941; Alexander 1919)
- *theorem, exact match* — Reidemeister–Brody–Bonahon–Otal classification of genus-1 Heegaard splittings of lens spaces: q2 ≡ ±q1 or q1 * q2 ≡ ±1 (mod p), separating L(7, 1) from L(7, 2). (4 declarations; Reidemeister 1935; Brody 1960; Bonahon & Otal 1983)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*; [Saveliev 1999](https://doi.org/10.1515/9783110806359), *Lectures on the Topology of 3-Manifolds*; [Whitehead 1941](https://doi.org/10.2307/1970465), *On Incidence Matrices, Nuclei and Homotopy Types*; [Alexander 1919](https://doi.org/10.1090/s0002-9947-1919-1501131-0), *Note on Two Three-Dimensional Manifolds with the Same Group*; [Reidemeister 1935](https://doi.org/10.1007/bf02940717), *Homotopieringe und Linsenräume*; [Brody 1960](https://doi.org/10.2307/1969884), *The Topological Classification of the Lens Spaces*; [Bonahon & Otal 1983](https://doi.org/10.24033/asens.1455), *Scindements de Heegaard des espaces lenticulaires*


### Lens Space Heegaard Frontier Identifications, Order-One Sphere Gluing, and Curve Homology Bridge

`PaperLib.LowDimTopology.ThreeManifold.LensHeegaardSplittingInterop.FrontierCurveBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/LensHeegaardSplittingInterop/FrontierCurveBridge.lean) · 71 public theorems · 19 definitions · 1,332 lines

This module establishes the interoperability bridge between the three-dimensional lens-space genus-one Heegaard splitting `TauCeti.LensSpace.heegaardSplitting`, the solid-torus cover and quotient parametrizations `TauCeti.LensSpace.leftCover`, `TauCeti.LensSpace.rightCover`, `TauCeti.LensSpace.leftEmbedding`, `TauCeti.LensSpace.rightEmbedding`, the general 3-manifold handlebody-frontier homeomorphisms `TauCeti.HeegaardSplitting.surfaceHomeomorphFrontierLeft` and `TauCeti.HeegaardSplitting.surfaceHomeomorphFrontierRight`, the order-one sphere identification `TauCeti.LensSpace.homeomorphSphereOne`, the singular first homology of `TauCeti.LensSpace`, and the combinatorial curve homology of the genus-one Heegaard diagram `TauCeti.HeegaardRegionSystem.lensSpace`.

**Main definitions**

- `LowDimTopology.LensHeegaardSplittingInterop.leftFrontierSurfaceHomeomorph` and `LowDimTopology.LensHeegaardSplittingInterop.rightFrontierSurfaceHomeomorph`: homeomorphisms `Circle × Circle ≃ₜ (TauCeti.LensSpace.heegaardSplitting m ℓ).surface` induced by the left and right solid-torus boundary inclusions.
- `LowDimTopology.LensHeegaardSplittingInterop.coverGluingMatrix` and `LowDimTopology.LensHeegaardSplittingInterop.lensGluingMatrix`: determinant-`-1` matrices in `GL (Fin 2) ℤ` governing the boundary transition between the left and right solid-torus parametrizations on `S³` and on `L(m; ℓ₀, ℓ₁)`.
- `LowDimTopology.LensHeegaardSplittingInterop.leftPieceHomeomorphHandlebody` and `LowDimTopology.LensHeegaardSplittingInterop.rightPieceHomeomorphHandlebody`: handlebody identifications of the left and right pieces of `heegaardSplitting m ℓ` induced by a solid-torus model `eH : SolidTorus ≃ₜ handlebody 1`.
- `LowDimTopology.LensHeegaardSplittingInterop.lensSpaceFirstHomologyAddEquiv` and `LowDimTopology.LensHeegaardSplittingInterop.lensSpaceFirstHomologyLinearEquiv`: canonical basepoint-independent identifications of the singular first homology of `TauCeti.LensSpace p ℓ` with `ZMod p`.
- `LowDimTopology.LensHeegaardSplittingInterop.lensCurveHomologyFirstHomologyEquiv`, `LowDimTopology.LensHeegaardSplittingInterop.lensCurveHomology_firstHomology_zmodP`: canonical additive equivalence between the curve homology of `TauCeti.HeegaardRegionSystem.lensSpace p q r` and the singular first homology of `TauCeti.LensSpace p ℓ`, together with its full bridge characterization theorem.

**Main results**

- `LowDimTopology.LensHeegaardSplittingInterop.lensSpace_heegaardSurface_eq`, `LowDimTopology.LensHeegaardSplittingInterop.range_leftEmbedding_boundaryInclusion`, `LowDimTopology.LensHeegaardSplittingInterop.range_rightEmbedding_boundaryInclusion`: identification of the Heegaard surface of `LensSpace m ℓ` with the image of the Clifford torus and with the boundary ranges of both solid-torus embeddings.
- `LowDimTopology.LensHeegaardSplittingInterop.rightCover_coverGluingMatrix_boundaryInclusion`, `LowDimTopology.LensHeegaardSplittingInterop.rightEmbedding_lensGluingMatrix_boundaryInclusion`, `LowDimTopology.LensHeegaardSplittingInterop.lensCover_frontierHomeomorph_compat`: exact gluing compatibility of cover embeddings, quotient embeddings, and 3-manifold handlebody frontier homeomorphisms.
- `LowDimTopology.LensHeegaardSplittingInterop.lensSpaceOne_sphereGluing_simp`: order-one (`m = 1`) reduction of the lens-space splitting and solid-torus embeddings to the Clifford Heegaard splitting on `S³`.
- `LowDimTopology.LensHeegaardSplittingInterop.lensSpaceFirstHomologyAddEquivOfLift_eq`, `LowDimTopology.LensHeegaardSplittingInterop.leftCoreLoop_homologyClass`, `LowDimTopology.LensHeegaardSplittingInterop.rightCoreLoop_homologyClass`, `addOrderOf_lensCurveHomologyFirstHomologyEquiv_epsilon_succ`: basepoint/lift independence of the `ZMod p` homology presentation, core-circle homology classes `(ℓ 1)⁻¹` and `(ℓ 0)⁻¹`, order-`p` generator classes, and concrete `p = 3`, `p = 2`, and `p = 1` witnesses.

**Literature-linked results**

- *theorem, close match* — Genus-1 Clifford torus decomposition of LensSpace m l into two solid tori with explicit orientation-reversing GL_2(Z) boundary gluing matrix. (7 declarations; Rolfsen 1976; Bonahon & Otal 1983)
- *theorem, exact match* — Basepoint-independent isomorphism H_1(L(p, q); Z) ~= Z/pZ identifying the core circle homology classes with boundary curve quotient classes. (6 declarations; Hatcher 2002)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Bonahon & Otal 1983](https://doi.org/10.24033/asens.1455), *Scindements de Heegaard des espaces lenticulaires*


### Lens Space Linking Form, Franz Independence Lemma, and Reidemeister Torsion Classification

`PaperLib.LowDimTopology.ThreeManifold.LensReidemeisterTorsion.FranzLensClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/LensReidemeisterTorsion/FranzLensClassification.lean) · 17 public theorems · 19 definitions · 1,396 lines

Homotopy and homeomorphism classification of 3D lens spaces `L(p, q)` via the torsion linking form, the twisted cellular chain complex and Reidemeister torsion, and Franz's independence lemma for cyclotomic units (Turaev, *Introduction to Combinatorial Torsions*, Ch. II), under standard Lean axioms:

1. Linking form and homotopy classification (`lensLinkingForm`, `HasIsometricLensLinkingForm`, `lensSpace_linkingForm_homotopyEquiv_iff`, `lensSpace_linkingForm_homotopyEquiv_zmod_iff`, `hasIsometricLensLinkingForm_seven_one_two`, `not_hasIsometricLensLinkingForm_five_one_two`).
2. Twisted cellular chain complex and Reidemeister torsion (`lensCellCount`, `lensTwistedChainComplex`, `lensCellularBasis`, `lensTwistedChainComplex_acyclic`, `lensReidemeisterTorsion`, `lensTwistedChainComplex_reidemeisterTorsion`, `lensTwistedChainComplex_reidemeisterTorsion_eq`).
3. Franz's independence lemma (`franzIndependence_cyclotomicUnits_lemma`, `franzIndependence_cyclotomicUnits_int_mul`).
4. Reidemeister torsion classification (`HasEquivalentLensTorsion`, `lensSpace_reidemeisterTorsion_classify`, `lens71_homotopyEquiv_not_homeomorph_lens72`).

**Public declarations** (extracted from source; the module docstring lists none)

`lensLinkingForm`, `lensLinkingForm_apply`, `HasIsometricLensLinkingForm`, `hasIsometricLensLinkingForm_def`, `lensSpace_linkingForm_homotopyEquiv_iff`, `lensSpace_linkingForm_homotopyEquiv_zmod_iff`, `hasIsometricLensLinkingForm_seven_one_two`, `not_hasIsometricLensLinkingForm_five_one_two`, `lensCellCount`, `lensCellCount_of_mem`, `lensCellCount_of_not_mem`, `lensTwistedChainComplex`, `lensCellularBasis`, `lensTwistedChainComplex_acyclic`, `lensReidemeisterTorsion`, `lensReidemeisterTorsion_apply`, `lensTwistedChainComplex_reidemeisterTorsion`, `lensTwistedChainComplex_reidemeisterTorsion_eq`, `franzIndependence_cyclotomicUnits_lemma`, `franzIndependence_cyclotomicUnits_int_mul`, `HasEquivalentLensTorsion`, `hasEquivalentLensTorsion_def`, `lensSpace_reidemeisterTorsion_classify`, `lens71_homotopyEquiv_not_homeomorph_lens72`

**Literature-linked results**

- *theorem, exact match* — Whitehead homotopy-equivalence classification of 3D lens spaces via isometry of Z/pZ linking forms. (4 declarations; Whitehead 1941)
- *theorem, exact match* — Four-term twisted cellular chain complex of L(p; q1, q2), its acyclicity and Reidemeister torsion tau = (zeta^r - 1)(zeta - 1) in Q(zeta_p)^x, and Franz's cyclotomic unit independence lemma. (6 declarations; Turaev 2001; Franz 1935; Milnor 1966)
- *theorem, exact match* — Reidemeister–Franz–Turaev torsion classification of 3-dimensional lens spaces and distinction of homotopy-equivalent non-homeomorphic L(7, 1) and L(7, 2). (3 declarations; Reidemeister 1935; Turaev 2001; Alexander 1919)

**Sources**: [Turaev 2001](https://doi.org/10.1007/978-3-0348-8321-4), *Introduction to Combinatorial Torsions*; [Milnor 1966](https://doi.org/10.1090/s0002-9904-1966-11484-2), *Whitehead torsion*; [Whitehead 1941](https://doi.org/10.2307/1970465), *On Incidence Matrices, Nuclei and Homotopy Types*; [Franz 1935](https://doi.org/10.1515/crll.1935.173.245), *Über die Torsion einer Überdeckung.*; [Reidemeister 1935](https://doi.org/10.1007/bf02940717), *Homotopieringe und Linsenräume*; [Alexander 1919](https://doi.org/10.1090/s0002-9947-1919-1501131-0), *Note on Two Three-Dimensional Manifolds with the Same Group*


### Topology, Structural Homeomorphisms, and Fundamental Group of Mapping Tori

`PaperLib.LowDimTopology.ThreeManifold.MappingTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/MappingTorus.lean) · 36 public theorems · 10 definitions · 803 lines

This module develops the topological permanence, canonical structural homeomorphisms, and fundamental-group semidirect-product structure of `TauCeti.MappingTorus`:

1. **Topological permanence on `TauCeti.MappingTorus φ`**:
- Permanence of `Nonempty`, `Nontrivial` (whenever `F` is nonempty), `PathConnectedSpace`, `ConnectedSpace`, `CompactSpace`, and `T2Space` on `TauCeti.MappingTorus φ` from the fiber `F`.
2. **Canonical structural homeomorphisms**:
- `PaperLib.MappingTorus.reflHomeomorph`: identifies `TauCeti.MappingTorus (Homeomorph.refl F)` with `F × UnitAddCircle`.
- `PaperLib.MappingTorus.invHomeomorph`: identifies `TauCeti.MappingTorus φ⁻¹` with `TauCeti.MappingTorus φ` by negating the height coordinate.
- `PaperLib.MappingTorus.conjHomeomorph`: identifies `TauCeti.MappingTorus (ψ.symm.trans (φ.trans ψ))` with `TauCeti.MappingTorus φ` along a conjugating homeomorphism `ψ : F ≃ₜ G`.
3. **Fundamental group exactness and cyclic semidirect presentation**:
- Split short exactness of `PaperLib.MappingTorus.inclHom` and `PaperLib.MappingTorus.projHom` on `FundamentalGroup` via the infinite cyclic covering `F × ℝ → TauCeti.MappingTorus φ` and the section loop `PaperLib.MappingTorus.sectionLoop`.
- The explicit group isomorphism `PaperLib.MappingTorus.fundamentalGroupMulEquiv` identifying `π₁(TauCeti.MappingTorus φ, incl φ x₀)` with `FreeByCyclic (FundamentalGroup F x₀) (monodromyAut φ η)`.

**Main definitions**

- `PaperLib.MappingTorus.reflHomeomorph`, `PaperLib.MappingTorus.invHomeomorph`, `PaperLib.MappingTorus.conjHomeomorph`: canonical structural homeomorphisms of mapping tori.
- `PaperLib.MappingTorus.inclHom`, `PaperLib.MappingTorus.projHom`, `PaperLib.MappingTorus.monodromyAut`, `PaperLib.MappingTorus.sectionLoop`, `PaperLib.MappingTorus.sectionClass`: induced fiber and circle homomorphisms, basepoint-adjusted monodromy automorphism, and section loop class.
- `PaperLib.MappingTorus.freeByCyclicToFundamentalGroup`, `PaperLib.MappingTorus.fundamentalGroupMulEquiv`: cyclic semidirect-product homomorphism and isomorphism for `π₁(TauCeti.MappingTorus φ, incl φ x₀)`.

**Main results**

- `PaperLib.MappingTorus.instNonempty`, `PaperLib.MappingTorus.instNontrivial`, `PaperLib.MappingTorus.instPathConnectedSpace`, `PaperLib.MappingTorus.instConnectedSpace`, `PaperLib.MappingTorus.instCompactSpace`, `PaperLib.MappingTorus.instT2Space`: topological permanence instances on `TauCeti.MappingTorus φ`.
- `PaperLib.MappingTorus.inclHom_injective`, `PaperLib.MappingTorus.projHom_sectionLoop`, `PaperLib.MappingTorus.projHom_sectionClass`, `PaperLib.MappingTorus.projHom_surjective`, `PaperLib.MappingTorus.projHom_inclHom`, `PaperLib.MappingTorus.ker_projHom`, `PaperLib.MappingTorus.conj_sectionLoop_inclHom`, `PaperLib.MappingTorus.fundamentalGroupMulEquiv_inl`, `PaperLib.MappingTorus.fundamentalGroupMulEquiv_t`, `PaperLib.MappingTorus.projHom_fundamentalGroupMulEquiv`: exact sequence and cyclic semidirect-product presentation for `π₁(TauCeti.MappingTorus φ, incl φ x₀)`.

**Literature-linked results**

- *theorem, exact match* — Split short exact sequence 1 → π_1(F, x_0) → π_1(M_φ) → Z → 1 via the infinite cyclic cover F × ℝ → M_φ and isomorphism π_1(M_φ) ≃* π_1(F, x_0) ⋊_{φ_*} Z. (11 declarations; Hatcher 2002)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*


### Fundamental Group Finite Generation and Rank Bounds for Mapping Tori

`PaperLib.LowDimTopology.ThreeManifold.MappingTorusRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/MappingTorusRank.lean) · 11 public theorems · 1 definitions · 286 lines

This module combines the semidirect-product fundamental group isomorphism `PaperLib.MappingTorus.fundamentalGroupMulEquiv` with the algebraic rank bounds of `PaperLib.GroupTheory.SemidirectProduct.Rank` to establish finite generation and sharp generator-rank bounds for `FundamentalGroup (TauCeti.MappingTorus φ) y` and for arbitrary topological spaces presented via `TauCeti.MappingTorusPresentation`.

**Main declarations**

- `PaperLib.MappingTorus.fg_fundamentalGroup`: for a path-connected fiber `F`, `φ : F ≃ₜ F`, and `x₀ : F`, `[Group.FG (FundamentalGroup F x₀)]` implies `Group.FG (FundamentalGroup (TauCeti.MappingTorus φ) (TauCeti.MappingTorus.incl φ x₀))`.
- `PaperLib.MappingTorus.fg_fundamentalGroup_of_basepoint`: basepoint-free finite generation at any `y : TauCeti.MappingTorus φ`.
- `PaperLib.MappingTorus.rank_fundamentalGroup_le`, `PaperLib.MappingTorus.one_le_rank_fundamentalGroup`: two-sided rank bounds `1 ≤ Group.rank (π₁(T_φ, incl φ x₀)) ≤ Group.rank (π₁(F, x₀)) + 1`.
- `PaperLib.MappingTorus.rank_fundamentalGroup_le_of_basepoint`, `PaperLib.MappingTorus.one_le_rank_fundamentalGroup_of_basepoint`: basepoint-independent versions at any `y : TauCeti.MappingTorus φ`.
- `PaperLib.MappingTorusPresentation.fg_fundamentalGroup`, `PaperLib.MappingTorusPresentation.rank_fundamentalGroup_le`, `PaperLib.MappingTorusPresentation.one_le_rank_fundamentalGroup`: transport of the rank bounds along a `TauCeti.MappingTorusPresentation M`.
- `PaperLib.FibersOverCircle.fg_and_rank_fundamentalGroup_bounds`: existential statement for any space `M` admitting a `TauCeti.MappingTorusPresentation M` with path-connected fiber and finitely generated fiber fundamental group of rank at most `r`.
- `PaperLib.MappingTorus.rank_fundamentalGroup_punit`: concrete sharpness witness that `FundamentalGroup (TauCeti.MappingTorus (Homeomorph.refl PUnit))` at `TauCeti.MappingTorus.incl _ PUnit.unit` has `Group.rank = 1`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Seifert-Fibered Orbifold Euler Invariants, Presentations, and Alexander Norm

`PaperLib.LowDimTopology.ThreeManifold.SeifertOrbifoldAlexander.SeifertOrbifoldAlexander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/SeifertOrbifoldAlexander/SeifertOrbifoldAlexander.lean) · 104 public theorems · 38 definitions · 1,395 lines

Flags: 2 formalization caveats

Formalizes Seifert-fibered orbifold Euler invariants, presentations, and McMullen's multivariable Alexander norm under standard Lean axioms (`namespace LowDimTopology.JSJNielsenThurstonAlg`).

**Main declarations**

- **Orbifold Euler invariants & scaling**: `SeifertOrbifoldInvariants`, `orbifoldEuler`, `eulerNumber`, `framingTrade`, `SeifertEquivalent`, `normalize`, `unramifiedBaseCover`, `fiberQuotient`, and `seifertOrbifold_virtualEulerChar_rational`.
- **Seifert presentations & `H₁`**: `orientableGroup`, `nonorientableGroup`, `framingTradeMulEquiv`, `seifertRelationMatrix`, `orientableAbelianizationEquiv`, `seifertPresentation_center_abelianization_det`, and 5 Seifert 3-manifold witnesses.
- **Alexander norm & fibered cones**: `alexanderNorm`, `alexanderIntNorm`, `alexanderSeminorm`, `alexanderNorm_mul_eq`, `IsSymmetricLaurentPoly`, `newtonVertexCone`, `alexanderNorm_symmetricPoly_lowerBound_seminorm`, and positive/negative polynomial witnesses.

**Literature-linked results**

- *theorem, close match* — Normalized Seifert invariants modulo framing trades, Riemann–Hurwitz orbifold cover scaling, fundamental group presentation and relation determinant |H_1|, plus Poincaré Sigma(2,3,5) and Brieskorn Sigma(2,3,7) witnesses. (14 declarations; Orlik 1972; Scott 1983; Seifert 1933)
- *theorem, exact match* — McMullen's multivariable Alexander norm ||phi||_A = max_{p,q in supp(Delta)} phi(p - q) on H^1(M; R): subadditivity, convexity, multiplicativity, Newton vertex linearity cones, and symmetric-polynomial Thurston-norm lower bound. (10 declarations; McMullen 2002; Thurston 1986)

**Sources**: [Orlik 1972](https://doi.org/10.1007/bfb0060329), *Seifert Manifolds*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Seifert 1933](https://doi.org/10.1007/bf02398271), *Topologie dreidimensionaler gefaserter Räume*; [McMullen 2002](https://doi.org/10.1016/s0012-9593(02)01086-8), *The Alexander polynomial of a 3-manifold and the Thurston norm on cohomology*; [Thurston 1986](https://zbmath.org/?q=an%3A0585.57006), *A norm for the homology of 3-manifolds*


### Core Homotopy Type, Framing Symmetries, and the Meridian-Stabilizing Parabolic Group

`PaperLib.LowDimTopology.ThreeManifold.SolidTorusNeighborhood.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/SolidTorusNeighborhood/Automorphism.lean) · 117 public theorems · 15 definitions · 1,125 lines

This module develops the homotopy type, framing automorphism group, and boundary-extension theory of the model closed solid torus `SolidTorus = D² × S¹` and solid-torus neighbourhoods `IsSolidTorusNeighborhood f Φ`:

0. **Point-set exterior transport**: disjointness `IsSolidTorusNeighborhood.disjoint_knotExterior_range`, preimage functoriality `preimage_knotExterior_comp` under open embeddings (and any injective map), and restricted exterior homeomorphisms `knotExteriorHomeomorphOfHomeomorph`.
1. **Core homotopy and `π₁`**: radial strong deformation retraction `coreRetractHomotopy`, `homotopyEquivCircle : SolidTorus ≃ₕ Circle`, `instPathConnectedSpace`, winding isomorphism `fundamentalGroupMulEquiv : π₁(SolidTorus, p) ≃* Multiplicative ℤ`, core generator `zpowers_coreInclusion_expLoop`, and nullhomotopy `meridianBoundaryLoop_homotopic_refl`.
2. **Framing symmetries**: `rotateDiscHom`, `invCircle`, `twistHom`, injectivity of `twist` and `rotateDisc`, dihedral twist conjugation laws, commutation with radial scaling `scale` (`rotateDisc_scale`, `invCircle_scale`), and invariance of `IsSolidTorusNeighborhood`, closed ranges, open-torus images, and `knotExterior`.
3. **Meridian-stabilizing parabolic subgroup**: `meridianParabolic`, `±1` upper-triangular block form, `exists_continuousMap_boundaryInclusion_torusMap_iff` (`M 1 0 = 0`), `meridianParabolic_tfae`, and shear/coordinate-swap witnesses.

**Main definitions**

- `PaperLib.LowDimTopology.knotExteriorHomeomorphOfHomeomorph`
- `PaperLib.LowDimTopology.SolidTorus.coreInclusion`, `PaperLib.LowDimTopology.SolidTorus.sndProj`, `PaperLib.LowDimTopology.SolidTorus.coreRetractHomotopy`, `PaperLib.LowDimTopology.SolidTorus.homotopyEquivCircle`, `PaperLib.LowDimTopology.SolidTorus.instPathConnectedSpace`, `PaperLib.LowDimTopology.SolidTorus.fundamentalGroupMulEquiv`, `PaperLib.LowDimTopology.SolidTorus.meridianDiskHomotopy`
- `PaperLib.LowDimTopology.SolidTorus.rotateDisc`, `PaperLib.LowDimTopology.SolidTorus.rotateDiscHom`, `PaperLib.LowDimTopology.SolidTorus.invCircle`, `PaperLib.LowDimTopology.SolidTorus.twistHom`
- `PaperLib.LowDimTopology.SolidTorus.meridianParabolic`, `PaperLib.LowDimTopology.SolidTorus.meridianParabolicElement`, `PaperLib.LowDimTopology.SolidTorus.shearMatrix`

**Main results**

- `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.disjoint_knotExterior_range`, `PaperLib.LowDimTopology.preimage_knotExterior_comp_of_injective`, `PaperLib.LowDimTopology.preimage_knotExterior_comp`, `PaperLib.LowDimTopology.knotExteriorHomeomorphOfHomeomorph_refl`, `PaperLib.LowDimTopology.knotExteriorHomeomorphOfHomeomorph_exteriorBoundaryInclusion`
- `PaperLib.LowDimTopology.SolidTorus.sndProj_comp_coreInclusion`, `PaperLib.LowDimTopology.SolidTorus.bijective_fundamentalGroup_map_coreInclusion`, `PaperLib.LowDimTopology.SolidTorus.zpowers_coreInclusion_expLoop`, `PaperLib.LowDimTopology.SolidTorus.meridianBoundaryLoop_homotopic_refl`, `PaperLib.LowDimTopology.SolidTorus.nullhomotopic_meridianBoundaryMap`
- `PaperLib.LowDimTopology.SolidTorus.rotateDisc_injective`, `PaperLib.LowDimTopology.SolidTorus.twist_injective`, `PaperLib.LowDimTopology.SolidTorus.rotateDisc_twist`, `PaperLib.LowDimTopology.SolidTorus.rotateDisc_scale`, `PaperLib.LowDimTopology.SolidTorus.conjDisc_twist`, `PaperLib.LowDimTopology.SolidTorus.invCircle_twist`, `PaperLib.LowDimTopology.SolidTorus.invCircle_scale`, `PaperLib.LowDimTopology.SolidTorus.conjDisc_trans_invCircle_twist`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.comp_twist`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.comp_rotateDisc`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.comp_invCircle`, `PaperLib.LowDimTopology.range_comp_twist`, `PaperLib.LowDimTopology.range_comp_conjDisc`, `PaperLib.LowDimTopology.image_comp_twist_setOf_norm_lt_one`, `PaperLib.LowDimTopology.knotExterior_comp_twist`
- `PaperLib.LowDimTopology.SolidTorus.mem_meridianParabolic_iff_exists`, `PaperLib.LowDimTopology.SolidTorus.exists_continuousMap_boundaryInclusion_torusMap_iff`, `PaperLib.LowDimTopology.SolidTorus.meridianParabolic_tfae`, `PaperLib.LowDimTopology.SolidTorus.exists_homeomorph_boundaryInclusion_torusHomeomorph_iff`, `PaperLib.LowDimTopology.SolidTorus.not_exists_continuousMap_boundaryInclusion_swap`

**Literature-linked results**

- *theorem, close match* — Deformation retraction of the solid torus D^2 x S^1 onto its core circle, fundamental group isomorphism pi_1(V) ~= Z, and nullhomotopy of the meridian boundary curve. (6 declarations; Hatcher 2002)
- *theorem, exact match* — Characterization of boundary torus maps in GL_2(Z) extending over the solid torus V = D^2 x S^1 via the meridian parabolic subgroup {A | A_{1,0} = 0}, showing longitudinal Dehn twists extend while the meridian-longitude swap does not. (7 declarations; Rolfsen 1976)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Core-Derivative Orientation Calculus in the Three-Sphere

`PaperLib.LowDimTopology.ThreeManifold.SolidTorusNeighborhood.CoreOrientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/SolidTorusNeighborhood/CoreOrientation.lean) · 35 public theorems · 4 definitions · 810 lines

For a four-dimensional real inner product space `(E, o)` and its unit three-sphere `S(E) = Metric.sphere (0 : E) 1`, this module develops the Fréchet-derivative calculus of `TauCeti.SolidTorus.coreReading` at the origin and establishes the invariance and sign-reversal laws of `TauCeti.IsOrientationPreservingAtCore`:

1. **Core-reading Fréchet derivatives**: meridian-disc twists `TauCeti.SolidTorus.twist n` leave the Fréchet derivative at `0` unchanged, while radial scalings `PaperLib.LowDimTopology.SolidTorus.scale r` (`0 < r ≤ 1`), meridian-disc rotations, longitudinal inversion, and ambient linear isometries act by the corresponding linear coordinate changes.
2. **Framing symmetries and radial scalings**: core orientation is invariant under twists, radial scalings `r ∈ (0, 1]` (`TauCeti.SolidTorus.halve`), meridian-disc rotations `α ∈ S¹`, and simultaneous disc-and-circle reversal, and flips `o` to `-o` under longitudinal inversion.
3. **Ambient isometries and mirror reflection**: linear isometric equivalences `U : E ≃ₗᵢ[ℝ] E'` transport core orientation to `Orientation.map (Fin 4) U.toLinearEquiv o`, and reflecting `S³ ⊆ EuclideanSpace ℝ (Fin 4)` across `x₃ = 0` while conjugating the meridian disc preserves orientation-preserving solid torus neighbourhoods from `K` to `K.mirror`.

**Main results**

- `PaperLib.LowDimTopology.SolidTorus.hasFDerivAt_coreReading_comp_twist`, `PaperLib.LowDimTopology.SolidTorus.hasFDerivAt_coreReading_comp_twist_iff`, `PaperLib.LowDimTopology.SolidTorus.hasFDerivAt_coreReading_comp_scale`, `PaperLib.LowDimTopology.SolidTorus.hasFDerivAt_coreReading_comp_scale_iff`, `PaperLib.LowDimTopology.SolidTorus.hasFDerivAt_coreReading_rotate_fst_iff`, `PaperLib.LowDimTopology.SolidTorus.hasFDerivAt_coreReading_comp_prodMap_inv_iff`: exact core-reading Fréchet derivative laws under framing symmetries and radial scaling.
- `PaperLib.LowDimTopology.volumeForm_plane_rotation`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_comp_twist_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_comp_scale_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_comp_halve_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_rotate_fst_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_comp_prodMap_inv_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_comp_prodMap_inv_comp_conjDisc_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_comp_conjDisc_comp_prodMap_inv_iff`: invariance and sign-reversal laws for `TauCeti.IsOrientationPreservingAtCore`.
- `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.unitSphereIsometryEquiv_comp`, `PaperLib.LowDimTopology.hasFDerivAt_coreReading_unitSphereIsometryEquiv_comp_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_unitSphereIsometryEquiv_comp_map_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_comp_conjDisc_iff_of_map_eq_neg`, `PaperLib.LowDimTopology.orientation_map_reflection_orthogonal_singleton`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_reflection_comp_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_reflection_comp_conjDisc_iff`, `PaperLib.LowDimTopology.reflection_orthogonal_singleton_single_apply`, `PaperLib.LowDimTopology.orientation_map_reflection_single_last`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_mirror_comp_iff`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_mirror_comp_conjDisc_iff`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.mirror`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.mirror_comp_conjDisc`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.mirror_conjDisc_isOrientationPreservingAtCore`, and the positive/negative `map_eq[_neg]` and `TauCeti.unknotSolidTorus` theorems (`isOrientationPreservingAtCore_unitSphereIsometryEquiv_comp_iff_of_map_eq`, `isOrientationPreservingAtCore_unitSphereIsometryEquiv_comp_iff_of_map_eq_neg`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_unknotSolidTorus_comp_twist`, `PaperLib.LowDimTopology.not_isOrientationPreservingAtCore_unknotSolidTorus_comp_prodMap_inv`, `PaperLib.LowDimTopology.not_isOrientationPreservingAtCore_mirror_comp_unknotSolidTorus`): ambient isometry, hyperplane reflection, and mirror-knot core-orientation laws with explicit positive and negative witnesses.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### The Standard Hopf Link and Its Solid-Torus Link Neighborhood

`PaperLib.LowDimTopology.ThreeManifold.SolidTorusNeighborhood.HopfLink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/SolidTorusNeighborhood/HopfLink.lean) · 32 public theorems · 8 definitions · 613 lines

This module constructs the standard two-component Hopf link in $S^3 \subseteq \mathbb{R}^4$, the orientation-preserving coordinate-plane exchange isometry $(z_1, z_2) \mapsto (z_2, z_1)$, the second-axis solid-torus neighborhood, and the half-radius solid-torus link neighborhood of the Hopf link together with its closed-tube and open-tube norm descriptions. All results hold under standard Lean axioms.

**Main definitions**

- `PaperLib.LowDimTopology.secondComplexToEuclideanFour`, `PaperLib.LowDimTopology.hopfSecondCircle`, `PaperLib.LowDimTopology.hopfLink`: the second-coordinate plane inclusion, the second-axis great circle `(0, ζ)`, and the standard two-component Hopf link in `S³`.
- `PaperLib.LowDimTopology.hopfSwapLinearIsometry`, `PaperLib.LowDimTopology.secondAxisSolidTorus`, `PaperLib.LowDimTopology.hopfSolidTorus`: the coordinate-plane exchange `(z₁, z₂) ↦ (z₂, z₁)`, the second-axis solid torus, and the half-radius solid-torus link neighborhood of `hopfLink`.

**Main results**

- `PaperLib.LowDimTopology.orientation_map_hopfSwapLinearIsometry`, `PaperLib.LowDimTopology.isSolidTorusNeighborhood_secondAxisSolidTorus`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_secondAxisSolidTorus`, `PaperLib.LowDimTopology.isOrientationPreservingAtCore_hopfSolidTorus`: standard core orientations of `secondAxisSolidTorus` and `hopfSolidTorus`.
- `PaperLib.LowDimTopology.range_hopfSolidTorus_zero`, `PaperLib.LowDimTopology.range_hopfSolidTorus_one`, `PaperLib.LowDimTopology.image_hopfSolidTorus_zero`, `PaperLib.LowDimTopology.image_hopfSolidTorus_one`, `PaperLib.LowDimTopology.isSolidTorusLinkNeighborhood_hopfSolidTorus`: closed-tube (`‖z₂‖² ≤ 1/5` and `‖z₂‖² ≥ 4/5`) and open-tube descriptions, and the solid-torus link neighborhood proof.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Concentric Torus Shell, Homotopy Type, and Preferred Framing of the Hopf Link

`PaperLib.LowDimTopology.ThreeManifold.SolidTorusNeighborhood.HopfShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/SolidTorusNeighborhood/HopfShell.lean) · 33 public theorems · 22 definitions · 1,044 lines

This module establishes the global geometry and algebraic-topological invariants of the standard Hopf link neighborhood `PaperLib.LowDimTopology.hopfSolidTorus` in $S^3 \subseteq \mathbb{R}^4$:

1. **Concentric spherical shell and boundary exchange**: `linkExterior hopfSolidTorus` is the shell $1/5 \le \lvert z_2 \rvert^2 \le 4/5$, homeomorphic to $(S^1 \times S^1) \times [1/5, 4/5]$ via $((u_1, u_2), s) \mapsto (\sqrt{1 - s}\, u_1, \sqrt{s}\, u_2)$, exchanging meridian and longitude on component `0` and preserving factors on component `1`.
2. **Complement deformation retraction and link group**: `hopfLink.rangeᶜ` is homeomorphic to $(S^1 \times S^1) \times (0, 1)$, strong deformation retracts onto `linkExterior hopfSolidTorus`, and both spaces have homotopy type $S^1 \times S^1$ and fundamental group $\mathbb{Z} \times \mathbb{Z}$ at every basepoint.
3. **Shrunken unknot exterior and preferred framing**: `knotExterior (Φ := hopfSolidTorus 0)` is homeomorphic to `SolidTorus` and boundary-preservingly homeomorphic to `knotExterior (Φ := unknotSolidTorus)`, and both components `i = 0, 1` of `hopfSolidTorus` have Seifert framing number `0`.

**Main definitions**

- `PaperLib.LowDimTopology.hopfShellHomeomorph`: homeomorphism identifying `(Circle × Circle) × [1 / 5, 4 / 5]` with `linkExterior hopfSolidTorus`.
- `PaperLib.LowDimTopology.hopfComplementHomeomorph`, `PaperLib.LowDimTopology.hopfComplementRetract`, `PaperLib.LowDimTopology.hopfComplementRetractHomotopy`, `PaperLib.LowDimTopology.hopfExteriorHomotopyEquivComplement`, `PaperLib.LowDimTopology.hopfExteriorHomotopyEquivTorus`, `PaperLib.LowDimTopology.hopfComplementHomotopyEquivTorus`, `PaperLib.LowDimTopology.hopfExteriorFundamentalGroupMulEquiv`, `PaperLib.LowDimTopology.hopfComplementFundamentalGroupMulEquiv`: complement homeomorphism, strong deformation retraction, torus homotopy equivalences, and fundamental group isomorphisms.
- `PaperLib.LowDimTopology.hopfZeroExteriorSolidTorusHomeomorph`, `PaperLib.LowDimTopology.hopfZeroKnotExteriorHomeomorph`: homeomorphisms identifying `knotExterior (Φ := hopfSolidTorus 0)` with `SolidTorus` and `knotExterior (Φ := unknotSolidTorus)`.

**Main results**

- `PaperLib.LowDimTopology.linkExterior_hopfSolidTorus`, `PaperLib.LowDimTopology.hopfShellHomeomorph_boundary_zero`, `PaperLib.LowDimTopology.hopfShellHomeomorph_boundary_one`: spherical shell description of `linkExterior hopfSolidTorus` and boundary meridian-longitude exchange.
- `PaperLib.LowDimTopology.linkExterior_hopfSolidTorus_subset_compl_range`, `PaperLib.LowDimTopology.hopfComplementRetract_inclusion`, `PaperLib.LowDimTopology.instPathConnectedSpaceLinkExteriorHopfSolidTorus`, `PaperLib.LowDimTopology.instPathConnectedSpaceComplRangeHopfLink`: link exterior inclusion, pointwise retraction identity, and path-connectedness.
- `PaperLib.LowDimTopology.knotExterior_hopfSolidTorus_zero`, `PaperLib.LowDimTopology.hopfZeroKnotExteriorHomeomorph_exteriorBoundaryInclusion`: shell description of `knotExterior (Φ := hopfSolidTorus 0)` and boundary-preserving unknot exterior identification.
- `PaperLib.LowDimTopology.framingNumber_hopfSolidTorus`, `PaperLib.LowDimTopology.preferredFramedBoundaryTorus_hopfSolidTorus`, `PaperLib.LowDimTopology.preferredFramedBoundaryTorus_hopfSolidTorus_longitude`, `PaperLib.LowDimTopology.preferredFramedBoundaryTorus_hopfSolidTorus_value`: zero Seifert framing and preferred framing identities for both components.

**Literature-linked results**

- *theorem, close match* — Identification of the Hopf link exterior with (S^1 x S^1) x [1/5, 4/5], link complement with T^2 x (0, 1), zero-framing of the Hopf neighborhood, and homeomorphism of the unknot exterior with D^2 x S^1. (6 declarations; Rolfsen 1976)
- *theorem, close match* — Strong deformation retraction of the Hopf link complement onto the thickened-torus exterior and computation pi_1(S^3 \ Hopf) ~= Z x Z. (6 declarations; Hatcher 2002)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Link Exterior Frontier Decomposition, Half-Radius Interior Placement, and Reindexing

`PaperLib.LowDimTopology.ThreeManifold.SolidTorusNeighborhood.LinkExterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/SolidTorusNeighborhood/LinkExterior.lean) · 12 public theorems · 0 definitions · 213 lines

This module develops general point-set and manifold-with-boundary properties of link exteriors `TauCeti.linkExterior` associated with solid-torus link neighborhoods `TauCeti.IsSolidTorusLinkNeighborhood` in topological spaces and topological 3-manifolds:

1. **Frontier decomposition and boundary tori**: compactness and pairwise disjointness of the component boundary tori `range (Φ i ∘ SolidTorus.boundaryInclusion)`, together with the identification of `interior (linkExterior Φ)` as `(⋃ i, range (Φ i))ᶜ`, the decomposition of `linkExterior Φ` into interior and frontier tori, and the inclusion of each boundary torus in `frontier (linkExterior Φ)` in Hausdorff spaces with finitely many components.
2. **Half-radius shrinking and interior placement**: monotonicity of `linkExterior` under `TauCeti.SolidTorus.halve`, strict separation of every full-radius boundary torus from the closed half-radius solid tori, and placement of every full-radius boundary torus in the topological interior and (for Hausdorff topological 3-manifolds) the manifold interior of the boundary-collared half-radius link exterior.
3. **Reindexing invariance and single-component specialization**: invariance of `IsSolidTorusLinkNeighborhood` and `linkExterior` under component reindexing along equivalences `e : ι' ≃ ι`, and reduction of a one-component link exterior and its frontier to `TauCeti.knotExterior` and the single boundary torus.

**Main results**

- `PaperLib.LowDimTopology.linkExterior_interior_eq_compl_iUnion_range`, `PaperLib.LowDimTopology.linkExterior_eq_interior_union_frontier`, `PaperLib.LowDimTopology.linkExterior_isCompact_boundaryTorus`, `PaperLib.LowDimTopology.linkExterior_boundaryTorus_subset_frontier`, `PaperLib.LowDimTopology.linkExterior_pairwiseDisjoint_boundaryTori`: interior/frontier decomposition, compactness, and pairwise disjointness of component boundary tori.
- `PaperLib.LowDimTopology.linkExterior_subset_comp_halve`, `PaperLib.LowDimTopology.linkExterior_boundaryTorus_subset_compl_halve_range`, `PaperLib.LowDimTopology.linkExterior_boundaryTorus_subset_halve_interior`, `PaperLib.LowDimTopology.linkExterior_boundaryTorus_mem_manifoldInterior_halve`: half-radius exterior enlargement and placement of full-radius boundary tori inside the topological and manifold interior of the half-radius link exterior.
- `PaperLib.LowDimTopology.linkNeighborhood_reindex`, `PaperLib.LowDimTopology.linkExterior_reindex`, `PaperLib.LowDimTopology.linkExterior_singleComponent_eq_knotExterior`: component reindexing invariance and one-component reduction to `TauCeti.knotExterior`.

**Literature-linked results**

- *theorem, close match* — Interior/frontier decomposition, compactness and pairwise disjointness of component boundary tori, component reindexing invariance, and single-component reduction to knot exteriors. (8 declarations; Rolfsen 1976)
- *theorem, narrower than source* — Half-radius shrinking enlargement of link exteriors and interior placement of full-radius boundary tori inside the topological and boundary-collared manifold interior of the half-radius exterior. (4 declarations; Brown 1962)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Brown 1962](https://doi.org/10.2307/1970177), *Locally Flat Imbeddings of Topological Manifolds*


### Radial Scaling, Collar Decompositions, and Shrunken Knot Exteriors

`PaperLib.LowDimTopology.ThreeManifold.SolidTorusNeighborhood.RadialCollar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/SolidTorusNeighborhood/RadialCollar.lean) · 91 public theorems · 17 definitions · 1,449 lines

This module develops the radial collar geometry of solid torus neighbourhoods `Φ : D² × S¹ → X` of framed knots `f : S¹ → X` in Hausdorff spaces:

1. **Radial scaling semigroup (`PaperLib.LowDimTopology.SolidTorus.scale`)**: for `0 ≤ r ≤ 1`, the map `(w, z) ↦ (r • w, z)` forms a multiplicative submonoid of `C(SolidTorus, SolidTorus)` with identity `scale 1`, absorbing core projection `scale 0`, half-radius specialization `TauCeti.SolidTorus.halve`, commutation with meridian-disc twists `TauCeti.SolidTorus.twist` and reflection `TauCeti.SolidTorus.conjDisc`, closed embeddings for `0 < r ≤ 1`, preservation of `IsSolidTorusNeighborhood`, and antitone inclusions of `knotExterior` (strict for `0 < r₁ < r₂ ≤ 1`).
2. **Piecewise-affine radial rescaling (`PaperLib.LowDimTopology.SolidTorus.radialRescaleHomeomorph`)**: for radii `r₁, r₂ ∈ (0, 1)`, rescaling the radial coordinate piecewise affinely on `[0, r₁]` and `[r₁, 1]` yields a self-homeomorphism of `SolidTorus` fixing the core `{0} × S¹` and the boundary torus `∂D² × S¹` pointwise while intertwining `scale r₁` with `scale r₂`.
3. **Ambient radial equivalence and shrunken exteriors (`ambientRadialHomeomorph`, `shrunkenExteriorHomeomorph`)**: in a Hausdorff ambient space `X`, gluing the identity on `knotExterior (Φ := Φ)` with `Φ ∘ radialRescaleHomeomorph` along `∂D² × S¹` yields an ambient homeomorphism `X ≃ₜ X` fixing `knotExterior (Φ := Φ)` and `f` pointwise and restricting to a boundary-preserving homeomorphism between the shrunken exteriors for `r₁` and `r₂` (in particular identifying every `r ∈ (0, 1)` shrunken exterior with the half-radius exterior of `TauCeti.SolidTorus.halve`).
4. **Annular collar decomposition and strong deformation retraction (`PaperLib.LowDimTopology.SolidTorus.annulusHomeomorph`, `collarHomeomorph`, `collarRetract`, `collarRetractHomotopy`, `collarHomotopyEquiv`)**: for `0 < r`, polar coordinates identify `(S¹ × S¹) × [r, 1]` with `{p : SolidTorus | r ≤ ‖(p.1 : ℂ)‖}`, decomposing for `0 < r ≤ 1` the shrunken knot exterior as `knotExterior (Φ := Φ) ∪ Φ '' {p | r ≤ ‖(p.1 : ℂ)‖}` along `frontier (knotExterior (Φ := Φ))` and yielding a radial strong deformation retraction and homotopy equivalence onto `knotExterior (Φ := Φ)`.
5. **Half-radius logistic bicollar (`range_halveBicollar_eq`, `IsSolidTorusNeighborhood.range_halveBicollar_eq_image_sdiff_range`)**: explicit evaluation and exact punctured-open-tube range characterization of `TauCeti.halveBicollar Φ`.

**Main definitions**

- `PaperLib.LowDimTopology.SolidTorus.scale`, `PaperLib.LowDimTopology.SolidTorus.radialPiecewise`, `PaperLib.LowDimTopology.SolidTorus.radialRescaleHomeomorph`: radial scaling family, piecewise-affine `[0, 1]` rescaling function, and radial rescaling homeomorphism of `SolidTorus`.
- `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.ambientRadialHomeomorph`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.shrunkenExteriorHomeomorph`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.shrunkenExteriorHomeomorphHalve`: ambient radial homeomorphism and boundary-preserving homeomorphisms between shrunken knot exteriors.
- `PaperLib.LowDimTopology.SolidTorus.annulusHomeomorph`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.collarHomeomorph`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.collarRetract`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.collarRetractHomotopy`, `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.collarHomotopyEquiv`: polar annular collar homeomorphism, embedded collar homeomorphism, and radial strong deformation retraction.

**Main results**

- `PaperLib.LowDimTopology.SolidTorus.scale_comp_scale`, `prodMap_id_scale`, `isClosedEmbedding_scale`, `IsSolidTorusNeighborhood.comp_scale`, `knotExterior_comp_scale_antitone`, `knotExterior_comp_scale_ssubset_id`: radial scaling semigroup laws, commutation symmetries, shrunken neighbourhoods, and strict monotonicity.
- `PaperLib.LowDimTopology.SolidTorus.radialPiecewise_comp`, `radialRescaleHomeomorph_trans`, `radialRescaleHomeomorph_boundaryInclusion`, `radialRescaleHomeomorph_scale`: groupoid composition, boundary-fixing, and scale-intertwining laws of piecewise-affine radial rescaling.
- `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.eq_ambientRadialHomeomorph`, `shrunkenExteriorHomeomorph_symm`, `shrunkenExteriorHomeomorphHalve`: uniqueness and boundary preservation across shrunken exteriors.
- `PaperLib.LowDimTopology.IsSolidTorusNeighborhood.knotExterior_comp_scale_eq_union`, `knotExterior_inter_image_norm_ge`, `disjoint_frontier_comp_scale`, `collarRetractHomotopy`, `collarHomotopyEquiv`: collar decomposition, frontier intersection, and deformation retraction.
- `PaperLib.LowDimTopology.range_halveBicollar_eq`, `IsSolidTorusNeighborhood.range_halveBicollar_eq_image_sdiff_range`: exact punctured-open-tube range of `TauCeti.halveBicollar Φ`.

**Literature-linked results**

- *theorem, narrower than source* — Explicit radial boundary-collar homeomorphism E(K) union (T^2 x [r, 1]) ~= E(K_r) and ambient radial rescaling for solid-torus neighborhoods. (7 declarations; Brown 1962)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Brown 1962](https://doi.org/10.2307/1970177), *Locally Flat Imbeddings of Topological Manifolds*


### Surface Complexity, Lattice Seminorms, and the Thurston Seminorm

`PaperLib.LowDimTopology.ThreeManifold.ThurstonSeminorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/ThreeManifold/ThurstonSeminorm.lean) · 44 public theorems · 13 definitions · 816 lines

This module develops the surface-complexity and polyhedral-seminorm foundations of Thurston's theory of embedded surfaces and homology seminorms:

1. **Surface Euler complexity, compression subadditivity, and `TauCeti.RepresentingSurface`**:
- Connected-component complexity `PaperLib.ThurstonSeminorm.eulerComplexity` (`χ ↦ max(0, -χ)`), its zero-locus characterization on compact orientable surfaces, and double-curve compression subadditivity along separating circles and proper arcs.
- Closed-surface complexity `PaperLib.ThurstonSeminorm.RepresentingSurface.thurstonComplexity` and guarded infimum `PaperLib.ThurstonSeminorm.minimalThurstonComplexity` in `ℕ∞`, with orientation symmetry, attainment, and the minimal-genus bridge `minimalThurstonComplexity c = 0 ↔ minimalGenus c ≤ 1`.
2. **Thurston's lattice-to-real seminorm extension, uniqueness, and degeneracy quotient norm**:
- `PaperLib.IsLatticeSeminorm`: integral homogeneity and triangle subadditivity on an additive commutative group `L`, with nonnegativity, symmetry, reverse triangle inequality, pullback invariance under additive homomorphisms and `AddEquiv`, and nontrivial positive and negative witnesses on `ℤ × ℤ`.
- `PaperLib.Seminorm.ker` and `PaperLib.Seminorm.quotientNorm`: the degeneracy subspace of a seminorm, its closedness under continuity, norm criterion, and induced quotient norm on `E ⧸ PaperLib.Seminorm.ker p`.
- `PaperLib.thurstonSeminorm`: unique continuous convex `Seminorm ℝ V` extending a lattice seminorm along compatible finite bases of `L` over `ℤ` and `V` over `ℝ`, with explicit coordinate Lipschitz bounds and uniqueness among continuous positively `ℕ`-homogeneous extensions.

**Main declarations**

- `PaperLib.ThurstonSeminorm.eulerComplexity`, `PaperLib.ThurstonSeminorm.RepresentingSurface.thurstonComplexity`, `PaperLib.ThurstonSeminorm.minimalThurstonComplexity`: Euler complexity and closed-surface Thurston complexity.
- `PaperLib.IsLatticeSeminorm`, `PaperLib.IsLatticeSeminorm.comp_addMonoidHom`, `PaperLib.AddEquiv.isLatticeSeminorm_comp_iff`, `PaperLib.supIntPair`, `PaperLib.fstAbsIntPair`, `PaperLib.not_isLatticeSeminorm_fstSq`: lattice seminorms, additive equivalence transfer, and rank-`2` witnesses.
- `PaperLib.Seminorm.ker`, `PaperLib.Seminorm.quotientNorm`: degeneracy subspace and induced quotient norm of a seminorm.
- `PaperLib.thurstonSeminorm`, `PaperLib.thurstonSeminorm_comp_lattice`, `PaperLib.abs_thurstonSeminorm_sub_le`, `PaperLib.continuous_thurstonSeminorm`, `PaperLib.thurstonSeminorm_unique`: canonical convex extension of a lattice seminorm and its topological uniqueness.

**Literature-linked results**

- *theorem, exact match* — Integral lattice seminorms (homogeneous and subadditive on L) and their unique continuous convex Seminorm ℝ V extension (following Thurston 1986, Mem. AMS 339, §1). (6 declarations; Calegari 2007)

**Sources**: [Calegari 2007](https://doi.org/10.1093/oso/9780198570080.001.0001), *Foliations and the Geometry of 3-Manifolds*; Rudin 1991, *Functional analysis*


