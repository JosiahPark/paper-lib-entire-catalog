# Cluster Algebra

Area `PaperLib.Algebra.ClusterAlgebra` of DeepMind's PaperLib: 44 modules, 1,677 public theorems, 453 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlockUnfolding` | 59 | Sign-Coherent Blocks, Constant/Double-Constant Blocks, and Block Matrix Unfolding |
| `ChamberUniqueness` | 3 | Chamber Uniqueness of Cluster Variables and Finiteness of Finite-Type Cluster Algebras |
| `ClusterConeDisjoint` | 6 | Unimodular Lifting and Cluster-Chamber Disjointness |
| `CompatiblePair` | 34 | Berenstein-Zelevinsky Compatible Pairs and Index-Set Quantum Tori |
| `CompatiblePairMutation` | 42 | Berenstein-Zelevinsky Mutation and Permutation Action on Compatible Pairs |
| `CycleArcPhases` | 1 | Cycle-Arc Tail Reduction: Orientation and Zipping Phases |
| `CycleArcReduction` | 1 | Cycle-Arc Tail Reduction for Skew-Symmetric Exchange Matrices |
| `CycleArcZip` | 8 | Cycle-Arc and Triangle-Tail Zipping Lemmas |
| `CycleObstructions` | 9 | Four- and Five-Cycle Leaf Collapses and Minimal Cycle-Plus-Tail Obstructions |
| `Deg2BranchFull` | 1 | Full Degree-2 Interior-Branch Tree Reduction |
| `Deg2BranchZero` | 12 | Path-Branch Helpers and Left-Leaf Branch Reduction for Degree-2 Extensions |
| `DirectedContraction` | 4 | Directed Degree-2 Path Contraction and Cycle Obstructions |
| `Duality` | 95 | Tropical $g$-Vectors, First and Second Dualities, and Sign-Rectified Pairing |
| `DynkinTreeStructure` | 17 | Dynkin Tree Branch Structure and Sign-Invariant Reduction Helpers |
| `FiniteFanCoverage` | 3 | Cluster-Cone Determination, Finite-Fan Coverage, and Source Restriction |
| `FiniteTypeBackward` | 1 | Backward Direction of the Fomin--Zelevinsky Classification: Finiteness of `c`-Matrices |
| `FiniteTypeClassification` | 16 | Finite Type Classification of Skew-Symmetric Cluster Algebras |
| `FiniteTypeClusterFdn/ExchangeMatrixMutation` | 21 | Skew-Symmetrizable Exchange Matrices and Quiver Mutation |
| `FiniteTypeForward` | 15 | Forward Direction of the Fomin--Zelevinsky Finite-Type Classification |
| `FiniteTypeReduction` | 5 | Reduction of Connected Mutation-1-Bounded Matrices to Simply-Laced Dynkin Orientations |
| `FreeDilog` | 21 | Arbitrary-Rank Quantum Dilogarithm Rational Conjugation |
| `Generalized` | 92 | Generalized Cluster Algebras, Companion Matrices, and Reciprocal Exchange Polynomials |
| `GeneralizedIce` | 208 | Generalized Ice Cluster Seeds, Regular Pullbacks, Almost-Cluster 2-Cycles, and Log-Canonicality |
| `GeometricLaurent` | 14 | The Fomin--Zelevinsky Laurent Phenomenon for Geometric-Type Cluster Algebras |
| `GeometricSeed` | 66 | Geometric-Type Cluster Seeds, Subalgebras, and Universal Evaluation |
| `IceCluster` | 51 | Ice Cluster Seeds, Cluster Automorphisms, and Unimodular Kernel Extensions |
| `OrderedMutation` | 52 | Ordered-Ring Square Matrix Mutation and Mutation Classes |
| `Pentagon` | 99 | Rank-One Periodicity, the $A_2$ Pentagon Lyness Cycle, and Markov Cluster Dynamics |
| `QuantumClusterAlgebra` | 44 | Quantum Cluster Algebras, Mutation Isomorphisms, and Pointed Degrees |
| `QuantumSeed` | 42 | Quantum Cluster Seeds, Rational Dilogarithm Conjugation, and Quantum Exchange Relations |
| `QuasiCluster` | 56 | Quasi-Cluster Lattices, Seed Tori, Dual Mutations, and Quasi-Equivalence |
| `QuiverFolding` | 84 | Cluster Quivers, Node-Weighted Mutation, Commuting Mutations, and Quiver Folding |
| `Reddening` | 35 | Green and Red Cluster Vertices, Reddening Sequences, and Donaldson–Thomas Permutations |
| `ScatteringChamber` | 6 | Cluster-Chamber Constancy and Exact Facet Wall-Crossing |
| `Seed` | 113 | Cluster Monomials, Exchange Binomials, and Involutive Seed Mutation |
| `Subalgebra` | 44 | Cluster Subalgebras, Laurent Rings, and Upper Cluster Algebras |
| `TreeCollapseMoves` | 13 | Uniform Tree-Collapse Moves |
| `TreeExtensionSpan` | 1 | Linear Span of Tree Extensions |
| `TreeMutationReduction` | 1 | Chordless Cycles in Mutation-1-Bounded Matrices |
| `TruncatedLaurent` | 21 | Ray Wall Automorphism Action and Truncated Formal Laurent Series |
| `ValuedQuiver` | 35 | Valued Quivers and Combinatorial Mutation Rules |
| `WeightedQuiver` | 95 | Directed Weighted Quivers, Support-Graph Connectivity, and Mutation-Class Norm |
| `WideMatrix` | 46 | Wide Extended Exchange Matrices and Modified Matrix Mutation |
| `YSeed` | 85 | Tropical Coefficient Semifields, Normalized Ratios, and Fomin–Zelevinsky $Y$-Seed Dynamics |

### Sign-Coherent Blocks, Constant/Double-Constant Blocks, and Block Matrix Unfolding

`PaperLib.Algebra.ClusterAlgebra.BlockUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/BlockUnfolding.lean) · 59 public theorems · 18 definitions · 879 lines

This module develops sign-coherent integer matrix blocks, constant and double-constant block algebras, block group mutation on dependent sigma-indexed extended exchange matrices `Matrix (Σ i : K, Fin (d i)) ((Σ j : K, Fin (d j)) ⊕ M) ℤ`, and Felikson–Shapiro–Tumarkin block matrix unfoldings on top of `PaperLib.Algebra.ClusterAlgebra.QuiverFolding`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ClusterAlgebra.posPartMatrix`, `PaperLib.ClusterAlgebra.negPartMatrix`, `PaperLib.ClusterAlgebra.IsBlockSignCoherent`, `PaperLib.ClusterAlgebra.blockSign`: entrywise positive/negative matrix blocks, sign-coherence predicate, and block sign.
- `PaperLib.ClusterAlgebra.constantBlock`, `PaperLib.ClusterAlgebra.doubleConstantBlock`: constant and double-constant integer matrix blocks.
- `PaperLib.ClusterAlgebra.principalBlock`, `PaperLib.ClusterAlgebra.frozenBlock`, `PaperLib.ClusterAlgebra.HasBlockColSum`, `PaperLib.ClusterAlgebra.IsBlockSignCompatible`, `PaperLib.ClusterAlgebra.blockFiber`, `PaperLib.ClusterAlgebra.blockGroupMutate`, `PaperLib.ClusterAlgebra.blockGroupMutateWord`, `PaperLib.ClusterAlgebra.IsBlockUnfolding`: block projections, block column-sum/sign-compatibility predicates, group mutation, and Felikson–Shapiro–Tumarkin block unfoldings.
- `PaperLib.ClusterAlgebra.unfoldingExampleWeights`, `PaperLib.ClusterAlgebra.unfoldingExampleBase`, `PaperLib.ClusterAlgebra.unfoldingExampleFolded`, `PaperLib.ClusterAlgebra.unfoldingExampleBlockMatrix`: rank-$2$ skew-symmetrizable unfolding witness of total rank $5$ with weights `d = ![2, 3]`.

**Main results**

- `PaperLib.ClusterAlgebra.posPartMatrix_sub_negPartMatrix`, `PaperLib.ClusterAlgebra.posPartMatrix_mul_sub_negPartMatrix_mul_eq`, `PaperLib.ClusterAlgebra.two_smul_div_two_blockSign_mul`: signed block-product formula and exact divisibility by `2`.
- `PaperLib.ClusterAlgebra.isBlockSignCoherent_constantBlock`, `PaperLib.ClusterAlgebra.constantBlock_mul_constantBlock`, `PaperLib.ClusterAlgebra.posPartMatrix_constantBlock_mul_sub`, `PaperLib.ClusterAlgebra.isBlockSignCoherent_doubleConstantBlock`, `PaperLib.ClusterAlgebra.constantBlock_mul_doubleConstantBlock`, `PaperLib.ClusterAlgebra.posPartMatrix_constantBlock_mul_doubleConstantBlock`: sign coherence and signed product identities for constant and double-constant blocks.
- `PaperLib.ClusterAlgebra.blockGroupMutate_blockGroupMutate`, `PaperLib.ClusterAlgebra.principalBlock_blockGroupMutate`, `PaperLib.ClusterAlgebra.principalBlock_blockGroupMutate_of_ne_sign`, `PaperLib.ClusterAlgebra.frozenBlock_blockGroupMutate`, `PaperLib.ClusterAlgebra.frozenBlock_blockGroupMutate_of_ne_sign`, `PaperLib.ClusterAlgebra.constantBlock_blockGroupMutate`, `PaperLib.ClusterAlgebra.constantBlock_blockGroupMutateWord`, `PaperLib.ClusterAlgebra.doubleConstantBlock_blockGroupMutate`, `PaperLib.ClusterAlgebra.hasBlockColSum_blockGroupMutate`, `PaperLib.ClusterAlgebra.isBlockUnfolding_of_constantBlocks`: block group mutation rules, preservation of constant and double-constant blocks, and constant-block unfoldings.
- `PaperLib.ClusterAlgebra.card_unfoldingExampleIndex`, `PaperLib.ClusterAlgebra.isSkewSymmetrizer_unfoldingExampleFolded`, `PaperLib.ClusterAlgebra.unfoldingExampleFolded_not_skewSymmetric`, `PaperLib.ClusterAlgebra.isBlockUnfolding_unfoldingExample`: verification of the rank-$2$ unfolding witness.

**Literature-linked results**

- *theorem, close match* — Proves multiplication rules for constant and double-constant blocks, preservation of constant and double-constant block structure under block group mutation, and a skew-symmetrizable folded unfolding witness. (8 declarations; Felikson, Shapiro & Tumarkin 2011; Felikson, Shapiro & Tumarkin 2012)

**Sources**: [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Aigner 2013](https://doi.org/10.1007/978-3-319-00888-2), *Markov's Theorem and 100 Years of the Uniqueness Conjecture*; [Felikson, Shapiro & Tumarkin 2011](https://doi.org/10.1093/imrn/rnr072), *Cluster Algebras of Finite Mutation Type Via Unfoldings*; [Felikson, Shapiro & Tumarkin 2012](https://doi.org/10.4171/jems/329), *Skew-symmetric cluster algebras of finite mutation type*; [Fomin, Shapiro & Thurston 2008](https://doi.org/10.1007/s11511-008-0030-7), *Cluster algebras and triangulated surfaces. Part I: Cluster complexes*


### Chamber Uniqueness of Cluster Variables and Finiteness of Finite-Type Cluster Algebras

`PaperLib.Algebra.ClusterAlgebra.ChamberUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/ChamberUniqueness.lean) · 3 public theorems · 7 definitions · 1,473 lines

This module proves that cluster variables of a skew-symmetric cluster seed are uniquely determined by the `c`-matrix of the corresponding tropical `y`-seed, and combines this with `PaperLib.ClusterAlgebra.finite_cMatrix_of_acyclic_posDef` to prove the backward direction of the Fomin--Zelevinsky finite-type classification:

1. `PaperLib.ClusterAlgebra.universalGeometricSeed_x_eq_of_cMatrix_eq`: for the universal geometric seed on the principal wide matrix `W₀ = [B₀ | -I]`, equal `c`-matrices imply identical cluster tuples in `FractionRing (MvPolynomial (I ⊕ I) ℤ)`.
2. `PaperLib.ClusterAlgebra.clusterSeed_x_eq_of_cMatrix_eq`: specializing `f ↦ 1`, for any coefficient-free skew-symmetric cluster seed `s₀` with algebraically independent initial cluster variables over `ℚ`, equal `c`-matrices imply `(s₀.mutateWord w₁).x = (s₀.mutateWord w₂).x`.
3. `PaperLib.ClusterAlgebra.finite_clusterVariables_of_acyclic_posDef`: every skew-symmetric cluster seed whose diagram graph is acyclic and whose Cartan counterpart is positive definite has only finitely many cluster variables.

**Public declarations** (extracted from source; the module docstring lists none)

`principalWideMatrix`, `universalGeometricSeed_x_eq_of_cMatrix_eq`, `clusterSeed_x_eq_of_cMatrix_eq`, `finite_clusterVariables_of_acyclic_posDef`

**Literature-linked results**

- *theorem, close match* — Proves that cluster tuples are uniquely determined by their c-matrices via truncated Laurent scattering evaluation and deduces finiteness of cluster variables for acyclic positive-definite skew-symmetric seeds. (4 declarations; Gross, Hacking, Keel & Kontsevich 2018)

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*


### Unimodular Lifting and Cluster-Chamber Disjointness

`PaperLib.Algebra.ClusterAlgebra.ClusterConeDisjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/ClusterConeDisjoint.lean) · 6 public theorems · 0 definitions · 728 lines

Using the cluster-chamber constancy and facet wall-crossing theorems from `PaperLib.Algebra.ClusterAlgebra.ScatteringChamber`, this module establishes:

- `PaperLib.ClusterAlgebra.ySeedAtWord_unimodularLift_map_inl_full`: block structure of the lifted tropical `Y`-seed under mutable mutations `w.map Sum.inl`.
- `PaperLib.ClusterAlgebra.exists_lift_mem_clusterCone`: lifting a point in `clusterCone d B₀ w` to the unimodular lift `unimodularLiftMatrix B₀`.
- `PaperLib.ClusterAlgebra.exists_clusterCone_ek_sign`: every cluster chamber of an arbitrary skew-symmetrizable matrix lies strictly on one side of each coordinate hyperplane `e_k^⊥`.
- `PaperLib.ClusterAlgebra.clusterCone_eq_of_inter_nonempty`: any two intersecting open cluster cones coincide and have row-permuted `c`-matrices.

**Public declarations** (extracted from source; the module docstring lists none)

`ySeedAtWord_unimodularLift_map_inl_full`, `weightedDotQ_unimodularLift_inl`, `exists_large_inr_pos`, `exists_lift_mem_clusterCone`, `exists_clusterCone_ek_sign`, `clusterCone_eq_of_inter_nonempty`

**Literature-linked results**

- *theorem, close match* — Unimodular lift compatibility and disjointness of distinct reachable cluster cones for skew-symmetrizable exchange matrices. (3 declarations; Gross, Hacking, Keel & Kontsevich 2018)

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*


### Berenstein-Zelevinsky Compatible Pairs and Index-Set Quantum Tori

`PaperLib.Algebra.ClusterAlgebra.CompatiblePair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/CompatiblePair.lean) · 34 public theorems · 14 definitions · 563 lines

This module formalizes:

1. **Alternating index matrices, index-set quantum tori, bar-involution, and skew fraction fields**: `QuantumCluster.IsAlternatingIndexMatrix`, the induced bilinear form `QuantumCluster.indexForm` on `K →₀ ℤ`, the index-set quantum torus `QuantumCluster.IndexTorus`, monomial generators `QuantumCluster.torusGen` and `QuantumCluster.torusGenUnit`, quasi-commutation `QuantumCluster.torusGen_mul_torusGen_comm`, the Weyl-ordered product expansion `QuantumCluster.monomial_eq_weylOrderedProd`, the Laurent bar anti-involution `QuantumCluster.indexTorusBarEquiv` and `QuantumCluster.indexTorusBar`, and the Goldie skew fraction division ring `QuantumCluster.IndexSkewFrac`.
2. **Berenstein-Zelevinsky compatible matrix pairs `(Λ, B)`**: `QuantumCluster.CompatibleMatrixPair` on arbitrary (possibly infinite) index types `(K, Kex)` with mutable embedding `row : Kex ↪ K` and column-finite exchange matrix `B`, together with skew-symmetrizability `CompatibleMatrixPair.skew_symm` and bridges `toExchangeMatrix` and `toValuedQuiver`.

**Main declarations**

- `QuantumCluster.IsAlternatingIndexMatrix`, `QuantumCluster.indexForm`, `QuantumCluster.isAlternatingForm_indexForm`, `QuantumCluster.IndexTorus`, `QuantumCluster.torusGen`, `QuantumCluster.torusGenUnit`, `QuantumCluster.torusGen_mul_torusGen_comm`, `QuantumCluster.monomial_eq_weylOrderedProd`
- `QuantumCluster.indexTorusBarEquiv`, `QuantumCluster.indexTorusBar`, `QuantumCluster.IndexSkewFrac`, `QuantumCluster.ofIndexTorus`, `QuantumCluster.indexTorusGenFrac`, `QuantumCluster.indexTorusMonFrac`
- `QuantumCluster.CompatibleMatrixPair`, `QuantumCluster.CompatibleMatrixPair.skew_symm`, `QuantumCluster.CompatibleMatrixPair.diag_zero`, `QuantumCluster.CompatibleMatrixPair.toExchangeMatrix`, `QuantumCluster.CompatibleMatrixPair.toValuedQuiver`

**Literature-linked results**

- *theorem, close match* — Proves q-commutation relations of quantum torus generators, involutivity and monomial action of the bar-involution, and compatibility with underlying exchange matrices. (8 declarations; Berenstein & Zelevinsky 2004; Fock & Goncharov 2009)

**Sources**: [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Berenstein & Zelevinsky 2004](https://doi.org/10.1016/j.aim.2004.08.003), *Quantum cluster algebras*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*


### Berenstein-Zelevinsky Mutation and Permutation Action on Compatible Pairs

`PaperLib.Algebra.ClusterAlgebra.CompatiblePairMutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/CompatiblePairMutation.lean) · 42 public theorems · 13 definitions · 1,039 lines

This module formalizes Berenstein-Zelevinsky mutation and permutation equivariance for compatible matrix pairs `QuantumCluster.CompatibleMatrixPair` over arbitrary (possibly infinite) index sets `(K, Kex)`:

1. **Berenstein-Zelevinsky mutation `(Λ, B) ↦ (Eᵀ Λ E, E B F)`**: Transition matrices `QuantumCluster.bzMutateE` and `QuantumCluster.bzMutateF`, mutated pair `QuantumCluster.CompatibleMatrixPair.bzMutate` with `QuantumCluster.bzMutateB_eq_matrixMutation`, involutivity `QuantumCluster.CompatibleMatrixPair.bzMutate_bzMutate`, and word iteration `QuantumCluster.CompatibleMatrixPair.mutateWord`.
2. **Permutation action**: `QuantumCluster.CompatibleMatrixPair.permAct` for pairs `(π, π_ex)` commuting with `row`, and identity action `QuantumCluster.CompatibleMatrixPair.permAct_refl`.
3. **Non-degenerate finite and infinite witnesses**: Rank-2 (`B_2`) compatible pair `QuantumCluster.b2CompatiblePair`, mutation verification, negative incompatibility witness `QuantumCluster.not_compatible_b2_neg_Λ`, and infinite `ℕ`-indexed symplectic witness `QuantumCluster.infSymplecticCompatiblePair`.

**Main declarations**

- `QuantumCluster.bzMutateE`, `QuantumCluster.bzMutateF`, `QuantumCluster.bzMutateLambda`, `QuantumCluster.bzMutateB`, `QuantumCluster.bzMutateB_eq_matrixMutation`, `QuantumCluster.CompatibleMatrixPair.bzMutate`, `QuantumCluster.CompatibleMatrixPair.bzMutate_bzMutate`, `QuantumCluster.CompatibleMatrixPair.mutateWord`
- `QuantumCluster.CompatibleMatrixPair.permAct`, `QuantumCluster.CompatibleMatrixPair.permAct_refl`
- `QuantumCluster.b2CompatiblePair`, `QuantumCluster.not_compatible_b2_neg_Λ`, `QuantumCluster.infSymplecticCompatiblePair`, `QuantumCluster.infSymplecticCompatiblePair_non_trivial`

**Literature-linked results**

- *theorem, close match* — Proves preservation of Berenstein-Zelevinsky compatibility and skew-symmetrizer weights under mutation, word-concatenation laws, permutation equivariance, and B_2 mutation witnesses. (9 declarations; Berenstein & Zelevinsky 2004; Fock & Goncharov 2009)

**Sources**: [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Berenstein & Zelevinsky 2004](https://doi.org/10.1016/j.aim.2004.08.003), *Quantum cluster algebras*; [Assem, Schiffler & Shramchenko 2012](https://doi.org/10.1112/plms/pdr049), *Cluster automorphisms*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*


### Cycle-Arc Tail Reduction: Orientation and Zipping Phases

`PaperLib.Algebra.ClusterAlgebra.CycleArcPhases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/CycleArcPhases.lean) · 1 public theorems · 0 definitions · 1,102 lines

This module packages the orientation step (Step 1) and the two mutation zipping phases (Phase 1 via `cycle_zip_down` and Phase 2 via `triangle_tail_zip`) of the cycle-arc tail reduction for skew-symmetric, mutation-`1`-bounded exchange matrices.

**Public declarations** (extracted from source; the module docstring lists none)

`cycle_arc_tail_phases`

**Literature-linked results**

- *theorem, close match* — Packages tail orientation and Phase 1/Phase 2 zipping mutations for a cyclically oriented cycle with a degree-2 arc and pure path tail. (1 declaration; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Cycle-Arc Tail Reduction for Skew-Symmetric Exchange Matrices

`PaperLib.Algebra.ClusterAlgebra.CycleArcReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/CycleArcReduction.lean) · 1 public theorems · 4 definitions · 1,126 lines

This module proves the uniform cycle-arc tail reduction lemma (`cycle_arc_tail_reduce`) for skew-symmetric, mutation-`1`-bounded exchange matrices. Given a cyclically oriented cycle `c₀ -> c₁ -> c₂ -> c₃ -> ... -> c_{L-1} -> c₀` (`L ≥ 3`) with a pure path tail `c₀ - t₀ - ... - t_{s-1}` (`s ≥ 0`) at `c₀` and degree-`2` vertices `c₃, ..., c_{L-1}` (while `c₁` and `c₂` may carry arbitrary external attachments), mutating along `[c₀, c_{L-1}, ..., c₃, t₀, ..., t_{s-1}]` (after orienting the tail away from `c₀`):

1. cancels the edge `c₁ - c₂`, strictly decreasing the total edge count by `1`,
2. decreases `deg(c₁)` by `1` (replacing the two neighbors `c₀, c₂` of `c₁` with the single neighbor `if L = 3 then c₀ else c₃`), and
3. preserves connectedness and acyclicity of `G \ {c₁}` when `G \ {c₁}` is a tree.

**Public declarations** (extracted from source; the module docstring lists none)

`cycle_arc_tail_reduce`

**Literature-linked results**

- *theorem, close match* — Uniform mutation reduction cancelling an edge of a cyclically oriented cycle with a degree-2 arc and pure path tail while reducing deg(c1) by 1 and preserving the tree property of G \ {c1}. (1 declaration; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Cycle-Arc and Triangle-Tail Zipping Lemmas

`PaperLib.Algebra.ClusterAlgebra.CycleArcZip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/CycleArcZip.lean) · 8 public theorems · 0 definitions · 948 lines

This module proves the uniform cycle-arc tail reduction lemma (`cycle_arc_tail_reduce`) for skew-symmetric, mutation-`1`-bounded exchange matrices. Given a cyclically oriented cycle `c₀ -> c₁ -> c₂ -> c₃ -> ... -> c_{L-1} -> c₀` (`L ≥ 3`) with a pure path tail `c₀ - t₀ - ... - t_{s-1}` (`s ≥ 0`) at `c₀` and degree-`2` vertices `c₃, ..., c_{L-1}` (while `c₁` and `c₂` may carry arbitrary external attachments), mutating along `[c₀, c_{L-1}, ..., c₃, t₀, ..., t_{s-1}]` (after orienting the tail away from `c₀`):

1. cancels the edge `c₁ - c₂`, strictly decreasing the total edge count by `1`,
2. decreases `deg(c₁)` by `1` (replacing the two neighbors `c₀, c₂` of `c₁` with the single neighbor `if L = 3 then c₀ else c₃`), and
3. preserves connectedness and acyclicity of `G \ {c₁}` when `G \ {c₁}` is a tree.

**Public declarations** (extracted from source; the module docstring lists none)

`matMut_neg`, `matMutWord_neg`, `diagramGraph_neg`, `isMutationOneBounded_neg`, `matMut_apply_1b`, `matMut_eq_of_zero`, `triangle_tail_zip`, `cycle_zip_down`

**Literature-linked results**

- *theorem, close match* — Sign-flip equivariance of matrix mutation and inductive zipping lemmas for degree-2 cycle arcs and pure path tails attached to directed triangles. (8 declarations; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Four- and Five-Cycle Leaf Collapses and Minimal Cycle-Plus-Tail Obstructions

`PaperLib.Algebra.ClusterAlgebra.CycleObstructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/CycleObstructions.lean) · 9 public theorems · 2 definitions · 1,145 lines

Provides the two remaining local cycle-plus-tail tree-collapse moves together with explicit finite-step matrix mutation witnesses ruling out the two minimal cycle-plus-tail obstructions in the Fomin--Zelevinsky reduction of mutation-`1`-bounded skew-symmetric exchange matrices to trees:

- `PaperLib.ClusterAlgebra.exists_tree_of_four_cycle_two_leaves_tail`: Move (3), collapsing a single `4`-cycle with two single leaves and a path tail to a tree.
- `PaperLib.ClusterAlgebra.exists_tree_of_five_cycle_leaf`: Move (4), collapsing a single `5`-cycle with two degree-`2` vertices and a single leaf tail to a tree.
- `PaperLib.ClusterAlgebra.not_isMutationOneBounded_fiveCycle_E8`: a cyclically oriented `5`-cycle with a length-`2` tail at vertex `1` and leaves at vertices `3` and `4` (the `5`-cycle extension of `E₈`) is not mutation-`1`-bounded.
- `PaperLib.ClusterAlgebra.not_isMutationOneBounded_C6_two_leaves`: a cyclically oriented `6`-cycle with two leaves at distance `2` (vertices `0` and `2`) is not mutation-`1`-bounded.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_tree_of_five_cycle_leaf`, `not_isMutationOneBounded_fiveCycle_E8`, `not_isMutationOneBounded_C6_two_leaves`, `exists_tree_of_four_cycle_two_leaves_tail`, `exists_tree_of_six_cycle_leaf`, `not_isMutationOneBounded_E5_fan`, `not_isMutationOneBounded_C5_adj_leaves`, `not_isMutationOneBounded_C6_adj_leaves`, `not_isMutationOneBounded_C7_leaves_0_3`

**Literature-linked results**

- *theorem, close match* — Cycle leaf collapse moves (4-, 5-, and 6-cycles) and explicit finite-step mutation witnesses ruling out minimal non-2-finite cycle-plus-tail and 3-triangle fan configurations. (9 declarations; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Full Degree-2 Interior-Branch Tree Reduction

`PaperLib.Algebra.ClusterAlgebra.Deg2BranchFull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/Deg2BranchFull.lean) · 1 public theorems · 0 definitions · 1,184 lines

This module completes the degree-2 tree-extension reduction when the unique branch vertex `p j` of the simply-laced Dynkin tree `T = diagramGraph B \ {v₀}` lies strictly inside the cycle path `p 0 - ... - p m`, combining `exists_tree_of_deg2_branch_pos_left_zero` with the two-nonleaf `a₁ = 2` cases (`m = 2, 3, 4`) and both cycle orientations `σ ∈ {1, -1}`.

**Main results**

- `PaperLib.ClusterAlgebra.exists_tree_of_deg2_branch`: reduces any degree-2 interior-branch tree extension of a simply-laced Dynkin tree to a tree by matrix mutations.

**Literature-linked results**

- *theorem, close match* — Reduction to a tree for general degree-2 tree extensions whose unique degree-3 branch vertex lies strictly inside the cycle path. (1 declaration; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Path-Branch Helpers and Left-Leaf Branch Reduction for Degree-2 Extensions

`PaperLib.Algebra.ClusterAlgebra.Deg2BranchZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/Deg2BranchZero.lean) · 12 public theorems · 1 definitions · 1,489 lines

Develops tree-path branch disjointness and arm-cardinality lemmas together with the left-leaf subcase of the degree-2 branch-vertex reduction (`s₀ = 0`) in the Fomin--Zelevinsky finite-type classification.

**Main results**

- `PaperLib.ClusterAlgebra.exists_tree_of_deg2_branch_pos_left_zero`: reduces a positively oriented degree-2 extension whose unique degree-3 tree vertex lies on the interior of the connecting path and whose left endpoint is a leaf in the tree to a mutation-equivalent tree.

**Literature-linked results**

- *theorem, close match* — Tree-path branch utilities and reduction to a tree for degree-2 tree extensions whose unique branch vertex lies in the cycle interior with a leaf cycle endpoint. (12 declarations; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Directed Degree-2 Path Contraction and Cycle Obstructions

`PaperLib.Algebra.ClusterAlgebra.DirectedContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/DirectedContraction.lean) · 4 public theorems · 8 definitions · 1,012 lines

This module establishes the directed degree-2 path contraction reduction for skew-symmetric, mutation-1-bounded exchange matrices and uses it to rule out two infinite families of forbidden induced submatrices:

- `PaperLib.ClusterAlgebra.contract_directed_deg2` and `contract_directed_path`: mutating along a directed degree-2 path contracts it to a single directed edge while preserving skew-symmetry, mutation-1-boundedness, and all other matrix entries.
- `PaperLib.ClusterAlgebra.not_isMutationOneBounded_three_cycle_fan`: three internally disjoint cyclically oriented cycles sharing a common directed edge cannot be mutation-1-bounded.
- `PaperLib.ClusterAlgebra.not_isMutationOneBounded_C_ge7_leaves_0_3`: a cyclically oriented cycle of length `L ≥ 7` with leaves attached at vertices at distance `3` cannot be mutation-1-bounded.

**Public declarations** (extracted from source; the module docstring lists none)

`contract_directed_deg2`, `contract_directed_path`, `not_isMutationOneBounded_three_cycle_fan`, `not_isMutationOneBounded_C_ge7_leaves_0_3`

**Literature-linked results**

- *theorem, close match* — Directed degree-2 path contraction and the forbidden 3-cycle fan and C_{>=7} with distance-3 leaves obstructions for skew-symmetric mutation-1-bounded exchange matrices. (4 declarations; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Tropical $g$-Vectors, First and Second Dualities, and Sign-Rectified Pairing

`PaperLib.Algebra.ClusterAlgebra.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/Duality.lean) · 95 public theorems · 10 definitions · 1,407 lines

Develops Fomin–Zelevinsky tropical $g$-vectors and $g$-matrices, $\hat{c}$-vectors, sign-rectified $c^+$- and $\hat{c}^+$-vectors, Nakanishi–Zelevinsky tropical $c$-matrix duality for $-B_0^T$, and the Fomin–Zelevinsky / Nakanishi–Zelevinsky first and second dualities on top of `PaperLib.Algebra.ClusterScattering.TropicalSeed` and `PaperLib.Algebra.ClusterScattering.ScatteringSignCoherence`:

1. **Negation and transpose equivariance of matrix mutation**: `ClusterAlgebra.squareMatrixMutation_neg`, `ClusterAlgebra.squareMatrixMutation_neg_transpose`, `ClusterAlgebra.matrixAtWord_neg`, `ClusterAlgebra.matrixAtWord_transpose`, `ClusterAlgebra.matrixAtWord_neg_transpose`, `Matrix.IsSkewSymmetrizer.transpose`, and `Matrix.IsSkewSymmetrizer.neg_transpose`.
2. **Tropical $g$-matrices, $g$-vectors, $\hat{c}$-vectors, and sign-rectified vectors**: `ClusterAlgebra.gMatrixStep`, `ClusterAlgebra.gMatrix`, `ClusterAlgebra.gVector`, `ClusterAlgebra.cHatVector`, `ClusterAlgebra.signRectifiedCVector`, and `ClusterAlgebra.signRectifiedCHatVector`, together with equivalence between positive-part, negative-part, and sign-coherent $g$-matrix updates.
3. **First duality and sign-coherent $g$-vector dynamics**: nonnegativity and pivot invariance of `ClusterAlgebra.signRectifiedCVector` and `ClusterAlgebra.signRectifiedCHatVector`, Fomin–Zelevinsky first duality `ClusterAlgebra.gMatrix_mul_matrixAtWord`, simplified sign-coherent $g$-vector recurrence `ClusterAlgebra.gVector_append_singleton_same_of_isSkewSymmetrizer`, and two-step involutivity `ClusterAlgebra.ySeedAtWord_append_pair_same` and `ClusterAlgebra.gMatrix_append_pair_same`.
4. **Weighted pairing, Nakanishi–Zelevinsky $c$-matrix duality, and second duality**: `ClusterAlgebra.weightedInnerProd` with symmetry, bilinearity, and skew-symmetry of `B_w.mulVec`, tropical $c$-matrix duality `ClusterAlgebra.diagonal_mul_cMatrix_neg_transpose`, integer-cleared second duality `ClusterAlgebra.transpose_gMatrix_mul_diagonal_mul_transpose_cMatrix` and `ClusterAlgebra.weightedInnerProd_gVector_cMatrix`, exact `GL_K(ℤ)` inverse duality `ClusterAlgebra.cMatrix_neg_transpose_mul_gMatrix` and `ClusterAlgebra.gMatrix_mul_cMatrix_neg_transpose`, and unimodularity `ClusterAlgebra.det_gMatrix`.
5. **Nontrivial positive and negative witnesses**: rank-two `(1, 4)` witness `ClusterAlgebra.b14ExchangeMatrix` verifying concrete $c$-, $g$-, and mixed-sign $\hat{c}^+$-vectors along `[0, 1, 0]` (refuting sign-coherence of $\hat{c}^+$), paired with polymorphic `[Nontrivial K]` positive and negative witnesses showing failure of first duality and $g$-matrix unimodularity without skew-symmetrizability.

**Main declarations**

- `ClusterAlgebra.squareMatrixMutation_neg`, `ClusterAlgebra.squareMatrixMutation_neg_transpose`, `ClusterAlgebra.matrixAtWord_neg`, `ClusterAlgebra.matrixAtWord_transpose`, `ClusterAlgebra.matrixAtWord_neg_transpose`, `Matrix.IsSkewSymmetrizer.transpose`, `Matrix.IsSkewSymmetrizer.neg_transpose`
- `ClusterAlgebra.gMatrixStep`, `ClusterAlgebra.gMatrix`, `ClusterAlgebra.gVector`, `ClusterAlgebra.cHatVector`, `ClusterAlgebra.signRectifiedCVector`, `ClusterAlgebra.signRectifiedCHatVector`
- `ClusterAlgebra.signRectifiedCVector_nonneg`, `ClusterAlgebra.cVectorSign_cMatrix_append_singleton_same`, `ClusterAlgebra.signRectifiedCVector_append_singleton_same`, `ClusterAlgebra.signRectifiedCHatVector_append_singleton_same`, `ClusterAlgebra.gMatrix_mul_matrixAtWord`, `ClusterAlgebra.gVector_append_singleton_same_of_isSkewSymmetrizer`, `ClusterAlgebra.gMatrix_append_pair_same`
- `ClusterAlgebra.weightedInnerProd`, `ClusterAlgebra.mul_cMatrix_neg_transpose_apply`, `ClusterAlgebra.diagonal_mul_cMatrix_neg_transpose`, `ClusterAlgebra.weightedInnerProd_gVector_cMatrix`, `ClusterAlgebra.transpose_gMatrix_mul_diagonal_mul_transpose_cMatrix`, `ClusterAlgebra.cMatrix_mul_diagonal_mul_gMatrix`, `ClusterAlgebra.cMatrix_neg_transpose_mul_gMatrix`, `ClusterAlgebra.gMatrix_mul_cMatrix_neg_transpose`, `ClusterAlgebra.det_gMatrix`, `ClusterAlgebra.isUnit_det_gMatrix`
- `ClusterAlgebra.b14ExchangeMatrix`, `ClusterAlgebra.b14Symmetrizer`, `ClusterAlgebra.not_isSignCoherentVec_signRectifiedCHatVector_b14ExchangeMatrix`, `ClusterAlgebra.exists_skewSymmetrizable_not_isSignCoherentVec_signRectifiedCHatVector`, `ClusterAlgebra.exists_zero_diag_not_firstDuality_and_not_isUnit_det_gMatrix`

**Literature-linked results**

- *theorem, exact match* — Proves agreement of the positive-part and negative-part tropical g-vector mutation recurrences whenever the first-duality identity G_w B_w = B_0 C_w^T holds. (1 declaration; Fomin & Zelevinsky 2007)
- *theorem, exact match* — First tropical duality G_w(B_0) B_w(B_0) = B_0 C_w(B_0)^T for skew-symmetrizable initial exchange matrices, proved unconditionally using sign coherence of c-vectors. (1 declaration; Fomin & Zelevinsky 2007)
- *theorem, exact match* — Unimodularity det G_w(B_0) = (-1)^|w| of tropical g-matrices for skew-symmetrizable exchange matrices. (2 declarations; Fomin & Zelevinsky 2007)
- *theorem, exact match* — Sign-rectified c^+-vectors, entrywise non-negativity, and invariance under mutation at the pivot direction. (3 declarations; Nakanishi & Zelevinsky 2012)
- *theorem, exact match* — Sign-coherent tropical g-vector mutation recurrence eliminating the explicit B_0 C_w term via the tropical sign of row k of C_w(B_0). (1 declaration; Nakanishi & Zelevinsky 2012)
- *theorem, broader than source* — Tropical c-matrix Langlands duality D C_w(-B_0^T) = C_w(B_0) D; Nakanishi-Zelevinsky assume sign coherence as a hypothesis, whereas the Lean theorem holds unconditionally for all skew-symmetrizable B_0 via Gross-Hacking-Keel-Kontsevich sign coherence. (1 declaration; Nakanishi & Zelevinsky 2012)
- *theorem, broader than source* — Second tropical duality C_w(-B_0^T) G_w(B_0) = I_K and d-weighted orthogonality G_w(B_0)^T D C_w(B_0)^T = D, proved unconditionally for skew-symmetrizable B_0 without assuming sign coherence as an external hypothesis. (3 declarations; Nakanishi & Zelevinsky 2012)

**Sources**: [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Nakanishi & Zelevinsky 2012](https://doi.org/10.1090/conm/565/11159), *On tropical dualities in cluster algebras*; [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*


### Dynkin Tree Branch Structure and Sign-Invariant Reduction Helpers

`PaperLib.Algebra.ClusterAlgebra.DynkinTreeStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/DynkinTreeStructure.lean) · 17 public theorems · 5 definitions · 1,119 lines

Develops the combinatorial tree-branch decomposition of simply-laced Dynkin trees (`A_n`, `D_n`, `E_6`, `E_7`, `E_8`), non-cut vertex existence for finite connected graphs, edge-count splitting under vertex removal, embedding equivariance of matrix mutation words, and the signed wrapper `cycle_arc_tail_reduce_pm` for `cycle_arc_tail_reduce`.

**Main declarations**

- `PaperLib.ClusterAlgebra.matMutWord_submatrix_emb`: matrix mutation words commute with induced submatrix restriction along an embedding.
- `PaperLib.ClusterAlgebra.cycle_arc_tail_reduce_pm`: signed version of `cycle_arc_tail_reduce` accepting either orientation `σ ∈ {1, -1}` of the chordless cycle.
- `PaperLib.ClusterAlgebra.exists_noncut_vertex`: every finite connected graph with at least two vertices admits a non-cut vertex.
- `PaperLib.ClusterAlgebra.edgeCard_eq_induce_add_degree`: edge cardinality decomposes into the induced graph on `{x | x ≠ v₀}` plus the degree of `v₀`.
- `PaperLib.ClusterAlgebra.treeBranch`, `PaperLib.ClusterAlgebra.armCard`, `PaperLib.ClusterAlgebra.treeBranch_adj_disjoint`, `PaperLib.ClusterAlgebra.extract_path_tail`: branch components of a tree behind a directed edge and pure path-tail extraction when all branch vertices have degree at most `2`.
- `PaperLib.ClusterAlgebra.simplyLaced_dynkin_tree_structure`: degree bound `≤ 3`, uniqueness of a degree-`3` branch vertex, and arm-cardinality constraints for simply-laced Dynkin trees.

**Literature-linked results**

- *theorem, close match* — Tree branch decomposition, path-tail extraction, non-cut vertex existence, sign-symmetric cycle-arc reduction, and degree/arm-size classification for simply-laced Dynkin trees. (19 declarations; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Cluster-Cone Determination, Finite-Fan Coverage, and Source Restriction

`PaperLib.Algebra.ClusterAlgebra.FiniteFanCoverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/FiniteFanCoverage.lean) · 3 public theorems · 0 definitions · 988 lines

Establishes three structural properties of skew-symmetric cluster fans used in the backward direction of the Fomin--Zelevinsky finite-type classification:

1. **Cluster-cone determination (`exists_perm_cMatrix_of_clusterCone_eq`)**: Two mutation words with equal cluster cones have row-permuted $c$-matrices.
2. **Finite-fan coverage (`exists_clusterCone_of_finite_cMatrix`)**: When a skew-symmetric exchange matrix `B₀` has only finitely many reachable $c$-matrices, every rational vector outside the finitely many $c$-vector hyperplanes lies in some cluster cone.
3. **Source restriction (`source_pos_cone_cMatrix_finite`)**: If `k` is a source of a skew-symmetric matrix `B` and the induced submatrix on `{x // x ≠ k}` has finitely many reachable $c$-matrices, then only finitely many $c$-matrices of `B` have cluster cone contained in `{q | 0 < q k}`.

**Main results**

- `PaperLib.ClusterAlgebra.exists_perm_cMatrix_of_clusterCone_eq`
- `PaperLib.ClusterAlgebra.exists_clusterCone_of_finite_cMatrix`
- `PaperLib.ClusterAlgebra.source_pos_cone_cMatrix_finite`

**Literature-linked results**

- *theorem, close match* — Relates cluster cone equality to column permutations of c-matrices, proves full ambient coverage when reachable c-matrices are finite, and bounds c-matrices in the source-positive half-space. (3 declarations; Gross, Hacking, Keel & Kontsevich 2018)

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*


### Backward Direction of the Fomin--Zelevinsky Classification: Finiteness of `c`-Matrices

`PaperLib.Algebra.ClusterAlgebra.FiniteTypeBackward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/FiniteTypeBackward.lean) · 1 public theorems · 1 definitions · 1,001 lines

Proves that every skew-symmetric orientation `B` of an acyclic positive-definite Cartan matrix (in particular, every quiver orientation of a simply-laced Dynkin diagram) has only finitely many reachable $c$-matrices `{(ySeedAtWord B w).cMatrix | w : List I}`.

**Main results**

- `PaperLib.ClusterAlgebra.finite_cMatrix_of_acyclic_posDef`

**Literature-linked results**

- *theorem, close match* — Proves that every skew-symmetric exchange matrix with acyclic diagram graph and positive-definite Cartan counterpart has only finitely many reachable c-matrices. (1 declaration; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Finite Type Classification of Skew-Symmetric Cluster Algebras

`PaperLib.Algebra.ClusterAlgebra.FiniteTypeClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/FiniteTypeClassification.lean) · 16 public theorems · 8 definitions · 779 lines

Formalizes the skew-symmetric exchange matrix of a finite quiver without loops or $2$-cycles, quiver orientations of simply-laced Dynkin diagrams, mutation equivalence of integer exchange matrices, a complete proof of the Fomin–Zelevinsky finite-type classification theorem for simply-laced cluster algebras under standard Lean axioms, and witnesses verifying finiteness in type $A_2$, infiniteness for the Markov cyclic quiver, and hypothesis sharpness.

**Main declarations**

- `ClusterAlgebra.quiverExchangeMatrix`, `ClusterAlgebra.quiverExchangeMatrix_apply`, `ClusterAlgebra.transpose_quiverExchangeMatrix`: skew-symmetric exchange matrix `B_Q` of a finite quiver without loops or $2$-cycles.
- `ClusterAlgebra.IsQuiverOrientationOfCartan`: predicate asserting that an integer matrix `B` is a skew-symmetric orientation of a Cartan matrix `C`.
- `ClusterAlgebra.MatrixMutationStep`, `ClusterAlgebra.MatrixMutationEquiv`, `ClusterAlgebra.matrixMutationEquiv_refl`, `ClusterAlgebra.matrixMutationEquiv_symm`, `ClusterAlgebra.matrixMutationEquiv_trans`: mutation equivalence of square integer matrices up to index relabeling.
- `ClusterAlgebra.fominZelevinsky_finiteType_iff`: Fomin–Zelevinsky finite-type classification theorem for skew-symmetric connected cluster seeds with algebraically independent initial cluster variables.
- `ClusterAlgebra.isFiniteType_a2_witness`, `ClusterAlgebra.isInfinite_markov_witness`, `ClusterAlgebra.markov_zero_finite_sharpness`: base-case, infinite-type, and sharpness theorems under standard Lean axioms.

**Literature-linked results**

- *theorem, narrower than source* — Formally proved under standard Lean axioms. Specializes Fomin-Zelevinsky's finite-type classification of all skew-symmetrizable cluster algebras by Cartan-Killing Dynkin types to coefficient-free skew-symmetric connected seeds over characteristic-zero fields classified by simply-laced Dynkin diagrams (A_n, D_n, E_6, E_7, E_8). (1 declaration; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*; [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Fomin, Shapiro & Thurston 2008](https://doi.org/10.1007/s11511-008-0030-7), *Cluster algebras and triangulated surfaces. Part I: Cluster complexes*; [Williams 2013](https://doi.org/10.1090/s0273-0979-2013-01417-4), *Cluster algebras: an introduction*; [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*


### Skew-Symmetrizable Exchange Matrices and Quiver Mutation

`PaperLib.Algebra.ClusterAlgebra.FiniteTypeClusterFdn.ExchangeMatrixMutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/FiniteTypeClusterFdn/ExchangeMatrixMutation.lean) · 21 public theorems · 11 definitions · 687 lines

This module develops the foundational theory of skew-symmetrizable integer exchange matrices, Fomin-Zelevinsky matrix mutation, mutation equivalence classes, the Cartan companion matrix, and the 2-finite condition.

**Main Definitions**

- `IsSkewSymmetrizer`: a positive integer diagonal symmetrizer `d` for an integer matrix `B`.
- `IsSkewSymmetrizable`: existence of a positive integer diagonal symmetrizer.
- `mutate`: Fomin-Zelevinsky matrix mutation `μ_k(B)` at an index `k`.
- `mutateSeq` and `MutationEquiv`: iterated mutation along a sequence of indices and the resulting equivalence relation on integer matrices.
- `cartanCompanion`: the generalized Cartan matrix `A(B)` associated to an exchange matrix `B`.
- `IsSinkOrSource`: vertices whose incident column entries all have the same sign.
- `IsTwoFinite`: the condition `|B'_{ij} B'_{ji}| ≤ 3` across all matrices `B'` in the mutation equivalence class of `B`.

**Main Results**

- `mutate_involutive`: matrix mutation is an involution (`μ_k(μ_k(B)) = B`).
- `IsSkewSymmetrizer.mutate`: mutation preserves skew-symmetrizability with the same symmetrizer.
- `det_mutate` and `det_eq_of_mutationEquiv`: mutation preserves the determinant.
- `mutationEquiv_equivalence`: mutation equivalence is an equivalence relation.
- `cartanCompanion_isSymmetrizableCartan`: the Cartan companion of a skew-symmetrizable matrix is a symmetrizable generalized Cartan matrix with the same symmetrizer.
- `cartanCompanion_mutate_of_isSinkOrSource`: mutating at a sink or source preserves `A(B)`.
- `isTwoFinite_principal_submatrix`: every principal submatrix of a 2-finite matrix is 2-finite.
- `finite_mutationClass_of_isTwoFinite`: every 2-finite skew-symmetrizable matrix on a finite index type has a finite mutation equivalence class.
- `isTwoFinite_rank_two_iff`: a `2 × 2` skew-symmetrizable matrix is 2-finite iff `|B 0 1 * B 1 0| ≤ 3`.
- `no_transitive_triangle_of_isTwoFinite`: a 2-finite skew-symmetrizable matrix contains no non-cyclic (transitive) oriented triangle.

**Literature-linked results**

- *theorem, exact match* — Wave-D textbook foundation module (ExchangeMatrixMutation): Skew-Symmetrizable Exchange Matrices and Quiver Mutation (686 lines, 20 verified public declarations, standard Lean axioms only). (20 declarations; source)

**Sources**: source


### Forward Direction of the Fomin--Zelevinsky Finite-Type Classification

`PaperLib.Algebra.ClusterAlgebra.FiniteTypeForward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/FiniteTypeForward.lean) · 15 public theorems · 13 definitions · 1,498 lines

Proves the forward direction of the Fomin--Zelevinsky finite-type classification for coefficient-free, connected, skew-symmetric cluster seeds over fields of characteristic zero with algebraically independent initial cluster variables, under standard Lean axioms.

**Main definitions**

- `PaperLib.ClusterAlgebra.IsMutationOneBounded`: every exchange matrix mutation-equivalent to `B` has entries in `{-1, 0, 1}`.

**Main results**

- `PaperLib.ClusterAlgebra.clusterVariables_mutate_eq` and `PaperLib.ClusterAlgebra.clusterVariables_mutateWord_eq`: mutation invariance of `clusterVariables` for skew-symmetric algebraically independent seeds.
- `PaperLib.ClusterAlgebra.clusterVariables_reindex_eq`: reindexing invariance of `clusterVariables`.
- `PaperLib.ClusterAlgebra.isMutationOneBounded_of_clusterVariables_finite`: finiteness of `clusterVariables` implies `IsMutationOneBounded s₀.B`.
- `PaperLib.ClusterAlgebra.exists_dynkin_of_isTree_of_isMutationOneBounded`: every mutation-$1$-bounded tree is isomorphic to a valid simply-laced Dynkin diagram.

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Reduction of Connected Mutation-1-Bounded Matrices to Simply-Laced Dynkin Orientations

`PaperLib.Algebra.ClusterAlgebra.FiniteTypeReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/FiniteTypeReduction.lean) · 5 public theorems · 0 definitions · 865 lines

This module completes the forward direction of the Fomin--Zelevinsky finite-type classification for connected skew-symmetric exchange matrices.

**Main results**

- `PaperLib.ClusterAlgebra.exists_tree_of_isMutationOneBounded`: every connected, skew-symmetric, mutation-1-bounded integer matrix `B` on a nonempty finite index type `K` is mutation-equivalent to a matrix whose diagram graph is a tree.
- `PaperLib.ClusterAlgebra.exists_dynkin_orientation_of_isMutationOneBounded`: every such `B` is mutation-equivalent (up to relabeling) to a skew-symmetric quiver orientation of the Cartan matrix of a valid simply-laced Dynkin diagram (`A_n`, `D_n`, `E_6`, `E_7`, or `E_8`).

**Literature-linked results**

- *theorem, close match* — Complete forward direction of the Fomin-Zelevinsky finite-type classification for skew-symmetric exchange matrices: every connected skew-symmetric mutation-1-bounded matrix is mutation-equivalent to a quiver orientation of a valid simply-laced Dynkin diagram. (5 declarations; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Arbitrary-Rank Quantum Dilogarithm Rational Conjugation

`PaperLib.Algebra.ClusterAlgebra.FreeDilog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/FreeDilog.lean) · 21 public theorems · 5 definitions · 568 lines

This module lifts the quantum dilogarithm rational conjugation construction from `PaperLib.Algebra.ClusterAlgebra.QuantumSeed` (previously restricted to finite-rank free lattices `[Module.Finite ℤ Λ]`) to arbitrary-rank free lattices `[Module.Free ℤ Λ]` in the Goldie skew fraction division ring `QuantumTorus.LatticeTorus.FreeSkewFrac`.

**Main declarations**

- `QuantumCluster.freePosTail_ne_zero`, `QuantumCluster.freeNegNumer_ne_zero`
- `QuantumCluster.freeDilogStepUnit`, `QuantumCluster.val_freeDilogStepUnit`, `QuantumCluster.freeMonUnitFrac`, `QuantumCluster.val_freeMonUnitFrac`, `QuantumCluster.freeDilogStepUnit_mul_freeMonUnitFrac`
- `QuantumCluster.freeDilogCocycle`, `QuantumCluster.freeDilogCocycle_zero`, `QuantumCluster.freeDilogCocycle_neg_one`, `QuantumCluster.freeDilogCocycle_one`, `QuantumCluster.freeDilogCocycle_sub_one`, `QuantumCluster.freeDilogCocycle_add_one`, `QuantumCluster.freeDilogCocycle_mul_freeMonUnitFrac`
- `QuantumCluster.freeDilogConjTorusHom`, `QuantumCluster.freeDilogConjTorusHom_monomial`, `QuantumCluster.freeDilogConjTorusHom_of_zero`, `QuantumCluster.freeDilogConjTorusHom_of_neg_one`, `QuantumCluster.freeDilogConjTorusHom_of_one`, `QuantumCluster.freeDilogConjTorusHom_injective`
- `QuantumCluster.freeDilogConjSkewFracAlgEquiv`, `QuantumCluster.freeDilogConjSkewFracAlgEquiv_ofFreeTorus`, `QuantumCluster.freeDilogConjSkewFracAlgEquiv_monomial`

**Literature-linked results**

- *theorem, close match* — Proves q-difference commutation relations for quantum dilogarithm factors, injectivity of the twisted torus embedding, and monomial conjugation formulas in the skew fraction field. (7 declarations; Faddeev & Kashaev 1994; Fock & Goncharov 2009; Keller 2011)

**Sources**: [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Faddeev & Kashaev 1994](https://doi.org/10.1142/s0217732394000447), *Quantum dilogarithm*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Keller 2011](https://doi.org/10.4171/101-1/3), *On cluster theory and quantum dilogarithm identities*


### Generalized Cluster Algebras, Companion Matrices, and Reciprocal Exchange Polynomials

`PaperLib.Algebra.ClusterAlgebra.Generalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/Generalized.lean) · 92 public theorems · 19 definitions · 966 lines

Flags: 4 formalization caveats

Formalizes Chekhov--Shapiro / Nakanishi--Rupel coefficient-free generalized cluster algebras with ground-ring exchange parameters on top of `PaperLib.Algebra.ClusterAlgebra.Seed`, `PaperLib.Algebra.ClusterAlgebra.Subalgebra`, `PaperLib.Algebra.ClusterScattering.CartanWeyl`, and `TauCeti.LinearAlgebra.RootSystem.DynkinType`:

1. **Generalized matrix mutation and right companion matrices**: `TauCeti.generalizedMatrixMutation` with equivalence to the asymmetric Chekhov--Shapiro formula, agreement with ordinary `TauCeti.matrixMutation` at `r k = 1`, involutivity, negation and submatrix equivariance, skew-symmetrizer preservation, and the right companion `TauCeti.rightCompanion` intertwining generalized and ordinary matrix mutation while transporting skew-symmetrizers.
2. **Reciprocal exchange polynomials and generalized tuple mutation**: `TauCeti.IsReciprocalCoeffs`, the homogeneous exchange polynomial `TauCeti.generalizedExchangePoly` with homomorphism equivariance, specialization to `clusterExchangeBinomial`, diagonal independence, negation and mutation invariance under reciprocity, univariate factorization, and `TauCeti.generalizedTupleMutation` with its exchange relation, equivariance, and involutivity.
3. **Bundled generalized cluster seeds and generalized cluster algebras**: `TauCeti.GeneralizedClusterSeed` with `mutate`, `mutateWord`, `mutate_mutate`, homomorphism pushforward `map`, `clusterVariables`, `clusterAlgebra`, exact image theorems, and the specialization bridge `toClusterSeed`.
4. **Rank-two $C_2$ and non-reciprocal witnesses over `ℚ`**: a type-$C_2$ generalized cluster seed realizing `(DynkinType.C 2).cartanMatrix` via its right companion's Cartan counterpart, paired with a non-reciprocal triple `![1, 2, 3]` and a `Fin 2` seed refuting involutivity without reciprocity.

**Main declarations**

- `TauCeti.generalizedMatrixMutation`, `TauCeti.generalizedMatrixMutation_apply_of_ne_eq_add`, `TauCeti.generalizedMatrixMutation_one`, `TauCeti.generalizedMatrixMutation_generalizedMatrixMutation`, `TauCeti.generalizedMatrixMutation_involutive`, `TauCeti.generalizedMatrixMutation_neg`, `TauCeti.generalizedMatrixMutation_submatrix`, `Matrix.IsSkewSymmetrizer.generalizedMatrixMutation`
- `TauCeti.rightCompanion`, `TauCeti.rightCompanion_eq_mul_diagonal`, `TauCeti.rightCompanion_one`, `TauCeti.rightCompanion_generalizedMatrixMutation`, `Matrix.IsSkewSymmetrizer.rightCompanion`
- `TauCeti.IsReciprocalCoeffs`, `TauCeti.isReciprocalCoeffs_iff`, `TauCeti.isReciprocalCoeffs_map`, `TauCeti.generalizedExchangePoly`, `TauCeti.map_generalizedExchangePoly`, `TauCeti.generalizedExchangePoly_eq_clusterExchangeBinomial`, `TauCeti.generalizedExchangePoly_congr_of_diag_eq_zero`, `TauCeti.generalizedExchangePoly_neg_of_reciprocal`, `TauCeti.generalizedExchangePoly_generalizedMatrixMutation_same`, `TauCeti.generalizedExchangePoly_eq_mul_eval`
- `TauCeti.generalizedTupleMutation`, `TauCeti.mul_generalizedTupleMutation_same`, `TauCeti.map_generalizedTupleMutation`, `TauCeti.generalizedTupleMutation_generalizedTupleMutation`
- `TauCeti.GeneralizedClusterSeed`, `TauCeti.GeneralizedClusterSeed.mutate`, `TauCeti.GeneralizedClusterSeed.mutateWord`, `TauCeti.GeneralizedClusterSeed.mutate_mutate`, `TauCeti.GeneralizedClusterSeed.map`, `TauCeti.GeneralizedClusterSeed.map_mutate`, `TauCeti.GeneralizedClusterSeed.map_mutateWord`, `TauCeti.GeneralizedClusterSeed.clusterVariables`, `TauCeti.GeneralizedClusterSeed.clusterAlgebra`, `TauCeti.GeneralizedClusterSeed.map_clusterVariables`, `TauCeti.GeneralizedClusterSeed.map_clusterAlgebra`, `TauCeti.GeneralizedClusterSeed.map_clusterAlgebra_int`, `TauCeti.GeneralizedClusterSeed.toClusterSeed`, `TauCeti.GeneralizedClusterSeed.toClusterSeed_mutate`
- `TauCeti.c2GeneralizedMatrix`, `TauCeti.c2Multiplicity`, `TauCeti.c2GeneralizedSeed`, `TauCeti.isReciprocalCoeffs_c2GeneralizedSeed`, `TauCeti.mutate_mutate_c2GeneralizedSeed`, `TauCeti.cartanCounterpart_rightCompanion_c2GeneralizedMatrix`, `TauCeti.not_isReciprocalCoeffs_nonReciprocalTriple`, `TauCeti.nonReciprocalGeneralizedSeed`, `TauCeti.mutate_mutate_nonReciprocalGeneralizedSeed_ne_self`, `TauCeti.exists_generalizedClusterSeed_mutate_mutate_ne_self`

**Literature-linked results**

- *theorem, exact match* — Involutivity of generalized cluster seed mutation at zero-diagonal pivots under reciprocal exchange polynomial coefficients. (2 declarations; Chekhov & Shapiro 2013)
- *theorem, close match* — Univariate polynomial factorization of the generalized exchange polynomial by factoring out M_-(x, B, k)^{r_k}. (1 declaration; Nakanishi 2015)

**Sources**: [Chekhov & Shapiro 2013](https://doi.org/10.1093/imrn/rnt016), *Teichmüller Spaces of Riemann Surfaces with Orbifold Points of Arbitrary Order and Cluster Variables*; [Nakanishi 2015](https://doi.org/10.2140/pjm.2015.277.201), *Structure of seeds in generalized cluster algebras*


### Generalized Ice Cluster Seeds, Regular Pullbacks, Almost-Cluster 2-Cycles, and Log-Canonicality

`PaperLib.Algebra.ClusterAlgebra.GeneralizedIce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/GeneralizedIce.lean) · 208 public theorems · 53 definitions · 1,412 lines

Generalized cluster seeds along `row : K ↪ I` (without assuming palindromic strings), generalized ice matrix and seed mutation, regular pullbacks and $y$-variable invariance, almost-cluster 2-cycle mutation, upper cluster algebras, log-canonical brackets, and concrete 0-axiom witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`GeneralizedIceSeed`, `toIceSeed`, `toIceSeed_def`, `toIceSeed_x`, `toIceSeed_B`, `map`, `map_def`, `map_x`, `map_B`, `map_d`, `map_p`, `map_p_apply`, `IsPositiveMult`, `isPositiveMult_def`, `isPositiveMult_iff`, `IsEndpointNormalized`, `isEndpointNormalized_def`, `isEndpointNormalized_iff`, `reverseString`, `reverseString_def`, `reverseString_apply`, `reverseString_reverseString`, `reverseString_endpointNormalized`, `updateReverseString`, `updateReverseString_def`, `updateReverseString_self`, `updateReverseString_of_ne`, `updateReverseString_updateReverseString`, `IsEndpointNormalized.updateReverseString`, `mutableOutMonomial`, `mutableInMonomial`, `mutableOutMonomial_def`, `mutableInMonomial_def`, `mutableOutMonomial_neg`, `mutableInMonomial_neg`, `mutableOutMonomial_congr_of_diag_eq_zero`, `mutableInMonomial_congr_of_diag_eq_zero`, `stableOutMonomial`, `stableInMonomial`, `stableOutMonomial_def` …

**Literature-linked results**

- *theorem, close match* — Proves endpoint normalization under string reversal, functoriality and mutation invariance of generalized exchange polynomials, containment of upper cluster algebras inside one-step upper bounds, and skew-symmetry of log-canonical brackets. (8 declarations; Chekhov & Shapiro 2013; Nakanishi 2015; Berenstein, Fomin & Zelevinsky 2005; Gekhtman, Shapiro & Vainshtein 2010)

**Sources**: [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Chekhov & Shapiro 2013](https://doi.org/10.1093/imrn/rnt016), *Teichmüller Spaces of Riemann Surfaces with Orbifold Points of Arbitrary Order and Cluster Variables*; [Nakanishi 2015](https://doi.org/10.2140/pjm.2015.277.201), *Structure of seeds in generalized cluster algebras*; [Berenstein, Fomin & Zelevinsky 2005](https://doi.org/10.1215/s0012-7094-04-12611-9), *Cluster algebras III: Upper bounds and double Bruhat cells*


### The Fomin--Zelevinsky Laurent Phenomenon for Geometric-Type Cluster Algebras

`PaperLib.Algebra.ClusterAlgebra.GeometricLaurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/GeometricLaurent.lean) · 14 public theorems · 12 definitions · 1,464 lines

This module proves the unconditional Fomin--Zelevinsky Laurent phenomenon under standard Lean axioms for geometric-type cluster seeds over wide extended exchange matrices `B : Matrix K (K ⊕ M) ℤ` whose principal part `ClusterAlgebra.principalPart B` admits a skew-symmetrizer:

1. **Caterpillar local coprimality and unframing**: framing `B` by an identity frozen block yields prime universal exchange binomials in `MvPolynomial (K ⊕ (M ⊕ K)) ℤ`; analyzing the rank-2 caterpillar seed `((s₀.mutate k).mutate j).mutate k` across all coupling regimes, strong induction on word length, and unframing yield `universalGeometricSeed_eq_div_clusterMonomial`.
2. **Universal and algebraically independent Laurent phenomenon**: every reachable cluster variable lies in `laurentSubalgebra`, giving `s.clusterAlgebra R ≤ s.upperClusterAlgebra R` for every algebraically independent geometric seed over any commutative ring `R`.
3. **Concrete witnesses and hypothesis sharpness**: caterpillar cancellation on `a2GeometricMatrix` contrasted with failure after two mutations on `nonSkewGeometricMatrix`.

**Main declarations**

- `ClusterAlgebra.universalGeometricSeed_eq_div_clusterMonomial`, `ClusterAlgebra.universalGeometricSeed_mem_laurentSubalgebra`, `ClusterAlgebra.universalGeometricSeed_clusterAlgebra_le_upperClusterAlgebra`
- `ClusterAlgebra.GeometricSeed.mutateWord_x_mem_laurentSubalgebra`, `ClusterAlgebra.laurent_phenomenon_of_algebraicIndependent`, `ClusterAlgebra.clusterAlgebra_le_upperClusterAlgebra_of_algebraicIndependent`
- `ClusterAlgebra.a2GeometricMatrix`, `ClusterAlgebra.isSkewSymmetrizer_a2GeometricMatrix`, `ClusterAlgebra.universalGeometricSeed_a2GeometricMatrix_mutateWord_three`, `ClusterAlgebra.a2GeometricMatrix_clusterAlgebra_le_upperClusterAlgebra`
- `ClusterAlgebra.nonSkewGeometricMatrix`, `ClusterAlgebra.not_isSkewSymmetrizer_nonSkewGeometricMatrix`, `ClusterAlgebra.nonSkewGeometricMatrix_not_mem_laurentSubalgebra`, `ClusterAlgebra.nonSkewGeometricMatrix_not_clusterAlgebra_le_upperClusterAlgebra`

**Literature-linked results**

- *theorem, close match* — Proves the Fomin-Zelevinsky Laurent phenomenon (every cluster variable is a Laurent polynomial in any initial cluster) and containment A &lt;= U for skew-symmetrizable geometric seeds, with A_2 and non-skew-symmetrizable counterexample witnesses. (8 declarations; Fomin & Zelevinsky 2001; Berenstein, Fomin & Zelevinsky 2005; Williams 2013)

**Sources**: [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Aigner 2013](https://doi.org/10.1007/978-3-319-00888-2), *Markov's Theorem and 100 Years of the Uniqueness Conjecture*; [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Berenstein, Fomin & Zelevinsky 2005](https://doi.org/10.1215/s0012-7094-04-12611-9), *Cluster algebras III: Upper bounds and double Bruhat cells*; [Williams 2013](https://doi.org/10.1090/s0273-0979-2013-01417-4), *Cluster algebras: an introduction*


### Geometric-Type Cluster Seeds, Subalgebras, and Universal Evaluation

`PaperLib.Algebra.ClusterAlgebra.GeometricSeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/GeometricSeed.lean) · 66 public theorems · 20 definitions · 900 lines

This module develops geometric-type cluster seeds with frozen variables over wide extended exchange matrices `B : Matrix K (K ⊕ M) ℤ`, their ground, seed Laurent, cluster, and upper cluster subalgebras, the universal Laurent-ring evaluation isomorphism under algebraic independence, and universal geometric seeds in rational function fields:

1. **Geometric-type cluster seeds and seed mutation**: `ClusterAlgebra.GeometricSeed`, `ClusterAlgebra.frozenLaurentSubring`, directional mutable and frozen monomials, `ClusterAlgebra.GeometricSeed.exchangePoly`, `ClusterAlgebra.GeometricSeed.mutate`, `ClusterAlgebra.GeometricSeed.mutateWord`, involutivity, zero-coupling commutativity, and ring homomorphism pushforward `ClusterAlgebra.GeometricSeed.map`.
2. **Cluster and upper cluster subalgebras and Laurent evaluation**: `ClusterAlgebra.GeometricSeed.groundSubalgebra`, `ClusterAlgebra.GeometricSeed.laurentSubalgebra`, `ClusterAlgebra.GeometricSeed.clusterVariables`, `ClusterAlgebra.GeometricSeed.clusterAlgebra`, `ClusterAlgebra.GeometricSeed.upperClusterAlgebra`, and `ClusterAlgebra.GeometricSeed.laurentEval` inducing `ClusterAlgebra.GeometricSeed.laurentAlgEquiv` for algebraically independent seeds.
3. **Universal geometric seeds and specialization**: `ClusterAlgebra.universalGeometricSeed`, `ClusterAlgebra.universalExchangeMvPoly`, preservation of algebraic independence under zero-diagonal and skew-symmetrizable word mutation, word reversal inversion, and canonical specialization `ClusterAlgebra.GeometricSeed.liftFromUniversal`.

**Main declarations**

- `ClusterAlgebra.GeometricSeed`, `ClusterAlgebra.frozenLaurentSubring`, `ClusterAlgebra.GeometricSeed.exchangePoly`, `ClusterAlgebra.GeometricSeed.map`, `ClusterAlgebra.GeometricSeed.mutate`, `ClusterAlgebra.GeometricSeed.mutateWord`, `ClusterAlgebra.GeometricSeed.mutate_mutate`, `ClusterAlgebra.GeometricSeed.mutate_comm`
- `ClusterAlgebra.GeometricSeed.groundSubalgebra`, `ClusterAlgebra.GeometricSeed.laurentSubalgebra`, `ClusterAlgebra.GeometricSeed.clusterVariables`, `ClusterAlgebra.GeometricSeed.clusterAlgebra`, `ClusterAlgebra.GeometricSeed.upperClusterAlgebra`, `ClusterAlgebra.GeometricSeed.laurentEval`, `ClusterAlgebra.GeometricSeed.laurentAlgEquiv`
- `ClusterAlgebra.universalGeometricSeed`, `ClusterAlgebra.universalExchangeMvPoly`, `ClusterAlgebra.algebraicIndependent_universalGeometricSeed`, `ClusterAlgebra.GeometricSeed.algebraicIndependent_mutate`, `ClusterAlgebra.GeometricSeed.algebraicIndependent_mutateWord`, `ClusterAlgebra.GeometricSeed.mutateWord_reverse_of_algebraicIndependent`, `ClusterAlgebra.GeometricSeed.liftFromUniversal`, `ClusterAlgebra.GeometricSeed.map_liftFromUniversal_mutateWord`

**Literature-linked results**

- *theorem, close match* — Proves functoriality of geometric seed mutation, invariance of exchange polynomials under same-direction mutation, algebraic independence of the universal seed, and involutivity of word mutation via reversal. (8 declarations; Fomin & Zelevinsky 2001; Berenstein, Fomin & Zelevinsky 2005; Fomin & Zelevinsky 2007)

**Sources**: [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Berenstein, Fomin & Zelevinsky 2005](https://doi.org/10.1215/s0012-7094-04-12611-9), *Cluster algebras III: Upper bounds and double Bruhat cells*; [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*


### Ice Cluster Seeds, Cluster Automorphisms, and Unimodular Kernel Extensions

`PaperLib.Algebra.ClusterAlgebra.IceCluster` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/IceCluster.lean) · 51 public theorems · 26 definitions · 932 lines

Flags: 5 formalization caveats

Extended (ice) cluster seeds along `row : K ↪ I`, ice mutation, extended cluster algebras, `clusterAutEquivKerMult`, `kerMultEquivFrozenTorus`, `linearEquivKerInt`, and an $A_2$ plus one frozen witness (`exists_nontrivial_clusterAut`).

**Public declarations** (extracted from source; the module docstring lists none)

`IceSeed`, `ofExchangeMatrix`, `ofExchangeMatrix_def`, `ofExchangeMatrix_x`, `ofExchangeMatrix_B`, `posMonomial`, `negMonomial`, `exchangeBinomial`, `posMonomial_def`, `negMonomial_def`, `exchangeBinomial_def`, `map_posMonomial`, `map_negMonomial`, `map_exchangeBinomial`, `posMonomial_congr_of_diag_eq_zero`, `negMonomial_congr_of_diag_eq_zero`, `posMonomial_matrixMutation_same`, `negMonomial_matrixMutation_same`, `posMonomial_refl_eq`, `negMonomial_refl_eq`, `iceTupleMutation`, `iceTupleMutation_def`, `iceTupleMutation_apply`, `exchangeBinomial_iceTupleMutation_same`, `mutate`, `mutateWord`, `mutate_def`, `mutate_x`, `mutate_B`, `mutateWord_def`, `mutateWord_nil`, `mutateWord_cons`, `mutateWord_append`, `mutateWord_concat`, `mutate_x_of_ne`, `mutate_x_frozen`, `mul_mutate_x_same`, `mutate_mutate`, `mutateWord_x_frozen`, `clusterVariables` …

**Literature-linked results**

- *theorem, close match* — Isomorphism between the group of diagonal/torus cluster automorphisms of the initial ambient ice seed over a characteristic-zero field and the kernel of the Laurent multiplicity homomorphism of the extended exchange matrix. (2 declarations; Lam & Speyer 2022)
- *theorem, exact match* — Unimodular square extension of -B^T to GL_I(Z) identifying ker(Phi_{B,k}) with the frozen torus (k^x)^{I_fr} and ker(B^T) with Z^{I_fr}. (2 declarations; Lam & Speyer 2022)

**Sources**: [Berenstein, Fomin & Zelevinsky 2005](https://doi.org/10.1215/s0012-7094-04-12611-9), *Cluster algebras III: Upper bounds and double Bruhat cells*; [Lam & Speyer 2022](https://doi.org/10.2140/ant.2022.16.179), *Cohomology of cluster varieties, I: Locally acyclic case*; [Assem, Schiffler & Shramchenko 2012](https://doi.org/10.1112/plms/pdr049), *Cluster automorphisms*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*


### Ordered-Ring Square Matrix Mutation and Mutation Classes

`PaperLib.Algebra.ClusterAlgebra.OrderedMutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/OrderedMutation.lean) · 52 public theorems · 4 definitions · 422 lines

Extends Fomin--Zelevinsky square matrix mutation from `Matrix K K ℤ` to `Matrix K K R` over any linearly ordered ring `R`, developing single-step mutation, finite-word mutation, mutation classes, mutation equivalence, monotone ring-homomorphism equivariance, and continuity over ordered topological rings.

**Main declarations**

- `Matrix.orderedMatrixMutation`, `Matrix.orderedMatrixMutation_int`, `Matrix.orderedMatrixMutation_orderedMatrixMutation`, `Matrix.orderedMatrixMutation_neg`, `Matrix.orderedMatrixMutation_submatrix`, `Matrix.transpose_orderedMatrixMutation`, `Matrix.skewSymm_orderedMatrixMutation`, `Matrix.map_orderedMatrixMutation`, `Matrix.orderedMatrixMutation_map_intCast`, `Matrix.continuous_orderedMatrixMutation`
- `Matrix.orderedMatrixAtWord`, `Matrix.orderedMatrixAtWord_reverse_cancel`, `Matrix.orderedMatrixAtWord_submatrix`, `Matrix.map_orderedMatrixAtWord`, `Matrix.orderedMutationClass`, `Matrix.IsOrderedMutationEquiv`, `Matrix.orderedMutationClass_eq_of_mem`, `Matrix.equivalence_isOrderedMutationEquiv`, `Matrix.continuous_orderedMatrixAtWord`
- `Matrix.exists_matrix_fin_two_orderedMatrixMutation_ne_neg`

**Literature-linked results**

- *theorem, exact match* — Verifies that orderedMatrixMutation over Z coincides definitionally with classical Fomin-Zelevinsky square integer matrix mutation. (1 declaration; Fomin & Zelevinsky 2001)
- *theorem, broader than source* — Generalizes involutivity mu_k(mu_k(B)) = B and preservation of skew-symmetry from integer exchange matrices to arbitrary (commutative) linearly ordered rings. (3 declarations; Fomin & Zelevinsky 2001)
- *theorem, broader than source* — Iterated word-mutation orbit [B] and reflexivity, symmetry, and transitivity of matrix mutation equivalence over any linearly ordered ring. (3 declarations; Fomin & Zelevinsky 2001)

**Sources**: [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Fomin, Williams & Zelevinsky 2016](https://doi.org/10.48550/arxiv.1608.05735), *Introduction to Cluster Algebras. Chapters 1-3*


### Rank-One Periodicity, the $A_2$ Pentagon Lyness Cycle, and Markov Cluster Dynamics

`PaperLib.Algebra.ClusterAlgebra.Pentagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/Pentagon.lean) · 99 public theorems · 16 definitions · 981 lines

Flags: 13 formalization caveats

This module develops the concrete finite-type and Diophantine cluster phenomena contrasting rank $1$ ($A_1$), rank $2$ ($A_2$, the $5$-periodic Lyness pentagon recurrence), and rank $3$ (the Markov cyclic quiver and Vieta-jumping rational invariant) on top of `TauCeti.Algebra.Cluster.ExchangeMatrix.Mutation`.

**Main declarations**

- `TauCeti.eq_zero_of_isSkewSymmetrizer_fin_one`, `TauCeti.rankOneClusterStep`, `TauCeti.rankOneClusterStep_def`, `TauCeti.mul_rankOneClusterStep`, `TauCeti.rankOneClusterStep_mul`, `TauCeti.rankOneClusterStep_ne_zero`, `TauCeti.rankOneClusterStep_rankOneClusterStep`, `TauCeti.rankOneClusterStep_mem_adjoin_laurent`, `TauCeti.self_mem_adjoin_rankOneClusterStep_laurent`
- `TauCeti.transpose_a2ExchangeMatrix`, `TauCeti.matrixMutation_a2ExchangeMatrix`, `TauCeti.matrixMutation_neg_a2ExchangeMatrix` (extending `TauCeti.a2ExchangeMatrix` from `PaperLib.Algebra.ClusterAlgebra.Seed`)
- `TauCeti.lynessVar₁`, `TauCeti.lynessVar₂`, `TauCeti.lynessVar₃`, `TauCeti.lynessVar₄`, `TauCeti.lynessVar₅`, `TauCeti.lynessVar₁_apply`, `TauCeti.lynessVar₂_apply`, `TauCeti.lynessVar₃_def`, `TauCeti.lynessVar₄_def`, `TauCeti.lynessVar₅_def`, `TauCeti.lynessCycle`, `TauCeti.lynessCycle_def`, `TauCeti.lynessVar₃_ne_zero`, `TauCeti.lynessVar₄_ne_zero`, `TauCeti.lynessVar₅_ne_zero`, `TauCeti.lynessCycle_ne_zero`, `TauCeti.lynessVar₁_mul_lynessVar₃`, `TauCeti.lynessVar₂_mul_lynessVar₄`, `TauCeti.lynessVar₃_mul_lynessVar₅`, `TauCeti.lynessVar₄_mul_lynessVar₁`, `TauCeti.lynessVar₅_mul_lynessVar₂`, `TauCeti.lynessCycle_add_one_mul_sub_one`, `TauCeti.lynessVar₂_add_one_div_lynessVar₁`, `TauCeti.lynessVar₃_add_one_div_lynessVar₂`, `TauCeti.lynessVar₄_add_one_div_lynessVar₃`, `TauCeti.lynessVar₅_add_one_div_lynessVar₄`, `TauCeti.lynessVar₁_add_one_div_lynessVar₅`, `TauCeti.lynessPentagonStep`, `TauCeti.lynessPentagonStep_def`, `TauCeti.lynessPentagonStep_iterate_five`, `TauCeti.lynessPentagonStep_iterate_ten`, `TauCeti.lynessVar_mem_adjoin_laurent`
- `TauCeti.markovExchangeMatrix`, `TauCeti.markovExchangeMatrix_def`, `TauCeti.isSkewSymmetrizer_markovExchangeMatrix`, `TauCeti.matrixMutation_markovExchangeMatrix`
- `TauCeti.markovMutate₀`, `TauCeti.markovMutate₁`, `TauCeti.markovMutate₂`, `TauCeti.markovMutate₀_def`, `TauCeti.markovMutate₁_def`, `TauCeti.markovMutate₂_def`, `TauCeti.mul_markovMutate₀`, `TauCeti.mul_markovMutate₁`, `TauCeti.mul_markovMutate₂`, `TauCeti.markovInvariant`, `TauCeti.markovInvariant_def`, `TauCeti.IsMarkovTriple`, `TauCeti.isMarkovTriple_iff`, `TauCeti.markovInvariant_markovMutate₀`, `TauCeti.markovInvariant_markovMutate₁`, `TauCeti.markovInvariant_markovMutate₂`, `TauCeti.isMarkovTriple_markovMutate₀_iff`, `TauCeti.isMarkovTriple_markovMutate₁_iff`, `TauCeti.isMarkovTriple_markovMutate₂_iff`, `TauCeti.markovMutate₀_add_self`, `TauCeti.markovMutate₁_add_self`, `TauCeti.markovMutate₂_add_self`
- `TauCeti.markovBranchStep`, `TauCeti.markovBranchStep_def`, `TauCeti.markovBranchOrbit`, `TauCeti.markovBranchOrbit_def`, `TauCeti.strictMono_markovBranchOrbit_snd`, `TauCeti.natCast_lt_markovBranchOrbit_snd`, `TauCeti.infinite_range_markovBranchOrbit_snd`, `TauCeti.isMarkovTriple_one_one_one`, `TauCeti.isMarkovTriple_two_one_one`, `TauCeti.isMarkovTriple_two_five_one`, `TauCeti.isMarkovTriple_thirteen_five_one`, `TauCeti.isMarkovTriple_thirteen_thirtyFour_one`, `TauCeti.isMarkovTriple_two_five_twentyNine`, `TauCeti.not_isMarkovTriple_thirteen_twentyNine_one`, `TauCeti.not_isMarkovTriple_one_one_three`

**Literature-linked results**

- *theorem, exact match* — The 5-periodic Lyness recurrence z_{i+1} z_{i-1} = z_i + 1 and 5-periodicity of (a, b) |-> (b, (b + 1) / a) away from zero denominators, with division totalized via 0⁻¹ = 0. (3 declarations; Lyness 1942)
- *theorem, exact match* — Rank-one (type A_1) coefficient-free cluster exchange x * x' = 2 and 2-periodicity x |-> 2 / x away from zero. (2 declarations; Fomin & Zelevinsky 2001)
- *theorem, narrower than source* — Explicit rank-2 type-A_2 instance of the Fomin-Zelevinsky Laurent phenomenon showing all five Lyness variables lie in R[a^{±1}, b^{±1}]. (1 declaration; Fomin & Zelevinsky 2001)
- *theorem, exact match* — Type-A_2 exchange matrix negation under mutation and 10-step labeled seed periodicity around the pentagon exchange graph. (2 declarations; Fomin & Zelevinsky 2003)
- *theorem, broader than source* — Markov's Diophantine equation x_1^2 + x_2^2 + x_3^2 = 3 x_1 x_2 x_3 and Vieta-jumping involution x'_1 = (x_2^2 + x_3^2)/x_1 = 3 x_2 x_3 - x_1, generalized from positive integers to arbitrary commutative rings/fields. (3 declarations; Markoff 1879)
- *theorem, close match* — The rank-3 cyclic Markov exchange matrix from the once-punctured torus and invariance of the rational Markov function (x_1^2 + x_2^2 + x_3^2)/(x_1 x_2 x_3) under cluster mutation. (3 declarations; Fomin, Shapiro & Thurston 2008)
- *theorem, close match* — Unbounded strictly increasing Fibonacci branch (1, 1, 1), (1, 2, 1), (2, 5, 1), (5, 13, 1), (13, 34, 1), ... of Markov triples. (2 declarations; Aigner 2013)

**Sources**: [Lyness 1942](https://doi.org/10.2307/3606036), *1581. Cycles*; [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*; [Markoff 1879](https://doi.org/10.1007/bf02086269), *Sur les formes quadratiques binaires indéfinies*; [Fomin, Shapiro & Thurston 2008](https://doi.org/10.1007/s11511-008-0030-7), *Cluster algebras and triangulated surfaces. Part I: Cluster complexes*; [Aigner 2013](https://doi.org/10.1007/978-3-319-00888-2), *Markov's Theorem and 100 Years of the Uniqueness Conjecture*; [Fomin, Williams & Zelevinsky 2016](https://doi.org/10.48550/arxiv.1608.05735), *Introduction to Cluster Algebras. Chapters 1-3*


### Quantum Cluster Algebras, Mutation Isomorphisms, and Pointed Degrees

`PaperLib.Algebra.ClusterAlgebra.QuantumClusterAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/QuantumClusterAlgebra.lean) · 44 public theorems · 20 definitions · 1,130 lines

This module develops Berenstein--Zelevinsky quantum cluster algebras over arbitrary (possibly infinite) index types `(K, Kex)` attached to a `QuantumCluster.CompatibleMatrixPair K Kex`:

1. **Berenstein--Zelevinsky lattice isometry and quantum mutation isomorphism `mu_k^*`**: Mutation exponents `QuantumCluster.bzMutatePosExp` and `QuantumCluster.bzMutateNegExp`, involutive lattice isometry `QuantumCluster.bzMutateELinEquiv`, and the `R`-algebra isomorphism `QuantumCluster.bzMutateSkewFracEquiv` between Goldie skew fraction division rings `IndexSkewFrac (P.bzMutate k).Λ_alt v ≃ₐ[R] IndexSkewFrac P.Λ_alt v` with exact generator exchange formulas `QuantumCluster.bzMutateSkewFracEquiv_gen_self` and `QuantumCluster.bzMutateSkewFracEquiv_gen_ne`.
2. **Quantum cluster variables, monomials, quantum cluster algebra, and permutation action**: Iterated word equivalences `QuantumCluster.bzMutateWordSkewFracEquiv`, `QuantumCluster.quantumClusterVariable`, `QuantumCluster.quantumClusterVariables`, `QuantumCluster.quantumClusterMonomial`, `QuantumCluster.quantumClusterMonomials`, `QuantumCluster.quantumClusterAlgebra`, and permutation equivariance `QuantumCluster.permActSkewFracEquiv`.
3. **Pointed elements, uniqueness of pointed degree, `g`-vector mutation, and `B_2` witnesses**: `QuantumCluster.CompatibleMatrixPair.mulBVec`, `QuantumCluster.IsPointed`, uniqueness `QuantumCluster.IsPointed.unique_deg`, `QuantumCluster.pointedDeg`, `QuantumCluster.gVectorMutationStep`, and rank-2 (`B_2`) witnesses.

**Main declarations**

- `QuantumCluster.bzMutatePosExp`, `QuantumCluster.bzMutateNegExp`, `QuantumCluster.bzMutateELinEquiv`, `QuantumCluster.bzMutateSkewFracEquiv`, `QuantumCluster.bzMutateSkewFracEquiv_gen_self`, `QuantumCluster.bzMutateSkewFracEquiv_gen_ne`
- `QuantumCluster.bzMutateWordSkewFracEquiv`, `QuantumCluster.quantumClusterVariable`, `QuantumCluster.quantumClusterVariables`, `QuantumCluster.quantumClusterMonomial`, `QuantumCluster.quantumClusterMonomials`, `QuantumCluster.quantumClusterAlgebra`, `QuantumCluster.permActSkewFracEquiv`
- `QuantumCluster.CompatibleMatrixPair.mulBVec`, `QuantumCluster.IsPointed`, `QuantumCluster.IsPointed.unique_deg`, `QuantumCluster.pointedDeg`, `QuantumCluster.gVectorMutationStep`

**Literature-linked results**

- *theorem, close match* — Proves lattice isometry of bzMutateELin, the quantum exchange relation for mu_k^*, inclusion of initial torus generators, permutation equivariance, and uniqueness of pointed g-vector degrees. (8 declarations; Berenstein & Zelevinsky 2004; Fock & Goncharov 2009; Gross, Hacking, Keel & Kontsevich 2018)

**Sources**: [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Berenstein & Zelevinsky 2004](https://doi.org/10.1016/j.aim.2004.08.003), *Quantum cluster algebras*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*


### Quantum Cluster Seeds, Rational Dilogarithm Conjugation, and Quantum Exchange Relations

`PaperLib.Algebra.ClusterAlgebra.QuantumSeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/QuantumSeed.lean) · 42 public theorems · 27 definitions · 1,051 lines

This module develops Fock--Goncharov and Berenstein--Zelevinsky quantum cluster mutations in the Goldie skew fraction division ring `QuantumTorus.LatticeTorus.SkewFrac` over any commutative Noetherian domain `R`:

1. **Quantum dilogarithm rational conjugation**: Given a finite-rank free `ℤ`-lattice `Λ` with alternating form `ω`, a nonzero primitive/isotropic vector `u₀ : Λ`, step `s : ℤ`, and grading `β : Λ →+ ℤ` with `β u₀ = 0` and `∀ a, ω u₀ a = s * β a`, we construct the `ℤ`-indexed quantum dilogarithm Pochhammer cocycle `dilogCocycle` in `(SkewFrac hω v)ˣ`, prove its shifted 1-cocycle law against `monomial b`, lift it to an injective `R`-algebra homomorphism `dilogConjTorusHom` via `β`-grading support disjointness, and extend it to a division-algebra automorphism `dilogConjSkewFracAlgEquiv : SkewFrac hω v ≃ₐ[R] SkewFrac hω v`.
2. **Skew quivers, lattice seeds, and monomial basis mutations**: `SkewQuiver` and `SkewLatticeSeed` package skew-symmetric exchange matrices with frozen vertices alongside involutive positive and negative monomial basis mutations (`mutateBasisPosEquiv`, `mutateBasisNegEquiv`) and seed mutation `SkewLatticeSeed.mutate`.
3. **Berenstein--Zelevinsky compatible pairs, quantum `𝒜`-exchange, and universal Laurent rings**: `CompatiblePair` formalizes ensemble/compatible skew pairs `(b, ω_A)` satisfying `∑_r b_{rk} ω_A(f_r, f_j) = d δ_{j, row(k)}`, proves `aVec P k ≠ 0`, constructs the quantum `𝒜`-mutation automorphism `dilogAMutateAlgEquiv`, proves the quantum `𝒜`-exchange relation `clusterVar_mul_mutatedClusterVar`, and defines `universalLaurentSubalgebra` and `upperBoundSubalgebra`.

**Main declarations**

- `QuantumCluster.dilogStepTorus`, `QuantumCluster.dilogStepUnit`, `QuantumCluster.dilogCocycle`, `QuantumCluster.dilogConjTorusHom`, `QuantumCluster.dilogConjTorusHom_injective`, `QuantumCluster.dilogConjSkewFracAlgEquiv`
- `QuantumCluster.SkewQuiver`, `QuantumCluster.SkewQuiver.mutate`, `QuantumCluster.SkewQuiver.mutate_mutate`, `QuantumCluster.SkewLatticeSeed`, `QuantumCluster.mutateBasisPosEquiv`, `QuantumCluster.mutateBasisNegEquiv`, `QuantumCluster.SkewLatticeSeed.mutate`
- `QuantumCluster.CompatiblePair`, `QuantumCluster.CompatiblePair.aVec`, `QuantumCluster.CompatiblePair.dilogAMutateAlgEquiv`, `QuantumCluster.CompatiblePair.clusterVar`, `QuantumCluster.CompatiblePair.mutatedClusterVar`, `QuantumCluster.CompatiblePair.clusterVar_mul_mutatedClusterVar`
- `QuantumCluster.universalLaurentSubalgebra`, `QuantumCluster.upperBoundSubalgebra`, `QuantumCluster.universalLaurent_le_upperBound`, `QuantumCluster.a1CompatiblePair`

**Literature-linked results**

- *theorem, close match* — Quantum A-cluster variable mutation and the noncommutative quantum exchange binomial identity inside the Goldie skew fraction division ring of the lattice quantum torus. (2 declarations; Berenstein & Zelevinsky 2004)
- *theorem, close match* — Universal quantum Laurent intersection, adjacent quantum upper bound subalgebras, and containment of adjacent mutated quantum cluster variables. (4 declarations; Berenstein & Zelevinsky 2004)
- *theorem, close match* — Rational automorphism of the quantum torus skew fraction field induced by quantum dilogarithm conjugation, constructed algebraically over any Noetherian integral domain via a Z-indexed Pochhammer 1-cocycle. (3 declarations; Fock & Goncharov 2009)
- *theorem, related* — q-Pochhammer step factors 1 + v^{(2k+1)s} Y_{u_0} and functional shift relation underlying rational quantum dilogarithm conjugation. (2 declarations; Faddeev & Kashaev 1994)

**Sources**: [Berenstein & Zelevinsky 2004](https://doi.org/10.1016/j.aim.2004.08.003), *Quantum cluster algebras*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Faddeev & Kashaev 1994](https://doi.org/10.1142/s0217732394000447), *Quantum dilogarithm*; [Fock & Goncharov 2008](https://doi.org/10.1007/s00222-008-0149-3), *The quantum dilogarithm and representations of quantum cluster varieties*


### Quasi-Cluster Lattices, Seed Tori, Dual Mutations, and Quasi-Equivalence

`PaperLib.Algebra.ClusterAlgebra.QuasiCluster` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/QuasiCluster.lean) · 56 public theorems · 17 definitions · 854 lines

Flags: 2 formalization caveats

Develops the algebraic and lattice-theoretic foundations of Fock–Goncharov and Fraser quasi-cluster structures over a finite-rank skew-symmetric lattice pair `(N, N^uf, ω)`:

1. **Saturated submodules and skew-symmetric lattice triples (`QuasiClusterLattice`)**: `ClusterAlgebra.IsSaturatedSubmodule`, `ClusterAlgebra.QuasiClusterLattice`, the ensemble homomorphism `ClusterAlgebra.QuasiClusterLattice.pStar` (`n ↦ ω(n, ·)`), and the saturated frozen character sublattice `ClusterAlgebra.QuasiClusterLattice.frozenDual` (`M^fr = (N^uf)^⊥`).
2. **Lattice seed mutation and exchange-matrix equivariance**: `ClusterAlgebra.mutateSeedVec`, span and linear-independence preservation, bundled unfrozen and extended basis mutations `ClusterAlgebra.QuasiClusterLattice.mutateBasis` and `ClusterAlgebra.mutateExtendedBasis`, and exact Fomin–Zelevinsky matrix mutation compatibility `ClusterAlgebra.exchangeMatrixOfFamily_mutateSeedVec`.
3. **Dual basis mutation and algebraic seed tori**: `ClusterAlgebra.mutateDualVec`, exact duality `ClusterAlgebra.dualBasis_mutateExtendedBasis`, seed torus character evaluation `ClusterAlgebra.torusCharEval`, ensemble pullback monomials `ClusterAlgebra.torusCharEval_pStar_eq_prod`, and recovery of the classical Fomin–Zelevinsky cluster `𝒜`-exchange binomial relation `ClusterAlgebra.aMutationPullback_mul_eq_exchangeBinomial`.
4. **Basis-completion quasi-equivalence, cluster monomial monoid, and quasi-cluster maps**: `ClusterAlgebra.dualBasis_sub_mem_frozenDual_of_agree_on_unfrozen` proving that any two completions of an unfrozen basis to bases of `N` have dual mutable functionals differing by frozen characters in `M^fr` while preserving exchange ratios `p^*(e_k)`, the cluster monomial submonoid `ClusterAlgebra.clusterMonomialSubmonoid`, and equivariance of seed mutation under form-preserving lattice automorphisms (`ClusterAlgebra.map_mutateSeedVec_of_preservesForm`).
5. **Nontrivial witnesses**: explicit rank-three skew-symmetric lattice with a rank-two mutable sublattice and one frozen direction witnessing basis-completion quasi-equivalence with distinct dual mutable functionals, plus non-involutivity of raw forward vector mutation when `ω ≠ 0`.

**Main declarations**

- `ClusterAlgebra.IsSaturatedSubmodule`, `ClusterAlgebra.isSaturatedSubmodule_iff`
- `ClusterAlgebra.QuasiClusterLattice`, `ClusterAlgebra.QuasiClusterLattice.pStar`, `ClusterAlgebra.QuasiClusterLattice.frozenDual`, `ClusterAlgebra.QuasiClusterLattice.isSaturated_frozenDual`
- `ClusterAlgebra.mutateSeedVec`, `ClusterAlgebra.exchangeMatrixOfFamily`, `ClusterAlgebra.span_mutateSeedVec`, `ClusterAlgebra.linearIndependent_mutateSeedVec_iff`, `ClusterAlgebra.exchangeMatrixOfFamily_mutateSeedVec`, `ClusterAlgebra.QuasiClusterLattice.mutateBasis`, `ClusterAlgebra.mutateExtendedBasis`, `ClusterAlgebra.SeedMutationEquiv`
- `ClusterAlgebra.mutateDualVec`, `ClusterAlgebra.dualBasis_mutateExtendedBasis`
- `ClusterAlgebra.TorusPoint`, `ClusterAlgebra.torusCharEval`, `ClusterAlgebra.torusCharEval_pStar_eq_prod`, `ClusterAlgebra.aMutationCharPullback`, `ClusterAlgebra.aMutationPullback_mul_eq_exchangeBinomial`, `ClusterAlgebra.clusterMonomialSubmonoid`
- `ClusterAlgebra.dualBasis_sub_mem_frozenDual_of_agree_on_unfrozen`, `ClusterAlgebra.map_mutateSeedVec_of_preservesForm`
- `ClusterAlgebra.rankThreeQuasiLattice`, `ClusterAlgebra.exists_completions_dual_diff_nonzero_mem_frozenDual`, `ClusterAlgebra.exists_mutateSeedVec_twice_ne`

**Literature-linked results**

- *theorem, exact match* — Lattice seed basis mutation e'_i = e_i + [{e_i, e_k}]_+ e_k, induced dual basis mutation in M = Hom_Z(N, Z), and equivariance with Fomin-Zelevinsky exchange matrix mutation. (4 declarations; Gross, Hacking & Keel 2015)
- *theorem, exact match* — Birational A-mutation pullback mu_{b_k}^*(A^m) = A^m (1 + A^{p^*(b_k)})^{-m(b_k)} on algebraic seed tori (totalized at vanishing binomial factor via 0^(-n) = 0) recovering the classical Fomin-Zelevinsky exchange relation. (2 declarations; Gross, Hacking & Keel 2015)
- *theorem, exact match* — Cluster ensemble homomorphism p* : N^uf -> M (n |-> {n, .}) and its character evaluation A^{p*(n)} = prod_j A_j^{omega(n, b_j)} on seed tori. (2 declarations; Fock & Goncharov 2009)
- *theorem, close match* — Formulates Fraser's quasi-cluster equivalence in lattice terms: different basis completions of N^uf &lt;= N shift dual mutable functionals by frozen characters in M^fr (rescaling mutable coordinates by frozen Laurent monomials while preserving exchange ratios), and form-preserving lattice automorphisms commute with seed mutation. (3 declarations; Fraser 2016)

**Sources**: [Gross, Hacking & Keel 2015](https://doi.org/10.14231/ag-2015-007), *Birational geometry of cluster algebras*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Fraser 2016](https://doi.org/10.1016/j.aam.2016.06.005), *Quasi-homomorphisms of cluster algebras*


### Cluster Quivers, Node-Weighted Mutation, Commuting Mutations, and Quiver Folding

`PaperLib.Algebra.ClusterAlgebra.QuiverFolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/QuiverFolding.lean) · 84 public theorems · 20 definitions · 940 lines

This module develops the combinatorial quiver dictionary for skew-symmetric and wide extended exchange matrices, combinatorial mutation of node-weighted quivers, commuting zero-coupled matrix mutations and order-independent `Finset` mutations, and Fomin--Shapiro--Thurston / Felikson--Shapiro--Tumarkin quiver foldings on top of `PaperLib.Algebra.ClusterAlgebra.WideMatrix`:

1. **Cluster quivers and skew-symmetric matrix equivalences**: `ClusterAlgebra.ClusterQuiver` models loopless 2-cycle-free directed multigraphs, with 2-cycle cancellation constructor `ClusterAlgebra.ClusterQuiver.ofRawArrows`, bundled bijections `ClusterAlgebra.ClusterQuiver.skewMatrixEquiv` and `ClusterAlgebra.ClusterQuiver.extendedMatrixEquiv`, and sign and `natAbs` characterizations.
2. **Node-weighted quivers and modified matrix mutation**: `ClusterAlgebra.NodeWeightedQuiver` equips an extended quiver on `K ⊕ M` (with zero frozen-to-frozen arrows) with mutable node weights `weight : K → ℕ`. Its combinatorial 4-step mutation `ClusterAlgebra.NodeWeightedQuiver.mutate` matches `ClusterAlgebra.modifiedMatrixMutation` (`ClusterAlgebra.NodeWeightedQuiver.toExtendedMatrix_mutate`), is involutive, and specializes at unit weights to `ClusterAlgebra.wideMatrixMutation`, alongside combinatorial `ClusterAlgebra.ClusterQuiver.mutate`.
3. **Commuting matrix mutations and composite `Finset` mutations**: Zero-coupling commutation `ClusterAlgebra.matrixMutation_comm`, permutation invariance `ClusterAlgebra.listMatrixMutation_perm`, order-independent `ClusterAlgebra.finsetMatrixMutation` and wide `ClusterAlgebra.wideFinsetMatrixMutation`, closed-form entrywise sum formulas, and involutivity.
4. **Valid quiver foldings and fiber group mutation**: `ClusterAlgebra.IsQuiverFolding`, order-independent involutive fiber mutation `ClusterAlgebra.ClusterQuiver.groupMutate`, and the non-degenerate $A_3 \to B_2$ folding witness `ClusterAlgebra.isQuiverFolding_a3Quiver`.

**Main declarations**

- `ClusterAlgebra.ClusterQuiver`, `ClusterAlgebra.ClusterQuiver.ofRawArrows`, `ClusterAlgebra.ClusterQuiver.toMatrix`, `ClusterAlgebra.ClusterQuiver.ofMatrix`, `ClusterAlgebra.ClusterQuiver.skewMatrixEquiv`, `ClusterAlgebra.ClusterQuiver.toExtendedMatrix`, `ClusterAlgebra.ClusterQuiver.ofExtendedMatrix`, `ClusterAlgebra.ClusterQuiver.extendedMatrixEquiv`, `ClusterAlgebra.ClusterQuiver.mutate`
- `ClusterAlgebra.NodeWeightedQuiver`, `ClusterAlgebra.NodeWeightedQuiver.toExtendedMatrix`, `ClusterAlgebra.NodeWeightedQuiver.mutate`, `ClusterAlgebra.NodeWeightedQuiver.toExtendedMatrix_mutate`, `ClusterAlgebra.NodeWeightedQuiver.mutate_mutate`
- `ClusterAlgebra.listMatrixMutation`, `ClusterAlgebra.listMatrixMutation_apply`, `ClusterAlgebra.listMatrixMutation_perm`, `ClusterAlgebra.matrixMutation_comm`, `ClusterAlgebra.finsetMatrixMutation`, `ClusterAlgebra.finsetMatrixMutation_eq_foldl`, `ClusterAlgebra.finsetMatrixMutation_apply`, `ClusterAlgebra.finsetMatrixMutation_finsetMatrixMutation`, `ClusterAlgebra.wideFinsetMatrixMutation`, `ClusterAlgebra.wideFinsetMatrixMutation_eq_foldl`, `ClusterAlgebra.wideFinsetMatrixMutation_apply_inl`, `ClusterAlgebra.wideFinsetMatrixMutation_apply_inr`, `ClusterAlgebra.wideFinsetMatrixMutation_apply`, `ClusterAlgebra.wideFinsetMatrixMutation_wideFinsetMatrixMutation`
- `ClusterAlgebra.ClusterQuiver.mutateList`, `ClusterAlgebra.ClusterQuiver.groupMutate`, `ClusterAlgebra.IsQuiverFolding`, `ClusterAlgebra.IsQuiverFolding.groupMutate_eq_mutateList`, `ClusterAlgebra.IsQuiverFolding.groupMutate_groupMutate`, `ClusterAlgebra.a3Quiver`, `ClusterAlgebra.a3FoldMap`, `ClusterAlgebra.isQuiverFolding_a3Quiver`

**Literature-linked results**

- *theorem, close match* — Proves exact equivalence between quiver mutation and matrix mutation, commutativity of zero-coupled mutations, involutivity of Finset mutation, compatibility with group mutation, and absence of intra-fiber arrows in quiver foldings. (8 declarations; Fomin & Zelevinsky 2001; Fomin, Shapiro & Thurston 2008; Felikson, Shapiro & Tumarkin 2011; Williams 2013)

**Sources**: [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Aigner 2013](https://doi.org/10.1007/978-3-319-00888-2), *Markov's Theorem and 100 Years of the Uniqueness Conjecture*; [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Fomin, Shapiro & Thurston 2008](https://doi.org/10.1007/s11511-008-0030-7), *Cluster algebras and triangulated surfaces. Part I: Cluster complexes*; [Felikson, Shapiro & Tumarkin 2011](https://doi.org/10.1093/imrn/rnr072), *Cluster Algebras of Finite Mutation Type Via Unfoldings*; [Felikson, Shapiro & Tumarkin 2012](https://doi.org/10.4171/jems/329), *Skew-symmetric cluster algebras of finite mutation type*; [Williams 2013](https://doi.org/10.1090/s0273-0979-2013-01417-4), *Cluster algebras: an introduction*


### Green and Red Cluster Vertices, Reddening Sequences, and Donaldson–Thomas Permutations

`PaperLib.Algebra.ClusterAlgebra.Reddening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/Reddening.lean) · 35 public theorems · 8 definitions · 649 lines

Develops Bernhard Keller's and Goncharov–Shen's tropical theory of green and red mutable vertices, green mutation sequences, reddening sequences, maximal green sequences, and combinatorial Donaldson–Thomas (DT) permutations on top of `PaperLib.Algebra.ClusterScattering.TropicalSeed` and `PaperLib.Algebra.ClusterAlgebra.Duality`, verified under standard Lean axioms:

1. **Green and red vertex predicates**: `ClusterAlgebra.IsGreenVertex` (`cVectorSign = 1`) and `ClusterAlgebra.IsRedVertex` (`cVectorSign = -1`), partition dichotomy, all-green initial seed `ClusterAlgebra.isGreenVertex_nil`, sign-coherent color reversal under pivot mutation `ClusterAlgebra.isRedVertex_append_singleton_same_iff`, and local unit `c`-vector edge-migration color transfer `ClusterAlgebra.color_transfer_of_unit_cVector`.
2. **Green, reddening, and maximal green mutation sequences**: `ClusterAlgebra.IsGreenSequence` (inductively tracking prefixes from the initial seed), concatenation characterization `ClusterAlgebra.isGreenSequence_append_iff`, `ClusterAlgebra.IsReddeningSequence`, `ClusterAlgebra.IsMaximalGreenSequence`, and nonemptiness on nonempty index types.
3. **Combinatorial Donaldson–Thomas permutations**: `ClusterAlgebra.RealizesDTPermutation` (`C_w(B₀) = -P_σ`), automatic reddening `ClusterAlgebra.RealizesDTPermutation.isReddeningSequence`, uniqueness of the induced DT permutation `ClusterAlgebra.RealizesDTPermutation.unique_perm`, and tropical `g`-matrix formula `ClusterAlgebra.gMatrix_of_realizesDTPermutation_neg_transpose` via second duality.
4. **Rank-two `A₂` examples**: explicit skew-symmetric `A₂` matrix `ClusterAlgebra.a2SkewMatrix` admitting both length-2 (`[1, 0]`, identity permutation) and length-3 (`[0, 1, 0]`, swap permutation) maximal green sequences, together with the non-green reddening sequence `[1, 1, 1, 0]` demonstrating that reddening sequences need not be maximal green.

**Main definitions**

- `ClusterAlgebra.IsGreenVertex`, `ClusterAlgebra.IsRedVertex`: green and red vertex predicates determined by `cVectorSign`.
- `ClusterAlgebra.IsGreenSequenceFrom`, `ClusterAlgebra.IsGreenSequence`: green mutation sequences from an arbitrary tropical `Y`-seed or from `initialYSeed B₀`.
- `ClusterAlgebra.IsReddeningSequence`, `ClusterAlgebra.IsMaximalGreenSequence`: reddening and maximal green mutation sequences.
- `ClusterAlgebra.RealizesDTPermutation`: combinatorial Donaldson–Thomas permutation realization.
- `ClusterAlgebra.a2SkewMatrix`: oriented rank-two `A₂` skew-symmetric exchange matrix.

**Main results**

- `ClusterAlgebra.isRedVertex_iff_not_isGreenVertex`, `ClusterAlgebra.isGreenVertex_nil`, `ClusterAlgebra.isRedVertex_singleton_same`, `ClusterAlgebra.isRedVertex_append_singleton_same_iff`, `ClusterAlgebra.isGreenVertex_append_singleton_same_iff`, `ClusterAlgebra.color_transfer_of_unit_cVector`
- `ClusterAlgebra.isGreenSequence_append_iff`, `ClusterAlgebra.not_isReddeningSequence_nil`, `ClusterAlgebra.IsMaximalGreenSequence.ne_nil`
- `ClusterAlgebra.RealizesDTPermutation.isReddeningSequence`, `ClusterAlgebra.RealizesDTPermutation.unique_perm`, `ClusterAlgebra.gMatrix_of_realizesDTPermutation_neg_transpose`
- `ClusterAlgebra.isMaximalGreenSequence_a2_one_zero`, `ClusterAlgebra.isMaximalGreenSequence_a2_zero_one_zero`, `ClusterAlgebra.realizesDTPermutation_a2_zero_one_zero`, `ClusterAlgebra.exists_isReddeningSequence_not_isMaximalGreenSequence`

**Literature-linked results**

- *theorem, exact match* — Green/red dichotomy, all-green initial seed, and sign-coherent color flip between green and red upon mutating at vertex k. (3 declarations; Brüstle, Dupont & Pérotin 2013)
- *theorem, exact match* — Combinatorial characterization of reddening words realizing a cluster Donaldson-Thomas permutation sigma via C_w(B_0) = -P_sigma and B_w(B_0) = sigma(B_0), together with uniqueness of sigma. (3 declarations; Goncharov & Shen 2017)
- *theorem, exact match* — Deduces G_w(B_0) = -P_{sigma⁻¹} for skew-symmetrizable B_0 from a Donaldson-Thomas reddening word of -B_0^T via Nakanishi-Zelevinsky second tropical duality. (1 declaration; Goncharov & Shen 2017)

**Sources**: [Keller 2011](https://doi.org/10.4171/101-1/3), *On cluster theory and quantum dilogarithm identities*; [Brüstle, Dupont & Pérotin 2013](https://doi.org/10.1093/imrn/rnt075), *On Maximal Green Sequences*; [Goncharov & Shen 2017](https://doi.org/10.1016/j.aim.2017.06.017), *Donaldson–Thomas transformations of moduli spaces of G-local systems*; [Muller 2016](https://doi.org/10.37236/5412), *The Existence of a Maximal Green Sequence is not Invariant under Quiver Mutation*


### Cluster-Chamber Constancy and Exact Facet Wall-Crossing

`PaperLib.Algebra.ClusterAlgebra.ScatteringChamber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/ScatteringChamber.lean) · 6 public theorems · 3 definitions · 816 lines

This module establishes the refined Gross--Hacking--Keel--Kontsevich (GHKK) cluster-chamber invariants of the canonical scattering diagram `TauCeti.canonicalDiagram`:

1. `PaperLib.ClusterAlgebra.rayWallLie`: dilogarithm wall Lie element supported on positive multiples `r • a` of a nonzero exponent vector `a`.
2. `PaperLib.ClusterAlgebra.canonicalDiagram_const_on_clusterCone` and `PaperLib.ClusterAlgebra.canonicalDiagram_clusterFacet_log_eq`: for any unimodular skew-symmetrizable matrix `(B₀, d)`, the canonical scattering diagram is constant across each cluster chamber `TauCeti.clusterCone d B₀ w`, and its wall-crossing logarithm across each facet `TauCeti.clusterFacet d B₀ w i` is `rayWallLie ((d i : ℚ)⁻¹) L (absVec c_i)`.

**Public declarations** (extracted from source; the module docstring lists none)

`rayWallLie`, `rayWallLie_coeff_smul`, `rayWallLie_coeff_self`, `rayWallLie_coeff_of_not_ray`, `rayWallLie_single_eq_initWallLie`, `canonicalDiagram_const_on_clusterCone`, `canonicalDiagram_clusterFacet_log_eq`

**Literature-linked results**

- *theorem, close match* — Constancy of the canonical scattering diagram on every reachable cluster cone and exact dilogarithm wall-crossing element across cluster facets. (3 declarations; Gross, Hacking, Keel & Kontsevich 2018)

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*


### Cluster Monomials, Exchange Binomials, and Involutive Seed Mutation

`PaperLib.Algebra.ClusterAlgebra.Seed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/Seed.lean) · 113 public theorems · 15 definitions · 1,039 lines

Flags: 3 formalization caveats

This module formalizes cluster monomials, normalized and coefficient-free exchange binomials, cluster variable tuple mutation, labeled cluster seeds, Fomin--Zelevinsky exchange relations, diagonal independence at zero-diagonal pivots, positivity preservation in ordered fields, and seed mutation involutivity on top of `TauCeti.Algebra.Cluster.ExchangeMatrix.Mutation`.

**Main declarations**

- `TauCeti.clusterPosMonomial`, `TauCeti.clusterNegMonomial`, `TauCeti.clusterExchangeBinomial`, `TauCeti.weightedExchangeBinomial`
- `TauCeti.clusterPosMonomial_update_self_of_diag_eq_zero`, `TauCeti.clusterNegMonomial_update_self_of_diag_eq_zero`, `TauCeti.clusterExchangeBinomial_update_self_of_diag_eq_zero`, `TauCeti.clusterPosMonomial_matrixMutation_same`, `TauCeti.clusterNegMonomial_matrixMutation_same`, `TauCeti.clusterExchangeBinomial_matrixMutation_same`
- `TauCeti.clusterTupleMutation`, `TauCeti.weightedClusterTupleMutation`, `TauCeti.ClusterSeed`, `TauCeti.ClusterSeed.mutate`, `TauCeti.ClusterSeed.mutateWord`, `TauCeti.ClusterSeed.reindex`, `TauCeti.ClusterSeed.ofExchangeMatrix`
- `TauCeti.mul_clusterTupleMutation_same`, `TauCeti.mul_weightedClusterTupleMutation_same`, `TauCeti.clusterPosMonomial_clusterTupleMutation_same`, `TauCeti.clusterExchangeBinomial_clusterTupleMutation_same`, `TauCeti.weightedExchangeBinomial_weightedClusterTupleMutation_same`, `TauCeti.clusterTupleMutation_clusterTupleMutation`, `TauCeti.weightedClusterTupleMutation_weightedClusterTupleMutation`, `TauCeti.ClusterSeed.mutate_mutate`, `TauCeti.ClusterSeed.mutate_mutate_of_pos`
- `TauCeti.a2ExchangeMatrix`, `TauCeti.finTwoPositiveRatSeed`, `TauCeti.finTwoDiagOneMatrix`, `TauCeti.finTwoDiagOneRatSeed`, `TauCeti.mutate_mutate_finTwoDiagOneRatSeed_ne_self`, `TauCeti.exists_clusterSeed_mutate_mutate_ne_self`

**Literature-linked results**

- *theorem, exact match* — The Fomin-Zelevinsky cluster exchange relation x_k x'_k = p^+ prod_i x_i^{[B_{ik}]_+} + p^- prod_i x_i^{[-B_{ik}]_+} for nonzero pivot coordinate x_k. (2 declarations; Fomin & Zelevinsky 2001)
- *theorem, exact match* — Involutivity of seed mutation mu_k(mu_k(s)) = s (under zero-diagonal and nonvanishing hypotheses) and preservation of skew-symmetrizers under mutation. (2 declarations; Fomin & Zelevinsky 2001)
- *theorem, close match* — Positivity preservation along arbitrary mutation words in linearly ordered fields (reflecting subtraction-freeness of exchange relations) and resulting unconditional involutivity at zero-diagonal pivots. (2 declarations; Fomin & Zelevinsky 2001)

**Sources**: [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Fomin, Williams & Zelevinsky 2016](https://doi.org/10.48550/arxiv.1608.05735), *Introduction to Cluster Algebras. Chapters 1-3*; [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*


### Cluster Subalgebras, Laurent Rings, and Upper Cluster Algebras

`PaperLib.Algebra.ClusterAlgebra.Subalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/Subalgebra.lean) · 44 public theorems · 10 definitions · 468 lines

Flags: 11 formalization caveats

Formalizes polynomial and Laurent seed subalgebras, cluster variables, cluster algebras, one-step adjacent upper bounds, upper cluster algebras, and Laurent phenomenon criteria on `TauCeti.ClusterSeed`.

**Main declarations**

- `TauCeti.seedPolySubalgebra`, `TauCeti.seedLaurentSubalgebra`, `TauCeti.mem_seedPolySubalgebra_self`, `TauCeti.pow_mem_seedPolySubalgebra`, `TauCeti.mem_seedLaurentSubalgebra_self`, `TauCeti.inv_mem_seedLaurentSubalgebra`, `TauCeti.seedPolySubalgebra_le_seedLaurentSubalgebra`, `TauCeti.clusterPosMonomial_mem_seedPolySubalgebra`, `TauCeti.clusterNegMonomial_mem_seedPolySubalgebra`, `TauCeti.clusterExchangeBinomial_mem_seedPolySubalgebra`
- `TauCeti.ClusterSeed.clusterVariables`, `TauCeti.ClusterSeed.clusterAlgebra`, `TauCeti.ClusterSeed.oneStepUpperBound`, `TauCeti.ClusterSeed.upperClusterAlgebra`, `TauCeti.ClusterSeed.SatisfiesLaurentPhenomenon`, `TauCeti.ClusterSeed.SatisfiesStrongLaurentPhenomenon`
- `TauCeti.ClusterSeed.mutate_vars_mem_seedLaurentSubalgebra`, `TauCeti.ClusterSeed.seedPolySubalgebra_mutate_le_seedLaurentSubalgebra`, `TauCeti.ClusterSeed.vars_mem_seedLaurentSubalgebra_initial`, `TauCeti.ClusterSeed.vars_mem_inf_mutate_seedLaurentSubalgebra`, `TauCeti.ClusterSeed.mutate_vars_mem_inf_mutate_seedLaurentSubalgebra`, `TauCeti.ClusterSeed.vars_mem_oneStepUpperBound`, `TauCeti.ClusterSeed.upperClusterAlgebra_le_oneStepUpperBound`, `TauCeti.ClusterSeed.oneStepUpperBound_le_seedLaurentSubalgebra`, `TauCeti.ClusterSeed.seedPolySubalgebra_le_clusterAlgebra`, `TauCeti.ClusterSeed.satisfiesLaurentPhenomenon_iff_clusterAlgebra_le`, `TauCeti.ClusterSeed.satisfiesStrongLaurentPhenomenon_iff_clusterAlgebra_le`, `TauCeti.ClusterSeed.satisfiesStrongLaurentPhenomenon_iff_forall_word`
- `TauCeti.inv_two_mem_seedLaurentSubalgebra_finTwoPositiveRatSeed`, `TauCeti.inv_two_not_mem_seedPolySubalgebra_finTwoPositiveRatSeed`, `TauCeti.finTwoPositiveRatSeed_vars_mem_oneStepUpperBound`, `TauCeti.finTwoPositiveRatSeed_satisfiesStrongLaurentPhenomenon`, `TauCeti.not_satisfiesLaurentPhenomenon_finTwoDiagOneRatSeed`

**Literature-linked results**

- *theorem, close match* — One-step adjacent upper bound U^{(1)}_R(s_0) = L_R(x_0) cap bigcap_k L_R(mu_k(s_0)_x), the inclusion U_R(s_0) &lt;= U^{(1)}_R(s_0), and containment of initial cluster variables in U^{(1)}_R(s_0). (3 declarations; Berenstein, Fomin & Zelevinsky 2005)
- *theorem, close match* — Characterization of the strong Laurent phenomenon X(s_0) &lt;= U_R(s_0) as inclusion of the cluster algebra inside the upper cluster algebra A_R(s_0) &lt;= U_R(s_0). (2 declarations; Berenstein, Fomin & Zelevinsky 2005)

**Sources**: [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Berenstein, Fomin & Zelevinsky 2005](https://doi.org/10.1215/s0012-7094-04-12611-9), *Cluster algebras III: Upper bounds and double Bruhat cells*; [Fomin, Williams & Zelevinsky 2016](https://doi.org/10.48550/arxiv.1608.05735), *Introduction to Cluster Algebras. Chapters 1-3*


### Uniform Tree-Collapse Moves

`PaperLib.Algebra.ClusterAlgebra.TreeCollapseMoves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/TreeCollapseMoves.lean) · 13 public theorems · 5 definitions · 1,088 lines

Provides the core mutation sequences that collapse unicyclic `3`-cycle and `4`-cycle tree extensions to trees, together with path-tail reorientation and local core edge-count lemmas.

**Main results**

- `PaperLib.ClusterAlgebra.diagramGraph_matMutWord_connected`: connectedness is preserved by matrix mutation.
- `PaperLib.ClusterAlgebra.edgeCard_matMutWord_core`: local core edge-count formula for mutations whose support has no edges leaving an embedded finite core.
- `PaperLib.ClusterAlgebra.exists_orient_path_tail`, `PaperLib.ClusterAlgebra.exists_orient_leaf`: reorienting a path tail or leaf while preserving the diagram graph and all other entries.
- `PaperLib.ClusterAlgebra.exists_tree_of_single_triangle_tail`: Move (1), collapsing a single `3`-cycle with a path tail.
- `PaperLib.ClusterAlgebra.exists_tree_of_four_cycle_tail`: Move (2), collapsing a single `4`-cycle with a degree-`2` vertex and an adjacent path tail.

**Literature-linked results**

- *theorem, close match* — Uniform tree-collapse mutation sequences for 3-cycle and 4-cycle tree extensions and path-tail reorientation lemmas. (6 declarations; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Linear Span of Tree Extensions

`PaperLib.Algebra.ClusterAlgebra.TreeExtensionSpan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/TreeExtensionSpan.lean) · 1 public theorems · 1 definitions · 925 lines

This module proves that in any skew-symmetric, mutation-1-bounded exchange matrix `B`, if removing a vertex `v₀` leaves a tree `T = diagramGraph B \ {v₀}` and `v₀` has at least two neighbors, then all neighbors of `v₀` lie on a single simple path in `T` whose endpoints are neighbors of `v₀`:

- `PaperLib.ClusterAlgebra.linear_span_of_tree_extension`

**Public declarations** (extracted from source; the module docstring lists none)

`linear_span_of_tree_extension`

**Literature-linked results**

- *theorem, close match* — Linear spanning theorem for one-vertex tree extensions of mutation-1-bounded skew-symmetric exchange matrices. (1 declaration; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Chordless Cycles in Mutation-1-Bounded Matrices

`PaperLib.Algebra.ClusterAlgebra.TreeMutationReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/TreeMutationReduction.lean) · 1 public theorems · 1 definitions · 498 lines

Proves that every chordless cycle of length `≥ 3` in a skew-symmetric, mutation-1-bounded integer exchange matrix is cyclically oriented (Fomin--Zelevinsky 2003, Lemma 9.7), along with basic helpers for skew-symmetric matrix mutation.

**Main results**

- `PaperLib.ClusterAlgebra.chordless_cycle_cyclic`: every chordless cycle of length `≥ 3` in a skew-symmetric, mutation-1-bounded integer matrix is cyclically oriented.

**Literature-linked results**

- *theorem, close match* — Every chordless cycle of length >= 3 in a skew-symmetric mutation-1-bounded exchange matrix is cyclically oriented. (1 declaration; Fomin & Zelevinsky 2003)

**Sources**: [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*


### Ray Wall Automorphism Action and Truncated Formal Laurent Series

`PaperLib.Algebra.ClusterAlgebra.TruncatedLaurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/TruncatedLaurent.lean) · 21 public theorems · 8 definitions · 1,287 lines

This module develops the algebraic wall-crossing machinery needed to evaluate cluster scattering automorphisms on initial torus monomials as truncated formal Laurent series:

1. `PaperLib.ClusterAlgebra.exp_smul_rayWallLie_apply`: explicit binomial operator action of `expMap hB₀ hU ((ε : ℚ) • rayWallLie 1 L a)` along any nonzero direction `a : I → ℕ` for a unimodular skew-symmetrizable matrix `(B₀, d)`.
2. `PaperLib.ClusterAlgebra.TruncLaurent`: degree-`≤ L` truncated formal power series over `AddMonoidAlgebra ℚ (I → ℤ)`, together with the polynomial embedding `mvPolyToTrunc`, injectivity on polynomials of total degree `≤ L`, and unit-leading-term cancellation.
3. `PaperLib.ClusterAlgebra.evalTrunc`, `PaperLib.ClusterAlgebra.evalTrunc_mul_rayWall_zero`, and `PaperLib.ClusterAlgebra.evalTrunc_mul_rayWall_one`: multiplicative evaluation of lifted scattering group elements and exact wall-crossing formulas.

**Public declarations** (extracted from source; the module docstring lists none)

`exp_smul_rayWallLie_apply`, `TruncLaurent`, `truncLaurent_mul_left_cancel`, `xMonomial`, `xMonomial_zero`, `xMonomial_add`, `xMonomial_coeff_zero`, `fMonomial`, `prod_xMonomial`, `prod_fMonomial`, `mvPolyToTrunc`, `mvPolyToTrunc_X_inl`, `mvPolyToTrunc_X_inr`, `mvPolyToTrunc_inj_of_totalDegree_le`, `evalTrunc`, `evalTrunc_coeff_zero`, `evalTrunc_one`, `evalTrunc_add`, `evalTrunc_nsmul`, `evalTrunc_sum`, `InrInvariant`, `inrInvariant_one`, `inrInvariant_mul`, `isSkewSymmetrizer_ones_of_skew`, `inrInvariant_exp_rayWall`, `evalTrunc_mul_rayWall_zero`, `evalTrunc_mul_rayWall_one`

**Sources**: [Gross, Hacking, Keel & Kontsevich 2018](https://doi.org/10.1090/jams/890), *Canonical bases for cluster algebras*


### Valued Quivers and Combinatorial Mutation Rules

`PaperLib.Algebra.ClusterAlgebra.ValuedQuiver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/ValuedQuiver.lean) · 35 public theorems · 9 definitions · 563 lines

This module formalizes skew-symmetrizable valued quivers `QuantumCluster.ValuedQuiver` over arbitrary (possibly infinite) vertex and mutable-index types `(K, Kex)` with mutable embedding `row : Kex ↪ K`, together with the combinatorial three-rule `(R)`/`(NC)`/`(C)` valued quiver mutation algorithm `algQuiverMutation`, its exact equivalence with `TauCeti.matrixMutation`, involutivity, the bridge `ofExchangeMatrix` from `TauCeti.ExchangeMatrix`, and a non-simply-laced rank-2 (`B_2`) witness.

**Main declarations**

- `QuantumCluster.ValuedQuiver`, `QuantumCluster.ValuedQuiver.toMatrix`, `QuantumCluster.ValuedQuiver.ofMatrix`, `QuantumCluster.ValuedQuiver.ofExchangeMatrix`
- `QuantumCluster.ValuedQuiver.twoPathFwd`, `QuantumCluster.ValuedQuiver.twoPathBwd`, `QuantumCluster.ValuedQuiver.algQuiverWeightPair`, `QuantumCluster.ValuedQuiver.algQuiverMutation`
- `QuantumCluster.ValuedQuiver.algQuiverMutation_eq_matrixMutation`, `QuantumCluster.ValuedQuiver.algQuiverMutation_algQuiverMutation`, `QuantumCluster.ValuedQuiver.algQuiverMutation_ofExchangeMatrix`
- `QuantumCluster.b2ValuedQuiver`, `QuantumCluster.b2ValuedQuiver_mutate_zero_toMatrix`

**Literature-linked results**

- *theorem, close match* — Proves loop-freeness, matrix round-trip reconstruction, preservation of skew-symmetrizer weights, and exact agreement between combinatorial valued quiver mutation and Fomin-Zelevinsky matrix mutation. (7 declarations; Fomin & Zelevinsky 2003; Fomin & Zelevinsky 2001; Williams 2013)

**Sources**: [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*; [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Williams 2013](https://doi.org/10.1090/s0273-0979-2013-01417-4), *Cluster algebras: an introduction*


### Directed Weighted Quivers, Support-Graph Connectivity, and Mutation-Class Norm

`PaperLib.Algebra.ClusterAlgebra.WeightedQuiver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/WeightedQuiver.lean) · 95 public theorems · 13 definitions · 823 lines

Flags: 4 formalization caveats

Develops directed weighted quivers, source/sink mutations, support-graph connectivity invariance, mutation finiteness and acyclicity, entrywise quiver supremum norms, and uniform mutation-class boundedness on top of `PaperLib.Algebra.ClusterAlgebra.OrderedMutation`.

**Main declarations**

- `Matrix.HasWeightedArrow`, `Matrix.IsAcyclicWeightedQuiver`, `Matrix.IsCyclicWeightedQuiver`, `Matrix.IsWeightedSource`, `Matrix.IsWeightedSink`, `Matrix.isAcyclicWeightedQuiver_orderedMatrixMutation_of_isWeightedSource`, `Matrix.isAcyclicWeightedQuiver_orderedMatrixMutation_of_isWeightedSink`
- `Matrix.quiverSupportGraph`, `Matrix.IsConnectedWeightedQuiver`, `Matrix.reachable_quiverSupportGraph_orderedMatrixMutation_iff`, `Matrix.isConnectedWeightedQuiver_orderedMatrixMutation_iff`, `Matrix.isConnectedWeightedQuiver_of_mem_orderedMutationClass`
- `Matrix.IsMutationFinite`, `Matrix.IsMutationAcyclic`, `Matrix.quiverNorm`, `Matrix.continuous_quiverNorm`, `Matrix.mutationClassNorm`, `Matrix.IsMutationBounded`, `Matrix.IsMutationFinite.isMutationBounded`, `Matrix.isMutationBounded_map_intCast_iff_isMutationFinite`
- `Matrix.orderedMatrixMutation_fin_two`, `Matrix.orderedMutationClass_fin_two`, `Matrix.isAcyclicWeightedQuiver_fin_two`, `Matrix.mutationClassNorm_fin_two`, `Matrix.a2RealWeightedQuiver`, `Matrix.isConnectedWeightedQuiver_a2RealWeightedQuiver`, `Matrix.mutationClassNorm_a2RealWeightedQuiver`

**Literature-linked results**

- *theorem, broader than source* — Generalizes directed acyclicity of exchange matrices and acyclicity preservation under source/sink mutations from integer exchange matrices to weighted quivers over arbitrary linearly ordered rings. (5 declarations; Berenstein, Fomin & Zelevinsky 2005)
- *theorem, broader than source* — Source/sink sign-reversal formula and mutation-acyclicity extended from integer quivers to matrices over linearly ordered rings. (3 declarations; Buan & Reiten 2006)
- *theorem, broader than source* — Invariance of undirected support-graph connectivity under matrix mutation and two-element mutation orbit {B, -B} of rank-2 skew-symmetric matrices, generalized from Z to linearly ordered rings. (3 declarations; Fomin & Zelevinsky 2003)
- *theorem, close match* — Entrywise supremum quiver norm (returning 0 on empty index types), extended mutation-class norm, and equivalence between uniform entrywise boundedness and mutation finiteness for integer exchange matrices. (4 declarations; Derksen & Owen 2008)

**Sources**: [Berenstein, Fomin & Zelevinsky 2005](https://doi.org/10.1215/s0012-7094-04-12611-9), *Cluster algebras III: Upper bounds and double Bruhat cells*; [Buan & Reiten 2006](https://doi.org/10.1155/imrn/2006/12804), *Acyclic quivers of finite mutation type*; [Fomin & Zelevinsky 2003](https://doi.org/10.1007/s00222-003-0302-y), *Cluster algebras II: Finite type classification*; [Felikson, Shapiro & Tumarkin 2012](https://doi.org/10.4171/jems/329), *Skew-symmetric cluster algebras of finite mutation type*; [Derksen & Owen 2008](https://doi.org/10.37236/863), *New Graphs of Finite Mutation Type*; [Seven 2007](https://doi.org/10.37236/922), *Recognizing Cluster Algebras of Finite Type*; [Fomin, Williams & Zelevinsky 2016](https://doi.org/10.48550/arxiv.1608.05735), *Introduction to Cluster Algebras. Chapters 1-3*


### Wide Extended Exchange Matrices and Modified Matrix Mutation

`PaperLib.Algebra.ClusterAlgebra.WideMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/WideMatrix.lean) · 46 public theorems · 7 definitions · 553 lines

This module develops Fomin--Zelevinsky mutation and Gekhtman--Shapiro--Vainshtein modified mutation for wide extended exchange matrices `B : Matrix K (K ⊕ M) ℤ` indexed by mutable rows `K` and extended columns `K ⊕ M`:

1. **Principal and slack blocks**: `ClusterAlgebra.principalPart` (`Matrix K K ℤ`) and `ClusterAlgebra.slackPart` (`Matrix K M ℤ`).
2. **Wide Fomin--Zelevinsky matrix mutation**: `ClusterAlgebra.wideMatrixMutation` and iterated left-to-right word mutation `ClusterAlgebra.wideMatrixMutationWord`, involutivity, negation equivariance, half-absolute-value identity, zero-coupling commutativity, transpose bridge to `TauCeti.matrixMutation`, preservation of `Matrix.IsSkewSymmetrizer` on `principalPart`, and frozen-column scaling equivariance `ClusterAlgebra.wideMatrixMutation_mul_slack`.
3. **Row-scaled principal blocks and modified matrix mutation**: `ClusterAlgebra.modifiedMatrixMutation`, `ClusterAlgebra.rowScalePrincipal`, involutivity, unit-weight specialization, and the intertwining identity `ClusterAlgebra.wideMatrixMutation_rowScalePrincipal`.

**Main declarations**

- `ClusterAlgebra.principalPart`, `ClusterAlgebra.slackPart`
- `ClusterAlgebra.wideMatrixMutation`, `ClusterAlgebra.wideMatrixMutationWord`, `ClusterAlgebra.wideMatrixMutation_apply_of_ne_eq_half_abs`, `ClusterAlgebra.wideMatrixMutation_wideMatrixMutation`, `ClusterAlgebra.principalPart_wideMatrixMutation`, `ClusterAlgebra.wideMatrixMutation_comm`, `ClusterAlgebra.transpose_wideMatrixMutation`, `Matrix.IsSkewSymmetrizer.wideMatrixMutation`, `Matrix.IsSkewSymmetrizer.wideMatrixMutationWord`
- `ClusterAlgebra.scaleSlack`, `ClusterAlgebra.wideMatrixMutation_mul_slack`
- `ClusterAlgebra.modifiedMatrixMutation`, `ClusterAlgebra.rowScalePrincipal`, `ClusterAlgebra.wideMatrixMutation_rowScalePrincipal`

**Literature-linked results**

- *theorem, close match* — Proves entry formulas, involutivity, and transpose equivariance of wide matrix mutation, right-multiplication compatibility on slack columns, principal-part agreement of modified mutation, and row-divisibility invariance along mutation words. (8 declarations; Fomin & Zelevinsky 2001; Berenstein, Fomin & Zelevinsky 2005; Gekhtman, Shapiro & Vainshtein 2010)

**Sources**: [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [Marsh 2014](https://doi.org/10.4171/130), *Lecture Notes on Cluster Algebras*; [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Berenstein, Fomin & Zelevinsky 2005](https://doi.org/10.1215/s0012-7094-04-12611-9), *Cluster algebras III: Upper bounds and double Bruhat cells*


### Tropical Coefficient Semifields, Normalized Ratios, and Fomin–Zelevinsky $Y$-Seed Dynamics

`PaperLib.Algebra.ClusterAlgebra.YSeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ClusterAlgebra/YSeed.lean) · 85 public theorems · 19 definitions · 865 lines

This module develops the coefficient-semifield and $Y$-seed foundations of Fomin–Zelevinsky cluster algebras on top of `TauCeti.CoefficientSemifield`, `TauCeti.CoefficientSemifieldHom`, `TauCeti.matrixMutation`, and `PaperLib.Algebra.ClusterScattering.TropicalSeed`:

1. **Tropical integer semifields (`TauCeti.TropicalInt`, `TauCeti.TropicalIntVec`)**: the multiplicative copy of `ℤ` equipped with `min` as auxiliary addition `+`, the identity `1 + ofAdd m = ofAdd (- (-m)⁺)`, the unconditional multiplicative universal equivalence `TropicalInt.liftMonoidHom : G ≃ (TropicalInt →* G)`, and the sharp characterization `TropicalInt.liftHom` / `TropicalInt.exists_hom_iff` of `CoefficientSemifieldHom`s out of `TropicalInt`.
2. **Normalized coefficient ratios (`TauCeti.CoefficientSemifield.posNormRatio`, `TauCeti.CoefficientSemifield.negNormRatio`)**: $\pi_+(y) = y / (1 + y)$ and $\pi_-(y) = (1 + y)^{-1}$ in any `CoefficientSemifield`, satisfying $\pi_+(y) + \pi_-(y) = 1$, $\pi_\pm(y^{-1}) = \pi_\mp(y)$, $\pi_+(y) / \pi_-(y) = y$, and `CoefficientSemifieldHom` equivariance.
3. **Vector monomials (`TauCeti.coeffVecProd`, `TauCeti.coeffPosProd`, `TauCeti.coeffNegProd`)**: finite products $y^v = \prod_i y_i^{v_i}$, $y^{[v]_+}$, and $y^{[-v]_+}$ in `P`, with $y^{[v]_+} / y^{[-v]_+} = y^v$ and homomorphism equivariance.
4. **Fomin–Zelevinsky $Y$-seeds (`TauCeti.yTupleMutation`, `TauCeti.YSeed`)**: $Y$-tuple and bundled $Y$-seed mutation, unconditional involutivity $\mu_k(\mu_k(y, B)) = (y, B)$, word mutation `YSeed.mutateWord`, equivariance under `CoefficientSemifieldHom`, and the tropical specialization bridge to `TauCeti.cMatrixMutation` and `TauCeti.ySeedAtWord`.

**Main declarations**

- `TauCeti.TropicalInt`, `TauCeti.TropicalInt.ofAdd`, `TauCeti.TropicalInt.toAdd`, `TauCeti.TropicalInt.one_add_ofAdd`, `TauCeti.TropicalInt.liftMonoidHom`, `TauCeti.TropicalInt.liftHom`, `TauCeti.TropicalInt.powHom`, `TauCeti.TropicalIntVec`
- `TauCeti.CoefficientSemifield.posNormRatio`, `TauCeti.CoefficientSemifield.negNormRatio`, `TauCeti.CoefficientSemifield.posNormRatio_add_negNormRatio`, `TauCeti.CoefficientSemifield.one_add_inv`, `TauCeti.CoefficientSemifield.posNormRatio_inv`, `TauCeti.CoefficientSemifield.negNormRatio_inv`, `TauCeti.CoefficientSemifield.posNormRatio_div_negNormRatio`
- `TauCeti.coeffVecProd`, `TauCeti.coeffPosProd`, `TauCeti.coeffNegProd`, `TauCeti.coeffPosProd_div_coeffNegProd`
- `TauCeti.yTupleMutation`, `TauCeti.yTupleMutation_yTupleMutation`, `TauCeti.YSeed`, `TauCeti.YSeed.mutate`, `TauCeti.YSeed.mutate_mutate`, `TauCeti.YSeed.mutateWord`, `TauCeti.YSeed.map`, `TauCeti.YSeed.map_mutate`, `TauCeti.YSeed.map_mutateWord`
- `TauCeti.tropicalCMatrix`, `TauCeti.tropicalInitialYSeed`, `TauCeti.tropicalCMatrix_yTupleMutation_apply`, `TauCeti.tropicalCMatrix_yTupleMutation_eq_cMatrixMutation`, `TauCeti.tropicalCMatrix_mutateWord_eq_ySeedAtWord`

**Literature-linked results**

- *theorem, exact match* — Tropical specialization of Y-seed mutation in Trop(Z)^K initialized at I_K, recovering c-vectors and proving exact agreement with piecewise-linear C-matrix mutation under sign coherence. (5 declarations; Fomin & Zelevinsky 2007)

**Sources**: [Fomin & Zelevinsky 2001](https://doi.org/10.1090/s0894-0347-01-00385-x), *Cluster algebras I: Foundations*; [Fomin & Zelevinsky 2007](https://doi.org/10.1112/s0010437x06002521), *Cluster algebras IV: Coefficients*; [Fock & Goncharov 2009](https://doi.org/10.24033/asens.2112), *Cluster ensembles, quantization and the dilogarithm*; [Keller 2010](https://doi.org/10.1017/cbo9781139107075.004), *Cluster algebras, quiver representations and triangulated categories*


