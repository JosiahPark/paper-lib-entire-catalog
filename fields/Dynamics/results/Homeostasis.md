# Homeostasis

Area `PaperLib.Dynamics.Homeostasis` of DeepMind's PaperLib: 8 modules, 306 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | Infinitesimal Homeostasis in Single-Input Single-Output Networks |
| `BlockFactorization` | 25 | Block-Triangular Factorization and Irreducibility of Homeostasis Matrices |
| `BlockIrreducibility` | 49 | Full Indecomposability, Pattern Determinants, and Graph Irreducibility Criteria |
| `CoreReduction` | 21 | Core Reduction, Formal Nonvanishing, and Input = Output SCC Decomposition |
| `CycleSeparation` | 19 | Cycle Separation and Unique Interval Attachment in Homeostasis Networks |
| `Factorization` | 50 | Super-Simple Interval Decomposition and Appendage Components |
| `MultipleInput` | 54 | Multiple-Input Networks, Augmented Equivalence, and MISO Gradient Formula |
| `VectorDeterminant` | 26 | MISO Core Cancellation, Vector Determinants, and Pleiotropic Classification |

### Infinitesimal Homeostasis in Single-Input Single-Output Networks

`PaperLib.Dynamics.Homeostasis.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homeostasis/Basic.lean) · 62 public theorems · 19 definitions · 989 lines

This module establishes the foundational graph-theoretic and analytic machinery for infinitesimal homeostasis in single-input single-output (SISO) coupled ODE networks on finite vertex types:

1. **Directed network structure and SISO node classification**: downstream reachability `Dynamics.IsDownstream`, upstream reachability `Dynamics.IsUpstream`, the SISO core predicate `Dynamics.IsCoreSISO`, core vertex set `Dynamics.coreVertexSet`, induced core subnetwork `Dynamics.coreSubnetworkSISO`, regulatory subnetwork `Dynamics.regulatorySubnetwork`, simple paths `Dynamics.IsSimplePath`, input-output paths `Dynamics.IsIOPath`, and the partition of nodes into simple (`Dynamics.IsSimpleNode`), appendage (`Dynamics.IsAppendageNode`), and super-simple (`Dynamics.IsSuperSimpleNode`) nodes, including IO-path extraction from downstream reachability, core closure of the core subnetwork, cut-vertex separation criteria for appendage nodes, and degeneracy when input equals output.
2. **Admissible SISO ODE systems, homeostasis matrix, and Cramer's rule**: spatial Jacobian `Dynamics.spatialJacobian`, input sensitivity `Dynamics.inputSensitivity`, digraph-matrix compatibility `Dynamics.IsMatrixCompatible`, admissible SISO vector fields `Dynamics.IsAdmissibleSISO`, linear stability `Dynamics.IsLinearlyStableMatrix` and nonsingularity, the rectangular and square SISO homeostasis matrices `Dynamics.sisoHomeostasisRect` and `Dynamics.sisoHomeostasisMatrix`, algebraic Cramer's rule (`Dynamics.cramer_updateCol_eq_sign_mul_sisoHomeostasisMatrix`), implicit-function equilibrium continuation (`Dynamics.exists_implicitEq_and_cramer_siso`), and the infinitesimal homeostasis determinant criterion `Dynamics.deriv_output_eq_zero_iff_det_sisoHomeostasisMatrix`.

**Main declarations**

- `Dynamics.IsDownstream`, `Dynamics.IsUpstream`, `Dynamics.IsCoreSISO`, `Dynamics.coreVertexSet`, `Dynamics.coreSubnetworkSISO`, `Dynamics.regulatorySubnetwork`, `Dynamics.IsSimplePath`, `Dynamics.IsIOPath`, `Dynamics.IsSimpleNode`, `Dynamics.IsAppendageNode`, `Dynamics.IsSuperSimpleNode`
- `Dynamics.exists_isIOPath_of_isDownstream`, `Dynamics.isCoreSISO_coreSubnetworkSISO`, `Dynamics.isSuperSimpleNode_input`, `Dynamics.isSuperSimpleNode_output`, `Dynamics.isAppendageNode_of_cut_separates`, `Dynamics.isAppendageNode_self`
- `Dynamics.spatialJacobian`, `Dynamics.inputSensitivity`, `Dynamics.IsMatrixCompatible`, `Dynamics.IsAdmissibleSISO`, `Dynamics.IsLinearlyStableMatrix`, `Dynamics.det_ne_zero_of_isLinearlyStableMatrix`, `Dynamics.sisoColEquiv`, `Dynamics.sisoHomeostasisRect`, `Dynamics.sisoHomeostasisMatrix`, `Dynamics.det_sisoHomeostasisRect_eq_sign_mul`, `Dynamics.cramer_updateCol_eq_sign_mul_sisoHomeostasisMatrix`, `Dynamics.exists_implicitEq_and_cramer_siso`, `Dynamics.deriv_output_eq_zero_iff_det_sisoHomeostasisMatrix`

**Literature-linked results**

- *theorem, close match* — Implicit equilibrium continuation and Cramer's rule characterization proving that infinitesimal homeostasis holds iff the determinant of the SISO homeostasis matrix vanishes. (9 declarations; Golubitsky & Stewart 2016)

**Sources**: [Golubitsky & Stewart 2016](https://doi.org/10.1007/s00285-016-1024-2), *Homeostasis, singularities, and networks*; [Wang, Huang, Antoneli & Golubitsky 2021](https://doi.org/10.1007/s00285-021-01614-1), *The structure of infinitesimal homeostasis in input–output networks*; [Golubitsky & Stewart 2023](https://doi.org/10.1137/1.9781611977332), *Dynamics and Bifurcation in Networks: Theory and Applications of Coupled Differential Equations*


### Block-Triangular Factorization and Irreducibility of Homeostasis Matrices

`PaperLib.Dynamics.Homeostasis.BlockFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homeostasis/BlockFactorization.lean) · 25 public theorems · 9 definitions · 1,478 lines

This module proves the Wang–Huang–Antoneli–Golubitsky (WHAG) block-triangular determinant factorization and multivariate polynomial irreducibility theorem for single-input single-output (SISO) homeostasis matrices over directed graphs (`Digraph V`), partitioning rows `{v // v ≠ ι}` and columns `{v // v ≠ o}` into no-cycle appendage blocks and super-simple structural interval blocks.

**Main declarations**

- `Dynamics.HomeostasisBlockIdx`, `Dynamics.appendageBlockMatrix`, `Dynamics.superSimpleStructuralInput`, `Dynamics.superSimpleStructuralOutput`, `Dynamics.structuralBlockMatrix`, `Dynamics.homeostasisRowBlockIdx`, `Dynamics.homeostasisColBlockIdx`
- `Dynamics.isAcyclic_blockDependencyDigraph_homeostasis`, `Dynamics.det_sisoHomeostasisMatrix_eq_pm_prod_blocks`, `Dynamics.det_formalHomeostasisMatrix_eq_pm_prod_blocks`
- `Dynamics.isStronglyConnected_induce_appendageComponent`, `Dynamics.isFullyIndecomposable_appendageBlock`, `Dynamics.irreducible_det_formalAppendageBlock`, `Dynamics.irreducible_det_formalAppendageBlock_over`, `Dynamics.no_internal_superSimple_structuralSubnetwork`, `Dynamics.isFullyIndecomposable_structuralBlock`, `Dynamics.irreducible_det_formalStructuralBlock`, `Dynamics.irreducible_det_formalStructuralBlock_over`, `Dynamics.whag_irreducible_factorization_formalHomeostasisMatrix`, `Dynamics.whagFourNodeDigraph`, `Dynamics.whagFourNode_witness`

**Literature-linked results**

- *theorem, close match* — Acyclicity of the block-dependency digraph, determinant factorization into appendage and structural blocks, full indecomposability and irreducibility of each formal block determinant, and the complete WHAG irreducible factorization theorem. (13 declarations; Wang, Huang, Antoneli & Golubitsky 2021)

**Sources**: [Wang, Huang, Antoneli & Golubitsky 2021](https://doi.org/10.1007/s00285-021-01614-1), *The structure of infinitesimal homeostasis in input–output networks*; [Golubitsky & Stewart 2023](https://doi.org/10.1137/1.9781611977332), *Dynamics and Bifurcation in Networks: Theory and Applications of Coupled Differential Equations*


### Full Indecomposability, Pattern Determinants, and Graph Irreducibility Criteria

`PaperLib.Dynamics.Homeostasis.BlockIrreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homeostasis/BlockIrreducibility.lean) · 49 public theorems · 9 definitions · 899 lines

This module develops Brualdi–Ryser full indecomposability for binary matrix patterns, proves multivariate polynomial irreducibility of generic pattern determinants over arbitrary integral domains, and establishes digraph criteria for strongly connected Jacobian blocks and structural input-output homeostasis blocks:

1. **Brualdi–Ryser full indecomposability (`Dynamics.IsFullyIndecomposable`)**: cardinality characterization, equivalence invariance, Hall–Frobenius–König transversal existence (`Dynamics.IsFullyIndecomposable.exists_perm`), pinned diagonal placement (`Dynamics.IsFullyIndecomposable.exists_perm_apply_eq`), and row-column bipartite support connectivity (`Dynamics.IsFullyIndecomposable.reflTransGen_supportEntry`).
2. **Pattern determinant irreducibility (`Dynamics.formalPatternMatrix`, `Dynamics.irreducible_det_formalPatternMatrix`)**: multilinearity, active-variable degree `1`, `±1` monomial witnesses, and irreducibility of `M.det` in `MvPolynomial Var R` over any domain.
3. **Combinatorial graph criteria (`Dynamics.isFullyIndecomposable_of_stronglyConnected`, `Dynamics.isFullyIndecomposable_io_of_no_internal_superSimple`)**: strongly connected Jacobian blocks, input-output blocks without internal super-simple cut vertices, and `2 × 2` / `3`-node irreducibility and reducibility witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsFullyIndecomposable`, `isFullyIndecomposable_iff`, `IsFullyIndecomposable.finite`, `IsFullyIndecomposable.nonempty`, `isFullyIndecomposable_fintype_iff`, `IsFullyIndecomposable.exists_of_card_le_add`, `isFullyIndecomposable_iff_forall_le_add_card`, `IsFullyIndecomposable.mono`, `IsFullyIndecomposable.flip`, `isFullyIndecomposable_flip_iff`, `IsFullyIndecomposable.comp_equiv`, `isFullyIndecomposable_comp_equiv_iff`, `IsFullyIndecomposable.exists_perm`, `IsFullyIndecomposable.exists_perm_apply_eq`, `supportEntryBipartite`, `supportEntryBipartite_iff`, `supportEntryBipartite_symm`, `IsFullyIndecomposable.reflTransGen_supportEntry`, `PatternEntryVar`, `formalPatternMatrix`, `formalPatternMatrix_apply_pos`, `formalPatternMatrix_apply_neg`, `eq_formalPatternMatrix`, `degreeOf_det_formalPatternMatrix_le_one`, `degreeOf_det_formalPatternMatrix_eq_zero_of_notMem_range`, `IsFullyIndecomposable.exists_coeff_det_formalPatternMatrix_eq_one_or_neg_one`, `IsFullyIndecomposable.det_formalPatternMatrix_ne_zero`, `IsFullyIndecomposable.degreeOf_det_formalPatternMatrix_eq_one`, `IsFullyIndecomposable.vars_det_formalPatternMatrix`, `IsFullyIndecomposable.not_isUnit_det_formalPatternMatrix`, `irreducible_det_formalPatternMatrix`, `irreducible_det_of_isFullyIndecomposable`, `irreducible_det_submatrix_formalJacobian_map`, `irreducible_det_submatrix_formalJacobian`, `isFullyIndecomposable_of_stronglyConnected`, `irreducible_det_formalJacobian_of_stronglyConnected`, `irreducible_det_formalJacobian_induce_of_stronglyConnected`, `isDownstream_induce_ne_of_isDirectedPathFromTo`, `isFullyIndecomposable_io_of_no_internal_superSimple`, `isFullyIndecomposable_siso_of_no_internal_superSimple` …

**Literature-linked results**

- *theorem, close match* — Transversal existence and pinned diagonal placement for fully indecomposable patterns, irreducibility of strongly connected formal Jacobians and structural homeostasis blocks, and counterexample separation on reducible patterns. (13 declarations; Brualdi & Ryser 1991)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Wang, Huang, Antoneli & Golubitsky 2021](https://doi.org/10.1007/s00285-021-01614-1), *The structure of infinitesimal homeostasis in input–output networks*


### Core Reduction, Formal Nonvanishing, and Input = Output SCC Decomposition

`PaperLib.Dynamics.Homeostasis.CoreReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homeostasis/CoreReduction.lean) · 21 public theorems · 9 definitions · 964 lines

This module develops block-triangular core reduction, formal coupling polynomial nonvanishing, and input-equals-output strongly connected component factorization for SISO homeostasis networks:

1. **Block-triangular determinant factorization, core reduction, and formal nonvanishing**: general rectangular block-triangular determinant factorization under acyclic block-dependency digraphs (`Dynamics.det_submatrix_eq_prod_blocks_of_isAcyclic`), the three-block SISO core determinant reduction (`Dynamics.core_reduction_det_siso`), and multivariate polynomial nonvanishing/vanishing of the formal homeostasis determinant (`Dynamics.det_formalHomeostasisMatrix_ne_zero_iff_isDownstream`, `Dynamics.isCoreSISO_det_formalHomeostasisMatrix_ne_zero`, `Dynamics.det_formalHomeostasisMatrix_eq_zero_of_not_isDownstream`).
2. **Input = output core and strongly connected regulatory decomposition**: closed-walk characterization of the core when `ι = o` (`Dynamics.isCoreSISO_self_iff_forall_mem_cycle`), identification of the self-SISO homeostasis matrix with the regulatory Jacobian (`Dynamics.sisoHomeostasisMatrix_self_eq_regulatoryJacobian`), and factorization over strongly connected components of `Dynamics.regulatorySubnetwork` (`Dynamics.det_sisoHomeostasisMatrix_self_eq_prod_scc`).
3. **Canonical SISO benchmark and sharpness witnesses**: jointly admissible, linearly stable, homeostatic 3-node feedforward SISO witness (`Dynamics.sisoBenchmark_admissible_stable_and_homeostatic`) and non-downstream vanishing witness (`Dynamics.not_isDownstream_formalDet_eq_zero_witness`).

**Main declarations**

- `Dynamics.blockEquiv`, `Dynamics.blockDependencyDigraph`, `Dynamics.det_submatrix_eq_prod_blocks_of_isAcyclic`, `Dynamics.det_eq_prod_blocks_of_isAcyclic`, `Dynamics.core_reduction_det_siso`, `Dynamics.FormalEntryVar`, `Dynamics.formalJacobian`, `Dynamics.isMatrixCompatible_formalJacobian`, `Dynamics.det_formalHomeostasisMatrix_ne_zero_iff_isDownstream`, `Dynamics.isCoreSISO_det_formalHomeostasisMatrix_ne_zero`, `Dynamics.det_formalHomeostasisMatrix_eq_zero_of_not_isDownstream`
- `Dynamics.mem_coreVertexSet_self_iff`, `Dynamics.isCoreSISO_self_iff_forall_mem_cycle`, `Dynamics.sisoHomeostasisMatrix_self_eq_regulatoryJacobian`, `Dynamics.det_sisoHomeostasisMatrix_self_eq_prod_scc`
- `Dynamics.sisoBenchmark_admissible_stable_and_homeostatic`, `Dynamics.not_isDownstream_formalDet_eq_zero_witness`

**Literature-linked results**

- *theorem, close match* — Acyclic block-triangular determinant factorization, three-block core reduction, reachability characterization of nonvanishing formal homeostasis determinants, and SCC factorization when input and output coincide. (12 declarations; Wang, Huang, Antoneli & Golubitsky 2021)

**Sources**: [Wang, Huang, Antoneli & Golubitsky 2021](https://doi.org/10.1007/s00285-021-01614-1), *The structure of infinitesimal homeostasis in input–output networks*; [Golubitsky & Wang 2020](https://doi.org/10.1007/s00285-019-01457-x), *Infinitesimal homeostasis in three-node input–output networks*


### Cycle Separation and Unique Interval Attachment in Homeostasis Networks

`PaperLib.Dynamics.Homeostasis.CycleSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homeostasis/CycleSeparation.lean) · 19 public theorems · 6 definitions · 1,277 lines

This module establishes the cycle separation and unique interval attachment laws for appendage path components in single-input single-output (SISO) homeostasis networks (`Digraph V`):

1. **Unidirectional walk and cycle separation in `G \ Σ`**: directed walks in `G.induce {x | ¬ IsSuperSimpleNode G ι o x}` from `w ∈ simpleInterval k` to `u ∈ simpleInterval j` satisfy `j ≤ k` (`Dynamics.le_of_reflTransGen_not_superSimple`), forcing mutual reachability classes and directed cycles in `G \ Σ` to meet at most one simple interval (`Dynamics.eq_of_mutually_reachable_not_superSimple`, `Dynamics.eq_of_cycle_not_superSimple`).
2. **Cut-set cycle characterization and unique interval attachment**: Menger's set-to-set theorem characterizes appendage components violating the no-cycle condition by simple directed cycles in `G \ Σ` (`Dynamics.not_satisfiesNoCycleCondition_iff`), yielding unique interval attachment (`Dynamics.existsUnique_interval_of_not_satisfiesNoCycle`, `Dynamics.attachedStructuralIdx`), super-simple structural subnetworks (`Dynamics.superSimpleStructuralVertexSet`, `Dynamics.superSimpleStructuralSubnetwork`), the disjoint partition of `V \ Σ` (`Dynamics.union_appendage_structural_compl_superSimple`), and path/node invariance of `Dynamics.structuralSubnetwork` (`Dynamics.isIOPath_structuralSubnetwork_iff`, `Dynamics.isSimpleNode_and_isSuperSimpleNode_structuralSubnetwork_iff`).
3. **Non-vacuity and sharpness witnesses**: core SISO networks witnessing simultaneous no-cycle and cycle-attached appendage components (`Dynamics.cycleAttachmentWitnessDigraph`, `Dynamics.cycleAttachment_witness`) and one-way walk reversal `L_1 → L_0` in `G \ Σ` (`Dynamics.walkSeparationWitnessDigraph`, `Dynamics.walkSeparationCounterexample_witness`).

**Main declarations**

- `Dynamics.le_of_reflTransGen_not_superSimple`, `Dynamics.eq_of_mutually_reachable_not_superSimple`, `Dynamics.eq_of_cycle_not_superSimple`, `Dynamics.not_satisfiesNoCycleCondition_iff`
- `Dynamics.existsUnique_interval_of_not_satisfiesNoCycle`, `Dynamics.attachedStructuralIdx`, `Dynamics.attachedStructuralIdx_eq_some_iff`, `Dynamics.exists_attachedStructuralIdx_eq_some`, `Dynamics.attachedStructuralIdx_eq_none_of_satisfies`
- `Dynamics.superSimpleStructuralVertexSet`, `Dynamics.superSimpleStructuralSubnetwork`, `Dynamics.union_appendage_structural_compl_superSimple`, `Dynamics.input_mem_structuralVertexSet`, `Dynamics.output_mem_structuralVertexSet`, `Dynamics.isIOPath_structuralSubnetwork_iff`, `Dynamics.isSimpleNode_and_isSuperSimpleNode_structuralSubnetwork_iff`
- `Dynamics.cycleAttachmentWitnessDigraph`, `Dynamics.cycleAttachment_witness`, `Dynamics.walkSeparationWitnessDigraph`, `Dynamics.walkSeparationCounterexample_witness`

**Literature-linked results**

- *theorem, close match* — Monotonicity of walks avoiding super-simple nodes, cycle separation, unique attachment of appendage components violating the no-cycle condition, and structural subnetwork path preservation. (13 declarations; Wang, Huang, Antoneli & Golubitsky 2021)

**Sources**: [Wang, Huang, Antoneli & Golubitsky 2021](https://doi.org/10.1007/s00285-021-01614-1), *The structure of infinitesimal homeostasis in input–output networks*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*


### Super-Simple Interval Decomposition and Appendage Components

`PaperLib.Dynamics.Homeostasis.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homeostasis/Factorization.lean) · 50 public theorems · 15 definitions · 1,084 lines

Flags: 2 formalization caveats

This module develops the structural decomposition of single-input single-output (SISO) homeostasis networks (`Digraph V`) into super-simple backbone intervals and appendage path components:

1. **Strict downstream order on super-simple nodes and interval partition**: `Dynamics.superSimplePrecedes`, canonical enumeration `Dynamics.superSimpleOrderCount` and `Dynamics.superSimpleSeq`, path-order agreement across all `ιo`-simple paths (`Dynamics.IsIOPath.precedes_of_superSimplePrecedes`, `Dynamics.superSimpleSeq_spec`), interval sets `Dynamics.IsBetweenSimple` and `Dynamics.simpleInterval` (`Dynamics.pairwise_disjoint_simpleInterval`, `Dynamics.iUnion_simpleInterval_eq`), and super-simple subnetworks `Dynamics.superSimpleSubnetworkVertexSet` / `Dynamics.superSimpleSubnetwork`.
2. **Appendage components, no-cycle condition, and structural subnetworks**: `Dynamics.appendageVertexSet`, `Dynamics.appendageSubnetwork`, `Dynamics.AppendageComponent` (`Dynamics.AppendageComponent.pairwise_disjoint_vertexSet`, `Dynamics.AppendageComponent.iUnion_vertexSet_eq`), `Dynamics.complementarySubnetwork`, `Dynamics.SatisfiesNoCycleCondition`, `Dynamics.structuralVertexSet`, and `Dynamics.structuralSubnetwork`.

**Main declarations**

- `Dynamics.superSimplePrecedes`, `Dynamics.superSimplePrecedes_trichotomous`, `Dynamics.superSimpleOrderCount`, `Dynamics.superSimpleSeq`, `Dynamics.superSimpleSeq_spec`, `Dynamics.IsIOPath.precedes_of_superSimplePrecedes`
- `Dynamics.IsBetweenSimple`, `Dynamics.simpleInterval`, `Dynamics.pairwise_disjoint_simpleInterval`, `Dynamics.iUnion_simpleInterval_eq`, `Dynamics.isIOPath_between_of_mem_simpleInterval`, `Dynamics.superSimpleSubnetworkVertexSet`, `Dynamics.superSimpleSubnetwork`
- `Dynamics.appendageVertexSet`, `Dynamics.appendageSubnetwork`, `Dynamics.AppendageComponent`, `Dynamics.AppendageComponent.pairwise_disjoint_vertexSet`, `Dynamics.AppendageComponent.iUnion_vertexSet_eq`, `Dynamics.complementarySubnetwork`, `Dynamics.SatisfiesNoCycleCondition`, `Dynamics.structuralVertexSet`, `Dynamics.structuralSubnetwork`

**Literature-linked results**

- *theorem, close match* — Strict total downstream ordering of super-simple nodes along all input-output simple paths, canonical enumeration properties, and disjoint partition of appendage nodes into path components. (14 declarations; Wang, Huang, Antoneli & Golubitsky 2021)

**Sources**: [Wang, Huang, Antoneli & Golubitsky 2021](https://doi.org/10.1007/s00285-021-01614-1), *The structure of infinitesimal homeostasis in input–output networks*; [Antoneli, Golubitsky & Stewart 2018](https://doi.org/10.1016/j.jtbi.2018.02.026), *Homeostasis in a feed forward loop gene regulatory motif*


### Multiple-Input Networks, Augmented Equivalence, and MISO Gradient Formula

`PaperLib.Dynamics.Homeostasis.MultipleInput` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homeostasis/MultipleInput.lean) · 54 public theorems · 15 definitions · 1,196 lines

This module extends SISO infinitesimal homeostasis to multiple-input networks (`Digraph V`, `ι : InIdx → V`):

1. **MISO networks and generalized homeostasis matrices**: `Dynamics.misoSpatialJacobian`, `Dynamics.misoInputSensitivity`, `Dynamics.IsAdmissibleMISO`, `Dynamics.generalizedHomeostasisMatrix`, `Dynamics.det_generalizedHomeostasisMatrix_eq_neg_det_updateCol`, `Dynamics.det_generalizedHomeostasisMatrix_eq_sum_partial`, `Dynamics.augmentedDigraph`, `Dynamics.augmentedJacobian`, `Dynamics.augState`, and `Dynamics.augmentedField`.
2. **Augmented SISO equivalence and input counterweight placement**: `Dynamics.augmentedField_eq_zero_iff`, `Dynamics.spatialJacobian_augmentedField`, `Dynamics.isAdmissibleSISO_augmentedField`, `Dynamics.hasEigenvalue_augmentedJacobian_iff`, `Dynamics.isLinearlyStableMatrix_augmentedJacobian_iff`, `Dynamics.optionSomeEquiv`, `Dynamics.det_sisoHomeostasisMatrix_augmentedJacobian`, `Dynamics.det_sisoHomeostasisRect_augmentedJacobian_eq_sign_mul`, `Dynamics.orderedAugColEquiv`, `Dynamics.det_sisoHomeostasisRect_augmentedJacobian_ordered_last`, `Dynamics.formalJacobianOver`, `Dynamics.det_sisoHomeostasisMatrix_formalJacobian_augmentedDigraph`, `Dynamics.augmentedDigraph_adj_none_iff`, `Dynamics.some_input_mem_coreVertexSet_augmentedDigraph`, `Dynamics.exists_isIOPath_augmentedDigraph_head_tail`, and `Dynamics.input_eq_or_between_of_isSuperSimpleNode_augmentedDigraph`.
3. **MISO gradient formula along the equilibrium manifold**: `Dynamics.fderiv_output_eq_gradient_miso`, `Dynamics.exists_implicitEq_and_gradient_miso`, and `Dynamics.fderiv_output_eq_zero_iff_forall_det_generalizedHomeostasisMatrix`.

**Main declarations**

- `Dynamics.misoSpatialJacobian`, `Dynamics.misoInputSensitivity`, `Dynamics.IsAdmissibleMISO`, `Dynamics.generalizedHomeostasisMatrix`, `Dynamics.det_generalizedHomeostasisMatrix_eq_neg_det_updateCol`, `Dynamics.det_generalizedHomeostasisMatrix_eq_sum_partial`, `Dynamics.augmentedDigraph`, `Dynamics.augmentedJacobian`, `Dynamics.augState`, `Dynamics.augmentedField`
- `Dynamics.augmentedField_eq_zero_iff`, `Dynamics.spatialJacobian_augmentedField`, `Dynamics.isAdmissibleSISO_augmentedField`, `Dynamics.hasEigenvalue_augmentedJacobian_iff`, `Dynamics.isLinearlyStableMatrix_augmentedJacobian_iff`, `Dynamics.optionSomeEquiv`, `Dynamics.det_sisoHomeostasisMatrix_augmentedJacobian`, `Dynamics.det_sisoHomeostasisRect_augmentedJacobian_eq_sign_mul`, `Dynamics.orderedAugColEquiv`, `Dynamics.det_sisoHomeostasisRect_augmentedJacobian_ordered_last`, `Dynamics.formalJacobianOver`, `Dynamics.det_sisoHomeostasisMatrix_formalJacobian_augmentedDigraph`, `Dynamics.augmentedDigraph_adj_none_iff`, `Dynamics.some_input_mem_coreVertexSet_augmentedDigraph`, `Dynamics.exists_isIOPath_augmentedDigraph_head_tail`, `Dynamics.input_eq_or_between_of_isSuperSimpleNode_augmentedDigraph`
- `Dynamics.fderiv_output_eq_gradient_miso`, `Dynamics.exists_implicitEq_and_gradient_miso`, `Dynamics.fderiv_output_eq_zero_iff_forall_det_generalizedHomeostasisMatrix`

**Literature-linked results**

- *theorem, close match* — Expansion of generalized homeostasis determinants, determinant equivalence with the augmented SISO network, super-simple input counterweight placement, and the MISO output-gradient vanishing theorem. (10 declarations; Madeira & Antoneli 2024)

**Sources**: [Madeira & Antoneli 2022](https://doi.org/10.1007/s00332-022-09793-x), *Homeostasis in Networks with Multiple Input Nodes and Robustness in Bacterial Chemotaxis*; [Madeira & Antoneli 2024](https://doi.org/10.1007/s00285-024-02117-5), *Homeostasis in networks with multiple inputs*


### MISO Core Cancellation, Vector Determinants, and Pleiotropic Classification

`PaperLib.Dynamics.Homeostasis.VectorDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homeostasis/VectorDeterminant.lean) · 26 public theorems · 15 definitions · 1,407 lines

This module develops MISO core cancellation and unique-factorization decomposition of the formal MISO vector determinant into pleiotropic and coincidental homeostasis factors:

1. **MISO core cancellation**: `Dynamics.misoCoreVertexSet`, `Dynamics.mem_misoCoreVertexSet_output_of_nonempty`, `Dynamics.mem_misoCoreVertexSet_input_of_isDownstream`, `Dynamics.det_generalizedHomeostasisMatrix_eq_zero_of_misoCoreVertexSet_empty`, `Dynamics.core_reduction_det_miso`, and `Dynamics.det_generalizedHomeostasisMatrix_eq_zero_iff_core`.
2. **Formal MISO vector determinant and UFD factorization**: `Dynamics.FormalMISOEntryVar`, `Dynamics.formalMISOJacobian`, `Dynamics.formalMISOInputSensitivity`, `Dynamics.misoVectorDet`, `Dynamics.misoVectorDet_eq_zero_of_empty`, `Dynamics.misoVectorDet_ne_zero_of_nonempty`, `Dynamics.exists_pleiotropic_coincidental_factors_misoVectorDet`, `Dynamics.misoVectorDet_eval_eq_zero_iff_pleiotropic_or_coincidental`, `Dynamics.misoEvalVal`, and `Dynamics.fderiv_output_eq_zero_iff_pleiotropic_or_coincidental`.
3. **2-input / 2-parameter non-vacuity witnesses**: `Dynamics.misoWitnessDigraph`, `Dynamics.misoWitnessInputs`, `Dynamics.misoWitnessSupports`, `Dynamics.misoWitness_pleiotropic_and_coincidental_factors`, `Dynamics.misoPleiotropicWitness_admissible_stable_and_homeostatic`, and `Dynamics.misoCoincidentalWitness_admissible_stable_and_homeostatic`.

**Main declarations**

- `Dynamics.misoCoreVertexSet`, `Dynamics.mem_misoCoreVertexSet_output_of_nonempty`, `Dynamics.mem_misoCoreVertexSet_input_of_isDownstream`, `Dynamics.det_generalizedHomeostasisMatrix_eq_zero_of_misoCoreVertexSet_empty`, `Dynamics.core_reduction_det_miso`, `Dynamics.det_generalizedHomeostasisMatrix_eq_zero_iff_core`
- `Dynamics.FormalMISOEntryVar`, `Dynamics.formalMISOJacobian`, `Dynamics.formalMISOInputSensitivity`, `Dynamics.misoVectorDet`, `Dynamics.misoVectorDet_eq_zero_of_empty`, `Dynamics.misoVectorDet_ne_zero_of_nonempty`, `Dynamics.exists_pleiotropic_coincidental_factors_misoVectorDet`, `Dynamics.misoVectorDet_eval_eq_zero_iff_pleiotropic_or_coincidental`, `Dynamics.misoEvalVal`, `Dynamics.fderiv_output_eq_zero_iff_pleiotropic_or_coincidental`
- `Dynamics.misoWitnessDigraph`, `Dynamics.misoWitnessInputs`, `Dynamics.misoWitnessSupports`, `Dynamics.misoWitness_pleiotropic_and_coincidental_factors`, `Dynamics.misoPleiotropicWitness_admissible_stable_and_homeostatic`, `Dynamics.misoCoincidentalWitness_admissible_stable_and_homeostatic`

**Literature-linked results**

- *theorem, close match* — MISO core cancellation, UFD factorization of the formal vector determinant into common pleiotropic and coprime coincidental factors, gradient vanishing equivalence, and realized witness ODE systems. (13 declarations; Madeira & Antoneli 2024)

**Sources**: [Madeira & Antoneli 2024](https://doi.org/10.1007/s00285-024-02117-5), *Homeostasis in networks with multiple inputs*; [Madeira & Antoneli 2022](https://doi.org/10.1007/s00332-022-09793-x), *Homeostasis in Networks with Multiple Input Nodes and Robustness in Bacterial Chemotaxis*


