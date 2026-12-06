# Context Free

Area `PaperLib.Computability.ContextFree` of DeepMind's PaperLib: 10 modules, 499 public theorems, 175 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 51 | Nonterminal Languages, Normal-Form Predicates, Parse Trees, and Pumping |
| `Closure` | 44 | Closure Properties of Context-Free and Co-Context-Free Languages |
| `Dyck` | 93 | The Restricted Dyck Monoid and Context-Freeness of the Dyck Language |
| `GreibachNormalForm` | 21 | Greibach Normal Form and Strict Chomsky Normal Form |
| `GroupLanguage` | 29 | Group Languages and Anisimov's Inclusion Theorem |
| `LinearGrammar` | 57 | Linear and Regular Context-Free Grammars |
| `NormalForm` | 12 | Weak Chomsky Normal Form, Nonterminal Shrinking, and Reduced Grammars |
| `TransitionDiagram` | 47 | Labeled Transition Diagrams, Path-Cycle Decomposition, and Kleene Walk Families |
| `Weighted` | 63 | Weighted and Probabilistic Context-Free Grammars, Skeletal Projections, and Tree Series |
| `WordProblem` | 82 | Word and Co-Word Problems of Monoids, Inverse Monoids, and Groups |

### Nonterminal Languages, Normal-Form Predicates, Parse Trees, and Pumping

`PaperLib.Computability.ContextFree.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/Basic.lean) · 51 public theorems · 26 definitions · 937 lines

Structural theory for context-free grammars (`ContextFreeGrammar`) on top of Mathlib:

- Nonterminal state languages (`ContextFreeGrammar.languageAt`), essentiality, reachability, and reducedness (`ContextFreeGrammar.IsEssentialAt`, `ContextFreeGrammar.IsEssential`, `ContextFreeGrammar.IsReachable`, `ContextFreeGrammar.IsReduced`, `ContextFreeGrammar.IsReduced.exists_context_derives`), and weak/strict Chomsky normal form predicates (`ContextFreeGrammar.IsWeakCNF`, `ContextFreeGrammar.IsCNF`).
- Mutual inductive parse trees and forests (`ContextFreeGrammar.ParseTree`, `ContextFreeGrammar.Forest`), equivalence with `ContextFreeGrammar.Derives`, yield-length height bounds (`ContextFreeGrammar.ParseTree.yield_length_le`, `ContextFreeGrammar.Forest.yield_length_le`), minimal-counterexample pumping decomposition (`ContextFreeGrammar.exists_minimal_pumping_decomp`), and Bar-Hillel–Perles–Shamir's pumping lemma (`ContextFreeGrammar.pumping_lemma`), illustrated on concrete grammars (`sampleCNFGrammar`, `unreducedUnitGrammar`).

**Main declarations**

- `ContextFreeGrammar.languageAt`, `ContextFreeGrammar.IsEssentialAt`, `ContextFreeGrammar.IsEssential`, `ContextFreeGrammar.IsReachable`, `ContextFreeGrammar.IsReduced`, `ContextFreeGrammar.IsReduced.exists_context_derives`, `ContextFreeGrammar.IsWeakCNF`, `ContextFreeGrammar.IsCNF`, `ContextFreeGrammar.IsCNF.isWeakCNF`, `ContextFreeGrammar.IsCNF.nil_notMem_languageAt`, `ContextFreeGrammar.mem_languageAt_weakCNF_iff`.
- `ContextFreeGrammar.ParseTree`, `ContextFreeGrammar.Forest`, `ContextFreeGrammar.derives_singleton_iff_nonempty_parseTree`, `ContextFreeGrammar.derives_iff_nonempty_forest`, `ContextFreeGrammar.ParseTree.yield_length_le`, `ContextFreeGrammar.Forest.yield_length_le`, `ContextFreeGrammar.exists_minimal_pumping_decomp`, `ContextFreeGrammar.pumping_lemma`.
- `ContextFreeGrammar.sampleCNFGrammar`, `ContextFreeGrammar.unreducedUnitGrammar`: concrete strict-CNF reduced and non-reduced unit-rule witnesses.

**Literature-linked results**

- *theorem, close match* — Essential and reachable nonterminals, reduced context-free grammars, derivation parse trees with binary height-yield bounds, and the Bar-Hillel–Perles–Shamir uvwxy pumping lemma. (6 declarations; Bar-Hillel, Perles & Shamir 1961)
- *theorem, close match* — Weak and strict Chomsky normal form predicates for context-free grammars and empty-word exclusion for strict CNF nonterminals. (3 declarations; Chomsky 1959)

**Sources**: [Bar-Hillel, Perles & Shamir 1961](https://zbmath.org/0106.34501), *On formal properties of simple phrase structure grammars*; [Chomsky 1959](https://doi.org/10.1016/s0019-9958(59)90362-6), *On certain formal properties of grammars*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*


### Closure Properties of Context-Free and Co-Context-Free Languages

`PaperLib.Computability.ContextFree.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/Closure.lean) · 44 public theorems · 17 definitions · 1,376 lines

This module establishes the closure theory of context-free languages (`Language.IsContextFree`) and co-context-free languages (`Language.IsCoContextFree`) over arbitrary and finite alphabets: derivation splitting across concatenations, Kleene algebra and homomorphic-image closure, closure under post-first-delimiter word maps (`List.mapAfterFirstNone`), right-linear context-free grammars for regular languages over finite alphabets, the Bar-Hillel–Perles–Shamir intersection theorem over arbitrary alphabets, inverse-homomorphism closure over finite domain alphabets, and balanced-word non-vacuity witnesses.

**Main declarations**

- `ContextFreeGrammar.derives_append_iff_map_terminal`, `ContextFreeGrammar.derives_cons_iff_map_terminal`: splitting of terminal derivations.
- `Language.IsContextFree.zero`, `Language.IsContextFree.bot`, `Language.IsContextFree.one`, `Language.isContextFree_singleton`, `Language.IsContextFree.add`, `Language.IsContextFree.sup`, `Language.IsContextFree.mul`, `Language.IsContextFree.kstar`: basic languages and Kleene closure.
- `Language.IsContextFree.image_flatMap`, `Language.IsContextFree.map`: free-monoid homomorphic and letterwise image closure.
- `List.mapAfterFirstNone`, `List.mapAfterFirstNone_involutive`, `Language.IsContextFree.image_mapAfterFirstNone`, `Language.isContextFree_image_mapAfterFirstNone_iff`: post-first-delimiter word map and closure.
- `Language.IsRegular.isContextFree`, `Language.IsContextFree.inf_isRegular`, `Language.IsRegular.inf_isContextFree`: regular inclusion and Bar-Hillel intersection.
- `Language.IsContextFree.preimage_flatMap`: inverse-homomorphism closure over finite alphabets.
- `Language.IsCoContextFree`, `Language.IsRegular.isCoContextFree`, `Language.IsCoContextFree.inf`, `Language.IsCoContextFree.add_isRegular`, `Language.IsCoContextFree.sup_isRegular`, `Language.isCoContextFree_image_mapAfterFirstNone_iff`, `Language.IsCoContextFree.preimage_flatMap`: co-context-free languages and closure API.

**Literature-linked results**

- *theorem, close match* — Closure of context-free languages under union, concatenation, Kleene star, free-monoid homomorphisms, regular inclusion, and intersection with regular languages (Bar-Hillel triple-product construction). (11 declarations; Bar-Hillel, Perles & Shamir 1961)
- *theorem, close match* — Co-context-free languages and closure of context-free and co-context-free languages under inverse free-monoid homomorphisms, regular union/intersection, and letterwise maps applied after the first delimiter symbol. (9 declarations; Holt, Rees, Röver & Thomas 2005)

**Sources**: [Bar-Hillel, Perles & Shamir 1961](https://zbmath.org/0106.34501), *On formal properties of simple phrase structure grammars*; [Holt, Rees, Röver & Thomas 2005](https://doi.org/10.1112/s002461070500654x), *Groups with context-free co-word problem*; [Berstel 1979](https://doi.org/10.1007/978-3-663-09367-1), *Transductions and Context-Free Languages*


### The Restricted Dyck Monoid and Context-Freeness of the Dyck Language

`PaperLib.Computability.ContextFree.Dyck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/Dyck.lean) · 93 public theorems · 26 definitions · 1,185 lines

This module develops the restricted Dyck monoid `RestrictedDyckMonoid α` over an arbitrary alphabet `α`, its van der Waerden stack reduction and decidable word problem, algebraic non-cancellation and bracket-splitting lemmas, the bracket-swap reversal anti-involution, and the context-free grammar characterizing the Dyck language `RestrictedDyckMonoid.dyckLanguage α`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `RestrictedDyckMonoid.rels`, `RestrictedDyckMonoid`: the restricted Dyck monoid presented on `α ⊕ α` modulo `openGen a * closeGen a = 1` for every `a : α`.
- `RestrictedDyckMonoid.mk`, `RestrictedDyckMonoid.of`, `RestrictedDyckMonoid.openGen`, `RestrictedDyckMonoid.closeGen`, `RestrictedDyckMonoid.evalWord`, `RestrictedDyckMonoid.lift`, `RestrictedDyckMonoid.dyckLanguage`: generator maps, word evaluation, universal property, and the restricted Dyck language.
- `RestrictedDyckMonoid.reduceStep`, `RestrictedDyckMonoid.reduceWord`, `RestrictedDyckMonoid.reduceHom`, `RestrictedDyckMonoid.reduce`, `RestrictedDyckMonoid.IsReducedWord`: van der Waerden stack reduction and reduced words.
- `RestrictedDyckMonoid.revWord`, `RestrictedDyckMonoid.toMulOppositeHom`, `RestrictedDyckMonoid.rev`, `RestrictedDyckMonoid.toMulOppositeEquiv`: bracket-swap reversal anti-involution.
- `RestrictedDyckMonoid.dyckCFG`: single-nonterminal context-free grammar for `dyckLanguage α` over `[Fintype α]`.

**Main results**

- **Normal forms and decidable word problem**: `RestrictedDyckMonoid.eq_iff_reduce_eq`, `RestrictedDyckMonoid.evalWord_eq_iff_reduceWord_eq`, `RestrictedDyckMonoid.isReducedWord_iff_reduceWord_eq`, `RestrictedDyckMonoid.eq_of_evalWord_eq_of_isReducedWord`, `RestrictedDyckMonoid.instDecidableEq`, `RestrictedDyckMonoid.instDecidablePredDyckLanguage`.
- **Non-cancellation and Dyck-word factorization**: `RestrictedDyckMonoid.openGen_injective`, `RestrictedDyckMonoid.closeGen_injective`, `RestrictedDyckMonoid.closeGen_mul_ne_one`, `RestrictedDyckMonoid.mul_openGen_ne_one`, `RestrictedDyckMonoid.exists_split_of_openGen_mul_evalWord_eq_one`, `RestrictedDyckMonoid.exists_split_of_evalWord_cons_eq_one`.
- **Conjugation-cancellation law**: `RestrictedDyckMonoid.eq_right_of_rev_mul_mul_eq_one`.
- **Context-freeness**: `RestrictedDyckMonoid.language_dyckCFG`, `RestrictedDyckMonoid.isContextFree_dyckLanguage`, together with positive and negative witnesses on `Unit` and `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Restricted (one-sided) Dyck monoids and Dyck languages over arbitrary alphabets, bracket-splitting factorization, and context-freeness via the single-nonterminal Dyck grammar over finite alphabets. (3 declarations; Chomsky & Schützenberger 1963)
- *theorem, close match* — Stack-reduction normal forms, decidability of the word problem and Dyck language membership, and the bracket-swap reversal anti-involution on the restricted Dyck monoid. (4 declarations; Berstel 1979)

**Sources**: [Chomsky & Schützenberger 1963](https://doi.org/10.1016/s0049-237x(08)72023-8), *The algebraic theory of context-free languages*; [Berstel 1979](https://doi.org/10.1007/978-3-663-09367-1), *Transductions and Context-Free Languages*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*


### Greibach Normal Form and Strict Chomsky Normal Form

`PaperLib.Computability.ContextFree.GreibachNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/GreibachNormalForm.lean) · 21 public theorems · 19 definitions · 1,175 lines

Definitions and existence theorems for Greibach normal form (`IsGreibachNormalForm`), Greibach 2-normal form (`IsGreibachTwoNormalForm`), and strict Chomsky normal form (`IsCNF`) for empty-word-free context-free languages. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ContextFreeGrammar.IsGreibachNormalForm`: predicate characterizing grammars whose productions have shape `A → a B₁ … Bₖ` (`k ≥ 0`).
- `ContextFreeGrammar.IsGreibachTwoNormalForm`: predicate characterizing grammars whose productions have shape `A → a`, `A → a B`, or `A → a B C`.
- `ContextFreeGrammar.sampleGNFGrammar`: concrete 2-nonterminal Greibach 2-normal form grammar generating `{ falseⁿ trueⁿ | n ≥ 1 }`.

**Main results**

- `ContextFreeGrammar.IsGreibachTwoNormalForm.isGreibachNormalForm`, `ContextFreeGrammar.IsGreibachNormalForm.nil_notMem_languageAt`, `ContextFreeGrammar.IsGreibachNormalForm.nil_notMem_language`, `ContextFreeGrammar.shrinkNT_isGreibachNormalForm`: structural properties of Greibach normal form and Greibach 2-normal form grammars.
- `ContextFreeGrammar.exists_isCNF_of_isWeakCNF`, `Language.IsContextFree.exists_CNF_fintype`, `Language.IsContextFree.exists_CNF`: elimination of empty productions from weak Chomsky normal form grammars when `[] ∉ L`.
- `ContextFreeGrammar.exists_isGreibachTwoNormalForm_of_isCNF`, `Language.IsContextFree.exists_greibachTwoNormalForm_fintype`, `Language.IsContextFree.exists_greibachNormalForm_fintype`, `Language.IsContextFree.exists_greibachNormalForm`: left-corner transformation (Rosenkrantz / Blum–Koch) converting any strict CNF grammar into an equivalent Greibach 2-normal form grammar with finite nonterminals, yielding Greibach 2-normal form and Greibach normal form for all empty-word-free context-free languages.
- `Language.not_exists_greibachNormalForm_of_nil_mem`, `Language.exists_isContextFree_not_greibachNormalForm`, `ContextFreeGrammar.sampleGNFGrammar_isGreibachTwoNormalForm`, `ContextFreeGrammar.sampleGNFGrammar_mem`, `ContextFreeGrammar.sampleGNFGrammar_nil_notMem`: sharpness and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Greibach normal form and Greibach 2-normal form existence for every context-free language excluding the empty word. (6 declarations; Greibach 1965)
- *theorem, close match* — Left-corner transformation converting any strict Chomsky normal form grammar directly into an equivalent Greibach 2-normal form grammar with finite nonterminals. (1 declaration; Blum & Koch 1999)
- *theorem, close match* — Elimination of empty productions to obtain strict Chomsky normal form grammars for empty-word-free context-free languages. (3 declarations; Chomsky 1959)

**Sources**: [Greibach 1965](https://doi.org/10.1145/321250.321254), *A new normal-form theorem for context-free phrase structure grammars*; [Blum & Koch 1999](https://doi.org/10.1006/inco.1998.2772), *Greibach normal form transformation revisited*; [Chomsky 1959](https://doi.org/10.1016/s0019-9958(59)90362-6), *On certain formal properties of grammars*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*


### Group Languages and Anisimov's Inclusion Theorem

`PaperLib.Computability.ContextFree.GroupLanguage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/GroupLanguage.lean) · 29 public theorems · 14 definitions · 612 lines

This module develops group languages over monoids and symmetric generating alphabets, regularity of finite-group languages, the connection to decidable word problems, and A. V. Anisimov's characterization theorem reducing the inclusion `g.language ≤ Language.groupLanguage val` for a reduced context-free grammar `g` to membership on a finite-height bounded test language `g.anisimovW1 inv p q`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Language.groupLanguage`, `Language.wordInv`, `Language.IsSymmVal`: the kernel language of words evaluating to `1`, word reversal paired with an alphabet involution `inv`, and symmetric group valuations (`val a * val (inv a) = 1`).
- `PresentedGroup.symmRels`: symmetric inverse generator relations on `X ⊕ X`.
- `Language.decidablePredGroupLanguage`, `Language.decidableEqOfSurjectiveGroupLanguage`, `Language.groupLanguageDFA`: decidable membership, induced decidable equality, and the deterministic finite automaton on state space `G` recognizing `Language.groupLanguage val`.
- `ContextFreeGrammar.anisimovOmega1`, `ContextFreeGrammar.anisimovOmega2`, `ContextFreeGrammar.anisimovW1`: bounded-length and pump-conjugate test languages for Anisimov's inclusion criterion.
- `Language.parityVal`, `Language.evenBoolVal`, `Language.evenPairGrammar`, `Language.freeGroupFin2Val`: concrete valuations and context-free grammars on `Multiplicative (ZMod 2)` and `FreeGroup (Fin 2)`.

**Main results**

- `Language.nil_mem_groupLanguage`, `Language.append_mem_groupLanguage`, `Language.wordInv_wordInv`, `Language.IsSymmVal.val_inv`, `Language.IsSymmVal.inv_mul_val`, `Language.IsSymmVal.prod_wordInv`, `Language.IsSymmVal.wordInv_mem_groupLanguage`, `PresentedGroup.isSymmVal_of`: closure and anti-homomorphic inversion laws for group languages and symmetric presentations.
- `Language.accepts_groupLanguageDFA`, `Language.isRegular_groupLanguage`: exact acceptance of `Language.groupLanguageDFA val` and regularity of `Language.groupLanguage val` for finite `G`.
- `ContextFreeGrammar.derives_pump_word`, `ContextFreeGrammar.subset_groupLanguage_iff_anisimovW1`: Anisimov's characterization of `g.language ≤ Language.groupLanguage val` via bounded derivations and pump-conjugates.
- `Language.witness_finiteGroup_sampleCNFGrammar`, `Language.witness_evenPairGrammar_subset_groupLanguage`, `Language.witness_freeGroup_fin2_notMem`: positive and negative witnesses on `Multiplicative (ZMod 2)` (with `sampleCNFGrammar` and `evenPairGrammar`) and `FreeGroup (Fin 2)`.

**Sources**: [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; Lyndon & Schupp 1977, *Combinatorial Group Theory*


### Linear and Regular Context-Free Grammars

`PaperLib.Computability.ContextFree.LinearGrammar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/LinearGrammar.lean) · 57 public theorems · 14 definitions · 1,468 lines

Structural theory of right-linear, left-linear, strict linear, and general linear context-free grammars (`ContextFreeGrammar`) over arbitrary alphabets `T : Type*`:

- Rule-level predicates (`ContextFreeRule.IsRightLinear`, `ContextFreeRule.IsLeftLinear`, `ContextFreeRule.IsLinear`), reversal symmetries, and hierarchy implications.
- Grammar-level predicates (`ContextFreeGrammar.IsRightRegular`, `ContextFreeGrammar.IsLeftRegular`, `ContextFreeGrammar.IsStrictLinear`, `ContextFreeGrammar.IsLinear`), empty-word exclusion for strict linear and regular grammars, reversal dualities, and preservation under `ContextFreeGrammar.shrinkNT`.
- Language-level linearity (`Language.IsLinear`), closure under reversal, inclusion in context-free languages, strict linear normal form for `[]`-free linear languages (`ContextFreeGrammar.exists_isStrictLinear_of_isLinear`, `Language.isLinear_and_nil_notMem_iff_exists_isStrictLinear`), and full equivalence between `[]`-free regular languages and right- or left-regular grammars over finite alphabets (`ContextFreeGrammar.IsRightRegular.isRegular`, `ContextFreeGrammar.IsLeftRegular.isRegular`, `Language.IsRegular.exists_isRightRegular`, `Language.IsRegular.exists_isLeftRegular`, `Language.isRegular_and_nil_notMem_iff_exists_isRightRegular`, `Language.isRegular_and_nil_notMem_iff_exists_isLeftRegular`, `Language.IsRegular.isLinear`).
- Concrete non-vacuity and sharpness witnesses (`ContextFreeGrammar.anbnStrictLinearGrammar`, `ContextFreeGrammar.oneOrMoreTrueGrammar`, and empty-word obstruction on `{[]}`).

**Main declarations**

- `ContextFreeRule.IsRightLinear`, `ContextFreeRule.IsLeftLinear`, `ContextFreeRule.IsLinear`.
- `ContextFreeGrammar.IsRightRegular`, `ContextFreeGrammar.IsLeftRegular`, `ContextFreeGrammar.IsStrictLinear`, `ContextFreeGrammar.IsLinear`.
- `ContextFreeGrammar.exists_isStrictLinear_of_isLinear`, `Language.isLinear_and_nil_notMem_iff_exists_isStrictLinear`.
- `ContextFreeGrammar.IsRightRegular.isRegular`, `ContextFreeGrammar.IsLeftRegular.isRegular`, `Language.IsRegular.exists_isRightRegular`, `Language.IsRegular.exists_isLeftRegular`, `Language.isRegular_and_nil_notMem_iff_exists_isRightRegular`, `Language.isRegular_and_nil_notMem_iff_exists_isLeftRegular`, `Language.IsRegular.isLinear`.

**Literature-linked results**

- *theorem, close match* — Type-3 right-linear and left-linear grammars and their exact characterization of ε-free regular languages over finite alphabets. (7 declarations; Chomsky 1959)
- *theorem, close match* — Linear and strict linear context-free grammars, reversal dualities, inclusion of linear languages in context-free languages, and strict linear normal form for ε-free linear languages. (6 declarations; Chomsky & Schützenberger 1963)

**Sources**: [Chomsky 1959](https://doi.org/10.1016/s0019-9958(59)90362-6), *On certain formal properties of grammars*; [Chomsky & Schützenberger 1963](https://doi.org/10.1016/s0049-237x(08)72023-8), *The algebraic theory of context-free languages*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*


### Weak Chomsky Normal Form, Nonterminal Shrinking, and Reduced Grammars

`PaperLib.Computability.ContextFree.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/NormalForm.lean) · 12 public theorems · 5 definitions · 881 lines

Constructive normal-form reductions and nonterminal-finiteness shrinking for context-free grammars (`ContextFreeGrammar`) and context-free languages (`Language.IsContextFree`):

- Restriction of any context-free grammar to its finitely many used nonterminals (`ContextFreeGrammar.UsedNT`, `ContextFreeGrammar.shrinkNT`, `Language.IsContextFree.exists_weakCNF_fintype`).
- Weak Chomsky normal form reduction (`Language.IsContextFree.exists_weakCNF`) and reduced weak CNF existence for nonempty context-free languages (`Language.IsContextFree.exists_weakCNF_isReduced`).

**Main declarations**

- `ContextFreeGrammar.UsedNT`, `ContextFreeGrammar.shrinkNT`, `ContextFreeGrammar.shrinkNT_language`, `ContextFreeGrammar.shrinkNT_isWeakCNF`, `ContextFreeGrammar.shrinkNT_isCNF`, `ContextFreeGrammar.shrinkNT_isReduced`.
- `Language.IsContextFree.exists_weakCNF`, `Language.IsContextFree.exists_weakCNF_fintype`, `Language.IsContextFree.exists_weakCNF_isReduced`.

**Literature-linked results**

- *theorem, close match* — Restriction of context-free grammars to finitely many occurring nonterminals and reduction of arbitrary context-free languages to weak Chomsky normal form. (5 declarations; Chomsky 1959)
- *theorem, close match* — Elimination of useless (unreachable or unproductive) nonterminals to obtain reduced weak Chomsky normal form grammars for nonempty context-free languages. (2 declarations; Bar-Hillel, Perles & Shamir 1961)

**Sources**: [Chomsky 1959](https://doi.org/10.1016/s0019-9958(59)90362-6), *On certain formal properties of grammars*; [Bar-Hillel, Perles & Shamir 1961](https://zbmath.org/0106.34501), *On formal properties of simple phrase structure grammars*; Hopcroft & Ullman 1979, *Introduction to Automata Theory, Languages, and Computation*


### Labeled Transition Diagrams, Path-Cycle Decomposition, and Kleene Walk Families

`PaperLib.Computability.ContextFree.TransitionDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/TransitionDiagram.lean) · 47 public theorems · 9 definitions · 950 lines

This module develops reusable combinatorics for labeled transition diagrams over monoids and finite vertex sets, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Multiplicative walk labels `ArrowWalk.prodLabel` along an arrow assignment into a monoid, together with label sets of walk families (`ArrowWalk.walkSetLabels`), all walks (`ArrowWalk.walkLabelSet`), simple paths (`ArrowWalk.pathLabelSet`), and cycles (`ArrowWalk.cycleLabelSet`).
- Path-cycle decomposition (`ArrowWalk.isPath_or_exists_cycle_decomp`) and non-final target avoidance (`ArrowWalk.target_notMem_dropLast_of_isEmpty_out`, `ArrowWalk.isPath_or_exists_cycle_decomp_of_notMem_dropLast`).
- Kleene-style inductive walk hierarchy `ArrowWalk.kleeneWalks` ($\mathcal{K}_{ij}^k$) on `Fin m`, establishing monotonicity, positive length, the exponential length bound $2^k$, finiteness for finite-multiplicity arc families, containment of every nontrivial simple path and every directed cycle in $\mathcal{K}_{ij}^m$, and pointwise monoid multiplication identities for `ArrowWalk.walkSetLabels`.
- The twisted/conjugation set product `Set.twistedMul` (`inv w * v * w`) and a concrete two-vertex directed cycle witness (`ArrowWalk.twoVertex_witness`).

**Main definitions**

- `ArrowWalk.prodLabel`: multiplicative label of a walk along `TauCeti.Assignment`.
- `ArrowWalk.walkSetLabels`, `ArrowWalk.walkLabelSet`, `ArrowWalk.pathLabelSet`, `ArrowWalk.cycleLabelSet`: label sets of walk families, all walks, simple paths, and cycles.
- `ArrowWalk.kleeneWalks`: Kleene inductive walk hierarchy $\mathcal{K}_{ij}^k$ on `Fin m`.
- `Set.twistedMul`: twisted conjugation product `inv w * v * w` of subsets of a magma.
- `ArrowWalk.twoVertexHom`, `ArrowWalk.twoVertexLabel`: concrete two-vertex directed cycle transition diagram on `Fin 2`.

**Main results**

- `ArrowWalk.prodLabel_nil`, `ArrowWalk.prodLabel_cons`, `ArrowWalk.prodLabel_single`, `ArrowWalk.prodLabel_comp`: structural identities for monoid-valued walk labels.
- `ArrowWalk.isPath_or_exists_cycle_decomp`, `ArrowWalk.target_notMem_dropLast_of_isEmpty_out`, `ArrowWalk.isPath_or_exists_cycle_decomp_of_notMem_dropLast`: path-cycle decomposition and non-final target avoidance.
- `ArrowWalk.kleeneWalks_mono`, `ArrowWalk.length_pos_of_mem_kleeneWalks`, `ArrowWalk.length_le_two_pow_of_mem_kleeneWalks`, `ArrowWalk.interior_mem_lt_of_mem_kleeneWalks`, `ArrowWalk.finite_kleeneWalks`, `ArrowWalk.mem_kleeneWalks_of_interior_lt`, `ArrowWalk.isPath_mem_kleeneWalks`, `ArrowWalk.isCycle_mem_kleeneWalks`, `ArrowWalk.walkSetLabels_kleeneWalks_zero`, `ArrowWalk.walkSetLabels_kleeneWalks_succ`, `ArrowWalk.pathLabelSet_subset_walkSetLabels_kleeneWalks`, `ArrowWalk.cycleLabelSet_subset_walkSetLabels_kleeneWalks`, `ArrowWalk.walkSetLabels_kleeneWalks_subset_walkLabelSet`: length bounds, finiteness, path/cycle capture, and semiring recurrences for Kleene walk sets.
- `Set.twistedMul_mono`, `Set.twistedMul_empty_left`, `Set.twistedMul_empty_right`, `Set.twistedMul_union_left`, `Set.twistedMul_singleton_one`: algebraic properties of the twisted conjugation product.
- `ArrowWalk.twoVertex_witness`: non-vacuity witness exercising path-cycle decomposition and level-$2$ Kleene walk labels on `Fin 2`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*; [Kozen 1994](https://doi.org/10.1006/inco.1994.1037), *A Completeness Theorem for Kleene Algebras and the Algebra of Regular Events*


### Weighted and Probabilistic Context-Free Grammars, Skeletal Projections, and Tree Series

`PaperLib.Computability.ContextFree.Weighted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/Weighted.lean) · 63 public theorems · 28 definitions · 1,269 lines

Structural predicates and weighted/probabilistic semantics for context-free grammars on top of `Mathlib.Computability.ContextFreeGrammar`, `PaperLib.Computability.ContextFree.Basic`, and `PaperLib.Computability.Automata.TreeAutomata.RankedTree`, proved entirely under standard Lean axioms.

**Main definitions**

- `ContextFreeGrammar.IsEpsFree`, `ContextFreeGrammar.IsInvertible`: epsilon-freeness and invertibility predicates on context-free grammars.
- `ContextFreeGrammar.ParseTree.skeleton`, `ContextFreeGrammar.Forest.skeletonList`: skeletal projection of parse trees and parse forests of an epsilon-free grammar into `PaperLib.TreeAutomata.SkeletalTree`.
- `ContextFreeGrammar.IsStructurallyUnambiguous`, `ContextFreeGrammar.IsStronglyStructurallyUnambiguous`: structural and strong structural unambiguity via injectivity of the skeletal projection.
- `ContextFreeGrammar.Weighted`: weighted context-free grammars assigning a weight in `R` to each production rule.
- `ContextFreeGrammar.ParseTree.ruleCount`, `ContextFreeGrammar.Forest.ruleCount`, `ContextFreeGrammar.ParseTree.weight`, `ContextFreeGrammar.Forest.weight`: rule multiplicities and multiplicative parse-tree weights.
- `ContextFreeGrammar.Weighted.IsNonneg`, `ContextFreeGrammar.Weighted.IsProbabilistic`: nonnegative weighted grammars and probabilistic context-free grammars (PCFGs).
- `ContextFreeGrammar.Weighted.skeletonWeightAt`, `ContextFreeGrammar.Weighted.skeletalSeries`, `ContextFreeGrammar.Weighted.wordWeight`, `ContextFreeGrammar.Weighted.IsConvergent`: recursive skeletal tree weights, formal skeletal tree series, word weights, and convergence.
- `ContextFreeGrammar.sampleBinaryPCFG`: concrete non-degenerate binary PCFG witness over `Bool` and `ℝ`.

**Main results**

- `ContextFreeGrammar.IsEpsFree.nil_notMem_language`: epsilon-free grammars do not derive the empty word.
- `ContextFreeGrammar.ParseTree.yield_skeleton`: skeletal projection preserves terminal yields.
- `ContextFreeGrammar.ParseTree.weight_eq_prod_pow`: multiplicative tree weight factorization `t.weight W = ∏ r ∈ W.grammar.rules, W.weight r ^ t.ruleCount r`.
- `ContextFreeGrammar.Weighted.skeletonWeightAt_nonneg`: nonnegativity of recursive skeletal weights for nonnegative weighted grammars.
- `ContextFreeGrammar.Weighted.wordWeight_eq_zero_of_notMem_language`: words outside the grammar language have zero total weight.

**Literature-linked results**

- *theorem, close match* — Epsilon-free and backward-deterministic (invertible) context-free grammars, unlabeled skeletal derivation trees preserving terminal yields, and structural unambiguity via skeletal injectivity. (3 declarations; McNaughton 1967)
- *theorem, close match* — Weighted and probabilistic context-free grammars (PCFGs), multiplicative parse-tree rule weights, word weight series, and summability/consistency (convergence) of PCFGs. (4 declarations; Booth & Thompson 1973)
- *theorem, close match* — Semiring-weighted context-free grammars, recursive skeletal tree weights, formal skeletal tree series, and collapse of skeletal series to single-parse-tree weights under structural unambiguity. (2 declarations; Handbook of Weighted Automata 2009)

**Sources**: [McNaughton 1967](https://doi.org/10.1145/321406.321411), *Parenthesis grammars*; [Booth & Thompson 1973](https://doi.org/10.1109/tc.1973.5009100), *Applying probability measures to abstract languages*; Handbook of Weighted Automata 2009, *Handbook of Weighted Automata*


### Word and Co-Word Problems of Monoids, Inverse Monoids, and Groups

`PaperLib.Computability.ContextFree.WordProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ContextFree/WordProblem.lean) · 82 public theorems · 17 definitions · 1,488 lines

This module formalizes word and co-word problems of monoids, inverse monoids, and groups on top of `PaperLib.Computability.ContextFree.Closure` and `PaperLib.GroupTheory.Semigroup.InversePresentation`: delimiter regular languages over `Option α` (`Language.singleNoneLanguage`, `Language.notSingleNoneLanguage`, `Language.endNoneLanguage`), monoid/inverse-monoid/group word and co-word problems (`Monoid.wordProblem`, `Monoid.coWordProblemRev`, `Monoid.IsCoContextFreeMonoid`, `InverseMonoid.symmWordProblem`, `InverseMonoid.coWordProblem`, `Group.wordProblemOne`, `Group.coWordProblemOne`, `Group.symmWordProblem`, `Group.coWordProblem`, `Group.IsCoContextFreeGroup`), mutual equivalences via `List.mapAfterFirstNone` and Bar-Hillel intersection, Holt–Rees–Röver–Thomas generating-set invariance, and explicit Dyck and reduced-spine grammars proving context-freeness of the co-word problem of finitely generated free groups (`FreeGroup.isCoContextFreeGroup`, `FreeGroup.isCoContextFreeMonoid`).

**Main declarations**

- `Language.singleNoneLanguage`, `Language.notSingleNoneLanguage`, `Language.endNoneLanguage`, `Language.isRegular_singleNoneLanguage`, `Language.isRegular_notSingleNoneLanguage`, `Language.isRegular_endNoneLanguage`, `Language.mem_singleNoneLanguage_iff`, `Language.append_none_append_inj`.
- `Monoid.wordProblem`, `Monoid.coWordProblemRev`, `Monoid.IsCoContextFreeMonoid`, `Monoid.isContextFree_coWordProblemRev_iff_of_generating`, `Monoid.isCoContextFree_wordProblem_iff_of_generating`.
- `InverseMonoid.signedGen`, `InverseMonoid.symmWordProblem`, `InverseMonoid.coWordProblem`, `FreeInverseMonoid.evalSignedWord_of`, `InverseMonoid.isContextFree_coWordProblem_iff_of_generating`, `InverseMonoid.isCoContextFree_symmWordProblem_iff_of_generating`, `InverseMonoid.isContextFree_coWordProblem_iff_isCoContextFreeMonoid`.
- `Group.wordProblemOne`, `Group.coWordProblemOne`, `Group.symmWordProblem`, `Group.coWordProblem`, `Group.IsCoContextFreeGroup`, `Group.isContextFree_coWordProblemOne_iff_coWordProblem`, `Group.isContextFree_coWordProblemOne_iff_of_generating`, `Group.isCoContextFreeGroup_iff_isCoContextFreeMonoid`.
- `FreeGroup.wordProblemOneCFG`, `FreeGroup.language_wordProblemOneCFG`, `FreeGroup.isContextFree_wordProblemOne`, `FreeGroup.coWordProblemOneCFG`, `FreeGroup.language_coWordProblemOneCFG`, `FreeGroup.isContextFree_coWordProblemOne`, `FreeGroup.isContextFree_coWordProblem`, `FreeGroup.isCoContextFree_symmWordProblem`, `FreeGroup.isCoContextFreeGroup`, `FreeGroup.isCoContextFreeMonoid`.

**Literature-linked results**

- *theorem, close match* — Groups with context-free co-word problem (coCF groups), equivalence of one-word and two-word formulations, invariance under change of finite generating set, equivalence with monoid co-context-freeness, and co-context-freeness of finitely generated free groups. (6 declarations; Holt, Rees, Röver & Thomas 2005)
- *theorem, close match* — Context-freeness of the identity word problem of a finitely generated free group via an explicit Dyck-style context-free grammar. (2 declarations; Muller & Schupp 1983)
- *theorem, close match* — Two-word delimiter-reversed encoding u # v^rev of the word and co-word problems for finitely generated monoids and semigroups, complement equivalence modulo single-delimiter regular languages, and generating-set invariance. (3 declarations; Duncan & Gilman 2004)
- *theorem, close match* — Formal-inverse language-theoretic word and co-word problems for finitely generated inverse monoids, generating-set invariance, and equivalence with monoid co-context-freeness. (3 declarations; Kambites, Silva & Steinberg 2007)

**Sources**: [Holt, Rees, Röver & Thomas 2005](https://doi.org/10.1112/s002461070500654x), *Groups with context-free co-word problem*; [Muller & Schupp 1983](https://doi.org/10.1016/0022-0000(83)90003-x), *Groups, the Theory of ends, and context-free languages*; [Duncan & Gilman 2004](https://doi.org/10.1017/s0305004103007497), *Word hyperbolic semigroups*; [Kambites, Silva & Steinberg 2007](https://doi.org/10.1016/j.jalgebra.2006.05.020), *On the rational subset problem for groups*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, languages and automata*


