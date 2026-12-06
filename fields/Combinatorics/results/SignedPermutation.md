# Signed Permutation

Area `PaperLib.Combinatorics.SignedPermutation` of DeepMind's PaperLib: 16 modules, 803 public theorems, 147 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 97 | Signed Permutations, Hyperoctahedral Group, and Reversal Distance |
| `ColoredEulerian` | 44 | `r`-Colored Permutations, Colored Eulerian Polynomials, and the Type-B Descent Bridge |
| `Coxeter` | 90 | Type-$B_n$ Coxeter Structure on Signed Permutations |
| `CoxeterD` | 73 | Type-$D_n$ Coxeter Structure on Even-Signed Permutations |
| `CoxeterSystem` | 27 | Type-$B_n$ Coxeter System, Word-Length Equivalence, and $B_2$ Benchmarks |
| `Descent` | 35 | Type-$B$ Coxeter Descents and Eulerian Numbers for Signed Permutations |
| `DoubleAlphabet` | 56 | Double-Alphabet Representation and Word Inversions for Signed Permutations |
| `Eulerian` | 8 | Triangular Recurrence and Positivity of Type-$B$ Eulerian Numbers |
| `EulerianPolynomial` | 31 | Type B Eulerian Numbers, Type B Eulerian Polynomials, and Real-Rootedness |
| `FlagMajor` | 54 | Flag-Major Index and Adin–Roichman Generators on Signed Permutations |
| `FlagMajorIndex` | 48 | Flag Generators, Unique Flag Factorization, and Flag Major Index |
| `Inversion` | 63 | Type-$B$ Inversion Tables, Backward Permutations, and Type-$B$ Mahonian Numbers |
| `NormalForm` | 37 | Type-$B_n$ Parabolic Subgroups, Normal Reduced Words, and Prefix Sign-Flips |
| `RootSystem` | 100 | Euclidean Reflection Representation and Type-$B_n$ Root System of Signed Permutations |
| `TypeD` | 33 | Even-Signed Permutations and the Type D Subgroup |
| `Worpitzky` | 7 | Brenti's Type-$B$ Worpitzky Identity |

### Signed Permutations, Hyperoctahedral Group, and Reversal Distance

`PaperLib.Combinatorics.SignedPermutation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/Basic.lean) · 97 public theorems · 12 definitions · 765 lines

This module develops the group theory and reversal combinatorics of signed permutations of `Fin n`, modeled via `SignedPerm n` as the hyperoctahedral group $B_n \cong C_2 \wr S_n$ (`Equiv.Perm (Fin n)` with coordinate signs `Fin n → Bool`). It defines interval reversals $\varrho_{i,j}$, reversal reachability, the unconditional $2n$ greedy sorting bound, and reversal distance $d_r$.

**Main declarations**

- `SignedPerm`, `SignedPerm.equivProd`, `SignedPerm.card_eq`, `SignedPerm.instGroup`, `SignedPerm.permHom`, `SignedPerm.signedVal`, `SignedPerm.IsNegative`: hyperoctahedral group, order `2 ^ n * n!`, signed values in `{±1, ..., ±n}`, and negativity predicate.
- `SignedPerm.revRangePerm`, `SignedPerm.signedRevRange`, `SignedPerm.reverseInterval`, `SignedPerm.reverseInterval_eq_mul_signedRevRange`: interval reversal $\varrho_{i,j}$, right-multiplication law, involution property, and `Fin.revPerm` bridge.
- `SignedPerm.IsReversalStep`, `SignedPerm.ReachableInSteps`, `SignedPerm.exists_reachableInSteps_one_le_two_mul`, `SignedPerm.exists_reachableInSteps_one`, `SignedPerm.reversalDist`: single-step reversal, $k$-step reachability, $2n$ sorting bound, reversal distance $d_r$, metric/inversion laws, and `SignedPerm 2` witnesses.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Bafna & Pevzner 1996](https://doi.org/10.1137/s0097539793250627), *Genome Rearrangements and Sorting by Reversals*; [Bader, Moret & Yan 2001](https://doi.org/10.1089/106652701753216503), *A Linear-Time Algorithm for Computing Inversion Distance between Signed Permutations with an Experimental Study*; [Kaplan, Shamir & Tarjan 2000](https://doi.org/10.1137/s0097539798334207), *A Faster and Simpler Algorithm for Sorting Signed Permutations by Reversals*


### `r`-Colored Permutations, Colored Eulerian Polynomials, and the Type-B Descent Bridge

`PaperLib.Combinatorics.SignedPermutation.ColoredEulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/ColoredEulerian.lean) · 44 public theorems · 19 definitions · 1,465 lines

This module develops the combinatorial theory of `r`-colored permutations (`Combinatorics.ColoredPerm`), Steingrímsson's linear order and descent statistic, the `r`-colored Eulerian numbers and polynomials (`Combinatorics.coloredEulerianNumber` and `Combinatorics.coloredEulerianPoly`), and the Type-B descent bridge for `SignedPerm`.

**Main declarations**

- `Combinatorics.ColoredPerm`, `Combinatorics.ColoredPerm.equivProd`, `Combinatorics.card_coloredPerm`: `r`-colored permutations and their enumeration `r ^ n * n!`.
- `Combinatorics.steingrimssonLt`, `Combinatorics.steingrimssonLt_def`, `Combinatorics.steingrimssonLt_iff`, `Combinatorics.instDecidableRelSteingrimssonLt`, `Combinatorics.steingrimssonLt_irrefl`, `Combinatorics.steingrimssonLt_trans`, `Combinatorics.steingrimssonLt_trichotomy`: Steingrímsson's strict linear order on `Fin n × Fin r`.
- `Combinatorics.ColoredPerm.letter`, `Combinatorics.ColoredPerm.IsDescentAt`, `Combinatorics.ColoredPerm.descentSet`, `Combinatorics.ColoredPerm.descentCount`, `Combinatorics.ColoredPerm.descentCount_le`: Steingrímsson descents on `ColoredPerm r n`.
- `Combinatorics.coloredEulerianNumber`, `Combinatorics.coloredEulerianNumber_zero_zero`, `Combinatorics.coloredEulerianNumber_eq_zero_of_lt`, `Combinatorics.sum_coloredEulerianNumber`, `Combinatorics.sum_coloredEulerianNumber_mul_choose`: `r`-colored Eulerian numbers and Stanley–Worpitzky identity.
- `Combinatorics.coloredEulerianPoly`, `Combinatorics.coeff_coloredEulerianPoly`, `Combinatorics.coloredEulerianPoly_zero`, `Combinatorics.one_sub_X_pow_mul_sum_mul_add_one_pow`, `Combinatorics.coloredEulerianPoly_succ`, `Combinatorics.coloredEulerianNumber_two`, `Combinatorics.coloredEulerianPoly_two`: `r`-colored Eulerian polynomials, generating series, differential recurrence, and `r = 2` bridge.
- `SignedPerm.IsDescentAt`, `SignedPerm.isDescentAt_iff_isRightDescent`, `SignedPerm.descentSet`, `SignedPerm.descentCount`, `SignedPerm.descentCount_le`, `SignedPerm.card_filter_descentCount_eq_eulerianNumberB`, `SignedPerm.card_filter_descentCount_eq_coloredEulerianNumber`: Type-B Coxeter descent statistic on `SignedPerm n` and its Eulerian enumeration.

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Steingrímsson 1994](https://doi.org/10.1006/eujc.1994.1021), *Permutation Statistics of Indexed Permutations*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*; [Chow & Gessel 2007](https://doi.org/10.1016/j.aam.2006.07.003), *On the descent numbers and major indices for the hyperoctahedral group*


### Type-$B_n$ Coxeter Structure on Signed Permutations

`PaperLib.Combinatorics.SignedPermutation.Coxeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/Coxeter.lean) · 90 public theorems · 9 definitions · 1,486 lines

This module equips the hyperoctahedral group `SignedPerm n` of signed permutations of `Fin n` with its canonical type-$B_n$ Coxeter group structure, constructed via the exchange condition (`CoxeterSystem.ofExchange`). It defines the sign-flip generators `SignedPerm.flipGen`, adjacent transposition generators `SignedPerm.swapGen`, and simple reflections `SignedPerm.coxeterSimple` and `SignedPerm.coxeterSimpleRev`, proves the Davies–Morris presentation relations, establishes the intrinsic type-$B$ inversion count `SignedPerm.invCount` and longest element `SignedPerm.longestElement`, and identifies the Coxeter length, right descents, and Poincaré polynomial degree of `SignedPerm n`.

**Main declarations**

- `SignedPerm.flipGen`, `SignedPerm.swapGen`, `SignedPerm.coxeterSimpleRev`, `SignedPerm.coxeterSimple`: sign-flip generators, adjacent swaps, reversed simple reflections (with `0 ↦ flipGen 0`, `k + 1 ↦ swapGen k`), and Mathlib-indexed simple reflections matching `CoxeterMatrix.B n`.
- `SignedPerm.flipGen_mul_self`, `SignedPerm.flipGen_comm`, `SignedPerm.swapGen_mul_self`, `SignedPerm.swapGen_braid`, `SignedPerm.swapGen_comm`, `SignedPerm.swapGen_conj_flipGen`, `SignedPerm.swapGen_mul_flipGen_comm`, `SignedPerm.flipGen_zero_mul_swapGen_zero_pow_four`, `SignedPerm.orderOf_coxeterSimple_mul_coxeterSimple`: Davies–Morris presentation relations and Coxeter matrix orders.
- `SignedPerm.invCount`, `SignedPerm.invCount_eq_card_inversions_add_sum_natAbs`, `SignedPerm.invCount_mul_flipGen_zero`, `SignedPerm.invCount_mul_swapGen`, `SignedPerm.invCount_le_sq`: intrinsic type-$B$ inversion count and generator step laws.
- `SignedPerm.longestElement`, `SignedPerm.invCount_longestElement`, `SignedPerm.invCount_longestElement_mul`, `SignedPerm.eq_longestElement_of_invCount_eq_sq`: the longest element $-I \in B_n$ of length $n^2$.
- `SignedPerm.coxeterSystem`, `SignedPerm.coxeterSystemRev`, `SignedPerm.coxeterSystem_simple`, `SignedPerm.coxeterSystemRev_simple`, `SignedPerm.isRightDescent_coxeterSystemRev_zero_iff`, `SignedPerm.isRightDescent_coxeterSystemRev_succ_iff`, `SignedPerm.coxeterSystem_length_eq_invCount`, `SignedPerm.coxeterSystemRev_length_eq_invCount`, `SignedPerm.natDegree_poincarePolynomial_coxeterSystem`, `SignedPerm.leadingCoeff_poincarePolynomial_coxeterSystem`: type-$B_n$ Coxeter systems on `SignedPerm n`, descent characterizations, length formula, Poincaré polynomial degree, and concrete witnesses on `SignedPerm 2` and `SignedPerm 3`.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*; [Adin & Roichman 2001](https://doi.org/10.1006/eujc.2000.0469), *The Flag Major Index and Group Actions on Polynomial Rings*


### Type-$D_n$ Coxeter Structure on Even-Signed Permutations

`PaperLib.Combinatorics.SignedPermutation.CoxeterD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/CoxeterD.lean) · 73 public theorems · 9 definitions · 1,455 lines

This module equips the even-signed hyperoctahedral subgroup `SignedPerm.typeDSubgroup n` ($D_n \trianglelefteq B_n$) for `2 ≤ n` with its canonical type-$D_n$ Coxeter group structure over `(TauCeti.DynkinType.D n).coxeterMatrix`, constructed via Bourbaki's exchange condition (`CoxeterSystem.ofExchange`).

**Main declarations**

- `SignedPerm.forkGen`, `SignedPerm.forkGen_eq_swapGen_mul_flipGen_mul_flipGen`, `SignedPerm.forkGen_mem_typeDSubgroup`, `SignedPerm.swapGen_mem_typeDSubgroup`: the fork reflection $\varrho_{0,1} = s_0 t_0 t_1 \in D_n$ swapping and negating the first two coordinates, together with `typeDSubgroup` membership of `forkGen` and `swapGen`.
- `SignedPerm.typeDSimpleRev`, `SignedPerm.typeDSimple`, `SignedPerm.orderOf_typeDSimpleRev_mul_typeDSimpleRev`, `SignedPerm.orderOf_typeDSimple_mul_typeDSimple`: reversed-index simple reflections (`0 ↦ forkGen`, `k + 1 ↦ swapGen k`) and Bourbaki-indexed simple reflections in `typeDSubgroup n` (`2 ≤ n`), with exact pairwise product orders matching `(TauCeti.DynkinType.D n).coxeterMatrix`.
- `SignedPerm.invCountD`, `SignedPerm.invCount_eq_invCountD_add_negCount`, `SignedPerm.invCountD_eq_card_inversions_add_sum_perm_val`, `SignedPerm.invCountD_eq_zero_iff_of_mem_typeDSubgroup`, `SignedPerm.invCountD_mul_swapGen`, `SignedPerm.invCountD_mul_forkGen`, `SignedPerm.invCountD_le`: intrinsic type-$D$ inversion count, relation to `invCount` and `negCount`, generator step laws, and $n(n - 1)$ upper bound.
- `SignedPerm.typeDLongestElement`, `SignedPerm.invCountD_typeDLongestElement`, `SignedPerm.eq_typeDLongestElement_of_invCountD_eq`: longest element of `typeDSubgroup n` (`2 ≤ n`), equal to $-I$ for even $n$ and $-I \cdot t_0$ for odd $n$, of length $n(n - 1)$.
- `SignedPerm.typeDCoxeterSystem`, `SignedPerm.typeDCoxeterSystemRev`, `SignedPerm.typeDCoxeterSystem_length_eq_invCountD`, `SignedPerm.typeDCoxeterSystemRev_length_eq_invCountD`, `SignedPerm.isRightDescent_typeDCoxeterSystemRev_zero_iff`, `SignedPerm.isRightDescent_typeDCoxeterSystemRev_succ_iff`, `SignedPerm.natDegree_poincarePolynomial_typeDCoxeterSystem`, `SignedPerm.leadingCoeff_poincarePolynomial_typeDCoxeterSystem`, `SignedPerm.isEmpty_coxeterSystem_typeDSubgroup_one`: type-$D_n$ Coxeter systems for `2 ≤ n`, length and right-descent characterizations, Poincaré polynomial degree and monicity, boundary non-existence at `n = 1`, and concrete witnesses on `typeDSubgroup 3` and `typeDSubgroup 4`.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1059), *Signed Permutation Statistics and Cycle Type*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*


### Type-$B_n$ Coxeter System, Word-Length Equivalence, and $B_2$ Benchmarks

`PaperLib.Combinatorics.SignedPermutation.CoxeterSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/CoxeterSystem.lean) · 27 public theorems · 14 definitions · 938 lines

This module equips the hyperoctahedral group `SignedPerm n` ($B_n \cong C_2 \wr S_n$) with its canonical Mathlib `CoxeterSystem` structure of type $B_n$, proves the group isomorphism between the abstract presented Coxeter group `(coxeterMatrixB n).Group` and `SignedPerm n`, establishes equality between Coxeter word length `(coxeterSystemB n).length` and Euclidean root-inversion length `rootLength`, and verifies the complete $B_2$ table of root lengths, flag descents, negative counts, and Adin–Roichman flag-major indices.

**Main declarations**

- `SignedPerm.coxeterMatrixB`, `SignedPerm.coxeterMatrixB_apply`, `SignedPerm.coxeterMatrixB_eq_reindex_B`: type-$B_n$ Coxeter matrix indexed by canonical simple generators `0 ↦ t_0`, `i + 1 ↦ s_i`, and reindexing bridge via `Fin.revPerm` to `CoxeterMatrix.B n`.
- `SignedPerm.isLiftable_simpleGen`, `SignedPerm.orderOf_simpleGen_mul`, `SignedPerm.liftSimpleGen`, `SignedPerm.liftSimpleGen_bijective`, `SignedPerm.coxeterGroupEquiv`: Coxeter relations, exact pairwise product orders, and canonical group isomorphism `(coxeterMatrixB n).Group ≃* SignedPerm n`.
- `SignedPerm.coxeterSystemB`, `SignedPerm.coxeterSystemB_simple`, `SignedPerm.coxeterSystemMathlibB`, `SignedPerm.instIsCoxeterGroup`: canonical `CoxeterSystem` structures and `IsCoxeterGroup` instance on `SignedPerm n`.
- `SignedPerm.coxeterSystemB_wordProd`, `SignedPerm.coxeterSystemB_length_eq_rootLength`, `SignedPerm.coxeterSystemB_isReduced_iff`, `SignedPerm.coxeterSystemB_isRightDescent_iff`, `SignedPerm.coxeterSystemB_length_longestElem`, `SignedPerm.coxeterSystemB_length_mul_longestElem_add`, `SignedPerm.coxeterSystemB_length_le_sq`, `SignedPerm.coxeterSystemB_length_eq_sq_iff`: equality $\ell_S(w) = L(w)$, reduced words, right descents, and longest-element Coxeter length laws.
- `SignedPerm.ofFlagExponentsTwo`, `SignedPerm.b2_coxeter_and_flagGen_relations`, `SignedPerm.b2_all_elements_table`, `SignedPerm.sum_pow_flagMajorIndex_finTwo`: complete $B_2$ benchmark verification across all eight elements and the $B_2$ Mahonian polynomial identity.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*


### Type-$B$ Coxeter Descents and Eulerian Numbers for Signed Permutations

`PaperLib.Combinatorics.SignedPermutation.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/Descent.lean) · 35 public theorems · 6 definitions · 309 lines

This module defines type-$B$ Coxeter descents for signed permutations `SignedPerm n` (elements of the hyperoctahedral group $B_n \cong C_2 \wr S_n$), the global sign-flip involution `negAll` complementing the descent set, and the type-$B$ Eulerian numbers $E^B_{n, k}$ (OEIS A060187), together with their boundary values, row sum $2^n n!$, and palindromic symmetry.

**Main declarations**

- `SignedPerm.valZero`: extended signed value sequence $v_0(\pi) = 0$ and $v_{j+1}(\pi) = \pi(j) \in \{\pm 1, \dots, \pm n\}$ for $j \in \mathrm{Fin}\, n$.
- `SignedPerm.IsTypeBDescent`, `SignedPerm.typeBDescentSet`, `SignedPerm.typeBDes`: Coxeter type-$B$ descent predicate, descent set in `Fin n`, and descent count $\mathrm{des}_B(\pi) \in \{0, \dots, n\}$.
- `SignedPerm.negAll`, `SignedPerm.typeBDescentSet_negAll`, `SignedPerm.typeBDes_negAll`: global coordinate sign-flip involution complementing the type-$B$ descent set and sending $\mathrm{des}_B(\pi)$ to $n - \mathrm{des}_B(\pi)$.
- `SignedPerm.eulerianB`: the type-$B$ Eulerian number $E^B_{n, k}$, defined as the cardinality of `{a : SignedPerm n | a.typeBDes = k}`.
- `SignedPerm.eulerianB_zero_zero`, `SignedPerm.eulerianB_zero_succ`, `SignedPerm.eulerianB_eq_zero_of_lt`, `SignedPerm.sum_eulerianB`, `SignedPerm.eulerianB_symm`: base row $n = 0$, vanishing for $k > n$, row sum $2^n n!$, palindromic symmetry $E^B_{n, n - k} = E^B_{n, k}$, and small explicit examples on `SignedPerm 2`.

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*; [Chow & Gessel 2007](https://doi.org/10.1016/j.aam.2006.07.003), *On the descent numbers and major indices for the hyperoctahedral group*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*


### Double-Alphabet Representation and Word Inversions for Signed Permutations

`PaperLib.Combinatorics.SignedPermutation.DoubleAlphabet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/DoubleAlphabet.lean) · 56 public theorems · 10 definitions · 1,085 lines

This module develops the centrosymmetric double-alphabet representation `SignedPerm.toPermDouble n : SignedPerm n →* Equiv.Perm (Fin (2 * n))` on the signed alphabet `{-n, ..., -1, +1, ..., +n} ≃ Fin (2 * n)`, together with type-$B$ reflections, double-alphabet word inversions, descent and length characterizations, and the longest element bridge for `SignedPerm.coxeterSystem n`.

**Main declarations**

- `SignedPerm.posIdx`, `SignedPerm.negIdx`, `SignedPerm.posIdx_def`, `SignedPerm.negIdx_def`, `SignedPerm.val_posIdx`, `SignedPerm.val_negIdx`, `SignedPerm.rev_posIdx`, `SignedPerm.rev_negIdx`, `SignedPerm.negIdx_lt_posIdx`, `SignedPerm.posIdx_ne_negIdx`, `SignedPerm.negIdx_ne_posIdx`, `SignedPerm.posIdx_lt_posIdx_iff`, `SignedPerm.negIdx_lt_negIdx_iff`, `SignedPerm.posIdx_inj`, `SignedPerm.negIdx_inj`, `SignedPerm.posIdx_injective`, `SignedPerm.negIdx_injective`, `SignedPerm.rev_ne_self`, `SignedPerm.eq_posIdx_or_negIdx`: double-alphabet indices `posIdx` (`+(j + 1)`) and `negIdx` (`-(j + 1)`) in `Fin (2 * n)` and their order/involution identities under `Fin.rev`.
- `SignedPerm.toPermDouble`, `SignedPerm.toPermDouble_posIdx`, `SignedPerm.toPermDouble_negIdx`, `SignedPerm.toPermDouble_rev`, `SignedPerm.toPermDouble_injective`, `SignedPerm.ofPermDouble`, `SignedPerm.ofPermDouble_def`, `SignedPerm.toPermDouble_ofPermDouble`, `SignedPerm.ofPermDouble_toPermDouble`, `SignedPerm.mem_range_toPermDouble_iff`, `SignedPerm.toPermDouble_posIdx_lt_iff`, `SignedPerm.val_toPermDouble_posIdx_lt_iff`, `SignedPerm.toPermDouble_coxeterSimple`: centrosymmetric embedding into `Equiv.Perm (Fin (2 * n))`, inverse construction on `Fin.rev`-commuting permutations, and compatibility with `signedVal` and `coxeterSimple`.
- `SignedPerm.typeBReflection`, `SignedPerm.typeBReflection_def`, `SignedPerm.toPermDouble_typeBReflection_of_eq_rev`, `SignedPerm.toPermDouble_typeBReflection_of_ne_rev`, `SignedPerm.typeBReflection_mul_self`, `SignedPerm.typeBReflection_rev_eq`, `SignedPerm.typeBReflection_eq_iff`, `SignedPerm.isReflection_typeBReflection`, `SignedPerm.isReflection_iff_exists_typeBReflection`: type-$B$ reflections parameterized by pairs `a < b` in `Fin (2 * n)`.
- `SignedPerm.wordInvs`, `SignedPerm.wordInvs_def`, `SignedPerm.mem_wordInvs`, `SignedPerm.wordInvs_one`, `SignedPerm.typeBReflection_mem_leftInversions_iff`, `SignedPerm.bipartition_iff_wordInvs`: double-alphabet word inversion sets, left reflection inversions of `SignedPerm.coxeterSystem n`, and bipartition equivalence.
- `SignedPerm.isRightDescent_coxeterSystem_last_iff_toPermDouble`, `SignedPerm.isRightDescent_coxeterSystem_last_iff_signedVal`, `SignedPerm.isRightDescent_coxeterSystem_last_iff`, `SignedPerm.isRightDescent_coxeterSystem_lt_iff`, `SignedPerm.isRightDescent_coxeterSystem_lt_iff_signedVal`, `SignedPerm.isLeftDescent_coxeterSystem_last_iff_toPermDouble`, `SignedPerm.isLeftDescent_coxeterSystem_last_iff`, `SignedPerm.isLeftDescent_coxeterSystem_lt_iff`, `SignedPerm.coxeterSystem_length_eq_card_doubleAlphabet`, `SignedPerm.toPermDouble_longestElement`, `SignedPerm.toPermDouble_mul_longestElement`, `SignedPerm.isLongest_longestElement`, `SignedPerm.coxeterSystem_longestElement_eq`: descent, length, and longest-element bridges for `SignedPerm.coxeterSystem n`.
- `SignedPerm.exists_doubleAlphabet_witness_finTwo`, `SignedPerm.exists_doubleAlphabet_witness_finThree`: concrete double-alphabet witnesses on `SignedPerm 2` and `SignedPerm 3`.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1059), *Signed Permutation Statistics and Cycle Type*; [Steingrímsson 1994](https://doi.org/10.1006/eujc.1994.1021), *Permutation Statistics of Indexed Permutations*


### Triangular Recurrence and Positivity of Type-$B$ Eulerian Numbers

`PaperLib.Combinatorics.SignedPermutation.Eulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/Eulerian.lean) · 8 public theorems · 2 definitions · 623 lines

This module establishes the insertion bijection $B_n \times \mathrm{Fin}(n + 1) \times \mathrm{Bool} \xrightarrow{\sim} B_{n+1}$ inserting the signed entry $\pm(n + 1)$ at an arbitrary position, determines the exact shift of the Coxeter type-$B$ descent statistic $\mathrm{des}_B$ under signed insertion, and deduces the boundary identities $E^B_{n, 0} = 1$, $E^B_{n, n} = 1$, the triangular recurrence \[ E^B_{n+1, k+1} = (2k + 3) E^B_{n, k+1} + (2(n - k) + 1) E^B_{n, k}, \] and strict positivity $E^B_{n, k} > 0$ for all $0 \le k \le n$.

**Main declarations**

- `SignedPerm.eulerianB_zero_right`, `SignedPerm.eulerianB_self`: outer boundary values $E^B_{n, 0} = 1$ and $E^B_{n, n} = 1$ for all $n \in \mathbb{N}$.
- `SignedPerm.eulerianB_succ_succ`: the type-$B$ Eulerian triangular recurrence $E^B_{n+1, k+1} = (2k + 3) E^B_{n, k+1} + (2(n - k) + 1) E^B_{n, k}$.
- `SignedPerm.eulerianB_one_one`, `SignedPerm.eulerianB_two_one`: concrete small-row evaluations $E^B_{1, 1} = 1$ and $E^B_{2, 1} = 6$.
- `SignedPerm.eulerianB_pos_of_le`, `SignedPerm.eulerianB_pos_iff`, `SignedPerm.eulerianB_eq_zero_iff`: strict positivity $0 < E^B_{n, k}$ for $k \le n$ and exact support characterization of the type-$B$ Eulerian triangle.

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*; [Chow & Gessel 2007](https://doi.org/10.1016/j.aam.2006.07.003), *On the descent numbers and major indices for the hyperoctahedral group*; [Steingrímsson 1994](https://doi.org/10.1006/eujc.1994.1021), *Permutation Statistics of Indexed Permutations*


### Type B Eulerian Numbers, Type B Eulerian Polynomials, and Real-Rootedness

`PaperLib.Combinatorics.SignedPermutation.EulerianPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/EulerianPolynomial.lean) · 31 public theorems · 3 definitions · 1,080 lines

This module develops the Type B Eulerian numbers $B(m, k)$ and Type B Eulerian polynomials $B_m(X) = \sum_{k = 0}^m B(m, k) X^k \in R[X]$ introduced by Brenti (*$q$-Eulerian polynomials arising from Coxeter groups*, European J. Combin. 15, 1994, 417–441) and further studied by Chen, Tang, and Zhao (*Derangement polynomials and excedances of type B*, Electron. J. Combin. 16, 2009, #R15).

**Main declarations**

- `Nat.eulerianNumberB`, `Nat.eulerianNumberB_def`, `Nat.eulerianNumberB_zero_zero`, `Nat.eulerianNumberB_zero_succ`, `Nat.eulerianNumberB_succ_zero`, `Nat.eulerianNumberB_zero_right`, `Nat.eulerianNumberB_succ_succ`, `Nat.eulerianNumberB_eq_zero_of_lt`, `Nat.eulerianNumberB_self`, `Nat.eulerianNumberB_pos`, `Nat.eulerianNumberB_rev`, `Nat.sum_eulerianNumberB`: recursive definition and combinatorial identities for Type B Eulerian numbers $B(m, k)$.
- `Polynomial.eulerianPolyB`, `Polynomial.eulerianPolyB_def`, `Polynomial.coeff_eulerianPolyB`, `Polynomial.eulerianPolyB_zero`, `Polynomial.eulerianPolyB_one`, `Polynomial.eulerianPolyB_two`, `Polynomial.map_eulerianPolyB`, `Polynomial.natDegree_eulerianPolyB_le`, `Polynomial.natDegree_eulerianPolyB`, `Polynomial.leadingCoeff_eulerianPolyB`, `Polynomial.monic_eulerianPolyB`, `Polynomial.eval_zero_eulerianPolyB`, `Polynomial.eval_one_eulerianPolyB`, `Polynomial.isSelfReciprocal_eulerianPolyB`, `Polynomial.eval_neg_one_eulerianPolyB_of_odd`, `Polynomial.eval_eulerianPolyB_pos`: univariate Type B Eulerian polynomials $B_m(X) \in R[X]$, low-degree expansions, degree and monicity, palindromic self-reciprocity, vanishing at $-1$ for odd $m$, and positivity on $[0, \infty)$.
- `Polynomial.eulerianPolyB_succ`, `Polynomial.eulerianPolyB_eq_two_pow_smul_parametrizedEulerianPoly`, `PowerSeries.one_sub_X_pow_mul_sum_two_mul_add_one_pow`: differential recurrence, scaling identity $B_m(X) = 2^m A_m^{1/2}(X)$, and formal power series generating function for odd-integer powers.
- `Polynomial.exists_strictMono_roots_eulerianPolyB`, `Polynomial.splits_eulerianPolyB_real`: real-rootedness of $B_m(X)$ on $(-\infty, 0)$ with $m$ strictly increasing negative roots, complete linear factorization, and middle root $-1$ when $m = 2n + 1$.

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*; [Chow & Gessel 2007](https://doi.org/10.1016/j.aam.2006.07.003), *On the descent numbers and major indices for the hyperoctahedral group*; [Steingrímsson 1994](https://doi.org/10.1006/eujc.1994.1021), *Permutation Statistics of Indexed Permutations*


### Flag-Major Index and Adin–Roichman Generators on Signed Permutations

`PaperLib.Combinatorics.SignedPermutation.FlagMajor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/FlagMajor.lean) · 54 public theorems · 7 definitions · 821 lines

This module develops the Adin–Roichman generating family $\{\gamma_0, \dots, \gamma_{n-1}\}$ on the hyperoctahedral group `SignedPerm n` ($B_n$), the canonical embedding `SignedPerm n →* SignedPerm (n + 1)`, the unique normal-form bijection `SignedPerm.gammaFactEquiv` from `∀ i : Fin n, Fin (2 * i.val + 2)` to `SignedPerm n`, the flag-major index `SignedPerm.flagMajor`, and the Mahonian generating function identity $$\sum_{w \in B_n} q^{\mathrm{fmaj}(w)} = \prod_{i=1}^n \sum_{j=0}^{2i-1} q^j.$$

**Main declarations**

- `SignedPerm.gammaGenPerm`, `SignedPerm.gammaGen`: the Adin–Roichman generator $\gamma_i = s_i \cdots s_1 t_1$ in 0-based coordinates on `Fin n`, together with its order law `(gammaGen i) ^ (2 * i.val + 2) = 1` (`SignedPerm.gammaGen_pow_order`).
- `SignedPerm.embedSucc`: the canonical injective group homomorphism `SignedPerm n →* SignedPerm (n + 1)` fixing `Fin.last n` positively.
- `SignedPerm.gammaWordProd`, `SignedPerm.gammaWordProd_eq_list_prod`, `SignedPerm.gammaWordProd_injective`, `SignedPerm.gammaFactEquiv`: the Adin–Roichman factorial normal form $w = \gamma_{n-1}^{k_{n-1}} \cdots \gamma_0^{k_0}$ and its bijection with `SignedPerm n`.
- `SignedPerm.flagMajor`, `SignedPerm.flagMajor_le_sq`, `SignedPerm.sum_pow_flagMajor`: definition of the flag-major index, the sharp $n^2$ upper bound, the Mahonian product formula over any `[CommSemiring R]`, and concrete witnesses on `SignedPerm 2` and `SignedPerm 3`.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Adin & Roichman 2001](https://doi.org/10.1006/eujc.2000.0469), *The Flag Major Index and Group Actions on Polynomial Rings*; [Adin, Brenti & Roichman 2001](https://doi.org/10.1006/aama.2001.0731), *Descent Numbers and Major Indices for the Hyperoctahedral Group*; [Chow & Gessel 2007](https://doi.org/10.1016/j.aam.2006.07.003), *On the descent numbers and major indices for the hyperoctahedral group*


### Flag Generators, Unique Flag Factorization, and Flag Major Index

`PaperLib.Combinatorics.SignedPermutation.FlagMajorIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/FlagMajorIndex.lean) · 48 public theorems · 15 definitions · 946 lines

This module develops the flag-generator presentation and flag major index of the hyperoctahedral group `SignedPerm n` ($B_n \cong C_2 \wr S_n$), following R. M. Adin and Y. Roichman, *The flag major index and group actions on polynomial rings*, European J. Combin. 22 (2001), no. 4, 431–446.

**Main declarations**

- `SignedPerm.flagGenPerm`, `SignedPerm.flagGen`, `SignedPerm.signedVal_flagGen`, `SignedPerm.flagGen_fixes_gt`, `SignedPerm.signedVal_flagGen_pow_self_of_le`, `SignedPerm.signedVal_flagGen_pow_self_of_gt`, `SignedPerm.flagGen_pow_two_mul_add_one`, `SignedPerm.orderOf_flagGen`: flag generators $\sigma_i = s_{i-1} \cdots s_0 t_0$, power action on signed values, and element order $2(i + 1)$.
- `SignedPerm.embedCastSucc`, `SignedPerm.embedCastSucc_flagGen`, `SignedPerm.ofFlagExponents`, `SignedPerm.ofFlagExponents_eq_listProd`, `SignedPerm.ofFlagExponents_bijective`, `SignedPerm.flagExponentsEquiv`, `SignedPerm.closure_range_flagGen`: canonical embedding $B_m \hookrightarrow B_{m+1}$, unique flag-exponent factorization, and generation of $B_n$.
- `SignedPerm.flagMajorIndex`, `SignedPerm.adinRoichmanLt`, `SignedPerm.flagDescentSet`, `SignedPerm.flagPermMajorIndex`, `SignedPerm.flagMajorIndex_eq_two_mul_add_negCount`, `SignedPerm.sum_pow_flagMajorIndex`: flag major index, Adin–Roichman descent combinatorial formula, and Mahonian $q$-enumeration.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Adin & Roichman 2001](https://doi.org/10.1006/eujc.2000.0469), *The Flag Major Index and Group Actions on Polynomial Rings*; [Adin, Brenti & Roichman 2001](https://doi.org/10.1006/aama.2001.0731), *Descent Numbers and Major Indices for the Hyperoctahedral Group*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*


### Type-$B$ Inversion Tables, Backward Permutations, and Type-$B$ Mahonian Numbers

`PaperLib.Combinatorics.SignedPermutation.Inversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/Inversion.lean) · 63 public theorems · 12 definitions · 1,188 lines

This module develops the type-$B$ inversion table `SignedPerm.invEntry` on `SignedPerm n`, proves Arslan's coordinatewise inversion-table formula and the bijection `SignedPerm.invTableEquiv` onto sub-factorial tables `SignedPerm.BoundedInvTable n`, derives the Mahonian generating-function product identity for `SignedPerm.invCount` and the Coxeter Poincaré polynomial of `SignedPerm n`, and establishes equidistribution with `SignedPerm.flagMajor` together with the connection between `SignedPerm.gammaGen` and the Coxeter generators `SignedPerm.flipGen` and `SignedPerm.swapGen`.

**Main declarations**

- `SignedPerm.invAtPos`, `SignedPerm.invEntry`, `SignedPerm.invEntry_def`, `SignedPerm.sum_invEntry_eq_invCount`, `SignedPerm.invEntry_eq`, `SignedPerm.invEntry_eq_of_isNegative`, `SignedPerm.invEntry_eq_of_not_isNegative`, `SignedPerm.invEntry_lt`, `SignedPerm.BoundedInvTable`, `SignedPerm.invTableEquiv`, `SignedPerm.invTableEquiv_apply_val`, `SignedPerm.sum_invTableEquiv_eq_invCount`: type-$B$ inversion table, Arslan's formula, and bijection with bounded inversion tables.
- `SignedPerm.sum_pow_invCount`, `SignedPerm.poincarePolynomial_coxeterSystem`, `SignedPerm.poincarePolynomial_coxeterSystemRev_eq_prod`, `SignedPerm.sum_pow_invCount_eq_sum_pow_flagMajor`, `SignedPerm.card_filter_invCount_eq_card_filter_flagMajor`, `SignedPerm.gammaGen_zero_eq_flipGen`, `SignedPerm.gammaGen_succ_eq_swapGen_mul`: Mahonian generating polynomial, type-$B_n$ Poincaré polynomial product formula, flag-major equidistribution, and Adin–Roichman generator decomposition.
- `SignedPerm.backward`, `SignedPerm.backward_def`, `SignedPerm.backward_perm`, `SignedPerm.backward_sign`, `SignedPerm.signedVal_backward`, `SignedPerm.backward_backward`, `SignedPerm.invCount_add_invCount_backward`: backward permutation involution and inversion complementarity identity.
- `SignedPerm.insertLast`, `SignedPerm.insertLastEquiv`, `SignedPerm.invCount_insertLast`: last-coordinate fiber decomposition and inversion insertion formula.
- `Nat.mahonianB`, `Nat.mahonianB_def`, `Nat.mahonianB_eq_card_boundedInvTable`, `Nat.mahonianB_eq_card_filter_flagMajor`, `Nat.mahonianB_zero_zero`, `Nat.mahonianB_zero_succ`, `Nat.mahonianB_zero_right`, `Nat.mahonianB_sq`, `SignedPerm.exists_invCount_eq`, `Nat.mahonianB_eq_zero_of_lt`, `Nat.mahonianB_pos_of_le_sq`, `Nat.mahonianB_sub`, `Nat.mahonianB_one_zero`, `Nat.mahonianB_one_one`, `Nat.sum_mahonianB_mul_pow_eq_prod`, `Nat.sum_mahonianB_eq`, `Nat.mahonianB_succ_rec`, `Nat.mahonianB_Icc_rec`, `Nat.mahonianB_Icc_rec_int`: type-$B$ Mahonian numbers $i_B(n, k)$ and their properties.
- `Nat.totalSignedPermInversions`, `Nat.totalSignedPermInversions_def`, `Nat.totalSignedPermInversions_zero`, `Nat.totalSignedPermInversions_one`, `Nat.totalSignedPermInversions_eq`, `Nat.totalSignedPermInversions_succ_rec`, `Nat.totalSignedPermInversions_eq_sum_mahonianB`: total inversion count $\mathcal{B}_n$ across `SignedPerm n`, together with concrete witnesses on `SignedPerm 2` and `SignedPerm 3`.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1059), *Signed Permutation Statistics and Cycle Type*; [Adin & Roichman 2001](https://doi.org/10.1006/eujc.2000.0469), *The Flag Major Index and Group Actions on Polynomial Rings*


### Type-$B_n$ Parabolic Subgroups, Normal Reduced Words, and Prefix Sign-Flips

`PaperLib.Combinatorics.SignedPermutation.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/NormalForm.lean) · 37 public theorems · 9 definitions · 674 lines

This module extends the reversed-index type-$B_n$ Coxeter system `SignedPerm.coxeterSystemRev` (from `PaperLib.Combinatorics.SignedPermutation.Coxeter`) and the unsigned permutation embedding `SignedPerm.permEmbedHom` (from `PaperLib.Combinatorics.SignedPermutation.TypeD`) with left-descent characterizations, length-preserving standard parabolic embeddings of $S_n$ and $B_k$ ($k \le n$), the `CoxeterSystem.IsLongest` property for `SignedPerm.longestElement`, Björner–Brenti reduced normal words, and prefix sign-flip involutions.

**Main declarations**

- `SignedPerm.signedVal_coxeterSimpleRev_zero`, `SignedPerm.signedVal_coxeterSimpleRev_succ`, `SignedPerm.isLeftDescent_coxeterSystemRev_zero_iff`, `SignedPerm.isLeftDescent_coxeterSystemRev_succ_iff`: explicit signed-value formulas and left descent characterizations for `SignedPerm.coxeterSystemRev`.
- `SignedPerm.parabolic_pos_eq_range_permEmbedHom`, `SignedPerm.mem_parabolic_pos_iff`, `SignedPerm.coxeterSystemRev_length_permEmbedHom`: positive-index parabolic subgroup $\dot{S}_n \cong S_n$ and exact length preservation.
- `SignedPerm.castLEEmb`, `SignedPerm.parabolic_lt_eq_range_castLEEmb`, `SignedPerm.mem_parabolic_lt_iff`, `SignedPerm.coxeterSystemRev_length_castLEEmb`: lower-rank embedding $B_k \hookrightarrow B_n$ ($k \le n$) and parabolic length preservation.
- `SignedPerm.isLongest_longestElement`, `SignedPerm.length_longestElement`: longest-element characterization for `SignedPerm.longestElement n` in `SignedPerm.coxeterSystemRev n`.
- `SignedPerm.normalBlock`, `SignedPerm.normalWord`, `SignedPerm.isReduced_normalWord`, `SignedPerm.coxeterSystemRev_length_wordProd_normalWord`, `SignedPerm.normalWordEquiv`, `SignedPerm.wordProd_normalWord_longestElement`: Björner–Brenti reduced normal form bijection on $B_n$.
- `SignedPerm.prefixNeg`, `SignedPerm.prefixNeg_eq_castLEEmb_longestElement`, `SignedPerm.length_prefixNeg`, `SignedPerm.commute_prefixNeg_of_mem_parabolic_lt`, `SignedPerm.length_mul_prefixNeg_add_length`, `SignedPerm.length_prefixNeg_mul_add_length`: prefix sign-reversal involutions and parabolic length complementation.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*; [Adin & Roichman 2001](https://doi.org/10.1006/eujc.2000.0469), *The Flag Major Index and Group Actions on Polynomial Rings*


### Euclidean Reflection Representation and Type-$B_n$ Root System of Signed Permutations

`PaperLib.Combinatorics.SignedPermutation.RootSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/RootSystem.lean) · 100 public theorems · 16 definitions · 1,432 lines

This module constructs the canonical simple generators, semidirect normal form, faithful orthogonal Euclidean representation, type-$B_n$ root system, root-inversion length function, simple-root step law, exchange condition, and central longest element of the hyperoctahedral group `SignedPerm n` ($B_n \cong C_2 \wr S_n$).

**Main declarations**

- `SignedPerm.signFlip`, `SignedPerm.signProd`, `SignedPerm.self_eq_permEmbedHom_mul_signProd`, `SignedPerm.eq_permEmbedHom_mul_signProd_iff`: coordinate sign-flips $t_k$, sign-products, and unique semidirect factorization $w = \iota(\beta) \prod_k t_k^{r_k}$ via `SignedPerm.permEmbedHom`.
- `SignedPerm.adjTransp`, `SignedPerm.simpleGen`, `SignedPerm.simpleGenerators`, `SignedPerm.closure_simpleGenerators`, `SignedPerm.flagGen_eq_listProd`: adjacent transpositions $s_i$, simple Coxeter generators $S = \{t_0, s_0, \dots, s_{n-2}\}$, generation of $B_n$, and factorization of the Adin–Roichman flag generators $\sigma_i = s_{i-1} \cdots s_0 t_0$.
- `SignedPerm.longestElem`, `SignedPerm.longestElem_mem_center`: central longest element $w_0 = t_0 \cdots t_{n-1}$ of $B_n$.
- `SignedPerm.stdBasis`, `SignedPerm.toEuclideanLin`, `SignedPerm.rhoVec`, `SignedPerm.toEuclideanLin_injective`, `SignedPerm.reflection_orthogonal_singleton_eq`, `SignedPerm.toEuclideanLin_signFlip_eq_reflection`, `SignedPerm.toEuclideanLin_adjTransp_eq_reflection`: faithful orthogonal action on `EuclideanSpace ℝ (Fin n)` and hyperplane reflection realization of generators.
- `SignedPerm.posRoots`, `SignedPerm.negRoots`, `SignedPerm.allRoots`, `SignedPerm.rootLength`, `SignedPerm.rootLength_eq_combinatorial`: type-$B_n$ positive, negative, and full root sets of cardinalities $n^2$, $n^2$, and $2n^2$, root-inversion length $L(w) = |w(\Psi^+) \cap \Psi^-|$, and signed-value inversion formulas.
- `SignedPerm.simpleRoot`, `SignedPerm.image_toEuclideanLin_simpleGen_erase`, `SignedPerm.rootLength_mul_simpleGen_of_mem_posRoots`, `SignedPerm.rootLength_mul_simpleGen_of_mem_negRoots`, `SignedPerm.exists_word_length_eq_rootLength`, `SignedPerm.rootLength_listProd_le`, `SignedPerm.exists_eraseIdx_of_rootLength_mul_simpleGen_lt`, `SignedPerm.rootLength_longestElem`, `SignedPerm.rootLength_eq_sq_iff`: simple roots, step law, reduced words, exchange condition, and longest-element length laws.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1059), *Signed Permutation Statistics and Cycle Type*


### Even-Signed Permutations and the Type D Subgroup

`PaperLib.Combinatorics.SignedPermutation.TypeD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/TypeD.lean) · 33 public theorems · 4 definitions · 388 lines

This module develops the even-signed subgroup $D_n \trianglelefteq B_n$ of the hyperoctahedral group `SignedPerm n`. It defines the negative-coordinate count `SignedPerm.negCount`, the sign-product homomorphism `SignedPerm.signProdHom : SignedPerm n →* ℤˣ`, the Type $D$ subgroup `SignedPerm.typeDSubgroup n` as its kernel, and the positive embedding `SignedPerm.permEmbedHom : Equiv.Perm (Fin n) →* SignedPerm n`, proving normality, index $2$ and cardinality $2^{n-1} n!$ for $n \ge 1$, the index-$2$ multiplication parity law, interval-reversal parity laws, and boundary/nontrivial witnesses.

**Main declarations**

- `SignedPerm.negCount`, `SignedPerm.negCount_def`, `SignedPerm.negCount_one`, `SignedPerm.negCount_zero`, `SignedPerm.negCount_eq_card_signedVal_lt_zero`, `SignedPerm.negCount_inv`, `SignedPerm.negCount_reverseInterval_self`, `SignedPerm.even_negCount_reverseInterval_self_iff`, `SignedPerm.negCount_signedRevRange`: count of negative coordinates, inversion invariance, and reversal counts.
- `SignedPerm.signProdHom`, `SignedPerm.signProdHom_def`, `SignedPerm.signProdHom_eq_neg_one_pow`, `SignedPerm.signProdHom_eq_one_iff_even_negCount`, `SignedPerm.signProdHom_surjective`, `SignedPerm.not_surjective_signProdHom_zero`: sign-product homomorphism into `ℤˣ` and surjectivity for `1 ≤ n` (with boundary failure at `n = 0`).
- `SignedPerm.typeDSubgroup`, `SignedPerm.typeDSubgroup_def`, `SignedPerm.mem_typeDSubgroup_iff`, `SignedPerm.instDecidableMemTypeDSubgroup`, `SignedPerm.instNormalTypeDSubgroup`, `SignedPerm.typeDSubgroup_normal`, `SignedPerm.typeDSubgroup_zero`, `SignedPerm.index_typeDSubgroup`, `SignedPerm.natCard_typeDSubgroup`, `SignedPerm.card_typeDSubgroup`, `SignedPerm.mem_typeDSubgroup_mul_iff`, `SignedPerm.mem_typeDSubgroup_signedRevRange_iff`, `SignedPerm.mem_typeDSubgroup_reverseInterval_iff`, `SignedPerm.mem_typeDSubgroup_reverseInterval_self_iff`: Type $D$ subgroup $D_n$, index $2$ and cardinality $2^{n-1} n!$ for $n \ge 1$, multiplication parity, and reversal parity criteria.
- `SignedPerm.permEmbedHom`, `SignedPerm.permEmbedHom_def`, `SignedPerm.permEmbedHom_perm`, `SignedPerm.permEmbedHom_sign`, `SignedPerm.permEmbedHom_injective`, `SignedPerm.signedVal_permEmbedHom`, `SignedPerm.permEmbedHom_mem_typeDSubgroup`, `SignedPerm.permHom_comp_permEmbedHom`: injective section embedding of `Equiv.Perm (Fin n)` into `typeDSubgroup n`.
- `SignedPerm.exists_mem_typeDSubgroup_finTwo`, `SignedPerm.exists_notMem_typeDSubgroup_finTwo`: nontrivial `SignedPerm 2` membership and non-membership witnesses.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1058), *Signed Permutation Statistics*; [Reiner 1993](https://doi.org/10.1006/eujc.1993.1059), *Signed Permutation Statistics and Cycle Type*


### Brenti's Type-$B$ Worpitzky Identity

`PaperLib.Combinatorics.SignedPermutation.Worpitzky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedPermutation/Worpitzky.lean) · 7 public theorems · 0 definitions · 300 lines

This module proves Brenti's type-$B$ Worpitzky identity for the hyperoctahedral Eulerian numbers $E^B_{n, k}$: \[ (1 + 2m)^n = \sum_{k=0}^{n} \binom{n + m - k}{n} E^B_{n, k} \] for all $n, m \in \mathbb{N}$, lifts it to a universal polynomial identity in $K[X]$ over any field $K$ of characteristic zero via falling factorials (`descPochhammer`), and derives scalar evaluation and concrete small-rank row checks for $B_2$ and $B_3$.

**Main declarations**

- `SignedPerm.worpitzkyB_nat`: Brenti's type-$B$ Worpitzky identity $(1 + 2m)^n = \sum_{k=0}^{n} \binom{n + m - k}{n} E^B_{n, k}$ on natural numbers.
- `SignedPerm.worpitzkyB_poly`, `SignedPerm.worpitzkyB_eval`: universal polynomial form in $K[X]$ and scalar evaluation over any field $K$ of characteristic zero.
- `SignedPerm.eulerianB_three_one`, `SignedPerm.eulerianB_three_two`, `SignedPerm.typeB_eulerian_witness_two`, `SignedPerm.typeB_eulerian_witness_three`: concrete evaluations $(1, 6, 1)$ on $B_2$ and $(1, 23, 23, 1)$ on $B_3$.

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Brenti 1994](https://doi.org/10.1006/eujc.1994.1046), *q-Eulerian Polynomials Arising from Coxeter Groups*; [Chow & Gessel 2007](https://doi.org/10.1016/j.aam.2006.07.003), *On the descent numbers and major indices for the hyperoctahedral group*; [Steingrímsson 1994](https://doi.org/10.1006/eujc.1994.1021), *Permutation Statistics of Indexed Permutations*


