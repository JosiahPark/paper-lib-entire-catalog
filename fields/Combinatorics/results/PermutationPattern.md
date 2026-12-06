# Permutation Pattern

Area `PaperLib.Combinatorics.PermutationPattern` of DeepMind's PaperLib: 53 modules, 3,248 public theorems, 675 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArratiaSupermult` | 42 | Arratia Supermultiplicativity and Block Sums of Permutations |
| `BackelinWestXin` | 26 | Backelin–West–Xin Prefix-Reversal Bijection and Wilf-Equivalence |
| `Basic` | 88 | Descents, Inversions, Adjacencies, and General Möbius Bounds on `PatternPerm` |
| `Baxter` | 134 | Vincular Patterns, Separable Permutations, and the Baxter Permutation Hierarchy |
| `BlockDecomp` | 34 | Block Decomposition of `(231, 321)`-Avoiding Permutations |
| `BurgeTranspose` | 65 | Burge Words, the Burge Transpose, and the Cerbai–Claesson Pattern Transport Theorem |
| `BursteinConjecture` | 23 | Burstein's Conjecture on Length-4 Descent-Top Wilf-Equivalence Classes |
| `Catalan` | 50 | Catalan Avoidance Classes |
| `CatalanAvoidance` | 6 | Catalan Enumeration of Length-3 Pattern-Avoiding Permutations |
| `CatalanPatterns` | 34 | Catalan Enumeration of Length-3 Pattern-Avoiding Permutations |
| `CayleyPerm` | 68 | Cayley Permutations, Standardization, and Pattern Avoidance |
| `ChainAvoidance` | 68 | Chain Pattern Avoidance, Block Sums, and Reverse-Complement Symmetry |
| `Consecutive` | 49 | Consecutive Permutation Patterns |
| `ConsecutiveStackSort` | 66 | Consecutive-Pattern-Avoiding Stack-Sorting Maps |
| `CycleAvoidance` | 59 | Cycle Permutations and Cycle-Form Pattern Avoidance |
| `Defs` | 166 | The Permutation Pattern Poset |
| `FerrersWilf` | 45 | Ferrers-Board Transversals and Stankova–West / Backelin–West–Xin Wilf-Equivalences |
| `Fishburn` | 68 | Fishburn Permutations, Zero-Insertion, and Permutation Direct Sums |
| `Inflation` | 58 | Block Inflation and the Albert–Atkinson Substitution Decomposition |
| `InversionVincular` | 86 | Tail Decomposition, Left-Inversion Encoding, and Vincular `0\underline{11}` Statistics |
| `KrattenthalerInvolution` | 13 | Krattenthaler's Ferrers-Board Chain-Transpose Involution |
| `LevenshteinCode` | 40 | Levenshtein's Varshamov–Tenengolts Permutation Code and Perfect Scrambling |
| `MarcusTardos` | 28 | The Füredi–Hajnal and Marcus–Tardos Permutation Avoidance Bounds |
| `MeshPattern` | 49 | Brändén–Claesson Mesh Patterns and Bivincular Avoidance |
| `MeshPattern/Defs` | 79 | Mesh Patterns, Grid Box Coordinates, and Occurrences |
| `MeshPattern/Distribution` | 66 | Univariate and Joint Mesh Pattern Distributions and Generating Polynomials |
| `MeshPattern/Symmetry` | 122 | Dihedral Symmetries of Mesh Patterns and the Boxed-Corner Conjecture |
| `NormalEmbedding` | 36 | Normal Pattern Embeddings, Inverse-Run Word Encoding, and Smith's Fixed-Descent Möbius Theorem |
| `PartiallyOrderedPattern` | 126 | Partially Ordered Patterns, Linear Extensions, and Direct-Sum Avoidance |
| `PosetDeletion` | 47 | Permutation Deletion, Subset Erasure, Inclusion–Exclusion, and Block Standardization |
| `PosetPattern` | 89 | Partially Ordered Permutation Patterns |
| `RecordStatistics` | 168 | Permutation Record Statistics, Dihedral Symmetries, and Direct Sum Laws |
| `RegevMonotone` | 4 | Regev's Monotone Stanley–Wilf Limit |
| `SchenstedDecreasing` | 7 | Schensted's Decreasing-Subsequence Theorem via Knuth Equivalence |
| `SchroderOrbit` | 80 | The Monotone Schröder Permutation Pattern Orbit |
| `SchroderPatterns` | 100 | Schröder Permutation Pattern Classes |
| `Scrambling` | 46 | Scrambling Permutation Families, First-Element Covering, and Spencer's Bounds |
| `Separable` | 28 | Inversion Graphs of Separable Permutations and Binary Cotrees |
| `SeparableDerangement` | 30 | Separable Derangements |
| `SeparableInflate` | 28 | Position Deletion, Point Inflation, and Block-Sum Helpers on Separable Permutations |
| `SeparableRecord` | 22 | Skew-Sum Record Laws and Separable Record Symmetries |
| `SeparableTree` | 70 | Signed Increasing Binary Trees and Separable Permutations |
| `SimionSchmidt` | 12 | Simion–Schmidt and Mansour Enumerations of `(231, 321)`-Avoiding Subclasses |
| `Simple` | 90 | Intervals, Simple Permutations, Indecomposable Factorizations, and Forced Subpatterns |
| `SkewSum` | 93 | Skew Sum, Sum-Irreducibility, and West's Schröder Enumeration of Separable Permutations |
| `SmallPatterns` | 142 | Small Permutation Patterns and Equivalence-Level Avoidance |
| `StackSort` | 49 | West's Stack-Sorting Map and Knuth's 1973 Characterization |
| `StackSorting` | 57 | Right-Greedy Pattern-Avoiding Stack-Sorting and Knuth's Theorem |
| `StanleyWilf` | 32 | The Stanley–Wilf Limit, Simion–Schmidt Bijection, and Catalan Length-Three Patterns |
| `StrongAvoidance` | 30 | Strong 312-Avoidance and the Bóna–Smith Unimodal Characterization |
| `Substitution` | 55 | Block Substitution, Simple Permutations, and Substitution Closures |
| `TopStatistics` | 115 | Permutation Top and Peak Statistics, Refined Wilf-Equivalence, and Dumont Permutations |
| `WestBijection` | 60 | West's Generating-Tree Bijection Between 123- and 132-Avoiding Permutations |

### Arratia Supermultiplicativity and Block Sums of Permutations

`PaperLib.Combinatorics.PermutationPattern.ArratiaSupermult` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/ArratiaSupermult.lean) · 42 public theorems · 4 definitions · 717 lines

Direct sums and skew sums on `Equiv.Perm (Fin n)` (including length zero), multi-block list sums `directSumList` and `skewSumList` with entry-evaluation and same-dimension injectivity APIs, Arratia's irreducibility-preservation theorem (`IsSumIrreducible` under `directSumPerm` and `IsSkewIrreducible` under `skewSumPerm`), Arratia supermultiplicativity `|S_m(τ)| · |S_n(τ)| ≤ |S_{m + n}(τ)|`, and the integer exponential-bound bridge from the Marcus–Tardos theorem, proved under standard Lean axioms.

**Main declarations**

- `Equiv.Perm.directSumPerm`, `Equiv.Perm.skewSumPerm`, their `_def`, `*_castAdd`, `*_natAdd`, `val_*_lt`, `val_*_ge`, injectivity theorems, and bridges (`PatternPerm.ofPerm_directSumPerm`, `PatternPerm.ofPerm_skewSumPerm`, `PatternPerm.perm_directSum_eq_directSumPerm`, `PatternPerm.perm_skewSum_eq_skewSumPerm`).
- `Equiv.Perm.directSumList`, `Equiv.Perm.skewSumList`, cons and multi-block entry evaluation (`val_directSumList_block`, `val_skewSumList_block`), and same-dimension injectivity (`eq_of_directSumList_eq`, `directSumList_injective`, `eq_of_skewSumList_eq`, `skewSumList_injective`).
- `PatternPerm.IsSumIrreducible.avoidsPattern_directSumPerm`, `PatternPerm.IsSkewIrreducible.avoidsPattern_skewSumPerm`, `PatternPerm.IsSumIrreducible.avoidsPattern_directSumList`, `PatternPerm.IsSkewIrreducible.avoidsPattern_skewSumList`: avoidance preservation.
- `Equiv.Perm.card_avoidsPattern_mul_le`, `PatternPerm.card_avoidsPattern_mul_le`, `PatternPerm.exists_card_avoidsPattern_le_pow`: Arratia supermultiplicativity and integer exponential bound.

**Literature-linked results**

- *theorem, exact match* — Preservation of pattern avoidance under direct and skew sums, Arratia supermultiplicativity for single-pattern avoidance counts, and integer-power lower bounds. (43 declarations; Arratia 1999; Marcus & Tardos 2004)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Arratia 1999](https://doi.org/10.37236/1477), *On the Stanley-Wilf Conjecture for the Number of Permutations Avoiding a Given Pattern*; [Albert & Atkinson 2005](https://doi.org/10.1016/j.disc.2005.06.016), *Simple permutations and pattern restricted permutations*; [Marcus & Tardos 2004](https://doi.org/10.1016/j.jcta.2004.04.002), *Excluded permutation matrices and the Stanley–Wilf conjecture*


### Backelin–West–Xin Prefix-Reversal Bijection and Wilf-Equivalence

`PaperLib.Combinatorics.PermutationPattern.BackelinWestXin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/BackelinWestXin.lean) · 26 public theorems · 15 definitions · 829 lines

Establishes the **Backelin–West–Xin theorem** (`PatternPerm.isWilfEquivalent_increasingPerm_prefixRevPerm`) under standard Lean axioms: for every `k > 0` and `l : ℕ`, the increasing pattern `1 2 ... k` (`PatternPerm.increasingPerm k hk`) is Wilf-equivalent to the prefix-reversal pattern `1 2 ... l k (k - 1) ... (l + 1)` (`PatternPerm.prefixRevPerm k l hk`) via an explicit bijection on `Equiv.Perm (Fin n)` that fixes every left-to-right minimum pointwise when `1 ≤ l`.

**Main declarations**

- `PatternPerm.prefixRevPerm`, `PatternPerm.size_prefixRevPerm`, `PatternPerm.val_perm_prefixRevPerm`, `PatternPerm.perm_prefixRevPerm_of_lt`, `PatternPerm.perm_prefixRevPerm_of_le`, `PatternPerm.prefixRevPerm_zero_eq`, `PatternPerm.prefixRevPerm_zero_right`, `PatternPerm.prefixRevPerm_eq_increasingPerm_of_le`, `PatternPerm.perm1_directSum_prefixRevPerm`, `PatternPerm.prefixRevPerm_three_one`, `PatternPerm.prefixRevPerm_four_two`: the prefix-reversal pattern family and its basic identities.
- `Equiv.Perm.hasLowerLeftIncChain`, `Equiv.Perm.hasLowerLeftIncChain_def`, `Equiv.Perm.hasLowerLeftIncChain_iff`, `Equiv.Perm.activeIncChainRegion`, `Equiv.Perm.mem_activeIncChainRegion_iff`, `Equiv.Perm.disjoint_activeIncChainRegion_leftToRightMinima`, `Equiv.Perm.exists_inactive_lowerLeftIncChain`: lower-left increasing chains, active region, disjointness from left-to-right minima, and inactive chain extraction.
- `Equiv.Perm.prefixRevTranspose`, `Equiv.Perm.prefixRevTranspose_involutive`, `Equiv.Perm.leftToRightMinima_prefixRevTranspose`, `Equiv.Perm.prefixRevTranspose_apply_of_mem_leftToRightMinima`, `Equiv.Perm.avoidsPattern_prefixRevPerm_prefixRevTranspose_iff`, `Equiv.Perm.avoidsPattern_increasingPerm_prefixRevTranspose_iff`: the Backelin–West–Xin involution, record preservation, and avoidance duality.
- `Equiv.Perm.avoidsIncreasingEquivPrefixRev`, `Equiv.Perm.coe_avoidsIncreasingEquivPrefixRev`, `Equiv.Perm.coe_avoidsIncreasingEquivPrefixRev_symm`, `Equiv.Perm.leftToRightMinima_avoidsIncreasingEquivPrefixRev`, `Equiv.Perm.avoidsIncreasingEquivPrefixRev_apply_of_mem_leftToRightMinima`, `Equiv.Perm.card_avoidsPattern_increasingPerm_eq_prefixRevPerm`, `PatternPerm.isWilfEquivalent_increasingPerm_prefixRevPerm`: the explicit bijection, equinumerosity, and Wilf-equivalence theorem.

**Literature-linked results**

- *theorem, exact match* — Proof of the Backelin-West-Xin theorem establishing Wilf-equivalence between increasing patterns and prefix-reversal patterns via Ferrers-board involution. (27 declarations; Backelin, West & Xin 2006; Krattenthaler 2006; Stankova & West 2002)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Backelin, West & Xin 2006](https://doi.org/10.1016/j.aam.2004.11.006), *Wilf-equivalence for singleton classes*; [Krattenthaler 2006](https://doi.org/10.1016/j.aam.2005.12.006), *Growth diagrams, and increasing and decreasing chains in fillings of Ferrers shapes*; [Stankova & West 2002](https://doi.org/10.1023/a:1015016625432), *A New Class of Wilf-Equivalent Permutations*


### Descents, Inversions, Adjacencies, and General Möbius Bounds on `PatternPerm`

`PaperLib.Combinatorics.PermutationPattern.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Basic.lean) · 88 public theorems · 16 definitions · 1,124 lines

Covering relations, descent and inverse-descent statistics (reusing `Equiv.Perm.descentSet` and `Equiv.Perm.descentCount`), inversions and `321`-avoidance (reusing `Finset.inversions`), top/bottom decomposition and injective binary word encoding of `ides = 1` permutations into `Subword Bool`, adjacencies, dihedral invariance and trailing fixed-point identities for the Möbius function, and factorial / ordered-Bell upper bounds on chains and `|μ(σ, π)|`.

**Public declarations** (extracted from source; the module docstring lists none)

`covBy_iff_le_and_size_eq_add_one`, `covBy_iff_exists_subperm_erase`, `descentSet`, `descentSet_def`, `des`, `des_def`, `des_eq_card_descentSet`, `invDescentSet`, `invDescentSet_def`, `ides`, `ides_def`, `ides_eq_card_invDescentSet`, `ides_eq_des_inv`, `des_eq_ides_inv`, `des_le_pred`, `ides_le_pred`, `des_eq_card_filter`, `ides_eq_card_filter`, `des_reverse`, `des_complement`, `des_revComplement`, `ides_reverse`, `ides_complement`, `ides_revComplement`, `des_increasingPerm`, `ides_increasingPerm`, `des_decreasingPerm`, `ides_decreasingPerm`, `des_perm1`, `ides_perm1`, `des_perm12`, `ides_perm12`, `des_perm21`, `ides_perm21`, `des_perm123`, `ides_perm123`, `des_perm321`, `ides_perm321`, `des_le_of_le`, `ides_le_of_le` …

**Literature-linked results**

- *theorem, close match* — Basic structural identities, dihedral invariance, trailing fixed-point recurrences, and general factorial bounds for the Möbius function on the permutation pattern poset. (88 declarations; Steingrímsson & Tenner 2010; Sagan & Vatter 2006; Burstein, Jelínek, Jelínková & Steingrímsson 2011)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Steingrímsson & Tenner 2010](https://doi.org/10.4310/joc.2010.v1.n1.a3), *The Möbius function of the permutation pattern poset*; [Sagan & Vatter 2006](https://doi.org/10.1007/s10801-006-0017-4), *The Möbius function of a composition poset*; [Burstein, Jelínek, Jelínková & Steingrímsson 2011](https://doi.org/10.1016/j.jcta.2011.06.002), *The Möbius function of separable and decomposable permutations*


### Vincular Patterns, Separable Permutations, and the Baxter Permutation Hierarchy

`PaperLib.Combinatorics.PermutationPattern.Baxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Baxter.lean) · 134 public theorems · 15 definitions · 1,424 lines

Theory of middle-adjacent length-4 vincular patterns (`2\underbracket{41}3`, `3\underbracket{14}2`, `3\underbracket{41}2`), the four permutation classes central to pattern-avoiding permuton limits (separable, strong-Baxter, Baxter, and semi-Baxter permutations), their inclusion hierarchy and strictness/incomparability witnesses, dihedral symmetries, Chung–Graham–Hoggatt–Kleiman Baxter numbers, and exact `S_0`–`S_4` enumerations.

**Main declarations**

- **Classical `2413` and `3142` API**: dihedral identities (`PatternPerm.reverse_perm2413`, `PatternPerm.complement_perm2413`, `PatternPerm.revComplement_perm2413`, `PatternPerm.inv_perm2413`, and duals for `perm3142`), index characterizations (`PatternPerm.perm2413_le_iff`, `PatternPerm.perm3142_le_iff`, `Equiv.Perm.containsPattern_perm2413_iff`, `Equiv.Perm.containsPattern_perm3142_iff`).
- **Middle-adjacent length-4 vincular patterns**: `Equiv.Perm.ContainsVincularMid`, `Equiv.Perm.AvoidsVincularMid`, `PatternPerm.ContainsVincularMid`, `PatternPerm.AvoidsVincularMid`, computable `Decidable` instances, `Equiv.Perm.containsVincularMid_iff_exists_orderEmbedding`, `Equiv.Perm.containsVincularMid_iff_exists_ofTuple_eq`, `Equiv.Perm.ContainsVincularMid.containsPattern`, `Equiv.Perm.containsVincularMid_iff_containsPattern_of_le_four`, dihedral transport, and Borga's explicit value-inequality characterizations (`containsVincularMid_perm2413_iff`, `containsVincularMid_perm3142_iff`, `containsVincularMid_perm3412_iff`).
- **Baxter hierarchy classes**: `Equiv.Perm.IsSeparablePerm`, `Equiv.Perm.IsStrongBaxterPerm`, `Equiv.Perm.IsBaxterPerm`, `Equiv.Perm.IsSemiBaxterPerm` and their `PatternPerm` counterparts, inclusion theorems (`IsSeparablePerm.isBaxterPerm`, `IsStrongBaxterPerm.isBaxterPerm`, `IsBaxterPerm.isSemiBaxterPerm`), and dihedral invariance (`IsBaxterPerm` under reversal, complement, and reverse-complement; `IsSeparablePerm` under all dihedral symmetries including inversion).
- **Separation witnesses and Chung–Graham–Hoggatt–Kleiman Baxter numbers**: `PatternPerm.perm25314`, strictness and incomparability witnesses on `perm3412`, `perm25314`, `perm3142`, and `perm2413`, `Nat.baxterNumber` with exact divisibility (`Nat.dvd_baxterNumber_sum`) and values for `n ≤ 5`, and exact `S_0`–`S_4` class cardinalities (Separable `22`, Strong-Baxter `21`, Baxter `22`, Semi-Baxter `23`).

**Literature-linked results**

- *theorem, close match* — Inclusion hierarchy, strictness and incomparability witnesses, dihedral symmetries, and small-value enumerations for separable, strong-Baxter, Baxter, and semi-Baxter permutations. (134 declarations; Chung, Graham, Hoggatt & Kleiman 1978; Bassino, Bouvel, Féray et al. 2018; Bose, Buss & Lubiw 1998)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Chung, Graham, Hoggatt & Kleiman 1978](https://doi.org/10.1016/0097-3165(78)90068-7), *The number of baxter permutations*; [Claesson 2001](https://doi.org/10.1006/eujc.2001.0515), *Generalized Pattern Avoidance*; [Bassino, Bouvel, Féray et al. 2018](https://doi.org/10.1214/17-aop1223), *The Brownian limit of separable permutations*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*


### Block Decomposition of `(231, 321)`-Avoiding Permutations

`PaperLib.Combinatorics.PermutationPattern.BlockDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/BlockDecomp.lean) · 34 public theorems · 4 definitions · 586 lines

Structural prefix characterization and canonical block decomposition of `(231, 321)`-avoiding permutations on `Fin n`. Every `(231, 321)`-avoiding permutation `ω : Equiv.Perm (Fin n)` of positive length with `k = (ω 0).val` maps `1 ≤ i ≤ k` to `i - 1` and maps `k < i` into `{k + 1, ..., n - 1}`, splitting uniquely as the direct sum `headLastPerm k ⊕ τ` of the cyclic prefix block `[k, 0, 1, ..., k - 1]` and a smaller `(231, 321)`-avoiding permutation `τ` of length `n - 1 - k`.

**Main declarations**

- `Equiv.Perm.castPerm`, `Equiv.Perm.castPerm_apply`, `Equiv.Perm.castPerm_injective`, `Equiv.Perm.castPerm_castPerm`, `Equiv.Perm.castPerm_refl`, `Equiv.Perm.castPerm_one`, `Equiv.Perm.containsPattern_castPerm_iff`, `Equiv.Perm.avoidsPattern_castPerm_iff`: casting permutations along size equalities `m = n` and pattern-avoidance invariance.
- `Equiv.Perm.one_avoidsPattern_perm231`, `Equiv.Perm.one_avoidsPattern_perm321`: avoidance of `231` and `321` by the identity permutation.
- `Equiv.Perm.headLastPerm`: the cyclic prefix block `[k, 0, 1, ..., k - 1]` on `Fin (k + 1)`, with evaluation and avoidance theorems for `231`, `321`, `132`, `213`, `2143`, and `312` (`iff k ≤ 1`).
- `Equiv.Perm.avoids_perm231_perm321_prefix_structure`, `Equiv.Perm.tailPermOfAvoids`, `Equiv.Perm.eq_castPerm_directSum_tailPermOfAvoids`, `Equiv.Perm.tailPermOfAvoids_avoids`, `Equiv.Perm.avoids231And321DecompEquiv`, `Equiv.Perm.decomp_eq_of_avoids`, `Equiv.Perm.castPerm_eq_of_directSum_headLastPerm`, `Equiv.Perm.eq_castPerm_of_castPerm_eq`: exact prefix structure, tail extraction, and canonical sigma-type block-decomposition bijection for `S_n(231, 321)` (`0 < n`).
- `Equiv.Perm.headLastPerm_and_decomp_fin4_witnesses`: concrete `Fin 4` `by decide` witnesses for `headLastPerm` and `avoids231And321DecompEquiv`.

**Literature-linked results**

- *theorem, close match* — Prefix structure characterization and bijective direct-sum decomposition equivalence for (231, 321)-avoiding permutations. (34 declarations; Simion & Schmidt 1985; Mansour & Vainshtein 2001)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*; [Mansour & Vainshtein 2001](https://doi.org/10.1006/aama.2000.0719), *Restricted 132-Avoiding Permutations*


### Burge Words, the Burge Transpose, and the Cerbai–Claesson Pattern Transport Theorem

`PaperLib.Combinatorics.PermutationPattern.BurgeTranspose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/BurgeTranspose.lean) · 65 public theorems · 14 definitions · 803 lines

Combinatorial theory of weak descents on Cayley permutations, two-row Burge words and their column-sorting transpose involution, the specialized Burge transpose from Cayley permutations to classical permutations, and the Cerbai–Claesson Fishburn-basis pattern transport theorem, proved under standard Lean axioms following Burge (*Discrete Math.* 1, 1972, 19–32), Bousquet-Mélou, Claesson, Dukes, and Kitaev (*J. Combin. Theory Ser. A* 117, 2010, 884–909), and Cerbai and Claesson (*European J. Combin.* 108, 2023, Paper No. 103630).

**Main declarations**

- `Combinatorics.CayleyPerm.IsWeakDescentAt`, `Combinatorics.CayleyPerm.weakDescentSet`, `Combinatorics.CayleyPerm.IsWeaklyIncreasing`: weak-descent positions, weak-descent finsets, and weakly increasing Cayley permutations.
- `Combinatorics.BurgeWord`, `Combinatorics.BurgeWord.transpose`, `Combinatorics.BurgeWord.transpose_transpose`, `Combinatorics.BurgeWord.transposeEquiv`, `Combinatorics.BurgeWord.ofId`: two-row Burge biwords, lexicographic column characterization, uniqueness from column multisets, and the involutive Burge transpose equivalence.
- `Combinatorics.CayleyPerm.burgeKey`, `Combinatorics.CayleyPerm.burgeTranspose`, `Combinatorics.CayleyPerm.burgeTranspose_eq_iff`, `Combinatorics.CayleyPerm.burgeTranspose_symm_lt_iff`, `Combinatorics.CayleyPerm.burgeTranspose_standardize`, `Combinatorics.CayleyPerm.burgeTranspose_ofPerm`: specialized Burge transpose to `Equiv.Perm (Fin n)`, lexicographic and strict-ascent characterizations, standardization invariance, and surjectivity via classical permutation inversion.
- `Combinatorics.CayleyPerm.fishburnBasis`, `Combinatorics.CayleyPerm.fishburnBasisFinset`, `Combinatorics.CayleyPerm.containsPattern_burgeTranspose_iff`, `Combinatorics.CayleyPerm.avoidsPattern_burgeTranspose_iff`, `Combinatorics.CayleyPerm.burgeTransposeAvoidsEquiv`, `Combinatorics.CayleyPerm.fishburnBasis_perm213`: Fishburn bases of classical permutation patterns, the Cerbai–Claesson pattern transport theorem, restricted avoidance bijections, and explicit computation of the Fishburn bases of `213` and `123`.

**Literature-linked results**

- *theorem, exact match* — Involution and bijective properties of the Burge transpose and proof of the Cerbai-Claesson pattern-transport theorem between Cayley and classical permutations. (65 declarations; Cerbai & Claesson 2022; Burge 1974; Bousquet-Mélou, Claesson, Dukes & Kitaev 2010)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Burge 1974](https://doi.org/10.1016/0097-3165(74)90024-7), *Four correspondences between graphs and generalized young tableaux*; [Cerbai & Claesson 2022](https://doi.org/10.1016/j.ejc.2022.103630), *Transport of patterns by Burge transpose*; [Bousquet-Mélou, Claesson, Dukes & Kitaev 2010](https://doi.org/10.1016/j.jcta.2009.12.007), *(2+2)-free posets, ascent sequences and pattern avoiding permutations*


### Burstein's Conjecture on Length-4 Descent-Top Wilf-Equivalence Classes

`PaperLib.Combinatorics.PermutationPattern.BursteinConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/BursteinConjecture.lean) · 23 public theorems · 8 definitions · 213 lines

Flags: states conjecture(s)

Defines the remaining canonical length-4 permutation patterns (`perm2413`, `perm2314`, `perm3124`, `perm2431`, `perm3142`, `perm4132`) alongside `PatternPerm.bursteinDestopClasses` and the canonical open-conjecture predicate `PatternPerm.BursteinDestopConjecture` (Burstein 2025, Conjecture 11), classifying all non-singleton `descentTopSet`-Wilf-equivalence classes among patterns of length `4`. Following `PaperLib/CONJECTURES.md`, `BursteinDestopConjecture` is declared as a (under standard Lean axioms) `Prop` with `_def` unfolding lemmas, structural class properties, (under standard Lean axioms) conditional consequences, and unconditional positive/negative separation witnesses.

**Main declarations**

- **Canonical length-4 patterns**: `PatternPerm.perm2413`, `PatternPerm.perm2314`, `PatternPerm.perm3124`, `PatternPerm.perm2431`, `PatternPerm.perm3142`, `PatternPerm.perm4132`, with `size_perm*` and `val_perm_perm*`.
- **Burstein's conjecture**: `PatternPerm.bursteinDestopClasses`, `PatternPerm.bursteinDestopClasses_def`, `PatternPerm.card_bursteinDestopClasses`, `PatternPerm.subset_permsOfSize_four_of_mem_bursteinDestopClasses`, `PatternPerm.two_le_card_of_mem_bursteinDestopClasses`, `PatternPerm.pairwiseDisjoint_bursteinDestopClasses`, `PatternPerm.BursteinDestopConjecture`, `PatternPerm.bursteinDestopConjecture_def`, `PatternPerm.isStatWilfEquivalent_of_bursteinDestopConjecture_of_mem`.
- **Witnesses**: `PatternPerm.bursteinDestopClasses_witness`, `PatternPerm.not_isStatWilfEquivalent_descentTopSet_perm1243_perm2143`.

**Literature-linked results**

- *theorem, close match* — Disjointness, membership, cardinality, and structural verification theorems for the candidate length-4 descent-top Wilf-equivalence classes. (23 declarations; Burstein, Jelínek, Jelínková & Steingrímsson 2011; Stankova & West 2002; Backelin, West & Xin 2006)
- *conjecture, close match* — Open conjecture classifying all non-singleton descent-top-set Wilf-equivalence classes among classical permutation patterns of length four. (1 declaration; Burstein, Jelínek, Jelínková & Steingrímsson 2011; Stankova & West 2002; Backelin, West & Xin 2006)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Burstein, Jelínek, Jelínková & Steingrímsson 2011](https://doi.org/10.1016/j.jcta.2011.06.002), *The Möbius function of separable and decomposable permutations*; [Stankova & West 2002](https://doi.org/10.1023/a:1015016625432), *A New Class of Wilf-Equivalent Permutations*; [Backelin, West & Xin 2006](https://doi.org/10.1016/j.aam.2004.11.006), *Wilf-equivalence for singleton classes*


### Catalan Avoidance Classes

`PaperLib.Combinatorics.PermutationPattern.Catalan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Catalan.lean) · 50 public theorems · 11 definitions · 897 lines

Finite sets `avoidsFinset n π` of pattern-avoiding permutations in `Equiv.Perm (Fin n)`, dihedral symmetry bijections and cardinality invariance, minimum-entry block gluing (`splitGlue` and `splitGlueCast`), structural decomposition of `213`-avoiding permutations around the position of `0` (`avoids213DecompEquiv` and `sum_avoidsFinset_perm213_succ`), and the Catalan enumeration theorem `|S_n(213)| = |S_n(312)| = |S_n(132)| = |S_n(231)| = catalan n` for all `n : ℕ`.

**Main declarations**

- `Equiv.Perm.avoidsFinset`, `Equiv.Perm.avoidsFinset_def`, `Equiv.Perm.mem_avoidsFinset`, `Equiv.Perm.avoidsFinset_zero`: general pattern-avoidance finsets on `Perm (Fin n)`.
- `Equiv.Perm.avoidsReverseEquiv`, `Equiv.Perm.avoidsComplementEquiv`, `Equiv.Perm.avoidsRevComplementEquiv`, `Equiv.Perm.avoidsInvEquiv`, `Equiv.Perm.card_avoidsFinset_reverse`, `Equiv.Perm.card_avoidsFinset_complement`, `Equiv.Perm.card_avoidsFinset_revComplement`, `Equiv.Perm.card_avoidsFinset_inv`, `Equiv.Perm.avoids213Equiv312`: dihedral bijections and cardinality equalities.
- `Equiv.Perm.splitGlue`, `Equiv.Perm.splitGlueCast`, `Equiv.Perm.avoidsPattern_perm213_splitGlue`, `Equiv.Perm.avoidsPattern_perm213_splitGlueCast`: minimum-entry block gluing and `213`-avoidance characterization.
- `Equiv.Perm.lt_of_avoidsPattern_perm213_of_eq_zero`, `Equiv.Perm.sub_add_one_le_val_of_avoidsPattern_perm213`, `Equiv.Perm.one_le_val_and_val_le_of_avoidsPattern_perm213`, `Equiv.Perm.avoids213DecompEquiv`, `Equiv.Perm.avoids213DecompEquiv_apply`, `Equiv.Perm.avoids213DecompEquiv_apply_fst`, `Equiv.Perm.avoids213DecompEquiv_apply_snd_fst`, `Equiv.Perm.avoids213DecompEquiv_apply_snd_snd`, `Equiv.Perm.avoids213DecompEquiv_symm_apply`, `Equiv.Perm.sum_avoidsFinset_perm213_succ`: structural bounds, block-splitting equivalence, and sum decomposition for `213`-avoiding permutations.
- `Equiv.Perm.card_avoidsFinset_perm213`, `Equiv.Perm.avoidsFinset_nonempty_perm213`, `Equiv.Perm.card_avoidsFinset_perm312`, `Equiv.Perm.card_avoidsFinset_perm132`, `Equiv.Perm.card_avoidsFinset_perm231`: Catalan enumerations and concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Dihedral cardinality invariance, recursive block-splitting recurrence for 213-avoidance, and Catalan enumeration of 213-, 312-, 132-, and 231-avoiding permutations. (50 declarations; Simion & Schmidt 1985; Claesson & Kitaev 2008)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*; [Claesson & Kitaev 2008](https://doi.org/10.46298/dmtcs.3594), *Classification of bijections between 321- and 132-avoiding permutations*


### Catalan Enumeration of Length-3 Pattern-Avoiding Permutations

`PaperLib.Combinatorics.PermutationPattern.CatalanAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/CatalanAvoidance.lean) · 6 public theorems · 5 definitions · 480 lines

This module establishes the exact Catalan enumeration of `Equiv.Perm (Fin n)` avoiding any of the four length-3 non-monotone patterns `perm312`, `perm231`, `perm132`, and `perm213` (complementing the `123`/`321` bijection in `PaperLib.Combinatorics.Enumerative.Krattenthaler`).

**Main declarations**

- `Equiv.Perm.avoids312SplitEquiv`: recursive Catalan block decomposition of `312`-avoiding permutations around the position of `0`.
- `Equiv.Perm.card_avoidsPattern_perm312_eq_catalan`, `Equiv.Perm.card_avoidsPattern_perm231_eq_catalan`, `Equiv.Perm.card_avoidsPattern_perm132_eq_catalan`, `Equiv.Perm.card_avoidsPattern_perm213_eq_catalan`: Catalan enumeration of all four non-monotone length-3 pattern avoidance classes.
- `Equiv.Perm.card_avoidsPattern_perm312_three`, `Equiv.Perm.card_avoidsPattern_perm312_four`: concrete verification witnesses on `Fin 3` and `Fin 4`.

**Literature-linked results**

- *theorem, exact match* — Exact Catalan enumeration theorems for 312-, 231-, 132-, and 213-avoiding permutations via recursive block decomposition and dihedral symmetries. (6 declarations; Simion & Schmidt 1985; West 1995)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*; [West 1995](https://doi.org/10.1016/0012-365x(94)00067-1), *Generating trees and the Catalan and Schröder numbers*


### Catalan Enumeration of Length-3 Pattern-Avoiding Permutations

`PaperLib.Combinatorics.PermutationPattern.CatalanPatterns` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/CatalanPatterns.lean) · 34 public theorems · 8 definitions · 726 lines

Establishes the classical Knuth–Simion–Schmidt Catalan enumeration for all six length-3 pattern-avoiding permutation classes on `Equiv.Perm (Fin n)` across every `n : ℕ`:

1. **Recursive Catalan decomposition for `132`-avoiding permutations**: splitting a `132`-avoiding permutation `ω : Equiv.Perm (Fin (n + 1))` at the unique position `k = ω.symm (Fin.last n)` of its maximum value yields an explicit bijection `Equiv.Perm.avoids132SuccEquiv n` between `132`-avoiding permutations of `Fin (n + 1)` and triples `(k, u, v)` where `k : Fin (n + 1)` and `u`, `v` are `132`-avoiding permutations of `Fin k.1` and `Fin (n - k.1)`. Induction via `catalan_zero` and `catalan_succ` yields `Equiv.Perm.card_avoidsPattern_perm132_eq`.
2. **Dihedral cardinality transport**: general equivalences on pattern-avoiding subtypes under reversal, complement, reverse-complement, and inversion equate avoidance counts across dihedral orbits, immediately giving `card_avoidsPattern_perm231`, `card_avoidsPattern_perm312`, and `card_avoidsPattern_perm213`.
3. **Bridge to `123`- and `321`-avoiding permutations**: identifying `Equiv.Perm.AvoidsPattern` for `perm123` with `Equiv.Perm.Avoids123` from `PaperLib.Combinatorics.Enumerative.Krattenthaler` yields `card_avoidsPattern_perm123` and (by reversal) `card_avoidsPattern_perm321`.
4. **Unified length-3 theorem and Wilf-equivalence**: `PatternPerm.eq_of_size_eq_three` combines all six classes into `Equiv.Perm.card_avoidsPattern_of_size_eq_three` and `PatternPerm.isWilfEquivalent_of_size_eq_three`.

**Main declarations**

- **Dihedral avoidance equivalences**: `Equiv.Perm.avoidsPatternReverseEquiv`, `Equiv.Perm.avoidsPatternComplementEquiv`, `Equiv.Perm.avoidsPatternRevComplementEquiv`, `Equiv.Perm.avoidsPatternInvEquiv`, and the corresponding cardinality identities `Equiv.Perm.card_avoidsPattern_reverse`, `Equiv.Perm.card_avoidsPattern_complement`, `Equiv.Perm.card_avoidsPattern_revComplement`, `Equiv.Perm.card_avoidsPattern_inv`.
- **Catalan decomposition for `132`-avoiding permutations**: `Equiv.Perm.avoids132Left`, `Equiv.Perm.avoids132Right`, `Equiv.Perm.avoids132Join`, `Equiv.Perm.avoids132SuccEquiv`, and `Equiv.Perm.card_avoidsPattern_perm132_eq`.
- **Length-3 pattern counts & `Avoids123` bridge**: `Equiv.Perm.avoidsPattern_perm123_iff_avoids123`, `Equiv.Perm.card_avoidsPattern_perm231`, `Equiv.Perm.card_avoidsPattern_perm312`, `Equiv.Perm.card_avoidsPattern_perm213`, `Equiv.Perm.card_avoidsPattern_perm123`, `Equiv.Perm.card_avoidsPattern_perm321`.
- **Unified length-3 Catalan enumeration & Wilf-equivalence**: `Equiv.Perm.card_avoidsPattern_of_size_eq_three`, `PatternPerm.isWilfEquivalent_of_size_eq_three`, and concrete `n = 3, 4` witnesses.

**Literature-linked results**

- *theorem, exact match* — Catalan recurrence and exact enumeration theorems across all six length-3 pattern-avoiding permutation classes. (34 declarations; Simion & Schmidt 1985; Claesson & Kitaev 2008)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*; [Reifegerste 2003](https://doi.org/10.1016/s0195-6698(03)00065-9), *On the diagram of 132-avoiding permutations*; [Claesson & Kitaev 2008](https://doi.org/10.46298/dmtcs.3594), *Classification of bijections between 321- and 132-avoiding permutations*


### Cayley Permutations, Standardization, and Pattern Avoidance

`PaperLib.Combinatorics.PermutationPattern.CayleyPerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/CayleyPerm.lean) · 68 public theorems · 21 definitions · 682 lines

Foundational theory of Cayley permutations of length `n` (`Combinatorics.CayleyPerm n`), proved under standard Lean axioms: endofunctions `Fin n → Fin n` whose image is a downward-closed initial segment `{0, …, k - 1}` of `Fin n`, following Cayley (1857), Mor and Fraenkel (*Discrete Math.* 48, 1984, 101–112), and Cerbai (*Australas. J. Combin.* 80, 2021, 322–341).

**Main declarations**

- `Combinatorics.CayleyPerm`, `Combinatorics.CayleyPerm.equivSubtype`, `Combinatorics.CayleyPerm.ofNatFun`, `Combinatorics.CayleyPerm.maxVal`, `Combinatorics.CayleyPerm.nub`: finite carrier, distinct-value count, and leftmost occurrences.
- `Combinatorics.CayleyPerm.standardize`, `Combinatorics.CayleyPerm.eq_of_lt_iff`, `Combinatorics.CayleyPerm.standardize_coe`, `Combinatorics.CayleyPerm.ofPerm`, `Combinatorics.CayleyPerm.id`, `Combinatorics.CayleyPerm.sort`: standardization over `[LinearOrder β]`, comparison uniqueness, permutation embedding, and canonical sorting.
- `Combinatorics.CayleyPerm.fiberBlock`, `Combinatorics.CayleyPerm.orderedPartitionEquiv`, `Combinatorics.CayleyPerm.Pattern`, `Combinatorics.CayleyPerm.Contains`, `Combinatorics.CayleyPerm.Avoids`, `Combinatorics.CayleyPerm.AvoidsSet`, `Combinatorics.CayleyPerm.avoids_ofPerm_ofPatternPerm`, `Combinatorics.CayleyPerm.Pattern.pat112`, `Combinatorics.CayleyPerm.Pattern.pat213`: ordered set partitions bijection, Cayley pattern avoidance, `112`/`213` criteria, and Fubini counts.

**Literature-linked results**

- *theorem, exact match* — Foundational structural properties, standardization laws, embedding bridges with classical permutations, and pattern-avoidance theorems for Cayley permutations. (68 declarations; Mor & Fraenkel 1984; Cerbai & Claesson 2022)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Mor & Fraenkel 1984](https://doi.org/10.1016/0012-365x(84)90136-5), *Cayley permutations*; [Cerbai & Claesson 2022](https://doi.org/10.1016/j.ejc.2022.103630), *Transport of patterns by Burge transpose*


### Chain Pattern Avoidance, Block Sums, and Reverse-Complement Symmetry

`PaperLib.Combinatorics.PermutationPattern.ChainAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/ChainAvoidance.lean) · 68 public theorems · 11 definitions · 955 lines

Canonical remaining length-4 patterns (`perm3214`, `perm2134`), reverse-complement identities among length-4 patterns, index characterizations on `PatternPerm` and `Equiv.Perm (Fin n)`, block-sum operations (`Equiv.Perm.directSum`, `Equiv.Perm.skewSum`) and length-cast conjugation (`Equiv.Perm.permCongrCast`) on `Equiv.Perm (Fin n)`, pattern avoidance under `directSum`, the block decomposition of `312`-avoiding permutations at `ω p = 0`, strong pattern avoidance (`Equiv.Perm.StronglyAvoids`), chain pattern avoidance (`Equiv.Perm.ChainAvoids`), fixed-zero stratified counts (`chainAvoidingCount`, `chainAvoidingCountAt`), reverse-complement symmetry of chain-avoiding counts, and concrete non-vacuity and separation witnesses.

**Main declarations**

- **Length-4 patterns and reverse-complement identities**: `PatternPerm.perm3214`, `PatternPerm.perm2134`, `PatternPerm.size_perm3214`, `PatternPerm.size_perm2134`, `PatternPerm.val_perm_perm3214`, `PatternPerm.val_perm_perm2134`, `PatternPerm.revComplement_perm*`, `PatternPerm.perm3214_le_iff`, `PatternPerm.avoids_perm3214_iff`, `PatternPerm.perm2314_le_iff`, `PatternPerm.avoids_perm2314_iff`, `PatternPerm.perm2134_le_iff`, `PatternPerm.avoids_perm2134_iff`, and `Equiv.Perm.containsPattern_perm*_iff` / `Equiv.Perm.avoidsPattern_perm*_iff`.
- **Block sums and `312`-avoiding decomposition**: `Equiv.Perm.directSum`, `Equiv.Perm.skewSum`, `Equiv.Perm.permCongrCast`, `Equiv.Perm.avoidsPattern_perm312_directSum_iff`, `Equiv.Perm.avoidsPattern_perm231_directSum_iff`, `Equiv.Perm.avoidsPattern_perm321_directSum_iff`, `Equiv.Perm.avoidsPattern_perm3214_directSum_iff`, `Equiv.Perm.avoidsPattern_perm2314_directSum_iff`, `Equiv.Perm.avoidsPerm312_castAdd_lt_of_last_eq_zero`, `Equiv.Perm.avoidsPerm312AtZeroEquiv`, `Equiv.Perm.avoidsPerm312AtEquiv`.
- **Strong avoidance, chain avoidance, and reverse-complement symmetry**: `Equiv.Perm.StronglyAvoids`, `Equiv.Perm.stronglyAvoids_perm312_directSum_iff`, `Equiv.Perm.ChainAvoids`, `Equiv.Perm.chainAvoidingSet`, `Equiv.Perm.chainAvoidingCount`, `Equiv.Perm.chainAvoidingSetAt`, `Equiv.Perm.chainAvoidingCountAt`, `Equiv.Perm.sum_chainAvoidingCountAt_eq_chainAvoidingCount`, `Equiv.Perm.revComplement_pow`, `Equiv.Perm.chainAvoids_map_revComplement_iff`, `Equiv.Perm.chainAvoidingEquivRevComplement`, `Equiv.Perm.chainAvoidingCount_map_revComplement`.

**Literature-linked results**

- *theorem, close match* — Reverse-complement identities, index characterizations, direct-sum preservation of pattern avoidance, and block-decomposition theorems for strong and chain avoidance. (68 declarations; Pan 2022; Simion & Schmidt 1985)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Pan 2022](https://doi.org/10.1007/s00373-022-02602-y), *On a Conjecture About Strong Pattern Avoidance*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*


### Consecutive Permutation Patterns

`PaperLib.Combinatorics.PermutationPattern.Consecutive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Consecutive.lean) · 49 public theorems · 10 definitions · 764 lines

Combinatorial and probabilistic theory of consecutive permutation patterns on `Equiv.Perm (Fin n)`: contiguous window extraction, standardization of windows to `PatternPerm`, local consecutive pattern occurrence and containment, occurrence counts and distinct consecutive pattern counts, window uniformity via window-supported permutation symmetries, independence of a window occurrence from window-invariant statistics (in particular, sums over disjoint windows), and expectations under `Equiv.Perm.uniformMeasure (Fin n)`.

**Main declarations**

- `Equiv.Perm.consecutiveWindow`, `Equiv.Perm.consecutivePatternAt`, `Equiv.Perm.HasConsecutivePatternAt`, `Equiv.Perm.ContainsConsecutive`: contiguous window extraction, standardization, local occurrence, and consecutive pattern containment with computable `Decidable` instances.
- `Equiv.Perm.consecutiveOccurrences`, `Equiv.Perm.consecutiveCount`, `Equiv.Perm.distinctConsecutivePatternsOfLength`, `Equiv.Perm.distinctConsecutiveCountOfLength`, `Equiv.Perm.distinctConsecutiveCount`: occurrence sets, multiplicity counts, distinct consecutive pattern sets and counts, indicator decompositions, and the window-sum and cardinality bounds `Equiv.Perm.sum_consecutiveCount_eq_windows`, `Equiv.Perm.distinctConsecutiveCountOfLength_le_windows`, and `Equiv.Perm.distinctConsecutiveCountOfLength_le_factorial`.
- `Equiv.Perm.embedWindow`, `Equiv.Perm.card_filter_hasConsecutivePatternAt`, `Equiv.Perm.uniformMeasure_real_hasConsecutivePatternAt`: window-supported permutation symmetries and exact $1 / k!$ marginal window probabilities under `Equiv.Perm.uniformMeasure (Fin n)`.
- `Equiv.Perm.indepFun_hasConsecutivePatternAt_of_invariant`, `Equiv.Perm.indepFun_hasConsecutivePatternAt_sum_disjoint`: independence of a local occurrence indicator from any window-invariant statistic and from sums over disjoint windows.
- `Equiv.Perm.integral_consecutiveCount_uniformMeasure`, `Equiv.Perm.integral_distinctConsecutiveCountOfLength_uniformMeasure`, `Equiv.Perm.integral_distinctConsecutiveCount_uniformMeasure`: expected occurrence count and expected distinct consecutive pattern counts under `Equiv.Perm.uniformMeasure (Fin n)`.

**Literature-linked results**

- *theorem, close match* — Window uniformity under window-supported symmetries, independence from window-invariant statistics, and basic distributional properties of consecutive permutation patterns. (49 declarations; Elizalde & Noy 2003; Elizalde & Noy 2012; Elizalde 2016)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Elizalde & Noy 2003](https://doi.org/10.1016/s0196-8858(02)00527-4), *Consecutive patterns in permutations*; [Elizalde 2016](https://doi.org/10.1007/978-3-319-24298-9_24), *A survey of consecutive patterns in permutations*; [Kubica, Kulczyński, Radoszewski et al. 2013](https://doi.org/10.1016/j.ipl.2013.03.015), *A linear time algorithm for consecutive permutation pattern matching*; [Elizalde & Noy 2012](https://doi.org/10.1016/j.aam.2012.08.003), *Clusters, generating functions and asymptotics for consecutive patterns in permutations*


### Consecutive-Pattern-Avoiding Stack-Sorting Maps

`PaperLib.Combinatorics.PermutationPattern.ConsecutiveStackSort` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/ConsecutiveStackSort.lean) · 66 public theorems · 13 definitions · 986 lines

Flags: states conjecture(s)

Computable formalization of consecutive pattern containment/avoidance and the Defant–Zheng (2021) consecutive-pattern-avoiding stack-sorting operator $\mathrm{SC}_C$ on linearly ordered lists (`List.consecutiveStackSort`), finite symmetric groups (`Equiv.Perm.consecutiveStackSort`), and nonempty pattern permutations (`PatternPerm.consecutiveStackSort`), together with its step-by-step execution trace, stack consecutive-avoidance invariant, permutation/length/order-isomorphism invariances, fertility counts (`Equiv.Perm.consecutiveFertility`), exact coincidence with West's classical stack-sorting operator at `PatternPerm.perm21`, and Kemeklis's (2024) power-of-two fertility interval conjecture (`PatternPerm.KemeklisFertilityConjecture`).

**Main declarations**

- **Consecutive pattern matching and avoidance (`List`)**: `List.ContainsConsecutivePattern`, `List.AvoidsConsecutivePattern`, `List.HasConsecutiveTop`, `List.HasConsecutiveTopSet`, `List.hasConsecutiveTop_perm21_iff`, `List.hasConsecutiveTop_perm12_iff`, `List.hasConsecutiveTop_perm123_iff`, `List.hasConsecutiveTop_perm132_iff`, `List.hasConsecutiveTop_perm213_iff`, `List.hasConsecutiveTop_perm231_iff`, `List.hasConsecutiveTop_perm312_iff`, `List.hasConsecutiveTop_perm321_iff`.
- **Execution trace, stack invariant, and list-level map (`List`)**: `List.consecutiveStackSortStep`, `List.consecutiveStackSortAux`, `List.avoidsConsecutivePattern_stack_consecutiveStackSortAux`, `List.consecutiveStackSort`, `List.perm_consecutiveStackSort`, `List.length_consecutiveStackSort`, `List.mem_consecutiveStackSort`, `List.nodup_consecutiveStackSort`, `List.consecutiveStackSort_map_of_strictMono`, and `List.consecutiveStackSort_perm21_eq_stackSort`.
- **Permutation-level and pattern-level maps (`Equiv.Perm`, `PatternPerm`)**: `Equiv.Perm.consecutiveStackSort`, `Equiv.Perm.toWord_consecutiveStackSort`, `Equiv.Perm.consecutiveStackSort_perm21_eq_stackSort`, `Equiv.Perm.consecutiveFertility`, `PatternPerm.consecutiveStackSort`, `PatternPerm.consecutiveStackSort_perm21_eq_stackSort`, `PatternPerm.KemeklisFertilityConjecture`, `PatternPerm.kemeklisFertilityConjecture_def`, and `PatternPerm.exists_consecutiveFertility_of_kemeklisFertilityConjecture`.
- **Concrete witnesses**: `List.consecutiveStackSort_perm213_52413_witness`, `Equiv.Perm.consecutiveStackSort_fin0_witness`, `Equiv.Perm.consecutiveFertility_fin3_witness`, and `PatternPerm.consecutiveStackSort_witness`.

**Literature-linked results**

- *theorem, exact match* — Correctness, stack consecutive-avoidance invariants, specialization to West's deterministic stack-sorting map, and fertility properties of consecutive stack-sorting operators. (66 declarations; Defant & Zheng 2021; Cerbai, Claesson & Ferrari 2020; West 1993)
- *conjecture, close match* — Open conjecture asserting that every integer from one up to 2^(n - 3) occurs as the consecutive stack-sorting fertility of some permutation of length n >= 3 for {213} and {231}. (1 declaration; Defant & Zheng 2021; Cerbai, Claesson & Ferrari 2020; West 1993)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Defant & Zheng 2021](https://doi.org/10.1016/j.aam.2021.102192), *Stack-sorting with consecutive-pattern-avoiding stacks*; [Cerbai, Claesson & Ferrari 2020](https://doi.org/10.1016/j.jcta.2020.105230), *Stack sorting with restricted stacks*; [West 1993](https://doi.org/10.1016/0304-3975(93)90321-j), *Sorting twice through a stack*


### Cycle Permutations and Cycle-Form Pattern Avoidance

`PaperLib.Combinatorics.PermutationPattern.CycleAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/CycleAvoidance.lean) · 59 public theorems · 10 definitions · 666 lines

Foundational theory of full-cycle permutations on `Fin n` (`Equiv.Perm.fullCycles`) built on the canonical `Equiv.Perm.IsFullCycle` predicate from `PaperLib.GroupTheory.Sequenceable.ZModPerm`, cycle forms and their conjugacy relation to `finRotate` (`Equiv.Perm.cycleFormPerm`, `Equiv.Perm.standardCycleForm`, `Equiv.Perm.fullCyclesEquivPermZero`, `Equiv.Perm.card_fullCycles`), explicit 4-index characterizations of `perm1324` and `perm2431` on `PatternPerm` and `Equiv.Perm (Fin n)`, and Archer–Borsh–Bridges–Graves–Jeske's pattern avoidance classes for one-line and standard / all cycle forms (`Equiv.Perm.IsCycleAvoidingStd`, `Equiv.Perm.IsCycleAvoidingAll`, `Equiv.Perm.cyclicAvoidsFinset`).

**Main declarations**

- **Canonical patterns `perm1324` and `perm2431`**: `PatternPerm.perm1324`, `PatternPerm.size_perm1324`, `PatternPerm.val_perm_perm1324`, `PatternPerm.revComplement_perm1324`, `PatternPerm.inv_perm1324`, `PatternPerm.inv_perm2431`, `PatternPerm.perm1324_le_iff`, `PatternPerm.avoids_perm1324_iff`, `PatternPerm.perm2431_le_iff`, `PatternPerm.avoids_perm2431_iff`, `Equiv.Perm.containsPattern_perm1324_iff`, `Equiv.Perm.avoidsPattern_perm1324_iff`, `Equiv.Perm.containsPattern_perm2431_iff`, and `Equiv.Perm.avoidsPattern_perm2431_iff`.
- **Full-cycle bridges and enumeration**: `Equiv.Perm.isFullCycle_conj_iff`, `Equiv.Perm.isFullCycle_inv_iff`, `Equiv.Perm.two_le_card_and_isFullCycle_iff_isCycle_and_forall_ne`, `Equiv.Perm.two_le_card_and_isFullCycle_iff_cycleType_eq_singleton`, `Equiv.Perm.instDecidablePredIsFullCycle`, `Equiv.Perm.isFullCycle_finRotate`, `Equiv.Perm.fullCycles`, `Equiv.Perm.fullCycles_def`, `Equiv.Perm.mem_fullCycles`, `Equiv.Perm.fullCycles_zero`, `Equiv.Perm.fullCycles_one`, and `Equiv.Perm.finRotate_mem_fullCycles`.
- **Cycle-form representations and conjugacy**: `Equiv.Perm.cycleFormPerm`, `Equiv.Perm.cycleFormPerm_apply`, `Equiv.Perm.cycleFormPerm_mul_finRotate`, `Equiv.Perm.cycleFormPerm_conj_finRotate`, `Equiv.Perm.standardCycleForm`, `Equiv.Perm.standardCycleForm_apply`, `Equiv.Perm.standardCycleForm_zero`, `Equiv.Perm.standardCycleForm_conj_finRotate`, `Equiv.Perm.cycleFormPerm_apply_standardCycleForm`, `Equiv.Perm.mul_finRotate_pow_apply`, `Equiv.Perm.fullCyclesEquivPermZero`, `Equiv.Perm.fullCyclesEquivPerm`, and `Equiv.Perm.card_fullCycles`.
- **Cycle-form pattern avoidance**: `Equiv.Perm.IsCycleAvoidingStd`, `Equiv.Perm.isCycleAvoidingStd_def`, `Equiv.Perm.IsCycleAvoidingAll`, `Equiv.Perm.isCycleAvoidingAll_def`, `Equiv.Perm.isCycleAvoidingAll_iff_forall_shift`, `Equiv.Perm.cyclicAvoidsFinset`, `Equiv.Perm.cyclicAvoidsFinset_def`, `Equiv.Perm.mem_cyclicAvoidsFinset`, `Equiv.Perm.cyclicAvoidsFinset_zero`, `Equiv.Perm.cyclicAvoidsFinset_one`, `Equiv.Perm.card_cyclicAvoidsFinset_le_factorial`, and concrete separation witnesses on `Fin 3`, `Fin 4`, and `Fin 5`.

**Literature-linked results**

- *theorem, close match* — Conjugacy to cyclic shifts, cardinality formulas for full cycles, index characterizations of 1324 and 2431, and cycle-form pattern-avoidance theorems. (59 declarations; Bona & Cory 2019; Huang 2019; Simion & Schmidt 1985)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Bona & Cory 2019](https://doi.org/10.23638/dmtcs-21-2-8), *Cyclic permutations avoiding pairs of patterns of length three*; [Huang 2019](https://doi.org/10.1016/j.disc.2019.02.011), *An upper bound on the number of (132,213)-avoiding cyclic permutations*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*


### The Permutation Pattern Poset

`PaperLib.Combinatorics.PermutationPattern.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Defs.lean) · 166 public theorems · 43 definitions · 1,489 lines

Foundational theory of finite nonempty permutations ordered by pattern containment: order-isomorphism of sequences (`IsOrderIsomorphic`), nonempty finite permutations (`PatternPerm`) with standardization (`PatternPerm.ofTuple`, `PatternPerm.ofList`), pattern embeddings (`PatternEmbedding`), induced subpermutations and the image-subset bijection (`PatternPerm.subpermEquiv`), the locally finite bounded-below permutation pattern poset, pattern avoidance (`PatternPerm.Avoids`), monotone patterns, dihedral symmetries (`reverse`, `complement`, `revComplement`, `inv`), and direct sums with top-element adjunction (`directSum`, `appendTop`).

**Main declarations**

- `IsOrderIsomorphic`, `IsOrderIsomorphic.eq_of_isOrderIsomorphic_perm`: order-isomorphism of sequences and permutation uniqueness.
- `PatternPerm`, `PatternPerm.ofPerm`, `PatternPerm.ofTuple`, `PatternPerm.ofList`, `PatternPerm.sizeEquiv`, `PatternPerm.permsOfSize`, `PatternPerm.diagram`: nonempty finite permutations, standardization, size enumeration, and planar diagrams.
- `PatternEmbedding`, `PatternEmbedding.refl`, `PatternEmbedding.trans`, `PatternEmbedding.img`, `PatternEmbedding.eq_of_img_eq`: pattern embeddings and image finsets.
- `PatternPerm.subperm`, `PatternPerm.subpermEmbedding`, `PatternPerm.subpermEquiv`, `PatternPerm.embeddings`, `PatternPerm.embeddingCount`: induced subpermutations, the image-subset bijection, and computable embedding counts.
- `PatternPerm.instPartialOrder`, `PatternPerm.instDecidableLE`, `PatternPerm.instDecidableLT`, `PatternPerm.instLocallyFiniteOrder`, `PatternPerm.instOrderBot`, `PatternPerm.instLocallyFiniteOrderBot`, `PatternPerm.Avoids`: the pattern poset and avoidance.
- `PatternPerm.increasingPerm`, `PatternPerm.decreasingPerm`, `PatternPerm.perm1`, `PatternPerm.perm12`, `PatternPerm.perm21`, `PatternPerm.perm123`, `PatternPerm.perm321`, `PatternPerm.reverse`, `PatternPerm.complement`, `PatternPerm.revComplement`, `PatternPerm.inv`, `PatternPerm.reverseOrderIso`, `PatternPerm.complementOrderIso`, `PatternPerm.revComplementOrderIso`, `PatternPerm.invOrderIso`: monotone patterns and dihedral automorphisms.
- `PatternPerm.directSum`, `PatternPerm.appendTop`, `PatternPerm.dropTop`, `PatternPerm.le_appendTop_iff`, `PatternPerm.appendTop_le_appendTop_iff`: direct sum and top-element adjunction.

**Literature-linked results**

- *theorem, exact match* — Core order-theoretic, standardization, embedding, subpermutation bijection, and dihedral automorphism theorems for the permutation pattern poset. (166 declarations; Simion & Schmidt 1985; Steingrímsson & Tenner 2010; Vargas 2014)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*; [Steingrímsson & Tenner 2010](https://doi.org/10.4310/joc.2010.v1.n1.a3), *The Möbius function of the permutation pattern poset*; [Vargas 2014](https://doi.org/10.46298/dmtcs.2446), *Hopf algebra of permutation pattern functions*


### Ferrers-Board Transversals and Stankova–West / Backelin–West–Xin Wilf-Equivalences

`PaperLib.Combinatorics.PermutationPattern.FerrersWilf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/FerrersWilf.lean) · 45 public theorems · 14 definitions · 1,038 lines

Ferrers boards on linearly ordered types, unique `12`-avoiding and `21`-in-board-avoiding transversals between finite subsets admitting a board transversal, the upper-right inversion Ferrers board and active region of a permutation `ω : Equiv.Perm (Fin n)`, replacement invariance of the upper-right inversion board, active-region characterizations of `1243`- and `2143`-avoidance, and explicit bijections establishing West's length-4 Wilf-equivalences `|S_n(1243)| = |S_n(2143)|` and `|S_n(3412)| = |S_n(3421)|`.

**Main declarations**

- `IsFerrersBoard`, `IsBoardTransversal`, `Avoids12Transversal`, `Avoids21InBoard`, `existsUnique_avoids12Transversal`, `existsUnique_avoids21InBoard`, `uniqueAvoids12Transversal`, `uniqueAvoids21InBoard`: Ferrers boards and unique extremal transversals.
- `Equiv.Perm.hasUpperRightInversion`, `Equiv.Perm.isFerrersBoard_hasUpperRightInversion`, `Equiv.Perm.activeRegion`, `Equiv.Perm.activeImageEquiv`, `Equiv.Perm.exists_white_upperRightInversion`, `Equiv.Perm.replaceActive`, `Equiv.Perm.hasUpperRightInversion_replaceActive`, `Equiv.Perm.activeRegion_replaceActive`, `Equiv.Perm.image_activeRegion_replaceActive`: upper-right inversion Ferrers decomposition and replacement invariance.
- `Equiv.Perm.avoidsPattern_perm1243_iff_avoids12_active`, `Equiv.Perm.avoidsPattern_perm2143_iff_avoids21_active`: pattern-avoidance characterizations on the active region.
- `Equiv.Perm.avoids1243Equiv2143`, `Equiv.Perm.avoids3412Equiv3421`, `Equiv.Perm.card_avoidsPattern_perm1243_eq_perm2143`, `Equiv.Perm.card_avoidsPattern_perm3412_eq_perm3421`, `PatternPerm.isWilfEquivalent_perm1243_perm2143`, `PatternPerm.isWilfEquivalent_perm3412_perm3421`: explicit bijections and length-4 Wilf-equivalences.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of 12- and 21-avoiding transversals on Ferrers boards, replacement invariance, and Stankova-West / Backelin-West-Xin length-4 Wilf-equivalences. (45 declarations; Stankova & West 2002; Backelin, West & Xin 2006; Krattenthaler 2006)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Stankova & West 2002](https://doi.org/10.1023/a:1015016625432), *A New Class of Wilf-Equivalent Permutations*; [Backelin, West & Xin 2006](https://doi.org/10.1016/j.aam.2004.11.006), *Wilf-equivalence for singleton classes*; [Krattenthaler 2006](https://doi.org/10.1016/j.aam.2005.12.006), *Growth diagrams, and increasing and decreasing chains in fillings of Ferrers shapes*


### Fishburn Permutations, Zero-Insertion, and Permutation Direct Sums

`PaperLib.Combinatorics.PermutationPattern.Fishburn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Fishburn.lean) · 68 public theorems · 9 definitions · 767 lines

Foundational theory of Fishburn permutations—permutations avoiding the bivincular Fishburn pattern (positions `i`, `k = i + 1`, `j > k` with `ω j < ω i < ω k` and `(ω i).val = (ω j).val + 1`)—on both `Equiv.Perm (Fin n)` and `PatternPerm`. Includes computable `DecidablePred` instances, containment and avoidance bridges with classical `231`-avoidance, zero-prepending (`prependZero`), minimum-element insertion and deletion (`insertMin`, `deleteMin`, `prependZeroEquiv`), and block direct sums (`directSum`) with their Fishburn and classical pattern-avoidance preservation laws.

**Main declarations**

- `Equiv.Perm.ContainsFishburn`, `Equiv.Perm.IsFishburn`, `PatternPerm.ContainsFishburn`, `PatternPerm.IsFishburn`, `Equiv.Perm.instDecidablePredContainsFishburn`, `Equiv.Perm.instDecidablePredIsFishburn`, `PatternPerm.instDecidablePredContainsFishburn`, `PatternPerm.instDecidablePredIsFishburn`: Fishburn pattern containment and decidability.
- `Equiv.Perm.isFishburn_iff`, `Equiv.Perm.containsFishburn_iff_exists_add_one_lt`, `Equiv.Perm.isFishburn_of_le_two`, `Equiv.Perm.isFishburn_zero`, `Equiv.Perm.isFishburn_one`, `Equiv.Perm.isFishburn_two`, `Equiv.Perm.ContainsFishburn.containsPattern_perm231`, `Equiv.Perm.isFishburn_of_avoidsPattern_perm231`, `PatternPerm.isFishburn_of_avoids_perm231`: basic characterizations and classical `231`-avoidance bridge.
- `Equiv.Perm.prependZero`, `Equiv.Perm.prependZero_zero`, `Equiv.Perm.prependZero_succ`, `Equiv.Perm.prependZero_symm_zero`, `Equiv.Perm.prependZero_symm_succ`, `Equiv.Perm.prependZero_injective`, `Equiv.Perm.isFishburn_prependZero_iff`, `Equiv.Perm.containsPattern_prependZero_iff_of_perm_zero_ne_zero`, `Equiv.Perm.avoidsPattern_prependZero_iff_of_perm_zero_ne_zero`, `Equiv.Perm.containsPattern_prependZero_directSum_one_iff`, `Equiv.Perm.avoidsPattern_prependZero_directSum_one_iff`: zero-prepending (`1 ⊕ τ`) API.
- `Equiv.Perm.insertMin`, `Equiv.Perm.deleteMin`, `Equiv.Perm.deleteMin_insertMin`, `Equiv.Perm.insertMin_deleteMin`, `Equiv.Perm.insertMin_zero_eq_prependZero`, `Equiv.Perm.prependZeroEquiv`: minimum-element insertion/deletion and subtype equivalence.
- `Equiv.Perm.directSum`, `Equiv.Perm.directSum_castAdd`, `Equiv.Perm.directSum_natAdd`, `Equiv.Perm.val_directSum`, `Equiv.Perm.directSum_lt_left_iff`, `Equiv.Perm.directSum_inj`, `Equiv.Perm.isFishburn_directSum_iff`, `Equiv.Perm.avoidsPattern_directSum_perm231_iff`, `Equiv.Perm.avoidsPattern_directSum_perm321_iff`: block direct sum API.
- `Equiv.Perm.card_isFishburn_fin4`, `Equiv.Perm.isFishburn_one_fin4`, `Equiv.Perm.not_isFishburn_perm231_fin3`, `PatternPerm.not_isFishburn_perm231`: concrete `by decide` witnesses.

**Literature-linked results**

- *theorem, exact match* — Comparison between Fishburn and classical 231-avoiding permutations, direct-sum closure, zero-insertion invariance, and structural Fishburn theorems. (68 declarations; Bousquet-Mélou, Claesson, Dukes & Kitaev 2010; Cerbai & Claesson 2022)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Bousquet-Mélou, Claesson, Dukes & Kitaev 2010](https://doi.org/10.1016/j.jcta.2009.12.007), *(2+2)-free posets, ascent sequences and pattern avoiding permutations*; [Cerbai & Claesson 2022](https://doi.org/10.1016/j.ejc.2022.103630), *Transport of patterns by Burge transpose*; [Claesson 2001](https://doi.org/10.1006/eujc.2001.0515), *Generalized Pattern Avoidance*


### Block Inflation and the Albert–Atkinson Substitution Decomposition

`PaperLib.Combinatorics.PermutationPattern.Inflation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Inflation.lean) · 58 public theorems · 15 definitions · 1,240 lines

Develops block inflation `PatternPerm.inflate` (`σ[α₀, …, α_{m-1}]`) of finite nonempty permutations, block position/value offsets, interval and subpermutation laws, uniqueness characterization, nested associativity and single-interval contraction, confinement of proper intervals for simple bases of size `≥ 4`, and the Albert–Atkinson substitution decomposition theorem under standard Lean axioms.

**Main declarations**

- **Block inflation and offsets**: `PatternPerm.instNeZeroSize`, `PatternPerm.inflatePosOffset`, `PatternPerm.inflateValOffset`, `PatternPerm.inflate`, `PatternPerm.size_inflate`, `PatternPerm.inflateBlockEmb`, `PatternPerm.val_perm_inflate_block`, `PatternPerm.inflateBlockStart`, `PatternPerm.inflateBlockEnd`, `PatternPerm.inflateBlockFinset`.
- **Properties, uniqueness, special cases, and associativity**: `PatternPerm.isInterval_inflate_block`, `PatternPerm.inflateBlockPatternEmb`, `PatternPerm.subperm_inflateBlockFinset`, `PatternPerm.perm_inflate_block_lt_iff`, `PatternPerm.perm_inflate_lt_iff_of_mem_block`, `PatternPerm.eq_inflate_of_block_order`, `PatternPerm.eq_inflate_of_block_subperm`, `PatternPerm.complement_inflate`, `PatternPerm.perm1_inflate`, `PatternPerm.inflate_perm1`, `PatternPerm.perm12_inflate`, `PatternPerm.perm21_inflate`, `PatternPerm.le_inflate_base`, `PatternPerm.le_inflate_block`, `PatternPerm.IsQuotient`, `PatternPerm.inflate_assoc`, `PatternPerm.exists_inflate_of_isInterval`.
- **Interval confinement and Albert–Atkinson decomposition**: `PatternPerm.isInterval_of_inflate_block_span`, `PatternPerm.interval_subset_block_of_isSimplePerm_of_four_le`, `PatternPerm.isSumIrreducible_inflate_of_isSimplePerm_of_four_le`, `PatternPerm.isSkewIrreducible_inflate_of_isSimplePerm_of_four_le`, `PatternPerm.exists_inflate_isSimplePerm_of_two_le`, `PatternPerm.inflate_simple_quotient_unique`, `PatternPerm.existsUnique_simple_quotient_of_two_le`, `PatternPerm.inflate_blocks_unique_of_four_le`, `PatternPerm.inflation_sharpness_witnesses`.

**Literature-linked results**

- *theorem, exact match* — Interval and subpermutation laws, nested associativity, confinement of proper intervals in simple bases, and the Albert-Atkinson substitution decomposition theorem. (58 declarations; Albert & Atkinson 2005; Brignall 2010)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Albert & Atkinson 2005](https://doi.org/10.1016/j.disc.2005.06.016), *Simple permutations and pattern restricted permutations*; [Brignall 2010](https://doi.org/10.1017/cbo9780511902499.003), *A survey of simple permutations*


### Tail Decomposition, Left-Inversion Encoding, and Vincular `0\underline{11}` Statistics

`PaperLib.Combinatorics.PermutationPattern.InversionVincular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/InversionVincular.lean) · 86 public theorems · 17 definitions · 730 lines

Extends `Combinatorics.InversionSequence n` (`(i : Fin n) → Fin ((i : ℕ) + 1)`) with inductive tail decomposition (`snocEquiv`), the left-inversion bijection (`permEquiv`) from `Equiv.Perm (Fin n)`, adjacent-equality (`\underline{00}`) and positive-adjacent-equality counts, vincular `0\underline{11}` containment and avoidance, and exact linear recurrences and small-value evaluations for their enumerative distributions.

**Main declarations**

- `val_lt`, `snoc`, `init`, `last`, `snocEquiv`: coordinate bound and tail decomposition.
- `ofPerm`, `rank_ofPerm_eq_card_inversions`, `ofPerm_bijective`, `permEquiv`: left-inversion bijection `Equiv.Perm (Fin n) ≃ InversionSequence n`.
- `adjEqualIndices`, `adjEqualCount`, `posAdjEqualIndices`, `posAdjEqualCount`, `ContainsVincular011`, `AvoidsVincular011`, `containsVincular011_iff_posAdjEqualCount_pos`, `avoidsVincular011_iff_posAdjEqualCount_eq_zero`: vincular statistics and `0\underline{11}` avoidance characterization.
- `countAdjEqual`, `countPosAdjEqual`, `countAvoidsVincular011`, `countPosAdjEqual_le_succ`, `countAdjEqual_add_two_succ`, `countPosAdjEqual_add_two_zero`, `countAvoidsVincular011_add_two`, `countPosAdjEqual_add_two_succ`, `intCast_countPosAdjEqual_add_two`: counting arrays, monotonicity, exact recurrences (including the unified `ℤ`-recurrence), and small evaluations.

**Literature-linked results**

- *theorem, exact match* — Bijective properties of the left-inversion map, linear recurrences, and separating enumerative theorems for vincular 011-avoiding inversion sequences. (86 declarations; Lin & Yan 2019; Yan & Lin 2020; Corteel, Martinez, Savage & Weselcouch 2016; Mansour & Shattuck 2015)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Corteel, Martinez, Savage & Weselcouch 2016](https://doi.org/10.46298/dmtcs.1323), *Patterns in Inversion Sequences I*; [Mansour & Shattuck 2015](https://doi.org/10.1515/puma-2015-0016), *Pattern avoidance in inversion sequences*; [Lin & Yan 2019](https://doi.org/10.1016/j.amc.2019.124672), *Vincular patterns in inversion sequences*; [Yan & Lin 2020](https://doi.org/10.23638/dmtcs-22-1-23), *Inversion sequences avoiding pairs of patterns*


### Krattenthaler's Ferrers-Board Chain-Transpose Involution

`PaperLib.Combinatorics.PermutationPattern.KrattenthalerInvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/KrattenthalerInvolution.lean) · 13 public theorems · 18 definitions · 1,292 lines

Krattenthaler's chain-transpose involution on board transversals of Ferrers boards via one-dimensional oscillating tableaux along the Northeast boundary, under standard Lean axioms.

**Main declarations**

- `FerrersBoard.AvoidsIncreasingChain`, `FerrersBoard.avoidsIncreasingChain_def`, `FerrersBoard.avoidsIncreasingChain_iff`: avoidance of length-`d` strictly increasing chains.
- `FerrersBoard.AvoidsDecreasingInBoard`, `FerrersBoard.avoidsDecreasingInBoard_def`, `FerrersBoard.avoidsDecreasingInBoard_iff`: avoidance of length-`d` strictly decreasing chains whose upper-right bounding cell lies in `F`.
- `FerrersBoard.avoidsIncreasingChain_two_iff`, `FerrersBoard.avoidsDecreasingInBoard_two_iff`: identification of the `d = 2` chain-avoidance predicates with `Avoids12Transversal` and `Avoids21InBoard`.
- `FerrersBoard.chainTransposeEquiv`, `FerrersBoard.chainTransposeEquiv_involutive`, `FerrersBoard.chainTransposeEquiv_symm`: Krattenthaler's chain-transpose involution on board transversals of `F`.
- `FerrersBoard.avoidsDecreasingInBoard_chainTransposeEquiv_iff`, `FerrersBoard.avoidsIncreasingChain_chainTransposeEquiv_iff`: chain-avoidance duality under `chainTransposeEquiv`.
- `FerrersBoard.avoidsIncreasingEquivAvoidsDecreasing`, `FerrersBoard.avoidsIncreasingEquivAvoidsDecreasing_apply`, `FerrersBoard.avoidsIncreasingEquivAvoidsDecreasing_symm_apply`: canonical bijection between increasing-chain-avoiding and decreasing-in-board-avoiding transversals of `F`.
- `FerrersBoard.chainTransposeEquiv_witness_fin3`: concrete `Fin 3 × Fin 3` witness on the non-full Ferrers board `i.val + j.val ≤ 3`.

**Literature-linked results**

- *theorem, exact match* — Involution and chain-length exchange theorems for Krattenthaler's Ferrers-board chain-transpose bijection. (13 declarations; Krattenthaler 2006; Backelin, West & Xin 2006)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Krattenthaler 2006](https://doi.org/10.1016/j.aam.2005.12.006), *Growth diagrams, and increasing and decreasing chains in fillings of Ferrers shapes*; [Backelin, West & Xin 2006](https://doi.org/10.1016/j.aam.2004.11.006), *Wilf-equivalence for singleton classes*


### Levenshtein's Varshamov–Tenengolts Permutation Code and Perfect Scrambling

`PaperLib.Combinatorics.PermutationPattern.LevenshteinCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/LevenshteinCode.lean) · 40 public theorems · 9 definitions · 1,018 lines

Flags: 1 formalization caveat

This module constructs Levenshtein's perfect single-deletion-correcting permutation codes via the Varshamov–Tenengolts (VT) residue of the ascent indicator word, and proves that every residue class in `Equiv.Perm (Fin (k + 1))` has cardinality `k!` and shatters every `k`-element value subset of `Fin (k + 1)`. All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- `Equiv.Perm.ascentWord`, `Equiv.Perm.vtAscentSum`: the binary ascent indicator word of a permutation `P : Equiv.Perm (Fin n)` and its Varshamov–Tenengolts weighted sum `∑ i : Fin (n - 1), (i.val + 1) * (P.ascentWord i).toNat`.
- `Equiv.Perm.eq_of_same_order_compl_of_vtAscentSum_modEq`, `Equiv.Perm.vtAscentSum_ne_of_same_deletion`: single-value-deletion uniqueness for permutations with congruent VT ascent sums modulo `n`.
- `Equiv.Perm.vtAscentCode`, `Equiv.Perm.card_vtAscentCode_succ`, `Equiv.Perm.card_vtAscentCode`: Levenshtein's VT permutation code `{P : Perm (Fin n) | P.vtAscentSum % n = r % n}` and its exact cardinality `(n - 1)!` for all `0 < n` and all residues `r : ℕ`.
- `Equiv.Perm.valueSubperm`, `Equiv.Perm.isOrderIsomorphic_valueSubperm`, `Equiv.Perm.isOrderIsomorphic_valueSubperm_symm`, `Equiv.Perm.valueSubperm_eq_iff`: the standardized subpermutation induced by `P` on a value subset `X ⊆ Fin n`.
- `Equiv.Perm.ShattersValues`, `Equiv.Perm.vtAscentCode_shatters`, `Equiv.Perm.existsUnique_mem_vtAscentCode_valueSubperm`, `Equiv.Perm.vtAscentCode_shatters_of_card_le`, `Equiv.Perm.exists_perfect_scrambling_succ`: value-subset shattering (scrambling) by permutation families and Levenshtein's theorem that `vtAscentCode (k + 1) r` is a perfect scrambling family of size `k!` shattering every `k`-subset (and hence every subset of size at most `k`) of `Fin (k + 1)`.

**Literature-linked results**

- *theorem, close match* — Exact k! cardinality of every Varshamov-Tenengolts residue class on S_{k+1} and perfect k-element value-shattering (scrambling) theorems. (40 declarations; Nguyen, Cai & Siegel 2024; Spencer 1972)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Lothaire 1997](https://doi.org/10.1017/cbo9780511566097), *Combinatorics on Words*; [Nguyen, Cai & Siegel 2024](https://doi.org/10.1109/tit.2024.3417894), *A New Version of q-Ary Varshamov-Tenengolts Codes With More Efficient Encoders: The Differential VT Codes and The Differential Shifted VT Codes*; [Spencer 1972](https://doi.org/10.1007/bf01896428), *Minimal scrambling sets of simple orders*


### The Füredi–Hajnal and Marcus–Tardos Permutation Avoidance Bounds

`PaperLib.Combinatorics.PermutationPattern.MarcusTardos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/MarcusTardos.lean) · 28 public theorems · 12 definitions · 1,152 lines

This module proves the Marcus–Tardos theorem (`Equiv.Perm.card_avoidsPattern_le` and `PatternPerm.exists_card_avoids_le`) under standard Lean axioms, using Klazar's $2 \times 2$ block-contraction reduction from the Füredi–Hajnal linear extremal bound for $0$–$1$ matrices avoiding a permutation matrix.

**Main declarations**

- **Binary ($0$–$1$) matrices and pattern containment**: `PatternPerm.BoolMatrix`, `PatternPerm.BoolMatrix.weight`, `PatternPerm.BoolMatrix.rowNonempty`, `PatternPerm.BoolMatrix.colNonempty`, `PatternPerm.BoolMatrix.ContainsPattern`, `PatternPerm.BoolMatrix.AvoidsPattern`, `PatternPerm.BoolMatrix.permMatrix`, `PatternPerm.BoolMatrix.containsPattern_permMatrix_iff`, `PatternPerm.BoolMatrix.avoidsPattern_permMatrix_iff`.
- **Block contraction**: `PatternPerm.BoolMatrix.contractBlocks`, `PatternPerm.BoolMatrix.avoids_permMatrix_contractBlocks`.
- **Füredi–Hajnal linear extremal bound**: `PatternPerm.BoolMatrix.furediHajnalConst`, `PatternPerm.BoolMatrix.furediHajnalConst_pos`, `PatternPerm.BoolMatrix.weight_le_furediHajnal_of_avoids_permMatrix`.
- **Klazar's $2 \times 2$ block-contraction theorem**: `PatternPerm.BoolMatrix.card_avoids_permMatrix_pow_two_le`, `PatternPerm.BoolMatrix.card_avoids_permMatrix_square_le`.
- **Marcus–Tardos / Stanley–Wilf theorem**: `Equiv.Perm.marcusTardosConst`, `Equiv.Perm.marcusTardosConst_pos`, `Equiv.Perm.card_avoidsPattern_le`, `PatternPerm.exists_card_avoids_le`, plus concrete witnesses (`Equiv.Perm.card_avoidsPattern_perm1`, `Equiv.Perm.card_avoidsPattern_perm12_fin4`, `PatternPerm.BoolMatrix.furediHajnal_witness_perm21`).

**Literature-linked results**

- *theorem, exact match* — Proof of the Füredi-Hajnal linear extremal bound for permutation-avoiding 0-1 matrices, Klazar's block-contraction reduction, and the Marcus-Tardos exponential avoidance bound. (28 declarations; Marcus & Tardos 2004; Füredi & Hajnal 1992; Klazar 2000)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Marcus & Tardos 2004](https://doi.org/10.1016/j.jcta.2004.04.002), *Excluded permutation matrices and the Stanley–Wilf conjecture*; [Füredi & Hajnal 1992](https://doi.org/10.1016/0012-365x(92)90316-8), *Davenport-Schinzel theory of matrices*; [Klazar 2000](https://doi.org/10.1007/978-3-662-04166-6_22), *The Füredi-Hajnal Conjecture Implies the Stanley-Wilf Conjecture*


### Brändén–Claesson Mesh Patterns and Bivincular Avoidance

`PaperLib.Combinatorics.PermutationPattern.MeshPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/MeshPattern.lean) · 49 public theorems · 15 definitions · 797 lines

Brändén–Claesson mesh patterns (`MeshPattern`), pairing a nonempty classical permutation pattern `pattern : PatternPerm` of size `k` with a subset `shaded` of shaded cells in the `(k + 1) × (k + 1)` grid `Fin (k + 1) × Fin (k + 1)`, computable containment and avoidance (`Equiv.Perm.ContainsMeshPattern`, `Equiv.Perm.AvoidsMeshPattern`) on `Equiv.Perm (Fin n)` for all `n : ℕ` (including `n = 0`), the canonical bivincular length-3 patterns `MeshPattern.perm123Star` (`123*`) and `MeshPattern.perm132Star` (`132*`), their exact consecutive-position / consecutive-value characterizations, and concrete `Perm (Fin 5)` witnesses.

**Main declarations**

- `MeshPattern`, `MeshPattern.ext`, `MeshPattern.instDecidableEq`, `MeshPattern.size`, `MeshPattern.perm`, `MeshPattern.ofPatternPerm`, `MeshPattern.colCells`, `MeshPattern.rowCells`: mesh patterns, extensionality, basic projections, unshaded classical embedding, and column/row cell strips.
- `MeshPattern.perm123Star`, `MeshPattern.perm132Star`: canonical bivincular length-3 mesh patterns with shaded column `2` and row `2`.
- `Equiv.Perm.InMeshColumn`, `Equiv.Perm.InMeshRow`, `Equiv.Perm.ContainsMeshPattern`, `Equiv.Perm.AvoidsMeshPattern`, computable `Decidable` instances, `Equiv.Perm.containsMeshPattern_ofPatternPerm_iff`, `Equiv.Perm.avoidsMeshPattern_ofPatternPerm_iff`, `Equiv.Perm.AvoidsMeshPattern.of_avoidsPattern`, `Equiv.Perm.not_containsMeshPattern_zero`, `Equiv.Perm.avoidsMeshPattern_zero`: mesh grid incidence, containment, and avoidance.
- `Equiv.Perm.containsMeshPattern_perm123Star_iff`, `Equiv.Perm.avoidsMeshPattern_perm123Star_iff`, `Equiv.Perm.containsMeshPattern_perm132Star_iff`, `Equiv.Perm.avoidsMeshPattern_perm132Star_iff`, `Equiv.Perm.AvoidsMeshPattern.perm123Star_of_perm123`, `Equiv.Perm.AvoidsMeshPattern.perm132Star_of_perm132`: index-value characterizations and classical-to-mesh avoidance implications for `123*` and `132*`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between mesh pattern containment and classical, vincular, and bivincular pattern avoidance across finite symmetric groups. (49 declarations; Brändén & Claesson 2011; Steingrímsson 2010; Bousquet-Mélou, Claesson, Dukes & Kitaev 2010)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Brändén & Claesson 2011](https://doi.org/10.37236/2001), *Mesh Patterns and the Expansion of Permutation Statistics as Sums of Permutation Patterns*; [Steingrímsson 2010](https://doi.org/10.1017/cbo9780511902499.007), *Generalized permutation patterns – a short survey*; [Bousquet-Mélou, Claesson, Dukes & Kitaev 2010](https://doi.org/10.1016/j.jcta.2009.12.007), *(2+2)-free posets, ascent sequences and pattern avoiding permutations*


### Mesh Patterns, Grid Box Coordinates, and Occurrences

`PaperLib.Combinatorics.PermutationPattern.MeshPattern.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/MeshPattern/Defs.lean) · 79 public theorems · 18 definitions · 691 lines

Foundational theory of Brändén–Claesson mesh patterns `p = (τ, R)` consisting of a nonempty classical permutation pattern `τ : PatternPerm` of size `k` together with a set `R` of forbidden unit grid squares in `{0, ..., k}²`. We develop symmetric and minus-antipodal shading classes, grid box coordinate maps (`meshBoxX`, `meshBoxY`, `meshBox`) with sharp interval characterizations, computable mesh pattern embeddings and occurrence counts (`MeshEmbedding`, `meshEmbeddings`, `meshCount`, `ContainsMesh`, `AvoidsMesh`) on `Equiv.Perm (Fin n)` for all `n : ℕ`, classical reduction, shading monotonicity, and concrete length-`3` benchmark witnesses.

**Main declarations**

- `Combinatorics.MeshPattern`, `Combinatorics.MeshPattern.classical`, `Combinatorics.MeshPattern.ofBoxes`, `Combinatorics.MeshPattern.IsSymmetricShading`, `Combinatorics.MeshPattern.IsMinusAntipodalShading`.
- `Equiv.Perm.meshBoxX`, `Equiv.Perm.meshBoxY`, `Equiv.Perm.meshBox`, `Equiv.Perm.lt_iff_val_lt_meshBoxX`..`Equiv.Perm.meshBoxY_eq_iff`.
- `Equiv.Perm.MeshEmbedding`, `Equiv.Perm.meshEmbeddings`, `Equiv.Perm.meshCount`, `Equiv.Perm.ContainsMesh`, `Equiv.Perm.AvoidsMesh`, `Equiv.Perm.meshEmbeddingClassicalEquiv`, `Equiv.Perm.meshCount_le_meshCount_of_subset`, `Combinatorics.MeshPattern.example123Mesh`.

**Literature-linked results**

- *theorem, exact match* — Sharp grid-box interval characterizations, embedding soundness and completeness lemmas, and shading-class properties for mesh patterns. (79 declarations; Brändén & Claesson 2011; Steingrímsson 2010; Claesson 2001)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Brändén & Claesson 2011](https://doi.org/10.37236/2001), *Mesh Patterns and the Expansion of Permutation Statistics as Sums of Permutation Patterns*; [Steingrímsson 2010](https://doi.org/10.1017/cbo9780511902499.007), *Generalized permutation patterns – a short survey*; [Claesson 2001](https://doi.org/10.1006/eujc.2001.0515), *Generalized Pattern Avoidance*


### Univariate and Joint Mesh Pattern Distributions and Generating Polynomials

`PaperLib.Combinatorics.PermutationPattern.MeshPattern.Distribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/MeshPattern/Distribution.lean) · 66 public theorems · 9 definitions · 552 lines

Univariate and bivariate occurrence distributions (`meshCountDist`, `jointMeshCount`) of mesh patterns across all symmetric groups `Equiv.Perm (Fin n)`, together with Wilf-equivalence (`IsWilfEquivalent`), equidistribution (`IsEquidistributed`), joint equidistribution (`IsJointEquidistributed`), pair joint-distribution equality (`SameJointDist`), their marginal hierarchy, bijective and involutive transfer criteria, and the canonical bivariate and univariate occurrence generating polynomials (`jointGenPoly`, `univarGenPoly`, `evalYOne`) in `MvPolynomial (Fin 2) ℤ` and `Polynomial ℤ`.

**Main declarations**

- `Combinatorics.MeshPattern.meshCountDist`, `Combinatorics.MeshPattern.jointMeshCount`, `Combinatorics.MeshPattern.sum_jointMeshCount_eq_meshCountDist`.
- `Combinatorics.MeshPattern.IsWilfEquivalent`, `Combinatorics.MeshPattern.IsEquidistributed`, `Combinatorics.MeshPattern.IsJointEquidistributed`, `Combinatorics.MeshPattern.SameJointDist`, `Combinatorics.MeshPattern.IsJointEquidistributed.isEquidistributed`, `Combinatorics.MeshPattern.IsEquidistributed.isWilfEquivalent`.
- `Combinatorics.MeshPattern.sameJointDist_of_equiv`, `Combinatorics.MeshPattern.isJointEquidistributed_of_equiv`, `Combinatorics.MeshPattern.isJointEquidistributed_of_involutive`, `Combinatorics.MeshPattern.isEquidistributed_of_equiv`, `Combinatorics.MeshPattern.isWilfEquivalent_of_equiv`.
- `Combinatorics.MeshPattern.jointGenPoly`, `Combinatorics.MeshPattern.univarGenPoly`, `Combinatorics.MeshPattern.evalYOne`, `Combinatorics.MeshPattern.coeff_jointGenPoly`, `Combinatorics.MeshPattern.coeff_univarGenPoly`, `Combinatorics.MeshPattern.jointGenPoly_eq_sum_range`, `Combinatorics.MeshPattern.univarGenPoly_eq_sum_range`, `Combinatorics.MeshPattern.evalYOne_jointGenPoly`.

**Literature-linked results**

- *theorem, close match* — Marginal hierarchy, bijective and involutive transport criteria, and generating-polynomial identities for mesh pattern occurrence distributions. (66 declarations; Brändén & Claesson 2011; Steingrímsson 2010)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Brändén & Claesson 2011](https://doi.org/10.37236/2001), *Mesh Patterns and the Expansion of Permutation Statistics as Sums of Permutation Patterns*; [Steingrímsson 2010](https://doi.org/10.1017/cbo9780511902499.007), *Generalized permutation patterns – a short survey*


### Dihedral Symmetries of Mesh Patterns and the Boxed-Corner Conjecture

`PaperLib.Combinatorics.PermutationPattern.MeshPattern.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/MeshPattern/Symmetry.lean) · 122 public theorems · 26 definitions · 902 lines

Flags: states conjecture(s)

Action of the dihedral group `D₄` (reversal, complement, reverse-complement, and inversion) on unit grid boxes in `{0, ..., k}²`, mesh patterns `p = (τ, R)`, and host permutations in `Equiv.Perm (Fin n)`, establishing group laws, shading-class invariance, box-coordinate covariance, mesh-embedding bijections, distribution and generating-polynomial invariance, reflection/diagonal joint-equidistribution criteria, and `BoxedCornerJointConjecture` (Lv and Zhang, 2026) with its reverse-complement reduction and verification for `n ≤ 4`.

**Main declarations**

- `Combinatorics.MeshPattern.reverseBoxEquiv`..`invBoxEquiv`, `reverse`..`inv`, `isSymmetricShading_inv_iff`..`isMinusAntipodalShading_revComplement_iff`.
- `Equiv.Perm.reverseOrderEmb`, `invOrderEmb`, `meshBox_reverseOrderEmb`..`meshBox_invOrderEmb`, `meshEmbeddingReverseEquiv`..`meshEmbeddingInvEquiv`, `meshCount_reverse`..`meshCount_inv`.
- `Combinatorics.MeshPattern.sameJointDist_reverse`..`jointGenPoly_inv`, `isJointEquidistributed_complement_of_shaded_eq`, `isJointEquidistributed_reverse_of_shaded_eq`, `isJointEquidistributed_revComplement_of_shaded_eq`, `isJointEquidistributed_of_complement_shaded`, `isJointEquidistributed_of_reverse_shaded`, `isJointEquidistributed_of_revComplement_shaded`, `isJointEquidistributed_inv_of_isSymmetricShading`, `BoxedCornerJointConjecture`, `boxedCornerJointConjecture_iff_lowerLeft`, `jointMeshCount_boxedCorner_le_four`.

**Literature-linked results**

- *theorem, close match* — Dihedral group laws, shading-class invariance, box-coordinate covariance, embedding bijections, and reflection/diagonal joint-equidistribution theorems for mesh patterns. (118 declarations; Brändén & Claesson 2011; Steingrímsson 2010; Claesson 2001)
- *conjecture, close match* — Open conjecture asserting joint equidistribution across all symmetric groups of both boxed-corner symmetric (123, 321) mesh pattern pairs. (1 declaration; Brändén & Claesson 2011; Steingrímsson 2010; Claesson 2001)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Brändén & Claesson 2011](https://doi.org/10.37236/2001), *Mesh Patterns and the Expansion of Permutation Statistics as Sums of Permutation Patterns*; [Steingrímsson 2010](https://doi.org/10.1017/cbo9780511902499.007), *Generalized permutation patterns – a short survey*; [Claesson 2001](https://doi.org/10.1006/eujc.2001.0515), *Generalized Pattern Avoidance*


### Normal Pattern Embeddings, Inverse-Run Word Encoding, and Smith's Fixed-Descent Möbius Theorem

`PaperLib.Combinatorics.PermutationPattern.NormalEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/NormalEmbedding.lean) · 36 public theorems · 8 definitions · 814 lines

This module develops Smith's theory of normal pattern embeddings and inverse-run word encodings for finite permutations, culminating in Smith's fixed-descent and fixed-inverse-descent Möbius formulas via Björner's subword Möbius formula (`PaperLib.Combinatorics.Words.SubwordPoset`):

- **Normal pattern embeddings**: `PatternEmbedding.IsNormal`, `PatternPerm.normalEmbeddings`, `PatternPerm.normalEmbeddingCount`, decidability, invariance under inversion (`PatternEmbedding.isNormal_invEmbeddingEquiv_iff`, `PatternPerm.normalEmbeddingCount_inv`), and equality with `embeddingCount` for permutations without ascending adjacencies.
- **Inverse-run word encoding**: `PatternPerm.invRunIndex` and `PatternPerm.invRunWord` mapping `PatternPerm` injectively into `Subword ℕ`, recovering value comparisons (`PatternPerm.perm_lt_iff_invRunWord`), identifying equal adjacent letters with ascending adjacencies (`PatternPerm.invRunWord_adj_eq_iff_isAscAdjacencyAt`), and characterizing normal embeddings when `ides = 1` via top/bottom positions (`PatternPerm.isNormal_iff_of_ides_eq_one`).
- **Fixed-descent embedding and interval isomorphisms**: for `σ.ides = π.ides`, the canonical normality-preserving bijection `PatternPerm.embeddingEquivSubwordEmbedding`, order equivalence `PatternPerm.le_iff_invRunWord_le_of_ides_eq`, and closed-interval order isomorphism `PatternPerm.IccOrderIsoSubwordIcc`.
- **Smith's fixed-descent Möbius formulas**: `PatternPerm.mu_eq_neg_one_pow_mul_normalEmbeddingCount_of_ides_eq`, `PatternPerm.mu_eq_neg_one_pow_mul_normalEmbeddingCount_of_des_eq`, and reverse-complement invariance of normal embedding counts at fixed `ides` (`PatternPerm.normalEmbeddingCount_revComplement_of_ides_eq`).

**Main declarations**

- `PatternEmbedding.IsNormal`, `PatternEmbedding.isNormal_iff`, `PatternEmbedding.instDecidablePredIsNormal`, `PatternEmbedding.isNormal_of_no_ascAdjacency`, `PatternEmbedding.isNormal_of_isAdjacencyFree`, `PatternEmbedding.isNormal_invEmbeddingEquiv_iff`.
- `PatternPerm.normalEmbeddings`, `PatternPerm.normalEmbeddingCount`, `PatternPerm.normalEmbeddingCount_le_embeddingCount`, `PatternPerm.normalEmbeddingCount_eq_embeddingCount_of_isAdjacencyFree`, `PatternPerm.normalEmbeddingCount_eq_zero_of_not_le`, `PatternPerm.normalEmbeddingCount_self`, `PatternPerm.normalEmbeddingCount_inv`.
- `PatternPerm.invRunIndex`, `PatternPerm.invRunWord`, `PatternPerm.invRunIndex_le_ides`, `PatternPerm.perm_lt_iff_invRunWord`, `PatternPerm.invRunWord_injective`, `PatternPerm.invRunWord_adj_eq_iff_isAscAdjacencyAt`, `PatternPerm.isAscAdjacencyAt_iff_same_kind_of_ides_eq_one`, `PatternPerm.isNormal_iff_of_ides_eq_one`.
- `PatternPerm.patternEmbeddingOfSubwordEmbedding`, `PatternPerm.embeddingEquivSubwordEmbedding`, `PatternPerm.isNormal_iff_subwordEmbedding_isNormal`, `PatternPerm.normalEmbeddingCount_eq_subword_normalEmbeddingCount`, `PatternPerm.le_iff_invRunWord_le_of_ides_eq`, `PatternPerm.IccOrderIsoSubwordIcc`.
- `PatternPerm.mu_eq_neg_one_pow_mul_normalEmbeddingCount_of_ides_eq`, `PatternPerm.mu_eq_neg_one_pow_mul_normalEmbeddingCount_of_des_eq`, `PatternPerm.normalEmbeddingCount_revComplement_of_ides_eq`.

**Literature-linked results**

- *theorem, close match* — Fixed-descent and fixed-inverse-descent Möbius function formulas derived via normal embeddings and subword-poset encodings. (36 declarations; Steingrímsson & Tenner 2010; Sagan & Vatter 2006; Burstein, Jelínek, Jelínková & Steingrímsson 2011)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Steingrímsson & Tenner 2010](https://doi.org/10.4310/joc.2010.v1.n1.a3), *The Möbius function of the permutation pattern poset*; [Sagan & Vatter 2006](https://doi.org/10.1007/s10801-006-0017-4), *The Möbius function of a composition poset*; [Burstein, Jelínek, Jelínková & Steingrímsson 2011](https://doi.org/10.1016/j.jcta.2011.06.002), *The Möbius function of separable and decomposable permutations*


### Partially Ordered Patterns, Linear Extensions, and Direct-Sum Avoidance

`PaperLib.Combinatorics.PermutationPattern.PartiallyOrderedPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/PartiallyOrderedPattern.lean) · 126 public theorems · 24 definitions · 1,360 lines

Theory of partially ordered patterns (POPs) in permutations (Kitaev, 2005; Kitaev, 2011; Gao and Kitaev, 2019), unifying families of classical permutation patterns by requiring a strict partial order of relative value comparisons across the positions of an occurrence, developed under standard Lean axioms:

- **Partially ordered patterns and position posets**: `PatternPerm.PartiallyOrderedPattern`, strict partial order properties (`lt_irrefl`, `lt_trans`, `lt_asymm`, `ne_of_lt`), the position poset wrapper `PatternPerm.PartiallyOrderedPattern.Poset`, and the mutually inverse constructors `ofPartialOrder` and `toPartialOrderFin` identifying partially ordered patterns of size `k > 0` with partial orders on `Fin k`.
- **Containment, avoidance, finite bases, and Wilf-equivalence**: `Equiv.Perm.ContainsPOP`, `Equiv.Perm.AvoidsPOP`, `PatternPerm.ContainsPOP`, `PatternPerm.AvoidsPOP`, finite-basis avoidance `Equiv.Perm.AvoidsFinset` and `PatternPerm.AvoidsFinset`, fixed-size avoidance classes `PatternPerm.avoidsOfSize`, `PatternPerm.avoidsFinsetOfSize`, and `PatternPerm.avoidsPOPOfSize` with `Equiv.Perm (Fin n)` subtype equivalences, and Wilf-equivalence predicates `PatternPerm.IsWilfEquivalentPOP`, `PatternPerm.IsWilfEquivalentFinset`, and `PatternPerm.IsWilfEquivalentPOPFinset` with bijective transfer criteria.
- **Linear extensions, classical pattern embedding, and downward closure**: `PatternPerm.PartiallyOrderedPattern.linearExtensions` (`linearExtensions_nonempty`, `containsPOP_iff_exists_linearExtensions`, `avoidsPOP_iff_avoidsFinset_linearExtensions`, `avoidsPOPOfSize_eq_avoidsFinsetOfSize_linearExtensions`, `card_avoidsPOPOfSize_of_eq`), classical pattern embedding `PatternPerm.toPOP` (`linearExtensions_toPOP`, `containsPOP_toPOP_iff`, `avoidsPOP_toPOP_iff`), downward closure (`AvoidsPOP.anti_left`, `AvoidsFinset.anti_left`), and small-size factorial enumeration.
- **Direct-sum avoidance closure and concrete witnesses**: `PatternPerm.avoidsPOP_directSum_iff_of_cut_inversion`, `PatternPerm.avoidsPOP_directSum_iff_of_last_lt_first`, `PatternPerm.avoidsFinset_directSum_iff`, and concrete witnesses `PatternPerm.popFourFirstGtThird` and `PatternPerm.popThreeLastLtFirst`.

**Main declarations**

- `PatternPerm.PartiallyOrderedPattern`, `PatternPerm.PartiallyOrderedPattern.Poset`, `PatternPerm.PartiallyOrderedPattern.ofPartialOrder`, `PatternPerm.PartiallyOrderedPattern.toPartialOrderFin`: partially ordered pattern carrier and round-trip equivalence with `PartialOrder (Fin k)`.
- `Equiv.Perm.ContainsPOP`, `Equiv.Perm.AvoidsPOP`, `PatternPerm.ContainsPOP`, `PatternPerm.AvoidsPOP`, `Equiv.Perm.AvoidsFinset`, `PatternPerm.AvoidsFinset`: POP and finite-basis containment and avoidance with computable `Decidable` instances.
- `PatternPerm.avoidsOfSize`, `PatternPerm.avoidsFinsetOfSize`, `PatternPerm.avoidsPOPOfSize`, `PatternPerm.avoidsOfSizeEquivPerm`, `PatternPerm.avoidsFinsetOfSizeEquivPerm`, `PatternPerm.avoidsPOPOfSizeEquivPerm`: fixed-size avoidance finsets and `Equiv.Perm (Fin n)` equivalences.
- `PatternPerm.IsWilfEquivalentPOP`, `PatternPerm.IsWilfEquivalentFinset`, `PatternPerm.IsWilfEquivalentPOPFinset`, `PatternPerm.isWilfEquivalentPOP_of_equiv`, `PatternPerm.isWilfEquivalentFinset_of_equiv`, `PatternPerm.isWilfEquivalentPOPFinset_of_equiv`: Wilf-equivalence relations and bijective criteria.
- `PatternPerm.PartiallyOrderedPattern.linearExtensions`, `PatternPerm.PartiallyOrderedPattern.linearExtensions_nonempty`, `PatternPerm.containsPOP_iff_exists_linearExtensions`, `PatternPerm.avoidsPOP_iff_avoidsFinset_linearExtensions`, `PatternPerm.avoidsPOPOfSize_eq_avoidsFinsetOfSize_linearExtensions`, `PatternPerm.card_avoidsPOPOfSize_of_eq`, `PatternPerm.toPOP`, `PatternPerm.linearExtensions_toPOP`, `PatternPerm.containsPOP_toPOP_iff`, `PatternPerm.avoidsPOP_toPOP_iff`: linear-extension reduction and classical pattern bridge.
- `PatternPerm.AvoidsPOP.anti_left`, `PatternPerm.avoidsPOP_of_size_lt`, `PatternPerm.card_avoidsPOPOfSize_of_lt`, `PatternPerm.card_avoidsFinsetOfSize_of_lt`, `PatternPerm.avoidsPOP_directSum_iff_of_cut_inversion`, `PatternPerm.avoidsPOP_directSum_iff_of_last_lt_first`, `PatternPerm.avoidsFinset_directSum_iff`: downward closure, small-size counts, and direct-sum avoidance closure.
- `PatternPerm.popFourFirstGtThird`, `PatternPerm.popThreeLastLtFirst`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Equivalence of POP avoidance with simultaneous avoidance of linear extensions, direct-sum preservation, and poset-equivalence invariance theorems. (126 declarations; Kitaev 2005; Kitaev & Mansour 2003; Gao & Kitaev 2019; Brightwell & Winkler 1991)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Kitaev 2005](https://doi.org/10.1016/j.disc.2004.03.017), *Partially ordered generalized patterns*; [Kitaev & Mansour 2003](https://doi.org/10.1007/s00026-003-0181-3), *Partially Ordered Generalized Patterns and k-ary Words*; [Gao & Kitaev 2019](https://doi.org/10.37236/8605), *On Partially Ordered Patterns of Length 4 and 5 in Permutations*; [Brightwell & Winkler 1991](https://doi.org/10.1007/bf00383444), *Counting linear extensions*; [Brightwell & Winkler 1991](https://doi.org/10.1145/103418.103441), *Counting linear extensions is #P-complete*


### Permutation Deletion, Subset Erasure, Inclusion–Exclusion, and Block Standardization

`PaperLib.Combinatorics.PermutationPattern.PosetDeletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/PosetDeletion.lean) · 47 public theorems · 12 definitions · 872 lines

Structural operations on permutations used in partially ordered pattern avoidance: single-position and single-value deletion/insertion equivalences (`Equiv.Perm.deletePos`, `Equiv.Perm.deleteVal`, `Equiv.Perm.insertPosVal`, `Equiv.Perm.deletePosEquiv`, `Equiv.Perm.deleteValEquiv`), arbitrary value-subset erasure (`Equiv.Perm.eraseValues`, `Equiv.Perm.eraseValuesEquiv`, `PosetPattern.card_avoidFinset_filter_mem`), finite inclusion–exclusion (`Finset.card_filter_forall_not_mem`, `Finset.card_filter_eq_sum_powerset_nonempty`, `Finset.card_filter_eq_sum_Icc_choose`), and contiguous block standardization bridges (`Equiv.Perm.AvoidsPosetPattern.blockStandardize`, `PosetPattern.card_filter_blockStandardize_two`).

**Main declarations**

- `Equiv.Perm.deletePos`, `Equiv.Perm.deleteVal`, `Equiv.Perm.insertPosVal`, `Equiv.Perm.deletePosEquiv`, `Equiv.Perm.deleteValEquiv`: computable deletion and insertion of a single element in `Equiv.Perm (Fin (n + 1))`, preserving relative order and POP avoidance.
- `Equiv.Perm.eraseValues`, `Equiv.Perm.eraseValuesPos`, `Equiv.Perm.eraseValuesEquiv`, `Equiv.Perm.AvoidsPosetPattern.eraseValues`, `PosetPattern.card_avoidFinset_filter_mem`: simultaneous erasure of a prescribed finset of values and exact descending-factorial counting equivalence.
- `Finset.card_filter_forall_not_mem`, `Finset.card_filter_eq_sum_powerset_nonempty`, `Finset.card_filter_eq_sum_Icc_choose`: general and symmetric finite inclusion–exclusion over `L.powerset`.
- `Equiv.Perm.blockStandardize_blockStandardize`, `Equiv.Perm.containsPosetPattern_blockStandardize_zero_iff`, `Equiv.Perm.AvoidsPosetPattern.blockStandardize`, `PosetPattern.card_filter_blockStandardize_two`: bridges between POP containment/avoidance and `Equiv.Perm.blockStandardize`.

**Literature-linked results**

- *theorem, close match* — Bijective deletion-insertion identities, subset-erasure compatibility, finite inclusion-exclusion formulas, and block-standardization lemmas for pattern avoidance. (48 declarations; Björklund, Husfeldt & Koivisto 2009; Kitaev 2005; Gao & Kitaev 2019)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Björklund, Husfeldt & Koivisto 2009](https://doi.org/10.1137/070683933), *Set Partitioning via Inclusion-Exclusion*; [Kitaev 2005](https://doi.org/10.1016/j.disc.2004.03.017), *Partially ordered generalized patterns*; [Gao & Kitaev 2019](https://doi.org/10.37236/8605), *On Partially Ordered Patterns of Length 4 and 5 in Permutations*


### Partially Ordered Permutation Patterns

`PaperLib.Combinatorics.PermutationPattern.PosetPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/PosetPattern.lean) · 89 public theorems · 23 definitions · 936 lines

Foundational theory of partially ordered permutation patterns (`PosetPattern`) under standard Lean axioms, defined by finite nonempty labeled partially ordered sets on `Fin k` (`k = predSize + 1`), embeddings and avoidance in permutations (`Equiv.Perm.ContainsPosetPattern`, `Equiv.Perm.AvoidsPosetPattern`), comparability and Hasse graphs with the bipartite-pattern characterization (no $3$-chains), complete bipartite patterns `PosetPattern.completeBipartite`, classical pattern embedding `PosetPattern.ofPatternPerm`, label-complement (`PosetPattern.complement`) and order-dual (`PosetPattern.dual`) symmetries, avoidance counting (`PosetPattern.avoidCount`), ordinary and exponential generating functions (`PosetPattern.avoidOgf`, `PosetPattern.avoidEgf`), and Wilf-equivalence (`PosetPattern.IsWilfEquivalent`).

**Main declarations**

- `PosetPattern`, `PosetPattern.size`, `PosetPattern.size_pos`, `PosetPattern.le`, `PosetPattern.lt`, `PosetPattern.eq_of_size_eq`, `PosetPattern.eq_of_size_eq_lt`, `PosetPattern.ext_iff`, `PosetPattern.ofPartialOrder`, `PosetPattern.ofStrictRel`: core labeled poset pattern type and constructors.
- `PosetPattern.ofPatternPerm`, `PosetPattern.completeBipartite`, `PosetPattern.complement`, `PosetPattern.dual`: classical patterns as linear posets, complete bipartite POPs, and trivial label-complement and order-dual operations.
- `PosetPattern.comparabilityGraph`, `PosetPattern.hasseGraph`, `PosetPattern.IsBipartite`, `PosetPattern.isBipartite_iff_not_exists_chain_three`, `PosetPattern.hasseGraph_eq_comparabilityGraph_of_isBipartite`, `PosetPattern.isBipartite_completeBipartite`: comparability and Hasse graphs of a POP and the equivalence between graph bipartiteness and having no $3$-chain.
- `PosetPattern.IsEmbedding`, `Equiv.Perm.ContainsPosetPattern`, `Equiv.Perm.AvoidsPosetPattern`, `Equiv.Perm.avoidsPosetPattern_ofPatternPerm_iff`, `Equiv.Perm.avoidsPosetPattern_mul_revPerm_iff`, `Equiv.Perm.avoidsPosetPattern_revPerm_mul_iff`, `Equiv.Perm.avoidsPosetPattern_revComplement_iff`, `Equiv.Perm.avoidsPosetPattern_completeBipartite_iff`: pattern embeddings, avoidance, bridge to classical permutation patterns, and trivial bijection transport.
- `PosetPattern.avoidFinset`, `PosetPattern.avoidCount`, `PosetPattern.avoidOgf`, `PosetPattern.avoidEgf`, `PosetPattern.IsWilfEquivalent`, `PosetPattern.isWilfEquivalent_complement`, `PosetPattern.isWilfEquivalent_dual`, `PosetPattern.isWilfEquivalent_iff_avoidOgf_eq`, `PosetPattern.isWilfEquivalent_iff_avoidEgf_eq`: avoidance enumeration, generating functions, and Wilf-equivalence.

**Literature-linked results**

- *theorem, exact match* — Bipartite-pattern characterization via absence of 3-chains, structural properties of complete bipartite poset patterns, and exponential generating function identities. (89 declarations; Kitaev 2005; Kitaev & Mansour 2003; Gao & Kitaev 2019)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Kitaev 2005](https://doi.org/10.1016/j.disc.2004.03.017), *Partially ordered generalized patterns*; [Kitaev & Mansour 2003](https://doi.org/10.1007/s00026-003-0181-3), *Partially Ordered Generalized Patterns and k-ary Words*; [Gao & Kitaev 2019](https://doi.org/10.37236/8605), *On Partially Ordered Patterns of Length 4 and 5 in Permutations*


### Permutation Record Statistics, Dihedral Symmetries, and Direct Sum Laws

`PaperLib.Combinatorics.PermutationPattern.RecordStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/RecordStatistics.lean) · 168 public theorems · 22 definitions · 954 lines

Classical left-to-right and right-to-left maximum and minimum record statistics (`lmax`, `rmax`, `lmin`, `rmin`) on `Equiv.Perm (Fin n)` and nonempty finite permutations `PatternPerm`, together with the complementary ascent statistic (`PatternPerm.ascentSet`, `PatternPerm.asc`), boundary memberships and sharp range bounds, complete dihedral transformation laws under reversal, complement, reverse-complement, and group inversion, direct-sum and top-adjunction formulas, and computable benchmark evaluations.

**Main declarations**

- `Equiv.Perm.IsLeftToRightMaxAt`, `Equiv.Perm.IsRightToLeftMaxAt`, `Equiv.Perm.IsLeftToRightMinAt`, `Equiv.Perm.IsRightToLeftMinAt`: record position predicates on `Equiv.Perm (Fin n)` with computable `Decidable` instances.
- `Equiv.Perm.lmaxSet`, `Equiv.Perm.rmaxSet`, `Equiv.Perm.lminSet`, `Equiv.Perm.rminSet`, `Equiv.Perm.lmax`, `Equiv.Perm.rmax`, `Equiv.Perm.lmin`, `Equiv.Perm.rmin`: record position finsets and counts on `Equiv.Perm (Fin n)`, boundary index and global-extremum memberships, sharp range bounds `1 ≤ st σ ∧ st σ ≤ n` for `0 < n`, and `Equiv.Perm.ascentCount_add_descentCount`.
- `PatternPerm.ascentSet`, `PatternPerm.asc`, `PatternPerm.asc_add_des`, `PatternPerm.lmaxSet`, `PatternPerm.rmaxSet`, `PatternPerm.lminSet`, `PatternPerm.rminSet`, `PatternPerm.lmax`, `PatternPerm.rmax`, `PatternPerm.lmin`, `PatternPerm.rmin`: ascent and record statistics on `PatternPerm` with `ofPerm` bridges, `perm1` evaluations, and `1 ≤ st π ≤ π.size` bounds.
- Dihedral transformation laws on `Equiv.Perm (Fin n)` (`*_mul_revPerm`, `*_revPerm_mul`, `*_revPerm_mul_revPerm`, `*_inv`) and `PatternPerm` (`*_reverse`, `des_reverse_eq_asc`, `*_complement`, `des_complement_eq_asc`, `*_revComplement`, `*_inv`).
- Direct-sum and top-adjunction formulas (`PatternPerm.revComplement_directSum`, `PatternPerm.asc_directSum`, `PatternPerm.lmax_directSum`, `PatternPerm.rmax_directSum`, `PatternPerm.lmin_directSum`, `PatternPerm.rmin_directSum`, and `*_appendTop` specializations), alongside computable benchmark evaluations on `PatternPerm.ofList`.

**Literature-linked results**

- *theorem, exact match* — Boundary memberships, sharp range bounds, complete dihedral transformation laws, and direct-sum additivity formulas for permutation record statistics. (168 declarations; Simion & Schmidt 1985; Claesson & Kitaev 2008; Dumont 1974)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*; [Claesson & Kitaev 2008](https://doi.org/10.46298/dmtcs.3594), *Classification of bijections between 321- and 132-avoiding permutations*; [Dumont 1974](https://doi.org/10.1215/s0012-7094-74-04134-9), *Interprétations combinatoires des nombres de Genocchi*


### Regev's Monotone Stanley–Wilf Limit

`PaperLib.Combinatorics.PermutationPattern.RegevMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/RegevMonotone.lean) · 4 public theorems · 2 definitions · 468 lines

Regev's asymptotic formula `L(12⋯k) = L(k⋯21) = (k - 1)²` for the Stanley–Wilf growth rate of monotone patterns. The upper bound `|S_n(12⋯k)| ≤ ((k - 1)²)^n` is proved via Patience-Sorting level colorings and uniqueness of `12`-avoiding Ferrers-board transversals; the lower bound uses Robinson–Schensted–Knuth on `q × (k - 1)` rectangles, the Frobenius–hook `β`-number identity, and multinomial peak estimates.

**Main declarations**

- `PatternPerm.card_avoidsPattern_increasingPerm_le`: explicit `((k - 1) ^ 2) ^ n` upper bound on `12⋯k`-avoiding permutations of length `n` for `k ≥ 2`.
- `PatternPerm.stanleyWilfLimit_increasingPerm`: `L(12⋯k) = (k - 1)²` for all `k ≥ 1`.
- `PatternPerm.stanleyWilfLimit_decreasingPerm`: `L(k⋯21) = (k - 1)²` for all `k ≥ 1`.
- `PatternPerm.regevMonotone_witnesses`: concrete evaluations for `increasingPerm` (`k = 1, 2, 3, 4`) and `decreasingPerm 4`, together with the finite bound `|S_3(1234)| ≤ 729`.

**Literature-linked results**

- *theorem, exact match* — Non-asymptotic patience-sorting upper bound, RSK rectangle lower bound, and Regev's exact Stanley-Wilf growth-rate formula L(12...k) = L(k...21) = (k - 1)^2. (4 declarations; Regev 1981; Schensted 1961; Arratia 1999)

**Sources**: [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Regev 1981](https://doi.org/10.1016/0001-8708(81)90012-8), *Asymptotic values for degrees associated with strips of young diagrams*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Arratia 1999](https://doi.org/10.37236/1477), *On the Stanley-Wilf Conjecture for the Number of Permutations Avoiding a Given Pattern*


### Schensted's Decreasing-Subsequence Theorem via Knuth Equivalence

`PaperLib.Combinatorics.PermutationPattern.SchenstedDecreasing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SchenstedDecreasing.lean) · 7 public theorems · 0 definitions · 320 lines

Establishes **Schensted's decreasing-subsequence theorem** for arbitrary words over a `[LinearOrder α]` (without requiring duplicate-freeness) by showing that elementary Knuth moves (`Plactic.KnuthStep`) and Knuth equivalence (`Plactic.KnuthEquiv`) preserve the existence of a strictly decreasing subsequence of any given length `n`. Applying this invariance to `Plactic.knuthEquiv_rowReadingWord_insertionTableau` reduces any word `w` to the row reading word of `Plactic.insertionTableau w`, where weakly increasing rows allow at most one entry per row in any strictly decreasing subsequence while the first entries of the rows (read from bottom to top) form a strictly decreasing subsequence whose length equals `(Plactic.insertionTableau w).length`.

**Main declarations**

- `Plactic.KnuthStep.exists_sublist_pairwise_gt_iff`: an elementary Knuth step preserves the existence of a strictly decreasing subsequence of length `n`.
- `Plactic.KnuthEquiv.exists_sublist_pairwise_gt_iff`: Knuth equivalence preserves the existence of a strictly decreasing subsequence of length `n`.
- `Plactic.exists_sortedGT_sublist_length_iff_le_length_insertionTableau`: a word `w` has a strictly decreasing subsequence of length `n` iff `n ≤ (Plactic.insertionTableau w).length`.
- `List.exists_sortedGT_sublist_length_iff_le_length_robinsonSchensted_fst`: word-level formulation in terms of `(TauCeti.robinsonSchensted w).1.length`.
- `Plactic.schensted_decreasing_witness_three_one_two`, `Plactic.schensted_decreasing_witness_two_three_one_zero`, and `Plactic.schensted_decreasing_witness_repeated`: concrete non-vacuity and extremal witnesses on `List ℕ` (including words with repeated letters).

**Literature-linked results**

- *theorem, exact match* — Invariance of maximum strictly decreasing subsequence length under elementary Knuth moves and proof of Schensted's decreasing-subsequence theorem for arbitrary linearly ordered words. (7 declarations; Schensted 1961; Knuth 1970)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### The Monotone Schröder Permutation Pattern Orbit

`PaperLib.Combinatorics.PermutationPattern.SchroderOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SchroderOrbit.lean) · 80 public theorems · 10 definitions · 824 lines

Canonical length-4 patterns of the monotone-containing large Schröder symmetry orbit (`perm1234`, `perm2134`, `perm4321`, `perm4312`, alongside `perm3421` and `perm1243`), their complete dihedral symmetry identities, 4-index containment and avoidance characterizations on `PatternPerm` and `Equiv.Perm (Fin n)`, explicit reversal, complement, and reverse-complement bijections among the four orbit pairs `(1234, 2134)`, `(4321, 4312)`, `(4321, 3421)`, and `(1234, 1243)`, the right-active generating tree governed by `first123Or213End` and `rightActiveSiteCount`, and Kremer's enumeration theorem: `|S_{n+1}(1234, 2134)| = |S_{n+1}(4321, 4312)| = |S_{n+1}(4321, 3421)|` `= |S_{n+1}(1234, 1243)| = Nat.largeSchroder n`.

**Main declarations**

- `PatternPerm.perm1234`, `PatternPerm.perm2134`, `PatternPerm.perm4321`, `PatternPerm.perm4312`, `size_perm*`, `val_perm_perm*`, and dihedral identities (`reverse_perm*`, `complement_perm*`, `revComplement_perm*`, `inv_perm*` including `perm3421` and `perm1243`).
- `PatternPerm.perm1234_le_iff`, `avoids_perm1234_iff`, `perm2134_le_iff`, `avoids_perm2134_iff`, `perm1234_le_or_perm2134_le_iff`, `avoids_perm1234_and_perm2134_iff`, `perm4321_le_iff`, `avoids_perm4321_iff`, `perm4312_le_iff`, `avoids_perm4312_iff`, and `Equiv.Perm` counterparts.
- `Equiv.Perm.avoids1234And2134Equiv4321And4312`, `Equiv.Perm.avoids1234And2134Equiv4321And3421`, `Equiv.Perm.avoids1234And2134Equiv1234And1243`, and `card_avoids_perm1234_perm2134_eq_*`.
- `Equiv.Perm.first123Or213End`, `Equiv.Perm.rightActiveSiteCount`, `Equiv.Perm.one_le_first123Or213End`, `Equiv.Perm.first123Or213End_le`, `Equiv.Perm.two_le_rightActiveSiteCount`, `Equiv.Perm.first123Or213End_fin1`, `Equiv.Perm.rightActiveSiteCount_fin1`, `Equiv.Perm.deleteMax_avoids_perm1234_perm2134`, `Equiv.Perm.insertMax_avoids_perm1234_perm2134_iff`, `Equiv.Perm.first123Or213End_insertMax`, `Equiv.Perm.rightActiveSiteCount_insertMax`, `Equiv.Perm.sum_schroderTreeCount_avoids_perm1234_perm2134`.
- `Equiv.Perm.card_avoids_perm1234_perm2134`, `Equiv.Perm.card_avoids_perm4321_perm4312`, `Equiv.Perm.card_avoids_perm4321_perm3421`, `Equiv.Perm.card_avoids_perm1234_perm1243`, and concrete witnesses (`perm1234_witness_fin4`, `perm2134_witness_fin4`, `revPerm_avoidsPattern_schroderOrbit_fin4`).

**Literature-linked results**

- *theorem, exact match* — Complete dihedral symmetry identities, 4-index avoidance characterizations, and explicit bijections among the monotone-containing large Schröder pattern pairs. (80 declarations; Kremer 2000; Kremer 2003; West 1995)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kremer 2000](https://doi.org/10.1016/s0012-365x(99)00302-7), *Permutations with forbidden subsequences and a generalized Schröder number*; [Kremer 2003](https://doi.org/10.1016/s0012-365x(03)00124-9), *Postscript: “Permutations with forbidden subsequences and a generalized Schröder number” [Discrete Mathematics 218 (2000) 121–130]*; [West 1995](https://doi.org/10.1016/0012-365x(94)00067-1), *Generating trees and the Catalan and Schröder numbers*


### Schröder Permutation Pattern Classes

`PaperLib.Combinatorics.PermutationPattern.SchroderPatterns` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SchroderPatterns.lean) · 100 public theorems · 15 definitions · 992 lines

Canonical length-4 patterns of the large Schröder symmetry orbit (`perm1432`, `perm1423`, `perm2341`, `perm3241`, `perm4123`, `perm4213`), their dihedral identities, 4-index containment and avoidance characterizations on `PatternPerm` and `Equiv.Perm (Fin n)`, extremal `{1432, 1423}` and `1432` witnesses, reversal and inverse bijections, the formal power series equations for the West–Kremer generating tree, and the Gire–Kremer enumeration theorem: `|S_{n+1}(4123, 4213)| = |S_{n+1}(2341, 3241)| = |S_{n+1}(1432, 1423)| = Nat.largeSchroder n`.

**Main declarations**

- `PatternPerm.perm1432`, `perm1423`, `perm2341`, `perm3241`, `perm4123`, `perm4213`, their dihedral identities, and 4-index characterizations on `PatternPerm` and `Equiv.Perm (Fin n)`.
- `Equiv.Perm.exists_extremal_perm1432_or_perm1423_witness`, `Equiv.Perm.exists_extremal_perm1432_witness`: minimal-gap extremal witnesses.
- `Equiv.Perm.avoids1432And1423Equiv2341And3241`, `Equiv.Perm.avoids2341And3241Equiv4123And4213`: explicit reversal and inverse bijections.
- `Nat.schroderTreeCount`, `Nat.largeSchroderSeries`, `Nat.largeSchroderSeries_quadratic_eq`, `Nat.largeSchroderSeries_discriminant_eq`, `Nat.coeff_largeSchroderTreeSeries`, `Nat.schroderTreeCount_zero_right`, `Nat.largeSchroder_three`..`Nat.largeSchroder_eight`.
- `Equiv.Perm.insertMax`, `Equiv.Perm.deleteMax`, `Equiv.Perm.last123Or213Start`, `Equiv.Perm.activeSiteCount`, `Equiv.Perm.insertMax_avoids_perm4123_perm4213_iff`, `Equiv.Perm.last123Or213Start_insertMax`, `Equiv.Perm.activeSiteCount_insertMax`, `Equiv.Perm.card_avoids_perm4123_perm4213`, `Equiv.Perm.card_avoids_perm2341_perm3241`, `Equiv.Perm.card_avoids_perm1432_perm1423`.

**Literature-linked results**

- *theorem, exact match* — Dihedral identities, 4-index characterizations, extremal witnesses, generating-tree functional equations, and Gire-Kremer large Schröder enumeration theorems. (100 declarations; Kremer 2000; West 1995; Shapiro & Stephens 1991)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Kremer 2000](https://doi.org/10.1016/s0012-365x(99)00302-7), *Permutations with forbidden subsequences and a generalized Schröder number*; [West 1995](https://doi.org/10.1016/0012-365x(94)00067-1), *Generating trees and the Catalan and Schröder numbers*; [Shapiro & Stephens 1991](https://doi.org/10.1137/0404025), *Bootstrap Percolation, the Schröder Numbers, and the N -Kings Problem*


### Scrambling Permutation Families, First-Element Covering, and Spencer's Bounds

`PaperLib.Combinatorics.PermutationPattern.Scrambling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Scrambling.lean) · 46 public theorems · 10 definitions · 1,110 lines

Flags: 2 formalization caveats

This module develops the extremal theory of value-scrambling and first-element covering permutation families under standard Lean axioms, combining Levenshtein's exact construction at `n = k + 1` with Spencer's (1971) probabilistic and explicit binary-lexicographic bounds.

**Main declarations**

- `Equiv.Perm.IsScramblingFamily`, `Equiv.Perm.isScramblingFamily_def`, `Equiv.Perm.isScramblingFamily_iff`, `Equiv.Perm.scramblingNumber`, `Equiv.Perm.scramblingNumber_def`: value-scrambling families (`k`-scrambling) in `Perm (Fin n)` and the minimal cardinality `f_k(n) = scramblingNumber k n`.
- `Equiv.Perm.IsScramblingFamily.mono`, `Equiv.Perm.IsScramblingFamily.of_le_of_le`, `Equiv.Perm.isScramblingFamily_univ`, `Equiv.Perm.IsScramblingFamily.card_ge_factorial`, `Equiv.Perm.exists_isScramblingFamily_card_eq_scramblingNumber`, `Equiv.Perm.IsScramblingFamily.scramblingNumber_le`, `Equiv.Perm.scramblingNumber_mono_right`, `Equiv.Perm.scramblingNumber_mono_left`, `Equiv.Perm.factorial_le_scramblingNumber`, `Equiv.Perm.scramblingNumber_eq_zero_iff`, `Equiv.Perm.scramblingNumber_zero_left`, `Equiv.Perm.scramblingNumber_one_left`, `Equiv.Perm.scramblingNumber_self`, `Equiv.Perm.scramblingNumber_succ`: basic API, monotonicity, factorial lower bound, and exact small-parameter evaluations (`scramblingNumber k k = k!`, `scramblingNumber k (k + 1) = k!`).
- `Equiv.Perm.card_univ_filter_valueSubperm_eq`, `Equiv.Perm.exists_isScramblingFamily_of_prob_lt`, `Equiv.Perm.scramblingNumber_le_explicit`, `Equiv.Perm.scramblingNumber_le_mul_logb`, `Equiv.Perm.scramblingNumber_bigO`: uniform fiber cardinality `n! / |X|!`, union-bound counting criterion, and Spencer's `O_k(log n)` upper bound on `scramblingNumber k n`.
- `Equiv.Perm.IsFirstCoveringFamily`, `Equiv.Perm.isFirstCoveringFamily_def`, `Equiv.Perm.isFirstCoveringFamily_iff`, `Equiv.Perm.firstCoveringMin`, `Equiv.Perm.firstCoveringMin_def`: families in which every element of every `k`-subset appears first among the subset in at least one permutation, and their minimum size `firstCoveringMin`.
- `Equiv.Perm.IsFirstCoveringFamily.mono`, `Equiv.Perm.IsFirstCoveringFamily.of_le_of_le`, `Equiv.Perm.isFirstCoveringFamily_univ`, `Equiv.Perm.IsFirstCoveringFamily.card_ge`, `Equiv.Perm.IsScramblingFamily.isFirstCoveringFamily`, `Equiv.Perm.IsFirstCoveringFamily.firstCoveringMin_le`, `Equiv.Perm.exists_isFirstCoveringFamily_card_eq`, `Equiv.Perm.firstCoveringMin_le_scramblingNumber`, `Equiv.Perm.le_firstCoveringMin`, `Equiv.Perm.firstCoveringMin_mono_right`, `Equiv.Perm.firstCoveringMin_eq_zero_iff`, `Equiv.Perm.firstCoveringMin_zero_left`, `Equiv.Perm.firstCoveringMin_one_left`, `Equiv.Perm.firstCoveringMin_two_left`: basic API, comparison with `scramblingNumber`, and exact small-`k` evaluations (`firstCoveringMin 2 n = 2`).
- `Equiv.Perm.exists_isFirstCoveringFamily_card_le`, `Equiv.Perm.firstCoveringMin_le_explicit`, `Equiv.Perm.firstCoveringMin_le_mul_logb_logb`, `Equiv.Perm.firstCoveringMin_bigO`: Spencer's binary-digit `(k - 1)`-shattering construction yielding the `O_k(log log n)` bound on `firstCoveringMin k n`.
- `Equiv.Perm.exists_isScramblingFamily_nontrivial`, `Equiv.Perm.exists_not_isScramblingFamily_nontrivial`, `Equiv.Perm.exists_not_isFirstCoveringFamily_nontrivial`: concrete separating witnesses on `Fin 4`.

**Literature-linked results**

- *theorem, exact match* — Exact construction at n = k + 1, Spencer's probabilistic upper bound, and explicit binary-lexicographic bounds for scrambling and first-covering permutation families. (46 declarations; Spencer 1972; Nguyen, Cai & Siegel 2024)

**Sources**: [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Spencer 1972](https://doi.org/10.1007/bf01896428), *Minimal scrambling sets of simple orders*; [Nguyen, Cai & Siegel 2024](https://doi.org/10.1109/tit.2024.3417894), *A New Version of q-Ary Varshamov-Tenengolts Codes With More Efficient Encoders: The Differential VT Codes and The Differential Shifted VT Codes*


### Inversion Graphs of Separable Permutations and Binary Cotrees

`PaperLib.Combinatorics.PermutationPattern.Separable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Separable.lean) · 28 public theorems · 26 definitions · 1,314 lines

Flags: 1 formalization caveat

Inversion graphs of permutations, their correspondence with cographs (`P₄`-free graphs), and binary cotree enumeration and `⊕` (`0`-decoration) invariance:

1. **Inversion graphs (`PatternPerm.inversionGraph`)**: simple graph on `Fin π.size` whose edges are inversions of `π`, commuting with direct sum (`⊕g`), skew sum (`SimpleGraph.join`), and complement (`ᶜ`), pulling back along `PatternEmbedding`, and yielding `π.inversionGraph.IsCograph ↔ π.IsSeparablePerm` via explicit `pathGraph 4` isomorphisms onto `perm2413.inversionGraph` and `perm3142.inversionGraph`.
2. **Binary cotrees (`SignedBinTree.evalGraph`, `SignedIncBinTree.evalGraph`)**: interpreting `true` (`0`/`⊕`) as `⊕g` and `false` (`1`/`⊖`) as `SimpleGraph.join`, proving `T.evalGraph ≃g T.evalPerm.inversionGraph`, and proving invariance of the `0`-decoration count across isomorphic binary cotrees (`plusCount_eq_of_evalGraph_iso`).
3. **Cograph invariants and fiber identity (`SimpleGraph.cographZeroCount`, `incCotreeCount`)**: constructing binary cotrees for every nonempty finite cograph, proving `H.cographZeroCount = π.size - 1 - π.des` for every separable `π` with `π.inversionGraph ≃g H`, establishing the exact fiber sum identity `∑ π ∈ permsOfSize n with π.inversionGraph ≃g H, π.incBinTreeCount = H.incCotreeCount`, and giving concrete `[Nontrivial]` witnesses on `perm3412`, `perm2413`, `perm12`, `⊥`, `⊤`, `cycleGraph 4`, and `pathGraph 4`.

**Main declarations**

- `PatternPerm.inversionGraph`, `PatternPerm.inversionGraph_def`, `PatternPerm.inversionGraph_adj`, `PatternPerm.inversionGraphDirectSumIso`, `PatternPerm.inversionGraphSkewSumIso`, `PatternPerm.inversionGraphComplementIso`, `PatternEmbedding.toInversionGraphEmbedding`, `PatternPerm.isCograph_inversionGraph_of_isSeparablePerm`, `PatternPerm.isCograph_inversionGraph_iff_isSeparablePerm`, `PatternPerm.isCotree_inversionGraph_of_isSeparablePerm`.
- `SignedBinTree.evalGraphType`, `SignedBinTree.evalGraphRaw`, `SignedBinTree.evalGraph`, `SignedBinTree.evalGraphIsoInversionGraph`, `SignedBinTree.flipSigns`, `SignedBinTree.plusCount_eq_of_evalGraphRaw_iso`, `SignedBinTree.plusCount_eq_of_evalGraph_iso`.
- `SignedIncBinTree.evalGraph`, `SignedIncBinTree.evalGraphIsoInversionGraph`, `SignedIncBinTree.plusCount_eq_of_evalGraph_iso`.
- `SimpleGraph.exists_signedIncBinTree_evalGraph_iso`, `SimpleGraph.isCograph_iff_exists_signedIncBinTree_evalGraph_iso`, `SimpleGraph.cographZeroCount`, `SimpleGraph.cographZeroCount_eq_plusCount_of_evalGraph_iso`, `SimpleGraph.cographZeroCount_eq_zero_of_not_isCograph`, `SimpleGraph.cographZeroCount_eq_sub_des_of_isSeparablePerm`, `SimpleGraph.cographZeroCount_eq_sub_des`, `SimpleGraph.incCotreeCount`, `SimpleGraph.incCotreeCount_pos_iff_isCograph`, `SimpleGraph.sum_incBinTreeCount_inversionGraph_iso`.

**Literature-linked results**

- *theorem, exact match* — Correspondence between separable permutations and cographs via inversion graphs, functoriality under direct/skew sums and complements, and binary cotree fiber invariance. (28 declarations; Corneil, Lerchs & Stewart Burlingham 1981; Bose, Buss & Lubiw 1998; Albert, Atkinson & Vatter 2011)

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Corneil, Lerchs & Stewart Burlingham 1981](https://doi.org/10.1016/0166-218x(81)90013-5), *Complement reducible graphs*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*; [Yugandhar & Saxena 2004](https://doi.org/10.1016/j.dam.2004.10.004), *Parallel algorithms for separable permutations*; [Albert, Atkinson & Vatter 2011](https://doi.org/10.1112/blms/bdr022), *Subclasses of the separable permutations*


### Separable Derangements

`PaperLib.Combinatorics.PermutationPattern.SeparableDerangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SeparableDerangement.lean) · 30 public theorems · 4 definitions · 334 lines

Flags: states conjecture(s)

Theory of fixed-point-free separable permutations (`PatternPerm.IsDerangement` and `PatternPerm.separableDerangementsOfSize`), bridging `PatternPerm` with Mathlib's `derangements` and `numDerangements`, establishing closure under inversion, reverse-complement, and direct sums, computing exact small counts (`0, 1, 2, 7` for `n = 1, 2, 3, 4`) with `perm2413` as a non-separable derangement witness, and formulating the two open asymptotic conjectures posed by Dougherty-Bliss, Galván, Polley, and Shuster (2026) and Vatter (2026).

**Main declarations**

- **Derangement predicate on `PatternPerm`**: `PatternPerm.IsDerangement`, `PatternPerm.isDerangement_def`, `PatternPerm.isDerangement_iff`, `PatternPerm.instDecidablePredIsDerangement`, `PatternPerm.isDerangement_inv_iff`, `PatternPerm.isDerangement_revComplement_iff`, `PatternPerm.not_isDerangement_perm1`, `PatternPerm.two_le_size_of_isDerangement`, `PatternPerm.isDerangement_directSum_iff`.
- **Finite sets of separable derangements**: `PatternPerm.separableDerangementsOfSize`, `PatternPerm.separableDerangementsOfSize_def`, `PatternPerm.mem_separableDerangementsOfSize`, `PatternPerm.separableDerangementsOfSize_subset`, `PatternPerm.separableDerangementsOfSize_zero`, `PatternPerm.separableDerangementsOfSize_one`, `PatternPerm.mem_inv_separableDerangementsOfSize_iff`, `PatternPerm.mem_revComplement_separableDerangementsOfSize_iff`, `PatternPerm.card_separableDerangementsOfSize_le`, `PatternPerm.isSeparablePerm_increasingPerm`, `PatternPerm.not_isDerangement_increasingPerm`, `PatternPerm.card_separableDerangementsOfSize_lt`, `PatternPerm.card_separableDerangementsOfSize_eq_card_perm`, `PatternPerm.card_separableDerangementsOfSize_le_numDerangements`.
- **Exact small counts and sharpness witnesses**: `PatternPerm.card_separableDerangementsOfSize_one`, `PatternPerm.card_separableDerangementsOfSize_two`, `PatternPerm.card_separableDerangementsOfSize_three`, `PatternPerm.card_separableDerangementsOfSize_four`, `PatternPerm.perm2413_isDerangement_and_not_isSeparablePerm`.
- **Open asymptotic conjectures**: `PatternPerm.SeparableDerangementAsympConjecture`, `PatternPerm.separableDerangementAsympConjecture_def`, `PatternPerm.SeparableDerangementRatioZeroConjecture`, `PatternPerm.separableDerangementRatioZeroConjecture_def`, `PatternPerm.separableDerangement_ratio_nonneg`, `PatternPerm.separableDerangement_ratio_lt_one`, `PatternPerm.separableDerangement_ratio_le_one`.

**Literature-linked results**

- *theorem, close match* — Bridges with Mathlib derangements, closure under inversion, reverse-complement, and direct sums, exact small counts, and non-separable derangement witnesses. (30 declarations; Bose, Buss & Lubiw 1998; West 1995; Albert, Atkinson & Vatter 2011)
- *conjecture, close match* — Open asymptotic conjecture predicting the number of separable derangements of length n scales like C' * (3 + 2 * sqrt 2)^n / n^alpha with 3/2 &lt; alpha &lt;= 3. (1 declaration; Bose, Buss & Lubiw 1998; West 1995; Albert, Atkinson & Vatter 2011)
- *conjecture, close match* — Open conjecture asserting that the proportion of separable permutations of length n that are derangements converges to 0 as n -> infinity. (1 declaration; Bose, Buss & Lubiw 1998; West 1995; Albert, Atkinson & Vatter 2011)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*; [West 1995](https://doi.org/10.1016/0012-365x(94)00067-1), *Generating trees and the Catalan and Schröder numbers*; [Albert, Atkinson & Vatter 2011](https://doi.org/10.1112/blms/bdr022), *Subclasses of the separable permutations*


### Position Deletion, Point Inflation, and Block-Sum Helpers on Separable Permutations

`PaperLib.Combinatorics.PermutationPattern.SeparableInflate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SeparableInflate.lean) · 28 public theorems · 4 definitions · 1,154 lines

Local editing operations and block-sum corollaries for separable (`2413`- and `3142`-avoiding) permutations built on `PatternPerm.skewSum` (`PaperLib.Combinatorics.PermutationPattern.SkewSum`) and `PaperLib.PatternPerm.des_skewSum` (`PaperLib.Combinatorics.PermutationPattern.SeparableRecord`):

1. **Block-sum corollaries (`PatternPerm.ides_skewSum`, `PatternPerm.isSeparablePerm_directSum`, `PatternPerm.isSeparablePerm_skewSum`)**: inverse-descent formula for skew sums and direct separability preservation on `directSum` and `skewSum`.
2. **Position deletion (`PatternPerm.deletePos`) and point inflation (`PatternPerm.inflate`)**: single-position deletion matching `subperm (Finset.univ.erase k)`, increasing/decreasing point inflation with descent formulas and separability preservation, the exact characterization `eq_inflate_iff`, the delete-inflate commutation law `deletePos_inflate_of_ne`, and block-sum commutation (`inflate_directSum_*`, `inflate_skewSum_*`, `complement_inflate`).

**Main declarations**

- `PatternPerm.ides_skewSum`, `PatternPerm.isSeparablePerm_directSum`, `PatternPerm.isSeparablePerm_skewSum`.
- `PatternPerm.deletePos`, `PatternPerm.deletePos_eq_subperm`, `PatternPerm.inflate`, `PatternPerm.des_inflate`, `PatternPerm.isSeparablePerm_inflate`, `PatternPerm.eq_inflate_iff`, `PatternPerm.deletePos_inflate_of_ne`, `PatternPerm.inflate_directSum_left`, `PatternPerm.inflate_directSum_right`, `PatternPerm.complement_inflate`, `PatternPerm.inflate_skewSum_left`, `PatternPerm.inflate_skewSum_right`.

**Literature-linked results**

- *theorem, close match* — Closure of separable permutations under direct sums, skew sums, deletion, and point inflation, together with descent and inverse-descent skew-sum identities. (28 declarations; Bose, Buss & Lubiw 1998; Albert & Atkinson 2005; Albert, Atkinson & Vatter 2011)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*; [Albert & Atkinson 2005](https://doi.org/10.1016/j.disc.2005.06.016), *Simple permutations and pattern restricted permutations*; [Albert, Atkinson & Vatter 2011](https://doi.org/10.1112/blms/bdr022), *Subclasses of the separable permutations*


### Skew-Sum Record Laws and Separable Record Symmetries

`PaperLib.Combinatorics.PermutationPattern.SeparableRecord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SeparableRecord.lean) · 22 public theorems · 3 definitions · 246 lines

Skew-sum transformation formulas for classical ascent, descent, and record statistics on `PatternPerm`, together with single-record distribution counts and dihedral equidistribution symmetries across separable, sum-irreducible separable, and sum-reducible separable permutations.

**Main definitions**

- `PaperLib.PatternPerm.sepStatCount`: number of separable permutations of size `n` with a given statistic value `k`.
- `PaperLib.PatternPerm.irrSepStatCount`: number of sum-irreducible separable permutations of size `n` with a given statistic value `k`.
- `PaperLib.PatternPerm.redSepStatCount`: number of sum-reducible separable permutations of size `n` with a given statistic value `k`.

**Main results**

- **Skew-sum laws**: `PaperLib.PatternPerm.asc_skewSum`, `PaperLib.PatternPerm.des_skewSum`, `PaperLib.PatternPerm.lmax_skewSum`, `PaperLib.PatternPerm.rmax_skewSum`, `PaperLib.PatternPerm.lmin_skewSum`, `PaperLib.PatternPerm.rmin_skewSum`.
- **Separable statistic counts and symmetries**: `PaperLib.PatternPerm.irrSepStatCount_add_redSepStatCount_eq_sepStatCount`, `PaperLib.PatternPerm.redSepStatCount_one`, `PaperLib.PatternPerm.irrSepStatCount_rmax_one_one`, `PaperLib.PatternPerm.irrSepStatCount_lmax_one_one`, `PaperLib.PatternPerm.sepStatCount_lmax_eq_rmax`, `PaperLib.PatternPerm.sepStatCount_lmin_eq_rmax`, `PaperLib.PatternPerm.sepStatCount_rmin_eq_rmax`, `PaperLib.PatternPerm.irrSepStatCount_lmin_eq_rmax`, `PaperLib.PatternPerm.irrSepStatCount_rmin_eq_lmax`, `PaperLib.PatternPerm.redSepStatCount_lmin_eq_rmax`, `PaperLib.PatternPerm.redSepStatCount_rmin_eq_lmax`, `PaperLib.PatternPerm.irrSepStatCount_rmax_eq_redSepStatCount_lmax`, `PaperLib.PatternPerm.irrSepStatCount_lmax_eq_redSepStatCount_rmax`.

**Literature-linked results**

- *theorem, close match* — Skew-sum transformation laws for ascent, descent, and record statistics and dihedral equidistribution symmetries across separable permutation subclasses. (22 declarations; Bose, Buss & Lubiw 1998; Albert, Atkinson & Vatter 2011)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*; [Albert, Atkinson & Vatter 2011](https://doi.org/10.1112/blms/bdr022), *Subclasses of the separable permutations*


### Signed Increasing Binary Trees and Separable Permutations

`PaperLib.Combinatorics.PermutationPattern.SeparableTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SeparableTree.lean) · 70 public theorems · 24 definitions · 999 lines

Tree-theoretic encoding of separable permutations via signed increasing binary trees:

1. **Raw signed binary trees (`SignedBinTree`)**: finite complete binary trees whose internal nodes carry natural-number labels and Boolean decorations (`true` for `⊕`, `false` for `⊖`), with node/leaf counts, `⊕`/`⊖` counts (`plusCount`, `minusCount`), pre-order `labels`, heap-ordering (`IsHeapOrdered`), permutation evaluation (`evalPerm`) with `des_evalPerm`, leaf inflation (`inflateLeaf`), and maximum-label extraction (`extractMax`).
2. **Signed increasing binary trees (`SignedIncBinTree n`)**: complete binary trees with `n` internal nodes bijectively labeled `{0, ..., n - 1}` increasing from root to leaves (`n + 1` leaves), computable bijection `SignedIncBinTree.inflateLeafEquiv` of type `SignedIncBinTree n × Bool × Fin (n + 1) ≃ SignedIncBinTree (n + 1)`, exact cardinality `2^n * n!`, evaluation compatibility `evalPerm_inflateLeaf`, and canonical tree joining `SignedIncBinTree.join` / `SignedBinTree.toIncTree`.
3. **Characterization of separability (`PatternPerm.incBinTreeCount`)**: every separable permutation arises from a signed increasing binary tree (`exists_signedIncBinTree_of_isSeparablePerm`), yielding `0 < π.incBinTreeCount ↔ π.IsSeparablePerm` and the fiber sum identity `∑ π ∈ permsOfSize (n + 1), π.incBinTreeCount = 2^n * n!`.

**Main declarations**

- `SignedBinTree`, `SignedBinTree.internalCount`, `SignedBinTree.leafCount`, `SignedBinTree.plusCount`, `SignedBinTree.minusCount`, `SignedBinTree.labels`, `SignedBinTree.IsHeapOrdered`, `SignedBinTree.IsIncTree`, `SignedBinTree.evalPerm`, `SignedBinTree.des_evalPerm`, `SignedBinTree.inflateLeaf`, `SignedBinTree.extractMax`, `SignedBinTree.mapLabels`, `SignedBinTree.toIncTree`.
- `SignedIncBinTree`, `SignedIncBinTree.toTree`, `SignedIncBinTree.leaf`, `SignedIncBinTree.cast`, `SignedIncBinTree.inflateLeaf`, `SignedIncBinTree.inflateLeafEquiv`, `SignedIncBinTree.card_signedIncBinTree`, `SignedIncBinTree.evalPerm`, `SignedIncBinTree.evalPerm_inflateLeaf`, `SignedIncBinTree.des_evalPerm`, `SignedIncBinTree.isSeparablePerm_evalPerm`, `SignedIncBinTree.join`.
- `PatternPerm.exists_directSum_or_skewSum_of_isSeparablePerm`, `PatternPerm.exists_signedIncBinTree_of_isSeparablePerm`, `PatternPerm.incBinTreeCount`, `PatternPerm.incBinTreeCount_pos_iff_isSeparablePerm`, `PatternPerm.sum_incBinTreeCount`.

**Literature-linked results**

- *theorem, exact match* — Structural invariants, evaluation soundness, skew-sum decomposition, and leaf-inflation theorems for signed increasing binary trees encoding separable permutations. (70 declarations; Bose, Buss & Lubiw 1998; West 1995; Bassino, Bouvel, Féray et al. 2018)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*; [West 1995](https://doi.org/10.1016/0012-365x(94)00067-1), *Generating trees and the Catalan and Schröder numbers*; [Yugandhar & Saxena 2004](https://doi.org/10.1016/j.dam.2004.10.004), *Parallel algorithms for separable permutations*; [Bassino, Bouvel, Féray et al. 2018](https://doi.org/10.1214/17-aop1223), *The Brownian limit of separable permutations*


### Simion–Schmidt and Mansour Enumerations of `(231, 321)`-Avoiding Subclasses

`PaperLib.Combinatorics.PermutationPattern.SimionSchmidt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SimionSchmidt.lean) · 12 public theorems · 4 definitions · 692 lines

Block-avoidance characterizations and exact closed-form enumerations of classical subclasses of `S_n(231, 321)` due to Simion–Schmidt and Mansour, proved bijectively from the cyclic-prefix block decomposition `Equiv.Perm.avoids231And321DecompEquiv`:

- `|S_n(231, 321)| = 2 ^ (n - 1)` for `1 ≤ n`;
- `|S_n(231, 321, 132)| = n` for `1 ≤ n` (via an explicit bijection with `Fin n`);
- `|S_n(231, 321, 213)| = n` for `1 ≤ n`;
- `|S_n(231, 321, 312)| = Nat.fib (n + 1)` for all `n : ℕ`;
- `|S_n(231, 321, 2143)| = n.choose 2 + 1` for all `n : ℕ`.

**Main declarations**

- `Equiv.Perm.avoidsPattern_directSum_perm132_headLastPerm_iff`, `Equiv.Perm.avoidsPattern_directSum_perm213_headLastPerm_iff`, `Equiv.Perm.avoidsPattern_directSum_perm312_iff`, `Equiv.Perm.avoidsPattern_directSum_perm2143_headLastPerm_iff`: exact block-avoidance criteria for `headLastPerm k ⊕ τ` and general direct sums.
- `Equiv.Perm.card_avoids_perm231_perm321`: `|S_n(231, 321)| = 2 ^ (n - 1)` for `1 ≤ n`.
- `Equiv.Perm.avoids231And321And132EquivFin`, `Equiv.Perm.card_avoids_perm231_perm321_perm132`: explicit bijection with `Fin n` and enumeration `|S_n(231, 321, 132)| = n` for `1 ≤ n`.
- `Equiv.Perm.card_avoids_perm231_perm321_perm213`: `|S_n(231, 321, 213)| = n` for `1 ≤ n`.
- `Equiv.Perm.card_avoids_perm231_perm321_perm312`: `|S_n(231, 321, 312)| = Nat.fib (n + 1)`.
- `Equiv.Perm.card_avoids_perm231_perm321_perm2143`: `|S_n(231, 321, 2143)| = n.choose 2 + 1`.
- `Equiv.Perm.simionSchmidt_classical_fin4_witnesses`: concrete `Fin 4` `by decide` checks for all five classical avoidance classes.

**Literature-linked results**

- *theorem, exact match* — Exact closed-form enumerations of S_n(231, 321) and its subclasses avoiding 132, 213, 312, and 2143. (12 declarations; Simion & Schmidt 1985; Mansour & Vainshtein 2001)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*; [Mansour & Vainshtein 2001](https://doi.org/10.1006/aama.2000.0719), *Restricted 132-Avoiding Permutations*


### Intervals, Simple Permutations, Indecomposable Factorizations, and Forced Subpatterns

`PaperLib.Combinatorics.PermutationPattern.Simple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Simple.lean) · 90 public theorems · 9 definitions · 1,112 lines

Develops contiguous intervals of finite permutations, the Albert–Atkinson interval closure laws (overlapping intersection, overlapping union, and proper-overlap set differences), simple permutations and their full dihedral invariance and small-size classification, prefix-cut criteria and left/right cancellation and unique factorizations for `PatternPerm.IsSumIrreducible` and `PatternPerm.IsSkewIrreducible`, block-containment equivalences across `⊕` and `⊖`, and forced length-`3` and length-`4` subpatterns of simple permutations under standard Lean axioms.

**Main declarations**

- **Remaining canonical small patterns and `41352`**: `PatternPerm.perm1342`, `PatternPerm.perm3214`, `PatternPerm.perm4231`, `PatternPerm.perm41352`, `PatternPerm.permsOfSize_two_eq`, `PatternPerm.eq_of_size_eq_two`, `PatternPerm.permsOfSize_four_eq`, `PatternPerm.perm4231_le_iff`, and `PatternPerm.avoids_perm4231_iff`.
- **Contiguous intervals and closure laws**: `Equiv.Perm.IsInterval`, `PatternPerm.IsInterval`, `Decidable` instances, value-span criteria (`PatternPerm.isInterval_iff_max'_sub_min'`, `PatternPerm.isInterval_iff_exists_nat_span`, `PatternPerm.card_image_Icc_of_isInterval`), and closure under overlapping intersection, union, and set differences (`IsInterval.inter`, `IsInterval.union`, `IsInterval.sdiff_left`, `IsInterval.sdiff_right`).
- **Simple permutations**: `Equiv.Perm.IsSimplePerm`, `PatternPerm.IsSimplePerm`, `Decidable` instances, dihedral invariance (`isSimplePerm_reverse`, `isSimplePerm_complement`, `isSimplePerm_revComplement`, `isSimplePerm_inv`), and small-size classification (`isSimplePerm_of_size_le_two`, `not_isSimplePerm_of_size_eq_three`, `isSimplePerm_iff_of_size_eq_four`, `isSimplePerm_perm2413`, `isSimplePerm_perm3142`, `isSimplePerm_perm41352`).
- **Irreducibility cuts, unique decompositions, block avoidance, and forced subpatterns**: `PatternPerm.isSumReducible_iff_exists_cut`, `PatternPerm.isSkewReducible_iff_exists_cut`, `PatternPerm.IsSimplePerm.isSumIrreducible`, `PatternPerm.IsSimplePerm.isSkewIrreducible`, `PatternPerm.directSum_inj_of_size_eq`, `PatternPerm.skewSum_inj_of_size_eq`, `PatternPerm.directSum_inj_of_isSumIrreducible_left`, `PatternPerm.directSum_inj_of_isSumIrreducible_right`, `PatternPerm.skewSum_inj_of_isSkewIrreducible_left`, `PatternPerm.skewSum_inj_of_isSkewIrreducible_right`, `PatternPerm.existsUnique_directSum_right_irreducible`, `PatternPerm.existsUnique_skewSum_left_irreducible`, `PatternPerm.existsUnique_skewSum_right_irreducible`, `PatternPerm.le_directSum_iff_of_isSumIrreducible`, `PatternPerm.avoids_directSum_iff_of_isSumIrreducible`, `PatternPerm.le_skewSum_iff_of_isSkewIrreducible`, `PatternPerm.avoids_skewSum_iff_of_isSkewIrreducible`, `PatternPerm.not_inductivelySeparable_of_isSimplePerm_of_three_le`, `PatternPerm.IsSimplePerm.perm2413_le_or_perm3142_le`, and `PatternPerm.IsSimplePerm.length_three_patterns_le`.

**Literature-linked results**

- *theorem, exact match* — Albert-Atkinson interval closure laws, dihedral invariance and small-size classification of simple permutations, unique direct/skew-sum factorizations, and forced subpatterns. (90 declarations; Albert & Atkinson 2005; Bose, Buss & Lubiw 1998; Brignall 2010)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Albert & Atkinson 2005](https://doi.org/10.1016/j.disc.2005.06.016), *Simple permutations and pattern restricted permutations*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*; [Brignall 2010](https://doi.org/10.1017/cbo9780511902499.003), *A survey of simple permutations*


### Skew Sum, Sum-Irreducibility, and West's Schröder Enumeration of Separable Permutations

`PaperLib.Combinatorics.PermutationPattern.SkewSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SkewSum.lean) · 93 public theorems · 18 definitions · 1,227 lines

Algebraic and enumerative theory of the skew sum (`PatternPerm.skewSum`, $\sigma \ominus \tau$), sum-reducibility and skew-reducibility (`IsSumReducible`, `IsSumIrreducible`, `IsSkewReducible`, `IsSkewIrreducible`), canonical unique component-split bijections (`sumFirstSplitEquiv`, `sumLastSplitEquiv`, `skewFirstSplitEquiv`), the Bose–Buss–Lubiw structure theorem equating `{2413, 3142}`-avoiding permutations with permutations generated from `1` under `⊕` and `⊖`, the 4-case separable partition, and West's enumeration of separable permutations by `Nat.largeSchroder`.

**Main declarations**

- **Skew sum and dihedral dualities**: `PatternPerm.skewSum`, `PatternPerm.size_skewSum`, `PatternPerm.perm_skewSum_castAdd`, `PatternPerm.perm_skewSum_natAdd`, `PatternPerm.val_perm_skewSum`, `PatternPerm.skewSum_eq_complement_directSum`, `PatternPerm.complement_directSum`, `PatternPerm.complement_skewSum`, `PatternPerm.reverse_directSum`, `PatternPerm.reverse_skewSum`, `PatternPerm.revComplement_skewSum`, `PatternPerm.inv_skewSum`, `PatternPerm.skewSum_mono`, `PatternPerm.skewSum_assoc`, `PatternPerm.isSeparablePerm_directSum_iff`, `PatternPerm.isSeparablePerm_skewSum_iff`.
- **Sum-irreducibility, skew-irreducibility, and unique splits**: `PatternPerm.IsSumReducible`, `PatternPerm.IsSumIrreducible`, `PatternPerm.IsSkewReducible`, `PatternPerm.IsSkewIrreducible`, `Equiv.Perm.IsSumReducible`, `Equiv.Perm.IsSumIrreducible`, `PatternPerm.isSumReducible_iff_exists_directSum`, `PatternPerm.isSkewReducible_iff_exists_skewSum`, `PatternPerm.not_isSumReducible_and_isSkewReducible`, dihedral `@[simp]` laws, `PatternPerm.existsUnique_directSum_left_irreducible`, `PatternPerm.sumFirstSplitEquiv`, `PatternPerm.sumFirstSplitEquiv_directSum`, `PatternPerm.directSum_sumFirstSplitEquiv`, `PatternPerm.sumLastSplitEquiv`, `PatternPerm.sumLastSplitEquiv_directSum`, `PatternPerm.directSum_sumLastSplitEquiv`, `PatternPerm.skewFirstSplitEquiv`, `PatternPerm.skewFirstSplitEquiv_skewSum`, `PatternPerm.skewSum_skewFirstSplitEquiv`.
- **Bose–Buss–Lubiw structure theorem and 4-case partition**: `PatternPerm.InductivelySeparable`, `PatternPerm.isSumReducible_or_isSkewReducible_of_isSeparablePerm`, `PatternPerm.inductivelySeparable_iff_isSeparablePerm`, `PatternPerm.isSkewIrreducible_iff_eq_perm1_or_isSumReducible_of_isSeparablePerm`, `PatternPerm.isSumIrreducible_iff_eq_perm1_or_isSkewReducible_of_isSeparablePerm`, `PatternPerm.isSumIrreducible_iff_reverse_isSumReducible_of_isSeparablePerm`, `PatternPerm.isSumIrreducible_iff_complement_isSumReducible_of_isSeparablePerm`, `PatternPerm.isSumIrreducible_perm2413`, `PatternPerm.isSumIrreducible_reverse_perm2413`, `PatternPerm.isSumIrreducible_complement_perm2413`.
- **Finite sets and West's Schröder enumeration**: `PatternPerm.separablePermsOfSize`, `PatternPerm.irrSeparablePermsOfSize`, `PatternPerm.redSeparablePermsOfSize`, `PatternPerm.card_irrSeparablePermsOfSize_eq_card_redSeparablePermsOfSize`, `PatternPerm.card_separablePermsOfSize`, `Equiv.Perm.card_isSeparablePerm`.

**Literature-linked results**

- *theorem, exact match* — Unique component-split bijections, the Bose-Buss-Lubiw characterization of {2413, 3142}-avoiding permutations, and West's large Schröder enumeration of separable permutations. (93 declarations; Bose, Buss & Lubiw 1998; West 1995; Shapiro & Stephens 1991)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*; [West 1995](https://doi.org/10.1016/0012-365x(94)00067-1), *Generating trees and the Catalan and Schröder numbers*; [Shapiro & Stephens 1991](https://doi.org/10.1137/0404025), *Bootstrap Percolation, the Schröder Numbers, and the N -Kings Problem*


### Small Permutation Patterns and Equivalence-Level Avoidance

`PaperLib.Combinatorics.PermutationPattern.SmallPatterns` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/SmallPatterns.lean) · 142 public theorems · 10 definitions · 818 lines

Canonical length-3 and length-4 permutation patterns (`perm132`, `perm213`, `perm231`, `perm312`, `perm3412`, `perm3421`), their dihedral symmetry identities, explicit index-inequality characterizations of containment and avoidance on `PatternPerm` (including the combined `3412`/`3421` characterization), and computable equivalence-level containment and avoidance (`Equiv.Perm.ContainsPattern`, `Equiv.Perm.AvoidsPattern`) on `Equiv.Perm (Fin n)` for all `n : ℕ` (including `n = 0`).

**Main declarations**

- `PatternPerm.perm132`, `PatternPerm.perm213`, `PatternPerm.perm231`, `PatternPerm.perm312`, `PatternPerm.perm3412`, `PatternPerm.perm3421`: canonical small patterns via `PatternPerm.ofList`.
- `PatternPerm.permsOfSize_three_eq`, `PatternPerm.eq_of_size_eq_three`: exhaustive classification of the six length-3 permutations.
- `PatternPerm.reverse_perm*`, `PatternPerm.complement_perm*`, `PatternPerm.revComplement_perm*`, `PatternPerm.inv_perm*`, `PatternPerm.le_reverse_iff`, `PatternPerm.le_complement_iff`, `PatternPerm.le_revComplement_iff`, `PatternPerm.le_inv_iff`, `PatternPerm.avoids_*_iff`: dihedral symmetry identities and avoidance transport.
- `PatternPerm.perm123_le_iff`, `PatternPerm.perm132_le_iff`, `PatternPerm.perm213_le_iff`, `PatternPerm.perm231_le_iff`, `PatternPerm.perm312_le_iff`, `PatternPerm.perm321_le_iff`, `PatternPerm.perm3412_le_iff`, `PatternPerm.perm3421_le_iff`, `PatternPerm.perm3412_le_or_perm3421_le_iff`, and corresponding `avoids_*_iff` lemmas (`avoids_perm321_iff` lives in `PaperLib.Combinatorics.PermutationPattern.Basic`).
- `Equiv.Perm.ContainsPattern`, `Equiv.Perm.AvoidsPattern`, computable `Decidable` instances, `Equiv.Perm.containsPattern_iff_exists_orderEmbedding`, `Equiv.Perm.containsPattern_iff_exists_ofTuple_eq`, `Equiv.Perm.avoidsPattern_iff_forall_ofTuple_ne`, dihedral invariance, and explicit index characterizations `containsPattern_perm*_iff` / `avoidsPattern_perm*_iff` for all `n : ℕ`.

**Literature-linked results**

- *theorem, exact match* — Dihedral symmetry identities and explicit index-inequality characterizations of containment and avoidance for small length-3 and length-4 patterns. (142 declarations; Simion & Schmidt 1985; Bóna 1997)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*; [Bóna 1997](https://doi.org/10.1006/jcta.1997.2800), *Exact Enumeration of 1342-Avoiding Permutations: A Close Link with Labeled Trees and Planar Maps*


### West's Stack-Sorting Map and Knuth's 1973 Characterization

`PaperLib.Combinatorics.PermutationPattern.StackSort` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/StackSort.lean) · 49 public theorems · 7 definitions · 706 lines

Computable implementation of West's recursive stack-sorting operator on linearly ordered lists (`List.splitMax`, `List.stackSort`), finite symmetric groups (`Equiv.Perm.stackSort`, `Equiv.Perm.IsStackSortable`), and nonempty pattern permutations (`PatternPerm.stackSort`, `PatternPerm.IsStackSortable`), together with Knuth's 1973 characterization of 1-stack-sortable permutations as precisely those avoiding `231`.

**Main declarations**

- **List-level maximum splitting and stack-sorting (`List`)**: `List.splitMax`, `List.splitMax_nil`, `List.splitMax_singleton`, `List.splitMax_eq_none_iff`, `List.splitMax_ne_nil`, `List.splitMax_append_eq`, `List.splitMax_left_lt`, `List.splitMax_right_le`, `List.splitMax_right_lt_of_nodup`, `List.splitMax_left_length_lt`, `List.splitMax_right_length_lt`, `List.splitMax_append_max_append`, `List.stackSort`, `List.stackSort_nil`, `List.stackSort_singleton`, `List.stackSort_append_max_append`, `List.stackSort_eq_of_splitMax`, `List.perm_stackSort`, `List.length_stackSort`, `List.mem_stackSort`, `List.nodup_stackSort`, `List.stackSort_eq_self_of_pairwise_lt`, `List.pairwise_lt_append_stackSort_iff`, and `List.pairwise_lt_stackSort_iff`.
- **Permutation-level stack-sorting and Knuth's theorem (`Equiv.Perm`)**: `Equiv.Perm.stackSort`, `Equiv.Perm.map_finRange_stackSort`, `Equiv.Perm.stackSort_zero`, `Equiv.Perm.stackSort_one`, `Equiv.Perm.strictMono_stackSort_iff_eq_one`, `Equiv.Perm.map_finRange_eq_take_append_drop_last`, `Equiv.Perm.map_finRange_stackSort_eq_append`, `Equiv.Perm.IsStackSortable`, `Equiv.Perm.isStackSortable_def`, `Equiv.Perm.isStackSortable_iff`, `Equiv.Perm.isStackSortable_zero`, `Equiv.Perm.isStackSortable_one`, `Equiv.Perm.isStackSortable_one_one`, `Equiv.Perm.stackSort_eq_one_iff_avoidsPattern_perm231`, and `Equiv.Perm.isStackSortable_one_iff_avoidsPattern_perm231`.
- **Pattern-level stack-sorting (`PatternPerm`)**: `PatternPerm.stackSort`, `PatternPerm.size_stackSort`, `PatternPerm.perm_stackSort`, `PatternPerm.iterate_stackSort_eq_ofPerm`, `PatternPerm.size_iterate_stackSort`, `PatternPerm.IsStackSortable`, `PatternPerm.isStackSortable_def`, `PatternPerm.isStackSortable_iff`, `PatternPerm.isStackSortable_iff_perm`, `PatternPerm.stackSort_increasingPerm`, and `PatternPerm.isStackSortable_one_iff_avoids_perm231`.
- **Concrete witnesses**: `Equiv.Perm.fin6_543216_stackSortable_witness`, `Equiv.Perm.perm312_stackSortable_witness`, `Equiv.Perm.perm231_two_stackSortable_witness`, `Equiv.Perm.stackSort_fin0_witness`, and `PatternPerm.stackSort_witness`.

**Literature-linked results**

- *theorem, exact match* — Proof of Knuth's characterization identifying 1-stack-sortable permutations with 231-avoiding permutations and basic properties of West's stack-sorting operator. (49 declarations; West 1993; Zeilberger 1992; Simion & Schmidt 1985)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [West 1993](https://doi.org/10.1016/0304-3975(93)90321-j), *Sorting twice through a stack*; [Zeilberger 1992](https://doi.org/10.1016/0012-365x(92)90351-f), *A proof of Julian West's conjecture that the number of two-stacksortable permutations of length n is 2(3n)!/((n + 1)!(2n + 1)!)*; [Bousquet-Mélou 1998](https://doi.org/10.37236/1359), *Multi-Statistic Enumeration of Two-Stack Sortable Permutations*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*


### Right-Greedy Pattern-Avoiding Stack-Sorting and Knuth's Theorem

`PaperLib.Combinatorics.PermutationPattern.StackSorting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/StackSorting.lean) · 57 public theorems · 12 definitions · 1,212 lines

Flags: states conjecture(s)

Defines pattern containment and avoidance on finite lists of natural numbers (`List.ListContainsPattern`, `List.ListAvoidsPattern`), the right-greedy `T`-avoiding stack-sorting operator (`List.stackSortWithFuel`, `List.stackSortWithAux`, `List.stackSortWith`), stack reachability and LIFO ordering invariants, reduction under `123`-avoidance when `321` is forbidden, the lift to `Equiv.Perm (Fin n)` (`Equiv.Perm.stackSortWith`, `Equiv.Perm.stackSortBy`, `Equiv.Perm.westStackSort`, `Equiv.Perm.pairMachineSort`, `Equiv.Perm.pairMachineSortable`), Knuth's characterization of West-stack-sortable permutations via `231`-avoidance, and the canonical open conjecture of Baril, Cerbai, Khalil, and Vajnovszki on two-stack sorting.

**Main declarations**

- **List pattern containment and avoidance**: `List.ListContainsPattern`, `List.ListAvoidsPattern`, `List.listContainsPattern_def`, `List.listAvoidsPattern_def`, `List.listAvoidsPattern_iff`, computable `Decidable` instances, `List.listContainsPattern_ofFn_iff`, `List.listAvoidsPattern_ofFn_iff`, `List.ListContainsPattern.of_sublist`, `List.listContainsPattern_reverse_iff`, `List.listAvoidsPattern_perm21_iff`.
- **Right-greedy pattern-avoiding stack-sorting on `List ℕ`**: `List.stackSortWithFuel`, `List.stackSortWithAux`, `List.stackSortWith`, `List.stackSortWithAux_perm`, `List.stackSortWith_perm`, `List.length_stackSortWith`, `List.Nodup.stackSortWith`.
- **Stack invariants and reduction**: `List.StackSortReachable`, `List.stackSortWithAux_stack_avoids`, `List.idxOf_lt_of_above_in_stack`, `List.idxOf_lt_of_pop_step`, `List.stackSortWithAux_congr`, `List.stackSortWith_congr`, `List.stackSortWith_erase_perm321_of_avoids_perm123`.
- **Permutation operators, Knuth's theorem, and open conjecture**: `Equiv.Perm.stackSortWith`, `Equiv.Perm.stackSortBy`, `Equiv.Perm.westStackSort`, `Equiv.Perm.pairMachineSort`, `Equiv.Perm.pairMachineSortable`, `Equiv.Perm.westStackSort_eq_one_iff_avoidsPattern_perm231`, `Equiv.Perm.mem_pairMachineSortable_iff`, `Equiv.Perm.BarilCerbaiKhalilVajnovszkiConjecture`, `Equiv.Perm.barilCerbaiKhalilVajnovszkiConjecture_def`.

**Literature-linked results**

- *theorem, exact match* — Stack reachability and LIFO ordering invariants, reduction laws under pattern avoidance, Knuth's theorem via right-greedy execution, and small-length checks for two-stack machines. (57 declarations; Cerbai, Claesson & Ferrari 2020; Baril, Cerbai, Khalil & Vajnovszki 2021; West 1993)
- *conjecture, exact match* — Baril-Cerbai-Khalil-Vajnovszki conjecture asserting equal cardinality of permutations of length n sortable by the restricted two-stack machines S_{132, 213} and S_{213, 312}. (1 declaration; Baril, Cerbai, Khalil & Vajnovszki 2021; Cerbai, Claesson & Ferrari 2020; West 1993)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Cerbai, Claesson & Ferrari 2020](https://doi.org/10.1016/j.jcta.2020.105230), *Stack sorting with restricted stacks*; [Baril, Cerbai, Khalil & Vajnovszki 2021](https://doi.org/10.1016/j.ipl.2021.106138), *Catalan and Schröder permutations sortable by two restricted stacks*; [West 1993](https://doi.org/10.1016/0304-3975(93)90321-j), *Sorting twice through a stack*


### The Stanley–Wilf Limit, Simion–Schmidt Bijection, and Catalan Length-Three Patterns

`PaperLib.Combinatorics.PermutationPattern.StanleyWilf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/StanleyWilf.lean) · 32 public theorems · 12 definitions · 880 lines

Flags: 1 formalization caveat

Canonical definition and convergence of the Stanley–Wilf growth rate `PatternPerm.stanleyWilfLimit` via Arratia supermultiplicativity and Fekete's subadditive lemma, dihedral invariance, containment monotonicity, general limit comparison criteria, and exact small-pattern limits `L(1) = 0` and `L(12) = L(21) = 1`; the Simion–Schmidt left-to-right-minima-preserving bijection `Equiv.Perm.avoids123Equiv132` via dual Ferrers-board transversals; and exact Catalan enumeration (`|S_n(τ)| = C_n`) and `L(τ) = 4` for all length-`3` patterns (with `4 ≤ L(τ)` for `|τ| ≥ 3`), proved under standard Lean axioms.

**Main declarations**

- `PatternPerm.stanleyWilfLimit`, `PatternPerm.stanleyWilfLimit_nonneg`, `PatternPerm.tendsto_card_avoidsPattern_rpow`, `PatternPerm.card_avoidsPattern_le_stanleyWilfLimit_pow`, `PatternPerm.card_avoidsPattern_le_stanleyWilfLimit_pow_of_two_le_size`, `PatternPerm.one_le_stanleyWilfLimit_of_two_le_size`, `PatternPerm.IsWilfEquivalent.stanleyWilfLimit_eq`, `PatternPerm.isWilfEquivalent_reverse`, `PatternPerm.isWilfEquivalent_complement`, `PatternPerm.isWilfEquivalent_revComplement`, `PatternPerm.isWilfEquivalent_inv`, `PatternPerm.stanleyWilfLimit_mono`, `PatternPerm.stanleyWilfLimit_le_of_card_le_pow`, `PatternPerm.le_stanleyWilfLimit_of_pow_le_poly_mul_card`, `PatternPerm.le_stanleyWilfLimit_of_pow_le_card_mul`, `PatternPerm.le_stanleyWilfLimit_of_pow_le_card`: Stanley–Wilf limit API and comparisons.
- `Equiv.Perm.hasLowerLeftPoint`, `Equiv.Perm.avoids123Equiv132`, `Equiv.Perm.leftToRightMinima_avoids123Equiv132`, `Equiv.Perm.avoids123Equiv132_apply_of_mem_leftToRightMinima`, `PatternPerm.isStatWilfEquivalent_leftToRightMinima_perm123_perm132`, `PatternPerm.isWilfEquivalent_perm123_perm132`: Simion–Schmidt bijection.
- `PatternPerm.card_avoidsPattern_eq_catalan`, `PatternPerm.stanleyWilfLimit_eq_four_of_size_eq_three`, `PatternPerm.four_le_stanleyWilfLimit_of_three_le_size`: Catalan enumeration and `L(τ) = 4`.
- `PatternPerm.stanleyWilf_witnesses`: concrete witnesses across lengths `1`, `2`, and `3`.

**Literature-linked results**

- *theorem, exact match* — Existence, finiteness, dihedral invariance, and monotonicity of the Stanley-Wilf limit, exact small-pattern limits, and Catalan enumeration via the Simion-Schmidt bijection. (32 declarations; Arratia 1999; Marcus & Tardos 2004; Simion & Schmidt 1985)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Arratia 1999](https://doi.org/10.37236/1477), *On the Stanley-Wilf Conjecture for the Number of Permutations Avoiding a Given Pattern*; [Marcus & Tardos 2004](https://doi.org/10.1016/j.jcta.2004.04.002), *Excluded permutation matrices and the Stanley–Wilf conjecture*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*


### Strong 312-Avoidance and the Bóna–Smith Unimodal Characterization

`PaperLib.Combinatorics.PermutationPattern.StrongAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/StrongAvoidance.lean) · 30 public theorems · 1 definitions · 775 lines

Explicit construction and basic theory of the Bóna–Smith unimodal permutations `bonaSmithPerm`, their involutive-like squaring behavior and `312`-avoidance for `ω` and `ω ^ 2`, Bóna–Smith's characterization of `312`-avoiding permutations `ω : Equiv.Perm (Fin n)` ending in `0` whose squares also avoid `312`, exact enumeration of this class, and concrete separation witnesses.

**Main declarations**

- `Equiv.Perm.bonaSmithPerm`: the unimodal permutation on `Fin n` with an increasing prefix of length `n - k` shifted by `k` and a decreasing suffix of length `k` ending at `0`.
- `Equiv.Perm.bonaSmithPerm_apply_lt`, `Equiv.Perm.bonaSmithPerm_apply_ge`, `Equiv.Perm.bonaSmithPerm_apply_val`, `Equiv.Perm.bonaSmithPerm_symm_apply_lt`, `Equiv.Perm.bonaSmithPerm_symm_apply_ge`, `Equiv.Perm.bonaSmithPerm_last_eq_zero`, `Equiv.Perm.bonaSmithPerm_fin_last_eq_zero`, `Equiv.Perm.bonaSmithPerm_zero_eq_one`, `Equiv.Perm.bonaSmithPerm_n_eq_revPerm`, `Equiv.Perm.bonaSmithPerm_sub_one_eq_revPerm`, `Equiv.Perm.bonaSmithPerm_injective_on`, `Equiv.Perm.bonaSmithPerm_sq_eq`: basic evaluation, boundary, injectivity, and squaring identities.
- `Equiv.Perm.bonaSmithPerm_avoidsPattern_perm312`, `Equiv.Perm.bonaSmithPerm_sq_avoidsPattern_perm312`: `312`-avoidance of `bonaSmithPerm n k hk` and its square (when `n ≤ 2 * k`).
- `Equiv.Perm.avoidsPattern_perm312_and_sq_last_eq_zero_iff`, `Equiv.Perm.avoidsPattern_perm312_and_sq_fin_last_eq_zero_iff`: Bóna–Smith's classification of permutations ending in `0` whose square and self both avoid `312`.
- `Equiv.Perm.card_filter_avoidsPattern_perm312_sq_last_eq_zero`, `Equiv.Perm.card_filter_avoidsPattern_perm312_sq_last_eq_zero_of_two_le`, `Equiv.Perm.card_filter_avoidsPattern_perm312_sq_last_eq_zero_eq_sub_ceil`, `Equiv.Perm.card_filter_avoidsPattern_perm312_sq_last_eq_zero_of_two_le_eq_sub_ceil`, `Equiv.Perm.card_filter_avoidsPattern_perm312_sq_fin_last_eq_zero`: exact enumeration formulas.

**Literature-linked results**

- *theorem, exact match* — Squaring behavior, strong 312-avoidance characterization of permutations ending in 0 via the Bóna-Smith unimodal family, exact enumeration, and separation witnesses. (30 declarations; Pan 2022; Simion & Schmidt 1985)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Pan 2022](https://doi.org/10.1007/s00373-022-02602-y), *On a Conjecture About Strong Pattern Avoidance*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*


### Block Substitution, Simple Permutations, and Substitution Closures

`PaperLib.Combinatorics.PermutationPattern.Substitution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/Substitution.lean) · 55 public theorems · 9 definitions · 1,195 lines

Block substitution `PatternPerm.subst`, block-interval closure `PatternPerm.IsBlockInterval` and simple permutations `PatternPerm.IsSimplePerm` (with their Pigeonhole partition characterization), substitution-closed classes `PatternPerm.IsPermSubstClosed` and the downward-closed substitution closure `PatternPerm.permSubstClosure` of a generating set, and the parity-interleaving pattern `PatternPerm.interleavingPattern` showing that every bounded-size substitution closure omits a simple pattern of length `2 * d`.

**Main declarations**

- `PatternPerm.subst`, `PatternPerm.permSubstEquiv`, `PatternPerm.permSubstBlock`, `PatternPerm.size_subst`, `PatternPerm.subperm_block_eq`, `PatternPerm.le_subst`, `PatternPerm.le_subst_of_le`, `PatternPerm.subst_perm1_left`, `PatternPerm.subst_unif`, `PatternPerm.subst_subst`: block substitution and its subpermutation and order properties.
- `PatternPerm.IsBlockInterval`, `PatternPerm.IsSimplePerm`, `PatternPerm.IsSimplePerm.eq_univ_of_partition`: interval closure, simple permutations, and the partition characterization via the Pigeonhole Principle.
- `PatternPerm.IsPermSubstClosed`, `PatternPerm.permSubstClosure`, `PatternPerm.isPermSubstClosed_permSubstClosure`, `PatternPerm.downward_closed_permSubstClosure`, `PatternPerm.mem_permSubstClosure_of_le_mem`: substitution-closed classes and generated closures.
- `PatternPerm.interleavingPattern`, `PatternPerm.size_interleavingPattern`, `PatternPerm.interleavingPattern_two`, `PatternPerm.isSimplePerm_interleavingPattern`, `PatternPerm.not_mem_permSubstClosure_interleavingPattern`: parity-interleaving pattern, its simplicity, and exclusion from bounded-size substitution closures.

**Literature-linked results**

- *theorem, exact match* — Pigeonhole partition characterization of simple permutations, downward closure of substitution closures, and structural properties of parity-interleaving permutations. (55 declarations; Albert & Atkinson 2005; Brignall 2010)

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Albert & Atkinson 2005](https://doi.org/10.1016/j.disc.2005.06.016), *Simple permutations and pattern restricted permutations*; [Brignall 2010](https://doi.org/10.1017/cbo9780511902499.003), *A survey of simple permutations*; [Bose, Buss & Lubiw 1998](https://doi.org/10.1016/s0020-0190(97)00209-3), *Pattern matching for permutations*


### Permutation Top and Peak Statistics, Refined Wilf-Equivalence, and Dumont Permutations

`PaperLib.Combinatorics.PermutationPattern.TopStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/TopStatistics.lean) · 115 public theorems · 22 definitions · 988 lines

Canonical length-4 patterns `perm2143` and `perm1243`, word-level descent tops, ascent tops, peaks, and peak words on linearly ordered lists, the one-line word equivalence between `Equiv.Perm (Fin n)` and permutations of `List.finRange n`, ascent/descent-top/peak-set/peak-word statistics on `Equiv.Perm (Fin n)` with their reversal dualities, Wilf-equivalence and statistic-refined Wilf-equivalence, and Dumont permutations of the first kind.

**Main declarations**

- `PatternPerm.perm2143`, `PatternPerm.perm1243`, dihedral identities (`reverse_perm3412`.. `inv_perm2143`), 4-index characterizations, and `Equiv.Perm.avoidsPattern_mul_revPerm_perm*`.
- `List.IsDescentTop`, `List.IsAscentTop`, `List.IsPeakAt`, `List.peakWord`, reversal dualities, `List.mem_peakWord_iff_of_nodup`, and `List.nodup_peakWord`.
- `Equiv.Perm.toWord`, `Equiv.Perm.ofWord`, `Equiv.Perm.wordEquivPerm`, `toWord_mul_revPerm`, `IsAscentAt`, `ascentSet`, `ascentCount`, `descentTopSet`, `ascentTopSet`, `IsPeakAt`, `peakValSet`, `peakWord`, peak-intersection and reversal identities.
- `PatternPerm.IsWilfEquivalent`, `PatternPerm.IsStatWilfEquivalent`, `Equiv.Perm.IsDumontFirstKind`, `Equiv.Perm.dumontFirstKindAvoiding`, `Equiv.Perm.dumontFirstKindAvoidingEquivOfEquiv`, `card_dumontFirstKindAvoiding_eq_of_equiv`.

**Literature-linked results**

- *theorem, close match* — Reversal dualities, one-line word transport identities, refined Wilf-equivalence properties, and structural theorems for Dumont permutations. (115 declarations; Dumont 1974; Backelin, West & Xin 2006; Stankova & West 2002)

**Sources**: [Petersen 2015](https://doi.org/10.1007/978-1-4939-3091-3), *Eulerian Numbers*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Dumont 1974](https://doi.org/10.1215/s0012-7094-74-04134-9), *Interprétations combinatoires des nombres de Genocchi*; [Burstein, Jelínek, Jelínková & Steingrímsson 2011](https://doi.org/10.1016/j.jcta.2011.06.002), *The Möbius function of separable and decomposable permutations*; [Stankova & West 2002](https://doi.org/10.1023/a:1015016625432), *A New Class of Wilf-Equivalent Permutations*; [Backelin, West & Xin 2006](https://doi.org/10.1016/j.aam.2004.11.006), *Wilf-equivalence for singleton classes*


### West's Generating-Tree Bijection Between 123- and 132-Avoiding Permutations

`PaperLib.Combinatorics.PermutationPattern.WestBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PermutationPattern/WestBijection.lean) · 60 public theorems · 14 definitions · 1,372 lines

Develops Julian West's generating-tree framework for pattern avoidance (`IsActiveSite`, `activeSites`, `activeSiteCountFor`, smallest-element restrictions `restrictSmallest`, and the generating-tree signature `westSignature`), explicit active-site characterizations on `123`-avoiding and `132`-avoiding permutations of `Fin n`, West's signature-preserving bijection `Equiv.Perm.westBijection` between `123`-avoiding and `132`-avoiding permutations, and the resulting Catalan enumeration `Equiv.Perm.card_avoidsPattern_perm132_eq_catalan`.

**Main declarations**

- `Equiv.Perm.IsActiveSite`, `Equiv.Perm.activeSites`, `Equiv.Perm.activeSiteCountFor`: active insertion sites for a pattern `π` on `Equiv.Perm (Fin n)`.
- `Equiv.Perm.restrictSmallest`, `Equiv.Perm.westSignature`: iterated maximum-deletion restrictions and West's length-`(n - 1)` signature of active-site counts.
- `Equiv.Perm.activeSites_perm123_revPerm`, `Equiv.Perm.mem_activeSites_perm123_of_apply_zero_ne_last`, `Equiv.Perm.mem_activeSites_perm123_of_apply_zero_eq_last`, `Equiv.Perm.activeSiteCountFor_perm123_insertMax`, `Equiv.Perm.image_activeSiteCountFor_perm123_insertMax`: active-site and generating-tree structure for `123`-avoiding permutations.
- `Equiv.Perm.mem_activeSites_perm132_iff`, `Equiv.Perm.mem_activeSites_perm132_succ_iff`, `Equiv.Perm.activeSiteCountFor_perm132_insertMax`, `Equiv.Perm.activeSiteCountFor_perm132_insertMax_orderEmbOfFin`, `Equiv.Perm.image_activeSiteCountFor_perm132_insertMax`: prefix and generating-tree structure for `132`-avoiding permutations.
- `Equiv.Perm.westSignature_perm123_injOn`, `Equiv.Perm.westSignature_perm132_injOn`, `Equiv.Perm.IsWestSignature`, `Equiv.Perm.isWestSignature_iff_getElem`, `Equiv.Perm.mem_image_westSignature_iff`, `Equiv.Perm.mem_image_westSignature_perm123_iff`, `Equiv.Perm.mem_image_westSignature_perm132_iff`, `Equiv.Perm.image_westSignature_perm123_eq_perm132`, `Equiv.Perm.westBijection`, `Equiv.Perm.westSignature_westBijection`, `Equiv.Perm.eq_westBijection_of_westSignature`, `Equiv.Perm.westBijection_unique`, `Equiv.Perm.card_avoidsPattern_perm132_eq_catalan`: injectivity, explicit signature characterization, shared signature image, West's unique signature-preserving bijection, and Catalan enumeration of `132`-avoiding permutations.

**Literature-linked results**

- *theorem, exact match* — Explicit active-site characterizations on 123- and 132-avoiding permutations and signature-preserving bijectivity of West's generating-tree bijection. (60 declarations; West 1995; Claesson & Kitaev 2008; Simion & Schmidt 1985)

**Sources**: [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [West 1995](https://doi.org/10.1016/0012-365x(94)00067-1), *Generating trees and the Catalan and Schröder numbers*; [Claesson & Kitaev 2008](https://doi.org/10.46298/dmtcs.3594), *Classification of bijections between 321- and 132-avoiding permutations*; [Reifegerste 2003](https://doi.org/10.1016/s0195-6698(03)00065-9), *On the diagram of 132-avoiding permutations*; [Simion & Schmidt 1985](https://doi.org/10.1016/s0195-6698(85)80052-4), *Restricted Permutations*


