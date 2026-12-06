# Realizability

Area `PaperLib.Logic.Realizability` of DeepMind's PaperLib: 6 modules, 257 public theorems, 267 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssembliesModestCategory` | 41 | Relative Assemblies and Modest Sets: Finite Limits, Local Cartesian Closure, and Reflection |
| `AssembliesRealizabilityTripos` | 39 | Partitioned Assemblies, Realizability Tripos, and Internal Markov/Church Principles |
| `DialecticaMajorizability` | 49 | Gödel's System `T`, Dialectica Soundness, and Howard–Bezem Majorizability |
| `HeytingRealizability` | 52 | Combinatory Completeness in PCAs and Kleene Realizability Soundness for Heyting Arithmetic |
| `KleeneRealizability` | 45 | Partial Combinatory Algebras, Combinatory Completeness, and Kleene Realizability Soundness |
| `TriposEffectiveTopos` | 31 | Heyting Prealgebra Triposes, Realizability Triposes, and Hyland's Effective Topos |

### Relative Assemblies and Modest Sets: Finite Limits, Local Cartesian Closure, and Reflection

`PaperLib.Logic.Realizability.AssembliesModestCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Realizability/AssembliesModestCategory.lean) · 41 public theorems · 37 definitions · 920 lines

This module develops the exact categorical structure of relative assemblies $\mathsf{Asm}(A, A')$ and modest sets $\mathsf{Mod}(A, A')$ over an arbitrary partial combinatory algebra `A` and elementary sub-PCA `A'`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Finite limits, local Cartesian closure, and codiscrete embedding in `AsmCat`**:
- Explicit terminal (`isTerminalUnitAsm`), binary product (`isLimitProdAsm`), equalizer (`eqAsm`, `isLimitEqAsm`), and pullback (`pbAsm`, `isPullbackPbAsm`) constructions yielding `HasFiniteLimits (AsmCat.{u, v} A')` (`asmCatHasFiniteLimits`).
- Chosen pullback functors (`pbFunctor`, `mapPbAdj`, `asmCatChosenPullbacks`) and dependent product assemblies $\Pi_f E$ (`PiSection`, `piAsm`, `piFunctor`, `pbPiAdj`, `asmCatExponentiable`) establishing `@PaperLib.CategoryTheory.IsLocallyCartesianClosed` (`asmCatIsLocallyCartesianClosed`).
- Adjunction `forgetFunctor A' ⊣ AsmCat.nablaFunctor A'` (`forgetNablaAdj`) proving that the full and faithful codiscrete embedding preserves all finite limits (`nablaFunctor_preservesFiniteLimits`, `assembliesCategory_finiteLimits_locallyCCC`).
2. **Modest sets `ModCat`, reflection, exponential ideal, and orthogonality**:
- The full subcategory `ModCat.{u, v} A'` (`modestInclusion`, `instFullModestInclusion`, `instFaithfulModestInclusion`).
- The co-realizability quotient reflector (`modestRel`, `modestObj`, `modestUnitHom`, `modestLift`, `modestReflector`, `modestAdj`), characterizing modest assemblies by isomorphism of the reflection unit (`isModest_iff_isIso_unit`), proving preservation of binary products (`modestObjProdAsmIso`), and proving orthogonality to codiscrete maps (`modest_orthogonal_nabla`, `modestSets_reflectiveOrthogonal_inAssemblies`).

**Main definitions**

- `PaperLib.Logic.Realizability.Assemblies.eqAsm`, `PaperLib.Logic.Realizability.Assemblies.eqIotaHom`, `PaperLib.Logic.Realizability.Assemblies.eqLiftHom`: equalizer assemblies and universal morphisms.
- `PaperLib.Logic.Realizability.Assemblies.pbAsm`, `PaperLib.Logic.Realizability.Assemblies.pbFstHom`, `PaperLib.Logic.Realizability.Assemblies.pbSndHom`, `PaperLib.Logic.Realizability.Assemblies.pbLift`, `PaperLib.Logic.Realizability.Assemblies.pbFunctor`, `PaperLib.Logic.Realizability.Assemblies.mapPbAdj`, `PaperLib.Logic.Realizability.Assemblies.asmCatChosenPullbacks`: pullback assemblies and chosen pullbacks.
- `PaperLib.Logic.Realizability.Assemblies.PiSection`, `PaperLib.Logic.Realizability.Assemblies.piAsm`, `PaperLib.Logic.Realizability.Assemblies.piProjHom`, `PaperLib.Logic.Realizability.Assemblies.piFunctor`, `PaperLib.Logic.Realizability.Assemblies.pbPiAdj`, `PaperLib.Logic.Realizability.Assemblies.asmCatExponentiable`: dependent product assemblies $\Pi_f E$ and pushforward right adjoints.
- `PaperLib.Logic.Realizability.Assemblies.forgetFunctor`, `PaperLib.Logic.Realizability.Assemblies.forgetNablaAdj`: underlying-set functor $\Gamma$ and geometric embedding adjunction $\Gamma \dashv \nabla$.
- `PaperLib.Logic.Realizability.Assemblies.ModCat`, `PaperLib.Logic.Realizability.Assemblies.modestInclusion`, `PaperLib.Logic.Realizability.Assemblies.modestRel`, `PaperLib.Logic.Realizability.Assemblies.modestObj`, `PaperLib.Logic.Realizability.Assemblies.modestUnitHom`, `PaperLib.Logic.Realizability.Assemblies.modestLift`, `PaperLib.Logic.Realizability.Assemblies.modestReflector`, `PaperLib.Logic.Realizability.Assemblies.modestAdj`, `PaperLib.Logic.Realizability.Assemblies.modestObjProdAsmIso`: modest sets and co-realizability reflection.

**Main results**

- `PaperLib.Logic.Realizability.Assemblies.isTerminalUnitAsm`, `PaperLib.Logic.Realizability.Assemblies.asmCatHasTerminal`, `PaperLib.Logic.Realizability.Assemblies.isLimitProdAsm`, `PaperLib.Logic.Realizability.Assemblies.asmCatHasBinaryProducts`, `PaperLib.Logic.Realizability.Assemblies.asmCatHasFiniteProducts`, `PaperLib.Logic.Realizability.Assemblies.isLimitEqAsm`, `PaperLib.Logic.Realizability.Assemblies.asmCatHasEqualizers`, `PaperLib.Logic.Realizability.Assemblies.asmCatHasFiniteLimits`, `PaperLib.Logic.Realizability.Assemblies.isPullbackPbAsm`: finite limits and pullbacks in `AsmCat`.
- `PaperLib.Logic.Realizability.Assemblies.asmCatIsLocallyCartesianClosed`, `PaperLib.Logic.Realizability.Assemblies.forgetFunctor_preservesFiniteLimits`, `PaperLib.Logic.Realizability.Assemblies.nablaFunctor_preservesFiniteLimits`, `PaperLib.Logic.Realizability.Assemblies.assembliesCategory_finiteLimits_locallyCCC`: local Cartesian closure and finite-limit preservation for the geometric embedding $\Gamma \dashv \nabla$.
- `PaperLib.Logic.Realizability.Assemblies.isModest_modestObj`, `PaperLib.Logic.Realizability.Assemblies.modestLift_unique`, `PaperLib.Logic.Realizability.Assemblies.isModest_iff_isIso_unit`, `PaperLib.Logic.Realizability.Assemblies.modest_orthogonal_nabla`, `PaperLib.Logic.Realizability.Assemblies.modestSets_reflectiveOrthogonal_inAssemblies`: reflective exponential-ideal structure and orthogonality characterization of modest sets.

**Sources**: [Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; Riehl 2017, *Category Theory in Context*


### Partitioned Assemblies, Realizability Tripos, and Internal Markov/Church Principles

`PaperLib.Logic.Realizability.AssembliesRealizabilityTripos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Realizability/AssembliesRealizabilityTripos.lean) · 39 public theorems · 34 definitions · 1,413 lines

This module continues the categorical and internal logic of relative assemblies $\mathsf{Asm}(A, A')$ (building on `AssembliesModestCategory`) over an arbitrary partial combinatory algebra `A` and elementary sub-PCA `A'`, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Partitioned assemblies, regular/Heyting structure, and realizability tripos**:
- Full subcategory `PAsmCat` (`pasmInclusion`), regular epimorphisms as effective surjections (`IsEffectiveSurj`, `isRegularEpi_iff_isEffectiveSurj`), regular-projectivity and covers (`partCoverProjHom`), and non-projectivity of `natAsm` (`not_projective_natAsm_asmCat`).
- Regularity (`asmCatRegular`), finitary extensivity (`asmCatFinitaryExtensive`), and Heyting structure (`asmCatIsHeytingCategory`) of `AsmCat`.
- Set-based realizability tripos `realizabilitySetTripos` and full faithful embedding `rtObjToTriposSetFunctor` (`partitionedAssemblies_projectiveCover_regular`).
2. **Internal Markov's Principle, Church's Thesis, and non-classicality**:
- Unbounded search `markovSearchComb` (`papp_markovSearchComb_natFind`), uniform internal Church's Thesis over `KleeneFirst` (`kleeneFirst_internalChurchThesis_uniform`), and non-classicality results (`assemblies_churchThesis_internalValid`).

**Main definitions**

- `PaperLib.Logic.Realizability.Assemblies.PAsmCat`, `PaperLib.Logic.Realizability.Assemblies.pasmInclusion`: full subcategory of partitioned assemblies.
- `PaperLib.Logic.Realizability.Assemblies.IsEffectiveSurj`, `PaperLib.Logic.Realizability.Assemblies.coeqRel`, `PaperLib.Logic.Realizability.Assemblies.coeqAsm`, `PaperLib.Logic.Realizability.Assemblies.coeqPiHom`, `PaperLib.Logic.Realizability.Assemblies.coeqDescHom`, `PaperLib.Logic.Realizability.Assemblies.isColimitCoeqAsm`, `PaperLib.Logic.Realizability.Assemblies.partCoverProjHom`: effective surjections, coequalizers, and partitioned covers.
- `PaperLib.Logic.Realizability.Assemblies.isInitialEmptyAsm`, `PaperLib.Logic.Realizability.Assemblies.isColimitSumAsm`: initial object and binary coproducts in `AsmCat`.
- `PaperLib.Logic.Realizability.Assemblies.exPred`, `PaperLib.Logic.Realizability.Assemblies.faPred`, `PaperLib.Logic.Realizability.Assemblies.realizabilitySetTripos`, `PaperLib.Logic.Realizability.Assemblies.rtObjToTriposSetFunctor`: set-based realizability tripos $\mathrm{Pred}_{A'}(\nabla -)$ and $\mathsf{RT}(A, A')$ embedding.
- `PaperLib.Logic.Realizability.Assemblies.boolAsm`, `PaperLib.Logic.Realizability.Assemblies.markovSearchComb`: partitioned Boolean assembly and unbounded search combinator.

**Main results**

- `PaperLib.Logic.Realizability.Assemblies.isEffectiveSurj_iff_toRTHom_isCover`, `PaperLib.Logic.Realizability.Assemblies.asmCatHasCoequalizers`, `PaperLib.Logic.Realizability.Assemblies.isRegularEpi_iff_isEffectiveSurj`, `PaperLib.Logic.Realizability.Assemblies.isPartitioned_regularProjective_asmCat`, `PaperLib.Logic.Realizability.Assemblies.isRegularEpi_partCoverProjHom`: regular epimorphisms, regular-projectivity, and partitioned covers.
- `PaperLib.Logic.Realizability.Assemblies.not_isRegularEpi_natToNablaHom`, `PaperLib.Logic.Realizability.Assemblies.not_projective_natAsm_asmCat`, `PaperLib.Logic.Realizability.Assemblies.asmCatRegular`, `PaperLib.Logic.Realizability.Assemblies.asmCatFinitaryExtensive`, `PaperLib.Logic.Realizability.Assemblies.asmCatIsHeytingCategory`, `PaperLib.Logic.Realizability.Assemblies.partitionedAssemblies_projectiveCover_regular`: regular, finitary extensive, and Heyting structure of `AsmCat` and tripos embedding.
- `PaperLib.Logic.Realizability.Assemblies.papp_markovSearchComb_natFind`, `PaperLib.Logic.Realizability.Assemblies.kleeneFirst_internalChurchThesis_uniform`, `PaperLib.Logic.Realizability.Assemblies.assemblies_churchThesis_internalValid`: Markov's Principle, uniform internal Church's Thesis, and non-classicality over `KleeneFirst`.

**Literature-linked results**

- *theorem, close match* — In the category of relative assemblies, regular epimorphisms coincide with effective surjections, partitioned assemblies are regular-projective and provide regular-projective covers of every assembly, assemblies form a regular Heyting category, and the realizability topos embeds fully faithfully into TriposSet. (7 declarations; van Oosten 2008)
- *theorem, narrower than source* — Finitary extensivity of the category of relative assemblies: finite coproducts exist and are disjoint and universal. (3 declarations; Carboni, Lack & Walters 1993)
- *theorem, close match* — Internal validity of Markov's Principle and uniform Church's Thesis over Kleene's first PCA, together with failure of the law of excluded middle and non-projectivity of the natural numbers assembly with respect to arbitrary epimorphisms. (4 declarations; Hyland 1982)

**Sources**: [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Carboni, Lack & Walters 1993](https://doi.org/10.1016/0022-4049(93)90035-r), *Introduction to extensive and distributive categories*; [Hyland 1982](https://doi.org/10.1016/s0049-237x(09)70129-6), *The effective topos*


### Gödel's System `T`, Dialectica Soundness, and Howard–Bezem Majorizability

`PaperLib.Logic.Realizability.DialecticaMajorizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Realizability/DialecticaMajorizability.lean) · 49 public theorems · 63 definitions · 1,452 lines

Formalization of Gödel's finite-type calculus `T`, Tait–Newman strong normalization and Church–Rosser confluence, Gödel's functional (Dialectica) interpretation for weakly extensional Heyting and Peano arithmetic in all finite types with `Π^0_2` witness extraction, and Howard–Bezem strong hereditary majorizability with uniform fan bounding, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Logic.Realizability.Dialectica.SystemTType`, `PaperLib.Logic.Realizability.Dialectica.GodelSystemTTerm`, `PaperLib.Logic.Realizability.Dialectica.SystemTStep`: intrinsically typed System `T` terms, standard set-theoretic evaluation, and one-step `βι`-reduction.
- `PaperLib.Logic.Realizability.Dialectica.TaitComputable`: Tait's reducibility-candidates predicate for strong normalization.
- `PaperLib.Logic.Realizability.Dialectica.HAOmegaFormula`, `PaperLib.Logic.Realizability.Dialectica.dialMatrix`, `PaperLib.Logic.Realizability.Dialectica.OmegaProvable`: syntax and Hilbert-style proof systems for `WE-HA^ω + AC + IP_∀ + MP^ω` and `WE-PA^ω`, together with the single-type Dialectica translation and Gödel–Gentzen negative translation `negTrans`.
- `PaperLib.Logic.Realizability.Dialectica.StrongMaj`, `PaperLib.Logic.Realizability.Dialectica.majorant`: Howard–Bezem strong hereditary majorizability and syntactic majorant translation.

**Main results**

- `PaperLib.Logic.Realizability.Dialectica.systemT_taitComputability_strongNormalize`: Tait–Newman strong normalization, confluence, Church–Rosser, and unique normal forms for System `T`.
- `PaperLib.Logic.Realizability.Dialectica.dialecticaTranslation_haOmega_soundness`: soundness of Gödel's Dialectica interpretation for `WE-HA^ω + AC + IP_∀ + MP^ω`.
- `PaperLib.Logic.Realizability.Dialectica.dialectica_pi02_extraction`, `PaperLib.Logic.Realizability.Dialectica.paOmega_pi02_extraction`: `Π^0_2` witness extraction for `WE-HA^ω + AC + IP_∀ + MP^ω` and classical `WE-PA^ω`.
- `PaperLib.Logic.Realizability.Dialectica.howardBezem_hereditaryMajorizability_fan`: strong hereditary majorizability of closed System `T` terms and uniform fan bounding.

**Literature-linked results**

- *theorem, close match* — Tait's computability (reducibility candidates) method proving strong normalization (termination of βι-reduction) for all terms of Gödel's System T. (6 declarations; Tait 1967)
- *theorem, narrower than source* — Newman's lemma (terminating and locally confluent implies confluent and Church–Rosser with unique normal forms), applied to βι-reduction in Gödel's System T. (2 declarations; Newman 1942)
- *theorem, close match* — Soundness of Gödel's Dialectica interpretation for WE-HA^ω + AC + IP_∀ + MP^ω, yielding consistency and Π^0_2 witness extraction by closed System T terms. (4 declarations; Gödel 1958)
- *theorem, close match* — Gödel–Gentzen negative translation embedding classical WE-PA^ω into intuitionistic WE-HA^ω + MP^ω, combined with the Dialectica interpretation to extract System T witnesses for Π^0_2 theorems of classical arithmetic in all finite types. (4 declarations; Kohlenbach 2008)
- *theorem, close match* — Every closed System T functional is strongly hereditarily majorizable, yielding uniform fan bounds on continuous type-2 functionals. (1 declaration; Bezem 1985)

**Sources**: [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Troelstra 1973](https://doi.org/10.1007/bfb0066739), *Metamathematical Investigation of Intuitionistic Arithmetic and Analysis*; [Avigad & Feferman 1998](https://doi.org/10.1016/s0049-237x(98)80020-7), *Gödel’s Functional (“Dialectica”) Interpretation*; [Gödel 1958](https://doi.org/10.1111/j.1746-8361.1958.tb01464.x), *Über eine bisher noch nicht benützte Erweiterung des finiten Standpunktes*; [Tait 1967](https://doi.org/10.2307/2271658), *Intensional interpretations of functionals of finite type I*; [Newman 1942](https://doi.org/10.2307/1968867), *On Theories with a Combinatorial Definition of "Equivalence"*; [Bezem 1985](https://doi.org/10.2307/2274319), *Strongly majorizable functionals of finite type: A model for barrecursion containing discontinuous functionals*


### Combinatory Completeness in PCAs and Kleene Realizability Soundness for Heyting Arithmetic

`PaperLib.Logic.Realizability.HeytingRealizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Realizability/HeytingRealizability.lean) · 52 public theorems · 46 definitions · 1,494 lines

Combinatory completeness, primitive recursion, `HA` syntax and natural deduction, abstract Kleene and $q$-realizability over any PCA, and `HA` metatheorems under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.Realizability.Heyting.PartialCombinatoryAlgebra`: PCA typeclass alias.
- `PaperLib.Logic.Realizability.Heyting.recElem`, `recComb`, `addComb`, `mulComb`: PCA recursion.
- `PaperLib.Logic.Realizability.Heyting.HATerm`, `HAFormula`, `HAProvable`: `HA` syntax/proofs.
- `PaperLib.Logic.Realizability.Heyting.kleeneRealizes`, `envCode`, `qRealizes`: realizability.

**Main results**

- `PaperLib.Logic.Realizability.Heyting.pca_combinatoryCompleteness_lambda`, `pca_combinatoryCompleteness_unary`: multivariable and unary combinatory completeness.
- `PaperLib.Logic.Realizability.Heyting.haProvable_kleeneRealizes_sound`, `intuitionisticHeyting_realizability_sound`: Kleene realizability soundness over any PCA.
- `PaperLib.Logic.Realizability.Heyting.intuitionisticHeyting_qRealizability_sound`, `ha_consistent`, `ha_sound_eq`, `ha_disjunction_property`, `ha_numerical_existence_property`: $q$-realizability soundness and `HA` metatheorems.

**Literature-linked results**

- *theorem, close match* — Partial combinatory algebra (PCA) with combinators K and S and multivariable combinatory completeness via bracket abstraction, supporting Booleans, pairing, Curry numerals, fixed points, and primitive recursion combinators. (6 declarations; Feferman 1975)
- *theorem, broader than source* — Soundness of Kleene realizability for intuitionistic Heyting arithmetic (proved by Nelson for Kleene's numerical realizability and generalized here to any PCA), yielding consistency and equational soundness. (4 declarations; Nelson 1947)
- *theorem, broader than source* — Kleene q-realizability (coupling realizability with provability) and its soundness for HA over any PCA, deriving the syntactic Disjunction Property and Numerical Existence Property of Heyting arithmetic. (4 declarations; Troelstra 1973)

**Sources**: [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*; [Troelstra 1973](https://doi.org/10.1007/bfb0066739), *Metamathematical Investigation of Intuitionistic Arithmetic and Analysis*; [Beeson 1985](https://doi.org/10.1007/978-3-642-68952-9), *Foundations of Constructive Mathematics*; [Feferman 1975](https://doi.org/10.1007/bfb0062852), *A language and axioms for explicit mathematics*; [Kleene 1945](https://doi.org/10.2307/2269016), *On the interpretation of intuitionistic number theory*; [Nelson 1947](https://doi.org/10.1090/s0002-9947-1947-0025420-1), *Recursive Functions and Intuitionistic Number Theory*


### Partial Combinatory Algebras, Combinatory Completeness, and Kleene Realizability Soundness

`PaperLib.Logic.Realizability.KleeneRealizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Realizability/KleeneRealizability.lean) · 45 public theorems · 49 definitions · 1,451 lines

Unified, universe-polymorphic foundation for PCAs, combinatory completeness, certified combinatory programming, Kleene realizability, Kreisel modified realizability over finite types, formal Church's Thesis (`CT₀`), and non-realizability of excluded middle, under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.Realizability.Kleene.PartialCombinatoryAlgebra`, `PCATerm`, `ElementarySubPCA`, `PCAHom`: canonical PCA interface, applicative terms, subalgebras, and homomorphisms.
- `PaperLib.Logic.Realizability.Kleene.lambdaStar`, `iElem`, `bElem`, `cElem`, `wElem`, `condComb`: bracket abstraction and standard combinatory programming toolkit.
- `PaperLib.Logic.Realizability.Kleene.ModType`, `modType`, `modRealizes`, `ctxModRealizes`: finite types and Kreisel modified realizability for `HA`.
- `PaperLib.Logic.Realizability.Kleene.HACTFormula`, `hactRealizes`, `HAPlusCT₀`, `lemHaltingFormula`: extended arithmetic language with Kleene's $T$-predicate and `HA + CT₀`.

**Main results**

- `PaperLib.Logic.Realizability.Kleene.pca_combinatoryCompleteness_lambdaStar`, `pca_pairing_numerals_fixpoint`: combinatory completeness and certified combinatory programming.
- `PaperLib.Logic.Realizability.Kleene.kleeneFirst_secondRecursionTheorem`, `kleeneFirst_secondRecursion_papp`: Kleene's Second Recursion Theorem in `ℕ` and `KleeneFirst`.
- `PaperLib.Logic.Realizability.Kleene.kleeneRealizes_heytingArithmetic_sound`, `qRealizes_heytingArithmetic_sound`: Nelson's realizability soundness and `HA` metatheorems.
- `PaperLib.Logic.Realizability.Kleene.haProvable_modRealizes_sound`, `modRealizes_program_extraction`, `modRealizes_independence_of_premise`: Kreisel modified realizability soundness, witness extraction, and Independence of Premise.
- `PaperLib.Logic.Realizability.Kleene.kleeneFirst_realizes_ct0_uniform`, `haPlusCT₀_realizes_sound`, `ha_plus_ct0_consistent`, `exists_realizesAllLEM_iff_computablePred`, `ha_plus_ct0_not_provable_lem_halting`: uniform realizability of `CT₀`, consistency of `HA + CT₀`, and unprovability of halting LEM.

**Literature-linked results**

- *theorem, close match* — Combinatory completeness (bracket abstraction λ*) and standard combinatory programming (Booleans, pairing, Curry numerals, and fixed-point combinator) in an arbitrary partial combinatory algebra. (5 declarations; Feferman 1975)
- *theorem, close match* — Kleene's Second Recursion Theorem for Gödel-numbered partial recursive functions: for every total computable f : ℕ → ℕ there is a code index e whose partial recursive function agrees identically with that of f(e). (2 declarations; Kleene 1938)
- *theorem, broader than source* — Soundness of Kleene realizability for Heyting arithmetic (generalized here to any PCA), yielding consistency and equational soundness. (4 declarations; Nelson 1947)
- *theorem, broader than source* — Soundness of Kleene q-realizability for Heyting arithmetic over any PCA, deriving the syntactic Disjunction Property and Numerical Existence Property. (3 declarations; Troelstra 1973)
- *theorem, close match* — Soundness of Kreisel's modified realizability for Heyting arithmetic, yielding consistency, program extraction, and validation of Independence of Premise. (4 declarations; Kreisel 1959)
- *theorem, close match* — Uniform realizability of formal Church's Thesis (CT_0) in Kleene's first PCA, soundness and consistency of HA + CT_0, characterization of realizable instances of Excluded Middle as computable predicates, and unprovability of halting Excluded Middle in HA + CT_0. (8 declarations; Troelstra 1973)

**Sources**: [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*; [Troelstra 1998](https://doi.org/10.1016/s0049-237x(98)80021-9), *Realizability*; [Kohlenbach 2008](https://doi.org/10.1007/978-3-540-77533-1), *Applied Proof Theory: Proof Interpretations and Their Use in Mathematics*; [Odifreddi 1989](https://doi.org/10.2307/2274492), *Classical Recursion Theory: The Theory of Functions and Sets of Natural Numbers*; [Feferman 1975](https://doi.org/10.1007/bfb0062852), *A language and axioms for explicit mathematics*; [Kleene 1938](https://doi.org/10.2307/2267778), *On notation for ordinal numbers*; [Nelson 1947](https://doi.org/10.1090/s0002-9947-1947-0025420-1), *Recursive Functions and Intuitionistic Number Theory*; [Troelstra 1973](https://doi.org/10.1007/bfb0066739), *Metamathematical Investigation of Intuitionistic Arithmetic and Analysis*; [Kreisel 1959](https://zbmath.org/?q=an%3A0134.01001), *Interpretation of analysis by means of constructive functionals of finite types*; [Engeler 1981](https://doi.org/10.1007/bf02483849), *Algebras and combinators*


### Heyting Prealgebra Triposes, Realizability Triposes, and Hyland's Effective Topos

`PaperLib.Logic.Realizability.TriposEffectiveTopos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Realizability/TriposEffectiveTopos.lean) · 31 public theorems · 38 definitions · 1,475 lines

Develops Heyting prealgebra triposes (`FirstOrderTripos`), their poset-reflection equivalence with `CategoryTheory.SetTripos`, relative and absolute realizability triposes over arbitrary partial combinatory algebras (`PartialCombinatoryAlgebra`) and elementary sub-PCAs (`ElementarySubPCA`), PER quotients and exactness of `TriposSet P`, and Hyland's Effective Topos `effectiveTopos` with internal Countable Choice and failure of Excluded Middle for Turing's PCA (`KleeneFirst`). All results in this module are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Logic.Realizability.Tripos.HeytingPrealgebra`, `PaperLib.Logic.Realizability.Tripos.HeytingPrealgebraHom`: Heyting prealgebras up to mutual entailment and their morphisms, with poset reflection `antisymmetrizationHeytingAlgebra`.
- `PaperLib.Logic.Realizability.Tripos.FirstOrderTripos`: Heyting-prealgebra first-order triposes over `Type u`, with poset reflection `FirstOrderTripos.toSetTripos`.
- `PaperLib.Logic.Realizability.Tripos.pcaRealizabilityPreorder`, `PaperLib.Logic.Realizability.Tripos.RelRealizabilityPred`, `PaperLib.Logic.Realizability.Tripos.relRealizabilityTripos`, `PaperLib.Logic.Realizability.Tripos.pcaRealizabilityTripos`: relative and absolute realizability triposes over arbitrary PCAs and elementary sub-PCAs.
- `PaperLib.Logic.Realizability.Tripos.effectiveTopos`, `PaperLib.Logic.Realizability.Tripos.relRealizabilityTopos`, `PaperLib.Logic.Realizability.Tripos.TriposPEREquivRel`, `PaperLib.Logic.Realizability.Tripos.natPER`: Hyland's Effective Topos, relative realizability toposes, internal equivalence relations, and the internal natural numbers object.

**Main results**

- `PaperLib.Logic.Realizability.Tripos.firstOrderTriposPosetReflectionIso`: poset-reflection equivalence between `FirstOrderTripos` and `CategoryTheory.SetTripos`.
- `PaperLib.Logic.Realizability.Tripos.pcaRealizabilityTripos_beckChevalley_generic`: certification of quantifier adjunctions, Frobenius reciprocity, pullback Beck–Chevalley, and predicate classification for `pcaRealizabilityTripos A`.
- `PaperLib.Logic.Realizability.Tripos.relRealizabilityPreTripos_kleeneSecond_strictRefinement`: strict refinement of relative realizability over `(KleeneSecond, effectiveSubPCA)`.
- `PaperLib.Logic.Realizability.Tripos.triposPEREffectiveEquivalenceCoequalizer`, `PaperLib.Logic.Realizability.Tripos.triposPERCategory_finiteLimits_exact`: exactness and elementary topos structure of `TriposSet P`.
- `PaperLib.Logic.Realizability.Tripos.effectiveTopos_countableChoice`: internal Countable Choice (`AC_ω`) in `effectiveTopos A` over any PCA `A`.
- `PaperLib.Logic.Realizability.Tripos.kleeneFirst_not_excludedMiddle_effectiveTopos`, `PaperLib.Logic.Realizability.Tripos.kleeneSecond_effective_not_excludedMiddle_terminal`: failure of Excluded Middle and non-Booleanness of the subobject classifier.

**Literature-linked results**

- *theorem, close match* — The tripos-to-topos construction TriposSet P forms an exact elementary topos with finite limits, subobject classifier, power objects, and effective coequalizers for all internal equivalence relations. (1 declaration; Hyland, Johnstone & Pitts 1980)
- *theorem, close match* — Internal Countable Choice (AC_ω) holds in the Effective Topos over any PCA, while the Law of Excluded Middle fails in the Turing realizability tripos and renders the subobject classifier of the Effective Topos non-Boolean. (4 declarations; Hyland 1982)

**Sources**: [Hyland, Johnstone & Pitts 1980](https://doi.org/10.1017/s0305004100057534), *Tripos theory*; [van Oosten 2008](https://openalex.org/W6996108781), *Realizability: An Introduction to its Categorical Side*; [Pitts 1999](https://doi.org/10.1016/s1571-0661(04)00107-0), *Tripos Theory in Retrospect*; [Hyland 1982](https://doi.org/10.1016/s0049-237x(09)70129-6), *The effective topos*; [Birkedal & van Oosten 2002](https://doi.org/10.1016/s0168-0072(01)00122-1), *Relative and modified relative realizability*


