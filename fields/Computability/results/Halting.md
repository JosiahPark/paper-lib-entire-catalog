# Halting

Area `PaperLib.Computability.Halting` of DeepMind's PaperLib: 11 modules, 730 public theorems, 206 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Completeness` | 89 | Program Padding, Halting Sets, and Strong Completeness |
| `CreativeProductive` | 75 | Productive Sets, Creative Sets, and Post's Theorem for Strong Degrees |
| `EffectiveInseparability` | 58 | Effective Inseparability, Creative Supersets, and Strong Completeness |
| `Matiyasevich` | 62 | The Matiyasevich–Robinson–Davis–Putnam Theorem and Hilbert's Tenth Problem |
| `MinskyMachine` | 112 | Minsky Two-Register Machines and Multi-Counter Compilation |
| `MinskyReachability` | 74 | Composable Counter Programs and Compilation of Primitive Recursive Functions |
| `MinskyUndecidability` | 14 | Undecidability and One-One Completeness of Minsky Machine Problems |
| `MyhillIsomorphism` | 62 | Myhill's Isomorphism Theorem |
| `RiceShapiro` | 79 | The Rice–Shapiro Theorem and Second-Level Arithmetical Index Sets |
| `ShoenfieldSplitting` | 51 | Shoenfield's Splitting Theorem for Computably Enumerable Sets |
| `Sigma3Completeness` | 54 | Arithmetical Pointclass Completeness and $\Sigma^0_3$ Completeness of `Rec` and `Rsep` |

### Program Padding, Halting Sets, and Strong Completeness

`PaperLib.Computability.Halting.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/Completeness.lean) · 89 public theorems · 16 definitions · 840 lines

This module develops program padding and syntactic parameterized self-reference on `Nat.Partrec.Code`, coded c.e. domain sets `Code.domSet` over arbitrary primitive-codable types, closure and complementation laws for strong (`≤₀` and `≤₁`) reducibilities and computably enumerable predicates, and universe-polymorphic many-one and one-one completeness (`REPred.IsManyOneComplete`, `REPred.IsOneOneComplete`) across the canonical halting sets and the empty Turing jump `(∅ : Set ℕ).jump`.

**Main declarations**

- `Nat.Partrec.Code.pad`, `Nat.Partrec.Code.primrec₂_pad`, `Nat.Partrec.Code.computable₂_pad`, `Nat.Partrec.Code.pad_inj`, `Nat.Partrec.Code.pad_injective`, `Nat.Partrec.Code.eval_pad`, `Nat.Partrec.Code.encode_lt_encode_pad`, `Nat.Partrec.Code.infinite_eval_eq`, `Nat.Partrec.infinite_code_eval_eq`, `Nat.Partrec.infinite_nat_eval_eq`, `Nat.Partrec.Code.exists_primrec_injective_eval_eq`, `Nat.Partrec.Code.exists_injective_eval_eq`: primitive recursive syntactic padding of codes preserving unbounded evaluation, infinitude of code and numerical index sets for every partial recursive function, and upgrading any primitive recursive or computable code family on a primitive-codable carrier to an injective family with identical semantics.
- `Nat.Partrec.Code.curry_injective`, `Nat.Partrec.Code.fixedPointCode`, `Nat.Partrec.Code.primrec_fixedPointCode`, `Nat.Partrec.Code.eval_fixedPointCode`, `Nat.Partrec.Code.fixedPointParam`, `Nat.Partrec.Code.primrec₂_fixedPointParam`, `Nat.Partrec.Code.computable₂_fixedPointParam`, `Nat.Partrec.Code.fixedPointParam_inj`, `Nat.Partrec.Code.uncurry_fixedPointParam_injective`, `Nat.Partrec.Code.fixedPointParam_injective`, `Nat.Partrec.Code.eval_fixedPointParam`: primitive recursive self-reference and jointly injective parameterized self-reference compilers on `Nat.Partrec.Code`.
- `Nat.Partrec.Code.domSet`, `Nat.Partrec.Code.rePred_mem_domSet`, `Nat.Partrec.Code.rePred_iff_exists_domSet`: coded c.e. domains on any `[Primcodable α]` and their exact equivalence with `REPred`.
- `Nat.Partrec.Code.haltingSet`, `Nat.Partrec.diagonalHaltingSet`, `Nat.Partrec.Code.pairedHaltingSet`, `Nat.Partrec.Code.nonemptyDomSet`: canonical halting and nonempty-domain c.e. sets.
- `REPred.and`, `REPred.or`, `REPred.of_manyOneReducible`, `REPred.of_oneOneReducible`, `ManyOneEquiv.rePred_iff`, `OneOneEquiv.rePred_iff`, `ManyOneEquiv.computablePred_iff`, `OneOneEquiv.computablePred_iff`, `ManyOneReducible.compl`, `manyOneReducible_compl_iff`, `OneOneReducible.compl`, `oneOneReducible_compl_iff`, `ManyOneEquiv.compl`, `manyOneEquiv_compl_iff`, `OneOneEquiv.compl`, `oneOneEquiv_compl_iff`: lattice closure of `REPred` and pullback/complementation properties of many-one and one-one reducibility and equivalence.
- `REPred.IsManyOneComplete`, `REPred.IsOneOneComplete`, `REPred.IsManyOneComplete.manyOneReducible`, `REPred.IsOneOneComplete.oneOneReducible`, `REPred.IsOneOneComplete.isManyOneComplete`, `REPred.IsManyOneComplete.not_computablePred`, `REPred.IsManyOneComplete.not_rePred_not`, `REPred.IsManyOneComplete.manyOneEquiv`, `REPred.IsOneOneComplete.oneOneEquiv`, `ManyOneEquiv.isManyOneComplete_iff`, `OneOneEquiv.isOneOneComplete_iff`: universe-polymorphic strong completeness and its undecidability and uniqueness up to equivalence.
- `Nat.Partrec.Code.isOneOneComplete_haltingSet`, `Nat.Partrec.isOneOneComplete_diagonalHaltingSet`, `Nat.Partrec.Code.isOneOneComplete_pairedHaltingSet`, `Nat.Partrec.Code.isOneOneComplete_nonemptyDomSet`, `Set.isOneOneComplete_jump_empty`: one-one completeness of all five canonical halting sets, together with pairwise `OneOneEquiv` equivalences and non-vacuity witnesses.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*; [Myhill 1955](https://doi.org/10.1002/malq.19550010205), *Creative sets*


### Productive Sets, Creative Sets, and Post's Theorem for Strong Degrees

`PaperLib.Computability.Halting.CreativeProductive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/CreativeProductive.lean) · 75 public theorems · 11 definitions · 855 lines

This module formalizes Post's structural theory of productive and creative sets on primitive-codable and denumerable carriers, Myhill's five-way characterization of creative sets and computable isomorphism of creative sets, and Post's separation of simple sets from many-one and one-one completeness in `ManyOneDegree`.

**Main declarations**

- `Nat.Partrec.Code.aug`, `Nat.Partrec.Code.domSet_aug_eq_union`, `Nat.Partrec.Code.exists_primrec_domSet_preimage`.
- `Set.IsProductiveFun`, `Set.IsProductive`, `Set.IsCreative`, `Set.IsProductive.of_manyOneReducible`, `Set.IsProductive.exists_infinite_rePred_subset`, `Set.IsProductive.not_immune`, `Set.IsProductive.exists_injective_isProductiveFun`.
- `Nat.Partrec.Code.isCreative_haltingSet`, `Nat.Partrec.isCreative_diagonalHaltingSet`, `Set.tfae_isCreative`, `Set.IsCreative.exists_computable_equiv`.
- `Set.Simple.not_isCreative`, `Set.Simple.not_isManyOneComplete`, `Set.Simple.not_isOneOneComplete`, `TauCeti.manyOneDegree_singleton_zero_lt_postSimpleSet_lt_diagonalHaltingSet`.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Post 1944](https://doi.org/10.1090/s0002-9904-1944-08111-1), *Recursively enumerable sets of positive integers and their decision problems*; [Myhill 1955](https://doi.org/10.1002/malq.19550010205), *Creative sets*


### Effective Inseparability, Creative Supersets, and Strong Completeness

`PaperLib.Computability.Halting.EffectiveInseparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/EffectiveInseparability.lean) · 58 public theorems · 5 definitions · 880 lines

This module develops Smullyan's theory of effective inseparability for pairs of disjoint sets on primitive-codable and denumerable carriers under standard Lean axioms, connecting partial and total effective inseparability witnesses to computable inseparability, productive complements, creative sets, and many-one and one-one completeness:

1. **Partial and total effective inseparability**: `Set.IsEffectiveInseparabilityPartFun`, `Set.IsEffectiveInseparabilityFun`, `Set.EffectivelyInseparable`, symmetry, implication to `Set.ComputablyInseparable`, upward monotonicity on disjoint supersets, and pushforward along computable maps (`Set.EffectivelyInseparable.of_computable_image`, `Set.EffectivelyInseparable.of_computable_mapsTo`, `Set.effectivelyInseparable_iff_of_computable_equiv`).
2. **Smullyan's totality upgrade and creative/complete supersets**: parameterized self-reference upgrades any partial effective inseparability witness between computably enumerable sets to a total computable witness (`Set.EffectivelyInseparable.exists_isEffectiveInseparabilityFun`), yielding productivity of complements, creativity, and—on denumerable carriers—one-one and many-one completeness of disjoint c.e. supersets (`Set.EffectivelyInseparable.isCreative_superset_left`, `Set.EffectivelyInseparable.isOneOneComplete_superset_left`, `Set.EffectivelyInseparable.isManyOneComplete_superset_left`), while excluding all simple sets (`Set.Simple.not_effectivelyInseparable_left`).
3. **Diagonal fibers and sharpness witnesses**: total effective inseparability of distinct diagonal fibers `TauCeti.diagonalFiber b` and `TauCeti.diagonalFiber b'` for `b ≠ b'` (`Set.exists_isEffectiveInseparabilityFun_diagonalFiber`, `Set.effectivelyInseparable_diagonalFiber`), existence of c.e. effectively inseparable pairs on every denumerable carrier (`Set.exists_set_effectivelyInseparable`), and negative sharpness witnesses (`Set.not_effectivelyInseparable_diagonalFiber_self`, `Set.not_effectivelyInseparable_empty_left`, `Set.exists_disjoint_rePred_not_effectivelyInseparable`).

**Main declarations**

- `Set.IsEffectiveInseparabilityPartFun`, `Set.IsEffectiveInseparabilityFun`, `Set.EffectivelyInseparable`: partial and total effective inseparability witnesses and effective inseparability on primitive-codable carriers.
- `Set.EffectivelyInseparable.symm`, `Set.EffectivelyInseparable.computablyInseparable`, `Set.EffectivelyInseparable.mono`, `Set.EffectivelyInseparable.of_computable_image`, `Set.EffectivelyInseparable.of_computable_mapsTo`, `Set.effectivelyInseparable_iff_of_computable_equiv`: structural and transfer properties.
- `Set.EffectivelyInseparable.exists_isEffectiveInseparabilityFun`, `Set.effectivelyInseparable_iff_exists_isEffectiveInseparabilityFun`: equivalence of partial and total effective inseparability for computably enumerable pairs.
- `Set.EffectivelyInseparable.isProductive_compl_left`, `Set.EffectivelyInseparable.isCreative_left`, `Set.EffectivelyInseparable.isCreative_superset_left`, `Set.EffectivelyInseparable.isOneOneComplete_left`, `Set.EffectivelyInseparable.isManyOneComplete_left`, `Set.EffectivelyInseparable.isOneOneComplete_superset_left`, `Set.EffectivelyInseparable.isManyOneComplete_superset_left`, `Set.Simple.not_effectivelyInseparable_left`: creativity and strong completeness of disjoint c.e. supersets, and disjointness from Post's simple sets.
- `Set.exists_isEffectiveInseparabilityFun_diagonalFiber`, `Set.effectivelyInseparable_diagonalFiber`, `Set.exists_effectivelyInseparable_rePred`, `Set.exists_set_effectivelyInseparable`, `Set.not_effectivelyInseparable_empty_left`, `Set.exists_disjoint_rePred_not_effectivelyInseparable`: canonical diagonal witnesses and non-vacuity benchmarks.

**Sources**: [Smullyan 1961](https://doi.org/10.1515/9781400882007), *Theory of Formal Systems. (AM-47)*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Smullyan 1958](https://doi.org/10.1002/malq.19580040705), *Undecidability and recursive inseparability*


### The Matiyasevich–Robinson–Davis–Putnam Theorem and Hilbert's Tenth Problem

`PaperLib.Computability.Halting.Matiyasevich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/Matiyasevich.lean) · 62 public theorems · 14 definitions · 1,316 lines

This module proves the **Matiyasevich–Robinson–Davis–Putnam (MRDP) Theorem** directly via structural induction on `Nat.Primrec`, Gödel's `Nat.beta` sequence coding, and Davis's bounded universal quantifier elimination (`PaperLib.NumberTheory.Diophantine.BoundedQuantifier`), together with Putnam's polynomial-range characterization and the strong one-one completeness and undecidability of **Hilbert's Tenth Problem** for explicit primitive-codable Diophantine equations.

**Main declarations**

- `Dioph.pair_dioph`, `Dioph.unpair_left_dioph`, `Dioph.unpair_right_dioph`, `Dioph.beta_dioph`, `Dioph.bitSubset_dioph`: universe-polymorphic Diophantine definability of Cantor pairing, unpairing projections, Gödel's $\beta$-function, and binary bitwise subset (via Lucas's theorem).
- `Dioph.bounded_forall_dioph`, `Dioph.bounded_forall_le_dioph`: universe-polymorphic bounded universal quantifier elimination for strict (`<`) and non-strict (`≤`) Diophantine bounds.
- `Dioph.diophFn_of_natPrimrec`, `Dioph.diophFn_comp_natPrimrec`, `Dioph.diophPFun_of_natPartrec`, `Dioph.dioph_of_rePred`, `Dioph.rePred_of_dioph`, `Dioph.rePred_iff_dioph`, `Dioph.natPartrec_iff_diophPFun`, `Dioph.computable_iff_diophFn`: direct MRDP characterizations of primitive recursive functions, partial recursive functions, total computable functions, and computably enumerable predicates over `ℕ`.
- `Dioph.rePred_iff_exists_poly_nonneg_range`: Putnam's polynomial nonnegative-range characterization of computably enumerable subsets of `ℕ`.
- `Dioph.Monomial`, `Dioph.DiophEq`, `Dioph.Monomial.instPrimcodable`, `Dioph.DiophEq.instPrimcodable`, `Dioph.DiophEq.IsSolution`, `Dioph.DiophEq.HasSolution`, `Dioph.exists_diophEq_of_dioph`: explicit primitive-codable multivariate Diophantine equations over `ℕ` presented as pairs of finite sums of monomials, together with compilation from `Dioph`.
- `Dioph.dioph_diagonalHaltingSet`, `Dioph.rePred_hasSolution`, `Dioph.isOneOneComplete_hasSolution`, `Dioph.isManyOneComplete_hasSolution`, `Dioph.oneOneEquiv_hasSolution_diagonalHaltingSet`, `Dioph.not_computablePred_hasSolution`, `Dioph.not_rePred_noSolution`, `Dioph.exists_hasSolution`, `Dioph.exists_not_hasSolution`: one-one completeness of Diophantine solvability over `ℕ`, negative solution to Hilbert's Tenth Problem, non-enumerability of unsolvable Diophantine equations, and concrete solvability and unsolvability witnesses.

**Sources**: Matiyasevich 1993, *Hilbert's Tenth Problem*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Matiyasevich 1970](https://zbmath.org/?q=an%3A0212.33401), *Enumerable sets are diophantine*; [Davis 1973](https://doi.org/10.2307/2318447), *Hilbert's tenth problem is unsolvable*; [Davis, Putnam & Robinson 1961](https://doi.org/10.2307/1970289), *The Decision Problem for Exponential Diophantine Equations*; [Davis, Matijasevič & Robinson 1976](https://doi.org/10.1090/pspum/028.2/0432534), *Hilbert’s tenth problem: Diophantine equations: positive aspects of a negative solution*


### Minsky Two-Register Machines and Multi-Counter Compilation

`PaperLib.Computability.Halting.MinskyMachine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/MinskyMachine.lean) · 112 public theorems · 47 definitions · 1,372 lines

Deterministic two-register Minsky machines (`Minsky.Machine`), finite-state $k$-counter machines (`Minsky.CounterMachine`), prime-power Gödel encodings (`Minsky.encodeRegs`), and compilation of $k$-counter machines on `Fin n` into two-register machines on `Fin m` with bidirectional reachability simulation.

**Main declarations**

- Two-register: `Minsky.Instruction`, `Minsky.Config`, `Minsky.Machine`, `step`, `evalSteps`, `Reachable`, `IsHalted`, `Halts`, `mapEquiv`.
- Multi-counter: `Minsky.CounterInstruction`, `Minsky.CounterConfig`, `Minsky.CounterMachine`.
- Encoding: `Minsky.encodeRegs`, `Minsky.factorization_encodeRegs_nthPrime`, `Minsky.encodeRegs_injective`, `Minsky.encodeRegs_update_succ`, `Minsky.nthPrime_dvd_encodeRegs_iff`, `Minsky.encodeRegs_div_nthPrime`.
- Compilation: `Minsky.MulState`, `Minsky.mulConst`, `Minsky.mulConst_exec`, `Minsky.DivState`, `Minsky.divBranchConst`, `Minsky.divBranchConst_exec`, `Minsky.CompiledState`, `Minsky.compiledStateCount`, `Minsky.CompiledState.equivFin`, `Minsky.CounterMachine.compileBase`, `Minsky.CounterMachine.compile`, `Minsky.CounterMachine.embedConfig`, `Minsky.CounterMachine.compile_reachable_iff`, `Minsky.CounterMachine.exists_twoRegister_simulation`.
- Witnesses: `Minsky.addLeftToRight`, `Minsky.loopMachine`, `Minsky.transferThreeCounter`.

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive Unsolvability of Post's Problem of "Tag" and other Topics in Theory of Turing Machines*


### Composable Counter Programs and Compilation of Primitive Recursive Functions

`PaperLib.Computability.Halting.MinskyReachability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/MinskyReachability.lean) · 74 public theorems · 33 definitions · 1,351 lines

This module develops composable finite-state $k$-counter submachines (`Minsky.CounterProgram`) with universal embedding into ambient `CounterMachine`s, register-relabeling transport, arithmetic and Cantor pairing/unpairing gadgets, and a compiler from all unary primitive recursive functions (`Nat.Primrec`) to finite-state $k$-counter machines under standard Lean axioms.

**Main declarations**

- `Minsky.CounterInstruction.{map, mapRegs}`, `Minsky.CounterConfig.map`, `Minsky.CounterMachine.{mapEquiv, halts_mapEquiv_iff, reachable_unique_of_isHalted}`, `Minsky.Machine.reachable_unique_of_isHalted`: maps, equivalence transport, and determinism.
- `Minsky.resolveExit`, `Minsky.CounterProgram`, `Minsky.CounterProgram.{toMachine, embed_evalSteps, embed_reachable, mapEquiv, noop, inc1, decClamp, seq, decBranch, decLoop, mapRegs, toFinMachine}`: composable open $k$-counter submachines and embedding.
- `Minsky.CounterProgram.{clearReg, moveAdd, copyAdd, copyReg, ifZero, subClamp, mulAdd, cmpLt, pairProg, sqrtProg, unpairProg}`: arithmetic and Cantor pairing/unpairing gadgets.
- `Minsky.succProgram`, `Minsky.succProgram_runsTo`, `Minsky.CounterProgram.exists_of_natPrimrec`, `Minsky.CounterMachine.compile_natPrimrec`: compilation of all unary primitive recursive functions into finite-state $k$-counter machines.

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive Unsolvability of Post's Problem of "Tag" and other Topics in Theory of Turing Machines*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Undecidability and One-One Completeness of Minsky Machine Problems

`PaperLib.Computability.Halting.MinskyUndecidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/MinskyUndecidability.lean) · 14 public theorems · 48 definitions · 1,463 lines

This module establishes computable enumerability, one-one completeness, undecidability, and decidable nontrivial examples for deterministic two-register Minsky machines (`Minsky.Machine`) under standard Lean axioms:

- `Minsky.encodeRegs_single_zero`: prime-power encoding of `[e, 0, ...]` equals `2 ^ e`.
- `Minsky.Machine.rePred_reachable`, `Minsky.Machine.rePred_halts`: computable enumerability (`REPred`) of single-source reachability and halting for finite-state two-register machines.
- `Minsky.Machine.exists_oneOneComplete_reachable`, `Minsky.Machine.exists_undecidable_secondConfigProblem`, `Minsky.Machine.exists_undecidable_reachable`: one-one completeness and undecidability of single-source two-register reachability (second configuration problem) via dovetailing and unique-witness recovery for `Nat.KleeneT`.
- `Minsky.Machine.exists_oneOneComplete_halts`, `Minsky.Machine.exists_undecidable_halts`: one-one completeness and undecidability of the two-register halting problem via halting-preserving counter-machine compilation.
- `Minsky.loopMachine_reachable_iff`, `Minsky.computablePred_loopMachine_reachable`, `Minsky.Machine.exists_decidable_reachable_nontrivial`, `Minsky.loopMachine_halts_iff`, `Minsky.computablePred_loopMachine_halts`, `Minsky.Machine.exists_decidable_halts_nontrivial`: decidable nontrivial examples on `Fin 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`encodeRegs_single_zero`, `Machine.rePred_reachable`, `Machine.rePred_halts`, `Machine.exists_oneOneComplete_reachable`, `Machine.exists_undecidable_secondConfigProblem`, `Machine.exists_undecidable_reachable`, `Machine.exists_oneOneComplete_halts`, `Machine.exists_undecidable_halts`, `loopMachine_reachable_iff`, `computablePred_loopMachine_reachable`, `Machine.exists_decidable_reachable_nontrivial`, `loopMachine_halts_iff`, `computablePred_loopMachine_halts`, `Machine.exists_decidable_halts_nontrivial`

**Sources**: Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Minsky 1961](https://doi.org/10.2307/1970290), *Recursive Unsolvability of Post's Problem of "Tag" and other Topics in Theory of Turing Machines*


### Myhill's Isomorphism Theorem

`PaperLib.Computability.Halting.MyhillIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/MyhillIsomorphism.lean) · 62 public theorems · 8 definitions · 872 lines

This module formalizes Myhill's Isomorphism Theorem (1955) constructively: two predicates (or subsets) on denumerable types are one-one equivalent (`OneOneEquiv`) if and only if there exists a computable bijection (`Equiv.Computable`) transporting one to the other.

**Main declarations**

- `Equiv.myhillChase`, `Equiv.myhillFwdStep`, `Equiv.myhillBwdStep`, `Equiv.myhillTable`: fuel-bounded chase, forward/backward extension steps, and staged zig-zag correspondences on `ℕ`.
- `Equiv.myhillNat`: constructive bijection `ℕ ≃ ℕ` built from injective `f, g : ℕ → ℕ`.
- `Equiv.primrec_myhillNat`, `Equiv.computable_myhillNat`, `Equiv.myhillNat_iff`: primitive recursiveness, computability, and predicate transport for `Equiv.myhillNat`.
- `Equiv.exists_primrec_equiv_of_injective`: primitive recursive isomorphism theorem on `Denumerable` types.
- `OneOneEquiv.exists_computable_equiv`, `oneOneEquiv_iff_exists_computable_equiv`, `oneOneEquiv_mem_iff_exists_computable_equiv`: Myhill's Isomorphism Theorem for predicates and sets on `Denumerable` types.
- `oneOneEquiv_even_mulFour`, `exists_computable_equiv_even_mulFour`, `not_oneOneEquiv_empty_univ_nat`, `not_oneOneEquiv_singleton_pair_nat`: positive and negative non-vacuity witnesses on `ℕ`.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Myhill 1955](https://doi.org/10.1002/malq.19550010205), *Creative sets*


### The Rice–Shapiro Theorem and Second-Level Arithmetical Index Sets

`PaperLib.Computability.Halting.RiceShapiro` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/RiceShapiro.lean) · 79 public theorems · 7 definitions · 854 lines

This module develops graph extension (`PFun.IsSubfun`) on `α →. β`, extensional code sets (`Nat.Partrec.Code.IsExtensional`) and index sets (`Nat.Partrec.Code.indexSet`), the canonical index sets (`emptyDomSet`, `totalSet`, `finiteDomSet`), the Rice–Shapiro theorem on c.e. index sets, and sharp `Π⁰₁`, `Π⁰₂`, and `Σ⁰₂` one-one completeness and strictness theorems.

**Main declarations**

- `PFun.IsSubfun`, `PFun.isSubfun_iff_graph_subset`, `PFun.isSubfun_iff_dom_subset_and_eq`, `PFun.none_isSubfun`: graph-extension partial order on `α →. β`.
- `Nat.Partrec.Code.none`, `Nat.Partrec.Code.indexSet`, `Nat.Partrec.Code.IsExtensional`, `Nat.Partrec.Code.emptyDomSet`, `Nat.Partrec.Code.totalSet`, `Nat.Partrec.Code.finiteDomSet`: extensional code sets and canonical halting-domain index sets.
- `Nat.Partrec.of_dom_finite`, `Nat.Partrec.Code.rice_shapiro_mono`, `Nat.Partrec.Code.rice_shapiro_compact`, `Nat.Partrec.Code.mem_iff_exists_finite_subfun_of_rePred_indexSet`, `Nat.Partrec.Code.indexSet_eq_empty_or_univ_of_computablePred`: Rice–Shapiro theorem and Rice's dichotomy.
- `Nat.Partrec.Code.isPi_one_emptyDomSet`, `Nat.Partrec.Code.oneOneReducible_emptyDomSet_of_isPi_one`, `Nat.Partrec.Code.isPi_two_totalSet`, `Nat.Partrec.Code.oneOneReducible_totalSet_of_isPi_two`, `Nat.Partrec.Code.not_isSigma_two_totalSet`, `Nat.Partrec.Code.isSigma_two_finiteDomSet`, `Nat.Partrec.Code.oneOneEquiv_compl_totalSet_finiteDomSet`, `Nat.Partrec.Code.oneOneReducible_finiteDomSet_of_isSigma_two`, `Nat.Partrec.Code.not_isPi_two_finiteDomSet`: first- and second-level arithmetical one-one completeness and strictness.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Rice 1953](https://doi.org/10.1090/s0002-9947-1953-0053041-6), *Classes of Recursively Enumerable Sets and Their Decision Problems*; [Rice 1956](https://doi.org/10.2307/2269105), *On completely recursively enumerable classes and their key arrays*


### Shoenfield's Splitting Theorem for Computably Enumerable Sets

`PaperLib.Computability.Halting.ShoenfieldSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/ShoenfieldSplitting.lean) · 51 public theorems · 11 definitions · 717 lines

This module formalizes Shoenfield's splitting construction for computably enumerable subsets of `ℕ` via Kleene's computation predicate `Nat.KleeneT`, parameterized code currying `Nat.Partrec.Code.curry`, and the `Δ⁰₁`–Turing-reducibility equivalence.

**Main declarations**

- `Nat.Partrec.Code.shoenfieldA`, `Nat.Partrec.Code.shoenfieldA_eq_domSet`, `Nat.Partrec.Code.rePred_mem_shoenfieldA`: Kleene-witness presentation of the `a`-th c.e. set `W_a` on `ℕ`.
- `Nat.Partrec.Code.shoenfieldZ`, `Nat.Partrec.Code.shoenfieldZ_eq_domSet`, `Nat.Partrec.Code.rePred_mem_shoenfieldZ`: universal diagonal c.e. set indexed by the second Cantor coordinate.
- `Nat.Partrec.Code.shoenfieldB`, `Nat.Partrec.Code.shoenfieldBBot`, `Nat.Partrec.Code.shoenfieldC`, `Nat.Partrec.Code.mem_shoenfieldC_iff_exists_le`, `Nat.Partrec.Code.disjoint_shoenfieldB_shoenfieldC`, `Nat.Partrec.Code.not_mem_shoenfieldB_iff`, `Nat.Partrec.Code.not_mem_shoenfieldC_iff`: stage-race splitting sets and their uniqueness-based partition laws.
- `Nat.Partrec.Code.shoenfieldBCode`, `Nat.Partrec.Code.primrec_shoenfieldBCode`, `Nat.Partrec.Code.computable_shoenfieldBCode`, `Nat.Partrec.Code.shoenfieldBCode_injective`, `Nat.Partrec.Code.domSet_shoenfieldBCode`, `Nat.Partrec.Code.dom_eval_shoenfieldBCode_iff`, `Nat.Partrec.Code.rePred_mem_shoenfieldB`, `Nat.Partrec.Code.shoenfieldCCode`, `Nat.Partrec.Code.primrec_shoenfieldCCode`, `Nat.Partrec.Code.computable_shoenfieldCCode`, `Nat.Partrec.Code.shoenfieldCCode_injective`, `Nat.Partrec.Code.domSet_shoenfieldCCode`, `Nat.Partrec.Code.dom_eval_shoenfieldCCode_iff`, `Nat.Partrec.Code.rePred_mem_shoenfieldC`: uniform primitive recursive and injective code compilers for `shoenfieldB` and `shoenfieldC`.
- `Nat.Partrec.Code.turingReducible_shoenfieldB`, `Nat.Partrec.Code.turingReducible_shoenfieldC`, `Nat.Partrec.Code.mem_shoenfieldA_iff_pair_mem_shoenfieldB`, `Nat.Partrec.Code.turingReducible_shoenfieldA_of_separates`, `Nat.Partrec.Code.shoenfield_splitting`, `Nat.Partrec.Code.exists_rePred_splitting_of_rePred`, `Nat.Partrec.Code.computablyInseparable_shoenfield_of_not_computablePred`, `Nat.Partrec.Code.exists_computablyInseparable_rePred_turingReducible`: Shoenfield's splitting theorem and computable inseparability below any noncomputable c.e. set.
- `Nat.Partrec.Code.exists_noncomputable_shoenfield_splitting`, `Nat.Partrec.Code.shoenfieldA_encode_divergent`, `Nat.Partrec.Code.shoenfieldB_encode_divergent`, `Nat.Partrec.Code.shoenfieldC_encode_divergent`, `Nat.Partrec.Code.not_computablyInseparable_shoenfield_divergent`: non-vacuity witness on `Nat.Partrec.diagonalHaltingSet` and degenerate sharpness witness on an empty c.e. set.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Shoenfield 1961](https://doi.org/10.4064/fm-49-2-171-179), *Undecidable and creative theories*; [Downey & Stob 1993](https://doi.org/10.1016/0168-0072(93)90234-5), *Splitting theorems in recursion theory*


### Arithmetical Pointclass Completeness and $\Sigma^0_3$ Completeness of `Rec` and `Rsep`

`PaperLib.Computability.Halting.Sigma3Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Halting/Sigma3Completeness.lean) · 54 public theorems · 6 definitions · 1,029 lines

This module introduces lightface and relativized many-one hardness and completeness (`IsSigmaHard`, `IsSigmaComplete`, `IsPiHard`, `IsPiComplete`) for the arithmetical hierarchy on arbitrary primitive-codable carriers, establishes universe-polymorphic reduction lifting, complementation duality, and strict level separation against `Set.jump^[n + 1] Z`, and proves $\Sigma^0_3$ completeness for two canonical index sets of partial recursive codes:

- `Nat.Partrec.Code.recSet` ($\mathrm{Rec}$), the index set of codes whose c.e. domain is computable (Rogers–Mostowski theorem);
- `Nat.Partrec.Code.rsepSet` ($\mathrm{Rsep}$), the index set of Cantor-encoded pairs of codes whose c.e. domains are computably separable (Soare Exercise 4.3.14), reduced from `recSet` via the uniform Shoenfield splitting compilers `shoenfieldBCode` and `shoenfieldCCode`.

**Main declarations**

- `ArithmeticalHierarchy.IsSigmaHard`, `ArithmeticalHierarchy.IsSigmaComplete`, `ArithmeticalHierarchy.IsPiHard`, `ArithmeticalHierarchy.IsPiComplete`: many-one hardness and completeness for `TauCeti.ArithmeticalHierarchy.IsSigma` and `IsPi`.
- `ArithmeticalHierarchy.IsSigmaHard.manyOneReducible`, `ArithmeticalHierarchy.IsPiHard.manyOneReducible`: universe-polymorphic lifting to arbitrary `[Primcodable α]` predicates.
- `ArithmeticalHierarchy.isPiHard_not_iff`, `ArithmeticalHierarchy.isSigmaHard_not_iff`, `ArithmeticalHierarchy.isPiComplete_not_iff`, `ArithmeticalHierarchy.isSigmaComplete_not_iff`: duality under predicate complementation.
- `ArithmeticalHierarchy.IsSigmaHard.not_isPi`, `ArithmeticalHierarchy.IsPiHard.not_isSigma`: strict level separation at successor levels `n + 1`.
- `Nat.Partrec.Code.recSet`, `Nat.Partrec.Code.isSigma_three_recSet`, `Nat.Partrec.Code.isSigmaHard_three_recSet`, `Nat.Partrec.Code.isSigmaComplete_three_recSet`, `Nat.Partrec.Code.not_isPi_three_recSet`: $\Sigma^0_3$ completeness of `recSet`.
- `Nat.Partrec.Code.rsepSet`, `Nat.Partrec.Code.isSigma_three_rsepSet`, `Nat.Partrec.Code.mem_recSet_iff_shoenfield_mem_rsepSet`, `Nat.Partrec.Code.manyOneReducible_recSet_rsepSet`, `Nat.Partrec.Code.isSigmaHard_three_rsepSet`, `Nat.Partrec.Code.isSigmaComplete_three_rsepSet`, `Nat.Partrec.Code.not_isPi_three_rsepSet`: $\Sigma^0_3$ completeness of `rsepSet` via Shoenfield splitting.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; [Kleene 1955](https://doi.org/10.1090/s0002-9904-1955-09896-3), *Hierarchies of number-theoretic predicates*; [Shoenfield 1961](https://doi.org/10.4064/fm-49-2-171-179), *Undecidable and creative theories*


