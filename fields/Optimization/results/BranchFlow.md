# Branch Flow

Area `PaperLib.Optimization.BranchFlow` of DeepMind's PaperLib: 8 modules, 369 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 79 | Branch-Flow Power Network Equations and Second-Order Cone Relaxations |
| `ComplexEquivalence` | 13 | Coupled Complex BIM and BFM Relaxations and Exact Feasibility Equivalences |
| `ComplexRelaxation` | 54 | Complex BIM and BFM Relaxations, Linking Equalities, and Conic Slack Bounds |
| `EliminatedDistFlow` | 8 | Eliminated Nonlinear DistFlow System, Complex Phasor Realization, and Current Bounds |
| `PiSection` | 77 | Complex AC Pi-Section Branch Model, Ideal Transformers, and Lifted Conic Relations |
| `RadialTree` | 54 | Rooted-Tree Topologies, Incidence--Descendant Duality, and Sensitivity Matrices |
| `SingleBranch` | 52 | Single-Branch AC-Exact Conic Reduction and Minimum-Loss Dispatch |
| `TreeNetwork` | 32 | Radial Tree Distribution Networks and Path-Intersection Matrices |

### Branch-Flow Power Network Equations and Second-Order Cone Relaxations

`PaperLib.Optimization.BranchFlow.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BranchFlow/Basic.lean) · 79 public theorems · 13 definitions · 1,010 lines

Baran--Wu branch-flow (DistFlow) equations and Farivar--Low rotated second-order cone programming (SOCP) relaxations on directed electrical networks `(fromNode toNode : E → V)`: nodal conservation with Ohmic losses and incidence decomposition (§1), Ohm voltage drop, box voltage limits, thermal Lorentz cones, and rotated second-order cone branch relaxations (§2), coupled `IsSOCPDistFlowFeasible` and lossless `IsLinDistFlowFeasible` systems (§3), closed-form uniqueness and reverse-injection voltage monotonicity on radial feeders `Fin (n + 1)` (§4), and concrete two-bus/three-bus AC-exact, strict-interior SOCP, nonconvexity, and sharpness witnesses (§5).

**Main declarations**

- `Optimization.nodalNetBranchFlow`, `Optimization.nodalNetBranchFlowLinearMap`, `Optimization.nodalNetBranchFlow_zero_loss`, `Optimization.sum_nodalNetBranchFlow`, `Optimization.nodalNetBranchFlow_slack_eq_sum_nonSlack_sub_losses`.
- `Optimization.IsDistFlowOhm`, `Optimization.IsVoltageBounded`, `Optimization.IsBranchThermalBounded`, `Optimization.isBranchThermalBounded_iff_mem_secondOrderCone`, `Optimization.convex_isBranchThermalBounded`, `Optimization.IsBranchACExact`, `Optimization.IsBranchSOCPRelaxed`, `Optimization.IsBranchACExact.isBranchSOCPRelaxed`, `Optimization.isBranchSOCPRelaxed_iff_mem_rotatedSecondOrderCone`, `Optimization.convex_isBranchSOCPRelaxed`.
- `Optimization.IsSOCPDistFlowFeasible`, `Optimization.IsLinDistFlowFeasible`, `Optimization.isSOCPDistFlowFeasible_zero_iff`, `Optimization.isLinDistFlowFeasible_iff_isSOCPDistFlowFeasible_zero`, `Optimization.convex_isSOCPDistFlowFeasible`, `Optimization.convex_isLinDistFlowFeasible`.
- `Optimization.radialFrom`, `Optimization.radialTo`, `Optimization.radialBranchFlow`, `Optimization.radialVoltage`, `Optimization.isLinDistFlowFeasible_radial_iff`, `Optimization.radialVoltage_mono_pInj`, `Optimization.radialVoltage_lt_of_pInj_lt`.
- `Optimization.twoBus_acExact_socpFeasible_witness`, `Optimization.threeBus_acExact_socpFeasible_witness`, `Optimization.twoBus_strictInterior_socpFeasible_witness`, `Optimization.not_convex_isBranchACExact_twoBus`, `Optimization.not_isSOCPDistFlowFeasible_twoBus_voltageCap`, `Optimization.not_isSOCPDistFlowFeasible_twoBus_thermalCap`.

**Sources**: [Farivar & Low 2012](https://doi.org/10.1109/cdc.2012.6425870), *Branch flow model: Relaxations and convexification*; [Low 2014](https://doi.org/10.1109/tcns.2014.2309732), *Convex Relaxation of Optimal Power Flow - Part I: Formulations and Equivalence*; [Li, Chen & Low 2012](https://doi.org/10.1109/smartgridcomm.2012.6485951), *Exact convex relaxation of OPF for radial networks using branch flow model*; [Gan, Li, Topcu & Low 2015](https://doi.org/10.1109/tac.2014.2332712), *Exact Convex Relaxation of Optimal Power Flow in Radial Networks*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*


### Coupled Complex BIM and BFM Relaxations and Exact Feasibility Equivalences

`PaperLib.Optimization.BranchFlow.ComplexEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BranchFlow/ComplexEquivalence.lean) · 13 public theorems · 6 definitions · 670 lines

Full coupled network relaxation predicates, forward and backward BIM ↔ BFM feasibility maps, and the dispatch-preserving bijection on $\Pi$-section AC power networks:

1. **Coupled network relaxation predicates**: `Optimization.piNodalNetPower`, `Optimization.IsComplexBIMFeasible`, `Optimization.IsComplexBIMImprovedFeasible`, `Optimization.IsComplexBFMFeasible`, and `Optimization.IsComplexBFMImprovedFeasible`.
2. **BIM ↔ BFM feasibility maps and exact equivalence**: forward BIM-to-BFM maps (`Optimization.isComplexBFMFeasible_of_bim`, `Optimization.isComplexBFMImprovedFeasible_of_bimImproved`), backward BFM-to-BIM reconstruction on consistently oriented multigraphs (`Optimization.isComplexBIMImprovedFeasible_of_bfmImproved`), and dispatch-preserving bijection (`Optimization.complexBIMImprovedEquivBFMImproved`).

**Main declarations**

- `Optimization.piNodalNetPower`, `Optimization.IsComplexBIMFeasible`, `Optimization.IsComplexBIMImprovedFeasible`, `Optimization.IsComplexBFMFeasible`, `Optimization.IsComplexBFMImprovedFeasible`.
- `Optimization.isComplexBFMFeasible_of_bim`, `Optimization.isComplexBFMImprovedFeasible_of_bimImproved`, `Optimization.isComplexBIMImprovedFeasible_of_bfmImproved`, `Optimization.complexBIMImprovedEquivBFMImproved`.

**Sources**: [Low 2014](https://doi.org/10.1109/tcns.2014.2309732), *Convex Relaxation of Optimal Power Flow - Part I: Formulations and Equivalence*; [Low 2014](https://doi.org/10.1109/tcns.2014.2323634), *Convex Relaxation of Optimal Power Flow - Part II: Exactness*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Wolkowicz, Saigal & Vandenberghe 2000](https://doi.org/10.1007/978-1-4615-4381-7), *Handbook of Semidefinite Programming*


### Complex BIM and BFM Relaxations, Linking Equalities, and Conic Slack Bounds

`PaperLib.Optimization.BranchFlow.ComplexRelaxation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BranchFlow/ComplexRelaxation.lean) · 54 public theorems · 15 definitions · 1,015 lines

Lifted total-current linking expressions, conic and $2 \times 2$ Hermitian semidefinite characterizations, exact second-order cone slack conservation, and implied series-current bounds for complex bus-injection model (BIM) and branch-flow model (BFM) relaxations on $\Pi$-section AC power networks:

1. **Lifted total currents and BIM/BFM linking maps**: `Optimization.liftedTotalCurrentExprFrom`, `Optimization.liftedTotalCurrentExprTo`, `Optimization.bimSeriesPowerFrom`, `Optimization.bimSeriesPowerTo`, `Optimization.bimTotalPowerFrom`, `Optimization.bimTotalPowerTo`, `Optimization.bimToBfmSeriesCurrent`, `Optimization.bfmToBimCrossProduct`, and `Optimization.bfmToBimMatrix`, together with cleared-denominator and rank-one identities.
2. **Branch relaxation predicates, conic equivalences, and joint convexity**: `Optimization.IsPiBranchBIMRelaxed`, `Optimization.IsPiBranchBFMRelaxed`, `Optimization.IsPiBranchTotalCurrentBounded`, `Optimization.IsPiBranchAngleBounded`, `Optimization.IsPiParallelConsistent`, `Optimization.IsPiGraphSupported`, rotated second-order cone and $2 \times 2$ Hermitian PSD equivalences (`Optimization.isPiBranchBIMRelaxed_iff_rotatedSOCP`, `Optimization.isPiBranchBIMRelaxed_iff_posSemidef`, `Optimization.isPiBranchBFMRelaxed_iff_rotatedSOCP`), and joint convexity (`Optimization.convex_isPiBranchBIMRelaxed`, `Optimization.convex_isPiBranchBFMRelaxed`).
3. **Exact SOCP slack conservation and series-current bounds**: rotated-cone slack conservation (`Optimization.wDiag_mul_liftedTotalCurrentExprFrom_sub_normSq`, `Optimization.wDiag_mul_liftedTotalCurrentExprTo_sub_normSq`) and total-current dominance over implied series-current limits in both BFM and BIM (`Optimization.lSeries_le_piSeriesCurrentMax_sq_of_totalCurrentBounds`, `Optimization.bimToBfmSeriesCurrent_le_piSeriesCurrentMax_sq_of_totalCurrentBounds`).

**Main declarations**

- `Optimization.liftedTotalCurrentExprFrom`, `Optimization.normSq_tap_mul_liftedTotalCurrentExprFrom_eq`, `Optimization.liftedTotalCurrentExprTo`, `Optimization.bimSeriesPowerFrom`, `Optimization.bimSeriesPowerTo`, `Optimization.bimTotalPowerFrom`, `Optimization.bimTotalPowerTo`, `Optimization.bimToBfmSeriesCurrent`, `Optimization.bfmToBimCrossProduct`, `Optimization.bfmToBimMatrix`.
- `Optimization.IsPiBranchBIMRelaxed`, `Optimization.IsPiBranchBFMRelaxed`, `Optimization.IsPiBranchTotalCurrentBounded`, `Optimization.IsPiBranchAngleBounded`, `Optimization.IsPiParallelConsistent`, `Optimization.IsPiGraphSupported`, `Optimization.isPiBranchBIMRelaxed_iff_rotatedSOCP`, `Optimization.isPiBranchBIMRelaxed_iff_posSemidef`, `Optimization.isPiBranchBFMRelaxed_iff_rotatedSOCP`, `Optimization.convex_isPiBranchBIMRelaxed`, `Optimization.convex_isPiBranchBFMRelaxed`.
- `Optimization.wDiag_mul_liftedTotalCurrentExprFrom_sub_normSq`, `Optimization.wDiag_mul_liftedTotalCurrentExprTo_sub_normSq`, `Optimization.normSq_bfmToBimCrossProduct_slack`, `Optimization.lSeries_le_piSeriesCurrentMax_sq_of_totalCurrentBounds`, `Optimization.isPiBranchBFMRelaxed_of_bim_branch`, `Optimization.bimToBfmSeriesCurrent_le_piSeriesCurrentMax_sq_of_totalCurrentBounds`.

**Sources**: [Low 2014](https://doi.org/10.1109/tcns.2014.2309732), *Convex Relaxation of Optimal Power Flow - Part I: Formulations and Equivalence*; [Farivar & Low 2012](https://doi.org/10.1109/cdc.2012.6425870), *Branch flow model: Relaxations and convexification*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*


### Eliminated Nonlinear DistFlow System, Complex Phasor Realization, and Current Bounds

`PaperLib.Optimization.BranchFlow.EliminatedDistFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BranchFlow/EliminatedDistFlow.lean) · 8 public theorems · 3 definitions · 665 lines

Exact algebraic elimination and complex phasor realization theory for the nonlinear Baran--Wu branch-flow (DistFlow) equations on a rooted radial distribution tree `T : RadialTreeTopology N` with slack reference bus `0` and non-reference buses `Fin N`:

1. **Nonlinear radial DistFlow system (`Optimization.IsRadialDistFlow`)**: coupled active and reactive nodal balance, branch Ohm voltage-drop, and quadratic apparent-power current equations on `T`, nonnegativity of squared branch currents under positive bus voltages, and equivalence with the general network primitives `Optimization.nodalNetBranchFlow` and `Optimization.IsDistFlowOhm` from `PaperLib.Optimization.BranchFlow.Basic`.
2. **Eliminated `(v, l)` DistFlow equivalence (`Optimization.IsEliminatedDistFlow`, `Optimization.isRadialDistFlow_elim`, `Optimization.isRadialDistFlow_iff_isEliminatedDistFlow`)**: closed-form elimination `P = -D *ᵥ (p - r * l)` and `Q = -D *ᵥ (q - x * l)` of active and reactive branch power flows, yielding exact equivalence with the reduced system `v = v₀ 1 + 2 R p + 2 X q + M l` and `l n = (v n)⁻¹ * ‖(D (p + j q) - (D - I) diag(r + j x) l) n‖²` whenever squared bus voltages are nonzero.
3. **Complex phasor realization and Kirchhoff's Current Law (`Optimization.exists_complexPhasors_of_isRadialDistFlow`, `Optimization.isRadialDistFlow_sqrt_current_le_sum_descendants`)**: recursive construction of complex bus voltage phasors, branch current phasors, and net bus current injections realizing every positive-voltage radial DistFlow solution, together with the consequent subtree triangle-inequality upper bound on branch current magnitudes.

**Main declarations**

- `Optimization.IsRadialDistFlow`, `Optimization.IsRadialDistFlow.nonneg_current`, `Optimization.isRadialDistFlow_iff_nodalNetBranchFlow_and_isDistFlowOhm`.
- `Optimization.IsEliminatedDistFlow`, `Optimization.IsRadialDistFlow.P_eq`, `Optimization.IsRadialDistFlow.Q_eq`, `Optimization.isRadialDistFlow_elim`, `Optimization.isRadialDistFlow_iff_isEliminatedDistFlow`.
- `Optimization.exists_complexPhasors_of_isRadialDistFlow`, `Optimization.isRadialDistFlow_sqrt_current_le_sum_descendants`.

**Sources**: [Farivar & Low 2012](https://doi.org/10.1109/cdc.2012.6425870), *Branch flow model: Relaxations and convexification*; [Gan, Li, Topcu & Low 2015](https://doi.org/10.1109/tac.2014.2332712), *Exact Convex Relaxation of Optimal Power Flow in Radial Networks*; [Li, Chen & Low 2012](https://doi.org/10.1109/smartgridcomm.2012.6485951), *Exact convex relaxation of OPF for radial networks using branch flow model*; [Low 2014](https://doi.org/10.1109/tcns.2014.2323634), *Convex Relaxation of Optimal Power Flow - Part II: Exactness*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Complex AC Pi-Section Branch Model, Ideal Transformers, and Lifted Conic Relations

`PaperLib.Optimization.BranchFlow.PiSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BranchFlow/PiSection.lean) · 77 public theorems · 18 definitions · 1,311 lines

Domain-agnostic complex alternating-current (AC) $\Pi$-section branch model with a sending-end ideal phase-shifting tap transformer (`tap : E → ℂ`), series impedance/admittance (`z y : E → ℂ`), and sending/receiving shunt admittances (`yShFrom yShTo : E → ℂ`) over directed branches `fromNode toNode : E → V`:

1. **Complex $\Pi$-section currents, powers, and exact circuit identities**: shunt currents (`Optimization.piShuntCurrentFrom`, `Optimization.piShuntCurrentTo`), series currents (`Optimization.piSeriesCurrentFrom`, `Optimization.piSeriesCurrentTo`), total terminal currents (`Optimization.piTotalCurrentFrom`, `Optimization.piTotalCurrentTo`), series powers (`Optimization.piSeriesPowerFrom`, `Optimization.piSeriesPowerTo`), total terminal powers (`Optimization.piTotalPowerFrom`, `Optimization.piTotalPowerTo`), series current antisymmetry (`Optimization.piSeriesCurrentTo_eq_neg_piSeriesCurrentFrom`), complex Ohm voltage drop (`Optimization.piOhm_voltage_eq`), and shunt-plus-series power decompositions (`Optimization.piTotalPowerFrom_eq_shunt_add_series`, `Optimization.piTotalPowerTo_eq_shunt_add_series`).
2. **Lifted quadratic variables, BIM identities, and BFM equations**: lifted voltage magnitudes squared (`Optimization.liftedVoltageMagSq`), lifted voltage pairs (`Optimization.liftedVoltagePair`), lifted series current magnitudes squared (`Optimization.liftedCurrentMagSq`), bus-injection model (BIM) power identities (`Optimization.piSeriesPowerFrom_eq_bim`, `Optimization.piSeriesPowerTo_eq_bim`), branch-flow model (BFM) Ohm voltage-drop, loss, and hyperbolic identities (`Optimization.piBfmOhm_eq`, `Optimization.piSeriesPower_add_eq_loss`, `Optimization.piSeriesPowerFrom_normSq_eq`), and exact lifted total current formulas (`Optimization.piLiftedTotalCurrentFrom_eq`, `Optimization.piLiftedTotalCurrentTo_eq`).
3. **Current and lifted-current bounds**: sending/receiving and combined series current limits (`Optimization.piSeriesCurrentMaxFrom`, `Optimization.piSeriesCurrentMaxTo`, `Optimization.piSeriesCurrentMax`) together with total and series current norm and squared-norm bounds (`Optimization.piTotalCurrentFrom_norm_le`, `Optimization.piTotalCurrentTo_norm_le`, `Optimization.piLiftedTotalCurrentFrom_le`, `Optimization.piLiftedTotalCurrentTo_le`, `Optimization.piSeriesCurrent_norm_le`, `Optimization.piLiftedSeriesCurrent_le`).
4. **Hermitian PSD cone, complex rotated second-order cone, and 4D lifted nonlinear cuts**: $2 \times 2$ Hermitian matrix constructor (`Optimization.twoByTwoHermitian`), Sylvester/Fejér characterization (`Optimization.posSemidef_twoByTwoHermitian_iff`), complex rotated SOC equivalence (`Optimization.mem_rotatedSecondOrderCone_complex_iff`), voltage box and angle difference bounds (`Optimization.liftedVoltagePair_box_bounds`, `Optimization.liftedVoltagePair_angle_bounds`), and the 4D Lifted Nonlinear Cuts (`Optimization.IsLiftedNonlinearCut4D`, `Optimization.liftedVoltagePair_isLiftedNonlinearCut4D`).
5. **Bridges to real DistFlow and non-vacuity benchmarks**: exact reductions to `Optimization.IsDistFlowOhm` (`Optimization.isDistFlowOhm_of_piSection`), `Optimization.IsBranchACExact` (`Optimization.isBranchACExact_of_piSection`), `Optimization.IsBranchSOCPRelaxed`, and `Optimization.nodalNetBranchFlow` when `tap = 1` and `yShFrom = yShTo = 0`, alongside a concrete non-unit complex-tap $\Pi$-section benchmark (`Optimization.piSection_twoBus_transformer_witness`).

**Main declarations**

- `Optimization.piShuntCurrentFrom`, `Optimization.piShuntCurrentTo`, `Optimization.piSeriesCurrentFrom`, `Optimization.piSeriesCurrentTo`, `Optimization.piTotalCurrentFrom`, `Optimization.piTotalCurrentTo`, `Optimization.piSeriesPowerFrom`, `Optimization.piSeriesPowerTo`, `Optimization.piTotalPowerFrom`, `Optimization.piTotalPowerTo`.
- `Optimization.piSeriesCurrentTo_eq_neg_piSeriesCurrentFrom`, `Optimization.piOhm_voltage_eq`, `Optimization.piTotalPowerFrom_eq_shunt_add_series`, `Optimization.piTotalPowerTo_eq_shunt_add_series`.
- `Optimization.liftedVoltageMagSq`, `Optimization.liftedVoltagePair`, `Optimization.liftedCurrentMagSq`, `Optimization.piSeriesPowerFrom_eq_bim`, `Optimization.piSeriesPowerTo_eq_bim`, `Optimization.piBfmOhm_eq`, `Optimization.piSeriesPower_add_eq_loss`, `Optimization.piSeriesPowerFrom_normSq_eq`, `Optimization.piLiftedTotalCurrentFrom_eq`, `Optimization.piLiftedTotalCurrentTo_eq`.
- `Optimization.piSeriesCurrentMaxFrom`, `Optimization.piSeriesCurrentMaxTo`, `Optimization.piSeriesCurrentMax`, `Optimization.piTotalCurrentFrom_norm_le`, `Optimization.piTotalCurrentTo_norm_le`, `Optimization.piLiftedTotalCurrentFrom_le`, `Optimization.piLiftedTotalCurrentTo_le`, `Optimization.piSeriesCurrent_norm_le`, `Optimization.piLiftedSeriesCurrent_le`.
- `Optimization.twoByTwoHermitian`, `Optimization.posSemidef_twoByTwoHermitian_iff`, `Optimization.mem_rotatedSecondOrderCone_complex_iff`, `Optimization.IsLiftedNonlinearCut4D`, `Optimization.liftedVoltagePair_box_bounds`, `Optimization.liftedVoltagePair_angle_bounds`, `Optimization.liftedVoltagePair_isLiftedNonlinearCut4D`.
- `Optimization.isDistFlowOhm_of_piSection`, `Optimization.isBranchACExact_of_piSection`, `Optimization.piSection_twoBus_transformer_witness`.

**Sources**: [Low 2014](https://doi.org/10.1109/tcns.2014.2309732), *Convex Relaxation of Optimal Power Flow - Part I: Formulations and Equivalence*; [Farivar & Low 2012](https://doi.org/10.1109/cdc.2012.6425870), *Branch flow model: Relaxations and convexification*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Rooted-Tree Topologies, Incidence--Descendant Duality, and Sensitivity Matrices

`PaperLib.Optimization.BranchFlow.RadialTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BranchFlow/RadialTree.lean) · 54 public theorems · 13 definitions · 1,002 lines

Rooted-tree network algebra and graph-theoretic foundations for radial electrical distribution networks with slack reference bus `0 : Fin (N + 1)` and non-reference buses `Fin N` (embedded via `Fin.succ`):

1. **Rooted-tree topology and incidence--descendant duality (`Optimization.RadialTreeTopology`)**: topological parent map `parent : Fin N → Fin (N + 1)` satisfying `(parent n : ℕ) ≤ (n : ℕ)`, decidable ancestor order `IsAncestor`, subtree and direct-children sets `descendantSet` and `childrenSet`, recursive subtree sum decomposition, lower-triangular descendant matrix `D := descendantMatrix`, non-reference incidence submatrix `A := incidenceSubmatrix`, slack reference column `a₀ := referenceIncidenceCol`, full incidence matrix `fullIncidenceMatrix`, exact inverse identities `A * Dᵀ = -1`, `D * Aᵀ = -1`, `Dᵀ * A = -1`, `Aᵀ * D = -1`, and `A⁻¹ = -Dᵀ`, slack recovery `Dᵀ *ᵥ a₀ = 1`, and nodal voltage assembly `busVoltage`.
2. **Resistance, reactance, and quadratic loss voltage matrices (`resistanceMatrix`, `reactanceMatrix`, `lossVoltageMatrix`)**: exact definitions `R := Dᵀ * diag(r) * D`, `X := Dᵀ * diag(x) * D`, and `M := Dᵀ * diag(r) * (1 - 2 • D) * diag(r) + Dᵀ * diag(x) * (1 - 2 • D) * diag(x)`, symmetry of `R` and `X`, entrywise sign theorems `0 ≤ R i j`, `0 ≤ X i j`, `M i j ≤ 0`, and `0 ≤ ((D - 1) * diag(d)) i j`, and explicit matrix-vector product formulas.
3. **Graph-theoretic tree equivalence (`toSimpleGraph`, `isTree_toSimpleGraph`, `isAncestor_toSimpleGraph_iff`)**: canonical undirected graph structure on `Fin (N + 1)`, proof of `SimpleGraph.IsTree`, and exact equivalence between `RadialTreeTopology.IsAncestor` and `SimpleGraph.IsTree.IsAncestor 0`.

**Main declarations**

- `Optimization.RadialTreeTopology`, `Optimization.RadialTreeTopology.IsAncestor`, `Optimization.RadialTreeTopology.instDecidableRelIsAncestor`, `Optimization.RadialTreeTopology.descendantSet`, `Optimization.RadialTreeTopology.childrenSet`.
- `Optimization.RadialTreeTopology.sum_strictDescendants_eq_sum_children`, `Optimization.RadialTreeTopology.sum_descendantSet_eq_add_children`.
- `Optimization.RadialTreeTopology.descendantMatrix`, `Optimization.RadialTreeTopology.incidenceSubmatrix`, `Optimization.RadialTreeTopology.referenceIncidenceCol`, `Optimization.RadialTreeTopology.fullIncidenceMatrix`, `Optimization.RadialTreeTopology.busVoltage`.
- `Optimization.RadialTreeTopology.incidenceSubmatrix_mul_descendantMatrix_transpose`, `Optimization.RadialTreeTopology.descendantMatrix_mul_incidenceSubmatrix_transpose`, `Optimization.RadialTreeTopology.descendantMatrix_transpose_mul_incidenceSubmatrix`, `Optimization.RadialTreeTopology.incidenceSubmatrix_transpose_mul_descendantMatrix`, `Optimization.RadialTreeTopology.inv_incidenceSubmatrix_eq_neg_descendantMatrix_transpose`, `Optimization.RadialTreeTopology.incidenceSubmatrix_mulVec_one_add_reference`, `Optimization.RadialTreeTopology.descendantMatrix_transpose_mulVec_reference`, `Optimization.RadialTreeTopology.busVoltage_parent_eq`.
- `Optimization.RadialTreeTopology.resistanceMatrix`, `Optimization.RadialTreeTopology.reactanceMatrix`, `Optimization.RadialTreeTopology.lossVoltageMatrix`, `Optimization.RadialTreeTopology.resistanceMatrix_nonneg`, `Optimization.RadialTreeTopology.reactanceMatrix_nonneg`, `Optimization.RadialTreeTopology.lossVoltageMatrix_nonpos`, `Optimization.RadialTreeTopology.lossVoltageMatrix_mulVec_apply`, `Optimization.RadialTreeTopology.descendantMatrix_sub_one_mul_diagonal_nonneg`.
- `Optimization.RadialTreeTopology.toSimpleGraph`, `Optimization.RadialTreeTopology.isTree_toSimpleGraph`, `Optimization.RadialTreeTopology.isAncestor_toSimpleGraph_iff`.

**Sources**: [Farivar & Low 2012](https://doi.org/10.1109/cdc.2012.6425870), *Branch flow model: Relaxations and convexification*; [Gan, Li, Topcu & Low 2015](https://doi.org/10.1109/tac.2014.2332712), *Exact Convex Relaxation of Optimal Power Flow in Radial Networks*; [Yang, Guo, Deng et al. 2020](https://doi.org/10.1109/tsg.2020.3039984), *A Linear Branch Flow Model for Radial Distribution Networks and Its Application to Reactive Power Optimization and Network Reconfiguration*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2008](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Single-Branch AC-Exact Conic Reduction and Minimum-Loss Dispatch

`PaperLib.Optimization.BranchFlow.SingleBranch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BranchFlow/SingleBranch.lean) · 52 public theorems · 11 definitions · 889 lines

Single-branch receiving-end elimination, planar elliptic geometry, principal-axis diagonalization, closed-form minimum-current dispatch, lossless current residual bounds, and two-bus `BranchFlow` network bridges for AC-exact power flow under receiving-end reactive compensation:

- Receiving-end linear elimination (`Optimization.singleBranchSendingFlow`, `Optimization.singleBranchReceivingVoltage`, `Optimization.singleBranch_ohm_iff`), sum-of-squares voltage product identity `Optimization.mul_singleBranch_ohm_eq_sq_add_sq`, and automatic receiving-end voltage nonnegativity `Optimization.singleBranch_receivingVoltage_nonneg` (§1).
- Planar AC-exact conic polynomial and locus (`Optimization.singleBranchConicPoly`, `Optimization.singleBranchConicLocus`), quadratic coefficients and elliptic discriminant `Optimization.singleBranchConicDiscriminant`, center coordinates (`Optimization.singleBranchConicCenterL`, `Optimization.singleBranchConicCenterU`) with Cramer quotients, unique gradient stationarity, completing-the-square identity, and central symmetry, principal-axis rotation angle `Optimization.singleBranchConicAngle` with cross-term elimination, reactive-control derivative `Optimization.hasDerivAt_singleBranchConicPoly_u`, closedness, compactness, and sublevel convexity (§2).
- Closed-form minimum-current and minimum-loss reactive control (`Optimization.singleBranchMinCurrent`, `Optimization.singleBranchMinControl`) with attainment, global lower bound, uniqueness, loadability threshold `Optimization.nonempty_singleBranchConicLocus_iff`, and lossless current residual and forward-flow voltage overestimate bounds (`Optimization.singleBranchLosslessCurrent`, `Optimization.mul_sub_singleBranchLosslessCurrent`, `Optimization.singleBranchReceivingVoltage_le_approx_of_forward`) (§3).
- Exact two-bus `Fin 2` bridge to `Optimization.IsDistFlowOhm` and `Optimization.IsBranchACExact`, concrete strictly positive resistive-inductive minimum-loss witness, and loadability boundary sharpness witness (§4).

**Main declarations**

- `Optimization.singleBranchSendingFlow`, `Optimization.singleBranchReceivingVoltage`, `Optimization.singleBranch_ohm_iff`, `Optimization.mul_singleBranch_ohm_eq_sq_add_sq`, `Optimization.singleBranch_receivingVoltage_nonneg`.
- `Optimization.singleBranchConicPoly`, `Optimization.singleBranchConicLocus`, `Optimization.singleBranchConicPoly_eq_quad`, `Optimization.singleBranchConicDiscriminant`, `Optimization.singleBranchConicDiscriminant_neg`, `Optimization.singleBranchConicCenterL`, `Optimization.singleBranchConicCenterU`, `Optimization.singleBranchConicCenterU_eq`, `Optimization.singleBranchConicCenter_eq_conicQuotient`, `Optimization.singleBranchConicPoly_grad_eq_zero_iff`, `Optimization.singleBranchConicPoly_eq_centered`, `Optimization.singleBranchConicPoly_center_symm`, `Optimization.singleBranchConicAngle`, `Optimization.singleBranchConicAngle_radicand_pos`, `Optimization.singleBranchConicAngle_crossTerm_eq_zero`, `Optimization.singleBranchConicQuad_rotate_general`, `Optimization.singleBranchConicQuad_rotate_eq`, `Optimization.hasDerivAt_singleBranchConicPoly_u`, `Optimization.hasDerivAt_singleBranchConicPoly_snd`, `Optimization.isClosed_singleBranchConicLocus`, `Optimization.isCompact_singleBranchConicLocus`, `Optimization.convexOn_singleBranchConicPoly`, `Optimization.convex_singleBranchConicSublevel`, `Optimization.mem_rotatedSecondOrderCone_iff_singleBranchConicPoly_nonpos`.
- `Optimization.singleBranchMinCurrent`, `Optimization.singleBranchMinControl`, `Optimization.singleBranchMinCurrent_nonneg`, `Optimization.mem_singleBranchConicLocus_min`, `Optimization.nonempty_singleBranchConicLocus_iff`, `Optimization.singleBranchMinCurrent_le`, `Optimization.eq_min_iff_of_mem_singleBranchConicLocus`, `Optimization.singleBranchLosslessCurrent`, `Optimization.mul_sub_singleBranchLosslessCurrent`, `Optimization.singleBranchReceivingVoltage_le_approx_of_forward`.
- `Optimization.twoBus_ohm_acExact_iff_singleBranchConicLocus`, `Optimization.twoBus_nodalNetBranchFlow_iff_singleBranchSendingFlow`, `Optimization.singleBranch_positive_minLoss_witness`, `Optimization.singleBranchConicLocus_sharpness_empty`, `Optimization.not_twoBus_acExact_ohm_of_loadability_exceeded`.

**Sources**: [Farivar & Low 2012](https://doi.org/10.1109/cdc.2012.6425870), *Branch flow model: Relaxations and convexification*; [Low 2014](https://doi.org/10.1109/tcns.2014.2323634), *Convex Relaxation of Optimal Power Flow - Part II: Exactness*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Ben-Tal & Nemirovski 2001](https://doi.org/10.1137/1.9780898718829), *Lectures on Modern Convex Optimization*


### Radial Tree Distribution Networks and Path-Intersection Matrices

`PaperLib.Optimization.BranchFlow.TreeNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/BranchFlow/TreeNetwork.lean) · 32 public theorems · 6 definitions · 703 lines

Rooted radial distribution networks modeled on a finite non-slack bus type `B` with slack bus `none : Option B`, non-slack buses `some i : Option B`, parent map `parent : B → Option B`, and well-foundedness `∀ j : B, Acc (fun i k ↦ parent k = some i) j`:

- Ancestor and descendant `Finset` hierarchies (`Optimization.treeAncestors`, `Optimization.treeDescendants`), subtree partition into a node and its children's subtrees (`Optimization.treeDescendants_eq_insert_biUnion`), and partial-order properties (§1).
- Symmetric path-intersection and linearized branch-flow (`LinDistFlow`) resistance/reactance matrices (`Optimization.pathIntersectionMatrix`, `Optimization.linDistFlowMatrix`) and their ancestor-descendant matrix-vector product formula (`Optimization.linDistFlowMatrix_mulVec_apply`) (§2).
- Directed tree endpoints (`Optimization.treeFrom`, `Optimization.treeTo`), exact non-slack nodal flow conservation (`Optimization.tree_nonSlack_balance_iff`), lossless Ohm voltage telescoping (`Optimization.tree_ohm_zero_loss_iff`), and closed-form `LinDistFlow` characterization (`Optimization.isLinDistFlowFeasible_tree_iff`) (§3).
- Quadratic energy identity (`Optimization.dotProduct_linDistFlowMatrix_mulVec`), positive semidefiniteness under nonnegative branch weights (`Optimization.posSemidef_linDistFlowMatrix`), and positive definiteness under strictly positive branch weights (`Optimization.posDef_linDistFlowMatrix`) (§4).

**Main declarations**

- `Optimization.treeAncestors`, `Optimization.treeAncestors_def`, `Optimization.self_mem_treeAncestors`, `Optimization.treeAncestors_eq_of_parent_none`, `Optimization.treeAncestors_eq_of_parent_some`, `Optimization.parent_mem_treeAncestors`, `Optimization.treeAncestors_subset_iff_mem`, `Optimization.treeAncestors_trans`, `Optimization.treeAncestors_antisymm`, `Optimization.treeAncestors_ne_of_parent_some`.
- `Optimization.treeDescendants`, `Optimization.treeDescendants_def`, `Optimization.mem_treeDescendants_iff`, `Optimization.mem_treeDescendants_iff_subset`, `Optimization.self_mem_treeDescendants`, `Optimization.mem_treeDescendants_of_parent_some`, `Optimization.treeDescendants_eq_insert_biUnion`.
- `Optimization.pathIntersectionMatrix`, `Optimization.pathIntersectionMatrix_def`, `Optimization.pathIntersectionMatrix_apply`, `Optimization.isSymm_pathIntersectionMatrix`, `Optimization.linDistFlowMatrix`, `Optimization.linDistFlowMatrix_def`, `Optimization.linDistFlowMatrix_apply`, `Optimization.isSymm_linDistFlowMatrix`, `Optimization.linDistFlowMatrix_mulVec_apply`.
- `Optimization.treeFrom`, `Optimization.treeFrom_def`, `Optimization.treeFrom_apply`, `Optimization.treeTo`, `Optimization.treeTo_def`, `Optimization.treeTo_apply`, `Optimization.tree_nonSlack_balance_iff`, `Optimization.tree_ohm_zero_loss_iff`, `Optimization.isLinDistFlowFeasible_tree_iff`.
- `Optimization.dotProduct_linDistFlowMatrix_mulVec`, `Optimization.posSemidef_linDistFlowMatrix`, `Optimization.posDef_linDistFlowMatrix`.

**Sources**: [Yang, Guo, Deng et al. 2020](https://doi.org/10.1109/tsg.2020.3039984), *A Linear Branch Flow Model for Radial Distribution Networks and Its Application to Reactive Power Optimization and Network Reconfiguration*; [Gan, Li, Topcu & Low 2015](https://doi.org/10.1109/tac.2014.2332712), *Exact Convex Relaxation of Optimal Power Flow in Radial Networks*; [Farivar & Low 2012](https://doi.org/10.1109/cdc.2012.6425870), *Branch flow model: Relaxations and convexification*; [Bondy & Murty 2008](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


