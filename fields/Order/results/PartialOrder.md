# Partial Order

Area `PaperLib.Order.PartialOrder` of DeepMind's PaperLib: 34 modules, 1,904 public theorems, 406 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BigRamsey/Defs` | 42 | Big Ramsey Homogeneity and Big Ramsey Degrees on Preorders |
| `BigRamsey/Integers` | 4 | Order Duality of Pointwise Negation and Big Ramsey Degrees of the Integers |
| `BigRamsey/Omega` | 12 | Big Ramsey Degrees of $\omega$ and $\omega \cdot k$ |
| `ChoiceFunction/Basic` | 89 | Choice Functions on Ordered Sets: Lattice Structure, Conservativeness, and Path Independence |
| `ChoiceFunction/Elementary` | 63 | Elementary Choice Functions, Compatibility, and Diamond Witnesses |
| `ChoiceFunction/SetPlott` | 61 | Set Choice Functions, Plott Path Independence, and Poset Maximality |
| `DedekindMacNeilleSzpilrajn/MacNeilleSzpilrajn` | 92 | Dedekind–MacNeille Completion, Szpilrajn Extension, and Dushnik–Miller Order Dimension |
| `GradedPoset/Basic` | 61 | Graded Posets, Rank Functions, and Finite-Type $\mathbb{N}$-Graded Orders |
| `GradedPoset/BezLemma` | 21 | Stanley's Semilattice Completion and the Björner–Edelman–Ziegler (BEZ) Lattice Lemma |
| `GradedPoset/GeneratingFunction` | 32 | Rank and Characteristic Generating Functions of Graded Posets |
| `GradedPoset/RankedPoset` | 36 | Ranked Posets, Graded Posets, and Rank Functions |
| `HiraguchiTrotterDimension/TrotterMooreDimension` | 48 | Order Dimension, Trotter–Moore Cycles, Standard Examples, Ore's Theorem, and Hiraguchi's Bound |
| `Mereology/Basic` | 57 | Relational Mereology: Basic Relations, Mereological Sums, Suprema, and Local Transitivity |
| `Mereology/BooleanCompletion` | 92 | Mereological Sum Calculus and Tarski's Complete Boolean Algebra Representation |
| `Mereology/Defs` | 59 | Classical Relational and Order-Theoretic Mereology |
| `Mereology/Involved` | 72 | Existentially Involved Mereologies |
| `Mereology/LatticeCorrespondence` | 53 | Lattice-Theoretic Correspondence and Non-First-Order Axiomatizability of Mereology |
| `Mereology/Supplementation` | 21 | Relational Mereology: Supplementation Principles and Extensionality |
| `Northcott/Closure` | 37 | Closure Properties and Canonical Instances for Northcott Functions |
| `Northcott/Enumeration` | 20 | Canonical Nondecreasing Enumeration and Variational Duality for Northcott Functions |
| `Northcott/Sublevel` | 26 | Finite Sublevel Sets, Counting Functions, and Height Isolation for Northcott Maps |
| `Northcott/Summatory` | 34 | Natural-Fiber Regrouping, Infinite-Series Limits, and Stieltjes Jumps for Northcott Summatories |
| `Pomonoid/Basic` | 160 | Pomonoids, Residuated Commutative Pomonoids, Duoidal Relations, and $*$-Autonomous Posets |
| `Pomonoid/Chu` | 72 | The Poset Chu Construction, $*$-Autonomous Lattices, and Duoidal Lifting |
| `Pomonoid/ClosedLowerSet` | 107 | $+$-Closed Lower Sets, Inductive Closure, Lattice Structure, and Pomonoid Lifting |
| `Pomonoid/Day` | 108 | Day Convolution Pomonoids, Residuals, and Duoidal Preservation on Lower Sets |
| `SchnyderPlanarOrderDim/SchnyderPlanarDimension` | 8 | Schnyder's Planar Graph Dimension Theorem (`dim(I(G)) ≤ 3`) |
| `SeriesParallel/Basic` | 86 | Series–Parallel Posets, Order-Convex Cuts, and Basic Decomposability |
| `SeriesParallel/Decomposition` | 63 | Gordon's Lemma, Iterated Ordinal-Sum Decompositions, and Comparability Components |
| `SeriesParallel/Recognition` | 16 | Series–Parallel Recognition, Grabowski's Lemma, and Chain–Antichain Blocker Duality |
| `SeriesParallel/Valdes` | 17 | Valdes's Characterization of Series–Parallel Posets |
| `StrictWeakSemiorderFishb/ScottSuppesSemiorder` | 98 | Strict Weak Orders, Semiorders, and the Scott–Suppes Theorem |
| `Tolerance/Basic` | 50 | Tolerance Relations on Partially Ordered Sets |
| `TwoDimPermutationFerrers/PermutationFerrersDimension` | 87 | Two-Dimensional Posets, Permutation Posets, Planar Lattices, and Riguet–Cogis Ferrers Dimension |

### Big Ramsey Homogeneity and Big Ramsey Degrees on Preorders

`PaperLib.Order.PartialOrder.BigRamsey.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/BigRamsey/Defs.lean) · 42 public theorems · 6 definitions · 623 lines

This module introduces the foundational theory of $t$-homogeneity, big Ramsey homogeneity, big Ramsey bounds, and big Ramsey degrees for $n$-element subsets of a preordered set `α`:

1. **`PaperLib.Order.IsTHomogeneous`**: a subset `S : Set α` is $t$-homogeneous for a coloring `c : Set.powersetCard α n → κ` when the colors appearing on $n$-element subsets of `S` are covered by a `Finset κ` of cardinality at most `t` (equivalently, the `Set.encard` of the image of `c` on $\{e \in \binom{\alpha}{n} : e \subseteq S\}$ is at most `t`).
2. **`PaperLib.Order.IsBigRamseyHomogeneous`**: `S` is `α`-$t$-homogeneous for `c` when `Nonempty (S ≃o α)` and `PaperLib.Order.IsTHomogeneous c t S`.
3. **`PaperLib.Order.HasBigRamseyBound`**: `t` is a uniform big Ramsey bound for `n`-subsets of `α` when every finite coloring `Set.powersetCard α n → Fin (r + 1)` admits an `α`-$t$-homogeneous subset (extended in `PaperLib.Order.hasBigRamseyBound_forall_finite` to arbitrary finite color types in any universe).
4. **`PaperLib.Order.bigRamseyDegree`**: the infimum in `ℕ∞` of all `t : ℕ` satisfying `PaperLib.Order.HasBigRamseyBound α n t`, yielding `⊤` when no finite bound exists.

**Main declarations**

- `PaperLib.Order.IsTHomogeneous`, `PaperLib.Order.isTHomogeneous_iff`, `PaperLib.Order.IsTHomogeneous.mono_t`, `PaperLib.Order.IsTHomogeneous.mono_set`, `PaperLib.Order.IsTHomogeneous.comp`, `PaperLib.Order.IsTHomogeneous.image_embedding`, `PaperLib.Order.isTHomogeneous_zero_iff`, `PaperLib.Order.isTHomogeneous_zero_left`, `PaperLib.Order.isTHomogeneous_one_of_forall_eq`, `PaperLib.Order.isTHomogeneous_one_iff`, `PaperLib.Order.isTHomogeneous_iff_encard_le`
- `PaperLib.Order.IsBigRamseyHomogeneous`, `PaperLib.Order.isBigRamseyHomogeneous_iff`, `PaperLib.Order.IsBigRamseyHomogeneous.orderIso`, `PaperLib.Order.IsBigRamseyHomogeneous.isTHomogeneous`, `PaperLib.Order.IsBigRamseyHomogeneous.mono_t`, `PaperLib.Order.IsBigRamseyHomogeneous.comp`, `PaperLib.Order.IsBigRamseyHomogeneous.image_orderIso`
- `PaperLib.Order.HasBigRamseyBound`, `PaperLib.Order.hasBigRamseyBound_iff`, `PaperLib.Order.HasBigRamseyBound.mono`, `PaperLib.Order.hasBigRamseyBound_forall_finite`, `PaperLib.Order.hasBigRamseyBound_iff_forall_pos`, `PaperLib.Order.hasBigRamseyBound_iff_forall_finite`, `PaperLib.Order.hasBigRamseyBound_congr`, `PaperLib.Order.hasBigRamseyBound_of_orderEmbedding`, `PaperLib.Order.hasBigRamseyBound_zero_left`, `PaperLib.Order.not_hasBigRamseyBound_zero_of_nonempty`, `PaperLib.Order.one_le_bigRamseyDegree_of_nonempty`
- `PaperLib.Order.bigRamseyDegree`, `PaperLib.Order.bigRamseyDegree_def`, `PaperLib.Order.bigRamseyDegree_le_natCast_iff`, `PaperLib.Order.bigRamseyDegree_le_zero_iff`, `PaperLib.Order.bigRamseyDegree_eq_zero_iff`, `PaperLib.Order.natCast_lt_bigRamseyDegree_iff`, `PaperLib.Order.natCast_le_bigRamseyDegree_iff`, `PaperLib.Order.natCast_add_one_le_bigRamseyDegree_iff`, `PaperLib.Order.bigRamseyDegree_eq_natCast_iff`, `PaperLib.Order.bigRamseyDegree_eq_top_iff`, `PaperLib.Order.bigRamseyDegree_lt_top_iff`, `PaperLib.Order.bigRamseyDegree_congr`, `PaperLib.Order.bigRamseyDegree_le_card_of_forall`, `PaperLib.Order.card_le_bigRamseyDegree_of_surjOn`, `PaperLib.Order.card_le_bigRamseyDegree_of_forall_mem_range`, `PaperLib.Order.bigRamseyDegree_zero_left`, `PaperLib.Order.bigRamseyDegree_of_finite`

**Literature-linked results**

- *theorem, close match* — Finite-coloring equivalence, order-isomorphism invariance, and ℕ∞ infimum characterizations of big Ramsey degrees. (7 declarations; Kechris, Pestov & Todorčević 2005; Zucker 2018; Todorcevic 2010)

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Zucker 2018](https://doi.org/10.4171/ggd/483), *Big Ramsey degrees and topological dynamics*


### Order Duality of Pointwise Negation and Big Ramsey Degrees of the Integers

`PaperLib.Order.PartialOrder.BigRamsey.Integers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/BigRamsey/Integers.lean) · 4 public theorems · 7 definitions · 386 lines

This module establishes the order duality of pointwise set negation in ordered commutative additive groups and computes the exact big Ramsey degrees of the integer linear order $\zeta = (\mathbb{Z}, \le)$:

1. **`PaperLib.OrderIso.negSet`**: for any subset `S : Set G` of an ordered commutative additive group `G`, pointwise negation `x ↦ -x` defines an explicit order isomorphism `S ≃o (-S : Set G)ᵒᵈ` onto the order dual of `-S`.
2. **`PaperLib.Int.hasBigRamseyBound_two_pow` and `PaperLib.Int.bigRamseyDegree_eq_two_pow`**: for every `n : ℕ`, every finite coloring of `Set.powersetCard ℤ n` admits a `ℤ`-`2 ^ n`-homogeneous subset, and no smaller uniform bound exists; hence `PaperLib.Order.bigRamseyDegree n ℤ = ((2 ^ n : ℕ) : ℕ∞)`.

**Main declarations**

- `PaperLib.OrderIso.negSet`, `PaperLib.OrderIso.negSet_apply`, `PaperLib.OrderIso.negSet_symm_apply`
- `PaperLib.Int.hasBigRamseyBound_two_pow`, `PaperLib.Int.bigRamseyDegree_eq_two_pow`

**Literature-linked results**

- *theorem, close match* — Exact big Ramsey degree T(n, ℤ) = 2^n of n-element subsets of the integers under order embeddings. (2 declarations; Ramsey 1930; Kechris, Pestov & Todorčević 2005; Todorcevic 2010)

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*


### Big Ramsey Degrees of $\omega$ and $\omega \cdot k$

`PaperLib.Order.PartialOrder.BigRamsey.Omega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/BigRamsey/Omega.lean) · 12 public theorems · 2 definitions · 499 lines

This module establishes the foundational big Ramsey degree evaluations for the countable infinite well-order $\omega$ (represented by `ℕ`, `Set.Iio (ω : Ordinal.{u})`, and `(ω : Ordinal.{u}).ToType`) and its finite lexicographic multiples $\omega \cdot k$ (represented by `Fin k ×ₗ ℕ`, `Set.Iio (ω * (k : Ordinal.{u}))`, and `(ω * (k : Ordinal.{u})).ToType`):

1. **Infinite Ramsey's Theorem (`PaperLib.Nat.hasBigRamseyBound_one`, `PaperLib.Nat.bigRamseyDegree_eq_one`)**: for every `n : ℕ`, `PaperLib.Order.bigRamseyDegree n ℕ = 1`.
2. **Lexicographic Finite Multiples (`PaperLib.Order.hasBigRamseyBound_lexProd_fin_nat`, `PaperLib.Order.bigRamseyDegree_lexProd_fin_nat`)**: for all `n, k : ℕ`, `PaperLib.Order.bigRamseyDegree n (Fin k ×ₗ ℕ) = ((k ^ n : ℕ) : ℕ∞)`.
3. **Countable Ordinals (`PaperLib.Ordinal.iioOmega0OrderIso`, `PaperLib.Ordinal.iioOmega0MulNatCastOrderIso`)**: explicit order isomorphisms transporting these evaluations to `Set.Iio (ω : Ordinal.{u})`, `(ω : Ordinal.{u}).ToType`, `Set.Iio (ω * (k : Ordinal.{u}))`, and `(ω * (k : Ordinal.{u})).ToType`.

**Main declarations**

- `PaperLib.Nat.hasBigRamseyBound_one`, `PaperLib.Nat.bigRamseyDegree_eq_one`
- `PaperLib.Order.hasBigRamseyBound_lexProd_fin_nat`, `PaperLib.Order.bigRamseyDegree_lexProd_fin_nat`
- `PaperLib.Ordinal.iioOmega0OrderIso`, `PaperLib.Ordinal.iioOmega0OrderIso_apply`, `PaperLib.Ordinal.iioOmega0OrderIso_symm_apply`
- `PaperLib.Ordinal.iioOmega0MulNatCastOrderIso`, `PaperLib.Ordinal.iioOmega0MulNatCastOrderIso_apply`, `PaperLib.Ordinal.iioOmega0MulNatCastOrderIso_symm_apply`
- `PaperLib.Ordinal.bigRamseyDegree_Iio_omega0`, `PaperLib.Ordinal.bigRamseyDegree_toType_omega0`, `PaperLib.Ordinal.bigRamseyDegree_Iio_omega0_mul_natCast`, `PaperLib.Ordinal.bigRamseyDegree_toType_omega0_mul_natCast`

**Literature-linked results**

- *theorem, exact match* — Infinite Ramsey's theorem expressed as the exact big Ramsey degree T(n, ℕ) = T(n, ω) = 1. (4 declarations; Ramsey 1930; Kechris, Pestov & Todorčević 2005)
- *theorem, close match* — Exact big Ramsey degree T(n, Fin k ×ₗ ℕ) = T(n, ω · k) = k^n via iterated infinite Ramsey's theorem and block-pattern lower-bound colorings. (4 declarations; Ramsey 1930; Kechris, Pestov & Todorčević 2005; Todorcevic 2010)

**Sources**: [Todorcevic 2010](https://doi.org/10.1515/9781400835409), *Introduction to Ramsey Spaces*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*


### Choice Functions on Ordered Sets: Lattice Structure, Conservativeness, and Path Independence

`PaperLib.Order.PartialOrder.ChoiceFunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/ChoiceFunction/Basic.lean) · 89 public theorems · 8 definitions · 761 lines

This module develops the foundational order-theoretic theory of choice functions on ordered sets under standard Lean axioms, establishing their complete lattice structure, the equivalence of conservativeness with the Komornik–Komornik–Viauroux condition, Plott's path independence theorem and its sharpness, supremum closure of conservative choice functions, and the characterization of conservative choice functions on linear orders via constant choice functions:

1. **Choice functions and complete lattice structure**: a `PaperLib.Order.ChoiceFunction P` on a type equipped with `≤` is a contraction `f : LowerSet P → LowerSet P` satisfying `f X ≤ X`. Pointwise ordering turns `PaperLib.Order.ChoiceFunction P` into a complete lattice in which binary joins, binary meets, arbitrary joins, `⊥`, `⊤ = id`, and nonempty meets are computed pointwise, while `sInf S` intersects with the identity (`(sInf S) X = X ⊓ ⨅ f ∈ S, f X`) so that `sInf ∅ = ⊤`.
2. **Heredity, outcast, conservativeness, and path independence**: definitions and API for `PaperLib.Order.ChoiceFunction.IsHereditary`, `PaperLib.Order.ChoiceFunction.IsOutcast`, `PaperLib.Order.ChoiceFunction.IsConservative`, `PaperLib.Order.ChoiceFunction.IsPathIndependent`, and `PaperLib.Order.ChoiceFunction.IsArbitraryPathIndependent`, together with the Komornik–Komornik–Viauroux single-condition equivalence `PaperLib.Order.ChoiceFunction.isConservative_iff_kkv` and idempotence (`PaperLib.Order.ChoiceFunction.IsOutcast.idem`, `PaperLib.Order.ChoiceFunction.IsConservative.idem`).
3. **Plott's path independence theorem and sharpness**: every conservative choice function satisfies arbitrary path independence (`PaperLib.Order.ChoiceFunction.IsConservative.isArbitraryPathIndependent`) and binary path independence (`PaperLib.Order.ChoiceFunction.IsConservative.isPathIndependent`), and conversely binary path independence implies the outcast property (`PaperLib.Order.ChoiceFunction.IsPathIndependent.isOutcast`). The threshold choice function `PaperLib.Order.ChoiceFunction.boolThresholdCF` on `Bool` demonstrates that even arbitrary path independence does not imply heredity (`PaperLib.Order.ChoiceFunction.not_isHereditary_boolThresholdCF`).
4. **Join closure and linear-order characterization**: `IsHereditary`, `IsOutcast`, and `IsConservative` are closed under `⊥`, `⊤`, binary joins `⊔`, and arbitrary joins `sSup` and `iSup`. Constant choice functions `PaperLib.Order.ChoiceFunction.const I` (`X ↦ I ⊓ X`) embed `LowerSet P` into conservative choice functions preserving `⊥`, `⊤`, and all joins (`const_top`, `const_bot`, `const_sup`, `const_sSup`, `const_iSup`), and on any linear order every conservative choice function has the form `const (f ⊤)` (`PaperLib.Order.ChoiceFunction.eq_const_top_of_linearOrder`, `PaperLib.Order.ChoiceFunction.isConservative_iff_exists_eq_const`).

**Main definitions**

- `PaperLib.Order.ChoiceFunction`, `PaperLib.Order.ChoiceFunction.instFunLike`, `PaperLib.Order.ChoiceFunction.instPartialOrder`, `PaperLib.Order.ChoiceFunction.instCompleteLattice`, `PaperLib.Order.ChoiceFunction.instInhabited`
- `PaperLib.Order.ChoiceFunction.IsHereditary`, `PaperLib.Order.ChoiceFunction.IsOutcast`, `PaperLib.Order.ChoiceFunction.IsConservative`, `PaperLib.Order.ChoiceFunction.IsPathIndependent`, `PaperLib.Order.ChoiceFunction.IsArbitraryPathIndependent`
- `PaperLib.Order.ChoiceFunction.boolThresholdCF`, `PaperLib.Order.ChoiceFunction.const`

**Main results**

- `PaperLib.Order.ChoiceFunction.ext`, `PaperLib.Order.ChoiceFunction.choice_le`, `PaperLib.Order.ChoiceFunction.le_iff`, `PaperLib.Order.ChoiceFunction.sup_apply`, `PaperLib.Order.ChoiceFunction.inf_apply`, `PaperLib.Order.ChoiceFunction.sSup_apply`, `PaperLib.Order.ChoiceFunction.iSup_apply`, `PaperLib.Order.ChoiceFunction.sInf_apply`, `PaperLib.Order.ChoiceFunction.sInf_apply_of_nonempty`, `PaperLib.Order.ChoiceFunction.iInf_apply`, `PaperLib.Order.ChoiceFunction.iInf_apply_of_nonempty`
- `PaperLib.Order.ChoiceFunction.isConservative_iff_kkv`, `PaperLib.Order.ChoiceFunction.IsOutcast.idem`, `PaperLib.Order.ChoiceFunction.IsConservative.idem`, `PaperLib.Order.ChoiceFunction.IsOutcast.eq_bot_of_le`
- `PaperLib.Order.ChoiceFunction.IsConservative.isArbitraryPathIndependent`, `PaperLib.Order.ChoiceFunction.IsConservative.isPathIndependent`, `PaperLib.Order.ChoiceFunction.IsPathIndependent.idem`, `PaperLib.Order.ChoiceFunction.IsPathIndependent.isOutcast`, `PaperLib.Order.ChoiceFunction.isArbitraryPathIndependent_boolThresholdCF`, `PaperLib.Order.ChoiceFunction.isPathIndependent_boolThresholdCF`, `PaperLib.Order.ChoiceFunction.not_isHereditary_boolThresholdCF`, `PaperLib.Order.ChoiceFunction.exists_isArbitraryPathIndependent_not_isHereditary_bool`
- `PaperLib.Order.ChoiceFunction.bot_isConservative`, `PaperLib.Order.ChoiceFunction.top_isConservative`, `PaperLib.Order.ChoiceFunction.isHereditary_sSup`, `PaperLib.Order.ChoiceFunction.isOutcast_sSup`, `PaperLib.Order.ChoiceFunction.isConservative_sSup`, `PaperLib.Order.ChoiceFunction.isConservative_iSup`, `PaperLib.Order.ChoiceFunction.isConservative_sup`
- `PaperLib.Order.ChoiceFunction.const_isConservative`, `PaperLib.Order.ChoiceFunction.const_injective`, `PaperLib.Order.ChoiceFunction.const_inj`, `PaperLib.Order.ChoiceFunction.eq_const_top_of_linearOrder`, `PaperLib.Order.ChoiceFunction.isConservative_iff_exists_eq_const`

**Literature-linked results**

- *theorem, exact match* — Komornik–Komornik–Viauroux single-condition characterization of conservative choice functions on ordered sets. (2 declarations; Komornik, Komornik & Viauroux 2011)
- *theorem, close match* — Plott's path independence law on poset lower sets: conservativeness implies arbitrary path independence, path independence implies outcast, and a sharp counterexample shows heredity does not follow on non-Boolean lower-set lattices. (5 declarations; Plott 1973)
- *theorem, exact match* — Closure of conservative choice functions under arbitrary joins and characterization of conservative choice functions on linear orders as constant choice functions. (3 declarations; Danilov 2022)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Danilov 2022](https://doi.org/10.1007/s11083-022-09618-2), *Choice Functions on Posets*; [Komornik, Komornik & Viauroux 2011](https://doi.org/10.1007/s10474-011-0165-4), *Stable schedule matchings*; [Plott 1973](https://doi.org/10.2307/1914037), *Path Independence, Rationality, and Social Choice*


### Elementary Choice Functions, Compatibility, and Diamond Witnesses

`PaperLib.Order.PartialOrder.ChoiceFunction.Elementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/ChoiceFunction/Elementary.lean) · 63 public theorems · 9 definitions · 954 lines

This module develops Danilov's order-theoretic theory of elementary choice functions on preorders and their compatibility with general choice functions under standard Lean axioms, building on `PaperLib.Order.ChoiceFunction`:

1. **Initial-segment characterization of well-orders**: injectivity of `LowerSet.Iio` on linear orders (`PaperLib.LowerSet.Iio_injective`, `PaperLib.LowerSet.Iio_inj`) and the characterization `WellFoundedLT I` iff every proper lower set `V ≠ ⊤` has the form `LowerSet.Iio i` (`PaperLib.Order.wellFoundedLT_iff_forall_lowerSet_ne_top_eq_Iio` and its unique-witness variant `PaperLib.Order.wellFoundedLT_iff_forall_lowerSet_ne_top_existsUnique_Iio`).
2. **Elementary choice functions**: for a sequence `a : I → P` in a preorder `P`, `PaperLib.Order.ChoiceFunction.elementary a` maps each lower set `X` to `X ⊓ lowerClosure (a '' {j : I | ∀ l < j, a l ∉ X})`. For well-ordered `I`, we establish the first-index `WellFoundedLT.min` formulation (`elementary_apply_eq_of_exists`, `elementary_apply_eq_of_forall_notMem`, `elementary_apply_eq_dite`), empty and singleton specializations (`elementary_empty`, `elementary_unique`), order-isomorphism reindexing invariance (`elementary_comp_orderIso`), and the non-repeating first-occurrence reduction (`PaperLib.Order.ChoiceFunction.firstOccurIndex`, `PaperLib.Order.ChoiceFunction.firstOccurSeq`, `firstOccurSeq_injective`, `elementary_firstOccurSeq`).
3. **Conservativeness of elementary choice functions**: every `PaperLib.Order.ChoiceFunction.elementary a` is hereditary (`elementary_isHereditary`), and when `I` is well-ordered it satisfies outcast (`elementary_isOutcast`) and is conservative (`elementary_isConservative`).
4. **Compatibility, antichain sequences, and domination**: complementary filter ideals `PaperLib.Order.ChoiceFunction.seqComplFilter`, compatibility `PaperLib.Order.ChoiceFunction.Compatible`, antichain sequences `PaperLib.Order.ChoiceFunction.IsACSequence` (injectivity, antichain range, and self-compatibility of elementary choice functions of AC-sequences), and the domination theorem `PaperLib.Order.ChoiceFunction.elementary_le_of_compatible` showing `elementary a ≤ f` whenever `f` is hereditary and compatible with `a`.
5. **Diamond poset witnesses**: explicit witnesses on `Bool × Bool` (`PaperLib.Order.ChoiceFunction.diamondACSeq`, `PaperLib.Order.ChoiceFunction.diamondACSeqAlt`, `PaperLib.Order.ChoiceFunction.diamondOutcastCF`) proving that `elementary diamondACSeq` is conservative and non-constant, that its join with `elementary diamondACSeqAlt` is constant while their meet fails outcast, and that `Compatible` without heredity does not force `elementary a ≤ f`.

**Main definitions**

- `PaperLib.Order.ChoiceFunction.elementary`, `PaperLib.Order.ChoiceFunction.firstOccurIndex`, `PaperLib.Order.ChoiceFunction.firstOccurSeq`, `PaperLib.Order.ChoiceFunction.seqComplFilter`, `PaperLib.Order.ChoiceFunction.Compatible`, `PaperLib.Order.ChoiceFunction.IsACSequence`
- `PaperLib.Order.ChoiceFunction.diamondACSeq`, `PaperLib.Order.ChoiceFunction.diamondACSeqAlt`, `PaperLib.Order.ChoiceFunction.diamondOutcastCF`

**Main results**

- `PaperLib.LowerSet.Iio_injective`, `PaperLib.LowerSet.Iio_inj`, `PaperLib.Order.wellFoundedLT_iff_forall_lowerSet_ne_top_eq_Iio`, `PaperLib.Order.wellFoundedLT_iff_forall_lowerSet_ne_top_existsUnique_Iio`
- `PaperLib.Order.ChoiceFunction.elementary_def`, `PaperLib.Order.ChoiceFunction.elementary_apply`, `PaperLib.Order.ChoiceFunction.mem_elementary_iff`, `PaperLib.Order.ChoiceFunction.elementary_apply_eq_of_exists`, `PaperLib.Order.ChoiceFunction.elementary_apply_eq_of_forall_notMem`, `PaperLib.Order.ChoiceFunction.elementary_apply_eq_dite`, `PaperLib.Order.ChoiceFunction.elementary_empty`, `PaperLib.Order.ChoiceFunction.elementary_unique`, `PaperLib.Order.ChoiceFunction.elementary_comp_orderIso`, `PaperLib.Order.ChoiceFunction.firstOccurIndex_def`, `PaperLib.Order.ChoiceFunction.mem_firstOccurIndex_iff`, `PaperLib.Order.ChoiceFunction.firstOccurSeq_def`, `PaperLib.Order.ChoiceFunction.firstOccurSeq_apply`, `PaperLib.Order.ChoiceFunction.firstOccurSeq_injective`, `PaperLib.Order.ChoiceFunction.elementary_firstOccurSeq`
- `PaperLib.Order.ChoiceFunction.elementary_isHereditary`, `PaperLib.Order.ChoiceFunction.elementary_isOutcast`, `PaperLib.Order.ChoiceFunction.elementary_isConservative`
- `PaperLib.Order.ChoiceFunction.seqComplFilter_def`, `PaperLib.Order.ChoiceFunction.seqComplFilter_eq_compl_upperClosure_Iio`, `PaperLib.Order.ChoiceFunction.mem_seqComplFilter_iff`, `PaperLib.Order.ChoiceFunction.seqComplFilter_anti`, `PaperLib.Order.ChoiceFunction.seqComplFilter_eq_top_of_isBot`, `PaperLib.Order.ChoiceFunction.seqComplFilter_comp_orderIso`, `PaperLib.Order.ChoiceFunction.compatible_def`, `PaperLib.Order.ChoiceFunction.compatible_iff`, `PaperLib.Order.ChoiceFunction.Compatible.mem_choice`, `PaperLib.Order.ChoiceFunction.Compatible.injective`, `PaperLib.Order.ChoiceFunction.Compatible.comp_orderIso`, `PaperLib.Order.ChoiceFunction.Compatible.mono`, `PaperLib.Order.ChoiceFunction.isACSequence_def`, `PaperLib.Order.ChoiceFunction.isACSequence_iff`, `PaperLib.Order.ChoiceFunction.IsACSequence.not_le`, `PaperLib.Order.ChoiceFunction.IsACSequence.injective`, `PaperLib.Order.ChoiceFunction.IsACSequence.isAntichain_range`, `PaperLib.Order.ChoiceFunction.isACSequence_iff_injective_and_isAntichain_range`, `PaperLib.Order.ChoiceFunction.IsACSequence.mem_seqComplFilter`, `PaperLib.Order.ChoiceFunction.IsACSequence.mem_elementary_seqComplFilter`, `PaperLib.Order.ChoiceFunction.IsACSequence.compatible_elementary`, `PaperLib.Order.ChoiceFunction.elementary_le_of_compatible`
- `PaperLib.Order.ChoiceFunction.diamondACSeq_apply`, `PaperLib.Order.ChoiceFunction.diamondACSeqAlt_apply`, `PaperLib.Order.ChoiceFunction.isACSequence_diamondACSeq`, `PaperLib.Order.ChoiceFunction.isACSequence_diamondACSeqAlt`, `PaperLib.Order.ChoiceFunction.elementary_diamondACSeq_isConservative`, `PaperLib.Order.ChoiceFunction.compatible_elementary_diamondACSeq`, `PaperLib.Order.ChoiceFunction.elementary_diamondACSeq_ne_const`, `PaperLib.Order.ChoiceFunction.elementary_diamondACSeq_sup_alt`, `PaperLib.Order.ChoiceFunction.elementary_diamondACSeq_lt_const_offDiag`, `PaperLib.Order.ChoiceFunction.not_isOutcast_elementary_diamondACSeq_inf_alt`, `PaperLib.Order.ChoiceFunction.isArbitraryPathIndependent_diamondOutcastCF`, `PaperLib.Order.ChoiceFunction.isOutcast_diamondOutcastCF`, `PaperLib.Order.ChoiceFunction.compatible_diamondOutcastCF_diamondACSeq`, `PaperLib.Order.ChoiceFunction.not_isHereditary_diamondOutcastCF`, `PaperLib.Order.ChoiceFunction.not_elementary_diamondACSeq_le_diamondOutcastCF`

**Literature-linked results**

- *theorem, exact match* — A linear order is well-ordered if and only if every proper lower set is a principal initial segment Iio i. (2 declarations; Harzheim 2005)
- *theorem, exact match* — Every elementary choice function is conservative, compatible with its generating antichain sequence, and dominated by any hereditary choice function compatible with that sequence. (8 declarations; Danilov 2022)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*; [Danilov 2022](https://doi.org/10.1007/s11083-022-09618-2), *Choice Functions on Posets*


### Set Choice Functions, Plott Path Independence, and Poset Maximality

`PaperLib.Order.PartialOrder.ChoiceFunction.SetPlott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/ChoiceFunction/SetPlott.lean) · 61 public theorems · 11 definitions · 629 lines

This module develops the classical theory of choice functions `C : Set α → Set α` on arbitrary subsets of a universe-polymorphic type `α`, complementing `PaperLib.Order.ChoiceFunction` (choice functions on lower sets of an ordered set) and `PaperLib.Finset.IsCoViolatorOp` (finite co-violator operators). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.SetChoice.IsChoiceFun`, `PaperLib.Order.SetChoice.IsConsistent`, `PaperLib.Order.SetChoice.IsSubstitutable`, `PaperLib.Order.SetChoice.IsPathIndependent`, `PaperLib.Order.SetChoice.IsSymmPathIndependent`, `PaperLib.Order.SetChoice.IsPlott`: core choice-function predicates on `Set α → Set α`.
- `PaperLib.Order.SetChoice.maximalChoice`: maximal-element choice operator on a type with `≤`.
- `PaperLib.Order.SetChoice.discreteLowerSetEquiv`, `PaperLib.Order.SetChoice.ofSetChoice`, `PaperLib.Order.SetChoice.toSetChoice`, `PaperLib.Order.SetChoice.finsetRestrict`: canonical bridges to `PaperLib.Order.ChoiceFunction` and `PaperLib.Finset.IsCoViolatorOp`.

**Main results**

- `PaperLib.Order.SetChoice.IsPlott.isPathIndependent`, `PaperLib.Order.SetChoice.IsPlott.isSymmPathIndependent`, `PaperLib.Order.SetChoice.IsPathIndependent.isConsistent`, `PaperLib.Order.SetChoice.IsPathIndependent.isSubstitutable`, `PaperLib.Order.SetChoice.IsSymmPathIndependent.isConsistent`, `PaperLib.Order.SetChoice.IsSymmPathIndependent.isSubstitutable`, `PaperLib.Order.SetChoice.isPlott_iff_isPathIndependent`, `PaperLib.Order.SetChoice.isPlott_iff_isSymmPathIndependent`, `PaperLib.Order.SetChoice.isPlott_iff_kkv`, `PaperLib.Order.SetChoice.IsPlott.biUnion_finset`: Plott's path independence equivalences and finite indexed path independence.
- `PaperLib.Order.SetChoice.isChoiceFun_maximalChoice`, `PaperLib.Order.SetChoice.isSubstitutable_maximalChoice`, `PaperLib.Order.SetChoice.isConsistent_maximalChoice`, `PaperLib.Order.SetChoice.isPlott_maximalChoice`, `PaperLib.Order.SetChoice.isPlott_maximalChoice_of_finite`, `PaperLib.Order.SetChoice.not_isConsistent_maximalChoice_nat`: maximal-element choice on preorders and sharpness on `ℕ`.
- `PaperLib.Order.SetChoice.isConservative_ofSetChoice_iff`, `PaperLib.Order.SetChoice.isPlott_toSetChoice_iff`, `PaperLib.Order.SetChoice.isCoViolatorOp_finsetRestrict`: equivalences with `PaperLib.Order.ChoiceFunction.IsConservative` and `PaperLib.Finset.IsCoViolatorOp`.

**Literature-linked results**

- *theorem, exact match* — Plott's path independence theorem (1973): on P(α), consistency plus substitutability is equivalent to one-sided and symmetric path independence. (4 declarations; Plott 1973)
- *theorem, exact match* — Danilov–Koshevoy (2004/2005) analysis of Plott choice functions: maximal-element realization on finite posets and equivalence with conservative choice functions on discrete posets and co-violator operators. (6 declarations; Danilov & Koshevoy 2004)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Plott 1973](https://doi.org/10.2307/1914037), *Path Independence, Rationality, and Social Choice*; [Danilov & Koshevoy 2004](https://doi.org/10.1016/j.mathsocsci.2004.09.001), *Mathematics of Plott choice functions*


### Dedekind–MacNeille Completion, Szpilrajn Extension, and Dushnik–Miller Order Dimension

`PaperLib.Order.PartialOrder.DedekindMacNeilleSzpilrajn.MacNeilleSzpilrajn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/DedekindMacNeilleSzpilrajn/MacNeilleSzpilrajn.lean) · 92 public theorems · 17 definitions · 1,222 lines

Flags: 1 formalization caveat

This module develops three classical structural theorems of order theory under standard Lean axioms:

1. **Dedekind–MacNeille completion** (`PaperLib.Order.CantorSuccMacNeille.DedekindMacNeilleCut`, `PaperLib.Order.CantorSuccMacNeille.macNeilleEmbedding`): the complete lattice of normal cuts $A = (A^\uparrow)^\downarrow$ of any preordered or partially ordered set $P$, canonically order-isomorphic to `DedekindCut P` and `{S : Set P // Order.IsNormalCut S}`, together with the principal embedding $x \mapsto \{y \in P \mid y \le x\}$.
2. **Banaschewski–Schmidt universal characterization** (`PaperLib.Order.CantorSuccMacNeille.macNeilleEmbedding_joinMeetDense`, `PaperLib.Order.CantorSuccMacNeille.uniqueOrderIsoOfJoinMeetDense`): `macNeilleEmbedding P` is both join-dense and meet-dense, preserves all existing suprema and infima, factors universally into every complete lattice containing $P$, and is uniquely characterized up to unique order isomorphism among join-dense and meet-dense complete-lattice embeddings of $P$.
3. **Szpilrajn's extension theorem** (`PaperLib.Order.CantorSuccMacNeille.szpilrajn_exists_linearExtension`, `PaperLib.Order.CantorSuccMacNeille.szpilrajn_exists_linearExtension_of_not_le`, `PaperLib.Order.CantorSuccMacNeille.szpilrajn_poset_eq_inter_linearExtensions`): every partial order admits a linear extension, every non-relation $x \not\le y$ in a partially ordered set is reversed by a linear extension, every partial order equals the intersection of all its linear extensions, and the family of all linear extensions forms a canonical realizer.
4. **Dushnik–Miller order dimension** (`PaperLib.Order.CantorSuccMacNeille.dushnikMillerOrderDimension`): the infimum in `ℕ∞` of cardinalities of finite realizers, bridged to `Order.orderDim` and `Order.posetDim`, with exact characterizations of dimension $0$, $\le 1$, $= 1$, and $\le 2$ (via partial and strict conjugate comparability orders), the Dilworth–Hiraguchi antichain width upper bound for finite and infinite posets, exact dimensions of Boolean hypercubes `Fin n → Bool` and `Set (Fin n)`, and concrete non-vacuity witnesses including `Fin 2 × Fin 2` and `Order.StandardExample 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`DedekindMacNeilleCut`, `upper`, `isLowerSet_lower`, `isUpperSet_upper`, `closure`, `subset_lower_closure`, `le_iff_upper_subset`, `closure_mono`, `dedekindMacNeilleCutOrderIsoDedekindCut`, `dedekindMacNeilleCutOrderIsoNormalCut`, `macNeilleEmbedding`, `biSup_lower_macNeilleEmbedding`, `biInf_upper_macNeilleEmbedding`, `macNeilleEmbedding_isSupDense`, `macNeilleEmbedding_isInfDense`, `macNeilleEmbedding_joinMeetDense`, `macNeilleEmbedding_isLUB`, `macNeilleEmbedding_sSup_of_isLUB`, `macNeilleEmbedding_isGLB`, `macNeilleEmbedding_sInf_of_isGLB`, `macNeilleFactorEmbedding`, `macNeilleEmbedding_trans_factorEmbedding`, `macNeilleOrderIsoOfJoinMeetDense`, `orderIso_eq_of_comp_macNeilleEmbedding`, `nonempty_uniqueOrderIsoOfJoinMeetDense`, `uniqueOrderIsoOfJoinMeetDense`, `macNeilleOrderIsoSelf`, `LinearExtension`, `rel`, `linearExtensionEquivSubtype`, `szpilrajn_exists_linearExtension`, `szpilrajn_exists_linearExtension_of_not_le`, `szpilrajn_poset_eq_inter_linearExtensions`, `szpilrajn_le_iff_forall_linearExtension`, `isRealizer_allLinearExtensions`, `dushnikMillerOrderDimension`, `dushnikMillerOrderDimension_eq_orderDim`, `coe_posetDim_eq_dushnikMillerOrderDimension`, `dushnikMillerOrderDimension_le_coe_iff_exists_isRealizer`, `dushnikMillerOrderDimension_eq_zero_iff` …

**Literature-linked results**

- *theorem, close match* — Complete-lattice structure of normal cuts and preservation of all existing suprema and infima by the MacNeille embedding. (4 declarations; MacNeille 1937)
- *theorem, close match* — Banaschewski–Schmidt characterization of the Dedekind–MacNeille completion up to unique order isomorphism via simultaneous join-density and meet-density. (3 declarations; Schmidt 1956)
- *theorem, exact match* — Szpilrajn's theorem that every partial order admits a linear extension, every non-relation is reversed by some linear extension, and every partial order is the intersection of its linear extensions. (3 declarations; Szpilrajn 1930)
- *theorem, close match* — Conjugate-order characterization of posets of dimension at most 2 and exact dimension of Boolean hypercubes and standard examples. (3 declarations; Dushnik & Miller 1941)
- *theorem, close match* — Upper bound on Dushnik–Miller order dimension by the antichain width of the poset. (2 declarations; Dilworth 1950)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [MacNeille 1937](https://doi.org/10.1090/s0002-9947-1937-1501929-x), *Partially Ordered Sets*; [Schmidt 1956](https://doi.org/10.1007/bf01900297), *Zur Kennzeichnung der Dedekind-MacNeilleschen HÜlle einer geordneten HÜlle*; [Szpilrajn 1930](https://doi.org/10.4064/fm-16-1-386-389), *Sur l'extension de l'ordre partiel*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially ordered sets*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*


### Graded Posets, Rank Functions, and Finite-Type $\mathbb{N}$-Graded Orders

`PaperLib.Order.PartialOrder.GradedPoset.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/GradedPoset/Basic.lean) · 61 public theorems · 9 definitions · 1,068 lines

Intrinsic rank theory on catenary partial orders with bottom (`PaperLib.Order.gradedRank`), equivalence with `GradeMinOrder ℕ`, finite-type $\mathbb{N}$-graded posets (`PaperLib.Order.IsFiniteTypeNatGraded`), finite graded poset characterization via maximal-chain length, canonical models (`Finset (Fin n)`, `ModularM (Fin n)`, `Fin n → ℕ`), and sharpness counterexamples (`Order.CrapoPentagon`, `Fin 0 → ℕ`, `Bool`, `PaperLib.Order.InfiniteRayFan`).

**Main definitions**

- `PaperLib.Order.gradedRank`: intrinsic rank function on a catenary partial order with bottom.
- `PaperLib.Order.toGradeMinOrder`: `GradeMinOrder ℕ` structure induced by `PaperLib.Order.gradedRank`.
- `PaperLib.Order.IsFiniteTypeNatGraded`: catenary partial orders with bottom, no maximal elements, and finite rank layers.
- `PaperLib.Order.rankFinset`, `PaperLib.Order.locallyFiniteOrderOfFiniteTypeNatGraded`: rank layers as finsets and the induced `LocallyFiniteOrder` instance.
- `PaperLib.ModularM.toGradeMinOrder`, `PaperLib.Order.piNatGradeMinOrder`, `PaperLib.Order.InfiniteRayFan`: canonical grading models and sharpness witness.

**Main results**

- Rank API (`PaperLib.Order.gradedRank_eq_length_of_covBy`, `PaperLib.Order.gradedRank_bot`, `PaperLib.Order.gradedRank_eq_krullDim_Icc`, `PaperLib.Order.gradedRank_strictMono`, `PaperLib.CovBy.gradedRank_eq_succ`, `PaperLib.Order.covBy_iff_le_and_gradedRank_eq_succ`, `PaperLib.Order.gradedRank_eq_zero_iff`, `PaperLib.Order.gradedRank_eq_one_iff_isAtom`, `PaperLib.Order.exists_covBy_of_gradedRank_eq_succ`, `PaperLib.OrderIso.map_gradedRank`, `PaperLib.Order.gradedRank_Ici`, `PaperLib.Order.gradedRank_Icc`, `PaperLib.Order.gradedRank_Iic`) and `GradeMinOrder ℕ` bridge (`PaperLib.Order.isCatenary_of_gradeOrder`, `PaperLib.Order.isCatenary_of_gradeMinOrder`, `PaperLib.Order.grade_eq_gradedRank`).
- Finite-type $\mathbb{N}$-graded posets (`PaperLib.Order.isFiniteTypeNatGraded_iff_maximalChain`, `PaperLib.Order.infinite_of_isFiniteTypeNatGraded`, `PaperLib.Order.countable_of_isFiniteTypeNatGraded`, `PaperLib.Order.finite_Icc_of_isFiniteTypeNatGraded`, `PaperLib.OrderIso.isFiniteTypeNatGraded`, `PaperLib.OrderIso.map_rankFinset`, `PaperLib.Set.Ici.isFiniteTypeNatGraded`, `PaperLib.Order.exists_covBy_succ_of_isFiniteTypeNatGraded`, `PaperLib.Order.exists_covBy_of_rank_succ`).
- Finite characterization (`PaperLib.Order.isCatenary_iff_maximalChain_length`, `PaperLib.Order.isCatenary_iff_flag_card_eq`), canonical models (`Finset`, `ModularM`, `PaperLib.Order.isFiniteTypeNatGraded_piNat`, `PaperLib.Order.isFiniteTypeNatGraded_finFun`, `PaperLib.Order.gradedRank_finFun`), and sharpness witnesses (`PaperLib.Order.not_isCatenary_crapoPentagon`, `PaperLib.Order.not_isFiniteTypeNatGraded_fin_zero_fun`, `PaperLib.Order.not_isFiniteTypeNatGraded_bool`, `PaperLib.Order.not_isFiniteTypeNatGraded_infiniteRayFan`).

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Stanley's Semilattice Completion and the Björner–Edelman–Ziegler (BEZ) Lattice Lemma

`PaperLib.Order.PartialOrder.GradedPoset.BezLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/GradedPoset/BezLemma.lean) · 21 public theorems · 11 definitions · 699 lines

This module develops finite and locally finite lattice-completion criteria for partially ordered sets:

1. **Stanley's semilattice completion (Prop. 3.3.1)**: any finite join-semilattice with `⊥` (`PaperLib.Order.latticeOfSemilatticeSup`), or more generally any join-semilattice with `⊥` and locally finite principal lower sets (`PaperLib.Order.latticeOfSemilatticeSupLocallyFinite`), is a lattice with `a ⊓ b = sup {c | c ≤ a ∧ c ≤ b}`, together with `PaperLib.Order.boundedOrderOfSemilatticeSup` and the dual meet-semilattice completion `PaperLib.Order.latticeOfSemilatticeInf`.
2. **Finite BEZ Lemma (Björner–Edelman–Ziegler Lemma 2.1)**: in any finite partial order with `⊥`, if every pair of elements covering a common element admits a least upper bound, then every pair of elements admits a least upper bound (`PaperLib.Order.exists_isLUB_of_covBy_finite`), yielding a lattice (`PaperLib.Order.latticeOfCovByFinite`), together with the dual `PaperLib.Order.exists_isGLB_of_covBy_finite` and `PaperLib.Order.latticeOfCovByDualFinite`.
3. **Locally finite / infinite BEZ Lemma**: in any locally finite partial order with `⊥` that is upward directed, the local cover-join hypothesis implies all binary least upper bounds (`PaperLib.Order.exists_isLUB_of_covBy`) and a lattice structure (`PaperLib.Order.latticeOfCovBy`), with specializations for finite-type $\mathbb{N}$-graded posets (`PaperLib.Order.exists_isLUB_of_covBy_of_isFiniteTypeNatGraded`, `PaperLib.Order.latticeOfCovByOfIsFiniteTypeNatGraded`) and `OrderIso` invariance.
4. **Sharpness counterexample**: the 4-element non-lattice `PaperLib.Order.ForkFour` failing the local cover-join hypothesis at `⊥`.

**Main definitions**

- `PaperLib.Order.latticeOfSemilatticeSupLocallyFinite`, `PaperLib.Order.latticeOfSemilatticeSup`, `PaperLib.Order.boundedOrderOfSemilatticeSup`, `PaperLib.Order.latticeOfSemilatticeInf`, `PaperLib.Order.boundedOrderOfSemilatticeInf`.
- `PaperLib.Order.semilatticeSupOfExistsLUB`, `PaperLib.Order.latticeOfCovByFinite`, `PaperLib.Order.latticeOfCovByDualFinite`, `PaperLib.Order.latticeOfCovBy`, `PaperLib.Order.latticeOfCovByOfIsFiniteTypeNatGraded`.
- `PaperLib.Order.ForkFour`: 4-element fork poset failing local cover-joins at `⊥`.

**Main results**

- `PaperLib.Order.sup_latticeOfSemilatticeSupLocallyFinite`, `PaperLib.Order.isGLB_inf_latticeOfSemilatticeSupLocallyFinite`, `PaperLib.Order.exists_isGLB_of_semilatticeSup_locallyFinite`, `PaperLib.Order.sup_latticeOfSemilatticeSup`, `PaperLib.Order.isGLB_inf_latticeOfSemilatticeSup`, `PaperLib.Order.exists_isGLB_of_semilatticeSup_finite`, `PaperLib.Order.inf_latticeOfSemilatticeInf`, `PaperLib.Order.isLUB_sup_latticeOfSemilatticeInf`, `PaperLib.Order.exists_isLUB_of_semilatticeInf_finite`.
- `PaperLib.Order.exists_isLUB_of_covBy_finite`, `PaperLib.Order.isLUB_sup_latticeOfCovByFinite`, `PaperLib.Order.isGLB_inf_latticeOfCovByFinite`, `PaperLib.Order.exists_isGLB_of_covBy_finite`.
- `PaperLib.Order.exists_isLUB_of_covBy`, `PaperLib.Order.isLUB_sup_latticeOfCovBy`, `PaperLib.Order.isGLB_inf_latticeOfCovBy`, `PaperLib.Order.exists_isLUB_of_covBy_of_isFiniteTypeNatGraded`, `PaperLib.OrderIso.exists_isLUB_iff`, `PaperLib.OrderIso.exists_covBy_join_iff`.
- `PaperLib.Order.ForkFour.bot_eq`, `PaperLib.Order.ForkFour.le_iff`.

**Literature-linked results**

- *theorem, exact match* — Stanley's semilattice completion criterion: every finite (or locally finite lower-ray) join-semilattice with bottom is a lattice. (6 declarations; Stanley 2012)
- *theorem, exact match* — Björner–Edelman–Ziegler (BEZ) lattice lemma: local cover-join existence in a finite or locally finite upward-directed poset with bottom implies the poset is a lattice. (5 declarations; Björner, Edelman & Ziegler 1990)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Björner, Edelman & Ziegler 1990](https://doi.org/10.1007/bf02187790), *Hyperplane arrangements with a lattice of regions*


### Rank and Characteristic Generating Functions of Graded Posets

`PaperLib.Order.PartialOrder.GradedPoset.GeneratingFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/GradedPoset/GeneratingFunction.lean) · 32 public theorems · 6 definitions · 866 lines

This module develops rank polynomials and characteristic polynomials for finite graded posets, rank and characteristic formal power series for finite-type $\mathbb{N}$-graded posets, the filter-homogeneity reciprocal identity, and the atom-join cutoff vanishing theorem:

1. **Finite graded poset polynomials (`PaperLib.Order.rankPoly`, `PaperLib.Order.charPoly`)**: definitions over any semiring/ring, coefficient formulas, `OrderIso` invariance, Boolean cube evaluations `(1 + X)^n` and `(1 - X)^n`, height-two modular lattice formulas `ModularM (Fin n)`, and `PaperLib.Order.constantCoeff_charPoly`.
2. **Infinite graded power series (`PaperLib.Order.rankCount`, `PaperLib.Order.rankSeries`, `PaperLib.Order.charSeries`)**: rank-layer counts and Möbius-weighted formal power series on `PaperLib.Order.IsFiniteTypeNatGraded`, `OrderIso` invariance, unit invertibility, and closed evaluations `(1 - X)^{-n}` and `(1 - X)^n` on `Fin n → ℕ` (`[NeZero n]`).
3. **Filter-homogeneity reciprocal identity**: if every principal upper filter `Set.Ici p` is order-isomorphic to `P`, then `charSeries R P * rankSeries R P = 1` (and over a field `K`, `rankSeries K P = (charSeries K P)⁻¹`).
4. **Atom-join cutoff vanishing theorem**: in any finite-type $\mathbb{N}$-graded lattice `P`, with `s = (atomsFinset P).sup id` the join of all atoms, `IncidenceAlgebra.mu R ⊥ p = 0` for all `¬ p ≤ s` (via `IncidenceAlgebra.eulerChar_eq_zero_of_not_complementedLattice` on `Set.Icc ⊥ p`), so `charSeries R P = ((charPoly R (Set.Iic s) : Polynomial R) : PowerSeries R)`.

**Main definitions**

- `PaperLib.Order.rankPoly`, `PaperLib.Order.charPoly`: rank and characteristic polynomials of a finite catenary partial order with bottom.
- `PaperLib.Order.rankCount`, `PaperLib.Order.rankSeries`, `PaperLib.Order.charSeries`: rank-layer counts and rank/characteristic formal power series of a finite-type $\mathbb{N}$-graded poset.
- `PaperLib.Order.atomsFinset`: finite set of all atoms of a finite-type $\mathbb{N}$-graded poset.

**Main results**

- Polynomial API and evaluations (`PaperLib.Order.rankPoly_def`, `PaperLib.Order.coeff_rankPoly`, `PaperLib.Order.charPoly_def`, `PaperLib.Order.coeff_charPoly`, `PaperLib.OrderIso.rankPoly_eq`, `PaperLib.OrderIso.charPoly_eq`, `PaperLib.Order.constantCoeff_charPoly`, `PaperLib.Order.rankPoly_finset`, `PaperLib.Order.charPoly_finset`, `PaperLib.Order.rankPoly_modularM`, `PaperLib.Order.charPoly_modularM`).
- Power series API (`PaperLib.Order.rankCount_def`, `PaperLib.Order.rankCount_zero`, `PaperLib.OrderIso.rankCount_eq`, `PaperLib.Order.coeff_rankSeries`, `PaperLib.Order.constantCoeff_rankSeries`, `PaperLib.Order.isUnit_rankSeries`, `PaperLib.Order.coeff_charSeries`, `PaperLib.Order.constantCoeff_charSeries`, `PaperLib.Order.isUnit_charSeries`, `PaperLib.OrderIso.rankSeries_eq`, `PaperLib.OrderIso.charSeries_eq`).
- Reciprocity and coordinate lattices (`PaperLib.Order.charSeries_mul_rankSeries_of_filterHomogeneous`, `PaperLib.Order.rankSeries_eq_inv_charSeries_of_filterHomogeneous`, `PaperLib.Order.rankSeries_finFun_eq_mk_one_pow`, `PaperLib.Order.rankSeries_finFun`, `PaperLib.Order.rankSeries_finFun_field`, `PaperLib.Order.charSeries_finFun`).
- Atom-join cutoff vanishing (`PaperLib.Order.atomsFinset_def`, `PaperLib.Order.mem_atomsFinset`, `PaperLib.Order.mu_bot_eq_zero_of_not_le_sup_atoms`, `PaperLib.Order.charSeries_eq_charPoly_Iic_sup_atoms`).

**Literature-linked results**

- *theorem, exact match* — Rank polynomials, characteristic polynomials, graded formal power series, and the filter-homogeneity reciprocal identity χ(X)·R(X) = 1. (8 declarations; Stanley 2012)
- *theorem, exact match* — Möbius function vanishing on non-complemented intervals (Rota's Crosscut/Weisner criterion) and atom-join cutoff vanishing of the characteristic series. (3 declarations; Rota 1964)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*


### Ranked Posets, Graded Posets, and Rank Functions

`PaperLib.Order.PartialOrder.GradedPoset.RankedPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/GradedPoset/RankedPoset.lean) · 36 public theorems · 9 definitions · 525 lines

This module formalizes grounded rank functions (`PaperLib.Order.IsGroundedRankFunction`), ranked posets (`PaperLib.Order.IsRankedPoset`), maximal saturated chains (`PaperLib.Order.IsMaximalSaturatedChain`), and graded posets (`PaperLib.Order.IsGradedPoset`), proved using standard Lean axioms.

**Main definitions**

- `PaperLib.Order.IsGroundedRankFunction`: rank functions `rk : P → ℕ` vanishing on minimal elements and incrementing by `1` across covering relations.
- `PaperLib.Order.IsRankedPoset`: partial orders admitting a grounded rank function.
- `PaperLib.Order.IsMaximalSaturatedChain`: finite saturated covering chains from a minimal element to a maximal element.
- `PaperLib.Order.IsGradedPoset`: partial orders in which all maximal saturated chains have the same length.
- `PaperLib.Order.TwoChainPlusPoint`: concrete three-element ranked poset that is not graded.

**Main results**

- `PaperLib.Order.isGroundedRankFunction_iff_bot`, `PaperLib.Order.IsGroundedRankFunction.isSaturatedChain_add_length`: characterization on orders with `⊥` and length-increment formula along saturated chains.
- `PaperLib.Order.isMaximalSaturatedChain_iff_isMaximalChain`, `PaperLib.Order.isGradedPoset_iff_isMaximalChain`, `PaperLib.Order.IsRankedPoset.isGradedPoset_of_bounded`: bridges with `BoundedOrder`.
- `PaperLib.Order.isGroundedRankFunction_grade`, `PaperLib.Order.isRankedPoset_of_gradeMinOrder`: bridges with `GradeMinOrder ℕ`.
- `PaperLib.Order.IsGroundedRankFunction.strictMono_of_locallyFinite`, `PaperLib.Order.IsGroundedRankFunction.strictMono_of_finite`, `PaperLib.Order.isRankedPoset_iff_nonempty_gradeMinOrder_of_finite`: strict monotonicity and `GradeMinOrder ℕ` characterization on finite posets.
- `PaperLib.Order.IsGradedPoset.isRankedPoset_of_locallyFinite_bounded`, `PaperLib.Order.IsGradedPoset.isRankedPoset_of_finite_bounded`, `PaperLib.Order.isGradedPoset_iff_isRankedPoset_of_finite_bounded`: equivalence of graded and ranked finite bounded posets.
- `PaperLib.Order.isRankedPoset_finset`, `PaperLib.Order.isRankedPoset_finset_fin_two`, `PaperLib.Order.isGradedPoset_finset_fin_two`, `PaperLib.Order.exists_isMaximalSaturatedChain_finset_fin_two`, `PaperLib.Order.exists_isRankedPoset_not_isGradedPoset`, `PaperLib.Order.exists_bounded_not_isGradedPoset`: positive, separation, and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Grounded rank functions, ranked vs. graded posets, and their equivalence on finite bounded posets (with separation witnesses on unbounded and non-graded posets). (7 declarations; Stanley 2012)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*


### Order Dimension, Trotter–Moore Cycles, Standard Examples, Ore's Theorem, and Hiraguchi's Bound

`PaperLib.Order.PartialOrder.HiraguchiTrotterDimension.TrotterMooreDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/HiraguchiTrotterDimension/TrotterMooreDimension.lean) · 48 public theorems · 8 definitions · 1,318 lines

Flags: 1 formalization caveat

This module develops foundational theory of Dushnik–Miller order dimension for arbitrary and finite partial orders under standard Lean axioms:

1. **Extended order dimension API (`PaperLib.Order.HiraguchiHausdorffGalaxy.posetOrderDimension`)**: universe-polymorphic wrapper around `Order.orderDim` with finite realizer and chain-product threshold characterizations, order-embedding monotonicity, `OrderIso` invariance, and order-dual invariance.
2. **Alternating pair sequences and strict alternating cycles (`PaperLib.Order.HiraguchiHausdorffGalaxy.IsAlternatingPairSeq`, `PaperLib.Order.HiraguchiHausdorffGalaxy.IsStrictAlternatingCycle`)**: Trotter–Moore alternating sequences and chordless strict alternating cycles, injectivity of first and second coordinates, pullback/pushforward along order embeddings, and reversed order duality.
3. **Reversible pair sets and the Trotter–Moore criterion (`PaperLib.Order.HiraguchiHausdorffGalaxy.IsReversibleSet`, `PaperLib.Order.HiraguchiHausdorffGalaxy.trotterMoore_strictAlternatingCycle_iff_realizable`, `PaperLib.Order.HiraguchiHausdorffGalaxy.posetOrderDimension_le_of_reversible_cover`)**: characterization of sets of incomparable pairs reversible in a single linear extension via the absence of strict alternating cycles (for arbitrary, possibly infinite partial orders), together with the reversible-cover upper bound on order dimension.
4. **Standard examples $S_n$ (`PaperLib.Order.HiraguchiHausdorffGalaxy.standardExamplePoset_orderDim_eq_n`)**: explicit length-$2$ strict alternating cycles between distinct indices $(a_i, b_i)$ and $(a_j, b_j)$ yielding $\dim(S_n) \ge n$ via Trotter–Moore and exact equality $\dim(S_n) = n$ for $n \ge 2$ (and $n \ge 3$).
5. **Ore's dimension-$2$ theorem (`PaperLib.Order.HiraguchiHausdorffGalaxy.ore_orderDim_le_two_tfae`)**: unconditional equivalence between $\dim(P) \le 2$ and transitive orientability of the incomparability graph `(Order.comparabilityGraph P)ᶜ`, and the three-way equivalence with embeddability into $\mathbb{R} \times \mathbb{R}$ for countable partial orders.
6. **Hiraguchi's bounds (`PaperLib.Order.HiraguchiHausdorffGalaxy.hiraguchi_orderDim_le_remove_add_one`, `PaperLib.Order.HiraguchiHausdorffGalaxy.hiraguchi_orderDim_le_halfCard`)**: single-point removal inequalities and Hiraguchi's $\lfloor |P|/2 \rfloor$ upper bound for $|P| \ge 4$, together with concrete positive and negative sharpness witnesses on $S_2$, $S_3$, $\mathrm{Fin}\,3$, $S_1$, and the $3$-element antichain.

**Public declarations** (extracted from source; the module docstring lists none)

`posetOrderDimension`, `posetOrderDimension_le_coe_iff`, `posetOrderDimension_le_coe_iff_exists_isRealizer`, `coe_posetDim_eq_posetOrderDimension`, `OrderEmbedding.posetOrderDimension_le`, `OrderIso.posetOrderDimension_eq`, `posetOrderDimension_orderDual`, `IsAlternatingPairSeq`, `IsAlternatingPairSeq.incomparable`, `IsAlternatingPairSeq.step`, `isAlternatingPairSeq_zero`, `isAlternatingPairSeq_one_iff`, `isAlternatingPairSeq_map_iff`, `IsAlternatingPairSeq.map`, `IsAlternatingPairSeq.comap`, `isAlternatingPairSeq_dual_rev_iff`, `IsAlternatingPairSeq.dual`, `IsStrictAlternatingCycle`, `IsStrictAlternatingCycle.isAlternatingPairSeq`, `IsStrictAlternatingCycle.fst_injective`, `IsStrictAlternatingCycle.snd_injective`, `isStrictAlternatingCycle_map_iff`, `IsStrictAlternatingCycle.map`, `IsStrictAlternatingCycle.comap`, `isStrictAlternatingCycle_dual_iff`, `IsStrictAlternatingCycle.dual`, `IsReversibleSet`, `IsReversibleSet.mono`, `IsReversibleSet.not_le_of_mem`, `isReversibleSet_empty`, `isReversibleSet_singleton_iff`, `trotterMoore_strictAlternatingCycle_iff_realizable`, `posetOrderDimension_le_of_reversible_cover`, `posetOrderDimension_le_coe_iff_exists_reversible_cover`, `standardExample_pair_strictAlternatingCycle`, `coe_le_standardExamplePoset_orderDim`, `standardExamplePoset_orderDim_eq_n`, `standardExamplePoset_orderDim_eq_n_of_three_le`, `posetOrderDimension_le_two_iff_isComparabilityGraph_compl`, `posetOrderDimension_le_two_of_orderEmbedding_prod_linearOrder` …

**Literature-linked results**

- *theorem, close match* — Criterion characterizing reversible sets of incomparable pairs via the absence of strict alternating cycles, and the resulting reversible-cover characterization of order dimension. (3 declarations; Trotter & Moore 1976)
- *theorem, close match* — Exact order dimension n of the standard examples S_n (n ≥ 2) and characterization of dimension ≤ 2 via transitive orientability of the incomparability graph. (3 declarations; Dushnik & Miller 1941)
- *theorem, close match* — Equivalence between order dimension ≤ 2, comparability of the incomparability graph, and order-embeddability into ℝ × ℝ for countable posets. (2 declarations; Ore 1962)
- *theorem, exact match* — Hiraguchi's single-point removal inequality and upper bound dim(P) ≤ ⌊|P|/2⌋ for finite posets of cardinality |P| ≥ 4. (4 declarations; Hiraguchi 1951)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Trotter & Moore 1976](https://doi.org/10.1016/s0012-365x(76)80011-8), *Characterization problems for graphs, partially ordered sets, lattices, and families of sets*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially ordered sets*; [Ore 1962](https://openalex.org/W1566493102), *Theory of graphs*; [Hiraguchi 1951](https://doi.org/10.24517/00011543), *On the Dimension of Partially Ordered Sets*


### Relational Mereology: Basic Relations, Mereological Sums, Suprema, and Local Transitivity

`PaperLib.Order.PartialOrder.Mereology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Mereology/Basic.lean) · 57 public theorems · 19 definitions · 488 lines

This module develops the general relational foundation of **mereology** over an arbitrary carrier type `U` equipped with a primitive strict parthood relation `P : U → U → Prop`. Following Leśniewski's terminology and Pietruszczak's relational presentation, proper parthood `P` is taken as primitive, and the improper parthood relation (`ingrediens`), exteriority (`exterior`), overlapping (`overlaps`), crossing (`crosses`), mereological atoms (`IsAtom`), mereological sums (`IsPartSum`), and mereological suprema (`IsSup`) are defined directly from `P`. Strict partial orders are modeled via Mathlib's `IsStrictOrder U P` and induced partial orders via `partialOrderOfSO P`.

**Main declarations**

- Order-theoretic properties of parthood: `PaperLib.Mereology.IsAntisymmStrict`, `PaperLib.Mereology.isAntisymmStrict_of_asymm`, `PaperLib.Mereology.isAntisymmStrict_of_isStrictOrder`, `PaperLib.Mereology.IsAcyclic`, `PaperLib.Mereology.IsAcyclic.irrefl`, `PaperLib.Mereology.IsAcyclic.asymm`, `PaperLib.Mereology.isAcyclic_of_irrefl_trans`, `PaperLib.Mereology.isAcyclic_of_isStrictOrder`.
- Derived binary relations and distinguished elements: `PaperLib.Mereology.ingrediens`, `PaperLib.Mereology.ingrediens_refl`, `PaperLib.Mereology.ingrediens_antisymm`, `PaperLib.Mereology.ingrediens_trans`, `PaperLib.Mereology.part_iff_ingrediens_and_not_ingrediens`, `PaperLib.Mereology.IsZero`, `PaperLib.Mereology.IsUnity`, `PaperLib.Mereology.NoZero`, `PaperLib.Mereology.eq_of_isUnity`, `PaperLib.Mereology.exterior`, `PaperLib.Mereology.HasExterior`, `PaperLib.Mereology.HasExterior.noZero`, `PaperLib.Mereology.overlaps`, `PaperLib.Mereology.overlaps_refl`, `PaperLib.Mereology.crosses`, `PaperLib.Mereology.IsAtom`.
- Mereological sums, extensionality, and suprema: `PaperLib.Mereology.IsPartSum`, `PaperLib.Mereology.HasUniqueSum`, `PaperLib.Mereology.HasUniqueSingletonSum`, `PaperLib.Mereology.HasPartExtensionality`, `PaperLib.Mereology.HasIngrediensExtensionality`, `PaperLib.Mereology.HasUniqueSum.hasUniqueSingletonSum`, `PaperLib.Mereology.hasIngrediensExtensionality_of_antisymm`, `PaperLib.Mereology.IsSup`, `PaperLib.Mereology.isSup_iff_isLUB`, `PaperLib.Mereology.isSup_singleton`, `PaperLib.Mereology.isSup_unique`.
- Local transitivity and transitively closed sets: `PaperLib.Mereology.IsLocallyTransitive`, `PaperLib.Mereology.isLocallyTransitive_of_isTrans`, `PaperLib.Mereology.IsAcyclic.nodup_of_isChain`, `PaperLib.Mereology.IsTransitivelyClosed`, `PaperLib.Mereology.isTransitivelyClosed_univ_iff`, `PaperLib.Mereology.maximal_isTransitivelyClosed_iff_eq_univ`.

**Literature-linked results**

- *theorem, exact match* — Basic relational calculus of ingrediens, overlap, exteriority, mereological sums, suprema, and transitively closed subsets. (12 declarations; Pietruszczak 2018; Pietruszczak 2020)

**Sources**: [Pietruszczak 2018](https://doi.org/10.12775/3961-4), *Metamereology*; [Pietruszczak 2020](https://doi.org/10.1007/978-3-030-36533-2), *Foundations of the Theory of Parthood*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Mereological Sum Calculus and Tarski's Complete Boolean Algebra Representation

`PaperLib.Order.PartialOrder.Mereology.BooleanCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Mereology/BooleanCompletion.lean) · 92 public theorems · 12 definitions · 1,093 lines

This module develops the persistence and supremum calculus of mereological sums and establishes Tarski's bidirectional representation between nonempty classical mereological partial orders and nontrivial complete Boolean algebras:

1. **Persistence, union absorption, suprema, bounds, and order-isomorphism invariance**: Establishes upward persistence of `PaperLib.Mereology.Overlaps` and downward heredity of `PaperLib.Mereology.DisjointRel` under transitivity, the sum characterization of overlap, union absorption `PaperLib.Mereology.IsSum.union`, the least-upper-bound property of mereological sums (`PaperLib.Mereology.IsSum.le_of_upperBound`, `PaperLib.Mereology.IsSum.isLUB`, `PaperLib.Mereology.theSum_isLUB`, `PaperLib.Mereology.isSum_ofLE_iff_isLUB`), Pietruszczak's sum-uniqueness equivalence for partial orders with unrestricted sums (`PaperLib.Mereology.isMereologicalOrder_iff_hasUniqueSums`), the greatest element `PaperLib.Mereology.topElem`, absence of a least element on nontrivial mereological orders (`PaperLib.Mereology.not_exists_isBot_of_nontrivial`), and invariance across order isomorphisms (`PaperLib.OrderIso.isMereologicalOrder`, `PaperLib.OrderIso.isMereologicalOrder_iff`).
2. **Tarski's representation theorem, Part I (from complete Boolean algebras to mereology)**: Equips the subtype `{x : B // x ≠ ⊥}` of non-bottom elements of any `CompleteBooleanAlgebra B` with `PaperLib.Mereology.IsMereologicalOrder` (`PaperLib.Mereology.instIsMereologicalOrderSubtypeNeBot`), characterizing nonemptiness via `Nontrivial B`, overlap via `x.1 ⊓ y.1 ≠ ⊥`, disjointness via `Disjoint x.1 y.1`, and mereological sums via nonempty suprema `sSup (Subtype.val '' X)`, and specializes these characterizations to `{s : Set α // s.Nonempty}` via `PaperLib.Mereology.nonemptySetOrderIsoSubtypeNeBot`.
3. **Tarski's representation theorem, Part II & bidirectional equivalence (`BooleanCompletion`)**: Defines the dedicated completion carrier `PaperLib.Mereology.BooleanCompletion M` adjoining a fresh bottom element `⊥` to `M`, proves its order isomorphism with `WithBot M` (`PaperLib.Mereology.BooleanCompletion.orderIsoWithBot`), constructs explicit diamond-free `CompleteLattice`, `BooleanAlgebra`, `CompleteBooleanAlgebra`, and `Nontrivial` instances on `PaperLib.Mereology.BooleanCompletion M` for any nonempty classical mereological order `M`, and proves both canonical round-trip order isomorphisms `PaperLib.Mereology.BooleanCompletion.nonbotOrderIso` (`M ≃o {u : BooleanCompletion M // u ≠ ⊥}`) and `PaperLib.Mereology.BooleanCompletion.subtypeNeBotOrderIso` (`BooleanCompletion {x : B // x ≠ ⊥} ≃o B`), together with concrete power-set realization `PaperLib.Mereology.BooleanCompletion.nonemptySetOrderIso`.

**Main declarations**

- `PaperLib.Mereology.Overlaps.mono_left`, `PaperLib.Mereology.Overlaps.mono_right`, `PaperLib.Mereology.DisjointRel.mono_left`, `PaperLib.Mereology.DisjointRel.mono_right`, `PaperLib.Mereology.overlaps_iff_exists_isSum_inter_nonempty`, `PaperLib.Mereology.IsSum.union`: relational persistence and sum-absorption calculus.
- `PaperLib.Mereology.StrongSupplementation.mem_of_isSum_of_forall_mem`, `PaperLib.Mereology.IsSum.le_of_upperBound`, `PaperLib.Mereology.IsSum.isLUB`, `PaperLib.Mereology.theSum_isLUB`, `PaperLib.Mereology.isSum_ofLE_iff_isLUB`: least-upper-bound properties of mereological sums.
- `PaperLib.Mereology.isAntisymm_of_hasUniqueSums`, `PaperLib.Mereology.isMereologicalOrder_iff_hasUniqueSums`: antisymmetry from sum uniqueness and Pietruszczak's sum-uniqueness criterion on partial orders.
- `PaperLib.Mereology.topElem`, `PaperLib.Mereology.le_topElem`, `PaperLib.Mereology.not_exists_isBot_of_nontrivial`, `PaperLib.OrderIso.isMereologicalOrder`, `PaperLib.OrderIso.isMereologicalOrder_iff`: greatest element, bottom-freeness, and order-isomorphism invariance.
- `PaperLib.Mereology.nonempty_subtypeNeBot_iff_nontrivial`, `PaperLib.Mereology.instNonemptySubtypeNeBot`, `PaperLib.Mereology.overlaps_subtypeNeBot_iff`, `PaperLib.Mereology.disjointRel_subtypeNeBot_iff`, `PaperLib.Mereology.isSum_subtypeNeBot_iff`, `PaperLib.Mereology.instIsMereologicalOrderSubtypeNeBot`, `PaperLib.Mereology.nonemptySetOrderIsoSubtypeNeBot`, `PaperLib.Mereology.overlaps_nonemptySet_iff`, `PaperLib.Mereology.disjointRel_nonemptySet_iff`, `PaperLib.Mereology.isSum_nonemptySet_iff`: Tarski's representation on `{x : B // x ≠ ⊥}` and `{s : Set α // s.Nonempty}`.
- `PaperLib.Mereology.BooleanCompletion`, `PaperLib.Mereology.BooleanCompletion.orderIsoWithBot`, `PaperLib.Mereology.BooleanCompletion.instCompleteLattice`, `PaperLib.Mereology.BooleanCompletion.instBooleanAlgebra`, `PaperLib.Mereology.BooleanCompletion.instCompleteBooleanAlgebra`, `PaperLib.Mereology.BooleanCompletion.instNontrivial`, `PaperLib.Mereology.BooleanCompletion.nonbotOrderIso`, `PaperLib.Mereology.BooleanCompletion.subtypeNeBotOrderIso`, `PaperLib.Mereology.BooleanCompletion.mapOrderIso`, `PaperLib.Mereology.BooleanCompletion.nonemptySetOrderIso`: Tarski's complete Boolean completion and bidirectional equivalence.

**Literature-linked results**

- *theorem, exact match* — LUB characterization of mereological sums, Pietruszczak's sum-uniqueness equivalence for classical mereological orders, and complete Boolean algebra axioms for BooleanCompletion M (Tarski's representation theorem). (13 declarations; Tarski 1935; Pietruszczak 2018; Pietruszczak 2020)

**Sources**: [Pietruszczak 2018](https://doi.org/10.12775/3961-4), *Metamereology*; [Pietruszczak 2020](https://doi.org/10.1007/978-3-030-36533-2), *Foundations of the Theory of Parthood*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Tarski 1935](https://doi.org/10.4064/fm-24-1-177-198), *Zur Grundlegung der Boole'schen Algebra. I*


### Classical Relational and Order-Theoretic Mereology

`PaperLib.Order.PartialOrder.Mereology.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Mereology/Defs.lean) · 59 public theorems · 12 definitions · 686 lines

This module develops the relational and order-theoretic foundations of classical mereology (Leśniewski, Tarski, and Pietruszczak) in a universe-polymorphic setting:

1. **Order-theoretic extensions of `SetRel`**: Equips binary relations `R : SetRel α α` with antisymmetry (`PaperLib.SetRel.IsAntisymm`, `PaperLib.SetRel.antisymm`), the canonical order-relation bridge `PaperLib.SetRel.ofLE`, and the partial-order constructor `PaperLib.SetRel.toPartialOrder` with round-trip identities (`PaperLib.SetRel.toPartialOrder_le_iff`, `PaperLib.SetRel.ofLE_toPartialOrder`, `PaperLib.SetRel.toPartialOrder_ofLE`).
2. **Relational mereological primitives and basic calculus**: Defines overlap (`PaperLib.Mereology.Overlaps`), disjointness (`PaperLib.Mereology.DisjointRel`), mereological sums (`PaperLib.Mereology.IsSum`), strong supplementation (`PaperLib.Mereology.StrongSupplementation`), unrestricted sum existence (`PaperLib.Mereology.HasUnrestrictedSums`), and sum uniqueness (`PaperLib.Mereology.HasUniqueSums`). Establishes symmetry, ball-intersection characterizations, singleton and principal-ball sums, Leśniewski's characterization of parthood via sums (`PaperLib.Mereology.mem_iff_exists_isSum`), derivation of reflexivity from transitivity and strong supplementation (`PaperLib.Mereology.StrongSupplementation.isRefl_of_isTrans`), weak supplementation (`PaperLib.Mereology.StrongSupplementation.exists_disjointRel_of_lt`), and derivation of sum uniqueness from antisymmetry, transitivity, and strong supplementation (`PaperLib.Mereology.hasUniqueSums_of_strongSupplementation`).
3. **Pietruszczak's strong supplementation theorem and sharpness**: Proves that any reflexive, transitive relation admitting unrestricted unique mereological sums satisfies strong supplementation (`PaperLib.Mereology.strongSupplementation_of_hasUniqueSums`), and shows sharpness of the sum-uniqueness hypothesis on the two-element chain `Bool` (`PaperLib.Mereology.hasUnrestrictedSums_ofLE_bool`, `PaperLib.Mereology.not_hasUniqueSums_ofLE_bool`, `PaperLib.Mereology.not_strongSupplementation_ofLE_bool`).
4. **Classical mereological classes**: Defines `PaperLib.SetRel.IsMereological` on binary relations and `PaperLib.Mereology.IsMereologicalOrder` on partial orders, proves bidirectional bridges between the relational and order-theoretic presentations, provides the canonical mereological sum operator `PaperLib.Mereology.theSum`, and instantiates `PaperLib.Mereology.IsMereologicalOrder` on nonempty subsets `{s : Set α // s.Nonempty}`.

**Main declarations**

- `PaperLib.SetRel.IsAntisymm`, `PaperLib.SetRel.antisymm`, `PaperLib.SetRel.isAntisymm_id`, `PaperLib.SetRel.ofLE`, `PaperLib.SetRel.mem_ofLE`, `PaperLib.SetRel.toPartialOrder`, `PaperLib.SetRel.toPartialOrder_le_iff`, `PaperLib.SetRel.ofLE_toPartialOrder`, `PaperLib.SetRel.toPartialOrder_ofLE`: order-theoretic extensions of `SetRel`.
- `PaperLib.Mereology.Overlaps`, `PaperLib.Mereology.DisjointRel`, `PaperLib.Mereology.IsSum`, `PaperLib.Mereology.StrongSupplementation`, `PaperLib.Mereology.HasUnrestrictedSums`, `PaperLib.Mereology.HasUniqueSums`: relational mereological primitives and axiom predicates.
- `PaperLib.Mereology.StrongSupplementation.isRefl_of_isTrans`, `PaperLib.Mereology.StrongSupplementation.le_of_forall_overlaps`, `PaperLib.Mereology.StrongSupplementation.exists_disjointRel_of_lt`, `PaperLib.Mereology.hasUniqueSums_of_strongSupplementation`: basic mereological calculus.
- `PaperLib.Mereology.strongSupplementation_of_hasUniqueSums`, `PaperLib.Mereology.hasUnrestrictedSums_ofLE_bool`, `PaperLib.Mereology.not_hasUniqueSums_ofLE_bool`, `PaperLib.Mereology.not_strongSupplementation_ofLE_bool`: Pietruszczak's theorem and sharpness on `Bool`.
- `PaperLib.SetRel.IsMereological`, `PaperLib.Mereology.IsMereologicalOrder`, `PaperLib.Mereology.instIsMereologicalOfLE`, `PaperLib.Mereology.isMereologicalOrder_iff_isMereological_ofLE`, `PaperLib.Mereology.isMereologicalOrder_of_toPartialOrder`, `PaperLib.Mereology.IsMereologicalOrder.of_hasUniqueSums`, `PaperLib.Mereology.theSum`, `PaperLib.Mereology.theSum_isSum`, `PaperLib.Mereology.theSum_eq_iff`, `PaperLib.Mereology.instIsMereologicalOrderNonemptySet`: classical mereological structures and canonical sums.

**Literature-linked results**

- *theorem, exact match* — Equivalence between strong supplementation and uniqueness of mereological sums in the presence of unrestricted sums, with the Bool sharpness witness. (6 declarations; Pietruszczak 2018; Pietruszczak 2020; Tarski 1935)

**Sources**: [Pietruszczak 2018](https://doi.org/10.12775/3961-4), *Metamereology*; [Pietruszczak 2020](https://doi.org/10.1007/978-3-030-36533-2), *Foundations of the Theory of Parthood*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Tarski 1935](https://doi.org/10.4064/fm-24-1-177-198), *Zur Grundlegung der Boole'schen Algebra. I*


### Existentially Involved Mereologies

`PaperLib.Order.PartialOrder.Mereology.Involved` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Mereology/Involved.lean) · 72 public theorems · 25 definitions · 712 lines

This module defines the existentially involved mereological systems over an arbitrary carrier `U` with primitive strict parthood `P : U → U → Prop` (using Mathlib's `IsStrictOrder U P`), building on `PaperLib.Order.PartialOrder.Mereology.Basic` and `PaperLib.Order.PartialOrder.Mereology.Supplementation`, together with canonical noncomputable mereological operations (`condProd`, `condBinSum`, `mereoDiff`, `binSum`, `unity`, `mereoCompl`), the one-element top extension `withTopPart` on `WithTop U`, and core structural bridges required for lattice-theoretic correspondence.

**Main declarations**

- Existentially involved axioms and systems: `PaperLib.Mereology.SupSubSum`, `PaperLib.Mereology.SumEqSup`, `PaperLib.Mereology.NonemptySupSubSum`, `PaperLib.Mereology.SumEqNonemptySup`, `PaperLib.Mereology.IsMereologicalStrictPartialOrder`, `PaperLib.Mereology.IsWeakMereologicalStrictPartialOrder`, `PaperLib.Mereology.HasCondProd`, `PaperLib.Mereology.IsMinimalExtensionalMereology`, `PaperLib.Mereology.HasCondBinSum`, `PaperLib.Mereology.HasCondBinSumOv`, `PaperLib.Mereology.IsMinimalClosureMereology`, `PaperLib.Mereology.SatisfiesSSSP`, `PaperLib.Mereology.HasBinSum`, `PaperLib.Mereology.HasUnity`, `PaperLib.Mereology.IsGrzegorczykMereology`, `PaperLib.Mereology.IsGrzegorczykMereologyWithUnity`, `PaperLib.Mereology.HasArbitraryNonemptySum`, `PaperLib.Mereology.IsClassicalMereology`.
- Mereological operations and `withTopPart`: `PaperLib.Mereology.condProd`, `PaperLib.Mereology.condProd_spec`, `PaperLib.Mereology.condProd_eq`, `PaperLib.Mereology.condBinSum`, `PaperLib.Mereology.condBinSum_spec`, `PaperLib.Mereology.mereoDiff`, `PaperLib.Mereology.mereoDiff_spec`, `PaperLib.Mereology.ingrediens_mereoDiff_iff`, `PaperLib.Mereology.isPartSum_mereoDiff`, `PaperLib.Mereology.mereoDiff_eq`, `PaperLib.Mereology.binSum`, `PaperLib.Mereology.binSum_spec`, `PaperLib.Mereology.binSum_eq`, `PaperLib.Mereology.unity`, `PaperLib.Mereology.unity_spec`, `PaperLib.Mereology.unity_eq`, `PaperLib.Mereology.not_ingrediens_unity_of_ne`, `PaperLib.Mereology.mereoCompl`, `PaperLib.Mereology.mereoCompl_spec`, `PaperLib.Mereology.isPartSum_mereoCompl`, `PaperLib.Mereology.binSum_mereoCompl`, `PaperLib.Mereology.withTopPart`, `PaperLib.Mereology.isStrictOrder_withTopPart`, `PaperLib.Mereology.isUnity_top_withTopPart`.
- Core structural bridges: `PaperLib.Mereology.SatisfiesSSSP.satisfiesSSP`, `PaperLib.Mereology.SatisfiesSSSP.sumEqNonemptySup`, `PaperLib.Mereology.SatisfiesSSSP.hasCondProd`, `PaperLib.Mereology.IsClassicalMereology.hasUnity`, `PaperLib.Mereology.IsClassicalMereology.hasBinSum`, `PaperLib.Mereology.IsClassicalMereology.satisfiesSSP`, `PaperLib.Mereology.IsClassicalMereology.satisfiesSSSP`, `PaperLib.Mereology.IsClassicalMereology.isGrzegorczykMereology`, `PaperLib.Mereology.IsClassicalMereology.isGrzegorczykMereologyWithUnity`, `PaperLib.Mereology.IsClassicalMereology.sumEqNonemptySup`.

**Literature-linked results**

- *theorem, exact match* — Implications between strong super-supplementation, strong supplementation, conditional products, mereological difference/complement, and inclusion of classical mereology in Grzegorczykian mereology with unity. (12 declarations; Pietruszczak 2018; Pietruszczak 2020; Tarski 1935)

**Sources**: [Pietruszczak 2018](https://doi.org/10.12775/3961-4), *Metamereology*; [Pietruszczak 2020](https://doi.org/10.1007/978-3-030-36533-2), *Foundations of the Theory of Parthood*; [Tarski 1935](https://doi.org/10.4064/fm-24-1-177-198), *Zur Grundlegung der Boole'schen Algebra. I*


### Lattice-Theoretic Correspondence and Non-First-Order Axiomatizability of Mereology

`PaperLib.Order.PartialOrder.Mereology.LatticeCorrespondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Mereology/LatticeCorrespondence.lean) · 53 public theorems · 18 definitions · 1,424 lines

This module establishes the order-theoretic correspondence between mereological structures and Boolean/generalized Boolean lattices, derives the finite representation theorem for classical mereology, and proves that classical (Leśniewskian) mereology is not first-order axiomatizable:

1. **Grzegorczykian lattices and generalized Boolean algebras**: Defines `IsGrzegorczykLattice L` on a lattice `L` with bottom `⊥`, proves uniqueness of the relative difference witness, and constructs explicit `GeneralizedBooleanAlgebra L` and (in the bounded case) `BooleanAlgebra L` structures preserving the underlying lattice and bounds.
2. **Zero-removal functor (`ZeroRemoved L`)**: Equips `{x : L // x ≠ ⊥}` with strict parthood `x.1 < y.1` and shows zero-removal sends generalized Boolean algebras (and Grzegorczykian lattices) to Grzegorczykian mereologies, nontrivial Boolean algebras to Grzegorczykian mereologies with unity, and complete Boolean algebras to classical mereologies, specializing to `{s : Finset α // s.Nonempty}` for finite `α`.
3. **Zero-extension functor (`WithBot U`)**: Adjoins `⊥` to a mereological structure `(U, P)` and constructs `GeneralizedBooleanAlgebra (WithBot U)`, `BooleanAlgebra (WithBot U)`, and `CompleteBooleanAlgebra (WithBot U)` extending `withBotLattice` and `@WithBot.instLE`, with explicit formulas for `⊔`, `⊓`, `\`, and `sSup`.
4. **Mutual inverse order isomorphisms and finite classification**: Establishes `ZeroRemoved (WithBot U) ≃o U` and `WithBot (ZeroRemoved L) ≃o L`, shows every nonempty Grzegorczykian (resp. with-unity, classical) mereology is order-isomorphic to zero-removal of a (generalized / complete) Boolean algebra, and deduces the finite `2 ^ n - 1` classification.
5. **Non-first-order axiomatizability of classical mereology**: Proves that `ZeroRemoved (TopologicalSpace.RegularCloseds ℝ)` is an atomless classical mereological structure, shows every atomless classical mereology has cardinality `≥ 2 ^ ℵ₀`, and applies the Downward Löwenheim–Skolem theorem in `FirstOrder.Language.strictOrder` (via `ULift.{u}`) to prove `not_firstOrderAxiomatizable_isClassicalMereology.{u}`.

**Main declarations**

- Grzegorczykian lattices: `PaperLib.Mereology.IsGrzegorczykLattice`, `PaperLib.Mereology.isGrzegorczykLattice_unique_diff`, `PaperLib.Mereology.isGrzegorczykLattice_of_generalizedBooleanAlgebra`, `PaperLib.Mereology.generalizedBooleanAlgebraOfIsGrzegorczykLattice`, `PaperLib.Mereology.isGrzegorczykLattice_iff_exists_generalizedBooleanAlgebra`, `PaperLib.Mereology.booleanAlgebraOfIsGrzegorczykLatticeTop`, `PaperLib.Mereology.isGrzegorczykLattice_iff_exists_booleanAlgebra`.
- Zero-removal functor: `PaperLib.Mereology.ZeroRemoved`, `PaperLib.Mereology.zeroRemovedPart`, `PaperLib.Mereology.isStrictOrder_zeroRemovedPart`, `PaperLib.Mereology.ingrediens_zeroRemovedPart_iff`, `PaperLib.Mereology.overlaps_zeroRemovedPart_iff`, `PaperLib.Mereology.exterior_zeroRemovedPart_iff`, `PaperLib.Mereology.isPartSum_pair_zeroRemovedPart`, `PaperLib.Mereology.mereoDiff_zeroRemovedPart`, `PaperLib.Mereology.isGrzegorczykMereology_zeroRemovedPart`, `PaperLib.Mereology.isGrzegorczykMereology_zeroRemovedPart_of_isGrzegorczykLattice`, `PaperLib.Mereology.isGrzegorczykMereologyWithUnity_zeroRemovedPart`, `PaperLib.Mereology.isPartSum_sSup_zeroRemovedPart`, `PaperLib.Mereology.isClassicalMereology_zeroRemovedPart`, `PaperLib.Mereology.isClassicalMereology_nonemptyFinsetFinite`.
- Zero-extension functor: `PaperLib.Mereology.withBotLattice`, `PaperLib.Mereology.nontrivial_withBot`, `PaperLib.Mereology.isGrzegorczykLatticeWithBot`, `PaperLib.Mereology.generalizedBooleanAlgebraWithBot`, `PaperLib.Mereology.withBot_sup_coe_coe`, `PaperLib.Mereology.withBot_inf_coe_coe_of_overlaps`, `PaperLib.Mereology.withBot_inf_coe_coe_of_exterior`, `PaperLib.Mereology.withBot_sdiff_coe_coe_of_ingrediens`, `PaperLib.Mereology.withBot_sdiff_coe_coe_of_not_ingrediens`, `PaperLib.Mereology.booleanAlgebraWithBot`, `PaperLib.Mereology.completeBooleanAlgebraWithBot`, `PaperLib.Mereology.sSup_withBot_eq_bot`, `PaperLib.Mereology.sSup_withBot_eq_coe`.
- Isomorphisms and finite classification: `PaperLib.Mereology.zeroRemovedWithBotOrderIso`, `PaperLib.Mereology.zeroRemovedPart_iff_part_zeroRemovedWithBotOrderIso`, `PaperLib.Mereology.withBotZeroRemovedOrderIso`, `PaperLib.Mereology.exists_orderIso_zeroRemoved_of_isGrzegorczykMereology`, `PaperLib.Mereology.exists_orderIso_zeroRemoved_of_isGrzegorczykMereologyWithUnity`, `PaperLib.Mereology.exists_orderIso_zeroRemoved_of_isClassicalMereology`, `PaperLib.Mereology.exists_orderIso_nonemptyFinset_of_finite_isClassicalMereology`, `PaperLib.Mereology.card_eq_two_pow_sub_one_of_finite_isClassicalMereology`.
- Non-first-order axiomatizability: `PaperLib.Mereology.atomless_zeroRemovedPart_regularCloseds_real`, `PaperLib.Mereology.isClassicalMereology_zeroRemoved_regularCloseds_real`, `PaperLib.Mereology.cardinal_ge_two_pow_aleph0_of_atomless_isClassicalMereology`, `PaperLib.Mereology.not_firstOrderAxiomatizable_isClassicalMereology`.

**Literature-linked results**

- *theorem, exact match* — Representation of Grzegorczykian and classical mereologies as zero-removed generalized/complete Boolean algebras, finite cardinality 2^n - 1, continuum lower bound for atomless classical mereologies, and failure of first-order axiomatizability. (12 declarations; Tarski 1935; Pietruszczak 2018; Pietruszczak 2020)

**Sources**: [Pietruszczak 2018](https://doi.org/10.12775/3961-4), *Metamereology*; [Pietruszczak 2020](https://doi.org/10.1007/978-3-030-36533-2), *Foundations of the Theory of Parthood*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Tarski 1935](https://doi.org/10.4064/fm-24-1-177-198), *Zur Grundlegung der Boole'schen Algebra. I*


### Relational Mereology: Supplementation Principles and Extensionality

`PaperLib.Order.PartialOrder.Mereology.Supplementation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Mereology/Supplementation.lean) · 21 public theorems · 11 definitions · 277 lines

This module defines the existentially neutral mereological supplementation and extensionality principles over an arbitrary carrier `U` equipped with a primitive strict parthood relation `P : U → U → Prop`, building on `PaperLib.Order.PartialOrder.Mereology.Basic`, and provides the core bridges required downstream for existentially involved and lattice-theoretic mereologies.

**Main declarations**

- Neutral supplementation and extensionality principles: `PaperLib.Mereology.SatisfiesWSP`, `PaperLib.Mereology.SumSupAgree`, `PaperLib.Mereology.SatisfiesSSP`, `PaperLib.Mereology.SatisfiesSSPOv`, `PaperLib.Mereology.SatisfiesSSPExt`, `PaperLib.Mereology.SumSubSup`, `PaperLib.Mereology.LesniewskiSumExt`, `PaperLib.Mereology.LesniewskiSumOv`, `PaperLib.Mereology.SatisfiesPPP`, `PaperLib.Mereology.HasOverlapExtensionality`, `PaperLib.Mereology.HasExteriorExtensionality`.
- Core supplementation bridges: `PaperLib.Mereology.SatisfiesWSP.irrefl`, `PaperLib.Mereology.SatisfiesWSP.hasExterior`, `PaperLib.Mereology.SatisfiesWSP.noZero`, `PaperLib.Mereology.SatisfiesSSP.satisfiesWSP`, `PaperLib.Mereology.SatisfiesSSP.hasUniqueSum`, `PaperLib.Mereology.satisfiesSSP_iff_sumSubSup`, `PaperLib.Mereology.IsPartSum.lesniewskiSumOv`, `PaperLib.Mereology.SatisfiesSSP.isPartSum_iff_lesniewskiSumOv`.

**Literature-linked results**

- *theorem, exact match* — Irreflexivity and zero-freeness from WSP, derivation of WSP and sum uniqueness from SSP, equivalence SSP ↔ SumSubSup, and Leśniewski's overlapping sum characterization under SSP. (8 declarations; Pietruszczak 2018; Pietruszczak 2020)

**Sources**: [Pietruszczak 2018](https://doi.org/10.12775/3961-4), *Metamereology*; [Pietruszczak 2020](https://doi.org/10.1007/978-3-030-36533-2), *Foundations of the Theory of Parthood*


### Closure Properties and Canonical Instances for Northcott Functions

`PaperLib.Order.PartialOrder.Northcott.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Northcott/Closure.lean) · 37 public theorems · 0 definitions · 418 lines

A function `f : α → β` into a type equipped with `≤` satisfies Mathlib's `Northcott` property when every sublevel set `{a : α | f a ≤ b}` is finite. Extending `Mathlib.Order.Northcott` and `TauCeti.Order.Northcott.Prod`, this module establishes structural closure rules, comparison principles, fiber and order-interval finiteness bridges, lattice and additive operations (both in canonically ordered monoids and in ordered additive groups), finite-product sums, canonical arithmetic instances, and non-vacuity witnesses on infinite carriers.

**Main declarations**

- `PaperLib.Northcott.of_finite`: any function on a finite domain is Northcott.
- `PaperLib.Northcott.finite_preimage_of_bddAbove`, `PaperLib.Northcott.finite_setOf_mem_Icc`, `PaperLib.Northcott.finite_setOf_lt`, `PaperLib.Northcott.finite_preimage_Iio`, `PaperLib.Northcott.finite_preimage_Icc`, `PaperLib.Northcott.finite_preimage_Ioc`, `PaperLib.Northcott.finite_preimage_Ico`, `PaperLib.Northcott.finite_preimage_Ioo`: finiteness of preimages of bounded-above sets and all standard order intervals under a Northcott function.
- `PaperLib.Northcott.comp_injective`: precomposing a Northcott function with an injective map preserves the Northcott property.
- `PaperLib.Northcott.instSubtype`: restricting a Northcott function to a subtype preserves the Northcott property.
- `PaperLib.Northcott.comp_equiv_iff`: precomposing with an equivalence `γ ≃ α` preserves and reflects the Northcott property.
- `PaperLib.Northcott.comp_orderIso_iff`: postcomposing with an order isomorphism `β ≃o δ` preserves and reflects the Northcott property.
- `PaperLib.Northcott.instSumElim`, `PaperLib.Northcott.sumElim_iff`: `Sum.elim f g` is Northcott if and only if both `f` and `g` are Northcott.
- `PaperLib.Northcott.finite_fiber`: every fiber `f ⁻¹' {b}` of a Northcott function into a preorder is finite.
- `PaperLib.Northcott.tendstoCofinite`: every Northcott function into a preorder belongs to `Filter.TendstoCofinite`.
- `PaperLib.Northcott.of_le_cofinite`, `PaperLib.Northcott.of_le`: upward comparison (cofinitely or pointwise) in a preorder preserves the Northcott property.
- `PaperLib.Northcott.const_iff`, `PaperLib.Northcott.not_const_of_infinite`: characterization of Northcott constant functions by domain finiteness, and failure on infinite domains.
- `PaperLib.Northcott.instIdOfLocallyFiniteOrderBot`: the identity on a preorder with `LocallyFiniteOrderBot` is Northcott.
- `PaperLib.Northcott.sup_left`, `PaperLib.Northcott.sup_right`: pointwise supremum in a join-semilattice is Northcott whenever either summand is Northcott.
- `PaperLib.Northcott.inf`, `PaperLib.Northcott.not_inf_nat_prod`: pointwise infimum of Northcott functions into a linear order is Northcott, and sharpness witness on `ℕ → ℕ × ℕ` showing `[LinearOrder β]` cannot be weakened to `[Lattice β]`.
- `PaperLib.Northcott.add_left_of_canonicallyOrdered`, `PaperLib.Northcott.add_right_of_canonicallyOrdered`, `PaperLib.Northcott.pi_sum_of_canonicallyOrdered`: pointwise sums and coordinatewise finite-product sums in canonically ordered additive structures.
- `PaperLib.Northcott.add_of_bddBelow_right`, `PaperLib.Northcott.add_of_bddBelow_left`, `PaperLib.Northcott.add_const_iff`, `PaperLib.Northcott.const_add_iff`, `PaperLib.Northcott.add`: additive closure under bounded-below perturbations, constant translations, and sums of Northcott functions.
- `PaperLib.Northcott.pi_sum`: coordinatewise finite sums `v ↦ ∑ i, f i (v i)` on `∀ i, α i` into a linearly ordered additive commutative group are Northcott when each `f i` is Northcott.
- `PaperLib.Northcott.natCast_real`, `PaperLib.Northcott.intNatAbs`, `PaperLib.Northcott.intAbs`: canonical Northcott instances for `(Nat.cast : ℕ → ℝ)`, `Int.natAbs`, and `z ↦ |z|` on `ℤ`.
- `PaperLib.Northcott.exists_northcott_int`, `PaperLib.Northcott.exists_not_northcott_int`: positive and negative witnesses for `Northcott` on `ℤ → ℤ`.

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*; [Northcott 1950](https://doi.org/10.2307/1969504), *Periodic Points on an Algebraic Variety*


### Canonical Nondecreasing Enumeration and Variational Duality for Northcott Functions

`PaperLib.Order.PartialOrder.Northcott.Enumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Northcott/Enumeration.lean) · 20 public theorems · 3 definitions · 306 lines

Every Northcott function `f : ι → α` from an infinite index type `ι` into a linear order `α` admits a bijection `ℕ ≃ ι` listing the values of `f` in nondecreasing order with multiplicity and tending to `Filter.atTop`. Although the bijection `PaperLib.Northcott.monotoneEnum f` itself depends on how ties among equal values are broken, the resulting sequence `PaperLib.Northcott.nthValue f : ℕ → α` is uniquely determined, satisfies counting-function duality against `{i | f i ≤ b}.ncard`, and admits discrete Courant–Fischer min-max and max-min variational characterizations over finite subsets of `ι`.

**Main declarations**

- `PaperLib.Northcott.exists_equiv_monotone_comp`: existence of a bijection `e : ℕ ≃ ι` with `Monotone (f ∘ e)`.
- `PaperLib.Northcott.monotoneEnum`: extracted bijection `ℕ ≃ ι` enumerating `ι` in nondecreasing order of `f`.
- `PaperLib.Northcott.nthValue`: the canonical `n`-th value `f (monotoneEnum f n)` in nondecreasing order.
- `PaperLib.Northcott.tendsto_comp_atTop`, `PaperLib.Northcott.tendsto_nthValue_atTop`: divergence to `Filter.atTop` along any injective sequence and along `nthValue`.
- `PaperLib.Northcott.comp_eq_of_monotone_equiv`, `PaperLib.Northcott.comp_eq_nthValue_of_monotone`, `PaperLib.Northcott.nthValue_eq_of_monotone`: uniqueness of the nondecreasing value sequence across all monotone bijections `ℕ ≃ ι`.
- `PaperLib.Northcott.isLeast_range_nthValue_zero`: `nthValue f 0` is the minimum of `Set.range f`.
- `PaperLib.Northcott.nthValue_le_iff_lt_ncard`, `PaperLib.Northcott.lt_nthValue_iff_ncard_le`: exact duality between `nthValue f n` and the sublevel counting function `{i | f i ≤ b}.ncard`.
- `PaperLib.Northcott.isLeast_nthValue_finset_card_gt`, `PaperLib.Northcott.isGreatest_nthValue_compl_finset_card_le`: discrete Courant–Fischer min-max and max-min characterizations of `nthValue f n`.
- `PaperLib.Northcott.exists_strictMono_seq_mem`: extraction of an injective sequence in any infinite subset along which a Northcott function strictly increases above an arbitrary threshold.
- `PaperLib.Northcott.exists_nthValue_strictMono`: concrete non-vacuity witness on `ℕ`.

**Sources**: [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Ikebe, Inagaki & Miyamoto 1987](https://doi.org/10.1080/00029890.1987.12000645), *The Monotonicity Theorem, Cauchy's Interlace Theorem, and the Courant-Fischer Theorem*


### Finite Sublevel Sets, Counting Functions, and Height Isolation for Northcott Maps

`PaperLib.Order.PartialOrder.Northcott.Sublevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Northcott/Sublevel.lean) · 26 public theorems · 2 definitions · 280 lines

For a function `h : α → β` satisfying Mathlib's `Northcott h` property (`{a | h a ≤ b}` is finite for every `b : β`), this module packages the sublevel sets as finite sets `PaperLib.Northcott.sublevelFinset` and defines the associated sublevel counting function `PaperLib.Northcott.countingFunction`, generalizing `TauCeti.normLE` from natural-valued functions with real cutoffs to arbitrary ordered codomains. It also establishes the discrete height-isolation principle and its auxiliary-quantity gap corollary.

**Main declarations**

- `PaperLib.Northcott.sublevelFinset`: the finite sublevel carrier `{a : α | h a ≤ b}` as a `Finset α`.
- `PaperLib.Northcott.sublevelFinset_eq_normLE_natCast` and `PaperLib.Northcott.normLE_eq_sublevelFinset_natFloor`: compatibility bridges with `TauCeti.normLE`.
- `PaperLib.Northcott.countingFunction`: the cardinality `#(sublevelFinset h b)` of the sublevel set at `b`.
- `PaperLib.Northcott.tendsto_countingFunction_atTop`: on an infinite domain, `countingFunction h` tends to `Filter.atTop` along `Filter.atTop`.
- `PaperLib.Northcott.exists_gt_forall_le_and_sublevelFinset_eq` and `PaperLib.Northcott.exists_gt_forall_le_and_sublevelFinset_eq_of_infinite`: discrete isolation of the least `h`-value strictly above `b`, with constancy of `sublevelFinset` and `countingFunction` on `[b, h a₀)`.
- `PaperLib.Northcott.exists_gt_imp_lt_of_northcott`: auxiliary-quantity isolation gap above any threshold `c₀` in a linear order with no maximum element.

**Sources**: [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*


### Natural-Fiber Regrouping, Infinite-Series Limits, and Stieltjes Jumps for Northcott Summatories

`PaperLib.Order.PartialOrder.Northcott.Summatory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Northcott/Summatory.lean) · 34 public theorems · 2 definitions · 380 lines

For a natural-valued Northcott function `N : ι → ℕ`, `TauCeti.Order.Northcott.Basic` and `TauCeti.Order.Northcott.Stieltjes` introduce the real-cutoff finite carrier `TauCeti.normLE`, the summatory function `TauCeti.summatory`, and the associated right-continuous Stieltjes function `TauCeti.summatoryStieltjes`. This module publicly exposes the exact natural-level fiber carriers `PaperLib.Northcott.natFiberFinset` and fiber sums `PaperLib.Northcott.natFiberSum`, proves the fiberwise regrouping and interval increment formulas for `TauCeti.summatory` at `AddCommMonoid` and `AddCommGroup` generality, connects unconditional `HasSum`/`tsum` convergence of `w` with `Filter.atTop` limits of both `TauCeti.summatory` and ordered partial sums of `PaperLib.Northcott.natFiberSum` as well as unconditional `HasSum`/`tsum` of `PaperLib.Northcott.natFiberSum`, and evaluates `(TauCeti.summatoryStieltjes N hw).measure` on singletons, range-disjoint measurable sets, and `Set.univ`.

**Main declarations**

- `PaperLib.Northcott.natFiberFinset`: the finite fiber `{i : ι | N i = n}` as a `Finset ι`.
- `PaperLib.Northcott.normLE_eq_biUnion_Icc_natFiberFinset` and `PaperLib.Northcott.normLE_natCast_eq_biUnion_Icc_natFiberFinset`: decomposition of `TauCeti.normLE N x` (`0 ≤ x`) and `TauCeti.normLE N (m : ℝ)` into the fibers `PaperLib.Northcott.natFiberFinset N n`.
- `PaperLib.Northcott.natFiberSum`: the fiber sum `∑ i ∈ PaperLib.Northcott.natFiberFinset N n, w i`.
- `PaperLib.Northcott.summatory_eq_sum_Icc_natFiberSum`, `PaperLib.Northcott.summatory_natCast_eq_sum_Icc_natFiberSum`, `PaperLib.Northcott.summatory_zero_cutoff`, `PaperLib.Northcott.summatory_sub_summatory_eq_sum_Ioc_natFiberSum`, `PaperLib.Northcott.summatory_natCast_sub_eq_sum_Ioc_natFiberSum`, `PaperLib.Northcott.summatory_natCast_succ_sub_eq_natFiberSum`, and `PaperLib.Northcott.summatory_natCast_sub_pred_eq_natFiberSum`: regrouping of `TauCeti.summatory` values and real/natural cutoff increments into sums of `PaperLib.Northcott.natFiberSum`.
- `PaperLib.Northcott.tendsto_summatory_atTop_of_hasSum`, `PaperLib.Northcott.tendsto_sum_Icc_natFiberSum_atTop_of_hasSum`, `PaperLib.Northcott.hasSum_natFiberSum_of_hasSum`, `PaperLib.Northcott.tendsto_summatory_atTop_tsum`, `PaperLib.Northcott.summable_natFiberSum`, and `PaperLib.Northcott.tsum_natFiberSum`: limits of `TauCeti.summatory N w` and ordered partial sums of `PaperLib.Northcott.natFiberSum N w` along `Filter.atTop`, together with unconditional summation of `PaperLib.Northcott.natFiberSum N w`.
- `PaperLib.Northcott.measure_summatoryStieltjes_singleton_natCast`, `PaperLib.Northcott.measure_summatoryStieltjes_eq_zero_of_disjoint_range`, `PaperLib.Northcott.measure_summatoryStieltjes_singleton_of_forall_ne`, `PaperLib.Northcott.measure_summatoryStieltjes_univ`, `PaperLib.Northcott.tsum_ofReal_eq_tsum_ofReal_natFiberSum`, `PaperLib.Northcott.measure_summatoryStieltjes_univ_eq_tsum_natFiberSum`, `PaperLib.Northcott.measure_summatoryStieltjes_univ_of_summable`, and `PaperLib.Northcott.isFiniteMeasure_summatoryStieltjes_of_summable`: singleton jumps, vanishing off the range of `N`, and total mass of `(TauCeti.summatoryStieltjes N hw).measure`.

**Sources**: [Apostol 1976](https://doi.org/10.1007/978-1-4757-5579-4), *Introduction to Analytic Number Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry*


### Pomonoids, Residuated Commutative Pomonoids, Duoidal Relations, and $*$-Autonomous Posets

`PaperLib.Order.PartialOrder.Pomonoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Pomonoid/Basic.lean) · 160 public theorems · 42 definitions · 1,458 lines

This module develops the reusable order-algebraic foundations of partially ordered monoids (*pomonoids*), residuated commutative pomonoids, duoidal pairs of pomonoids, and $*$-autonomous partial orders (commutative linear / CL algebras) on an underlying partial order.

**Main definitions**

- `PaperLib.Pomonoid`, `PaperLib.CommPomonoid`, `PaperLib.ResiduatedCommPomonoid`: explicit monoid, commutative monoid, and residuated commutative monoid structures on a partial order `α`, together with bridges (`ofOrderedMonoid`, `ofOrderedAddMonoid`, `ofIsOrderedMonoid`, `ofIsOrderedAddMonoid`, `ofCommResiduatedLattice`, `ofCommQuantale`, `ofHeytingAlgebra`, `ofOrderedCommGroup`, `ofOrderedAddCommGroup`, `ofInf`, `ofSup`) and constructions (`dual`, `reverse`, `prod`, `orderHomComp`).
- `PaperLib.IsDuoidal`: duoidal interchange and unit compatibility between two pomonoids on `α`.
- `PaperLib.StarAutonomousPoset`, `PaperLib.StarAutonomousPoset.IsMix`, `PaperLib.StarAutonomousPoset.parr`, `PaperLib.StarAutonomousPoset.parrBotCommPomonoid`, `PaperLib.StarAutonomousPoset.parrCommPomonoid`, `PaperLib.StarAutonomousPoset.joinOfMeet`, `PaperLib.StarAutonomousPoset.ofBooleanAlgebra`: $*$-autonomous partial orders, mix condition, multiplicative disjunction, De Morgan join, and Boolean-algebra bridge.
- Concrete models: `PaperLib.CommPomonoid.natAdd`, `PaperLib.ResiduatedCommPomonoid.intAdd`, `PaperLib.ResiduatedCommPomonoid.nonposIntRL`, `PaperLib.StarAutonomousPoset.intAdd`, `PaperLib.StarAutonomousPoset.boolAnd`.

**Main results**

- `PaperLib.ResiduatedCommPomonoid.galoisConnection_mul_left`, `PaperLib.ResiduatedCommPomonoid.galoisConnection_mul_right`, `PaperLib.ResiduatedCommPomonoid.himp_himp`, `PaperLib.ResiduatedCommPomonoid.himp_inf`, `PaperLib.ResiduatedCommPomonoid.mul_sup`, `PaperLib.ResiduatedCommPomonoid.sup_himp`.
- `PaperLib.IsDuoidal.of_common_unit`, `PaperLib.IsDuoidal.self_of_comm`, `PaperLib.IsDuoidal.dual`, `PaperLib.IsDuoidal.reverse`, `PaperLib.IsDuoidal.prod`, `PaperLib.IsDuoidal.seq_duoidal_meet`, `PaperLib.IsDuoidal.join_duoidal_seq`.
- `PaperLib.StarAutonomousPoset.linear_distrib`, `PaperLib.StarAutonomousPoset.linear_distrib_right`, `PaperLib.StarAutonomousPoset.mul_le_parr`, `PaperLib.StarAutonomousPoset.seq_duoidal_parr_bot`, `PaperLib.StarAutonomousPoset.seq_duoidal_parr`, `PaperLib.StarAutonomousPoset.join_of_meet`, `PaperLib.StarAutonomousPoset.mul_join_distrib`, `PaperLib.StarAutonomousPoset.meet_parr_distrib`, `PaperLib.StarAutonomousPoset.joinOfMeet_duoidal_seq`.

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Barr 1979](https://doi.org/10.1007/bfb0064579), **-Autonomous Categories*; [Barr 1989](https://doi.org/10.1090/conm/092/1003210), *Linear logic, *-autonomous categories and cofree coalgebras*


### The Poset Chu Construction, $*$-Autonomous Lattices, and Duoidal Lifting

`PaperLib.Order.PartialOrder.Pomonoid.Chu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Pomonoid/Chu.lean) · 72 public theorems · 11 definitions · 820 lines

This module develops the order-theoretic Chu construction $\mathrm{Chu}(A, k)$ on a residuated commutative pomonoid `R` over a partial order `α` with a chosen dualizing element `k : α`, together with its $*$-autonomous, lattice, bounded, complete-lattice, and self-dual duoidal lifting theory.

**Main definitions**

- `PaperLib.ChuPoset`, `PaperLib.ChuPoset.instPartialOrder`, `PaperLib.ChuPoset.eta`: pairs `(pos, neg) : α × α` satisfying `R.mul pos neg ≤ k`, ordered by `a ≤ b ↔ a.pos ≤ b.pos ∧ b.neg ≤ a.neg`, with the order embedding `x ↦ ⟨x, R.himp x k, ...⟩`.
- `PaperLib.ChuPoset.one`, `PaperLib.ChuPoset.perp`, `PaperLib.ChuPoset.tensor`, `PaperLib.ChuPoset.starAutonomousPoset`: canonical $*$-autonomous partial order structure on `PaperLib.ChuPoset R k` when `[SemilatticeInf α]`.
- `PaperLib.ChuPoset.instLattice`, `PaperLib.ChuPoset.instBoundedOrder`, `PaperLib.ChuPoset.instCompleteLattice`: lattice, bounded-order, and complete-lattice structures inherited from `α`.
- `PaperLib.ChuPoset.liftPomonoid`, `PaperLib.ChuPoset.liftPomonoidSelf`: coordinatewise lifting of a duoidal pomonoid `seq` to a self-dual pomonoid on `PaperLib.ChuPoset R k`.
- Concrete models: `PaperLib.ChuPoset.ChuBoolMix`, `PaperLib.ChuPoset.ChuBoolNonMix`, `PaperLib.ChuPoset.ChuNonposInt`.

**Main results**

- `PaperLib.IsDuoidal.himp_seq_le`: duoidal residual interchange inequality `seq.mul (R.himp w x) (R.himp y z) ≤ R.himp (seq.mul w y) (seq.mul x z)`.
- `PaperLib.ChuPoset.isMix_iff`, `PaperLib.ChuPoset.isMix_self`, `PaperLib.ChuPoset.eta_mul`, `PaperLib.ChuPoset.eta_one`: mix characterization (`k = R.one`) and strict monoidality of `eta`.
- `PaperLib.ChuPoset.joinOfMeet_eq_sup`: agreement of the De Morgan join with `⊔`.
- `PaperLib.ChuPoset.liftPomonoid_selfDual`, `PaperLib.ChuPoset.isDuoidal_liftPomonoid`, `PaperLib.ChuPoset.liftPomonoid_duoidal_parr_bot`, `PaperLib.ChuPoset.liftPomonoid_duoidal_parr`, `PaperLib.ChuPoset.isDuoidal_liftPomonoidSelf`, `PaperLib.ChuPoset.liftPomonoidSelf_duoidal_parr`: self-dual duoidal lifting theorems.
- `PaperLib.ChuPoset.chuBoolMix_isMix`, `PaperLib.ChuPoset.chuBoolNonMix_not_isMix`, `PaperLib.ChuPoset.chuNonposInt_infinite`, `PaperLib.ChuPoset.chuInt_unbounded`, `PaperLib.ChuPoset.liftPomonoid_sharp_hk`, `PaperLib.ChuPoset.liftPomonoid_sharp_hjk`: benchmark model properties and sharpness of the lifting hypotheses.

**Sources**: [Barr 1979](https://doi.org/10.1007/bfb0064579), **-Autonomous Categories*; [Barr 1989](https://doi.org/10.1090/conm/092/1003210), *Linear logic, *-autonomous categories and cofree coalgebras*


### $+$-Closed Lower Sets, Inductive Closure, Lattice Structure, and Pomonoid Lifting

`PaperLib.Order.PartialOrder.Pomonoid.ClosedLowerSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Pomonoid/ClosedLowerSet.lean) · 107 public theorems · 25 definitions · 1,417 lines

This module develops $+$-closed lower sets on a partial order `α` equipped with a monotone binary operation `op : α → α → α` (not assumed associative, commutative, or unital), their inductive binary-tree closure operator `PaperLib.ClosedLowerSet.alpha`, complete-lattice structure, and lifting theorems for distributive and duoidal Day pomonoids.

**Main definitions**

- `PaperLib.LowerSet.IsOpClosed`, `PaperLib.ClosedLowerSet`, `PaperLib.ClosedLowerSet.forget`: predicate for `op`-closed lower sets, bundled carrier with `SetLike`, `PartialOrder`, `SemilatticeInf`, `OrderTop`, and `OrderBot` instances, and forgetful order embedding.
- `PaperLib.OpTree`, `PaperLib.OpTree.eval`, `PaperLib.OpTree.mulRight`, `PaperLib.OpTree.mul`: finite nonempty binary `op`-trees, recursive evaluation, and tree multiplication.
- `PaperLib.ClosedLowerSet.alpha`, `PaperLib.ClosedLowerSet.alphaOrderHom`, `PaperLib.ClosedLowerSet.galoisInsertionAlphaForget`, `PaperLib.ClosedLowerSet.opClosure`: inductive closure operator and Galois insertion into `LowerSet α`.
- `PaperLib.ClosedLowerSet.sup`, `PaperLib.ClosedLowerSet.sSup`, `PaperLib.ClosedLowerSet.completeLattice`, `PaperLib.ClosedLowerSet.eta`, `PaperLib.ClosedLowerSet.etaOrderHom`: complete-lattice structure and principal embedding.
- `PaperLib.ClosedLowerSet.dayMul`, `PaperLib.ClosedLowerSet.dayOne`, `PaperLib.ClosedLowerSet.dayHimp`, `PaperLib.ClosedLowerSet.distribDay`, `PaperLib.ClosedLowerSet.distribDayResiduated`: distributive commutative Day lifting.
- `PaperLib.ClosedLowerSet.duoidalDayMul`, `PaperLib.ClosedLowerSet.duoidalDayOne`, `PaperLib.ClosedLowerSet.duoidalDay`: duoidal Day pomonoid lifting.

**Main results**

- `PaperLib.LowerSet.isOpClosed_iic_of_op_self_le`, `PaperLib.ClosedLowerSet.alpha_le_iff`, `PaperLib.ClosedLowerSet.alpha_sup`, `PaperLib.ClosedLowerSet.alpha_sSup`: closure adjunction and join preservation.
- `PaperLib.ClosedLowerSet.eta_op_le_sup`, `PaperLib.ClosedLowerSet.toLowerSet_eta_of_op_self_le`, `PaperLib.ClosedLowerSet.eta_of_op_self_le`: subadditivity and principality criteria for `eta`.
- `PaperLib.ClosedLowerSet.alpha_dayMul_alpha`, `PaperLib.ClosedLowerSet.eta_distribDay_mul`, `PaperLib.ClosedLowerSet.eta_distribDay_one`, `PaperLib.ClosedLowerSet.dayMul_sSup_left`, `PaperLib.ClosedLowerSet.dayMul_sSup_right`: distributive Day lifting and join distributivity.
- `PaperLib.ClosedLowerSet.eta_duoidalDay_mul_le`, `PaperLib.ClosedLowerSet.eta_duoidalDay_one`, `PaperLib.ClosedLowerSet.dayOne_eq_duoidalDayOne`, `PaperLib.ClosedLowerSet.isDuoidal_distribDay_duoidalDay`: duoidal Day lifting and preservation of `PaperLib.IsDuoidal`.
- `PaperLib.ClosedLowerSet.bool_one_op_sharpness`: sharpness of the unit-closure hypothesis.

**Sources**: [Day 1970](https://doi.org/10.1007/bfb0060438), *On closed categories of functors*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*


### Day Convolution Pomonoids, Residuals, and Duoidal Preservation on Lower Sets

`PaperLib.Order.PartialOrder.Pomonoid.Day` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Pomonoid/Day.lean) · 108 public theorems · 12 definitions · 929 lines

This module develops Day convolution for partially ordered monoids (`PaperLib.Pomonoid`), commutative pomonoids (`PaperLib.CommPomonoid`), residuated commutative pomonoids (`PaperLib.ResiduatedCommPomonoid`), and duoidal pairs (`PaperLib.IsDuoidal`) on the complete lattice `LowerSet α` of lower sets of a partial order `α`.

**Main definitions**

- `PaperLib.LowerSet.iicOrderEmbedding`: principal lower-set order embedding `α ↪o LowerSet α`.
- `PaperLib.Pomonoid.dayMul`, `PaperLib.Pomonoid.dayOne`, `PaperLib.Pomonoid.day`: Day convolution product, unit, and pomonoid structure on `LowerSet α`.
- `PaperLib.Pomonoid.dayLdiv`, `PaperLib.Pomonoid.dayRdiv`: general non-commutative left and right Day residuals on `LowerSet α`.
- `PaperLib.CommPomonoid.dayHimp`, `PaperLib.CommPomonoid.day`, `PaperLib.CommPomonoid.dayResiduated`: commutative Day residual, commutative pomonoid, and residuated commutative pomonoid structure on `LowerSet α`.
- `PaperLib.CommPomonoid.natAddDay`, `PaperLib.ResiduatedCommPomonoid.intAddDay`, `PaperLib.ResiduatedCommPomonoid.boolAndDay`: concrete Day convolution models on `LowerSet ℕ`, `LowerSet ℤ`, and `LowerSet Bool`.

**Main results**

- `PaperLib.Pomonoid.dayMul_le_iff`, `PaperLib.Pomonoid.dayMul_iic`, `PaperLib.Pomonoid.dayOne_eq_iic`, `PaperLib.Pomonoid.dayMul_eq_lowerClosure`, `PaperLib.Pomonoid.dayMul_eq_iSup_iic`: strict monoidality of `LowerSet.Iic` and lower-closure/supremum formulas for Day convolution.
- `PaperLib.Pomonoid.dayMul_le_iff_le_dayLdiv`, `PaperLib.Pomonoid.dayMul_le_iff_le_dayRdiv`, `PaperLib.Pomonoid.galoisConnection_dayMul_left`, `PaperLib.Pomonoid.galoisConnection_dayMul_right`, `PaperLib.Pomonoid.dayLdiv_dayLdiv`, `PaperLib.Pomonoid.dayRdiv_dayRdiv`, `PaperLib.Pomonoid.dayRdiv_dayLdiv_comm`: Galois connections and residuation calculus for non-commutative Day residuals.
- `PaperLib.Pomonoid.dayMul_sSup_left`, `PaperLib.Pomonoid.dayMul_sSup_right`, `PaperLib.Pomonoid.dayMul_sup_left`, `PaperLib.Pomonoid.dayMul_sup_right`, `PaperLib.Pomonoid.dayMul_comm_iff`, `PaperLib.Pomonoid.exists_commPomonoid_day_iff`: complete join preservation and commutativity reflection.
- `PaperLib.ResiduatedCommPomonoid.dayHimp_iic_iic`: preservation of residuals under `LowerSet.Iic`.
- `PaperLib.IsDuoidal.day`, `PaperLib.IsDuoidal.day_iff`: preservation and reflection of duoidality under Day convolution.
- `PaperLib.CommPomonoid.natAdd_dayHimp_iic_iic`, `PaperLib.IsDuoidal.bool_or_day_ne_sup`, `PaperLib.IsDuoidal.not_isDuoidal_inf_sup_day_bool`: explicit model computations and separation checks.

**Sources**: [Day 1970](https://doi.org/10.1007/bfb0060438), *On closed categories of functors*; [Booker & Street 2013](https://doi.org/10.70930/tac/gs6pbs2h), *Tannaka duality and convolution for duoidal categories*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Schnyder's Planar Graph Dimension Theorem (`dim(I(G)) ≤ 3`)

`PaperLib.Order.PartialOrder.SchnyderPlanarOrderDim.SchnyderPlanarDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/SchnyderPlanarOrderDim/SchnyderPlanarDimension.lean) · 8 public theorems · 0 definitions · 1,419 lines

Completes Schnyder's theorem on the incidence poset `IncidencePoset G` under standard Lean axioms (`K_5` and `K_{3,3}` lower bounds are established in `PaperLib.Order.Dimension.CriticalPairsIncidence`, and the outer-vertex deletion shelling step for near-triangulations lives in `PaperLib.Order.Dimension.SchnyderWoodShelling`):

1. **Chord splitting and near-triangulations** (`exists_schnyderWood_of_nearTriangulation`, `posetDim_incidencePoset_le_three_of_nearTriangulation`): proves existence of a `SchnyderWood` and `IsNearTriRealizer` on every finite `2`-connected planar near-triangulation by strong induction on vertex cardinality, combining `schnyderWood_nearTri_card_three`, `nearTriRealizer_card_three`, `schnyderWood_nearTri_deleteVertex_step`, `nearTriRealizer_deleteVertex_step`, and facial chord splitting.
2. **Wagner-planar reduction and `2`-sum gluing** (`isWagnerPlanar_addEdge_cutVertex`, `planarMap_twoSum`, `exists_planarMap_supergraph_of_isWagnerPlanar_twoConnected`): reduces any finite `IsWagnerPlanar` graph to a `2`-connected planar supergraph and near-triangulation via `0`-sum/cut-vertex edge additions and `2`-sum gluing of planar maps.
3. **Headline planar dimension theorems** (`posetDim_incidencePoset_le_three_of_isWagnerPlanar`, `posetDim_incidencePoset_le_three_of_isMapPlanar`, `posetDim_incidencePoset_le_three_of_planarMap`, `posetDim_incidencePoset_le_three_of_planarRotation`, `schnyderThreeTreeRealizer_planarGraph_dimLe3`): establishes `posetDim (IncidencePoset G) ≤ 3` for all finite planar graphs across all four planarity representations, together with the near-triangulation `3`-tree realizer theorem and a concrete `K_4` witness.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_schnyderWood_of_nearTriangulation`, `posetDim_incidencePoset_le_three_of_nearTriangulation`, `posetDim_incidencePoset_le_three_of_isWagnerPlanar`, `posetDim_incidencePoset_le_three_of_isMapPlanar`, `posetDim_incidencePoset_le_three_of_planarRotation`, `posetDim_incidencePoset_le_three_of_planarMap`, `schnyderThreeTreeRealizer_planarGraph_dimLe3`, `posetDim_incidencePoset_completeGraph_fin4_le_three`

**Literature-linked results**

- *theorem, close match* — Schnyder's theorem that every finite planar graph admits a 3-tree Schnyder wood on a super-triangulation and its vertex-edge incidence poset has order dimension at most 3. (7 declarations; Schnyder 1989)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Felsner 2004](https://doi.org/10.1007/978-3-322-80303-0), *Geometric Graphs and Arrangements*; [Schnyder 1989](https://doi.org/10.1007/bf00353652), *Planar graphs and poset dimension*


### Series–Parallel Posets, Order-Convex Cuts, and Basic Decomposability

`PaperLib.Order.PartialOrder.SeriesParallel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/SeriesParallel/Basic.lean) · 86 public theorems · 22 definitions · 1,006 lines

Foundational theory of order-convex subsets as upset–downset intersections, ordinal-sum and disjoint-union decomposability, discrete antichain posets (`PaperLib.Order.AntichainPoset`), the four-element $N$-poset (`PaperLib.Order.NPoset`), and inductively generated series–parallel posets (`PaperLib.Order.IsSeriesParallel`).

**Main definitions**

- `PaperLib.Order.IsOrdinalSumDecomposable`, `PaperLib.Order.orderIsoSumLexOfCut`: ordinal-sum decomposability and the associated order isomorphism onto `↥s ⊕ₗ ↥sᶜ`.
- `PaperLib.Order.IsSumDecomposable`, `PaperLib.Order.orderIsoSumOfClopen`: disjoint-union decomposability and the associated order isomorphism onto `↥s ⊕ ↥sᶜ`.
- `PaperLib.Order.AntichainPoset`: wrapper equipping a type with the discrete equality partial order.
- `PaperLib.Order.NPoset`, `PaperLib.Order.IsNFree`: the four-element $N$-poset (fence) and $N$-freeness via forbidden order embeddings.
- `PaperLib.Order.IsSumOrdinalGenerated`, `PaperLib.Order.IsSeriesParallel`: inductive closure of posets under `OrderIso`, disjoint union `⊕`, and ordinal sum `⊕ₗ`.

**Main results**

- Order-convex intersections & cuts: `PaperLib.Set.ordConnected_iff_exists_upper_lower`, `PaperLib.Set.ordConnected_iff_upperClosure_inter_lowerClosure`, `PaperLib.Set.ordConnected_iff_not_both_nonempty`, `PaperLib.Order.upperClosure_minimal_eq`, `PaperLib.Order.lowerClosure_maximal_eq`, `PaperLib.Order.upperClosure_minimal_inter_lowerClosure_maximal`, `PaperLib.Order.unique_upper_lower_of_ordConnected_eq`, `PaperLib.Order.existsUnique_upper_lower_of_ordConnected`.
- Ordinal-sum & disjoint-union decomposability: `PaperLib.Order.isOrdinalSumDecomposable_iff_exists_orderIso`, `PaperLib.Order.isOrdinalSumDecomposable_congr`, `PaperLib.Order.isSumDecomposable_iff_exists_orderIso`, `PaperLib.Order.isSumDecomposable_congr`, `PaperLib.Order.not_isSumDecomposable_of_sumLex`, `PaperLib.Order.not_isOrdinalSumDecomposable_of_sum`.
- Antichains, $N$-poset & series–parallel generation: `PaperLib.Order.IsSeriesParallel.of_orderIso`, `PaperLib.Order.OrderIso.isSeriesParallel_iff`, `PaperLib.Order.isSeriesParallel_antichainPoset`, `PaperLib.Order.isSeriesParallel_fin_succ`, `PaperLib.Order.isNFree_sum_iff`, `PaperLib.Order.isNFree_sumLex_iff`, `PaperLib.Order.IsSeriesParallel.isNFree`, `PaperLib.Order.not_isSumDecomposable_nPoset`, `PaperLib.Order.not_isOrdinalSumDecomposable_nPoset`, `PaperLib.Order.not_isSeriesParallel_nPoset`, `PaperLib.Order.not_isNFree_nPoset`, and nontrivial separation witnesses.

**Literature-linked results**

- *theorem, close match* — Closure of N-freeness under disjoint unions and ordinal sums, and N-freeness of every series-parallel poset. (5 declarations; Möhring 1989)
- *theorem, broader than source* — Closure of series-parallel posets under disjoint union and ordinal sum, and upset-downset decomposition of order-convex sets. (3 declarations; Brandstädt, Le & Spinrad 1999; Stanley 1974)

**Sources**: [Möhring 1989](https://doi.org/10.1007/978-94-009-2639-4_4), *Computationally Tractable Classes of Ordered Sets*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Stanley 1974](https://doi.org/10.1090/s0002-9939-1974-0351928-7), *Enumeration of Posets Generated by Disjoint Unions and Ordinal Sums*


### Gordon's Lemma, Iterated Ordinal-Sum Decompositions, and Comparability Components

`PaperLib.Order.PartialOrder.SeriesParallel.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/SeriesParallel/Decomposition.lean) · 63 public theorems · 21 definitions · 1,017 lines

Canonical decomposition theory for partially ordered sets, building on `PaperLib.Order.PartialOrder.SeriesParallel.Basic`: Gordon's Lemma (`PaperLib.Order.IsUniqueLowerSetCard`, `PaperLib.Order.forall_le_of_unique_lowerSet_card`, `PaperLib.Order.isOrdinalSumDecomposable_iff_exists_unique_lowerSet_card`), unique-cardinality lower-set chains and indecomposable consecutive intervals, existence and uniqueness of iterated ordinal-sum decompositions (`PaperLib.Order.IsOrdinalCut`, `PaperLib.Order.ordinalSumDecompOrderIso`, `PaperLib.Order.ordinalSumDecomp_unique`), and comparability-connected components (`PaperLib.Order.CompConnected`, `PaperLib.Order.CompComponent`, `PaperLib.Order.compComponentOrderIso`, `PaperLib.Order.sumDecomp_unique`).

**Main definitions**

- `PaperLib.Order.IsUniqueLowerSetCard`: unique-cardinality lower sets in a partial order.
- `PaperLib.Order.orderIsoSumLexOfUniqueLowerSetCard`: ordinal-sum decomposition induced by a unique-cardinality lower set.
- `PaperLib.Order.IsOrdinalCut`, `PaperLib.Order.IsOrdinalCut.orderIsoImage`: ordinal cuts and transport along order isomorphisms.
- `PaperLib.Order.uniqueLowerSetCards`, `PaperLib.Order.uniqueLowerSetChain`, `PaperLib.Order.OrdinalSumFactor`, `PaperLib.Order.chainHitFinset`, `PaperLib.Order.ordinalSumFactorIndex`, `PaperLib.Order.ordinalSumDecompOrderIso`: canonical iterated ordinal-sum decomposition of a finite partial order into indecomposable intervals.
- `PaperLib.Order.ComparableRel`, `PaperLib.Order.CompConnected`, `PaperLib.Order.compSetoid`, `PaperLib.Order.CompComponent`, `PaperLib.Order.compComponentMk`, `PaperLib.Order.CompFiber`, `PaperLib.Order.compComponentOrderIso`: comparability-connectedness equivalence relation and canonical disjoint-union decomposition.

**Main results**

- `PaperLib.Order.forall_le_of_unique_lowerSet_card`, `PaperLib.Order.isOrdinalSumDecomposable_iff_exists_unique_lowerSet_natCard`, `PaperLib.Order.isOrdinalSumDecomposable_iff_exists_unique_lowerSet_card`, `PaperLib.Order.le_of_isUniqueLowerSetCard`, `PaperLib.Order.lt_of_isUniqueLowerSetCard`, `PaperLib.Order.isChain_isUniqueLowerSetCard`, `PaperLib.Order.sdiff_nonempty_of_lt`, `PaperLib.Order.not_isOrdinalSumDecomposable_sdiff_of_consecutive`, `PaperLib.Order.not_isOrdinalSumDecomposable_sdiff_of_no_unique_card_between`.
- `PaperLib.Order.natCard_ordinalSumFactor_add`, `PaperLib.Order.exists_ordinalSumDecomp_finite`, `PaperLib.Order.ordinalSumDecomp_length_eq`, `PaperLib.Order.ordinalSumDecomp_unique`.
- `PaperLib.Order.not_isSumDecomposable_iff_forall_compConnected`, `PaperLib.Order.isSumDecomposable_iff_exists_not_compConnected`, `PaperLib.Order.nonempty_compFiber`, `PaperLib.Order.not_isSumDecomposable_compFiber`, `PaperLib.Order.compComponent_unique`, `PaperLib.Order.sumDecomp_unique`.

**Literature-linked results**

- *theorem, close match* — Gordon's unique-cardinality lower-set criterion, existence and uniqueness of iterated ordinal-sum decomposition, and uniqueness of disjoint-union comparability decomposition. (8 declarations; Möhring 1989; Habib & Jégou 1985)

**Sources**: [Möhring 1989](https://doi.org/10.1007/978-94-009-2639-4_4), *Computationally Tractable Classes of Ordered Sets*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Habib & Jégou 1985](https://doi.org/10.1016/0166-218x(85)90030-7), *N-free posets as generalizations of series-parallel posets*


### Series–Parallel Recognition, Grabowski's Lemma, and Chain–Antichain Blocker Duality

`PaperLib.Order.PartialOrder.SeriesParallel.Recognition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/SeriesParallel/Recognition.lean) · 16 public theorems · 1 definitions · 903 lines

This module proves the recognition and blocker-duality characterizations of finite series–parallel and $N$-free partially ordered sets under standard Lean axioms:

1. **Grabowski's ordinal-cut lemma**: every finite nontrivial comparability-connected $N$-free poset is ordinal-sum decomposable (`PaperLib.Order.IsNFree.isOrdinalSumDecomposable_of_not_isSumDecomposable`).
2. **Valdes–Tarjan–Lawler recognition theorem**: a nonempty finite poset is series–parallel if and only if it is $N$-free (`PaperLib.Order.IsNFree.isSeriesParallel`, `PaperLib.Order.isSeriesParallel_iff_isNFree`).
3. **Maximal chains and maximal antichains under `⊕` and `⊕ₗ`**: exact structural descriptions of inclusion-maximal chains and antichains on disjoint sums and ordinal sums (`PaperLib.Order.isMaxChain_sum_iff`, `PaperLib.Order.isMaxAntichain_sum_iff`, `PaperLib.Order.isMaxChain_sumLex_iff`, `PaperLib.Order.isMaxAntichain_sumLex_iff`).
4. **Grillet–Valdes–Tarjan–Lawler chain–antichain blocker duality**: every maximal chain and maximal antichain in a series–parallel poset intersect, every maximal-chain transversal contains a maximal antichain (and dually), and for finite nonempty posets these two properties characterize $N$-freeness (`PaperLib.Order.isNFree_of_blocker_duality`, `PaperLib.Order.isNFree_iff_maxChain_maxAntichain_blocker`).

**Main results**

- Grabowski's lemma & recognition: `PaperLib.Order.IsNFree.isOrdinalSumDecomposable_of_not_isSumDecomposable`, `PaperLib.Order.IsNFree.isSumDecomposable_or_isOrdinalSumDecomposable`, `PaperLib.Order.IsNFree.isSeriesParallel`, `PaperLib.Order.isSeriesParallel_iff_isNFree`.
- Maximal chains & antichains on `⊕` and `⊕ₗ`: `PaperLib.Order.isMaxChain_sum_iff`, `PaperLib.Order.isMaxAntichain_sum_iff`, `PaperLib.Order.isMaxChain_sumLex_iff`, `PaperLib.Order.isMaxAntichain_sumLex_iff`.
- Chain–antichain blocker duality: `PaperLib.Order.IsSeriesParallel.inter_nonempty_of_isMaxChain_of_isMaxAntichain`, `PaperLib.Order.IsSeriesParallel.exists_isMaxAntichain_subset_of_forall_isMaxChain_inter`, `PaperLib.Order.IsSeriesParallel.exists_isMaxChain_subset_of_forall_isMaxAntichain_inter`, `PaperLib.Order.IsNFree.inter_nonempty_of_isMaxChain_of_isMaxAntichain`, `PaperLib.Order.IsNFree.exists_isMaxAntichain_subset_of_forall_isMaxChain_inter`, `PaperLib.Order.IsNFree.exists_isMaxChain_subset_of_forall_isMaxAntichain_inter`, `PaperLib.Order.isNFree_of_blocker_duality`, `PaperLib.Order.isNFree_iff_maxChain_maxAntichain_blocker`.

**Literature-linked results**

- *theorem, close match* — Ordinal-cut decomposition of connected finite N-free posets and the Valdes-Tarjan-Lawler / Grabowski characterization of finite series-parallel posets as N-free posets. (4 declarations; Möhring 1989; Brandstädt, Le & Spinrad 1999)
- *theorem, exact match* — Grillet's 1969 characterization of N-free / series-parallel posets via non-empty intersection of maximal chains and maximal antichains and blocker duality. (5 declarations; Grillet 1969)

**Sources**: [Möhring 1989](https://doi.org/10.1007/978-94-009-2639-4_4), *Computationally Tractable Classes of Ordered Sets*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Duffin 1965](https://doi.org/10.1016/0022-247x(65)90125-3), *Topology of series-parallel networks*; [Habib & Jégou 1985](https://doi.org/10.1016/0166-218x(85)90030-7), *N-free posets as generalizations of series-parallel posets*; [Grillet 1969](https://doi.org/10.4064/fm-65-2-157-167), *Maximal chains and antichains*


### Valdes's Characterization of Series–Parallel Posets

`PaperLib.Order.PartialOrder.SeriesParallel.Valdes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/SeriesParallel/Valdes.lean) · 17 public theorems · 1 definitions · 424 lines

Characterization of finite nonempty series–parallel posets as precisely the $N$-free posets (Valdes's theorem): every nontrivial finite $N$-free poset is either disjoint-union decomposable or ordinal-sum decomposable (`PaperLib.Order.isSum_or_isOrdinalSum_of_isNFree`), whence strong induction on cardinality shows every nonempty finite $N$-free poset is series–parallel (`PaperLib.Order.isSeriesParallel_of_isNFree`), yielding the full equivalence `PaperLib.Order.isNFree_iff_isSeriesParallel`. We also prove that every nontrivial series–parallel poset is disjoint-union or ordinal-sum decomposable directly by structural induction (`PaperLib.Order.IsSeriesParallel.exists_sum_or_sumLex_of_nontrivial`), that every series–parallel poset is finite (`PaperLib.Order.IsSeriesParallel.finite`), and concrete separation and sharpness witnesses on `Fin 2`, `PaperLib.Order.AntichainPoset (Fin 2)`, `Finset (Fin 2)`, `Finset (Fin 3)`, `PaperLib.Order.NPoset`, `ℕ`, and `Empty`.

**Main results**

- `PaperLib.Order.isSum_or_isOrdinalSum_of_isNFree`: Valdes decomposition lemma for nontrivial finite $N$-free posets.
- `PaperLib.Order.isSeriesParallel_of_isNFree`: strong-induction construction showing finite nonempty $N$-free posets are series–parallel.
- `PaperLib.Order.isNFree_iff_isSeriesParallel`: Valdes's characterization `IsNFree P ↔ IsSeriesParallel P` for finite nonempty posets.
- `PaperLib.Order.IsSeriesParallel.exists_sum_or_sumLex_of_nontrivial`: structural-induction decomposability of nontrivial series–parallel posets.
- `PaperLib.Order.IsSeriesParallel.finite`: finiteness of series–parallel posets.
- Positive, negative, and hypothesis-sharpness witnesses: `PaperLib.Order.isNFree_finset_fin_two`, `PaperLib.Order.isSeriesParallel_finset_fin_two`, `PaperLib.Order.isOrdinalSumDecomposable_finset_fin_two`, `PaperLib.Order.not_isNFree_finset_fin_three`, `PaperLib.Order.not_isSeriesParallel_finset_fin_three`, `PaperLib.Order.isNFree_of_linearOrder`, `PaperLib.Order.isNFree_nat_and_not_isSeriesParallel`, `PaperLib.Order.isNFree_empty_and_not_isSeriesParallel`, `PaperLib.Order.valdes_witness_fin_two`, `PaperLib.Order.valdes_witness_antichain_fin_two`, `PaperLib.Order.valdes_witness_nPoset`, `PaperLib.Order.valdes_witness_finset_fin_two`.

**Literature-linked results**

- *theorem, close match* — Full finite equivalence between N-free and series-parallel posets together with infinite and empty separating witnesses. (6 declarations; Möhring 1989; Brandstädt, Le & Spinrad 1999)

**Sources**: [Möhring 1989](https://doi.org/10.1007/978-94-009-2639-4_4), *Computationally Tractable Classes of Ordered Sets*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Duffin 1965](https://doi.org/10.1016/0022-247x(65)90125-3), *Topology of series-parallel networks*


### Strict Weak Orders, Semiorders, and the Scott–Suppes Theorem

`PaperLib.Order.PartialOrder.StrictWeakSemiorderFishb.ScottSuppesSemiorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/StrictWeakSemiorderFishb/ScottSuppesSemiorder.lean) · 98 public theorems · 36 definitions · 1,390 lines

This module develops foundational order-theoretic theory under standard Lean axioms:

1. **Preorder specialization and antisymmetrization factorization**: the specialization equivalence `x ≤ y ∧ y ≤ x`, the quotient partial order on `PreorderQuot α`, the universal factorization property for monotone maps into partial orders, and the induced linear order on the quotient of a total preorder.
2. **Strict weak orders and indifference quotients**: asymmetric negatively transitive relations, their exact equivalence with total preorders and Mathlib's unbundled `IsStrictWeakOrder`, stability under pullback and order duality, and the canonical `LinearOrder` on the indifference quotient together with its universal factorization property.
3. **Semiorders, weak-order traces, and the Luce–Scott–Suppes theorem**: irreflexive `(2 + 2)`-free and `(3 + 1)`-free relations, proof that the canonical weak-order trace of a semiorder is a strict weak order, soundness of unit-threshold real representations, and a complete graph-theoretic / Bellman–Ford proof of the finite Scott–Suppes representation theorem (`scottSuppes_finiteSemiorder_unitIntervalRep`).
4. **Non-vacuity and sharpness witnesses**: concrete finite relations on `Fin 3` and `Fin 4` separating strict weak orders, semiorders, and `(2 + 2)`-free relations (`3 + 1`).

**Public declarations** (extracted from source; the module docstring lists none)

`preorderIndiff`, `preorderIndiff_def`, `preorderIndiff_iff`, `preorderIndiff_refl`, `preorderIndiff_symm`, `preorderIndiff_trans`, `preorderIndiff_equivalence`, `preorderSetoid`, `preorderSetoid_r`, `PreorderQuot`, `preorderQuotMk`, `preorderQuotMk_eq_iff`, `preorderQuotMk_surjective`, `preorderQuotLe`, `preorderQuotLe_mk`, `preorderQuotLt`, `preorderQuotLt_mk`, `preorderQuotPartialOrder`, `preorderQuotMk_le_iff`, `preorderQuotMk_lt_iff`, `preorderQuotMk_monotone`, `preorderQuotLift`, `preorderQuotLift_mk`, `preorderQuotLift_monotone`, `preorderQuot_factor`, `preorderQuot_factor_unique`, `preorderQuot_existsUnique_factor`, `preorderQuotLinearOrder`, `preorderQuotLinearOrder_toPartialOrder`, `preorderQuotLinearOrder_le_iff`, `preorderQuotLinearOrder_lt_iff`, `IsStrictWeakOrder`, `isStrictWeakOrder_def`, `isStrictWeakOrder_iff`, `IsStrictWeakOrder.asymm`, `IsStrictWeakOrder.neg_trans`, `IsStrictWeakOrder.irrefl`, `IsStrictWeakOrder.lt_or_lt_of_lt`, `IsStrictWeakOrder.trans`, `IsStrictWeakOrder.isStrictOrder` …

**Literature-linked results**

- *theorem, close match* — Equivalence of strict weak orders with total preorders, linear order on the indifference quotient, strict weak order property of the canonical trace of a semiorder, and soundness of unit-threshold representations. (5 declarations; Luce 1956)
- *theorem, exact match* — Scott–Suppes representation theorem: a binary relation on a finite set is a semiorder if and only if it admits a unit-threshold real-valued representation. (2 declarations; Scott & Suppes 1958)
- *theorem, close match* — Combinatorial proof of the finite Scott–Suppes semiorder theorem and separation of semiorders from general (2+2)-free interval orders via 3+1. (3 declarations; Rabinovitch 1977)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Luce 1956](https://doi.org/10.2307/1905751), *Semiorders and a Theory of Utility Discrimination*; [Scott & Suppes 1958](https://doi.org/10.2307/2964389), *Foundational aspects of theories of measurement*; [Rabinovitch 1977](https://doi.org/10.1016/0022-2496(77)90030-x), *The Scott-Suppes theorem on semiorders*


### Tolerance Relations on Partially Ordered Sets

`PaperLib.Order.PartialOrder.Tolerance.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/Tolerance/Basic.lean) · 50 public theorems · 10 definitions · 771 lines

This module develops the foundational theory of tolerance relations on partially ordered sets (`PaperLib.Order.Tolerance`), their order-theoretic structure, duality, lattice construction, maximal tolerance blocks (`PaperLib.Order.Tolerance.IsBlock`), order-convexity of blocks, and the structure of 2-uniform tolerance relations (`PaperLib.Order.Tolerance.IsTwoUniform`).

**Main declarations**

- `PaperLib.Order.Tolerance`: bundled tolerance relations on a poset `P`, with `CoeFun`, `PartialOrder`, and `BoundedOrder` instances (`⊥` is equality `Eq`, `⊤` is the total relation).
- `PaperLib.Order.Tolerance.dual`, `PaperLib.Order.Tolerance.dual_apply`, `PaperLib.Order.Tolerance.dual_dual`, `PaperLib.Order.Tolerance.dual_ne_top_iff`: order-dual tolerance relation on `Pᵒᵈ`.
- `PaperLib.Order.Tolerance.ofLattice`, `PaperLib.Order.Tolerance.ofLattice_apply`: construction of a poset tolerance from a compatible reflexive symmetric relation on a lattice.
- `PaperLib.Order.Tolerance.IsBlock`, `PaperLib.Order.Tolerance.exists_isBlock_superset`, `PaperLib.Order.Tolerance.exists_isBlock_mem`, `PaperLib.Order.Tolerance.rel_iff_exists_isBlock`, `PaperLib.Order.Tolerance.IsBlock.ordConnected`: maximal tolerance blocks, Zorn existence, block covering of related pairs, and order-convexity of every block.
- `PaperLib.Order.Tolerance.IsTwoUniform`, `PaperLib.Order.Tolerance.isTwoUniform_iff_exists_pair`, `PaperLib.Order.Tolerance.IsTwoUniform.dual`, `PaperLib.Order.Tolerance.IsTwoUniform.ne_top_of_card_ne_two`, `PaperLib.Order.Tolerance.IsTwoUniform.ne_top_of_three_distinct`, `PaperLib.Order.Tolerance.IsTwoUniform.exists_partner`: 2-uniform tolerance relations whose blocks all have cardinality `2`.
- `PaperLib.Order.Tolerance.IsLowerNeighbor`, `PaperLib.Order.Tolerance.IsUpperNeighbor`, `PaperLib.Order.Tolerance.IsTwoUniform.lowerNeighbor_unique`, `PaperLib.Order.Tolerance.IsTwoUniform.upperNeighbor_unique`, `PaperLib.Order.Tolerance.IsTwoUniform.eq_or_covBy_of_ne_top`, `PaperLib.Order.Tolerance.IsTwoUniform.eq_or_covBy_of_card_ne_two`, `PaperLib.Order.Tolerance.IsTwoUniform.exists_lower_or_upper_neighbor`: neighbor uniqueness and the covering dichotomy (`a = b ∨ a ⋖ b ∨ b ⋖ a`) for non-total 2-uniform tolerances.
- `PaperLib.Order.TwoAntichain`, `PaperLib.Order.top_isTwoUniform_twoAntichain`, `PaperLib.Order.not_eq_or_covBy_twoAntichain`, `PaperLib.Order.fin3AdjTolerance`, `PaperLib.Order.fin3AdjTolerance_isTwoUniform`: sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Block covering theorem, order-convexity of tolerance blocks, covering adjacency characterization of 2-uniform tolerances, and Fin 3 witness. (6 declarations; Bandelt 1981; Chajda 1991)

**Sources**: Chajda 1991, *Algebraic Theory of Tolerance Relations*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Bandelt 1981](https://doi.org/10.1017/s0004972700007255), *Tolerance relations on lattices*


### Two-Dimensional Posets, Permutation Posets, Planar Lattices, and Riguet–Cogis Ferrers Dimension

`PaperLib.Order.PartialOrder.TwoDimPermutationFerrers.PermutationFerrersDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/PartialOrder/TwoDimPermutationFerrers/PermutationFerrersDimension.lean) · 87 public theorems · 18 definitions · 1,485 lines

Flags: 2 formalization caveats

Unifies the four characterizations of order dimension at most two with Riguet–Cogis Ferrers theory:

1. **Conjugate comparability**: `IsConjugateComparable`, `orderDimTwo_iff_conjugateComparability`.
2. **Permutation posets**: `PermutationPoset`, `permutationPoset_twoRealizer_inversion`, `posetDim_le_two_iff_exists_orderIso_permutationPoset`.
3. **Dedekind–MacNeille completion invariance**: `orderDim_dedekindCut_eq`, `posetDim_dedekindCut_eq` (`finite_concept_of_finite_left`, `finite_concept_of_finite_right`).
4. **Planar bounded lattices (Baker–Fishburn–Roberts) & TFAE**: `PlanarHasseDiagram`, `IsPlanarHasseOrder`, `posetDim_le_two_iff_isPlanarOrder`, `posetDim_le_two_tfae`.
5. **Riguet Ferrers relations & Cogis's identity**: `IsFerrersRealizer`, `biorderDim`, `finiteBiorderDim`, `isBiorder_iff_exists_linearThreshold`, `isBiorder_iff_exists_staircase`, `riguetFerrersRelation_biorderDim_eq`, `biorderDim_le_eq_orderDim`.
6. **Witnesses**: `Fin 2 × Fin 2`, `PermutationPoset (Equiv.swap 0 1)`, `StandardExample 3`, `(· ≠ ·)` on `Fin 3`. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsConjugateComparable`, `isConjugateComparable_def`, `isConjugateComparable_iff`, `isConjugateComparable_of_subsingleton`, `isConjugateComparable_of_total`, `IsConjugateComparable.comap_orderEmbedding`, `isConjugateComparable_orderIso_iff`, `isConjugateComparable_orderDual_iff`, `orderDimTwo_iff_conjugateComparability`, `posetDimTwo_iff_conjugateComparability`, `PermutationPoset`, `val_of`, `of_val`, `equivFin`, `equivFin_apply`, `equivFin_symm_apply`, `card`, `natCard`, `le_iff`, `lt_iff`, `incompRel_iff`, `le_iff_perm_le_of_val_le`, `permutationPoset_twoRealizer_inversion`, `posetDim_permutationPoset_le_two`, `isConjugateComparable_permutationPoset`, `posetDim_le_two_iff_exists_orderIso_permutationPoset`, `finite_concept_of_finite_left`, `finite_concept_of_finite_right`, `finite_dedekindCut`, `hasChainProductEmbedding_dedekindCut_iff`, `orderDim_dedekindCut_eq`, `posetDim_dedekindCut_eq`, `PlanarHasseDiagram`, `y_le_y`, `reflect`, `reflect_x`, `reflect_y`, `reflect_edgeX`, `reflect_reflect`, `dual` …

**Literature-linked results**

- *theorem, close match* — Characterization of 2-dimensional partial orders via conjugate comparability and (in the finite case) isomorphism with permutation posets. (4 declarations; Dushnik & Miller 1941)
- *theorem, close match* — Invariance of order dimension under Dedekind–MacNeille completion and the Baker–Fishburn–Roberts theorem that a finite poset has dimension ≤ 2 iff its Dedekind–MacNeille completion is a planar lattice. (4 declarations; Baker, Fishburn & Roberts 1972)
- *theorem, close match* — Staircase/threshold characterizations of Ferrers relations (biorders) and Cogis's theorem identifying the Ferrers dimension of a relation with the order dimension of its Galois/concept lattice (and recovering order dimension on reflexive partial orders). (6 declarations; Cogis 1982)

**Sources**: Trotter 1992, *Combinatorics and Partially Ordered Sets: Dimension Theory*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially ordered sets*; [Baker, Fishburn & Roberts 1972](https://doi.org/10.1002/net.3230020103), *Partial orders of dimension 2*; [Doignon, Ducamp & Falmagne 1984](https://doi.org/10.1016/0022-2496(84)90020-8), *On realizable biorders and the biorder dimension of a relation*; [Cogis 1982](https://doi.org/10.1016/0012-365x(82)90167-4), *On the Ferrers dimension of a digraph*


