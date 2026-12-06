# Kirby Calculus

Area `PaperLib.LowDimTopology.KirbyCalculus` of DeepMind's PaperLib: 3 modules, 215 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FennRourkeLinkingForm/KirbyDiscriminantForm` | 75 | Fenn-Rourke Equivalence, Discriminant Linking Form, and Spin Structures |
| `LinkFillingSlopeInterop/LinkDehnFillingMeridianSlopeGluingBridge` | 69 | Link Dehn Fillings, Meridian-Slope Gluing, and Kirby Framing Shifts |
| `SignedPlumbingLatticeInterop/SignedLatticeBridge` | 71 | Signed Plumbing Lattice Complex, Koszul Product, Euler Characteristic, and One-Vertex Bridge |

### Fenn-Rourke Equivalence, Discriminant Linking Form, and Spin Structures

`PaperLib.LowDimTopology.KirbyCalculus.FennRourkeLinkingForm.KirbyDiscriminantForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/KirbyCalculus/FennRourkeLinkingForm/KirbyDiscriminantForm.lean) · 75 public theorems · 25 definitions · 1,499 lines

Flags: 1 formalization caveat

Algebra and invariants of symmetric integral linking/framing matrices for oriented 3-manifolds: Kirby `K₁`/`K₂` moves (`kirbyBlowUp`, `kirbyHandleSlide`, `Kirby12Equiv`), Fenn-Rourke `±1`-blow-ups (`fennRourkeBlowUp`, `FennRourkeEquiv`, `fennRourkeMove_decomposes_kirby12`), the finite discriminant linking form and Sylvester signature (`linkingCokernel`, `discriminantLinkingForm`, `matrixSignature`, `linkingMatrix_discriminantPairing_inv`), mod-2 characteristic sublinks and spin structures (`characteristicSublinks`, `wu_quadratic_modTwo`, `evenFraming_spinStructure_count_h1Mod2`), and non-vacuity witnesses (`(1)`, `(0)`, `(p)`, Hopf). All proofs use standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`finSuccEquiv`, `finSuccEquiv_inl`, `finSuccEquiv_inr`, `finSuccEquiv_symm_castSucc`, `finSuccEquiv_symm_last`, `kirbyBlowUp`, `kirbyBlowUp_def`, `kirbyBlowUp_apply_inl_inl`, `kirbyBlowUp_apply_inl_inr`, `kirbyBlowUp_apply_inr_inl`, `kirbyBlowUp_apply_inr_inr`, `kirbyBlowUp_isSymm`, `kirbyBlowUp_det`, `handleSlideMatrix`, `handleSlideMatrix_def`, `handleSlideMatrix_apply`, `handleSlideMatrix_mul_neg`, `handleSlideMatrix_det_one`, `isUnit_det_handleSlideMatrix`, `kirbyHandleSlide`, `kirbyHandleSlide_def`, `kirbyHandleSlide_isSymm`, `kirbyHandleSlide_det`, `kirbyHandleSlide_submatrix`, `fennRourkeBlowUp`, `fennRourkeBlowUp_def`, `fennRourkeBlowUp_apply_inl_inl`, `fennRourkeBlowUp_apply_inl_inr`, `fennRourkeBlowUp_apply_inr_inl`, `fennRourkeBlowUp_apply_inr_inr`, `fennRourkeBlowUp_isSymm`, `fennRourkeBlowUp_zero`, `fennRourkeBlowUp_det`, `Kirby12Step`, `Kirby12Equiv`, `kirby12Equiv_def`, `kirby12Equiv_equivalence`, `kirby12Equiv_refl`, `kirby12Equiv_symm`, `kirby12Equiv_trans` …

**Literature-linked results**

- *theorem, close match* — Fenn–Rourke ±1-blow-up move on symmetric integral linking matrices and its decomposition into Kirby K₁ and K₂ moves. (4 declarations; Fenn & Rourke 1979)
- *theorem, close match* — Invariance of nondegeneracy and the Q/Z-valued discriminant linking form under unimodular congruence, ±1 blow-ups, and Kirby/Fenn–Rourke equivalence. (5 declarations; Gompf & Stipsicz 1999)
- *theorem, exact match* — Sylvester positive/negative inertia indices and signature of symmetric integral matrices, invariance under congruence, and ±1 shift under Kirby blow-up. (7 declarations; Milnor & Husemoller 1973)
- *theorem, close match* — Mod-2 characteristic sublinks (Wu covectors A c ≡ diag(A) mod 2), existence, affine H^1(Y; Z/2Z)-torsor structure, and spin-structure count. (7 declarations; Kaplan 1979)
- *theorem, close match* — Classification of spin structures on a closed oriented 3-manifold presented by surgery on a framed link via characteristic sublinks. (3 declarations; Kirby 1989)

**Sources**: [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Prasolov & Sossinsky 1996](https://doi.org/10.1090/mmono/154), *Knots, Links, Braids and 3-Manifolds*; [Kirby 1978](https://doi.org/10.1007/bf01406222), *A calculus for framed links in S^3*; [Fenn & Rourke 1979](https://doi.org/10.1016/0040-9383(79)90010-7), *On Kirby's calculus of links*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Kaplan 1979](https://doi.org/10.1090/s0002-9947-1979-0539917-x), *Constructing Framed 4-Manifolds with Given Almost Framed Boundaries*; [Kirby 1989](https://doi.org/10.1007/bfb0089031), *The Topology of 4-Manifolds*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Link Dehn Fillings, Meridian-Slope Gluing, and Kirby Framing Shifts

`PaperLib.LowDimTopology.KirbyCalculus.LinkFillingSlopeInterop.LinkDehnFillingMeridianSlopeGluingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/KirbyCalculus/LinkFillingSlopeInterop/LinkDehnFillingMeridianSlopeGluingBridge.lean) · 69 public theorems · 15 definitions · 1,306 lines

This module develops the universal gluing, descent, quotient-continuity, compactness, slope-casting, and Kirby framing-shift theory connecting multi-component link Dehn fillings (`TauCeti.LinkDehnFilling`) with rational link surgery slopes (`TauCeti.IsSolidTorusLinkNeighborhood.surgerySlope`) and simultaneous solid-torus meridian twists. All results are proved under standard Lean axioms.

**Main definitions**

- `LowDimTopology.DehnFillingHyperidealInterop.CompatibleFillingMaps`: boundary-gluing compatibility for maps defined on a link exterior and its filling solid tori.
- `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFillingContinuousMapEquiv`: universal pushout equivalence for continuous maps out of a finite-component link Dehn filling.
- `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFillingCastSlope`: slope-family transport for a link Dehn filling.
- `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFillingHomeomorphOfSolidTorus`, `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFillingHomeomorphOfTwist`: multi-component solid-torus gluing homeomorphisms, including Kirby meridian-twist invariance.
- `LowDimTopology.DehnFillingHyperidealInterop.kirbySlopeShift`, `LowDimTopology.DehnFillingHyperidealInterop.kirbySlopeShiftEquiv`: the `ℤ`-action on `OnePoint ℚ` translating finite rational slopes by integers while fixing `∞`.
- `LowDimTopology.DehnFillingHyperidealInterop.twistBoundaryHomologyCongr`, `LowDimTopology.DehnFillingHyperidealInterop.twistBoundarySlopeCongr`: canonical boundary homology and slope identifications induced by a meridian twist of a solid-torus neighborhood.
- `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFillingOfTwistNeighborhood`, `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFillingCompTwistSurgerySlope`: transport of link Dehn fillings across simultaneous meridian twists of the solid-torus neighborhoods.
- `LowDimTopology.DehnFillingHyperidealInterop.trivialSurgeryDehnFilling`: canonical trivial `∞`-surgery Dehn filling recovering the ambient space.

**Main results**

- `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFilling_desc_boundaryAgree_simp`: glued maps agree across every exterior and filling boundary torus.
- `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFilling_continuous_iff`: universal quotient continuity criterion for maps out of a finite-component link Dehn filling.
- `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFilling_range_inter_iUnion_solidTorus`, `LowDimTopology.DehnFillingHyperidealInterop.linkDehnFilling_compactSpace`: boundary-torus intersections and compactness of a finite-component link Dehn filling in a compact ambient space.
- `LowDimTopology.DehnFillingHyperidealInterop.surgerySlope_meridian_framingChange`: Kirby framing-shift formula and `∞`-meridian invariance for link surgery slopes.
- `LowDimTopology.DehnFillingHyperidealInterop.framingNumber_comp_twist`, `LowDimTopology.DehnFillingHyperidealInterop.surgerySlope_compTwist_invariant`: Seifert framing transformation and geometric invariance of surgery slopes under solid-torus meridian twists.
- `LowDimTopology.DehnFillingHyperidealInterop.surgerySlope_infty_trivialFilling_iff`: characterization of all-`∞` rational surgery slopes as all-meridian trivial fillings.
- `LowDimTopology.DehnFillingHyperidealInterop.unknot_kirbyFramingShift_witness`, `LowDimTopology.DehnFillingHyperidealInterop.hopfLink_trivialSurgery_gluing_witness`: concrete non-degenerate witnesses on the unknot and two-component Hopf link in `S³`.

**Literature-linked results**

- *theorem, close match* — Universal gluing, continuity descent, and compactness for a link Dehn filling covered by the closed link exterior and finitely many solid tori. (4 declarations; Munkres 2000)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; Munkres 2000, *Topology*; [Gordon 1983](https://doi.org/10.1090/s0002-9947-1983-0682725-0), *Dehn Surgery and Satellite Knots*


### Signed Plumbing Lattice Complex, Koszul Product, Euler Characteristic, and One-Vertex Bridge

`PaperLib.LowDimTopology.KirbyCalculus.SignedPlumbingLatticeInterop.SignedLatticeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/KirbyCalculus/SignedPlumbingLatticeInterop/SignedLatticeBridge.lean) · 71 public theorems · 20 definitions · 1,486 lines

Bridges the oriented `R[U]`-valued plumbing lattice homology of `TauCeti.LowDimTopology.Plumbing.Signed` and the `𝔽₂[U]`-valued lattice homology theory of `TauCeti`, proved under standard Lean axioms:

1. **Base change and mod-`2` reduction** (`signedLatticeShortComplex_modTwo_reduction`).
2. **Disjoint-sum order and signed Koszul Leibniz rule** (`signedLatticeDifferential_disjointSum_split`, `exists_disjointSum_plumbing_witness`).
3. **Cubical grading, signed augmentation, and Euler characteristic** (`signedLatticeHomology_eulerChar_exact`).
4. **Rank-one and one-vertex witnesses** (`singleVertexFraming_plumbing_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`signedLatticeMapRange`, `signedLatticeMapRange_def`, `signedLatticeMapRange_apply`, `signedLatticeMapRange_single`, `signedLatticeMapRange_id`, `signedLatticeMapRange_comp`, `signedLatticeDifferentialOnGenerator_mapRange`, `signedLatticeDifferential_signedLatticeMapRange`, `signedLatticeMapRange_mem_ker`, `signedLatticeMapRange_mem_range`, `signedLatticeHomologyClass`, `signedLatticeHomologyClass_eq_zero_iff`, `signedLatticeHomologyClass_smul`, `signedLatticeHomologyClass_eq_iff`, `signedLatticeHomologyBaseChange`, `signedLatticeHomologyBaseChange_class`, `signedLatticeHomologyBaseChange_id`, `signedLatticeHomologyBaseChange_comp`, `signedLatticeShortComplex_zmod_two`, `signedLatticeHomologyZModTwoIso`, `signedLatticeHomologyModTwoReduction`, `latticeDifferential_signedLatticeMapRange`, `signedLatticeShortComplex_modTwo_reduction`, `disjointSumLinearOrder`, `signedCubicalParitySign`, `signedCubicalParitySign_single`, `signedCubicalParitySign_comp_self`, `signedCubicalParitySign_zmod_two`, `directionIndex_prod_inl`, `directionIndex_prod_inr`, `signedExternalProduct`, `signedExternalProduct_single_single`, `signedLatticeDifferentialOnGenerator_prod`, `signedLatticeDifferential_disjointSum_split`, `signedLatticeDifferential_disjointSum_split_zmod_two`, `exists_disjointSum_plumbing_witness`, `signedDegreePart`, `mem_signedDegreePart`, `single_mem_signedDegreePart`, `signedDegreePart_zmod_two` …

**Literature-linked results**

- *theorem, close match* — Cubical chain complex grading, signed augmentation, non-vanishing, Euler characteristic identity, and explicit R[U]-module identification for empty and one-vertex plumbings. (11 declarations; Némethi 2008)

**Sources**: [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*


