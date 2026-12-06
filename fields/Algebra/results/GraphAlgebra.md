# Graph Algebra

Area `PaperLib.Algebra.GraphAlgebra` of DeepMind's PaperLib: 15 modules, 894 public theorems, 288 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcyclicMatrix` | 17 | Abrams–Aranda Pino Finite Acyclic Matrix Decomposition of Leavitt Path Algebras |
| `AdjacencyAlgebra` | 43 | Adjacency Algebras of Simple Graphs, Diameter Bounds, and Hoffman's Polynomial Theorem |
| `Confluence` | 86 | Confluence, Refinement, Covering Quivers, and Cancellativity of Graph and Talented Monoids |
| `CoveringTruncation` | 28 | Truncated Covering Quivers, Graded Matrix Embeddings, and Free Retracts |
| `CuntzKrieger` | 70 | Cuntz–Krieger Quiver Families and Path Contraction |
| `DisjointCycles` | 92 | Hereditary-Saturated Closures, Quotient Quivers, Disjoint Cycles, and Comet Graphs |
| `GammaMonoid` | 128 | $\Gamma$-Monoids, Quotient Isomorphism Theorems, Composition Series, and Upper Cyclic Series |
| `GelfandKirillov` | 10 | Gelfand–Kirillov Dimension of Leavitt Path Algebras |
| `GradedK0` | 27 | Graded Grothendieck Groups and the Talented Monoid Isomorphism for Leavitt Path Algebras |
| `Grading` | 33 | Canonical `ℤ`-Gradings and Homogeneous Normal-Form Spanning on Leavitt Path Algebras |
| `GraphMonoid` | 81 | Graph Monoids, Talented Monoids, and the Ara–Moreno–Pardo Correspondence |
| `HereditaryIdeal` | 76 | Hereditary Saturated Ideals, Quotient Leavitt Path Algebras, and Ideal Order-Embeddings |
| `LeavittPathAlgebra` | 83 | Universal Leavitt Path Algebras, Normal-Form Spanning, and Faithful Representations |
| `NormalFormFiltration` | 22 | Normal-Form Bases, Unit-Weight Equivalence, and Length Filtration for Leavitt Path Algebras |
| `OrderIdeal` | 98 | Row-Finite Quivers, Hereditary Saturated Sets, and Monoid Order-Ideals |

### Abrams–Aranda Pino Finite Acyclic Matrix Decomposition of Leavitt Path Algebras

`PaperLib.Algebra.GraphAlgebra.AcyclicMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/AcyclicMatrix.lean) · 17 public theorems · 8 definitions · 976 lines

This module proves the Abrams–Aranda Pino finite acyclic matrix decomposition theorem: for any finite acyclic quiver `V` over an arbitrary commutative ring `k`, `Quiver.LeavittPathAlgebra k V` is explicitly isomorphic as a `k`-algebra to the finite product of full matrix algebras `∀ s : {s : V // TauCeti.Quiver.IsSink s}, Matrix (SinkEndingPath s) (SinkEndingPath s) k` indexed by the sinks of `V` and the directed paths ending at each sink:

1. **Sink-ending path spaces (`SinkEndingPath`)**: finiteness `finite_sinkEndingPath` under `TauCeti.Quiver.IsAcyclic V`, finiteness of the disjoint union of matrix-unit index pairs `finite_sigma_sinkEndingPath_prod`, and exact index cardinality `natCard_sigma_sinkEndingPath_prod`.
2. **Explicit `k`-algebra isomorphism (`acyclicMatrixAlgEquiv`)**: forward action on `vertex`, `arrow`, and `ghostArrow` (both in entrywise form and as `∑ᶠ` sums of `Matrix.single` matrix units) and inverse evaluation `(acyclicMatrixAlgEquiv k hacyc).symm` mapping each matrix unit `Pi.single s (Matrix.single ⟨v, β⟩ ⟨u, α⟩ 1)` to `normalFormMonomial k α β`.
3. **Canonical `k`-basis, freeness, finite generation, and `k`-rank formula**: `acyclicMatrixBasis`, `acyclicMatrixBasis_apply`, `moduleFree_of_isAcyclic`, `moduleFinite_of_isAcyclic`, `finrank_eq_finsum_sq_of_isAcyclic`, and concrete witnesses on `Quiver.OrientedA2`.

**Main declarations**

- `Quiver.LeavittPathAlgebra.SinkEndingPath`, `Quiver.LeavittPathAlgebra.finite_sinkEndingPath`, `Quiver.LeavittPathAlgebra.finite_sigma_sinkEndingPath_prod`, `Quiver.LeavittPathAlgebra.natCard_sigma_sinkEndingPath_prod`.
- `Quiver.LeavittPathAlgebra.acyclicMatrixAlgEquiv`, `Quiver.LeavittPathAlgebra.acyclicMatrixAlgEquiv_vertex_eq_finsum`, `Quiver.LeavittPathAlgebra.acyclicMatrixAlgEquiv_arrow_eq_finsum`, `Quiver.LeavittPathAlgebra.acyclicMatrixAlgEquiv_ghostArrow_eq_finsum`, `Quiver.LeavittPathAlgebra.acyclicMatrixAlgEquiv_symm_single`.
- `Quiver.LeavittPathAlgebra.acyclicMatrixBasis`, `Quiver.LeavittPathAlgebra.acyclicMatrixBasis_apply`, `Quiver.LeavittPathAlgebra.moduleFree_of_isAcyclic`, `Quiver.LeavittPathAlgebra.moduleFinite_of_isAcyclic`, `Quiver.LeavittPathAlgebra.finrank_eq_finsum_sq_of_isAcyclic`.
- `Quiver.LeavittPathAlgebra.isAcyclic_orientedA2`, `Quiver.LeavittPathAlgebra.finrank_orientedA2_eq_four`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.AcyclicMatrix` covering the Abrams–Aranda Pino finite acyclic matrix decomposition identifying the Leavitt path algebra of a finite acyclic quiver with a finite direct product of full matrix algebras indexed by sinks. (17 declarations; Abrams, Ara & Siles Molina 2017; Abrams & Aranda Pino 2008; Tomforde 2007)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### Adjacency Algebras of Simple Graphs, Diameter Bounds, and Hoffman's Polynomial Theorem

`PaperLib.Algebra.GraphAlgebra.AdjacencyAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/AdjacencyAlgebra.lean) · 43 public theorems · 6 definitions · 968 lines

This module develops the commutative algebraic theory of adjacency matrices of finite simple graphs over commutative semirings, commutative rings, and fields:

1. **Adjacency algebras and all-ones matrices**: the unital `R`-subalgebra `G.adjacencyAlgebra R = R[A_G] ⊆ Matrix V V R` and `SimpleGraph.allOnesMatrix V R`.
2. **Polynomial presentation and functoriality**: `Polynomial.aeval (G.adjMatrix R)` range, commutativity, symmetry, quotient equivalence `(R[X] ⧸ ker(aeval A_G)) ≃ₐ[R] G.adjacencyAlgebra R`, and `Iso.adjacencyAlgebraAlgEquiv`.
3. **Walk-distance vanishing, geodesic independence, and Biggs's bound**: vanishing below graph distance, positive walk count at distance `d`, linear independence of `(1, A_G, …, A_G^d)` over cancellative `ℕ`-torsion-free semirings and `ℕ`-torsion-free rings (with Boolean semiring sharpness counterexample), and `G.diam + 1 ≤ Module.finrank K (G.adjacencyAlgebra K) ≤ |V|`.
4. **Hoffman's polynomial theorem and complete graphs**: `allOnesMatrix V ℝ ∈ G.adjacencyAlgebra ℝ` iff `G` is connected and regular, complete-graph quadratic law `A_⊤^2 = (n - 2) • A_⊤ + (n - 1) • 1`, `finrank = 2` on `[Nontrivial V]`, and `Fin 3` witnesses.

**Main declarations**

- `SimpleGraph.allOnesMatrix`, `SimpleGraph.adjacencyAlgebra`: all-ones matrix `J_V` and unital adjacency subalgebra `R[A_G] ⊆ Matrix V V R`.
- `SimpleGraph.aeval_adjMatrix_range_eq_adjacencyAlgebra`, `SimpleGraph.mem_adjacencyAlgebra_iff_exists_polynomial`, `SimpleGraph.instCommSemiringAdjacencyAlgebra`, `SimpleGraph.instCommRingAdjacencyAlgebra`, `SimpleGraph.isSymm_of_mem_adjacencyAlgebra`, `SimpleGraph.quotientKerAevalAdjMatrixAlgEquiv`: polynomial range, commutativity, symmetry, and first-isomorphism presentation.
- `SimpleGraph.Iso.adjacencyAlgebraAlgEquiv`: canonical `R`-algebra equivalence induced by a graph isomorphism `G ≃g H`, with functoriality on `adjMatrix`, `refl`, `symm`, and `trans`.
- `SimpleGraph.adjMatrix_pow_apply_eq_zero_of_lt_dist`, `SimpleGraph.exists_pos_natCast_adjMatrix_pow_dist`, `SimpleGraph.adjMatrix_pow_dist_apply_ne_zero`, `SimpleGraph.linearIndependent_adjMatrix_pow_of_reachable`, `SimpleGraph.linearIndependent_adjMatrix_pow_of_reachable_of_nsmul_eq_zero`, `SimpleGraph.instFiniteAdjacencyAlgebra`, `SimpleGraph.finrank_adjacencyAlgebra_le_card`, `SimpleGraph.diam_add_one_le_finrank_adjacencyAlgebra`, `SimpleGraph.diam_add_one_le_finrank_adjacencyAlgebra_and_le_card`: walk-distance vanishing, geodesic linear independence, and Biggs's diameter-dimension inequalities.
- `SimpleGraph.allOnesMatrix_mem_adjacencyAlgebra_iff`, `SimpleGraph.adjMatrix_top_eq_allOnesMatrix_sub_one`, `SimpleGraph.adjMatrix_top_sq`, `SimpleGraph.finrank_adjacencyAlgebra_top`: Hoffman's polynomial theorem and complete-graph quadratic dimension laws, with concrete `Fin 3` witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Hoffman's polynomial theorem characterizing when the all-ones matrix lies in the adjacency algebra of a finite simple graph. (1 declaration; Hoffman 1963; Brouwer & Haemers 2011)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.AdjacencyAlgebra` covering commutative adjacency algebras of finite simple graphs, all-ones matrices, diameter dimension lower bounds, and Hoffman's polynomial characterization of connected regular graphs. (44 declarations; Hoffman 1963; Brouwer & Haemers 2011)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Hoffman 1963](https://doi.org/10.1080/00029890.1963.11990038), *On the Polynomial of a Graph*


### Confluence, Refinement, Covering Quivers, and Cancellativity of Graph and Talented Monoids

`PaperLib.Algebra.GraphAlgebra.Confluence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/Confluence.lean) · 86 public theorems · 17 definitions · 1,099 lines

This module develops the Ara–Moreno–Pardo rewriting theory of graph monoids $M_Q$ and talented monoids $T_Q$ over arbitrary quivers $Q = (V, E)$ (with zero finiteness assumptions on $V$):

1. **Refinement monoids (`namespace AddCommMonoid`)**: `AddCommMonoid.IsRefinement`, equivalence transfer `IsRefinement.of_addEquiv`, coordinatewise refinement of `ℕ` and `(α →₀ ℕ)`, and a nontrivial separation witness on $\{n \in \mathbb{N} \mid n \ne 1\}$.
2. **Rewriting, splitting, confluence, and refinement for $M_Q$ (`namespace Quiver.GraphMonoid`)**: `starSum`, `Step1`, `Step`, the Ara–Moreno–Pardo Splitting Lemma (`step1_add_iff`, `step_add_iff`, `step_finset_sum`), the Strong Diamond Property and Confluence Lemma (`step1_diamond`, `step_diamond`, `mk_eq_mk_iff_exists_step`), and `GraphMonoid.isRefinement`.
3. **Covering quivers and covering presentation of $T_Q$ (`namespace Quiver`)**: `Quiver.CoveringQuiver`, `CoveringQuiver.starEquiv`, regularity/sink/row-finiteness preservation, universal acyclicity `CoveringQuiver.isAcyclic`, and `TalentedMonoid.equivGraphMonoidCovering : TalentedMonoid V ≃+ GraphMonoid (CoveringQuiver V)`.
4. **Confluence, shifts, weight growth, refinement, and cancellativity for $T_Q$ (`namespace Quiver.TalentedMonoid`)**: `starSum`, `Step1`, `Step`, splitting, diamond, confluence, `shiftFinsupp` / `step_shift`, weight monotonicity and strict branching growth (`step_sum_le`, `step_sum_lt_of_two_le_card`), `TalentedMonoid.isRefinement`, level-bounded normal forms `pushToLevel`, universal additive cancellativity `TalentedMonoid.instIsCancelAdd`, and cancellativity separation witnesses between $M_Q$ and $T_Q$.

**Main declarations**

- `AddCommMonoid.IsRefinement`, `AddCommMonoid.IsRefinement.of_addEquiv`, `AddCommMonoid.isRefinement_nat`, `AddCommMonoid.isRefinement_finsupp_nat`, `AddCommMonoid.exists_nontrivial_isRefinement_and_not`.
- `Quiver.GraphMonoid.starSum`, `Quiver.GraphMonoid.Step1`, `Quiver.GraphMonoid.Step`, `Quiver.GraphMonoid.step1_add_iff`, `Quiver.GraphMonoid.step_add_iff`, `Quiver.GraphMonoid.step_finset_sum`, `Quiver.GraphMonoid.step1_diamond`, `Quiver.GraphMonoid.step_diamond`, `Quiver.GraphMonoid.mk_eq_mk_iff_exists_step`, `Quiver.GraphMonoid.isRefinement`.
- `Quiver.CoveringQuiver`, `Quiver.CoveringQuiver.instQuiver`, `Quiver.CoveringQuiver.equivProd`, `Quiver.CoveringQuiver.starEquiv`, `Quiver.CoveringQuiver.isRegularVertex_iff`, `Quiver.CoveringQuiver.isSink_iff`, `Quiver.IsRowFinite.coveringQuiver`, `Quiver.CoveringQuiver.isAcyclic`, `Quiver.TalentedMonoid.equivGraphMonoidCovering`.
- `Quiver.TalentedMonoid.starSum`, `Quiver.TalentedMonoid.Step1`, `Quiver.TalentedMonoid.Step`, `Quiver.TalentedMonoid.step1_add_iff`, `Quiver.TalentedMonoid.step_add_iff`, `Quiver.TalentedMonoid.step_finset_sum`, `Quiver.TalentedMonoid.step1_diamond`, `Quiver.TalentedMonoid.step_diamond`, `Quiver.TalentedMonoid.mk_eq_mk_iff_exists_step`, `Quiver.TalentedMonoid.shiftFinsupp`, `Quiver.TalentedMonoid.step_shift`, `Quiver.TalentedMonoid.step_sum_le`, `Quiver.TalentedMonoid.step_sum_lt_of_two_le_card`, `Quiver.TalentedMonoid.isRefinement`, `Quiver.TalentedMonoid.pushToLevel`, `Quiver.TalentedMonoid.step_pushToLevel`, `Quiver.TalentedMonoid.pushToLevel_eq_of_step`, `Quiver.TalentedMonoid.instIsCancelAdd`, `Quiver.exists_not_isCancelAdd_graphMonoid_and_isCancelAdd_talentedMonoid`, `Quiver.not_isCancelAdd_graphMonoid_completeTwoQuiver`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.Confluence` covering refinement monoids, confluence of the Ara–Moreno–Pardo graph-monoid rewriting system, covering quivers, and cancellativity of graph and talented monoids. (87 declarations; Ara, Moreno & Pardo 2006; Hazrat 2013; Abrams, Ara & Siles Molina 2017; Goodearl 2010)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Ara, Moreno & Pardo 2006](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*


### Truncated Covering Quivers, Graded Matrix Embeddings, and Free Retracts

`PaperLib.Algebra.GraphAlgebra.CoveringTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/CoveringTruncation.lean) · 28 public theorems · 29 definitions · 1,381 lines

This module builds the finite acyclic covering-quiver approximations $\overline{Q}_N$ and graded block-matrix embeddings needed to relate finite graded projective $L_k(V)$-modules to idempotent matrices over acyclic Leavitt path algebras:

1. **Finite acyclic covering truncations (`namespace Quiver`)**: `Quiver.CoveringTrunc`, universal acyclicity `CoveringTrunc.isAcyclic`, regularity/sink characterization, level projection `CoveringTrunc.level`, `CoveringTrunc.toTalentedMonoid`, `CoveringTrunc.shift`, and `CoveringTrunc.ofVertexLevel`.
2. **Graded matrix embeddings (`namespace Quiver.LeavittPathAlgebra`)**: the $k$-algebra homomorphism `coveringTruncAlgHom` from `LeavittPathAlgebra k (CoveringTrunc V N)` into `(2 * N + 1) × (2 * N + 1)` matrices over `LeavittPathAlgebra k V`, degree compatibility `coveringTruncAlgHom_mem_grade`, injectivity `coveringTruncAlgHom_injective` over a field, matrix padding `padMat`, and uniform finite-level lifting `exists_pad_family_mem_range_coveringTruncAlgHom`.
3. **Vertex projectives & uniform graded free retracts (`namespace Algebra.GradedK0`, `namespace Quiver.LeavittPathAlgebra`)**: `Algebra.GradedK0.exists_fin_free_surjection`, `Algebra.GradedK0.gradedFiniteProjectiveModules_iff_exists_free_retract`, `vertexModule`, `gradedFiniteProjectiveModules_vertexModule`, `vertexProjective`, `uniformFree`, `homToBlockMat`, `blockMatToHom`, `uniformFreePadRetract`, `exists_uniformFree_retract`, `vertexSum_retract`, biproduct isomorphisms `directSumObjIsoBiproduct`, `finiteProjectiveBiproductIso`, `directSumObjFinAddIsoBiprod`, `fullSubcategoryBiprodIso`, `gradedFiniteProjectiveModules_directSumObj`, and `finrank_range_acyclicDiagonalVertexBlock`.

**Main declarations**

- `Quiver.CoveringTrunc`, `Quiver.CoveringTrunc.equivProd`, `Quiver.CoveringTrunc.isAcyclic`, `Quiver.CoveringTrunc.starEquivOfLt`, `Quiver.CoveringTrunc.isSink_of_idx_eq`, `Quiver.CoveringTrunc.isRegularVertex_iff`, `Quiver.CoveringTrunc.level`, `Quiver.CoveringTrunc.toTalentedMonoid`, `Quiver.CoveringTrunc.shift`, `Quiver.CoveringTrunc.ofVertexLevel`.
- `Quiver.LeavittPathAlgebra.coveringTruncAlgHom`, `Quiver.LeavittPathAlgebra.coveringTruncAlgHom_vertex`, `Quiver.LeavittPathAlgebra.coveringTruncAlgHom_mem_grade`, `Quiver.LeavittPathAlgebra.coveringTruncAlgHom_injective`, `Quiver.LeavittPathAlgebra.padMat`, `Quiver.LeavittPathAlgebra.padMat_zero`, `Quiver.LeavittPathAlgebra.padMat_coveringTruncAlgHom_vertex`, `Quiver.LeavittPathAlgebra.exists_pad_family_mem_range_coveringTruncAlgHom`.
- `Algebra.GradedK0.exists_fin_free_surjection`, `Algebra.GradedK0.gradedFiniteProjectiveModules_iff_exists_free_retract`, `Quiver.LeavittPathAlgebra.vertexModule`, `Quiver.LeavittPathAlgebra.gradedFiniteProjectiveModules_vertexModule`, `Quiver.LeavittPathAlgebra.vertexProjective`, `Quiver.LeavittPathAlgebra.uniformFree`, `Quiver.LeavittPathAlgebra.homToBlockMat`, `Quiver.LeavittPathAlgebra.blockMatToHom`, `Quiver.LeavittPathAlgebra.uniformFreePadRetract`, `Quiver.LeavittPathAlgebra.exists_uniformFree_retract`, `Quiver.LeavittPathAlgebra.vertexSum_retract`, `Quiver.LeavittPathAlgebra.directSumObjIsoBiproduct`, `Quiver.LeavittPathAlgebra.finiteProjectiveBiproductIso`, `Quiver.LeavittPathAlgebra.gradedFiniteProjectiveModules_directSumObj`, `Quiver.LeavittPathAlgebra.directSumObjFinAddIsoBiprod`, `Quiver.LeavittPathAlgebra.fullSubcategoryBiprodIso`, `Quiver.LeavittPathAlgebra.finrank_range_acyclicDiagonalVertexBlock`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.CoveringTruncation` covering finite acyclic covering-quiver truncations, Z-graded block-matrix embeddings, and uniform graded free-module retracts for Leavitt path algebras. (30 declarations; Hazrat 2013; Ara, Moreno & Pardo 2006; Hazrat 2016; Abrams, Ara & Siles Molina 2017)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*; [Ara, Moreno & Pardo 2006](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*


### Cuntz–Krieger Quiver Families and Path Contraction

`PaperLib.Algebra.GraphAlgebra.CuntzKrieger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/CuntzKrieger.lean) · 70 public theorems · 14 definitions · 797 lines

This module develops Cuntz–Krieger quiver families in arbitrary semirings, partial-isometry and orthogonal tail-projection identities, the Cuntz–Krieger path contraction law governed by initial path prefixes, and the concrete `2 × 2` matrix Cuntz–Krieger model of the oriented `A₂` quiver:

1. **Cuntz–Krieger quiver families and path evaluations**: `Quiver.IsCuntzKriegerFamily`, `Quiver.IsUnitalCuntzKriegerFamily`, homomorphism pushforward, opposite-semiring arrow reversal, `Quiver.ckTailProj`, `Quiver.ckRealPath`, and `Quiver.ckGhostPath`.
2. **Partial-isometry identities and path contraction**: corner laws, idempotence and orthogonality of tail projections, path multiplicativity, `Quiver.totalPath_isPrefix_mk_iff`, and the prefix-governed contraction laws `Quiver.IsCuntzKriegerFamily.ckRealPath_mul_ckGhostPath_of_source_ne`, `Quiver.IsCuntzKriegerFamily.ckRealPath_comp_mul_ckGhostPath`, `Quiver.IsCuntzKriegerFamily.ckRealPath_mul_ckGhostPath_self`, `Quiver.IsCuntzKriegerFamily.ckRealPath_mul_ckGhostPath_comp`, and `Quiver.IsCuntzKriegerFamily.ckRealPath_mul_ckGhostPath_eq_zero_of_not_isPrefix`.
3. **Oriented-`A₂` quiver and concrete matrix Cuntz–Krieger witnesses**: `Quiver.OrientedA2`, `Quiver.OrientedA2.matVertex`, `Quiver.OrientedA2.matArrow`, `Quiver.OrientedA2.matGhostArrow`, `Quiver.OrientedA2.isUnitalCuntzKriegerFamily_mat`, and nontrivial positive and separating witnesses on `Matrix (Fin 2) (Fin 2) ℤ`.

**Main declarations**

- `Quiver.IsCuntzKriegerFamily`, `Quiver.IsUnitalCuntzKriegerFamily`, `Quiver.ckTailProj`, `Quiver.ckRealPath`, `Quiver.ckGhostPath`.
- `Quiver.IsCuntzKriegerFamily.arrow_mul_ghostArrow_mul_arrow`, `Quiver.IsCuntzKriegerFamily.ghostArrow_mul_arrow_mul_ghostArrow`, `Quiver.IsCuntzKriegerFamily.ckTailProj_mul_self`, `Quiver.IsCuntzKriegerFamily.ckTailProj_mul_ckTailProj_of_star_ne`, `Quiver.IsCuntzKriegerFamily.arrow_mul_ghostArrow_of_source_ne`.
- `Quiver.totalPath_isPrefix_mk_iff`, `Quiver.IsCuntzKriegerFamily.ckRealPath_comp`, `Quiver.IsCuntzKriegerFamily.ckGhostPath_comp`, `Quiver.IsCuntzKriegerFamily.ckRealPath_mul_ckGhostPath_of_source_ne`, `Quiver.IsCuntzKriegerFamily.ckRealPath_comp_mul_ckGhostPath`, `Quiver.IsCuntzKriegerFamily.ckRealPath_mul_ckGhostPath_self`, `Quiver.IsCuntzKriegerFamily.ckRealPath_mul_ckGhostPath_comp`, `Quiver.IsCuntzKriegerFamily.ckRealPath_mul_ckGhostPath_eq_zero_of_not_isPrefix`.
- `Quiver.OrientedA2`, `Quiver.OrientedA2.matVertex`, `Quiver.OrientedA2.matArrow`, `Quiver.OrientedA2.matGhostArrow`, `Quiver.OrientedA2.isUnitalCuntzKriegerFamily_mat`, `Quiver.exists_isUnitalCuntzKriegerFamily_matrix_int`, `Quiver.exists_not_isCuntzKriegerFamily_and_not_unital_matrix_int`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.CuntzKrieger` covering Cuntz–Krieger quiver families in semirings, partial-isometry and orthogonal projection relations, path contraction governed by prefix comparison, and the 2x2 matrix model of the oriented A_2 quiver. (72 declarations; Cuntz & Krieger 1980; Tomforde 2007; Abrams & Aranda Pino 2008; Abrams, Ara & Siles Molina 2017)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Cuntz & Krieger 1980](https://doi.org/10.1007/bf01390048), *A class of C*-algebras and topological Markov chains*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*


### Hereditary-Saturated Closures, Quotient Quivers, Disjoint Cycles, and Comet Graphs

`PaperLib.Algebra.GraphAlgebra.DisjointCycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/DisjointCycles.lean) · 92 public theorems · 29 definitions · 1,276 lines

Flags: 3 formalization caveats

Combinatorial quiver theory for hereditary-saturated closures, complement quotient quivers, graphs with disjoint cycles, chains of cycle classes, and comet graphs:

1. **Hereditary-saturated closure and saturation layers**: `saturationLayer`, `coe_hereditarySaturatedClosure_eq_iUnion`, and path-absorption laws for `Quiver.hereditarySaturatedClosure`.
2. **Complement quotient correspondence and sink preservation**: `HereditarySaturatedSet.quotient`, `HereditarySaturatedSet.complOrderIso`, `ComplSubquiver.doubleQuotientToCompl` / `complToDoubleQuotient`, sink-freeness preservation, and `sinkEquivComplSubquiverOfNoExitCycles`.
3. **Disjoint cycles and cycle classes**: `HasDisjointCycles`, `BasedCycle`, `IsRotation`, `CycleClass` (`vertices`, `HasExit`, `Reaches`, `ReachesSink`), `basedCycleEquivComplSubquiverOfSinks`, `cycleClassEquivComplSubquiverOfSinks`, disjointness, strict-order properties, and finiteness.
4. **Chains of cycles, maximal chain invariants, and comet graphs**: `IsCycleChain`, `IsExitCycleChain`, `IsSinkCycleChain`, `maxCycleChainLength`, `maxExitCycleChainLength`, `maxSinkCycleChainLength`, the exit/sink maximal-chain equivalence and integer maximum formula, `IsMultiHeadedComet`, `IsComet`, finite sink-free characterizations, and nontrivial witnesses.

**Main declarations**

- `Quiver.saturationLayer`, `Quiver.hereditarySaturatedClosure_mono`, `Quiver.hereditarySaturatedClosure_eq_self`, `Quiver.hereditarySaturatedClosure_coe`, `Quiver.coe_hereditarySaturatedClosure_eq_iUnion`, `Quiver.exists_path_mem_of_mem_hereditarySaturatedClosure`, `Quiver.forall_path_exists_path_mem_of_mem_hereditarySaturatedClosure`, `Quiver.exists_length_forall_path_mem_of_mem_hereditarySaturatedClosure`.
- `Quiver.HereditarySaturatedSet.quotient`, `Quiver.HereditarySaturatedSet.complOrderIso`, `Quiver.ComplSubquiver.doubleQuotientToCompl`, `Quiver.ComplSubquiver.complToDoubleQuotient`, `Quiver.hasNoSinks_complSubquiver_of_hasNoSinks`, `Quiver.hasNoSinks_complSubquiver_of_sinks_subset`, `Quiver.sinkEquivComplSubquiverOfNoExitCycles`.
- `Quiver.HasDisjointCycles`, `Quiver.BasedCycle`, `Quiver.CycleClass`, `Quiver.basedCycleEquivComplSubquiverOfSinks`, `Quiver.cycleClassEquivComplSubquiverOfSinks`, `Quiver.HasDisjointCycles.disjoint_vertices`, `Quiver.HasDisjointCycles.reaches_asymm`, `Quiver.HasDisjointCycles.reaches_trans`, `Quiver.HasDisjointCycles.finite_cycleClass`.
- `Quiver.IsCycleChain`, `Quiver.IsExitCycleChain`, `Quiver.IsSinkCycleChain`, `Quiver.maxCycleChainLength`, `Quiver.maxExitCycleChainLength`, `Quiver.maxSinkCycleChainLength`, `Quiver.HasDisjointCycles.maxExitCycleChainLength_eq_iff_maxSinkCycleChainLength_eq`, `Quiver.HasDisjointCycles.max_two_mul_cycleChain_eq_ite`, `Quiver.HasDisjointCycles.hasExit_iff_exists_reaches`, `Quiver.IsMultiHeadedComet`, `Quiver.IsComet`, `Quiver.hasDisjointCycles_of_forall_not_hasExit`, `Quiver.HasDisjointCycles.maxCycleChainLength_le_one_iff_isMultiHeadedComet`, `Quiver.HasDisjointCycles.maxCycleChainLength_eq_zero_iff_isEmpty`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.DisjointCycles` covering hereditary-saturated vertex closures, complement quotient quivers, quivers with disjoint cycles, cycle-class chains, and comet graphs. (92 declarations; Alahmadi, Alsulami, Jain & Zelmanov 2012; Abrams, Ara & Siles Molina 2017; Tomforde 2007)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Alahmadi, Alsulami, Jain & Zelmanov 2012](https://doi.org/10.1142/s0219498812502258), *Leavitt path algebras of finite Gelfand–Kirillov dimension*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### $\Gamma$-Monoids, Quotient Isomorphism Theorems, Composition Series, and Upper Cyclic Series

`PaperLib.Algebra.GraphAlgebra.GammaMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/GammaMonoid.lean) · 128 public theorems · 55 definitions · 1,375 lines

Commutative monoids with a distributive group action (`DistribMulAction Γ T`), $\Gamma$-order ideals, quotients, Second and Third Isomorphism Theorems, Jordan–Hölder theory in refinement monoids, upper cyclic series for $\mathbb{Z}$-actions, and the bridge to `Quiver.TalentedMonoid`.

**Main declarations**

- `AddCommMonoid.AlgLE`, `AddCommMonoid.AlgLT`, `AddCommMonoid.AlgIncomp`, `AddCommMonoid.GammaMonoidEquiv`, `AddCommMonoid.IsGammaOrderIdeal`, `AddCommMonoid.GammaOrderIdeal`, `AddCommMonoid.GammaOrderIdeal.generate`, `AddCommMonoid.GammaOrderIdeal.mem_sup_iff_exists_add`, `AddCommMonoid.GammaOrderIdeal.jordanHolderLattice`.
- `AddCommMonoid.GammaOrderIdeal.Quotient`, `AddCommMonoid.GammaOrderIdeal.subQuotient`, `AddCommMonoid.GammaOrderIdeal.secondIsoEquiv`, `AddCommMonoid.GammaOrderIdeal.quotientOrderIso`, `AddCommMonoid.GammaOrderIdeal.thirdIsoEquiv`.
- `AddCommMonoid.IsSimple`, `AddCommMonoid.IsCyclicMonoid`, `AddCommMonoid.IsComparableMonoid`, `AddCommMonoid.IsNonComparableMonoid`, `AddCommMonoid.GammaCompositionSeries`, `AddCommMonoid.HasCompositionSeries`, `AddCommMonoid.HasCompositionSeriesOf`, `AddCommMonoid.GammaCompositionSeries.jordanHolder`, `AddCommMonoid.hasCompositionSeriesOf_iff_ideal_and_quotient`, `AddCommMonoid.GammaOrderIdeal.minimalSupSeries`, `AddCommMonoid.GammaOrderIdeal.largestCyclicIdeal`, `AddCommMonoid.GammaOrderIdeal.upperCyclicSeries`, `AddCommMonoid.GammaOrderIdeal.upperCyclicLength`, `AddCommMonoid.GammaOrderIdeal.leadingCyclicIdeal`.
- `Quiver.TalentedMonoid.instDistribMulAction`, `Quiver.TalentedMonoid.gammaOrderIdealOrderIso`, `Quiver.TalentedMonoid.finite_gammaOrderIdeal`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.GammaMonoid` covering Gamma-monoids, Gamma-order-ideals and quotients, isomorphism theorems, Jordan–Hölder composition series in refinement monoids, and upper cyclic series for Z-actions. (132 declarations; Hazrat 2013; Ara, Moreno & Pardo 2006; Hazrat 2016; Goodearl 2010)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*; [Ara, Moreno & Pardo 2006](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*


### Gelfand–Kirillov Dimension of Leavitt Path Algebras

`PaperLib.Algebra.GraphAlgebra.GelfandKirillov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/GelfandKirillov.lean) · 10 public theorems · 5 definitions · 1,314 lines

This module proves the Alahmadi–Alsuhami–Jain–Zelmanov theorem determining the Gelfand–Kirillov dimension `Algebra.gkDim k (Quiver.LeavittPathAlgebra k V)` of the Leavitt path algebra of any finite quiver `V` over any field `k`, unconditionally under standard Lean axioms:

1. **Exponential growth**: `gkDim_eq_top_of_not_hasDisjointCycles` when cycles are not disjoint.
2. **Disjoint-cycles path counting & polynomial bounds**: `gkDim_le_of_hasDisjointCycles`, `two_mul_maxCycleChainLength_sub_one_le_gkDim`, and `two_mul_maxExitCycleChainLength_le_gkDim`.
3. **Main AAJZ theorems & `ℚ`-witnesses**: `gkDim_eq_of_hasDisjointCycles`, `gkDim_eq_ite_of_hasDisjointCycles`, `gkDim_lt_top_iff_hasDisjointCycles`, `gkDim_rat_orientedA2`, `gkDim_rat_disjointTwoLoopsQuiver`, and `gkDim_rat_completeTwoQuiver`.

**Main declarations**

- `Quiver.LeavittPathAlgebra.gkDim_eq_top_of_not_hasDisjointCycles`, `Quiver.LeavittPathAlgebra.gkDim_le_of_hasDisjointCycles`, `Quiver.LeavittPathAlgebra.two_mul_maxCycleChainLength_sub_one_le_gkDim`, `Quiver.LeavittPathAlgebra.two_mul_maxExitCycleChainLength_le_gkDim`.
- `Quiver.LeavittPathAlgebra.gkDim_eq_of_hasDisjointCycles`, `Quiver.LeavittPathAlgebra.gkDim_eq_ite_of_hasDisjointCycles`, `Quiver.LeavittPathAlgebra.gkDim_lt_top_iff_hasDisjointCycles`.
- `Quiver.LeavittPathAlgebra.gkDim_rat_orientedA2`, `Quiver.LeavittPathAlgebra.gkDim_rat_disjointTwoLoopsQuiver`, `Quiver.LeavittPathAlgebra.gkDim_rat_completeTwoQuiver`.

**Literature-linked results**

- *theorem, exact match* — Proves the Alahmadi–Alsulami–Jain–Zelmanov formula for the Gelfand–Kirillov dimension of Leavitt path algebras of finite graphs. (4 declarations; Alahmadi, Alsulami, Jain & Zelmanov 2012)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.GelfandKirillov` covering the Alahmadi–Alsulami–Jain–Zelmanov theorem characterizing polynomial growth and exact Gelfand–Kirillov dimension of Leavitt path algebras of finite quivers via disjoint cycles and cycle chains. (6 declarations; Alahmadi, Alsulami, Jain & Zelmanov 2012; Abrams, Ara & Siles Molina 2017; Krause & Lenagan 1999)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Alahmadi, Alsulami, Jain & Zelmanov 2012](https://doi.org/10.1142/s0219498812502258), *Leavitt path algebras of finite Gelfand–Kirillov dimension*


### Graded Grothendieck Groups and the Talented Monoid Isomorphism for Leavitt Path Algebras

`PaperLib.Algebra.GraphAlgebra.GradedK0` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/GradedK0.lean) · 27 public theorems · 16 definitions · 1,480 lines

This module develops the canonical graded Grothendieck group `Algebra.GradedK0 𝒜` of finitely generated graded projective modules over a $\mathbb{Z}$-graded algebra $(A, \mathcal{A})$, together with its positive cone `Algebra.GradedK0.positiveCone 𝒜`, $\mathbb{Z}$-shift action `Algebra.GradedK0.shiftZPow 𝒜`, and order-preserving $\mathbb{Z}$-isomorphisms `Algebra.GradedK0.OrderZEquiv 𝒜 ℬ`, and proves the Ara–Hazrat–Li–Sims isomorphism $T_V \cong K_0^{\mathrm{gr}}(L_k(V))^+$ for every finite quiver $V$ over a field $k$.

**Main declarations**

- `Algebra.GradedK0`, `Algebra.GradedK0.of`, `Algebra.GradedK0.gradedFiniteProjectiveModulesShift`, `Algebra.GradedK0.shiftZPow`, `Algebra.GradedK0.positiveCone`, `Algebra.GradedK0.positiveConeShift`, `Algebra.GradedK0.OrderZEquiv`, `Algebra.GradedK0.OrderZEquiv.toPositiveConeEquiv`.
- `Quiver.TalentedMonoid.ZEquiv`, `Quiver.LeavittPathAlgebra.vertexProjectiveRegularIsoDirectSum`, `Quiver.LeavittPathAlgebra.splitK0_of_vertexProjective_regular`, `Quiver.LeavittPathAlgebra.talentedToGradedK0PositiveCone`.
- `Quiver.TalentedMonoid.gradedK0PositiveConeEquiv`, `Quiver.TalentedMonoid.nonempty_zEquiv_iff_nonempty_gradedK0OrderZEquiv`, `Quiver.TalentedMonoid.gradedK0_rat_orientedA2_vertex_rel`, `Quiver.TalentedMonoid.gradedK0_rat_orientedA2_v₀_ne_v₁`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.GradedK0` covering canonical graded Grothendieck groups K_0^gr of Z-graded algebras, positive cones, Z-shift actions, and the graded K_0 isomorphism with the talented monoid of a Leavitt path algebra. (27 declarations; Hazrat 2013; Hazrat 2016; Ara, Moreno & Pardo 2006; Abrams, Ara & Siles Molina 2017)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*; [Ara, Moreno & Pardo 2006](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*


### Canonical `ℤ`-Gradings and Homogeneous Normal-Form Spanning on Leavitt Path Algebras

`PaperLib.Algebra.GraphAlgebra.Grading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/Grading.lean) · 33 public theorems · 3 definitions · 485 lines

This module constructs the canonical `ℤ`-grading on the universal Leavitt path algebra `Quiver.LeavittPathAlgebra k V` induced by the signed arrow weight on the doubled quiver `Quiver.Symmetrify V`, establishes homogeneity of the Cuntz–Krieger relators and ideal, and proves homogeneous normal-form spanning and involution degree reversal across all graded components:

1. **Signed arrow weight and homogeneity of Cuntz–Krieger relations (`namespace Quiver`)**: `Quiver.signedArrowWeight`, `Quiver.cuntzKriegerRelatorSet_subset_gradeBy_zero`, and `Quiver.isHomogeneous_cuntzKriegerIdeal`.
2. **Induced internal `ℤ`-grading and homogeneous normal-form spanning (`namespace Quiver.LeavittPathAlgebra`)**: `grade`, `grade_eq_map_mkAlgHom`, `mem_grade_iff`, `isInternal_grade`, `gradedAlgebra`, `one_mem_grade_zero`, `mul_mem_grade`, `vertex_mem_grade_zero`, `arrow_mem_grade_one`, `ghostArrow_mem_grade_neg_one`, `realPath_mem_grade`, `ghostPath_mem_grade`, `normalFormMonomial_mem_grade`, `grade_eq_span_normalForm`, `invol_mem_grade_iff`, and `map_invol_grade`.
3. **Concrete nontrivial grading witnesses on `Quiver.OrientedA2` over `ℤ`**: `arrow_orientedA2_mem_grade_one_int`, `arrow_orientedA2_notMem_grade_zero_int`, and `exists_mem_grade_one_and_notMem_grade_zero_int`.

**Main declarations**

- `Quiver.signedArrowWeight`, `Quiver.cuntzKriegerRelatorSet_subset_gradeBy_zero`, `Quiver.isHomogeneous_cuntzKriegerIdeal`.
- `Quiver.LeavittPathAlgebra.grade`, `Quiver.LeavittPathAlgebra.grade_eq_map_mkAlgHom`, `Quiver.LeavittPathAlgebra.mem_grade_iff`, `Quiver.LeavittPathAlgebra.isInternal_grade`, `Quiver.LeavittPathAlgebra.gradedAlgebra`, `Quiver.LeavittPathAlgebra.one_mem_grade_zero`, `Quiver.LeavittPathAlgebra.mul_mem_grade`, `Quiver.LeavittPathAlgebra.vertex_mem_grade_zero`, `Quiver.LeavittPathAlgebra.arrow_mem_grade_one`, `Quiver.LeavittPathAlgebra.ghostArrow_mem_grade_neg_one`, `Quiver.LeavittPathAlgebra.realPath_mem_grade`, `Quiver.LeavittPathAlgebra.ghostPath_mem_grade`, `Quiver.LeavittPathAlgebra.normalFormMonomial_mem_grade`, `Quiver.LeavittPathAlgebra.grade_eq_span_normalForm`, `Quiver.LeavittPathAlgebra.invol_mem_grade_iff`, `Quiver.LeavittPathAlgebra.map_invol_grade`.
- `Quiver.LeavittPathAlgebra.arrow_orientedA2_mem_grade_one_int`, `Quiver.LeavittPathAlgebra.arrow_orientedA2_notMem_grade_zero_int`, `Quiver.LeavittPathAlgebra.exists_mem_grade_one_and_notMem_grade_zero_int`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.Grading` covering canonical Z-gradings on universal Leavitt path algebras induced by signed arrow weights, homogeneity of Cuntz–Krieger relators, and homogeneous normal-form spanning. (33 declarations; Tomforde 2007; Hazrat 2013; Abrams, Ara & Siles Molina 2017; Hazrat 2016)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*


### Graph Monoids, Talented Monoids, and the Ara–Moreno–Pardo Correspondence

`PaperLib.Algebra.GraphAlgebra.GraphMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/GraphMonoid.lean) · 81 public theorems · 31 definitions · 1,170 lines

This module develops universal presentations and conicality of graph monoids $M_Q$ (`Quiver.GraphMonoid`) and $\mathbb{Z}$-acted talented monoids $T_Q$ (`Quiver.TalentedMonoid`), the complete lattice `Quiver.TalentedMonoid.ZInvariantOrderIdeal`, the Ara–Moreno–Pardo order-ideal lattice isomorphisms for row-finite quivers, sharpness of row-finiteness on `Quiver.InfiniteEmitterTwoQuiver`, and the canonical free sink basis of $M_Q$ for finite acyclic quivers.

**Main declarations**

- `Quiver.graphMonoidAddCon`, `Quiver.GraphMonoid`, `Quiver.GraphMonoid.mk`, `Quiver.GraphMonoid.of`, `Quiver.GraphMonoid.of_eq_sum_star`, `Quiver.GraphMonoid.lift`, `Quiver.GraphMonoid.homEquiv`, `Quiver.GraphMonoid.add_eq_zero_iff`, `Quiver.GraphMonoid.of_ne_zero`.
- `Quiver.talentedMonoidAddCon`, `Quiver.TalentedMonoid`, `Quiver.TalentedMonoid.mk`, `Quiver.TalentedMonoid.of`, `Quiver.TalentedMonoid.of_eq_sum_star_succ`, `Quiver.TalentedMonoid.shift`, `Quiver.TalentedMonoid.liftEquivariant`, `Quiver.TalentedMonoid.equivariantHomEquiv`, `Quiver.TalentedMonoid.add_eq_zero_iff`, `Quiver.TalentedMonoid.of_ne_zero`, `Quiver.TalentedMonoid.IsZInvariantOrderIdeal`, `Quiver.TalentedMonoid.ZInvariantOrderIdeal`.
- `Quiver.HereditarySaturatedSet.toOrderIdeal`, `Quiver.HereditarySaturatedSet.toZInvariantOrderIdeal`, `Quiver.hereditarySaturatedOrderIsoOrderIdeal`, `Quiver.hereditarySaturatedOrderIsoZInvariantOrderIdeal`, `Quiver.not_isRowFinite_infiniteEmitterTwoQuiver`, `Quiver.infiniteEmitterFalseOrderIdeal`, `Quiver.not_isHereditarySet_trace_infiniteEmitterFalseOrderIdeal`, `Quiver.GraphMonoid.acyclicSinkAddEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.GraphMonoid` covering universal graph monoids M_Q, Z-acted talented monoids T_Q, Z-invariant order ideals, the Ara–Moreno–Pardo order-ideal lattice isomorphism with hereditary saturated subsets, and finite acyclic sink bases. (83 declarations; Ara, Moreno & Pardo 2006; Hazrat 2013; Abrams, Ara & Siles Molina 2017; Hazrat 2016)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Ara, Moreno & Pardo 2006](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*


### Hereditary Saturated Ideals, Quotient Leavitt Path Algebras, and Ideal Order-Embeddings

`PaperLib.Algebra.GraphAlgebra.HereditaryIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/HereditaryIdeal.lean) · 76 public theorems · 23 definitions · 1,075 lines

This module develops complement induced subquivers, vertex traces of two-sided ideals, idempotent-generated two-sided ideals, the canonical quotient Leavitt path algebra isomorphism for hereditary saturated subsets of row-finite quivers, and the resulting lattice order-embeddings from hereditary saturated vertex sets and graph-monoid / talented-monoid order-ideals into the two-sided ideal lattice of `Quiver.LeavittPathAlgebra k V`:

1. **Complement induced subquivers (`Quiver.ComplSubquiver`)**: the full induced subquiver on `{u : V // u ∉ H}`, its inclusion `Prefunctor` `ComplSubquiver.incl`, the outgoing-star embedding `ComplSubquiver.starEmbedding`, finiteness transfer `IsRowFinite.complSubquiver`, and preservation of regular vertices and sinks when `H` is saturated (`isRegularVertex_complSubquiver_iff`, `isSink_complSubquiver_iff`).
2. **Vertex traces and idempotent-generated ideals (`namespace Quiver.LeavittPathAlgebra`)**: `vertexTrace`, `hereditaryIdeal`, unconditional hereditary and saturated closure of vertex traces (`isHereditarySet_vertexTrace`, `isSaturatedSet_vertexTrace`, `isHereditarySaturated_vertexTrace`, `vertexTraceHS`) with no finiteness assumption on arrow sets, and the Galois connection `gc_hereditaryIdeal_vertexTraceHS` (`hereditaryIdeal_vertexTrace_le`).
3. **Quotient Leavitt path algebra isomorphism and lattice order-embeddings**: `hereditaryQuotientMk`, `quotientHereditaryAlgEquiv` identifying the quotient `LeavittPathAlgebra k V ⧸ (hereditaryIdeal k H).asIdeal` with `LeavittPathAlgebra k (ComplSubquiver H)` for row-finite `V` and hereditary saturated `H`, exact vertex-trace recovery `vertexTrace_hereditaryIdeal` over nontrivial `k`, `gciHereditaryIdealVertexTraceHS`, `hereditaryIdealOrderEmbedding`, `graphMonoidOrderIdealOrderEmbedding`, and `zInvariantOrderIdealOrderEmbedding`.
4. **Nontrivial positive and negative sharpness witnesses**: proper nontrivial hereditary ideal `{false}` on `DisjointTwoLoopsQuiver` over `ℤ`, and failure of `vertexTrace_hereditaryIdeal` for the hereditary but non-saturated singleton `{OrientedA2.v₁}` on `OrientedA2` (`hereditaryIdeal ℤ {OrientedA2.v₁} = ⊤`).

**Main declarations**

- `Quiver.ComplSubquiver`, `Quiver.ComplSubquiver.incl`, `Quiver.ComplSubquiver.starEmbedding`, `Quiver.IsRowFinite.complSubquiver`, `Quiver.isRegularVertex_complSubquiver_iff`, `Quiver.isSink_complSubquiver_iff`.
- `Quiver.LeavittPathAlgebra.vertexTrace`, `Quiver.LeavittPathAlgebra.vertexTraceHS`, `Quiver.LeavittPathAlgebra.hereditaryIdeal`, `Quiver.LeavittPathAlgebra.hereditaryQuotientMk`, `Quiver.LeavittPathAlgebra.isHereditarySet_vertexTrace`, `Quiver.LeavittPathAlgebra.isSaturatedSet_vertexTrace`, `Quiver.LeavittPathAlgebra.isHereditarySaturated_vertexTrace`, `Quiver.LeavittPathAlgebra.hereditaryIdeal_vertexTrace_le`, `Quiver.LeavittPathAlgebra.gc_hereditaryIdeal_vertexTraceHS`.
- `Quiver.LeavittPathAlgebra.quotientHereditaryAlgEquiv`, `Quiver.LeavittPathAlgebra.quotientHereditaryHSAlgEquiv`, `Quiver.LeavittPathAlgebra.vertexTrace_hereditaryIdeal`, `Quiver.LeavittPathAlgebra.vertexTraceHS_hereditaryIdeal`, `Quiver.LeavittPathAlgebra.gciHereditaryIdealVertexTraceHS`, `Quiver.LeavittPathAlgebra.hereditaryIdealOrderEmbedding`, `Quiver.LeavittPathAlgebra.graphMonoidOrderIdealOrderEmbedding`, `Quiver.LeavittPathAlgebra.zInvariantOrderIdealOrderEmbedding`.
- `Quiver.LeavittPathAlgebra.bot_lt_hereditaryIdeal_disjointTwoLoops_and_lt_top`, `Quiver.LeavittPathAlgebra.hereditaryIdeal_orientedA2_singleton_v₁`, `Quiver.LeavittPathAlgebra.vertexTrace_hereditaryIdeal_orientedA2_singleton_v₁`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.HereditaryIdeal` covering complement induced subquivers, vertex traces of two-sided ideals, idempotent-generated hereditary saturated ideals, quotient Leavitt path algebra isomorphisms, and ideal lattice order-embeddings. (76 declarations; Tomforde 2007; Abrams & Aranda Pino 2008; Ara, Moreno & Pardo 2006; Abrams, Ara & Siles Molina 2017)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*; [Ara, Moreno & Pardo 2006](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*


### Universal Leavitt Path Algebras, Normal-Form Spanning, and Faithful Representations

`PaperLib.Algebra.GraphAlgebra.LeavittPathAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/LeavittPathAlgebra.lean) · 83 public theorems · 29 definitions · 1,292 lines

This module constructs the universal Leavitt path algebra `Quiver.LeavittPathAlgebra k V` of a quiver `V` with finite vertex type over a commutative ring `k` as the quotient of the doubled path algebra `TauCeti.pathAlgebra k (Quiver.Symmetrify V)` modulo its Cuntz–Krieger relation ideal:

1. **Doubled path presentation and universal property**: `Quiver.cuntzKriegerRelatorSet`, `Quiver.cuntzKriegerIdeal`, `Quiver.LeavittPathAlgebra`, `mkAlgHom`, `vertex`, `arrow`, `ghostArrow`, `realPath`, `ghostPath`, `isCuntzKriegerFamily_universal`, `isUnitalCuntzKriegerFamily_universal`, `liftAlgHom`, `algHom_ext`, `algHomEquiv`, and `mapRingHom`.
2. **Canonical involution and normal-form spanning**: `invol`, `opAlgEquiv`, `normalFormMonomial`, `normalFormSet`, `normalFormMonomial_mul_eq_zero_or_mem`, and `span_normalFormSet_eq_top`.
3. **Classical models and faithful representation**: `edgelessAlgEquiv`, `orientedA2AlgEquiv`, and the faithful endomorphism representation on `((V × List (Σ a b : V, a ⟶ b) × ℕ) →₀ k)` proving nonvanishing of all vertex idempotents, arrows, ghost arrows, and path evaluations.

**Main declarations**

- `Quiver.cuntzKriegerRelatorSet`, `Quiver.cuntzKriegerIdeal`, `Quiver.LeavittPathAlgebra`, `mkAlgHom`, `vertex`, `arrow`, `ghostArrow`, `realPath`, `ghostPath`.
- `isCuntzKriegerFamily_universal`, `isUnitalCuntzKriegerFamily_universal`, `liftAlgHom`, `algHom_ext`, `algHomEquiv`, `mapRingHom`, `invol`, `opAlgEquiv`.
- `normalFormMonomial`, `normalFormSet`, `normalFormMonomial_mul_eq_zero_or_mem`, `span_normalFormSet_eq_top`, `edgelessAlgEquiv`, `orientedA2AlgEquiv`.
- `freeRepVertex`, `freeRepArrow`, `freeRepGhostArrow`, `isCuntzKriegerFamily_freeRep`, `isUnitalCuntzKriegerFamily_freeRep`, `freeRepVertex_ne_zero`, `vertex_ne_zero`, `arrow_ne_zero`, `ghostArrow_ne_zero`, `realPath_ne_zero`, `ghostPath_ne_zero`, `instNontrivial`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.LeavittPathAlgebra` covering universal Leavitt path algebras over commutative rings as Cuntz–Krieger quotients of doubled path algebras, normal-form spanning, and faithful free-module representations. (84 declarations; Abrams & Aranda Pino 2008; Tomforde 2007; Cuntz & Krieger 1980; Abrams, Ara & Siles Molina 2017)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Cuntz & Krieger 1980](https://doi.org/10.1007/bf01390048), *A class of C*-algebras and topological Markov chains*


### Normal-Form Bases, Unit-Weight Equivalence, and Length Filtration for Leavitt Path Algebras

`PaperLib.Algebra.GraphAlgebra.NormalFormFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/NormalFormFiltration.lean) · 22 public theorems · 13 definitions · 640 lines

This module builds the canonical `k`-algebra equivalences between `Quiver.LeavittPathAlgebra k V` and unit-weight / row-finite Leavitt path algebras over any finite quiver `V`, transports the Hazrat–Preusser reduced-path basis `nodPathBasis`, and establishes the generator subspace and normal-form length filtration `normalFormFilt` used to compute Gelfand–Kirillov dimension:

1. **Unit-weight / row-finite equivalence & basis transport**: `equivWeightedUnit`, `equivRowFinite`, and `nodPathBasis` (for every choice of special edges `spec`).
2. **D-path embedding & linear independence of monomials**: `monomialDPath`, `isNodPath_monomial_nil`, `isNodPath_monomial_cons_ne`, `isNodPath_monomial_cons_ne_spec`, and `linearIndependent_monomials`.
3. **Generator subspace & exhaustive finite-dimensional ring filtration**: `generatorSubspace`, `one_mem_generatorSubspace`, `finite_generatorSubspace`, `normalFormMonomial_mem_gen_pow`, `normalFormFilt`, `normalFormFilt_isRingFiltration`, `normalFormFilt_isExhaustive`, and `normalFormFilt_finite`.

**Main declarations**

- `Quiver.LeavittPathAlgebra.equivWeightedUnit`, `Quiver.LeavittPathAlgebra.equivRowFinite`, `Quiver.LeavittPathAlgebra.nodPathBasis`, `Quiver.LeavittPathAlgebra.nodPathBasis_apply`.
- `Quiver.LeavittPathAlgebra.monomialDPath`, `Quiver.LeavittPathAlgebra.isNodPath_monomial_nil`, `Quiver.LeavittPathAlgebra.isNodPath_monomial_cons_ne`, `Quiver.LeavittPathAlgebra.isNodPath_monomial_cons_ne_spec`, `Quiver.LeavittPathAlgebra.linearIndependent_monomials`.
- `Quiver.LeavittPathAlgebra.generatorSubspace`, `Quiver.LeavittPathAlgebra.one_mem_generatorSubspace`, `Quiver.LeavittPathAlgebra.finite_generatorSubspace`, `Quiver.LeavittPathAlgebra.normalFormMonomial_mem_gen_pow`, `Quiver.LeavittPathAlgebra.normalFormFilt`, `Quiver.LeavittPathAlgebra.normalFormFilt_isRingFiltration`, `Quiver.LeavittPathAlgebra.normalFormFilt_isExhaustive`, `Quiver.LeavittPathAlgebra.normalFormFilt_finite`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.NormalFormFiltration` covering canonical algebra equivalences with unit-weight Leavitt path algebras, nod-reduced path normal-form bases, and generating length filtrations. (22 declarations; Alahmadi, Alsulami, Jain & Zelmanov 2012; Abrams, Ara & Siles Molina 2017; Abrams & Aranda Pino 2008)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Krause & Lenagan 1999](https://doi.org/10.1090/gsm/022), *Growth of Algebras and Gelfand-Kirillov Dimension*; [Alahmadi, Alsulami, Jain & Zelmanov 2012](https://doi.org/10.1142/s0219498812502258), *Leavitt path algebras of finite Gelfand–Kirillov dimension*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*


### Row-Finite Quivers, Hereditary Saturated Sets, and Monoid Order-Ideals

`PaperLib.Algebra.GraphAlgebra.OrderIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GraphAlgebra/OrderIdeal.lean) · 98 public theorems · 10 definitions · 774 lines

This module develops row-finite quivers, hereditary and saturated vertex subsets of arbitrary quivers, and order-ideals of additive commutative monoids, together with their complete-lattice structures and nontrivial separation witnesses:

1. **Row-finite quivers and hereditary saturated vertex sets (`namespace Quiver`)**: `Quiver.IsRowFinite`, `Quiver.IsHereditarySet`, `Quiver.IsSaturatedSet`, `Quiver.IsHereditarySaturated`, closure laws under $\emptyset$, `Set.univ`, binary intersections, `sInter`, and `iInter`, the bundled type `Quiver.HereditarySaturatedSet` with `SetLike` and `CompleteLattice` (`sInf` equal to set-theoretic intersection), and nontrivial positive and negative witnesses on `Quiver.DisjointTwoLoopsQuiver`, `Quiver.CompleteTwoQuiver`, and `Quiver.InfiniteEmitterTwoQuiver`.
2. **Order-ideals of additive commutative monoids (`namespace AddCommMonoid`)**: `AddCommMonoid.IsOrderIdeal`, the bundled type `AddCommMonoid.OrderIdeal` with `SetLike` and `CompleteLattice` (`sInf` equal to set-theoretic intersection), scalar and finite-sum closure/reflection laws, homomorphic pullback `AddCommMonoid.OrderIdeal.comap`, and nontrivial positive and negative witnesses on `ℕ × ℕ`.

**Main declarations**

- `Quiver.IsRowFinite`, `Quiver.IsHereditarySet`, `Quiver.IsSaturatedSet`, `Quiver.IsHereditarySaturated`, `Quiver.HereditarySaturatedSet`, `Quiver.HereditarySaturatedSet.instCompleteLattice`, `Quiver.HereditarySaturatedSet.coe_sInf`.
- `AddCommMonoid.IsOrderIdeal`, `AddCommMonoid.OrderIdeal`, `AddCommMonoid.OrderIdeal.comap`, `AddCommMonoid.OrderIdeal.instCompleteLattice`, `AddCommMonoid.OrderIdeal.coe_sInf`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GraphAlgebra.OrderIdeal` covering row-finite quivers, complete lattices of hereditary and hereditary-saturated vertex subsets, and additive commutative monoid order-ideals. (98 declarations; Ara, Moreno & Pardo 2006; Tomforde 2007; Abrams, Ara & Siles Molina 2017; Goodearl 2010)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Goodearl 2010](https://doi.org/10.1090/surv/020), *Partially Ordered Abelian Groups with Interpolation*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Ara, Moreno & Pardo 2006](https://doi.org/10.1007/s10468-006-9044-z), *Nonstable K-theory for Graph Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


