# Euclidean Ramsey

Area `PaperLib.Combinatorics.EuclideanRamsey` of DeepMind's PaperLib: 6 modules, 195 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 51 | Euclidean Ramsey Theory: Congruence Arrows, Product Spaces, and Affine Embeddings |
| `Compactness` | 3 | Euclidean Ramsey Compactness and the Product Theorem |
| `Configurations` | 42 | Canonical Euclidean Ramsey Configurations: Segments, Regular Simplices, and Rectangles |
| `Conjectures` | 42 | Spherical, Transitive, and Subtransitive Configurations and Classification Conjectures |
| `GallaiRamsey` | 39 | Euclidean Gallai–Ramsey Arrows and the Canonical Ramsey Property |
| `Simplex` | 18 | The Frankl–Rödl Simplex Theorem |

### Euclidean Ramsey Theory: Congruence Arrows, Product Spaces, and Affine Embeddings

`PaperLib.Combinatorics.EuclideanRamsey.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EuclideanRamsey/Basic.lean) · 51 public theorems · 7 definitions · 935 lines

Foundational metric-space and Hilbert-space infrastructure for Euclidean Ramsey theory built on `Set.AreCongruent` (`PaperLib.Geometry.Euclidean.TwoDistance.Basic`), `EuclideanGeometry.exists_affineIsometryEquiv_of_dist_eq` (`PaperLib.Geometry.Euclidean.Tetrahedron`), and Mathlib's `L²` products `WithLp 2 (E × F)` and `PiLp 2 E`.

**Main declarations**

- `Set.EuclideanArrow`: the congruence arrow relation $S \xrightarrow{r} T$ between subsets of pseudometric spaces, with monotonicity, congruence invariance, isometric pushforward, nonzero dilation invariance, and boundary evaluations (`r = 0`, `r = 1`, `T = ∅`, singleton `T`).
- `Set.IsEuclideanRamsey`: finite Euclidean Ramsey configurations in arbitrary pseudometric spaces, with subset closure, congruence/isometry/arbitrary-dilation invariance, and direct proofs for empty, singleton, and two-point configurations.
- `Set.euclidProd`, `Set.euclidPi`: Euclidean $L^2$ Cartesian products on `WithLp 2 (E × F)` and `PiLp 2 E`, with membership, finiteness, and congruence-preservation APIs.
- `EuclideanSpace.prodEquivSum`, `EuclideanSpace.prodRealEquivSucc`, `EuclideanSpace.piFinSuccEquiv`: linear isometric coordinate identifications between `L²` products and `EuclideanSpace ℝ (Fin _)`.
- `EuclideanGeometry.exists_affineIsometryEquiv_extending_congruence`: extension of any congruence between subsets of a finite-dimensional real inner product space to a global affine isometry.
- `EuclideanGeometry.exists_orthogonal_height_embedding`: isometric coordinate embedding of any finite nonempty subset `B` and off-hull point `z ∉ affineSpan ℝ B` into `ℝ^{d₁}` and `WithLp 2 (ℝ^{d₁} × ℝ)` with positive perpendicular height `h > 0`.

**Literature-linked results**

- *theorem, close match* — Monotonicity, dilation and congruence invariance, global affine-isometry extension, orthogonal height embeddings, and Ramseyness of at-most-two-point sets. (51 declarations; Erdős, Graham, Montgomery et al. 1973; Graham 1994)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Erdős, Graham, Montgomery et al. 1973](https://doi.org/10.1016/0097-3165(73)90011-3), *Euclidean Ramsey theorems. I*; [Graham 1994](https://doi.org/10.1016/0012-365x(94)00110-5), *Recent trends in Euclidean Ramsey theory*


### Euclidean Ramsey Compactness and the Product Theorem

`PaperLib.Combinatorics.EuclideanRamsey.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EuclideanRamsey/Compactness.lean) · 3 public theorems · 0 definitions · 254 lines

De Bruijn--Erdős compactness for finite Ramsey witnesses (`Set.EuclideanArrow.exists_finite_subset`) and the Erdős--Graham--Montgomery--Rothschild--Spencer--Straus (1973) Product Theorem for binary and finite indexed `L²` Cartesian products (`Set.IsEuclideanRamsey.euclidProd`, `Set.IsEuclideanRamsey.euclidPi`).

**Main declarations**

- `Set.EuclideanArrow.exists_finite_subset`: if `T` is finite and `S` arrows `T` in `r` colors, then some finite subset `A ⊆ S` already arrows `T` in `r` colors.
- `Set.IsEuclideanRamsey.euclidProd`: if `A ⊆ E` and `B ⊆ F` are Ramsey configurations, then `A.euclidProd B ⊆ WithLp 2 (E × F)` is Ramsey.
- `Set.IsEuclideanRamsey.euclidPi`: any finite `L²` Cartesian product `Set.euclidPi S` of Ramsey configurations is Ramsey.

**Literature-linked results**

- *theorem, exact match* — De Bruijn-Erdős finite-subset compactness for Euclidean congruence arrows and the Cartesian Product Theorem for Euclidean Ramsey configurations. (3 declarations; Erdős, Graham, Montgomery et al. 1973; de Bruijn & Erdös 1951)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Erdős, Graham, Montgomery et al. 1973](https://doi.org/10.1016/0097-3165(73)90011-3), *Euclidean Ramsey theorems. I*; [de Bruijn & Erdös 1951](https://doi.org/10.1016/s1385-7258(51)50053-7), *A Colour Problem for Infinite Graphs and a Problem in the Theory of Relations*


### Canonical Euclidean Ramsey Configurations: Segments, Regular Simplices, and Rectangles

`PaperLib.Combinatorics.EuclideanRamsey.Configurations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EuclideanRamsey/Configurations.lean) · 42 public theorems · 8 definitions · 670 lines

Flags: 1 formalization caveat

Explicit constructions, congruence characterizations, exact cardinalities, affine independence, and Ramseyness for line segments (`EuclideanGeometry.lineSegment`, `EuclideanGeometry.IsLineSegment`), regular simplices (`EuclideanGeometry.regularSimplexPoint`, `EuclideanGeometry.regularSimplex`, `EuclideanGeometry.IsRegularSimplex`), and rectangles (`EuclideanGeometry.rectangle`, `EuclideanGeometry.IsRectangleOfSides`, `EuclideanGeometry.IsRectangle`).

**Main declarations**

- `EuclideanGeometry.lineSegment`, `EuclideanGeometry.IsLineSegment`: two-point segment configuration of length `x > 0`, concrete pair characterization, cardinality `2`, and Ramseyness.
- `EuclideanGeometry.regularSimplexPoint`, `EuclideanGeometry.regularSimplex`, `EuclideanGeometry.IsRegularSimplex`: explicit `n`-vertex regular simplex `S_n(x) ⊆ ℝ^{n - 1}` of side length `x > 0`, congruence uniqueness, cardinality `n`, affine independence, and Ramseyness (via the Frankl--Rödl simplex theorem `Set.isEuclideanRamsey_of_affineIndependent`).
- `EuclideanGeometry.rectangle`, `EuclideanGeometry.IsRectangleOfSides`, `EuclideanGeometry.IsRectangle`: planar rectangle configuration of positive side lengths `a, b`, congruence identification with `(lineSegment a).euclidProd (lineSegment b)`, coordinate-pair characterization, cardinality `4`, and Ramseyness (via the EGMRSS product theorem `Set.IsEuclideanRamsey.euclidProd`).

**Literature-linked results**

- *theorem, exact match* — Congruence characterizations, affine independence, exact cardinalities, and Euclidean Ramseyness of line segments, regular simplices, and rectangles. (42 declarations; Erdős, Graham, Montgomery et al. 1973; Frankl & Rödl 1990)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Erdős, Graham, Montgomery et al. 1973](https://doi.org/10.1016/0097-3165(73)90011-3), *Euclidean Ramsey theorems. I*; [Frankl & Rödl 1990](https://doi.org/10.1090/s0894-0347-1990-1020148-2), *A Partition Property of Simplices in Euclidean Space*


### Spherical, Transitive, and Subtransitive Configurations and Classification Conjectures

`PaperLib.Combinatorics.EuclideanRamsey.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EuclideanRamsey/Conjectures.lean) · 42 public theorems · 6 definitions · 879 lines

Flags: states conjecture(s)

Euclidean Ramsey theory foundations for spherical configurations (`Set.IsSpherical`, imported from `PaperLib.Geometry.Euclidean.TwoDistance.Basic`), finite metric transitivity (`Set.IsMetricallyTransitive`), subtransitivity (`Set.IsSubtransitive`), the two competing open classification conjectures (`Set.SphericalRamseyConjecture` and `Set.SubtransitiveRamseyConjecture`), centroid circumspheres, off-hull spherical extensions, and positive and negative benchmark witnesses.

**Main declarations**

- `Set.IsMetricallyTransitive`: metric symmetry transitivity of a subset `T` of a pseudometric space, proved equivalent in finite-dimensional Euclidean spaces to transitive action by global affine isometries.
- `Set.IsSubtransitive`: congruence to a subset of a finite metrically transitive subset of some `EuclideanSpace ℝ (Fin n)`.
- `Set.IsMetricallyTransitive.isSpherical_of_finite`, `Set.IsSubtransitive.isSpherical`: every finite metrically transitive set (via its centroid) and every subtransitive set in a real inner product space is spherical.
- `Set.IsSpherical.insert_of_not_mem_affineSpan`: adding an off-hull point to any finite spherical subset of a real inner product space yields a spherical set.
- `Set.SphericalRamseyConjecture`, `Set.SubtransitiveRamseyConjecture`: canonical open classification conjectures equating finite Euclidean Ramsey configurations with spherical (resp. subtransitive) configurations, together with conditional consequences and positive/negative witnesses.

**Literature-linked results**

- *conjecture, exact match* — The open Spherical Ramsey Conjecture characterizing finite Euclidean Ramsey configurations as subsets of Euclidean spheres. (1 declaration; Erdős, Graham, Montgomery et al. 1973; Graham 1994)
- *conjecture, exact match* — The open Subtransitive Ramsey Conjecture characterizing finite Euclidean Ramsey configurations as subsets of finite metrically transitive Euclidean sets. (1 declaration; Leader, Russell & Walters 2011)
- *theorem, close match* — Affine-isometry characterization of metric transitivity, sphericality of finite transitive and subtransitive configurations, and off-hull spherical extension. (42 declarations; Erdős, Graham, Montgomery et al. 1973; Kříž 1991; Leader, Russell & Walters 2011)

**Sources**: [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Erdős, Graham, Montgomery et al. 1973](https://doi.org/10.1016/0097-3165(73)90011-3), *Euclidean Ramsey theorems. I*; [Graham 1994](https://doi.org/10.1016/0012-365x(94)00110-5), *Recent trends in Euclidean Ramsey theory*; [Leader, Russell & Walters 2011](https://doi.org/10.1016/j.jcta.2011.09.005), *Transitive sets in Euclidean Ramsey theory*; [Kříž 1991](https://doi.org/10.1090/s0002-9939-1991-1065087-9), *Permutation Groups in Euclidean Ramsey Theory*


### Euclidean Gallai–Ramsey Arrows and the Canonical Ramsey Property

`PaperLib.Combinatorics.EuclideanRamsey.GallaiRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EuclideanRamsey/GallaiRamsey.lean) · 39 public theorems · 4 definitions · 634 lines

Foundational pseudometric and Euclidean-space infrastructure for canonical (Gallai–Ramsey) Euclidean Ramsey theory built on `Set.AreCongruent`, `Set.EuclideanArrow`, and `Set.IsEuclideanRamsey` (`PaperLib.Combinatorics.EuclideanRamsey.Basic`).

**Main declarations**

- `Set.HasMonochromaticCopy`: monochromatic congruent copy of a target set `K` in `S`.
- `Set.HasRainbowCopy`: injectively colored (rainbow) congruent copy of `K` in `S`.
- `Set.EuclideanGallaiArrow`: Euclidean Gallai–Ramsey arrow $S \xrightarrow{r} (K_1, K_2)_{\mathrm{Gallai}}$, with functoriality, scaling, dimension monotonicity, and pigeonhole reduction to `Set.EuclideanArrow`.
- `Set.HasCanonicalRamseyProperty`: configurations admitting a uniform dimension `n₀` for diagonal Gallai–Ramsey arrows at all `r ≥ 1`, with closure, boundary evaluations, and bounded-color dimension stabilization from `Set.IsEuclideanRamsey`.

**Literature-linked results**

- *theorem, close match* — Congruence and scaling invariance, dimension monotonicity, pigeonhole reduction to ordinary Euclidean Ramsey arrows, and bounded-color dimension stabilization. (39 declarations; Erdős & Rado 1950; Erdős, Graham, Montgomery et al. 1973; Graham 1994)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Erdős & Rado 1950](https://doi.org/10.1112/jlms/s1-25.4.249), *A Combinatorial Theorem*; [Erdős, Graham, Montgomery et al. 1973](https://doi.org/10.1016/0097-3165(73)90011-3), *Euclidean Ramsey theorems. I*; [Graham 1994](https://doi.org/10.1016/0012-365x(94)00110-5), *Recent trends in Euclidean Ramsey theory*


### The Frankl–Rödl Simplex Theorem

`PaperLib.Combinatorics.EuclideanRamsey.Simplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EuclideanRamsey/Simplex.lean) · 18 public theorems · 9 definitions · 1,299 lines

Constructive proof of the Frankl–Rödl (1990) simplex theorem (`Set.isEuclideanRamsey_of_affineIndependent` and `EuclideanGeometry.isEuclideanRamsey_range_of_affineIndependent`): every finite affinely independent subset of a real inner product space is Euclidean Ramsey.

**Main declarations**

- `Set.tentWeight`, `Set.tentVec`, `Set.tentWindow`, `Set.tentConfig`: hypergraph tent configurations realizing discrete distance profiles inside high-dimensional Euclidean spaces.
- `Set.isEuclideanRamsey_tentConfig`: every tent configuration `tentConfig H M y` is Euclidean Ramsey by the multicolor uniform hypergraph Ramsey theorem (`Finset.exists_isHypergraphRamsey`).
- `Set.tentVec_dist_sq_bounds`: two-sided quadratic distance asymptotics for shifted tent vectors.
- `Set.isEuclideanRamsey_of_affineIndependent`: **Frankl–Rödl Simplex Theorem** for any finite affinely independent subset `S : Set E` of an arbitrary real inner product space `E`.
- `EuclideanGeometry.isEuclideanRamsey_range_of_affineIndependent`: indexed form for any finite affinely independent family `p : ι → E`.

**Literature-linked results**

- *theorem, exact match* — Hypergraph Ramseyness of tent configurations, quadratic tent-vector distance bounds, and the Frankl-Rödl theorem that every finite affinely independent set is Euclidean Ramsey. (18 declarations; Frankl & Rödl 1990; Erdős, Graham, Montgomery et al. 1973)

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Frankl & Rödl 1990](https://doi.org/10.1090/s0894-0347-1990-1020148-2), *A Partition Property of Simplices in Euclidean Space*; [Erdős, Graham, Montgomery et al. 1973](https://doi.org/10.1016/0097-3165(73)90011-3), *Euclidean Ramsey theorems. I*


