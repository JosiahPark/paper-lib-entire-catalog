# Electrical Network

Area `PaperLib.Combinatorics.ElectricalNetwork` of DeepMind's PaperLib: 28 modules, 1,260 public theorems, 224 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdmittanceMatrix` | 33 | Generalized Incidence and Complex Nodal Admittance Matrices |
| `Basic` | 94 | Finite Resistor Networks, Thomson's Principle, and Foster's Theorem |
| `BlockResistance` | 62 | Block-Diagonal Decompositions, Induced Subnetworks, and Componentwise Resistance |
| `ConductanceBridge` | 12 | Interoperability Bridge to Random-Walk Conductance Networks |
| `CycleKVL` | 87 | Cycle Incidence Matrices, Circulation Subspaces, and Kirchhoff's Voltage Law |
| `DegreeKirchhoff` | 29 | Multiplicative Degree-Kirchhoff Index and Normalized-Laplacian Spanning-Tree Formulas |
| `ImpedanceComposition` | 34 | Series, Parallel, and Edge-Substitution Composition of Impedance Networks |
| `ImpedanceNetwork` | 44 | Directed Electrical Impedance Networks, Flow States, and Basic Operations |
| `IncidencePseudoInverse` | 27 | Moore--Penrose Pseudoinverse of Directed Incidence Matrices and Directed Walk Resistance |
| `IncidenceRank` | 33 | Directed Incidence Rank, Slack-Reduced Nonsingularity, and Spanning-Tree Subgraphs |
| `Kemeny` | 38 | Kemeny's Constant, Vertex Moments, Normalized-Laplacian Trace, and Graph Families |
| `KemenyPerturbation` | 39 | Spectral Formula, Directional Edge Derivative, and Extremal Conjectures for Kemeny's Constant |
| `KirchhoffIndex` | 20 | Kirchhoff Index, Laplacian Pseudoinverse Trace Identity, and Canonical Graph Families |
| `LCRCircuit` | 37 | Inductive LCR Circuits, Series-Parallel Duality, and Realization Theorems |
| `LCRNetwork` | 46 | Concrete LCR Elements and Two-Terminal LCR Impedance Networks |
| `MatrixResistance` | 98 | Matrix Laplacian, Shifted Laplacian, Moore–Penrose Resistance, and Trace-Form Foster's Theorem |
| `OneSum` | 98 | Graph 1-Sums, Cut-Vertex Resistance Additivity, Tree Distance, and Mesh–Star Transform |
| `Platonic` | 20 | Platonic Solid Graphs and Exact Adjacent-Edge Effective Resistances |
| `PowerFlow` | 24 | Bus-Injection AC Power Flow, Quadratic Admittance Factorization, and Gauge Invariance |
| `ResponseMatrix` | 85 | Dirichlet-to-Neumann Response Matrix and Kron Reduction of Resistor Networks |
| `SpanningTreeAssociation` | 46 | Uniform Spanning Tree Measures, Simple-Graph Bridge, and Feder--Mihail Negative Association |
| `SpanningTrees` | 44 | Kirchhoff's Matrix--Tree Theorem and Spanning-Tree Negative Correlation |
| `SusceptancePTDF` | 69 | Directed Incidence Matrices, Susceptance Laplacians, and PTDFs |
| `Symanzik` | 42 | Kirchhoff--Symanzik Polynomials and Mass--Momentum Spanning Subgraphs |
| `SymanzikPolytope` | 23 | Newton Polytopes of Kirchhoff--Symanzik Polynomials as Generalized Permutahedra |
| `TransferCurrent` | 39 | The Transfer-Current Theorem and Determinantal Negative Dependence for WUSTs |
| `VoltageBounds` | 22 | Discrete Maximum Principle, Voltage Oscillation Bounds, Resistance Metric, and Eigenbases |
| `WheatstoneBridge` | 15 | Five-Edge Wheatstone Bridge Impedance and Subnetwork Substitution |

### Generalized Incidence and Complex Nodal Admittance Matrices

`PaperLib.Combinatorics.ElectricalNetwork.AdmittanceMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/AdmittanceMatrix.lean) · 33 public theorems · 10 definitions · 584 lines

Flags: 1 formalization caveat

Generalized complex branch--bus incidence matrices with arbitrary sending- and receiving-end tap weights, nodal shunt augmentation, complete-graph branch indexing, Hermitian-congruence nodal admittance matrices $Y = A^{\mathrm{H}} \mathrm{diag}(w) A$, and complete-graph entrywise admittance formulas under standard Lean axioms.

**Main declarations**

- `ElectricalNetwork.generalizedIncidenceMatrix`, `ElectricalNetwork.generalizedIncidenceMatrix_ones_eq_directedIncidenceMatrix`, `ElectricalNetwork.augmentedIncidenceMatrix`: generalized complex branch--bus incidence matrix with arbitrary branch tap weights, bridge to `ElectricalNetwork.directedIncidenceMatrix`, and nodal shunt augmentation.
- `ElectricalNetwork.OrderedPair`, `ElectricalNetwork.orderedPairEquivFin`, `ElectricalNetwork.card_orderedPair`, `ElectricalNetwork.card_orderedPair_add_fin`, `ElectricalNetwork.orderedPairAddFinEquivFin`, `ElectricalNetwork.completeGraphIncidence`, `ElectricalNetwork.completeAugmentedIncidence`: ordered branch index set and incidence matrices for the complete graph $K_n$.
- `ElectricalNetwork.admittanceMatrix`, `ElectricalNetwork.admittanceMatrix_eq_transpose_of_real`, `ElectricalNetwork.symBranchWeight`, `ElectricalNetwork.admittanceMatrix_complete_apply_ne`, `ElectricalNetwork.admittanceMatrix_complete_apply_self`, `ElectricalNetwork.admittanceMatrix_complete_apply_ne_of_symm`, `ElectricalNetwork.admittanceMatrix_complete_apply_self_of_symm`: nodal admittance matrix and complete-graph diagonal and off-diagonal entry formulas.
- `ElectricalNetwork.twoBus_completeAdmittance_entries`, `ElectricalNetwork.singleBranch_tap_admittance_entries`: concrete two-bus complete and complex-tap admittance witnesses.

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Taylor 2015](https://doi.org/10.1017/cbo9781139924672), *Convex Optimization of Power Systems*; [Ronellenfitsch, Timme & Witthaut 2016](https://doi.org/10.1109/tpwrs.2016.2589464), *A Dual Method for Computing Power Transfer Distribution Factors*; [Dörfler & Bullo 2013](https://doi.org/10.1109/tcsi.2012.2215780), *Kron Reduction of Graphs With Applications to Electrical Networks*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*


### Finite Resistor Networks, Thomson's Principle, and Foster's Theorem

`PaperLib.Combinatorics.ElectricalNetwork.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/Basic.lean) · 94 public theorems · 23 definitions · 1,181 lines

Flags: 5 formalization caveats

Finite undirected resistor networks, Kirchhoff's laws, discrete harmonic potentials, Dirichlet and flow energies, Thomson's energy minimization principle, effective resistance and conductance, Rayleigh monotonicity, isomorphism invariance, Foster's first theorem, and simple-graph edge-transitive effective resistance formulas.

**Main declarations**

- `ElectricalNetwork.unitDemand`, `ElectricalNetwork.flowDivergence`, `ElectricalNetwork.sum_mul_potential_diff_eq_sum_mul_flowDivergence`, `ElectricalNetwork.sum_flowDivergence_eq_zero`: unit demands, flow divergence, and discrete Tellegen identities.
- `ElectricalNetwork.ResistorNetwork`, `ResistorNetwork.resistance`, `ResistorNetwork.supportGraph`, `ResistorNetwork.Connected`, `ResistorNetwork.scale`, `ResistorNetwork.map`, `ResistorNetwork.ohmCurrent`, `ResistorNetwork.IsFlow`, `ResistorNetwork.netCurrent`, `ResistorNetwork.laplacianLin`, `ResistorNetwork.IsHarmonicOn`, `ResistorNetwork.IsUnitPotential`, `ResistorNetwork.IsUnitFlow`, `ResistorNetwork.dirichletForm`, `ResistorNetwork.dirichletEnergy`, `ResistorNetwork.flowEnergy`: finite resistor networks, Ohm's law, flows, Laplacians, and energies.
- `ElectricalNetwork.ResistorNetwork.dirichletForm_eq_sum_mul_netCurrent`, `ElectricalNetwork.ResistorNetwork.sum_netCurrent_eq_zero`, `ElectricalNetwork.ResistorNetwork.dirichletEnergy_eq_zero_iff_forall_adj`, `ElectricalNetwork.ResistorNetwork.netCurrent_eq_zero_iff_forall_adj`, `ElectricalNetwork.ResistorNetwork.netCurrent_eq_zero_iff_const_of_connected`, `ElectricalNetwork.ResistorNetwork.exists_netCurrent_eq_iff`, `ElectricalNetwork.ResistorNetwork.existsUnique_isUnitPotential_grounded`, `ElectricalNetwork.ResistorNetwork.flowEnergy_ohmCurrent_le`, `ElectricalNetwork.ResistorNetwork.dirichletEnergy_le_flowEnergy`, `ElectricalNetwork.ResistorNetwork.flowEnergy_eq_ohmCurrent_iff`: Green's identity, Laplacian kernel characterizations, Fredholm solvability, existence/uniqueness, and Thomson's principle.
- `ElectricalNetwork.ResistorNetwork.effectiveResistance`, `ResistorNetwork.effectiveConductance`, `ResistorNetwork.effectiveResistance_mul_effectiveConductance`, `ResistorNetwork.effectiveResistance_anti_of_le`, `ResistorNetwork.effectiveResistance_map`, `ResistorNetwork.foster_first_theorem`: effective resistance, Dirichlet duality, Rayleigh monotonicity, and Foster's first theorem.
- `SimpleGraph.resistorNetwork`, `SimpleGraph.effectiveResistance`, `SimpleGraph.effectiveResistance_map_iso`, `SimpleGraph.IsEdgeTransitive`, `SimpleGraph.IsEdgeTransitive.effectiveResistance_eq_of_isRegularOfDegree`: simple-graph resistor networks and edge-transitive Foster corollaries.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Tetali 1991](https://doi.org/10.1007/bf01046996), *Random walks and the effective resistance of networks*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Tetali 1994](https://doi.org/10.1017/s0963548300001309), *An Extension of Foster's Network Theorem*; [Chandra, Raghavan, Ruzzo et al. 1996](https://doi.org/10.1007/bf01270385), *The electrical resistance of a graph captures its commute and cover times*


### Block-Diagonal Decompositions, Induced Subnetworks, and Componentwise Resistance

`PaperLib.Combinatorics.ElectricalNetwork.BlockResistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/BlockResistance.lean) · 62 public theorems · 4 definitions · 851 lines

Block-diagonal matrix decomposition for `Matrix.hermitianPseudoInverse`, `Matrix.hermitianRangeProj`, and `CFC.sqrt`, induced resistor subnetworks on isolated vertex subsets, partition gluing, and exact connected-component decompositions of Dirichlet energy, Laplacian rank, and Moore–Penrose effective resistance.

**Main declarations**

- `ElectricalNetwork.blockDiagTwo`: assembly of a `V × V` real matrix from blocks on `S` and `Sᶜ`, with multiplication, conjugate-transpose, Hermitian, and positive-semidefiniteness laws.
- `ElectricalNetwork.hermitianPseudoInverse_blockDiagTwo`, `ElectricalNetwork.hermitianRangeProj_blockDiagTwo`, `ElectricalNetwork.cfc_sqrt_blockDiagTwo`, `ElectricalNetwork.hermitianPseudoInverse_apply_of_block`, `ElectricalNetwork.hermitianPseudoInverse_eq_zero_of_block`, `ElectricalNetwork.hermitianRangeProj_apply_of_block`, `ElectricalNetwork.cfc_sqrt_apply_of_block`: block-diagonal invariance of the Moore–Penrose pseudoinverse, orthogonal range projector, and matrix square root.
- `ElectricalNetwork.ResistorNetwork.induce`, `ResistorNetwork.IsIsolated`, `ResistorNetwork.induce_supportGraph`, `ResistorNetwork.isIsolated_reachableSet`, `ResistorNetwork.induce_connected_of_reachableSet`, `ResistorNetwork.isIsolated_connectedComponent`, `ResistorNetwork.induce_connected_of_connectedComponent`: induced subnetworks and isolated (component-closed) vertex subsets.
- `ResistorNetwork.laplacianMatrix_induce_apply`, `ResistorNetwork.laplacianMatrix_induce_eq_submatrix`, `ResistorNetwork.hermitianPseudoInverse_induce_apply`, `ResistorNetwork.hermitianPseudoInverse_eq_zero_of_isIsolated`, `ResistorNetwork.mpEffectiveResistance_induce`, `ResistorNetwork.mpEffectiveResistance_eq_diag_add_of_isIsolated`, `ResistorNetwork.effectiveResistance_induce`: restriction invariance of Laplacians, pseudoinverses, and effective resistances on isolated subsets.
- `ResistorNetwork.glue`, `ResistorNetwork.isIsolated_glue_fiber`, `ResistorNetwork.induce_glue_fiber`, `ResistorNetwork.mpEffectiveResistance_glue`, `ResistorNetwork.glue_induce_eq_self`: gluing disjoint-fiber resistor networks along a partition.
- `ResistorNetwork.dirichletEnergy_eq_sum_fibers`, `ResistorNetwork.foster_sum_eq_sum_fibers`, `ResistorNetwork.rank_laplacianMatrix_eq_sum_fibers`, `ResistorNetwork.dirichletEnergy_eq_sum_components`, `ResistorNetwork.foster_eq_card_sub_card_components`, `ResistorNetwork.rank_laplacianMatrix_eq_card_sub_card_components`: additive decomposition over partitions and canonical connected components (`rank(L_N) = |V| - c(G_N)` and Foster's theorem for arbitrary disconnected networks).
- `ElectricalNetwork.exists_two_component_four_vertex_witness`: concrete `Fin 4` witness with two nontrivial components plus non-isolated subset counterexample `{0}`.

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Ghosh, Boyd & Saberi 2008](https://doi.org/10.1137/050645452), *Minimizing Effective Resistance of a Graph*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*


### Interoperability Bridge to Random-Walk Conductance Networks

`PaperLib.Combinatorics.ElectricalNetwork.ConductanceBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/ConductanceBridge.lean) · 12 public theorems · 1 definitions · 147 lines

Connects the combinatorial resistor-network API (`ElectricalNetwork.ResistorNetwork` and `SimpleGraph.resistorNetwork`) to the probabilistic random-walk electrical-network API (`PaperLib.Probability.RandomWalk.ElectricalNetwork`), showing that every finite resistor network `N : ResistorNetwork V` induces a symmetric nonnegative conductance kernel `N.toConductance : V → V → ℝ≥0` whose bilinear Dirichlet form, Dirichlet energy, variational effective conductance, and effective resistance agree identically with those of `ProbabilityTheory`.

**Main declarations**

- `ElectricalNetwork.ResistorNetwork.toConductance`, `toConductance_def`, `coe_toConductance`, `toConductance_symm`, `toConductance_self`: canonical `ℝ≥0` conductance kernel of a resistor network.
- `ElectricalNetwork.ResistorNetwork.isConductanceNetwork_toConductance`, `networkDirichlet_toConductance`, `networkEnergy_toConductance`, `effectiveConductance_toConductance`, `effectiveResistance_toConductance`: exact agreement of symmetry, Dirichlet form, Dirichlet energy, effective conductance, and effective resistance.
- `SimpleGraph.toConductance_resistorNetwork_one`, `SimpleGraph.effectiveResistance_unitConductance`, `SimpleGraph.effectiveResistance_eq_mul_unitConductance`: identification of `(G.resistorNetwork 1).toConductance` with `SimpleGraph.unitConductance` and exact agreement of simple-graph effective resistances.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Tetali 1991](https://doi.org/10.1007/bf01046996), *Random walks and the effective resistance of networks*; [Chandra, Raghavan, Ruzzo et al. 1996](https://doi.org/10.1007/bf01270385), *The electrical resistance of a graph captures its commute and cover times*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*


### Cycle Incidence Matrices, Circulation Subspaces, and Kirchhoff's Voltage Law

`PaperLib.Combinatorics.ElectricalNetwork.CycleKVL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/CycleKVL.lean) · 87 public theorems · 12 definitions · 988 lines

Algebraic graph-theoretic and linear-algebraic duality between nodal phase-angle (`B`–`θ`) DC equations and cycle-based Kirchhoff's voltage law (KVL) on directed networks `(V, E, u, v)` with finite edge set `E` and vertex–edge incidence matrix `ElectricalNetwork.directedIncidenceMatrix`: circulations and cycle-basis matrices, orthogonal complementarity of coboundary and circulation subspaces, exact equivalence between cycle-basis KVL and nodal phase-angle DC equations with flow uniqueness and angle-bound transfer, and canonical acyclic feeder and three-bus triangle witnesses.

**Main declarations**

- `ElectricalNetwork.IsCirculation`, `ElectricalNetwork.circulationSubmodule`, `ElectricalNetwork.isCirculation_iff_forall`, `ElectricalNetwork.isCirculation_iff_sum_toNode_eq_sum_fromNode`, `ElectricalNetwork.IsCycleMatrix`, `ElectricalNetwork.isCycleMatrix_iff_forall_col_isCirculation`, `ElectricalNetwork.IsCycleBasisMatrix`, `ElectricalNetwork.IsIndepCycleBasisMatrix`, `ElectricalNetwork.IsIndepCycleBasisMatrix.existsUnique_mulVec_of_isCirculation`, `ElectricalNetwork.IsIndepCycleBasisMatrix.finrank_circulationSubmodule_eq_card`.
- `ElectricalNetwork.potentialDiffLin`, `ElectricalNetwork.coboundarySubmodule`, `ElectricalNetwork.dotProduct_potentialDiffLin`, `ElectricalNetwork.dotProduct_potentialDiffLin_of_isCirculation`, `ElectricalNetwork.mulVec_transpose_potentialDiffLin_eq_zero`, `ElectricalNetwork.finrank_coboundarySubmodule_add_finrank_circulationSubmodule`, `ElectricalNetwork.mem_coboundarySubmodule_iff_forall_isCirculation`, `ElectricalNetwork.exists_potential_iff_forall_isCirculation`, `ElectricalNetwork.isCirculation_iff_forall_potentialDiffLin`, `ElectricalNetwork.isCompl_coboundarySubmodule_circulationSubmodule`, `ElectricalNetwork.exists_potential_of_cycleBasis_orthog`, `ElectricalNetwork.exists_potential_iff_sum_cycleMat_mul_eq_zero`.
- `ElectricalNetwork.IsCycleKVL`, `ElectricalNetwork.isCycleKVL_iff_mulVec_eq_zero`, `ElectricalNetwork.isCycleKVL_of_potential`, `ElectricalNetwork.isCycleKVL_of_potential_div`, `ElectricalNetwork.isCycleKVL_iff_exists_potential_mul`, `ElectricalNetwork.isCycleKVL_iff_exists_potential`, `ElectricalNetwork.isCycleKVL_iff_exists_lineSusceptanceMatrix_mulVec`, `ElectricalNetwork.exists_potential_dc_balance_iff_cycleKVL`, `ElectricalNetwork.eq_of_dc_balance_and_cycleKVL`, `ElectricalNetwork.abs_flow_le_iff_abs_potential_diff_le`, `ElectricalNetwork.exists_potential_with_angle_bounds_iff_cycleKVL`.
- `ElectricalNetwork.isIndepCycleBasisMatrix_of_circulationSubmodule_eq_bot`, `ElectricalNetwork.circulationSubmodule_radial_eq_bot`, `ElectricalNetwork.radial_acyclic_cycleKVL_witness`, `ElectricalNetwork.triangle_isCirculation_iff`, `ElectricalNetwork.triangle_isIndepCycleBasisMatrix`, `ElectricalNetwork.triangle_feasible_flow_witness`, `ElectricalNetwork.triangle_circulation_sharpness_witness`.

**Sources**: [Biggs 1974](https://doi.org/10.1017/cbo9780511608704), *Algebraic Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*; [Ronellenfitsch, Timme & Witthaut 2016](https://doi.org/10.1109/tpwrs.2016.2589464), *A Dual Method for Computing Power Transfer Distribution Factors*; [Dörfler & Bullo 2013](https://doi.org/10.1109/tcsi.2012.2215780), *Kron Reduction of Graphs With Applications to Electrical Networks*


### Multiplicative Degree-Kirchhoff Index and Normalized-Laplacian Spanning-Tree Formulas

`PaperLib.Combinatorics.ElectricalNetwork.DegreeKirchhoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/DegreeKirchhoff.lean) · 29 public theorems · 2 definitions · 911 lines

Theory (under standard Lean axioms) of the connected normalized-Laplacian spectrum, the multiplicative degree-Kirchhoff index `SimpleGraph.multiplicativeDegreeKirchhoff` ($R^*(G)$), its spectral trace formula of Chen and Zhang (2007), the normalized-Laplacian spanning-tree product formula, and concrete witnesses on $K_2$, $K_3$, $C_4$, and $2K_1$:

1. **Connected normalized-Laplacian rank and spectrum**:
- `SimpleGraph.rank_normLapMatrix_of_connected`: $\mathrm{rank}(\mathcal{L}(G)) = |V| - 1$.
- `SimpleGraph.eigenvalues₀_normLapMatrix_last_eq_zero_of_connected`: $\lambda_{|V|-1}(\mathcal{L}(G)) = 0$.
- `SimpleGraph.eigenvalues₀_normLapMatrix_pos_of_connected`, `SimpleGraph.prod_eigenvalues₀_normLapMatrix_pos_of_connected`: strict positivity of the first $|V| - 1$ sorted eigenvalues and their product.
- `SimpleGraph.kemenyConstant_eq_sum_inv_eigenvalues₀_normLapMatrix`: $\mathcal{K}(G) = \sum_{i < |V|-1} \lambda_i(\mathcal{L}(G))^{-1}$.
2. **Multiplicative degree-Kirchhoff index (`SimpleGraph.multiplicativeDegreeKirchhoff`)**:
- Definition `R^*(G) = 2⁻¹ ∑ u, ∑ v, d_u d_v R_{\mathrm{eff}}(G, 1; u, v)` and `_def`/`_eq_sum_ncard` lemmas, nonnegativity, subsingleton and edgeless vanishing, isomorphism invariance `Iso.multiplicativeDegreeKirchhoff_eq`, moment expansion `multiplicativeDegreeKirchhoff_eq_sum_degree_mul_moment`, and ordered-pair equivalence `multiplicativeDegreeKirchhoff_eq_sum_lt`.
- Chen–Zhang bridges `multiplicativeDegreeKirchhoff_eq_two_mul_card_edges_mul_kemenyConstant` ($R^*(G) = 2m\,\mathcal{K}(G)$) and `multiplicativeDegreeKirchhoff_eq_two_mul_card_edges_mul_sum_inv` ($R^*(G) = 2m \sum_{i < |V|-1} \lambda_i(\mathcal{L}(G))^{-1}$), Palacios–Renom lower bound `two_mul_card_edges_mul_card_sub_one_sq_div_card_le_multiplicativeDegreeKirchhoff`, and exact evaluations on $K_n$, $P_n$, and $S(c)$.
3. **Chen–Zhang normalized-Laplacian spanning-tree formula**:
- Polynomial determinant identity `det_normLapMatrix_add_X_smul_one` and `two_mul_card_edges_mul_card_spanningTree_eq_prod_degree_mul_prod_eigenvalues₀`: `2 m τ(G) = (∏ v, d_v) ∏_{i < |V|-1} λ_i(ℒ(G))`.
4. **Concrete `[Nontrivial]` witnesses**: exact normalized-Laplacian spectra, Kemeny constants, multiplicative degree-Kirchhoff indices, and spanning-tree counts on $K_2$, $K_3$, and $C_4$, plus a disconnected rank-drop witness on $2K_1$.

**Main declarations**

- `SimpleGraph.rank_normLapMatrix_of_connected`, `SimpleGraph.eigenvalues₀_normLapMatrix_last_eq_zero_of_connected`, `SimpleGraph.eigenvalues₀_normLapMatrix_pos_of_connected`, `SimpleGraph.prod_eigenvalues₀_normLapMatrix_pos_of_connected`, `SimpleGraph.kemenyConstant_eq_sum_inv_eigenvalues₀_normLapMatrix`.
- `SimpleGraph.multiplicativeDegreeKirchhoff`, `SimpleGraph.multiplicativeDegreeKirchhoff_def`, `SimpleGraph.multiplicativeDegreeKirchhoff_eq_sum_ncard`, `SimpleGraph.multiplicativeDegreeKirchhoff_nonneg`, `SimpleGraph.multiplicativeDegreeKirchhoff_of_subsingleton`, `SimpleGraph.multiplicativeDegreeKirchhoff_bot`, `SimpleGraph.Iso.multiplicativeDegreeKirchhoff_eq`, `SimpleGraph.multiplicativeDegreeKirchhoff_eq_sum_degree_mul_moment`, `SimpleGraph.multiplicativeDegreeKirchhoff_eq_sum_lt`, `SimpleGraph.multiplicativeDegreeKirchhoff_eq_two_mul_card_edges_mul_kemenyConstant`, `SimpleGraph.multiplicativeDegreeKirchhoff_eq_two_mul_card_edges_mul_sum_inv`, `SimpleGraph.two_mul_card_edges_mul_card_sub_one_sq_div_card_le_multiplicativeDegreeKirchhoff`, `SimpleGraph.multiplicativeDegreeKirchhoff_top`, `SimpleGraph.multiplicativeDegreeKirchhoff_pathGraph`, `SimpleGraph.multiplicativeDegreeKirchhoff_starGraph`.
- `SimpleGraph.det_normLapMatrix_add_X_smul_one`, `SimpleGraph.two_mul_card_edges_mul_card_spanningTree_eq_prod_degree_mul_prod_eigenvalues₀`, `SimpleGraph.card_spanningTree_eq_prod_degree_mul_prod_eigenvalues₀_div`.
- `SimpleGraph.eigenvalues₀_normLapMatrix_top_fin_two`, `SimpleGraph.eigenvalues₀_normLapMatrix_top_fin_three`, `SimpleGraph.eigenvalues₀_normLapMatrix_cycleGraph_four`, `SimpleGraph.degreeKirchhoff_top_fin_two_witness`, `SimpleGraph.degreeKirchhoff_top_fin_three_witness`, `SimpleGraph.degreeKirchhoff_cycleGraph_four_witness`, `SimpleGraph.rank_normLapMatrix_bot_fin_two_witness`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Chen & Zhang 2006](https://doi.org/10.1016/j.dam.2006.09.008), *Resistance distance and the normalized Laplacian spectrum*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Levene & Loizou 2002](https://doi.org/10.1080/00029890.2002.11919905), *Kemeny's Constant and the Random Surfer*


### Series, Parallel, and Edge-Substitution Composition of Impedance Networks

`PaperLib.Combinatorics.ElectricalNetwork.ImpedanceComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/ImpedanceComposition.lean) · 34 public theorems · 6 definitions · 654 lines

Composition operations for two-terminal directed electrical impedance networks over an arbitrary field `K`: series connection (impedance addition), parallel connection (harmonic impedance combination whenever `Z₁ + Z₂ ≠ 0`), and non-loop edge substitution (preserving two-terminal linear impedance).

**Main declarations**

- `ElectricalNetwork.ImpedanceNetwork.series`, `ImpedanceNetwork.series_source`, `ImpedanceNetwork.series_sink`, `ImpedanceNetwork.series_imp_inl`, `ImpedanceNetwork.series_imp_inr`, `ImpedanceNetwork.series_src_inl`, `ImpedanceNetwork.series_dst_inl`, `ImpedanceNetwork.series_src_inr`, `ImpedanceNetwork.series_dst_inr`, `ImpedanceNetwork.LinearImpedance.series`: series composition and additivity of linear impedance.
- `ElectricalNetwork.ImpedanceNetwork.embedTwo`, `ImpedanceNetwork.embedTwo_left`, `ImpedanceNetwork.embedTwo_right`, `ImpedanceNetwork.embedTwo_eq_inl_iff`, `ImpedanceNetwork.embedTwo_eq_inr_iff`, `ImpedanceNetwork.embedTwo_eq_inr_id_iff`, `ImpedanceNetwork.embedTwo_eq_inr_ne`, `ImpedanceNetwork.branchDiv_inl`, `ImpedanceNetwork.embedTwo_ohm`, `ImpedanceNetwork.embedTwo_isFlowState`: vertex-gluing maps and divergence/flow transfer lemmas for two-terminal subnetwork insertion.
- `ElectricalNetwork.ImpedanceNetwork.parallel`, `ImpedanceNetwork.parallel_source`, `ImpedanceNetwork.parallel_sink`, `ImpedanceNetwork.parallel_imp_inl`, `ImpedanceNetwork.parallel_imp_inr`, `ImpedanceNetwork.parallel_src_inl`, `ImpedanceNetwork.parallel_dst_inl`, `ImpedanceNetwork.parallel_src_inr`, `ImpedanceNetwork.parallel_dst_inr`, `ImpedanceNetwork.LinearImpedance.parallel`: parallel composition and harmonic impedance formula when `Z₁ + Z₂ ≠ 0`.
- `ElectricalNetwork.ImpedanceNetwork.substEdge`, `ImpedanceNetwork.substEdge_source`, `ImpedanceNetwork.substEdge_sink`, `ImpedanceNetwork.substEdge_imp_inl`, `ImpedanceNetwork.substEdge_imp_inr`, `ImpedanceNetwork.substEdge_src_inl`, `ImpedanceNetwork.substEdge_dst_inl`, `ImpedanceNetwork.LinearImpedance.substEdge`: non-loop edge substitution and preservation of two-terminal linear impedance.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Curtis & Morrow 2000](https://doi.org/10.1142/4306), *Inverse Problems for Electrical Networks*; [Fialkow & Gerst 1955](https://doi.org/10.1002/sapm1955341160), *Impedance Synthesis without Minimization*; [Fialkow & Gerst 1955](https://doi.org/10.1090/qam/71305), *Impedance synthesis without mutual coupling*; [Tetali 1994](https://doi.org/10.1017/s0963548300001309), *An Extension of Foster's Network Theorem*


### Directed Electrical Impedance Networks, Flow States, and Basic Operations

`PaperLib.Combinatorics.ElectricalNetwork.ImpedanceNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/ImpedanceNetwork.lean) · 44 public theorems · 9 definitions · 412 lines

Finite directed electrical impedance networks over an arbitrary scalar type or field `K`, Kirchhoff's current law, Ohm's law, two-terminal linear impedance, uniqueness of linear impedance, and basic network operations (vertex/edge reindexing, single-edge networks, impedance negation, and nonzero scalar impedance scaling).

**Main declarations**

- `ElectricalNetwork.ImpedanceNetwork`, `ImpedanceNetwork.unitDemand`, `ImpedanceNetwork.sum_unitDemand_eq_zero`, `ImpedanceNetwork.sum_mul_unitDemand`, `ImpedanceNetwork.edgeDiv`, `ImpedanceNetwork.sum_edgeDiv_eq_zero`, `ImpedanceNetwork.edgeDiv_const_mul`, `ImpedanceNetwork.kcl_of_ne_eq`, `ImpedanceNetwork.kcl_of_internal_zero`: finite directed impedance networks, unit demands, discrete divergence, and finite-graph KCL identities.
- `ElectricalNetwork.ImpedanceNetwork.IsFlowState`, `ImpedanceNetwork.LinearImpedance`, `ImpedanceNetwork.LinearImpedance.eq_of_isFlowState`, `ElectricalNetwork.ImpedanceNetwork.LinearImpedance.unique`: Kirchhoff/Ohm flow states and uniqueness of two-terminal linear impedance.
- `ElectricalNetwork.ImpedanceNetwork.reindex`, `ImpedanceNetwork.edgeDiv_reindex`, `ImpedanceNetwork.isFlowState_reindex_iff`, `ImpedanceNetwork.reindex_linearImpedance_iff`: isomorphism invariance of flow states and linear impedance.
- `ElectricalNetwork.ImpedanceNetwork.singleEdge`, `ImpedanceNetwork.linearImpedance_singleEdge`, `ElectricalNetwork.ImpedanceNetwork.negImp`, `ImpedanceNetwork.LinearImpedance.negImp`, `ElectricalNetwork.ImpedanceNetwork.scaleImp`, `ImpedanceNetwork.LinearImpedance.scaleImp`: single-edge networks, impedance negation, and nonzero scalar scaling.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Fialkow & Gerst 1955](https://doi.org/10.1002/sapm1955341160), *Impedance Synthesis without Minimization*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*; [Fialkow & Gerst 1955](https://doi.org/10.1090/qam/71305), *Impedance synthesis without mutual coupling*


### Moore--Penrose Pseudoinverse of Directed Incidence Matrices and Directed Walk Resistance

`PaperLib.Combinatorics.ElectricalNetwork.IncidencePseudoInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/IncidencePseudoInverse.lean) · 27 public theorems · 4 definitions · 1,027 lines

This module bridges multigraph isomorphisms and `Graph.ofSimpleGraph` to spanning-tree counts, weighted Laplacians, and effective resistances, connects `ElectricalNetwork.toMultigraph` to a canonical parallel-summed `ElectricalNetwork.ResistorNetwork`, establishes the Moore--Penrose pseudoinverse identities for directed multigraph incidence matrices `A`, and proves the unconditional signed, directed, and reversed walk formulas for effective resistance in terms of `A.pinv` under standard Lean axioms.

**Main declarations**

- **Isomorphism and `ofSimpleGraph` bridges**: `Graph.Iso.spanningTreeCount_eq`, `Graph.ofSimpleGraph_weightedLaplacian`, `Graph.spanningTreeCount_ofSimpleGraph`, `Graph.Iso.effectiveResistance_eq`, `Graph.ofSimpleGraph_effectiveResistance_eq`.
- **Directed-multigraph resistor network**: `ElectricalNetwork.toResistorNetwork`, `ElectricalNetwork.toResistorNetwork_conductance`, `ElectricalNetwork.toResistorNetwork_conductance_self`, `ElectricalNetwork.toResistorNetwork_conductance_of_ne`, `ElectricalNetwork.toResistorNetwork_connected_iff`, `ElectricalNetwork.toResistorNetwork_laplacianMatrix`, `ElectricalNetwork.toMultigraph_effectiveResistance_eq_toResistorNetwork`, `ElectricalNetwork.toMultigraph_weightedLaplacian_eq_incidence_mul_transpose`.
- **Directed incidence pseudoinverse calculus**: `ElectricalNetwork.directedIncidenceMatrix_mul_transpose`, `ElectricalNetwork.isHermitian_directedIncidenceMatrix_mul_transpose`, `ElectricalNetwork.directedIncidenceMatrix_pinv_eq`, `ElectricalNetwork.directedIncidenceMatrix_pinv_eq_transpose_mul_hermitianPseudoInverse`, `ElectricalNetwork.directedIncidenceMatrix_mul_pinv`, `ElectricalNetwork.directedIncidenceMatrix_mul_pinv_apply`, `ElectricalNetwork.sum_directedIncidenceMatrix_mul_pinv_apply`, `ElectricalNetwork.sum_directedIncidenceMatrix_pinv_col_of_connected`.
- **Directed walk effective resistance**: `ElectricalNetwork.effectiveResistance_eq_sum_pinv_signedWalk`, `ElectricalNetwork.effectiveResistance_eq_sum_pinv_directedWalk`, `ElectricalNetwork.effectiveResistance_eq_sum_pinv_reversedWalk`, `ElectricalNetwork.toMultigraph_effectiveResistance_eq_sum_pinv_signedWalk`, `ElectricalNetwork.toMultigraph_effectiveResistance_eq_sum_pinv_directedWalk`, `ElectricalNetwork.toMultigraph_effectiveResistance_eq_sum_pinv_reversedWalk`.
- **Non-vacuity witness**: `ElectricalNetwork.triangle_incidence_pinv_witness`.

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Biggs 1974](https://doi.org/10.1017/cbo9780511608704), *Algebraic Graph Theory*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*


### Directed Incidence Rank, Slack-Reduced Nonsingularity, and Spanning-Tree Subgraphs

`PaperLib.Combinatorics.ElectricalNetwork.IncidenceRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/IncidenceRank.lean) · 33 public theorems · 2 definitions · 526 lines

Rank and nonsingularity theory for directed multigraph incidence matrices, weighted normal equations, slack-reduced bus susceptance Laplacians, and spanning-tree edge subsets on finite multigraphs (`Graph V E`).

**Main declarations**

- `ElectricalNetwork.toMultigraph`: underlying undirected multigraph `Graph V E` of a directed edge-endpoint pair `fromNode toNode : E → V`.
- `ElectricalNetwork.ker_toLin'_directedIncidenceMatrix_transpose`, `ElectricalNetwork.finrank_ker_toLin'_directedIncidenceMatrix_transpose`, `ElectricalNetwork.rank_directedIncidenceMatrix_transpose`, `ElectricalNetwork.rank_directedIncidenceMatrix`, `ElectricalNetwork.rank_diagonal_mul_directedIncidenceMatrix_transpose`: kernel and rank `|V| - 1` of the directed incidence matrix and nonsingular diagonal-weighted incidence matrices on connected multigraphs.
- `ElectricalNetwork.slackDeletedIncidence`, `ElectricalNetwork.ker_toLin'_slackDeletedIncidence_eq_bot`, `ElectricalNetwork.rank_slackDeletedIncidence`: injectivity and full column rank `|V| - 1` of the slack-column-deleted incidence matrix.
- `ElectricalNetwork.posDef_transpose_mul_diagonal_mul`, `ElectricalNetwork.isUnit_det_transpose_mul_diagonal_mul`, `ElectricalNetwork.posDef_slackReducedMatrix_busSusceptanceMatrix`, `ElectricalNetwork.isUnit_det_slackReducedMatrix_busSusceptanceMatrix`: positive definiteness and determinant unitness of weighted normal matrices `Mᵀ * diagonal w * M` and slack-reduced bus susceptance Laplacians.
- `ElectricalNetwork.connected_spanningSubgraph_of_isSpanningTree`, `ElectricalNetwork.ncard_eq_card_sub_one_of_isSpanningTree`, `ElectricalNetwork.card_eq_card_sub_one_of_isSpanningTree`, `ElectricalNetwork.exists_inc_of_isSpanningTree`, `ElectricalNetwork.card_sub_one_le_ncard_of_connected`, `ElectricalNetwork.isSpanningTree_iff_connected_and_ncard_eq`: connectivity, vertex incidence, exact edge count `|V| - 1`, and minimality of spanning trees among connected spanning subgraphs.
- Concrete witnesses on the three-bus triangle network (`ElectricalNetwork.triangle_incidence_witness`, `ElectricalNetwork.triangle_spanningTree_witness`).

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Biggs 1974](https://doi.org/10.1017/cbo9780511608704), *Algebraic Graph Theory*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*; [Ronellenfitsch, Timme & Witthaut 2016](https://doi.org/10.1109/tpwrs.2016.2589464), *A Dual Method for Computing Power Transfer Distribution Factors*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*


### Kemeny's Constant, Vertex Moments, Normalized-Laplacian Trace, and Graph Families

`PaperLib.Combinatorics.ElectricalNetwork.Kemeny` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/Kemeny.lean) · 38 public theorems · 3 definitions · 1,485 lines

Flags: 2 formalization caveats

Kemeny's constant for finite irreducible Markov chains and connected simple graphs, Kac's return-time identity via first-step Poisson equations, the Palacios–Renom effective-resistance representation and spectral lower bound via the Moore–Penrose pseudoinverse of the normalized Laplacian, Ciardo's sharpened moment–Kemeny inequality `μ(G, v) - K(G) ≥ 1 / 2`, and exact formulas for complete graphs `K_n`, path graphs `P_n`, and star graphs `S_n`.

**Main declarations**

- **Markov-chain Kemeny constant**: `ProbabilityTheory.Kernel.kemenyConstantAt`, `ProbabilityTheory.Kernel.kemenyConstantAt_def`, `ProbabilityTheory.Kernel.mul_meanReturnTime_toReal_eq_one`, `ProbabilityTheory.Kernel.kemenyConstantAt_eq_of_isIrreducible`.
- **Simple-graph Kemeny constant, moments, and inequalities**: `SimpleGraph.kemenyConstant`, `SimpleGraph.kemenyConstant_def`, `SimpleGraph.kemenyConstant_eq_kemenyConstantAt`, `SimpleGraph.moment`, `SimpleGraph.moment_def`, `SimpleGraph.moment_eq_sum_degree`, `SimpleGraph.kemenyConstant_eq_sum_degree_mul_effectiveResistance`, `SimpleGraph.Iso.kemenyConstant_eq`, `SimpleGraph.Iso.moment_eq`, `SimpleGraph.one_half_le_moment_sub_kemenyConstant`, `SimpleGraph.kemenyConstant_le_moment`.
- **Normalized-Laplacian trace identity and spectral lower bound**: `SimpleGraph.kemenyConstant_eq_trace_hermitianPseudoInverse_normLapMatrix`, `SimpleGraph.card_sub_one_sq_div_card_le_kemenyConstant`.
- **Canonical graph families and witnesses**: `SimpleGraph.effectiveResistance_top`, `SimpleGraph.moment_top`, `SimpleGraph.kemenyConstant_top`, `SimpleGraph.effectiveResistance_pathGraph`, `SimpleGraph.moment_pathGraph`, `SimpleGraph.kemenyConstant_pathGraph`, `SimpleGraph.effectiveResistance_starGraph`, `SimpleGraph.moment_starGraph_center`, `SimpleGraph.moment_starGraph_option_none`, `SimpleGraph.moment_starGraph_of_ne`, `SimpleGraph.kemenyConstant_starGraph`, `SimpleGraph.kemenyConstant_top_fin_three_witness`, `SimpleGraph.kemenyConstant_pathGraph_three_witness`, `SimpleGraph.kemenyConstant_starGraph_fin_four_witness`.

**Sources**: [Kemeny, Snell & Knapp 1976](https://doi.org/10.1007/978-1-4684-9455-6), *Denumerable Markov Chains*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Levene & Loizou 2002](https://doi.org/10.1080/00029890.2002.11919905), *Kemeny's Constant and the Random Surfer*; [Hunter 2014](https://doi.org/10.1080/03610926.2012.741742), *The Role of Kemeny's Constant in Properties of Markov Chains*; [Catral, Kirkland, Neumann & Sze 2010](https://doi.org/10.1007/s10915-010-9382-1), *The Kemeny Constant for Finite Homogeneous Ergodic Markov Chains*; [Wang, Dubbeldam & Van Mieghem 2017](https://doi.org/10.1016/j.laa.2017.09.003), *Kemeny's constant and the effective graph resistance*


### Spectral Formula, Directional Edge Derivative, and Extremal Conjectures for Kemeny's Constant

`PaperLib.Combinatorics.ElectricalNetwork.KemenyPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/KemenyPerturbation.lean) · 39 public theorems · 8 definitions · 869 lines

Flags: 2 formalization caveats · states conjecture(s)

Normalized-Laplacian eigenvalue sum representation of Kemeny's constant, its directional edge derivative along a finite set of vertex pairs, Moore–Penrose pseudoinverse trace formula, isomorphism invariance, exact evaluations on `K₂` and `P₃`, finite-order extremal edge-derivative values, and the canonical open lollipop-maximum and path-to-cycle-minimum conjectures.

**Main declarations**

- **Levene–Loizou spectral formula**: `SimpleGraph.card_filter_eigenvalues₀_normLapMatrix_eq_finrank_eigenspace`, `SimpleGraph.finrank_eigenspace_normLapMatrix_zero_of_connected`, `SimpleGraph.card_filter_eigenvalues₀_normLapMatrix_eq_zero_of_connected`, `SimpleGraph.kemenyConstant_eq_sum_univ_inv_eigenvalues₀`, `SimpleGraph.kemenyConstant_eq_sum_inv_eigenvalues₀`.
- **Directional edge derivative of Kemeny's constant**: `SimpleGraph.kemenyEdgeDeriv`, `SimpleGraph.kemenyEdgeDeriv_def`, `SimpleGraph.kemenyEdgeDeriv_eq_sum_univ`, `SimpleGraph.kemenyEdgeDeriv_congr_decidable`, `SimpleGraph.kemenyEdgeDeriv_empty`, `SimpleGraph.kemenyEdgeDeriv_singleton_diag`, `SimpleGraph.kemenyEdgeDeriv_eq_neg_trace_sq_hermitianPseudoInverse_mul`, `SimpleGraph.kemenyEdgeDeriv_eq_sum_singleton`, `SimpleGraph.Iso.kemenyEdgeDeriv_singleton`, `SimpleGraph.Iso.kemenyEdgeDeriv_singleton_map`, `SimpleGraph.kemenyEdgeDeriv_top_fin_two`, `SimpleGraph.kemenyEdgeDeriv_pathGraph_three`.
- **Extremal edge derivatives and canonical open conjectures**: `SimpleGraph.kemenyEdgeDerivSet`, `SimpleGraph.kemenyEdgeDerivSet_finite`, `SimpleGraph.kemenyEdgeDerivSet_nonempty`, `SimpleGraph.maxKemenyEdgeDeriv`, `SimpleGraph.minKemenyEdgeDeriv`, `SimpleGraph.le_maxKemenyEdgeDeriv`, `SimpleGraph.minKemenyEdgeDeriv_le`, `SimpleGraph.maxKemenyEdgeDeriv_two`, `SimpleGraph.minKemenyEdgeDeriv_two`, `SimpleGraph.kemenyEdgeDeriv_lollipopGraphFin_farEdge`, `SimpleGraph.MaxKemenyEdgeDerivLollipopConjecture`, `SimpleGraph.maxKemenyEdgeDerivLollipopConjecture_iff`, `SimpleGraph.MaxKemenyEdgeDerivLollipopConjecture.exists_lollipopGraphFin_ge`, `SimpleGraph.pathEndPair`, `SimpleGraph.not_adj_pathEndPair`, `SimpleGraph.MinKemenyEdgeDerivPathConjecture`, `SimpleGraph.minKemenyEdgeDerivPathConjecture_iff`, `SimpleGraph.MinKemenyEdgeDerivPathConjecture.pathGraph_kemenyEdgeDeriv_le`.

**Literature-linked results**

- *conjecture, exact match* — Open extremal conjecture asserting that the maximum directional edge derivative of Kemeny's constant on connected n-vertex graphs is attained on a lollipop graph at its far leaf-pendant pair and grows as O(n). (1 declaration; Breen & Kirkland 2019; Altafini, Bini, Cutini et al. 2023; Levene & Loizou 2002)
- *conjecture, exact match* — Open extremal conjecture asserting that the minimum directional edge derivative of Kemeny's constant on connected n-vertex graphs (n >= 3) is attained on the path graph at its opposite leaf pair and scales as O(n^3). (1 declaration; Breen & Kirkland 2019; Altafini, Bini, Cutini et al. 2023; Wang, Dubbeldam & Van Mieghem 2017)

**Sources**: [Kemeny, Snell & Knapp 1976](https://doi.org/10.1007/978-1-4684-9455-6), *Denumerable Markov Chains*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Breen & Kirkland 2019](https://doi.org/10.1137/19m1240964), *A Structured Condition Number for Kemeny's Constant*; [Altafini, Bini, Cutini et al. 2023](https://doi.org/10.1137/22m1486728), *An Edge Centrality Measure Based on the Kemeny Constant*; [Levene & Loizou 2002](https://doi.org/10.1080/00029890.2002.11919905), *Kemeny's Constant and the Random Surfer*; [Wang, Dubbeldam & Van Mieghem 2017](https://doi.org/10.1016/j.laa.2017.09.003), *Kemeny's constant and the effective graph resistance*


### Kirchhoff Index, Laplacian Pseudoinverse Trace Identity, and Canonical Graph Families

`PaperLib.Combinatorics.ElectricalNetwork.KirchhoffIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/KirchhoffIndex.lean) · 20 public theorems · 2 definitions · 562 lines

Defines the Kirchhoff index (total effective resistance) `Kf(N) = (1 / 2) ∑_{u, v} R_eff(N; u, v)` for finite resistor networks and finite simple graphs, establishes basic properties (nonnegativity, vanishing on subsingletons, isomorphism invariance, and conductance scaling), proves the classical Klein–Randić trace identity `Kf(N) = |V| * tr(L_N⁺)` for connected networks (both via the spectral pseudoinverse `Matrix.hermitianPseudoInverse` and via `Matrix.pinv`), computes exact closed forms for path graphs `P_n` and cycle graphs `C_n`, and gives concrete witnesses including a disconnected `Fin 3` graph demonstrating sharpness of the connectivity hypothesis.

**Main declarations**

- **Resistor-network Kirchhoff index**: `ElectricalNetwork.ResistorNetwork.kirchhoffIndex`, `ElectricalNetwork.ResistorNetwork.kirchhoffIndex_def`, `ElectricalNetwork.ResistorNetwork.kirchhoffIndex_nonneg`, `ElectricalNetwork.ResistorNetwork.kirchhoffIndex_of_subsingleton`, `ElectricalNetwork.ResistorNetwork.kirchhoffIndex_map`, `ElectricalNetwork.ResistorNetwork.kirchhoffIndex_scale`, `ElectricalNetwork.ResistorNetwork.kirchhoffIndex_eq_card_mul_trace_hermitianPseudoInverse`, `ElectricalNetwork.ResistorNetwork.kirchhoffIndex_eq_card_mul_trace_pinv`.
- **Simple-graph Kirchhoff index and trace identity**: `SimpleGraph.kirchhoffIndex`, `SimpleGraph.kirchhoffIndex_def`, `SimpleGraph.kirchhoffIndex_eq_half_sum_sum`, `SimpleGraph.kirchhoffIndex_nonneg`, `SimpleGraph.Iso.kirchhoffIndex_eq`, `SimpleGraph.resistorNetwork_one_laplacianMatrix`, `SimpleGraph.kirchhoffIndex_eq_card_mul_trace_hermitianPseudoInverse`, `SimpleGraph.kirchhoffIndex_eq_card_mul_trace_pinv`.
- **Canonical graph families and witnesses**: `SimpleGraph.kirchhoffIndex_pathGraph`, `SimpleGraph.effectiveResistance_cycleGraph`, `SimpleGraph.kirchhoffIndex_cycleGraph`, `SimpleGraph.kirchhoffIndex_pathGraph_three_witness`, `SimpleGraph.kirchhoffIndex_cycleGraph_four_witness`, `SimpleGraph.exists_disconnected_kirchhoffIndex_ne_card_mul_trace`.

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Ghosh, Boyd & Saberi 2008](https://doi.org/10.1137/050645452), *Minimizing Effective Resistance of a Graph*; [Chen & Zhang 2006](https://doi.org/10.1016/j.dam.2006.09.008), *Resistance distance and the normalized Laplacian spectrum*


### Inductive LCR Circuits, Series-Parallel Duality, and Realization Theorems

`PaperLib.Combinatorics.ElectricalNetwork.LCRCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/LCRCircuit.lean) · 37 public theorems · 9 definitions · 535 lines

Inductive two-terminal LCR circuits `LCRCircuit F` built from resistors, capacitors, inductors, series/parallel compositions, and unbalanced Wheatstone multiplier bridges over an arbitrary field `F`, together with component counts, frequency-domain impedance in `RatFunc F`, non-canceling parallel admissibility (`ParallelNonzero`), series-parallel duality, finite `LCRNetwork` realization, and concrete circuit witnesses over `ℝ`.

**Main declarations**

- `ElectricalNetwork.LCRCircuit`, `LCRCircuit.count`, `LCRCircuit.impedance`, `LCRCircuit.ParallelNonzero`, `LCRCircuit.IsSeriesParallel`, `LCRCircuit.IsInvertible`, `LCRCircuit.impedance_ne_zero`, `LCRCircuit.IsInvertible.parallelNonzero`: inductive LCR circuits, component counts, impedances, parallel admissibility, and invertibility.
- `ElectricalNetwork.LCRCircuit.neg`, `LCRCircuit.neg_count`, `LCRCircuit.neg_impedance`, `LCRCircuit.neg_parallelNonzero`, `LCRCircuit.scale`, `LCRCircuit.scale_count`, `LCRCircuit.scale_impedance`, `LCRCircuit.scale_parallelNonzero`, `LCRCircuit.dual`, `LCRCircuit.dual_count`, `LCRCircuit.dual_isSeriesParallel`, `LCRCircuit.dual_isInvertible`, `LCRCircuit.dual_impedance_eq`, `LCRCircuit.dual_impedance`: negation, scaling, and impedance-to-admittance duality for invertible series-parallel circuits.
- `ElectricalNetwork.LCRCircuit.exists_fin_lcrNetwork_of_isSeriesParallel`, `ElectricalNetwork.LCRCircuit.exists_fin_lcrNetwork`: realization of every parallel-admissible `LCRCircuit` by a concrete finite `LCRNetwork (Fin nV) (Fin c.count) F`.
- `ElectricalNetwork.lcr_parallelRC_hasImpedance`, `ElectricalNetwork.lcr_wheatstone_sq_hasImpedance`: concrete witnesses over `ℝ`.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Curtis & Morrow 2000](https://doi.org/10.1142/4306), *Inverse Problems for Electrical Networks*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Fialkow & Gerst 1955](https://doi.org/10.1002/sapm1955341160), *Impedance Synthesis without Minimization*; [Fialkow & Gerst 1955](https://doi.org/10.1090/qam/71305), *Impedance synthesis without mutual coupling*; [Ekelöf 2001](https://doi.org/10.1049/esej:20010106), *The genesis of the Wheatstone bridge*


### Concrete LCR Elements and Two-Terminal LCR Impedance Networks

`PaperLib.Combinatorics.ElectricalNetwork.LCRNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/LCRNetwork.lean) · 46 public theorems · 17 definitions · 516 lines

Idealized passive and active two-terminal electrical components (resistors, nonzero-capacitance capacitors, and inductors) over a field `F`, finite directed LCR networks `LCRNetwork V E F` with realized impedance in `RatFunc F`, impedance-to-admittance element duality, and network composition operations (single-edge, negation, nonzero scaling, series, parallel, and special Wheatstone bridge substitution).

**Main declarations**

- `ElectricalNetwork.LCRElement`, `LCRElement.impedance`, `LCRElement.neg`, `LCRElement.neg_impedance`, `LCRElement.scale`, `LCRElement.scale_impedance`, `LCRElement.IsInvertible`, `LCRElement.impedance_ne_zero`, `LCRElement.dual`, `LCRElement.dual_impedance`: concrete LCR elements, impedances in `RatFunc F`, scaling, and impedance-to-admittance duality.
- `ElectricalNetwork.LCRNetwork`, `LCRNetwork.toImpedanceNetwork`, `LCRNetwork.reindex`, `LCRNetwork.HasImpedance`, `LCRNetwork.reindex_hasImpedance_iff`: finite directed LCR networks and two-terminal realized impedance over `RatFunc F`.
- `ElectricalNetwork.LCRNetwork.singleEdge`, `LCRNetwork.hasImpedance_singleEdge`, `LCRNetwork.negImp`, `LCRNetwork.HasImpedance.negImp`, `LCRNetwork.scaleImp`, `LCRNetwork.HasImpedance.scaleImp`, `LCRNetwork.series`, `LCRNetwork.HasImpedance.series`, `LCRNetwork.parallel`, `LCRNetwork.HasImpedance.parallel`, `LCRNetwork.wheatstoneSubst`, `LCRNetwork.HasImpedance.wheatstoneSubst`, `LCRNetwork.specialWheatstone`, `LCRNetwork.HasImpedance.specialWheatstone`: LCR network combinators and impedance laws.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Curtis & Morrow 2000](https://doi.org/10.1142/4306), *Inverse Problems for Electrical Networks*; [Fialkow & Gerst 1955](https://doi.org/10.1002/sapm1955341160), *Impedance Synthesis without Minimization*; [Fialkow & Gerst 1955](https://doi.org/10.1090/qam/71305), *Impedance synthesis without mutual coupling*; [Ekelöf 2001](https://doi.org/10.1049/esej:20010106), *The genesis of the Wheatstone bridge*


### Matrix Laplacian, Shifted Laplacian, Moore–Penrose Resistance, and Trace-Form Foster's Theorem

`PaperLib.Combinatorics.ElectricalNetwork.MatrixResistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/MatrixResistance.lean) · 98 public theorems · 9 definitions · 1,176 lines

Flags: 1 formalization caveat

Matrix-analytic formulation of finite undirected resistor networks (`ElectricalNetwork.ResistorNetwork`), linking `PaperLib.Combinatorics.ElectricalNetwork.Basic` to the Hermitian functional-calculus pseudoinverse `Matrix.hermitianPseudoInverse` from `PaperLib.Analysis.Matrix.SpectralPseudoinverse`.

**Main declarations**

- `ElectricalNetwork.allOnesMatrix`, `ElectricalNetwork.rankOnePair`, `ElectricalNetwork.rankOnePairSym2`: all-ones matrix `J`, edge-difference rank-one matrices `(e_u - e_v)(e_u - e_v)ᵀ`, and trace/quadratic-form pairing identities.
- `ElectricalNetwork.ResistorNetwork.add`, `ElectricalNetwork.ResistorNetwork.conductanceSym2`: parallel conductance addition and unordered-pair (`Sym2 V`) conductance lift.
- `ElectricalNetwork.ResistorNetwork.laplacianMatrix`, `laplacianMatrix_mulVec_eq_netCurrent`, `laplacianMatrix_mulVec_eq_laplacianLin`, `laplacianMatrix_mulVecLin`, `isHermitian_laplacianMatrix`, `posSemidef_laplacianMatrix`, `dotProduct_laplacianMatrix_mulVec`, `laplacianMatrix_mulVec_eq_zero_iff`, `laplacianMatrix_eq_zero_iff_conductance_zero`, `laplacianMatrix_add`, `laplacianMatrix_scale`, `laplacianMatrix_mono`, `trace_laplacianMatrix`, `dotProduct_laplacianMatrix_mulVec_le_trace_mul`, `laplacianMatrix_le_trace_smul_one`, `laplacianMatrix_eq_sum_rankOnePair`, `laplacianMatrix_eq_sum_sym2`.
- `ElectricalNetwork.ResistorNetwork.shiftedLaplacian`, `posDef_shiftedLaplacian_iff`, `laplacianMatrix_mul_allOnes`, `commute_laplacianMatrix_allOnes`, `hermitianRangeProj_laplacianMatrix_add_allOnes`, `shiftedLaplacian_inv_eq_hermitianPseudoInverse_add`, `shiftedLaplacian_inv_mulVec_of_sum_eq_zero`.
- `ElectricalNetwork.ResistorNetwork.mpEffectiveResistance`, `mpEffectiveResistanceSym2`, `mpEffectiveResistance_eq_entry`, `mpEffectiveResistance_eq_norm_sq_cfc_sqrt`, `isUnitPotential_hermitianPseudoInverse_mulVec`, `mpEffectiveResistance_eq_effectiveResistance`, `mpEffectiveResistance_eq_dotProduct_shiftedLaplacian_inv`, `trace_shiftedLaplacian_inv_mul_rankOnePair`.
- `ElectricalNetwork.ResistorNetwork.foster_trace_identity`, `trace_laplacianMatrix_rangeProj`, `foster_eq_rank`, `rank_laplacianMatrix_le`, `foster_le_card_sub_one`, `rank_laplacianMatrix_of_connected`, `foster_mpEffectiveResistance_of_connected`, `foster_sum_sym2_eq_rank`, `foster_sum_sym2_le_card_sub_one`, `foster_sum_sym2_of_connected`.
- `ElectricalNetwork.exists_connected_two_vertex_witness`, `ElectricalNetwork.exists_disconnected_two_vertex_witness`, `ElectricalNetwork.exists_disconnected_three_vertex_separation_witness`.

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Ghosh, Boyd & Saberi 2008](https://doi.org/10.1137/050645452), *Minimizing Effective Resistance of a Graph*; [Tetali 1994](https://doi.org/10.1017/s0963548300001309), *An Extension of Foster's Network Theorem*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*


### Graph 1-Sums, Cut-Vertex Resistance Additivity, Tree Distance, and Mesh–Star Transform

`PaperLib.Combinatorics.ElectricalNetwork.OneSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/OneSum.lean) · 98 public theorems · 24 definitions · 1,485 lines

Flags: 1 formalization caveat

Graph-theoretic and electrical-network theory of 1-sums (vertex sums / 1-separations) and mesh–star transformations:

1. **Simple-graph 1-sum**: `SimpleGraph.OneSumVertex`, `oneSumInl`, `oneSumInr`, `oneSum`, `oneSumIsoGlue`, connectivity, trees, distances, degrees, cardinalities, and `IsTree.exists_oneSum_decomp`.
2. **Resistor-network 1-sum & cut-vertex additivity**: `ElectricalNetwork.ResistorNetwork.oneSum`, `supportGraph_oneSum`, `connected_oneSum_iff`, and cut-vertex resistance additivity via `IsUnitPotential` extension, specializing to `SimpleGraph.oneSum`.
3. **Tree effective resistance equals graph distance**: `SimpleGraph.IsTree.effectiveResistance_eq_dist` (`T.effectiveResistance 1 u v = T.dist u v`).
4. **Mesh–star transform**: `meshNetwork`, `starConductanceNetwork`, `attachMesh`, `attachStar`, and `effectiveResistance_attachStar_eq_attachMesh`.
5. **Concrete nontrivial witnesses**: `pathGraph 3` / `oneSum` cut-vertex additivity, `cycleGraph 3` non-cut separation, and `K₃` vs `S₄(3)` mesh–star identity.

**Main declarations**

- `SimpleGraph.OneSumVertex`, `SimpleGraph.oneSumInl`, `SimpleGraph.oneSumInr`, `SimpleGraph.oneSum`, `SimpleGraph.oneSumIsoGlue`, `SimpleGraph.connected_oneSum_iff`, `SimpleGraph.isTree_oneSum_iff`, `SimpleGraph.degree_oneSum_inl_of_ne`, `SimpleGraph.degree_oneSum_inl_self`, `SimpleGraph.degree_oneSum_inr_of_ne`, `SimpleGraph.card_edgeFinset_oneSum`, `SimpleGraph.card_oneSum`, `SimpleGraph.IsTree.exists_two_le_degree_of_three_le_card`, `SimpleGraph.IsTree.exists_oneSum_decomp`.
- `ElectricalNetwork.ResistorNetwork.oneSum`, `supportGraph_oneSum`, `connected_oneSum_iff`, `effectiveResistance_oneSum_inl`, `effectiveResistance_oneSum_inr`, `effectiveResistance_oneSum_inl_inr`, `SimpleGraph.effectiveResistance_oneSum_inl`, `SimpleGraph.effectiveResistance_oneSum_inr`, `SimpleGraph.effectiveResistance_oneSum_inl_inr`.
- `SimpleGraph.IsTree.effectiveResistance_eq_dist`, `SimpleGraph.IsTree.effectiveResistance_eq_mul_dist`.
- `ElectricalNetwork.meshNetwork`, `ElectricalNetwork.starConductanceNetwork`, `ElectricalNetwork.attachMesh`, `ElectricalNetwork.mapAttachStar`, `ElectricalNetwork.attachStar`, `ElectricalNetwork.effectiveResistance_attachStar_eq_attachMesh`.
- `SimpleGraph.pathGraph_three_oneSum_witness`, `SimpleGraph.cycleGraph_three_non_cut_witness`, `ElectricalNetwork.mesh_star_fin_three_witness`.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Dörfler & Bullo 2013](https://doi.org/10.1109/tcsi.2012.2215780), *Kron Reduction of Graphs With Applications to Electrical Networks*; [Tetali 1991](https://doi.org/10.1007/bf01046996), *Random walks and the effective resistance of networks*


### Platonic Solid Graphs and Exact Adjacent-Edge Effective Resistances

`PaperLib.Combinatorics.ElectricalNetwork.Platonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/Platonic.lean) · 20 public theorems · 14 definitions · 443 lines

Explicit finite simple-graph realizations of the three nontrivial Platonic solids—the octahedron (`K_{2, 2, 2}` on `Fin 6`), dodecahedron (generalized Petersen graph `G(10, 2)` on `Fin 20`), and icosahedron (bicapped pentagonal antiprism on `Fin 12`)—together with proofs of connectedness, regularity, edge-transitivity, and exact adjacent-vertex effective resistances (`5/12 R`, `19/30 R`, and `11/30 R`) via Foster's first theorem.

**Main declarations**

- `SimpleGraph.octahedronGraph`, `SimpleGraph.octahedronGraph_adj`, `SimpleGraph.connected_octahedronGraph`, `SimpleGraph.isRegularOfDegree_octahedronGraph`, `SimpleGraph.isEdgeTransitive_octahedronGraph`: octahedron graph (`Fin 6`, `4`-regular).
- `SimpleGraph.dodDirAdj`, `SimpleGraph.dodDirAdj_def`, `SimpleGraph.dodDirAdj_eq_true`, `SimpleGraph.dodecahedronGraph`, `SimpleGraph.dodecahedronGraph_adj`, `SimpleGraph.connected_dodecahedronGraph`, `SimpleGraph.isRegularOfDegree_dodecahedronGraph`, `SimpleGraph.isEdgeTransitive_dodecahedronGraph`: dodecahedron graph (`Fin 20`, `3`-regular).
- `SimpleGraph.icoDirAdj`, `SimpleGraph.icoDirAdj_def`, `SimpleGraph.icoDirAdj_eq_true`, `SimpleGraph.icosahedronGraph`, `SimpleGraph.icosahedronGraph_adj`, `SimpleGraph.connected_icosahedronGraph`, `SimpleGraph.isRegularOfDegree_icosahedronGraph`, `SimpleGraph.isEdgeTransitive_icosahedronGraph`: icosahedron graph (`Fin 12`, `5`-regular).
- `SimpleGraph.effectiveResistance_octahedronGraph`, `SimpleGraph.effectiveResistance_dodecahedronGraph`, `SimpleGraph.effectiveResistance_icosahedronGraph`, `SimpleGraph.effectiveResistance_platonic_solids`: exact adjacent-vertex effective resistances.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Tetali 1991](https://doi.org/10.1007/bf01046996), *Random walks and the effective resistance of networks*; [Tetali 1994](https://doi.org/10.1017/s0963548300001309), *An Extension of Foster's Network Theorem*


### Bus-Injection AC Power Flow, Quadratic Admittance Factorization, and Gauge Invariance

`PaperLib.Combinatorics.ElectricalNetwork.PowerFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/PowerFlow.lean) · 24 public theorems · 5 definitions · 400 lines

Bus complex power injections, power-flow admittance coupling matrices, branch and shunt currents, polar sending-end branch power flow equations, and global $\mathrm{U}(1)$ phase-rotation gauge invariance on complex electrical networks under standard Lean axioms.

**Main declarations**

- `ElectricalNetwork.busPowerInjection`, `ElectricalNetwork.star_busPowerInjection_apply`, `ElectricalNetwork.powerFlowMatrix`, `ElectricalNetwork.branchShuntCurrent`, `ElectricalNetwork.linePowerFlow`, `ElectricalNetwork.polarVoltage`: nodal complex power injections $s(Y, x)_i = x_i \overline{(Yx)_i}$, admittance coupling matrix $F(A, x) = \mathrm{diag}(\bar{x}) A^{\mathrm{H}} \mathrm{diag}(Ax)$, branch/shunt currents, sending-end branch power flows, and polar bus voltage vectors.
- `ElectricalNetwork.branchShuntCurrent_eq_diagonal_mulVec`, `ElectricalNetwork.star_busPowerInjection_eq_powerFlowMatrix_mulVec`: linear factorization of branch/shunt currents and conjugated nodal power injections in terms of admittance weights $w$.
- `ElectricalNetwork.linePowerFlow_polar_eq`, `ElectricalNetwork.linePowerFlow_re_polar`, `ElectricalNetwork.linePowerFlow_im_polar`: polar active and reactive sending-end branch power flow equations.
- `ElectricalNetwork.polarVoltage_add_const`, `ElectricalNetwork.powerFlowMatrix_exp_smul`, `ElectricalNetwork.busPowerInjection_exp_smul`, `ElectricalNetwork.powerFlowMatrix_polarVoltage_add_const`, `ElectricalNetwork.busPowerInjection_polarVoltage_add_const`: global $\mathrm{U}(1)$ phase-rotation invariance.
- `ElectricalNetwork.twoBus_admittance_witness`, `ElectricalNetwork.twoBus_phaseShifter_witness`, `ElectricalNetwork.triangle_admittance_witness`: concrete two-bus, phase-shifting, and three-bus triangle power-flow witnesses.

**Sources**: [Taylor 2015](https://doi.org/10.1017/cbo9781139924672), *Convex Optimization of Power Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Dörfler & Bullo 2013](https://doi.org/10.1109/tcsi.2012.2215780), *Kron Reduction of Graphs With Applications to Electrical Networks*; [Ronellenfitsch, Timme & Witthaut 2016](https://doi.org/10.1109/tpwrs.2016.2589464), *A Dual Method for Computing Power Transfer Distribution Factors*


### Dirichlet-to-Neumann Response Matrix and Kron Reduction of Resistor Networks

`PaperLib.Combinatorics.ElectricalNetwork.ResponseMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/ResponseMatrix.lean) · 85 public theorems · 7 definitions · 1,052 lines

Flags: 3 formalization caveats

Given a finite undirected resistor network `N : ElectricalNetwork.ResistorNetwork V` and a boundary subset `B : Set V` with complementary interior `Bᶜ`, partitioning `N.laplacianMatrix` along `B` and `Bᶜ` yields blocks `A = L_{B,B}`, `B_0 = L_{B,Bᶜ}`, and `C = L_{Bᶜ,Bᶜ}`. Grounding `B` makes `C` symmetric positive semidefinite, and strictly positive definite (hence invertible) if and only if every interior vertex can reach some boundary vertex in `N.supportGraph`. Eliminating interior potentials at equilibrium gives the Schur-complement **Dirichlet-to-Neumann response matrix** `M_R = A - B_0 C⁻¹ B_0ᵀ : Matrix B B ℝ`, mapping boundary potentials `u : B → ℝ` to equilibrium boundary net currents, minimizing Dirichlet energy over extensions of `u`, having nonpositive off-diagonal entries by the discrete minimum principle, and coinciding with the Laplacian of the Kron-reduced boundary resistor network. All results are proved under standard Lean axioms.

**Main declarations**

- **Kirchhoff Laplacian blocks & grounded interior invertibility**: `ResistorNetwork.kirchhoffBlockA`, `ResistorNetwork.kirchhoffBlockB`, `ResistorNetwork.kirchhoffBlockC`, `ResistorNetwork.kirchhoffBlockA_transpose`, `ResistorNetwork.kirchhoffBlockC_transpose`, `ResistorNetwork.submatrix_compl_kirchhoffBlockB`, `ResistorNetwork.extendZero`, `ResistorNetwork.dotProduct_kirchhoffBlockC_mulVec`, `ResistorNetwork.posSemidef_kirchhoffBlockC`, `ResistorNetwork.posDef_kirchhoffBlockC`, `ResistorNetwork.posDef_kirchhoffBlockC_iff`, `ResistorNetwork.isUnit_det_kirchhoffBlockC`, `ResistorNetwork.isUnit_kirchhoffBlockC`, `ResistorNetwork.isUnit_kirchhoffBlockC_iff`.
- **Schur-complement response matrix**: `ResistorNetwork.responseMatrix`, `ResistorNetwork.responseMatrix_of_isEmpty_compl`, `ResistorNetwork.responseMatrix_univ`, `ResistorNetwork.responseMatrix_transpose`, `ResistorNetwork.isHermitian_responseMatrix`.
- **Harmonic extension, Dirichlet-to-Neumann map, energy minimization & Kron reduction**: `ResistorNetwork.harmonicExtension`, `ResistorNetwork.isHarmonicOn_compl_harmonicExtension`, `ResistorNetwork.existsUnique_isHarmonicOn_compl`, `ResistorNetwork.netCurrent_eq_responseMatrix_mulVec_of_isHarmonicOn_compl`, `ResistorNetwork.netCurrent_harmonicExtension_eq_responseMatrix_mulVec`, `ResistorNetwork.responseMatrix_mulVec_const`, `ResistorNetwork.sum_responseMatrix_row`, `ResistorNetwork.sum_responseMatrix_col`, `ResistorNetwork.dotProduct_responseMatrix_mulVec`, `ResistorNetwork.posSemidef_responseMatrix`, `ResistorNetwork.dirichletEnergy_eq_add_sub_harmonicExtension`, `ResistorNetwork.dotProduct_responseMatrix_mulVec_le_dirichletEnergy`, `ResistorNetwork.le_of_isHarmonicOn_compl`, `ResistorNetwork.isHarmonicOn_compl_le`, `ResistorNetwork.responseMatrix_offDiag_nonpos`, `ResistorNetwork.responseMatrix_diag_nonneg`, `ResistorNetwork.kronReduction`, `ResistorNetwork.laplacianMatrix_kronReduction`.
- **Concrete series-reduction & sharpness witnesses**: `ResistorNetwork.responseMatrix_pathGraph_three`, `ResistorNetwork.not_isUnit_kirchhoffBlockC_bot_fin_two`.

**Sources**: [Curtis & Morrow 2000](https://doi.org/10.1142/4306), *Inverse Problems for Electrical Networks*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Dörfler & Bullo 2013](https://doi.org/10.1109/tcsi.2012.2215780), *Kron Reduction of Graphs With Applications to Electrical Networks*; [Ghosh, Boyd & Saberi 2008](https://doi.org/10.1137/050645452), *Minimizing Effective Resistance of a Graph*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*


### Uniform Spanning Tree Measures, Simple-Graph Bridge, and Feder--Mihail Negative Association

`PaperLib.Combinatorics.ElectricalNetwork.SpanningTreeAssociation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/SpanningTreeAssociation.lean) · 46 public theorems · 2 definitions · 1,225 lines

Flags: 2 formalization caveats

Connects combinatorial spanning-tree probabilities on multigraphs (`Graph α β`) and simple graphs (`SimpleGraph V`) to genuine measure-theoretic probability measures, establishes the deletion--contraction conditioning law and hereditary pairwise negative correlation (`h-CNC`), and deduces the Feder--Mihail negative association theorem for uniform spanning trees.

**Main declarations**

- **Uniform spanning tree measures**:
- `SimpleGraph.uniformSpanningTree`, `SimpleGraph.uniformSpanningTree_def`, `SimpleGraph.uniformSpanningTree_eq_zero_of_not_connected`, `SimpleGraph.Connected.isProbabilityMeasure_uniformSpanningTree`, `SimpleGraph.uniformSpanningTree_real_apply`, `SimpleGraph.uniformSpanningTree_real_mem_edgeSet_eq_wustEdgeProb`, `SimpleGraph.uniformSpanningTree_real_mem_inter_edgeSet`, `SimpleGraph.ae_mem_spanningTrees_uniformSpanningTree`, `SimpleGraph.ae_sum_indicator_uniformSpanningTree`.
- `Graph.uniformSpanningTree`, `Graph.uniformSpanningTree_def`, `Graph.uniformSpanningTree_eq_zero_of_not_connected`, `Graph.uniformSpanningTree_eq_zero_of_infinite`, `Graph.uniformSpanningTree_eq_uniformOn`, `Graph.uniformSpanningTree_apply_of_measurable`, `Graph.uniformSpanningTree_real_apply_of_measurable`, `Graph.Connected.isProbabilityMeasure_uniformSpanningTree`, `Graph.uniformSpanningTree_real_mem_eq_spanningTreeProb`, `Graph.uniformSpanningTree_real_mem_inter_eq_spanningTreeJointProb`, `Graph.integral_uniformSpanningTree`, `Graph.ae_uniformSpanningTree_of_measurableSet`, `Graph.ae_sum_indicator_uniformSpanningTree`.
- **Simple-graph to multigraph bridge and complete-graph marginals**:
- `SimpleGraph.ofSimpleGraph_restrict_eq`, `SimpleGraph.ofSimpleGraph_reachable_iff`, `SimpleGraph.ofSimpleGraph_connected_iff`, `SimpleGraph.ofSimpleGraph_spanningTreeSets_iff`, `SimpleGraph.spanningTrees_card_eq_ofSimpleGraph`, `SimpleGraph.map_uniformSpanningTree_edgeSet`, `SimpleGraph.map_ofSimpleGraph_uniformSpanningTree_fromEdgeSet`, `SimpleGraph.wustEdgeProb_one_eq_spanningTreeProb`, `SimpleGraph.wustEdgeProb_one_eq_effectiveResistance`, `SimpleGraph.spanningTreeProb_ofSimpleGraph_eq_effectiveResistance`, `SimpleGraph.uniformSpanningTree_real_mem_edgeSet_eq_effectiveResistance`, `SimpleGraph.wustEdgeProb_top`, `SimpleGraph.spanningTreeProb_ofSimpleGraph_top`, `SimpleGraph.uniformSpanningTree_top_real_mem_edgeSet`.
- **Deletion--contraction conditioning, `h-CNC`, and Feder--Mihail negative association**:
- `Graph.spanningTreeSets_deleteEdges`, `Graph.mem_spanningTreeSets_contractEdges_iff`, `Graph.mem_spanningTreeSets_deleteEdges_contractEdges_iff`, `Graph.cond_uniformSpanningTree_map_sdiff`, `Graph.covariance_uniformSpanningTree_eq`, `Graph.covariance_cond_uniformSpanningTree_nonpos`, `SimpleGraph.covariance_cond_uniformSpanningTree_nonpos`, `Graph.isNegAssociated_edgeIndicator_uniformSpanningTree`, `SimpleGraph.isNegAssociated_edgeIndicator_uniformSpanningTree`.
- **Nontrivial and negative witnesses**:
- `Graph.uniformSpanningTree_banana_witness`, `SimpleGraph.uniformSpanningTree_top_fin_three_witness`, `SimpleGraph.uniformSpanningTree_bot_fin_two_eq_zero`.

**Sources**: [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Feder & Mihail 1992](https://doi.org/10.1145/129712.129716), *Balanced matroids*; [Joag-Dev & Proschan 1983](https://doi.org/10.1214/aos/1176346079), *Negative Association of Random Variables with Applications*; [Burton & Pemantle 1993](https://doi.org/10.1214/aop/1176989121), *Local Characteristics, Entropy and Limit Theorems for Spanning Trees and Domino Tilings Via Transfer-Impedances*; [Pemantle 2000](https://doi.org/10.1063/1.533200), *Towards a theory of negative dependence*


### Kirchhoff's Matrix--Tree Theorem and Spanning-Tree Negative Correlation

`PaperLib.Combinatorics.ElectricalNetwork.SpanningTrees` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/SpanningTrees.lean) · 44 public theorems · 12 definitions · 1,474 lines

Flags: 2 formalization caveats

Spanning-tree edge sets, deletion--contraction bijections, weighted multigraph Laplacians, Kirchhoff's weighted matrix--tree theorem, Kirchhoff's resistance--probability identity, Rayleigh's negative-correlation equivalence for uniform spanning trees, and unconditional negative correlation of distinct edges in uniform spanning trees of finite connected multigraphs (`Graph α β`).

**Main declarations**

- `Graph.spanningTreeSets`, `Graph.spanningTreeCount`, `Graph.spanningTreeProb`, `Graph.spanningTreeJointProb`: spanning-tree sets, counts, and uniform edge-inclusion probabilities on `Graph α β`.
- `Graph.contractProj_mem_vertexSet`, `Graph.contractEdges_connected_iff`, `Graph.spanningTreeSets_deleteEdges_singleton`, `Graph.spanningTreeSets_deleteEdges_of_isLoopAt`, `Graph.spanningTreeSets_contractEdges_of_isLoopAt`, `Graph.mem_spanningTreeSets_contractEdges_singleton_iff`, `Graph.spanningTreeCount_eq_delete_add_contract`, `Graph.spanningTreeProb_eq_div_contract`: contraction projections, deletion--contraction bijections, and counting recurrences.
- `Graph.weightedLaplacian`, `Graph.reducedLaplacian`, `Graph.det_reducedLaplacian_eq_finsum_finprod`, `Graph.det_reducedLaplacian_one`: weighted and unweighted Kirchhoff matrix--tree theorem over any commutative ring.
- `Graph.resistorNetwork`, `Graph.effectiveResistance`, `Graph.effectiveResistance_eq_spanningTreeProb`, `Graph.effectiveResistance_le_deleteEdges`, `Graph.effectiveResistance_contractEdges_le`: multigraph resistor networks, Kirchhoff's resistance--probability identity, and deletion / contraction Rayleigh monotonicity.
- `Graph.spanningTree_negative_correlation_iff`, `Graph.spanningTree_negative_correlation`: Rayleigh's negative-correlation equivalence and negative correlation of edges in uniform spanning trees.
- `Graph.exists_nontrivial_spanningTreeSets_and_not`, `Graph.spanningTree_strict_negative_correlation_banana`: nontrivial positive, negative, and strict-separation witnesses on the 2-edge digon.

**Sources**: [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Biggs 1974](https://doi.org/10.1017/cbo9780511608704), *Algebraic Graph Theory*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Burton & Pemantle 1993](https://doi.org/10.1214/aop/1176989121), *Local Characteristics, Entropy and Limit Theorems for Spanning Trees and Domino Tilings Via Transfer-Impedances*; [Pemantle 1991](https://doi.org/10.1214/aop/1176990223), *Choosing a Spanning Tree for the Integer Lattice Uniformly*; [Wilson 1996](https://doi.org/10.1145/237814.237880), *Generating random spanning trees more quickly than the cover time*


### Directed Incidence Matrices, Susceptance Laplacians, and PTDFs

`PaperLib.Combinatorics.ElectricalNetwork.SusceptancePTDF` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/SusceptancePTDF.lean) · 69 public theorems · 8 definitions · 757 lines

Flags: 1 formalization caveat

Matrix-level theory for finite directed electrical and flow networks with vertex set `V` and edge set `E` (`fromNode toNode : E → V`), developing directed edge--vertex incidence matrices, endpoint-averaging matrices, unit-assignment matrices and zonal aggregation, branch and bus susceptance matrices, slack-bus Laplacian reduction, zero-padded inverse lifting, and Power Transfer Distribution Factor (PTDF) recovery and injection-sensitivity derivatives.

**Main declarations**

- `ElectricalNetwork.directedIncidenceMatrix`, `ElectricalNetwork.endpointAvgMatrix`, `ElectricalNetwork.assignmentMatrix`: directed edge--vertex incidence, endpoint-averaging, and unit-assignment matrices with conservation, transpose pairing, and zonal aggregation identities.
- `ElectricalNetwork.lineSusceptanceMatrix`, `ElectricalNetwork.busSusceptanceMatrix`, `ElectricalNetwork.busSusceptanceMatrix_eq_incidence_mul`, `ElectricalNetwork.isSymm_busSusceptanceMatrix`, `ElectricalNetwork.dotProduct_busSusceptanceMatrix_mulVec`: branch susceptance matrix, symmetric bus susceptance Laplacian, shift invariance, total balance, and quadratic energy identity.
- `ElectricalNetwork.slackReducedMatrix`, `ElectricalNetwork.slackLiftMatrix`, `ElectricalNetwork.slackReducedPTDF`, `ElectricalNetwork.busSusceptanceMatrix_mulVec_slackLift_eq`, `ElectricalNetwork.slackLiftMatrix_inv_mulVec_busSusceptanceMatrix`, `ElectricalNetwork.slackReducedPTDF_mulVec_busSusceptanceMatrix`, `ElectricalNetwork.slackReducedPTDF_mulVec_eq_of_sum_eq_zero`, `ElectricalNetwork.slackReducedPTDF_bilateral_eq`, `ElectricalNetwork.ptdf_mulVec_add_single`, `ElectricalNetwork.hasDerivAt_ptdf_mulVec_add_single`, `ElectricalNetwork.ptdf_mulVec_add_bilateral`, `ElectricalNetwork.hasDerivAt_ptdf_mulVec_add_bilateral`: slack-bus reduction, zero-padded inverse lift, exact DC flow recovery, slack-bus invariance, and sensitivity derivatives.
- Concrete nontrivial witnesses on the two-bus single-line network and the three-bus triangle network (`ElectricalNetwork.twoBus_slackReducedPTDF_witness`, `ElectricalNetwork.triangle_slackReducedPTDF_witness`).

**Sources**: [Taylor 2015](https://doi.org/10.1017/cbo9781139924672), *Convex Optimization of Power Systems*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Meyer 2000](https://doi.org/10.1137/1.9780898719512), *Matrix Analysis and Applied Linear Algebra*; [Ronellenfitsch, Timme & Witthaut 2016](https://doi.org/10.1109/tpwrs.2016.2589464), *A Dual Method for Computing Power Transfer Distribution Factors*; [Dörfler & Bullo 2013](https://doi.org/10.1109/tcsi.2012.2215780), *Kron Reduction of Graphs With Applications to Electrical Networks*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*


### Kirchhoff--Symanzik Polynomials and Mass--Momentum Spanning Subgraphs

`PaperLib.Combinatorics.ElectricalNetwork.Symanzik` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/Symanzik.lean) · 42 public theorems · 13 definitions · 1,457 lines

Flags: 2 formalization caveats

First Betti number (loop number) of multigraphs with submodular/supermodular restriction law, spanning 2-forests and momentum-conservation cut squares, the first and second Kirchhoff--Symanzik polynomials `Ψ_G` and `Φ_G` in `MvPolynomial E(G) ℝ`, their reduced-Laplacian determinant and trace representations, and the equivalence between vanishing of `Φ_{G/γ}` and the combinatorial mass--momentum spanning condition under non-exceptional Euclidean kinematics.

**Main declarations**

- `Graph.firstBetti`, `Graph.firstBetti_eq_cyclomaticNumber`, `Graph.firstBetti_eq_card_sdiff_spanningTree`, `Graph.firstBetti_restrict`, `Graph.firstBetti_restrict_supermod`: first Betti number (loop number), co-tree cardinality formula, subgraph restriction formula, and supermodularity on `Finset E(G)`.
- `Graph.spanningTwoForestSets`, `Graph.mem_spanningTwoForestSets_iff_exists_spanningTree`, `Graph.twoForestMomentumSq`, `Graph.twoForestMomentumSq_eq_sum_of_mem_component`: spanning 2-forests, spanning-tree edge-removal characterization, and component-independent squared momentum transfer.
- `Graph.coEdgeFinset`, `Graph.symanzikPsi`, `Graph.symanzikPhi`, `Graph.isHomogeneous_symanzikPsi`, `Graph.isHomogeneous_symanzikPhi`, `Graph.coeff_symanzikPsi_nonneg`, `Graph.symanzikPsi_eval_pos`, `Graph.symanzikPsi_ne_zero`, `Graph.coeff_symanzikPhi_nonneg`, `Graph.symanzikPhi_eval_nonneg`, `Graph.symanzikPhi_eval_pos`, `Graph.symanzikPhi_ne_zero`: first and second Kirchhoff--Symanzik polynomials, homogeneity, coefficient nonnegativity, and positivity/non-vanishing.
- `Graph.extendInv`, `Graph.eval_symanzikPsi_eq_mul_det_reducedLaplacian`, `Graph.det_reducedLaplacian_extendInv_pos`, `Graph.eval_symanzikPhi_eq_mul_inner_inv_reducedLaplacian`, `Graph.eval_symanzikPhi_eq_mul_trace_inv_reducedLaplacian`: reduced-Laplacian determinant and trace formulas for `Ψ_G` and `Φ_G`.
- `Graph.IsMassMomentumSpanning`, `Graph.IsNonExceptionalMomenta`, `Graph.contractMomenta`, `Graph.contractMasses`, `Graph.sum_contractMomenta`, `Graph.symanzikPhi_contractEdges_eq_zero_iff_isMassMomentumSpanning`: mass--momentum spanning subgraphs and contraction vanishing equivalence.
- `Graph.banana_symanzik_witness`: nontrivial witness on the 2-edge banana graph verifying `Ψ_G`, `Φ_G`, and the reduced-Laplacian determinant and trace identities.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Biggs 1974](https://doi.org/10.1017/cbo9780511608704), *Algebraic Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bogner & Weinzierl 2010](https://doi.org/10.1142/s0217751x10049438), *Feynman Graph Polynomials*; [Bogner & Weinzierl 2009](https://doi.org/10.1063/1.3106041), *Periods and Feynman integrals*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*


### Newton Polytopes of Kirchhoff--Symanzik Polynomials as Generalized Permutahedra

`PaperLib.Combinatorics.ElectricalNetwork.SymanzikPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/SymanzikPolytope.lean) · 23 public theorems · 3 definitions · 1,242 lines

Facet presentations and generalized-permutahedron structure for the Euclidean Newton polytopes `WithLp.toLp 2 '' G.symanzikPsi.newtonPolytope` and `WithLp.toLp 2 '' (G.symanzikPhi p m).newtonPolytope` of the first and second Kirchhoff--Symanzik polynomials `Ψ_G` and `Φ_G` of a finite connected multigraph `G`:

- **Supermodular subgraph functions (`Graph.zPsi`, `Graph.zPhi`)**: `zPsi G γ = ℓ(G ↾ γ)` and `zPhi G p m γ = ℓ(G ↾ γ) + δ_{m.m.}(γ)` on `Finset E(G)`, their boundary values at `∅` and `Finset.univ`, and unconditional supermodularity `Graph.isSupermodular_zPsi` and `Graph.isSupermodular_zPhi` on finite multigraphs (proved via forest-extension uncrossing and path uniqueness in forests).
- **Facet presentation for `Ψ_G`**: exact exponent-support characterization `Graph.mem_image_toLp_exponentSupport_symanzikPsi_iff`, Kruskal greedy-vertex identification `Graph.greedyVertex_zPsi_eq_indicatorVec`, exact polytope equality `Graph.newtonPolytope_symanzikPsi_eq_basePolyhedron`, and `Graph.isGeneralizedPermutahedron_newtonPolytope_symanzikPsi`.
- **Facet presentation for `Φ_G`**: exact exponent-support characterization `Graph.mem_image_toLp_exponentSupport_symanzikPhi_iff`, extended-Kruskal greedy-vertex membership `Graph.greedyVertex_zPhi_mem_exponentSupport`, exact polytope equality `Graph.newtonPolytope_symanzikPhi_eq_basePolyhedron`, and `Graph.isGeneralizedPermutahedron_newtonPolytope_symanzikPhi` under Euclidean non-exceptional kinematics with at least one nonzero mass or nonzero incoming momentum.
- **Concrete witness and sharpness disproofs**: explicit realization on the 2-edge massive banana graph (`Graph.banana_symanzikPolytope_witness`) together with counterexamples showing that both connectedness of `G` and non-triviality of the kinematics `(∃ e, m e ≠ 0) ∨ (∃ v, p v ≠ 0)` are indispensable.

**Main declarations**

- `Graph.zPsi`, `Graph.zPsi_def`, `Graph.zPsi_empty`, `Graph.zPsi_univ`, `Graph.zPsi_eq_card_sub_rk`, `Graph.isSupermodular_zPsi`.
- `Graph.zPhi`, `Graph.zPhi_def`, `Graph.IsMassMomentumSpanning.mono`, `Graph.not_isMassMomentumSpanning_empty`, `Graph.isMassMomentumSpanning_edgeSet`, `Graph.zPhi_empty`, `Graph.zPhi_univ`, `Graph.isSupermodular_zPhi`.
- `Graph.mem_image_toLp_exponentSupport_symanzikPsi_iff`, `Graph.greedyVertex_zPsi_eq_indicatorVec`, `Graph.newtonPolytope_symanzikPsi_eq_basePolyhedron`, `Graph.isGeneralizedPermutahedron_newtonPolytope_symanzikPsi`.
- `Graph.mem_image_toLp_exponentSupport_symanzikPhi_iff`, `Graph.greedyVertex_zPhi_mem_exponentSupport`, `Graph.newtonPolytope_symanzikPhi_eq_basePolyhedron`, `Graph.isGeneralizedPermutahedron_newtonPolytope_symanzikPhi`.
- `Graph.banana_symanzikPolytope_witness`, `Graph.symanzikPhi_zero_kinematics_counterexample`, `Graph.symanzikPsi_disconnected_counterexample`.

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bogner & Weinzierl 2010](https://doi.org/10.1142/s0217751x10049438), *Feynman Graph Polynomials*; [Arkani-Hamed, Hillman & Mizera 2022](https://doi.org/10.1103/physrevd.105.125013), *Feynman polytopes and the tropical geometry of UV and IR divergences*; [Hohlweg, Lange & Thomas 2010](https://doi.org/10.1016/j.aim.2010.07.005), *Permutahedra and generalized associahedra*


### The Transfer-Current Theorem and Determinantal Negative Dependence for WUSTs

`PaperLib.Combinatorics.ElectricalNetwork.TransferCurrent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/TransferCurrent.lean) · 39 public theorems · 10 definitions · 1,426 lines

Flags: 3 formalization caveats

The Burton--Pemantle transfer-current theorem for weighted uniform spanning trees (WUSTs) on finite connected simple graphs `G : SimpleGraph V` with positive edge weights `w : Sym2 V → ℝ`, connecting `SimpleGraph.wustEdgeProb` from `PaperLib.Probability.RandomWalk.SpanningTreeLaw.Kirchhoff`, the Moore--Penrose effective resistance `ElectricalNetwork.ResistorNetwork.mpEffectiveResistance` from `PaperLib.Combinatorics.ElectricalNetwork.MatrixResistance`, and edge-indicator covariance domination in the Loewner order.

**Main declarations**

- `SimpleGraph.resistorNetworkOfWeight`, `SimpleGraph.laplacianMatrix_resistorNetworkOfWeight_eq_weightedLapMatrix`: canonical `ElectricalNetwork.ResistorNetwork V` induced by `(G, w)` whose matrix Laplacian coincides with `G.weightedLapMatrix w`.
- `SimpleGraph.edgeSrc`, `SimpleGraph.edgeDst`: deterministic orientation of unordered edges `e ∈ G.edgeFinset` (from `(Quot.out e).1` to `(Quot.out e).2`).
- `SimpleGraph.slackEdgeIncidence`, `SimpleGraph.groundedLapMatrix_eq_incidence_mul`: reduced directed edge--vertex incidence matrix `B_red` relative to root `r : V` and normal-form factorization `L_red = B_red * diagonal w * B_redᵀ`.
- `SimpleGraph.transferCurrentMatrix`, `SimpleGraph.isHermitian_transferCurrentMatrix`, `SimpleGraph.posSemidef_transferCurrentMatrix`: the transfer-current kernel `M = diag(√w) * B_redᵀ * L_red⁻¹ * B_red * diag(√w)` and its symmetry and positive semidefiniteness.
- `SimpleGraph.transferCurrentMatrix_apply`, `SimpleGraph.transferCurrentMatrix_eq_pseudoInverse_pairing`: entrywise expression `M_{e,f} = √(w_e w_f) * δ_eᵀ L_N⁺ δ_f` in terms of the full Laplacian's Moore--Penrose pseudoinverse.
- `SimpleGraph.wustEdgeProb_eq_mul_mpEffectiveResistance`, `SimpleGraph.transferCurrentMatrix_diag_eq_wustEdgeProb`: Kirchhoff--Foster identification `M_{e,e} = ℙ(e ∈ T) = w_e R_eff(e)`.
- `SimpleGraph.wustPairProb`, `SimpleGraph.wustPairProb_eq_det`, `SimpleGraph.wustCovMatrix`, `SimpleGraph.wustCovMatrix_eq_diagonal_sub_hadamard`, `SimpleGraph.wustCovMatrix_le_diagonal`: exact determinantal pair correlation `ℙ(e, f ∈ T) = M_{e,e} M_{f,f} - M_{e,f}^2` for `e ≠ f`, covariance identity `Cov(X) = diag(p) - M ⊙ M`, and Loewner covariance domination `Cov(X) ≤ diag(p)`.

**Sources**: [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Burton & Pemantle 1993](https://doi.org/10.1214/aop/1176989121), *Local Characteristics, Entropy and Limit Theorems for Spanning Trees and Domino Tilings Via Transfer-Impedances*; [Lyons 2003](https://doi.org/10.1007/s10240-003-0016-0), *Determinantal probability measures*; [Pemantle 1991](https://doi.org/10.1214/aop/1176990223), *Choosing a Spanning Tree for the Integer Lattice Uniformly*


### Discrete Maximum Principle, Voltage Oscillation Bounds, Resistance Metric, and Eigenbases

`PaperLib.Combinatorics.ElectricalNetwork.VoltageBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/VoltageBounds.lean) · 22 public theorems · 0 definitions · 1,002 lines

Componentwise maximum principles for equilibrium potentials, total-variation voltage oscillation bounds for balanced current injections, effective-resistance triangle inequalities and shortest-path distance upper bounds, and orthonormal-eigenbasis formulas for Hermitian pseudoinverses and Moore–Penrose effective resistances.

**Main declarations**

- **Discrete maximum principle on reachable components**: `ElectricalNetwork.ResistorNetwork.IsUnitPotential.neg`, `ElectricalNetwork.ResistorNetwork.IsUnitPotential.le_of_reachable`, `ElectricalNetwork.ResistorNetwork.IsUnitPotential.le_and_ge_of_reachable`, `ElectricalNetwork.ResistorNetwork.IsUnitPotential.le_and_ge_of_connected`.
- **Voltage oscillation bound**: `ElectricalNetwork.ResistorNetwork.abs_hermitianPseudoInverse_mulVec_sub_le`, `ElectricalNetwork.ResistorNetwork.abs_sub_le_of_netCurrent_eq`.
- **Resistance metric triangle inequalities and graph distance upper bounds**: `ElectricalNetwork.ResistorNetwork.effectiveResistance_triangle`, `ElectricalNetwork.ResistorNetwork.mpEffectiveResistance_triangle`, `ElectricalNetwork.ResistorNetwork.mpEffectiveResistance_sqrt_triangle`, `SimpleGraph.effectiveResistance_adj_le`, `SimpleGraph.effectiveResistance_adj_le_of_pos`, `SimpleGraph.effectiveResistance_le_walk_length`, `SimpleGraph.effectiveResistance_le_dist`, `SimpleGraph.effectiveResistance_le_mul_dist`.
- **Orthonormal eigenbasis pseudoinverse and resistance diagonalization**: `Matrix.IsHermitian.hermitianPseudoInverse_eq_of_orthonormalBasis`, `Matrix.IsHermitian.hermitianPseudoInverse_mulVec_eq_of_orthonormalBasis`, `Matrix.IsHermitian.dotProduct_hermitianPseudoInverse_mulVec_eq_of_orthonormalBasis`, `ElectricalNetwork.ResistorNetwork.mpEffectiveResistance_eq_of_orthonormalBasis`, `ElectricalNetwork.ResistorNetwork.effectiveResistance_eq_of_orthonormalBasis`.
- **Nontrivial witnesses**: `ElectricalNetwork.exists_voltage_bound_path_fin_three_witness`, `ElectricalNetwork.exists_effectiveResistance_triangle_fin_three_witness`, `ElectricalNetwork.exists_orthonormalBasis_mpEffectiveResistance_fin_two_witness`.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Klein & Randić 1993](https://doi.org/10.1007/bf01164627), *Resistance distance*; [Tetali 1991](https://doi.org/10.1007/bf01046996), *Random walks and the effective resistance of networks*; [Ghosh, Boyd & Saberi 2008](https://doi.org/10.1137/050645452), *Minimizing Effective Resistance of a Graph*


### Five-Edge Wheatstone Bridge Impedance and Subnetwork Substitution

`PaperLib.Combinatorics.ElectricalNetwork.WheatstoneBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ElectricalNetwork/WheatstoneBridge.lean) · 15 public theorems · 5 definitions · 503 lines

Exact two-terminal linear impedance of the five-edge Wheatstone bridge over an arbitrary field `K`, the unbalanced special Wheatstone impedance-multiplier bridge realizing `(zb / r₀) ^ 2 * zL` (for `r₀ ≠ 0` and `(2 : K) ≠ 0`), and simultaneous five-arm subnetwork substitution into the Wheatstone bridge topology.

**Main declarations**

- `ElectricalNetwork.ImpedanceNetwork.wheatstoneNum`, `ImpedanceNetwork.wheatstoneDenom`, `ImpedanceNetwork.wheatstoneBridge`, `ImpedanceNetwork.linearImpedance_wheatstoneBridge`, `ImpedanceNetwork.linearImpedance_specialWheatstoneBridge`: five-edge Wheatstone bridge impedance formula and special `(zb / r₀) ^ 2 * zL` multiplier identity.
- `ElectricalNetwork.ImpedanceNetwork.WheatstoneInt`, `ImpedanceNetwork.instDecidableEqWheatstoneInt`, `ImpedanceNetwork.instFiniteWheatstoneInt`, `ImpedanceNetwork.wheatstoneSubst`, `ImpedanceNetwork.wheatstoneSubst_src`, `ImpedanceNetwork.wheatstoneSubst_dst`, `ImpedanceNetwork.wheatstoneSubst_imp`, `ImpedanceNetwork.LinearImpedance.wheatstoneSubst`: five-arm subnetwork substitution into the Wheatstone bridge and preservation of linear impedance.

**Sources**: [Doyle & Snell 1984](https://doi.org/10.5948/upo9781614440222), *Random Walks and Electric Networks*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Curtis & Morrow 2000](https://doi.org/10.1142/4306), *Inverse Problems for Electrical Networks*; [Ekelöf 2001](https://doi.org/10.1049/esej:20010106), *The genesis of the Wheatstone bridge*; [Fialkow & Gerst 1955](https://doi.org/10.1002/sapm1955341160), *Impedance Synthesis without Minimization*; [Tetali 1991](https://doi.org/10.1007/bf01046996), *Random walks and the effective resistance of networks*


