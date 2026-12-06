# Group Action — RootedTree – WreathSign

Area `PaperLib.GroupTheory.GroupAction` of DeepMind's PaperLib: 91 modules, 5,299 public theorems, 1,487 definitions. This file is part 2 of 2 (20 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RootedTree/Basic` | 71 | Full Rooted Tree Automorphisms, Vertex Sections, and Wreath Recursion |
| `RootedTree/BlockCoding` | 21 | Prefix-Block Coding and Intertwined Subgroup Equivalences on Rooted Trees |
| `RootedTree/Boundary` | 62 | Boundary Action on Infinite Words and Mealy Automaton Operations |
| `RootedTree/BrunnerSidki` | 49 | The Brunner–Sidki Finite-State Representation of $\mathrm{GL}_n(\mathbb{Z})$ |
| `RootedTree/FiniteState` | 66 | Finite-State Rooted Tree Automorphisms, State Counts, and Self-Similar Closures |
| `RootedTree/SelfSimilar` | 52 | Spherically Transitive Odometers, Mealy Automata, and Self-Similar Subgroups |
| `RootedTree/SphericallyHomogeneous` | 136 | Spherically Homogeneous Rooted Tree Automorphisms, Wreath Recursion, and Block Grouping |
| `RootedTree/SphericallyHomogeneous/Basic` | 123 | Spherically Homogeneous Rooted Trees, Vertex Sections, and Wreath Recursion |
| `RootedTree/SphericallyHomogeneous/Boundary` | 33 | Boundary Space and Group of Germs of Spherically Homogeneous Rooted Trees |
| `RootedTree/SphericallyHomogeneous/Branch` | 110 | Vertex, Level, and Rigid Stabilizers, and Branch Subgroups of Spherically Homogeneous Trees |
| `RootedTree/SphericallyHomogeneous/HomogeneousBridge` | 20 | Bridge Between `SeqTreeAut` Branch Subgroups and `PaperLib.Group.IsBranchGroup` |
| `RootedTree/SphericallyHomogeneous/Truncated` | 50 | Rooted, Truncated, Finitary, and Spherically Transitive Automorphisms of `SeqTreeAut` |
| `SharplyTransitive` | 56 | Sharply Transitive Subsets of Acting Groups |
| `Transporter` | 62 | Subgroup Transporters, Weyl Group Actions, Homogeneous Fixed Points, and Burnside Restriction |
| `TruncatedTree` | 89 | Finite Truncated Rooted Tree Automorphisms and Iterated Wreath Products |
| `TwinAction` | 45 | Twin Commuting Actions on Simply Transitive Torsors |
| `TwoCrossedModule` | 91 | 2-Crossed Modules of Groups and Conduché's Induced Crossed Module |
| `WeightedBurnside` | 19 | Weighted Form of Burnside's Lemma |
| `WreathSign/Basic` | 71 | Wreath-Product Sign Homomorphisms, Iterated Even and Alternating Subgroups, and Block Hyperplanes |
| `WreathSign/LeafFixing` | 49 | Leaf-Fixing Proportions, Wreath Fiber Counting, and Convergence to Zero |

### Full Rooted Tree Automorphisms, Vertex Sections, and Wreath Recursion

`PaperLib.GroupTheory.GroupAction.RootedTree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/Basic.lean) · 71 public theorems · 16 definitions · 593 lines

This module develops the core theory of automorphisms of regular rooted trees $X^*$ of finite words over an alphabet $X$ and their canonical permutation wreath product recursion, building on Layer 2 permutation wreath products (`TauCeti.WreathProduct`):

1. **Full rooted tree automorphisms and vertex sections (`TreeAut X`)**: Length- and prefix-preserving permutations of `List X` (`IsTreeAutPerm`), the automorphism group `TreeAut X` with `EquivLike`, `Nontrivial`, and `MulAction` instances on words and fixed-length vectors `List.Vector X n`, unique vertex sections `TreeAut.restrict` and single-letter sections `TreeAut.restrictLetter` satisfying the section cocycle laws, and level action homomorphisms `TreeAut.levelHom` and `TreeAut.firstLevelHom`.
2. **Canonical wreath product isomorphism (`TreeAut.wreathMulEquiv`)**: Reconstruction of tree automorphisms from a root permutation and first-level sections via `TreeAut.wreathMk`, yielding the canonical group isomorphism `TreeAut.wreathMulEquiv : TreeAut X ≃* TauCeti.WreathProduct (TreeAut X) X`.

**Main declarations**

- `List.Vector.singletonEquiv`, `List.Vector.eq_of_length_zero`, `IsTreeAutPerm`, `treeAutSubgroup`, `TreeAut`, `TreeAut.instNontrivial`, `exists_ne_one_isTreeAutPerm`, `TreeAut.restrict`, `TreeAut.restrictLetter`, `TreeAut.levelHom`, `TreeAut.firstLevelPerm`, `TreeAut.firstLevelHom`
- `TreeAut.wreathMk`, `TreeAut.wreathMulEquiv`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*


### Prefix-Block Coding and Intertwined Subgroup Equivalences on Rooted Trees

`PaperLib.GroupTheory.GroupAction.RootedTree.BlockCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/BlockCoding.lean) · 21 public theorems · 8 definitions · 416 lines

This module develops prefix-block word and boundary coding along a fixed-length block bijection `e : X ≃ List.Vector Y (d + 1)` and proves canonical subgroup range isomorphisms for intertwined left and right (`MulOpposite`) rooted tree actions under standard Lean axioms, building on `PaperLib.GroupTheory.GroupAction.RootedTree.Boundary`:

1. **Finite-word and boundary block coding (`TreeAut.blockEncodeWord`, `TreeAut.blockEncodeInf`, `TreeAut.blockEncodeEquiv`)**: Injective finite-word block concatenation `blockEncodeWord e : List X → List Y`, length scaling by `d + 1`, the boundary bijection `blockEncodeEquiv e : (ℕ → X) ≃ (ℕ → Y)` with inverse `blockDecodeInf e`, and prefix compatibility `wordPrefix_blockEncodeInf_mul`.
2. **Automaton family lifting and intertwined subgroup isomorphisms (`TreeAut.blockEncodeWord_family`, `TreeAut.blockEncodeRangeEquiv`, `TreeAut.blockEncodeOpRangeEquiv`)**: Coinductive lifting of single-block transitions to arbitrary finite words, equivalence between finite-word and infinite-boundary intertwining (`blockEncodeInf_smul_eq_iff`), intertwining subgroups, and subgroup range isomorphisms `φ.range ≃* ψ.range`.

**Main declarations**

- `TreeAut.blockEncodeWord`, `TreeAut.blockEncodeInf`, `TreeAut.blockDecodeInf`, `TreeAut.blockEncodeEquiv`, `TreeAut.wordPrefix_blockEncodeInf_mul`
- `TreeAut.blockEncodeWord_family`, `TreeAut.blockEncodeInf_smul_eq_iff`, `TreeAut.blockEncodeIntertwineSubgroup`, `TreeAut.blockEncodeOpIntertwineSubgroup`, `TreeAut.eq_iff_of_blockEncode`, `TreeAut.op_eq_iff_of_blockEncode`, `TreeAut.blockEncodeRangeEquiv`, `TreeAut.blockEncodeOpRangeEquiv`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*


### Boundary Action on Infinite Words and Mealy Automaton Operations

`PaperLib.GroupTheory.GroupAction.RootedTree.Boundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/Boundary.lean) · 62 public theorems · 10 definitions · 607 lines

This module develops the boundary action of rooted tree automorphisms on the space `ℕ → X` of infinite words over an alphabet `X` together with infinite-word transduction and algebraic state-set operations on invertible Mealy automata, building on `PaperLib.GroupTheory.GroupAction.RootedTree.SelfSimilar`:

1. **Infinite-word prefix/tail calculus (`TreeAut.wordPrefix`, `TreeAut.wordDrop`, `TreeAut.prependWord`, `TreeAut.cylinderEquiv`)**: Finite prefixes `wordPrefix w n : List X`, shifted tails `wordDrop w n : ℕ → X`, recursive finite-prefix prepending `prependWord u w : ℕ → X`, injectivity in both arguments, and the canonical bijection `cylinderEquiv v n : List.Vector X n ≃ {w : ℕ → X // wordDrop w n = v}`.
2. **Faithful boundary action (`TreeAut.actInfWord`, `TreeAut.instMulActionInfWord`, `TreeAut.instFaithfulSMulInfWord`)**: Action of `TreeAut X` on `ℕ → X` via `(g • w) n = (g.restrict (wordPrefix w n)).firstLevelPerm (w n)`, compatibility with finite prefixes, shifted tails, and `prependWord`, and unconditional faithfulness `FaithfulSMul (TreeAut X) (ℕ → X)`.
3. **Mealy infinite-word transduction and automaton operations (`MealyAutomaton.stepInf`, `MealyAutomaton.evalInf`, `MealyAutomaton.inv`, `MealyAutomaton.comp`, `MealyAutomaton.seqComp`)**: Infinite state runs and boundary evaluation agreeing with `M.toTreeAut q • w`, inversion on the same state set realizing `(M.toTreeAut q)⁻¹`, and Cartesian-product compositions realizing `M₁.toTreeAut p.1 * M₂.toTreeAut p.2` and sequential transduction `B.toTreeAut s * A.toTreeAut q`.
4. **Binary odometer boundary carry dynamics (`TreeAut.Fin2`)**: Exact evaluation of `TreeAut.Fin2.odometer` on constant all-ones, constant all-zeros, and general finite-carry infinite binary words.

**Main declarations**

- `TreeAut.wordPrefix`, `TreeAut.eq_of_forall_wordPrefix_eq`, `TreeAut.wordDrop`, `TreeAut.prependWord`, `TreeAut.prependWord_right_injective`, `TreeAut.prependWord_left_injective_of_length_eq`, `TreeAut.cylinderEquiv`
- `TreeAut.actInfWord`, `TreeAut.instMulActionInfWord`, `TreeAut.wordPrefix_smul`, `TreeAut.wordDrop_smul`, `TreeAut.smul_prependWord`, `TreeAut.instFaithfulSMulInfWord`
- `TreeAut.MealyAutomaton.stepInf`, `TreeAut.MealyAutomaton.evalInf`, `TreeAut.MealyAutomaton.toTreeAut_smul_infWord`, `TreeAut.MealyAutomaton.inv`, `TreeAut.MealyAutomaton.toTreeAut_inv`, `TreeAut.MealyAutomaton.comp`, `TreeAut.MealyAutomaton.toTreeAut_comp`, `TreeAut.MealyAutomaton.seqComp`, `TreeAut.MealyAutomaton.toTreeAut_seqComp`
- `TreeAut.Fin2.odometer_smul_const_one`, `TreeAut.Fin2.odometer_smul_const_zero`, `TreeAut.Fin2.odometer_smul_prependWord_replicate_one_zero`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; Engelking 1989, *General topology*


### The Brunner–Sidki Finite-State Representation of $\mathrm{GL}_n(\mathbb{Z})$

`PaperLib.GroupTheory.GroupAction.RootedTree.BrunnerSidki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/BrunnerSidki.lean) · 49 public theorems · 15 definitions · 825 lines

This module constructs the Brunner–Sidki faithful representation of $\mathrm{GL}_n(\mathbb{Z})$ (and $\mathrm{GL}(\iota, \mathbb{Z})$ for finite $\iota$) by finite-state automorphisms of $(\{0, 1\}^\iota)^*$ under standard Lean axioms, building on `PaperLib.GroupTheory.GroupAction.RootedTree.FiniteState` and `TauCeti.LinearAlgebra.Matrix.GeneralLinearGroup.Transvection`:

**Main definitions**

- `TreeAut.BrunnerSidki.decodeBits`, `TreeAut.BrunnerSidki.modTwoFin`, `TreeAut.BrunnerSidki.encodeBits`: little-endian 2-adic finite-word decoding and encoding.
- `TreeAut.BrunnerSidki.affine2AdicFun`, `TreeAut.BrunnerSidki.affine2AdicAut`, `TreeAut.BrunnerSidki.carryStep`, `TreeAut.BrunnerSidki.brunnerSidkiHom`: affine 2-adic tree automorphisms, carry transitions, and the Brunner–Sidki right-action homomorphism.
- `TreeAut.BrunnerSidki.carryBox`, `TreeAut.BrunnerSidki.carryBoxZero`, `TreeAut.BrunnerSidki.carryBoxMealy`, `TreeAut.BrunnerSidki.brunnerSidkiFiniteStateHom`: bounded carry-box Mealy automata and the factored finite-state representation.
- `TreeAut.BrunnerSidki.coordPerm`, `TreeAut.BrunnerSidki.transvectionAut`, `TreeAut.BrunnerSidki.transvectionCarryAut`: coordinate permutations and elementary transvection automorphisms.

**Main results**

- `TreeAut.BrunnerSidki.decodeBits_encodeBits`, `TreeAut.BrunnerSidki.encodeBits_decodeBits`, `TreeAut.BrunnerSidki.encodeBits_modEq`: 2-adic word coding congruences and round-trip laws.
- `TreeAut.BrunnerSidki.affine2AdicAut_mul`, `TreeAut.BrunnerSidki.affine2AdicAut_eq_iff`, `TreeAut.BrunnerSidki.brunnerSidkiHom_injective`: group composition law, joint faithfulness, and injectivity of `brunnerSidkiHom`.
- `TreeAut.BrunnerSidki.isFiniteState_brunnerSidkiHom`, `TreeAut.BrunnerSidki.isFiniteState_affine2AdicAut`, `TreeAut.BrunnerSidki.brunnerSidkiFiniteStateHom_injective`: finite-state realization via `carryBoxMealy`.
- `TreeAut.BrunnerSidki.brunnerSidkiHom_permutationGL`, `TreeAut.BrunnerSidki.restrictLetter_transvectionAut`, `TreeAut.BrunnerSidki.restrictLetter_transvectionCarryAut`: wreath recursions for permutation matrices and elementary transvections.
- `TreeAut.BrunnerSidki.closure_transvectionUnit_swap_eq_top`, `TreeAut.BrunnerSidki.closure_brunnerSidki_generators_eq_range`: generation of $\mathrm{GL}_n(\mathbb{Z})$ and the Brunner–Sidki image for $n \ge 2$.

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Brunner & Sidki 1998](https://doi.org/10.1142/s0218196798000077), *The Generation of GL(n, Z) by Finite State Automata*


### Finite-State Rooted Tree Automorphisms, State Counts, and Self-Similar Closures

`PaperLib.GroupTheory.GroupAction.RootedTree.FiniteState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/FiniteState.lean) · 66 public theorems · 12 definitions · 726 lines

Flags: 1 formalization caveat

This module develops finite-state automorphisms of regular rooted trees `TreeAut X`, their exact state counts, conjugation invariance under $1$-state automorphisms, and self-similar closures under standard Lean axioms, building on `PaperLib.GroupTheory.GroupAction.RootedTree.Boundary`:

1. **State sets, $1$-state automorphisms, and finite-state subgroup (`TreeAut.stateSet`, `TreeAut.constPermAut`, `TreeAut.IsFiniteState`, `TreeAut.finiteStateSubgroup`)**: The set of vertex sections $Q(g) = \{g|_v \mid v \in X^*\}$ (`stateSet`), behavior under inversion and multiplication, the embedding `constPermAut : Equiv.Perm X →* TreeAut X` of single-state permutations, conjugation invariance of `stateSet`, the self-similar subgroup `finiteStateSubgroup X` of finite-state automorphisms, and equivalence with finite-state invertible Mealy automata (`isFiniteState_iff_exists_mealyAutomaton`).
2. **State counts, self-similar closures, and concrete benchmarks (`TreeAut.stateCount`, `TreeAut.selfSimilarClosure`)**: The state count `stateCount g = Nat.card g.stateSet` guarded by `IsFiniteState` (`0 < g.stateCount ↔ g.IsFiniteState`), submultiplicativity `(g * h).stateCount ≤ g.stateCount * h.stateCount`, conjugation invariance under $1$-state automorphisms, strong-connectivity state-count determination `MealyAutomaton.stateCount_toTreeAut_eq_of_injective_of_reachable`, the self-similar closure `selfSimilarClosure g`, and positive and negative witnesses on `{0, 1}*` (`Fin2.odometer` with `stateCount = 2`, `nonSelfSimilarElem` with `stateCount = 3`, and the infinite-state witness `infiniteStateElem`).

**Main declarations**

- `TreeAut.stateSet`, `TreeAut.constPermAut`, `TreeAut.IsFiniteState`, `TreeAut.finiteStateSubgroup`, `TreeAut.isSelfSimilar_finiteStateSubgroup`, `TreeAut.isFiniteState_iff_exists_mealyAutomaton`
- `TreeAut.stateCount`, `TreeAut.stateCount_pos_iff`, `TreeAut.stateCount_mul_le`, `TreeAut.stateCount_listProd_le`, `TreeAut.stateCount_conj_constPermAut`, `TreeAut.stateCount_eq_one_iff_exists_constPermAut`, `TreeAut.MealyAutomaton.stateCount_toTreeAut_eq_of_injective_of_reachable`, `TreeAut.selfSimilarClosure`, `TreeAut.isSelfSimilar_selfSimilarClosure`, `TreeAut.Fin2.stateCount_odometer`, `TreeAut.stateCount_nonSelfSimilarElem`, `TreeAut.infiniteStateElem`, `TreeAut.not_isFiniteState_infiniteStateElem`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*


### Spherically Transitive Odometers, Mealy Automata, and Self-Similar Subgroups

`PaperLib.GroupTheory.GroupAction.RootedTree.SelfSimilar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/SelfSimilar.lean) · 52 public theorems · 11 definitions · 566 lines

This module develops spherically transitive rooted tree automorphisms, invertible Mealy automata, and self-similar subgroups of `TreeAut X`, building on `PaperLib.GroupTheory.GroupAction.RootedTree.Basic`:

1. **Spherically transitive automorphisms (`TreeAut.IsSphericallyTransitive`)**: Characterization via single cycles on every level $X^n$ (`TreeAut.isSphericallyTransitive_iff_forall_isCycleOn_univ`), invariance under inversion and conjugation, level-$n$ order $|X|^n$ (`TreeAut.IsSphericallyTransitive.orderOf_levelHom`), and infinite order over finite alphabets with $|X| \ge 2$ (`TreeAut.IsSphericallyTransitive.not_isOfFinOrder`).
2. **Invertible Mealy automata and the binary odometer**: Invertible Mealy automata `TreeAut.MealyAutomaton`, their state automorphisms `toTreeAut` and generated automaton groups `automatonGroup`, and the binary odometer `TreeAut.Fin2.odometer` with spherical transitivity and infinite order.
3. **Self-similar subgroups (`TreeAut.IsSelfSimilar`)**: Characterization via single-letter sections, closure criteria, self-similarity of automaton groups (`TreeAut.MealyAutomaton.isSelfSimilar_automatonGroup`), `⊤`, `⊥`, intersections, and `Subgroup.zpowers TreeAut.Fin2.odometer`, together with the non-self-similar cyclic witness `TreeAut.nonSelfSimilarElem`.

**Main declarations**

- `TreeAut.IsSphericallyTransitive`, `TreeAut.isSphericallyTransitive_iff_forall_isCycleOn_univ`, `Equiv.Perm.isCycleOn_univ_iff_isCycle_and_card_support`, `TreeAut.IsSphericallyTransitive.orderOf_levelHom`, `TreeAut.IsSphericallyTransitive.not_isOfFinOrder`
- `TreeAut.MealyAutomaton`, `TreeAut.MealyAutomaton.toTreeAut`, `TreeAut.MealyAutomaton.automatonGroup`, `TreeAut.Fin2.odometer`, `TreeAut.Fin2.isSphericallyTransitive_odometer`, `TreeAut.Fin2.not_isOfFinOrder_odometer`
- `TreeAut.IsSelfSimilar`, `TreeAut.isSelfSimilar_iff_forall_restrictLetter`, `TreeAut.MealyAutomaton.isSelfSimilar_automatonGroup`, `TreeAut.isSelfSimilar_top`, `TreeAut.Fin2.isSelfSimilar_zpowers_odometer`, `TreeAut.nonSelfSimilarElem`, `TreeAut.not_isSelfSimilar_zpowers_nonSelfSimilarElem`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*


### Spherically Homogeneous Rooted Tree Automorphisms, Wreath Recursion, and Block Grouping

`PaperLib.GroupTheory.GroupAction.RootedTree.SphericallyHomogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/SphericallyHomogeneous.lean) · 136 public theorems · 53 definitions · 1,451 lines

This module develops automorphisms of spherically homogeneous rooted trees determined by a level-indexed family of alphabets $X : \mathbb{N} \to \mathrm{Type}\;u$ (Grigorchuk 2000; Nekrashevych 2005), their level-shifted permutation wreath product recursion, vertex and prefix sections, level stabilizers, and bridges to regular rooted tree automorphism groups `TreeAut`:

1. **Level-indexed words (`TreeAut.SphericalWord`) and prefixes (`TreeAut.SphericalPrefix`)**: Length, ending level, concatenation, prefix order `IsPrefix`, constant-alphabet equivalence `constEquiv`, and fixed-length prefixes with `Finite` and `Nonempty` instances.
2. **Automorphism group (`TreeAut.SphericalTreeAut`)**: Length- and prefix-preserving permutations `IsSphericalTreeAutPerm`, `sphericalTreeAutSubgroup`, `SphericalTreeAut X k` with `Group`, `EquivLike`, `FunLike`, `MulAction`, `Nontrivial`, and witness `not_isSphericalTreeAutPerm_swap_nil_singleton`.
3. **Wreath recursion, sections, and stabilizers**: `levelHom`, `firstLevelPerm`, `firstLevelHom`, `restrictLetter`, `wreathMk`, `rootedAut`, `rootedAutHom`, `wreathMulEquiv`, `levelStabilizer`, `levelStabilizerOneMulEquiv`, `restrictLetterHom`, `restrict`, and cast-free `restrictPrefix`.
4. **Bridges to `TreeAut`**: `constMulEquiv`, `congrMulEquiv`, `shiftMulEquiv`, and `blockHom` with `blockHom_injective` and `isSelfSimilar_map_blockHom`.

**Main declarations**

- `TreeAut.SphericalWord`, `TreeAut.SphericalPrefix`, `TreeAut.IsSphericalTreeAutPerm`, `TreeAut.sphericalTreeAutSubgroup`, `TreeAut.SphericalTreeAut`
- `TreeAut.SphericalTreeAut.firstLevelPerm`, `TreeAut.SphericalTreeAut.restrictLetter`, `TreeAut.SphericalTreeAut.wreathMk`, `TreeAut.SphericalTreeAut.rootedAut`, `TreeAut.SphericalTreeAut.wreathMulEquiv`, `TreeAut.SphericalTreeAut.levelHom`, `TreeAut.SphericalTreeAut.levelStabilizer`, `TreeAut.SphericalTreeAut.levelStabilizerOneMulEquiv`, `TreeAut.SphericalTreeAut.restrictLetterHom`, `TreeAut.SphericalTreeAut.restrict`, `TreeAut.SphericalTreeAut.restrictPrefix`
- `TreeAut.SphericalTreeAut.constMulEquiv`, `TreeAut.SphericalTreeAut.congrMulEquiv`, `TreeAut.SphericalTreeAut.shiftMulEquiv`, `TreeAut.SphericalTreeAut.blockHom`, `TreeAut.SphericalTreeAut.blockHom_injective`, `TreeAut.SphericalTreeAut.isSelfSimilar_map_blockHom`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*; [Grigorchuk 2000](https://doi.org/10.1007/978-1-4612-1380-2_4), *Just Infinite Branch Groups*


### Spherically Homogeneous Rooted Trees, Vertex Sections, and Wreath Recursion

`PaperLib.GroupTheory.GroupAction.RootedTree.SphericallyHomogeneous.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/SphericallyHomogeneous/Basic.lean) · 123 public theorems · 39 definitions · 1,169 lines

This module develops spherically homogeneous rooted trees $\mathcal{T}_X = \bigsqcup_{n \ge 0} \prod_{i < n} X_i$ over a level-indexed alphabet sequence $X : \mathbb{N} \to \mathrm{Type}^*$, their rooted automorphism groups `SeqTreeAut X`, vertex sections, shift and relabeling isomorphisms, and the first-level permutational wreath decomposition:

1. **Level shifts, finite level words, and tree words**: `SeqTreeShift`, `LevelWord`, and `SeqTreeWord` with `nil`, `cons`, `snoc`, `append`, `take`, `takeLevel`, `drop`, the prefix partial order `SeqTreeWord.IsPrefix` (`≤_pref`), and canonical equivalences `seqTreeWordEquivList` and `seqTreeWordEquivSphericallySymmetricVertex` (with adjacency correspondence to `SimpleGraph.sphericallySymmetricTree`).
2. **Automorphism groups, level actions, and vertex sections**: `IsSeqTreeAutPerm`, `seqTreeAutSubgroup`, and `SeqTreeAut X` with `Group`, `EquivLike`, `MulAction` on `SeqTreeWord X` and `LevelWord X n`, `levelHom`, `firstLevelPerm`, `firstLevelHom`, vertex sections `SeqTreeAut.restrict`, and single-letter sections `SeqTreeAut.restrictLetter` satisfying the section cocycle laws.
3. **Relabeling, shift isomorphisms, `TreeAut` specialization, and wreath recursion**: `SeqTreeAut.relabelMulEquiv`, `SeqTreeAut.shiftZeroMulEquiv`, `SeqTreeAut.shiftAddMulEquiv` (giving `SeqTreeAut.restrict_append`), `seqTreeAutEquivTreeAut`, `SeqTreeAut.wreathMk`, `SeqTreeAut.instNontrivial`, `SeqTreeAut.wreathMulEquiv`, and `exists_ne_one_isSeqTreeAutPerm`.

**Main declarations**

- `SeqTreeShift`, `LevelWord`, `LevelWord.singletonEquiv`, `LevelWord.append`, `SeqTreeWord`, `SeqTreeWord.nil`, `SeqTreeWord.cons`, `SeqTreeWord.snoc`, `SeqTreeWord.append`, `SeqTreeWord.take`, `SeqTreeWord.drop`, `SeqTreeWord.IsPrefix`
- `seqTreeWordEquivList`, `seqTreeWordEquivSphericallySymmetricVertex`, `sphericallySymmetricTree_adj_seqTreeWordEquiv_iff`
- `IsSeqTreeAutPerm`, `seqTreeAutSubgroup`, `SeqTreeAut`, `SeqTreeAut.levelHom`, `SeqTreeAut.firstLevelPerm`, `SeqTreeAut.firstLevelHom`, `SeqTreeAut.restrict`, `SeqTreeAut.restrictLetter`
- `SeqTreeAut.relabelMulEquiv`, `SeqTreeAut.shiftZeroMulEquiv`, `SeqTreeAut.shiftAddMulEquiv`, `SeqTreeAut.restrict_append`, `seqTreeAutEquivTreeAut`, `SeqTreeAut.wreathMk`, `SeqTreeAut.instNontrivial`, `SeqTreeAut.wreathMulEquiv`, `exists_ne_one_isSeqTreeAutPerm`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*; [Grigorchuk 2000](https://doi.org/10.1007/978-1-4612-1380-2_4), *Just Infinite Branch Groups*


### Boundary Space and Group of Germs of Spherically Homogeneous Rooted Trees

`PaperLib.GroupTheory.GroupAction.RootedTree.SphericallyHomogeneous.Boundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/SphericallyHomogeneous/Boundary.lean) · 33 public theorems · 10 definitions · 636 lines

This module develops the boundary space $\partial \mathcal{T}_X = \prod_{n \in \mathbb{N}} X_n$ of infinite rays in a spherically homogeneous rooted tree $\mathcal{T}_X$, its product topology from discrete coordinate spaces, its clopen cylinder neighborhood basis, the continuous action of `SeqTreeAut X`, and the exact vertex-section criterion for trivial germs, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Boundary rays, prefixes, shifts, and concatenation (`SeqTreeBoundary`)**: `SeqTreeBoundary X := ∀ n : ℕ, X n` equipped with the product topology of discrete coordinate spaces (`instTopologicalSpace`, `T2Space`, `@[ext] ext`), length-`n` prefixes `takeLevel`, tail shifts `shift`, and concatenation `append` with `@[simp, grind =]` laws.
2. **Cylinder sets and neighborhood basis**: `SeqTreeBoundary.cylinder` with `mem_cylinder_iff`, `mem_cylinder_takeLevel`, `cylinder_eq_range_append`, `isOpen_cylinder`, `isClosed_cylinder`, `isClopen_cylinder`, and `nhds_hasBasis_cylinder`.
3. **Continuous action of `SeqTreeAut X` and germ characterization**: `MulAction (SeqTreeAut X) (SeqTreeBoundary X)`, `takeLevel_smul`, `smul_append`, `ContinuousConstSMul (SeqTreeAut X) (SeqTreeBoundary X)`, `stabilizer_boundary_iff_forall_takeLevel`, and the vertex-section germ criterion `germ_mk_eq_one_iff_exists_restrict_eq_one`: an element `g` stabilizing `ω` has trivial germ at `ω` iff `(g : SeqTreeAut X).restrict (ω.takeLevel n) = 1` for some `n : ℕ`.
4. **Concrete witnesses on `fun n ↦ Fin (n + 2)`**: Nontrivial boundary rays (`SeqTreeBoundary.instNontrivial`), a nontrivial automorphism stabilizing `growingFinZeroRay` with trivial germ (`growingFinOffZeroRootedSwap`), and a nontrivial automorphism stabilizing `growingFinZeroRay` with nontrivial germ (`growingFinOffZeroDiagonalSwap`), witnessing `Nontrivial (MulAction.Germ (SeqTreeAut (fun n ↦ Fin (n + 2))) growingFinZeroRay)`.

**Main definitions**

- `SeqTreeBoundary`, `SeqTreeBoundary.instTopologicalSpace`, `SeqTreeBoundary.takeLevel`, `SeqTreeBoundary.shift`, `SeqTreeBoundary.append`, `SeqTreeBoundary.cylinder`, `SeqTreeBoundary.instMulAction`: boundary space of infinite rays, product topology of discrete level alphabets, prefix truncation, tail shift, concatenation, cylinder sets, and automorphism group action.
- `SeqTreeBoundary.growingFinZeroRay`, `SeqTreeBoundary.offZeroSwapFun`, `SeqTreeBoundary.growingFinOffZeroRootedSwap`, `SeqTreeBoundary.growingFinOffZeroDiagonalSwap`: concrete non-degeneracy witnesses on the growing-alphabet tree `fun n ↦ Fin (n + 2)`.

**Main results**

- `SeqTreeBoundary.ext`, `SeqTreeBoundary.instT2Space`, `SeqTreeBoundary.append_right_injective`: extensionality, Hausdorff separation, and left cancellation for boundary concatenation.
- `SeqTreeBoundary.cylinder_eq_range_append`, `SeqTreeBoundary.isOpen_cylinder`, `SeqTreeBoundary.isClosed_cylinder`, `SeqTreeBoundary.isClopen_cylinder`, `SeqTreeBoundary.nhds_hasBasis_cylinder`: clopenness and neighborhood-basis properties of cylinder sets.
- `SeqTreeBoundary.takeLevel_smul`, `SeqTreeBoundary.smul_append`, `SeqTreeBoundary.smul_mem_cylinder_iff`, `SeqTreeBoundary.preimage_smul_cylinder`, `SeqTreeBoundary.instContinuousConstSMul`, `SeqTreeBoundary.stabilizer_boundary_iff_forall_takeLevel`, `SeqTreeBoundary.germ_mk_seqTreeAut_eq_one_iff_exists_restrict_eq_one`, `SeqTreeBoundary.germ_mk_eq_one_iff_exists_restrict_eq_one`: equivariance, continuity, stabilizer characterization, and vertex-section characterization of trivial germs.
- `SeqTreeBoundary.instNontrivial`, `SeqTreeBoundary.growingFinOffZeroRootedSwap_stabilizes`, `SeqTreeBoundary.growingFinOffZeroRootedSwap_ne_one`, `SeqTreeBoundary.germ_mk_growingFinOffZeroRootedSwap_eq_one`, `SeqTreeBoundary.growingFinOffZeroDiagonalSwap_stabilizes`, `SeqTreeBoundary.germ_mk_growingFinOffZeroDiagonalSwap_ne_one`, `SeqTreeBoundary.instNontrivialGermGrowingFinZeroRay`: nontriviality of the boundary and separation between trivial and nontrivial germs at `growingFinZeroRay`.

**Sources**: Engelking 1989, *General topology*


### Vertex, Level, and Rigid Stabilizers, and Branch Subgroups of Spherically Homogeneous Trees

`PaperLib.GroupTheory.GroupAction.RootedTree.SphericallyHomogeneous.Branch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/SphericallyHomogeneous/Branch.lean) · 110 public theorems · 14 definitions · 1,359 lines

This module develops vertex stabilizers, level stabilizers, canonical rigid lifts, rigid vertex and level stabilizers, inductive level transitivity, and branch subgroups for spherically homogeneous rooted tree automorphism groups `SeqTreeAut X`, building on `PaperLib.GroupTheory.GroupAction.RootedTree.SphericallyHomogeneous.Truncated`:

1. **Vertex and level stabilizers (`SeqTreeAut.vertexStabilizer`, `SeqTreeAut.levelStabilizer`)**: $\mathrm{St}_G(v) = \{g \in G \mid g \cdot v = v\}$ with `vertexStabilizerRestrictHom` and conjugation equivariance; $\mathrm{St}_G(n) = G \cap \ker(\mathrm{res}_n)$, characterizations, normality, $\bigcap_n \mathrm{St}_G(n) = \bot$, $(k + m)$ section decomposition, and finite relative indices over levelwise finite alphabets.
2. **Canonical rigid lifts and rigid stabilizers**: `SeqTreeAut.rigidLift`, `rigidLiftLetter`, `SeqTreeAut.rigidVertexStabilizer`, `rigidVertexStabilizerMulEquiv : rigidVertexStabilizer G v ≃* rigidSectionSubgroup G v`, `SeqTreeAut.rigidLevelStabilizer`, and disjoint-subtree commutativity.
3. **Inductive level transitivity and branch subgroups**: `SeqTreeAut.vertexStabilizerSectionSubgroup`, `actsTransitivelyOnLevel_add_iff`, `actsTransitivelyOnLevel_succ_iff`, `isLevelTransitive_of_section`, `SeqTreeAut.IsBranchSubgroup`, infiniteness and non-commutativity, and positive/negative subgroup witnesses (`SeqTreeAut.isBranchSubgroup_top`, `SeqTreeAut.not_isBranchSubgroup_bot`).

**Main declarations**

- `SeqTreeAut.vertexStabilizer`, `SeqTreeAut.vertexStabilizerRestrictHom`, `SeqTreeAut.vertexStabilizer_apply_eq_map_conj`
- `SeqTreeAut.levelStabilizer`, `SeqTreeAut.mem_levelStabilizer_iff_forall_fst_le`, `SeqTreeAut.mem_levelStabilizer_iff_levelHom`, `SeqTreeAut.levelStabilizer_eq_iInf_vertexStabilizer`, `SeqTreeAut.iInf_levelStabilizer_eq_bot`, `SeqTreeAut.mem_levelStabilizer_top_add_iff`, `SeqTreeAut.relIndex_levelStabilizer_ne_zero`, `SeqTreeAut.relIndex_vertexStabilizer_ne_zero`
- `SeqTreeAut.rigidLift`, `SeqTreeAut.rigidLift_append`, `SeqTreeAut.rigidLift_nil`, `SeqTreeAut.rigidLiftLetter`, `SeqTreeAut.rigidLiftLetter_eq_wreathMk`, `SeqTreeAut.rigidVertexStabilizer`, `SeqTreeAut.mem_rigidVertexStabilizer_iff_restrict`, `SeqTreeAut.rigidVertexStabilizer_apply_eq_map_conj`, `SeqTreeAut.rigidSectionSubgroup`, `SeqTreeAut.rigidVertexStabilizerMulEquiv`, `SeqTreeAut.rigidLevelStabilizer`, `SeqTreeAut.commute_of_mem_rigidVertexStabilizer_of_incomparable`
- `SeqTreeAut.vertexStabilizerSectionSubgroup`, `SeqTreeAut.actsTransitivelyOnLevel_add_iff`, `SeqTreeAut.actsTransitivelyOnLevel_succ_iff`, `SeqTreeAut.isLevelTransitive_of_section`, `SeqTreeAut.IsBranchSubgroup`, `SeqTreeAut.IsBranchSubgroup.infinite`, `SeqTreeAut.IsBranchSubgroup.not_isMulCommutative`, `SeqTreeAut.isBranchSubgroup_top`, `SeqTreeAut.not_isBranchSubgroup_bot`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Grigorchuk 2000](https://doi.org/10.1007/978-1-4612-1380-2_4), *Just Infinite Branch Groups*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*


### Bridge Between `SeqTreeAut` Branch Subgroups and `PaperLib.Group.IsBranchGroup`

`PaperLib.GroupTheory.GroupAction.RootedTree.SphericallyHomogeneous.HomogeneousBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/SphericallyHomogeneous/HomogeneousBridge.lean) · 20 public theorems · 7 definitions · 391 lines

This module connects spherically homogeneous rooted tree automorphisms `SeqTreeAut X` over levelwise finite alphabets $X : \mathbb{N} \to \mathrm{Type}^*$ to the canonical homogeneous degree-sequence rooted tree `PaperLib.HomogeneousTree.Aut (fun n ↦ Nat.card (X n))` and the canonical abstract branch-group class `PaperLib.Group.IsBranchGroup`.

**Main definitions**

- `PaperLib.SeqTreeWord.toHomogeneousVertex`, `PaperLib.LevelWord.toHomogeneousLevelVertex`: canonical bijections identifying finite-alphabet sequence-tree words and level words with `PaperLib.HomogeneousTree.Vertex` and `PaperLib.HomogeneousTree.LevelVertex`.
- `PaperLib.SeqTreeAut.toHomogeneousAutFinEquiv`, `PaperLib.SeqTreeAut.vertexFinEquiv`, `PaperLib.SeqTreeAut.levelVertexFinEquiv`, `PaperLib.SeqTreeAut.toHomogeneousAutEquiv`, `PaperLib.SeqTreeAut.toHomogeneousAut`: canonical automorphism group isomorphisms and embeddings into `PaperLib.HomogeneousTree.Aut`.

**Main results**

- `PaperLib.SeqTreeAut.isLevelTransitive_iff_isSphericallyTransitive`, `PaperLib.SeqTreeAut.subgroupOf_rigidVertexStabilizer_eq`, `PaperLib.SeqTreeAut.subgroupOf_rigidLevelStabilizer_le`: correspondence of level/spherical transitivity and rigid stabilizers across the bridge.
- `PaperLib.SeqTreeAut.IsBranchSubgroup.isBranchGroup`, `PaperLib.Group.IsBranchGroup.of_mulEquiv_seqBranchSubgroup`, `PaperLib.SeqTreeAut.isBranchGroup_top`, `PaperLib.SeqTreeAut.growingFin_isBranchGroup`: transfer of branch subgroups and full automorphism groups to `PaperLib.Group.IsBranchGroup`.

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*; [Grigorchuk 2000](https://doi.org/10.1007/978-1-4612-1380-2_4), *Just Infinite Branch Groups*


### Rooted, Truncated, Finitary, and Spherically Transitive Automorphisms of `SeqTreeAut`

`PaperLib.GroupTheory.GroupAction.RootedTree.SphericallyHomogeneous.Truncated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/RootedTree/SphericallyHomogeneous/Truncated.lean) · 50 public theorems · 18 definitions · 602 lines

This module develops rooted automorphisms, finite-depth truncated automorphisms, finitary automorphisms, and spherical transitivity for `SeqTreeAut X`, building on `PaperLib.GroupTheory.GroupAction.RootedTree.SphericallyHomogeneous.Basic`:

1. **Rooted and finite-depth truncated automorphisms**: The injective rooted-automorphism embedding `SeqTreeAut.rootedAut`, finite-depth truncated automorphisms `SeqTruncatedTreeAut X n` with `SeqTruncatedTreeAut.bottomHom_injective`, `SeqTreeAut.truncHom`, `SeqTreeAut.finitaryAut`, `SeqTreeAut.finitaryTrunc`, and the canonical isomorphism `SeqTruncatedTreeAut.rangeLevelHomMulEquiv`.
2. **Finitary automorphisms and subgroup**: `SeqTreeAut.IsFinitary`, closure under `1`, `*`, `⁻¹`, and finitary conjugation, `SeqTreeAut.finitarySubgroup`, and finitarity of `finitaryAut`, `finitaryTrunc`, and `rootedAut`.
3. **Spherical transitivity and concrete witnesses on `fun n ↦ Fin (n + 2)`**: `SeqTreeAut.ActsTransitivelyOnLevel`, `SeqTreeAut.IsLevelTransitive`, spherical transitivity of `⊤`, non-transitivity of `⊥`, and nontrivial finitary (`growingFinRootedSwap`) and non-finitary (`growingFinDiagonalSwap`) automorphisms on `fun n ↦ Fin (n + 2)`.

**Main declarations**

- `SeqTreeAut.rootedAut`, `SeqTreeAut.rootedAut_injective`
- `IsSeqTruncatedTreeAut`, `seqTruncatedTreeAutSubgroup`, `SeqTruncatedTreeAut`, `SeqTruncatedTreeAut.levelHom`, `SeqTruncatedTreeAut.levelPerm`, `SeqTruncatedTreeAut.bottomHom`, `SeqTruncatedTreeAut.bottomHom_injective`, `SeqTreeAut.truncHom`, `SeqTreeAut.finitaryAut`, `SeqTreeAut.finitaryAut_injective`, `SeqTreeAut.truncHom_surjective`, `SeqTreeAut.finitaryTrunc`, `SeqTruncatedTreeAut.rangeLevelHomMulEquiv`
- `SeqTreeAut.IsFinitary`, `SeqTreeAut.finitarySubgroup`, `SeqTreeAut.isFinitary_finitaryAut`, `SeqTreeAut.isFinitary_finitaryTrunc`, `SeqTreeAut.isFinitary_rootedAut`
- `SeqTreeAut.ActsTransitivelyOnLevel`, `SeqTreeAut.IsLevelTransitive`, `SeqTreeAut.isLevelTransitive_top`, `SeqTreeAut.not_isLevelTransitive_bot`
- `SeqTreeAut.growingFinRootedSwap`, `SeqTreeAut.isFinitary_growingFinRootedSwap`, `SeqTreeAut.growingFinDiagonalSwap`, `SeqTreeAut.not_isFinitary_growingFinDiagonalSwap`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Bartholdi, Grigorchuk & Šunić 2003](https://doi.org/10.1016/s1570-7954(03)80078-5), *Branch groups*; [Bondarenko 2010](https://doi.org/10.1007/s00013-010-0169-2), *Finite generation of iterated wreath products*


### Sharply Transitive Subsets of Acting Groups

`PaperLib.GroupTheory.GroupAction.SharplyTransitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/SharplyTransitive.lean) · 56 public theorems · 5 definitions · 869 lines

This module develops the theory of sharply transitive (regular) subsets `S : Set G` of a group `G` acting on a type `X`:

1. **Unique-transporter predicate and basic cancellation**: `PaperLib.MulAction.IsSharplyTransitive X S`, the equivalence `PaperLib.MulAction.isSharplyTransitive_iff`, existence and uniqueness of transporters, cancellation on `S`, and fixed-point-freeness of nontrivial elements when `(1 : G) ∈ S`.
2. **Orbit-map bijections and basepoint equivalences**: bijectivity of `fun g : S ↦ (g : G) • x` (`PaperLib.MulAction.isSharplyTransitive_iff_forall_bijective`), the canonical basepoint bijection `PaperLib.MulAction.equivOfBasepoint : S ≃ X`, nonemptiness of `S` when `[Nonempty X]`, and the cardinality identity `Nat.card S = Nat.card X`.
3. **Comparison with simply transitive actions and subgroups**: identification with `MulAction.IsSimplyTransitive G X` when `S = Set.univ` and `MulAction.IsSimplyTransitive H X` when `S = (H : Set G)`, the finite multiplicative-closure subgroup criterion `PaperLib.MulAction.exists_subgroup_eq_of_mul_closed_of_finite`, and unconditional multiplicative-closure subgroup characterization for sharply transitive subsets on nonempty types.
4. **Transformations and coset reduction**: invariance of `IsSharplyTransitive` under inversion `Inv.inv '' S`, left translation `(a * ·) '' S`, right translation `(· * a) '' S`, and conjugation `(fun g ↦ a * g * a⁻¹) '' S`, together with left- and right-coset characterizations and conditional reduction to cosets of simply transitive subgroups.
5. **Latin square correspondence and separation examples**: bijection between sharply transitive subsets of `Equiv.Perm α` and row-permutation sets of `LatinSquare α` (`PaperLib.LatinSquare.rowEquiv_injective`, `PaperLib.LatinSquare.isSharplyTransitive_range_rowEquiv`, `PaperLib.MulAction.IsSharplyTransitive.exists_latinSquare_range_rowEquiv`, and normalized uniqueness), a `Fin 3` coset example `PaperLib.MulAction.permFinThreeCosetWitness` of `alternatingGroup (Fin 3)`, and an explicit normalized `Fin 5` Latin square example `PaperLib.MulAction.permFinFiveNonSubgroupWitness` showing that `(1 : Equiv.Perm (Fin 5)) ∈ S` does not force `S` to be a subgroup.

**Main declarations**

- `PaperLib.MulAction.IsSharplyTransitive`, `PaperLib.MulAction.isSharplyTransitive_def`, `PaperLib.MulAction.isSharplyTransitive_iff`, `PaperLib.MulAction.IsSharplyTransitive.existsUnique`, `PaperLib.MulAction.IsSharplyTransitive.exists_mem_smul_eq`, `PaperLib.MulAction.IsSharplyTransitive.eq_of_mem_of_smul_eq`, `PaperLib.MulAction.IsSharplyTransitive.eq_self_of_smul_eq`, `PaperLib.MulAction.IsSharplyTransitive.eq_one_of_mem_of_smul_eq_self`, `PaperLib.MulAction.IsSharplyTransitive.smul_ne_self_of_one_mem`.
- `PaperLib.MulAction.IsSharplyTransitive.smul_injective`, `PaperLib.MulAction.IsSharplyTransitive.smul_surjective`, `PaperLib.MulAction.IsSharplyTransitive.smul_bijective`, `PaperLib.MulAction.isSharplyTransitive_iff_forall_bijective`, `PaperLib.MulAction.equivOfBasepoint`, `PaperLib.MulAction.equivOfBasepoint_apply`, `PaperLib.MulAction.equivOfBasepoint_symm_smul`, `PaperLib.MulAction.equivOfBasepoint_symm_apply_smul`, `PaperLib.MulAction.equivOfBasepoint_symm_eq_iff`, `PaperLib.MulAction.IsSharplyTransitive.nonempty_of_nonempty`, `PaperLib.MulAction.IsSharplyTransitive.natCard_eq`.
- `PaperLib.MulAction.isSharplyTransitive_univ_iff`, `PaperLib.MulAction.isSharplyTransitive_coe_subgroup_iff`, `PaperLib.MulAction.exists_subgroup_eq_of_mul_closed_of_finite`, `PaperLib.MulAction.IsSharplyTransitive.exists_subgroup_eq_of_mul_closed`.
- `PaperLib.MulAction.isSharplyTransitive_inv_image_iff`, `PaperLib.MulAction.IsSharplyTransitive.inv_image`, `PaperLib.MulAction.isSharplyTransitive_image_mul_left_iff`, `PaperLib.MulAction.IsSharplyTransitive.image_mul_left`, `PaperLib.MulAction.isSharplyTransitive_image_mul_right_iff`, `PaperLib.MulAction.IsSharplyTransitive.image_mul_right`, `PaperLib.MulAction.isSharplyTransitive_image_conj_iff`, `PaperLib.MulAction.IsSharplyTransitive.image_conj`, `PaperLib.MulAction.exists_leftCoset_subgroup_iff`, `PaperLib.MulAction.exists_rightCoset_subgroup_iff`, `PaperLib.MulAction.exists_leftCoset_subgroup_of_mem`, `PaperLib.MulAction.exists_rightCoset_subgroup_of_mem`, `PaperLib.MulAction.exists_leftCoset_and_rightCoset_subgroup`.
- `PaperLib.LatinSquare.rowEquiv_injective`, `PaperLib.LatinSquare.isSharplyTransitive_range_rowEquiv`, `PaperLib.LatinSquare.one_mem_range_rowEquiv_of_isReducedAt`, `PaperLib.LatinSquare.eq_of_isReducedAt_of_range_rowEquiv_eq`, `PaperLib.MulAction.IsSharplyTransitive.latinSquareOfBasepoint`, `PaperLib.MulAction.IsSharplyTransitive.exists_latinSquare_range_rowEquiv`, `PaperLib.MulAction.IsSharplyTransitive.existsUnique_latinSquare_isReducedAt`.
- `PaperLib.MulAction.permFinThreeCosetWitness`, `PaperLib.MulAction.finFiveNonSubgroupTable`, `PaperLib.MulAction.isLatinRectangle_finFiveNonSubgroupTable`, `PaperLib.MulAction.finFiveNonSubgroupSquare`, `PaperLib.MulAction.permFinFiveNonSubgroupWitness`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of transporters, cancellation, cardinality, coset, and Latin-square properties of sharply transitive subsets. (57 declarations; Dixon & Mortimer 1996; Keedwell & Dénes 2015)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Cameron 1999](https://doi.org/10.1017/cbo9780511623677), *Permutation Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*


### Subgroup Transporters, Weyl Group Actions, Homogeneous Fixed Points, and Burnside Restriction

`PaperLib.GroupTheory.GroupAction.Transporter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/Transporter.lean) · 62 public theorems · 11 definitions · 920 lines

Develops subgroup transporters $N(L, H) = \{g \in G \mid g L g^{-1} \le H\}$, commuting normalizer actions, Weyl group actions on fixed-point and exact-isotropy strata, homogeneous fixed-point bijections and homeomorphisms $(G/H)^L \simeq_t H \backslash N(L, H)$, the subconjugate-count bridge $|N_G(H) \backslash N(L, H)| = n(L, H)$, double-coset partitions of $N(L, H)$, pullback actions along group homomorphisms, and Burnside ring restriction `BurnsideRing.restrictHom`.

**Public declarations** (extracted from source; the module docstring lists none)

`transporter`, `transporter_nonempty_iff_isSubconjugate`, `transporter_self_eq_normalizer`, `transporterRightInvMulAction`, `transporterRightInvSMulCommClass`, `orbitTypeSet`, `exactIsotropyQuotientEquivOrbitTypeQuotient`, `orbitTypeQuotientEquivOrbitFiber`, `card_orbitTypeQuotient_eq_orbitCount`, `card_exactIsotropyQuotient_eq_orbitCount`, `card_orbitTypeQuotient_eq_card_exactIsotropyQuotient`, `fixedPointsQuotientEquivTransporterQuotient`, `isEquivariant_fixedPointsQuotientEquivTransporterQuotient`, `fixedPointsQuotientHomeomorphTransporterQuotient`, `transporterNormalizerQuotientEquiv`, `card_transporterNormalizerQuotient_eq_subconjugateCount`, `transporterDoubleCosetQuotient`, `transporter_eq_iUnion_doubleCoset`, `pairwise_disjoint_transporter_doubleCoset`, `finite_transporterDoubleCosetQuotient_of_finite`, `finite_transporterNormalizerQuotient_of_subconjugateCount_pos`, `exists_finite_doubleCoset_partition_transporter`, `exists_finite_doubleCoset_partition_transporter_of_le`, `stabilizer_compHom`, `stabilizer_compHom_quotient`, `fixedPointsSet_compHom`, `map`, `restrictHom`, `mark_restrictHom`, `mark_restrictHom_orbitType`, `restrictHom_eq_ofMarks`, `restrictHom_ofMulAction`, `restrictHom_basis`, `restrictHom_id`, `restrictHom_comp`, `coeff_restrictHom_basis`, `coeff_restrictHom_basis_eq_exactIsotropy`, `restrictHom_basis_eq_sum`, `transporter_and_subconjugateCount_perm_fin3`, `restrictHom_alternatingGroup_perm_fin3` …

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*


### Finite Truncated Rooted Tree Automorphisms and Iterated Wreath Products

`PaperLib.GroupTheory.GroupAction.TruncatedTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/TruncatedTree.lean) · 89 public theorems · 22 definitions · 955 lines

This module develops automorphisms of finite-depth truncated regular rooted trees $X^{[d]} = \bigsqcup_{k=0}^d X^k$ over an alphabet $X$ and their iterated permutation wreath product decomposition, building on `PaperLib.GroupTheory.GroupAction.RootedTree.Basic` and Layer 2 permutation wreath products (`TauCeti.WreathProduct`):

1. **Finite-depth truncated rooted tree automorphisms (`TruncatedTreeAut X d`)**: Prefix-preserving families of level permutations up to depth $d$ (`IsTruncatedTreeAut`), the group `TruncatedTreeAut X d`, level evaluation homomorphisms `levelHom` and `bottomHom` (with `bottomHom_injective`), depth-$0$ uniqueness (`instUniqueZero`), and the depth-$1$ group isomorphism `depthOneMulEquiv : TruncatedTreeAut X 1 ≃* Equiv.Perm X`.
2. **Truncation, trivial extension, and transition homomorphisms**: The depth-$d$ truncation homomorphism `TreeAut.truncHom`, its trivial-extension right inverse `TruncatedTreeAut.extendHom` (`TreeAut.truncHom_extendHom`, `TreeAut.truncHom_surjective`, `TruncatedTreeAut.extendHom_injective`), and surjective transition homomorphisms `TruncatedTreeAut.castLE` and `TruncatedTreeAut.castSucc`.
3. **Truncated sections, iterated wreath products, and finite-alphabet cardinalities**: Truncated vertex sections `TruncatedTreeAut.restrict` and single-letter sections `TruncatedTreeAut.restrictLetter`, the iterated wreath product isomorphism `TruncatedTreeAut.wreathMulEquiv : TruncatedTreeAut X (d + 1) ≃* TauCeti.WreathProduct (TruncatedTreeAut X d) X`, compatibility `TruncatedTreeAut.wreathMulEquiv_truncHom` with `TreeAut.wreathMulEquiv`, and cardinality formulas `card_zero`, `card_one_eq_card_perm`, `card_one`, and `card_succ`.

**Main declarations**

- `IsTruncatedTreeAut`, `isTruncatedTreeAut_one`, `not_isTruncatedTreeAut_swap_fin2`, `TruncatedTreeAut.exists_ne_one_isTruncatedTreeAut`, `truncatedTreeAutSubgroup`, `TruncatedTreeAut`
- `TruncatedTreeAut.levelHom`, `TruncatedTreeAut.levelPerm`, `TruncatedTreeAut.bottomHom`, `TruncatedTreeAut.bottomHom_injective`, `TruncatedTreeAut.firstLevelPerm`, `TruncatedTreeAut.firstLevelHom`, `TruncatedTreeAut.instUniqueZero`, `TruncatedTreeAut.depthOneMulEquiv`, `TruncatedTreeAut.instNontrivial`
- `TreeAut.truncHom`, `TruncatedTreeAut.extendHom`, `TreeAut.truncHom_extendHom`, `TreeAut.truncHom_surjective`, `TruncatedTreeAut.extendHom_injective`, `TruncatedTreeAut.castLE`, `TruncatedTreeAut.castSucc`, `TruncatedTreeAut.castLE_truncHom`, `TruncatedTreeAut.castLE_surjective`
- `TruncatedTreeAut.restrict`, `TruncatedTreeAut.restrictLetter`, `TruncatedTreeAut.wreathMk`, `TruncatedTreeAut.wreathMulEquiv`, `TruncatedTreeAut.wreathMulEquiv_truncHom`, `TruncatedTreeAut.card_zero`, `TruncatedTreeAut.card_one_eq_card_perm`, `TruncatedTreeAut.card_one`, `TruncatedTreeAut.card_succ`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Bondarenko 2010](https://doi.org/10.1007/s00013-010-0169-2), *Finite generation of iterated wreath products*


### Twin Commuting Actions on Simply Transitive Torsors

`PaperLib.GroupTheory.GroupAction.TwinAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/TwinAction.lean) · 45 public theorems · 6 definitions · 612 lines

This module develops the general theory of commuting left and right simply transitive group actions (bi-torsors) over Mathlib's `MulAction G X`, `MulOpposite` (`MulAction Gᵐᵒᵖ X` for right actions), `SMulCommClass G Gᵐᵒᵖ X`, `FaithfulSMul`, and `MulAction.IsSimplyTransitive`:

1. **Right-action bridge on `Gᵐᵒᵖ`**: constructing `MulAction Gᵐᵒᵖ X` from a right action law `act : X → G → X` (`PaperLib.MulAction.ofRightAct`), characterizing simple transitivity via unique right transporters (`PaperLib.MulAction.isSimplyTransitive_op_iff_existsUnique`, `PaperLib.MulAction.isSimplyTransitive_ofRightAct_iff`), establishing simple transitivity of right regular multiplication and faithfulness on nonempty torsors, and building the basepoint orbit bijection `PaperLib.MulAction.rightOrbitEquiv : G ≃ X` (`g ↦ MulOpposite.op g • x₀`).
2. **Canonical twin left action**: for any simply transitive right `G`-torsor `X` and basepoint `x₀ : X`, defining `PaperLib.MulAction.twinLeftAct G x₀` and `PaperLib.MulAction.twinLeftMulAction G x₀ : MulAction G X`, proving simple transitivity, faithfulness, right-commutation (`SMulCommClass G Gᵐᵒᵖ X`), and exact uniqueness (`PaperLib.MulAction.eq_twinLeftAct_of_comm`, `PaperLib.MulAction.existsUnique_leftMulAction_comm_right`).
3. **Dual canonical twin right action**: for any simply transitive left `G`-torsor `X` and basepoint `x₀ : X`, defining `PaperLib.MulAction.twinRightAct G x₀` and `PaperLib.MulAction.twinRightMulAction G x₀ : MulAction Gᵐᵒᵖ X`, proving simple transitivity, faithfulness, left-commutation, uniqueness, and mutual inversion with the twin left construction.
4. **Same-side conjugation obstruction**: proving that shifting the basepoint `x₀` to `MulOpposite.op b • x₀` conjugates the twin left action by `b` (`PaperLib.MulAction.twinLeftAct_op_smul_base`), hence agrees at `a : G` if and only if `Commute b a`, and collapses completely for `CommGroup G` (with private separation and collapse witnesses on `Equiv.Perm (Fin 3)` and `Multiplicative (ZMod 2)`).

**Main declarations**

- `PaperLib.MulAction.ofRightAct`, `PaperLib.MulAction.ofRightAct_smul`, `PaperLib.MulAction.instIsCancelSMulOppositeSelf`, `PaperLib.MulAction.instIsSimplyTransitiveOppositeSelf`, `PaperLib.MulAction.faithfulSMul_of_isCancelSMul`, `PaperLib.MulAction.isSimplyTransitive_op_iff_existsUnique`, `PaperLib.MulAction.isSimplyTransitive_ofRightAct_iff`, `PaperLib.MulAction.rightOrbitEquiv`.
- `PaperLib.MulAction.twinLeftAct`, `PaperLib.MulAction.twinLeftMulAction`, `PaperLib.MulAction.isSimplyTransitive_twinLeftMulAction`, `PaperLib.MulAction.faithfulSMul_twinLeftMulAction`, `PaperLib.MulAction.twinLeftAct_comm_right`, `PaperLib.MulAction.smulCommClass_twinLeftMulAction`, `PaperLib.MulAction.eq_twinLeftAct_of_comm`, `PaperLib.MulAction.existsUnique_leftMulAction_comm_right`.
- `PaperLib.MulAction.twinRightAct`, `PaperLib.MulAction.twinRightMulAction`, `PaperLib.MulAction.isSimplyTransitive_twinRightMulAction`, `PaperLib.MulAction.faithfulSMul_twinRightMulAction`, `PaperLib.MulAction.twinRightAct_comm_left`, `PaperLib.MulAction.smulCommClass_twinRightMulAction`, `PaperLib.MulAction.eq_twinRightAct_of_comm`, `PaperLib.MulAction.existsUnique_rightMulAction_comm_left`, `PaperLib.MulAction.twinRightMulAction_twinLeftMulAction`, `PaperLib.MulAction.twinLeftMulAction_twinRightMulAction`.
- `PaperLib.MulAction.twinLeftAct_op_smul_base`, `PaperLib.MulAction.twinLeftAct_op_smul_base_eq_iff`, `PaperLib.MulAction.twinLeftAct_op_smul_base_ne_iff`, `PaperLib.MulAction.twinLeftAct_eq_op_smul_of_commGroup`, `PaperLib.MulAction.twinLeftAct_base_eq_of_commGroup`.

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Cameron 1999](https://doi.org/10.1017/cbo9780511623677), *Permutation Groups*; [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Breen 2007](https://doi.org/10.1007/978-0-8176-4574-8_10), *Bitorseurs et Cohomologie Non Abélienne*


### 2-Crossed Modules of Groups and Conduché's Induced Crossed Module

`PaperLib.GroupTheory.GroupAction.TwoCrossedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/TwoCrossedModule.lean) · 91 public theorems · 23 definitions · 1,165 lines

This module develops the foundational algebraic theory of **2-crossed modules** of groups, introduced by Daniel Conduché (1984) as length-two algebraic models for pointed connected homotopy $3$-types and Moore complexes of simplicial groups truncated in degree $2$:

- **Conduché's 2-crossed modules** (`PaperLib.IsTwoCrossedModule`): `Prop`-valued typeclass on a length-two group complex $L \xrightarrow{\beta} H \xrightarrow{\alpha} G$ with `MulDistribMulAction G L`, `MulDistribMulAction G H`, and Peiffer lifting `peifferLift : H → H → L` lifting `peifferComm α` and group commutators subject to Conduché's left and right multiplicative laws and the symmetry-action law (2CM4) `peifferLift (β l) h * peifferLift h (β l) = l * (α h • l)⁻¹`.
- **Conduché's induced crossed module** (`PaperLib.twoCrossedInducedSMul`, `PaperLib.TwoCrossedTop`, `PaperLib.twoCrossedTopBdy`, `PaperLib.TwoCrossedTop.instIsCrossedModuleBdy`): the twisted $H$-action $h \cdot' \ell = \ell\,\{\beta(\ell)^{-1}, h\}$ on $L$, proved directly from the 2-crossed module axioms to satisfy all multiplicative action, boundary conjugation, and Peiffer laws, together with the right-hand lifting formulas `PaperLib.peifferLift_β_right` and `PaperLib.peifferLift_β_inv_right`.
- **Morphisms, equivalences, and homotopy invariants** (`PaperLib.TwoCrossedModuleHom`, `PaperLib.TwoCrossedModuleEquiv`, `PaperLib.IsTwoCrossedModule.ker_β_le_center`, `PaperLib.IsTwoCrossedModule.commGroupKer`, `PaperLib.IsTwoCrossedModule.α_smul_of_mem_ker_β`, `PaperLib.IsTwoCrossedModule.peifferSubgroup_le_range_β`, `PaperLib.IsTwoCrossedModule.PiTwo`, `PaperLib.IsTwoCrossedModule.instCommGroupPiTwo`, `PaperLib.isTwoCrossedModule_peifferLift_one_iff`): equivariant morphisms and equivalences, centrality, commutativity, and $\mathrm{im}(\alpha)$-triviality of $\pi_3 = \ker(\beta) \le Z(L)$, normality of $\mathrm{im}(\beta)$ and $\mathrm{im}(\alpha)$, commutativity of $\pi_2 = \ker(\alpha) / \mathrm{im}(\beta)$, and characterization of trivial Peiffer liftings.
- **Canonical families and separation witnesses**: trivial-top inclusion of crossed modules (`PaperLib.IsCrossedModule.instIsTwoCrossedModulePUnit`, `PaperLib.isTwoCrossedModule_punit_iff`), adjoint commutator 2-crossed modules (`PaperLib.Group.isTwoCrossedModule_id_one_commutator`) separated on $S_3$, and discrete matrix Heisenberg 2-crossed modules (`PaperLib.IsTwoCrossedModule.instIsTwoCrossedModuleHeisenberg`) over `Group.MatrixHeisenbergGroup 1 R` proving over $\mathbb{Z}$ that `PaperLib.IsTwoCrossedModule.heisenbergPeifferLift ≠ 1` even when `(H, G)` is already a crossed module.

**Main declarations**

- `PaperLib.IsTwoCrossedModule`, `PaperLib.isTwoCrossedModule_iff`, `PaperLib.TwoCrossedModuleHom`, `PaperLib.TwoCrossedModuleEquiv`.
- `PaperLib.twoCrossedInducedSMul`, `PaperLib.peifferLift_β_right`, `PaperLib.peifferLift_β_inv_right`, `PaperLib.TwoCrossedTop`, `PaperLib.TwoCrossedTop.mulEquiv`, `PaperLib.twoCrossedTopBdy`, `PaperLib.TwoCrossedTop.instMulDistribMulAction`, `PaperLib.TwoCrossedTop.instIsCrossedModuleBdy`.
- `PaperLib.IsTwoCrossedModule.ker_β_le_center`, `PaperLib.IsTwoCrossedModule.commGroupKer`, `PaperLib.IsTwoCrossedModule.α_smul_of_mem_ker_β`, `PaperLib.IsTwoCrossedModule.range_α_smul_of_mem_ker_β`, `PaperLib.IsTwoCrossedModule.range_β_le_ker_α`, `PaperLib.IsTwoCrossedModule.range_α_normal`, `PaperLib.IsTwoCrossedModule.peifferSubgroup_le_range_β`, `PaperLib.IsTwoCrossedModule.isCrossedModule_of_β_eq_one`, `PaperLib.IsTwoCrossedModule.PiTwo`, `PaperLib.IsTwoCrossedModule.instCommGroupPiTwo`, `PaperLib.isTwoCrossedModule_peifferLift_one_iff`.
- `PaperLib.isTwoCrossedModule_punit_iff`, `PaperLib.IsCrossedModule.instIsTwoCrossedModulePUnit`, `PaperLib.Group.isTwoCrossedModule_id_one_commutator`, `PaperLib.exists_isTwoCrossedModule_not_isCrossedModule_perm_fin3`, `PaperLib.IsTwoCrossedModule.heisenbergProj`, `PaperLib.IsTwoCrossedModule.heisenbergPeifferLift`, `PaperLib.IsTwoCrossedModule.instIsTwoCrossedModuleHeisenberg`, `PaperLib.IsTwoCrossedModule.heisenbergPeifferLift_int_ne_one`, `PaperLib.exists_isCrossedModule_and_nontrivial_peifferLift_int`.

**Sources**: [Brown, Higgins & Sivera 2011](https://doi.org/10.4171/083), *Nonabelian Algebraic Topology*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Conduché 1984](https://doi.org/10.1016/0022-4049(84)90034-3), *Modules croisés généralisés de longueur 2*; [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09213-3), *Combinatorial homotopy. II*; [Brown & Spencer 1976](https://doi.org/10.1016/1385-7258(76)90068-8), *G-groupoids, crossed modules and the fundamental groupoid of a topological group*; [Porter 1987](https://doi.org/10.1017/s0013091500026766), *Extensions, crossed modules and internal categories in categories of groups with operations*


### Weighted Form of Burnside's Lemma

`PaperLib.GroupTheory.GroupAction.WeightedBurnside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/WeightedBurnside.lean) · 19 public theorems · 1 definitions · 439 lines

This module develops the weighted Cauchy–Frobenius–Burnside orbit-counting identity for a group `G` acting on a type `X` via `MulAction G X`. Given a weight function `w : X → M` that is constant along `G`-orbits (`∀ g x, w (g • x) = w x`), `MulAction.orbitWeight w hw` descends `w` to the orbit quotient `MulAction.orbitRel.Quotient G X`. Transporting the weight sum across Mathlib's incidence bijection `MulAction.sigmaFixedByEquivOrbitsProdGroup G X` between `Σ g : G, fixedBy X g` and `orbitRel.Quotient G X × G` yields the weighted Burnside formula at three natural algebraic levels:

1. **Additive-monoid scalar-multiplication and natural-number forms (`[AddCommMonoid M]`)**: Multiplying the orbit-weight sum by `|G|` equals the double sum of `w` over group elements `g : G` and their fixed points `fixedBy X g`, formulated for `finsum` (`Nat.card`), `Fintype` sums, `Finset.filter` fixed-point sums, and `ℕ`-valued weights.
2. **Commutative `ℚ`-algebra and characteristic-zero field forms**: When the weight codomain is a commutative `ℚ`-algebra (`[CommRing R] [Algebra ℚ R]`) or a field of characteristic zero (`[Field F] [CharZero F]`), `|G|` is invertible and the total orbit weight equals `|G|⁻¹` times the sum of fixed-point weights.
3. **Constant-weight specialization and concrete witnesses**: Setting `w = 1` recovers ordinary Burnside's lemma both in `ℕ` (`Nat.card`) and in any commutative `ℚ`-algebra. Concrete witnesses verify the weighted Burnside identity for the diagonal action of `Equiv.Perm (Fin 3)` on `Fin 3 × Fin 3` and show that orbit-invariance of `w` cannot be omitted (`Multiplicative (ZMod 2)` acting on `Fin 2` by swapping `0` and `1`).

**Main declarations**

- `MulAction.orbitWeight`, `MulAction.orbitWeight_def`, `MulAction.orbitWeight_mk`, `MulAction.orbitWeight_mk''`, `MulAction.orbitWeight_out`: descent of an orbit-invariant weight `w : X → M` to `orbitRel.Quotient G X` and its evaluation APIs.
- `MulAction.finsum_card_nsmul_sum_orbitWeight`, `MulAction.card_nsmul_sum_orbitWeight_eq_sum_sum_fixedBy`, `MulAction.card_nsmul_sum_orbitWeight_eq_sum_filter`, `MulAction.natCard_mul_finsum_orbitWeight_eq_finsum_fixedBy`, `MulAction.card_mul_sum_orbitWeight_eq_sum_sum_fixedBy`: additive-monoid and `ℕ`-valued weighted Burnside identities.
- `MulAction.finsum_orbitWeight_eq_inv_card_mul_sum_fixedBy`, `MulAction.sum_orbitWeight_eq_inv_card_mul_sum_fixedBy`, `MulAction.sum_orbitWeight_eq_inv_card_mul_sum_filter`: weighted Burnside identities over a commutative `ℚ`-algebra.
- `MulAction.finsum_orbitWeight_eq_div_card_mul_sum_fixedBy`, `MulAction.sum_orbitWeight_eq_div_card_mul_sum_fixedBy`, `MulAction.sum_orbitWeight_eq_div_card_mul_sum_filter`: weighted Burnside identities over a field of characteristic zero.
- `MulAction.natCard_orbitRel_quotient_mul_natCard_eq_sum_card_fixedBy`, `MulAction.card_orbitRel_quotient_eq_inv_card_mul_sum_card_fixedBy`: constant-weight `w = 1` specializations recovering ordinary Burnside's lemma.
- `MulAction.finsum_orbitWeight_perm_fin_three_prod`, `MulAction.exists_non_orbitInvariant_weight_zmod_two_fin_two`: concrete positive benchmark on `Equiv.Perm (Fin 3)` acting on `Fin 3 × Fin 3` and hypothesis-sharpness counterexample on `Multiplicative (ZMod 2)` acting on `Fin 2`.

**Sources**: [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Pólya 1937](https://doi.org/10.1007/bf02546665), *Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen*


### Wreath-Product Sign Homomorphisms, Iterated Even and Alternating Subgroups, and Block Hyperplanes

`PaperLib.GroupTheory.GroupAction.WreathSign.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/WreathSign/Basic.lean) · 71 public theorems · 19 definitions · 1,337 lines

This module develops the wreath-product sign homomorphism, recursively defined iterated alternating and even subgroups of finite-depth truncated regular rooted tree automorphisms `TruncatedTreeAut (Fin d) n`, their index/cardinality formulas, transition kernels, and the $\mathbb{F}_2$ block-hyperplane generation theorem used in iterated wreath-product inductions:

1. **First-level sign, wreath-product sign, and parity comparison**:
- `TruncatedTreeAut.firstLevelSign`: the root-level sign character $\mathrm{sgn}_1 : \mathrm{Aut}((\mathrm{Fin}\,d)^{[n+1]}) \to \{\pm 1\}$.
- `TruncatedTreeAut.wreathSignLevelTwo` and `TruncatedTreeAut.wreathSign`: the depth-$2$ wreath-product sign homomorphism $\mathrm{sgn}_2(g) = \mathrm{sgn}_1(g) \prod_{x \in \mathrm{Fin}\,d} \mathrm{sgn}_1(g|_x)$ and its pullback to arbitrary depth $n + 2$.
- `TruncatedTreeAut.sign_bottomHom_two`, `TruncatedTreeAut.wreathSignLevelTwo_eq_sign_bottomHom_of_odd`, `TruncatedTreeAut.wreathSignLevelTwo_eq_firstLevelSign_mul_sign_bottomHom_of_even`, and `TruncatedTreeAut.exists_wreathSignLevelTwo_ne_sign_bottomHom_of_even`: exact comparison between $\mathrm{sgn}_2$ and $\mathrm{sgn} \circ \mathrm{bottomHom}$ on $\mathrm{Aut}((\mathrm{Fin}\,d)^{[2]})$.
2. **Wreath-lift subgroups, iterated alternating subgroups $[A_d]^n$, and iterated even subgroups $E_{d,n}$**:
- `TruncatedTreeAut.wreathLiftSubgroup` and `TruncatedTreeAut.wreathLiftSubgroupMulEquiv`: canonical subgroup $H \wr Q \le \mathrm{Aut}(X^{[n+1]})$ isomorphic to `TauCeti.PermSubgroupWreathProduct H X Q`.
- `TruncatedTreeAut.iteratedAltSubgroup` ($[A_d]^n$) and `TruncatedTreeAut.iteratedEvenSubgroup` ($E_{d,n}$), with inclusion `iteratedAltSubgroup_le_iteratedEvenSubgroup`, exact index and cardinality formulas, and concrete witnesses.
3. **Transition compatibility and single-step kernels**:
- `TruncatedTreeAut.castSucc_map_iteratedAltSubgroup` and `TruncatedTreeAut.castSucc_map_iteratedEvenSubgroup`.
- `TruncatedTreeAut.fiberPerm` and `TruncatedTreeAut.kerCastSuccMulEquiv`: canonical identification $\ker(\mathrm{castSucc}_n) \simeq^* (X^n \to \mathrm{Sym}(X))$, together with explicit characterizations of $[A_d]^{n+1} \cap \ker(\mathrm{castSucc}_n)$ and $E_{d,n+2} \cap \ker(\mathrm{castSucc}_{n+1})$.
4. **$\mathbb{F}_2$ block-hyperplane generation**:
- `TruncatedTreeAut.blockZeroSumSubmodule`, `TruncatedTreeAut.IsBlockSelection`, `TruncatedTreeAut.blockIndicator`, `TruncatedTreeAut.span_blockSelection_eq_blockZeroSumSubmodule`, and `TruncatedTreeAut.card_blockZeroSumSubmodule`.

**Main declarations**

- `TruncatedTreeAut.firstLevelSign`, `TruncatedTreeAut.wreathSignLevelTwo`, `TruncatedTreeAut.wreathSign`, `TruncatedTreeAut.sign_bottomHom_two`, `TruncatedTreeAut.wreathSignLevelTwo_eq_sign_bottomHom_of_odd`, `TruncatedTreeAut.wreathSignLevelTwo_eq_firstLevelSign_mul_sign_bottomHom_of_even`, `TruncatedTreeAut.exists_wreathSignLevelTwo_ne_sign_bottomHom_of_even`
- `TruncatedTreeAut.wreathLiftSubgroup`, `TruncatedTreeAut.wreathLiftSubgroupMulEquiv`, `TruncatedTreeAut.card_wreathLiftSubgroup`, `TruncatedTreeAut.index_wreathLiftSubgroup`, `TruncatedTreeAut.iteratedAltSubgroup`, `TruncatedTreeAut.iteratedEvenSubgroup`, `TruncatedTreeAut.iteratedAltSubgroup_le_iteratedEvenSubgroup`, `TruncatedTreeAut.index_iteratedAltSubgroup`, `TruncatedTreeAut.card_iteratedAltSubgroup`, `TruncatedTreeAut.index_iteratedEvenSubgroup`, `TruncatedTreeAut.card_iteratedEvenSubgroup`, `TruncatedTreeAut.oddSwapLift`
- `TruncatedTreeAut.castSucc_map_iteratedAltSubgroup`, `TruncatedTreeAut.castSucc_map_iteratedEvenSubgroup`, `TruncatedTreeAut.fiberPerm`, `TruncatedTreeAut.kerCastSuccMulEquiv`, `TruncatedTreeAut.mem_iteratedAltSubgroup_of_castSucc_eq_one_iff`, `TruncatedTreeAut.mem_iteratedEvenSubgroup_of_castSucc_eq_one_iff`
- `TruncatedTreeAut.blockZeroSumSubmodule`, `TruncatedTreeAut.IsBlockSelection`, `TruncatedTreeAut.blockIndicator`, `TruncatedTreeAut.span_blockSelection_eq_blockZeroSumSubmodule`, `TruncatedTreeAut.card_blockZeroSumSubmodule`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Bondarenko 2010](https://doi.org/10.1007/s00013-010-0169-2), *Finite generation of iterated wreath products*


### Leaf-Fixing Proportions, Wreath Fiber Counting, and Convergence to Zero

`PaperLib.GroupTheory.GroupAction.WreathSign.LeafFixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/GroupAction/WreathSign/LeafFixing.lean) · 49 public theorems · 11 definitions · 1,460 lines

Flags: 1 formalization caveat

This module develops leaf-fixing predicates, subgroup leaf-fixing proportions, exact and Bonferroni wreath-fiber counting, the polynomial recurrence $\phi_d(x)$, and asymptotic convergence to $0$ for the iterated even subgroups $E_{d,n}$ ($d \ge 2$) and iterated alternating subgroups $[A_d]^n$ ($d \ge 3$) inside `TruncatedTreeAut (Fin d) n`:

1. **Leaf-fixing predicate and subgroup leaf-fixing ratio**:
- `TruncatedTreeAut.FixesLeaf`: existence of a bottom-level leaf fixed by `bottomHom g`, with recursive characterization `fixesLeaf_succ_iff`, conjugacy invariance `fixesLeaf_conj`, and non-vacuity witnesses (`fixesLeaf_one`, `not_fixesLeaf_swap_fin2`).
- `TruncatedTreeAut.leafFixingRatio`: proportion $|H_{\mathrm{fix}}| / |H|$ for any subgroup $H \le \mathrm{Aut}(X^{[n]})$.
2. **Wreath fiber counting for $E_{d,n}$ and the $d = 3, n = 1$ counterexample**:
- `TruncatedTreeAut.countEnFix`, `TruncatedTreeAut.countEnId`, `TruncatedTreeAut.countEnFixId`, `TruncatedTreeAut.countEnSupport`, `TruncatedTreeAut.countEnFixSupport`, and `TruncatedTreeAut.countWnFixId`.
- Exact factor-$1/2$ identity `two_mul_countEnFixFiber_succ_eq` and `two_mul_countEnFixSupport_succ_eq` for fibers with $1 \le |\mathrm{supp}(\tau)|$.
- Exact full-wreath identity `countWnFixId_eq` / `countWnFixId_cast_eq_alternating_sum` at $\tau = 1$, machine-checked counterexample `two_mul_countEnFixId_three_two_ne_countWnFixId` ($2 A'_{3,2,\mathrm{id}} = 200 \neq 208$), and unconditional Bonferroni upper bound `two_mul_countEnFixId_succ_add_le`.
3. **Polynomial recurrence $\phi_d(x)$ and unconditional convergence to $0$**:
- `TruncatedTreeAut.leafFixRecurrencePoly` ($\phi_d(x)$), its monotonicity and quadratic contraction bound `leafFixRecurrencePoly_le_sub_sq`, and iterate convergence `tendsto_iterate_leafFixRecurrencePoly_atTop`.
- Unconditional proofs of `tendsto_leafFixingRatio_iteratedEvenSubgroup_atTop` ($d \ge 2$) and `tendsto_leafFixingRatio_iteratedAltSubgroup_atTop` ($d \ge 3$), together with the sharpness witness `leafFixingRatio_iteratedAltSubgroup_two` ($d = 2$, constant ratio $1$).

**Main declarations**

- `TruncatedTreeAut.FixesLeaf`, `TruncatedTreeAut.fixesLeaf_def`, `TruncatedTreeAut.fixesLeaf_iff`, `TruncatedTreeAut.fixesLeaf_succ_iff`, `TruncatedTreeAut.fixesLeaf_conj`, `TruncatedTreeAut.not_fixesLeaf_swap_fin2`, `TruncatedTreeAut.leafFixingRatio`, `TruncatedTreeAut.leafFixingRatio_mem_Icc`
- `TruncatedTreeAut.countEnFix`, `TruncatedTreeAut.countEnId`, `TruncatedTreeAut.countEnFixId`, `TruncatedTreeAut.countEnSupport`, `TruncatedTreeAut.countEnFixSupport`, `TruncatedTreeAut.countWnFixId`, `TruncatedTreeAut.countWnFixId_eq`, `TruncatedTreeAut.countWnFixId_cast_eq_alternating_sum`, `TruncatedTreeAut.two_mul_countEnFiber_succ_eq`, `TruncatedTreeAut.two_mul_countEnFixFiber_succ_eq`, `TruncatedTreeAut.two_mul_countEnFixSupport_succ_eq`, `TruncatedTreeAut.countEnFixId_three_two`, `TruncatedTreeAut.countWnFixId_three_one`, `TruncatedTreeAut.two_mul_countEnFixId_three_two_ne_countWnFixId`, `TruncatedTreeAut.two_mul_countEnFixId_succ_add_le`
- `TruncatedTreeAut.leafFixRecurrencePoly`, `TruncatedTreeAut.leafFixRecurrencePoly_monotoneOn`, `TruncatedTreeAut.leafFixRecurrencePoly_le_sub_sq`, `TruncatedTreeAut.tendsto_iterate_leafFixRecurrencePoly_atTop`, `TruncatedTreeAut.leafFixingRatio_iteratedEvenSubgroup_succ_le_leafFixRecurrencePoly_of_le`, `TruncatedTreeAut.tendsto_leafFixingRatio_iteratedEvenSubgroup_atTop`, `TruncatedTreeAut.leafFixingRatio_iteratedAltSubgroup_succ_eq`, `TruncatedTreeAut.tendsto_leafFixingRatio_iteratedAltSubgroup_atTop`, `TruncatedTreeAut.leafFixingRatio_iteratedAltSubgroup_two`

**Sources**: [Nekrashevych 2005](https://doi.org/10.1090/surv/117), *Self-Similar Groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*


