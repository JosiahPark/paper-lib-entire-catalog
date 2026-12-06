# Random Knot

Area `PaperLib.KnotTheory.RandomKnot` of DeepMind's PaperLib: 3 modules, 103 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FaryMilnorTotalCurvature/CroftonBridgeBound` | 80 | Polygonal Crofton Formula, Fenchel Inequality, and Fáry–Milnor Bridge Bound |
| `FaryMilnorTotalCurvature/FiveVertexBridge` | 3 | Five-Vertex One-Bridge Theorem |
| `FaryMilnorTotalCurvature/SixStickTrefoil` | 20 | Polygonal Writhe Symmetry and Six-Stick Simple Trefoil Witness |

### Polygonal Crofton Formula, Fenchel Inequality, and Fáry–Milnor Bridge Bound

`PaperLib.KnotTheory.RandomKnot.FaryMilnorTotalCurvature.CroftonBridgeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomKnot/FaryMilnorTotalCurvature/CroftonBridgeBound.lean) · 80 public theorems · 10 definitions · 849 lines

Flags: 3 formalization caveats

This module develops directed edge vectors, exterior turning angles, total polygonal turning curvature, local height extrema, generic height directions, polygonal bridge and stick numbers, the spherical Crofton integral formula, Fenchel's inequality for closed polygons, and the Fáry–Milnor polygonal bridge bound. All results are proved under standard Lean axioms.

**Main declarations**

- `polyEdgeVec`, `polyTurningAngle`, `polygonalTotalCurvature`: directed edge vectors, exterior turning angles, and total polygonal curvature.
- `polygonalLocalMaxCount`, `polygonalLocalMinCount`, `IsGenericHeightDir`: directional extrema counts and generic height directions.
- `polygonalBridgeCount`, `polygonalBridgeNumber`, `polygonalStickNumber`: polygonal bridge and stick number invariants.
- `polygonalTotalCurvature_croftonIntegral_eq`: Crofton spherical integral formula for total turning curvature.
- `two_pi_le_polygonalTotalCurvature`, `planarEquilateralTriangle_totalCurvature_eq_two_pi`: Fenchel's inequality and sharp planar triangle witness.
- `polygonalBridgeNumber_le_totalCurvature_div2Pi`, `two_mul_polygonalBridgeNumber_add_one_le_stickNumber`: Fáry–Milnor polygonal bridge bound and consequent vertex/stick lower bounds.

**Literature-linked results**

- *theorem, exact match* — Milnor's polygonal Crofton integral formula equating 2π times the spherical average of directional maxima to total polygonal curvature. (3 declarations; Milnor 1950)
- *theorem, exact match* — Fenchel's inequality (total curvature ≥ 2π) for closed spatial polygons and sharp planar triangle witness. (2 declarations; Fenchel 1929)
- *theorem, exact match* — Fáry–Milnor polygonal bridge bound 2π · br(P) ≤ κ(P) &lt; nπ and resulting stick-number lower bound 2 · br(P) + 1 ≤ st(P). (3 declarations; Fáry 1949; Milnor 1950)

**Sources**: [Milnor 1950](https://doi.org/10.2307/1969467), *On the Total Curvature of Knots*; [Fenchel 1929](https://doi.org/10.1007/bf01454836), *Über Krümmung und Windung geschlossener Raumkurven*; [Fáry 1949](https://doi.org/10.24033/bsmf.1405), *Sur la courbure totale d'une courbe gauche faisant un nœud*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Five-Vertex One-Bridge Theorem

`PaperLib.KnotTheory.RandomKnot.FaryMilnorTotalCurvature.FiveVertexBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomKnot/FaryMilnorTotalCurvature/FiveVertexBridge.lean) · 3 public theorems · 3 definitions · 933 lines

This module proves that every simple spatial polygon with at most five vertices admits a generic height direction with at most one local maximum, hence has polygonal bridge number `1`. As a corollary, any knot type with polygonal bridge number at least `2` has polygonal stick number at least `6`. All results are proved under standard Lean axioms.

**Main declarations**

- `polygonalBridgeCount_le_one_of_le_five`: every simple spatial polygon with at most five vertices has bridge count at most `1`.
- `polygonalBridgeNumber_eq_one_of_le_five`: every nonempty simple spatial polygon with at most five vertices has bridge number `1`.
- `six_le_polygonalStickNumber_of_two_le_bridgeNumber`: every simple spatial polygon with bridge number at least `2` has stick number at least `6`.

**Literature-linked results**

- *theorem, exact match* — Every simple spatial polygon with at most 5 vertices has bridge number 1 (hence is unknotted), implying stick number ≥ 6 for every knot with bridge number ≥ 2. (3 declarations; Negami 1991; Randell 1994)

**Sources**: [Negami 1991](https://doi.org/10.1090/s0002-9947-1991-1069741-9), *Ramsey Theorems for Knots, Links and Spatial Graphs*; [Randell 1994](https://doi.org/10.1142/s0218216594000216), *An elementary invariant of knots*; [Milnor 1950](https://doi.org/10.2307/1969467), *On the Total Curvature of Knots*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Polygonal Writhe Symmetry and Six-Stick Simple Trefoil Witness

`PaperLib.KnotTheory.RandomKnot.FaryMilnorTotalCurvature.SixStickTrefoil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/RandomKnot/FaryMilnorTotalCurvature/SixStickTrefoil.lean) · 20 public theorems · 13 definitions · 1,008 lines

This module develops directional and spatial polygonal writhe in `ℝ³`, proves orientation-reversal invariance, reflection antisymmetry, expected-writhe vanishing on reflection-symmetric random polygon ensembles, and agreement with the based oriented Gauss-code writhe on regular projections, and constructs an explicit six-stick simple trefoil polygon witness. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.KnotTheory.RandomKnot.polygonalEdgePairCrossingSign`: oriented crossing sign contributed by edge `i` crossing over edge `j` in viewing direction `u`.
- `PaperLib.KnotTheory.RandomKnot.polygonalDirectionalWrithe`: directional writhe of a spatial polygon viewed from direction `u`.
- `PaperLib.KnotTheory.RandomKnot.polygonalSpatialWrithe`: spatial writhe averaged uniformly over unit viewing directions on `S²`.
- `PaperLib.KnotTheory.RandomKnot.sixStickTrefoil`: explicit six-vertex simple spatial trefoil polygon in `ℝ³`.

**Main results**

- `PaperLib.KnotTheory.RandomKnot.polygonalDirectionalWrithe_neg_dir` and `PaperLib.KnotTheory.RandomKnot.polygonalDirectionalWrithe_reverse`: antipodal and orientation-reversal invariance of directional writhe.
- `PaperLib.KnotTheory.RandomKnot.polygonalDirectionalWrithe_map_linearIsometryEquiv` and `PaperLib.KnotTheory.RandomKnot.polygonalDirectionalWrithe_map_neg`: linear-isometry equivariance and central-reflection antisymmetry of directional writhe.
- `PaperLib.KnotTheory.RandomKnot.polygonalDirectionalWrithe_eq_gaussCode_writhe`: agreement of directional writhe with the Gauss-code writhe on regular projections.
- `PaperLib.KnotTheory.RandomKnot.integrable_polygonalDirectionalWrithe` and `PaperLib.KnotTheory.RandomKnot.expected_polygonalSpatialWrithe_eq_zero_of_symmetric_ensemble`: spherical integrability and vanishing of expected spatial writhe on reflection-symmetric random polygon ensembles.
- `PaperLib.KnotTheory.RandomKnot.sixStickTrefoil_bridgeCount_eq_two` and `PaperLib.KnotTheory.RandomKnot.sixStickTrefoil_minimalStickNumber_bound`: exact bridge count `2`, vertical directional writhe `3`, and minimal stick number `6` whenever bridge number is at least `2`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


