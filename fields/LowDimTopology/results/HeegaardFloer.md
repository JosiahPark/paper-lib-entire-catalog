# Heegaard Floer

Area `PaperLib.LowDimTopology.HeegaardFloer` of DeepMind's PaperLib: 2 modules, 94 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LensRegionHomologyInterop/RegionSurgeryBridge` | 69 | Heegaard Region Systems and Dehn Surgery Homology Bridge |
| `SurgeryPlumbingInterop/SlopePlumbingHomology` | 25 | Modular Slope Distance, Plumbing Edge Blow-Up, and Heegaard Cycle Exactness |

### Heegaard Region Systems and Dehn Surgery Homology Bridge

`PaperLib.LowDimTopology.HeegaardFloer.LensRegionHomologyInterop.RegionSurgeryBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/HeegaardFloer/LensRegionHomologyInterop/RegionSurgeryBridge.lean) · 69 public theorems · 15 definitions · 1,190 lines

This module connects the homology of solid-torus knot exteriors and Dehn fillings with the combinatorial periodic-domain, curve-homology, and `Spin^c` structures of Heegaard region systems. All results are proved under standard Lean axioms.

**Main declarations**

- `LowDimTopology.LensHeegaardSplittingInterop.complementRetractEndo`, `LowDimTopology.LensHeegaardSplittingInterop.solidTorusComplement_retractIdempotent`: idempotence of the radial retraction onto a knot exterior, boundary fixation under the deformation retraction homotopy, and mutual-inverse degree-`1` homology maps.
- `LowDimTopology.LensHeegaardSplittingInterop.solidTorusExterior_boundaryMap_meridianLong`, `LowDimTopology.LensHeegaardSplittingInterop.unknotExterior_boundaryMap_meridianLong`: evaluation of `exteriorBoundaryHomologyMap` on meridians, longitudes, preferred longitudes, and `(p, q)` curves, its kernel and surjectivity, and specialization to the unknot exterior.
- `LowDimTopology.LensHeegaardSplittingInterop.regionPeriodicObstacle`, `LowDimTopology.LensHeegaardSplittingInterop.heegaardRegion_periodicDomain_kernel`, `LowDimTopology.LensHeegaardSplittingInterop.lensSpace_periodicDomain_characterization`: characterization of periodic domains as the kernel of basepoint evaluation paired with domain boundary modulo curve cycles, together with the lens-space kernel evaluations.
- `LowDimTopology.LensHeegaardSplittingInterop.dehnFillingFirstHomologyZModEquiv`, `LowDimTopology.LensHeegaardSplittingInterop.slopeCokerEquiv`, `LowDimTopology.LensHeegaardSplittingInterop.dehnFilling_pqSlope_cokerEquiv_zmodP`: canonical `ℤ`-linear isomorphisms identifying `H₁(Y; ℤ)`, the exterior boundary-slope cokernel, and `ZMod p` for `(p, q)` Dehn surgery.
- `LowDimTopology.LensHeegaardSplittingInterop.unknotLensSpaceFirstHomologyEquivZMod`, `LowDimTopology.LensHeegaardSplittingInterop.unknotLensSpaceFirstHomologyEquivCurveHomology`, `LowDimTopology.LensHeegaardSplittingInterop.lensSpaceSpincVAdd`, `LowDimTopology.LensHeegaardSplittingInterop.lensSpaceSpincOrbit`: interoperability between unknot lens-space Dehn fillings and lens-space Heegaard region systems, the free transitive `ZMod p`-action on combinatorial `Spin^c` classes, and concrete witnesses for `p = 3` (`q = 1`), `p = 1` (`S³`), and `p = 0` (`S¹ × S²`).

**Literature-linked results**

- *theorem, close match* — Deformation retraction of a knot complement onto its compact exterior, meridian–longitude boundary homology maps, and first homology H₁ ≅ ℤ/pℤ of (p, q)-Dehn surgery / lens spaces. (8 declarations; Rolfsen 1976)
- *theorem, close match* — Exact kernel characterization of periodic domains via basepoint evaluation and curve-cycle boundary, isomorphism between surgery H₁(L(p, q)) and Heegaard curve homology, and free transitive H₁ torsor action on Spin^c(L(p, q)). (8 declarations; Ozsváth & Szabó 2004)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Ozsváth & Szabó 2008](https://doi.org/10.2140/agt.2008.8.101), *Knot Floer homology and integer surgeries*


### Modular Slope Distance, Plumbing Edge Blow-Up, and Heegaard Cycle Exactness

`PaperLib.LowDimTopology.HeegaardFloer.SurgeryPlumbingInterop.SlopePlumbingHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/HeegaardFloer/SurgeryPlumbingInterop/SlopePlumbingHomology.lean) · 25 public theorems · 8 definitions · 1,024 lines

This module establishes three algebraic and topological bridges across Dehn surgery, `4`-manifold plumbing calculus, and combinatorial Heegaard Floer homology under standard Lean axioms:

1. **Modular action, Farey distance, and unknot lens-space homology**: invariance of `TauCeti.Slope.distance` under `SL(2, ℤ)` and `GL(2, ℤ)`, Möbius equivariance under `TauCeti.glMobius`, transitive `SL(2, ℤ)` characterization of Farey neighbors `Slope.distance s₁ s₂ = 1`, framing-torus distance identities, and first-homology identifications for unknot and rational lens-space fillings.
2. **Plumbing edge blow-up congruence, signature, and boundary `H₁`**: explicit unimodular block-shear congruence between `(P.blowUpEdge u v h).intersectionMatrix` and `Matrix.fromBlocks P.intersectionMatrix 0 0 !![-1]`, determinant negation, `|det|` preservation, signature shift `σ(P') = σ(P) - 1`, negative-definiteness equivalence, and an explicit `ℤ`-linear isomorphism `(P.blowUpEdge u v h).BoundaryH1 ≃ₗ[ℤ] P.BoundaryH1`.
3. **Heegaard periodic domains, arc cycles, and curve homology exactness**: exact characterization of `H.periodicDomains`, `H.domainBoundary`, `H.curveCycles`, `H.arcCycles`, `H.arcRelations = H.curveCycles ⊔ H.domainBoundary.range`, and `H.CurveHomology` for both multi-pointed and singly-pointed Heegaard region systems.

**Main definitions**

- `PaperLib.LowDimTopology.SurgeryPlumbingInterop.optionEquivSumFinOne`: canonical bijection `Option V ≃ V ⊕ Fin 1` placing the exceptional vertex `none` in the second block.
- `PaperLib.LowDimTopology.SurgeryPlumbingInterop.blowUpEdgeCongrShear`: unimodular lower block shear matrix `(1, 0; L_{u,v}, 1)` on `V ⊕ Fin 1` realizing the total-transform basis change of an edge blow-up.
- `PaperLib.LowDimTopology.SurgeryPlumbingInterop.boundaryH1BlowUpEdgeEquiv`: explicit `ℤ`-linear isomorphism `(P.blowUpEdge u v h).BoundaryH1 ≃ₗ[ℤ] P.BoundaryH1`.
- `PaperLib.LowDimTopology.SurgeryPlumbingInterop.basepointEval`: basepoint evaluation homomorphism `(Region → ℤ) →+ (Basepoint → ℤ)` on `2`-chains of a `HeegaardRegionSystem`.

**Main results**

- `PaperLib.LowDimTopology.SurgeryPlumbingInterop.slope_glAction_fareyDistance`, `PaperLib.LowDimTopology.SurgeryPlumbingInterop.fareyDistance_eq_one_iff_exists_sl2Z`, `PaperLib.LowDimTopology.SurgeryPlumbingInterop.slope_modularAction_fareyDistance`: `GL(2, ℤ)` and `SL(2, ℤ)` invariance of geometric slope distance, Möbius equivariance, and Farey-edge transitivity.
- `PaperLib.LowDimTopology.SurgeryPlumbingInterop.framedBoundaryTorus_distance_shiftLongitude_eq`, `PaperLib.LowDimTopology.SurgeryPlumbingInterop.lensSpace_unknotRat_firstHomology`, `PaperLib.LowDimTopology.SurgeryPlumbingInterop.lensSpace_firstHomology_order_of_slope`, and `natCard_firstHomology_eq_distance_preferredLongitude`: order, finiteness, and cyclic-group presentation of `H₁(Y; ℤ)` for knot exteriors and rational unknot lens-space fillings.
- `PaperLib.LowDimTopology.SurgeryPlumbingInterop.blowUpEdge_intersectionMatrix_congr`, `PaperLib.LowDimTopology.SurgeryPlumbingInterop.plumbingBlowUp_det_signature_invariance`, `PaperLib.LowDimTopology.SurgeryPlumbingInterop.mem_intersectionRange_blowUpEdge_iff`, `PaperLib.LowDimTopology.SurgeryPlumbingInterop.plumbingBlowUp_boundaryH1_iso`: block-shear congruence, determinant, signature, negative-definiteness, boundary `H₁`, unimodularity, and discriminant-group invariance under plumbing edge blow-ups.
- `PaperLib.LowDimTopology.SurgeryPlumbingInterop.heegaardDomain_periodicCycle_exact`, `PaperLib.LowDimTopology.SurgeryPlumbingInterop.heegaardDomain_periodicCycle_exact_singleton`: exactness relating periodic domains, basepoint evaluation, domain boundaries, curve cycles, and curve homology for general and singly-pointed Heegaard diagrams.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*


