# Decision Tree

Area `PaperLib.Computability.DecisionTree` of DeepMind's PaperLib: 8 modules, 767 public theorems, 122 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicDecisionTree` | 166 | Algebraic Expressions, Algebraic Decision Trees, and Polynomial-Time Families |
| `AxisAlignedTree` | 101 | Axis-Aligned Complete Binary Decision Trees, Subtree Indexing, and Subtree Grafting |
| `BreadthFirstIndexing` | 142 | Breadth-First Binary Decision Tree Indexing and Level Partitions |
| `Ensemble` | 63 | Decision Tree Ensembles, Read-Once Trees, and Root-to-Leaf Paths |
| `ObliqueDecisionTree` | 81 | Oblique and Axis-Aligned Hyperplane Decision Trees over Ordered Rings |
| `OptimalTreePrimitives` | 76 | Optimal Decision Tree MILP Primitives over Ordered Rings and Fields |
| `QueryDecisionTree` | 66 | Deterministic Complete Binary Query Decision Trees and Depth Complexity |
| `TreeEnsemble` | 72 | Weighted Decision Tree Ensembles, Proximity Pseudo-Metrics, and Class Probabilities |

### Algebraic Expressions, Algebraic Decision Trees, and Polynomial-Time Families

`PaperLib.Computability.DecisionTree.AlgebraicDecisionTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/DecisionTree/AlgebraicDecisionTree.lean) · 166 public theorems · 29 definitions · 1,075 lines

Syntactic rational-coefficient polynomial expressions, recursive Laplace determinants, algebraic decision and computation trees over linearly ordered fields following Steele–Yao (1982) and Ben-Or (1983), monadic leaf-grafting and bounded `Fin n` loop combinators, polynomial-time algebraic decision tree families, and embeddings of rational oblique hyperplane decision trees.

**Main declarations**

- `Computability.AlgExpr`, `Computability.AlgExpr.eval`, `Computability.AlgExpr.arithOps`, `Computability.AlgExpr.degreeBound`, `Computability.AlgExpr.sumFin`, `Computability.AlgExpr.det`, `Computability.AlgExpr.detOpsBound`: syntactic rational-coefficient polynomial expressions, field evaluation, operation/degree bounds, finite sums, and Laplace matrix determinants.
- `Computability.AlgebraicDecisionTree`, `Computability.AlgebraicDecisionTree.eval`, `Computability.AlgebraicDecisionTree.steps`, `Computability.AlgebraicDecisionTree.worstCaseSteps`, `Computability.AlgebraicDecisionTree.depth`: algebraic decision/computation trees and cost/depth.
- `Computability.AlgebraicDecisionTree.map`, `Computability.AlgebraicDecisionTree.bind`, `Computability.AlgebraicDecisionTree.testEq`, `Computability.AlgebraicDecisionTree.testLe`, `Computability.AlgebraicDecisionTree.testLt`, `Computability.AlgebraicDecisionTree.testPos`, `Computability.AlgebraicDecisionTree.notTree`, `Computability.AlgebraicDecisionTree.andTree`, `Computability.AlgebraicDecisionTree.orTree`, `Computability.AlgebraicDecisionTree.allFin`, `Computability.AlgebraicDecisionTree.anyFin`, `Computability.AlgebraicDecisionTree.findFin`: monadic grafting, depth-`1` comparisons, Boolean connectives, and bounded `Fin n` loops.
- `Computability.DecidableInAlgebraicPolyTime`, `Computability.hyperplaneAlgExpr`, `Computability.castObliqueDecisionTree`, `Computability.AlgebraicDecisionTree.ofObliqueDecisionTree`, `Computability.decidableInAlgebraicPolyTime_real_unitBall`, `Computability.not_exists_worstCaseSteps_eq_zero_real_nonneg`: polynomial-time algebraic decision tree families, Boolean closure, oblique hyperplane embeddings, and complexity witnesses.

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Bürgisser, Clausen & Shokrollahi 1997](https://doi.org/10.1007/978-3-662-03338-8), *Algebraic Complexity Theory*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Steele & Yao 1982](https://doi.org/10.1016/0196-6774(82)90002-5), *Lower bounds for algebraic decision trees*; [Yao 1992](https://doi.org/10.1109/sfcs.1992.267765), *Algebraic decision trees and Euler characteristics*; [Yao 1997](https://doi.org/10.1006/jcss.1997.1495), *Decision Tree Complexity and Betti Numbers*


### Axis-Aligned Complete Binary Decision Trees, Subtree Indexing, and Subtree Grafting

`PaperLib.Computability.DecisionTree.AxisAlignedTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/DecisionTree/AxisAlignedTree.lean) · 101 public theorems · 14 definitions · 1,124 lines

Flags: 2 formalization caveats

This module develops breadth-first descendant and local index translations on complete binary trees over $\mathbb{N}$ together with universe-polymorphic axis-aligned complete binary decision trees over feature index type $J$, linearly ordered threshold carrier $R$, and output label type $Y$:

- Breadth-first subtree index translation (`descendantAt`, `localIndex`) and cumulative $k$-level subtree node sets (`subtreeNodeSet`), including child equivariance, depth additivity, monoid associativity, left/right inversion on $k$-step descendant slices, and pairwise disjointness of subtrees rooted at distinct nodes of equal depth.
- Axis-aligned complete binary decision trees (`AxisAlignedTree`), canonical embedding into deterministic query decision trees (`AxisAlignedTree.toQueryDecisionTree`), root-to-leaf routing (`AxisAlignedTree.routeFrom`, `AxisAlignedTree.routedLeaf`), leaf regions (`AxisAlignedTree.leafRegion`), evaluation (`AxisAlignedTree.eval`), node reachability (`AxisAlignedTree.reachesNode`), and level-wise reachability partitions.
- Recursive tree assembly and surgery primitives following classical classification and regression tree structure (Breiman, Friedman, Olshen, and Stone, *Classification and Regression Trees*, 1984): constant trees (`AxisAlignedTree.constTree`), subtree extraction (`AxisAlignedTree.subtreeAt`), root-split assembly (`AxisAlignedTree.joinSubtrees`), and in-place subtree grafting (`AxisAlignedTree.replaceSubtree`), with level-slice characterizations, routing invariance above the graft depth, and exact reached/unreached evaluation theorems.

**Main declarations**

- `BinaryDecisionTree.descendantAt`, `BinaryDecisionTree.localIndex`, `BinaryDecisionTree.subtreeNodeSet`: breadth-first descendant translation, local index recovery, and cumulative $k$-step subtree node sets.
- `BinaryDecisionTree.AxisAlignedTree`: bundled complete binary axis-aligned decision tree over feature carrier `J`, threshold carrier `R`, and output carrier `Y`.
- `BinaryDecisionTree.AxisAlignedTree.toQueryDecisionTree`, `BinaryDecisionTree.AxisAlignedTree.routeFrom`, `BinaryDecisionTree.AxisAlignedTree.routedLeaf`, `BinaryDecisionTree.AxisAlignedTree.leafRegion`, `BinaryDecisionTree.AxisAlignedTree.eval`, `BinaryDecisionTree.AxisAlignedTree.reachesNode`: query-tree embedding, routing, leaf regions, evaluation, and node reachability.
- `BinaryDecisionTree.AxisAlignedTree.constTree`, `BinaryDecisionTree.AxisAlignedTree.subtreeAt`, `BinaryDecisionTree.AxisAlignedTree.joinSubtrees`, `BinaryDecisionTree.AxisAlignedTree.replaceSubtree`: constant trees, subtree extraction, root-split assembly, and subtree grafting.

**Sources**: [Breiman, Friedman, Olshen & Stone 2017](https://doi.org/10.1201/9781315139470), *Classification And Regression Trees*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Shalev-Shwartz & Ben-David 2014](https://doi.org/10.1017/cbo9781107298019), *Understanding Machine Learning: From Theory to Algorithms*; Knuth 1997, *The art of computer programming. Vol. 1: Fundamental algorithms*


### Breadth-First Binary Decision Tree Indexing and Level Partitions

`PaperLib.Computability.DecisionTree.BreadthFirstIndexing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/DecisionTree/BreadthFirstIndexing.lean) · 142 public theorems · 17 definitions · 923 lines

Flags: 2 formalization caveats

This module formalizes breadth-first node and level indexing for complete binary decision trees of depth $D \in \mathbb{N}$, child-parent index arithmetic, recursive and closed-form dyadic interval descendants, logarithmic node depth $\lfloor \log_2(t + 1) \rfloor$, terminal sub-leaf parenting decompositions, and parity-alternating binary leaf class labels over general and linearly ordered rings:

- Level sets (`treeLevels`, `branchLevels`), node sets (`branchNodes`, `leafNodes`, `allTreeNodes`, `levelBranchNodes`), and leaf-adjacency partitions (`nonLeafAdjBranchNodes`, `leafAdjBranchNodes`).
- Child and parent maps (`leftChild`, `rightChild`, `parentNode`), bidirectional identities, injectivity, parity inversion, and forward/backward level transitions.
- Recursive $k$-step descendant sets (`subtreeLeaves`), dyadic intervals (`subtree_eq_Ico`), step composition (`biUnion_subtreeLeaves`), and pairwise disjointness (`disjoint_subtreeLeaves`).
- Logarithmic node depth (`nodeDepth`), parent depth increment (`nodeDepth_parentNode_add_one`), and terminal sub-leaf decompositions (`subLeaves`, `leftSubLeaves`, `rightSubLeaves`).
- Polymorphic alternating binary leaf class labels (`leafClassLabel`) over any ring $R$, with unit magnitude (`abs_leafClassLabel`) over linearly ordered rings and sibling separation (`leafLabel_left_ne_right`) over nontrivial linearly ordered rings.

**Main declarations**

- `BinaryDecisionTree.treeLevels`, `BinaryDecisionTree.branchLevels`, `BinaryDecisionTree.branchNodes`, `BinaryDecisionTree.leafNodes`, `BinaryDecisionTree.allTreeNodes`, `BinaryDecisionTree.levelBranchNodes`, `BinaryDecisionTree.nonLeafAdjBranchNodes`, `BinaryDecisionTree.leafAdjBranchNodes`: level and node index sets in breadth-first complete binary trees.
- `BinaryDecisionTree.leftChild`, `BinaryDecisionTree.rightChild`, `BinaryDecisionTree.parentNode`: child and parent arithmetic maps on breadth-first node indices.
- `BinaryDecisionTree.subtreeLeaves`, `BinaryDecisionTree.biUnion_subtreeLeaves`, `BinaryDecisionTree.disjoint_subtreeLeaves`: $k$-step descendant sets, step composition, and pairwise disjointness.
- `BinaryDecisionTree.nodeDepth`, `BinaryDecisionTree.subLeaves`, `BinaryDecisionTree.leftSubLeaves`, `BinaryDecisionTree.rightSubLeaves`: logarithmic node depth and terminal left/right sub-leaf sets.
- `BinaryDecisionTree.leafClassLabel`, `BinaryDecisionTree.abs_leafClassLabel`, `BinaryDecisionTree.leafLabel_left_ne_right`: alternating binary leaf class labels $\pm 1$ over rings and linearly ordered rings.

**Sources**: Knuth 1997, *The art of computer programming. Vol. 1: Fundamental algorithms*; Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*


### Decision Tree Ensembles, Read-Once Trees, and Root-to-Leaf Paths

`PaperLib.Computability.DecisionTree.Ensemble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/DecisionTree/Ensemble.lean) · 63 public theorems · 21 definitions · 897 lines

Flags: 1 formalization caveat

This module extends the canonical deterministic decision tree carrier `QueryComplexity.DTree` with edge counts, read-once predicates, root-to-leaf path decompositions, smallest-index deterministic argmax on `Fin c`, majority-voting tree ensembles, and rational-weighted tree ensembles. All results are proved under standard Lean axioms.

**Main declarations**

- `QueryComplexity.DTree.numEdges`, `QueryComplexity.DTree.numEdges_eq_of_numLeaves`, `QueryComplexity.DTree.numLeaves_le_numEdges_add_one`: edge count of a decision tree over a finite answer alphabet and its exact relation to leaf count.
- `QueryComplexity.DTree.ReadOnce`, `QueryComplexity.DTree.IsReadOnce`, `QueryComplexity.DTree.depth_le_card_of_readOnce`: read-once predicate forbidding repeated queries along any root-to-leaf path, and the resulting depth bound `T.depth ≤ Fintype.card I`.
- `QueryComplexity.DTree.Path`, `QueryComplexity.DTree.Path.Matches`, `QueryComplexity.DTree.paths`, `QueryComplexity.DTree.finPaths`, `QueryComplexity.DTree.eval_eq_label_of_mem_paths`, `QueryComplexity.DTree.existsUnique_idx_paths_matches`, `QueryComplexity.DTree.existsUnique_mem_paths_matches`: root-to-leaf path extraction and partitioning of the input space `I → A`.
- `QueryComplexity.argmaxFin`, `QueryComplexity.le_score_argmaxFin`, `QueryComplexity.argmaxFin_le_of_eq`, `QueryComplexity.argmaxFin_eq_iff`, `QueryComplexity.argmaxFin_comp_strictMono`: computable smallest-index argmax on `Fin c` for any linearly ordered score type.
- `QueryComplexity.MajorityTreeEnsemble`, `QueryComplexity.MajorityTreeEnsemble.voteCount`, `QueryComplexity.MajorityTreeEnsemble.eval`, `QueryComplexity.MajorityTreeEnsemble.IsReadOnce`, `QueryComplexity.MajorityTreeEnsemble.size`, `QueryComplexity.MajorityTreeEnsemble.eval_singleton`: majority-voting decision tree ensembles.
- `QueryComplexity.WeightedTreeEnsemble`, `QueryComplexity.WeightedTreeEnsemble.classWeight`, `QueryComplexity.WeightedTreeEnsemble.eval`, `QueryComplexity.WeightedTreeEnsemble.IsReadOnce`, `QueryComplexity.WeightedTreeEnsemble.size`, `QueryComplexity.MajorityTreeEnsemble.toWeighted`, `QueryComplexity.MajorityTreeEnsemble.classWeight_toWeighted`, `QueryComplexity.MajorityTreeEnsemble.eval_toWeighted`: rational-weighted tree ensembles and faithfulness of the unit-weight embedding.
- `QueryComplexity.bitTree`, `QueryComplexity.maj3Ensemble`, `QueryComplexity.maj3Ensemble_isReadOnce`, `QueryComplexity.maj3Ensemble_size`, `QueryComplexity.maj3Ensemble_eval_eq`: concrete 3-tree read-once majority ensemble witness on `Fin 3 → Bool`.

**Sources**: [Breiman, Friedman, Olshen & Stone 2017](https://doi.org/10.1201/9781315139470), *Classification And Regression Trees*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Shalev-Shwartz & Ben-David 2014](https://doi.org/10.1017/cbo9781107298019), *Understanding Machine Learning: From Theory to Algorithms*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Santha 1995](https://doi.org/10.1002/rsa.3240060108), *On the Monte carlo boolean decision tree complexity of read-once formulae*; [Buhrman & de Wolf 2002](https://doi.org/10.1016/s0304-3975(01)00144-x), *Complexity measures and decision tree complexity: a survey*; [Breiman 2001](https://doi.org/10.1023/a:1010933404324), *Random Forests*


### Oblique and Axis-Aligned Hyperplane Decision Trees over Ordered Rings

`PaperLib.Computability.DecisionTree.ObliqueDecisionTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/DecisionTree/ObliqueDecisionTree.lean) · 81 public theorems · 12 definitions · 835 lines

This module formalizes multivariate (oblique) and univariate (axis-aligned) affine hyperplane decision trees over general semirings, rings, linearly ordered semirings, and linearly ordered rings, building on breadth-first binary decision tree indexing:

- Affine hyperplane evaluation (`hyperplaneEval`) over `[Fintype J] [Semiring R]`, Euclidean dot pairing identity (`eval_eq_dot_add`), zero-vector/intercept identities, and commutativity over `[CommSemiring R]`, together with computable single-step oblique branching (`routeStep`) over `[Fintype J] [Semiring R] [LinearOrder R]` and child/depth/level invariants.
- Bundled multivariate oblique decision trees (`ObliqueDecisionTree`), recursive $k$-step routing (`routeFrom`), terminal leaf assignment (`routedLeaf`), leaf regions (`leafRegion`), prediction functions (`predict`), node-locality congruence (`routeFrom_congr`, `routedLeaf_congr`, `predict_congr`), feature-space partition (`disjoint_region`, `leafRegion_eq_empty_of_notMem`, `iUnion_leafRegion`), semiring one-hot indicator expansion (`predict_eq_sum`), and the $2^D$ image cardinality bound (`natCard_range_predict_le`).
- Coordinate unit weight vectors (`univariateWeight`), threshold intercepts (`univariateIntercept`), axis-aligned trees (`ObliqueDecisionTree.IsAxisAligned`), depth-$1$ coordinate stumps (`univariateStump`), bivariate oblique stumps (`obliquePairStump`), strict generalization of axis-aligned trees by oblique trees (`not_isAxisAligned_obliquePairStump`, `exists_isAxisAligned_and_not_isAxisAligned`), and nontriviality/separation witnesses (`exists_routedLeaf_ne`, `exists_predict_ne`, `instNontrivialObliqueDecisionTree`).

**Main declarations**

- `BinaryDecisionTree.hyperplaneEval`, `BinaryDecisionTree.routeStep`: affine hyperplane evaluation and computable single-step oblique branching on breadth-first node indices.
- `BinaryDecisionTree.ObliqueDecisionTree`, `BinaryDecisionTree.ObliqueDecisionTree.routeFrom`, `BinaryDecisionTree.ObliqueDecisionTree.routedLeaf`, `BinaryDecisionTree.ObliqueDecisionTree.leafRegion`, `BinaryDecisionTree.ObliqueDecisionTree.predict`: oblique decision tree data, recursive root-to-leaf routing, leaf regions, and decision functions.
- `BinaryDecisionTree.ObliqueDecisionTree.routeFrom_congr`, `BinaryDecisionTree.ObliqueDecisionTree.routedLeaf_congr`, `BinaryDecisionTree.ObliqueDecisionTree.predict_congr`, `BinaryDecisionTree.ObliqueDecisionTree.natCard_range_predict_le`: node-locality congruence on $\mathcal{B}_D$ and $\mathcal{L}_D$ and $2^D$ range cardinality bound.
- `BinaryDecisionTree.univariateWeight`, `BinaryDecisionTree.univariateIntercept`, `BinaryDecisionTree.ObliqueDecisionTree.IsAxisAligned`, `BinaryDecisionTree.univariateStump`, `BinaryDecisionTree.obliquePairStump`: coordinate unit weights, threshold intercepts, axis-aligned predicate, coordinate stumps, and bivariate oblique stumps.
- `BinaryDecisionTree.not_isAxisAligned_obliquePairStump`, `BinaryDecisionTree.exists_isAxisAligned_and_not_isAxisAligned`, `BinaryDecisionTree.instNontrivialObliqueDecisionTree`: strict separation of oblique from axis-aligned decision trees and carrier nontriviality over nontrivial rings.

**Sources**: [Breiman, Friedman, Olshen & Stone 2017](https://doi.org/10.1201/9781315139470), *Classification And Regression Trees*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Shalev-Shwartz & Ben-David 2014](https://doi.org/10.1017/cbo9781107298019), *Understanding Machine Learning: From Theory to Algorithms*; [Murthy, Kasif & Salzberg 1994](https://zbmath.org/?q=an:0900.68335), *A system for induction of oblique decision trees*; [Wickramarachchi, Robertson, Reale et al. 2015](https://doi.org/10.1016/j.csda.2015.11.006), *HHCART: An oblique decision tree*; [Bertsimas & Dunn 2017](https://doi.org/10.1007/s10994-017-5633-9), *Optimal classification trees*


### Optimal Decision Tree MILP Primitives over Ordered Rings and Fields

`PaperLib.Computability.DecisionTree.OptimalTreePrimitives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/DecisionTree/OptimalTreePrimitives.lean) · 76 public theorems · 7 definitions · 649 lines

This module provides reusable Mixed-Integer Linear Programming (MILP) primitives for Optimal Classification Trees (OCT, OCT-H, and MIRET) over linearly ordered semirings, rings, and fields, building on affine hyperplane evaluation (`hyperplaneEval`) and single-step oblique routing (`routeStep`):

- Canonical big-$M$ constants (`bigMLeft`, `bigMRight`) for left and right hyperplane routing constraints over finite feature index sets $J$, together with positivity and monotonicity bounds (`bigMLeft_pos`, `one_le_bigMLeft`, `bigMRight_eq_bigMLeft_add`, `bigMRight_pos`, `bigMLeft_le_bigMRight`).
- Feature-sample, weight-vector, and intercept normalization predicates (`IsNormalizedSample`, `IsNormalizedWeight`, `IsNormalizedIntercept`) on $[0, 1]^J$ and $[-1, 1]$, together with absolute-value characterizations, closure under zero/negation/coordinate unit vectors, and nontriviality witnesses (`exists_isNormalizedSample`, `exists_not_isNormalizedSample`, `exists_not_isNormalizedWeight`, `exists_not_isNormalizedIntercept`).
- Sharp uniform hyperplane bounds (`abs_mul_le_one_of_normalized`, `abs_hyperplaneEval_le_bigMLeft`, `hyperplaneEval_le_bigMLeft`, `neg_bigMLeft_le_hyperplaneEval`), exact attainment witnesses (`hyperplaneEval_eq_bigMLeft`, `hyperplaneEval_eq_neg_bigMLeft`), big-$M$ activation/deactivation equivalences (`bigMLeft_routing_of_eq_one`, `bigMLeft_routing_of_eq_zero`, `bigMRight_routing_of_eq_one`, `bigMRight_routing_of_eq_zero`), and single-step oblique routing consequences (`routeStep_eq_left_of_bigMLeft`, `routeStep_eq_right_of_bigMRight`).
- Feature and node sparsity linking (`IsSparsityCompatible`), absolute-value and zero-indicator characterizations (`isSparsityCompatible_iff_abs_le`, `isSparsityCompatible_zero_right_iff`), indicator activation (`eq_one_of_isSparsityCompatible_of_ne_zero`), nonnegativity (`nonneg_of_isSparsityCompatible`), normalization transfer (`isNormalizedWeight_of_isSparsityCompatible_le_one`, `isNormalizedIntercept_of_isSparsityCompatible_le_one`), and active/negative witnesses.
- Linearized binary classification mismatch loss (`binaryMismatchLoss`) over fields and linearly ordered fields, including exact $0$-$1$ loss equivalence on $\{-1, 1\}$ (`binaryMismatchLoss_eq_ite`), LP-relaxation bounds on $[-1, 1]$ (`binaryMismatchLoss_nonneg_of_mem_Icc`, `binaryMismatchLoss_le_one_of_mem_Icc`, `binaryMismatchLoss_nonpos_iff_of_mem_Icc`), zero/one/midpoint characterizations (`binaryMismatchLoss_eq_zero_iff`, `binaryMismatchLoss_eq_one_iff`, `binaryMismatchLoss_eq_half_of_zero`), and symmetry on equal-square labels (`binaryMismatchLoss_comm`).

**Main declarations**

- `BinaryDecisionTree.bigMLeft`, `BinaryDecisionTree.bigMRight`: canonical big-$M$ constants $|J| + 1$ and $|J| + 1 + \varepsilon$ for OCT/OCT-H hyperplane routing constraints.
- `BinaryDecisionTree.IsNormalizedSample`, `BinaryDecisionTree.IsNormalizedWeight`, `BinaryDecisionTree.IsNormalizedIntercept`: unit-box $[0, 1]^J$ and symmetric $[-1, 1]$ normalization predicates for samples, hyperplane weights, and intercepts.
- `BinaryDecisionTree.abs_hyperplaneEval_le_bigMLeft`, `BinaryDecisionTree.hyperplaneEval_eq_bigMLeft`, `BinaryDecisionTree.hyperplaneEval_eq_neg_bigMLeft`: sharp uniform bound $|h(a, b, x)| \le |J| + 1$ and exact extremal witnesses on normalized inputs.
- `BinaryDecisionTree.bigMLeft_routing_of_eq_one`, `BinaryDecisionTree.bigMLeft_routing_of_eq_zero`, `BinaryDecisionTree.bigMRight_routing_of_eq_one`, `BinaryDecisionTree.bigMRight_routing_of_eq_zero`, `BinaryDecisionTree.routeStep_eq_left_of_bigMLeft`, `BinaryDecisionTree.routeStep_eq_right_of_bigMRight`: big-$M$ constraint activation/deactivation and exact single-step oblique routing implications.
- `BinaryDecisionTree.IsSparsityCompatible`, `BinaryDecisionTree.eq_one_of_isSparsityCompatible_of_ne_zero`, `BinaryDecisionTree.isNormalizedWeight_of_isSparsityCompatible_le_one`: sparsity-indicator linking predicate $-s \le a \le s$ and normalization transfer.
- `BinaryDecisionTree.binaryMismatchLoss`, `BinaryDecisionTree.binaryMismatchLoss_eq_ite`, `BinaryDecisionTree.binaryMismatchLoss_nonneg_of_mem_Icc`, `BinaryDecisionTree.binaryMismatchLoss_le_one_of_mem_Icc`: linearized binary classification mismatch loss $\frac{1}{2} \hat{y} (\hat{y} - y)$ and its exact and LP-relaxation properties.

**Sources**: [Breiman, Friedman, Olshen & Stone 2017](https://doi.org/10.1201/9781315139470), *Classification And Regression Trees*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Shalev-Shwartz & Ben-David 2014](https://doi.org/10.1017/cbo9781107298019), *Understanding Machine Learning: From Theory to Algorithms*; [Bertsimas & Dunn 2017](https://doi.org/10.1007/s10994-017-5633-9), *Optimal classification trees*; [Aghaei, Gómez & Vayanos 2024](https://doi.org/10.1287/opre.2021.0034), *Strong Optimal Classification Trees*


### Deterministic Complete Binary Query Decision Trees and Depth Complexity

`PaperLib.Computability.DecisionTree.QueryDecisionTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/DecisionTree/QueryDecisionTree.lean) · 66 public theorems · 11 definitions · 773 lines

Flags: 2 formalization caveats

This module formalizes deterministic complete binary query decision trees computing functions $f : X \to Y$ between arbitrary types $X$ and $Y$ over breadth-first node indices in $\mathbb{N}$, together with big-endian Boolean cube leaf bijections, canonical coordinate query trees, and sharp depth lower bounds:

- Single-step Boolean branching (`routeStepBool`), mapping `true` to `leftChild` and `false` to `rightChild`, with subtree, parent, logarithmic depth, and level-transition invariants.
- Complete binary query decision trees (`QueryDecisionTree`), recursive $k$-step routing (`QueryDecisionTree.routeFrom`), terminal routed leaves (`QueryDecisionTree.routedLeaf`), leaf regions (`QueryDecisionTree.leafRegion`), evaluation (`QueryDecisionTree.eval`), and function computation (`QueryDecisionTree.Computes`).
- Node-locality congruence (`QueryDecisionTree.routeFrom_congr`, `QueryDecisionTree.routedLeaf_congr`, `QueryDecisionTree.eval_congr`), leaf-region partitions of the input domain, indicator expansions over commutative additive monoids and semirings, and the $2^D$ range cardinality upper bound (`QueryDecisionTree.natCard_range_eval_le`).
- Big-endian Boolean cube encoding (`boolCubeCode`), leaf bit decoding (`decodeBoolCubeLeaf`), their explicit equivalence `(Fin D → Bool) ≃ {ℓ : ℕ // ℓ ∈ leafNodes D}` (`boolCubeLeafEquiv`), universal coordinate trees (`QueryDecisionTree.ofBoolCube`), sharp depth lower bounds for injective maps (`QueryDecisionTree.depth_le_of_computes_injective`), and nontriviality/separation witnesses.

**Main declarations**

- `BinaryDecisionTree.routeStepBool`: single-step Boolean child routing on breadth-first indices.
- `BinaryDecisionTree.QueryDecisionTree`: bundled deterministic complete binary query decision tree from `X` to `Y`.
- `BinaryDecisionTree.QueryDecisionTree.routeFrom`, `BinaryDecisionTree.QueryDecisionTree.routedLeaf`, `BinaryDecisionTree.QueryDecisionTree.leafRegion`, `BinaryDecisionTree.QueryDecisionTree.eval`, `BinaryDecisionTree.QueryDecisionTree.Computes`: root-to-leaf routing, leaf regions, evaluation, and function computation.
- `BinaryDecisionTree.boolCubeCode`, `BinaryDecisionTree.decodeBoolCubeLeaf`, `BinaryDecisionTree.boolCubeLeafEquiv`: big-endian Boolean cube encoding, leaf decoding, and explicit bijection with `leafNodes D`.
- `BinaryDecisionTree.QueryDecisionTree.ofBoolCube`, `BinaryDecisionTree.QueryDecisionTree.depth_le_of_computes_injective`: canonical coordinate query tree and sharp depth lower bound on the Boolean cube.

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics: With Applications in Computer Science*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*; [Buhrman & de Wolf 2002](https://doi.org/10.1016/s0304-3975(01)00144-x), *Complexity measures and decision tree complexity: a survey*


### Weighted Decision Tree Ensembles, Proximity Pseudo-Metrics, and Class Probabilities

`PaperLib.Computability.DecisionTree.TreeEnsemble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/DecisionTree/TreeEnsemble.lean) · 72 public theorems · 11 definitions · 859 lines

Flags: 4 formalization caveats

This module formalizes weighted ensembles of multivariate (oblique) decision trees over general semirings, rings, linearly ordered rings, and linearly ordered fields, building on `PaperLib.Computability.DecisionTree.ObliqueDecisionTree`:

- Weighted decision tree ensembles (`TreeEnsemble`), weighted ensemble scores (`TreeEnsemble.ensembleScore`), binary thresholded ensemble predictions (`TreeEnsemble.predictEnsemble`) in $\{-1, 1\}$ with unit square and unit absolute value, and specialization to single-tree ensembles (`TreeEnsemble.predictEnsemble_unique`).
- Per-tree same-leaf indicators (`sameLeafIndicator`) with symmetry, $[0, 1]$ bounds, and the discrete per-tree triangle inequality (`one_sub_sameLeafIndicator_triangle`); normalized weighted ensemble proximity measures (`TreeEnsemble.proximityMeasure`) with symmetry, $[0, 1]$ bounds, and characterizations of proximity $1$ and $0$; and the complementary ensemble distance (`TreeEnsemble.ensembleDistance`) satisfying the pseudo-metric axioms including the triangle inequality (`TreeEnsemble.ensembleDistance_triangle`).
- Empirical leaf sample counts (`treeLeafSampleCount`), class-specific leaf sample counts (`treeLeafClassSampleCount`), per-tree leaf class ratios (`treeLeafClassRatio`), ensemble class probability estimates (`TreeEnsemble.ensembleClassProb`), and maximum binary class probability (`TreeEnsemble.maxClassProb`) with $[0, 1]$ bounds, binary probability conservation, and the $1/2 \le \max(p_{c_1}, p_{c_2}) \le 1$ envelope.
- Carrier nontriviality (`instNontrivialTreeEnsemble`) and an explicit unit-weight separation witness (`exists_proximityMeasure_eq_zero_and_one`).

**Main declarations**

- `BinaryDecisionTree.TreeEnsemble`, `BinaryDecisionTree.TreeEnsemble.ensembleScore`, `BinaryDecisionTree.TreeEnsemble.predictEnsemble`, `BinaryDecisionTree.TreeEnsemble.predictEnsemble_unique`: weighted ensembles and predictions.
- `BinaryDecisionTree.sameLeafIndicator`, `BinaryDecisionTree.one_sub_sameLeafIndicator_triangle`, `BinaryDecisionTree.TreeEnsemble.proximityMeasure`, `BinaryDecisionTree.TreeEnsemble.ensembleDistance`, `BinaryDecisionTree.TreeEnsemble.ensembleDistance_triangle`: proximity and pseudo-metric API.
- `BinaryDecisionTree.treeLeafSampleCount`, `BinaryDecisionTree.treeLeafClassSampleCount`, `BinaryDecisionTree.treeLeafClassRatio`, `BinaryDecisionTree.TreeEnsemble.ensembleClassProb`, `BinaryDecisionTree.TreeEnsemble.maxClassProb`, `BinaryDecisionTree.TreeEnsemble.half_le_maxClassProb`: leaf class probabilities and bounds.
- `BinaryDecisionTree.instNontrivialTreeEnsemble`, `BinaryDecisionTree.exists_proximityMeasure_eq_zero_and_one`: nontriviality and active witness.

**Sources**: [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Breiman, Friedman, Olshen & Stone 2017](https://doi.org/10.1201/9781315139470), *Classification And Regression Trees*; [Shalev-Shwartz & Ben-David 2014](https://doi.org/10.1017/cbo9781107298019), *Understanding Machine Learning: From Theory to Algorithms*; [Breiman 2001](https://doi.org/10.1023/a:1010933404324), *Random Forests*; [Wickramarachchi, Robertson, Reale et al. 2015](https://doi.org/10.1016/j.csda.2015.11.006), *HHCART: An oblique decision tree*


