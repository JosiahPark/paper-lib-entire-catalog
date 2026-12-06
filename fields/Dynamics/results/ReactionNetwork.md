# Reaction Network

Area `PaperLib.Dynamics.ReactionNetwork` of DeepMind's PaperLib: 7 modules, 224 public theorems, 108 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 65 | Chemical Reaction Networks, Linkage Structure, and Deficiency |
| `EuclideanGraph` | 42 | Euclidean Embedded Reaction Networks, Graphic Properties, and Deficiency Zero |
| `Kinetics` | 42 | Chemical Kinetics, Linear Stability, Power-Law Systems, and ACR |
| `LogParam` | 32 | Log-Parametrization, Multistationarity, and Independent Decompositions |
| `MstWitnesses` | 6 | Separation Witnesses for the Meshkat–Shiu–Torres Hypotheses |
| `OneSpecies` | 36 | One-Species Reaction Networks, Arrow Diagrams, and MST Sufficiency |
| `RankOneACR` | 1 | Meshkat–Shiu–Torres Necessity and Separation Witnesses for Rank-One MAK Systems |

### Chemical Reaction Networks, Linkage Structure, and Deficiency

`PaperLib.Dynamics.ReactionNetwork.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ReactionNetwork/Basic.lean) · 65 public theorems · 28 definitions · 872 lines

Reusable mathematical foundations for chemical reaction network theory (CRNT) over an arbitrary finite species type `S`:

1. **Reaction networks and complex-space linear algebra**: `Dynamics.ReactionNetwork` (nonempty complexes and loopless, non-isolated reaction graphs), `ReactionNetwork.reactionVector`, `ReactionNetwork.stoichSubspace`, `ReactionNetwork.rank`, `ReactionNetwork.mapOfComplexes` ($Y$), `ReactionNetwork.incidenceMap` ($I_a$), and `ReactionNetwork.stoichMap` ($N = Y \circ I_a$), with `ReactionNetwork.range_stoichMap_eq`.
2. **Linkage classes and structural classes**: `ReactionNetwork.reactionDigraph`, `ReactionNetwork.LinkageClass` (weakly connected components), `ReactionNetwork.StrongLinkageClass` (strongly connected components), `ReactionNetwork.IsWeaklyReversible`, `ReactionNetwork.IsTMinimal`, and `ReactionNetwork.IsCycleTerminal`.
3. **Incidence rank, deficiency identity, and Feinberg's deficiency-zero lemma**: `ReactionNetwork.finrank_range_incidenceMap` ($\dim \mathrm{Im}(I_a) = n - l$), `ReactionNetwork.deficiency` ($\delta = n - l - s$), `ReactionNetwork.deficiency_eq_finrank_ker_inf_range` ($\delta = \dim(\ker Y \cap \mathrm{Im}(I_a))$), and `ReactionNetwork.stoichMap_eq_zero_iff_incidenceMap_eq_zero_of_deficiency_zero`.
4. **Embedded and non-embedded subnetworks**: `ReactionNetwork.embeddedSubnetwork`, `ReactionNetwork.activeSpecies`, and `ReactionNetwork.nonEmbeddedSubnetwork`.

**Main declarations**

- `Dynamics.ReactionNetwork`, `Dynamics.ReactionNetwork.nonempty_species`, `Dynamics.ReactionNetwork.reactions_nonempty`
- `Dynamics.ReactionNetwork.reactantComplexes`, `Dynamics.ReactionNetwork.reactionVector`, `Dynamics.ReactionNetwork.stoichSubspace`, `Dynamics.ReactionNetwork.rank`
- `Dynamics.ReactionNetwork.mapOfComplexes`, `Dynamics.ReactionNetwork.incidenceMap`, `Dynamics.ReactionNetwork.stoichMap`, `Dynamics.ReactionNetwork.range_stoichMap_eq`
- `Dynamics.ReactionNetwork.reactionDigraph`, `Dynamics.ReactionNetwork.LinkageClass`, `Dynamics.ReactionNetwork.StrongLinkageClass`, `Dynamics.ReactionNetwork.IsWeaklyReversible`, `Dynamics.ReactionNetwork.IsTMinimal`, `Dynamics.ReactionNetwork.IsCycleTerminal`
- `Dynamics.ReactionNetwork.finrank_range_incidenceMap`, `Dynamics.ReactionNetwork.deficiency`, `Dynamics.ReactionNetwork.deficiency_eq_finrank_ker_inf_range`, `Dynamics.ReactionNetwork.stoichMap_eq_zero_iff_incidenceMap_eq_zero_of_deficiency_zero`
- `Dynamics.ReactionNetwork.embeddedSubnetwork`, `Dynamics.ReactionNetwork.activeSpecies`, `Dynamics.ReactionNetwork.nonEmbeddedSubnetwork`

**Sources**: [Feinberg 2019](https://doi.org/10.1007/978-3-030-03858-8), *Foundations of Chemical Reaction Network Theory*; [Feinberg 1987](https://doi.org/10.1016/0009-2509(87)80099-4), *Chemical reaction network structure and the stability of complex isothermal reactors—I. The deficiency zero and deficiency one theorems*; [Horn & Jackson 1972](https://doi.org/10.1007/bf00251225), *General mass action kinetics*; [Joshi & Shiu 2012](https://doi.org/10.1007/s10910-012-0072-0), *Atoms of multistationarity in chemical reaction networks*


### Euclidean Embedded Reaction Networks, Graphic Properties, and Deficiency Zero

`PaperLib.Dynamics.ReactionNetwork.EuclideanGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ReactionNetwork/EuclideanGraph.lean) · 42 public theorems · 29 definitions · 920 lines

Foundational theory for chemical reaction networks embedded as finite directed graphs in Euclidean species space `σ → ℝ` (E-graphs):

1. **Euclidean reaction networks & graphic properties**: `Dynamics.EuclideanReactionNetwork σ` (`V : Finset (σ → ℝ)`, `E : Finset ((σ → ℝ) × (σ → ℝ))`, no self-loops or isolated complexes), `reactionVec`, `toDigraph`, `LinkageClass`, `linkageClassCount`, `SCC`, `IsTerminalSCC`, `IsStronglyConnectedLinkageClass`, `IsWeaklyReversible`, `IsConsistent`, and `IsWeaklyReversible.isConsistent`.
2. **Mass-action kinetics, bridges & steady states**: `HasPosRates`, `complexPower`, `massActionDrift`, `HasNatComplexes`, bridges `toMassActionNetwork` (into `ODE.MassActionNetwork`) and `toReactionNetwork` (into `Dynamics.ReactionNetwork`), `stoichiometricSubspace`, `stoichiometricCompatibilityClass`, `IsPosEquilibrium`, and `IsComplexBalancedEquilibrium`.
3. **Deficiency & deficiency-zero characterization**: `stoichiometricDim`, `deficiency` (`δ = |V| - ℓ - s`), `stoichiometricDim_add_linkageClassCount_le_card`, `deficiency_add_linkageClassCount_add_stoichiometricDim`, and `deficiency_eq_zero_iff`.
4. **Non-degenerate witnesses**: `euclideanReactionNetworkDeficiencyZeroWitness` and `euclideanReactionNetworkWeaklyReversibleConsistentWitness`.

**Public declarations** (extracted from source; the module docstring lists none)

`EuclideanReactionNetwork`, `reactionVec`, `reactionVec_def`, `reactionVec_apply`, `toDigraph`, `toDigraph_adj_iff`, `toDigraph_isLoopless`, `LinkageClass`, `toLinkageClass`, `linkageClassCount`, `linkageClassCount_def`, `SCC`, `toSCC`, `IsTerminalSCC`, `isTerminalSCC_def`, `isTerminalSCC_iff`, `IsStronglyConnectedLinkageClass`, `isStronglyConnectedLinkageClass_def`, `IsWeaklyReversible`, `isWeaklyReversible_def`, `isWeaklyReversible_iff_forall_adj`, `isWeaklyReversible_iff_forall_isTerminalSCC`, `IsConsistent`, `isConsistent_def`, `IsWeaklyReversible.isConsistent`, `HasPosRates`, `complexPower`, `complexPower_def`, `complexPower_pos`, `complexPower_one`, `massActionDrift`, `massActionDrift_def`, `massActionDrift_apply`, `HasNatComplexes`, `toMassActionNetwork`, `toMassActionNetwork_massActionDrift_eq`, `stoichiometricSubspace`, `stoichiometricSubspace_def`, `reactionVec_mem_stoichiometricSubspace`, `massActionDrift_mem_stoichiometricSubspace` …

**Sources**: [Feinberg 2019](https://doi.org/10.1007/978-3-030-03858-8), *Foundations of Chemical Reaction Network Theory*; [Craciun, Dickenstein, Shiu & Sturmfels 2009](https://doi.org/10.1016/j.jsc.2008.08.006), *Toric dynamical systems*; [Craciun 2019](https://doi.org/10.1137/17m1129076), *Polynomial Dynamical Systems, Reaction Networks, and Toric Differential Inclusions*; [Horn & Jackson 1972](https://doi.org/10.1007/bf00251225), *General mass action kinetics*; [Horn 1972](https://doi.org/10.1007/bf00255664), *Necessary and sufficient conditions for complex balancing in chemical kinetics*; [Feinberg 1972](https://doi.org/10.1007/bf00255665), *Complex balancing in general kinetic systems*; [Feinberg 1987](https://doi.org/10.1016/0009-2509(87)80099-4), *Chemical reaction network structure and the stability of complex isothermal reactors—I. The deficiency zero and deficiency one theorems*


### Chemical Kinetics, Linear Stability, Power-Law Systems, and ACR

`PaperLib.Dynamics.ReactionNetwork.Kinetics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ReactionNetwork/Kinetics.lean) · 42 public theorems · 19 definitions · 648 lines

Reusable kinetic and dynamical foundations for chemical reaction networks (`Dynamics.ReactionNetwork`):

1. **Species and complex formation rates, steady states, and linear stability**: `Dynamics.posOrthant`, `ReactionNetwork.speciesRate`, `ReactionNetwork.complexRate`, `ReactionNetwork.posEquilibria`, `ReactionNetwork.complexBalancedEquilibria`, `ReactionNetwork.stoichJacobian`, and `ReactionNetwork.IsLinearlyStableOnStoich`, together with Feinberg's deficiency-zero equilibrium theorem (`ReactionNetwork.posEquilibria_eq_complexBalanced_of_deficiency_zero`) and the rank-one stability characterization (`ReactionNetwork.isLinearlyStableOnStoich_iff_of_rank_one`).
2. **Power-law, PL-RDK, and mass-action kinetics, and PFF-equivalence**: `Dynamics.PowerLawKinetics`, `PowerLawKinetics.IsReactantDetermined`, `PowerLawKinetics.IsSFPair`, `PowerLawKinetics.kineticSubspace`, `Dynamics.MassActionKinetics`, `MassActionKinetics.toPowerLawKinetics`, differentiability and positivity on the positive orthant, and positive function factor equivalence (`ReactionNetwork.ArePffEquivalent`) preserving equilibria and linear stability.
3. **Absolute concentration robustness (ACR)**: `ReactionNetwork.HasACR`, `ReactionNetwork.HasStableACR`, `ReactionNetwork.acrSpecies`, and `ReactionNetwork.numACRSpecies`.

**Main declarations**

- `Dynamics.posOrthant`, `Dynamics.isOpen_posOrthant`
- `Dynamics.ReactionNetwork.speciesRate`, `Dynamics.ReactionNetwork.complexRate`, `Dynamics.ReactionNetwork.posEquilibria`, `Dynamics.ReactionNetwork.complexBalancedEquilibria`, `Dynamics.ReactionNetwork.posEquilibria_eq_complexBalanced_of_deficiency_zero`
- `Dynamics.ReactionNetwork.stoichJacobian`, `Dynamics.ReactionNetwork.IsLinearlyStableOnStoich`, `Dynamics.ReactionNetwork.isLinearlyStableOnStoich_iff_of_rank_one`
- `Dynamics.PowerLawKinetics`, `Dynamics.PowerLawKinetics.rate`, `Dynamics.PowerLawKinetics.IsReactantDetermined`, `Dynamics.PowerLawKinetics.IsSFPair`, `Dynamics.PowerLawKinetics.kineticSubspace`
- `Dynamics.MassActionKinetics`, `Dynamics.MassActionKinetics.toPowerLawKinetics`, `Dynamics.MassActionKinetics.rate_eq_prod_pow`
- `Dynamics.ReactionNetwork.ArePffEquivalent`, `Dynamics.ReactionNetwork.posEquilibria_eq_of_arePffEquivalent`, `Dynamics.ReactionNetwork.complexBalancedEquilibria_eq_of_arePffEquivalent`, `Dynamics.ReactionNetwork.isLinearlyStableOnStoich_iff_of_pff_factor`
- `Dynamics.ReactionNetwork.HasACR`, `Dynamics.ReactionNetwork.HasStableACR`, `Dynamics.ReactionNetwork.acrSpecies`, `Dynamics.ReactionNetwork.numACRSpecies`, `Dynamics.ReactionNetwork.numACRSpecies_le_numSpecies`

**Sources**: [Feinberg 2019](https://doi.org/10.1007/978-3-030-03858-8), *Foundations of Chemical Reaction Network Theory*; [Horn & Jackson 1972](https://doi.org/10.1007/bf00251225), *General mass action kinetics*; [Müller & Regensburger 2012](https://doi.org/10.1137/110847056), *Generalized Mass Action Systems: Complex Balancing Equilibria and Sign Vectors of the Stoichiometric and Kinetic-Order Subspaces*; [Feinberg 1972](https://doi.org/10.1007/bf00255665), *Complex balancing in general kinetic systems*; [Feinberg 1987](https://doi.org/10.1016/0009-2509(87)80099-4), *Chemical reaction network structure and the stability of complex isothermal reactors—I. The deficiency zero and deficiency one theorems*


### Log-Parametrization, Multistationarity, and Independent Decompositions

`PaperLib.Dynamics.ReactionNetwork.LogParam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ReactionNetwork/LogParam.lean) · 32 public theorems · 12 definitions · 877 lines

Reusable algebraic and log-parametrization theory for chemical reaction networks (`Dynamics.ReactionNetwork`):

1. **Multistationarity, co-conservativity, openness, and Euclidean orthogonal complements**: `ReactionNetwork.IsMultistationary`, `ReactionNetwork.IsMonostationary`, `ReactionNetwork.IsCoConservative`, `ReactionNetwork.IsOpenNetwork`, `Dynamics.speciesHyperplane`, `Dynamics.stdOrtho`, `Dynamics.piDualEquiv`, `Dynamics.finrank_add_finrank_stdOrtho`, and `Dynamics.stdOrtho_stdOrtho`.
2. **PLP/CLP log-parametrization and the Müller–Regensburger theorem**: `ReactionNetwork.IsPLP`, `ReactionNetwork.IsCLP`, `ReactionNetwork.IsAbsolutelyComplexBalanced`, `ReactionNetwork.hasACR_iff_stdOrtho_le_speciesHyperplane_of_isPLP`, `ReactionNetwork.numACRSpecies_le_finrank_of_isPLP`, `ReactionNetwork.isCLP_of_isWeaklyReversible_plRdk`, and `ReactionNetwork.isPLP_of_isWeaklyReversible_deficiencyZero_plRdk`.
3. **Independent reaction decompositions and subnetwork ACR**: `ReactionNetwork.ReactionDecomposition`, `ReactionDecomposition.IsIndependent`, `ReactionNetwork.posEquilibria_eq_iInter_of_isIndependent`, `ReactionNetwork.mem_activeSpeciesSet_of_hasACR_embeddedSubnetwork`, and `ReactionNetwork.hasACR_embeddedSubnetwork_iff_nonEmbedded`.

**Main declarations**

- `Dynamics.ReactionNetwork.IsMultistationary`, `Dynamics.ReactionNetwork.IsMonostationary`, `Dynamics.ReactionNetwork.IsCoConservative`, `Dynamics.ReactionNetwork.IsOpenNetwork`
- `Dynamics.speciesHyperplane`, `Dynamics.stdOrtho`, `Dynamics.piDualEquiv`, `Dynamics.finrank_add_finrank_stdOrtho`, `Dynamics.stdOrtho_stdOrtho`
- `Dynamics.ReactionNetwork.IsPLP`, `Dynamics.ReactionNetwork.IsCLP`, `Dynamics.ReactionNetwork.IsAbsolutelyComplexBalanced`, `Dynamics.ReactionNetwork.nonempty_of_isPLP`, `Dynamics.ReactionNetwork.nonempty_of_isCLP`, `Dynamics.ReactionNetwork.hasACR_iff_stdOrtho_le_speciesHyperplane_of_isPLP`, `Dynamics.ReactionNetwork.numACRSpecies_le_finrank_of_isPLP`
- `Dynamics.ReactionNetwork.isCLP_of_isWeaklyReversible_plRdk`, `Dynamics.ReactionNetwork.isPLP_of_isWeaklyReversible_deficiencyZero_plRdk`
- `Dynamics.ReactionNetwork.ReactionDecomposition`, `Dynamics.ReactionNetwork.ReactionDecomposition.IsIndependent`, `Dynamics.ReactionNetwork.posEquilibria_eq_iInter_of_isIndependent`, `Dynamics.ReactionNetwork.mem_activeSpeciesSet_of_hasACR_embeddedSubnetwork`, `Dynamics.ReactionNetwork.hasACR_embeddedSubnetwork_iff_nonEmbedded`

**Sources**: [Feinberg 2019](https://doi.org/10.1007/978-3-030-03858-8), *Foundations of Chemical Reaction Network Theory*; [Müller & Regensburger 2012](https://doi.org/10.1137/110847056), *Generalized Mass Action Systems: Complex Balancing Equilibria and Sign Vectors of the Stoichiometric and Kinetic-Order Subspaces*; [Feinberg 1987](https://doi.org/10.1016/0009-2509(87)80099-4), *Chemical reaction network structure and the stability of complex isothermal reactors—I. The deficiency zero and deficiency one theorems*; [Joshi & Shiu 2012](https://doi.org/10.1007/s10910-012-0072-0), *Atoms of multistationarity in chemical reaction networks*


### Separation Witnesses for the Meshkat–Shiu–Torres Hypotheses

`PaperLib.Dynamics.ReactionNetwork.MstWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ReactionNetwork/MstWitnesses.lean) · 6 public theorems · 4 definitions · 345 lines

Concrete rank-one chemical reaction networks witnessing positivity and hypothesis sharpness for the **Meshkat–Shiu–Torres theorem** (`Dynamics.ReactionNetwork.exists_hasStableACR_iff_of_rank_one`):

1. `Dynamics.mstExamplePositive` (`{B → A, 2A + B → A + 2B}`): rank `1`, projected arrow diagram `(→, ←)` in `A`, reactant complexes agreeing outside `A`, and stable ACR in `A` for every mass-action kinetics (`mstExamplePositive_hasStableACR`).
2. `Dynamics.mstExampleLengthOne` (`{A → 0, A → 2A}`): rank `1`, reactant agreement outside `A` vacuously satisfied, but length-one arrow diagram `(↔)` failing `2 ≤ p` and failing MST (`mstExampleLengthOne_not_mst`).
3. `Dynamics.mstExampleDisagreeOutside` (`{B → A, 2A + 2B → A + 3B}`): rank `1`, MST arrow diagram `(→, ←)` in `A`, yet failing reactant agreement outside `A` and failing MST (`mstExampleDisagreeOutside_not_mst`).

**Main declarations**

- `Dynamics.boolPair`
- `Dynamics.mstExamplePositive`, `Dynamics.mstExamplePositive_hasStableACR`
- `Dynamics.mstExampleLengthOne`, `Dynamics.mstExampleLengthOne_not_mst`
- `Dynamics.mstExampleDisagreeOutside`, `Dynamics.mstExampleDisagreeOutside_not_mst`

**Sources**: [Feinberg 2019](https://doi.org/10.1007/978-3-030-03858-8), *Foundations of Chemical Reaction Network Theory*; [Meshkat, Shiu & Torres 2021](https://doi.org/10.1007/s10013-021-00524-5), *Absolute Concentration Robustness in Networks with Low-Dimensional Stoichiometric Subspace*


### One-Species Reaction Networks, Arrow Diagrams, and MST Sufficiency

`PaperLib.Dynamics.ReactionNetwork.OneSpecies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ReactionNetwork/OneSpecies.lean) · 36 public theorems · 15 definitions · 1,078 lines

Reusable theory for one-species chemical reaction networks, embedded one-species projections, arrow diagrams, and the **Meshkat–Shiu–Torres theorem** characterizing rank-one mass-action networks with stable absolute concentration robustness (ACR):

1. **Arrow signs and MST patterns**: `Dynamics.ArrowSign`, `Dynamics.ArrowDiagram`, `Dynamics.oneSpeciesReactants`, `Dynamics.oneSpeciesOrderEmb`, `Dynamics.arrowSignAt`, `Dynamics.oneSpeciesArrowDiagram`, `Dynamics.ArrowDiagram.HasMstPattern`, and `Dynamics.ArrowDiagram.hasMstPattern_iff`.
2. **Projected one-species subnetworks**: `ReactionNetwork.projOneSpeciesReactions`, `ReactionNetwork.oneSpeciesSubnetwork`, `ReactionNetwork.arrowDiagramAt`, and `ReactionNetwork.ReactantsAgreeOutside`.
3. **Rank-one factorization and Meshkat–Shiu–Torres theorem**: `ReactionNetwork.oneSpeciesCoeff`, `ReactionNetwork.speciesRate_factor_of_rank_one`, `ReactionNetwork.hasStableACR_of_hasMstPattern`, `ReactionNetwork.exists_posEquilibria_of_hasMstPattern`, and `ReactionNetwork.exists_hasStableACR_iff_of_rank_one`.

**Main declarations**

- `Dynamics.ArrowSign`, `Dynamics.ArrowDiagram`, `Dynamics.ArrowDiagram.HasMstPattern`, `Dynamics.ArrowDiagram.hasMstPattern_iff`
- `Dynamics.oneSpeciesReactants`, `Dynamics.oneSpeciesOrderEmb`, `Dynamics.arrowSignAt`, `Dynamics.oneSpeciesArrowDiagram`
- `Dynamics.ReactionNetwork.projOneSpeciesReactions`, `Dynamics.ReactionNetwork.oneSpeciesSubnetwork`, `Dynamics.ReactionNetwork.arrowDiagramAt`, `Dynamics.ReactionNetwork.ReactantsAgreeOutside`
- `Dynamics.ReactionNetwork.oneSpeciesCoeff`, `Dynamics.ReactionNetwork.speciesRate_factor_of_rank_one`, `Dynamics.ReactionNetwork.hasStableACR_of_hasMstPattern`, `Dynamics.ReactionNetwork.exists_posEquilibria_of_hasMstPattern`, `Dynamics.ReactionNetwork.exists_hasStableACR_iff_of_rank_one`

**Sources**: [Feinberg 2019](https://doi.org/10.1007/978-3-030-03858-8), *Foundations of Chemical Reaction Network Theory*; [Meshkat, Shiu & Torres 2021](https://doi.org/10.1007/s10013-021-00524-5), *Absolute Concentration Robustness in Networks with Low-Dimensional Stoichiometric Subspace*; [Joshi & Shiu 2012](https://doi.org/10.1007/s10910-012-0072-0), *Atoms of multistationarity in chemical reaction networks*


### Meshkat–Shiu–Torres Necessity and Separation Witnesses for Rank-One MAK Systems

`PaperLib.Dynamics.ReactionNetwork.RankOneACR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ReactionNetwork/RankOneACR.lean) · 1 public theorems · 1 definitions · 1,315 lines

Full necessity proof and separation witnesses completing the **Meshkat–Shiu–Torres theorem** (`Dynamics.ReactionNetwork.exists_hasStableACR_iff_of_rank_one`) on top of `PaperLib.Dynamics.ReactionNetwork.OneSpecies`:

1. **Multivariable polynomial vanishing and local root continuation**: Perturbing rate constants `k` near `k₀` forces reactant agreement outside the ACR species `i*` (`ReactionNetwork.ReactantsAgreeOutside i*`).
2. **Arrow diagram monotonicity and non-degeneracy**: Violating the MST arrow pattern produces either no positive steady states or an unstable steady state (`0 ≤ μ`), establishing `ArrowDiagram.HasMstPattern (N.arrowDiagramAt i*)`.
3. **Meshkat–Shiu–Torres equivalence (`ReactionNetwork.exists_hasStableACR_iff_of_rank_one`)**.

**Main declarations**

- `Dynamics.ReactionNetwork.exists_hasStableACR_iff_of_rank_one`

**Sources**: [Feinberg 2019](https://doi.org/10.1007/978-3-030-03858-8), *Foundations of Chemical Reaction Network Theory*; [Meshkat, Shiu & Torres 2021](https://doi.org/10.1007/s10013-021-00524-5), *Absolute Concentration Robustness in Networks with Low-Dimensional Stoichiometric Subspace*


