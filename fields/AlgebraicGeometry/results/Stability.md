# Stability

Area `PaperLib.AlgebraicGeometry.Stability` of DeepMind's PaperLib: 11 modules, 585 public theorems, 157 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianSlope` | 56 | Rudakov Abelian Slope Stability, Schur's Lemma, and Bridgeland Pre-Stability Conditions |
| `BogomolovDiscriminant` | 58 | Polarized Surface Harder–Narasimhan Polygons and Bogomolov Discriminant Expansions |
| `BridgelandStability/GradedVectorSpace` | 14 | Bridgeland Stability on `Bool`-Graded Finite-Dimensional Vector Spaces |
| `BridgelandStability/HeartEquivalence` | 18 | Bridgeland's Heart–Slicing Correspondence and Bounded Derived Reconstruction |
| `CentralCharge` | 77 | Semi-Closed Upper Half-Plane, Bridgeland Phases, Slicings, and Induced t-Structures |
| `CurveVectorBundle` | 55 | Mumford Slope Stability of Vector Bundles on Curves |
| `GiesekerPolynomial` | 45 | Asymptotic Polynomial Dominance and the Slope–Gieseker Stability Hierarchy |
| `HarderNarasimhan` | 30 | Modular Harder–Narasimhan Filtrations, Shatz Polygons, and Jordan–Hölder S-Equivalence |
| `HilbertMumford` | 66 | Invariant Semistable Loci, Weight Polytopes, and the Hilbert–Mumford Numerical Criterion |
| `QuiverKing` | 96 | King's $\theta$-Stability of Quiver Representations, Cocharacter Equivalence, and Wall-Crossing |
| `SlopeLattice` | 70 | Slope Valuations, See-Saw Laws, and Diamond Inequalities on Modular Lattices |

### Rudakov Abelian Slope Stability, Schur's Lemma, and Bridgeland Pre-Stability Conditions

`PaperLib.AlgebraicGeometry.Stability.AbelianSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/AbelianSlope.lean) · 56 public theorems · 20 definitions · 1,041 lines

Additive rank-degree pairs `(rk, deg)` over linearly ordered commutative rings, stability functions `Z : TauCeti.AbelianK0 C →+ ℂ` mapping nonzero objects into `Complex.MemSemiClosedUpperHalfPlane`, and Bridgeland pre-stability conditions `(Z, P)` on pretriangulated and triangulated categories.

**Main declarations**

- `CategoryTheory.IsAdditiveRankDegree`, `CategoryTheory.IsRudakovSemistable`, `CategoryTheory.IsRudakovStable`, `CategoryTheory.AbelianStabilityFunction`, `CategoryTheory.IsZSemistable`, `CategoryTheory.IsZStable`, `CategoryTheory.AbelianStabilityFunction.ofRankDegree`.
- `CategoryTheory.isRudakovSemistable_iff_epi`, `CategoryTheory.isRudakovStable_iff_epi`, `CategoryTheory.IsRudakovSemistable.hom_eq_zero`, `CategoryTheory.IsRudakovStable.isIso_of_ne_zero`, `CategoryTheory.IsRudakovStable.endDivisionRing`, `CategoryTheory.IsRudakovStable.endAlgEquiv`.
- `CategoryTheory.Triangulated.BridgelandPreStability`, `CategoryTheory.Triangulated.BridgelandPreStability.HasSupportProperty`, `CategoryTheory.Triangulated.BridgelandPreStability.slice_iff_of_sliceIoc`, `CategoryTheory.Triangulated.BridgelandPreStability.shiftScale`.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Huybrechts & Lehn 1997](https://doi.org/10.1007/978-3-663-11624-0), *The Geometry of Moduli Spaces of Sheaves*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Rudakov 1997](https://doi.org/10.1006/jabr.1997.7093), *Stability for an Abelian Category*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Bridgeland 2008](https://doi.org/10.1215/s0012-7094-08-14122-5), *Stability conditions on K3 surfaces*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*


### Polarized Surface Harder–Narasimhan Polygons and Bogomolov Discriminant Expansions

`PaperLib.AlgebraicGeometry.Stability.BogomolovDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/BogomolovDiscriminant.lean) · 58 public theorems · 11 definitions · 1,427 lines

Flags: 2 formalization caveats

This module develops the foundational stability and discriminant calculus for torsion-free sheaves and numerical bundle packages on a smooth projective surface polarized by a nef-big class `H` (`H^2 > 0`) satisfying the algebraic Hodge index condition `B.HasHodgeIndexAt H`, following Huybrechts–Lehn and Langer.

**Main Definitions**

- `AlgebraicGeometry.LangerFrobeniusStability.surfacePolarizedDegree`: the `H`-polarized degree `B H c₁` of a Néron–Severi class `c₁`.
- `AlgebraicGeometry.LangerFrobeniusStability.surfacePolarizedSlope`: the polarized slope `μ_H(r, c₁) = (B H c₁ : ℚ) / r`.
- `AlgebraicGeometry.LangerFrobeniusStability.hnStepRank`, `hnStepSlope`, `hnMaxSlope`, `hnMinSlope`: rank, slope, maximal slope, and minimal slope invariants of a Harder–Narasimhan filtration on a modular rank/degree lattice.
- `AlgebraicGeometry.LangerFrobeniusStability.hnPolygon`: the piecewise-linear Harder–Narasimhan polygon defined as the lower envelope of supporting affine lines through the filtration steps.
- `AlgebraicGeometry.LangerFrobeniusStability.surfaceBogomolovDisc`: the Bogomolov discriminant `Δ_B(r, c₁, c₂) = 2 r c₂ - (r - 1) B c₁ c₁`.
- `AlgebraicGeometry.LangerFrobeniusStability.twistedSurfaceSecondChern` and `whitneySecondChern`: numerical Chern-class formulas for line-bundle twists and finite filtrations.

**Main Results**

- `slopeFunction_seesaw_exactSequence`: convex-combination and trichotomy seesaw identities for polarized slopes across short exact sequences.
- `harderNarasimhanFiltration_existsUnique`: existence and uniqueness of the Harder–Narasimhan filtration on a modular rank lattice with bounded polarized degree.
- `isHarderNarasimhanFiltration_map_orderIso`, `hn_hom_vanishing_of_minSlope_gt_maxSlope`, and `hn_filtration_compatibility`: transport, Hom-vanishing, and filtration functoriality.
- `hnPolygon_concaveOn`, `hnPolygon_at_vertex`, `hnPolygon_linear_on_segment`, and `deg_le_hnPolygon`: concavity, exact vertex interpolation, and upper-envelope dominance of the Harder–Narasimhan polygon.
- `bogomolovDiscriminant_twistInvariant_hn`: line-bundle twist invariance of the Bogomolov discriminant together with the exact Hodge-index orthogonal expansion relating `Δ(E) / r` to `∑ Δ(gr_i) / r_i` and the pairwise slope differences `μ_i - μ_j`, plus the Hodge-index and Bhatia–Davis lower bounds.
- Concrete non-degenerate witnesses on the hyperbolic lattice `ℤ × ℤ` equipped with `LinearMap.BilinForm.polarizedRankTwoForm 1`.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Huybrechts & Lehn 1997](https://doi.org/10.1007/978-3-663-11624-0), *The Geometry of Moduli Spaces of Sheaves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bogomolov 1979](https://doi.org/10.1070/im1979v013n03abeh002076), *Holomorphic tensors and vector bundles on projective varieties*; [Langer 2004](https://doi.org/10.4007/annals.2004.159.251), *Semistable sheaves in positive characteristic*; [Gieseker 1977](https://doi.org/10.2307/1971157), *On the Moduli of Vector Bundles on an Algebraic Surface*


### Bridgeland Stability on `Bool`-Graded Finite-Dimensional Vector Spaces

`PaperLib.AlgebraicGeometry.Stability.BridgelandStability.GradedVectorSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/BridgelandStability/GradedVectorSpace.lean) · 14 public theorems · 8 definitions · 721 lines

Constructs a family of abelian stability functions `boolGradedStabilityFunction` on the abelian category `GradedObject Bool (FGModuleCat.{u} k)` of `Bool`-graded finite-dimensional vector spaces over any field `k`, parameterized by arbitrary complex numbers `z₀, z₁` in Bridgeland's semi-closed upper half-plane `ℍ`. Classifies semistable and stable objects across all phase orderings, proves the Harder–Narasimhan property unconditionally, and lifts the family via Bridgeland's bounded derived reconstruction to Bridgeland pre-stability conditions `boolGradedBoundedPreStability` on `DerivedCategory.Bounded (GradedObject Bool (FGModuleCat.{u} k))` (all proved under standard Lean axioms).

**Main definitions**

- `PaperLib.CategoryTheory.boolGradedStabilityFunction`: abelian stability function on `GradedObject Bool (FGModuleCat.{u} k)` with central charge `[V] ↦ (dim V_false) * z₀ + (dim V_true) * z₁`.
- `PaperLib.CategoryTheory.Triangulated.boolGradedBoundedPreStability`: reconstructed Bridgeland pre-stability condition on `DerivedCategory.Bounded (GradedObject Bool (FGModuleCat.{u} k))`.

**Main results**

- `PaperLib.CategoryTheory.boolGradedStabilityFunction_charge_of`, `PaperLib.CategoryTheory.boolGradedStabilityFunction_phase_of_true_zero`, `PaperLib.CategoryTheory.boolGradedStabilityFunction_phase_of_false_zero`: central charge evaluation and pure-degree Bridgeland phase formulas.
- `PaperLib.CategoryTheory.isZSemistable_boolGraded_of_false_zero`, `PaperLib.CategoryTheory.isZSemistable_boolGraded_of_true_zero`, `PaperLib.CategoryTheory.isZSemistable_boolGraded_of_phase_eq`, `PaperLib.CategoryTheory.not_isZSemistable_boolGraded_of_pos_pos`: complete classification of `Z`-semistable objects.
- `PaperLib.CategoryTheory.isZStable_boolGraded_of_dim_one_true`, `PaperLib.CategoryTheory.isZStable_boolGraded_of_dim_one_false`, `PaperLib.CategoryTheory.not_isZStable_boolGraded_of_false_zero_finrank_gt_one`, `PaperLib.CategoryTheory.not_isZStable_boolGraded_of_true_zero_finrank_gt_one`: stability criterion for pure-degree objects.
- `PaperLib.CategoryTheory.hasHarderNarasimhan_boolGradedStabilityFunction`: unconditional Harder–Narasimhan property for all `z₀, z₁ ∈ ℍ`.
- `PaperLib.CategoryTheory.Triangulated.boolGradedBoundedPreStability_slicing_tStructure_zero`, `PaperLib.CategoryTheory.Triangulated.boolGradedBoundedPreStability_slice_single`: standard bounded `t`-structure recovery and degree-`0` slice embedding.

**Literature-linked results**

- *theorem, close match* — Classification of semistable and stable Bool-graded finite-dimensional vector spaces, unconditional Harder-Narasimhan property across all phase orderings, standard heart recovery, and degree-0 slice embedding. (14 declarations; Macrì & Schmidt 2017)

**Sources**: [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Macrì & Schmidt 2017](https://doi.org/10.1007/978-3-319-59486-6_5), *Lectures on Bridgeland Stability*


### Bridgeland's Heart–Slicing Correspondence and Bounded Derived Reconstruction

`PaperLib.AlgebraicGeometry.Stability.BridgelandStability.HeartEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/BridgelandStability/HeartEquivalence.lean) · 18 public theorems · 11 definitions · 834 lines

Equivalence between Bridgeland pre-stability conditions `σ = (Z, P)` on essentially small triangulated categories and pairs `(t, Z₀)` consisting of a bounded `t`-structure `t` and an abelian stability function `Z₀` on `t.heart` satisfying the Harder–Narasimhan property, together with equivalence transport of abelian stability functions and reconstruction of Bridgeland pre-stability conditions on `DerivedCategory.Bounded A` via the canonical heart equivalence (all proved under standard Lean axioms).

**Main definitions**

- `PaperLib.CategoryTheory.Triangulated.BridgelandPreStability`: `heartStabilityFunction`, `ofHeartStability`, `ofAbelianStability`.
- `PaperLib.CategoryTheory.Triangulated.TStructure`: `heartStabilitySlice`, `slicingOfHeartStability`.
- `PaperLib.CategoryTheory.AbelianStabilityFunction`: `ofEquiv`.
- `PaperLib.CategoryTheory.Triangulated`: `boundedDerivedHeartEquiv`.

**Main results**

- `PaperLib.CategoryTheory.Triangulated.BridgelandPreStability`: `heartStabilityFunction_charge_of`, `slice_iff_isZSemistable_of_mem_heart`, `hasHarderNarasimhan_heartStabilityFunction`, `ofHeartStability_charge_apply`, `ofHeartStability_slicing`, `ofHeartStability_slicing_tStructure_zero`, `ofHeartStability_heartStabilityFunction`, `ofHeartStability_heartStabilityFunction_eq`, `ofAbelianStability_slicing_tStructure_zero`, `ofAbelianStability_slice_single`.
- `PaperLib.CategoryTheory.Triangulated.TStructure`: `heartStabilitySlice_def`, `heartStabilitySlice_of_mem_heart`, `instIsClosedUnderIsomorphismsHeartStabilitySlice`, `instContainsZeroHeartStabilitySlice`, `slicingOfHeartStability_slice`, `slicingOfHeartStability_tStructure_zero`.
- `PaperLib.CategoryTheory.AbelianStabilityFunction`: `ofEquiv_charge_of`, `isZSemistable_ofEquiv_iff`, `hasHarderNarasimhan_ofEquiv`.
- `PaperLib.CategoryTheory.Triangulated`: `boundedDerivedHeartEquiv_functor_obj_obj`.

**Literature-linked results**

- *theorem, close match* — Round-trip heart-slicing bijection proving equivalence between Bridgeland pre-stability conditions and bounded t-structures with Harder-Narasimhan stability functions, equivalence transport of semistability and Harder-Narasimhan chains, and lifting abelian stability functions to D^b(A). (17 declarations; Bridgeland 2007)

**Sources**: [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Macrì & Schmidt 2017](https://doi.org/10.1007/978-3-319-59486-6_5), *Lectures on Bridgeland Stability*


### Semi-Closed Upper Half-Plane, Bridgeland Phases, Slicings, and Induced t-Structures

`PaperLib.AlgebraicGeometry.Stability.CentralCharge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/CentralCharge.lean) · 77 public theorems · 26 definitions · 1,051 lines

Bridgeland's theory of stability conditions on triangulated categories replaces rational slopes by real phases in `ℍ = {z ∈ ℂ | 0 < z.im ∨ (z.im = 0 ∧ z.re < 0)}` and replaces abelian filtrations by slicings `P : Slicing C` whose unit intervals `P.sliceIoc φ₀ (φ₀ + 1)` recover hearts of bounded `t`-structures.

**Main declarations**

- `Complex.MemSemiClosedUpperHalfPlane`, `Complex.bridgelandPhase`, `Complex.mumfordCharge`: semi-closed upper half-plane `ℍ ⊆ ℂ`, normalized phase `arg(z) / π`, Mumford charge `-d + i r`, polar reconstruction, cross-product phase ordering, and phase see-saw equivalences.
- `CategoryTheory.Triangulated.HarderNarasimhanTower`, `CategoryTheory.Triangulated.Slicing`: Harder–Narasimhan towers, slicings, interval properties (`Slicing.sliceIoi`, `Slicing.sliceIic`, `Slicing.sliceIoc`), Hom-orthogonality, extremal phases (`Slicing.topPhase`, `Slicing.botPhase`), extended metric `Slicing.edist`, and phase translation `Slicing.translate`.
- `CategoryTheory.Triangulated.Slicing.tStructure`, `CategoryTheory.Triangulated.TStructure.slicingOfBounded`, `CategoryTheory.Triangulated.TStructure.boundedSlicing`: `t`-structure induced by a slicing and integral slicing induced by a bounded `t`-structure, witnessed on `DerivedCategory.Bounded AddCommGrpCat.{0}`.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Huybrechts & Lehn 1997](https://doi.org/10.1007/978-3-663-11624-0), *The Geometry of Moduli Spaces of Sheaves*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Bridgeland 2007](https://doi.org/10.4007/annals.2007.166.317), *Stability conditions on triangulated categories*; [Bridgeland 2008](https://doi.org/10.1215/s0012-7094-08-14122-5), *Stability conditions on K3 surfaces*; [Rudakov 1997](https://doi.org/10.1006/jabr.1997.7093), *Stability for an Abelian Category*


### Mumford Slope Stability of Vector Bundles on Curves

`PaperLib.AlgebraicGeometry.Stability.CurveVectorBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/CurveVectorBundle.lean) · 55 public theorems · 16 definitions · 945 lines

Flags: 1 formalization caveat

Mumford's slope stability for finite locally free sheaves of constant rank (`FixedRank X r`) on schemes and proper integral curves over a field `k`: slope determinants (`mumfordSlopeDet`), rational slopes (`mumfordSlope`), semistability (`IsMumfordSemistable`), and stability (`IsMumfordStable`); stalk rank monotonicity (`mono_rank_le`), slope calculus under field base change, twists, and short exact sequences; degree rigidity of invertible sheaf morphisms and rank-1 stability; degree monotonicity along equal-rank modifications, twisting invariance, coprime coincidence, rank-two biproduct criteria, and `ℙ¹_ℚ` witnesses.

**Main declarations**

- `FixedRank.mumfordSlopeDet`, `FixedRank.mumfordSlope`, `FixedRank.IsMumfordSemistable`, `FixedRank.IsMumfordStable`, `FixedRank.mono_rank_le`, `FixedRank.mumfordSlope_shortExact_seesaw`.
- `InvertibleSheaf.eulerDegree_le_of_hom_ne_zero`, `InvertibleSheaf.eulerDegree_eq_iff_isIso_of_hom_ne_zero`, `InvertibleSheaf.eulerDegree_eq_iff_mk_eq_mk_of_hom_ne_zero`, `FixedRank.isMumfordStable_one`.
- `FixedRank.vectorBundleDegree_le_of_mono_of_isCurveOver`, `FixedRank.isMumfordSemistable_twist_iff`, `FixedRank.isMumfordStable_twist_iff`, `FixedRank.isMumfordSemistable_iff_isMumfordStable_of_coprime`, `FixedRank.biprodLine`, `FixedRank.not_isMumfordStable_biprodLine`, `FixedRank.isMumfordSemistable_biprodLine_iff`, `projectiveLine.exists_mumfordStability_witnesses`.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Gunning 1968](https://doi.org/10.1515/9780691218212), *Lectures on Vector Bundles over Riemann Surfaces*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Narasimhan & Seshadri 1965](https://doi.org/10.2307/1970710), *Stable and Unitary Vector Bundles on a Compact Riemann Surface*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*


### Asymptotic Polynomial Dominance and the Slope–Gieseker Stability Hierarchy

`PaperLib.AlgebraicGeometry.Stability.GiesekerPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/GiesekerPolynomial.lean) · 45 public theorems · 7 definitions · 811 lines

This module defines the asymptotic dominance order (`Polynomial.AsympLE`, `Polynomial.AsympLT`) on univariate polynomials `K[X]`, defines Gieseker polynomial semistability and stability (`Order.IsGiesekerSemistable`, `Order.IsGiesekerStable`) on bounded orders and lattices equipped with Hilbert-type polynomial assignments `P : L → K[X]`, and establishes the Huybrechts–Lehn implication hierarchy relating slope stability and Gieseker stability together with sharp degree-one coincidence and higher-degree diamond-lattice separation witnesses.

**Main declarations**

- `Polynomial.AsympLE`, `Polynomial.AsympLT`, `Polynomial.asympLinearOrder`: asymptotic dominance relations and linear order structure on `K[X]`.
- `Order.IsGiesekerSemistable`, `Order.IsGiesekerStable`: Gieseker polynomial semistability and stability predicates on bounded orders at leading degree `d`.
- `Order.IsLatticeStable.isGiesekerStable`, `Order.IsGiesekerStable.isGiesekerSemistable`, `Order.IsGiesekerSemistable.isLatticeSemistable`, `Order.slope_gieseker_hierarchy`: the three-step implication chain from slope stability to Gieseker stability, Gieseker semistability, and slope semistability.
- `Order.isGiesekerStable_one_iff_isLatticeStable`, `Order.isGiesekerSemistable_one_iff_isLatticeSemistable`: exact equivalence of Gieseker and slope stability (and semistability) at polynomial degree `d = 1`.
- `Order.exists_finset_fin_two_isGiesekerStable_not_isLatticeStable`, `Order.exists_finset_fin_two_isLatticeSemistable_not_isGiesekerSemistable`, `Order.exists_finset_fin_two_gieseker_witnesses`: explicit rank-`2` diamond-lattice strict separation witnesses on `Finset (Fin 2)` for every polynomial degree `d ≥ 2`.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Huybrechts & Lehn 1997](https://doi.org/10.1007/978-3-663-11624-0), *The Geometry of Moduli Spaces of Sheaves*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Gieseker 1977](https://doi.org/10.2307/1971157), *On the Moduli of Vector Bundles on an Algebraic Surface*; [Rudakov 1997](https://doi.org/10.1006/jabr.1997.7093), *Stability for an Abelian Category*


### Modular Harder–Narasimhan Filtrations, Shatz Polygons, and Jordan–Hölder S-Equivalence

`PaperLib.AlgebraicGeometry.Stability.HarderNarasimhan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/HarderNarasimhan.lean) · 30 public theorems · 6 definitions · 990 lines

This module establishes the existence and uniqueness of maximal destabilizing elements (`Order.IsMaximalDestabilizing`) and Harder–Narasimhan filtrations (`Order.IsHarderNarasimhanFiltration`) on bounded modular lattices equipped with a modular rank and a concave degree, proves Shatz's concave polygon supporting-line inequality and vertex uniqueness, and constructs Jordan–Hölder filtrations and S-equivalence (`CompositionSeries.Equivalent`) on the equal-slope modular sublattice `Order.sameSlopeSublattice`.

**Main declarations**

- `Order.IsMaximalDestabilizing`, `Order.IsHarderNarasimhanFiltration`: maximal destabilizing elements and Harder–Narasimhan filtrations, with uniqueness and existence (`Finite L`, `G = ℤ`).
- `Order.IsHarderNarasimhanFiltration.relSlopeDet_le_zero`, `Order.IsHarderNarasimhanFiltration.deg_eq_iff_eq_of_rk_eq`: Shatz polygon and vertex uniqueness.
- `Order.sameSlopeSet`, `Order.sameSlopeSublattice`, `Order.covBy_sameSlopeSublattice_iff`, `Order.compositionSeries_sameSlopeSublattice_equivalent`: Jordan–Hölder S-equivalence.
- `Order.exists_submodule_rat_fin_two_harderNarasimhan_witnesses`: `[Nontrivial]` witnesses.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Huybrechts & Lehn 1997](https://doi.org/10.1007/978-3-663-11624-0), *The Geometry of Moduli Spaces of Sheaves*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*; [Rudakov 1997](https://doi.org/10.1006/jabr.1997.7093), *Stability for an Abelian Category*; [Reineke 2003](https://doi.org/10.1007/s00222-002-0273-4), *The Harder-Narasimhan system in quantum groups and cohomology of quiver moduli*


### Invariant Semistable Loci, Weight Polytopes, and the Hilbert–Mumford Numerical Criterion

`PaperLib.AlgebraicGeometry.Stability.HilbertMumford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/HilbertMumford.lean) · 66 public theorems · 17 definitions · 987 lines

In Mumford's Geometric Invariant Theory (GIT), the semistable locus of a polarized projective scheme acted upon linearly by a group $G$ is covered by affine nonvanishing loci of positive-degree homogeneous invariants, while for torus and reductive group actions membership in the semistable or stable locus is governed numerically by cocharacters and weight polytopes.

**Main declarations**

- `AlgebraicGeometry.IsGradedMulSemiringAction`, `AlgebraicGeometry.posHomogeneousInvariants`, `AlgebraicGeometry.gitNullconeIdeal`, `AlgebraicGeometry.gitSemistableOpens`.
- `AlgebraicGeometry.projectiveSpectrumActionHomeomorph`, `AlgebraicGeometry.projActionIso`, `AlgebraicGeometry.affineInvariantQuotient_projection_base_eq_iff`.
- `AlgebraicGeometry.hilbertMumfordWeightBot`, `AlgebraicGeometry.hilbertMumfordWeight`, `AlgebraicGeometry.IsHilbertMumfordSemistable`, `AlgebraicGeometry.IsHilbertMumfordStable`.
- `AlgebraicGeometry.isHilbertMumfordSemistable_iff_zero_mem_convexHull`, `AlgebraicGeometry.isHilbertMumfordStable_iff_zero_mem_interior_convexHull`.
- `AlgebraicGeometry.torusSemiInvariant_tfae`, `AlgebraicGeometry.binaryFormWeight`, `AlgebraicGeometry.isHilbertMumfordSemistable_binaryForm_iff`, `AlgebraicGeometry.isHilbertMumfordStable_binaryForm_iff`.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [King 1994](https://doi.org/10.1093/qmath/45.4.515), *Moduli of representations of finite dimensional algebras*


### King's $\theta$-Stability of Quiver Representations, Cocharacter Equivalence, and Wall-Crossing

`PaperLib.AlgebraicGeometry.Stability.QuiverKing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/QuiverKing.lean) · 96 public theorems · 20 definitions · 1,099 lines

This module develops King's $\theta$-stability for finite-dimensional quiver representations over a field $k$, uniting the modular-lattice Harder–Narasimhan and Jordan–Hölder theory of `PaperLib.AlgebraicGeometry.Stability.HarderNarasimhan` with integer cocharacter filtrations and wall-crossing chambers on `TauCeti.Quiver.Kronecker A`.

**Main declarations**

- `TauCeti.QuiverSubrep.instCompleteLattice`, `TauCeti.QuiverSubrep.instIsModularLattice`, `TauCeti.QuiverSubrep.map`, `TauCeti.QuiverSubrep.mapIso`, `TauCeti.QuiverSubrep.totalDim`.
- `TauCeti.kingPairing`, `TauCeti.IsKingSemistable`, `TauCeti.IsKingStable`, `TauCeti.normalizedKingWeight`, `TauCeti.QuiverCocharacterFiltration`, `TauCeti.QuiverCocharacterFiltration.cocharacterWeight`, `TauCeti.isKingSemistable_iff_cocharacterWeight_nonneg`, `TauCeti.isKingStable_iff_cocharacterWeight_pos`.
- `TauCeti.existsUnique_quiverHarderNarasimhanFiltration`, `TauCeti.quiverHarderNarasimhanFiltration`, `TauCeti.IsKingSemistable.exists_jordanHolder_compositionSeries`, `TauCeti.IsKingSemistable.exists_jordanHolder_ltSeries`, `TauCeti.quiver_compositionSeries_equivalent`.
- `TauCeti.kroneckerOneOneRep`, `TauCeti.kroneckerSinkSubrep`, `TauCeti.kroneckerPosWeight`, `TauCeti.kroneckerZeroWeight`, `TauCeti.kroneckerNegWeight`, `TauCeti.isKingSemistable_kroneckerPosWeight_iff_isKingStable`, `TauCeti.isKingStable_kroneckerPosWeight_kroneckerLineRep`, `TauCeti.isHarderNarasimhanFiltration_kroneckerNegWeight_iff`.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [King 1994](https://doi.org/10.1093/qmath/45.4.515), *Moduli of representations of finite dimensional algebras*; [Reineke 2003](https://doi.org/10.1007/s00222-002-0273-4), *The Harder-Narasimhan system in quantum groups and cohomology of quiver moduli*; [Rudakov 1997](https://doi.org/10.1006/jabr.1997.7093), *Stability for an Abelian Category*


### Slope Valuations, See-Saw Laws, and Diamond Inequalities on Modular Lattices

`PaperLib.AlgebraicGeometry.Stability.SlopeLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stability/SlopeLattice.lean) · 70 public theorems · 15 definitions · 889 lines

Flags: 1 formalization caveat

This module develops slope valuations and slope semistability on bounded lattices equipped with a natural-valued modular rank valuation `Order.IsModularRank` and a concave (supermodular) or modular degree valuation (`Order.IsConcaveDegree`, `Order.IsModularDegree`) valued in a linearly ordered commutative ring. Using cross-multiplied slope determinants (`Order.slopeDet`, `Order.relSlopeDet`) alongside rational field slopes (`Order.latticeSlope`, `Order.relLatticeSlope`), we establish Birkhoff's modularity criterion, closed-interval restrictions, see-saw identities and equivalences, equal-slope transitivity of interval semistability, and the modular diamond slope inequality.

**Main declarations**

- `Order.IsModularRank`, `Order.IsConcaveDegree`, `Order.IsModularDegree`: modular rank, concave degree, and modular degree valuations on bounded lattices, with closed-interval restrictions and the subspace dimension instance `Submodule.instIsModularRankFinrank`.
- `Order.slopeDet`, `Order.relSlopeDet`, `Order.latticeSlope`, `Order.relLatticeSlope`: global and relative cross-multiplied slope determinants and guarded field slopes.
- `Order.IsIntervalSemistable`, `Order.IsIntervalStable`, `Order.IsLatticeSemistable`, `Order.IsLatticeStable`: interval and global slope semistability and stability predicates.
- `Order.relSlopeDet_eq_left`, `Order.relSlopeDet_eq_right`, `Order.IsIntervalSemistable.trans_of_relSlopeDet_eq_zero`, `Order.relSlopeDet_inf_sup_nonpos`: see-saw identities, equal-slope interval transitivity, and the modular diamond slope inequality.
- `Order.exists_submodule_rat_fin_two_slopeLattice_witnesses`: authentic `[Nontrivial]` positive and negative witnesses on `Submodule ℚ (Fin 2 → ℚ)`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Huybrechts & Lehn 1997](https://doi.org/10.1007/978-3-663-11624-0), *The Geometry of Moduli Spaces of Sheaves*; [Rudakov 1997](https://doi.org/10.1006/jabr.1997.7093), *Stability for an Abelian Category*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*; [Reineke 2003](https://doi.org/10.1007/s00222-002-0273-4), *The Harder-Narasimhan system in quantum groups and cohomology of quiver moduli*


