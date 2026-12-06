# Countable

Area `PaperLib.Data.Countable` of DeepMind's PaperLib: 4 modules, 263 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CantorBernsteinKonig` | 59 | Effective Cantor-Schröder-Bernstein, König's Infinity Lemma, Rado Selection, and Back-and-Forth |
| `CofinalRosenbergPairing` | 69 | Countable Cofinal Exhaustions, Uniform Diagonal Extraction, and Rosenberg--Strong Pairing |
| `CountableCantorRado` | 90 | Countable Closures, Lawvere–Cantor Diagonalization, and the Countable Rado Graph |
| `FueterPolyaPairing` | 45 | Countable Bijections: Calkin–Wilf, Stern–Brocot, Szudzik Pairing, and Fueter–Pólya Uniqueness |

### Effective Cantor-Schröder-Bernstein, König's Infinity Lemma, Rado Selection, and Back-and-Forth

`PaperLib.Data.Countable.CantorBernsteinKonig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Countable/CantorBernsteinKonig.lean) · 59 public theorems · 22 definitions · 1,402 lines

This module develops four classical pillars of countable combinatorics and order theory under standard Lean axioms:

1. **Banach's ancestry-chain decomposition and effective Cantor-Schröder-Bernstein:** Given injections `f : α → β` and `g : β → α`, the domains `α` and `β` partition into three pairwise disjoint orbit classes (`banachEvenA`/`banachOddA`/`banachInfA` on `α` and `banachEvenB`/`banachOddB`/`banachInfB` on `β`). From a computable partial left-inverse on the odd-originated set, we build the computable bijection `effectiveCantorBernsteinFun` and equivalence `effectiveCantorBernsteinEquiv` without `Classical.choice` in the map definition, and package the full orbit classification in `banachPartition_cantorBernstein_orbitClassify`.
2. **König's Infinity Lemma and the discrete Rado Selection Principle:** For any prefix-closed, finitely branching infinite tree `T : Set (List α)`, we establish level finiteness and prove `konigInfinityLemma_finitelyBranchingTree`, producing an infinite branch whose every prefix has infinitely many extensions in `T`. As a corollary, we deduce the discrete Rado Selection Principle on `ℕ` (`radoSelection_countable_finiteColor`) and on arbitrary countable index types (`radoSelection_countable_finset`).
3. **Explicit countable back-and-forth isomorphisms:**
- For countable dense linear orders without endpoints, an alternating Cantor zigzag of finite partial order isomorphisms yields `countableDenseLinearOrder_cantorZigzagIso`, producing an order isomorphism `e : α ≃o β` mapping any prescribed `a₀ : α` to `b₀ : β`.
- For countable atomless Boolean algebras (characterizing atomlessness via `¬ IsAtom`), a refining sequence of paired finite partitions of unity yields `countableAtomlessBooleanAlgebra_backForthIso`, mapping any proper nonzero `a₀ : A` to any proper nonzero `b₀ : B`.
4. **Concrete shift-map orbit characterizations and rational homogeneity:** Explicit shift-map Banach orbit characterizations on `ℕ` (`natShift_mem_banachOddA_iff`, `natShift_mem_banachOddB_iff`, `natShift_mem_banachEvenA_iff`) and a Cantor zigzag automorphism of `ℚ` sending `0 ↦ 1` (`rat_cantorZigzag_zero_to_one`).

**Main definitions**

- `PaperLib.Data.Countable.banachEvenA`, `PaperLib.Data.Countable.banachOddA`, `PaperLib.Data.Countable.banachInfA`, `PaperLib.Data.Countable.banachEvenB`, `PaperLib.Data.Countable.banachOddB`, `PaperLib.Data.Countable.banachInfB`: Banach orbit classes of two maps `f : α → β` and `g : β → α`.
- `PaperLib.Data.Countable.effectiveCantorBernsteinFun`, `PaperLib.Data.Countable.effectiveCantorBernsteinEquiv`: computable Cantor-Schröder-Bernstein bijection and equivalence.
- `PaperLib.Data.Countable.IsPrefixClosedTree`, `PaperLib.Data.Countable.IsFinitelyBranchingTree`: prefix-closed and finitely branching trees of finite lists.
- `PaperLib.Data.Countable.IsFinitePartialOrderIso`: finite partial order isomorphisms.

**Main results**

- `PaperLib.Data.Countable.banachPartition`, `PaperLib.Data.Countable.effectiveCantorBernsteinFun_bijective`, `PaperLib.Data.Countable.banachPartition_cantorBernstein_orbitClassify`: Banach's partition theorem and effective Cantor-Schröder-Bernstein classification.
- `PaperLib.Data.Countable.IsFinitelyBranchingTree.level_finite`, `PaperLib.Data.Countable.konigInfinityLemma_finitelyBranchingTree`: level finiteness and König's Infinity Lemma.
- `PaperLib.Data.Countable.radoSelection_countable_finiteColor`, `PaperLib.Data.Countable.radoSelection_countable_finset`: discrete countable Rado Selection Principle.
- `PaperLib.Data.Countable.denseOrder_extend_left`, `PaperLib.Data.Countable.denseOrder_extend_right`, `PaperLib.Data.Countable.countableDenseLinearOrder_cantorZigzagIso`, `PaperLib.Data.Countable.countableDenseLinearOrder_nonempty_orderIso`: Cantor's back-and-forth theorem for countable dense linear orders without endpoints.
- `PaperLib.Data.Countable.isAtomless_iff_not_isAtom`, `PaperLib.Data.Countable.countableAtomlessBooleanAlgebra_backForthIso`, `PaperLib.Data.Countable.countableAtomlessBooleanAlgebra_nonempty_orderIso`: back-and-forth isomorphism for countable atomless Boolean algebras.
- `PaperLib.Data.Countable.natShift_mem_banachOddA_iff`, `PaperLib.Data.Countable.natShift_mem_banachOddB_iff`, `PaperLib.Data.Countable.natShift_mem_banachEvenA_iff`, `PaperLib.Data.Countable.rat_cantorZigzag_zero_to_one`: concrete shift-map orbit characterizations and Cantor zigzag automorphism of `ℚ`.

**Sources**: [Banach 1924](https://doi.org/10.4064/fm-6-1-236-239), *Un théorème sur les transformations biunivoques*; [Rado 1949](https://doi.org/10.4153/cjm-1949-031-1), *Axiomatic Treatment of Rank in Infinite Sets*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Hodges 1997, *A Shorter Model Theory*; Enderton 1977, *Elements of Set Theory*


### Countable Cofinal Exhaustions, Uniform Diagonal Extraction, and Rosenberg--Strong Pairing

`PaperLib.Data.Countable.CofinalRosenbergPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Countable/CofinalRosenbergPairing.lean) · 69 public theorems · 12 definitions · 1,150 lines

This module develops four interrelated combinatorial and analytic foundations for countable spaces:

1. **Monotone finite-`Finset` cofinal exhaustions (`FinsetExhaustion`)**: An explicit monotone sequence of finite subsets `F 0 ⊆ F 1 ⊆ ⋯` of a type `α` covering `α` (`∀ a, ∃ n, a ∈ F n`), equipped with `FunLike`, `OrderHomClass`, `@[ext]`, `@[simp]`/`_def` evaluation API, bidirectional equivalences/conversions `toSetExhaustion` and `ofSetExhaustion` with `Set.FiniteExhaustion (Set.univ : Set α)`, canonical construction `canonicalFinsetExhaustion α [Countable α]`, binary product `FinsetExhaustion.prod`, and finite dependent product `FinsetExhaustion.pi`.
2. **Uniform Tychonoff--Cantor diagonal subsequence extraction**: `countableCofinalExhaustion_diag` proves that for any `[Countable α]`, cofinal exhaustion `E : FinsetExhaustion α`, and predicate `P : α → (ℕ → ℕ) → Prop` that is hereditary under strictly monotone reparametrization, invariant under finite prefix shifts, and sequentially extractable per `a : α`, there exists a single strictly monotone subsequence `φ : ℕ → ℕ` satisfying `∀ a : α, P a φ`. Corollaries cover countable families of predicates (`countable_pred_diagonal_eventuallyConst`), finite-valued sequences (`countable_finite_diagonal_eventuallyConst`), pointwise bounded real sequences (`countable_bounded_real_diagonal_tendsto`), and Tychonoff sequentially compact products (`countable_seqCompact_product_diagonal`).
3. **Rosenberg--Strong max-shell square pairing**: Defines `rosenbergPair (x y : ℕ) : ℕ := if x ≤ y then y * y + x else x * x + x + (x - y)`, proves the unified identity `rosenbergPair x y = (max x y) ^ 2 + max x y + x - y`, constructs its explicit inverse `rosenbergUnpair` and equivalence `rosenbergEquiv : ℕ × ℕ ≃ ℕ`, establishes `Nat.sqrt (rosenbergPair x y) = max x y`, the shell threshold `rosenbergPair x y < (n + 1) ^ 2 ↔ max x y ≤ n`, the box bijection `image_rosenbergPair_squareBox` from `[0..n] × [0..n]` onto `[0..(n+1)^2 - 1]`, max-shell monotonicity, `max(x, y)`-displacement optimality (any injection from `Fin ((n + 1) ^ 2 + 1)` into `ℕ × ℕ` must exit the box `max x y ≤ n`), and unit Chebyshev steps within shells.
4. **Countable-box decomposition and monotone finite-exhaustion convergence**: Defines the incremental shell `boxShell E₁ E₂ n := (E₁ (n + 1) ×ˢ E₂ (n + 1)) \ (E₁ n ×ˢ E₂ n)`, establishes pairwise disjointness and full box decomposition, and proves finite-exhaustion summation limits (`tendsto_finsetSum_of_summable`, `summable_iff_bddAbove_finsetSum_of_nonneg`, `tendsto_prod_boxSum_of_summable`, `summable_prod_iff_bddAbove_boxSum_of_nonneg`, `tsum_prod_eq_iSup_boxSum_ennreal`).

**Main definitions**

- `PaperLib.Data.Countable.FinsetExhaustion`: monotone cofinal `Finset` exhaustion of `α`.
- `PaperLib.Data.Countable.rosenbergPair`: Rosenberg--Strong max-shell square pairing `ℕ × ℕ → ℕ`.
- `PaperLib.Data.Countable.rosenbergUnpair`: explicit inverse decoding `ℕ → ℕ × ℕ`.
- `PaperLib.Data.Countable.rosenbergEquiv`: Rosenberg--Strong square pairing `ℕ × ℕ ≃ ℕ`.
- `PaperLib.Data.Countable.boxShell`: disjoint incremental product-box shells.
- `PaperLib.Data.Countable.natRangeExhaustion`: standard initial-segment exhaustion of `ℕ`.

**Main results**

- `PaperLib.Data.Countable.countableCofinalExhaustion_diag`: uniform diagonal extraction.
- `PaperLib.Data.Countable.countable_seqCompact_product_diagonal`: Tychonoff sequential compactness along a `FinsetExhaustion`.
- `PaperLib.Data.Countable.rosenbergPair_lt_sq_iff`: shell threshold characterization.
- `PaperLib.Data.Countable.image_rosenbergPair_squareBox`: square-box bijection.
- `PaperLib.Data.Countable.exists_max_gt_of_injective_fin_sq_succ`: pigeonhole lower bound for `max(x, y)`-displacement optimality.
- `PaperLib.Data.Countable.tendsto_prod_boxSum_of_summable`: convergence along product exhaustions for summable families.
- `PaperLib.Data.Countable.tsum_prod_eq_iSup_boxSum_ennreal`: extended-nonnegative supremum identity for product box sums.

**Sources**: Enderton 1977, *Elements of Set Theory*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Rudin 1987, *Real and Complex Analysis*


### Countable Closures, Lawvere–Cantor Diagonalization, and the Countable Rado Graph

`PaperLib.Data.Countable.CountableCantorRado` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Countable/CountableCantorRado.lean) · 90 public theorems · 20 definitions · 1,361 lines

This module develops three foundational pillars of countable combinatorics and set theory under standard Lean axioms:

1. **Explicit Gödel prime-power coding and countable closures**:
- `primeSeqEncode` maps any finite list `[a₀, ..., a_{m-1}]` of natural numbers to the prime-power product `∏_{i < m} p_i ^ (a_i + 1)` and is proved injective via unique prime factorization (`Nat.factorization`) and strict monotonicity of `Nat.nth Nat.Prime`.
- `countableFiniteSeq_injectivePrimeCoding` constructs an explicit prime-power injection `List α → ℕ` for any countable type `α`, yielding `Countable (List α)`, `Countable (Finset α)`, closure under countable unions, and countability of well-founded finitary inductive closures `FinitaryClosure B ops = ⋃ n, finitaryStage B ops n`.
- Schroeder–Cantor–Bernstein yields an explicit bijection `α ≃ ℕ` for every countable infinite type `α`.
2. **Lawvere's fixed-point theorem and Cantor diagonal uncountability**:
- `lawvere_fixedPoint` proves the universe-polymorphic diagonal fixed-point principle: any surjection `φ : A → (A → B)` forces every endomap `g : B → B` to have a fixed point.
- Specializing to `Bool.not` yields `cantor_not_surjective_bool`, the explicit diagonal witness `cantorDiagSeq`, `cantorDiagonal_uncountableBinaryStream : ¬ Countable (ℕ → Bool)`, and uncountability of infinite branches in the full binary Cantor tree `List Bool`.
3. **Countable Ackermann–Rado universal homogeneous graph**:
- Extending the canonical upstream `SimpleGraph.HasExtensionProperty` and `TauCeti.radoGraph`, we formalize finite partial graph isomorphisms (`PartialGraphIso`), one-step left and right extensions, ultrahomogeneity (`countableRadoGraph_extend_partialIso`), back-and-forth uniqueness up to graph isomorphism (`countableRadoGraph_extensionUniqueIso` and `countableRadoGraph_iso_radoGraph`), and universality (`countableRadoGraph_universal_embedding`) for all countable simple graphs.

**Main definitions**

- `PaperLib.Data.Countable.primeSeqEncode`: Gödel prime-power coding of finite `ℕ`-lists.
- `PaperLib.Data.Countable.FinitaryClosureMem`, `PaperLib.Data.Countable.FinitaryClosure`, `PaperLib.Data.Countable.finitaryStage`: finitary inductive closures and stagewise union.
- `PaperLib.Data.Countable.cantorDiagSeq`, `PaperLib.Data.Countable.IsCantorTreeBranch`, `PaperLib.Data.Countable.cantorTreeBranchEquivStream`: Cantor diagonal stream and binary-tree branch equivalence.
- `PaperLib.Data.Countable.PartialGraphIso`: finite partial graph isomorphisms with extension order and reversal.

**Main results**

- `PaperLib.Data.Countable.primeSeqEncode_injective`, `PaperLib.Data.Countable.countableFiniteSeq_injectivePrimeCoding`, `PaperLib.Data.Countable.countable_finitaryClosure`, `PaperLib.Data.Countable.schroederBernstein_nonempty_equiv`: prime-power injectivity, countability of lists, finsets, and finitary closures, and countable-infinite bijection with `ℕ`.
- `PaperLib.Data.Countable.lawvere_fixedPoint`, `PaperLib.Data.Countable.cantorDiagonal_uncountableBinaryStream`, `PaperLib.Data.Countable.cantorTree_uncountableBranches`: Lawvere's fixed-point theorem and uncountability of binary streams and infinite Cantor tree branches.
- `PaperLib.Data.Countable.countableRadoGraph_extend_partialIso`, `PaperLib.Data.Countable.countableRadoGraph_extensionUniqueIso`, `PaperLib.Data.Countable.countableRadoGraph_iso_radoGraph`, `PaperLib.Data.Countable.countableRadoGraph_universal_embedding`: ultrahomogeneity, back-and-forth uniqueness, and universality of the countable Ackermann–Rado graph.

**Sources**: [Lawvere 1969](https://doi.org/10.1007/bfb0080769), *Diagonal arguments and cartesian closed categories*; [Rado 1964](https://doi.org/10.4064/aa-9-4-331-340), *Universal graphs and universal functions*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; Enderton 1977, *Elements of Set Theory*


### Countable Bijections: Calkin–Wilf, Stern–Brocot, Szudzik Pairing, and Fueter–Pólya Uniqueness

`PaperLib.Data.Countable.FueterPolyaPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Countable/FueterPolyaPairing.lean) · 45 public theorems · 7 definitions · 1,309 lines

This module develops three interconnected parts of constructive countable bijection theory on canonical `Nat`, `Rat`, `Real`, `Fin`, and `Equiv` carriers, proved under standard Lean axioms:

1. **Calkin–Wilf and Stern–Brocot enumerations of $\mathbb{Q}_{>0}$ and Moshe Newman's loopless recurrence**: defines Moshe Newman's map `newmanNext q = (2 * ⌊q⌋ + 1 - q)⁻¹`, establishing positivity on `ℚ_{>0}`, `calkinWilf_newmanRecurrence`, loop-free iteration `newmanNext^[n] 1 = PaperLib.Rat.calkinWilfSeqEquiv n`, distinctness `PaperLib.Rat.calkinWilfSeqEquiv ≠ PaperLib.Rat.sternBrocotSeqEquiv`, and the bundled characterization `calkinWilf_sternBrocot_posRatBijection` directly on `PaperLib.Rat.calkinWilfSeqEquiv`, `PaperLib.Rat.sternBrocotSeqEquiv`, `PaperLib.Nat.revBits`, and `PaperLib.Rat.sternBrocotLevel`.
2. **Szudzik's max-shell pairing and Cantor's diagonal polynomial**: proves directly on `Nat.pair`, `Nat.unpair`, `Nat.cantorPair`, and `Nat.cantorUnpair` the piecewise and diagonal identities (`szudzikPair_lt`, `szudzikPair_ge`, `szudzikPair_diag`), max-shell intervals `m ^ 2 ≤ Nat.pair x y < (m + 1) ^ 2`, integer square-root recovery, square-prefix equivalences (`szudzikPair_lt_sq_iff`, `szudzikUnpair_lt_iff`), finite square restrictions `szudzikSquareEquiv : Fin n × Fin n ≃ Fin (n ^ 2)`, shell bijections `szudzikShellEquiv`, max-shell order characterization and rigidity `eq_szudzikPair_of_bijective_of_shell_lt`, and initial-triangle restrictions `cantorTriangleEquiv` for `Nat.cantorPair`.
3. **Fueter–Pólya degree-2 uniqueness (real coefficients, asymptotic triangle density 1)**: proves `fueterPolya_quadraticPairing_uniqueness` without sign hypotheses on `a b c d e f : ℝ`, showing that any bijection `g : ℕ × ℕ ≃ ℕ` represented by a real quadratic polynomial with asymptotic initial-triangle density `1` is `Nat.cantorEquiv` or `(Equiv.prodComm ℕ ℕ).trans Nat.cantorEquiv`, with sharpness counterexamples.

**Main definitions**

- `PaperLib.Data.Countable.newmanNext`: Moshe Newman's loopless rational successor map.
- `PaperLib.Data.Countable.szudzikSquareEquiv`: finite square restriction `Fin n × Fin n ≃ Fin (n ^ 2)`.
- `PaperLib.Data.Countable.szudzikShellEquiv`: max-shell bijection onto `[m ^ 2, (m + 1) ^ 2)`.
- `PaperLib.Data.Countable.cantorTriangleEquiv`: initial-triangle equivalence for `Nat.cantorPair`.
- `PaperLib.Data.Countable.IsQuadraticRealPolyOnNat`: real quadratic polynomial representation on `ℕ²`.
- `PaperLib.Data.Countable.triangleFinset`, `PaperLib.Data.Countable.IsTriangleDenseOne`: initial lattice triangles and asymptotic triangle density `1`.

**Main results**

- `PaperLib.Data.Countable.calkinWilf_newmanRecurrence`, `PaperLib.Data.Countable.newmanNext_iterate_eq_calkinWilf`, `PaperLib.Data.Countable.calkinWilfSeqEquiv_ne_sternBrocotSeqEquiv`, `PaperLib.Data.Countable.calkinWilf_sternBrocot_posRatBijection`: Newman recurrence, loop-free iteration, and Calkin–Wilf / Stern–Brocot bridge.
- `PaperLib.Data.Countable.szudzikPair_shell_iff`, `PaperLib.Data.Countable.szudzikPair_lt_szudzikPair_iff`, `PaperLib.Data.Countable.eq_szudzikPair_of_bijective_of_shell_lt`: shell characterization and order-theoretic rigidity of Szudzik's pairing.
- `PaperLib.Data.Countable.isTriangleDenseOne_iff_sup_ratio`, `PaperLib.Data.Countable.fueterPolya_quadraticPairing_uniqueness`: supremum-ratio equivalence and Fueter–Pólya degree-2 uniqueness with arbitrary real coefficients.
- `PaperLib.Data.Countable.szudzikEquiv_not_isQuadraticRealPolyOnNat`, `PaperLib.Data.Countable.szudzikEquiv_not_isTriangleDenseOne`, `PaperLib.Data.Countable.cantorPair_add_one_quadratic_inj_dense_not_surj`: sharpness counterexample theorems.

**Sources**: [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; [Knuth, Rupert, Smith & Stong 2003](https://doi.org/10.2307/3647762), *Recounting the Rationals, Continued: 10906*; [Bates, Bunder & Tognetti 2010](https://doi.org/10.1016/j.ejc.2010.04.002), *Linking the Calkin–Wilf and Stern–Brocot trees*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*


