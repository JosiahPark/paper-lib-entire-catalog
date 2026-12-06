# Braid Word

Area `PaperLib.KnotTheory.BraidWord` of DeepMind's PaperLib: 6 modules, 420 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Homogeneous` | 112 | Matrix Conway Leading Terms, Self-Linking Numbers, and Homogeneous Braids |
| `Planarity` | 81 | Planarity, Level Contiguity, Face Enumeration, and Khovanov Homology of Closed Braids |
| `PositiveSplit` | 51 | Sub-Braid Extraction, Van Buskirk Linking Bounds, and Positive Braid Splitting |
| `PositiveSquare` | 18 | Single-Crossing Connected-Sum Destabilization and Rudolph's Square-Ending Theorem |
| `SeifertEquivalence` | 66 | Canonical Integral Seifert Matrices, S-Equivalence, and Homogeneous Markov Minimality |
| `StrandPerm` | 92 | Strand Permutations, Closure Components, Pure Braid Words, and Flip Symmetry |

### Matrix Conway Leading Terms, Self-Linking Numbers, and Homogeneous Braids

`PaperLib.KnotTheory.BraidWord.Homogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/BraidWord/Homogeneous.lean) · 112 public theorems · 7 definitions · 966 lines

This module proves the degree bound and top-degree determinant coefficient of the canonical matrix Conway polynomial over commutative rings, develops the algebraic self-linking number on braid words and its compatibility with Markov braids (`PaperLib.KnotTheory.Braid.RibbonFramed`) along with connected-sum and disjoint-union laws, defines negative, homogeneous, and alternating braid words, and proves Stallings's unimodularity and Conway degree and monicity theorems for homogeneous and positive closed braids.

**Main declarations**

- `Matrix.coeff_seifertConwayDeterminant_of_gt`, `Matrix.coeff_seifertConwayDeterminant_card`, `Matrix.coeff_conwayPolynomial_of_gt`, `Matrix.natDegree_conwayPolynomial_le`, `Matrix.degree_conwayPolynomial_le`, `Matrix.coeff_conwayPolynomial_card`, `Matrix.conwayPolynomial_ne_zero_of_det_ne_zero`, `Matrix.natDegree_conwayPolynomial_of_det_ne_zero`, `Matrix.degree_conwayPolynomial_of_det_ne_zero`, `Matrix.leadingCoeff_conwayPolynomial_of_det_ne_zero`, `Matrix.isUnit_leadingCoeff_conwayPolynomial_of_isUnit_det`: degree bound `≤ |I|` and degree-`|I|` coefficient `(-1)^|I| * det V` of `Matrix.conwayPolynomial`.
- `TauCeti.BraidWord.selfLinking`, `TauCeti.MarkovBraid.selfLinking_toBraid`: algebraic self-linking number `wr(ŵ) - n` on braid words with word invariance, mirror, stabilization, connected-sum, and disjoint-union laws, plus Markov-braid connected-sum and disjoint-union laws.
- `TauCeti.BraidWord.IsNegative`, `TauCeti.BraidWord.IsHomogeneous`, `TauCeti.BraidWord.IsAlternating`: negative, homogeneous, and alternating braid-word predicates, permanence laws, and nontrivial witnesses on `BraidWord 2` and `BraidWord 3`.
- `TauCeti.BraidWord.StallingsLoop`, `TauCeti.BraidWord.StallingsLoop.equiv`, `TauCeti.BraidWord.StallingsLoop.instLinearOrder`: Stallings's level-first linear order `≺` on `w.seifertLoops`.
- `TauCeti.BraidWord.IsHomogeneous.isLowerTriangular_submatrix_seifertMatrix`, `TauCeti.BraidWord.IsHomogeneous.det_seifertMatrix`, `TauCeti.BraidWord.IsHomogeneous.isUnit_seifertMatrix`, `TauCeti.BraidWord.IsHomogeneous.natDegree_conwayPolynomial_seifertMatrix`, `TauCeti.BraidWord.IsPositive.monic_conwayPolynomial_seifertMatrix`: Stallings lower triangularity, unimodularity over `ℤ`, exact Conway degree, and monicity for positive braids.

**Literature-linked results**

- *theorem, narrower than source* — Stallings proves that closures of homogeneous braids are fibred; Lean proves the algebraic consequence that the canonical Seifert matrix is unimodular, so the Conway polynomial has unit leading coefficient. (3 declarations; Stallings 1978)
- *theorem, close match* — Cromwell: the Conway polynomial of a homogeneous link has degree equal to the first Betti number of the Seifert-algorithm surface; here for homogeneous closed braids, counted by the canonical Seifert loops. (1 declaration; Cromwell 1989)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Stallings 1978](https://doi.org/10.1090/pspum/032.2/520522), *Constructions of fibred knots and links*; [Cromwell 1989](https://doi.org/10.1112/jlms/s2-39.3.535), *Homogeneous links*; [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*


### Planarity, Level Contiguity, Face Enumeration, and Khovanov Homology of Closed Braids

`PaperLib.KnotTheory.BraidWord.Planarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/BraidWord/Planarity.lean) · 81 public theorems · 11 definitions · 1,039 lines

This module proves universal spherical planarity for closures of braid words, classifies the crossing-graph monodromy orbits, connectedness, ribbon Euler characteristic, and planar region count of closed braids in terms of used generator levels and active strands, and constructs canonical closed-braid specializations of normalized Khovanov cohomology and its Markov-invariant graded Euler characteristic.

**Main declarations**

- `TauCeti.OrientedPDCode.IsReidemeisterMove.isPlanar_iff`, `TauCeti.OrientedPDCode.ReidemeisterEquiv.isPlanar_iff`, `TauCeti.BraidWord.isPlanar_closure`, `TauCeti.OrientedPDCode.nonplanarOneCrossing`: Reidemeister invariance of planarity, universal planarity of braid closures, and a `1`-crossing nonplanar diagram.
- `TauCeti.BraidWord.usedLevels`, `TauCeti.BraidWord.activeStrands`, `TauCeti.BraidWord.UsesAllLevels`, `TauCeti.BraidWord.IsLevelContiguous`: used generator levels, active strand positions, all-level usage, and order-convex level contiguity of braid words.
- `TauCeti.BraidWord.mem_orbit_monodromyGroup_closure_iff`, `TauCeti.BraidWord.monodromyOrbitMaxLevel`, `TauCeti.BraidWord.closureMonodromyOrbitEquiv`, `TauCeti.BraidWord.card_monodromyOrbit_closure_add_card_usedLevels`, `TauCeti.BraidWord.eulerChar_closure`, `TauCeti.BraidWord.faceCount_closure`, `TauCeti.BraidWord.isConnected_closure_iff`: monodromy orbits, connectedness, Euler characteristic, and face count of closed braids.
- `TauCeti.BraidWord.khovanovComplex`, `TauCeti.BraidWord.khovanovHomology`, `TauCeti.BraidWord.khovanovEulerChar`, `TauCeti.BraidWord.khovanovEulerChar_eq_mul_eval₂_jonesPolynomial`, `TauCeti.BraidWord.khovanovEulerChar_eq_of_markovEquiv`: canonical closed-braid Khovanov complex, bigraded cohomology, cochain support bounds, Jones specialization, and Markov invariance.

**Literature-linked results**

- *theorem, close match* — The graded Euler characteristic of Khovanov cohomology is the unnormalised Jones polynomial, i.e. (q + q⁻¹) times the Jones polynomial. (1 declaration; Khovanov 2000)
- *theorem, close match* — The graded Euler characteristic of the Khovanov complex is the unnormalised Jones polynomial. (1 declaration; Bar-Natan 2002)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*


### Sub-Braid Extraction, Van Buskirk Linking Bounds, and Positive Braid Splitting

`PaperLib.KnotTheory.BraidWord.PositiveSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/BraidWord/PositiveSplit.lean) · 51 public theorems · 7 definitions · 1,499 lines

Right-to-left strand-subset tracking, order-preserving sub-braid extraction, mixed-crossing potential balance, Matsumoto unshuffle braid conjugation, exact linking-number formulas and Van Buskirk upper bounds for positive two-component links, and the crossing-change unshuffle splitting theorem for positive braid knots ending in a generator square.

**Main declarations**

- **Subset tracking & extraction**: `trackSubset`, `extractSub`, `mixedUpCount`, `mixedDownCount`, `flipUnder`, `isPositive_extractSub`, `permHom_extractSub`, `isKnot_extractSub`, `length_extractSub_add_mixed`, `mixedUpCount_eq_mixedDownCount`, `isPositive_connectedSum`.
- **Unshuffle conjugation**: `unshufflePerm`, `unshuffleBraid`, `unshuffleBraid_mul_flipUnder`, `exists_conj_unshuffleBraid_mul_sigma`.
- **Linking bounds & unshuffle splitting**: `IsPositive.totalLinkingNumber_eq_mixedDownCount`, `IsPositive.one_le_totalLinkingNumber_mul_sigma`, `IsPositive.totalLinkingNumber_mul_sigma_le_braidSeifertGenus`, `sum_range_div_two`, `four_mul_sum_range_div_two_le`, `IsPositive.exists_unshuffle_splitting`.

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Van Buskirk 1985](https://doi.org/10.1007/bfb0075018), *Positive knots have positive Conway polynomials*


### Single-Crossing Connected-Sum Destabilization and Rudolph's Square-Ending Theorem

`PaperLib.KnotTheory.BraidWord.PositiveSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/BraidWord/PositiveSquare.lean) · 18 public theorems · 2 definitions · 1,117 lines

This module proves three structural theorems for closed braids and positive braid knots:

1. **Single-crossing connected-sum Markov equivalence**: connecting two disjoint-block braids `b₁ ∈ BraidGroup (n + 1)` and `b₂ ∈ BraidGroup (m + 1)` by a single crossing `σ_n^ε` (`ε : ℤˣ`) at the separating level `n` is Markov equivalent to their connected sum `⟨n, b₁⟩.connectedSum ⟨m, b₂⟩`. Consequently, any braid word using some generator level `i` exactly once destabilizes to a connected sum on one fewer strand while preserving positivity and subtracting `1` from the word length; every braid knot of length `m` on `m + 1` strands is Markov equivalent to the trivial `1`-strand braid; and every braid knot reduces to a reduced braid word (every generator level appearing at least twice).
2. **Cyclic-shift length-drop theorem for full cycles**: for any single `(m + 1)`-cycle `π : Equiv.Perm (Fin (m + 1))` whose Coxeter length exceeds `m`, Matsumoto's positive lift `BraidGroup.ofPerm π` is conjugate in `BraidGroup (m + 1)` to `(α ++ ([(i, 1), (i, 1)] : BraidWord (m + 1))).toBraid` for a positive braid word `α` of length `(permCoxeterSystem (m + 1)).length π - 2`.
3. **Rudolph's square-ending theorem**: every positive braid word `w : BraidWord (m + 1)` closing to a knot with `m < w.length` is conjugate (hence Markov equivalent) in `BraidGroup (m + 1)` to a positive braid word of the same length ending in a repeated generator `[(i, 1), (i, 1)]`.

**Main declarations**

- `TauCeti.MarkovBraid.markovEquiv_disjointUnion_mul_sigma_zpow_connectedSum`, `TauCeti.MarkovBraid.markovEquiv_disjointUnion_mul_sigma_connectedSum`, `TauCeti.MarkovBraid.markovEquiv_disjointUnion_mul_sigma_inv_connectedSum`: single-crossing connected-sum Markov equivalences across arbitrary block sizes.
- `TauCeti.BraidWord.IsReduced`, `TauCeti.BraidWord.isReduced_def`, `TauCeti.BraidWord.isReduced_iff`, `TauCeti.BraidWord.IsReduced.two_mul_le_length`, `TauCeti.BraidWord.isReduced_nil_of_le_one`, `TauCeti.BraidWord.isReduced_trefoil_two`, `TauCeti.BraidWord.not_isReduced_single_sigma_zero`: reduced braid-word predicate (each level used at least twice), length bound, and nontrivial witnesses on `BraidWord 2`.
- `TauCeti.BraidWord.one_le_countP_of_isKnot`, `TauCeti.BraidWord.exists_markovEquiv_connectedSum_of_countP_eq_one`, `TauCeti.BraidWord.exists_markovEquiv_of_countP_eq_one`, `TauCeti.BraidWord.markovEquiv_one_of_length_eq`, `TauCeti.BraidWord.exists_markovEquiv_isReduced`, `TauCeti.BraidWord.IsPositive.exists_markovEquiv_isReduced`: single-use level destabilization, minimal-length unknot recognition, and reduction of closed braid knots to reduced words.
- `TauCeti.BraidGroup.exists_conj_ofPerm_eq_append_sq`: cyclic-shift length-drop theorem for Matsumoto lifts of non-Coxeter full cycles in `Equiv.Perm (Fin (m + 1))`.
- `TauCeti.BraidWord.IsPositive.exists_conj_append_sq`, `TauCeti.BraidWord.IsPositive.exists_markovEquiv_append_sq`: Rudolph's square-ending theorem for positive braid knots of length exceeding the braid index minus one.

**Literature-linked results**

- *theorem, close match* — Rudolph: a positive braid whose closure is a nontrivial knot is conjugate to a positive braid word containing the square of a generator. (2 declarations; Rudolph 1982)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Rudolph 1982](https://doi.org/10.1016/0040-9383(82)90014-3), *Non-trivial positive braids have positive signature*; [Van Buskirk 1985](https://doi.org/10.1007/bfb0075018), *Positive knots have positive Conway polynomials*


### Canonical Integral Seifert Matrices, S-Equivalence, and Homogeneous Markov Minimality

`PaperLib.KnotTheory.BraidWord.SeifertEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/BraidWord/SeifertEquivalence.lean) · 66 public theorems · 3 definitions · 859 lines

This module packages `w.seifertMatrix` into `w.integralSeifertMatrix : IntegralSquareMatrix` via the lexicographic bijection `w.seifertLoopsFinEquiv`, proves `#w.seifertLoops + #w.usedLevels = w.length`, establishes S-equivalence across Artin moves, cyclic rotations, Markov stabilizations, used-level free cancellations, and Markov equivalence on all-level words, proves strand-order flip laws, and derives Markov non-splittability and complexity minimality for homogeneous braids.

**Main declarations**

- `TauCeti.BraidWord.seifertLoopsFinEquiv`, `TauCeti.BraidWord.integralSeifertMatrix`: canonical lexicographic `Fin`-indexing and integral square Seifert matrix with S-equivalence bridges.
- `TauCeti.BraidWord.card_seifertLoops_add_card_usedLevels`, `TauCeti.BraidWord.UsesAllLevels.card_seifertLoops_add`: homology rank identity and all-level law.
- `TauCeti.BraidWord.ArtinEquiv.sEquivalent_integralSeifertMatrix`, `TauCeti.BraidWord.sEquivalent_integralSeifertMatrix_rotate`, `TauCeti.BraidWord.sEquivalent_integralSeifertMatrix_stabilize`, `TauCeti.BraidWord.sEquivalent_integralSeifertMatrix_insert_of_mem_usedLevels`, `TauCeti.BraidWord.not_sEquivalent_nil_canceling_pair_two`: elementary S-equivalences and sharpness of the used-level hypothesis on `BraidWord 2`.
- `TauCeti.BraidWord.levelPad`, `TauCeti.BraidWord.exists_toBraid_eq_and_usesAllLevels`, `TauCeti.BraidWord.sEquivalent_integralSeifertMatrix_of_toBraid_eq`, `TauCeti.MarkovEquiv.sEquivalent_integralSeifertMatrix`: all-level padding and Markov S-equivalence.
- `TauCeti.BraidWord.selfLinking_flip`, `TauCeti.MarkovBraid.selfLinking_flip`, `TauCeti.BraidWord.IsPositive.selfLinking_of_usesAllLevels`: flip and all-level self-linking laws.
- `TauCeti.BraidWord.IsHomogeneous.usesAllLevels_of_markovEquiv`, `TauCeti.BraidWord.IsHomogeneous.not_markovEquiv_strandIncl`, `TauCeti.BraidWord.IsHomogeneous.card_seifertLoops_le_of_markovEquiv`, `TauCeti.BraidWord.IsHomogeneous.length_add_le_of_markovEquiv`: Stallings Markov non-splittability and homology-rank/word-length minimality.

**Literature-linked results**

- *theorem, close match* — Seifert matrices of the same oriented link are S-equivalent; here for the canonical Seifert matrices of Markov-equivalent braid words using all levels. (1 declaration; Lickorish 1997)
- *theorem, close match* — Cromwell: the Conway polynomial of a homogeneous link has degree equal to the first Betti number of the Seifert-algorithm surface; here for homogeneous closed braids using all levels. (1 declaration; Cromwell 1989)
- *theorem, narrower than source* — Cromwell: Seifert's algorithm on a homogeneous diagram gives a minimal-genus Seifert surface; Lean proves minimality of the first Betti number among the canonical surfaces of Markov-equivalent closed braids. (1 declaration; Cromwell 1989)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Cromwell 1989](https://doi.org/10.1112/jlms/s2-39.3.535), *Homogeneous links*


### Strand Permutations, Closure Components, Pure Braid Words, and Flip Symmetry

`PaperLib.KnotTheory.BraidWord.StrandPerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/BraidWord/StrandPerm.lean) · 92 public theorems · 10 definitions · 1,068 lines

This module develops the upward and downward strand permutations of a braid word, the strand-order flip involution on Artin braid groups, braid words, and Markov braids, the canonical bijection between cycle orbits of the strand permutation and diagram components of the oriented closure PD-code, pure braid words, and the sign–parity congruences linking word length, closure writhe, strand count, and component count.

**Main declarations**

- `TauCeti.BraidWord.upwardPerm`: upward strand permutation of `w : BraidWord n`, satisfying `(u ++ v).upwardPerm = v.upwardPerm * u.upwardPerm` and `w.upwardPerm = (BraidGroup.permHom n w.toBraid)⁻¹`.
- `TauCeti.BraidWord.IsPure`: purity predicate `w.toBraid ∈ BraidGroup.pureSubgroup n`, with closure laws, `BraidWord.isPure_iff_componentCount_closure_eq`, and nontrivial witnesses.
- `TauCeti.BraidGroup.flip`, `TauCeti.BraidGroup.flipEquiv`, `TauCeti.BraidWord.flip`, `TauCeti.MarkovBraid.flip`: strand-order flip involution via `Fin.rev`, commuting with `mirror` and `reverse`, preserving `exponentSum` and `writhe`, intertwining `permHom` via `Fin.revPerm`, and preserving Artin, free-cancellation, and word equivalences.
- `TauCeti.BraidWord.strandComponent`, `TauCeti.BraidWord.closureComponentEquiv`: canonical surjection from `Fin n` to `w.closure.Component` and induced equivalence from cycle orbits of `BraidGroup.permHom n w.toBraid` to `w.closure.Component`, giving `componentCount_closure`, `componentCount_closure_eq_markov`, and `componentCount_closure_eq_one_iff`.
- `TauCeti.BraidWord.sign_permHom_toBraid`, `TauCeti.BraidWord.length_add_modEq_componentCount_closure`, `TauCeti.BraidWord.writhe_closure_add_modEq_componentCount_closure`: strand-permutation sign and mod-`2` congruences and parity corollaries for pure and single-component words.

**Literature-linked results**

- *theorem, close match* — The components of a closed braid correspond to the cycles of its strand permutation; here for the oriented closure PD-code. (2 declarations; Kassel & Turaev 2008)

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Artin 1947](https://doi.org/10.2307/1969218), *Theory of braids*


