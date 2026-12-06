# JSJ

Area `PaperLib.LowDimTopology.JSJ` of DeepMind's PaperLib: 1 modules, 82 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TorusGraphSplicing` | 82 | JSJ Torus Graph-of-Groups, Slope Gluing, and Mayer-Vietoris Homology |

### JSJ Torus Graph-of-Groups, Slope Gluing, and Mayer-Vietoris Homology

`PaperLib.LowDimTopology.JSJ.TorusGraphSplicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/JSJ/TorusGraphSplicing.lean) · 82 public theorems · 48 definitions · 1,498 lines

Combinatorial and algebraic framework of Jaco-Shalen-Johannson (JSJ) torus decompositions of compact orientable irreducible $3$-manifolds via graphs of groups, boundary-torus slope transport, minimality criteria, and exact Mayer-Vietoris homology, under standard Lean axioms.

**Main declarations**

- **Gluing matrices & slope transport**: `flipGluingMatrix`, `twistGluingMatrix`, `plumbingGluingMatrix`, `torusGluingSlopeTransport`, `torusGluingRationalTransport`, and `torusGluingSL2Z_slopeTransport_intersection`.
- **JSJ graph-of-groups & minimality**: `JSJTorusGraph`, `toGraphOfGroups`, `piOne`, `jsjSegmentAmalgamEquiv`, `jsjLoopHNNEquiv`, `IsFiberMatchingEdge`, and `IsMinimalJSJGraph`.
- **Mayer-Vietoris homology & witnesses**: `jsjAbelianizationEquiv`, `jsjGraphManifold_mayerVietoris_firstBetti`, `jsjTreeSpliced_torsionCard_eq_natAbs_det`, `jsjTreeSpliced_subsingleton_abelianization_of_det_unit`, `KnotExteriorModelGroup`, `minimalHomologySphereSpliceDatum`, `nonMinimalFiberMatchingSpliceDatum`, and `torsionFiveSpliceDatum`.

**Literature-linked results**

- *theorem, close match* — JSJ piece dichotomy (Seifert-fibered vs atoroidal), GL₂(ℤ) slope transport preserving algebraic intersection up to det(A), and minimality characterization forbidding adjacent fiber-matching Seifert pieces. (8 declarations; Jaco & Shalen 1979)
- *theorem, close match* — Bass–Serre fundamental group of a JSJ torus graph of groups, specialization to amalgamated free products on single-edge segments and HNN extensions on single-edge loops, and Britton/normal-form injectivity of vertex groups. (6 declarations; Serre 1980)
- *theorem, close match* — Mayer–Vietoris abelianization exact sequence for torus-spliced 3-manifolds, first-Betti formula, tree-spliced torsion order |det|, and splicing of knot exteriors into integral homology spheres. (7 declarations; Eisenbud & Neumann 1986)

**Sources**: [Jaco & Shalen 1979](https://doi.org/10.1090/memo/0220), *Seifert fibered spaces in 3-manifolds*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Eisenbud & Neumann 1986](https://doi.org/10.1515/9781400881925), *Three-Dimensional Link Theory and Invariants of Plane Curve Singularities. (AM-110)*; [Johannson 1979](https://doi.org/10.1007/bfb0085406), *Homotopy Equivalences of 3-Manifolds with Boundaries*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


