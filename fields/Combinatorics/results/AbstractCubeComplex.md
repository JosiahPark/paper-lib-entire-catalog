# Abstract Cube Complex

Area `PaperLib.Combinatorics.AbstractCubeComplex` of DeepMind's PaperLib: 15 modules, 177 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 31 | Abstract Combinatorial Cube Complexes |
| `CubeConvexity` | 12 | Geodesic Convexity, Median Helly Property, and Flagness of Osajda Thickenings |
| `CubeHyperplanes` | 9 | Hyperplane Crossing Characterization of Cubical Adjacency |
| `CycleComplex` | 11 | Cycle Cube Complexes and Circle Topology |
| `CycleFiveLarge` | 3 | Five-Largeness and Sharpness for Cycle Cube Complexes |
| `Links` | 11 | Links, 5-Largeness, and Separation Conditions on Abstract Cube Complexes |
| `SimplyConnected` | 1 | Topological-to-Combinatorial Simple Connectivity for Abstract Cube Complexes |
| `SquareBridge` | 10 | Square-Complex Bridge for Abstract Cube Complexes |
| `Thickening` | 30 | Alpha-Thickenings, Minimal Cubes, and Pushout Gluing |
| `ThickeningFiveLarge` | 11 | Flag-No-Square Thickenings of 5-Large Abstract Cube Complexes |
| `ThickeningFlag` | 11 | Flag-No-Square Thickenings of CAT(0) Locally 5-Large Cube Complexes |
| `ThickeningHomotopy` | 4 | Homotopy Equivalence `∣Th_α(X)∣ ≃ₕ ∣X.barycentricSubdivision∣` |
| `ThickeningLink` | 2 | Outer Link Homotopy Equivalence in Alpha-Thickenings |
| `ThickeningLinkCore` | 13 | Join Decomposition and Outer Cube Complex in Alpha-Thickenings |
| `UniversalCover` | 18 | Combinatorial Universal Cover of an Abstract Cube Complex |

### Abstract Combinatorial Cube Complexes

`PaperLib.Combinatorics.AbstractCubeComplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/Basic.lean) · 31 public theorems · 9 definitions · 515 lines

Flags: 1 formalization caveat

This module defines abstract combinatorial cube complexes (`AbstractCubeComplex V`) over an arbitrary vertex type `V`, following Bridson–Haefliger and Osborne–Rouse–Wise / Jankiewicz–Norin– Wise / Osajda: cubes are finite vertex sets closed under nonempty intersections and locally modeled by subcubes of Boolean hypercubes `{0, 1}^d`.

**Main declarations**

- **Core structure & skeleta**: `AbstractCubeComplex`, `AbstractCubeComplex.cubeDim`, `AbstractCubeComplex.card_eq_two_pow_cubeDim`, `AbstractCubeComplex.exists_coordEquiv`, `AbstractCubeComplex.oneSkeleton`, `AbstractCubeComplex.restrict`, `AbstractCubeComplex.cubicalAdj`, `AbstractCubeComplex.cubicalAdjGraph`, `AbstractCubeComplex.cubicalDist`, `AbstractCubeComplex.cubicalBall`, `AbstractCubeComplex.barycentricSubdivision`.
- **Hypercube coordinate helpers**: `AbstractCubeComplex.subcube_mem_of_subset`, `AbstractCubeComplex.cubeDim_subcube_eq_count_none`, `AbstractCubeComplex.adj_in_cube_iff`, `AbstractCubeComplex.cube_subset_of_adj_mem`, `AbstractCubeComplex.subcube_square_mem`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.Basic (Abstract Combinatorial Cube Complexes). (15 declarations; Haglund & Wise 2007; Chatterji & Niblo 2004; Niblo & Reeves 1997)
- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.Basic (Abstract Combinatorial Cube Complexes). (15 declarations; Haglund & Wise 2007; Chatterji & Niblo 2004; Niblo & Reeves 1997)
- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.Basic (Abstract Combinatorial Cube Complexes). (1 declaration; Haglund & Wise 2007; Chatterji & Niblo 2004; Niblo & Reeves 1997)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*; [Chatterji & Niblo 2004](https://doi.org/10.2140/agt.2004.4.297), *Cubulating spaces with walls*; [Niblo & Reeves 1997](https://doi.org/10.2140/gt.1997.1.1), *Groups acting on CAT(0) cube complexes*


### Geodesic Convexity, Median Helly Property, and Flagness of Osajda Thickenings

`PaperLib.Combinatorics.AbstractCubeComplex.CubeConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/CubeConvexity.lean) · 12 public theorems · 2 definitions · 752 lines

This module develops geodesic convexity and the finite Helly property on median graphs, proves that every cube of an abstract cube complex `X` is geodesically convex whenever `X.toSquareComplex` is simply connected and satisfies `ThreeSquareCyclesSpanCube`, and deduces that `X.osajdaThickening` is a flag complex under `X.toSquareComplex.IsSimplyConnected` (or `X.toSquareComplex.IsCATZero`) and flagness of every vertex link `X.vertexLink v`.

**Main declarations**

- **Convexity and Helly** (`PaperLib.SimpleGraph`): `PaperLib.SimpleGraph.IsGeodesicallyConvex`, `PaperLib.SimpleGraph.isGeodesicallyConvex_def`, `PaperLib.SimpleGraph.isGeodesicallyConvex_iff`, `PaperLib.SimpleGraph.isGeodesicallyConvex_empty`, `PaperLib.SimpleGraph.isGeodesicallyConvex_singleton`, `PaperLib.SimpleGraph.isGeodesicallyConvex_univ`, `PaperLib.SimpleGraph.IsGeodesicallyConvex.inter`, `PaperLib.SimpleGraph.IsGeodesicallyConvex.median_mem`, `PaperLib.SimpleGraph.IsMedianGraph.helly_three`, `PaperLib.SimpleGraph.IsMedianGraph.helly_convex`.
- **Cube convexity and flagness** (`PaperLib.AbstractCubeComplex`): `PaperLib.AbstractCubeComplex.isGeodesicallyConvex_cube`, `PaperLib.AbstractCubeComplex.osajdaThickening_isFlag_of_isSimplyConnected`, `PaperLib.AbstractCubeComplex.osajdaThickening_isFlag_of_isCATZero`.

**Literature-linked results**

- *theorem, close match* — Proves geodesic convexity closure properties, the median Helly theorem, cube convexity, and flagness of Osajda thickenings in PaperLib.Combinatorics.AbstractCubeComplex.CubeConvexity. (12 declarations; Osajda 2014; Mulder & Schrijver 1979; Haglund & Wise 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Mulder & Schrijver 1979](https://doi.org/10.1016/0012-365x(79)90151-1), *Median graphs and Helly hypergraphs*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Hyperplane Crossing Characterization of Cubical Adjacency

`PaperLib.Combinatorics.AbstractCubeComplex.CubeHyperplanes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/CubeHyperplanes.lean) · 9 public theorems · 4 definitions · 1,198 lines

This module develops crossing hyperplanes (`HyperplaneCrosses`) and hyperplane carriers (`hyperplaneCarrier`) on the combinatorial square complex `X.toSquareComplex` of an abstract cube complex `X`, proves geodesic convexity of hyperplane carriers, and establishes the hyperplane-crossing characterization of cubical adjacency (`AbstractCubeComplex.cubicalAdj_iff_forall_hyperplaneCrosses`).

**Main declarations**

- `AbstractCubeComplex.HyperplaneCrosses`, `AbstractCubeComplex.hyperplaneCrosses_def`, `AbstractCubeComplex.hyperplaneCrosses_iff`.
- `AbstractCubeComplex.hyperplaneDiff_congr_basepoint`, `AbstractCubeComplex.adj_hyperplaneDiff_eq_singleton`, `AbstractCubeComplex.adj_of_update_hyperplaneEmbed`, `AbstractCubeComplex.hyperplaneEmbed_median_apply`, `AbstractCubeComplex.hyperplaneCrosses_of_cubicalAdj`, `AbstractCubeComplex.hyperplaneCrosses_of_fourQuadrants`.
- `AbstractCubeComplex.cubicalAdj_iff_forall_hyperplaneCrosses`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.CubeHyperplanes (Hyperplane Crossing Characterization of Cubical Adjacency). (9 declarations; Haglund & Wise 2007; Chatterji & Niblo 2004; Niblo & Reeves 1997)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*; [Chatterji & Niblo 2004](https://doi.org/10.2140/agt.2004.4.297), *Cubulating spaces with walls*; [Niblo & Reeves 1997](https://doi.org/10.2140/gt.1997.1.1), *Groups acting on CAT(0) cube complexes*


### Cycle Cube Complexes and Circle Topology

`PaperLib.Combinatorics.AbstractCubeComplex.CycleComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/CycleComplex.lean) · 11 public theorems · 5 definitions · 887 lines

This module defines the $1$-dimensional cycle cube complexes `cycleCubeComplex k` on `ZMod k` and establishes their local `5`-largeness, separation properties (`NoIsolatedCorners`, `NoDisconnectingCubes`), homeomorphism of their geometric realization to `AddCircle (k : ℝ)` and `TopCat.sphere.{0} 1`, and singular cohomology (`H¹ ≠ 0`, `Hⁱ = 0` for `i ≥ 2`).

**Main declarations**

- `AbstractCubeComplex.cycleCubeComplex`: the $1$-dimensional cycle cube complex $C_k$ on `ZMod k`.
- `AbstractCubeComplex.cycleCubeComplex.isLocallyFiveLarge`: $C_k$ is locally `5`-large for all `k`.
- `AbstractCubeComplex.cycleCubeComplex.noIsolatedCorners`: $C_k$ has no isolated corners (`k ≥ 3`).
- `AbstractCubeComplex.cycleCubeComplex.noDisconnectingCubes`: $C_k$ has no disconnecting cubes (`k ≥ 3`).
- `AbstractCubeComplex.cycleCubeComplex_realization_homeo_addCircle`, `AbstractCubeComplex.cycleCubeComplex_realization_homeo_sphere_one`: $|C_k| \simeq_t S^1$.
- `AbstractCubeComplex.cycleCubeComplex.nontrivial_singularCohomology_one_rat`, `AbstractCubeComplex.cycleCubeComplex.subsingleton_singularCohomology_of_ge_two_int`: cohomology of $|C_k|$.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.CycleComplex (Cycle Cube Complexes and Circle Topology). (11 declarations; Gromov 1987; Wise 2004; Haglund & Wise 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Wise 2004](https://doi.org/10.1007/s00039-004-0454-y), *Cubulating small cancellation groups*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Five-Largeness and Sharpness for Cycle Cube Complexes

`PaperLib.Combinatorics.AbstractCubeComplex.CycleFiveLarge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/CycleFiveLarge.lean) · 3 public theorems · 10 definitions · 855 lines

This module completes the analysis of the cycle cube complexes `cycleCubeComplex k` by proving that `cycleCubeComplex k` is `5`-large (`IsFiveLarge`) for all `k ≥ 6`, while `cycleCubeComplex 4` and `cycleCubeComplex 5` are not `5`-large (`not_isFiveLarge_four`, `not_isFiveLarge_five`), establishing sharpness of the threshold `k ≥ 6`.

**Main declarations**

- `AbstractCubeComplex.cycleCubeComplex.isFiveLarge`: for `k ≥ 6`, `cycleCubeComplex k` is `5`-large (each cubical $2$-ball is homeomorphic to `Set.Icc (-2 : ℝ) 2`, hence contractible).
- `AbstractCubeComplex.cycleCubeComplex.not_isFiveLarge_four`: `cycleCubeComplex 4` is not `5`-large.
- `AbstractCubeComplex.cycleCubeComplex.not_isFiveLarge_five`: `cycleCubeComplex 5` is not `5`-large.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.CycleFiveLarge (Five-Largeness and Sharpness for Cycle Cube Complexes). (3 declarations; Gromov 1987; Wise 2004; Haglund & Wise 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Wise 2004](https://doi.org/10.1007/s00039-004-0454-y), *Cubulating small cancellation groups*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Links, 5-Largeness, and Separation Conditions on Abstract Cube Complexes

`PaperLib.Combinatorics.AbstractCubeComplex.Links` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/Links.lean) · 11 public theorems · 9 definitions · 367 lines

This module develops vertex links, combinatorial cube links, the canonical simplicial isomorphism between a cube link and an iterated vertex link, local and global `5`-largeness, and separation conditions (`NoIsolatedCorners`, `NoDisconnectingCubes`).

**Main declarations**

- **Links**: `PreAbstractSimplicialComplex.linkActive`, `AbstractCubeComplex.vertexLink`, `AbstractCubeComplex.cubeLink`, `AbstractCubeComplex.cubeVertexLinkSimplex`, `AbstractCubeComplex.cubeLinkIsoVertexLink`.
- **Curvature & separation predicates**: `AbstractCubeComplex.IsLocallyFiveLarge`, `AbstractCubeComplex.IsFiveLarge`, `AbstractCubeComplex.NoIsolatedCorners`, `AbstractCubeComplex.NoDisconnectingCubes`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.Links (Links, 5-Largeness, and Separation Conditions on Abstract Cube Complexes). (11 declarations; Gromov 1987; Wise 2004; Haglund & Wise 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Wise 2004](https://doi.org/10.1007/s00039-004-0454-y), *Cubulating small cancellation groups*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Topological-to-Combinatorial Simple Connectivity for Abstract Cube Complexes

`PaperLib.Combinatorics.AbstractCubeComplex.SimplyConnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/SimplyConnected.lean) · 1 public theorems · 5 definitions · 843 lines

This module proves that topological simple connectivity of the geometric realization `|X.barycentricSubdivision|` descends to combinatorial simple connectivity of the square complex `X.toSquareComplex`, via a Lebesgue-number grid subdivision and cube-path telescoping argument.

**Main declarations**

- `AbstractCubeComplex.simplyConnectedSpace_realization_imp_toSquareComplex_isSimplyConnected`: if `|X.barycentricSubdivision|` is simply connected, then `X.toSquareComplex` is combinatorially simply connected.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.SimplyConnected (Topological-to-Combinatorial Simple Connectivity for Abstract Cube Complexes). (1 declaration; Osajda 2014; Niblo & Reeves 1997; Haglund & Wise 2007)

**Sources**: [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Niblo & Reeves 1997](https://doi.org/10.2140/gt.1997.1.1), *Groups acting on CAT(0) cube complexes*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Square-Complex Bridge for Abstract Cube Complexes

`PaperLib.Combinatorics.AbstractCubeComplex.SquareBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/SquareBridge.lean) · 10 public theorems · 1 definitions · 368 lines

This module constructs the canonical combinatorial square complex `X.toSquareComplex` associated to an abstract cube complex `X`, and proves that it satisfies Gromov's local combinatorial `CAT(0)` link axioms whenever `X` is locally `5`-large.

**Main declarations**

- `AbstractCubeComplex.toSquareComplex`: the combinatorial square complex on `X.oneSkeleton` whose $2$-cells are the $4$-cycles bounding $2$-cubes of `X`.
- `AbstractCubeComplex.isEmbeddedSquares_toSquareComplex`: every square has $4$ distinct corners.
- `AbstractCubeComplex.noSharedConsecutiveEdges_toSquareComplex`: no two distinct squares share two consecutive oriented edges.
- `AbstractCubeComplex.threeSquareCyclesSpanCube_toSquareComplex_of_vertexLink_isFlag`: flag vertex links imply the `3`-cube link condition (`ThreeSquareCyclesSpanCube`).
- `AbstractCubeComplex.IsLocallyFiveLarge.threeSquareCyclesSpanCube_toSquareComplex`: local `5`-largeness implies the `3`-cube link condition (`ThreeSquareCyclesSpanCube`).

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.SquareBridge (Square-Complex Bridge for Abstract Cube Complexes). (10 declarations; Gromov 1987; Wise 2004; Haglund & Wise 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*; [Wise 2004](https://doi.org/10.1007/s00039-004-0454-y), *Cubulating small cancellation groups*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Alpha-Thickenings, Minimal Cubes, and Pushout Gluing

`PaperLib.Combinatorics.AbstractCubeComplex.Thickening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/Thickening.lean) · 30 public theorems · 11 definitions · 591 lines

Flags: 2 formalization caveats

This module defines the `α`-thickening `X.thickening α` (`Th_α(X)`) and Osajda thickening `X.osajdaThickening` (`Th_1(X)`) of an abstract cube complex `X`, proves the unique minimal cube lemma (`minCubeOfThickening`), and establishes pushout-gluing and contractibility helpers for geometric realizations of `PreAbstractSimplicialComplex` unions.

**Main declarations**

- **Thickenings**: `AbstractCubeComplex.thickening`, `AbstractCubeComplex.osajdaThickening`, `AbstractCubeComplex.mem_thickening_iff`, `AbstractCubeComplex.mem_osajdaThickening_iff`, `AbstractCubeComplex.oneSkeleton_thickening_adj_iff`, `AbstractCubeComplex.oneSkeleton_osajdaThickening_adj_iff`, `AbstractCubeComplex.thickeningComap`, `AbstractCubeComplex.thickeningProj`, `AbstractCubeComplex.thickeningSection`.
- **Minimal cube**: `AbstractCubeComplex.minCube`, `AbstractCubeComplex.minCube_subset_iff`, `AbstractCubeComplex.minCubeOfThickening`, `AbstractCubeComplex.minCubeOfThickening_subset_iff`, `AbstractCubeComplex.minCubeOfThickening_unique`, `AbstractCubeComplex.minCubeOfThickening_mono`.
- **Pushout gluing & realization helpers**: `PreAbstractSimplicialComplex.Realization.homotopyEquiv_of_sup_inf`, `PreAbstractSimplicialComplex.Realization.homotopyEquivOfIsEmpty`, `PreAbstractSimplicialComplex.Realization.homotopyEquivOfContractible`, `PreAbstractSimplicialComplex.Realization.contractibleSpace_of_isCone`, `PreAbstractSimplicialComplex.Realization.cast`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.Thickening (Alpha-Thickenings, Minimal Cubes, and Pushout Gluing). (15 declarations; Osajda 2014; Mulder & Schrijver 1979; Haglund & Wise 2007)
- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.Thickening (Alpha-Thickenings, Minimal Cubes, and Pushout Gluing). (15 declarations; Osajda 2014; Mulder & Schrijver 1979; Haglund & Wise 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Mulder & Schrijver 1979](https://doi.org/10.1016/0012-365x(79)90151-1), *Median graphs and Helly hypergraphs*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Flag-No-Square Thickenings of 5-Large Abstract Cube Complexes

`PaperLib.Combinatorics.AbstractCubeComplex.ThickeningFiveLarge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/ThickeningFiveLarge.lean) · 11 public theorems · 6 definitions · 626 lines

This module proves flagness and the chordal `4`-cycle property (`IsFlagNoSquare`) for both the Osajda thickening `X.osajdaThickening` and arbitrary `α`-thickenings `X.thickening α` of any `5`-large abstract cube complex (`X.IsFiveLarge`), without assuming global simple connectivity or `CAT(0)` of `X`.

**Main declarations**

- **Osajda thickening (`IsFiveLarge`)**: `AbstractCubeComplex.osajdaThickening_isFlag_of_isFiveLarge`, `AbstractCubeComplex.osajdaThickening_hasChordalFourCycles_of_isFiveLarge`, `AbstractCubeComplex.osajdaThickening_isFlagNoSquare_of_isFiveLarge`.
- **`α`-thickening**: `AbstractCubeComplex.isFlag_thickening_of_isFiveLarge`, `AbstractCubeComplex.hasChordalFourCycles_thickening_of_isFiveLarge`, `AbstractCubeComplex.isFlagNoSquare_thickening_of_isFiveLarge`.
- **Witnesses & sharpness**: `AbstractCubeComplex.osajdaThickening_isFlagNoSquare_cycleCubeComplex`, `AbstractCubeComplex.osajdaThickening_isFlagNoSquare_cycleCubeComplex_six`, `AbstractCubeComplex.isFlagNoSquare_thickening_cycleCubeComplex`, `AbstractCubeComplex.cycleCubeComplex_four_locallyFiveLarge_not_isFlagNoSquare`, `AbstractCubeComplex.cycleCubeComplex_five_locallyFiveLarge_not_isFiveLarge`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.ThickeningFiveLarge (Flag-No-Square Thickenings of 5-Large Abstract Cube Complexes). (11 declarations; Osajda 2014; Mulder & Schrijver 1979; Haglund & Wise 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Mulder & Schrijver 1979](https://doi.org/10.1016/0012-365x(79)90151-1), *Median graphs and Helly hypergraphs*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Flag-No-Square Thickenings of CAT(0) Locally 5-Large Cube Complexes

`PaperLib.Combinatorics.AbstractCubeComplex.ThickeningFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/ThickeningFlag.lean) · 11 public theorems · 3 definitions · 1,102 lines

This module establishes the flag-no-square property (`IsFlagNoSquare`) for Osajda thickenings `X.osajdaThickening` and `α`-thickenings `X.thickening α` under `X.toSquareComplex.IsCATZero` (or `IsSimplyConnected`) and `X.IsLocallyFiveLarge`, together with bounded hypercube complexes and sharpness / `[Nontrivial]` witnesses.

**Main declarations**

- **Osajda thickening chordal `4`-cycles & flag-no-square**: `AbstractCubeComplex.osajdaThickening_hasChordalFourCycles_of_isSimplyConnected`, `AbstractCubeComplex.osajdaThickening_hasChordalFourCycles_of_isCATZero`, `AbstractCubeComplex.osajdaThickening_isFlagNoSquare_of_isSimplyConnected`, `AbstractCubeComplex.osajdaThickening_isFlagNoSquare_of_isCATZero`.
- **`α`-thickening inheritance**: `AbstractCubeComplex.isFlag_thickening_of_osajda`, `AbstractCubeComplex.hasChordalFourCycles_thickening_of_osajda`, `AbstractCubeComplex.isFlagNoSquare_thickening_of_osajda`.
- **Witnesses**: `AbstractCubeComplex.boundedHypercubeComplex`, `AbstractCubeComplex.mem_boundedHypercubeComplex_iff`, `AbstractCubeComplex.isCATZero_boundedHypercubeComplex`, `AbstractCubeComplex.hypercubeCubeComplex`, `AbstractCubeComplex.osajdaThickening_isFlagNoSquare_hypercubeCubeComplex`, `AbstractCubeComplex.skeletonTwoCubeFour`, `AbstractCubeComplex.skeletonTwoCubeFour_isCATZero_not_isFlagNoSquare`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.ThickeningFlag (Flag-No-Square Thickenings of CAT(0) Locally 5-Large Cube Complexes). (11 declarations; Osajda 2014; Mulder & Schrijver 1979; Haglund & Wise 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Mulder & Schrijver 1979](https://doi.org/10.1016/0012-365x(79)90151-1), *Median graphs and Helly hypergraphs*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Homotopy Equivalence `|Th_α(X)| ≃ₕ |X.barycentricSubdivision|`

`PaperLib.Combinatorics.AbstractCubeComplex.ThickeningHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/ThickeningHomotopy.lean) · 4 public theorems · 9 definitions · 585 lines

Flags: 1 formalization caveat

This module proves that the geometric realization of the `α`-thickening `X.thickening α` is homotopy equivalent to `|X.barycentricSubdivision|` whenever `α : Y → V` is surjective on a finite vertex type `V`, and deduces invariance of integral singular cohomological dimension.

**Main declarations**

- `AbstractCubeComplex.isStrongHomotopyEquiv_thickeningProj`, `AbstractCubeComplex.thickeningRealizationHomotopyEquivOsajda`, `AbstractCubeComplex.thickeningRealizationHomotopyEquivOsajda_toFun_val`.
- `AbstractCubeComplex.cubeBarycenter`, `AbstractCubeComplex.barycentricToOsajdaMap`, `AbstractCubeComplex.barycentricToOsajdaMap_val`.
- `AbstractCubeComplex.osajdaThickeningRealizationHomotopyEquiv`, `AbstractCubeComplex.thickeningRealizationHomotopyEquiv`, `AbstractCubeComplex.hasCohomDimLE_thickening_iff`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.ThickeningHomotopy (Homotopy Equivalence alpha-thickening realization homotopy equivalent to barycentric subdivision realization). (4 declarations; Osajda 2014; Niblo & Reeves 1997; Haglund & Wise 2007)

**Sources**: [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Niblo & Reeves 1997](https://doi.org/10.2140/gt.1997.1.1), *Groups acting on CAT(0) cube complexes*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Outer Link Homotopy Equivalence in Alpha-Thickenings

`PaperLib.Combinatorics.AbstractCubeComplex.ThickeningLink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/ThickeningLink.lean) · 2 public theorems · 12 definitions · 889 lines

This module completes `\label{thm:acc-three-props}` on top of `ThickeningLinkCore`, proving `|ZHat.barycentricSubdivision| ≃ₕ |X.cubeLink □_σ|` and composing the stages to obtain `thickeningLinkOuterRealizationHomotopyEquivCubeLink` (`|lk''(σ, Th_α(X))| ≃ₕ |X.cubeLink □_σ|`) together with the cohomological-dimension corollaries for outer and active links.

**Main declarations**

- `AbstractCubeComplex.thickeningLinkOuterRealizationHomotopyEquivCubeLink`, `AbstractCubeComplex.hasCohomDimLE_thickeningLinkOuter_iff`, `AbstractCubeComplex.linkActiveThickeningRealizationHomotopyEquivCubeLink`, `AbstractCubeComplex.hasCohomDimLE_linkActive_thickening_of_isEmpty`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.ThickeningLink (Outer Link Homotopy Equivalence in Alpha-Thickenings). (2 declarations; Osajda 2014; Niblo & Reeves 1997; Haglund & Wise 2007)

**Sources**: [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Niblo & Reeves 1997](https://doi.org/10.2140/gt.1997.1.1), *Groups acting on CAT(0) cube complexes*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Join Decomposition and Outer Cube Complex in Alpha-Thickenings

`PaperLib.Combinatorics.AbstractCubeComplex.ThickeningLinkCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/ThickeningLinkCore.lean) · 13 public theorems · 12 definitions · 906 lines

This module provides the join decomposition and outer-cube-complex infrastructure for active links in `α`-thickenings (`\label{thm:acc-three-props}`):

1. the inner and outer link subcomplexes `X.thickeningLinkInner α hσ` (`lk'(σ, Th_α(X))`) and `X.thickeningLinkOuter α hσ` (`lk''(σ, Th_α(X))`), together with the simplicial join decomposition `linkActiveThickeningEquivJoin` and contractibility of nonempty inner links;
2. the outer cube complex `X.outerCubeComplex hcσ` (`\hat{Z}`), the opposite-vertex subcube extension lemma `exists_opposite_and_extend_subcube`, and the outer-link homotopy equivalence `outerRealizationHomotopyEquivZHatThickening`.

**Main declarations**

- `AbstractCubeComplex.thickeningLinkInner`, `AbstractCubeComplex.thickeningLinkOuter`, `AbstractCubeComplex.mem_thickeningLinkInner_iff`, `AbstractCubeComplex.mem_thickeningLinkOuter_iff`, `AbstractCubeComplex.mem_thickeningLinkOuter_iff_exists_cube`.
- `AbstractCubeComplex.linkActiveThickeningEquivJoin`, `AbstractCubeComplex.linkActiveThickeningRealizationHomeomorphJoin`.
- `AbstractCubeComplex.isCone_thickeningLinkInner`, `AbstractCubeComplex.contractibleSpace_thickeningLinkInner`, `AbstractCubeComplex.isCone_linkActive_thickening`, `AbstractCubeComplex.contractibleSpace_linkActive_thickening`.
- `AbstractCubeComplex.outerCubeComplex`, `AbstractCubeComplex.outerProj`, `AbstractCubeComplex.outerProj_surjective`, `AbstractCubeComplex.exists_opposite_and_extend_subcube`, `AbstractCubeComplex.outerRealizationHomotopyEquivZHatThickening`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.ThickeningLinkCore (Join Decomposition and Outer Cube Complex in Alpha-Thickenings). (13 declarations; Osajda 2014; Niblo & Reeves 1997; Haglund & Wise 2007)

**Sources**: [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Niblo & Reeves 1997](https://doi.org/10.2140/gt.1997.1.1), *Groups acting on CAT(0) cube complexes*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


### Combinatorial Universal Cover of an Abstract Cube Complex

`PaperLib.Combinatorics.AbstractCubeComplex.UniversalCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/AbstractCubeComplex/UniversalCover.lean) · 18 public theorems · 11 definitions · 1,289 lines

This module constructs the combinatorial universal cover `universalCover X v₀` of an abstract cube complex `X` based at a vertex `v₀ : V`, using equivalence classes of edge paths in `X.toSquareComplex` up to combinatorial homotopy (`SquareComplex.Homotopic`).

**Main declarations**

- **Universal cover vertices & paths**: `AbstractCubeComplex.UniversalCoverVertex`, `AbstractCubeComplex.UniversalCoverVertex.base`, `AbstractCubeComplex.UniversalCoverVertex.proj`, `AbstractCubeComplex.UniversalCoverVertex.liftEndpoint`.
- **Universal cover cube complex**: `AbstractCubeComplex.universalCover`, `AbstractCubeComplex.mem_universalCover_iff`, `AbstractCubeComplex.oneSkeleton_universalCover_adj_iff`, `AbstractCubeComplex.universalCover_isLocallyFiveLarge`.
- **CAT(0) and median structure**: `AbstractCubeComplex.isSimplyConnected_toSquareComplex_universalCover`, `AbstractCubeComplex.isCATZero_toSquareComplex_universalCover`, `AbstractCubeComplex.isMedianGraph_oneSkeleton_universalCover`, `AbstractCubeComplex.boundsSquare_of_fourCycle_universalCover`.

**Literature-linked results**

- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.UniversalCover (Combinatorial Universal Cover of an Abstract Cube Complex). (15 declarations; Osajda 2014; Niblo & Reeves 1997; Haglund & Wise 2007)
- *theorem, close match* — Proved combinatorial, structural, and topological properties in AbstractCubeComplex.UniversalCover (Combinatorial Universal Cover of an Abstract Cube Complex). (3 declarations; Osajda 2014; Niblo & Reeves 1997; Haglund & Wise 2007)

**Sources**: [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Osajda 2014](https://doi.org/10.1090/s0002-9947-2014-06137-0), *Dismantlability of weakly systolic complexes and applications*; [Niblo & Reeves 1997](https://doi.org/10.2140/gt.1997.1.1), *Groups acting on CAT(0) cube complexes*; [Haglund & Wise 2007](https://doi.org/10.1007/s00039-007-0629-4), *Special Cube Complexes*


