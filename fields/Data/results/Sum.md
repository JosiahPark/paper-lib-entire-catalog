# Sum

Area `PaperLib.Data.Sum` of DeepMind's PaperLib: 5 modules, 449 public theorems, 229 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ExtensiveCoproductPrism/SumPrismCancel` | 90 | Finite Coproduct Cancellation, Lawful Prisms, and Coproduct Extensivity |
| `ExtensiveRigFioreIso/ExtensiveSemiringIso` | 119 | Lawful Prisms, Extensive Categories, Exponential Rig Coherence, and Huet Zippers |
| `ExtensiveSumSpeciesTrace/CoproductTraceSpecies` | 93 | Coproduct Traced Feedback and Combinatorial Species |
| `PointedWedgeSmashDistInterop/PointedCoproductSmashPowerDistributivityBridge` | 74 | Pointed Wedge Sums, Smash-Power Splitting, and Distributivity Bridges |
| `PolynomialContainerWType/ContainerCoproductLaw` | 73 | Polynomial Containers, Extensive Distributive Categories, Derivatives, and W-Types |

### Finite Coproduct Cancellation, Lawful Prisms, and Coproduct Extensivity

`PaperLib.Data.Sum.ExtensiveCoproductPrism.SumPrismCancel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Sum/ExtensiveCoproductPrism/SumPrismCancel.lean) · 90 public theorems · 34 definitions · 1,350 lines

This module develops finite coproduct cancellation, concrete prism optics with sum-decomposition classification, and coproduct extensivity in type theory using only standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Finite coproduct cancellation** (`sumCancelRight_finiteEquiv`, `sumCancelLeftFiniteEquiv`): For `[Finite γ]` and `e : α ⊕ γ ≃ β ⊕ γ`, we construct `α ≃ β` via cycle-chasing through `γ` with explicit orbit (`sumCancelRightOrbit`) and exit-time (`sumCancelRightSteps`) API, prove reversed-orbit invertibility, provide explicit computable swap-reduction cancellations for `Unit` (`sumCancelRightUnitEquiv`) and `Fin k` (`sumCancelRightFinEquiv`) agreeing pointwise with `sumCancelRight_finiteEquiv`, and exhibit an infinite counterexample for `γ = ℕ`.
2. **Concrete prisms and bifunctoriality** (`PrismOptic`, `IsLawfulPrism`, `PrismOptic.matching`, `PrismOptic.mapSum`): We establish the three prism laws (`preview_review`, `review_preview`, `review_injective`), equivalence with the three `matching` laws, category laws for `id`/`comp`, canonical prisms `inl`/`inr`/`optionSome`, bifunctoriality on `Sum.map`, and lawfulness closure.
3. **Sum-decomposition classification** (`PrismOptic.sumDecompositionEquiv`, `lawfulPrism_iff_sumDecomposition`, `lawfulPrismResidualEquiv`): `IsLawfulPrism p` holds iff `S ≃ A ⊕ R` compatibly with `review` and `preview`, with `R` unique up to explicit equivalence.
4. **Coproduct extensivity** (`sumPredEquiv`, `sumSubtypeEquiv`, `coproductExtensivityFiberEquiv`, `isExtensivityPullback_iff`): Predicates and subtypes split across sums, every map `γ → α ⊕ β` decomposes `γ` into the coproduct of its pullbacks along `Sum.inl`/`Sum.inr`, and two commutative squares over `Sum.inl`/`Sum.inr` are pullbacks iff the cotupling `γ₁ ⊕ γ₂ → γ` is bijective.
5. **Non-vacuity and sharpness witnesses**: Concrete witnesses for a 3-step `Fin 3` cycle, lawful and unlawful prisms (separating the prism laws), an even/odd extensivity pullback on `ℕ`, and the `γ = ℕ` counterexample.

**Public declarations** (extracted from source; the module docstring lists none)

`sumCancelRightStep`, `sumCancelRightStep_def`, `sumCancelRightStep_inl`, `sumCancelRightStep_inr`, `sumCancelRightOrbit`, `sumCancelRightOrbit_def`, `sumCancelRightOrbit_zero`, `sumCancelRightOrbit_succ`, `exists_sumCancelRightOrbit_isLeft`, `sumCancelRightSteps`, `sumCancelRightSteps_spec`, `sumCancelRightSteps_min`, `sumCancelRightSteps_le`, `sumCancelRight_finiteEquiv`, `sumCancelRight_finiteEquiv_symm`, `sumCancelRight_finiteEquiv_orbit_eq`, `sumCancelRight_finiteEquiv_eq_of_orbit_inl`, `sumCancelRight_finiteEquiv_of_inl`, `sumCancelRightSteps_symm`, `sumCancelRight_finiteEquiv_congr_right`, `sumCancelLeftFiniteEquiv`, `sumCancelLeftFiniteEquiv_symm`, `sumCancelLeftFiniteEquiv_of_inr`, `sumCancelRightUnitEquiv`, `sumCancelRightUnitEquiv_symm`, `sumCancelRightUnitEquiv_of_inl`, `sumCancelRightUnitEquiv_of_inr`, `sumCancelRightUnitEquiv_eq_finiteEquiv`, `sumCancelRightFinEquiv`, `sumCancelRightFinEquiv_symm`, `sumCancelRightFinEquiv_eq_finiteEquiv`, `exists_sumCancelRight_infinite_counterexample`, `PrismOptic`, `IsLawfulPrism`, `isLawfulPrism_def`, `isLawfulPrism_iff`, `IsLawfulPrism.preview_review`, `IsLawfulPrism.review_preview`, `IsLawfulPrism.review_injective`, `isLawfulPrism_iff_three_laws` …

**Sources**: [Feldman & Propp 1995](https://doi.org/10.1006/aima.1995.1034), *Producing New Bijections from Old*; [Garsia & Milne 1981](https://doi.org/10.1073/pnas.78.4.2026), *Method for constructing bijections for classical partition identities*; [Pickering, Gibbons & Wu 2017](https://doi.org/10.22152/programming-journal.org/2017/1/7), *Profunctor Optics: Modular Data Accessors*; [Carboni, Lack & Walters 1993](https://doi.org/10.1016/0022-4049(93)90035-r), *Introduction to extensive and distributive categories*


### Lawful Prisms, Extensive Categories, Exponential Rig Coherence, and Huet Zippers

`PaperLib.Data.Sum.ExtensiveRigFioreIso.ExtensiveSemiringIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Sum/ExtensiveRigFioreIso/ExtensiveSemiringIso.lean) · 119 public theorems · 49 definitions · 1,395 lines

This module formalizes four structural facets of coproducts (`Sum` and categorical `⨿`) using standard Lean axioms:

1. **Dual Lawful Prisms & Constant-Residual Splits**: `Prism S A`, `LawfulPrism p`, closure under identity/composition/coproduct injections, equivalence with `ConstantResidualSplit S A`, uniqueness of residual complements up to canonical equivalence, same-universe bridge `prismEquivConcretePrism` to `PaperLib.CategoryTheory.ConcretePrism (Type u) S S A A`, and heterogeneous-universe bridge `lawfulPrismEquivLawfulPrismOptic` to `Data.SumProdMultigrid.{PrismOptic,IsLawfulPrism,IsLawfulMatchingPrism}`.
2. **Carboni–Lack–Walters Extensive / Lextensive Pullback Equivalences**: type-level equivalence `(X ⊕ Y → A ⊕ B) ≃ CoproductPullbackSplit X Y A B` with `IsPullback` squares in `Type u`, and categorical equivalence `Over (A ⨿ B) ≌ Over A × Over B` for any `FinitaryExtensive` category.
3. **Fiore–Di Cosmo–Balat Exponential Rig Coherence & Huet Zippers**: all 19 bicartesian-closed rig equivalences and coherence squares directly on Mathlib `Equiv.*`, finite cardinality identities, sound syntactic theory `RigExpr`/`RigEquiv`, and Huet one-hole derivatives (`zipperEquivMarked`).
4. **Axiom Independence and Counterexamples**: concrete finite examples, independence of all three `LawfulPrism` axioms, and separating non-isomorphism counterexamples.

**Main declarations**

- `Prism`, `LawfulPrism`, `ConstantResidualSplit`, `lawfulPrismEquivConstantResidualSplit`, `prismEquivConcretePrism`, `lawfulPrismEquivLawfulPrismOptic`, `CoproductPullbackSplit`, `sumCarboniLackWaltersExtensivePullbackEquiv`, `extensiveOverProdEquiv`, `fioreExponentialRig_typeEquiv_canonical`, `card_sumComm`, `card_prodSumDistrib`, `card_expZeroExp`, `RigExpr`, `RigEquiv`, and `PolyExpr.zipperEquivMarked`.

**Sources**: [Carboni, Lack & Walters 1993](https://doi.org/10.1016/0022-4049(93)90035-r), *Introduction to extensive and distributive categories*; [Fiore, Di Cosmo & Balat 2006](https://doi.org/10.1016/j.apal.2005.09.001), *Remarks on isomorphisms in typed lambda calculi with empty and sum types*; [Pickering, Gibbons & Wu 2017](https://doi.org/10.22152/programming-journal.org/2017/1/7), *Profunctor Optics: Modular Data Accessors*; [Joyal 1981](https://doi.org/10.1016/0001-8708(81)90052-9), *Une théorie combinatoire des séries formelles*; [Cockett 1993](https://doi.org/10.1017/s0960129500000232), *Introduction to distributive categories*


### Coproduct Traced Feedback and Combinatorial Species

`PaperLib.Data.Sum.ExtensiveSumSpeciesTrace.CoproductTraceSpecies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Sum/ExtensiveSumSpeciesTrace/CoproductTraceSpecies.lean) · 93 public theorems · 50 definitions · 1,470 lines

Develops two complementary structures using standard Lean axioms:

1. **JSV coproduct feedback trace (`PFun.fix`)**: `coproductTrace`, `coproductTotalTrace`, sum combinators, all six JSV axioms (`coproduct_joyalTrace_yankingVanishing`), well-founded termination, and `Bool ⊕ Fin 2` witnesses.
2. **Joyal finite combinatorial species (`FiniteLabelSpecies`)**: `transport`, `card`, constructors, `SpeciesEquiv`, bidirectional bridge to coordinate-free `CategoryTheory.Species` (`PaperLib.CategoryTheory.Operad.SyntaxTree`), Leibniz rule `speciesDerivMulEquiv`, `speciesEgf` homomorphism (defined directly via `PowerSeries.mk`), and `speciesFixedCount` Burnside counting.

**Main declarations**

- `Data.CaprettaRuttenSpecies.{coproductTrace, coproductTotalTrace, sumMapPFun, sumSwapPFun, sumAssocPFun, sumAssocSymmPFun, coproduct_joyalTrace_yankingVanishing, coproductTraceTotal, coproductTotalTraceTotal}`
- `Data.CaprettaRuttenSpecies.{FiniteLabelSpecies, SpeciesEquiv, SpeciesEquiv.ext, FiniteLabelSpecies.toCategorySpecies, FiniteLabelSpecies.ofCategorySpecies, SpeciesEquiv.toCategorySpeciesIso, FiniteLabelSpecies.ofCategorySpeciesToCategorySpeciesEquiv, FiniteLabelSpecies.toCategorySpeciesOfCategorySpeciesIso, speciesZero, speciesOne, speciesX, speciesSet, speciesPerm, speciesAdd, speciesMul, speciesDeriv, speciesDerivMulEquiv, speciesEgf, speciesSum_prod_egfHomomorphism, speciesFixedCount, speciesFixedCount_conj, sum_speciesFixedCount_eq_factorial_mul_card_orbits}`

**Sources**: [Joyal, Street & Verity 1996](https://doi.org/10.1017/s0305004100074338), *Traced monoidal categories*; [Bloom & Ésik 1993](https://doi.org/10.1007/978-3-642-78034-9), *Iteration Theories*; [Joyal 1981](https://doi.org/10.1016/0001-8708(81)90052-9), *Une théorie combinatoire des séries formelles*; [Bergeron, Labelle, Leroux & Readdy 1997](https://doi.org/10.1017/cbo9781107325913), *Combinatorial Species and Tree-like Structures*


### Pointed Wedge Sums, Smash-Power Splitting, and Distributivity Bridges

`PaperLib.Data.Sum.PointedWedgeSmashDistInterop.PointedCoproductSmashPowerDistributivityBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Sum/PointedWedgeSmashDistInterop/PointedCoproductSmashPowerDistributivityBridge.lean) · 74 public theorems · 23 definitions · 1,268 lines

This module builds an explicit bridge between the `Sum`-quotient pointed wedge sum, categorical binary coproducts in `Pointed`, left-adjoint smash distributivity, smash-power decomposition along disjoint unions and `Fin` recursion, symmetric-group coordinate actions, diagonal maps compatible with Segal's skeletal category $\Gamma^{\mathrm{op}}$, and concrete two- and three-point witnesses.

**Main declarations**

- `CategoryTheory.PointedSegalSmashInterop.pointedWedge`, `pointedWedgeIsColimit`, and `pointedWedgeIsoCoprod`: explicit `Sum`-quotient wedge sum of pointed types, its universal property, and identification with `Limits.coprod`.
- `CategoryTheory.PointedSegalSmashInterop.pointedWedgeSmashLeftIso`, `pointedWedgeSmashRightIso`, `pointedWedge_smashLeft_distributive`, and `pointedWedge_smashRight_distributive`: wedge-sum distributivity over the smash product via `Pointed.tensorHomEquiv` and exact compatibility with `CategoryTheory.leftDistrib` and `CategoryTheory.rightDistrib`.
- `CategoryTheory.PointedSegalSmashInterop.smashPowSumIso`, `smashPowEmptyIso`, `smashPowFinOneIso`, `smashPowSuccIso`, `smashPow_succ_smashEquiv_simp`, `smashPowPermIso`, and `smashPowPermHom`: splitting of smash powers along `Sum` and `Fin`, the covariant symmetric-group action on `Pointed.smashPow`, and block-permutation compatibility with `Pointed.smashPow.prodIso`.
- `CategoryTheory.PointedSegalSmashInterop.smashPowDiag` and `smashPow_segalGamma_diagonal_natural`: diagonal morphism into nonempty smash powers and its naturality with respect to `SegalGammaOp.toPointedFunctor` and `SegalGammaOp.isoOfNonzeroEquiv`.
- `CategoryTheory.PointedSegalSmashInterop.pointedBoolIsoUnit`, `pointedBoolSmashSelfIso`, `pointedBoolSmashPowIso`, `pointedBool_smashSquare_witness`, and `pointedFin3_smashSquare_perm_witness`: `S⁰` identifications and non-vacuity / sharpness witnesses for fat-wedge collapse, wedge separation, and non-trivial `Equiv.swap` actions.
- All results are established using standard Lean axioms.

**Sources**: Hatcher 2002, *Algebraic topology*; [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*


### Polynomial Containers, Extensive Distributive Categories, Derivatives, and W-Types

`PaperLib.Data.Sum.PolynomialContainerWType.ContainerCoproductLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Sum/PolynomialContainerWType/ContainerCoproductLaw.lean) · 73 public theorems · 73 definitions · 1,375 lines

This module develops the structural theory of unary polynomial containers (`UnaryContainer.{u} = PaperLib.CategoryTheory.PolynomialFunctor.{u, u}` and general `PaperLib.CategoryTheory.PolynomialFunctor.{u, v}`), Leinster extensive distributive categories, McBride's one-hole zipper derivative with Leibniz sum/product/chain rules, and Martin-Löf `W`-type initial algebra semantics.

**Main declarations**

- `UnaryContainer`, `mkContainer`, `extObj`, `extFunctor`, `containerMorphismEquivNaturalTransYoneda`: same-universe unary containers extending `PolynomialFunctor.{u, u}`, heterogeneous container constructor, extensionality, and Yoneda full faithfulness into endofunctors on `Type`.
- `distribLeftComparison`, `initialProdComparison`, `IsDistributiveCategory`, `isDistributiveCategory_of_finitaryPreExtensive`, `types_isDistributiveCategory`, `hasStrictInitialObjects_of_isDistributiveCategory`: categorical distributivity, derivation from `FinitaryPreExtensive`, and strict initiality of distributive categories.
- `containerProdDistribCoprodIso`, `containerProdInitIso`, `containerInitProdIso`, `evalObjCoprodEquiv`, `containerCoprodDisjoint_isPullback`, `containerCoprod_isUniversal`, `container_isDistributiveCategory`: explicit distributivity, disjointness, and universality for `PolynomialFunctor` coproducts.
- `containerSigma`, `containerSigmaHomEquiv`, `evalObjSigmaEquiv`, `containerComp`, `evalObjCompEquiv`, `containerCompMap`, `containerCompLeftUnitIso`, `containerCompRightUnitIso`, `containerCompAssocIso`: indexed dependent coproducts and composition of unary containers.
- `containerDeriv`, `containerDerivConstIso`, `containerDerivYonIso`, `containerDerivCoprodIso`, `containerDerivProdIso`, `containerDerivCompIso`, `containerSumProdComp_closed_derivative`: one-hole zipper derivative, constant/identity/sum/ product/chain Leibniz laws, and master closure theorem.
- `ContainerWType`, `containerWTypeLambekEquiv`, `containerWTypeMap`, `containerWTypeFold`: `W`-type semantics, Lambek initial-algebra equivalence, functoriality via `WType.map`, and structural catamorphism uniqueness.
- `maybeContainer`, `listContainer`, `binaryTreeContainer`, `derivMaybeContainerIso`, `derivYonProdYonIso`, `derivBinaryTreeIso`, `Diamond5`, `not_isDistributiveCategory_diamond5`, `not_isDistributiveCategory_of_zero_nontrivial`: concrete positive and negative witnesses.

**Sources**: [Gambino & Kock 2013](https://doi.org/10.1017/s0305004112000394), *Polynomial functors and polynomial monads*; [Moerdijk & Palmgren 2000](https://doi.org/10.1016/s0168-0072(00)00012-9), *Wellfounded trees in categories*; [Lambek 1968](https://doi.org/10.1007/bf01110627), *A fixpoint theorem for complete categories*; [Carboni, Lack & Walters 1993](https://doi.org/10.1016/0022-4049(93)90035-r), *Introduction to extensive and distributive categories*; [Cockett 1993](https://doi.org/10.1017/s0960129500000232), *Introduction to distributive categories*; [Joyal 1981](https://doi.org/10.1016/0001-8708(81)90052-9), *Une théorie combinatoire des séries formelles*


