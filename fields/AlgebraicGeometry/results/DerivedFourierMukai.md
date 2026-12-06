# Derived Fourier Mukai

Area `PaperLib.AlgebraicGeometry.DerivedFourierMukai` of DeepMind's PaperLib: 6 modules, 120 public theorems, 81 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BridgelandManifold` | 47 | Numerical Grothendieck Groups, Bridgeland Deformation Charts & Wall-Chamber Structure |
| `DeformedSlicing` | 8 | Global Deformed Bridgeland Slicings and Deformed Stability Conditions |
| `DerivedCohPerf` | 24 | Bounded Coherent Derived Categories, Perfect Complexes, and Orlov Singularity Categories |
| `GrothendieckDualityExt` | 12 | Global/Local `Ext`, Derived Projection Formula, Closed `i^!`, and `Ext` Serre Duality |
| `ThinSliceFiltration` | 12 | Thin-Slice Deformed Semistability, Harder–Narasimhan Filtrations, and Window Independence |
| `ThinSliceSupport` | 17 | Thin-Slice Phase Lifting, Deformed Support Bounds, and Active Lattice Finiteness |

### Numerical Grothendieck Groups, Bridgeland Deformation Charts & Wall-Chamber Structure

`PaperLib.AlgebraicGeometry.DerivedFourierMukai.BridgelandManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedFourierMukai/BridgelandManifold.lean) · 47 public theorems · 13 definitions · 1,066 lines

This module develops the universe-polymorphic triangulated numerical Grothendieck group `K_num(D)` of an essentially small triangulated category equipped with a biadditive Euler pairing (together with bounded `t`-structure heart compatibility and Serre-functor radical coincidence), lifts the universal-cover action of `GL⁺(2, ℝ)` to `BridgelandStabilitySpace D v`, proves Bridgeland's local injectivity theorem (`d(P_σ, P_τ) < 1/4` and `Z_σ = Z_τ ⟹ σ = τ`), rank-zero base local homeomorphism, deck non-injectivity, and Bridgeland's deformation local-homeomorphism theorem (`chargeProj : Stab_v(D) → (V →L[ℝ] ℂ)`) unconditionally under standard Lean axioms by gluing thin-slice deformed stability conditions, and derives complex chart homeomorphisms and the open-dense wall-and-chamber structure on `Stab_v(D)`.

**Main declarations**

- `CategoryTheory.Triangulated.leftNumericalRadical`, `CategoryTheory.Triangulated.rightNumericalRadical`, `CategoryTheory.Triangulated.numericalRadical`, and `CategoryTheory.Triangulated.NumericalGrothendieckGroup`: two-sided numerical radical and numerical Grothendieck group `K_num(D) = K₀(D) / numericalRadical χ` for a biadditive pairing `χ : TriangulatedK0 D →+ TriangulatedK0 D →+ ℤ`, with `numericalClass`, shift/triangle laws, bounded `t`-structure heart surjection `heartNumericalHom`, and Serre-duality radical coincidence `leftNumericalRadical_eq_rightNumericalRadical_of_serreSymm`.
- `CategoryTheory.Triangulated.BridgelandStabilitySpace.instMulActionUniversalCoverGL2Pos`, `CategoryTheory.Triangulated.BridgelandStabilitySpace.actRight`, and `CategoryTheory.Triangulated.BridgelandStabilitySpace.chargeProj`: universal-cover action and `1`-Lipschitz continuous central charge forgetful projection `Stab_v(D) → (V →L[ℝ] ℂ)`.
- `CategoryTheory.Triangulated.BridgelandPreStability.eq_of_charge_eq_of_slicing_edist_lt_quarter`, `CategoryTheory.Triangulated.BridgelandStabilitySpace.injOn_chargeProj_eball_eighth`, `BridgelandStabilitySpace.isLocalHomeomorph_chargeProj_of_subsingleton`, and `CategoryTheory.Triangulated.BridgelandStabilitySpace.not_injective_chargeProj`: Bridgeland's local injectivity lemma (`Lemma 6.4`), rank-zero base local homeomorphism, and deck non-global-injectivity proved unconditionally under standard Lean axioms.
- `CategoryTheory.Triangulated.bridgeland_deformation_isLocalHomeomorph`, `CategoryTheory.Triangulated.BridgelandStabilitySpace.isOpenMap_chargeProj`, and `CategoryTheory.Triangulated.BridgelandStabilitySpace.exists_openPartialHomeomorph_chargeProj`: constructive Bridgeland--Bayer deformation local-homeomorphism theorem and local chart homeomorphisms.
- `CategoryTheory.Triangulated.stabilityDeterminantWall`, `CategoryTheory.Triangulated.stabilityMarginalWall`, and `CategoryTheory.Triangulated.stabilityChamberComplement`: determinant and marginal walls and open-dense finite-wall chamber complements inside `BridgelandStabilitySpace D v`.
- Bridgeland (2007), *Stability conditions on triangulated categories*, Ann. of Math. (2) 166, 317--345, Theorem 1.2, Section 6 (Lemma 6.4), and Section 9
- Kontsevich--Soibelman (2008), *Stability structures, motivic Donaldson--Thomas invariants and cluster transformations*, and Bayer (2019), *A short proof of the deformation property of Bridgeland stability conditions*, Math. Ann. 375, 1597--1613, Theorem 1.2 (`\label{thm:bm-bridgeland-deformation}`, `\label{thm:bm-wall-chamber}`).

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Bayer 2019](https://doi.org/10.1007/s00208-019-01900-w), *A short proof of the deformation property of Bridgeland stability conditions*; [Kontsevich & Soibelman 2008](https://arxiv.org/abs/0811.2435), *Stability structures, motivic Donaldson-Thomas invariants and cluster transformations*


### Global Deformed Bridgeland Slicings and Deformed Stability Conditions

`PaperLib.AlgebraicGeometry.DerivedFourierMukai.DeformedSlicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedFourierMukai/DeformedSlicing.lean) · 8 public theorems · 6 definitions · 1,042 lines

This module glues thin-slice Harder--Narasimhan filtrations across overlapping phase windows of width at most `7 / 8` to construct a global Bridgeland slicing `deformedSlicing` and a deformed stability condition `deformedStability : BridgelandStabilitySpace D cl` for every continuous linear central charge `W : V →L[ℝ] ℂ` within `thinDeformRadius σ₀ (1 / 64)` of `σ₀.linearCharge`, together with the quantitative slicing metric estimate `edist ≤ ENNReal.ofReal ε`.

**Main declarations**

- `CategoryTheory.Triangulated.thinDeformRadius_mono`: monotonicity of `thinDeformRadius σ₀ ε` on `[0, 1 / 64]`.
- `CategoryTheory.Triangulated.deformedSliceObjProp_hom_eq_zero`: global semistable Hom-vanishing from higher deformed phase `φ₁` to strictly lower deformed phase `φ₂ < φ₁`.
- `CategoryTheory.Triangulated.exists_deformed_harderNarasimhan`: existence of global Harder--Narasimhan triangle towers for `deformedSliceObjProp σ₀ W`.
- `CategoryTheory.Triangulated.deformedSlicing` and `CategoryTheory.Triangulated.deformedStability`: global deformed Bridgeland slicing and deformed stability condition with linear central charge `W` and uniform norm support bound.
- `CategoryTheory.Triangulated.edist_deformedSlicing_le` and `CategoryTheory.Triangulated.edist_slicing_deformedStability_le`: quantitative bound `σ₀.slicing.edist (deformedStability σ₀ Γ hv hW).slicing ≤ ENNReal.ofReal ε` whenever `‖W - σ₀.linearCharge‖ < thinDeformRadius σ₀ ε` for `0 < ε ≤ 1 / 64`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Bayer 2019](https://doi.org/10.1007/s00208-019-01900-w), *A short proof of the deformation property of Bridgeland stability conditions*


### Bounded Coherent Derived Categories, Perfect Complexes, and Orlov Singularity Categories

`PaperLib.AlgebraicGeometry.DerivedFourierMukai.DerivedCohPerf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedFourierMukai/DerivedCohPerf.lean) · 24 public theorems · 22 definitions · 1,432 lines

Scheme-level bounded coherent derived categories `Dᵇ_coh(X)` (`Scheme.BoundedDerivedCoh`), locally perfect derived categories `Perf(X)` (`Scheme.PerfComplexCat`), their triangulated subcategory and heart structures, Oka-coherent and quasi-compact comparisons, and Orlov's triangulated category of singularities `D_sg(X) = Dᵇ_coh(X) / Perf(X)` (`Scheme.OrlovSingularityCategory`), together with regular vanishing, the affine and Landau–Ginzburg matrix-factorization bridges, and non-degenerate dual-number singularity witnesses under standard Lean axioms.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.extUnitCohomologyAddEquiv`, `AlgebraicGeometry.Scheme.Modules.exists_hom_Q_map_eq_of_isStrictlyPerfect_spec`, `AlgebraicGeometry.Scheme.Modules.instIsTriangulatedDerivedPerfect`.
- `AlgebraicGeometry.Scheme.BoundedDerivedCoh`, `AlgebraicGeometry.Scheme.PerfComplexCat`, `AlgebraicGeometry.Scheme.Modules.derivedCoherentBoundedHeartEquiv`, `AlgebraicGeometry.Scheme.Modules.derivedCoherentBounded_eq_derivedFinitePresentationBounded`, `AlgebraicGeometry.Scheme.Modules.derivedPerfectBounded`, `AlgebraicGeometry.Scheme.Modules.derivedPerfect_le_derivedCoherentBounded`.
- `AlgebraicGeometry.Scheme.cohPerfect`, `AlgebraicGeometry.Scheme.OrlovSingularityCategory`, `AlgebraicGeometry.Scheme.orlovSingularityQuotient`.
- `AlgebraicGeometry.Scheme.cohPerfect_eq_top_of_forall_coherent_single`, `AlgebraicGeometry.Scheme.cohPerfect_spec_eq_top_of_globalDimension_lt_top`, `AlgebraicGeometry.Scheme.isZero_orlovSingularityCategory_spec_of_isRegularLocalRing`.
- `AlgebraicGeometry.Scheme.affineBoundedCohFunctor`, `AlgebraicGeometry.Scheme.affineOrlovSingularityFunctor`, `AlgebraicGeometry.Scheme.landauGinzburgToOrlovSingularity`, `AlgebraicGeometry.Scheme.not_derivedPerfect_specDualNumber_residue`, `AlgebraicGeometry.Scheme.cohPerfect_specDualNumber_ne_top`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Orlov 2009](https://doi.org/10.1007/978-0-8176-4747-6_16), *Derived Categories of Coherent Sheaves and Triangulated Categories of Singularities*; [Orlov 2006](https://doi.org/10.1070/sm2006v197n12abeh003824), *Triangulated categories of singularities and equivalences between Landau-Ginzburg models*; [Krause 2005](https://doi.org/10.1112/s0010437x05001375), *The stable derived category of a Noetherian scheme*


### Global/Local `Ext`, Derived Projection Formula, Closed `i^!`, and `Ext` Serre Duality

`PaperLib.AlgebraicGeometry.DerivedFourierMukai.GrothendieckDualityExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedFourierMukai/GrothendieckDualityExt.lean) · 12 public theorems · 28 definitions · 1,113 lines

Building on `PaperLib.AlgebraicGeometry.DerivedFourierMukai.DerivedCohPerf`, this module develops the derived-sheaf and Grothendieck–Serre duality calculus on schemes under standard Lean axioms:

1. **Global `Ext`, derived internal `Rℋom`, sheaf `ℰxt`, and vector-bundle `Ext`–cohomology**: global `Ext` groups (`Scheme.Modules.globalExt`) with additive and `k`-linear shifted-`Hom` equivalences, bounded-below derived internal Hom (`Scheme.Modules.derivedIhomPlus`) and hyper-`ℰxt` / sheaf-`ℰxt` functors (`hyperSheafExt`, `sheafExt`), vector-bundle `ihom` exactness and higher `ℰxt` vanishing, and the all-degree vector-bundle `Ext`–cohomology equivalences `Ext^q_{𝒪_X}(E, G) ≃+ H^q(X, E^∨ ⊗ G)` and `Ext^q_{𝒪_X}(E, G) ≃ₗ[k] H^q(X, E^∨ ⊗ G)`.
2. **Exact `D⁺` functors, vector-bundle `Perf` tensoring, flat `D_sg` pullback, derived projection formula, and flat base change for `Ext`**: exact functoriality `Functor.mapDerivedCategoryPlus` on `D⁺`, vector-bundle tensor stability of `Perf(X)` and `Dᵇ_coh(X)`, flat derived pullback on `Dᵇ_coh` and descent to Orlov's singularity category `D_sg`, the unconditional derived projection formula `Rf_*(-) ⊗ E ≅ Rf_*(f^* E ⊗ -)` on `D⁺`, and flat base change for vector-bundle `Ext` modules.
3. **Closed-immersion Grothendieck–Verdier duality `Ri_* ⊣ i^!` on `D⁺`**: bounded-below upper-shriek `i.closedUpperShriekPlus : D⁺(𝒪_P) ⥤ D⁺(𝒪_X)` along any closed immersion `i : X ⟶ P` and the genuine derived adjunction `i.closedDerivedPushforwardShriekAdj : (pushforward i).mapDerivedCategoryPlus ⊣ i.closedUpperShriekPlus` via `Adjunction.derived`.
4. **Canonical Serre autoequivalence and smooth projective `Ext` Grothendieck–Serre duality**: canonical-twist-and-shift autoequivalences `(-) ⊗ L ⟦d⟧` on `D(𝒪_X)`, `Dᵇ_coh(X)`, and `Perf(X)`, full all-pair vector-bundle `Ext` Grothendieck–Serre duality `Ext^q(E, F) ≃ₗ[k] Module.Dual k (Ext^{d - q}(F, E ⊗ ω_{X/k}))` (`q ≤ d`) with vanishing above `d` under standard Lean axioms, Calabi–Yau `d`-duality, `Spec k` Serre-functor witness, and non-proper sharpness witness on `𝔸¹_ℚ`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.globalExt`, `AlgebraicGeometry.Scheme.Modules.derivedIhomPlus`, `AlgebraicGeometry.Scheme.Modules.hyperSheafExt`, `AlgebraicGeometry.Scheme.Modules.sheafExt`, `AlgebraicGeometry.Scheme.Modules.isZero_sheafExt_succ_of_finiteLocallyFree`, `AlgebraicGeometry.Scheme.Modules.extVectorBundleCohomologyAddEquiv`, `AlgebraicGeometry.Scheme.Modules.extVectorBundleCohomologyLinearEquiv`.
- `CategoryTheory.Functor.mapDerivedCategoryPlus`, `AlgebraicGeometry.Scheme.Modules.derivedPerfect_mapDerivedCategory_tensorLeft`, `AlgebraicGeometry.Scheme.Hom.boundedCohFlatPullback`, `AlgebraicGeometry.Scheme.Hom.orlovSingularityFlatPullback`, `AlgebraicGeometry.Scheme.Hom.derivedProjectionFormulaPlusIso`, `AlgebraicGeometry.flatBaseChangeExtLinearEquiv`.
- `AlgebraicGeometry.Scheme.Hom.closedUpperShriekPlus`, `AlgebraicGeometry.Scheme.Hom.closedDerivedPushforwardShriekAdj`.
- `AlgebraicGeometry.Scheme.canonicalSerreEquivalence`, `AlgebraicGeometry.Scheme.boundedCohSerreEquivalence`, `AlgebraicGeometry.Scheme.perfSerreEquivalence`, `AlgebraicGeometry.serre_duality_ext_smooth_projective`, `AlgebraicGeometry.serre_duality_ext_finrank_eq`, `AlgebraicGeometry.serre_duality_ext_calabiYau`, `AlgebraicGeometry.specFieldBoundedDerivedFGSerreFunctor`, `AlgebraicGeometry.affineLine_rat_ext_serre_duality_sharpness_witness`.

**Sources**: [Conrad 2000](https://doi.org/10.1007/b75857), *Grothendieck Duality and Base Change*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kleiman 1980](https://openalex.org/W205551966), *Relative duality for quasi-coherent sheaves*; [Spaltenstein 1988](https://openalex.org/W1583674858), *Resolutions of unbounded complexes*


### Thin-Slice Deformed Semistability, Harder–Narasimhan Filtrations, and Window Independence

`PaperLib.AlgebraicGeometry.DerivedFourierMukai.ThinSliceFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedFourierMukai/ThinSliceFiltration.lean) · 12 public theorems · 8 definitions · 1,229 lines

Given a Bridgeland stability condition `σ₀ : BridgelandStabilitySpace D cl` on an essentially small triangulated category `D` over a finite-dimensional real normed vector space `V` with discrete charge lattice `Γ`, together with a deformed continuous linear functional `W : V →L[ℝ] ℂ` within `thinDeformRadius σ₀ ε` of `σ₀.linearCharge`, this module develops thin-slice Harder–Narasimhan filtration theory along intervals `(a, b]` of width `0 < b - a ≤ 7 / 8` (Bridgeland, Lemmas 7.3–7.5):

1. Deformed semistability `IsThinDeformedSemistable`, thin slice object properties `thinDeformedSlice` and `deformedSliceObjProp`, isomorphism closure, zero-object membership, and shift equivariance `deformedSliceObjProp_shift`.
2. Comparison bounds `botPhase_topPhase_of_isThinDeformedSemistable` and interval containment `mem_sliceIoc_of_isThinDeformedSemistable` bounding the `σ₀`-extremal phases of any nonzero `(W, a, b)`-semistable object within `ε` of its lifted `W`-phase.
3. Phase-cut subobject and quotient stability lemmas `heart_subobject_mem_sliceIoc` and `heart_quotient_mem_sliceIoi` inside `(P.tStructure a).heart.FullSubcategory`.
4. Existence of Harder–Narasimhan triangle towers `exists_thin_harderNarasimhan` for `thinDeformedSlice σ₀ W a b` on every `X ∈ σ₀.slicing.sliceIoc a b` via finite lattice maximization and discrete real-part descent.
5. Window independence `thinDeformedSlice_iff_deformedSliceObjProp` identifying `(W, a, b)` semistable objects of phase `φ` with canonical `(W, φ - 1 / 4, φ + 1 / 4)`-semistable objects whenever `[φ - 1 / 4, φ + 1 / 4] ⊆ [a, b]` and `b - a ≤ 7 / 8`.

**Main declarations**

- `CategoryTheory.Triangulated.IsThinDeformedSemistable`, `CategoryTheory.Triangulated.thinDeformedSlice`, `CategoryTheory.Triangulated.deformedSliceObjProp`, `CategoryTheory.Triangulated.deformedSliceObjProp_shift`.
- `CategoryTheory.Triangulated.botPhase_topPhase_of_isThinDeformedSemistable`, `CategoryTheory.Triangulated.mem_sliceIoc_of_isThinDeformedSemistable`.
- `CategoryTheory.Triangulated.heart_subobject_mem_sliceIoc`, `CategoryTheory.Triangulated.heart_quotient_mem_sliceIoi`.
- `CategoryTheory.Triangulated.exists_thin_harderNarasimhan`, `CategoryTheory.Triangulated.thinDeformedSlice_iff_deformedSliceObjProp`.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Bayer 2019](https://doi.org/10.1007/s00208-019-01900-w), *A short proof of the deformation property of Bridgeland stability conditions*


### Thin-Slice Phase Lifting, Deformed Support Bounds, and Active Lattice Finiteness

`PaperLib.AlgebraicGeometry.DerivedFourierMukai.ThinSliceSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DerivedFourierMukai/ThinSliceSupport.lean) · 17 public theorems · 4 definitions · 800 lines

Flags: 2 formalization caveats

For an essentially small triangulated category `D` equipped with an additive class map `cl : TauCeti.TriangulatedK0 D →+ V` into a real normed space `V` and a reference Bridgeland stability condition `σ₀ : BridgelandStabilitySpace D cl`, this module develops the analytic and homological foundation for deforming central charges on thin phase slices `σ₀.slicing.sliceIoc a b` of width `0 < b - a ≤ 7 / 8`. Rotating the midpoint `(a + b) / 2` to the positive real axis via `thinCenterRot a b` maps reference and deformed central charges into the open right half-plane, yielding uniform norm-support bounds, polar reconstruction for `thinLiftedPhase`, extremal Harder–Narasimhan phase enclosure, overlap gluing independence, the triangulated see-saw equivalences, and bounded-norm finiteness of discrete additive subgroups in finite dimension.

**Main declarations**

- `CategoryTheory.Triangulated.thinCenterRot`, `CategoryTheory.Triangulated.thinLiftedPhase`, `CategoryTheory.Triangulated.thinSupportConst`, `CategoryTheory.Triangulated.thinDeformRadius`: centering rotation, lifted phase on a thin slice, chosen norm-support constant, and admissible operator-norm deformation radius.
- `CategoryTheory.Triangulated.thinSupportConst_pos`, `CategoryTheory.Triangulated.thinDeformRadius_pos`, `CategoryTheory.Triangulated.thinLiftedPhase_congr_iso`, `CategoryTheory.Triangulated.thinLiftedPhase_shift`: strict positivity of support and deformation constants, isomorphism invariance, and shift equivariance of `thinLiftedPhase`.
- `CategoryTheory.Triangulated.re_thinCenterRot_centralCharge_pos_and_norm_le`, `CategoryTheory.Triangulated.re_thinCenterRot_deformed_pos_and_norm_le`, `CategoryTheory.Triangulated.exists_pos_deformed_charge_eq`: open right half-plane positivity, deformed norm-support inequality, and polar charge decomposition along `thinLiftedPhase`.
- `CategoryTheory.Triangulated.thinLiftedPhase_mem_Ioo_botPhase_topPhase`, `CategoryTheory.Triangulated.thinLiftedPhase_eq_of_overlap`, `CategoryTheory.Triangulated.thinLiftedPhase_seesaw_of_distTriang`, `CategoryTheory.Triangulated.finite_thinActiveLattice`: `ε`-enclosure between `botPhase` and `topPhase`, slice-overlap independence, right half-plane see-saw equivalences on distinguished triangles, and bounded-norm finiteness of discrete lattices.

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Bayer 2019](https://doi.org/10.1007/s00208-019-01900-w), *A short proof of the deformation property of Bridgeland stability conditions*


