# Compare

Area `PaperLib.Order.Compare` of DeepMind's PaperLib: 3 modules, 362 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompareMonoidTransducer` | 115 | Three-Way Comparison Monoid, Certified Transducer, Shortlex `ω`, and Colex Binomial Encoding |
| `LexicographicComparatorAlgebra` | 128 | Three-Way Ordering Lexicographic Monoid and Comparator Algebra |
| `ShortlexMultisetColex` | 119 | Comparison Algebras, Shortlex Well-Ordering, Dershowitz–Manna CNF, and Colex Duality |

### Three-Way Comparison Monoid, Certified Transducer, Shortlex `ω`, and Colex Binomial Encoding

`PaperLib.Order.Compare.CompareMonoidTransducer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Compare/CompareMonoidTransducer.lean) · 115 public theorems · 27 definitions · 1,447 lines

This module develops the algebraic theory of three-way `Ordering` composition and certified `LinearOrder` transduction, together with canonical realizations on shortlex lists and fixed-size colexicographic finite sets.

**Main definitions**

- `lexMul`, `orderingLexMonoid`, `lexFold`: lexicographic monoid with involution on `Ordering` and its finite-list fold.
- `IsPseudoCompare`, `IsLinearCompare`, `lexCombine`, `lexSeqCombine`, `pullbackCompare`, `reverseCompare`, `prodCompare`, `listLexCompare`, `linearOrderOfLinearCompare`: three-way comparator combinators and certified computable `LinearOrder` transduction.
- `shortlexCompare`, `shortlexLinearOrder`, `wordsOfLength`, `shortlexBelow`, `shortlexRank`, `shortlexOrderIsoNat`: shortlex comparison, ranking, and order isomorphism onto `ℕ`.
- `colexCompareFinset`, `colexFinsetLinearOrder`, `colexKSubsetLinearOrder`, `combNumSys`, `combNumSysOrderIso`, `colexKSubsetOrderIsoNat`, `combNumSysInitSeg`: colexicographic `k`-subset combinatorial number system and initial segments.

**Main results**

- `lexCompareMonoid_assoc_id`, `lexFold_eq_lt_iff`: monoid-with-involution laws and first non-equal entry characterization.
- `shortlexCompare_isWellOrder`, `shortlexRank_bijective`: shortlex well-ordering and order type `ω` over finite nonempty linear orders.
- `combNumSys_strictMono`, `combNumSys_bijective`, `isInitSeg_iff_combNumSys_lt`, `colexCompare_finset_kruskalKatonaOrder`: combinatorial number-system bijection with `ℕ` and Kruskal–Katona initial segment characterization.

**Literature-linked results**

- *theorem, close match* — Defines the three-way lexicographic monoid, pseudo- and linear comparators with LinearOrder transduction, shortlex ranking over finite alphabets, and the combinatorial number system bijection for k-subsets of N. (13 declarations; Kruskal 1963; Bollobás 1986; Knuth 1997)
- *theorem, close match* — Proves strict monotonicity and bijectivity of shortlex word ranking onto N and of the combinatorial number system onto N for k >= 1, characterizing Kruskal-Katona colexicographic initial segments. (9 declarations; Kruskal 1963; Katona 2009; Bollobás 1986; Stanley 2012)

**Sources**: [Kruskal 1963](https://doi.org/10.1525/9780520319875-014), *12. The Number of Simplices in a Complex*; [Katona 2009](https://doi.org/10.1007/978-0-8176-4842-8_27), *A Theorem of Finite Sets*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors and Combinatorial Probability*; Knuth 1997, *The Art of Computer Programming, Volume 3: Sorting and Searching*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Three-Way Ordering Lexicographic Monoid and Comparator Algebra

`PaperLib.Order.Compare.LexicographicComparatorAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Compare/LexicographicComparatorAlgebra.lean) · 128 public theorems · 28 definitions · 1,378 lines

This module develops the algebraic theory of three-way comparisons (`Ordering`) under the non-commutative lexicographic tie-breaker `Ordering.then`, together with the contravariant category of total-preorder comparators `Comparator α`, lexicographic and shortlex sequence products, two-way merge and merge-sort invariants, and binary-search partition invariants. All results are proved under standard Lean axioms.

**Main Definitions**

- `PaperLib.Order.Compare.ComparatorAlgebra.orderingLexMonoid`: the non-commutative left-zero-adjoined monoid on `Ordering` with multiplication `Ordering.then` and identity `Ordering.eq`.
- `PaperLib.Order.Compare.ComparatorAlgebra.orderingSwapAut`: the involutive monoid automorphism `Ordering ≃* Ordering` induced by `Ordering.swap`.
- `PaperLib.Order.Compare.ComparatorAlgebra.orderingThenFold`: iterated lexicographic fold on `List Ordering`.
- `PaperLib.Order.Compare.ComparatorAlgebra.Comparator`: total-preorder three-way comparators with contravariant pullback (`contraMap`), lexicographic refinement (`lex`), reversal (`rev`), strict-weak order bijection (`ofStrictWeak`), and `LinearOrder` correspondence (`toLinearOrder`, `ofLinearOrder`).
- `PaperLib.Order.Compare.ComparatorAlgebra.Comparator.prod`, `piFin`, `listLex`, `shortlex`: lexicographic and shortlex products over pairs, finite tuples, and variable-length lists.
- `PaperLib.Order.Compare.ComparatorAlgebra.Comparator.merge`, `mergeSort`, `binSearch`: comparator-parametric sorting and lower-bound binary search with partition invariants.

**Main Results**

- `orderingThen_eq_left`, `orderingThen_lt_left`, `orderingThen_gt_left`, `orderingSwap_then`, and `orderingSwap_not_antiHom`: left-identity, left-zero absorption, covariant monoid automorphism of `Ordering.swap`, and failure of anti-homomorphism.
- `orderingThenFold_eq_lt_iff` and `orderingThenFold_eq_gt_iff`: first non-`.eq` index characterizations for iterated three-way folds.
- `Comparator.shortlex_wellFounded`: shortlex comparison preserves well-foundedness for every comparator (without requiring antisymmetry).
- `Comparator.merge_isSorted`, `Comparator.merge_perm`, `Comparator.mergeSort_isSorted`, `Comparator.binSearch_partition`, and `Comparator.binSearch_eq_iff`: sorting and binary-search correctness invariants.

**Literature-linked results**

- *theorem, close match* — Defines the non-commutative Ordering lexicographic monoid, total-preorder Comparator algebra with contravariant pullback and strict-weak-order correspondence, product/list/shortlex comparators, two-way merge sort, and lower-bound binary search. (16 declarations; Knuth 1997; Stepanov & McJones 2009)
- *theorem, close match* — Proves monoid and swap-automorphism laws for three-way comparison, negative transitivity and strict-weak-order bijection, permutation and sortedness invariants of comparator merge sort, and exact partition characterization of lower-bound binary search. (12 declarations; Knuth 1997; Stepanov & McJones 2009)

**Sources**: Knuth 1997, *The Art of Computer Programming, Volume 3: Sorting and Searching*; Knuth 1997, *The art of computer programming. Vol. 1: Fundamental algorithms*; [Stepanov & McJones 2009](https://openalex.org/W217095982), *Elements of Programming*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Comparison Algebras, Shortlex Well-Ordering, Dershowitz–Manna CNF, and Colex Duality

`PaperLib.Order.Compare.ShortlexMultisetColex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Compare/ShortlexMultisetColex.lean) · 119 public theorems · 18 definitions · 1,492 lines

Universe-polymorphic library for `Ordering`-valued comparison algebras, shortlex termination and ordinal order types, the Dershowitz–Manna multiset order and its Cantor normal form isomorphism, and finite-set colexicographic/lexicographic dualities, proved under standard Lean axioms.

**Main definitions**

- `lexPairCmp`, `reverseCmp`, `lexListCmp`, `shortlexCmp`, `colexListCmp`, `revlexListCmp`: three-way `Ordering` comparison combinators on products and lists.
- `finsetColexCmp`, `finsetVecLexCmp`, `multisetDMCmp`: finite-set and multiset comparators.
- `linearOrderOfCmp`: canonical `LinearOrder` induced by a transitive, equality-lawful comparator.
- `DMOrder`, `cnfOrdinal`, `dmRelIsoIio`, `dmOrderIsoIio`: Dershowitz–Manna multiset order wrapper and Cantor normal form ordinal isomorphisms.
- `indicatorVec`, `dualIndicatorVec`: characteristic indicator vectors on `α` and `αᵒᵈ`.

**Main results**

- `shortlexCompare_wellFounded_monoidMono`, `shortlex_append_left`, `shortlex_append_right`, `shortlexCmp_ordinalType_eq_omega0`: shortlex agreement, two-sided monoid compatibility, well-foundedness, and ordinal order type `ω`.
- `dershowitzManna_multisetCompare_wfStrict`, `ordinalType_isDershowitzMannaLT`, `ordinalType_dmOrder`: Dershowitz–Manna characterizations and ordinal order type `ω ^ typeLT X`.
- `colexVsLex_finiteSet_comparisonDuality`, `finsetColexCmp_nat_eq_lt_iff_geomSum_lt`: finite-set colexicographic/lexicographic dualities and radix-`n` geometric-sum evaluation.

**Literature-linked results**

- *theorem, close match* — Defines three-way lexicographic, shortlex, colexicographic, reverse-lexicographic, finite-set colex, and Dershowitz-Manna multiset comparators, together with the Cantor normal form ordinal map on multisets. (13 declarations; Dershowitz & Manna 1979; Baader & Nipkow 1998; Bollobás 1986)
- *theorem, close match* — Proves well-foundedness and monoid monotonicity of shortlex with order type omega over finite nonempty alphabets, Dershowitz-Manna multiset well-foundedness and order isomorphism onto ordinals below omega^(typeLT alpha) via Cantor normal form, and finite-set colexicographic/lexicographic dualities. (13 declarations; Dershowitz & Manna 1979; Baader & Nipkow 1998; Jech 2003; Bollobás 1986)

**Sources**: [Dershowitz & Manna 1979](https://doi.org/10.1145/359138.359142), *Proving termination with multiset orderings*; [Baader & Nipkow 1998](https://doi.org/10.1017/cbo9781139172752), *Term Rewriting and All That*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors and Combinatorial Probability*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


