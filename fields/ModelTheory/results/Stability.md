# Stability

Area `PaperLib.ModelTheory.Stability` of DeepMind's PaperLib: 22 modules, 1,168 public theorems, 193 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaldwinSaxl` | 59 | The Baldwin–Saxl Theorem and Definable Connected Components |
| `Categoricity/Basic` | 37 | The Łoś–Vaught Criterion, Finite-Model Rigidity, and Canonical Instantiations |
| `Categoricity/Defs` | 56 | Categoricity in Power and Total Categoricity of First-Order Theories |
| `Categoricity/RelativeCategoricity` | 68 | Relative Categoricity, the $P$-Part Theory, and Gaifman's Conjecture |
| `Categoricity/RyllNardzewski` | 42 | Ryll–Nardzewski's Theorem and Oligomorphic Automorphism Groups |
| `Categoricity/Spectrum` | 65 | Fixed-Carrier Model Classes and the Isomorphism Spectrum |
| `DefinableClosure` | 66 | Definable and Algebraic Closures and Strongly Minimal Pregeometries |
| `Independence` | 172 | Abstract Ternary Independence, Weight, and Regular Types |
| `ModularPregeometry` | 93 | Modular Pregeometries, Ternary Closure Independence, and Examples |
| `MorleyRank` | 48 | Cantor–Bendixson and Morley Rank on Boolean Algebras |
| `MutualAlgebraicity/Basic` | 57 | Mutual Algebraicity of First-Order Formulas and Structures |
| `MutualAlgebraicity/DisjointTuples` | 4 | Pairwise Disjoint Families and Positive-Conjunction Criterion |
| `MutualAlgebraicity/ExistentialDomination` | 5 | Existential QF-MA Domination and Definitional Invariance for Mutual Algebraicity |
| `MutualAlgebraicity/ExistentialQE` | 14 | Existential Quantifier Elimination for Mutual Algebraicity |
| `MutualAlgebraicity/HypergraphZhegalkin` | 10 | Zhegalkin Polynomials and Connected-Component Factorization |
| `MutualAlgebraicity/QFReduction` | 1 | Quantifier-Free Reduction for Mutually Algebraic Structures |
| `MutualAlgebraicity/QFReductionBase` | 31 | Foundations for Mutually Algebraic Quantifier-Free Reduction |
| `MutualAlgebraicity/QuantifierElimination` | 9 | Quantifier Elimination and Finite-Cover Characterization for Mutual Algebraicity |
| `OrdinalMorleyRank` | 77 | Transfinite Ordinal Morley Rank and Degree on Boolean Algebras and Saturated Models |
| `Pregeometry` | 107 | Finitary Closure Operators, Pregeometries, and Matroids |
| `ShelahOrderPropertyRank/OrderPropertyRank` | 77 | Shelah Stability, Order Property, Local 2-Rank, and Definable Types |
| `Spectrum` | 70 | Cardinal Stability Spectrum, $\omega$-Stability, and Superstability |

### The Baldwin–Saxl Theorem and Definable Connected Components

`PaperLib.ModelTheory.Stability.BaldwinSaxl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/BaldwinSaxl.lean) · 59 public theorems · 10 definitions · 741 lines

Uniform finite-intersection bounds for indexed subgroup families in dependent (`NIP`) groups and model-theoretic connected components:

1. Set-family shattering `Set.ShattersFamily`, irredundant finite index subsets `Subgroup.IsIrredundantFamily`, uniform intersection bounds `Subgroup.HasBaldwinSaxlBound`, and `𝒟`-connected components `Subgroup.connectedComponent` under conjugation invariance `Subgroup.IsConjInvariantFamily`.
2. Normality of `Subgroup.connectedComponent 𝒟` for conjugation-invariant families, extraction of irredundant finite subfamilies preserving intersections, and equivalence between `Subgroup.HasBaldwinSaxlBound H N` and the cardinality bound `I.card ≤ N` on irredundant sets.
3. Ordered complement witness products `Subgroup.irredundantProd` ($g_S \in H_k \iff k \in S$), the linear dual Baldwin–Saxl bound `Subgroup.HasBaldwinSaxlBound H d` from `Subgroup.dualEvalFamily`, and the exponential primal/coset Baldwin–Saxl bound `Subgroup.HasBaldwinSaxlBound H (2 ^ (d + 1) - 1)` from `Subgroup.carrierFamily` and `Subgroup.leftCosetFamily`.
4. Direct bridge to `FirstOrder.Language.Formula.IsNIPIn` yielding Baldwin–Saxl uniformity for uniformly `NIP`-definable subgroup families, together with the coordinate-kernel witness on `Multiplicative (ZMod 2) × Multiplicative (ZMod 2)` refuting the linear bound `1` at `d = 1` and `[Nontrivial]` witnesses.

**Main declarations**

- `Set.ShattersFamily`: set-system shattering predicate on `Set X`.
- `Subgroup.IsIrredundantFamily`, `Subgroup.HasBaldwinSaxlBound`: irredundant finite subgroup index sets and uniform Baldwin–Saxl intersection bounds.
- `Subgroup.connectedComponent`, `Subgroup.IsConjInvariantFamily`, `Subgroup.IsConjInvariantFamily.normal_connectedComponent`: the `𝒟`-connected component `sInf 𝒟`, conjugation-invariant subgroup families, and normality of `G^𝒟`.
- `Subgroup.exists_isIrredundantFamily_subset_iInf_eq`, `Subgroup.hasBaldwinSaxlBound_iff_forall_isIrredundantFamily_card_le`: irredundant subfamily extraction and characterization of `HasBaldwinSaxlBound`.
- `Subgroup.irredundantProd`, `Subgroup.irredundantProd_mem_iff`: ordered complement witness products and exact membership separation $g_S \in H_k \iff k \in S$.
- `Subgroup.dualEvalFamily`, `Subgroup.carrierFamily`, `Subgroup.leftCosetFamily`: dual evaluation, primal carrier, and left coset set families of `H : Y → Subgroup G`.
- `Subgroup.hasBaldwinSaxlBound_of_not_shattersFamily_dualEvalFamily`, `Subgroup.hasBaldwinSaxlBound_of_not_shattersFamily_carrierFamily`, `Subgroup.hasBaldwinSaxlBound_of_not_shattersFamily_leftCosetFamily`: dual, primal, and left coset Baldwin–Saxl theorems.
- `FirstOrder.Language.Formula.IsNIPIn.exists_hasBaldwinSaxlBound`: first-order Baldwin–Saxl theorem for subgroup families uniformly defined by an `NIP` formula `φ(x; y)`.
- `Subgroup.coordKer`, `Subgroup.not_shattersFamily_carrierFamily_coordKer_two`, `Subgroup.not_hasBaldwinSaxlBound_coordKer_one`, `Subgroup.hasBaldwinSaxlBound_coordKer_three`: coordinate-kernel witness at `d = 1` on `Multiplicative (ZMod 2) × Multiplicative (ZMod 2)` refuting the linear bound `1` while satisfying the primal bound `3 = 2 ^ (1 + 1) - 1`.

**Literature-linked results**

- *theorem, close match* — Definitions of family shattering, irredundant subgroup families, uniform Baldwin-Saxl intersection bounds, intersection connected components G^0_D, conjugation invariance, and carrier/coset set systems. (8 declarations; Baldwin & Saxl 1976; Poizat 2001; Simon 2015)
- *theorem, exact match* — Baldwin-Saxl theorem: every NIP formula defining a family of subgroups of G admits a uniform finite subintersection bound, proved via exponential shattering of irredundant subgroup products. (9 declarations; Baldwin & Saxl 1976; Poizat 2001; Simon 2015; Sauer 1972)

**Sources**: [Poizat 2001](https://doi.org/10.1090/surv/087), *Stable Groups*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Baldwin & Saxl 1976](https://doi.org/10.1017/s1446788700018553), *Logical stability in group theory*; [Sauer 1972](https://doi.org/10.1016/0097-3165(72)90019-2), *On the density of families of sets*; [Shelah 1972](https://doi.org/10.2140/pjm.1972.41.247), *A combinatorial problem; stability and order for models and theories in infinitary languages*


### The Łoś–Vaught Criterion, Finite-Model Rigidity, and Canonical Instantiations

`PaperLib.ModelTheory.Stability.Categoricity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/Categoricity/Basic.lean) · 37 public theorems · 1 definitions · 638 lines

This module develops the semantic completeness and elementary equivalence theory surrounding categoricity in power (`Cardinal.Categorical`) and total categoricity (`PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical`):

1. **The Łoś–Vaught Criterion**: elementary equivalence and sentence-realization agreement for models of cardinality $\kappa$ (including across independent universes via `Cardinal.lift`), Łoś–Vaught elementary equivalence and complete-theory equality for arbitrary infinite models in independent universes when $\kappa \ge \max(\aleph_0, |\mathcal{L}|)$, and unbundled Łoś–Vaught completeness criteria for $\kappa$-categorical and totally categorical theories with no finite models.
2. **Finite-Structure Rigidity and Completeness Obstructions**: preservation of finiteness, `ENat.card`, `Nat.card`, and lifted cardinalities under elementary equivalence over arbitrary (possibly uncountable) languages, first-order isomorphism rigidity of elementarily equivalent finite structures (`PaperLib.FirstOrder.Language.ElementarilyEquivalent.nonempty_equiv_of_finite`), automatic finite-power categoricity of complete theories (`PaperLib.FirstOrder.Language.Theory.IsComplete.categorical_of_lt_aleph0`), and finite-model obstructions to completeness (witnessed in particular by `(∅ : Language.empty.Theory)`).
3. **Canonical Instantiations**: elementary equivalence and complete-theory equality across independent universes for pure infinite sets over `FirstOrder.Language.empty` (specializing to $\mathbb{N}$ and $\mathbb{Z}$), nonempty models of dense linear orders without endpoints `FirstOrder.Language.dlo` (specializing to densely ordered linear orders without endpoints and concretely $\mathbb{Q}$ and $\mathbb{R}$), and models of `FirstOrder.Language.Theory.ACF p` for arbitrary $p \in \mathbb{N}$ (specializing to algebraically closed fields of characteristic $p$).

**Main declarations**

- `PaperLib.Cardinal.Categorical.elementarilyEquivalent`, `PaperLib.Cardinal.Categorical.realize_sentence_iff`, `PaperLib.Cardinal.Categorical.elementarilyEquivalent_of_lift`, `PaperLib.Cardinal.Categorical.realize_sentence_iff_of_lift`: elementary equivalence and sentence agreement at a categorical power $\kappa$ within a single universe and across independent universes.
- `PaperLib.Cardinal.Categorical.elementarilyEquivalent_of_infinite`, `PaperLib.Cardinal.Categorical.realize_sentence_iff_of_infinite`, `PaperLib.Cardinal.Categorical.completeTheory_eq_of_infinite`, `PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical.elementarilyEquivalent_of_infinite`, `PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical.completeTheory_eq_of_infinite`: Łoś–Vaught elementary equivalence and complete-theory equality for arbitrary infinite models across independent universes.
- `PaperLib.Cardinal.Categorical.isComplete_of_infinite_models`, `PaperLib.Cardinal.Categorical.isComplete_of_model_of_infinite_models`, `PaperLib.Cardinal.Categorical.isComplete_of_infinite_model_of_infinite_models`, `PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical.isComplete_of_infinite_models`, `PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical.isComplete_of_model_of_infinite_models`: unbundled Łoś–Vaught completeness criteria.
- `PaperLib.FirstOrder.Language.ElementarilyEquivalent.finite_iff`, `PaperLib.FirstOrder.Language.ElementarilyEquivalent.enatCard_eq`, `PaperLib.FirstOrder.Language.ElementarilyEquivalent.natCard_eq`, `PaperLib.FirstOrder.Language.ElementarilyEquivalent.lift_card_eq_of_finite`, `PaperLib.FirstOrder.Language.ElementarilyEquivalent.nonempty_equiv_of_finite`: cardinality preservation and isomorphism rigidity of elementarily equivalent finite structures over arbitrary languages.
- `PaperLib.FirstOrder.Language.Theory.IsComplete.categorical_of_lt_aleph0`, `PaperLib.FirstOrder.Language.Theory.IsComplete.isomorphismSpectrum_le_one_of_lt_aleph0`, `PaperLib.FirstOrder.Language.Theory.not_isComplete_of_finite_of_infinite`, `PaperLib.FirstOrder.Language.Theory.not_isComplete_of_enatCard_ne`, `PaperLib.FirstOrder.Language.Theory.not_isComplete_of_finite_of_lift_card_ne`, `PaperLib.FirstOrder.Language.Theory.not_isComplete_empty_empty`: automatic finite-power categoricity of complete theories and finite-model obstructions to completeness.
- `PaperLib.FirstOrder.Language.elementarilyEquivalent_empty_of_infinite`, `PaperLib.FirstOrder.Language.completeTheory_empty_eq_of_infinite`, `PaperLib.FirstOrder.Language.elementarilyEquivalent_empty_nat_int`, `PaperLib.FirstOrder.Language.completeTheory_empty_nat_eq_int`, `PaperLib.FirstOrder.Language.elementarilyEquivalent_dlo`, `PaperLib.FirstOrder.Language.completeTheory_dlo_eq`, `PaperLib.FirstOrder.Language.elementarilyEquivalent_order_of_denselyOrdered`, `PaperLib.FirstOrder.Language.elementarilyEquivalent_order_rat_real`, `PaperLib.FirstOrder.Language.completeTheory_order_rat_eq_real`, `PaperLib.FirstOrder.Field.elementarilyEquivalent_ACF`, `PaperLib.FirstOrder.Field.completeTheory_ACF_eq`, `PaperLib.FirstOrder.Field.elementarilyEquivalent_ring_of_isAlgClosed`: canonical Łoś–Vaught instantiations to pure infinite sets, dense linear orders without endpoints, and algebraically closed fields.

**Literature-linked results**

- *theorem, close match* — Łoś–Vaught test (Łoś 1954; Vaught 1954): κ-categoricity at an infinite cardinal κ ≥ max(ℵ₀, |L|) yields elementary equivalence of all infinite models and completeness when T has no finite models. (10 declarations; Łoś 1954)
- *theorem, close match* — Vaught's 1954 semantic completeness criterion from categoricity in power and Löwenheim–Skolem transfer, with canonical instantiations to dense linear orders without endpoints and algebraically closed fields. (12 declarations; Vaught 1954)
- *theorem, close match* — First-order isomorphism rigidity of elementarily equivalent finite structures, automatic finite-power categoricity of complete theories, and finite-versus-infinite model obstructions to completeness. (9 declarations; Marker 2002)

**Sources**: [Łoś 1954](https://doi.org/10.4064/cm-3-1-58-62), *On the categoricity in power of elementary deductive systems and some related problems*; [Vaught 1954](https://doi.org/10.1016/s1385-7258(54)50058-2), *Applications of the Löwenheim–Skolem–Tarski Theorem to Problems of Completeness and Decidability*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Categoricity in Power and Total Categoricity of First-Order Theories

`PaperLib.ModelTheory.Stability.Categoricity.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/Categoricity/Defs.lean) · 56 public theorems · 10 definitions · 729 lines

This module develops the unbundled and universe-polymorphic API for $\kappa$-categoricity (`Cardinal.Categorical`) and total categoricity (`PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical`) of first-order theories over arbitrary languages, including invariance under cardinal universe lifts, cross-universe isomorphism elimination, monotonicity under semantic consequence and theory extension, transport along first-order language equivalences (`FirstOrder.Language.LEquiv`), and explicit non-vacuity and non-tautology witnesses over the empty language and a single-flag relational language.

**Main declarations**

- `PaperLib.Cardinal.categorical_iff`, `PaperLib.Cardinal.Categorical.nonempty_equiv`, `PaperLib.Cardinal.Categorical.nonempty_equiv_of_lift`, `PaperLib.Cardinal.categorical_lift_iff`: unbundled characterization, universe-lift invariance, and cross-universe isomorphism elimination for `Cardinal.Categorical`.
- `PaperLib.Cardinal.Categorical.of_model_imp`, `PaperLib.Cardinal.categorical_congr`, `PaperLib.Cardinal.Categorical.of_models_sentence`, `PaperLib.Cardinal.categorical_iff_of_models_sentence`, `PaperLib.Cardinal.Categorical.mono`: semantic consequence invariance and theory-extension monotonicity of $\kappa$-categoricity.
- `PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical`, `PaperLib.FirstOrder.Language.Theory.isTotallyCategorical_iff`, `PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical.categorical_of_small`: total categoricity in all infinite powers $\kappa \ge \max(\aleph_0, |\mathcal{L}|)$ and semantic monotonicity/congruence laws.
- `PaperLib.FirstOrder.Language.LEquiv.onSymbols`, `PaperLib.FirstOrder.Language.LEquiv.lift_card_eq_categoricity`, `PaperLib.FirstOrder.Language.LEquiv.onTheory`, `PaperLib.FirstOrder.Language.LEquiv.equivOfReduct`, `PaperLib.Cardinal.categorical_onTheory_iff`, `PaperLib.FirstOrder.Language.Theory.isTotallyCategorical_onTheory_iff`: symbol-set and theory bijections, reduct isomorphism lifting, and invariance of categoricity along language equivalences.
- `PaperLib.FirstOrder.Language.Theory.instIsTotallyCategoricalEmpty`, `PaperLib.FirstOrder.Language.Theory.propFlagLanguage`, `PaperLib.FirstOrder.Language.Theory.propFlagSentence`, `PaperLib.FirstOrder.Language.Theory.propFlagTrueStructure`, `PaperLib.FirstOrder.Language.Theory.propFlagFalseStructure`, `PaperLib.Cardinal.categorical_singleton_propFlagSentence`, `PaperLib.FirstOrder.Language.Theory.instIsTotallyCategoricalSingletonPropFlagSentence`, `PaperLib.Cardinal.not_categorical_two_empty_propFlagLanguage`, `PaperLib.Cardinal.not_categorical_aleph0_empty_propFlagLanguage`, `PaperLib.FirstOrder.Language.Theory.not_isTotallyCategorical_empty_propFlagLanguage`: empty-language and propositional-flag witnesses on nontrivial carriers.

**Sources**: [Łoś 1954](https://doi.org/10.4064/cm-3-1-58-62), *On the categoricity in power of elementary deductive systems and some related problems*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hodges 1997, *A Shorter Model Theory*


### Relative Categoricity, the $P$-Part Theory, and Gaifman's Conjecture

`PaperLib.ModelTheory.Stability.Categoricity.RelativeCategoricity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/Categoricity/RelativeCategoricity.lean) · 68 public theorems · 24 definitions · 1,490 lines

Flags: states conjecture(s)

This module develops the foundational model-theoretic infrastructure for theories $T$ with a distinguished unary predicate symbol $P$ in a relational first-order language $\mathcal{L}$, together with the definitions of relative categoricity, the Gaifman property ($P$-existence), and the open conjecture attributed to Gaifman:

1. **The $P$-Part Substructure and Relativization**: `PaperLib.FirstOrder.Language.pCarrier` and `PaperLib.FirstOrder.Language.pSubstructure` define the subset and $\mathcal{L}$-substructure $M^P$ determined by $P(M)$ when $\mathcal{L}$ is relational. Syntactic relativization `PaperLib.FirstOrder.Language.BoundedFormula.relativizeP` (and `PaperLib.FirstOrder.Language.Sentence.relativizeP`) commutes with realization in $M^P$ (`PaperLib.FirstOrder.Language.BoundedFormula.realize_relativizeP_iff`), showing that elementary substructures $S \preceq M$ restrict to elementary substructures $S^P \preceq M^P$.
2. **Infinite Predicates and the Relativized Theory $T^P$**: `PaperLib.FirstOrder.Language.Theory.PInfinite` formalizes that $P$ is infinite in models of $T$, and `PaperLib.FirstOrder.Language.Theory.pPartTheory` defines $T^P = \{ \sigma \mid T \models \sigma^P \}$. For a complete theory $T$ in which $P$ is infinite, $T^P$ is complete, inherits quantifier elimination from $T$, forces $P(x)$ universally in all its models, and has only infinite models.
3. **Relative Categoricity, the Gaifman Property, and Gaifman's Conjecture**: `PaperLib.FirstOrder.Language.Theory.IsRelativelyCategorical`, `PaperLib.FirstOrder.Language.Theory.IsRelativelyKappaCategorical`, and `PaperLib.FirstOrder.Language.Theory.IsRelativelyKappaKappaCategorical` formalize relative categoricity along $\mathcal{L}$-isomorphisms $M_1^P \simeq_{\mathcal{L}} M_2^P$, including universe-lift invariance and monotonicity. `PaperLib.FirstOrder.Language.Theory.HasGaifmanProperty` formalizes the Gaifman property ($P$-existence), `PaperLib.FirstOrder.Language.Theory.GaifmanConjecture` defines the open conjecture of Gaifman (1974) as a canonical `Prop` predicate with conditional corollaries, and explicit witnesses verify non-vacuity and sharpness.

**Main declarations**

- `PaperLib.FirstOrder.Language.pCarrier`, `PaperLib.FirstOrder.Language.pSubstructure`, `PaperLib.FirstOrder.Language.pSubstructureEquivOfEquiv`.
- `PaperLib.FirstOrder.Language.BoundedFormula.relativizeP`, `PaperLib.FirstOrder.Language.Sentence.relativizeP`, `PaperLib.FirstOrder.Language.BoundedFormula.realize_relativizeP_iff`, `PaperLib.FirstOrder.Language.Sentence.realize_relativizeP_iff`, `PaperLib.FirstOrder.Language.ElementarySubstructure.pSubstructureMap`.
- `PaperLib.FirstOrder.Language.Theory.PInfinite`, `PaperLib.FirstOrder.Language.Theory.pPartTheory`, `PaperLib.FirstOrder.Language.Theory.PInfinite.model_pPartTheory`, `PaperLib.FirstOrder.Language.Theory.PInfinite.isComplete_pPartTheory`, `PaperLib.FirstOrder.Language.Theory.PInfinite.hasQuantifierElimination_pPartTheory`, `PaperLib.FirstOrder.Language.Theory.forall_relMap_of_model_pPartTheory`, `PaperLib.FirstOrder.Language.Theory.PInfinite.infinite_of_model_pPartTheory`.
- `PaperLib.FirstOrder.Language.Theory.IsRelativelyCategorical`, `PaperLib.FirstOrder.Language.Theory.IsRelativelyKappaCategorical`, `PaperLib.FirstOrder.Language.Theory.IsRelativelyKappaKappaCategorical`, `PaperLib.FirstOrder.Language.Theory.HasGaifmanProperty`, `PaperLib.FirstOrder.Language.Theory.GaifmanConjecture`.

**Literature-linked results**

- *conjecture, close match* — Gaifman's conjecture asking whether every relatively categorical complete theory over a countable relational language satisfies the Gaifman P-existence property (every model of T^P arises as M^P for some M ⊨ T). (4 declarations; Gaifman 1974)
- *theorem, close match* — Syntactic relativization lemma for relational languages, preservation of elementary substructures on M^P, and completeness and quantifier-elimination inheritance for the relativized theory T^P. (8 declarations; Hodges 1993)

**Sources**: [Gaifman 1974](https://doi.org/10.1090/pspum/025/9940), *Operations on relational structures, functors and classes. I*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Ryll–Nardzewski's Theorem and Oligomorphic Automorphism Groups

`PaperLib.ModelTheory.Stability.Categoricity.RyllNardzewski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/Categoricity/RyllNardzewski.lean) · 42 public theorems · 6 definitions · 1,015 lines

This module formalizes Ryll–Nardzewski's characterization (independently due to Engeler and Svenonius) of $\aleph_0$-categorical complete first-order theories over countable languages, together with language-cardinally-unrestricted Stone-space, Lindenbaum–Tarski, atomicity, $\aleph_0$-saturation, homogeneity, and automorphism-orbit bridges:

1. **Tuple Automorphism Orbits and Formula Equivalence Modulo $T$**: `PaperLib.FirstOrder.Language.tupleAutOrbitSetoid` defines the $\mathrm{Aut}_L(M)$-orbit equivalence relation on $I$-tuples $I \to M$, functorial under `FirstOrder.Language.Equiv`, preserving `ElementarilyEquivalentOnTuples` and `Theory.typeOf`. `PaperLib.FirstOrder.Language.Theory.formulaEquivSetoid` defines $T$-equivalence on finitary bounded $n$-formulas $L.\mathrm{BoundedFormula}\ \mathrm{Empty}\ n$.
2. **Stone Isolation, Lindenbaum–Tarski Quotients, and Orbit Finiteness**: Over arbitrary languages (without any cardinality restriction on $L$), finiteness of the Stone space `T.CompleteType α` is equivalent to universal Stone-space isolation (`PaperLib.FirstOrder.Language.Theory.CompleteType.finite_iff_forall_isIsolated`), finiteness of the Lindenbaum–Tarski quotient `Quotient (formulaEquivSetoid T n)` is equivalent to finiteness of `T.CompleteType (Fin n)` (`PaperLib.FirstOrder.Language.Theory.finite_formulaEquivSetoid_iff`), and over a complete theory $T$ finiteness of `Quotient (tupleAutOrbitSetoid L M (Fin n))` on any nonempty model $M \models T$ implies finiteness of `T.CompleteType (Fin n)` (`Theory.IsComplete.finite_completeType_of_finite_tupleAutOrbitSetoid` under `PaperLib.FirstOrder.Language`).
3. **Consequences of Finite Stone Spaces and Ryll–Nardzewski's Theorem**: Over arbitrary languages, if `T` is complete and `T.CompleteType (Fin n)` is finite for all `n`, every nonempty model `M ⊨ T` is atomic, every model `M ⊨ T` is $\aleph_0$-saturated, `T` is $\aleph_0$-categorical in every universe, and every countable model `M ⊨ T` is strongly elementarily $\aleph_0$-homogeneous, with `Quotient (tupleAutOrbitSetoid L M (Fin n)) ≃ T.CompleteType (Fin n)` finite whenever `M` is countable and nonempty. Over countable languages, establishes the full eight-way equivalence (uniformly covering both finite and infinite models of complete theories), specialized to countable nonempty structures in `categorical_aleph0_completeTheory_iff_forall_finite_tupleAutOrbitSetoid` (under `PaperLib.FirstOrder.Language`) and witnessed on $(\mathbb{Q}, \le)$, finite nonempty structures, and $(\mathbb{Z}, \le)$.

**Main declarations**

- `PaperLib.FirstOrder.Language.tupleAutOrbitSetoid`, `PaperLib.FirstOrder.Language.Equiv.tupleAutOrbitEquiv`, `PaperLib.FirstOrder.Language.Theory.formulaEquivSetoid`.
- `PaperLib.FirstOrder.Language.Theory.CompleteType.isIsolated_of_finite`, `PaperLib.FirstOrder.Language.Theory.CompleteType.finite_of_forall_isIsolated`, `PaperLib.FirstOrder.Language.Theory.CompleteType.finite_iff_forall_isIsolated`, `PaperLib.FirstOrder.Language.Theory.formulaEquivToCompleteTypeSet`, `PaperLib.FirstOrder.Language.Theory.completeTypeToFormulaEquivSet`, `PaperLib.FirstOrder.Language.Theory.finite_formulaEquivSetoid_iff`.
- `PaperLib.FirstOrder.Language.IsAtomicStructure.of_forall_finite_completeType`, `PaperLib.FirstOrder.Language.IsLambdaSaturated.aleph0_of_forall_finite_completeType`.
- Under `PaperLib.FirstOrder.Language.Theory.IsComplete`: `finite_completeType_of_finite_tupleAutOrbitSetoid`, `categorical_aleph0_of_forall_finite_completeType`, `isStronglyElementarilyHomogeneous_of_forall_finite_completeType`, `tupleAutOrbitEquivCompleteType`, `finite_tupleAutOrbitSetoid_of_forall_finite_completeType`, `isIsolated_of_categorical_aleph0`, `isIsolated_of_forall_isLambdaSaturated_aleph0`, `ryllNardzewski_tfae`, `categorical_aleph0_iff_forall_finite_completeType`, `categorical_aleph0_iff_forall_isIsolated`, `categorical_aleph0_iff_forall_finite_formulaEquivSetoid`, `categorical_aleph0_iff_forall_isLambdaSaturated_aleph0`.
- Under `PaperLib.FirstOrder.Language`: `categorical_aleph0_completeTheory_iff_forall_finite_tupleAutOrbitSetoid`, `finite_tupleAutOrbitSetoid_order_rat`, `finite_tupleAutOrbitSetoid_of_finite`, `categorical_aleph0_completeTheory_of_finite`, `infinite_tupleAutOrbitSetoid_order_int_two`, `not_categorical_aleph0_completeTheory_order_int`.

**Literature-linked results**

- *theorem, close match* — Ryll–Nardzewski–Engeler–Svenonius characterization of ℵ₀-categorical complete theories over countable languages via finite n-type Stone spaces, universal isolation, finite Lindenbaum–Tarski algebras, ℵ₀-saturation of countable models, and oligomorphic automorphism groups. (6 declarations; Engeler 1959)
- *theorem, close match* — Svenonius's independent 1959 characterization of ℵ₀-categoricity via finite automorphism orbit counts on n-tuples and isolated complete n-types. (5 declarations; Svenonius 1959)
- *theorem, close match* — Oligomorphic action of Aut_L(M) on M^n, bijection between Aut_L(M)-orbits and complete n-types on countable ℵ₀-categorical models, oligomorphicity of Aut(ℚ, ≤), and non-ℵ₀-categoricity of (ℤ, ≤). (9 declarations; Cameron 1990)

**Sources**: [Engeler 1959](https://doi.org/10.1002/malq.19590051411), *Äquivalenzklassen von n‐Tupeln*; [Svenonius 1959](https://doi.org/10.1111/j.1755-2567.1959.tb00294.x), *ℵ0-categoricity in first-order predicate calculus*; [Cameron 1990](https://doi.org/10.1017/cbo9780511549809), *Oligomorphic Permutation Groups*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Fixed-Carrier Model Classes and the Isomorphism Spectrum

`PaperLib.ModelTheory.Stability.Categoricity.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/Categoricity/Spectrum.lean) · 65 public theorems · 12 definitions · 1,022 lines

This module formalizes fixed-carrier nonempty model classes and the cardinal isomorphism spectrum $I(T, \kappa)$ (`PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum`) of a first-order theory $T$ over an arbitrary language $\mathcal{L}$, together with invariance under carrier bijections, cardinal universe lifts, and language equivalences, monotonicity under model-class inclusion and theory extension, exact characterizations of $\kappa$-categoricity and total categoricity via $I(T, \kappa) \le 1$ and $I(T, \kappa) = 1$, and exact spectral evaluations over the empty language and the single-flag relational language.

**Main declarations**

- `PaperLib.FirstOrder.Language.Theory.CarrierModel`, `PaperLib.FirstOrder.Language.Theory.carrierModelIsoSetoid`, `PaperLib.FirstOrder.Language.Theory.CarrierModelClasses`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum`: fixed-carrier nonempty models of $T$ on a carrier $V$, their first-order isomorphism setoid and quotient, and the cardinal isomorphism spectrum $I(T, \kappa)$.
- `PaperLib.FirstOrder.Language.Theory.carrierModelEquivOfEquiv`, `PaperLib.FirstOrder.Language.Theory.carrierModelClassesEquivOfEquiv`, `PaperLib.FirstOrder.Language.Theory.card_carrierModelClasses_eq_isomorphismSpectrum`, `PaperLib.FirstOrder.Language.Theory.lift_card_carrierModelClasses_eq_lift_isomorphismSpectrum`, `PaperLib.FirstOrder.Language.Theory.lift_isomorphismSpectrum`: transport of fixed-carrier models and isomorphism classes along carrier bijections, evaluation on arbitrary carriers of cardinality $\kappa$, and invariance under cardinal universe lifts.
- `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_zero`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_eq_zero_iff`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_ne_zero_iff`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_pos_iff`: zero-cardinal boundary $I(T, 0) = 0$ and emptiness/positivity characterizations of $I(T, \kappa)$.
- `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_le_of_model_imp`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_congr`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_le_of_models_sentence`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_eq_of_models_sentence`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_anti`: monotonicity and invariance of $I(T, \kappa)$ under model inclusion, semantic entailment, and theory extension.
- `PaperLib.FirstOrder.Language.LEquiv.carrierModelEquiv`, `PaperLib.FirstOrder.Language.LEquiv.carrierModelClassesEquiv`, `PaperLib.FirstOrder.Language.LEquiv.lift_isomorphismSpectrum_onTheory`, `PaperLib.FirstOrder.Language.LEquiv.isomorphismSpectrum_onTheory`: reduct bijections on fixed-carrier models and isomorphism classes, and invariance of $I(T, \kappa)$ along language equivalences.
- `PaperLib.Cardinal.categorical_iff_subsingleton_carrierModelClasses`, `PaperLib.Cardinal.categorical_iff_isomorphismSpectrum_le_one`, `PaperLib.FirstOrder.Language.Theory.isTotallyCategorical_iff_isomorphismSpectrum_le_one`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_eq_one_iff`, `PaperLib.Cardinal.categorical_iff_isomorphismSpectrum_eq_one_of_infinite_model`: spectral characterizations of $\kappa$-categoricity ($I(T, \kappa) \le 1$, and $I(T, \kappa) = 1$ under Löwenheim–Skolem existence) and total categoricity.
- `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_empty_language_of_ne_zero`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_empty_infiniteTheory_of_aleph0_le`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_empty_infiniteTheory_of_lt_aleph0`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_singleton_propFlagSentence_of_ne_zero`, `PaperLib.FirstOrder.Language.Theory.propFlagEmptyCarrierModelClassesEquivBool`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_empty_propFlagLanguage_of_ne_zero`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_empty_propFlagLanguage_two`, `PaperLib.FirstOrder.Language.Theory.isomorphismSpectrum_empty_propFlagLanguage_aleph0`: exact spectral evaluations over `Language.empty` and `propFlagLanguage`.

**Literature-linked results**

- *theorem, close match* — Basic properties of the uncountable and countable model spectrum function I(T, κ): monotonicity under theory extension, semantic invariance, and invariance under language equivalences. (6 declarations; Hodges 1993)

**Sources**: [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Definable and Algebraic Closures and Strongly Minimal Pregeometries

`PaperLib.ModelTheory.Stability.DefinableClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/DefinableClosure.lean) · 66 public theorems · 8 definitions · 979 lines

Model-theoretic definable closure (`FirstOrder.Language.dcl`) and algebraic closure (`FirstOrder.Language.acl`) as finitary `ClosureOperator (Set M)` instances on single-sorted first-order structures, minimal (`FirstOrder.Language.IsMinimal`) and strongly minimal (`FirstOrder.Language.IsStronglyMinimal`) structures, compactness characterization across `Type (max u v w)`, and Zilber–Baldwin–Lachlan algebraic-closure pregeometries.

**Main declarations**

- `FirstOrder.Language.fiberCardLeFormula`, `FirstOrder.Language.dcl`, `FirstOrder.Language.acl`, `FirstOrder.Language.realize_fiberCardLeFormula_iff_encard_le`: pigeonhole fiber-cardinality formula and model-theoretic definable and algebraic closure operators.
- `FirstOrder.Language.isFinitary_dcl`, `FirstOrder.Language.isFinitary_acl`, `FirstOrder.Language.dcl_le_acl`, `FirstOrder.Language.dcl_acl`, `FirstOrder.Language.acl_dcl`, `FirstOrder.Language.Substructure.closure_subset_dcl`, `FirstOrder.Language.ElementarySubstructure.dcl_eq`, `FirstOrder.Language.ElementarySubstructure.acl_eq`, `FirstOrder.Language.ElementaryEmbedding.image_dcl`, `FirstOrder.Language.ElementaryEmbedding.image_acl`: closure laws and elementary invariance.
- `FirstOrder.Language.IsMinimal`, `FirstOrder.Language.IsStronglyMinimal`, `FirstOrder.Language.hasSteinitzExchange_acl_of_forall_definable₁`, `FirstOrder.Language.isPregeometry_acl_of_forall_definable₁`, `FirstOrder.Language.IsMinimal.isPregeometry_acl`, `FirstOrder.Language.IsStronglyMinimal.isPregeometry_acl`, `FirstOrder.Language.ElementarilyEquivalent.isStronglyMinimal_iff`, `FirstOrder.Language.IsStronglyMinimal.withConstants`, `FirstOrder.Language.isStronglyMinimal_iff_forall_elementarilyEquivalent_isMinimal`: minimal and strongly minimal structures, compactness characterization, and `acl` pregeometries.

**Literature-linked results**

- *theorem, exact match* — Definitions of bounded-fiber cardinality formulas, model-theoretic definable closure dcl and algebraic closure acl, minimal structures, and strongly minimal structures. (5 declarations; Baldwin & Lachlan 1971; Marker 2002; Tent & Ziegler 2012; Pillay 1996)
- *theorem, exact match* — Finitarity, idempotence, mutual absorption, elementary-substructure closedness, elementary-embedding functoriality, and automorphism fixpoint/orbit properties of dcl and acl. (11 declarations; Marker 2002; Tent & Ziegler 2012; Hodges 1993)
- *theorem, exact match* — Steinitz exchange for algebraic closure in minimal and strongly minimal structures (the Baldwin-Lachlan pregeometry) and characterization of strong minimality as minimality across all elementarily equivalent structures. (8 declarations; Baldwin & Lachlan 1971; Marker 2002; Tent & Ziegler 2012; Pillay 1996)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Baldwin & Lachlan 1971](https://doi.org/10.2307/2271517), *On strongly minimal sets*


### Abstract Ternary Independence, Weight, and Regular Types

`PaperLib.ModelTheory.Stability.Independence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/Independence.lean) · 172 public theorems · 20 definitions · 1,219 lines

Kim–Pillay and Adler axiomatic calculus of ternary independence relations `Ind : Set U → Set U → Set U → Prop` (`Ind A B C` denoting $A \mathrel{\downarrow}_C B$, "`A` is independent from `B` over `C`"): weak orthogonality, finite pre-weight and exact weight over a base, regular and base-regular loci, the pregeometry induced by forking closure on a regular locus, the Weight One theorem for base-regular realizations, set-theoretic models separating `IsNormal`, and infinite-carrier witnesses on `ℕ`.

**Main declarations**

- `FirstOrder.Independence.IsBaseReflexive`, `FirstOrder.Independence.IsRightMonotone`, `FirstOrder.Independence.IsBaseMonotone`, `FirstOrder.Independence.IsRightTransitive`, `FirstOrder.Independence.IsSymmetric`, `FirstOrder.Independence.HasFiniteCharacter`, `FirstOrder.Independence.IsAbstractIndependence`, `FirstOrder.Independence.IsNormal`.
- `FirstOrder.Independence.IsAbstractIndependence.isNormal_iff_forall_union_base`, `FirstOrder.Independence.IsAbstractIndependence.right_trans_of_isNormal`, `FirstOrder.Independence.disjointIndependence`, `FirstOrder.Independence.unnormalIndependence`.
- `FirstOrder.Independence.AreWeaklyOrthogonal`, `FirstOrder.Independence.HasPreWeightGe`, `FirstOrder.Independence.HasWeightLe`, `FirstOrder.Independence.HasWeight`, `FirstOrder.Independence.IsNonAlgebraicLocus`, `FirstOrder.Independence.forkingClosure`, `FirstOrder.Independence.IsRegularLocus`, `FirstOrder.Independence.IsBaseRegularLocus`.
- `FirstOrder.Independence.HasWeight.eq_of_hasWeight`, `FirstOrder.Independence.hasWeight_disjointIndependence_card`, `FirstOrder.Independence.IsRegularLocus.forkingClosureOperator`, `FirstOrder.Independence.IsRegularLocus.isPregeometry_forkingClosureOperator`, `FirstOrder.Independence.IsRegularLocus.forkingMatroid`, `FirstOrder.Independence.IsRegularLocus.toClosureOperator_forkingMatroid`, `FirstOrder.Independence.IsBaseRegularLocus.isRegularLocus`, `FirstOrder.Independence.IsBaseRegularLocus.hasWeight_one_singleton`.

**Literature-linked results**

- *theorem, exact match* — Kim-Pillay and Adler axioms for ternary independence relations on subsets, right normality, and canonical set-disjointness models. (10 declarations; Kim & Pillay 1997; Adler 2009; Casanovas 2011; Tent & Ziegler 2012)
- *theorem, close match* — Definitions of weak orthogonality, pre-weight and weight over a base, non-algebraic, regular, and base-regular loci, and the induced forking closure operator and matroid on a regular locus. (10 declarations; Pillay 1996; Shelah 1978; Tent & Ziegler 2012)
- *theorem, close match* — Full transitivity under normality, separation of normality from the six base axioms, uniqueness of weight, the finitary Steinitz pregeometry of forking closure on regular loci, and exact weight 1 of base-regular realizations. (12 declarations; Kim & Pillay 1997; Adler 2009; Pillay 1996; Tent & Ziegler 2012)

**Sources**: [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*; [Casanovas 2011](https://doi.org/10.1017/cbo9781139003728), *Simple Theories and Hyperimaginaries*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Kim & Pillay 1997](https://doi.org/10.1016/s0168-0072(97)00019-5), *Simple theories*; [Adler 2009](https://doi.org/10.1142/s0219061309000811), *A geometric introduction to forking and thorn-forking*; [Shelah 1978](https://doi.org/10.1016/s0049-237x(08)x7005-3), *Classification Theory*


### Modular Pregeometries, Ternary Closure Independence, and Examples

`PaperLib.ModelTheory.Stability.ModularPregeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/ModularPregeometry.lean) · 93 public theorems · 11 definitions · 1,310 lines

This module develops relativisation and restriction of closure operators and pregeometries, the ternary closure-independence relation `c.AreIndependentOver A B C` (`c (A ∪ C) ∩ c (B ∪ C) = c C`), pregeometry basis independence over closed sets, finite codimension, modular pregeometries (`ClosureOperator.IsModular`), their three-way equivalence with modular spanning and base monotonicity, finite-codimension intersection stability, modular moving, canonical degenerate, linear-span, and projective examples, and counterexamples separating modularity from unconditional intersection independence and unqualified spanning.

**Main declarations**

- **Relativisation & restriction**: `ClosureOperator.relativize`, `ClosureOperator.restrict`, `IsPregeometry.relativize`, `IsPregeometry.matroid_relativize_eq`, `IsPregeometry.restrict`.
- **Ternary closure independence**: `ClosureOperator.AreIndependentOver`, `ClosureOperator.HasBaseMonotonicity`, `AreIndependentOver.relativize_iff`, and the closure independence calculus (`_self_right`, `_self_left`, `_union_right_iff`, `_comm`, `mono_left`, `mono_right`, `trans`).
- **Basis independence & codimension**: `IsPregeometry.areIndependentOver_closure_of_isBasisOver`, `ClosureOperator.HasFiniteCodimension`, `hasFiniteCodimension_iff_exists_finite_closure`, `IsPregeometry.exists_closed_hasFiniteCodimension_areIndependentOver_empty`.
- **Modularity & consequences**: `ClosureOperator.IsModular`, `ClosureOperator.HasModularSpanning`, `IsPregeometry.isModular_iff_hasBaseMonotonicity`, `IsPregeometry.isModular_iff_hasModularSpanning`, `isModular_iff_hasModularSpanning_nonempty`, `IsModular.relativize`, `IsModular.not_areIndependentOver_insert_of_mem_closure_union`, `IsModular.hasFiniteCodimension_inter`, `IsModular.hasFiniteCodimension_iInter`, `IsModular.areIndependentOver_union_right_iff_union_left`.
- **Examples & counterexamples**: `ClosureOperator.IsDegenerate`, `isModular_id`, `Submodule.spanClosure`, `Submodule.isModular_spanClosure`, `Projectivization.projClosure`, `Projectivization.isModular_projClosure`, `ClosureOperator.areIndependentOver_inter_self`, `ClosureOperator.uniformThreeFour`, `not_isModular_uniformThreeFour`, `not_unmodifiedModularSpanning_id_fin_four`, `not_areIndependentOver_union_right_of_union_left_spanClosure`.

**Literature-linked results**

- *theorem, exact match* — Definitions of localized/restricted closure operators, ternary closure independence, base monotonicity, finite codimension, modular and degenerate pregeometries, linear and projective span closures, and the U_{3,4} uniform matroid closure. (11 declarations; Pillay 1996; Tent & Ziegler 2012; Marker 2002; Oxley 2011)
- *theorem, exact match* — Three-way characterization of modular pregeometries via dimension additivity, modular spanning, and base monotonicity of closure independence, intersection stability of finite-codimension closed sets, modularity of vector/projective geometries, and non-modularity of U_{3,4}. (12 declarations; Pillay 1996; Tent & Ziegler 2012; Marker 2002; Oxley 2011)

**Sources**: [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*


### Cantor–Bendixson and Morley Rank on Boolean Algebras

`PaperLib.ModelTheory.Stability.MorleyRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MorleyRank.lean) · 48 public theorems · 3 definitions · 585 lines

Point-free inductive Cantor–Bendixson / Morley rank and Morley degree on arbitrary Boolean algebras, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): recursive splitting rank lower bounds `BooleanAlgebra.MorleyRankGe`, exact Morley rank `BooleanAlgebra.HasMorleyRank`, exact Morley degree `BooleanAlgebra.HasMorleyDegree`, order isomorphism invariance, upward monotonicity, downward rank persistence, the ultrametric binary and finite-supremum join laws, uniqueness and maximum join formulas for exact Morley rank, existence and uniqueness of Morley degree for ranked elements, rank `(0, 1)` of atoms, and concrete `[Nontrivial]` rank and degree witnesses on `Set (Fin 2)` and `Set ℕ`.

**Main definitions**

- `BooleanAlgebra.MorleyRankGe`: inductive Morley rank lower bound `RM(x) ≥ n` on a Boolean algebra.
- `BooleanAlgebra.HasMorleyRank`: exact Morley rank `RM(x) = n`, defined as `MorleyRankGe n x ∧ ¬ MorleyRankGe (n + 1) x`.
- `BooleanAlgebra.HasMorleyDegree`: exact Morley rank `n` and Morley degree `d ≥ 1`, witnessed by a maximal finite size of pairwise disjoint rank-`≥ n` tuples below `x`.

**Main results**

- **Order-isomorphism invariance**: `OrderIso.morleyRankGe_iff`, `OrderIso.hasMorleyRank_iff`, `OrderIso.hasMorleyDegree_iff`.
- **Monotonicity, persistence, and ultrametric join laws**: `BooleanAlgebra.MorleyRankGe.mono`, `BooleanAlgebra.MorleyRankGe.of_succ`, `BooleanAlgebra.MorleyRankGe.anti_left`, `BooleanAlgebra.not_morleyRankGe_bot`, `BooleanAlgebra.not_hasMorleyRank_bot`, `BooleanAlgebra.morleyRankGe_sup_iff`, `BooleanAlgebra.morleyRankGe_finset_sup_iff`, `BooleanAlgebra.HasMorleyRank.unique`, `BooleanAlgebra.HasMorleyRank.sup_max`, `BooleanAlgebra.HasMorleyRank.sup_self`.
- **Morley degree, atoms, and witnesses**: `BooleanAlgebra.HasMorleyDegree.hasMorleyRank`, `BooleanAlgebra.hasMorleyRank_iff_existsUnique_hasMorleyDegree`, `BooleanAlgebra.HasMorleyDegree.unique`, `BooleanAlgebra.HasMorleyDegree.unique_pair`, `BooleanAlgebra.HasMorleyRank.exists_hasMorleyDegree`, `IsAtom.hasMorleyDegree_zero_one`, `IsAtom.hasMorleyRank_zero`, `BooleanAlgebra.hasMorleyDegree_univ_fin_two`, `BooleanAlgebra.hasMorleyRank_univ_fin_two`, `BooleanAlgebra.morleyRankGe_one_univ_nat`, `BooleanAlgebra.not_hasMorleyRank_zero_univ_nat`.

**Literature-linked results**

- *theorem, close match* — Boolean-algebraic definitions of finite Morley rank lower bounds RM(a) >= n, exact Morley rank RM(a) = n, and Morley degree dM(a) = d. (3 declarations; Morley 1965; Baldwin & Lachlan 1971; Marker 2002; Tent & Ziegler 2012)
- *theorem, exact match* — Monotonicity, finite-join ultrametric law RM(a v b) = max(RM(a), RM(b)), uniqueness of Morley rank and degree, and existence of a unique positive finite Morley degree for every element of finite Morley rank. (12 declarations; Morley 1965; Baldwin & Lachlan 1971; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Poizat 2000](https://doi.org/10.1007/978-1-4419-8622-1), *A Course in Model Theory*; [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*; [Baldwin & Lachlan 1971](https://doi.org/10.2307/2271517), *On strongly minimal sets*


### Mutual Algebraicity of First-Order Formulas and Structures

`PaperLib.ModelTheory.Stability.MutualAlgebraicity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MutualAlgebraicity/Basic.lean) · 57 public theorems · 8 definitions · 1,448 lines

Foundations of Laskowski's theory of mutual algebraicity for first-order formulas and structures over an arbitrary language `L`:

- Mutually algebraic formulas (`Formula.IsMutuallyAlgebraicWithBound`, `Formula.IsMutuallyAlgebraic`) and closure under subsingleton variable types, `⊥`, `⊔`, `⊓`, surjective relabelings, constant substitutions, and existential projection (`exs`, `iExs`).
- Boolean combinations (`Formula.IsBooleanCombinationOfMutuallyAlgebraic`), arbitrary relabelings, DNF into mutually algebraic literals, and `Structure.IsMutuallyAlgebraic`.
- Benchmark witnesses: unary relational/constant structures (`isMutuallyAlgebraic_of_unary`), `(ℕ, Succ)` on `unarySuccLanguage` (`isMutuallyAlgebraic_nat_succ`), and `(ℚ, ≤)` (`not_isMutuallyAlgebraic_rat_order`).

**Main declarations**

- `PaperLib.FirstOrder.Language.Formula.IsMutuallyAlgebraicWithBound`, `PaperLib.FirstOrder.Language.Formula.IsMutuallyAlgebraic`, `PaperLib.FirstOrder.Language.Formula.IsBooleanCombinationOfMutuallyAlgebraic`, `PaperLib.FirstOrder.Language.Structure.IsMutuallyAlgebraic`
- `PaperLib.FirstOrder.Language.exists_dnf_of_isQF`, `PaperLib.FirstOrder.Language.exists_qf_of_elim_literal_conj`, `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_of_qf_of_atomic`
- `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_of_unary`, `PaperLib.FirstOrder.Language.succPow`, `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_nat_succ`, `PaperLib.FirstOrder.Language.Structure.not_isMutuallyAlgebraic_rat_order`

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Laskowski 2013](https://doi.org/10.2178/jsl.7801120), *Mutually algebraic structures and expansions by predicates*; [Laskowski & Terry 2020](https://doi.org/10.1215/00294527-2020-0004), *Uniformly Bounded Arrays and Mutually Algebraic Structures*


### Pairwise Disjoint Families and Positive-Conjunction Criterion

`PaperLib.ModelTheory.Stability.MutualAlgebraicity.DisjointTuples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MutualAlgebraicity/DisjointTuples.lean) · 4 public theorems · 1 definitions · 349 lines

Laskowski's disjoint-tuples lemma (`lemma:ma2`, Laskowski 2009 Lemma 3.1) and the Laskowski--Terry positive-conjunction mutual algebraicity lemma (`lemma:ma1`, Laskowski--Terry 2020 Lemma A.1), together with the elementary dichotomy between `N` pairwise-disjoint tuples and a finite coordinate-hitting cover for arbitrary sets of `n`-tuples.

**Main declarations**

- `PaperLib.FirstOrder.Language.Formula.exists_pairwiseDisjoint_or_finite_cover`: any `S : Set (Fin n → M)` either contains `N` pairwise-disjoint tuples or intersects some finite `F : Finset M` at every element of `S`.
- `PaperLib.FirstOrder.Language.Formula.exists_pairwiseDisjoint_of_infinite`: every mutually algebraic formula with an infinite solution set admits an infinite pairwise-disjoint sequence of solutions.
- `PaperLib.FirstOrder.Language.Formula.isMutuallyAlgebraic_posConj_of_pairwiseDisjoint`: if a conjunction `⋀ pos ∧ ⋀ ¬ neg` of mutually algebraic literals is mutually algebraic and admits an infinite pairwise-disjoint sequence of solutions, then its positive part `⋀ pos` is already mutually algebraic.
- `PaperLib.FirstOrder.Language.Formula.isMutuallyAlgebraic_posConj_of_infinite`: variant assuming only that the full literal conjunction has an infinite solution set.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Laskowski 2013](https://doi.org/10.2178/jsl.7801120), *Mutually algebraic structures and expansions by predicates*; [Laskowski & Terry 2020](https://doi.org/10.1215/00294527-2020-0004), *Uniformly Bounded Arrays and Mutually Algebraic Structures*


### Existential QF-MA Domination and Definitional Invariance for Mutual Algebraicity

`PaperLib.ModelTheory.Stability.MutualAlgebraicity.ExistentialDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MutualAlgebraicity/ExistentialDomination.lean) · 5 public theorems · 1 definitions · 533 lines

This module establishes the existential quantifier-free mutually algebraic domination theorem (every mutually algebraic `L[[M]]`-formula over a mutually algebraic structure is implied by an existential formula whose matrix is quantifier-free and mutually algebraic) and proves that structural mutual algebraicity is invariant under model translation across definitionally equivalent theories.

**Main declarations**

- `PaperLib.FirstOrder.Language.Formula.exists_exQF_isMutuallyAlgebraic_of_imp`: if `M` is mutually algebraic and `φ : L[[M]].Formula (Fin n)` is mutually algebraic over `M`, then there exist `m : ℕ` and a quantifier-free `θ : L[[M]].Formula (Fin n ⊕ Fin m)` such that `θ.iExs (Fin m)` is mutually algebraic over `M` and `φ` implies `θ.iExs (Fin m)` in `M`.
- `PaperLib.FirstOrder.Language.Theory.translateFormulaWithParams`: parameter-preserving translation of `L₂[[M]]`-formulas to `L₁[[M]]`-formulas along a common definitional extension.
- `PaperLib.FirstOrder.Language.Theory.realize_translateFormulaWithParams_iff`, `PaperLib.FirstOrder.Language.Theory.isMutuallyAlgebraic_translateFormulaWithParams_iff`, `PaperLib.FirstOrder.Language.Theory.isBC_translateFormulaWithParams`: satisfaction and mutual algebraicity preservation for `translateFormulaWithParams`.
- `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_translatedStructure_iff`: invariance of `Structure.IsMutuallyAlgebraic` under `Theory.translatedStructure` across definitionally equivalent theories.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Laskowski & Terry 2020](https://doi.org/10.1215/00294527-2020-0004), *Uniformly Bounded Arrays and Mutually Algebraic Structures*; [Laskowski 2013](https://doi.org/10.2178/jsl.7801120), *Mutually algebraic structures and expansions by predicates*; [Guingona & Laskowski 2015](https://doi.org/10.1215/00294527-3132815), *Characterizing Model Completeness Among Mutually Algebraic Structures*


### Existential Quantifier Elimination for Mutual Algebraicity

`PaperLib.ModelTheory.Stability.MutualAlgebraicity.ExistentialQE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MutualAlgebraicity/ExistentialQE.lean) · 14 public theorems · 6 definitions · 1,447 lines

This module establishes Laskowski's existential quantifier elimination theorem for mutually algebraic structures (Laskowski 2009, Theorem 4.2): over any mutually algebraic `L`-structure `M`, every `L[[M]]`-formula is equivalent in `M` to a Boolean combination of relabeled existential formulas `∃ z_0 … z_{k-1}, θ` where `θ` is quantifier-free and mutually algebraic on all variables.

**Main declarations**

- `PaperLib.FirstOrder.Language.Formula.IsBCExistentialQFMA`: inductive predicate for Boolean combinations of relabeled existential formulas `∃ z_0 … z_{k-1}, θ` with `θ` quantifier-free and mutually algebraic on all `m + k` variables.
- `PaperLib.FirstOrder.Language.Formula.exists_isBCExistentialQFMA_of_elim_literal_conj`: one-variable existential elimination over conjunctions of existential QF-MA literals.
- `PaperLib.FirstOrder.Language.Formula.exists_isBCExistentialQFMA_of_boundedFormula`: Laskowski's existential quantifier elimination theorem (Theorem 4.2) for bounded formulas.
- `PaperLib.FirstOrder.Language.Structure.exists_isBCExistentialQFMA`: Laskowski's existential quantifier elimination theorem (Theorem 4.2) for formulas on `Fin n`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Laskowski 2013](https://doi.org/10.2178/jsl.7801120), *Mutually algebraic structures and expansions by predicates*; [Guingona & Laskowski 2015](https://doi.org/10.1215/00294527-3132815), *Characterizing Model Completeness Among Mutually Algebraic Structures*


### Zhegalkin Polynomials and Connected-Component Factorization

`PaperLib.ModelTheory.Stability.MutualAlgebraicity.HypergraphZhegalkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MutualAlgebraicity/HypergraphZhegalkin.lean) · 10 public theorems · 7 definitions · 538 lines

This module develops the $\mathbb{F}_2$ Zhegalkin representation of Boolean combinations of mutually algebraic formulas (`zhegalkin_of_isBC`) and factors every product term into connected components (`decomposeTerm`), turning each connected component into a single mutually algebraic formula via `Formula.isMutuallyAlgebraic_of_connected_hypergraph`.

**Main declarations**

- `PaperLib.FirstOrder.Language.QFReductionDetail.MAFactor`: embedded mutually algebraic hyperedge factor.
- `PaperLib.FirstOrder.Language.QFReductionDetail.evalTerm`, `evalPoly`: $\mathbb{F}_2$ evaluation of factor terms and polynomials.
- `PaperLib.FirstOrder.Language.QFReductionDetail.zhegalkin_of_isBC`: converts any Boolean combination of mutually algebraic formulas into a $\mathbb{F}_2$ polynomial in `MAFactor`s.
- `PaperLib.FirstOrder.Language.QFReductionDetail.decomposeTerm`: partitions a factor term into connected components, producing either a full-arity mutually algebraic formula or pairwise-disjoint proper-subset factors.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Zhegalkin 1927](https://zbmath.org/?q=an:2580663), *Über den Aussagenkalkül in der symbolischen Logik*; [Laskowski & Terry 2020](https://doi.org/10.1215/00294527-2020-0004), *Uniformly Bounded Arrays and Mutually Algebraic Structures*; [Laskowski 2013](https://doi.org/10.2178/jsl.7801120), *Mutually algebraic structures and expansions by predicates*


### Quantifier-Free Reduction for Mutually Algebraic Structures

`PaperLib.ModelTheory.Stability.MutualAlgebraicity.QFReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MutualAlgebraicity/QFReduction.lean) · 1 public theorems · 4 definitions · 1,115 lines

This module completes the quantifier-free reduction theorem for mutually algebraic structures: every quantifier-free `L[[M]]`-formula over a mutually algebraic `L`-structure `M` is equivalent in `M` to a Boolean combination of quantifier-free mutually algebraic `L[[M]]`-formulas.

**Main declarations**

- `PaperLib.FirstOrder.Language.Structure.exists_isBCQFMA_of_isQF`: every quantifier-free `L[[M]]`-formula over a mutually algebraic `L`-structure `M` is equivalent in `M` to a Boolean combination of quantifier-free mutually algebraic `L[[M]]`-formulas.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Laskowski 2013](https://doi.org/10.2178/jsl.7801120), *Mutually algebraic structures and expansions by predicates*; [Laskowski & Terry 2020](https://doi.org/10.1215/00294527-2020-0004), *Uniformly Bounded Arrays and Mutually Algebraic Structures*


### Foundations for Mutually Algebraic Quantifier-Free Reduction

`PaperLib.ModelTheory.Stability.MutualAlgebraicity.QFReductionBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MutualAlgebraicity/QFReductionBase.lean) · 31 public theorems · 7 definitions · 653 lines

This module establishes the core building blocks for quantifier-free reduction in mutually algebraic structures: the inductive predicate `IsBCQFMA` for Boolean combinations of quantifier-free mutually algebraic `L[[M]]`-formulas, hyperplane restriction (`exists_isBCQFMA_of_restrict_hyperplanes`), quantifier-free majority-vote threshold formulas (`atLeastCount`), and $\mathbb{F}_2$ bilinear evaluation dualization (`BoolBilinearExpr` and `exists_boolBilinearExpr_of_rank`).

**Main declarations**

- `PaperLib.FirstOrder.Language.Formula.IsBCQFMA`: inductive predicate for Boolean combinations of quantifier-free mutually algebraic `L[[M]]`-formulas.
- `PaperLib.FirstOrder.Language.Formula.substCoord`: coordinate substitution of a parameter constant.
- `PaperLib.FirstOrder.Language.Formula.exists_isBCQFMA_of_restrict_hyperplanes`: hyperplane restriction lifting an `IsBCQFMA` equivalence off a finite bad set to all of `M ^ (n + 1)`.
- `PaperLib.FirstOrder.Language.Formula.atLeastCount`: threshold formula for finite majority voting.
- `PaperLib.FirstOrder.Language.QFReductionDetail.exists_boolBilinearExpr_of_rank`: Gaussian rank-reduction decomposition of finite-rank Boolean kernels into finitely many univariate slices.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Laskowski 2013](https://doi.org/10.2178/jsl.7801120), *Mutually algebraic structures and expansions by predicates*; [Laskowski & Terry 2020](https://doi.org/10.1215/00294527-2020-0004), *Uniformly Bounded Arrays and Mutually Algebraic Structures*


### Quantifier Elimination and Finite-Cover Characterization for Mutual Algebraicity

`PaperLib.ModelTheory.Stability.MutualAlgebraicity.QuantifierElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/MutualAlgebraicity/QuantifierElimination.lean) · 9 public theorems · 1 definitions · 1,322 lines

Laskowski's quantifier-elimination and finite-cover theorems for mutually algebraic formulas and structures over an arbitrary first-order language `L`:

- **Connected-hypergraph conjunctions** (`PaperLib.FirstOrder.Language.Formula.isMutuallyAlgebraic_of_connected_hypergraph`): any finite conjunction of mutually algebraic formulas whose variable hypergraph is connected on `Fin N` is mutually algebraic.
- **Literal-conjunction quantifier elimination** (`PaperLib.FirstOrder.Language.Formula.exists_isBC_of_elim_ma_literal_conj`): eliminating an existential quantifier over a finite conjunction of mutually algebraic literals (`ψ.relabel ι` or `∼(ψ.relabel ι)`) into a Boolean combination of mutually algebraic formulas.
- **Laskowski's atomic criterion (Theorem 3.3)** (`PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_of_atomic`, `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_iff_atomic`): an `L`-structure `M` is mutually algebraic if and only if every atomic `L[[M]]`-formula is equivalent in `M` to a Boolean combination of mutually algebraic formulas.
- **Derived consequences**: bounded-formula reduction, finite-or-cofinite fiber dichotomy for conjunctions of mutually algebraic literals (`PaperLib.FirstOrder.Language.Formula.ma_literal_conj_fiber_dichotomy`), and isomorphism invariance (`PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_of_equiv`).

**Main declarations**

- `PaperLib.FirstOrder.Language.Formula.isMutuallyAlgebraic_of_connected_hypergraph`, `PaperLib.FirstOrder.Language.Formula.IsMutuallyAlgebraicWithBound.fiber_encard_le`
- `PaperLib.FirstOrder.Language.Formula.exists_isBC_of_elim_ma_literal_conj`, `PaperLib.FirstOrder.Language.Formula.exists_isBC_of_boundedFormula_of_atomic`
- `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_of_atomic`, `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_iff_atomic`
- `PaperLib.FirstOrder.Language.Formula.ma_literal_conj_fiber_dichotomy`
- `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_of_equiv`, `PaperLib.FirstOrder.Language.Structure.isMutuallyAlgebraic_iff_of_equiv`

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Laskowski 2013](https://doi.org/10.2178/jsl.7801120), *Mutually algebraic structures and expansions by predicates*; [Laskowski & Terry 2020](https://doi.org/10.1215/00294527-2020-0004), *Uniformly Bounded Arrays and Mutually Algebraic Structures*


### Transfinite Ordinal Morley Rank and Degree on Boolean Algebras and Saturated Models

`PaperLib.ModelTheory.Stability.OrdinalMorleyRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/OrdinalMorleyRank.lean) · 77 public theorems · 8 definitions · 1,372 lines

This module develops transfinite ordinal-valued Morley rank and degree on arbitrary Boolean algebras, transfers ordinal Morley rank to definable sets and complete types in first-order structures, and proves invariance across elementary embeddings and type equality in $\kappa$-saturated models without language-cardinality assumptions.

**Main declarations**

- `BooleanAlgebra.OrdMorleyRankGe`, `BooleanAlgebra.HasOrdMorleyRank`, `BooleanAlgebra.HasOrdMorleyDegree`: transfinite ordinal Morley rank lower bounds, exact ordinal Morley rank, and finite Morley degree on arbitrary Boolean algebras, bridged to finite ranks via `BooleanAlgebra.ordMorleyRankGe_natCast_iff`, `BooleanAlgebra.hasOrdMorleyRank_natCast_iff`, and `BooleanAlgebra.hasOrdMorleyDegree_natCast_iff`.
- `OrderIso.ordMorleyRankGe_iff`, `OrderIso.hasOrdMorleyRank_iff`, `OrderIso.hasOrdMorleyDegree_iff`: order-isomorphism invariance of ordinal Morley rank and degree.
- `BooleanAlgebra.ordMorleyRankGe_sup_iff`, `BooleanAlgebra.ordMorleyRankGe_finset_sup_iff`, `BooleanAlgebra.HasOrdMorleyRank.unique`, `BooleanAlgebra.hasOrdMorleyRank_iff_existsUnique_hasOrdMorleyDegree`, `BooleanAlgebra.HasOrdMorleyRank.exists_le_hasOrdMorleyRank`: ultrametric join law, uniqueness of rank and degree, and downward rank witness extraction.
- `FirstOrder.Language.Formula.toDefinableSet`, `FirstOrder.Language.Formula.OrdMorleyRankGeIn`, `FirstOrder.Language.Formula.HasOrdMorleyRankIn`, `FirstOrder.Language.Formula.HasOrdMorleyDegreeIn`, `FirstOrder.Language.Theory.CompleteType.OrdMorleyRankGeIn`: model-theoretic ordinal Morley rank on `L[[M]]`-formulas and complete types over parameter subsets `A ⊆ M`.
- `FirstOrder.Language.IsTypeSaturated.of_isLambdaSaturated`, `FirstOrder.Language.isLambdaSaturated_iff_isTypeSaturated`, `FirstOrder.Language.IsTypeSaturated.exists_elemEquiv_extend_finite`, `FirstOrder.Language.IsTypeSaturated.realize_finite_over`, `FirstOrder.Language.Formula.OrdMorleyRankGeIn.mono_elementary_saturated`, `FirstOrder.Language.Formula.ordMorleyRankGeIn_congr_elementary_saturated`, `FirstOrder.Language.Formula.ordMorleyRankGeIn_instParam_iff_of_sameTupleTypeOver`: equivalence of $\lambda$-saturation and type saturation, finite tuple realization over parameter sets, and invariance of ordinal Morley rank across $\kappa$-saturated elementary embeddings and type equality without language-cardinality bounds.

**Literature-linked results**

- *theorem, exact match* — Transfinite ordinal Morley rank and degree on Boolean algebras, parameter-definable formulas, and complete types. (8 declarations; Morley 1965; Marker 2002; Tent & Ziegler 2012; Poizat 2000)
- *theorem, exact match* — Transfinite Morley rank calculus (limit continuity, finite-rank agreement, binary supremum law, degree uniqueness, intermediate-rank witnesses, rank-witnessing formulas for complete types, and elementary invariance across kappa-saturated extensions). (10 declarations; Morley 1965; Marker 2002; Tent & Ziegler 2012; Pillay 1996)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Poizat 2000](https://doi.org/10.1007/978-1-4419-8622-1), *A Course in Model Theory*; [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*


### Finitary Closure Operators, Pregeometries, and Matroids

`PaperLib.ModelTheory.Stability.Pregeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/Pregeometry.lean) · 107 public theorems · 14 definitions · 1,022 lines

This module develops combinatorial geometries (pregeometries) directly on canonical `ClosureOperator (Set α)` and `Matroid α` carriers: finite character (`ClosureOperator.IsFinitary`), Steinitz exchange (`ClosureOperator.HasSteinitzExchange`), pregeometries (`ClosureOperator.IsPregeometry`), relative independence (`ClosureOperator.IsIndependentOver`) and bases (`ClosureOperator.IsBasisOver`), conjugation invariance along `Set α ≃o Set β` and `α ≃ β`, Zorn basis extension, disjoint-union transitivity, the Steinitz replacement bound and finite basis equicardinality, the equivalence with finitary matroids (`Matroid.Finitary`) on `Set.univ`, and concrete closure operators separating finite character and Steinitz exchange.

**Main declarations**

- `ClosureOperator.IsFinitary`, `ClosureOperator.HasSteinitzExchange`, `ClosureOperator.IsPregeometry`, `ClosureOperator.IsIndependentOver`, `ClosureOperator.IsBasisOver`: pregeometry and relative independence/basis predicates.
- `ClosureOperator.IsPregeometry.exists_isBasisOver_superset`, `ClosureOperator.IsPregeometry.isIndependentOver_union_iff`, `ClosureOperator.HasSteinitzExchange.card_le_card_of_isIndependentOver_of_subset_closure`, `ClosureOperator.HasSteinitzExchange.card_eq_card_of_isBasisOver`: Zorn basis extension, disjoint-union transitivity, Steinitz replacement, and finite basis equicardinality.
- `ClosureOperator.IsPregeometry.matroidOver`, `Matroid.toClosureOperator`, `ClosureOperator.pregeometryEquivFinitaryMatroid`: equivalence with finitary matroids on `Set.univ`.
- `ClosureOperator.uniformClosure`, `ClosureOperator.asymmetricClosure`, `ClosureOperator.infiniteClosure`: concrete closure operators separating the pregeometry axioms.

**Literature-linked results**

- *theorem, exact match* — Definitions of finitary closure operators, Steinitz exchange, pregeometries, relative independence and bases, canonical bidirectional equivalence with finitary matroids, and separating closure examples. (13 declarations; Whitney 1935; Oxley 2011; Pillay 1996; Marker 2002)
- *theorem, exact match* — Zorn extension of independent sets to relative bases, Steinitz replacement and cardinal invariance of dimension, cryptomorphism between pregeometries and finitary matroids, and independence of finitarity and Steinitz exchange. (11 declarations; Whitney 1935; Oxley 2011; Pillay 1996; Marker 2002)

**Sources**: [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Whitney 1935](https://doi.org/10.2307/2371182), *On the Abstract Properties of Linear Dependence*


### Shelah Stability, Order Property, Local 2-Rank, and Definable Types

`PaperLib.ModelTheory.Stability.ShelahOrderPropertyRank.OrderPropertyRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/ShelahOrderPropertyRank/OrderPropertyRank.lean) · 77 public theorems · 20 definitions · 1,350 lines

Flags: 1 formalization caveat

This module develops local stability theory for partitioned first-order formulas `φ : L.Formula (α ⊕ β)` over a structure `M` under standard Lean axioms, building directly on `FirstOrder.Language.Formula.HasLocalTwoRankAtLeast`, `FirstOrder.Language.Formula.HasIPIn`, and `FirstOrder.Language.Formula.IsStableIn`. It connects finite `k`-ladders, the order property, strict order chains (`HasStrictOrderProperty`), the independence property (`HasIPIn`), Boolean closure via finite two-color Ramsey theory (`Nat.ramseyTwo`, `Finset.exists_monochromatic_subset`), Shelah's local `2`-rank `R(X, φ, 2)`, Sauer–Shelah type-counting bounds, uniform majority-vote and minimal-rank definability of `φ`-types, and positive and negative instantiation witnesses.

**Main declarations**

- `FirstOrder.Language.Formula.HasKLadder`, `FirstOrder.Language.Formula.HasOrderProperty`, `FirstOrder.Language.Formula.IsFinitelyStable`, `FirstOrder.Language.Formula.IsFinitelyStable.isStableIn`, `FirstOrder.Language.Formula.ladderIndex`, `FirstOrder.Language.Formula.ladderIndex_finite_iff_isFinitelyStable`: `k`-ladders, the order property, finite formula stability, and ladder index.
- `FirstOrder.Language.Formula.HasStrictOrderProperty`, `FirstOrder.Language.Formula.HasStrictOrderProperty.hasOrderProperty`, `FirstOrder.Language.Formula.HasIPIn.hasOrderProperty`, `FirstOrder.Language.Formula.IsFinitelyStable.isNIPIn`: strict order and independence properties implying the order property.
- `Nat.ramseyTwo`, `Finset.exists_monochromatic_subset`, `FirstOrder.Language.Formula.isFinitelyStable_not`, `FirstOrder.Language.Formula.isFinitelyStable_sup`, `FirstOrder.Language.Formula.isFinitelyStable_inf`, `FirstOrder.Language.Formula.isFinitelyStable_imp`: finite Ramsey theory and Boolean closure of finitely stable formulas.
- `FirstOrder.Language.Formula.shelahTwoRank`, `FirstOrder.Language.Formula.shelahTwoRank_binaryTree_bound`, `FirstOrder.Language.Formula.isFinitelyStable_iff_shelahTwoRank_lt_top`: Shelah `2`-rank directly over `FirstOrder.Language.Formula.HasLocalTwoRankAtLeast`.
- `FirstOrder.Language.Formula.realizedPhiTypes`, `FirstOrder.Language.Formula.card_realizedPhiTypes_le_sum_choose`, `FirstOrder.Language.Formula.card_realizedPhiTypes_le_pow`, `FirstOrder.Language.Formula.card_realizedPhiTypes_le_exp_pow`: Sauer–Shelah bounds.
- `FirstOrder.Language.Formula.phiType_definable_by_majorityVote`, `FirstOrder.Language.Formula.phiType_definable_by_minRank`: uniform definability of finitely satisfiable `φ`-types.
- Positive witnesses on equivalence relations and abelian groups, and negative witnesses on `(ℤ, ≤)` and `(ℕ, bit)` in `FirstOrder.Language`.

**Literature-linked results**

- *theorem, exact match* — Definitions of k-ladders, the formula order property and strict order property, ladder index, recursive two-color Ramsey numbers, Shelah local 2-rank, and realized phi-type spaces. (9 declarations; Shelah 1971; Shelah 1978; Tent & Ziegler 2012; Ramsey 1930)
- *theorem, exact match* — Shelah's local stability theorem: equivalence of finite ladder index and finite Shelah 2-rank, Boolean closure of stable formulas via Ramsey's theorem, Sauer-Shelah polynomial phi-type counting, and definability of complete phi-types via majority vote and minimal 2-rank. (14 declarations; Shelah 1971; Shelah 1972; Sauer 1972; Ramsey 1930)

**Sources**: [Shelah 1978](https://doi.org/10.1016/s0049-237x(08)x7005-3), *Classification Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Simon 2015](https://doi.org/10.1017/cbo9781107415133), *A Guide to NIP Theories*; [Pillay 1996](https://doi.org/10.1093/oso/9780198534372.001.0001), *Geometric Stability Theory*; [Shelah 1971](https://doi.org/10.1016/0003-4843(71)90015-5), *Stability, the f.c.p., and superstability; model theoretic properties of formulas in first order theory*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*; [Shelah 1972](https://doi.org/10.2140/pjm.1972.41.247), *A combinatorial problem; stability and order for models and theories in infinitary languages*; [Sauer 1972](https://doi.org/10.1016/0097-3165(72)90019-2), *On the density of families of sets*


### Cardinal Stability Spectrum, $\omega$-Stability, and Superstability

`PaperLib.ModelTheory.Stability.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Stability/Spectrum.lean) · 70 public theorems · 11 definitions · 1,154 lines

Shelah's global cardinal stability theory for first-order theories and structures over arbitrary languages, bridging cardinal stability to local formula stability (`Theory.IsStable`) and proving via binary splitting trees that every $\omega$-stable theory is superstable.

**Main declarations**

- `FirstOrder.Language.Theory.IsStableInPower`, `FirstOrder.Language.IsStableInPower`: stability of a first-order theory or structure in cardinal power $\kappa$.
- `FirstOrder.Language.Theory.stabilitySpectrum`, `FirstOrder.Language.stabilitySpectrum`: the cardinal stability spectrum $\{\kappa \ge \aleph_0 : T \text{ is } \kappa\text{-stable}\}$.
- `FirstOrder.Language.Theory.IsOmegaStable`, `FirstOrder.Language.IsOmegaStable`, `FirstOrder.Language.Theory.IsSuperstable`, `FirstOrder.Language.IsSuperstable`: $\omega$-stability and superstability of theories and structures.
- `FirstOrder.Language.ElementarilyEquivalent.stabilitySpectrum_eq`, `FirstOrder.Language.Equiv.stabilitySpectrum_eq`: invariance under elementary equivalence and first-order isomorphism.
- `FirstOrder.Language.IsStableInPower.of_finite`, `FirstOrder.Language.stabilitySpectrum_eq_Ici_of_finite`, `FirstOrder.Language.isStableInPower_empty`, `FirstOrder.Language.stabilitySpectrum_empty`: full infinite stability spectra `Set.Ici ℵ₀` for finite structures and pure sets.
- `FirstOrder.Language.restrictCompleteType`, `FirstOrder.Language.cutSeq`, `FirstOrder.Language.Theory.IsStableInPower.card_completeType_fin_le`, `FirstOrder.Language.Theory.HasOrderProperty.not_isStableInPower`, `FirstOrder.Language.Theory.IsStableInPower.isStable`: complete-type restriction, finite-tuple bounds, Dedekind-cut separation, and the Shelah bridge from cardinal stability to formula stability.
- `FirstOrder.Language.Theory.IsOmegaStable.isStableInPower`, `FirstOrder.Language.Theory.IsOmegaStable.isSuperstable`: stability of $\omega$-stable theories in all powers $\kappa \ge \max(\aleph_0, |\mathcal{L}|)$ and superstability.

**Literature-linked results**

- *theorem, exact match* — Definitions of kappa-stability, stability spectrum, omega-stability, superstability, complete-type variable restriction, and binary lexicographic cut sequences. (10 declarations; Shelah 1971; Morley 1965; Shelah 1978; Tent & Ziegler 2012)
- *theorem, exact match* — Characterization of omega-stability and superstability via the stability spectrum, finitary n-type bound |S_n(M)| &lt;= kappa under kappa-stability, Shelah's theorem that the order property forces an empty stability spectrum, and omega-stability implying stability in all infinite powers. (12 declarations; Shelah 1971; Morley 1965; Shelah 1978; Baldwin 1988)

**Sources**: [Shelah 1978](https://doi.org/10.1016/s0049-237x(08)x7005-3), *Classification Theory*; [Baldwin 1988](https://doi.org/10.1007/978-3-662-07330-8), *Fundamentals of Stability Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Shelah 1971](https://doi.org/10.1016/0003-4843(71)90015-5), *Stability, the f.c.p., and superstability; model theoretic properties of formulas in first order theory*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*


