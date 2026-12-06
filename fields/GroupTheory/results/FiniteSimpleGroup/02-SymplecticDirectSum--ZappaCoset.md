# Finite Simple Group — SymplecticDirectSum – ZappaCoset

Area `PaperLib.GroupTheory.FiniteSimpleGroup` of DeepMind's PaperLib: 114 modules, 2,301 public theorems, 607 definitions. This file is part 2 of 2 (15 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SymplecticDirectSum` | 19 | Direct-Sum Proportion of Nondegenerate Subspaces in Finite Symplectic Spaces |
| `SymplecticSubspaces` | 44 | Nondegenerate Symplectic Subspaces, Witt Transitivity, and Cardinalities |
| `ThompsonClassification` | 6 | Thompson's Classification of Finite Nonabelian Simple $N$-Groups |
| `ThompsonNGroup` | 68 | Thompson's Classification of Minimal Simple Groups and Simple $N$-Groups |
| `ThompsonWielandt` | 1 | The Thompson–Wielandt Theorem for Finite Amalgams |
| `ThreePrimeClassification` | 29 | Classification of Three-Prime and Odd-Square-Free Finite Simple Groups |
| `TutteCubic` | 2 | Tutte's Bound for $s$-Arc-Transitive Cubic Graphs |
| `TwoPrimes` | 5 | Elementary Two-Primes Gap Bounds |
| `UnitaryDirectSum` | 30 | Isotropic Lines, Witt Transitivity on Lines, and Unitary Direct-Sum Proportion Bounds |
| `UnitarySubspaces` | 39 | Nondegenerate Hermitian Subspaces, Witt Transitivity, Stabilizers, and Counting |
| `WreathBound` | 2 | Wreath-Product Order Bounds and `AGL(3, 2)` Recognition |
| `ZStarElementary` | 10 | Elementary Properties of Isolated Involutions for Glauberman's $Z^*$-Theorem |
| `ZStarQuaternion` | 3 | Cyclic $2$-Nilpotency and Unique-Involution Finite $2$-Groups |
| `ZStarTheorem` | 2 | Glauberman's $Z^*$-Theorem and Non-Existence of Isolated Involutions |
| `ZappaCoset` | 27 | `p`-Elements and Conder's Conjecture on Sylow Cosets |

### Direct-Sum Proportion of Nondegenerate Subspaces in Finite Symplectic Spaces

`PaperLib.GroupTheory.FiniteSimpleGroup.SymplecticDirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/SymplecticDirectSum.lean) · 19 public theorems · 2 definitions · 1,056 lines

This module proves that in a finite-dimensional nondegenerate alternating bilinear space `(V, B)` over a finite field `K` of cardinality `q`, for any even integers `e, e' ≥ 2` with `Module.finrank K V = e + e'`, the proportion of pairs `(U, U')` of nondegenerate subspaces of dimensions `e` and `e'` forming a direct sum `V = U ⊕ U'` (and also the proportion of complements `U'` for any fixed `U`) strictly exceeds `1 - 5 / (3 * q)`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.LinearMap.BilinForm.graphSubmodule`, `PaperLib.LinearMap.BilinForm.graphSubmoduleEquivComplement`: graph subspaces `{w + A w | w ∈ W}` and the bijection from `W →ₗ[K] U` to `dim W`-dimensional subspaces disjoint from `U`.

**Main results**

- `PaperLib.LinearMap.BilinForm.natCard_complementSubspaces`: exact count `(Nat.card K) ^ (finrank K U * finrank K W)` of `dim W`-dimensional complements to `U`.
- `PaperLib.LinearMap.BilinForm.even_finrank_ker_restrict`, `PaperLib.LinearMap.BilinForm.two_le_finrank_ker_restrict_of_not_nondegenerate`, `PaperLib.LinearMap.BilinForm.sq_sub_one_le_natCard_nonzero_ker_of_not_nondegenerate`: radical parity and `q ^ 2 - 1` nonzero-radical lower bound for degenerate even-dimensional alternating subspaces.
- `PaperLib.LinearMap.BilinForm.mem_ker_restrict_graphSubmodule_iff`, `PaperLib.LinearMap.BilinForm.natCard_linearMap_apply_eq_and_orth_eq`, `PaperLib.LinearMap.BilinForm.sum_natCard_ker_restrict_graphSubmodule_sub_one`: fiber double-counting identity over `(W \ {0}) × (U \ {0})`.
- `PaperLib.LinearMap.BilinForm.real_symplectic_directSum_ineq`, `PaperLib.LinearMap.BilinForm.symplectic_nondegenerate_complement_natCard_gt`, `PaperLib.LinearMap.BilinForm.symplectic_complement_proportion_gt`, `PaperLib.LinearMap.BilinForm.symplectic_directSum_proportion_ge`, `PaperLib.LinearMap.BilinForm.stdSymplecticFormZModTwo_directSum_proportion_gt`: explicit `1 - 5 / (3 * q)` lower bounds for nondegenerate symplectic direct sums.

**Literature-linked results**

- *theorem, exact match* — Proves exact counting of complements and strict lower bounds on the proportion of complementary nondegenerate subspaces in finite symplectic spaces. (5 declarations; Glasby, Ihringer & Mattheus 2023)

**Sources**: [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Glasby, Ihringer & Mattheus 2023](https://doi.org/10.1007/s10623-023-01235-3), *The proportion of non-degenerate complementary subspaces in classical spaces*; [Glasby, Niemeyer & Praeger 2022](https://doi.org/10.1016/j.ffa.2022.102055), *The probability of spanning a classical space by two non-degenerate subspaces of complementary dimensions*


### Nondegenerate Symplectic Subspaces, Witt Transitivity, and Cardinalities

`PaperLib.GroupTheory.FiniteSimpleGroup.SymplecticSubspaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/SymplecticSubspaces.lean) · 44 public theorems · 11 definitions · 1,428 lines

This module develops the subspace geometry and enumeration theory for finite-dimensional nondegenerate alternating bilinear spaces `(V, B)` over a field `K`:

1. **Nondegenerate symplectic `e`-subspaces** (`LinearMap.BilinForm.symplecticNondegenerateSubspaces`): bridge to `Aschbacher.IsNondegenerateSubspace`, orthogonal-complement decomposition and nondegeneracy, parity and dimension bounds, existence by slicing a symplectic basis, and transport equivalences.
2. **Witt transitivity and stabilizer structure**: action of `similitudeAutSubgroup B` and `B.isometryGroup` on `B.symplecticNondegenerateSubspaces e`, Witt transitivity for any subgroup `G` containing `B.isometryGroup`, characterization of the setwise stabilizer `B.symplecticSubspaceStabilizer U`, product decomposition `B.symplecticStabilizerMulEquiv` onto `(B.restrict U).isometryGroup × (B.restrict (B.orthogonal U)).isometryGroup`, and surjectivity of restriction onto `(B.restrict U).isometryGroup`.
3. **Order of $\mathrm{Sp}_{2m}(q)$ and subspace count**: inductive proof of `Nat.card B.isometryGroup` over finite fields via transitive action on hyperbolic pairs, real-valued formulation via `QCalculus.omegaProd`, the exact count of nondegenerate `e`-subspaces via `QCalculus.qBinomRatio`, and an explicit verification on $\mathrm{Sp}_4(2)$.

**Main declarations**

- `LinearMap.BilinForm.symplecticNondegenerateSubspaces`, `LinearMap.BilinForm.restrict_nondegenerate_iff_isNondegenerateSubspace`, `LinearMap.BilinForm.symplecticNondegenerateSubspaces_nonempty_iff`.
- `LinearMap.BilinForm.exists_isometryGroup_map_eq`, `LinearMap.BilinForm.symplecticSubspaceStabilizer`, `LinearMap.BilinForm.symplecticStabilizerMulEquiv`, `LinearMap.BilinForm.symplectic_stabilizer_restrict_surjective`.
- `LinearMap.BilinForm.natCard_isometryGroup_symplectic`, `LinearMap.BilinForm.natCard_isometryGroup_symplectic_omegaProd`, `LinearMap.BilinForm.natCard_symplecticNondegenerateSubspaces`.
- `LinearMap.BilinForm.stdSymplecticFormZModTwo`, `LinearMap.BilinForm.natCard_stdSymplecticFormZModTwo_isometryGroup`, `LinearMap.BilinForm.natCard_stdSymplecticFormZModTwo_subspaces_two`.

**Literature-linked results**

- *theorem, exact match* — Proves even-dimensionality of nondegenerate symplectic subspaces, Witt transitivity of Sp(V), exact order formula for finite symplectic groups, and exact count of nondegenerate e-subspaces. (5 declarations; Grove 2001)

**Sources**: [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235), *The Subgroup Structure of the Finite Classical Groups*


### Thompson's Classification of Finite Nonabelian Simple $N$-Groups

`PaperLib.GroupTheory.FiniteSimpleGroup.ThompsonClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ThompsonClassification.lean) · 6 public theorems · 0 definitions · 129 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module states J. G. Thompson's classification of finite nonabelian simple $N$-groups (1968–1974) as an isolated missing-pillar megatheorem on the canonical classification predicates from `PaperLib.GroupTheory.FiniteSimpleGroup.ThompsonNGroup`, derives `@[megatheorem_corollary]` consequences for `Group.ThompsonNGroupClassificationStatement`, minimal simple groups, and minimal simple subquotients of finite non-solvable groups, and establishes unmarked base-case and hypothesis-sharpness witnesses under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `isThompsonNGroupFamily_of_isNGroup` — Thompson's $N$-Group Classification Theorem [Thompson 1968]

**Main declarations**

- **Thompson's $N$-group classification pillar and corollaries**: `PaperLib.Group.isThompsonNGroupFamily_of_isNGroup`, `PaperLib.Group.thompsonNGroupClassificationStatement`, `PaperLib.Group.isThompsonNGroupFamily_of_isMinimalSimple`, `PaperLib.Group.exists_isThompsonNGroupFamily_subquotient_of_not_isSolvable`.
- **Base case and hypothesis-sharpness witnesses under standard Lean axioms**: `PaperLib.Group.thompsonNGroup_baseCase_alternatingGroup_fin_five`, `PaperLib.Group.thompsonNGroup_sharpness_zmod_three`, `PaperLib.Group.thompsonNGroup_sharpness_alternatingGroup_fin_eight`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem: J. G. Thompson classification (1968–1974) of finite nonabelian simple N-groups. (1 declaration; Thompson 1968)
- *theorem, exact match* — Derives the N-group classification statement, minimal simple group corollary, existence of a Thompson N-group subquotient in every finite nonsolvable group, and sharpness witnesses. (5 declarations; Thompson 1968)

**Sources**: [Gorenstein 1982](https://doi.org/10.1007/978-1-4684-8497-7), *Finite Simple Groups*; [Thompson 1968](https://doi.org/10.1090/s0002-9904-1968-11953-6), *Nonsolvable finite groups all of whose local subgroups are solvable*


### Thompson's Classification of Minimal Simple Groups and Simple $N$-Groups

`PaperLib.GroupTheory.FiniteSimpleGroup.ThompsonNGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ThompsonNGroup.lean) · 68 public theorems · 10 definitions · 1,186 lines

Flags: 2 results depend on megatheorems

Formalization of J. G. Thompson's classification of minimal finite simple groups and finite nonabelian simple $N$-groups on the canonical classification carrier `TauCeti.CFSGIndex`:

1. **$2$-local solvability (`Group.IsTwoLocalSolvable`)**: normalizers of nontrivial $2$-subgroups are solvable, with isomorphism invariance, implication from `Group.IsNGroup`, and witnesses on $A_5$ and $A_5 \times \mathbb{Z}/2\mathbb{Z}$.
2. **Thompson family predicates on `TauCeti.CFSGIndex`**: index selectors `TauCeti.CFSGIndex.IsThompsonMinimalSimpleIndex`, `IsThompsonNGroupLiteralSixIndex`, and `IsThompsonNGroupIndex`; group predicates `Group.IsThompsonMinimalSimpleFamily`, `IsThompsonNGroupLiteralSixFamily`, and `IsThompsonNGroupFamily`; (under standard Lean axioms) finiteness and non-cyclicity; and universe-invariant classification statements.
3. **Witnesses (under standard Lean axioms)**: cardinalities of $\mathrm{PSL}_2(\mathbb{F}_q)$, $\mathrm{PSL}_3(\mathbb{F}_3)$, and $64 \mid |\mathrm{Sz}(2^{2m+1})|$; solvability of order-$24$ groups; minimal simple base cases ($A_5$, $A_1(7) \cong \mathrm{PSL}_2(\mathbb{F}_7)$) plus $M_{11}$; six-family order exclusion of $7{,}920$; and sharpness counterexamples on $A_6$, $\mathrm{Multiplicative}(\mathbb{Z}/2\mathbb{Z})$, `FreeGroup (Fin 2)`, and $A_8$.
4. **Canonical Thompson megatheorems and `@[megatheorem_corollary]` consequences**: `Group.isThompsonNGroupFamily_of_isNGroup`, `Group.isThompsonMinimalSimpleFamily_of_isMinimalSimple`, bridges, minimal simple subquotient classification for non-solvable finite groups, and refutations on $M_{11}$ and $A_8$.

**Main declarations**

- `Group.IsTwoLocalSolvable`, `Group.IsNGroup.isTwoLocalSolvable`, `Group.isTwoLocalSolvable_alternatingGroup_fin_five`, `Group.not_isTwoLocalSolvable_alternatingGroup_fin_five_prod_zmod_two`.
- `TauCeti.CFSGIndex.IsThompsonMinimalSimpleIndex`, `IsThompsonNGroupLiteralSixIndex`, `IsThompsonNGroupIndex`; `Group.IsThompsonMinimalSimpleFamily`, `IsThompsonNGroupLiteralSixFamily`, `IsThompsonNGroupFamily`; `Group.ThompsonNGroupClassificationStatement`, `Group.ThompsonMinimalSimpleClassificationStatement`.
- `Group.isSolvable_of_natCard_eq_twenty_four`, `Group.isMinimalSimple_and_isThompsonMinimalSimpleFamily_alternatingGroup_fin_five`, `Group.isMinimalSimple_and_isThompsonMinimalSimpleFamily_A_one_seven`, `TauCeti.CFSGIndex.expectedOrder_ne_7920_of_isThompsonNGroupLiteralSixIndex`, `Group.isNonabelianSimple_and_expectedOrder_ne_literalSix_sporadic_M11`, `alternatingGroup.not_isMinimalSimple_and_not_isThompsonMinimalSimple_fin_six`, `Group.isNGroup_and_not_isThompsonNGroupFamily_multiplicative_zmod_two`, `FreeGroup.infinite_and_not_isThompsonNGroupFamily_fin_two`, `alternatingGroup.not_isNGroup_and_expectedOrder_ne_fin_eight`.
- `Group.isThompsonNGroupFamily_of_isNGroup`, `Group.isThompsonMinimalSimpleFamily_of_isMinimalSimple`, `Group.isThompsonNGroupFamily_of_isMinimalSimple`, `Group.exists_isThompsonMinimalSimpleFamily_subquotient_of_not_isSolvable`, `Group.not_isThompsonNGroupLiteralSixFamily_sporadic_M11`, `alternatingGroup.not_isThompsonNGroupFamily_fin_eight`.

**Literature-linked results**

- *theorem, exact match* — Proves that N-groups are 2-locally solvable, inclusion of minimal simple indices in N-group indices, nonabelian simplicity of all listed families, and explicit checks on A_5, PSL(2, 7), M_11, and A_8. (6 declarations; Thompson 1968)

**Sources**: [Gorenstein 1982](https://doi.org/10.1007/978-1-4684-8497-7), *Finite Simple Groups*; [Thompson 1968](https://doi.org/10.1090/s0002-9904-1968-11953-6), *Nonsolvable finite groups all of whose local subgroups are solvable*


### The Thompson–Wielandt Theorem for Finite Amalgams

`PaperLib.GroupTheory.FiniteSimpleGroup.ThompsonWielandt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ThompsonWielandt.lean) · 1 public theorems · 4 definitions · 1,450 lines

This module proves the pure finite-group-theoretic Thompson–Wielandt theorem (Thompson 1970, Wielandt 1971, Weiss 1979, Fan 1986, van Bon 2007): given a finite group $G$ with subgroups $G_1, G_2$ whose intersection $B = G_1 \cap G_2$ is maximal in $G_2$, normal subgroups $N_i \trianglelefteq G_i$ contained in $B$ with $N_2$ the core of $B$ in $G_2$, a conjugating element $g \in G$ mapping $G_1$ to $G_2$ and normalizing $K = N_1 \cap N_2$, and no nontrivial subgroup of $B$ normal in both $G_1$ and $G_2$, the intersection $K = N_1 \cap N_2$ is a $p$-group for some prime $p$.

**Main declarations**

- `Subgroup.thompson_wielandt_isPGroup`: pure finite-group-theoretic Thompson–Wielandt theorem.

**Literature-linked results**

- *theorem, exact match* — Proves the Thompson–Wielandt theorem for finite amalgams: the normal subgroup intersection is a p-group for some prime p. (1 declaration; Thompson 1970)

**Sources**: [Praeger & Schneider 2018](https://doi.org/10.1017/9781139194006), *Permutation Groups and Cartesian Decompositions*; [Thompson 1970](https://doi.org/10.1016/0021-8693(70)90117-1), *Bounds for orders of maximal subgroups*; [van Bon 2003](https://doi.org/10.1112/s0024609302001418), *Thompson–Wielandt-like theorems revisited*


### Classification of Three-Prime and Odd-Square-Free Finite Simple Groups

`PaperLib.GroupTheory.FiniteSimpleGroup.ThreePrimeClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ThreePrimeClassification.lean) · 29 public theorems · 4 definitions · 1,477 lines

Flags: 5 results depend on megatheorems

Classifies two families of finite nonabelian simple groups via `TauCeti.CFSGIndex`, expected orders, and Zsigmondy's theorem:

1. **Pure `TauCeti.CFSGIndex` arithmetic (standard Lean axioms)**: Herzog's three-prime index classification (`TauCeti.CFSGIndex.primeFactors_card_eq_three_cases` and `primeFactors_card_eq_three_iff` — $A_5$, $A_6$, $A_1(7)$, $A_1(8)$, $A_1(17)$, $A_2(3)$, ${}^2 A_2(3)$, ${}^2 A_3(2)$) and Suzuki's $2^a p q r$ reduction (`TauCeti.CFSGIndex.not_sixteen_dvd_and_forall_odd_sq_cases` — $A_5$, $J_1$, $A_1(p)$, $p \ge 7$).
2. **Concrete witnesses and $\mathrm{PSL}$ bridges (standard Lean axioms)**: orders, prime-factor counts, and nonabelian simplicity for $A_5$, $A_6$, $J_1$, $\mathrm{PSL}_2(\mathbb{Z}/p\mathbb{Z})$ ($p \ge 5$), $\mathrm{PSL}_2(\mathbb{F}_8)$, $\mathrm{PSL}_3(\mathbb{Z}/3\mathbb{Z})$, and the four-prime witness $\mathrm{PSL}_2(\mathbb{Z}/11\mathbb{Z})$ of order $660$ (`Matrix.ProjectiveSpecialLinearGroup.primeFactors_card_fin_two_zmod_eleven`, `not_sixteen_dvd_natCard_fin_two_zmod_eleven`).
3. **Group-level CFSG corollaries (`@[megatheorem_corollary]`)**: `Group.IsNonabelianSimple.eq_three_prime_of_primeFactors_card_eq_three`, `Group.IsNonabelianSimple.eq_alternating_five_or_j1_or_psl2_of_not_sixteen_dvd`, `Group.IsNonabelianSimple.exists_psl2_prime_of_primeFactors_card_eq_four_of_not_sixteen_dvd`, and CFSG orders of ${}^2 A_2(3)$ ($6{,}048$) and ${}^2 A_3(2)$ ($25{,}920$).

**Public declarations** (extracted from source; the module docstring lists none)

`primeFactors_card_eq_three_cases`, `primeFactors_card_eq_three_iff`, `not_sixteen_dvd_and_forall_odd_sq_cases`, `alternatingGroup.primeFactors_card_fin_five`, `alternatingGroup.primeFactors_card_fin_six`, `expectedOrder_J1_primeFactors_card`, `not_sixteen_dvd_expectedOrder_J1`, `not_odd_prime_sq_dvd_expectedOrder_J1`, `expectedOrder_twistedA_two_three`, `expectedOrder_twistedA_three_two`, `zmodEquivValidLieTypeGroupA`, `zmodEquivValidLieTypeGroupA_apply`, `natCard_fin_two_zmod`, `natCard_fin_two_galoisField_two_three`, `natCard_fin_three_zmod_three`, `isNonabelianSimple_fin_two_zmod_of_five_le`, `isNonabelianSimple_fin_two_galoisField_two_three`, `isNonabelianSimple_fin_three_zmod_three`, `primeFactors_card_fin_two_zmod_seven`, `primeFactors_card_fin_two_galoisField_two_three`, `primeFactors_card_fin_two_zmod_seventeen`, `primeFactors_card_fin_three_zmod_three`, `primeFactors_card_fin_two_zmod_eleven`, `not_sixteen_dvd_natCard_fin_two_zmod_eleven`, `not_odd_prime_sq_dvd_natCard_fin_two_zmod_eleven`, `Group.IsNonabelianSimple.natCard_twistedA_two_three`, `Group.IsNonabelianSimple.natCard_twistedA_three_two`, `Group.IsNonabelianSimple.eq_three_prime_of_primeFactors_card_eq_three`, `Group.IsNonabelianSimple.eq_alternating_five_or_j1_or_psl2_of_not_sixteen_dvd`, `Group.IsNonabelianSimple.exists_psl2_prime_of_primeFactors_card_eq_four_of_not_sixteen_dvd`

**Literature-linked results**

- *theorem, exact match* — Proves Herzog classification of the eight three-prime finite nonabelian simple groups (K_3-groups) and classifies finite simple groups with odd-square-free order not divisible by 16. (5 declarations; Herzog 1968)

**Sources**: [Wilson 2009](https://doi.org/10.1007/978-1-84800-988-2), *The Finite Simple Groups*; [Gorenstein 1982](https://doi.org/10.1007/978-1-4684-8497-7), *Finite Simple Groups*; [Herzog 1968](https://doi.org/10.1016/0021-8693(68)90088-4), *On finite simple groups of order divisible by three primes only*


### Tutte's Bound for $s$-Arc-Transitive Cubic Graphs

`PaperLib.GroupTheory.FiniteSimpleGroup.TutteCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/TutteCubic.lean) · 2 public theorems · 2 definitions · 1,437 lines

Proves Tutte's theorem (1947, 1959) that every finite connected $3$-regular $(G, s)$-arc-transitive simple graph satisfies $s \le 5$, and admits a maximal $t$ with $s \le t \le 5$ such that $\Gamma$ is $(G, t)$-arc-transitive with trivial $t$-arc stabilizers.

**Main declarations**

- `SimpleGraph.tutte_cubic_stabilizer_eq_bot_of_max`: triviality of $t$-arc stabilizers at the maximal arc-transitivity index $t$ of a finite connected cubic graph.
- `SimpleGraph.tutte_cubic_semiregular_le_five`: Tutte's bound $t \le 5$ under semiregular $t$-arc transitivity on a finite connected cubic graph.

**Literature-linked results**

- *theorem, exact match* — Proves triviality of maximal t-arc stabilizers and Tutte bound s &lt;= 5 for finite connected cubic s-arc-transitive simple graphs. (2 declarations; Tutte 1947)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Tutte 1947](https://doi.org/10.1017/s0305004100023720), *A family of cubical graphs*; [Tutte 1959](https://doi.org/10.4153/cjm-1959-057-2), *On the Symmetry of Cubic Graphs*


### Elementary Two-Primes Gap Bounds

`PaperLib.GroupTheory.FiniteSimpleGroup.TwoPrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/TwoPrimes.lean) · 5 public theorems · 0 definitions · 313 lines

This module proves (under standard Lean axioms) the existence of two distinct primes in `(m, 2 * m - 6]` for `m ≥ 12`, together with the corollaries giving two distinct primes in `(n / 2, n - 6]` for `n ≥ 24` and in `(n / 2, n - 3]` for `n ≥ 17`. The proof adapts Erdős's central-binomial proof of Bertrand's postulate (`Mathlib.NumberTheory.Bertrand`) for `m ≥ 2048` and covers `12 ≤ m < 2048` via an explicit 12-pair prime ladder.

**Main declarations**

- `PaperLib.exists_two_primes_lt_and_le_two_mul_sub_six`: for `12 ≤ m`, two distinct primes in `(m, 2 * m - 6]`.
- `PaperLib.exists_two_primes_half_lt_and_le_sub_six`: for `24 ≤ n`, two distinct primes in `(n / 2, n - 6]`.
- `PaperLib.exists_two_primes_half_lt_and_le_sub_three`: for `17 ≤ n`, two distinct primes in `(n / 2, n - 3]`.
- `Equiv.Perm.exists_two_primes_gt_half_le_sub_six`, `Equiv.Perm.exists_two_primes_lps`: compatibility wrappers in `Equiv.Perm` derived from the `PaperLib` theorems above.

**Literature-linked results**

- *theorem, close match* — Proves existence of two distinct primes in (m, 2m - 6] for m >= 12 and in the Liebeck–Praeger–Saxl interval (n/2, n - k_max(n) - 3] for n >= 17. (2 declarations; Liebeck, Praeger & Saxl 1990)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Liebeck, Praeger & Saxl 1990](https://doi.org/10.1090/memo/0432), *The maximal factorizations of the finite simple groups and their automorphism groups*


### Isotropic Lines, Witt Transitivity on Lines, and Unitary Direct-Sum Proportion Bounds

`PaperLib.GroupTheory.FiniteSimpleGroup.UnitaryDirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/UnitaryDirectSum.lean) · 30 public theorems · 7 definitions · 1,393 lines

Line enumeration, isotropic Witt transitivity, double-counting direct-sum bounds, and exact rational proportion estimates for complementary nondegenerate subspace decompositions $V = U \oplus U'$ in finite-dimensional nondegenerate Hermitian spaces $(V, \Phi)$ over a finite field $E$ with quadratic involution $\sigma = \mathrm{star}$ of fixed field size $q$, proved under standard Lean axioms:

- Isotropic 1-subspaces `SingerCycle.unitaryIsotropicLines`, bridge to `Aschbacher.IsTotallyIsotropicSubspace`, disjoint partition of 1-subspaces into `SingerCycle.unitaryNondegenerateSubspaces Φ 1` and `SingerCycle.unitaryIsotropicLines Φ`, and exact enumeration (`SingerCycle.natCard_unitaryNondegenerateSubspaces_one`, `SingerCycle.natCard_unitaryIsotropicLines`, and partition identity into `qBinom`).
- Isotropic Witt transitivity (`SingerCycle.exists_hermitianUnitary_map_eq_isotropic`) via hyperbolic 2-plane completion using `relTrace_surjective`.
- Union bound over 1-subspaces in `U` and transitive double counting (`SingerCycle.unitary_directSum_proportion_ge_bound`), yielding the explicit lower bound `1 - (T₁ + T₂) ≤ ρ` on the proportion `ρ` of nondegenerate `e'`-subspaces `U'` complementary to a fixed nondegenerate `e`-subspace `U` when `dim V = e + e'`.
- Sharp rational estimates `T₁ + T₂ ≤ 2 / q ^ 2` for all `q ≥ 2`, `e, e' ≥ 1` and `T₁ + T₂ ≤ 9 / (5 * q ^ 2)` whenever `(e, e', q) ≠ (1, 1, 2)` (`SingerCycle.unitary_directSum_proportion_ge_two`, `SingerCycle.unitary_directSum_proportion_ge_nine_fifths`, and sharpness witness `SingerCycle.unitaryDirectSumTerm_sum_one_one_two`).

**Main declarations**

- `SingerCycle.unitaryIsotropicLines`, `SingerCycle.unitaryIsotropicLines_iff_isTotallyIsotropicSubspace`, `SingerCycle.disjoint_unitaryNondegenerateSubspaces_one_unitaryIsotropicLines`, `SingerCycle.mem_unitaryNondegenerateSubspaces_one_or_unitaryIsotropicLines`.
- `SingerCycle.unitaryNondegenerateLineCount`, `SingerCycle.unitaryIsotropicLineCount`, `SingerCycle.natCard_unitaryNondegenerateSubspaces_one`, `SingerCycle.natCard_unitaryIsotropicLines`, `SingerCycle.natCard_unitaryNondegenerateSubspaces_one_add_unitaryIsotropicLines`.
- `SingerCycle.exists_hermitianUnitary_map_eq_isotropic`.
- `SingerCycle.unitaryDirectSumNondegTerm`, `SingerCycle.unitaryDirectSumIsoTerm`, `SingerCycle.unitary_directSum_proportion_ge_bound`.
- `SingerCycle.unitaryDirectSumTerm_sum_le_two_div_sq`, `SingerCycle.unitaryDirectSumTerm_sum_le_nine_div_five_sq`, `SingerCycle.unitary_directSum_proportion_ge_two`, `SingerCycle.unitary_directSum_proportion_ge_nine_fifths`, `SingerCycle.unitaryDirectSumTerm_sum_one_one_two`.

**Literature-linked results**

- *theorem, exact match* — Proves exact isotropic and nondegenerate line counts, isotropic Witt transitivity, and explicit rational lower bounds on complementary nondegenerate unitary direct-sum proportions. (6 declarations; Glasby, Ihringer & Mattheus 2023)

**Sources**: [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Glasby, Ihringer & Mattheus 2023](https://doi.org/10.1007/s10623-023-01235-3), *The proportion of non-degenerate complementary subspaces in classical spaces*; [Glasby, Niemeyer & Praeger 2022](https://doi.org/10.1016/j.laa.2022.05.016), *Random generation of direct sums of finite non-degenerate subspaces*


### Nondegenerate Hermitian Subspaces, Witt Transitivity, Stabilizers, and Counting

`PaperLib.GroupTheory.FiniteSimpleGroup.UnitarySubspaces` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/UnitarySubspaces.lean) · 39 public theorems · 9 definitions · 1,244 lines

Subspace geometry and exact counting for nondegenerate Hermitian spaces $(V, \Phi)$ over a finite field $E$ equipped with a quadratic involution $\sigma = \mathrm{star}$ of fixed field size $q$, proved under standard Lean axioms:

- Restricted Hermitian forms `SingerCycle.hermitianRestrict`, orthogonal complements `SingerCycle.hermitianOrthogonal`, rank-nullity dimension formula, and nondegenerate subspace splitting (`IsCompl U (hermitianOrthogonal Φ U)`).
- Special unitary group `SingerCycle.specialHermitianUnitarySubgroup`, unitary determinant property, explicit norm-1 transvection-like scaling maps `SingerCycle.hermitianScale`, and Witt transitivity for `GU`, `SU`, and intermediate subgroups `SU ≤ G ≤ GU`.
- Setwise subspace stabilizer `SingerCycle.unitarySubspaceStabilizer`, product isomorphism with `GU(U) × GU(U⊥)`, and Kleidman--Liebeck Lemma 4.1.1(iv,v) surjectivity of restriction from `G ∩ stabilizer(U)` onto `GU(U)` when `dim U < dim V`.
- Exact fiber counts for unit-norm and isotropic vectors, inductive order formula for `GU(V)` (`q ^ (d ^ 2) * QCalculus.omegaProd d (-q)`), and count of nondegenerate `e`-subspaces (`q ^ (2 * e * (d - e)) * QCalculus.qBinomRatio (-q) d e`).

**Main declarations**

- `SingerCycle.hermitianRestrict`, `SingerCycle.hermitianOrthogonal`, `SingerCycle.hermitianOrthogonal_finrank`, `SingerCycle.unitaryNondegenerateSubspaces`, `SingerCycle.isCompl_hermitianOrthogonal_of_separatingLeft`, `SingerCycle.separatingLeft_hermitianRestrict_orthogonal`.
- `SingerCycle.specialHermitianUnitarySubgroup`, `SingerCycle.det_mem_unitary_of_mem_hermitianUnitarySubgroup`, `SingerCycle.exists_mem_unitaryNondegenerateSubspaces`.
- `SingerCycle.hermitianScale`, `SingerCycle.exists_hermitianUnitary_map_eq`, `SingerCycle.exists_specialHermitianUnitary_map_eq`, `SingerCycle.exists_mem_map_eq_of_specialHermitianUnitarySubgroup_le`.
- `SingerCycle.unitarySubspaceStabilizer`, `SingerCycle.unitarySubspaceStabilizerEquivProd`, `SingerCycle.exists_specialHermitianUnitary_restrict_eq`, `SingerCycle.unitary_stabilizer_restrict_surjective`.
- `SingerCycle.natCard_unit_sphere_hermitian`, `SingerCycle.natCard_isotropic_vectors_hermitian`, `SingerCycle.natCard_hermitianUnitarySubgroup_int`, `SingerCycle.natCard_hermitianUnitarySubgroup`, `SingerCycle.natCard_unitaryNondegenerateSubspaces`.

**Literature-linked results**

- *theorem, exact match* — Proves Witt transitivity of GU and SU on nondegenerate subspaces, unit-sphere and isotropic-vector counts, exact order of finite unitary groups, and exact count of nondegenerate Hermitian subspaces. (7 declarations; Grove 2001)

**Sources**: [Grove 2001](https://doi.org/10.1090/gsm/039), *Classical Groups and Geometric Algebra*; [Kleidman & Liebeck 1990](https://doi.org/10.1017/cbo9780511629235), *The Subgroup Structure of the Finite Classical Groups*


### Wreath-Product Order Bounds and `AGL(3, 2)` Recognition

`PaperLib.GroupTheory.FiniteSimpleGroup.WreathBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/WreathBound.lean) · 2 public theorems · 0 definitions · 383 lines

This module establishes the wreath-product order divisibility bound for transitive permutation groups acting on the translates of a nonempty subset and recognizes subgroups of `Perm (Fin 8)` of order `1344` containing a regular normal elementary abelian subgroup of order `8` as `AGL(3, 2)`.

**Main declarations**

- `Equiv.Perm.card_dvd_wreath_of_nonempty`: wreath-product order bound `|H| ∣ (b!)^k * k!` for a transitive permutation group and a nonempty subset of size `b` with `k` translates.
- `Equiv.Perm.mulEquiv_agl32_of_regular_elemAbelian_eight`: any subgroup `K ≤ Perm (Fin 8)` of order `1344` containing a regular elementary abelian normal subgroup `V` of order `8` is isomorphic to `AGL(3, 2) = ((Fin 3 → ZMod 2) ≃ᵃ[ZMod 2] (Fin 3 → ZMod 2))`.

**Literature-linked results**

- *theorem, exact match* — Proves the wreath-product order divisibility bound on translates of a nonempty subset and identifies order-1344 subgroups of S_8 with a regular normal elementary abelian order-8 subgroup as AGL(3, 2). (2 declarations; Dixon & Mortimer 1996)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*


### Elementary Properties of Isolated Involutions for Glauberman's $Z^*$-Theorem

`PaperLib.GroupTheory.FiniteSimpleGroup.ZStarElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ZStarElementary.lean) · 10 public theorems · 1 definitions · 409 lines

This module develops the elementary finite-group properties of an isolated involution $t \in P \in \mathrm{Syl}_2(G)$ ($t \ne 1$, $t^2 = 1$, $t^G \cap P = \{t\}$):

1. $t \in Z(P)$, so $P \le C_G(t)$ and $[G : C_G(t)]$ is odd;
2. **Glauberman's odd-order lemma**: for every $g \in G$, $\mathrm{ord}(t \cdot g t g^{-1})$ is odd;
3. **Fusion in $C_G(t)$**: two elements of $C_G(t)$ are $G$-conjugate iff $C_G(t)$-conjugate;
4. **Subgroup heredity** of isolated involutions;
5. **$Z^*$-factorization**: if $[t, H] \le O_{2'}(H)$, then $H = O_{2'}(H) \cdot C_H(t)$.

**Main declarations**

- `PraegerSocle.IsIsolatedInvolution`
- `PraegerSocle.IsIsolatedInvolution.odd_orderOf_mul_conj`
- `PraegerSocle.IsIsolatedInvolution.isConj_centralizer_iff`
- `PraegerSocle.IsIsolatedInvolution.subgroup`
- `PraegerSocle.exists_mul_mem_piCore_centralizer`

**Literature-linked results**

- *theorem, exact match* — Dihedral identities, centrality in P, odd centralizer index, Glauberman's odd-order lemma, fusion in C_G(t), subgroup heredity, and Z*-factorization. (10 declarations; Glauberman 1966)

**Sources**: Gorenstein 2007, *Finite Groups*; [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; [Glauberman 1966](https://doi.org/10.1016/0021-8693(66)90030-5), *Central elements in core-free groups*


### Cyclic $2$-Nilpotency and Unique-Involution Finite $2$-Groups

`PaperLib.GroupTheory.FiniteSimpleGroup.ZStarQuaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ZStarQuaternion.lean) · 3 public theorems · 0 definitions · 932 lines

This module supplies two structural finite-group ingredients needed in the reduction of Glauberman's $Z^*$-Theorem to Brauer–Suzuki:

1. **Burnside $2$-nilpotency for cyclic Sylow $2$-subgroups**: a finite group whose Sylow $2$-subgroup is cyclic is $2$-nilpotent (`isPNilpotent_two_of_isCyclic_sylow`).
2. **Unique-involution classification of finite $2$-groups**: a finite $2$-group with at most one element of order $2$ is either cyclic or isomorphic to a generalized quaternion group `QuaternionGroup (2 ^ (m - 1))` with $m \ge 2$ (`isCyclic_or_quaternion_of_unique_involution`).

**Main declarations**

- `PraegerSocle.isPNilpotent_two_of_isCyclic_sylow`
- `PraegerSocle.isCyclic_of_comm_unique_involution`
- `PraegerSocle.isCyclic_or_quaternion_of_unique_involution`

**Literature-linked results**

- *theorem, exact match* — Proves Burnside 2-nilpotency for finite groups with cyclic Sylow 2-subgroups and the classification of finite 2-groups with a unique involution as cyclic or generalized quaternion. (3 declarations; Gorenstein 2007)

**Sources**: Gorenstein 2007, *Finite Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Glauberman's $Z^*$-Theorem and Non-Existence of Isolated Involutions

`PaperLib.GroupTheory.FiniteSimpleGroup.ZStarTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ZStarTheorem.lean) · 2 public theorems · 0 definitions · 131 lines

This module assembles the proof of Glauberman's $Z^*$-Theorem for finite groups in `Type 0` (`PraegerSocle.zStarProperty_type`) from the minimal-counterexample reduction (`GlaubermanReduction`) and the Brauer–Suzuki theorems for generalized quaternion Sylow $2$-subgroups (`BrauerSuzukiLarge` for $|P| \ge 16$ and `BrauerSuzukiSmall` for $|P| = 8$), and derives the universe-polymorphic corollary that no finite nonabelian simple group admits an isolated involution (`PraegerSocle.not_hasIsolatedInvolution_of_isNonabelianSimple`).

**Public declarations** (extracted from source; the module docstring lists none)

`zStarProperty_type`, `not_hasIsolatedInvolution_of_isNonabelianSimple`

**Literature-linked results**

- *theorem, exact match* — Proves Glauberman's Z*-theorem for finite groups and deduces that no finite nonabelian simple group admits an isolated involution. (2 declarations; Glauberman 1966)

**Sources**: [Navarro 1998](https://doi.org/10.1017/cbo9780511526015), *Characters and Blocks of Finite Groups*; Gorenstein 2007, *Finite Groups*; [Glauberman 1966](https://doi.org/10.1016/0021-8693(66)90030-5), *Central elements in core-free groups*


### `p`-Elements and Conder's Conjecture on Sylow Cosets

`PaperLib.GroupTheory.FiniteSimpleGroup.ZappaCoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FiniteSimpleGroup/ZappaCoset.lean) · 27 public theorems · 3 definitions · 375 lines

Flags: states conjecture(s)

This module defines `p`-elements of a group (`Group.IsPElement`), develops their elementary algebraic and permutation-orbit API, and states Conder's conjecture on Sylow `p`-subgroup cosets consisting solely of `p`-elements in finite simple groups (`Group.ConderConjectureFor` and `Group.ConderConjecture`), together with unconditional base cases for finite abelian simple groups and concrete separating witnesses, under standard Lean axioms.

**Main declarations**

- `Group.IsPElement`, `Group.isPElement_def`, `Group.isPElement_one`, `Group.isPElement_iff_exists_pow_eq_one`, `Group.isPElement_iff_isPGroup_zpowers`, `Group.IsPElement.pow`, `Group.IsPElement.inv`, `Group.isPElement_inv`, `Group.IsPElement.zpow`, `Group.IsPElement.conj`, `Group.isPElement_mul_comm`, `Group.IsPElement.of_injective`, `IsPGroup.isPElement`, `Group.forall_coset_isPElement_mul_left`: definition and group-theoretic API for `p`-elements.
- `Group.isPElement_perm_iff_forall_natCard_orbit`, `Group.isPElement_mul_iff_of_disjoint`, `Group.IsPElement.orderOf_le_pow_of_card_lt`: orbit-length, disjoint-product, and order-bound characterizations of `p`-elements in finite symmetric groups.
- `Group.ConderConjectureFor`, `Group.conderConjectureFor_def`, `Group.conderConjectureFor_iff`, `Group.ConderConjectureFor.of_mulEquiv`, `Group.conderConjectureFor_iff_of_mulEquiv`, `Group.ConderConjecture`, `Group.conderConjecture_def`, `Group.conderConjecture_iff`, `Group.conderConjecture_iff_forall`, `Group.conderConjecture_iff_universe`: Conder's conjecture on nontrivial Sylow `p`-subgroup cosets consisting solely of `p`-elements.
- `Group.conderConjectureFor_of_isMulCommutative`, `Group.conderConjectureFor_multiplicative_zmod`, `Group.isPElement_and_not_isPElement_witness`: unconditional abelian-simple base case and separating witnesses.

**Literature-linked results**

- *conjecture, exact match* — Isolated open conjecture: Conder conjecture specialized to a finite simple group S on nontrivial Sylow p-subgroup cosets consisting solely of p-elements. (1 declaration; Conder 2017)
- *conjecture, exact match* — Isolated open conjecture: global Conder conjecture across all finite simple groups on nontrivial Sylow p-subgroup cosets consisting solely of p-elements. (1 declaration; Conder 2017)
- *theorem, close match* — Proves elementary p-element characterizations, isomorphism and universe invariance of Conder conjecture, and the abelian/cyclic base cases. (5 declarations; Conder 2017)

**Sources**: Gorenstein 2007, *Finite Groups*; [Zappa 1962](https://doi.org/10.1007/bf01650062), *Un problema sui laterali dei sottogruppi di Sylow di un gruppo finito*; [Conder 2017](https://doi.org/10.1016/j.aim.2017.04.011), *Answer to a 1962 question by Zappa on cosets of Sylow subgroups*


