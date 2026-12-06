# Coarse

Area `PaperLib.Topology.Coarse` of DeepMind's PaperLib: 32 modules, 1,986 public theorems, 285 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianGroupDimension` | 24 | Asymptotic Dimension of Abelian Groups (Dranishnikov–Smith Theorem) |
| `AssouadNagataDimension` | 90 | Assouad--Nagata Dimension and Asymptotic Assouad--Nagata Dimension |
| `AssouadNagataProduct` | 29 | Assouad--Nagata Dimension of Metric Trees, Finite Products, and Uniformly Discrete Spaces |
| `AsymptoticDimension` | 66 | Gromov Asymptotic Dimension on Abstract Coarse Spaces |
| `Basic` | 125 | Coarse Spaces, the Complete Lattice of Entourage Ideals, and Canonical Coarse Structures |
| `BorstOrdinal` | 110 | Borst's Ordinal Function for Families of Finite Sets |
| `BoundedGeometry` | 62 | Coarse Delone Nets, Uniform Local Finiteness, and Bounded Geometry |
| `CoarseGroup` | 57 | Coarse Groups and Group Ideals |
| `Coproduct` | 54 | Coproduct Coarse Structures and Product/Coproduct Map Functoriality |
| `EuclideanDimension` | 19 | Exact Coarse and Assouad--Nagata Dimensions of Euclidean Spaces and Integer Lattices |
| `ExtendedMetric` | 35 | Extended-Metric Quasi-Isometries, Discrete Extended Metrics, and Partition Dimension |
| `Extension` | 39 | Metric Extension of Higson Functions, Coarsely Clopen Sets, and Corona Ends |
| `GeodesicMaps` | 23 | Geodesic Coarse Maps, Compact Packing Bounds, and Metric Scaling Permanence |
| `GeometricallySlowlyOscillating` | 99 | Geometrically Slowly Oscillating Functions and the Quasi-Geodesic Compactification |
| `GroupAction` | 29 | Group-Action Coarse Spaces and Protasov's Permutation Representation |
| `HigsonCorona` | 88 | The Higson Compactification, Higson Corona, and Coarse Functoriality |
| `HigsonFunction` | 82 | Controlled Variation at Infinity, Higson Functions, Proper Coarse Spaces, and $C_0^{\mathcal{E}}$ |
| `Hyperballean` | 110 | Coarse Bases, Asymorphisms, the Hyperballean, and Coarse Selectors |
| `Invariance` | 47 | Coarse Invariance of Bounded Geometry and Gromov Asymptotic Dimension |
| `LpEmbedding` | 10 | Coarse Embeddings from $L^p(\Omega, \mu)$ into $\ell^p(\mathbb{N})$ |
| `Maps` | 147 | Coarse Maps, Coarse Closeness, Metric--Bornology Characterizations, and Roe's Equivalence Theorem |
| `MetricCover` | 73 | Metric Covers and the Bell–Dranishnikov Characterization of Asymptotic Dimension |
| `MetricNet` | 60 | Metric Nets, Discrete Nets, Zorn Subset Extraction, and Finite Step Exhaustion |
| `NormedDimension` | 44 | Open-Cover Refinement and Coarse Dimensions of Finite-Dimensional Normed Spaces |
| `Pointed` | 77 | Pointed Coarse Spaces, Small-Proper Maps, Coarse Sequences, and Coarse Metrizability |
| `PowerHyperspace` | 51 | Full Powerset Coarse Hyperspaces and Image Functoriality |
| `QuasiGeodesicBoundary` | 29 | Quasi-Geodesic Boundary: Discrete Subsets, Metrizability, Geodesic Rays, and QI Invariance |
| `QuasiGeodesicProduct` | 38 | Quasi-Geodesic Boundaries of Products and the Euclidean Plane |
| `RoeStructureAlgebra` | 47 | Mapping-Sum Coarse Structures, Roe and Structure $C^*$-Algebras, and Spectral Chopping |
| `SublinearSlowlyOscillating` | 111 | Sublinearly Slowly Oscillating Functions and Sublinear Ray Tracking |
| `TransfiniteDimension` | 105 | Transfinite Asymptotic Dimension and Complementary-Finite Asymptotic Dimension |
| `TreeGradedDimension` | 6 | Brodskiy--Higes Assouad--Nagata Dimension Permanence for Rooted Tree-Glued Spaces |

### Asymptotic Dimension of Abelian Groups (Dranishnikov–Smith Theorem)

`PaperLib.Topology.Coarse.AbelianGroupDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/AbelianGroupDimension.lean) · 24 public theorems · 2 definitions · 758 lines

Flags: 2 formalization caveats

This module proves the Dranishnikov–Smith theorem for arbitrary abelian groups endowed with the finitary group coarse structure: the asymptotic dimension of `(G, E_finitary)` equals the torsion-free rank `r₀(G) ∈ WithTop ℕ`.

**Main declarations**

- `CoarseSpace.torsionFreeRank` and `CoarseSpace.commGroupTorsionFreeRank`: torsion-free rank in `WithTop ℕ`, characterized via `ℤ`-linearly independent finite tuples and `Module.rank ℤ G`.
- `CoarseSpace.ofAddGroupIdealLeft_finitary_eq_ofPseudoMetricSpace_pi_int` and `CoarseSpace.asymptoticDim_finitary_pi_int`: the finitary coarse structure on `Fin d → ℤ` coincides with its `ℓ∞` metric coarse structure, hence has asymptotic dimension `d`.
- `CoarseSpace.isCoarseEmbedding_finitary_of_injective` and `CoarseSpace.isCoarseEquiv_finitary_of_surjective_of_finite_ker`: injective homomorphisms are coarse embeddings and surjective homomorphisms with finite kernel are coarse equivalences for the finitary coarse structure.
- `CoarseSpace.hasAsymptoticDimLE_finitary_of_forall_fg`: coset-lifting reduction from finitely generated subgroups to arbitrary groups.
- `CoarseSpace.asymptoticDim_finitary_addCommGroup` and `CoarseSpace.asymptoticDim_finitary_commGroup`: the Dranishnikov–Smith theorem `asdim(G, E_finitary) = r₀(G)`.
- Corollaries for `ℤ` (`asdim = 1`), `ℝ` (`asdim = ⊤`), and their coarse non-equivalence under finitary coarse structures.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for torsion-free rank in WithTop ℕ and equality between asymptotic dimension and torsion-free rank for abelian groups. (22 declarations; Dranishnikov & Smith 2006)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Fuchs 1960](https://openalex.org/W3135668875), *Abelian groups*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*; [Dranishnikov & Smith 2006](https://doi.org/10.4064/fm189-1-2), *Asymptotic dimension of discrete groups*


### Assouad--Nagata Dimension and Asymptotic Assouad--Nagata Dimension

`PaperLib.Topology.Coarse.AssouadNagataDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/AssouadNagataDimension.lean) · 90 public theorems · 5 definitions · 1,027 lines

Flags: 2 formalization caveats

This module develops asymptotically Lipschitz maps (`Metric.IsAsymptoticallyLipschitz`), Assouad--Nagata dimension (`Metric.HasAssouadNagataDimLE`, `Metric.assouadNagataDim`), and asymptotic Assouad--Nagata dimension (`Metric.HasAsymptoticAssouadNagataDimLE`, `Metric.asymptoticAssouadNagataDim`) on pseudometric spaces, valued in `WithTop ℕ`. We prove the bornology bridge, Galois/monotonicity APIs (`asdim X ≤ asdim_AN X ≤ dim_AN X`), the four-way Lang--Schlichenmaier TFAE, the five-way Dranishnikov--Smith TFAE (with large-scale linear forms), two-scale thickening, bi-Lipschitz/quasi-isometry/coarse-density invariance, bounded/finite/ ultrametric vanishing, zero-dimensional product permanence, and `[Nontrivial]` witnesses on `ℝ`, `ℤ`, and `[0, 1]`.

**Main declarations**

- `Metric.IsAsymptoticallyLipschitz`, `Metric.isAsymptoticallyLipschitz_iff_pos`, `Metric.isAsymptoticallyLipschitz_id`, `Metric.IsAsymptoticallyLipschitz.comp`, `LipschitzWith.isAsymptoticallyLipschitz`, `Isometry.isAsymptoticallyLipschitz`, `Metric.IsQuasiIsometricEmbedding.isAsymptoticallyLipschitz`, `Metric.IsAsymptoticallyLipschitz.isBornologous`.
- `Metric.HasAssouadNagataDimLE`, `Metric.assouadNagataDim`, `Metric.HasAsymptoticAssouadNagataDimLE`, `Metric.asymptoticAssouadNagataDim`, `Metric.asymptoticAssouadNagataDim_le_assouadNagataDim`, `Metric.asymptoticDim_le_asymptoticAssouadNagataDim`, `Metric.asymptoticDim_le_assouadNagataDim`.
- `Metric.hasAssouadNagataDimLE_tfae`, `Metric.hasAsymptoticAssouadNagataDimLE_tfae`, `Metric.HasAssouadNagataDimLE.exists_cover_two_scales`, `Metric.HasAsymptoticAssouadNagataDimLE.exists_cover_two_scales`.
- `BiLipschitzWith.assouadNagataDim_le`, `Metric.assouadNagataDim_le_of_bilipschitz`, `Metric.IsQuasiIsometricEmbedding.asymptoticAssouadNagataDim_le`, `Metric.IsQuasiIsometry.asymptoticAssouadNagataDim_eq`, `Metric.IsQuasiIsometric.asymptoticAssouadNagataDim_eq`, `Metric.asymptoticAssouadNagataDim_subtype_eq_of_isCoarselyDense`.
- `Metric.asymptoticAssouadNagataDim_of_boundedSpace`, `Metric.assouadNagataDim_of_finite`, `Metric.assouadNagataDim_of_subsingleton`, `Metric.assouadNagataDim_of_isUltrametricDist`, `Metric.asymptoticAssouadNagataDim_of_isUltrametricDist`.
- `Metric.asymptoticDim_prod_le_of_eq_zero`, `Metric.asymptoticDim_prod_eq_of_eq_zero`, `Metric.asymptoticAssouadNagataDim_prod_le_of_eq_zero`, `Metric.asymptoticAssouadNagataDim_prod_eq_of_eq_zero`, `Metric.assouadNagataDim_prod_le_of_eq_zero`, `Metric.assouadNagataDim_prod_eq_of_eq_zero`.
- `Metric.assouadNagataDim_real`, `Metric.asymptoticAssouadNagataDim_real`, `Metric.asymptoticAssouadNagataDim_int`, `Metric.assouadNagataDim_int`, `Metric.asymptoticAssouadNagataDim_Icc_zero_one`, `Metric.not_hasAssouadNagataDimLE_zero_Icc_zero_one`, `Metric.assouadNagataDim_Icc_zero_one`, `Metric.not_isAsymptoticallyLipschitz_sq_real`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Assouad-Nagata and asymptotic Assouad-Nagata dimension via linear scale-bounded covers, metric colorings, and quasi-isometry invariance. (14 declarations; Brodskiy, Dydak, Levin & Mitra 2008)
- *theorem, close match* — Main theorems and characterizations for Assouad-Nagata and asymptotic Assouad-Nagata dimension via linear scale-bounded covers, metric colorings, and quasi-isometry invariance. (14 declarations; Dranishnikov & Smith 2006)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Lang & Schlichenmaier 2004](https://doi.org/10.48550/arxiv.math/0410048), *Nagata dimension, quasisymmetric embeddings, and Lipschitz extensions*; [Brodskiy, Dydak, Levin & Mitra 2008](https://doi.org/10.1112/jlms/jdn005), *A Hurewicz theorem for the Assouad-Nagata dimension*; [Dranishnikov & Smith 2006](https://doi.org/10.1016/j.topol.2006.10.010), *On asymptotic Assouad–Nagata dimension*


### Assouad--Nagata Dimension of Metric Trees, Finite Products, and Uniformly Discrete Spaces

`PaperLib.Topology.Coarse.AssouadNagataProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/AssouadNagataProduct.lean) · 29 public theorems · 1 definitions · 555 lines

This module proves three structural theorems for Assouad--Nagata dimension (`Metric.assouadNagataDim`) and asymptotic Assouad--Nagata dimension (`Metric.asymptoticAssouadNagataDim`) on pseudometric spaces:

1. **Metric trees have Assouad--Nagata dimension at most $1$**: every metric tree (`Metric.IsRealTree`) admits an explicit $2$-coloring at every scale $s > 0$ with diameter bound $5 s$ obtained by partitioning radial annuli of width $2 s$ into Gromov-product equivalence classes, yielding `dim_AN T ≤ 1` and `asdim_AN T ≤ 1`.
2. **General finite product permanence**: the Cartesian product of metric colorings shows that `HasAssouadNagataDimLE m X` and `HasAssouadNagataDimLE n Y` imply `HasAssouadNagataDimLE ((m + 1) * (n + 1) - 1) (X × Y)`, and analogously for `HasAsymptoticAssouadNagataDimLE` and arbitrary finite $\ell^\infty$ products `∀ i : ι, X i` with bound `(∏ i, (n i + 1)) - 1`. Combining this with the metric-tree bound yields `HasAsymptoticAssouadNagataDimLE (2 ^ m - 1) X` (hence `asdim_AN X < ⊤`) for every space admitting a rank-$m$ metric-tree-product embedding (`Metric.AdmitsTreeProductEmbedding m X`).
3. **Uniformly discrete spaces satisfy `dim_AN = asdim_AN`**: we introduce the space-level uniform discreteness predicate `Metric.IsUniformlyDiscreteSpace` (distinct from the subset-level `Metric.IsUniformlyDiscrete`), prove that uniformly discrete spaces satisfy `HasAssouadNagataDimLE n X ↔ HasAsymptoticAssouadNagataDimLE n X` and `assouadNagataDim X = asymptoticAssouadNagataDim X`, and establish uniform discreteness with separation $\delta = 1$ for group word metric spaces (`Group.wordMetricSpace`) and shortest-walk vertex metric spaces of connected simple graphs (`SimpleGraph.Connected.metricSpace`).

**Main declarations**

- `Metric.IsRealTree.hasAssouadNagataDimLE_one`, `Metric.IsRealTree.assouadNagataDim_le_one`, `Metric.IsRealTree.hasAsymptoticAssouadNagataDimLE_one`, `Metric.IsRealTree.asymptoticAssouadNagataDim_le_one`.
- `Metric.HasMetricColoring.prod`, `Metric.hasMetricColoring_pi`, `Metric.HasAssouadNagataDimLE.prod`, `Metric.HasAsymptoticAssouadNagataDimLE.prod`, `Metric.assouadNagataDim_prod_lt_top`, `Metric.asymptoticAssouadNagataDim_prod_lt_top`, `Metric.hasAssouadNagataDimLE_pi`, `Metric.hasAsymptoticAssouadNagataDimLE_pi`, `Metric.assouadNagataDim_pi_lt_top`, `Metric.asymptoticAssouadNagataDim_pi_lt_top`, `Metric.AdmitsTreeProductEmbedding.hasAsymptoticAssouadNagataDimLE`, `Metric.AdmitsTreeProductEmbedding.asymptoticAssouadNagataDim_lt_top`.
- `Metric.IsUniformlyDiscreteSpace`, `Metric.isUniformlyDiscreteSpace_def`, `Metric.isUniformlyDiscreteSpace_iff`, `Isometry.isUniformlyDiscreteSpace`, `IsometryEquiv.isUniformlyDiscreteSpace_iff`, `Metric.IsUniformlyDiscreteSpace.subtype`, `Metric.IsUniformlyDiscreteSpace.hasAssouadNagataDimLE_iff_hasAsymptoticAssouadNagataDimLE`, `Metric.IsUniformlyDiscreteSpace.assouadNagataDim_eq_asymptoticAssouadNagataDim`, `Group.isUniformlyDiscreteSpace_wordMetricSpace`, `SimpleGraph.Connected.isUniformlyDiscreteSpace_metricSpace`.
- `Metric.assouadNagataDim_starTree_fin_three`, `Metric.asymptoticAssouadNagataDim_prod_real_lt_top`, `Metric.isUniformlyDiscreteSpace_int`, `Metric.not_isUniformlyDiscreteSpace_real`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for finite-product subadditivity and tree bounds for Assouad-Nagata and asymptotic Assouad-Nagata dimension. (14 declarations; Brodskiy, Dydak, Levin & Mitra 2008)
- *theorem, close match* — Main theorems and characterizations for finite-product subadditivity and tree bounds for Assouad-Nagata and asymptotic Assouad-Nagata dimension. (14 declarations; Lang & Schlichenmaier 2004)

**Sources**: [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Dranishnikov & Smith 2006](https://doi.org/10.1016/j.topol.2006.10.010), *On asymptotic Assouad–Nagata dimension*; [Brodskiy, Dydak, Levin & Mitra 2008](https://doi.org/10.1112/jlms/jdn005), *A Hurewicz theorem for the Assouad-Nagata dimension*; [Lang & Schlichenmaier 2004](https://doi.org/10.48550/arxiv.math/0410048), *Nagata dimension, quasisymmetric embeddings, and Lipschitz extensions*


### Gromov Asymptotic Dimension on Abstract Coarse Spaces

`PaperLib.Topology.Coarse.AsymptoticDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/AsymptoticDimension.lean) · 66 public theorems · 9 definitions · 940 lines

Flags: 2 formalization caveats

This module develops Gromov's asymptotic dimension on abstract coarse spaces `CoarseSpace X`: uniformly controlled-bounded families `CoarseSpace.IsUniformlyBoundedFamily`, coarse `E`-multiplicity bounds `CoarseSpace.HasCoarseMultiplicityLE` (via `Set.encard`, with its finite `Set.ncard` equivalence), `E`-disjoint families `CoarseSpace.IsScaleDisjoint`, finite scale colorings `CoarseSpace.HasScaleColoring`, the subset and global dimension predicates `CoarseSpace.HasAsymptoticDimLESet` and `CoarseSpace.HasAsymptoticDimLE`, and the `WithTop ℕ`-valued invariants `CoarseSpace.asymptoticDimSet` and `CoarseSpace.asymptoticDim`.

**Main declarations**

- `CoarseSpace.IsUniformlyBoundedFamily`, `CoarseSpace.HasCoarseMultiplicityLE`, `CoarseSpace.IsScaleDisjoint`, `CoarseSpace.HasScaleColoring`.
- `CoarseSpace.HasAsymptoticDimLESet`, `CoarseSpace.HasAsymptoticDimLE`, `CoarseSpace.asymptoticDimSet`, `CoarseSpace.asymptoticDim`.
- `CoarseSpace.hasAsymptoticDimLESet_of_forall_hasScaleColoring`, `CoarseSpace.asymptoticDim_eq_zero_iff_scaleDisjoint`, `CoarseSpace.asymptoticDim_eq_zero_iff_iUnion_relPow_isControlled`.
- `CoarseSpace.hasAsymptoticDimLESet_iff_subtype`, `CoarseSpace.asymptoticDimSet_eq_asymptoticDim_subtype`, `CoarseSpace.HasAsymptoticDimLESet.union`, `CoarseSpace.asymptoticDimSet_union`.
- `CoarseSpace.asymptoticDim_eq_zero_of_isSmall_univ`, `CoarseSpace.asymptoticDim_bot`, `CoarseSpace.asymptoticDim_ofPseudoMetricSpace_of_isUltrametricDist`, `CoarseSpace.asymptoticDim_ofPseudoMetricSpace_eq_zero_iff_boundedSpace_of_isLengthSpace`.
- `CoarseSpace.hasAsymptoticDimLE_one_real`, `CoarseSpace.asymptoticDim_ofPseudoMetricSpace_real`, `CoarseSpace.hasAsymptoticDimLE_one_int`, `CoarseSpace.asymptoticDim_ofPseudoMetricSpace_int`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for asymptotic dimension on abstract coarse spaces via uniformly bounded covers, coarse multiplicity, and scale-disjoint colorings. (14 declarations; Yu 1998)
- *theorem, close match* — Main theorems and characterizations for asymptotic dimension on abstract coarse spaces via uniformly bounded covers, coarse multiplicity, and scale-disjoint colorings. (14 declarations; Dranishnikov & Smith 2006)

**Sources**: [Gromov 1993](https://openalex.org/W1520357511), *Asymptotic invariants of infinite groups*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*; [Yu 1998](https://doi.org/10.2307/121011), *The Novikov Conjecture for Groups with Finite Asymptotic Dimension*; [Dranishnikov & Smith 2006](https://doi.org/10.4064/fm189-1-2), *Asymptotic dimension of discrete groups*


### Coarse Spaces, the Complete Lattice of Entourage Ideals, and Canonical Coarse Structures

`PaperLib.Topology.Coarse.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/Basic.lean) · 125 public theorems · 20 definitions · 1,042 lines

This module develops the foundational theory of coarse spaces in the sense of Roe: a `CoarseSpace X` equips `X` with an order ideal `entourages : Order.Ideal (SetRel X X)` of controlled relations containing `SetRel.id` and closed under relational inversion `SetRel.inv` and composition `SetRel.comp`. We establish the closure calculus for `CoarseSpace.IsControlled` and relational powers `CoarseSpace.relPow`, coarse connectivity (`CoarseSpace.CoarselyConnectedRel`, `CoarseSpace.componentSetoid`, `CoarseSpace.IsConnected`), coarsely small (`CoarseSpace.IsSmall`) and finitely coarsely bounded (`CoarseSpace.IsBounded`) sets, the induced covering bornology `CoarseSpace.toBornology`, cobounded filter `CoarseSpace.cobounded`, and coarsely dense subsets `CoarseSpace.IsCoarselyDense`. We then construct the complete lattice on `CoarseSpace X`, the minimal connected structure `CoarseSpace.minConnected`, generated structures `CoarseSpace.generateFrom` (`CoarseSpace.giGenerateFrom`), `CoarseSpace.comap` and `CoarseSpace.map` (`CoarseSpace.gc_map_comap`), `Subtype`/`Prod`/`Pi` instances, and canonical extended-metric, metric, and bornological coarse structures with strict separation chains on `ℝ`.

**Main declarations**

- `CoarseSpace`, `CoarseSpace.IsControlled`, `CoarseSpace.relPow`, `CoarseSpace.ofIsControlled`.
- `CoarseSpace.CoarselyConnectedRel`, `CoarseSpace.componentSetoid`, `CoarseSpace.IsConnected`, `CoarseSpace.isConnected_iff_coarselyConnectedRel`, `CoarseSpace.isConnected_iff_subsingleton_quotient`, `CoarseSpace.IsSmall`, `CoarseSpace.IsBounded`, `CoarseSpace.toBornology`, `CoarseSpace.cobounded`, `CoarseSpace.IsCoarselyDense`.
- `CoarseSpace.instCompleteLattice`, `CoarseSpace.minConnected`, `CoarseSpace.generateFrom`, `CoarseSpace.giGenerateFrom`, `CoarseSpace.comap`, `CoarseSpace.map`, `CoarseSpace.gc_map_comap`, `Subtype.instCoarseSpace`, `Prod.instCoarseSpace`, `Pi.instCoarseSpace`.
- `CoarseSpace.ofPseudoEMetricSpace`, `CoarseSpace.ofPseudoMetricSpace`, `CoarseSpace.ofBornology`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for abstract coarse spaces, controlled entourages, coarse connectedness, Galois lattice structure, and pseudometric coarse structures. (14 declarations; Wright 2011)
- *theorem, close match* — Main theorems and characterizations for abstract coarse spaces, controlled entourages, coarse connectedness, Galois lattice structure, and pseudometric coarse structures. (14 declarations; Roe 1993)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Dydak & Hoffland 2008](https://doi.org/10.1016/j.topol.2008.01.002), *An alternative definition of coarse structures*; [Wright 2011](https://doi.org/10.1090/s0002-9939-2011-10805-0), *Simultaneous metrizability of coarse spaces*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*


### Borst's Ordinal Function for Families of Finite Sets

`PaperLib.Topology.Coarse.BorstOrdinal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/BorstOrdinal.lean) · 110 public theorems · 9 definitions · 1,401 lines

This module formalizes Borst's transfinite ordinal rank function $\mathrm{Ord}(M)$ on families `M : Set (Finset L)` of finite subsets of an arbitrary type `L : Type u`, together with its monotonicity, finite-union, map-comparison, subsequence-invariance, and countability properties, as well as concrete witnesses at finite ranks, $\omega$, and $\infty$ (`⊤`).

**Main declarations**

- `Borst.nonemptyFinsets`, `Borst.active`, `Borst.deriv`, `Borst.IsInclusive`: nonempty finset collection $\mathrm{Fin}(L)$, active nonempty part of a family, Borst derivative $M^\sigma$, and downward-closure (inclusiveness) under nonempty subsets.
- `Borst.HasOrdLE`, `Borst.ord`: well-founded inductive bound predicate and `WithTop Ordinal`-valued Borst ordinal rank.
- `Borst.ord_le_coe_iff`, `Borst.ord_lt_coe_iff`, `Borst.ord_eq_zero_iff`, `Borst.ord_eq_top_iff`, `Borst.ord_le_iff_deriv_lt`, `Borst.ord_eq_iSup_add_one`: Galois and inductive supremum characterizations of `Borst.ord`.
- `Borst.ord_le_nat_iff`, `Borst.ord_eq_nat_iff`, `Borst.card_le_ord`: finite-rank equivalence $\mathrm{Ord}(M) \le n \iff \forall \sigma \in M \cap \mathrm{Fin}(L),\; |\sigma| \le n$.
- `Borst.ord_mono`, `Borst.ord_union_le`, `Borst.ord_union`, `Borst.ord_biUnion_finset`, `Borst.ord_iUnion_finite`: monotonicity under inclusion and finite-union identities.
- `Borst.HasOrdLE.of_map`, `Borst.ord_le_of_map`, `Borst.ord_map_lift_le_of_map`, `Borst.ord_le_of_embedding`, `Borst.ord_image_of_injective`, `Borst.ord_map_embedding`: cardinality-preserving map monotonicity and injective-image invariance.
- `Borst.subseq`, `Borst.ord_subseq`, `Borst.ord_image_add`, `Borst.ord_image_two_pow`, `Borst.ord_image_pnat_val`, `Borst.ord_image_succPNat`: specializations to infinite subsets $K \subseteq \mathbb{N}$ via `Nat.nth`, arithmetic shifts/powers on $\mathbb{N}$, and $\mathbb{N}^+$.
- `Borst.ord_lt_omega_one`, `Borst.ord_eq_top_iff_exists_embedding`: Radul's countable-rank theorem ($\mathrm{Ord}(M) < \omega_1$ whenever `Countable L` and `Borst.ord M ≠ ⊤`) and the infinite-chain characterization of $\mathrm{Ord}(M) = \infty$ for inclusive families.
- `Borst.cardLeFamily`, `Borst.ord_cardLeFamily_nat`, `Borst.schreierFamily`, `Borst.ord_schreierFamily`, `Borst.ord_nonemptyFinsets_nat`: concrete rank evaluations at $n \in \mathbb{N}$, $\omega$, and $\top$.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Borst's transfinite derivative and ordinal rank on inclusive families of finite subsets. (14 declarations; Borst 1988)
- *theorem, close match* — Main theorems and characterizations for Borst's transfinite derivative and ordinal rank on inclusive families of finite subsets. (14 declarations; Radul 2010)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; Engelking 1989, *General Topology*; [Borst 1988](https://doi.org/10.4064/fm-130-1-1-25), *Classification of weakly infinite-dimensional spaces. Part I: A transfinite extension of the covering dimension*; [Radul 2010](https://doi.org/10.1016/j.topol.2010.06.011), *On transfinite extension of asymptotic dimension*


### Coarse Delone Nets, Uniform Local Finiteness, and Bounded Geometry

`PaperLib.Topology.Coarse.BoundedGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/BoundedGeometry.lean) · 62 public theorems · 7 definitions · 937 lines

This module develops coarse Delone nets, controlled slice capacity, uniform local finiteness, and bounded geometry on abstract coarse spaces (`CoarseSpace X`) in the sense of Roe, building directly on `SetRel.IsSeparated`, `SetRel.IsCover`, and `Set.encard`.

**Main declarations**

- `CoarseSpace.IsDeloneNet`, `CoarseSpace.HasCapacityLE`, `CoarseSpace.IsUniformlyLocallyFiniteSet`, `CoarseSpace.IsUniformlyLocallyFinite`, `CoarseSpace.HasBoundedGeometry`.
- `CoarseSpace.exists_maximal_isSeparated_superset`, `CoarseSpace.isDeloneNet_of_maximal_isSeparated`, `CoarseSpace.exists_isDeloneNet_superset`, `CoarseSpace.IsControlled.exists_isDeloneNet`.
- `CoarseSpace.instIsUniformlyLocallyFiniteOfFinite`, `CoarseSpace.instIsUniformlyLocallyFiniteBot`, `CoarseSpace.hasBoundedGeometry_of_isBounded_univ`, `CoarseSpace.instHasBoundedGeometryOfBoundedSpace`, `CoarseSpace.IsUniformlyLocallyFiniteSet.of_isSeparated_inv_comp`, `CoarseSpace.IsUniformlyLocallyFiniteSet.isUniformlyLocallyFinite_subtype`, `CoarseSpace.HasBoundedGeometry.exists_isUniformlyLocallyFinite_subtype`, `Subtype.instIsUniformlyLocallyFinite`, `Subtype.instHasBoundedGeometry`, `Prod.instIsUniformlyLocallyFinite`, `Prod.instHasBoundedGeometry`, `Pi.instIsUniformlyLocallyFinite`, `Pi.instHasBoundedGeometry`.
- `CoarseSpace.isUniformlyLocallyFinite_int`, `CoarseSpace.hasBoundedGeometry_int`, `CoarseSpace.hasBoundedGeometry_real`, `CoarseSpace.not_isUniformlyLocallyFinite_real`, `CoarseSpace.hasBoundedGeometry_euclideanSpace`, `CoarseSpace.not_isUniformlyLocallyFinite_euclideanSpace`, `CoarseSpace.not_hasBoundedGeometry_boundedContinuousFunction_nat_real`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Delone nets, uniform local finiteness, capacity bounds, and bounded-geometry coarse spaces. (14 declarations; Block & Weinberger 1992)
- *theorem, close match* — Main theorems and characterizations for Delone nets, uniform local finiteness, capacity bounds, and bounded-geometry coarse spaces. (14 declarations; Roe 1993)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Yu 1998](https://doi.org/10.2307/121011), *The Novikov Conjecture for Groups with Finite Asymptotic Dimension*; [Block & Weinberger 1992](https://doi.org/10.1090/s0894-0347-1992-1145337-x), *Aperiodic Tilings, Positive Scalar Curvature, and Amenability of Spaces*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*


### Coarse Groups and Group Ideals

`PaperLib.Topology.Coarse.CoarseGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/CoarseGroup.lean) · 57 public theorems · 18 definitions · 1,059 lines

This module develops the theory of left and right coarse groups (also called coarse structures compatible with a group operation) and group ideals on top of `CoarseSpace` and `IsAsymorphism`, following Protasov–Protasova, Nicas–Rosenthal, and Dikranjan–Zava, in both multiplicative (`[Group G]`) and additive (`[AddGroup G]`, via `@[to_additive]`) forms.

**Main declarations**

- **Left and right coarse groups**: `CoarseSpace.leftTranslateRel`, `CoarseSpace.rightTranslateRel`, `CoarseSpace.IsLeftGroupCoarse`, `CoarseSpace.IsRightGroupCoarse`, `CoarseSpace.isLeftGroupCoarse_iff_uniformlyBornologous`, `CoarseSpace.isRightGroupCoarse_iff_uniformlyBornologous` (and their additive counterparts `CoarseSpace.IsLeftAddGroupCoarse`, `CoarseSpace.IsRightAddGroupCoarse`, etc.).
- **Group ideals**: `CoarseSpace.GroupIdeal`, `CoarseSpace.GroupIdeal.instSetLike`, `CoarseSpace.GroupIdeal.empty_mem`, `CoarseSpace.GroupIdeal.toSubgroup` (and additive `CoarseSpace.AddGroupIdeal`, `CoarseSpace.AddGroupIdeal.toAddSubgroup`).
- **Entourages and ideal-induced coarse structures**: `CoarseSpace.leftGroupEntourage`, `CoarseSpace.rightGroupEntourage`, `CoarseSpace.ofGroupIdealLeft`, `CoarseSpace.ofGroupIdealRight`, `CoarseSpace.isControlled_ofGroupIdealLeft_iff`, `CoarseSpace.isBase_ofGroupIdealLeft`, `CoarseSpace.isLeftGroupCoarse_ofGroupIdealLeft`, `CoarseSpace.isControlled_ofGroupIdealRight_iff`, `CoarseSpace.isBase_ofGroupIdealRight`, `CoarseSpace.isRightGroupCoarse_ofGroupIdealRight` (and additive counterparts `CoarseSpace.leftAddGroupEntourage`, `CoarseSpace.ofAddGroupIdealLeft`, etc.).
- **Inversion asymorphism**: `CoarseSpace.isAsymorphism_inv_ofGroupIdealLeft_right` (and `CoarseSpace.isAsymorphism_neg_ofAddGroupIdealLeft_right`).
- **Nicas–Rosenthal characterization**: `CoarseSpace.groupIdealOfCoarse`, `CoarseSpace.mem_groupIdealOfCoarse_iff`, `CoarseSpace.mem_groupIdealOfCoarse_iff_isControlled`, `CoarseSpace.eq_ofGroupIdealLeft_groupIdealOfCoarse`, `CoarseSpace.groupIdealOfCoarse_ofGroupIdealLeft`, `CoarseSpace.isLeftGroupCoarse_iff_exists_groupIdeal` (and additive counterparts).
- **Standard group ideals**: `CoarseSpace.GroupIdeal.bot`, `CoarseSpace.GroupIdeal.top`, `CoarseSpace.GroupIdeal.finitary`, `CoarseSpace.GroupIdeal.ofPseudoMetric`, `CoarseSpace.ofGroupIdealLeft_bot`, `CoarseSpace.ofGroupIdealLeft_top`, `CoarseSpace.isControlled_ofGroupIdealLeft_finitary_iff`, `CoarseSpace.ofGroupIdealLeft_ofPseudoMetric_eq` (and additive counterparts).
- **Closure properties**: `CoarseSpace.IsLeftGroupCoarse.prod`, `CoarseSpace.IsLeftGroupCoarse.subgroup`, `CoarseSpace.isLeftGroupCoarse_bot`, `CoarseSpace.isLeftGroupCoarse_top` (and additive counterparts).

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for translation-invariant coarse structures on groups, group ideals, and subgroup/quotient/product permanence. (14 declarations; Dikranjan & Zava 2019)
- *theorem, close match* — Main theorems and characterizations for translation-invariant coarse structures on groups, group ideals, and subgroup/quotient/product permanence. (14 declarations; Nicas & Rosenthal 2012)

**Sources**: [Protasov & Banakh 2003](https://openalex.org/W636417682), *Ball structures and colorings of graphs and groups*; [Cornulier & de la Harpe 2016](https://doi.org/10.4171/166), *Metric Geometry of Locally Compact Groups*; [Nicas & Rosenthal 2012](https://doi.org/10.1016/j.topol.2012.06.009), *Coarse structures on groups*; [Dikranjan & Zava 2019](https://doi.org/10.1016/j.topol.2019.106980), *Categories of coarse groups: Quasi-homomorphisms and functorial coarse structures*


### Coproduct Coarse Structures and Product/Coproduct Map Functoriality

`PaperLib.Topology.Coarse.Coproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/Coproduct.lean) · 54 public theorems · 2 definitions · 727 lines

This module develops the binary coproduct (disjoint union) coarse structure on `X ⊕ Y` (in the sense of Zava) together with functoriality of `Sum.map`, `Equiv.sumCongr`, and `Equiv.prodCongr`, distributivity asymorphisms between binary products and coproducts, and concrete disconnection and integer-translation witnesses.

**Main definitions**

- `CoarseSpace.sumEntourage`: block-diagonal entourage on `X ⊕ Y` induced by relations on `X` and `Y`.
- `CoarseSpace.sum`, `CoarseSpace.instCoarseSpaceSum`: the binary coproduct coarse structure on `X ⊕ Y`.

**Main results**

- `CoarseSpace.mem_sumEntourage_iff`, `CoarseSpace.sumEntourage_mono`, `CoarseSpace.sumEntourage_id`, `CoarseSpace.sumEntourage_empty`, `CoarseSpace.sumEntourage_union`, `CoarseSpace.sumEntourage_inv`, `CoarseSpace.sumEntourage_comp`, `CoarseSpace.preimage_inl_sumEntourage`, `CoarseSpace.preimage_inr_sumEntourage`, `CoarseSpace.eq_sumEntourage_preimage_of_subset`.
- `CoarseSpace.isControlled_sum_iff`, `CoarseSpace.isControlled_sum_iff_subset`, `CoarseSpace.isControlled_sumEntourage`, `CoarseSpace.IsBase.sumEntourage_image2`, `CoarseSpace.sum_eq_map_sup_map`, `CoarseSpace.isBornologous_inl`, `CoarseSpace.isBornologous_inr`, `CoarseSpace.isCoarseEmbedding_inl`, `CoarseSpace.isCoarseEmbedding_inr`, `CoarseSpace.isBornologous_sumElim_iff`, `CoarseSpace.IsBornologous.sumElim`.
- `CoarseSpace.IsBornologous.sumMap`, `CoarseSpace.isBornologous_sumMap_iff`, `CoarseSpace.IsCoarseEmbedding.sumMap`, `CoarseSpace.isCoarseEmbedding_sumMap_iff`, `CoarseSpace.IsAsymorphism.sumCongr`, `CoarseSpace.isAsymorphism_sumCongr_iff`, `CoarseSpace.IsAsymorphic.sum`, `CoarseSpace.IsCoarselyClose.sumMap`, `CoarseSpace.IsCoarseEquiv.sumMap`, `CoarseSpace.IsCoarselyEquivalent.sum`.
- `CoarseSpace.IsCoarselyClose.prodMap`, `CoarseSpace.IsAsymorphism.prodCongr`, `CoarseSpace.IsAsymorphic.prod`, `CoarseSpace.isAsymorphism_prodComm`, `CoarseSpace.isAsymorphism_prodAssoc`, `CoarseSpace.isAsymorphism_sumComm`, `CoarseSpace.isAsymorphism_sumAssoc`, `CoarseSpace.isAsymorphism_prodSumDistrib`, `CoarseSpace.isAsymorphism_sumProdDistrib`.
- `CoarseSpace.not_coarselyConnectedRel_inl_inr`, `CoarseSpace.not_coarselyConnectedRel_inr_inl`, `CoarseSpace.not_isConnected_sum`, `CoarseSpace.isAsymorphism_addRight_int`, `CoarseSpace.isAsymorphism_sumCongr_addRight_int`, `CoarseSpace.isAsymorphism_prodCongr_addRight_int`, `CoarseSpace.not_isConnected_sum_int`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for disjoint-union coproduct coarse structures, categorical universal properties, and product-coproduct distributivity. (14 declarations; Zava 2019)
- *theorem, close match* — Main theorems and characterizations for disjoint-union coproduct coarse structures, categorical universal properties, and product-coproduct distributivity. (14 declarations; Dikranjan, Protasov, Protasova & Zava 2019)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Protasov & Banakh 2003](https://openalex.org/W636417682), *Ball structures and colorings of graphs and groups*; [Zava 2019](https://doi.org/10.1016/j.topol.2019.106899), *Cowellpoweredness and closure operators in categories of coarse spaces*; [Dikranjan, Protasov, Protasova & Zava 2019](https://doi.org/10.4995/agt.2019.11645), *Balleans, hyperballeans and ideals*


### Exact Coarse and Assouad--Nagata Dimensions of Euclidean Spaces and Integer Lattices

`PaperLib.Topology.Coarse.EuclideanDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/EuclideanDimension.lean) · 19 public theorems · 3 definitions · 479 lines

This module establishes the exact evaluations `asdim X = asdim_AN X = dim_AN X = d` for all `d : ℕ` across the standard Euclidean spaces, nonnegative orthants, and integer lattices equipped with either the `ℓ^∞` metric (`Fin d → ℝ`, `Fin d → ℤ`, `{x : Fin d → ℝ | ∀ i, 0 ≤ x i}`, `{z : Fin d → ℤ | ∀ i, 0 ≤ z i}`) or the Euclidean `ℓ^2` metric (`EuclideanSpace ℝ (Fin d)`).

**Main declarations**

- `Metric.hasAssouadNagataDimLE_pi_real`, `Metric.not_hasAsymptoticDimLE_nonnegOrthant`, `Metric.not_hasAsymptoticDimLE_pi_real`.
- `Metric.asymptoticDim_pi_real`, `Metric.asymptoticAssouadNagataDim_pi_real`, `Metric.assouadNagataDim_pi_real`.
- `Metric.biLipschitzWith_withLp_equiv_pi`, `Metric.asymptoticDim_euclideanSpace`, `Metric.asymptoticAssouadNagataDim_euclideanSpace`, `Metric.assouadNagataDim_euclideanSpace`.
- `Metric.asymptoticDim_pi_int`, `Metric.asymptoticAssouadNagataDim_pi_int`, `Metric.assouadNagataDim_pi_int`.
- `Metric.asymptoticDim_nonnegOrthant`, `Metric.asymptoticAssouadNagataDim_nonnegOrthant`, `Metric.assouadNagataDim_nonnegOrthant`.
- `Metric.asymptoticDim_nonnegPiInt`, `Metric.asymptoticAssouadNagataDim_nonnegPiInt`, `Metric.assouadNagataDim_nonnegPiInt`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for exact asymptotic and Assouad-Nagata dimension bounds for Euclidean spaces and integer lattices via brick covers. (9 declarations; Bell & Dranishnikov 2008)
- *theorem, close match* — Main theorems and characterizations for exact asymptotic and Assouad-Nagata dimension bounds for Euclidean spaces and integer lattices via brick covers. (10 declarations; Ostrand 1965)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*; [Ostrand 1965](https://doi.org/10.1090/s0002-9904-1965-11363-5), *Dimension of metric spaces and Hilbert’s problem 13*


### Extended-Metric Quasi-Isometries, Discrete Extended Metrics, and Partition Dimension

`PaperLib.Topology.Coarse.ExtendedMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/ExtendedMetric.lean) · 35 public theorems · 4 definitions · 576 lines

This module extends the coarse asymptotic dimension framework of `PaperLib.Topology.Coarse` to general pseudo-extended metric spaces (`PseudoEMetricSpace X`), allowing infinite distances between distinct coarse connected components. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.EMetric.IsQuasiIsometricEmbedding`: `(a, b)`-quasi-isometric embedding between pseudo-extended metric spaces.
- `PaperLib.EMetric.IsQuasiIsometry`: `(a, b, R)`-quasi-isometry (`IsQuasiIsometricEmbedding` with `R`-coarsely surjective image).
- `PaperLib.EMetric.IsQuasiIsometric`: existence of a quasi-isometry between two pseudo-extended metric spaces.
- `PaperLib.PseudoEMetricSpace.ofENatDist`: canonical `PseudoEMetricSpace` induced by a `WithTop ℕ`-valued extended metric.

**Main results**

- `PaperLib.EMetric.IsQuasiIsometricEmbedding.mono`, `PaperLib.EMetric.IsQuasiIsometricEmbedding.edist_lt_top_iff`, `PaperLib.EMetric.IsQuasiIsometricEmbedding.edist_eq_top_iff`, `PaperLib.EMetric.IsQuasiIsometricEmbedding.comp`, `PaperLib.EMetric.IsQuasiIsometry.mono`, `PaperLib.EMetric.IsQuasiIsometry.comp`.
- `PaperLib.EMetric.IsQuasiIsometricEmbedding.isCoarseEmbedding`, `PaperLib.EMetric.IsQuasiIsometry.isCoarselyDense_range`, `PaperLib.EMetric.IsQuasiIsometry.isCoarseEquiv`.
- `PaperLib.EMetric.IsQuasiIsometry.hasAsymptoticDimLE_iff`, `PaperLib.EMetric.IsQuasiIsometry.asymptoticDim_eq`.
- `PaperLib.EMetric.IsQuasiIsometric.hasAsymptoticDimLE_iff`, `PaperLib.EMetric.IsQuasiIsometric.asymptoticDim_eq`.
- `PaperLib.EMetric.IsQuasiIsometric.refl`, `PaperLib.EMetric.IsQuasiIsometric.symm`, `PaperLib.EMetric.IsQuasiIsometric.trans`.
- `PaperLib.PseudoEMetricSpace.edist_ofENatDist`.
- `PaperLib.CoarseSpace.hasAsymptoticDimLE_of_forall_bounded_partition`, `PaperLib.CoarseSpace.hasAsymptoticDimLESet_iUnion_finset`.
- `PaperLib.EMetric.isQuasiIsometricEmbedding_sumInl_int`, `PaperLib.EMetric.not_isQuasiIsometricEmbedding_nat_unit`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for extended-metric coarse structures, quasi-isometries at finite-distance components, and asymptotic dimension invariance. (35 declarations; Bell & Dranishnikov 2008)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Gromov 1993](https://openalex.org/W1520357511), *Asymptotic invariants of infinite groups*; [Dydak & Hoffland 2008](https://doi.org/10.1016/j.topol.2008.01.002), *An alternative definition of coarse structures*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*


### Metric Extension of Higson Functions, Coarsely Clopen Sets, and Corona Ends

`PaperLib.Topology.Coarse.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/Extension.lean) · 39 public theorems · 11 definitions · 1,398 lines

Flags: 1 formalization caveat

This module develops the Dydak--Weighill metric extension theorem for Higson functions on closed nets, the calculus and Higson smoothing of coarsely clopen sets, Boolean clopen duality on the Higson corona of proper metric spaces, and the canonical identification of the connected components of the Higson corona with `TauCeti.EndComponents X` on proper geodesic metric spaces:

1. **Coarsely clopen subsets (`Metric.IsCoarselyClopen`)**: subsets whose boundaries separate arbitrarily far outside bounded sets, forming a Boolean algebra invariant under bounded perturbations, witnessed positively (`Set.Ici 0`) and negatively (`2ℤ`) on `ℝ`.
2. **Dydak--Weighill metric extension theorem**: via paracompactness of metric subspaces (`paracompactSpace_of_metricSpace`) and `PartitionOfUnity.exists_isSubordinate`, real or complex Higson functions on closed `r`-nets `Y ⊆ X` extend to `X`, preserving `[0, 1]` bounds (real) and supremum norm (complex).
3. **Higson smoothing and corona clopen duality**: coarsely clopen subsets lift to `[0, 1]`-valued Higson functions (`1` vs `0` outside bounded sets); conversely on proper metric spaces every clopen subset of `CoarseSpace.higsonCorona X` arises from `CoarseSpace.higsonCoronaClopen`, with bounded symmetric difference as kernel, separating connected components of the corona.
4. **Geodesic corona components and Freudenthal ends**: on proper geodesic metric spaces `X` (including empty and compact spaces), continuous functions on `FreudenthalEndSpace X` restrict to Higson functions on `X`, inducing a quotient map with connected fibers and a homeomorphism `ConnectedComponents (CoarseSpace.higsonCorona X) ≃ₜ TauCeti.EndComponents X`.

**Main declarations**

- `Metric.IsCoarselyClopen`, `Metric.isCoarselyClopen_Ici_real`, `Metric.not_isCoarselyClopen_even_real`
- `CoarseSpace.exists_isHigsonFunction_restrict_eq_of_isClosed_net_real`, `CoarseSpace.exists_isHigsonFunction_restrict_eq_of_isClosed_net`, `CoarseSpace.exists_isHigsonFunction_restrict_eq_norm_eq_of_isClosed_net`
- `CoarseSpace.exists_higson_one_zero_of_isCoarselyClopen`, `CoarseSpace.higsonCoronaClopen`, `CoarseSpace.surjective_higsonCoronaClopen`, `CoarseSpace.higsonCoronaClopen_eq_iff_isBounded_symmDiff`, `CoarseSpace.connectedComponent_higsonCorona_eq_iff_forall_isCoarselyClopen`
- `CoarseSpace.isCoarselyClopen_componentSet`, `CoarseSpace.connectedComponents_higsonCorona_homeomorph_endComponents`, `CoarseSpace.natCard_connectedComponents_higsonCorona_real`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for metric Higson function extension, coarsely clopen corona clopens, and homeomorphism between Higson corona components and Freudenthal ends. (14 declarations; Dranishnikov, Keesling & Uspenskij 1998)
- *theorem, close match* — Main theorems and characterizations for metric Higson function extension, coarsely clopen corona clopens, and homeomorphism between Higson corona components and Freudenthal ends. (14 declarations; Roe 1993)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Higson & Roe 2000](https://openalex.org/W621245321), *Analytic K-homology*; [Dranishnikov, Keesling & Uspenskij 1998](https://doi.org/10.1016/s0040-9383(97)00048-7), *On the Higson corona of uniformly contractible spaces*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*


### Geodesic Coarse Maps, Compact Packing Bounds, and Metric Scaling Permanence

`PaperLib.Topology.Coarse.GeodesicMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/GeodesicMaps.lean) · 23 public theorems · 1 definitions · 630 lines

This module develops four metric-coarse bridges for geodesic and proper metric spaces:

1. **Monotone control-function characterizations**: exact characterizations of metric bornologous maps (`CoarseSpace.isBornologous_ofPseudoMetricSpace_iff_exists_monotoneOn`) and coarse embeddings (`CoarseSpace.isCoarseEmbedding_ofPseudoMetricSpace_iff_exists_monotoneOn`) via control functions on `[0, ∞)` that are monotone on `Set.Ici 0`, preserve `Set.Ici 0`, and tend to `Filter.atTop`, together with unit-threshold extraction (`CoarseSpace.IsCoarseEmbedding.exists_nat_dist_ge_one`) and a negative antitone witness (`CoarseSpace.not_exists_antitoneOn_tendsto_atTop`).
2. **Geodesic metric spaces and Dranishnikov's theorem**: isometric-interval characterization of geodesic metric spaces (`TauCeti.isGeodesicSpace_iff_exists_isometry_Icc`), positive-offset characterization (`Metric.isAsymptoticallyLipschitz_iff_pos_pos`), Dranishnikov's theorem showing every bornologous map out of a geodesic space is asymptotically Lipschitz (`CoarseSpace.IsBornologous.isAsymptoticallyLipschitz_of_isGeodesicSpace`), positive witnesses on `ℝ` (`Metric.isAsymptoticallyLipschitz_of_isBornologous_real`, `Metric.isAsymptoticallyLipschitz_floor_real`), and a sharpness counterexample on `{2 ^ n | n : ℕ}` showing that geodesic connectedness cannot be dropped.
3. **Compact / proper separated packing bounds and `D`-discrete covers**: uniform finite packing bounds for `δ`-separated subsets of compact sets (`IsCompact.exists_nat_ncard_le_of_isSeparatedBy`) and balls in proper pseudometric spaces (`ProperSpace.exists_nat_ncard_le_of_isSeparatedBy_closedBall`, `ProperSpace.exists_nat_ncard_le_of_isSeparatedBy_ball`), together with the non-strict `D`-discrete coloring characterization of asymptotic dimension (`CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_dDiscrete`).
4. **Metric scaling permanence (`Metric.WithScaledDist`)**: preservation of `TauCeti.IsGeodesicSpace`, `Metric.IsGromovHyperbolicWith` / `Metric.IsGromovHyperbolic`, `Metric.IsRealTree`, coarse equivalence (`Metric.isCoarseEquiv_toWithScaledDist`), and Gromov asymptotic dimension (`Metric.hasAsymptoticDimLE_withScaledDist_iff`, `Metric.asymptoticDim_withScaledDist`).

**Main declarations**

- `CoarseSpace.isBornologous_ofPseudoMetricSpace_iff_exists_monotoneOn`, `CoarseSpace.isCoarseEmbedding_ofPseudoMetricSpace_iff_exists_monotoneOn`, `CoarseSpace.IsCoarseEmbedding.exists_nat_dist_ge_one`, `CoarseSpace.not_exists_antitoneOn_tendsto_atTop`.
- `TauCeti.isGeodesicSpace_iff_exists_isometry_Icc`, `Metric.isAsymptoticallyLipschitz_iff_pos_pos`, `CoarseSpace.IsBornologous.isAsymptoticallyLipschitz_of_isGeodesicSpace`, `Metric.isAsymptoticallyLipschitz_of_isBornologous_real`, `Metric.isAsymptoticallyLipschitz_floor_real`, `Metric.isBornologous_sq_dyadicPow`, `Metric.not_isAsymptoticallyLipschitz_sq_dyadicPow`, `Metric.not_isGeodesicSpace_dyadicPow`, `Metric.exists_isBornologous_not_isAsymptoticallyLipschitz`.
- `IsCompact.exists_nat_ncard_le_of_isSeparatedBy`, `ProperSpace.exists_nat_ncard_le_of_isSeparatedBy_closedBall`, `ProperSpace.exists_nat_ncard_le_of_isSeparatedBy_ball`, `CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_dDiscrete`, `Metric.not_exists_nat_ncard_le_of_isSeparatedBy_closedBall_bcf`.
- `Metric.instIsGeodesicSpaceWithScaledDist`, `Metric.IsGromovHyperbolicWith.withScaledDist`, `Metric.instIsGromovHyperbolicWithScaledDist`, `Metric.instIsRealTreeWithScaledDist`, `Metric.isCoarseEquiv_toWithScaledDist`, `Metric.hasAsymptoticDimLE_withScaledDist_iff`, `Metric.asymptoticDim_withScaledDist`, `Metric.asymptoticDim_withScaledDist_real`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for automatic coarse-Lipschitz bounds and equivalence between coarse equivalences and quasi-isometries on geodesic spaces. (11 declarations; Milnor 1968)
- *theorem, close match* — Main theorems and characterizations for automatic coarse-Lipschitz bounds and equivalence between coarse equivalences and quasi-isometries on geodesic spaces. (12 declarations; Roe 1993)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Milnor 1968](https://doi.org/10.4310/jdg/1214501132), *A note on curvature and fundamental group*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*


### Geometrically Slowly Oscillating Functions and the Quasi-Geodesic Compactification

`PaperLib.Topology.Coarse.GeometricallySlowlyOscillating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/GeometricallySlowlyOscillating.lean) · 99 public theorems · 15 definitions · 1,202 lines

Develops vanishing cone variation, geometrically slowly oscillating functions, their norm-closed subalgebras and coarse vanishing ideals, the quasi-geodesic compactification and boundary, quasi-isometric functoriality, ray convergence, and boundary witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`HasVanishingConeVariation`, `hasVanishingConeVariation_def`, `hasVanishingConeVariation_iff`, `hasVanishingConeVariation_const`, `hasVanishingConeVariation_fun_const`, `hasVanishingConeVariation_zero`, `hasVanishingConeVariation_one`, `HasVanishingConeVariation.lipschitzWith_comp`, `HasVanishingConeVariation.uniformLimit`, `HasVanishingConeVariation.add`, `HasVanishingConeVariation.neg`, `HasVanishingConeVariation.sub`, `HasVanishingConeVariation.smul`, `HasVanishingConeVariation.star`, `IsGeometricallySlowlyOscillating`, `isGeometricallySlowlyOscillating_def`, `isGeometricallySlowlyOscillating_iff`, `isGeometricallySlowlyOscillating_const`, `IsGeometricallySlowlyOscillating.zero`, `IsGeometricallySlowlyOscillating.one`, `IsGeometricallySlowlyOscillating.add`, `IsGeometricallySlowlyOscillating.neg`, `IsGeometricallySlowlyOscillating.sub`, `IsGeometricallySlowlyOscillating.smul`, `IsGeometricallySlowlyOscillating.mul`, `IsGeometricallySlowlyOscillating.star`, `IsGeometricallySlowlyOscillating.comp_lipschitz`, `IsGeometricallySlowlyOscillating.tendstoUniformly`, `IsGeometricallySlowlyOscillating.isClosed`, `vanishesAtCoarseInfinity_hasVanishingConeVariation`, `vanishesAtCoarseInfinity_isGeometricallySlowlyOscillating`, `hasVanishingVariation_of_hasVanishingConeVariation`, `hasVanishingVariation_of_hasVanishingConeVariation_proper`, `IsCoarselyClopen.hasVanishingConeVariation`, `isGeometricallySlowlyOscillating_of_eq_on_isCoarselyClopen`, `qgSubalgebra`, `qgSubalgebra_def`, `mem_qgSubalgebra_iff`, `qgStarSubalgebra`, `qgStarSubalgebra_def` …

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for vanishing cone variation, geometrically slowly oscillating C*-subalgebras, and the quasi-geodesic compactification and boundary. (14 declarations; Dranishnikov, Keesling & Uspenskij 1998)
- *theorem, close match* — Main theorems and characterizations for vanishing cone variation, geometrically slowly oscillating C*-subalgebras, and the quasi-geodesic compactification and boundary. (14 declarations; Qing & Rafi 2022)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Cordes 2017](https://doi.org/10.4171/ggd/429), *Morse boundaries of proper geodesic metric spaces*; [Dranishnikov, Keesling & Uspenskij 1998](https://doi.org/10.1016/s0040-9383(97)00048-7), *On the Higson corona of uniformly contractible spaces*; [Qing & Rafi 2022](https://doi.org/10.1016/j.aim.2022.108442), *Sublinearly Morse boundary I: CAT(0) spaces*


### Group-Action Coarse Spaces and Protasov's Permutation Representation

`PaperLib.Topology.Coarse.GroupAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/GroupAction.lean) · 29 public theorems · 6 definitions · 753 lines

This module develops coarse structures induced by group actions (`CoarseSpace.ofMulAction`) and permutation subgroups (`CoarseSpace.ofPermSubgroup`), together with the compatible permutation group (`CoarseSpace.compatiblePerm`) and Protasov's representation theorem characterizing uniformly locally finite coarse spaces as coarse spaces induced by subgroups of permutations.

**Main declarations**

- `CoarseSpace.ofMulAction`, `CoarseSpace.isControlled_ofMulAction_iff`, `CoarseSpace.ofPermSubgroup`, `CoarseSpace.ofPermSubgroup_eq_ofMulAction`, `CoarseSpace.isControlled_ofPermSubgroup_iff`, `CoarseSpace.isControlled_ofPermSubgroup_iff_subset`, `CoarseSpace.ofPermSubgroup_mono`, `CoarseSpace.ofPermSubgroup_bot`.
- `CoarseSpace.isConnected_ofMulAction_iff`, `CoarseSpace.isConnected_ofPermSubgroup_iff`, `CoarseSpace.isConnected_ofPermSubgroup_top`, `CoarseSpace.hasCapacityLE_of_subset_smul`, `CoarseSpace.isUniformlyLocallyFinite_ofMulAction`, `CoarseSpace.isUniformlyLocallyFinite_ofPermSubgroup`, `CoarseSpace.ofPermSubgroup_top_lt_top_of_infinite`, `CoarseSpace.isBornologous_of_conj_mem_ofPermSubgroup`, `CoarseSpace.isCoarseEquiv_of_conj_mem_ofPermSubgroup`.
- `CoarseSpace.compatiblePerm`, `CoarseSpace.mem_compatiblePerm_iff`, `CoarseSpace.mem_compatiblePerm_iff_isCoarselyClose`, `CoarseSpace.compatiblePerm_anti`, `CoarseSpace.le_compatiblePerm_ofPermSubgroup`, `CoarseSpace.ofPermSubgroup_compatiblePerm_le`, `CoarseSpace.swap_mem_compatiblePerm`, `CoarseSpace.isPretransitive_compatiblePerm`, `CoarseSpace.isPretransitive_compatiblePerm_iff`, `CoarseSpace.eq_ofPermSubgroup_compatiblePerm`, `CoarseSpace.isUniformlyLocallyFinite_iff_exists_permSubgroup`.
- `CoarseSpace.ofPermSubgroup_zpowers_add_one`, `CoarseSpace.addRight_one_mem_compatiblePerm_int`, `CoarseSpace.not_isConnected_ofPermSubgroup_zpowers_add_two`, `CoarseSpace.ofPermSubgroup_zpowers_add_two_lt_add_one`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for coarse structures induced by group actions and permutation subgroups together with compatible permutation groups. (14 declarations; Dikranjan & Zava 2019)
- *theorem, close match* — Main theorems and characterizations for coarse structures induced by group actions and permutation subgroups together with compatible permutation groups. (14 declarations; Milnor 1968)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Cornulier & de la Harpe 2016](https://doi.org/10.4171/166), *Metric Geometry of Locally Compact Groups*; [Nicas & Rosenthal 2012](https://doi.org/10.1016/j.topol.2012.06.009), *Coarse structures on groups*; [Dikranjan & Zava 2019](https://doi.org/10.1016/j.topol.2019.106980), *Categories of coarse groups: Quasi-homomorphisms and functorial coarse structures*; [Milnor 1968](https://doi.org/10.4310/jdg/1214501132), *A note on curvature and fundamental group*


### The Higson Compactification, Higson Corona, and Coarse Functoriality

`PaperLib.Topology.Coarse.HigsonCorona` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/HigsonCorona.lean) · 88 public theorems · 11 definitions · 942 lines

This module constructs the Gelfand character-space compactification and corona of a topological coarse space and establishes coarse functoriality, closeness invariance, Hausdorff compactification structure on locally compact Hausdorff proper coarse spaces, and directional nontriviality on `ℝ`:

1. **Higson character space, evaluation map, and Higson corona**: `CoarseSpace.HigsonCompactification` realizes $\mathfrak{M}_h(X) = \mathrm{Spec}(C_h(X, \mathbb{C}))$ as `WeakDual.characterSpace ℂ (higsonStarSubalgebra X)`, `CoarseSpace.higsonEvalMap` and `CoarseSpace.higsonUnit` define point evaluation $\eta_X : X \to \mathfrak{M}_h(X)$, and `CoarseSpace.higsonCorona` defines the remainder $\nu X = \mathfrak{M}_h(X) \setminus \eta_X(X)$.
2. **Coarse functoriality and closeness invariance modulo $C_0^{\mathcal{E}}$**: Continuous coarse maps $\varphi : X \to Y$ induce contractive unital homomorphisms `CoarseSpace.higsonPullbackAlgHom` and `CoarseSpace.higsonPullbackStarAlgHom` preserving $C_0^{\mathcal{E}}$, the dual map `CoarseSpace.higsonCompactificationMap`, and the corona quotient homomorphism `CoarseSpace.higsonCoronaPullbackAlgHom`; coarsely close continuous coarse maps agree modulo $C_0^{\mathcal{E}}$ and induce identical quotient homomorphisms.
3. **Gelfand extension and Hausdorff compactification of proper coarse spaces**: `CoarseSpace.higsonExtension` identifies $C_h(X, \mathbb{C})$ with $C(\mathfrak{M}_h(X), \mathbb{C})$ and characterizes Higson functions via continuous extensions across $\eta_X$. When $X$ is locally compact, Hausdorff, and proper, $(\mathfrak{M}_h(X), \eta_X)$ is a Hausdorff compactification (`CoarseSpace.isHausdorffCompactification_higsonUnit`, `CoarseSpace.higsonHausdorffCompactification`) with closed compact corona, $C_0^{\mathcal{E}}$ consists of Higson functions vanishing on $\nu X$, and `CoarseSpace.higsonCoronaMap` restricts dual maps to continuous corona morphisms invariant under coarse closeness.
4. **Compact emptiness witness and nontriviality of the Higson corona of `ℝ`**: Compact Hausdorff proper coarse spaces have empty Higson corona (`CoarseSpace.higsonCorona_eq_empty_of_compactSpace`), whereas cluster points at $\pm\infty$ separated by `CoarseSpace.realSignedRatioComplex` exhibit at least two distinct points in the Higson corona of `ℝ` (`CoarseSpace.nontrivial_higsonCorona_real`).

**Main declarations**

- `CoarseSpace.HigsonCompactification`, `CoarseSpace.higsonEvalMap`, `CoarseSpace.higsonUnit`, `CoarseSpace.higsonCorona`.
- `CoarseSpace.higsonPullbackAlgHom`, `CoarseSpace.higsonPullbackStarAlgHom`, `CoarseSpace.higsonCompactificationMap`, `CoarseSpace.higsonCoronaPullbackAlgHom`.
- `CoarseSpace.vanishesAtCoarseInfinity_sub_comp_of_isCoarselyClose`, `CoarseSpace.higsonPullbackAlgHom_sub_mem_higsonVanishingIdeal`, `CoarseSpace.higsonCoronaPullbackAlgHom_eq_of_isCoarselyClose`.
- `CoarseSpace.higsonExtension`, `CoarseSpace.denseRange_higsonUnit`, `CoarseSpace.isHigsonFunction_iff_exists_continuous_extension`, `CoarseSpace.mem_higsonStarSubalgebra_iff_exists_unique_extension`.
- `CoarseSpace.isHausdorffCompactification_higsonUnit`, `CoarseSpace.higsonHausdorffCompactification`, `CoarseSpace.isCompact_higsonCorona`, `CoarseSpace.mem_higsonStarVanishingIdeal_iff_eqOn_higsonCorona_zero`, `CoarseSpace.higsonCoronaMap`, `CoarseSpace.higsonCoronaMap_eq_of_isCoarselyClose`.
- `CoarseSpace.higsonCorona_eq_empty_of_compactSpace`, `CoarseSpace.higsonCorona_unitInterval_eq_empty`, `CoarseSpace.nontrivial_higsonCorona_real`, `CoarseSpace.two_le_encard_higsonCorona_real`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Gelfand spectrum construction of the Higson compactification and Higson corona with coarse functoriality. (14 declarations; Dranishnikov, Keesling & Uspenskij 1998)
- *theorem, close match* — Main theorems and characterizations for Gelfand spectrum construction of the Higson compactification and Higson corona with coarse functoriality. (14 declarations; Roe 1993)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Higson & Roe 2000](https://openalex.org/W621245321), *Analytic K-homology*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*; [Dranishnikov, Keesling & Uspenskij 1998](https://doi.org/10.1016/s0040-9383(97)00048-7), *On the Higson corona of uniformly contractible spaces*


### Controlled Variation at Infinity, Higson Functions, Proper Coarse Spaces, and $C_0^{\mathcal{E}}$

`PaperLib.Topology.Coarse.HigsonFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/HigsonFunction.lean) · 82 public theorems · 12 definitions · 976 lines

This module develops the functional-analytic foundations of Higson compactifications and coronas for topological coarse spaces (`CoarseSpace X` equipped with `TopologicalSpace X`):

1. **Controlled variation at infinity, Higson functions, and proper coarse spaces**:
- `CoarseSpace.HasVanishingVariation` characterizes maps `f : X → M` into a pseudometric space whose oscillation on controlled entourages vanishes outside finitely coarsely bounded sets, with characterizations via `CoarseSpace.cobounded`, disjunctive complements (`x ∉ B ∨ y ∉ B`), and conjunctive complements (`x ∉ B ∧ y ∉ B`, thickening $B$ to $B \cup E[B] \cup E^{-1}[B]$).
- `CoarseSpace.IsHigsonFunction` specializes controlled variation at infinity to `f : X →ᵇ 𝕜`, `CoarseSpace.VanishesAtCoarseInfinity` defines bounded continuous functions tending to `0` along `CoarseSpace.cobounded X`, and `CoarseSpace.IsProperCoarseSpace` formalizes proper topological coarse spaces in the sense of Roe (`toBornology X = Bornology.inCompact X` plus an open controlled neighborhood of `SetRel.id`), with instances for `ProperSpace` metric coarse structures (`ℝ`, `ℤ`).
2. **Norm-closed Higson $C^*$-subalgebra $C_h(X, \mathbb{K})$ and ideal $C_0^{\mathcal{E}}$**:
- Algebraic closure (`zero`, `one`, `const`, `add`, `neg`, `sub`, `smul`, `mul`, `star`) and supremum-norm closure (`CoarseSpace.isClosed_setOf_isHigsonFunction`) bundle Higson functions into `CoarseSpace.higsonSubalgebra` and `CoarseSpace.higsonStarSubalgebra` (automatically a `CommCStarAlgebra`).
- `CoarseSpace.coarseVanishingIdeal` bundles `CoarseSpace.VanishesAtCoarseInfinity` into a norm-closed $*$-invariant ideal of `X →ᵇ 𝕜` contained in `CoarseSpace.higsonSubalgebra X 𝕜`, inducing restricted ideals `CoarseSpace.higsonVanishingIdeal` and `CoarseSpace.higsonStarVanishingIdeal`.
3. **Compactly supported Urysohn bridges and directional Higson witnesses on $\mathbb{R}$**:
- On proper coarse spaces, compactly supported continuous functions lift to `X →ᵇ R` elements vanishing at coarse infinity (`CoarseSpace.vanishesAtCoarseInfinity_ofCompactSupport`), yielding real and complex Urysohn bump functions separating compact sets from open supersets on locally compact Hausdorff proper coarse spaces.
- On `ℝ` (`CoarseSpace.ofPseudoMetricSpace ℝ`), `CoarseSpace.realSignedRatio` ($\sigma(x) = x / (1 + |x|)$) and `CoarseSpace.realSignedRatioComplex` are Higson functions with limits $\pm 1$ at $\pm\infty$, hence lie outside $C_0^{\mathcal{E}}(\mathbb{R}, \mathbb{K}) \oplus \mathbb{K} \cdot 1$, whereas `CoarseSpace.boundedSin` fails the Higson condition.

**Main declarations**

- `CoarseSpace.HasVanishingVariation`, `CoarseSpace.IsHigsonFunction`, `CoarseSpace.VanishesAtCoarseInfinity`, `CoarseSpace.IsProperCoarseSpace`.
- `CoarseSpace.isProperCoarseSpace_ofPseudoMetricSpace`, `CoarseSpace.isProperCoarseSpace_real`, `CoarseSpace.isProperCoarseSpace_int`.
- `CoarseSpace.higsonSubalgebra`, `CoarseSpace.higsonStarSubalgebra`, `CoarseSpace.coarseVanishingIdeal`, `CoarseSpace.higsonVanishingIdeal`, `CoarseSpace.higsonStarVanishingIdeal`.
- `CoarseSpace.exists_vanishesAtCoarseInfinity_one_zero_real`, `CoarseSpace.exists_vanishesAtCoarseInfinity_one_zero_complex`.
- `CoarseSpace.realSignedRatio`, `CoarseSpace.realSignedRatioComplex`, `CoarseSpace.isHigsonFunction_realSignedRatio`, `CoarseSpace.not_exists_vanishesAtCoarseInfinity_add_const_realSignedRatio`, `CoarseSpace.boundedSin`, `CoarseSpace.not_isHigsonFunction_sin`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for slowly oscillating Higson functions, C*-subalgebras, coarse vanishing ideals, and directional ratio witnesses. (14 declarations; Dranishnikov, Keesling & Uspenskij 1998)
- *theorem, close match* — Main theorems and characterizations for slowly oscillating Higson functions, C*-subalgebras, coarse vanishing ideals, and directional ratio witnesses. (14 declarations; Roe 1993)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Higson & Roe 2000](https://openalex.org/W621245321), *Analytic K-homology*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*; [Dranishnikov, Keesling & Uspenskij 1998](https://doi.org/10.1016/s0040-9383(97)00048-7), *On the Higson corona of uniformly contractible spaces*


### Coarse Bases, Asymorphisms, the Hyperballean, and Coarse Selectors

`PaperLib.Topology.Coarse.Hyperballean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/Hyperballean.lean) · 110 public theorems · 16 definitions · 1,110 lines

This module develops four reusable constructions in abstract coarse geometry (ballean theory in the sense of Protasov and Banakh) on top of `CoarseSpace`:

1. **Coarse bases (`CoarseSpace.IsBase`, `CoarseSpace.ofBase`)**: bases of controlled entourages, uniqueness of a coarse structure admitting a given base, reconstruction of a `CoarseSpace` from a base family satisfying diagonal, union, inversion, and composition closure, base criteria for `CoarseSpace.IsBornologous`, and the countable metric entourage base on pseudometric spaces.
2. **Asymorphisms and bornology compatibility (`CoarseSpace.IsAsymorphism`, `CoarseSpace.IsAsymorphic`, `CoarseSpace.IsCompatibleBornology`)**: bijective coarse isomorphisms (asymorphisms), equivalence laws, comparison with `CoarseSpace.IsCoarseEquiv` and `CoarseSpace.comap`, compatibility of covering bornologies with `CoarseSpace.toBornology`, and the ball-base bridge to `Bornology.IsBase` on coarsely connected spaces.
3. **The hyperballean (`CoarseSpace.Hyperballean`, `CoarseSpace.expRel`)**: the space of nonempty subsets `Hyperballean X` equipped with the Hausdorff-type coarse structure generated by `CoarseSpace.expRel`, base transfer (`CoarseSpace.IsBase.expRel_image`), the singleton coarse embedding `CoarseSpace.Hyperballean.singleton`, and functoriality of `CoarseSpace.Hyperballean.map` and `CoarseSpace.Hyperballean.equivCongr`.
4. **Coarse selectors and real-line separation witnesses (`CoarseSpace.IsSelector`, `CoarseSpace.HasSelector`)**: bornologous choice functions on families of nonempty subsets, distinguished families `CoarseSpace.pairFamily` and `CoarseSpace.boundedFamily`, downward monotonicity and asymorphism invariance, existence of a supremum-based selector on `boundedFamily ℝ` and `pairFamily ℝ`, a non-bornologous selector `CoarseSpace.badSelectorReal`, and the separation witness showing `(ℤ, ofPseudoMetricSpace ℤ)` and `(ℝ, ofPseudoMetricSpace ℝ)` are coarsely equivalent yet not asymorphic.

**Main declarations**

- `CoarseSpace.IsBase`, `CoarseSpace.isBase_def`, `CoarseSpace.isBase_iff`, `CoarseSpace.IsBase.isControlled`, `CoarseSpace.IsBase.exists_subset`, `CoarseSpace.isBase_iff_isControlled_iff`, `CoarseSpace.IsBase.eq_of_isBase`, `CoarseSpace.IsBase.nonempty`, `CoarseSpace.isBase_setOf_isControlled`, `CoarseSpace.ofBase`, `CoarseSpace.isControlled_ofBase_iff`, `CoarseSpace.isBase_ofBase`, `CoarseSpace.IsBase.isBornologous_iff`, `CoarseSpace.isBase_range_dist_nat`.
- `CoarseSpace.IsAsymorphism`, `CoarseSpace.isAsymorphism_def`, `CoarseSpace.isAsymorphism_iff`, `CoarseSpace.IsAsymorphism.isCoarseEquiv`, `CoarseSpace.IsAsymorphism.refl`, `CoarseSpace.IsAsymorphism.symm`, `CoarseSpace.IsAsymorphism.trans`, `CoarseSpace.IsAsymorphic`, `CoarseSpace.IsAsymorphic.refl`, `CoarseSpace.IsAsymorphic.symm`, `CoarseSpace.IsAsymorphic.trans`, `CoarseSpace.IsAsymorphic.isCoarselyEquivalent`, `CoarseSpace.IsCompatibleBornology`, `CoarseSpace.isCompatibleBornology_def`, `CoarseSpace.isCompatibleBornology_iff_isBounded`, `CoarseSpace.IsBase.bornologyIsBase_image_singleton`, `CoarseSpace.isCompatibleBornology_iff_bornologyIsBase_image_singleton`.
- `CoarseSpace.Hyperballean`, `CoarseSpace.Hyperballean.instSetLike`, `CoarseSpace.Hyperballean.nonempty`, `CoarseSpace.Hyperballean.singleton`, `CoarseSpace.Hyperballean.map`, `CoarseSpace.Hyperballean.equivCongr`, `CoarseSpace.expRel`, `CoarseSpace.expRel_def`, `CoarseSpace.mem_expRel_iff`, `CoarseSpace.expRel_mono`, `CoarseSpace.isSymm_expRel`, `CoarseSpace.isRefl_expRel`, `CoarseSpace.expRel_comp_subset`, `CoarseSpace.instCoarseSpaceHyperballean`, `CoarseSpace.isControlled_hyperballean_iff`, `CoarseSpace.IsBase.expRel_image`, `CoarseSpace.isCoarseEmbedding_hyperballean_singleton`.
- `CoarseSpace.IsSelector`, `CoarseSpace.isSelector_def`, `CoarseSpace.isSelector_iff`, `CoarseSpace.HasSelector`, `CoarseSpace.hasSelector_def`, `CoarseSpace.hasSelector_iff`, `CoarseSpace.HasSelector.mono`, `CoarseSpace.pairFamily`, `CoarseSpace.boundedFamily`, `CoarseSpace.IsAsymorphic.hasSelector_pairFamily_iff`, `CoarseSpace.IsAsymorphic.hasSelector_boundedFamily_iff`.
- `CoarseSpace.realBoundedSelector`, `CoarseSpace.isSelector_realBoundedSelector`, `CoarseSpace.hasSelector_boundedFamily_real`, `CoarseSpace.hasSelector_pairFamily_real`, `CoarseSpace.not_isAsymorphic_int_real`, `CoarseSpace.badSelectorReal`, `CoarseSpace.badSelectorReal_mem`, `CoarseSpace.not_isSelector_badSelectorReal`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for coarse bases, asymorphisms, Hausdorff entourages on the hyperballean of bounded nonempty subsets, and coarse selectors. (14 declarations; Dikranjan, Protasov, Protasova & Zava 2019)
- *theorem, close match* — Main theorems and characterizations for coarse bases, asymorphisms, Hausdorff entourages on the hyperballean of bounded nonempty subsets, and coarse selectors. (14 declarations; Protasov & Protasova 2018)

**Sources**: [Protasov & Banakh 2003](https://openalex.org/W636417682), *Ball structures and colorings of graphs and groups*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Protasov & Protasova 2018](https://doi.org/10.1007/s40879-018-0236-y), *On hyperballeans of bounded geometry*; [Dikranjan, Protasov, Protasova & Zava 2019](https://doi.org/10.4995/agt.2019.11645), *Balleans, hyperballeans and ideals*


### Coarse Invariance of Bounded Geometry and Gromov Asymptotic Dimension

`PaperLib.Topology.Coarse.Invariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/Invariance.lean) · 47 public theorems · 0 definitions · 556 lines

This module establishes the morphism descent and coarse-equivalence invariance properties of Delone nets, uniform local finiteness, bounded geometry, and Gromov asymptotic dimension on abstract coarse spaces (`CoarseSpace X`) in the sense of Roe:

1. **Delone-net coarse equivalences**: every `(U, V)`-Delone net with controlled covering gauge `V` (and every maximal `U`-separated subset for reflexive symmetric controlled `U`) induces a coarse equivalence `Subtype.val : N → X` (`CoarseSpace.IsDeloneNet.isCoarseEquiv_subtypeVal`, `CoarseSpace.isCoarseEquiv_subtypeVal_of_maximal_isSeparated`, `CoarseSpace.IsControlled.exists_isDeloneNet_isCoarseEquiv`).
2. **Bounded-geometry descent, coarse invariance, and Roe's characterization**: bounded geometry descends along coarse embeddings (`CoarseSpace.IsCoarseEmbedding.hasBoundedGeometry`), is invariant under coarse equivalences (`CoarseSpace.IsCoarseEquiv.hasBoundedGeometry_iff`, `CoarseSpace.IsCoarselyEquivalent.hasBoundedGeometry_iff`), and holds on `X : Type u` iff `X` is coarsely equivalent to a uniformly locally finite coarse space `Z : Type u` (`CoarseSpace.hasBoundedGeometry_iff_exists_isUniformlyLocallyFinite`, alongside `CoarseSpace.hasBoundedGeometry_of_isCoarselyEquivalent_isUniformlyLocallyFinite`).
3. **Asymptotic-dimension monotonicity and coarse invariance**: Gromov asymptotic dimension pulls back monotonically along coarse embeddings (`CoarseSpace.IsCoarseEmbedding.hasAsymptoticDimLE`, `CoarseSpace.IsCoarseEmbedding.asymptoticDim_le`), preserves subset dimension on direct images (`CoarseSpace.IsCoarseEmbedding.asymptoticDimSet_image`), and is invariant under coarse equivalences and coarsely dense subspaces (`CoarseSpace.IsCoarseEquiv.asymptoticDim_eq`, `CoarseSpace.IsCoarselyEquivalent.asymptoticDim_eq`, `CoarseSpace.IsCoarselyDense.asymptoticDim_subtype_eq`).
4. **Indexed products, Euclidean coarse equivalences, and `[Nontrivial]` witnesses**: `Pi.map` permanence for coarse embeddings and equivalences, finite `Pi` metric coarse identification (`CoarseSpace.pi_ofPseudoMetricSpace_eq`), the coarse equivalence `WithLp.equiv 2 (Fin d → ℝ)` between Euclidean `L²` space and coordinatewise `ℝ^d` (`CoarseSpace.isCoarseEquiv_euclideanSpace_pi`), coarse equivalence of `EuclideanSpace ℝ (Fin d)` with `Fin d → ℤ`, and `[Nontrivial]` coarse-embedding obstructions on `ℕ →ᵇ ℝ` and `ℝ`.

**Main declarations**

- `CoarseSpace.IsDeloneNet.isCoarseEquiv_subtypeVal`, `CoarseSpace.isCoarseEquiv_subtypeVal_of_maximal_isSeparated`, `CoarseSpace.exists_isDeloneNet_superset_isCoarseEquiv`, `CoarseSpace.IsControlled.exists_isDeloneNet_isCoarseEquiv`.
- `CoarseSpace.IsBornologous.isUniformlyLocallyFinite`, `CoarseSpace.IsCoarseEmbedding.isUniformlyLocallyFinite`, `CoarseSpace.IsCoarseEmbedding.hasBoundedGeometry`, `CoarseSpace.IsCoarseEquiv.hasBoundedGeometry_iff`, `CoarseSpace.IsCoarselyEquivalent.hasBoundedGeometry_iff`, `CoarseSpace.IsCoarselyDense.hasBoundedGeometry_subtype_iff`, `CoarseSpace.hasBoundedGeometry_of_isCoarselyEquivalent_isUniformlyLocallyFinite`, `CoarseSpace.hasBoundedGeometry_iff_exists_isUniformlyLocallyFinite`.
- `CoarseSpace.IsCoarseEmbedding.hasAsymptoticDimLESet_preimage`, `CoarseSpace.IsCoarseEmbedding.hasAsymptoticDimLESet_of_image`, `CoarseSpace.IsCoarseEmbedding.hasAsymptoticDimLE`, `CoarseSpace.IsCoarseEmbedding.asymptoticDimSet_le_image`, `CoarseSpace.IsCoarseEmbedding.asymptoticDimSet_image`, `CoarseSpace.IsCoarseEmbedding.asymptoticDim_le`, `CoarseSpace.IsCoarseEquiv.hasAsymptoticDimLE_iff`, `CoarseSpace.IsCoarseEquiv.asymptoticDim_eq`, `CoarseSpace.IsCoarselyEquivalent.hasAsymptoticDimLE_iff`, `CoarseSpace.IsCoarselyEquivalent.asymptoticDim_eq`, `CoarseSpace.IsCoarselyDense.asymptoticDim_subtype_eq`, `CoarseSpace.IsCoarselyDense.asymptoticDimSet_eq`.
- `CoarseSpace.IsCoarseEmbedding.piMap`, `CoarseSpace.IsCoarseEquiv.piMap`, `CoarseSpace.IsCoarselyEquivalent.pi`, `CoarseSpace.pi_ofPseudoMetricSpace_eq`, `CoarseSpace.isCoarseEquiv_euclideanSpace_pi`, `CoarseSpace.isCoarselyEquivalent_euclideanSpace_pi_int`, `CoarseSpace.asymptoticDim_euclideanSpace_fin_one`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for coarse-equivalence invariance of asymptotic dimension, bounded geometry, and Higson corona invariants. (9 declarations; Bell & Dranishnikov 2008)
- *theorem, close match* — Main theorems and characterizations for coarse-equivalence invariance of asymptotic dimension, bounded geometry, and Higson corona invariants. (9 declarations; Yu 1998)
- *theorem, close match* — Main theorems and characterizations for coarse-equivalence invariance of asymptotic dimension, bounded geometry, and Higson corona invariants. (10 declarations; Roe 1993)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*; [Yu 1998](https://doi.org/10.2307/121011), *The Novikov Conjecture for Groups with Finite Asymptotic Dimension*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*


### Coarse Embeddings from $L^p(\Omega, \mu)$ into $\ell^p(\mathbb{N})$

`PaperLib.Topology.Coarse.LpEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/LpEmbedding.lean) · 10 public theorems · 3 definitions · 1,101 lines

This module proves that any locally finite pseudometric space (every closed metric ball is finite) admitting a coarse embedding into a general $L^p(\Omega, \mu)$ space ($1 \le p < \infty$) also admits a coarse embedding into the sequence space $\ell^p(\mathbb{N})$, combining finite-family simple-function $\ell^p(\mathbb{N})$ approximation with a dyadic-norm partition of unity and an $\ell^p$-direct sum.

**Main declarations**

- `CoarseSpace.exists_finset_lp_approx_of_Lp_ennreal`, `CoarseSpace.exists_finset_lp_approx_of_Lp`: uniform $\ell^p(\mathbb{N})$ approximation of any finite family in $L^p(\Omega, \mu)$ ($1 \le p < \infty$) preserving norms within $\varepsilon$ and pairwise distances within $2\varepsilon$.
- `CoarseSpace.exists_isCoarseEmbedding_lp_of_Lp_of_finite_closedBall_ennreal`, `CoarseSpace.exists_isCoarseEmbedding_lp_of_Lp_of_finite_closedBall`: global transfer of coarse embeddings from $L^p(\Omega, \mu)$ to $\ell^p(\mathbb{N})$ for pseudometric spaces with finite closed balls.
- `CoarseSpace.exists_isCoarseEmbedding_lp_of_Lp_of_properSpace_discrete`: specialization to discrete proper pseudometric spaces.
- `CoarseSpace.exists_isCoarseEmbedding_lp_of_Lp_of_isIsometricSMul_finite_closedBall_one`: specialization to groups with a left-invariant pseudometric whose closed balls at $1$ are finite.
- `CoarseSpace.exists_isCoarseEmbedding_lp_of_Lp_of_isUniformlyLocallyFinite`, `CoarseSpace.exists_isCoarseEmbedding_lp_of_Lp_of_hasBoundedGeometry`: specializations to uniformly locally finite and bounded-geometry pseudometric spaces.
- `CoarseSpace.exists_isCoarseEmbedding_int_lp`, `CoarseSpace.exists_discrete_metricSpace_nat_not_finite_closedBall`: coarse embedding of $\mathbb{Z}$ into $\ell^p(\mathbb{N})$ and an example of a discrete metric on $\mathbb{N}$ without finite closed balls.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for transfer of coarse embeddings from general L^p measure spaces into sequence spaces l^p(ℕ) for locally finite metric spaces. (2 declarations; Nowak 2005)
- *theorem, close match* — Main theorems and characterizations for transfer of coarse embeddings from general L^p measure spaces into sequence spaces l^p(ℕ) for locally finite metric spaces. (3 declarations; Ostrovskii 2013)
- *theorem, close match* — Main theorems and characterizations for transfer of coarse embeddings from general L^p measure spaces into sequence spaces l^p(ℕ) for locally finite metric spaces. (2 declarations; Mendel & Naor 2008)
- *theorem, close match* — Main theorems and characterizations for transfer of coarse embeddings from general L^p measure spaces into sequence spaces l^p(ℕ) for locally finite metric spaces. (3 declarations; Bretagnolle, Dacunha-Castelle & Krivine 1967)

**Sources**: [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak 2005](https://doi.org/10.1090/s0002-9939-05-08150-5), *Coarse embeddings of metric spaces into Banach spaces*; [Ostrovskii 2013](https://doi.org/10.1515/9783110264012), *Metric Embeddings: Bilipschitz and Coarse Embeddings Into Banach Spaces*; [Mendel & Naor 2008](https://doi.org/10.4007/annals.2008.168.247), *Metric cotype*; [Bretagnolle, Dacunha-Castelle & Krivine 1967](https://doi.org/10.1007/bfb0061106), *Lois Stables et Espaces Lp*


### Coarse Maps, Coarse Closeness, Metric--Bornology Characterizations, and Roe's Equivalence Theorem

`PaperLib.Topology.Coarse.Maps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/Maps.lean) · 147 public theorems · 16 definitions · 1,089 lines

This module develops the morphism theory of coarse spaces in the sense of Roe:

- **Unbundled and bundled morphisms**: bornologous (`CoarseSpace.IsBornologous`), coarsely proper (`CoarseSpace.IsCoarselyProper`), and coarse (`CoarseSpace.IsCoarseMap`) maps, together with bundled `CoarseMap X Y` morphisms (`FunLike`, `id`, `comp`, `toLocallyBoundedMap`).
- **Coarse closeness, embeddings, and equivalences**: coarse closeness / bornotopy (`CoarseSpace.IsCoarselyClose`, `CoarseSpace.coarselyCloseSetoid`), whiskering and invariance of all five morphism classes under `CoarseSpace.IsCoarselyClose`, coarse embeddings (`CoarseSpace.IsCoarseEmbedding`), coarse equivalences (`CoarseSpace.IsCoarseEquiv`), coarse equivalence of spaces (`CoarseSpace.IsCoarselyEquivalent`), and bounded-universe invariance (`CoarseSpace.IsCoarseEquiv.isBounded_univ_iff`, `CoarseSpace.IsCoarselyEquivalent.isBounded_univ_iff`).
- **Roe's characterization and metric/bornology characterizations**: unconditional characterization of coarse equivalences as coarse embeddings with coarsely dense range (`CoarseSpace.isCoarseEquiv_iff_isCoarseEmbedding_and_isCoarselyDense`), subspace equivalence criterion (`CoarseSpace.isCoarseEquiv_subtypeVal_iff_isCoarselyDense`), intrinsic metric characterizations of `CoarseSpace.ofPseudoMetricSpace`, bornological coarse bridges, and `[Nontrivial]` separation witnesses on `ℤ`, `ℝ`, `Set.Icc (0 : ℝ) 1`, and `(ℝ, ⊥)`.

**Main declarations**

- `CoarseSpace.IsBornologous`, `CoarseSpace.IsCoarselyProper`, `CoarseSpace.IsCoarseMap`, `CoarseMap`, `CoarseSpace.IsBornologous.toLocallyBoundedMap`, `CoarseMap.toLocallyBoundedMap`.
- `CoarseSpace.IsCoarselyClose`, `CoarseSpace.coarselyCloseSetoid`, `CoarseSpace.IsCoarseEmbedding`, `CoarseSpace.IsCoarseEquiv`, `CoarseSpace.IsCoarselyEquivalent`, `CoarseSpace.IsCoarseEquiv.isBounded_univ_iff`, `CoarseSpace.IsCoarselyEquivalent.isBounded_univ_iff`.
- `CoarseSpace.isBornologous_ofPseudoMetricSpace_iff`, `CoarseSpace.isCoarselyProper_ofPseudoMetricSpace_iff`, `CoarseSpace.isCoarselyProper_ofPseudoMetricSpace_iff_closedBall`, `CoarseSpace.isCoarselyProper_ofPseudoMetricSpace_iff_closedBall_basepoint`, `CoarseSpace.isCoarselyClose_ofPseudoMetricSpace_iff`, `CoarseSpace.isCoarseEmbedding_ofPseudoMetricSpace_iff`, `CoarseSpace.isCoarselyDense_ofPseudoMetricSpace_iff`, `CoarseSpace.isCoarseEquiv_ofPseudoMetricSpace_iff_isCoarseEmbedding`.
- `CoarseSpace.isCoarseEquiv_iff_isCoarseEmbedding_and_isCoarselyDense`, `CoarseSpace.isCoarseEquiv_subtypeVal_iff_isCoarselyDense`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for bornologous, coarsely proper, and coarse maps, coarse closeness, coarse embeddings, and coarse equivalences. (14 declarations; Dydak & Hoffland 2008)
- *theorem, close match* — Main theorems and characterizations for bornologous, coarsely proper, and coarse maps, coarse closeness, coarse embeddings, and coarse equivalences. (14 declarations; Bell & Dranishnikov 2008)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*; [Dydak & Hoffland 2008](https://doi.org/10.1016/j.topol.2008.01.002), *An alternative definition of coarse structures*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*


### Metric Covers and the Bell–Dranishnikov Characterization of Asymptotic Dimension

`PaperLib.Topology.Coarse.MetricCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/MetricCover.lean) · 73 public theorems · 10 definitions · 935 lines

This module develops reusable metric cover invariants on pseudometric spaces `PseudoMetricSpace X` and establishes the Bell–Dranishnikov five-way equivalence characterizing Gromov asymptotic dimension `CoarseSpace.HasAsymptoticDimLE` for the metric coarse structure `CoarseSpace.ofPseudoMetricSpace X`.

**Main declarations**

- `Metric.IsCoverFamily`, `Metric.CoverRefines`, `Metric.HasPointMultiplicityLE`.
- `Metric.IsBoundedCover`, `Metric.isBoundedCover_iff_isBounded_and_diam_le`, `Metric.exists_isBoundedCover_iff_isUniformlyBoundedFamily`.
- `Metric.HasScaleMultiplicityLE`, `Metric.hasScaleMultiplicityLE_iff_hasCoarseMultiplicityLE`.
- `Metric.HasLebesgueNumberGE`, `Metric.hasLebesgueNumberGE_of_forall_closedBall`, `Metric.forall_closedBall_of_hasLebesgueNumberGE`.
- `Metric.IsScaleDisjointFamily`, `Metric.isScaleDisjointFamily_iff_isScaleDisjoint`, `Metric.HasMetricColoring`, `Metric.thicken`.
- `Metric.exists_metricColoring_of_lebesgue_pointMultiplicity`.
- `CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_tfae`, `CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_refines`, `CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_lebesgue`, `CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_scaleMultiplicity`, `CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_coloring`, `CoarseSpace.HasAsymptoticDimLE.exists_cover_two_scales`.
- `Metric.exists_hasMetricColoring_one_real`, `Metric.not_forall_hasMetricColoring_zero_real`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for bounded metric covers, point and scale multiplicity, Lebesgue numbers, and scale-disjoint metric colorings. (14 declarations; Brodskiy, Dydak, Levin & Mitra 2008)
- *theorem, close match* — Main theorems and characterizations for bounded metric covers, point and scale multiplicity, Lebesgue numbers, and scale-disjoint metric colorings. (14 declarations; Ostrand 1965)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*; [Brodskiy, Dydak, Levin & Mitra 2008](https://doi.org/10.1112/jlms/jdn005), *A Hurewicz theorem for the Assouad-Nagata dimension*; [Ostrand 1965](https://doi.org/10.1090/s0002-9904-1965-11363-5), *Dimension of metric spaces and Hilbert’s problem 13*


### Metric Nets, Discrete Nets, Zorn Subset Extraction, and Finite Step Exhaustion

`PaperLib.Topology.Coarse.MetricNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/MetricNet.lean) · 60 public theorems · 3 definitions · 875 lines

This module develops metric nets (`Metric.IsNet`) and uniformly separated discrete nets (`Metric.IsDiscreteNet`) on pseudometric spaces, extending the closed-thickening operator `Metric.thicken` from `PaperLib.Topology.Coarse.MetricCover` and building directly on `Metric.IsSeparatedBy`, `Metric.IsUniformlySeparated`, and `Metric.exists_maximal_isSeparatedBy` from `PaperLib.Topology.MetricSpace.SeparatedSet`, together with coarse density, Delone nets, uniform local finiteness, and bounded geometry from `PaperLib.Topology.Coarse.BoundedGeometry`.

**Main declarations**

- `Metric.thicken_of_neg`, `Metric.thicken_eq_biUnion_closedBall`, `Metric.thicken_union`, `Metric.thicken_univ`, `Metric.thickening_subset_thicken`, `Metric.thicken_subset_thickening`, `Metric.thicken_subset_cthickening`, `Metric.thicken_thicken_subset`, `Metric.isClosed_thicken_of_locallyFinite`, `Metric.measurableSet_thicken_of_locallyFinite`.
- `Metric.IsNet`, `Metric.isNet_def`, `Metric.isNet_iff`, `Metric.isNet_univ`, `Metric.isNet_empty_iff`, `Metric.IsNet.mono`, `Metric.isNet_iff_exists_thickening_eq_univ`, `Metric.isNet_iff_isCoarselyDense`, `Metric.IsNet.of_thicken`, `Metric.isNet_thicken_iff`, `Metric.IsNet.exists_nat_thicken_iter`, `Metric.IsNet.exists_nat_thickening_iter`.
- `Metric.IsDiscreteNet`, `Metric.isDiscreteNet_def`, `Metric.isDiscreteNet_iff`, `Metric.IsDiscreteNet.isNet`, `Metric.IsDiscreteNet.isUniformlySeparated`, `Metric.isSeparatedBy_iff_setRel_isSeparated`, `Metric.thicken_eq_setRel_image`, `Metric.isDeloneNet_metric_iff`, `Metric.isDiscreteNet_iff_exists_isDeloneNet`, `Metric.isDiscreteNet_iff_exists_isDeloneNet_isControlled`.
- `CoarseSpace.isUniformlyLocallyFiniteSet_ofPseudoMetricSpace_iff`, `CoarseSpace.IsUniformlyLocallyFiniteSet.exists_finite_ncard_le_ofPseudoMetricSpace`, `CoarseSpace.IsUniformlyLocallyFiniteSet.locallyFinite_closedBall_ofPseudoMetricSpace`, `CoarseSpace.IsUniformlyLocallyFiniteSet.isClosed_thicken_ofPseudoMetricSpace`, `CoarseSpace.IsUniformlyLocallyFiniteSet.measurableSet_thicken_ofPseudoMetricSpace`, `Metric.IsSeparatedBy.isUniformlyLocallyFiniteSet_of_thicken_eq_univ`, `CoarseSpace.HasBoundedGeometry.exists_threshold_isUniformlyLocallyFiniteSet`, `Metric.IsUniformlySeparated.isUniformlyLocallyFiniteSet_of_forall_ball_cover`, `Metric.IsUniformlySeparated.isUniformlyLocallyFiniteSet_of_isDoubling`, `Metric.IsDoubling.hasBoundedGeometry`.
- `Metric.IsNet.exists_isSeparatedBy_isDiscreteNet_subset`, `Metric.IsNet.exists_isDiscreteNet_subset`, `Metric.exists_isDiscreteNet`, `Metric.IsNet.exists_isDiscreteNet_isUniformlyLocallyFinite_subset`, `Metric.IsNet.exists_isSeparatedBy_thicken_ge_of_lipschitzWith`, `Metric.IsNet.exists_isDiscreteNet_thicken_ge_of_lipschitzWith`, `CoarseSpace.HasBoundedGeometry.exists_isDiscreteNet_thicken_ge_of_lipschitzWith`, `Metric.exists_cobounded_orbit_of_isCompact_fundamentalDomain`, `Metric.isNet_orbit_of_cobounded_action`, `Metric.isNet_of_isInvariant_of_cobounded_action`, `Metric.exists_isDiscreteNet_thicken_subset_of_isOpen_isInvariant`, `Metric.exists_isDiscreteNet_thicken_subset_of_isCompact_fundamentalDomain`.
- `Metric.isNet_range_intCast_real`, `Metric.isDiscreteNet_range_intCast_real`, `Metric.not_isUniformlySeparated_univ_real`, `Metric.not_isDiscreteNet_univ_real`, `Metric.not_isNet_singleton_real`, `Metric.not_isDiscreteNet_singleton_real`, `Metric.exists_hasBoundedGeometry_isDiscreteNet_not_isUniformlyLocallyFiniteSet`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for coarse metric nets, Zorn existence of maximal separated Delone nets, and quasi-isometric inclusion. (14 declarations; Yu 1998)
- *theorem, close match* — Main theorems and characterizations for coarse metric nets, Zorn existence of maximal separated Delone nets, and quasi-isometric inclusion. (14 declarations; Roe 1993)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*; [Yu 1998](https://doi.org/10.2307/121011), *The Novikov Conjecture for Groups with Finite Asymptotic Dimension*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*


### Open-Cover Refinement and Coarse Dimensions of Finite-Dimensional Normed Spaces

`PaperLib.Topology.Coarse.NormedDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/NormedDimension.lean) · 44 public theorems · 3 definitions · 590 lines

This module develops three foundational components of coarse and Assouad--Nagata dimension theory:

1. **Exact finite-value and lower-bound characterizations of `CoarseSpace.asymptoticDim`**: on any abstract coarse space `CoarseSpace X`, we characterize `(n : WithTop ℕ) ≤ asymptoticDim X`, `asymptoticDim X = (n : WithTop ℕ)`, and `asymptoticDim X = ((n + 1 : ℕ) : WithTop ℕ)` (together with their subset-level `asymptoticDimSet` counterparts) in terms of `HasAsymptoticDimLE` and `HasAsymptoticDimLESet`.
2. **Open-cover refinement and indexed `r`-disjoint characterizations on pseudometric spaces**: we introduce set-family open covers `Metric.IsOpenCover`, establish open-thickening lemmas for bounded scale-multiplicity covers, and prove both the Bell--Dranishnikov uniformly bounded open-cover refinement characterization (`CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_openCover_refines`) and the universe-intrinsic indexed `r`-disjoint cover characterization (`CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_indexed_disjoint`) of `HasAsymptoticDimLE` for `CoarseSpace.ofPseudoMetricSpace X`.
3. **Exact coarse and Assouad--Nagata dimensions of finite-dimensional real normed spaces**: via the bi-Lipschitz coordinate equivalence `Metric.continuousLinearEquivPiFinrank` onto `Fin (Module.finrank ℝ E) → ℝ`, we prove `asdim E = asdim_AN E = dim_AN E = Module.finrank ℝ E` for every finite-dimensional real normed space `E`, derive cardinal-rank evaluations requiring no `[FiniteDimensional ℝ E]` assumption, and provide a planar witness on `ℝ × ℝ` (`= 2`) alongside an infinite-dimensional sharpness counterexample on `ℕ →ᵇ ℝ` (`= ⊤`, whereas `Module.finrank ℝ (ℕ →ᵇ ℝ) = 0`).

**Main declarations**

- `CoarseSpace.natCast_le_asymptoticDimSet_iff`, `CoarseSpace.natCast_le_asymptoticDim_iff`, `CoarseSpace.asymptoticDimSet_eq_natCast_iff`, `CoarseSpace.asymptoticDim_eq_natCast_iff`, `CoarseSpace.asymptoticDimSet_eq_natCast_succ_iff`, `CoarseSpace.asymptoticDim_eq_natCast_succ_iff`.
- `Metric.IsOpenCover`, `Metric.isOpenCover_def`, `Metric.isOpenCover_iff`, `Metric.IsOpenCover.isCoverFamily`, `Metric.IsOpenCover.isOpen`, `Metric.IsOpenCover.insert_empty`, `Metric.isOpenCover_image_thickening`, `Metric.isBoundedCover_image_thickening`, `Metric.hasPointMultiplicityLE_image_thickening`.
- `CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_openCover_refines`, `CoarseSpace.hasAsymptoticDimLE_ofPseudoMetricSpace_iff_indexed_disjoint`.
- `BiLipschitzWith.isCoarseEmbedding`, `Equiv.isCoarseEquiv_of_biLipschitzWith`, `ContinuousLinearEquiv.biLipschitzWith`, `ContinuousLinearEquiv.isCoarseEquiv`, `Metric.continuousLinearEquivPiFinrank`, `Metric.biLipschitzWith_continuousLinearEquivPiFinrank`, `Metric.isCoarseEquiv_continuousLinearEquivPiFinrank`.
- `Metric.asymptoticDim_of_finiteDimensional`, `Metric.asymptoticAssouadNagataDim_of_finiteDimensional`, `Metric.assouadNagataDim_of_finiteDimensional`, `Metric.asymptoticDim_eq_of_finrank_eq`, `Metric.asymptoticAssouadNagataDim_eq_of_finrank_eq`, `Metric.assouadNagataDim_eq_of_finrank_eq`, `Metric.asymptoticDim_eq_of_rank_eq`, `Metric.asymptoticAssouadNagataDim_eq_of_rank_eq`, `Metric.assouadNagataDim_eq_of_rank_eq`.
- `Metric.asymptoticDim_prod_real`, `Metric.asymptoticAssouadNagataDim_prod_real`, `Metric.assouadNagataDim_prod_real`, `Metric.piRealLinearIsometryBCF`, `Metric.not_finiteDimensional_boundedContinuousFunction_nat_real`, `Metric.asymptoticDim_boundedContinuousFunction_nat_real`, `Metric.asymptoticAssouadNagataDim_boundedContinuousFunction_nat_real`, `Metric.assouadNagataDim_boundedContinuousFunction_nat_real`, `Metric.asymptoticDim_boundedContinuousFunction_nat_real_ne_finrank`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for exact asymptotic and Assouad-Nagata dimension of finite-dimensional normed spaces and infinite dimension of infinite-dimensional normed spaces. (14 declarations; Brodskiy, Dydak, Levin & Mitra 2008)
- *theorem, close match* — Main theorems and characterizations for exact asymptotic and Assouad-Nagata dimension of finite-dimensional normed spaces and infinite dimension of infinite-dimensional normed spaces. (14 declarations; Lang & Schlichenmaier 2004)

**Sources**: [Milman & Schechtman 1986](https://doi.org/10.1007/978-3-540-38822-7), *Asymptotic Theory of Finite Dimensional Normed Spaces*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Bell & Dranishnikov 2008](https://doi.org/10.1016/j.topol.2008.02.011), *Asymptotic Dimension*; [Brodskiy, Dydak, Levin & Mitra 2008](https://doi.org/10.1112/jlms/jdn005), *A Hurewicz theorem for the Assouad-Nagata dimension*; [Lang & Schlichenmaier 2004](https://doi.org/10.48550/arxiv.math/0410048), *Nagata dimension, quasisymmetric embeddings, and Lipschitz extensions*


### Pointed Coarse Spaces, Small-Proper Maps, Coarse Sequences, and Coarse Metrizability

`PaperLib.Topology.Coarse.Pointed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/Pointed.lean) · 77 public theorems · 12 definitions · 904 lines

This module develops pointed and sequential coarse-space infrastructure extending `PaperLib.Topology.Coarse.Basic` and `PaperLib.Topology.Coarse.Maps`:

1. **Small-proper and small-coarse morphisms** (`CoarseSpace.IsSmallProper`, `CoarseSpace.IsSmallCoarseMap`): maps pulling coarsely small sets back to coarsely small sets, unconditional implication `IsSmallProper.isCoarselyProper`, coincidence with `IsCoarselyProper` / `IsCoarseMap` under `[IsConnected X]`, invariance under `CoarseSpace.IsCoarselyClose`, preservation by `IsCoarseEmbedding` and `IsCoarseEquiv`, and the separating example `(Bool, ⊥) → (Unit, ⊥)`.
2. **Coarse sequences out of `(ℕ, CoarseSpace.ofPseudoMetricSpace ℕ)`**: characterizations of small sets (`IsSmall` iff finite), bornologous sequences via single-step controlled relations and `CoarseSpace.relPow`, connectivity of `s 0` to `s i`, and properness (`∀ B, IsSmall B → ∃ N, ∀ i ≥ N, s i ∉ B`, plus the basepoint-containing variant when `CoarselyConnectedRel ξ (s 0)`), without assuming `[IsConnected X]`.
3. **Coarse metrizability** (`CoarseSpace.IsMetrizable`): coarse structures induced by a `PseudoEMetricSpace` (equivalently by an `EMetricSpace` via diagonal perturbation), pullback along coarse embeddings, invariance under `IsCoarseEquiv` and `IsCoarselyEquivalent`, `isMetrizable_real`, and the uncountable-entourage-ideal obstruction on `minConnected ℝ`.
4. **The category of pointed coarse spaces** (`PointedCoarseSpace`, `PointedCoarseMap`): bundled pointed coarse spaces and basepoint-preserving coarse maps, `CategoryTheory.LargeCategory`, the coarse-closeness `HomRel` and `CategoryTheory.Congruence` instance, and basepoint-adjusted coarse inverses (`PointedCoarseMap.exists_inverse_of_isCoarseEquiv`).

**Main definitions**

- `CoarseSpace.IsSmallProper`, `CoarseSpace.IsSmallCoarseMap`: small-proper and small-coarse map predicates between coarse spaces.
- `CoarseSpace.IsMetrizable`: coarse metrizability via extended pseudometrics.
- `PointedCoarseSpace`, `PointedCoarseSpace.of`, `PointedCoarseSpace.IsMetrizable`: pointed coarse spaces `(X, ξ)` with `[CoarseSpace X]`.
- `PointedCoarseMap`, `PointedCoarseMap.ofIsCoarseMap`, `PointedCoarseMap.toCoarseMap`, `PointedCoarseMap.id`, `PointedCoarseMap.comp`: basepoint-preserving coarse maps and category structure `PointedCoarseSpace.instLargeCategory`.
- `PointedCoarseSpace.closenessRel`, `PointedCoarseSpace.instCongruenceClosenessRel`: coarse closeness `HomRel` and categorical `Congruence` on `PointedCoarseSpace`.

**Main results**

- `CoarseSpace.IsSmallProper.isCoarselyProper`, `CoarseSpace.isSmallProper_iff_isCoarselyProper`, `CoarseSpace.IsSmallCoarseMap.isCoarseMap`, `CoarseSpace.isSmallCoarseMap_iff_isCoarseMap`, `CoarseSpace.IsCoarseEmbedding.isSmallProper`, `CoarseSpace.IsCoarselyClose.isSmallProper_iff`, `CoarseSpace.isCoarselyProper_const_unit_bool_bot`, `CoarseSpace.not_isSmallProper_const_unit_bool_bot`: relation between small-properness and coarse properness, invariance under coarse closeness, and non-connected separating example.
- `CoarseSpace.isSmall_nat_iff`, `CoarseSpace.isBornologous_nat_iff`, `CoarseSpace.IsBornologous.coarselyConnectedRel_nat`, `CoarseSpace.isSmallProper_nat_iff`, `CoarseSpace.isSmallProper_nat_iff_mem_of_isBornologous`, `CoarseSpace.isSmallProper_nat_iff_mem_of_isBornologous_eq`: characterization of bornologous and small-proper sequences `ℕ → X`.
- `CoarseSpace.isMetrizable_iff_exists_eMetricSpace`, `CoarseSpace.IsMetrizable.of_pseudoEMetricSpace`, `CoarseSpace.IsMetrizable.of_pseudoMetricSpace`, `CoarseSpace.IsCoarseEmbedding.isMetrizable`, `CoarseSpace.IsCoarseEquiv.isMetrizable_iff`, `CoarseSpace.IsCoarselyEquivalent.isMetrizable_iff`, `CoarseSpace.isMetrizable_real`, `CoarseSpace.IsMetrizable.exists_countable_basis`, `CoarseSpace.not_isMetrizable_of_not_exists_countable_basis`, `CoarseSpace.not_isMetrizable_minConnected_real`: extended-metric equivalence, pullback and coarse invariance, and countable-basis obstruction for `minConnected ℝ`.
- `PointedCoarseMap.exists_inverse_of_isCoarseEquiv`, `PointedCoarseMap.exists_inverse_of_isCoarseEquiv_of_isConnected`: existence of basepoint-adjusted coarse inverses for pointed coarse equivalences.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for countable-base metrizability of coarse spaces and the category of pointed coarse spaces and pointed coarse maps. (14 declarations; Wright 2011)
- *theorem, close match* — Main theorems and characterizations for countable-base metrizability of coarse spaces and the category of pointed coarse spaces and pointed coarse maps. (14 declarations; Dydak & Hoffland 2008)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Protasov & Banakh 2003](https://openalex.org/W636417682), *Ball structures and colorings of graphs and groups*; [Wright 2011](https://doi.org/10.1090/s0002-9939-2011-10805-0), *Simultaneous metrizability of coarse spaces*; [Dydak & Hoffland 2008](https://doi.org/10.1016/j.topol.2008.01.002), *An alternative definition of coarse structures*


### Full Powerset Coarse Hyperspaces and Image Functoriality

`PaperLib.Topology.Coarse.PowerHyperspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/PowerHyperspace.lean) · 51 public theorems · 5 definitions · 590 lines

This module develops the full powerset coarse hyperspace $(\mathcal{P}(X), \exp \mathcal{E})$ (in the sense of Zava) on top of `CoarseSpace` and `CoarseSpace.Hyperballean`, together with effectively proper maps, asymorphic embeddings, and complete `iff` functoriality of the direct image map `Set.image f : Set X → Set Y`.

**Main definitions**

- `CoarseSpace.IsEffectivelyProper`: controlled-preimage condition for maps between coarse spaces.
- `CoarseSpace.IsAsymorphicEmbedding`: injective, bornologous, effectively proper maps.
- `CoarseSpace.powerExpRel`: Hausdorff-type exponential entourage lift on `Set X`.
- `CoarseSpace.powerset`: full powerset coarse structure `(Set X, exp ℰ)`.
- `CoarseSpace.powersetEquiv`: direct-image equivalence `Set X ≃ Set Y` induced by `e : X ≃ Y`.

**Main results**

- `CoarseSpace.isCoarseEmbedding_iff_isBornologous_and_isEffectivelyProper`, `CoarseSpace.isAsymorphicEmbedding_iff_range_isAsymorphism`, `CoarseSpace.isAsymorphism_iff_bijective_isCoarseEquiv`.
- `CoarseSpace.powerExpRel_mono`, `CoarseSpace.isSymm_powerExpRel`, `CoarseSpace.isRefl_powerExpRel_iff`, `CoarseSpace.mem_powerExpRel_singleton_iff`, `CoarseSpace.powerExpRel_comp_subset`, `CoarseSpace.mem_powerExpRel_empty_left_iff`, `CoarseSpace.mem_powerExpRel_empty_right_iff`, `CoarseSpace.mem_powerExpRel_coe_iff`.
- `CoarseSpace.isControlled_powerset_iff`, `CoarseSpace.IsBase.powerExpRel_image`, `CoarseSpace.isCoarseEmbedding_singleton_powerset`, `CoarseSpace.isCoarseEmbedding_hyperballean_coe_powerset`.
- `CoarseSpace.injective_image_iff`, `CoarseSpace.surjective_image_iff`, `CoarseSpace.bijective_image_iff`, `CoarseSpace.isBornologous_image_iff`, `CoarseSpace.isEffectivelyProper_image_iff`, `CoarseSpace.isCoarseEmbedding_image_iff`, `CoarseSpace.isAsymorphicEmbedding_image_iff`, `CoarseSpace.isAsymorphism_powersetEquiv_iff`, `CoarseSpace.isCoarselyClose_image_iff`, `CoarseSpace.isCoarselyDense_range_image_iff`, `CoarseSpace.isCoarseEquiv_image_iff`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for exponential coarse structures on full powersets, effectively proper maps, asymorphic embeddings, and image functoriality. (14 declarations; Dikranjan, Protasov, Protasova & Zava 2019)
- *theorem, close match* — Main theorems and characterizations for exponential coarse structures on full powersets, effectively proper maps, asymorphic embeddings, and image functoriality. (14 declarations; Protasov & Protasova 2018)

**Sources**: [Protasov & Banakh 2003](https://openalex.org/W636417682), *Ball structures and colorings of graphs and groups*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Zava 2019](https://doi.org/10.1016/j.topol.2019.106899), *Cowellpoweredness and closure operators in categories of coarse spaces*; [Dikranjan, Protasov, Protasova & Zava 2019](https://doi.org/10.4995/agt.2019.11645), *Balleans, hyperballeans and ideals*; [Protasov & Protasova 2018](https://doi.org/10.1007/s40879-018-0236-y), *On hyperballeans of bounded geometry*


### Quasi-Geodesic Boundary: Discrete Subsets, Metrizability, Geodesic Rays, and QI Invariance

`PaperLib.Topology.Coarse.QuasiGeodesicBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/QuasiGeodesicBoundary.lean) · 29 public theorems · 13 definitions · 1,132 lines

Develops the structural, metrizability, geodesic-ray, and quasi-isometric invariance theory of the quasi-geodesic compactification `Metric.QuasiGeodesicCompactification` and boundary `Metric.quasiGeodesicBoundary`:

1. **Discrete subset theorem**: geometrically slowly oscillating functions on a closed metric net `Y ⊆ X` extend to `X`, identifying `QuasiGeodesicCompactification ↥Y` with the closure of `qgUnit '' Y` and inducing `quasiGeodesicBoundary ↥Y ≃ₜ quasiGeodesicBoundary X` on proper spaces.
2. **Inverse-limit representation and metrizability**: on discrete proper `(k, k)`-integrally quasi-geodesic spaces, `quasiGeodesicBoundary X` is a continuous image of a countable inverse limit of finite discrete segment spaces, hence compact metrizable and exhausted by `Metric.qgRayLimit` of `(k, k)`-rays from any basepoint; via maximal `1`-separated nets, this transfers to `SecondCountableTopology` and `MetrizableSpace` for both `quasiGeodesicBoundary X` and `QuasiGeodesicCompactification X` on arbitrary proper integrally quasi-geodesic spaces, as well as ray surjectivity (`k + 2` bound) and isometric geodesic ray realization on proper geodesic spaces.
3. **Quasi-isometric functoriality and invariance**: continuous quasi-isometric embeddings induce continuous boundary maps `Metric.qgBoundaryMap` invariant under bounded perturbation, and any quasi-isometry `Metric.IsQuasiIsometric X Y` between proper metric spaces induces a boundary homeomorphism `Metric.qgBoundaryHomeomorphOfQuasiIsometry`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsGeometricallySlowlyOscillating.exists_restrict_eq_of_isClosed_net`, `qgCompactificationClosureHomeomorphOfIsClosedNet`, `coe_qgCompactificationClosureHomeomorphOfIsClosedNet_apply`, `qgCompactificationClosureHomeomorphOfIsClosedNet_def`, `qgCompactificationClosureHomeomorphOfIsClosedNet_qgUnit`, `quasiGeodesicBoundary_subset_closure_of_isClosed_net`, `qgBoundaryHomeomorphOfIsClosedNet`, `qgBoundaryHomeomorphOfIsClosedNet_def`, `coe_qgBoundaryHomeomorphOfIsClosedNet_apply`, `secondCountableTopology_quasiGeodesicBoundary_of_discrete_proper`, `metrizableSpace_quasiGeodesicBoundary_of_discrete_proper`, `qgRayLimit_surjective_of_discrete_proper`, `secondCountableTopology_quasiGeodesicBoundary`, `metrizableSpace_quasiGeodesicBoundary`, `metrizableSpace_quasiGeodesicCompactification`, `secondCountableTopology_quasiGeodesicCompactification`, `exists_isIntegralQuasiGeodesicRay_qgRayLimit_of_with`, `exists_isIntegralQuasiGeodesicRay_qgRayLimit`, `exists_isGeodesicRay_qgRayLimit`, `qgBoundaryMap`, `qgBoundaryMap_def`, `coe_qgBoundaryMap_apply`, `qgBoundaryMap_id`, `qgBoundaryMap_comp`, `qgBoundaryMap_qgRayLimit`, `qgCompactificationMap_eqOn_quasiGeodesicBoundary_of_dist_le`, `qgBoundaryMap_eq_of_dist_le`, `IsQuasiIsometry.qgBoundaryHomeomorph`, `IsQuasiIsometry.qgBoundaryHomeomorph_qgRayLimit`, `qgBoundaryHomeomorphOfQuasiIsometry`, `qgBoundaryHomeomorphOfQuasiIsometry_def`, `metrizableSpace_quasiGeodesicCompactification_real`, `exists_isGeodesicRay_qgRayLimit_real`, `nontrivial_quasiGeodesicBoundary_int`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for closed-net restriction, inverse-limit metrizability, quasi-geodesic ray exhaustion, and quasi-isometry invariance of the quasi-geodesic boundary. (12 declarations; Qing & Rafi 2022)
- *theorem, close match* — Main theorems and characterizations for closed-net restriction, inverse-limit metrizability, quasi-geodesic ray exhaustion, and quasi-isometry invariance of the quasi-geodesic boundary. (13 declarations; Dranishnikov, Keesling & Uspenskij 1998)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Cordes 2017](https://doi.org/10.4171/ggd/429), *Morse boundaries of proper geodesic metric spaces*; [Qing & Rafi 2022](https://doi.org/10.1016/j.aim.2022.108442), *Sublinearly Morse boundary I: CAT(0) spaces*; [Dranishnikov, Keesling & Uspenskij 1998](https://doi.org/10.1016/s0040-9383(97)00048-7), *On the Higson corona of uniformly contractible spaces*


### Quasi-Geodesic Boundaries of Products and the Euclidean Plane

`PaperLib.Topology.Coarse.QuasiGeodesicProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/QuasiGeodesicProduct.lean) · 38 public theorems · 7 definitions · 1,057 lines

This module proves that the quasi-geodesic boundary of the product of two unbounded proper integrally quasi-geodesic metric spaces is a single point, and specializes this result to $L^p$ products and the Euclidean plane $\mathbb{R}^2$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_isIntegralQuasiGeodesicRay_of_isIntegrallyQuasiGeodesicWith`, `exists_isIntegralQuasiGeodesicRay`, `nonempty_quasiGeodesicBoundary_of_not_isBounded`, `PosInt`, `posIntRay`, `posIntRay_def`, `posIntRay_apply`, `isIntegralQuasiGeodesicRay_posIntRay`, `mem_qgCone_posIntRay`, `eq_qgRayLimit_posIntRay_of_mem_quasiGeodesicBoundary`, `subsingleton_quasiGeodesicBoundary_posIntProd`, `nonempty_quasiGeodesicBoundary_posIntProd`, `natCard_quasiGeodesicBoundary_posIntProd`, `isIntegralQuasiGeodesicRay_withLp_one_horiz`, `isIntegralQuasiGeodesicRay_withLp_one_vert`, `qgRayLimit_withLp_one_horiz_eq_vert`, `subsingleton_quasiGeodesicBoundary_withLp_one_prod`, `nonempty_quasiGeodesicBoundary_withLp_one_prod`, `natCard_quasiGeodesicBoundary_withLp_one_prod`, `qgBoundaryHomeomorphOfHomeomorph`, `qgBoundaryHomeomorphOfHomeomorph_def`, `coe_qgBoundaryHomeomorphOfHomeomorph_apply`, `coe_qgBoundaryHomeomorphOfHomeomorph_symm_apply`, `properSpace_withLp_prod`, `withLpProdHomeomorph`, `withLpProdHomeomorph_def`, `withLpProdHomeomorph_apply`, `withLpProdHomeomorph_symm_apply`, `biLipschitzWith_withLpProdHomeomorph`, `qgBoundaryWithLpProdHomeomorph`, `qgBoundaryWithLpProdHomeomorph_def`, `subsingleton_quasiGeodesicBoundary_withLp_prod`, `nonempty_quasiGeodesicBoundary_withLp_prod`, `natCard_quasiGeodesicBoundary_withLp_prod`, `subsingleton_quasiGeodesicBoundary_withLp_two_prod`, `nonempty_quasiGeodesicBoundary_withLp_two_prod`, `natCard_quasiGeodesicBoundary_withLp_two_prod`, `euclideanSpaceFinTwoEquivWithLpTwo`, `euclideanSpaceFinTwoEquivWithLpTwo_def`, `euclideanSpaceFinTwoEquivWithLpTwo_apply` …

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for triviality (single-point collapse) of the quasi-geodesic boundary of products of unbounded proper quasi-geodesic spaces and ℝ². (14 declarations; Qing & Rafi 2022)
- *theorem, close match* — Main theorems and characterizations for triviality (single-point collapse) of the quasi-geodesic boundary of products of unbounded proper quasi-geodesic spaces and ℝ². (14 declarations; Dranishnikov, Keesling & Uspenskij 1998)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Cordes 2017](https://doi.org/10.4171/ggd/429), *Morse boundaries of proper geodesic metric spaces*; [Qing & Rafi 2022](https://doi.org/10.1016/j.aim.2022.108442), *Sublinearly Morse boundary I: CAT(0) spaces*; [Dranishnikov, Keesling & Uspenskij 1998](https://doi.org/10.1016/s0040-9383(97)00048-7), *On the Higson corona of uniformly contractible spaces*


### Mapping-Sum Coarse Structures, Roe and Structure $C^*$-Algebras, and Spectral Chopping

`PaperLib.Topology.Coarse.RoeStructureAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/RoeStructureAlgebra.lean) · 47 public theorems · 25 definitions · 898 lines

Reusable operator-algebraic coarse geometry infrastructure in `CoarseSpace`, proved unconditionally under standard Lean axioms:

1. **Pullback bornotopy invariance & mapping-sum coarse structures** (`PaperLib.CoarseSpace.IsCoarselyClose.comap_eq`, `PaperLib.CoarseSpace.disjointUnionCoarse`, `PaperLib.CoarseSpace.disjointUnionCoarse_eq_of_isCoarselyClose`, `PaperLib.CoarseSpace.isCoarseEquiv_inr_disjointUnionCoarse`, `PaperLib.CoarseSpace.isBornologous_inl_disjointUnionCoarse`).
2. **Equivariant coarse $(X, \Gamma)$-modules and operator predicates** (`PaperLib.CoarseSpace.EquivariantCoarseModule`, `.IsNondegenerate`, `.IsAmple`, `PaperLib.CoarseSpace.operatorSupport`, `PaperLib.CoarseSpace.HasControlledSupport`, `PaperLib.CoarseSpace.IsPseudoLocalOp`, `PaperLib.CoarseSpace.IsLocallyCompactModOp`, `PaperLib.CoarseSpace.IsEquivariantOp`).
3. **Structure $C^*$-algebra $D^*(M)$, Roe ideal $C^*(M)$, quotient $Q^*(M)$, and short exactness** (`PaperLib.CoarseSpace.structureStarSubalgebra`, `PaperLib.CoarseSpace.StructureAlgebra`, `PaperLib.CoarseSpace.roeIdeal`, `PaperLib.CoarseSpace.RoeModAlgebra`, `PaperLib.CoarseSpace.StructureQuotient`, `PaperLib.CoarseSpace.roeInclusion`, `PaperLib.CoarseSpace.structureQuotientMk`, `PaperLib.CoarseSpace.roe_structure_shortExact`).
4. **Chopping functions and unbounded spectral chopping** (`PaperLib.CoarseSpace.IsChoppingFunction`, `PaperLib.CoarseSpace.isChoppingFunction_realSignedRatio`, `PaperLib.CoarseSpace.choppedOperator`, `PaperLib.CoarseSpace.isSelfAdjoint_choppedOperator`, `PaperLib.CoarseSpace.IsAnalyticallyControlled`, `PaperLib.CoarseSpace.IsAnalyticallyControlled.quotient_sq_eq_one`, `PaperLib.CoarseSpace.nontrivial_structureAlgebra`).

**Main definitions**

- `PaperLib.CoarseSpace.disjointUnionCoarse`, `PaperLib.CoarseSpace.smulBCF`, `PaperLib.CoarseSpace.EquivariantCoarseModule`, `.IsNondegenerate`, `.IsAmple`
- `PaperLib.CoarseSpace.operatorSupport`, `PaperLib.CoarseSpace.HasControlledSupport`, `PaperLib.CoarseSpace.IsPseudoLocalOp`, `PaperLib.CoarseSpace.IsLocallyCompactModOp`, `PaperLib.CoarseSpace.IsEquivariantOp`
- `PaperLib.CoarseSpace.structureStarSubalgebra`, `PaperLib.CoarseSpace.StructureAlgebra`, `PaperLib.CoarseSpace.roeIdeal`, `PaperLib.CoarseSpace.RoeModAlgebra`, `PaperLib.CoarseSpace.StructureQuotient`, `PaperLib.CoarseSpace.roeInclusion`, `PaperLib.CoarseSpace.structureQuotientMk`, `PaperLib.CoarseSpace.structureQuotientUnitalMk`
- `PaperLib.CoarseSpace.IsChoppingFunction`, `PaperLib.CoarseSpace.IsChoppingFunction.toBoundedBorelFunction`, `PaperLib.CoarseSpace.choppedOperator`, `PaperLib.CoarseSpace.IsAnalyticallyControlled`

**Main results**

- `PaperLib.CoarseSpace.IsCoarselyClose.comap_eq`, `PaperLib.CoarseSpace.disjointUnionCoarse_eq_of_isCoarselyClose`, `PaperLib.CoarseSpace.isCoarseEquiv_inr_disjointUnionCoarse`, `PaperLib.CoarseSpace.isBornologous_inl_disjointUnionCoarse`
- `PaperLib.CoarseSpace.hasControlledSupport_one`, `PaperLib.CoarseSpace.IsPseudoLocalOp.mul`, `PaperLib.CoarseSpace.IsPseudoLocalOp.of_star`, `PaperLib.CoarseSpace.isClosed_setOf_isPseudoLocalOp`, `PaperLib.CoarseSpace.IsLocallyCompactModOp.mul_left_of_isPseudoLocalOp`, `PaperLib.CoarseSpace.IsLocallyCompactModOp.mul_right_of_isPseudoLocalOp`
- `PaperLib.CoarseSpace.StructureAlgebra.isPseudoLocalOp`, `PaperLib.CoarseSpace.StructureAlgebra.isEquivariantOp`, `PaperLib.CoarseSpace.RoeModAlgebra.isLocallyCompactModOp`, `PaperLib.CoarseSpace.RoeModAlgebra.isEquivariantOp`, `PaperLib.CoarseSpace.roe_structure_shortExact`, `PaperLib.CoarseSpace.nontrivial_structureAlgebra`
- `PaperLib.CoarseSpace.IsChoppingFunction.tendsto_atBot`, `PaperLib.CoarseSpace.isChoppingFunction_realSignedRatio`, `PaperLib.CoarseSpace.isSelfAdjoint_choppedOperator`, `PaperLib.CoarseSpace.IsAnalyticallyControlled.quotient_sq_eq_one`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for equivariant coarse modules, controlled-propagation and locally compact operators, and Roe and structure C*-algebras. (14 declarations; Yu 1998)
- *theorem, close match* — Main theorems and characterizations for equivariant coarse modules, controlled-propagation and locally compact operators, and Roe and structure C*-algebras. (14 declarations; Roe 1993)

**Sources**: [Higson & Roe 2000](https://openalex.org/W621245321), *Analytic K-homology*; [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Roe 1993](https://doi.org/10.1090/memo/0497), *Coarse cohomology and index theory on complete Riemannian manifolds*; [Yu 1998](https://doi.org/10.2307/121011), *The Novikov Conjecture for Groups with Finite Asymptotic Dimension*


### Sublinearly Slowly Oscillating Functions and Sublinear Ray Tracking

`PaperLib.Topology.Coarse.SublinearSlowlyOscillating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/SublinearSlowlyOscillating.lean) · 111 public theorems · 15 definitions · 1,145 lines

Develops sublinear scaling functions `Metric.SublinearFunction`, $\kappa$-slowly oscillating and sublinearly slowly oscillating bounded continuous functions, their norm-closed $C^*$-subalgebras containing the coarse vanishing ideal, the concave equivalence between radial and parametric ray tracking (`Metric.kappaTracks_iff_kappaTracksParam_of_isConcaveIncreasing`), and concrete witnesses via `Metric.SublinearFunction.sqrt` and `CoarseSpace.realSignedRatioComplex`.

**Main definitions**

- `Metric.SublinearFunction`: sublinear scaling functions $\kappa : \mathbb{R} \to \mathbb{R}$ with $\kappa(t) \ge 1$ on $[0, \infty)$ and $\kappa(t)/t \to 0$, together with `constOne`, `scaleMaxOne`, `scale`, `sqrt`, and `IsConcaveIncreasing`.
- `Metric.HasKappaVariation`, `Metric.HasSublinearVariation`, `Metric.IsKappaSlowlyOscillating`, `Metric.IsSublinearlySlowlyOscillating`: $\kappa$-variation and sublinear variation predicates.
- `Metric.kappaQGStarSubalgebra`, `Metric.sublinearQGStarSubalgebra`: norm-closed unital $C^*$-subalgebras of geometrically and $\kappa$- (resp. sublinearly) slowly oscillating functions.
- `Metric.KappaTracks`, `Metric.KappaTracksParam`, `Metric.SublinearlyTracks`: radial $\kappa$-tracking, parametric $\kappa$-tracking, and sublinear ray tracking relations.

**Main results**

- `Metric.SublinearFunction.IsConcaveIncreasing.map_mul_le`: submultiplicative scaling $\kappa(\lambda t) \le \lambda \kappa(t)$ for concave increasing sublinear functions.
- `Metric.SublinearFunction.isConcaveIncreasing_sqrt`: `Metric.SublinearFunction.sqrt` is concave increasing.
- `Metric.HasKappaVariation.hasVanishingVariation`, `Metric.hasKappaVariation_constOne_iff_hasVanishingVariation`, algebraic and uniform closure theorems, and `Metric.coarseVanishingIdeal_subset_sublinearQGStarSubalgebra`.
- `Metric.kappaTracks_iff_kappaTracksParam_of_isConcaveIncreasing`: equivalence of radial and parametric $\kappa$-tracking along integral quasi-geodesic rays for concave increasing $\kappa$.
- `Metric.realSignedRatioComplex_mem_sublinearQGStarSubalgebra` and `Metric.not_isSublinearlySlowlyOscillating_boundedSin`: concrete separation and non-membership witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for sublinear scaling functions, κ-slowly oscillating C*-subalgebras, and concave parametric ray tracking. (14 declarations; Cordes 2017)
- *theorem, close match* — Main theorems and characterizations for sublinear scaling functions, κ-slowly oscillating C*-subalgebras, and concave parametric ray tracking. (14 declarations; Qing & Rafi 2022)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Qing & Rafi 2022](https://doi.org/10.1016/j.aim.2022.108442), *Sublinearly Morse boundary I: CAT(0) spaces*; [Cordes 2017](https://doi.org/10.4171/ggd/429), *Morse boundaries of proper geodesic metric spaces*


### Transfinite Asymptotic Dimension and Complementary-Finite Asymptotic Dimension

`PaperLib.Topology.Coarse.TransfiniteDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/TransfiniteDimension.lean) · 105 public theorems · 15 definitions · 1,430 lines

This module develops transfinite extensions of Gromov's asymptotic dimension on pseudometric spaces: Radul's Borst-rank transfinite asymptotic dimension `Metric.trasdim` (together with subset and dyadic-scale variants `Metric.trasdimSet`, `Metric.trasdimFamilySet`, `Metric.trasdimTwoFamilySet`), Wu--Zhu's complementary-finite asymptotic dimension `Metric.coasdim` (`Metric.HasCoasdimLESet`, `Metric.HasCoasdimLE`, `Metric.coasdimSet`), the comparison `Metric.trasdim_le_coasdim`, the Bell--Dranishnikov separated-union criterion `CoarseSpace.hasAsymptoticDimLE_of_separated_union`, the Zhu--Wu bounded-defect integer-lattice coloring lemma `Metric.exists_bounded_defect_int_coloring`, and concrete dimension evaluations on `ℝ`, `ℤ`, `Fin d → ℤ`, `Fin d → ℝ`, `EuclideanSpace ℝ (Fin d)`, and bounded spaces.

**Main declarations**

- `Ordinal.limitPart`, `Ordinal.natPart`, `Ordinal.limitPart_add_natPart`, `Ordinal.isSuccPrelimit_limitPart`, `Ordinal.limitPart_eq_zero_or_isSuccLimit`, `Ordinal.natPart_eq_zero_iff`, `Ordinal.lt_omega0_iff_limitPart_eq_zero`, `Ordinal.omega0_le_iff_isSuccLimit_limitPart`: canonical decomposition $\xi = \lambda(\xi) + n(\xi)$ in `Ordinal.{0}`.
- `Metric.trasdimFamilySet`, `Metric.trasdimTwoFamilySet`, `Metric.trasdimFamily`, `Metric.trasdimTwoFamily`, `Metric.trasdimSet`, `Metric.trasdim`: Radul's transfinite asymptotic dimension via `Borst.ord`, including inclusiveness, dyadic-scale equivalence (`Metric.ord_trasdimFamilySet_eq_trasdimTwoFamilySet`), subspace coincidence, and isometric monotonicity.
- `Metric.HasCoasdimLESet`, `Metric.HasCoasdimLE`, `Metric.coasdimSet`, `Metric.coasdim`: Wu--Zhu's complementary-finite asymptotic dimension in `WithBot (WithTop Ordinal.{0})`, Galois characterizations, agreement with `CoarseSpace.asymptoticDim` on finite ordinals, isometric and subspace permanence, and the finite union formula `Metric.coasdimSet_union`.
- `Borst.ord_le_add_nat_of_forall_deriv_lt`, `Metric.HasCoasdimLESet.trasdimSet_le`, `Metric.HasCoasdimLE.trasdim_le`, `Metric.trasdimSet_le_coasdimSet`, `Metric.trasdim_le_coasdim`: the fundamental comparison $\mathrm{trasdim}(X) \le \mathrm{coasdim}(X)$.
- `CoarseSpace.hasAsymptoticDimLE_of_separated_union`, `Metric.hasCoasdimLE_of_separated_union`, `Metric.exists_bounded_defect_int_coloring`, `Metric.exists_pow_bounded_defect_int_coloring`: Bell--Dranishnikov's separated-union theorem and Zhu--Wu's bounded-defect coloring lemma.
- Concrete witnesses: `Metric.trasdim_of_isEmpty`, `Metric.coasdim_of_isEmpty`, `Metric.trasdim_of_boundedSpace`, `Metric.coasdim_of_boundedSpace`, `Metric.coasdim_real`, `Metric.coasdim_int`, `Metric.coasdim_pi_int`, `Metric.coasdim_pi_real`, `Metric.coasdim_euclideanSpace`, `Metric.trasdim_real`, `Metric.trasdim_int`, `Metric.not_hasCoasdimLE_zero_real`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Radul's transfinite asymptotic dimension and Wu-Zhu's complementary-finite asymptotic dimension on metric spaces. (14 declarations; Wu & Zhu 2018)
- *theorem, close match* — Main theorems and characterizations for Radul's transfinite asymptotic dimension and Wu-Zhu's complementary-finite asymptotic dimension on metric spaces. (14 declarations; Borst 1988)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Radul 2010](https://doi.org/10.1016/j.topol.2010.06.011), *On transfinite extension of asymptotic dimension*; [Wu & Zhu 2018](https://doi.org/10.1016/j.topol.2018.02.001), *Classification of metric spaces with infinite asymptotic dimension*; [Borst 1988](https://doi.org/10.4064/fm-130-1-1-25), *Classification of weakly infinite-dimensional spaces. Part I: A transfinite extension of the covering dimension*


### Brodskiy--Higes Assouad--Nagata Dimension Permanence for Rooted Tree-Glued Spaces

`PaperLib.Topology.Coarse.TreeGradedDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Coarse/TreeGradedDimension.lean) · 6 public theorems · 6 definitions · 799 lines

This module proves Brodskiy--Higes permanence of asymptotic Assouad--Nagata dimension (`Metric.HasAsymptoticAssouadNagataDimLE`, `Metric.asymptoticAssouadNagataDim`) for arbitrary rooted tree-glued metric spaces `Metric.TreeGluedSpace D`, with **no lower bound** on gluing edge lengths.

**Main declarations**

- `Metric.IsQuasiIsometricEmbedding.hasMetricColoring_preimage`: pullback of a metric coloring along a quasi-isometric embedding.
- `Metric.TreeGluedSpace.hasAsymptoticAssouadNagataDimLE_of_uniform`: Brodskiy--Higes permanence giving `HasAsymptoticAssouadNagataDimLE (2 * n + 3) (TreeGluedSpace D)` from uniform affine `(n + 1)`-metric colorings on all pieces `D.X i`.
- `Metric.TreeGluedSpace.hasAsymptoticAssouadNagataDimLE_of_uniform_cover`: uniform scale-multiplicity cover form giving `HasAsymptoticAssouadNagataDimLE (2 * n + 3)`.
- `Metric.TreeGluedSpace.asymptoticAssouadNagataDim_lt_top_of_uniform`: finiteness of `asymptoticAssouadNagataDim (TreeGluedSpace D)` under uniform `HasAsymptoticAssouadNagataDimLE` bounds across all pieces.
- `Metric.TreeGluedSpace.asymptoticAssouadNagataDim_lt_top_of_uniform_qi_finite`: finiteness of `asymptoticAssouadNagataDim (TreeGluedSpace D)` when every piece uniformly quasi-isometrically embeds into one of finitely many model spaces of finite asymptotic Assouad--Nagata dimension.
- `Metric.asymptoticAssouadNagataDim_twoRealGluing_lt_top`: concrete `[Nontrivial]` witness on `TreeGluedSpace twoRealGluing`.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for permanence of asymptotic Assouad-Nagata dimension for rooted tree-glued metric spaces via annular metric colorings. (2 declarations; Brodskiy, Dydak, Levin & Mitra 2008)
- *theorem, close match* — Main theorems and characterizations for permanence of asymptotic Assouad-Nagata dimension for rooted tree-glued metric spaces via annular metric colorings. (2 declarations; Bell & Dranishnikov 2004)
- *theorem, close match* — Main theorems and characterizations for permanence of asymptotic Assouad-Nagata dimension for rooted tree-glued metric spaces via annular metric colorings. (2 declarations; Druţu & Sapir 2005)

**Sources**: [Roe 2003](https://doi.org/10.1090/ulect/031), *Lectures on Coarse Geometry*; [Nowak & Yu 2012](https://doi.org/10.4171/112), *Large Scale Geometry*; [Brodskiy, Dydak, Levin & Mitra 2008](https://doi.org/10.1112/jlms/jdn005), *A Hurewicz theorem for the Assouad-Nagata dimension*; [Bell & Dranishnikov 2004](https://doi.org/10.1023/b:geom.0000013843.53884.77), *On Asymptotic Dimension of Groups Acting on Trees*; [Druţu & Sapir 2005](https://doi.org/10.1016/j.top.2005.03.003), *Tree-graded spaces and asymptotic cones of groups*


