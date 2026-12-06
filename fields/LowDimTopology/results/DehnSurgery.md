# Dehn Surgery

Area `PaperLib.LowDimTopology.DehnSurgery` of DeepMind's PaperLib: 7 modules, 365 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DualKnot` | 55 | Dual Knots and Reversibility of Dehn Surgery |
| `FramingChange` | 58 | Framing-Change Calculus on Solid-Torus Neighborhoods |
| `Homology` | 35 | First Homology of Knot Exteriors and Dehn Fillings |
| `LinkFilling` | 44 | Link Dehn Fillings: Orientations, Slope Uniqueness, Conditional DNB, and Component Deletion |
| `SeifertRealization` | 61 | Seifert Framing Transformations, Canonical `0`-Framed Realization, and Dehn Filling Transport |
| `SlopeDistance` | 69 | Geometric Slope Intersection Distance and the Projective $\mathrm{GL}_2(\mathbb{Z})$ Action |
| `UnknotCosmetic` | 43 | Complete Unknot Surgery Classification and Cosmetic Surgery Sharpness |

### Dual Knots and Reversibility of Dehn Surgery

`PaperLib.LowDimTopology.DehnSurgery.DualKnot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/DehnSurgery/DualKnot.lean) · 55 public theorems · 7 definitions · 986 lines

Let `h : IsSolidTorusNeighborhood f Φ` be a solid-torus neighbourhood of a knot `f : Circle → X` in a Hausdorff space `X`, and let `F : DehnFilling h s Y` be a Dehn filling of the exterior of `Φ` along a slope `s` inside a topological space `Y`.

**Main declarations**

- `TauCeti.DehnFilling.dualKnot`: the core knot `z ↦ F.solidTorusEmbedding (0, z)` in `Y`.
- `TauCeti.DehnFilling.isSolidTorusNeighborhood_solidTorusEmbedding`: the filling solid torus as a solid-torus neighbourhood of `F.dualKnot`.
- `TauCeti.DehnFilling.dualExteriorHomeomorph`, `TauCeti.DehnFilling.dualOpenExteriorHomeomorph`: homeomorphisms between the original and dual closed and open knot exteriors.
- `TauCeti.DehnFilling.compactSpace_iff`, `TauCeti.DehnFilling.connectedSpace_of_connectedSpace_exterior`, `TauCeti.DehnFilling.pathConnectedSpace_of_pathConnectedSpace_exterior`: transfer of compactness, connectedness, and path-connectedness across Dehn filling.
- `TauCeti.DehnFilling.dualSlope`, `TauCeti.DehnFilling.dualDehnFilling`: the dual surgery slope and reverse Dehn filling recovering `X` from `Y`.
- `TauCeti.DehnFilling.dualFrontierHomeomorph`, `TauCeti.DehnFilling.dualBoundaryHomologyEquiv`, `TauCeti.DehnFilling.congr_dualBoundaryHomologyEquiv_meridian`, `TauCeti.DehnFilling.congr_dualBoundaryHomologyEquiv_slope`, `TauCeti.DehnFilling.distance_meridian_dualSlope`: boundary-torus homeomorphism, first singular homology isomorphism, meridian-slope exchange formulas, and meridian-slope distance invariance.
- `TauCeti.DehnFilling.isOrientationCompatible_dualDehnFilling_iff`: symmetry of homological orientation compatibility under dual-knot drilling.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Saveliev 1999](https://doi.org/10.1515/9783110806359), *Lectures on the Topology of 3-Manifolds*; [Culler, Gordon, Luecke & Shalen 1987](https://doi.org/10.2307/1971311), *Dehn Surgery on Knots*


### Framing-Change Calculus on Solid-Torus Neighborhoods

`PaperLib.LowDimTopology.DehnSurgery.FramingChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/DehnSurgery/FramingChange.lean) · 58 public theorems · 5 definitions · 917 lines

Boundary-homology, slope-coordinate, slope-value, and filling-slope transformation calculus for solid-torus neighborhoods `IsSolidTorusNeighborhood f Φ` in Hausdorff spaces `X` across equal knot exteriors, meridian rotations `rotateDisc`, meridian twists `twist`, disc conjugation `conjDisc`, and longitudinal circle inversion `invCircle`.

**Main declarations**

- `TauCeti.IsSolidTorusNeighborhood.exteriorFrontierCongr`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr`, `TauCeti.IsSolidTorusNeighborhood.boundarySlopeCongr`
- `TauCeti.IsSolidTorusNeighborhood.torusMatrix_one_zero_eq_zero_of_apply`, `TauCeti.IsSolidTorusNeighborhood.coord_boundaryHomologyCongr_of_apply`, `TauCeti.IsSolidTorusNeighborhood.value_of_apply`, `TauCeti.IsSolidTorusNeighborhood.boundarySlopeCongr_meridian_of_apply`, `TauCeti.IsSolidTorusNeighborhood.boundarySlopeCongr_fillingSlope_of_apply`
- `TauCeti.IsSolidTorusNeighborhood.coord_comp_rotateDisc`, `TauCeti.IsSolidTorusNeighborhood.value_comp_rotateDisc`, `TauCeti.IsSolidTorusNeighborhood.fillingSlope_comp_rotateDisc`, `TauCeti.IsSolidTorusNeighborhood.coord_comp_twist`, `TauCeti.IsSolidTorusNeighborhood.value_comp_twist`, `TauCeti.IsSolidTorusNeighborhood.fillingSlope_comp_twist`, `TauCeti.IsSolidTorusNeighborhood.coord_comp_conjDisc`, `TauCeti.IsSolidTorusNeighborhood.value_comp_conjDisc`, `TauCeti.IsSolidTorusNeighborhood.coord_comp_invCircle`, `TauCeti.IsSolidTorusNeighborhood.value_comp_invCircle`, `TauCeti.IsSolidTorusNeighborhood.coord_comp_conjDisc_comp_invCircle`, `TauCeti.IsSolidTorusNeighborhood.value_comp_conjDisc_comp_invCircle`, `TauCeti.IsSolidTorusNeighborhood.boundarySlopeCongr_comp_conjDisc_comp_invCircle_eq_iff`, `TauCeti.IsSolidTorusNeighborhood.fillingSlope_comp_conjDisc_comp_invCircle`

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### First Homology of Knot Exteriors and Dehn Fillings

`PaperLib.LowDimTopology.DehnSurgery.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/DehnSurgery/Homology.lean) · 35 public theorems · 18 definitions · 987 lines

For `h : IsSolidTorusNeighborhood f Φ` in a Hausdorff space `X`, we construct a strong deformation retraction `(range f)ᶜ → knotExterior (Φ := Φ)` and compute `H₁(knotExterior; ℤ)` and `H₁(Y; ℤ)` for every `F : DehnFilling h s Y` when `H̃₁(X; ℤ) = H̃₂(X; ℤ) = 0`.

**Main declarations**

- `TauCeti.IsSolidTorusNeighborhood.complementRetract`, `TauCeti.IsSolidTorusNeighborhood.complementRetractHomotopy`, `TauCeti.IsSolidTorusNeighborhood.exteriorHomotopyEquivComplement`: radial retraction and homotopy equivalence `knotExterior (Φ := Φ) ≃ₕ ↥(range f)ᶜ`.
- `TauCeti.IsSolidTorusNeighborhood.exteriorBoundaryHomologyMap`, `TauCeti.IsSolidTorusNeighborhood.exteriorHomologyEquiv`: `H₁(∂E; ℤ) → H₁(E; ℤ)` and `H₁(E) ≃ ℤ`.
- `TauCeti.IsSolidTorusNeighborhood.preferredMeridianOrder`, `TauCeti.IsSolidTorusNeighborhood.preferredMeridianOrder_eq_distance_longitude`: preferred meridian order `|p| : ℕ` and its equality with slope distance from the preferred longitude.
- `TauCeti.DehnFilling.meridianHomologyMap`, `TauCeti.DehnFilling.meridianHomologyMap_surjective`, `TauCeti.DehnFilling.ker_meridianHomologyMap`, `TauCeti.DehnFilling.firstHomologyEquiv`: presentation of `H₁(Y; ℤ)` as `ℤ ⧸ (p)` generated by the image of the meridian.
- `TauCeti.DehnFilling.finite_firstHomology_iff`, `TauCeti.DehnFilling.natCard_firstHomology`, `TauCeti.DehnFilling.nonempty_firstHomology_linearEquiv_int_iff`, `TauCeti.DehnFilling.subsingleton_firstHomology_iff`, `TauCeti.DehnFilling.preferredMeridianOrder_eq_of_homeomorph`, `TauCeti.IsSolidTorusNeighborhood.IsPurelyCosmetic.preferredMeridianOrder_eq`, `TauCeti.IsSolidTorusNeighborhood.IsChirallyCosmetic.preferredMeridianOrder_eq`: homological and cosmetic-surgery consequences.

**Literature-linked results**

- *theorem, broader than source* — Surgery on a knot in the 3-sphere with coefficient p/q yields a manifold whose first homology is cyclic of order |p|, generated by the meridian, and infinite cyclic for coefficient 0; Lean proves this for knots with solid torus neighbourhoods in any Hausdorff space whose reduced first and second homology vanish. (7 declarations; Rolfsen 1976)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*; [Saveliev 1999](https://doi.org/10.1515/9783110806359), *Lectures on the Topology of 3-Manifolds*; [Bleiler, Hodgson & Weeks 1999](https://doi.org/10.2140/gtm.1999.2.23), *Cosmetic surgery on knots*


### Link Dehn Fillings: Orientations, Slope Uniqueness, Conditional DNB, and Component Deletion

`PaperLib.LowDimTopology.DehnSurgery.LinkFilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/DehnSurgery/LinkFilling.lean) · 44 public theorems · 9 definitions · 1,011 lines

This module develops the orientation theory, gluing-isotopy and slope-uniqueness calculus, conditional Dehn--Nielsen--Baer upgrade, and meridional component-deletion (`∞`-surgery) operation for Dehn fillings of link exteriors (`TauCeti.LinkDehnFilling`), proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), with the Dehn--Nielsen--Baer upgrade taking `Homeomorph.TorusDehnNielsenBaerProperty` as an explicit hypothesis:

1. **Open link exterior and orientation compatibility**: `TauCeti.IsSolidTorusLinkNeighborhood.openLinkExterior` (`(⋃ i, range (Φ i))ᶜ`), `TauCeti.LinkDehnFilling.openExteriorEmbedding` with image `(⋃ i, range (F.solidTorusEmbedding i))ᶜ`, and `TauCeti.LinkDehnFilling.IsOrientationCompatible`, including uniqueness on connected filled spaces, negation and homeomorphism transport, compatibility of `meridianDehnFilling` (with positive and negative witnesses on `whiteheadLink` in $S^3$), and agreement with `TauCeti.DehnFilling` for `[Unique ι]`.
2. **Componentwise solid-torus homeomorphisms, isotopy invariance, and matrix-gluing uniqueness**: `TauCeti.LinkDehnFilling.homeomorphOfSolidTorus`, `TauCeti.LinkDehnFilling.exists_homeomorph_of_isotopic`, `TauCeti.LinkDehnFilling.exists_homeomorph_of_isotopic_torusHomeomorph`, and `TauCeti.LinkDehnFilling.nonempty_homeomorph_of_fillingSlope_meridian`.
3. **Conditional Dehn--Nielsen--Baer upgrade**: under `Homeomorph.TorusDehnNielsenBaerProperty`, every self-homeomorphism `g` of `Circle × Circle` is isotopic to `(Homeomorph.torusMatrixHom g).torusHomeomorph`, removing the matrix-isotopy hypotheses from knot and link slope uniqueness and meridional component deletion.
4. **Meridian-filling (`∞`-surgery) component deletion**: `TauCeti.IsSolidTorusLinkNeighborhood.complSublink`, `linkExterior_complSublink`, `TauCeti.LinkDehnFilling.deleteComponent`, `TauCeti.LinkDehnFilling.deleteOfGluingRefl`, and `TauCeti.LinkDehnFilling.exists_deleteOfMeridianSlope`.

**Main definitions**

- `TauCeti.IsSolidTorusLinkNeighborhood.openLinkExterior`: open link exterior `(⋃ i, range (Φ i))ᶜ` as an element of `TopologicalSpace.Opens X`.
- `TauCeti.LinkDehnFilling.openExteriorEmbedding`: restriction of `F.exteriorEmbedding` to `h.openLinkExterior`.
- `TauCeti.LinkDehnFilling.IsOrientationCompatible`: compatibility of homological orientations on `X` and `Y` via pullback to `h.openLinkExterior`.
- `TauCeti.LinkDehnFilling.homeomorphOfSolidTorus`: homeomorphism between two link Dehn fillings induced by componentwise solid-torus extensions of the boundary transition maps.
- `TauCeti.IsSolidTorusLinkNeighborhood.complSublinkExteriorInclusion`, `TauCeti.IsSolidTorusLinkNeighborhood.complSublinkTorusInclusion`: closed embeddings partitioning the exterior of the complementary sublink `{j : ι // j ≠ i₀}`.
- `TauCeti.LinkDehnFilling.deleteComponent`, `TauCeti.LinkDehnFilling.deleteOfGluingRefl`: component deletion from a link Dehn filling along an extendable (or identity) boundary gluing.

**Main results**

- `TauCeti.LinkDehnFilling.range_openExteriorEmbedding`, `TauCeti.LinkDehnFilling.isOpenEmbedding_openExteriorEmbedding`: the open link exterior embeds openly onto `(⋃ i, range (F.solidTorusEmbedding i))ᶜ`.
- `TauCeti.LinkDehnFilling.IsOrientationCompatible.unique`, `TauCeti.LinkDehnFilling.isOrientationCompatible_neg_iff`, `TauCeti.LinkDehnFilling.isOrientationCompatible_transHomeomorph_iff`, `TauCeti.IsSolidTorusLinkNeighborhood.isOrientationCompatible_meridianDehnFilling`, `TauCeti.DehnFilling.isOrientationCompatible_toLinkDehnFilling_iff`, `TauCeti.exists_whiteheadLink_isOrientationCompatible_and_not`: uniqueness, transport, and Whitehead-link separation for orientation compatibility.
- `TauCeti.LinkDehnFilling.exists_homeomorph_of_isotopic`, `TauCeti.LinkDehnFilling.exists_homeomorph_of_isotopic_torusHomeomorph`, `TauCeti.LinkDehnFilling.nonempty_homeomorph_of_fillingSlope_meridian`: isotopy invariance, slope uniqueness, and all-meridian (`∞`) link surgery recovery.
- `Homeomorph.TorusDehnNielsenBaerProperty.isotopic_torusMatrixHom`, `TauCeti.DehnFilling.exists_homeomorph_of_torusDehnNielsenBaer`, `TauCeti.DehnFilling.nonempty_homeomorph_meridian_of_torusDehnNielsenBaer`, `TauCeti.LinkDehnFilling.exists_homeomorph_of_torusDehnNielsenBaer`, `TauCeti.LinkDehnFilling.nonempty_homeomorph_meridian_of_torusDehnNielsenBaer`: conditional Dehn--Nielsen--Baer upgrades removing matrix-isotopy hypotheses.
- `TauCeti.IsSolidTorusLinkNeighborhood.complSublink`, `TauCeti.IsSolidTorusLinkNeighborhood.linkExterior_complSublink`, `TauCeti.LinkDehnFilling.exists_deleteOfMeridianSlope`, `TauCeti.LinkDehnFilling.exists_deleteOfMeridianSlope_of_torusDehnNielsenBaer`: complementary sublink exterior decomposition and `∞`-surgery component deletion.

**Literature-linked results**

- *theorem, close match* — The manifold obtained by surgery on a link depends, up to homeomorphism, only on the slopes along which the meridian discs of the new solid tori are attached; Lean proves this for fillings of link exteriors in arbitrary ambient spaces whose gluings are isotopic to one another or to linear torus homeomorphisms. (3 declarations; Rolfsen 1976)
- *theorem, close match* — A component with surgery coefficient ∞, that is with the meridian as filling slope, may be deleted from a surgery description, and surgery with all coefficients ∞ returns the original manifold; Lean proves this for link fillings whose gluing on the deleted component is isotopic to a linear torus homeomorphism. (4 declarations; Rolfsen 1976)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Rolfsen 1984](https://doi.org/10.2140/pjm.1984.110.377), *Rational surgery calculus: extension of Kirby’s theorem*


### Seifert Framing Transformations, Canonical `0`-Framed Realization, and Dehn Filling Transport

`PaperLib.LowDimTopology.DehnSurgery.SeifertRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/DehnSurgery/SeifertRealization.lean) · 61 public theorems · 6 definitions · 811 lines

Seifert framing-number and preferred-framing transformation laws under meridian rotations, twists, disc conjugation, and circle inversion, the canonical `0`-framed solid-torus neighborhood `IsSolidTorusNeighborhood.preferredSolidTorusMap`, and orientation-preserving functorial transport `DehnFilling.congrNeighborhood` across solid-torus re-framings sharing a common knot exterior.

**Main declarations**

- `TauCeti.IsSolidTorusNeighborhood.framingNumber_comp_rotateDisc`, `TauCeti.IsSolidTorusNeighborhood.framingNumber_comp_twist`, `TauCeti.IsSolidTorusNeighborhood.framingNumber_comp_conjDisc`, `TauCeti.IsSolidTorusNeighborhood.framingNumber_comp_invCircle`, `TauCeti.IsSolidTorusNeighborhood.framingNumber_comp_conjDisc_comp_invCircle`
- `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr_comp_rotateDisc_preferred_basis_zero`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr_comp_rotateDisc_preferred_basis_one`, `TauCeti.IsSolidTorusNeighborhood.preferredCoord_comp_rotateDisc`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr_comp_twist_preferred_basis_zero`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr_comp_twist_preferred_basis_one`, `TauCeti.IsSolidTorusNeighborhood.preferredCoord_comp_twist`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr_comp_conjDisc_preferred_basis_zero`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr_comp_conjDisc_preferred_basis_one`, `TauCeti.IsSolidTorusNeighborhood.preferredCoord_comp_conjDisc`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr_comp_invCircle_preferred_basis_zero`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyCongr_comp_invCircle_preferred_basis_one`, `TauCeti.IsSolidTorusNeighborhood.preferredCoord_comp_invCircle`, `boundaryHomologyCongr_comp_conjDisc_comp_invCircle_preferred_basis_zero`, `boundaryHomologyCongr_comp_conjDisc_comp_invCircle_preferred_basis_one`, `TauCeti.IsSolidTorusNeighborhood.preferredCoord_comp_conjDisc_comp_invCircle`, `boundarySlopeCongr_comp_conjDisc_comp_invCircle_preferred_longitude`, `TauCeti.IsSolidTorusNeighborhood.preferredValue_comp_twist`, `TauCeti.IsSolidTorusNeighborhood.preferredValue_comp_rotateDisc`, `TauCeti.IsSolidTorusNeighborhood.preferredValue_comp_conjDisc`, `TauCeti.IsSolidTorusNeighborhood.preferredValue_comp_invCircle`, `TauCeti.IsSolidTorusNeighborhood.preferredValue_comp_conjDisc_comp_invCircle`
- `TauCeti.IsSolidTorusNeighborhood.preferredSolidTorusMap`, `TauCeti.IsSolidTorusNeighborhood.isSolidTorusNeighborhood_preferredSolidTorusMap`, `TauCeti.IsSolidTorusNeighborhood.knotExterior_preferredSolidTorusMap`, `TauCeti.IsSolidTorusNeighborhood.framingNumber_preferredSolidTorusMap`, `TauCeti.IsSolidTorusNeighborhood.preferredFramedBoundaryTorus_preferredSolidTorusMap`, `TauCeti.IsSolidTorusNeighborhood.boundaryHomologyMap_preferredSolidTorusMap_basis_one`, `TauCeti.IsSolidTorusNeighborhood.value_preferredSolidTorusMap`, `TauCeti.framingNumber_unknotSolidTorus_comp_twist`
- `TauCeti.DehnFilling.congrNeighborhood`, `TauCeti.DehnFilling.congrNeighborhood_def`, `TauCeti.DehnFilling.isOrientationCompatible_congrNeighborhood_iff`, `TauCeti.DehnFilling.ofTwist`, `TauCeti.DehnFilling.ofRotateDisc`, `TauCeti.DehnFilling.ofConjDisc`, `TauCeti.DehnFilling.ofInvCircle`, `TauCeti.DehnFilling.isOrientationCompatible_ofTwist_iff`, `TauCeti.DehnFilling.isOrientationCompatible_ofRotateDisc_iff`, `TauCeti.DehnFilling.isOrientationCompatible_ofConjDisc_iff`, `TauCeti.DehnFilling.isOrientationCompatible_ofInvCircle_iff`

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### Geometric Slope Intersection Distance and the Projective $\mathrm{GL}_2(\mathbb{Z})$ Action

`PaperLib.LowDimTopology.DehnSurgery.SlopeDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/DehnSurgery/SlopeDistance.lean) · 69 public theorems · 11 definitions · 812 lines

On the boundary two-torus of a knot or link exterior, unoriented essential simple closed curves up to isotopy correspond bijectively to slopes — primitive classes in $H_1(T; \mathbb{Z})$ modulo sign (`TauCeti.Slope`). Two slopes admit transverse curve representatives whose geometric intersection number equals the absolute value of their algebraic intersection pairing in $H_1(T; \mathbb{Z})$.

**Main declarations**

- `TauCeti.symplecticProd`, `TauCeti.symplecticProdBilin`, `TauCeti.symplecticProd_eq_zero_iff_of_isPrimitive`
- `TauCeti.glProdEquiv`, `TauCeti.symplecticProd_glProdEquiv`, `TauCeti.natAbs_symplecticProd_glProdEquiv`, `TauCeti.natAbs_symplecticProd_eq_one_iff_exists_glProdEquiv`, `TauCeti.natAbs_symplecticProd_eq_one_iff_bijective`, `TauCeti.natAbs_symplecticProd_eq_one_iff_span_eq_top`
- `TauCeti.Slope.canonicalRep`, `TauCeti.Slope.distance`, `TauCeti.Slope.distance_congr`, `TauCeti.Slope.distance_congr_eq`
- `TauCeti.FramedBoundaryTorus.intersectionForm`, `TauCeti.FramedBoundaryTorus.distance`, `TauCeti.FramedBoundaryTorus.congr_coord_slopeEquiv_symm`, `TauCeti.FramedBoundaryTorus.congr_coord_eq_slopeOfValue`, `TauCeti.FramedBoundaryTorus.distance_slopeEquiv_symm_infty_right`, `TauCeti.FramedBoundaryTorus.distance_slopeEquiv_symm_infty_left`, `TauCeti.FramedBoundaryTorus.distance_slopeEquiv_symm_coe`, `TauCeti.FramedBoundaryTorus.distance_shiftLongitude`, `TauCeti.FramedBoundaryTorus.distance_eq_of_torus_eq`, `TauCeti.FramedBoundaryTorus.distance_mk_eq_one_iff_exists_basis`, `TauCeti.FramedBoundaryTorus.distance_mk_eq_one_iff_span_eq_top`, `TauCeti.FramedBoundaryTorus.exists_distance_eq_one`, `TauCeti.FramedBoundaryTorus.distance_meridian_eq_one_iff`, `TauCeti.FramedBoundaryTorus.distance_longitude_eq_one_iff`
- `TauCeti.Slope.instMulActionGLProd`, `TauCeti.Slope.exists_smul_eq`, `TauCeti.glMobius`, `TauCeti.slopeEquivStd_smul`, `TauCeti.exists_glMobius_eq`

**Literature-linked results**

- *theorem, close match* — On the torus the geometric intersection number of the simple closed curves with primitive homology classes (p, q) and (p', q') is |pq' − p'q|; Lean takes this formula as the definition of slope distance and evaluates it on rational slope values. (5 declarations; Farb & Margalit 2011)

**Sources**: [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Culler, Gordon, Luecke & Shalen 1987](https://doi.org/10.2307/1971311), *Dehn Surgery on Knots*


### Complete Unknot Surgery Classification and Cosmetic Surgery Sharpness

`PaperLib.LowDimTopology.DehnSurgery.UnknotCosmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/DehnSurgery/UnknotCosmetic.lean) · 43 public theorems · 11 definitions · 984 lines

This module establishes the complete rational surgery classification and Heegaard genus / `S³` recognition dichotomy on the standard unknot in `S³ ⊆ ℝ⁴`, proves homological orientation compatibility of every `-1 / n`-surgery filling `TauCeti.unknotInvIntDehnFilling n`, relates the degree of a homeomorphism between oriented manifolds to `HomologicalOrientation.comap`, constructs an orientation-reversing hyperplane reflection of `S³`, and deduces that all `(1, -n)` slopes on the unknot are simultaneously purely and chirally cosmetic — proving sharpness of the knot nontriviality hypothesis in `TauCeti.CosmeticSurgeryConjecture`, `TauCeti.NiWuCosmeticSurgeryTheorem`, and `TauCeti.HanselmanCosmeticSurgeryTheorem`.

**Main declarations**

- `TauCeti.DehnFilling.changeSlope`, `TauCeti.unknotRatLensWeights`, `TauCeti.unknotRatLensDehnFilling`, `TauCeti.exists_torusHomeomorph_eq_unknotRatLensDehnFilling_gluing`, `TauCeti.DehnFilling.nonempty_homeomorph_lensSpace_of_unknot_rat`: slope reindexing and unified rational lens space realization and uniqueness for `r ≠ 0` in `ℚ`.
- `TauCeti.unknotInvIntSlope`, `TauCeti.value_unknotInvIntSlope`, `TauCeti.unknotInvIntSlope_inj`, `TauCeti.DehnFilling.nonempty_heegaardSplitting_of_unknot`, `TauCeti.DehnFilling.heegaardGenus_eq_zero_iff_of_unknot`, `TauCeti.DehnFilling.heegaardGenus_eq_one_iff_of_unknot`, `TauCeti.DehnFilling.nonempty_homeomorph_sphere_iff_of_unknot`: `(1, -n)` slope arithmetic and complete Heegaard genus and `S³`-recognition dichotomy.
- `TauCeti.unknotOpenExteriorHomeomorph`, `TauCeti.isOrientationCompatible_unknotInvIntDehnFilling`: open unknot exterior connectivity and orientation compatibility of `unknotInvIntDehnFilling n`.
- `TauCeti.HomologicalOrientation.comap_homeomorph_eq_neg_of_degree_eq_neg_one`, `TauCeti.sphereReflectionHomeomorph`, `TauCeti.degree_sphereReflectionHomeomorph`, `TauCeti.comap_sphereReflectionHomeomorph`, `TauCeti.exists_homeomorph_sphere_comap_eq_neg`, `TauCeti.isPurelyCosmetic_unknotInvIntSlope`, `TauCeti.isChirallyCosmetic_unknotInvIntSlope`, `TauCeti.exists_isPurelyCosmetic_unknot_not_eq_neg`: orientation reversal of `S³` and purely / chirally cosmetic slope families on the unknot.

**Literature-linked results**

- *theorem, close match* — Rational surgery on the unknot in the 3-sphere yields the lens space determined by the surgery coefficient; Lean proves that every filling of the unknot exterior along a nonzero rational slope whose gluing is isotopic to a linear torus homeomorphism is homeomorphic to the corresponding lens space. (1 declaration; Saveliev 1999)
- *theorem, close match* — A reflection of the sphere has degree −1; Lean proves this for the hyperplane reflection homeomorphism of the unit sphere with respect to any homological orientation, so that it reverses orientation. (1 declaration; Hatcher 2002)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Saveliev 1999](https://doi.org/10.1515/9783110806359), *Lectures on the Topology of 3-Manifolds*; [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*; [Gordon & Luecke 1989](https://doi.org/10.1090/s0894-0347-1989-0965210-7), *Knots are determined by their complements*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*; [Ni & Wu 2015](https://doi.org/10.1515/crelle-2013-0067), *Cosmetic surgeries on knots in S^3*; [Hanselman 2022](https://doi.org/10.4171/jems/1218), *Heegaard Floer homology and cosmetic surgeries in S^3*; [Bleiler, Hodgson & Weeks 1999](https://doi.org/10.2140/gtm.1999.2.23), *Cosmetic surgery on knots*


