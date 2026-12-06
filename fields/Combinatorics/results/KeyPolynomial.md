# Key Polynomial

Area `PaperLib.Combinatorics.KeyPolynomial` of DeepMind's PaperLib: 22 modules, 782 public theorems, 163 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KeyPolynomial` | 2 | Key Polynomials, Kohnert Diagrams, and Assaf–Searles Quasi-Key Tableaux |
| `Basic` | 78 | Weak Compositions, Dominance Order, and Left-Swaps |
| `CompositionPattern` | 72 | Composition Pattern Containment and Avoidance |
| `Demazure` | 34 | Isobaric Demazure Operators and Key Polynomials |
| `DiagramOfTableau` | 10 | Kohnert Diagrams of Quasi-Key Tableaux |
| `GreedyMatching` | 21 | Greedy Column Matching and Gale Order |
| `GreedyPerturbation` | 4 | Perturbation Lemmas for Greedy Column Matching |
| `KKohnert` | 115 | Diagram Pairs, K-Kohnert Moves, and K-Kohnert Diagrams |
| `Kohnert` | 88 | Skyline Diagrams, Kohnert Moves, and Kohnert Polynomials |
| `KohnertCrystal` | 9 | Demazure Crystal Closure on Kohnert Diagrams |
| `KohnertMatching` | 34 | Adjacent-Row Parenthesis Pairing and Crystal Strings on Diagrams |
| `KohnertPlacement` | 7 | Placement Characterization of Kohnert Diagrams |
| `KohnertTableau` | 47 | Kohnert Tableaux and the Greedy Kohnert Labeling Bijection |
| `KohnertTheorem` | 13 | Kohnert's Theorem for Key Polynomials |
| `KohnertThread` | 16 | Columnwise Gale Order and Right-to-Left Thread-Length Propagation |
| `Lascoux` | 35 | Composition Key Tableaux, Lascoux Tableau Sets, and Lascoux Polynomials |
| `QuasiKeyBijection` | 11 | Tableau Criterion for Left-Swaps and Flattening Fibers |
| `QuasiKeyExpansion` | 19 | Assaf--Searles Combinatorial Bijection and Quasi-Key Expansion |
| `QuasiKeyTableau` | 52 | Quasi-Key Tableaux and Quasi-Key Polynomials |
| `ReverseTableau` | 94 | Reverse Semistandard and Set-Valued Tableaux and Left Keys |
| `ThreadStep` | 19 | Top-Down Thread-Step Operator and Kohnert-Drop Monotonicity |
| `ThreadStepSwap` | 2 | Left-Swap Monotonicity of the Thread-Step Operator |

### Key Polynomials, Kohnert Diagrams, and Assaf–Searles Quasi-Key Tableaux

`PaperLib.Combinatorics.KeyPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial.lean) · 2 public theorems · 0 definitions · 114 lines

Curated Layer 3 umbrella for `PaperLib.Combinatorics.KeyPolynomial`, developing the complete algebraic and combinatorial theory of type-`A` key polynomials (Demazure characters) over arbitrary commutative rings across five pillars:

1. **Weak compositions, dominance order, and left-swaps** (`KeyPolynomial.Basic`): weak-composition monomials `KeyPolynomial.compMonomial`, uniform shifts `KeyPolynomial.compShiftRight`, adjacent swaps `KeyPolynomial.adjSwap`, composition inversion counts `KeyPolynomial.compInvCount`, dominance order `KeyPolynomial.CompDominates`, left-swaps `KeyPolynomial.lswap`, flattening `KeyPolynomial.flat`, and quasi-left-swaps `KeyPolynomial.qlswap`.
2. **Isobaric Demazure operators and key polynomials** (`KeyPolynomial.Demazure`): isobaric Demazure operators `KeyPolynomial.isobaricDemazure` built directly on `MvPolynomial.adjDividedDiff`, idempotence, distant commutation, the `0`-Hecke braid relation, monomial action formulas, well-defined key polynomials `KeyPolynomial.keyPolynomial`, Demazure recursion, base-change functoriality, and shift invariance of multiplicity-freeness.
3. **Kohnert diagrams and Kohnert's theorem** (`KeyPolynomial.Kohnert`, `KeyPolynomial.KohnertPlacement`, `KeyPolynomial.KohnertMatching`, `KeyPolynomial.KohnertCrystal`, `KeyPolynomial.KohnertTheorem`): skyline diagrams, Kohnert moves and reachability, Kohnert placements, adjacent-row balanced-parenthesis crystal operators, Demazure string decomposition, and Kohnert's theorem `KeyPolynomial.keyPolynomial_eq_kohnertPolynomial` / `KeyPolynomial.keyPolynomial_eq_sum_kohnertDiagrams`.
4. **Assaf–Searles quasi-key tableaux and quasi-key polynomials** (`KeyPolynomial.QuasiKeyTableau`): skyline fillings, axioms `(QK1)–(QK4)` (`KeyPolynomial.IsQuasiKeyTableau`), super fillings, dominance and southwest-rectangle rigidity, and quasi-key polynomials `KeyPolynomial.quasiKeyPolynomial`.
5. **Assaf–Searles combinatorial bijection and quasi-key expansion** (`KeyPolynomial.QuasiKeyBijection`, `KeyPolynomial.GreedyMatching`, `KeyPolynomial.GreedyPerturbation`, `KeyPolynomial.ThreadStep`, `KeyPolynomial.ThreadStepSwap`, `KeyPolynomial.DiagramOfTableau`, `KeyPolynomial.KohnertThread`, `KeyPolynomial.QuasiKeyExpansion`): right-to-left greedy thread extraction, the weight-preserving bijection `KeyPolynomial.kohnertDiagramsEquivQuasiKeyTableaux`, and the Assaf–Searles expansion `KeyPolynomial.keyPolynomial_eq_sum_qlswap_quasiKeyPolynomial`.
6. **Composition pattern avoidance and extremal `(0, 2)` witnesses** (`KeyPolynomial.CompositionPattern`): Hodges–Yong and Fan–Guo composition pattern containment `KeyPolynomial.ContainsCompPattern` and avoidance `KeyPolynomial.AvoidsCompPattern`, canonical patterns `KeyPolynomial.compPat02` and the five Hodges–Yong multiplicity-free patterns, and extremal `(0, 2)` selectors `KeyPolynomial.extremalCompPat02First` / `KeyPolynomial.extremalCompPat02Second`.

**Main declarations**

- `KeyPolynomial.compMonomial`, `KeyPolynomial.compShiftRight`, `KeyPolynomial.CompDominates`, `KeyPolynomial.IsLeftSwap`, `KeyPolynomial.lswap`, `KeyPolynomial.flat`, `KeyPolynomial.qlswap` (`KeyPolynomial.Basic`).
- `KeyPolynomial.isobaricDemazure`, `KeyPolynomial.isobaricDemazure_sq`, `KeyPolynomial.isobaricDemazure_comm`, `KeyPolynomial.isobaricDemazure_braid`, `KeyPolynomial.keyPolynomial`, `KeyPolynomial.keyPolynomial_of_antitone`, `KeyPolynomial.keyPolynomial_eq_isobaricDemazure_of_lt`, `KeyPolynomial.keyPolynomial_compShiftRight` (`KeyPolynomial.Demazure`).
- `KeyPolynomial.Diagram`, `KeyPolynomial.skylineDiagram`, `KeyPolynomial.KohnertStep`, `KeyPolynomial.KohnertReach`, `KeyPolynomial.kohnertDiagrams`, `KeyPolynomial.kohnertPolynomial` (`KeyPolynomial.Kohnert`).
- `KeyPolynomial.keyPolynomial_eq_kohnertPolynomial`, `KeyPolynomial.keyPolynomial_eq_sum_kohnertDiagrams`, `KeyPolynomial.isMultiplicityFree_keyPolynomial_iff_injOn_kohnertDiagrams` (`KeyPolynomial.KohnertTheorem`).
- `KeyPolynomial.SkylineFilling`, `KeyPolynomial.IsQuasiKeyTableau`, `KeyPolynomial.QuasiKeyTableau`, `KeyPolynomial.quasiKeyTableaux`, `KeyPolynomial.quasiKeyPolynomial` (`KeyPolynomial.QuasiKeyTableau`).
- `KeyPolynomial.kohnertDiagramsEquivQuasiKeyTableaux`, `KeyPolynomial.kohnertPolynomial_eq_sum_qlswap_quasiKeyPolynomial`, `KeyPolynomial.keyPolynomial_eq_sum_qlswap_quasiKeyPolynomial` (`KeyPolynomial.QuasiKeyExpansion`, umbrella).
- `KeyPolynomial.ContainsCompPattern`, `KeyPolynomial.AvoidsCompPattern`, `KeyPolynomial.compPat02`, `KeyPolynomial.avoidsCompPattern_compPat02_iff`, `KeyPolynomial.extremalCompPat02First`, `KeyPolynomial.extremalCompPat02Second` (`KeyPolynomial.CompositionPattern`).

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*


### Weak Compositions, Dominance Order, and Left-Swaps

`PaperLib.Combinatorics.KeyPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/Basic.lean) · 78 public theorems · 14 definitions · 879 lines

This module develops the foundational combinatorics of weak compositions `Fin n → ℕ` used in the theory of key polynomials (type-$A$ Demazure characters) and quasi-key polynomials: composition monomials in `MvPolynomial (Fin n) R`, uniform shifts, adjacent transpositions via `TauCeti.BraidGroup.transposition`, inversion counts, the dominance partial order, left-swaps, flattening, and quasi-left-swaps.

**Main declarations**

- `KeyPolynomial.compToFinsupp`, `KeyPolynomial.compMonomial`, `KeyPolynomial.compShiftRight`, `KeyPolynomial.adjSwap`: exponent support vectors, composition monomials $x^\alpha$, uniform shifts $\alpha + k\mathbf{1}$, and adjacent transpositions $s_r \cdot \alpha$.
- `KeyPolynomial.compInversions`, `KeyPolynomial.compInvCount`, `KeyPolynomial.compInvCount_eq_zero_iff_antitone`, `KeyPolynomial.compInvCount_comp_swap_lt`, `KeyPolynomial.compInvCount_adjSwap_of_lt`: composition inversions and exact/strict drop under left-swaps and adjacent ascents.
- `KeyPolynomial.CompDominates`, `KeyPolynomial.compDominates_refl`, `KeyPolynomial.compDominates_trans`, `KeyPolynomial.compDominates_antisymm`, `KeyPolynomial.CompDominates.sum_le`, `KeyPolynomial.compDominates_comp_swap_of_lt`, `KeyPolynomial.compDominates_compShiftRight_iff`: dominance partial order on weak compositions.
- `KeyPolynomial.IsLeftSwapStep`, `KeyPolynomial.IsLeftSwap`, `KeyPolynomial.lswap`, `KeyPolynomial.flat`, `KeyPolynomial.IsQuasiLeftSwap`, `KeyPolynomial.qlswap`: left-swaps, flattening, and quasi-left-swaps, including `KeyPolynomial.self_mem_qlswap`, `KeyPolynomial.qlswap_eq_lswap_of_pos`, and `KeyPolynomial.qlswap_compShiftRight_pos`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Mason 2008](https://doi.org/10.1007/s10801-008-0133-4), *An explicit construction of type A Demazure atoms*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*


### Composition Pattern Containment and Avoidance

`PaperLib.Combinatorics.KeyPolynomial.CompositionPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/CompositionPattern.lean) · 72 public theorems · 12 definitions · 628 lines

This module develops the theory of composition pattern containment and avoidance on weak compositions `Fin n → ℕ` (in the sense of Hodges--Yong and Fan--Guo), with complete characterizations and canonical extremal witness selectors for the `(0, 2)` pattern.

**Main declarations**

- `KeyPolynomial.ContainsCompPattern`, `KeyPolynomial.AvoidsCompPattern`, `KeyPolynomial.containsCompPattern_def`, `KeyPolynomial.containsCompPattern_iff`, `KeyPolynomial.avoidsCompPattern_def`, `KeyPolynomial.avoidsCompPattern_iff`, `KeyPolynomial.instDecidableContainsCompPattern`, `KeyPolynomial.instDecidableAvoidsCompPattern`: composition pattern containment and avoidance, with computable decidability.
- `KeyPolynomial.containsCompPattern_self`, `KeyPolynomial.avoidsCompPattern_of_lt`, `KeyPolynomial.ContainsCompPattern.trans`, `KeyPolynomial.AvoidsCompPattern.of_contains`, `KeyPolynomial.AvoidsCompPattern.of_contained`, `KeyPolynomial.containsCompPattern_compShiftRight_iff`, `KeyPolynomial.avoidsCompPattern_compShiftRight_iff`: preorder, heredity, and uniform-shift invariance properties.
- `KeyPolynomial.compPat02`, `KeyPolynomial.compPat012`, `KeyPolynomial.compPat0022`, `KeyPolynomial.compPat0021`, `KeyPolynomial.compPat1032`, `KeyPolynomial.compPat1022`: the canonical `(0, 2)` pattern and the five Hodges--Yong multiplicity-free key-polynomial patterns.
- `KeyPolynomial.containsCompPattern_compPat02_iff`, `KeyPolynomial.avoidsCompPattern_compPat02_iff`, `KeyPolynomial.avoidsCompPattern_compPat02_iff_forall_sub_le_one`, `KeyPolynomial.avoidsCompPattern_compPat02_iff_not_exists_two_le_sub`, `KeyPolynomial.avoidsCompPattern_compPat02_of_antitone`: complete characterizations of `(0, 2)` containment and avoidance.
- `KeyPolynomial.compPat02FirstCandidates`, `KeyPolynomial.extremalCompPat02First`, `KeyPolynomial.compPat02SecondCandidates`, `KeyPolynomial.extremalCompPat02Second`, `KeyPolynomial.extremalCompPat02First_lt_second`, `KeyPolynomial.le_extremalCompPat02First`, `KeyPolynomial.extremalCompPat02Second_le`, `KeyPolynomial.add_two_le_apply_extremalCompPat02Second`, `KeyPolynomial.apply_eq_add_one_of_between_extremalCompPat02`, `KeyPolynomial.exists_extremal_compPat02_witness`: canonical extremal `(0, 2)` witness selectors and their intermediate-entry rigidity property.
- `KeyPolynomial.containsCompPattern_compPat02_iff_of_zero_pad`, `KeyPolynomial.avoidsCompPattern_compPat02_iff_of_zero_pad`: invariance of `(0, 2)` containment and avoidance under trailing zero-padding.
- `KeyPolynomial.exists_containsCompPattern`, `KeyPolynomial.exists_not_containsCompPattern`, `KeyPolynomial.exists_avoidsCompPattern`, `KeyPolynomial.exists_not_avoidsCompPattern`: non-vacuity and sharpness witnesses.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Mason 2008](https://doi.org/10.1007/s10801-008-0133-4), *An explicit construction of type A Demazure atoms*


### Isobaric Demazure Operators and Key Polynomials

`PaperLib.Combinatorics.KeyPolynomial.Demazure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/Demazure.lean) · 34 public theorems · 2 definitions · 852 lines

This module develops the isobaric Demazure operators `π_r` on `MvPolynomial (Fin n) R` over an arbitrary commutative ring `R`, built directly on `PaperLib.MvPolynomial.adjDividedDiff`, together with the type-$A$ key polynomials (Demazure characters) `KeyPolynomial.keyPolynomial R α` indexed by weak compositions `α : Fin n → ℕ`.

**Main declarations**

- `KeyPolynomial.isobaricDemazure`, `KeyPolynomial.isobaricDemazure_def`, `KeyPolynomial.isobaricDemazure_apply`, `KeyPolynomial.mul_isobaricDemazure`, `KeyPolynomial.isobaricDemazure_eq_iff`: the isobaric Demazure operator `π_r(f) = ∂_r(x_r f)` and its defining identity `(x_r - x_{r+1}) π_r(f) = x_r f - x_{r+1} s_r(f)`.
- `KeyPolynomial.isobaricDemazure_of_rename_eq`, `KeyPolynomial.isobaricDemazure_C`, `KeyPolynomial.isobaricDemazure_one`, `KeyPolynomial.rename_isobaricDemazure_self`, `KeyPolynomial.isobaricDemazure_isobaricDemazure`, `KeyPolynomial.isobaricDemazure_sq`, `KeyPolynomial.isobaricDemazure_mul_of_rename_eq`, `KeyPolynomial.isobaricDemazure_prod_X_pow_mul`, `KeyPolynomial.map_isobaricDemazure`: idempotence, `s_r`-invariance, invariant linearity, and scalar base change.
- `KeyPolynomial.isobaricDemazure_comm`, `KeyPolynomial.isobaricDemazure_braid`: the $0$-Hecke distant commutation and adjacent braid relations.
- `KeyPolynomial.isobaricDemazure_compMonomial_of_ge`, `KeyPolynomial.isobaricDemazure_compMonomial_of_succ_eq`, `KeyPolynomial.isobaricDemazure_compMonomial_of_lt`: explicit monomial action formulas for `π_r`.
- `KeyPolynomial.keyPolynomial`, `KeyPolynomial.keyPolynomial_of_antitone`, `KeyPolynomial.keyPolynomial_eq_isobaricDemazure_of_lt`, `KeyPolynomial.isobaricDemazure_keyPolynomial_of_le`, `KeyPolynomial.isobaricDemazure_keyPolynomial_of_gt`, `KeyPolynomial.isobaricDemazure_keyPolynomial`, `KeyPolynomial.keyPolynomial_eq_of_ind`: well-defined key polynomials `κ_α` with full confluence across all adjacent ascents and uniqueness characterization.
- `KeyPolynomial.map_keyPolynomial`, `KeyPolynomial.keyPolynomial_eq_map_int`, `KeyPolynomial.keyPolynomial_compShiftRight`, `KeyPolynomial.isMultiplicityFree_keyPolynomial_compShiftRight_iff`: scalar base change, uniform-shift multiplicativity, and invariance of multiplicity-freeness under uniform shifts.
- `KeyPolynomial.keyPolynomial_int_zero_one_one`, `KeyPolynomial.isMultiplicityFree_keyPolynomial_int_zero_one_one`: concrete computation and multiplicity-freeness witness for `κ_{(0,1,1)} = x_1 x_2 + x_0 x_2 + x_0 x_1`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Ion 2003](https://doi.org/10.1215/s0012-7094-03-11624-5), *Nonsymmetric Macdonald polynomials and Demazure characters*; [Mason 2008](https://doi.org/10.1007/s10801-008-0133-4), *An explicit construction of type A Demazure atoms*


### Kohnert Diagrams of Quasi-Key Tableaux

`PaperLib.Combinatorics.KeyPolynomial.DiagramOfTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/DiagramOfTableau.lean) · 10 public theorems · 2 definitions · 524 lines

This module constructs the forward map `diagramOfTableau` sending a skyline filling `T` of shape `α` to the Kohnert diagram obtained by moving each cell `(r, c)` of `skylineDiagram α` down to row `T r c` in column `c`, and proves that every quasi-key tableau `T` of shape `β ∈ lswap α` maps to a Kohnert diagram of `α` with the same row weight.

**Main declarations**

- `KeyPolynomial.diagramOfTableau`, `KeyPolynomial.diagramOfTableau_def`, `KeyPolynomial.mem_diagramOfTableau_iff`, `KeyPolynomial.diagramOfTableau_superFilling`, `KeyPolynomial.mem_diagramOfTableau_col_lt_sup`, `KeyPolynomial.diagramRowWeight_diagramOfTableau`: the Kohnert diagram of a skyline filling and weight preservation for quasi-key tableaux.
- `KeyPolynomial.kohnertReach_cascade`, `KeyPolynomial.kohnertReach_skylineDiagram_of_isLeftSwapStep`, `KeyPolynomial.kohnertReach_skylineDiagram_of_isLeftSwap`, `KeyPolynomial.kohnertReach_diagramOfTableau`, `KeyPolynomial.diagramOfTableau_mem_kohnertDiagrams`: Kohnert reachability of left-swap skyline diagrams and of `diagramOfTableau T`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Greedy Column Matching and Gale Order

`PaperLib.Combinatorics.KeyPolynomial.GreedyMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/GreedyMatching.lean) · 21 public theorems · 3 definitions · 388 lines

This module develops left-to-right greedy column matching `greedyMatch V S` under the Gale suffix-count condition `GaleSetLe V S`, used to construct and analyze the Assaf--Searles thread bijection between Kohnert diagrams and quasi-key tableaux.

**Main declarations**

- `KeyPolynomial.GaleSetLe`, `KeyPolynomial.galeSetLe_def`: the Gale suffix-count condition on finite subsets of `Fin n`.
- `KeyPolynomial.greedyMatchDebt`, `KeyPolynomial.greedyMatch`, `KeyPolynomial.greedyMatch_def`: running unmatched debt and left-to-right greedy matched subset.
- `KeyPolynomial.greedyMatchDebt_add_card_lt`, `KeyPolynomial.greedyMatchDebt_add_card`, `KeyPolynomial.greedyMatchDebt_eq_zero_iff_galeSetLe`: conservation laws and characterization of complete greedy matching by `GaleSetLe`.
- `KeyPolynomial.card_greedyMatch`, `KeyPolynomial.greedyMatch_orderEmb_ge`, `KeyPolynomial.greedyMatch_no_unmatched_between`: cardinality, order monotonicity, and the no-unmatched-element interval property.
- `KeyPolynomial.greedyMatchDebt_union`, `KeyPolynomial.greedyMatch_union`, `KeyPolynomial.galeSetLe_sdiff_greedyMatch`, `KeyPolynomial.greedyMatch_subset_eq`: disjoint-union additivity, order independence, and ambient-set restriction.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Perturbation Lemmas for Greedy Column Matching

`PaperLib.Combinatorics.KeyPolynomial.GreedyPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/GreedyPerturbation.lean) · 4 public theorems · 0 definitions · 745 lines

This module proves the four local perturbation lemmas for `greedyMatch V S` under insertion into `S`, erasure from `S`, downward shift of a single source element in `V`, and Kohnert-type drops in `S`. These lemmas drive the level-by-level left-swap monotonicity of the thread-step operator in `PaperLib.Combinatorics.KeyPolynomial.ThreadStep`.

**Main declarations**

- `KeyPolynomial.greedyMatch_insert_set`: inserting `q ∉ S` either leaves `greedyMatch V S` unchanged or replaces one `q' > q` in `greedyMatch V S` by `q`.
- `KeyPolynomial.greedyMatch_erase_set`: erasing `p ∈ S` (while preserving `GaleSetLe`) either leaves `greedyMatch V S` unchanged or replaces `p` by the smallest `r > p` in `S \ greedyMatch V S`.
- `KeyPolynomial.greedyMatch_shiftSrc_down`: shifting `j ∈ V` down to `i ∉ V` (`i < j`) preserves `GaleSetLe` and either fixes `greedyMatch V S` or swaps some `q ∈ M` with `p ∈ S \ M`, `p < q`.
- `KeyPolynomial.greedyMatch_dropSet`: dropping `r ∈ S` down to `r' ∉ S` (`r' < r`) with `r ∉ V` and `(r', r) ∩ V ⊆ S` preserves `GaleSetLe` and modifies `greedyMatch V S` in one of three exact ways.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Diagram Pairs, K-Kohnert Moves, and K-Kohnert Diagrams

`PaperLib.Combinatorics.KeyPolynomial.KKohnert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/KKohnert.lean) · 115 public theorems · 21 definitions · 1,034 lines

This module develops the combinatorics of diagram pairs, Ross--Yong $K$-Kohnert moves, $K$-Kohnert diagrams, the $K$-Kohnert Lascoux generating polynomial, and the column-$0$ peeling decomposition associated to weak compositions `α : Fin n → ℕ`.

**Main declarations**

- `KeyPolynomial.DiagramPair`, `KeyPolynomial.DiagramPair.cells`, `KeyPolynomial.DiagramPair.weight`, `KeyPolynomial.DiagramPair.excess`, `KeyPolynomial.DiagramPair.ofDiagram`, `KeyPolynomial.keyDiagramPair`: diagram pairs, occupied cells, row weights, ghost excess, embedding of ordinary diagrams, and key diagram pairs.
- `KeyPolynomial.IsKKohnertTarget`, `KeyPolynomial.isKKohnertTarget_iff_isKohnertTarget_cells`, `KeyPolynomial.kKohnertMovePure`, `KeyPolynomial.kKohnertMoveGhost`, `KeyPolynomial.KKohnertStep`, `KeyPolynomial.KKohnertReach`: Ross--Yong $K$-Kohnert targets, pure and ghost moves, single-step and reflexive-transitive reachability, projection to ordinary Kohnert reachability, bounding-box invariance, strict Kohnert row-sum drop, and antisymmetry.
- `KeyPolynomial.kKohnertDiagrams`, `KeyPolynomial.mem_kKohnertDiagrams_iff`, `KeyPolynomial.kohnert_mem_kohnertDiagrams_of_mem_kKohnertDiagrams`, `KeyPolynomial.ofDiagram_mem_kKohnertDiagrams_iff`, `KeyPolynomial.card_kohnert_of_mem_kKohnertDiagrams`, `KeyPolynomial.sum_weight_of_mem_kKohnertDiagrams`, `KeyPolynomial.row_pos_of_mem_ghost_of_mem_kKohnertDiagrams`: computable finite set of $K$-Kohnert diagrams via bounded row-sum fuel and structural relations with ordinary Kohnert diagrams.
- `KeyPolynomial.kKohnertPolynomial`, `KeyPolynomial.kKohnertPolynomial_zero`: the $\beta$-weighted $K$-Kohnert generating polynomial in `MvPolynomial (Fin n) R` and its $\beta = 0$ specialization to `kohnertPolynomial R α`.
- `KeyPolynomial.shiftDiagramLeft`, `KeyPolynomial.consDiagramColZero`, `KeyPolynomial.DiagramPair.colZeroKohnert`, `KeyPolynomial.DiagramPair.colZeroGhost`, `KeyPolynomial.DiagramPair.shiftLeft`, `KeyPolynomial.DiagramPair.consColZero`: column-$0$ peeling decomposition `(K, G) ↔ (K₁, G₁, d)` and its weight, excess, and skyline identities.
- `KeyPolynomial.card_kKohnertDiagrams_finThree_zero_two_one`: concrete enumeration showing `(kKohnertDiagrams ![0, 2, 1]).card = 11`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Buch 2002](https://doi.org/10.1007/bf02392644), *A Littlewood-Richardson rule for the K-theory of Grassmannians*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*


### Skyline Diagrams, Kohnert Moves, and Kohnert Polynomials

`PaperLib.Combinatorics.KeyPolynomial.Kohnert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/Kohnert.lean) · 88 public theorems · 15 definitions · 958 lines

This module develops the combinatorics of finite cell diagrams, skyline diagrams, Kohnert moves, Kohnert diagrams, and Kohnert polynomials associated to weak compositions `α : Fin n → ℕ`.

**Main declarations**

- `KeyPolynomial.Diagram`, `KeyPolynomial.skylineDiagram`, `KeyPolynomial.diagramRowWeight`, `KeyPolynomial.diagramColCount`, `KeyPolynomial.diagramRowSet`, `KeyPolynomial.diagramColSet`: finite cell diagrams, skyline diagrams, row weights, column counts, and row/column slices.
- `KeyPolynomial.IsRightmostInRow`, `KeyPolynomial.HasEmptyBelow`, `KeyPolynomial.IsKohnertTarget`, `KeyPolynomial.existsUnique_isKohnertTarget_of_hasEmptyBelow`, `KeyPolynomial.kohnertMove`, `KeyPolynomial.KohnertStep`, `KeyPolynomial.KohnertReach`: Kohnert moves, single steps, reachability, and core invariants (cardinality, column counts, column bounds, strict row-sum drop, antisymmetry, and dominance monotonicity).
- `KeyPolynomial.kohnertDiagrams`, `KeyPolynomial.mem_kohnertDiagrams_iff`, `KeyPolynomial.kohnertDiagrams_of_antitone`: the finite set of Kohnert diagrams of `α`.
- `KeyPolynomial.shiftDiagramRight`, `KeyPolynomial.kohnertDiagrams_compShiftRight`: column shift invariance prepending `k` full columns.
- `KeyPolynomial.kohnertPolynomial`, `KeyPolynomial.kohnertPolynomial_of_antitone`, `KeyPolynomial.kohnertPolynomial_compShiftRight`, `KeyPolynomial.coeff_kohnertPolynomial_eq_card`, `KeyPolynomial.isMultiplicityFree_kohnertPolynomial_iff`: the Kohnert polynomial, its monomial-coefficient formula, shift factorization, and multiplicity-freeness characterization.
- `KeyPolynomial.kohnertDiagrams_finTwo_zero_one`, `KeyPolynomial.isMultiplicityFree_kohnertPolynomial_finTwo_zero_one`, `KeyPolynomial.exists_distinct_kohnertDiagrams_same_weight_finThree`, `KeyPolynomial.not_isMultiplicityFree_kohnertPolynomial_finThree_zero_one_two`: concrete non-vacuity and multiplicity witnesses.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Mason 2008](https://doi.org/10.1007/s10801-008-0133-4), *An explicit construction of type A Demazure atoms*


### Demazure Crystal Closure on Kohnert Diagrams

`PaperLib.Combinatorics.KeyPolynomial.KohnertCrystal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/KohnertCrystal.lean) · 9 public theorems · 0 definitions · 791 lines

This module establishes the Demazure crystal closure properties of `kohnertDiagrams α` under the adjacent-row parenthesis-matching crystal operators `kohnertRaise r` and `kohnertLower r` from `KohnertMatching`, using the placement characterization from `KohnertPlacement`.

**Main declarations**

- `KeyPolynomial.kohnertRaise_mem_kohnertDiagrams`, `KeyPolynomial.kohnertRaiseIter_mem_kohnertDiagrams`, `KeyPolynomial.rStringHead_mem_kohnertDiagrams`: raising closure of `kohnertDiagrams`.
- `KeyPolynomial.kohnertLower_mem_kohnertDiagrams_of_le`, `KeyPolynomial.kohnertLower_mem_kohnertDiagrams_of_close_ne_nil`, `KeyPolynomial.kohnertLowerIter_mem_kohnertDiagrams_of_le`, `KeyPolynomial.kohnertLowerIter_mem_kohnertDiagrams_of_close_ne_nil`: lowering closure of `kohnertDiagrams`.
- `KeyPolynomial.kohnertDiagrams_subset_adjSwap_of_gt`, `KeyPolynomial.mem_kohnertDiagrams_of_unmatchedClose_nil`: inclusion and head-matching between `kohnertDiagrams β` and `kohnertDiagrams (adjSwap β r)`.

**Sources**: [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Ion 2003](https://doi.org/10.1215/s0012-7094-03-11624-5), *Nonsymmetric Macdonald polynomials and Demazure characters*


### Adjacent-Row Parenthesis Pairing and Crystal Strings on Diagrams

`PaperLib.Combinatorics.KeyPolynomial.KohnertMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/KohnertMatching.lean) · 34 public theorems · 13 definitions · 986 lines

This module develops balanced parenthesis matching on two adjacent rows `strand r` and `strandSucc r` of a cell diagram `D : Diagram n`, together with the mutually inverse raising and lowering crystal operators `kohnertRaise r` and `kohnertLower r` and the induced `r`-string decomposition.

**Main declarations**

- `KeyPolynomial.IsOpenCol`, `KeyPolynomial.IsCloseCol`, `KeyPolynomial.rPairingStep`, `KeyPolynomial.rPairingFold`, `KeyPolynomial.rBound`, `KeyPolynomial.rPairing`, `KeyPolynomial.unmatchedClose`, `KeyPolynomial.unmatchedOpen`: adjacent-row parenthesis matching.
- `KeyPolynomial.mem_unmatchedClose_isCloseCol`, `KeyPolynomial.mem_unmatchedOpen_isOpenCol`, `KeyPolynomial.unmatchedClose_lt_unmatchedOpen`, `KeyPolynomial.diagramRowWeight_add_length_unmatchedClose`: structural invariants and row-weight difference identity.
- `KeyPolynomial.not_isCloseCol_after_head_close`, `KeyPolynomial.not_isOpenCol_before_last_open`, `KeyPolynomial.not_isCloseCol_of_unmatchedClose_nil`: gap lemmas used for Kohnert placement closure.
- `KeyPolynomial.kohnertRaise`, `KeyPolynomial.kohnertLower`, `KeyPolynomial.kohnertRaiseIter`, `KeyPolynomial.kohnertLowerIter`, `KeyPolynomial.rStringHead`, `KeyPolynomial.rPairing_kohnertRaise`, `KeyPolynomial.rPairing_kohnertLower`, `KeyPolynomial.kohnertLower_kohnertRaise`, `KeyPolynomial.kohnertRaise_kohnertLower`, `KeyPolynomial.lengths_kohnertRaiseIter`, `KeyPolynomial.lengths_kohnertLowerIter`, `KeyPolynomial.kohnertLowerIter_kohnertRaiseIter`, `KeyPolynomial.kohnertRaiseIter_kohnertLowerIter`, `KeyPolynomial.unmatchedClose_rStringHead`, `KeyPolynomial.kohnertLowerIter_rStringHead`, `KeyPolynomial.rStringHead_kohnertLowerIter`, `KeyPolynomial.diagramRowWeight_kohnertLowerIter`: crystal operators, string-head navigation, and weight-shift formulas along `r`-strings.

**Sources**: [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Ion 2003](https://doi.org/10.1215/s0012-7094-03-11624-5), *Nonsymmetric Macdonald polynomials and Demazure characters*


### Placement Characterization of Kohnert Diagrams

`PaperLib.Combinatorics.KeyPolynomial.KohnertPlacement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/KohnertPlacement.lean) · 7 public theorems · 2 definitions · 587 lines

This module characterizes `kohnertDiagrams α` via valid Kohnert placements `P : Fin n → ℕ → Fin n`: a diagram `D : Diagram n` is Kohnert-reachable from `skylineDiagram α` if and only if there exists a map `P` sending each cell `(r, c)` with `c < α r` to a cell `(P r c, c) ∈ D`, bijectively onto `D` within each column, weakly below its original row (`P r c ≤ r`), and weakly decreasing along each original row (`P r (c + 1) ≤ P r c`).

**Main declarations**

- `KeyPolynomial.IsKohnertPlacement`, `KeyPolynomial.isKohnertPlacement_def`, `KeyPolynomial.IsKohnertPlacement.mono_le`, `KeyPolynomial.IsKohnertPlacement.eq_self_of_le`, `KeyPolynomial.isKohnertPlacement_skylineDiagram`: Kohnert placements and monotonicity.
- `KeyPolynomial.mem_kohnertDiagrams_iff_exists_placement`: characterization `D ∈ kohnertDiagrams α ↔ ∃ P, IsKohnertPlacement α D P`.
- `KeyPolynomial.isKohnertPlacement_of_swap_pair`, `KeyPolynomial.isKohnertPlacement_of_move_and_swap`: reusable placement-preserving transformations for crystal operators and adjacent row swaps.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Kohnert Tableaux and the Greedy Kohnert Labeling Bijection

`PaperLib.Combinatorics.KeyPolynomial.KohnertTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/KohnertTableau.lean) · 47 public theorems · 13 definitions · 1,463 lines

This module formalizes Assaf--Searles Kohnert tableaux of weak-composition content `α : Fin n → ℕ`, proves that the underlying cell diagram of every Kohnert tableau belongs to `kohnertDiagrams α`, constructs the right-to-left, bottom-to-top greedy Kohnert labeling algorithm `kohnertLabel α D`, and establishes that `kohnertLabel α` restricts to a bijection between `kohnertDiagrams α` and `KohnertTableau α`.

**Main declarations**

- `KeyPolynomial.KohnertTableau`, `KeyPolynomial.KohnertTableau.eq_of_label_eq`, `KeyPolynomial.instDecidableEqKohnertTableau`, `KeyPolynomial.skylineKohnertTableau`: Kohnert tableaux of content `α`, label extensionality, decidable equality, and the skyline Kohnert tableau.
- `KeyPolynomial.KohnertTableau.placement`, `KeyPolynomial.KohnertTableau.isKohnertPlacement_placement`, `KeyPolynomial.KohnertTableau.diagram_mem_kohnertDiagrams`, `KeyPolynomial.KohnertTableau.card_diagramColSet`, `KeyPolynomial.KohnertTableau.card_diagramColSet_filter_ge_le`, `KeyPolynomial.KohnertTableau.card_diagramColSet_succ_filter_gt_le`: canonical Kohnert placement of a Kohnert tableau, membership of its diagram in `kohnertDiagrams α`, and column-counting bounds above a row cutoff.
- `KeyPolynomial.kohnertLabelCandidates`, `KeyPolynomial.kohnertLabelCol`, `KeyPolynomial.kohnertLabelCol_sound`, `KeyPolynomial.kohnertLabel`, `KeyPolynomial.kohnertLabel_diagram_eq`, `KeyPolynomial.kohnertLabel_peel_col_zero`, `KeyPolynomial.kohnertLabelCol_eq_of_lt`: the greedy Kohnert labeling algorithm, soundness, column-peeling recurrence, and bottom-up prefix agreement.
- `KeyPolynomial.kohnertLabel_diagram`, `KeyPolynomial.KohnertTableau.diagram_injective`, `KeyPolynomial.isSome_kohnertLabel_iff`, `KeyPolynomial.kohnertDiagramsEquivKohnertTableaux`, `KeyPolynomial.kohnertLabelDiagrams`, `KeyPolynomial.instFintypeKohnertTableau`, `KeyPolynomial.kohnertDiagrams_finThree_zero_two_one`, `KeyPolynomial.card_kohnertTableau_finThree_zero_two_one`: uniqueness, termination characterization on `kohnertDiagrams α`, equivalence with `kohnertDiagrams α`, finite enumeration, and concrete benchmarks for `![0, 2, 1]`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Mason 2008](https://doi.org/10.1007/s10801-008-0133-4), *An explicit construction of type A Demazure atoms*


### Kohnert's Theorem for Key Polynomials

`PaperLib.Combinatorics.KeyPolynomial.KohnertTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/KohnertTheorem.lean) · 13 public theorems · 1 definitions · 369 lines

This module proves Kohnert's theorem: over every commutative ring `R` and for every weak composition `α : Fin n → ℕ`, the type-$A$ key polynomial `keyPolynomial R α` equals the Kohnert polynomial `kohnertPolynomial R α`, i.e., the generating function of Kohnert diagrams of `α` weighted by row weights.

**Main declarations**

- `KeyPolynomial.rString`, `KeyPolynomial.rString_def`, `KeyPolynomial.isobaricDemazure_compMonomial_head_eq_sum_rString`, `KeyPolynomial.isobaricDemazure_sum_rString`: `r`-string generating functions under `π_r`.
- `KeyPolynomial.isobaricDemazure_kohnertPolynomial_of_gt`, `KeyPolynomial.kohnertPolynomial_eq_isobaricDemazure_of_lt`: Demazure recursion for Kohnert polynomials.
- `KeyPolynomial.keyPolynomial_eq_kohnertPolynomial`, `KeyPolynomial.keyPolynomial_eq_sum_kohnertDiagrams`, `KeyPolynomial.coeff_keyPolynomial_eq_card_kohnertDiagrams`, `KeyPolynomial.isMultiplicityFree_keyPolynomial_of_injOn`, `KeyPolynomial.isMultiplicityFree_keyPolynomial_iff_injOn_kohnertDiagrams`: Kohnert's theorem and its coefficient and multiplicity-freeness corollaries.
- `KeyPolynomial.keyPolynomial_int_zero_one_two`, `KeyPolynomial.not_isMultiplicityFree_keyPolynomial_int_zero_one_two`, `KeyPolynomial.isMultiplicityFree_keyPolynomial_zmodTwo_zero_one_two`: concrete multiplicity and characteristic-sensitivity witnesses.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Ion 2003](https://doi.org/10.1215/s0012-7094-03-11624-5), *Nonsymmetric Macdonald polynomials and Demazure characters*


### Columnwise Gale Order and Right-to-Left Thread-Length Propagation

`PaperLib.Combinatorics.KeyPolynomial.KohnertThread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/KohnertThread.lean) · 16 public theorems · 4 definitions · 862 lines

Flags: 1 formalization caveat

This module establishes the inverse half of the Assaf--Searles combinatorial bijection between Kohnert diagrams and quasi-key tableaux via right-to-left thread-length propagation:

1. Every Kohnert diagram `D ∈ kohnertDiagrams α` satisfies the columnwise Gale dominance condition `ColGaleOrder D`.
2. Right-to-left propagation `threadLenAt D M c` (iterating `threadStep` from column `M` down to column `c`) is invariant under left-swaps along Kohnert steps, so `threadLenAt D (sup α) 0` belongs to `lswap α` for every `D ∈ kohnertDiagrams α`.
3. On any diagram `diagramOfTableau T` coming from a quasi-key tableau `T`, `threadLenAt` recovers the exact columnwise row-length assignment `tableauLenAt T`.

**Main declarations**

- `KeyPolynomial.ColGaleOrder`, `KeyPolynomial.colGaleOrder_skylineDiagram`, `KeyPolynomial.KohnertStep.colGaleOrder`, `KeyPolynomial.KohnertReach.colGaleOrder`: columnwise Gale invariant of Kohnert diagrams.
- `KeyPolynomial.threadLenAtAux`, `KeyPolynomial.threadLenAt`, `KeyPolynomial.threadLenAt_of_ge`, `KeyPolynomial.threadLenAt_step`, `KeyPolynomial.threadLenAt_spec`, `KeyPolynomial.threadLenAt_pos_iff`, `KeyPolynomial.threadLenAt_gt_of_pos`, `KeyPolynomial.threadLenAt_skylineDiagram`, `KeyPolynomial.KohnertStep.isLeftSwap_threadLenAt`, `KeyPolynomial.threadLenAt_mem_lswap`: right-to-left thread-length propagation and its left-swap invariance along Kohnert moves.
- `KeyPolynomial.tableauLenAt`, `KeyPolynomial.tableauLenAt_apply_entry`, `KeyPolynomial.tableauLenAt_eq_zero_of_notMem`, `KeyPolynomial.IsQuasiKeyTableau.col_strictMono_of_eq_len`, `KeyPolynomial.threadLenAt_diagramOfTableau`: recovery of tableau thread lengths from `diagramOfTableau T`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Composition Key Tableaux, Lascoux Tableau Sets, and Lascoux Polynomials

`PaperLib.Combinatorics.KeyPolynomial.Lascoux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/Lascoux.lean) · 35 public theorems · 18 definitions · 776 lines

This module builds on `PaperLib.Combinatorics.KeyPolynomial.ReverseTableau` to develop sorted partition shapes `KeyPolynomial.compShape`, key tableaux `KeyPolynomial.keyTableau`, computable finite sets of left-key-bounded tableaux `KeyPolynomial.rssytOfComp` and `KeyPolynomial.rsvtOfComp`, the tableau generating-function formulas for key polynomials (`KeyPolynomial.rssytKeyPolynomial`) and $\beta$-Grothendieck Lascoux polynomials (`KeyPolynomial.lascouxPolynomial`), specialization at $\beta = 0$, antitone evaluation, and concrete cardinality examples for $\alpha = (0, 2, 1)$.

**Main declarations**

- `KeyPolynomial.sortDesc`, `KeyPolynomial.compShape`, `KeyPolynomial.colLen_compShape`, `KeyPolynomial.card_compShape`: decreasing rearrangement of a weak composition `α : Fin n → ℕ` and its sorted Young diagram shape $\alpha^+$.
- `KeyPolynomial.keyTableau`, `KeyPolynomial.compWeight_keyTableau`, `KeyPolynomial.keyTableau_injective`, `KeyPolynomial.leftKey_keyTableau`, `KeyPolynomial.rssyt_leftKey_eq_keyTableau`, `KeyPolynomial.leftKey_eq_keyTableau`: the key tableau $\mathrm{key}(\alpha)$ and characterization of left keys as key tableaux.
- `KeyPolynomial.rssytOfComp`, `KeyPolynomial.rsvtOfComp`, `KeyPolynomial.mem_rssytOfComp_iff`, `KeyPolynomial.mem_rsvtOfComp_iff`, `KeyPolynomial.rssytOfComp_of_antitone`, `KeyPolynomial.rsvtOfComp_of_antitone`: computable finite sets of reverse semistandard and reverse set-valued tableaux bounded by $\mathrm{key}(\alpha)$ under the left-key order.
- `KeyPolynomial.rssytKeyPolynomial`, `KeyPolynomial.lascouxPolynomial`, `KeyPolynomial.lascouxPolynomial_zero`, `KeyPolynomial.lascouxPolynomial_of_antitone`, `KeyPolynomial.card_rssytOfComp_zero_two_one`, `KeyPolynomial.card_rsvtOfComp_zero_two_one`: tableau formulas for key and Lascoux polynomials, specialization at $\beta = 0$, antitone evaluation, and concrete cardinality examples for `![0, 2, 1]`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Buch 2002](https://doi.org/10.1007/bf02392644), *A Littlewood-Richardson rule for the K-theory of Grassmannians*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*; [Mason 2008](https://doi.org/10.1007/s10801-008-0133-4), *An explicit construction of type A Demazure atoms*


### Tableau Criterion for Left-Swaps and Flattening Fibers

`PaperLib.Combinatorics.KeyPolynomial.QuasiKeyBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/QuasiKeyBijection.lean) · 11 public theorems · 2 definitions · 730 lines

This module develops the left-swap and flattening-fiber infrastructure underlying the Assaf--Searles bijection between Kohnert diagrams and quasi-key tableaux over quasi-left-swaps: the tableau (Bruhat) criterion characterizing `IsLeftSwap α β` via prefix threshold counts `compGeCount α v m = |{i ≤ m | v ≤ α i}|`, injectivity of `flat` on `qlswap α`, and existence of a unique dominance-minimum in every nonempty flattening fiber of `lswap α`.

**Main declarations**

- `KeyPolynomial.compGeCount`, `KeyPolynomial.isLeftSwap_iff_compGeCount`: prefix threshold counts and the tableau criterion for left-swaps.
- `KeyPolynomial.nonzeroRows`, `KeyPolynomial.flat_eq_ofFn_orderEmb`, `KeyPolynomial.compDominates_iff_orderEmb_le_of_flat_eq`, `KeyPolynomial.flat_injOn_qlswap`, `KeyPolynomial.exists_mem_qlswap_of_mem_lswap`: flattening via nonzero row positions and existence of dominance-minimal quasi-left-swaps in every flattening fiber.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Haglund, Luoto, Mason & van Willigenburg 2009](https://doi.org/10.1016/j.jcta.2009.11.002), *Quasisymmetric Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Assaf--Searles Combinatorial Bijection and Quasi-Key Expansion

`PaperLib.Combinatorics.KeyPolynomial.QuasiKeyExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/QuasiKeyExpansion.lean) · 19 public theorems · 4 definitions · 974 lines

This module completes the Assaf--Searles combinatorial bijection between Kohnert diagrams and quasi-key tableaux over `qlswap α`, proving the quasi-key expansion of Kohnert polynomials: $$ \mathfrak{K}_\alpha(x_0, \dots, x_{n-1}) = \sum_{\beta \in \mathrm{qlswap}(\alpha)} \mathcal{Q}_\beta(x_0, \dots, x_{n-1}) $$ over every commutative semiring `R` and every weak composition `α : Fin n → ℕ`.

**Main declarations**

- `KeyPolynomial.reconstructShape`, `KeyPolynomial.reconstructFilling`: the inverse map sending every Kohnert diagram `D ∈ kohnertDiagrams α` to its unique quasi-left-swap shape `β ∈ qlswap α` and reconstructed skyline filling of shape `β`.
- `KeyPolynomial.isQuasiKeyTableau_reconstructFilling`: proof that the reconstructed filling satisfies all four Assaf--Searles axioms `(QK1)`--`(QK4)`.
- `KeyPolynomial.diagramOfTableau_reconstructFilling`, `KeyPolynomial.reconstructShape_diagramOfTableau`, `KeyPolynomial.reconstructFilling_diagramOfTableau`: two-sided inverse proofs between `diagramOfTableau` and `(reconstructShape, reconstructFilling)`.
- `KeyPolynomial.kohnertDiagramsEquivQuasiKeyTableaux`, `KeyPolynomial.diagramRowWeight_kohnertDiagramsEquivQuasiKeyTableaux`: explicit weight-preserving equivalence between Kohnert diagrams of `α` and quasi-key tableaux over `qlswap α`.
- `KeyPolynomial.kohnertPolynomial_eq_sum_qlswap_quasiKeyPolynomial`, `KeyPolynomial.card_kohnertDiagrams_eq_sum_qlswap_card_quasiKeyTableaux`: the polynomial expansion and cardinality identity.
- Concrete witnesses on `![0, 2, 1]`, `![0, 1]`, and `![1, 2]`.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Haglund, Luoto, Mason & van Willigenburg 2009](https://doi.org/10.1016/j.jcta.2009.11.002), *Quasisymmetric Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Quasi-Key Tableaux and Quasi-Key Polynomials

`PaperLib.Combinatorics.KeyPolynomial.QuasiKeyTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/QuasiKeyTableau.lean) · 52 public theorems · 9 definitions · 743 lines

This module develops Assaf--Searles quasi-key tableaux on skyline diagrams of weak compositions `α : Fin n → ℕ` and the associated quasi-key polynomials `quasiKeyPolynomial R α` in `MvPolynomial (Fin n) R`.

**Main declarations**

- `KeyPolynomial.SkylineFilling`, `KeyPolynomial.fillingWeight`, `KeyPolynomial.superFilling`: skyline fillings of shape `α`, entry-count weights, and the canonical super filling.
- `KeyPolynomial.sum_Iic_fillingWeight`, `KeyPolynomial.sum_fillingWeight`, `KeyPolynomial.fillingWeight_superFilling`, `KeyPolynomial.compDominates_fillingWeight_of_entry_le_row`, `KeyPolynomial.eq_superFilling_iff_fillingWeight_eq_of_entry_le_row`: prefix sums, total box count, weight of the super filling, dominance lower bound for row-bounded fillings, and uniqueness of the weight `α`.
- `KeyPolynomial.IsQuasiKeyTableau`, `KeyPolynomial.isQuasiKeyTableau_iff`, `KeyPolynomial.QuasiKeyTableau`, `KeyPolynomial.quasiKeyTableaux`, `KeyPolynomial.superQuasiKeyTableau`: the four quasi-key tableau axioms `(QK1)`--`(QK4)`, decidability, finite set of quasi-key tableaux, and the super quasi-key tableau.
- `KeyPolynomial.IsQuasiKeyTableau.firstCol_eq_row_of_pos`, `KeyPolynomial.IsQuasiKeyTableau.eq_row_of_forall_le_lt`, `KeyPolynomial.IsQuasiKeyTableau.eq_row_of_southwest_rect`, `KeyPolynomial.IsQuasiKeyTableau.eq_superFilling_of_antitone`, `KeyPolynomial.quasiKeyTableaux_of_antitone`: column, southwest-rectangle, and antitone rigidity theorems for quasi-key tableaux.
- `KeyPolynomial.quasiKeyPolynomial`, `KeyPolynomial.quasiKeyPolynomial_of_antitone`, `KeyPolynomial.quasiKeyPolynomial_zero`, `KeyPolynomial.isMultiplicityFree_quasiKeyPolynomial_of_antitone`, `KeyPolynomial.map_quasiKeyPolynomial`, `KeyPolynomial.coeff_quasiKeyPolynomial_eq_card`, `KeyPolynomial.coeff_quasiKeyPolynomial_self`, `KeyPolynomial.compDominates_of_mem_support_quasiKeyPolynomial`, `KeyPolynomial.sum_eq_of_mem_support_quasiKeyPolynomial`, `KeyPolynomial.isMultiplicityFree_quasiKeyPolynomial_of_injOn`, `KeyPolynomial.isMultiplicityFree_quasiKeyPolynomial_iff`: quasi-key polynomials, coefficients, dominance and degree of support exponents, and multiplicity-freeness criteria.

**Sources**: [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Haglund, Luoto, Mason & van Willigenburg 2009](https://doi.org/10.1016/j.jcta.2009.11.002), *Quasisymmetric Schur functions*; [Mason 2008](https://doi.org/10.1007/s10801-008-0133-4), *An explicit construction of type A Demazure atoms*


### Reverse Semistandard and Set-Valued Tableaux and Left Keys

`PaperLib.Combinatorics.KeyPolynomial.ReverseTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/ReverseTableau.lean) · 94 public theorems · 25 definitions · 1,284 lines

Flags: 1 formalization caveat

This module develops reverse semistandard Young tableaux (`KeyPolynomial.ReverseSemistandardTableau`), reverse set-valued tableaux (`KeyPolynomial.ReverseSetValuedTableau`), column-$0$ deletion (`YoungDiagram.shiftLeft`), and Willis's left-key operator via the column operation `KeyPolynomial.leftKeyStep` together with its exact equivalence with `KeyPolynomial.greedyMatch` under the Gale suffix-count condition.

**Main declarations**

- `YoungDiagram.shiftLeft`: column-$0$ deletion on Young diagrams.
- `KeyPolynomial.ReverseSemistandardTableau`, `KeyPolynomial.ReverseSemistandardTableau.colSet`, `KeyPolynomial.ReverseSemistandardTableau.descGet`, `KeyPolynomial.ReverseSemistandardTableau.ofColSets`, `KeyPolynomial.ReverseSemistandardTableau.weight`, `KeyPolynomial.ReverseSemistandardTableau.compWeight`, `KeyPolynomial.ReverseSemistandardTableau.shiftLeft`, `KeyPolynomial.ReverseSemistandardTableau.leftKey`: reverse semistandard Young tableaux, column sets, weights, column-$0$ deletion, and Willis's left key.
- `KeyPolynomial.ReverseSetValuedTableau`, `KeyPolynomial.ReverseSetValuedTableau.leadingTableau`, `KeyPolynomial.ReverseSemistandardTableau.toSetValued`, `KeyPolynomial.ReverseSetValuedTableau.weight`, `KeyPolynomial.ReverseSetValuedTableau.compWeight`, `KeyPolynomial.ReverseSetValuedTableau.excess`, `KeyPolynomial.ReverseSetValuedTableau.shiftLeft`, `KeyPolynomial.ReverseSetValuedTableau.leftKey`: reverse set-valued tableaux, leading tableaux, singleton embedding, weights, excess, and left keys.
- `KeyPolynomial.GaleNatLe`, `KeyPolynomial.leftKeyStep`, `KeyPolynomial.leftKeyStep_eq_greedyMatch`, `KeyPolynomial.greedyMatch_mono_left`, `KeyPolynomial.leftKeyStep_mono_right`: Gale order on `Finset ℕ`, Willis's column operation, and its greedy-matching bridge and monotonicity.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Buch 2002](https://doi.org/10.1007/bf02392644), *A Littlewood-Richardson rule for the K-theory of Grassmannians*; [Mason 2008](https://doi.org/10.1007/s10801-008-0133-4), *An explicit construction of type A Demazure atoms*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Top-Down Thread-Step Operator and Kohnert-Drop Monotonicity

`PaperLib.Combinatorics.KeyPolynomial.ThreadStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/ThreadStep.lean) · 19 public theorems · 3 definitions · 561 lines

This module defines the top-down level-by-level greedy thread-step operator `threadStep u S k`, establishes its support, value bounds, threshold splitting, and exact fiber decomposition, and proves that it preserves `GaleSetLe` and `IsLeftSwap` under Kohnert-type drops on `S`.

**Main declarations**

- `KeyPolynomial.IsLeftSwapOn`: left-swap chains supported on a subset `A ⊆ Fin n`.
- `KeyPolynomial.threadStepAux`, `KeyPolynomial.threadStep`, `KeyPolynomial.threadStep_def`: recursive top-down greedy matching by length level from column `k + 1` to column `k`.
- `KeyPolynomial.threadStepAux_eq_of_sup_le`, `KeyPolynomial.threadStepAux_eq_zero_of_notMem`, `KeyPolynomial.threadStepAux_bounds`, `KeyPolynomial.threadStepAux_congr_le`, `KeyPolynomial.threadStepAux_split_threshold`: structural properties of `threadStepAux`.
- `KeyPolynomial.threadStep_pos_iff`, `KeyPolynomial.threadStep_gt_iff`, `KeyPolynomial.threadStep_fiber`: support, upper-level, and exact fiber characterizations.
- `KeyPolynomial.isLeftSwap_threadStep_dropSet`: left-swap monotonicity and Gale preservation of `threadStep` under a Kohnert-type drop `r ↦ r'` on `S`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


### Left-Swap Monotonicity of the Thread-Step Operator

`PaperLib.Combinatorics.KeyPolynomial.ThreadStepSwap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/KeyPolynomial/ThreadStepSwap.lean) · 2 public theorems · 0 definitions · 734 lines

This module proves that the top-down thread-step operator `threadStep u S k` preserves left-swap order `IsLeftSwap u u'` whenever all positive entries of `u` exceed `k + 1` and the support of `u` satisfies `GaleSetLe` with `S`.

**Main declarations**

- `KeyPolynomial.isLeftSwap_threadStep_of_isLeftSwapStep`: single left-swap step monotonicity of `threadStep u S k` in `u`.
- `KeyPolynomial.isLeftSwap_threadStep`: full left-swap chain monotonicity of `threadStep u S k`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Luoto, Mykytiuk & van Willigenburg 2013](https://doi.org/10.1007/978-1-4614-7300-8), *An Introduction to Quasisymmetric Schur Functions*; [Assaf & Searles 2018](https://doi.org/10.1016/j.jcta.2018.01.001), *Kohnert tableaux and a lifting of quasi-Schur functions*; [Reiner & Shimozono 1995](https://doi.org/10.1016/0097-3165(95)90083-7), *Key polynomials and a flagged Littlewood—Richardson rule*


