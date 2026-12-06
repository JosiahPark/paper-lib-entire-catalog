# Constructive

Area `PaperLib.Logic.Constructive` of DeepMind's PaperLib: 16 modules, 597 public theorems, 375 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BethTopologicalJankovMedv/BethJankovMedvedev` | 90 | Beth Tree-Bar Semantics, Jankov–de Jongh Splitting, Intermediate Logics, and Medvedev's Lattice |
| `BrouwerTree` | 75 | Constructive Brouwer Tree Ordinals |
| `BrouwerTreeCnf` | 16 | Cantor Normal Form Embedding into Constructive Brouwer Trees |
| `BrouwerTreeExponentiation` | 27 | Constructive Ordinal Exponentiation and `ε₀` for Brouwer Trees |
| `BrouwerTreeModel` | 16 | Set-Theoretic Quotient Model of Brouwer Tree Ordinals |
| `KripkeHeytingDisjunction/KripkeGodelGentzen` | 81 | Kripke–Beth Completeness, Gödel–Dugundji, Disjunction Property, and Negative Translation |
| `Omniscience/BishopReal` | 59 | Constructive Bishop Real Numbers and Choice-Free Omniscience Equivalences |
| `Omniscience/Conat` | 54 | Conatural Numbers and Constructive Omniscience |
| `Omniscience/Principles` | 44 | Constructive Omniscience Principles and Cantor-Space Equivalences |
| `Omniscience/Searchable` | 61 | Omniscient Types, Searchability, and Constructive Reversals |
| `SetoidWType/DependentWType` | 16 | Dependent W-Types (Petersson–Synek Tree Types) |
| `SetoidWType/ECategory` | 18 | Type-Valued Setoids, Extensional Functions, and e-Categories |
| `SetoidWType/PolynomialFunctor` | 4 | Polynomial Endofunctors and Endofunctor Algebras on Setoids |
| `SetoidWType/SetoidFamily` | 11 | Setoid Families, Setoid Fibres, and the Slice Equivalence |
| `Sierpinski` | 12 | Constructive Sierpiński Type and Initial Sigma-Frame |
| `Truncation` | 13 | Universe-Polymorphic Constructive Propositions, Propositional Truncation, and Taboos |

### Beth Tree-Bar Semantics, Jankov–de Jongh Splitting, Intermediate Logics, and Medvedev's Lattice

`PaperLib.Logic.Constructive.BethTopologicalJankovMedv.BethJankovMedvedev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/BethTopologicalJankovMedv/BethJankovMedvedev.lean) · 90 public theorems · 57 definitions · 1,399 lines

This module develops four pillars under standard Lean axioms:

1. **Beth semantics & Kripke–Beth translation**: `BethForces`, `BethHeytingAlg`, `StutterTree`, `stutterRayFlag`, and `bethSemantics_barCovering_intuitionisticCompl`.
2. **Jankov–de Jongh splitting**: `jankovFormula`, `not_heytingValid_jankovFormula_iff`, and `jankovDeJongh_splittingFormula_subframeRefute`.
3. **Intermediate logics `KC`, `LC`, `BD_n`**: `kcLogic`, `lcLogic`, `bdFormula`, `bdLogic`, `kripkeValidOn_bdFormula_iff`, and `dummettLC_smetanichKC_jankovFrame_witness`.
4. **Medvedev's lattice `𝔐`**: `MedvedevDegree`, `massDisjUnion`, `massJoin`, `massDiff`, `CoheytingAlgebra MedvedevDegree`, and `medvedevMassProblem_brouwerianDistLattice`.

**Public declarations** (extracted from source; the module docstring lists none)

`BethForces`, `bethForces_var_of_isUpperSet`, `BethValidIn`, `BethValidOn`, `BethEntails`, `bethClosure_idem`, `not_bethClosure_false`, `BethForces.mono`, `bethClosure_bethForces_iff`, `BethHeytingAlg`, `ext`, `ofUpperSet`, `himpOp`, `valOf`, `mem_eval_valOf_iff`, `eval_valOf_eq_top_iff`, `bethEntails_of_intProvable`, `StutterTree`, `ext`, `last`, `last_mono`, `snoc`, `stutter`, `stutterRayFlag`, `liftVal`, `bethForces_liftVal_iff`, `bethValidIn_liftVal_iff`, `bethSemantics_barCovering_intuitionisticCompl`, `beth_kripke_forkPoset_separation`, `conjFin`, `jankovBinDiagram`, `jankovDiagramFormula`, `jankovFormula`, `eval_jankovDiagramFormula_eq_top_iff`, `not_heytingValid_jankovFormula_self`, `not_heytingValid_jankovFormula_iff`, `jankovFormula_mem_iff_not_le_logic`, `rootOpremum`, `isOpremum_rootOpremum`, `isSubdirectlyIrreducible_dual_upperSet_of_root` …

**Literature-linked results**

- *theorem, close match* — Bar-covering closure of Beth forcing, exact Kripke-to-Beth preservation on StutterTree, intuitionistic completeness of Beth semantics, and ForkPoset separation. (4 declarations; Troelstra & van Dalen 1988)
- *theorem, close match* — Jankov's algebraic and frame splitting theorems and characterization of KC by the Jankov formula of the 3-element fork frame. (4 declarations; Jankov 1968)
- *theorem, close match* — Kripke chain-height characterization of bounded-depth formulas, Jankov-formula generation of Dummett's LC, and strict inclusions IPC &lt; KC &lt; LC &lt; HT &lt; CPC. (3 declarations; Dummett 1959; Gabbay & de Jongh 1974)
- *theorem, exact match* — Medvedev's lattice is a bounded distributive co-Heyting (Brouwerian) algebra whose dual Heyting algebra validates KC (weak excluded middle) while refuting full excluded middle. (3 declarations; Sorbi 1996; Sorbi 1990)

**Sources**: [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Dyckhoff & Negri 2011](https://doi.org/10.1007/s00153-011-0254-7), *Proof analysis in intermediate logics*; [Jankov 1968](https://doi.org/10.1070/im1968v002n05abeh000690), *THE CALCULUS OF THE WEAK "LAW OF EXCLUDED MIDDLE"*; [Dummett 1959](https://doi.org/10.2307/2964753), *A propositional calculus with denumerable matrix*; [Gabbay & de Jongh 1974](https://doi.org/10.2307/2272344), *A sequence of decidable finitely axiomatizable intermediate logics with the disjunction property*; [Sorbi 1996](https://doi.org/10.1017/cbo9780511629167.015), *The Medvedev lattice of degrees of difficulty*; [Sorbi 1990](https://doi.org/10.2307/2274668), *Some remarks on the algebraic structure of the Medvedev Lattice*


### Constructive Brouwer Tree Ordinals

`PaperLib.Logic.Constructive.BrouwerTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/BrouwerTree.lean) · 75 public theorems · 31 definitions · 1,057 lines

This module defines the typeclass `Constructive.BrouwerTree` capturing the quotient inductive-inductive presentation of Brouwer trees `(Brw, ≤)` due to Kraus, Nordvall Forsberg, and Xu (2023), together with its core constructive theory developed without `Classical.choice`:

- classification of ordinals into zero, successor, or limit (`Constructive.BrouwerTree.IsZero`, `IsSucc`, `IsLimit`, `IsZeroOrLimit`, `Brwzl`);
- decidability of finiteness and finite ordinal extraction (`toFin?`, `omega_le_or_lt_omega`);
- well-foundedness, extensionality, and inversion characterizations of `<` and `≤`;
- ordinal addition (`add`), multiplication (`mul`), finite powers (`powNat`), `natEmbed`, and `omega`, constructed relationally via `subsingletonInd` without `Classical.choice`.

**Main declarations**

- `Constructive.BrouwerTree`: typeclass axiomatizing constructive Brouwer trees `(B, ≤)`.
- `Constructive.BrouwerTree.IncreasingSeq`: strictly increasing `ℕ → B` sequences.
- `Constructive.BrouwerTree.classification`: every ordinal is zero, a successor, or a limit.
- `Constructive.BrouwerTree.toFin?`, `Constructive.BrouwerTree.omegaLeOrLtOmega`: constructive decidability of finiteness and natural-number extraction.
- `Constructive.BrouwerTree.lt_wellFounded`, `Constructive.BrouwerTree.lt_extensional`, `Constructive.BrouwerTree.le_antisymm`: order-theoretic foundation.
- `Constructive.BrouwerTree.succ_le_succ_iff`, `Constructive.BrouwerTree.lt_limit_iff`, `Constructive.BrouwerTree.limit_le_succ`, `Constructive.BrouwerTree.limit_le_limit_iff`: characterizations of `≤` and `<`.
- `Constructive.BrouwerTree.natEmbed`, `Constructive.BrouwerTree.omega`, `Constructive.BrouwerTree.add`, `Constructive.BrouwerTree.mul`: constructive ordinal arithmetic.

**Literature-linked results**

- *theorem, close match* — Constructive zero/successor/limit classification, well-foundedness and extensionality of &lt;, order inversion lemmas, and arithmetic laws without Classical.choice. (9 declarations; Kraus, Nordvall Forsberg & Xu 2021)

**Sources**: [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Miller 1976](https://doi.org/10.1017/s0022481200051501), *Normal functions and constructive ordinal notations*; [Kraus, Nordvall Forsberg & Xu 2021](https://doi.org/10.4230/lipics.mfcs.2021.70), *Connecting Constructive Notions of Ordinals in Homotopy Type Theory*


### Cantor Normal Form Embedding into Constructive Brouwer Trees

`PaperLib.Logic.Constructive.BrouwerTreeCnf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/BrouwerTreeCnf.lean) · 16 public theorems · 3 definitions · 369 lines

This module constructs the canonical order embedding `PaperLib.Constructive.BrouwerTree.cnfToBrw` from the classical ordinal segment `Set.Iio (Ordinal.epsilon.{u} 0)` into any constructive `Constructive.BrouwerTree` `B`, factoring through the formal Cantor normal form representation `Order.CantorNormalForm.ofIioEpsilonZero` and constructive `omegaPow`. All definitions and proofs are verified under standard Lean axioms.

**Main definitions**

- `PaperLib.Constructive.BrouwerTree.cnfToBrw`: interpretation of `Set.Iio (Ordinal.epsilon.{u} 0)` in any constructive Brouwer tree `B` by well-founded recursion along formal Cantor normal forms.
- `PaperLib.Constructive.BrouwerTree.cnfToBrwOrderEmbedding`: packaged order embedding `Set.Iio (Ordinal.epsilon.{u} 0) ↪o B` induced by `cnfToBrw`.
- `PaperLib.Constructive.BrouwerTree.IsCnfBelowEpsilonZero`: predicate characterizing Brouwer trees lying in the image of `cnfToBrw`.

**Main results**

- `PaperLib.Constructive.BrouwerTree.lt_omega0_opow_of_lt_epsilon_zero`: `o < ω ^ o` for `o < ε₀`.
- `PaperLib.Constructive.BrouwerTree.mem_ofIioEpsilonZero_lt`: every formal CNF exponent of `x < ε₀` is strictly smaller than `x`.
- `PaperLib.Constructive.BrouwerTree.cnfToBrw_eq_foldr`, `cnfToBrw_zero`, `cnfToBrw_one`, `cnfToBrw_omega0`: recursive unfolding and base-case evaluations of `cnfToBrw`.
- `PaperLib.Constructive.BrouwerTree.cnfToBrw_lt_epsilonZero`, `PaperLib.Constructive.BrouwerTree.cnfToBrw_strictMono`, `PaperLib.Constructive.BrouwerTree.cnfToBrw_mono`, `PaperLib.Constructive.BrouwerTree.cnfToBrw_lt_iff`, `PaperLib.Constructive.BrouwerTree.cnfToBrw_le_iff`, `PaperLib.Constructive.BrouwerTree.cnfToBrw_inj`, `PaperLib.Constructive.BrouwerTree.cnfToBrwOrderEmbedding_apply`: boundedness below `epsilonZero B` and strict order-embedding properties.
- `PaperLib.Constructive.BrouwerTree.isCnfBelowEpsilonZero_cnfToBrw`, `PaperLib.Constructive.BrouwerTree.isCnfBelowEpsilonZero_zero`, `PaperLib.Constructive.BrouwerTree.IsCnfBelowEpsilonZero.lt_epsilonZero`: API for the image predicate `IsCnfBelowEpsilonZero`.

**Literature-linked results**

- *theorem, close match* — Strict order-preservation, order-reflection, and injectivity of the Cantor normal form embedding into constructive Brouwer trees. (7 declarations; Kraus, Nordvall Forsberg & Xu 2021)

**Sources**: Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Kraus, Nordvall Forsberg & Xu 2021](https://doi.org/10.4230/lipics.mfcs.2021.70), *Connecting Constructive Notions of Ordinals in Homotopy Type Theory*


### Constructive Ordinal Exponentiation and `ε₀` for Brouwer Trees

`PaperLib.Logic.Constructive.BrouwerTreeExponentiation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/BrouwerTreeExponentiation.lean) · 27 public theorems · 6 definitions · 511 lines

This module develops constructive ordinal exponentiation base `ω` (`omegaPow`) and the first fixed point `ε₀` (`epsilonZero`) on any `Constructive.BrouwerTree`, without `Classical.choice` (using only `propext` and `Quot.sound` via `subsingletonInd` and `le_antisymm`).

**Main declarations**

- `Constructive.BrouwerTree.mul_one`, `Constructive.BrouwerTree.mul_add`, `Constructive.BrouwerTree.mul_assoc`: unit, right-distributivity, and associativity laws for ordinal multiplication.
- `Constructive.BrouwerTree.omega_mul_le_cancel`: cancellation of left multiplication by `ω`.
- `Constructive.BrouwerTree.omegaPow`: constructive ordinal exponentiation `α ↦ ω^ α`.
- `Constructive.BrouwerTree.omegaPow_strictMono`, `Constructive.BrouwerTree.omegaPow_add`, `Constructive.BrouwerTree.add_omegaPow_eq_of_lt`: order, addition-to-multiplication, and additive principality theorems for `omegaPow`.
- `Constructive.BrouwerTree.omegaTower`, `Constructive.BrouwerTree.epsilonZero`, `Constructive.BrouwerTree.omegaPow_epsilonZero`: the `ω`-tower and fixed point `ε₀ = ω^ ε₀`.

**Literature-linked results**

- *theorem, close match* — Multiplicative associativity and right-distributivity, left-cancellation by omega, homomorphism and additive principality laws of omegaPow, and the fixed-point equation omega^(epsilon_0) = epsilon_0. (8 declarations; Kraus, Nordvall Forsberg & Xu 2021)

**Sources**: [Miller 1976](https://doi.org/10.1017/s0022481200051501), *Normal functions and constructive ordinal notations*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Kraus, Nordvall Forsberg & Xu 2021](https://doi.org/10.4230/lipics.mfcs.2021.70), *Connecting Constructive Notions of Ordinals in Homotopy Type Theory*


### Set-Theoretic Quotient Model of Brouwer Tree Ordinals

`PaperLib.Logic.Constructive.BrouwerTreeModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/BrouwerTreeModel.lean) · 16 public theorems · 10 definitions · 399 lines

This module constructs an explicit type `Constructive.Brw` witnessing `Constructive.BrouwerTree` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- `Constructive.RawBrw`: raw countable well-ordered tree syntax with constructors `zero`, `succ`, `lim`;
- `Constructive.RawLe`: inductively generated partial order on `RawBrw`;
- `Constructive.RawBrw.IsWF`: well-founded strictly-increasing limit condition on `RawBrw`;
- `Constructive.Brw`: quotient of well-founded raw trees by mutual order equivalence `RawLe a b ∧ RawLe b a`;
- `Constructive.instBrouwerTreeBrw`: `BrouwerTree Brw` instance establishing joint satisfiability of the axiomatic QIIT specification.

**Main declarations**

- `Constructive.RawBrw`: raw inductive Brouwer tree syntax.
- `Constructive.RawLe`: inductive order relation on `RawBrw`.
- `Constructive.RawBrw.IsWF`: well-foundedness predicate enforcing strict increasingness at limits.
- `Constructive.Brw`: quotient of well-founded trees by order bisimilarity.
- `Constructive.instBrouwerTreeBrw`: `BrouwerTree` instance on `Brw`.

**Literature-linked results**

- *theorem, close match* — Preorder and limit-simulation inversion properties of RawLe establishing the BrouwerTree axioms on the quotient Brw. (6 declarations; Kraus, Nordvall Forsberg & Xu 2021)

**Sources**: [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Kraus, Nordvall Forsberg & Xu 2021](https://doi.org/10.4230/lipics.mfcs.2021.70), *Connecting Constructive Notions of Ordinals in Homotopy Type Theory*


### Kripke–Beth Completeness, Gödel–Dugundji, Disjunction Property, and Negative Translation

`PaperLib.Logic.Constructive.KripkeHeytingDisjunction.KripkeGodelGentzen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/KripkeHeytingDisjunction/KripkeGodelGentzen.lean) · 81 public theorems · 38 definitions · 1,397 lines

A standard-Lean-axioms development of core intuitionistic propositional metatheory (`IntFormula`, `IntProvable`, `ClassicIntProvable`) in `Logic.KripkeTemporalTeam`:

1. **Intuitionistic Kripke and Beth semantics** (`IntuitionisticKripkeFrame`, `BethKripkeFrame`, `StutterTree`): persistent Kripke models with Heyting upset duality, monotone bar-closed Beth models with the covering lemma (`BethKripkeFrame.Forces.bethClosed`), Beth soundness (`intProvable_bethValidOn`), upward-linear Kripke–Beth coincidence, the stuttering-tree Beth embedding (`bethForces_iff_kripkeForces_on_trees`) yielding forest-poset Beth completeness (`ipc_bethTree_sound_and_complete`), and a branching `Order.ForkPoset` (`3`-element tree) witness separating Beth and Kripke forcing on `p ∨ ¬p`.
2. **Completeness, finite model property, and computable `G4ip` decidability**: strong prime-filter completeness (`ipc_primeFilter_canonical_completeness`), finite Kripke/Heyting completeness (`ipc_kripke_sound_and_finiteModelComplete`, `ipc_kripke_heyting_fmp_tfae`), and genuinely computable Dyckhoff `G4ip` decidability (`g4ipDecide`, `ipcDecide`, `ipcDecidableProvability`).
3. **Gödel–Dugundji theorem** (`LogicalMatrix`, `godelDugundjiFormula`, `godelDugundji_noFiniteCharacteristicMatrix`, `godelDugundji_noFiniteHeytingAlgebra`): no finite logical matrix of arbitrary signature and no finite Heyting algebra characterizes intuitionistic propositional logic.
4. **Aczel cone gluing and the Disjunction Property** (`ipc_harropGluing_disjunctionProperty`, `ipc_disjunctionProperty`) with non-Harrop and classical counterexamples.
5. **Gödel–Gentzen negative translation and Glivenko's theorem** (`godelGentzen_negativeTranslation_conservativity`, `glivenko_doubleNegation_theorem`, `goedelGentzen_doubleNegation_stable`, `goedelGentzen_glivenko_separation_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`IntuitionisticKripkeFrame`, `toKripkeValuation`, `Forces`, `forces_var`, `forces_bot`, `forces_and`, `forces_or`, `forces_imp`, `forces_top`, `forces_neg`, `forces_biimp`, `Forces.mono`, `ValidOn`, `validOn_iff`, `validOn_iff_validInKripke`, `Entails`, `entails_iff`, `forcingUpperSet`, `mem_forcingUpperSet_iff`, `validOn_iff_eval_eq_top`, `canonicalSpectrum`, `canonicalSpectrum_forces_iff`, `BethKripkeFrame`, `ofForest`, `isBethValuation`, `isKripkeValuation`, `toIntuitionisticKripkeFrame`, `Forces`, `forces_var`, `forces_bot`, `forces_and`, `forces_or`, `forces_imp`, `forces_top`, `forces_neg`, `Forces.mono`, `Forces.bethClosed`, `ValidOn`, `validOn_iff`, `bethForces` …

**Literature-linked results**

- *theorem, exact match* — Soundness and completeness of Dyckhoff's terminating G4ip search for IPC. (2 declarations; Dyckhoff 1992)
- *theorem, close match* — Gödel-Dugundji theorem: intuitionistic propositional logic admits no finite characteristic logical matrix and no finite characteristic Heyting algebra. (2 declarations; Dugundji 1940)
- *theorem, close match* — Harrop and pure disjunction properties for intuitionistic propositional logic proved via Aczel's Kripke cone/slash gluing. (2 declarations; Aczel 1968)
- *theorem, close match* — Strong Kripke prime-filter completeness, finite model property, Beth forest-poset completeness, Gödel-Gentzen negative translation conservativity, and Glivenko's double-negation theorem. (5 declarations; Troelstra & van Dalen 1988)

**Sources**: [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Dyckhoff 1992](https://doi.org/10.2307/2275431), *Contraction-free sequent calculi for intuitionistic logic*; [Dugundji 1940](https://doi.org/10.2307/2268175), *Note on a property of matrices for Lewis and Langford's calculi of propositions*; [Aczel 1968](https://doi.org/10.1016/s0049-237x(08)70515-9), *Saturated Intuitionistic Theories*


### Constructive Bishop Real Numbers and Choice-Free Omniscience Equivalences

`PaperLib.Logic.Constructive.Omniscience.BishopReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/Omniscience/BishopReal.lean) · 59 public theorems · 24 definitions · 1,016 lines

This module constructs Bishop's real numbers `PaperLib.ConstructiveLogic.BishopReal` as the quotient of Bishop-regular rational Cauchy sequences `PaperLib.ConstructiveLogic.BishopCauchySeq` (`IsBishopRegular`) modulo Bishop equivalence `bishopEquiv`, using exact integer cross-multiplication (`q.num : ℤ`, `q.den : ℕ`) without `Rat.add`, `Rat.sub`, `Rat.mul`, `Rat.div`, Mathlib's `ℝ`, or `Classical.choice`.

**Main definitions**

- `PaperLib.ConstructiveLogic.ratDiffNum`, `PaperLib.ConstructiveLogic.IsBishopRegular`, `PaperLib.ConstructiveLogic.bishopEquiv`, `PaperLib.ConstructiveLogic.BishopCauchySeq`, `PaperLib.ConstructiveLogic.bishopSetoid`, `PaperLib.ConstructiveLogic.BishopReal`: Bishop-regular rational sequences and the Bishop real line.
- `PaperLib.ConstructiveLogic.bishopSeqLt`, `PaperLib.ConstructiveLogic.BishopReal.lt`, `PaperLib.ConstructiveLogic.bishopApart`: strict order and tight apartness on `BishopReal`.
- `PaperLib.ConstructiveLogic.binaryBishopReal`, `PaperLib.ConstructiveLogic.altBinaryBishopReal`: unsigned and alternating signed binary-sequence encodings into `BishopReal`.

**Main results**

- `PaperLib.ConstructiveLogic.bishopReal_lt_trans`, `PaperLib.ConstructiveLogic.bishopReal_lt_cotrans`, `PaperLib.ConstructiveLogic.bishopApart_cotrans`, `PaperLib.ConstructiveLogic.bishopApart_tight`: order and tight apartness axioms on `BishopReal`.
- `PaperLib.ConstructiveLogic.lpo_iff_forall_bishopReal_eq_or_apart`, `PaperLib.ConstructiveLogic.lpo_iff_forall_bishopReal_eq_or_apart_two`, `PaperLib.ConstructiveLogic.mp_iff_forall_bishopReal_apart_of_ne`, `PaperLib.ConstructiveLogic.mp_iff_forall_bishopReal_apart_of_ne_two`, `PaperLib.ConstructiveLogic.llpo_iff_forall_bishopReal_not_lt_or`, `PaperLib.ConstructiveLogic.llpo_iff_forall_bishopReal_not_lt_or_two`: full choice-free Bishop--Bridges equivalences over `BishopReal`.

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Bishop 1967](https://openalex.org/W6981951494), *Foundations of Constructive Analysis*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*; [Bridges & Vîță 2006](https://doi.org/10.1007/978-0-387-38147-3), *Techniques of Constructive Analysis*; [Ishihara 2006](https://doi.org/10.4000/philosophiascientiae.406), *Reverse Mathematics in Bishop’s Constructive Mathematics*


### Conatural Numbers and Constructive Omniscience

`PaperLib.Logic.Constructive.Omniscience.Conat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/Omniscience/Conat.lean) · 54 public theorems · 9 definitions · 727 lines

Flags: 1 formalization caveat

This module formalizes the one-point compactification of the natural numbers, known as the type of conatural numbers `PaperLib.Conat` ($\mathbb{N}_\infty$), realized constructively as antitone binary sequences $p : \mathbb{N} \to \mathrm{Bool}$ (downward-closed subsets of $\mathbb{N}$), together with Escardó's density lemma, selection functional `PaperLib.Conat.select`, and constructive omniscience (`PaperLib.Conat.isOmniscient`).

**Main definitions**

- `PaperLib.Conat`, `PaperLib.Conat.toFun`, `PaperLib.Conat.mk`: the type of antitone binary sequences $\mathbb{N} \to \mathrm{Bool}$ with function coercion.
- `PaperLib.Conat.zero`, `PaperLib.Conat.omega`, `PaperLib.Conat.ofNat`, `PaperLib.Conat.succ`, `PaperLib.Conat.pred`: the zero conatural $\underline{0}$, the point at infinity $\omega$, finite embeddings $\underline{n}$, successor, and predecessor.
- `PaperLib.Conat.select`: Escardó's constructive selection functional on `PaperLib.Conat`.

**Main results**

- `PaperLib.Conat.succ_injective`, `PaperLib.Conat.succ_ne_zero`, `PaperLib.Conat.ofNat_injective`, `PaperLib.Conat.ofNat_ne_omega`, `PaperLib.Conat.eq_zero_or_exists_succ`: constructive Peano-style and coalgebraic step lemmas.
- `PaperLib.Conat.dense_of_decidable`: density of $\{\underline{n} \mid n \in \mathbb{N}\} \cup \{\omega\}$ in `PaperLib.Conat` for decidable (`Bool`-valued) predicates.
- `PaperLib.Conat.select_eq_omega_of_forall`, `PaperLib.Conat.select_eq_ofNat_of_first_false`, `PaperLib.Conat.select_spec`, `PaperLib.Conat.forall_eq_true_iff_select`, `PaperLib.Conat.exists_eq_false_iff_select`, `PaperLib.Conat.isOmniscient`: specification of Escardó's selection functional and constructive omniscience of `PaperLib.Conat`.

**Sources**: [Escardó 2013](https://doi.org/10.2178/jsl.7803040), *Infinite sets that satisfy the principle of omniscience in any variety of constructive mathematics*; [Escardó 2008](https://doi.org/10.2168/lmcs-4(3:3)2008), *Exhaustible sets in higher-type computation*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*


### Constructive Omniscience Principles and Cantor-Space Equivalences

`PaperLib.Logic.Constructive.Omniscience.Principles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/Omniscience/Principles.lean) · 44 public theorems · 9 definitions · 698 lines

This module defines the classical Bishop--Bridges constructive omniscience and logical principles (`PaperLib.ConstructiveLogic.LPO`, `PaperLib.ConstructiveLogic.LLPO`, `PaperLib.ConstructiveLogic.MarkovPrinciple`, `PaperLib.ConstructiveLogic.WeakExcludedMiddle`, `PaperLib.ConstructiveLogic.DeMorganProp`, `PaperLib.ConstructiveLogic.ConstantDomainAxiom`), proves their constructive hierarchy relative to `PaperLib.ExcludedMiddleProp`, and develops the tight apartness `PaperLib.ConstructiveLogic.cantorApart` and strict lexicographic order `PaperLib.ConstructiveLogic.cantorLt` on Cantor space `ℕ → Bool` together with full constructive equivalences to `LPO`, `MarkovPrinciple`, and `LLPO`.

**Main definitions**

- `PaperLib.ConstructiveLogic.LPO`, `PaperLib.ConstructiveLogic.LLPO`, `PaperLib.ConstructiveLogic.MarkovPrinciple`, `PaperLib.ConstructiveLogic.WeakExcludedMiddle`, `PaperLib.ConstructiveLogic.DeMorganProp`, `PaperLib.ConstructiveLogic.ConstantDomainAxiom`: standard constructive principles and their `_def`/`_iff` unfolding lemmas.
- `PaperLib.ConstructiveLogic.firstTrueBelow`: bounded constructive minimum search on `ℕ → Bool`.
- `PaperLib.ConstructiveLogic.cantorApart`, `PaperLib.ConstructiveLogic.cantorLt`: tight apartness and strict lexicographic order on Cantor space `ℕ → Bool`.

**Main results**

- `PaperLib.ConstructiveLogic.excludedMiddle_of_dne`, `PaperLib.ConstructiveLogic.weakExcludedMiddle_of_excludedMiddle`, `PaperLib.ConstructiveLogic.weakExcludedMiddle_iff_deMorganProp`, `PaperLib.ConstructiveLogic.lpo_of_excludedMiddle`, `PaperLib.ConstructiveLogic.llpo_of_lpo`, `PaperLib.ConstructiveLogic.markovPrinciple_of_lpo`, `PaperLib.ConstructiveLogic.constantDomainAxiom_of_excludedMiddle`: constructive hierarchy.
- `PaperLib.ConstructiveLogic.exists_least_true_of_true`, `PaperLib.ConstructiveLogic.llpo_iff_forall_not_and_exists`: bounded least-witness extraction and disjoint-existentials characterization of `LLPO`.
- `PaperLib.ConstructiveLogic.cantorApart_tight`, `PaperLib.ConstructiveLogic.cantorLt_cotrans`, `PaperLib.ConstructiveLogic.lpo_iff_forall_cantor_eq_or_apart`, `PaperLib.ConstructiveLogic.mp_iff_forall_cantor_apart_of_ne`, `PaperLib.ConstructiveLogic.llpo_iff_forall_cantor_not_lt_or`: choice-free (`@[constructive_zf]`) tight apartness, cotransitive strict order, and full equivalences on `ℕ → Bool`.

**Sources**: [Bishop & Bridges 1985](https://doi.org/10.1007/978-3-642-61667-9), *Constructive Analysis*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*; [Ishihara 2005](https://doi.org/10.1093/acprof:oso/9780198566519.003.0016), *Constructive Reverse Mathematics: Compactness Properties*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Jankov 1968](https://doi.org/10.1070/im1968v002n05abeh000690), *THE CALCULUS OF THE WEAK "LAW OF EXCLUDED MIDDLE"*; [Görnemann 1971](https://doi.org/10.2307/2270260), *A logic stronger than intuitionism*


### Omniscient Types, Searchability, and Constructive Reversals

`PaperLib.Logic.Constructive.Omniscience.Searchable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/Omniscience/Searchable.lean) · 61 public theorems · 18 definitions · 944 lines

This module abstracts the constructive searchability of `PaperLib.Conat` (`PaperLib.Logic.Constructive.Omniscience.Conat`) to general omniscient (`PaperLib.IsOmniscient`) and searchable (`PaperLib.IsSearchable`, `PaperLib.Searcher`) types, establishes their closure under surjections, finite types, empty/unit/Boolean types, disjoint unions, `Option`, and finite products (for searchable types), proves sum-component decidability from omniscient surjections, and derives the constructive reversals of the injection-surjection principle (`PaperLib.InjSurjType`), the Cantor-Bernstein-Banaschewski-Brümmer theorem (`PaperLib.CantorBernsteinBBType`), and the Cantor-Bernstein theorem (`PaperLib.CantorBernsteinType`) to the law of excluded middle (`PaperLib.ExcludedMiddleProp`).

**Main definitions**

- `PaperLib.IsOmniscient`, `PaperLib.Searcher`, `PaperLib.IsSearchable`: constructive omniscience, explicit selection functionals, and existential searchability for Boolean predicates.
- `PaperLib.Searcher.ofSurjective`, `PaperLib.Searcher.ofSubsingleton`, `PaperLib.Searcher.punit`, `PaperLib.Searcher.bool`, `PaperLib.Searcher.finSucc`, `PaperLib.Searcher.sum`, `PaperLib.Searcher.option`, `PaperLib.Searcher.prod`, `PaperLib.Searcher.conat`: canonical selection functionals and closure combinators.
- `PaperLib.ExcludedMiddleProp`, `PaperLib.InjSurjType`, `PaperLib.CantorBernsteinBBType`, `PaperLib.CantorBernsteinType`: constructive cardinality principles and excluded middle.

**Main results**

- `PaperLib.Searcher.isOmniscient`, `PaperLib.IsSearchable.isOmniscient`, `PaperLib.isSearchable_iff_nonempty_searcher`, `PaperLib.not_isSearchable_of_isEmpty`: structural API linking `Searcher`, `IsSearchable`, and `IsOmniscient`.
- `PaperLib.isOmniscient_of_surjective`, `PaperLib.isOmniscient_fin`, `PaperLib.isOmniscient_sum_iff`, `PaperLib.isOmniscient_option_iff`, `PaperLib.IsSearchable.prod`, `PaperLib.isSearchable_conat`, `PaperLib.isOmniscient_conat`: closure properties of searchability and omniscience.
- `PaperLib.nonempty_or_isEmpty_of_surjective_sum`, `PaperLib.nonempty_or_isEmpty_of_surjective_sum_right`: sum-component decidability from surjections out of omniscient types.
- `PaperLib.excludedMiddle_of_injSurjType`, `PaperLib.excludedMiddle_of_cantorBernsteinBBType`, `PaperLib.excludedMiddle_of_cantorBernsteinType`: constructive reversals to excluded middle.

**Sources**: [Escardó 2004](https://doi.org/10.1016/j.entcs.2004.09.017), *Synthetic topology: of data types and classical spaces*; [Escardó 2008](https://doi.org/10.2168/lmcs-4(3:3)2008), *Exhaustible sets in higher-type computation*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Banaschewski & Brümmer 1986](https://doi.org/10.1080/16073606.1986.9632106), *Thoughts on the Cantor-Bernstein theorem*; [Pradic & Brown 2019](https://arxiv.org/abs/1904.09193), *Cantor-Bernstein implies Excluded Middle*


### Dependent W-Types (Petersson–Synek Tree Types)

`PaperLib.Logic.Constructive.SetoidWType.DependentWType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/SetoidWType/DependentWType.lean) · 16 public theorems · 10 definitions · 267 lines

This module formalizes Petersson–Synek dependent W-types (`PaperLib.DWType`), their constructors, node and branch projections, dependent recursion/elimination and computation rules, their canonical equivalence with `WType` over the unit index type, and the emptiness criterion for `WType` with non-empty branching families.

**Main definitions**

- `PaperLib.WType.node`, `PaperLib.WType.branches`, `PaperLib.WType.elimEmptyOfDoubleNeg`: node and branch projections for non-dependent W-types and constructive double-negation emptiness witness.
- `PaperLib.DWType`, `PaperLib.DWType.mk`: inductive family of dependent W-types indexed by `I : Type u`.
- `PaperLib.DWType.node`, `PaperLib.DWType.branches`, `PaperLib.DWType.elim`: projections and dependent eliminator for `PaperLib.DWType`.
- `PaperLib.DWType.toWType`, `PaperLib.DWType.ofWType`, `PaperLib.DWType.equivWType`: canonical equivalence between a single-sorted dependent W-type over `PUnit` and `WType`.

**Main results**

- `PaperLib.WType.isEmpty_of_forall_nonempty`: emptiness of `WType` when all branching types are propositionally non-empty.
- `PaperLib.DWType.elim_mk`: definitional computation rule for `PaperLib.DWType.elim`.
- `PaperLib.DWType.node_toWType`, `PaperLib.DWType.node_ofWType`, `PaperLib.DWType.branches_toWType`, `PaperLib.DWType.branches_ofWType`: intertwining of constructors and projections under `PaperLib.DWType.equivWType`.

**Sources**: [Petersson & Synek 2005](https://doi.org/10.1007/bfb0018349), *A set constructor for inductive sets in Martin-Löf's type theory*; [Gambino & Hyland 2004](https://doi.org/10.1007/b98246), *Wellfounded Trees and Dependent Polynomial Functors*; [Moerdijk & Palmgren 2000](https://doi.org/10.1016/s0168-0072(00)00012-9), *Wellfounded trees in categories*


### Type-Valued Setoids, Extensional Functions, and e-Categories

`PaperLib.Logic.Constructive.SetoidWType.ECategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/SetoidWType/ECategory.lean) · 18 public theorems · 45 definitions · 580 lines

This module formalizes proof-relevant (type-valued) setoids (`PaperLib.TypeSetoid`), extensional functions (`PaperLib.ExtFun`) forming a setoid, discrete and codiscrete setoids (including the isomorphism between any inhabited codiscrete setoid and the discrete unit setoid), e-categories (`PaperLib.ECategory`), e-functors (`PaperLib.EFunctor`), natural transformations (`PaperLib.ENatTrans`), natural isomorphisms (`PaperLib.ENatIso`), and the e-category `PaperLib.TypeSetoid.stdECat` of type-valued setoids.

**Main definitions**

- `PaperLib.TypeSetoid`: carrier type equipped with a `Type u`-valued equivalence relation (`Eqv`, `refl`, `symm`, `trans`).
- `PaperLib.TypeSetoid.discrete`, `PaperLib.TypeSetoid.codiscrete`, `PaperLib.TypeSetoid.unit`: discrete, codiscrete, and unit setoids.
- `PaperLib.ExtFun`, `PaperLib.ExtFun.setoid`, `PaperLib.ExtFun.id`, `PaperLib.ExtFun.comp`, `PaperLib.ExtFun.Iso`: extensional functions between type-valued setoids, their pointwise setoid structure, composition, and setoid isomorphisms.
- `PaperLib.ECategory`, `PaperLib.EFunctor`, `PaperLib.ENatTrans`, `PaperLib.ENatIso`, `PaperLib.ENatTrans.setoid`, `PaperLib.ENatTrans.functorECat`: e-categories, e-functors, natural transformations, natural isomorphisms, and the functor e-category `Fun(A, B)`.
- `PaperLib.TypeSetoid.stdECat`: the e-category `Std` of small type-valued setoids and extensional functions.

**Main results**

- `PaperLib.TypeSetoid.codiscreteIsoUnit`, `PaperLib.TypeSetoid.codiscreteToUnitUnique`, `PaperLib.TypeSetoid.unitToCodiscreteUnique`, `PaperLib.TypeSetoid.codiscreteIsoUnitUnique`: isomorphism between any inhabited codiscrete setoid and the discrete setoid on `PUnit`, unique up to setoid equivalence.

**Sources**: [Palmgren 2011](https://doi.org/10.1007/s00153-011-0252-9), *Proof-relevance of families of setoids and identity in type theory*; Riehl 2017, *Category Theory in Context*


### Polynomial Endofunctors and Endofunctor Algebras on Setoids

`PaperLib.Logic.Constructive.SetoidWType.PolynomialFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/SetoidWType/PolynomialFunctor.lean) · 4 public theorems · 15 definitions · 301 lines

This module formalizes polynomial endofunctors `P_B : Std → Std` associated to setoid families `B : Fam(A)`, the general notion of polynomial endofunctor (naturally isomorphic to `P_B`), algebras and algebra morphisms (`PaperLib.EFunctor.Algebra`, `PaperLib.EFunctor.Algebra.Hom`, `PaperLib.EFunctor.Algebra.homSetoid`), initiality of algebras, Lambek's lemma (`PaperLib.EFunctor.Algebra.IsInitial.strIso`), and transport of initial algebras across natural isomorphisms of e-endofunctors (`PaperLib.EFunctor.Algebra.IsInitial.ofNatIso`).

**Main definitions**

- `PaperLib.SetoidFam.polySetoid`, `PaperLib.SetoidFam.polyMap`, `PaperLib.SetoidFam.polyFunctor`: polynomial endofunctor `P_B : Std → Std` associated to `B : Fam(A)`.
- `PaperLib.EFunctor.IsPolynomial`: witness that an endofunctor `F : Std → Std` is naturally isomorphic to `P_B` for some `A : Std` and `B : Fam(A)`.
- `PaperLib.EFunctor.Algebra`, `PaperLib.EFunctor.Algebra.Hom`, `PaperLib.EFunctor.Algebra.homSetoid`, `PaperLib.EFunctor.Algebra.eCat`, `PaperLib.EFunctor.Algebra.IsInitial`: algebras for an endofunctor `F : Std → Std`, their setoid of morphisms `Alg_F(s_X, t_Y)`, the e-category of `F`-algebras, and initiality.

**Main results**

- `PaperLib.EFunctor.Algebra.IsInitial.strIso`: Lambek's lemma that the structure map of an initial `F`-algebra is an isomorphism in `Std`.
- `PaperLib.EFunctor.Algebra.IsInitial.ofNatIso`, `PaperLib.EFunctor.IsPolynomial.initialAlgebraOfPoly`: transfer of initial algebras along natural isomorphisms `F ≅ G`.

**Sources**: [Gambino & Hyland 2004](https://doi.org/10.1007/b98246), *Wellfounded Trees and Dependent Polynomial Functors*; [Lambek 1968](https://doi.org/10.1007/bf01110627), *A fixpoint theorem for complete categories*; [Moerdijk & Palmgren 2000](https://doi.org/10.1016/s0168-0072(00)00012-9), *Wellfounded trees in categories*; [Palmgren 2011](https://doi.org/10.1007/s00153-011-0252-9), *Proof-relevance of families of setoids and identity in type theory*


### Setoid Families, Setoid Fibres, and the Slice Equivalence

`PaperLib.Logic.Constructive.SetoidWType.SetoidFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/SetoidWType/SetoidFamily.lean) · 11 public theorems · 36 definitions · 526 lines

This module formalizes the discrete posetal groupoid `A#` (`PaperLib.TypeSetoid.discreteGroupoid`) on a type-valued setoid `A`, setoid families `Fam(A) := Fun(A#, Std)` (`PaperLib.SetoidFam`) with proof-irrelevant transport maps `B_α : B a ⇒ B a'`, the total setoid `Σ_A B` and its first projection to `A`, setoid fibres `f#` (`PaperLib.ExtFun.fibreFam`), the slice e-category `Std/A` (`PaperLib.TypeSetoid.Slice`), and the equivalence of e-categories between `Std/A` and `Fam(A)`.

**Main definitions**

- `PaperLib.EEquivalence`: equivalence between two e-categories.
- `PaperLib.TypeSetoid.discreteGroupoid`: the discrete posetal groupoid e-category `A#` on a setoid `A`, with objects `A.Carrier` and codiscrete hom-setoids on `A.Eqv a a'`.
- `PaperLib.SetoidFam`, `PaperLib.SetoidFam.eCat`, `PaperLib.SetoidFam.tr`, `PaperLib.SetoidFam.DepEqv`: setoid families `Fam(A)`, transport maps, and dependent equality `b ≈_α b'`.
- `PaperLib.SetoidFam.sigmaSetoid`, `PaperLib.SetoidFam.sigmaFst`: total setoid `(Σ a : A, B a, ≈)` and its extensional first projection to `A`.
- `PaperLib.ExtFun.fibreSetoid`, `PaperLib.ExtFun.fibreFam`: setoid fibre `f#(a)` and setoid family `f# : Fam(A)` associated to an extensional map `f : X ⇒ A`.
- `PaperLib.TypeSetoid.Slice`, `PaperLib.TypeSetoid.sliceECat`, `PaperLib.TypeSetoid.sliceToFam`, `PaperLib.TypeSetoid.famToSlice`: the slice e-category `Std/A` and the functors between `Std/A` and `Fam(A)`.

**Main results**

- `PaperLib.SetoidFam.trIrrel`, `PaperLib.SetoidFam.trRefl`, `PaperLib.SetoidFam.trTrans`, `PaperLib.SetoidFam.trIso`: proof-irrelevance, functoriality, and invertibility of transport.
- `PaperLib.TypeSetoid.sliceEquivFam`: equivalence of e-categories between the slice e-category `Std/A` and `Fam(A)`.

**Sources**: [Palmgren 2011](https://doi.org/10.1007/s00153-011-0252-9), *Proof-relevance of families of setoids and identity in type theory*; Riehl 2017, *Category Theory in Context*


### Constructive Sierpiński Type and Initial Sigma-Frame

`PaperLib.Logic.Constructive.Sierpinski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/Sierpinski.lean) · 12 public theorems · 12 definitions · 234 lines

This module axiomatizes the constructive Sierpiński type `Constructive.SierpinskiType` (the free `ω`-complete partial order on the unit type, equivalently the initial `σ`-frame), proves its basic algebraic laws without `Classical.choice`, and constructs an explicit concrete model `Constructive.Sierp` via a quotient of countable join trees under standard Lean axioms.

**Main definitions**

- `Constructive.SierpinskiType`: typeclass axiomatizing the Sierpiński type `(S, bot, top, sup)`.
- `Constructive.SierpinskiType.toHProp`: canonical reflection `s ↦ HProp.ofProp (s = top)` into `Constructive.HProp.{0}`.
- `Constructive.RawSierp`, `Constructive.Sierp`: concrete quotient model of countable join trees.
- `Constructive.Sierp.instSierpinskiTypeSierp`: `SierpinskiType Sierp` instance witnessing joint satisfiability under standard Lean axioms.

**Main results**

- `Constructive.SierpinskiType.propInd`: induction for `Prop`-valued predicates over `S`.
- `Constructive.SierpinskiType.sup_eq_top_iff`: characterization `sup f = top ↔ ∃ n, f n = top`.
- `Constructive.SierpinskiType.supTopHPropIff`: constructive `HProp` equivalence for countable joins at `top`.
- `Constructive.Sierp.eq_top_iff_eval`, `Constructive.Sierp.bot_ne_top`, `Constructive.Sierp.eq_iff_eq_top`, `Constructive.Sierp.mk_sup_eq_sup`: verification of the quotient model axioms on `Constructive.Sierp`.

**Literature-linked results**

- *theorem, close match* — Subsingleton induction, countable-join truth characterization, and quotient model verification for the constructive Sierpiński type. (5 declarations; Altenkirch, Danielsson & Kraus 2016)

**Sources**: Vickers 1989, *Topology via Logic*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Altenkirch, Danielsson & Kraus 2016](https://doi.org/10.48550/arxiv.1610.09254), *Partiality, Revisited: The Partiality Monad as a Quotient Inductive-Inductive Type*


### Universe-Polymorphic Constructive Propositions, Propositional Truncation, and Taboos

`PaperLib.Logic.Constructive.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Constructive/Truncation.lean) · 13 public theorems · 52 definitions · 429 lines

This module provides a constructive universe-polymorphic propositional universe `Constructive.HProp` (`Subsingleton` types in `Type u`) built on Mathlib's `Trunc` (`Quot (fun _ _ ↦ True)`), together with intuitionistic connectives (`∧ʰ`, `∨ʰ`, `→ʰ`, `¬ʰ`, `∀ʰ`, `∃ʰ`, `↔ʰ`), finite choice for propositional truncations (`Constructive.finChoiceTrunc`), weak-constancy factoring into sets, synthetic decidability and semidecidability (`Constructive.IsDecidable`, `Constructive.SemiDecData`, `Constructive.IsSemiDec`), and canonical constructive principles (`Constructive.LPO`, `Constructive.WLPO`, `Constructive.MP`, `Constructive.CountableChoice`).

**Main declarations**

- `Constructive.HProp`: universe-polymorphic propositions (`Type u` paired with `Subsingleton`).
- `Constructive.HProp.ofProp`, `Constructive.HProp.hUnit`, `Constructive.HProp.hEmpty`, `Constructive.HProp.hAnd`, `Constructive.HProp.hImp`, `Constructive.HProp.hNot`, `Constructive.HProp.hOr`, `Constructive.HProp.hForall`, `Constructive.HProp.hExists`, `Constructive.HProp.hIff`, `Constructive.HProp.hTrunc`: constructive logical connectives.
- `Constructive.finChoiceTrunc`, `Constructive.truncLiftWeaklyConst`: finite choice for propositional truncations and weak-constancy elimination into arbitrary types.
- `Constructive.IsDecidable`, `Constructive.SemiDecData`, `Constructive.IsSemiDec`: synthetic decidability and semidecidability predicates.
- `Constructive.LPO`, `Constructive.WLPO`, `Constructive.MP`, `Constructive.CountableChoice`: Bishop's Limited Principle of Omniscience, Weak LPO, Markov's Principle, and Countable Choice.

**Literature-linked results**

- *theorem, close match* — Computation and uniqueness rules for factoring weakly constant maps through propositional truncation. (2 declarations; Kraus, Escardó, Coquand & Altenkirch 2017)

**Sources**: [van Doorn 2016](https://doi.org/10.1145/2854065.2854076), *Constructing the propositional truncation using non-recursive HITs*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Kraus, Escardó, Coquand & Altenkirch 2017](https://doi.org/10.23638/lmcs-13(1:15)2017), *Notions of Anonymous Existence in Martin-Löf Type Theory*; [Bridges & Richman 1987](https://doi.org/10.1017/cbo9780511565663), *Varieties of Constructive Mathematics*


