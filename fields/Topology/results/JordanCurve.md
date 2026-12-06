# Jordan Curve

Area `PaperLib.Topology.JordanCurve` of DeepMind's PaperLib: 26 modules, 570 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnnulusStraightening` | 5 | Planar Jordan Annulus Straightening and Concentric Collar Gluing |
| `ArcCrossing` | 48 | Maehara's Rectangle Crossing Theorem and Alternating Crosscuts on Jordan Curves |
| `ArcTreeComplement` | 17 | Planar and Spherical Arc-Tree Complements via Janiszewski Separation |
| `DifferenceInterior` | 12 | Difference-Set Interiors, Four-Side Loop Separation, and Path Affine Covers |
| `Enclosure` | 121 | Planar Jordan Enclosure, Tripartition, and Nested Jordan Annuli |
| `GridSeparation` | 3 | Grid-Envelope Planar Jordan Separation |
| `JordanDomainCover` | 19 | Planar Jordan-Boundary Domains, Branched Coverings, and Planar Unicoherence |
| `LinkedTranslate` | 8 | Jordan-Disc Neighborhoods, Continuum Crossing, and Stable Linked Translates |
| `OsgoodCurve` | 15 | Osgood Jordan Curves of Positive Planar Lebesgue Measure |
| `PlanarGraph/Basic` | 36 | Topological Planar Graph Drawings and Permanence |
| `PlanarGraph/CircleMap` | 23 | Strict Cyclic Lists on the Circle and Piecewise-Linear Circle Homeomorphisms |
| `PlanarGraph/DiscDrawing` | 36 | Topological Closed-Disc Drawings and Boundary-Ordered Planarity |
| `PlanarGraph/DiscGluing` | 2 | Constructive Gluing and Boundary-Fan Insertion for Closed-Disc Drawings |
| `PlanarGraph/DiscMap` | 4 | Disc-Shrinking and Semicircle-Squeezing Planar Homeomorphisms |
| `PlanarGraph/Kuratowski` | 6 | Kuratowski Non-Planarity of $K_{3,3}$, $K_5$, and the Petersen Graph |
| `PlanarGraph/Models` | 11 | Cycles in Planar Drawings and Explicit Planar Graph Models |
| `PlanarGraph/ParallelPaths` | 25 | Pendant and Parallel Path Extensions of Straight-Line Planar Graphs |
| `PlanarGraph/Subdivision` | 17 | Straight-Line Coordinate Planarity and Elementary Edge Subdivision |
| `PlanarGraph/VertexSplitting` | 18 | Circular-Neighborhood Planar Vertex Splitting |
| `PolygonalInterpolation` | 31 | Simple Polygonal Interpolation of Jordan Curves |
| `RectangleCrossing` | 16 | Planar Continua: Rectangle Crossing, Horizontal Chords, and Full Continua |
| `ThetaCurve/Basic` | 47 | Topological Theta Curves: Definitions and Point-Set Structure |
| `ThetaCurve/Crosscut` | 11 | Connected-Component Open Covers and the Planar Crosscut Domain-Splitting Theorem |
| `ThetaCurve/Planar` | 25 | The Planar Theta-Curve Theorem, Kuratowski Three-Pole Obstruction, and Concrete Witnesses |
| `WhyburnDomain` | 8 | Whyburn Separating Domains and Dyadic Frontier Stratification |
| `WhyburnSeparation` | 6 | Whyburn's Planar Jordan Separation Theorem |

### Planar Jordan Annulus Straightening and Concentric Collar Gluing

`PaperLib.Topology.JordanCurve.AnnulusStraightening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/AnnulusStraightening.lean) · 5 public theorems · 9 definitions · 1,498 lines

This module proves that the closure of the planar Jordan annulus between any two strictly nested planar Jordan curves $C_1, C_2 \subseteq \mathbb{C}$ ($C_1 \subseteq \mathrm{Int}(C_2)$) is homeomorphic to any round closed annulus $\{z \in \mathbb{C} \mid r_1 \le \lVert z \rVert \le r_2\}$ ($0 < r_1 < r_2$), carrying $C_1$ onto the inner circle of radius $r_1$ and $C_2$ onto the outer circle of radius $r_2$. Combining this straightening theorem with radial boundary-matching gluing along shared Jordan curves yields a general boundary-gluing theorem for nested annuli and an induction for arbitrary finite sequences of strictly nested planar Jordan curves mapped onto concentric circles of arbitrary strictly increasing positive radii.

**Main declarations**

- `PaperLib.Topology.JordanCurve.exists_homeomorph_filledHull_of_boundary_homeomorph`: any homeomorphism between two planar Jordan curves extends to a homeomorphism between their filled hulls.
- `PaperLib.Topology.JordanCurve.exists_homeomorph_closure_jordanAnnulus_closedAnnulus`: planar Jordan annulus straightening onto `Complex.closedAnnulus r₁ r₂`.
- `PaperLib.Topology.JordanCurve.exists_homeomorph_closure_jordanAnnulus_glue`: boundary-matching gluing of two nested planar Jordan annuli along a shared middle Jordan curve.
- `PaperLib.Topology.JordanCurve.exists_homeomorph_nested_jordanCurves_closedAnnulus`: straightening for any finite sequence of strictly nested planar Jordan curves onto concentric circles of strictly increasing positive radii.
- `PaperLib.Topology.JordanCurve.exists_homeomorph_collar_closedAnnulus`: four-curve collar straightening for strictly nested planar Jordan curves onto concentric circles of radii `r₀ < r₁ < r₂ < r₃`.

**Literature-linked results**

- *theorem, exact match* — Prescribed-boundary Schoenflies extension: any homeomorphism between two planar Jordan curves extends to a homeomorphism between their filled hulls. (1 declaration; Moise 1977; Thomassen 1992)
- *theorem, exact match* — Planar annulus straightening theorem, boundary-matching gluing of nested planar Jordan annuli, and simultaneous straightening of finite chains and four-curve collars onto concentric circles. (4 declarations; Moise 1977; Lehto & Virtanen 1973; Ahlfors 2006)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Thomassen 1992](https://doi.org/10.1080/00029890.1992.11995820), *The Jordan-Schönflies Theorem and the Classification of Surfaces*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Ahlfors 2006](https://doi.org/10.1090/ulect/038), *Lectures on Quasiconformal Mappings*


### Maehara's Rectangle Crossing Theorem and Alternating Crosscuts on Jordan Curves

`PaperLib.Topology.JordanCurve.ArcCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/ArcCrossing.lean) · 48 public theorems · 2 definitions · 1,127 lines

This module develops four-point cyclic pair separation on arbitrary Jordan curves together with the interior and exterior alternating-chord crossing theorems and their sharp non-alternating converse for planar Jordan curves:

1. **Maehara's rectangle crossing theorem (`TauCeti.exists_eq_of_mem_Icc_prod_Icc`)**: continuous curves `γ, δ : unitInterval → ℝ × ℝ` in `Set.Icc a b ×ˢ Set.Icc c d` joining opposite coordinate sides intersect, plus the `ℂ` specialization (`TauCeti.exists_eq_of_mem_Icc_reProdIm`), proved via `ℓ∞` normalization on `[-1, 1]²` and `TauCeti.brouwerFixedPoint_compactConvex`.
2. **Intrinsic four-point pair separation (`TauCeti.CurveSeparates`)**: `{a, b}` separates `{c, d}` along `C ⊆ X` when `a, b, c, d ∈ C`, `a ≠ b`, `c, d ∉ {a, b}`, and `c, d` lie in distinct connected components of `C \ {a, b}`, with `Circle.Separates` and `¬ JoinedIn (C \ {a, b}) c d` equivalences, dihedral symmetries, Hausdorff injection invariance, and four-point trichotomy.
3. **Planar interior and exterior alternating-chord crossing**: for any planar Jordan curve `C ⊆ ℂ` with `CurveSeparates C a b c d`, continuous paths `γ : Path a b` and `δ : Path c d` in `filledHull C` (or `(filledHull C \ C)ᶜ`) intersect, and open-interior crosscuts in `filledHull C \ C` (or `(filledHull C)ᶜ`) intersect on `Set.Ioo 0 1`.
4. **Sharp non-alternating converse and crossing `TFAE`**: for pairwise distinct `a, b, c, d ∈ C` with `¬ CurveSeparates C a b c d`, pulling Euclidean disc chords across Schoenflies yields injective interior crosscuts with disjoint closed ranges.

**Main declarations**

- `TauCeti.exists_eq_of_mem_Icc_prod_Icc`, `TauCeti.range_inter_nonempty_of_mem_Icc_prod_Icc`, `TauCeti.exists_eq_of_mem_Icc_reProdIm`, `TauCeti.range_inter_nonempty_of_mem_Icc_reProdIm`.
- `TauCeti.CurveSeparates`, `TauCeti.curveSeparates_def`, `TauCeti.curveSeparates_iff`, `TauCeti.curveSeparates_swap_left`, `TauCeti.curveSeparates_swap_right`, `TauCeti.curveSeparates_image_homeomorph_iff`, `TauCeti.curveSeparates_of_isClosed_cover`, `TauCeti.curveSeparates_iff_circleSeparates`, `TauCeti.curveSeparates_iff_exists_circleSeparates`, `TauCeti.curveSeparates_univ_circle_iff`, `TauCeti.IsJordanCurve.curveSeparates_iff_not_joinedIn`, `TauCeti.IsJordanCurve.curveSeparates_tfae`, `TauCeti.IsJordanCurve.curveSeparates_comm`, `TauCeti.IsJordanCurve.curveSeparates_image_iff`, `TauCeti.IsJordanCurve.not_curveSeparates_of_curveSeparates`, `TauCeti.IsJordanCurve.curveSeparates_trichotomy`.
- `TauCeti.IsJordanCurve.exists_eq_of_curveSeparates_of_subset_filledHull`, `TauCeti.IsJordanCurve.range_inter_nonempty_of_curveSeparates_filledHull`, `TauCeti.IsJordanCurve.exists_mem_Ioo_eq_of_curveSeparates_filledHull_sdiff`, `TauCeti.IsJordanCurve.image_Ioo_inter_nonempty_of_curveSeparates_inside`, `TauCeti.IsJordanCurve.exists_eq_of_curveSeparates_compl_filledHull_sdiff`, `TauCeti.IsJordanCurve.range_inter_nonempty_of_curveSeparates_compl_inside`, `TauCeti.IsJordanCurve.exists_mem_Ioo_eq_of_curveSeparates_compl_filledHull`, `TauCeti.IsJordanCurve.image_Ioo_inter_nonempty_of_curveSeparates_outside`.
- `TauCeti.IsJordanCurve.exists_disjoint_path_of_not_curveSeparates`, `TauCeti.IsJordanCurve.curveSeparates_iff_forall_path_inter_nonempty`, `TauCeti.IsJordanCurve.curveSeparates_iff_forall_crosscut_inter_nonempty`, `TauCeti.IsJordanCurve.curveSeparates_crossing_tfae`, `TauCeti.curveSeparates_sphere_neg_one_one_neg_I_I`, `TauCeti.not_curveSeparates_sphere_neg_one_I_one_neg_I`, `TauCeti.exists_curveSeparates_sphere`, `TauCeti.exists_pairwise_ne_not_curveSeparates_sphere`, `TauCeti.exists_curveSeparates_crosscut_witness`.

**Literature-linked results**

- *theorem, exact match* — Alternating crosscut intersection theorem in both the interior and exterior domains of a planar Jordan curve and disjoint-path converse for non-alternating pairs. (4 declarations; Maehara 1984; Moise 1977; Hales 2007)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Maehara 1984](https://doi.org/10.1080/00029890.1984.11971517), *The Jordan Curve Theorem Via the Brouwer Fixed Point Theorem*; [Hales 2007](https://doi.org/10.1080/00029890.2007.11920481), *The Jordan Curve Theorem, Formally and Informally*


### Planar and Spherical Arc-Tree Complements via Janiszewski Separation

`PaperLib.Topology.JordanCurve.ArcTreeComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/ArcTreeComplement.lean) · 17 public theorems · 6 definitions · 634 lines

This module establishes complement connectivity and simple connectivity under standard Lean axioms for inductively constructed trees and pairwise-disjoint forests of injective paths in the complex plane `ℂ` and on arbitrary topological `2`-spheres `X ≃ₜ S²`:

1. **Planar arc trees and disjoint arc forests (`PaperLib.PlanarSeparation.IsPlanarArcTree`, `PaperLib.PlanarSeparation.IsPlanarArcForest`)**:
- An inductive tree of injective paths in `ℂ` (attaching each new injective path along a single shared point) is nonempty, compact, connected, and has connected complement `Tᶜ`.
- Any finite pairwise-disjoint union of planar arc trees has connected complement `Fᶜ`.
2. **Spherical complements of continua, arc trees, and arc forests (`PaperLib.PlanarSeparation.IsSphereArcTree`, `PaperLib.PlanarSeparation.IsSphereArcForest`)**:
- For any space `X` homeomorphic to `Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1` and any nonempty compact connected subset `K ⊂ X`, every connected component of `X \ K` is simply connected (`PaperLib.PlanarSeparation.isSimplyConnected_connectedComponentIn_compl_of_sphere`).
- Every proper spherical arc tree `T ⊂ X` (`T ≠ Set.univ`) has connected and simply connected complement `X \ T`, and every proper spherical arc forest `F ⊂ X` (`F ≠ Set.univ`) has connected complement `X \ F`.

**Main definitions**

- `PaperLib.PlanarSeparation.IsPlanarArcTree`, `PaperLib.PlanarSeparation.IsPlanarArcForest`
- `PaperLib.PlanarSeparation.IsSphereArcTree`, `PaperLib.PlanarSeparation.IsSphereArcForest`

**Main results**

- `PaperLib.PlanarSeparation.IsPlanarArcTree.isConnected_compl`, `PaperLib.PlanarSeparation.IsPlanarArcForest.isConnected_compl`
- `PaperLib.PlanarSeparation.isSimplyConnected_connectedComponentIn_compl_of_sphere`
- `PaperLib.PlanarSeparation.IsSphereArcTree.isConnected_compl`, `PaperLib.PlanarSeparation.IsSphereArcTree.isSimplyConnected_compl`, `PaperLib.PlanarSeparation.IsSphereArcForest.isConnected_compl`

**Literature-linked results**

- *theorem, exact match* — Non-separation of ℂ and S² by arc trees/forests and simple connectivity of the complement of a spherical arc tree. (4 declarations; Whyburn 1964; Moise 1977)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*


### Difference-Set Interiors, Four-Side Loop Separation, and Path Affine Covers

`PaperLib.Topology.JordanCurve.DifferenceInterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/DifferenceInterior.lean) · 12 public theorems · 4 definitions · 791 lines

This module develops three reusable planar separation and difference-set results in `ℂ`:

1. **Simon–Taylor difference-interior theorem** (`TauCeti.nonempty_interior_sub_of_nonempty_filledHull_sdiff`): if `K ⊆ ℂ` is compact and connected with nonempty bounded complementary region `(filledHull K \ K).Nonempty`, then the difference set `K - K` has nonempty interior.
2. **Four-side strip loop separation** (`TauCeti.fourSideLoop`, `TauCeti.isCompact_fourSideLoop`, `TauCeti.isConnected_fourSideLoop`, `TauCeti.mem_filledHull_sdiff_fourSideLoop`): for any path `γ : Path (0 : ℂ) (n : ℂ)` confined to a horizontal strip of height strictly less than `n / 4`, the four-side loop built from `γ` and its rotated/translated copies is compact and connected and encloses the center `(n / 2) * (1 + I)` in `filledHull (fourSideLoop γ) \ fourSideLoop γ`.
3. **Path-range finite affine-union difference ball** (`TauCeti.exists_ball_subset_sub_of_nontrivial_range_path`): every path `γ : Path p q` in `ℂ` with nontrivial range admits a finite union `S` of affine images of `Set.range γ` whose difference set `S - S` contains an open Euclidean ball `Metric.ball z₀ r` (`0 < r`).

**Main declarations**

- `TauCeti.nonempty_interior_sub_of_nonempty_filledHull_sdiff`
- `TauCeti.fourSideLoop`, `TauCeti.fourSideLoop_def`, `TauCeti.mem_fourSideLoop_iff`
- `TauCeti.isCompact_fourSideLoop`, `TauCeti.isConnected_fourSideLoop`
- `TauCeti.mem_filledHull_sdiff_fourSideLoop`
- `TauCeti.exists_ball_subset_sub_of_nontrivial_range_path`
- `TauCeti.nonempty_interior_sub_unitSphere`
- `TauCeti.filledHull_sdiff_ofReal_Icc_zero_one_eq_empty`, `TauCeti.interior_sub_ofReal_Icc_zero_one_eq_empty`
- `TauCeti.ofReal_Icc_zero_one_add_self`, `TauCeti.interior_add_ofReal_Icc_zero_one_eq_empty`

**Literature-linked results**

- *theorem, close match* — Nonempty interior of the Minkowski difference K − K whenever a planar continuum K encloses a bounded complementary component. (2 declarations; Whyburn 1964; Moise 1977)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*


### Planar Jordan Enclosure, Tripartition, and Nested Jordan Annuli

`PaperLib.Topology.JordanCurve.Enclosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/Enclosure.lean) · 121 public theorems · 7 definitions · 1,074 lines

Building on `TauCeti.filledHull`, `TauCeti.IsJordanCurve`, `TauCeti.IsJordanDomain`, and the Carathéodory–Schoenflies theorem, this module develops the complementary-domain tripartition of planar Jordan curves, regular openness, path-separation criteria, the bijection between Jordan domains and Jordan curves, unconditional idempotence of `TauCeti.filledHull`, the partial order of planar enclosure and strict Lebesgue area monotonicity, the three-way disjoint-curve trichotomy, ambient homeomorphism invariance on $\mathbb{C}$, mutual centered Schoenflies equivalence, and the connectedness and frontier topology of nested Jordan annuli.

**Main declarations**

- `TauCeti.jordanInside`, `TauCeti.jordanOutside`, `TauCeti.JordanSeparates`, `TauCeti.JordanEncloses`, `TauCeti.JordanStrictlyEncloses`, `TauCeti.jordanAnnulus`.
- `TauCeti.IsJordanCurve.interior_closure_jordanInside`, `TauCeti.IsJordanCurve.interior_closure_jordanOutside`, `TauCeti.IsJordanCurve.jordanSeparates_iff_connectedComponentIn_ne`, `TauCeti.IsJordanCurve.jordanSeparates_iff_not_joinedIn_compl`, `TauCeti.IsJordanCurve.jordanSeparates_iff_forall_path_inter_nonempty`, `TauCeti.jordanDomainEquivJordanCurve`.
- `TauCeti.filledHull_filledHull`, `TauCeti.subset_filledHull_iff`, `TauCeti.jordanEncloses_iff_filledHull_subset`, `TauCeti.IsJordanCurve.jordanEncloses_antisymm`, `TauCeti.JordanStrictlyEncloses.filledHull_subset_jordanInside`, `TauCeti.JordanStrictlyEncloses.volume_real_jordanInside_lt`, `TauCeti.IsJordanCurve.disjoint_trichotomy`, `TauCeti.IsJordanCurve.disjoint_trichotomy_exclusive`.
- `TauCeti.isBounded_image_homeomorph_complex`, `TauCeti.image_filledHull_homeomorph`, `TauCeti.image_jordanInside_homeomorph`, `TauCeti.image_jordanOutside_homeomorph`, `TauCeti.image_jordanAnnulus_homeomorph`, `TauCeti.IsJordanCurve.exists_homeomorph_of_mem_jordanInside`, `TauCeti.JordanStrictlyEncloses.isConnected_jordanAnnulus`, `TauCeti.JordanStrictlyEncloses.isPathConnected_jordanAnnulus`, `TauCeti.JordanStrictlyEncloses.closure_jordanAnnulus`, `TauCeti.JordanStrictlyEncloses.frontier_jordanAnnulus`.

**Literature-linked results**

- *theorem, exact match* — Path-connectedness, closure, and frontier characterization of the annulus bounded by two strictly nested planar Jordan curves. (3 declarations; Moise 1977; Whyburn 1964)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Hales 2007](https://doi.org/10.1080/00029890.2007.11920481), *The Jordan Curve Theorem, Formally and Informally*


### Grid-Envelope Planar Jordan Separation

`PaperLib.Topology.JordanCurve.GridSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/GridSeparation.lean) · 3 public theorems · 7 definitions · 1,246 lines

This module develops checkerboard-free dyadic and shifted planar grid-cell coverings of compact sets and applies two-regular planar cycle decomposition together with Janiszewski's theorem to prove planar Jordan separation for disjoint compact and closed subsets of $\mathbb{C}$ (the disjoint case of Whyburn's planar separation theorem; G. T. Whyburn, *Topological Analysis*, Princeton University Press, 1964, Chapter II, Separation Theorem, p. 34), together with a $\frac{1}{3}$-shifted non-dyadic grid separation variant used to bound intersections with dyadic boundaries.

**Main declarations**

- `PlanarSeparation.exists_isJordanCurve_separating_compact_of_open`: separates a compact set `K` inside an open neighborhood `U` from any `v₂ ∈ Uᶜ` by a planar Jordan curve `γ ⊆ U \ K`.
- `PlanarSeparation.exists_isJordanCurve_separating_compact_of_open_nondyadic`: variant producing a Jordan curve lying on finitely many horizontal/vertical lines at coordinates `(i + 1/3) * 2⁻¹^M`.
- `PlanarSeparation.exists_isJordanCurve_separates_of_disjoint`: disjoint-sets planar Jordan separation for compact `V₁` and closed `V₂` within an `ε`-neighborhood of `V₁`.

**Literature-linked results**

- *theorem, exact match* — Existence of a separating planar Jordan curve between disjoint compact and closed subsets of ℂ via checkerboard-free grid coverings. (3 declarations; Whyburn 1964; Moise 1977; Hales 2007)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Hales 2007](https://doi.org/10.1080/00029890.2007.11920481), *The Jordan Curve Theorem, Formally and Informally*


### Planar Jordan-Boundary Domains, Branched Coverings, and Planar Unicoherence

`PaperLib.Topology.JordanCurve.JordanDomainCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/JordanDomainCover.lean) · 19 public theorems · 5 definitions · 1,021 lines

Flags: 1 formalization caveat

This module develops three foundational results on planar and spherical Jordan-boundary domains under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Finite-Jordan-boundary domains (`Topology.IsFiniteJordanDomain`)**: open connected domains `D ⊆ OnePoint ℂ` whose complement, up to a self-homeomorphism of `OnePoint ℂ` sending a point of `D` to `∞`, is the union of `m` pairwise disjoint filled hulls of planar Jordan curves. By the Schoenflies theorem (`TauCeti.IsJordanCurve.exists_homeomorph_image_sphere`) and radial annulus stretching, every such domain is homeomorphic to the complement of `m` distinct points of `OnePoint ℂ`, hence has finite CW type and Euler characteristic `2 - m`.
2. **Riemann--Hurwitz formula for Jordan-boundary domains (`Topology.riemannHurwitz_jordanDomain`)**: for a continuous proper surjective map `f : D₁ → D₂` of degree `d ≥ 1` between finite-Jordan-boundary domains of connectivities `d₁` and `d₂` that is locally a complex power map `w ↦ w ^ e` at every point with finite branch locus and total branch multiplicity `L = ∑ (e(z) - 1)`, `(2 : ℤ) - (d₁ : ℤ) = (d : ℤ) * (2 - (d₂ : ℤ)) - (L : ℤ)`.
3. **Planar unicoherence and Šura-Bura frontier component injection**: `OnePoint ℂ` is unicoherent (`Topology.isUnicoherentSpace_onePoint_complex`), every compact connected planar set `K ⊆ ℂ` with connected complement has connected frontier (`Topology.isConnected_frontier_of_compact_connected_compl`), and if a compact planar set `K ⊆ ℂ` with connected complement has uncountably many connected components, then its frontier `frontier K` also has uncountably many connected components (`Topology.uncountable_connectedComponents_frontier_of_compact_connected_compl`).

**Main definitions**

- `Topology.IsFiniteJordanDomain`: finite-Jordan-boundary domains of connectivity `m` on the Riemann sphere `OnePoint ℂ`.
- `Topology.localDegreeAt`: local branching multiplicity of a continuous map `f : X → Y` satisfying `TauCeti.IsLocalPowerAt f x e` (totalized to `0` otherwise).

**Main results**

- `Topology.isFiniteJordanDomain_univ`, `Topology.isFiniteJordanDomain_compl_image_filledHull`, `Topology.IsFiniteJordanDomain.exists_homeomorph_compl_finite`, `Topology.IsFiniteJordanDomain.isOpen`, `Topology.IsFiniteJordanDomain.isConnected`, `Topology.IsFiniteJordanDomain.nonempty`, `Topology.IsFiniteJordanDomain.finiteCWType`, `Topology.IsFiniteJordanDomain.eulerChar`: punctured-sphere model, finite CW type, and Euler characteristic `2 - m` for finite-Jordan-boundary domains.
- `Topology.localDegreeAt_eq_of_isLocalPowerAt`, `Topology.isLocalPowerAt_localDegreeAt`, `Topology.localDegreeAt_pos`, `Topology.riemannHurwitz_jordanDomain`: local degree calculus and the Riemann--Hurwitz formula for proper locally power-like maps between Jordan-boundary domains.
- `Topology.isUnicoherentSpace_onePoint_complex`, `Topology.isConnected_frontier_of_compact_connected_compl`, `Topology.isConnected_compl_and_frontier_subset_of_component`, `Topology.uncountable_connectedComponents_frontier_of_compact_connected_compl`: unicoherence of `OnePoint ℂ`, frontier connectedness for full plane continua, component complement connectedness, and the Šura-Bura frontier component injection.

**Literature-linked results**

- *theorem, exact match* — Euler characteristic 2 − m of an m-holed Jordan domain, Riemann–Hurwitz formula for branched covers between finite Jordan domains, and unicoherence of S². (4 declarations; Forster 1981; Whyburn 1964)

**Sources**: [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*


### Jordan-Disc Neighborhoods, Continuum Crossing, and Stable Linked Translates

`PaperLib.Topology.JordanCurve.LinkedTranslate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/LinkedTranslate.lean) · 8 public theorems · 0 definitions · 1,167 lines

This module develops three foundational tools for full planar continua (`X ⊆ ℂ` compact, connected, with connected complement `Xᶜ`):

1. **Jordan-disc neighborhoods (`TauCeti.exists_isJordanCurve_subset_of_isOpen`)**: every full planar continuum `X ⊆ ℂ` admits arbitrarily tight enclosing Jordan curves `J` with `X ⊆ jordanInside J` and `filledHull J ⊆ U` for any open neighborhood `U ⊇ X` (and hence `filledHull J ⊆ Metric.thickening ε X` for every `ε > 0`).
2. **Alternating-endpoints continuum crossing (`TauCeti.IsJordanCurve.inter_nonempty_of_curveSeparates_of_subset_filledHull`)**: if four points `a, b, c, d` alternate on a planar Jordan curve `J` (`CurveSeparates J a b c d`), then any two compact connected subsets `K₁, K₂ ⊆ filledHull J` joining `a` to `b` and `c` to `d` intersect.
3. **Stable linked translates of nonconvex full planar continua (`TauCeti.exists_stable_linked_jordan_enclosure`, `TauCeti.exists_stable_linked_translate`, `TauCeti.exists_stable_linked_translate_hausdorffEDist`)**: every nonconvex full planar continuum `X ⊆ ℂ` admits a nonzero translation vector `t₀` that stably links `X` to its translate: for all compact connected `Y` sufficiently close to `X` (in two-sided thickening or Hausdorff distance) and all `t` sufficiently close to `t₀`, `Y` intersects `Y + t`.

**Main declarations**

- `TauCeti.exists_isJordanCurve_subset_of_isOpen`, `TauCeti.exists_isJordanCurve_subset_thickening_of_isCompact_isConnected`, `TauCeti.exists_isJordanCurve_cthickening_subset_thickening`.
- `TauCeti.IsJordanCurve.inter_nonempty_of_curveSeparates_of_subset_filledHull`.
- `TauCeti.exists_stable_linked_jordan_enclosure`, `TauCeti.exists_stable_linked_translate`, `TauCeti.exists_stable_linked_translate_hausdorffEDist`.
- `TauCeti.exists_nonconvex_full_planar_continuum`.

**Literature-linked results**

- *theorem, close match* — Approximation of full planar continua from outside by Jordan curves and Hausdorff-stable linked translate intersection theorem. (4 declarations; Whyburn 1964; Moise 1977)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*


### Osgood Jordan Curves of Positive Planar Lebesgue Measure

`PaperLib.Topology.JordanCurve.OsgoodCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/OsgoodCurve.lean) · 15 public theorems · 11 definitions · 881 lines

This module constructs an explicit Osgood curve in `ℂ` — a Jordan curve whose planar Lebesgue measure is at least `9 / 16` — via a non-autonomous 7-piece Hilbert-corner iterated function system on `[0, 1]`. At depth `n`, the contraction factor `α n = (1 - 2 ^ -(n + 3)) / 2 < 1 / 2` places four pairwise disjoint closed subsquares of side `α n` in the corners of `[0, 1]^2`, joined by three boundary bridges. Passing to the uniform limit yields a continuous injective arc `Complex.osgoodArc : ℝ → ℂ` on `[0, 1]` containing nested Cantor compacta of measure at least `9 / 16`, and closing it along a lower triangular return arc produces `Complex.osgoodJordanCurve`.

**Main declarations**

- `Complex.osgoodArc`: the Osgood arc `ℝ → ℂ`, continuous on `ℝ` and injective on `[0, 1]`.
- `Complex.osgoodJordanCurve`: the closed Osgood Jordan curve in `ℂ`.
- `Complex.isJordanCurve_osgoodJordanCurve`: `TauCeti.IsJordanCurve Complex.osgoodJordanCurve`.
- `Complex.nine_div_sixteen_le_volume_osgoodJordanCurve`: `(9 / 16 : ℝ≥0∞) ≤ volume osgoodJordanCurve`.
- `Complex.volume_osgoodJordanCurve_pos`: `0 < volume Complex.osgoodJordanCurve`.
- `Complex.exists_isJordanCurve_volume_pos`: existence of a positive-measure Jordan curve in `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Osgood's 1903 theorem: existence of a planar Jordan curve with strictly positive 2D Lebesgue measure (explicitly ≥ 9/16). (6 declarations; Osgood 1903)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Osgood 1903](https://doi.org/10.1090/s0002-9947-1903-1500628-5), *A Jordan Curve of Positive Area*


### Topological Planar Graph Drawings and Permanence

`PaperLib.Topology.JordanCurve.PlanarGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/Basic.lean) · 36 public theorems · 3 definitions · 699 lines

This module introduces topological planar drawings of undirected simple graphs in `ℂ` via arbitrary continuous injective edge arcs (requiring neither straight-line segments nor piecewise linearity), develops pairwise arc-intersection and walk-concatenation infrastructure, and establishes permanence of topological planarity under ambient planar homeomorphisms, subgraphs, graph isomorphisms, and topological minors.

**Main declarations**

- `SimpleGraph.IsPlanarDrawing`, `SimpleGraph.isPlanarDrawing_def`, `SimpleGraph.isPlanarDrawing_iff`, `SimpleGraph.IsPlanarDrawing.injective_vertex`, `SimpleGraph.IsPlanarDrawing.injective_arc`, `SimpleGraph.IsPlanarDrawing.range_symm`, `SimpleGraph.IsPlanarDrawing.image_Ioo_symm`, `SimpleGraph.IsPlanarDrawing.vertex_notMem_image_Ioo`, `SimpleGraph.IsPlanarDrawing.disjoint_image_Ioo`: topological planar drawings `(ν, γ)` of `G` in `ℂ` and their defining field accessors.
- `SimpleGraph.IsTopologicallyPlanar`, `SimpleGraph.isTopologicallyPlanar_def`, `SimpleGraph.isTopologicallyPlanar_iff`, `SimpleGraph.IsPlanarDrawing.isTopologicallyPlanar`: existence of a topological planar drawing in `ℂ`.
- `SimpleGraph.IsPlanarDrawing.vertex_notMem_range`, `SimpleGraph.IsPlanarDrawing.endpoints_of_mem_inter_range`, `SimpleGraph.IsPlanarDrawing.disjoint_image_Ioo_range_of_ne`, `SimpleGraph.IsPlanarDrawing.disjoint_range_of_disjoint_pair`, `SimpleGraph.IsPlanarDrawing.range_inter_eq_singleton`, `SimpleGraph.IsPlanarDrawing.injective_trans_of_ne`, `SimpleGraph.IsPlanarDrawing.image_Ioo_trans_of_ne`, `SimpleGraph.IsPlanarDrawing.range_trans_inter_eq_pair`: pairwise and two-edge arc-intersection lemmas and two-edge arc concatenation.
- `SimpleGraph.walkPath`, `SimpleGraph.walkPath_def`, `SimpleGraph.walkPath_nil`, `SimpleGraph.walkPath_cons_nil`, `SimpleGraph.walkPath_cons_cons`, `SimpleGraph.IsPlanarDrawing.injective_walkPath`, `SimpleGraph.IsPlanarDrawing.mem_walkPath_image_Ioo_iff`: concatenation of edge arcs along simple graph walks into injective paths in `ℂ` with explicit open-interior decomposition.
- `SimpleGraph.IsPlanarDrawing.map_homeomorph`, `SimpleGraph.IsPlanarDrawing.mono`, `SimpleGraph.IsPlanarDrawing.comap_copy`, `SimpleGraph.IsPlanarDrawing.of_unsymmetrized`, `SimpleGraph.IsTopologicallyPlanar.mono`, `SimpleGraph.Copy.isTopologicallyPlanar`, `SimpleGraph.IsContained.isTopologicallyPlanar`, `SimpleGraph.IsTopologicallyPlanar.induce`, `SimpleGraph.Iso.isTopologicallyPlanar_iff`, `SimpleGraph.IsTopologicalMinorModel.isTopologicallyPlanar`, `SimpleGraph.IsTopologicalMinor.isTopologicallyPlanar`: permanence under planar homeomorphisms, subgraphs, graph isomorphisms, and topological minors.

**Literature-linked results**

- *theorem, exact match* — Closure of topological planarity under subgraphs, induced subgraphs, graph isomorphisms, and topological minors. (4 declarations; Diestel 2017; Mohar & Thomassen 2001)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*


### Strict Cyclic Lists on the Circle and Piecewise-Linear Circle Homeomorphisms

`PaperLib.Topology.JordanCurve.PlanarGraph.CircleMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/CircleMap.lean) · 23 public theorems · 1 definitions · 736 lines

This module extends `PaperLib.Topology.Circle.Geodesic` with finite strictly counterclockwise vertex sequences `PaperLib.Circle.IsStrictCyclicList` and piecewise-linear homeomorphisms of `Circle` (extended radially via `Homeomorph.sphereCone` to norm-preserving homeomorphisms `ℂ ≃ₜ ℂ`):

1. **Counterclockwise cyclic lists (`PaperLib.Circle.IsStrictCyclicList`)**: a list `L : List Circle` is strictly cyclic when `L.Nodup` and every increasing triple of indices `i < j < k` satisfies `Circle.IsStrictCyclicTriple L[i] L[j] L[k]`. We establish the full API characterization (`_iff`), exact evaluations up to length `4`, monotonicity under `List.Sublist`, separation of alternating indices (`Circle.Separates`), group symmetries (`mul_left`, `mul_right`, `neg`, `reverse_inv`), invariance under cyclic rotation `List.rotate`, and realization via strictly increasing angle sequences inside half-open intervals of length `2 * π`.
2. **Piecewise-linear circle and radial-cone homeomorphisms**: for any `m : ℕ` and any two strictly increasing angle sequences `θ, φ : Fin m → ℝ` inside half-open intervals of length `2 * π`, piecewise-linear interpolation on `AddCircle (2 * π)` yields a circle homeomorphism `σ : Circle ≃ₜ Circle` sending `Circle.exp (θ i) ↦ Circle.exp (φ i)` (`PaperLib.Circle.exists_circle_homeomorph_of_strictMono`), lifting via `Homeomorph.sphereCone` to a norm-preserving homeomorphism `ℂ ≃ₜ ℂ` (`PaperLib.Circle.exists_homeomorph_norm_eq_of_strictMono`) and a general list-matching theorem for strictly cyclic lists of equal length (`PaperLib.Circle.exists_circle_homeomorph_map_cyclicList`, `PaperLib.Circle.exists_homeomorph_norm_eq_map_cyclicList`).
3. **Nontrivial witnesses**: positive and negative `IsStrictCyclicList` witnesses of length `4` at `[1, exp (π / 2), -1, exp (-π / 2)]`.

**Main declarations**

- `PaperLib.Circle.IsStrictCyclicList`, `PaperLib.Circle.isStrictCyclicList_iff`, `PaperLib.Circle.IsStrictCyclicList.nodup`, `PaperLib.Circle.IsStrictCyclicList.isStrictCyclicTriple`
- `PaperLib.Circle.isStrictCyclicList_nil`, `PaperLib.Circle.isStrictCyclicList_singleton`, `PaperLib.Circle.isStrictCyclicList_pair`, `PaperLib.Circle.isStrictCyclicList_triple`, `PaperLib.Circle.isStrictCyclicList_four`, `PaperLib.Circle.IsStrictCyclicList.of_sublist`
- `PaperLib.Circle.IsStrictCyclicList.separates_of_indices`, `PaperLib.Circle.IsStrictCyclicList.separates_of_sublist`, `PaperLib.Circle.isStrictCyclicList_mul_left`, `PaperLib.Circle.isStrictCyclicList_mul_right`, `PaperLib.Circle.isStrictCyclicList_neg`, `PaperLib.Circle.isStrictCyclicList_reverse_inv`, `PaperLib.Circle.isStrictCyclicList_rotate`, `PaperLib.Circle.isStrictCyclicList_of_strictMono_exp`
- `PaperLib.Circle.exists_circle_homeomorph_of_strictMono`, `PaperLib.Circle.exists_homeomorph_norm_eq_of_strictMono`, `PaperLib.Circle.exists_circle_homeomorph_map_cyclicList`, `PaperLib.Circle.exists_homeomorph_norm_eq_map_cyclicList`
- `PaperLib.Circle.isStrictCyclicList_cardinal`, `PaperLib.Circle.not_isStrictCyclicList_cardinal_swap`

**Literature-linked results**

- *theorem, close match* — Transitivity of orientation-preserving circle homeomorphisms (and radial extensions on ℂ) on finite counterclockwise lists of equal length. (4 declarations; Moise 1977; Mohar & Thomassen 2001)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Topological Closed-Disc Drawings and Boundary-Ordered Planarity

`PaperLib.Topology.JordanCurve.PlanarGraph.DiscDrawing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/DiscDrawing.lean) · 36 public theorems · 4 definitions · 793 lines

This module develops topological drawings of undirected simple graphs `G : SimpleGraph V` inside the closed unit disc `Metric.closedBall (0 : ℂ) 1` with prescribed cyclic boundary vertex sequences on `Metric.sphere (0 : ℂ) 1`:

1. **Closed-disc and boundary-ordered drawings**:
- `PaperLib.SimpleGraph.IsClosedDiscDrawing G ν γ`: a planar drawing (`G.IsPlanarDrawing ν γ`) whose vertices `ν u` and closed edge traces `Set.range (γ h)` lie inside `Metric.closedBall (0 : ℂ) 1`;
- `PaperLib.SimpleGraph.IsBoundaryDiscDrawing G B ν γ`: a closed-disc drawing together with an explicit cyclic witness `L : List Circle` (`PaperLib.Circle.IsStrictCyclicList L`) realizing `B.map ν` on the boundary circle `Metric.sphere (0 : ℂ) 1`;
- `PaperLib.SimpleGraph.HasBoundaryDiscDrawing G B`: existential boundary-ordered disc planarity.
2. **Permanence and cyclic symmetries**: transport of closed-disc drawings along ambient homeomorphisms preserving `closedBall 0 1` (`PaperLib.SimpleGraph.IsClosedDiscDrawing.map_homeomorph`), underlying planarity (`PaperLib.SimpleGraph.HasBoundaryDiscDrawing.isTopologicallyPlanar`), monotonicity in `G`, restriction to boundary sublists `List.Sublist`, pullback along `Copy H G` and `H ≃g G`, invariance under cyclic rotation `B.rotate n` and boundary reversal `B.reverse` (via complex conjugation `starRingEnd ℂ`), base drawings of empty (`⊥`) graphs, and exact boundary placement on any given `L : List Circle` via `PaperLib.Circle.exists_homeomorph_norm_eq_map_cyclicList`.
3. **Alternating-walk crossing obstruction**: if `G` admits a boundary-ordered disc drawing with `[a, b, c, d]` as a sublist of `B`, then no walk from `a` to `c` can be vertex-disjoint from a walk from `b` to `d` (`PaperLib.SimpleGraph.IsBoundaryDiscDrawing.not_disjoint_walks_of_sublist`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.not_disjoint_walks_of_sublist`), proved via `TauCeti.IsJordanCurve.exists_eq_of_curveSeparates_of_subset_filledHull`.
4. **Explicit `Fin 4` witnesses**: straight-line boundary-disc drawing of $K_4$ minus one diagonal (`0 ~ 2`) on `[0, 1, 2, 3]`, contrasted with the impossibility of drawing $K_4$ in the disc with boundary `[0, 1, 2, 3]`.

**Main declarations**

- `PaperLib.SimpleGraph.IsClosedDiscDrawing`, `PaperLib.SimpleGraph.isClosedDiscDrawing_def`, `PaperLib.SimpleGraph.isClosedDiscDrawing_iff`, `PaperLib.SimpleGraph.IsClosedDiscDrawing.isPlanarDrawing`, `PaperLib.SimpleGraph.IsClosedDiscDrawing.vertex_mem_closedBall`, `PaperLib.SimpleGraph.IsClosedDiscDrawing.range_subset_closedBall`, `PaperLib.SimpleGraph.IsClosedDiscDrawing.walkPath_range_subset_closedBall`, `PaperLib.SimpleGraph.IsClosedDiscDrawing.map_homeomorph`
- `PaperLib.SimpleGraph.IsBoundaryDiscDrawing`, `PaperLib.SimpleGraph.isBoundaryDiscDrawing_def`, `PaperLib.SimpleGraph.isBoundaryDiscDrawing_iff`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing`, `PaperLib.SimpleGraph.hasBoundaryDiscDrawing_def`, `PaperLib.SimpleGraph.hasBoundaryDiscDrawing_iff`
- `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.nodup`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.isTopologicallyPlanar`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.mono`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.of_sublist`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.rotate`, `PaperLib.SimpleGraph.hasBoundaryDiscDrawing_rotate_iff`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.reverse`, `PaperLib.SimpleGraph.hasBoundaryDiscDrawing_reverse_iff`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.comap_copy`, `PaperLib.SimpleGraph.Iso.hasBoundaryDiscDrawing_iff`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.exists_isBoundaryDiscDrawing_eq`, `PaperLib.SimpleGraph.hasBoundaryDiscDrawing_bot_of_nodup`
- `PaperLib.SimpleGraph.IsBoundaryDiscDrawing.not_disjoint_walks_of_sublist`, `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.not_disjoint_walks_of_sublist`
- `PaperLib.SimpleGraph.hasBoundaryDiscDrawing_completeGraph_deleteEdges_fin4`, `PaperLib.SimpleGraph.not_hasBoundaryDiscDrawing_completeGraph_fin4`

**Literature-linked results**

- *theorem, close match* — Alternating boundary walk-crossing obstruction and non-outerplanarity of K₄ with all four vertices on the boundary circle. (3 declarations; Mohar & Thomassen 2001; Diestel 2017)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*


### Constructive Gluing and Boundary-Fan Insertion for Closed-Disc Drawings

`PaperLib.Topology.JordanCurve.PlanarGraph.DiscGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/DiscGluing.lean) · 2 public theorems · 3 definitions · 976 lines

Under standard Lean axioms, this module provides constructive topological surgery operations for boundary-ordered closed-disc drawings (`PaperLib.SimpleGraph.HasBoundaryDiscDrawing`):

1. **Two-chart gluing along a boundary pair** (`PaperLib.SimpleGraph.HasBoundaryDiscDrawing.glue_two_halves`): given `V = S₁ ∪ S₂` with `u, v ∈ S₁ ∩ S₂` and `S₁ ∩ S₂ ⊆ {u, v}`, every edge of `G` having both endpoints in `S₁` or both in `S₂`, and boundary-ordered closed-disc drawings of `(G.deleteEdges {s(u, v)}).induce S₁` on `[u] ++ L₁ ++ [v]` and `(G.deleteEdges {s(u, v)}).induce S₂` on `[v] ++ L₂ ++ [u]`, constructs a closed-disc drawing of `G` with boundary `[u] ++ L₁ ++ [v] ++ L₂` (even if `G` also contains the chord `u ~ v`, drawn as the real diameter `[-1, 1]`).
2. **Boundary-fan insertion** (`PaperLib.SimpleGraph.HasBoundaryDiscDrawing.insert_boundary_fan`): given a nodup list `M : List V` of vertices whose neighbors in `G` lie in `{v}` and a boundary-ordered closed-disc drawing of `(G.deleteEdges {s(a, v), s(b, v)}).induce {x | x ∉ M}` with boundary `[a, v, b] ++ R`, pinches `v` into the origin `0 ∈ Metric.ball (0 : ℂ) 1` via `Circle.exists_homeomorph_leftHalfDisc`, pushes all remaining non-`M` vertices and open edge interiors into `{Re < 0}`, places `M` in order along the open right semicircle `{Re > 0}`, and draws the fan edges `a ~ v`, `b ~ v`, and `m ~ v` (`m ∈ M`) as radial segments in `{Re ≥ 0}`, producing a closed-disc drawing of `G` with boundary `[a] ++ M ++ [b] ++ R`.

**Main results**

- `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.glue_two_halves`: constructive two-chart gluing of boundary-ordered closed-disc drawings along a boundary cut-pair.
- `PaperLib.SimpleGraph.HasBoundaryDiscDrawing.insert_boundary_fan`: constructive insertion of a degree-one boundary fan attached to a single boundary vertex.

**Literature-linked results**

- *theorem, close match* — Surgery/gluing lemmas combining two boundary-ordered disc drawings along a shared boundary cut-pair and inserting a boundary fan. (2 declarations; Mohar & Thomassen 2001; Diestel 2017)

**Sources**: [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*


### Disc-Shrinking and Semicircle-Squeezing Planar Homeomorphisms

`PaperLib.Topology.JordanCurve.PlanarGraph.DiscMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/DiscMap.lean) · 4 public theorems · 3 definitions · 566 lines

This module provides global homeomorphisms `ℂ ≃ₜ ℂ` mapping the closed unit disc `Metric.closedBall (0 : ℂ) 1` into itself while either interiorizing all points outside a finite boundary set or squeezing the open disc into the open upper, lower, or left half-disc:

1. **Boundary-avoiding disc interiorization** (`Circle.exists_homeomorph_closedBall_avoiding_subset_ball`): for any finite list `L : List Circle`, there exists `Φ : ℂ ≃ₜ ℂ` mapping `closedBall 0 1` into `closedBall 0 1`, fixing every point `(z : ℂ)` with `z ∈ L`, and sending every point of `closedBall 0 1` not in `L` strictly into the open unit disc `ball 0 1`.
2. **Semicircle-fixing vertical and horizontal squeezes**:
- `Circle.exists_homeomorph_upperHalfDisc`: fixes `{z ∈ sphere 0 1 | 0 ≤ z.im}`, sends `-Complex.I ↦ 0`, and maps `ball 0 1` into `ball 0 1 ∩ {z | 0 < z.im}`;
- `Circle.exists_homeomorph_lowerHalfDisc`: fixes `{z ∈ sphere 0 1 | z.im ≤ 0}`, sends `Complex.I ↦ 0`, and maps `ball 0 1` into `ball 0 1 ∩ {z | z.im < 0}`;
- `Circle.exists_homeomorph_leftHalfDisc`: fixes `{z ∈ sphere 0 1 | z.re ≤ 0}`, sends `1 ↦ 0`, and maps `ball 0 1` into `ball 0 1 ∩ {z | z.re < 0}`.

**Main declarations**

- `Circle.exists_homeomorph_closedBall_avoiding_subset_ball`
- `Circle.exists_homeomorph_upperHalfDisc`
- `Circle.exists_homeomorph_lowerHalfDisc`
- `Circle.exists_homeomorph_leftHalfDisc`

**Literature-linked results**

- *theorem, close match* — Explicit global planar homeomorphisms mapping the closed unit disc into itself with prescribed boundary pinching or half-disc image. (4 declarations; Moise 1977)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*


### Kuratowski Non-Planarity of $K_{3,3}$, $K_5$, and the Petersen Graph

`PaperLib.Topology.JordanCurve.PlanarGraph.Kuratowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/Kuratowski.lean) · 6 public theorems · 0 definitions · 385 lines

Building on the topological planar drawing framework and topological-minor permanence in `PaperLib.Topology.JordanCurve.PlanarGraph.Basic`, this module proves Kuratowski's obstruction theorem: neither $K_{3,3}$ (`completeBipartiteGraph (Fin 3) (Fin 3)`) nor $K_5$ (`completeGraph (Fin 5)`) admits a topological planar drawing in `ℂ` (via the planar theta-curve theorem and the interior and exterior alternating-chord crossing theorems, respectively). Consequently, no topologically planar simple graph contains $K_{3,3}$ or $K_5$ as a topological minor or $K_{3,3}$ as a graph minor, and the Petersen graph (`SimpleGraph.petersenGraph`) is not topologically planar.

**Main declarations**

- `SimpleGraph.not_isTopologicallyPlanar_completeBipartiteGraph_fin3`: non-planarity of $K_{3,3}$ (`completeBipartiteGraph (Fin 3) (Fin 3)`).
- `SimpleGraph.not_isTopologicallyPlanar_completeGraph_fin5`: non-planarity of $K_5$ (`completeGraph (Fin 5)`).
- `SimpleGraph.IsTopologicallyPlanar.not_isTopologicalMinor_completeBipartiteGraph_fin3`, `SimpleGraph.IsTopologicallyPlanar.not_isTopologicalMinor_completeGraph_fin5`: no topologically planar simple graph contains $K_{3,3}$ or $K_5$ as a topological minor.
- `SimpleGraph.IsTopologicallyPlanar.not_isMinor_completeBipartiteGraph_fin3`: no topologically planar simple graph contains $K_{3,3}$ as a graph minor.
- `SimpleGraph.not_isTopologicallyPlanar_petersenGraph`: non-planarity of the Petersen graph.

**Literature-linked results**

- *theorem, exact match* — Topological non-planarity of K_{3,3}, K₅, any graph containing K_{3,3} or K₅ as a topological minor, and the Petersen graph. (6 declarations; Kuratowski 1930; Diestel 2017; Mohar & Thomassen 2001)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*; [Kuratowski 1930](https://doi.org/10.4064/fm-15-1-271-283), *Sur le problème des courbes gauches en Topologie*


### Cycles in Planar Drawings and Explicit Planar Graph Models

`PaperLib.Topology.JordanCurve.PlanarGraph.Models` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/Models.lean) · 11 public theorems · 3 definitions · 347 lines

This module shows that triangles and simple $4$-cycles in any topological planar drawing trace planar Jordan curves in `ℂ`, and constructs explicit topological planar drawings for the complete graph $K_4$ (`completeGraph (Fin 4)`), every simple graph on at most four vertices, and every cycle graph $C_n$ (`cycleGraph n`).

**Main declarations**

- `SimpleGraph.IsPlanarDrawing.isJordanCurve_triangle`, `SimpleGraph.IsPlanarDrawing.isJordanCurve_fourCycle`: triangles and simple $4$-cycles in a topological planar drawing trace planar Jordan curves in `ℂ`.
- `SimpleGraph.k4PlanarVertex`, `SimpleGraph.k4PlanarVertex_def`, `SimpleGraph.k4PlanarVertex_zero`, `SimpleGraph.k4PlanarVertex_one`, `SimpleGraph.k4PlanarVertex_two`, `SimpleGraph.k4PlanarVertex_three`, `SimpleGraph.isPlanarDrawing_completeGraph_fin4`, `SimpleGraph.isTopologicallyPlanar_completeGraph_fin4`: explicit straight-line planar drawing and topological planarity of $K_4$ (`completeGraph (Fin 4)`).
- `SimpleGraph.isTopologicallyPlanar_of_card_le_four`, `SimpleGraph.isTopologicallyPlanar_cycleGraph`: topological planarity of every simple graph on at most four vertices and every cycle graph `cycleGraph n` ($C_n$).

**Literature-linked results**

- *theorem, exact match* — Triangles and 4-cycles trace Jordan curves in planar drawings, and K₄, all graphs of order ≤ 4, and all cycle graphs are topologically planar. (5 declarations; Diestel 2017)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Pendant and Parallel Path Extensions of Straight-Line Planar Graphs

`PaperLib.Topology.JordanCurve.PlanarGraph.ParallelPaths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/ParallelPaths.lean) · 25 public theorems · 14 definitions · 1,125 lines

This module establishes straight-line planarity permanence on finite simple graphs under single pendant leaf attachment, `r`-leaf star attachment, length-`r` pendant path attachment, and parallel length-`2` path additions alongside an edge under standard Lean axioms.

**Main definitions**

- `PaperLib.SimpleGraph.attachPendantLeafGraph`, `PaperLib.SimpleGraph.attachPendantLeavesGraph`, `PaperLib.SimpleGraph.attachPendantPathGraph`: single-leaf, `r`-leaf star, and length-`r` pendant path extensions.
- `PaperLib.SimpleGraph.addParallelTwoPathGraph`, `PaperLib.SimpleGraph.addParallelTwoPathsGraph`: parallel length-`2` path extensions alongside an edge `{u, v}`.

**Main results**

- `PaperLib.SimpleGraph.isStraightLinePlanar_attachPendantLeaf`, `PaperLib.SimpleGraph.isStraightLinePlanar_attachPendantLeaves`, `PaperLib.SimpleGraph.isStraightLinePlanar_attachPendantPath`: straight-line planarity permanence under pendant leaf, star, and path attachments.
- `PaperLib.SimpleGraph.isStraightLinePlanar_addParallelTwoPath`, `PaperLib.SimpleGraph.isStraightLinePlanar_addParallelTwoPaths`: straight-line planarity permanence under parallel length-`2` path additions.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Straight-Line Coordinate Planarity and Elementary Edge Subdivision

`PaperLib.Topology.JordanCurve.PlanarGraph.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/Subdivision.lean) · 17 public theorems · 12 definitions · 1,032 lines

This module defines straight-line planar drawings (`PaperLib.SimpleGraph.HasStraightLineDrawing`) on simple graphs via affine straight-line topological planar drawings in `ℂ`, develops exact determinant and inner-product coordinate criteria for straight-line planarity in `ℝ × ℝ` and `ℚ × ℚ`, and proves permanence of straight-line and topological planarity under elementary edge subdivision under standard Lean axioms.

**Main definitions**

- `PaperLib.SimpleGraph.HasStraightLineDrawing`: existence of a straight-line planar drawing in `ℂ`.
- `PaperLib.SimpleGraph.pointOnOpenSegR`, `PaperLib.SimpleGraph.openSegDisjointR`: exact real determinant and inner-product criteria for open-segment incidence and disjointness.
- `PaperLib.SimpleGraph.denProdQ`, `PaperLib.SimpleGraph.scalePtQ`, `PaperLib.SimpleGraph.pointOnOpenSegQ`, `PaperLib.SimpleGraph.openSegDisjointQ`, `PaperLib.SimpleGraph.isRationalStraightLinePlanar`: computable rational coordinate planarity certificates.
- `PaperLib.SimpleGraph.subdivideEdgeGraph`, `PaperLib.SimpleGraph.subdivideEdgeGraphIso`: elementary edge subdivision on `Option V` and isomorphism with `_root_.SimpleGraph.subdivideEdge`.

**Main results**

- `PaperLib.SimpleGraph.HasStraightLineDrawing.isTopologicallyPlanar`, `PaperLib.SimpleGraph.HasStraightLineDrawing.mono`, `PaperLib.SimpleGraph.isStraightLinePlanar_iff_of_iso`: topological planarity, subgraph monotonicity, and graph-isomorphism invariance of straight-line drawings.
- `PaperLib.SimpleGraph.pointOnOpenSegR_iff_mem_openSegment`, `PaperLib.SimpleGraph.openSegDisjointR_iff_disjoint_openSegment`: equivalence with open segments in `ℂ`.
- `PaperLib.SimpleGraph.isStraightLinePlanar_of_realCoords`, `PaperLib.SimpleGraph.isTopologicallyPlanar_of_realCoords`, `PaperLib.SimpleGraph.isStraightLinePlanar_of_isRationalStraightLinePlanar`, `PaperLib.SimpleGraph.isTopologicallyPlanar_of_isRationalStraightLinePlanar`: straight-line and topological planarity from real and rational coordinates.
- `PaperLib.SimpleGraph.isStraightLinePlanar_subdivideEdge`, `PaperLib.SimpleGraph.isTopologicallyPlanar_subdivideEdge`, `PaperLib.SimpleGraph.isStraightLinePlanar_subdivideEdge_sumUnit`, `PaperLib.SimpleGraph.isTopologicallyPlanar_subdivideEdge_sumUnit`: planarity permanence under edge subdivision.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Circular-Neighborhood Planar Vertex Splitting

`PaperLib.Topology.JordanCurve.PlanarGraph.VertexSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PlanarGraph/VertexSplitting.lean) · 18 public theorems · 8 definitions · 1,480 lines

This module establishes degree bounds and topological planarity permanence under single-vertex circular-neighborhood splitting and simultaneous circular splitting across an independent set of vertices into vertices of degree at most `3` under standard Lean axioms.

**Main definitions**

- `PaperLib.SimpleGraph.splitVertexPathGraph`, `PaperLib.SimpleGraph.splitVertexListGraph`: splitting a single vertex `v` along a neighbor bijection or neighbor list into a path of vertices of degree at most `3`.
- `PaperLib.SimpleGraph.IsCircularRayOrder`, `PaperLib.SimpleGraph.MultiSplitVert`, `PaperLib.SimpleGraph.multiSplitIndepGraph`: circular ray-order predicate around `ν v` and simultaneous path-splitting of an independent set of vertices.

**Main results**

- `PaperLib.SimpleGraph.degree_splitVertexPathGraph_inl`, `PaperLib.SimpleGraph.degree_splitVertexPathGraph_inr_le_three`, `PaperLib.SimpleGraph.isTopologicallyPlanar_splitVertex_of_straightLinePlanar`, `PaperLib.SimpleGraph.isTopologicallyPlanar_splitVertex_list_of_straightLinePlanar`: degree bounds and topological planarity of single-vertex splitting.
- `PaperLib.SimpleGraph.isCircularRayOrder_of_length_le_three`, `PaperLib.SimpleGraph.isTopologicallyPlanar_multiSplitIndepGraph`: automatic circularity for at most `3` neighbors and simultaneous topological planarity of independent-set vertex splitting.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Mohar & Thomassen 2001](https://doi.org/10.56021/9780801866890), *Graphs on Surfaces*


### Simple Polygonal Interpolation of Jordan Curves

`PaperLib.Topology.JordanCurve.PolygonalInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/PolygonalInterpolation.lean) · 31 public theorems · 8 definitions · 1,056 lines

This module formalizes under standard Lean axioms the simple piecewise affine interpolation theorems of Boedihardjo and Geng (*Constr. Approx.* 42 (2015), 161–180) on `EuclideanSpace ℝ (Fin d)` and the circle Jordan parametrization API `EuclideanGeometry.IsJordanParam` on `AddCircle (1 : ℝ)`. Using an axis-aligned integer-grid affine separation functional (`EuclideanGeometry.gridBlock`, `EuclideanGeometry.gridCube`), we construct strict subdivisions of arbitrarily fine mesh whose piecewise linear interpolants are injective on `[a, b]` or `[a, b)`.

**Main declarations**

- `EuclideanGeometry.IsJordanParam`, `EuclideanGeometry.IsJordanParam.isEmbedding`, `EuclideanGeometry.IsJordanParam.isJordanCurve_range`, `EuclideanGeometry.exists_isJordanParam_of_isJordanCurve`, `EuclideanGeometry.IsJordanParam.injOn_Ico`, `EuclideanGeometry.isJordanParam_of_injOn_Ico`, `EuclideanGeometry.not_exists_isJordanParam_fin_one`: circle Jordan parametrizations and 1D obstruction.
- `EuclideanGeometry.gridBlock`, `EuclideanGeometry.gridCube`, `EuclideanGeometry.disjoint_segment_gridBlock_of_mem_gridCube`, `EuclideanGeometry.segment_inter_gridBlock_eq_left_of_mem_gridCube`, `EuclideanGeometry.segment_inter_gridBlock_eq_right_of_mem_gridCube`: integer grid blocks and separation.
- `EuclideanGeometry.exists_strictIntervalSubdivision_injOn_Icc_piecewiseLinear_avoid_gridBlock`, `EuclideanGeometry.exists_strictIntervalSubdivision_injOn_Icc_piecewiseLinear`, `EuclideanGeometry.exists_strictIntervalSubdivision_injOn_Ico_piecewiseLinear`, `EuclideanGeometry.IsJordanParam.exists_polygonal_isJordanParam`, `EuclideanGeometry.exists_polygonal_isJordanParam_unitCircle`: simple polygonal interpolation theorems.

**Literature-linked results**

- *theorem, close match* — Existence of injective piecewise-linear interpolants of simple arcs and Jordan curves in Euclidean space. (2 declarations; Moise 1977; Whyburn 1964)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*


### Planar Continua: Rectangle Crossing, Horizontal Chords, and Full Continua

`PaperLib.Topology.JordanCurve.RectangleCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/RectangleCrossing.lean) · 16 public theorems · 0 definitions · 452 lines

This module develops foundational topological and metric results for planar continua, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Continuum form of Maehara's rectangle crossing theorem**: compact connected subsets crossing opposite coordinate sides of a closed rectangle intersect (`ℝ × ℝ` and `ℂ`), proved via finite metric `r`-chains in preconnected sets and piecewise-linear interpolation inside the rectangle.
2. **Hopf's additive horizontal-chord lemma**: if a planar continuum meets its horizontal translate by `u + v` (`0 < u`, `0 < v`), then it meets its translate by `u` or by `v`.
3. **Filled-hull boundary and full-continuum API**: frontier containment in `K` for closed sets in locally connected spaces, preservation of compactness, connectedness, and `TopologicalSpace.IsContinuum` under `TauCeti.filledHull` in `ℂ`, and the characterization `filledHull K = K ↔ IsConnected Kᶜ` for compact subsets `K ⊆ ℂ`.

**Main results**

- `TauCeti.inter_nonempty_of_isCompact_isConnected_mem_Icc_prod_Icc`, `TauCeti.inter_nonempty_of_isCompact_isConnected_mem_Icc_reProdIm`: continuum forms of Maehara's rectangle crossing theorem in `ℝ × ℝ` and `ℂ`, with diagonal intersection and parallel-segment sharpness witnesses (`TauCeti.diagonal_antidiagonal_inter_nonempty_Icc_reProdIm`, `TauCeti.disjoint_parallel_vertical_segments_Icc_reProdIm`).
- `TauCeti.exists_mem_add_of_mem_add_add`, `TauCeti.exists_inter_translate_of_inter_add`: Hopf's additive horizontal-chord lemma in element and translate-intersection forms, with unit-circle and disconnected-pair witnesses (`TauCeti.exists_mem_add_unitSphere_one_one`, `TauCeti.not_exists_mem_add_pair_disconnected`).
- `TauCeti.frontier_filledHull_subset`, `TauCeti.isCompact_filledHull`, `TauCeti.isConnected_filledHull`, `TauCeti.isContinuum_filledHull`, `TauCeti.filledHull_eq_self_iff_isConnected_compl`: filled-hull boundary, compactness, connectedness, continuum preservation, and full-continuum characterization, with unit-circle and unit-disc witnesses (`TauCeti.isContinuum_filledHull_unitSphere`, `TauCeti.not_isConnected_compl_unitSphere`, `TauCeti.filledHull_closedUnitBall`).

**Literature-linked results**

- *theorem, exact match* — Maehara's continuum rectangle-crossing theorem in ℝ² and ℂ, horizontal-chord translate intersection, and characterization of full planar continua via filledHull. (5 declarations; Maehara 1984; Brouwer 1911; Whyburn 1964)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Maehara 1984](https://doi.org/10.1080/00029890.1984.11971517), *The Jordan Curve Theorem Via the Brouwer Fixed Point Theorem*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Topological Theta Curves: Definitions and Point-Set Structure

`PaperLib.Topology.JordanCurve.ThetaCurve.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/ThetaCurve/Basic.lean) · 47 public theorems · 3 definitions · 503 lines

A **theta triad** in a topological space `X` consists of three injective paths `γ₁, γ₂, γ₃ : Path p q` joining the same endpoints `p` and `q` whose traces intersect pairwise solely at `{p, q}`. Their union `thetaSet γ₁ γ₂ γ₃ = Set.range γ₁ ∪ Set.range γ₂ ∪ Set.range γ₃` is a **theta curve** (`TauCeti.IsThetaCurve`): the simplest compact locally connected topological graph of nontrivial cycle rank beyond a single simple closed curve.

**Main declarations**

- `TauCeti.IsThetaTriad`, `TauCeti.isThetaTriad_def`, `TauCeti.isThetaTriad_iff`: predicate for three injective paths `γ₁, γ₂, γ₃ : Path p q` meeting pairwise purely at `{p, q}`.
- `TauCeti.thetaSet`, `TauCeti.thetaSet_def`, `TauCeti.mem_thetaSet_iff`: the union trace `Set.range γ₁ ∪ Set.range γ₂ ∪ Set.range γ₃` of three paths.
- `TauCeti.IsThetaCurve`, `TauCeti.isThetaCurve_def`, `TauCeti.isThetaCurve_iff`: predicate for subsets realizable as the trace of a theta triad.
- `TauCeti.IsThetaTriad.ne_endpoints`, `TauCeti.IsThetaTriad.isThetaCurve`, `TauCeti.IsThetaTriad.symm₁₂`, `TauCeti.IsThetaTriad.symm₂₃`, `TauCeti.IsThetaTriad.symm₁₃`, `TauCeti.IsThetaTriad.rotate`, `TauCeti.IsThetaTriad.symm`, `TauCeti.thetaSet_comm₁₂`, `TauCeti.thetaSet_comm₂₃`, `TauCeti.thetaSet_comm₁₃`, `TauCeti.thetaSet_rotate`, `TauCeti.thetaSet_symm`, `TauCeti.range_left_subset_thetaSet`, `TauCeti.range_mid_subset_thetaSet`, `TauCeti.range_right_subset_thetaSet`, `TauCeti.IsThetaTriad.map_homeomorph`, `TauCeti.IsThetaTriad.map_of_injOn`, `TauCeti.IsThetaCurve.image_homeomorph`, `TauCeti.isThetaCurve_image_homeomorph_iff`, `TauCeti.IsThetaCurve.image`: symmetry, reversal, homeomorphism invariance, and continuous-injection permanence.
- `TauCeti.IsThetaCurve.isCompact`, `TauCeti.IsThetaCurve.isClosed`, `TauCeti.IsThetaCurve.isPathConnected`, `TauCeti.IsThetaCurve.isConnected`, `TauCeti.IsThetaCurve.nonempty`, `TauCeti.IsThetaCurve.locallyConnectedSpace`: point-set properties of theta curves.
- `TauCeti.IsThetaTriad.isJordanCurve_union_left`, `TauCeti.IsThetaTriad.isJordanCurve_union_mid`, `TauCeti.IsThetaTriad.isJordanCurve_union_right`, `TauCeti.IsThetaTriad.union_inter_union_eq_range`: constituent Jordan curves and their intersection along a shared arc.
- `TauCeti.IsThetaTriad.thetaSet_sdiff_endpoints_eq_union`, `TauCeti.IsThetaTriad.disjoint_image_Ioo_left_union`, `TauCeti.IsThetaTriad.disjoint_image_Ioo_mid_union`, `TauCeti.IsThetaTriad.disjoint_image_Ioo_right_union`, `TauCeti.IsThetaTriad.disjoint_image_Ioo_left_mid`, `TauCeti.IsThetaTriad.disjoint_image_Ioo_mid_right`, `TauCeti.IsThetaTriad.disjoint_image_Ioo_left_right`, `TauCeti.IsThetaTriad.isOpen_preimage_image_Ioo_left`, `TauCeti.IsThetaTriad.isOpen_preimage_image_Ioo_mid`, `TauCeti.IsThetaTriad.isOpen_preimage_image_Ioo_right`, `TauCeti.IsThetaCurve.not_isJordanCurve`: open-arc partition, arc-interior disjointness, relative openness, and topological distinction from `TauCeti.IsJordanCurve`.

**Literature-linked results**

- *theorem, exact match* — Each pair of arcs in a theta triad forms a Jordan curve, and no theta curve is itself a Jordan curve. (4 declarations; Whyburn 1964; Moise 1977)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*


### Connected-Component Open Covers and the Planar Crosscut Domain-Splitting Theorem

`PaperLib.Topology.JordanCurve.ThetaCurve.Crosscut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/ThetaCurve/Crosscut.lean) · 11 public theorems · 0 definitions · 344 lines

This module provides two general topological open-cover lemmas characterizing the connected components and component count of a subspace covered by pairwise disjoint open connected subsets, and proves the **Planar Crosscut Domain-Splitting Theorem** for planar theta triads.

**Main declarations**

- `TauCeti.connectedComponentIn_eq_of_isOpen_cover`, `TauCeti.natCard_connectedComponents_subtype_eq_of_isOpen_cover`: connected-component identification (for arbitrary index types) and cardinality count (for finite index types) for a subspace covered by pairwise disjoint open connected sets.
- `TauCeti.IsThetaTriad.filledHull_eq_union_of_crosscut`, `TauCeti.IsThetaTriad.disjoint_inside_of_crosscut`, `TauCeti.IsThetaTriad.inside_sdiff_range_eq_union_of_crosscut`, `TauCeti.IsThetaTriad.inside_eq_union_of_crosscut`, `TauCeti.IsThetaTriad.frontier_inside_left_of_crosscut`, `TauCeti.IsThetaTriad.frontier_inside_right_of_crosscut`, `TauCeti.IsThetaTriad.connectedComponentIn_inside_sdiff_eq_left_of_crosscut`, `TauCeti.IsThetaTriad.connectedComponentIn_inside_sdiff_eq_right_of_crosscut`, `TauCeti.IsThetaTriad.natCard_connectedComponents_inside_sdiff_eq_two_of_crosscut`: the Planar Crosscut Domain-Splitting Theorem.

**Literature-linked results**

- *theorem, exact match* — Planar crosscut theorem: an interior arc joining two boundary points of a Jordan domain splits it into exactly two disjoint Jordan domains. (4 declarations; Whyburn 1964; Moise 1977)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*


### The Planar Theta-Curve Theorem, Kuratowski Three-Pole Obstruction, and Concrete Witnesses

`PaperLib.Topology.JordanCurve.ThetaCurve.Planar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/ThetaCurve/Planar.lean) · 25 public theorems · 3 definitions · 584 lines

This module proves the **Planar Theta-Curve Theorem** for topological theta triads and theta curves in `ℂ`, derives the three-pole closure obstruction underlying Kuratowski's `K₃,₃` non-planarity theorem, and exhibits concrete `[Nontrivial]` positive and negative planar witnesses.

**Main declarations**

- `TauCeti.IsThetaTriad.thetaSet_subset_filledHull_left_right_iff`, `TauCeti.IsThetaTriad.thetaSet_subset_filledHull_left_mid_iff`, `TauCeti.IsThetaTriad.thetaSet_subset_filledHull_mid_right_iff`, `TauCeti.IsThetaTriad.not_crosscut_left_right_and_left_mid`, `TauCeti.IsThetaTriad.not_crosscut_left_right_and_mid_right`, `TauCeti.IsThetaTriad.not_crosscut_left_mid_and_mid_right`, `TauCeti.IsThetaTriad.crosscut_trichotomy`: filled-hull enclosure characterizations, mutual exclusivity, and crosscut trichotomy for planar theta triads.
- `TauCeti.IsThetaTriad.filledHull_thetaSet_eq_of_crosscut_left_right`, `TauCeti.IsThetaTriad.filledHull_thetaSet_eq_of_crosscut_left_mid`, `TauCeti.IsThetaTriad.filledHull_thetaSet_eq_of_crosscut_mid_right`, `TauCeti.IsThetaTriad.compl_thetaSet_eq_union_of_crosscut_left_right`: filled-hull and complement identities in the interior-crosscut configuration.
- `TauCeti.IsThetaTriad.natCard_connectedComponents_compl_thetaSet`, `TauCeti.IsThetaCurve.natCard_connectedComponents_compl_eq_three`, `TauCeti.IsThetaTriad.frontier_connectedComponentIn_compl_thetaSet_eq`, `TauCeti.IsThetaTriad.exists_notMem_closure_connectedComponentIn_compl_of_mem_open_arcs`, `TauCeti.IsThetaTriad.not_all_open_arcs_inter_closure_connectedComponentIn_compl`: the Planar Theta-Curve Theorem, frontier classification, and Kuratowski three-pole obstruction.
- `TauCeti.standardThetaUpper`, `TauCeti.standardThetaUpper_def`, `TauCeti.standardThetaUpper_apply`, `TauCeti.standardThetaMid`, `TauCeti.standardThetaMid_def`, `TauCeti.standardThetaMid_apply`, `TauCeti.standardThetaLower`, `TauCeti.standardThetaLower_def`, `TauCeti.standardThetaLower_apply`, `TauCeti.isThetaTriad_standardTheta`, `TauCeti.isThetaCurve_standardThetaSet`, `TauCeti.not_isThetaCurve_unitSphere`: concrete positive and negative planar witnesses.

**Literature-linked results**

- *theorem, exact match* — Three-component separation theorem for planar theta curves, exact frontier identification, and the three-pole closure obstruction underlying K_{3,3} non-planarity. (4 declarations; Whyburn 1964; Moise 1977; Kuratowski 1930)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Kuratowski 1930](https://doi.org/10.4064/fm-15-1-271-283), *Sur le problème des courbes gauches en Topologie*


### Whyburn Separating Domains and Dyadic Frontier Stratification

`PaperLib.Topology.JordanCurve.WhyburnDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/WhyburnDomain.lean) · 8 public theorems · 4 definitions · 733 lines

Constructs the simply connected separating domain with connected frontier and local dyadic segment stratification for Whyburn's planar separation theorem (G. T. Whyburn, *Topological Analysis*, Princeton University Press, 1964, Chapter II, p. 34) under standard Lean axioms.

**Main declarations**

- `PlanarSeparation.dyadicHSeg`, `PlanarSeparation.dyadicVSeg`, `PlanarSeparation.isConnected_compl_of_isCompact_of_isTotallyDisconnected`
- `PlanarSeparation.isConnected_frontier_of_isOpen_of_compl_closure`, `PlanarSeparation.isSimplyConnected_of_isOpen_of_isConnected_compl_closure`, `PlanarSeparation.exists_whyburnDomain`

**Literature-linked results**

- *theorem, exact match* — Non-separation of ℂ by compact totally disconnected sets and existence of Whyburn's simply connected dyadic-stratified separating domain. (4 declarations; Whyburn 1964)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*


### Whyburn's Planar Jordan Separation Theorem

`PaperLib.Topology.JordanCurve.WhyburnSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/JordanCurve/WhyburnSeparation.lean) · 6 public theorems · 0 definitions · 844 lines

Completes Whyburn's planar separation theorem under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). Building on `PlanarSeparation.exists_whyburnDomain`, we prove Janiszewski's continuum boundary bumping principle, local connectedness of the dyadic-stratified frontier `∂Ω`, and—via Carathéodory's boundary correspondence theorem and harmonic-conformal boundary arc non-constancy—that `∂Ω` is a planar Jordan curve.

**Main results**

- `PlanarSeparation.nonempty_connectedComponentIn_inter_frontier`: continuum boundary bumping in compact Hausdorff spaces.
- `PlanarSeparation.locallyConnectedSpace_of_dyadicStratification`: local connectedness of planar continua whose complement of a compact totally disconnected locus is locally dyadic-stratified.
- `PlanarSeparation.isJordanCurve_frontier_of_compl_closure_eq`: Torhorst–Carathéodory Jordan frontier criterion for bounded simply connected planar domains.
- `PlanarSeparation.exists_isJordanCurve_separates_of_totallyDisconnected_inter`: Whyburn's planar separation theorem for a compact set and a closed set with totally disconnected intersection.
- `PlanarSeparation.not_exists_isJordanCurve_separates_disjoint_circle_and_diameter`, `PlanarSeparation.exists_isJordanCurve_separates_circle_and_diameter`: non-disjointness necessity and boundary-crossing witness for the unit circle and a diameter segment.

**Literature-linked results**

- *theorem, exact match* — Continuum boundary-bumping lemma, local connectedness of dyadic-stratified frontiers, Torhorst-style Jordan-curve frontier criterion, and Whyburn's separation theorem. (4 declarations; Whyburn 1964)

**Sources**: [Whyburn 1964](https://doi.org/10.1515/9781400879335), *Topological Analysis*


