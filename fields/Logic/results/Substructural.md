# Substructural

Area `PaperLib.Logic.Substructural` of DeepMind's PaperLib: 18 modules, 1,051 public theorems, 278 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BunchedLogic/BIAlgebra` | 63 | BI Algebras, Partial Commutative Monoids, Powerset BI Algebras, and BIS4 Algebras |
| `BunchedLogic/BaseExtension` | 88 | Base-Extension Semantics and Soundness for Bunched Implications |
| `BunchedLogic/Bunch` | 127 | Bunches, Contextual Bunches, Coherent Equivalence, and Bunch Extension |
| `BunchedLogic/BunchQuotient` | 47 | Bunch Decomposition and the Quotient Commutative Monoid of Bunches |
| `BunchedLogic/Completeness` | 26 | Completeness of Base-Extension Semantics for Bunched Implications |
| `BunchedLogic/MooreClosure` | 63 | Moore Collections, Strong Closure Operators, and Lifted BI / BIS4 Algebras |
| `CutElimination/CommutativeFullLambek` | 54 | Commutative Full Lambek Calculi: Cut-Elimination, Decidability, and Completeness |
| `CutElimination/FullLambekTranslation` | 20 | Commutative Full Lambek Calculi: Ordered-to-Commutative Translation and Unified Package |
| `CutElimination/OrderedFullLambek` | 12 | Non-Commutative Full Lambek Calculus: Cut-Elimination and Algebraic Completeness |
| `ExactProgramLogic` | 25 | Exact, Over-Approximating, and Under-Approximating Program Logic Soundness |
| `GirardPhaseQuantale/PhaseSpaceSoundness` | 93 | Commutative Girard Phase Spaces, Phase Quantales, and MELL Soundness–Completeness |
| `PhaseSemantics/LambekPhaseSemantics` | 19 | Associative Lambek Calculus and Girard Exponential Phase Semantics |
| `ResiduatedFrame` | 29 | Residuated Frames, Complex Residuated Boolean Algebras, and Prime Filter Representation |
| `ResiduatedIdeal/Basic` | 153 | Bounded Commutative Residuated Lattices and Residuated Ideals |
| `ResiduatedIdeal/FuzzyIdeal` | 51 | Fuzzy Ideals in Bounded Commutative Residuated Lattices |
| `SeparationAlgebra` | 68 | Partial Commutative Monoids, Tombstone Heaps, and Separation Logic Connectives |
| `SeparationAlgebra/Finmap` | 13 | Cancellative Separation Algebras of Finite Partial Maps |
| `SequentCore/CutEliminationResiduated` | 100 | Commutative Full Lambek Sequent Calculus: Cut Elimination, Decidability, and Semantics |

### BI Algebras, Partial Commutative Monoids, Powerset BI Algebras, and BIS4 Algebras

`PaperLib.Logic.Substructural.BunchedLogic.BIAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/BunchedLogic/BIAlgebra.lean) · 63 public theorems · 10 definitions · 662 lines

This module develops the algebraic and resource-monoid foundations of the Logic of Bunched Implications (`BI`) and its intuitionistic S4 modal extension (`BIS4`) over arbitrary universe-polymorphic carriers:

1. **BI algebras (`BIAlgebra`)**: bounded Heyting algebras equipped with a commutative, associative, monotone separating conjunction `BIAlgebra.sep` with unit `BIAlgebra.emp` and a right-adjoint magic wand `BIAlgebra.wand` satisfying the residuation adjunction `BIAlgebra.sep a b ≤ c ↔ a ≤ BIAlgebra.wand b c`. We also construct the canonical cartesian BI algebra `CartesianBI H` on any `HeytingAlgebra H`.
2. **Partial commutative monoids and powerset BI algebras (`PCM`, `pcmEmp`, `pcmSep`, `pcmWand`)**: partial commutative monoids `(M, unit, mul)` with Kleisli-associative partial multiplication `M → M → Option M` (including the embedding `PCM.ofCommMonoid` of total commutative monoids), the Day-convolution residuated monoidal operations on `Set M` giving `BIAlgebra (Set M)`, and the canonical two-element strictly partial witness `ExclusiveResource`.
3. **BIS4 algebras (`BIS4Algebra`)**: BI algebras equipped with a monotone intuitionistic S4 interior modality `BIS4Algebra.box` satisfying reflexivity (`box p ≤ p`), idempotence (`box p ≤ box (box p)`), preservation of `⊤` and `emp`, meet preservation, and lax monoidal compatibility `sep (box p) (box q) ≤ box (sep p q)`.

**Main declarations**

- `PaperLib.BunchedLogic.BIAlgebra`: algebraic semantics of the Logic of Bunched Implications.
- `PaperLib.BunchedLogic.CartesianBI`: wrapper endowing any `HeytingAlgebra` with a cartesian `BIAlgebra` structure (`emp = ⊤`, `sep = (· ⊓ ·)`, `wand = (· ⇨ ·)`).
- `PaperLib.BunchedLogic.PCM`: partial commutative monoid, with embedding `PCM.ofCommMonoid`.
- `PaperLib.BunchedLogic.pcmEmp`, `PaperLib.BunchedLogic.pcmSep`, `PaperLib.BunchedLogic.pcmWand`, `PaperLib.BunchedLogic.instBIAlgebraSet`: powerset BI algebra on `Set M` for `[PCM M]`.
- `PaperLib.BunchedLogic.ExclusiveResource`, `PaperLib.BunchedLogic.instPCMExclusiveResource`: strictly partial two-element exclusive-ownership PCM.
- `PaperLib.BunchedLogic.BIS4Algebra`: BI algebra with an intuitionistic S4 necessity modality.

**Sources**: [O'Hearn & Pym 1999](https://doi.org/10.2307/421090), *The Logic of Bunched Implications*; [Galatos & Jipsen 2021](https://doi.org/10.1007/978-3-030-76920-8_5), *An Algebraic Glimpse at Bunched Implications and Separation Logic*; [Ono 1977](https://doi.org/10.2977/prims/1195189604), *On Some Intuitionistic Modal Logics*; Pym 2002, *The Semantics and Proof Theory of the Logic of Bunched Implications*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Base-Extension Semantics and Soundness for Bunched Implications

`PaperLib.Logic.Substructural.BunchedLogic.BaseExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/BunchedLogic/BaseExtension.lean) · 88 public theorems · 19 definitions · 1,455 lines

This module develops the syntax (`BIFormula`), sequent calculus (`BIDeriv`), atomic base derivability (`BunchBaseDerives`), Base-extension Semantics (`BIFormula.BaseSupports`, `Bunch.BaseSupports`, `Bunch.BaseEntailsIn`, `Bunch.BaseEntails`), refinement preservation, and Soundness for the Logic of Bunched Implications (`BI`) over `α : Type u`, under standard Lean axioms.

**Main declarations**

- `PaperLib.BunchedLogic.BIFormula`, `PaperLib.BunchedLogic.BIFormula.neg`, `PaperLib.BunchedLogic.BIFormula.biimp`, `PaperLib.BunchedLogic.BIFormula.map`, `PaperLib.BunchedLogic.BIFormula.varFinset`, `PaperLib.BunchedLogic.BIFormula.subformulas`: BI formulas over `α : Type u` with `@[simp, grind =]` equations.
- `PaperLib.BunchedLogic.BIDeriv`, `PaperLib.BunchedLogic.BIDeriv.of_equiv`, `PaperLib.BunchedLogic.BIDeriv.of_bunchExt`, `PaperLib.BunchedLogic.BIDeriv.map`: the `LBI` sequent calculus.
- `PaperLib.BunchedLogic.BunchAtomicRule`, `PaperLib.BunchedLogic.BunchAtomicRule.axiomRule`, `PaperLib.BunchedLogic.BunchAtomicRule.rule`, `PaperLib.BunchedLogic.BunchAtomicBase`, `PaperLib.BunchedLogic.BunchBaseDerives`, `PaperLib.BunchedLogic.BunchBaseDerives.mono_base`, `PaperLib.BunchedLogic.BunchBaseDerives.of_equiv`, `PaperLib.BunchedLogic.BunchBaseDerives.of_bunchExt`: sequent-style atomic rules, bases, and base derivability.
- `PaperLib.BunchedLogic.BIFormula.BaseSupports`, `PaperLib.BunchedLogic.Bunch.BaseSupports`, `PaperLib.BunchedLogic.Bunch.BaseEntailsIn`, `PaperLib.BunchedLogic.Bunch.BaseEntails`: Base-extension Semantics (`B-eS`) support and entailment judgments.
- `PaperLib.BunchedLogic.BIFormula.BaseSupports.mono_base`, `PaperLib.BunchedLogic.Bunch.BaseSupports.mono_base`, `PaperLib.BunchedLogic.BIFormula.BaseSupports.of_bunchExt`, `PaperLib.BunchedLogic.Bunch.BaseSupports.of_bunchExt`, `PaperLib.BunchedLogic.BIFormula.BaseSupports.of_equiv`, `PaperLib.BunchedLogic.Bunch.BaseSupports.of_equiv`: monotonicity under base inclusion, bunch extension, and coherent equivalence.
- `PaperLib.BunchedLogic.BIFormula.BaseSupports.of_derives_le`, `PaperLib.BunchedLogic.Bunch.BaseSupports.of_derives_le`, `PaperLib.BunchedLogic.BIFormula.BaseSupports.of_axiom_derives_le`, `PaperLib.BunchedLogic.BIFormula.not_baseSupports_of_pointwise_derives_le`: derivability-order refinement preservation under base extensions, axiom-only specialization, and sharpness counterexample.
- `PaperLib.BunchedLogic.Bunch.BaseSupports.replace_context`, `PaperLib.BunchedLogic.Bunch.BaseSupports.of_formula_equiv`, `PaperLib.BunchedLogic.BIFormula.BaseSupports.cont`, `PaperLib.BunchedLogic.BIFormula.BaseSupports.elim_context`: context replacement, contraction, and elimination lemmas.
- `PaperLib.BunchedLogic.BIDeriv.baseEntails`, `PaperLib.BunchedLogic.not_biDeriv_addUnit_bot`, `PaperLib.BunchedLogic.not_biDeriv_mulUnit_bot`, `PaperLib.BunchedLogic.not_biDeriv_var_of_ne`: Soundness of `LBI` and consistency witnesses.

**Literature-linked results**

- *theorem, exact match* — Gu–Gheorghiu–Pym base-extension semantics for the Logic of Bunched Implications: atomic bunched bases, support judgments, refinement preservation, and soundness of LBI. (11 declarations; Gu, Gheorghiu & Pym 2025)

**Sources**: [O'Hearn & Pym 1999](https://doi.org/10.2307/421090), *The Logic of Bunched Implications*; [Gu, Gheorghiu & Pym 2025](https://doi.org/10.1007/s11225-025-10202-z), *Proof-theoretic Semantics for the Logic of Bunched Implications*; Pym 2002, *The Semantics and Proof Theory of the Logic of Bunched Implications*


### Bunches, Contextual Bunches, Coherent Equivalence, and Bunch Extension

`PaperLib.Logic.Substructural.BunchedLogic.Bunch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/BunchedLogic/Bunch.lean) · 127 public theorems · 18 definitions · 1,052 lines

This module develops the syntactic and algebraic foundations of bunches for the Logic of Bunched Implications (`BI`) over an arbitrary universe-polymorphic carrier `α : Type u`:

1. **Bunches (`Bunch`)**: tree-structured contexts generated from atomic leaves (`Bunch.leaf`), additive and multiplicative units (`Bunch.addUnit`, `Bunch.mulUnit`), and additive and multiplicative binary combinations (`Bunch.add`, `Bunch.mul`), together with functorial mapping (`Bunch.map`), monadic leaf substitution (`Bunch.bind`), finite leaf support (`Bunch.leafFinset`), hole counting (`Bunch.holeCount`), single-hole substitution (`Bunch.substHole`), and the multiplicative-unit disposability predicate (`Bunch.hasMulUnit`).
2. **Contextual bunches (`BunchContext`)**: one-hole contexts `C(·)` with hole-filling (`BunchContext.fill`), context composition (`BunchContext.comp`), functorial mapping (`BunchContext.map`), and an explicit equivalence `bunchContextEquivSingleHole` identifying `BunchContext α` with single-hole bunches `{ b : Bunch (Option α) // b.holeCount = 1 }`.
3. **Coherent equivalence (`BunchEquiv`, `Γ ≡ Γ'`)**: the least congruence relation on `Bunch α` making `(Bunch.add, Bunch.addUnit)` and `(Bunch.mul, Bunch.mulUnit)` commutative monoids, bundled as `Setoid (Bunch α)` and shown to preserve `BunchContext.fill`, `Bunch.map`, `Bunch.leafFinset`, and `Bunch.hasMulUnit`.
4. **Bunch extension (`BunchExt`, `Γ ⪰ Γ'`)**: the least transitive relation closed under context-respecting additive weakening (`BunchExt.weakening`), proving reflexivity, inclusion of `BunchEquiv`, left/right equivalence congruence, context/operator monotonicity, functorial mapping, and the characterization `Bunch.bunchExt_mulUnit_iff : (Γ ⪰ .mulUnit) ↔ Γ.hasMulUnit`.

**Main declarations**

- `PaperLib.BunchedLogic.Bunch`, `PaperLib.BunchedLogic.Bunch.map`, `PaperLib.BunchedLogic.Bunch.bind`, `PaperLib.BunchedLogic.Bunch.leafFinset`, `PaperLib.BunchedLogic.Bunch.hasMulUnit`, `PaperLib.BunchedLogic.Bunch.holeCount`, `PaperLib.BunchedLogic.Bunch.substHole`, `PaperLib.BunchedLogic.Bunch.eraseHole`, `PaperLib.BunchedLogic.Bunch.bunchExt_mulUnit_iff`.
- `PaperLib.BunchedLogic.BunchContext`, `PaperLib.BunchedLogic.BunchContext.fill`, `PaperLib.BunchedLogic.BunchContext.comp`, `PaperLib.BunchedLogic.BunchContext.map`, `PaperLib.BunchedLogic.BunchContext.ofSingleHole`, `PaperLib.BunchedLogic.bunchContextEquivSingleHole`.
- `PaperLib.BunchedLogic.BunchEquiv`, `PaperLib.BunchedLogic.BunchEquiv.instSetoid`, `PaperLib.BunchedLogic.BunchEquiv.add_unit_right`, `PaperLib.BunchedLogic.BunchEquiv.mul_unit_right`, `PaperLib.BunchedLogic.BunchEquiv.fill_congr`, `PaperLib.BunchedLogic.BunchEquiv.map`, `PaperLib.BunchedLogic.BunchEquiv.hasMulUnit_iff`.
- `PaperLib.BunchedLogic.BunchExt`, `PaperLib.BunchedLogic.BunchExt.refl`, `PaperLib.BunchedLogic.BunchExt.of_equiv`, `PaperLib.BunchedLogic.BunchExt.congr_left`, `PaperLib.BunchedLogic.BunchExt.congr_right`, `PaperLib.BunchedLogic.BunchExt.context_mono`, `PaperLib.BunchedLogic.BunchExt.add_left`, `PaperLib.BunchedLogic.BunchExt.add_right`, `PaperLib.BunchedLogic.BunchExt.add_mono`, `PaperLib.BunchedLogic.BunchExt.mul_mono`, `PaperLib.BunchedLogic.BunchExt.map`.

**Sources**: [O'Hearn & Pym 1999](https://doi.org/10.2307/421090), *The Logic of Bunched Implications*; Pym 2002, *The Semantics and Proof Theory of the Logic of Bunched Implications*


### Bunch Decomposition and the Quotient Commutative Monoid of Bunches

`PaperLib.Logic.Substructural.BunchedLogic.BunchQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/BunchedLogic/BunchQuotient.lean) · 47 public theorems · 6 definitions · 788 lines

This module extends `PaperLib.Logic.Substructural.BunchedLogic.Bunch` with inductive context decomposition, two-hole context comparison, injective leaf-map decomposition, leaf decomposition across coherent equivalence, and the quotient commutative monoid of bunches modulo coherent equivalence, all over universe-polymorphic carriers `α : Type u`, `β : Type v`, `γ : Type w` under standard Lean axioms:

1. **Inductive bunch decomposition (`BunchDecomp`)**: the inductive relation `BunchDecomp Δ C Θ` witnessing `C.fill Θ = Δ`, its equivalence with `BunchContext.fill`, and atomic/unit decomposition characterizations for `Bunch.leaf`, `Bunch.mulUnit`, and `Bunch.addUnit`.
2. **Two-hole context comparison (`bunchDecomp_ctx`, `bunchDecomp_ctx_fill`)**: given an overlap `C'.fill (.leaf a) = C.fill Δ`, either `leaf a` occurs inside `Δ` (so `C' = C.comp C₀`), or `leaf a` and `Δ` occupy disjoint positions witnessed by parameterized two-hole contexts `C₀, C₁`.
3. **Injective leaf-map decomposition**: injectivity of `BunchContext.map`, leaf-image extraction `exists_image_of_fill_map`, and structural context lifting `bunch_decomp_map_injective` for `Δ.map f = C.fill (.leaf (f a))` along an injective map `f : α → β`.
4. **Leaf decomposition across coherent equivalence (`BunchEquiv.decomp_leaf`)**: transporting a leaf decomposition `C₁.fill (.leaf a) = Δ₁` across `BunchEquiv Δ₁ Δ₂` to a context `C₂` with `C₂.fill (.leaf a) = Δ₂` and `∀ Γ, BunchEquiv (C₁.fill Γ) (C₂.fill Γ)`.
5. **Quotient commutative monoid (`BunchQuot`)**: the quotient `Quotient (BunchEquiv.instSetoid α)` equipped with its multiplicative `CommMonoid` structure (`1 = mk .mulUnit`, `mul` from `Bunch.mul`), its commutative-monoid additive operations (`BunchQuot.addUnit`, `BunchQuot.add`), non-triviality (`addUnit_ne_one`), and functorial relabelling `BunchQuot.map`.

**Main declarations**

- `PaperLib.BunchedLogic.BunchDecomp`, `PaperLib.BunchedLogic.BunchDecomp.fill_eq`, `PaperLib.BunchedLogic.BunchDecomp.of_fill`, `PaperLib.BunchedLogic.BunchDecomp.of_fill_eq`, `PaperLib.BunchedLogic.bunchDecomp_iff`, `PaperLib.BunchedLogic.fill_eq_iff_bunchDecomp`.
- `PaperLib.BunchedLogic.fill_is_leaf`, `PaperLib.BunchedLogic.fill_eq_leaf_iff`, `PaperLib.BunchedLogic.bunchDecomp_leaf_iff`, `PaperLib.BunchedLogic.fill_is_mulUnit`, `PaperLib.BunchedLogic.fill_eq_mulUnit_iff`, `PaperLib.BunchedLogic.bunchDecomp_mulUnit_iff`, `PaperLib.BunchedLogic.fill_is_addUnit`, `PaperLib.BunchedLogic.fill_eq_addUnit_iff`, `PaperLib.BunchedLogic.bunchDecomp_addUnit_iff`.
- `PaperLib.BunchedLogic.bunchDecomp_ctx`, `PaperLib.BunchedLogic.bunchDecomp_ctx_fill`.
- `PaperLib.BunchedLogic.BunchContext.map_injective`, `PaperLib.BunchedLogic.exists_image_of_fill_map`, `PaperLib.BunchedLogic.bunch_decomp_map_injective`.
- `PaperLib.BunchedLogic.BunchEquiv.decomp_leaf`.
- `PaperLib.BunchedLogic.BunchQuot`, `PaperLib.BunchedLogic.BunchQuot.mk`, `PaperLib.BunchedLogic.BunchQuot.mk_eq_mk_iff`, `PaperLib.BunchedLogic.BunchQuot.ind`, `PaperLib.BunchedLogic.BunchQuot.ind₂`, `PaperLib.BunchedLogic.BunchQuot.ind₃`, `PaperLib.BunchedLogic.BunchQuot.exists_rep`, `PaperLib.BunchedLogic.instCommMonoidBunchQuot`, `PaperLib.BunchedLogic.BunchQuot.mk_mulUnit`, `PaperLib.BunchedLogic.BunchQuot.mk_mul`, `PaperLib.BunchedLogic.BunchQuot.addUnit`, `PaperLib.BunchedLogic.BunchQuot.add`, `PaperLib.BunchedLogic.BunchQuot.add_comm`, `PaperLib.BunchedLogic.BunchQuot.add_assoc`, `PaperLib.BunchedLogic.BunchQuot.addUnit_add`, `PaperLib.BunchedLogic.BunchQuot.add_addUnit`, `PaperLib.BunchedLogic.BunchQuot.addUnit_ne_one`, `PaperLib.BunchedLogic.BunchQuot.map`.

**Literature-linked results**

- *theorem, close match* — Context decomposition, two-hole overlap comparison, transport of leaf occurrences across coherent equivalence, and the commutative monoid of bunches modulo coherent equivalence. (7 declarations; O'Hearn & Pym 1999)

**Sources**: [O'Hearn & Pym 1999](https://doi.org/10.2307/421090), *The Logic of Bunched Implications*; Pym 2002, *The Semantics and Proof Theory of the Logic of Bunched Implications*


### Completeness of Base-Extension Semantics for Bunched Implications

`PaperLib.Logic.Substructural.BunchedLogic.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/BunchedLogic/Completeness.lean) · 26 public theorems · 8 definitions · 1,017 lines

This module proves the completeness (and full soundness-completeness equivalence) of the `LBI` sequent calculus (`PaperLib.BunchedLogic.BIDeriv`) with respect to Base-extension Semantics (`PaperLib.BunchedLogic.Bunch.BaseEntails`) for the Logic of Bunched Implications (`BI`) over any infinite atomic proposition carrier `α : Type u`, under standard Lean axioms. It also develops collapsed Heyting-algebra valuations for `BI` to establish unconditional syntactic consistency over arbitrary carriers, sharpness of the cardinality hypothesis when the atom type is empty (`Fin 0`), and non-derivability of Jankov's weak excluded middle over arbitrary atom carriers (and in Base-extension Semantics over any `[Infinite α]`).

**Main declarations**

- `PaperLib.BunchedLogic.Bunch.BaseEntails.biDeriv`: completeness of `LBI` with respect to Base-extension Semantics over any `[Infinite α]`.
- `PaperLib.BunchedLogic.biDeriv_iff_baseEntails`: soundness and completeness equivalence `BIDeriv Γ φ ↔ Γ.BaseEntails φ` over any `[Infinite α]`.
- `PaperLib.BunchedLogic.BIFormula.evalHeyting`, `PaperLib.BunchedLogic.Bunch.evalHeyting`, `PaperLib.BunchedLogic.BIDeriv.evalHeyting_le`: collapsed Heyting-algebra evaluation of formulas and bunches, and soundness of `BIDeriv` in arbitrary Heyting algebras.
- `PaperLib.BunchedLogic.not_biDeriv_addUnit_bot_univ`: unconditional syntactic consistency `¬ BIDeriv .addUnit .bot` over arbitrary (possibly empty) atom types `α : Type u`.
- `PaperLib.BunchedLogic.baseEntails_addUnit_bot_of_isEmpty`, `PaperLib.BunchedLogic.baseEntails_addUnit_bot_fin0`, `PaperLib.BunchedLogic.not_biDeriv_addUnit_bot_fin0`: vacuous semantic validity of `.bot` on empty atom carriers versus syntactic unprovability, showing completeness fails without `[Infinite α]`.
- `PaperLib.BunchedLogic.not_biDeriv_addUnit_jankov`, `PaperLib.BunchedLogic.not_baseEntails_addUnit_jankov`, `PaperLib.BunchedLogic.not_biDeriv_addUnit_jankov_fin1`, `PaperLib.BunchedLogic.not_baseEntails_addUnit_jankov_nat`: refutation of Jankov's weak excluded middle `¬ p ∨ ¬¬ p` in the five-element Heyting algebra (for any `p : α`) and in Base-extension Semantics (for any `[Infinite α]` and `p : α`), together with specializations to `Fin 1` and `ℕ`.

**Literature-linked results**

- *theorem, exact match* — Completeness (and soundness-completeness equivalence) of the LBI sequent calculus with respect to Base-extension Semantics over infinite atomic carriers, with empty-carrier sharpness and Jankov refutation. (4 declarations; Gu, Gheorghiu & Pym 2025)
- *theorem, close match* — Collapsed Heyting-algebra soundness for LBI yielding unconditional consistency and non-derivability of Jankov's weak excluded middle. (5 declarations; O'Hearn & Pym 1999)

**Sources**: [Gu, Gheorghiu & Pym 2025](https://doi.org/10.1007/s11225-025-10202-z), *Proof-theoretic Semantics for the Logic of Bunched Implications*; [O'Hearn & Pym 1999](https://doi.org/10.2307/421090), *The Logic of Bunched Implications*; Pym 2002, *The Semantics and Proof Theory of the Logic of Bunched Implications*


### Moore Collections, Strong Closure Operators, and Lifted BI / BIS4 Algebras

`PaperLib.Logic.Substructural.BunchedLogic.MooreClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/BunchedLogic/MooreClosure.lean) · 63 public theorems · 18 definitions · 777 lines

This module develops the order-theoretic and algebraic lifting theory for Moore collections and closure operators on powersets `Set M`, yielding BI algebras and BIS4 algebras on the complete lattice `c.Closeds` of closed subsets:

1. **Moore collections and closure operators (`MooreCollection`)**: families of subsets closed under arbitrary intersections, together with the canonical equivalence `mooreCollectionEquivClosureOperator` between `MooreCollection M` and `ClosureOperator (Set M)`, as well as predicative basis-generated closure operators `closureOfBasis` and `closureOfIndexedBasis`.
2. **Complete lattice of closed sets and Heyting implication**: the adjunction rule `cl_adj`, the scoped complete lattice `instCompleteLatticeCloseds` on `c.Closeds` with underlying-set simp API, the closed-subset supremum `mooreInt`, the characterization `impl_from_int` of Heyting implication on `c.Closeds`, and the constructors `closedsHeytingAlgebra` and `closedsHeytingAlgebraOfHImpClosed`.
3. **Strong closure operators and lifted BI algebras (`IsStrongClosure`)**: closure operators satisfying `pcmSep (c X) Y ⊆ c (pcmSep X Y)` on a partial commutative monoid `M`, the lifted operations `closedEmp`, `closedSep`, `closedWand`, the residuation adjunction `wand_adjunction`, the commutative monoid `closedsSepCommMonoid`, the lifted BI algebra constructors `liftMooreBIAlgebra` and `closedsBIAlgebra`, and the exponential-ideal characterization `isStrongClosure_iff_wand_closed`.
4. **Lifted S4 interior modality (`closedBox`, `closedsBIS4Algebra`)**: lifting an operation `boxOp : M → M` on the underlying PCM to an intuitionistic S4 necessity modality `closedBox c boxOp X = c (boxOp '' X.1)` on `c.Closeds`.

**Main declarations**

- `PaperLib.BunchedLogic.MooreCollection`, `PaperLib.BunchedLogic.MooreCollection.toClosureOperator`, `PaperLib.BunchedLogic.MooreCollection.ofClosureOperator`, `PaperLib.BunchedLogic.mooreCollectionEquivClosureOperator`.
- `PaperLib.BunchedLogic.closureOfBasis`, `PaperLib.BunchedLogic.closureOfIndexedBasis`.
- `PaperLib.BunchedLogic.cl_adj`, `PaperLib.BunchedLogic.instCompleteLatticeCloseds`, `PaperLib.BunchedLogic.mooreInt`, `PaperLib.BunchedLogic.impl_from_int`, `PaperLib.BunchedLogic.closedsHeytingAlgebra`, `PaperLib.BunchedLogic.closedsHeytingAlgebraOfHImpClosed`.
- `PaperLib.BunchedLogic.IsStrongClosure`, `PaperLib.BunchedLogic.closedEmp`, `PaperLib.BunchedLogic.closedSep`, `PaperLib.BunchedLogic.closedWand`, `PaperLib.BunchedLogic.wand_adjunction`, `PaperLib.BunchedLogic.closedsSepCommMonoid`, `PaperLib.BunchedLogic.liftMooreBIAlgebra`, `PaperLib.BunchedLogic.closedsBIAlgebra`, `PaperLib.BunchedLogic.isStrongClosure_iff_wand_closed`.
- `PaperLib.BunchedLogic.closedBox`, `PaperLib.BunchedLogic.closedsBIS4Algebra`.

**Literature-linked results**

- *theorem, exact match* — Moore collections (topped intersection structures), bijective correspondence with closure operators, and the complete lattice of closed subsets. (4 declarations; Davey & Priestley 2002)
- *theorem, exact match* — Strong closure operators (nuclei) on powersets of partial commutative monoids, exponential-ideal characterization, and lifting of BI and BIS4 algebras onto complete lattices of closed sets. (13 declarations; Galatos & Jipsen 2021)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Galatos & Jipsen 2021](https://doi.org/10.1007/978-3-030-76920-8_5), *An Algebraic Glimpse at Bunched Implications and Separation Logic*; Pym 2002, *The Semantics and Proof Theory of the Logic of Bunched Implications*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*


### Commutative Full Lambek Calculi: Cut-Elimination, Decidability, and Completeness

`PaperLib.Logic.Substructural.CutElimination.CommutativeFullLambek` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/CutElimination/CommutativeFullLambek.lean) · 54 public theorems · 25 definitions · 1,456 lines

This module develops the syntactic and algebraic metatheory of the contraction-free commutative Full Lambek calculus $\mathrm{FL}_e$ and its left-weakened (integral) extension $\mathrm{FL}_{ei}$ (exported under the `FLew*` names) over `CommResiduatedLattice` and `ResiduatedLattice.IsIntegral` under standard Lean axioms. Here `CommFLFormula.zero` is an unconstrained pointed constant without a right-weakening (`zeroL`) rule, matching integral pointed commutative residuated lattices rather than bounded $\mathrm{FL}_{ew}$ with $0 = \bot$.

**Main definitions**

- `PaperLib.Logic.Substructural.CommFLFormula`, `PaperLib.Logic.Substructural.CommFLDeriv`, `PaperLib.Logic.Substructural.CommFLDerivable`, `PaperLib.Logic.Substructural.FLeDerivable`, `PaperLib.Logic.Substructural.FLewDerivable`: multiset-context single-succedent Gentzen sequent derivations parameterized by left weakening (`bW : Bool`) and cut availability (`bCut : Bool`).
- `PaperLib.Logic.Substructural.decideCommFL`: computable bounded proof-search decision procedure.
- `PaperLib.Logic.Substructural.CommFLValuation`, `PaperLib.Logic.Substructural.CommThreePointNonIntegral`: algebraic valuations in bounded commutative residuated lattices and the three-element non-integral residuated chain.

**Main results**

- `PaperLib.Logic.Substructural.commFL_subformulaProperty`: cut-free subformula property for $\mathrm{FL}_e$ and left-weakened $\mathrm{FL}_{ei}$.
- `PaperLib.Logic.Substructural.commFL_cutElimination`: constructive Gentzen cut-elimination via double induction on cut-formula weight and derivation height.
- `PaperLib.Logic.Substructural.decideCommFL_iff`, `PaperLib.Logic.Substructural.decideCommFL_iff_derivable`, `PaperLib.Logic.Substructural.instDecidableCommFLCutFree`, `PaperLib.Logic.Substructural.instDecidableCommFLDerivable`: soundness, completeness, and decidability of bounded proof search.
- `PaperLib.Logic.Substructural.commFL_sound`, `PaperLib.Logic.Substructural.fle_sound_and_complete_commResiduatedLattice`, `PaperLib.Logic.Substructural.flew_sound_and_complete_residuatedIsIntegral`: algebraic soundness and Lindenbaum–Tarski completeness for $\mathrm{FL}_e$ and left-weakened $\mathrm{FL}_{ei}$.
- `PaperLib.Logic.Substructural.commThreePointNonIntegral_not_isIntegral`, `PaperLib.Logic.Substructural.tensor_comm_derivable`, `PaperLib.Logic.Substructural.fle_strictly_weaker_than_flew`: non-integrality, tensor commutativity, and strict separation $\mathrm{FL}_e \subsetneq \mathrm{FL}_{ei}$.

**Sources**: [Ono & Komori 1985](https://doi.org/10.2307/2273798), *Logics without the contraction rule*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Gentzen 1935](https://doi.org/10.1007/bf01201353), *Untersuchungen über das logische Schließen. I*


### Commutative Full Lambek Calculi: Ordered-to-Commutative Translation and Unified Package

`PaperLib.Logic.Substructural.CutElimination.FullLambekTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/CutElimination/FullLambekTranslation.lean) · 20 public theorems · 4 definitions · 470 lines

This module bridges non-commutative Full Lambek calculus $\mathrm{FL}$ (`OrderedFullLambek`) with the commutative Full Lambek calculi $\mathrm{FL}_e$ and $\mathrm{FL}_{ew}$ (`CommutativeFullLambek`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.Substructural.orderedToCommFL`: forgetful translation mapping ordered $\mathrm{FL}$ formulas into commutative `CommFLFormula`, collapsing both residuals `A \ B` and `B / A` into `A ⊸ B`.
- `PaperLib.Logic.Substructural.orderedFLDerivToCommFLDeriv`: structural translation of ordered $\mathrm{FL}$ derivations into multiset `CommFLDeriv` derivations, preserving cut-freeness.
- `PaperLib.Logic.Substructural.pointedOfComm`: pointed residuated lattice structure on a commutative residuated lattice equipped with a distinguished element `z`.

**Main results**

- `PaperLib.Logic.Substructural.orderedToCommFL_weight`, `PaperLib.Logic.Substructural.orderedToCommFL_seqWeight`: preservation of formula and sequent weights along `orderedToCommFL`.
- `PaperLib.Logic.Substructural.orderedToCommFL_subformulas`, `PaperLib.Logic.Substructural.orderedToCommFL_seqSubformulas`: commutation of `orderedToCommFL` with finite formula and sequent subformula sets.
- `PaperLib.Logic.Substructural.orderedFL_to_commFLDerivable`: embedding of ordered $\mathrm{FL}$ derivability into $\mathrm{FL}_e$ and $\mathrm{FL}_{ew}$.
- `PaperLib.Logic.Substructural.orderedFLEval_eq_commEval`, `PaperLib.Logic.Substructural.orderedFLCtxEval_eq_commCtxEval`: algebraic valuation compatibility in bounded commutative residuated lattices.
- `PaperLib.Logic.Substructural.decideOrderedFL_iff_derivable`: explicit Boolean proof-search decidability for cut-enabled non-commutative $\mathrm{FL}$.
- `PaperLib.Logic.Substructural.orderedFL_strictly_weaker_than_fle`: strict separation $\mathrm{FL} \subsetneq \mathrm{FL}_e$.
- `PaperLib.Logic.Substructural.flEwSequent_cutElimination_subformula`: unified package combining cut-elimination, subformula closure, Boolean decidability, algebraic soundness and completeness, forgetful translation, and strict separation for $\mathrm{FL}$, $\mathrm{FL}_e$, and $\mathrm{FL}_{ew}$.

**Sources**: [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Non-Commutative Full Lambek Calculus: Cut-Elimination and Algebraic Completeness

`PaperLib.Logic.Substructural.CutElimination.OrderedFullLambek` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/CutElimination/OrderedFullLambek.lean) · 12 public theorems · 19 definitions · 1,434 lines

This module develops the syntactic proof theory and algebraic semantics of the contraction-free non-commutative Full Lambek calculus ($\mathrm{FL}$) under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.Substructural.OrderedFLFormula`, `PaperLib.Logic.Substructural.OrderedFLDeriv`, `PaperLib.Logic.Substructural.OrderedFLDerivable`: formulas, syntactic weights, finite subformula sets, and ordered list-context single-succedent sequent derivations.
- `PaperLib.Logic.Substructural.decideOrderedFL`: computable bounded backward proof-search decision procedure for cut-free $\mathrm{FL}$.
- `PaperLib.Logic.Substructural.orderedFLEval`, `PaperLib.Logic.Substructural.orderedFLCtxEval`, `PaperLib.Logic.Substructural.PointedPowerMonoid`: algebraic interpretation in bounded pointed residuated lattices and the pointed power-monoid construction.

**Main results**

- `PaperLib.Logic.Substructural.orderedFL_subformulaProperty`: subformula property for cut-free derivations in non-commutative $\mathrm{FL}$.
- `PaperLib.Logic.Substructural.orderedFL_cutElimination`: constructive Gentzen cut-elimination via double induction on cut-formula weight and derivation height.
- `PaperLib.Logic.Substructural.decideOrderedFL_iff`, `PaperLib.Logic.Substructural.instDecidableOrderedFLCutFree`, `PaperLib.Logic.Substructural.instDecidableOrderedFLDerivable`: soundness, completeness, and decidability of $\mathrm{FL}$.
- `PaperLib.Logic.Substructural.orderedFL_sound`, `PaperLib.Logic.Substructural.orderedFL_sound_and_complete_pointedResiduatedLattice`: soundness and Lindenbaum–Tarski completeness over bounded `PointedResiduatedLattice`.
- `PaperLib.Logic.Substructural.orderedFL_not_comm`, `PaperLib.Logic.Substructural.PointedPowerMonoid.not_isComm_end_int`: failure of exchange in $\mathrm{FL}$ and non-commutativity of the pointed power-monoid over `Function.End ℤ`.

**Sources**: [Ono & Komori 1985](https://doi.org/10.2307/2273798), *Logics without the contraction rule*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Abrusci 1991](https://doi.org/10.2307/2275485), *Phase semantics and sequent calculus for pure noncommutative classical linear propositional logic*


### Exact, Over-Approximating, and Under-Approximating Program Logic Soundness

`PaperLib.Logic.Substructural.ExactProgramLogic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/ExactProgramLogic.lean) · 25 public theorems · 5 definitions · 582 lines

This module defines execution outcomes (`PaperLib.SeparationLogic.ExecOutcome`) and the semantic validity predicates for over-approximating (`OXValid`), under-approximating (`UXValid`), and **exact** (`EXValid := OXValid ∧ UXValid`) separation logic specifications over an arbitrary store carrier `σ` and partial commutative monoid heap carrier `μ`.

**Main definitions**

- `PaperLib.SeparationLogic.ExecOutcome`: abstract big-step execution outcome (`ok`, `err`, `miss`).
- `PaperLib.SeparationLogic.postByOutcome`: outcome-indexed postcondition selector.
- `PaperLib.SeparationLogic.OXValid`, `PaperLib.SeparationLogic.UXValid`, `PaperLib.SeparationLogic.EXValid`: semantic validity predicates for over-approximating, under-approximating, and exact quadruples.

**Main results**

- `PaperLib.SeparationLogic.postByOutcome_ok`, `PaperLib.SeparationLogic.postByOutcome_err`, `PaperLib.SeparationLogic.postByOutcome_miss`, `PaperLib.SeparationLogic.oxValid_def`, `PaperLib.SeparationLogic.uxValid_def`, `PaperLib.SeparationLogic.exValid_def`, `PaperLib.SeparationLogic.exValid_iff`: unfolding equations for outcomes and validity predicates.
- `PaperLib.SeparationLogic.oxValid_equiv`, `PaperLib.SeparationLogic.uxValid_equiv`, `PaperLib.SeparationLogic.exValid_equiv`, `PaperLib.SeparationLogic.oxValid_consequence`, `PaperLib.SeparationLogic.uxValid_consequence`: equivalence and consequence rules.
- `PaperLib.SeparationLogic.exValid_disj`, `PaperLib.SeparationLogic.exValid_exists`: disjunction and existential quantification rules for exact validity.
- `PaperLib.SeparationLogic.oxValid_frame_of_storeInvariance`, `PaperLib.SeparationLogic.uxValid_frame_of_storeInvariance`, `PaperLib.SeparationLogic.exValid_frame_of_storeInvariance`: frame rules under forward and backward store invariance.
- `PaperLib.SeparationLogic.oxValid_seq_of_seqRule`, `PaperLib.SeparationLogic.uxValid_seq_of_seqRule`, `PaperLib.SeparationLogic.exValid_seq_of_seqRule`: sequential composition rules with short-circuiting errors.
- `PaperLib.SeparationLogic.uxValid_false_post`, `PaperLib.SeparationLogic.oxValid_false_post_iff`, `PaperLib.SeparationLogic.exValid_false_post_iff`: characterization of non-terminating specifications.
- `PaperLib.SeparationLogic.not_exValid_post_weaken_counterexample`, `PaperLib.SeparationLogic.not_exValid_conj_rule_counterexample`: counterexamples separating `EX` from `OX` via postcondition weakening and the conjunction rule.

**Sources**: [Zilberstein, Saliling & Silva 2024](https://doi.org/10.1145/3649821), *Outcome Separation Logic: Local Reasoning for Correctness and Incorrectness with Computational Effects*; [Zilberstein, Dreyer & Silva 2023](https://doi.org/10.1145/3586045), *Outcome Logic: A Unifying Foundation for Correctness and Incorrectness Reasoning*; [O'Hearn & Pym 1999](https://doi.org/10.2307/421090), *The Logic of Bunched Implications*


### Commutative Girard Phase Spaces, Phase Quantales, and MELL Soundness–Completeness

`PaperLib.Logic.Substructural.GirardPhaseQuantale.PhaseSpaceSoundness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/GirardPhaseQuantale/PhaseSpaceSoundness.lean) · 93 public theorems · 35 definitions · 1,341 lines

This module develops Girard's commutative phase semantics for Classical Multiplicative--Additive-- Exponential Linear Logic ($\mathrm{MELL}$): `GirardPhaseSpace`, biorthogonal closure `perpPerp`, `PhaseFact` with linear connectives, De Morgan laws, commutative `Quantale`, `BoundedInvolutionLattice`, and complete ortholattice structure (`ComplementedLattice` under `IsOrthocomplemented`), `PhaseExpSubmonoid` with the Seely isomorphism `seely_iso`, one-sided $\mathrm{MELL}$ sequent calculus `SeqProves` with embedding from `LinearLogic.MALLDeriv`, phase soundness (`girardPhase_sound`) and completeness (`girardPhase_sequent_soundComplete`, `girardPhase_cmill_sequent_soundComplete`), and explicit non-vacuity, sharpness, and consistency witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`GirardPhaseSpace`, `perp`, `perp_def`, `mem_perp_iff`, `perpPerp`, `perpPerp_def`, `mem_perpPerp_iff`, `subset_perp_comm`, `perp_antitone`, `subset_perpPerp`, `perpPerp_monotone`, `perp_perpPerp_eq`, `perpPerp_idem`, `perp_eq_setLolli`, `perp_empty`, `perp_singleton_one`, `perpPerp_univ`, `perp_union`, `perp_mul_eq_setLolli_perp`, `perpPerp_mul_subset`, `perpPerp_mul_perpPerp`, `toIntuitionisticPhaseSpace`, `toIntuitionisticPhaseSpace_closure`, `IsOrthocomplemented`, `isOrthocomplemented_def`, `isOrthocomplemented_iff`, `PhaseFact`, `le_def`, `perpPerp_coe`, `toSubtypeEquiv`, `closure`, `closure_le_iff`, `perp`, `coe_perp`, `perp_eq_compl`, `perp_perp`, `compl_compl`, `perp_antitone`, `compl_le_compl_iff`, `tensor` …

**Sources**: [Girard 1987](https://doi.org/10.1016/0304-3975(87)90045-4), *Linear logic*; [Seely 1989](https://doi.org/10.1090/conm/092/1003210), *Linear logic, *-autonomous categories and cofree coalgebras*; [Bucciarelli & Ehrhard 2001](https://doi.org/10.1016/s0168-0072(00)00056-7), *On phase semantics and denotational semantics: the exponentials*; [Bucciarelli & Ehrhard 2000](https://doi.org/10.1016/s0168-0072(99)00040-8), *On phase semantics and denotational semantics in multiplicative–additive linear logic*; [Abrusci 1991](https://doi.org/10.2307/2275485), *Phase semantics and sequent calculus for pure noncommutative classical linear propositional logic*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Associative Lambek Calculus and Girard Exponential Phase Semantics

`PaperLib.Logic.Substructural.PhaseSemantics.LambekPhaseSemantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/PhaseSemantics/LambekPhaseSemantics.lean) · 19 public theorems · 11 definitions · 1,041 lines

This module develops the associative Lambek calculus ($\mathrm{L}$) alongside Girard's $!$-exponential translation of intuitionistic propositional calculus ($\mathrm{IPC}$) into classical multiplicative–additive–exponential linear logic ($\mathrm{MELL}$) and commutative Girard phase semantics under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.Substructural.LambekFormula`, `PaperLib.Logic.Substructural.LambekDeriv`, `PaperLib.Logic.Substructural.lambekSeqSize`, `PaperLib.Logic.Substructural.decideLambek`: formulas, non-empty antecedent sequent calculus, and bounded proof-search decision procedure for the associative Lambek calculus $\mathrm{L}$.
- `PaperLib.Logic.Substructural.lambekFreeGroupEval`: Pentus free-group evaluation into `FreeGroup α`.
- `PaperLib.Logic.Substructural.girardTrans`: Girard's $!$-exponential translation embedding `IntFormula α` into `LinearFormula α`.

**Main results**

- `PaperLib.Logic.Substructural.lambekDeriv_ne_nil`, `PaperLib.Logic.Substructural.lambek_cutElimination`, `PaperLib.Logic.Substructural.decideLambek_iff`: non-empty antecedent invariant, syntactic Gentzen cut-elimination, and proof-search decidability for $\mathrm{L}$.
- `PaperLib.Logic.Substructural.lambekFreeGroupEval_sound`, `PaperLib.Logic.Substructural.lambek_not_comm_freeGroup`, `PaperLib.Logic.Substructural.lambek_freeGroup_converse_fails`, `PaperLib.Logic.Substructural.lambekCalculus_pentusFreeGroup_decidable`: Pentus free-group soundness, non-commutativity, resource sensitivity, and packaged metatheory of $\mathrm{L}$.
- `PaperLib.Logic.Substructural.intProvable_girard_sound`, `PaperLib.Logic.Substructural.intProvable_empty_girard_seqProves`, `PaperLib.Logic.Substructural.seqProves_lolli_refl`, `PaperLib.Logic.Substructural.intProvable_double_neg_girard_seqProves`, `PaperLib.Logic.Substructural.exists_nonIdempotent_phaseExpSubmonoid`, `PaperLib.Logic.Substructural.girardPhaseSpace_orthogonality_complete`: phase-space and syntactic soundness of Girard's $!$-translation of $\mathrm{IPC}$ into $\mathrm{MELL}$, non-idempotent exponential phase submonoid construction, and unified Girard phase-space characterization.

**Sources**: [Lambek 1958](https://doi.org/10.1080/00029890.1958.11989160), *The Mathematics of Sentence Structure*; [Pentus 1995](https://doi.org/10.1016/0168-0072(94)00063-9), *Models for the Lambek calculus*; [Girard 1987](https://doi.org/10.1016/0304-3975(87)90045-4), *Linear logic*; [Buszkowski 1986](https://doi.org/10.1002/malq.19860320104), *Completeness Results for Lambek Syntactic Calculus*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Residuated Frames, Complex Residuated Boolean Algebras, and Prime Filter Representation

`PaperLib.Logic.Substructural.ResiduatedFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/ResiduatedFrame.lean) · 29 public theorems · 9 definitions · 521 lines

Under standard Lean axioms, this module formalizes unital ternary residuated frames (Lambek frames), their complex residuated Boolean algebras, and the Jónsson–Tarski / Urquhart prime filter frame representation theorem for nonassociative residuated Boolean algebras:

1. **Residuated frames and complex algebras (`PaperLib.ResiduatedFrame`, `PaperLib.ResiduatedFrame.ComplexAlgebra`, `PaperLib.ResiduatedFrame.ComplexAlgebra.instResiduatedBooleanAlgebra`)**: ternary relational frames `𝔉 = (P, I, R)` with two-sided relational unit subset `I ⊆ P` whose powerset carries a generally nonassociative `ResiduatedBooleanAlgebra` structure via relational product and residuals.
2. **Prime filter frame relation (`PaperLib.ResiduatedBooleanAlgebra.primeRel`)**: equivalences between the multiplicative clause `∀ a ∈ F, ∀ b ∈ G, a * b ∈ H` and the left/right residual clauses, existence of left and right unital prime filters (`exists_unital_primes`), and witness lemmas (`primeRel_exists_mul`, `primeRel_exists_ldiv`, `primeRel_exists_rdiv`).
3. **Prime filter representation (`PaperLib.ResiduatedBooleanAlgebra.associatedFrame`, `PaperLib.ResiduatedBooleanAlgebra.toComplexAlgebra`)**: embeds every residuated Boolean algebra `B` injectively and order-isomorphically onto a subalgebra of the complex residuated Boolean algebra of its prime filter frame via `a ↦ {F | a ∈ F}`.

**Main definitions**

- `PaperLib.ResiduatedFrame`: ternary relational frame `(P, I, R)` with two-sided unit subset `I`.
- `PaperLib.ResiduatedFrame.ComplexAlgebra`: powerset complex residuated Boolean algebra of a residuated frame.
- `PaperLib.ResiduatedBooleanAlgebra.primeRel`: ternary relation `∀ a b, a ∈ F → b ∈ G → a * b ∈ H` on order filters of a residuated Boolean algebra.
- `PaperLib.ResiduatedBooleanAlgebra.associatedFrame`: prime filter residuated frame of a residuated Boolean algebra.
- `PaperLib.ResiduatedBooleanAlgebra.toComplexAlgebra`: canonical representation map `a ↦ ⟨{F | a ∈ F.1}⟩` into the complex algebra of `associatedFrame B`.

**Main results**

- `PaperLib.ResiduatedBooleanAlgebra.primeRel_iff_ldiv`, `PaperLib.ResiduatedBooleanAlgebra.primeRel_iff_rdiv`: residual characterizations of `primeRel`.
- `PaperLib.ResiduatedBooleanAlgebra.exists_unital_primes`: existence of left and right unit prime filters for every prime filter.
- `PaperLib.ResiduatedBooleanAlgebra.exists_primes_primeRel`, `PaperLib.ResiduatedBooleanAlgebra.primeRel_exists_mul`, `PaperLib.ResiduatedBooleanAlgebra.primeRel_exists_ldiv`, `PaperLib.ResiduatedBooleanAlgebra.primeRel_exists_rdiv`: relational witness theorems for `*`, `ldiv`, and `rdiv`.
- `PaperLib.ResiduatedBooleanAlgebra.toComplexAlgebra_injective`, `PaperLib.ResiduatedBooleanAlgebra.toComplexAlgebra_le_iff`, `PaperLib.ResiduatedBooleanAlgebra.toComplexAlgebra_mul`, `PaperLib.ResiduatedBooleanAlgebra.toComplexAlgebra_ldiv`, `PaperLib.ResiduatedBooleanAlgebra.toComplexAlgebra_rdiv`: full homomorphism and order-embedding properties of the prime filter representation.

**Sources**: [Galatos & Jipsen 2017](https://doi.org/10.1007/s00012-017-0456-x), *Distributive residuated frames and generalized bunched implication algebras*; [Asgharzadeh & Tousi 2009](https://doi.org/10.1016/j.jalgebra.2009.06.017), *On the notion of Cohen–Macaulayness for non-Noetherian rings*; [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*


### Bounded Commutative Residuated Lattices and Residuated Ideals

`PaperLib.Logic.Substructural.ResiduatedIdeal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/ResiduatedIdeal/Basic.lean) · 153 public theorems · 18 definitions · 1,354 lines

This module develops bounded integral commutative residuated lattices (`PaperLib.BoundedCommResiduatedLattice`), their derived negation (`PaperLib.BoundedCommResiduatedLattice.rneg`), non-associative residuated sum (`PaperLib.BoundedCommResiduatedLattice.uplus`, `⨄`), associative involutive sum (`PaperLib.BoundedCommResiduatedLattice.boxplus`, `⊞`), finite `boxplus`-folds (`PaperLib.BoundedCommResiduatedLattice.boxplusFin`), the inductive `boxplusFin`-splitting theorem (`PaperLib.BoundedCommResiduatedLattice.exists_boxplusFin_split`), crisp residuated ideals (`PaperLib.IsResiduatedIdeal`, `PaperLib.ResiduatedIdeal`), order-isomorphism bridges to `Order.Ideal` on Boolean algebras and `MVAlgebra.Ideal` on MV-algebras, and the concrete non-BL drastic 4-element separation model `PaperLib.DrasticFour`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.BoundedCommResiduatedLattice`: bounded integral commutative residuated lattices (`1 = ⊤`), with canonical instances and constructors on `MVAlgebra.AsResiduatedLattice`, `BLAlgebra`, `HeytingAlgebra`, `BooleanAlgebra`, `PUnit`, `Bool`, `Prod`, and `Pi`.
- `PaperLib.BoundedCommResiduatedLattice.rneg`, `PaperLib.BoundedCommResiduatedLattice.uplus` (`⨄`), `PaperLib.BoundedCommResiduatedLattice.boxplus` (`⊞`), `PaperLib.BoundedCommResiduatedLattice.boxplusFin`, and `PaperLib.BoundedCommResiduatedLattice.exists_boxplusFin_split`: residuated negation, addition operations, and finite splitting.
- `PaperLib.IsResiduatedIdeal`, `PaperLib.ResiduatedIdeal`, `PaperLib.ResiduatedIdeal.instCompleteLattice`, `PaperLib.ResiduatedIdeal.closure`, `PaperLib.ResiduatedIdeal.gi`, `PaperLib.ResiduatedIdeal.mem_closure_iff`: crisp ideals and their complete lattice and closure operator.
- `PaperLib.BooleanAlgebra.residuatedIdealOrderIsoOrderIdeal`, `PaperLib.MVAlgebra.residuatedIdealOrderIsoIdeal`: order isomorphisms with Boolean order ideals and MV-ideals.
- `PaperLib.DrasticFour`: non-BL, non-involutive, non-divisible, non-`⨄`-associative 4-element drastic bounded commutative residuated lattice, together with ideal separation witnesses.

**Literature-linked results**

- *theorem, close match* — Order isomorphism between residuated ideals of an MV-algebra and its classical MV-ideals. (1 declaration; Chang 1958)

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Ciungu 2014](https://doi.org/10.1007/978-3-319-01589-7), *Non-commutative Multiple-Valued Logic Algebras*; [Lele & Nganou 2012](https://doi.org/10.1016/j.fss.2012.09.014), *MV-algebras derived from ideals in BL-algebras*; [Bușneag, Piciu & Dina 2021](https://doi.org/10.37193/cjm.2021.01.06), *Ideals in residuated lattices*; [Chang 1958](https://doi.org/10.1090/s0002-9947-1958-0094302-9), *Algebraic Analysis of Many Valued Logics*


### Fuzzy Ideals in Bounded Commutative Residuated Lattices

`PaperLib.Logic.Substructural.ResiduatedIdeal.FuzzyIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/ResiduatedIdeal/FuzzyIdeal.lean) · 51 public theorems · 7 definitions · 804 lines

This module develops fuzzy ideals (`PaperLib.IsFuzzyIdeal`, `PaperLib.FuzzyIdeal`) taking values in the real unit interval `unitInterval = [0, 1]` over an arbitrary bounded integral commutative residuated lattice `L`. We prove the equivalence of the `⨄`-axiomatization, the `⊞`-axiomatization, residuation and order-cut characterizations (`PaperLib.isFuzzyIdeal_tfae`), and the multiplicative detachment formulations (`PaperLib.isFuzzyIdeal_iff_fi3_fi4'`, `PaperLib.isFuzzyIdeal_iff_fi3_fi4`), establish stability under `⊥`, `⊤`, `sInf`, and `iInf`, connect crisp residuated ideals via `PaperLib.twoValuedFuzzy` and `crispFuzzySet`, construct the constructive closure formula `PaperLib.FuzzyIdeal.closure_apply_eq_sSup`, prove that `PaperLib.FuzzyIdeal L` forms a complete Heyting algebra (`Order.Frame`), and furnish separation witnesses on `Bool × Bool` and the Łukasiewicz `t`-algebra `TAlgebra TNorm.lukasiewicz`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.IsFuzzyIdeal`, `PaperLib.isFuzzyIdeal_iff_boxplus`, `PaperLib.isFuzzyIdeal_tfae`, `PaperLib.isFuzzyIdeal_iff_fi3_fi4'`, `PaperLib.isFuzzyIdeal_iff_fi3_fi4`: fuzzy ideals and their equivalent algebraic axiomatizations.
- `PaperLib.twoValuedFuzzy`, `PaperLib.isFuzzyIdeal_twoValuedFuzzy_iff`, `PaperLib.isFuzzyIdeal_crispFuzzySet_iff`: two-valued and crisp indicator bridges to `PaperLib.IsResiduatedIdeal`.
- `PaperLib.FuzzyIdeal`, `PaperLib.FuzzyIdeal.closure`, `PaperLib.FuzzyIdeal.gi`, `PaperLib.FuzzyIdeal.closure_apply_eq_sSup`: bundled fuzzy ideals and their constructive `boxplusFin`-closure formula.
- `PaperLib.FuzzyIdeal.instCompleteLattice`, `PaperLib.FuzzyIdeal.instFrame`, `PaperLib.FuzzyIdeal.himp_toLFuzzySet`, `PaperLib.FuzzyIdeal.le_himp_iff`: complete lattice and Heyting frame structure on `PaperLib.FuzzyIdeal L`.
- `PaperLib.FuzzyIdeal.exists_proper_nontrivial_fuzzyIdeal_boolProd`, `PaperLib.FuzzyIdeal.exists_proper_nontrivial_fuzzyIdeal_lukasiewicz`, `PaperLib.FuzzyIdeal.exists_fuzzyIdeal_not_isFuzzyIdeal_sup`: nontrivial fuzzy ideal witnesses and non-closure under pointwise suprema.

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Goguen 1967](https://doi.org/10.1016/0022-247x(67)90189-8), *L-fuzzy sets*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Kengne, Njionou, Akume & Lélé 2019](https://doi.org/10.7151/dmgaa.1313), *L-fuzzy ideals of residuated lattices*


### Partial Commutative Monoids, Tombstone Heaps, and Separation Logic Connectives

`PaperLib.Logic.Substructural.SeparationAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/SeparationAlgebra.lean) · 68 public theorems · 18 definitions · 1,026 lines

This module develops separation algebras via total-operator partial commutative monoids (`PaperLib.SeparationLogic.PartialCommMonoid`), cancellative partial commutative monoids (`PaperLib.SeparationLogic.IsCancellativePCM`), the Klein–Kolanski–Boyton pairwise-disjointness constructor (`PaperLib.SeparationLogic.PartialCommMonoid.mkOfPairwise`), and `Option`-valued partial commutative monoids (`PaperLib.SeparationLogic.OptionPCM`) with bidirectional equivalences.

**Main definitions**

- `PaperLib.SeparationLogic.PartialCommMonoid`, `PaperLib.SeparationLogic.PartialCommMonoid.disjoint`, `PaperLib.SeparationLogic.IsCancellativePCM`, `PaperLib.SeparationLogic.PartialCommMonoid.mkOfPairwise`: total-operator partial commutative monoid interface, disjointness predicate, cancellative refinement, and pairwise-disjointness constructor.
- `PaperLib.SeparationLogic.OptionPCM`, `PaperLib.SeparationLogic.PartialCommMonoid.toOptionPCM`, `PaperLib.SeparationLogic.OptionPCM.toPartialCommMonoid`: `Option`-valued partial commutative monoids and bidirectional bridges with `PartialCommMonoid`.
- `PaperLib.SeparationLogic.instPartialCommMonoidFinmap`, `PaperLib.SeparationLogic.instIsCancellativePCMFinmap`, `PaperLib.SeparationLogic.TombstoneCell`: finite-map separation algebra and explicit deallocation markers.
- `PaperLib.SeparationLogic.sepEmp`, `PaperLib.SeparationLogic.sepPure`, `PaperLib.SeparationLogic.sepConj`, `PaperLib.SeparationLogic.sepWand`, `PaperLib.SeparationLogic.sepIterStar`, `PaperLib.SeparationLogic.IsSepCompatible`, `PaperLib.SeparationLogic.IsSepClosed`: separation-logic connectives and predicate compatibility and closure.
- `PaperLib.SeparationLogic.optionPCM`, `PaperLib.SeparationLogic.natAddPCM`, `PaperLib.SeparationLogic.boolOrPCM`: concrete separation algebra models on `Option α`, `ℕ`, and `Bool`.

**Main results**

- `PaperLib.SeparationLogic.disjoint_symm_iff`, `PaperLib.SeparationLogic.disjoint_emp_right`, `PaperLib.SeparationLogic.union_emp`, `PaperLib.SeparationLogic.emp_union_simp`, `PaperLib.SeparationLogic.disjoint_union_right_iff`, `PaperLib.SeparationLogic.disjoint_union_assoc_left`, `PaperLib.SeparationLogic.disjoint_union_assoc_right`, `PaperLib.SeparationLogic.disjoint_left_of_disjoint_union`, `PaperLib.SeparationLogic.disjoint_right_of_disjoint_union`, `PaperLib.SeparationLogic.disjoint_union_left`, `PaperLib.SeparationLogic.disjoint_union_right`, `PaperLib.SeparationLogic.disjoint_of_union_disjoint`, `PaperLib.SeparationLogic.disjoint_union_assoc_right_all`, `PaperLib.SeparationLogic.union_assoc_of_pairwise_disjoint`: derived disjointness and associativity laws.
- `PaperLib.SeparationLogic.union_cancel_left`, `PaperLib.SeparationLogic.eq_emp_of_union_self`: cancellativity consequences.
- `PaperLib.SeparationLogic.toOptionPCM_pcmOp_of_disjoint`, `PaperLib.SeparationLogic.toOptionPCM_pcmOp_of_not_disjoint`, `PaperLib.SeparationLogic.toOptionPCM_isSome_iff`, `PaperLib.SeparationLogic.toPartialCommMonoid_emp`, `PaperLib.SeparationLogic.toPartialCommMonoid_disjoint_iff`, `PaperLib.SeparationLogic.toPartialCommMonoid_union`: `PartialCommMonoid` ↔ `OptionPCM` characterization lemmas.
- `PaperLib.SeparationLogic.tombstone_dealloc_frame`, `PaperLib.SeparationLogic.tombstone_alloc_frame`: frame-preserving finite-map and tombstone updates.
- `PaperLib.SeparationLogic.sepConj_comm`, `PaperLib.SeparationLogic.sepConj_assoc`, `PaperLib.SeparationLogic.sepEmp_sepConj`, `PaperLib.SeparationLogic.sepConj_sepEmp`, `PaperLib.SeparationLogic.sepConj_mono`, `PaperLib.SeparationLogic.sepConj_or_left`, `PaperLib.SeparationLogic.sepConj_exists_left`, `PaperLib.SeparationLogic.sepConj_wand_mp`, `PaperLib.SeparationLogic.sepWand_curry_iff`, `PaperLib.SeparationLogic.sepPure_and_sepConj`, `PaperLib.SeparationLogic.union_mem_iff_of_compatible`: separation-logic connective laws and predicate closure/compatibility equivalence.
- `PaperLib.SeparationLogic.finmap_sepConj_witness_and_anticontraction`, `PaperLib.SeparationLogic.isCancellativePCM_optionPCM`, `PaperLib.SeparationLogic.isCancellativePCM_natAddPCM`, `PaperLib.SeparationLogic.exists_nonCancellative_pcm`: finite-map separation/anti-contraction witness and cancellativity sharpness results.

**Sources**: [O'Hearn & Pym 1999](https://doi.org/10.2307/421090), *The Logic of Bunched Implications*; [Zilberstein, Saliling & Silva 2024](https://doi.org/10.1145/3649821), *Outcome Separation Logic: Local Reasoning for Correctness and Incorrectness with Computational Effects*; [Galatos & Jipsen 2021](https://doi.org/10.1007/978-3-030-76920-8_5), *An Algebraic Glimpse at Bunched Implications and Separation Logic*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Cancellative Separation Algebras of Finite Partial Maps

`PaperLib.Logic.Substructural.SeparationAlgebra.Finmap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/SeparationAlgebra/Finmap.lean) · 13 public theorems · 1 definitions · 210 lines

Develops pointwise well-formedness invariants (`PaperLib.Finmap.PointwiseWF`) on Mathlib's `Finmap (fun _ : ι ↦ β)` of finite-domain partial maps over the canonical cancellative partial commutative monoid structure from `PaperLib.Logic.Substructural.SeparationAlgebra` (empty map `∅`, domain disjointness `Finmap.Disjoint`, and left-biased union `∪`), proves closure (`isSepClosed_pointwiseWF`) and separation-compatibility (`isSepCompatible_pointwiseWF`) for pointwise invariants, establishes fresh-key existence for infinite key types, and shows sharpness of the disjointness hypothesis for union compatibility.

**Main definitions**

- `PaperLib.Finmap.PointwiseWF`: pointwise invariant `∀ k v, m.lookup k = some v → P k v`.

**Main results**

- `PaperLib.Finmap.sepZero_eq`, `PaperLib.Finmap.sepDisj_iff`, `PaperLib.Finmap.sepMul_eq`: simplification equations for `PartialCommMonoid` operations on `Finmap`.
- `PaperLib.Finmap.pointwiseWF_def`, `PaperLib.Finmap.pointwiseWF_iff`, `PaperLib.Finmap.pointwiseWF_empty`, `PaperLib.Finmap.pointwiseWF_insert`, `PaperLib.Finmap.pointwiseWF_erase`: basic preservation laws for `PointwiseWF`.
- `PaperLib.Finmap.isSepClosed_pointwiseWF`, `PaperLib.Finmap.isSepCompatible_pointwiseWF`, `PaperLib.Finmap.pointwiseWF_union_iff`: closure and compatibility of `PointwiseWF` under disjoint union.
- `PaperLib.Finmap.exists_fresh_key`: existence of an unmapped key for any `Finmap` over an infinite key type.
- `PaperLib.Finmap.not_isSepCompatible_without_disjoint`: sharpness counterexample showing that dropping disjointness breaks compatibility of `PointwiseWF` with left-biased union.

**Sources**: [Galatos & Jipsen 2021](https://doi.org/10.1007/978-3-030-76920-8_5), *An Algebraic Glimpse at Bunched Implications and Separation Logic*; [O'Hearn & Pym 1999](https://doi.org/10.2307/421090), *The Logic of Bunched Implications*


### Commutative Full Lambek Sequent Calculus: Cut Elimination, Decidability, and Semantics

`PaperLib.Logic.Substructural.SequentCore.CutEliminationResiduated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Substructural/SequentCore/CutEliminationResiduated.lean) · 100 public theorems · 47 definitions · 1,493 lines

Unified formalization of $\mathrm{FL}_e$, $\mathrm{FL}_{ew}$, and $\mathrm{LJ}$ over multiset contexts (`FLFormula`, `FLDeriv`, `SeqDerivable`), Gentzen cut elimination (`cutElimination_admissible`, `cutElimination_fle_admissible`, `cutElimination_flew_admissible`, `cutElimination_lj_admissible`), subformula/disjunction properties, consistency, decidability (`decideSeq`), algebraic soundness and Lindenbaum--Tarski completeness (`ResiduatedValuation`, `CommutativeResiduatedLatticeModel`, `fle_sound_and_complete_residuatedLattice`, `flew_sound_and_complete_integral`, `lj_sound_and_complete_heyting`), Okada phase-space completeness (`PhaseClosedSet`, `fle_sound_and_complete_phaseSpace`), and separation witnesses (`DrasticFour`, `ThreePointNonIntegral`), proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`FLFormula`, `rank`, `weight`, `subformulas`, `rank_atom`, `rank_one`, `rank_zero`, `rank_top`, `rank_bot`, `rank_tensor`, `rank_lolli`, `rank_with`, `rank_plus`, `weight_atom`, `weight_one`, `weight_zero`, `weight_top`, `weight_bot`, `weight_tensor`, `weight_lolli`, `weight_with`, `weight_plus`, `weight_pos`, `subformulas_atom`, `subformulas_one`, `subformulas_zero`, `subformulas_top`, `subformulas_bot`, `subformulas_tensor`, `subformulas_lolli`, `subformulas_with`, `subformulas_plus`, `self_mem_subformulas`, `subformulas_subset_of_mem`, `seqWeight`, `seqWeight_def`, `seqWeight_zero`, `seqWeight_add`, `seqWeight_singleton`, `seqSubformulas` …

**Sources**: [Gentzen 1935](https://doi.org/10.1007/bf01201353), *Untersuchungen über das logische Schließen. I*; [Ono & Komori 1985](https://doi.org/10.2307/2273798), *Logics without the contraction rule*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Okada 2002](https://doi.org/10.1016/s0304-3975(02)00024-5), *A uniform semantic proof for cut-elimination and completeness of various first and higher order logics*; [Schwichtenberg 1977](https://doi.org/10.1016/s0049-237x(08)71124-8), *Proof Theory: Some Applications of Cut-Elimination*


