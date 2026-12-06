# Type Theory

Area `PaperLib.Computability.TypeTheory` of DeepMind's PaperLib: 32 modules, 2,020 public theorems, 564 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BCKWAlgebra` | 40 | Curry's $B, C, K, W$ Combinatory Algebras, Syntactic Reduction, and Completeness |
| `CombinatoryAlgebra` | 57 | Total Combinatory Algebras, Combinatory Completeness, and Engeler's Graph Model |
| `ComputabilityStructure/Assemblies` | 14 | Categories of Assemblies over Computability Structures |
| `ComputabilityStructure/Basic` | 36 | Longley–Normann Computability Structures and Simulations |
| `ComputabilityStructure/Canonical` | 20 | Canonical Category Models and Representable Simulations |
| `LambdaD/AlphaEq` | 66 | Structural Size, Variable Permutations, and $\alpha$-Equivalence in $\lambda D$ |
| `LambdaD/Conversion` | 52 | $\beta\delta$-Reduction, Conversion, and Church–Rosser Theorem in $\lambda D$ |
| `LambdaD/EnvAlpha` | 32 | $\beta\delta$-Conversion Invariance and Environment $\alpha$-Equivalence in $\lambda D$ |
| `LambdaD/FlagDerivation` | 13 | Full Derivability, Flag-Style Derivations, and Leibniz Equality in $\lambda D$ |
| `LambdaD/FullTyping` | 40 | Full $\lambda D$ Dependent Typing, Legal Contexts, and Legal Environments |
| `LambdaD/Metatheory` | 23 | Metatheory of Full $\lambda D$: Weakening, Transport, Arrow Rules, and Consistency |
| `LambdaD/Substitution` | 47 | Capture-Avoiding Substitution in $\lambda D$ |
| `LambdaD/Syntax` | 54 | Syntax, Environments, and Leibniz Equality in $\lambda D$ |
| `PartialApplicative/Basic` | 104 | Partial Applicative Structures |
| `PartialApplicative/IndexedRel` | 34 | Realizability Indexed Relations on Partial Applicative Structures |
| `PartialCombinatoryAlgebra` | 79 | Order-Theoretic Partial Combinatory Algebras, Combinatory Completeness, and $K_1$ |
| `PolysetModel` | 80 | Polyset Structures, Predicative Models, and Semantic Induction |
| `ProductElimination` | 9 | Conservative Elimination of Product Types in Gödel's System $\mathrm{T}$ |
| `PureTypeSystem/Conversion` | 83 | Pure Type System Syntax, Capture-Avoiding Substitution, and $\beta$-Confluence |
| `PureTypeSystem/Typing` | 70 | Pure Type System Specifications, Typing Derivations, and Inversion |
| `SessionType/APCP/Semantics` | 48 | Structural Congruence, Reduction, Liveness, and Lazy Semantics in APCP |
| `SessionType/APCP/Subst` | 78 | $\alpha$-Equivalence, Substitution, Recursion Unfolding, and Prefix Sugar in APCP |
| `SessionType/APCP/Syntax` | 157 | Syntax, Names, Permutations, Contractiveness, and Contexts in APCP |
| `SessionType/APCP/Typing` | 33 | Priority-Annotated Typing and Unfolding Relations in APCP |
| `SessionType/Priority` | 159 | Priority-Annotated Session Types and Linear Contexts |
| `SimpleType` | 55 | Simple Type Hierarchy and Higher-Order Functionals |
| `SystemT` | 59 | Gödel's System $\mathrm{T}$: Syntax, Denotational Semantics, and Definability |
| `TimedSession/Process` | 159 | Timed Session Process Calculus: Syntax, Well-Formedness, Time Passing, and Reduction |
| `TimedSession/Semantics` | 38 | Operational Semantics, Well-Formedness, Compatibility, and Progress of Timed Session Types |
| `TimedSession/Syntax` | 62 | Syntax, Duality, Substitution, and Unfold Equivalence of Timed Session Types |
| `TimedSession/Typing` | 120 | Type-Checking System and Session Environments for Timed Session Processes |
| `WeaklyExtensionalCA` | 99 | Weakly Extensional Combinatory Algebras and $\lambda\beta$/$\lambda\beta c$ Term Models |

### Curry's $B, C, K, W$ Combinatory Algebras, Syntactic Reduction, and Completeness

`PaperLib.Computability.TypeTheory.BCKWAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/BCKWAlgebra.lean) · 40 public theorems · 15 definitions · 501 lines

This module develops Curry's $\{B, C, K, W\}$ basis for total combinatory logic on top of `CombinatoryAlgebra` and `Relation`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **The `BCKWAlgebra` typeclass and derived $I, S$ combinators**: axiomatization of $B, C, K, W$ satisfying $B \cdot f \cdot g \cdot x = f \cdot (g \cdot x)$, $C \cdot f \cdot x \cdot y = f \cdot y \cdot x$, $K \cdot x \cdot y = x$, and $W \cdot f \cdot x = f \cdot x \cdot x$, explicit construction of $I = C \cdot K \cdot K$ and $S = B \cdot (B \cdot (B \cdot W) \cdot C) \cdot (B \cdot B)$, bidirectional bridges to `CombinatoryAlgebra`, and Curry's completeness equivalence `CombinatoryAlgebra.isCombinatorilyComplete_iff_exists_bckw`.
2. **Self-application variant (`BCKWAlgebra.ofSelfApp`)**: construction of $W = B \cdot (C \cdot B \cdot (C \cdot C)) \cdot (B \cdot W' \cdot (C \cdot I))$ and a full `BCKWAlgebra` from $\{B, C, K, W'\}$ where $W' \cdot f \cdot x = f \cdot (x \cdot x)$.
3. **Syntactic $B, C, K, W$ terms and reduction (`BCKWTerm`, `BCKWTerm.Step`, `BCKWTerm.Reduces`)**: closed $B, C, K, W$ applicative terms, single-step and reflexive-transitive reduction, soundness under `BCKWTerm.eval`, normal-form checks, and Church boolean combinators.
4. **Nontriviality and sharpness**: witnesses showing `Set (EngelerBasis α)` carries a nontrivial `BCKWAlgebra` with $K \ne S$ for nonempty `α`, whereas $(\mathbb{N}, \cdot)$ under ordinary multiplication does not.

**Main definitions**

- `BCKWAlgebra`: typeclass equipping a binary applicative carrier `[Mul A]` with combinators $B, C, K, W$.
- `BCKWAlgebra.iComb`, `BCKWAlgebra.sComb`: derived identity and substitution combinators.
- `BCKWAlgebra.toCombinatoryAlgebra`, `BCKWAlgebra.ofCombinatoryAlgebra`: explicit conversions between `BCKWAlgebra` and `CombinatoryAlgebra`.
- `BCKWAlgebra.selfAppToWComb`, `BCKWAlgebra.ofSelfApp`: construction of $W$ and `BCKWAlgebra` from $\{B, C, K, W'\}$ with $W' \cdot f \cdot x = f \cdot (x \cdot x)$.
- `BCKWTerm`, `BCKWTerm.eval`, `BCKWTerm.Step`, `BCKWTerm.Reduces`: closed $\{B, C, K, W\}$ terms, denotational evaluation, weak one-step contraction, and reflexive-transitive reduction.
- `BCKWTerm.iTerm`, `BCKWTerm.trueTerm`, `BCKWTerm.falseTerm`, `BCKWTerm.ifThenElseTerm`: derived syntactic identity and Church boolean combinators.

**Main results**

- `BCKWAlgebra.bComb_mul`, `BCKWAlgebra.cComb_mul`, `BCKWAlgebra.kComb_mul`, `BCKWAlgebra.wComb_mul`, `BCKWAlgebra.iComb_mul`, `BCKWAlgebra.sComb_mul`, `BCKWAlgebra.kComb_ne_sComb`: reduction laws for $B, C, K, W, I, S$ and nontrivial separation $K \ne S$.
- `BCKWAlgebra.ofSelfApp_wComb_mul`, `CombinatoryAlgebra.isCombinatorilyComplete_iff_exists_bckw`: self-application recovery of $W$ and Curry's combinatory completeness equivalence.
- `BCKWTerm.eval_eq_of_step`, `BCKWTerm.eval_eq_of_reduces`, `BCKWTerm.reduces_iTerm`, `BCKWTerm.reduces_true`, `BCKWTerm.reduces_false`, `BCKWTerm.reduces_ifThenElse_true`, `BCKWTerm.reduces_ifThenElse_false`, `BCKWTerm.isNormalForm_k`, `BCKWTerm.not_reduces_k_b`: semantic soundness, Church boolean reductions, and normal-form non-reducibility.
- `BCKWAlgebra.exists_nontrivial_bckwAlgebra`, `BCKWAlgebra.not_exists_bckw_nat`: positive witness via `EngelerBasis` and negative witness on $(\mathbb{N}, \cdot)$.

**Sources**: Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*


### Total Combinatory Algebras, Combinatory Completeness, and Engeler's Graph Model

`PaperLib.Computability.TypeTheory.CombinatoryAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/CombinatoryAlgebra.lean) · 57 public theorems · 20 definitions · 745 lines

This module develops total combinatory algebras directly on Mathlib's binary multiplication carrier (`Mul A`), derived $I, B, C, W$ combinators, single-variable and multivariable applicative polynomials with bracket abstraction, Curry's and Turing's fixed-point combinators, Schönfinkel's combinatory completeness equivalence (`CombinatoryAlgebra.IsCombinatorilyComplete` iff existence of $K$ and $S$ combinators), non-completeness of $(\mathbb{N}, \cdot)$, and Engeler's universe-polymorphic power-set graph model on `Set (EngelerBasis α)`.

**Main declarations**

- `CombinatoryAlgebra`, `CombinatoryAlgebra.instCombinatoryAlgebraPUnit`, `CombinatoryAlgebra.instCombinatoryAlgebraProd`, `CombinatoryAlgebra.instCombinatoryAlgebraPi`: total combinatory algebra typeclass and canonical unit, binary product, and indexed product instances.
- `CombinatoryAlgebra.iComb`, `CombinatoryAlgebra.bComb`, `CombinatoryAlgebra.cComb`, `CombinatoryAlgebra.wComb`, `CombinatoryAlgebra.subsingleton_iff_kComb_eq_sComb`, `CombinatoryAlgebra.kComb_ne_sComb`: derived combinators and degeneracy characterization $K = S$.
- `CombinatoryAlgebra.PolyExpr`, `CombinatoryAlgebra.PolyExpr.bracketAbstract`, `CombinatoryAlgebra.fixedPoint`, `CombinatoryAlgebra.mul_fixedPoint`: single-variable applicative polynomials, bracket abstraction, and Curry's fixed-point theorem.
- `CombinatoryAlgebra.TermExpr`, `CombinatoryAlgebra.TermExpr.bracketAbstract`, `CombinatoryAlgebra.turingComb`, `CombinatoryAlgebra.turingComb_mul`: multivariable applicative polynomials, iterated bracket abstraction, and Turing's uniform internal fixed-point combinator.
- `CombinatoryAlgebra.IsCombinatorilyComplete`, `CombinatoryAlgebra.isCombinatorilyComplete_iff_exists_combinators`, `CombinatoryAlgebra.not_isCombinatorilyComplete_nat`: Schönfinkel's combinatory completeness equivalence and negative witness on $(\mathbb{N}, \cdot)$.
- `EngelerBasis`, `EngelerBasis.appSet`, `EngelerBasis.kSet`, `EngelerBasis.sSet`, `EngelerBasis.instCombinatoryAlgebraSet`, `EngelerBasis.kSet_ne_sSet`: Engeler's power-set graph model of a nontrivial total combinatory algebra over any nonempty atom type `α`.

**Sources**: Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*; [Schönfinkel 1924](https://doi.org/10.1007/bf01448013), *Über die Bausteine der mathematischen Logik*; [Engeler 1981](https://doi.org/10.1007/bf02483849), *Algebras and combinators*


### Categories of Assemblies over Computability Structures

`PaperLib.Computability.TypeTheory.ComputabilityStructure.Assemblies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/ComputabilityStructure/Assemblies.lean) · 14 public theorems · 12 definitions · 348 lines

This module defines the category of assemblies `Assembly C` over a Longley–Normann computability structure `C`, constructs the functorial assignment `assembliesFunctor` from `ComputabilityStructure` to `Cat`, proves the equivalence `Assembly.terminalEquivType` identifying assemblies over the terminal model `terminal` with `Type`, and provides realizability benchmarks over `kleeneFirst`.

**Main definitions**

- `PaperLib.Computability.Assembly`, `PaperLib.Computability.Assembly.Hom`, `PaperLib.Computability.Assembly.instCategory`: assemblies over a computability structure `C` and tracked morphisms between them.
- `PaperLib.Computability.Assembly.mapFunctor`, `PaperLib.Computability.assembliesFunctor`: functorial action of a simulation `γ : Sim C D` on assemblies, assembling into a functor into `Cat`.
- `PaperLib.Computability.Assembly.ofTerminalFunctor`, `PaperLib.Computability.Assembly.toTerminalAssembly`, `PaperLib.Computability.Assembly.terminalEquivType`: categorical equivalence between `Assembly terminal` and `Type`.
- `PaperLib.Computability.Assembly.natKleene`, `PaperLib.Computability.Assembly.natKleeneHom`: natural-number assembly over Kleene's first model `kleeneFirst` ($K_1$).

**Main results**

- `PaperLib.Computability.Assembly.mapFunctor_id`, `PaperLib.Computability.Assembly.mapFunctor_comp`: strict identity and composition laws for `Assembly.mapFunctor`.
- `PaperLib.Computability.Assembly.not_natKleene_constZero_tracks_succ`: concrete negative tracking witness on `kleeneFirst` ($K_1$).

**Literature-linked results**

- *theorem, exact match* — Assemblies and tracked morphisms over a computability structure C, functorial action of simulations into Cat, and categorical equivalence Assembly(terminal) ~= Type. (6 declarations; Longley & Normann 2015; van Oosten 2008)

**Sources**: [Longley & Normann 2015](https://doi.org/10.1007/978-3-662-47992-6), *Higher-Order Computability*; [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*


### Longley–Normann Computability Structures and Simulations

`PaperLib.Computability.TypeTheory.ComputabilityStructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/ComputabilityStructure/Basic.lean) · 36 public theorems · 14 definitions · 564 lines

This module develops Longley and Normann's strict computability structures (`PaperLib.Computability.ComputabilityStructure`), simulations (`PaperLib.Computability.Sim`) between them, the resulting category instance on `ComputabilityStructure`, the universe of partial functions on types (`PaperLib.Computability.sets`), the terminal computability structure (`PaperLib.Computability.terminal`), and Kleene's first model (`PaperLib.Computability.kleeneFirst`).

**Main definitions**

- `PaperLib.Computability.ComputabilityStructure`, `PaperLib.Computability.ComputabilityStructure.ofId`: strict computability structure with type names, data types, and computable partial functions closed under identities and composition, plus discrete single-type structures.
- `PaperLib.Computability.TracksRel`, `PaperLib.Computability.Sim`, `PaperLib.Computability.Sim.Tracks`, `PaperLib.Computability.Sim.id`, `PaperLib.Computability.Sim.comp`: simulations with forcing and tracking relations, identity simulation, and composition.
- `PaperLib.Computability.instCategory`: category structure on `ComputabilityStructure` with simulations as morphisms.
- `PaperLib.Computability.sets`, `PaperLib.Computability.terminal`, `PaperLib.Computability.toTerminal`, `PaperLib.Computability.isTerminalTerminal`: the computability structure of types and partial functions, the terminal computability structure, and its terminal universal property.
- `PaperLib.Computability.kleeneFirst`: Kleene's first computability structure $K_1$ on $\mathbb{N}$ with partial recursive functions.

**Main results**

- `PaperLib.Computability.Sim.id_comp`, `PaperLib.Computability.Sim.comp_id`, `PaperLib.Computability.Sim.comp_assoc`: strict monoid/category laws for simulation composition.
- `PaperLib.Computability.Sim.constOfInhabited`, `PaperLib.Computability.isEmpty_sim_of_empty_data`, `PaperLib.Computability.isEmpty_sim_terminal_ofId_empty`, `PaperLib.Computability.not_tracks_ofId_neq`, `PaperLib.Computability.not_tracks_boolNot_id`: positive and negative simulation and tracking witnesses.

**Literature-linked results**

- *theorem, exact match* — Strict computability structures, simulations with forcing/tracking relations, category instance on ComputabilityStructure, partial-function universe `sets`, and terminal computability structure. (8 declarations; Longley & Normann 2015)
- *theorem, exact match* — Kleene's first computability model K_1 on N with partial recursive functions. (1 declaration; Longley & Normann 2015; Kleene 1952; Odifreddi 1989)

**Sources**: [Longley & Normann 2015](https://doi.org/10.1007/978-3-662-47992-6), *Higher-Order Computability*; [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*


### Canonical Category Models and Representable Simulations

`PaperLib.Computability.TypeTheory.ComputabilityStructure.Canonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/ComputabilityStructure/Canonical.lean) · 20 public theorems · 10 definitions · 416 lines

This module constructs the canonical total and partial computability structures associated with a category $\mathcal{C}$ and a covariant functor $S : \mathcal{C} \to \mathsf{Type}$ (`canonicalTotal` and `canonicalPartial`), characterizes representable and contravariant representable simulations via left- and right-regularity (`representableSimulation` and `contravariantRepresentableSimulation`), and identifies `sets` with $\mathrm{CM}^{\mathrm{prt}}(\mathsf{Type}; \mathrm{id})$.

**Main definitions**

- `PaperLib.Computability.canonicalTotal`: the total canonical computability structure $\mathrm{CM}^{\mathrm{tot}}(\mathcal{C}; S)$.
- `PaperLib.Computability.presheafPartialArrow`, `PaperLib.Computability.canonicalPartial`: partial arrows induced by a pullback-preserving functor $S$ and the partial canonical computability structure $\mathrm{CM}^{\mathrm{prt}}(\mathcal{C}; S)$.
- `PaperLib.Computability.ContravariantSim`: contravariant simulations between computability structures.
- `PaperLib.Computability.ComputabilityStructure.IsLeftRegular`, `PaperLib.Computability.ComputabilityStructure.IsRightRegular`: regularity conditions for representable simulations.
- `PaperLib.Computability.representableSimulation`, `PaperLib.Computability.contravariantRepresentableSimulation`: covariant and contravariant representable simulations into `sets`.
- `PaperLib.Computability.disjointPair`: discrete two-type separating computability structure.

**Main results**

- `PaperLib.Computability.presheafPartialArrow_id`, `PaperLib.Computability.presheafPartialArrow_comp`: identity and pullback-composition laws for functor-induced partial arrows.
- `PaperLib.Computability.canonicalPartial_type_eq_sets`, `PaperLib.Computability.mem_canonicalTotal_type_hom`: strict identification of `canonicalPartial (Type v) (𝟭 (Type v))` with `sets.{v}` and characterization of total maps.
- `PaperLib.Computability.kleeneFirst_isLeftRegular`, `PaperLib.Computability.kleeneFirst_isRightRegular`, `PaperLib.Computability.not_isLeftRegular_disjointPair`: regularity benchmarks on $K_1$ and a negative witness.

**Literature-linked results**

- *theorem, exact match* — Canonical total and partial category models CM^tot(C; S) and CM^prt(C; S), left/right regularity predicates, and covariant/contravariant representable simulations into `sets`. (8 declarations; Longley & Normann 2015)
- *theorem, exact match* — Left- and right-regularity instances for Kleene's first computability model K_1. (2 declarations; Longley & Normann 2015)
- *theorem, exact match* — Strict identification CM^prt(Type; id) = sets and non-left-regularity separation witness. (2 declarations; Longley & Normann 2015)

**Sources**: [Longley & Normann 2015](https://doi.org/10.1007/978-3-662-47992-6), *Higher-Order Computability*; [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*


### Structural Size, Variable Permutations, and $\alpha$-Equivalence in $\lambda D$

`PaperLib.Computability.TypeTheory.LambdaD.AlphaEq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/LambdaD/AlphaEq.lean) · 66 public theorems · 8 definitions · 1,043 lines

This module extends `PaperLib.Computability.TypeTheory.LambdaD.Syntax` with structural expression size, bijective variable permutations `Expr.perm`, involutive variable swapping `swapVar`, parameter/definition permutations, and cofinite $\alpha$-equivalence `AlphaEq` on named $\lambda D$ expressions. All declarations live in `namespace PaperLib.LambdaD` and are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.LambdaD.Expr.size`, `PaperLib.LambdaD.Expr.sizeList`: structural expression size and list size.
- `PaperLib.LambdaD.Expr.perm`, `PaperLib.LambdaD.swapVar`, `PaperLib.LambdaD.Decl.perm`, `PaperLib.LambdaD.DescriptiveDef.perm`, `PaperLib.LambdaD.PrimitiveDef.perm`, `PaperLib.LambdaD.Def.const`, `PaperLib.LambdaD.Def.perm`: bijective variable permutations and swaps on expressions, declarations, and definitions.
- `PaperLib.LambdaD.AlphaEq`, `PaperLib.LambdaD.AlphaEq.equivalence`, `PaperLib.LambdaD.alphaEq_perm_of_eqOn_freeVars`, `PaperLib.LambdaD.AlphaEq.lam_swap`, `PaperLib.LambdaD.AlphaEq.pi_swap`: cofinite $\alpha$-equivalence, equivalence relation, permutation equivariance, free-variable agreement, and binder-swapping lemmas.

**Sources**: [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*


### $\beta\delta$-Reduction, Conversion, and Church–Rosser Theorem in $\lambda D$

`PaperLib.Computability.TypeTheory.LambdaD.Conversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/LambdaD/Conversion.lean) · 52 public theorems · 6 definitions · 1,169 lines

This module formalizes one-step $\beta$-reduction (`BetaStep`), one-step $\delta$-expansion (`DeltaStep`), combined $\beta\delta$-reduction (`BetaDeltaStep`), $\beta\delta$-conversion modulo $\alpha$-equivalence (`BetaDeltaConv`), and parallel $\beta$-reduction (`ParRed`) with Takahashi's complete development (`completeDev`), the Church–Rosser theorem for $\beta$-conversion modulo $\alpha$-equivalence, and syntactic consistency ($* \ne_{\beta} \square$) in $\lambda D$. All declarations live in `namespace PaperLib.LambdaD` and are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.LambdaD.BetaStep`, `PaperLib.LambdaD.DeltaStep`, `PaperLib.LambdaD.BetaDeltaStep`, `PaperLib.LambdaD.BetaDeltaConv`: single-step $\beta$- and $\delta$-reduction and $\beta\delta$-conversion modulo $\alpha$-equivalence.
- `PaperLib.LambdaD.ParRed`, `PaperLib.LambdaD.completeDev`, `PaperLib.LambdaD.ParRed.isSemiConfluent`, `PaperLib.LambdaD.betaAlpha_isConfluent`, `PaperLib.LambdaD.betaAlpha_isChurchRosser`, `PaperLib.LambdaD.not_betaDeltaConv_nil_star_box`: parallel $\beta$-reduction, Takahashi complete development, Church–Rosser for $\beta$-conversion modulo $\alpha$-equivalence, and syntactic consistency ($* \ne_{\beta} \square$).

**Sources**: [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; [Takahashi 1995](https://doi.org/10.1006/inco.1995.1057), *Parallel reductions in λ-calculus*


### $\beta\delta$-Conversion Invariance and Environment $\alpha$-Equivalence in $\lambda D$

`PaperLib.Computability.TypeTheory.LambdaD.EnvAlpha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/LambdaD/EnvAlpha.lean) · 32 public theorems · 8 definitions · 557 lines

This module extends `PaperLib.Computability.TypeTheory.LambdaD.Conversion` with parameter-closure invariants for definitions and environments (`DescriptiveDef.IsClosedParams`, `PrimitiveDef.IsClosedParams`, `Def.IsClosedParams`, `EnvIsClosedParams`), parameter-renaming $\alpha$-equivalence on definitions and environments (`DescriptiveDef.AlphaEquiv`, `PrimitiveDef.AlphaEquiv`, `Def.AlphaEquiv`, `EnvAlphaEquiv`), variable-permutation invariance and environment-$\alpha$ invariance of $\beta\delta$-conversion (`BetaDeltaConv.perm`, `BetaDeltaConv.of_envAlphaEquiv`), and right-hand substitution congruence (`BetaDeltaConv.subst_right`). All declarations live in `namespace PaperLib.LambdaD` and are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.LambdaD.DescriptiveDef.IsClosedParams`, `PaperLib.LambdaD.PrimitiveDef.IsClosedParams`, `PaperLib.LambdaD.Def.IsClosedParams`, `PaperLib.LambdaD.EnvIsClosedParams`: parameter distinctness and free-variable containment for definitions and environments.
- `PaperLib.LambdaD.DescriptiveDef.AlphaEquiv`, `PaperLib.LambdaD.PrimitiveDef.AlphaEquiv`, `PaperLib.LambdaD.Def.AlphaEquiv`, `PaperLib.LambdaD.EnvAlphaEquiv`: parameter-renaming $\alpha$-equivalence and equivalence laws for definitions and environments.
- `PaperLib.LambdaD.BetaDeltaConv.perm`, `PaperLib.LambdaD.BetaDeltaConv.of_envAlphaEquiv`, `PaperLib.LambdaD.BetaDeltaConv.subst_right`: equivariance, environment-$\alpha$ transport, and right-hand substitution congruence of $\beta\delta$-conversion.

**Sources**: [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*


### Full Derivability, Flag-Style Derivations, and Leibniz Equality in $\lambda D$

`PaperLib.Computability.TypeTheory.LambdaD.FlagDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/LambdaD/FlagDerivation.lean) · 13 public theorems · 4 definitions · 670 lines

`PaperLib.Computability.TypeTheory.LambdaD.FlagDerivation` continues `PaperLib.Computability.TypeTheory.LambdaD.Metatheory` to expose the faithful dependent typing derivability relation `PaperLib.LambdaD.Derivable` (defined as `PaperLib.LambdaD.FullDerivable` from `PaperLib.Computability.TypeTheory.LambdaD.FullTyping`), bundled judgement derivability (`PaperLib.LambdaD.Judgement.IsDerivable`), repaired flag-style linear derivations enforcing context legality and variable freshness (`PaperLib.LambdaD.FlagStep`, `PaperLib.LambdaD.FlagDeriv`), and object-level impredicative Leibniz equality introduction, reflexivity, and elimination rules in $\lambda D$.

**Main definitions**

- `PaperLib.LambdaD.Derivable`: faithful full $\lambda D$ derivability $\Delta; \Gamma \vdash M : N$, defined as `PaperLib.LambdaD.FullDerivable` and enforcing legal environments, legal contexts with variable freshness, sequential argument type-checking and simultaneous parameter substitution, full dependent $\Pi$-application, and $\beta\delta\alpha$-conversion.
- `PaperLib.LambdaD.Judgement.IsDerivable`: derivability predicate on bundled typing judgements `J = (Δ, Γ, M, N)`.
- `PaperLib.LambdaD.FlagStep`, `PaperLib.LambdaD.FlagDeriv`: linear flag steps and valid flag-style derivations in full $\lambda D$, enforcing context legality in every rule and variable freshness when opening declaration flags.

**Main results**

- `PaperLib.LambdaD.Derivable.var_start`, `PaperLib.LambdaD.Derivable.not_derivable_empty_var`: fresh variable introduction and non-derivability of variable expressions in an empty context.
- `PaperLib.LambdaD.FlagDeriv.isLegalCtx`, `PaperLib.LambdaD.FlagDeriv.derivable`, `PaperLib.LambdaD.FlagDeriv.weaken_env_subset`, `PaperLib.LambdaD.FlagDeriv.weaken_env`, `PaperLib.LambdaD.FlagDeriv.weaken_env_append`, `PaperLib.LambdaD.FlagDeriv.lam_intro_of_open_step`: context legality, soundness, environment weakening into legal super-environments, and single-flag $\lambda$-deduction for flag derivations.
- `PaperLib.LambdaD.Derivable.leibnizEq_intro`, `PaperLib.LambdaD.Derivable.leibnizRefl_intro`, `PaperLib.LambdaD.Derivable.leibnizEq_elim`: object-level impredicative Leibniz equality formation, reflexivity, and elimination rules in full $\lambda D$.

**Sources**: [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*; [Coquand & Huet 1988](https://doi.org/10.1016/0890-5401(88)90005-3), *The calculus of constructions*


### Full $\lambda D$ Dependent Typing, Legal Contexts, and Legal Environments

`PaperLib.Computability.TypeTheory.LambdaD.FullTyping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/LambdaD/FullTyping.lean) · 40 public theorems · 8 definitions · 771 lines

This module defines the full dependent type system $\lambda D$ (`FullDeriv`, exposed via `FullDerivable`, `IsLegalCtx`, and `IsLegalEnv`) — extending `PaperLib.Computability.TypeTheory.LambdaD.Syntax` with full dependent $\Pi$-elimination (`appl`: $\Delta; \Gamma \vdash M\,N : B[x := N]$), $\beta\delta\alpha$-conversion (`conv`), arity- and type-checked parameterized descriptive and primitive constant instantiation (`defInst`, `primInst`), and $\alpha$-conversion (`alpha`) — together with legal environments (`IsLegalEnv` in the sense of Nederpelt and Geuvers, *Type Theory and Formal Proof*, Definition 10.4), prefix-closed parameter invariants (`ParamsPrefixClosed`, `Def.ParamsPrefixClosed`, `CtxFreeVarsInSuffix`), free-variable containment, and inversion lemmas. All declarations live in `namespace PaperLib.LambdaD` and are proved unconditionally under standard Lean axioms.

**Main declarations**

- `PaperLib.LambdaD.JudgKind`, `PaperLib.LambdaD.FullDeriv`, `PaperLib.LambdaD.FullDerivable`, `PaperLib.LambdaD.IsLegalCtx`, `PaperLib.LambdaD.IsLegalEnv`: unified inductive judgement system for full $\lambda D$ typing $\Delta; \Gamma \vdash_{\lambda D} M : A$, legal contexts, and legal environments (`[NedGeu]` Def. 10.4), with full constructor wrappers (`FullDerivable.sort`, `FullDerivable.var`, `FullDerivable.form`, `FullDerivable.abst`, `FullDerivable.appl`, `FullDerivable.conv`, `FullDerivable.defInst`, `FullDerivable.primInst`, `FullDerivable.alpha`, `IsLegalCtx.nil`, `IsLegalCtx.cons`, `IsLegalEnv.nil`, `IsLegalEnv.cons_desc`, `IsLegalEnv.cons_prim`).
- `PaperLib.LambdaD.ParamsPrefixClosed`, `PaperLib.LambdaD.Def.ParamsPrefixClosed`, `PaperLib.LambdaD.CtxFreeVarsInSuffix`: prefix closure of parameter lists and suffix closure of declaration contexts.
- `PaperLib.LambdaD.FullDerivable.isLegalCtx`, `PaperLib.LambdaD.IsLegalCtx.isLegalEnv`, `PaperLib.LambdaD.IsLegalCtx.nodup`, `PaperLib.LambdaD.IsLegalEnv.const_nodup`, `PaperLib.LambdaD.FullDerivable.freeVars_subset`, `PaperLib.LambdaD.IsLegalCtx.freeVars_suffix`, `PaperLib.LambdaD.IsLegalCtx.freeVars_subset`, `PaperLib.LambdaD.IsLegalEnv.isClosedParams`, `PaperLib.LambdaD.IsLegalEnv.paramsPrefixClosed`: core legality, freshness, and free-variable containment invariants.
- `PaperLib.LambdaD.IsLegalCtx.cons_inv`, `PaperLib.LambdaD.IsLegalCtx.drop`, `PaperLib.LambdaD.IsLegalEnv.desc_inv`, `PaperLib.LambdaD.IsLegalEnv.prim_inv`, `PaperLib.LambdaD.IsLegalEnv.tail`: structural inversion lemmas for legal contexts and legal environments.

**Sources**: [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*; [Coquand & Huet 1988](https://doi.org/10.1016/0890-5401(88)90005-3), *The calculus of constructions*


### Metatheory of Full $\lambda D$: Weakening, Transport, Arrow Rules, and Consistency

`PaperLib.Computability.TypeTheory.LambdaD.Metatheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/LambdaD/Metatheory.lean) · 23 public theorems · 0 definitions · 812 lines

This module develops the structural metatheory of full $\lambda D$ (`FullDerivable`, `IsLegalCtx`, `IsLegalEnv`): general permutation-compatible context transport, context weakening, context $\alpha$-congruence, bijective variable-permutation equivariance, environment subset and append weakening, invariance under parameter-renaming $\alpha$-equivalence of environments (`EnvAlphaEquiv`), derived non-dependent arrow rules, nontrivial parameterized environment inhabitants, and syntactic consistency ($* : *$ non-derivability). All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.LambdaD.FullDerivable.transport_ctx`, `PaperLib.LambdaD.FullDerivable.weaken_ctx_subset`, `PaperLib.LambdaD.FullDerivable.weaken_ctx`, `PaperLib.LambdaD.IsLegalCtx.alpha_ctx`, `PaperLib.LambdaD.FullDerivable.alpha_ctx`: general context transport, context weakening, and pointwise $\alpha$-equivalence of context types.
- `PaperLib.LambdaD.IsLegalCtx.perm`, `PaperLib.LambdaD.FullDerivable.perm`: bijective variable-permutation equivariance of context legality and full $\lambda D$ derivability.
- `PaperLib.LambdaD.FullDerivable.weaken_env_subset`, `PaperLib.LambdaD.IsLegalCtx.weaken_env_subset`, `PaperLib.LambdaD.FullDerivable.weaken_env`, `PaperLib.LambdaD.IsLegalCtx.weaken_env`, `PaperLib.LambdaD.FullDerivable.weaken_env_append`, `PaperLib.LambdaD.IsLegalCtx.weaken_env_append`: environment subset, single-entry, and iterated weakening.
- `PaperLib.LambdaD.FullDerivable.of_envAlphaEquiv`, `PaperLib.LambdaD.IsLegalCtx.of_envAlphaEquiv`, `PaperLib.LambdaD.IsLegalEnv.of_envAlphaEquiv`: invariance under parameter-renaming $\alpha$-equivalence of environments.
- `PaperLib.LambdaD.FullDerivable.arrow_intro`, `PaperLib.LambdaD.FullDerivable.lam_arrow_intro`, `PaperLib.LambdaD.FullDerivable.arrow_elim`, `PaperLib.LambdaD.FullDerivable.polyId`, `PaperLib.LambdaD.exists_fullDerivable_nontrivial`, `PaperLib.LambdaD.not_fullDerivable_star_star`, `PaperLib.LambdaD.not_fullDerivable_var_of_not_mem`: derived non-dependent arrow rules, polymorphic identity, nontrivial environment witness, and syntactic consistency.

**Sources**: [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*


### Capture-Avoiding Substitution in $\lambda D$

`PaperLib.Computability.TypeTheory.LambdaD.Substitution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/LambdaD/Substitution.lean) · 47 public theorems · 8 definitions · 1,472 lines

This module defines simultaneous capture-avoiding substitution `substEnv` and single-variable substitution `subst` on named $\lambda D$ expressions, and proves their core metatheoretic properties modulo $\alpha$-equivalence (`PaperLib.LambdaD.AlphaEq`): free-variable characterization, permutation equivariance, congruence, identity/vacuous-substitution laws, composition, Barendregt's substitution lemma, and parameter-renaming invariance. All declarations live in `namespace PaperLib.LambdaD` and are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.LambdaD.substLookup`, `PaperLib.LambdaD.avoidMax`, `PaperLib.LambdaD.binderTarget`, `PaperLib.LambdaD.substEnv`, `PaperLib.LambdaD.subst`, `PaperLib.LambdaD.permMap`, `PaperLib.LambdaD.compEnv`: simultaneous and single-variable capture-avoiding substitution.
- `PaperLib.LambdaD.freeVar_substEnv_iff`: exact characterization of free variables under `substEnv`.
- `PaperLib.LambdaD.alphaEq_perm_substEnv`, `PaperLib.LambdaD.alphaEq_perm_subst`: equivariance of substitution under variable permutations up to $\alpha$-equivalence.
- `PaperLib.LambdaD.alphaEq_substEnv_congr`, `PaperLib.LambdaD.alphaEq_subst_congr`: congruence modulo $\alpha$-equivalence.
- `PaperLib.LambdaD.substEnv_comp`, `PaperLib.LambdaD.subst_comm`: composition law and Barendregt's substitution commutation lemma.
- `PaperLib.LambdaD.alphaEq_substEnv_perm_of_subset`: invariance of parameter instantiation under variable permutation of closed-parameter expressions.

**Sources**: [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*


### Syntax, Environments, and Leibniz Equality in $\lambda D$

`PaperLib.Computability.TypeTheory.LambdaD.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/LambdaD/Syntax.lean) · 54 public theorems · 18 definitions · 586 lines

This module formalizes the base expression syntax, free-variable tracking, canonical fresh bound variables, non-dependent arrow expressions, statements, variable declarations, parameterized descriptive and primitive definitions, typing judgements, sorts, and both object-level impredicative and meta-level intensional Leibniz equality for the dependent type theory $\lambda D$ (the Calculus of Constructions with Definitions of Nederpelt and Geuvers).

**Main definitions**

- `PaperLib.LambdaD.Expr`, `PaperLib.LambdaD.Expr.freeVars`, `PaperLib.LambdaD.Expr.FreeVar`, `PaperLib.LambdaD.Expr.maxFreeVar`, `PaperLib.LambdaD.Expr.freshVar`, `PaperLib.LambdaD.Expr.arrow`: $\lambda D$ expressions, free-variable lists and occurrences, canonical fresh bound variables, and non-dependent arrow expressions.
- `PaperLib.LambdaD.Stmt`, `PaperLib.LambdaD.Decl`, `PaperLib.LambdaD.DescriptiveDef`, `PaperLib.LambdaD.PrimitiveDef`, `PaperLib.LambdaD.Def`, `PaperLib.LambdaD.Def.IsDescriptive`, `PaperLib.LambdaD.Def.IsPrimitive`, `PaperLib.LambdaD.Judgement`, `PaperLib.LambdaD.IsSort`: statements, declarations, parameterized descriptive and primitive definitions, typing judgements, and sorts.
- `PaperLib.LambdaD.Expr.leibnizEq`, `PaperLib.LambdaD.Expr.leibnizRefl`, `PaperLib.LambdaD.LeibnizEq`: object-level impredicative Leibniz equality and reflexivity witnesses in $\lambda D$, and meta-level universe-polymorphic intensional Leibniz equality.

**Main results**

- `PaperLib.LambdaD.Expr.le_maxFreeVar_of_mem_freeVars`, `PaperLib.LambdaD.Expr.le_maxFreeVar_of_freeVar`, `PaperLib.LambdaD.Expr.maxFreeVar_app`, `PaperLib.LambdaD.Expr.not_mem_freeVars_freshVar`, `PaperLib.LambdaD.Expr.not_freeVar_freshVar`, `PaperLib.LambdaD.Expr.freeVars_arrow`, `PaperLib.LambdaD.Expr.freeVar_arrow_iff`, `PaperLib.LambdaD.Expr.maxFreeVar_arrow`: free-variable bounds, canonical freshness, and variable laws for non-dependent arrows.
- `PaperLib.LambdaD.Def.isDescriptive_iff_not_isPrimitive`: partition of definition entries into descriptive and primitive definitions.
- `PaperLib.LambdaD.leibnizEq_refl`, `PaperLib.LambdaD.leibnizEq_subs`, `PaperLib.LambdaD.leibnizEq_congr_arg`, `PaperLib.LambdaD.leibnizEq_symm`, `PaperLib.LambdaD.leibnizEq_trans`, `PaperLib.LambdaD.equivalence_leibnizEq`, `PaperLib.LambdaD.leibnizEq_iff_eq`: equivalence properties of meta-level intensional Leibniz equality and its equivalence with propositional equality.

**Sources**: [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*


### Partial Applicative Structures

`PaperLib.Computability.TypeTheory.PartialApplicative.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/PartialApplicative/Basic.lean) · 104 public theorems · 23 definitions · 771 lines

This module develops the general theory of partial applicative structures (PASs) on an arbitrary carrier type $R$, modeled via partial binary application `PaperLib.Computability.PartialApplicative.papp : R → R →. R`, under standard Lean axioms. We define represented partial endofunctions `[r] := PartialApplicative.rep P r`, applicative terms `PartialApplicative.Term` with strict call-by-value evaluation `Term.eval`, strict Kleene equality `PartialApplicative.StrictEq`, canonical constructors (`ofMul`, `ofOption`, `pi2`), standard structural, monoidal, and combinatory predicates, core algebraic and combinatory laws (triviality consequences, submonoid characterization of `HasId ∧ HasComp`, right-identity extensionality, associativity-induced composition, identity equivalence under commutativity, and $K$/$S$/PCA combinator laws), bridges from `Monoid` and `CombinatoryAlgebra`, and separating witnesses.

**Main definitions**

- `PaperLib.Computability.PartialApplicative`, `PaperLib.Computability.PartialApplicative.rep`, `PaperLib.Computability.PartialApplicative.Term`, `PaperLib.Computability.PartialApplicative.Term.eval`, `PaperLib.Computability.PartialApplicative.StrictEq`: core structure, represented partial maps, applicative syntax and evaluation, and strict equality on `Part`.
- `PartialApplicative.ofMul`, `PartialApplicative.ofOption`, `PartialApplicative.pi2`: canonical constructors from total binary multiplications, option-valued maps, and second projection.
- `PartialApplicative.IsFinite`, `PartialApplicative.IsTotal`, `PartialApplicative.IsTrivial`, `PartialApplicative.HasConst`, `PartialApplicative.HasId`, `PartialApplicative.HasExt`, `PartialApplicative.HasComp`, `PartialApplicative.HasRightId`, `PartialApplicative.IsAssoc`, `PartialApplicative.IsAb`, `PartialApplicative.HasK`, `PartialApplicative.HasS`, `PartialApplicative.IsPCA`, `PartialApplicative.IsMonoidPAS`: structural, monoidal, and combinatory predicates with `_def` and `_iff` APIs.

**Main results**

- `PartialApplicative.hasId_and_hasComp_iff_submonoid`: characterization of `HasId ∧ HasComp` as `Set.range P.rep` containing `PFun.id R` and being closed under `PFun.comp`.
- `PartialApplicative.HasRightId.hasExt`, `PartialApplicative.IsTotal.rep_comp_eq_of_isAssoc`, `PartialApplicative.hasId_and_isAb_iff_hasRightId_and_isAb`: right-identity, associativity, and commutativity laws.
- `PartialApplicative.HasK.hasConst`, `PartialApplicative.HasK.nonempty`, `PartialApplicative.IsPCA.hasId`, `PartialApplicative.IsPCA.hasComp`: combinatory completeness laws for $K$ and partial combinatory algebras.
- `PartialApplicative.ofMul_isMonoidPAS`, `PartialApplicative.ofMul_isPCA`, `PartialApplicative.ofMul_engeler_isPCA`, `PartialApplicative.exists_nontrivial_isPCA`, `PartialApplicative.ofMul_nat_isMonoidPAS`, `PartialApplicative.pi2_bool_isTotal`, `PartialApplicative.not_pi2_bool_hasExt`, `PartialApplicative.partialHeadNat`: bridges to `Monoid` and `CombinatoryAlgebra` and concrete separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Existence of identity and composition combinators in any PCA, submonoid characterization of HasId and HasComp, extensionality from right identity, and term-level K/S laws. (7 declarations; van Oosten 2008)
- *theorem, exact match* — Engeler graph algebra induces a nontrivial partial combinatory algebra. (3 declarations; Engeler 1981)

**Sources**: [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*; [Feferman 1975](https://doi.org/10.1007/bfb0062852), *A language and axioms for explicit mathematics*; [Beeson 1985](https://doi.org/10.1007/978-3-642-68952-9), *Foundations of Constructive Mathematics*; [Engeler 1981](https://doi.org/10.1007/bf02483849), *Algebras and combinators*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*


### Realizability Indexed Relations on Partial Applicative Structures

`PaperLib.Computability.TypeTheory.PartialApplicative.IndexedRel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/PartialApplicative/IndexedRel.lean) · 34 public theorems · 9 definitions · 388 lines

Develops the contravariant realizability indexed-relation functor `PaperLib.Computability.PartialApplicative.indexedRel` from `(Type v)ᵒᵖ` into `CategoryTheory.BinRelCat` associated with a partial applicative structure `P : PaperLib.Computability.PartialApplicative R` under standard Lean axioms, following the categorical realizability framework of Hyland, Johnstone, and Pitts and van Oosten. We define the internal implication set `PartialApplicative.impSet`, unindexed and $I$-indexed entailment relations `PartialApplicative.entails` and `PartialApplicative.indexedEntails`, the uniform realizability predicate `PartialApplicative.Realizes`, singleton-fiber relation and `BinRelCat` isomorphisms, preorder lifts `(Type v)ᵒᵖ ⥤ Preord` whenever `P` admits a left identity and composition of represented partial functions (in particular for partial combinatory algebras and monoid PASs), and concrete witnesses on `pi2 Bool` and Engeler's graph-model PCA.

**Main definitions**

- `PaperLib.Computability.PartialApplicative.impSet`, `PaperLib.Computability.PartialApplicative.entails`, `PaperLib.Computability.PartialApplicative.Realizes`, `PaperLib.Computability.PartialApplicative.indexedEntails`: realizability implication sets, unindexed and $I$-indexed entailment relations, and uniform realizability witnesses.
- `PaperLib.Computability.PartialApplicative.indexedRel`: contravariant functor `(Type v)ᵒᵖ ⥤ BinRelCat.{max u v}` sending `I` to `(I → Set R, P.indexedEntails I)` and `f : J → I` to precomposition `(· ∘ f)`.
- `PartialApplicative.uniqueFiberEquiv`, `PartialApplicative.punitFiberEquiv`, `PartialApplicative.uliftPUnitFiberEquiv`, `PartialApplicative.punitFiberIso`: relation and `BinRelCat` isomorphisms identifying unindexed entailment `P.entails` on `Set R` with the singleton-indexed fiber over `PUnit`.

**Main results**

- `PartialApplicative.HasId.isReflexive_indexedRel_obj`, `PartialApplicative.HasComp.isTransitive_indexedRel_obj`, `PartialApplicative.exists_comp_preordToBinRelCat_of_hasId_of_hasComp`, `PartialApplicative.IsPCA.exists_comp_preordToBinRelCat`, `PartialApplicative.IsMonoidPAS.exists_comp_preordToBinRelCat`: fiberwise reflexivity and transitivity from `HasId` and `HasComp` and strict functorial factorization of `P.indexedRel` through `Preord.toBinRelCat`.
- `PartialApplicative.pi2_indexedEntails_iff`, `PartialApplicative.pi2_bool_indexedEntails_iff`, `PartialApplicative.ofMul_engeler_factors_preord_not_isAntisymmetric`: pointwise-inclusion realizability on `pi2` and non-antisymmetric preorderal realizability on Engeler's PCA.

**Literature-linked results**

- *theorem, exact match* — Reflexivity and transitivity of realizability entailment and factorization of the indexed-relation functor through Preord for PCAs and monoid PASs. (6 declarations; Hyland, Johnstone & Pitts 1980)

**Sources**: [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*; [Kleene 1945](https://doi.org/10.2307/2269016), *On the interpretation of intuitionistic number theory*; [Engeler 1981](https://doi.org/10.1007/bf02483849), *Algebras and combinators*


### Order-Theoretic Partial Combinatory Algebras, Combinatory Completeness, and $K_1$

`PaperLib.Computability.TypeTheory.PartialCombinatoryAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/PartialCombinatoryAlgebra.lean) · 79 public theorems · 27 definitions · 1,178 lines

This module develops order-theoretic partial applicative posets, applicative filters, order-theoretic partial combinatory algebras (PCAs), single-variable and multivariable combinatory completeness via bracket abstraction, the embedding of total combinatory algebras via discrete posets, and Kleene's first algebra $K_1$ on $\mathbb{N}$ via `Nat.Partrec.Code`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PartialApplicativePoset`, `PartialApplicativePoset.DiscretePoset`: partial applicative posets and the discrete equality order wrapper on arbitrary types.
- `PartialApplicativePoset.IsTotal`, `PartialApplicativePoset.IsDiscrete`, `PartialApplicativePoset.appPart`, `PartialApplicativePoset.PartLe`, `PartialApplicativePoset.foldlApp`: totality, discreteness, lifted partial application, the Kleene approximation order, and left-associated list application.
- `PartialApplicativePoset.IsApplicativeFilter`, `PartialApplicativePoset.IsAbsoluteFilter`: upward-closed subsets closed under defined application and absolute filters.
- `PartialCombinatoryAlgebra`, `PartialCombinatoryAlgebra.iComb`, `PartialCombinatoryAlgebra.ofCombinatoryAlgebra`: order-theoretic partial combinatory algebras, the derived identity combinator $I = (S \cdot K) \cdot K$, and the embedding of total combinatory algebras.
- `PartialCombinatoryAlgebra.PCATerm`, `PartialCombinatoryAlgebra.PCATerm.constSet`, `PartialCombinatoryAlgebra.PCATerm.freeVars`, `PartialCombinatoryAlgebra.PCATerm.eval`, `PartialCombinatoryAlgebra.PCATerm.abstract`: applicative terms, evaluation, and bracket abstraction.
- `PartialCombinatoryAlgebra.kleeneApp`, `PartialCombinatoryAlgebra.kleeneFirstPCA`: partial application and Kleene's first algebra $K_1$ on `DiscretePoset ℕ`.

**Main results**

- `PartialApplicativePoset.appPart_mono`, `PartialApplicativePoset.foldlApp_append`, `PartialApplicativePoset.foldlApp_mono_head`: monotonicity of lifted application and associativity/monotonicity of iterated application.
- `PartialCombinatoryAlgebra.iComb_mem`, `PartialCombinatoryAlgebra.iComb_app_le`: filter membership and order-theoretic identity reduction $I \cdot a \le a$.
- `PartialCombinatoryAlgebra.subsingleton_iff_kComb_eq_sComb`, `PartialCombinatoryAlgebra.kComb_ne_sComb`: degeneracy characterization (`Subsingleton P ↔ kComb = sComb`) and separation $K \ne S$ in nontrivial PCAs.
- `PartialCombinatoryAlgebra.PCATerm.eval_abstract_dom`, `PartialCombinatoryAlgebra.PCATerm.eval_abstract_app_le`, `PartialCombinatoryAlgebra.PCATerm.eval_abstract_mem_filter`, `PartialCombinatoryAlgebra.PCATerm.combinatory_completeness`: single-variable and multivariable combinatory completeness with filter preservation.
- `PartialCombinatoryAlgebra.kleeneFirstPCA_isDiscrete`, `PartialCombinatoryAlgebra.kleeneFirstPCA_isAbsolute`, `PartialCombinatoryAlgebra.not_isTotal_kleeneFirstPCA`, `PartialCombinatoryAlgebra.kleeneFirstPCA_kComb_ne_sComb`, `PartialCombinatoryAlgebra.exists_total_discrete_pca`, `PartialCombinatoryAlgebra.exists_nontotal_discrete_pca`: properties of $K_1$ and separation between total and strictly partial discrete PCAs.

**Sources**: Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; Odifreddi 1989, *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Carneiro 2019](https://doi.org/10.4230/lipics.itp.2019.12), *Formalizing Computability Theory via Partial Recursive Functions*


### Polyset Structures, Predicative Models, and Semantic Induction

`PaperLib.Computability.TypeTheory.PolysetModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/PolysetModel.lean) · 80 public theorems · 18 definitions · 1,047 lines

Flags: 2 formalization caveats

This module develops Geuvers' polyset structures and predicative structures over arbitrary applicative structures (`Mul A`) and total combinatory algebras (`CombinatoryAlgebra A`), canonical polyset examples (full, simple, proof-irrelevance, constant-generated, and power polyset structures), semantic Leibniz equality, and semantic natural-number induction. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CombinatoryAlgebra.depProd`, `CombinatoryAlgebra.arrowSet`: semantic dependent product $\prod_{t \in X} F(t)$ and non-dependent function space $X \to Y$ over any magma $(A, \cdot)$.
- `CombinatoryAlgebra.PolysetStructure`: polyset structures $\mathcal{P} \subseteq \wp(A)$ closed under $A$, $\emptyset$, arbitrary intersections, and dependent products, equipped with `SetLike` and `PartialOrder` instances.
- `CombinatoryAlgebra.PolysetStructure.full`, `CombinatoryAlgebra.PolysetStructure.simple`, `CombinatoryAlgebra.PolysetStructure.proofIrrelevance`, `CombinatoryAlgebra.PolysetStructure.generated`, `CombinatoryAlgebra.PolysetStructure.power`: canonical polyset structures.
- `CombinatoryAlgebra.KindVal`, `CombinatoryAlgebra.ConstructorVal`, `CombinatoryAlgebra.KindVal.WellFormed`, `CombinatoryAlgebra.ConstructorVal.Mem`, `CombinatoryAlgebra.ConstructorVal.app`, `CombinatoryAlgebra.ConstructorVal.toSet`, `CombinatoryAlgebra.KindVal.emptyConst`, `CombinatoryAlgebra.KindVal.univConst`: semantic predicative structure of kind values and constructor values over a polyset structure.
- `CombinatoryAlgebra.leibnizSet`, `CombinatoryAlgebra.semIndNat`: semantic Leibniz equality and semantic natural-number induction over a polyset structure.

**Main results**

- `CombinatoryAlgebra.PolysetStructure.univ_mem`, `CombinatoryAlgebra.PolysetStructure.empty_mem`, `CombinatoryAlgebra.PolysetStructure.sInter_mem`, `CombinatoryAlgebra.PolysetStructure.iInter_mem`, `CombinatoryAlgebra.PolysetStructure.biInter_mem`, `CombinatoryAlgebra.PolysetStructure.inter_mem`, `CombinatoryAlgebra.PolysetStructure.depProd_mem`, `CombinatoryAlgebra.PolysetStructure.arrowSet_mem`: closure operations on polyset structures.
- `CombinatoryAlgebra.PolysetStructure.simple_ne_full`, `CombinatoryAlgebra.PolysetStructure.generated_ne_simple`, `CombinatoryAlgebra.PolysetStructure.generated_ne_full`, `CombinatoryAlgebra.PolysetStructure.power_ne_simple`, `CombinatoryAlgebra.PolysetStructure.power_ne_full`, `CombinatoryAlgebra.PolysetStructure.exists_power_ne_simple_and_full`: membership characterizations and distinctness benchmarks for canonical polyset structures.
- `CombinatoryAlgebra.KindVal.emptyConst_mem`, `CombinatoryAlgebra.KindVal.univConst_mem`, `CombinatoryAlgebra.KindVal.exists_mem_of_wellFormed`: every well-formed semantic kind is inhabited.
- `CombinatoryAlgebra.leibnizSet_mem`, `CombinatoryAlgebra.leibnizSet_nonempty_iff`: membership and characterization of semantic Leibniz equality as equality in a combinatory algebra.
- `CombinatoryAlgebra.semIndNat_mem`, `CombinatoryAlgebra.eq_range_iterate_of_semIndNat_nonempty`, `CombinatoryAlgebra.semIndNat_eq_empty_of_mem_generated_not_range`, `CombinatoryAlgebra.semIndNat_singleton_nonempty`, `CombinatoryAlgebra.exists_generated_semIndNat_eq_empty`: semantic natural-number induction, orbit characterization when inhabited, and constant-generated countermodels.

**Sources**: Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*; [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; [Geuvers 1995](https://doi.org/10.1007/3-540-60579-7_2), *A short and flexible proof of strong normalization for the calculus of constructions*; [Geuvers 2001](https://openalex.org/W7074163577), *Induction is not derivable in second order dependent type theory*


### Conservative Elimination of Product Types in Gödel's System $\mathrm{T}$

`PaperLib.Computability.TypeTheory.ProductElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/ProductElimination.lean) · 9 public theorems · 37 definitions · 801 lines

This module proves, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), that the binary-product extension of Gödel's System $\mathrm{T}$ (`SystemT.ProdType`, `SystemT.ProdTerm`, `SystemT.IsProdDefinable`) is a conservative extension of pure System $\mathrm{T}$ (`SimpleType`, `SystemT.Term`, `SystemT.IsDefinable`) at every finite simple type $\sigma$ (Troelstra 1973, §1.6; Kohlenbach 2008, §3.3).

**Main definitions**

- `SystemT.ProdType.curryArrows`, `SystemT.ProdType.flatten`, `SystemT.ProdType.TupleCarrier`, `SystemT.ProdType.flatEquiv`: stack-curried type flattening of product-extended finite types into lists of pure simple types and the canonical semantic carrier bijection.
- `SystemT.ProdClosedTerm.toPure`: syntactic extraction of a closed pure System $\mathrm{T}$ term from any closed $\mathrm{T}^\times$-term at an embedded pure type `ProdType.ofSimple σ`.

**Main results**

- `SystemT.ProdClosedTerm.eval_toPure`: denotational soundness of `SystemT.ProdClosedTerm.toPure`.
- `SystemT.isDefinable_of_isProdDefinable`, `SystemT.isProdDefinable_iff_isDefinable`: conservativity of product-extended System $\mathrm{T}$ over pure System $\mathrm{T}$ at every simple type $\sigma$.
- `SystemT.exists_not_isProdDefinable_nat_fun`: existence of a function $\mathbb{N} \to \mathbb{N}$ not definable in product-extended System $\mathrm{T}$.

**Sources**: [Troelstra 1973](https://doi.org/10.1007/bfb0066739), *Metamathematical Investigation of Intuitionistic Arithmetic and Analysis*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*


### Pure Type System Syntax, Capture-Avoiding Substitution, and $\beta$-Confluence

`PaperLib.Computability.TypeTheory.PureTypeSystem.Conversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/PureTypeSystem/Conversion.lean) · 83 public theorems · 10 definitions · 1,035 lines

This module formalizes the universe-polymorphic de Bruijn term syntax of Pure Type Systems (PTS) over arbitrary sorts `S : Type u` and constants `C : Type v`, shifting and single-variable capture-avoiding substitution, one-step $\beta$-reduction (`BetaStep`), $\beta$-conversion (`BetaConv`), conversion modulo an auxiliary relation (`ConvUnder`), parallel $\beta$-reduction (`ParRed`), Takahashi's complete development (`completeDev`), and the Church–Rosser / confluence theorem for $\beta$-reduction via `PaperLib.Logic.ProofTheory.Rewriting`. All declarations live in `namespace PaperLib.Computability.TypeTheory.PureTypeSystem` and are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Computability.TypeTheory.PureTypeSystem.Term`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Term.arrow`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Term.comp`: de Bruijn PTS terms (`sort`, `var`, `const`, `app`, `lam`, `pi`), non-dependent arrows, and function composition.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.shift`, `PaperLib.Computability.TypeTheory.PureTypeSystem.subst`: index-lifting and capture-avoiding substitution along with their standard commutation and cancellation identities.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaStep`, `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaConv`, `PaperLib.Computability.TypeTheory.PureTypeSystem.ConvUnder`: one-step $\beta$-reduction, $\beta$-convertibility, and convertibility modulo an auxiliary relation.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.ParRed`, `PaperLib.Computability.TypeTheory.PureTypeSystem.completeDev`: parallel $\beta$-reduction and Takahashi's complete parallel development.

**Main results**

- `PaperLib.Computability.TypeTheory.PureTypeSystem.shift_zero`, `PaperLib.Computability.TypeTheory.PureTypeSystem.shift_shift_add`, `PaperLib.Computability.TypeTheory.PureTypeSystem.shift_shift_comm`, `PaperLib.Computability.TypeTheory.PureTypeSystem.shift_subst_ge`, `PaperLib.Computability.TypeTheory.PureTypeSystem.shift_subst_lt`, `PaperLib.Computability.TypeTheory.PureTypeSystem.subst_shift_cancel`, `PaperLib.Computability.TypeTheory.PureTypeSystem.subst_shift_self`, `PaperLib.Computability.TypeTheory.PureTypeSystem.subst_subst`: de Bruijn shifting and capture-avoiding substitution algebra.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.ParRed.takahashi`, `PaperLib.Computability.TypeTheory.PureTypeSystem.betaStep_isConfluent`, `PaperLib.Computability.TypeTheory.PureTypeSystem.betaStep_isChurchRosser`: Takahashi's parallel-reduction triangle property, confluence, and Church–Rosser theorem for `BetaStep`.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaConv.eq_of_isNormalForm`, `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaConv.sort_inj`, `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaConv.var_inj`, `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaConv.const_inj`, `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaConv.not_sort_pi`, `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaConv.pi_inj`, `PaperLib.Computability.TypeTheory.PureTypeSystem.BetaConv.lam_inj`, `PaperLib.Computability.TypeTheory.PureTypeSystem.betaConv_of_iterate_completeDev_eq`: normal-form uniqueness, constructor discrimination and injectivity, and $\beta$-convertibility from shared iterates of `completeDev`.

**Sources**: Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*; Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; [Takahashi 1995](https://doi.org/10.1006/inco.1995.1057), *Parallel reductions in λ-calculus*


### Pure Type System Specifications, Typing Derivations, and Inversion

`PaperLib.Computability.TypeTheory.PureTypeSystem.Typing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/PureTypeSystem/Typing.lean) · 70 public theorems · 23 definitions · 1,287 lines

This module formalizes Barendregt-style Pure Type System (PTS) specifications (`PTSSpec`), standard two- and three-sort PTS instances (`stlc`, `lambda2`, `lambdaOmega`, `lambdaC`, `lambdaHOL`, `lambdaUMinus`, `lambdaU`, `typeInType`), context-compatible conversion closures (`CompatClosure`, `CompatConv`), the PTS typing judgement (`Derivable`) parameterized by a constant signature `sig` and conversion relation `conv`, context validity (`ValidCtx`), general weakening (`weaken_insert`), substitution (`subst`), derived arrow/composition typing rules, structural inversion lemmas, and separation between $\lambda\mathsf{HOL}$ and $\lambda\mathsf{U}^{-}$. All declarations live in `namespace PaperLib.Computability.TypeTheory.PureTypeSystem` and are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.ofPairs`: PTS sort axiom and rule specifications.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.Sort2`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Sort3`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.stlc`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.lambda2`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.lambdaOmega`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.lambdaC`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.lambdaHOL`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.lambdaUMinus`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.lambdaU`, `PaperLib.Computability.TypeTheory.PureTypeSystem.PTSSpec.typeInType`: standard PTS sort universes and $\lambda$-cube / higher-order logic specifications.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.CompatClosure`, `PaperLib.Computability.TypeTheory.PureTypeSystem.CompatConv`: congruence closure of an auxiliary relation `R` and $\beta R$-convertibility (`ConvUnder (CompatClosure R)`).
- `PaperLib.Computability.TypeTheory.PureTypeSystem.EmptySig`, `PaperLib.Computability.TypeTheory.PureTypeSystem.ClosedAt`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable`, `PaperLib.Computability.TypeTheory.PureTypeSystem.ValidCtx`: PTS typing judgements, context validity, and closedness predicates.

**Main results**

- `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.weaken_insert`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.subst`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.arrow_pi`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.arrow_lam`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.arrow_app`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.comp_lam`: structural metatheorems and derived non-dependent arrow and composition rules.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.sort_inv`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.const_inv`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.var_zero_inv`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.pi_inv`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.lam_inv`, `PaperLib.Computability.TypeTheory.PureTypeSystem.Derivable.app_inv`: inversion lemmas for PTS typing derivations.
- `PaperLib.Computability.TypeTheory.PureTypeSystem.lambdaHOL_not_derivable_impredicative_box`, `PaperLib.Computability.TypeTheory.PureTypeSystem.lambdaUMinus_derivable_impredicative_box`, `PaperLib.Computability.TypeTheory.PureTypeSystem.not_derivable_star_star_lambdaHOL`, `PaperLib.Computability.TypeTheory.PureTypeSystem.exists_derivable_lambdaHOL`, `PaperLib.Computability.TypeTheory.PureTypeSystem.exists_not_derivable_lambdaHOL`: separation between $\lambda\mathsf{HOL}$ and $\lambda\mathsf{U}^{-}$, consistency of sort axioms, and non-vacuity witnesses.

**Sources**: Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*; [Nederpelt & Geuvers 2014](https://doi.org/10.1017/cbo9781139567725), *Type theory and formal proof. An introduction*; [Coquand & Huet 1988](https://doi.org/10.1016/0890-5401(88)90005-3), *The calculus of constructions*; [Geuvers 1995](https://doi.org/10.1007/3-540-60579-7_2), *A short and flexible proof of strong normalization for the calculus of constructions*


### Structural Congruence, Reduction, Liveness, and Lazy Semantics in APCP

`PaperLib.Computability.TypeTheory.SessionType.APCP.Semantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/SessionType/APCP/Semantics.lean) · 48 public theorems · 16 definitions · 1,189 lines

This module formalizes the operational semantics of Asynchronous Priority-based Classical Processes (APCP) unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): structural congruence (`APCP.StructCong`, mutual with `APCP.StructCongBranches`), communication-action guardedness (`APCP.Proc.hasComm`), standard and `k`-step reduction (`APCP.Step`, `APCP.MultiStep`, `APCP.StepN`), process liveness (`APCP.IsLive`), labeled reduction (`APCP.StepLabel`, `APCP.LabeledStep`), the bound forwarded continuation predicate (`APCP.HasBoundContLink`, `APCP.BoundFwdCont`), and the lazy forwarded semantics (`APCP.LazyArrow`, `APCP.LazyStepAnn`, `APCP.LazyStep`, `APCP.LazyMultiStep`, `APCP.LazyPlusStep`), together with non-vacuity and separation witnesses.

**Main definitions**

- `APCP.StructCong`, `APCP.StructCongBranches`: structural congruence `≡` on APCP processes and pointwise structural congruence on branch lists.
- `APCP.Proc.hasComm`: boolean predicate detecting whether a process contains any communication prefix (`output`, `input`, `select`, or `branch`).
- `APCP.Step`, `APCP.MultiStep`, `APCP.StepN`: single-step standard reduction `⟶`, reflexive-transitive closure `⟶*`, and `k`-step indexed reduction `⟶^k`.
- `APCP.EvalCtx.NoRecDef`: predicate asserting that an evaluation context contains no enclosing recursion binder.
- `APCP.IsLive`: process liveness `live(P)`.
- `APCP.StepLabel`, `APCP.StepLabel.hasSubject`, `APCP.LabeledStep`: transition labels `α`, subject-channel predicate, and labeled reduction `⟶_α`.
- `APCP.HasBoundContLink`, `APCP.BoundFwdCont`: link relation and bound forwarded continuation predicate `bcont_{x,y}(P)`.
- `APCP.LazyArrow`, `APCP.LazyStepAnn`, `APCP.LazyStep`, `APCP.LazyMultiStep`, `APCP.LazyPlusStep`: arrow annotations and lazy forwarded reduction relations `⟶L^S`, `⟶L`, `⟶L*`, and `⟶L+`.

**Main results**

- `APCP.StructCongBranches.refl`, `APCP.StructCongBranches.symm`, `APCP.StructCongBranches.trans`, `APCP.StructCong.equivalence`, `APCP.StructCong.fill`, `APCP.StructCong.recUnfold_eq`, `APCP.StructCong.hasComm_eq`: equivalence, evaluation-context congruence, recursion unfolding, and `hasComm`-invariance of structural congruence.
- `APCP.Step.evalCtx`, `APCP.stepN_to_multiStep`: context closure and multi-step embedding for standard reduction.
- `APCP.IsLive.of_structCong`, `APCP.IsLive.res`, `APCP.IsLive.par`, `APCP.Step.isLive`: congruence invariance, context preservation, and reducibility-implies-liveness.
- `APCP.LabeledStep.evalCtx`, `APCP.step_iff_exists_labeledStep`: context closure and exact equivalence between standard and labeled reduction.
- `APCP.boundFwdCont_symm`, `APCP.boundFwdCont_of_structCong`: symmetry and structural congruence invariance of `BoundFwdCont`.
- `APCP.LazyStepAnn.evalCtx`, `APCP.LazyStep.evalCtx_dot`, `APCP.LazyStep.struct`, `APCP.lazyPlusStep_to_lazyMultiStep`: context closure, structural congruence invariance, and transitive embedding for lazy forwarded reduction.
- `APCP.exists_step_nontrivial`, `APCP.exists_lazyStep_dot_nontrivial`, `APCP.exists_lazyStep_fwdPair_nontrivial`, `APCP.exists_not_lazyStepAnn_dot_of_step`: non-vacuity and separation witnesses for standard and lazy reduction.

**Sources**: [van den Heuvel & Pérez 2021](https://doi.org/10.4204/eptcs.347.3), *Deadlock Freedom for Asynchronous and Cyclic Process Networks*; [Dardha & Gay 2018](https://doi.org/10.1007/978-3-319-89366-2_5), *A New Linear Logic for Deadlock-Free Session-Typed Processes*; [Wadler 2012](https://doi.org/10.1145/2364527.2364568), *Propositions As Sessions*; [DeYoung, Caires, Pfenning & Toninho 2012](https://doi.org/10.4230/lipics.csl.2012.228), *Cut Reduction in Linear Logic as Asynchronous Session-Typed Communication*


### $\alpha$-Equivalence, Substitution, Recursion Unfolding, and Prefix Sugar in APCP

`PaperLib.Computability.TypeTheory.SessionType.APCP.Subst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/SessionType/APCP/Subst.lean) · 78 public theorems · 16 definitions · 1,491 lines

This module develops cofinite $\alpha$-equivalence, canonical fresh-name selection, simultaneous and single capture-avoiding channel-name substitution, guarded recursion unfolding, sugared sequential prefix combinators, and a binder-coincidence refutation witness for APCP process terms.

**Main declarations**

- `PaperLib.APCP.AlphaEq`, `PaperLib.APCP.AlphaEqBranches`, `PaperLib.APCP.AlphaEq.refl`, `PaperLib.APCP.AlphaEq.symm`, `PaperLib.APCP.AlphaEq.trans`, `PaperLib.APCP.AlphaEq.equivalence`, `PaperLib.APCP.AlphaEq.permName`, `PaperLib.APCP.AlphaEq.size_eq`, `PaperLib.APCP.AlphaEq.fn_eq`: cofinite $\alpha$-equivalence and equivariance.
- `PaperLib.APCP.freshName`, `PaperLib.APCP.freshName_notMem`: canonical fresh-name choice.
- `PaperLib.APCP.Proc.substSim`, `PaperLib.APCP.Proc.substSim_def`, `PaperLib.APCP.Proc.fn_substSim`, `PaperLib.APCP.Proc.substSim_id`, `PaperLib.APCP.Proc.substSim_eq_of_eqOn`: simultaneous capture-avoiding channel substitution.
- `PaperLib.APCP.Proc.substListFn`, `PaperLib.APCP.Proc.substName`, `PaperLib.APCP.Proc.substNames`: single and parallel list-based channel substitutions.
- `PaperLib.APCP.Proc.unfoldRec`, `PaperLib.APCP.Proc.unfoldRec_def`, `PaperLib.APCP.Proc.fn_unfoldRec_subset`, `PaperLib.APCP.Proc.fn_unfoldRec_subset_of_subset`: capture-avoiding recursion unfolding.
- `PaperLib.APCP.boundOutputWith`, `PaperLib.APCP.boundOutput`, `PaperLib.APCP.boundSelectWith`, `PaperLib.APCP.boundSelect`, `PaperLib.APCP.sugaredInputWith`, `PaperLib.APCP.sugaredInput`, `PaperLib.APCP.sugaredBranchWith`, `PaperLib.APCP.sugaredBranch`: derived sequential prefix combinators.
- `PaperLib.APCP.exists_not_alphaEq_distinct_vs_collided`: binder-coincidence refutation witness.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; [DeYoung, Caires, Pfenning & Toninho 2012](https://doi.org/10.4230/lipics.csl.2012.228), *Cut Reduction in Linear Logic as Asynchronous Session-Typed Communication*; [Dardha & Gay 2018](https://doi.org/10.1007/978-3-319-89366-2_5), *A New Linear Logic for Deadlock-Free Session-Typed Processes*


### Syntax, Names, Permutations, Contractiveness, and Contexts in APCP

`PaperLib.Computability.TypeTheory.SessionType.APCP.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/SessionType/APCP/Syntax.lean) · 157 public theorems · 10 definitions · 1,361 lines

This module formalizes the core process syntax of Asynchronous Priority-based Classical Processes (APCP) with parameterized recursion, together with structural size and recursion principles, free, active, and pending channel names, free recursion variables, bijective renamings, guardedness and contractiveness, and process evaluation contexts.

**Main declarations**

- `APCP.Proc`, `APCP.Proc.stdRes`, `APCP.Proc.fwdRes`, `APCP.Proc.size`, `APCP.Proc.size_pos`, `APCP.Proc.size_lt_branch_of_mem`, `APCP.Proc.recOnStrong`, `APCP.Proc.size_rec`: process syntax and structural induction principles.
- `APCP.Proc.fn`, `APCP.Proc.frv`, `APCP.Proc.an`, `APCP.Proc.an_subset_fn`, `APCP.Proc.pn`: free, active, and pending channel names and free recursion variables.
- `APCP.Proc.permName`, `APCP.Proc.permRec`, `APCP.Proc.permName_one`, `APCP.Proc.permName_mul`, `APCP.Proc.fn_permName`, `APCP.Proc.mem_fn_permName`, `APCP.Proc.an_permName`, `APCP.Proc.pn_permName`, `APCP.Proc.permName_swap_conj`, `APCP.Proc.permRec_one`, `APCP.Proc.permRec_mul`, `APCP.Proc.frv_permRec`: bijective permutations and equivariance laws.
- `APCP.Proc.hasActionOrFwd`, `APCP.Proc.unguardedRecCalls`, `APCP.Proc.unguardedRecCalls_eq_frv_of_not_hasActionOrFwd`, `APCP.Proc.IsContractive`, `APCP.Proc.isContractive_permName`: action guardedness and contractiveness.
- `APCP.EvalCtx`, `APCP.EvalCtx.fill`, `APCP.EvalCtx.fn`, `APCP.EvalCtx.permName`, `APCP.EvalCtx.fill_permName`, `APCP.EvalCtx.fn_permName`: evaluation contexts.
- `APCP.exists_live_shape`, `APCP.exists_not_isContractive`: contractiveness non-vacuity and refutation witnesses.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; [Wadler 2012](https://doi.org/10.1145/2364527.2364568), *Propositions As Sessions*; [Dardha & Gay 2018](https://doi.org/10.1007/978-3-319-89366-2_5), *A New Linear Logic for Deadlock-Free Session-Typed Processes*; [DeYoung, Caires, Pfenning & Toninho 2012](https://doi.org/10.4230/lipics.csl.2012.228), *Cut Reduction in Linear Logic as Asynchronous Session-Typed Communication*


### Priority-Annotated Typing and Unfolding Relations in APCP

`PaperLib.Computability.TypeTheory.SessionType.APCP.Typing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/SessionType/APCP/Typing.lean) · 33 public theorems · 5 definitions · 1,330 lines

This module formalizes the parameterized linear session typing judgment `APCP.HasTypeGen` for Asynchronous Priority-based Classical Processes (APCP), its priority-checked specialization `APCP.HasType` and priority-erased specialization `APCP.HasUnprioType`, priority-check monotonicity, the up-to-unfolding context relation `APCP.TypingUnfold` and its symmetric closure `APCP.TypingUnfoldEquiv`, reflexivity on typed processes, and constructive non-vacuity and priority-separation witnesses under standard Lean axioms.

**Main declarations**

- `APCP.HasTypeGen`, `APCP.HasTypeGenBranches`, `APCP.HasType`, `APCP.HasUnprioType`: inductive priority-annotated and priority-erased session typing judgments.
- `APCP.hasTypeGenBranches_iff_forall₂`, `APCP.HasTypeGen.branch_of_forall₂`, `APCP.HasTypeGen.ind`: `List.Forall₂` branch equivalence and single-motive induction eliminator.
- `APCP.hasTypeGen_mono_checkPrio`, `APCP.hasType_to_hasUnprioType`: monotonicity of typing under erasure of priority checks.
- `APCP.TypeUnfoldEquiv`, `APCP.TypeUnfoldEquivBranches`, `APCP.HasOuterTensor`, `APCP.CtxUnfoldEquiv`: congruence-equivalence on session types and linear contexts up to arbitrary recursive folding and unfolding.
- `APCP.TypingUnfold`, `APCP.TypingUnfoldBranches`, `APCP.TypingUnfoldEquiv`, `APCP.TypingUnfoldEquiv_def`, `APCP.TypingUnfoldEquiv_iff`, `APCP.TypingUnfoldEquiv.symm`, `APCP.TypingUnfoldEquiv.trans`, `APCP.TypingUnfold.refl_of_hasTypeGen`: asymmetric and symmetric context-unfolding relations together with reflexivity, transitivity, and context soundness.
- `APCP.exists_hasType_nontrivial`, `APCP.exists_hasUnprioType_not_hasType`, `APCP.exists_hasType_shadowed_binder`, `APCP.exists_typingUnfoldEquiv_two_unfold`, `APCP.exists_not_typingUnfoldEquiv_prioMismatch`: closed nontrivial typing, priority-check separation, shadowed-binder, multi-step unfolding, and priority-mismatch witnesses.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; [Dardha & Gay 2018](https://doi.org/10.1007/978-3-319-89366-2_5), *A New Linear Logic for Deadlock-Free Session-Typed Processes*; [Wadler 2012](https://doi.org/10.1145/2364527.2364568), *Propositions As Sessions*; [Kobayashi 2006](https://doi.org/10.1007/11817949_16), *A new type system for deadlock-free processes*; [DeYoung, Caires, Pfenning & Toninho 2012](https://doi.org/10.4230/lipics.csl.2012.228), *Cut Reduction in Linear Logic as Asynchronous Session-Typed Communication*


### Priority-Annotated Session Types and Linear Contexts

`PaperLib.Computability.TypeTheory.SessionType.Priority` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/SessionType/Priority.lean) · 159 public theorems · 13 definitions · 1,384 lines

This module formalizes inductive priority-annotated session types `SessionType.PriorityType` over arbitrary label and recursion-variable alphabets, together with structural size, free, unguarded, and non-tail recursion variables, contractiveness (`IsContractive`), duality (`dual`), minimum action priority (`pr`), priority lifting (`lift`), maximum priority (`topPriority`), variable permutations (`perm`), capture-avoiding recursion-variable substitution (`subst`), recursive type unfolding (`unfold`), and finite-map linear and recursive contexts (`LinCtx`, `RecCtx`) with mapping, duality, lifting, minimum-priority, maximum-list-priority, and zipped-context operations.

**Main declarations**

- `SessionType.PriorityType`, `SessionType.PriorityType.size`: inductive syntax and positive structural size of priority-annotated session types.
- `SessionType.PriorityType.frv`, `SessionType.PriorityType.unguardedVars`, `SessionType.PriorityType.nonTailVars`, `SessionType.PriorityType.IsContractive`: free, unguarded, and non-tail recursion variables and contractiveness.
- `SessionType.PriorityType.dual`, `SessionType.PriorityType.pr`, `SessionType.PriorityType.lift`, `SessionType.PriorityType.topPriority`: duality involution, head action priority in `ℕ∞`, uniform priority lifting, and maximum priority.
- `SessionType.PriorityType.perm`, `SessionType.PriorityType.subst`, `SessionType.PriorityType.unfold`: bijective variable permutations, capture-avoiding substitution, and priority-lifted recursive unfolding commuting with duality.
- `SessionType.LinCtx`, `SessionType.RecCtx`, `SessionType.mapLinCtx`, `SessionType.dualEnv`, `SessionType.liftEnv`, `SessionType.prEnv`, `SessionType.topPriorityList`, `SessionType.ctxOfZip`: finite-map linear and recursive contexts and their operations.
- `SessionType.exists_priorityType_nontrivial`, `SessionType.exists_isContractive_mu`, `SessionType.exists_not_isContractive`, `SessionType.exists_not_isContractive_nonTail`: non-vacuity and refutation witnesses for contractive priority-annotated session types.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; [Dardha & Gay 2018](https://doi.org/10.1007/978-3-319-89366-2_5), *A New Linear Logic for Deadlock-Free Session-Typed Processes*; [Wadler 2012](https://doi.org/10.1145/2364527.2364568), *Propositions As Sessions*; [Kobayashi 2006](https://doi.org/10.1007/11817949_16), *A new type system for deadlock-free processes*


### Simple Type Hierarchy and Higher-Order Functionals

`PaperLib.Computability.TypeTheory.SimpleType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/SimpleType.lean) · 55 public theorems · 12 definitions · 470 lines

This module formalizes the inductive syntax of simple types (`SimpleType`), their full set-theoretic function-space interpretation `SimpleType.interp` over an arbitrary ground type $B$ and Kleene's finite-type specialization `SimpleType.carrier` over $\mathbb{N}$, type order `SimpleType.order` and arrow rank `SimpleType.rank`, pure types `SimpleType.pureType` and `SimpleType.IsPure`, canonical constant functionals `SimpleType.constFunctional` together with their point-evaluation retractions `SimpleType.evalAtConst`, induced function-space equivalences `SimpleType.interpEquiv`, and preservation of subsingleton, nonempty, nontrivial, finite, and infinite cardinality properties across all higher types.

**Main declarations**

- `SimpleType`, `SimpleType.interp`, `SimpleType.carrier`: simple type syntax and full function-space interpretations over a general ground type $B$ and over $\mathbb{N}$.
- `SimpleType.order`, `SimpleType.rank`, `SimpleType.pureType`, `SimpleType.IsPure`: type order (level), arrow constructor rank, pure type embedding $\mathbb{N} \hookrightarrow \mathrm{SimpleType}$, and pure type predicate.
- `SimpleType.order_le_rank`, `SimpleType.exists_order_lt_rank`, `SimpleType.order_pureType`, `SimpleType.rank_pureType`, `SimpleType.pureType_injective`, `SimpleType.isPure_iff_base_or_arrow`, `SimpleType.order_eq_rank_of_isPure`: order-rank bounds, strict separation witness, pure-type level formulas, and inductive characterization of pure types.
- `SimpleType.constFunctional`, `SimpleType.evalAtConst`, `SimpleType.interpEquiv`, `SimpleType.zeroFunctional`, `SimpleType.oneFunctional`: canonical constant functionals, constant-argument evaluation retractions, functorial equivalences induced by ground bijections, and Kleene zero/one functionals over $\mathbb{N}$.
- `SimpleType.evalAtConst_constFunctional`, `SimpleType.leftInverse_evalAtConst_constFunctional`, `SimpleType.evalAtConst_surjective`, `SimpleType.constFunctional_injective`, `SimpleType.subsingleton_interp`, `SimpleType.nonempty_interp`, `SimpleType.nontrivial_interp`, `SimpleType.finite_interp`, `SimpleType.infinite_interp`, `SimpleType.zeroFunctional_ne_oneFunctional`, `SimpleType.nonempty_carrier`, `SimpleType.nontrivial_carrier`, `SimpleType.infinite_carrier`: retraction laws and preservation of cardinality properties across all simple types.

**Sources**: [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*; [Kleene 1959](https://doi.org/10.1090/s0002-9947-1959-0102480-9), *Recursive functionals and quantifiers of finite types. I*


### Gödel's System $\mathrm{T}$: Syntax, Denotational Semantics, and Definability

`PaperLib.Computability.TypeTheory.SystemT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/SystemT.lean) · 59 public theorems · 46 definitions · 924 lines

This module formalizes Gödel's System $\mathrm{T}$ in its simply typed $\lambda$-calculus presentation over the finite-type hierarchy `SimpleType` (`PaperLib.Computability.TypeTheory.SimpleType`), using intrinsic well-typed de Bruijn indices for variable binding and full set-theoretic function-space denotational semantics in `SimpleType.carrier`.

**Main declarations**

- `SystemT.Var`, `SystemT.Term`, `SystemT.ClosedTerm`: well-typed de Bruijn variables, terms, and closed terms of Gödel's System $\mathrm{T}$ over `SimpleType`.
- `SystemT.Env`, `SystemT.Var.eval`, `SystemT.Term.eval`, `SystemT.ClosedTerm.eval`: standard full set-theoretic denotational semantics into `SimpleType.carrier`.
- `SystemT.IsDefinable`: predicate asserting that a functional $f \in \llbracket \sigma \rrbracket$ is denoted by a closed term of System $\mathrm{T}$.
- `SystemT.Term.numeral`, `SystemT.Term.add`, `SystemT.Term.pred`, `SystemT.Term.sub`, `SystemT.Term.max`: standard closed System $\mathrm{T}$ terms for numerals, addition, predecessor, truncated subtraction, and binary maximum, together with their exact denotational evaluation identities.
- `SystemT.ProdType`, `SystemT.ProdType.ofSimple`, `SystemT.ProdType.carrier`, `SystemT.ProdVar`, `SystemT.ProdTerm`, `SystemT.ProdTerm.eval`, `SystemT.ProdTerm.ofTerm`, `SystemT.IsProdDefinable`: product-extended System $\mathrm{T}$ types, terms, semantics, canonical embedding of pure System $\mathrm{T}$, and definability.

**Sources**: [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Troelstra 1973](https://doi.org/10.1007/bfb0066739), *Metamathematical Investigation of Intuitionistic Arithmetic and Analysis*; Sørensen & Urzyczyn 2006, *Lectures on the Curry-Howard isomorphism*; [Gödel 1958](https://doi.org/10.1111/j.1746-8361.1958.tb01464.x), *Über eine bisher noch nicht benützte Erweiterung des finiten Standpunktes*


### Timed Session Process Calculus: Syntax, Well-Formedness, Time Passing, and Reduction

`PaperLib.Computability.TypeTheory.TimedSession.Process` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/TimedSession/Process.lean) · 159 public theorems · 44 definitions · 1,022 lines

Formalization of the timed session process calculus with timers, receive deadlines, timeouts, time-sensitive conditionals, non-deterministic delay guards, recursive definitions, session scopes, and FIFO channel buffers, together with free queues, syntactic well-formedness, receive-urgency sets, the partial time-passing function $\Phi_t(P)$, simultaneous substitution, structural congruence, and instantaneous and time-passing reduction semantics.

**Main declarations**

- `TimedSession.BoundKind`, `TimedSession.WaitBound`, `TimedSession.WaitBound.Mem`, `TimedSession.WaitBound.shift`: deadlines $\diamond n$ and $\infty$, satisfaction, and shifting.
- `TimedSession.Payload`, `TimedSession.BufferMsg`, `TimedSession.ChannelBuffer`, `TimedSession.Process`, `TimedSession.RecvBranch`: payloads, buffers, and process syntax.
- `TimedSession.Process.freeQueues`, `TimedSession.RecvBranch.freeQueuesList`, `TimedSession.Process.WellFormed`, `TimedSession.Process.waitRoles`, `TimedSession.Process.nonEmptyQueueRoles`, `TimedSession.Process.freeRoles`, `TimedSession.Process.freeRecVars`: free queues, well-formedness, urgency, and free names.
- `TimedSession.Process.timePass`, `TimedSession.Process.disjoint_waitRoles_nonEmptyQueueRoles_of_timePass`: time-passing function $\Phi_t(P)$ and its receive-urgency disjointness theorem.
- `TimedSession.Payload.substVal`, `TimedSession.Payload.substRole`, `TimedSession.BufferMsg.substVal`, `TimedSession.BufferMsg.substRole`, `TimedSession.Process.substMap`, `TimedSession.Process.substVal`, `TimedSession.Process.substRole`, `TimedSession.Process.substPayload`, `TimedSession.Process.substLists`: value, role, payload, and simultaneous list substitutions.
- `TimedSession.StructCong`, `TimedSession.ProcessConfig`, `TimedSession.InstStep`, `TimedSession.DelayStep`, `TimedSession.ProcStep`, `TimedSession.ProcReach`: structural congruence, configurations, instantaneous and delay reductions, and reachability.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; [Bocchi, Murgia, Vasconcelos & Yoshida 2019](https://doi.org/10.1007/978-3-030-17184-1_21), *Asynchronous timed session types. From duality to time-sensitive processes*; [Bocchi, Yang & Yoshida 2014](https://doi.org/10.1007/978-3-662-44584-6_29), *Timed multiparty session types*


### Operational Semantics, Well-Formedness, Compatibility, and Progress of Timed Session Types

`PaperLib.Computability.TypeTheory.TimedSession.Semantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/TimedSession/Semantics.lean) · 38 public theorems · 24 definitions · 628 lines

This module formalizes the three-layer labelled transition system (configurations, configurations with FIFO queues, and binary systems), future-enabledness, liveness, syntactic well-formedness rules with safe mixed-choice, compatibility, and system progress for asynchronous binary timed session types.

**Main declarations**

- `TimedSession.ActionLabel`, `TimedSession.Config`, `TimedSession.QueuedConfig`, `TimedSession.BinarySession`: transition labels and three-layer state carriers.
- `TimedSession.CfgStep`, `TimedSession.QueuedStep`, `TimedSession.BinarySessionStep`, `TimedSession.BinarySessionReach`: the three-layer LTS and multi-step binary session reachability.
- `TimedSession.CfgDelayAct`, `TimedSession.FutureEnabledDir`, `TimedSession.FutureEnabled`, `TimedSession.LatestEnabled`, `TimedSession.LiveConfig`: future-enabled, latest-enabled, and live configurations.
- `TimedSession.RecTypeEnv`, `TimedSession.WellFormed`, `TimedSession.ConfigWellFormed`, `TimedSession.TypeWellFormed`: well-formedness judgement $A; \gamma \vdash S$ enforcing feasibility, safe mixed-choice, and delegation well-formedness.
- `TimedSession.QueuedConfig.IsFinal`, `TimedSession.BinarySession.SatisfiesProgress`: final configurations and binary session progress.
- `TimedSession.Compatible`, `TimedSession.CompatibleStrict`: compatibility of paired queued configurations (both up to unfold equivalence and with strict syntactic duality), with symmetry and dual reflexivity theorems.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; [Bocchi, Murgia, Vasconcelos & Yoshida 2019](https://doi.org/10.1007/978-3-030-17184-1_21), *Asynchronous timed session types. From duality to time-sensitive processes*; [Bocchi, Yang & Yoshida 2014](https://doi.org/10.1007/978-3-662-44584-6_29), *Timed multiparty session types*


### Syntax, Duality, Substitution, and Unfold Equivalence of Timed Session Types

`PaperLib.Computability.TypeTheory.TimedSession.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/TimedSession/Syntax.lean) · 62 public theorems · 33 definitions · 864 lines

This module formalizes the syntax of asynchronous binary timed session types with mixed-choice and session delegation, together with communication directions, type duality $\overline{S}$, free recursion variables $\mathrm{fn}(S)$, capture-avoiding substitution $S[S'/\alpha]$, guardedness and contractivity, pairwise distinct branch labels, and unfold equivalence $\equiv_{\mathrm{unfold}}$.

**Main declarations**

- `TimedSession.Direction`, `TimedSession.Direction.dual`: send (`!`) and receive (`?`) directions with involutive duality.
- `TimedSession.SessionType`, `TimedSession.DataType`, `TimedSession.ChoiceOption`, `TimedSession.Message`, `TimedSession.MessageQueue`: mutual inductive syntax of timed session types (choices, recursive types $\mu\alpha. S$, recursion variables $\alpha$, and termination $\mathrm{end}$), payload data types (base sorts or delegations $(\delta, S)$), choice options, messages $l\langle T\rangle$, and FIFO message queues.
- `TimedSession.SessionType.dual`, `TimedSession.SessionType.dual_dual`: structural type duality $\overline{S}$ and its involution theorem.
- `TimedSession.SessionType.freeVars`, `TimedSession.SessionType.CaptureAvoidingSubst`, `TimedSession.SessionType.subst`: free recursion variables $\mathrm{fn}(S)$, capture-avoidance predicate, and variable substitution $S[S'/\alpha]$, with duality commutation laws.
- `TimedSession.SessionType.IsGuarded`, `TimedSession.SessionType.IsContractive`, `TimedSession.SessionType.HasDistinctLabels`: contractivity and pairwise distinct choice label predicates.
- `TimedSession.SessionType.UnfoldEquiv`: inductive unfold-equivalence relation $\equiv_{\mathrm{unfold}}$, closed under duality.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; [Bocchi, Murgia, Vasconcelos & Yoshida 2019](https://doi.org/10.1007/978-3-030-17184-1_21), *Asynchronous timed session types. From duality to time-sensitive processes*; [Bocchi, Yang & Yoshida 2014](https://doi.org/10.1007/978-3-662-44584-6_29), *Timed multiparty session types*


### Type-Checking System and Session Environments for Timed Session Processes

`PaperLib.Computability.TypeTheory.TimedSession.Typing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/TimedSession/Typing.lean) · 120 public theorems · 35 definitions · 1,278 lines

This module formalizes variable environments $\Gamma$, session environments $\Delta$, reading, well-formed, live, delayable, balanced, and fully-balanced session environments, session environment reduction $\Delta \to \Delta'$, and the typing judgement $\Gamma, \theta \vdash P \triangleright \Delta$ for asynchronous timed session processes with safe mixed-choice, timers, deadlines, timeouts, recursion, and session delegation.

**Main definitions**

- `TimedSession.SessionEnv`: session environments $\Delta$ mapping roles to timed configurations and directed endpoint pairs to FIFO message queues, with `empty`, `singletonRole`, `singletonQueue`, `updateRole`, `eraseRole`, `updateQueue`, `eraseQueue`, `Disjoint`, `union`, `delay`, `ofRoleConfigs`, `pairEnv`, and `IsEnd`.
- `TimedSession.SessionEnv.IsTReading`, `TimedSession.SessionEnv.IsBoundReading`, `TimedSession.SessionEnv.WellFormed`, `TimedSession.SessionEnv.IsLive`, `TimedSession.SessionEnv.IsDelayable`: reading, well-formedness, liveness, and delayability predicates on session environments.
- `TimedSession.SessionEnv.BalancedClosed`, `TimedSession.SessionEnv.Balanced`, `TimedSession.SessionEnv.FullyBalanced`: coinductive balanced and fully-balanced session environments.
- `TimedSession.SessionEnvStep`, `TimedSession.SessionEnvReach`: single-step and multi-step session environment reduction.
- `TimedSession.RecSignature`, `TimedSession.VarEnv`, `TimedSession.VarEnv.HasBaseType`, `TimedSession.VarEnv.HasDataType`: variable environments mapping base values to base sorts and recursion variables to trace signatures.
- `TimedSession.HasType`: inductive typing judgement $\Gamma, \theta \vdash P \triangleright \Delta$ covering standard, time-sensitive, sending, branching, timeout, reception, and queue rules.

**Main results**

- `TimedSession.SessionEnv.delay_zero`, `TimedSession.SessionEnv.delay_add`, `TimedSession.SessionEnv.delay_union`, `TimedSession.SessionEnv.union_comm_of_disjoint`, `TimedSession.SessionEnv.union_assoc`: monoidal delay and partial-commutative-monoid union laws on `SessionEnv`.
- `TimedSession.SessionEnv.Balanced.coind`, `TimedSession.SessionEnv.Balanced.closed`, `TimedSession.SessionEnv.Balanced.recv`, `TimedSession.SessionEnv.Balanced.missing_queue`, `TimedSession.SessionEnv.Balanced.compat`, `TimedSession.SessionEnv.balanced_empty`, `TimedSession.SessionEnv.fullyBalanced_empty`, `TimedSession.SessionEnv.fullyBalanced_pair_of_compat`: coinduction, elimination rules, and compatibility-pair construction for balanced and fully-balanced environments.
- `TimedSession.VarEnv.isBase_of_hasDataType`: base-sort property of value typing.
- `TimedSession.HasType.branch_of_exists`, `TimedSession.hasType_nil_empty`: existential branch matching and empty-environment typing of the terminated process.

**Sources**: Sangiorgi & Walker 2001, *The π-calculus: A theory of mobile processes*; [Bocchi, Murgia, Vasconcelos & Yoshida 2019](https://doi.org/10.1007/978-3-030-17184-1_21), *Asynchronous timed session types. From duality to time-sensitive processes*; [Bocchi, Yang & Yoshida 2014](https://doi.org/10.1007/978-3-662-44584-6_29), *Timed multiparty session types*


### Weakly Extensional Combinatory Algebras and $\lambda\beta$/$\lambda\beta c$ Term Models

`PaperLib.Computability.TypeTheory.WeaklyExtensionalCA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TypeTheory/WeaklyExtensionalCA.lean) · 99 public theorems · 32 definitions · 1,225 lines

This module formalizes weakly extensional combinatory algebras (`CombinatoryAlgebra.IsWeaklyExtensional`), untyped $\lambda$-terms with constants in de Bruijn representation (`CombinatoryAlgebra.LambdaTerm`), parallel renaming and substitution, one-step $\beta$- and $\beta c$-reduction (`BetaStep`, `BetaCStep`), Takahashi's parallel reduction proof of the Church–Rosser theorem (`isConfluent_betaCStep`, `isChurchRosser_betaCStep`), and the canonical term-model weakly extensional combinatory algebras `LambdaQuot C` (and `LambdaBeta := LambdaQuot PEmpty`) with absorbing constants `c · x = c`.

**Main declarations**

- `CombinatoryAlgebra.IsWeaklyExtensional`, `CombinatoryAlgebra.isWeaklyExtensional_iff`, `CombinatoryAlgebra.IsWeaklyExtensional.ext_abstractLast`, `CombinatoryAlgebra.IsWeaklyExtensional.ext_bracketAbstract_termExpr`, `CombinatoryAlgebra.isWeaklyExtensional_of_subsingleton`, `CombinatoryAlgebra.instIsWeaklyExtensionalPUnit`, `CombinatoryAlgebra.instIsWeaklyExtensionalPi`, `CombinatoryAlgebra.instIsWeaklyExtensionalProd`: weak extensionality axiom for combinatory algebras, multivariable consequences, subsingleton/`PUnit` degeneracy, and product instances.
- `CombinatoryAlgebra.LambdaTerm`, `CombinatoryAlgebra.LambdaTerm.ren`, `CombinatoryAlgebra.LambdaTerm.shift1`, `CombinatoryAlgebra.LambdaTerm.substs`, `CombinatoryAlgebra.LambdaTerm.substZero`, `CombinatoryAlgebra.LambdaTerm.freeVarsBound`: de Bruijn $\lambda$-terms with constants, parallel renaming/substitution, and free-variable bounds.
- `CombinatoryAlgebra.BetaCStep`, `CombinatoryAlgebra.BetaStep`, `CombinatoryAlgebra.betaCStep_iff_betaStep`, `CombinatoryAlgebra.BetaCEqv`: one-step $\beta c$-reduction and pure $\beta$-reduction, coinciding over empty constant types, together with $\beta c$-conversion.
- `CombinatoryAlgebra.ParCStep`, `CombinatoryAlgebra.LambdaTerm.completeDev`, `CombinatoryAlgebra.isConfluent_betaCStep`, `CombinatoryAlgebra.isChurchRosser_betaCStep`, `CombinatoryAlgebra.isConfluent_betaStep`, `CombinatoryAlgebra.isChurchRosser_betaStep`: Takahashi parallel reduction, complete development, Church–Rosser theorem, and normal-form uniqueness.
- `CombinatoryAlgebra.LambdaQuot`, `CombinatoryAlgebra.LambdaBeta`, `CombinatoryAlgebra.LambdaQuot.mk`, `CombinatoryAlgebra.LambdaQuot.lamClass`, `CombinatoryAlgebra.LambdaQuot.constVal`, `CombinatoryAlgebra.LambdaQuot.kStarComb`, `CombinatoryAlgebra.LambdaQuot.instCombinatoryAlgebra`, `CombinatoryAlgebra.instNontrivialLambdaQuot`, `CombinatoryAlgebra.instIsWeaklyExtensionalLambdaQuot`, `CombinatoryAlgebra.LambdaQuot.not_forall_ext`: the $\lambda\beta c$ and $\lambda\beta$ quotient term models as nontrivial weakly extensional combinatory algebras failing full extensionality.

**Sources**: Barendregt 1984, *The Lambda Calculus: Its Syntax and Semantics*; Hindley & Seldin 2008, *Lambda-Calculus and Combinators: An Introduction*; [Takahashi 1995](https://doi.org/10.1006/inco.1995.1057), *Parallel reductions in λ-calculus*


