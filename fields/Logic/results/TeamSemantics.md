# Team Semantics

Area `PaperLib.Logic.TeamSemantics` of DeepMind's PaperLib: 7 modules, 597 public theorems, 145 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DependenceAlgebra` | 30 | Dependence Algebras $\mathsf{DA}$ and Nakov–Quadrellaro Algebraic Completeness |
| `DependenceSyntax` | 141 | Propositional Dependence Logic Syntax, Team Semantics, and $\mathsf{InqB}^\otimes$-Algebras |
| `FirstOrder` | 50 | First-Order Team Semantics: Dependence, Inclusion, Independence, and Anonymity |
| `HodgesVaananenDependence/DependenceFlatnessArmstrong` | 92 | Hodges–Väänänen Dependence Logic, Flatness, Locality, and Armstrong's Axioms |
| `Inquisitive` | 123 | Propositional Team Semantics, Nonempty Downsets, and Inquisitive Logic |
| `InquisitiveSemantics` | 84 | Semantics of Inquisitive First-Order Logic |
| `InquisitiveSyntax` | 77 | Syntax of Inquisitive First-Order Logic |

### Dependence Algebras $\mathsf{DA}$ and Nakov–Quadrellaro Algebraic Completeness

`PaperLib.Logic.TeamSemantics.DependenceAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TeamSemantics/DependenceAlgebra.lean) · 30 public theorems · 8 definitions · 841 lines

Variety $\mathsf{DA} = \mathbb{V}(\mathsf{InqBAlg}^\otimes_{\mathrm{FRSI}})$ of dependence algebras (`IsFiniteRSIInqBTensorAlgebra`, `IsInDA`), finite regularly generated subdirectly irreducible $\mathtt{ND}$-algebra classification (`exists_orderIso_teamDownset_of_finite_rfsi_nd`), unconditional negative soundness (`DepFormula.dnaValid_of_mem_inqBTensor`), membership of regularly generated $\mathsf{InqB}^\otimes$-algebras in $\mathsf{DA}$ (`isInDA_of_isRegularlyGenerated`), Nakov–Quadrellaro algebraic completeness of $\mathsf{InqB}^\otimes$ over $\mathsf{DA}$ (`mem_inqBTensor_iff_forall_inDA_dnaValid`), and nontrivial positive/negative witnesses.

**Main declarations**

- Algebraic validity & variety: `DepFormula.eval`, `DepFormula.DnaValid`, `DepFormula.Valid`, `DepFormula.EqValid`, `DepFormula.dnaValid_iff_eqValid_dnaTrans_top`, `IsFiniteRSIInqBTensorAlgebra`, `IsInDA`, `TeamDownset.isFiniteRSI_fin`.
- Completeness & representation: `exists_orderIso_teamDownset_of_finite_rfsi_nd`, `DepFormula.dnaValid_of_mem_inqBTensor`, `mem_inqBTensor_iff_forall_frsi_dnaValid`, `mem_inqBTensor_iff_forall_inDA_dnaValid`, `isInDA_of_isRegularlyGenerated`, `TeamDownset.isInDA`, `IsInDA.tensorOp_assoc`, `IsInDA.tensorOp_bot_right`.
- Witnesses & sharpness: `isInDA_bool`, `isInDA_teamDownset_fin_two`, `not_dnaValid_em_teamDownset_fin_two`, `exists_noncomm_tensor_op_teamDownset_fin_two`.

**Sources**: [Yang & Väänänen 2016](https://doi.org/10.1016/j.apal.2016.03.003), *Propositional logics of dependence*; [Väänänen 2007](https://openalex.org/W3092653590), *Dependence Logic: A New Approach to Independence Friendly Logic*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable Logics*; [Font & Jansana 2017](https://doi.org/10.1017/9781316716915), *A General Algebraic Semantics for Sentential Logics*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Propositional Dependence Logic Syntax, Team Semantics, and $\mathsf{InqB}^\otimes$-Algebras

`PaperLib.Logic.TeamSemantics.DependenceSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TeamSemantics/DependenceSyntax.lean) · 141 public theorems · 24 definitions · 1,087 lines

Syntax and team semantics of propositional dependence logic $\mathsf{InqB}^\otimes$ (`DepFormula`, `DepFormula.TeamModels`, `inqBTensor`), tensor-free propositional dependence atoms (`IntFormula.propDepAtom`, `DepFormula.propDepAtom`), Nakov–Quadrellaro $\mathsf{InqB}^\otimes$-algebras (`InqBTensorAlgebra`, `IsEquationalInqBTensorOp`), uniqueness, associativity, neutrality, and automatic homomorphism preservation of `tensorOp` on regularly generated algebras, and the team-split tensor on `TeamDownset α`.

**Main declarations**

- Syntax & team semantics: `DepFormula`, `DepFormula.ofIntFormula`, `DepFormula.IsStandard`, `DepFormula.TeamModels`, `DepFormula.teamModels_tensor_iff_exists_subset`, `DepFormula.teamModels_ofIntFormula_iff`, `inqBTensor`, `ofIntFormula_mem_inqBTensor_iff`, `IntFormula.propDepAtom`, `DepFormula.propDepAtom`, `DepFormula.teamModels_propDepAtom_iff`.
- $\mathsf{InqB}^\otimes$-algebras: `InqBTensorAlgebra`, `IsEquationalInqBTensorOp`, `inqBTensorAlgebraOfEquational`, `regular_sup_unique_of_booleanAlgebra`, `subsingleton_of_literal_himp_tensorOp_eq`, `IsInqBTensorHom`, `tensorOp_eq_of_isRegularlyGenerated`, `tensorOp_assoc_of_isRegularlyGenerated`, `tensorOp_bot_right_of_isRegularlyGenerated`, `isInqBTensorHom_of_isHeytingHom_of_isRegularlyGenerated`, `TeamDownset.tensor`, `TeamDownset.instInqBTensorAlgebra`.

**Sources**: [Yang & Väänänen 2016](https://doi.org/10.1016/j.apal.2016.03.003), *Propositional logics of dependence*; [Quadrellaro 2022](https://doi.org/10.1016/j.apal.2022.103143), *On intermediate inquisitive and dependence logics: An algebraic study*; [Väänänen 2007](https://openalex.org/W3092653590), *Dependence Logic: A New Approach to Independence Friendly Logic*; [Yang 2014](https://openalex.org/W1497136262), *On Extensions and Variants of Dependence Logic : A study of intuitionistic connectives in the team semantics setting*; [Punčochář 2019](https://doi.org/10.1017/s1755020319000017), *SUBSTRUCTURAL INQUISITIVE LOGICS*


### First-Order Team Semantics: Dependence, Inclusion, Independence, and Anonymity

`PaperLib.Logic.TeamSemantics.FirstOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TeamSemantics/FirstOrder.lean) · 50 public theorems · 19 definitions · 759 lines

General theory of Hodges–Väänänen–Galliani first-order team semantics over arbitrary variable carriers `V` and first-order languages `L`:

1. **Assignments, Teams, and Tuple Evaluations** (`FirstOrder.Assignment`, `FirstOrder.Team`, `FirstOrder.evalTuple`, `FirstOrder.restrictFinset`): valuation maps `V → M`, sets of assignments `Set (V → M)`, tuple projections `xs.map s`, and finite-set restrictions.
2. **Team-Semantic Atomic Relations** (`FirstOrder.Team.ModelsDep`, `FirstOrder.Team.ModelsInc`, `FirstOrder.Team.ModelsIndep`, `FirstOrder.Team.ModelsAnon`, `FirstOrder.Team.ModelsKAnon`): dependence atoms $\mathrm{dep}(x, y)$, inclusion atoms $x \subseteq y$, independence atoms $x \perp y$, anonymity atoms $x \mathbin{\Upsilon} y$, and $k$-anonymity atoms $x \mathbin{\Upsilon}_k y$ (using extended cardinalities `Set.encard` in `ℕ∞` to avoid infinite-team truncation defaults), together with finite-set equivalents, empty-team and union-closure properties, downward-closure separation, and cardinality/injective-witness characterizations.
3. **First-Order Team Logic Syntax and Semantics** (`FirstOrder.Language.TeamFormula`, `FirstOrder.Language.TeamFormula.TeamModels`, `FirstOrder.Language.TeamFormula.IsFlat`): syntax and team satisfaction for first-order formulas with dependence, inclusion, independence, and anonymity atoms under conjunction, tensor split disjunction, inquisitive disjunction, intuitionistic implication, lax existential quantification, and universal quantification, including the characterization of intuitionistic implication with flat antecedents and Galliani's definability of anonymity atoms in inclusion logic.

**Main declarations**

- `FirstOrder.Assignment`, `FirstOrder.Team`, `FirstOrder.evalTuple`, `FirstOrder.restrictFinset`.
- `FirstOrder.Team.ModelsDep`, `FirstOrder.Team.ModelsInc`, `FirstOrder.Team.ModelsIndep`, `FirstOrder.Team.ModelsAnon`, `FirstOrder.Team.ModelsKAnon`, `FirstOrder.Team.ModelsAnonSet`, `FirstOrder.Team.ModelsKAnonSet`.
- `FirstOrder.Team.modelsKAnon_iff_exists_fin_injective`, `FirstOrder.Team.modelsKAnon_two_iff_modelsAnon`, `FirstOrder.Team.modelsAnon_iUnion`, `FirstOrder.Team.modelsKAnon_iUnion`, `FirstOrder.Team.exists_not_downward_closed_modelsAnon`, `FirstOrder.Team.exists_not_upward_closed_modelsAnon`, `FirstOrder.Team.exists_modelsIndep_not_modelsAnon`.
- `FirstOrder.Language.TeamFormula`, `FirstOrder.Language.TeamFormula.TeamModels`, `FirstOrder.Language.TeamFormula.IsFlat`, `FirstOrder.Language.TeamFormula.IsFlat.teamModels_iff_forall_singleton`, `FirstOrder.Language.TeamFormula.teamModels_imp_of_isFlat`, `FirstOrder.Language.TeamFormula.anonInclusionFormula`, `FirstOrder.Language.TeamFormula.teamModels_anonInclusionFormula_iff`.

**Sources**: [Hodges 1997](https://doi.org/10.1093/jigpal/5.4.539), *Compositional semantics for a language of imperfect information*; [Väänänen 2007](https://openalex.org/W3092653590), *Dependence Logic: A New Approach to Independence Friendly Logic*; [Galliani 2011](https://doi.org/10.1016/j.apal.2011.08.005), *Inclusion and exclusion dependencies in team semantics — On some logics of imperfect information*; [Grädel & Väänänen 2013](https://doi.org/10.1007/s11225-013-9479-2), *Dependence and Independence*; [Väänänen 2022](https://doi.org/10.1093/jigpal/jzac074), *An atom’s worth of anonymity*


### Hodges–Väänänen Dependence Logic, Flatness, Locality, and Armstrong's Axioms

`PaperLib.Logic.TeamSemantics.HodgesVaananenDependence.DependenceFlatnessArmstrong` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TeamSemantics/HodgesVaananenDependence/DependenceFlatnessArmstrong.lean) · 92 public theorems · 20 definitions · 1,399 lines

This module formalizes core structural metatheory of Hodges–Väänänen dependence logic and conditional independence logic over arbitrary variable carriers `V`, structure domains `M`, and first-order signatures `L`, together with Armstrong's soundness and completeness theorem for functional dependencies over teams. All results are proved under standard Lean axioms.

**Main declarations**

- **Team atoms and logics**: `Logic.KripkeTemporalTeam.DependenceAtom`, `Logic.KripkeTemporalTeam.DependenceAtom.Satisfies`, `Logic.KripkeTemporalTeam.condIndep_nil_iff_modelsIndep`, `Logic.KripkeTemporalTeam.DependenceFormula`, `Logic.KripkeTemporalTeam.DependenceFormula.Satisfies`, `Logic.KripkeTemporalTeam.DependenceFormula.toTeamFormula`, `Logic.KripkeTemporalTeam.DependenceFormula.satisfies_iff_teamModels`, `Logic.KripkeTemporalTeam.IndependenceFormula`, `Logic.KripkeTemporalTeam.IndependenceFormula.Satisfies`.
- **Free variables, locality, empty-team property, and downward closure**: `Logic.KripkeTemporalTeam.TeamAgreeOn`, `Logic.KripkeTemporalTeam.DependenceFormula.freeVars`, `Logic.KripkeTemporalTeam.IndependenceFormula.freeVars`, `Logic.KripkeTemporalTeam.dependenceLogic_emptyTeam_property`, `Logic.KripkeTemporalTeam.dependenceLogic_downwardClosure_locality`, `Logic.KripkeTemporalTeam.condIndep_locality_and_emptyTeam`, `Logic.KripkeTemporalTeam.condIndep_not_downwardClosed`.
- **Flatness characterization of first-order formulas**: `Logic.KripkeTemporalTeam.DependenceFormula.IsFirstOrder`, `Logic.KripkeTemporalTeam.DependenceFormula.IsFirstOrder.flatness_iff`, `Logic.KripkeTemporalTeam.foFormula_flatness_iff`, `Logic.KripkeTemporalTeam.dep_not_flat`, `Logic.KripkeTemporalTeam.const_not_flat`.
- **Armstrong's axioms soundness and completeness**: `Logic.KripkeTemporalTeam.FunctionalDep`, `Logic.KripkeTemporalTeam.FunctionalDep.Satisfies`, `Logic.KripkeTemporalTeam.FDImplication`, `Logic.KripkeTemporalTeam.ArmstrongDerives`, `Logic.KripkeTemporalTeam.attrClosure`, `Logic.KripkeTemporalTeam.armstrongAxioms_functionalDependence_complete`, `Logic.KripkeTemporalTeam.finAttrClosure`, `Logic.KripkeTemporalTeam.mem_finAttrClosure_iff_armstrongDerives`.

**Sources**: [Hodges 1997](https://doi.org/10.1093/jigpal/5.4.539), *Compositional semantics for a language of imperfect information*; [Väänänen 2007](https://openalex.org/W3092653590), *Dependence Logic: A New Approach to Independence Friendly Logic*; [Grädel & Väänänen 2013](https://doi.org/10.1007/s11225-013-9479-2), *Dependence and Independence*; [Maier 1983](https://openalex.org/W146964180), *The theory of relational databases*; [Fagin & Vardi 1983](https://doi.org/10.1016/0020-0190(83)90005-4), *Armstrong databases for functional and inclusion dependencies*; [Casanova, Fagin & Papadimitriou 1984](https://doi.org/10.1016/0022-0000(84)90075-8), *Inclusion dependencies and their interaction with functional dependencies*


### Propositional Team Semantics, Nonempty Downsets, and Inquisitive Logic

`PaperLib.Logic.TeamSemantics.Inquisitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TeamSemantics/Inquisitive.lean) · 123 public theorems · 18 definitions · 1,409 lines

Reusable Layer 3 theory of propositional team semantics (`IntFormula.TeamModels`), nonempty downset Heyting algebras $Dw^+(2^\alpha)$ (`TeamDownset`), propositional inquisitive logic `inqB`, Ciardelli's Disjunctive Normal Form over `ndLogic` and `inqB`, Ciardelli's negative-variant characterization for $\mathtt{ND} \le L \le \mathtt{ML}$, and the finite join-of-regulars representation of `HeytingSubalgebra.regularClosure`.

**Main declarations**

- Team semantics: `PropAssignment`, `PropTeam`, `IntFormula.TeamModels`, `IntFormula.IsStandard`, downward closure, empty-team property, singleton evaluation, and flatness/regularity.
- Nonempty downsets $Dw^+(2^\alpha)$: `TeamDownset` (`CompleteLattice`, `DistribLattice`, `HeytingAlgebra`), `TeamDownset.powerset`, `TeamDownset.regularOrderIsoSet`, `TeamDownset.canonicalValuation`, `TeamDownset.isRegularlyGenerated`, `TeamDownset.isSubdirectlyIrreducible_iff_nonempty`, `not_isSubdirectlyIrreducible_teamDownset_fin_zero`.
- Medvedev bridge: `TeamDownset.orderIsoUpperSetMedvedevFrame`, `TeamDownset.orderIsoClopenUpperSetMedvedevFrame`, `mem_mlLogic_iff_forall_heytingValid_teamDownset`.
- Inquisitive logic, DNF, Ciardelli's theorem, and regular closure: `inqB`, `ndPosAxiom`, `IntFormula.listOr`, `IntFormula.dnfResolutions`, `exists_dnf_standard_ndLogic`, `exists_dnf_neg_ndLogic`, `exists_dnf_standard_inqB`, `dnaVariant_eq_inqB_of_ndLogic_le_of_le_mlLogic`, `HeytingSubalgebra.mem_regularClosure_iff_finset_sup_of_nd`, `_of_inqB`, `_of_ndAxiom`.

**Sources**: [Ciardelli & Roelofsen 2011](https://doi.org/10.1007/s10992-010-9142-6), *Inquisitive logic*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [Gabbay 1970](https://doi.org/10.2307/2270700), *The decidability of the Kreisel-Putnam system*; [Yang & Väänänen 2016](https://doi.org/10.1016/j.apal.2016.03.003), *Propositional logics of dependence*; [Punčochář 2019](https://doi.org/10.1017/s1755020319000017), *SUBSTRUCTURAL INQUISITIVE LOGICS*; [Väänänen 2007](https://openalex.org/W3092653590), *Dependence Logic: A New Approach to Independence Friendly Logic*; [Yang 2014](https://openalex.org/W1497136262), *On Extensions and Variants of Dependence Logic : A study of intuitionistic connectives in the team semantics setting*


### Semantics of Inquisitive First-Order Logic

`PaperLib.Logic.TeamSemantics.InquisitiveSemantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TeamSemantics/InquisitiveSemantics.lean) · 84 public theorems · 28 definitions · 937 lines

First-order information models, world-local structures and quotients, id-models, signature reducts, world restrictions, term evaluation, support semantics, downward persistence, semantic entailment and validity, deduction and import-export laws, and non-vacuity and separation witnesses for inquisitive first-order logic ($\mathsf{InqBQ}$).

**Main definitions**

- `FirstOrder.Inquisitive.InfoStructure`: first-order information models over a world set `W` and individual domain `D` with congruent world-local prestructures and world-invariant rigid function symbols.
- `FirstOrder.Inquisitive.InfoStructure.worldStruct`, `FirstOrder.Inquisitive.InfoStructure.worldPrestructure`, `FirstOrder.Inquisitive.InfoStructure.worldQuotient`, `FirstOrder.Inquisitive.InfoStructure.worldQuotientStruct`: world-local first-order structures and quotient structures `D / ~_w`.
- `FirstOrder.Inquisitive.InfoStructure.IsIdModel`, `FirstOrder.Inquisitive.InfoStructure.worldQuotientEquivOfIsIdModel`: id-models (where local identity coincides with equality) and the canonical quotient isomorphism `M_w / ~_w ≃ M_w`.
- `FirstOrder.Inquisitive.InfoStructure.reduct`, `FirstOrder.Inquisitive.InfoStructure.restrictWorld`, `FirstOrder.Inquisitive.InfoStructure.ofStructure`: signature reducts, world restrictions, and single-world embeddings of classical structures.
- `FirstOrder.Inquisitive.InfoStructure.evalTerm`, `FirstOrder.Inquisitive.InfoStructure.Supports`, `FirstOrder.Inquisitive.InfoStructure.SupportsFormula`, `FirstOrder.Inquisitive.InfoStructure.SupportsSentence`, `FirstOrder.Inquisitive.InfoStructure.SupportsModel`, `FirstOrder.Inquisitive.InfoStructure.SupportsWorld`: world-local term evaluation and inquisitive support semantics.
- `FirstOrder.Inquisitive.Entails`, `FirstOrder.Inquisitive.Valid`, `FirstOrder.Inquisitive.SentenceValid`, `FirstOrder.Inquisitive.FormulaEquiv`, `FirstOrder.Inquisitive.IdEntails`, `FirstOrder.Inquisitive.IdValid`, `FirstOrder.Inquisitive.IdSentenceValid`, `FirstOrder.Inquisitive.IdFormulaEquiv`: general and id-model semantic entailment, validity, and equivalence.

**Main results**

- `FirstOrder.Inquisitive.InfoStructure.Supports.mono`, `FirstOrder.Inquisitive.supports_empty`: downward persistence and the empty-state property of support semantics.
- `FirstOrder.Inquisitive.supports_neg`, `FirstOrder.Inquisitive.supports_or`, `FirstOrder.Inquisitive.supports_ex`, `FirstOrder.Inquisitive.supports_neq`, `FirstOrder.Inquisitive.supports_qmark`, `FirstOrder.Inquisitive.supports_iff`, `FirstOrder.Inquisitive.supports_alls`, `FirstOrder.Inquisitive.supports_exsI`, `FirstOrder.Inquisitive.supports_foldr_and`: support clauses for derived connectives and quantifier closures.
- `FirstOrder.Inquisitive.supports_relabel`, `FirstOrder.Inquisitive.supports_castLE`, `FirstOrder.Inquisitive.supports_mapLHom_reduct`, `FirstOrder.Inquisitive.supports_restrictWorld_iff`: invariance of support under structural translations, signature reducts, and world restrictions.
- `FirstOrder.Inquisitive.entails_insert_iff_entails_imp`, `FirstOrder.Inquisitive.idEntails_insert_iff_idEntails_imp`, `FirstOrder.Inquisitive.imp_imp_equiv_and_imp`, `FirstOrder.Inquisitive.valid_imp_imp_iff_valid_and_imp`: deduction theorems and import-export laws.
- `FirstOrder.Inquisitive.not_sentenceValid_falsum`, `FirstOrder.Inquisitive.exists_nonIdModel_not_supportsModel_rigiditySentence`, `FirstOrder.Inquisitive.not_sentenceValid_rigiditySentence`: non-vacuity and separation between general information models and id-models.

**Sources**: [Ciardelli & Grilletti 2022](https://doi.org/10.1016/j.apal.2022.103155), *Coherence in inquisitive first-order logic*; [Grilletti & Ciardelli 2021](https://doi.org/10.1017/s1755020321000198), *GAMES AND CARDINALITIES IN INQUISITIVE FIRST-ORDER LOGIC*; [Ciardelli & Roelofsen 2011](https://doi.org/10.1007/s10992-010-9142-6), *Inquisitive logic*


### Syntax of Inquisitive First-Order Logic

`PaperLib.Logic.TeamSemantics.InquisitiveSyntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/TeamSemantics/InquisitiveSyntax.lean) · 77 public theorems · 28 definitions · 622 lines

Locally nameless syntax for inquisitive first-order logic ($\mathsf{InqBQ}$) over signatures partitioning function symbols into rigid and non-rigid symbols, together with morphisms, classical formulas, round-trip translations with standard first-order logic, and distinguished question and dependence formulas.

**Main declarations**

- `FirstOrder.Inquisitive.Signature`, `FirstOrder.Inquisitive.SigHom`: signatures partitioning function symbols into rigid (`true`) and non-rigid (`false`) symbols, and rigidity-preserving signature homomorphisms.
- `FirstOrder.Inquisitive.BoundedFormula`, `FirstOrder.Inquisitive.Formula`, `FirstOrder.Inquisitive.Sentence`: locally nameless bounded formulas with primitive $\bot$, $=$, relation atoms, $\land$, inquisitive disjunction $\lori$, $\to$, $\forall$, and inquisitive existential quantification $\existsi$, together with derived classical connectives (`neg`, `top`, `or`, `ex`, `neq`, `qmark`, `iff`) and quantifier closures (`alls`, `exsI`).
- `FirstOrder.Inquisitive.BoundedFormula.relabel`, `FirstOrder.Inquisitive.BoundedFormula.castLE`, `FirstOrder.Inquisitive.BoundedFormula.mapLHom`: free-variable relabeling, bound-variable scope weakening, and translation along first-order language homomorphisms.
- `FirstOrder.Inquisitive.BoundedFormula.IsClassical`, `FirstOrder.Inquisitive.BoundedFormula.ofFirstOrder`, `FirstOrder.Inquisitive.BoundedFormula.toFirstOrder`: syntactic characterization of classical formulas and round-trip translations with `FirstOrder.Language.BoundedFormula`.
- `FirstOrder.Inquisitive.mentionAll`, `FirstOrder.Inquisitive.mentionSome`, `FirstOrder.Inquisitive.rigiditySentence`, `FirstOrder.Inquisitive.liftTermFresh`, `FirstOrder.Inquisitive.lambdaTerm`, `FirstOrder.Inquisitive.muTerm`, `FirstOrder.Inquisitive.depAtom`, `FirstOrder.Inquisitive.depAtomMu`: mention-all, mention-some, rigidity, identification, and dependence formulas.
- All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Sources**: [Ciardelli & Grilletti 2022](https://doi.org/10.1016/j.apal.2022.103155), *Coherence in inquisitive first-order logic*; [Grilletti & Ciardelli 2021](https://doi.org/10.1017/s1755020321000198), *GAMES AND CARDINALITIES IN INQUISITIVE FIRST-ORDER LOGIC*; [Ciardelli & Roelofsen 2011](https://doi.org/10.1007/s10992-010-9142-6), *Inquisitive logic*


