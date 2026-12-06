# Pseudo Cographs Polar

Area `PaperLib.NumberTheory.PseudoCographsPolar` of DeepMind's PaperLib: 6 modules, 301 public theorems, 47 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cograph` | 54 | Graph Joins, Lexicographic Sums, and Cographs |
| `PolarGraph` | 87 | Cluster, Split, Monopolar, and Polar Graphs and the Eight-Vertex Cograph Threshold |
| `PseudoCograph` | 38 | Pseudo-Cographs, Five-Vertex Obstruction, and Vertex-Transitive Rigidity |
| `UnitaryCayley` | 49 | Tensor Products, Integral Circulant GCD-Graphs, and Unitary Cayley Classifications |
| `ZeroDivisorClassification` | 15 | Exceptional Modulus `2p³` and Prime-Factorization Zero-Divisor Graph Classifications |
| `ZeroDivisorGraph` | 58 | Zero-Divisor Graphs, Totient Strata, and Prime-Power / Semiprime Structure |

### Graph Joins, Lexicographic Sums, and Cographs

`PaperLib.NumberTheory.PseudoCographsPolar.Cograph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PseudoCographsPolar/Cograph.lean) · 54 public theorems · 14 definitions · 678 lines

This module develops the structural and metric theory of graph joins, indexed lexicographic (modular) sums, and cographs (`P₄`-free simple graphs) on arbitrary vertex types, together with Seinsche's complement-connectivity dichotomy on finite vertex types and an explicit infinite counterexample demonstrating the necessity of finiteness.

**Main declarations**

- `SimpleGraph.join`, `SimpleGraph.join_eq_sup_completeBipartiteGraph`, `SimpleGraph.compl_join_eq_sum_compl`, `SimpleGraph.compl_sum_eq_join_compl`, `SimpleGraph.Embedding.joinInl`, `SimpleGraph.Embedding.joinInr`, `SimpleGraph.Iso.joinComm`, `SimpleGraph.Iso.joinAssoc`, `SimpleGraph.Iso.joinCongr`: binary complete join, De Morgan duality with `SimpleGraph.sum` (`⊕g`), and canonical embeddings and isomorphisms.
- `SimpleGraph.sigmaLex`, `SimpleGraph.sigmaSum`, `SimpleGraph.sigmaJoin`, `SimpleGraph.compl_sigmaLex`, `SimpleGraph.compl_sigmaJoin`, `SimpleGraph.compl_sigmaSum`, `SimpleGraph.sigmaJoin_bot`, `SimpleGraph.Embedding.sigmaLexFiber`, `SimpleGraph.Embedding.sigmaLexBase`, `SimpleGraph.Iso.sigmaLexCongr`: indexed lexicographic sum, indexed disjoint sum and complete join, De Morgan dualities, and `completeMultipartiteGraph`.
- `SimpleGraph.IsInducedP4`, `SimpleGraph.IsInducedP4.reverse`, `SimpleGraph.isInducedP4_compl_iff`, `SimpleGraph.IsInducedP4.pathGraphFourEmbedding`, `SimpleGraph.IsInducedP4.of_pathGraphFourEmbedding`: induced four-vertex paths and `pathGraph 4` embeddings.
- `SimpleGraph.IsCograph`, `SimpleGraph.isCograph_compl`, `SimpleGraph.Embedding.isCograph`, `SimpleGraph.IsCograph.induce`, `SimpleGraph.IsCompleteMultipartite.isCograph`, `SimpleGraph.IsCograph.sigmaLex`, `SimpleGraph.sigmaLex_isCograph_iff`, `SimpleGraph.sigmaSum_isCograph_iff`, `SimpleGraph.sigmaJoin_isCograph_iff`, `SimpleGraph.isCograph_sum_iff`, `SimpleGraph.isCograph_join_iff`, `SimpleGraph.isCograph_of_adj_iff_rel`: cographs, modular substitution, and relational blow-ups.
- `SimpleGraph.clopenSumIso`, `SimpleGraph.exists_clopen_split_of_not_preconnected`, `SimpleGraph.compl_induce`, `SimpleGraph.IsCograph.not_preconnected_or_not_preconnected_compl`, `SimpleGraph.isCograph_iff_forall_induce_not_preconnected`, `SimpleGraph.IsCograph.edist_le_two_of_reachable`: clopen splitting, Seinsche's dichotomy, and diameter-two bound.
- `SimpleGraph.intParityMinGraph`, `SimpleGraph.intParityMinGraph_isCograph`, `SimpleGraph.intParityMinGraph_connected`, `SimpleGraph.intParityMinGraph_compl_connected`, `SimpleGraph.isCograph_cycleGraph_four`, `SimpleGraph.not_isCograph_pathGraph_four`, `SimpleGraph.not_isCograph_cycleGraph_five`: infinite sharpness and finite nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.Cograph (Graph Joins, Lexicographic Sums, and Cographs). (15 declarations; Corneil, Lerchs & Burlingham 1981; Seinsche 1974)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.Cograph (Graph Joins, Lexicographic Sums, and Cographs). (15 declarations; Corneil, Lerchs & Burlingham 1981; Seinsche 1974)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.Cograph (Graph Joins, Lexicographic Sums, and Cographs). (15 declarations; Corneil, Lerchs & Burlingham 1981; Seinsche 1974)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.Cograph (Graph Joins, Lexicographic Sums, and Cographs). (9 declarations; Corneil, Lerchs & Burlingham 1981; Seinsche 1974)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Corneil, Lerchs & Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*; [Seinsche 1974](https://doi.org/10.1016/0095-8956(74)90063-x), *On a property of the class of n-colorable graphs*


### Cluster, Split, Monopolar, and Polar Graphs and the Eight-Vertex Cograph Threshold

`PaperLib.NumberTheory.PseudoCographsPolar.PolarGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PseudoCographsPolar/PolarGraph.lean) · 87 public theorems · 10 definitions · 804 lines

This module develops the partition-defined hierarchy of cluster, split, monopolar, and polar simple graphs on arbitrary vertex types, establishes their complement dualities, hereditary closure, bipartite and complete-multipartite inclusions, additive threshold weight criteria, and small-order automaticity, proves the exact disjoint-sum and complete-join polarity dichotomies, and establishes the sharp seven-vertex threshold below which every finite cograph is polar together with the eight-vertex non-polar cograph obstruction `wheelFour ⊕g pathGraph 3`.

**Main declarations**

- `SimpleGraph.IsClusterGraph`, `SimpleGraph.IsSplitGraph`, `SimpleGraph.IsMonopolar`, `SimpleGraph.IsPolar`: cluster, split, monopolar, and polar graph predicates.
- `SimpleGraph.isClusterGraph_iff_compl_isCompleteMultipartite`, `SimpleGraph.isClusterGraph_iff_isEmpty_pathGraphThreeEmbedding`, `SimpleGraph.IsClusterGraph.isCograph`, `SimpleGraph.sum_isClusterGraph_iff`, `SimpleGraph.join_isCompleteMultipartite_iff`: cluster/multipartite duality and `P₃`-freeness.
- `SimpleGraph.IsSplitGraph.isMonopolar`, `SimpleGraph.IsBipartite.isMonopolar`, `SimpleGraph.IsMonopolar.isPolar`, `SimpleGraph.IsCompleteMultipartite.isPolar`, `SimpleGraph.isSplitGraph_compl`, `SimpleGraph.isPolar_compl`: inclusions and self-duality.
- `SimpleGraph.isSplitGraph_of_adj_iff_le_add`, `SimpleGraph.isCograph_of_adj_iff_le_add`, `SimpleGraph.isMonopolar_of_card_le_four`, `SimpleGraph.cycleGraph_five_isMonopolar`: additive threshold graphs, small-order bounds, and `C₅`.
- `SimpleGraph.sum_isMonopolar_iff`, `SimpleGraph.sum_isPolar_iff`, `SimpleGraph.join_isPolar_iff`, `SimpleGraph.IsCograph.isPolar_of_card_le_seven`, `SimpleGraph.wheelFour`, `SimpleGraph.not_wheelFour_sum_pathGraph_three_isPolar`: sum/join dichotomies and `|V| ≤ 7`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PolarGraph (Cluster, Split, Monopolar, and Polar Graphs and the Eight-Vertex Cograph Threshold). (15 declarations; Chernyak & Chernyak 1986; Merris 2003; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PolarGraph (Cluster, Split, Monopolar, and Polar Graphs and the Eight-Vertex Cograph Threshold). (15 declarations; Chernyak & Chernyak 1986; Merris 2003; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PolarGraph (Cluster, Split, Monopolar, and Polar Graphs and the Eight-Vertex Cograph Threshold). (15 declarations; Chernyak & Chernyak 1986; Merris 2003; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PolarGraph (Cluster, Split, Monopolar, and Polar Graphs and the Eight-Vertex Cograph Threshold). (15 declarations; Chernyak & Chernyak 1986; Merris 2003; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PolarGraph (Cluster, Split, Monopolar, and Polar Graphs and the Eight-Vertex Cograph Threshold). (15 declarations; Chernyak & Chernyak 1986; Merris 2003; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PolarGraph (Cluster, Split, Monopolar, and Polar Graphs and the Eight-Vertex Cograph Threshold). (12 declarations; Chernyak & Chernyak 1986; Merris 2003; Corneil, Lerchs & Burlingham 1981)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chernyak & Chernyak 1986](https://doi.org/10.1016/0012-365x(86)90113-5), *About recognizing (alpha, beta) classes of polar graphs*; [Merris 2003](https://doi.org/10.1016/s0195-6698(03)00030-1), *Split graphs*; [Corneil, Lerchs & Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*


### Pseudo-Cographs, Five-Vertex Obstruction, and Vertex-Transitive Rigidity

`PaperLib.NumberTheory.PseudoCographsPolar.PseudoCograph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PseudoCographsPolar/PseudoCograph.lean) · 38 public theorems · 3 definitions · 716 lines

This module develops the structural and symmetry theory of pseudo-cographs (simple graphs becoming cographs after deleting at most one vertex) and vertex-transitive simple graphs on arbitrary vertex types:

- **Equivalent piercing characterizations and permanence** (`SimpleGraph.IsPseudoCograph`, `SimpleGraph.tfae_isPseudoCograph`): equivalence of subsingleton-deletion cograph reduction, cograph-or-singleton-deletion reduction, empty-or-singleton-deletion reduction, and single-vertex piercing of all induced `P₄`s; decidability on finite vertex types; closure under complementation, induced embeddings, induced subgraphs, and isomorphism; and small-order and path examples (`≤ 4` vertices, `pathGraph 4`, `pathGraph 5`).
- **Disjoint-sum and complete-join dichotomies** (`SimpleGraph.sum_isPseudoCograph_iff`, `SimpleGraph.join_isPseudoCograph_iff`): `G ⊕g H` and `G.join H` are pseudo-cographs if and only if one factor is a cograph and the other is a pseudo-cograph, with no nonemptiness hypotheses.
- **Unique five-vertex obstruction** (`SimpleGraph.not_cycleGraph_five_isPseudoCograph`, `SimpleGraph.not_isPseudoCograph_iff_nonempty_iso_cycleGraph_five`): on a five-vertex type, a simple graph fails to be a pseudo-cograph if and only if it is isomorphic to `cycleGraph 5`.
- **Vertex-transitive rigidity** (`SimpleGraph.IsVertexTransitive`, `SimpleGraph.IsVertexTransitive.isPseudoCograph_iff_isCograph`, `SimpleGraph.mulCayley_isPseudoCograph_iff_isCograph`, `SimpleGraph.addCayley_isPseudoCograph_iff_isCograph`, `SimpleGraph.circulantGraph_isPseudoCograph_iff_isCograph`): every vertex-transitive pseudo-cograph on an arbitrary (possibly infinite) vertex type is already a cograph, specializing to multiplicative/additive Cayley graphs and circulant graphs.

**Main declarations**

- `SimpleGraph.IsPseudoCograph`, `SimpleGraph.isPseudoCograph_def`, `SimpleGraph.isPseudoCograph_iff`: pseudo-cographs via deletion of a subsingleton vertex set.
- `SimpleGraph.IsVertexTransitive`, `SimpleGraph.isVertexTransitive_def`, `SimpleGraph.isVertexTransitive_iff`: vertex-transitive simple graphs via graph automorphisms.
- `SimpleGraph.isPseudoCograph_iff_isCograph_or_exists`, `SimpleGraph.isPseudoCograph_iff_isEmpty_or_exists`, `SimpleGraph.isPseudoCograph_iff_isCograph_or_exists_piercing`, `SimpleGraph.tfae_isPseudoCograph`, `SimpleGraph.instDecidableIsPseudoCograph`: equivalent characterizations and finite decidability.
- `SimpleGraph.IsCograph.isPseudoCograph`, `SimpleGraph.IsPseudoCograph.of_induce_compl_singleton`, `SimpleGraph.isPseudoCograph_bot`, `SimpleGraph.isPseudoCograph_top`, `SimpleGraph.isPseudoCograph_compl`, `SimpleGraph.IsPseudoCograph.comap`, `SimpleGraph.IsPseudoCograph.induce`, `SimpleGraph.Iso.isPseudoCograph_iff`, `SimpleGraph.isPseudoCograph_of_subsingleton`, `SimpleGraph.isPseudoCograph_of_card_le_four`, `SimpleGraph.pathGraph_four_isPseudoCograph`, `SimpleGraph.pathGraph_five_isPseudoCograph`, `SimpleGraph.exists_isPseudoCograph_not_isCograph_fin_four`: constructors, hereditary permanence, and small-order witnesses.
- `SimpleGraph.sum_isPseudoCograph_iff`, `SimpleGraph.join_isPseudoCograph_iff`, `SimpleGraph.not_pathGraph_four_sum_isPseudoCograph`, `SimpleGraph.not_pathGraph_four_join_isPseudoCograph`: disjoint-sum and complete-join dichotomies.
- `SimpleGraph.not_cycleGraph_five_isPseudoCograph`, `SimpleGraph.not_isPseudoCograph_iff_nonempty_iso_cycleGraph_five`, `SimpleGraph.exists_isPseudoCograph_fin_five`, `SimpleGraph.exists_not_isPseudoCograph_fin_five`: unique five-vertex obstruction `cycleGraph 5` and five-vertex witnesses.
- `SimpleGraph.IsVertexTransitive.isPseudoCograph_iff_isCograph`, `SimpleGraph.mulCayley_isVertexTransitive`, `SimpleGraph.addCayley_isVertexTransitive`, `SimpleGraph.mulCayley_isPseudoCograph_iff_isCograph`, `SimpleGraph.addCayley_isPseudoCograph_iff_isCograph`, `SimpleGraph.circulantGraph_isVertexTransitive`, `SimpleGraph.circulantGraph_isPseudoCograph_iff_isCograph`, `SimpleGraph.cycleGraph_four_isVertexTransitive`, `SimpleGraph.not_pathGraph_four_isVertexTransitive`, `SimpleGraph.exists_isVertexTransitive_fin_four`, `SimpleGraph.exists_not_isVertexTransitive_fin_four`: vertex-transitive rigidity, Cayley and circulant specializations, and nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PseudoCograph (Pseudo-Cographs, Five-Vertex Obstruction, and Vertex-Transitive Rigidity). (15 declarations; Corneil, Lerchs & Burlingham 1981; Cai 1996; Seinsche 1974)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PseudoCograph (Pseudo-Cographs, Five-Vertex Obstruction, and Vertex-Transitive Rigidity). (15 declarations; Corneil, Lerchs & Burlingham 1981; Cai 1996; Seinsche 1974)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.PseudoCograph (Pseudo-Cographs, Five-Vertex Obstruction, and Vertex-Transitive Rigidity). (8 declarations; Corneil, Lerchs & Burlingham 1981; Cai 1996; Seinsche 1974)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Corneil, Lerchs & Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*; [Cai 1996](https://doi.org/10.1016/0020-0190(96)00050-6), *Fixed-parameter tractability of graph modification problems for hereditary properties*; [Seinsche 1974](https://doi.org/10.1016/0095-8956(74)90063-x), *On a property of the class of n-colorable graphs*


### Tensor Products, Integral Circulant GCD-Graphs, and Unitary Cayley Classifications

`PaperLib.NumberTheory.PseudoCographsPolar.UnitaryCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PseudoCographsPolar/UnitaryCayley.lean) · 49 public theorems · 13 definitions · 854 lines

This module completes the strict incomparability between pseudo-cographs and polar graphs, defines the tensor (direct) product of simple graphs, unitary Cayley graphs `X_n` on `ZMod n` for all `n : ℕ`, and integral circulant gcd-graphs `ICG_n(D)` on `ZMod n` for `n ≠ 0` and `D : Set ℕ`, establishes tensor-product cograph and polarity obstructions together with Chinese Remainder factorizations of unitary Cayley graphs, proves that every prime-power integral circulant gcd-graph `ICG_{p^k}(D)` is a cograph via Euclidean-division modular substitution, and derives the complete arithmetic classifications of cograph, pseudo-cograph, and polar unitary Cayley graphs.

**Main declarations**

- `SimpleGraph.tensorProd`, `SimpleGraph.unitaryCayleyGraph`, `SimpleGraph.icgGraph`: tensor product of simple graphs, unitary Cayley graphs `X_n`, and integral circulant gcd-graphs `ICG_n(D)`.
- `SimpleGraph.not_tensorProd_isCograph_of_adj_of_triangle`, `SimpleGraph.not_top_tensorProd_fin_three_isPolar`, `SimpleGraph.not_tensorProd_isPolar_of_triangle_of_triangle`, `SimpleGraph.unitaryCayleyGraphMulIso`: tensor obstructions and Chinese Remainder factorization.
- `SimpleGraph.icgGraph_prime_pow_isCograph`, `SimpleGraph.icgGraph_isCograph_of_eq_prime_pow`, `SimpleGraph.unitaryCayleyGraph_prime_pow_isCompleteMultipartite`: prime-power integral circulant cograph theorem and complete-multipartite structure of `X_{p^k}`.
- `SimpleGraph.unitaryCayleyGraph_isCograph_iff`, `SimpleGraph.unitaryCayleyGraph_isPseudoCograph_iff`, `SimpleGraph.unitaryCayleyGraph_isBipartite_of_even`, `SimpleGraph.unitaryCayleyGraph_isPolar_iff`: complete arithmetic classifications.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.UnitaryCayley (Tensor Products, Integral Circulant GCD-Graphs, and Unitary Cayley Classifications). (15 declarations; Klotz & Sander 2007; Chernyak & Chernyak 1986; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.UnitaryCayley (Tensor Products, Integral Circulant GCD-Graphs, and Unitary Cayley Classifications). (15 declarations; Klotz & Sander 2007; Chernyak & Chernyak 1986; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.UnitaryCayley (Tensor Products, Integral Circulant GCD-Graphs, and Unitary Cayley Classifications). (15 declarations; Klotz & Sander 2007; Chernyak & Chernyak 1986; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.UnitaryCayley (Tensor Products, Integral Circulant GCD-Graphs, and Unitary Cayley Classifications). (4 declarations; Klotz & Sander 2007; Chernyak & Chernyak 1986; Corneil, Lerchs & Burlingham 1981)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Klotz & Sander 2007](https://doi.org/10.37236/963), *Some Properties of Unitary Cayley Graphs*; [Corneil, Lerchs & Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*; [Chernyak & Chernyak 1986](https://doi.org/10.1016/0012-365x(86)90113-5), *About recognizing (alpha, beta) classes of polar graphs*


### Exceptional Modulus `2p³` and Prime-Factorization Zero-Divisor Graph Classifications

`PaperLib.NumberTheory.PseudoCographsPolar.ZeroDivisorClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PseudoCographsPolar/ZeroDivisorClassification.lean) · 15 public theorems · 0 definitions · 560 lines

This module establishes the cograph, pseudo-cograph, and polar structure of the exceptional dyadic-cubic zero-divisor graph family `SimpleGraph.zeroDivisorGraph (ZMod (2 * p ^ 3))` for odd primes `p` and of three-prime squarefree moduli `ZMod (p * q * r)`, and proves the complete prime-factorization classifications of cograph and pseudo-cograph zero-divisor graphs over `ZMod n` for all natural numbers `n : ℕ`.

**Main declarations**

- `SimpleGraph.not_zeroDivisorGraph_zmod_two_mul_cube_isCograph`, `SimpleGraph.zeroDivisorGraph_zmod_two_mul_cube_isPseudoCograph`, `SimpleGraph.zeroDivisorGraph_zmod_two_mul_cube_isPolar`: the exceptional modulus `2 * p ^ 3`.
- `SimpleGraph.zeroDivisorGraph_zmod_mul_three_primes_isPolar`, `SimpleGraph.not_zeroDivisorGraph_zmod_mul_three_primes_isPseudoCograph`: polarity and non-pseudo-cograph obstruction for `p * q * r`.
- `SimpleGraph.zeroDivisorGraph_zmod_isCograph_iff`, `SimpleGraph.zeroDivisorGraph_zmod_isPseudoCograph_iff`: complete prime-factorization classifications over `ZMod n` for all `n : ℕ`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.ZeroDivisorClassification (Exceptional Modulus 2p³ and Prime-Factorization Zero-Divisor Graph Classifications). (15 declarations; Anderson & Livingston 1999; Akbari & Mohammadian 2003; Corneil, Lerchs & Burlingham 1981)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Anderson & Livingston 1999](https://doi.org/10.1006/jabr.1998.7840), *The Zero-Divisor Graph of a Commutative Ring*; [Akbari & Mohammadian 2003](https://doi.org/10.1016/s0021-8693(03)00435-6), *On the zero-divisor graph of a commutative ring*; [Corneil, Lerchs & Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*


### Zero-Divisor Graphs, Totient Strata, and Prime-Power / Semiprime Structure

`PaperLib.NumberTheory.PseudoCographsPolar.ZeroDivisorGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PseudoCographsPolar/ZeroDivisorGraph.lean) · 58 public theorems · 7 definitions · 929 lines

This module develops the structural, polar, cograph, and pseudo-cograph theory of zero-divisor graphs `SimpleGraph.zeroDivisorGraph M` on `Ring.nonZeroZeroDivisors M` for commutative monoids with zero `M` and integer residue rings `ZMod n`, covering functoriality, proper-divisor gcd strata of size `φ(n / d)` (`ZMod.zeroDivisorStratum`), four-divisor and four-quotient `P₄` obstructions, prime-power valuation threshold structure, semiprime bipartite isomorphisms `Γ(ℤ/(pq)ℤ) ≃g K_{q-1, p-1}`, and `ZMod (p ^ 2 * q)` monopolarity and `2 ∈ {p, q}` pseudo-cograph dichotomy.

**Main declarations**

- `SimpleGraph.zeroDivisorGraph`, `MulEquiv.zeroDivisorGraphIso`, `RingEquiv.zeroDivisorGraphIso`, `Ring.isEmpty_nonZeroZeroDivisors_iff_noZeroDivisors`, `ZMod.zeroDivisorStratum`, `ZMod.card_zeroDivisorStratum`, `ZMod.zeroDivisorGraph_adj_iff_dvd_mul`, `ZMod.card_zeroDivisorStratum_eq_one_iff`, `ZMod.zeroDivisorStratum_half_eq_singleton`.
- `SimpleGraph.not_zeroDivisorGraph_zmod_isCograph_of_four_divisors`, `SimpleGraph.not_zeroDivisorGraph_zmod_isPseudoCograph_of_four_divisors`, `SimpleGraph.divisorQuotientGraph`, `SimpleGraph.induce_compl_singleton_isCograph_of_divisorQuotient`, `SimpleGraph.not_zeroDivisorGraph_zmod_isPseudoCograph_of_four_quotients`, `SimpleGraph.zeroDivisorGraph_zmod_prime_pow_isSplitGraph`, `SimpleGraph.zeroDivisorGraphSemiprimeIso`, `SimpleGraph.zeroDivisorGraph_zmod_sq_mul_prime_isPseudoCograph_iff`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.ZeroDivisorGraph (Zero-Divisor Graphs, Totient Strata, and Prime-Power / Semiprime Structure). (15 declarations; Anderson & Livingston 1999; Akbari & Mohammadian 2003; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.ZeroDivisorGraph (Zero-Divisor Graphs, Totient Strata, and Prime-Power / Semiprime Structure). (15 declarations; Anderson & Livingston 1999; Akbari & Mohammadian 2003; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.ZeroDivisorGraph (Zero-Divisor Graphs, Totient Strata, and Prime-Power / Semiprime Structure). (15 declarations; Anderson & Livingston 1999; Akbari & Mohammadian 2003; Corneil, Lerchs & Burlingham 1981)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in PseudoCographsPolar.ZeroDivisorGraph (Zero-Divisor Graphs, Totient Strata, and Prime-Power / Semiprime Structure). (13 declarations; Anderson & Livingston 1999; Akbari & Mohammadian 2003; Corneil, Lerchs & Burlingham 1981)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Anderson & Livingston 1999](https://doi.org/10.1006/jabr.1998.7840), *The Zero-Divisor Graph of a Commutative Ring*; [Akbari & Mohammadian 2003](https://doi.org/10.1016/s0021-8693(03)00435-6), *On the zero-divisor graph of a commutative ring*; [Corneil, Lerchs & Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*


