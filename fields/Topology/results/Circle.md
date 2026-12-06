# Circle

Area `PaperLib.Topology.Circle` of DeepMind's PaperLib: 5 modules, 346 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bruschlinsky` | 108 | Free Homotopy Cohomotopy Groups, Phase Lifts, and Eilenberg's Criterion |
| `Classification` | 11 | Topological Classification of Closed Connected One-Manifolds |
| `FixedPoint` | 63 | Disc Extension, Coincidence and Fixed-Point Theorems, and Equivariant Parity on the Circle |
| `Geodesic` | 76 | Intrinsic Geodesic Distance, Cyclic Order, and Pair Separation on the Circle |
| `MapDegree` | 88 | Mapping Degree, Pontryagin Characters, and Homotopy Classification of Circle Self-Maps |

### Free Homotopy Cohomotopy Groups, Phase Lifts, and Eilenberg's Criterion

`PaperLib.Topology.Circle.Bruschlinsky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Circle/Bruschlinsky.lean) · 108 public theorems · 18 definitions · 938 lines

For topological spaces `X` and `Y`, free homotopy `ContinuousMap.Homotopic` is an equivalence relation on `C(X, Y)` whose quotient `ContinuousMap.Homotopic.Quotient X Y` represents `[X, Y]`. When `G` is a topological group, pointwise operations endow `ContinuousMap.Homotopic.Quotient X G` with a group (or commutative group) structure contravariantly functorial in `X`, homotopy equivalences `X ≃ₕ X'` induce group isomorphisms, and `[X, Y]` is a subsingleton whenever `X` is contractible and `Y` is path-connected.

**Main declarations**

- `ContinuousMap.Homotopy.mul`, `ContinuousMap.Homotopy.inv`, `ContinuousMap.Homotopy.div`, `ContinuousMap.Homotopy.pow`, `ContinuousMap.Homotopy.zpow`, `ContinuousMap.Homotopic.mul`, `ContinuousMap.Homotopic.inv`, `ContinuousMap.Homotopic.div`, `ContinuousMap.Homotopic.pow`, `ContinuousMap.Homotopic.zpow`: pointwise algebraic operations on homotopies and free homotopy.
- `ContinuousMap.Homotopic.setoid`, `ContinuousMap.Homotopic.Quotient`, `ContinuousMap.Homotopic.Quotient.mk`, `ContinuousMap.Homotopic.Quotient.compLeft`, `ContinuousMap.Homotopic.Quotient.compRight`: free homotopy quotient `[X, Y]` and functoriality.
- `ContinuousMap.HomotopyEquiv.homotopicQuotientEquivLeft`, `ContinuousMap.HomotopyEquiv.homotopicQuotientEquivRight`, `ContinuousMap.HomotopyEquiv.homotopicQuotientMulEquivLeft`: bijections and group isomorphisms induced by homotopy equivalences.
- `ContinuousMap.Homotopic.Quotient.instGroup`, `ContinuousMap.Homotopic.Quotient.instCommGroup`, `ContinuousMap.Homotopic.Quotient.mkMulHom`, `ContinuousMap.Homotopic.Quotient.precompMulHom`, `ContinuousMap.Homotopic.Quotient.instSubsingletonOfContractibleSpace`: cohomotopy group structure, functorial homomorphisms, and contractible-domain vanishing.
- `ContinuousMap.HasPhaseLift`, `ContinuousMap.HasPhaseLift.phaseLift`, `ContinuousMap.Homotopic.hasPhaseLift_iff`, `ContinuousMap.exists_int_forall_eq_add_of_exp_comp_eq`, `ContinuousMap.hasPhaseLift_of_mapsTo_slitPlane`, `ContinuousMap.hasPhaseLift_of_forall_ne`, `ContinuousMap.homotopic_circle_of_forall_ne_neg`: phase lifts and antipodal-free homotopy.
- `ContinuousMap.hasPhaseLift_iff_nullhomotopic`, `ContinuousMap.hasPhaseLift_iff_homotopic_one`, `ContinuousMap.hasPhaseLift_iff_hasContinuousLogOn`, `ContinuousMap.hasPhaseLift_tfae`, `Circle.expPostcompHom`, `Circle.range_expPostcompHom`: Eilenberg's criterion and exactness.
- `ContinuousMap.hasPhaseLift_of_simplyConnectedSpace`, `ContinuousMap.Homotopic.Quotient.instSubsingletonCircleOfSimplyConnectedSpace`, `ContinuousMap.exists_hasPhaseLift_circle`, `ContinuousMap.not_hasPhaseLift_id_circle`, `ContinuousMap.exists_not_hasPhaseLift_circle`, `ContinuousMap.Homotopic.Quotient.instNontrivialCircle`: simply connected vanishing and non-vacuity / non-triviality witnesses on `Circle`.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Bruschlinsky 1934](https://doi.org/10.1007/bf01449153), *Stetige Abbildungen und Bettische Gruppen der Dimensionszahlen 1 und 3*; [Eilenberg 1936](https://doi.org/10.4064/fm-26-1-61-112), *Transformations continues en circonférence et la topologie du plan*


### Topological Classification of Closed Connected One-Manifolds

`PaperLib.Topology.Circle.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Circle/Classification.lean) · 11 public theorems · 1 definitions · 1,460 lines

Under standard Lean axioms, topological classification of closed connected `1`-manifolds (with no smoothness, Riemannian metric, or second-countability assumptions), together with homological recognition of `Circle` among compact Hausdorff `1`-manifolds and sharpness counterexamples:

1. **Open-arc cover and closed connected `1`-manifold classification**: Following Gale's finite open-arc gluing proof, any two overlapping open embeddings `e₁, e₂ : ℝ → M` into a Hausdorff space `M` have union either equal to the range of a single open embedding `ℝ → M` or homeomorphic to `Circle`. By induction on the size of a finite open cover of a compact connected Hausdorff space `M` by open arcs, every compact connected Hausdorff space covered by open embeddings `ℝ → M`—and in particular every compact connected Hausdorff `[ChartedSpace ℝ M]`, every `[ChartedSpace E M]` with `Module.finrank ℝ E = 1`, and every `[ChartedSpace (EuclideanSpace ℝ (Fin 1)) M]`—is homeomorphic to `Circle` (and to `Metric.sphere (0 : EuclideanSpace ℝ (Fin 2)) 1`).
2. **Integral homology `1`-sphere recognition**: For `1 ≤ d`, any topological space `X : Type` satisfying `IsHomologySphere ℤ d X` has trivial zeroth homotopy `Unique (ZerothHomotopy X)` and is therefore path-connected and connected. Consequently, every compact Hausdorff `1`-manifold `M : Type` with `IsHomologySphere ℤ 1 M` (without assuming connectedness in advance) is homeomorphic to `Circle`, yielding the equivalence `Nonempty (M ≃ₜ Circle) ↔ IsHomologySphere ℤ 1 M`.
3. **Positive witness and sharpness counterexamples**: `Circle` satisfies `IsHomologySphere R 1 Circle` for every commutative ring `R : Type`, whereas `ℝ` (non-compact) and `Circle ⊕ Circle` (disconnected) are Hausdorff `1`-manifolds not homeomorphic to `Circle`.

**Main declarations**

- `TopologicalSpace.homeomorph_circle_of_compact_connected_openArcCover`: classification of compact connected Hausdorff spaces covered by open embeddings `ℝ → M`.
- `TopologicalSpace.homeomorph_circle_of_compact_connected_chart_real`: classification for `[ChartedSpace ℝ M]`.
- `TopologicalSpace.homeomorph_circle_of_compact_connected_finrank_one`: classification for `[ChartedSpace E M]` with `Module.finrank ℝ E = 1`.
- `TopologicalSpace.homeomorph_circle_of_compact_connected_oneManifold`: classification for `[ChartedSpace (EuclideanSpace ℝ (Fin 1)) M]`.
- `TopologicalSpace.homeomorph_sphereOne_of_compact_connected_oneManifold`: Euclidean unit circle form of the classification theorem.
- `TopologicalSpace.connectedSpace_of_isHomologySphere`: connectedness of positive-dimensional integral homology spheres.
- `TopologicalSpace.homeomorph_circle_of_isHomologySphere_one`: recognition of `Circle` among compact Hausdorff `1`-manifolds by integral homology.
- `TopologicalSpace.homeomorph_circle_iff_isHomologySphere_one`: biconditional characterization of `Circle` among compact Hausdorff `1`-manifolds.
- `TopologicalSpace.isHomologySphere_circle`: positive witness that `Circle` is an `R`-homology `1`-sphere.
- `TopologicalSpace.not_nonempty_homeomorph_real_circle`, `TopologicalSpace.not_nonempty_homeomorph_sum_circle_circle`, `TopologicalSpace.not_isHomologySphere_sum_circle_circle`: sharpness counterexamples.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; Munkres 2000, *Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Gale 1987](https://doi.org/10.1080/00029890.1987.12000613), *The Classification of 1-Manifolds: A Take-Home Exam*


### Disc Extension, Coincidence and Fixed-Point Theorems, and Equivariant Parity on the Circle

`PaperLib.Topology.Circle.FixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Circle/FixedPoint.lean) · 63 public theorems · 4 definitions · 914 lines

Combining Eilenberg's global phase-lifting criterion (`PaperLib.Topology.Circle.Bruschlinsky`) with the Hopf–Brouwer degree classification (`PaperLib.Topology.Circle.MapDegree`) identifies the Bruschlinsky cohomotopy group `[Circle, Circle]` canonically with `Multiplicative ℤ` and yields classical extension, zero-finding, coincidence, fixed-point, equivariant congruence, and antipodal covering theorems on the complex unit circle `Circle`:

1. **Bruschlinsky isomorphism, closed-disc extension, and Poincaré–Bohl interior zeros**: `Circle.bruschlinskyMulEquivInt` identifies `ContinuousMap.Homotopic.Quotient Circle Circle` with `Multiplicative ℤ` (`[f] ↦ f.circleDegree`, `n ↦ [z ↦ z ^ n]`). The five-way equivalence `ContinuousMap.circleDegree_eq_zero_tfae` equates `f.circleDegree = 0`, nullhomotopy, continuous real phase lift, global continuous complex logarithm, and continuous extension across `Metric.closedBall (0 : ℂ) 1`, ruling out disc retractions (`Circle.not_exists_retraction_closedBall`) and yielding the topological Poincaré–Bohl interior-zero theorem (`Circle.exists_mem_ball_eq_zero_of_boundaryDirection_circleDegree_ne_zero`).
2. **Surjectivity, Lefschetz coincidence/fixed-point theorems, and orientation reversal**: nonzero degree forces surjectivity (`ContinuousMap.surjective_of_circleDegree_ne_zero`), while `Circle.oscillatingZeroDegMap` (`z ↦ exp (i π Im z)`) is a nullhomotopic degree-zero surjection. Distinct degrees force coincidences and antipodal coincidences (`ContinuousMap.exists_eq_of_circleDegree_ne`, `ContinuousMap.exists_eq_neg_of_circleDegree_ne`), `f.circleDegree ≠ 1` forces fixed and antipodal points (`ContinuousMap.exists_fixedPt_of_circleDegree_ne_one`), and every orientation-reversing self-homeomorphism (`Homeomorph.circleOrientationHom h = -1`) fixes **exactly two** distinct points (`Homeomorph.exists_ne_setOf_eq_pair_of_circleOrientationHom_eq_neg_one`, `Homeomorph.ncard_fixedPoints_of_circleOrientationHom_eq_neg_one`).
3. **Cyclic equivariance congruence, antipodal parity, and Lusternik–Schnirelmann coverings**: if `f (ζ_k * z) = ζ_k ^ m * f z` for `ζ_k = Circle.exp (2 * π / k)` (`1 ≤ k`), then `f.circleDegree ≡ m [ZMOD k]` (`ContinuousMap.circleDegree_modEq_of_mul_exp_eq`), and `ζ_k`-invariant maps factor uniquely through `Circle.zpowContinuousMap k`. Odd maps have odd nonzero degree, are surjective, and are not nullhomotopic; even maps have even degree and factor uniquely through `z ↦ z ^ 2`. Finally, we establish the one-dimensional Borsuk–Ulam theorem (`Circle.exists_apply_neg_eq`, `Circle.exists_eq_zero_of_odd`), the two-set closed Lusternik–Schnirelmann theorem (`Circle.exists_antipodal_mem_of_closed_cover`), and sharpness at three closed sets via `Circle.threeArcCover`.

**Main declarations**

- `Circle.bruschlinskyMulEquivInt`, `ContinuousMap.circleDegree_eq_zero_tfae`, `Circle.not_exists_retraction_closedBall`, `Circle.boundaryDirection`, `Circle.exists_mem_ball_eq_zero_of_boundaryDirection_circleDegree_ne_zero`.
- `ContinuousMap.surjective_of_circleDegree_ne_zero`, `Circle.oscillatingZeroDegMap`, `ContinuousMap.exists_eq_of_circleDegree_ne`, `ContinuousMap.exists_eq_neg_of_circleDegree_ne`, `ContinuousMap.exists_fixedPt_of_circleDegree_ne_one`, `Homeomorph.exists_ne_setOf_eq_pair_of_circleOrientationHom_eq_neg_one`, `Homeomorph.ncard_fixedPoints_of_circleOrientationHom_eq_neg_one`.
- `ContinuousMap.circleDegree_modEq_of_mul_exp_eq`, `ContinuousMap.existsUnique_comp_zpowContinuousMap_of_mul_exp_eq`, `ContinuousMap.odd_circleDegree_of_map_neg`, `ContinuousMap.even_circleDegree_of_map_neg_eq`, `Circle.exists_apply_neg_eq`, `Circle.exists_eq_zero_of_odd`, `Circle.exists_antipodal_mem_of_closed_cover`, `Circle.threeArcCover`.

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Bruschlinsky 1934](https://doi.org/10.1007/bf01449153), *Stetige Abbildungen und Bettische Gruppen der Dimensionszahlen 1 und 3*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*; [Eilenberg 1936](https://doi.org/10.4064/fm-26-1-61-112), *Transformations continues en circonférence et la topologie du plan*


### Intrinsic Geodesic Distance, Cyclic Order, and Pair Separation on the Circle

`PaperLib.Topology.Circle.Geodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Circle/Geodesic.lean) · 76 public theorems · 3 definitions · 935 lines

This module develops three foundational structures on the complex unit circle `Circle`:

1. **Intrinsic shortest-arc geodesic distance (`Circle.geodesicDist`)**: defined as the shorter of the two oriented arc lengths `min (Circle.angleDiff x y) (Circle.angleDiff y x)`, taking values in `[0, π]`. We establish its metric axioms (reflexivity, symmetry, positivity, triangle inequality), invariance under rotations, inversion, and antipodal negation, its principal-value argument formula `|Complex.arg ((y * x⁻¹ : Circle) : ℂ)|`, its characterization of antipodal pairs (`geodesicDist x y = π ↔ x = -y`), joint continuity, and identification of open geodesic balls with `Circle.centeredArc` and its translates.
2. **Exact chord–geodesic formulas and sharp bi-Lipschitz equivalence**: the ambient Euclidean chord metric `dist x y` and intrinsic geodesic distance satisfy `dist x y = 2 * Real.sin (geodesicDist x y / 2)` and `geodesicDist x y = 2 * Real.arcsin (dist x y / 2)`, yielding the global bi-Lipschitz bounds `2 / π * geodesicDist x y ≤ dist x y ≤ geodesicDist x y` (equivalently `geodesicDist x y ≤ π / 2 * dist x y`) with sharp equality characterizations (`x = y` for the upper chord bound and `x = y ∨ x = -y` for Jordan's lower chord bound).
3. **Counterclockwise strict cyclic order (`Circle.IsStrictCyclicTriple`) and pair separation (`Circle.Separates`)**: defined geometrically via membership in the open counterclockwise arc `Circle.path x z '' Set.Ioo 0 1`, characterized equivalently by strict inequalities and additive cocycle identities for `Circle.angleDiff` (`Circle.isStrictCyclicTriple_tfae`), shown to satisfy Huntington's strict cyclic order axioms (distinctness, cyclic rotation, asymmetry, transitivity, and totality on pairwise distinct triples) together with group symmetries, and bridged to point-set topology via `Separates a b c d ↔ ¬ JoinedIn ({a, b}ᶜ) c d` and `Separates a b c d ↔ connectedComponentIn ({a, b}ᶜ) c ≠ connectedComponentIn ({a, b}ᶜ) d`.

**Main declarations**

- `Circle.geodesicDist`, `Circle.geodesicDist_def`, `Circle.geodesicDist_eq_abs_arg_div`, `Circle.geodesicDist_eq_pi_iff`, `Circle.geodesicDist_triangle`, `Circle.continuous_geodesicDist`, `Circle.setOf_geodesicDist_one_lt_eq_centeredArc`, `Circle.setOf_geodesicDist_lt_eq_mul_image_centeredArc`, `Circle.isOpen_setOf_geodesicDist_lt`: intrinsic shortest-arc geodesic metric and open geodesic balls on `Circle`.
- `Circle.dist_eq_two_mul_sin_geodesicDist_div_two`, `Circle.geodesicDist_eq_two_mul_arcsin_dist_div_two`, `Circle.dist_le_geodesicDist`, `Circle.geodesicDist_le_pi_div_two_mul_dist`, `Circle.two_div_pi_mul_geodesicDist_le_dist`, `Circle.dist_eq_geodesicDist_iff`, `Circle.geodesicDist_eq_pi_div_two_mul_dist_iff`: exact chord–geodesic conversion formulas and sharp bi-Lipschitz bounds.
- `Circle.IsStrictCyclicTriple`, `Circle.isStrictCyclicTriple_iff`, `Circle.isStrictCyclicTriple_iff_angleDiff_lt`, `Circle.isStrictCyclicTriple_iff_angleDiff_add`, `Circle.isStrictCyclicTriple_iff_angleDiff_sum_eq_two_pi`, `Circle.isStrictCyclicTriple_tfae`, `Circle.IsStrictCyclicTriple.rotate`, `Circle.IsStrictCyclicTriple.asymm`, `Circle.IsStrictCyclicTriple.trans`, `Circle.isStrictCyclicTriple_or_swap_of_ne`: counterclockwise strict cyclic order and Huntington's axioms.
- `Circle.Separates`, `Circle.separates_iff`, `Circle.separates_comm`, `Circle.connectedComponentIn_compl_pair_eq_of_mem_path_Ioo`, `Circle.separates_iff_not_joinedIn_compl_pair`, `Circle.separates_iff_connectedComponentIn_compl_pair_ne`: cyclic pair separation and its topological equivalences in `({a, b} : Set Circle)ᶜ`.
- `Circle.isStrictCyclicTriple_one_exp_pi_div_two_neg_one`, `Circle.not_isStrictCyclicTriple_one_neg_one_exp_pi_div_two`, `Circle.separates_one_neg_one_exp_pi_div_two_exp_neg_pi_div_two`, `Circle.not_separates_one_exp_pi_div_two_neg_one_exp_neg_pi_div_two`: explicit positive and negative witnesses at `1`, `exp (π / 2)`, `-1`, `exp (-π / 2)`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; Munkres 2000, *Topology*


### Mapping Degree, Pontryagin Characters, and Homotopy Classification of Circle Self-Maps

`PaperLib.Topology.Circle.MapDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Circle/MapDegree.lean) · 88 public theorems · 9 definitions · 932 lines

Every continuous self-map `f : C(Circle, Circle)` of the complex unit circle `Circle` lifts along the universal covering map `Circle.exp : ℝ → Circle` (`t ↦ e^{i t}`) to a continuous angle function `F : ℝ → ℝ` (`ContinuousMap.IsCircleLift f F`), unique up to addition of a constant integer multiple of `2π`. Over a single period `2π`, any continuous lift shifts by `2π` times an integer `ContinuousMap.circleDegree f : ℤ`, equal to the loop degree `Circle.degree` of the pushed-forward generator `Circle.expLoop.map f.continuous`.

**Main declarations**

- `Circle.zpowContinuousMap`, `Circle.zpowContinuousMonoidHom`, `Circle.conjHomeomorph`: integer power continuous maps, continuous characters, and complex-conjugation homeomorphism on `Circle`.
- `Circle.continuousMonoidHomMulEquivInt`, `Circle.pontryaginDualMulEquivInt`: canonical group isomorphisms identifying `ContinuousMonoidHom Circle Circle` and `PontryaginDual Circle` with `Multiplicative ℤ`.
- `ContinuousMap.IsCircleLift`, `ContinuousMap.exists_isCircleLift`, `ContinuousMap.IsCircleLift.exists_int_forall_eq_add`: continuous angle lifts along `Circle.exp` and their uniqueness up to `2πℤ`.
- `ContinuousMap.circleDegree`, `ContinuousMap.circleDegreeMonoidHom`, `ContinuousMap.IsCircleLift.add_two_pi`, `ContinuousMap.IsCircleLift.add_int_mul_two_pi`, `ContinuousMap.IsCircleLift.periodic_sub_mul`: mapping degree of `f : C(Circle, Circle)`, quasi-periodicity of lifts, and additivity under pointwise multiplication.
- `ContinuousMap.degree_map_eq_circleDegree_mul`, `ContinuousMap.circleDegree_toCircle`: compatibility of `ContinuousMap.circleDegree` with `Circle.degree` and `Path.toCircle`.
- `ContinuousMap.homotopic_zpowContinuousMap_circleDegree`, `ContinuousMap.circleDegree_eq_of_homotopic`, `ContinuousMap.homotopic_iff_circleDegree_eq`, `ContinuousMap.existsUnique_homotopic_zpowContinuousMap`: Hopf–Brouwer degree classification of continuous self-maps of `Circle` up to homotopy.
- `Homeomorph.circleOrientationHom`, `Homeomorph.circleOrientationHom_surjective`, `Homeomorph.homotopic_iff_circleOrientationHom_eq`, `Homeomorph.injective_of_isCircleLift`, `Homeomorph.circleOrientationHom_eq_one_iff_strictMono`, `Homeomorph.circleOrientationHom_eq_neg_one_iff_strictAnti`: orientation sign homomorphism on `Circle ≃ₜ Circle`, homotopy classification, and order-theoretic characterization of lifts.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


