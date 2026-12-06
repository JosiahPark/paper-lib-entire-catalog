# ZFC

Area `PaperLib.SetTheory.ZFC` of DeepMind's PaperLib: 6 modules, 248 public theorems, 65 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChoicePrinciples/Basic` | 37 | Internal Domination, Finiteness, Finite Choice, and Countability in Transitive ZF Models |
| `ChoicePrinciples/Determinacy` | 4 | Incompatibility of Full Choice with Real Determinacy in $L(\mathbb{R})$ |
| `ChoicePrinciples/Hierarchy` | 12 | Countable Choice, Choice Equivalences, the $\mathrm{AC} \Rightarrow \mathrm{DC} \Rightarrow |
| `CumulativeMostowski/RankMostowskiAckermann` | 37 | Cumulative Hierarchy Rank, Mostowski Collapse, Ackermann Coding, and Lévy Reflection |
| `DefPowerConstructibleStage/ConstructibleHierarchy` | 75 | Gödel's Definable Power Operation, Fundamental Operations, and Constructible Hierarchy |
| `LevyMontagueReflection/LevyReflectionScott` | 83 | Lévy–Montague Reflection, Mostowski–Shepherdson Rigidity, and Scott's Trick |

### Internal Domination, Finiteness, Finite Choice, and Countability in Transitive ZF Models

`PaperLib.SetTheory.ZFC.ChoicePrinciples.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ZFC/ChoicePrinciples/Basic.lean) · 37 public theorems · 7 definitions · 1,032 lines

Choice-free internal function, cardinal-domination, finiteness, finite-choice, and countability calculus (under standard Lean axioms) over an arbitrary transitive $\mathrm{ZF}$-model class `M : ZFClass.{u}`:

1. **Internal function and powerset operations (`PaperLib.ZFSet`, `PaperLib.ZFClass`)**: closure of any `M.IsZFModel` under `ZFSet.zfComp` (`PaperLib.ZFSet.zfComp_mem_of_isZFModel`), `ZFSet.zfInv` (`PaperLib.ZFSet.zfInv_mem_of_isZFModel`), relativized powersets `x.powerset.sep (· ∈ M)` (`PaperLib.ZFClass.IsZFModel.powerset_sep_mem`), singletons, insertions, Kuratowski pairs, binary unions, identity graphs (`PaperLib.ZFClass.IsZFModel.idFunc_mem`), `(Ordinal.omega0 : Ordinal.{u}).toZFSet` (`PaperLib.ZFClass.IsZFModel.toZFSet_omega0_mem`), and finite von Neumann ordinals (`PaperLib.ZFClass.IsZFModel.natToZFSet_mem`).
2. **Set-theoretic domination (`PaperLib.ZFClass.DomIn`)**: internal injection relation $u \preccurlyeq_M v$, preorder laws (`PaperLib.ZFClass.IsZFModel.domIn_refl`, `PaperLib.ZFClass.IsZFModel.domIn_trans`), subset monotonicity (`PaperLib.ZFClass.IsZFModel.domIn_of_subset`), and singleton-map domination into the relativized powerset (`PaperLib.ZFClass.IsZFModel.domIn_powerset_sep`).
3. **Finiteness, infiniteness, and unconditional finite choice (`PaperLib.ZFClass.IsFiniteIn`, `PaperLib.ZFClass.IsInfiniteIn`)**: finiteness of `∅`, `{a}`, and `insert a x`; infiniteness of `ω`; nonemptiness of `x` and `x \ {a}` for `M`-infinite `x` (`a ∈ x`); infinite dominating supersets (`PaperLib.ZFClass.IsZFModel.exists_isInfiniteIn_domIn`); and unconditional finite choice in $\mathrm{ZF}$ by induction on `ℕ` (`PaperLib.ZFClass.IsZFModel.exists_choice_of_isFiniteIn`).
4. **Countability and the countable dichotomy (`PaperLib.ZFClass.IsCountableIn`, `PaperLib.ZFClass.IsCountablyInfiniteIn`)**: countability and infiniteness of countably infinite sets (including `ω`), countability of finite sets, and the $\mathrm{ZF}$ countable dichotomy `PaperLib.ZFClass.IsZFModel.isCountableIn_iff_isFiniteIn_or_isCountablyInfiniteIn`.

**Main definitions**

- `PaperLib.ZFClass.DomIn`: set-theoretic domination $u \preccurlyeq_M v$ inside a class `M : ZFClass.{u}`.
- `PaperLib.ZFClass.IsFiniteIn`: finiteness of `x` inside `M` via an internal bijection with a finite von Neumann ordinal.
- `PaperLib.ZFClass.IsInfiniteIn`: infiniteness of `x ∈ M` (`¬ PaperLib.ZFClass.IsFiniteIn M x`).
- `PaperLib.ZFClass.IsCountableIn`: countability of `x` inside `M` (`PaperLib.ZFClass.DomIn M x ω`).
- `PaperLib.ZFClass.IsCountablyInfiniteIn`: countable infiniteness of `x` inside `M` via an internal bijection from `ω` onto `x`.

**Main results**

- `PaperLib.ZFSet.zfComp_mem_of_isZFModel`, `PaperLib.ZFSet.zfInv_mem_of_isZFModel`.
- `PaperLib.ZFClass.IsZFModel.powerset_sep_mem`, `PaperLib.ZFClass.IsZFModel.singleton_mem`, `PaperLib.ZFClass.IsZFModel.insert_mem`, `PaperLib.ZFClass.IsZFModel.pair_mem`, `PaperLib.ZFClass.IsZFModel.union_mem`, `PaperLib.ZFClass.IsZFModel.idFunc_mem`, `PaperLib.ZFClass.IsZFModel.toZFSet_omega0_mem`, `PaperLib.ZFClass.IsZFModel.natToZFSet_mem`.
- `PaperLib.ZFClass.domIn_def`, `PaperLib.ZFClass.domIn_iff`, `PaperLib.ZFClass.IsZFModel.domIn_refl`, `PaperLib.ZFClass.IsZFModel.domIn_trans`, `PaperLib.ZFClass.IsZFModel.domIn_of_subset`, `PaperLib.ZFClass.IsZFModel.domIn_powerset_sep`.
- `PaperLib.ZFClass.isFiniteIn_def`, `PaperLib.ZFClass.isFiniteIn_iff`, `PaperLib.ZFClass.isInfiniteIn_def`, `PaperLib.ZFClass.isInfiniteIn_iff`, `PaperLib.ZFClass.IsZFModel.isFiniteIn_empty`, `PaperLib.ZFClass.IsZFModel.isFiniteIn_insert`, `PaperLib.ZFClass.IsZFModel.isFiniteIn_singleton`, `PaperLib.ZFClass.IsZFModel.isInfiniteIn_omega0`, `PaperLib.ZFClass.IsInfiniteIn.ne_empty`, `PaperLib.ZFClass.IsZFModel.sdiff_singleton_ne_empty_of_isInfiniteIn`, `PaperLib.ZFClass.IsZFModel.exists_isInfiniteIn_domIn`, `PaperLib.ZFClass.IsZFModel.exists_choice_of_isFiniteIn`.
- `PaperLib.ZFClass.isCountableIn_def`, `PaperLib.ZFClass.isCountableIn_iff`, `PaperLib.ZFClass.isCountablyInfiniteIn_def`, `PaperLib.ZFClass.isCountablyInfiniteIn_iff`, `PaperLib.ZFClass.IsZFModel.isCountableIn_of_isCountablyInfiniteIn`, `PaperLib.ZFClass.IsZFModel.isInfiniteIn_of_isCountablyInfiniteIn`, `PaperLib.ZFClass.IsZFModel.isCountablyInfiniteIn_omega0`, `PaperLib.ZFClass.IsZFModel.isCountableIn_of_isFiniteIn`, `PaperLib.ZFClass.IsZFModel.isCountableIn_iff_isFiniteIn_or_isCountablyInfiniteIn`.

**Literature-linked results**

- *theorem, exact match* — Finite Axiom of Choice is provable unconditionally in ZF (inside every transitive ZF model), along with basic countability equivalences. (4 declarations; Herrlich 2006)

**Sources**: [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Howard & Rubin 1998](https://doi.org/10.1090/surv/059), *Consequences of the Axiom of Choice*; [Herrlich 2006](https://doi.org/10.1007/11601562), *Axiom of Choice*


### Incompatibility of Full Choice with Real Determinacy in $L(\mathbb{R})$

`PaperLib.SetTheory.ZFC.ChoicePrinciples.Determinacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ZFC/ChoicePrinciples/Determinacy.lean) · 4 public theorems · 17 definitions · 766 lines

Mycielski–Steinhaus / Mycielski–Świerczkowski determinacy obstruction to the Axiom of Choice inside Gödel's constructible reals inner model `ZFSet.constructibleReals` ($L(\mathbb{R})$), proved under standard Lean axioms:

1. **Internal Baire-space carrier (`PaperLib.ZFSet.baireSetToZFSet_univ_mem_constructibleReals`)**: the set `ZFSet.baireSetToZFSet Set.univ` of all encoded Baire reals belongs to `ZFSet.constructibleReals`.
2. **Mycielski–Steinhaus obstruction (`PaperLib.ZFClass.not_satisfiesChoice_constructibleReals_of_satisfiesRealDeterminacy`)**: if `ZFSet.constructibleReals` satisfies `ZFClass.SatisfiesRealDeterminacy`, then it refutes `ZFClass.SatisfiesChoice` (and hence refutes `ZFClass.IsZFCModel` and `ZFClass.IsInnerModelZFC`).

**Main results**

- `PaperLib.ZFSet.baireSetToZFSet_univ_mem_constructibleReals`.
- `PaperLib.ZFClass.not_satisfiesChoice_constructibleReals_of_satisfiesRealDeterminacy`, `PaperLib.ZFClass.not_isZFCModel_constructibleReals_of_satisfiesRealDeterminacy`, `PaperLib.ZFClass.not_isInnerModelZFC_constructibleReals_of_satisfiesRealDeterminacy`.

**Literature-linked results**

- *theorem, exact match* — Real determinacy (AD) contradicts the Axiom of Choice in L(ℝ) (Mycielski–Steinhaus 1962; Mycielski 1964). (3 declarations; Mycielski 1964)
- *theorem, close match* — AD implies all sets of reals are Lebesgue measurable, obstructing AC in L(ℝ). (1 declaration; Mycielski & Świerczkowski 1964)

**Sources**: [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Mycielski 1964](https://doi.org/10.4064/fm-53-2-205-224), *On the axiom of determinateness*; [Mycielski & Świerczkowski 1964](https://doi.org/10.4064/fm-54-1-67-71), *On the Lebesgue measurability and the axiom of determinateness*


### Countable Choice, Choice Equivalences, the $\mathrm{AC} \Rightarrow \mathrm{DC} \Rightarrow

`PaperLib.SetTheory.ZFC.ChoicePrinciples.Hierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ZFC/ChoicePrinciples/Hierarchy.lean) · 12 public theorems · 3 definitions · 991 lines

\mathrm{AC}_\omega$ Hierarchy, and Class Separations

**Main definitions**

- `PaperLib.ZFClass.SatisfiesCountableChoice`: relativized Axiom of Countable Choice ($\mathrm{AC}_\omega$) inside a class `M : ZFClass.{u}`.

**Main results**

- `PaperLib.ZFClass.satisfiesCountableChoice_def`, `PaperLib.ZFClass.satisfiesCountableChoice_iff`.
- `PaperLib.ZFClass.IsZFModel.satisfiesChoice_iff_forall_rel_exists_func`, `PaperLib.ZFClass.IsZFModel.satisfiesChoice_iff_forall_infinite_powerset_choice`, `PaperLib.ZFClass.IsZFModel.satisfiesCountableChoice_iff_countablyInfinite`, `PaperLib.ZFClass.IsZFModel.satisfiesCountableChoice_iff_omegaSeq`.
- `PaperLib.ZFClass.IsZFModel.satisfiesDependentChoices_of_satisfiesChoice`, `PaperLib.ZFClass.IsZFModel.satisfiesCountableChoice_of_satisfiesDependentChoices`, `PaperLib.ZFClass.IsZFModel.satisfiesCountableChoice_of_satisfiesChoice`, `PaperLib.ZFClass.satisfiesCountableChoice_univ`.
- `PaperLib.ZFClass.exists_isTransitiveClass_not_satisfiesCountableChoice`, `PaperLib.ZFClass.satisfiesCountableChoice_vonNeumann_omega0`.

**Literature-linked results**

- *theorem, exact match* — Equivalent formulations of AC (relational uniformization and choice on nonempty subsets of infinite sets) and of AC_ω (countably infinite families / ω-indexed sequences). (4 declarations; Moore 1982)
- *theorem, exact match* — The classic choice-principle implication chain AC ⇒ DC ⇒ AC_ω (Bernays 1942). (3 declarations; Bernays 1942)

**Sources**: [Howard & Rubin 1998](https://doi.org/10.1090/surv/059), *Consequences of the Axiom of Choice*; [Moore 1982](https://doi.org/10.1007/978-1-4613-9478-5), *Zermelo's Axiom of Choice: Its Origins, Development, and Influence*; [Herrlich 2006](https://doi.org/10.1007/11601562), *Axiom of Choice*; [Bernays 1942](https://doi.org/10.2307/2266303), *A system of axiomatic set theory—Part III. Infinity and enumerability. Analysis*


### Cumulative Hierarchy Rank, Mostowski Collapse, Ackermann Coding, and Lévy Reflection

`PaperLib.SetTheory.ZFC.CumulativeMostowski.RankMostowskiAckermann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ZFC/CumulativeMostowski/RankMostowskiAckermann.lean) · 37 public theorems · 6 definitions · 862 lines

This module develops four interconnected foundational pillars of Zermelo–Fraenkel set theory on `ZFSet.{u}` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ordinal-indexed von Neumann stages $V_\alpha$ and foundation rank identity**: Defines `PaperLib.SetTheory.ZFC.cumulativeStageRank` and establishes the recursive supremum identity $\mathrm{rank}(x) = \sup_{y \in x} (\mathrm{rank}(y) + 1)$, strict rank monotonicity, rank-bound characterization, stage rank $\mathrm{rank}(V_\alpha) = \alpha$, stage transitivity, strict monotonicity, successor powerset identity, limit-stage union continuity, stage membership equivalence $x \in V_\alpha \iff \mathrm{rank}(x) < \alpha$, and stage exhaustion.
2. **Mostowski–Shepherdson collapsing lemma**: Using `ZFSet.mostowskiCollapseRelIso` and `ZFSet.mostowskiCollapseSet`, establishes uniqueness of both the transitive target set $M$ and the collapsing isomorphism, and characterizes when a relation admits an `∈`-isomorphism onto a transitive set.
3. **Ackermann's binary-bit bijection and finitary ZF axioms in $V_\omega$**: Defines `PaperLib.SetTheory.ZFC.ackermannBitMem` and the relational isomorphism `PaperLib.SetTheory.ZFC.ackermannCodingHereditarilyFiniteEquiv` witnessing $(\mathbb{N}, \in_{\mathrm{bit}}) \simeq_r (V_\omega, \in)$, and proves that $V_\omega$ satisfies all finitary ZF axioms while failing the Axiom of Infinity.
4. **Lévy's reflection principle for finite formula lists**: Defines `PaperLib.SetTheory.ZFC.HereditarilyReflectsStage` and `PaperLib.SetTheory.ZFC.levyReflectingStages`, proving that for any finite list $\Gamma$ of first-order set-theory formulas in $\mathrm{Fin}\, k$ free variables, the class of reflecting stages is closed and unbounded (`IsClub`) in `Ordinal.{u}` and yields arbitrarily large reflecting limit stages.

**Main definitions**

- `PaperLib.SetTheory.ZFC.cumulativeStageRank`: foundation ordinal rank of a ZFC set.
- `PaperLib.SetTheory.ZFC.ackermannBitMem`: Ackermann's binary-bit membership relation on `ℕ`.
- `PaperLib.SetTheory.ZFC.ackermannCodingHereditarilyFiniteEquiv`: relational isomorphism `(ℕ, ackermannBitMem) ≃r (V_ω, ∈)`.
- `PaperLib.SetTheory.ZFC.HereditarilyReflectsStage`: hereditary stage-reflection predicate on bounded first-order set-theory formulas.
- `PaperLib.SetTheory.ZFC.levyReflectingStages`: the class of ordinals whose cumulative stage hereditarily reflects every formula in a finite list `Γ`.

**Main results**

- `PaperLib.SetTheory.ZFC.cumulativeStageRank_eq_iSup`, `PaperLib.SetTheory.ZFC.mem_cumulativeStage_iff`, `PaperLib.SetTheory.ZFC.exists_mem_cumulativeStage`: recursive supremum rank identity, stage membership characterization, and cumulative stage exhaustion.
- `PaperLib.SetTheory.ZFC.mostowskiCollapse_unique_transitiveSet`, `PaperLib.SetTheory.ZFC.mostowskiCollapse_extensionalIso`, `PaperLib.SetTheory.ZFC.exists_transitiveSet_relIso_iff`: Mostowski–Shepherdson collapsing uniqueness, existence, and full characterization.
- `PaperLib.SetTheory.ZFC.ackermannCoding_hereditarilyFiniteEquiv`, `PaperLib.SetTheory.ZFC.vonNeumann_omega0_image_mem`, `PaperLib.SetTheory.ZFC.not_exists_inductive_mem_vonNeumann_omega0`: Ackermann's binary-bit isomorphism, verification of all finitary ZF axioms in $V_\omega$, and failure of Infinity.
- `PaperLib.SetTheory.ZFC.levyReflectingStages_isClub`, `PaperLib.SetTheory.ZFC.sSup_mem_levyReflectingStages`, `PaperLib.SetTheory.ZFC.levyReflection_finiteFormulaList`: Lévy's reflection principle for finite formula lists in club and cofinal limit-stage forms.

**Literature-linked results**

- *theorem, exact match* — Ordinal-indexed cumulative stages V_α, recursive foundation rank identity rank(x) = sup_{y ∈ x}(rank(y) + 1), transitivity, successor/limit recursion, and cumulative stage exhaustion. (10 declarations; Zermelo 1930; Kunen 1980)
- *theorem, exact match* — Mostowski–Shepherdson collapsing theorem and exact characterization of relations admitting an ∈-isomorphism onto a transitive set as well-founded extensional relations. (3 declarations; Mostowski 1949; Shepherdson 1951)
- *theorem, exact match* — Well-foundedness and extensionality of Ackermann bit-membership, verification of all finitary ZF axioms in the hereditarily finite universe V_ω, and failure of the Axiom of Infinity in V_ω. (13 declarations; Ackermann 1937; Kunen 1980)
- *theorem, exact match* — Montague–Lévy reflection theorem showing that for any finite list Γ of set-theoretic formulas, the ordinals α whose cumulative stage V_α hereditarily reflects Γ form a closed unbounded class. (5 declarations; Lévy 1960; Kunen 1980)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Zermelo 1930](https://doi.org/10.4064/fm-16-1-29-47), *Über Grenzzahlen und Mengenbereiche*; [Mostowski 1949](https://doi.org/10.4064/fm-36-1-143-164), *An undecidable arithmetical statement*; [Shepherdson 1951](https://doi.org/10.2307/2266389), *Inner models for set theory—Part I*; [Ackermann 1937](https://doi.org/10.1007/bf01594179), *Die Widerspruchsfreiheit der allgemeinen Mengenlehre*; [Lévy 1960](https://doi.org/10.2140/pjm.1960.10.223), *Axiom schemata of strong infinity in axiomatic set theory*


### Gödel's Definable Power Operation, Fundamental Operations, and Constructible Hierarchy

`PaperLib.SetTheory.ZFC.DefPowerConstructibleStage.ConstructibleHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ZFC/DefPowerConstructibleStage/ConstructibleHierarchy.lean) · 75 public theorems · 26 definitions · 1,391 lines

This module develops Gödel's definable powerset operation `firstOrderDefinableSubsets`, the constructible stage hierarchy `godelConstructibleStage`, Gödel's eight fundamental (rudimentary) operations `godelOp1` through `godelOp8` with explicit finite-stage bounds and closure on limit stages `L_α` and on the constructible universe `L`, the canonical global well-ordering `constructibleLT` (`<_L`) constructed by transfinite recursion along `(stage, formula, parameter tuple)` via an explicit injective Gödel coding of formulas in the language of set theory, and the verification of the ZF axioms on `L` together with reflection to transitive, Gödel-closed limit stages.

**Main definitions**

- `SetTheory.BaumgartnerMillikenDef.firstOrderDefinableSubsets`: first-order definable powerset $\mathcal{D}(x)$, extending `ZFSet.definablePowerset`.
- `SetTheory.BaumgartnerMillikenDef.godelConstructibleStage`: constructible hierarchy stages $L_\alpha$, extending `ZFSet.constructible`.
- `SetTheory.BaumgartnerMillikenDef.godelOp1` .. `godelOp8`: Gödel's eight fundamental operations $\mathcal{F}_1, \dots, \mathcal{F}_8$ on `ZFSet`.
- `SetTheory.BaumgartnerMillikenDef.ClosedUnderGodelOps`: closure of a class under all eight Gödel operations.
- `SetTheory.BaumgartnerMillikenDef.setFormulaCode`: explicit injective Gödel numbering of bounded formulas in `FirstOrder.Language.set`.
- `SetTheory.BaumgartnerMillikenDef.stageOrder`: coherent strict well-ordering of $L_\alpha$ built by transfinite recursion along `(formula, parameter tuple)`.
- `SetTheory.BaumgartnerMillikenDef.constructibleStageOf` and `SetTheory.BaumgartnerMillikenDef.constructibleLT`: minimal constructible stage and global canonical well-ordering $<_L$ on `ZFSet.constructibleClass`.

**Literature-linked results**

- *theorem, exact match* — Cardinality |L_α| = |α| for α ≥ ω, ordinal spine L_α ∩ On = α, finite-stage bounds and limit-stage closure under F_1..F_8, well-order and initial-segment properties of &lt;_L, verification of ZF in L, and reflection to transitive Gödel-closed limit stages. (27 declarations; Gödel 1940; Kunen 1980; Devlin 1984)

**Sources**: [Gödel 1940](https://doi.org/10.1515/9781400881635), *The Consistency of the Continuum Hypothesis*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Devlin 1984](https://doi.org/10.1007/978-3-662-21723-8), *Constructibility*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Gödel 1938](https://doi.org/10.1073/pnas.24.12.556), *The Consistency of the Axiom of Choice and of the Generalized Continuum-Hypothesis*


### Lévy–Montague Reflection, Mostowski–Shepherdson Rigidity, and Scott's Trick

`PaperLib.SetTheory.ZFC.LevyMontagueReflection.LevyReflectionScott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ZFC/LevyMontagueReflection/LevyReflectionScott.lean) · 83 public theorems · 6 definitions · 1,390 lines

Flags: 2 formalization caveats

Develops four central principles of Zermelo–Fraenkel set theory on `ZFSet.{u}` and `ZFClass.{u}` unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Lévy hierarchy API (`FirstOrder.Language.BoundedFormula.IsLevySigma`, `IsLevyPi`)**: level-0 coincidence $\Delta_0 = \Sigma_0 = \Pi_0$, syntactic closure under `castLE` and `liftAt`, negation duality, $\Delta_0$/$\Sigma_1$/$\Pi_1$ absoluteness, and separation results.
2. **Lévy–Montague club reflection (`PaperLib.SetTheory.ZFC.limitReflectingStages`)**: clubness (`IsClub`), bounded `sSup` closure, cofinality, parameter reflection, bridge to `Language.setTheory` via `FirstOrder.SetTheory.setToSetTheory`, and $V_1$ non-reflection.
3. **Mostowski–Shepherdson rigidity and Zermelo characterization**: set/class collapse uniqueness, transitive rigidity, and end-extension $\Delta_0$/$\Sigma_1$/ $\Pi_1$-absoluteness along $V_\alpha$.
4. **Dana Scott's trick (`PaperLib.SetTheory.ZFC.scottClass`, `scottClassIn`)**: minimal-rank representatives without Choice, internal existence in any `ZFClass.IsZFModel`, and preorder counterexamples.

**Main definitions**

- `PaperLib.SetTheory.ZFC.stageClassEquivSubstructure`: canonical bijection identifying `(ZFSet.vonNeumann α : ZFClass.{u})` with `ZFSet.stageSubstructure α`.
- `PaperLib.SetTheory.ZFC.limitReflectingStages`: the set of limit ordinals `α` whose von Neumann stage `ZFSet.vonNeumann α` hereditarily reflects a finite list `Γ` of bounded $\mathcal{L}_\in$-formulas.
- `PaperLib.SetTheory.ZFC.scottMinStage`, `PaperLib.SetTheory.ZFC.scottClass`: the minimal cumulative stage and bounded-rank equivalence-class representative `{y ∈ V_{α₀} | r x y}` in $V$.
- `PaperLib.SetTheory.ZFC.scottMinStageIn`, `PaperLib.SetTheory.ZFC.scottClassIn`: the internal minimal stage and rank-slice representative in a class `M : ZFClass.{u}`.

**Main results**

- `PaperLib.SetTheory.ZFC.isLevySigma_liftAt_of_le`, `PaperLib.SetTheory.ZFC.isLevyPi_liftAt_of_le`, `PaperLib.SetTheory.ZFC.exists_isLevyPi_equiv_not`, `PaperLib.SetTheory.ZFC.exists_isLevySigma_equiv_not`: variable-shifting closure and negation duality across the full Lévy hierarchy.
- `PaperLib.SetTheory.ZFC.deltaZeroFormula_transitiveAbsoluteness`, `PaperLib.SetTheory.ZFC.sigmaOneFormula_upwardAbsoluteness`, `PaperLib.SetTheory.ZFC.piOneFormula_downwardAbsoluteness`: $\Delta_0$, $\Sigma_1$, and $\Pi_1$ absoluteness across transitive classes and transitive sets.
- `PaperLib.SetTheory.ZFC.limitReflectingStages_isClub`, `PaperLib.SetTheory.ZFC.levyMontague_clubReflection_cumulHierarchy`: clubness and the Lévy–Montague reflection principle for $V_\alpha$ with parameters and elementary stages.
- `PaperLib.SetTheory.ZFC.mostowskiShepherdson_classCollapse_unique`, `PaperLib.SetTheory.ZFC.mostowskiShepherdson_setCollapse_unique`, `PaperLib.SetTheory.ZFC.mostowskiShepherdson_transitiveRigidity`, `PaperLib.SetTheory.ZFC.zermelo_cumulStage_endExtension_characterization`: Mostowski–Shepherdson collapse uniqueness, transitive rigidity, and Zermelo's cumulative-stage characterization.
- `PaperLib.SetTheory.ZFC.scottTrick_boundedRank_equivRepresentative`, `PaperLib.SetTheory.ZFC.scottClassIn_mem`: Dana Scott's bounded-rank representative theorem and Choice-free internal existence inside any `ZFClass.IsZFModel`.

**Literature-linked results**

- *theorem, exact match* — Lévy hierarchy closure and Δ₀/Σ₁/Π₁ absoluteness, Lévy-Montague club reflection theorem for cumulative stages, Mostowski-Shepherdson uniqueness and transitive rigidity, and Zermelo end-extension characterization. (36 declarations; Lévy 1965; Lévy 1960; Mostowski 1949; Shepherdson 1951)
- *theorem, exact match* — Scott's trick for bounded-rank equivalence-class representatives in V and in classes/models, equipollence and rank-equality applications, and counterexample without equivalence. (47 declarations; Jech 2003)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Lévy 1960](https://doi.org/10.2140/pjm.1960.10.223), *Axiom schemata of strong infinity in axiomatic set theory*; [Lévy 1965](https://doi.org/10.1090/memo/0057), *A hierarchy of formulas in set theory*; [Mostowski 1949](https://doi.org/10.4064/fm-36-1-143-164), *An undecidable arithmetical statement*; [Shepherdson 1951](https://doi.org/10.2307/2266389), *Inner models for set theory—Part I*


