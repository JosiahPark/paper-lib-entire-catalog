# Singular Homology

Area `PaperLib.AlgebraicTopology.SingularHomology` of DeepMind's PaperLib: 16 modules, 473 public theorems, 176 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CWUniqueness/CharacteristicMap` | 6 | Characteristic Pair Maps and Sphere CW Models in Extraordinary Homology |
| `CWUniqueness/Comparison` | 17 | Eilenberg–Steenrod Comparison and Uniqueness on Relative CW Complexes |
| `CWUniqueness/DiskShifting` | 7 | Empty-Space Vanishing and Disk–Sphere Dimension Shifting in Homology Pretheories |
| `ChainUniversalCoefficient` | 31 | The Universal Coefficient Theorem for Chain Complexes |
| `EilenbergSteenrod` | 42 | Eilenberg–Steenrod Axioms, Pretheory Consequences, and Shifted Extraordinary Witnesses |
| `LefschetzFixedPoint` | 17 | The Polyhedral and Triangulable Lefschetz Fixed-Point Theorem and Rational Witnesses |
| `LefschetzNumber` | 34 | The Homological Lefschetz Number, Structural Laws, and Cellular Hopf Trace Formula |
| `MappingCone` | 67 | Topological Mapping Cones and Unreduced Cones |
| `PuppeSequence` | 49 | Puppe Mapping-Cone Exact Sequence and Homology Equivalence Criterion |
| `SphereDegree/Applications` | 33 | Algebraic Mapping Degree on Spheres: Orthogonal Parity, Coincidence, and Hairy Ball Theorems |
| `SphereDegree/Basic` | 22 | Algebraic Mapping Degree on Spheres: Definition and Core Structural Laws |
| `SphereDegree/CoeffChange` | 8 | Algebraic Mapping Degree on Spheres: Generator Action and Coefficient Change |
| `Suspension` | 67 | Unreduced Topological Suspensions and the Mayer--Vietoris Suspension Isomorphism |
| `UniversalCoefficient` | 21 | The Universal Coefficient Theorem for Singular Homology |
| `UniversalCoefficientTorsion` | 14 | Universal Coefficient Scalar Extension, Field Dimension Formula, and Torsion Witnesses |
| `WedgeSum` | 38 | Retract Splitting and Good Wedge-Sum Additivity in Singular Homology |

### Characteristic Pair Maps and Sphere CW Models in Extraordinary Homology

`PaperLib.AlgebraicTopology.SingularHomology.CWUniqueness.CharacteristicMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/CWUniqueness/CharacteristicMap.lean) · 6 public theorems · 21 definitions · 525 lines

This module builds universe-polymorphic closed-ball/sphere and disjoint-union disk pair models, proves that the characteristic pair map `TauCeti.characteristicPairMap C m` of any relative CW complex in a Hausdorff space induces an isomorphism on relative homology in every homotopy-invariant excisive homology pretheory, and sets up the two-cell CW presentation of the `(m + 1)`-sphere used in disk–sphere dimension shifting.

**Main declarations**

- `TauCeti.closedBallSpherePair`, `TauCeti.closedBallSpherePairZero`, `TauCeti.diskBoundaryPairToClosedBallSphere`, `TauCeti.diskBoundaryPairIsoClosedBallSphere`, `TauCeti.diskBoundaryPairIsoClosedBallSphereZero`: closed-ball/sphere topological pairs and canonical pair isomorphisms from `TauCeti.diskBoundaryPair d`.
- `TauCeti.sigmaToSigmaDiskPair`, `TauCeti.sigmaDiskPairIsoSigma`, `TauCeti.sigmaUniquePairIso`: disjoint-union identifications for `TauCeti.sigmaDiskPair J d` and singleton-indexed pair coproducts.
- `TauCeti.isIso_Hₚ_map_skeletonPairToNeighborhood`, `TauCeti.isIso_Hₚ_map_characteristicPairMap`: invertibility of the radial neighborhood thickening and the characteristic pair map `TauCeti.characteristicPairMap C m` in every homotopy-invariant excisive homology pretheory.
- `TauCeti.sphereCWAmbient`, `TauCeti.sphereCWSet`, `TauCeti.instCWComplexSphereCWSet`, `TauCeti.instUniqueCellSphereCWSet`, `TauCeti.sphereCWSet_skeletonLT_bot`, `TauCeti.instSubsingletonSphereCWSkeletonSnd`, `TauCeti.instNonemptySphereCWSkeletonSnd`, `TauCeti.sphereCWSkeletonFstIso`: universe-polymorphic CW-complex presentation of the `(m + 1)`-sphere with one `0`-cell pole and one `(m + 1)`-cell, together with the skeletal identification `(S^{m+1})^{(m+1)} ≅ TopCat.diskBoundary (m + 2)`.

**Literature-linked results**

- *theorem, close match* — Excision and homotopy-invariance proof that relative CW characteristic pair maps induce isomorphisms in any homology pretheory. (2 declarations; Eilenberg & Steenrod 1952)

**Sources**: [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Eilenberg–Steenrod Comparison and Uniqueness on Relative CW Complexes

`PaperLib.AlgebraicTopology.SingularHomology.CWUniqueness.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/CWUniqueness/Comparison.lean) · 17 public theorems · 0 definitions · 485 lines

This module proves the Eilenberg–Steenrod comparison and uniqueness theorems for morphisms `Φ : HP ⟶ HP'` between ordinary Eilenberg–Steenrod homology theories inducing an isomorphism on `H_0(pt)`: first via five-lemma propagation on pairs and triples, then inductively on Euclidean disk–boundary and closed-ball/sphere pairs, arbitrary disjoint unions of disks, consecutive and base-relative skeletal pairs, finite-dimensional relative CW complexes, spaces of finite CW type, and arbitrary Hausdorff CW complexes whose sequential skeletal colimit is preserved by both theories.

**Main declarations**

- `TopPair.HomologyPretheory.isIso_homₚ_iff_isIso_hom_of_isEmpty`, `TopPair.HomologyPretheory.isIso_homₚ_of_isIso_hom`, `TopPair.HomologyPretheory.isIso_hom_fst_of_isIso_hom_snd_of_isIso_homₚ`, `TopPair.HomologyPretheory.isIso_homₚ_totalPair_of_triple`: empty-subspace transfer and five-lemma comparison theorems for pairs and triples.
- `TopPair.HomologyPretheory.isIso_hom_pUnit`, `TopPair.HomologyPretheory.isIso_hom_of_contractibleSpace`, `TopPair.HomologyPretheory.isIso_homₚ_diskBoundaryPair`, `TopPair.HomologyPretheory.isIso_homₚ_closedBallSpherePair`, `TopPair.HomologyPretheory.isIso_homₚ_closedBallSpherePairZero`: Eilenberg–Steenrod comparison on points, contractible spaces, and disk–boundary / closed-ball–sphere pairs.
- `TopPair.HomologyPretheory.isIso_homₚ_sigmaDiskPair`, `TopPair.HomologyPretheory.isIso_homₚ_skeletonPair`, `TopPair.HomologyPretheory.isIso_homₚ_skeletonBasePair`, `TopPair.HomologyPretheory.isIso_homₚ_complexBasePair_of_exists_isEmpty_cell`, `TopPair.HomologyPretheory.isIso_homₚ_complexBasePair`, `TopPair.HomologyPretheory.isIso_hom_cwComplex_of_finiteDimensional`, `TopPair.HomologyPretheory.isIso_hom_of_finiteCWType`, `TopPair.HomologyPretheory.isIso_hom_cwComplex_of_preservesColimit`: Eilenberg–Steenrod uniqueness across disjoint unions of disks, skeletal pairs, finite-dimensional relative CW complexes, spaces of finite CW type, and colimit-preserving Hausdorff CW complexes.

**Literature-linked results**

- *theorem, exact match* — Eilenberg-Steenrod uniqueness and comparison theorem for natural transformations of ordinary homology theories on CW complexes. (8 declarations; Eilenberg & Steenrod 1952)

**Sources**: [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### Empty-Space Vanishing and Disk–Sphere Dimension Shifting in Homology Pretheories

`PaperLib.AlgebraicTopology.SingularHomology.CWUniqueness.DiskShifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/CWUniqueness/DiskShifting.lean) · 7 public theorems · 9 definitions · 492 lines

This module proves that absolute homology vanishes on empty spaces in every additive homology pretheory, establishes the `0`-sphere binary-biproduct identification used in both dimension shifting and Eilenberg–Steenrod comparison, and proves dimension shifting on Euclidean disk–boundary pairs `TauCeti.diskBoundaryPair d` and closed-ball/sphere pairs `TauCeti.closedBallSpherePair d` and `TauCeti.closedBallSpherePairZero d`.

**Main declarations**

- `TopPair.HomologyPretheory.isZero_H_of_isEmpty`: vanishing of absolute homology of any empty space in an additive homology pretheory valued in a preadditive category.
- `TopPair.HomologyPretheory.diskBoundaryOneIso`, `TopPair.HomologyPretheory.sigmaBoolObjIsoBiprod`, `TopPair.HomologyPretheory.sigmaBoolObjIsoBiprod_naturality`: identification of the `0`-sphere `TopCat.diskBoundary 1` with `Σ _ : ULift Bool, PUnit` and natural binary-biproduct splitting for coproduct-preserving functors on `TopCat`.
- `TopPair.HomologyPretheory.isZero_Hₚ_diskBoundaryPair_of_ne`, `TopPair.HomologyPretheory.HₚDiskBoundaryPairIso`, `TopPair.HomologyPretheory.isZero_Hₚ_closedBallSpherePair_of_ne`, `TopPair.HomologyPretheory.HₚClosedBallSpherePairIso`, `TopPair.HomologyPretheory.isZero_Hₚ_closedBallSpherePairZero_of_ne`, `TopPair.HomologyPretheory.HₚClosedBallSpherePairZeroIso`: vanishing of relative homology of `(D^d, S^{d-1})` for `k ≠ d` and canonical isomorphism with `(HP.H 0).obj (TopCat.of PUnit)` in degree `d`.

**Literature-linked results**

- *theorem, exact match* — Vanishing of homology on the empty space and vanishing of H_k(D^d, S^{d-1}) for k != d from the Eilenberg-Steenrod axioms. (3 declarations; Eilenberg & Steenrod 1952)

**Sources**: [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### The Universal Coefficient Theorem for Chain Complexes

`PaperLib.AlgebraicTopology.SingularHomology.ChainUniversalCoefficient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/ChainUniversalCoefficient.lean) · 31 public theorems · 18 definitions · 875 lines

For a nonnegatively graded chain complex `K` of modules over a commutative ring `k` and a `k`-module `M`, the degreewise tensor complex `((tensorRight M).mapHomologicalComplex (.down ℕ)).obj K` receives the **chain universal coefficient comparison map** `HomologicalComplex.chainUniversalCoefficientMap K M n : K.homology n ⊗ M ⟶ H_n(K ⊗_k M)` sending `[z] ⊗ m` to `[z ⊗ m]`.

**Main declarations**

- `HomologicalComplex.cyclesUniversalCoefficientMap`, `HomologicalComplex.chainUniversalCoefficientMap`: cycle-level and homology-level universal coefficient comparison maps `K.homology n ⊗ M ⟶ H_n(K ⊗_k M)`, with naturality in `K` and `M`.
- `HomologicalComplex.singleZeroTensorRightIso`, `HomologicalComplex.singleZeroHomologyTensorIso`, `HomologicalComplex.singleZeroHomologyTorIso`: canonical braided identifications comparing `M[0] ⊗ K`, its Künneth tensor source, and its Künneth `Tor_1` target with `K ⊗_k M`, `H_n(K) ⊗_k M`, and `Tor_1^k(M, H_m(K))`.
- `HomologicalComplex.chainUniversalCoefficientToTor`: the universal coefficient `Tor_1` morphism `H_{m+1}(K ⊗_k M) ⟶ Tor_1^k(M, H_m(K))`, with naturality in `K` and `M`.
- `HomologicalComplex.isIso_chainUniversalCoefficientMap_zero`, `HomologicalComplex.chainUniversalCoefficientZeroIso`: unconditional degree-zero isomorphism.
- `HomologicalComplex.chainUniversalCoefficientShortComplex`, `HomologicalComplex.chainUniversalCoefficientShortComplex_shortExact`, `HomologicalComplex.chainUniversalCoefficientShortComplexMap`: the short exact universal coefficient sequence and its functoriality in both arguments.
- `HomologicalComplex.chainUniversalCoefficientSplitting`, `HomologicalComplex.chainUniversalCoefficientBiprodIso`: splitting of the universal coefficient short exact sequence and the resulting binary biproduct isomorphism.
- `ModuleCat.algebraTensorRightObj`, `ModuleCat.algebraTorObj`: `S`-module structures on `A ⊗_k S` and `Tor_n^k(S, A)` for any commutative `k`-algebra `S`.

**Literature-linked results**

- *theorem, exact match* — Naturality, split monomorphism, and short exactness of the chain-complex Universal Coefficient sequence over hereditary rings. (3 declarations; Weibel 1994)

**Sources**: [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Eilenberg–Steenrod Axioms, Pretheory Consequences, and Shifted Extraordinary Witnesses

`PaperLib.AlgebraicTopology.SingularHomology.EilenbergSteenrod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/EilenbergSteenrod.lean) · 42 public theorems · 13 definitions · 904 lines

This module establishes the categorical excision axiom for relative singular homology along arbitrary excisive morphisms of topological pairs, completing the verification that `TopPair.singularHomologyPretheory` is an ordinary Eilenberg–Steenrod homology theory when coproducts in the coefficient category are exact. It also develops general homotopy-invariance and pair-additivity consequences for arbitrary homology pretheories and constructs degree-shifted extraordinary homology witnesses separating `IsExtraordinaryEilenbergSteenrod` from `IsEilenbergSteenrod`.

**Main declarations**

- `TopPair.IsExcisive.mem_range_map_of_fst_mem`, `TopPair.isExcisive_of_isClosed_compl`, `TopPair.isExcisive_excisionMap`, `TopPair.isExcisive_excisionMap_compl`, `TopPair.isExcisive_excisionMap_of_closure_subset`, `TopPair.isExcisive_excisionMap_of_isClosed_subset`: structural criteria for `TopPair.IsExcisive` and excisiveness of standard subset excision morphisms `TopPair.excisionMap`.
- `TopPair.isIso_singularHomologyMap_of_isExcisive`, `TopPair.instHasExcisionIsoSingularHomologyPretheory`, `TopPair.instIsExtraordinaryEilenbergSteenrodSingularHomologyPretheory`, `TopPair.instIsEilenbergSteenrodSingularHomologyPretheory`: relative singular homology maps along excisive pair embeddings are isomorphisms in every degree, making `TopPair.singularHomologyPretheory` an ordinary Eilenberg–Steenrod homology theory under `AB4`.
- `TopPair.Homotopy.ofIncl`, `TopPair.HomologyPretheory.map_H_eq_of_homotopy`, `TopPair.HomologyPretheory.map_H_ofHom_eq_of_homotopy`, `TopPair.HomologyPretheory.map_H_ofHom_eq_of_homotopic`, `TopPair.HomologyPretheory.HₚIsoOfHomotopy`, `TopPair.HomologyPretheory.isIso_Hₚ_map_of_homotopy`, `TopPair.HomologyPretheory.isoOfHomotopyEquiv`, `TopPair.HomologyPretheory.isIso_H_map_of_homotopyEquiv`, `TopPair.HomologyPretheory.isIso_H_terminal_of_contractibleSpace`, `TopPair.HomologyPretheory.isIso_H_pUnit_of_contractibleSpace`, `TopPair.HomologyPretheory.isoPUnitOfContractibleSpace`, `TopPair.HomologyPretheory.isZero_H_of_contractibleSpace`, `TopPair.isIso_j_of_isEmpty`, `TopPair.HomologyPretheory.isIso_hFstToHₚ_of_isEmpty`, `TopPair.HomologyPretheory.HₚIsoOfIsEmpty`: space and pair homotopy invariance, contractible-space comparison to a point, and empty-subspace comparison for arbitrary homology pretheories.
- `TopPair.HomologyPretheory.isIso_sigmaDesc_Hₚ`, `TopPair.HomologyPretheory.isColimitCofanHₚ`, `TopPair.HomologyPretheory.sigmaHₚIso`: additivity of relative homology on arbitrary disjoint unions `TopPair.sigma P` of topological pairs under `AB4`.
- `TopPair.nontrivial_singularHomologyPretheory_zero_pUnit`, `TopPair.shiftedSingularHomologyPretheory`, `TopPair.instIsExtraordinaryEilenbergSteenrodShiftedSingularHomologyPretheory`, `TopPair.nontrivial_shiftedSingularHomologyPretheory_one_pUnit`, `TopPair.not_hasDimensionAxiom_shiftedSingularHomologyPretheory`, `TopPair.not_isEilenbergSteenrod_shiftedSingularHomologyPretheory`: positive and negative `[Nontrivial]` witnesses for `IsEilenbergSteenrod` versus `IsExtraordinaryEilenbergSteenrod`.

**Literature-linked results**

- *theorem, exact match* — Verification of the excision and Eilenberg-Steenrod axioms for singular homology and separation from extraordinary homology theories. (5 declarations; Eilenberg & Steenrod 1952)

**Sources**: [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### The Polyhedral and Triangulable Lefschetz Fixed-Point Theorem and Rational Witnesses

`PaperLib.AlgebraicTopology.SingularHomology.LefschetzFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/LefschetzFixedPoint.lean) · 17 public theorems · 0 definitions · 772 lines

Using the homological Lefschetz number (`TauCeti.lefschetzNumber`), the cellular Hopf trace formula, and the local-degree cell-disjointness vanishing criterion from `PaperLib.AlgebraicTopology.SingularHomology.LefschetzNumber`, this module establishes the Lefschetz fixed-point theorem on finite polyhedra, compact triangulable spaces, and their retracts, together with concrete rational positive and negative witnesses on disks and spheres:

1. **Edgewise subdivision cellularity and simplicial star approximation**: on any finite ordered abstract simplicial complex, the inverse edgewise subdivision homeomorphism preserves support cardinality bounds and is therefore cellular with respect to `realizationCWComplex`, while Lebesgue's number lemma on open vertex stars yields a simplicial approximation after sufficient edgewise subdivision together with a straight-line barycentric homotopy.
2. **Polyhedral, compact triangulable, and retract Lefschetz fixed-point theorems**: for any field `K`, any continuous self-map `g` with `lefschetzNumber K g ≠ 0` on a finite polyhedron `AbstractSimplicialComplex.Realization L`, on a compact triangulable space `Y`, or on a space of finite CW type that is a retract of a compact triangulable space admits a fixed point `g y = y`. In particular, every continuous self-map of a nonempty `K`-acyclic or contractible compact triangulable space (or retract thereof) has a fixed point.
3. **Rational witnesses (`K = ℚ`)**: positive witnesses `lefschetzNumber ℚ (.id S^2) = 2 ≠ 0` and `lefschetzNumber ℚ f = 1 ≠ 0` (yielding `∃ x, f x = x`) on `TopCat.disk n`, paired with fixed-point-free negative witnesses `lefschetzNumber ℚ (diskBoundaryNeg 3).hom = 0` on `S^2` and `lefschetzNumber ℚ (diskBoundaryNeg 2).hom = 0` on `S^1`.

**Main declarations**

- `TauCeti.exists_fixed_of_lefschetzNumber_ne_zero_realization`: polyhedral Lefschetz fixed-point theorem on `AbstractSimplicialComplex.Realization L` for finite complexes `L`.
- `TauCeti.exists_fixed_of_lefschetzNumber_ne_zero_of_isTriangulable`, `TauCeti.exists_fixed_of_lefschetzNumber_ne_zero_of_retract_isTriangulable`: Lefschetz fixed-point theorem on compact triangulable spaces and on finite-CW-type retracts of compact triangulable spaces.
- `TauCeti.exists_fixed_of_isZero_reducedSingularHomology_of_isTriangulable`, `TauCeti.exists_fixed_of_isZero_reducedSingularHomology_of_retract_isTriangulable`, `TauCeti.exists_fixed_of_contractibleSpace_of_isTriangulable`, `TauCeti.exists_fixed_of_contractibleSpace_of_retract_isTriangulable`: fixed-point corollaries for nonempty `K`-acyclic and contractible spaces.
- `TauCeti.isTriangulable_topCatDisk`, `TauCeti.isTriangulable_topCatSphere`, `TauCeti.lefschetzNumber_id_sphere_two_rat`, `TauCeti.lefschetzNumber_topCatDisk_rat`, `TauCeti.exists_fixed_topCatDisk`, `TauCeti.lefschetzNumber_diskBoundaryNeg_three_rat`, `TauCeti.lefschetzNumber_diskBoundaryNeg_two_rat`: triangulability and rational Lefschetz fixed-point vs. fixed-point-free witnesses.

**Literature-linked results**

- *theorem, exact match* — Lefschetz fixed-point theorem for finite polyhedra, compact triangulable spaces, and their retracts, plus Brouwer fixed-point corollary. (6 declarations; Lefschetz 1926)

**Sources**: [Lefschetz 1926](https://doi.org/10.1090/s0002-9947-1926-1501331-3), *Intersections and transformations of complexes and manifolds*; Hatcher 2002, *Algebraic topology*


### The Homological Lefschetz Number, Structural Laws, and Cellular Hopf Trace Formula

`PaperLib.AlgebraicTopology.SingularHomology.LefschetzNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/LefschetzNumber.lean) · 34 public theorems · 4 definitions · 966 lines

For a field `K` and a topological space `X` of finite CW type (`TauCeti.FiniteCWType X`), every singular homology vector space `H_i(X; K)` is finite-dimensional and vanishes for all sufficiently large `i`. Replacing dimensions in the singular Euler–Poincaré formula by linear traces of induced endomorphisms defines the homological Lefschetz number `TauCeti.lefschetzNumber K f : K` of any continuous self-map `f : C(X, X)`.

**Main declarations**

- `TauCeti.lefschetzNumber`: the `K`-valued homological Lefschetz number of `f : C(X, X)` on a space `X` of finite CW type.
- `TauCeti.lefschetzNumber_id`, `TauCeti.lefschetzNumber_eq_of_homotopy`, `TauCeti.lefschetzNumber_comp_comm`, `TauCeti.lefschetzNumber_eq_of_homotopyEquiv_comm`, `TauCeti.lefschetzNumber_prodMap`: Euler characteristic specialization, homotopy invariance, cyclic commutation, homotopy-equivalence conjugation, and Künneth multiplicativity.
- `TauCeti.lefschetzNumber_eq_one_of_isZero_reducedSingularHomology`, `TauCeti.lefschetzNumber_of_contractibleSpace`, `TauCeti.lefschetzNumber_const`, `TauCeti.lefschetzNumber_topCatSphere`: evaluations on `K`-acyclic spaces, contractible spaces, constant maps, and spheres `S^n` (`n ≥ 1`).
- `TauCeti.cellularMapCoeff`, `TauCeti.lefschetzNumber_eq_finsum_trace_cellularChainComplexMap`, `TauCeti.lefschetzNumber_eq_finsum_cellularMapCoeff`: cellular basis matrix entries and the cellular Hopf trace formula.
- `TauCeti.cellularMapCoeff_eq_zero_of_exists_mem_openCell_notMem`, `TauCeti.lefschetzNumber_eq_zero_of_forall_exists_mem_openCell_notMem`, `TauCeti.lefschetzNumber_eq_zero_of_forall_disjoint_openCell`, `TauCeti.lefschetzNumber_of_discreteTopology`: local-degree vanishing criterion and dimension-`0` fixed-point count.

**Literature-linked results**

- *theorem, exact match* — Structural laws of the Lefschetz number, the cellular Hopf trace formula, and cell-disjointness vanishing. (7 declarations; Hopf 1964)

**Sources**: [Lefschetz 1926](https://doi.org/10.1090/s0002-9947-1926-1501331-3), *Intersections and transformations of complexes and manifolds*; [Hopf 1964](https://doi.org/10.1007/978-3-662-25046-4_2), *Eine Verallgemeinerung der Euler-Poincaréschen Formel*; Hatcher 2002, *Algebraic topology*


### Topological Mapping Cones and Unreduced Cones

`PaperLib.AlgebraicTopology.SingularHomology.MappingCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/MappingCone.lean) · 67 public theorems · 21 definitions · 1,097 lines

Given a continuous map $f \colon X \to Y$, the mapping cone $\mathrm{C}_f$ is the quotient space obtained from $\{*\} \amalg (I \times X) \amalg Y$ by identifying $(0, x)$ with the cone apex $v_f$ and $(1, x)$ with $f(x)$ for every $x \in X$. Specializing $f$ to the identity map $\mathrm{id}_X \colon X \to X$ produces the unreduced cone $\mathrm{C}X$.

**Main declarations**

- `TauCeti.MappingCone`: the topological mapping cone $\mathrm{C}_f$ of $f \colon X \to Y$, with apex `TauCeti.MappingCone.apex`, cylinder coordinate map `TauCeti.MappingCone.mkCyl`, closed codomain inclusion `TauCeti.MappingCone.mkBase` (`TauCeti.MappingCone.isClosedEmbedding_mkBase`), universal property `TauCeti.MappingCone.lift`, cylinder collapse map `TauCeti.MappingCone.fromMappingCylinder` (`TauCeti.MappingCone.isQuotientMap_fromMappingCylinder`), and commutative-square functoriality `TauCeti.MappingCone.map`.
- `TauCeti.TopologicalCone`: the unreduced cone $\mathrm{C}X = \mathrm{C}_{\mathrm{id}_X}$, with apex `TauCeti.TopologicalCone.apex`, coordinate map `TauCeti.TopologicalCone.mkCone`, base inclusion `TauCeti.TopologicalCone.inclBase`, functorial map `TauCeti.TopologicalCone.map`, straight-line contraction `TauCeti.TopologicalCone.contractHomotopy`, and contractibility instance `TauCeti.TopologicalCone.contractibleSpace`.
- `TauCeti.isZero_reducedSingularHomology_topologicalCone`: vanishing of $\widetilde{H}_n(\mathrm{C}X; R)$ in all degrees $n \in \mathbb{N}$.
- `TauCeti.MappingCone.upperConeSet`, `TauCeti.MappingCone.isOpen_upperConeSet`, `TauCeti.MappingCone.exists_strong_deformation_retraction_upperConeSet`, `TauCeti.MappingCone.lowerClosedSet`, `TauCeti.MappingCone.isHomeomorph_fromMappingCylinder_compl_lowerClosedSet`: openness and strong deformation retraction of the half-open upper cone neighborhood $U_f$ onto $\{v_f\}$, and homeomorphism of $\mathrm{M}_f$ with $\mathrm{C}_f$ away from the closed lower cone $Z'_f$.

**Literature-linked results**

- *theorem, exact match* — Quotient topology and strong deformation retraction of the upper cone neighborhood onto the apex. (3 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Puppe Mapping-Cone Exact Sequence and Homology Equivalence Criterion

`PaperLib.AlgebraicTopology.SingularHomology.PuppeSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/PuppeSequence.lean) · 49 public theorems · 21 definitions · 1,138 lines

Collapsing the source face $A_f = \mathrm{range}(\mathrm{incl}_f)$ of the mapping cylinder $\mathrm{M}_f$ to the cone apex $v_f \in \mathrm{C}_f$ induces relative singular homology isomorphisms $H_n(\mathrm{M}_f, A_f; R) \xrightarrow{\sim} H_n(\mathrm{C}_f, \{v_f\}; R) \xleftarrow{\sim} \widetilde{H}_n(\mathrm{C}_f; R)$ in every degree $n \in \mathbb{N}$. Transporting the long exact sequence of the mapping cylinder pair $(\mathrm{M}_f, A_f)$ along the source homeomorphism $X \simeq_{\mathrm{t}} A_f$ and the deformation retraction $\mathrm{M}_f \simeq_{\mathrm{h}} Y$ produces the Puppe long exact homology sequence of a continuous map $f \colon X \to Y$ and characterizes homology isomorphisms by the $R$-acyclicity of $\mathrm{C}_f$.

**Main declarations**

- `TauCeti.MappingCone.contractibleSpace_upperConeSet`: contractibility of the half-open upper cone neighborhood $U_f \subseteq \mathrm{C}_f$.
- `TauCeti.MappingCylinder.inclHomeomorph_symm_incl`, `TauCeti.MappingCylinder.collarSet`, `TauCeti.MappingCylinder.isOpen_collarSet`, `TauCeti.MappingCylinder.mapsTo_range_incl_collarSet`, `TauCeti.MappingCylinder.collarRetract`, `TauCeti.MappingCylinder.collarHomotopy`, `TauCeti.MappingCylinder.lowerClosedSet`, `TauCeti.MappingCylinder.isClosed_lowerClosedSet`, `TauCeti.MappingCylinder.lowerClosedSet_subset_collarSet`, `TauCeti.MappingCylinder.isIso_interPairMap_complLowerClosed`, `TauCeti.MappingCylinder.map`, `TauCeti.MappingCylinder.mapsTo_map_range_incl`, `TauCeti.mappingCylinderSourcePairMap_comp`: shared topological collar thickening, excision pair isomorphism, and commutative-square functoriality for mapping cylinders.
- `TauCeti.mappingConeApexPair`, `TauCeti.mappingCylinderSourcePair`, `TauCeti.mappingConeFromCylinderPairMap`: the pairs $(\mathrm{C}_f, \{v_f\})$ and $(\mathrm{M}_f, A_f)$ and the cylinder collapse map of pairs between them.
- `TauCeti.isIso_reducedSingularHomologyι_comp_mappingConeApexPair_π`, `TauCeti.mappingConeReducedToRelIso`, `TauCeti.mappingConeReducedToRelIso_hom_naturality`: natural isomorphism $\widetilde{H}_n(\mathrm{C}_f; R) \cong H_n(\mathrm{C}_f, \{v_f\}; R)$.
- `TauCeti.isIso_singularHomologyMap_mappingConeFromCylinderPairMap`, `TauCeti.mappingConeFromCylinderHomologyIso`: excision and collar-thickening isomorphism $H_n(\mathrm{M}_f, A_f; R) \cong H_n(\mathrm{C}_f, \{v_f\}; R)$ in all degrees $n \in \mathbb{N}$.
- `TauCeti.mappingConeHomologyι`, `TauCeti.mappingConeHomologyι_naturality`, `TauCeti.mappingConeδ`, `TauCeti.mappingConeδ_naturality`: the base morphism $\overline{j}_{f, n} \colon H_n(Y; R) \to \widetilde{H}_n(\mathrm{C}_f; R)$ and connecting morphism $\delta_n^f \colon \widetilde{H}_{n+1}(\mathrm{C}_f; R) \to H_n(X; R)$, natural in commutative squares.
- `TauCeti.mappingCone_exact_target`, `TauCeti.mappingCone_exact_cone`, `TauCeti.mappingCone_exact_source`, `TauCeti.epi_mappingConeHomologyι_zero`: exactness of the Puppe mapping-cone long exact sequence in every degree.
- `TauCeti.isIso_singularHomologyMap_iff_isZero_reducedSingularHomology_mappingCone`: acyclicity criterion $(\forall n,\; \mathrm{IsIso}\; H_n(f; R)) \iff (\forall n,\; \widetilde{H}_n(\mathrm{C}_f; R) = 0)$.
- `TauCeti.isZero_reducedSingularHomology_mappingCone_homotopyEquiv`, `TauCeti.isZero_reducedSingularHomology_mappingCone_sphere_id`, `TauCeti.nontrivial_singularHomology_one_sphere_int`, `TauCeti.nontrivial_reducedSingularHomology_one_mappingCone_sphere_const`, `TauCeti.nontrivial_reducedSingularHomology_two_mappingCone_sphere_const`: positive and negative $\mathbb{Z}$-acyclicity witnesses on $S^1$.

**Literature-linked results**

- *theorem, exact match* — Puppe long exact homology sequence of a continuous map and acyclicity criterion for homology equivalences. (5 declarations; Puppe 1958)

**Sources**: [Puppe 1958](https://doi.org/10.1007/bf01187411), *Homotopiemengen und ihre induzierten Abbildungen. I*; Hatcher 2002, *Algebraic topology*


### Algebraic Mapping Degree on Spheres: Orthogonal Parity, Coincidence, and Hairy Ball Theorems

`PaperLib.AlgebraicTopology.SingularHomology.SphereDegree.Applications` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/SphereDegree/Applications.lean) · 33 public theorems · 1 definitions · 545 lines

Building on `PaperLib.AlgebraicTopology.SingularHomology.SphereDegree.CoeffChange`, this module develops the geometric and topological applications of algebraic mapping degree on spheres:

1. **Orthogonal determinant and antipodal parity**: for every linear isometry equivalence `L` of `ℝ^{n+1}`, `sphereIntDegree L.diskBoundaryMap.hom = SignType.sign (det L)`; hyperplane reflections have degree `-1`; and the antipodal involution `diskBoundaryNeg (n + 1)` has degree `(-1) ^ (n + 1)`.
2. **Fixed-point, antipodal-coincidence, Hairy Ball, and free-action theorems**: fixed-point-free self-maps are homotopic to the antipodal map (degree `(-1) ^ (n + 1)`), maps avoiding `-x` are homotopic to the identity (degree `1`), every self-map of `S^{2m}` fixes or negates a point, every continuous tangent vector field on `S^{2m}` vanishes somewhere (Hairy Ball Theorem), and every group acting freely by homeomorphisms on `S^{2m}` embeds via degree into `ℤˣ` and hence has cardinality at most `2`.
3. **Even vs. odd sphere dichotomy witnesses**: explicit degree, fixed-point-free, and nowhere-zero tangent vector field witnesses on `S^2` versus `S^1`.

**Main declarations**

- `TauCeti.sphereIntDegree_diskBoundaryMap`, `TauCeti.sphereDegree_diskBoundaryMap`, `TauCeti.sphereIntDegree_diskBoundaryMap_eq_one_or_neg_one`, `TauCeti.sphereIntDegree_reflection_hyperplane`, `TauCeti.sphereIntDegree_reflection_orthogonal_span`, `TauCeti.sphereDegree_reflection_orthogonal_span`, `TauCeti.sphereIntDegree_diskBoundaryNeg`, `TauCeti.sphereDegree_diskBoundaryNeg`: orthogonal determinant, reflection, and antipodal parity formulas.
- `TauCeti.nonempty_homotopy_id_of_forall_ne_diskBoundaryNeg`, `TauCeti.sphereIntDegree_eq_one_of_forall_ne_diskBoundaryNeg`, `TauCeti.sphereDegree_eq_one_of_forall_ne_diskBoundaryNeg`, `TauCeti.exists_eq_diskBoundaryNeg_of_sphereIntDegree_ne_one`, `TauCeti.nonempty_homotopy_diskBoundaryNeg_of_forall_ne`, `TauCeti.sphereIntDegree_eq_neg_one_pow_of_forall_ne`, `TauCeti.sphereDegree_eq_neg_one_pow_of_forall_ne`, `TauCeti.exists_fixed_of_sphereIntDegree_ne_neg_one_pow`: homotopy, antipodal-coincidence, and fixed-point criteria on `S^n`.
- `TauCeti.exists_fixed_or_diskBoundaryNeg_even`, `TauCeti.exists_fixed_or_neg_sphere_even`, `TauCeti.exists_zero_of_inner_eq_zero_sphere_of_finrank_even`, `TauCeti.exists_zero_of_inner_eq_zero_sphere_even`: fixed-or-antipodal and Hairy Ball theorems on even-dimensional spheres.
- `TauCeti.homeomorphSphereIntDegreeUnitsHom`, `TauCeti.homeomorphSphereIntDegreeUnitsHom_def`, `TauCeti.coe_homeomorphSphereIntDegreeUnitsHom_apply`, `TauCeti.injective_homeomorphSphereIntDegreeUnitsHom_comp_of_free`, `TauCeti.finite_of_free_homeomorph_even_sphere`, `TauCeti.natCard_le_two_of_free_homeomorph_even_sphere`, `TauCeti.finite_of_free_action_even_sphere`, `TauCeti.natCard_le_two_of_free_action_even_sphere`: degree homomorphism on `Homeomorph` and cardinality bound `≤ 2` for free actions on `S^{2m}`.
- `TauCeti.sphereIntDegree_id_two`, `TauCeti.sphereIntDegree_diskBoundaryNeg_three`, `TauCeti.forall_diskBoundaryNeg_three_ne_self`, `TauCeti.sphereIntDegree_diskBoundaryNeg_two`, `TauCeti.forall_diskBoundaryNeg_two_ne_self`, `TauCeti.exists_nowhere_zero_tangent_circle`: non-vacuity and sharpness witnesses on `S^2` and `S^1`.

**Literature-linked results**

- *theorem, exact match* — Degree of orthogonal maps and reflections, antipodal parity (-1)^{n+1}, Hairy Ball Theorem on S^{2m}, and |G| &lt;= 2 for free group actions on S^{2m}. (9 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


### Algebraic Mapping Degree on Spheres: Definition and Core Structural Laws

`PaperLib.AlgebraicTopology.SingularHomology.SphereDegree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/SphereDegree/Basic.lean) · 22 public theorems · 3 definitions · 322 lines

For every dimension `n : ℕ` (including `n = 0`) and every unital ring `R`, the reduced singular homology module `H̃_n(S^n; R)` of `TopCat.sphere n` is canonically isomorphic to `R` via the standard orthonormal orientation of `ℝ^{n+1}` (`TauCeti.reducedSingularHomologyTopCatSphereIso`). Conjugating the induced endomorphism on `H̃_n(S^n; R)` by this orientation isomorphism defines the algebraic mapping degree `TauCeti.sphereDegree R f : R` (and its integral specialization `TauCeti.sphereIntDegree f : ℤ`) across arbitrary topological and coefficient universes.

**Main declarations**

- `TauCeti.sphereDegree`, `TauCeti.sphereDegree_def`: algebraic mapping degree of a continuous self-map `f : C(TopCat.sphere n, TopCat.sphere n)` over any unital ring `R`.
- `TauCeti.sphereIntDegree`, `TauCeti.sphereIntDegree_def`: integral algebraic mapping degree `deg(f) ∈ ℤ`.
- `TauCeti.reducedSingularHomologyFunctor_map_topCatSphere_apply_inv`: generator action on `H̃_n(S^n; ULift R)`.
- `TauCeti.sphereDegree_id`, `TauCeti.sphereIntDegree_id`, `TauCeti.sphereDegree_comp`, `TauCeti.sphereDegree_comp_comm`, `TauCeti.sphereIntDegree_comp`, `TauCeti.sphereIntDegree_comp_comm`: identity and composition laws.
- `TauCeti.sphereDegree_eq_of_homotopy`, `TauCeti.sphereDegree_eq_of_homotopic`, `TauCeti.sphereIntDegree_eq_of_homotopy`, `TauCeti.sphereIntDegree_eq_of_homotopic`, `TauCeti.isUnit_sphereDegree_homotopyEquiv`, `TauCeti.sphereIntDegree_homotopyEquiv_eq_one_or_neg_one`, `TauCeti.sphereIntDegree_homeomorph_eq_one_or_neg_one`: homotopy invariance and homotopy equivalence invertibility.
- `TauCeti.sphereDegree_eq_zero_of_not_surjective`, `TauCeti.sphereIntDegree_eq_zero_of_not_surjective`, `TauCeti.sphereDegree_const`, `TauCeti.sphereIntDegree_const`, `TauCeti.surjective_of_sphereDegree_ne_zero`, `TauCeti.surjective_of_sphereIntDegree_ne_zero`: non-surjective vanishing, constant maps, and surjectivity from nonzero degree.

**Literature-linked results**

- *theorem, exact match* — Identity, multiplicativity, homotopy invariance, unit degree for homotopy equivalences, and vanishing for non-surjective maps. (8 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*


### Algebraic Mapping Degree on Spheres: Generator Action and Coefficient Change

`PaperLib.AlgebraicTopology.SingularHomology.SphereDegree.CoeffChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/SphereDegree/CoeffChange.lean) · 8 public theorems · 2 definitions · 710 lines

Building on `PaperLib.AlgebraicTopology.SingularHomology.SphereDegree.Basic`, this module establishes naturality of the sphere orientation isomorphism under coefficient-module homomorphisms and deduces the generator-action and coefficient-change laws for algebraic mapping degree on `S^n`:

1. **Unlifted generator actions (`R : Type w`)**: when the coefficient ring `R` lives in the same universe `w` as `TopCat.sphere.{w} n`, `sphereDegree R f` agrees directly with the conjugated action on `ModuleCat.of R R`, so `H̃_n(f; R)` sends `θ⁻¹(1)` to `sphereDegree R f • θ⁻¹(1)` and, in positive dimension `m + 1`, `H_{m+1}(f; R)` sends `singularHomologyTopCatSphereGenerator R m` to `sphereDegree R f • singularHomologyTopCatSphereGenerator R m`.
2. **Universal integral scalar action**: for any ring `R`, any `R`-module `M`, and any continuous self-map `f` of `S^n` (`n ≥ 0`), `H̃_n(f; M) = sphereIntDegree f • 𝟙 _`, proved by universe-lift and restriction-of-scalars comparison on singular homology in positive dimension and by direct classification of self-maps of `S^0` in dimension `0`.
3. **Coefficient-change compatibility**: `sphereDegree R f = (sphereIntDegree f : R)` for every ring `R`, `φ (sphereDegree R f) = sphereDegree S f` for every ring homomorphism `φ : R →+* S`, and over a commutative ring `R`, both `H̃_n(f; M)` and `H_{m+1}(f; M)` act by `sphereDegree R f • 𝟙 _`.

**Main declarations**

- `TauCeti.sphereDegree_eq_reducedSingularHomologyTopCatSphereIso_apply`, `TauCeti.reducedSingularHomologyFunctor_map_topCatSphere_apply_generator`, `TauCeti.singularHomologyFunctor_map_topCatSphereGenerator`: unlifted degree formula and action on standard reduced and ordinary top-homology generators.
- `TauCeti.reducedSingularHomologyFunctor_map_topCatSphere_eq_zsmul`: universal `ℤ`-linear scalar action `H̃_n(f; M) = sphereIntDegree f • 𝟙 _` for arbitrary `R`-modules `M`.
- `TauCeti.sphereDegree_eq_intCast`, `TauCeti.map_sphereDegree`: integer-cast and ring-homomorphism compatibility of sphere degree.
- `TauCeti.reducedSingularHomologyFunctor_map_topCatSphere_eq_sphereDegree_smul`, `TauCeti.singularHomologyFunctor_map_topCatSphere_eq_sphereDegree_smul`: `R`-linear scalar action on reduced and positive-dimensional ordinary homology over commutative rings.

**Literature-linked results**

- *theorem, exact match* — Universal integral scalar action H~_n(f; M) = deg(f) • id and ring-homomorphism naturality of sphere mapping degree. (5 declarations; Dold 1972)

**Sources**: [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Unreduced Topological Suspensions and the Mayer--Vietoris Suspension Isomorphism

`PaperLib.AlgebraicTopology.SingularHomology.Suspension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/Suspension.lean) · 67 public theorems · 27 definitions · 1,158 lines

The unreduced suspension $\Sigma X$ of a topological space $X$ is the quotient space obtained from $\{N, S\} \amalg (I \times X)$ by identifying $(0, x) \sim N$ and $(1, x) \sim S$ for all $x \in X$. Covering $\Sigma X$ by the open pole complements $U_+ = \Sigma X \setminus \{S\}$ and $U_- = \Sigma X \setminus \{N\}$ decomposes $\Sigma X$ into two contractible open subspaces whose intersection $U_+ \cap U_-$ is homeomorphic to $(0, 1) \times X$ and homotopy equivalent to $X$ (unconditionally, including $X = \emptyset$). Feeding this cover into the reduced Mayer--Vietoris connecting morphism yields natural suspension isomorphisms $\widetilde{H}_{n+1}(\Sigma X; R) \xrightarrow{\sim} \widetilde{H}_n(X; R)$ and iterated suspension isomorphisms $\widetilde{H}_{n+k}(\Sigma^k X; R) \xrightarrow{\sim} \widetilde{H}_n(X; R)$ for all $n, k \in \mathbb{N}$.

**Main declarations**

- `TauCeti.TopologicalSuspension`: the unreduced suspension $\Sigma X$, with north pole `TauCeti.TopologicalSuspension.north`, south pole `TauCeti.TopologicalSuspension.south`, meridian map `TauCeti.TopologicalSuspension.mkSusp`, universal property `TauCeti.TopologicalSuspension.lift`, functorial map `TauCeti.TopologicalSuspension.map`, pole reflection `TauCeti.TopologicalSuspension.symmHomeomorph`, and path-connectedness instance `TauCeti.TopologicalSuspension.pathConnectedSpace` when `[Nonempty X]`.
- `ContinuousMap.Homotopy.suspension`, `ContinuousMap.HomotopyEquiv.suspension`: functoriality of $\Sigma$ on homotopies and homotopy equivalences.
- `TauCeti.TopologicalSuspension.upperCap`, `TauCeti.TopologicalSuspension.lowerCap`, `TauCeti.TopologicalSuspension.mapsTo_map_upperCap`, `TauCeti.TopologicalSuspension.mapsTo_map_lowerCap`, `TauCeti.TopologicalSuspension.contractibleSpace_upperCap`, `TauCeti.TopologicalSuspension.contractibleSpace_lowerCap`, `TauCeti.TopologicalSuspension.capInterHomeomorph`, `TauCeti.TopologicalSuspension.capInterHomeomorph_map`, `TauCeti.openIntervalProdHomotopyEquiv`, `TauCeti.TopologicalSuspension.openIntervalProdHomotopyEquiv_comp_capInterHomeomorph_map`: contractibility of $U_+$ and $U_-$, functoriality of the cap cover, the natural equatorial band homeomorphism $(U_+ \cap U_-) \simeq_{\mathrm{t}} (0, 1) \times X$, and the projection homotopy equivalence $(0, 1) \times X \simeq_{\mathrm{h}} X$.
- `TauCeti.isZero_reducedSingularHomology_zero_topologicalSuspension`, `TauCeti.topologicalSuspensionReducedHomologyIso`, `TauCeti.topologicalSuspensionReducedHomologyIso_hom_naturality`: vanishing of $\widetilde{H}_0(\Sigma X; R)$ for nonempty $X$, the natural Mayer--Vietoris suspension isomorphism $\widetilde{H}_{n+1}(\Sigma X; R) \cong \widetilde{H}_n(X; R)$, and its naturality in continuous maps $f \colon X \to Y$.
- `TauCeti.TopologicalSuspension.iter`, `TauCeti.TopologicalSuspension.iterMap`, `TauCeti.iteratedTopologicalSuspensionReducedHomologyIso`, `TauCeti.iteratedTopologicalSuspensionReducedHomologyIso_hom_naturality`: iterated suspension $\Sigma^k X$ and the natural iterated isomorphism $\widetilde{H}_{n+k}(\Sigma^k X; R) \cong \widetilde{H}_n(X; R)$ for all $n, k \in \mathbb{N}$.

**Literature-linked results**

- *theorem, exact match* — Quotient topology of unreduced suspension and naturality of the iterated suspension isomorphism on reduced singular homology. (2 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### The Universal Coefficient Theorem for Singular Homology

`PaperLib.AlgebraicTopology.SingularHomology.UniversalCoefficient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/UniversalCoefficient.lean) · 21 public theorems · 15 definitions · 724 lines

Composing the algebraic chain universal coefficient comparison and `Tor_1` maps (`PaperLib.AlgebraicTopology.SingularHomology.ChainUniversalCoefficient`) with the canonical coefficient-tensoring chain isomorphism `C_•(X; R) ⊗_k M ≅ C_•(X; R ⊗_k M)` yields the **Universal Coefficient Theorem** for singular homology of topological spaces over a commutative ring `k` (see `PaperLib.AlgebraicTopology.SingularHomology.RelativeUniversalCoefficient` for the relative theorem on pairs `(Y, B)` and `PaperLib.AlgebraicTopology.SingularHomology.UniversalCoefficientTorsion` for the scalar extension sequence, field dimension formula, and `S^2` / `ℝP^2` witnesses):

1. **Degree zero** (`TopCat.isIso_singularUniversalCoefficientMap_zero`, `TopCat.isIso_singularUniversalCoefficientUnitMap_zero`): for every topological space `X` and all `k`-modules `R` and `M`, `κ_0(X; R, M) : H_0(X; R) ⊗_k M ⟶ H_0(X; R ⊗_k M)` is a `k`-linear isomorphism, natural in `X`, `R`, and `M`.
2. **Hereditary coefficient rings** (`TopCat.singularUniversalCoefficientShortComplex_shortExact`, `TopCat.singularUniversalCoefficientUnitShortComplex_shortExact`, `TopCat.singularUniversalCoefficientSplitting`, `TopCat.singularUniversalCoefficientUnitSplitting`): when every `k`-module has projective dimension at most `1` (in particular over any principal ideal domain such as `ℤ` or a field), for every projective `k`-module `R` (and specialized at `R = k` via the left unitor `k ⊗_k M ≅ M`) there is a split short exact sequence `0 ⟶ H_{m+1}(X; k) ⊗_k M ⟶ H_{m+1}(X; M) ⟶ Tor_1^k(M, H_m(X; k)) ⟶ 0`, natural in continuous maps of spaces and `k`-linear maps of coefficients.
3. **Vanishing of `Tor_1`** (`TopCat.isIso_singularUniversalCoefficientUnitMap_one`, `TopCat.isIso_singularUniversalCoefficientUnitMap_succ_of_projective`, `TopCat.isIso_singularUniversalCoefficientUnitMap_succ_of_flat`): `H_0(X; k)` is free so `Tor_1^k(M, H_0(X; k)) = 0` and `κ_1 : H_1(X; k) ⊗_k M ⟶ H_1(X; M)` is an isomorphism; more generally `κ_{m+1}` is an isomorphism whenever `H_m(X; k)` is projective or `M` is flat.

**Main declarations**

- `SSet.chainComplexTensorRightIso_hom_coeff_naturality`: coefficient naturality of `SSet.chainComplexFunctorObjCompMapIso (tensorRight M) R` in `φ : R ⟶ R'` and `ψ : M ⟶ M'`.
- `TopCat.singularUniversalCoefficientMap`, `TopCat.singularUniversalCoefficientUnitMap`: singular universal coefficient comparison maps and their unit specializations at `R = k`.
- `TopCat.isIso_singularUniversalCoefficientMap_zero`, `TopCat.singularUniversalCoefficientZeroIso`, `TopCat.isIso_singularUniversalCoefficientUnitMap_zero`: unconditional degree-zero isomorphisms.
- `TopCat.singularUniversalCoefficientToTor`, `TopCat.singularUniversalCoefficientUnitToTor`, `TopCat.singularUniversalCoefficientShortComplex`, `TopCat.singularUniversalCoefficientUnitShortComplex`, `TopCat.singularUniversalCoefficientSplitting`, `TopCat.singularUniversalCoefficientUnitSplitting`, `TopCat.singularUniversalCoefficientUnitBiprodIso`: short exact universal coefficient sequences, their naturality morphisms, and splittings over hereditary rings.
- `TopCat.isIso_singularUniversalCoefficientUnitMap_one`, `TopCat.isIso_singularUniversalCoefficientUnitMap_succ_of_projective`, `TopCat.isIso_singularUniversalCoefficientUnitMap_succ_of_flat`: `Tor_1` vanishing and universal coefficient isomorphisms.

**Literature-linked results**

- *theorem, exact match* — Exactness, naturality, and flat/projective isomorphism corollaries of the Universal Coefficient Theorem for singular homology. (5 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Universal Coefficient Scalar Extension, Field Dimension Formula, and Torsion Witnesses

`PaperLib.AlgebraicTopology.SingularHomology.UniversalCoefficientTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/UniversalCoefficientTorsion.lean) · 14 public theorems · 8 definitions · 687 lines

When `S` is a commutative `k`-algebra over a hereditary commutative ring `k`, naturality of the singular universal coefficient sequence (`PaperLib.AlgebraicTopology.SingularHomology.UniversalCoefficient`) along scalar multiplication `Algebra.lsmul k k S s : S ⟶ S` upgrades the `k`-linear sequence to an `S`-linear short exact sequence in `ModuleCat.{u} S`: `0 ⟶ H_{m+1}(X; k) ⊗_k S ⟶ H_{m+1}(X; S) ⟶ Tor_1^k(S, H_m(X; k)) ⟶ 0`.

**Main declarations**

- `TopCat.singularHomologyAlgebraRestrictIso`: comparison isomorphism `H_n(X; ModuleCat.of k S) ≅ restrictScalars (H_n(X; ModuleCat.of S S))` compatible with `S`-scalar multiplication.
- `TopCat.singularUniversalCoefficientAlgebraMap`, `TopCat.singularUniversalCoefficientAlgebraToTor`, `TopCat.singularUniversalCoefficientAlgebraShortComplex`, `TopCat.singularUniversalCoefficientAlgebraShortComplex_shortExact`: the `S`-linear universal coefficient short exact sequence in `ModuleCat.{u} S`.
- `TopCat.intTensorFieldObj`, `TopCat.intTorFieldObj`, `TopCat.intTensorFieldLinearEquiv`, `TopCat.finite_intTensorFieldObj_and_intTorFieldObj`, `TopCat.finrank_singularHomology_field_eq_add`, `TopCat.finrank_singularHomology_field_eq_finrank_tensor_add`, `TopCat.finrank_intTensorFieldObj_le_singularHomology`: `F`-vector space structures, finiteness guards, exact `Module.finrank` decomposition, and lower bound.
- `TopCat.isIso_singularUniversalCoefficientUnitMap_sphere_two_modTwo`, `TopCat.nontrivial_singularHomology_sphere_two_modTwo`, `RealProjectiveSpace.isZero_singularHomology_two_tensor_modTwo`, `RealProjectiveSpace.nontrivial_singularHomology_two_modTwo`, `RealProjectiveSpace.not_surjective_singularUniversalCoefficientUnitMap_two_modTwo`, `RealProjectiveSpace.nontrivial_tor_one_singularHomology_one_modTwo`: positive and negative universal coefficient witnesses.

**Literature-linked results**

- *theorem, exact match* — Field-coefficient Betti dimension formula dim_F H_{m+1}(X; F) = dim(H_{m+1} ⊗ F) + dim Tor_1(F, H_m) and S^2 vs. RP^2 torsion witnesses. (6 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*


### Retract Splitting and Good Wedge-Sum Additivity in Singular Homology

`PaperLib.AlgebraicTopology.SingularHomology.WedgeSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SingularHomology/WedgeSum.lean) · 38 public theorems · 13 definitions · 958 lines

This module establishes two structural decomposition theorems in singular homology with coefficients in an object `R` of an abelian category `C` admitting coproducts:

1. **Pair retraction splitting**: if the subspace embedding `P.map : P.snd ⟶ P.fst` of a topological pair `P = (X, A)` admits a continuous retraction `r : P.fst ⟶ P.snd` (`P.map ≫ r = 𝟙 P.snd`), then in every degree `n : ℕ` the connecting morphism `∂_{n+1} : H_{n+1}(X, A; R) ⟶ H_n(A; R)` vanishes, the pair short complex `H_n(A; R) ⟶ H_n(X; R) ⟶ H_n(X, A; R)` admits an explicit `ShortComplex.Splitting` (hence is short exact), and `H_n(X; R) ≅ H_n(A; R) ⊞ H_n(X, A; R)`.
2. **Good wedge-sum additivity**: when `C` satisfies Grothendieck's axiom `AB4` and `(X j, x j)` is an indexed family of pointed spaces in which every singleton `{x j}` is closed and admits an open neighborhood `U j` that strong deformation retracts onto `{x j}`, the summand inclusions `TauCeti.WedgeSum.incl x j` assemble into a canonical isomorphism `(∐ j, H̃_n(X j; R)) ≅ H̃_n(⋁ j, X j; R)` in every degree `n : ℕ` (including `n = 0` and empty index types).

**Main declarations**

- `TopPair.singularHomologyShortComplex`: the homology short complex `H_n(A; R) ⟶ H_n(X; R) ⟶ H_n(X, A; R)` of a topological pair `P = (X, A)`.
- `TopPair.singularHomologyδ_eq_zero_of_retraction`, `TopPair.reducedSingularHomologyδ_eq_zero_of_retraction`: vanishing of ordinary and reduced connecting morphisms for pairs admitting a continuous retraction.
- `TopPair.epi_singularHomologyπ_of_retraction`, `TopPair.singularHomologyRetractSplitting`, `TopPair.shortExact_singularHomologyShortComplex_of_retraction`, `TopPair.singularHomologyRetractIso`: epimorphy of `π_n`, canonical `ShortComplex.Splitting`, short exactness, and biproduct isomorphism `H_n(X; R) ≅ H_n(A; R) ⊞ H_n(X, A; R)`.
- `TauCeti.isIso_reducedSingularHomologyι_comp_ofSubset_π`: for any contractible subspace `S : Set Z`, the canonical composite `H̃_n(Z; R) ⟶ H_n(Z; R) ⟶ H_n(Z, S; R)` is an isomorphism in every degree `n : ℕ`.
- `TauCeti.reducedSingularHomologyIsoOfSubsetSingleton`: canonical isomorphism `H̃_n(Y; R) ≅ H_n(Y, {y₀}; R)` valid uniformly for all `n : ℕ` (including `n = 0`), natural in pointed continuous maps.
- `TauCeti.WedgeSum.sigmaBaseSet`, `TauCeti.WedgeSum.sigmaNbhdSet`, `TauCeti.WedgeSum.sigmaQuot`, `TauCeti.WedgeSum.isClosed_singleton_base`, `TauCeti.WedgeSum.sigmaBaseSetHomotopyEquivNbhdSet`, `TauCeti.WedgeSum.complSigmaBaseSetHomeomorph`, `TauCeti.WedgeSum.isIso_interPairMap_sigmaQuot`, `TauCeti.WedgeSum.sigmaPairToBaseSetPair`: shared topological excision and pair-additivity constructions on `Σ j, X j` and `WedgeSum x`.
- `TauCeti.WedgeSum.isIso_sigmaDesc_reducedSingularHomologyFunctor_map_incl`, `TauCeti.WedgeSum.reducedSingularHomologyIso`: good wedge-sum additivity isomorphism on reduced singular homology under `[AB4OfSize.{w} C]`.

**Literature-linked results**

- *theorem, exact match* — Vanishing of connecting maps for retracted pairs and wedge-sum additivity H~_n(V_j X_j; R) ≅ ∐_j H~_n(X_j; R) for well-pointed spaces. (3 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


