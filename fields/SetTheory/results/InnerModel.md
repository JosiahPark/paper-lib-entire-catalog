# Inner Model

Area `PaperLib.SetTheory.InnerModel` of DeepMind's PaperLib: 25 modules, 1,619 public theorems, 245 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtomsHierarchy` | 70 | Cumulative Hierarchy with Atoms: Finite Subsets, `HF(Z)`, and General Group Actions |
| `Basic` | 110 | Inner Models of Set Theory and Inaccessible Rank Universes |
| `BasicFraenkel` | 76 | The Basic Fraenkel Permutation Model |
| `Constructible` | 60 | Gödel's Constructible Universe as an Inner Model of $\mathrm{ZF}$ |
| `ConstructibleCoding` | 30 | $\Delta_0$-Stage Coding and Level Bounds for the Constructible Hierarchy |
| `ConstructibleCondensation` | 5 | Gödel Condensation for Limit Stages $L_\beta$ of the Constructible Hierarchy |
| `ConstructibleHierarchy` | 24 | Gödel's Constructible Hierarchy: Rank, GCH, and Condensation |
| `DefinablePowerset` | 61 | Definable Power Sets and Gödel's Constructible Hierarchy |
| `Defs` | 90 | Transitive Closures, Transitive Classes, and Lévy Bounded Absoluteness |
| `FiniteWalkDefinability` | 32 | Finite-Walk Iteration and Arithmetic Definability over ZF Models |
| `FraenkelMostowski` | 108 | Fraenkel–Mostowski Permutation Models of Set Theory with Atoms |
| `HereditarilyCard` | 78 | Hereditarily Cardinal-Bounded Sets |
| `HereditarilyElementary` | 5 | Forcing Truth Lemma, Maximal Principle, and Shelah's Forcing Elementarity Theorem |
| `HereditarilyLT` | 15 | Hereditarily `< θ` Sets $H_\theta^V$ and $\mathrm{ZFC}^-$ Closure |
| `JensenFineStructure` | 37 | Gödel Constructibility and Jensen Fine Structure |
| `LevyReflection` | 104 | Continuous Cumulative Filtrations and the Montague–Lévy Reflection Principle |
| `MostowskiCollapse` | 47 | Extensional Binary Relations and the Mostowski Transitive Collapse |
| `MostowskiRigidity` | 37 | Mostowski Collapse Invariance, Lévy Transfer, Transitive-Class Rigidity, and Ordinal Collapses |
| `OracleDefinability` | 4 | Class Definability of Oracle Computations and Turing Reducibility |
| `PermAction` | 119 | Permutation Action, Transitive Closure, and Equivariance on ZFA Sets |
| `PermutationModel` | 115 | Fraenkel–Mostowski Permutation Models of ZFA |
| `RealEncoding` | 60 | Real Encoding, Relativized Countability, and Choice-Free Uncountability in Inner Models |
| `TuringAbsoluteness` | 90 | Computability Closure and Internal Turing Degrees in Transitive ZF Models |
| `TuringDeterminacy` | 17 | Turing Determinacy, Real Choice Principles, and Martin's Theorem |
| `ZFASet` | 225 | Zermelo–Fraenkel Sets with Atoms (`PaperLib.SetTheory.PZFA` and `PaperLib.SetTheory.ZFASet`) |

### Cumulative Hierarchy with Atoms: Finite Subsets, `HF(Z)`, and General Group Actions

`PaperLib.SetTheory.InnerModel.AtomsHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/AtomsHierarchy.lean) · 70 public theorems · 14 definitions · 481 lines

Extending the canonical ZFA universe `PaperLib.SetTheory.ZFASet.{u} A` from `PaperLib.SetTheory.InnerModel.ZFASet` and `PaperLib.SetTheory.InnerModel.PermAction` (under standard Lean axioms), this module develops `Type u`-indexed set formation, smallness of element subtypes, canonical pure-set and von Neumann ordinal embeddings, finite subsets and the hereditarily finite hierarchy `HF(Z)`, and the induced `∈`-automorphism action of an arbitrary group `G` acting on `A` via `MulAction.toPermHom G A`.

**Main definitions**

- `PaperLib.SetTheory.ZFASet.mkSet`: `Type u`-indexed set formation in `ZFASet.{u} A`.
- `PaperLib.SetTheory.ZFASet.atoms`: the ZFA set of all atoms in `A`.
- `PaperLib.SetTheory.ZFASet.ofPSet`, `PaperLib.SetTheory.ZFASet.ofZFSet`, `PaperLib.SetTheory.ZFASet.ofOrdinal`: canonical pure set and von Neumann ordinal embeddings.
- `PaperLib.SetTheory.ZFASet.ofFinset`, `PaperLib.SetTheory.ZFASet.IsFiniteSet`, `PaperLib.SetTheory.ZFASet.finSubsets`, `PaperLib.SetTheory.ZFASet.finSubsetsLe`, `PaperLib.SetTheory.ZFASet.hfStage`, `PaperLib.SetTheory.ZFASet.hereditarilyFinite`: finite subsets and the hereditarily finite hierarchy `HF(Z)`.
- `PaperLib.SetTheory.ZFASet.act`: induced `∈`-automorphism action of a group `G` acting on `A` via `MulAction.toPermHom G A`, avoiding any `MulAction` instance diamond with `PaperLib.SetTheory.ZFASet.instMulActionPerm`.

**Main results**

- `PaperLib.SetTheory.ZFASet.small_elts`: `u`-smallness of element subtypes `{y // y ∈ x}`.
- `PaperLib.SetTheory.ZFASet.ofOrdinal_mem_ofOrdinal_iff`, `PaperLib.SetTheory.ZFASet.mem_ofOrdinal_iff`: membership characterization for embedded ordinals.
- `PaperLib.SetTheory.ZFASet.subset_hereditarilyFinite`, `PaperLib.SetTheory.ZFASet.ofFinset_mem_hereditarilyFinite`, `PaperLib.SetTheory.ZFASet.hereditarilyFinite_induction`: closure and induction for `HF(Z)`.
- `PaperLib.SetTheory.ZFASet.mem_act_iff`, `PaperLib.SetTheory.ZFASet.act_finSubsets`, `PaperLib.SetTheory.ZFASet.act_hereditarilyFinite`, `PaperLib.SetTheory.ZFASet.act_ofOrdinal`: equivariance of ZFA constructors and pointwise fixation of pure sets and ordinals.

**Sources**: [Jech 1973](https://doi.org/10.1016/s0049-237x(08)x7090-9), *The Axiom of Choice*; [Brunner 1996](https://openalex.org/W1585255196), *75 YEARS OF INDEPENDENCE PROOFS BY FRAENKEL-MOSTOWSKI PERMUTATION MODELS.*


### Inner Models of Set Theory and Inaccessible Rank Universes

`PaperLib.SetTheory.InnerModel.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/Basic.lean) · 110 public theorems · 13 definitions · 1,077 lines

Zermelo–Fraenkel theory of class closure operations, relativized $\mathrm{ZF}$ schemata, inner models, and von Neumann rank universes over `ZFSet.{u}` and `ZFClass.{u}`:

1. **Class closures, relativized $\mathrm{ZF}$ schemata, and inner models**: `ZFClass.IsRudimentaryClosed`, `ZFClass.IsSupertransitive`, `ZFClass.IsAlmostUniversal`, `ZFClass.SatisfiesComprehension`, `ZFClass.SatisfiesPowerset`, `ZFClass.SatisfiesReplacement`, `ZFClass.IsZFModel`, and `ZFClass.IsInnerModel`, with `BoundedFormula` and `ZFSet.IsOrdinal` equivalences.
2. **Closure calculus, almost-universality criterion, rank slices, and cumulative filtrations**: derived rudimentary closures, `ZFClass.IsAlmostUniversal.satisfiesPowerset`, `ZFClass.IsAlmostUniversal.satisfiesReplacement`, `ZFClass.isZFModel_of_isAlmostUniversal`, `ZFClass.isInnerModel_iff`, proper-classness `ZFClass.IsInnerModel.notCMem_univ`, rank-slice intersections, and `ZFClass.isTransitiveClass_and_isAlmostUniversal_of_filtration`.
3. **Universal inner model $V$, inaccessible universes $V_{\mathrm{ord}(\kappa)}$, and rank counterexamples**: inner-model axioms on `Set.univ`, stage properties of `ZFSet.vonNeumann`, `ZFSet.choice` closure, strongly inaccessible models `ZFSet.vonNeumann κ.ord` separating `IsZFModel` from `IsInnerModel`, and sharp counterexamples at $V_1$, $V_\omega$, and $V_{\omega + \omega}$.

**Main declarations**

- `ZFClass.IsRudimentaryClosed`, `ZFClass.IsSupertransitive`, `ZFClass.IsAlmostUniversal`, `ZFClass.SatisfiesComprehension`, `ZFClass.SatisfiesPowerset`, `ZFClass.SatisfiesReplacement`, `ZFClass.IsZFModel`, `ZFClass.IsInnerModel`, `ZFClass.satisfiesComprehension_iff_boundedFormula`, `ZFClass.satisfiesReplacement_iff_boundedFormula`, `ZFClass.forall_toZFSet_mem_iff_forall_isOrdinal_mem`, `ZFClass.isInnerModel_iff_forall_isOrdinal`.
- `ZFClass.IsRudimentaryClosed.singleton_mem`, `ZFClass.IsRudimentaryClosed.union_mem`, `ZFClass.IsRudimentaryClosed.inter_mem`, `ZFClass.IsRudimentaryClosed.insert_mem`, `ZFClass.IsRudimentaryClosed.pair_mem`, `ZFClass.IsRudimentaryClosed.succ_mem`, `ZFClass.IsRudimentaryClosed.natCast_toZFSet_mem`, `ZFClass.IsRudimentaryClosed.mem_of_mem_omega`, `ZFClass.IsAlmostUniversal.satisfiesPowerset`, `ZFClass.IsAlmostUniversal.satisfiesReplacement`, `ZFClass.isZFModel_of_isAlmostUniversal`, `ZFClass.isInnerModel_iff`, `ZFClass.IsInnerModel.notCMem_univ`, `ZFClass.IsInnerModel.rank_toZFSet_mem`, `ZFClass.inter_vonNeumann_cmem_univ`, `ZFClass.IsTransitiveClass.isTransitive_sep_vonNeumann`, `ZFClass.iUnion_inter_vonNeumann`, `ZFClass.isTransitiveClass_and_isAlmostUniversal_of_filtration`.
- `ZFClass.isSupertransitive_univ`, `ZFClass.isAlmostUniversal_univ`, `ZFClass.isRudimentaryClosed_univ`, `ZFClass.satisfiesComprehension_univ`, `ZFClass.satisfiesPowerset_univ`, `ZFClass.satisfiesReplacement_univ`, `ZFClass.isZFModel_univ`, `ZFClass.isInnerModel_univ`, `ZFClass.vonNeumann_cmem_univ`, `ZFClass.isSupertransitive_vonNeumann`, `ZFClass.satisfiesComprehension_vonNeumann`, `ZFClass.satisfiesPowerset_vonNeumann_of_isSuccLimit`, `ZFClass.isRudimentaryClosed_vonNeumann_of_omega0_lt_of_isSuccLimit`, `ZFClass.satisfiesReplacement_vonNeumann_of_isRegular_of_isStrongLimit`, `ZFClass.satisfiesReplacement_vonNeumann_of_isInaccessible`, `ZFClass.isZFModel_vonNeumann_of_isInaccessible`, `ZFSet.prod_mem_vonNeumann_of_isSuccLimit`, `ZFSet.toZFSet_mem_vonNeumann_iff`, `ZFSet.self_toZFSet_notMem_vonNeumann`, `ZFSet.ord_toZFSet_notMem_vonNeumann`, `ZFClass.not_isAlmostUniversal_vonNeumann`, `ZFClass.not_isInnerModel_vonNeumann`, `ZFClass.exists_isZFModel_not_isInnerModel`, `ZFSet.choice_mem_vonNeumann_of_isSuccLimit`, `ZFSet.choice_mem_vonNeumann_of_isInaccessible`.
- `ZFClass.not_isSupertransitive_three_toZFSet`, `ZFClass.not_satisfiesComprehension_three_toZFSet`, `ZFClass.not_satisfiesPowerset_vonNeumann_one`, `ZFSet.omega_notMem_vonNeumann_omega0`, `ZFClass.satisfiesPowerset_vonNeumann_omega0`, `ZFClass.satisfiesReplacement_vonNeumann_omega0`, `ZFClass.not_isRudimentaryClosed_vonNeumann_omega0`, `ZFClass.not_isZFModel_vonNeumann_omega0`, `ZFClass.isRudimentaryClosed_vonNeumann_omega0_add_omega0`, `ZFClass.satisfiesPowerset_vonNeumann_omega0_add_omega0`, `ZFClass.not_satisfiesReplacement_vonNeumann_omega0_add_omega0`, `ZFClass.not_isZFModel_vonNeumann_omega0_add_omega0`.

**Literature-linked results**

- *theorem, exact match* — Proves that a transitive almost universal class closed under rudimentary operations and Comprehension is a proper-class inner model of ZF. (5 declarations; Jech 2003)
- *theorem, exact match* — Proves that V_κ satisfies Replacement and forms a transitive set model of ZF whenever κ is strongly inaccessible. (4 declarations; Kunen 1980)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### The Basic Fraenkel Permutation Model

`PaperLib.SetTheory.InnerModel.BasicFraenkel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/BasicFraenkel.lean) · 76 public theorems · 12 definitions · 931 lines

The basic Fraenkel permutation model $\mathcal{V}_{F_0} = \mathcal{V}(\mathrm{Perm}(U), I_{\mathrm{fin}})$ over a ZFA universe `PaperLib.SetTheory.ZFASet.{u} U` associated to the full atom permutation group `(⊤ : Subgroup (Equiv.Perm U))` and the finite-support ideal `finIdeal U` (under standard Lean axioms):

1. **Finite-support ideal and $\mathcal{V}_{F_0}$**: `PaperLib.SetTheory.ZFASet.finIdeal`, `PaperLib.SetTheory.ZFASet.isNormalIdeal_finIdeal`, `PaperLib.SetTheory.ZFASet.isProperNormalIdeal_finIdeal_iff`, `PaperLib.SetTheory.ZFASet.basicFraenkelModel`, closure of `basicFraenkelModel U` under membership, permutations, atoms, `atomsSet U`, finite `atomsSubset E`, pure sets, and relativized powersets.
2. **Relativized ZFA model predicates**: `PaperLib.SetTheory.ZFASet.IsInfiniteIn`, `PaperLib.SetTheory.ZFASet.IsAmorphousIn`, `PaperLib.SetTheory.ZFASet.IsDedekindInfiniteIn`, `PaperLib.SetTheory.ZFASet.IsDedekindFiniteIn`, `PaperLib.SetTheory.ZFASet.IsStrictLinearOrderZFA`, `PaperLib.SetTheory.ZFASet.IsLinearlyOrderableIn`, `PaperLib.SetTheory.ZFASet.IsWellOrderableIn`, `PaperLib.SetTheory.ZFASet.twoElementSubsets`, `PaperLib.SetTheory.ZFASet.IsChoiceFuncFor`, and `PaperLib.SetTheory.ZFASet.HasChoiceFuncIn`.
3. **Supported subsets and slices of `atomsSet U`**: characterization `PaperLib.SetTheory.ZFASet.isSupportedBy_top_atoms_subset_iff` (every `E`-supported subset of `atomsSet U` is either contained in `atomsSubset E` or contains all atoms outside `E`), the slice identity `PaperLib.SetTheory.ZFASet.supportedSlice_top_atomsSet`, and finiteness of finite atom subsets.
4. **Main properties of $\mathcal{V}_{F_0}$**: for infinite `U`, `atomsSet U` in `basicFraenkelModel U` is infinite, amorphous (every internal subset is finite or cofinite), Dedekind-finite, neither linearly orderable nor well-orderable, and neither `twoElementSubsets (atomsSet U)` nor the nonempty powerset of `atomsSet U` admits an internal choice function; for finite `U`, `basicFraenkelModel U = Set.univ` and `atomsSet U` is internally finite and well-orderable.

**Main definitions**

- `PaperLib.SetTheory.ZFASet.finIdeal`, `PaperLib.SetTheory.ZFASet.basicFraenkelModel`.
- `PaperLib.SetTheory.ZFASet.IsInfiniteIn`, `PaperLib.SetTheory.ZFASet.IsAmorphousIn`, `PaperLib.SetTheory.ZFASet.IsDedekindInfiniteIn`, `PaperLib.SetTheory.ZFASet.IsDedekindFiniteIn`, `PaperLib.SetTheory.ZFASet.IsStrictLinearOrderZFA`, `PaperLib.SetTheory.ZFASet.IsLinearlyOrderableIn`, `PaperLib.SetTheory.ZFASet.IsWellOrderableIn`, `PaperLib.SetTheory.ZFASet.twoElementSubsets`, `PaperLib.SetTheory.ZFASet.IsChoiceFuncFor`, `PaperLib.SetTheory.ZFASet.HasChoiceFuncIn`.

**Main results**

- `PaperLib.SetTheory.ZFASet.isNormalIdeal_finIdeal`, `PaperLib.SetTheory.ZFASet.isProperNormalIdeal_finIdeal_iff`, `PaperLib.SetTheory.ZFASet.powersetIn_basicFraenkelModel_mem`.
- `PaperLib.SetTheory.ZFASet.isSupportedBy_top_atoms_subset_iff`, `PaperLib.SetTheory.ZFASet.supportedSlice_top_atomsSet`, `PaperLib.SetTheory.ZFASet.supportedSlice_top_atomsSet_of_finite`, `PaperLib.SetTheory.ZFASet.atomsSubset_isZFAFinite_of_finite`.
- `PaperLib.SetTheory.ZFASet.basicFraenkel_atomsSet_isInfiniteIn`, `PaperLib.SetTheory.ZFASet.basicFraenkel_mem_powersetIn_atomsSet_iff`, `PaperLib.SetTheory.ZFASet.basicFraenkel_atomsSet_isAmorphousIn`, `PaperLib.SetTheory.ZFASet.basicFraenkel_atomsSet_isDedekindFiniteIn`, `PaperLib.SetTheory.ZFASet.basicFraenkel_atomsSet_not_isLinearlyOrderableIn`, `PaperLib.SetTheory.ZFASet.basicFraenkel_atomsSet_not_isWellOrderableIn`, `PaperLib.SetTheory.ZFASet.basicFraenkel_not_hasChoiceFuncIn_twoElementSubsets`, `PaperLib.SetTheory.ZFASet.basicFraenkel_not_hasChoiceFuncIn_nonempty_powerset`, `PaperLib.SetTheory.ZFASet.basicFraenkel_eq_univ_of_finite`, `PaperLib.SetTheory.ZFASet.basicFraenkel_atomsSet_isZFAFiniteIn_of_finite`.

**Sources**: [Jech 1973](https://doi.org/10.1016/s0049-237x(08)x7090-9), *The Axiom of Choice*; [Halbeisen 2011](https://doi.org/10.1007/978-1-4471-2173-2), *Combinatorial Set Theory: With a Gentle Introduction to Forcing*; [Howard & Rubin 1998](https://doi.org/10.1090/surv/059), *Consequences of the Axiom of Choice*; [Fraenkel 1922](https://doi.org/10.1007/bf01457986), *Zu den Grundlagen der Cantor-Zermeloschen Mengenlehre*; [Mostowski 1939](https://doi.org/10.4064/fm-32-1-201-252), *Über die Unabhängigkeit des Wohlordnungssatzes vom Ordnungsprinzip*


### Gödel's Constructible Universe as an Inner Model of $\mathrm{ZF}$

`PaperLib.SetTheory.InnerModel.Constructible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/Constructible.lean) · 60 public theorems · 2 definitions · 580 lines

Inner-model rank-slice reflection and Gödel's theorem that the constructible universe $L = \bigcup_{\alpha \in \mathrm{On}} L_\alpha$ (`ZFSet.constructibleClass`) is a proper-class inner model of $\mathrm{ZF}$ over `ZFSet.{u}` and `ZFClass.{u}`:

1. **Inner-model rank-slice hierarchy and reflection**: transitivity, ordinal containment, exact rank $\mathrm{rk}(M \cap V_\alpha) = \alpha$, and club Montague–Lévy reflection along $M_\alpha = M \cap V_\alpha$ for any inner model $M$.
2. **Cumulative filtration, reflection, and almost-universality on $L$**: `ZFSet.isCumulativeFiltration_constructible`, limit-stage and parameterized reflection along $(L_\alpha)_{\alpha \in \mathrm{On}}$, `ZFSet.isAlmostUniversal_constructibleClass`, and agreement of constructible stages with rank slices of $L$ through stage $\omega$.
3. **Explicit stage bounds and rudimentary closure of $L$**: definability of unary unions, set differences, binary unions/intersections, insertions, ordered pairs, and Cartesian products over transitive sets via iterated `ZFSet.definablePowerset`, yielding sharp stage bounds $L_{\alpha + 1}$, $L_{\alpha + 2}$, and $L_{\alpha + 3}$, rudimentary closure of limit stages $L_o$ ($o > \omega$), and `ZFSet.isRudimentaryClosed_constructibleClass`.
4. **Gödel's inner-model theorem**: relativized Comprehension on $L$ via Montague–Lévy formula reflection to a constructible stage $L_\alpha$, deduction of relativized Power Set, Replacement, `ZFClass.IsZFModel`, `ZFClass.IsInnerModel`, and proper-classness of $L$, plus negative witnesses on set stages $L_o$.

**Main declarations**

- `ZFClass.IsTransitiveClass.exists_isSuccLimit_gt_reflectsFormulas_rankSlice`, `ZFClass.IsTransitiveClass.isClub_reflectsFormulas_rankSlice`, `ZFClass.IsInnerModel.isTransitive_rankSlice`, `ZFClass.IsInnerModel.sep_isOrdinal_rankSlice`, `ZFClass.IsInnerModel.rank_rankSlice`, `ZFClass.IsInnerModel.exists_isSuccLimit_gt_reflectsFormulas_rankSlice`, `ZFClass.IsInnerModel.isClub_reflectsFormulas_rankSlice`.
- `ZFSet.isCumulativeFiltration_constructible`, `ZFSet.exists_isSuccLimit_gt_reflectsFormulas_constructible`, `ZFSet.exists_gt_restrict_formula_reflects_constructible`, `ZFSet.isClub_reflectsFormulas_constructible`, `ZFSet.isAlmostUniversal_constructibleClass`, `ZFSet.constructible_subset_rankSlice_constructibleClass`, `ZFSet.rankSlice_constructibleClass_natCast`, `ZFSet.rankSlice_constructibleClass_omega0`.
- `ZFSet.empty_mem_constructibleClass`, `ZFSet.omega_mem_constructibleClass`, `ZFSet.sUnion_mem_definablePowerset_of_isTransitive`, `ZFSet.sdiff_mem_definablePowerset_of_isTransitive`, `ZFSet.pair_mem_definablePowerset_definablePowerset`, `ZFSet.prod_mem_definablePowerset_iterate_three_of_isTransitive`, `ZFSet.upair_mem_constructible_add_one`, `ZFSet.sUnion_mem_constructible_add_one`, `ZFSet.sdiff_mem_constructible_add_one`, `ZFSet.pair_mem_constructible_add_two`, `ZFSet.prod_mem_constructible_add_three`, `ZFSet.isRudimentaryClosed_constructible_of_omega0_lt_of_isSuccLimit`, `ZFSet.isRudimentaryClosed_constructibleClass`.
- `ZFSet.satisfiesComprehension_constructibleClass`, `ZFSet.satisfiesPowerset_constructibleClass`, `ZFSet.satisfiesReplacement_constructibleClass`, `ZFSet.isZFModel_constructibleClass`, `ZFSet.isInnerModel_constructibleClass`, `ZFSet.constructibleClass_notCMem_univ`, `ZFSet.not_isAlmostUniversal_constructible`, `ZFSet.not_isInnerModel_constructible`.

**Literature-linked results**

- *theorem, exact match* — Establishes club reflection for both M ∩ V_α (any inner model M) and the constructible filtration (L_α)_{α ∈ On}. (4 declarations; Jech 2003)
- *theorem, exact match* — Proves that Gödel's constructible universe L satisfies Comprehension, Powerset, and Replacement, is rudimentary-closed and almost universal, and forms a proper-class inner model of ZF. (8 declarations; Gödel 1938)

**Sources**: [Gödel 1938](https://doi.org/10.1073/pnas.24.12.556), *The Consistency of the Axiom of Choice and of the Generalized Continuum-Hypothesis*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*


### $\Delta_0$-Stage Coding and Level Bounds for the Constructible Hierarchy

`PaperLib.SetTheory.InnerModel.ConstructibleCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/ConstructibleCoding.lean) · 30 public theorems · 16 definitions · 1,293 lines

Formalizes internal set-theoretic coding and $\Delta_0$-definability for Gödel's constructible hierarchy recursion `α ↦ L_α = ZFSet.constructible α` over `ZFSet.{u}` under standard Lean axioms:

1. **Hereditarily finite equality & $\omega$ characterization**: $\Delta_0$-definability of equality against any `a ∈ L_ω` (`ZFSet.isD0_eq_of_mem_constructible_omega0`) and of `ZFSet.omega` (`ZFSet.IsOmega`, `ZFSet.isD0_isOmega`, `ZFSet.isOmega_iff`).
2. **Stage bounds for syntax and satisfaction**: explicit level memberships `formSeq ∈ L_{ω+7}`, `formAll ∈ L_{ω+8}`, `finSeqs L_ξ ∈ L_{max ω ξ + 4}`, and `satTable L_ξ ∈ L_{max ω ξ + 11}`.
3. **Constructible recursion witness `lFullSeq`**: the finite-graph witness `lFullSeq α` recording `(ξ, (L_ξ, finSeqs L_ξ, satTable L_ξ))` for all `ξ ≤ α`, its $\Delta_0$-characterization (`ZFSet.IsLFullSeq`, `ZFSet.isD0_isLFullSeq`, `ZFSet.isLFullSeq_iff`), membership predicate (`ZFSet.InLStage`, `ZFSet.isD0_inLStage`, `ZFSet.inLStage_iff`), and level bound `lFullSeq α ∈ L_{max ω α + 21}`.

**Main declarations**

- `ZFSet.natZF_mem_constructible`, `ZFSet.isD0_eq_of_mem_constructible_omega0`
- `ZFSet.IsOmega`, `ZFSet.isOmega_def`, `ZFSet.isD0_isOmega`, `ZFSet.isOmega_iff`
- `ZFSet.IsFinSeqW`, `ZFSet.isFinSeqW_def`, `ZFSet.IsFormZero`, `ZFSet.isFormZero_def`, `ZFSet.IsFormStep`, `ZFSet.isFormStep_def`
- `ZFSet.IsFormSeq`, `ZFSet.isFormSeq_def`, `ZFSet.isD0_isFormSeq`, `ZFSet.isFormSeq_iff`
- `ZFSet.IsFormAll`, `ZFSet.isFormAll_def`, `ZFSet.isD0_isFormAll`, `ZFSet.isFormAll_iff`
- `ZFSet.IsSatStep`, `ZFSet.isSatStep_def`, `ZFSet.IsSatSeq`, `ZFSet.isSatSeq_def`, `ZFSet.IsDefStep`, `ZFSet.isDefStep_def`
- `ZFSet.formSeq_mem_constructible_omega0_add_seven`, `ZFSet.formAll_mem_constructible_omega0_add_eight`
- `ZFSet.finSeqs_mem_constructible_add_four`, `ZFSet.satTable_mem_constructible_add_eleven`
- `ZFSet.lFullSeq`, `ZFSet.lFullSeq_def`, `ZFSet.mem_lFullSeq_iff`
- `ZFSet.IsLFullSeq`, `ZFSet.isLFullSeq_def`, `ZFSet.isD0_isLFullSeq`, `ZFSet.isLFullSeq_iff`
- `ZFSet.lFullSeq_mem_constructible_add`
- `ZFSet.InLStage`, `ZFSet.inLStage_def`, `ZFSet.isD0_inLStage`, `ZFSet.inLStage_iff`

**Literature-linked results**

- *theorem, exact match* — Proves that the full construction sequence ⟨L_β : β ≤ α⟩ and stage membership x ∈ L_α are Δ₀-definable and reside inside explicit finite-successor constructible stages. (6 declarations; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*; [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*


### Gödel Condensation for Limit Stages $L_\beta$ of the Constructible Hierarchy

`PaperLib.SetTheory.InnerModel.ConstructibleCondensation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/ConstructibleCondensation.lean) · 5 public theorems · 1 definitions · 467 lines

Develops Gödel's Condensation Lemma directly for limit stages `L_β = ZFSet.constructible β` (`IsSuccLimit β`) over `ZFSet.{u}` under standard Lean axioms:

1. **Strict $\Sigma_1$ condensation (`ZFSet.constructible_condensation_of_sigma1`)**: if `β` is a limit ordinal, `M` is a transitive set, and `π : (M, ∈) → (constructible β, ∈)` preserves all $\Delta_0$, $\exists \Delta_0$, and $\exists \exists \Delta_0$ formulas, then `M = constructible γ` for a unique ordinal `γ ≤ β`.
2. **Mostowski collapse of elementary substructures**: `ZFSet.exists_constructible_iso_of_elementarySubstructure` and `ZFSet.constructible_condensation` show that every `FirstOrder.Language.ElementarySubstructure` `X` of `(constructible β, ∈)` collapses isomorphically onto `(constructible γ, ∈)` for a unique ordinal `γ ≤ β` (which is itself a limit ordinal), fixing every element of any transitive subset `T ⊆ X` and every `A ∈ X` with `A ⊆ T`.
3. **Non-degenerate witnesses**: `ZFSet.constructible_condensation_top_omega0` and `ZFSet.constructible_condensation_self_witness`.

**Main declarations**

- `ZFSet.constructible_condensation_of_sigma1`
- `ZFSet.exists_constructible_iso_of_elementarySubstructure`
- `ZFSet.constructible_condensation`
- `ZFSet.constructible_condensation_self_witness`
- `ZFSet.constructible_condensation_top_omega0`

**Literature-linked results**

- *theorem, exact match* — Proves that any transitive set M admitting a Σ₁-preserving embedding into a limit stage L_β equals L_α for some ordinal α ≤ β. (1 declaration; Devlin 1984)
- *theorem, exact match* — Every elementary substructure X ≺ (L_β, ∈) at a limit ordinal β collapses via Mostowski's isomorphism onto L_α for some ordinal α ≤ β. (2 declarations; Jech 2003)

**Sources**: [Gödel 1940](https://openalex.org/W1781706428), *The Consistency of the axiom of choice and of the generalized continuum-hypothesis with the axioms of set theory*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Jensen 1972](https://doi.org/10.1016/0003-4843(72)90001-0), *The fine structure of the constructible hierarchy*


### Gödel's Constructible Hierarchy: Rank, GCH, and Condensation

`PaperLib.SetTheory.InnerModel.ConstructibleHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/ConstructibleHierarchy.lean) · 24 public theorems · 1 definitions · 400 lines

Flags: 1 formalization caveat

Develops the standard API for Gödel's constructible hierarchy `L = ZFSet.constructibleClass` and its stages `L_α = ZFSet.constructible α` over `ZFSet.{u}` under standard Lean axioms:

1. **Constructible rank (`ZFSet.constructibleRank`) & stage cardinalities**: defines the constructible rank of a constructible set (`sInf {α | x ∈ constructible (α + 1)}`), proves its order/membership equivalences, strict monotonicity under `∈`, evaluation on ordinals, Ackermann tower cardinalities at finite stages, and stability `|Def(x)| = |x|` on infinite sets.
2. **Inner-model minimality, $(V = L)^L$, global well-order $<_L$, and GCH**: packages the minimality of `constructibleClass` among all inner models, internal truth of $V = L$ (`ZFSet.constructibleClass_models_VL`, `ZFSet.constructibleClass_models_axVL`), the $\Sigma_1$-definable global well-order `phiGlobalWL`, and GCH inside `constructibleClass` as well as under the universe assumption `constructibleClass = Set.univ`.
3. **Bounded-stage subset theorem via Gödel condensation & Downward Löwenheim–Skolem**: proves `ZFSet.exists_mem_constructible_lt_ord_succ_of_subset`, `ZFSet.card_subset_constructible_lt`, and `ZFSet.powerset_inter_constructibleClass_subset` using `ZFSet.exists_constructible_iso_of_elementarySubstructure` and `FirstOrder.Language.exists_elementarySubstructure_card_eq`.
4. **Non-degenerate witnesses**: stage coincidence $L_\omega = V_\omega$ alongside strict separation $L_{\omega + 1} \subsetneq V_{\omega + 1}$, plus concrete constructible rank evaluations at `∅`, `{∅}`, `{{∅}}`, and `ZFSet.omega`.

**Main declarations**

- `ZFSet.constructibleRank`, `ZFSet.constructibleRank_def`, `ZFSet.mem_constructible_add_one_constructibleRank`, `ZFSet.constructibleRank_le_iff`, `ZFSet.constructibleRank_lt_iff`, `ZFSet.constructibleRank_strict_lt_of_mem`, `ZFSet.constructibleRank_toZFSet`.
- `ZFSet.card_constructible_natCast`, `ZFSet.card_constructible_natCast_eq`, `ZFSet.card_definablePowerset_of_omega0_le`.
- `ZFSet.constructibleClass_isSmallestInnerModel`, `ZFSet.constructibleClass_models_VL`, `ZFSet.constructibleClass_models_axVL`, `ZFSet.constructible_wellOrder`, `ZFSet.constructible_wellOrder_definable`, `ZFSet.constructibleClass_satisfiesGCH`, `ZFSet.gch_of_constructibleClass_eq_univ_innerModel`.
- `ZFSet.exists_mem_constructible_lt_ord_succ_of_subset`, `ZFSet.card_subset_constructible_lt`, `ZFSet.powerset_inter_constructibleClass_subset`.
- `ZFSet.constructibleRank_empty`, `ZFSet.constructibleRank_singleton_empty`, `ZFSet.constructibleRank_singleton_singleton_empty`, `ZFSet.constructibleRank_omega`, `ZFSet.constructible_omega0_coincidence_and_succ_separation`.

**Literature-linked results**

- *theorem, exact match* — Proves that L is contained in every inner model of ZF and satisfies the Axiom of Constructibility V = L. (3 declarations; Gödel 1940)
- *theorem, exact match* — Establishes Gödel's canonical strict well-order on L together with its Lévy-Σ₁ definability witness. (2 declarations; Gödel 1940)
- *theorem, exact match* — Proves P(L_α) ∩ L ⊆ L_{|α|^+} via condensation and Downward Löwenheim–Skolem, yielding GCH in L (and under V = L). (4 declarations; Gödel 1938)

**Sources**: [Gödel 1938](https://doi.org/10.1073/pnas.24.12.556), *The Consistency of the Axiom of Choice and of the Generalized Continuum-Hypothesis*; [Gödel 1940](https://openalex.org/W1781706428), *The Consistency of the axiom of choice and of the generalized continuum-hypothesis with the axioms of set theory*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Definable Power Sets and Gödel's Constructible Hierarchy

`PaperLib.SetTheory.InnerModel.DefinablePowerset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/DefinablePowerset.lean) · 61 public theorems · 4 definitions · 794 lines

This module develops the first-order definable power set operator $\mathrm{Def}(x)$ over $(x, \in)$ and Gödel's constructible hierarchy $(L_\alpha)_{\alpha \in \mathrm{On}}$ together with the constructible universe $L = \bigcup_{\alpha \in \mathrm{On}} L_\alpha$ inside `ZFSet.{u}` and `ZFClass.{u}`:

1. **Definable power sets and constructible stages (`ZFSet.definablePowerset`, `ZFSet.constructible`, `ZFSet.constructibleClass`)**: first-order definability with parameters from `x` in `FirstOrder.Language.set`, bridges to unary bounded formulas (`ZFSet.mem_definablePowerset_iff_boundedFormula`) and `Set.Definable₁` (`ZFSet.mem_definablePowerset_iff_definable₁`), transfinite recursion for `constructible α` at zero, successor, and limit ordinals, and the ambient class `constructibleClass`.
2. **Calculus of `ZFSet.definablePowerset`**: Boolean closure under `∅`, `x`, relative complements `x \ y`, binary unions, binary intersections, and set differences; containment of singletons, `insert`, unordered pairs, and all finite subsets of `x`; equality `x.definablePowerset = x.powerset` for finite `x`; preservation of transitivity (`ZFSet.IsTransitive.subset_definablePowerset`, `ZFSet.IsTransitive.definablePowerset`); and the cardinal bound `x.definablePowerset.card ≤ max ℵ₀ x.card`.
3. **Stage properties of `ZFSet.constructible`**: transitivity and inclusion in `vonNeumann α`, strict monotonicity and injectivity across ordinals, the parameter-free $\Delta_0$ ordinal formula `ZFSet.thetaOrd` and its absoluteness for transitive classes, ordinal containment `(constructible α).sep IsOrdinal = α.toZFSet` and `α.toZFSet ∈ constructible (α + 1)`, exact foundation rank `(constructible α).rank = α`, class containment of all von Neumann ordinals in `constructibleClass`, and exact agreement with the von Neumann hierarchy through stage `ω` (`constructible (n : Ordinal) = vonNeumann n` and `constructible Ordinal.omega0 = vonNeumann Ordinal.omega0 = hereditarilyLT ℵ₀`).
4. **Infinite stage cardinalities and strict separation from `ZFSet.powerset`**: exact stage cardinality `(constructible α).card = α.card` for all `Ordinal.omega0 ≤ α` (including `(constructible (Ordinal.omega 1)).card = Cardinal.aleph 1`), and strict inclusion `x.definablePowerset ⊂ x.powerset` for every infinite set `x`, specialized at stage `ω + 1` to `constructible (Ordinal.omega0 + 1) ⊂ vonNeumann (Ordinal.omega0 + 1)`.

**Main declarations**

- `ZFSet.definablePowerset`, `ZFSet.definablePowerset_def`, `ZFSet.mem_definablePowerset_iff`, `ZFSet.mem_definablePowerset_iff_boundedFormula`, `ZFSet.mem_definablePowerset_iff_definable₁`: definable power set $\mathrm{Def}(x)$ and its formula/model-theoretic characterizations.
- `ZFSet.constructible`, `ZFSet.constructible_def`, `ZFSet.constructible_zero`, `ZFSet.constructible_add_one`, `ZFSet.constructible_of_isSuccLimit`, `ZFSet.constructibleClass`, `ZFSet.constructibleClass_def`, `ZFSet.mem_constructibleClass_iff`: Gödel's constructible hierarchy $L_\alpha$ and constructible class $L$.
- `ZFSet.empty_mem_definablePowerset`, `ZFSet.self_mem_definablePowerset`, `ZFSet.sdiff_self_mem_definablePowerset`, `ZFSet.union_mem_definablePowerset`, `ZFSet.inter_mem_definablePowerset`, `ZFSet.sdiff_mem_definablePowerset`, `ZFSet.singleton_mem_definablePowerset`, `ZFSet.insert_mem_definablePowerset`, `ZFSet.upair_mem_definablePowerset`, `ZFSet.mem_definablePowerset_of_subset_of_finite`, `ZFSet.mem_definablePowerset_of_subset_of_card_lt_aleph0`, `ZFSet.definablePowerset_eq_powerset_of_card_lt_aleph0`: Boolean and finite-subset closure of $\mathrm{Def}(x)$.
- `ZFSet.IsTransitive.subset_definablePowerset`, `ZFSet.IsTransitive.definablePowerset`, `ZFSet.card_definablePowerset_le`: transitivity preservation and first-order syntax cardinal bound for $\mathrm{Def}(x)$.
- `ZFSet.thetaOrd`, `ZFSet.isDelta0_thetaOrd`, `ZFSet.realize_thetaOrd_zfSet_iff`, `ZFSet.realize_thetaOrd_iff_isOrdinal`: parameter-free $\Delta_0$ formula characterizing von Neumann ordinals inside any transitive class.
- `ZFSet.isTransitive_constructible`, `ZFSet.constructible_subset_vonNeumann`, `ZFSet.constructible_mem_of_lt`, `ZFSet.constructible_subset_of_le`, `ZFSet.constructible_strictMono`, `ZFSet.constructible_injective`, `ZFSet.toZFSet_subset_constructible`, `ZFSet.toZFSet_mem_constructible_add_one`, `ZFSet.sep_isOrdinal_constructible`, `ZFSet.toZFSet_mem_constructible_iff`, `ZFSet.rank_constructible`, `ZFSet.toZFSet_mem_constructibleClass`, `ZFSet.isOrdinal_mem_constructibleClass`, `ZFSet.constructible_natCast`, `ZFSet.constructible_omega0`, `ZFSet.constructible_omega0_eq_hereditarilyLT_aleph0`: cumulative, ordinal, and finite/$\omega$-stage properties of $L_\alpha$.
- `ZFSet.card_constructible_of_omega0_le`, `ZFSet.card_constructible_omega_one`, `ZFSet.definablePowerset_ssubset_powerset_of_lt_two_power`, `ZFSet.definablePowerset_ssubset_powerset_of_aleph0_le_card`, `ZFSet.constructible_omega0_add_one_ssubset_vonNeumann`: infinite stage cardinalities and strict separation between $\mathrm{Def}(x)$ and $\mathcal{P}(x)$.

**Literature-linked results**

- *theorem, exact match* — Proves transitivity, rk(L_α) = α, L_ω = V_ω = H(ℵ₀), |L_α| = |α| for infinite ordinals α, and strict separation L_{ω+1} ⊊ V_{ω+1}. (7 declarations; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*


### Transitive Closures, Transitive Classes, and Lévy Bounded Absoluteness

`PaperLib.SetTheory.InnerModel.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/Defs.lean) · 90 public theorems · 19 definitions · 1,004 lines

Foundational set-theoretic syntax and bounded-quantifier absoluteness over `ZFSet.{u}` and `ZFClass.{u}`:

1. **Transitive closures (`ZFSet.transitiveClosure`) and `ZFSet.omega`**: minimality, recursive unfolding, `ZFSet.Hereditarily`, and concrete transitivity witnesses, building on `PaperLib.SetTheory.CumulativeHierarchy.TransitiveClosure`.
2. **Transitive classes and end-extensions (`ZFClass.IsTransitiveClass`, `ZFClass.IsEndExtension`)**: downward `∈`-closure, transitive-closure criteria, lattice closures, and end-extensions.
3. **First-order language of set theory (`FirstOrder.Language.set`)**: $\mathcal{L}_{\in}$ of cardinality `1`, relational/set/class structures, `Term.bdMem`, `BoundedFormula.bdAll` / `bdEx`, and inclusion embeddings.
4. **Lévy $\Delta_0 / \Sigma_1 / \Pi_1$ hierarchy and absoluteness**: `IsDelta0`, `IsSigma1`, `IsPi1`, syntactic closures, end-extension and transitive-class absoluteness, and sharpness counterexamples.

**Main declarations**

- `ZFSet.exists_nonempty_isTransitive`, `ZFSet.exists_nonempty_not_isTransitive` (`ZFSet.transitiveClosure` and its calculus, including `ZFSet.transitiveClosure_subset`, are re-exported from `PaperLib.SetTheory.CumulativeHierarchy.TransitiveClosure`).
- `ZFClass.IsTransitiveClass`, `ZFClass.isTransitiveClass_iff_forall_subset`, `ZFClass.isTransitiveClass_iff_forall_transitiveClosure_subset`, `ZFClass.IsEndExtension`, `ZFClass.IsTransitiveClass.isEndExtension`, `ZFClass.IsTransitiveClass.isEndExtension_univ`.
- `FirstOrder.Language.setRel`, `FirstOrder.Language.set`, `FirstOrder.Language.memSymb`, `FirstOrder.Language.set.card_eq_one`, `FirstOrder.Language.setStructureOfRel`, `FirstOrder.Language.Term.bdMem`, `FirstOrder.Language.Term.realize_liftAt_one_self`, `FirstOrder.Language.BoundedFormula.bdAll`, `FirstOrder.Language.BoundedFormula.bdEx`, `ZFClass.inclusionEmbedding`, `ZFClass.subtypeEmbedding`, `ZFClass.realize_term_inclusion`, `ZFClass.isUpairFormula`, `ZFClass.realize_isUpairFormula`.
- `FirstOrder.Language.BoundedFormula.IsDelta0`, `FirstOrder.Language.BoundedFormula.IsSigma1`, `FirstOrder.Language.BoundedFormula.IsPi1`, `ZFClass.IsUpwardAbsolute`, `ZFClass.IsDownwardAbsolute`, `ZFClass.IsAbsolute`, `FirstOrder.Language.BoundedFormula.IsQF.isDelta0`, `FirstOrder.Language.BoundedFormula.IsDelta0.isAbsolute_of_isEndExtension`, `FirstOrder.Language.BoundedFormula.IsDelta0.realize_subtype_iff`, `FirstOrder.Language.BoundedFormula.IsSigma1.isUpwardAbsolute_of_isEndExtension`, `FirstOrder.Language.BoundedFormula.IsPi1.isDownwardAbsolute_of_isEndExtension`, `ZFClass.exists_delta0_not_isAbsolute`, `ZFClass.exists_sigma1_not_isDownwardAbsolute_of_isTransitive`.

**Literature-linked results**

- *theorem, exact match* — Proves full absoluteness of Δ₀, upward absoluteness of Σ₁, and downward absoluteness of Π₁ along end-extensions and transitive classes, with a counterexample showing Σ₁ fails downward absoluteness. (7 declarations; Lévy 1965)

**Sources**: [Lévy 1965](https://doi.org/10.1090/memo/0057), *A hierarchy of formulas in set theory*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*


### Finite-Walk Iteration and Arithmetic Definability over ZF Models

`PaperLib.SetTheory.InnerModel.FiniteWalkDefinability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/FiniteWalkDefinability.lean) · 32 public theorems · 2 definitions · 672 lines

Order and lattice identities for finite von Neumann ordinals `ZFSet.zfNat`, a compositional API for first-order definable terms (`ZFClass.IsDefTerm`) and bounded-quantifier combinators over any class `M : ZFClass.{u}`, and a general finite-walk iteration schema (`isClassDefinable_natIterate`) yielding first-order class-definability of multiplication by $2$, multiplication by $4$, and Szudzik pairing `Nat.pair` over every transitive $\mathrm{ZF}$-model `M`, proved under standard Lean axioms (following T. Jech, *Set Theory*, 3rd Millennium ed., Springer, 2003, Chapters 13 and 25).

**Main declarations**

- `ZFSet.zfNat_subset_zfNat_iff`, `ZFSet.zfNat_union`, `ZFSet.zfNat_inter`.
- `ZFClass.IsDefTerm`, `ZFClass.isDefTerm_def`, `ZFClass.isDefTerm_iff`, `ZFClass.isDefTerm_var`, `ZFClass.isDefTerm_const`, `ZFClass.isDefTerm_empty`, `ZFClass.isDefTerm_zfNat`, `ZFClass.IsDefTerm.wk`, `ZFClass.isDefTerm_binop`, `ZFClass.IsDefTerm.pair`, `ZFClass.IsDefTerm.insertTerm`, `ZFClass.IsDefTerm.succ`, `ZFClass.IsDefTerm.quad`, `ZFClass.isClassDefinable_isUnion`, `ZFClass.IsDefTerm.union`.
- `ZFClass.IsClassDefinable.substHead`, `ZFClass.IsClassDefinable.comp₂`, `ZFClass.IsClassDefinable.comp₃`, `ZFClass.IsClassDefinable.comp₄`, `ZFClass.IsDefTerm.eq`, `ZFClass.IsDefTerm.mem`, `ZFClass.IsDefTerm.sub`, `ZFClass.IsClassDefinable.ex_mem`, `ZFClass.IsClassDefinable.all_mem`, `ZFClass.IsClassDefinable.ex_omega`, `ZFClass.IsClassDefinable.ex_zfNat`.
- `ZFClass.isClassDefinable_natIterate`, `ZFClass.isClassDefinable_two_mul`, `ZFClass.isClassDefinable_four_mul`, `ZFClass.isClassDefinable_natPair`.

**Literature-linked results**

- *theorem, close match* — Proves that finite-step iteration along ω (encoded by finite witness functions) and basic arithmetic pairing operations are first-order class-definable in any transitive ZF model. (4 declarations; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Fraenkel–Mostowski Permutation Models of Set Theory with Atoms

`PaperLib.SetTheory.InnerModel.FraenkelMostowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/FraenkelMostowski.lean) · 108 public theorems · 16 definitions · 1,173 lines

General theory of Fraenkel–Mostowski permutation models $\mathcal{V}(\mathcal{G}, I)$ over a ZFA universe `PaperLib.SetTheory.ZFASet.{u} U` associated to a subgroup `G : Subgroup (Equiv.Perm U)` of atom permutations and a `G`-normal ideal `I : Set (Set U)` of supports (under standard Lean axioms):

1. **Normal ideals, stabilizers, supports, slices, and $\mathcal{V}(\mathcal{G}, I)$**: `PaperLib.SetTheory.ZFASet.IsNormalIdeal`, `PaperLib.SetTheory.ZFASet.IsProperNormalIdeal`, finite union closure, `PaperLib.SetTheory.ZFASet.atomsSubset`, pointwise stabilizers `PaperLib.SetTheory.ZFASet.fixSubgroup`, symmetry subgroups `PaperLib.SetTheory.ZFASet.symSubgroup`, `PaperLib.SetTheory.ZFASet.IsSupportedBy`, `PaperLib.SetTheory.ZFASet.IsSymmetric`, `E`-supported slices `PaperLib.SetTheory.ZFASet.supportedSlice`, and the hereditarily symmetric class `PaperLib.SetTheory.ZFASet.permModel`.
2. **Stabilizer conjugation and slice preservation**: intersection and conjugation laws for `fixSubgroup` and `symSubgroup`, support transport along `G`, and preservation of `supportedSlice` under `E`-supported ZFA functions and injections.
3. **Fraenkel–Mostowski ZFA Model Theorem**: transitivity, `G`-invariance, containment of pure sets and atoms, set extensionality, Foundation, closure under ZFA set and function constructors, relativized power sets `PaperLib.SetTheory.ZFASet.powersetIn`, Infinity, the first-order language `PaperLib.SetTheory.ZFASet.zfaLang`, equivariance of truth `PaperLib.SetTheory.ZFASet.realize_smul_iff`, and supported/first-order Separation and Replacement.
4. **Absoluteness of finite ZFA sets and sequences**: `PaperLib.SetTheory.ZFASet.IsZFAFinite`, `PaperLib.SetTheory.ZFASet.IsZFAFiniteIn`, Boolean/subset/image closure, non-finiteness of `ZFSet.omega`, finite subset inclusion in `permModel G I`, finite sequence inclusion `PaperLib.SetTheory.ZFASet.IsZFAFunc.mem_permModel_of_nat`, and finiteness absoluteness `PaperLib.SetTheory.ZFASet.isZFAFiniteIn_permModel_iff`.

**Main definitions**

- `PaperLib.SetTheory.ZFASet.IsNormalIdeal`, `PaperLib.SetTheory.ZFASet.IsProperNormalIdeal`, `PaperLib.SetTheory.ZFASet.atomsSubset`, `PaperLib.SetTheory.ZFASet.fixSubgroup`, `PaperLib.SetTheory.ZFASet.symSubgroup`, `PaperLib.SetTheory.ZFASet.IsSupportedBy`, `PaperLib.SetTheory.ZFASet.IsSymmetric`, `PaperLib.SetTheory.ZFASet.supportedSlice`, `PaperLib.SetTheory.ZFASet.permModel`.
- `PaperLib.SetTheory.ZFASet.powersetIn`, `PaperLib.SetTheory.ZFASet.ZFARel`, `PaperLib.SetTheory.ZFASet.zfaLang`, `PaperLib.SetTheory.ZFASet.permModelLangEquiv`.
- `PaperLib.SetTheory.ZFASet.ofNat`, `PaperLib.SetTheory.ZFASet.IsZFAFinite`, `PaperLib.SetTheory.ZFASet.IsZFAFiniteIn`.

**Main results**

- `PaperLib.SetTheory.ZFASet.fixSubgroup_union`, `PaperLib.SetTheory.ZFASet.mem_fixSubgroup_image_iff`, `PaperLib.SetTheory.ZFASet.mem_symSubgroup_smul_iff`, `PaperLib.SetTheory.ZFASet.IsSupportedBy.smul`, `PaperLib.SetTheory.ZFASet.IsSupportedBy.dom_of_isZFAFunc`, `PaperLib.SetTheory.ZFASet.IsSupportedBy.zfaApp_mem_supportedSlice`, `PaperLib.SetTheory.ZFASet.mem_supportedSlice_iff_zfaApp_mem_supportedSlice`, `PaperLib.SetTheory.ZFASet.restrict_supportedSlice_isZFAInjection`.
- `PaperLib.SetTheory.ZFASet.mem_permModel_of_mem`, `PaperLib.SetTheory.ZFASet.smul_mem_permModel`, `PaperLib.SetTheory.ZFASet.IsPure.mem_permModel`, `PaperLib.SetTheory.ZFASet.atomsSet_mem_permModel`, `PaperLib.SetTheory.ZFASet.powersetIn_mem_permModel`, `PaperLib.SetTheory.ZFASet.realize_smul_iff`, `PaperLib.SetTheory.ZFASet.sep_mem_permModel_of_supported`, `PaperLib.SetTheory.ZFASet.sep_mem_permModel_of_formula`, `PaperLib.SetTheory.ZFASet.replacement_mem_permModel_of_supported`, `PaperLib.SetTheory.ZFASet.replacement_mem_permModel_of_formula`.
- `PaperLib.SetTheory.ZFASet.IsZFAFinite.subset`, `PaperLib.SetTheory.ZFASet.not_isZFAFinite_omega`, `PaperLib.SetTheory.ZFASet.IsZFAFinite.mem_permModel`, `PaperLib.SetTheory.ZFASet.IsZFAFunc.mem_permModel_of_nat`, `PaperLib.SetTheory.ZFASet.isZFAFiniteIn_permModel_iff`.

**Sources**: [Jech 1973](https://doi.org/10.1016/s0049-237x(08)x7090-9), *The Axiom of Choice*; [Halbeisen 2011](https://doi.org/10.1007/978-1-4471-2173-2), *Combinatorial Set Theory: With a Gentle Introduction to Forcing*; [Howard & Rubin 1998](https://doi.org/10.1090/surv/059), *Consequences of the Axiom of Choice*; [Mostowski 1939](https://doi.org/10.4064/fm-32-1-201-252), *Über die Unabhängigkeit des Wohlordnungssatzes vom Ordnungsprinzip*


### Hereditarily Cardinal-Bounded Sets

`PaperLib.SetTheory.InnerModel.HereditarilyCard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/HereditarilyCard.lean) · 78 public theorems · 3 definitions · 676 lines

This module develops the Zermelo–Fraenkel theory of hereditarily cardinal-bounded sets $H(\kappa)$ and their ambient classes $H_{\mathrm{cls}}(\kappa)$ over `ZFSet` and `ZFClass`:

1. **Core definitions and basic API (`ZFSet.IsHereditarilyLT`, `ZFSet.hereditarilyLTClass`, `ZFSet.hereditarilyLT`)**: recursive hereditary cardinality bounds `< κ`, the class $H_{\mathrm{cls}}(\kappa)$ of all sets of hereditary cardinality `< κ`, and the rank-bounded set $H(\kappa) = \{x \in V_{\mathrm{ord}(\kappa)} \mid x \in H_{\mathrm{cls}}(\kappa)\}$.
2. **General cardinal properties, ordinal containment, and small-cardinal evaluations**: monotonicity in `κ`, transitivity, downward closure under subsets, separation, binary intersections, and set differences, unconditional ordinal containment `α.toZFSet ∈ hereditarilyLT κ ↔ α < κ.ord` and foundation rank `(hereditarilyLT κ).rank = κ.ord`, exact evaluations at `0` and `1` (`hereditarilyLT 0 = ∅`, `hereditarilyLT 1 = {∅}`), and nontrivial positive and negative witnesses at `ℵ₀`.
3. **Structure of $H(\kappa)$ for regular infinite cardinals**: equivalence between `IsHereditarilyLT κ x` and the iterated-union transitive-closure size bound `(⋃ n : ℕ, ZFSet.sUnion^[n] x).card < κ`, automatic foundation-rank bound `x.rank < κ.ord` and class identity `(hereditarilyLT κ : ZFClass) = hereditarilyLTClass κ`, the `< κ`-sized subset criterion `x ∈ hereditarilyLT κ ↔ x ⊆ hereditarilyLT κ ∧ x.card < κ`, and closure of `hereditarilyLT κ` under `∅`, singletons, `insert`, binary unions, Kuratowski ordered pairs, unary unions `ZFSet.sUnion`, and `< κ`-indexed `range` and `⋃`.
4. **Von Neumann stage identifications and cardinalities**: equality `hereditarilyLT κ = vonNeumann κ.ord` whenever `κ` is a regular strong limit cardinal, yielding both `hereditarilyLT ℵ₀ = vonNeumann Ordinal.omega0` ($H(\aleph_0) = V_\omega$) with `(hereditarilyLT ℵ₀).card = ℵ₀` and `hereditarilyLT κ = vonNeumann κ.ord` with `(hereditarilyLT κ).card = κ` for strongly inaccessible cardinals `κ`.

**Main declarations**

- `ZFSet.IsHereditarilyLT`, `ZFSet.isHereditarilyLT_def`, `ZFSet.isHereditarilyLT_iff`: hereditary `< κ` cardinality predicate on `ZFSet`.
- `ZFSet.hereditarilyLTClass`, `ZFSet.hereditarilyLTClass_def`, `ZFSet.mem_hereditarilyLTClass_iff`: the class $H_{\mathrm{cls}}(\kappa)$ of all sets of hereditary cardinality `< κ`.
- `ZFSet.hereditarilyLT`, `ZFSet.hereditarilyLT_def`, `ZFSet.mem_hereditarilyLT_iff`: the ZFC set $H(\kappa) = \{x \in V_{\mathrm{ord}(\kappa)} \mid x \in H_{\mathrm{cls}}(\kappa)\}$.
- `ZFSet.IsHereditarilyLT.mono`, `ZFSet.hereditarilyLTClass_mono`, `ZFSet.hereditarilyLT_mono`, `ZFSet.IsHereditarilyLT.of_mem`, `ZFSet.IsHereditarilyLT.of_subset`, `ZFSet.isTransitive_hereditarilyLT`: monotonicity, transitivity, and downward subset closure.
- `ZFSet.not_isHereditarilyLT_zero`, `ZFSet.hereditarilyLT_zero`, `ZFSet.isHereditarilyLT_one_iff`, `ZFSet.hereditarilyLT_one`: boundary evaluations at `0` and `1`.
- `ZFSet.toZFSet_mem_hereditarilyLT_iff`, `ZFSet.rank_hereditarilyLT`, `ZFSet.le_card_hereditarilyLT`: ordinal membership, exact foundation rank, and cardinal lower bound for `hereditarilyLT κ`.
- `ZFSet.isTransitiveClass_hereditarilyLTClass`, `ZFSet.isHereditarilyLT_iff_card_transitiveClosure_lt`, `ZFSet.isHereditarilyLT_iff_card_iUnion_iterate_sUnion_lt`: transitivity of `hereditarilyLTClass κ` and characterization of `IsHereditarilyLT κ x` for regular `κ` via `x.transitiveClosure.card < κ`.
- `ZFSet.IsHereditarilyLT.rank_lt_ord`, `ZFSet.mem_hereditarilyLT_iff_of_isRegular`, `ZFSet.coe_hereditarilyLT_eq_hereditarilyLTClass`, `ZFSet.mem_hereditarilyLT_iff_subset_and_card_lt`: regular-cardinal rank bound, set-sizedness of `hereditarilyLTClass κ`, and `< κ`-sized subset characterization.
- `ZFSet.hereditarilyLT_eq_vonNeumann_of_isRegular_of_isStrongLimit`, `ZFSet.hereditarilyLT_aleph0`, `ZFSet.card_hereditarilyLT_aleph0`, `ZFSet.hereditarilyLT_of_isInaccessible`, `ZFSet.card_hereditarilyLT_of_isInaccessible`: exact identifications $H(\aleph_0) = V_\omega$ and $H(\kappa) = V_{\mathrm{ord}(\kappa)}$ for strongly inaccessible `κ`, together with their cardinalities.

**Literature-linked results**

- *theorem, exact match* — Proves transitivity, rk(H(κ)) = κ, the subset-and-cardinality criterion for regular κ, H(ℵ₀) = V_ω (countable), and H(κ) = V_κ for strongly inaccessible κ. (8 declarations; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Forcing Truth Lemma, Maximal Principle, and Shelah's Forcing Elementarity Theorem

`PaperLib.SetTheory.InnerModel.HereditarilyElementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/HereditarilyElementary.lean) · 5 public theorems · 5 definitions · 1,393 lines

For a transitive $\mathrm{ZFC}$-model class `V`, a $V$-regular cardinal $\theta > \omega$, and a forcing preorder $\mathbb{P} = (pSet, leSet, one) \in H_\theta^V$, this module proves the Forcing Truth Lemma and Maximal Principle for $H_\theta^V$, characterizes $\Vdash_{\mathbb{P}}$ inside $H_\theta^V$ via transitive-closure tables, and establishes **Shelah's Forcing Elementarity Theorem** ([Shelah, *Proper and Improper Forcing*, Theorem III.2.11]): if $M \prec H_\theta^V$ (`ZFClass.IsElementaryEmbedding M (V.modelHereditarilyLT θ) id`) with $pSet, leSet \in M$ and $G$ is $V$-generic over $\mathbb{P}$, then $M[G] \prec H_\theta^V[G]$.

**Main declarations**

- `ZFClass.IsZFCModel.pfa_truth_modelHereditarilyLT_iff`: Forcing Truth Lemma for $H_\theta^V[G]$.
- `ZFClass.IsZFCModel.exists_uniform_forces_witness_modelHereditarilyLT` and `ZFClass.IsZFCModel.exists_forces_witness_modelHereditarilyLT`: Uniform and pointwise Maximal Principle for $H_\theta^V$.
- `ZFClass.ForcesSubStep` and `ZFClass.IsZFCModel.forcesSub_iff_table_in_modelHereditarilyLT`: internal transitive-closure table characterization of `ForcesSub` in $H_\theta^V$.
- `ZFClass.IsZFCModel.isElementaryEmbedding_genericExtension_of_isElementaryEmbedding`: Shelah's elementarity preservation $M \prec H_\theta^V \implies M[G] \prec H_\theta^V[G]$.

**Literature-linked results**

- *theorem, close match* — Proves the forcing truth lemma, uniform maximal-principle witnesses, and transitive-closure table characterization of forcing inside H_θ^V. (5 declarations; Jech 2003)
- *theorem, exact match* — Exact formalization of Shelah's Forcing Elementarity Theorem (Proper and Improper Forcing, Theorem III.2.11): if M ≺ H_θ^V contains the forcing poset ℙ and G is V-generic, then M[G] ≺ H_θ^V[G]. (1 declaration; Shelah 1998)

**Sources**: [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Hereditarily `< θ` Sets $H_\theta^V$ and $\mathrm{ZFC}^-$ Closure

`PaperLib.SetTheory.InnerModel.HereditarilyLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/HereditarilyLT.lean) · 15 public theorems · 1 definitions · 1,127 lines

For a transitive $\mathrm{ZFC}$-model class `V` and a $V$-regular cardinal $\theta > \omega$, this module defines the class $H_\theta^V$ (`ZFClass.modelHereditarilyLT V θ`) of sets in `V` whose transitive closure has internal $V$-cardinality strictly less than $\theta$, and establishes its transitivity, regularity criterion, $\mathrm{ZFC}^-$ closure (rudimentary closure, closure under transitive closure, and full first-order Comprehension), and internal definability of $H_\theta^V$ and $\Vdash_{H_\theta^V}$ inside `V`, together with the Tarski–Vaught test for inclusion embeddings. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ZFClass.modelHereditarilyLT`: the class $H_\theta^V = \{x \in V \mid |\mathrm{trcl}\{x\}|^V < \theta\}$.

**Main results**

- `ZFClass.isElementaryEmbedding_id_of_tarskiVaught`: Tarski–Vaught test for inclusion embeddings.
- `ZFClass.IsZFCModel.isTransitiveClass_modelHereditarilyLT`: transitivity of $H_\theta^V$.
- `ZFClass.IsZFCModel.empty_mem_modelHereditarilyLT`: $\emptyset \in H_\theta^V$ for $\theta > 1$.
- `ZFClass.IsZFCModel.toZFSet_mem_modelHereditarilyLT_iff`: characterization $\alpha \in H_\theta^V \leftrightarrow \alpha < \theta$.
- `ZFClass.IsZFCModel.not_mem_modelHereditarilyLT_self`: negative witness $\theta \notin H_\theta^V$.
- `ZFClass.IsZFCModel.subset_modelHereditarilyLT_mem_of_modelCard_lt`: regularity criterion $x \in V \wedge x \subseteq H_\theta^V \wedge |x|^V < \theta \implies x \in H_\theta^V$.
- `ZFClass.IsZFCModel.subset_mem_modelHereditarilyLT`: downward closure under subsets in `V`.
- `ZFClass.IsZFCModel.isRudimentaryClosed_modelHereditarilyLT`, `ZFClass.IsZFCModel.trcl_mem_modelHereditarilyLT`, and `ZFClass.IsZFCModel.satisfiesComprehension_modelHereditarilyLT`: $\mathrm{ZFC}^-$ closure.
- `ZFClass.IsZFCModel.mDef_mem_modelHereditarilyLT` and `ZFClass.IsZFCModel.mDef_pfaForces_modelHereditarilyLT`: definability of $H_\theta^V$ and $\Vdash_{H_\theta^V}$ inside `V`.

**Literature-linked results**

- *theorem, close match* — Proves the Tarski–Vaught test for elementary submodels and internal definability of the forcing relation over H_θ^M. (3 declarations; Shelah 1998)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*


### Gödel Constructibility and Jensen Fine Structure

`PaperLib.SetTheory.InnerModel.JensenFineStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/JensenFineStructure.lean) · 37 public theorems · 6 definitions · 557 lines

Formalizes the canonical fine-structural predicates, base-case witnesses, and main theorems for Gödel's constructible universe $L$ and Jensen's hierarchy $(J_\alpha)_{\alpha \in \mathrm{On}}$, together with their combinatorial and cardinal-arithmetic consequences under $V = L$ (all proved under standard Lean axioms):

1. **Fine-structural predicates, base cases, and sharpness**:
- `PaperLib.ZFSet.HasGlobalConstructibleWellOrder`: existence of a parameter-free $\Sigma_1$ global well-ordering $<_L$ on `constructibleClass` with initial segments `jensen α` and exact order types $\omega$ on $J_1$ and $\kappa$ on $J_\kappa$ ($\kappa > \aleph_0$).
- `PaperLib.ZFSet.HasSigmaUniformization`: $\Sigma_n$ uniformization over $(J_\alpha, \in)$, including the base case `PaperLib.ZFSet.hasSigmaUniformization_zero`.
- `PaperLib.ZFSet.IsSigma1SetEmbedding`: $\Sigma_1$-elementary embeddings between set structures, with membership, identity, composition, and the sharpness obstruction `PaperLib.ZFSet.not_isSigma1SetEmbedding_singleton_empty_empty`.
- `PaperLib.ZFSet.jensenSigmaHull`, `PaperLib.ZFSet.IsJensenHullParam`, and `PaperLib.ZFSet.IsStandardJensenParam`: $\Sigma_n$ Skolem hulls and standard parameters $p_n(J_\alpha)$, with monotonicity, base cases, and condensation uniqueness `PaperLib.ZFSet.jensen_condensation_unique`.
- `PaperLib.ZFSet.exists_constructibleClass_superset_Iio`: bounded ordinal covering in $L$.
2. **Main constructibility and fine-structure theorems**:
- $L = J$ (`PaperLib.ZFSet.constructibleClass_eq_jensenClass`), $L \models \mathrm{ZFC}$ (`PaperLib.ZFSet.isInnerModelZFC_constructibleClass`), $L \models \mathrm{GCH}$ (`PaperLib.ZFSet.satisfiesGCH_constructibleClass`), parameter-free $V = L$ sentence (`PaperLib.ZFSet.exists_constructibility_sentence`), global $\Sigma_1$ well-ordering (`PaperLib.ZFSet.hasGlobalConstructibleWellOrder`), $\Sigma_n$ uniformization (`PaperLib.ZFSet.hasSigmaUniformization_jensen`), standard parameters (`PaperLib.ZFSet.exists_isStandardJensenParam`), and Jensen condensation (`PaperLib.ZFSet.jensen_condensation`).
3. **Combinatorial and cardinal-arithmetic consequences of $V = L$**:
- Stationary diamond (`PaperLib.ZFSet.hasDiamondOn_of_constructibleClass_eq_univ`), Jensen's square (`PaperLib.ZFSet.hasSquare_of_constructibleClass_eq_univ`), $\mathrm{GCH}$ (`PaperLib.ZFSet.gch_of_constructibleClass_eq_univ`), and $\mathrm{CH}$ (`PaperLib.ZFSet.continuum_eq_aleph_one_of_constructibleClass_eq_univ`).

**Main definitions**

- `PaperLib.ZFSet.HasGlobalConstructibleWellOrder`, `PaperLib.ZFSet.HasSigmaUniformization`, `PaperLib.ZFSet.IsSigma1SetEmbedding`, `PaperLib.ZFSet.jensenSigmaHull`, `PaperLib.ZFSet.IsJensenHullParam`, `PaperLib.ZFSet.IsStandardJensenParam`.

**Main results**

- `PaperLib.ZFSet.hasSigmaUniformization_zero`, `PaperLib.ZFSet.isSigma1SetEmbedding_id`, `PaperLib.ZFSet.IsSigma1SetEmbedding.comp`, `PaperLib.ZFSet.not_isSigma1SetEmbedding_singleton_empty_empty`, `PaperLib.ZFSet.jensen_condensation_unique`, `PaperLib.ZFSet.isJensenHullParam_zero_nil`, `PaperLib.ZFSet.isStandardJensenParam_zero`, `PaperLib.ZFSet.exists_constructibleClass_superset_Iio`.
- `PaperLib.ZFSet.constructibleClass_eq_jensenClass`, `PaperLib.ZFSet.isInnerModelZFC_constructibleClass`, `PaperLib.ZFSet.satisfiesGCH_constructibleClass`, `PaperLib.ZFSet.exists_constructibility_sentence`, `PaperLib.ZFSet.hasGlobalConstructibleWellOrder`, `PaperLib.ZFSet.hasSigmaUniformization_jensen`, `PaperLib.ZFSet.exists_isStandardJensenParam`, `PaperLib.ZFSet.jensen_condensation`.
- `PaperLib.ZFSet.hasDiamondOn_of_constructibleClass_eq_univ`, `PaperLib.ZFSet.hasSquare_of_constructibleClass_eq_univ`, `PaperLib.ZFSet.gch_of_constructibleClass_eq_univ`, `PaperLib.ZFSet.continuum_eq_aleph_one_of_constructibleClass_eq_univ`.

**Literature-linked results**

- *theorem, close match* — Gödel's theorems that L models ZFC and GCH, admits a parameter-free V = L characterization and global Sigma_1 well-ordering, and implies GCH and CH under V = L. (8 declarations; Gödel 1940)
- *theorem, close match* — Jensen's fine-structure theorems (L = J, Sigma_n uniformization, standard parameters, condensation) together with stationary Diamond_kappa(S) and Square_kappa under V = L and structural base cases and sharpness. (28 declarations; Jensen 1972)
- *theorem, narrower than source* — Unconditional bounded ordinal covering witness in L for initial segments of ordinals. (1 declaration; Devlin & Jensen 2006)

**Sources**: [Gödel 1940](https://openalex.org/W1781706428), *The Consistency of the axiom of choice and of the generalized continuum-hypothesis with the axioms of set theory*; [Jensen 1972](https://doi.org/10.1016/0003-4843(72)90001-0), *The fine structure of the constructible hierarchy*; [Devlin & Jensen 2006](https://doi.org/10.1007/bfb0079419), *Marginalia to a theorem of Silver*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Continuous Cumulative Filtrations and the Montague–Lévy Reflection Principle

`PaperLib.SetTheory.InnerModel.LevyReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/LevyReflection.lean) · 104 public theorems · 10 definitions · 1,002 lines

Continuous cumulative set filtrations of ZFC classes and the Montague–Lévy reflection principle in full class generality, specialized to $(V_\alpha)_{\alpha \in \mathrm{On}}$ and class rank slices $M_\alpha = M \cap V_\alpha$:

1. **Order-topological club sets of ordinals (`Ordinal.isClosed_iff_dirSupClosed`, `Ordinal.isClub_iff_isClosed_and_not_bddAbove`)**: equivalence of `IsClosed` and `DirSupClosed` on `Ordinal.{u}`, characterization of `IsClub` as `IsClosed s ∧ ¬ BddAbove s`, and negative witnesses.
2. **Continuous cumulative filtrations (`ZFClass.IsCumulativeFiltration`)**: monotone limit- continuous hierarchies exhausting `M : ZFClass.{u}`, finite-set/tuple stage bounds, bounded and indexed supremum continuity, and sharpness of limit continuity.
3. **Reflecting stages and Tarski–Vaught witness closure (`ZFClass.ReflectsFormula`, `ZFClass.HereditarilyReflects`, `ZFClass.ReflectsFormulas`)**: single-formula, hereditary, and finite-list reflection along `W ⊆ M`, quantifier-free and $\Delta_0$ reflection, non-tautology witnesses, and exact universal-subformula witness characterizations.
4. **Montague–Lévy reflection and clubness**: limit reflecting stages above any ordinal, reflection with parameter tuples and restriction of class-parameterized formulas `Formula (M ⊕ Fin n)`, and clubness (`IsClosed`, `¬ BddAbove`, `IsClub`) of reflecting stages.
5. **Canonical filtrations on $V$ and rank slices $M_\alpha = M \cap V_\alpha$**: `ZFClass.isCumulativeFiltration_vonNeumann`, `ZFClass.rankSlice`, `ZFClass.isCumulativeFiltration_rankSlice`, transitivity of `rankSlice M α` for transitive `M`, and club reflection corollaries.

**Main declarations**

- `Ordinal.isClosed_iff_dirSupClosed`, `Ordinal.isClub_iff_isClosed_and_not_bddAbove`, `Ordinal.not_isClub_singleton`, `Ordinal.exists_nonempty_isClosed_not_isClub`.
- `ZFClass.IsCumulativeFiltration`, `ZFClass.IsCumulativeFiltration.coe_subset`, `ZFClass.IsCumulativeFiltration.exists_mem`, `ZFClass.IsCumulativeFiltration.exists_tuple_mem`, `ZFClass.IsCumulativeFiltration.coe_csSup_eq_biUnion`, `ZFClass.IsCumulativeFiltration.iSup_eq_iUnion`, `ZFClass.exists_monotone_iUnion_eq_not_isCumulativeFiltration`.
- `ZFClass.ReflectsFormula`, `ZFClass.HereditarilyReflects`, `ZFClass.ReflectsFormulas`, `ZFClass.HereditarilyReflects.reflectsFormula`, `ZFClass.allSubformulas`, `ZFClass.hereditarilyReflects_iff_forall_allSubformulas`, `ZFClass.reflectsFormulas_iff_forall_allSubformulas`, `ZFClass.exists_not_reflectsFormula`.
- `ZFClass.IsCumulativeFiltration.exists_isSuccLimit_gt_reflectsFormulas`, `ZFClass.IsCumulativeFiltration.exists_gt_reflectsFormula`, `ZFClass.IsCumulativeFiltration.exists_gt_realize_iff_of_params`, `ZFClass.IsCumulativeFiltration.exists_gt_restrict_formula_reflects`, `ZFClass.IsCumulativeFiltration.isClosed_reflectsFormulas`, `ZFClass.IsCumulativeFiltration.not_bddAbove_reflectsFormulas`, `ZFClass.IsCumulativeFiltration.isClub_reflectsFormulas`, `ZFClass.IsCumulativeFiltration.csSup_mem_reflectsFormulas`.
- `ZFClass.isCumulativeFiltration_vonNeumann`, `ZFClass.exists_isSuccLimit_gt_reflectsFormulas_vonNeumann`, `ZFClass.isClub_reflectsFormulas_vonNeumann`, `ZFClass.rankSlice`, `ZFClass.mem_rankSlice_iff`, `ZFClass.coe_rankSlice`, `ZFClass.IsTransitiveClass.isTransitive_rankSlice`, `ZFClass.isCumulativeFiltration_rankSlice`, `ZFClass.exists_isSuccLimit_gt_reflectsFormulas_rankSlice`, `ZFClass.isClub_reflectsFormulas_rankSlice`.

**Literature-linked results**

- *theorem, exact match* — Proves that for any finite list of first-order set-theoretic formulas and any continuous cumulative filtration (including V_α and rank slices M ∩ V_α), the class of reflecting stages is closed and unbounded in On. (9 declarations; Lévy 1960)

**Sources**: [Lévy 1960](https://doi.org/10.2140/pjm.1960.10.223), *Axiom schemata of strong infinity in axiomatic set theory*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Extensional Binary Relations and the Mostowski Transitive Collapse

`PaperLib.SetTheory.InnerModel.MostowskiCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/MostowskiCollapse.lean) · 47 public theorems · 5 definitions · 675 lines

This module extends the universe-polymorphic theory of extensional binary relations (`Relation.IsExtensional`) and Mostowski's transitive collapse (`ZFSet.mostowskiCollapse`, `ZFSet.mostowskiCollapseSet`, `ZFSet.mostowskiCollapseRelIso`), re-exported from `PaperLib.SetTheory.CumulativeHierarchy.MostowskiCollapse`, with inner-model class-level, first-order $\mathcal{L}_{\in}$, rank, and well-order theory over `ZFSet.{u}` and `ZFClass.{u}`:

1. **Universe-polymorphic separation and satisfiability witnesses**: parametric witnesses `Relation.exists_wellFounded_not_isExtensional` and `Relation.exists_wellFounded_and_isExtensional` on arbitrary carriers `α : Type v`.
2. **Mostowski image class, empty-set criteria, and isomorphism invariance**: the range class `ZFSet.mostowskiImage`, subset/emptiness criteria (`ZFSet.mostowskiCollapse_subset_iff`, `ZFSet.mostowskiCollapse_eq_empty_iff`, `ZFSet.mostowskiImage_eq_empty_iff`, `ZFSet.coe_mostowskiCollapseSet_eq_mostowskiImage`, `ZFSet.mostowskiCollapseSet_eq_empty_iff`), and invariance under relation isomorphisms (`RelIso.mostowskiCollapse_apply`, `RelIso.mostowskiImage_eq`, `RelIso.mostowskiCollapseSet_eq`).
3. **Transitivity and foundation rank**: class-level transitivity of `ZFSet.mostowskiImage` (`ZFSet.mem_mostowskiImage_of_mem`, `ZFSet.isTransitiveClass_mostowskiImage`, `ZFSet.sUnion_mostowskiImage_subset`), transitivity of individual collapsed sets under transitive relations (`ZFSet.isTransitive_mostowskiCollapse_of_isTrans`), and equality of foundation rank with well-founded relation rank (`ZFSet.lift_rank_mostowskiCollapse`, `ZFSet.rank_mostowskiCollapse`, `ZFSet.rank_mostowskiCollapseSet`).
4. **Class/$\mathcal{L}_{\in}$ Mostowski isomorphism and converse characterization**: the bundled relation embedding `ZFSet.mostowskiRelEmbedding`, class relation isomorphism `ZFSet.mostowskiRelIso`, first-order $\mathcal{L}_{\in}$-isomorphisms `ZFSet.mostowskiLanguageEquiv` and `ZFSet.mostowskiCollapseSetLanguageEquiv`, formula-realization transfer (`ZFSet.realize_boundedFormula_mostowskiCollapse_iff`, `ZFSet.realize_formula_mostowskiCollapse_iff`), converse criteria (`ZFSet.wellFounded_of_rel_imp_mem`, `ZFSet.small_predecessors_of_injective_of_rel_imp_mem`, `ZFSet.isExtensional_of_range_transitive`), exact characterization equivalences for relations isomorphic to transitive classes and sets (`ZFSet.nonempty_relIso_transitive_zfClass_iff`, `ZFSet.nonempty_relIso_transitive_zfSet_iff`), and sharpness of range transitivity (`ZFSet.exists_injective_rel_iff_mem_not_isExtensional`).
5. **Uniqueness and identity on transitive classes**: uniqueness of transitive membership-preserving collapses (`ZFSet.eq_mostowskiCollapse_of_range_transitive`, `ZFSet.range_eq_mostowskiImage_of_range_transitive`) proved without assuming extensionality of `r` beforehand, and class fixed-point identities (`ZFSet.mostowskiImage_zfSet`, `ZFSet.mostowskiCollapse_subrel_zfClass`, `ZFSet.mostowskiImage_subrel_zfClass`).
6. **Collapse of strict well-orders onto von Neumann ordinals**: ordinality of `ZFSet.mostowskiCollapse` and `ZFSet.mostowskiCollapseSet` for strict well-orders (`ZFSet.isOrdinal_mostowskiCollapse`, `ZFSet.isOrdinal_mostowskiCollapseSet`), rank-type laws, and exact identifications with `(Ordinal.typein r a).toZFSet` and `(Ordinal.type r).toZFSet`.

**Main declarations**

- `Relation.exists_wellFounded_not_isExtensional`, `Relation.exists_wellFounded_and_isExtensional`: universe-polymorphic separation and satisfiability witnesses (`Relation.IsExtensional`, `ZFSet.mostowskiCollapse`, `ZFSet.mostowskiCollapseSet`, and `ZFSet.mostowskiCollapseRelIso` are re-exported from `PaperLib.SetTheory.CumulativeHierarchy.MostowskiCollapse`).
- `ZFSet.mostowskiCollapse_subset_iff`, `ZFSet.mostowskiCollapse_eq_empty_iff`, `ZFSet.mostowskiImage`, `ZFSet.mostowskiImage_def`, `ZFSet.mem_mostowskiImage_iff`, `ZFSet.mostowskiCollapse_mem_mostowskiImage`, `ZFSet.mostowskiImage_eq_empty_iff`, `ZFSet.coe_mostowskiCollapseSet_eq_mostowskiImage`, `ZFSet.mostowskiCollapseSet_eq_empty_iff`, `RelIso.mostowskiCollapse_apply`, `RelIso.mostowskiImage_eq`, `RelIso.mostowskiCollapseSet_eq`: Mostowski's image class, emptiness characterizations, and isomorphism invariance.
- `ZFSet.mem_mostowskiImage_of_mem`, `ZFSet.isTransitiveClass_mostowskiImage`, `ZFSet.sUnion_mostowskiImage_subset`, `ZFSet.isTransitive_mostowskiCollapse_of_isTrans`, `ZFSet.lift_rank_mostowskiCollapse`, `ZFSet.rank_mostowskiCollapse`, `ZFSet.rank_mostowskiCollapseSet`: transitivity of the collapsed range and equality of set-theoretic foundation rank with well-founded relation rank.
- `ZFSet.mostowskiRelEmbedding`, `ZFSet.mostowskiRelIso`, `ZFSet.mostowskiLanguageEquiv`, `ZFSet.mostowskiCollapseSetLanguageEquiv`, `ZFSet.realize_boundedFormula_mostowskiCollapse_iff`, `ZFSet.realize_formula_mostowskiCollapse_iff`, `ZFSet.wellFounded_of_rel_imp_mem`, `ZFSet.small_predecessors_of_injective_of_rel_imp_mem`, `ZFSet.isExtensional_of_range_transitive`, `ZFSet.nonempty_relIso_transitive_zfClass_iff`, `ZFSet.nonempty_relIso_transitive_zfSet_iff`, `ZFSet.exists_injective_rel_iff_mem_not_isExtensional`: Mostowski's relation and $\mathcal{L}_{\in}$ isomorphism theorems, formula-realization transfer, and exact converse characterizations.
- `ZFSet.eq_mostowskiCollapse_of_range_transitive`, `ZFSet.range_eq_mostowskiImage_of_range_transitive`, `ZFSet.mostowskiImage_zfSet`, `ZFSet.mostowskiCollapse_subrel_zfClass`, `ZFSet.mostowskiImage_subrel_zfClass`: uniqueness of transitive collapses and identity on transitive classes.
- `ZFSet.isOrdinal_mostowskiCollapse`, `ZFSet.isOrdinal_mostowskiCollapseSet`, `ZFSet.lift_rank_mostowskiCollapse_of_isWellOrder`, `ZFSet.mostowskiCollapse_eq_toZFSet_typein`, `ZFSet.mostowskiCollapseSet_eq_toZFSet_type`, `ZFSet.lift_rank_mostowskiCollapseSet_of_isWellOrder`: collapse of strict well-orders onto von Neumann ordinals.

**Literature-linked results**

- *theorem, exact match* — Proves the iff characterization of relations isomorphic to transitive classes/sets, uniqueness of both the collapsing map and its transitive image, and identification of collapsed well-orders with von Neumann ordinals. (7 declarations; Mostowski 1949)

**Sources**: [Mostowski 1949](https://doi.org/10.4064/fm-36-1-143-164), *An undecidable arithmetical statement*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Mostowski Collapse Invariance, Lévy Transfer, Transitive-Class Rigidity, and Ordinal Collapses

`PaperLib.SetTheory.InnerModel.MostowskiRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/MostowskiRigidity.lean) · 37 public theorems · 0 definitions · 624 lines

This module develops structural properties of `ZFSet.mostowskiCollapse`, `ZFSet.mostowskiImage`, and `ZFSet.mostowskiCollapseSet` across downward-closed subrelations, inner-model transitive classes, first-order $\mathcal{L}_{\in}$ formulas, and strict well-orders under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Downward-closed subrelations, transitivity, and end-extensions**: invariance of `ZFSet.mostowskiCollapse` on downward-closed `Subrel r p`, characterization of `ZFSet.mostowskiImage (Subrel r p)` and `ZFSet.mostowskiCollapseSet (Subrel r p)`, end-extension (`ZFClass.IsEndExtension`) inclusions, transitive-closure inclusions, and `mostowskiImage_downwardClosed_transitive_simp` on transitive classes.
2. **Extensionality, isomorphism criteria, and Lévy absoluteness transfer**: `mostowskiCollapse_isExtensional_iff_nonempty_relIso`, `mostowskiCollapse_subset_extensional_iff`, `mostowskiCollapse_subset_of_rel_of_isTrans`, `mostowskiCollapse_downwardClosed_injective`, `mostowskiCollapseSet_eq_iff_relIso`, `mostowskiImage_eq_iff_relIso`, and $\Delta_0$, $\Sigma_1$, and $\Pi_1$ realization transfer along `ZFSet.mostowskiCollapse r`.
3. **Isomorphism compatibility and transitive-class rigidity**: compatibility of `RelIso` with `ZFSet.mostowskiRelIso` and `ZFSet.mostowskiLanguageEquiv`, and full rigidity of transitive classes (`transitiveClass_eq_and_relIso_apply_eq`, `transitiveClass_relIso_self_eq_refl`, `transitiveClass_subsingleton_relIso`).
4. **Collapse of strict well-orders onto von Neumann ordinals**: `mostowskiImage_wellOrder_eq_vonNeumannOrd`, `mostowskiImage_wellOrder_iff_rank_lt`, `mostowskiImage_wellOrder_shrink_eq_vonNeumannOrd`, `mostowskiImage_ordinal_lt_eq_isOrdinal`, initial-segment collapses (`mostowskiCollapse_Iio_apply`, `mostowskiCollapseSet_Iio_eq_toZFSet`, `mostowskiImage_Iio_eq_vonNeumannOrd`, `mostowskiCollapse_of_relIso_Iio`), and finite ordinal collapses (`mostowskiImage_fin_eq_vonNeumannOrd`).
5. **Sharpness counterexample**: `exists_nonExtensional_nonInjective_mostowskiCollapse`.

**Main results**

- `PaperLib.SetTheory.InnerModel.mostowskiCollapse_subrel_downwardClosed`, `PaperLib.SetTheory.InnerModel.mostowskiImage_subrel_downwardClosed`, `PaperLib.SetTheory.InnerModel.mem_mostowskiImage_subrel_iff`, `PaperLib.SetTheory.InnerModel.isTransitiveClass_mostowskiImage_subrel`, `PaperLib.SetTheory.InnerModel.isEndExtension_mostowskiImage_subrel`, `PaperLib.SetTheory.InnerModel.isEndExtension_mostowskiImage_univ`, `PaperLib.SetTheory.InnerModel.mostowskiImage_downwardClosed_transitive_simp`, `PaperLib.SetTheory.InnerModel.mem_mostowskiCollapseSet_subrel_iff`, `PaperLib.SetTheory.InnerModel.mostowskiCollapseSet_subrel_subset`, `PaperLib.SetTheory.InnerModel.isEndExtension_mostowskiCollapseSet_subrel`, `PaperLib.SetTheory.InnerModel.mostowskiCollapse_subset_mostowskiImage`, `PaperLib.SetTheory.InnerModel.transitiveClosure_mostowskiCollapse_subset_mostowskiImage`.
- `PaperLib.SetTheory.InnerModel.mostowskiCollapse_isExtensional_iff_nonempty_relIso`, `PaperLib.SetTheory.InnerModel.mostowskiCollapse_subset_extensional_iff`, `PaperLib.SetTheory.InnerModel.mostowskiCollapse_subset_of_rel_of_isTrans`, `PaperLib.SetTheory.InnerModel.mostowskiCollapse_downwardClosed_injective`, `PaperLib.SetTheory.InnerModel.mostowskiCollapseSet_eq_iff_relIso`, `PaperLib.SetTheory.InnerModel.mostowskiImage_eq_iff_relIso`, `PaperLib.SetTheory.InnerModel.realize_delta0_mostowskiCollapse_subtype_iff`, `PaperLib.SetTheory.InnerModel.realize_delta0_mostowskiCollapse_iff`, `PaperLib.SetTheory.InnerModel.realize_sigma1_mostowskiCollapse_upward`, `PaperLib.SetTheory.InnerModel.realize_pi1_mostowskiCollapse_downward`.
- `PaperLib.SetTheory.InnerModel.relIso_mostowskiRelIso_comm`, `PaperLib.SetTheory.InnerModel.relIso_mostowskiLanguageEquiv_comm`, `PaperLib.SetTheory.InnerModel.transitiveClass_eq_and_relIso_apply_eq`, `PaperLib.SetTheory.InnerModel.transitiveClass_relIso_self_eq_refl`, `PaperLib.SetTheory.InnerModel.transitiveClass_subsingleton_relIso`.
- `PaperLib.SetTheory.InnerModel.mostowskiImage_wellOrder_eq_vonNeumannOrd`, `PaperLib.SetTheory.InnerModel.mostowskiImage_wellOrder_iff_rank_lt`, `PaperLib.SetTheory.InnerModel.mostowskiImage_wellOrder_shrink_eq_vonNeumannOrd`, `PaperLib.SetTheory.InnerModel.mostowskiImage_ordinal_lt_eq_isOrdinal`, `PaperLib.SetTheory.InnerModel.mostowskiCollapse_Iio_apply`, `PaperLib.SetTheory.InnerModel.mostowskiCollapseSet_Iio_eq_toZFSet`, `PaperLib.SetTheory.InnerModel.mostowskiImage_Iio_eq_vonNeumannOrd`, `PaperLib.SetTheory.InnerModel.mostowskiCollapse_of_relIso_Iio`, `PaperLib.SetTheory.InnerModel.mostowskiImage_fin_eq_vonNeumannOrd`, `PaperLib.SetTheory.InnerModel.exists_nonExtensional_nonInjective_mostowskiCollapse`.

**Literature-linked results**

- *theorem, exact match* — Downward-closed subrelation collapse invariance, end-extension stability, extensionality and isomorphism criteria, transitive-class rigidity, well-order collapse onto von Neumann ordinals, and sharpness witnesses. (33 declarations; Mostowski 1949; Shepherdson 1951; Jech 2003)
- *theorem, exact match* — Lévy Δ₀-absoluteness, Σ₁ upward absoluteness, and Π₁ downward absoluteness transfer along Mostowski collapse. (4 declarations; Lévy 1965; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Mostowski 1949](https://doi.org/10.4064/fm-36-1-143-164), *An undecidable arithmetical statement*; [Shepherdson 1951](https://doi.org/10.2307/2266389), *Inner models for set theory—Part I*; [Lévy 1965](https://doi.org/10.1090/memo/0057), *A hierarchy of formulas in set theory*


### Class Definability of Oracle Computations and Turing Reducibility

`PaperLib.SetTheory.InnerModel.OracleDefinability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/OracleDefinability.lean) · 4 public theorems · 2 definitions · 605 lines

First-order $\mathcal{L}_{\in}$-class-definability of single-oracle Turing evaluations (`ZFClass.isClassDefinable_oracleEval`), code-witnessed oracle equality (`ZFClass.isClassDefinable_codeEvalEq`), Turing reducibility (`ZFClass.isClassDefinable_turingReducible`), and Turing equivalence (`ZFClass.isClassDefinable_turingEquivalent`) over any transitive $\mathrm{ZF}$-model `M : ZFClass.{u}` under standard Lean axioms (following T. Jech, *Set Theory*, 3rd Millennium ed., Springer, 2003, Chapters 13 and 25, and R. I. Soare, *Recursively Enumerable Sets and Degrees*, Springer, 1987, Chapter III).

**Main declarations**

- `ZFClass.isClassDefinable_oracleEval`, `ZFClass.isClassDefinable_codeEvalEq`, `ZFClass.isClassDefinable_turingReducible`, `ZFClass.isClassDefinable_turingEquivalent`.

**Literature-linked results**

- *theorem, close match* — Proves that Kleene oracle evaluation Φ_e^B(n) ≃ m, Turing reducibility ≤_T, and Turing equivalence ≡_T are first-order class-definable over any transitive ZF model M. (4 declarations; Soare 1987)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively Enumerable Sets and Degrees*


### Permutation Action, Transitive Closure, and Equivariance on ZFA Sets

`PaperLib.SetTheory.InnerModel.PermAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/PermAction.lean) · 119 public theorems · 8 definitions · 1,049 lines

Flags: 3 formalization caveats

Ambient image and internal map combinators, transitive closure, and the canonical recursive action of atom permutations `Equiv.Perm U` on Zermelo–Fraenkel sets with atoms `PaperLib.SetTheory.ZFASet.{u} U` (under standard Lean axioms):

1. **Ambient image constructor and internal ZFA map combinators**: `PaperLib.SetTheory.ZFASet.image`, `PaperLib.SetTheory.ZFASet.zfaFunGraph`, `PaperLib.SetTheory.ZFASet.zfaId`, `PaperLib.SetTheory.ZFASet.zfaInv`, and `PaperLib.SetTheory.ZFASet.zfaComp`, together with sethood, membership, evaluation (`zfaApp`), and preservation of internal functions, injections, and bijections.
2. **Transitive closure (`PaperLib.SetTheory.PZFA.transitiveClosure`, `PaperLib.SetTheory.ZFASet.transitiveClosure`)**: structural pre-set transitive closure, quotient descent, recursive and `Relation.TransGen` membership characterizations, pure-set compatibility, and the atom-disjointness characterization `PaperLib.SetTheory.ZFASet.isPure_iff_disjoint_atomsSet`.
3. **Recursive permutation action (`PaperLib.SetTheory.PZFA.permAct`, `MulAction (Equiv.Perm U) (PaperLib.SetTheory.ZFASet.{u} U)`)**: group action laws, sort preservation (`IsAtom`, `IsSet`), `∈`-automorphism laws, pointwise fixation of pure sets (`smul_ofPure`, `IsPure.smul_eq`), invariance of `atomsSet U`, transposition witness `swap_smul_atom_ne`, and full equivariance of ZFA set, relation, and function constructors.

**Main definitions**

- `PaperLib.SetTheory.ZFASet.image`, `PaperLib.SetTheory.ZFASet.zfaFunGraph`, `PaperLib.SetTheory.ZFASet.zfaId`, `PaperLib.SetTheory.ZFASet.zfaInv`, `PaperLib.SetTheory.ZFASet.zfaComp`.
- `PaperLib.SetTheory.PZFA.transitiveClosure`, `PaperLib.SetTheory.ZFASet.transitiveClosure`.
- `PaperLib.SetTheory.PZFA.permAct`, `PaperLib.SetTheory.ZFASet.instMulActionPerm`.

**Main results**

- `PaperLib.SetTheory.ZFASet.isZFAFunc_zfaFunGraph`, `PaperLib.SetTheory.ZFASet.isZFAInjection_zfaFunGraph`, `PaperLib.SetTheory.ZFASet.isZFABijection_zfaFunGraph`, `PaperLib.SetTheory.ZFASet.isZFABijection_zfaId`, `PaperLib.SetTheory.ZFASet.IsZFABijection.zfaInv`, `PaperLib.SetTheory.ZFASet.IsZFAFunc.zfaComp`, `PaperLib.SetTheory.ZFASet.IsZFAInjection.zfaComp`, `PaperLib.SetTheory.ZFASet.IsZFABijection.zfaComp`.
- `PaperLib.SetTheory.ZFASet.mem_transitiveClosure_iff`, `PaperLib.SetTheory.ZFASet.mem_transitiveClosure_of_mem`, `PaperLib.SetTheory.ZFASet.mem_transitiveClosure_iff_transGen`, `PaperLib.SetTheory.ZFASet.isPure_iff_disjoint_atomsSet`.
- `PaperLib.SetTheory.ZFASet.smul_atom`, `PaperLib.SetTheory.ZFASet.smul_mem_smul_iff`, `PaperLib.SetTheory.ZFASet.mem_smul_iff`, `PaperLib.SetTheory.ZFASet.IsPure.smul_eq`, `PaperLib.SetTheory.ZFASet.smul_ofPure`, `PaperLib.SetTheory.ZFASet.smul_atomsSet`, `PaperLib.SetTheory.ZFASet.swap_smul_atom_ne`, `PaperLib.SetTheory.ZFASet.smul_zfaApp`, `PaperLib.SetTheory.ZFASet.isZFAFunc_smul_iff`, `PaperLib.SetTheory.ZFASet.isZFAInjection_smul_iff`, `PaperLib.SetTheory.ZFASet.isZFABijection_smul_iff`.

**Sources**: [Jech 1973](https://doi.org/10.1016/s0049-237x(08)x7090-9), *The Axiom of Choice*; [Halbeisen 2011](https://doi.org/10.1007/978-1-4471-2173-2), *Combinatorial Set Theory: With a Gentle Introduction to Forcing*; [Mostowski 1939](https://doi.org/10.4064/fm-32-1-201-252), *Über die Unabhängigkeit des Wohlordnungssatzes vom Ordnungsprinzip*


### Fraenkel–Mostowski Permutation Models of ZFA

`PaperLib.SetTheory.InnerModel.PermutationModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/PermutationModel.lean) · 115 public theorems · 39 definitions · 965 lines

This module constructs Fraenkel–Mostowski permutation models `PaperLib.SetTheory.PermModel.{u} G A` inside `PaperLib.SetTheory.ZFASet.{u} A` (under standard Lean axioms) induced by a group `G` acting on a type of atoms `A : Type u` under the normal filter generated by finite pointwise stabilizers, establishing internal ZFA constructors, absoluteness of finite subsets and `HF(X)`, the equivariant map bridge for internal functions, Jech's uniform-support criterion for internal well-orderability, and failure of well-orderability of the atom set in the Fraenkel model over `ℕ`.

**Main definitions**

- `PaperLib.SetTheory.pointwiseStab`, `PaperLib.SetTheory.finPointwiseStab`: pointwise stabilizers of arbitrary subsets and finite atom supports.
- `PaperLib.SetTheory.ZFASet.HasFiniteSupport`, `PaperLib.SetTheory.ZFASet.IsHereditarilySymmetric`: finite-support and hereditary symmetry predicates on `ZFASet.{u} A`.
- `PaperLib.SetTheory.PermModel`: the Fraenkel–Mostowski permutation model, with internal ZFA constructors (`atom`, `atoms`, `empty`, `singleton`, `upair`, `pair`, `sUnion`, `union`, `inter`, `sdiff`, `prod`, `ofOrdinal`, `ofFinset`, `powersetPerm`, `sepPerm`, `orbitPerm`) and absolute `finSubsets`, `finSubsetsLe`, `hfStage`, and `hereditarilyFinite`.
- `PaperLib.SetTheory.PermModel.IsInternalFunc`, `PaperLib.SetTheory.PermModel.IsInternalInj`, `PaperLib.SetTheory.PermModel.mkInternalFunc`: internal functions and injections.
- `PaperLib.SetTheory.PermModel.IsWellOrderable`, `PaperLib.SetTheory.PermModel.IsSupportSet`: internal well-orderability and ordinal support sets.

**Main results**

- `PaperLib.SetTheory.finPointwiseStab_image_smul`: conjugation law for finite pointwise stabilizers under `G`-translation.
- `PaperLib.SetTheory.PermModel.exists_isInternalFunc_iff`, `PaperLib.SetTheory.PermModel.exists_isInternalInj_iff`: equivariant map characterizations of internal functions and injections.
- `PaperLib.SetTheory.PermModel.isWellOrderable_iff_exists_finPointwiseStab_le`: Jech's uniform-support criterion for internal well-orderability.
- `PaperLib.SetTheory.PermModel.not_isWellOrderable_atoms_nat`: failure of internal well-orderability of the atom set in the basic Fraenkel model over `ℕ`.

**Literature-linked results**

- *theorem, exact match* — Proves that a set X in PermModel G A is internally well-orderable iff there is a single finite set E of atoms whose pointwise stabilizer fixes every element of X. (5 declarations; Jech 1973)
- *theorem, exact match* — Proves that in the basic Fraenkel model over A = ℕ with G = Sym(ℕ), the set of atoms is not internally well-orderable (hence AC fails in ZFA). (1 declaration; Mostowski 1939)

**Sources**: [Mostowski 1939](https://doi.org/10.4064/fm-32-1-201-252), *Über die Unabhängigkeit des Wohlordnungssatzes vom Ordnungsprinzip*; [Jech 1973](https://doi.org/10.1016/s0049-237x(08)x7090-9), *The Axiom of Choice*; [Brunner 1996](https://openalex.org/W1585255196), *75 YEARS OF INDEPENDENCE PROOFS BY FRAENKEL-MOSTOWSKI PERMUTATION MODELS.*


### Real Encoding, Relativized Countability, and Choice-Free Uncountability in Inner Models

`PaperLib.SetTheory.InnerModel.RealEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/RealEncoding.lean) · 60 public theorems · 7 definitions · 753 lines

Flags: 1 formalization caveat

Zermelo–Fraenkel theory of subsets of $\omega$ as reals in `ZFSet.{u}`, the trace $\mathbb{R}^M = \mathcal{P}(\omega) \cap M$ of reals inside a class `M : ZFClass.{u}`, its equivalence with $\{0, 1\}$-valued Baire sequences in $\omega^\omega$, and choice-free countability, Dedekind infinitude, and Cantor's diagonal theorem inside transitive $\mathrm{ZF}$-models, proved under standard Lean axioms (following T. Jech, *Set Theory*, 3rd Millennium ed., Springer, 2003, Chapters 3, 13, and 25):

1. **Subsets of $\omega$ as reals in `ZFSet.{u}` (`ZFSet.natSetToZFSet`, `ZFSet.zfSetToNatSet`)**: mutually inverse Boolean algebra encodings between `Set ℕ` and subsets of `ZFSet.omega`, injectivity, preservation of `∅`, `Set.univ`, unions, intersections, set differences, singletons, insertions, and complements in `ZFSet.omega`, and Cartesian-product decomposition of `ZFSet.baireRealToZFSet (x.indicator 1)`.
2. **Hereditarily finite sets and reals of a class (`ZFClass.realsOf`)**: containment `ZFSet.vonNeumann Ordinal.omega0 ⊆ M` and finite-subset closure in rudimentarily closed classes `M`, `M.realsOf = ZFSet.omega.powerset.sep (· ∈ M) ∈ M`, equivalence `natSetToZFSet x ∈ M ↔ baireRealToZFSet (x.indicator 1) ∈ M` in transitive $\mathrm{ZF}$-models, and `constructibleReals.realsOf = ZFSet.omega.powerset` in $L(\mathbb{R})$.
3. **Set-theoretic surjections, relativized countability, and Cantor's theorem in $\mathrm{ZF}$**: `ZFSet.IsZFSurjection`, `ZFClass.IsOmegaCountableIn`, `ZFClass.IsDedekindInfiniteIn`, choice-free equivalence between injections into `ZFSet.omega` and surjections from `ZFSet.omega` via least preimages on $\omega$, Dedekind infinitude of `M.realsOf`, and choice-free Cantor uncountability `¬ M.IsOmegaCountableIn M.realsOf`.

**Main declarations**

- `ZFSet.zfNat_eq_toZFSet`, `ZFSet.natSetToZFSet`, `ZFSet.zfSetToNatSet`, `ZFSet.zfNat_mem_natSetToZFSet_iff`, `ZFSet.mem_natSetToZFSet_iff`, `ZFSet.mem_zfSetToNatSet_iff`, `ZFSet.zfSetToNatSet_natSetToZFSet`, `ZFSet.natSetToZFSet_zfSetToNatSet`, `ZFSet.natSetToZFSet_subset_omega`, `ZFSet.natSetToZFSet_injective`, `ZFSet.natSetToZFSet_empty`, `ZFSet.natSetToZFSet_univ`, `ZFSet.natSetToZFSet_union`, `ZFSet.natSetToZFSet_inter`, `ZFSet.natSetToZFSet_sdiff`, `ZFSet.natSetToZFSet_compl`, `ZFSet.baireRealToZFSet_indicator_eq`, `ZFSet.natSetToZFSet_mem_constructibleReals`.
- `ZFClass.vonNeumann_omega0_subset_of_isRudimentaryClosed`, `ZFClass.natSetToZFSet_mem_of_finite`, `ZFClass.realsOf`, `ZFClass.realsOf_mem`, `ZFClass.mem_realsOf_iff`, `ZFClass.natSetToZFSet_mem_realsOf_iff`, `ZFClass.exists_natSetToZFSet_eq_of_mem_realsOf`, `ZFClass.empty_mem_realsOf`, `ZFClass.omega_mem_realsOf`, `ZFClass.baireRealToZFSet_indicator_mem_of_natSetToZFSet_mem`, `ZFClass.natSetToZFSet_mem_iff_baireRealToZFSet_indicator_mem`, `ZFClass.realsOf_constructibleReals`, `ZFClass.mem_realsOf_constructibleReals_iff`.
- `ZFSet.IsZFSurjection`, `ZFSet.IsZFBijection.isZFSurjection`, `ZFSet.zfComp_isZFSurjection`, `ZFSet.isFunc_mkFnNat`, `ZFSet.isZFInjection_mkFnNat`, `ZFClass.isClassDefinable_isZFSurjection`, `ZFClass.IsOmegaCountableIn`, `ZFClass.IsDedekindInfiniteIn`, `ZFClass.isOmegaCountableIn_empty`, `ZFClass.IsOmegaCountableIn.mono`, `ZFClass.isOmegaCountableIn_omega`, `ZFClass.isDedekindInfiniteIn_omega`, `ZFClass.isOmegaCountableIn_iff_empty_or_exists_isZFSurjection`, `ZFClass.IsDedekindInfiniteIn.mono`, `ZFClass.IsDedekindInfiniteIn.exists_ne`, `ZFClass.IsDedekindInfiniteIn.nonempty`, `ZFClass.IsDedekindInfiniteIn.not_subsingleton`, `ZFClass.isDedekindInfiniteIn_of_mkFnNat_mem`, `ZFClass.isDedekindInfiniteIn_realsOf`, `ZFClass.not_isOmegaCountableIn_realsOf`.

**Literature-linked results**

- *theorem, exact match* — Defines internal surjections, countability, and Dedekind infinitude in a transitive ZF model M without AC, and proves Cantor's diagonal theorem that ℝ^M is Dedekind-infinite and uncountable in M. (5 declarations; Jech 2003)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Dedekind 1961](https://doi.org/10.1007/978-3-663-02788-1), *Was sind und was sollen die Zahlen?*


### Computability Closure and Internal Turing Degrees in Transitive ZF Models

`PaperLib.SetTheory.InnerModel.TuringAbsoluteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/TuringAbsoluteness.lean) · 90 public theorems · 12 definitions · 1,236 lines

Flags: 4 formalization caveats

Computability-theoretic closure and internal Turing-degree structure over any transitive $\mathrm{ZF}$-model `M : ZFClass.{u}`, proved under standard Lean axioms (cf. T. Jech, *Set Theory*, 3rd Millennium ed., Springer, 2003, Ch. 13 and 25; R. I. Soare, *Recursively Enumerable Sets and Degrees*, Springer, 1987, Ch. III):

1. Closure of `M.realsOf` under $\le_{\mathrm{T}}$, computable sets, complements, joins, jump, iterated jumps, and $\omega$-jump, with class-definability of `jump` and `omegaJump`.
2. Internal countable joins `ZFSet.zfJoinReals`, closure in `M.realsOf`, and slice reductions.
3. Internal cones `M.turingIicReals`, degrees `M.turingDegreeOfIn` and `M.turingDegreesOf`, definable orderings `M.turingDegreeLe`/`Lt`, upper cones `M.turingUpperCone`, suprema, jump, $\omega$-jump, functional graphs `M.turingDegree{Jump,OmegaJump}Fn`, and separation witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`natSetToZFSet_mem_of_turingReducible`, `natSetToZFSet_mem_of_computablePred`, `natSetToZFSet_compl_mem`, `natSetToZFSet_turingJoin_mem`, `natSetToZFSet_jump_mem`, `isClassDefinable_natSetJump`, `natSetToZFSet_iterate_jump_mem`, `natSetToZFSet_omegaJump_mem`, `isClassDefinable_natSetOmegaJump`, `zfJoinReals`, `zfJoinReals_def`, `zfJoinReals_subset_omega`, `mem_zfJoinReals_iff`, `pair_mem_zfJoinReals_iff`, `turingReducible_zfJoinReals_of_pair_mem`, `turingReducible_zfJoinReals_of_isFunc`, `turingReducible_zfJoinReals_of_isZFSurjection`, `zfJoinReals_mem`, `turingIicReals`, `turingIicReals_def`, `mem_turingIicReals_iff`, `turingIicReals_mem`, `isOmegaCountableIn_turingIicReals`, `turingDegreeOfIn`, `turingDegreeOfIn_def`, `mem_turingDegreeOfIn_iff`, `self_mem_turingDegreeOfIn`, `turingDegreeOfIn_nonempty`, `turingDegreeOfIn_mem`, `turingDegreeOfIn_eq_iff`, `turingDegreeOfIn_natSetToZFSet_eq_iff`, `turingDegreeOfIn_subset_turingIicReals`, `isOmegaCountableIn_turingDegreeOfIn`, `isClassDefinable_turingDegreeOfIn`, `turingDegreesOf`, `turingDegreesOf_def`, `mem_turingDegreesOf_iff`, `turingDegreeOfIn_mem_turingDegreesOf`, `turingDegreesOf_mem`, `turingDegreesOf_nonempty` …

**Literature-linked results**

- *theorem, exact match* — Proves that the reals ℝ^M of any transitive ZF model M are downward closed under ≤_T and closed under binary joins, countable internal joins, Turing jumps, and the ω-jump. (7 declarations; Jech 2003)
- *theorem, exact match* — Proves internal countability of lower Turing cones, upper-semilattice join properties, directedness of upper cones, and strict increase d &lt; d' &lt; d^(ω) inside any transitive ZF model. (9 declarations; Soare 1987)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively Enumerable Sets and Degrees*


### Turing Determinacy, Real Choice Principles, and Martin's Theorem

`PaperLib.SetTheory.InnerModel.TuringDeterminacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/TuringDeterminacy.lean) · 17 public theorems · 7 definitions · 1,170 lines

This module develops internal Turing determinacy $\mathrm{TD}^M$, countable and dependent choice for sets of reals ($\mathrm{AC}_\omega(\mathbb{R})^M$ and $\mathrm{DC}(\mathbb{R})^M$), choice implications ($\mathrm{DC}^M \implies \mathrm{DC}(\mathbb{R})^M \implies \mathrm{AC}_\omega(\mathbb{R})^M$) inside transitive $\mathrm{ZF}$-models, a choice-based refutation of $\mathrm{TD}^V$ in the ambient universe $V$, and Martin's cone theorem ($\mathrm{AD}^M \implies \mathrm{TD}^M$), all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ZFClass.SatisfiesTuringDeterminacy`: internal Turing determinacy $\mathrm{TD}^M$ — every subset $A \in M$ of `M.turingDegreesOf` contains or is disjoint from an internal upper Turing cone `M.turingUpperCone d`.
- `ZFClass.SatisfiesCountableChoiceReals`: countable choice for reals $\mathrm{AC}_\omega(\mathbb{R})^M$ inside a class `M`.
- `ZFClass.SatisfiesDependentChoicesReals`: dependent choices for reals $\mathrm{DC}(\mathbb{R})^M$ inside a class `M`.

**Main results**

- **Axiom unfoldings**: `ZFClass.satisfiesTuringDeterminacy_def`, `ZFClass.satisfiesTuringDeterminacy_iff`, `ZFClass.satisfiesCountableChoiceReals_def`, `ZFClass.satisfiesCountableChoiceReals_iff`, `ZFClass.satisfiesDependentChoicesReals_def`, `ZFClass.satisfiesDependentChoicesReals_iff`.
- **Real choice witnesses and implications**: `ZFClass.satisfiesCountableChoiceReals_univ`, `ZFClass.satisfiesDependentChoicesReals_univ`, `ZFClass.SatisfiesDependentChoices.satisfiesDependentChoicesReals`, `ZFClass.SatisfiesDependentChoicesReals.satisfiesCountableChoiceReals`.
- **Refutation of $\mathrm{TD}^V$ under Choice**: `ZFClass.not_satisfiesTuringDeterminacy_univ`.
- **Martin's theorem ($\mathrm{AD}^M \implies \mathrm{TD}^M$) and real closure**: `ZFClass.SatisfiesRealDeterminacy.forall_baireRealToZFSet_mem`, `ZFClass.SatisfiesRealDeterminacy.forall_natSetToZFSet_mem`, `ZFClass.SatisfiesRealDeterminacy.realsOf_eq_omega_powerset`, `ZFClass.SatisfiesRealDeterminacy.baireSetToZFSet_univ_mem`, `ZFClass.SatisfiesRealDeterminacy.baireSetToZFSet_mem_of_isClassDefinable`, `ZFClass.SatisfiesRealDeterminacy.satisfiesTuringDeterminacy`.

**Literature-linked results**

- *theorem, exact match* — Proves Martin's 1968 cone theorem inside any transitive ZF model M: relativized Axiom of Determinacy AD^M implies internal Turing determinacy TD^M. (1 declaration; Martin 1968)
- *theorem, exact match* — Textbook co-citation explicitly named in the module docstring (Kechris 1995, Theorem 20.12) for AD ⇒ TD. (1 declaration; Kechris 1995)
- *theorem, exact match* — Monograph co-citation explicitly named in the module docstring (Moschovakis 2009, Exercise 6A.17) for AD ⇒ TD. (1 declaration; Moschovakis 2009)

**Sources**: [Martin 1968](https://doi.org/10.1090/s0002-9904-1968-11995-0), *The axiom of determinateness and reduction principles in the analytical hierarchy*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Zermelo–Fraenkel Sets with Atoms (`PaperLib.SetTheory.PZFA` and `PaperLib.SetTheory.ZFASet`)

`PaperLib.SetTheory.InnerModel.ZFASet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/InnerModel/ZFASet.lean) · 225 public theorems · 40 definitions · 1,473 lines

Flags: 5 formalization caveats

Zermelo–Fraenkel set theory with atoms (urelements) parameterized by a carrier `U : Type u` of atoms, constructed (under standard Lean axioms) as the extensional quotient of inductive pre-sets with atoms:

1. **Pre-sets with atoms (`PaperLib.SetTheory.PZFA`)**: inductive tree representation with `.atom a` leaves and `.set ι f` set nodes, recursive extensional equivalence `PaperLib.SetTheory.PZFA.Equiv`, `PaperLib.SetTheory.PZFA.setoid`, pre-set membership `PaperLib.SetTheory.PZFA.Mem`, well-foundedness `PaperLib.SetTheory.PZFA.mem_wf`, pre-set constructors, and the canonical pure pre-set embedding `PaperLib.SetTheory.PZFA.ofPSet`.
2. **Quotient ZFA universe (`PaperLib.SetTheory.ZFASet`)**: `PaperLib.SetTheory.ZFASet.atom`, `PaperLib.SetTheory.ZFASet.IsAtom`, `PaperLib.SetTheory.ZFASet.IsSet`, lifted membership `∈`, extensionality on sets `PaperLib.SetTheory.ZFASet.ext_of_isSet`, well-foundedness `PaperLib.SetTheory.ZFASet.mem_wf`, irreflexivity and asymmetry of `∈`, empty set `∅`, sharpness of the `IsSet` hypothesis on extensionality (`PaperLib.SetTheory.ZFASet.atom_ne_empty`, `PaperLib.SetTheory.ZFASet.exists_ne_empty_forall_notMem`), and the set of all atoms `PaperLib.SetTheory.ZFASet.atomsSet`.
3. **Canonical pure-set embedding (`PaperLib.SetTheory.ZFASet.ofPure`, `PaperLib.SetTheory.ZFASet.IsPure`)**: injective membership-preserving embedding `ZFSet.{u} → PaperLib.SetTheory.ZFASet.{u} U`, hereditary characterization `PaperLib.SetTheory.ZFASet.isPure_iff`, and pure retraction `PaperLib.SetTheory.ZFASet.toPure`.
4. **ZFA set constructors and internal functions**: `insert`, `singleton`, `upair`, `sep`, `sUnion`, `union` (`∪`), `inter` (`∩`), `sdiff` (`\`), `powerset`, `range`, Kuratowski `pair`, Cartesian `prod`, `ofPure` compatibility theorems, and internal ZFA partial/total functions, injections, and bijections (`IsZFAPartialFunc`, `zfaDom`, `zfaRan`, `zfaApp`, `IsZFAFunc`, `IsZFAInjection`, `IsZFABijection`) with pure-set equivalence bridges.

**Main definitions**

- `PaperLib.SetTheory.PZFA`, `PaperLib.SetTheory.PZFA.Equiv`, `PaperLib.SetTheory.PZFA.setoid`, `PaperLib.SetTheory.PZFA.Mem`, `PaperLib.SetTheory.PZFA.ofPSet`.
- `PaperLib.SetTheory.ZFASet`, `PaperLib.SetTheory.ZFASet.mk`, `PaperLib.SetTheory.ZFASet.atom`, `PaperLib.SetTheory.ZFASet.IsAtom`, `PaperLib.SetTheory.ZFASet.IsSet`, `PaperLib.SetTheory.ZFASet.atomsSet`, `PaperLib.SetTheory.ZFASet.ofPure`, `PaperLib.SetTheory.ZFASet.IsPure`, `PaperLib.SetTheory.ZFASet.toPure`.
- `PaperLib.SetTheory.ZFASet.singleton`, `PaperLib.SetTheory.ZFASet.upair`, `PaperLib.SetTheory.ZFASet.sep`, `PaperLib.SetTheory.ZFASet.sUnion`, `PaperLib.SetTheory.ZFASet.union`, `PaperLib.SetTheory.ZFASet.inter`, `PaperLib.SetTheory.ZFASet.sdiff`, `PaperLib.SetTheory.ZFASet.powerset`, `PaperLib.SetTheory.ZFASet.range`, `PaperLib.SetTheory.ZFASet.pair`, `PaperLib.SetTheory.ZFASet.prod`, `PaperLib.SetTheory.ZFASet.IsZFAPartialFunc`, `PaperLib.SetTheory.ZFASet.zfaDom`, `PaperLib.SetTheory.ZFASet.zfaRan`, `PaperLib.SetTheory.ZFASet.zfaApp`, `PaperLib.SetTheory.ZFASet.IsZFAFunc`, `PaperLib.SetTheory.ZFASet.IsZFAInjection`, `PaperLib.SetTheory.ZFASet.IsZFABijection`.

**Main results**

- `PaperLib.SetTheory.PZFA.mem_wf`, `PaperLib.SetTheory.ZFASet.ext_of_isSet`, `PaperLib.SetTheory.ZFASet.mem_wf`, `PaperLib.SetTheory.ZFASet.exists_ne_empty_forall_notMem`.
- `PaperLib.SetTheory.ZFASet.ofPure_injective`, `PaperLib.SetTheory.ZFASet.isPure_iff`, `PaperLib.SetTheory.ZFASet.isZFAFunc_ofPure_iff`, `PaperLib.SetTheory.ZFASet.isZFAInjection_ofPure_iff`, `PaperLib.SetTheory.ZFASet.isZFABijection_ofPure_iff`.

**Sources**: [Jech 1973](https://doi.org/10.1016/s0049-237x(08)x7090-9), *The Axiom of Choice*; [Halbeisen 2011](https://doi.org/10.1007/978-1-4471-2173-2), *Combinatorial Set Theory: With a Gentle Introduction to Forcing*; [Fraenkel 1922](https://doi.org/10.1007/bf01457986), *Zu den Grundlagen der Cantor-Zermeloschen Mengenlehre*


