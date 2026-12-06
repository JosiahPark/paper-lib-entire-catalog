# Euclidean Configuration

Area `PaperLib.MeasureTheory.EuclideanConfiguration` of DeepMind's PaperLib: 5 modules, 82 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 15 | Rigidity Bridges, Base Cases, and Sharpness Witnesses for Euclidean Configurations |
| `Defs` | 40 | Upper Lebesgue Cube Density and Euclidean Configuration Predicates |
| `IosevichLiu` | 2 | Iosevich–Liu Equilateral-Triangle Dimension Threshold Theorem |
| `Maga` | 5 | Keleti–Maga Full-Dimensional Pattern Avoidance Theorems |
| `OuTaylorTree` | 20 | Ou–Taylor Pinned Tree Edge-Length Dimension Threshold Theorem |

### Rigidity Bridges, Base Cases, and Sharpness Witnesses for Euclidean Configurations

`PaperLib.MeasureTheory.EuclideanConfiguration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/EuclideanConfiguration/Basic.lean) · 15 public theorems · 1 definitions · 593 lines

Standard Lean axioms structural equivalences, unconditional base cases, positive Euclidean ball witnesses, and hypothesis-sharpness counterexamples for point configurations in subsets of $\mathbb{R}^d$ of positive upper Lebesgue density or prescribed Hausdorff dimension.

**Main declarations**

- **Closure and rigidity bridges**: `MeasureTheory.HasPositiveUpperLebesgueDensity.closure`, `EuclideanGeometry.isEuclideanCongruent_iff_areCongruent`, `EuclideanGeometry.similar_iff_exists_isometryEquiv_smul`, `EuclideanGeometry.containsSimilarTriangle_iff_exists_isometryEquiv_smul`, `EuclideanGeometry.containsSimilarTriangle_of_dist_eq_one_iff`.
- **Unconditional base cases and positive ball witnesses**: `MeasureTheory.ziegler_singleton_base`, `EuclideanGeometry.exists_compact_full_dimH_avoiding_parallelogram_zero`, `EuclideanGeometry.dimH_closedBall_euclidean`, `EuclideanGeometry.containsNonDegenerateParallelogram_closedBall`, `EuclideanGeometry.containsEquilateralTriangle_closedBall`.
- **Hypothesis-sharpness counterexamples**: `MeasureTheory.periodicHalfIntervals`, `MeasureTheory.hasPositiveUpperLebesgueDensity_periodicHalfIntervals`, `MeasureTheory.not_exists_large_scale_congruent_periodicHalfIntervals`, `EuclideanGeometry.not_containsEquilateralTriangle_of_le_one`, `EuclideanGeometry.containsSimilarTriangle_of_not_injective_of_dimH_pos`.

**Literature-linked results**

- *theorem, close match* — Closure invariance of positive upper density, Euclidean congruence/similarity bridges, ball configuration witnesses, and 1D periodic half-interval counterexamples. (15 declarations; Mattila 2015; Furstenberg, Katznelson & Weiss 1990; Maga 2011)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Furstenberg, Katznelson & Weiss 1990](https://doi.org/10.1007/978-3-642-72905-8_13), *Ergodic Theory and Configurations in Sets of Positive Density*; [Maga 2011](https://doi.org/10.14321/realanalexch.36.1.0079), *Full Dimensional Sets Without Given Patterns*


### Upper Lebesgue Cube Density and Euclidean Configuration Predicates

`PaperLib.MeasureTheory.EuclideanConfiguration.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/EuclideanConfiguration/Defs.lean) · 40 public theorems · 11 definitions · 418 lines

Foundational measure-theoretic and Euclidean point-configuration definitions for geometric Ramsey theory in $\mathbb{R}^d$: axis-aligned closed cubes $[-R, R]^d$, upper Lebesgue cube density, positive upper Lebesgue density, global Euclidean congruence and similarity of subsets, parallelograms and non-degenerate parallelograms, metric triangle similarity containment, and equilateral triangle containment.

**Main declarations**

- `MeasureTheory.closedCube`, `MeasureTheory.measurableSet_closedCube`, `MeasureTheory.isCompact_closedCube`, `MeasureTheory.volume_closedCube`: axis-aligned closed cubes $[-R, R]^d$ and their Lebesgue volume $(2R)^d$.
- `MeasureTheory.upperLebesgueDensity`, `MeasureTheory.upperLebesgueDensity_le_one`, `MeasureTheory.HasPositiveUpperLebesgueDensity`, `MeasureTheory.HasPositiveUpperLebesgueDensity.nonempty`: upper Lebesgue cube density $\limsup_{R \to \infty} \mathcal{L}^d(E \cap [-R, R]^d) / (2R)^d$ and positive upper density.
- `EuclideanGeometry.IsEuclideanCongruent`, `EuclideanGeometry.IsEuclideanSimilar`: global isometric equivalence and homothetic similarity between subsets of $\mathbb{R}^d$.
- `EuclideanGeometry.IsParallelogram`, `EuclideanGeometry.IsNonDegenerateParallelogram`, `EuclideanGeometry.ContainsParallelogram`, `EuclideanGeometry.ContainsNonDegenerateParallelogram`: distinct four-vertex and non-collinear parallelograms in $\mathbb{R}^d$.
- `EuclideanGeometry.ContainsSimilarTriangle`, `EuclideanGeometry.ContainsEquilateralTriangle`: metric similarity containment for triples and equilateral triangles of side length $t > 0$.

**Literature-linked results**

- *theorem, close match* — Axis-aligned closed cubes [-R, R]^d, upper Lebesgue cube density, and positive upper density predicates. (14 declarations; Furstenberg, Katznelson & Weiss 1990; Ziegler 2006)
- *theorem, close match* — Global Euclidean congruence and similarity of subsets together with parallelogram, similar-triangle, and equilateral-triangle containment predicates. (26 declarations; Mattila 2015; Maga 2011; Iosevich & Liu 2019)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Furstenberg, Katznelson & Weiss 1990](https://doi.org/10.1007/978-3-642-72905-8_13), *Ergodic Theory and Configurations in Sets of Positive Density*; [Ziegler 2006](https://doi.org/10.1007/bf02789447), *Nilfactors of ℝ m and configurations in sets of positive upper density in ℝ m*; [Maga 2011](https://doi.org/10.14321/realanalexch.36.1.0079), *Full Dimensional Sets Without Given Patterns*; [Iosevich & Liu 2019](https://doi.org/10.1007/s11856-019-1848-8), *Equilateral triangles in subsets of ℝd of large Hausdorff dimension*


### Iosevich–Liu Equilateral-Triangle Dimension Threshold Theorem

`PaperLib.MeasureTheory.EuclideanConfiguration.IosevichLiu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/EuclideanConfiguration/IosevichLiu.lean) · 2 public theorems · 4 definitions · 1,486 lines

Unconditional proof under standard Lean axioms of the Iosevich–Liu Hausdorff-dimension threshold theorem for equilateral triangles in compact subsets of $\mathbb{R}^d$ ($d \ge 4$) (`EuclideanGeometry.iosevich_liu_equilateral_triangle`), paired with the planar sharpness corollary `EuclideanGeometry.not_exists_equilateral_threshold_lt_two` demonstrating that no threshold $s_0 < 2$ exists in $\mathbb{R}^2$.

**Main results**

- `EuclideanGeometry.iosevich_liu_equilateral_triangle`: for every $d \ge 4$, existence of $s_0 \in (0, d)$ such that every compact $E \subset \mathbb{R}^d$ with $\dim_{\mathcal{H}}(E) > s_0$ contains an equilateral triangle of positive side length.
- `EuclideanGeometry.not_exists_equilateral_threshold_lt_two`: non-existence of any sub-full Hausdorff dimension threshold $s_0 < 2$ in $\mathbb{R}^2$.

**Literature-linked results**

- *theorem, exact match* — Proves the Iosevich-Liu Hausdorff-dimension threshold theorem (Israel J. Math. 231, 2019) guaranteeing equilateral triangles of positive side length in compact subsets of R^d (d >= 4) of Hausdorff dimension above s_0 &lt; d. (1 declaration; Iosevich & Liu 2019)
- *theorem, close match* — Proved planar sharpness corollary showing no sub-full Hausdorff dimension threshold s_0 &lt; 2 forces equilateral triangles in R^2. (1 declaration; Iosevich & Liu 2019; Maga 2011)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Iosevich & Liu 2019](https://doi.org/10.1007/s11856-019-1848-8), *Equilateral triangles in subsets of ℝd of large Hausdorff dimension*; [Maga 2011](https://doi.org/10.14321/realanalexch.36.1.0079), *Full Dimensional Sets Without Given Patterns*


### Keleti–Maga Full-Dimensional Pattern Avoidance Theorems

`PaperLib.MeasureTheory.EuclideanConfiguration.Maga` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/EuclideanConfiguration/Maga.lean) · 5 public theorems · 27 definitions · 1,462 lines

Unconditional proofs from standard Lean axioms of the Keleti–Maga full-dimensional parallelogram avoidance theorem (`EuclideanGeometry.maga_exists_compact_full_dimH_avoiding_parallelogram`) and Maga's planar similar-triangle avoidance theorem (`EuclideanGeometry.maga_exists_compact_full_dimH_avoiding_similar_triangle`), together with all-dimension parallelogram, non-degenerate parallelogram, affine-triangle, and planar equilateral-triangle avoidance consequences.

**Main declarations**

- `EuclideanGeometry.maga_exists_compact_full_dimH_avoiding_parallelogram`: existence of compact $A \subset \mathbb{R}^d$ ($d \ge 1$) with $\dim_{\mathcal{H}}(A) = d$ avoiding all parallelograms.
- `EuclideanGeometry.maga_exists_compact_full_dimH_avoiding_similar_triangle`: existence of compact $A \subset \mathbb{R}^2$ with $\dim_{\mathcal{H}}(A) = 2$ avoiding all triples similar to a given pairwise distinct triple $(x_1, x_2, x_3)$.
- `EuclideanGeometry.exists_compact_full_dimH_avoiding_parallelogram_all`: unified parallelogram and non-degenerate parallelogram avoidance for every $d \in \mathbb{N}$.
- `EuclideanGeometry.exists_compact_full_dimH_avoiding_affineTriangle`: specialization to `Affine.Triangle ℝ (EuclideanSpace ℝ (Fin 2))`.
- `EuclideanGeometry.exists_compact_full_dimH_not_containsEquilateralTriangle`: existence of compact $E \subset \mathbb{R}^2$ with $\dim_{\mathcal{H}}(E) = 2$ containing no equilateral triangle of any side length $t$.

**Literature-linked results**

- *theorem, exact match* — Full-dimensional compact subsets of R^d avoiding all parallelograms and compact subsets of R^2 of Hausdorff dimension 2 avoiding prescribed similar or equilateral triangles. (5 declarations; Maga 2011; Keleti 1998)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Maga 2011](https://doi.org/10.14321/realanalexch.36.1.0079), *Full Dimensional Sets Without Given Patterns*; [Keleti 1998](https://doi.org/10.2307/44153003), *A 1-DIMENSIONAL SUBSET OF THE REALS THAT INTERSECTS EACH OF ITS TRANSLATES IN AT MOST A SINGLE POINT*


### Ou–Taylor Pinned Tree Edge-Length Dimension Threshold Theorem

`PaperLib.MeasureTheory.EuclideanConfiguration.OuTaylorTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/EuclideanConfiguration/OuTaylorTree.lean) · 20 public theorems · 2 definitions · 430 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

Euclidean edge-length vectors of finite simple graphs realized in $\mathbb{R}^2$, pinned tree edge-length sets in planar subsets, and the Ou–Taylor Hausdorff-dimension threshold theorem (`EuclideanGeometry.ou_taylor_pinned_tree_positive_measure`, declared via `megatheorem`), paired with an uncountability corollary (`@[megatheorem_corollary]`), unconditional positive-measure base cases on the planar unit cube, and finite-set hypothesis-sharpness counterexamples proved under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `ou_taylor_pinned_tree_positive_measure` — Ou–Taylor pinned tree edge-length Hausdorff-dimension threshold theorem [Ou & Taylor 2022]

**Main declarations**

- `EuclideanGeometry.edgeLengthMap`, `EuclideanGeometry.edgeLengthMap_def`, `EuclideanGeometry.edgeLengthMap_apply`, `EuclideanGeometry.edgeLengthMap_mk`, `EuclideanGeometry.edgeLengthMap_nonneg`, `EuclideanGeometry.edgeLengthMap_pos_of_injective`, `EuclideanGeometry.edgeLengthMap_comp_isometry`: Euclidean edge-length vector in $\mathbb{R}^{E(T)}$ associated to a vertex map $\psi : V \to \mathbb{R}^2$.
- `EuclideanGeometry.pinnedTreeEdgeLengthSet`, `EuclideanGeometry.pinnedTreeEdgeLengthSet_def`, `EuclideanGeometry.mem_pinnedTreeEdgeLengthSet_iff`, `EuclideanGeometry.pinnedTreeEdgeLengthSet_mono`, `EuclideanGeometry.pinnedTreeEdgeLengthSet_eq_empty_of_notMem`, `EuclideanGeometry.pinnedTreeEdgeLengthSet_empty`, `EuclideanGeometry.pinnedTreeEdgeLengthSet_image_isometryEquiv`: set of Euclidean edge-length vectors of injective realizations of $T$ in $A \subseteq \mathbb{R}^2$ pinning $v \in V$ to $x \in \mathbb{R}^2$.
- `EuclideanGeometry.ou_taylor_pinned_tree_positive_measure` (`megatheorem`): for every finite tree $T$ with at least one edge, every vertex $v$, and every compact subset $A \subset \mathbb{R}^2$ with $\dim_{\mathcal{H}}(A) > 5/4$, existence of a pin $x \in A$ whose pinned tree edge-length set in $A$ has positive Lebesgue measure in $\mathbb{R}^{E(T)}$.
- `EuclideanGeometry.ou_taylor_pinned_tree_not_countable` (`@[megatheorem_corollary]`): existence of a pin $x \in A$ with uncountably many distinct pinned tree edge-length vectors.
- `EuclideanGeometry.dimH_closedCube`, `EuclideanGeometry.dimH_closedCube_two_gt`, `EuclideanGeometry.isTree_top_fin_two`, `EuclideanGeometry.card_edgeFinset_top_fin_two`, `EuclideanGeometry.volume_pinnedTreeEdgeLengthSet_top_fin_two_closedCube_pos`: joint hypothesis satisfaction and unconditional positive-volume proof for the single-edge tree on $[-1, 1]^2$ under standard Lean axioms.
- `EuclideanGeometry.volume_pinnedTreeEdgeLengthSet_eq_zero_of_finite`, `EuclideanGeometry.exists_compact_nonempty_pinnedTreeEdgeLengthSet_volume_zero`: hypothesis-sharpness counterexamples under standard Lean axioms showing that dropping $\dim_{\mathcal{H}}(A) > 5/4$ permits compact sets (even with nonempty pinned realizations) whose pinned edge-length sets have zero Lebesgue measure at every pin.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Formalizes the Ou-Taylor pinned tree Hausdorff-dimension threshold theorem (Indiana Univ. Math. J. 71, 2022): every compact planar set A with dim_H(A) > 5/4 admits a pin x in A from which the edge-length vectors of injective realizations of any finite tree T in A have positive k-dimensional Lebesgue measure. (1 declaration; Ou & Taylor 2022)
- *theorem, close match* — Euclidean edge-length maps, pinned tree edge-length sets, uncountability corollary, and planar cube/finite-set sharpness witnesses. (20 declarations; Ou & Taylor 2022; Guth, Iosevich, Ou & Wang 2019; Mattila 2015)

**Sources**: [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Ou & Taylor 2022](https://doi.org/10.1512/iumj.2022.71.9054), *Finite point configurations and the regular value theorem in a fractal setting*; [Guth, Iosevich, Ou & Wang 2019](https://doi.org/10.1007/s00222-019-00917-x), *On Falconer’s distance set problem in the plane*


