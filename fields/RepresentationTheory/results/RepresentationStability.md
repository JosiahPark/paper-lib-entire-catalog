# Representation Stability

Area `PaperLib.RepresentationTheory.RepresentationStability` of DeepMind's PaperLib: 11 modules, 995 public theorems, 374 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FIAlgebra` | 123 | $\mathrm{FI}$-Algebras, $\mathrm{FI}$-Ideals, $\mathrm{FI}$-Modules, and Polynomial Constructions |
| `FIGraph` | 227 | $\mathrm{FI}$-Graphs, Morphisms, Edge $\mathrm{FI}$-Sets, Degree Classes, and Canonical Families |
| `FIGraphStabilization` | 25 | $\mathrm{FI}$-Graph Stabilization, Tail Complements, Copy Counts, and Dimension Polynomiality |
| `FIModule` | 155 | $\mathrm{FI}$-Modules, Morphisms, Finite Generation, and Linearization |
| `FIOrdered` | 64 | Color-Ordered Finite Injections and $\mathrm{FI}_{d,o}$-Spaces |
| `FIOrderedModule` | 32 | $\mathrm{FB}$-Modules, $\mathrm{FI}_{d,o}$-Modules, Singular Homology, and Free Modules |
| `FIOrderedPresentation` | 24 | Finite Presentation and Two-Step Exactness for $\mathrm{FI}_{d,o}$-Modules |
| `FISet` | 176 | $\mathrm{FI}$-Sets, Morphisms, Finite Generation, and Canonical Constructions |
| `FISetOrbit` | 52 | $\mathfrak{S}_n$-Orbits, Structural Stabilization, Noetherianity, and Cardinality Polynomiality |
| `HigmanWord` | 81 | Higman Subword Well-Quasi-Order and Linear Max-Weight Avoidance |
| `NagelKrullDim` | 36 | Nagel's Krull Dimension Linearity Theorem for $\mathrm{FI}$-Modules |

### $\mathrm{FI}$-Algebras, $\mathrm{FI}$-Ideals, $\mathrm{FI}$-Modules, and Polynomial Constructions

`PaperLib.RepresentationTheory.RepresentationStability.FIAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FIAlgebra.lean) · 123 public theorems · 60 definitions · 1,261 lines

Covariant functors from $\mathrm{FI}$ (`Fin m ↪ Fin n`) to commutative $R$-algebras, equivariant ideals (`FIIdeal`), semilinear modules (`FIAlgebra.Mod`), quotients, shift functors, and polynomial $\mathrm{FI}$-algebras (`mvPolynomial`, `stdPoly`, `piTensorPower`, `constPoly`, `linearVertexPoly`).

**Main declarations**

- `FIAlgebra`, `Hom`, `Iso`, `TailIsoFrom`, `const`, `shift`, `permEquiv`, `toFISet`: $\mathrm{FI}$-algebras, morphisms, isomorphisms, tail isomorphisms, constants, and shifts.
- `FIIdeal`, `instCompleteLattice`, `generate`, `generateFinset`, `IsFinitelyGenerated`, `isFinitelyGenerated_iff_exists_finite_generate`, `Hom.ker`, `Hom.comap`, `FIIdeal.shift`, `FIIdeal.degZero`, `quotient`, `quotientMk`, `quotientLift`, `Hom.quotientKerIso`, `Hom.quotientKerTailIso`: equivariant ideals, finite generation, and quotients.
- `FIAlgebra.Mod`, `Mod.permEquiv`, `Mod.Hom`, `Mod.annihilator`, `Mod.elemAnnihilator`, `Mod.elemAnnihilator_map_le`, `Mod.elemAnnihilatorShiftFIIdeal`, `Mod.annihilator_eq_iInf_elemAnnihilator`, `Mod.IsFinitelyGenerated`, `Mod.isFinitelyGenerated_iff_exists_fin_sum`, `Mod.IsGeneratedInPositiveDegree`, `Mod.subsingleton_obj_zero_of_isGeneratedInPositiveDegree`, `Mod.ofSelf`, `Mod.ofHom`, `Mod.ofQuotient`, `Mod.isFinitelyGenerated_ofQuotient`, `Mod.shift`, `Mod.isFinitelyGenerated_shift`: $\mathrm{FI}$-modules, annihilator functoriality, finite generation, scalar restriction, and shift preservation.
- `mvPolynomial`, `stdPoly`, `piTensorPower`, `piTensorPowerIsoProd`, `piTensorPowerOneIso`, `piTensorPowerZeroEquiv`, `piTensorPowerShiftObjEquiv`, `constPoly`, `linearVertexPoly`, `linearCollapseHom`, `surjective_linearCollapseHom_iff`, `ker_linearCollapseHom`, `linearCollapseQuotKerTailIso`, `isFinitelyGenerated_ofHom_linearCollapseHom_iff`, `isFinitelyGenerated_shift_ofHom_linearCollapseHom`: polynomial $\mathrm{FI}$-algebras and the variable-collapsing morphism with exact kernel and degree-$0$ degeneracy analysis.
- `degZeroTorsionMod`, `not_isGeneratedInPositiveDegree_stdPoly`, `infVarsFIIdeal`, `not_isFinitelyGenerated_infVarsFIIdeal`, `infRankConstMod`, `not_isFinitelyGenerated_infRankConstMod`: separation and non-vacuity witnesses.

**Sources**: [Nagel & Römer 2017](https://doi.org/10.1016/j.jalgebra.2017.05.011), *Equivariant Hilbert series in non-noetherian polynomial rings*; [Nagel & Römer 2019](https://doi.org/10.1016/j.jalgebra.2019.06.029), *FI- and OI-modules with varying coefficients*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### $\mathrm{FI}$-Graphs, Morphisms, Edge $\mathrm{FI}$-Sets, Degree Classes, and Canonical Families

`PaperLib.RepresentationTheory.RepresentationStability.FIGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FIGraph.lean) · 227 public theorems · 73 definitions · 1,432 lines

Covariant functors from the skeletal category $\mathrm{FI}$ (objects $\mathrm{Fin}\,n$, morphisms `Fin m ↪ Fin n`) to simple graphs and graph homomorphisms, following Ramos–White and Guan–Ramos.

**Main declarations**

- `FIGraph`, `mapHom`, `stepGraphHom`, `castLEGraphHom`, `permGraphIso`, `permGraphIso_adj`, `map_adj_iff_castLEMap`, `ne_of_adj`: core structure, morphisms, and $\mathfrak{S}_n$-action.
- `IsInduced`, `IsEventuallyInduced`, `IsEmbeddingInduced`, `IsEventuallyEmbeddingInduced`, `mapEmbedding`, `compl_map_adj_iff_isEmbeddingInduced`, `compl`: inducedness and complement.
- `orderedEdgesFISubset`, `orderedEdges`, `edges`, `orderedEdgesToEdgesHom`, `nonEdges`, `IsFiniteDegree`, `IsVertexFinitelyGenerated`, `IsFinitelyGenerated`, `isFinitelyGenerated_orderedEdges_iff_edges`, `isFinitelyGenerated_of_isInduced`, `isFinitelyGenerated_of_isEventuallyInduced`: edge $\mathrm{FI}$-sets and finite generation.
- `Hom`, `Iso`, `TailIsoFrom`, `shift`, `isInduced_shift_of_eventuallyInduced`: morphisms & shift.
- `indepNumSeq`, `cliqueNumSeq`, `indepNumSeq_mono`, `cliqueNumSeq_mono`, `HasVertexDegreeLE`, `HasVertexPolyDegLE`, `hasVertexPolyDegLE_one_iff_exists_linear_int`, `linearVertexModel`, `quadraticVertexModel`, `HasLinearVertexTail`, `HasQuadraticVertexTail`, `IsVertexLinear`, `IsVertexQuadratic`: extremal invariants and vertex growth classes.
- `empty`, `bot`, `top`, `constGraph`, `complete`, `edgeless`, `disjointUnion`, `sigma`, `replicate`, `join`, `completeBipartiteFin`, `completeBipartiteConst`, `kneser`, `johnson`, `compl_kneser_two`, `wedge`, `ofChain`: graph algebra and classical $\mathrm{FI}$-graph families.
- `edgeAt`, `collapseGraph`, `not_isFinitelyGenerated_bot_powerset`, `not_hasVertexPolyDegLE_one_kneser_two`: separation examples.

**Sources**: [Church, Ellenberg & Farb 2015](https://doi.org/10.1215/00127094-3120274), *FI-modules and stability for representations of symmetric groups*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### $\mathrm{FI}$-Graph Stabilization, Tail Complements, Copy Counts, and Dimension Polynomiality

`PaperLib.RepresentationTheory.RepresentationStability.FIGraphStabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FIGraphStabilization.lean) · 25 public theorems · 10 definitions · 941 lines

Establishes eventual embedding-inducedness and stabilized tail complements (`FIGraph.tailCompl`) for finitely generated $\mathrm{FI}$-graphs, canonical linear/quadratic tail characterizations, Ramos–White polynomiality of subgraph and induced-subgraph copy counts, and Church–Ellenberg–Farb dimension polynomiality for finitely generated $\mathrm{FI}$-modules over a field.

**Main declarations**

- `FIGraph.IsFinitelyGenerated.isEventuallyInduced`, `isEventuallyEmbeddingInduced`, `tailComplThreshold`, `tailCompl`, `isEmbeddingInduced_tailCompl`, `isFinitelyGenerated_tailCompl`, `tailComplGraphIso`, `indepNumSeq_tailCompl`, `cliqueNumSeq_tailCompl`, `tailComplVerticesTailIso`, `isVertexLinear_tailCompl_iff`, `isVertexQuadratic_tailCompl_iff`.
- `FIGraph.isVertexLinear_iff_isFinitelyGenerated_and_hasLinearVertexTail`, `FIGraph.isVertexQuadratic_iff_isFinitelyGenerated_and_hasQuadraticVertexTail`.
- `FIGraph.existsUnique_copyCount_polynomial`, `FIGraph.existsUnique_inducedSubgraphCopyCount_polynomial`.
- `FIModule.IsFinitelyGenerated.existsUnique_finrank_polynomial`.
- Witnesses: `FIGraph.tailCompl_witness_edgeAt`, `FIGraph.copyCount_top_fin_two_complete`, `FIGraph.not_exists_copyCount_polynomial_bot_powerset`, `FIGraph.not_exists_inducedSubgraphCopyCount_polynomial_bot_powerset`, `FIModule.finrank_degZeroTorsion_rat_eventually_zero`, `FIModule.not_exists_finrank_polynomial_linearize_powerset`.

**Sources**: [Church, Ellenberg & Farb 2015](https://doi.org/10.1215/00127094-3120274), *FI-modules and stability for representations of symmetric groups*; [Church, Ellenberg, Farb & Nagpal 2014](https://doi.org/10.2140/gt.2014.18.2951), *FI-modules over Noetherian rings*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### $\mathrm{FI}$-Modules, Morphisms, Finite Generation, and Linearization

`PaperLib.RepresentationTheory.RepresentationStability.FIModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FIModule.lean) · 155 public theorems · 46 definitions · 1,263 lines

Covariant functors from $\mathrm{FI}$ (objects $\mathrm{Fin}\,n$, morphisms `Fin m ↪ Fin n`) to $R$-modules over a commutative ring $R$ (Church–Ellenberg–Farb).

**Main declarations**

- `FIModule`, `toFISet`, `stepMap`, `castLEMap`, `instDistribMulActionPerm`, `instSMulCommClassPerm`, `permLinearEquiv`, `map_perm_bijective`, `exists_perm_smul_castLEMap`, `exists_perm_smul_stepMap`: core structure, transition maps, and $\mathfrak{S}_n$-action.
- `FIModule.Hom`, `FIModule.Iso`, `FIModule.TailIsoFrom`: morphisms (`AddCommGroup`, `Module R`), isomorphisms, and tail isomorphisms.
- `FISubmodule`, `instCompleteLattice`, `toFIModule`, `inclusionHom`, `quotient`, `quotientMkHom`, `generate`, `FIModule.Hom.ker`, `FIModule.Hom.range`, `FIModule.Hom.quotKerEquivRange`: complete lattice of $\mathrm{FI}$-submodules, quotients, kernels, ranges, and first isomorphism theorem.
- `IsFiniteDegree`, `IsGeneratedInDegreeLE`, `IsFinitelyGenerated`, `isGeneratedInDegreeLE_iff_step_span`, `isFinitelyGenerated_iff_isFiniteDegree_and_exists_isGeneratedInDegreeLE`, `prod`, `directSum`, `shift`: finiteness, generation degree, combinators, and shift preservation.
- `FISet.linearize`, `FISet.linearizeHom`, `FISet.linearizeIso`, `FISet.linearizeTailIsoFrom`, `FISet.finrank_linearize`, `FISet.isFiniteDegree_linearize_iff`, `FISet.isGeneratedInDegreeLE_linearize_iff`, `FISet.isFinitelyGenerated_linearize_iff`: linearization functor via `Finsupp`.
- `freeMod`, `freeModHomEquiv`, `finrank_freeMod`, `zero`, `const`, `constMod`, `stdMod`, `degZeroTorsion`, `degZeroTorsionTailIsoZero`, `finrank_constMod_rat`, `finrank_stdMod_rat`, `finrank_freeMod_two_rat`, `finrank_powersetCard_two_rat`, `finrank_linearize_powerset`, `not_isGeneratedInDegreeLE_linearize_powerset`, `not_isFinitelyGenerated_linearize_powerset`, `finrank_linearize_powerset_rat`, `not_isFinitelyGenerated_linearize_powerset_rat`: projective module $M(d)$, torsion, polynomial-dimension, and non-FG witnesses.

**Sources**: [Church, Ellenberg & Farb 2015](https://doi.org/10.1215/00127094-3120274), *FI-modules and stability for representations of symmetric groups*; [Church, Ellenberg, Farb & Nagpal 2014](https://doi.org/10.2140/gt.2014.18.2951), *FI-modules over Noetherian rings*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Color-Ordered Finite Injections and $\mathrm{FI}_{d,o}$-Spaces

`PaperLib.RepresentationTheory.RepresentationStability.FIOrdered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FIOrdered.lean) · 64 public theorems · 28 definitions · 1,382 lines

The skeletal category $\mathrm{FI}_{d,o}$ of finite ordinals and $d$-colored injections equipped with a linear ordering on each color class of the complement, together with topological $\mathrm{FI}_{d,o}$-spaces and their construction from permutation-equivariant commuting insertion maps.

**Main declarations**

- `FIOrderedHom`, `extendPerm`, `insertAtPerm`, `FIOrderedHom.id`, `FIOrderedHom.comp`, `FIOrderedHom.color`, `FIOrderedHom.orderPos`, `FIOrderedHom.ofPerm`, `FIOrderedHom.equivPerm`, `FIOrderedHom.insertStep`, `FIOrderedHom.insertAt`, `FIOrderedHom.succAbovePre`, `FIOrderedHom.insertStep_comp_ofPerm`, `FIOrderedHom.swap_insertStep_comp_insertStep`, `FIOrderedHom.insertAt_comp_insertAt_comm`, `FIOrderedHom.ofPerm_comp_insertAt`: morphisms of $\mathrm{FI}_{d,o}$ and fundamental relations.
- `FIOrderedHom.equivPermWeakComp`, `FIOrderedHom.instFintype`, `FIOrderedHom.card_fiOrderedHom`, `FIOrderedHom.card_fiOrderedHom_of_lt`, `FIOrderedHom.insertStepChain`, `FIOrderedHom.exists_factor_insertStep`, `FIOrderedHom.exists_eq_ofPerm_comp_insertStep_chain`, `FIOrderedHom.peelLast`, `FIOrderedHom.insertAt_comp_peelLast`, `FIOrderedHom.exists_insertAt_comp`, `FIOrderedHom.insertAt_comp_injective`, `FIOrderedHom.peelLast_peelLast_comm`, `FIOrderedHom.MonoFIOrderedHom`, `FIOrderedHom.factorMonoRight`, `FIOrderedHom.equivMonoProdPerm`: normal form, cardinality formula, right-permutation factorization, and step factorization.
- `FIOrderedSpace`, `FIOrderedSpace.ofInsertionMaps`, `FIOrderedSpace.ofInsertionMaps_obj`, `FIOrderedSpace.ofInsertionMaps_map_ofPerm`, `FIOrderedSpace.ofInsertionMaps_map_insertAt`, `FIOrderedSpace.ofInsertionMaps_map_insertStep`: topological $\mathrm{FI}_{d,o}$-spaces and construction from permutation-equivariant commuting insertion maps.

**Sources**: [Church & Farb 2013](https://doi.org/10.1016/j.aim.2013.06.016), *Representation theory and homological stability*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### $\mathrm{FB}$-Modules, $\mathrm{FI}_{d,o}$-Modules, Singular Homology, and Free Modules

`PaperLib.RepresentationTheory.RepresentationStability.FIOrderedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FIOrderedModule.lean) · 32 public theorems · 38 definitions · 836 lines

Representation theory of the category $\mathrm{FI}_{d,o}$: $\mathrm{FB}$-modules, $\mathrm{FI}_{d,o}$-modules, submodules, quotients, singular homology functors from $\mathrm{FI}_{d,o}$-spaces, representable free modules $M^{\mathrm{FI}_{d,o}}(n)$ with their exact rank formula, and the left adjoint free-module functor $M^{\mathrm{FI}_{d,o}}(W)$.

**Main declarations**

- `FBModule`, `FBModule.Hom`, `FBModule.IsGeneratedInDegreeLE`, `FBModule.IsFinitelyGenerated`, `FBModule.singleReg`, `FBModule.truncate`, `FBModule.freeOnFinset`: $\mathrm{FB}$-modules (sequences of $\mathfrak{S}_n$-representations) and finiteness predicates.
- `FIOrderedModule`, `FIOrderedModule.Hom`, `FIOrderedModule.Iso`, `FIOrderedModule.toFBModule`, `FIOrderedSubmodule`, `FIOrderedModule.Hom.ker`, `FIOrderedModule.Hom.range`: $\mathrm{FI}_{d,o}$-modules, morphisms, submodules, kernels, and ranges.
- `FIOrderedSpace.singularHomologyModule`: singular homology $\mathrm{FI}_{d,o}$-module associated to a topological $\mathrm{FI}_{d,o}$-space.
- `FIOrderedModule.freeMod`, `FIOrderedModule.finrank_freeMod`, `FIOrderedModule.freeModOfFB`, `FIOrderedModule.freeModOfFBHomEquiv`, `FIOrderedModule.freeModOfFB_isFiniteDegree`, `FIOrderedModule.freeModOfFBSingleRegIso`: representable free modules, rank formula $m! \binom{m - n + d - 1}{d - 1}$, and the left adjoint free-module functor $M^{\mathrm{FI}_{d,o}}(W)$ via right-$\mathfrak{S}_n$ orbit representatives.

**Sources**: [Church, Ellenberg & Farb 2015](https://doi.org/10.1215/00127094-3120274), *FI-modules and stability for representations of symmetric groups*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Finite Presentation and Two-Step Exactness for $\mathrm{FI}_{d,o}$-Modules

`PaperLib.RepresentationTheory.RepresentationStability.FIOrderedPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FIOrderedPresentation.lean) · 24 public theorems · 11 definitions · 1,061 lines

Generation degree, finite generation, finite presentation, Schanuel presentation independence over Noetherian rings, and two-step exactness bridging insertion relations with kernel generation for $\mathrm{FI}_{d,o}$-modules.

**Main declarations**

- `FIOrderedModule.IsGeneratedInDegreeLE`, `FIOrderedModule.stepInsertMap`, `FIOrderedModule.isGeneratedInDegreeLE_iff_step_span`, `FIOrderedModule.IsFinitelyGenerated`, `FIOrderedModule.isFinitelyGenerated_iff_finite_and_generatedInDegreeLE`, `FIOrderedModule.IsFinitelyPresented`, `FIOrderedModule.IsPresentedInDegreeLE`, `FIOrderedModule.IsPresentedInDegreeLE.mono`, `FIOrderedModule.ker_isFinitelyGenerated_of_isFinitelyPresented`, `FIOrderedModule.exists_finitePresentation_of_isFinitelyPresented`: generation degree, finite generation, finite presentation, and Schanuel presentation independence over Noetherian commutative rings.
- `FIOrderedModule.twoStepRelMap`, `FIOrderedModule.stepInsertMap_comp_twoStepRelMap`, `FIOrderedModule.surjective_stepInsertMap_freeModOfFB`, `FIOrderedModule.ker_stepInsertMap_freeModOfFB_eq_range_twoStepRelMap`, `FIOrderedModule.stepInsertQuotMap`, `FIOrderedModule.kerStepInsertQuotMapEquiv`, `FIOrderedModule.ker_isGeneratedInDegreeLE_of_ker_stepInsertQuotMap_eq_bot`, `FIOrderedModule.isPresentedInDegreeLE_of_ker_stepInsertQuotMap_eq_bot`, `FIOrderedModule.not_ker_isGeneratedInDegreeLE_of_ker_stepInsertQuotMap_ne_bot`, `FIOrderedModule.not_isFinitelyPresented_of_frequently_ker_stepInsertQuotMap_ne_bot`: two-step exactness on free $\mathrm{FI}_{d,o}$-modules and the snake-lemma presentation bridge.

**Sources**: [Church, Ellenberg & Farb 2015](https://doi.org/10.1215/00127094-3120274), *FI-modules and stability for representations of symmetric groups*; [Church, Ellenberg, Farb & Nagpal 2014](https://doi.org/10.2140/gt.2014.18.2951), *FI-modules over Noetherian rings*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### $\mathrm{FI}$-Sets, Morphisms, Finite Generation, and Canonical Constructions

`PaperLib.RepresentationTheory.RepresentationStability.FISet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FISet.lean) · 176 public theorems · 45 definitions · 1,157 lines

Covariant functors from the skeletal category $\mathrm{FI}$ (objects $\mathrm{Fin}\,n$, morphisms `Fin m ↪ Fin n`) to `Type u`.

**Main declarations**

- `FISet`, `stepEmb`, `stepMap`, `castLEMap`, `instMulActionPerm`, `permEquiv`, `map_perm_bijective`, `exists_perm_trans_castLEEmb`, `exists_perm_smul_castLEMap`, `exists_perm_smul_stepMap`: core structure, transition maps, and $\mathfrak{S}_n$-action.
- `FISet.Hom`, `FISet.Iso`, `FISet.TailIsoFrom`: morphisms, isomorphisms, and tail isomorphisms.
- `FISubset`, `instCompleteLattice`, `toFISet`, `inclusionHom`, `generate`, `FISet.Hom.range`: complete lattice of $\mathrm{FI}$-subsets.
- `IsFiniteDegree`, `IsGeneratedInDegreeLE`, `IsFinitelyGenerated`, `IsInjective`, `IsEventuallyInjective`, `isGeneratedInDegreeLE_iff_step_surjective`, `isFinitelyGenerated_iff_exists_finite_generate`: finiteness, generation, and injectivity.
- `empty`, `const`, `fin`, `orderedTuple`, `powersetCard`, `quotientTuple`, `sum`, `sigma`, `prod`, `shift`, `natCard_orderedTuple`, `natCard_powersetCard`, `natCard_quotientTuple_mul_card`, `natCard_quotientTuple`: canonical constructions.
- `powerset`, `collapseAt`: non-finitely-generated and non-injective separation witnesses.

**Sources**: [Church, Ellenberg & Farb 2015](https://doi.org/10.1215/00127094-3120274), *FI-modules and stability for representations of symmetric groups*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### $\mathfrak{S}_n$-Orbits, Structural Stabilization, Noetherianity, and Cardinality Polynomiality

`PaperLib.RepresentationTheory.RepresentationStability.FISetOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/FISetOrbit.lean) · 52 public theorems · 30 definitions · 1,081 lines

Orbit theory and tail-structure theorems for finitely generated $\mathrm{FI}$-sets: Ramos–Speyer–White Theorem A, Noetherianity of `FISubset`, eventual injectivity, cardinality polynomiality, low-degree ($d \le 2$) classifications, and concrete witnesses.

**Main declarations**

- `FISet.orbitType`, `FISet.orbitMk`, `FISet.orbitCount`, `FISet.orbitMap`, `FISet.orbitStepMap`: degreewise $\mathfrak{S}_n$-orbits and functorial orbit transition maps.
- `FISet.exists_orbitCount_eventually_const`, `FISet.orbitMap_bijective_of_orbitCount_const`: eventual stabilization and bijectivity of orbit transition maps.
- `FISet.orbitComponent`, `FISet.orbitDecompositionTailIso`: tail decomposition into single-orbit components.
- `FISet.exists_tailIsoFrom_sigma_quotientTuple_le`, `FISet.exists_tailIsoFrom_sigma_quotientTuple`: Ramos–Speyer–White Theorem A (tail isomorphism to a finite disjoint union of `quotientTuple (d i) (H i)` with `d i ≤ g`).
- `FISubset.isFinitelyGenerated`, `FISet.exists_stabilizes_of_monotone`, `FISet.wellFoundedGT_fisubset`, `FISet.IsFinitelyGenerated.isEventuallyInjective`: Noetherianity and eventual injectivity.
- `FISet.quotientTupleCardPoly`, `FISet.natCard_quotientTuple_cast_eq_eval`, `FISet.existsUnique_card_polynomial_of_isFinitelyGenerated`, `FISet.cardPoly`, `FISet.cardPoly_eq_sum_quotientTupleCardPoly`, `FISet.cardPoly_natDegree_eq_sup`, `FISet.cardPoly_natDegree_le_iff_forall_le`: cardinality polynomiality and degree bounds.
- `FISet.quotientTupleBotIso`, `FISet.quotientTupleTopIso`, `FISet.quotientTupleZeroIso`, `FISet.quotientTupleOneIso`, `FISet.subgroup_perm_fin_two_eq_bot_or_top`, `FISet.exists_tailIsoFrom_linear`, `FISet.exists_tailIsoFrom_quadratic`: low-degree classifications ($d \le 1$ and $d \le 2$).
- `FISet.cardPoly_fin`, `FISet.cardPoly_orderedTuple_two`, `FISet.cardPoly_powersetCard_two`, `FISet.cardPoly_collapseAt`, `FISet.orbitCount_collapseAt_self_and_succ`, `FISet.not_exists_card_polynomial_powerset`: concrete witnesses.

**Sources**: [Church, Ellenberg & Farb 2015](https://doi.org/10.1215/00127094-3120274), *FI-modules and stability for representations of symmetric groups*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### Higman Subword Well-Quasi-Order and Linear Max-Weight Avoidance

`PaperLib.RepresentationTheory.RepresentationStability.HigmanWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/HigmanWord.lean) · 81 public theorems · 16 definitions · 1,005 lines

Word-combinatorial engine behind Nagel's theorem on `OI`-ideals over a finite preordered alphabet `α` (e.g. `Finset (Fin d)` ordered by `⊆`):

1. **Higman WQO & finite basis (`List`)**: Reuses Mathlib's `Set.PartiallyWellOrderedOn.partiallyWellOrderedOn_sublistForall₂` to show that `List.SublistForall₂ (· ≤ ·)` is a WQO on `List α` (`List.partiallyWellOrderedOn_sublistForall₂_le`), deducing finite generating bases for upward-closed sets (`List.exists_finset_basis_sublistForall₂`), reversal/snoc identities, and the `OI` bridge (`List.sublistForall₂_ofFn_iff`).
2. **Greedy prefix-matching monotone DFA (`SubwordAvoidance`)**: For `F : Finset (List α)`, `State F := ∀ u : F, Fin (u.1.length + 1)` tracks the maximal prefix length of each `u ∈ F` embedded in `w` (`sublistForall₂_take_iff_le_prefixMatch`). Since `q ≤ stepDFA F q c` (`le_stepDFA`), the transition graph is a finite DAG with self-loops only, and `Avoids F w ↔ IsAccepting F (runDFA F w)` (`avoids_iff_isAccepting_runDFA`).
3. **Eventual linearity of maximum weight**: Compressing self-loops (`compress`) decomposes runs into strict accepting runs of length `≤ maxRank F` plus self-loop dwells. Optimizing affine profiles across strict accepting runs proves the dichotomy (`eventually_empty_or_linear_max_weight`, `eventually_empty_or_linear_max_weight_nat`), uniqueness (`linear_max_weight_unique`), and intercept nonnegativity (`nonneg_intercept_of_upwardClosed`).
4. **Order-embedding (`OI`) bridge**: Transports finite bases and eventual linearity to upward-closed families `U : ∀ n : ℕ, Set (Fin n → α)` under `Fin m ↪o Fin n`.
5. **Nontrivial witnesses**: Empty-tail (`{[(0 : Fin 2)]}`), positive-intercept (`B = 2`), zero-intercept (`B = 0`), and negative *local* strict-chain intercept (`-2 < 0`).

**Main declarations**

- `List.partiallyWellOrderedOn_sublistForall₂_le`, `List.exists_finset_basis_sublistForall₂`, `List.sublistForall₂_reverse_iff`, `List.sublistForall₂_append_singleton_iff`, `List.sublistForall₂_ofFn_iff`
- `SubwordAvoidance.Avoids`, `SubwordAvoidance.wordWeight`, `SubwordAvoidance.nextPrefix`, `SubwordAvoidance.prefixMatch`, `SubwordAvoidance.sublistForall₂_take_iff_le_prefixMatch`, `SubwordAvoidance.State`, `SubwordAvoidance.initState`, `SubwordAvoidance.IsAccepting`, `SubwordAvoidance.stepDFA`, `SubwordAvoidance.runFrom`, `SubwordAvoidance.runDFA`, `SubwordAvoidance.le_stepDFA`, `SubwordAvoidance.stepDFA_eq_self_iff`, `SubwordAvoidance.avoids_iff_isAccepting_runDFA`
- `SubwordAvoidance.stateRank`, `SubwordAvoidance.maxRank`, `SubwordAvoidance.IsStrictRun`, `SubwordAvoidance.visitedStates`, `SubwordAvoidance.compress`, `SubwordAvoidance.wordWeight_le_of_compress_loop_bound`, `SubwordAvoidance.exists_word_of_selfLoop`
- `SubwordAvoidance.eventually_empty_or_linear_max_weight_avoids`, `SubwordAvoidance.eventually_empty_or_linear_max_weight_nat`, `SubwordAvoidance.eventually_empty_or_linear_max_weight`, `SubwordAvoidance.linear_max_weight_unique`, `SubwordAvoidance.nonneg_intercept_of_upwardClosed`
- `SubwordAvoidance.exists_finset_basis_orderEmbedding`, `SubwordAvoidance.eventually_empty_or_linear_max_weight_orderEmbedding_nat`, `SubwordAvoidance.eventually_empty_or_linear_max_weight_orderEmbedding`
- `SubwordAvoidance.avoids_fin2_singleton_zero_nil`, `SubwordAvoidance.not_avoids_fin2_singleton_zero_of_pos`, `SubwordAvoidance.linear_witness_fin2_pos_intercept`, `SubwordAvoidance.linear_witness_fin2_zero_intercept`, `SubwordAvoidance.exists_strictRun_neg_local_intercept`

**Sources**: [Higman 1952](https://doi.org/10.1112/plms/s3-2.1.326), *Ordering by Divisibility in Abstract Algebras*; [Cohen 1967](https://doi.org/10.1016/0021-8693(67)90039-7), *On the laws of a metabelian variety*; [Sam & Snowden 2017](https://doi.org/10.1090/jams/859), *Gröbner methods for representations of combinatorial categories*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Nagel's Krull Dimension Linearity Theorem for $\mathrm{FI}$-Modules

`PaperLib.RepresentationTheory.RepresentationStability.NagelKrullDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationStability/NagelKrullDim.lean) · 36 public theorems · 17 definitions · 862 lines

This module develops the degreewise module Krull dimension API for $\mathrm{FI}$-modules over an $\mathrm{FI}$-algebra and proves **Nagel's Krull dimension linearity theorem** for finitely generated $\mathrm{FI}$-modules over the polynomial tensor power $\mathrm{FI}$-algebra $(B^{\otimes d})_\bullet = K[\mathrm{Fin}\,d \times \mathrm{Fin}\,\bullet]$ over an arbitrary field $K$.

**Main declarations**

- `ringKrullDim_quotient_biInf`, `ringKrullDim_quotient_iInf`: general commutative-algebra formula $\dim(R / \bigcap_{i \in s} J_i) = \sup_{i \in s} \dim(R / J_i)$ for finite intersections of ideals.
- `FIAlgebra.Mod.Iso`, `FIAlgebra.Mod.TailIsoFrom`, `FIAlgebra.Mod.krullDim`, `FIAlgebra.Mod.krullDim_def`, `FIAlgebra.Mod.krullDim_eq_bot_iff`, `FIAlgebra.Mod.krullDim_ne_bot_iff`, `FIAlgebra.Mod.krullDim_shift`, `FIAlgebra.Mod.Iso.krullDim_eq`, `FIAlgebra.Mod.TailIsoFrom.krullDim_eq`, `FIAlgebra.Mod.krullDim_ofQuotient`, `FIAlgebra.Mod.krullDim_ofSelf`, `FIAlgebra.Mod.krullDim_ofHom`: module Krull dimension API and invariance under isomorphisms and tail isomorphisms.
- `FIAlgebra.Mod.eventually_subsingleton_or_linear_krullDim_piTensorPower`: Nagel's dichotomy for any finitely generated $\mathrm{FI}$-module $M$ over `FIAlgebra.piTensorPower K d` ($K$ a field): either $M_n$ is eventually trivial ($\dim M_n = \bot$) or there exist $A \in \mathbb{N}$, $B \in \mathbb{Z}$, $N \in \mathbb{N}$ such that $\dim M_n = A n + B \in \mathbb{N}$ for all $n \ge N$.
- `FIAlgebra.Mod.eventually_linear_krullDim_piTensorPower_of_frequently_nontrivial`, `FIAlgebra.Mod.eventually_linear_krullDim_piTensorPower_iff`: sharp characterization of eventual finite linear Krull dimension via non-eventual vanishing ($\forall N,\ \exists n \ge N,\ M_n \ne 0$).
- `FIAlgebra.Mod.krullDim_ofSelf_piTensorPower`, `FIAlgebra.Mod.krullDim_degZeroTorsionMod_of_pos`, `FIAlgebra.Mod.not_eventually_linear_krullDim_degZeroTorsionMod`, `FIAlgebra.Mod.evenParityMod`, `FIAlgebra.Mod.not_isFinitelyGenerated_evenParityMod`, `FIAlgebra.Mod.not_eventually_subsingleton_or_linear_krullDim_evenParityMod`: concrete positive and sharpness witnesses.

**Sources**: [Nagel & Römer 2017](https://doi.org/10.1016/j.jalgebra.2017.05.011), *Equivariant Hilbert series in non-noetherian polynomial rings*; [Nagel & Römer 2019](https://doi.org/10.1016/j.jalgebra.2019.06.029), *FI- and OI-modules with varying coefficients*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


