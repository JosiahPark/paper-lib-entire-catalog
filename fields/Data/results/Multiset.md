# Multiset

Area `PaperLib.Data.Multiset` of DeepMind's PaperLib: 5 modules, 317 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DershowitzManna` | 38 | Dershowitz–Manna Multiset Order API |
| `DershowitzMannaSymmetric/DershowitzMannaOrdinal` | 75 | Dershowitz–Manna Well-Foundedness, Order Type $\omega^\alpha$, and $\varepsilon_0$ |
| `GaleRyserKostkaSymPoly/GaleRyserKostka` | 85 | Parikh Abelianization, Gale--Ryser Partition Realization, Kostka Positivity, and Subbag WQO |
| `PolyaRedfieldMajorIndex/MultisetMahonianPolya` | 58 | Multiset Arrangements, MacMahon's $q$-Multinomial Theorem, Foata's Bijection, and Pólya–Redfield |
| `SymMatching` | 61 | Symmetric-Power Matching and One-Degenerate List Ordering Bridge |

### Dershowitz–Manna Multiset Order API

`PaperLib.Data.Multiset.DershowitzManna` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Multiset/DershowitzManna.lean) · 38 public theorems · 1 definitions · 420 lines

This module extends `Mathlib.Data.Multiset.DershowitzManna` with a universe-polymorphic algebraic and order-theoretic API for the strict Dershowitz–Manna multiset order `Multiset.IsDershowitzMannaLT` and its reflexive closure `Multiset.IsDershowitzMannaLE`, proved using only standard Lean axioms.

**Main declarations**

- `PaperLib.Data.Multiset.isDershowitzMannaLT_iff`, `PaperLib.Data.Multiset.isDershowitzMannaLT_zero_left_iff`, `PaperLib.Data.Multiset.not_isDershowitzMannaLT_zero_right`: unfolding and zero-element characterizations.
- `PaperLib.Data.Multiset.isDershowitzMannaLT_add_right`, `PaperLib.Data.Multiset.isDershowitzMannaLT_add_left`, `PaperLib.Data.Multiset.isDershowitzMannaLT_of_singleton_replace`, `PaperLib.Data.Multiset.isDershowitzMannaLT_of_lt_singleton`, `PaperLib.Data.Multiset.isDershowitzMannaLT_singleton_iff`, `PaperLib.Data.Multiset.isDershowitzMannaLT_of_le_of_ne`, `PaperLib.Data.Multiset.isDershowitzMannaLT_map`, `PaperLib.Data.Multiset.isDershowitzMannaLT_irrefl`, `PaperLib.Data.Multiset.isDershowitzMannaLT_asymm`, `PaperLib.Data.Multiset.isDershowitzMannaLT_of_add_lt_add`, `PaperLib.Data.Multiset.isDershowitzMannaLT_cons_cons`, `PaperLib.Data.Multiset.isDershowitzMannaLT_of_lt_cons`: structural closure, strict order, and functoriality laws for `IsDershowitzMannaLT`.
- `PaperLib.Data.Multiset.IsDershowitzMannaLE`, `PaperLib.Data.Multiset.isDershowitzMannaLE_def`, `PaperLib.Data.Multiset.isDershowitzMannaLE_iff`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.refl`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.of_lt`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.of_le`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.trans`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.trans_lt`, `PaperLib.Data.Multiset.IsDershowitzMannaLT.trans_le`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.antisymm`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.add_right`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.add_left`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.add_of_le_of_le`, `PaperLib.Data.Multiset.IsDershowitzMannaLT.add_of_lt_of_le`, `PaperLib.Data.Multiset.IsDershowitzMannaLT.add_of_le_of_lt`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.map`, `PaperLib.Data.Multiset.isDershowitzMannaLE_of_subset_replace`, `PaperLib.Data.Multiset.IsDershowitzMannaLE.of_rel_le`, `PaperLib.Data.Multiset.isDershowitzMannaLE_zero_left`, `PaperLib.Data.Multiset.isDershowitzMannaLE_zero_right_iff`, `PaperLib.Data.Multiset.isDershowitzMannaLE_singleton_iff`: reflexive closure, partial-order axioms, monoid compatibility, functoriality, and replacement criteria.
- `PaperLib.Data.Multiset.exists_isDershowitzMannaLT_nat`, `PaperLib.Data.Multiset.exists_not_isDershowitzMannaLT_nat`, `PaperLib.Data.Multiset.exists_isDershowitzMannaLE_eq_and_ne`: non-vacuity and separation witnesses.

**Sources**: [Dershowitz & Manna 1979](https://doi.org/10.1145/359138.359142), *Proving termination with multiset orderings*; Baader & Nipkow 1998, *Term Rewriting and All That*


### Dershowitz–Manna Well-Foundedness, Order Type $\omega^\alpha$, and $\varepsilon_0$

`PaperLib.Data.Multiset.DershowitzMannaSymmetric.DershowitzMannaOrdinal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Multiset/DershowitzMannaSymmetric/DershowitzMannaOrdinal.lean) · 75 public theorems · 31 definitions · 1,341 lines

This module develops the structural, order-theoretic, and ordinal-theoretic theory of the Dershowitz–Manna multiset order over preorders and well-ordered linear orders, proved using only standard Lean axioms:

- equivalence of `Multiset.IsDershowitzMannaLT` with `Relation.TransGen OneStepMultisetLT`, plus strict additive cancellation and monotonicity (`dershowitzManna_transitivity_strictCancelMono`);
- the well-foundedness characterization `dershowitzManna_strictOrder_isWellFounded_iff`, with descending-chain and minimal-element forms;
- the linear-order wrapper `DMOrder α` (`dmOrderEquivCantorNormalForm`) and initial-segment isomorphisms onto $\mathrm{Iio}(\omega^\alpha)$ (`dmOrderIioEquivIioOmegaPow`, `typeLT_dmOrder`);
- the type `NestedMultiset` (`NestedMultiset ≃ Multiset NestedMultiset`), its recursive Dershowitz–Manna linear well-order, and `nestedMultisetEquivIioEpsilonZero` onto $\mathrm{Iio}(\varepsilon_0)$;
- MacMahon monotonicity on `Multiset ℕ`, submultiset well-ordering, Ackermann worklist termination, and Kirby–Paris Hydra termination.

**Main definitions**

- `PaperLib.Data.Multiset.OneStepMultisetLT`: one-step replacement of one element by strictly smaller elements.
- `PaperLib.Data.Multiset.DMOrder`: linear-order wrapper around `Multiset α` ordered by descending formal Cantor normal form.
- `PaperLib.Data.Multiset.dmOrderEquivCantorNormalForm`, `PaperLib.Data.Multiset.dmOrderIioEquivIioOmegaPow`: order isomorphisms with formal Cantor normal forms and $\mathrm{Iio}(\omega^\alpha)$.
- `PaperLib.Data.Multiset.NestedMultiset`, `PaperLib.Data.Multiset.NestedMultiset.nestedLT`, `PaperLib.Data.Multiset.nestedMultisetEquivIioEpsilonZero`: hereditarily finite nested multisets and their order isomorphism with $\mathrm{Iio}(\varepsilon_0)$.
- `PaperLib.Data.Multiset.AckermannWorklistStep`, `PaperLib.Data.Multiset.HydraStep`, `PaperLib.Data.Multiset.HydraBattleStep`: Ackermann worklist and Kirby–Paris Hydra transitions.

**Main results**

- `PaperLib.Data.Multiset.transGen_oneStepMultisetLT_iff_isDershowitzMannaLT`, `PaperLib.Data.Multiset.dershowitzManna_transitivity_strictCancelMono`, `PaperLib.Data.Multiset.isDershowitzMannaLT_add_right_iff`, `PaperLib.Data.Multiset.isDershowitzMannaLT_add_left_iff`: one-step characterization and strict additive cancellation.
- `PaperLib.Data.Multiset.dershowitzManna_strictOrder_isWellFounded_iff`, `PaperLib.Data.Multiset.exists_descending_chain_of_not_wellFounded`, `PaperLib.Data.Multiset.exists_minimal_of_wellFounded`, `PaperLib.Data.Multiset.wellFounded_iff_forall_nonempty_has_minimal_multiset`: well-foundedness characterizations.
- `PaperLib.Data.Multiset.typeLT_dmOrder`, `PaperLib.Data.Multiset.typeLT_nestedMultiset`, `PaperLib.Data.Multiset.nestedMultiset_cantorNormalForm_omegaPowIso`: exact ordinal order types $\omega^\alpha$ and $\varepsilon_0$.
- `PaperLib.Data.Multiset.multiset_sum_lt_of_dmLT`, `PaperLib.Data.Multiset.wellFounded_submultiset_lt`, `PaperLib.Data.Multiset.wellFounded_ackermannWorklistStep`, `PaperLib.Data.Multiset.wellFounded_hydraBattleStep`, `PaperLib.Data.Multiset.hydra_terminates`: MacMahon monotonicity and termination theorems.

**Literature-linked results**

- *theorem, exact match* — Well-foundedness iff of the Dershowitz–Manna multiset order, equivalence with transitive closure of one-step reduction, ordinal order type ω^α via Cantor normal form, nested multiset order type ε_0, and Ackermann worklist termination. (13 declarations; Dershowitz & Manna 1979)
- *theorem, close match* — Termination of every Kirby–Paris Hydra battle via strict descent in the nested multiset order of order type ε_0. (6 declarations; Kirby & Paris 1982)

**Sources**: [Dershowitz & Manna 1979](https://doi.org/10.1145/359138.359142), *Proving termination with multiset orderings*; [Kirby & Paris 1982](https://doi.org/10.1112/blms/14.4.285), *Accessible Independence Results for Peano Arithmetic*; Baader & Nipkow 1998, *Term Rewriting and All That*


### Parikh Abelianization, Gale--Ryser Partition Realization, Kostka Positivity, and Subbag WQO

`PaperLib.Data.Multiset.GaleRyserKostkaSymPoly.GaleRyserKostka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Multiset/GaleRyserKostkaSymPoly/GaleRyserKostka.lean) · 85 public theorems · 9 definitions · 1,146 lines

This module develops four combinatorial interfaces centered on `Multiset` content vectors, integer partitions, semistandard Young tableaux, and multiset well-quasi-orders under standard Lean axioms.

**Main declarations**

- **Parikh abelianization**: `parikhContent`, `list_additive_factors_uniquely_through_multiset`, `parikhContent_factors_uniquely_through_multiset`, `freeMonoidAbelianize`, `freeMonoidAbelianize_factors_uniquely_through_multiset`, `freeAddMonoidAbelianize`, `freeMonoid_parikhContent_factors_uniquely`.
- **Gale--Ryser realization**: `partitionPartFn`, `IsPartitionSubsetMultiset`, `galeRyser_zeroOneMatrix_iff_subsetMultiset`, `galeRyser_zeroOneMatrix_iff_conjugate_dominates`, `galeRyser_zeroOneMatrix_iff_dominanceConj`, `galeRyser_subsetMultiset_iff_dominanceConj`.
- **Kostka positivity**: `ssytEntryMultiset`, `partitionContentMultiset`, `kostkaNumber_eq_card_ssyt_multisetContent`, `exists_ssyt_multisetContent_iff_dominanceOrder`, `kostkaNumber_pos_iff_dominanceOrder`.
- **Higman subbag WQO**: `MultisetSubbag`, `MultisetSubbagStrict`, `multisetSubbag_iff_exists_sublistForall₂`, `multisetSubbag_antisymm`, `wellQuasiOrdered_multisetSubbag`, `wellFounded_multisetSubbagStrict`, `multisetSubbag_higmanOrdered_wfStrict`, `multisetSubbag_finite_eq_wqo`.

**Literature-linked results**

- *theorem, exact match* — A pair of integer partitions (p, q) is realized by the row and column sums of a {0,1}-matrix iff the conjugate partition q' dominates p. (4 declarations; Gale 1957)
- *theorem, exact match* — Ryser's characterization of {0,1}-matrices with prescribed row and column sums via conjugate-partition majorization. (2 declarations; Ryser 1957)
- *theorem, close match* — Positivity characterization of Kostka numbers: K_{λ, μ} > 0 if and only if λ dominates μ in the dominance partial order on partitions. (5 declarations; Macdonald 1995)
- *theorem, close match* — Well-quasi-ordering of the lifted multiset subbag order over any well-quasi-ordered carrier and strict well-foundedness on antisymmetric carriers. (6 declarations; Higman 1952)

**Sources**: [Parikh 1966](https://doi.org/10.1145/321356.321364), *On Context-Free Languages*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*; [Ryser 1957](https://doi.org/10.4153/cjm-1957-044-3), *Combinatorial Properties of Matrices of Zeros and Ones*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Fulton 1997](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux: With Applications to Representation Theory and Geometry*


### Multiset Arrangements, MacMahon's $q$-Multinomial Theorem, Foata's Bijection, and Pólya–Redfield

`PaperLib.Data.Multiset.PolyaRedfieldMajorIndex.MultisetMahonianPolya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Multiset/PolyaRedfieldMajorIndex/MultisetMahonianPolya.lean) · 58 public theorems · 15 definitions · 1,381 lines

This module unifies Mahonian combinatorics on multiset arrangements with Pólya–Redfield orbit-content enumeration under finite group actions:

1. **Multiset arrangements & multiplicities**: `MultisetArrangement M` (with `Fintype` via `PaperLib.Multiset.words`), sorted multiplicity list `multisetMultiplicities M`, and `card_multisetArrangement_eq_countPerms`.
2. **MacMahon's $q$-multinomial theorem**: `multisetPerm_qMultinomial_card` decomposes `MultisetArrangement M` into binary position indicators and remaining arrangements, yielding the iterated `QAnalogue.qBinom` product along `multisetMultiplicities M` over any `[CommSemiring R]`, and `multisetPerm_qMultinomial_mul_prod_qFactorial` clears denominators to `QAnalogue.qFactorial q M.card`.
3. **Foata's multiset bijection**: `foataMultisetStep`, `foataMultisetWord`, and `foataMultisetEquiv M` extend Foata's transformation to arbitrary words (without `Nodup`), proving `macMahon_majorIndex_inversion_equidistributed` for generating functions and fibers.
4. **Pólya–Redfield multiset colorings**: `coloringContent` and `orbitColorContent` yield `polyaBurnside_multisetColoring_cycleIndex`, covering weighted sums, `MvPolynomial C ℚ`, and exact coefficient extraction.
5. **Witnesses**: verification on `{0, 0, 1, 2}`, separation of `foataMultisetWord` from `PaperLib.List.foataWord`, and cyclic `ZMod 4` necklace counting for `{0, 0, 1, 1}`.

**Public declarations** (extracted from source; the module docstring lists none)

`MultisetArrangement`, `MultisetArrangement.ext`, `multisetArrangement_length`, `multisetArrangement_count`, `mem_multisetArrangement_iff`, `nonempty_multisetArrangement`, `finite_multisetArrangement`, `card_multisetArrangement_eq_countPerms`, `card_multisetArrangement_mul_prod_factorial`, `card_multisetArrangement_zero`, `card_multisetArrangement_singleton`, `card_multisetArrangement_replicate`, `multisetMultiplicities`, `multisetMultiplicities_def`, `multisetMultiplicities_zero`, `multisetMultiplicities_singleton`, `multisetMultiplicities_replicate_succ`, `multisetMultiplicities_eq_count_cons_filter_ne`, `sum_multisetMultiplicities`, `multisetPerm_qMultinomial_card`, `multisetPerm_qMultinomial_mul_prod_qFactorial`, `card_multisetArrangement_eq_qMultinom_one`, `qMultinom_one_multisetMultiplicities_eq_countPerms`, `multisetPerm_qMultinomial_finRange`, `foataMultisetStep`, `foataMultisetStep_def`, `foataMultisetStep_nil`, `foataMultisetStep_ne_nil`, `perm_foataMultisetStep`, `getLast_foataMultisetStep`, `foataMultisetWord`, `foataMultisetWord_def`, `foataMultisetWord_nil`, `foataMultisetWord_singleton`, `foataMultisetWord_concat`, `perm_foataMultisetWord`, `length_foataMultisetWord`, `mem_foataMultisetWord`, `count_foataMultisetWord`, `foataMultisetWord_eq_nil_iff` …

**Literature-linked results**

- *theorem, exact match* — Generating function for inversion number and major index over multiset permutations equals the q-multinomial coefficient. (4 declarations; MacMahon 1913)
- *theorem, exact match* — Foata's explicit bijection on multiset arrangements mapping major index to inversion count. (7 declarations; Foata 1968)
- *theorem, exact match* — Pólya–Redfield cycle-index theorem counting colorings of fixed multiset content up to finite group action. (5 declarations; Pólya 1937)

**Sources**: [MacMahon 1913](https://doi.org/10.2307/2370312), *The Indices of Permutations and the Derivation Therefrom of Functions of a Single Variable Associated with the Permutations of any Assemblage of Objects*; [Foata 1968](https://doi.org/10.1090/s0002-9939-1968-0223256-9), *On the Netto Inversion Number of a Sequence*; [Pólya 1937](https://doi.org/10.1007/bf02546665), *Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen*; [Redfield 1927](https://doi.org/10.2307/2370675), *The Theory of Group-Reduced Distributions*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*


### Symmetric-Power Matching and One-Degenerate List Ordering Bridge

`PaperLib.Data.Multiset.SymMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Multiset/SymMatching.lean) · 61 public theorems · 7 definitions · 1,072 lines

This module establishes interoperability between two combinatorial structures:

1. **One-degenerate list orderings and commutation equivalence** (`List.IsOneDegenerateOrder`, `List.CommEquiv` from `TauCeti.Data.List.OneDegenerateOrder`), proving that commutation equivalence is an equivalence relation on duplicate-free lists (with reflexivity requiring no irreflexivity assumption and transitivity requiring no symmetry assumption), that one-degeneracy is invariant under commutation equivalence on duplicate-free lists and hereditary under sublists, and that commutation- and rotation-invariant functions descend across the entire multiset fiber of a duplicate-free one-degenerate list.
2. **Unordered-tuple products and matchings** (`Sym.pi`, `Sym.piEquiv`, `Sym.matchingTuple`, `Sym.piInterEquiv` from `TauCeti.Data.Sym.Pi`), identifying the ordered-list multiset fiber of every point parametrized by `Sym.piEquiv` with `Equiv.Perm (Fin n)` of exact cardinality `n!`, developing the coordinate-recovery, matching-inversion, reindexing, self-intersection, and diagonal-permanent API for `Sym.matchingTuple` and `Sym.piInterEquiv`, and bridging one-degenerate descent onto the `n!`-element multiset fibers of `Sym.piEquiv` and `Sym.matchingTuple`.

**Main declarations**

- `PaperLib.Data.Multiset.oneDegenerateOrder_commEquiv_invariant`: invariance of `List.IsOneDegenerateOrder adj` under `List.CommEquiv adj` on duplicate-free lists.
- `PaperLib.Data.Multiset.eq_on_multisetFiber_of_isOneDegenerateOrder`: descent of commutation- and rotation-invariant functions across a multiset fiber containing a duplicate-free one-degenerate ordering.
- `PaperLib.Data.Multiset.symPiEquivMultisetFiberEquivPerm` and `PaperLib.Data.Multiset.symPiEquiv_multisetFiber_card`: explicit bijection with `Equiv.Perm (Fin n)` and exact cardinality `n!` for the ordered-list multiset fiber of any `Sym.piEquiv hA x`.
- `PaperLib.Data.Multiset.eq_on_symPiEquiv_multisetFiber_of_isOneDegenerateOrder`: bridge showing commutation- and rotation-invariant functions are constant across all `n!` lists in a `Sym.piEquiv` multiset fiber admitting a one-degenerate ordering.
- `PaperLib.Data.Multiset.matchingTuple_piInterEquiv_simp`, `PaperLib.Data.Multiset.matchingSwapEquiv`, and `PaperLib.Data.Multiset.permanent_diag_natCard_eq_prod`: inversion, swap symmetry, coordinate recovery, diagonal permanent identity, and concrete `Fin 2`/`Fin 3` witnesses.

**Sources**: [Cartier & Foata 1969](https://doi.org/10.1007/bfb0079468), *Problèmes combinatoires de commutation et réarrangements*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


