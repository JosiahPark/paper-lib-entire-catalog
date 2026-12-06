# Affine Space

Area `PaperLib.LinearAlgebra.AffineSpace` of DeepMind's PaperLib: 8 modules, 383 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryAffineIsolation` | 22 | Binary Affine Subspaces, Invertibility Bounds, and Multiscale Flag Isolation |
| `BinaryDotRecovery` | 33 | Ternary-Closed Binary Sets, Dot-Product Orthogonality, and Separating Functionals |
| `InverseLimit` | 32 | Mittag-Leffler Stabilization and Inverse Limits of Finite-Dimensional Affine Spaces |
| `RadonHellyCaratheodory/RadonHellyTverberg` | 67 | Barycentric Radon, Carathéodory, Helly, Tverberg, and Kirchberger Theorems |
| `SimplexChart` | 63 | Standard Simplex Parameterizations, Canonical Affine Charts, and Euclidean Simplices |
| `SimplexFace` | 56 | Affine Simplices, Face Lattices, Barycentric Coordinates, and Vertex Partitions |
| `SimplexOmitChart` | 40 | Arbitrary-Vertex Omission Charts and Open-Face Simplices |
| `SubspaceCardinality` | 70 | Direction Equivalences, Cardinality of Affine Subspaces, and Constant-Sum Hyperplanes |

### Binary Affine Subspaces, Invertibility Bounds, and Multiscale Flag Isolation

`PaperLib.LinearAlgebra.AffineSpace.BinaryAffineIsolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/AffineSpace/BinaryAffineIsolation.lean) · 22 public theorems · 9 definitions · 1,460 lines

This module develops textbook results on affine subspaces over finite fields with emphasis on the binary field `ZMod 2`:

1. **Boolean-to-`ZMod 2` algebraic bridges**: ring isomorphism `Bool ≃+* ZMod 2` (with respect to `BooleanRing Bool`) and coordinatewise additive equivalence `(Fin n → Bool) ≃+ (Fin n → ZMod 2)`.
2. **Cardinality and linear-equation presentations of affine subspaces**: every nonempty affine subspace `W` over a finite field `K` has cardinality `|K| ^ dim W`, and every nonempty affine subspace of `Fin d → K` of codimension `r = d - dim W` is cut out by `r` linearly independent linear forms.
3. **Uniform binary matrix invertibility and dimension-free affine hashing**: at least `1 / 4` of all `m × m` matrices over `ZMod 2` are invertible, and choosing a codimension `i ∈ {0, …, d}` uniformly followed by a uniform `i × n` matrix over `ZMod 2` isolates a unique element of any nonempty affine subspace `W ⊆ (Fin n → ZMod 2)` of dimension at most `d` with probability at least `1 / (4 * (d + 1))`.
4. **Multiscale affine-flag singleton intersection bound**: for every subset `T` of `Fin d → ZMod 2`, summing the singleton-intersection probabilities `Pr_{K_s}[|T ∩ K_s| = 1]` over uniformly random affine `s`-subspaces for `0 ≤ s < d` yields at most `2 - 2 ^ (1 - d) ≤ 2`.

**Main definitions**

- `PaperLib.BinaryAffine.boolRingEquivZMod2`: ring isomorphism `Bool ≃+* ZMod 2`.
- `PaperLib.BinaryAffine.bitVecAddEquivF2`: additive equivalence `(Fin n → Bool) ≃+ (Fin n → ZMod 2)`.
- `PaperLib.BinaryAffine.IsAffineFlatOfDim`: predicate that a finite subset of `Fin d → ZMod 2` is a nonempty affine subspace of dimension `s`.
- `PaperLib.BinaryAffine.affineFinset`: point `Finset` of an affine subspace of `Fin n → ZMod 2`.
- `PaperLib.BinaryAffine.affineFlatsOfDim`: the `Finset` of all affine `s`-subspaces of `Fin d → ZMod 2`.

**Main results**

- `PaperLib.BinaryAffine.card_affineSubspace_of_nonempty`: `Nat.card W = Fintype.card K ^ finrank W`.
- `PaperLib.BinaryAffine.exists_linearIndependent_presentation`: linear-equation presentation of any nonempty affine subspace of `Fin d → K`.
- `PaperLib.BinaryAffine.two_pow_le_four_mul_card_isUnit_matrix`: at least `1 / 4` of `m × m` matrices over `ZMod 2` are units.
- `PaperLib.BinaryAffine.two_pow_le_four_mul_card_affine_inter_ker_eq_one`: uniform `m × n` binary linear maps isolate any `m`-dimensional nonempty affine subspace with probability `≥ 1 / 4`.
- `PaperLib.BinaryAffine.inv_four_mul_succ_le_avg_prob_zeroHash`: dimension-free affine hashing isolates any nonempty affine subspace of dimension at most `d` with probability at least `1 / (4 * (d + 1))`.
- `PaperLib.BinaryAffine.sum_prob_inter_affineFlatsOfDim_eq_one_le`: multiscale affine-flag singleton sum is at most `2 - 2 ^ (1 - (d : ℤ))`.

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Valiant & Vazirani 1986](https://doi.org/10.1016/0304-3975(86)90135-0), *NP is as easy as detecting unique solutions*


### Ternary-Closed Binary Sets, Dot-Product Orthogonality, and Separating Functionals

`PaperLib.LinearAlgebra.AffineSpace.BinaryDotRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/AffineSpace/BinaryDotRecovery.lean) · 33 public theorems · 6 definitions · 583 lines

This module develops affine recovery over binary coordinate spaces `X → ZMod 2` under standard Lean axioms:

1. **Ternary closure and affine span**: a set `S : Set (X → ZMod 2)` is ternary-closed (`PaperLib.ZMod.TernaryClosed S`) if `a + b + c ∈ S` whenever `a, b, c ∈ S`. The least ternary-closed superset `PaperLib.ZMod.ternaryClosure Q` coincides unconditionally with `(affineSpan (ZMod 2) Q : Set _)`.
2. **Dot-product orthogonal complement and double-perp**: for any submodule `L : Submodule (ZMod 2) (X → ZMod 2)` over a finite index type `X`, `PaperLib.ZMod.dotPerp L` is the orthogonal complement with respect to `dotProduct`, satisfying `dotPerp (dotPerp L) = L`.
3. **Fiber recovery and separating linear functionals**: an affine translate `q₀ +ᵥ L.toAffineSubspace` is uniquely recovered as the dot-product fiber `{q | ∀ r ∈ dotPerp L, dotProduct q r = dotProduct q₀ r}`, and `0` lies outside the translate if and only if there exists a separating linear functional `f : Module.Dual (ZMod 2) (X → ZMod 2)` (for arbitrary `X`) — or a dot-product vector `r` (when `X` is finite) — taking value `1` on the subspace.

**Main definitions**

- `PaperLib.ZMod.TernaryClosed`: predicate that a subset `S ⊆ X → ZMod 2` is closed under ternary sums `a + b + c`.
- `PaperLib.ZMod.ternaryClosure`: the least ternary-closed superset of `Q : Set (X → ZMod 2)`.
- `PaperLib.ZMod.dotPerp`: dot-product orthogonal complement of a `ZMod 2`-submodule of `X → ZMod 2`.

**Main results**

- `PaperLib.ZMod.ternaryClosure_eq_affineSpan`: unconditional identity `ternaryClosure Q = (affineSpan (ZMod 2) Q : Set (X → ZMod 2))`.
- `PaperLib.ZMod.dotPerp_dotPerp`: double orthogonal complement involution `dotPerp (dotPerp L) = L` for finite `X`.
- `PaperLib.ZMod.dotProduct_constOn_affineSubspace_iff`, `PaperLib.ZMod.affineSubspace_eq_dotProduct_fiber`: constant dot-product characterization and dot-product fiber recovery of affine subspaces over `ZMod 2`.
- `PaperLib.ZMod.exists_dotProduct_eq_one_on_affineSubspace`, `PaperLib.ZMod.exists_linearFunctional_eq_one_on_affineSubspace`, `PaperLib.ZMod.exists_linearFunctional_eq_one_iff_zero_notMem`, `PaperLib.ZMod.exists_linearFunctional_eq_one_of_zero_notMem`: separating dot-product vectors and linear functionals taking value `1` on affine subspaces avoiding `0`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Mittag-Leffler Stabilization and Inverse Limits of Finite-Dimensional Affine Spaces

`PaperLib.LinearAlgebra.AffineSpace.InverseLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/AffineSpace/InverseLimit.lean) · 32 public theorems · 5 definitions · 701 lines

This module develops dimension rigidity, downward-directed minima, and antitone chain stabilization for nonempty affine subspaces of finite-dimensional affine spaces over a division ring $K$, and proves the Grothendieck--Bourbaki nonemptiness theorem for inverse limits of nonempty finite-dimensional affine subspaces and affine spaces indexed by arbitrary (not necessarily countable) directed preorders, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AffineSubspace.coordZeroOne`: the affine hyperplane $\{v \in \mathbb{Q}^{n+1} \mid v(0) = 1\}$ in `Fin (n + 1) → ℚ`.
- `AffineSubspace.truncLinearMap`: coordinate truncation linear map $\mathbb{Q}^{n+1} \to \mathbb{Q}^{m+1}$ for $m \le n$.
- `AffineSubspace.finsuppOnesPrefix`: the affine subspace $\{v \in \mathbb{N} \to_0 \mathbb{Q} \mid \forall k < n,\ v(k) = 1\}$.

**Main results**

- `AffineSubspace.eq_of_le_of_finrank_direction_le`, `AffineSubspace.eq_of_le_of_finrank_direction_eq`, `AffineSubspace.finrank_direction_lt_of_lt`: dimension rigidity for inclusions of nonempty affine subspaces over a division ring.
- `AffineSubspace.exists_isLeast_of_directedOn`, `AffineSubspace.sInf_mem_of_directedOn`, `AffineSubspace.sInf_nonempty_of_directedOn`, `AffineSubspace.exists_iInf_eq_of_directed`, `AffineSubspace.iInf_nonempty_of_directed`: every downward-directed nonempty family of nonempty affine subspaces of a finite-dimensional affine space has a minimum element and nonempty intersection.
- `AffineSubspace.exists_stabilizes_of_antitone`, `AffineSubspace.iInf_nonempty_of_antitone`, `AffineSubspace.exists_stabilizes_of_antitone_nat`: stabilization and nonemptiness of intersections for descending families and chains of nonempty finite-dimensional affine subspaces.
- `AffineSubspace.exists_image_stabilizes_of_finiteDimensional`: automatic Mittag-Leffler image stabilization for any directed inverse system of nonempty finite-dimensional affine subspaces.
- `AffineSubspace.nonempty_inverseLimit_of_finiteDimensional`: Grothendieck--Bourbaki nonemptiness theorem for directed inverse limits of nonempty finite-dimensional affine subspaces over a division ring, proved via Zorn's lemma with no countability assumption on the index preorder.
- `AffineSubspace.nonempty_inverseLimit_linear`, `AffineMap.nonempty_inverseLimit_of_finiteDimensional`: specializations to linear transition maps and to whole nonempty finite-dimensional affine spaces.
- `AffineSubspace.nonempty_inverseLimit_coordZeroOne`, `AffineSubspace.nontrivial_inverseLimit_coordZeroOne`, `AffineSubspace.coordZeroOne_def`, `AffineSubspace.coe_coordZeroOne`, `AffineSubspace.mem_coordZeroOne_iff`, `AffineSubspace.coordZeroOne_nonempty`, `AffineSubspace.zero_notMem_coordZeroOne`, `AffineSubspace.instNontrivialCoordZeroOne`, `AffineSubspace.truncLinearMap_def`, `AffineSubspace.truncLinearMap_apply`: API and concrete nontrivial finite-dimensional inverse system of non-linear affine hyperplanes.
- `AffineSubspace.finsuppOnesPrefix_def`, `AffineSubspace.coe_finsuppOnesPrefix`, `AffineSubspace.mem_finsuppOnesPrefix_iff`, `AffineSubspace.finsuppOnesPrefix_nonempty`, `AffineSubspace.instNontrivialFinsuppOnesPrefix`, `AffineSubspace.antitone_finsuppOnesPrefix`, `AffineSubspace.iInf_finsuppOnesPrefix_eq_bot`, `AffineSubspace.not_exists_inverseLimit_finsuppOnesPrefix`, `AffineSubspace.not_finiteDimensional_finsupp_nat_rat`: infinite-dimensional counterexample over $\mathbb{Q}$ demonstrating sharpness of the `FiniteDimensional` hypothesis.

**Literature-linked results**

- *theorem, close match* — Establishes dimension rigidity, downward-directed minima, antitone chain stabilization, and Mittag-Leffler image stabilization for nonempty affine subspaces of finite-dimensional spaces over a division ring. (12 declarations; Bourbaki 1998; Grothendieck & Dieudonné 1961)
- *theorem, close match* — Proves the Grothendieck-Bourbaki nonemptiness theorem for directed inverse limits of nonempty finite-dimensional affine subspaces and spaces, together with infinite-dimensional failure on N ->_0 Q. (5 declarations; Bourbaki 1966; Bourbaki 1998; Grothendieck & Dieudonné 1961)

**Sources**: Bourbaki 1966, *Elements of mathematics. General topology. Part 1*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Grothendieck & Dieudonné 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*


### Barycentric Radon, Carathéodory, Helly, Tverberg, and Kirchberger Theorems

`PaperLib.LinearAlgebra.AffineSpace.RadonHellyCaratheodory.RadonHellyTverberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/AffineSpace/RadonHellyCaratheodory/RadonHellyTverberg.lean) · 67 public theorems · 9 definitions · 1,257 lines

This module develops a unified barycentric and combinatorial API for the classical theorems of finite-dimensional convexity over ordered fields and over `ℝ`, proved exclusively under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Barycentric affine-dependence splitting and Radon's theorem**:
- `IsRadonPartition` for finite disjoint nonempty index sets whose images have intersecting convex hulls, with symmetry, monotonicity, and affine-equivalence transport.
- `radonSplit_of_affineDependence`, explicitly splitting any nontrivial zero-sum affine dependence into positive and negative weight supports with an explicit common barycentric point.
- `radonTheorem_affineDependent_partition` and `radonTheorem_card_dAddTwo_partition`, together with the full characterization `exists_isRadonPartition_iff_not_affineIndependent`, simplex sharpness (`not_isRadonPartition_stdSimplexVertices`), and a concrete 4-point planar witness in `Fin 2 → ℚ`.
2. **Carathéodory's theorem, Bárány's colorful Carathéodory, and Tverberg's theorem**:
- `IsConvexCombinationOfCardLe` with monotonicity and affine-equivalence transport.
- `caratheodory_convexHull_dAddOne_points` and `caratheodory_pos_barycentric_combination`, plus simplex-barycenter sharpness (`not_isConvexCombinationOfCardLe_barycenter_stdSimplex`).
- `colorfulCaratheodory_barany` (with explicit rainbow barycentric weights) and `tverberg_partition_convexHull` over `ℝ`.
3. **Helly's finite and compact intersection theorems**:
- `hellyTheorem_finiteConvex_intersection` and `hellyTheorem_compactConvex_intersection`, generalized to arbitrary (possibly infinite-dimensional) vector spaces via the finite affine-hull dimension `Module.finrank 𝕜 (vectorSpan 𝕜 (⋃ ..., F i))`.
- General-dimension sharpness family `hellySharpnessFamily` of `d + 1` convex half-spaces in `Fin d → 𝕜` where every `d` intersect while all `d + 1` have empty intersection.
4. **Kirchberger's separation theorem**:
- `IsStrictlyHyperplaneSeparable` for subsets of a real vector space, with symmetry, monotonicity, linear-equivalence transport, and convex-hull disjointness.
- `kirchberger_linearSeparation_dAddTwo` for finite sets in finite-dimensional real vector spaces, plus concrete planar positive and sharpness witnesses in `Fin 2 → ℝ`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRadonPartition`, `isRadonPartition_def`, `isRadonPartition_iff`, `IsRadonPartition.disjoint`, `IsRadonPartition.nonempty_left`, `IsRadonPartition.nonempty_right`, `IsRadonPartition.inter_nonempty`, `IsRadonPartition.symm`, `isRadonPartition_comm`, `IsRadonPartition.mono`, `IsRadonPartition.map_affineMap`, `isRadonPartition_map_affineEquiv_iff`, `radonSplit_of_affineDependence`, `radonTheorem_affineDependent_partition`, `radonTheorem_card_dAddTwo_partition`, `not_isRadonPartition_of_affineIndependent`, `exists_isRadonPartition_iff_not_affineIndependent`, `stdSimplexVertices`, `stdSimplexVertices_def`, `stdSimplexVertices_last`, `stdSimplexVertices_castSucc`, `affineIndependent_stdSimplexVertices`, `not_isRadonPartition_stdSimplexVertices`, `squareRadonPoints`, `squareRadonPoints_zero`, `squareRadonPoints_one`, `squareRadonPoints_two`, `squareRadonPoints_three`, `isRadonPartition_squareRadonPoints`, `IsConvexCombinationOfCardLe`, `isConvexCombinationOfCardLe_def`, `isConvexCombinationOfCardLe_iff`, `IsConvexCombinationOfCardLe.mem_convexHull`, `IsConvexCombinationOfCardLe.mono_set`, `IsConvexCombinationOfCardLe.mono_card`, `IsConvexCombinationOfCardLe.of_mem`, `not_isConvexCombinationOfCardLe_zero`, `IsConvexCombinationOfCardLe.map_affineMap`, `isConvexCombinationOfCardLe_map_affineEquiv_iff`, `caratheodory_convexHull_dAddOne_points` …

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Barvinok 2002](https://doi.org/10.1090/gsm/054), *A Course in Convexity*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Radon 1921](https://doi.org/10.1007/bf01464231), *Mengen konvexer Körper, die einen gemeinsamen Punkt enthalten*; [Carathéodory 1907](https://doi.org/10.1007/bf01449883), *Über den Variabilitätsbereich der Koeffizienten von Potenzreihen, die gegebene Werte nicht annehmen*; [Carathéodory 1911](https://doi.org/10.1007/bf03014795), *Über den Variabilitätsbereich der Fourier'schen Konstanten von positiven harmonischen Funktionen*; [Bárány 1982](https://doi.org/10.1016/0012-365x(82)90115-7), *A generalization of Carathéodory's theorem*; [Tverberg 1966](https://doi.org/10.1112/jlms/s1-41.1.123), *A Generalization of Radon's Theorem*; [Helly 1923](https://openalex.org/W2763349972), *Über Mengen konvexer Körper mit gemeinschaftlichen Punkten*


### Standard Simplex Parameterizations, Canonical Affine Charts, and Euclidean Simplices

`PaperLib.LinearAlgebra.AffineSpace.SimplexChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/AffineSpace/SimplexChart.lean) · 63 public theorems · 6 definitions · 650 lines

This module develops the coordinate, topological, and differential theory of canonical affine parameterizations of simplices over `TauCeti`'s full-dimensional Euclidean standard simplex `TauCeti.fullSimplex`, together with the canonical Euclidean $k$-simplex realization in $\mathbb{R}^k$:

- Complementary topological, metric, and measure-theoretic properties of `TauCeti.fullSimplex` ($E_k = \{\alpha \in \mathbb{R}^k \mid (\forall i,\ \alpha_i \ge 0) \wedge \sum_{i=0}^{k-1} \alpha_i \le 1\}$), including dimension-zero triviality, nonemptiness, the Euclidean $L^2$ unit-ball norm bound $\|\alpha\| \le 1$, boundedness, Borel measurability, and the explicit open-interior characterization $\mathrm{int}(E_k) = \{\alpha \in \mathbb{R}^k \mid (\forall i,\ \alpha_i > 0) \wedge \sum_{i=0}^{k-1} \alpha_i < 1\}$;
- Extended barycentric weight tuples $\widehat{\alpha} = (1 - \sum_{i=0}^{k-1} \alpha_i, \alpha_0, \dots, \alpha_{k-1}) \in \mathbb{R}^{k+1}$ (`Affine.Simplex.coordBarycentric`), their bijectivity onto the weight range of `Convexity.StdSimplex`, and their compatibility with the canonical homeomorphism `TauCeti.fullSimplexEquivStdSimplex`;
- Canonical edge-vector linear maps $L_s \colon \mathbb{R}^k \to V$ (`Affine.Simplex.coordLinear`), canonical affine coordinate maps $\varphi_s \colon \mathbb{R}^k \to V$ (`Affine.Simplex.coordMap`), and the induced coordinate equivalence $\Phi_s \colon E_k \xrightarrow{\sim} \Delta(s)$ (`Affine.Simplex.coordEquiv`);
- Continuity and everywhere Fréchet differentiability of $\varphi_s \colon \mathbb{R}^k \to E$ into any real normed vector space $E$, with constant Fréchet derivative $D\varphi_s(\alpha) = L_s$ and directional derivatives $D\varphi_s(\alpha)(e_i) = y_{i+1} - y_0$;
- The canonical Euclidean $k$-simplex $s_{\mathrm{std},k}$ in $\mathbb{R}^k$ with vertices $0, e_0, \dots, e_{k-1}$ (`Affine.Simplex.stdEuclideanSimplex`), satisfying $\varphi_{s_{\mathrm{std},k}}(\alpha) = \alpha$ and $\Delta(s_{\mathrm{std},k}) = E_k$, together with concrete two-dimensional non-vacuity and non-tautology witnesses.

**Main declarations**

- `TauCeti.norm_le_one_of_mem_fullSimplex`: every point in `TauCeti.fullSimplex` has Euclidean $L^2$ norm at most $1$ (`TauCeti.fullSimplex_subset_closedBall`).
- `TauCeti.interior_fullSimplex`: the interior of `TauCeti.fullSimplex` consists of vectors with strictly positive coordinates summing to strictly less than $1$.
- `Affine.Simplex.coordBarycentric`: extends $\alpha \in \mathbb{R}^k$ to the barycentric weight tuple $(1 - \sum_{i=0}^{k-1} \alpha_i, \alpha_0, \dots, \alpha_{k-1}) \in \mathbb{R}^{k+1}$.
- `Affine.Simplex.fullSimplexEquivStdSimplex_weights_eq_coordBarycentric`: identifies the weight map of `TauCeti.fullSimplexEquivStdSimplex` with `Affine.Simplex.coordBarycentric`.
- `Affine.Simplex.coordLinear`: the canonical edge-vector linear map $L_s \colon \mathbb{R}^k \to V$ of a $k$-simplex $s$.
- `Affine.Simplex.coordMap`: the canonical affine coordinate parameterization $\varphi_s \colon \mathbb{R}^k \to V$ of a $k$-simplex $s$.
- `Affine.Simplex.coordEquiv`: the canonical coordinate equivalence $\Phi_s \colon E_k \xrightarrow{\sim} \Delta(s)$ from `TauCeti.fullSimplex` onto `Affine.Simplex.closedSimplex`.
- `Affine.Simplex.hasFDerivAt_coordMap`: constant Fréchet derivative $D\varphi_s(\alpha) = L_s$ of the canonical affine chart into a real normed space.
- `Affine.Simplex.stdEuclideanSimplex`: the canonical Euclidean $k$-simplex in $\mathbb{R}^k$ whose closed hull equals `TauCeti.fullSimplex`.
- `TauCeti.quarter_mem_interior_fullSimplex_two`, `TauCeti.single_two_notMem_fullSimplex_two`: concrete two-dimensional interior and exterior point witnesses for `TauCeti.fullSimplex`.
- `Affine.Simplex.exists_stdSimplex_two_compact_centroid_mem_notMem`: concrete two-dimensional joint witness for compactness, barycenter membership, and non-tautological exclusion on `Affine.Simplex.closedSimplex`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*


### Affine Simplices, Face Lattices, Barycentric Coordinates, and Vertex Partitions

`PaperLib.LinearAlgebra.AffineSpace.SimplexFace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/AffineSpace/SimplexFace.lean) · 56 public theorems · 5 definitions · 553 lines

This module develops the affine, convex, topological, and combinatorial theory of simplices and their faces in modules and real topological vector spaces, together with extremal sum identities for finite partitions of vertex index sets:

- Edge-vector characterization of affine independence over an arbitrary ring $k$ and construction of $n$-simplices from $n + 1$ points with linearly independent edge vectors $x_{i+1} - x_0$;
- Closed simplices $\Delta(s) = \mathrm{conv}\{x_0, \dots, x_n\}$ and face hulls $\Delta_K(s) = \mathrm{conv}\{x_i : i \in K\}$ for $K \subseteq \{0, \dots, n\}$, together with vertex incidence, lattice monotonicity, convexity, compactness, closedness, and Borel measurability;
- Unique barycentric coordinate representations $y = \sum_{i=0}^n \alpha_i x_i$ ($\alpha_i \ge 0$, $\sum_{i=0}^n \alpha_i = 1$), the canonical barycentric equivalence onto $\Delta(s)$, and simplex and face barycenters $b_K(s)$ ($b_{\emptyset}(s) = 0$ and $b_K(s) = |K|^{-1} \sum_{i \in K} x_i$ for nonempty $K$);
- Extremal top and bottom partition part-sum formulas extending `TauCeti`'s finite partition API, together with strict refinement $\bot < \top$ on three-element vertex sets.

**Main declarations**

- `affineIndependent_iff_linearIndependent_sub_zero`: affine independence of $n + 1$ points over a ring $k$ is equivalent to linear independence of the $n$ edge vectors $x_{i+1} - x_0$.
- `Affine.Simplex.ofLinearIndependentSubZero`: constructs an $n$-simplex from $n + 1$ points with linearly independent edge vectors from $x_0$.
- `Affine.Simplex.closedSimplex`: the closed simplex hull $\Delta(s) = \mathrm{conv}\{x_0, \dots, x_n\}$.
- `Affine.Simplex.faceSet`: the face hull $\Delta_K(s) = \mathrm{conv}\{x_i : i \in K\}$.
- `Affine.Simplex.existsUnique_barycentric_coords`: unique existence of barycentric coordinates for every point in a closed simplex.
- `Affine.Simplex.barycentricEquiv`: canonical equivalence between barycentric coordinate tuples and `Affine.Simplex.closedSimplex`.
- `Affine.Simplex.faceCentroid`: the barycenter $b_K(s)$ of the face $\Delta_K(s)$ ($0$ at $K = \emptyset$).
- `Finpartition.sum_parts_top_of_nonempty`: summing over the parts of $\top$ on a nonempty finite set evaluates at the whole set.
- `Finpartition.sum_parts_bot`: summing over the parts of $\bot$ sums over singleton parts.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Barvinok 2002](https://doi.org/10.1090/gsm/054), *A Course in Convexity*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*


### Arbitrary-Vertex Omission Charts and Open-Face Simplices

`PaperLib.LinearAlgebra.AffineSpace.SimplexOmitChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/AffineSpace/SimplexOmitChart.lean) · 40 public theorems · 3 definitions · 452 lines

This module develops arbitrary-vertex coordinate omission charts for the standard simplex over any finite vertex index type $\iota$ with decidable equality:

- Equips $\{j : \iota \mid j \ne j_0\} \to \mathbb{R}$ with Euclidean $L^2$ geometry (`EuclideanSpace ℝ {j : ι // j ≠ j₀}`) and defines `Affine.Simplex.omitChartSet j₀` as non-negative vectors summing to strictly less than $1$, proving convexity, nonemptiness ($0 \in \mathrm{omitChartSet}\,j_0$), the Euclidean $L^2$ bounds $\|u\| < 1$ and $\|u\| \le 1$, boundedness, Borel measurability, and $\mathrm{int}(\mathrm{omitChartSet}\,j_0) = \{u \mid (\forall j,\ 0 < u_j) \wedge \sum_{j \ne j_0} u_j < 1\}$;
- Constructs the continuous affine extension `Affine.Simplex.omitExtend j₀` placing $1 - \sum_{j \ne j_0} u_j$ at $j_0$, with linear part, unit coordinate sum, continuity, Fréchet differentiability with directional derivatives $e_j - e_{j_0}$, injectivity, and left-inverse continuous linear projection `Affine.Simplex.omitProject j₀`;
- Establishes bijections from `Affine.Simplex.omitChartSet j₀` onto $\{w \in \Delta(\mathrm{StdSimplex}) \mid 0 < w_{j_0}\}$ and from `interior (omitChartSet j₀)` onto $\{w \in \Delta(\mathrm{StdSimplex}) \mid \forall i,\ 0 < w_i\}$, plus compatibility at $\iota = \mathrm{Fin}(k + 1)$, $j_0 = 0$ with `Affine.Simplex.coordBarycentric`;
- Exhibits concrete nontrivial non-vacuity and separation witnesses on $\mathrm{Fin}\,3$ omitting vertex $1$.

**Main declarations**

- `Affine.Simplex.omitChartSet`: open-opposite-face Euclidean chart domain $\{u \in \mathbb{R}^{\iota \setminus \{j_0\}} \mid (\forall j,\ 0 \le u_j) \wedge \sum_{j \ne j_0} u_j < 1\}$.
- `Affine.Simplex.interior_omitChartSet`: interior characterization of `Affine.Simplex.omitChartSet`.
- `Affine.Simplex.omitExtend`: continuous affine extension restoring $1 - \sum_{j \ne j_0} u_j$ at $j_0$.
- `Affine.Simplex.omitProject`: continuous linear projection dropping coordinate $j_0$.
- `Affine.Simplex.bijOn_omitExtend_omitChartSet`: bijection between `Affine.Simplex.omitChartSet j₀` and $\{w \in \Delta(\mathrm{StdSimplex}) \mid 0 < w_{j_0}\}$.
- `Affine.Simplex.bijOn_omitExtend_interior`: bijection between `interior (Affine.Simplex.omitChartSet j₀)` and $\{w \in \Delta(\mathrm{StdSimplex}) \mid \forall i,\ 0 < w_i\}$.
- `Affine.Simplex.omitExtend_zero_eq_coordBarycentric`: identifies `Affine.Simplex.omitExtend (0 : Fin (k + 1))` with `Affine.Simplex.coordBarycentric`.
- `Affine.Simplex.instNontrivialOmitChartSetFinThree`, `Affine.Simplex.quarter_mem_interior_omitChartSet_fin_three`, `Affine.Simplex.single_zero_notMem_omitChartSet_fin_three`: concrete witnesses on $\mathrm{Fin}\,3$ omitting vertex $1$.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Direction Equivalences, Cardinality of Affine Subspaces, and Constant-Sum Hyperplanes

`PaperLib.LinearAlgebra.AffineSpace.SubspaceCardinality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/AffineSpace/SubspaceCardinality.lean) · 70 public theorems · 6 definitions · 820 lines

This module constructs the canonical basepoint translation equivalence between a nonempty affine subspace and its direction submodule, deduces set-theoretic finiteness and cardinal-power cardinality formulas over division rings, and develops the coordinate-elimination bijection and dimension theory for constant-sum level sets and constant-sum affine hyperplanes in finitely indexed coordinate spaces, bridging the zero-sum direction submodule to `TauCeti.singleParityCheckCode`.

**Main declarations**

- `AffineSubspace.directionEquiv`: canonical translation bijection `s.direction ≃ s` determined by a basepoint `p ∈ s`.
- `AffineSubspace.finite_iff_finite_direction`, `AffineSubspace.lift_cardinalMk_eq_lift_cardinalMk_direction`, `AffineSubspace.cardinalMk_eq_cardinalMk_direction`, `AffineSubspace.natCard_eq_natCard_direction`, `AffineSubspace.card_eq_card_direction`: finiteness and set-theoretic (`Cardinal.mk`) as well as finite (`Nat.card`, `Fintype.card`) cardinality transfer between a nonempty affine subspace and its direction submodule.
- `AffineSubspace.lift_cardinalMk_eq_pow_finrank_direction`, `AffineSubspace.exists_lift_cardinalMk_eq_pow`, `AffineSubspace.cardinalMk_eq_pow_finrank_direction`, `AffineSubspace.exists_cardinalMk_eq_pow`, `AffineSubspace.natCard_eq_pow_finrank_direction`, `AffineSubspace.exists_natCard_eq_pow`, `AffineSubspace.card_eq_pow_finrank_direction`, `AffineSubspace.fintypeCard_eq_pow_finrank_direction`: set-theoretic (`Cardinal.mk s = Cardinal.mk K ^ Module.finrank K s.direction`) and finite (`Nat.card`, `Fintype.card`) power cardinality formulas over division rings.
- `sumEqEquivCompl`, `Submodule.zeroSum`, `Submodule.zeroSum_self_eq_singleParityCheckCode`, `Submodule.zeroSumLinearEquivCompl`: coordinate-elimination bijection `{f : I → A // ∑ i : I, f i = a} ≃ ({i : I // i ≠ i₀} → A)` over any additive commutative group, zero-sum submodule `Submodule.zeroSum R M I` over any semiring $R$ and additive commutative monoid $M$ (bridged at $M = R$ to `TauCeti.singleParityCheckCode R I`), and $R$-linear isomorphism `Submodule.zeroSum R M I ≃ₗ[R] ({i : I // i ≠ i₀} → M)` over any semiring $R$ and additive commutative group $M$, together with `lift_cardinalMk_sum_eq_pow_card_sub_one`, `cardinalMk_sum_eq_pow_card_sub_one`, `natCard_sum_eq_pow_card_sub_one`, `card_sum_eq_pow_card_sub_one`, and `fintypeCard_sum_eq_pow_card_sub_one`.
- `AffineSubspace.sumEq`: constant-sum affine hyperplane `{f : I → R | ∑ i : I, f i = a}` in `I → R`, with `AffineSubspace.mem_direction_sumEq_iff`, `AffineSubspace.direction_sumEq_eq_zeroSum`, `AffineSubspace.direction_sumEq_eq_singleParityCheckCode`, `AffineSubspace.directionSumEqLinearEquivCompl`, `AffineSubspace.finrank_direction_sumEq`, `AffineSubspace.lift_cardinalMk_sumEq`, `AffineSubspace.cardinalMk_sumEq`, `AffineSubspace.natCard_sumEq`, `AffineSubspace.card_sumEq`, and `AffineSubspace.fintypeCard_sumEq`.
- `AffineSubspace.cardinalMk_sumEq_zmod_three`, `AffineSubspace.natCard_sumEq_zmod_three`, `AffineSubspace.finrank_direction_sumEq_zmod_three`, `AffineSubspace.instNontrivialSumEqZModThree`, `AffineSubspace.nontrivial_sumEq_zmod_three`, `AffineSubspace.zero_notMem_sumEq_zmod_three_one`: concrete realization and non-vacuity / non-tautology witnesses on `AffineSubspace.sumEq (ZMod 3) (Fin 3) 1`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*


