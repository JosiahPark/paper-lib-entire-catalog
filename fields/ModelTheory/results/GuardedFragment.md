# Guarded Fragment

Area `PaperLib.ModelTheory.GuardedFragment` of DeepMind's PaperLib: 11 modules, 892 public theorems, 297 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CraigInterpolation` | 32 | Weak Craig Interpolation for the Guarded Fragment and Dependence-Free $\mathrm{LFD}$ |
| `DecomposedStructure` | 125 | Behaviors, Behavior Vectors, and Decomposed Structures for Guarded Presburger Logic |
| `Defs` | 193 | The Logic of Functional Dependence and the Guarded Fragment |
| `FiniteModel` | 64 | The Finite Model Property for $\mathrm{LFD}$ and $\mathrm{GF}$ |
| `FiniteModelPillar` | 7 | Finite Model Property for $\mathrm{LFD}$ and the Guarded Fragment |
| `FormulaEncoding` | 34 | Binary Polish Bit-Chunk Encodings for GF and LFD Formulas |
| `Interpolation` | 77 | Weak Guarded Interpolation, Craig Interpolation for $\mathrm{LFD}$, and Vocabulary Sharpness |
| `PresburgerCodec` | 50 | Binary Encoding and Satisfiability Languages for Presburger Two-Variable Logic |
| `PresburgerTwoVar` | 109 | Two-Variable Logic with Local and Global Presburger Quantifiers |
| `ScottNormalForm` | 71 | Scott Normal Form for the Guarded Fragment |
| `TypeModel` | 130 | Finite $\mathrm{LFD}$ Type Models, Tree-Like Unravelling, and Decidability |

### Weak Craig Interpolation for the Guarded Fragment and Dependence-Free $\mathrm{LFD}$

`PaperLib.ModelTheory.GuardedFragment.CraigInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/CraigInterpolation.lean) · 32 public theorems · 4 definitions · 589 lines

This module develops structural variable renaming for atomic guards (`GFGuard.rename`) and guarded-fragment formulas (`GFFormula.rename`), proves the Hoogland–Marx weak Craig interpolation theorem for self-guarded formulas of the Guarded Fragment (`GF`) under standard Lean axioms, derives weak interpolation for arbitrary guarded pairs and relational Craig interpolation for the dependence-free ($\mathrm{CRS}$) fragment of the Logic of Functional Dependence ($\mathrm{LFD}$), and establishes unconditional disjoint-vocabulary base cases and shared-vocabulary sharpness witnesses under standard Lean axioms.

**Main declarations**

- `FirstOrder.Language.GFGuard.rename`, `FirstOrder.Language.GFGuard.rename_def`, `FirstOrder.Language.GFGuard.vars_rename`, `FirstOrder.Language.GFGuard.realize_rename`: variable renaming on atomic relational guards and preservation of variable sets and satisfaction.
- `FirstOrder.Language.GFFormula.rename`, `FirstOrder.Language.GFFormula.rename_def`, `FirstOrder.Language.GFFormula.freeVars_rename`, `FirstOrder.Language.GFFormula.freeVars_rename_of_injective`, `FirstOrder.Language.GFFormula.wellGuarded_rename`, `FirstOrder.Language.GFFormula.isSelfGuarded_rename`, `FirstOrder.Language.GFFormula.relVocab_rename`, `FirstOrder.Language.GFFormula.guardVocab_rename`, `FirstOrder.Language.GFFormula.realize_rename_iff`, `FirstOrder.Language.GFFormula.entails_rename`, `FirstOrder.Language.GFFormula.entails_rename_of_injective`: structural variable renaming on $\mathrm{GF}$ formulas and invariance of well-guardedness, self-guardedness, vocabularies, satisfaction, and entailment under injective renaming.
- `FirstOrder.Language.GFFormula.hooglandMarx_weakCraigInterpolation`: the Hoogland–Marx weak Craig interpolation theorem for self-guarded $\mathrm{GF}$ formulas over infinite variable supplies, proved under standard Lean axioms via `PaperLib.ModelTheory.GuardedFragment.hooglandMarx_weakCraigInterpolation`.
- `FirstOrder.Language.GFFormula.exists_weakCraigInterpolant_of_selfGuarded_pair`, `FirstOrder.Language.LFDFormula.exists_relCraigInterpolant_of_isDepFree`: corollaries wrapping arbitrary well-guarded $\mathrm{GF}$ pairs with guards and deriving unconditional relational Craig interpolation for dependence-free $\mathrm{LFD}$ formulas over nonempty finite variable types under standard Lean axioms.
- `FirstOrder.Language.GFFormula.exists_weakCraigInterpolant_of_disjoint_relVocab`, `FirstOrder.Language.GFFormula.exists_craig_interpolant_of_disjoint_witness`, `FirstOrder.Language.GFFormula.not_exists_interpolant_without_shared_rel_witness`: unconditional disjoint-vocabulary interpolation base cases and shared-vocabulary sharpness witnesses proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves Hoogland–Marx weak Craig interpolation for self-guarded well-guarded GF formulas and derives weak Craig interpolation for arbitrary guarded formula pairs. (2 declarations; Hoogland & Marx 2002)
- *theorem, close match* — Derives unconditional relational Craig interpolation for the dependence-free (CRS) fragment of LFD from weak Craig interpolation for the Guarded Fragment. (1 declaration; Baltag & van Benthem 2021)
- *theorem, narrower than source* — Proves unconditional disjoint-vocabulary weak Craig interpolation base cases and vocabulary-sharpness separation witnesses for the Guarded Fragment. (3 declarations; Craig 1957)

**Sources**: [Hoogland & Marx 2002](https://doi.org/10.1023/a:1015154431342), *Interpolation and Definability in Guarded Fragments*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*; [Baltag & van Benthem 2021](https://doi.org/10.1007/s10992-020-09588-z), *A Simple Logic of Functional Dependence*; [Craig 1957](https://doi.org/10.2307/2963594), *Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory*


### Behaviors, Behavior Vectors, and Decomposed Structures for Guarded Presburger Logic

`PaperLib.ModelTheory.GuardedFragment.DecomposedStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/DecomposedStructure.lean) · 125 public theorems · 44 definitions · 1,194 lines

This module develops local behavior profiles, hybrid-linear behavior bases, local and global behavior vectors (`LBV` and `GBV`), linear overapproximation constraints (matching, structural consistency, and global cardinality constraints), and decomposed multigraph structures (`DStructure`) with concrete and phantom vertices for normal-form $\mathrm{GP}^2$ sentences. All results are proved under standard Lean axioms.

**Main declarations**

- `FirstOrder.PresburgerTwoVar.Behavior`, `FirstOrder.PresburgerTwoVar.FinStructure.behaviorOf`, `FirstOrder.PresburgerTwoVar.NormalFormGP2.IsConformantBehavior`, `FirstOrder.PresburgerTwoVar.NormalFormGP2.conformantBehaviors`: local behaviors and conformance.
- `FirstOrder.PresburgerTwoVar.BehaviorBasis`, `FirstOrder.PresburgerTwoVar.LBV`, `FirstOrder.PresburgerTwoVar.GBV`: hybrid-linear bases, local/global behavior vectors, validity, evaluation, sizes, and incorporation predicates.
- `FirstOrder.PresburgerTwoVar.GBV.sumCon`, `FirstOrder.PresburgerTwoVar.GBV.SatisfiesMatch`, `FirstOrder.PresburgerTwoVar.GBV.SatisfiesStructCon`, `FirstOrder.PresburgerTwoVar.GBV.SatisfiesGCC`, `FirstOrder.PresburgerTwoVar.GBV.SatisfiesOverapprox`: overapproximation constraints.
- `FirstOrder.PresburgerTwoVar.DStructure`, `FirstOrder.PresburgerTwoVar.FinStructure.RealizesGBV`, `FirstOrder.PresburgerTwoVar.DStructure.RealizesGBV`: decomposed structures and `GBV` realization.
- `FirstOrder.PresburgerTwoVar.exampleVocab`, `FirstOrder.PresburgerTwoVar.exampleNormalForm`, `FirstOrder.PresburgerTwoVar.exampleBehaviorBasis`, `FirstOrder.PresburgerTwoVar.exampleGBV`, `FirstOrder.PresburgerTwoVar.exampleDStructure`: concrete non-vacuity example.

**Literature-linked results**

- *theorem, close match* — Proves conformance of realized vertex behaviors, correspondence between base-unit local behavior vectors and conformant behaviors, edge duality in decomposed structures, and exact concrete-vertex cardinality counts for GBV realizations. (6 declarations; Lu & Tan 2024)

**Sources**: [Lu & Tan 2024](https://doi.org/10.46298/lmcs-20(3:16)2024), *On two-variable guarded fragment logic with expressive local Presburger constraints*; [Pratt-Hartmann 2006](https://doi.org/10.1093/logcom/exl034), *Complexity of the Guarded Two-variable Fragment with Counting Quantifiers*


### The Logic of Functional Dependence and the Guarded Fragment

`PaperLib.ModelTheory.GuardedFragment.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/Defs.lean) · 193 public theorems · 54 definitions · 1,458 lines

This module develops the syntax, dependence-model semantics, and compositional translation linking the Logic of Functional Dependence ($\mathrm{LFD}$) and the equality-free Guarded Fragment ($\mathrm{GF}$) of first-order logic over a first-order language $L$.

**Main declarations**

- `FirstOrder.Language.AgreeOn`, `FirstOrder.Language.agreeSet`: agreement of variable assignments $s, s' : V \to M$ on a finite set of variables $X \subseteq V$, and the finite agreement set $V^{s, s'} = \{v \in V \mid s(v) = s'(v)\}$.
- `FirstOrder.Language.LFDFormula`: syntax of $\mathrm{LFD}$ formulas with relational atoms, explicit local functional dependence atoms $D_X y$, Boolean connectives, and local existential dependence quantifiers $\mathbb{E}_X \varphi$, together with derived connectives (`bot`, `or`, `imp`, `iff`, `forallDep`, `bigAnd`, `bigOr`, `finsetAnd`, `finsetOr`, `depClique`, `mutualDep`), free variables (`LFDFormula.freeVars`), relational vocabulary (`LFDFormula.relVocab`), quantifier-free and dependence-free predicates (`LFDFormula.IsQuantifierFree`, `LFDFormula.IsDepFree`), and syntactic size (`LFDFormula.size`).
- `FirstOrder.Language.DepSpace`, `FirstOrder.Language.DepModel`: dependence models $\mathbb{M} = (M, A)$ consisting of a nonempty set $A \subseteq M^V$ of admissible assignments over an $L$-structure $M$.
- `FirstOrder.Language.LFDFormula.Realize`, `FirstOrder.Language.LFDFormula.realize_congr`: dependence-model satisfaction relation $\mathbb{M}, s \models \varphi$ and variable locality.
- `FirstOrder.Language.DepModel.ofStructure`, `FirstOrder.Language.DepModel.realize_dep_ofStructure_iff`: full-assignment dependence models $F(M) = (M, M^V)$ induced by standard structures and characterization of $D_X y$ on $F(M)$.
- `FirstOrder.Language.DepModel.IsDistinguished`, `FirstOrder.Language.DepModel.toDistinguished`, `FirstOrder.Language.DepModel.realize_toDistinguished_iff`: distinguished dependence models where distinct variables have disjoint value ranges, and the canonical distinguished lift $\mathbb{M}^d$ preserving $\mathrm{LFD}$ truth.
- `FirstOrder.Language.GFGuard`, `FirstOrder.Language.GFFormula`: atomic relational guards and guarded-fragment formulas with guarded existential quantification $\exists Y (G \land \varphi)$, free variables (`GFFormula.freeVars`), well-guardedness (`GFFormula.WellGuarded`), self-guardedness (`GFFormula.IsSelfGuarded`), standard semantics (`GFFormula.Realize`), and variable locality (`GFFormula.realize_congr`).
- `FirstOrder.Language.GFFormula.toLFD`, `FirstOrder.Language.GFFormula.toLFDHat`, `FirstOrder.Language.DepModel.toStructure`: the compositional variable-indexed translation $\tau_\rho : \mathrm{GF} \to \mathrm{LFD}$, the fixed-variable translation $\widehat{\tau} : \mathrm{GF} \to \mathrm{LFD}$, and the model transformation $G(\mathbb{M})$.
- `FirstOrder.Language.DepModel.realize_toLFD_iff_toStructure_realize`: equivalence $\mathbb{M}, s \models \tau_\rho(\varphi) \iff G(\mathbb{M}), s \circ \rho \models \varphi$ for distinguished dependence models $\mathbb{M}$ and well-guarded $\mathrm{GF}$ formulas $\varphi$.
- `FirstOrder.Language.DepModel.distinguishedOfStructure`, `FirstOrder.Language.GFFormula.realize_toStructure_distinguishedOfStructure_iff`, `FirstOrder.Language.GFFormula.realize_toLFD_distinguishedOfStructure_iff`, `FirstOrder.Language.GFFormula.isSatisfiable_iff_exists_toLFD_isSatisfiable`: the distinguished dependence model associated to a standard structure, invariance of $\mathrm{GF}$ satisfaction between $M$ and $G(\mathbb{M}_d)$, and the resulting equisatisfiability reduction between $\mathrm{GF}$ and $\mathrm{LFD}$.

**Literature-linked results**

- *theorem, close match* — Proves the LFD projection and transitivity laws for functional dependence atoms, variable locality, and the Distinguished Model Property of LFD. (5 declarations; Baltag & van Benthem 2021)
- *theorem, close match* — Proves variable locality for GF and the semantic equivalence and equisatisfiability linking GF and the dependence-free fragment of LFD via the compositional translation τ_ρ and extracted structures G(M). (6 declarations; Koudijs 2021)

**Sources**: [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*; [Baltag & van Benthem 2021](https://doi.org/10.1007/s10992-020-09588-z), *A Simple Logic of Functional Dependence*; [Koudijs 2021](https://doi.org/10.4204/eptcs.346.11), *Finite Model Property and Bisimulation for LFD*


### The Finite Model Property for $\mathrm{LFD}$ and $\mathrm{GF}$

`PaperLib.ModelTheory.GuardedFragment.FiniteModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/FiniteModel.lean) · 64 public theorems · 15 definitions · 795 lines

This module develops finite-model satisfaction predicates on canonical finite carriers `Fin n` (`n ≥ 1`) for the Logic of Functional Dependence ($\mathrm{LFD}$) and the Guarded Fragment ($\mathrm{GF}$), proves the conditional transfer of the Finite Model Property from $\mathrm{LFD}$ to $\mathrm{GF}$ via the compositional translation $\tau_\rho$ and extracted structure $G(\mathbb{M}^d)$, provides a constructive $(|V| + 1)$-bounded finite model synthesis for the $\mathbb{E}$-free fragment of $\mathrm{LFD}$, and proves hypothesis-sharpness of guarding via an unguarded strict partial order sentence without maximal elements.

**Main declarations**

- `FirstOrder.Language.Structure.ofEquiv`, `FirstOrder.Language.DepModel.mapEquiv`, `FirstOrder.Language.LFDFormula.realize_mapEquiv`, `FirstOrder.Language.GFFormula.realize_ofEquiv`: transport of first-order structures, dependence models, and $\mathrm{LFD}$ / $\mathrm{GF}$ satisfaction across type equivalences $M \simeq N$.
- `FirstOrder.Language.LFDFormula.HasFiniteModel`, `FirstOrder.Language.LFDFormula.HasFiniteModel.isSatisfiable`, `FirstOrder.Language.GFFormula.HasFiniteModel`, `FirstOrder.Language.GFFormula.HasFiniteModel.isSatisfiable`: finite-model satisfaction predicates on canonical finite carriers `Fin n` (`[NeZero n]`) and their soundness for general satisfiability.
- `FirstOrder.Language.LFDFormula.HasFiniteModelProperty`, `FirstOrder.Language.LFDFormula.HasFiniteModelProperty.exists_finite_distinguished_model`, `FirstOrder.Language.GFFormula.exists_finite_model_of_lfd_fmp`, `FirstOrder.Language.GFFormula.hasFiniteModel_of_realize_of_lfd_fmp`: the Finite Model Property predicate for $\mathrm{LFD}$ and the transfer of the Finite Model Property to $\mathrm{GF}$ via $\tau_\rho$ and $G(\mathbb{M}^d)$.
- `FirstOrder.Language.DepModel.qfCollapseModel`, `FirstOrder.Language.LFDFormula.realize_qfCollapseModel_iff`, `FirstOrder.Language.LFDFormula.exists_bounded_finite_model_of_isQuantifierFree`, `FirstOrder.Language.LFDFormula.exists_finite_model_of_isQuantifierFree`: constructive, axiom-free proof of the unconditional Finite Model Property for the $\mathbb{E}$-free fragment of $\mathrm{LFD}$ with explicit carrier bound $|M_{\mathrm{fin}}| \le |V| + 1$.
- `FirstOrder.Language.IsStrictOrderWithoutMax`, `FirstOrder.Language.strictOrderWithoutMaxSentence`, `FirstOrder.Language.realize_strictOrderWithoutMaxSentence_iff`, `FirstOrder.Language.not_isStrictOrderWithoutMax_of_finite`, `FirstOrder.Language.exists_unguarded_fo_infinite_models_only`: hypothesis-sharpness of guarding for the Finite Model Property via the unguarded first-order sentence axiomatizing a strict partial order without maximal elements.

**Literature-linked results**

- *theorem, close match* — Proves transfer of the Finite Model Property from LFD to distinguished finite LFD models and to standard finite GF models, together with the constructive (|V| + 1)-bounded finite-model collapse for quantifier-free LFD. (7 declarations; Koudijs 2021)
- *theorem, close match* — Proves sharpness of guarding for the finite model property via an unguarded first-order sentence axiomatizing a strict partial order without maximal elements, which has infinite models but no finite model. (1 declaration; Grädel 1999)

**Sources**: [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*; [Koudijs 2021](https://doi.org/10.4204/eptcs.346.11), *Finite Model Property and Bisimulation for LFD*


### Finite Model Property for $\mathrm{LFD}$ and the Guarded Fragment

`PaperLib.ModelTheory.GuardedFragment.FiniteModelPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/FiniteModelPillar.lean) · 7 public theorems · 13 definitions · 1,288 lines

This module proves the Finite Model Property for the Logic of Functional Dependence ($\mathrm{LFD}$) (Koudijs, GandALF 2021) directly under standard Lean axioms via finite iterated wreath-product covering graphs of finite $\mathrm{LFD}$ type models, derives its consequences for the Guarded Fragment ($\mathrm{GF}$) and distinguished finite $\mathrm{LFD}$ models, and records base-case, nontrivial dependence-witness, and unguarded sharpness theorems:

1. **Finite Model Property for $\mathrm{LFD}$ (`LFDFormula.lfd_hasFiniteModelProperty`)**: Every satisfiable $\mathrm{LFD}$ formula over a language $L$ and finite variable type $V$ admits a finite dependence model.
2. **Guarded-Fragment and Distinguished-Model Corollaries**:
- `FirstOrder.Language.GFFormula.gf_hasFiniteModelProperty`: every satisfiable well-guarded $\mathrm{GF}$ formula has a finite standard $L$-model.
- `FirstOrder.Language.GFFormula.gf_hasFiniteModel_of_realize`: any well-guarded $\mathrm{GF}$ formula realized in a nonempty structure in any universe $z$ has a finite standard model.
- `FirstOrder.Language.LFDFormula.exists_finite_distinguished_model_of_fmp`: every satisfiable $\mathrm{LFD}$ formula over a finite nonempty variable type admits a finite distinguished dependence model.
3. **Base Cases and Sharpness**:
- `FirstOrder.Language.LFDFormula.hasFiniteModelProperty_of_isEmpty`: unconditional Finite Model Property for $\mathrm{LFD}$ when `[IsEmpty V]`.
- `FirstOrder.Language.LFDFormula.exists_dep_finite_model_witness`: finite dependence model on `Fin 2` for an $\mathrm{LFD}$ formula with an essential dependence atom $D_{\{0\}} 1$.
- `FirstOrder.Language.exists_unguarded_fo_infinite_only_witness`: hypothesis-sharpness of guarding via an unguarded first-order sentence satisfiable on $\mathbb{N}$ with no finite nonempty model.

**Main declarations**

- `FirstOrder.Language.LFDFormula.lfd_hasFiniteModelProperty`
- `FirstOrder.Language.GFFormula.gf_hasFiniteModelProperty`
- `FirstOrder.Language.GFFormula.gf_hasFiniteModel_of_realize`
- `FirstOrder.Language.LFDFormula.exists_finite_distinguished_model_of_fmp`
- `FirstOrder.Language.LFDFormula.hasFiniteModelProperty_of_isEmpty`
- `FirstOrder.Language.LFDFormula.exists_dep_finite_model_witness`
- `FirstOrder.Language.exists_unguarded_fo_infinite_only_witness`

**Literature-linked results**

- *theorem, exact match* — Proves the Finite Model Property for the Logic of Functional Dependence (LFD) directly under standard Lean axioms via finite iterated wreath-product covering graphs of finite LFD type models. (1 declaration; Koudijs 2021)
- *theorem, exact match* — Proves the Finite Model Property for the equality-free Guarded Fragment from the LFD Finite Model Property under standard Lean axioms. (2 declarations; Grädel 1999)
- *theorem, close match* — Derives existence of finite distinguished LFD models from the LFD FMP theorem and proves unconditional empty-variable FMP, nontrivial dependence finite-model witness, and unguarded infinite-only sharpness. (4 declarations; Koudijs 2021)

**Sources**: [Koudijs 2021](https://doi.org/10.4204/eptcs.346.11), *Finite Model Property and Bisimulation for LFD*; [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*


### Binary Polish Bit-Chunk Encodings for GF and LFD Formulas

`PaperLib.ModelTheory.GuardedFragment.FormulaEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/FormulaEncoding.lean) · 34 public theorems · 9 definitions · 566 lines

Canonical injective binary encodings (`List Bool`) for formulas of the Logic of Functional Dependence (`FirstOrder.Language.LFDFormula`) and the equality-free Guarded Fragment (`FirstOrder.Language.GFFormula`) over the canonical countable purely relational signature `PaperLib.ModelTheory.GuardedFragment.GFArityLang`, built over `Computability.encodeBitChunks` and `Computability.encodeBinaryNat`, together with arbitrarily padded encodings and polynomial-time padding transformations under standard Lean axioms.

**Main declarations**

- `PaperLib.ModelTheory.GuardedFragment.GFArityLang`: canonical countable purely relational signature with empty function symbols and `ℕ`-indexed relation symbols at every arity.
- `PaperLib.ModelTheory.GuardedFragment.LFDFormula.encodeTokens`, `PaperLib.ModelTheory.GuardedFragment.LFDFormula.encodeFixed`, `PaperLib.ModelTheory.GuardedFragment.LFDFormula.encodeUnbounded`, `PaperLib.ModelTheory.GuardedFragment.LFDFormula.encodeTokens_prefix_inj`, `PaperLib.ModelTheory.GuardedFragment.LFDFormula.encodeFixed_injective`, `PaperLib.ModelTheory.GuardedFragment.LFDFormula.encodeUnbounded_injective`, `PaperLib.ModelTheory.GuardedFragment.LFDFormula.length_encodeTokens`, `PaperLib.ModelTheory.GuardedFragment.LFDFormula.le_length_encodeUnbounded`, `PaperLib.ModelTheory.GuardedFragment.LFDFormula.size_le_length_encodeFixed`: Polish bit-chunk encodings, prefix uniqueness, injectivity, and length bounds for `LFDFormula`.
- `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodeTokens`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodeFixed`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodeUnbounded`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodeUnboundedWithPad`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodePadded`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodeTokens_prefix_inj`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodeFixed_injective`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodeUnbounded_injective`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.encodePadded_injective`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.length_encodeUnbounded_add_le_encodePadded`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.pad_le_length_encodePadded`, `PaperLib.ModelTheory.GuardedFragment.GFFormula.le_length_encodeUnbounded`: Polish bit-chunk encodings, prefix uniqueness, injectivity, and padding length bounds for `GFFormula`.
- `PaperLib.ModelTheory.GuardedFragment.computableInPolyTime_encodeGFFixed_to_encodePadded`, `PaperLib.ModelTheory.GuardedFragment.computableInPolyTime_gfPadded_of_unbounded_with_pad`: polynomial-time padding transformations.

**Literature-linked results**

- *theorem, close match* — Proves injectivity and size bounds for GF and LFD binary encodings and polynomial-time computability of the arity-padded encoding transformations. (7 declarations; Marx & Venema 2007)

**Sources**: [Grädel, Kolaitis, Libkin et al. 2007](https://doi.org/10.1007/3-540-68804-8), *Finite Model Theory and Its Applications*; [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*; [Marx & Venema 2007](https://doi.org/10.1007/3-540-68804-8_7), *Local Variations on a Loose Theme: Modal Logic and Decidability*


### Weak Guarded Interpolation, Craig Interpolation for $\mathrm{LFD}$, and Vocabulary Sharpness

`PaperLib.ModelTheory.GuardedFragment.Interpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/Interpolation.lean) · 77 public theorems · 20 definitions · 1,461 lines

This module develops interpolation theory for the equality-free Guarded Fragment ($\mathrm{GF}$) and the Logic of Functional Dependence ($\mathrm{LFD}$) over a first-order language $L$.

**Main declarations**

- `FirstOrder.Language.GFFormula.guardVocab`, `FirstOrder.Language.GFFormula.guardVocab_subset_relVocab`: the set of relation symbols occurring in atomic guard positions inside a $\mathrm{GF}$ formula and its inclusion in the full relational vocabulary `GFFormula.relVocab`.
- `FirstOrder.Language.GFFormula.IsWeakCraigInterpolant`, `FirstOrder.Language.GFFormula.IsCraigInterpolant`, `FirstOrder.Language.LFDFormula.IsRelCraigInterpolant`, `FirstOrder.Language.LFDFormula.IsCraigInterpolant`: weak and full Craig interpolant predicates for $\mathrm{GF}$ and $\mathrm{LFD}$.
- `FirstOrder.Language.GFFormula.HasWeakCraigInterpolation`, `GFFormula.HasWeakCraigInterpolation.exists_universal_guard_interpolant`, `GFFormula.HasWeakCraigInterpolation.exists_craig_interpolant_of_guardVocab_subset`: the weak Craig interpolation property for the Guarded Fragment and its corollaries for universal guard vocabularies and shared guard vocabularies.
- `FirstOrder.Language.GFGuard.toLFDWith`, `FirstOrder.Language.GFFormula.toLFDWith`, `FirstOrder.Language.GFFormula.realize_toLFDWith_iff`, `FirstOrder.Language.LFDFormula.exists_craig_interpolant_of_guarded_encoding`: the expanded-signature compositional translation $\widehat{\tau}_\rho$, its semantic equivalence on canonical expansions of distinguished dependence models, and the general guard-eliminating transfer principle from weak $\mathrm{GF}$ interpolation to $\mathrm{LFD}$ Craig interpolation.
- `FirstOrder.Language.WithAdmGuardRel`, `FirstOrder.Language.withAdmGuard`, `FirstOrder.Language.LFDFormula.toGFAdm`, `FirstOrder.Language.LFDFormula.exists_craig_interpolant_of_isDepFree`: the admissibility-guard language expansion $\widehat{L}_{\mathrm{adm}}$, the $A$-guarded encoding of dependence-free $\mathrm{LFD}$ formulas, and Craig interpolation for the dependence-free ($\mathrm{CRS}$) fragment of $\mathrm{LFD}$.
- `FirstOrder.Language.GFFormula.realize_comp_iff_of_surjective`, `FirstOrder.Language.GFFormula.exists_craig_interpolant_of_disjoint_relVocab`, `FirstOrder.Language.LFDFormula.exists_craig_interpolant_of_disjoint_relVocab`: surjective strong-pullback invariance and unconditional Boolean Craig interpolation for $\mathrm{GF}$ and dependence-free $\mathrm{LFD}$ formulas with disjoint relational vocabularies via direct-product amalgamation.
- `FirstOrder.Language.GFFormula.not_exists_interpolant_of_notMem_relVocab`, `FirstOrder.Language.GFFormula.not_exists_interpolant_without_shared_rel`, `FirstOrder.Language.LFDFormula.not_exists_interpolant_of_notMem_relVocab`, `FirstOrder.Language.LFDFormula.not_exists_interpolant_without_shared_rel`: sharpness of the shared-vocabulary condition in $\mathrm{GF}$ and $\mathrm{LFD}$.

**Literature-linked results**

- *theorem, close match* — Proves that weak Craig interpolation for GF yields full Craig interpolation under shared guard vocabularies, transfers via admissibility-guard encoding to Craig interpolation for the dependence-free fragment of LFD, and establishes disjoint-vocabulary interpolation and vocabulary sharpness. (8 declarations; Hoogland & Marx 2002)

**Sources**: [Hoogland & Marx 2002](https://doi.org/10.1023/a:1015154431342), *Interpolation and Definability in Guarded Fragments*; [Baltag & van Benthem 2021](https://doi.org/10.1007/s10992-020-09588-z), *A Simple Logic of Functional Dependence*


### Binary Encoding and Satisfiability Languages for Presburger Two-Variable Logic

`PaperLib.ModelTheory.GuardedFragment.PresburgerCodec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/PresburgerCodec.lean) · 50 public theorems · 25 definitions · 788 lines

This module defines a self-delimiting, prefix-free binary encoding of two-variable Presburger logic instances (`FirstOrder.PresburgerTwoVar.Pres2Instance`) into `List Bool`, its constructive left-inverse decoder, a computability-based decidability predicate on `Pres2Instance` languages, and the canonical finite and asymmetric finite satisfiability decision languages for $\mathrm{GandLP}^2$, $\mathrm{GP}^2$, $\mathrm{OutP}^2$, and $\mathrm{OutGandLP}^2$, together with fragment inclusion lemmas and positive and negative non-vacuity witnesses. All results are proved under standard Lean axioms.

**Main declarations**

- `FirstOrder.PresburgerTwoVar.Pres2Instance`: dependent pair `Σ V : RelVocab, Pres2Formula V`.
- `FirstOrder.PresburgerTwoVar.encodePres2Instance`, `FirstOrder.PresburgerTwoVar.decodePres2Instance`: self-delimiting binary encoder and constructive left-inverse decoder (`decodePres2Instance_encode`, `encodePres2Instance_injective`, `encodePres2Instance_nonempty`).
- `FirstOrder.PresburgerTwoVar.IsDecidablePres2Language`: decidability predicate on sets of `Pres2Instance`, with `isDecidablePres2Language_of_computable_decider` and `isDecidablePres2Language_empty`.
- `FirstOrder.PresburgerTwoVar.gandLP2SatSet`, `FirstOrder.PresburgerTwoVar.gandLP2AsymSatSet`, `FirstOrder.PresburgerTwoVar.gp2SatSet`, `FirstOrder.PresburgerTwoVar.outP2SatSet`, `FirstOrder.PresburgerTwoVar.outGandLP2SatSet`: canonical finite and asymmetric satisfiability decision languages, fragment inclusions, and positive/negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves exact encoder-decoder roundtrip invertibility, injectivity, decidability reduction via computable Boolean deciders, and syntactic fragment inclusions among the finite satisfiability languages. (7 declarations; Lu & Tan 2024)

**Sources**: [Lu & Tan 2024](https://doi.org/10.46298/lmcs-20(3:16)2024), *On two-variable guarded fragment logic with expressive local Presburger constraints*; [Pratt-Hartmann 2006](https://doi.org/10.1093/logcom/exl034), *Complexity of the Guarded Two-variable Fragment with Counting Quantifiers*


### Two-Variable Logic with Local and Global Presburger Quantifiers

`PaperLib.ModelTheory.GuardedFragment.PresburgerTwoVar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/PresburgerTwoVar.lean) · 109 public theorems · 70 definitions · 1,465 lines

This module develops finite loopless relational structures over unary-binary vocabularies, 1-types and 2-types with duality and asymmetry, two-variable logic extended with local and global Presburger quantifiers ($\mathrm{GandLP}^2$, $\mathrm{GP}^2$, $\mathrm{OutP}^2$, $\mathrm{OutGandLP}^2$), global cardinality constraints ($\mathrm{GCC}$), and normal-form $\mathrm{GP}^2$ sentences together with type-conformance and isomorphism-invariance lemmas.

**Main declarations**

- `FirstOrder.PresburgerTwoVar.RelVocab`, `FirstOrder.PresburgerTwoVar.RelVocab.coloredGraph`, `FirstOrder.PresburgerTwoVar.RelVocab.toLanguage`: finite unary-binary relational vocabularies and their induced first-order languages.
- `FirstOrder.PresburgerTwoVar.FinStructure`, `FirstOrder.PresburgerTwoVar.FinStructure.toFirstOrderStructure`, `FirstOrder.PresburgerTwoVar.FinStructure.mapEquiv`: finite loopless structures, canonical first-order structures, and transport along bijections.
- `FirstOrder.PresburgerTwoVar.OneType`, `FirstOrder.PresburgerTwoVar.TwoType`, `FirstOrder.PresburgerTwoVar.TwoType.null`, `FirstOrder.PresburgerTwoVar.TwoType.dual`, `FirstOrder.PresburgerTwoVar.TwoType.IsNonNull`, `FirstOrder.PresburgerTwoVar.TwoType.IsAsymmetric`, `FirstOrder.PresburgerTwoVar.TwoType.IsOutgoing`, `FirstOrder.PresburgerTwoVar.FinStructure.oneTypeOf`, `FirstOrder.PresburgerTwoVar.FinStructure.twoTypeOf`, `FirstOrder.PresburgerTwoVar.FinStructure.IsAsymmetric`: 1-types, 2-types, duality, asymmetry, and outgoing 2-types.
- `FirstOrder.PresburgerTwoVar.ArithCmp`, `FirstOrder.PresburgerTwoVar.Var2`, `FirstOrder.PresburgerTwoVar.GuardDir`, `FirstOrder.PresburgerTwoVar.BinGuard`, `FirstOrder.PresburgerTwoVar.Pres2Formula`: two-variable Presburger syntax, derived connectives, free variables, fragments (`IsQuantifierFree`, `IsGandLP2`, `IsGP2`, `IsOutP2`, `IsOutGandLP2`), computable semantics (`evalBool`, `Satisfies`, `SatisfiesAt`, `SatisfiesSentence`), finite/asymmetric models and spectra, isomorphism invariance (`evalBool_mapEquiv`, `satisfies_mapEquiv`), and free-variable locality (`evalBool_congr_freeVars`).
- `FirstOrder.PresburgerTwoVar.AtomicGCC`, `FirstOrder.PresburgerTwoVar.GCC`, `FirstOrder.PresburgerTwoVar.NormalFormGP2`, `FirstOrder.PresburgerTwoVar.OneType.evalQF`, `FirstOrder.PresburgerTwoVar.TwoType.evalQF`, `FirstOrder.PresburgerTwoVar.NormalFormGP2.IsConformantOneType`, `FirstOrder.PresburgerTwoVar.NormalFormGP2.IsConformantTwoType`: global cardinality constraints, normal-form $\mathrm{GP}^2$ sentences, quantifier-free evaluation on 1-types and 2-types, conformant type sets, and a concrete non-vacuity witness.

**Literature-linked results**

- *theorem, close match* — Proves fragment inclusions among Presburger two-variable fragments, isomorphism invariance and free-variable locality of semantics, agreement of quantifier-free evaluation with 1-types and 2-types, and type conformance in models of normal-form GP^2 sentences. (9 declarations; Lu & Tan 2024)

**Sources**: [Lu & Tan 2024](https://doi.org/10.46298/lmcs-20(3:16)2024), *On two-variable guarded fragment logic with expressive local Presburger constraints*; [Grädel, Otto & Rosen 2002](https://doi.org/10.1109/lics.1997.614957), *Two-variable logic with counting is decidable*; [Pratt-Hartmann 2005](https://doi.org/10.1007/s10849-005-5791-1), *Complexity of the Two-Variable Fragment with Counting Quantifiers*


### Scott Normal Form for the Guarded Fragment

`PaperLib.ModelTheory.GuardedFragment.ScottNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/ScottNormalForm.lean) · 71 public theorems · 14 definitions · 1,084 lines

This module develops the syntactic size (`gfSize`), quantifier depth (`gfQuantDepth`), and Scott normal form predicate (`IsScottNormalForm`) for formulas of the equality-free Guarded Fragment ($\mathrm{GF}$), along with a constructive, variable-preserving Tseitin flattening translation `GFFormula.toScottNormalForm` into the relation-expanded language `GFFormula.snfLang L`.

**Main declarations**

- `FirstOrder.Language.GFFormula.gfSize`: AST size of a $\mathrm{GF}$ formula (counting atomic guards inside $\exists Y\,(G \land \varphi)$), with `_def`, per-constructor `@[simp, grind =]` lemmas, and positivity (`gfSize_pos`).
- `FirstOrder.Language.GFFormula.gfQuantDepth`, `FirstOrder.Language.GFFormula.IsScottNormalForm`: quantifier nesting depth of a $\mathrm{GF}$ formula and the Scott normal form predicate $\mathrm{qd}(\varphi) \le 2$.
- `FirstOrder.Language.GFFormula.snfLang`: relation-only language expansion adding fresh Tseitin relation symbols `ULift.{v} ℕ` while preserving function symbols and language universes.
- `FirstOrder.Language.GFFormula.mapRel`: relational signature morphism lifting on $\mathrm{GF}$ formulas, preserving satisfaction (`realize_mapRel`), `WellGuarded`, `freeVars`, `maxGuardCard`, `gfSize`, and `gfQuantDepth`.
- `FirstOrder.Language.GFFormula.gfBigAnd`: finite list conjunction over $\mathrm{GF}$ formulas, with satisfaction, well-guardedness, free-variable, quantifier-depth, guard-width, and size lemmas.
- `FirstOrder.Language.GFFormula.snfStep`, `FirstOrder.Language.GFFormula.toScottNormalForm`: constructive Tseitin normal-form translation preserving variables and guard width, yielding a well-guarded formula of quantifier depth $\le 2$ and linear size $\le 9 \cdot \mathrm{gfSize}(\varphi)$ that is equisatisfiable with the original well-guarded formula (`isSatisfiable_iff_toScottNormalForm_isSatisfiable`).
- `FirstOrder.Language.GFFormula.exists_scottNormalForm_witness_depth_three`: non-vacuity witness on a nested depth-$3$ well-guarded formula whose translation has quantifier depth $\le 2$ and preserves well-guardedness and satisfiability.

**Literature-linked results**

- *theorem, exact match* — Proves that toScottNormalForm preserves well-guardedness, free variables, and maximum guard width, outputs a Scott-normal-form formula with linear size bound (≤ 9 · gfSize φ), and is equisatisfiable with φ on standard structures. (7 declarations; Grädel 1999)

**Sources**: [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*; [Grädel, Kolaitis & Vardi 1997](https://doi.org/10.2307/421196), *On the Decision Problem for Two-Variable First-Order Logic*


### Finite $\mathrm{LFD}$ Type Models, Tree-Like Unravelling, and Decidability

`PaperLib.ModelTheory.GuardedFragment.TypeModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/GuardedFragment/TypeModel.lean) · 130 public theorems · 29 definitions · 1,471 lines

This module develops the theory of finite $\mathrm{LFD}$ types, type models (quasi-models), the constructive tree-like path unravelling operation $R(\mathfrak{M})$ (via the Path Agreement Lemma and Truth Lemma), and effective decidability of $\mathrm{LFD}$ satisfiability via finite type-model pruning.

**Main declarations**

- `FirstOrder.Language.LFDFormula.negNorm`, `FirstOrder.Language.LFDFormula.subformulas`, `FirstOrder.Language.LFDFormula.allDepAtoms`, `FirstOrder.Language.LFDFormula.closure`: single-negation normalization ${\sim}\varphi$, subformulas, dependence atoms $D_X y$ and their negations, and the finite single-negation closure $\mathrm{Cl}(\psi)$ of an $\mathrm{LFD}$ formula $\psi$.
- `FirstOrder.Language.depClosure`, `FirstOrder.Language.IsLFDType`, `FirstOrder.Language.DepModel.typeOf`, `FirstOrder.Language.DepModel.isLFDType_typeOf`: type-level dependence closure $D_X^\Delta = \{u \in V \mid D_X u \in \Delta\}$, axiomatic $\mathrm{LFD}$-types $\Delta \subseteq \mathrm{Cl}(\psi)$, and semantic types $\mathrm{tp}_\psi(\mathbb{M}, s)$ realized at admissible assignments in a dependence model.
- `FirstOrder.Language.lfdTypeEquiv`, `FirstOrder.Language.IsLFDTypeModel`, `FirstOrder.Language.IsLiteralLFDTypeModel`, `FirstOrder.Language.DepModel.typeModelOf`, `FirstOrder.Language.DepModel.isLFDTypeModel_typeModelOf`: $X$-equivalence $\Delta \sim_X \Delta'$ on formulas with free variables in $X$, $\mathrm{LFD}$ type models $\mathfrak{M}$ satisfying existential witnessing and dependence-closed universality, and the canonical type model induced by any dependence model.
- `FirstOrder.Language.RawPath`, `FirstOrder.Language.UnravelPath`, `FirstOrder.Language.UnravelCarrier`, `FirstOrder.Language.pathAssign`, `FirstOrder.Language.unravelStructure`, `FirstOrder.Language.unravelDepModel`: valid type paths in $\mathfrak{M}$, the unravelled carrier, path assignments $s_\pi$ defined via global $D_\emptyset$-anchors and last-reset path prefixes, and the unravelled dependence model $R(\mathfrak{M})$.
- `FirstOrder.Language.unravel_path_agreement`, `FirstOrder.Language.unravelDepModel_realize_iff`, `FirstOrder.Language.IsLFDTypeModel.exists_depModel_realize`, `FirstOrder.Language.LFDFormula.isSatisfiable_iff_exists_isLFDTypeModel`: the Path Agreement Lemma, the Truth Lemma $R(\mathfrak{M}), s_\pi \models \varphi \iff \varphi \in \mathrm{last}(\pi)$ for $\varphi \in \mathrm{Cl}(\psi)$, the Unravelling Theorem, and completeness of $\mathrm{LFD}$ satisfiability with respect to finite $\mathrm{LFD}$ type models.
- `FirstOrder.Language.allLFDTypes`, `FirstOrder.Language.IsWitnessedIn`, `FirstOrder.Language.pruneTypes`, `FirstOrder.Language.LFDFormula.decidableIsSatisfiable`, `FirstOrder.Language.LFDFormula.decideSat`: the finite space $\mathcal{T}(\psi)$ of $\mathrm{LFD}$-types, the monotone witness-pruning operator $\Phi$, and constructive decidability of $\mathrm{LFD}$ satisfiability.

**Literature-linked results**

- *theorem, exact match* — Proves semantic type-model extraction, the Path Agreement Lemma, distinguishedness and the Truth Lemma for unravelled LFD type models, the Unravelling Theorem, completeness of LFD satisfiability with respect to finite type models, monotonicity of pruning, and soundness/completeness of the effective satisfiability decider. (9 declarations; Baltag & van Benthem 2021)

**Sources**: [Baltag & van Benthem 2021](https://doi.org/10.1007/s10992-020-09588-z), *A Simple Logic of Functional Dependence*; [Koudijs 2021](https://doi.org/10.4204/eptcs.346.11), *Finite Model Property and Bisimulation for LFD*


