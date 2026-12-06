# Seifert

Area `PaperLib.LowDimTopology.Seifert` of DeepMind's PaperLib: 5 modules, 233 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `NeumannStarPlumbingCalc/SeifertEulerBlowup` | 34 | Seifert Star Plumbings, Hirzebruch–Jung Continuants, and Neumann Blowup Calculus |
| `SeifertCircleAction` | 35 | Smooth Circle Actions on Closed Orientable 3-Manifolds (Seifert–Raymond–Scott) |
| `SeifertFibration` | 47 | Seifert-Fibered Spaces, Model Solid Tori, and Leaf-Space Topology |
| `SeifertGroup` | 76 | Seifert Orbifold Euler Characteristic, Sign-Conjugated Elements, and Seifert Groups |
| `StarPlumbingSeifertInterop/StarPlumbingSeifert` | 41 | Star-Shaped Plumbing and Seifert Orbifold Bridge |

### Seifert Star Plumbings, Hirzebruch–Jung Continuants, and Neumann Blowup Calculus

`PaperLib.LowDimTopology.Seifert.NeumannStarPlumbingCalc.SeifertEulerBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Seifert/NeumannStarPlumbingCalc/SeifertEulerBlowup.lean) · 34 public theorems · 22 definitions · 1,349 lines

Flags: 1 formalization caveat

This module develops four algebraic and lattice-theoretic foundations for plumbed three-manifolds and Seifert fibered rational homology spheres:

1. **Hirzebruch–Jung linear chains and cofactor continuants**: establishes the general `(0, 0)` adjugate identity for arbitrary linear plumbings via truncation of the initial vertex, and specializes to Hirzebruch–Jung chains `hjLinearPlumbing p q`, proving `(-M).det = p`, `M.det = (-1)^k * p`, `(-M).adjugate 0 0 = q`, `hjMatrix l 0 0 = p`, `hjMatrix l 1 0 = q`, negative definiteness, and `Nat.card BoundaryH1 = p` (`hirzebruchJungChain_continuantDet_eq_p`).
2. **Star-shaped Seifert plumbing determinants and rational Euler number**: proves unconditionally over `ℤ` via row/column multilinearity and block-diagonal cofactor expansion that for any star plumbing `P := starPlumbing b len w` with positive leg lengths, `(-P.intersectionMatrix).det = b * ∏ i, α i - ∑ i, β i * ∏ k ≠ i, α k`, where `α i` and `β i` are the continuant and tail continuant of the `i`-th leg. Specializing to `hjStarPlumbing b p q` yields `seifertStarPlumbing_intersectionDet_euler`, linking the determinant to the rational Euler number `e = b - ∑ q_i / p_i`, negative definiteness, and `Nat.card BoundaryH1`.
3. **Neumann blowup/blowdown calculus and linking form isometry**: constructs explicit integral lattice isometries identifying the negated intersection lattice of both vertex blowups `P.blowUpVertex v` and edge blowups `P.blowUpEdge u v h` with `P.negatedIntegralLattice.orthogonalSum (rankOne 1)`. Deduces determinant negation, signature shift by `-1` on the intersection lattice, preservation of negative definiteness, unconditional `ℤ`-linear isomorphisms on `BoundaryH1`, `FiniteBilinearModule.Isometry` on `discriminantBilinearModule` preserving the linking pairing, and Neumann `±1`-leaf absorption on continuants and linear plumbings (`neumannBlowupBlowdown_discriminantGroup_iso`).
4. **Poincaré homology sphere `Σ(2, 3, 5)` = `E₈` and non-unimodular witnesses**: constructs an explicit lattice isometry `brieskorn235StarPlumbing.negatedIntegralLattice ≃ typeE₈RootLattice`, deducing unimodularity, evenness, `det = 1`, and trivial `BoundaryH1` (`poincareSphereE8_starPlumbing_witness`), complemented by a non-unimodular star-plumbing witness (`det = 31`) illustrating blowup discriminant preservation.

**Public declarations** (extracted from source; the module docstring lists none)

`adjugate_zero_zero_eq_det_submatrix_succ`, `submatrix_succ_neg_linearPlumbing_intersectionMatrix`, `adjugate_zero_zero_neg_linearPlumbing`, `hjLinearPlumbing`, `hjLinearPlumbing_def`, `hjLinearPlumbing_weight`, `hjLinearPlumbing_adj`, `det_neg_hjLinearPlumbing`, `det_hjLinearPlumbing`, `adjugate_zero_zero_neg_hjLinearPlumbing`, `hirzebruchJungChain_continuantDet_eq_p`, `seifertEulerNumber`, `seifertEulerNumber_def`, `seifertEulerNumber_eq`, `det_neg_starPlumbing_intersectionMatrix`, `det_starPlumbing_intersectionMatrix`, `seifertStarPlumbing_intersectionDet_euler`, `blowUpVertexNegatedLatticeIsometry`, `blowUpEdgeNegatedLatticeIsometry`, `blowUpVertexIntegralLatticeIsometry`, `blowUpEdgeIntegralLatticeIsometry`, `det_neg_blowUpVertex_intersectionMatrix`, `det_blowUpVertex_intersectionMatrix`, `det_neg_blowUpEdge_intersectionMatrix`, `det_blowUpEdge_intersectionMatrix`, `signature_blowUpVertex_negatedIntegralLattice`, `signature_blowUpVertex_integralLattice`, `signature_blowUpEdge_negatedIntegralLattice`, `signature_blowUpEdge_integralLattice`, `boundaryH1BlowUpVertexEquiv`, `boundaryH1BlowUpVertexEquiv_mk`, `boundaryH1BlowUpVertexEquiv_symm_mk`, `boundaryH1BlowUpEdgeEquiv`, `boundaryH1BlowUpEdgeEquiv_mk`, `boundaryH1BlowUpEdgeEquiv_symm_mk`, `discriminantBilinearIsometryBlowUpVertex`, `discriminantBilinearIsometryBlowUpEdge`, `minusContinuant_one_cons_add_one`, `minusContinuant_neg_one_cons_sub_one`, `det_neg_linearPlumbing_blowUpZero` …

**Literature-linked results**

- *theorem, exact match* — Exact determinant det(-M) = (∏ α_i)(b - ∑ β_i / α_i) linking star-shaped Seifert plumbing matrices to the rational Euler number e = b - ∑ q_i / p_i and |H_1|. (4 declarations; Neumann & Raymond 1978)
- *theorem, exact match* — Explicit integral lattice isometries for Neumann vertex and edge blow-ups, signature shift by ±1, boundary H_1 isomorphism, and discriminant bilinear linking form isometry. (11 declarations; Neumann 1981)

**Sources**: [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Saveliev 2002](https://doi.org/10.1007/978-3-662-04705-7), *Invariants for Homology 3-Spheres*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Neumann & Raymond 1978](https://doi.org/10.1007/bfb0061699), *Seifert manifolds, plumbing, µ-invariant and orientation reversing maps*


### Smooth Circle Actions on Closed Orientable 3-Manifolds (Seifert–Raymond–Scott)

`PaperLib.LowDimTopology.Seifert.SeifertCircleAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Seifert/SeifertCircleAction.lean) · 35 public theorems · 11 definitions · 1,153 lines

Flags: **1 megatheorem** (stated, not proved) · 5 results depend on megatheorems · 1 formalization caveat

Canonical missing-pillar megatheorem and infrastructure (under standard Lean axioms `propext`, `Classical.choice`, `Quot.sound`) for smooth fixed-point-free effective circle actions on closed connected orientable smooth 3-manifolds, connecting `AddCircle` actions and `FundamentalGroup` orbit loops to `TauCeti.IsSeifertFibration` and `TauCeti.OrientableSeifertGroup`.

**Megatheorems (literature results taken as axioms)**

- `seifert_circleAction_orientable_three` — Seifert–Raymond–Scott structure theorem for smooth circle actions on closed orientable 3-manifolds [Raymond 1968]

**Main definitions**

- `PaperLib.LowDimTopology.Seifert.circleOrbitMultiplicity`: point orbit multiplicity `Nat.card (AddAction.stabilizer (AddCircle T₀) x)`.
- `PaperLib.LowDimTopology.Seifert.circleOrbitMultiplicityQuotient`: orbit multiplicity descended to the circle-orbit quotient `M / AddCircle T₀`.
- `PaperLib.LowDimTopology.Seifert.circleOrbitLoop` and `PaperLib.LowDimTopology.Seifert.circleOrbitLoopClass`: parameterized orbit loop `s ↦ [s * T₀] +ᵥ x` and its fundamental-group class in `FundamentalGroup M x`.
- `PaperLib.LowDimTopology.Seifert.prodAddCircleAction`, `PaperLib.LowDimTopology.Seifert.prodAddCircleOrbitHomeomorph`, `PaperLib.LowDimTopology.Seifert.doubleAddCircleAction`, `PaperLib.LowDimTopology.Seifert.doubleAddCircleOrbitHomeomorph`, `PaperLib.LowDimTopology.Seifert.boolProdAddCircleAction`, `PaperLib.LowDimTopology.Seifert.boolProdAddCircleOrbitHomeomorph`: canonical principal, 2-fold non-effective, and disconnected circle actions and their orbit-space homeomorphisms.

**Main results**

- `PaperLib.LowDimTopology.Seifert.stabilizer_vadd_eq_self`, `PaperLib.LowDimTopology.Seifert.circleOrbitMultiplicity_vadd`, `PaperLib.LowDimTopology.Seifert.circleOrbitMultiplicity_eq_one_iff_stabilizer_eq_bot`, `PaperLib.LowDimTopology.Seifert.circleOrbitLoopClass_eq_one_iff`, `PaperLib.LowDimTopology.Seifert.isEmpty_coneOrbit_iff_forall_stabilizer_eq_bot`: orbit invariance and regular/free-action characterizations under standard Lean axioms.
- `PaperLib.LowDimTopology.Seifert.sphere2_prod_addCircle_hypotheses`, `PaperLib.LowDimTopology.Seifert.isSeifertFibration_sphere2_prod_addCircle`: 3D base-case verification on `S² × AddCircle T₀` (`0 < T₀`) under standard Lean axioms.
- `PaperLib.LowDimTopology.Seifert.doubleAddCircleAction_hypotheses_without_faithful`, `PaperLib.LowDimTopology.Seifert.infinite_coneOrbit_doubleAddCircleAction_sphere2`, `PaperLib.LowDimTopology.Seifert.isEmpty_fin_equiv_coneOrbit_doubleAddCircleAction_sphere2`, `PaperLib.LowDimTopology.Seifert.not_connectedSpace_bool_prod_sphere2`, `PaperLib.LowDimTopology.Seifert.not_connectedSpace_bool_prod_sphere2_orbitQuotient`, `PaperLib.LowDimTopology.Seifert.isEmpty_bool_prod_sphere2_orbitQuotient_homeomorph_sphere2`: sharpness counterexamples showing neither `FaithfulVAdd` nor `ConnectedSpace` can be dropped.
- `PaperLib.LowDimTopology.Seifert.seifert_circleAction_orientable_three`: Seifert–Raymond–Scott structure `megatheorem` for smooth fixed-point-free effective circle actions on closed connected orientable 3-manifolds.
- `PaperLib.LowDimTopology.Seifert.seifert_circleAction_orientable_three_isSeifertFibration`, `PaperLib.LowDimTopology.Seifert.seifert_circleAction_orientable_three_isSeifertFibered`, `PaperLib.LowDimTopology.Seifert.seifert_circleAction_orientable_three_modelWithCornersSelf`, `PaperLib.LowDimTopology.Seifert.seifert_circleAction_orientable_euclideanThree`, `PaperLib.LowDimTopology.Seifert.seifert_circleAction_orientable_three_of_free`: `@[megatheorem_corollary]` consequences.

**Literature-linked results**

- *theorem, exact match* — Seifert–Raymond–Scott structure megatheorem: every smooth, faithful, fixed-point-free circle action on a closed connected orientable smooth 3-manifold gives a Seifert fibration over a closed orientable genus-g surface with finitely many exceptional cone orbits and standard OrientableSeifertGroup presentation of π_1. (6 declarations; Raymond 1968)
- *theorem, close match* — Foundational classification of Seifert-fibered closed 3-manifolds, exceptional fibers, and fundamental group presentations. (1 declaration; Seifert 1933)
- *theorem, exact match* — Modern geometric-orbifold statement of the structure theorem for circle actions on closed orientable 3-manifolds. (1 declaration; Scott 1983)

**Sources**: [Orlik 1972](https://doi.org/10.1007/bfb0060329), *Seifert Manifolds*; [Martelli 2016](https://doi.org/10.48550/arxiv.1610.02592), *An Introduction to Geometric Topology*; [Raymond 1968](https://doi.org/10.1090/s0002-9947-1968-0219086-9), *Classification of the Actions of the Circle on 3-Manifolds*; [Seifert 1933](https://doi.org/10.1007/bf02398271), *Topologie dreidimensionaler gefaserter Räume*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*


### Seifert-Fibered Spaces, Model Solid Tori, and Leaf-Space Topology

`PaperLib.LowDimTopology.Seifert.SeifertFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Seifert/SeifertFibration.lean) · 47 public theorems · 6 definitions · 653 lines

This module extends `TauCeti.LowDimTopology.SeifertFibration` along two topological directions:

1. **Model `(p, q)`-fibered solid tori (`TauCeti.SolidTorus`)**: continuous circle action `seifertSMul`, homeomorphisms `seifertHomeomorph`, orbit characterization of `fiberSetoid`, isotropy subgroup `seifertStabilizer` (core-multiplicity vs regular-point triviality), and leaf projection `modelLeafMap` descending via `modelLeafEquiv` to `modelLeafHomeomorph : Quotient (fiberSetoid p q) ≃ₜ closedBall 0 1`.
2. **Global leaf-space topology (`TauCeti.IsSeifertFibration`)**: compact/connected/closed fibers, openness of saturations, openness and closedness of `Quotient.mk''`, saturated open neighborhood shrinking around fibers, Hausdorffness, local compactness, second-countability, and compactness equivalence (`compactSpace_quotient_iff`) for `Quotient r`, together with nontrivial positive and negative witnesses for `IsSeifertFibered`.

**Main declarations**

- `TauCeti.SolidTorus.seifertSMul`, `TauCeti.SolidTorus.seifertHomeomorph`, `TauCeti.SolidTorus.seifertStabilizer`, `TauCeti.SolidTorus.modelLeafMap`, `TauCeti.SolidTorus.modelLeafEquiv`, `TauCeti.SolidTorus.modelLeafHomeomorph`
- `TauCeti.IsSeifertFibration.isCompact_fiber`, `TauCeti.IsSeifertFibration.isConnected_fiber`, `TauCeti.IsSeifertFibration.isClosed_fiber`, `TauCeti.IsSeifertFibration.isOpenMap_quotientMk`, `TauCeti.IsSeifertFibration.exists_isOpen_saturated_subset`, `TauCeti.IsSeifertFibration.isClosedMap_quotientMk`, `TauCeti.IsSeifertFibration.t2Space_quotient`, `TauCeti.IsSeifertFibration.locallyCompactSpace_quotient`, `TauCeti.IsSeifertFibration.compactSpace_quotient_iff`, `TauCeti.IsSeifertFibration.secondCountableTopology_quotient`, `TauCeti.not_isSeifertFibered_bool`

**Sources**: [Orlik 1972](https://doi.org/10.1007/bfb0060329), *Seifert Manifolds*; [Martelli 2016](https://doi.org/10.48550/arxiv.1610.02592), *An Introduction to Geometric Topology*; [Seifert 1933](https://doi.org/10.1007/bf02398271), *Topologie dreidimensionaler gefaserter Räume*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*


### Seifert Orbifold Euler Characteristic, Sign-Conjugated Elements, and Seifert Groups

`PaperLib.LowDimTopology.Seifert.SeifertGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Seifert/SeifertGroup.lean) · 76 public theorems · 23 definitions · 955 lines

Flags: 1 formalization caveat

This module develops the group-theoretic and 2-orbifold invariants associated with Seifert-fibered 3-manifolds:

1. **Base 2-orbifold Euler characteristic (`TauCeti.seifertOrbifoldEulerChar`)**: rational Euler characteristic `χ - ∑ j, (1 - (α j)⁻¹)`, compatibility with `TauCeti.orbifoldEulerChar` on `(2; a, b, c)`, cone-multiplicity bounds, and monotonicity.
2. **Sign-conjugated group elements (`TauCeti.IsSignConjugated`)**: isomorphism invariance (`MulEquiv.isSignConjugated_iff`), normality of `Subgroup.zpowers h`, normality and index `≤ 2` of `Subgroup.centralizer {h}`, and nontrivial witnesses on `DihedralGroup n` and `Perm (Fin 3)`.
3. **Orientable and non-orientable Seifert presentations (`TauCeti.OrientableSeifertGroup`, `TauCeti.NonorientableSeifertGroup`)**: generators, defining relations, universal properties, sign-conjugation and centrality of `h`, representations into `HeisenbergGroup ℚ` and `Multiplicative ℚ` proving infinite order of `h`, and normal cyclic subgroup obstructions.

**Main declarations**

- `TauCeti.seifertOrbifoldEulerChar`, `TauCeti.seifertOrbifoldEulerChar_two_finThree`
- `TauCeti.IsSignConjugated`, `MulEquiv.isSignConjugated_iff`, `TauCeti.IsSignConjugated.normal_zpowers`, `TauCeti.IsSignConjugated.normal_centralizer`, `TauCeti.IsSignConjugated.index_centralizer_le_two`, `TauCeti.isSignConjugated_dihedral_r`, `TauCeti.not_isSignConjugated_perm_swap`
- `TauCeti.OrientableSeifertGroup`, `TauCeti.NonorientableSeifertGroup`
- `OrientableSeifertGroup.toHeisenberg`, `OrientableSeifertGroup.toMultiplicativeRat`, `TauCeti.OrientableSeifertGroup.not_isOfFinOrder_h_succ`, `TauCeti.OrientableSeifertGroup.not_isOfFinOrder_h_of_euler_eq_zero`, `TauCeti.isEmpty_mulEquiv_of_forall_zpowers_normal_eq_one`, `TauCeti.alternatingGroup_fin5_zpowers_normal_eq_one`

**Literature-linked results**

- *theorem, exact match* — Standard presentations of orientable and non-orientable Seifert fundamental groups with regular fiber generator h, normality of ⟨h⟩, and centrality criteria. (10 declarations; Seifert 1933)
- *theorem, close match* — Sign-conjugated fiber elements (g h g⁻¹ = h^{±1}), normality of ⟨h⟩ and index-≤2 centralizer, infinite order of h when g ≥ 1 (via Heisenberg quotient) or e = 0, and normal-cyclic-subgroup obstruction (witnessed by A_5). (10 declarations; Orlik 1972)

**Sources**: [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Orlik 1972](https://doi.org/10.1007/bfb0060329), *Seifert Manifolds*; [Seifert 1933](https://doi.org/10.1007/bf02398271), *Topologie dreidimensionaler gefaserter Räume*


### Star-Shaped Plumbing and Seifert Orbifold Bridge

`PaperLib.LowDimTopology.Seifert.StarPlumbingSeifertInterop.StarPlumbingSeifert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Seifert/StarPlumbingSeifertInterop/StarPlumbingSeifert.lean) · 41 public theorems · 4 definitions · 958 lines

Flags: 1 formalization caveat

This module bridges the Seifert-fibration and Seifert-group theory of `PaperLib.LowDimTopology.Seifert.{SeifertFibration,SeifertGroup}` with the Hirzebruch–Jung continued-fraction and star-shaped plumbing theory of `PaperLib.LowDimTopology.Plumbing.{HirzebruchJung,HirzebruchJungDuality}`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.LowDimTopology.Seifert.seifertStabilizerCoreMulEquiv`: explicit group isomorphism `Multiplicative (ZMod α) ≃* seifertStabilizer p (α : ℤ) a` at any core point `(a.1 : ℂ) = 0` (`0 < α`).
- `PaperLib.LowDimTopology.Seifert.IsNormalizedSeifertInvariants`: normalized leg invariants `0 < q i < α i` with `Nat.Coprime (α i) (q i)`.
- `PaperLib.LowDimTopology.Seifert.seifertPlumbingEulerNumber`: the rational Seifert plumbing Euler number `e = -b + ∑ i, q_i / α_i ∈ ℚ`.

**Main results**

- `PaperLib.LowDimTopology.Seifert.seifertStabilizer_seifertHomeomorph` and `PaperLib.LowDimTopology.Seifert.seifertStabilizer_seifertSMul`: action invariance of `TauCeti.SolidTorus.seifertStabilizer` under the Seifert circle action.
- `PaperLib.LowDimTopology.Seifert.seifertStabilizer_exceptionalMultiplicity` and `PaperLib.LowDimTopology.Seifert.seifertStabilizer_ne_bot_iff_of_fst_eq_zero`: core isotropy cardinality equals `α` and is nontrivial iff `2 ≤ α`, while regular points have trivial stabilizer when `IsCoprime p (α : ℤ)`.
- `PaperLib.LowDimTopology.Seifert.orientableSeifertGen_centralFiber_comm`, `PaperLib.LowDimTopology.Seifert.orientableSeifertGroup_zero_h_mem_center`, and `PaperLib.LowDimTopology.Seifert.orientableSeifertGroup_h_signConjugated_data`: centrality, sign-conjugation, normality of `Subgroup.zpowers h`, and centralizer index `≤ 2`.
- `PaperLib.LowDimTopology.Seifert.not_isOfFinOrder_h_of_seifertPlumbingEulerNumber_eq_zero`: infinite order of the regular fiber `h` when the Seifert plumbing Euler number vanishes.
- `PaperLib.LowDimTopology.Seifert.seifertOrbifoldEulerChar_threeFiber_sign`: exact spherical / Euclidean / hyperbolic trichotomy for three-fiber `S²`-base orbifolds, along with monotonicity and higher-genus / multi-fiber negativity bounds.
- `PaperLib.LowDimTopology.Seifert.starPlumbing_hirzebruchJung_continuedFrac`: identification of each leg of `TauCeti.hjStarPlumbing b α q` with `TauCeti.hjExpand (α i) (q i)`, its continued fraction, continuants, and uniqueness.
- `PaperLib.LowDimTopology.Seifert.hjStarPlumbing_exists_harmonicTestVector` and `PaperLib.LowDimTopology.Seifert.hjStarPlumbing_isNegativeDefinite_iff`: exact characterization `(TauCeti.hjStarPlumbing b α q).IsNegativeDefinite ↔ seifertPlumbingEulerNumber b α q < 0`, plus the 3-fiber spherical/ADE and Euclidean bridges.

**Literature-linked results**

- *theorem, exact match* — Sign trichotomy of χ_orb(2; α_1, α_2, α_3) = 1/α_1 + 1/α_2 + 1/α_3 - 1 into spherical (> 0), Euclidean (= 0), and hyperbolic (&lt; 0) triangle orbifolds, plus negativity for higher-genus and punctured-torus bases. (5 declarations; Scott 1983)
- *theorem, exact match* — Bridge between normalized Seifert invariants, plumbing Euler number e = -b + ∑ q_i/α_i, and Hirzebruch–Jung star-shaped plumbings, proving negative definiteness iff e &lt; 0 (and spherical/Euclidean specializations). (9 declarations; Neumann & Raymond 1978)

**Sources**: [Neumann & Raymond 1978](https://doi.org/10.1007/bfb0061699), *Seifert manifolds, plumbing, µ-invariant and orientation reversing maps*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; [Saveliev 2002](https://doi.org/10.1007/978-3-662-04705-7), *Invariants for Homology 3-Spheres*; [Orlik 1972](https://doi.org/10.1007/bfb0060329), *Seifert Manifolds*


