# Well Founded

Area `PaperLib.Order.WellFounded` of DeepMind's PaperLib: 5 modules, 217 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ListDomination` | 18 | Buchholz–Nipkow List Domination Ordering |
| `NashWilliamsHigmanBadSeq/DicksonHigmanSubword` | 45 | Minimal Bad Sequences, Dickson's Lemma, and Higman's Subword Lemma |
| `NashWilliamsMinimalBadWQO/MinimalBadSequenceHigmanGordanRadoCounterex` | 57 | Well-Quasi-Orders, Nash–Williams Minimal Bad Sequences, Higman, Dickson–Gordan, and Rado |
| `NewmanHuetKruskalTree/NewmanDiamondHuetNoetherianKruskalFiniteTree` | 54 | Newman's Diamond Lemma, Geser–Doornbos Termination, Fibred Induction, and Kruskal's Tree |
| `WellQuasiOrderHigman/HigmanDicksonWQO` | 43 | Well-Quasi-Orders, Five-Way Characterization, Dickson's Lemma, and Higman's Lemma |

### Buchholz–Nipkow List Domination Ordering

`PaperLib.Order.WellFounded.ListDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellFounded/ListDomination.lean) · 18 public theorems · 1 definitions · 252 lines

This module defines the elementwise list domination relation `List.DomLT` (also characterized via finite-index domination maps `Fin u.length → Fin v.length`) on `List α` for an arbitrary binary relation `r : α → α → Prop`, and formalizes Wilfried Buchholz's inductive proof (as presented by Tobias Nipkow, 1998) that `List.DomLT r` is well-founded whenever `r` is well-founded, under standard Lean axioms.

**Main definitions**

- `List.DomLT`: the elementwise list domination relation on `List α`.

**Main results**

- `List.domLT_def`, `List.domLT_iff_exists_fun`: elementwise and finite-index-map characterizations of `List.DomLT`.
- `List.domLT_nil_right`, `List.domLT_nil_left_iff`, `List.domLT_cons_left_iff`, `List.domLT_singleton_right_iff`, `List.DomLT.perm_left`, `List.DomLT.perm_right`, `List.domLT_perm_congr`, `List.DomLT.mono`, `List.DomLT.map`, `List.DomLT.split_cons`, `List.DomLT.append_left`: structural, permutation, functoriality, and splitting API.
- `List.acc_domLT_nil`, `List.Acc.domLT_perm`, `List.acc_domLT_cons_of_forall`, `List.acc_domLT_cons`, `List.wellFounded_domLT`, `List.instWellFoundedDomLT`: Buchholz's inductive proof of accessibility and well-foundedness of `List.DomLT r`.

**Literature-linked results**

- *theorem, exact match* — Formalizes the Buchholz–Nipkow inductive accessibility proof that List.DomLT r is well-founded whenever the base relation r is well-founded. (6 declarations; Nipkow 1998)

**Sources**: [Nipkow 1998](https://openalex.org/W7096284574), *An Inductive Proof of the Wellfoundedness of the Multiset Order*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Minimal Bad Sequences, Dickson's Lemma, and Higman's Subword Lemma

`PaperLib.Order.WellFounded.NashWilliamsHigmanBadSeq.DicksonHigmanSubword` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellFounded/NashWilliamsHigmanBadSeq/DicksonHigmanSubword.lean) · 45 public theorems · 0 definitions · 701 lines

This module develops the classical theory of well-quasi-orders (WQO) under standard Lean axioms, building on `Mathlib.Order.WellQuasiOrder` and `PaperLib.Order.WellQuasiOrder.Higman` across four self-contained parts:

1. **Ramsey extraction and fivefold WQO characterization**: infinite Ramsey chain extraction for arbitrary binary relations (`PaperLib.Order.WellFounded.ramsey_subseq_of_wqo`) and monotone subsequence extraction (`PaperLib.Order.WellFounded.monotoneSubseq_of_wqo`), together with the fivefold equivalence `PaperLib.Order.WellFounded.wqo_fivefoldEquivalence_antichainWf_ramsey` on any preorder between absence of bad sequences, well-foundedness of `<` with finite antichains, finite bases of upper sets, well-foundedness of `UpperSet` under reverse inclusion (and ascending-chain stabilization), and existence of monotone subsequences.
2. **Dickson's finite-product lemma**: relation and preorder binary product preservation, finite dependent products, finite tuples, finitely supported natural-valued functions, and finite multisets over a finite domain.
3. **Nash-Williams minimal bad sequences and Higman's subword lemma**: Nash-Williams minimal bad sequence principles along arbitrary well-founded relations and `ℕ`-valued ranks, structural API for `List.SublistForall₂`, and Higman's subword lemma for arbitrary `WellQuasiOrdered` relations, preorders, finite-alphabet `List.Sublist`, and `Order.DominatedSubword`.
4. **Sharpness and separation counterexamples**: explicit counterexamples establishing tightness of well-foundedness, finite-antichain, and finite-domain/finite-alphabet hypotheses on `ℕᵒᵈ`, `Multiset ℕ`, `ℕ → ℕ`, and `(List ℕ, <+)`.

**Main results**

- `PaperLib.Order.WellFounded.ramsey_subseq_of_wqo`, `PaperLib.Order.WellFounded.monotoneSubseq_of_wqo`: infinite Ramsey and monotone subsequence extraction from well-quasi-ordered relations and preorders.
- `PaperLib.Order.WellFounded.wqo_fivefoldEquivalence_antichainWf_ramsey`, `PaperLib.Order.WellFounded.wqo_iff_wf_and_finiteAntichain`, `PaperLib.Order.WellFounded.wqo_iff_forall_upperSet_eq_biUnion_Ici`, `PaperLib.Order.WellFounded.wqo_iff_wf_upperSet_lt`, `PaperLib.Order.WellFounded.wqo_iff_acc_upperSet`, `PaperLib.Order.WellFounded.wqo_iff_forall_monotoneSubseq`: fivefold characterization of WQO preorders and its pairwise equivalences.
- `PaperLib.Order.WellFounded.dicksonRelationProd_wqo_preserved`, `PaperLib.Order.WellFounded.dicksonBinaryProd_wqo_preserved`, `PaperLib.Order.WellFounded.dicksonProduct_wqo_preserved`, `PaperLib.Order.WellFounded.dicksonFinFun_wqo_preserved`, `PaperLib.Order.WellFounded.nat_wellQuasiOrderedLE`, `PaperLib.Order.WellFounded.dicksonFinPowNat_wqo`, `PaperLib.Order.WellFounded.dicksonFinsuppNat_wqo`, `PaperLib.Order.WellFounded.dicksonMultiset_wqo_of_finite`: Dickson's lemma for finite products, finitely supported functions, and finite multisets.
- `PaperLib.Order.WellFounded.nashWilliams_minimalBadSeq_of_wf`, `PaperLib.Order.WellFounded.nashWilliams_minimalBadSeq_rank`: Nash-Williams minimal bad sequence theorems.
- `PaperLib.Order.WellFounded.sublistForall₂_nil_right_iff`, `PaperLib.Order.WellFounded.sublistForall₂_length_le`, `PaperLib.Order.WellFounded.sublistForall₂_mono`, `PaperLib.Order.WellFounded.sublistForall₂_iff_dominatedSubword`, `PaperLib.Order.WellFounded.sublistForall₂_eq_iff_sublist`, `PaperLib.Order.WellFounded.higmanSubwordLemma_nashWilliams_wqo`, `PaperLib.Order.WellFounded.higmanSubwordLemma_preorder_wqo`, `PaperLib.Order.WellFounded.higmanSublist_finiteAlphabet_wqo`, `PaperLib.Order.WellFounded.higmanDominatedSubword_wqo`: structural properties of `List.SublistForall₂` and Higman's subword lemma.
- `PaperLib.Order.WellFounded.orderDualNat_finiteAntichain_not_wqo`, `PaperLib.Order.WellFounded.multisetNat_wf_infiniteAntichain_not_wqo`, `PaperLib.Order.WellFounded.natFunNat_not_wqo`, `PaperLib.Order.WellFounded.listNat_sublist_not_wqo`, `PaperLib.Order.WellFounded.orderDualNat_exists_isBadSeq`: sharpness counterexamples.

**Sources**: [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Well-Quasi-Orders, Nash–Williams Minimal Bad Sequences, Higman, Dickson–Gordan, and Rado

`PaperLib.Order.WellFounded.NashWilliamsMinimalBadWQO.MinimalBadSequenceHigmanGordanRadoCounterex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellFounded/NashWilliamsMinimalBadWQO/MinimalBadSequenceHigmanGordanRadoCounterex.lean) · 57 public theorems · 5 definitions · 1,055 lines

This module develops four classical pillars of well-quasi-order (WQO) theory in `PaperLib.Order.WellFounded` under standard Lean axioms, building on canonical carriers from `Mathlib` and `PaperLib` (`WellQuasiOrdered`, `WellQuasiOrderedLE`, `Order.IsGoodSeq`, `Order.IsBadSeq`, `Order.DominatedSubword`, `Order.RadoPoset`, `Order.radoIdeal`, `Order.SmythLE`, `MvPolynomial.IsMonomialIdeal`, `MvPolynomial.monomialUpperSet`, and `MvPolynomial.minimalMonomialFinset`):

1. **Five-way characterization of well-quasi-orders**: We define the finite upper-basis property `PaperLib.Order.WellFounded.HasFiniteUpperBasis` and the ascending chain condition on upward-closed sets `PaperLib.Order.WellFounded.HasUpperSetACC`, establish their basic API, transport laws, and witnesses on `ℕ` and `ℕᵒᵈ`, and prove the full five-way equivalence `PaperLib.Order.WellFounded.wqoCharacterization_goodSeq_finiteAntichainWF` for an arbitrary preorder `(Q, ≤)` via a five-step cycle using infinite Ramsey extraction (`WellQuasiOrdered.exists_strictMono_subseq`).
2. **Nash–Williams minimal bad sequences and Higman's lemma**: We define `PaperLib.Order.WellFounded.IsMinimalBadSeq` along an arbitrary comparison relation, prove its existence for every well-founded comparison relation (`exists_isMinimalBadSeq`) together with positive and negative witnesses, execute Nash–Williams's minimal-bad-sequence proof of Higman's lemma (`nashWilliams_higman_dominatedSubword`), and deduce `higmanLemma_subwordEmbed_preservesWQO` and the finite-alphabet sublist specialization `higmanLemma_finiteAlphabet_sublist`.
3. **Dickson's tuple lemma and Hilbert–Gordan monomial ideal finiteness**: We deduce Dickson's lemma on `Fin d → ℕ` and `σ →₀ ℕ` (`[Finite σ]`) from Higman's lemma, establish the Hilbert–Gordan finite minimal antichain basis and ascending chain condition for monomial ideals in `MvPolynomial σ R`, and package these with a concrete three-generator two-variable monomial ideal witness and a negative non-WQO witness on `ℕᵒᵈ` in `dicksonLemma_monomialIdeal_finiteGen`.
4. **Hoare powerset quasi-order and Rado's 1954 counterexample**: We define the Hoare downward-domination quasi-order `PaperLib.Order.WellFounded.HoareLE`, prove its preorder, lower-closure, and `LowerSet` equivalence API, prove the positive contrast that finite subsets `Finset Q` remain WQO under `HoareLE` via Higman's lemma, and formalize Rado's 1954 counterexample on `Order.RadoPoset` showing in `radoStructure_wqoWhosePowerset_isNotWQO` that `Order.RadoPoset` is WQO while `HoareLE`, `LowerSet Order.RadoPoset`, and `Order.SmythLE` all fail to be WQO (witnessed explicitly by the canonical ideal antichain `Order.radoIdeal`).

**Main definitions**

- `PaperLib.Order.WellFounded.HasFiniteUpperBasis`: finite upper-basis property for upward-closed subsets of a preorder.
- `PaperLib.Order.WellFounded.HasUpperSetACC`: ascending chain condition on `UpperSet Q`.
- `PaperLib.Order.WellFounded.IsMinimalBadSeq`: `lt`-minimal `r`-bad sequence.
- `PaperLib.Order.WellFounded.twoVarWitnessBasis`: explicit minimal monomial exponent basis `{(2, 0), (1, 1), (0, 3)} ⊆ (Fin 2 →₀ ℕ)` for `MvPolynomial.monomialWitnessIdeal`.
- `PaperLib.Order.WellFounded.HoareLE`: Hoare (downward-domination) powerset quasi-order on `Set α`.

**Main results**

- `PaperLib.Order.WellFounded.wqoCharacterization_goodSeq_finiteAntichainWF`, `PaperLib.Order.WellFounded.wellQuasiOrderedLE_iff_hasFiniteUpperBasis`, `PaperLib.Order.WellFounded.wellQuasiOrderedLE_iff_hasUpperSetACC`: five-way characterization of well-quasi-orders on preorders.
- `PaperLib.Order.WellFounded.exists_isMinimalBadSeq`, `PaperLib.Order.WellFounded.exists_isMinimalBadSeq_measure`, `PaperLib.Order.WellFounded.nashWilliams_higman_dominatedSubword`, `PaperLib.Order.WellFounded.higmanLemma_subwordEmbed_preservesWQO`, `PaperLib.Order.WellFounded.higmanLemma_finiteAlphabet_sublist`: Nash–Williams minimal bad sequence existence and Higman's subword lemma.
- `PaperLib.Order.WellFounded.dickson_fin_nat`, `PaperLib.Order.WellFounded.dickson_finsupp_nat`, `PaperLib.Order.WellFounded.hilbertGordan_monomialIdeal_minimalBasis`, `PaperLib.Order.WellFounded.monomialIdeal_acc`, `PaperLib.Order.WellFounded.dicksonLemma_monomialIdeal_finiteGen`: Dickson's tuple lemma and Hilbert–Gordan monomial ideal finiteness.
- `PaperLib.Order.WellFounded.instIsPreorderHoareLE`, `PaperLib.Order.WellFounded.wellQuasiOrdered_hoareLE_iff_wellQuasiOrderedLE_lowerSet`, `PaperLib.Order.WellFounded.wellQuasiOrdered_finset_hoareLE`, `PaperLib.Order.WellFounded.radoStructure_wqoWhosePowerset_isNotWQO`: Hoare powerset preorder, finite-subset WQO contrast, and Rado's 1954 counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves the five-way characterization of well-quasi-orders (good sequences, well-founded + finite antichains, monotone subsequences, finite upper bases, and upper-set ACC) and Higman's lemma for dominated subwords and finite-alphabet sublists. (5 declarations; Higman 1952)
- *theorem, exact match* — Proves existence of Nash-Williams minimal bad sequences and executes the minimal-bad-sequence proof of Higman's lemma. (3 declarations; Nash-Williams 1963)
- *theorem, exact match* — Proves Dickson's lemma for finite tuples and finitely supported functions into ℕ, and deduces Hilbert–Gordan finite minimal bases and ACC for monomial ideals. (4 declarations; Dickson 1913)
- *theorem, exact match* — Proves that finite subsets under Hoare domination remain WQO while Rado's poset is a WQO whose full powerset / lower-set ordering under Hoare domination fails to be WQO. (3 declarations; Rado 1954)

**Sources**: [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*; [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Dickson 1913](https://doi.org/10.2307/2370405), *Finiteness of the Odd Perfect and Primitive Abundant Numbers with n Distinct Prime Factors*; [Rado 1954](https://doi.org/10.1112/s0025579300000565), *Partial well‐ordering of sets of vectors*


### Newman's Diamond Lemma, Geser–Doornbos Termination, Fibred Induction, and Kruskal's Tree

`PaperLib.Order.WellFounded.NewmanHuetKruskalTree.NewmanDiamondHuetNoetherianKruskalFiniteTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellFounded/NewmanHuetKruskalTree/NewmanDiamondHuetNoetherianKruskalFiniteTree.lean) · 54 public theorems · 4 definitions · 1,059 lines

Theorem

**Main definitions**

- `PaperLib.Order.WellFounded.LexFibredRel`: fibred lexicographic relation induced by `π : γ → α`, a base relation `r₁` on `α`, and a fiber relation `r₂` on `γ`.
- `PaperLib.Order.WellFounded.UnorderedTreeEmbed`: unordered homeomorphic tree embedding relation on `Order.RoseTree α`.
- `PaperLib.Order.WellFounded.UnorderedRootTreeEmbed`: root-preserving unordered homeomorphic tree embedding relation on `Order.RoseTree α`.

**Main results**

- `PaperLib.Order.WellFounded.newmanLemma_wellFounded_localConfluence`: bundled Newman's Diamond Lemma (confluence, Church–Rosser property, unique normal forms, and conversion via normal forms).
- `PaperLib.Order.WellFounded.hindleyRosen_commuting_union`, `PaperLib.Order.WellFounded.hindleyRosen_stronglyCommuting_union`: Hindley–Rosen commutation lemmas for unions of confluent relations.
- `PaperLib.Order.WellFounded.geserDoornbos_union_terminating_of_quasiCommute`, `PaperLib.Order.WellFounded.geserDoornbos_union_terminating_of_postpone`, `PaperLib.Order.WellFounded.geserDoornbos_union_terminating_of_postpone_single`, `PaperLib.Order.WellFounded.geserDoornbos_ramsey_terminating_union`, `PaperLib.Order.WellFounded.geserDoornbos_ramsey_binary_union`: Geser–Doornbos termination of unions via quasi-commutation, postponement, and infinite Ramsey decomposition.
- `PaperLib.Order.WellFounded.acc_lexFibredRel`, `PaperLib.Order.WellFounded.wellFounded_lexFibredRel`, `PaperLib.Order.WellFounded.lexicalFibredProduct_wellFounded_induction`, `PaperLib.Order.WellFounded.wellFounded_sigmaLex`, `PaperLib.Order.WellFounded.wellFounded_sizeLex`: fibred lexicographic well-foundedness, induction, and dependent-sum / measure specializations.
- `PaperLib.Order.WellFounded.UnorderedTreeEmbed.of_treeEmbed`, `PaperLib.Order.WellFounded.nashWilliams_minimalBadSeq_children_wqo`, `PaperLib.Order.WellFounded.kruskalTreeTheorem_homeomorphicEmbed_wqo`, `PaperLib.Order.WellFounded.kruskalTreeTheorem_wellQuasiOrderedLE`, `PaperLib.Order.WellFounded.kruskalTreeTheorem_finite_eq`: unordered homeomorphic tree embedding comparison, Nash–Williams children WQO lemma, and Kruskal's Tree Theorem.

**Sources**: [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*; [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Well-Quasi-Orders, Five-Way Characterization, Dickson's Lemma, and Higman's Lemma

`PaperLib.Order.WellFounded.WellQuasiOrderHigman.HigmanDicksonWQO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/WellFounded/WellQuasiOrderHigman/HigmanDicksonWQO.lean) · 43 public theorems · 2 definitions · 643 lines

This module develops the theory of well-quasi-orders (WQOs), unifying the classical characterizations and closure theorems of Dickson, Higman, and Nash-Williams:

**Main definitions**

- `PaperLib.Order.WellFounded.IsWellQuasiOrder`: transparent abbreviation of Mathlib's `WellQuasiOrdered (· ≤ ·)`, with bridges to `WellQuasiOrderedLE` and `Order.IsGoodSeq`.
- `PaperLib.Order.WellFounded.SubwordEmbed`: scattered dominated subword embedding relation on `List α`, abbreviating `Order.DominatedSubword` and bridged to `List.SublistForall₂` and `List.Sublist`.

**Main results**

- `PaperLib.Order.WellFounded.isWQO_five_way_tfae` and pairwise equivalences (`isWQO_iff_everySeq_monotoneSubseq`, `isWQO_iff_wellFounded_noInfiniteAntichain`, `isWQO_iff_wellFoundedLT_noInfiniteAntichain`, `isWQO_iff_upperSet_finiteBasis`, `isWQO_iff_upperSet_eq_iUnion_Ici`, `isWQO_iff_upperSet_acc`, `isWQO_iff_upperSet_dcc`, `isWQO_iff_lowerSet_dcc`): five-way characterization of well-quasi-orders on preorders and dual descending-chain formulations.
- `PaperLib.Order.WellFounded.isWQO_union`, `PaperLib.Order.WellFounded.isWQO_finset_biUnion`, `PaperLib.Order.WellFounded.isWQO_sum`, `PaperLib.Order.WellFounded.isWQO_sigma`, `PaperLib.Order.WellFounded.isWQO_image_of_monotone`, `PaperLib.Order.WellFounded.isWQO_of_orderEmbedding`, `PaperLib.Order.WellFounded.isWQO_iff_of_orderIso`: closure under finite unions, disjoint sums, monotone surjections, order embeddings, and order isomorphisms.
- `PaperLib.Order.WellFounded.isWQO_prod`, `PaperLib.Order.WellFounded.dicksonLemma_prod_pi_isWQO`, `PaperLib.Order.WellFounded.dicksonLemma_fin_fun_isWQO`, `PaperLib.Order.WellFounded.dicksonLemma_pi_isWQO`, `PaperLib.Order.WellFounded.dicksonLemma_fin_pow_nat`, `PaperLib.Order.WellFounded.dicksonLemma_finsupp_nat`, `PaperLib.Order.WellFounded.dickson_monomialIdeal_fg`, `PaperLib.Order.WellFounded.dickson_monomialIdeal_fg_unique`: Dickson's lemma on finite products and exponent vectors, and finite minimal monomial bases for monomial ideals in `MvPolynomial (Fin k) R`.
- `PaperLib.Order.WellFounded.nashWilliams_minimalBadSeq`, `PaperLib.Order.WellFounded.higmanLemma_subwordEmbed_wqo`, `PaperLib.Order.WellFounded.higmanLemma_listSubword_isWQO`, `PaperLib.Order.WellFounded.higmanLemma_listSublist_isWQO`: Nash-Williams minimal bad sequence lemma and Higman's lemma for arbitrary well-quasi-ordered relations and finite alphabets.
- `PaperLib.Order.WellFounded.isWQO_nat`, `PaperLib.Order.WellFounded.isWQO_finTwo_nat`, `PaperLib.Order.WellFounded.isWQO_listSubword_nat`, `PaperLib.Order.WellFounded.not_isWQO_orderDual_nat`, `PaperLib.Order.WellFounded.not_isWQO_multiset_nat`, `PaperLib.Order.WellFounded.multiset_nat_wellFounded_not_isWQO`: concrete WQO instances and sharpness counterexamples separating well-foundedness from the WQO property.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Nash-Williams 1963](https://doi.org/10.1017/s0305004100003844), *On well-quasi-ordering finite trees*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*


