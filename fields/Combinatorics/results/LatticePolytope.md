# Lattice Polytope

Area `PaperLib.Combinatorics.LatticePolytope` of DeepMind's PaperLib: 45 modules, 1,771 public theorems, 392 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineNormalizedVolume` | 44 | Normalized Volume and Affine Index of Rational Polytopes |
| `ArborPolytope` | 116 | Arbors, Indexed Rooted Block Trees, Polytopes, and Chapoton's Generating Polynomial |
| `BraunFormula` | 20 | Braun's Free-Sum Formula for Ehrhart Series and $h^*$-Polynomials |
| `ConeOver` | 30 | Cones over Lattice Polytopes and the Integer Decomposition Property |
| `ConeReflexive` | 24 | Reflexive Lattice Polytopes via Cone Interiors, Affine Free Sums, and Separating Witnesses |
| `ConvexScaling` | 29 | Linear-Growth Convex Scaling Obstructions |
| `DiophantineCone` | 22 | Half-Open Diophantine Cones and Polyhedral Cross-Section Decompositions |
| `DiophantineReciprocity` | 24 | Linear Diophantine Reciprocity |
| `Ehrhart` | 81 | Ehrhart Theory for Lattice Polytopes and Bounded Subsets |
| `EhrhartAsymptotics` | 10 | Ehrhart Asymptotics and Abelian Series Limits of Rational Polytopes |
| `EhrhartReciprocity` | 39 | Ehrhart–Macdonald Reciprocity and Stanley's Nonnegativity Theorem for Lattice Polytopes |
| `EulerValuation` | 6 | Euler Valuations on Compact Convex Sets and Balanced-Circuit Convex-Hull Identities |
| `FreeSum` | 68 | Free Sums of Lattice Polytopes, Polar Duality, and Reflexivity |
| `HalfOpenEhrhart` | 45 | Interior Lattice Enumeration and Half-Open Simplicial Ehrhart Theory |
| `IntegralEquiv` | 42 | Integral Equivalence, Ehrhart Polynomials, Order Polynomials, and Normalized Volume |
| `LatticeSize` | 60 | Lattice Width, Lattice Size, and Fundamental Row Inequalities |
| `MagicPositivity` | 64 | Magic Positivity of Polynomials and the $m$-Index of Lattice Polytopes |
| `MagicRealRootedness` | 45 | Magic Transform, Canonical Ehrhart Polynomials, and Brändén's Real-Rootedness Theorem |
| `MakhlinLatticeSplitting` | 21 | Makhlin's Lattice Splitting Lemma for Type-B Polytopes |
| `MakhlinPolytope` | 21 | Type-C FFLV Polytopes and Makhlin's Type-B Polytopes |
| `NormalizedVolume` | 40 | Normalized Lattice Volume and Ehrhart Leading-Coefficient Asymptotics |
| `PlanarIDP` | 7 | Planar Lattice Polytopes and the Integer Decomposition Property |
| `PolarDual` | 68 | Polar Duality, Reflexivity, and Unimodular Linear Transport for Lattice Polytopes |
| `PolarPreorder` | 58 | Polar Preorder Polytopes and the Athanasiadis–Chapoton Opposite-Preorder Conjecture |
| `PolyhedralGrowth` | 36 | Constructive $\mathbb{N}$-Rationality of Polyhedral Growth Series |
| `PolyhedralSet` | 57 | Polyhedral Sets in Integer Lattices and Cooper's Quantifier Elimination |
| `PyramidEhrhart` | 24 | Ehrhart Lattice-Point Sums and Volume Threshold Bounds for Polytope Pyramids |
| `RationalEhrhart` | 15 | Rational Polytope Ehrhart Rationality and Pole-Order Bounds |
| `RationalEhrhartExt` | 19 | General Rational Ehrhart Theory and Ehrhart–Macdonald Reciprocity |
| `RationalPolytope` | 52 | Rational Polytopes, Denominators, and Rational Cone Intersections |
| `RationalSimplexEhrhart` | 18 | Open Ehrhart Counts and Simplicial Rational Ehrhart–Macdonald Reciprocity |
| `RationalTriangulation` | 6 | Visible-Facet Covers, Simplicial Subdivisions, and Half-Open Partitions |
| `Reflexive` | 42 | Ehrhart Polynomials, Reflexive Polarity, Hibi's Boundary Formula, and CL-Polytopes |
| `RelativeVolume` | 24 | Intrinsic Relative Volume of Polytopes |
| `ShiftedPolytope` | 107 | Shifted Rational Polytopes and One-Dimensional Obstructions |
| `SimplicialCone` | 23 | Half-Open Simplicial Cone Decomposition |
| `SimplicialEhrhart` | 39 | Simplicial Cone Decomposition and Ehrhart's Theorem for Lattice Polytopes |
| `SymmetricIDP` | 40 | Symmetric Lattice Polytopes and the Integer Decomposition Property |
| `SymplecticDyckPath` | 72 | Symplectic Dyck Paths and Triangular FFLV Coordinates |
| `Triangulation` | 14 | Half-Open Simplices and Polytope Triangulations |
| `Unimodular` | 63 | Primitive Integer Vectors, Lattice Segments, and Unimodular Equivalences |
| `UnimodularSimplex` | 8 | Unimodular Lattice Simplices and Open-Simplex Lattice Enumeration |
| `UnimodularTriangulation` | 21 | Unimodular Triangulations and Stanley's $h^*$-Polynomial Theorem |
| `VeryAmple` | 69 | Integer Decomposition Property, Very Ampleness, and Unimodality of $h^*$-Vectors |
| `ZonotopeEhrhart` | 38 | Ehrhart Theory for Matrix Zonotopes and Stanley's Zonotope Theorem |

### Normalized Volume and Affine Index of Rational Polytopes

`PaperLib.Combinatorics.LatticePolytope.AffineNormalizedVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/AffineNormalizedVolume.lean) · 44 public theorems · 9 definitions · 1,057 lines

Flags: 3 formalization caveats

This module develops, under standard Lean axioms, the coordinatewise rational inclusion, affine index, direction integer-lattice bases, and intrinsic relative and lattice-normalized volumes of rational convex polytopes $P \subseteq \mathbb{R}^\iota$ indexed by a finite coordinate type $\iota$, following E. Ehrhart (1962), *C. R. Acad. Sci. Paris* 254, 616--618; P. McMullen (1978), *Arch. Math.* 31, 509--516; M. Beck and S. Robins (2015), *Computing the Continuous Discretely*, 2nd ed., Springer, Chapters 3 and 5; and W. Bruns and J. Gubeladze (2009), *Polytopes, Rings, and K-Theory*, Springer, Section 6.C.

**Main declarations**

- `LatticePolytope.ratVecCast`, `LatticePolytope.IsNonemptyRationalPolytope`, `LatticePolytope.affineIndex`: coordinatewise rational inclusion $\mathbb{Q}^\iota \to \mathbb{R}^\iota$, rational convex polytopes, compactness/boundedness/measurability, rationality of the standard simplex `Set.range fun s : Convexity.StdSimplex ℝ ι ↦ ⇑s.weights`, and the subgroup divisibility criterion $((t \cdot \mathrm{aff}_{\mathbb{R}}(P)) \cap \mathbb{Z}^\iota \neq \emptyset) \iff \mathrm{affineIndex}(P) \mid t$.
- `LatticePolytope.HasIntLatticeBasis`, `LatticePolytope.IsNonemptyRationalPolytope.hasIntLatticeBasis`, `LatticePolytope.addHaar_eq_of_intLatticeBasis`, `LatticePolytope.relVolume`, `LatticePolytope.relVolume_eq_of_mem_affineSpan`, `LatticePolytope.relNormalizedVolume`: existence of $\mathbb{Z}$-bases of $\mathrm{vectorSpan}_{\mathbb{R}}(P) \cap \mathbb{Z}^\iota$ forming $\mathbb{R}$-bases of $\mathrm{vectorSpan}_{\mathbb{R}}(P)$, unimodular basis independence of the associated Haar measure, and translation-independent relative and normalized volumes.
- `LatticePolytope.affineDim_stdSimplex`, `LatticePolytope.relVolume_stdSimplex`, `LatticePolytope.relNormalizedVolume_stdSimplex`, `LatticePolytope.relNormalizedVolume_eq_relVolume_div_stdSimplex`, `LatticePolytope.relNormalizedVolume_eq_addHaar_div_stdSimplex`: exact evaluation $\mathrm{relVolume}(\Delta_\iota) = (|\iota| - 1)!^{-1}$ and $\mathrm{relNormalizedVolume}(\Delta_\iota) = 1$ on the standard simplex, together with Haar-measure-independent volume-ratio identities for full-dimensional subsets of $\Delta_\iota$.
- `LatticePolytope.affineIndex_stdSimplex`, `LatticePolytope.halfShiftSegment`, `LatticePolytope.affineIndex_halfShiftSegment`, `LatticePolytope.relVolume_halfShiftSegment`, `LatticePolytope.relNormalizedVolume_halfShiftSegment`: concrete evaluations on the standard simplex and the half-shifted vertical segment $\{1/2\} \times [0, 1] \subseteq \mathbb{R}^2$.

**Literature-linked results**

- *theorem, close match* — Scaling invariance, unimodular equivalence preservation, and lattice-basis formulas for relative normalized volume. (44 declarations; Beck & Robins 2015; Gubeladze & Bruns 2009; McMullen 1978; Macdonald 1963)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [McMullen 1978](https://doi.org/10.1007/bf01226481), *Lattice invariant valuations on rational polytopes*; [Macdonald 1963](https://doi.org/10.1017/s0305004100003716), *The volume of a lattice polyhedron*


### Arbors, Indexed Rooted Block Trees, Polytopes, and Chapoton's Generating Polynomial

`PaperLib.Combinatorics.LatticePolytope.ArborPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/ArborPolytope.lean) · 116 public theorems · 21 definitions · 1,386 lines

Flags: states conjecture(s)

This module develops the foundational theory of Frédéric Chapoton's arbors, indexed rooted block trees, arbor polytopes $\mathcal{Q}_\tau \subseteq \mathbb{R}^\iota$, integer lattice points $\mathcal{Q}_\tau \cap \mathbb{Z}^\iota$, and nonzero-coordinate generating polynomials $h_R(\tau, X)$ on a finite ground type $\iota$ under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Nonzero-coordinate weight (`PaperLib.Combinatorics.nonzeroCount`)**: Hamming support size $|\{i \in \iota : x_i \neq 0\}|$ for integer tuples $x : \iota \to \mathbb{Z}$, with zero characterization, constant-tuple evaluation, cardinality bound, and bijection invariance.
2. **Indexed rooted block trees (`PaperLib.Combinatorics.BlockTree`, `PaperLib.Combinatorics.BlockTree.descendantUnion`, `PaperLib.Combinatorics.BlockTree.polytope`, `PaperLib.Combinatorics.BlockTree.intPoints`, `PaperLib.Combinatorics.BlockTree.latticeFinset`, `PaperLib.Combinatorics.BlockTree.hPoly`)**: finite vertex type `Vert` carrying a possibly-empty block assignment `block : Vert → Finset ι` partitioning `ι` by unique membership and a rooted tree `(tree, isTree, root)`, together with descendant unions, convexity, closedness, coordinate upper bound $x_i \le |\iota|$, compactness, boundedness, finiteness of integer lattice points, semiring functoriality of $h_R(B, X)$, evaluations at $0$ and $1$, and exact degree $|\iota|$ over characteristic-zero semirings.
3. **Star block trees (`PaperLib.Combinatorics.BlockTree.starOfBlocks`)**: star block-tree constructor on `Vert := Option L` centered at `none` for any finite leaf type `L` (including empty `L`), with explicit leaf descendant unions and reduced polytope and integer-lattice inequality characterizations.
4. **Strict arbors and bidirectional bridge (`PaperLib.Combinatorics.Arbor`, `PaperLib.Combinatorics.Arbor.toBlockTree`, `PaperLib.Combinatorics.BlockTree.toArbor`)**: rooted trees on the nonempty blocks of a `Finpartition` of `ι`, canonical embedding `Arbor.toBlockTree` and inverse `BlockTree.toArbor` (for nonempty-block trees) preserving `polytope`, `intPoints`, `latticeFinset`, and `hPoly`, and delegation of arbor polytope and generating-polynomial properties through `toBlockTree`.
5. **Chapoton's Conjecture 0.1 and `Fin 2` witnesses (`PaperLib.Combinatorics.Arbor.ChapotonConjecture`, `PaperLib.Combinatorics.Arbor.indiscrete`, `PaperLib.Combinatorics.Arbor.chainFinTwo`)**: canonical `Prop` formulation of palindromicity and unimodality, plus explicit `Fin 2` evaluations $1 + 4 X + X^2$ and $1 + 3 X + X^2$, polytope and polynomial separation, `Polynomial.IsSelfReciprocal`, and `IsUnimodalFin`.

**Main definitions**

- `PaperLib.Combinatorics.nonzeroCount`: Hamming support size of an integer tuple `ι → ℤ`.
- `PaperLib.Combinatorics.BlockTree`, `PaperLib.Combinatorics.instFintypeVert`: indexed rooted block tree with possibly empty blocks and its `Fintype` instance on `Vert`.
- `PaperLib.Combinatorics.BlockTree.descendantUnion`, `PaperLib.Combinatorics.BlockTree.polytope`, `PaperLib.Combinatorics.BlockTree.intPoints`, `PaperLib.Combinatorics.BlockTree.latticeFinset`, `PaperLib.Combinatorics.BlockTree.hPoly`: block-tree subtree unions, real polytope, integer lattice points, lattice finset, and nonzero-coordinate generating polynomial.
- `PaperLib.Combinatorics.BlockTree.starOfBlocks`: star block tree on `Option L`.
- `PaperLib.Combinatorics.Arbor`, `PaperLib.Combinatorics.Arbor.descendantUnion`, `PaperLib.Combinatorics.Arbor.toBlockTree`, `PaperLib.Combinatorics.BlockTree.toArbor`: strict arbors and bidirectional bridge with `BlockTree`.
- `PaperLib.Combinatorics.Arbor.polytope`, `PaperLib.Combinatorics.Arbor.intPoints`, `PaperLib.Combinatorics.Arbor.latticeFinset`, `PaperLib.Combinatorics.Arbor.hPoly`: strict arbor polytope, integer lattice points, lattice finset, and generating polynomial.
- `PaperLib.Combinatorics.Arbor.ChapotonConjecture`: Chapoton's palindromicity and unimodality conjecture for `Arbor (Fin n)`.
- `PaperLib.Combinatorics.Arbor.indiscrete`, `PaperLib.Combinatorics.Arbor.chainFinTwo`: indiscrete and two-vertex chain separation witnesses.

**Main results**

- `PaperLib.Combinatorics.BlockTree.disjoint_block`, `PaperLib.Combinatorics.BlockTree.biUnion_block`, `PaperLib.Combinatorics.BlockTree.block_injective_of_nonempty`: block-partition properties.
- `PaperLib.Combinatorics.BlockTree.convex_polytope`, `PaperLib.Combinatorics.BlockTree.isClosed_polytope`, `PaperLib.Combinatorics.BlockTree.isCompact_polytope`, `PaperLib.Combinatorics.BlockTree.isBounded_polytope`, `PaperLib.Combinatorics.BlockTree.finite_intPoints`: convexity, compactness, and lattice finiteness of block-tree polytopes.
- `PaperLib.Combinatorics.BlockTree.hPoly_map`, `PaperLib.Combinatorics.BlockTree.eval_zero_hPoly`, `PaperLib.Combinatorics.BlockTree.eval_one_hPoly`, `PaperLib.Combinatorics.BlockTree.natDegree_hPoly`: functoriality, evaluations, and exact degree `Fintype.card ι`.
- `PaperLib.Combinatorics.Arbor.toBlockTree_polytope`, `PaperLib.Combinatorics.Arbor.toBlockTree_intPoints`, `PaperLib.Combinatorics.Arbor.toBlockTree_latticeFinset`, `PaperLib.Combinatorics.Arbor.toBlockTree_hPoly` and `PaperLib.Combinatorics.BlockTree.toArbor_polytope`, `PaperLib.Combinatorics.BlockTree.toArbor_intPoints`, `PaperLib.Combinatorics.BlockTree.toArbor_latticeFinset`, `PaperLib.Combinatorics.BlockTree.toArbor_hPoly`: polytope and polynomial equivalence.
- `PaperLib.Combinatorics.BlockTree.mem_polytope_starOfBlocks`, `PaperLib.Combinatorics.BlockTree.mem_latticeFinset_starOfBlocks`: star block-tree inequality characterizations.
- `PaperLib.Combinatorics.Arbor.polytope_indiscrete_fin_two_ne_chainFinTwo`, `PaperLib.Combinatorics.Arbor.hPoly_indiscrete_fin_two_ne_chainFinTwo_nat`, `PaperLib.Combinatorics.Arbor.isSelfReciprocal_hPoly_indiscrete_fin_two`, `PaperLib.Combinatorics.Arbor.isUnimodalFin_hPoly_indiscrete_fin_two`, `PaperLib.Combinatorics.Arbor.isSelfReciprocal_hPoly_chainFinTwo`, `PaperLib.Combinatorics.Arbor.isUnimodalFin_hPoly_chainFinTwo`: `Fin 2` separation and Chapoton-conjecture witnesses.

**Literature-linked results**

- *conjecture, exact match* — Open Chapoton positivity conjecture for generating polynomials attached to finite arbors. (1 declaration; Stanley 1986; Postnikov 2009)
- *theorem, close match* — Structural properties of arbor polytopes, functoriality of generating polynomials, and characterizations of Chapoton's conjecture. (64 declarations; Stanley 1986; Postnikov 2009; Müller 1996)
- *theorem, close match* — Bijections, refinement invariances, and combinatorial identifications between rooted block trees and arbors. (52 declarations; Stanley 1986; Postnikov 2009)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Müller 1996](https://doi.org/10.1007/bf02592097), *On the partial order polytope of a digraph*


### Braun's Free-Sum Formula for Ehrhart Series and $h^*$-Polynomials

`PaperLib.Combinatorics.LatticePolytope.BraunFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/BraunFormula.lean) · 20 public theorems · 1 definitions · 825 lines

This module proves Braun's 2006 multiplicative formula for the Ehrhart $h^*$-polynomial of a free sum when one summand is a reflexive lattice polytope, together with its extensions to finite indexed free sums and $n$-fold iterated free sums under standard Lean axioms:

1. **Integer Polar Gauge and Shell Decomposition**: for a reflexive polytope $Q_1$ with polar vertex set $T$, the integer gauge $\gamma_T(z_1) = \max_{w \in T} \max(0, -\langle z_1, w\rangle)$ characterizes dilation membership $z_1 \in j Q_1 \cap \mathbb{Z}^\iota \iff \gamma_T(z_1) \le j$ and yields Braun's shell convolution formula `LatticePolytope.ehrCount_freeSum_eq_sum`.
2. **Ehrhart Series and $h^*$-Polynomial Multiplicativity**: $\mathrm{Ehr}_{Q_1 \oplus Q_2}(X) = (1 - X)\,\mathrm{Ehr}_{Q_1}(X)\,\mathrm{Ehr}_{Q_2}(X)$, $h^*(Q_1 \oplus Q_2; X) = h^*(Q_1; X)\,h^*(Q_2; X)$, indexed product formulas over arbitrary finite index types, and $h^*(Q^{\oplus n}; X) = h^*(Q; X)^n$ for all $n \in \mathbb{N}$.
3. **Witnesses and Sharpness**: explicit Ehrhart counts and $h^*$-polynomials for $[-1, 1]$, $[-1, 1] \oplus [-1, 1]$, and $[-1, 2]$, together with the sharpness witness showing $[X^1] h^*([-1, 2] \oplus [-1, 2]; X) = 5 \neq 4 = [X^1] (h^*([-1, 2]; X)^2)$.

**Main declarations**

- `LatticePolytope.ehrCount_freeSum_eq_sum`, `LatticePolytope.ehrhartSeries_freeSum`.
- `LatticePolytope.hStarPoly_freeSum`, `LatticePolytope.hasEhrhartRationalSeries_freeSum`, `LatticePolytope.IsReflexive.hStarPoly_freeSum`, `LatticePolytope.IsReflexive.hasEhrhartRationalSeries_freeSum`.
- `LatticePolytope.hStarPoly_reindexPolytope`, `LatticePolytope.hasEhrhartRationalSeries_indexedFreeSum`, `LatticePolytope.hStarPoly_indexedFreeSum`, `LatticePolytope.hasEhrhartRationalSeries_iterFreeSum`, `LatticePolytope.hStarPoly_iterFreeSum`.
- `LatticePolytope.ehrCount_symmUnitInterval`, `LatticePolytope.hStarPoly_symmUnitInterval`, `LatticePolytope.hStarPoly_freeSum_symmUnitInterval`, `LatticePolytope.ehrCount_asymInterval`, `LatticePolytope.hStarPoly_asymInterval`, `LatticePolytope.ehrCount_freeSum_asymInterval_one`, `LatticePolytope.coeff_one_hStarPoly_freeSum_asymInterval_ne`.

**Literature-linked results**

- *theorem, close match* — Proof of Braun's multiplicative formula for the h*-polynomial of a free sum of reflexive lattice polytopes. (20 declarations; Stapledon 2017; Hibi 1992; Stanley 1992)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*; [Stapledon 2017](https://doi.org/10.1016/j.jcta.2017.04.004), *Counting lattice points in free sums of polytopes*; [Hibi 1992](https://doi.org/10.1007/bf01204726), *Note dual polytopes of rational convex polytopes*; [Stanley 1992](https://doi.org/10.1090/s0894-0347-1992-1157293-9), *Subdivisions and local ℎ-vectors*


### Cones over Lattice Polytopes and the Integer Decomposition Property

`PaperLib.Combinatorics.LatticePolytope.ConeOver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/ConeOver.lean) · 30 public theorems · 10 definitions · 721 lines

This module develops cones over convex sets and lattice polytopes $P \subseteq \mathbb{R}^\iota$ embedded at height $1$ inside $\mathbb{R}^{\mathrm{Option}\,\iota}$, their integer cone monoids $M(P) = \mathrm{cone}(P) \cap \mathbb{Z}^{\mathrm{Option}\,\iota}$, positive height gradings, Gordan finite generation, the integer decomposition property (`IsIDP`), unimodular affine and reindexing invariance, and the Hilbert-basis height-$1$ characterization under standard Lean axioms.

**Main declarations**

- Cone lifts, cones over subsets, and integer cone monoids: `LatticePolytope.coneLift`, `LatticePolytope.intConeLift`, `LatticePolytope.coneOver`, `LatticePolytope.coneOver_convexHull`, `LatticePolytope.mem_coneOver_iff`, `LatticePolytope.coneLift_zero_mem_coneOver_iff`, `LatticePolytope.coneLift_mem_coneOver_iff_of_pos`, `LatticePolytope.coneMonoid`, `LatticePolytope.mem_coneMonoid_iff_latticeSet`, `LatticePolytope.intConeLift_mem_coneMonoid_iff`, `LatticePolytope.hasPositiveGrading_coneMonoid`, `LatticePolytope.subsingleton_addUnits_coneMonoid`, `LatticePolytope.IsLatticePolytope.fg_coneMonoid`.
- Integer decomposition property and Hilbert basis characterization: `LatticePolytope.IsIDP`, `LatticePolytope.isIDP_iff_latticeSet`, `LatticePolytope.IsIDP.image_affineEquiv`, `LatticePolytope.isIDP_image_affineEquiv_iff`, `LatticePolytope.isIDP_reindexPolytope_iff`, `LatticePolytope.addIrreducible_of_height_one_coneMonoid`, `LatticePolytope.isIDP_iff_hilbertBasis_eq_height_one`, `LatticePolytope.IsLatticePolytope.isIDP_iff_hilbertBasis_eq_height_one`.

**Literature-linked results**

- *theorem, close match* — Height gradings, Gorenstein cone criteria, and characterizations of the integer decomposition property via cones. (30 declarations; Gubeladze & Bruns 2009; Viêt, Gubeladze & Bruns 1997; Ohsugi & Hibi 1998)

**Sources**: [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Viêt, Gubeladze & Bruns 1997](https://doi.org/10.1515/crll.1997.485.123), *Normal polytopes, triangulations, and Koszul algebras.*; [Ohsugi & Hibi 1998](https://doi.org/10.1006/jabr.1998.7476), *Normal Polytopes Arising from Finite Graphs*


### Reflexive Lattice Polytopes via Cone Interiors, Affine Free Sums, and Separating Witnesses

`PaperLib.Combinatorics.LatticePolytope.ConeReflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/ConeReflexive.lean) · 24 public theorems · 9 definitions · 761 lines

This module develops intrinsic reflexivity (`IsReflexivePolytope`) via interior lattice points of $\mathrm{cone}(P) \subseteq \mathbb{R}^{\mathrm{Option}\,\iota}$, positive-height interior slice characterizations, uniqueness of the interior lattice point, unimodular affine invariance, affine free sums (`affineFreeSum`), and benchmark lattice polytopes (`symmInterval1D`, `asymmInterval1D`, `reevesSimplex`) separating reflexivity, IDP, and lattice polytopes under standard Lean axioms.

**Main declarations**

- Reflexive polytopes via cone interiors: `LatticePolytope.IsReflexivePolytope`, `LatticePolytope.pos_none_of_mem_interior_coneOver`, `LatticePolytope.coneLift_mem_interior_coneOver_iff`, `LatticePolytope.mem_interior_coneOver_intCast_iff`, `LatticePolytope.IsReflexivePolytope.unique_interior_latticePoint`, `LatticePolytope.IsReflexivePolytope.existsUnique_interior_latticePoint`, `LatticePolytope.IsReflexivePolytope.image_affineEquiv`, `LatticePolytope.isReflexivePolytope_image_affineEquiv_iff`.
- Affine free sums and separating benchmark witnesses: `LatticePolytope.affineFreeSum`, `LatticePolytope.convexHull_affineFreeSum`, `LatticePolytope.isLatticePolytope_affineFreeSum`, `LatticePolytope.symmInterval1D`, `LatticePolytope.asymmInterval1D`, `LatticePolytope.reevesSimplex`, `LatticePolytope.isLatticePolytope_symmInterval1D`, `LatticePolytope.isIDP_symmInterval1D`, `LatticePolytope.isReflexivePolytope_symmInterval1D`, `LatticePolytope.isLatticePolytope_asymmInterval1D`, `LatticePolytope.isIDP_asymmInterval1D`, `LatticePolytope.not_isReflexivePolytope_asymmInterval1D`, `LatticePolytope.isLatticePolytope_reevesSimplex`, `LatticePolytope.not_isIDP_reevesSimplex`.

**Literature-linked results**

- *theorem, close match* — Uniqueness of the interior lattice point, positive-height interior characterizations, and unimodular invariances. (24 declarations; Hibi 1992; Haase & Melnikov 2006; Stanley 1980)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Hibi 1992](https://doi.org/10.1007/bf01204726), *Note dual polytopes of rational convex polytopes*; [Haase & Melnikov 2006](https://doi.org/10.1007/s00026-006-0283-9), *The Reflexive Dimension of a Lattice Polytope*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*


### Linear-Growth Convex Scaling Obstructions

`PaperLib.Combinatorics.LatticePolytope.ConvexScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/ConvexScaling.lean) · 29 public theorems · 1 definitions · 965 lines

Arbitrary-dimension obstructions to expressing linear-growth functions $f : \mathbb{N} \to \mathbb{R}$ as nonnegative linear combinations of Ehrhart counts $\mathrm{ehr}_{C_j}(s) = |s C_j \cap \mathbb{Z}^{\kappa_j}|$ of arbitrary convex sets $C_j \subseteq \mathbb{R}^{\kappa_j}$ (not assumed closed, bounded, or rational) with finite integer dilations.

**Main declarations**

- `rationalDilationPoints` (+ `_def`, `_iff`, subset, and subsingleton bound APIs)
- `triangle_quadratic_lower_bound`, `not_linearIndependent_of_linear_growth`, `rationalDilationPoints_eq_line_of_linear_growth`, `collinear_rationalDilationPoints_of_linear_growth`
- `exists_primitive_direction`, `collinear_lattice_line_reduction`, `ehrCount_eq_ncard_of_line_correspondence`, `int_dilation_ncard_lower_bound_of_Icc`
- `convex_disjoint_int_subset_Ioo`, `ncard_int_mem_smul_translate`, `finite_int_mem_smul_of_subset_Ioo`, `finite_int_mem_smul_of_convex_disjoint_int`, `abs_ncard_int_mem_smul_sub_length_le_one`, `subsingleton_sdiff_int_mem_smul_succ`, `ncard_int_mem_smul_succ_le_of_subset_Ioo`, `ncard_int_mem_smul_succ_le_of_convex_disjoint_int`
- `convex_ehrCount_linear_growth_dichotomy`, `not_eq_pos_comb_convex_ehrCount`, `not_eq_convex_ehrCount`

**Literature-linked results**

- *theorem, close match* — Obstructions showing linear-growth sequences need not be nonnegative combinations of convex Ehrhart scaling counts. (29 declarations; Beck & Robins 2015; Betke & McMullen 1985; McMullen 1978)

**Sources**: [Barvinok 2002](https://doi.org/10.1090/gsm/054), *A Course in Convexity*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Betke & McMullen 1985](https://doi.org/10.1007/bf01312545), *Lattice points in lattice polytopes*; [McMullen 1978](https://doi.org/10.1007/bf01226481), *Lattice invariant valuations on rational polytopes*


### Half-Open Diophantine Cones and Polyhedral Cross-Section Decompositions

`PaperLib.Combinatorics.LatticePolytope.DiophantineCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/DiophantineCone.lean) · 22 public theorems · 8 definitions · 692 lines

Geometric cone-decomposition infrastructure for homogeneous integer linear systems $\Phi \alpha = 0$ ($\Phi \in \mathbb{Z}^{\rho \times \mu}$) of full real row rank admitting a strictly positive integer solution: nonnegative and strictly positive Diophantine solution sets (`LatticePolytope.diophantineNSet`, `LatticePolytope.diophantinePosSet`), half-open integer simplicial cones (`LatticePolytope.halfOpenIntCone`), fundamental half-open parallelepipeds (`LatticePolytope.fundParallelepiped`), partial cone filtrations (`LatticePolytope.partialHalfOpenIntCone`), and the joint half-open simplicial cone partition of $\mathcal{S}_{\ge 0}(\Phi)$ and $\mathcal{S}_{> 0}(\Phi)$ (`LatticePolytope.exists_diophantine_cone_decomp`).

**Main declarations**

- `LatticePolytope.diophantineNSet`, `LatticePolytope.diophantinePosSet`, `LatticePolytope.mem_diophantineNSet_iff_real`: nonnegative and strictly positive integer solution cones of $\Phi \alpha = 0$.
- `LatticePolytope.halfOpenIntCone`, `LatticePolytope.fundParallelepiped`, `LatticePolytope.partialHalfOpenIntCone`: half-open integer cones, fundamental parallelepipeds, and inductive partial-ray subcones.
- `LatticePolytope.fundParallelepiped_le_sum`, `LatticePolytope.finite_fundParallelepiped`, `LatticePolytope.sub_mem_fundParallelepiped_compl`, `LatticePolytope.fundParallelepiped_add_unique`, `LatticePolytope.mem_halfOpenIntCone_iff_exists_fundParallelepiped`: coordinate bounds, finiteness, complement involution, and unique ray-reduction decomposition.
- `LatticePolytope.exists_diophantine_cone_decomp`: simultaneous finite linearly independent half-open integer cone partition of $\mathcal{S}_{\ge 0}(\Phi)$ and $\mathcal{S}_{> 0}(\Phi)$ extracted from the normalized cross-section polytope.
- ##, proved under standard Lean axioms (cf. R. P. Stanley, *Linear homogeneous Diophantine equations and magic labelings of graphs*, Duke Math. J. 40 (1973), 607--632; *Enumerative Combinatorics*, Vol. 1, Chapter 4):
- `\label{def:diophantine-cone-sets}`: `LatticePolytope.diophantineNSet`, `LatticePolytope.diophantinePosSet`, `LatticePolytope.halfOpenIntCone`, `LatticePolytope.fundParallelepiped`, `LatticePolytope.partialHalfOpenIntCone`.
- `\label{prop:diophantine-fund-parallelepiped}`: `LatticePolytope.fundParallelepiped_le_sum`, `LatticePolytope.finite_fundParallelepiped`, `LatticePolytope.sub_mem_fundParallelepiped_compl`, `LatticePolytope.fundParallelepiped_add_unique`, `LatticePolytope.mem_halfOpenIntCone_iff_exists_fundParallelepiped`, `LatticePolytope.partialHalfOpenIntCone_empty`, `LatticePolytope.partialHalfOpenIntCone_univ`, `LatticePolytope.partialHalfOpenIntCone_subset_insert`, `LatticePolytope.partialHalfOpenIntCone_add_ray_iff`, `LatticePolytope.le_of_mem_partialHalfOpenIntCone_diff`.
- `\label{thm:diophantine-cone-decomp}`: `LatticePolytope.exists_diophantine_cone_decomp`.

**Literature-linked results**

- *theorem, close match* — Stanley's structural decomposition of solution monoids to linear homogeneous Diophantine equations over pointed cones. (22 declarations; Stanley 1973; Gubeladze & Bruns 2009)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Stanley 1973](https://doi.org/10.1215/s0012-7094-73-04054-4), *Linear homogeneous Diophantine equations and magic labelings of graphs*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*


### Linear Diophantine Reciprocity

`PaperLib.Combinatorics.LatticePolytope.DiophantineReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/DiophantineReciprocity.lean) · 24 public theorems · 12 definitions · 1,174 lines

This module proves Stanley's linear Diophantine reciprocity theorem for homogeneous integer linear systems $\Phi \alpha = 0$ of full real row rank admitting a strictly positive integer solution. Built on the joint half-open simplicial cone partition of `DiophantineCone`, we define the multivariate and weighted univariate generating series (`LatticePolytope.diophantineNSeries`, `LatticePolytope.diophantinePosSeries`, `LatticePolytope.diophantineGradedNSeries`, `LatticePolytope.diophantineGradedPosSeries`) and the multivariate variable-inversion equivalence (`LatticePolytope.mvInvXAlgEquiv`), prove multivariate reciprocity in `FractionRing (MvPolynomial μ ℝ)` (`LatticePolytope.stanley_diophantine_reciprocity_mv`), deduce weighted univariate graded reciprocity and the minimal positive-solution shift identity in `RatFunc ℝ` (`LatticePolytope.stanley_diophantine_reciprocity_graded`, `LatticePolytope.stanley_diophantine_reciprocity_graded_shift`), and establish concrete positive and nonemptiness-sharpness witnesses.

**Main declarations**

- `LatticePolytope.diophantineNSeries`, `LatticePolytope.diophantinePosSeries`, `LatticePolytope.diophantineGradedNSet`, `LatticePolytope.diophantineGradedPosSet`, `LatticePolytope.diophantineGradedNSeries`, `LatticePolytope.diophantineGradedPosSeries`: multivariate and weighted univariate Diophantine generating series.
- `LatticePolytope.mvInvXAlgEquiv`, `LatticePolytope.fractionRing_eq_of_toMvPowerSeries_mul_eq`: $K$-algebra involution $X_j \mapsto X_j^{-1}$ on `FractionRing (MvPolynomial μ K)` and uniqueness of rational representatives of multivariate formal power series.
- `LatticePolytope.stanley_diophantine_reciprocity_mv`: Stanley's multivariate linear Diophantine reciprocity theorem over `FractionRing (MvPolynomial μ ℝ)`.
- `LatticePolytope.stanley_diophantine_reciprocity_graded`, `LatticePolytope.stanley_diophantine_reciprocity_graded_shift`: weighted univariate graded reciprocity in `RatFunc ℝ` and minimal positive-solution shift identity.
- `LatticePolytope.diophantine_reciprocity_midpoint_witness`, `LatticePolytope.diophantine_reciprocity_empty_pos_witness`: concrete positive witness on $x_0 + x_1 - 2 x_2 = 0$ and sharpness witness on $x_0 + x_1 = 0$.
- ##, proved under standard Lean axioms (cf. R. P. Stanley, *Linear homogeneous Diophantine equations and magic labelings of graphs*, Duke Math. J. 40 (1973), 607--632; *Enumerative Combinatorics*, Vol. 1, Chapter 4):
- `\label{def:diophantine-series}`: `LatticePolytope.diophantineNSeries`, `LatticePolytope.diophantinePosSeries`, `LatticePolytope.diophantineGradedNSet`, `LatticePolytope.diophantineGradedPosSet`, `LatticePolytope.diophantineGradedNSeries`, `LatticePolytope.diophantineGradedPosSeries`, `LatticePolytope.mvInvXAlgEquiv`.
- `\label{thm:stanley-diophantine-reciprocity-mv}`: `LatticePolytope.fractionRing_eq_of_toMvPowerSeries_mul_eq`, `LatticePolytope.stanley_diophantine_reciprocity_mv`.
- `\label{cor:stanley-diophantine-reciprocity-graded}`: `LatticePolytope.stanley_diophantine_reciprocity_graded`, `LatticePolytope.stanley_diophantine_reciprocity_graded_shift`.
- `\label{prop:diophantine-reciprocity-witnesses}`: `LatticePolytope.diophantine_reciprocity_midpoint_witness`, `LatticePolytope.diophantine_reciprocity_empty_pos_witness`.

**Literature-linked results**

- *theorem, close match* — Proof of Stanley's combinatorial reciprocity theorem relating nonnegative and strictly positive Diophantine solutions. (24 declarations; Stanley 1973; Stanley 1980)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1973](https://doi.org/10.1215/s0012-7094-73-04054-4), *Linear homogeneous Diophantine equations and magic labelings of graphs*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*


### Ehrhart Theory for Lattice Polytopes and Bounded Subsets

`PaperLib.Combinatorics.LatticePolytope.Ehrhart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/Ehrhart.lean) · 81 public theorems · 13 definitions · 1,415 lines

Flags: 1 formalization caveat

This module develops general Layer 3 Ehrhart theory for bounded subsets and lattice polytopes $P \subseteq \mathbb{R}^\iota$ indexed by a finite coordinate type $\iota$. It provides the integer-dilation lattice-point set $L_q(P) = qP \cap \mathbb{Z}^\iota$, its cardinality $\mathrm{ehr}_P(q)$, affine dimension $\dim_{\mathrm{aff}}(P)$, Cartesian products, reindexing, unimodular affine equivalences, constant-integer coordinate extensions, the formal Ehrhart power series $\mathrm{Ehr}_P(t)$, the intrinsic $h^*$-polynomial $h^*(P; t)$, rationality and polynomiality equivalences, convergent power-series evaluation for $|x| < 1$, the universal polynomial Ehrhart reciprocity identity, and the exact bridge to Stanley's order polytope Ehrhart theory in `PaperLib.Combinatorics.OrderPolytope.Ehrhart`.

**Main declarations**

- `LatticePolytope.latticeSet`, `LatticePolytope.ehrCount`: integer lattice points in the $q$-th dilation of $P \subseteq \mathbb{R}^\iota$ and their cardinality, with finiteness for bounded sets, dilation scaling, and exact identification with `Order.orderPolytopeLatticeCount`.
- `LatticePolytope.prodPolytope`, `LatticePolytope.reindexPolytope`, `LatticePolytope.constCoordPolytope`: Cartesian product in $\mathbb{R}^{\iota \oplus \kappa}$, coordinate reindexing, and constant-integer coordinate extension, with lattice-count and affine-dimension formulas.
- `LatticePolytope.affineDim`: affine dimension $\dim_{\mathbb{R}}(\mathrm{vectorSpan}_{\mathbb{R}}(P))$, bounded by $|\iota|$, equal to $|\iota|$ when $P$ has nonempty interior (in particular for `Order.orderPolytope`), additive on products, and invariant under positive dilations and affine equivalences.
- `LatticePolytope.IsUnimodularAffineEquiv`: affine equivalences preserving the integer lattice in both directions, preserving `ehrCount` and `affineDim`.
- `LatticePolytope.ehrhartSeries`, `LatticePolytope.hStarPolyAt`, `LatticePolytope.hStarPoly`, `LatticePolytope.HasEhrhartRationalSeries`: the formal Ehrhart series, intrinsic $h^*$-polynomial, rationality predicate, equivalence with polynomiality of degree $\le \dim_{\mathrm{aff}}(P)$, closure under order polytopes, products, dilations, unimodular equivalences, and constant-integer extensions.
- `LatticePolytope.hasSum_ehrCount_mul_pow`, `LatticePolytope.tsum_ehrCount_mul_pow`: analytic evaluation $\sum_{q=0}^{\infty} \mathrm{ehr}_P(q)\, x^q = h^*(P; x)/(1 - x)^{d + 1}$ for $|x| < 1$.
- `LatticePolytope.one_sub_X_pow_mul_neg_eval_series`, `LatticePolytope.ehrhartReciprocity_poly`: algebraic Ehrhart–Macdonald reciprocity relating the negative-integer evaluations $-p(-q)$ of a degree-$\le d$ Ehrhart polynomial to the reflected $h^*$-polynomial $(-1)^{d+1} X \cdot h^{\mathrm{rev}, d}(X)$.

**Literature-linked results**

- *theorem, close match* — Unimodular invariance, additivity, and foundational generating-series properties of Ehrhart lattice-point counts. (81 declarations; Beck & Robins 2015; Barvinok 2008; Macdonald 1963; Diaz & Robins 1997)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*; [Macdonald 1963](https://doi.org/10.1017/s0305004100003716), *The volume of a lattice polyhedron*; [Diaz & Robins 1997](https://doi.org/10.2307/2951842), *The Ehrhart Polynomial of a Lattice Polytope*


### Ehrhart Asymptotics and Abelian Series Limits of Rational Polytopes

`PaperLib.Combinatorics.LatticePolytope.EhrhartAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/EhrhartAsymptotics.lean) · 10 public theorems · 0 definitions · 791 lines

This module establishes, under standard Lean axioms, strict volume positivity, the Ehrhart--McMullen lattice-point density limit along multiples of the affine index, and the Abelian generating-series limit as $z \to 1^-$ for rational convex polytopes $P \subseteq \mathbb{R}^\iota$ over a finite coordinate type $\iota$, following E. Ehrhart (1962), *C. R. Acad. Sci. Paris* 254, 616--618; P. McMullen (1978), *Arch. Math.* 31, 509--516; M. Beck and S. Robins (2015), *Computing the Continuous Discretely*, 2nd ed., Springer, Chapters 3 and 5; and W. Bruns and J. Gubeladze (2009), *Polytopes, Rings, and K-Theory*, Springer, Section 6.C.

**Main declarations**

- `LatticePolytope.summable_ehrCount_mul_pow_of_isBounded`: summability of the Ehrhart series $\sum_{t \ge 0} \mathrm{ehr}_P(t)\, z^t$ for bounded $P \subseteq \mathbb{R}^\iota$ and $|z| < 1$.
- `LatticePolytope.IsNonemptyRationalPolytope.relVolume_pos`, `LatticePolytope.IsNonemptyRationalPolytope.relNormalizedVolume_pos`: strict positivity of intrinsic relative volume and normalized volume for every rational polytope.
- `LatticePolytope.IsNonemptyRationalPolytope.tendsto_ehrCount_mul_affineIndex_div_pow`: the Ehrhart--McMullen lattice-point density limit $\mathrm{ehr}_P(ms) / (ms)^d \to \mathrm{relVolume}(P)$ along multiples of $m = \mathrm{affineIndex}(P)$.
- `LatticePolytope.IsNonemptyRationalPolytope.tendsto_one_sub_pow_mul_tsum_ehrCount`, `IsNonemptyRationalPolytope.tendsto_one_sub_pow_mul_tsum_ehrCount_of_affineSpan_int`: the Abelian generating-series limit $(1 - z)^{d + 1} \sum_{t \ge 0} \mathrm{ehr}_P(t)\, z^t \to \mathrm{relNormalizedVolume}(P) / \mathrm{affineIndex}(P)$ as $z \to 1^-$.
- `LatticePolytope.tendsto_one_sub_pow_mul_tsum_ehrCount_stdSimplex`, `LatticePolytope.stdSimplex_fin_three_witness`, `LatticePolytope.tendsto_one_sub_pow_mul_tsum_ehrCount_halfShiftSegment`, `LatticePolytope.halfShiftSegment_limit_ne_relNormalizedVolume`: concrete asymptotic evaluations on $\Delta_\iota$, $\Delta_{\mathrm{Fin}\, 3}$, and $\{1/2\} \times [0, 1] \subseteq \mathbb{R}^2$ demonstrating sharpness of the denominator `affineIndex P`.

**Literature-linked results**

- *theorem, close match* — Leading-coefficient volume asymptotics and degree bounds for Ehrhart polynomials of lattice polytopes. (10 declarations; McMullen 1978; Beck & Robins 2015; Gubeladze & Bruns 2009)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [McMullen 1978](https://doi.org/10.1007/bf01226481), *Lattice invariant valuations on rational polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*


### Ehrhart–Macdonald Reciprocity and Stanley's Nonnegativity Theorem for Lattice Polytopes

`PaperLib.Combinatorics.LatticePolytope.EhrhartReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/EhrhartReciprocity.lean) · 39 public theorems · 5 definitions · 1,440 lines

This module proves Ehrhart–Macdonald reciprocity and Stanley's $h^*$-vector nonnegativity theorem for every nonempty lattice polytope $P = \mathrm{conv}(\mathrm{inc}(S)) \subseteq \mathbb{R}^\iota$ ($\iota$ finite) under standard Lean axioms, building on the half-open simplicial framework of `PaperLib.Combinatorics.LatticePolytope.HalfOpenEhrhart`:

1. **Decomposition**: `LatticePolytope.exists_triangulation_latticePolytope`, `LatticePolytope.exists_halfOpenDecomposition_latticePolytope`.
2. **Main theorems**: `LatticePolytope.hStarPoly_latticePolytope_eq_sum_maskedParallelepiped`, `LatticePolytope.hStarPoly_latticePolytope_coeff_nonneg`, `LatticePolytope.one_sub_X_pow_mul_interiorLatticeSeries_latticePolytope`, `LatticePolytope.ehrhartReciprocity_latticePolytope`, `LatticePolytope.coeff_hStarPoly_affineDim_eq_interiorLatticeCount_one`.
3. **Planar witnesses**: unit square $[0, 1]^2$, $3\Delta_2$, and segment $[(0, 0), (2, 0)]$.
4. **Arbitrary-dimensional families**: unit cube $[0, 1]^d$ and standard unimodular simplex $\Delta_d$ in $\mathbb{R}^d$ for all $d \in \mathbb{N}$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_triangulation_latticePolytope`, `exists_halfOpenDecomposition_latticePolytope`, `hStarPoly_latticePolytope_eq_sum_maskedParallelepiped`, `hStarPoly_latticePolytope_coeff_nonneg`, `one_sub_X_pow_mul_interiorLatticeSeries_latticePolytope`, `ehrhartReciprocity_latticePolytope`, `coeff_hStarPoly_affineDim_eq_interiorLatticeCount_one`, `interiorLatticeCount_pos_iff_coeff_hStarPoly_affineDim_pos`, `unitSquarePolytope_interiorLatticeCount_one`, `unitSquarePolytope_interiorLatticeCount_two`, `unitSquarePolytope_coeff_two_hStarPoly`, `tripleSimplex_interiorLatticeCount_one`, `tripleSimplex_coeff_two_hStarPoly`, `segmentFinTwo_affineDim`, `segmentFinTwo_interior_eq_empty`, `segmentFinTwo_interiorLatticeCount_one`, `segmentFinTwo_coeff_one_hStarPoly`, `unitCube`, `unitCube_def`, `unitCubeVertices`, `unitCubeVertices_def`, `unitCubeVertices_nonempty`, `unitCube_eq_latticePolytope`, `unitCube_interior_eq`, `unitCube_affineDim`, `unitCube_ehrCount`, `unitCube_interiorLatticeCount`, `unitCube_ehrhartPoly`, `unitCube_ehrhartReciprocity`, `stdSimplex`, `stdSimplex_def`, `stdSimplexVertices`, `stdSimplexVertices_def`, `stdSimplexVertices_nonempty`, `stdSimplexVertices_card`, `stdSimplexVertices_affineIndependent`, `stdSimplex_eq_latticePolytope`, `stdSimplex_affineDim`, `stdSimplex_hStarPoly`, `stdSimplex_ehrCount` …

**Literature-linked results**

- *theorem, close match* — Proof of the Ehrhart-Macdonald reciprocity law and Stanley's nonnegativity theorem for h*-polynomial coefficients. (39 declarations; Macdonald 1963; Stanley 1980; Stanley 1973)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*; [Macdonald 1963](https://doi.org/10.1017/s0305004100003716), *The volume of a lattice polyhedron*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Stanley 1973](https://doi.org/10.1215/s0012-7094-73-04054-4), *Linear homogeneous Diophantine equations and magic labelings of graphs*


### Euler Valuations on Compact Convex Sets and Balanced-Circuit Convex-Hull Identities

`PaperLib.Combinatorics.LatticePolytope.EulerValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/EulerValuation.lean) · 6 public theorems · 0 definitions · 717 lines

This module establishes the Hadwiger–Groemer Euler valuation identity on finite families of compact convex subsets of $\mathbb{R}^\kappa$ ($\kappa$ finite), exhibits sharpness counterexamples showing that neither convexity nor compactness can be omitted, and derives the inclusion-exclusion identities for indicator functions and Ehrhart lattice-point counts of vertex-deleted convex hulls associated with balanced affine dependencies.

**Main declarations**

- `LatticePolytope.sum_ite_mem_eq_zero_imp_nonempty`, `LatticePolytope.sum_ite_mem_eq_zero_imp_nonempty_int`: if a finite linear combination of indicator functions of compact convex sets $K_i \subseteq \mathbb{R}^\kappa$ ($\kappa$ finite) vanishes pointwise on $\mathbb{R}^\kappa$, then the same linear combination over the nonempty members $K_i \neq \emptyset$ vanishes (over $\mathbb{R}$ and over $\mathbb{Z}$).
- `LatticePolytope.exists_compact_not_convex_sum_ite_ne_zero`, `LatticePolytope.exists_convex_not_compact_sum_ite_ne_zero`: one-dimensional three-set counterexamples demonstrating that dropping convexity (even for finite compact sets) or dropping compactness (even for bounded convex intervals) invalidates the Euler valuation identity.
- `LatticePolytope.sum_pow_neg_one_mem_convexHull_sdiff`: for disjoint nonempty equinumerous subsets $A, B \subseteq S$ satisfying $\sum_{a \in A} p(a) = \sum_{b \in B} p(b)$ in $\mathbb{R}^\kappa$, the alternating sum $\sum_{T \subseteq A} (-1)^{|T|} \mathbf{1}_{\mathrm{conv}(p(S \setminus T))}(x)$ vanishes at every $x \in \mathbb{R}^\kappa$.
- `LatticePolytope.sum_pow_neg_one_ehrCount_convexHull_sdiff`: Ehrhart corollary asserting $\sum_{T \subseteq A} (-1)^{|T|} \mathrm{ehr}_{\mathrm{conv}(p(S \setminus T))}(q) = 0$ for every integer dilation factor $q \ge 1$ when $\kappa$ is finite.

**Literature-linked results**

- *theorem, close match* — Hadwiger-Groemer Euler valuation identity for compact convex families, sharpness counterexamples, and inclusion-exclusion hulls. (6 declarations; McMullen 1977; McMullen 1978; Barvinok 2008)

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Barvinok 2002](https://doi.org/10.1090/gsm/054), *A Course in Convexity*; [McMullen 1977](https://doi.org/10.1112/plms/s3-35.1.113), *Valuations and Euler-Type Relations on Certain Classes of Convex Polytopes*; [McMullen 1978](https://doi.org/10.1007/bf01226481), *Lattice invariant valuations on rational polytopes*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*


### Free Sums of Lattice Polytopes, Polar Duality, and Reflexivity

`PaperLib.Combinatorics.LatticePolytope.FreeSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/FreeSum.lean) · 68 public theorems · 9 definitions · 1,004 lines

This module develops binary, indexed, and iterated free sums of subsets $P \subseteq \mathbb{R}^\iota$ together with their Batyrev polar duality, affine dimension additivity, integrality, and reflexivity properties under standard Lean axioms:

1. **Binary, Indexed, and Iterated Free Sums**: `LatticePolytope.freeSum`, `LatticePolytope.indexedFreeSum`, and `LatticePolytope.iterFreeSum`, coordinate swap equivalences (`LatticePolytope.sumCommLinearEquiv`, `LatticePolytope.sumCommAffineEquiv`), membership characterizations, compactness, boundedness, and inductive splittings.
2. **Polar Duality, Affine Dimension, Integrality, and Reflexivity**: $(P \oplus Q)^\circ = P^\circ \times Q^\circ$, $(P \times Q)^\circ = P^\circ \oplus Q^\circ$, $\bigl(\bigoplus_a P_a\bigr)^\circ = \prod_a P_a^\circ$, additivity of affine dimension, and preservation of integrality and reflexivity under binary, indexed, and iterated free sums.
3. **Witnesses**: reflexivity and affine dimension of $[-1, 1] \oplus [-1, 1]$ versus non-reflexivity of $[-1, 2] \oplus [-1, 1]$.

**Main declarations**

- `LatticePolytope.freeSum`, `LatticePolytope.mem_freeSum_iff`, `LatticePolytope.freeSumComm`.
- `LatticePolytope.sigmaEmbed`, `LatticePolytope.indexedFreeSum`, `LatticePolytope.indexedFreeSum_option_eq_reindexPolytope`.
- `LatticePolytope.iterFreeSum`, `LatticePolytope.iterFreeSum_eq_reindexPolytope_indexedFreeSum`, `LatticePolytope.iterFreeSum_succ`.
- `LatticePolytope.polarDual_freeSum`, `LatticePolytope.polarDual_prodPolytope`, `LatticePolytope.polarDual_indexedFreeSum`.
- `LatticePolytope.affineDim_freeSum`, `LatticePolytope.affineDim_indexedFreeSum`, `LatticePolytope.affineDim_iterFreeSum`.
- `LatticePolytope.isIntegralPolytope_freeSum`, `LatticePolytope.isReflexive_freeSum_iff`, `LatticePolytope.IsReflexive.freeSum`, `LatticePolytope.isReflexive_indexedFreeSum`, `LatticePolytope.isReflexive_iterFreeSum`.

**Literature-linked results**

- *theorem, close match* — Affine-dimension additivity, integrality, Batyrev polar-product duality, and reflexivity preservation under free sums. (68 declarations; Stapledon 2017; Hibi 1992; Haase & Melnikov 2006)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Stapledon 2017](https://doi.org/10.1016/j.jcta.2017.04.004), *Counting lattice points in free sums of polytopes*; [Hibi 1992](https://doi.org/10.1007/bf01204726), *Note dual polytopes of rational convex polytopes*; [Haase & Melnikov 2006](https://doi.org/10.1007/s00026-006-0283-9), *The Reflexive Dimension of a Lattice Polytope*


### Interior Lattice Enumeration and Half-Open Simplicial Ehrhart Theory

`PaperLib.Combinatorics.LatticePolytope.HalfOpenEhrhart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/HalfOpenEhrhart.lean) · 45 public theorems · 10 definitions · 899 lines

Flags: 1 formalization caveat

This module develops interior lattice-point enumeration, barycentric coordinate functionals on lattice simplices, half-open simplices $\Delta(S, B)$, $B$-masked fundamental parallelepipeds $\Pi(S, B)$, parallelepiped duality, and simplicial Ehrhart–Macdonald reciprocity under standard Lean axioms:

1. **Interior enumeration**: `LatticePolytope.interiorLatticeSet`, `LatticePolytope.interiorLatticeCount`, `LatticePolytope.interiorLatticeSeries`.
2. **Simplex barycentric coordinates**: `LatticePolytope.simplexCoord`, `LatticePolytope.simplexCoord_vertex_self`, `LatticePolytope.simplexCoord_vertex_of_ne`, `LatticePolytope.sum_simplexCoord_eq_one`, `LatticePolytope.sum_simplexCoord_smul_eq_self`, `LatticePolytope.simplexCoord_eq_weight`.
3. **Half-open simplices and reciprocity**: `LatticePolytope.halfOpenSimplex`, `LatticePolytope.maskedParallelepiped`, `LatticePolytope.maskedParallelepipedDualEquiv`, `LatticePolytope.maskedSimplexLatticeEquiv`, `LatticePolytope.halfOpenSeries`, `LatticePolytope.reflect_maskedParallelepiped_sum`, `LatticePolytope.ehrhartReciprocity_of_interiorSeries`, `LatticePolytope.ehrhartReciprocity_simplex`.

**Public declarations** (extracted from source; the module docstring lists none)

`interiorLatticeSet`, `interiorLatticeSet_def`, `interiorLatticeSet_subset_latticeSet`, `interiorLatticeSet_zero_of_nonempty`, `finite_interiorLatticeSet_of_isBounded`, `interiorLatticeSet_eq_latticeSet_interior`, `interiorLatticeCount`, `interiorLatticeCount_def`, `interiorLatticeCount_le_ehrCount`, `interiorLatticeCount_zero_of_convex`, `interiorLatticeCount_eq_ncard_interior`, `IsUnimodularAffineEquiv.interiorLatticeCount_eq`, `interiorLatticeSeries`, `interiorLatticeSeries_def`, `coeff_interiorLatticeSeries_zero`, `coeff_interiorLatticeSeries_of_pos`, `simplexCoord`, `simplexCoord_vertex_self`, `simplexCoord_vertex_of_ne`, `sum_simplexCoord_eq_one`, `sum_simplexCoord_smul_eq_self`, `simplexCoord_eq_weight`, `halfOpenSimplex`, `halfOpenSimplex_def`, `halfOpenSimplex_subset_latticePolytope`, `halfOpenSimplex_empty`, `halfOpenSimplex_nonempty`, `halfOpenSimplex_mono`, `halfOpenSimplex_self_eq_intrinsicInterior`, `maskedParallelepiped`, `maskedParallelepiped_def`, `maskedParallelepiped_empty`, `height_nonneg_of_mem_maskedParallelepiped`, `height_pos_of_mem_maskedParallelepiped`, `height_le_card_of_mem_maskedParallelepiped`, `height_lt_card_of_mem_maskedParallelepiped`, `finite_maskedParallelepiped`, `maskedParallelepipedDualEquiv`, `maskedParallelepipedDualEquiv_apply_none`, `maskedSimplexLatticeEquiv` …

**Literature-linked results**

- *theorem, close match* — Partition identities and Stanley-Payne half-open generating-series formulas for lattice polytopes. (45 declarations; Stanley 1980; Payne 2007; Barvinok 2008)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Payne 2007](https://doi.org/10.1007/s00454-007-9002-5), *Ehrhart Series and Lattice Triangulations*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*


### Integral Equivalence, Ehrhart Polynomials, Order Polynomials, and Normalized Volume

`PaperLib.Combinatorics.LatticePolytope.IntegralEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/IntegralEquiv.lean) · 42 public theorems · 8 definitions · 1,145 lines

Flags: 1 formalization caveat

This module develops intrinsic integral equivalence for lattice polytopes and convex subsets of $\mathbb{R}^\iota$, together with the canonical Ehrhart polynomial, Stanley's order polynomial, normalized volume, and the exact geometric bridge to Lebesgue volume for order polytopes, under standard Lean axioms.

**Main declarations**

- `PaperLib.LatticePolytope.IsIntegralEquiv`, `PaperLib.LatticePolytope.IntegrallyEquivalent`: integral equivalence between subsets $P \subseteq \mathbb{R}^\iota$ and $Q \subseteq \mathbb{R}^\kappa$ via an affine map restricting to bijections $P \to Q$ and $(\mathbb{Z}^\iota \cap \mathrm{aff}(P)) \to (\mathbb{Z}^\kappa \cap \mathrm{aff}(Q))$.
- `PaperLib.LatticePolytope.injOn_affineSpan_of_convex_injOn`, `PaperLib.LatticePolytope.IsIntegralEquiv.symm`, `PaperLib.LatticePolytope.IntegrallyEquivalent.symm`, `PaperLib.LatticePolytope.IsIntegralEquiv.affineDim_eq`: injectivity extension from convex sets to their affine spans, symmetry of integral equivalence for convex sets, and affine-dimension invariance.
- `PaperLib.LatticePolytope.isIntegralEquiv_of_affine_retract`, `PaperLib.LatticePolytope.isIntegralEquiv_of_int_translation`, `PaperLib.LatticePolytope.isIntegralEquiv_of_isUnimodularAffineEquiv`: ergonomic constructors from mutual affine retracts, integer translations, and unimodular affine equivalences.
- `PaperLib.LatticePolytope.IsIntegralEquiv.ehrCount_eq`, `PaperLib.LatticePolytope.IsIntegralEquiv.ehrhartSeries_eq`, `PaperLib.LatticePolytope.IsIntegralEquiv.hStarPoly_eq`, `PaperLib.LatticePolytope.IsIntegralEquiv.hasEhrhartRationalSeries_iff`: Ehrhart invariance under integral equivalence for nonempty convex sets whose affine span contains a lattice point.
- `PaperLib.LatticePolytope.ehrhartPoly`, `PaperLib.LatticePolytope.natDegree_ehrhartPoly_le`, `PaperLib.LatticePolytope.eval_ehrhartPoly`, `PaperLib.LatticePolytope.ehrhartPoly_unique`, `PaperLib.LatticePolytope.IsIntegralEquiv.ehrhartPoly_eq`: the canonical Ehrhart polynomial reconstructed from $h^*(P; t)$ in the binomial basis, its uniqueness, and its integral-equivalence invariance.
- `PaperLib.Order.orderPolyVal`, `PaperLib.Order.orderPoly`, `PaperLib.Order.orderPoly_eval_nat`, `PaperLib.LatticePolytope.ehrhartPoly_orderPolytope`, `PaperLib.LatticePolytope.eval_ehrhartPoly_orderPolytope`: Stanley's order polynomial $\Omega_P(t)$ and its shift identity $L_{\mathcal{O}(P)}(t) = \Omega_P(t + 1)$.
- `PaperLib.LatticePolytope.ehrhartNormalizedVolume`, `PaperLib.LatticePolytope.ehrhartNormalizedVolume_eq_factorial_mul_coeff`, `PaperLib.LatticePolytope.IsIntegralEquiv.ehrhartNormalizedVolume_eq`, `PaperLib.LatticePolytope.ehrhartNormalizedVolume_orderPolytope`, `PaperLib.LatticePolytope.factorial_mul_volume_orderPolytope`: Ehrhart normalized volume $h^*(P; 1)$, leading Ehrhart coefficient identity, integral-equivalence invariance, identification with `Order.linearExtensionCount P` on order polytopes, and the geometric Lebesgue volume formula $|P|!\,\mathrm{vol}(\mathcal{O}(P)) = e(P)$.

**Literature-linked results**

- *theorem, close match* — Invariance of Ehrhart polynomials and normalized volume under integral equivalence and Stanley's volume bridge for order polytopes. (42 declarations; Stanley 1986; Beck & Robins 2015; Stanley 1997)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### Lattice Width, Lattice Size, and Fundamental Row Inequalities

`PaperLib.Combinatorics.LatticePolytope.LatticeSize` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/LatticeSize.lean) · 60 public theorems · 5 definitions · 1,413 lines

Flags: 5 formalization caveats

Reusable Layer 3 theory of directional lattice width $\mathrm{w}_h(P)$, lattice width $\mathrm{w}(P)$, simplex-aligned functional $l_1(P)$, and lattice sizes $\mathrm{ls}_\Delta(P)$ and $\mathrm{ls}_\square(P)$ relative to `TauCeti.coordinateSimplex` $\Delta = \mathrm{conv}\{0, e_1, \dots, e_d\}$ and the unit cube $\square = [0, 1]^d$ in $\mathbb{R}^\iota$.

**Main declarations**

- Coordinate simplex and unit cube dilations: `LatticePolytope.coordinateSimplex_eq_convexHull_single`, `LatticePolytope.mem_smul_coordinateSimplex_iff`, `LatticePolytope.mem_smul_unitCube_iff`.
- Directional lattice width and lattice width: `LatticePolytope.dirLatticeWidth`, `LatticePolytope.dirLatticeWidth_neg`, `LatticePolytope.dirLatticeWidth_nonneg`, `LatticePolytope.dirLatticeWidth_mono`, `LatticePolytope.dirLatticeWidth_vadd`, `LatticePolytope.dirLatticeWidth_le_of_forall_mem`, `LatticePolytope.dirLatticeWidth_convexHull_finset`, `LatticePolytope.dirLatticeWidth_eq_natCast_of_isLatticePolytope`, `LatticePolytope.latticeWidth`, `LatticePolytope.latticeWidth_nonneg`, `LatticePolytope.latticeWidth_le`, `LatticePolytope.le_latticeWidth_iff`, `LatticePolytope.exists_isPrimitiveVec_dirLatticeWidth_eq_latticeWidth`, `LatticePolytope.latticeWidth_image_affineEquiv`.
- Simplex and unit-cube lattice sizes: `LatticePolytope.l1Size`, `LatticePolytope.l1Size_nonneg`, `LatticePolytope.l1Size_vadd`, `LatticePolytope.l1Size_convexHull_finset`, `LatticePolytope.l1Size_eq_natCast_of_isLatticePolytope`, `LatticePolytope.latticeSizeSimplex`, `LatticePolytope.latticeSizeCube`, `LatticePolytope.exists_nat_subset_smul_unitCube_and_simplex`, `LatticePolytope.exists_affineEquiv_subset_latticeSizeSimplex`, `LatticePolytope.exists_affineEquiv_subset_latticeSizeCube`, `LatticePolytope.latticeSizeSimplex_image_affineEquiv`, `LatticePolytope.latticeSizeCube_image_affineEquiv`, `LatticePolytope.exists_vadd_subset_l1Size_smul_coordinateSimplex`, `LatticePolytope.latticeSizeSimplex_le_of_l1Size`, `LatticePolytope.l1Size_le_of_subset_smul_coordinateSimplex`, `LatticePolytope.l1Size_ge_latticeSizeSimplex_of_isLatticePolytope`, `LatticePolytope.exists_matrix_l1Size_eq_latticeSizeSimplex`, `LatticePolytope.pi_single_mem_of_subset_smul_coordinateSimplex_of_dirLatticeWidth_eq`, `LatticePolytope.zero_mem_of_subset_smul_coordinateSimplex_of_dirLatticeWidth_ones_eq`, `LatticePolytope.dirLatticeWidth_row_le_of_subset_smul_unitCube`, `LatticePolytope.exists_matrix_dirLatticeWidth_le_latticeSizeCube`, `LatticePolytope.latticeSizeCube_le_of_matrix_dirLatticeWidth_le`, `LatticePolytope.le_latticeSizeCube_of_forall_matrix`.
- Fundamental width-size inequalities and row-operation invariance: `LatticePolytope.dirLatticeWidth_matrixAffineEquiv`, `LatticePolytope.dirLatticeWidth_pi_single_matrixAffineEquiv`, `LatticePolytope.dirLatticeWidth_pi_single_le_l1Size`, `LatticePolytope.dirLatticeWidth_row_le_l1Size`, `LatticePolytope.dirLatticeWidth_indicator_le_l1Size`, `LatticePolytope.dirLatticeWidth_sum_rows_le_l1Size`, `LatticePolytope.l1Size_matrixAffineEquiv`, `LatticePolytope.l1Size_permRows`, `LatticePolytope.l1Size_rowReplaceNegSum`.
- Benchmark witnesses: `LatticePolytope.coordinateSimplex_isEmptyLatticePolytope`, `LatticePolytope.unitSquare_latticeSizeCube`, `LatticePolytope.unitSquare_latticeSizeSimplex`, `LatticePolytope.segment_two_zero_not_isPrimitiveSegment`, `LatticePolytope.not_isPrimitiveVec_two_four`.

**Literature-linked results**

- *theorem, close match* — Fundamental row inequalities, monotonicity, and unimodular invariance relating lattice width and lattice size. (60 declarations; Lagarias & Ziegler 1991; Kannan & Lovasz 1988; Beck & Robins 2015)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Lagarias & Ziegler 1991](https://doi.org/10.4153/cjm-1991-058-4), *Bounds for Lattice Polytopes Containing a Fixed Number of Interior Points in a Sublattice*; [Kannan & Lovasz 1988](https://doi.org/10.2307/1971436), *Covering Minima and Lattice-Point-Free Convex Bodies*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*


### Magic Positivity of Polynomials and the $m$-Index of Lattice Polytopes

`PaperLib.Combinatorics.LatticePolytope.MagicPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/MagicPositivity.lean) · 64 public theorems · 8 definitions · 1,318 lines

Flags: 2 formalization caveats

This module develops the polynomial magic-positive basis $\{X^i (X + 1)^{d - i}\}_{i=0}^d$, coefficient extraction via reflection and translation, product convolution, dilation monotonicity for dilation factors $c \ge 1$, eventual magic positivity for polynomials with strictly positive coefficients, and the $m$-index invariant for lattice polytopes and matroid base polytopes under standard Lean axioms.

**Main declarations**

- `Polynomial.magicBasis`, `Polynomial.magicCoeff`: the basis polynomials $X^i (X + 1)^{d - i}$ and unique coordinate functional `f.magicCoeff d i`.
- `Polynomial.magicCoeff_sum_magicBasis`, `Polynomial.magicCoeff_eq_of_eq_sum`, `Polynomial.X_pow_eq_sum_magicBasis`, `Polynomial.magicCoeff_eq_sum`, `Polynomial.magicCoeff_mul`: expansion, uniqueness, monomial inversion, binomial coefficient formula, and product convolution.
- `Polynomial.IsMagicPositiveAt`, `Polynomial.IsMagicPositive`: magic positivity predicates at a given degree bound `d` and at `f.natDegree`.
- `Polynomial.IsMagicPositiveAt.mul`, `Polynomial.IsMagicPositive.mul`, `Polynomial.IsMagicPositiveAt.comp_C_mul_X`, `Polynomial.IsMagicPositive.comp_C_mul_X`, `Polynomial.exists_isMagicPositive_comp_natCast_of_coeff_pos`: closure under multiplication and dilations $c \ge 1$, and eventual magic positivity for positive-coefficient polynomials.
- `LatticePolytope.IsMagicPositive`, `LatticePolytope.mIndex`, `Matroid.IsDilateMagicPositive`, `Matroid.mIndex`: magic positivity and the $m$-index invariant for lattice polytopes and matroids, together with well-definedness, dilation monotonicity, and upper/lower bound characterizations.

**Literature-linked results**

- *theorem, close match* — Dilation monotonicity, convolution closure, and eventual magic positivity criteria for polytopes and matroids. (64 declarations; Brändén 2006; Ferroni 2022; Ferroni & Higashitani 2024)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Brändén 2006](https://doi.org/10.1090/s0002-9947-06-03856-6), *On linear transformations preserving the Pólya frequency property*; [Ferroni 2022](https://doi.org/10.1016/j.aim.2022.108337), *Matroids are not Ehrhart positive*; [Ferroni & Higashitani 2024](https://doi.org/10.4171/emss/86), *Examples and counterexamples in Ehrhart theory*


### Magic Transform, Canonical Ehrhart Polynomials, and Brändén's Real-Rootedness Theorem

`PaperLib.Combinatorics.LatticePolytope.MagicRealRootedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/MagicRealRootedness.lean) · 45 public theorems · 5 definitions · 1,053 lines

Degree-$d$ magic transform, bridge to `Polynomial.magicBasis` and `Polynomial.magicCoeff`, Ehrhart positivity and canonical `PaperLib.LatticePolytope.ehrhartPoly` bridges, and Brändén's real-rootedness theorem for $h^*$-polynomials under standard Lean axioms (P. Brändén, *Trans. Amer. Math. Soc.* **358** (2006), 3697–3716; L. Ferroni and A. Higashitani, *EMS Surv. Math. Sci.* (2024); M. Beck and S. Robins, *Computing the Continuous Discretely*, 2nd ed. (2015)).

**Main declarations**

- `Polynomial.magicTransform`, `Polynomial.eval_magicTransform_eq`, `Polynomial.magicTransform_magicBasis`, `Polynomial.magicTransform_eq_sum_magicCoeff`, `Polynomial.coeff_magicTransform_eq_magicCoeff`, `Polynomial.isMagicPositiveAt_iff_magicTransform`, `Polynomial.IsMagicPositiveAt.isMagicPositive`: degree-$d$ magic transform and coordinate bridge to `Polynomial.magicCoeff` and `Polynomial.IsMagicPositive`.
- `Polynomial.magicHStarBasis`, `Polynomial.one_sub_X_pow_mul_magicBasis_series`, `Polynomial.isNonposRealRooted_magicHStarBasis`, `Polynomial.brandenInterlaces_magicHStarBasis`: magic $h^*$-basis polynomials, generating series identity, nonpositive real-rootedness, and pairwise Brändén interlacing.
- `LatticePolytope.IsEhrhartPositive`, `LatticePolytope.ehrhartPoly_eq_of_eval_pos`, `LatticePolytope.ehrhartPoly_eq_of_eval`, `LatticePolytope.ehrhartPoly_image_affineEquiv`, `LatticePolytope.isMagicPositive_of_ehrhartPoly_isMagicPositiveAt`, `LatticePolytope.isMagicPositive_iff_magicTransform_of_natDegree_eq`, `LatticePolytope.IsMagicPositive.isEhrhartPositive`, `LatticePolytope.IsMagicPositive.image_affineEquiv`: Ehrhart positivity, uniqueness and unimodular invariance of `PaperLib.LatticePolytope.ehrhartPoly`, and magic-positivity bridges.
- `LatticePolytope.hStarPoly_eq_sum_magicHStarBasis`, `LatticePolytope.isNonposRealRooted_hStarPoly_of_isMagicPositiveAt`, `LatticePolytope.IsMagicPositive.isNonposRealRooted_hStarPoly`, `LatticePolytope.unitSquare`, `LatticePolytope.stdTriangle`: Brändén's real-rootedness theorem and planar witnesses separating Ehrhart positivity from magic positivity.

**Literature-linked results**

- *theorem, close match* — Proof of Brändén's real-rootedness criterion for magic transforms and canonical Ehrhart polynomial bridges. (45 declarations; Brändén 2006; Ferroni & Higashitani 2024; Brändén & Solus 2019)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Brändén 2006](https://doi.org/10.1090/s0002-9947-06-03856-6), *On linear transformations preserving the Pólya frequency property*; [Ferroni & Higashitani 2024](https://doi.org/10.4171/emss/86), *Examples and counterexamples in Ehrhart theory*; [Brändén & Solus 2019](https://doi.org/10.1093/imrn/rnz059), *Symmetric Decompositions and Real-Rootedness*


### Makhlin's Lattice Splitting Lemma for Type-B Polytopes

`PaperLib.Combinatorics.LatticePolytope.MakhlinLatticeSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/MakhlinLatticeSplitting.lean) · 21 public theorems · 5 definitions · 1,091 lines

Constructive proof of Makhlin's lattice splitting lemma (`LatticePolytope.makhlin_lattice_splitting`) for nonnegative integer points in `LatticePolytope.makhlinPolytope`: any integer vector `q` in `makhlinPolytope n lam` (for a nonzero weight `lam : Fin n → ℕ` dominating `LatticePolytope.makhlinAtomWeight` at its smallest positive index `l`, i.e., `ω_l` when `l + 1 < n` and `2 ω_n` otherwise) decomposes as `q = r + q'` with `r ∈ makhlinPolytope n ν` and `q' ∈ makhlinPolytope n (lam - ν)` under standard Lean axioms.

**Main declarations**

- Doubled integer Dyck sums and bounds: `LatticePolytope.twoSBList`, `LatticePolytope.twoSB`, `LatticePolytope.twoSB_def`, `LatticePolytope.twoSBList_append`, `LatticePolytope.twoSB_add`, `LatticePolytope.twoSB_eq_two_mul_dyckSumB`, `LatticePolytope.twoMB`, `LatticePolytope.twoMB_def`, `LatticePolytope.twoMB_eq_two_mul_dyckBoundB`, `LatticePolytope.twoMB_add`, `LatticePolytope.twoMB_le_twoMB`, `LatticePolytope.twoMB_sub`, `LatticePolytope.intCast_mem_makhlinPolytope_iff_twoSB_le`.
- Atomic weight peeling and splitting: `LatticePolytope.makhlinFirstPos`, `LatticePolytope.makhlinFirstPos_pos`, `LatticePolytope.eq_zero_of_lt_makhlinFirstPos`, `LatticePolytope.makhlinAtomWeight`, `LatticePolytope.makhlinAtomWeight_def`, `LatticePolytope.makhlinAtomWeight_le_iff`, `LatticePolytope.makhlin_lattice_splitting`, `LatticePolytope.makhlin_lattice_splitting_of_ne_single`.
- Concrete rank-2 witness: `LatticePolytope.makhlin_lattice_splitting_fin2_witness`.

**Literature-linked results**

- *theorem, close match* — Constructive proof of Makhlin's lattice splitting lemma for integer points in type-B FFLV polytopes. (21 declarations; Makhlin 2019; Feigin & Makhlin 2016; Ardila, Bliem & Salazar 2011)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Makhlin 2019](https://doi.org/10.5802/alco.41), *FFLV-type monomial bases for type B*; [Feigin & Makhlin 2016](https://doi.org/10.1007/s10801-016-0735-1), *Vertices of FFLV polytopes*; [Ardila, Bliem & Salazar 2011](https://doi.org/10.1016/j.jcta.2011.06.004), *Gelfand–Tsetlin polytopes and Feigin–Fourier–Littelmann–Vinberg polytopes as marked poset polytopes*


### Type-C FFLV Polytopes and Makhlin's Type-B Polytopes

`PaperLib.Combinatorics.LatticePolytope.MakhlinPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/MakhlinPolytope.lean) · 21 public theorems · 5 definitions · 282 lines

Type-C Feigin–Fourier–Littelmann–Vinberg polytopes (`LatticePolytope.fflvPolytope`) and Makhlin's type-B polytopes (`LatticePolytope.makhlinPolytope`) in `FFLVIdx n → ℝ`, with polyhedrality (`TauCeti.IsConvexPolyhedron`), closedness, convexity, compactness, Minkowski additivity, and positive scalar dilation equalities under standard Lean axioms.

**Main declarations**

- Polytope definitions: `LatticePolytope.fflvPolytope`, `LatticePolytope.fflvPolytope_def`, `LatticePolytope.mem_fflvPolytope_iff`, `LatticePolytope.makhlinPolytope`, `LatticePolytope.makhlinPolytope_def`, `LatticePolytope.mem_makhlinPolytope_iff`.
- Polyhedral, topological, and convexity properties: `LatticePolytope.isConvexPolyhedron_fflvPolytope`, `LatticePolytope.isConvexPolyhedron_makhlinPolytope`, `LatticePolytope.isClosed_fflvPolytope`, `LatticePolytope.isClosed_makhlinPolytope`, `LatticePolytope.convex_fflvPolytope`, `LatticePolytope.convex_makhlinPolytope`, `LatticePolytope.isCompact_fflvPolytope`, `LatticePolytope.isCompact_makhlinPolytope`.
- Zero membership, Minkowski addition, and scaling: `LatticePolytope.zero_mem_fflvPolytope`, `LatticePolytope.zero_mem_makhlinPolytope`, `LatticePolytope.fflvPolytope_add_mem`, `LatticePolytope.makhlinPolytope_add_mem`, `LatticePolytope.smul_makhlinPolytope_subset`, `LatticePolytope.makhlinPolytope_smul`, `LatticePolytope.makhlinPolytope_two_mul`, `LatticePolytope.smul_fflvPolytope_subset`, `LatticePolytope.fflvPolytope_smul`.

**Literature-linked results**

- *theorem, close match* — Convex polyhedrality, compactness, Minkowski additivity, and positive scaling laws for type-C FFLV and Makhlin polytopes. (21 declarations; Feigin 2009; T. Backhaus & C. Desczyk 2015; Makhlin 2019; Ardila, Bliem & Salazar 2011)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Feigin 2009](https://doi.org/10.1090/s1088-4165-09-00349-5), *The PBW filtration*; [T. Backhaus & C. Desczyk 2015](https://doi.org/10.5802/jolt.862), *PBW Filtration: Feigin-Fourier-Littelmann Modules Via Hasse Diagrams*; [Makhlin 2019](https://doi.org/10.5802/alco.41), *FFLV-type monomial bases for type B*; [Ardila, Bliem & Salazar 2011](https://doi.org/10.1016/j.jcta.2011.06.004), *Gelfand–Tsetlin polytopes and Feigin–Fourier–Littelmann–Vinberg polytopes as marked poset polytopes*


### Normalized Lattice Volume and Ehrhart Leading-Coefficient Asymptotics

`PaperLib.Combinatorics.LatticePolytope.NormalizedVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/NormalizedVolume.lean) · 40 public theorems · 1 definitions · 703 lines

Flags: 1 formalization caveat

This module develops the normalized lattice volume $\mathrm{Vol}_{\mathbb{Z}}(P) = |\iota|! \cdot \mathrm{vol}(P)$ of subsets and convex bodies $P \subseteq \mathbb{R}^\iota$ indexed by a finite coordinate type $\iota$, together with its scaling, product, reindexing, and unimodular affine invariances; equality of Lebesgue volume on the interior and closure of arbitrary convex sets; asymptotic lattice-point density $\mathrm{ehr}_P(q) / q^{|\iota|} \to \mathrm{vol}(P)$ as $q \to \infty$; the rational Ehrhart leading-coefficient limit $\mathrm{ehr}_P(q) / q^d \to h^*(P; 1) / d!$ for $d = \dim_{\mathrm{aff}}(P)$; the fundamental identity $\mathrm{Vol}_{\mathbb{Z}}(P) = h^*(P; 1)$ for full-dimensional compact convex bodies with rational Ehrhart series; Stanley's order-polytope normalized volume formula counting linear extensions; and concrete positive and hypothesis-sharpness witnesses under standard Lean axioms.

**Main declarations**

- `LatticePolytope.normalizedVolume`: normalized lattice volume $|\iota|! \cdot \mathrm{vol}(P)$, with dilation, translation, reflection, reindexing, product, and unimodular affine formulas.
- `LatticePolytope.volume_real_interior_eq_of_convex`, `LatticePolytope.normalizedVolume_pos_iff_affineDim_eq_card`: interior/closure volume equality for convex sets and full-dimensionality characterization of positive normalized volume.
- `LatticePolytope.tendsto_ehrCount_div_pow_volume`: asymptotic lattice-point density $\mathrm{ehr}_P(q) / q^{|\iota|} \to \mathrm{vol}(P)$ for bounded and compact convex sets.
- `LatticePolytope.tendsto_ehrCount_div_pow_eval_one_hStarPoly`, `LatticePolytope.normalizedVolume_eq_eval_one_hStarPoly`, `LatticePolytope.normalizedVolume_orderPolytope`: Ehrhart leading-coefficient asymptotics, $\mathrm{Vol}_{\mathbb{Z}}(P) = h^*(P; 1)$, and Stanley's order-polytope normalized volume.
- `LatticePolytope.unitSquare_eval_one_hStarPoly`, `LatticePolytope.singleton_zero_fin_one_sharpness`: positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Unimodular simplex volume normalization, integer invariance, and positivity bounds for normalized volume. (40 declarations; Beck & Robins 2015; Betke & McMullen 1985; Diaz & Robins 1997)

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Betke & McMullen 1985](https://doi.org/10.1007/bf01312545), *Lattice points in lattice polytopes*; [Diaz & Robins 1997](https://doi.org/10.2307/2951842), *The Ehrhart Polynomial of a Lattice Polytope*


### Planar Lattice Polytopes and the Integer Decomposition Property

`PaperLib.Combinatorics.LatticePolytope.PlanarIDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/PlanarIDP.lean) · 7 public theorems · 2 definitions · 775 lines

Proof via unimodular-determinant induction and Carathéodory's theorem that every lattice polytope in $\mathbb{R}^2$ has the integer decomposition property (IDP), together with the consequence that every lattice polytope in $\mathbb{R}^3$ lying in a constant-coordinate-sum hyperplane $\sum_{i=0}^2 x_i = d$ has IDP.

**Main declarations**

- `LatticePolytope.latticeTriangleDet2`, `LatticePolytope.latticeTriangleDet2_def`: twice the Euclidean area of a lattice triangle in $\mathbb{Z}^2$.
- `LatticePolytope.hasIntegerDecomposition_latticeTriangle_fin_two`: every lattice triangle $\mathrm{conv}\{v_0, v_1, v_2\} \subseteq \mathbb{R}^2$ has IDP.
- `LatticePolytope.hasIntegerDecomposition_of_fin_two`: every lattice polytope $P \subseteq \mathbb{R}^2$ has IDP.
- `LatticePolytope.hasIntegerDecomposition_of_sum_eq_const_fin_three`: every lattice polytope $P \subseteq \mathbb{R}^3$ contained in a hyperplane $\sum_{i=0}^2 x_i = d$ has IDP.
- `LatticePolytope.hasIntegerDecomposition_dilatedUnitSimplex_two`, `LatticePolytope.not_isEmptyLatticePolytope_dilatedUnitSimplex_two`, `LatticePolytope.hasIntegerDecomposition_standardTriangle_fin_three`: examples.

**Literature-linked results**

- *theorem, close match* — Proof that every two-dimensional convex lattice polygon satisfies the integer decomposition property. (7 declarations; Reeve 1957; Betke & McMullen 1985; Cox, Haase, Hibi & Higashitani 2014)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Reeve 1957](https://doi.org/10.1112/plms/s3-7.1.378), *On the Volume of Lattice Polyhedra*; [Betke & McMullen 1985](https://doi.org/10.1007/bf01312545), *Lattice points in lattice polytopes*; [Cox, Haase, Hibi & Higashitani 2014](https://doi.org/10.37236/4204), *Integer Decomposition Property of Dilated Polytopes*


### Polar Duality, Reflexivity, and Unimodular Linear Transport for Lattice Polytopes

`PaperLib.Combinatorics.LatticePolytope.PolarDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/PolarDual.lean) · 68 public theorems · 12 definitions · 683 lines

This module develops Batyrev polar duality, integral and reflexive lattice polytopes, zero-dimensional singleton polytopes, and unimodular linear equivalence transport for subsets $P \subseteq \mathbb{R}^\iota$ under standard Lean axioms:

1. **Polar Duality, Integral Polytopes, and Reflexivity**: the lower polar $P^\circ = \{y \in \mathbb{R}^\iota \mid \forall x \in P,\; -1 \le \sum_i x_i y_i\}$, bridges to `AlgebraicGeometry.batyrevPolar`, `AlgebraicGeometry.IsLatticePolytope`, and `AlgebraicGeometry.IsReflexivePolytope`, bipolarity, involutivity, and interior uniqueness.
2. **Singleton $\{0\}$ API**: integrality, empty-ambient reflexivity, affine dimension $0$, constant Ehrhart count $1$, rationality, and $h^*(\{0\}; X) = 1$.
3. **Unimodular Linear Equivalence Transport**: `LatticePolytope.IsUnimodularLinearEquiv`, coordinate dual transpose `LatticePolytope.coordDualEquiv`, $(L(P))^\circ = (L^*)^{-1}(P^\circ)$, and invariance of integrality, reflexivity, Ehrhart counts, rationality, and $h^*$-polynomials.
4. **Witnesses**: `LatticePolytope.symmUnitInterval` ($[-1, 1]$, reflexive) and `LatticePolytope.asymInterval` ($[-1, 2]$, integral with $0$ in its interior, non-reflexive).

**Main declarations**

- `LatticePolytope.polarDual`, `LatticePolytope.IsIntegralPolytope`, `LatticePolytope.IsReflexive`, `LatticePolytope.toEuclideanSet`, `LatticePolytope.ofEuclideanSet`.
- `LatticePolytope.polarDual_polarDual_of_isClosed_of_convex`, `LatticePolytope.IsReflexive.polarDual`, `LatticePolytope.IsReflexive.intCast_mem_interior_iff`.
- `LatticePolytope.isIntegralPolytope_singleton_zero`, `LatticePolytope.isReflexive_singleton_zero_of_isEmpty`, `LatticePolytope.hasEhrhartRationalSeries_singleton_zero`, `LatticePolytope.hStarPoly_singleton_zero`.
- `LatticePolytope.IsUnimodularLinearEquiv`, `LatticePolytope.coordDualEquiv`, `LatticePolytope.polarDual_image_linearEquiv`, `LatticePolytope.IsUnimodularLinearEquiv.isReflexive_image`, `LatticePolytope.IsUnimodularLinearEquiv.hStarPoly_image`.
- `LatticePolytope.symmUnitInterval`, `LatticePolytope.asymInterval`.

**Literature-linked results**

- *theorem, close match* — Involution and duality theorems for reflexive lattice polytopes and unimodular transport. (68 declarations; Hibi 1992; Haase & Melnikov 2006; Cox, Little & Schenck 2011)

**Sources**: [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Hibi 1992](https://doi.org/10.1007/bf01204726), *Note dual polytopes of rational convex polytopes*; [Haase & Melnikov 2006](https://doi.org/10.1007/s00026-006-0283-9), *The Reflexive Dimension of a Lattice Polytope*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*


### Polar Preorder Polytopes and the Athanasiadis–Chapoton Opposite-Preorder Conjecture

`PaperLib.Combinatorics.LatticePolytope.PolarPreorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/PolarPreorder.lean) · 58 public theorems · 7 definitions · 708 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the Athanasiadis–Chapoton polar preorder polytope $\mathcal{R}_\tau^\vee \subseteq \mathbb{R}^E$ associated with a preorder $(E, \le)$ and formulates the open Athanasiadis–Chapoton opposite-preorder conjecture $h^*(\mathcal{R}_\tau^\vee; t) = h^*(\mathcal{R}_{\tau^{\mathrm{op}}}^\vee; t)$ as a canonical `Prop` predicate under standard Lean axioms.

**Main declarations**

- `Order.orderIdealIndicator`, `Order.negBasisVec`, `Order.polarPreorderGenerators`: $\{0, 1\}$ indicator vectors of subsets/lower sets, negative standard basis vectors $-e_i$, and the generator set of $\mathcal{R}_\tau^\vee$.
- `Order.polarPreorderPolytope`, `Order.polarPreorderIntGenerators`: the polar preorder polytope $\mathcal{R}_\tau^\vee \subseteq \mathbb{R}^E$, together with convexity, nonemptiness, interiority of the origin, all-lower-set and integer generator convex-hull representations, compactness, and boundedness for finite $E$.
- `Order.reindexPolytope_polarPreorderPolytope`, `Order.ehrCount_polarPreorderPolytope_congr`, `Order.ehrhartSeries_polarPreorderPolytope_congr`, `Order.affineDim_polarPreorderPolytope_congr`, `Order.hStarPoly_polarPreorderPolytope_congr`: coordinate transport and Ehrhart invariance under preorder isomorphisms $e : E_1 \simeq_o E_2$, full-dimensionality $\dim_{\mathrm{aff}}(\mathcal{R}_\tau^\vee) = |E|$, and exact empty and singleton formulas.
- `Order.PolarPreorderOppositeConjectureFor`, `Order.AthanasiadisChapotonOppositeConjecture`, `Order.athanasiadisChapotonOppositeConjecture_iff_forall_finite`: the object-level and global Athanasiadis–Chapoton opposite-preorder conjecture under standard Lean axioms, its universe-polymorphic finite-preorder equivalence, duality symmetry, isomorphism invariance, and unconditional proofs for self-dual, symmetric, empty, singleton, and finite linearly ordered preorders.

**Literature-linked results**

- *conjecture, exact match* — Object-wise Athanasiadis-Chapoton opposite-preorder h*-polynomial conjecture for an arbitrary finite preorder. (1 declaration; Stanley 1986; Müller 1996)
- *conjecture, exact match* — Global Athanasiadis-Chapoton opposite-preorder conjecture asserting equality of h*-polynomials of dual polar preorder polytopes. (1 declaration; Stanley 1986; Athanasiadis 2005)
- *theorem, close match* — Self-duality, isomorphism congruence, symmetric preorder cases, and reductions of the opposite-preorder conjecture. (58 declarations; Stanley 1986; Müller 1996; Athanasiadis 2005)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Stanley 1986](https://doi.org/10.1007/bf02187680), *Two poset polytopes*; [Müller 1996](https://doi.org/10.1007/bf02592097), *On the partial order polytope of a digraph*; [Athanasiadis 2005](https://doi.org/10.1515/crll.2005.2005.583.163), *Ehrhart polynomials, simplicial polytopes, magic squares and a conjecture of Stanley*


### Constructive $\mathbb{N}$-Rationality of Polyhedral Growth Series

`PaperLib.Combinatorics.LatticePolytope.PolyhedralGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/PolyhedralGrowth.lean) · 36 public theorems · 34 definitions · 1,481 lines

This module proves Benson's theorem (1983) constructively: for every polyhedral subset $X \subseteq \mathbb{Z}^k$, its weighted spherical and ball generating series on $\mathbb{N}^k$ and its $\ell_1$ ball growth series on $\mathbb{Z}^k$ are $\mathbb{N}$-rational power series, realized by explicit computable `PowerSeries.NRationalExpr` constructors verified under standard Lean axioms.

**Main constructions**

- `PolyhedralSet.HalfOpenCone.parallelepipedPoints`, `PolyhedralSet.HalfOpenCone.sliceAtOne`, `PolyhedralSet.polyhedralSliceDecomp`: fundamental parallelepiped enumeration and $t = 1$ slicing into pairwise disjoint unambiguous linear sets (`PolyhedralSet.SliceLinearSet`).
- `PolyhedralSet.Desc.disjointify`, `PolyhedralSet.Desc.toLinearSets`: computable disjointification and congruence elimination on $\mathbb{N}^k$.
- `PolyhedralSet.Desc.weightedSphereNRational`, `PolyhedralSet.Desc.weightedBallNRational`, `PolyhedralSet.Desc.l1GrowthNRational`: computable $\mathbb{N}$-rational expressions realizing `PolyhedralSet.weightedSphereSeries`, `PolyhedralSet.weightedBallSeries`, and `PolyhedralSet.l1GrowthSeries`, establishing `PolyhedralSet.IsPolyhedral.isNRational_l1GrowthSeries`.

**Literature-linked results**

- *theorem, close match* — Constructive proof of Benson's theorem establishing N-rationality of growth series for polyhedral sets. (36 declarations; Benson 1983; Stanley 1973; Barvinok 2008)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Benson 1983](https://doi.org/10.1007/bf01394026), *Growth series of finite extensions of ℤⁿ are rational*; [Stanley 1973](https://doi.org/10.1215/s0012-7094-73-04054-4), *Linear homogeneous Diophantine equations and magic labelings of graphs*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*


### Polyhedral Sets in Integer Lattices and Cooper's Quantifier Elimination

`PaperLib.Combinatorics.LatticePolytope.PolyhedralSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/PolyhedralSet.lean) · 57 public theorems · 47 definitions · 1,385 lines

This module develops the constructive theory of polyhedral subsets of $\mathbb{Z}^k$ (also known as Presburger-definable or semilinear subsets of $\mathbb{Z}^k$), following Benson (1983) and Cooper's (1972) quantifier elimination procedure for linear integer arithmetic.

**Main declarations**

- `PolyhedralSet.ElementaryConstraint`, `PolyhedralSet.ElementaryConstraint.toSet`: elementary linear equations, congruences, and strict inequalities on $\mathbb{Z}^k$.
- `PolyhedralSet.BasicDesc`, `PolyhedralSet.basicToSet`, `PolyhedralSet.Desc`, `PolyhedralSet.Desc.toSet`, `PolyhedralSet.IsPolyhedral`: finite conjunctions, finite disjunctions, and the polyhedrality predicate on subsets of $\mathbb{Z}^k$.
- `PolyhedralSet.Desc.empty`, `PolyhedralSet.Desc.univ`, `PolyhedralSet.Desc.ofConstraint`, `PolyhedralSet.Desc.ge`, `PolyhedralSet.Desc.le`, `PolyhedralSet.Desc.lt`, `PolyhedralSet.Desc.natOrthant`, `PolyhedralSet.Desc.union`, `PolyhedralSet.Desc.inter`, `PolyhedralSet.ElementaryConstraint.compl`, `PolyhedralSet.Desc.compl`, `PolyhedralSet.Desc.sdiff`, `PolyhedralSet.Desc.listUnion`, `PolyhedralSet.Desc.listInter`, `PolyhedralSet.Desc.singleton`, `PolyhedralSet.Desc.ofList`, `PolyhedralSet.Desc.lexLe`: computable Boolean algebra, finite-set, orthant, and lexicographic constructors.
- `PolyhedralSet.Desc.prod`, `PolyhedralSet.Desc.reindex`, `PolyhedralSet.Desc.preimage`: computable Cartesian products, coordinate reindexing, and integral affine preimages.
- `PolyhedralSet.Desc.projectLast`, `PolyhedralSet.Desc.projectFirst`, `PolyhedralSet.Desc.image`: computable Cooper quantifier elimination for one coordinate, iterated projection, and integral affine images.
- `PolyhedralSet.IsPolyhedral.union`, `PolyhedralSet.IsPolyhedral.inter`, `PolyhedralSet.IsPolyhedral.compl`, `PolyhedralSet.IsPolyhedral.sdiff`, `PolyhedralSet.IsPolyhedral.prod`, `PolyhedralSet.IsPolyhedral.preimage_affine`, `PolyhedralSet.IsPolyhedral.image_affine`, `PolyhedralSet.IsPolyhedral.natOrthant`, `PolyhedralSet.IsPolyhedral.finite`: closure properties of polyhedral sets.

**Literature-linked results**

- *theorem, close match* — Boolean closure, coordinate projection closure, and quantifier-elimination stability for polyhedral integer sets. (57 declarations; Benson 1983; Grötschel, Lovász & Schrijver 1993; Nemhauser & Wolsey 1988)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*; [Benson 1983](https://doi.org/10.1007/bf01394026), *Growth series of finite extensions of ℤⁿ are rational*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*


### Ehrhart Lattice-Point Sums and Volume Threshold Bounds for Polytope Pyramids

`PaperLib.Combinatorics.LatticePolytope.PyramidEhrhart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/PyramidEhrhart.lean) · 24 public theorems · 3 definitions · 975 lines

This module develops reusable theory for the unit-height pyramid $\mathrm{Pyr}(P) \subseteq \mathbb{R}^{\mathrm{Option}\,\iota}$ over a convex body or lattice polytope $P \subseteq \mathbb{R}^\iota$, obtained as the convex hull of the base $P \times \{0\}$ and the apex $(0, 1)$. We establish its slice decomposition across integer heights, closure of lattice polytopality, the finite-coordinate realization $\mathrm{finPyramid}(P) \subseteq \mathbb{R}^{m + 1}$ via `finSuccEquivLast`, the Ehrhart slice-sum formula $\mathrm{ehr}_{\mathrm{Pyr}(P)}(\lambda) = \sum_{k=0}^{\lambda} \mathrm{ehr}_P(k)$, binomial and $h^*$-polynomial lower bounds, and exponential / Riemann-sum volume-threshold inequalities.

**Main declarations**

- `LatticePolytope.pyramid`, `LatticePolytope.pyramid_def`, `LatticePolytope.nonempty_pyramid`, `LatticePolytope.convex_pyramid`, `LatticePolytope.mem_pyramid_iff`, `LatticePolytope.mem_pyramid_iff_exists_smul`, `LatticePolytope.isBounded_pyramid`, `LatticePolytope.isLatticePolytope_pyramid`: unit-height pyramid construction and geometric characterizations.
- `LatticePolytope.finPyramid`, `LatticePolytope.finPyramid_def`, `LatticePolytope.mem_finPyramid`, `LatticePolytope.ehrCount_finPyramid_eq_ehrCount_pyramid`, `LatticePolytope.isLatticePolytope_finPyramid`: finite-coordinate realization on $\mathbb{R}^{m + 1}$.
- `LatticePolytope.mem_latticeSet_pyramid`, `LatticePolytope.ehrCount_pyramid`, `LatticePolytope.ehrCount_pyramid_eq_one_add_sum_Icc`: slice-by-slice lattice-point decomposition and Ehrhart sum identity for pyramids.
- `LatticePolytope.sum_range_choose_add_sub_eq_choose`, `LatticePolytope.sum_Icc_choose_add_sub_eq_choose`, `LatticePolytope.ehrCount_pyramid_eq_sum_hStar_choose`, `LatticePolytope.ehrCount_pyramid_ge_choose_mul`, `LatticePolytope.ehrCount_pyramid_gt_choose_mul`: hockey-stick identities and binomial lower bounds via the $h^*$-polynomial.
- `LatticePolytope.pow_succ_le_factorial_mul_exp`, `LatticePolytope.pow_le_prod_range_sub`, `LatticePolytope.ehrCount_pyramid_gt_of_ge_exp_root`, `LatticePolytope.ehrCount_pyramid_gt_mul_choose`: factorial-exponential estimate, Riemann-sum falling-factorial bound, and volume-threshold lower bounds for pyramid lattice counts.
- `LatticePolytope.unitInterval_ehrCount_pyramid`: explicit computation for the pyramid over $[0, 1] \subseteq \mathbb{R}^1$.

**Literature-linked results**

- *theorem, close match* — Ehrhart summation identities, h*-polynomial preservation, and volume bounds for unit pyramids. (24 declarations; Stanley 1980; Betke & McMullen 1985; Reeve 1957)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Betke & McMullen 1985](https://doi.org/10.1007/bf01312545), *Lattice points in lattice polytopes*; [Reeve 1957](https://doi.org/10.1112/plms/s3-7.1.378), *On the Volume of Lattice Polyhedra*


### Rational Polytope Ehrhart Rationality and Pole-Order Bounds

`PaperLib.Combinatorics.LatticePolytope.RationalEhrhart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/RationalEhrhart.lean) · 15 public theorems · 9 definitions · 1,380 lines

Flags: 1 formalization caveat

Ehrhart rationality and lowest-terms denominator and pole-order bounds for nonempty convex polytopes $P \subseteq \mathbb{R}^\iota$ ($\iota$ finite) with rational extreme points (`ratPoints ι`): least integer denominators (`LatticePolytope.ratDenom`), clearing by $\prod_{\gamma \in \mathrm{ext}(P)} (1 - X^{q(\gamma)})$, unique coprime presentation $(M, Q)$ with $Q(0) = 1$, strict degree bound $\deg M < \deg Q$, positivity $M(1) > 0$, complex root-multiplicity bounds $\le d + 1$ with equality at $z = 1$, integral-polytope specialization, and 1D witnesses.

**Main declarations**

- `LatticePolytope.ratDenom`, `LatticePolytope.ratDenom_pos`, `LatticePolytope.smul_mem_intPoints_ratDenom`, `LatticePolytope.ratDenom_dvd_iff`, `LatticePolytope.ratDenom_eq_one_iff_mem_intPoints`, `LatticePolytope.finite_extremePoints_of_isPolytope`.
- `LatticePolytope.exists_ehrhartSeries_prod_ratDenom`, `LatticePolytope.existsUnique_ehrhartSeries_lowest_terms`, `LatticePolytope.ehrhartSeries_lowest_terms_spec`.
- `LatticePolytope.hasEhrhartRationalSeries_of_intPoints`, `LatticePolytope.ehrhartSeries_lowest_terms_of_intPoints`, `LatticePolytope.unitInterval_lowest_terms_witness`, `LatticePolytope.thirdInterval_lowest_terms_deg_gt_dim_witness`.

**Literature-linked results**

- *theorem, close match* — Denominator divisibility and periodicity reductions for rational dilations of rational polytopes. (15 declarations; Stanley 1980; McAllister & Woods 2004; Barvinok 1994)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [McAllister & Woods 2004](https://doi.org/10.1016/j.jcta.2004.08.006), *The minimum period of the Ehrhart quasi-polynomial of a rational polytope*; [Barvinok 1994](https://doi.org/10.1007/bf02574364), *Computing the Ehrhart polynomial of a convex lattice polytope*


### General Rational Ehrhart Theory and Ehrhart–Macdonald Reciprocity

`PaperLib.Combinatorics.LatticePolytope.RationalEhrhartExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/RationalEhrhartExt.lean) · 19 public theorems · 7 definitions · 1,255 lines

Flags: 2 formalization caveats

This module proves the general Rational Ehrhart Theorem and Ehrhart–Macdonald reciprocity for every nonempty rational polytope $P \subseteq \mathbb{R}^\iota$ (`[Finite ι]` / `[Fintype ι]`), extending `PaperLib.Combinatorics.LatticePolytope.RationalSimplexEhrhart` via the half-open and dual-open simplicial partitions of `PaperLib.Combinatorics.LatticePolytope.RationalTriangulation`:

- **Rational Ehrhart constituent polynomials and integer evaluation**: `LatticePolytope.ehrConstituents` and `LatticePolytope.ehrQuasiPoly` define the canonical period-`polytopeDenominator P` quasi-polynomial via inclusion-exclusion over a half-open simplicial partition of $P$.
- **General Rational Ehrhart Theorem**: `LatticePolytope.ehrCount_eq_ehrQuasiPoly`, `LatticePolytope.isQuasiPolynomialOfPeriod_ehrCount`, `LatticePolytope.isQuasiPolynomial_ehrCount`, `LatticePolytope.exists_rational_ehrQuasiPoly`, `LatticePolytope.ehrConstituents_natDegree_le`, and `LatticePolytope.ehrConstituents_zero_natDegree_eq`.
- **General Ehrhart–Macdonald Reciprocity**: `LatticePolytope.ehrhart_macdonald_reciprocity`, `LatticePolytope.ehrhart_macdonald_reciprocity_of_isQuasiPolynomialOfPeriod`, and `LatticePolytope.isQuasiPolynomialOfPeriod_openEhrCount`.
- **Integer lattice polytope specializations**: `LatticePolytope.exists_ehrhartPoly_of_latticePolytope`, `LatticePolytope.ehrhart_macdonald_reciprocity_latticePolytope`, and `LatticePolytope.hasEhrhartRationalSeries_of_latticePolytope`.
- **Concrete witnesses**: `halfUnitIntervalPolytope` ($[0, 1/2] \subseteq \mathbb{R}^1$ with period-$2$ constituents) and `nonUnimodularTriangle` ($\mathrm{conv}\{(0,0),(1,2),(2,1)\} \subseteq \mathbb{R}^2$).

**Public declarations** (extracted from source; the module docstring lists none)

`ehrConstituents`, `ehrQuasiPoly`, `ehrQuasiPoly_def`, `ehrQuasiPoly_natCast`, `ehrCount_eq_ehrQuasiPoly`, `isQuasiPolynomialOfPeriod_ehrCount`, `isQuasiPolynomial_ehrCount`, `ehrConstituents_natDegree_le`, `ehrConstituents_zero_natDegree_eq`, `exists_rational_ehrQuasiPoly`, `ehrhart_macdonald_reciprocity`, `ehrhart_macdonald_reciprocity_of_isQuasiPolynomialOfPeriod`, `isQuasiPolynomialOfPeriod_openEhrCount`, `exists_ehrhartPoly_of_latticePolytope`, `ehrhart_macdonald_reciprocity_latticePolytope`, `hasEhrhartRationalSeries_of_latticePolytope`, `ehrQuasiPoly_halfUnitIntervalPolytope_even`, `ehrQuasiPoly_halfUnitIntervalPolytope_odd`, `ehrhart_macdonald_halfUnitIntervalPolytope_witness`, `nonUnimodularTriangle`, `nonUnimodularTriangle_def`, `ehrhart_macdonald_nonUnimodularTriangle_witness`

**Literature-linked results**

- *theorem, close match* — General rational Ehrhart quasi-polynomiality theorem and rational Ehrhart-Macdonald reciprocity. (19 declarations; Stanley 1980; McAllister & Woods 2004; Macdonald 1963)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [McAllister & Woods 2004](https://doi.org/10.1016/j.jcta.2004.08.006), *The minimum period of the Ehrhart quasi-polynomial of a rational polytope*; [Macdonald 1963](https://doi.org/10.1017/s0305004100003716), *The volume of a lattice polyhedron*


### Rational Polytopes, Denominators, and Rational Cone Intersections

`PaperLib.Combinatorics.LatticePolytope.RationalPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/RationalPolytope.lean) · 52 public theorems · 9 definitions · 830 lines

Flags: 1 formalization caveat

This module develops the convex-geometric and arithmetic theory of rational polytopes $P = \mathrm{conv}(\mathrm{ratCast}(S)) \subseteq \mathbb{R}^\iota$ and rational polyhedral cones $\sigma = \mathrm{cone}(\mathrm{ratCast}(S)) \subseteq \mathbb{R}^\iota$: extreme-point characterizations of rational and integer polytopes, the positive integer denominator $\mathrm{den}(P)$ clearing fractional vertex coordinates to an integer lattice polytope, and constructive closure under rational affine halfspaces and rational pointed cones via Minkowski–Weyl duality over $\mathbb{Q}$.

**Main declarations**

- `LatticePolytope.ratCast`, `LatticePolytope.rationalPolytope`, `LatticePolytope.IsRationalPolytope`: coordinatewise inclusion $\mathbb{Q}^\iota \hookrightarrow \mathbb{R}^\iota$, rational polytopes, closure under faces, rational dilations, rational translations, and vertex characterizations `LatticePolytope.isRationalPolytope_iff_extremePoints` and `LatticePolytope.exists_latticePolytope_iff_extremePoints`.
- `LatticePolytope.polytopeDenominator`: positive integer denominator of $P \subseteq \mathbb{R}^\iota$ (`[Fintype ι]`), with `LatticePolytope.polytopeDenominator_eq_lcm_extremePoints`, `LatticePolytope.polytopeDenominator_dvd_iff`, `LatticePolytope.polytopeDenominator_latticePolytope`, and `LatticePolytope.exists_latticePolytope_polytopeDenominator_smul`.
- `LatticePolytope.IsRationalCone`: rational pointed cones, rational halfspace cut `LatticePolytope.IsRationalPolytope.inter_rationalHalfspace`, rational Minkowski–Weyl equivalence `LatticePolytope.isRationalCone_iff_exists_rationalHalfspaces`, cone intersection `LatticePolytope.IsRationalPolytope.inter_isRationalCone`, `LatticePolytope.IsRationalCone.inf`, and `LatticePolytope.IsRationalCone.of_isFaceOf`.
- `LatticePolytope.halfUnitIntervalPolytope`: $[0, 1/2] \subseteq \mathbb{R}^{\mathrm{Fin}\,1}$ with denominator $2$, witnessing strictness of rational over integer polytopes.

**Literature-linked results**

- *theorem, close match* — Vertex-denominator divisibility, Minkowski closure, and basic structural properties of rational polytopes and cones. (52 declarations; Beck & Robins 2015; Barvinok 2008; McAllister & Woods 2004)

**Sources**: [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Barvinok 2008](https://doi.org/10.4171/052), *Integer Points in Polyhedra*; [McAllister & Woods 2004](https://doi.org/10.1016/j.jcta.2004.08.006), *The minimum period of the Ehrhart quasi-polynomial of a rational polytope*


### Open Ehrhart Counts and Simplicial Rational Ehrhart–Macdonald Reciprocity

`PaperLib.Combinatorics.LatticePolytope.RationalSimplexEhrhart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/RationalSimplexEhrhart.lean) · 18 public theorems · 8 definitions · 1,249 lines

Flags: 1 formalization caveat

This module defines open-interior lattice-point counts `LatticePolytope.openEhrCount`, integer-extended quasi-polynomial evaluations `LatticePolytope.quasiPolyEval`, and proves rational Ehrhart quasi-polynomiality and Ehrhart–Macdonald reciprocity for arbitrary rational simplices $P = \mathrm{conv}(\mathrm{ratCast}(S)) \subseteq \mathbb{R}^\iota$ (`[Finite ι]` / `[Fintype ι]`):

- **Open Ehrhart lattice counts**: `LatticePolytope.openLatticeSet` and `LatticePolytope.openEhrCount` counting $\mathbb{Z}^\iota \cap q\,\mathrm{relint}(P)$, with finiteness, monotonicity `openEhrCount_le_ehrCount`, and $0$-dilation normalization.
- **Quasi-polynomial integer extension**: `LatticePolytope.quasiPolyEval` extending `Fin T → ℝ[X]` to $\mathbb{Z}$ via `intModFin`.
- **Rational simplex Ehrhart theory and reciprocity**: half-open vs. open fundamental box bijection (`ratHalfOpenBox` / `ratOpenBox` and inversion $p \mapsto V - p$), explicit binomial-basis constituent polynomials `simplexEhrConstituents` of period `D` and degree $\le |S| - 1$, `isQuasiPolynomialOfPeriod_ehrCount_simplex`, `isQuasiPolynomialOfPeriod_openEhrCount_simplex`, and negative-integer evaluation reciprocity `ehrhart_macdonald_simplex`.

**Public declarations** (extracted from source; the module docstring lists none)

`openLatticeSet`, `openLatticeSet_def`, `mem_openLatticeSet`, `openLatticeSet_subset_latticeSet`, `finite_openLatticeSet_of_isBounded`, `openLatticeSet_zero_of_nonempty`, `openEhrCount`, `openEhrCount_def`, `openEhrCount_zero`, `openEhrCount_le_ehrCount`, `quasiPolyEval`, `quasiPolyEval_def`, `quasiPolyEval_natCast`, `ratHalfOpenBox`, `mem_ratHalfOpenBox`, `finite_ratHalfOpenBox`, `simplexEhrConstituents`, `simplexEhrConstituents_def`, `simplexEhrConstituents_natDegree_le`, `ehrCount_simplex_eq_eval`, `isQuasiPolynomialOfPeriod_ehrCount_simplex`, `ehrhart_macdonald_simplex`, `isQuasiPolynomialOfPeriod_openEhrCount_simplex`

**Literature-linked results**

- *theorem, close match* — Rational simplex Ehrhart quasi-polynomiality and half-open parallelepiped enumeration identities. (18 declarations; Stanley 1980; Stanley 1973; McAllister & Woods 2004)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Stanley 1973](https://doi.org/10.1215/s0012-7094-73-04054-4), *Linear homogeneous Diophantine equations and magic labelings of graphs*; [McAllister & Woods 2004](https://doi.org/10.1016/j.jcta.2004.08.006), *The minimum period of the Ehrhart quasi-polynomial of a rational polytope*


### Visible-Facet Covers, Simplicial Subdivisions, and Half-Open Partitions

`PaperLib.Combinatorics.LatticePolytope.RationalTriangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/RationalTriangulation.lean) · 6 public theorems · 0 definitions · 1,444 lines

This module constructs geometric simplicial subdivisions and half-open decompositions for convex polytopes and rational polytopes in $\mathbb{R}^\iota$ (`[Finite ι]`):

- **Visible-facet pyramid cover** (`LatticePolytope.visibleFacets_cover_polytope`): for any polytope $P$ of dimension $\ge 1$ in a finite-dimensional real normed space and any $x_0 \in P$, the pyramids $\mathrm{conv}(\{x_0\} \cup G)$ over facets $G$ of $P$ with $x_0 \notin G$ cover $P$.
- **Disjoint-interior rational simplex cover** (`LatticePolytope.exists_rationalSimplexCover`): every nonempty rational polytope $P_{\mathbb{Q}}(S) \subseteq \mathbb{R}^\iota$ admits a finite cover by full-dimensional rational simplices $\sigma \subseteq S$ whose relative interiors are pairwise disjoint.
- **Half-open and dual-open simplex partition** (`LatticePolytope.exists_halfOpen_rationalSimplex_partition`): using a generic interior point $w \in \mathrm{relint}(P_{\mathbb{Q}}(S))$, every simplex $\sigma$ in the cover is partitioned by its visible facets $E(\sigma) \subsetneq \sigma$ so that the half-open simplices partition $P$ and the complementary open-facet simplices partition $\mathrm{relint}(P)$.

**Public declarations** (extracted from source; the module docstring lists none)

`visibleFacets_cover_polytope`, `exists_rationalSimplexCover`, `mem_rationalSimplex_sdiff_erase_iff`, `mem_intrinsicInterior_rationalSimplex_sdiff_iff`, `biInter_rationalSimplex_erase`, `exists_halfOpen_rationalSimplex_partition`

**Literature-linked results**

- *theorem, close match* — Existence of rational triangulations for every nonempty rational convex polytope without introducing non-vertex rational points. (6 declarations; Stanley 1980; Beck & Robins 2015; Gubeladze & Bruns 2009)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*


### Ehrhart Polynomials, Reflexive Polarity, Hibi's Boundary Formula, and CL-Polytopes

`PaperLib.Combinatorics.LatticePolytope.Reflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/Reflexive.lean) · 42 public theorems · 5 definitions · 778 lines

This module develops the Ehrhart polynomial predicate for subsets $P \subseteq \mathbb{R}^\iota$, bridges `EuclideanSpace ℝ (Fin d)` polytopes to `LatticePolytope.ehrCount` via `WithLp.ofLp`, relates upper one-sided polarity (`InnerProductSpace.oneSidedPolar`) to Batyrev lower polarity (`AlgebraicGeometry.batyrevPolar`) on reflexive lattice polytopes, proves Hibi's interior and boundary dilation lattice-point identities for reflexive polytopes, and introduces canonical-line polytopes (`LatticePolytope.IsCLPolytope`) whose complex Ehrhart roots all have real part $-1/2$, together with positive and negative reflexive witnesses.

**Main declarations**

- `LatticePolytope.IsEhrhartPoly`, `LatticePolytope.poly_eq_of_eval_nat_pos`, `LatticePolytope.IsEhrhartPoly.unique`, `LatticePolytope.IsEhrhartPoly.eq_of_forall_nat_eval_eq`, `LatticePolytope.IsEhrhartPoly.hasEhrhartRationalSeries`, `LatticePolytope.hasEhrhartRationalSeries_iff_exists_isEhrhartPoly`, `LatticePolytope.IsEhrhartPoly.eval_zero_eq_one`: Ehrhart polynomial predicate, uniqueness from positive integer evaluations, and equivalence with `HasEhrhartRationalSeries`.
- `LatticePolytope.mem_latticeSet_image_ofLp_iff`, `LatticePolytope.ehrCount_image_ofLp_eq`, `LatticePolytope.affineDim_image_ofLp_of_nonempty_interior`: Euclidean-to-coordinate-space bridges along `WithLp.ofLp`.
- `LatticePolytope.oneSidedPolar_eq_neg_batyrevPolar`, `LatticePolytope.oneSidedPolar_eq_batyrevPolar_of_neg_eq`, `LatticePolytope.isLatticePolytope_oneSidedPolar_of_isReflexivePolytope`, `LatticePolytope.isReflexivePolytope_oneSidedPolar`, `LatticePolytope.oneSidedPolar_oneSidedPolar_of_isReflexivePolytope`, `LatticePolytope.isReflexivePolytope_iff_oneSidedPolar`: upper one-sided polar duality for reflexive polytopes.
- `LatticePolytope.intToEuclidean_mem_smul_interior_iff`, `LatticePolytope.intToEuclidean_mem_smul_frontier_iff`, `LatticePolytope.frontierLatticeSet`, `LatticePolytope.frontierEhrCount`, `LatticePolytope.finite_frontierLatticeSet`, `LatticePolytope.frontierEhrCount_add_ehrCount_pred`, `LatticePolytope.frontierEhrCount_eq_ehrCount_sub`, `LatticePolytope.ehrCount_eq_one_add_sum_frontierEhrCount`: Hibi's interior-to-previous-dilation bijection and telescoping boundary lattice-point decomposition for reflexive polytopes.
- `LatticePolytope.canonicalLine`, `LatticePolytope.IsCLPolytope`, `LatticePolytope.IsCLPolytope.re_eq_neg_half_of_isEhrhartPoly`, `LatticePolytope.isCLPolytope_iff_forall_isEhrhartPoly`, `LatticePolytope.isCLPolytope_hypercubePolytope_one`, `LatticePolytope.not_isCLPolytope_mirrorSimplexPolytope_two`: the canonical line $\{z \in \mathbb{C} \mid \mathrm{Re}(z) = -1/2\}$, CL-polytopes, the positive $1$-dimensional hypercube witness, and the negative $2$-dimensional mirror Fermat simplex witness.

**Literature-linked results**

- *theorem, close match* — Hibi's palindromic theorem, interior lattice-point characterization, and reflexive duality equivalences. (42 declarations; Hibi 1992; Haase & Melnikov 2006; Athanasiadis 2005)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Ewald 1996](https://doi.org/10.1007/978-1-4612-4044-0), *Combinatorial Convexity and Algebraic Geometry*; [Hibi 1992](https://doi.org/10.1007/bf01204726), *Note dual polytopes of rational convex polytopes*; [Haase & Melnikov 2006](https://doi.org/10.1007/s00026-006-0283-9), *The Reflexive Dimension of a Lattice Polytope*; [Athanasiadis 2005](https://doi.org/10.1515/crll.2005.2005.583.163), *Ehrhart polynomials, simplicial polytopes, magic squares and a conjecture of Stanley*


### Intrinsic Relative Volume of Polytopes

`PaperLib.Combinatorics.LatticePolytope.RelativeVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/RelativeVolume.lean) · 24 public theorems · 3 definitions · 1,406 lines

Flags: 1 formalization caveat

This module develops the intrinsic lattice-normalized relative volume of subsets and convex polytopes $P \subseteq E$ in a finite-dimensional real inner product space $E$ equipped with a $\mathbb{Z}$-submodule $L \subseteq E$. Restricting $L$ to the direction subspace $W = \mathrm{vectorSpan}_{\mathbb{R}}(P)$ yields the induced sublattice $L_W = L \cap W \subseteq W$. Whenever $P$ is nonempty and $L_W$ is a full $\mathbb{Z}$-lattice in $W$ (which holds automatically whenever $L$ is discrete and $P$ is spanned by points in the $\mathbb{Q}$-span of $L$), the intrinsic relative volume of $P$ with respect to $L$ is defined as $$ \mathrm{relVol}_L(P) \coloneqq \frac{\mathrm{vol}_W\bigl((P - x_0) \cap W\bigr)}{\mathrm{covol}(L_W)}, $$ where $x_0 \in \mathrm{affineSpan}_{\mathbb{R}}(P)$ and $\mathrm{vol}_W$ is the Lebesgue measure induced by the inner product on $W$.

**Main declarations**

- `LatticePolytope.stdLattice`, `LatticePolytope.mem_stdLattice_iff`, `LatticePolytope.instDiscreteTopologyStdLattice`, `LatticePolytope.instIsZLatticeStdLattice`, `LatticePolytope.covolume_stdLattice`: the canonical integer lattice $\mathbb{Z}^\iota \subseteq \mathbb{R}^\iota$ in `EuclideanSpace ℝ ι`, with coordinate characterization, discreteness, full-lattice structure, and covolume $1$.
- `LatticePolytope.sublattice`, `LatticePolytope.mem_sublattice_iff`, `LatticePolytope.instDiscreteTopologySublattice`, `LatticePolytope.isZLattice_sublattice_of_subset_span_rat`, `LatticePolytope.isZLattice_sublattice_stdLattice_of_rat`: the sublattice $L \cap W$ induced on a real subspace $W$, discreteness inheritance, and rational-span lattice criteria.
- `LatticePolytope.relativeVolume`, `LatticePolytope.relativeVolume_eq_measureReal_div_covolume`, `LatticePolytope.relativeVolume_eq_of_zero_mem`, `LatticePolytope.relativeVolume_vadd`, `LatticePolytope.relativeVolume_smul`, `LatticePolytope.relativeVolume_neg`, `LatticePolytope.relativeVolume_singleton`, `LatticePolytope.relativeVolume_pos_of_convex`: intrinsic relative volume, base-point independence across the affine span, translation, homogeneous dilation, reflection, singleton, and bounded convex positivity properties.
- `LatticePolytope.relativeVolume_eq_inv_relIndex_mul_of_linearEquiv`, `LatticePolytope.relativeVolume_image_linearIsometryEquiv`: linear-equivalence sublattice index scaling and linear-isometry invariance.
- `LatticePolytope.tendsto_ehrCount_div_pow_relativeVolume`, `LatticePolytope.tendsto_ehrCount_ofLp_div_pow_relativeVolume`: Ehrhart leading-coefficient density convergence $|q P \cap \mathbb{Z}^\iota| / q^{\dim_{\mathrm{aff}}(P)} \to \mathrm{relVol}_{\mathbb{Z}^\iota}(P)$ for compact convex sets containing $0$.
- `LatticePolytope.unitSquare_relativeVolume`, `LatticePolytope.diagonalSegment_relativeVolume`, `LatticePolytope.irrationalSegment_relativeVolume`: concrete positive and hypothesis-sharpness benchmark witnesses in `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Homogeneity, translation invariance, and integral affine transport laws for intrinsic relative volume. (24 declarations; Beck & Robins 2015; McMullen 1978; Reeve 1957)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [McMullen 1978](https://doi.org/10.1007/bf01226481), *Lattice invariant valuations on rational polytopes*; [Reeve 1957](https://doi.org/10.1112/plms/s3-7.1.378), *On the Volume of Lattice Polyhedra*


### Shifted Rational Polytopes and One-Dimensional Obstructions

`PaperLib.Combinatorics.LatticePolytope.ShiftedPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/ShiftedPolytope.lean) · 107 public theorems · 19 definitions · 1,141 lines

Flags: 2 formalization caveats

Theory of shifted (inhomogeneous) rational polyhedra $P_s(A, b, c) = \{ x \in \mathbb{Q}^\kappa : A x \le s b + c \}$ following Mulmuley and Kahle–Michałek: `ENat`-valued cardinalities, exact bridge to homogeneous `ehrCount`, 1D shifted polytopes and rational intervals, asymptotic interval reduction trichotomy, step-size dichotomy, generalized Kahle–Michałek jump-and-drop obstruction (no slope or growth hypotheses), slope-$\ge 1$ drop-only obstruction, 1D rational Ehrhart quasi-polynomiality and Ehrhart–Macdonald reciprocity, and Vergne's rescaling theorem for linear growth.

**Main declarations**

- General shifted polyhedra: `shiftedPolytope`, `shiftedLatticeSet`, `shiftedCountENat`, `shiftedCount`, `convex_shiftedPolytope`, `latticeSet_eq_shiftedLatticeSet_of_pos`, `ehrCount_eq_shiftedCount_of_isBounded`.
- 1D shifted polytopes & intervals: `shiftedPolytope1D`, `shiftedLatticeSet1D`, `shiftedCountENat1D`, `shiftedCount1D`, `shiftedPolytope1DEquiv`, `shiftedLatticeSet1DEquiv`, `ratIccLatticeSet`, `ratIccCount`, `ehrCount_ratIcc`.
- Asymptotic reduction & obstructions: `shiftedPolytope1D_trichotomy`, `exists_eventually_empty_or_Icc_of_finite`, `abs_ratIccCount_sub_length_le_one`, `abs_ratIccCount_sub_linear_le`, `exists_Icc_and_slope_eq_of_linear_growth`, `ratIccCount_shift_normalize`, `ratIccCount_step_dichotomy`, `not_eventually_shiftedCountENat1D_of_jump_and_drop`, `not_eventually_shiftedCountENat1D_of_slope_ge_one`.
- 1D rational Ehrhart theory & Vergne rescaling: `ratIooLatticeSet`, `ratIccQuasiPoly`, `intModFin`, `ratIccConstituent`, `isQuasiPolynomialOfPeriod_ratIccCount`, `neg_ratIccQuasiPoly_neg_eq_ratIoo`, `abs_ratIccQuasiPoly_neg_le`, `constituent_eval_eq_ratIccQuasiPoly`, `abs_constituent_eval_neg_le`, `ehrCount_unitInterval_nat`, `vergne_rescaling_linear`, `vergne_rescaling_period`, `vergne_rescaling_mul_den`.
- Witnesses: `shiftedWitness1D_eq_Icc`, `not_eventually_shiftedCountENat1D_ex`, `not_eventually_shiftedCountENat1D_slope_one_ex`, `vergne_rescaling_witness`.

**Literature-linked results**

- *theorem, close match* — Homogeneous lifting bridges, one-dimensional asymptotic interval formulas, and shifted quasi-polynomiality bounds. (107 declarations; Beck & Robins 2015; McAllister & Woods 2004; Benson 1983; Diaz & Robins 1997)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [McAllister & Woods 2004](https://doi.org/10.1016/j.jcta.2004.08.006), *The minimum period of the Ehrhart quasi-polynomial of a rational polytope*; [Benson 1983](https://doi.org/10.1007/bf01394026), *Growth series of finite extensions of ℤⁿ are rational*; [Diaz & Robins 1997](https://doi.org/10.2307/2951842), *The Ehrhart Polynomial of a Lattice Polytope*


### Half-Open Simplicial Cone Decomposition

`PaperLib.Combinatorics.LatticePolytope.SimplicialCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/SimplicialCone.lean) · 23 public theorems · 15 definitions · 1,389 lines

This module develops a completely constructive theory of half-open simplicial cones in $\mathbb{Q}^d$ generated by lattice vectors in $\mathbb{N}^d$, together with:

1. A computable lattice box enumerator `PolyhedralSet.boxPoints` and a computable rational linear solver `PolyhedralSet.solveLinearQ` for systems with linearly independent columns.
2. Computable half-space subdivision `PolyhedralSet.HalfOpenCone.cutCone` partitioning the intersection of any half-open simplicial cone with a closed rational half-space into pairwise disjoint half-open simplicial cones, yielding `PolyhedralSet.HalfOpenCone.polyhedralConeDecomp` for any finite system of homogeneous linear inequalities on the nonnegative orthant.

**Main declarations**

- `PolyhedralSet.boxPoints`: computable duplicate-free enumeration of a lattice box in $\mathbb{N}^d$.
- `PolyhedralSet.solveLinearQ`: computable rational solver for linearly independent columns.
- `PolyhedralSet.HalfOpenCone`, `PolyhedralSet.HalfOpenCone.toSet`, `PolyhedralSet.HalfOpenCone.IsSimplicial`: half-open cones with integral rays and strictness flags.
- `PolyhedralSet.HalfOpenCone.orthantCone`, `PolyhedralSet.HalfOpenCone.cutCone`, `PolyhedralSet.HalfOpenCone.polyhedralConeDecomp`: computable simplicial cone triangulation of polyhedral cones in $\mathbb{Q}_{\ge 0}^d$.

**Literature-linked results**

- *theorem, close match* — Disjoint half-open simplicial cone decompositions and Benson-style rational generating-function compatibility. (23 declarations; Benson 1983; Stanley 1973; Stanley 1980)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Benson 1983](https://doi.org/10.1007/bf01394026), *Growth series of finite extensions of ℤⁿ are rational*; [Stanley 1973](https://doi.org/10.1215/s0012-7094-73-04054-4), *Linear homogeneous Diophantine equations and magic labelings of graphs*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*


### Simplicial Cone Decomposition and Ehrhart's Theorem for Lattice Polytopes

`PaperLib.Combinatorics.LatticePolytope.SimplicialEhrhart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/SimplicialEhrhart.lean) · 39 public theorems · 5 definitions · 962 lines

This module proves Ehrhart's rationality and polynomiality theorem for arbitrary nonempty lattice polytopes $P = \mathrm{conv}(\mathrm{inc}(S)) \subseteq \mathbb{R}^\iota$ ($\iota$ finite). We establish integrality of every coefficient of $h^*(P; X)$ for any $P \subseteq \mathbb{R}^\iota$; construct the floor-fractional cone decomposition for affinely independent vertex sets $S$ via the half-open fundamental parallelepiped $\Pi(S)$, deriving the nonnegative height generating polynomial for $h^*(\mathrm{conv}(S); X)$; and prove general Ehrhart rationality by strong induction on $|S|$ via visible-face coning, the exposed-face pyramid intersection identity, and inclusion-exclusion across all dilations $q \in \mathbb{N}$.

**Main declarations**

- `LatticePolytope.latticePolytope`: convex hull $\mathrm{conv}(\mathrm{inc}(S)) \subseteq \mathbb{R}^\iota$ of $S : \mathrm{Finset}(\iota \to \mathbb{Z})$, with polytopality, compactness, boundedness, and barycentric weight characterizations.
- `LatticePolytope.exists_int_coeff_hStarPolyAt`, `LatticePolytope.exists_int_coeff_hStarPoly`: integrality of all coefficients of $h^*_d(P; X)$ and $h^*(P; X)$.
- `LatticePolytope.simplexConeVec`, `LatticePolytope.halfOpenParallelepiped`: cone lift $(z, 1) \in \mathbb{Z}^{\mathrm{Option}\,\iota}$ and half-open fundamental parallelepiped $\Pi(S)$, with finiteness and height bounds $0 \le p(\mathrm{none}) < |S|$.
- `LatticePolytope.linearIndependent_simplexConeVec_of_affineIndependent`, `LatticePolytope.affineDim_latticePolytope_of_affineIndependent`, `LatticePolytope.simplexLatticeEquiv`, `LatticePolytope.one_sub_X_pow_mul_ehrhartSeries_simplex`, `LatticePolytope.hStarPoly_latticePolytope_of_affineIndependent`, `LatticePolytope.hasEhrhartRationalSeries_of_affineIndependent`, `LatticePolytope.coeff_hStarPoly_nonneg_of_affineIndependent`: simplicial cone decomposition and Ehrhart rationality for lattice simplices.
- `LatticePolytope.exists_subset_eq_latticePolytope_of_isFace`, `LatticePolytope.hasEhrhartRationalSeries_latticePolytope`, `LatticePolytope.exists_ehrhartPoly_latticePolytope`, `LatticePolytope.hasEhrhartRationalSeries_convexHull_intCast`: Ehrhart's theorem for general nonempty lattice polytopes.
- `LatticePolytope.nonUnimodularTriangle_hasEhrhartRationalSeries`, `LatticePolytope.nonSimplicialQuad_hasEhrhartRationalSeries`: planar witnesses on `Fin 2 → ℝ`.

**Literature-linked results**

- *theorem, close match* — Proof of Ehrhart's polynomiality theorem for lattice polytopes via simplicial cone decomposition. (39 declarations; Stanley 1980; Betke & McMullen 1985; Payne 2007)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Betke & McMullen 1985](https://doi.org/10.1007/bf01312545), *Lattice points in lattice polytopes*; [Payne 2007](https://doi.org/10.1007/s00454-007-9002-5), *Ehrhart Series and Lattice Triangulations*


### Symmetric Lattice Polytopes and the Integer Decomposition Property

`PaperLib.Combinatorics.LatticePolytope.SymmetricIDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/SymmetricIDP.lean) · 40 public theorems · 4 definitions · 926 lines

Reusable theory of the integer decomposition property (IDP) and coordinate-permutation symmetry for subsets and lattice polytopes in $\mathbb{R}^\iota$.

**Main declarations**

- Integer decomposition property: `LatticePolytope.HasIntegerDecomposition`, `LatticePolytope.hasIntegerDecomposition_def`, `LatticePolytope.hasIntegerDecomposition_iff`, `LatticePolytope.hasIntegerDecomposition_iff_pos`, `LatticePolytope.hasIntegerDecomposition_empty`, `LatticePolytope.hasIntegerDecomposition_singleton_intCast`, `LatticePolytope.HasIntegerDecomposition.image_affineEquiv`, `LatticePolytope.HasIntegerDecomposition.translate`, `LatticePolytope.HasIntegerDecomposition.reindexPolytope`, `LatticePolytope.HasIntegerDecomposition.prodPolytope`, `LatticePolytope.HasIntegerDecomposition.constCoordPolytope`, `LatticePolytope.hasIntegerDecomposition_segment_intCast`, `LatticePolytope.hasIntegerDecomposition_unitCube`, `LatticePolytope.hasIntegerDecomposition_standardSimplex`, `LatticePolytope.hasIntegerDecomposition_unitSimplex`.
- Coordinate-permutation symmetry: `LatticePolytope.IsSymmetric`, `LatticePolytope.isSymmetric_def`, `LatticePolytope.isSymmetric_iff`, `LatticePolytope.IsSymmetric.comp_perm`, `LatticePolytope.IsSymmetric.comp_perm_mem_iff`, `LatticePolytope.IsSymmetric.smul`, `LatticePolytope.IsSymmetric.convexHull`, `LatticePolytope.IsSymmetric.extremePoints`, `LatticePolytope.IsSymmetric.inter`, `LatticePolytope.IsSymmetric.union`, `LatticePolytope.IsSymmetric.reindexPolytope`, `LatticePolytope.isSymmetric_convexHull_range_comp_perm`, `LatticePolytope.isSymmetric_unitCube`, `LatticePolytope.isSymmetric_standardSimplex`, `LatticePolytope.isSymmetric_unitSimplex`, `LatticePolytope.isSymmetric_hyperplane_eq_sum_const`.
- Even-sum tetrahedron counterexample: `LatticePolytope.evenSumTetrahedronVertices`, `LatticePolytope.evenSumTetrahedronVertices_def`, `LatticePolytope.mem_evenSumTetrahedronVertices`, `LatticePolytope.evenSumTetrahedron`, `LatticePolytope.evenSumTetrahedron_def`, `LatticePolytope.isLatticePolytope_evenSumTetrahedron`, `LatticePolytope.isSymmetric_evenSumTetrahedron`, `LatticePolytope.nonneg_of_mem_evenSumTetrahedron`, `LatticePolytope.mem_evenSumTetrahedron_intCast_iff`, `LatticePolytope.even_sum_of_mem_evenSumTetrahedron`, `LatticePolytope.ones_mem_two_smul_evenSumTetrahedron`, `LatticePolytope.not_hasIntegerDecomposition_evenSumTetrahedron`, `LatticePolytope.exists_symmetric_latticePolytope_not_hasIntegerDecomposition`.

**Literature-linked results**

- *theorem, close match* — Transport of the integer decomposition property under products, translations, and unimodular equivalences. (40 declarations; Ohsugi & Hibi 1998; Cox, Haase, Hibi & Higashitani 2014; Schepers & Van Langenhoven 2013)

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Ohsugi & Hibi 1998](https://doi.org/10.1006/jabr.1998.7476), *Normal Polytopes Arising from Finite Graphs*; [Cox, Haase, Hibi & Higashitani 2014](https://doi.org/10.37236/4204), *Integer Decomposition Property of Dilated Polytopes*; [Schepers & Van Langenhoven 2013](https://doi.org/10.1007/s00026-013-0185-6), *Unimodality Questions for Integrally Closed Lattice Polytopes*


### Symplectic Dyck Paths and Triangular FFLV Coordinates

`PaperLib.Combinatorics.LatticePolytope.SymplecticDyckPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/SymplecticDyckPath.lean) · 72 public theorems · 19 definitions · 1,021 lines

Triangular index poset `LatticePolytope.FFLVIdx` for symplectic and type-B FFLV coordinates, column-descending and row-ascending linear ordering (`LatticePolytope.fflvCoordEquiv`, `LatticePolytope.fflvCoordOrderIso`), symplectic Dyck paths (`LatticePolytope.SymplecticDyckPath`), type-B weights (`LatticePolytope.dyckWeightB`, `LatticePolytope.dyckDoubleWeightB`), path sums and bounds (`LatticePolytope.dyckSumC`, `LatticePolytope.dyckSumB`, `LatticePolytope.dyckBoundC`, `LatticePolytope.dyckBoundB`), and horizontal/vertical chain constructors (`LatticePolytope.horizRun`, `LatticePolytope.vertRun`, `LatticePolytope.isChain_splice`) under standard Lean axioms.

**Main declarations**

- Triangular index and coordinate ordering: `LatticePolytope.FFLVIdx`, `LatticePolytope.FFLVIdx.ext`, `LatticePolytope.FFLVIdx.row_lt`, `LatticePolytope.FFLVIdx.rank_pos`, `LatticePolytope.FFLVIdx.col_le`, `LatticePolytope.FFLVIdx.subtypeEquiv`, `LatticePolytope.instFintypeFFLVIdx`, `LatticePolytope.FFLVIdx.isShortDiag`, `LatticePolytope.instDecidablePredIsShortDiag`, `LatticePolytope.instLinearOrderFFLVIdx`, `LatticePolytope.fflvIdx_le_iff`, `LatticePolytope.fflvIdx_lt_iff`, `LatticePolytope.fflvCoordPos`, `LatticePolytope.fflvCoordPos_lt`, `LatticePolytope.strictMono_fflvCoordPos`, `LatticePolytope.card_fflvIdx`, `LatticePolytope.fflvCoordEquiv`, `LatticePolytope.strictMono_fflvCoordEquiv`, `LatticePolytope.fflvCoordEquiv_lt_iff`, `LatticePolytope.fflvCoordOrderIso`.
- Symplectic Dyck paths, weights, sums, and bounds: `LatticePolytope.DyckStep`, `LatticePolytope.instDecidableRelDyckStep`, `LatticePolytope.SymplecticDyckPath`, `LatticePolytope.SymplecticDyckPath.startCell`, `LatticePolytope.SymplecticDyckPath.endCell`, `LatticePolytope.SymplecticDyckPath.startRow`, `LatticePolytope.SymplecticDyckPath.nodup`, `LatticePolytope.SymplecticDyckPath.coord_bounds`, `LatticePolytope.SymplecticDyckPath.finite`, `LatticePolytope.dyckWeightB`, `LatticePolytope.dyckDoubleWeightB`, `LatticePolytope.two_mul_dyckWeightB`, `LatticePolytope.dyckSumC`, `LatticePolytope.dyckSumB`, `LatticePolytope.dyckBoundC`, `LatticePolytope.dyckBoundB`, `LatticePolytope.mem_le_list_sum_map`.
- Path builders and witnesses: `LatticePolytope.isChain_dyckStep_pairwise_sumLt`, `LatticePolytope.isChain_dyckStep_pairwise_coordLe`, `LatticePolytope.horizRun`, `LatticePolytope.vertRun`, `LatticePolytope.isChain_splice`, `LatticePolytope.splice_ne_nil`, `LatticePolytope.splice_head`, `LatticePolytope.splice_getLast`, `LatticePolytope.exists_dyckPath_mem`, `LatticePolytope.fflvCoordEquiv_fin2_witness`.

**Literature-linked results**

- *theorem, close match* — Order-isomorphism properties, Dyck-path chain inequalities, and weight compatibility identities in symplectic FFLV coordinates. (72 declarations; Makhlin 2019; Feigin & Makhlin 2016; Ardila, Bliem & Salazar 2011; T. Backhaus & C. Desczyk 2015)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Makhlin 2019](https://doi.org/10.5802/alco.41), *FFLV-type monomial bases for type B*; [Feigin & Makhlin 2016](https://doi.org/10.1007/s10801-016-0735-1), *Vertices of FFLV polytopes*; [Ardila, Bliem & Salazar 2011](https://doi.org/10.1016/j.jcta.2011.06.004), *Gelfand–Tsetlin polytopes and Feigin–Fourier–Littelmann–Vinberg polytopes as marked poset polytopes*; [T. Backhaus & C. Desczyk 2015](https://doi.org/10.5802/jolt.862), *PBW Filtration: Feigin-Fourier-Littelmann Modules Via Hasse Diagrams*


### Half-Open Simplices and Polytope Triangulations

`PaperLib.Combinatorics.LatticePolytope.Triangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/Triangulation.lean) · 14 public theorems · 2 definitions · 1,192 lines

Reusable triangulation and half-open decomposition theory for convex polytopes: half-open simplices (`Convex.halfOpenSimplex`), inductive facet-cone triangulation of full-dimensional polytopes (`Convex.exists_simplex_triangulation_of_nonempty_interior`), affine-span reduction for general nonempty polytopes (`Convex.exists_simplex_triangulation`), hyperplane-avoiding half-open decomposition (`Convex.exists_halfOpenSimplex_decomp`), and explicit unit-square witnesses on `[0, 1]^2 ⊆ EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Convex.halfOpenSimplex`, `Convex.halfOpenSimplex_def`, `Convex.mem_halfOpenSimplex_iff`, `Convex.halfOpenSimplex_subset_closedSimplex`, `Convex.halfOpenSimplex_empty`, `Convex.halfOpenSimplex_univ_of_affineIndependent`, `Convex.halfOpenSimplex_nonempty_of_ne_univ`, `Convex.halfOpenSimplex_nonempty_univ`, `Convex.image_halfOpenSimplex`.
- `Convex.exists_simplex_triangulation_of_nonempty_interior`, `Convex.exists_simplex_triangulation`, `Convex.exists_halfOpenSimplex_decomp`.
- `Convex.unitSquare_halfOpenSimplex_decomp_witness`, `Convex.unitSquare_not_covered_by_one_simplex`, `Convex.unitSquare_invalid_strict_witnesses`.

**Literature-linked results**

- *theorem, close match* — Disjoint half-open simplicial decomposition identities and incidence properties for convex polytope triangulations. (14 declarations; Stanley 1980; Stanley 1992; Payne 2007)

**Sources**: [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Stanley 1992](https://doi.org/10.1090/s0894-0347-1992-1157293-9), *Subdivisions and local ℎ-vectors*; [Payne 2007](https://doi.org/10.1007/s00454-007-9002-5), *Ehrhart Series and Lattice Triangulations*


### Primitive Integer Vectors, Lattice Segments, and Unimodular Equivalences

`PaperLib.Combinatorics.LatticePolytope.Unimodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/Unimodular.lean) · 63 public theorems · 10 definitions · 940 lines

Reusable Layer 3 theory of primitive integer vectors in $\mathbb{Z}^\iota$, unimodular matrix preservation via $\mathrm{GL}(\iota, \mathbb{Z})$, lattice polytopes, primitive lattice segments and lattice lengths, empty lattice polytopes, linear-functional extrema on lattice polytopes, and matrix presentations $x \mapsto A x + v$ of unimodular affine equivalences.

**Main declarations**

- Primitive vectors and $\mathrm{GL}(\iota, \mathbb{Z})$ invariance: `LatticePolytope.IsPrimitiveVec`, `LatticePolytope.transposeGL`, `LatticePolytope.IsPrimitiveVec.mulVec_gl`, `LatticePolytope.IsPrimitiveVec.vecMul_gl`, `LatticePolytope.isPrimitiveVec_row_of_gl`, `LatticePolytope.isPrimitiveVec_sum_rows_of_gl`, `LatticePolytope.exists_primitiveVec_direction`, `LatticePolytope.IsPrimitiveVec.exists_int_smul_of_intCast_eq`.
- Lattice polytopes, primitive segments, and emptiness: `LatticePolytope.IsLatticePolytope`, `LatticePolytope.IsPrimitiveSegment`, `LatticePolytope.latticeSegmentLength`, `LatticePolytope.ncard_latticePoints_segment`, `LatticePolytope.latticeSegmentLength_eq_gcd`, `LatticePolytope.isPrimitiveSegment_iff_latticeSegmentLength_eq_one`, `LatticePolytope.isPrimitiveSegment_iff_isPrimitiveVec_sub`, `LatticePolytope.IsEmptyLatticePolytope`, `LatticePolytope.affineEquiv_image_extremePoints`.
- Linear functional extrema on polytopes: `LatticePolytope.isBounded_image_linear`, `LatticePolytope.sSup_image_linear_convexHull_finset`, `LatticePolytope.sInf_image_linear_convexHull_finset`, `LatticePolytope.IsCompact.exists_mem_eq_sSup_linear`, `LatticePolytope.IsCompact.exists_mem_eq_sInf_linear`, `LatticePolytope.IsLatticePolytope.exists_int_eq_sSup_sInf_linear`.
- Matrix unimodular equivalences and row operations: `LatticePolytope.matrixAffineEquiv`, `LatticePolytope.isUnimodularAffineEquiv_matrixAffineEquiv`, `LatticePolytope.isUnimodularAffineEquiv_iff_exists_gl`, `LatticePolytope.exists_gl_of_abs_det_eq_one`, `LatticePolytope.permMatrixGL`, `LatticePolytope.negRowGL`, `LatticePolytope.rowReplaceNegSum`.

**Literature-linked results**

- *theorem, close match* — Unimodular preservation of lattice-point counts, primitive-vector characterizations, and lattice extrema properties. (63 declarations; Sturmfels 1995; Gubeladze & Bruns 2009; Viêt, Gubeladze & Bruns 1997)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Viêt, Gubeladze & Bruns 1997](https://doi.org/10.1515/crll.1997.485.123), *Normal polytopes, triangulations, and Koszul algebras.*


### Unimodular Lattice Simplices and Open-Simplex Lattice Enumeration

`PaperLib.Combinatorics.LatticePolytope.UnimodularSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/UnimodularSimplex.lean) · 8 public theorems · 1 definitions · 366 lines

This module defines unimodular lattice simplices in $\mathbb{R}^\iota$ and proves their basic structural and enumerative properties: unimodularity passes to faces, integer points in the $q$-fold dilation of the relative interior of a unimodular simplex correspond bijectively to positive integer combinations of its vertices summing to $q$, and their count equals $\binom{q - 1}{|\sigma| - 1}$.

**Main declarations**

- `LatticePolytope.IsUnimodularLatticeSimplex`, `LatticePolytope.isUnimodularLatticeSimplex_def`, `LatticePolytope.isUnimodularLatticeSimplex_iff`, `LatticePolytope.IsUnimodularLatticeSimplex.subset`.
- `LatticePolytope.IsUnimodularLatticeSimplex.mem_smul_intrinsicInterior_iff`, `LatticePolytope.IsUnimodularLatticeSimplex.ncard_smul_intrinsicInterior`.
- `LatticePolytope.isUnimodularLatticeSimplex_singleton_zero`, `LatticePolytope.isUnimodularLatticeSimplex_stdBasis`, `LatticePolytope.not_isUnimodularLatticeSimplex_double_segment`.

**Literature-linked results**

- *theorem, close match* — Hereditary passing of unimodularity to faces and open-simplex integer-point bijections. (8 declarations; Stanley 1980; Betke & McMullen 1985; Payne 2007)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Brøndsted 1983](https://doi.org/10.1007/978-1-4612-1148-8), *An Introduction to Convex Polytopes*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Betke & McMullen 1985](https://doi.org/10.1007/bf01312545), *Lattice points in lattice polytopes*; [Payne 2007](https://doi.org/10.1007/s00454-007-9002-5), *Ehrhart Series and Lattice Triangulations*


### Unimodular Triangulations and Stanley's $h^*$-Polynomial Theorem

`PaperLib.Combinatorics.LatticePolytope.UnimodularTriangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/UnimodularTriangulation.lean) · 21 public theorems · 4 definitions · 1,207 lines

This module develops unimodular triangulations of convex lattice polytopes $P \subseteq \mathbb{R}^\iota$, affine-dimension and Euler-characteristic rigidity for unimodular triangulations, Stanley's (1980) lattice-point enumeration and $h^*$-polynomial identification $h^*(P; X) = H_{K, d + 1}(X)$, and the concrete witness of the standard $d$-simplex in $\mathbb{R}^d$.

**Main declarations**

- `LatticePolytope.IsUnimodularTriangulation`, `LatticePolytope.isUnimodularTriangulation_def`, `LatticePolytope.isUnimodularTriangulation_iff`, `LatticePolytope.IsUnimodularTriangulation.faces_card_le`.
- `LatticePolytope.IsUnimodularTriangulation.affineDim_eq`, `LatticePolytope.IsUnimodularTriangulation.eulerChar_eq_one`, `LatticePolytope.IsUnimodularTriangulation.hNumber_succ_eq_zero`, `LatticePolytope.IsUnimodularTriangulation.natDegree_hPolynomial_le`.
- `LatticePolytope.IsUnimodularTriangulation.ehrCount_eq_sum_faceCount_choose`, `LatticePolytope.IsUnimodularTriangulation.one_sub_X_pow_mul_ehrhartSeries`, `LatticePolytope.IsUnimodularTriangulation.hStarPoly_eq_map_hPolynomial`, `LatticePolytope.IsUnimodularTriangulation.coeff_hStarPoly_eq_hNumber`, `LatticePolytope.IsUnimodularTriangulation.hasEhrhartRationalSeries`.
- `LatticePolytope.standardSimplexVertices`, `LatticePolytope.standardSimplexVertices_def`, `LatticePolytope.mem_standardSimplexVertices`, `LatticePolytope.standardSimplex`, `LatticePolytope.standardSimplex_def`, `LatticePolytope.mem_standardSimplex`, `LatticePolytope.convexHull_standardSimplexVertices`, `LatticePolytope.standardSimplexComplex`, `LatticePolytope.standardSimplexComplex_toPreAbstractSimplicialComplex`, `LatticePolytope.mem_standardSimplexComplex_faces`, `LatticePolytope.standardSimplexComplex_isUnimodularTriangulation`, `LatticePolytope.hStarPoly_standardSimplex`.

**Literature-linked results**

- *theorem, close match* — Affine-dimension rigidity and Stanley's h*-polynomial identification via unimodular triangulations. (21 declarations; Stanley 1980; Viêt, Gubeladze & Bruns 1997; Payne 2007)

**Sources**: [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Stanley 1980](https://doi.org/10.1016/s0167-5060(08)70717-9), *Decompositions of Rational Convex Polytopes*; [Viêt, Gubeladze & Bruns 1997](https://doi.org/10.1515/crll.1997.485.123), *Normal polytopes, triangulations, and Koszul algebras.*; [Payne 2007](https://doi.org/10.1007/s00454-007-9002-5), *Ehrhart Series and Lattice Triangulations*


### Integer Decomposition Property, Very Ampleness, and Unimodality of $h^*$-Vectors

`PaperLib.Combinatorics.LatticePolytope.VeryAmple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/VeryAmple.lean) · 69 public theorems · 12 definitions · 1,312 lines

Flags: states conjecture(s)

This module develops textbook Ehrhart theory for the integer decomposition property (IDP), very ampleness, unimodality and log-concavity of $h^*$-vectors, alternating binomial coefficient identities, and the open IDP unimodality conjecture over `LatticePolytope` carriers in $\mathbb{R}^\iota$:

1. **Integer decomposition property and very ampleness**: `HasIntegerDecompAt P k` (every lattice point of $k P$ is a sum of $k$ lattice points in $P$), cone-height characterization `hasIntegerDecompAt_iff_cone`, `HasIDP` (all $k \ge 2$, equivalently $k \ge 1$ or all $k$), and `IsVeryAmple` (all $k \ge N$ for some $N \ge 1$), together with closure under Cartesian products (`HasIDP.prodPolytope`, `IsVeryAmple.prodPolytope`), non-IDP product inheritance (`not_hasIDP_prodPolytope_left`, `not_hasIDP_prodPolytope_right`), coordinate reindexing, and unimodular affine equivalences.
2. **Ehrhart polynomials, binomial expansions, and $h^*$-vector properties**: uniqueness of the Ehrhart polynomial (`ehrhartPoly_unique`), invariance of `hStarPoly` under coordinate reindexing and unimodular affine equivalences, the alternating binomial expansion `coeff_hStarPoly_eq_sum_choose` and its inverse `ehrCount_eq_sum_hStarPoly_coeff_choose` / `hStarPoly_eq_of_ehrCount_eq_sum_choose`, cardinality of `Finset.Nat.antidiagonalTuple`, unimodality (`HasUnimodalHStar`) and log-concavity (`HasLogConcaveHStar`) via `IsUnimodalFin` and `IsLogConcaveFin`, and unimodality of nonnegative internal-zero-free log-concave $h^*$-vectors (`HasLogConcaveHStar.hasUnimodalHStar`).
3. **Open IDP unimodality conjecture and concrete witnesses**: `IDPUnimodalityConjecture` (Schepers– Van Langenhoven / Ferroni–Higashitani) with its universe-polymorphic equivalence `idpUnimodalityConjecture_iff_forall_finite`, positive witnesses on $[0, 1]^2$ and $\{0\}$, and a negative witness on the $3$-dimensional parity simplex $\mathrm{conv}\{(0,0,0), (1,1,0), (1,0,1), (0,1,1)\}$ failing both `IsVeryAmple` and `HasIDP`.

**Main declarations**

- `LatticePolytope.HasIntegerDecompAt`, `LatticePolytope.HasIDP`, `LatticePolytope.IsVeryAmple`, `LatticePolytope.hasIntegerDecompAt_iff_cone`.
- `LatticePolytope.IsLatticePolytope.prodPolytope`, `LatticePolytope.HasIDP.prodPolytope`, `LatticePolytope.IsVeryAmple.prodPolytope`, `LatticePolytope.not_hasIDP_prodPolytope_left`, `LatticePolytope.not_hasIDP_prodPolytope_right`, `LatticePolytope.HasIDP.image_affineEquiv`, `LatticePolytope.IsVeryAmple.image_affineEquiv`.
- `LatticePolytope.ehrhartPoly_unique`, `LatticePolytope.hStarPoly_reindexPolytope`, `LatticePolytope.hStarPoly_image_affineEquiv`, `LatticePolytope.coeff_hStarPoly_eq_sum_choose`, `LatticePolytope.ehrCount_eq_sum_hStarPoly_coeff_choose`, `LatticePolytope.hStarPoly_eq_of_ehrCount_eq_sum_choose`, `LatticePolytope.card_antidiagonalTuple_succ`.
- `LatticePolytope.hStarVec`, `LatticePolytope.HasUnimodalHStar`, `LatticePolytope.HasLogConcaveHStar`, `LatticePolytope.HasLogConcaveHStar.hasUnimodalHStar`.
- `LatticePolytope.IDPUnimodalityConjecture`, `LatticePolytope.idpUnimodalityConjecture_iff_forall_finite`.
- `LatticePolytope.unitSquare2D_hasIDP`, `LatticePolytope.unitSquare2D_isVeryAmple`, `LatticePolytope.unitSquare2D_hasUnimodalHStar`, `LatticePolytope.paritySimplex3D_not_isVeryAmple`.

**Literature-linked results**

- *conjecture, exact match* — Open unimodality conjecture asserting that every nonempty IDP lattice polytope has a unimodal h*-vector. (1 declaration; Schepers & Van Langenhoven 2013; Ferroni & Higashitani 2024)
- *theorem, close match* — Hierarchy between IDP and very ampleness, concrete unimodal examples, and reformulations of the IDP unimodality conjecture. (69 declarations; Schepers & Van Langenhoven 2013; Ferroni & Higashitani 2024; Cox, Haase, Hibi & Higashitani 2014; Haase, Nill & Payne 2009)

**Sources**: [Gubeladze & Bruns 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Schepers & Van Langenhoven 2013](https://doi.org/10.1007/s00026-013-0185-6), *Unimodality Questions for Integrally Closed Lattice Polytopes*; [Ferroni & Higashitani 2024](https://doi.org/10.4171/emss/86), *Examples and counterexamples in Ehrhart theory*; [Cox, Haase, Hibi & Higashitani 2014](https://doi.org/10.37236/4204), *Integer Decomposition Property of Dilated Polytopes*; [Haase, Nill & Payne 2009](https://doi.org/10.1515/crelle.2009.096), *Cayley decompositions of lattice polytopes and upper bounds for h*-polynomials*


### Ehrhart Theory for Matrix Zonotopes and Stanley's Zonotope Theorem

`PaperLib.Combinatorics.LatticePolytope.ZonotopeEhrhart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LatticePolytope/ZonotopeEhrhart.lean) · 38 public theorems · 10 definitions · 1,461 lines

This module develops Ehrhart theory for matrix zonotopes $Z(A) = \{ A c : c \in [0, 1]^\kappa \} \subseteq \mathbb{R}^\iota$ generated by the columns of a real or integer matrix $A$, together with maximal-minor greatest common divisors $\gcd(A_F)$ over linearly independent column subsets $F$, Stanley's Zonotope Ehrhart Theorem $\mathrm{ehr}_{Z(A)}(t) = \sum_{F \in \mathcal{I}(A)} \gcd(A_F)\, t^{|F|}$, the explicit Ehrhart polynomial $P_{Z(A)}(X)$ and rationality of $\mathrm{Ehr}_{Z(A)}(X)$, block-diagonal multiplicativity, and concrete planar and segment benchmark witnesses under standard Lean axioms.

**Main declarations**

- Matrix zonotopes (`namespace Matrix`): `Matrix.zonotope`, `Matrix.zonotope_def`, `Matrix.mem_zonotope_iff`, `Matrix.zero_mem_zonotope`, `Matrix.zonotope_nonempty`, `Matrix.convex_zonotope`, `Matrix.isPolytope_zonotope`, `Matrix.isCompact_zonotope`, `Matrix.isBounded_zonotope`, `Matrix.image_mulVecLin_zonotope`, `Matrix.ehrCount_unit_mul_zonotope`, `Matrix.zonotope_fromBlocks_zero`, `Matrix.zonotope_blockDiagonal'`.
- Minor gcds and independent column subsets (`namespace Matrix`): `Matrix.submatrixMinorGcd`, `Matrix.submatrixMinorGcd_def`, `Matrix.submatrixMinorGcd_empty`, `Matrix.submatrixMinorGcd_singleton`, `Matrix.submatrixMinorGcd_unit_mul`, `Matrix.submatrixMinorGcd_pos_of_linearIndependent`, `Matrix.submatrixMinorGcd_eq_natAbs_det`, `Matrix.indepColSubsets`, `Matrix.indepColSubsets_def`, `Matrix.mem_indepColSubsets_iff`, `Matrix.empty_mem_indepColSubsets`, `Matrix.card_le_of_mem_indepColSubsets`, `Matrix.colSetMinorGcd`, `Matrix.colSetMinorGcd_def`, `Matrix.colSetMinorGcd_empty`, `Matrix.zonotopeEhrPoly`, `Matrix.zonotopeEhrPoly_def`, `Matrix.eval_zonotopeEhrPoly`.
- Stanley's Zonotope Ehrhart Theorem and witnesses (`namespace LatticePolytope`): `LatticePolytope.ehrCount_zonotope_eq_sum`, `LatticePolytope.ehrCount_zonotope_eq_sum_image`, `LatticePolytope.ehrCount_finset_zonotope_eq_sum`, `LatticePolytope.hasEhrhartRationalSeries_zonotope`, `LatticePolytope.ehrCount_zonotope_fromBlocks_zero`, `LatticePolytope.ehrCount_zonotope_blockDiag`, `LatticePolytope.unitSegment`, `LatticePolytope.ehrCount_unitSegment`, `LatticePolytope.shearParallelogram`, `LatticePolytope.shearParallelogram_minorGcd`, `LatticePolytope.ehrCount_shearParallelogram`.

**Literature-linked results**

- *theorem, close match* — Proof of Stanley's zonotope Ehrhart theorem expressing lattice-point counts via linearly independent column determinants. (38 declarations; McMullen 1971; Gover & Krikorian 2010; Beck, Jochemko & McCullough 2017; Greene & Zaslavsky 1983)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [McMullen 1971](https://doi.org/10.1090/s0002-9947-1971-0279689-2), *On zonotopes*; [Gover & Krikorian 2010](https://doi.org/10.1016/j.laa.2010.01.031), *Determinants and the volumes of parallelotopes and zonotopes*; [Beck, Jochemko & McCullough 2017](https://doi.org/10.1090/tran/7384), *h*-polynomials of zonotopes*; [Greene & Zaslavsky 1983](https://doi.org/10.1090/s0002-9947-1983-0712251-1), *On the Interpretation of Whitney Numbers Through Arrangements of Hyperplanes, Zonotopes, Non-Radon Partitions, and Orientations of Graphs*


