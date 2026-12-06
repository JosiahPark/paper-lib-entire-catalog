# Simple

Area `PaperLib.Computability.Simple` of DeepMind's PaperLib: 6 modules, 276 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cohesive` | 93 | Finite-to-One Reducibility, Class Immunity, Cohesive Sets, and Arithmetical Immunity |
| `DenseSimple` | 28 | Principal-Function Oracle Computability and Dense Simple Sets |
| `EffectiveSimple` | 57 | Effectively Immune and Effectively Simple Sets, Lattice Closure, and Martin's Completeness Theorem |
| `Hypersimple` | 42 | Principal Functions, Strong Arrays, Hyperimmune Sets, and Hypersimple Sets |
| `MaximalSet` | 34 | Maximal Sets, Relativized $A$-Maximal Sets, and Martin's Dense Simplicity Theorem |
| `Permitting` | 22 | Dekker Deficiency Sets, True Stages, and Permitting Constructions |

### Finite-to-One Reducibility, Class Immunity, Cohesive Sets, and Arithmetical Immunity

`PaperLib.Computability.Simple.Cohesive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Simple/Cohesive.lean) · 93 public theorems · 16 definitions · 1,238 lines

This module develops finite-to-one reducibility on `Set ℕ`, class immunity and coimmunity, bounded-quantifier and computable-bound forward-image closure across the relativized arithmetical hierarchy, cohesive sets, and immunity existence theorems:

1. **Bounded quantifiers, finite perturbations, and computable-bound images**: `∃ k < B x` and `∀ k < B x` preserve `IsSigma Z n`, `IsPi Z n`, and `IsDelta Z n` for all `Z` and `n`, implying closure under finite modifications and computable maps with computable fiber bounds.
2. **Finite-to-one reducibility, arithmetical classes, class immunity, and cohesiveness**: We develop `Set.FiniteToOneReducible`, `Set.IsFiniteToOneDownwardClosed`, `Set.infiniteDeltaClass`, `Set.infiniteSigmaClass`, `Set.infinitePiClass`, `Set.ClassImmune`, `Set.ClassCoimmune`, and `Set.IsCohesiveIn` (`Set.IsCohesiveIn.classImmune_pi_one`).
3. **Existence theorems**: Every infinite `Σ⁰ₙ(Z)` set (`1 ≤ n`) contains an infinite `Δ⁰ₙ(Z)` subset; relativized Post simple sets (`Computability.postSimpleSetIn`) yield `Π⁰ₙ(Z)` sets immune to `Δ⁰ₙ(Z)` and `Σ⁰ₙ(Z)`; a `Z'`-computable greedy construction yields an infinite `Δ⁰_{n+1}(Z)` set immune to `Π⁰ₙ(Z)`; and any `A ≰_T B` computes an infinite `Δ⁰₁(B)`-immune set.

**Main declarations**

- `TauCeti.ArithmeticalHierarchy.IsSigma.exists_lt`, `IsSigma.forall_lt`, `IsPi.exists_lt`, `IsPi.forall_lt`, `IsDelta.exists_lt`, `IsDelta.forall_lt`, `IsSigma.image_of_computable_bound`, `IsPi.image_of_computable_bound`, `IsDelta.image_of_computable_bound`, `IsSigma.image`.
- `Set.isDelta_mem_of_finite`, `Set.isDelta_mem_Ici`, `Set.FiniteToOneReducible`, `Set.IsFiniteToOneDownwardClosed`, `Set.infiniteDeltaClass`, `Set.infiniteSigmaClass`, `Set.infinitePiClass`, `Set.ClassImmune`, `Set.ClassCoimmune`, `Set.IsCohesiveIn`, `Set.IsCohesiveIn.classImmune_pi_one`, `Set.exists_isDelta_one_subset_of_isSigma_one`, `Set.exists_isDelta_subset_of_isSigma`, `Set.classImmune_infiniteDeltaClass_iff_infiniteSigmaClass`, `Set.exists_isPi_one_and_immune`, `Set.exists_isPi_and_classImmune_delta`, `Set.exists_isPi_and_classImmune_sigma`, `Set.exists_isDelta_two_and_classImmune_pi_one`, `Set.exists_isDelta_succ_and_classImmune_pi`, `Set.exists_turingReducible_and_classImmune_of_not_turingReducible`.
- `Computability.postWitnessIn`, `Computability.postSimpleSetIn`.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 2016](https://doi.org/10.1007/978-3-642-31933-4), *Turing Computability: Theory and Applications*; [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*; [Soare 1969](https://doi.org/10.2140/pjm.1969.31.215), *Cohesive sets and recursively enumerable Dedekind cuts*; [Jockusch 1972](https://doi.org/10.2307/2272972), *Ramsey's theorem and recursion theory*; [Jockusch & Stephan 1993](https://doi.org/10.1002/malq.19930390153), *A cohesive set which is not high*


### Principal-Function Oracle Computability and Dense Simple Sets

`PaperLib.Computability.Simple.DenseSimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Simple/DenseSimple.lean) · 28 public theorems · 2 definitions · 332 lines

This module characterizes the oracle computability of principal functions of infinite sets of natural numbers and develops the theory of dense simple and $A$-dense simple sets, proved under standard Lean axioms:

1. **Oracle computability of principal functions**: For any infinite set `X : Set ℕ`, its strictly increasing principal function `Nat.nth (· ∈ X)` is computable in `{O}` if and only if `X.oracle ≤ᵀ O` (`Set.Infinite.computableIn_nth`, `Set.Infinite.turingReducible_nth`, `Set.Infinite.turingEquivalent_nth`, `Set.Infinite.computableIn_nth_iff_turingReducible`).
2. **Dense simple sets and relativized $A$-dense simple sets**: Defines `Set.IsDenseSimpleIn` and `Set.IsDenseSimple`, establishes empty-oracle and eventual strict-domination characterizations (`Set.isDenseSimpleIn_empty_iff`, `Set.isDenseSimpleIn_iff_eventually_lt`, `Set.isDenseSimple_iff_eventually_lt`), proves invariance under Turing equivalence of the oracle (`Set.isDenseSimpleIn_congr_oracle`, `Set.isDenseSimpleIn_iff_isDenseSimple_of_computablePred`), shows that neither `∅` nor `Set.univ` is $A$-dense simple, proves that every dense simple set is hypersimple (hence simple and noncomputable), and refutes dense simplicity of Post's simple set (`Set.IsDenseSimple.hypersimple`, `Set.not_isDenseSimple_postSimpleSet`).

**Main declarations**

- `Set.Infinite.computableIn_nth`, `Set.Infinite.turingReducible_nth`, `Set.Infinite.turingEquivalent_nth`, `Set.Infinite.computableIn_nth_iff_turingReducible`.
- `Set.IsDenseSimpleIn`, `Set.isDenseSimpleIn_def`, `Set.isDenseSimpleIn_iff`, `Set.IsDenseSimpleIn.rePredIn`, `Set.IsDenseSimpleIn.infinite_compl`, `Set.IsDenseSimpleIn.eventually_le_nth_compl`.
- `Set.IsDenseSimple`, `Set.isDenseSimple_def`, `Set.isDenseSimple_iff`, `Set.IsDenseSimple.rePred`, `Set.IsDenseSimple.infinite_compl`, `Set.IsDenseSimple.eventually_le_nth_compl`.
- `Set.isDenseSimpleIn_empty_iff`, `Set.isDenseSimpleIn_iff_eventually_lt`, `Set.isDenseSimple_iff_eventually_lt`, `Set.IsDenseSimpleIn.congr_oracle`, `Set.isDenseSimpleIn_congr_oracle`, `Set.isDenseSimpleIn_iff_isDenseSimple_of_computablePred`.
- `Set.IsDenseSimple.hypersimple`, `Set.IsDenseSimple.simple`, `Set.IsDenseSimple.not_computablePred`, `Set.not_isDenseSimpleIn_empty`, `Set.not_isDenseSimpleIn_univ`, `Set.not_isDenseSimple_empty`, `Set.not_isDenseSimple_univ`, `Set.not_isDenseSimple_postSimpleSet`.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 2016](https://doi.org/10.1007/978-3-642-31933-4), *Turing Computability: Theory and Applications*; [Martin 1966](https://doi.org/10.1002/malq.19660120125), *Classes of Recursively Enumerable Sets and Degrees of Unsolvability*; [Robinson 1967](https://doi.org/10.2307/2271653), *Simplicity of recursively enumerable sets*; [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*


### Effectively Immune and Effectively Simple Sets, Lattice Closure, and Martin's Completeness Theorem

`PaperLib.Computability.Simple.EffectiveSimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Simple/EffectiveSimple.lean) · 57 public theorems · 4 definitions · 949 lines

This module develops Boolean-algebraic, finite-modification, computable-preimage, and parity-join closure properties of immune and simple sets (`Set.Immune`, `Set.Simple`), introduces effectively immune and effectively simple sets of natural numbers (`Set.EffectivelyImmune`, `Set.EffectivelySimple`), proves that Post's canonical simple set `TauCeti.postSimpleSet` is effectively simple, and establishes Martin's Turing completeness theorem: every effectively simple set has Turing degree equal to the halting degree `(∅ : Set ℕ).jump`. Combining Martin's theorem with Soare's low simple set `TauCeti.lowSimpleSet` separates simple sets from effectively simple sets.

**Main declarations**

- `Set.Finite.computablePred_mem`, `Set.Finite.rePred_union`, `Set.Finite.rePred_sdiff`, `Set.infinite_of_not_computablePred`: computability of finite sets, finite-perturbation closure of c.e. sets, and infinitude of non-computable sets over `Primcodable` types.
- `Set.Immune.union_finite`, `Set.Immune.diff_finite`, `Set.immune_congr_symmDiff_finite`: invariance of immunity under finite set modifications and finite symmetric difference.
- `Set.Immune.preimage_of_finite_fibers`, `Set.Immune.preimage_of_injective`: pullback of immunity along computable maps with finite fibers (in particular, injective computable maps) when the preimage is infinite.
- `Set.Simple.inter`, `Set.Simple.union_of_rePred`, `Set.Simple.union_finite`, `Set.Simple.diff_finite`, `Set.simple_congr_symmDiff_finite`: filter and finite-modification closure of simple sets in the lattice of c.e. sets.
- `Set.compl_join`, `Set.immune_join_iff`, `Set.Simple.join`, `Set.simple_join_iff`, `Set.simple_join_iff_of_infinite_compl`: parity-join characterizations of immunity and simplicity on `Set ℕ`.
- `Set.EffectivelyImmune`, `Set.EffectivelySimple`, `Set.effectivelyImmune_iff_forall_code`: effectively immune and effectively simple sets of natural numbers.
- `Set.EffectivelyImmune.union_finite`, `Set.EffectivelyImmune.diff_finite`, `Set.EffectivelySimple.union_finite`, `Set.EffectivelySimple.diff_finite`: finite-modification closure of effective immunity and effective simplicity.
- `TauCeti.subset_Iic_of_dom_subset_compl_postSimpleSet`, `TauCeti.finite_and_ncard_le_of_dom_subset_compl_postSimpleSet`, `TauCeti.effectivelyImmune_compl_postSimpleSet`, `TauCeti.effectivelySimple_postSimpleSet`, `Set.not_effectivelyImmune_univ`, `Set.not_effectivelySimple_empty`: Post's simple set is effectively simple with linear witness bound `e ↦ 2 * e + 1`, while `Set.univ` is not effectively immune and `∅` is not effectively simple.
- `Nat.Partrec.Code.exists_primrec_eval_eq`: parameterized Kleene recursion theorem producing a primitive recursive family of partial recursive codes.
- `Set.EffectivelySimple.jump_empty_turingReducible`, `Set.EffectivelySimple.turingEquivalent_jump_empty`: Martin's theorem that every effectively simple set is Turing complete among c.e. sets.
- `Set.Low.not_effectivelySimple`, `TauCeti.not_effectivelySimple_lowSimpleSet`, `TauCeti.not_effectivelyImmune_compl_lowSimpleSet`, `Set.exists_simple_and_not_effectivelySimple`, `Set.exists_immune_and_not_effectivelyImmune`: no low set is effectively simple, separating simple sets from effectively simple sets and immune sets from effectively immune sets.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 2016](https://doi.org/10.1007/978-3-642-31933-4), *Turing Computability: Theory and Applications*; [Smullyan 1964](https://doi.org/10.1090/s0002-9939-1964-0180485-7), *Effectively Simple Sets*; [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*; [Martin 1966](https://doi.org/10.1090/s0002-9939-1966-0216950-5), *Completeness, the Recursion Theorem, and Effectively Simple Sets*; [Kleene 1938](https://doi.org/10.2307/2267778), *On notation for ordinal numbers*


### Principal Functions, Strong Arrays, Hyperimmune Sets, and Hypersimple Sets

`PaperLib.Computability.Simple.Hypersimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Simple/Hypersimple.lean) · 42 public theorems · 3 definitions · 700 lines

This module develops the theory of principal functions of infinite sets of natural numbers, disjoint strong arrays of canonical binary finite-set codes, hyperimmune sets, and hypersimple sets, culminating in the Kuznecov–Medvedev–Uspenskii strong-array characterization, finite modification invariance, Dekker's deficiency-set theorem for hypersimple sets, and Post's strict separation between simple and hypersimple sets.

**Main declarations**

- `Set.Infinite.nth_le_iff_lt_ncard_inter_Iic`: prefix-cardinality characterization of the principal function `Nat.nth (· ∈ X)` of an infinite set `X`.
- `StrictMono.computablePred_mem_range`, `StrictMono.nth_mem_range`: the range of a strictly monotone computable function `f : ℕ → ℕ` is computable and has principal function `f`.
- `Set.Infinite.computablePred_iff_computable_nth`: an infinite set of natural numbers is computable if and only if its principal function is computable.
- `Set.Infinite.exists_computablePred_subset_of_rePred`: every infinite c.e. set of natural numbers contains an infinite computable subset.
- `Set.immune_iff_forall_computablePred`: a set of natural numbers is immune if and only if it is infinite and contains no infinite computable subset.
- `TauCeti.IsDisjointStrongArray`: predicate on `u : ℕ → ℕ` asserting that `u` is computable and `n ↦ Finset.equivBitIndices (u n)` is a pairwise disjoint family of nonempty finite sets.
- `Set.Hyperimmune`, `Set.Hypersimple`: hyperimmune and hypersimple sets of natural numbers.
- `Set.hyperimmune_iff_forall_isDisjointStrongArray`, `Set.hypersimple_iff_forall_isDisjointStrongArray`: Kuznecov–Medvedev–Uspenskii disjoint strong-array characterizations of hyperimmunity and hypersimplicity.
- `Set.Hyperimmune.immune`, `Set.Hypersimple.simple`: hyperimmune sets are immune and hypersimple sets are simple.
- `Set.Hyperimmune.diff_finite`, `Set.Hyperimmune.union_finite`, `Set.hyperimmune_congr_symmDiff_finite`, `Set.Hypersimple.union_finite`, `Set.Hypersimple.diff_finite`, `Set.hypersimple_congr_symmDiff_finite`: closure of hyperimmune and hypersimple sets under finite modifications.
- `TauCeti.nth_compl_postSimpleSet_le`, `TauCeti.not_hyperimmune_compl_postSimpleSet`, `TauCeti.not_hypersimple_postSimpleSet`: linear bound on the principal function of the complement of Post's simple set and refutation of its hypersimplicity.
- `TauCeti.hyperimmune_compl_dekkerDeficiency`, `TauCeti.hypersimple_dekkerDeficiency`, `TauCeti.simple_dekkerDeficiency`: Dekker's deficiency set of an injective computable enumeration with noncomputable range has hyperimmune complement and is hypersimple (hence simple).
- `Set.exists_immune_and_not_hyperimmune`, `Set.exists_simple_and_not_hypersimple`: strict separation of hyperimmunity from immunity and hypersimplicity from simplicity.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 2016](https://doi.org/10.1007/978-3-642-31933-4), *Turing Computability: Theory and Applications*; [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*; [Dekker 1954](https://doi.org/10.1090/s0002-9939-1954-0063995-6), *A Theorem on Hypersimple Sets*; [Miller & Martin 1968](https://doi.org/10.1002/malq.19680140704), *The Degrees of Hyperimmune Sets*; [Jockusch 1969](https://doi.org/10.1090/s0002-9947-1969-0245439-x), *Relationships Between Reducibilities*


### Maximal Sets, Relativized $A$-Maximal Sets, and Martin's Dense Simplicity Theorem

`PaperLib.Computability.Simple.MaximalSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Simple/MaximalSet.lean) · 34 public theorems · 4 definitions · 802 lines

This module develops c.e. maximal sets, oracle-relativized $A$-maximal sets, and Martin's Dense Simplicity Theorem (1963), proved under standard Lean axioms:

1. **Maximal sets and $A$-maximal sets**: Defines `Set.IsMaximalIn` and `Set.IsCEMaximal`, establishes empty-oracle and program-code characterizations (`Set.isMaximalIn_empty_iff`, `Set.isMaximalIn_iff_forall_code`, `Set.isCEMaximal_iff_forall_code`), proves invariance under Turing-equivalent oracles and finite symmetric differences (`Set.isMaximalIn_congr_oracle`, `Set.isMaximalIn_congr_symmDiff_finite`, `Set.isCEMaximal_congr_symmDiff_finite`), and shows that complements of $A$-maximal sets contain no infinite $A$-c.e. subsets (`Set.IsMaximalIn.finite_of_rePredIn_subset_compl`, `Set.IsMaximalIn.not_computablePredIn`, `Set.IsMaximalIn.not_turingReducible`, `Set.IsCEMaximal.simple`).
2. **Martin's Dense Simplicity Theorem (1963)**: Proves that every $A$-maximal set is $A$-dense simple (`Set.IsMaximalIn.isDenseSimpleIn`), deduces that every maximal c.e. set is dense simple and hypersimple (`Set.IsCEMaximal.isDenseSimple`, `Set.IsCEMaximal.hypersimple`), and refutes maximality of Post's simple set (`Set.not_isCEMaximal_postSimpleSet`).

**Main declarations**

- `Set.IsMaximalIn`, `Set.IsCEMaximal`, `Set.isMaximalIn_iff_forall_code`, `Set.isCEMaximal_iff_forall_code`, `Set.isMaximalIn_congr_oracle`, `Set.isMaximalIn_congr_symmDiff_finite`, `Set.isCEMaximal_congr_symmDiff_finite`, `Set.IsMaximalIn.finite_of_rePredIn_subset_compl`, `Set.IsCEMaximal.simple`.
- `Set.IsMaximalIn.isDenseSimpleIn`, `Set.IsCEMaximal.isDenseSimple`, `Set.IsCEMaximal.hypersimple`, `Set.not_isCEMaximal_postSimpleSet`.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 2016](https://doi.org/10.1007/978-3-642-31933-4), *Turing Computability: Theory and Applications*; [Friedberg 1958](https://doi.org/10.2307/2964290), *Three theorems on recursive enumeration. I. Decomposition. II. Maximal set. III. Enumeration without duplication*; [Soare 1974](https://doi.org/10.2307/1970842), *Automorphisms of the Lattice of Recursively Enumerable Sets Part I: Maximal Sets*; [Martin 1963](https://doi.org/10.2307/2271305), *A theorem on hyperhypersimple sets*


### Dekker Deficiency Sets, True Stages, and Permitting Constructions

`PaperLib.Computability.Simple.Permitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Simple/Permitting.lean) · 22 public theorems · 1 definitions · 716 lines

Given an injective computable enumeration `f : ℕ → ℕ` of an infinite c.e. set `B = Set.range f`, Dekker's deficiency set

**Main declarations**

- `Set.Infinite.exists_injective_computable_range_eq`: every infinite c.e. subset of `ℕ` is the range of an injective computable function `ℕ → ℕ`.
- `Set.infinite_and_rePred_iff_exists_injective_computable_range_eq`: `B.Infinite ∧ REPred (· ∈ B)` holds iff `B = Set.range f` for some injective computable `f : ℕ → ℕ`.
- `TauCeti.dekkerDeficiency`: Dekker's deficiency set `{n : ℕ | ∃ m > n, f m < f n}`.
- `TauCeti.infinite_compl_dekkerDeficiency`: `(dekkerDeficiency f)ᶜ` is infinite for every `f : ℕ → ℕ`.
- `TauCeti.rePred_mem_dekkerDeficiency`: `dekkerDeficiency f` is c.e. whenever `f` is computable.
- `TauCeti.lt_apply_of_notMem_dekkerDeficiency`, `TauCeti.strictMonoOn_compl_dekkerDeficiency`, `TauCeti.strictMono_comp_nth_compl_dekkerDeficiency`, `TauCeti.le_apply_nth_compl_dekkerDeficiency`: one-sided true-stage dominance, strict monotonicity, and linear growth of an injective function along its true stages.
- `TauCeti.exists_lt_nth_compl_dekkerDeficiency`: no computable function dominates `Nat.nth (· ∈ (dekkerDeficiency f)ᶜ)` when `Set.range f` is noncomputable.
- `TauCeti.exists_code_eval_eq_dekkerDeficiency_and_evalUse_le`, `TauCeti.turingReducible_dekkerDeficiency_range`, `TauCeti.turingReducible_range_dekkerDeficiency`, `TauCeti.turingEquivalent_dekkerDeficiency_range`: bounded-use permitting reduction with oracle use at most `f n` and Turing equivalence between `(dekkerDeficiency f).oracle` and `(Set.range f).oracle`.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 2016](https://doi.org/10.1007/978-3-642-31933-4), *Turing Computability: Theory and Applications*; [Dekker 1954](https://doi.org/10.1090/s0002-9939-1954-0063995-6), *A Theorem on Hypersimple Sets*; [Yates 1965](https://doi.org/10.1215/s0012-7094-65-03247-3), *Three theorems on the degrees of recursively enumerable sets*


