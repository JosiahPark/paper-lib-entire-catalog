# Spectral Graph — DistanceMatrix – LaplacianIntegral

Area `PaperLib.Combinatorics.SpectralGraph` of DeepMind's PaperLib: 310 modules, 11,703 public theorems, 1,828 definitions. This file is part 2 of 7 (76 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DistanceMatrix/Basic` | 69 | Transmission Regularity, the Wiener Index, Distance Spheres, and Product Transmissions |
| `DistanceMatrix/Proximity` | 39 | Graph Proximity, Minimum Transmission, Distance Eigenvalues, and Distance Charpoly |
| `DistanceMatrix/SpectralRadius` | 32 | Distance Spectral Radius and Extremal Graph Transmissions |
| `DistanceSpectrum` | 26 | Distance Spectral Radius, Perron Vector, and Equitable Partitions |
| `EdgeDerivative` | 36 | Directional Edge Derivatives of the Normalized Graph Laplacian |
| `EdgeExpander` | 20 | Regular Edge Expanders of Arbitrary Order and Vertex-to-Set Exit Distances |
| `EdgeLaplacian` | 46 | Oriented Incidence Matrix, Vertex Laplacian, and Edge Laplacian |
| `EdgeSigning` | 74 | Edge Signings, Signed Adjacency Spectra, Switching Equivalence, and Signing Conjectures |
| `EigenvectorTransfer` | 19 | Single-Vertex Eigenvector Edge Transfer and Subgraph Spectral Monotonicity |
| `EquitableQuotient` | 31 | Equitable Graph Partitions, Quotient Spectral Reduction, and `2 × 2` Spectra |
| `EstradaIndex` | 40 | Matrix Exponential Traces and the Graph Estrada Index |
| `ExpanderFamily` | 5 | Explicit Constant-Degree Spectral Expander Families |
| `ExpanderMixing` | 34 | Expander Mixing Lemma, Nontrivial Spectral Bound, and Conductance Bounds |
| `ExpanderRouting/BalancedFlow` | 4 | Short-Path Balanced Integral Flows on Edge Expanders |
| `ExpanderRouting/LazyWalkBridge` | 10 | Lazy Random-Walk Bridges and Bundle-LLL Path Selection on Edge Expanders |
| `ExpanderRouting/RandomWalkRouting` | 1 | Random-Walk Sparse-Demand Expander Routing |
| `ExpanderRouting/WellSpreadSubset` | 2 | Probabilistic Alteration for Well-Spread Terminal Subsets on Expanders |
| `ExpanderToolkit/InterlacingAlonBoppana` | 26 | Haemers Quotient Interlacing, Cvetković Inertia Bound, and Alon--Boppana Theorem |
| `ExpanderToolkit/MixingHoffmanTanner` | 35 | Expander Mixing Lemma, Bilu--Linial Converse, Hoffman Ratio Bound, Tanner Expansion, and Diameter |
| `ExtremalConjectures` | 18 | Canonical Spectral Extremal Conjectures for Clique-Free and Odd-Cycle-Forbidding Graphs |
| `ExtremalSpread` | 1 | Structural Characterization of Maximum-Spread Graphs |
| `FourCycleTrace` | 40 | Closed Four-Walks, Degree Squares, and Spectral Four-Cycle Counting |
| `FourthMomentFourier` | 11 | Fourth-Moment Bounds and Discrete Fourier Selection on Cyclic Groups |
| `FractionalCapacity` | 32 | Fractional Strong Powers and Fractional Graph Capacity |
| `FractionalCapacityDegree` | 11 | Degree Lower Bounds for Fractional Graph Capacity |
| `FractionalCapacityUpper` | 13 | Shannon-Capacity Upper Bounds, Boundary Limits, and Connected-Graph Sandwich |
| `GabberGalil` | 13 | Gabber–Galil Spectral Gap and Iterated Permutation Operators |
| `GabberGalilExpander` | 83 | Explicit 8-Regular Gabber-Galil Expander Spectral Gap |
| `GainRepresentation` | 57 | Unitary Matrix Representations of Gain Graphs and `π`-Cospectrality |
| `GainSwitching` | 96 | Gain Graphs, Switching Isomorphisms, `G`-Cospectrality, and WQH Block Invariance |
| `GarlandLocalization` | 59 | Weighted Pure Simplicial Complexes and Garland's Local-to-Global Identities |
| `GeneralizedCospectral` | 96 | Walk Generating Series, Johnson–Newman Theorem, and Generalized Cospectrality |
| `GeneralizedJoinSpectrum` | 29 | Adjacency and Laplacian Spectra of Generalized Join Graphs (`SimpleGraph.subst`) |
| `GeneralizedLaplacian` | 45 | Generalized Laplacians, Ground-State Positivity, and Neighborhood-Union Eigenvalue Bounds |
| `GeneralizedTreeShift` | 47 | Generalized Tree Shift and the $\mathrm{GTS}_n$ Poset |
| `GodsilGutman` | 2 | Godsil–Gutman Expected Signed Characteristic Polynomial Identity |
| `GraphFilter` | 61 | Spectral Graph Filtering, Bi-Normalized Nonnegative Matrices, and Hadamard Power Contraction |
| `GroundedLaplacian/Bounds` | 8 | Complement-Degree Algebraic Connectivity Bounds and Spectral PSD Certificates |
| `GroundedLaplacian/Defs` | 36 | Grounded Graph Laplacians and Perron–Frobenius Fiedler Pairs |
| `GroundedLaplacian/Enclosure` | 9 | Collatz–Wielandt and Spectral-Gap Eigenvector Enclosure |
| `GroundedSpectrum/Basic` | 44 | Vertex-Grounded (Dirichlet) Graph Laplacians and Stubborn-Agent Operators |
| `GroundedSpectrum/CheegerInterlacing` | 17 | Edge-Isoperimetric Cheeger Inequality, Fiedler Vertex Deletion, and Regular Spectral Expanders |
| `GroundedSpectrum/EigenvalueBounds` | 23 | Smallest Eigenvalue, Perron–Frobenius Eigenvectors, and Cut-Ratio Sandwich Bounds |
| `GroundedSpectrum/EigenvectorPerturbation` | 14 | Eigenvector Uniformity Perturbation Bounds and Asymptotic Eigenvalue Tightness |
| `GroundedSpectrum/RandomRegular` | 6 | 1-Step Loop/Multi-Edge Switching and Uniform Random $d$-Regular Expansion |
| `GroundedSpectrum/RandomRegularFiber` | 13 | Uniform $d$-Regular Simple Graph Space and Bollobás Configuration-Model Fiber Bijection |
| `GroverSpectrum` | 33 | Grover Walk Spectral Mapping Theorem and Cosine Eigenvalue Decompositions |
| `GroverWalk` | 93 | Discrete-Time Grover Walks, Symmetric Adjacency Normalization, and Periodicity |
| `HammingSpectrum` | 66 | Adjacency Spectra, Eigenspace Decomposition, and Coordinate Slices of Hamming Graphs |
| `HashimotoMatrix` | 29 | Hashimoto Non-Backtracking Matrix, Bass's Determinant Identity, and Cycle Counting |
| `HeatKernel` | 64 | Graph Laplacian Spectral Projections, Continuous-Time Heat Kernel, and Normalized Diffusion |
| `HermitianPinching` | 14 | Hermitian Matrix Pinching and Second Inertia-Type Chromatic Bounds for Graph Powers |
| `HermitianSpectrum` | 121 | Hermitian-Adjacency Spectra, Eisenstein Integrality, and Abelian Mixed Cayley Digraphs |
| `HighGirthExpander` | 8 | High-Girth Bounded-Degree Edge Expanders and Ball Growth Bounds |
| `HoffmanRatio` | 11 | Hoffman's Ratio Bound and Strongly Regular Spectral Parameter Identities |
| `Hofmeister` | 47 | Hofmeister's Quadratic-Mean Degree Bound and Equality Characterization |
| `HypercubeLaplacian` | 25 | Neumann DCT-II Laplacian Spectrum of Path Graphs and Discrete Hypercubes |
| `HypercubeStateTransfer` | 9 | Continuous-Time Quantum Walks and Perfect State Transfer on Hypercube Graphs |
| `IharaBass` | 45 | The Ihara–Bass Determinant Formula and Spectral Containment |
| `IharaZeta` | 18 | Ihara–Selberg Zeta Function and Complex Euler Product |
| `ImproperBound` | 17 | Spectral Lower Bounds for Improper Graph Colorings |
| `IncidenceRank` | 86 | Incidence Matrix Rank, Block Replication, and Normalized Laplacian Bipartite Symmetry |
| `InducedInterlacing` | 12 | Induced Subgraph Cauchy Interlacing and Rayleigh Adjacency Eigenvalue Bounds |
| `IntegralCayley` | 56 | Integral Abelian Cayley Graphs (Bridges–Mena / Alperin–Peterson) |
| `InterlacingSigning` | 12 | Rank-One Decomposition and Marcus–Spielman–Srivastava Bipartite Signing |
| `IteratedLineGraph` | 28 | Spectra and Energy of Line Graphs and Iterated Line Graphs |
| `JohnsonSpectrum` | 51 | Adjacency Spectrum, Harmonic Eigenspaces, and Spectral Projections of Johnson Graphs |
| `JoinSpectrum` | 19 | Characteristic Polynomials of Complete Graph Joins and Rank-One Determinant Updates |
| `LaplacianCheeger` | 30 | Generalized Laplacians, Combinatorial Cheeger Bounds, and Laplacian Gram Spectra |
| `LaplacianComplement` | 17 | Kirchhoff Spanning-Tree Bridge, Trace Formulas, and Complement Laplacian Spectra |
| `LaplacianControl` | 20 | Graph-Laplacian Consensus Zero-Sum Decay, Kirchhoff Cofactor, and Time-Domain Output Gain |
| `LaplacianCospectrality` | 32 | Ascending Laplacian Eigenvalues and Laplacian Cospectrality |
| `LaplacianDegreeBounds` | 23 | Laplacian Degree Bounds, Quadratic Spectral Regularity, and Complete-Graph Spectral Squeeze |
| `LaplacianEnergyLike/LiuLiuBounds` | 10 | Second Laplacian Moment and Sharp Liu–Liu Bounds for `LEL(G)` |
| `LaplacianEnergyLike/Spectrum` | 25 | Combinatorial Laplacian Spectrum, Nuclear-Norm Identity, and Edge-Deletion Bounds |
| `LaplacianIntegral` | 38 | Laplacian Eigenvalue Multiplicity, Laplacian Integrality, and Cartesian-Product Primality |

### Transmission Regularity, the Wiener Index, Distance Spheres, and Product Transmissions

`PaperLib.Combinatorics.SpectralGraph.DistanceMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/DistanceMatrix/Basic.lean) · 69 public theorems · 2 definitions · 1,090 lines

This module develops foundational distance-matrix invariants and transmission computations for finite simple graphs (`SimpleGraph V`) under standard Lean axioms, building directly on `SimpleGraph.transmission` and `SimpleGraph.maxTransmission` from `PaperLib.Combinatorics.DistanceSpectrum.SignlessLaplacian`, `SimpleGraph.IsVertexTransitive` from `PaperLib.NumberTheory.PseudoCographsPolar.PseudoCograph`, and `SimpleGraph.sphereFinset` from `PaperLib.Combinatorics.SimpleGraph.ClusteringCoefficient`:

1. **Transmission regularity**: `PaperLib.SimpleGraph.IsTransmissionRegular`, `_def` / `@[grind =]` `_iff` / pairwise-equality characterizations, isomorphism invariance, vertex-transitivity implication, complete/edgeless/subsingleton/cycle regularity, and attainment of `SimpleGraph.maxTransmission`.
2. **Wiener index**: `PaperLib.SimpleGraph.distWienerIndex`, `PaperLib.SimpleGraph.two_mul_distWienerIndex_eq_sum_transmission`, `Sym2` and `powersetCard 2` decompositions, isomorphism invariance, empty/subsingleton/complete evaluations, strict positivity on nontrivial connected graphs, and the sharp bound `2 * distWienerIndex G ≤ Fintype.card V * G.maxTransmission` with equality iff `IsTransmissionRegular G`.
3. **Distance spheres**: connected `SimpleGraph.dist` membership and filter bridges for `SimpleGraph.sphereFinset`, isomorphism invariance (`PaperLib.SimpleGraph.Iso.card_sphereFinset`), vertex-transitive constancy, sphere nonemptiness along shortest walks, sphere partitions of `Finset.univ`, and sphere-cardinal decomposition of `SimpleGraph.transmission`.
4. **Cartesian product transmissions & standard families**: `PaperLib.SimpleGraph.dist_boxProd`, `PaperLib.SimpleGraph.transmission_boxProd`, `PaperLib.SimpleGraph.maxTransmission_boxProd`, `PaperLib.SimpleGraph.transmission_piBoxProd`, `PaperLib.SimpleGraph.maxTransmission_piBoxProd`, `PaperLib.SimpleGraph.transmission_boxPower`, `PaperLib.SimpleGraph.maxTransmission_boxPower`, and exact transmission and maximum transmission formulas for `pathGraph`, `cycleGraph` (including the real floor-ceil identity), `starGraph`, and `completeBipartiteGraph`.

**Main declarations**

- **Transmission regularity (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.IsTransmissionRegular`, `PaperLib.SimpleGraph.isTransmissionRegular_def`, `PaperLib.SimpleGraph.isTransmissionRegular_iff`, `PaperLib.SimpleGraph.isTransmissionRegular_iff_forall_eq`, `PaperLib.SimpleGraph.Iso.isTransmissionRegular_iff`, `PaperLib.SimpleGraph.IsVertexTransitive.isTransmissionRegular`, `PaperLib.SimpleGraph.isTransmissionRegular_bot`, `PaperLib.SimpleGraph.isTransmissionRegular_of_subsingleton`, `PaperLib.SimpleGraph.isTransmissionRegular_top`, `PaperLib.SimpleGraph.isTransmissionRegular_cycleGraph`, `PaperLib.SimpleGraph.IsTransmissionRegular.transmission_eq_maxTransmission`, `PaperLib.SimpleGraph.Connected.transmission_eq_maxTransmission_of_isTransmissionRegular`.
- **Wiener index (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.distWienerIndex`, `PaperLib.SimpleGraph.distWienerIndex_def`, `PaperLib.SimpleGraph.two_mul_distWienerIndex_eq_sum_transmission`, `PaperLib.SimpleGraph.distWienerIndex_eq_sum_sym2`, `PaperLib.SimpleGraph.distWienerIndex_eq_sum_powersetCard_two`, `PaperLib.SimpleGraph.Iso.distWienerIndex_eq`, `PaperLib.SimpleGraph.distWienerIndex_bot`, `PaperLib.SimpleGraph.distWienerIndex_of_subsingleton`, `PaperLib.SimpleGraph.distWienerIndex_top`, `PaperLib.SimpleGraph.Connected.distWienerIndex_pos`, `PaperLib.SimpleGraph.two_mul_distWienerIndex_le_card_mul_maxTransmission`, `PaperLib.SimpleGraph.two_mul_distWienerIndex_eq_card_mul_maxTransmission_iff`.
- **Distance spheres (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.Reachable.mem_sphereFinset_iff`, `PaperLib.SimpleGraph.Connected.mem_sphereFinset_iff`, `PaperLib.SimpleGraph.Connected.sphereFinset_eq_filter_dist`, `PaperLib.SimpleGraph.Iso.mem_sphereFinset_iff`, `PaperLib.SimpleGraph.Iso.sphereFinset_map`, `PaperLib.SimpleGraph.Iso.card_sphereFinset`, `PaperLib.SimpleGraph.IsVertexTransitive.card_sphereFinset_eq`, `PaperLib.SimpleGraph.dist_lt_card_of_reachable`, `PaperLib.SimpleGraph.Connected.nonempty_sphereFinset_of_le_dist`, `PaperLib.SimpleGraph.Connected.biUnion_sphereFinset_range_eq_univ`, `PaperLib.SimpleGraph.Connected.biUnion_sphereFinset_Icc_eq_erase`, `PaperLib.SimpleGraph.Connected.sum_sphereFinset_Icc`, `PaperLib.SimpleGraph.sum_card_mul_sphereFinset_eq_transmission`, `PaperLib.SimpleGraph.Connected.sum_card_mul_sphereFinset_Icc_eq_transmission`, `PaperLib.SimpleGraph.Connected.sum_card_mul_sphereFinset_range_eq_transmission`.
- **Cartesian products & standard families (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.dist_boxProd_of_reachable`, `PaperLib.SimpleGraph.dist_boxProd`, `PaperLib.SimpleGraph.transmission_boxProd`, `PaperLib.SimpleGraph.maxTransmission_boxProd`, `PaperLib.SimpleGraph.isTransmissionRegular_boxProd`, `PaperLib.SimpleGraph.transmission_piBoxProd`, `PaperLib.SimpleGraph.maxTransmission_piBoxProd`, `PaperLib.SimpleGraph.transmission_boxPower`, `PaperLib.SimpleGraph.maxTransmission_boxPower`, `PaperLib.SimpleGraph.transmission_pathGraph`, `PaperLib.SimpleGraph.transmission_pathGraph_zero`, `PaperLib.SimpleGraph.transmission_pathGraph_last`, `PaperLib.SimpleGraph.transmission_pathGraph_le`, `PaperLib.SimpleGraph.maxTransmission_pathGraph`, `PaperLib.SimpleGraph.coe_maxTransmission_pathGraph`, `PaperLib.SimpleGraph.transmission_cycleGraph`, `PaperLib.SimpleGraph.maxTransmission_cycleGraph`, `PaperLib.SimpleGraph.natDiv_two_mul_add_one_div_two_real`, `PaperLib.SimpleGraph.coe_maxTransmission_cycleGraph`, `PaperLib.SimpleGraph.transmission_starGraph_center`, `PaperLib.SimpleGraph.transmission_starGraph_ne_center`, `PaperLib.SimpleGraph.maxTransmission_starGraph`, `PaperLib.SimpleGraph.completeBipartiteGraph_transmission_inl`, `PaperLib.SimpleGraph.completeBipartiteGraph_transmission_inr`, `PaperLib.SimpleGraph.maxTransmission_completeBipartiteGraph_eq_max`, `PaperLib.SimpleGraph.maxTransmission_completeBipartiteGraph`.
- **Concrete `[Nontrivial]` witnesses (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.isTransmissionRegular_top_fin_three`, `PaperLib.SimpleGraph.not_isTransmissionRegular_pathGraph_three`, `PaperLib.SimpleGraph.distWienerIndex_top_fin_three`, `PaperLib.SimpleGraph.two_mul_distWienerIndex_eq_card_mul_maxTransmission_top_fin_three`, `PaperLib.SimpleGraph.distWienerIndex_pathGraph_three`, `PaperLib.SimpleGraph.two_mul_distWienerIndex_lt_card_mul_maxTransmission_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Distance-sphere cardinality formulas, transmission regularity of vertex-transitive graphs, Wiener index identities, and Cartesian product transmission formulas. (69 declarations; Wiener 1947; Dobrynin, Entringer & Gutman 2001; Cáceres, Hernando, Mora et al. 2007)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Cáceres, Hernando, Mora et al. 2007](https://doi.org/10.1137/050641867), *On the Metric Dimension of Cartesian Products of Graphs*


### Graph Proximity, Minimum Transmission, Distance Eigenvalues, and Distance Charpoly

`PaperLib.Combinatorics.SpectralGraph.DistanceMatrix.Proximity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/DistanceMatrix/Proximity.lean) · 39 public theorems · 4 definitions · 464 lines

Flags: 2 formalization caveats

This module develops minimum vertex transmission (`PaperLib.SimpleGraph.minTransmission`), graph proximity (`PaperLib.SimpleGraph.proximity`), the antitone real distance spectrum (`PaperLib.SimpleGraph.distEigenvalues`), and the signed distance characteristic polynomial (`PaperLib.SimpleGraph.signedDistCharpoly`) for finite simple graphs on top of `SimpleGraph.distanceMatrix`, `SimpleGraph.transmission`, and `PaperLib.SimpleGraph.distSpectralRadius`.

**Main declarations**

- **Minimum transmission (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.minTransmission`, `PaperLib.SimpleGraph.minTransmission_def`, `PaperLib.SimpleGraph.minTransmission_of_isEmpty`, `PaperLib.SimpleGraph.minTransmission_eq_inf'`, `PaperLib.SimpleGraph.minTransmission_bot`, `PaperLib.SimpleGraph.minTransmission_top`, `PaperLib.SimpleGraph.minTransmission_eq_zero_of_subsingleton`, `PaperLib.SimpleGraph.minTransmission_le_transmission`, `PaperLib.SimpleGraph.exists_transmission_eq_minTransmission`, `PaperLib.SimpleGraph.minTransmission_le_maxTransmission`, `PaperLib.SimpleGraph.Iso.minTransmission_eq`, `PaperLib.SimpleGraph.Connected.card_sub_one_le_minTransmission`, `PaperLib.SimpleGraph.Connected.minTransmission_pos`.
- **Graph proximity (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.proximity`, `PaperLib.SimpleGraph.proximity_def`, `PaperLib.SimpleGraph.proximity_of_card_le_one`, `PaperLib.SimpleGraph.proximity_nonneg`, `PaperLib.SimpleGraph.proximity_bot`, `PaperLib.SimpleGraph.proximity_top`, `PaperLib.SimpleGraph.Iso.proximity_eq`, `PaperLib.SimpleGraph.Connected.one_le_proximity`, `PaperLib.SimpleGraph.proximity_le_div_card_sub_one`.
- **Real distance spectrum (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.distEigenvalues`, `PaperLib.SimpleGraph.distEigenvalues_def`, `PaperLib.SimpleGraph.distEigenvalues_antitone`, `PaperLib.SimpleGraph.distEigenvalues_zero_eq_distSpectralRadius`, `PaperLib.SimpleGraph.roots_charpoly_distanceMatrix_real`, `PaperLib.SimpleGraph.charpoly_distanceMatrix_real_eq_prod`, `PaperLib.SimpleGraph.sum_distEigenvalues_eq_zero`, `PaperLib.SimpleGraph.Iso.distEigenvalues_eq`.
- **Signed distance characteristic polynomial (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.signedDistCharpoly`, `PaperLib.SimpleGraph.signedDistCharpoly_def`, `PaperLib.SimpleGraph.signedDistCharpoly_eq_neg_one_pow_mul_charpoly`, `PaperLib.SimpleGraph.charpoly_distanceMatrix_eq_neg_one_pow_mul_signedDistCharpoly`, `PaperLib.SimpleGraph.eval_signedDistCharpoly`, `PaperLib.SimpleGraph.eval_zero_signedDistCharpoly`, `PaperLib.SimpleGraph.Iso.charpoly_distanceMatrix_eq`, `PaperLib.SimpleGraph.Iso.signedDistCharpoly_eq`, `PaperLib.SimpleGraph.signedDistCharpoly_real_eq_prod`, `PaperLib.SimpleGraph.eval_charpoly_distanceMatrix_distEigenvalues`, `PaperLib.SimpleGraph.eval_signedDistCharpoly_distEigenvalues`, `PaperLib.SimpleGraph.natDegree_signedDistCharpoly`, `PaperLib.SimpleGraph.leadingCoeff_signedDistCharpoly`.

**Literature-linked results**

- *theorem, close match* — Bounds and isomorphism invariance for minimum transmission, proximity, distance eigenvalues, and signed distance characteristic polynomials. (39 declarations; Aouchiche & Hansen 2011; Aouchiche & Hansen 2010; Aouchiche & Hansen 2014)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Aouchiche & Hansen 2011](https://doi.org/10.1002/net.20450), *Proximity and remoteness in graphs: Results and conjectures*; [Aouchiche & Hansen 2010](https://doi.org/10.1016/j.camwa.2010.02.001), *Nordhaus-Gaddum relations for proximity and remoteness in graphs*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*


### Distance Spectral Radius and Extremal Graph Transmissions

`PaperLib.Combinatorics.SpectralGraph.DistanceMatrix.SpectralRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/DistanceMatrix/SpectralRadius.lean) · 32 public theorems · 1 definitions · 959 lines

This module develops the real distance spectral radius `PaperLib.SimpleGraph.distSpectralRadius` of finite simple graphs under standard Lean axioms via `Matrix.realSpectralRadius` applied to `SimpleGraph.distanceMatrix ℝ`, establishes its symmetric eigenvalue bridges, isomorphism invariance, Rayleigh bounds, complete-graph evaluation, connected irreducibility and Perron–Frobenius positivity, and the maximum row-sum characterization `PaperLib.SimpleGraph.distSpectralRadius G = G.maxTransmission` iff `PaperLib.SimpleGraph.IsTransmissionRegular G`. It also develops sharp upper and lower bounds on vertex transmissions and maximum transmissions of connected finite simple graphs and trees, characterizing the extremal families (`⊤`, `pathGraph`, and `starGraph`), together with concrete `[Nontrivial]` witnesses.

**Main declarations**

- **Distance spectral radius & Perron–Frobenius theory (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.distSpectralRadius`, `PaperLib.SimpleGraph.distSpectralRadius_def`, `PaperLib.SimpleGraph.distSpectralRadius_nonneg`, `PaperLib.SimpleGraph.distSpectralRadius_isEmpty`, `PaperLib.SimpleGraph.distSpectralRadius_bot`, `PaperLib.SimpleGraph.distSpectralRadius_of_subsingleton`, `PaperLib.SimpleGraph.distSpectralRadius_eq_maxEigenvalue`, `PaperLib.SimpleGraph.distSpectralRadius_eq_eigenvalues₀_zero`, `PaperLib.SimpleGraph.Iso.distSpectralRadius_eq`, `PaperLib.SimpleGraph.distSpectralRadius_dotProduct_mulVec_le`, `PaperLib.SimpleGraph.le_distSpectralRadius_of_dotProduct_mulVec`, `PaperLib.SimpleGraph.distSpectralRadius_top`, `PaperLib.SimpleGraph.Connected.isIrreducible_distanceMatrix`, `PaperLib.SimpleGraph.Connected.exists_pos_unit_eigenvector_distSpectralRadius`, `PaperLib.SimpleGraph.Connected.distSpectralRadius_pos`, `PaperLib.SimpleGraph.distSpectralRadius_le_maxTransmission`, `PaperLib.SimpleGraph.Connected.distSpectralRadius_eq_maxTransmission_iff`.
- **Extremal transmissions of connected finite simple graphs (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.Connected.card_sub_one_le_transmission`, `PaperLib.SimpleGraph.Connected.card_sub_one_le_maxTransmission`, `PaperLib.SimpleGraph.Connected.maxTransmission_eq_card_sub_one_iff_eq_top`, `PaperLib.SimpleGraph.Connected.maxTransmission_eq_card_sub_one_iff_iso_complete`, `PaperLib.SimpleGraph.Connected.transmission_le_card_mul_sub_one_div_two`, `PaperLib.SimpleGraph.Connected.maxTransmission_le_card_mul_sub_one_div_two`, `PaperLib.SimpleGraph.Connected.maxTransmission_eq_card_mul_sub_one_div_two_iff_iso_pathGraph`.
- **Tree pendant maximizers & star graph characterization (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.IsTree.degree_eq_one_of_transmission_eq_maxTransmission`, `PaperLib.SimpleGraph.IsTree.two_mul_card_sub_three_le_maxTransmission`, `PaperLib.SimpleGraph.IsTree.maxTransmission_eq_two_mul_card_sub_three_iff_exists_starGraph`, `PaperLib.SimpleGraph.IsTree.maxTransmission_eq_two_mul_card_sub_three_iff_iso_starGraph`.
- **Concrete `[Nontrivial]` witnesses (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.distSpectralRadius_top_fin_three`, `PaperLib.SimpleGraph.distSpectralRadius_eq_maxTransmission_top_fin_three`, `PaperLib.SimpleGraph.distSpectralRadius_lt_maxTransmission_pathGraph_three`, `PaperLib.SimpleGraph.distSpectralRadius_pathGraph_three_lt_three`, `PaperLib.SimpleGraph.not_distSpectralRadius_pos_fin_one`.

**Literature-linked results**

- *theorem, close match* — Symmetric eigenvalue bridges, Rayleigh bounds, complete-graph evaluations, connected irreducibility, Perron-Frobenius positivity, and maximum row-sum characterizations of the distance spectral radius. (32 declarations; Aouchiche & Hansen 2014; Indulal 2008; Stevanovic & Ilic 2010)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Indulal 2008](https://doi.org/10.1016/j.laa.2008.07.005), *Sharp bounds on the distance spectral radius and the distance energy of graphs*; [Stevanovic & Ilic 2010](https://doi.org/10.13001/1081-3810.1366), *Distance spectral radius of trees with fixed maximum degree*


### Distance Spectral Radius, Perron Vector, and Equitable Partitions

`PaperLib.Combinatorics.SpectralGraph.DistanceSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/DistanceSpectrum.lean) · 26 public theorems · 2 definitions · 506 lines

This module develops the real distance spectral radius `SimpleGraph.distanceSpecRadius` and the canonical strictly positive unit Perron eigenvector `SimpleGraph.Connected.distancePerronVec` of the distance matrix `G.distanceMatrix ℝ` (`PaperLib.Combinatorics.DistanceSpectrum.SignlessLaplacian`) for finite simple graphs:

1. **Distance spectral radius and Rayleigh bounds**: nonnegativity, empty/subsingleton vanishing, symmetric `maxEigenvalue` bridge, isomorphism invariance, Rayleigh upper and lower bounds, and Rayleigh equality eigenvector criterion.
2. **Average transmission / distance-sum lower bound**: `(∑ u, ∑ v, d_G(u, v)) / |V| ≤ λ₁(D(G))` and `(∑ u, Tr_G(u)) / |V| ≤ λ₁(D(G))` via the unit all-ones Rayleigh vector.
3. **Connected Perron–Frobenius theory and strict edge-addition monotonicity**: existence and uniqueness of the strictly positive unit Perron eigenvector `hG.distancePerronVec`, isomorphism and automorphism invariance (`hG.distancePerronVec (φ v) = hG.distancePerronVec v`), strict positivity `0 < G.distanceSpecRadius` when `2 ≤ |V|`, and strict decrease `H.distanceSpecRadius < G.distanceSpecRadius` upon adding at least one edge to a connected graph (`G ≤ H`, `G ≠ H`).
4. **Equitable partitions of distance matrices**: `G.distanceSpecRadius` is the greatest real root of the quotient matrix characteristic polynomial.
5. **Concrete `[Nontrivial]` witnesses**: exact distance spectral radii of complete graphs `K_n` and edgeless graphs.

**Main declarations**

- `SimpleGraph.distanceSpecRadius`, `SimpleGraph.distanceSpecRadius_def`, `SimpleGraph.distanceSpecRadius_nonneg`, `SimpleGraph.distanceSpecRadius_isEmpty`, `SimpleGraph.distanceSpecRadius_subsingleton`, `SimpleGraph.distanceSpecRadius_eq_maxEigenvalue`, `SimpleGraph.Iso.distanceSpecRadius_eq`, `SimpleGraph.distanceSpecRadius_dotProduct_mulVec_le`, `SimpleGraph.le_distanceSpecRadius_of_dotProduct_mulVec`, `SimpleGraph.mulVec_eq_distanceSpecRadius_smul_of_dotProduct`.
- `SimpleGraph.sum_dist_div_card_le_distanceSpecRadius`, `SimpleGraph.sum_transmission_div_card_le_distanceSpecRadius`.
- `SimpleGraph.Connected.existsUnique_pos_unit_eigenvector_distanceSpecRadius`, `SimpleGraph.Connected.distancePerronVec`, `SimpleGraph.Connected.distancePerronVec_pos`, `SimpleGraph.Connected.distancePerronVec_dotProduct_self`, `SimpleGraph.Connected.distanceMatrix_mulVec_distancePerronVec`, `SimpleGraph.Connected.distanceSpecRadius_mul_distancePerronVec`, `SimpleGraph.Connected.eq_distancePerronVec`, `SimpleGraph.Connected.distancePerronVec_comp_iso`, `SimpleGraph.Connected.distancePerronVec_comp_aut`, `SimpleGraph.Connected.distanceSpecRadius_pos`, `SimpleGraph.Connected.distanceSpecRadius_lt_of_lt`, `SimpleGraph.Connected.distanceSpecRadius_eq_iff_eq_of_le`.
- `SimpleGraph.isGreatest_isRoot_charpoly_distanceSpecRadius`, `SimpleGraph.distanceSpecRadius_eq_csSup_charpoly`.
- `SimpleGraph.distanceSpecRadius_top`, `SimpleGraph.distanceSpecRadius_bot_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves Rayleigh characterizations, average-transmission lower bounds, Perron uniqueness and automorphism invariance, strict edge-deletion monotonicity, and exact complete-graph distance spectral radius. (26 declarations; Aouchiche & Hansen 2014; Cardoso, Delorme & Rama 2006)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Aouchiche & Hansen 2014](https://doi.org/10.1016/j.laa.2014.06.010), *Distance spectra of graphs: A survey*; [Cardoso, Delorme & Rama 2006](https://doi.org/10.1016/j.ejc.2005.03.006), *Laplacian eigenvectors and eigenvalues and almost equitable partitions*


### Directional Edge Derivatives of the Normalized Graph Laplacian

`PaperLib.Combinatorics.SpectralGraph.EdgeDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/EdgeDerivative.lean) · 36 public theorems · 10 definitions · 1,058 lines

Flags: 4 formalization caveats · states conjecture(s)

This module develops the directional derivative matrix and eigenspace-averaged edge derivative of eigenvalues of Fan Chung's normalized graph Laplacian with respect to adding unit weight along a finite set of vertex pairs, following Aksoy, Purvine, and Young (2021), *Directional Laplacian Centrality for Cyber Situational Awareness*, Digital Threats: Research and Practice 2(4), and Albright, Hadaway, Holcombe Pomerance, Jeffries, Lorenzen, and Nix (2022), *On the Edge Derivative of the Normalized Laplacian with Applications to Kemeny's Constant*.

**Main declarations**

- **Incidence increment matrices**: `SimpleGraph.pairAdjMatrix`, `SimpleGraph.pairAdjMatrix_def`, `SimpleGraph.pairAdjMatrix_apply`, `SimpleGraph.isSymm_pairAdjMatrix`, `SimpleGraph.pairDeg`, `SimpleGraph.pairDeg_def`, `SimpleGraph.pairDeg_singleton_of_ne`, `SimpleGraph.pairDeg_singleton_diag`, `SimpleGraph.pairDegMatrix`, `SimpleGraph.pairDegMatrix_def`, `SimpleGraph.pairDegMatrix_apply_self`, `SimpleGraph.pairDegMatrix_apply_of_ne`, `SimpleGraph.invDegMatrix`, `SimpleGraph.invDegMatrix_def`, `SimpleGraph.invDegMatrix_apply_self`, `SimpleGraph.invDegMatrix_apply_of_ne`.
- **Normalized Laplacian derivative matrix and edge derivative**: `SimpleGraph.normLapDeriv`, `SimpleGraph.normLapDeriv_def`, `SimpleGraph.normLapDeriv_apply`, `SimpleGraph.normLapDeriv_apply_self`, `SimpleGraph.isSymm_normLapDeriv`, `SimpleGraph.isHermitian_normLapDeriv`, `SimpleGraph.trace_normLapDeriv`, `SimpleGraph.normLapEdgeDerivTerm`, `SimpleGraph.normLapEdgeDerivTerm_def`, `SimpleGraph.normLapEdgeDerivTerm_mk`, `SimpleGraph.normLapEdgeDerivTerm_sq_diff`, `SimpleGraph.normLapEdgeDerivTerm_sq_add`, `SimpleGraph.normLapEdgeDeriv`, `SimpleGraph.normLapEdgeDeriv_def`, `SimpleGraph.normLapEdgeDeriv_of_finrank_eq_zero`, `SimpleGraph.normLapEdgeDeriv_singleton_diag`, `SimpleGraph.normLapEdgeDeriv_eq_orthonormalBasis`, `SimpleGraph.normLapEdgeDeriv_eq_simple`, `SimpleGraph.normLapEdgeDeriv_eq_sum_singleton`, `SimpleGraph.Iso.normLapEdgeDeriv_singleton`.
- **Concrete benchmarks and extremal conjecture**: `SimpleGraph.normLapEdgeDeriv_top_fin_two_zero`, `SimpleGraph.finrank_eigenspace_normLapMatrix_pathGraph_three_one`, `SimpleGraph.eigenspace_normLapMatrix_pathGraph_three_one_ne_bot`, `SimpleGraph.normLapEdgeDeriv_pathGraph_three_one`, `SimpleGraph.MaxNormLapEdgeDerivConjecture`, `SimpleGraph.maxNormLapEdgeDerivConjecture_def`, `SimpleGraph.maxNormLapEdgeDerivConjecture_iff`, `SimpleGraph.MaxNormLapEdgeDerivConjecture.normLapEdgeDeriv_le_one`.

**Literature-linked results**

- *conjecture, exact match* — States the open edge-derivative extremum conjecture for eigenvalues of Chung normalized graph Laplacian. (1 declaration; Albright, Hadaway, Holcombe Pomerance et al. 2023; Altafini, Bini, Cutini et al. 2023)
- *theorem, exact match* — Proves symmetry, trace zero, quadratic-difference identities, orthonormal-basis invariance, upper bound &lt;= 1 for single-edge derivatives, and K2 and P3 normalized Laplacian derivative evaluations. (36 declarations; Albright, Hadaway, Holcombe Pomerance et al. 2023; Altafini, Bini, Cutini et al. 2023; Aksoy, Purvine & Young 2021; Chung 1997)

**Sources**: [Ortega 2022](https://doi.org/10.1017/9781108552349), *Introduction to Graph Signal Processing*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Albright, Hadaway, Holcombe Pomerance et al. 2023](https://arxiv.org/abs/2211.01495), *On the Edge Derivative of the Normalized Laplacian with Applications to Kemeny's Constant*; [Altafini, Bini, Cutini et al. 2023](https://doi.org/10.1137/22m1486728), *An Edge Centrality Measure Based on the Kemeny Constant*; [Aksoy, Purvine & Young 2021](https://doi.org/10.1145/3450286), *Directional Laplacian Centrality for Cyber Situational Awareness*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*


### Regular Edge Expanders of Arbitrary Order and Vertex-to-Set Exit Distances

`PaperLib.Combinatorics.SpectralGraph.EdgeExpander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/EdgeExpander.lean) · 20 public theorems · 7 definitions · 1,279 lines

This module formalizes undirected regular edge expanders (`PaperLib.SimpleGraph.IsEdgeExpander`) under standard Lean axioms, proves their isomorphism invariance and connectedness, derives the unconditional existence of constant-degree even-regular simple-graph edge expanders on every sufficiently large finite vertex type (`PaperLib.SimpleGraph.exists_isEdgeExpander_all_orders`) by combining a bipartite clique-cloud replacement of `Cslib.RotationMap.expander` with greedy subdivision of pairwise edge-disjoint matchings, and develops vertex-to-set graph distances (`PaperLib.SimpleGraph.vertexSetDist`) together with the linear exit-distance bound `PaperLib.SimpleGraph.IsEdgeExpander.sum_vertexSetDist_compl_le`.

**Main definitions**

- `PaperLib.SimpleGraph.IsEdgeExpander`: undirected regular `(d, α)`-edge expander predicate on a finite simple graph.
- `PaperLib.SimpleGraph.vertexSetDist`: shortest-walk distance from a vertex `x` to a finite vertex subset `S` (defaulting to `0` when `S = ∅`).

**Main results**

- `PaperLib.SimpleGraph.isEdgeExpander_iff_of_iso`: graph isomorphisms preserve and reflect `IsEdgeExpander`.
- `PaperLib.SimpleGraph.IsEdgeExpander.connected`: every `(d, α)`-edge expander on a nonempty finite vertex type is connected.
- `PaperLib.SimpleGraph.sum_degree_eq_two_mul_card_edgeFinset_induce_add_interedges_compl`: partition of the degree sum over `S` into twice the induced edge count plus crossing edges.
- `PaperLib.SimpleGraph.exists_isEdgeExpander_all_orders`: unconditional existence of an even degree `d ≥ 1`, constant `α ∈ (0, 1)`, and threshold `N₀` such that every finite vertex type `V` with `N₀ ≤ Fintype.card V` admits a simple-graph `(d, α)`-edge expander.
- `PaperLib.SimpleGraph.IsEdgeExpander.sum_vertexSetDist_compl_le`: in a `(d, α)`-edge expander `G`, every subset `U` with `2 * #U ≤ Fintype.card V` satisfies `∑ x ∈ U, (vertexSetDist G x (Finset.univ \ U) : ℝ) ≤ (1 / α) * #U`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Regular Edge Expanders of Arbitrary Order and Vertex-to-Set Exit Distances. (20 declarations; Hoory, Linial & Wigderson 2006; Reingold, Vadhan & Wigderson 2002)

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*; [Reingold, Vadhan & Wigderson 2002](https://doi.org/10.2307/3062153), *Entropy Waves, the Zig-Zag Graph Product, and New Constant-Degree Expanders*


### Oriented Incidence Matrix, Vertex Laplacian, and Edge Laplacian

`PaperLib.Combinatorics.SpectralGraph.EdgeLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/EdgeLaplacian.lean) · 46 public theorems · 7 definitions · 662 lines

Develops the oriented incidence matrix `DirectedMultigraph.orientedIncidenceMatrix`, the combinatorial and weighted vertex Laplacians `DirectedMultigraph.vertexLaplacian` and `DirectedMultigraph.weightedVertexLaplacian`, and the unweighted and weighted edge Laplacians `DirectedMultigraph.edgeLaplacian` and `DirectedMultigraph.weightedEdgeLaplacian` for an arbitrary directed multigraph `DirectedMultigraph V E`.

**Main declarations**

- `DirectedMultigraph.orientedIncidenceMatrix`, `DirectedMultigraph.orientedIncidenceMatrix_def`, `DirectedMultigraph.orientedIncidenceMatrix_apply`, `DirectedMultigraph.orientedIncidenceMatrix_apply_of_loop`, `DirectedMultigraph.orientedIncidenceMatrix_apply_tgt`, `DirectedMultigraph.orientedIncidenceMatrix_apply_src`, `DirectedMultigraph.orientedIncidenceMatrix_apply_of_ne`, `DirectedMultigraph.orientedIncidenceMatrix_mulVec_apply`, `DirectedMultigraph.orientedIncidenceMatrix_mulVec_const`, `DirectedMultigraph.orientedIncidenceMatrix_transpose_mulVec_apply`
- `DirectedMultigraph.vertexLaplacian`, `DirectedMultigraph.vertexLaplacian_def`, `DirectedMultigraph.isSymm_vertexLaplacian`, `DirectedMultigraph.isHermitian_vertexLaplacian`, `DirectedMultigraph.dotProduct_vertexLaplacian_mulVec`, `DirectedMultigraph.posSemidef_vertexLaplacian`, `DirectedMultigraph.vertexLaplacian_mulVec_const`, `DirectedMultigraph.vertexLaplacian_mulVec_eq_zero_iff`, `DirectedMultigraph.vertexLaplacian_mulVec_eq_zero_iff_forall_edge`
- `DirectedMultigraph.weightedVertexLaplacian`, `DirectedMultigraph.weightedVertexLaplacian_def`, `DirectedMultigraph.weightedVertexLaplacian_one`, `DirectedMultigraph.isSymm_weightedVertexLaplacian`, `DirectedMultigraph.isHermitian_weightedVertexLaplacian`, `DirectedMultigraph.dotProduct_weightedVertexLaplacian_mulVec`, `DirectedMultigraph.posSemidef_weightedVertexLaplacian`, `DirectedMultigraph.weightedVertexLaplacian_mulVec_const`, `DirectedMultigraph.weightedVertexLaplacian_mulVec_eq_zero_iff`
- `DirectedMultigraph.edgeLaplacian`, `DirectedMultigraph.edgeLaplacian_def`, `DirectedMultigraph.isSymm_edgeLaplacian`, `DirectedMultigraph.isHermitian_edgeLaplacian`, `DirectedMultigraph.dotProduct_edgeLaplacian_mulVec`, `DirectedMultigraph.posSemidef_edgeLaplacian`, `DirectedMultigraph.edgeLaplacian_mulVec_eq_zero_iff`, `DirectedMultigraph.posDef_edgeLaplacian_iff`, `DirectedMultigraph.edgeLaplacian_diag_of_isLoop`, `DirectedMultigraph.edgeLaplacian_diag_of_not_isLoop`, `DirectedMultigraph.trace_vertexLaplacian_eq_trace_edgeLaplacian`, `DirectedMultigraph.trace_edgeLaplacian_of_isLoopless`, `DirectedMultigraph.trace_vertexLaplacian_of_isLoopless`
- `DirectedMultigraph.weightedEdgeLaplacian`, `DirectedMultigraph.weightedEdgeLaplacian_def`, `DirectedMultigraph.weightedEdgeLaplacian_one`, `DirectedMultigraph.weightedEdgeLaplacian_mulVec_apply`, `DirectedMultigraph.weightedEdgeLaplacian_similar_symm`, `DirectedMultigraph.posSemidef_diag_mul_edgeLaplacian_mul_diag`, `DirectedMultigraph.posDef_sqrt_weightedEdgeLaplacian_iff`
- `DirectedMultigraph.path3`, `DirectedMultigraph.cycle3`, `DirectedMultigraph.posDef_edgeLaplacian_path3`, `DirectedMultigraph.edgeLaplacian_cycle3_mulVec_one`, `DirectedMultigraph.not_posDef_edgeLaplacian_cycle3`

**Literature-linked results**

- *theorem, exact match* — Proves symmetry, positive semidefiniteness, kernel characterizations, exact trace equality trace vertexLaplacian = trace edgeLaplacian, positive-definiteness iff acyclic/kernel-trivial, and P3 vs C3 witnesses. (46 declarations; Shuman, Narang, Frossard et al. 2013; Ortega, Frossard, Kovačević et al. 2018; Chung 1997)

**Sources**: [Ortega 2022](https://doi.org/10.1017/9781108552349), *Introduction to Graph Signal Processing*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Shuman, Narang, Frossard et al. 2013](https://doi.org/10.1109/msp.2012.2235192), *The emerging field of signal processing on graphs: Extending high-dimensional data analysis to networks and other irregular domains*; [Ortega, Frossard, Kovačević et al. 2018](https://doi.org/10.1109/jproc.2018.2820126), *Graph Signal Processing: Overview, Challenges, and Applications*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*


### Edge Signings, Signed Adjacency Spectra, Switching Equivalence, and Signing Conjectures

`PaperLib.Combinatorics.SpectralGraph.EdgeSigning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/EdgeSigning.lean) · 74 public theorems · 10 definitions · 1,030 lines

Flags: states conjecture(s)

This module develops the foundational theory of `±1` edge signings `SimpleGraph.EdgeSigning` on undirected simple graphs:

1. **Edge signings as an abelian `2`-group (`SimpleGraph.EdgeSigning`)**: functions `σ : Sym2 V → ℤ` taking values in `{-1, 1}` on `G.edgeSet` and `0` elsewhere, with pointwise `CommGroup` structure (`σ * σ = 1`), constant signings `1` and `negOne`, finite enumeration `Fintype.card G.EdgeSigning = 2 ^ #G.edgeFinset`, and isomorphism pushforward `SimpleGraph.Iso.mapEdgeSigning`.
2. **Signed adjacency matrices and Hadamard identities (`SimpleGraph.signingAdjMatrix`)**: symmetry, real Hermiticity, recovery of `±A(G)` at `1` and `negOne`, the Hadamard identity `G.signingAdjMatrix (σ₁ * σ₂) R = G.signingAdjMatrix σ₁ R ⊙ G.signingAdjMatrix σ₂ R`, ring homomorphism covariance, and isomorphism reindexing.
3. **Switching equivalence and signed spectral radius**: `SimpleGraph.AreSwitchingEquivalent`, its equivalence-relation and diagonal `±1` conjugation characterizations, characteristic polynomial and `SimpleGraph.signedSpectralRadius` invariance, and bipartite signed spectral symmetry (`minEigenvalue = -maxEigenvalue`, `ρ = λ_max`).
4. **Good signings and canonical open conjectures**: `SimpleGraph.IsGoodSigning` (`1 ≤ G.maxDegree` and `ρ(G^σ) ≤ 2 √(Δ(G) - 1)`), automatic bound `2 ≤ G.maxDegree`, regular specialization, switching/isomorphism invariance, the canonical `Prop` definitions `SimpleGraph.BiluLinialConjecture` (2006) and `SimpleGraph.GregorySigningConjecture` (2012) with universe-polymorphic equivalences and the implication `GregorySigningConjecture → BiluLinialConjecture`, plus concrete witnesses on `completeGraph (Fin 2)` and `completeGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.EdgeSigning`, `SimpleGraph.EdgeSigning.negOne`, `SimpleGraph.EdgeSigning.edgeSigningEquivFunBool`, `SimpleGraph.card_edgeSigning`, `SimpleGraph.Iso.mapEdgeSigning`.
- `SimpleGraph.signingAdjMatrix`, `SimpleGraph.isSymm_signingAdjMatrix`, `SimpleGraph.isHermitian_signingAdjMatrix_real`, `SimpleGraph.signingAdjMatrix_one`, `SimpleGraph.signingAdjMatrix_negOne`, `SimpleGraph.signingAdjMatrix_mul`, `SimpleGraph.signingAdjMatrix_hadamard_self`, `SimpleGraph.Iso.reindex_signingAdjMatrix`.
- `SimpleGraph.AreSwitchingEquivalent`, `SimpleGraph.areSwitchingEquivalent_iff_exists_diagonal_conj`, `SimpleGraph.AreSwitchingEquivalent.charpoly_signingAdjMatrix_eq`, `SimpleGraph.signedSpectralRadius`, `SimpleGraph.AreSwitchingEquivalent.signedSpectralRadius_eq`, `SimpleGraph.Iso.signedSpectralRadius_eq`.
- `SimpleGraph.IsBipartite.exists_diagonal_conj_signingAdjMatrix_eq_neg`, `SimpleGraph.IsBipartite.minEigenvalue_signingAdjMatrix_eq_neg_maxEigenvalue`, `SimpleGraph.IsBipartite.signedSpectralRadius_eq_maxEigenvalue`.
- `SimpleGraph.IsGoodSigning`, `SimpleGraph.IsGoodSigning.two_le_maxDegree`, `SimpleGraph.IsRegularOfDegree.isGoodSigning_iff`, `SimpleGraph.BiluLinialConjecture`, `SimpleGraph.GregorySigningConjecture`, `SimpleGraph.biluLinialConjecture_iff_forall_fintype`, `SimpleGraph.gregorySigningConjecture_iff_forall_fintype`, `SimpleGraph.biluLinialConjecture_of_gregorySigningConjecture`.
- `SimpleGraph.signedSpectralRadius_completeGraph_fin_two`, `SimpleGraph.not_isGoodSigning_completeGraph_fin_two`, `SimpleGraph.isGoodSigning_one_completeGraph_fin_three`, `SimpleGraph.not_areSwitchingEquivalent_one_negOne_completeGraph_fin_three`.

**Literature-linked results**

- *conjecture, exact match* — States the Bilu-Linial conjecture that every d-regular graph admits a plus-minus edge signing whose signed adjacency eigenvalues all lie within [-2 * sqrt(d - 1), 2 * sqrt(d - 1)]. (1 declaration; Bilu & Linial 2006; Belardo, Cioabă, Koolen & Wang 2019)
- *conjecture, exact match* — States Gregory signing conjecture bounding the minimum spectral radius over all edge signings of a simple graph in terms of maximum degree. (1 declaration; Belardo, Cioabă, Koolen & Wang 2019; Bilu & Linial 2006)
- *theorem, exact match* — Proves gauge-diagonal switching invariance of characteristic polynomials and signed spectral radii, implication GregorySigningConjecture -> BiluLinialConjecture, and small complete-graph signing witnesses. (74 declarations; Bilu & Linial 2006; Belardo, Cioabă, Koolen & Wang 2019; Zaslavsky 2018)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bilu & Linial 2006](https://doi.org/10.1007/s00493-006-0029-7), *Lifts, Discrepancy and Nearly Optimal Spectral Gap*; [Belardo, Cioabă, Koolen & Wang 2019](https://doi.org/10.26493/2590-9770.1286.d7b), *Open problems in the spectral theory of signed graphs*; [Zaslavsky 2018](https://doi.org/10.37236/29), *A Mathematical Bibliography of Signed and Gain Graphs and Allied Areas*


### Single-Vertex Eigenvector Edge Transfer and Subgraph Spectral Monotonicity

`PaperLib.Combinatorics.SpectralGraph.EigenvectorTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/EigenvectorTransfer.lean) · 19 public theorems · 1 definitions · 598 lines

This module develops general subgraph spectral-radius monotonicity and rigidity together with Cvetković–Rowlinson–Simić's single-vertex eigenvector edge-transfer theorem for finite simple graphs on `SimpleGraph V` and `SimpleGraph.adjSpectralRadius`:

1. **Single-vertex edge transfer (`SimpleGraph.transferEdges`)**: deletes incident edges `{v, u}` for `u ∈ U` and adds incident edges `{v, w}` for `w ∈ W \ {v}`, with its full adjacency, decidability, and neighborhood API.
2. **General `Subgraph` spectral monotonicity and equality (Brouwer–Haemers Theorem 2.2.1)**: `SimpleGraph.Subgraph.adjSpectralRadius_coe_le` establishes `H.coe.adjSpectralRadius ≤ G.adjSpectralRadius` for any subgraph `H : G.Subgraph`, while `SimpleGraph.Connected.adjSpectralRadius_coe_eq_iff` and `SimpleGraph.Connected.adjSpectralRadius_coe_lt_iff_ne_top` characterize equality `H = ⊤` for nonempty subgraphs of connected graphs (complementing `Connected.adjSpectralRadius_coe_lt_of_ne_top`).
3. **Quadratic perturbation & Cvetković–Rowlinson–Simić Theorem 8.1.3**: exact quadratic-form identity `SimpleGraph.dotProduct_adjMatrix_transferEdges_sub_mulVec_self` over `Finset V` sets `U, W`, and strict spectral-radius increase `SimpleGraph.adjSpectralRadius_lt_transferEdges` (together with its connected nonnegative-eigenvector form `SimpleGraph.Connected.adjSpectralRadius_lt_transferEdges`) whenever `v ∉ W`, no vertex of `W` is `G`-adjacent to `v`, `W.Nonempty`, and `∑ u ∈ U, x u ≤ ∑ w ∈ W, x w`.
4. **Concrete `[Nontrivial]` and sharpness witnesses**: exact golden-ratio spectral radius of `pathGraph 4`, strict increase under transferring `{0, 1}` to `{0, 2}` on `pathGraph 4` (even with `∑_{u ∈ U} x u = ∑_{w ∈ W} x w`), and sharpness counterexamples on `K₂` showing that `W.Nonempty`, `v ∉ W`, and `∀ w ∈ W, ¬ G.Adj v w` cannot be dropped.

**Main declarations**

- **Edge transfer (`SimpleGraph`)**: `SimpleGraph.transferEdges`, `SimpleGraph.transferEdges_def`, `SimpleGraph.transferEdges_adj`, `SimpleGraph.instDecidableRelTransferEdgesAdj`, `SimpleGraph.transferEdges_empty`, `SimpleGraph.transferEdges_adj_of_ne`, `SimpleGraph.transferEdges_neighborSet_self`, `SimpleGraph.transferEdges_neighborSet_of_mem_W`, `SimpleGraph.transferEdges_neighborSet_of_mem_U`.
- **Subgraph monotonicity & equality (`SimpleGraph`)**: `SimpleGraph.Subgraph.adjSpectralRadius_coe_le`, `SimpleGraph.Connected.adjSpectralRadius_coe_eq_iff`, `SimpleGraph.Connected.adjSpectralRadius_coe_lt_iff_ne_top`.
- **Quadratic perturbation & eigenvector transfer (`SimpleGraph`)**: `SimpleGraph.dotProduct_adjMatrix_transferEdges_sub_mulVec_self`, `SimpleGraph.dotProduct_adjMatrix_transferEdges_sub_mulVec_self_of_adj`, `SimpleGraph.adjSpectralRadius_lt_transferEdges`, `SimpleGraph.Connected.adjSpectralRadius_lt_transferEdges`.
- **Witnesses (`SimpleGraph`)**: `SimpleGraph.adjSpectralRadius_pathGraph_four`, `SimpleGraph.adjSpectralRadius_pathGraph_four_lt_transferEdges`, `SimpleGraph.not_adjSpectralRadius_lt_transferEdges_top_fin_two_empty`, `SimpleGraph.not_adjSpectralRadius_lt_transferEdges_top_fin_two_self`, `SimpleGraph.not_adjSpectralRadius_lt_transferEdges_top_fin_two_adj`.

**Literature-linked results**

- *theorem, exact match* — Proves subgraph spectral-radius monotonicity, strict increase under proper connected edge additions, Cvetkovic-Rowlinson-Simic strict spectral increase under eigenvector-guided edge transfer, and P4 vs K2 witnesses. (19 declarations; Cvetković & Rowlinson 1990; Liu, Lu & Tian 2004)

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković & Rowlinson 1990](https://doi.org/10.1080/03081089008818026), *The largest eigenvalue of a graph: A survey*; [Liu, Lu & Tian 2004](https://doi.org/10.1016/j.laa.2004.03.026), *On the spectral radius of graphs with cut edges*


### Equitable Graph Partitions, Quotient Spectral Reduction, and `2 × 2` Spectra

`PaperLib.Combinatorics.SpectralGraph.EquitableQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/EquitableQuotient.lean) · 31 public theorems · 9 definitions · 661 lines

Flags: 3 formalization caveats

Equitable partitions of finite simple graphs and block-weighted adjacency matrices, row-stochasticity of normalized partition-weighted matrices and quotients, spectral radius preservation for nonnegative equitable quotients and diagonal scalings, upper semicontinuity of `Matrix.realSpectralRadius`, and closed-form `2 × 2` characteristic polynomial and spectral radius formulas, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Graph equitable partitions and weighted quotients (`PaperLib.SimpleGraph`)**: `PaperLib.SimpleGraph.partitionWeightMatrix`, `PaperLib.SimpleGraph.IsEquitablePartition`, `PaperLib.SimpleGraph.isEquitablePartition_iff`, `PaperLib.SimpleGraph.equitableQuotientCount`, `PaperLib.SimpleGraph.equitableQuotientMatrix`, `PaperLib.SimpleGraph.partitionWeightQuotient`, `PaperLib.SimpleGraph.partitionRowWeightSum`, `PaperLib.SimpleGraph.normalizedPartitionWeightMatrix`, `PaperLib.SimpleGraph.normalizedPartitionWeightQuotient`, `PaperLib.SimpleGraph.IsEquitablePartition.isEquitablePartition_adjMatrix`, `PaperLib.SimpleGraph.IsEquitablePartition.isEquitablePartition_partitionWeightMatrix`, `PaperLib.SimpleGraph.IsEquitablePartition.isEquitablePartition_normalizedPartitionWeightMatrix`, `PaperLib.SimpleGraph.IsEquitablePartition.sum_partitionWeightMatrix_row`, `PaperLib.SimpleGraph.IsEquitablePartition.sum_normalizedPartitionWeightMatrix_row`, `PaperLib.SimpleGraph.IsEquitablePartition.normalizedPartitionWeightMatrix_mem_rowStochastic`, `PaperLib.SimpleGraph.sum_normalizedPartitionWeightQuotient_row`, `PaperLib.SimpleGraph.normalizedPartitionWeightQuotient_mem_rowStochastic`, and `PaperLib.SimpleGraph.IsEquitablePartition.sum_inv_smul_partitionWeightMatrix_row`.
- **Quotient spectral radius reduction and `2 × 2` spectra (`PaperLib.Matrix`)**: `PaperLib.Matrix.isEquitablePartition_mul_diagonal`, `PaperLib.Matrix.realSpectralRadius_mul_comm`, `PaperLib.Matrix.realSpectralRadius_eq_quotient`, `PaperLib.Matrix.realSpectralRadius_mul_diagonal_eq_quotient`, `PaperLib.Matrix.eventually_realSpectralRadius_lt_of_tendsto`, `PaperLib.Matrix.twoByTwoSymm`, `PaperLib.Matrix.charpoly_twoByTwoSymm`, `PaperLib.Matrix.isRoot_charpoly_twoByTwoSymm_add`, `PaperLib.Matrix.isRoot_charpoly_twoByTwoSymm_sub`, `PaperLib.Matrix.charpoly_fin_two_of`, `PaperLib.Matrix.realSpectralRadius_fin_two`, and `PaperLib.Matrix.realSpectralRadius_of_fin_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`partitionWeightMatrix`, `partitionWeightMatrix_apply`, `isSymm_partitionWeightMatrix`, `partitionWeightMatrix_nonneg`, `IsEquitablePartition`, `isEquitablePartition_iff`, `equitableQuotientCount`, `IsEquitablePartition.equitableQuotientCount_eq`, `equitableQuotientMatrix`, `equitableQuotientMatrix_apply`, `IsEquitablePartition.isEquitablePartition_adjMatrix`, `partitionWeightQuotient`, `partitionWeightQuotient_apply`, `IsEquitablePartition.isEquitablePartition_partitionWeightMatrix`, `partitionRowWeightSum`, `partitionRowWeightSum_apply`, `normalizedPartitionWeightMatrix`, `normalizedPartitionWeightMatrix_apply`, `normalizedPartitionWeightQuotient`, `normalizedPartitionWeightQuotient_apply`, `IsEquitablePartition.isEquitablePartition_normalizedPartitionWeightMatrix`, `IsEquitablePartition.sum_partitionWeightMatrix_row`, `IsEquitablePartition.sum_normalizedPartitionWeightMatrix_row`, `IsEquitablePartition.normalizedPartitionWeightMatrix_mem_rowStochastic`, `sum_normalizedPartitionWeightQuotient_row`, `normalizedPartitionWeightQuotient_mem_rowStochastic`, `IsEquitablePartition.sum_inv_smul_partitionWeightMatrix_row`, `isEquitablePartition_mul_diagonal`, `realSpectralRadius_mul_comm`, `realSpectralRadius_eq_quotient`, `realSpectralRadius_mul_diagonal_eq_quotient`, `eventually_realSpectralRadius_lt_of_tendsto`, `twoByTwoSymm`, `twoByTwoSymm_apply`, `charpoly_twoByTwoSymm`, `isRoot_charpoly_twoByTwoSymm_add`, `isRoot_charpoly_twoByTwoSymm_sub`, `charpoly_fin_two_of`, `realSpectralRadius_fin_two`, `realSpectralRadius_of_fin_two` …

**Literature-linked results**

- *theorem, exact match* — Proves basic properties of equitable graph partitions, matrix equitability of adjacency, weighted, and row-normalized quotient matrices, and row-stochasticity under non-uniform nonzero row weight sums. (19 declarations; Godsil 1997; Haemers 1995; Cardoso, Delorme & Rama 2006; Brouwer & Haemers 2011)
- *theorem, exact match* — Proves spectral-radius preservation for general nonnegative equitable quotients and diagonal scalings, upper semicontinuity of realSpectralRadius, and exact 2 x 2 characteristic polynomial and spectral radius formulas. (12 declarations; Berman & Plemmons 1994; Horn & Johnson 2012; Brouwer & Haemers 2011; Bapat 2010)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Godsil 1997](https://doi.org/10.1016/s0024-3795(97)83595-1), *Compact graphs and equitable partitions*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Cardoso, Delorme & Rama 2006](https://doi.org/10.1016/j.ejc.2005.03.006), *Laplacian eigenvectors and eigenvalues and almost equitable partitions*


### Matrix Exponential Traces and the Graph Estrada Index

`PaperLib.Combinatorics.SpectralGraph.EstradaIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/EstradaIndex.lean) · 40 public theorems · 1 definitions · 544 lines

This module establishes trace power-series expansions, continuous functional calculus bridges, Hermitian spectral formulas, linear trace lower bounds, and entrywise nonnegative monotonicity for matrix exponentials, and develops the Estrada index `SimpleGraph.estradaIndex` ($\mathrm{EE}(G) = \mathrm{tr}(\exp(A(G)))$) of finite simple graphs together with its walk-moment expansion, unconditional strict subgraph monotonicity, sharp $|V| + |E(G)|$ lower bound, complete graph closed form, and concrete two-vertex witnesses.

**Main declarations**

- **Matrix exponential trace, spectral formula, and monotonicity (`Matrix`)**: `Matrix.hasSum_trace_exp`, `Matrix.trace_exp_eq_tsum`, `Matrix.IsHermitian.cfc_exp`, `Matrix.IsHermitian.trace_exp_eq_sum_exp_eigenvalues`, `Matrix.IsHermitian.trace_exp_eq_sum_exp_eigenvalues₀`, `Matrix.IsHermitian.trace_exp_nonneg`, `Matrix.IsHermitian.trace_exp_pos_estrada_index`, `Matrix.IsHermitian.card_add_trace_le_trace_exp`, `Matrix.IsHermitian.card_add_trace_eq_trace_exp_iff`, `Matrix.trace_pow_nonneg`, `Matrix.pow_apply_mono`, `Matrix.trace_pow_mono`, `Matrix.trace_exp_mono`.
- **Graph Estrada index, walk moments, and subgraph monotonicity (`SimpleGraph`)**: `SimpleGraph.estradaIndex`, `SimpleGraph.estradaIndex_def`, `SimpleGraph.estradaIndex_congr`, `SimpleGraph.estradaIndex_eq_sum_exp_eigenvalues`, `SimpleGraph.estradaIndex_eq_sum_exp_adjEigenvalues`, `SimpleGraph.estradaIndex_hasSum_trace_pow`, `SimpleGraph.estradaIndex_eq_tsum_trace_pow`, `SimpleGraph.trace_adjMatrix_pow_nonneg`, `SimpleGraph.estradaIndex_isEmpty`, `SimpleGraph.estradaIndex_bot`, `SimpleGraph.estradaIndex_nonneg`, `SimpleGraph.estradaIndex_pos`, `SimpleGraph.estradaIndex_pos_iff`, `SimpleGraph.Iso.estradaIndex_eq`, `SimpleGraph.estradaIndex_add_sub_card_edgeFinset_le`, `SimpleGraph.estradaIndex_mono`, `SimpleGraph.estradaIndex_lt_of_lt`, `SimpleGraph.estradaIndex_eq_iff_eq_of_le`.
- **Order-size lower bound, complete graphs, and concrete witnesses (`SimpleGraph`)**: `SimpleGraph.card_add_edgeFinset_card_le_estradaIndex`, `SimpleGraph.card_add_edgeFinset_card_eq_estradaIndex_iff`, `SimpleGraph.card_add_edgeFinset_card_lt_estradaIndex_of_ne_bot`, `SimpleGraph.estradaIndex_top`, `SimpleGraph.estradaIndex_top_fin_two`, `SimpleGraph.card_add_edgeFinset_card_top_fin_two`, `SimpleGraph.three_lt_estradaIndex_top_fin_two`, `SimpleGraph.card_add_edgeFinset_card_lt_estradaIndex_top_fin_two`, `SimpleGraph.estradaIndex_bot_fin_two`, `SimpleGraph.estradaIndex_bot_fin_two_eq_card_add_edgeFinset_card`.

**Literature-linked results**

- *theorem, exact match* — Proves trace power-series expansions, spectral sum formulas exp(lambda_i), edge-addition monotonicity, and the linear lower bound |V| + 2 * |E| &lt;= estradaIndex with equality iff edgeless. (40 declarations; Estrada 2000; de la Peña, Gutman & Rada 2007; Estrada & Hatano 2007)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Estrada 2000](https://doi.org/10.1016/s0009-2614(00)00158-5), *Characterization of 3D molecular structure*; [de la Peña, Gutman & Rada 2007](https://doi.org/10.1016/j.laa.2007.06.020), *Estimating the Estrada index*; [Estrada & Hatano 2007](https://doi.org/10.1016/j.cplett.2007.03.098), *Statistical-mechanical approach to subgraph centrality in complex networks*


### Explicit Constant-Degree Spectral Expander Families

`PaperLib.Combinatorics.SpectralGraph.ExpanderFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExpanderFamily.lean) · 5 public theorems · 2 definitions · 889 lines

This module proves the unconditional existence under standard Lean axioms of infinite families of constant-degree spectral expanders of every prescribed spectral ratio `ε > 0` and relative density tolerance `δ ∈ (0, 1)`.

**Main declarations**

- `SimpleGraph.isSpectralExpander_of_mulVec_norm_le`: operator-contraction criterion for `SimpleGraph.IsSpectralExpander`.
- `SimpleGraph.exists_isSpectralExpander_family`, `SimpleGraph.exists_isSpectralExpander_family_ge`: unconditional constant-degree `(d, ε * d)` spectral expander family for arbitrary `ε > 0` and `δ ∈ (0, 1)`, with optional prescribed minimum degree `d₀ ≤ d`.
- `SimpleGraph.isSpectralExpander_of_mulVec_norm_le_witness`, `SimpleGraph.exists_isSpectralExpander_family_witness`: concrete `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves unconditional existence of infinite constant-degree spectral expander families achieving every prescribed spectral ratio epsilon > 0 and density tolerance delta in (0, 1), with explicit finite-order witnesses. (5 declarations; Hoory, Linial & Wigderson 2006; Alon, Galil & Milman 1987; Friedman 2008; Bilu & Linial 2006)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*; [Alon, Galil & Milman 1987](https://doi.org/10.1016/0196-6774(87)90014-9), *Better expanders and superconcentrators*; [Friedman 2008](https://doi.org/10.1090/memo/0910), *A proof of Alon’s second eigenvalue conjecture and related problems*; [Bilu & Linial 2006](https://doi.org/10.1007/s00493-006-0029-7), *Lifts, Discrepancy and Nearly Optimal Spectral Gap*


### Expander Mixing Lemma, Nontrivial Spectral Bound, and Conductance Bounds

`PaperLib.Combinatorics.SpectralGraph.ExpanderMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExpanderMixing.lean) · 34 public theorems · 4 definitions · 1,228 lines

Flags: 2 formalization caveats

This module develops the nontrivial normalized adjacency spectral bound `SimpleGraph.normAdjSpectralBound`, small-set conductance `SimpleGraph.smallSetConductance` built on canonical `PaperLib.SimpleGraph.volume`, `PaperLib.SimpleGraph.cheegerCutRatio`, and `PaperLib.SimpleGraph.edgeCheegerConstant` (from `PaperLib.Combinatorics.SpectralGraph.NormalizedCheeger.Basic`), the strong and weak undirected Expander Mixing Lemmas for arbitrary (not necessarily connected) `d`-regular graphs with `1 ≤ d`, the resulting two-sided edge-cut and conductance lower bounds, and concrete `[Nontrivial]` sharpness and boundary witnesses on `K_3`, `K_2 ⊔ K_2`, and `K_4 □ K_2`.

**Main declarations**

- **Nontrivial normalized adjacency spectral bound**: `SimpleGraph.normAdjSpectralBound`, `SimpleGraph.normAdjSpectralBound_def`, `SimpleGraph.normAdjSpectralBound_eq_zero_of_card_le_one`, `SimpleGraph.normAdjSpectralBound_nonneg`, `SimpleGraph.abs_normAdjEigenvalue_le_normAdjSpectralBound`, `SimpleGraph.normAdjSpectralBound_le_one`, `SimpleGraph.one_lt_card_of_regular`, `SimpleGraph.normAdjSpectralBound_eq_max`, `SimpleGraph.normAdjSpectralBound_eq_max_normAdjMatrix`, `SimpleGraph.normAdjSpectralBound_eq_max_sub_neg_normAdjMatrix`.
- **Small-set conductance and cut bridges**: `SimpleGraph.card_edgeBoundaryFinset_eq_edgeCutCount`, `SimpleGraph.cheegerCutRatio_eq_div_edgeCutCount`, `SimpleGraph.cheegerCutRatio_eq_of_regular_of_card_le_half`, `SimpleGraph.smallSetConductance`, `SimpleGraph.smallSetConductance_def`, `SimpleGraph.smallSetConductance_le_cheegerCutRatio`, `SimpleGraph.le_smallSetConductance`, `SimpleGraph.smallSetConductance_antitone`, `SimpleGraph.smallSetConductance_nonneg`, `SimpleGraph.smallSetConductance_le_one`, `SimpleGraph.edgeCheegerConstant_eq_smallSetConductance_sub_one`, `SimpleGraph.edgeCheegerConstant_le_smallSetConductance`.
- **Expander mixing and conductance bounds**: `SimpleGraph.abs_interedges_card_sub_strong`, `SimpleGraph.abs_interedges_card_sub_weak`, `SimpleGraph.le_interedges_compl`, `SimpleGraph.interedges_compl_le`, `SimpleGraph.le_cheegerCutRatio_of_regular`, `SimpleGraph.le_smallSetConductance_of_regular`, `SimpleGraph.one_sub_normAdjSpectralBound_div_two_le_edgeCheegerConstant`.
- **Concrete `[Nontrivial]` witnesses**: `SimpleGraph.twoDisjointEdges`, `SimpleGraph.twoDisjointEdges_adj`, `SimpleGraph.isRegularOfDegree_twoDisjointEdges`, `SimpleGraph.prismK4`, `SimpleGraph.prismK4_adj`, `SimpleGraph.isRegularOfDegree_prismK4`, `SimpleGraph.expanderMixing_witness_completeGraph_fin_three`, `SimpleGraph.expanderMixing_witness_twoDisjointEdges`, `SimpleGraph.expanderMixing_witness_prismK4`.

**Literature-linked results**

- *theorem, exact match* — Proves strong and weak expander mixing bounds on inter-subset edge counts controlled by normAdjSpectralBound, Cheeger conductance lower bounds, and regular/disconnected witnesses. (34 declarations; Hoory, Linial & Wigderson 2006; Alon & Chung 1988; Alon & Milman 1985)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*; [Alon & Chung 1988](https://doi.org/10.1016/0012-365x(88)90189-6), *Explicit construction of linear sized tolerant networks*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*


### Short-Path Balanced Integral Flows on Edge Expanders

`PaperLib.Combinatorics.SpectralGraph.ExpanderRouting.BalancedFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExpanderRouting/BalancedFlow.lean) · 4 public theorems · 10 definitions · 1,472 lines

This module proves the deterministic **Short-Path Balanced Integral Flow Lemma** (`PaperLib.ExpanderRouting.exists_short_balanced_paths`) on general-degree finite `β`-edge-expanders (`0 < β`, `2 ≤ Fintype.card V`) under standard Lean axioms, together with its three routing corollaries used in the Broder--Frieze--Upfal sparse-demand expander routing proof:

- **Balanced integral flow routing** (`PaperLib.ExpanderRouting.exists_short_balanced_paths`): given any finite commodity family `src, dst : ι → V` whose source and target vertex multiplicities are each bounded by `M` (`1 ≤ M`), a minimum-weight integral flow of arc capacity `⌈4 * M / β⌉₊` has two-sided residual breadth-first balls that each exceed `|V| / 2` within `R₀ = ⌈16 * G.maxDegree * log |V| / β⌉₊` hops, hence intersect to yield an augmenting residual path of length at most `2 * R₀`. Eliminating antiparallel arcs and directed cycles decomposes the minimum-weight flow into a bijection `π : Equiv.Perm ι` and simple paths `P i : G.Path (src i) (dst (π i))` of hop length at most `2 * R₀` and undirected edge congestion at most `⌈4 * M / β⌉₊`.
- **Expander diameter** (`PaperLib.ExpanderRouting.exists_short_path_of_le`): any two vertices are connected by a simple path of hop length at most `2 * R₀`.
- **Balanced matching paths** (`PaperLib.ExpanderRouting.exists_short_matching_paths_to_finset`): routes any `K` terminals `a : Fin K → V` of vertex multiplicity at most `s` (`1 ≤ s`) to a prescribed target set `R : Finset V` of size `K` via a bijection `x : Fin K → V` onto `R` with hop length at most `2 * R₀` and edge congestion at most `⌈4 * s / β⌉₊`.
- **Uniform-target multi-path routing** (`PaperLib.ExpanderRouting.exists_short_uniform_target_paths`): routes each terminal `a i` to `n = |V|` endpoints so that every vertex receives exactly `K` endpoints across all `i : Fin K`, with hop length at most `2 * R₀` and total edge count at most `⌈4 * n * s / β⌉₊`.

**Main declarations**

- `PaperLib.ExpanderRouting.exists_short_balanced_paths`
- `PaperLib.ExpanderRouting.exists_short_path_of_le`
- `PaperLib.ExpanderRouting.exists_short_matching_paths_to_finset`
- `PaperLib.ExpanderRouting.exists_short_uniform_target_paths`

**Literature-linked results**

- *theorem, close match* — Deterministic short-path balanced integral flow lemma on edge expanders and its diameter, prescribed-target matching, and uniform-target multi-path routing corollaries. (4 declarations; Broder, Frieze & Upfal 1999; Broder, Frieze & Upfal 1994; Hoory, Linial & Wigderson 2006)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Broder, Frieze & Upfal 1999](https://doi.org/10.1002/(sici)1098-2418(1999010)14:1<87::aid-rsa5>3.0.co;2-o), *Static and Dynamic Path Selection on Expander Graphs: A Random Walk Approach*; [Broder, Frieze & Upfal 1994](https://doi.org/10.1137/s0097539792232021), *Existence and Construction of Edge-Disjoint Paths on Expander Graphs*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Lazy Random-Walk Bridges and Bundle-LLL Path Selection on Edge Expanders

`PaperLib.Combinatorics.SpectralGraph.ExpanderRouting.LazyWalkBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExpanderRouting/LazyWalkBridge.lean) · 10 public theorems · 3 definitions · 1,288 lines

This module develops two probabilistic routing primitives on finite regular edge expanders:

1. **Graph BFS balls (`PaperLib.ExpanderRouting.graphBall`)**: closed hop-radius balls `graphBall G u r`, their characterization by walks of length at most `r`, symmetry, triangle inequality, and the `(d + 1) ^ r` volume bound on `d`-regular graphs.
2. **Lazy random-walk bridges (`PaperLib.ExpanderRouting.exists_lazy_walk_bridge`)**: given a finite `d`-regular `β`-edge-expander `G` (`2 ≤ d`, `0 < β`, `3 ≤ |V|`), constructs the `t`-step lazy walk kernel `P t u v` with mixing gap `γ = β ^ 2 / (4 d ^ 2)`, mixing horizon `T = ⌈2 log |V| / γ⌉₊`, and a bridge distribution `bridge x y : PMF (G.Path x y)` supported on simple paths of length at most `2 * T` whose expected traversal count on any edge `s(u, v) ∈ G.edgeFinset` is bounded by `(1 / d) * ∑ t < T, (P t x u + P t x v + P t y u + P t y v)`.
3. **Bundle sampling and symmetric Lovász Local Lemma rounding (`PaperLib.ExpanderRouting.exists_paths_of_pmf_family_lll`)**: converts an independent family of hop-bounded simple-path distributions into a deterministic simple-path selection with bounded edge congestion by first drawing bundles of size `r = ⌈4 log |V| / μ⌉₊` via Chernoff concentration and then selecting one path per commodity via the symmetric Lovász Local Lemma.

**Main declarations**

- `PaperLib.ExpanderRouting.graphBall`, `PaperLib.ExpanderRouting.mem_graphBall_zero`, `PaperLib.ExpanderRouting.mem_graphBall_succ`, `PaperLib.ExpanderRouting.mem_graphBall_self`, `PaperLib.ExpanderRouting.graphBall_mono`, `PaperLib.ExpanderRouting.mem_graphBall_iff_exists_walk`, `PaperLib.ExpanderRouting.mem_graphBall_symm`, `PaperLib.ExpanderRouting.mem_graphBall_trans`, `PaperLib.ExpanderRouting.card_graphBall_le`.
- `PaperLib.ExpanderRouting.exists_lazy_walk_bridge`.
- `PaperLib.ExpanderRouting.exists_paths_of_pmf_family_lll`.

**Literature-linked results**

- *theorem, close match* — Graph ball volume bounds, lazy random-walk bridge distributions with Cheeger mixing bounds, and bundle-sampling symmetric Lovász Local Lemma path selection. (10 declarations; Broder, Frieze & Upfal 1999; Hoory, Linial & Wigderson 2006)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Broder, Frieze & Upfal 1999](https://doi.org/10.1002/(sici)1098-2418(1999010)14:1<87::aid-rsa5>3.0.co;2-o), *Static and Dynamic Path Selection on Expander Graphs: A Random Walk Approach*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Random-Walk Sparse-Demand Expander Routing

`PaperLib.Combinatorics.SpectralGraph.ExpanderRouting.RandomWalkRouting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExpanderRouting/RandomWalkRouting.lean) · 1 public theorems · 1 definitions · 1,312 lines

This module proves the Broder--Frieze--Upfal sparse-demand expander routing theorem (`PaperLib.ExpanderRouting.broder_frieze_upfal_sparse_routing_proof`) unconditionally under standard Lean axioms (`{propext, Classical.choice, Quot.sound}`).

**Main declarations**

- `PaperLib.ExpanderRouting.broder_frieze_upfal_sparse_routing_proof`.

**Literature-linked results**

- *theorem, exact match* — Unconditional proof of the Broder-Frieze-Upfal logarithmic-hop sparse-demand random-walk routing theorem on regular edge expanders under standard Lean axioms. (1 declaration; Broder, Frieze & Upfal 1999; Broder, Frieze & Upfal 1994)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*; [Broder, Frieze & Upfal 1999](https://doi.org/10.1002/(sici)1098-2418(1999010)14:1<87::aid-rsa5>3.0.co;2-o), *Static and Dynamic Path Selection on Expander Graphs: A Random Walk Approach*; [Broder, Frieze & Upfal 1994](https://doi.org/10.1137/s0097539792232021), *Existence and Construction of Edge-Disjoint Paths on Expander Graphs*


### Probabilistic Alteration for Well-Spread Terminal Subsets on Expanders

`PaperLib.Combinatorics.SpectralGraph.ExpanderRouting.WellSpreadSubset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExpanderRouting/WellSpreadSubset.lean) · 2 public theorems · 1 definitions · 1,210 lines

This module proves the Stage 1 probabilistic alteration lemma (`PaperLib.ExpanderRouting.exists_well_spread_subset_threshold`) used in the Broder--Frieze--Upfal sparse-demand expander routing theorem, under standard Lean axioms.

**Main declarations**

- `PaperLib.ExpanderRouting.exists_linear_le_exp`
- `PaperLib.ExpanderRouting.exists_well_spread_subset_threshold`

**Literature-linked results**

- *theorem, close match* — Stage 1 probabilistic alteration lemma producing a well-spread terminal subset with bounded local ball multiplicity and bounded non-local random-walk load. (2 declarations; Broder, Frieze & Upfal 1999)

**Sources**: [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing*; [Dubhashi & Panconesi 2009](https://doi.org/10.1017/cbo9780511581274), *Concentration of Measure for the Analysis of Randomized Algorithms*; [Broder, Frieze & Upfal 1999](https://doi.org/10.1002/(sici)1098-2418(1999010)14:1<87::aid-rsa5>3.0.co;2-o), *Static and Dynamic Path Selection on Expander Graphs: A Random Walk Approach*


### Haemers Quotient Interlacing, Cvetković Inertia Bound, and Alon--Boppana Theorem

`PaperLib.Combinatorics.SpectralGraph.ExpanderToolkit.InterlacingAlonBoppana` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExpanderToolkit/InterlacingAlonBoppana.lean) · 26 public theorems · 6 definitions · 1,451 lines

This module develops spectral interlacing and eigenvalue bounds for finite simple graphs on `PaperLib.Analysis.Matrix.Interlacing`, `PaperLib.Combinatorics.SimpleGraph.Spectrum`, `PaperLib.Combinatorics.SpectralGraph.EquitableQuotient`, `PaperLib.Combinatorics.SpectralGraph.ExpanderToolkit.MixingHoffmanTanner`, `PaperLib.Combinatorics.SpectralGraph.RamanujanGraph`, `PaperLib.Combinatorics.SpectralGraph.SpectralRadius`, `PaperLib.LinearAlgebra.Matrix.HermitianPerturbation.InertiaHomotopy`, and `PaperLib.LinearAlgebra.Matrix.EquitablePartition`, under standard Lean axioms.

**Main declarations**

- **Equitable partitions and Haemers quotient interlacing**: `IsEquitablePartition`, `isEquitablePartition_iff_matrix`, `isEquitablePartition_of_simpleGraph`, `partitionQuotientMatrix`, `partitionQuotientMatrix_def`, `partitionQuotientMatrix_apply`, `symmPartitionQuotientMatrix`, `symmPartitionQuotientMatrix_def`, `symmPartitionQuotientMatrix_apply`, `isSymm_symmPartitionQuotientMatrix`, `isHermitian_symmPartitionQuotientMatrix`, `symmPartitionQuotientMatrix_eq_symmetrizedEquitableQuotient`, `charpoly_symmPartitionQuotientMatrix`, `haemers_quotient_interlacing`, `partitionQuotientMatrix_eq_of_isEquitablePartition`, `equitable_quotient_interlacing`, `equitable_quotient_roots_charpoly_le`.
- **Cauchy induced-subgraph interlacing and Cvetković inertia bound**: `embedding_subgraph_interlacing`, `induced_subgraph_interlacing`, `cvetkovic_inertia_independentSet_le`, `cvetkovic_inertia_indepNum_le`, `cvetkovic_matrix_inertia_indepNum_le`.
- **Alon--Boppana finite-diameter and asymptotic bounds**: `alon_boppana_of_dist_ge`, `alon_boppana_diameter_lowerBound`, `card_closedBall_le_moore`, `card_le_moore_of_diam_le`, `two_mul_add_two_le_diam_of_moore_lt`, `two_le_card_of_connected_of_isRegularOfDegree`, `alon_boppana_asymptotic_two_sqrt`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Cauchy eigenvalue interlacing, equitable quotient matrices, and Alon-Boppana spectral bounds. (26 declarations; Haemers 1995; Nilli 1991; Friedman 2008)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Nilli 1991](https://doi.org/10.1016/0012-365x(91)90112-f), *On the second eigenvalue of a graph*; [Friedman 2008](https://doi.org/10.1090/memo/0910), *A proof of Alon’s second eigenvalue conjecture and related problems*


### Expander Mixing Lemma, Bilu--Linial Converse, Hoffman Ratio Bound, Tanner Expansion, and Diameter

`PaperLib.Combinatorics.SpectralGraph.ExpanderToolkit.MixingHoffmanTanner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExpanderToolkit/MixingHoffmanTanner.lean) · 35 public theorems · 4 definitions · 1,439 lines

Flags: 2 formalization caveats

Spectral expander toolkit for finite regular and biregular bipartite graphs on `SimpleGraph.Spectrum`, `RamanujanGraph`, and `NormalizedCheeger` (standard Lean axioms).

**Main declarations**

- `orderedEdgesBetween`, `secondAbsEigenvalue`, `secondBipartiteEigenvalue`
- `expander_mixing_lemma`, `expander_mixing_lemma_weak`, `expander_mixing_biregular`, `bilu_linial_converse_secondAbsEigenvalue`
- `independentSet_le_of_expander_mixing`, `indepNum_le_of_expander_mixing`, `hoffman_ratio_independence_bound`, `hoffman_indepNum_le`, `hoffman_colorable_lowerBound`, `hoffman_chromaticNumber_lowerBound`
- `tanner_vertexExpansion_mul_ge`, `tanner_vertexExpansion_lowerBound`, `connected_of_secondAbsEigenvalue_lt`, `expander_diameter_upperBound`, sharpness witnesses

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Expander mixing lemma, Hoffman independence bound, and Tanner vertex expansion inequalities. (35 declarations; Tanner 1984; Bilu & Linial 2006; Krivelevich & Sudakov 2006; Haemers 1995)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Tanner 1984](https://doi.org/10.1137/0605030), *Explicit Concentrators from Generalized N-Gons*; [Bilu & Linial 2006](https://doi.org/10.1007/s00493-006-0029-7), *Lifts, Discrepancy and Nearly Optimal Spectral Gap*; [Krivelevich & Sudakov 2006](https://doi.org/10.1007/978-3-540-32439-3_10), *Pseudo-random Graphs*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*


### Canonical Spectral Extremal Conjectures for Clique-Free and Odd-Cycle-Forbidding Graphs

`PaperLib.Combinatorics.SpectralGraph.ExtremalConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExtremalConjectures.lean) · 18 public theorems · 6 definitions · 552 lines

Flags: states conjecture(s)

Formalizes three canonical open conjectures in spectral extremal graph theory together with their universe-polymorphic characterizations, unconditional base cases, and sharpness bounds under standard Lean axioms:

1. **Bollobás–Nikiforov Conjecture** (`SimpleGraph.BollobasNikiforovConjectureFor`, linked to `SimpleGraph.BollobasNikiforovConjecture` from `SquareSumConjecture`; Bollobás and Nikiforov, *J. Combin. Theory Ser. B* 97 (2007), 859–865, Conjecture 1): for every $K_{r+1}$-free graph $G$ of order $n \ge r + 1$ with $m$ edges, $\lambda_1(G)^2 + \lambda_2(G)^2 \le (1 - 1 / r) \cdot 2m$. Includes the equivalence with `SimpleGraph.BollobasNikiforovConjecture`, the unconditional base case $r = 1$, and the sharpness theorem showing that $K_r$ violates the bound when the order condition $n \ge r + 1$ is dropped.
2. **Odd-Cycle Subdivision Spectral Conjecture** (`SimpleGraph.OddCycleSubdivisionConjectureAt`, `SimpleGraph.OddCycleSubdivisionConjecture`; Li and Peng, *Electron. J. Combin.* 29(4) (2022), P4.10, Conjecture 5.1): for every non-bipartite finite simple graph $G$ forbidding $\{C_3, C_5, \ldots, C_{2k+1}\}$, $\rho(G) \le \rho(Q_{k, |E(G)|})$, with equality if and only if $|E(G)|$ is odd and $G[\mathrm{supp}(G)] \cong S_{2k-1}(K_{2, (|E(G)| - 2k + 1)/2})$.
3. **Spectral Booksize Conjecture** (`SimpleGraph.SpectralBookSizeConjecture`; Li and Peng, *Electron. J. Combin.* 29(4) (2022), P4.10, Conjecture 5.2): existence of $c > 0$ such that every graph $G$ with $\rho(G) \ge \sqrt{|E(G)|}$ whose non-isolated subgraph $G[\mathrm{supp}(G)]$ is not complete bipartite satisfies $\mathrm{bk}(G) \ge c \sqrt{|E(G)|}$, together with the sharpness bound $c \le 1 / \sqrt{3}$ certified by $K_3$.

**Main declarations**

- **Support-isomorphism helper**: `SimpleGraph.HasNoIsolatedVertices.induceSupportIso`.
- **Bollobás–Nikiforov conjecture**: `SimpleGraph.BollobasNikiforovConjectureFor`, `SimpleGraph.bollobasNikiforovConjectureFor_def`, `SimpleGraph.bollobasNikiforovConjectureFor_iff_fin`, `SimpleGraph.bollobasNikiforovConjecture_iff_forall_for`, `SimpleGraph.bollobasNikiforovConjectureFor_iff`, `SimpleGraph.bollobasNikiforovConjectureFor_one`, `SimpleGraph.not_bollobasNikiforov_bound_completeGraph`.
- **Odd-cycle subdivision spectral conjecture**: `SimpleGraph.OddCycleSubdivisionConjectureAt`, `SimpleGraph.oddCycleSubdivisionConjectureAt_def`, `SimpleGraph.oddCycleSubdivisionConjectureAt_iff_fin`, `SimpleGraph.OddCycleSubdivisionConjecture`, `SimpleGraph.oddCycleSubdivisionConjecture_def`, `SimpleGraph.oddCycleSubdivisionConjecture_iff`, `SimpleGraph.oddCycleSubdivisionConjectureAt_iff`, `SimpleGraph.OddCycleSubdivisionConjectureAt.eq_iff_of_hasNoIsolatedVertices`.
- **Spectral booksize conjecture**: `SimpleGraph.SpectralBookSizeConjecture`, `SimpleGraph.spectralBookSizeConjecture_def`, `SimpleGraph.spectralBookSizeConjecture_iff_fin`, `SimpleGraph.spectralBookSizeConjecture_iff`, `SimpleGraph.le_one_div_sqrt_three_of_spectralBookSize_witness`.

**Literature-linked results**

- *conjecture, exact match* — States the parameterized Bollobas-Nikiforov conjecture at parameter r asserting lambda_1(G)^2 + lambda_2(G)^2 &lt;= 2 * (1 - 1 / r) * |E(G)| for K_(r+1)-free simple graphs (proved only for r = 1 and open for r >= 2). (1 declaration; Nikiforov 2009; Zeng & Zhang 2025; Li & Peng 2022)
- *conjecture, exact match* — States the parameterized spectral extremal conjecture at parameter k for graphs without odd-cycle subdivisions. (1 declaration; Li & Peng 2022; Li & Peng 2022; Nikiforov 2007)
- *conjecture, exact match* — States the universal open spectral extremal conjecture for graphs forbidding odd-cycle subdivisions across all parameters k. (1 declaration; Li & Peng 2022; Li & Peng 2022; Nikiforov 2007)
- *conjecture, exact match* — States the open spectral book-size conjecture of Zhai-Lin relating adjacency spectral radius and book multiplicity in non-bipartite graphs. (1 declaration; Zhai & Lin 2022; Li & Peng 2022)
- *theorem, exact match* — Proves universe-polymorphic finite-type equivalences for BollobasNikiforovConjectureFor, its unconditional r = 1 base case, and failure of the bound on K_(r+1). (6 declarations; Nikiforov 2009; Zeng & Zhang 2025; Li & Peng 2022)
- *theorem, exact match* — Proves universe-polymorphic and Fin-type characterizations of OddCycleSubdivisionConjectureAt and OddCycleSubdivisionConjecture. (5 declarations; Li & Peng 2022; Li & Peng 2022; Nikiforov 2007)
- *theorem, exact match* — Proves support-restriction equivalence for isolated-free graphs and universe-polymorphic characterizations and sharpness witnesses for SpectralBookSizeConjecture. (7 declarations; Zhai & Lin 2022; Li & Peng 2022; Nikiforov 2007)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Nikiforov 2007](https://doi.org/10.1016/j.laa.2007.09.029), *A spectral condition for odd cycles in graphs*; [Zhai & Lin 2022](https://doi.org/10.1002/jgt.22883), *A strengthening of the spectral chromatic critical edge theorem: Books and theta graphs*; [Li & Peng 2022](https://doi.org/10.1016/j.disc.2022.112907), *The spectral radius of graphs with no intersecting odd cycles*; [Nikiforov 2009](https://doi.org/10.1016/j.laa.2009.01.002), *The maximum spectral radius of C 4 -free graphs of given order and size*; [Zeng & Zhang 2025](https://doi.org/10.1016/j.laa.2025.01.037), *A note on the Bollobás-Nikiforov conjecture*; [Li & Peng 2022](https://doi.org/10.37236/11236), *The Maximum Spectral Radius of Non-Bipartite Graphs Forbidding Short Odd Cycles*


### Structural Characterization of Maximum-Spread Graphs

`PaperLib.Combinatorics.SpectralGraph.ExtremalSpread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ExtremalSpread.lean) · 1 public theorems · 6 definitions · 1,497 lines

Vertex-cloning convexity, three-part equitable reduction, cubic Vieta elimination, and split-graph optimality proving that every sufficiently large finite simple graph maximizing `SimpleGraph.graphSpread` is isomorphic to `SimpleGraph.splitCliqueIndepJoin n` (`K_{⌊2n/3⌋} ∨ K̄_{⌈n/3⌉}`), completing the stability-to-exact proof of Theorem 1.1 of Breen, Riasanovsky, Tait, and Urschel (2022).

**Main declarations**

- `PaperLib.exists_forall_isMax_graphSpread_iso_splitCliqueIndepJoin`: there exists `N₀ ≥ 2` such that for every `n ≥ N₀`, every maximizer `G` of `SimpleGraph.graphSpread` on `Fin n` satisfies `Nonempty (G ≃g SimpleGraph.splitCliqueIndepJoin n)`.

**Literature-linked results**

- *theorem, exact match* — Vertex-cloning convexity, three-part equitable reduction, and split-graph optimality proving that every sufficiently large graph maximizing spectral spread is isomorphic to the canonical split graph K_{floor(2n/3)} v K-bar_{ceil(n/3)}. (1 declaration; Breen, Riasanovsky, Tait & Urschel 2022)

**Sources**: [Breen, Riasanovsky, Tait & Urschel 2022](https://doi.org/10.1090/cams/14), *Maximum spread of graphs and bipartite graphs*


### Closed Four-Walks, Degree Squares, and Spectral Four-Cycle Counting

`PaperLib.Combinatorics.SpectralGraph.FourCycleTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/FourCycleTrace.lean) · 40 public theorems · 5 definitions · 987 lines

This module connects unoriented $4$-cycle counts (`SimpleGraph.cycleCount G 4`), unlabelled and labelled subgraph copy counts of $C_4$ and $K_{1, 2}$, common-neighbor cardinalities `#(G.neighborFinset u ∩ G.neighborFinset v)`, the second degree moment `∑ v, G.degree v ^ 2`, and the fourth spectral moment `(G.adjMatrix ℝ ^ 4).trace = ∑ i, G.adjEigenvalues i ^ 4` on finite simple graphs (re-exporting the second-moment trace identities `SimpleGraph.trace_adjMatrix_sq_eq_two_mul_card_edgeFinset` and `SimpleGraph.sum_adjEigenvalues_sq_eq_two_mul_card_edgeFinset` from `PaperLib.Combinatorics.SimpleGraph.Energy`).

**Main declarations**

- **Four-cycle copy bridges and opposite-pair common-neighbor formulas**: `SimpleGraph.eight_mul_copyCount_cycleGraph_four_eq_labelledCopyCount`, `SimpleGraph.eight_mul_cycleCount_four_eq_labelledCopyCount_cycleGraph_four`, `SimpleGraph.cycleCount_four_eq_copyCount_cycleGraph_four`, `SimpleGraph.labelledCopyCount_cycleGraph_four_eq_two_mul_sum_choose_two`, `SimpleGraph.four_mul_cycleCount_four_eq_sum_choose_two`, `SimpleGraph.four_mul_copyCount_cycleGraph_four_eq_sum_choose_two`, `SimpleGraph.eight_mul_cycleCount_four_top`, `SimpleGraph.cycleCount_four_top`, `SimpleGraph.cycleCount_four_completeBipartiteGraph`.
- **Squared adjacency entries, cherry copies, and the second degree moment**: `SimpleGraph.adjMatrix_mul_self_apply`, `SimpleGraph.adjMatrix_sq_apply`, `SimpleGraph.adjMatrix_sq_apply_self`, `SimpleGraph.sum_offDiag_card_commonNeighbors_eq_two_mul_sum_choose_two`, `SimpleGraph.copyCount_completeBipartiteGraph_fin_one_two`, `SimpleGraph.sum_sq_degree_eq_two_mul_card_edgeFinset_add_two_mul_sum_choose_two`, `SimpleGraph.sum_sq_degree_eq_two_mul_card_edgeFinset_add_two_mul_copyCount`.
- **Closed four-walk trace and spectral four-cycle counting formula**: `SimpleGraph.sum_card_closedWalks_four_eq`, `SimpleGraph.trace_adjMatrix_pow_four_eq`, `SimpleGraph.trace_adjMatrix_pow_four_eq_copyCount`, `SimpleGraph.trace_adjMatrix_pow_four_eq_add_sum_sq_degree_sub`, `SimpleGraph.sum_adjEigenvalues_pow_four_eq`, `SimpleGraph.eight_mul_cycleCount_four_eq`, `SimpleGraph.eight_mul_copyCount_cycleGraph_four_eq`, `SimpleGraph.cycleCount_four_eq`, `SimpleGraph.copyCount_cycleGraph_four_eq`.
- **Spectral radius lower bounds on $c_4(G)$**: `SimpleGraph.adjSpectralRadius_pow_four_sub_le_eight_mul_cycleCount_four`, `SimpleGraph.le_cycleCount_four_of_adjSpectralRadius`, `SimpleGraph.le_copyCount_cycleGraph_four_of_adjSpectralRadius`, `SimpleGraph.IsBipartite.le_eight_mul_cycleCount_four`, `SimpleGraph.IsBipartite.le_cycleCount_four`, `SimpleGraph.IsBipartite.le_eight_mul_copyCount_cycleGraph_four`, `SimpleGraph.IsBipartite.le_copyCount_cycleGraph_four`.
- **Concrete `[Nontrivial]` and sharpness witnesses**: `SimpleGraph.cycleCount_four_cycleGraph_four`, `SimpleGraph.copyCount_cycleGraph_four_self`, `SimpleGraph.trace_adjMatrix_pow_four_cycleGraph_four`, `SimpleGraph.cycleCount_four_top_fin_four`, `SimpleGraph.trace_adjMatrix_pow_four_top_fin_four`, `SimpleGraph.eight_mul_cycleCount_four_lt_two_mul_adjSpectralRadius_top_fin_four`, `SimpleGraph.cycleCount_four_completeBipartiteGraph_fin_one_three`, `SimpleGraph.trace_adjMatrix_pow_four_completeBipartiteGraph_fin_one_three`.

**Literature-linked results**

- *theorem, exact match* — Proves combinatorial and spectral identities linking unoriented 4-cycle counts, labelled/unlabelled C4 and K(1,2) copy counts, common-neighbor sums, degree squares, and trace(A^4) = sum lambda_i^4, yielding spectral C4 lower bounds. (40 declarations; Kleitman & Winston 1982; Nikiforov 2009; Firke, Kosek, Nash & Williford 2013)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Kleitman & Winston 1982](https://doi.org/10.1016/0012-365x(82)90204-7), *On the number of graphs without 4-cycles*; [Nikiforov 2009](https://doi.org/10.1016/j.laa.2009.01.002), *The maximum spectral radius of C 4 -free graphs of given order and size*; [Firke, Kosek, Nash & Williford 2013](https://doi.org/10.1016/j.jctb.2013.01.001), *Extremal graphs without 4-cycles*


### Fourth-Moment Bounds and Discrete Fourier Selection on Cyclic Groups

`PaperLib.Combinatorics.SpectralGraph.FourthMomentFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/FourthMomentFourier.lean) · 11 public theorems · 1 definitions · 1,473 lines

This module provides reusable fourth-moment concentration lemmas for subsets, permutations, and random sign assignments, together with the 1-dimensional discrete Fourier kernel `SimpleGraph.zExp` on `ZMod R`, Plancherel's identity, and the deterministic fourth-moment selection theorem `SimpleGraph.exists_perm_and_signs_fourier_bound` used to couple Gabber–Galil permutations over odd cyclic groups `ZMod (2 * (k * s) + 1)`.

**Main declarations**

- `SimpleGraph.zExp`, `SimpleGraph.zExp_zero`, `SimpleGraph.zExp_intCast`, `SimpleGraph.zExp_natCast`, `SimpleGraph.zExp_add`, `SimpleGraph.zExp_neg`, `SimpleGraph.zExp_sub`: complex exponential character on `ZMod R`.
- `SimpleGraph.sum_zExp_eq_zero`, `SimpleGraph.zExp_plancherel`: character orthogonality and Plancherel's identity on `ZMod R`.
- `SimpleGraph.exists_perm_and_signs_fourier_bound`: deterministic existence of a permutation `σ` and sign map `η` whose block exponential sums are bounded by `ε * s` at every nonzero frequency.
- `SimpleGraph.zExp_witness_mod_three`: concrete `[Nontrivial]` non-vacuity witness on `ZMod 3`.

**Literature-linked results**

- *theorem, close match* — Proves character orthogonality, Plancherel identity on ZMod R, and deterministic fourth-moment selection of permutations and sign assignments bounding block exponential sums for cyclic expander couplings. (11 declarations; Alon, Galil & Milman 1987; Alon & Lubetzky 2006; Hoory, Linial & Wigderson 2006)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Terras 2010](https://doi.org/10.1017/cbo9780511760426), *Zeta Functions of Graphs*; [Alon, Galil & Milman 1987](https://doi.org/10.1016/0196-6774(87)90014-9), *Better expanders and superconcentrators*; [Alon & Lubetzky 2006](https://doi.org/10.1109/tit.2006.872856), *The Shannon capacity of a graph and the independence numbers of its powers*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Fractional Strong Powers and Fractional Graph Capacity

`PaperLib.Combinatorics.SpectralGraph.FractionalCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/FractionalCapacity.lean) · 32 public theorems · 5 definitions · 456 lines

Flags: 3 formalization caveats

This module develops Hamming-constrained strong graph powers $G(r, k)$, the $\gamma$-fractional zero-error capacities $\Theta_\gamma(G)$ (under both floor and ceiling rounding conventions), and the degree-based fractional lower-bound density function $f(\gamma, x)$:

1. **Hamming-constrained strong graph powers (`SimpleGraph.fracStrongPow`)**: On vertex set `Fin r → V`, two tuples are adjacent iff they are adjacent in `G.strongPow r` and differ in at most `k` coordinates (`hammingDist u v ≤ k`), with decidable adjacency, monotonicity in both `G` and `k`, agreement with `G.strongPow r` for `r ≤ k`, isomorphism congruence `SimpleGraph.fracStrongPowCongr`, and vanishing on `⊥`.
2. **Fractional graph capacities (`SimpleGraph.fracCapacity`, `SimpleGraph.fracCapacityCeil`)**: The suprema $\sup_{r \ge 1/\gamma} \alpha(G(r, \lfloor \gamma r \rfloor))^{1/r}$ and $\sup_{r \ge 1/\gamma} \alpha(G(r, \lceil \gamma r \rceil))^{1/r}$, establishing boundedness above, nonnegativity, vertex-cardinality upper bounds, comparison between ceiling and floor conventions, reduction to `SimpleGraph.shannonCapacity` at $\gamma = 1$, graph-isomorphism invariance, and subgraph antitonicity.
3. **Fractional lower-bound density function (`SimpleGraph.fracLowerBoundFn`)**: The piecewise entropy-power density function $f(\gamma, x)$, positivity, antitonicity on $(0, \infty)$, evaluation at $\gamma = 1$, and simplification for $0 < \gamma \le 1/2$ and $x \ge 1$.

**Main declarations**

- `SimpleGraph.fracStrongPow`, `SimpleGraph.fracStrongPow_adj`, `SimpleGraph.fracStrongPow_def`, `SimpleGraph.instDecidableRelFracStrongPowAdj`, `SimpleGraph.fracStrongPow_mono`, `SimpleGraph.fracStrongPow_le_strongPow`, `SimpleGraph.fracStrongPow_eq_strongPow_of_le`, `SimpleGraph.fracStrongPow_self_eq_strongPow`, `SimpleGraph.fracStrongPowCongr`, `SimpleGraph.fracStrongPowCongr_toEquiv`, `SimpleGraph.fracStrongPowCongr_apply`, `SimpleGraph.fracStrongPowCongr_symm_apply`, `SimpleGraph.fracStrongPow_bot`.
- `SimpleGraph.fracCapacity`, `SimpleGraph.fracCapacity_def`, `SimpleGraph.fracCapacityCeil`, `SimpleGraph.fracCapacityCeil_def`, `SimpleGraph.bddAbove_fracCapacity_set`, `SimpleGraph.bddAbove_fracCapacityCeil_set`, `SimpleGraph.fracCapacity_nonneg`, `SimpleGraph.fracCapacityCeil_nonneg`, `SimpleGraph.fracCapacity_le_card`, `SimpleGraph.fracCapacityCeil_le_card`, `SimpleGraph.fracCapacityCeil_le_fracCapacity`, `SimpleGraph.fracCapacity_one_eq_shannonCapacity`, `SimpleGraph.fracCapacityCeil_one_eq_shannonCapacity`, `SimpleGraph.fracCapacity_eq_of_iso`, `SimpleGraph.fracCapacityCeil_eq_of_iso`, `SimpleGraph.fracCapacity_anti`, `SimpleGraph.fracCapacityCeil_anti`, `SimpleGraph.indepNum_rpow_le_fracCapacity`, `SimpleGraph.indepNum_rpow_le_fracCapacityCeil`.
- `SimpleGraph.fracLowerBoundFn`, `SimpleGraph.fracLowerBoundFn_def`, `SimpleGraph.fracLowerBoundFn_pos`, `SimpleGraph.fracLowerBoundFn_antitoneOn`, `SimpleGraph.fracLowerBoundFn_one`, `SimpleGraph.fracLowerBoundFn_eq_of_le_half`.

**Literature-linked results**

- *theorem, close match* — Proves basic properties of Hamming-constrained strong powers, boundedness and subgraph antitonicity of fractional capacities, reduction to Shannon capacity at gamma = 1, and monotonicity of fracLowerBoundFn. (32 declarations; Lovász 1979; Alon 1998; Sason 2023; Alon & Lubetzky 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Alon 1998](https://doi.org/10.1007/pl00009824), *The Shannon Capacity of a Union*; [Sason 2023](https://doi.org/10.3390/e25010104), *Observations on the Lovász θ-Function, Graph Capacity, Eigenvalues, and Strong Products*; [Alon & Lubetzky 2006](https://doi.org/10.1109/tit.2006.872856), *The Shannon capacity of a graph and the independence numbers of its powers*


### Degree Lower Bounds for Fractional Graph Capacity

`PaperLib.Combinatorics.SpectralGraph.FractionalCapacityDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/FractionalCapacityDegree.lean) · 11 public theorems · 0 definitions · 578 lines

This module establishes degree-based lower bounds on the $\gamma$-fractional zero-error capacities `SimpleGraph.fracCapacityCeil` and `SimpleGraph.fracCapacity`:

1. **Closed-neighborhood counting and degree bounds in $G(r, k)$**: Exact closed-neighborhood sum $\sum_{u \in V^r} (\deg_{G(r, k)}(u) + 1) = |V|^r \sum_{j=0}^k \binom{r}{j} \bar{d}(G)^j$ (`SimpleGraph.sum_card_closedNeighborFinset_fracStrongPow_eq`) and the pointwise maximum-degree bound `SimpleGraph.degree_fracStrongPow_add_one_le`.
2. **Chernoff Hamming-ball bound and greedy independent-set extraction**: The exponential upper bound $\sum_{j=0}^k \binom{r}{j} x^j \le (2^{H_2(\gamma)} x^\gamma)^r$ for $k \le \gamma r$ and $0 < \gamma < x / (x + 1)$ (`SimpleGraph.sum_choose_mul_pow_le_rpow_qaryEntropyBase`), and greedy extraction of an independent set $D \subseteq A$ of cardinality $|D| \ge |A| / B$ whenever every vertex in $A$ has closed-neighborhood size at most $B$ (`SimpleGraph.exists_isIndepSet_subset_card_mul_ge`).
3. **Average-degree and connected-graph lower bounds**: The general lower bound $|V| \cdot f(\gamma, \bar{d}(G)) \le \Theta_\gamma^{\mathrm{ceil}}(G) \le \Theta_\gamma(G)$ for graphs with positive average degree, its strengthening to $|V| \cdot \max\{f(\gamma, \bar{d}(G)), f(\gamma, \Delta(G)), f(\gamma, |V| - 1)\}$ for connected graphs on at least $3$ vertices, and the simplified entropy-power form for $0 < \gamma \le 1 / 2$.

**Main declarations**

- `SimpleGraph.sum_card_closedNeighborFinset_fracStrongPow_eq`, `SimpleGraph.degree_fracStrongPow_add_one_le`, `SimpleGraph.sum_choose_mul_pow_le_rpow_qaryEntropyBase`, `SimpleGraph.exists_isIndepSet_subset_card_mul_ge`.
- `SimpleGraph.card_mul_fracLowerBoundFn_avgDegree_le_fracCapacityCeil`, `SimpleGraph.card_mul_fracLowerBoundFn_avgDegree_le_fracCapacity`, `SimpleGraph.one_le_avgDegree_of_connected`, `SimpleGraph.fracCapacityCeil_lower_bound_of_connected`, `SimpleGraph.fracCapacity_lower_bound_of_connected`, `SimpleGraph.fracCapacityCeil_lower_bound_of_le_half`, `SimpleGraph.fracCapacity_lower_bound_of_le_half`.

**Literature-linked results**

- *theorem, close match* — Proves closed-neighborhood degree bounds in Hamming-constrained strong powers G(r, k) and q-ary entropy lower bounds on fractional capacities in terms of average graph degree. (11 declarations; Sason 2023; Lovász 1979; Alon 1998)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Sason 2023](https://doi.org/10.3390/e25010104), *Observations on the Lovász θ-Function, Graph Capacity, Eigenvalues, and Strong Products*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Alon 1998](https://doi.org/10.1007/pl00009824), *The Shannon Capacity of a Union*


### Shannon-Capacity Upper Bounds, Boundary Limits, and Connected-Graph Sandwich

`PaperLib.Combinatorics.SpectralGraph.FractionalCapacityUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/FractionalCapacityUpper.lean) · 13 public theorems · 0 definitions · 463 lines

This module establishes Shannon-capacity upper bounds, small-$\gamma$ boundary limits, Turán / Caro–Wei average-degree bounds, and combined two-sided connected-graph bounds for fractional graph capacities:

1. **Recursive and Shannon-capacity upper bounds**: The one-step fiber bound $\alpha(G(r + 1, d)) \le |V|\,\alpha(G(r, d))$ (`SimpleGraph.fracStrongPow_indepNum_succ_le`), the iterated bound $\alpha(G(r, d)) \le |V|^{r - d}\,\alpha(G^{\boxtimes d})$ (`SimpleGraph.fracStrongPow_indepNum_le`), the single-block Shannon capacity bound (`SimpleGraph.fracStrongPow_indepNum_rpow_le`), the ceiling-rounded capacity upper bound $\Theta_\gamma^{\mathrm{ceil}}(G) \le |V|\,(\Theta(G) / |V|)^\gamma$ (`SimpleGraph.fracCapacityCeil_le_shannonCapacity`), the exact-integer-radius bound for floor rounding (`SimpleGraph.fracStrongPow_floor_indepNum_rpow_le_of_mul_eq_nat`), and the asymptotic `Filter.limsup` upper bound (`SimpleGraph.limsup_fracCapacity_le_shannonCapacity`).
2. **Right-hand limit at $\gamma = 0$ and Caro–Wei bounds**: Convergence $\lim_{\gamma \to 0^+} \Theta_\gamma^{\mathrm{ceil}}(G) = \lim_{\gamma \to 0^+} \Theta_\gamma(G) = |V|$ (`SimpleGraph.tendsto_fracCapacityCeil_zero_right`, `SimpleGraph.tendsto_fracCapacity_zero_right`), together with the average-degree independence and Shannon capacity bounds $|V| / (\bar{d}(G) + 1) \le \alpha(G) \le \Theta(G)$ (`SimpleGraph.card_div_one_add_avgDegree_le_indepNum`, `SimpleGraph.card_div_one_add_avgDegree_le_shannonCapacity`).
3. **Combined connected-graph theorems and concrete witness**: Two-sided bounds on connected graphs with $|V| \ge 3$ (`SimpleGraph.fracCapacityCeil_bounds_of_connected`, `SimpleGraph.fracCapacity_bounds_of_connected`) and an explicit witness on `cycleGraph 5` (`SimpleGraph.exists_connected_fracCapacity_bounds_witness`).

**Main declarations**

- `SimpleGraph.fracStrongPow_indepNum_succ_le`, `SimpleGraph.fracStrongPow_indepNum_le`, `SimpleGraph.fracStrongPow_indepNum_rpow_le`, `SimpleGraph.fracCapacityCeil_le_shannonCapacity`, `SimpleGraph.fracStrongPow_floor_indepNum_rpow_le_of_mul_eq_nat`, `SimpleGraph.limsup_fracCapacity_le_shannonCapacity`.
- `SimpleGraph.tendsto_fracCapacityCeil_zero_right`, `SimpleGraph.tendsto_fracCapacity_zero_right`, `SimpleGraph.card_div_one_add_avgDegree_le_indepNum`, `SimpleGraph.card_div_one_add_avgDegree_le_shannonCapacity`.
- `SimpleGraph.fracCapacityCeil_bounds_of_connected`, `SimpleGraph.fracCapacity_bounds_of_connected`, `SimpleGraph.exists_connected_fracCapacity_bounds_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Shannon-capacity upper bounds, right-hand boundary convergence as gamma -> 0+, Caro-Wei average-degree lower bounds, and two-sided connected-graph capacity sandwiches. (13 declarations; Sason 2023; Lovász 1979; Alon & Lubetzky 2006)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Sason 2023](https://doi.org/10.3390/e25010104), *Observations on the Lovász θ-Function, Graph Capacity, Eigenvalues, and Strong Products*; [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Alon & Lubetzky 2006](https://doi.org/10.1109/tit.2006.872856), *The Shannon capacity of a graph and the independence numbers of its powers*


### Gabber–Galil Spectral Gap and Iterated Permutation Operators

`PaperLib.Combinatorics.SpectralGraph.GabberGalil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GabberGalil.lean) · 13 public theorems · 12 definitions · 1,483 lines

This module formalizes the 8-permutation Margulis–Gabber–Galil family on `(ZMod m)^2` for every modulus $m \ge 1$, proves the explicit discrete Fourier spectral bound $\|M|_{\mathbf{1}^\perp}\| \le \frac{199}{25} < 8$, and extends it to $t$-fold iterated permutation families of degree $8^t$ with operator norm at most $(199/200)^t \cdot 8^t$ on mean-zero vectors.

**Main declarations**

- `SimpleGraph.ggPerm`, `SimpleGraph.ggInv`: the 8 Margulis–Gabber–Galil permutations on `ZMod m × ZMod m` paired under inversion.
- `SimpleGraph.ggOp`: the symmetric 8-regular linear operator on `ZMod m × ZMod m → ℂ`.
- `SimpleGraph.ggOp_inner_abs_le`, `SimpleGraph.ggOp_norm_sq_le`: mean-zero quadratic-form and $L^2$-contraction bounds `‖ggOp m f‖₂^2 ≤ (199 / 25)^2 * ‖f‖₂^2`.
- `SimpleGraph.ggPowPerm`, `SimpleGraph.ggPowInv`, `SimpleGraph.ggPowOp`: $t$-fold iterated permutation family on `Fin t → Fin 8` (of cardinality `8 ^ t`) closed under inversion, with `SimpleGraph.ggPowOp_norm_sq_le`.
- `SimpleGraph.ggOp_witness_mod_five`: concrete non-vacuity and spectral-gap witness on `ZMod 5 × ZMod 5`.

**Literature-linked results**

- *theorem, exact match* — Proves involution pairings, explicit L2 contraction bound ||M|_1^perp|| &lt;= 199 / 25 &lt; 8 via discrete 2D Fourier analysis, and iterated spectral gap contraction. (13 declarations; Gabber & Galil 1979; Alon, Galil & Milman 1987; Hoory, Linial & Wigderson 2006)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Terras 2010](https://doi.org/10.1017/cbo9780511760426), *Zeta Functions of Graphs*; [Gabber & Galil 1979](https://doi.org/10.1109/sfcs.1979.16), *Explicit constructions of linear size superconcentrators*; [Alon, Galil & Milman 1987](https://doi.org/10.1016/0196-6774(87)90014-9), *Better expanders and superconcentrators*; [Hoory, Linial & Wigderson 2006](https://doi.org/10.1090/s0273-0979-06-01126-8), *Expander graphs and their applications*


### Explicit 8-Regular Gabber-Galil Expander Spectral Gap

`PaperLib.Combinatorics.SpectralGraph.GabberGalilExpander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GabberGalilExpander.lean) · 83 public theorems · 25 definitions · 1,419 lines

This module defines the explicit 8-regular undirected (and bipartite double-cover) Gabber-Galil graph on the discrete 2-torus `(ZMod m) × (ZMod m)` generated by the four affine shears `(x, y) ↦ (x + y, y)`, `(x, y) ↦ (x + y + 1, y)`, `(x, y) ↦ (x, y + x)`, `(x, y) ↦ (x, y + x + 1)` together with their inverses.

**Public declarations** (extracted from source; the module docstring lists none)

`Vertex`, `shearX1`, `shearX2`, `shearY1`, `shearY2`, `neighborMap`, `invIdx`, `adjOp`, `normAdjOp`, `laplacianOp`, `normLaplacianOp`, `innerProd`, `l2NormSq`, `IsMeanZero`, `char1D`, `char2D`, `dft2D`, `dualShear1`, `dualShear2`, `torusDist`, `toTorus`, `torusMax`, `torusMin`, `edgeWeight`, `torusWeight`, `torusWeight_le_twenty_three_thirds`, `spectral_quadratic_bound`, `spectral_l2_norm_bound`, `bipartite_bilinear_bound`, `normAdjOp_quadratic_bound`, `normAdjOp_l2_norm_bound`, `laplacian_spectral_gap`, `normLaplacian_spectral_gap`, `real_adjOp_quadratic_bound`, `real_laplacian_spectral_gap`, `real_poincare_inequality`

**Sources**: [Gabber & Galil 1981](https://doi.org/10.1016/0022-0000(81)90040-4), *Explicit constructions of linear-sized superconcentrators*


### Unitary Matrix Representations of Gain Graphs and `π`-Cospectrality

`PaperLib.Combinatorics.SpectralGraph.GainRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GainRepresentation.lean) · 57 public theorems · 10 definitions · 1,205 lines

Representation-theoretic spectral theory for `G`-gain graphs extending `PaperLib.Combinatorics.SpectralGraph.GainSwitching`:

1. **Block extensions and canonical unitary representations (`MonoidAlgebra.repMatrix`, `Matrix.trivialUnitary`, `Matrix.permUnitary`, `Circle.toUnitaryMatrix`, `Matrix.rootsOfUnityUnitary`)**:
- Lifts a matrix unitary representation `π : G →* Matrix.unitaryGroup κ R` via `MonoidAlgebra.liftUnitary R π` and extends it entrywise to block matrices `MonoidAlgebra.repMatrix R π : Matrix V₁ V₂ (MonoidAlgebra R G) → Matrix (V₁ × κ) (V₂ × κ) R`, preserving matrix algebraic operations (`zero`, `one`, `add`, `sub`, `mul`, `pow`, conjugate transpose, Hermitianity, and submatrices) as well as conjugacy-class trace factoring.
- Provides the trivial unitary representation (`Matrix.trivialUnitary`), the symmetric-group permutation matrix representation (`Matrix.permUnitary`), the one-dimensional `Circle` identical representation (`Circle.toUnitaryMatrix`), and its restriction `Matrix.rootsOfUnityUnitary n` to `rootsOfUnity n ℂ`.
2. **Represented adjacency matrices and `π`-cospectrality (`GainGraph.repAdjMatrix`, `GainGraph.ArePiCospectral`)**:
- Proves Hermitianity of `Γ.repAdjMatrix R π` ([CDD2021, Proposition 3.4]).
- Defines `Γ₁.ArePiCospectral Γ₂ π` by equality of characteristic polynomials, develops equivalence-relation laws (`refl`, `symm`, `trans`), conjugation invariance (`arePiCospectral_of_conj`, `arePiCospectral_of_conj_monoidAlgebra`), and specialization to ordinary graph cospectrality via `Matrix.trivialUnitary` (`arePiCospectral_trivialUnitary_iff`).
3. **Newton identities and spectral-moment equivalence (`Matrix.IsHermitian.charpoly_eq_iff_trace_pow_eq`)**:
- Proves from `MvPolynomial.mul_esymm_eq_sum` that two Hermitian matrices over `[RCLike 𝕜]` have equal characteristic polynomials if and only if they have equal size and equal power traces for all `h ≥ 1`, yielding `GainGraph.arePiCospectral_iff_trace_pow_eq`.
4. **Cavaleri–Donno completeness (`GainGraph.areGCospectral_iff_forall_unitary_fin`, [CD2022, Theorem 4.14])**:
- Shows `AreGCospectral.arePiCospectral` for every group `G` (finite or infinite) and every unitary matrix representation `π`, as well as `AreSwitchingIso.arePiCospectral`.
- For finite groups `G`, unitarizes a complete family of irreducible complex representations from `TauCeti.exists_irreducible_family_conjClasses` via `ContRepresentation.exists_isUnitary_congr_of_finite` and applies character completeness (`TauCeti.ClassFunction.eq_of_forall_characterPairing_ofCharacter_eq`) to prove that `π`-cospectrality for all finite-dimensional unitary representations implies `G`-cospectrality.
5. **Non-vacuity and separation witnesses**:
- Concrete witnesses on `K₃` over `Equiv.Perm (Fin 3)` and `rootsOfUnity 4 ℂ` separating `trivialUnitary`-cospectrality from `permUnitary`/`rootsOfUnityUnitary`-cospectrality and `G`-cospectrality.

**Main declarations**

- `Matrix.trivialUnitary`, `Matrix.permUnitary`, `Circle.toUnitaryMatrix`, `Circle.ofRootsOfUnity`, `Matrix.rootsOfUnityUnitary`.
- `MonoidAlgebra.unitaryClassChar`, `MonoidAlgebra.repMatrix`, `MonoidAlgebra.repMatrix_mul`, `MonoidAlgebra.repMatrix_pow`, `MonoidAlgebra.repMatrix_conjTranspose`, `MonoidAlgebra.repMatrix_submatrix`, `MonoidAlgebra.repMatrix_reindex`, `MonoidAlgebra.trace_repMatrix`.
- `SimpleGraph.GainGraph.repAdjMatrix`, `SimpleGraph.GainGraph.isHermitian_repAdjMatrix`, `SimpleGraph.GainGraph.ArePiCospectral`, `SimpleGraph.GainGraph.arePiCospectral_of_conj`, `SimpleGraph.GainGraph.arePiCospectral_of_conj_monoidAlgebra`, `SimpleGraph.GainGraph.AreSwitchingIso.arePiCospectral`.
- `Matrix.IsHermitian.charpoly_eq_iff_trace_pow_eq`, `SimpleGraph.GainGraph.arePiCospectral_iff_trace_pow_eq`.
- `SimpleGraph.GainGraph.AreGCospectral.arePiCospectral`, `SimpleGraph.GainGraph.areGCospectral_of_forall_unitary`, `SimpleGraph.GainGraph.areGCospectral_iff_forall_unitary_fin`.
- `SimpleGraph.GainGraph.arePiCospectral_trivial_and_not_perm_fin_three`, `SimpleGraph.GainGraph.rootsOfUnity_four_repAdjMatrix_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves trace-power and characteristic-polynomial criteria for pi-cospectrality and bridges G-cospectrality to simultaneous pi-cospectrality across all finite unitary representations. (57 declarations; Reff 2012; Cavaleri, D'Angeli & Donno 2020; Cavaleri & Donno 2022; Zaslavsky 2018)

**Sources**: [Terras 2010](https://doi.org/10.1017/cbo9780511760426), *Zeta Functions of Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Reff 2012](https://doi.org/10.1016/j.laa.2011.10.021), *Spectral properties of complex unit gain graphs*; [Cavaleri, D'Angeli & Donno 2020](https://doi.org/10.1016/j.laa.2020.11.009), *Gain-line graphs via G-phases and group representations*; [Cavaleri & Donno 2022](https://doi.org/10.1515/spma-2022-0169), *On cospectrality of gain graphs*; [Zaslavsky 2018](https://doi.org/10.37236/29), *A Mathematical Bibliography of Signed and Gain Graphs and Allied Areas*


### Gain Graphs, Switching Isomorphisms, `G`-Cospectrality, and WQH Block Invariance

`PaperLib.Combinatorics.SpectralGraph.GainSwitching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GainSwitching.lean) · 96 public theorems · 11 definitions · 1,489 lines

Flags: 1 formalization caveat

Foundations for `G`-gain graphs over simple graphs, vertex-potential switching, switching isomorphisms, group-algebra adjacency matrices, conjugacy-class spectral moments (`G`-cospectrality), and the Wang–Qiu–Hu (WQH) reflection block invariance lemma:

1. **Gain graphs and potential switching (`SimpleGraph.GainGraph`)**:
- `SimpleGraph.GainGraph`: simple graph `graph : SimpleGraph V` together with a dart labelling `gain : graph.Dart → G` satisfying `gain d.symm = (gain d)⁻¹`, bridging to `TauCeti.SerreGraph.IsGainAssignment` (`GainGraph.isGainAssignment`) and reusing `SimpleGraph.Iso.mapDart` from `PaperLib.Combinatorics.SurfaceEmbedding.Iso`.
- `GainGraph.switch` and `GainGraph.AreSwitchingIso`: vertex-potential switching via `TauCeti.SerreGraph.switchGain`, equivalence-relation laws (`refl`, `symm`, `trans`), and equivalence with `TauCeti.SerreGraph.IsSwitchingEquiv`.
2. **Walk gains and `R[G]`-valued adjacency matrices (`GainGraph.walkGain`, `GainGraph.adjMatrix`)**:
- Multiplicative walk-gain calculus (`walkGain_nil`, `walkGain_cons`, `walkGain_append`, `walkGain_reverse`, `walkGain_switch`).
- Hermitian adjacency matrix `Γ.adjMatrix R : Matrix V V (MonoidAlgebra R G)` under `open scoped GroupStarAlgebra` (`isHermitian_adjMatrix`), switching conjugation (`adjMatrix_switch`), matrix characterization of switching isomorphism (`areSwitchingIso_iff_exists_perm_diag`), and walk-gain expansion of matrix powers (`adjMatrix_pow_apply`).
3. **`G`-cospectrality and conjugacy-class trace invariance (`Matrix.AreGCospectral`, `GainGraph.AreGCospectral`)**:
- Conjugation invariance of `classTraceLinearMap R G (Matrix.trace ·)` (`Matrix.classTraceLinearMap_trace_mul_comm`) and `Matrix.areGCospectral_of_conj` / `GainGraph.areGCospectral_of_conj` ([CDS2022, Lemma 2.6]), implying that switching-isomorphic gain graphs are `G`-cospectral (`AreSwitchingIso.areGCospectral`).
4. **WQH reflection block matrices (`Matrix.wqhBlock`)**:
- Symmetric involutive reflection block `wqhBlock ι α` on `ι ⊕ ι` over any ring `α` with `Module ℚ α` (`wqhBlock_transpose`, `isHermitian_wqhBlock`, `wqhBlock_mul_self`, `map_wqhBlock`), rectangular boundary formulas, and `wqhBlock_mul_conj_eq`.
5. **Non-vacuity and separation witnesses**:
- Non-trivial switching-isomorphic and non-`G`-cospectral gain-graph witnesses over `Equiv.Perm (Fin 3)`, and a non-trivial WQH block invariance witness over `ℂ`.

**Main declarations**

- `SimpleGraph.GainGraph`, `SimpleGraph.GainGraph.isGainAssignment`, `SimpleGraph.GainGraph.ofIsGainAssignment`, `SimpleGraph.GainGraph.trivial`, `SimpleGraph.GainGraph.switch`, `SimpleGraph.GainGraph.AreSwitchingIso`, `SimpleGraph.GainGraph.areSwitchingIso_iff_isSwitchingEquiv`.
- `SimpleGraph.GainGraph.walkGain`, `SimpleGraph.GainGraph.adjMatrix`, `SimpleGraph.GainGraph.isHermitian_adjMatrix`, `SimpleGraph.GainGraph.adjMatrix_trivial`, `SimpleGraph.GainGraph.adjMatrix_switch`, `SimpleGraph.GainGraph.areSwitchingIso_iff_exists_perm_diag`, `SimpleGraph.GainGraph.adjMatrix_pow_apply`, `SimpleGraph.GainGraph.classTraceLinearMap_trace_adjMatrix_pow`.
- `Matrix.AreGCospectral`, `Matrix.classTraceLinearMap_trace_mul_comm`, `Matrix.areGCospectral_of_conj`, `SimpleGraph.GainGraph.AreGCospectral`, `SimpleGraph.GainGraph.areGCospectral_of_conj`, `SimpleGraph.GainGraph.AreSwitchingIso.areGCospectral`, `SimpleGraph.GainGraph.areGCospectral_iff_walkGain`, `SimpleGraph.GainGraph.areGCospectral_iff_areGCospectral_ring`.
- `Matrix.wqhBlock`, `Matrix.isHermitian_wqhBlock`, `Matrix.wqhBlock_mul_self`, `Matrix.map_wqhBlock`, `Matrix.wqhBlock_mul_conj_eq`.
- `SimpleGraph.GainGraph.switchingIso_witness_fin_three`, `SimpleGraph.GainGraph.not_areGCospectral_fin_three`, `Matrix.wqhBlock_mul_conj_eq_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves switching invariance of walk gains and adjacency spectra, conjugacy-class trace-moment equivalence of G-cospectrality, and Wang-Qiu-Hu orthogonal block conjugation identities. (96 declarations; Reff 2012; Zaslavsky 2018; Cavaleri & Donno 2022; Wang, Qiu & Hu 2018)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Reff 2012](https://doi.org/10.1016/j.laa.2011.10.021), *Spectral properties of complex unit gain graphs*; [Zaslavsky 2018](https://doi.org/10.37236/29), *A Mathematical Bibliography of Signed and Gain Graphs and Allied Areas*; [Cavaleri & Donno 2022](https://doi.org/10.1515/spma-2022-0169), *On cospectrality of gain graphs*; [Wang, Qiu & Hu 2018](https://doi.org/10.1016/j.laa.2018.10.027), *Cospectral graphs, GM-switching and regular rational orthogonal matrices of level p*


### Weighted Pure Simplicial Complexes and Garland's Local-to-Global Identities

`PaperLib.Combinatorics.SpectralGraph.GarlandLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GarlandLocalization.lean) · 59 public theorems · 18 definitions · 1,389 lines

This module develops finite weighted pure `d`-dimensional simplicial complexes, their link distributions, higher-order random walk operators (down, up, down-up, up-down, and non-lazy upper walks), and Garland's local-to-global inner-product, Dirichlet form, and variance localization identities over links.

**Main definitions**

- `WeightedPureComplex`: finite weighted pure `d`-dimensional simplicial complex with strictly positive facet weights.
- `WeightedPureComplex.faces`, `WeightedPureComplex.prob`: `r`-element faces and induced probability distribution `π_r`.
- `WeightedPureComplex.downOp`, `WeightedPureComplex.upOp`, `WeightedPureComplex.downUpOp`, `WeightedPureComplex.upDownOp`, `WeightedPureComplex.upperWalkOp`: higher-order walk operators.
- `WeightedPureComplex.link`, `WeightedPureComplex.linkWalkOp`, `localize`: links and localized functions.

**Main results**

- `garland_dirichlet_upperWalk`: Garland's Dirichlet form localization for the non-lazy upper walk.
- `garland_dirichlet_upDown`: Garland's Dirichlet form localization for the up-down walk.
- `garland_variance_eq_dirichlet_downUp`: variance localization for the down-up walk.

**Sources**: [Oppenheim 2018](https://doi.org/10.1007/s00454-017-9948-x), *Local Spectral Expansion Approach to High Dimensional Expanders Part I: Descent of Spectral Gaps*


### Walk Generating Series, Johnson–Newman Theorem, and Generalized Cospectrality

`PaperLib.Combinatorics.SpectralGraph.GeneralizedCospectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GeneralizedCospectral.lean) · 96 public theorems · 11 definitions · 1,243 lines

Cospectrality, generalized cospectrality, spectral determination (DS/DGS), walk generating series, main-angle weights, the Johnson–Newman characterization, disjoint-union component cancellation, and generalized spectral invariants (traces, edge count, bipartiteness, bipartite `2K₂`-freeness).

**Main declarations**

- `SimpleGraph.AreCospectral`, `SimpleGraph.AreGeneralizedCospectral`, `SimpleGraph.IsGeneralizedCospectralMate`, `SimpleGraph.IsDeterminedBySpectrum`, `SimpleGraph.IsDeterminedByGeneralizedSpectrum`.
- `SimpleGraph.adjWalkCount`, `SimpleGraph.walkGenSeries`, `SimpleGraph.mainAngleWeight`, `SimpleGraph.mainAngleWeight_ne_zero_iff_isMainEigenvalue`, `SimpleGraph.adjWalkCount_cast_eq_sum_mainAngleWeight`.
- `SimpleGraph.eval_charpoly_compl_eq_mul_one_add_sum_mainAngleWeight`, `SimpleGraph.AreCospectral.tfae_areGeneralizedCospectral`, `SimpleGraph.AreGeneralizedCospectral.mainEigenvalues_eq`, `SimpleGraph.AreGeneralizedCospectral.sum`, `SimpleGraph.AreGeneralizedCospectral.of_sum_left`.
- `SimpleGraph.isBipartite_iff_forall_trace_adjMatrix_odd_eq_zero`, `SimpleGraph.IsBipartite.isEmpty_twoK2Graph_embedding_iff`, `SimpleGraph.isDeterminedBySpectrum_bot`, `SimpleGraph.isDeterminedBySpectrum_top`, `SimpleGraph.not_areGeneralizedCospectral_completeBipartiteGraph_one_four`.

**Literature-linked results**

- *theorem, exact match* — Proves Johnson-Newman equivalence between complement cospectrality and generalized cospectrality, TFAE equivalences via walk generating series and main-angle weights, disjoint-union cancellation, and K(1,4) vs C4 + K1 witnesses. (96 declarations; van Dam & Haemers 2003; Johnson & Newman 1980; Wang, Qiu & Hu 2018)

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [van Dam & Haemers 2003](https://doi.org/10.1016/s0024-3795(03)00483-x), *Which graphs are determined by their spectrum?*; [Johnson & Newman 1980](https://doi.org/10.1016/0095-8956(80)90058-1), *A note on cospectral graphs*; [Wang, Qiu & Hu 2018](https://doi.org/10.1016/j.laa.2018.10.027), *Cospectral graphs, GM-switching and regular rational orthogonal matrices of level p*


### Adjacency and Laplacian Spectra of Generalized Join Graphs (`SimpleGraph.subst`)

`PaperLib.Combinatorics.SpectralGraph.GeneralizedJoinSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GeneralizedJoinSpectrum.lean) · 29 public theorems · 10 definitions · 1,400 lines

This module proves Cardoso–Freitas–Martins–Robbiano's adjacency and Laplacian spectral characterizations for the `Q`-generalized join `SimpleGraph.subst Q H` of finite nonempty simple graphs `(H i : SimpleGraph (W i))` (`i : I`), building on `SimpleGraph.subst` from `PaperLib.Combinatorics.StructuralDecomposition.Modular`, invariant-subspace characteristic polynomial factorizations from `PaperLib.Combinatorics.WeightedSpectrum.Equitable`, and `SimpleGraph.adjMatrix` / `SimpleGraph.lapMatrix`.

**Main declarations**

- **Neighborhood cardinality sums and Cardoso quotient matrices (`SimpleGraph`)**: `SimpleGraph.neighborCardSum`, `SimpleGraph.cardosoAdjQuotient`, `SimpleGraph.isSymm_cardosoAdjQuotient`, `SimpleGraph.isHermitian_cardosoAdjQuotient`, `SimpleGraph.cardosoAdjQuotient_const`, `SimpleGraph.charpoly_cardosoAdjQuotient`, `SimpleGraph.cardosoLapQuotient`, `SimpleGraph.isSymm_cardosoLapQuotient`, `SimpleGraph.isHermitian_cardosoLapQuotient`, `SimpleGraph.charpoly_cardosoLapQuotient`, `SimpleGraph.zero_mem_roots_charpoly_cardosoLapQuotient`.
- **Fiber-constant and fiber-zero-sum subspaces (`SimpleGraph`)**: `SimpleGraph.constSubspace`, `SimpleGraph.totalZeroSumSubspace`, `SimpleGraph.fiberConstSubspace`, `SimpleGraph.fiberZeroSumSubspace`, `SimpleGraph.isCompl_fiberConstSubspace_fiberZeroSumSubspace`.
- **Cardoso generalized-join spectral theorems (`SimpleGraph`)**: `SimpleGraph.charpoly_adjMatrix_subst`, `SimpleGraph.roots_charpoly_adjMatrix_subst`, `SimpleGraph.charpoly_lapMatrix_subst`, `SimpleGraph.roots_charpoly_lapMatrix_subst`.
- **Sharpness and concrete witnesses (`SimpleGraph`)**: `SimpleGraph.det_cardosoLapQuotient_completeGraph_fin_three_fin_one`, `SimpleGraph.det_add_cardosoLapQuotient_completeGraph_fin_three_fin_one_ne_zero`, `SimpleGraph.charpoly_adjMatrix_subst_bool_complete_bot`.

**Literature-linked results**

- *theorem, exact match* — Proves the Cardoso-Freitas-Martins-Robbiano adjacency and Laplacian characteristic-polynomial factorizations and spectral multisets for Q-generalized joins SimpleGraph.subst of regular graphs. (29 declarations; Cardoso, de Freitas, Martins & Robbiano 2012; Cui & Tian 2012)

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Cardoso, de Freitas, Martins & Robbiano 2012](https://doi.org/10.1016/j.disc.2012.10.016), *Spectra of graphs obtained by a generalization of the join graph operation*; [Cui & Tian 2012](https://doi.org/10.1016/j.laa.2012.05.019), *The spectrum and the signless Laplacian spectrum of coronae*


### Generalized Laplacians, Ground-State Positivity, and Neighborhood-Union Eigenvalue Bounds

`PaperLib.Combinatorics.SpectralGraph.GeneralizedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GeneralizedLaplacian.lean) · 45 public theorems · 5 definitions · 878 lines

Flags: 1 formalization caveat

This module develops spectral graph theory for generalized Laplacians (Colin de Verdière matrices) of simple graphs and neighborhood-union upper bounds on maximum combinatorial Laplacian eigenvalues, building on `Mathlib.Combinatorics.SimpleGraph.LapMatrix`, `PaperLib.Analysis.Matrix.Interlacing`, `PaperLib.Combinatorics.SpectralGraph.LaplacianRayleigh`, `TauCeti.LinearAlgebra.Matrix.PerronFrobenius.Irreducible`, and `PaperLib.LinearAlgebra.Matrix.SymmetricPerron`:

1. **Generalized Laplacians of simple graphs** (Bıyıkoğlu–Leydold–Stadler, 2007): `SimpleGraph.IsGeneralizedLaplacian`, off-diagonal sign characterizations, closure under diagonal perturbations, positive scalar multiples, graph unions, and positively weighted sums of combinatorial Laplacians on union graphs (`SimpleGraph.isGeneralizedLaplacian_sum_smul_lapMatrix` and `SimpleGraph.connected_iSup_of_exists_connected`), zero-row-sum quadratic form and positive semidefiniteness, and graph isomorphism pullback invariance.
2. **Ground-state Perron–Frobenius theory for connected graphs** (Bıyıkoğlu–Leydold–Stadler, 2007): via primitivity of the diagonal-shifted matrix $A = c I - M$ ($c = 1 + \sum_x |M_{x,x}|$) with exponent $|V| \ge 1$, proves existence of a strictly positive unit eigenvector for the smallest ascending eigenvalue $\lambda_1(M)$, algebraic simplicity in `M.charpoly`, strict spectral gap $\lambda_1(M) < \lambda_k(M)$ for $k \ne 0$, 1-dimensionality of the ground-state eigenspace, uniqueness of nonnegative eigenvectors, and positivity of all nonzero eigenvalues when $M \mathbf{1} = 0$.
3. **Das's neighborhood-union upper bound** (Das, 2003): `SimpleGraph.maxNeighborUnionCard` ($\max_{\{u,v\} \in E(G)} |N_G(u) \cup N_G(v)|$), structural bounds and isomorphism invariance, and $\lambda_{\max}(G) \le \nu_\cup(G) \le |V|$.
4. **Concrete benchmark and sharpness witnesses**: disconnected root-multiplicity counterexample on `⊥ : SimpleGraph (Fin 2)`, non-zero-row-sum generalized Laplacian witness on `⊤ : SimpleGraph (Fin 2)`, and tightness of Das's bound on `⊤ : SimpleGraph (Fin 3)` strictly improving $2\Delta(K_3) = 4$.

**Main declarations**

- **Generalized Laplacians (`SimpleGraph`)**: `IsGeneralizedLaplacian`, `isGeneralizedLaplacian_def`, `isGeneralizedLaplacian_iff`, `isGeneralizedLaplacian_iff_adj`, `IsGeneralizedLaplacian.isSymm`, `IsGeneralizedLaplacian.isHermitian`, `IsGeneralizedLaplacian.eq_zero_of_not_adj`, `IsGeneralizedLaplacian.lt_zero_of_adj`, `IsGeneralizedLaplacian.nonpos_of_ne`, `IsGeneralizedLaplacian.lt_zero_iff_adj`, `IsGeneralizedLaplacian.eq_zero_iff_not_adj`, `IsGeneralizedLaplacian.add_diagonal`, `IsGeneralizedLaplacian.smul_of_pos`, `IsGeneralizedLaplacian.sup_add`, `IsGeneralizedLaplacian.dotProduct_mulVec_of_mulVec_one_eq_zero`, `IsGeneralizedLaplacian.posSemidef_of_mulVec_one_eq_zero`, `isGeneralizedLaplacian_iSup_sum`, `isGeneralizedLaplacian_lapMatrix`, `isGeneralizedLaplacian_sum_smul_lapMatrix`, `connected_iSup_of_exists_connected`, `Iso.isGeneralizedLaplacian_submatrix`, `Iso.isGeneralizedLaplacian_submatrix_iff`.
- **Connected ground-state Perron–Frobenius (`SimpleGraph.Connected`)**: `exists_unit_pos_eigenvector_eigenvaluesInc_zero`, `exists_pos_eigenvector_eigenvaluesInc_zero`, `eigenvaluesInc_zero_lt_of_ne`, `rootMultiplicity_eigenvaluesInc_zero_eq_one`, `exists_eq_smul_of_mulVec_eq_eigenvaluesInc_zero`, `pos_and_eq_eigenvaluesInc_zero_of_nonneg_eigenvector`, `eigenvaluesInc_zero_eq_zero_and_pos_of_posSemidef`, `eigenvaluesInc_zero_eq_zero_and_pos_of_mulVec_one_eq_zero`.
- **Das's neighborhood-union bound (`SimpleGraph`)**: `maxNeighborUnionCard`, `maxNeighborUnionCard_def`, `maxNeighborUnionCard_bot`, `maxNeighborUnionCard_le_card`, `le_maxNeighborUnionCard_of_adj`, `maxNeighborUnionCard_le_two_mul_of_forall_degree_le`, `maxNeighborUnionCard_top`, `Iso.maxNeighborUnionCard_eq`, `maxLapEigenvalue_le_maxNeighborUnionCard`, `eigenvaluesInc_last_lapMatrix_le_maxNeighborUnionCard`, `maxLapEigenvalue_le_card_of_maxNeighborUnion`.
- **Benchmark and sharpness witnesses (`SimpleGraph`)**: `rootMultiplicity_zero_lapMatrix_bot_fin_two`, `genLapFinTwoWitness`, `isGeneralizedLaplacian_genLapFinTwoWitness`, `genLapFinTwoWitness_mulVec_one_ne_zero`, `maxNeighborUnionCard_top_fin_three`, `maxLapEigenvalue_top_fin_three_tight`, `maxNeighborUnionCard_top_fin_three_lt_two_mul_degree`.

**Literature-linked results**

- *theorem, exact match* — Proves Perron-Frobenius ground-state simplicity and strict positivity for connected generalized Laplacians and the Das-Bapat / Merris upper bound maxLapEigenvalue &lt;= maxNeighborUnionCard. (45 declarations; Das & Bapat 2005; Merris 1994; Fiedler 1973)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Das & Bapat 2005](https://doi.org/10.1016/j.laa.2005.06.024), *A sharp upper bound on the largest Laplacian eigenvalue of weighted graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*


### Generalized Tree Shift and the $\mathrm{GTS}_n$ Poset

`PaperLib.Combinatorics.SpectralGraph.GeneralizedTreeShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GeneralizedTreeShift.lean) · 47 public theorems · 7 definitions · 1,401 lines

This module establishes the nonnegativity of tree $q$-Laplacian immanant polynomials together with Csikvári's generalized tree shift (`GTS`) and the $\mathrm{GTS}_n$ poset on finite trees:

1. **Tree $q$-Laplacian constant term and coefficient nonnegativity**: $a_0^T(t) = 1 - t$ (`SimpleGraph.IsTree.qLaplacianPoly_zero`), existence of leaves in nontrivial finite trees (`SimpleGraph.IsTree.exists_isLeaf`), the leaf-pruning DP identity (`SimpleGraph.IsTree.qLaplacianGenPoly_eq_induce_add_of_isLeaf`), nonnegativity of all coefficients of $a_i^T(t)$ for $i \ge 1$ (`SimpleGraph.IsTree.coeff_qLaplacianPoly_nonneg`, `SimpleGraph.IsTree.qLaplacianPoly_eval_sq_nonneg`), and rooted isomorphism invariance of `F`, `S`, and `G` (`SimpleGraph.Iso.rootedTreeFPoly_eq`, `SimpleGraph.Iso.rootedTreeSPoly_eq`, `SimpleGraph.Iso.rootedTreeGPoly_eq`).
2. **Generalized tree shift (`SimpleGraph.IsTree.genTreeShift`)**: definition of `IsTree.genTreeShift` via `SimpleGraph.rotateEdges`, `GTS` pairs `IsTree.IsGenTreeShiftPair`, tree preservation (`IsTree.isTree_genTreeShift`), leaf behavior for non-leaves (`IsTree.leafFinset_genTreeShift_of_not_isLeaf`, `IsTree.card_leafFinset_genTreeShift_of_not_isLeaf`, `IsTree.not_nonempty_iso_genTreeShift_of_not_isLeaf`), and the leaf-shift path-reversal isomorphism (`IsTree.nonempty_iso_genTreeShift_of_isLeaf`).
3. **The $\mathrm{GTS}_n$ poset**: isomorphism invariance of `IsGenTreeShiftPair` and `genTreeShift`, covering relation `SimpleGraph.GenTreeShiftCovers`, preorder/partial-order up to isomorphism `SimpleGraph.GenTreeShiftLE` (reflexivity, transitivity, isomorphism invariance, leaf-count monotonicity, antisymmetry up to graph isomorphism, and cover sharpness).

**Public declarations** (extracted from source; the module docstring lists none)

`IsTree.coeff_zero_rootedTreeFPoly`, `IsTree.coeff_zero_rootedTreeSPoly`, `IsTree.qLaplacianPoly_zero`, `IsTree.exists_isLeaf`, `IsTree.childrenFinset_of_isLeaf`, `IsTree.sectorFinset_of_isLeaf`, `IsTree.qLaplacianGenPoly_eq_induce_add_of_isLeaf`, `IsTree.coeff_qLaplacianPoly_nonneg`, `IsTree.qLaplacianPoly_eval_sq_nonneg`, `Iso.rootedTreeFPoly_eq`, `Iso.rootedTreeSPoly_eq`, `Iso.rootedTreeGPoly_eq`, `IsTree.genTreeShift`, `IsTree.genTreeShift_def`, `IsTree.genTreeShift_adj`, `IsTree.genTreeShift_self`, `IsTree.genTreeShift_eq_self_of_isLeaf`, `IsTree.genTreeShift_neighborSet_v`, `IsTree.genTreeShift_neighborSet_u`, `IsTree.isLeaf_genTreeShift_right`, `IsTree.isTree_genTreeShift`, `IsTree.IsGenTreeShiftPair`, `IsTree.isGenTreeShiftPair_def`, `IsTree.isGenTreeShiftPair_symm`, `IsTree.leafFinset_genTreeShift_of_not_isLeaf`, `IsTree.card_leafFinset_genTreeShift_of_not_isLeaf`, `IsTree.not_nonempty_iso_genTreeShift_of_not_isLeaf`, `IsTree.nonempty_iso_genTreeShift_of_isLeaf`, `Iso.treeParent_eq`, `Iso.isGenTreeShiftPair_iff`, `Iso.genTreeShift`, `GenTreeShiftCovers`, `genTreeShiftCovers_def`, `IsTree.genTreeShiftCovers_genTreeShift`, `GenTreeShiftCovers.isTree_left`, `GenTreeShiftCovers.isTree_right`, `GenTreeShiftCovers.card_leafFinset`, `GenTreeShiftCovers.not_nonempty_iso`, `GenTreeShiftCovers.iso_left`, `GenTreeShiftCovers.iso_right` …

**Literature-linked results**

- *theorem, exact match* — Proves nonnegativity of tree q-Laplacian immanantal polynomial coefficients via rooted leaf recursions and establishes antisymmetry and Hasse-cover properties of the GTS_n tree poset. (47 declarations; Csikvári 2010; Nagar & Sivasubramanian 2018)

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Csikvári 2010](https://doi.org/10.1007/s00493-010-2516-0), *On a poset of trees*; [Nagar & Sivasubramanian 2018](https://doi.org/10.1016/j.laa.2018.09.020), *Laplacian immanantal polynomials and the GTS poset on trees*


### Godsil–Gutman Expected Signed Characteristic Polynomial Identity

`PaperLib.Combinatorics.SpectralGraph.GodsilGutman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GodsilGutman.lean) · 2 public theorems · 7 definitions · 599 lines

This module proves Godsil–Gutman's identity expressing the sum and uniform expectation of signed adjacency characteristic polynomials `(G.signingAdjMatrix σ ℝ).charpoly` over all `2^|E(G)|` edge signings `σ : EdgeSigning G` in terms of the matching polynomial `G.matchingPoly`, under standard Lean axioms.

**Main declarations**

- `SimpleGraph.sum_charpoly_signingAdjMatrix_eq_two_pow_mul_matchingPoly`, `SimpleGraph.avg_charpoly_signingAdjMatrix_eq_matchingPoly`.

**Literature-linked results**

- *theorem, exact match* — Proves the Godsil-Gutman identities equating the sum (times 2^(-|E|)) and uniform expectation of signed adjacency characteristic polynomials over all edge signings to the graph matching polynomial. (2 declarations; Godsil & Gutman 1981; Farrell 1979)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Godsil & Gutman 1981](https://doi.org/10.1002/jgt.3190050203), *On the theory of the matching polynomial*; [Farrell 1979](https://doi.org/10.1016/0095-8956(79)90070-4), *An introduction to matching polynomials*


### Spectral Graph Filtering, Bi-Normalized Nonnegative Matrices, and Hadamard Power Contraction

`PaperLib.Combinatorics.SpectralGraph.GraphFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GraphFilter.lean) · 61 public theorems · 8 definitions · 678 lines

Flags: 1 formalization caveat

Spectral graph signal processing and bi-normalized matrix contraction infrastructure on finite real matrices:

1. **Spectral graph filtering (`Matrix.IsHermitian`) and Dirichlet smoothness**: the graph Fourier transform `Matrix.IsHermitian.graphFourierTransform`, spectral filter `Matrix.IsHermitian.spectralFilter` (via `Matrix.IsHermitian.cfc`), graph convolution `Matrix.IsHermitian.graphConv`, polynomial filter evaluation `Matrix.IsHermitian.spectralFilter_aeval_polynomial`, the quadratic filter identity for `1 - P`, and `Matrix.dirichletSmoothness` bridged to `Matrix.outLaplacian`.
2. **Bi-normalized nonnegative matrices and Hadamard power contraction**: inverse-square-root diagonal scaling `Matrix.invSqrtDiag`, row/column bi-normalization `Matrix.biNormalize` (reusing `Matrix.rowSum` and `Matrix.colSum`), the bi-normalized Gram matrix `Matrix.biNormGram`, contraction `Matrix.sum_sq_biNormalize_mulVec_le`, positivity and `[0, 1]` entry bounds, Loewner interval `[0, 1]` closure under principal injective submatrices and Hadamard products (`Matrix.posSemidef_hadamard_of_posSemidef_one_sub`), natural-number entrywise Hadamard powers `Matrix.hadamardPowNat` (reusing `Matrix.PosSemidef.hadamard_pow`), and order/symmetry lemmas for `Matrix.hadamardPow`, complemented by `Fin 2` witnesses and sharpness counterexamples.

**Main declarations**

- **Spectral graph filtering & Dirichlet smoothness**: `Matrix.IsHermitian.graphFourierTransform`, `Matrix.IsHermitian.spectralFilter`, `Matrix.IsHermitian.graphConv`, `Matrix.IsHermitian.spectralFilter_isHermitian`, `Matrix.IsHermitian.spectralFilter_isSymm`, `Matrix.IsHermitian.graphConv_eq_eigenvectorUnitary_mulVec`, `Matrix.IsHermitian.graphFourierTransform_graphConv`, `Matrix.IsHermitian.spectralFilter_aeval_polynomial`, `Matrix.IsHermitian.spectralFilter_one_sub_sq_eq_two_mul_sub_sq`, `Matrix.dirichletSmoothness`, `Matrix.two_mul_dotProduct_outLaplacian_mulVec_eq_dirichletSmoothness`, `Matrix.dotProduct_outLaplacian_mulVec_eq_half_dirichletSmoothness`.
- **Bi-normalized matrices & Hadamard power contraction**: `Matrix.invSqrtDiag`, `Matrix.biNormalize`, `Matrix.biNormGram`, `Matrix.hadamardPowNat`, `Matrix.sum_sq_biNormalize_mulVec_le`, `Matrix.biNormalize_apply_nonneg`, `Matrix.biNormGram_apply_nonneg`, `Matrix.biNormGram_apply_le_one`, `Matrix.posSemidef_biNormGram`, `Matrix.posSemidef_one_sub_biNormGram`, `Matrix.posSemidef_one_sub_submatrix`, `Matrix.posSemidef_hadamard_of_posSemidef_one_sub`, `Matrix.posSemidef_hadamardPowNat`, `Matrix.posSemidef_one_sub_hadamardPowNat`, `Matrix.hadamardPow_natCast`, `Matrix.hadamardPow_zero`, `Matrix.isSymm_hadamardPow`, `Matrix.hadamardPow_apply_nonneg`, `Matrix.hadamardPow_apply_le_one`, `Matrix.not_posSemidef_one_sub_hadamardPowNat_zero_fin2`, `Matrix.not_posSemidef_one_sub_submatrix_const_fin2`.

**Literature-linked results**

- *theorem, exact match* — Proves Parseval/unitary identities for graphFourierTransform, polynomial filter equivalence, diagonalization of graphConv, and equivalence of outLaplacian quadratic forms with dirichletSmoothness. (20 declarations; Shuman, Narang, Frossard et al. 2013; Ortega, Frossard, Kovačević et al. 2018; Chung 1997)
- *theorem, close match* — Proves bi-normalization L2 contraction, [0, 1] entry and Loewner bounds on biNormGram, principal-submatrix and Hadamard-power closure of the Loewner interval [0, I], and Fin 2 counterexamples. (41 declarations; Shuman, Narang, Frossard et al. 2013; Chung 1997; Merris 1994)

**Sources**: [Ortega 2022](https://doi.org/10.1017/9781108552349), *Introduction to Graph Signal Processing*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Shuman, Narang, Frossard et al. 2013](https://doi.org/10.1109/msp.2012.2235192), *The emerging field of signal processing on graphs: Extending high-dimensional data analysis to networks and other irregular domains*; [Ortega, Frossard, Kovačević et al. 2018](https://doi.org/10.1109/jproc.2018.2820126), *Graph Signal Processing: Overview, Challenges, and Applications*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*


### Complement-Degree Algebraic Connectivity Bounds and Spectral PSD Certificates

`PaperLib.Combinatorics.SpectralGraph.GroundedLaplacian.Bounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedLaplacian/Bounds.lean) · 8 public theorems · 0 definitions · 406 lines

This module establishes the complement-degree lower bound on the combinatorial Laplacian algebraic connectivity `SimpleGraph.algebraicConnectivity`, a rank-one perturbation certificate for the second ascending eigenvalue `Matrix.IsHermitian.eigenvaluesInc` of a real symmetric matrix, row-diagonally dominant and LDLT-residual positive semidefiniteness criteria, and concrete witnesses on `Fin 2` and `Fin 3`.

**Main results**

- **Complement-degree algebraic connectivity bounds**: `PaperLib.SimpleGraph.two_mul_minDeg_sub_card_add_two_le_algebraicConnectivity`, `PaperLib.SimpleGraph.two_mul_minDegree_sub_card_add_two_le_algebraicConnectivity`.
- **Rank-one second eigenvalue and diagonally dominant LDLT PSD certificates**: `PaperLib.Matrix.IsHermitian.eigenvaluesInc_one_le_of_add_vecMulVec_posSemidef`, `PaperLib.Matrix.IsHermitian.posSemidef_of_isRowDiagDominant_real`, `PaperLib.Matrix.IsHermitian.posSemidef_of_sub_ldlt_diagDom`.
- **Concrete witnesses**: `PaperLib.SimpleGraph.three_le_algebraicConnectivity_top_fin_three`, `PaperLib.Matrix.eigenvaluesInc_one_witness_fin_two`, `PaperLib.Matrix.posSemidef_sub_ldlt_diagDom_witness_fin_two`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Miekkala 1993](https://doi.org/10.1007/bf01990530), *Graph properties for splitting with grounded Laplacian matrices*


### Grounded Graph Laplacians and Perron–Frobenius Fiedler Pairs

`PaperLib.Combinatorics.SpectralGraph.GroundedLaplacian.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedLaplacian/Defs.lean) · 36 public theorems · 5 definitions · 683 lines

Flags: 2 formalization caveats

For a finite simple graph `G` on `V` and a grounding potential `d : V → ℝ`, this module develops:

1. **Grounded and set-grounded Laplacians**: `PaperLib.SimpleGraph.groundedLaplacian` (`L_d(G) = L(G) + \mathrm{diag}(d)`) and `PaperLib.SimpleGraph.groundedSetLaplacian` (`L_S(G) = L_{\mathbf{1}_S}(G)`), with entrywise and `mulVec` APIs.
2. **Symmetry, quadratic form, and positive definiteness**: symmetry, Hermiticity, Dirichlet quadratic-form identities, positive semidefiniteness for `0 ≤ d`, and positive definiteness, invertibility, and positive determinant when `G` is connected and `0 < d v₀` at some vertex.
3. **Perron–Frobenius grounded Fiedler pair**: irreducibility of `c • 1 - groundedLaplacian G d` for `c > \max_v (d_G(v) + d_v)`, the smallest eigenvalue `PaperLib.SimpleGraph.groundedFiedlerValue` and canonical strictly positive unit eigenvector `PaperLib.SimpleGraph.groundedFiedlerVec`, strict positivity and strict simplicity (`0 < λ₁ < λ₂`), eigenspace uniqueness, nonnegative eigenvector rigidity, and the set-grounded bound `λ₁(L_S(G)) ≤ |S| / |V| < 1`.

**Main definitions**

- `PaperLib.SimpleGraph.groundedLaplacian`: the grounded Laplacian `L(G) + diag(d)`.
- `PaperLib.SimpleGraph.groundedSetLaplacian`: the set-grounded Laplacian for indicator `1_S`.
- `PaperLib.SimpleGraph.groundedFiedlerValue`: the smallest ascending eigenvalue `λ₁(L_d(G))`.
- `PaperLib.SimpleGraph.groundedFiedlerVec`: the canonical strictly positive unit eigenvector associated with `λ₁(L_d(G))`.

**Main results**

- `PaperLib.SimpleGraph.groundedLaplacian_def`, `PaperLib.SimpleGraph.groundedLaplacian_apply_same`, `PaperLib.SimpleGraph.groundedLaplacian_apply_of_ne`, `PaperLib.SimpleGraph.groundedLaplacian_mulVec_apply`
- `PaperLib.SimpleGraph.groundedSetLaplacian_def`, `PaperLib.SimpleGraph.groundedSetLaplacian_apply_same_of_mem`, `PaperLib.SimpleGraph.groundedSetLaplacian_apply_same_of_notMem`, `PaperLib.SimpleGraph.groundedSetLaplacian_apply_of_ne`
- `PaperLib.SimpleGraph.isSymm_groundedLaplacian`, `PaperLib.SimpleGraph.isHermitian_groundedLaplacian`, `PaperLib.SimpleGraph.dotProduct_groundedLaplacian_mulVec`, `PaperLib.SimpleGraph.dotProduct_groundedSetLaplacian_mulVec`, `PaperLib.SimpleGraph.posSemidef_groundedLaplacian`, `PaperLib.SimpleGraph.posSemidef_groundedSetLaplacian`, `PaperLib.SimpleGraph.posDef_groundedLaplacian`, `PaperLib.SimpleGraph.posDef_groundedSetLaplacian`, `PaperLib.SimpleGraph.isUnit_groundedLaplacian`, `PaperLib.SimpleGraph.det_groundedLaplacian_pos`
- `PaperLib.SimpleGraph.isIrreducible_smul_one_sub_groundedLaplacian`, `PaperLib.SimpleGraph.groundedFiedlerValue_def`, `PaperLib.SimpleGraph.groundedFiedlerValue_eq_eigenvaluesInc_zero`, `PaperLib.SimpleGraph.groundedFiedlerValue_isEmpty`, `PaperLib.SimpleGraph.exists_pos_unit_eigenvector_groundedLaplacian`, `PaperLib.SimpleGraph.groundedFiedlerVec_def`, `PaperLib.SimpleGraph.groundedFiedlerVec_of_not`, `PaperLib.SimpleGraph.groundedFiedlerVec_isEmpty`, `PaperLib.SimpleGraph.groundedFiedlerVec_pos`, `PaperLib.SimpleGraph.groundedFiedlerVec_dotProduct_self`, `PaperLib.SimpleGraph.groundedLaplacian_mulVec_groundedFiedlerVec`, `PaperLib.SimpleGraph.groundedFiedlerValue_pos`, `PaperLib.SimpleGraph.groundedFiedlerValue_lt_eigenvaluesInc_one`, `PaperLib.SimpleGraph.eq_smul_groundedFiedlerVec_of_mulVec_eq`, `PaperLib.SimpleGraph.eigenvalue_eq_groundedFiedlerValue_of_nonneg`, `PaperLib.SimpleGraph.eq_pos_smul_groundedFiedlerVec_of_mulVec_eq_of_nonneg`, `PaperLib.SimpleGraph.groundedFiedlerValue_groundedSet_le_card_div_card`, `PaperLib.SimpleGraph.groundedFiedlerValue_groundedSet_lt_one`

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Berman & Plemmons 1979](https://doi.org/10.1016/c2013-0-10361-3), *Nonnegative Matrices in the Mathematical Sciences*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Miekkala 1993](https://doi.org/10.1007/bf01990530), *Graph properties for splitting with grounded Laplacian matrices*


### Collatz–Wielandt and Spectral-Gap Eigenvector Enclosure

`PaperLib.Combinatorics.SpectralGraph.GroundedLaplacian.Enclosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedLaplacian/Enclosure.lean) · 9 public theorems · 0 definitions · 489 lines

This module establishes:

1. **Collatz–Wielandt enclosure**: lower and upper bounds on `PaperLib.SimpleGraph.groundedFiedlerValue` from `(PaperLib.SimpleGraph.groundedLaplacian G d *ᵥ w) v / w v` for any entrywise positive vector `w`.
2. **Spectral-gap eigenvector enclosure**: `PaperLib.Matrix.IsHermitian.dotProduct_sub_eigenvector_sq_le_of_gap` and `PaperLib.Matrix.IsHermitian.abs_sub_eigenvector_le_of_gap` bounding `‖w - v₁‖₂²` and `‖w - v₁‖_∞` by `√2 ‖(M - μ I) w‖₂ / (λ₂ - μ)`.
3. **Witnesses and sharpness**: explicit evaluation on `⊤ : SimpleGraph (Fin 2)` with `S = {0}` (`λ₁ = (3 - √5)/2 ∈ (0, 1/2]`, `λ₂ = (3 + √5)/2 > 2`) alongside sharpness witnesses `PaperLib.SimpleGraph.groundedFiedlerValue_empty_fin_two` and `PaperLib.SimpleGraph.groundedFiedlerValue_bot_fin_two`.

**Main results**

- `PaperLib.SimpleGraph.inf'_div_le_groundedFiedlerValue`, `PaperLib.SimpleGraph.groundedFiedlerValue_le_sup'_div`
- `PaperLib.Matrix.IsHermitian.dotProduct_sub_eigenvector_sq_le_of_gap`, `PaperLib.Matrix.IsHermitian.abs_sub_eigenvector_le_of_gap`
- `PaperLib.SimpleGraph.groundedFiedlerValue_top_fin_two_singleton`, `PaperLib.SimpleGraph.eigenvaluesInc_one_top_fin_two_singleton`, `PaperLib.SimpleGraph.groundedFiedlerValue_top_fin_two_singleton_bounds`, `PaperLib.SimpleGraph.groundedFiedlerValue_empty_fin_two`, `PaperLib.SimpleGraph.groundedFiedlerValue_bot_fin_two`

**Sources**: [Berman & Plemmons 1979](https://doi.org/10.1016/c2013-0-10361-3), *Nonnegative Matrices in the Mathematical Sciences*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Davis & Kahan 1970](https://doi.org/10.1137/0707001), *The Rotation of Eigenvectors by a Perturbation. III*; [Miekkala 1993](https://doi.org/10.1007/bf01990530), *Graph properties for splitting with grounded Laplacian matrices*


### Vertex-Grounded (Dirichlet) Graph Laplacians and Stubborn-Agent Operators

`PaperLib.Combinatorics.SpectralGraph.GroundedSpectrum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedSpectrum/Basic.lean) · 44 public theorems · 5 definitions · 922 lines

Flags: 1 formalization caveat

For a finite simple graph $G = (V, E)$ and a subset $S \subseteq V$ of grounded (Dirichlet or stubborn) vertices, deleting the rows and columns indexed by $S$ from the combinatorial Laplacian $L(G) = D(G) - A(G)$ yields the vertex-grounded Laplacian $L_g(G, S)$ indexed by the ungrounded vertex subtype $\{v : V // v \notin S\}$.

**Main declarations**

- `PaperLib.SimpleGraph.groundedDegree`, `PaperLib.SimpleGraph.groundedDegree_def`, `PaperLib.SimpleGraph.groundedDegree_empty`, `PaperLib.SimpleGraph.groundedDegree_univ`, `PaperLib.SimpleGraph.groundedDegree_le_card`, `PaperLib.SimpleGraph.groundedDegree_le_degree`, `PaperLib.SimpleGraph.degree_induce_compl_add_groundedDegree`
- `PaperLib.SimpleGraph.edgeBoundaryCard`, `PaperLib.SimpleGraph.edgeBoundaryCard_def`, `PaperLib.SimpleGraph.edgeBoundaryCard_empty`, `PaperLib.SimpleGraph.edgeBoundaryCard_univ`, `PaperLib.SimpleGraph.edgeBoundaryCard_compl`, `PaperLib.SimpleGraph.edgeBoundaryCard_singleton`, `PaperLib.SimpleGraph.edgeBoundaryCard_eq_sum_groundedDegree`, `PaperLib.SimpleGraph.edgeBoundaryCard_le_card_mul_card_compl`
- `PaperLib.SimpleGraph.dirichletLapMatrix`, `PaperLib.SimpleGraph.dirichletLapMatrix_def`, `PaperLib.SimpleGraph.dirichletLapMatrix_apply`, `PaperLib.SimpleGraph.dirichletLapMatrix_apply_same`, `PaperLib.SimpleGraph.dirichletLapMatrix_apply_of_ne`, `PaperLib.SimpleGraph.isSymm_dirichletLapMatrix`, `PaperLib.SimpleGraph.isHermitian_dirichletLapMatrix`, `PaperLib.SimpleGraph.dirichletLapMatrix_eq_lapMatrix_induce_add_diagonal`, `PaperLib.SimpleGraph.dirichletLapMatrix_eq_groundedLapMatrix`, `PaperLib.SimpleGraph.sum_row_dirichletLapMatrix`, `PaperLib.SimpleGraph.sum_col_dirichletLapMatrix`, `PaperLib.SimpleGraph.ones_dotProduct_dirichletLapMatrix_ones`
- `PaperLib.SimpleGraph.dotProduct_dirichletLapMatrix_mulVec`, `PaperLib.SimpleGraph.indicator_dotProduct_dirichletLapMatrix_mulVec`, `PaperLib.SimpleGraph.posSemidef_dirichletLapMatrix`, `PaperLib.SimpleGraph.dirichletLapMatrix_mulVec_eq_zero_iff`, `PaperLib.SimpleGraph.posDef_dirichletLapMatrix_iff`, `PaperLib.SimpleGraph.Connected.posDef_dirichletLapMatrix`, `PaperLib.SimpleGraph.isZMatrix_dirichletLapMatrix`, `PaperLib.SimpleGraph.isNonsingularMMatrix_dirichletLapMatrix`, `PaperLib.SimpleGraph.det_dirichletLapMatrix_pos`, `PaperLib.SimpleGraph.inv_dirichletLapMatrix_nonneg`
- `PaperLib.SimpleGraph.stubbornCouplingMatrix`, `PaperLib.SimpleGraph.stubbornCouplingMatrix_def`, `PaperLib.SimpleGraph.stubbornCouplingMatrix_apply`, `PaperLib.SimpleGraph.dirichletLapMatrix_mulVec_ones_add_stubbornCouplingMatrix`, `PaperLib.SimpleGraph.neg_inv_dirichletLapMatrix_mul_stubbornCouplingMatrix_const`
- `PaperLib.SimpleGraph.stubbornConsensusMatrix`, `PaperLib.SimpleGraph.stubbornConsensusMatrix_def`, `PaperLib.SimpleGraph.isSymm_stubbornConsensusMatrix`, `PaperLib.SimpleGraph.stubbornConsensusMatrix_nonneg_of_maxDegree_le`, `PaperLib.SimpleGraph.stubbornConsensusMatrix_diag_pos_of_maxDegree_lt`, `PaperLib.SimpleGraph.sum_row_stubbornConsensusMatrix`, `PaperLib.SimpleGraph.maxEigenvalue_stubbornConsensusMatrix`

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Miekkala 1993](https://doi.org/10.1007/bf01990530), *Graph properties for splitting with grounded Laplacian matrices*


### Edge-Isoperimetric Cheeger Inequality, Fiedler Vertex Deletion, and Regular Spectral Expanders

`PaperLib.Combinatorics.SpectralGraph.GroundedSpectrum.CheegerInterlacing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedSpectrum/CheegerInterlacing.lean) · 17 public theorems · 2 definitions · 773 lines

Flags: 1 formalization caveat

This module connects the induced ungrounded algebraic connectivity $\lambda_2(G[V \setminus S])$ to global combinatorial expansion and adjacency-spectrum parameters of $G$:

1. **Edge-isoperimetric number**: `PaperLib.SimpleGraph.edgeIsoperimetricNumber G` ($i(G) = \min_{1 \le |A| \le |V|/2} |\partial_G A| / |A|$ on nontrivial graphs, $0$ on subsingletons), nonnegativity, cut lower bound $i(G) |A| \le |\partial_G A|$ whenever $2 |A| \le |V|$, and singleton upper bound $i(G) \le d_G(v)$ (hence $i(G) \le \delta(G)$) for $|V| \ge 2$.
2. **Discrete coarea and Mohar–Alon–Milman unnormalized Cheeger inequality**: exact finite-support coarea lower bound for nonnegative vertex functions, threshold-median truncation of a unit Fiedler eigenvector, and the unnormalized Laplacian Cheeger bound $$i(G)^2 \;\le\; 2 \Delta(G) \lambda_2(G), \qquad \frac{i(G)^2}{2 \Delta(G)} \;\le\; \lambda_2(G).$$
3. **Fiedler's vertex-deletion inequality**: extending a zero-mean unit Fiedler eigenvector of $G[V \setminus S]$ by zero on $S$ preserves zero sum and unit norm on $V$, proving $$\lambda_2(G) - \max_{u \notin S} \alpha_u \;\le\; \lambda_2(G[V \setminus S]) \quad\text{and}\quad \lambda_2(G) - |S| \;\le\; \lambda_2(G[V \setminus S]).$$
4. **Regular spectral-expander grounded-Laplacian bounds**: for any $d$-regular graph $G$ whose centered adjacency Rayleigh quotient obeys $u^\top A(G) u \le \mu \|u\|_2^2$ for $\sum u = 0$, $d - \mu \le \lambda_2(G)$, yielding explicit grounded-Laplacian bounds when $G[V \setminus S]$ is connected (and automatically ensuring connectedness of $G[V \setminus S]$ whenever $|S| < d - \mu$).

**Main definitions**

- `PaperLib.SimpleGraph.halfSets`: nonempty vertex subsets $A \subseteq V$ with $2|A| \le |V|$.
- `PaperLib.SimpleGraph.edgeIsoperimetricNumber`: the edge-isoperimetric (Cheeger) number $i(G)$.

**Main results**

- `PaperLib.SimpleGraph.halfSets_def`, `PaperLib.SimpleGraph.mem_halfSets`, `PaperLib.SimpleGraph.halfSets_nonempty`
- `PaperLib.SimpleGraph.edgeIsoperimetricNumber_def`, `PaperLib.SimpleGraph.edgeIsoperimetricNumber_nonneg`, `PaperLib.SimpleGraph.edgeIsoperimetricNumber_mul_card_le`, `PaperLib.SimpleGraph.edgeIsoperimetricNumber_le_degree`, `PaperLib.SimpleGraph.edgeIsoperimetricNumber_le_minDegree`
- `PaperLib.SimpleGraph.two_mul_sum_le_sum_adj_abs_sub_of_cut_ge`, `PaperLib.SimpleGraph.exists_median_threshold`, `PaperLib.SimpleGraph.edgeIsoperimetricNumber_sq_le_two_mul_maxDegree_mul_algebraicConnectivity`, `PaperLib.SimpleGraph.edgeIsoperimetricNumber_sq_div_two_mul_maxDegree_le_algebraicConnectivity`
- `PaperLib.SimpleGraph.algebraicConnectivity_sub_groundedDegree_le_induce`, `PaperLib.SimpleGraph.algebraicConnectivity_sub_card_le_induce`, `PaperLib.SimpleGraph.connected_induce_of_card_lt_algebraicConnectivity`
- `PaperLib.SimpleGraph.degree_sub_le_algebraicConnectivity_of_regular`, `PaperLib.SimpleGraph.groundedMinEigenvalue_singleton_of_regular_spectral_gap`

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Alon 1986](https://doi.org/10.1007/bf02579166), *Eigenvalues and expanders*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*


### Smallest Eigenvalue, Perron–Frobenius Eigenvectors, and Cut-Ratio Sandwich Bounds

`PaperLib.Combinatorics.SpectralGraph.GroundedSpectrum.EigenvalueBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedSpectrum/EigenvalueBounds.lean) · 23 public theorems · 1 definitions · 717 lines

For a finite simple graph $G = (V, E)$ and a subset $S \subseteq V$ of grounded vertices, this module develops the variational and Perron–Frobenius theory of the smallest eigenvalue $\lambda(L_g(G, S))$ (`PaperLib.SimpleGraph.groundedMinEigenvalue G S`) of the vertex-grounded Laplacian:

1. **Variational foundations and nonnegativity**: `PaperLib.SimpleGraph.groundedMinEigenvalue G S`, unconditional nonnegativity $0 \le \lambda(L_g(G, S))$, strict positivity when $L_g(G, S)$ is positive definite on a nonempty ungrounded set, Rayleigh lower/upper bounds, and PSD equality characterization ($u^\top L_g u = \lambda \|u\|_2^2 \iff L_g u = \lambda u$).
2. **Symmetric Z-matrix Perron–Frobenius theory**: entrywise absolute-value quadratic contraction $|u|^\top L_g |u| \le u^\top L_g u$, unconditional existence of a nonnegative $L^\infty$-unit eigenvector ($0 \le x \le 1$, $\max_i x_i = 1$, $L_g x = \lambda x$) on any nonempty ungrounded set, strict positivity of every nonzero nonnegative eigenvector when $G[V \setminus S]$ is connected, eigenvalue identification $\mu = \lambda(L_g)$ for any nonnegative eigenvector, and simplicity/uniqueness of the $L^\infty$-unit nonnegative eigenvector when $G[V \setminus S]$ is connected.
3. **Cut-ratio bottleneck sandwich**: for every nonempty $X \subseteq V \setminus S$ and every nonnegative $L^\infty$-unit eigenvector $x$ for $\lambda(L_g(G, S))$ with minimum entry $x_{\min} = \inf_{v \notin S} x_v$, $$\frac{|\partial_G S|}{|V| - |S|} x_{\min} \;\le\; \lambda(L_g(G, S)) \;\le\; \frac{|\partial_G X|}{|X|}, \qquad \lambda(L_g(G, S)) \;\le\; \frac{|\partial_G S|}{|V| - |S|}.$$
4. **Single-grounded-node and universal grounding bounds**: specialization to $S = \{s\}$ in terms of $d_G(s) / (|V| - 1)$, universal bound $\lambda(L_g(G, S)) \le |S|$, exact equality characterization $\lambda(L_g(G, S)) = |S| \iff \forall s \in S, \forall v \notin S, s \sim_G v$, and uniqueness vs non-uniqueness of $x_{\min} = 1$.

**Main declarations**

- `PaperLib.SimpleGraph.groundedMinEigenvalue`, `PaperLib.SimpleGraph.groundedMinEigenvalue_def`, `PaperLib.SimpleGraph.groundedMinEigenvalue_nonneg`, `PaperLib.SimpleGraph.groundedMinEigenvalue_pos_of_posDef`, `PaperLib.SimpleGraph.Connected.groundedMinEigenvalue_pos`, `PaperLib.SimpleGraph.groundedMinEigenvalue_mul_dotProduct_le`, `PaperLib.SimpleGraph.groundedMinEigenvalue_le_rayleigh`, `PaperLib.SimpleGraph.dirichletLapMatrix_mulVec_eq_smul_of_rayleigh_eq`
- `PaperLib.SimpleGraph.abs_dotProduct_dirichletLapMatrix_le`, `PaperLib.SimpleGraph.exists_nonneg_linfty_eigenvector_groundedMinEigenvalue`, `PaperLib.SimpleGraph.pos_of_nonneg_eigenvector_dirichletLapMatrix`, `PaperLib.SimpleGraph.eq_groundedMinEigenvalue_of_nonneg_eigenvector`, `PaperLib.SimpleGraph.eq_smul_of_eigenvector_groundedMinEigenvalue`, `PaperLib.SimpleGraph.unique_nonneg_linfty_eigenvector_groundedMinEigenvalue`
- `PaperLib.SimpleGraph.groundedMinEigenvalue_le_edgeBoundaryCard_div_card`, `PaperLib.SimpleGraph.groundedMinEigenvalue_le_edgeBoundaryCard_div_compl`, `PaperLib.SimpleGraph.edgeBoundaryCard_div_compl_mul_le_groundedMinEigenvalue`, `PaperLib.SimpleGraph.edgeBoundaryCard_div_compl_mul_inf_le_groundedMinEigenvalue`, `PaperLib.SimpleGraph.groundedMinEigenvalue_sandwich`, `PaperLib.SimpleGraph.groundedMinEigenvalue_singleton_sandwich`
- `PaperLib.SimpleGraph.groundedMinEigenvalue_le_card`, `PaperLib.SimpleGraph.groundedMinEigenvalue_eq_card_iff`, `PaperLib.SimpleGraph.ones_eigenvector_of_forall_adj_grounded`, `PaperLib.SimpleGraph.eq_ones_of_forall_adj_grounded_of_connected`

**Sources**: [Berman & Plemmons 1979](https://doi.org/10.1016/c2013-0-10361-3), *Nonnegative Matrices in the Mathematical Sciences*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Miekkala 1993](https://doi.org/10.1007/bf01990530), *Graph properties for splitting with grounded Laplacian matrices*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*


### Eigenvector Uniformity Perturbation Bounds and Asymptotic Eigenvalue Tightness

`PaperLib.Combinatorics.SpectralGraph.GroundedSpectrum.EigenvectorPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedSpectrum/EigenvectorPerturbation.lean) · 14 public theorems · 2 definitions · 523 lines

Flags: 1 formalization caveat

Viewing the vertex-grounded Laplacian $L_g(G, S) = L(G[V \setminus S]) + \mathrm{diag}(\alpha)$ as a nonnegative diagonal perturbation of the induced Laplacian $\bar{L} = L(G[V \setminus S])$, this module bounds how far the Perron–Frobenius eigenvector $x$ of $\lambda(L_g(G, S))$ can deviate from the constant vector $\mathbf{1}$, and deduces asymptotic tightness criteria for the cut-ratio approximation $|\partial_G S| / (|V| - |S|)$:

1. **Mean-deviation orthogonal decomposition**: `PaperLib.SimpleGraph.eigenvectorMean x` ($\gamma$) and `PaperLib.SimpleGraph.eigenvectorDeviation x` ($d = x - \gamma \mathbf{1}$), proving $\sum_i d_i = 0$, $\bar{L} x = \bar{L} d$, and the residual identity $\bar{L} d = (\lambda I - \Delta) x$.
2. **Algebraic-connectivity resolvent and norm bounds**: using the variational Fiedler bound $\lambda_2(\bar{L}) \|d\|_2^2 \le d^\top \bar{L} d$ and Cauchy–Schwarz, $$\lambda_2(\bar{L})^2 \sum_{i \notin S} d_i^2 \;\le\; \sum_{i \notin S} (\lambda - \alpha_i)^2 x_i^2 \;\le\; 2 |S| |\partial_G S|,$$ together with the intermediate estimates $(|V| - |S|) \lambda^2 \le |S| |\partial_G S|$ and $\sum_{i \notin S} \alpha_i^2 \le |S| |\partial_G S|$.
3. **Spread lower bound and $L^\infty$ minimum-component theorem**: for any $x$ with $\max_i x_i = 1$ and $x_{\min} = \inf_i x_i$, $$\frac{1}{2} (1 - x_{\min})^2 \;\le\; (1 - \gamma)^2 + (\gamma - x_{\min})^2 \;\le\; \sum_{i \notin S} d_i^2,$$ yielding when $|V \setminus S| \ge 2$ and $G[V \setminus S]$ is connected: $$x_{\min} \;\ge\; 1 - \frac{2 \sqrt{|S| |\partial_G S|}}{\lambda_2(G[V \setminus S])}, \qquad \frac{|\partial_G S|}{|V| - |S|} \left(1 - \frac{2 \sqrt{|S| |\partial_G S|}}{\lambda_2(G[V \setminus S])}\right) \;\le\; \lambda(L_g(G, S)) \;\le\; \frac{|\partial_G S|}{|V| - |S|}.$$
4. **Asymptotic tightness regimes**: along any sequence of graphs $(G_n, S_n)$ with connected nontrivial ungrounded subgraphs,
- a uniform strict bound $2 \sqrt{|S_n| |\partial_{G_n} S_n|} / \lambda_2(\bar{L}_n) \le 1 - c$ ($c > 0$) yields $c \cdot \frac{|\partial_{G_n} S_n|}{|V_n| - |S_n|} \le \lambda_n \le \frac{|\partial_{G_n} S_n|}{|V_n| - |S_n|}$;
- convergence $\sqrt{|S_n| |\partial_{G_n} S_n|} / \lambda_2(\bar{L}_n) \to 0$ yields exact first-order asymptotic equivalence $(1 - o(1)) \frac{|\partial_{G_n} S_n|}{|V_n| - |S_n|} \le \lambda_n \le \frac{|\partial_{G_n} S_n|}{|V_n| - |S_n|}$.

**Main declarations**

- `PaperLib.SimpleGraph.eigenvectorMean`, `PaperLib.SimpleGraph.eigenvectorMean_def`, `PaperLib.SimpleGraph.eigenvectorDeviation`, `PaperLib.SimpleGraph.eigenvectorDeviation_def`, `PaperLib.SimpleGraph.sum_eigenvectorDeviation_eq_zero`, `PaperLib.SimpleGraph.lapMatrix_mulVec_const_eq_zero`, `PaperLib.SimpleGraph.lapMatrix_induce_mulVec_eigenvectorDeviation`
- `PaperLib.SimpleGraph.algebraicConnectivity_sq_mul_sum_deviation_sq_le`, `PaperLib.SimpleGraph.card_compl_mul_groundedMinEigenvalue_sq_le`, `PaperLib.SimpleGraph.sum_groundedDegree_sq_le`, `PaperLib.SimpleGraph.sum_eigenvalue_sub_groundedDegree_sq_mul_le`, `PaperLib.SimpleGraph.half_one_sub_inf_sq_le_sum_deviation_sq`
- `PaperLib.SimpleGraph.one_sub_two_sqrt_div_algebraicConnectivity_le_inf`, `PaperLib.SimpleGraph.groundedMinEigenvalue_perturbation_sandwich`, `PaperLib.SimpleGraph.eventually_const_mul_le_groundedMinEigenvalue_of_ratio_le`, `PaperLib.SimpleGraph.tendsto_groundedMinEigenvalue_ratio_of_tendsto_zero`

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Davis & Kahan 1970](https://doi.org/10.1137/0707001), *The Rotation of Eigenvectors by a Perturbation. III*; [Miekkala 1993](https://doi.org/10.1007/bf01990530), *Graph properties for splitting with grounded Laplacian matrices*


### 1-Step Loop/Multi-Edge Switching and Uniform Random $d$-Regular Expansion

`PaperLib.Combinatorics.SpectralGraph.GroundedSpectrum.RandomRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedSpectrum/RandomRegular.lean) · 6 public theorems · 3 definitions · 920 lines

Building on `PaperLib.Combinatorics.SpectralGraph.GroundedSpectrum.RandomRegularFiber`, this module proves a uniform positive lower bound on $\mathbb{P}_{\mathrm{CM}}(\mathrm{erasedEdgeLoss} = 0)$ via 1-step loop/multi-edge stub switching and transfers configuration-model conductance to uniform random $d$-regular simple graphs:

1. **1-step loop/multi-edge switching and uniform simplicity probability**: 4-stub involution switch `PaperLib.SimpleGraph.switchFourStubs`, strict decrease of `erasedEdgeLoss` when switching a lost stub pair with a non-loop stub pair outside the distance-1 neighborhood, bounded backward multiplicity $d^2(d + 1) n$, and uniform lower bound $$\mathbb{P}_{\mathrm{CM}}(\mathrm{erasedEdgeLoss} = 0) \;\ge\; \frac{1}{2} \bigl(1 + 2 d(d + 1)\bigr)^{-6 d^2} \;>\; 0$$ for all $d \ge 1$ and $n \ge 32 d + 10$ with $2 \mid d n$ (proving $\Omega_{\mathrm{Fin}\,n, d}$ nonempty).
2. **Uniform a.a.s. edge-isoperimetric expansion of random $d$-regular graphs**: for every $d \ge 3$ and $\varepsilon > 0$, eventually for all $n$ with $2 \mid d n$, $$1 - \varepsilon \;\le\; \mathbb{P}_{\mathrm{Fin}\,n, d}\bigl(\{G \in \Omega_{\mathrm{Fin}\,n, d} : G.\mathrm{Connected} \land (d : \mathbb{R}) / 100 \le i(G)\}\bigr).$$

**Main definitions**

- `PaperLib.SimpleGraph.switchFourStubs`: 4-stub switching operation re-pairing two stub pairs in a configuration.

**Main results**

- `PaperLib.SimpleGraph.switchFourStubs_def`
- `PaperLib.SimpleGraph.configProb_erasedEdgeLoss_le_six_sq`
- `PaperLib.SimpleGraph.configProb_erasedEdgeLoss_eq_zero_ge`
- `PaperLib.SimpleGraph.regularGraphFinset_nonempty_of_even`
- `PaperLib.SimpleGraph.edgeIsoperimetricNumber_ge_of_hasConductance_of_simple`
- `PaperLib.SimpleGraph.uniformRegularMeasure_edgeIsoperimetricNumber_tendsto_one`

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Frieze & Karoński 2015](https://doi.org/10.1017/cbo9781316339831), *Introduction to Random Graphs*; [Bollobás 1980](https://doi.org/10.1016/s0195-6698(80)80030-8), *A probabilistic proof of an asymptotic formula for the number of labelled regular graphs*; [McKay & Wormald 1991](https://doi.org/10.1007/bf01275671), *Asymptotic enumeration by degree sequence of graphs with degreeso(n 1/2)*; [Wormald 1999](https://doi.org/10.1017/cbo9780511721335.010), *Models of Random Regular Graphs*


### Uniform $d$-Regular Simple Graph Space and Bollobás Configuration-Model Fiber Bijection

`PaperLib.Combinatorics.SpectralGraph.GroundedSpectrum.RandomRegularFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroundedSpectrum/RandomRegularFiber.lean) · 13 public theorems · 4 definitions · 409 lines

This module constructs the finite space $\Omega_{V, d}$ of $d$-regular simple graphs and its uniform probability measure $\mathbb{P}_{V, d}$, and proves Bollobás's exact $(d!)^{|V|}$ fiber theorem from the constant-degree configuration model $\mathbb{CM}(d)$:

1. **Uniform $d$-regular simple graph space and law**: `PaperLib.SimpleGraph.regularGraphFinset V d` ($\Omega_{V, d}$) and `PaperLib.SimpleGraph.uniformRegularMeasure V d` ($\mathbb{P}_{V, d}$ via `ProbabilityTheory.uniformOn`), `PaperLib.SimpleGraph.uniformRegularMeasure_real_apply`, and `PaperLib.SimpleGraph.isProbabilityMeasure_uniformRegularMeasure` when $\Omega_{V, d} \ne \emptyset$.
2. **Exact $(d!)^{|V|}$ configuration fiber equivalence**: `PaperLib.SimpleGraph.constDeg V d`, characterization `PaperLib.SimpleGraph.erasedEdgeLoss_eq_zero_iff_isRegularOfDegree`, explicit fiber bijection `PaperLib.SimpleGraph.regularConfigFiberEquiv` between `{C : Configuration (constDeg V d) // C.toSimpleGraph = G}` and `∀ v : V, Fin d ≃ {w : V // G.Adj v w}`, exact fiber cardinality $(d!)^{|V|}$, and exact conditional-probability identity transferring events from $\mathbb{CM}(d)$ to $\mathbb{P}_{V,d}$.

**Main definitions**

- `PaperLib.SimpleGraph.regularGraphFinset`: the finite set $\Omega_{V, d}$ of $d$-regular simple graphs on $V$.
- `PaperLib.SimpleGraph.uniformRegularMeasure`: the uniform probability measure $\mathbb{P}_{V, d}$ on $\Omega_{V, d}$.
- `PaperLib.SimpleGraph.constDeg`: the constant degree sequence $v \mapsto d$.
- `PaperLib.SimpleGraph.regularConfigFiberEquiv`: the explicit bijection between configurations erasing to a $d$-regular graph $G$ and families of local stub-to-neighbor bijections.

**Main results**

- `PaperLib.SimpleGraph.regularGraphFinset_def`, `PaperLib.SimpleGraph.coe_regularGraphFinset`, `PaperLib.SimpleGraph.mem_regularGraphFinset`
- `PaperLib.SimpleGraph.uniformRegularMeasure_def`, `PaperLib.SimpleGraph.isProbabilityMeasure_uniformRegularMeasure`, `PaperLib.SimpleGraph.uniformRegularMeasure_real_apply`
- `PaperLib.SimpleGraph.constDeg_def`, `PaperLib.SimpleGraph.degreeSequenceSum_constDeg`, `PaperLib.SimpleGraph.stubConst_ext`
- `PaperLib.SimpleGraph.erasedEdgeLoss_eq_zero_iff_isRegularOfDegree`, `PaperLib.SimpleGraph.adj_partner_of_regular_graph`, `PaperLib.SimpleGraph.card_regularConfigFiber`, `PaperLib.SimpleGraph.uniformRegularMeasure_real_mul_configProb_eq`

**Sources**: [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Bollobás 1980](https://doi.org/10.1016/s0195-6698(80)80030-8), *A probabilistic proof of an asymptotic formula for the number of labelled regular graphs*; [Wormald 1999](https://doi.org/10.1017/cbo9780511721335.010), *Models of Random Regular Graphs*


### Grover Walk Spectral Mapping Theorem and Cosine Eigenvalue Decompositions

`PaperLib.Combinatorics.SpectralGraph.GroverSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroverSpectrum.lean) · 33 public theorems · 8 definitions · 1,478 lines

Formalizes the Higuchi–Konno–Sato–Segawa Spectral Mapping Theorem for discrete-time Grover walks on finite simple graphs `G : SimpleGraph V`, together with periodicity cosine decompositions:

1. `SimpleGraph.groverOrbitMultiset`: local lift mapping `t ∈ [-1, 1]` to `{1}` (`t = 1`), `{-1}` (`t = -1`), and `{exp (i arccos t), exp (-i arccos t)}` (`|t| < 1`).
2. Universal degree-positive SMT (`roots_charpoly_groverMatrix_of_degree_pos`): for `∀ v, 0 < G.degree v`, `Spec(U(G)) = Spec(T(G)).bind groverOrbitMultiset + [1]^{|E|+m_1-|V|} + [-1]^{|E|+m_{-1}-|V|}`.
3. Connected SMT (`Connected.roots_charpoly_groverMatrix`): under `G.Connected` and `2 ≤ Fintype.card V`, `m_1(T) = 1` and `m_{-1}(T) = dim ker(T(G) + I)`.
4. Periodicity cosine spectrum under `U(G) ^ (2l) = 1` (`0 < l`) and `K_2`/`K_3`/`K_1` witnesses.

**Main declarations**

- `SimpleGraph.groverOrbitMultiset` (`_def`, `mem_`, `_one`, `_neg_one`, `_of_abs_lt_one`, `_cos_of_mem_Icc`, `card_groverOrbitMultiset_eq_one_iff`).
- `SimpleGraph.abs_le_one_of_mem_roots_charpoly_symNormAdjMatrix`, `SimpleGraph.card_roots_charpoly_groverMatrix`, `SimpleGraph.card_le_card_edgeFinset_add_count_one_of_degree_pos`, `SimpleGraph.card_le_card_edgeFinset_add_count_neg_one_of_degree_pos`, `SimpleGraph.roots_charpoly_groverMatrix_of_degree_pos`.
- `SimpleGraph.Connected.card_le_card_edgeFinset_add_one`, `SimpleGraph.Connected.card_le_card_edgeFinset_add_finrank_ker_add_id`, `SimpleGraph.Connected.roots_charpoly_groverMatrix`, `SimpleGraph.Connected.groverOrbitMultiset_subset_roots_charpoly_groverMatrix`, `SimpleGraph.Connected.exp_I_mul_arccos_mem_roots_charpoly_groverMatrix`, `SimpleGraph.Connected.exp_neg_I_mul_arccos_mem_roots_charpoly_groverMatrix`.
- `SimpleGraph.mem_roots_symNormAdjMatrix_eq_cyclotomicCos_of_pow_eq_one`, `SimpleGraph.cyclotomicCos_strictAntiOn_le`, `SimpleGraph.roots_charpoly_symNormAdjMatrix_eq_sum_cyclotomicCos`, `SimpleGraph.Connected.roots_charpoly_symNormAdjMatrix_eq_sum_cyclotomicCos_of_pow_eq_one`, `SimpleGraph.Connected.count_cyclotomicCos_zero_of_pow_eq_one`, `SimpleGraph.Connected.count_cyclotomicCos_half_of_pow_eq_one`, `SimpleGraph.Connected.isBipartite_iff_count_cyclotomicCos_half_eq_one`.
- `SimpleGraph.roots_charpoly_groverMatrix_top_fin_two`, `SimpleGraph.card_roots_charpoly_groverMatrix_top_fin_three`, `SimpleGraph.not_roots_charpoly_groverMatrix_bot_fin_one`.

**Literature-linked results**

- *theorem, exact match* — Proves the Higuchi-Konno-Sato-Segawa spectral mapping theorem expressing the characteristic polynomial roots of groverMatrix in terms of normalized adjacency eigenvalues plus +/- 1 support multiplicities and cyclotomic periodicity criteria. (33 declarations; Higuchi, Konno, Sato & Segawa 2014; Higuchi, Konno, Sato & Segawa 2017; Yoshie 2019)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Terras 2010](https://doi.org/10.1017/cbo9780511760426), *Zeta Functions of Graphs*; [Higuchi, Konno, Sato & Segawa 2014](https://doi.org/10.1016/j.jfa.2014.09.003), *Spectral and asymptotic properties of Grover walks on crystal lattices*; [Higuchi, Konno, Sato & Segawa 2017](https://doi.org/10.4036/iis.2017.a.10), *Periodicity of the Discrete-time Quantum Walk on a Finite Graph*; [Yoshie 2019](https://doi.org/10.1007/s00373-019-02059-6), *Periodicities of Grover Walks on Distance-Regular Graphs*


### Discrete-Time Grover Walks, Symmetric Adjacency Normalization, and Periodicity

`PaperLib.Combinatorics.SpectralGraph.GroverWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/GroverWalk.lean) · 93 public theorems · 9 definitions · 1,457 lines

Develops the spectral and unitary operator framework for discrete-time Grover walks on finite simple graphs `G : SimpleGraph V`:

1. `SimpleGraph.symNormAdjMatrix` (`T(G) = D^{-1/2} A(G) D^{-1/2}`): symmetry, relation to `normAdjMatrix` and `normLapMatrix`, trace formulas, `1 ± T(G)` positive semidefiniteness and `[-1, 1]` enclosure, `±1`-eigenspaces on connected graphs (`2 ≤ Fintype.card V`), rational `charpoly` on regular graphs, and isomorphism invariance.
2. Dart coin/shift factorization (`SimpleGraph.dartIncidence`, `SimpleGraph.dartReversal`, `Dᵀ * S * D = T(G)`) and the orthogonal/unitary Grover matrices `SimpleGraph.groverRealMatrix` and `SimpleGraph.groverMatrix`.
3. `SimpleGraph.IsGroverPeriodic`, minimal period `SimpleGraph.IsGroverPeriodicWith`, divisibility, isomorphism invariance via `SimpleGraph.Iso.dartEquiv`, and the SMT eigenvalue criterion `G.groverMatrix ^ τ = 1 ↔ ∀ μ ∈ G.groverMatrix.charpoly.roots, μ ^ τ = 1`.
4. Exact minimal periods on `cycleGraph n` (`3 ≤ n`), `K₁`, `K₂`, `K₃`, and `Fin 1` sharpness.

**Main declarations**

- `SimpleGraph.symNormAdjMatrix` (with `_def`, `_apply`, `_apply_self`, `_bot`, `isSymm_`, `isHermitian_`, `trace_`, `_eq_normAdjMatrix`, `normLapMatrix_add_symNormAdjMatrix`, `_eq_one_sub_normLapMatrix`, `trace_symNormAdjMatrix_sq_eq` / `_of_regular` / `_zero`, `posSemidef_one_sub_` / `posSemidef_one_add_`, `abs_eigenvalues₀_symNormAdjMatrix_le_one`, `eigenvalues₀_symNormAdjMatrix_eq_one_sub_normLapMatrix`, `Connected.degree_pos_of_two_le_card`, `Connected.symNormAdjMatrix_mulVec_one_iff`, `Connected.ker_one_sub_symNormAdjMatrix_eq_span_sqrtDeg`, `Connected.finrank_ker_symNormAdjMatrix_sub_id_eq_one`, `Connected.count_roots_charpoly_symNormAdjMatrix_one_eq_one`, `Connected.finrank_ker_symNormAdjMatrix_add_id`, `Connected.count_roots_charpoly_symNormAdjMatrix_neg_one`, `charpoly_symNormAdjMatrix_of_regular`, `exists_rat_charpoly_symNormAdjMatrix_of_regular`, `Iso.symNormAdjMatrix_reindex`, `Iso.charpoly_symNormAdjMatrix_eq`).
- `SimpleGraph.dartIncidence`, `SimpleGraph.dartReversal`, `SimpleGraph.groverRealMatrix`, `SimpleGraph.groverMatrix` (with `_def`, `_apply`, involutivity/orthogonality/unitarity, `dartIncidence_transpose_mul_dartReversal_mul_dartIncidence`, `groverMatrix_mem_unitaryGroup`, `isStarNormal_groverMatrix`).
- `SimpleGraph.IsGroverPeriodic`, `SimpleGraph.IsGroverPeriodicWith` (with `dvd_of_pow_eq_one`, `exists_isGroverPeriodicWith`, `Iso.dartEquiv`, `Iso.groverMatrix_reindex`, `Iso.isGroverPeriodic_iff`, `Iso.isGroverPeriodicWith_iff`, `groverMatrix_pow_eq_one_iff_forall_roots`, `isGroverPeriodic_iff_exists_forall_roots_pow_eq_one`, `norm_eq_one_of_mem_roots_charpoly_groverMatrix`).
- `isGroverPeriodicWith_cycleGraph`, `isGroverPeriodic_cycleGraph`, `isGroverPeriodicWith_bot_fin_one`, `isGroverPeriodicWith_top_fin_two`, `isGroverPeriodicWith_top_fin_three`, `symNormAdjMatrix_bot_fin_one`, `ker_symNormAdjMatrix_sub_id_bot_fin_one`.

**Literature-linked results**

- *theorem, exact match* — Proves spectral bounds [-1, 1] and normalized-Laplacian bridges for symNormAdjMatrix, unitarity of groverMatrix, eigenvalue root-of-unity periodicity characterizations, and cycle/complete-graph periodicity witnesses. (93 declarations; Higuchi, Konno, Sato & Segawa 2014; Higuchi, Konno, Sato & Segawa 2017; Yoshie 2019; Chung 1997)

**Sources**: [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Terras 2010](https://doi.org/10.1017/cbo9780511760426), *Zeta Functions of Graphs*; [Higuchi, Konno, Sato & Segawa 2014](https://doi.org/10.1016/j.jfa.2014.09.003), *Spectral and asymptotic properties of Grover walks on crystal lattices*; [Higuchi, Konno, Sato & Segawa 2017](https://doi.org/10.4036/iis.2017.a.10), *Periodicity of the Discrete-time Quantum Walk on a Finite Graph*; [Yoshie 2019](https://doi.org/10.1007/s00373-019-02059-6), *Periodicities of Grover Walks on Distance-Regular Graphs*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*


### Adjacency Spectra, Eigenspace Decomposition, and Coordinate Slices of Hamming Graphs

`PaperLib.Combinatorics.SpectralGraph.HammingSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HammingSpectrum.lean) · 66 public theorems · 8 definitions · 1,230 lines

This module develops the real adjacency spectral theory of uniform $q$-ary Hamming graphs `SimpleGraph.uniformHammingGraph n q` ($H(n, q)$) on top of `PaperLib.Combinatorics.SimpleGraph.HammingGraph`, `PaperLib.Combinatorics.SpectralGraph.BridgeSpectrum`, and `PaperLib.LinearAlgebra.Matrix.Kronecker`:

1. **Box-product and Hamming tensor eigenfunctions**: `SimpleGraph.boxProdTensorFun`, `SimpleGraph.boxProdTensorFun_mem_eigenspace`, `SimpleGraph.uniformHammingTensorFun`, `SimpleGraph.uniformHammingTensorFun_mem_eigenspace`, and support multiplicativity.
2. **Eigenvalues, eigenspaces, and spectral decomposition of $H(n, q)$**: `SimpleGraph.uniformHammingEigenvalue` ($\lambda_i(n, q) = n(q - 1) - q i$), `SimpleGraph.uniformHammingEigenspace` ($U_i(n, q)$), `SimpleGraph.uniformHammingEigenspaceSum` ($U_{[i, j]}(n, q)$), orthogonality, `SimpleGraph.iSupIndep_uniformHammingEigenspace`, completeness `SimpleGraph.iSup_uniformHammingEigenspace_eq_top` for `1 ≤ q`, vanishing outside `[0, n]`, and the band-intersection formula `SimpleGraph.uniformHammingEigenspaceSum_inf`.
3. **Coordinate permutations, slices, and spectral reduction**: `SimpleGraph.uniformHammingPerm`, `SimpleGraph.uniformHammingSlice`, support decomposition, and slice reduction theorems on both $U_i(n + 1, q)$ and $U_{[i, j]}(n + 1, q)$.
4. **Concrete witnesses**: nontrivial eigenfunction and orthogonality witnesses on $H(2, 3)$.

**Main declarations**

- `SimpleGraph.boxProdTensorFun`, `SimpleGraph.boxProdTensorFun_mem_eigenspace`, `SimpleGraph.uniformHammingTensorFun`, `SimpleGraph.uniformHammingTensorFun_mem_eigenspace`, `SimpleGraph.ncard_support_uniformHammingTensorFun`.
- `SimpleGraph.uniformHammingEigenvalue`, `SimpleGraph.uniformHammingEigenspace`, `SimpleGraph.uniformHammingEigenspaceSum`, `SimpleGraph.iSup_uniformHammingEigenspace_eq_top`, `SimpleGraph.iSupIndep_uniformHammingEigenspace`, `SimpleGraph.uniformHammingEigenspaceSum_inf`.
- `SimpleGraph.uniformHammingPerm`, `SimpleGraph.uniformHammingSlice`, `SimpleGraph.uniformHammingSlice_sub_mem_eigenspace`, `SimpleGraph.sum_uniformHammingSlice_mem_eigenspace`, `SimpleGraph.uniformHammingSlice_mem_eigenspace_sup`, `SimpleGraph.uniformHammingSlice_sub_mem_eigenspaceSum`, `SimpleGraph.sum_uniformHammingSlice_mem_eigenspaceSum`, `SimpleGraph.uniformHammingSlice_mem_eigenspaceSum`.

**Literature-linked results**

- *theorem, exact match* — Proves complete orthogonal decomposition of C^(Z_q^n) into uniformHammingEigenspace blocks, exact linear eigenvalues (q - 1) * n - q * k, permutation symmetry, and coordinate-slice containment characterizations. (66 declarations; Babai 1979; Biggs 1973)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*; [Biggs 1973](https://doi.org/10.1016/0095-8956(73)90042-7), *Perfect codes in graphs*


### Hashimoto Non-Backtracking Matrix, Bass's Determinant Identity, and Cycle Counting

`PaperLib.Combinatorics.SpectralGraph.HashimotoMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HashimotoMatrix.lean) · 29 public theorems · 16 definitions · 1,034 lines

This module develops the combinatorics and linear algebra of the Hashimoto (non-backtracking) edge adjacency matrix of a finite simple graph `G`:

1. **Dart adjacency, dart involution, and Hashimoto non-backtracking matrices**: `SimpleGraph.dartAdjMatrix`, `SimpleGraph.dartInvMatrix`, `SimpleGraph.hashimotoMatrix`, and the Hadamard identity `SimpleGraph.dartInvMatrix_eq_hadamard`.
2. **Bass's determinant identity**: the polynomial/ring identity `SimpleGraph.bass_det_identity`, its unit specialization `SimpleGraph.bass_det_identity_of_isUnit`, and the division-free specialization `SimpleGraph.bass_det_identity_of_card_le` when `Fintype.card V ≤ #G.edgeFinset`.
3. **Closed non-backtracking (reduced) dart cycles, primitivity, and Möbius inversion**: `SimpleGraph.ClosedReducedDartWalk`, `SimpleGraph.ClosedReducedDartWalk.IsPrimitive`, `SimpleGraph.PrimitiveReducedDartWalk`, cyclic equivalence classes `SimpleGraph.PrimeReducedCycleClass`, the trace formula `SimpleGraph.trace_hashimotoMatrix_pow_eq_card`, the divisor-sum decomposition `SimpleGraph.trace_hashimotoMatrix_pow_eq_sum_divisors`, and Möbius inversion `SimpleGraph.mul_primeReducedCycleCount_eq_sum_moebius`.

**Main declarations**

- `SimpleGraph.dartAdjMatrix`, `SimpleGraph.dartInvMatrix`, `SimpleGraph.hashimotoMatrix`, `SimpleGraph.dartInvMatrix_eq_hadamard`: dart transition matrices and Hadamard identity.
- `SimpleGraph.bass_det_identity`, `SimpleGraph.bass_det_identity_of_isUnit`, `SimpleGraph.bass_det_identity_of_card_le`: Bass's determinant identity over commutative rings.
- `SimpleGraph.ClosedReducedDartWalk`, `SimpleGraph.ClosedReducedDartWalk.IsPrimitive`, `SimpleGraph.PrimitiveReducedDartWalk`, `SimpleGraph.PrimeReducedCycleClass`, `SimpleGraph.primeReducedCycleCount`: closed reduced dart cycles and primitive cycle classes.
- `SimpleGraph.trace_hashimotoMatrix_pow_eq_card`, `SimpleGraph.trace_hashimotoMatrix_pow_eq_sum_divisors`, `SimpleGraph.mul_primeReducedCycleCount_eq_sum_moebius`: trace and Möbius inversion formulas.

**Literature-linked results**

- *theorem, exact match* — Proves Bass determinant identity det(I - u * B) = (1 - u^2)^(|E| - |V|) * det(I - u * A + u^2 * (D - I)), trace-power walk counting, and Mobius inversion for primitive reduced cycle counts. (29 declarations; Hashimoto 1989; Bass 1992; Foata & Zeilberger 1999)

**Sources**: [Terras 2010](https://doi.org/10.1017/cbo9780511760426), *Zeta Functions of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Hashimoto 1989](https://doi.org/10.1016/b978-0-12-330580-0.50015-x), *Zeta Functions of Finite Graphs and Representations of p-Adic Groups*; [Bass 1992](https://doi.org/10.1142/s0129167x92000357), *The Ihara-Selberg Zeta Function of a Tree Lattice*; [Foata & Zeilberger 1999](https://doi.org/10.1090/s0002-9947-99-02234-5), *A Combinatorial Proof of Bass's Evaluations of the Ihara-Selberg Zeta Function for Graphs*


### Graph Laplacian Spectral Projections, Continuous-Time Heat Kernel, and Normalized Diffusion

`PaperLib.Combinatorics.SpectralGraph.HeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HeatKernel.lean) · 64 public theorems · 6 definitions · 851 lines

This module develops the real Euclidean eigenspaces and orthogonal spectral projections of the combinatorial Laplacian `SimpleGraph.lapMatrix`, the continuous-time heat kernel `H_t = exp(-t L)`, and the normalized heat diffusion ratio `r_t(u, v) = H_t(u, v) / H_t(u, u)` on finite simple graphs under standard Lean axioms.

**Main declarations**

- **Laplacian eigenspaces & spectrum**: `SimpleGraph.lapEuclideanEigenspace`, `SimpleGraph.mem_lapEuclideanEigenspace_iff`, `SimpleGraph.lapEuclideanEigenspace_eq_eigenspace`, `SimpleGraph.finrank_lapEuclideanEigenspace_eq_count_roots`, `SimpleGraph.isOrtho_lapEuclideanEigenspace`, `SimpleGraph.lapSpectrumFinset`, `SimpleGraph.mem_lapSpectrumFinset_iff`, `SimpleGraph.lapSpectrumFinset_nonneg`, `SimpleGraph.zero_mem_lapSpectrumFinset`.
- **Laplacian spectral projections**: `SimpleGraph.lapSpectralProj`, `SimpleGraph.lapSpectralProj_isHermitian`, `SimpleGraph.lapSpectralProj_isSymm`, `SimpleGraph.lapSpectralProj_transpose`, `SimpleGraph.lapSpectralProj_mul_self`, `SimpleGraph.lapSpectralProj_mul_lapSpectralProj_of_ne`, `SimpleGraph.lapMatrix_mul_lapSpectralProj`, `SimpleGraph.lapSpectralProj_mul_lapMatrix`, `SimpleGraph.lapSpectralProj_eq_zero_of_notMem`, `SimpleGraph.lapSpectralProj_ne_zero_iff`, `SimpleGraph.lapSpectralProj_diag_nonneg`, `SimpleGraph.sum_lapSpectralProj_eq_one`, `SimpleGraph.sum_smul_lapSpectralProj_eq_lapMatrix`, `SimpleGraph.sum_pow_smul_lapSpectralProj_eq_lapMatrix_pow`, `SimpleGraph.aeval_lapMatrix_eq_sum_smul_lapSpectralProj`, `SimpleGraph.Connected.lapEuclideanEigenspace_zero`, `SimpleGraph.Connected.lapSpectralProj_zero`, `SimpleGraph.Connected.lapSpectralProj_zero_apply`, `SimpleGraph.IsRegularOfDegree.lapMatrix_eq`, `SimpleGraph.IsRegularOfDegree.lapEuclideanEigenspace_eq`, `SimpleGraph.IsRegularOfDegree.lapSpectralProj_eq_spectralProj`, `SimpleGraph.IsRegularOfDegree.mem_lapSpectrumFinset_iff`.
- **Continuous-time heat kernel**: `SimpleGraph.heatKernel`, `SimpleGraph.heatKernel_zero`, `SimpleGraph.heatKernel_add`, `SimpleGraph.heatKernel_transpose`, `SimpleGraph.heatKernel_eq_sum_lapSpectralProj`, `SimpleGraph.heatKernel_apply_eq_sum_lapSpectralProj`, `SimpleGraph.hasDerivAt_heatKernel_apply`, `SimpleGraph.hasDerivAt_heatKernel_apply_neg_lapMatrix_mul`, `SimpleGraph.deriv_heatKernel_apply`, `SimpleGraph.heatKernel_diag_pos`, `SimpleGraph.sum_heatKernel_row_eq_one`, `SimpleGraph.Connected.tendsto_heatKernel_atTop`, `SimpleGraph.Iso.heatKernel_apply`.
- **Normalized heat diffusion & examples**: `SimpleGraph.normalizedHeatKernel`, `SimpleGraph.Connected.tendsto_normalizedHeatKernel_atTop`, `SimpleGraph.HasMonotonicNormalizedHeatDiffusion`, `SimpleGraph.Iso.hasMonotonicNormalizedHeatDiffusion_iff`, `SimpleGraph.hasMonotonicNormalizedHeatDiffusion_top`, `SimpleGraph.hasMonotonicNormalizedHeatDiffusion_top_fin_three`, `SimpleGraph.not_tendsto_normalizedHeatKernel_atTop_bot_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Proves spectral-projection expansions, heat-equation derivatives, semigroup laws, strict positivity, Markov row-sum 1, large-time equilibrium limits, and monotonic diffusion verification on complete graphs. (64 declarations; Chung 2007; Chung & Yau 2000; Regev & Shinkar 2016)

**Sources**: [Grigor'yan 2018](https://doi.org/10.1090/ulect/071), *Introduction to Analysis on Graphs*; [Barlow 2017](https://doi.org/10.1017/9781107415690), *Random Walks and Heat Kernels on Graphs*; [Chung 2007](https://doi.org/10.1073/pnas.0708838104), *The heat kernel as the pagerank of a graph*; [Chung & Yau 2000](https://doi.org/10.1006/jcta.2000.3094), *Discrete Green's Functions*; [Regev & Shinkar 2016](https://doi.org/10.1214/16-ecp4392), *A counterexample to monotonicity of relative mass in random walks*


### Hermitian Matrix Pinching and Second Inertia-Type Chromatic Bounds for Graph Powers

`PaperLib.Combinatorics.SpectralGraph.HermitianPinching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HermitianPinching.lean) · 14 public theorems · 0 definitions · 961 lines

This module proves the Elphick–Wocjan (2019) Hermitian pinching inequality for partitioned Hermitian matrices with vanishing diagonal blocks and deduces the Abiad–Coutinho–Fiol–Nogueira– Srinivasan (2020) second inertia-type lower bound on the chromatic number of graph distance powers $G^{(k)}$.

**Main declarations**

- `Matrix.IsHermitian.card_eigenvalues_pos_le_sub_one_mul_neg_of_eq_zero`, `Matrix.IsHermitian.card_eigenvalues_neg_le_sub_one_mul_pos_of_eq_zero`, `Matrix.IsHermitian.posInertia_le_sub_one_mul_negInertia_of_eq_zero`, `Matrix.IsHermitian.negInertia_le_sub_one_mul_posInertia_of_eq_zero`: Elphick–Wocjan Hermitian pinching inequalities.
- `SimpleGraph.card_adjEigenvalues_eval_pos_le_sub_one_mul_neg_of_colorable`, `SimpleGraph.card_adjEigenvalues_eval_neg_le_sub_one_mul_pos_of_colorable`, `SimpleGraph.card_adjEigenvalues_eval_pos_le_sub_one_mul_neg_of_diag_zero`, `SimpleGraph.card_adjEigenvalues_eval_neg_le_sub_one_mul_pos_of_diag_zero`, `SimpleGraph.le_toNat_chromaticNumber_graphPower_of_diag_zero`, `SimpleGraph.le_toNat_chromaticNumber_graphPower_of_const_diag`, `SimpleGraph.le_toNat_chromaticNumber_of_adjEigenvalues`, `SimpleGraph.le_toNat_chromaticNumber_of_exists_adj`: ACFNS second inertia-type lower bounds for $\chi(G^{(k)})$ and $\chi(G)$.
- `SimpleGraph.completeGraph_fin_three_second_inertia_bound`, `SimpleGraph.cycleGraph_four_second_inertia_bound`: sharpness witnesses on $K_3$ ($k = 1$) and $C_4$ ($k = 2$).

**Literature-linked results**

- *theorem, close match* — Elphick–Wocjan Hermitian matrix pinching inequality for partitioned block matrices and resulting second-inertia chromatic and k-independence bounds for graph powers. (14 declarations; Elphick & Wocjan 2017; Elphick & Wocjan 2019; Abiad, Cioabă & Tait 2016)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Elphick & Wocjan 2017](https://doi.org/10.37236/6404), *An Inertial Lower Bound for the Chromatic Number of a Graph*; [Elphick & Wocjan 2019](https://doi.org/10.1016/j.jcta.2019.06.008), *Spectral lower bounds for the quantum chromatic number of a graph*; [Abiad, Cioabă & Tait 2016](https://doi.org/10.1016/j.laa.2016.08.024), *Spectral bounds for the k-independence number of a graph*


### Hermitian-Adjacency Spectra, Eisenstein Integrality, and Abelian Mixed Cayley Digraphs

`PaperLib.Combinatorics.SpectralGraph.HermitianSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HermitianSpectrum.lean) · 121 public theorems · 17 definitions · 1,408 lines

This module develops Mohar's second-kind Hermitian-adjacency matrix (`Digraph.hermitianAdjMatrix`), Guo–Mohar's first-kind Hermitian-adjacency matrix (`Digraph.guoMoharHermitianAdjMatrix`), Eisenstein integrality, and complex Fourier spectral diagonalization for additive and multiplicative abelian Cayley digraphs (`Digraph.addCayley`, `AddCommGroup.cayleyColorMatrix`).

**Main declarations**

- **Roots of unity and Eisenstein integers**: `Complex.omegaSix`, `Complex.omegaThree`, `Complex.omegaThree_eq_omegaComplex`, `Complex.isPrimitiveRoot_omegaSix`, `Complex.isPrimitiveRoot_omegaThree`, `Complex.IsEisensteinInteger`, `Complex.isEisensteinInteger_iff_mem_range_toComplex`, `Complex.not_isEisensteinInteger_I`, `Complex.isIntegral_and_mem_range_ratCast_iff`.
- **Hermitian-adjacency matrices and integrality**: `Digraph.weightedHermitianAdjMatrix`, `Digraph.hermitianAdjMatrix`, `Digraph.guoMoharHermitianAdjMatrix`, `Digraph.isHermitian_hermitianAdjMatrix`, `Digraph.isHermitian_guoMoharHermitianAdjMatrix`, `Digraph.hermitianAdjMatrix_eq_adjMatrix_of_isSymmetric`, `Digraph.hermitianAdjMatrix_eq_symm_add_oriented`, `Digraph.IsHSIntegral`, `Digraph.IsGuoMoharIntegral`, `Digraph.IsEisensteinIntegral`, `Digraph.isHSIntegral_iff_eigenvalues`, `Digraph.isHSIntegral_iff_spectrum`, `Digraph.isEisensteinIntegral_iff_spectrum`, `Digraph.IsSymmetric.isEisensteinIntegral_iff_isHSIntegral`, `SimpleGraph.toDigraph_isHSIntegral_iff`, `SimpleGraph.toDigraph_isGuoMoharIntegral_iff`, `SimpleGraph.toDigraph_isEisensteinIntegral_iff`.
- **Abelian Cayley Fourier diagonalization**: `Digraph.addCayley`, `Digraph.addCayley_inf_reverse`, `Digraph.addCayley_sdiff_reverse`, `Digraph.addCayleyIsoCayley`, `Digraph.addCayley_eq_toDigraph_addCayley`, `Digraph.cayley_eq_toDigraph_mulCayley`, `AddChar.toCharRepresentation`, `AddChar.character_toCharRepresentation`, `AddCommGroup.cayleyColorMatrix`, `AddCommGroup.cayleyColorMatrix_mulVec_addChar`, `AddCommGroup.charpoly_cayleyColorMatrix`, `AddCommGroup.spectrum_cayleyColorMatrix`, `AddCommGroup.hsMixedCharEig`, `AddCommGroup.adjMixedCharEig`, `Digraph.charpoly_hermitianAdjMatrix_addCayley`, `Digraph.isHSIntegral_addCayley_iff`, `Digraph.isEisensteinIntegral_addCayley_iff`.
- **Concrete witnesses**: `Digraph.directedCycle_zmod_three_witness`, `Digraph.directedCycle_zmod_four_witness`, `Digraph.mixedCayley_zmod_three_sq_witness`, `Digraph.fin_two_witnesses`.

**Literature-linked results**

- *theorem, close match* — Eigenvalue interlacing, Eisenstein integrality criteria, character diagonalization for abelian mixed Cayley digraphs, and real-spectrum bipartite reductions. (121 declarations; Guo & Mohar 2016; Mohar 2019; Li & Yu 2022; Babai 1979)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Guo & Mohar 2016](https://doi.org/10.1002/jgt.22057), *Hermitian Adjacency Matrix of Digraphs and Mixed Graphs*; [Mohar 2019](https://doi.org/10.1016/j.laa.2019.09.024), *A new kind of Hermitian matrices for digraphs*; [Li & Yu 2022](https://doi.org/10.1016/j.disc.2022.112798), *Hermitian adjacency matrix of the second kind for mixed graphs*; [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*


### High-Girth Bounded-Degree Edge Expanders and Ball Growth Bounds

`PaperLib.Combinatorics.SpectralGraph.HighGirthExpander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HighGirthExpander.lean) · 8 public theorems · 18 definitions · 1,463 lines

This module proves under standard Lean axioms the existence of bounded-degree finite simple edge-expander graphs of arbitrarily large girth and arbitrarily large vertex count, together with the elementary exponential upper bound on closed metric balls in bounded-degree graphs:

1. **Closed-ball volume bound**: for any finite `G : SimpleGraph V` with maximum degree at most `D : ℕ`, every closed `r`-ball `G.closedBallFinset v r` (and its `Set.ncard` equivalents via `G.edist` and `G.dist`) has cardinality at most `(D + 1) ^ r`.
2. **High-girth bounded-degree edge expanders**: for every `g N₀ : ℕ`, there exist `n ≥ N₀` and `G : SimpleGraph (Fin n)` with `(g : ℕ∞) < G.egirth`, `0 < G.girth ∧ g < G.girth`, uniform degree bounds `10 ≤ G.degree v ≤ 20`, and `G.IsEdgeExpander (1 / 2)`. The proof uses finite counting over `20`-tuples of permutations on `Fin M`, removing parallel-edge and short-cycle vertices followed by `10`-core pruning.
3. **Non-vacuity and sharpness witnesses**: concrete instantiations on `⊤ : SimpleGraph (Fin 4)`, `⊥ : SimpleGraph (Fin 3)`, and `exists_girth_gt_isEdgeExpander` at `g = 4, N₀ = 1`.

**Main declarations**

- `SimpleGraph.card_closedBall_le_of_degree_le`, `SimpleGraph.ncard_setOf_edist_le_of_degree_le`, `SimpleGraph.ncard_setOf_dist_le_of_degree_le`, `SimpleGraph.Connected.ncard_setOf_dist_le_of_degree_le`: closed `r`-ball volume bounds.
- `SimpleGraph.exists_highGirth_isEdgeExpander`, `SimpleGraph.exists_girth_gt_isEdgeExpander`: existence of high-girth bounded-degree `(1 / 2)`-edge-expanders on `Fin n`.
- `SimpleGraph.card_closedBall_le_witness`, `SimpleGraph.exists_highGirth_isEdgeExpander_witness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Exponential upper bounds on closed metric balls in bounded-degree graphs and unconditional existence of arbitrarily large high-girth bounded-degree edge expanders. (8 declarations; Margulis 1982; Alon & Chung 1988; Alon 1986)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lubotzky 1994](https://doi.org/10.1007/978-3-0346-0332-4), *Discrete Groups, Expanding Graphs and Invariant Measures*; [Margulis 1982](https://doi.org/10.1007/bf02579283), *Explicit constructions of graphs without short cycles and low density codes*; [Alon & Chung 1988](https://doi.org/10.1016/0012-365x(88)90189-6), *Explicit construction of linear sized tolerant networks*; [Alon 1986](https://doi.org/10.1007/bf02579166), *Eigenvalues and expanders*


### Hoffman's Ratio Bound and Strongly Regular Spectral Parameter Identities

`PaperLib.Combinatorics.SpectralGraph.HoffmanRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HoffmanRatio.lean) · 11 public theorems · 0 definitions · 320 lines

This module establishes Hoffman's ratio bound (the Delsarte–Hoffman coclique bound) for finite regular graphs in terms of the smallest adjacency eigenvalue `SimpleGraph.leastAdjEigenvalue`, together with parameter recovery identities for strongly regular graphs from their three eigenvalues and concrete tightness witnesses:

1. `SimpleGraph.IsRegularOfDegree.card_indep_mul_le_hoffman`, `SimpleGraph.IsRegularOfDegree.card_indep_le_hoffman`, `SimpleGraph.IsRegularOfDegree.indepNum_mul_le_hoffman`, `SimpleGraph.IsRegularOfDegree.hoffman_indepNum_le`: Hoffman's ratio bound `α(G) ≤ -|V| * λ_min / (k - λ_min)` for any `k`-regular graph (`0 < k` and `Nonempty V`, or equivalently `G ≠ ⊥`), proved directly from the Rayleigh quotient lower bound `SimpleGraph.leastAdjEigenvalue_le_dotProduct_mulVec`.
2. `SimpleGraph.coe_mu_eq_k_add_srgEigPos_mul_srgEigNeg`, `SimpleGraph.coe_ell_eq_k_add_srgEigPos_add_srgEigNeg_add_mul`, `SimpleGraph.IsSRGWith.param_recovery_of_eigs`: recovery of strongly regular parameters `(ℓ, μ)` from `(k, θ₁, θ₂)` via `ℓ = k + θ₁ + θ₂ + θ₁ θ₂` and `μ = k + θ₁ θ₂`.
3. Tightness and parameter recovery witnesses on `K_3` (`Fin 3`) and `cycleGraph 5` (`Fin 5`) under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsRegularOfDegree.card_indep_mul_le_hoffman`, `IsRegularOfDegree.indepNum_mul_le_hoffman`, `IsRegularOfDegree.sub_leastAdjEigenvalue_pos`, `IsRegularOfDegree.card_indep_le_hoffman`, `IsRegularOfDegree.hoffman_indepNum_le`, `IsRegularOfDegree.hoffman_indepNum_le_of_ne_bot`, `coe_mu_eq_k_add_srgEigPos_mul_srgEigNeg`, `coe_ell_eq_k_add_srgEigPos_add_srgEigNeg_add_mul`, `IsSRGWith.param_recovery_of_eigs`, `hoffman_tight_completeGraph_fin_three`, `srg_param_recovery_cycleGraph_five`

**Literature-linked results**

- *theorem, close match* — Hoffman's ratio bound on independence numbers of regular graphs, tightness characterizations, and strongly regular spectral parameter identities. (11 declarations; Haemers 1995; Bilu 2005)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Bilu 2005](https://doi.org/10.1016/j.jctb.2005.10.002), *Tales of Hoffman: Three extensions of Hoffman's bound on the graph chromatic number*


### Hofmeister's Quadratic-Mean Degree Bound and Equality Characterization

`PaperLib.Combinatorics.SpectralGraph.Hofmeister` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/Hofmeister.lean) · 47 public theorems · 4 definitions · 800 lines

Flags: 1 formalization caveat

Formalizes Hofmeister's (1988) quadratic-mean degree lower bound on the adjacency spectral radius of a finite simple graph, `√((∑ v, d(v) ^ 2) / |V|) ≤ G.adjSpectralRadius` (equivalently `((1 / |V|) * ∑ v, d(v) ^ 2) ^ (1 / 2) ≤ G.adjSpectralRadius`), and the Hofmeister / Yu–Lu–Tian (2004) characterization of equality for connected finite simple graphs: equality holds if and only if `G` is regular or semi-regular bipartite.

**Main declarations**

- **Semi-regular bipartite graphs**: `SimpleGraph.IsSemiRegularBipartiteWith`, `SimpleGraph.IsSemiRegularBipartite`, `SimpleGraph.IsSemiRegularBipartiteWith.symm`, `SimpleGraph.IsSemiRegularBipartiteWith.isBipartite`, `SimpleGraph.IsSemiRegularBipartiteWith.sum_sq_degree_eq`, `SimpleGraph.IsSemiRegularBipartiteWith.quadMeanDegree_eq`, `SimpleGraph.IsSemiRegularBipartiteWith.adjSpectralRadius_eq`, `SimpleGraph.IsSemiRegularBipartite.adjSpectralRadius_eq_quadMeanDegree`.
- **Degree vector & quadratic-mean degree**: `SimpleGraph.degreeVec`, `SimpleGraph.adjMatrix_mulVec_one`, `SimpleGraph.dotProduct_degreeVec_self`, `SimpleGraph.quadMeanDegree`, `SimpleGraph.quadMeanDegree_eq_rpow_one_div_card_mul_sum_sq_degree`, `SimpleGraph.IsRegularOfDegree.quadMeanDegree_eq`, `SimpleGraph.IsRegularOfDegree.adjSpectralRadius_eq`.
- **Rayleigh polarization & Hofmeister's bound**: `SimpleGraph.dotProduct_adjMatrix_mulVec_self_le_adjSpectralRadius_sq`, `SimpleGraph.dotProduct_adjMatrix_mulVec_self_eq_adjSpectralRadius_sq_iff`, `SimpleGraph.adjMatrix_mulVec_add_eq_of_dotProduct_sq`, `SimpleGraph.adjMatrix_mulVec_sub_eq_of_dotProduct_sq`, `SimpleGraph.sum_sq_degree_le_card_mul_adjSpectralRadius_sq`, `SimpleGraph.quadMeanDegree_le_adjSpectralRadius`, `SimpleGraph.rpow_one_div_card_mul_sum_sq_degree_le_adjSpectralRadius`.
- **Equality characterization & `[Nontrivial]` witnesses**: `SimpleGraph.IsRegular.adjSpectralRadius_eq_quadMeanDegree`, `SimpleGraph.adjSpectralRadius_eq_quadMeanDegree_of_isRegular_or_isSemiRegularBipartite`, `SimpleGraph.adjSpectralRadius_eq_quadMeanDegree_iff`, `SimpleGraph.adjSpectralRadius_eq_rpow_one_div_card_mul_sum_sq_degree_iff`, `SimpleGraph.Connected.adjSpectralRadius_eq_quadMeanDegree_iff`, `SimpleGraph.Connected.adjSpectralRadius_eq_rpow_one_div_card_mul_sum_sq_degree_iff`, `SimpleGraph.pathGraph_three_isSemiRegularBipartite`, `SimpleGraph.pathGraph_three_not_isRegular`, `SimpleGraph.completeGraph_fin_three_isRegular`, `SimpleGraph.completeGraph_fin_three_not_isSemiRegularBipartite`, `SimpleGraph.pathGraph_four_quadMeanDegree_lt_adjSpectralRadius`.

**Literature-linked results**

- *theorem, close match* — Hofmeister's quadratic-mean degree lower bound on the adjacency spectral radius together with connected regular and semiregular bipartite equality characterizations. (47 declarations; Hofmeister 1988; Yu, Lu & Tian 2004; Das & Kumar 2004)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Hofmeister 1988](https://doi.org/10.1002/mana.19881390105), *Spectral Radius and Degree Sequence*; [Yu, Lu & Tian 2004](https://doi.org/10.1016/j.laa.2004.01.020), *On the spectral radius of graphs*; [Das & Kumar 2004](https://doi.org/10.1016/j.disc.2003.08.005), *Some new bounds on the spectral radius of graphs*


### Neumann DCT-II Laplacian Spectrum of Path Graphs and Discrete Hypercubes

`PaperLib.Combinatorics.SpectralGraph.HypercubeLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HypercubeLaplacian.lean) · 25 public theorems · 6 definitions · 770 lines

This module constructs the exact orthonormal Neumann discrete cosine transform (DCT-II) eigenbasis of the combinatorial graph Laplacian on the path graph $P_n$ (`SimpleGraph.pathGraph n`), extends it by coordinatewise tensor products to the $d$-fold Cartesian box power $P_n^{\Box d}$ (`SimpleGraph.boxPower d (SimpleGraph.pathGraph n)`), derives exact formulas for the algebraic connectivity of $P_n$, $P_n^{\Box d}$, and the discrete lattice hypercube $R^d_n \subseteq \mathbb{Z}^d$, and establishes the sharp upper bound $\pi^2 / n^2$ and scaling asymptotics $n^2 a(R^d_n) \to \pi^2$ as $n \to \infty$.

**Main declarations**

- **Path Laplacian eigenvalues**: `SimpleGraph.pathLaplacianEigenvalue`, `SimpleGraph.pathLaplacianEigenvalue_def`, `SimpleGraph.pathLaplacianEigenvalue_zero`, `SimpleGraph.pathLaplacianEigenvalue_nonneg`, `SimpleGraph.pathLaplacianEigenvalue_eq_two_sub_two_cos`, `SimpleGraph.pathLaplacianEigenvalue_mono`.
- **Neumann DCT-II eigenbasis and path algebraic connectivity**: `SimpleGraph.pathLaplacianBasis`, `SimpleGraph.pathLaplacianBasis_apply`, `SimpleGraph.pathLaplacianBasis_def`, `SimpleGraph.pathLaplacianBasis_zero_const`, `SimpleGraph.lapMatrix_mulVec_pathLaplacianBasis`, `SimpleGraph.algebraicConnectivity_pathGraph`, `SimpleGraph.algebraicConnectivity_pathGraph_eq_two_sub_two_cos`, `SimpleGraph.algebraicConnectivity_pathGraph_two`.
- **Box-power product eigenbasis and hypercube algebraic connectivity**: `SimpleGraph.boxPowerPathLaplacianBasis`, `SimpleGraph.boxPowerPathLaplacianBasis_apply`, `SimpleGraph.boxPowerPathLaplacianBasis_def`, `SimpleGraph.boxPowerPathLaplacianBasis_zero_const`, `SimpleGraph.lapMatrix_mulVec_boxPowerPathLaplacianBasis`, `SimpleGraph.algebraicConnectivity_boxPower_pathGraph`, `SimpleGraph.algebraicConnectivity_boxPower_pathGraph_eq_two_sub_two_cos`, `SimpleGraph.algebraicConnectivity_boxPower_pathGraph_zero_dim`, `SimpleGraph.algebraicConnectivity_induce_latticeHypercubeSet`, `SimpleGraph.algebraicConnectivity_induce_latticeHypercubeSet_eq_two_sub_two_cos`.
- **Sharp upper bound and $n \to \infty$ asymptotics**: `SimpleGraph.algebraicConnectivity_boxPower_pathGraph_le`, `SimpleGraph.algebraicConnectivity_induce_latticeHypercubeSet_le`, `SimpleGraph.tendsto_algebraicConnectivity_boxPower_pathGraph_mul_sq`, `SimpleGraph.tendsto_algebraicConnectivity_induce_latticeHypercubeSet_mul_sq`.

**Literature-linked results**

- *theorem, close match* — Orthonormality and completeness of the Neumann DCT-II eigenbasis for path graphs and discrete hypercubes alongside exact Laplacian eigenvalue multiplicities. (25 declarations; Chung 1997; Ipsen & Jessup 1990; Balasubramanian 2023)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Ipsen & Jessup 1990](https://doi.org/10.1137/0911013), *Solving the Symmetric Tridiagonal Eigenvalue Problem on the Hypercube*; [Balasubramanian 2023](https://doi.org/10.3390/sym15020557), *Topological Indices, Graph Spectra, Entropies, Laplacians, and Matching Polynomials of n-Dimensional Hypercubes*


### Continuous-Time Quantum Walks and Perfect State Transfer on Hypercube Graphs

`PaperLib.Combinatorics.SpectralGraph.HypercubeStateTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/HypercubeStateTransfer.lean) · 9 public theorems · 2 definitions · 213 lines

This module computes the exact transition matrix entries of the continuous-time quantum walk on the $n$-dimensional hypercube graph `SimpleGraph.hypercubeGraph n` ($Q_n$) and establishes antipodal perfect state transfer (PST) at time $\pi / 2$ for all $n \ge 1$ as well as global graph periodicity at period $\pi$ for all $n \ge 0$.

**Main declarations**

- `SimpleGraph.hypercubeGraphOneIsoPathGraphTwo`, `SimpleGraph.hypercubeGraphOneIsoPathGraphTwo_apply`, `SimpleGraph.hypercubeGraphOneIsoPathGraphTwo_symm_apply`: canonical graph isomorphism `hypercubeGraph 1 ≃g pathGraph 2`.
- `SimpleGraph.hypercubeGraph_zero_quantumWalk_apply`, `SimpleGraph.hypercubeGraph_quantumWalk_apply`: closed-form transition amplitudes of the continuous-time quantum walk on `hypercubeGraph n`.
- `SimpleGraph.hypercubeGraph_hasPerfectStateTransferAt_half_pi`, `SimpleGraph.hypercubeGraph_hasPerfectStateTransfer`: antipodal PST on `hypercubeGraph n` at time `Real.pi / 2` for `1 ≤ n`.
- `SimpleGraph.hypercubeGraph_isPeriodicAt_pi`, `SimpleGraph.hypercubeGraph_isPeriodicGraph`: vertex and graph periodicity of `hypercubeGraph n` with period `Real.pi` for all `n : ℕ`.
- `SimpleGraph.hypercubeGraph_pst_witness_three`: concrete witness of antipodal PST at `Real.pi / 2` and graph periodicity on `hypercubeGraph 3`.

**Literature-linked results**

- *theorem, close match* — Exact closed-form transition amplitudes for continuous-time quantum walks on hypercubes and proof of antipodal perfect state transfer at half-integer times. (9 declarations; Christandl, Datta, Ekert & Landahl 2004; Godsil 2011; Yung & Bose 2005)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Christandl, Datta, Ekert & Landahl 2004](https://doi.org/10.1103/physrevlett.92.187902), *Perfect State Transfer in Quantum Spin Networks*; [Godsil 2011](https://doi.org/10.1016/j.disc.2011.06.032), *State transfer on graphs*; [Yung & Bose 2005](https://doi.org/10.1103/physreva.71.032310), *Perfect state transfer, effective gates, and entanglement generation in engineered bosonic and fermionic networks*


### The Ihara–Bass Determinant Formula and Spectral Containment

`PaperLib.Combinatorics.SpectralGraph.IharaBass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/IharaBass.lean) · 45 public theorems · 8 definitions · 622 lines

Develops the Hashimoto non-backtracking matrix `SimpleGraph.nonBacktrackingMatrix` (`B`), Bass companion matrix `SimpleGraph.bassMatrix` (`B^*`), dart reversal matrix `SimpleGraph.dartRevMatrix` (`J`), and incidence matrices `SimpleGraph.dartSrcIncidence` (`S`) and `SimpleGraph.dartTgtIncidence` (`T`) on finite simple graphs `G : SimpleGraph V`. Proves `B = Tᵀ * S - J`, `(X • 1 + J.map C).det = (X^2 - 1)^|E|`, `SimpleGraph.charpoly_bassMatrix_eq_det_quadratic`, Bass's formula `(X^2 - 1)^|V| * B.charpoly = (X^2 - 1)^|E| * (B^*).charpoly`, spectral containment for `μ ≠ ±1`, and witnesses on `K₃`, `C₄`, and `K₂`. Blueprint:.

**Public declarations** (extracted from source; the module docstring lists none)

`nonBacktrackingMatrix`, `nonBacktrackingMatrix_def`, `nonBacktrackingMatrix_apply`, `dartRevMatrix`, `dartRevMatrix_def`, `dartRevMatrix_apply`, `transpose_dartRevMatrix`, `isSymm_dartRevMatrix`, `dartSrcIncidence`, `dartSrcIncidence_def`, `dartSrcIncidence_apply`, `dartTgtIncidence`, `dartTgtIncidence_def`, `dartTgtIncidence_apply`, `bassMatrix`, `bassMatrix_def`, `bassMatrix_toBlocks₁₁`, `bassMatrix_toBlocks₁₂`, `bassMatrix_toBlocks₂₁`, `bassMatrix_toBlocks₂₂`, `bassMatrix_apply_inl_inl`, `bassMatrix_apply_inl_inr`, `bassMatrix_apply_inr_inl`, `bassMatrix_apply_inr_inr`, `dartRevMatrix_sq`, `dartSrcIncidence_mul_transpose`, `dartSrcIncidence_mul_dartRevMatrix`, `dartTgtIncidence_mul_dartRevMatrix`, `dartTgtIncidence_mul_transpose`, `dartSrcIncidence_mul_transpose_dartTgtIncidence`, `nonBacktrackingMatrix_eq_transpose_mul_sub_dartRevMatrix`, `det_X_smul_add_dartRevMatrix`, `det_X_smul_sub_dartRevMatrix`, `charpoly_dartRevMatrix`, `charpoly_bassMatrix_eq_det_quadratic`, `charpoly_nonBacktrackingMatrix_eq`, `charpoly_nonBacktrackingMatrix_eq_charpoly_bassMatrix_of_card_eq`, `isRoot_charpoly_nonBacktrackingMatrix_iff_isRoot_charpoly_bassMatrix`, `isRoot_charpoly_bassMatrix_of_isRoot_charpoly_nonBacktrackingMatrix`, `mem_spectrum_bassMatrix_of_mem_spectrum_nonBacktrackingMatrix` …

**Literature-linked results**

- *theorem, close match* — Proof of the Ihara–Bass determinant formula relating the non-backtracking characteristic polynomial to adjacency and degree matrices, plus spectral containment properties. (45 declarations; Stark & Terras 1996; Foata & Zeilberger 1999; Bordenave, Lelarge & Massoulie 2015; Terras & Stark 2006)

**Sources**: [Terras 2010](https://doi.org/10.1017/cbo9780511760426), *Zeta Functions of Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Stark & Terras 1996](https://doi.org/10.1006/aima.1996.0050), *Zeta Functions of Finite Graphs and Coverings*; [Foata & Zeilberger 1999](https://doi.org/10.1090/s0002-9947-99-02234-5), *A Combinatorial Proof of Bass's Evaluations of the Ihara-Selberg Zeta Function for Graphs*; [Bordenave, Lelarge & Massoulie 2015](https://doi.org/10.1109/focs.2015.86), *Non-backtracking Spectrum of Random Graphs: Community Detection and Non-regular Ramanujan Graphs*; [Terras & Stark 2006](https://doi.org/10.1016/j.aim.2006.03.002), *Zeta functions of finite graphs and coverings, III*


### Ihara–Selberg Zeta Function and Complex Euler Product

`PaperLib.Combinatorics.SpectralGraph.IharaZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/IharaZeta.lean) · 18 public theorems · 6 definitions · 1,471 lines

This module develops the formal power series and analytic Euler product theory of the Ihara–Selberg zeta function of a finite simple graph `G`, building on the Hashimoto non-backtracking matrix and prime reduced cycle classes in `PaperLib.Combinatorics.SpectralGraph.HashimotoMatrix`:

1. **Ihara–Selberg formal power series identities**: `SimpleGraph.iharaZetaSeries`, its determinant inverse identity `SimpleGraph.iharaZetaSeries_mul_det_one_sub_X_smul`, its exponential trace formula `SimpleGraph.iharaZetaSeries_eq_exp_trace`, and its logarithmic derivative identity `SimpleGraph.derivative_iharaZetaSeries_mul_det`.
2. **Complex Euler product convergence**: absolute summability `SimpleGraph.summable_norm_primeReducedCycleClass` and unconditional infinite product convergence `SimpleGraph.hasProd_one_sub_primeReducedCycleClass` and `SimpleGraph.hasProd_inv_one_sub_primeReducedCycleClass` in the disk `‖u‖ * Fintype.card G.Dart < 1`.
3. **Concrete witnesses on `K_2` and `K_3`**: explicit evaluations of prime reduced cycles, Hashimoto determinants, and Ihara zeta series on `(⊤ : SimpleGraph (Fin 2))` and `(⊤ : SimpleGraph (Fin 3))`.

**Main declarations**

- `SimpleGraph.iharaZetaCoeff`, `SimpleGraph.iharaZetaSeries`, `SimpleGraph.iharaZetaSeries_mul_det_one_sub_X_smul`, `SimpleGraph.iharaZetaSeries_eq_exp_trace`, `SimpleGraph.derivative_iharaZetaSeries_mul_det`: formal Ihara–Selberg power series and determinant/exponential identities.
- `SimpleGraph.summable_norm_primeReducedCycleClass`, `SimpleGraph.hasProd_one_sub_primeReducedCycleClass`, `SimpleGraph.hasProd_inv_one_sub_primeReducedCycleClass`: complex Euler product convergence.
- `SimpleGraph.isEmpty_primeReducedCycleClass_completeGraph_fin_two`, `SimpleGraph.iharaZetaSeries_completeGraph_fin_two`, `SimpleGraph.primeReducedCycleCount_completeGraph_fin_three`, `SimpleGraph.det_one_sub_smul_hashimotoMatrix_completeGraph_fin_three`, `SimpleGraph.coeff_iharaZetaSeries_completeGraph_fin_three`: explicit witnesses on `K_2` and `K_3`.

**Literature-linked results**

- *theorem, close match* — Analytic convergence, formal logarithmic-derivative identities, and determinant rationality of the Ihara–Selberg zeta function via Bass's formula. (18 declarations; Stark & Terras 1996; Stark & Terras 2000; Terras & Stark 2006; Foata & Zeilberger 1999)

**Sources**: [Terras 2010](https://doi.org/10.1017/cbo9780511760426), *Zeta Functions of Graphs*; [Nica 2018](https://doi.org/10.4171/188), *A Brief Introduction to Spectral Graph Theory*; [Stark & Terras 1996](https://doi.org/10.1006/aima.1996.0050), *Zeta Functions of Finite Graphs and Coverings*; [Stark & Terras 2000](https://doi.org/10.1006/aima.2000.1917), *Zeta Functions of Finite Graphs and Coverings, Part II*; [Terras & Stark 2006](https://doi.org/10.1016/j.aim.2006.03.002), *Zeta functions of finite graphs and coverings, III*; [Foata & Zeilberger 1999](https://doi.org/10.1090/s0002-9947-99-02234-5), *A Combinatorial Proof of Bass's Evaluations of the Ihara-Selberg Zeta Function for Graphs*


### Spectral Lower Bounds for Improper Graph Colorings

`PaperLib.Combinatorics.SpectralGraph.ImproperBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/ImproperBound.lean) · 17 public theorems · 3 definitions · 799 lines

This module develops spectral lower bounds for the $d$-improper chromatic number `SimpleGraph.improperChromaticNumber` ($\chi_d(G)$) of finite simple graphs, together with normalized Laplacian spectral infrastructure and complete-graph eigenvalues:

1. **Optimal `d`-improper coloring extraction**: finiteness (`improperChromaticNumber_le_card`, `improperChromaticNumber_ne_top_of_fintype`), positivity on nonempty graphs (`improperChromaticNumber_pos_of_nonempty`), and extraction of a surjective optimal coloring `exists_isImproperColoring_fin_improperChromaticNumber`.
2. **Bilu's (2006) adjacency spectral bound**: proved under standard Lean axioms via Poincaré separation (`Matrix.Interlaces.conjTranspose_mul_mul`) on orthonormalized color-class restrictions of a principal adjacency eigenvector (`improperChromaticNumber_ge_adj_mul`, `improperChromaticNumber_ge_adj`).
3. **Ascending normalized Laplacian spectrum, Rayleigh bridge & complete-graph eigenvalues**: `SimpleGraph.normLapEigenvaluesInc` with `[0, 2]` enclosure, monotonicity, `normLapEigenvaluesInc_zero_eq_zero`, `one_lt_normLapEigenvaluesInc_last` for `G ≠ ⊥`, Rayleigh upper-bound equality (`normLapMatrix_mulVec_eq_smul_of_dotProduct`), the degree-square-root eigenvector bridge (`normLapMatrix_mulVec_sqrtDeg_eq_smul_iff`), and the sorted normalized Laplacian spectrum of complete graphs (`normLapEigenvaluesInc_top_zero`, `normLapEigenvaluesInc_top_of_pos`).

**Main declarations**

- `SimpleGraph.improperChromaticNumber_le_card`, `SimpleGraph.improperChromaticNumber_ne_top_of_fintype`, `SimpleGraph.improperChromaticNumber_pos_of_nonempty`, `SimpleGraph.exists_isImproperColoring_fin_improperChromaticNumber`.
- `SimpleGraph.improperChromaticNumber_ge_adj_mul`, `SimpleGraph.improperChromaticNumber_ge_adj`.
- `SimpleGraph.normLapEigenvaluesInc`, `SimpleGraph.normLapEigenvaluesInc_def`, `SimpleGraph.normLapEigenvaluesInc_apply`, `SimpleGraph.normLapEigenvaluesInc_nonneg`, `SimpleGraph.normLapEigenvaluesInc_le_two`, `SimpleGraph.normLapEigenvaluesInc_mono`, `SimpleGraph.normLapEigenvaluesInc_zero_eq_zero`, `SimpleGraph.one_lt_normLapEigenvaluesInc_last`, `SimpleGraph.normLapMatrix_mulVec_eq_smul_of_dotProduct`, `SimpleGraph.normLapMatrix_mulVec_sqrtDeg_eq_smul_iff`, `SimpleGraph.normLapEigenvaluesInc_top_zero`, `SimpleGraph.normLapEigenvaluesInc_top_of_pos`.

**Literature-linked results**

- *theorem, close match* — Bilu's adjacency spectral lower bound and normalized-Laplacian eigenvalue inequalities for d-improper graph colorings. (17 declarations; Bilu 2005; Chung 1997; Haemers 1995)

**Sources**: [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bilu 2005](https://doi.org/10.1016/j.jctb.2005.10.002), *Tales of Hoffman: Three extensions of Hoffman's bound on the graph chromatic number*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*


### Incidence Matrix Rank, Block Replication, and Normalized Laplacian Bipartite Symmetry

`PaperLib.Combinatorics.SpectralGraph.IncidenceRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/IncidenceRank.lean) · 86 public theorems · 5 definitions · 1,452 lines

Real rank and nullity formulas for oriented and unoriented graph incidence matrices, `k`-fold horizontal block replication, and normalized Laplacian spectral symmetry on bipartite graphs:

1. **Horizontal block replication (`Matrix.horizReplicate`)**: for `B : Matrix m n R` and finite nonempty `α` (e.g. `Fin k`, `0 < k`), `LinearMap.range B.horizReplicate.mulVecLin = LinearMap.range B.mulVecLin`, `B.horizReplicate.rank = B.rank`, and over a field `K`, `Module.finrank K (LinearMap.ker B.horizReplicate.mulVecLin) = |α| * |n| - B.rank`, with `k = 0` sharpness.
2. **Oriented incidence rank, nullity, and range**: `(G.lapMatrix ℝ).rank = |V| - c(G)` where `c(G) = Fintype.card G.ConnectedComponent`; active-arc restriction `Digraph.arcIncMatrix` and `SimpleGraph.orientedIncMatrix` / `blockIncidenceLinearMap` yield rank `|V| - c(G)` (`|V| - 1` when connected), nullity `|E| - (|V| - c(G))`, and connected range `{x : V → ℝ | ∑ v, x v = 0}`.
3. **Unoriented incidence rank, nullity, and signless Laplacian rank**: via `SimpleGraph.edgeIncMatrix`, `ker (G.incMatrix ℝ)ᵀ.mulVecLin = ker (G.edgeIncMatrix ℝ)ᵀ.mulVecLin` has dimension `b(G)` (bipartite connected components), giving `(G.incMatrix ℝ).rank = (G.edgeIncMatrix ℝ).rank = (G.signlessLapMatrix ℝ).rank = |V| - b(G)` and connected bipartite/non-bipartite dichotomies (`vecMul` injectivity, surjectivity, bipartite range `{x | ∑ v, (-1)^{c v} x v = 0}`).
4. **Normalized Laplacian bipartite spectral symmetry**: under `G.IsBipartite` and `∀ v, 0 < G.degree v`, `±1`-diagonal conjugation gives `D_± M(G) D_± = -M(G)` and `D_± ℒ(G) D_± = 2I - ℒ(G)`, hence `λ_{n-1-i}(ℒ) = 2 - λ_i(ℒ)` and multiplicity symmetry around `1`; for connected `G` (`2 ≤ |V|`), `λ₀(ℒ) = 2 ↔ G.IsBipartite` and `2` has multiplicity `1` if `G.IsBipartite` else `0`.
5. **Witnesses**: `K₂`, `K₃`, `C₄ = cycleGraph 4`, `k = 2` vs `k = 0` replication, and isolated-vertex sharpness (`K₁`, `K₂ ⊔ K₁`).

**Main declarations**

- `Matrix.horizReplicate` (`_def`, `_apply`, `_mulVec`), `Matrix.range_mulVecLin_horizReplicate`, `Matrix.rank_horizReplicate`, `Matrix.finrank_ker_mulVecLin_horizReplicate`, `Matrix.rank_of_prod_fin`, `Matrix.finrank_ker_mulVecLin_of_prod_fin`, `Matrix.rank_horizReplicate_of_isEmpty`.
- `Digraph.arcIncMatrix` (`_def`, `_apply`), `Digraph.IsOrientationOf.rank_incMatrix`, `Digraph.IsOrientationOf.rank_arcIncMatrix`, `Digraph.IsOrientationOf.finrank_ker_arcIncMatrix_mulVecLin`, `Digraph.IsOrientationOf.mem_range_arcIncMatrix_mulVecLin_iff_of_connected`.
- `SimpleGraph.orientedIncMatrix` (`_def`, `_apply`, `_mulVec_eq_blockIncidence`), `SimpleGraph.IsGraphOrientation.orientedIncMatrix_mul_transpose_eq_lapMatrix`, `SimpleGraph.IsGraphOrientation.rank_orientedIncMatrix`, `SimpleGraph.IsGraphOrientation.finrank_range_blockIncidenceLinearMap`, `SimpleGraph.IsGraphOrientation.finrank_ker_blockIncidenceLinearMap`, `SimpleGraph.IsGraphOrientation.mem_range_blockIncidenceLinearMap_iff_of_connected`, `SimpleGraph.IsGraphOrientation.finrank_ker_blockIncidenceTransposeLinearMap`, `SimpleGraph.rank_lapMatrix_real`, `SimpleGraph.Connected.rank_lapMatrix_real`.
- `SimpleGraph.edgeIncMatrix_mul_transpose_eq_signlessLapMatrix` (extending `SimpleGraph.edgeIncMatrix` from `PaperLib.InformationTheory.Coding.GraphIncidence`), `SimpleGraph.finrank_ker_incMatrix_transpose_mulVecLin`, `SimpleGraph.rank_incMatrix_real`, `SimpleGraph.rank_edgeIncMatrix_real`, `SimpleGraph.rank_signlessLapMatrix_real`, `SimpleGraph.Connected.vecMul_incMatrix_injective_iff`, `SimpleGraph.Connected.vecMul_edgeIncMatrix_injective_iff`, `SimpleGraph.Connected.rank_edgeIncMatrix_real_of_isBipartite`, `SimpleGraph.Connected.rank_edgeIncMatrix_real_of_not_isBipartite`, `SimpleGraph.Connected.mem_range_edgeIncMatrix_mulVecLin_iff_of_isBipartite`.
- `SimpleGraph.IsBipartite.diagonal_conj_normSymmAdjMatrix`, `SimpleGraph.IsBipartite.diagonal_conj_normLapMatrix`, `SimpleGraph.IsBipartite.normAdjEigenvalue_rev`, `SimpleGraph.IsBipartite.eigenvalues₀_normLapMatrix_rev`, `SimpleGraph.IsBipartite.card_filter_eigenvalues₀_normLapMatrix_eq`, `SimpleGraph.card_filter_eigenvalues₀_normLapMatrix_eq_zero`, `SimpleGraph.eigenvalues₀_normLapMatrix_last_eq_zero`, `SimpleGraph.Connected.eigenvalues₀_normLapMatrix_zero_eq_two_iff_isBipartite`, `SimpleGraph.Connected.eigenvalues₀_normLapMatrix_symm_iff_isBipartite`, `SimpleGraph.Connected.card_filter_eigenvalues₀_normLapMatrix_eq_two_eq`, `SimpleGraph.incidenceRank_top_fin_two_witness`, `SimpleGraph.incidenceRank_top_fin_three_witness`, `SimpleGraph.incidenceRank_cycleGraph_four_witness`, `SimpleGraph.normLapMatrix_bipartite_symm_isolated_sharpness`.

**Literature-linked results**

- *theorem, close match* — Rank and nullity theorems for oriented and unoriented incidence matrices and signless Laplacians together with normalized Laplacian bipartite reflection symmetry. (86 declarations; Merris 1994; Chung 1997; Cvetkovic & Simic 2009; Bauer & Jost 2013)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Cvetkovic & Simic 2009](https://doi.org/10.2298/pim0999019c), *Towards a spectral theory of graphs based on the signless Laplacian, I*; [Bauer & Jost 2013](https://doi.org/10.4310/cag.2013.v21.n4.a2), *Bipartite and neighborhood graphs and the spectrum of the normalized graph Laplace operator*


### Induced Subgraph Cauchy Interlacing and Rayleigh Adjacency Eigenvalue Bounds

`PaperLib.Combinatorics.SpectralGraph.InducedInterlacing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/InducedInterlacing.lean) · 12 public theorems · 0 definitions · 351 lines

This module develops Cauchy eigenvalue interlacing for induced subgraphs, Courant--Fischer Rayleigh subspace and orthogonal test-family lower bounds for real adjacency eigenvalues, and acyclic/tree spectral symmetry corollaries on top of `PaperLib.Combinatorics.SimpleGraph.Spectrum`, `PaperLib.Combinatorics.SpectralGraph.BipartiteSpectrum`, `TauCeti.Analysis.Matrix.Eigenvalues.Interlacing`, and `TauCeti.Analysis.InnerProductSpace.CourantFischer`, entirely under standard Lean axioms.

**Main declarations**

- **Forest and tree spectral symmetry**: `SimpleGraph.IsAcyclic.adjEigenvalues_rev`, `SimpleGraph.IsTree.adjEigenvalues_rev`.
- **Cauchy interlacing for induced subgraphs**: `SimpleGraph.adjMatrix_induce`, `SimpleGraph.Embedding.adjEigenvalues_le`, `SimpleGraph.Embedding.le_adjEigenvalues`, `SimpleGraph.adjEigenvalues_induce_le`, `SimpleGraph.adjEigenvalues_le_adjEigenvalues_induce`.
- **Courant--Fischer Rayleigh subspace lower bounds**: `SimpleGraph.le_adjEigenvalues_of_subspace`, `SimpleGraph.le_adjEigenvalues_of_orthogonal_rayleigh`.
- **Concrete non-vacuity and interlacing witnesses**: `SimpleGraph.adjEigenvalues_starGraph_zero_ge_sqrt`, `SimpleGraph.adjEigenvalues_starGraph_last_le_neg_sqrt`, `SimpleGraph.adjEigenvalues_induce_starGraph_le`.

**Literature-linked results**

- *theorem, close match* — Cauchy eigenvalue interlacing for adjacency matrices of induced subgraphs and Rayleigh quotient bounds for largest and smallest adjacency eigenvalues. (12 declarations; Haemers 1995; Nikiforov 2006)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*; [Nikiforov 2006](https://doi.org/10.1016/j.laa.2006.02.003), *Walks and the spectral radius of graphs*


### Integral Abelian Cayley Graphs (Bridges–Mena / Alperin–Peterson)

`PaperLib.Combinatorics.SpectralGraph.IntegralCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/IntegralCayley.lean) · 56 public theorems · 5 definitions · 1,198 lines

This module formalizes the Bridges–Mena and Alperin–Peterson characterization of integral Cayley graphs over finite abelian groups: for a finite additive abelian group `G` and a symmetric subset `S : Set G`, the undirected Cayley graph `SimpleGraph.addCayley S` has an integral adjacency spectrum if and only if `S` belongs to the Boolean subalgebra `AddCommGroup.subgroupBooleanAlgebra G` generated by the additive subgroups of `G`.

**Main declarations**

- **Residue sets and Alperin–Peterson cyclic classes**: `Nat.gcdResidues`, `Nat.gcdResidues_def`, `Nat.mem_gcdResidues`, `Nat.gcdResidues_eq_filter_Icc`, `Nat.gcdResidues_eq_image_mul_div`, `Nat.card_gcdResidues_one`, `AddCommGroup.sameCyclicSubgroup`, `AddCommGroup.sameCyclicSubgroup_equivalence`, `AddCommGroup.cyclicClass`, `AddCommGroup.mem_cyclicClass_iff`, `AddCommGroup.mem_cyclicClass_iff_exists_mem_filter_coprime`, `AddCommGroup.mem_cyclicClass_iff_exists_mem_gcdResidues`, `AddCommGroup.card_toFinset_cyclicClass`, `AddCommGroup.subgroupBooleanAlgebra`, `AddCommGroup.cyclicClass_mem_subgroupBooleanAlgebra`, `AddCommGroup.isAtom_subgroupBooleanAlgebra_iff`, `AddCommGroup.mem_subgroupBooleanAlgebra_iff_forall_cyclicClass_subset`, `AddCommGroup.mem_subgroupBooleanAlgebra_iff_exists_finset_biUnion_cyclicClass`.
- **Complex Fourier diagonalization of abelian Cayley adjacency matrices**: `SimpleGraph.addCayleyAdjCharEig`, `SimpleGraph.addCayleyAdjCharEig_def`, `SimpleGraph.addCayleyAdjCharEig_eq_sum_re`, `SimpleGraph.addCayley_adjMatrix_mulVec_addChar`, `SimpleGraph.addCayleyAdjCharEig_mem_roots_charpoly`, `SimpleGraph.exists_addChar_adjEigenvalues_eq`, `SimpleGraph.isIntegral_addCayley_iff_forall_addCayleyAdjCharEig`, `SimpleGraph.isIntegral_addCayley_iff_forall_addChar`.
- **Sufficiency via Ramanujan sums**: `AddChar.sum_cyclicClass_eq_ramanujanSum_of_eq`, `AddChar.sum_cyclicClass_eq_ramanujanSum`, `SimpleGraph.isIntegral_addCayley_of_mem_subgroupBooleanAlgebra`.
- **Necessity via cyclotomic Galois theory and Bridges–Mena / Alperin–Peterson characterization**: `SimpleGraph.mem_subgroupBooleanAlgebra_of_isIntegral_addCayley`, `SimpleGraph.isIntegral_addCayley_iff_mem_subgroupBooleanAlgebra`.
- **Concrete witnesses**: `SimpleGraph.isIntegral_addCayley_zmod_four`, `SimpleGraph.isIntegral_addCayley_zmod_six`, `SimpleGraph.not_isIntegral_addCayley_zmod_five`.

**Literature-linked results**

- *theorem, close match* — Bridges–Mena and Alperin–Peterson characterization showing finite abelian Cayley graphs have all-integer eigenvalues iff their connection set belongs to the Boolean atom algebra. (56 declarations; Bridges & Mena 1982; Klotz & Sander 2010; Alperin & Peterson 2012; Klotz & Sander 2007)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Bridges & Mena 1982](https://doi.org/10.1016/0097-3165(82)90026-7), *Rational G-matrices with rational eigenvalues*; [Klotz & Sander 2010](https://doi.org/10.37236/353), *Integral Cayley Graphs over Abelian Groups*; [Alperin & Peterson 2012](https://doi.org/10.37236/2053), *Integral Sets and Cayley Graphs of Finite Groups*; [Klotz & Sander 2007](https://doi.org/10.37236/963), *Some Properties of Unitary Cayley Graphs*


### Rank-One Decomposition and Marcus–Spielman–Srivastava Bipartite Signing

`PaperLib.Combinatorics.SpectralGraph.InterlacingSigning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/InterlacingSigning.lean) · 12 public theorems · 2 definitions · 444 lines

This module combines the interlacing-family min-max selection theorem and the Godsil–Gutman expected characteristic polynomial identity to prove Marcus–Spielman–Srivastava's one-sided Ramanujan signing bound and bipartite good-signing theorem under standard Lean axioms, together with concrete non-degenerate witnesses on `K_{3,3}` and a non-bipartite spectral contrast on `K₃`.

**Main declarations**

- `SimpleGraph.exists_rankOneVec_binaryMixedCharpoly_eq_matchingPoly`.
- `SimpleGraph.exists_maxEigenvalue_signingAdjMatrix_le_matchingPoly_root`, `SimpleGraph.exists_maxEigenvalue_signingAdjMatrix_lt_two_mul_sqrt`, `SimpleGraph.exists_maxEigenvalue_signingAdjMatrix_le_two_mul_sqrt`, `SimpleGraph.IsBipartite.exists_signedSpectralRadius_lt_two_mul_sqrt`, `SimpleGraph.IsBipartite.exists_signedSpectralRadius_le_two_mul_sqrt`, `SimpleGraph.IsBipartite.exists_isGoodSigning`, `SimpleGraph.IsBipartite.exists_isGoodSigning_of_isRegularOfDegree`.
- `SimpleGraph.exists_isGoodSigning_completeBipartiteGraph_fin_three`, `SimpleGraph.maxEigenvalue_signingAdjMatrix_negOne_completeGraph_fin_three`, `SimpleGraph.minEigenvalue_signingAdjMatrix_negOne_completeGraph_fin_three`, `SimpleGraph.signedSpectralRadius_negOne_completeGraph_fin_three`.

**Literature-linked results**

- *theorem, close match* — Rank-one decomposition interlacing and Marcus–Spielman–Srivastava existence theorems for bipartite Ramanujan and good edge signings. (12 declarations; Marcus, Spielman & Srivastava 2015; Bilu & Linial 2006)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Marcus, Spielman & Srivastava 2015](https://doi.org/10.4007/annals.2015.182.1.8), *Interlacing families II: Mixed characteristic polynomials and the Kadison--Singer problem*; [Bilu & Linial 2006](https://doi.org/10.1007/s00493-006-0029-7), *Lifts, Discrepancy and Nearly Optimal Spectral Gap*


### Spectra and Energy of Line Graphs and Iterated Line Graphs

`PaperLib.Combinatorics.SpectralGraph.IteratedLineGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/IteratedLineGraph.lean) · 28 public theorems · 7 definitions · 969 lines

This module develops the spectral theory of line graphs `SimpleGraph.lineGraph` and iterated line graphs `SimpleGraph.iteratedLineGraph` of simple graphs (Sachs 1967; Cvetković–Doob–Sachs 1980; Ramane–Walikar 2004):

1. **Decidability, edge Gram identity, and degrees**: decidability of adjacency in `G.lineGraph` from `[DecidableEq V]`, the edge Gram identity `(G.vertexEdgeIncMatrix R)ᵀ * G.vertexEdgeIncMatrix R = G.lineGraph.adjMatrix R + 2 • 1` over arbitrary semirings, the edge degree formula `G.degree u + G.degree w - 2`, and `(2 * r - 2)`-regularity and edge count `G.edgeFinset.card * (r - 1)` for `r`-regular graphs.
2. **Sachs' theorem, minimum eigenvalue `-2`, and single-step line graph energy**: universal lower bound `-2 ≤ G.lineGraph.adjEigenvalues i` for arbitrary finite simple graphs, Sachs' polynomial identity `(X + 2) ^ |V| * χ(L(G); X) = (X + 2) ^ |E(G)| * χ(G; X + 2 - r)` for all `r : ℕ`, the cancelled and real-factored forms for `2 ≤ r`, the energy formula `G.lineGraph.energy = 2 * |V| * (r - 2)` when `2 ≤ r` and `2 - r ≤ G.adjEigenvalues i`, and cospectrality equivalence across `G ↦ G.lineGraph` for `r`-regular graphs of equal order.
3. **Iterated line graphs and the Ramane–Walikar theorem**: `SimpleGraph.IteratedLineVerts`, `SimpleGraph.iteratedLineGraph`, `SimpleGraph.iteratedLineDegree`, canonical graph isomorphisms, preservation of regularity, vertex counts, and cospectrality/non-cospectrality for all `k : ℕ`, spectral and energy invariance for `2`-regular graphs, and the Ramane–Walikar theorem that `(G₁.iteratedLineGraph k).energy = (G₂.iteratedLineGraph k).energy` for all `2 ≤ k` whenever `G₁` and `G₂` are `r`-regular (`3 ≤ r`) on the same number of vertices.
4. **Concrete witnesses**: `L(K₃)` has energy `4`, `L(K₄)` has energy `8` via the single-step formula, and `L(K₃,₃)` has characteristic polynomial `(X + 2) ^ 4 * (X - 1) ^ 4 * (X - 4)` and energy `16 ≠ 12`, demonstrating sharpness of the `2 - r ≤ λ_i(G)` threshold at `k = 1`.

**Main declarations**

- **Line graph Gram identity & combinatorics**: `SimpleGraph.instDecidableRelLineGraphAdj`, `SimpleGraph.vertexEdgeIncMatrix_transpose_mul`, `SimpleGraph.degree_lineGraph`, `SimpleGraph.IsRegularOfDegree.lineGraph`, `SimpleGraph.card_edgeFinset_lineGraph_of_isRegularOfDegree`.
- **Sachs' theorem, `-2` bound & single-step energy**: `SimpleGraph.neg_two_le_adjEigenvalues_lineGraph`, `SimpleGraph.IsRegularOfDegree.X_add_two_pow_mul_charpoly_lineGraph`, `SimpleGraph.IsRegularOfDegree.charpoly_lineGraph_of_two_le`, `SimpleGraph.IsRegularOfDegree.charpoly_lineGraph_real`, `SimpleGraph.IsRegularOfDegree.energy_lineGraph_of_two_sub_le`, `SimpleGraph.not_exists_nonCospectral_of_isRegularOfDegree_le_one`, `SimpleGraph.areCospectral_lineGraph_iff_of_isRegularOfDegree`.
- **Iterated line graphs & Ramane–Walikar theorem**: `SimpleGraph.IteratedLineVerts`, `SimpleGraph.iteratedLineGraph`, `SimpleGraph.iteratedLineGraphZeroIso`, `SimpleGraph.iteratedLineGraphSuccIso`, `SimpleGraph.Iso.iteratedLineGraph`, `SimpleGraph.iteratedLineDegree`, `SimpleGraph.IsRegularOfDegree.iteratedLineGraph`, `SimpleGraph.card_iteratedLineVerts_eq_of_isRegularOfDegree`, `SimpleGraph.areCospectral_iteratedLineGraph_iff_of_isRegularOfDegree`, `SimpleGraph.not_areCospectral_iteratedLineGraph_of_isRegularOfDegree`, `SimpleGraph.isEmpty_iso_iteratedLineGraph_of_isRegularOfDegree`, `SimpleGraph.charpoly_iteratedLineGraph_of_isRegularOfDegree_two`, `SimpleGraph.energy_iteratedLineGraph_of_isRegularOfDegree_two`, `SimpleGraph.energy_iteratedLineGraph_of_three_le_of_two_le`, `SimpleGraph.energy_iteratedLineGraph_eq_of_isRegularOfDegree`.
- **Concrete witnesses**: `SimpleGraph.energy_lineGraph_completeGraph_fin_three`, `SimpleGraph.energy_lineGraph_completeGraph_fin_four`, `SimpleGraph.charpoly_lineGraph_completeBipartiteGraph_three_three`, `SimpleGraph.energy_lineGraph_completeBipartiteGraph_three_three`.

**Literature-linked results**

- *theorem, close match* — Sachs's characteristic polynomial formula for regular line graphs and Ramane–Walikar theorems generating infinite families of equienergetic non-cospectral iterated line graphs. (28 declarations; Ramane, Walikar, Rao et al. 2005; Doob 1973; Gutman & Sciriha 2001)

**Sources**: [Beineke & Bagga 2021](https://doi.org/10.1007/978-3-030-81386-4), *Line Graphs and Line Digraphs*; [Cvetkovic, Rowlinson & Simic 2004](https://doi.org/10.1017/cbo9780511751752), *Spectral Generalizations of Line Graphs*; [Ramane, Walikar, Rao et al. 2005](https://doi.org/10.1016/j.aml.2004.04.012), *Spectra and energies of iterated line graphs of regular graphs*; [Harary & Nash-Williams 1965](https://doi.org/10.4153/cmb-1965-051-3), *On Eulerian and Hamiltonian Graphs and Line Graphs*; [Doob 1973](https://doi.org/10.1016/0095-8956(73)90030-0), *An interrelation between line graphs, eigenvalues, and matroids*; [Gutman & Sciriha 2001](https://doi.org/10.1016/s0012-365x(00)00187-4), *On the nullity of line graphs of trees*


### Adjacency Spectrum, Harmonic Eigenspaces, and Spectral Projections of Johnson Graphs

`PaperLib.Combinatorics.SpectralGraph.JohnsonSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/JohnsonSpectrum.lean) · 51 public theorems · 3 definitions · 981 lines

Adjacency spectrum, harmonic eigenspaces, exact multiplicities, and orthogonal spectral projections of `SimpleGraph.johnsonGraph V k` on a finite ground type `V`: regularity and strong regularity of `johnsonGraph V 2`, the eigenvalue and multiplicity sequences `johnsonEigenvalue` and `johnsonMultiplicity`, the Gram-inclusion identity `A + k I = W_{k - 1, k}ᵀ W_{k - 1, k}` and identification of `adjEuclideanEigenspace` / `spectralProj` with `Johnson.harmonicSubspace` / `Johnson.harmonicProj`, vertex-transitivity and closed-form projection diagonals, and concrete spectral and truncation-sharpness witnesses on `Fin 4`, `Fin 3`, and `Fin 2`.

**Main declarations**

- **Regularity & sequences**: `SimpleGraph.isRegularOfDegree_johnsonGraph`, `SimpleGraph.isSRGWith_johnsonGraph_two`, `SimpleGraph.johnsonEigenvalue`, `SimpleGraph.johnsonEigenvalue_eq_of_le`, `SimpleGraph.johnsonEigenvalue_zero`, `SimpleGraph.johnsonEigenvalue_zero_of_le`, `SimpleGraph.johnsonEigenvalue_self`, `SimpleGraph.johnsonEigenvalue_sub_succ`, `SimpleGraph.johnsonEigenvalue_succ_lt`, `SimpleGraph.johnsonEigenvalue_zero_sub`, `SimpleGraph.strictAntiOn_johnsonEigenvalue`, `SimpleGraph.johnsonEigenvalue_injective_of_le`, `SimpleGraph.johnsonMultiplicity`, `SimpleGraph.johnsonMultiplicity_zero`, `SimpleGraph.johnsonMultiplicity_succ`, `SimpleGraph.johnsonMultiplicity_pos`, `SimpleGraph.sum_johnsonMultiplicity`, `SimpleGraph.johnsonMultiplicity_cast_eq_div`.
- **Harmonic eigenspaces & spectrum**: `SimpleGraph.inclOpAdj_inclOp_sub_one_apply`, `SimpleGraph.toEuclideanLin_adjMatrix_johnsonGraph_add_smul_id`, `SimpleGraph.adjMatrix_johnsonGraph_mulVec_of_mem_harmonicSubspace`, `SimpleGraph.adjEuclideanEigenspace_johnsonGraph_eq_harmonicSubspace`, `SimpleGraph.toEuclideanLin_spectralProj_johnsonGraph_eq_harmonicProj`, `SimpleGraph.injective_inclOpAdj_of_two_mul_le`, `SimpleGraph.finrank_inclSubspace_eq_choose`, `SimpleGraph.finrank_harmonicSubspace_eq_johnsonMultiplicity`, `SimpleGraph.finrank_harmonicSubspace_pos`, `SimpleGraph.finrank_adjEuclideanEigenspace_johnsonGraph_eq`, `SimpleGraph.finrank_adjEuclideanEigenspace_johnsonGraph_pos`, `SimpleGraph.eigenvalueMultiplicity_johnsonGraph_eq`, `SimpleGraph.eigenvalueMultiplicity_johnsonGraph_pos`, `SimpleGraph.count_roots_charpoly_johnsonGraph_eq`, `SimpleGraph.adjEuclideanEigenspace_johnsonGraph_ne_bot_iff`, `SimpleGraph.mem_spectrumMultiset_johnsonGraph_iff`.
- **Projections & witnesses**: `SimpleGraph.exists_perm_johnsonGraphIso_apply`, `SimpleGraph.norm_sq_spectralProj_johnsonGraph_single`, `SimpleGraph.spectralProj_johnsonGraph_diag_eq_div`, `SimpleGraph.spectralProj_johnsonGraph_diag_eq_factorial`, `SimpleGraph.spectralProj_johnsonGraph_diag_eq_factorial_real`, `SimpleGraph.spectralProj_johnsonGraph_diag_pos`, `SimpleGraph.spectralProj_johnsonGraph_zero_apply`, `SimpleGraph.johnsonEigenvalue_four_two_zero`, `SimpleGraph.johnsonEigenvalue_four_two_one`, `SimpleGraph.johnsonEigenvalue_four_two_two`, `SimpleGraph.eigenvalueMultiplicity_johnsonGraph_fin_four_two`, `SimpleGraph.mem_spectrumMultiset_johnsonGraph_fin_four_two_iff`, `SimpleGraph.spectralProj_johnsonGraph_fin_four_two_diag`, `SimpleGraph.finrank_harmonicSubspace_fin_three_two_two`, `SimpleGraph.johnsonMultiplicity_three_two`, `SimpleGraph.johnsonEigenvalue_zero_sub_counterexample`, `SimpleGraph.sum_johnsonMultiplicity_counterexample`.

**Literature-linked results**

- *theorem, close match* — Exact adjacency eigenvalues, orthogonal harmonic decomposition, and multiplicity formulas for Johnson graphs via Krawtchouk and Eberlein polynomials. (51 declarations; Brouwer, Cioabă, Ihringer & McGinnis 2018; Jones 2005)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Brouwer, Cioabă, Ihringer & McGinnis 2018](https://doi.org/10.1016/j.jctb.2018.04.005), *The smallest eigenvalues of Hamming graphs, Johnson graphs and other distance-regular graphs with classical parameters*; [Jones 2005](https://doi.org/10.1016/j.ejc.2004.01.012), *Automorphisms and regular embeddings of merged Johnson graphs*


### Characteristic Polynomials of Complete Graph Joins and Rank-One Determinant Updates

`PaperLib.Combinatorics.SpectralGraph.JoinSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/JoinSpectrum.lean) · 19 public theorems · 0 definitions · 550 lines

This module proves the Cvetković–Rowlinson–Simić formula for the monic adjacency characteristic polynomial of the complete join `SimpleGraph.join` of two arbitrary finite simple graphs over any commutative ring `R`, together with its algebraic matrix-determinant foundations and concrete specializations.

**Main declarations**

- **Rank-one determinant updates (`Matrix`)**: `Matrix.det_add_vecMulVec_adjugate`, `Matrix.det_sub_vecMulVec_adjugate`, `Matrix.det_diagonal_add_vecMulVec_prod_erase`, `Matrix.det_diagonal_sub_vecMulVec`, `Matrix.det_fromBlocks_vecMulVec`, `Matrix.det_fromBlocks_neg_vecMulVec`.
- **Complement adjacency matrices and characteristic polynomials (`SimpleGraph`)**: `SimpleGraph.adjMatrix_compl`, `SimpleGraph.det_charmatrix_add_vecMulVec_one`, `SimpleGraph.charpoly_adjMatrix_compl_comp_neg_X_sub_one`.
- **Cvetković–Rowlinson–Simić join characteristic polynomial (`SimpleGraph`)**: `SimpleGraph.adjMatrix_join_eq_fromBlocks`, `SimpleGraph.charmatrix_adjMatrix_join`, `SimpleGraph.charpoly_adjMatrix_join`.
- **Elementary spectra, join specializations, and concrete witnesses (`SimpleGraph`)**: `SimpleGraph.charpoly_adjMatrix_bot`, `SimpleGraph.charpoly_adjMatrix_top`, `SimpleGraph.charpoly_adjMatrix_join_bot_left`, `SimpleGraph.charpoly_adjMatrix_join_top_left`, `SimpleGraph.charpoly_adjMatrix_join_bot_bot`, `SimpleGraph.charpoly_adjMatrix_join_bot_fin_two_bot_fin_one`, `SimpleGraph.charpoly_adjMatrix_join_top_fin_two_bot_fin_one`.

**Literature-linked results**

- *theorem, close match* — Cvetković–Rowlinson–Simić characteristic polynomial identity for joins of regular graphs via rank-one determinant updates. (19 declarations; Godsil & McKay 1978; Cvetkovic & Simic 2009)

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Godsil & McKay 1978](https://doi.org/10.1017/s0004972700007760), *A new graph product and its spectrum*; [Cvetkovic & Simic 2009](https://doi.org/10.2298/pim0999019c), *Towards a spectral theory of graphs based on the signless Laplacian, I*


### Generalized Laplacians, Combinatorial Cheeger Bounds, and Laplacian Gram Spectra

`PaperLib.Combinatorics.SpectralGraph.LaplacianCheeger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianCheeger.lean) · 30 public theorems · 3 definitions · 1,284 lines

This module develops three foundational pillars of Laplacian spectral graph theory on finite simple graphs `SimpleGraph V`, reusing `Matrix.IsSymm.minEigenvalue` (`PaperLib.NumericalAnalysis.FiniteElement.StiffnessMatrix.Basic`), `Matrix.perronVec` (`PaperLib.LinearAlgebra.Matrix.SymmetricPerron`), `SimpleGraph.algebraicConnectivity` (`PaperLib.Combinatorics.SpectralGraph.BoxProduct`), `SimpleGraph.edgeIsoperimetric` (`PaperLib.Combinatorics.Digraph.Isoperimetry`), and `Matrix.secondSmallestEigenvalue` (`PaperLib.LinearAlgebra.Matrix.ConsensusProjection`):

1. **Generalized graph Laplacians and Perron–Frobenius simplicity**: `SimpleGraph.IsGenLaplacian`, closure under diagonal shifts and positive scalar multiples, and the Biyikoglu–Leydold–Stadler Perron–Frobenius theorem establishing existence of a strictly positive $\ell^2$-unit eigenvector and simplicity of the smallest eigenvalue on any connected finite simple graph.
2. **Combinatorial Laplacian Cheeger inequality and connected bounds**: the two-sided discrete Cheeger inequality $i(G)^2 / (2 \Delta(G)) \le a(G) \le 2 i(G)$ (`G.edgeIsoperimetric`, `G.maxDegree`, `G.algebraicConnectivity`), together with the universal connected lower bounds $2 / |V| \le i(G)$ and $2 / |V|^3 < a(G)$ for $|V| \ge 2$.
3. **Invertible-factor Laplacian Gram spectra and diagonal scaling**: for any connected graph $G$ and invertible factorization $W Q = L(G)$, kernel simplicity $\ker(Q^\top Q) = \mathbb{R}\mathbf{1}$, positivity and variational zero-sum Rayleigh characterization of $\lambda_2(Q^\top Q)$, and the diagonal-scaled coercivity lower bound $c^2 a(G)^2 \le \lambda_2((\mathrm{diag}(w) L(G))^\top (\mathrm{diag}(w) L(G)))$.
4. **Concrete witnesses and sharpness**: a non-combinatorial generalized Laplacian on $K_2$ (`Fin 2`) with nonzero row sums and simple smallest eigenvalue $1$, disconnected failure of eigenspace simplicity on $\overline{K}_2$, and exact upper-Cheeger attainment on $K_2$.

**Main declarations**

- **Generalized graph Laplacians and Perron–Frobenius**: `SimpleGraph.IsGenLaplacian`, `SimpleGraph.isGenLaplacian_def`, `SimpleGraph.IsGenLaplacian.isSymm`, `SimpleGraph.IsGenLaplacian.isHermitian`, `SimpleGraph.IsGenLaplacian.eq_zero_of_not_adj`, `SimpleGraph.IsGenLaplacian.neg_of_adj`, `SimpleGraph.isGenLaplacian_lapMatrix`, `SimpleGraph.IsGenLaplacian.add_diagonal`, `SimpleGraph.IsGenLaplacian.smul`, `SimpleGraph.Connected.exists_pos_unit_eigenvector_minEigenvalue`, `SimpleGraph.Connected.finrank_eigenspace_minEigenvalue`.
- **Combinatorial Laplacian Cheeger bounds**: `SimpleGraph.algebraicConnectivity_le_two_mul_isoperimetric`, `SimpleGraph.edgeIsoperimetric_sq_le_two_mul_maxDeg_mul_algConn`, `SimpleGraph.edgeIsoperimetric_sq_div_two_mul_maxDegree_le_algebraicConnectivity`, `SimpleGraph.Connected.two_div_card_verts_le_edgeIsoperimetric`, `SimpleGraph.Connected.two_div_card_pow_three_lt_algebraicConnectivity`.
- **Invertible-factor Laplacian Gram spectra**: `SimpleGraph.transpose_mul_self_mulVec_const_of_mul_eq_lapMatrix`, `SimpleGraph.Connected.transpose_mul_self_mulVec_eq_zero_iff_of_mul_eq_lapMatrix`, `SimpleGraph.Connected.finrank_ker_transpose_mul_self_of_mul_eq_lapMatrix`, `SimpleGraph.Connected.secondSmallestEigenvalue_transpose_mul_self_pos`, `SimpleGraph.Connected.secondSmallestEigenvalue_transpose_mul_self_mul_le`, `SimpleGraph.Connected.isLeast_secondSmallestEigenvalue_transpose_mul_self`, `SimpleGraph.Connected.secondSmallestEigenvalue_transpose_mul_self_eq_sInf`, `SimpleGraph.mul_algebraicConnectivity_sq_le_diagonal_lapMatrix_gram`, `SimpleGraph.Connected.mul_algebraicConnectivity_sq_le_secondSmallestEigenvalue_diag_lapMatrix`.
- **Witnesses and sharpness**: `SimpleGraph.genLaplacianWitnessFinTwo`, `SimpleGraph.isGenLaplacian_genLaplacianWitnessFinTwo`, `SimpleGraph.genLaplacianWitnessFinTwo_mulVec_one_ne_zero`, `SimpleGraph.minEigenvalue_genLaplacianWitnessFinTwo`, `SimpleGraph.isGenLaplacian_bot_zero_and_finrank_eq_two`, `SimpleGraph.edgeIsoperimetric_and_cheeger_top_fin_two`.

**Literature-linked results**

- *theorem, close match* — Perron–Frobenius simplicity of the smallest eigenvalue of connected generalized Laplacians, combinatorial Cheeger bounds on algebraic connectivity, and Gram-factor coercivity. (30 declarations; Fiedler 1973; Mohar 1989; Alon & Milman 1985; Alon 1986)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Mohar 1989](https://doi.org/10.1016/0095-8956(89)90029-4), *Isoperimetric numbers of graphs*; [Chung 1997](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Alon & Milman 1985](https://doi.org/10.1016/0095-8956(85)90092-9), *λ1, Isoperimetric inequalities for graphs, and superconcentrators*; [Alon 1986](https://doi.org/10.1007/bf02579166), *Eigenvalues and expanders*


### Kirchhoff Spanning-Tree Bridge, Trace Formulas, and Complement Laplacian Spectra

`PaperLib.Combinatorics.SpectralGraph.LaplacianComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianComplement.lean) · 17 public theorems · 1 definitions · 701 lines

This module bridges Mathlib's combinatorial graph Laplacian `SimpleGraph.lapMatrix` with the weighted Laplacian `SimpleGraph.weightedLapMatrix` (`PaperLib.Combinatorics.MatrixTree.Laplacian`), Schur diagonal majorization and singular PSD adjugate cofactor products (`PaperLib.Analysis.Matrix.SchurMajorization`), and the ascending Laplacian spectrum `SimpleGraph.ascLapEigenvalue` (`PaperLib.Combinatorics.SpectralGraph.LaplacianRayleigh`), and derives the spectral theory of graph complements `Gᶜ`. All results are proved unconditionally under standard Lean axioms:

1. **Kirchhoff & trace bridge**: identifies `G.lapMatrix R` with `G.weightedLapMatrix (fun _ _ ↦ 1)` over any `[AddCommGroupWithOne R]`, evaluates diagonal entries (`PaperLib.SimpleGraph.lapMatrix_apply_same`), establishes ring-general trace and squared-trace degree formulas (`PaperLib.SimpleGraph.trace_lapMatrix`, `PaperLib.SimpleGraph.trace_lapMatrix_mul_self`, generalizing the real identities `trace_lapMatrix_eq_sum_degree` and `trace_lapMatrix_sq_eq_sum_degree_sq_add_degree` of `PaperLib.Combinatorics.SpectralGraph.LaplacianMoments` without duplicating them), proves Kirchhoff's unpinned cofactor and adjugate-trace spanning-tree formulas over `[CommRing R]`, proves Schur majorization of vertex degrees by `G.ascLapEigenvalue`, and derives Kirchhoff's spectral product/quotient formulas for `Fintype.card G.SpanningTree`.
2. **Complement Laplacian & spectrum (`Gᶜ`)**: proves `(⊤ : SimpleGraph V).lapMatrix R = |V| • 1 - 1 ⊗ 1`, establishes the complement eigenvalue pairing `Gᶜ.ascLapEigenvalue (k + 1) = |V| - G.ascLapEigenvalue (|V| - 1 - k)` via orthogonal eigenbasis decomposition on `(ℝ ∙ ones)ᗮ ⊕ ℝ ∙ ones`, and evaluates the ascending Laplacian spectra of `⊥` and `⊤`.
3. **Concrete `Fin 3` checks**: private non-vacuity checks for `⊤ : SimpleGraph (Fin 3)`, `pathGraph 3`, and `(pathGraph 3)ᶜ`.

**Main results**

- **Kirchhoff & trace bridge**: `PaperLib.SimpleGraph.lapMatrix_apply_same`, `PaperLib.SimpleGraph.lapMatrix_eq_weightedLapMatrix_one`, `PaperLib.SimpleGraph.trace_lapMatrix`, `PaperLib.SimpleGraph.trace_lapMatrix_mul_self`, `PaperLib.SimpleGraph.adjugate_lapMatrix_eq_card_spanningTree`, `PaperLib.SimpleGraph.trace_adjugate_lapMatrix_eq_card_mul_spanningTree`, `PaperLib.SimpleGraph.ascLapEigenvalue_eq_eigenvaluesInc`, `PaperLib.SimpleGraph.deg_majorizedBy_ascLapEigenvalue`, `PaperLib.SimpleGraph.deg_majorizedBy_ascLapEigenvalue_fin`, `PaperLib.SimpleGraph.sum_ascLapEigenvalue_eq_sum_degree`, `PaperLib.SimpleGraph.sum_sq_ascLapEigenvalue_eq_sum_degree_sq_add_degree`, `PaperLib.SimpleGraph.card_spanningTree_mul_card_eq_prod_ascLapEigenvalue`, `PaperLib.SimpleGraph.card_spanningTree_eq_prod_ascLapEigenvalue_div`.
- **Complement Laplacian & spectrum**: `PaperLib.SimpleGraph.lapMatrix_top_eq_smul_one_sub_vecMulVec`, `PaperLib.SimpleGraph.ascLapEigenvalue_compl`, `PaperLib.SimpleGraph.ascLapEigenvalue_bot`, `PaperLib.SimpleGraph.ascLapEigenvalue_top`.

**Literature-linked results**

- *theorem, close match* — Complement graph Laplacian eigenvalue duality, trace formulas, and Kirchhoff matrix-tree identities. (17 declarations; Merris 1994; Grone, Merris & Sunder 1990; Grone & Merris 1994)

**Sources**: [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Grone, Merris & Sunder 1990](https://doi.org/10.1137/0611016), *The Laplacian Spectrum of a Graph*; [Grone & Merris 1994](https://doi.org/10.1137/s0895480191222653), *The Laplacian Spectrum of a Graph II*


### Graph-Laplacian Consensus Zero-Sum Decay, Kirchhoff Cofactor, and Time-Domain Output Gain

`PaperLib.Combinatorics.SpectralGraph.LaplacianControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianControl.lean) · 20 public theorems · 0 definitions · 1,020 lines

This module specializes the continuous-time SISO Duhamel / Plancherel $H_\infty$ output-to-output gain theory (`PaperLib.Optimization.Control.FrequencyOutputGain`) to consensus dynamics $\dot{x} = -L_G x + e_{v_a} u$ on finite simple graphs `G : SimpleGraph V`.

**Main declarations**

- **Spectrum, zero-sum Hurwitz decay, and Kirchhoff cofactor (`namespace SimpleGraph`)**: `SimpleGraph.eval_sisoDenomPoly_neg_lapMatrix_ne_zero`, `SimpleGraph.sum_re_imagAxis_resolvent_neg_lapMatrix_eq_zero`, `SimpleGraph.Connected.posDef_lapMatrix_add_ones`, `SimpleGraph.Connected.isHurwitzStable_neg_lapMatrix_add_ones`, `SimpleGraph.exp_neg_lapMatrix_mulVec_eq_of_sum_eq_zero`, `SimpleGraph.Connected.exists_exp_neg_lapMatrix_decay_of_sum_eq_zero`, `SimpleGraph.Connected.eval_zero_sisoNumerPoly_neg_lapMatrix`, `SimpleGraph.Connected.eval_zero_sisoNumerPoly_neg_lapMatrix_pos`, `SimpleGraph.Connected.isFiniteInvariantZero_neg_lapMatrix_iff_eval_sisoNumerPoly_eq_zero`.
- **Shortest-path relative degree and time-domain output-to-output gain (`namespace SimpleGraph`)**: `SimpleGraph.Reachable.hasRelativeDegree_neg_lapMatrix`, `SimpleGraph.Connected.sisoOutputToOutputGain_neg_lapMatrix_self`, `SimpleGraph.Connected.sisoOutputToOutputGain_neg_lapMatrix_eq_top_of_dist_lt`, `SimpleGraph.Connected.dist_le_of_sisoOutputToOutputGain_neg_lapMatrix_lt_top`, `SimpleGraph.Connected.sisoOutputToOutputGain_neg_lapMatrix_eq_top_of_openRHP_zero`, `SimpleGraph.Connected.sisoOutputToOutputGain_neg_lapMatrix_lt_top_iff_dist_le`, `SimpleGraph.Connected.sisoOutputToOutputGain_neg_lapMatrix_eq_iSup_numerRatioSq`.
- **Non-vacuity and sharpness witnesses (under standard Lean axioms)**: `SimpleGraph.sisoOutputToOutputGain_pathGraph_three_self_witness`, `SimpleGraph.sisoOutputToOutputGain_pathGraph_three_dist_witnesses`.

**Literature-linked results**

- *theorem, close match* — Hurwitz zero-sum decay for continuous-time Laplacian consensus dynamics, Kirchhoff cofactor identities, and finite output-to-output L2 gain criteria. (20 declarations; Nedic, Ozdaglar & Parrilo 2010; Bliman & Ferrari-Trecate 2008; Andreasson, Dimarogonas, Sandberg & Johansson 2014; Kim & Mesbahi 2006)

**Sources**: [Mieghem 2010](https://doi.org/10.1017/cbo9780511921681), *Graph Spectra for Complex Networks*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Nedic, Ozdaglar & Parrilo 2010](https://doi.org/10.1109/tac.2010.2041686), *Constrained Consensus and Optimization in Multi-Agent Networks*; [Bliman & Ferrari-Trecate 2008](https://doi.org/10.1016/j.automatica.2007.12.010), *Average consensus problems in networks of agents with delayed communications*; [Andreasson, Dimarogonas, Sandberg & Johansson 2014](https://doi.org/10.1109/tac.2014.2309281), *Distributed Control of Networked Dynamical Systems: Static Feedback, Integral Action and Consensus*; [Kim & Mesbahi 2006](https://doi.org/10.1109/tac.2005.861710), *On Maximizing the Second Smallest Eigenvalue of a State-Dependent Graph Laplacian*


### Ascending Laplacian Eigenvalues and Laplacian Cospectrality

`PaperLib.Combinatorics.SpectralGraph.LaplacianCospectrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianCospectrality.lean) · 32 public theorems · 4 definitions · 548 lines

This module develops the ascending real combinatorial Laplacian eigenvalue ordering `SimpleGraph.lapEigenvaluesAsc` ($0 = \mu_0(G) \le \mu_1(G) \le \cdots \le \mu_{|V|-1}(G)$), determinant and characteristic polynomial product factorizations for adjacency and combinatorial Laplacian matrices, the Laplacian spectrum multiset `SimpleGraph.lapSpectrumMultiset`, and the Laplacian cospectrality relation `SimpleGraph.AreLapCospectral` together with its basic spectral invariants and equivalence with adjacency cospectrality on regular graphs (see e.g. Cvetković–Rowlinson–Simić, *An Introduction to the Theory of Graph Spectra*, 2009; Brouwer–Haemers, *Spectra of Graphs*, 2012).

**Main declarations**

- **Ascending Laplacian eigenvalues and factorizations**: `SimpleGraph.lapEigenvaluesAsc`, `SimpleGraph.lapEigenvaluesAsc_def`, `SimpleGraph.lapEigenvaluesAsc_apply`, `SimpleGraph.lapEigenvaluesAsc_monotone`, `SimpleGraph.lapEigenvaluesAsc_nonneg`, `SimpleGraph.lapEigenvaluesAsc_zero_eq_zero`, `SimpleGraph.IsRegularOfDegree.lapEigenvaluesAsc_eq_sub_adjEigenvalues`, `SimpleGraph.det_sub_adjMatrix_eq_prod`, `SimpleGraph.IsRegularOfDegree.det_sub_adjMatrix_eq_mul_prod_tail`, `SimpleGraph.charpoly_lapMatrix_real_eq_prod`, `SimpleGraph.det_sub_lapMatrix_eq_prod`, `SimpleGraph.det_sub_lapMatrix_eq_mul_prod_tail`.
- **Laplacian spectrum multiset and cospectrality**: `SimpleGraph.lapSpectrumMultiset`, `SimpleGraph.lapSpectrumMultiset_def`, `SimpleGraph.lapSpectrumMultiset_eq_map_lapEigenvaluesAsc`, `SimpleGraph.card_lapSpectrumMultiset`, `SimpleGraph.AreLapCospectral`, `SimpleGraph.areLapCospectral_def`, `SimpleGraph.AreLapCospectral.refl`, `SimpleGraph.AreLapCospectral.symm`, `SimpleGraph.AreLapCospectral.trans`, `SimpleGraph.Iso.areLapCospectral`, `SimpleGraph.areLapCospectral_iff_lapSpectrumMultiset_eq`, `SimpleGraph.AreLapCospectral.card_eq`, `SimpleGraph.AreLapCospectral.card_edgeFinset_eq`, `SimpleGraph.AreLapCospectral.regDegree_eq`, `SimpleGraph.AreCospectral.regDegree_eq`, `SimpleGraph.IsRegularOfDegree.areCospectral_iff_areLapCospectral`.
- **Concrete spectral witnesses**: `SimpleGraph.areLapCospectral_cycleGraph_four_completeBipartiteGraph_two_two`, `SimpleGraph.not_areLapCospectral_completeBipartiteGraph_one_four_cycleGraph_four_sum_bot`, `SimpleGraph.charpoly_lapMatrix_top_fin_three`, `SimpleGraph.lapSpectrumMultiset_top_fin_three`, `SimpleGraph.lapEigenvaluesAsc_top_fin_three_zero`, `SimpleGraph.lapEigenvaluesAsc_top_fin_three_one`, `SimpleGraph.lapEigenvaluesAsc_top_fin_three_two`.

**Literature-linked results**

- *theorem, close match* — Characterization of Laplacian cospectrality via characteristic polynomials and spectrum multisets, including non-isomorphic cospectral families. (32 declarations; van Dam & Haemers 2003; Godsil & McKay 1982; Merris 1994)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [van Dam & Haemers 2003](https://doi.org/10.1016/s0024-3795(03)00483-x), *Which graphs are determined by their spectrum?*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Godsil & McKay 1982](https://doi.org/10.1007/bf02189621), *Constructing cospectral graphs*


### Laplacian Degree Bounds, Quadratic Spectral Regularity, and Complete-Graph Spectral Squeeze

`PaperLib.Combinatorics.SpectralGraph.LaplacianDegreeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianDegreeBounds.lean) · 23 public theorems · 0 definitions · 572 lines

This module establishes extremal degree bounds and spectral characterizations for the combinatorial graph Laplacian `SimpleGraph.lapMatrix`, `SimpleGraph.algebraicConnectivity`, and `SimpleGraph.maxLapEigenvalue` on finite simple graphs, building on `PaperLib.Combinatorics.SpectralGraph.LaplacianRayleigh` and `Mathlib.Combinatorics.SimpleGraph.Finite`:

1. **Squared-Laplacian diagonal & quadratic spectral regularity**: proves over any ring `R` that `(G.lapMatrix R ^ 2) v v = (G.degree v : R) ^ 2 + (G.degree v : R)`, deduces that `G.lapMatrix ℝ ^ 2 = A • G.lapMatrix ℝ` forces `(G.degree v : ℝ) = A - 1` on positive-degree vertices and regularity on nontrivial connected graphs, and exhibits the `Fin 3` single-edge witness showing positive degree and connectivity cannot be dropped.
2. **Grone–Merris lower bounds on `maxLapEigenvalue`**: proves edgeless, subsingleton, and subgraph monotonicity properties of `maxLapEigenvalue`, establishes the vertexwise Grone–Merris bound `(G.degree v : ℝ) + 1 ≤ G.maxLapEigenvalue` (`1 ≤ G.degree v`) and maximum-degree bounds for non-edgeless and nontrivial connected graphs, and proves sharpness on `Fin 1`.
3. **Fiedler upper bounds on `algebraicConnectivity`**: proves on any nontrivial finite vertex set that `(|V| - 1) * a(G) ≤ |V| * d_G(v)` and `a(G) ≤ (|V| / (|V| - 1)) * d_G(v)` for every vertex `v` as well as for `G.minDegree`.
4. **Complete-graph spectrum, spectral squeeze & `Fin 3` witness**: identifies `(⊤ : SimpleGraph V).lapMatrix ℝ = |V| • Matrix.centeringProj V` and `L(K_V)^2 = |V| L(K_V)`, characterizes `K_V` by the spectral squeeze `λ_max(G) = a(G)` on nontrivial connected graphs, and proves `a(P_3) < λ_max(P_3)`.

**Main declarations**

- **Squared-Laplacian diagonal & quadratic spectral regularity**: `SimpleGraph.lapMatrix_sq_diag`, `SimpleGraph.degree_eq_sub_one_of_lapMatrix_sq_eq_smul`, `SimpleGraph.degree_eq_of_lapMatrix_sq_eq_smul`, `SimpleGraph.Connected.degree_eq_sub_one_of_lapMatrix_sq_eq_smul`, `SimpleGraph.Connected.isRegularOfDegree_of_lapMatrix_sq_eq_smul`, `SimpleGraph.Connected.exists_isRegularOfDegree_of_lapMatrix_sq_eq_smul`, `SimpleGraph.lapMatrix_sq_edge_fin_three_zero_one`.
- **Grone–Merris lower bounds**: `SimpleGraph.maxLapEigenvalue_bot`, `SimpleGraph.maxLapEigenvalue_of_subsingleton`, `SimpleGraph.maxLapEigenvalue_mono`, `SimpleGraph.degree_add_one_le_maxLapEigenvalue`, `SimpleGraph.maxDegree_add_one_le_maxLapEigenvalue_of_ne_bot`, `SimpleGraph.Connected.maxDegree_add_one_le_maxLapEigenvalue`, `SimpleGraph.connected_bot_fin_one_and_maxLapEigenvalue_lt`.
- **Fiedler upper bounds**: `SimpleGraph.mul_algebraicConnectivity_le_card_mul_degree`, `SimpleGraph.algebraicConnectivity_le_card_div_pred_mul_degree`, `SimpleGraph.mul_algebraicConnectivity_le_card_mul_minDegree`, `SimpleGraph.algebraicConnectivity_le_card_div_pred_mul_minDegree`.
- **Complete-graph Laplacian, spectral squeeze & `Fin 3` witness**: `SimpleGraph.lapMatrix_top_eq_card_smul_centeringProj`, `SimpleGraph.lapMatrix_top_sq`, `SimpleGraph.eq_top_of_ne_bot_of_maxLapEigenvalue_le_algebraicConnectivity`, `SimpleGraph.Connected.eq_top_iff_maxLapEigenvalue_eq_algebraicConnectivity`, `SimpleGraph.algebraicConnectivity_lt_maxLapEigenvalue_pathGraph_three`.

**Literature-linked results**

- *theorem, close match* — Grone–Merris lower bounds on maximum Laplacian eigenvalues and Fiedler upper bounds on algebraic connectivity in terms of vertex degrees. (23 declarations; Grone & Merris 1994; Fiedler 1973; Merris 1998; Li & Zhang 1998)

**Sources**: [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Grone & Merris 1994](https://doi.org/10.1137/s0895480191222653), *The Laplacian Spectrum of a Graph II*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*; [Merris 1998](https://doi.org/10.1016/s0024-3795(98)10148-9), *A note on Laplacian graph eigenvalues*; [Li & Zhang 1998](https://doi.org/10.1016/s0024-3795(98)10149-0), *On the Laplacian eigenvalues of a graph*


### Second Laplacian Moment and Sharp Liu–Liu Bounds for `LEL(G)`

`PaperLib.Combinatorics.SpectralGraph.LaplacianEnergyLike.LiuLiuBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianEnergyLike/LiuLiuBounds.lean) · 10 public theorems · 2 definitions · 783 lines

This module establishes the second combinatorial Laplacian spectral moment $\sum_i \mu_i(G)^2 = \sum_v d_v^2 + 2|E(G)|$ and proves the sharp Liu–Liu lower and upper bounds $\sqrt{2|E(G)|} \le \mathrm{LEL}(G) \le \sqrt{2}\,|E(G)|$ together with their exact equality characterizations (`|E(G)| ≤ 1` and `∀ v, G.degree v ≤ 1`).

**Main declarations**

- `PaperLib.SimpleGraph.trace_lapMatrix_sq_eq_sum_degree_sq_add_two_mul_card_edgeFinset`, `PaperLib.SimpleGraph.sum_lapMatrixEigenvalues_sq_eq_sum_degree_sq_add_two_mul_card_edgeFinset`.
- `PaperLib.SimpleGraph.sqrt_two_mul_card_edgeFinset_le_laplacianEnergyLike`, `PaperLib.SimpleGraph.laplacianEnergyLike_eq_sqrt_two_mul_card_edgeFinset_iff`.
- `PaperLib.SimpleGraph.laplacianEnergyLike_le_sqrt_two_mul_card_edgeFinset`, `PaperLib.SimpleGraph.laplacianEnergyLike_eq_sqrt_two_mul_iff_forall_degree_le_one`.
- `PaperLib.SimpleGraph.laplacianEnergyLike_le_two_mul_card_edgeFinset`, `PaperLib.SimpleGraph.laplacianEnergyLike_lt_two_mul_card_edgeFinset_of_ne_bot`, `PaperLib.SimpleGraph.laplacianEnergyLike_top_fin_two`, `PaperLib.SimpleGraph.laplacianEnergyLike_top_fin_three`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wang & Luo 2012](https://doi.org/10.1016/j.laa.2012.03.004), *On Laplacian-energy-like invariant of a graph*; [Das, Xu & Gutman 2012](https://doi.org/10.1016/j.laa.2012.01.002), *Comparison between Kirchhoff index and the Laplacian-energy-like invariant*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*


### Combinatorial Laplacian Spectrum, Nuclear-Norm Identity, and Edge-Deletion Bounds

`PaperLib.Combinatorics.SpectralGraph.LaplacianEnergyLike.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianEnergyLike/Spectrum.lean) · 25 public theorems · 3 definitions · 738 lines

This module defines the descending real combinatorial Laplacian spectrum `PaperLib.SimpleGraph.lapMatrixEigenvalues` and the Laplacian-energy-like invariant `PaperLib.SimpleGraph.laplacianEnergyLike` ($\mathrm{LEL}(G) = \sum_i \sqrt{\mu_i(G)}$), identifies $\mathrm{LEL}(G)$ with the Ky Fan / nuclear norm of any oriented incidence matrix of $G$, and establishes subgraph edge-deletion triangle inequalities for both $\mathrm{LEL}$ and Gutman's graph energy.

**Main declarations**

- `PaperLib.SimpleGraph.lapMatrixEigenvalues`, `PaperLib.SimpleGraph.sum_lapMatrixEigenvalues_eq_two_mul_card_edgeFinset`, `PaperLib.SimpleGraph.last_lapEigenvalue_eq_zero`, `PaperLib.SimpleGraph.IsRegularOfDegree.lapMatrixEigenvalues_eq_sub_adjEigenvalues_rev`.
- `PaperLib.SimpleGraph.laplacianEnergyLike`, `PaperLib.SimpleGraph.laplacianEnergyLike_eq_sum_init`, `PaperLib.SimpleGraph.laplacianEnergyLike_eq_zero_iff_eq_bot`, `PaperLib.Digraph.IsOrientationOf.singularValues_incMatrix_transpose_eq`, `PaperLib.Digraph.IsOrientationOf.kyFanSum_incMatrix_eq_laplacianEnergyLike`, `PaperLib.Digraph.IsOrientationOf.nuclear_incMatrix_eq_laplacianEnergyLike`.
- `PaperLib.SimpleGraph.laplacianEnergyLike_le_add_sdiff`, `PaperLib.SimpleGraph.laplacianEnergyLike_sdiff_le_add`, `PaperLib.SimpleGraph.abs_laplacianEnergyLike_sub_le_sdiff`, `PaperLib.SimpleGraph.energy_sdiff_le_add`, `PaperLib.SimpleGraph.abs_energy_sub_energy_le_sdiff`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wang & Luo 2012](https://doi.org/10.1016/j.laa.2012.03.004), *On Laplacian-energy-like invariant of a graph*; [Merris 1994](https://doi.org/10.1016/0024-3795(94)90486-3), *Laplacian matrices of graphs: a survey*; [Das, Xu & Gutman 2012](https://doi.org/10.1016/j.laa.2012.01.002), *Comparison between Kirchhoff index and the Laplacian-energy-like invariant*


### Laplacian Eigenvalue Multiplicity, Laplacian Integrality, and Cartesian-Product Primality

`PaperLib.Combinatorics.SpectralGraph.LaplacianIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SpectralGraph/LaplacianIntegral.lean) · 38 public theorems · 3 definitions · 856 lines

This module develops three foundational topics in spectral and structural graph theory over standard Lean axioms:

1. **Laplacian eigenvalue multiplicity and canonical Laplacian characteristic polynomials**: defines `SimpleGraph.lapMultiplicity G μ` without decidability binders as the algebraic multiplicity of `μ : ℝ` as a root of `(G.lapMatrix ℝ).charpoly`, proves graph-isomorphism invariance and equitable-partition multiplicity lower bounds via `Matrix.IsEquitablePartition`, and establishes closed-form Laplacian characteristic-polynomial identities over an arbitrary commutative ring `R` for edgeless graphs `⊥`, complete graphs `⊤`, disjoint sums `G ⊕g H`, and complements `Gᶜ` (the Kelmans–Merris complement polynomial identity).
2. **Laplacian integral graphs and Merris's cograph theorem**: extends `SimpleGraph.IsLaplacianIntegral` (imported from `PaperLib.Combinatorics.DistanceSpectrum.DiameterTwo`) with the `IsRoot` characterization `SimpleGraph.isLaplacianIntegral_iff_isRoot`, proves closure under edgeless, complete, subsingleton, disjoint-sum, complement, and complete-join constructions, and deduces Merris's theorem (`SimpleGraph.IsCograph.isLaplacianIntegral`) that every finite cograph is Laplacian integral.
3. **Cartesian-product primality and common-neighbor fiber obstructions**: defines `SimpleGraph.IsBoxProdPrime G` in a single universe parameter `u`, proves universe-independent elimination across arbitrary factor universes `Type v` and `Type w`, establishes the connected common-neighbor fiber obstruction criterion `SimpleGraph.isBoxProdPrime_of_no_cross_common_neighbor`, and evaluates concrete benchmark witnesses on `completeGraph (Fin 3)`, `pathGraph 3`, `cycleGraph 4`, and `pathGraph 4`.

**Main declarations**

- **Laplacian multiplicity and equitable partitions (`SimpleGraph`)**: `SimpleGraph.lapMultiplicity`, `SimpleGraph.lapMultiplicity_def`, `SimpleGraph.lapMultiplicity_eq_count_roots`, `SimpleGraph.lapMultiplicity_pos_iff`, `SimpleGraph.Iso.lapMultiplicity_eq`, `SimpleGraph.charpoly_dvd_lapMatrix_of_isEquitablePartition`, `SimpleGraph.isRoot_charpoly_lapMatrix_of_isEquitablePartition`, `SimpleGraph.le_lapMultiplicity_of_isEquitablePartition`.
- **Canonical Laplacian characteristic polynomials (`SimpleGraph`)**: `SimpleGraph.charpoly_lapMatrix_bot`, `SimpleGraph.charpoly_lapMatrix_top`, `SimpleGraph.lapMatrix_sum`, `SimpleGraph.charpoly_lapMatrix_sum`, `SimpleGraph.lapMatrix_compl`, `SimpleGraph.mul_charpoly_lapMatrix_compl`.
- **Laplacian integral graphs and Merris's theorem (`SimpleGraph`)**: `SimpleGraph.isLaplacianIntegral_iff_isRoot`, `SimpleGraph.isLaplacianIntegral_of_subsingleton`, `SimpleGraph.isLaplacianIntegral_bot`, `SimpleGraph.isLaplacianIntegral_top`, `SimpleGraph.IsLaplacianIntegral.sum`, `SimpleGraph.isLaplacianIntegral_sum_iff`, `SimpleGraph.IsLaplacianIntegral.compl`, `SimpleGraph.isLaplacianIntegral_compl_iff`, `SimpleGraph.IsLaplacianIntegral.join`, `SimpleGraph.isLaplacianIntegral_join_iff`, `SimpleGraph.IsCograph.isLaplacianIntegral`.
- **Cartesian-product primality and benchmark witnesses (`SimpleGraph`)**: `SimpleGraph.IsBoxProdPrime`, `SimpleGraph.isBoxProdPrime_def`, `SimpleGraph.isBoxProdPrime_iff`, `SimpleGraph.IsBoxProdPrime.nontrivial`, `SimpleGraph.IsBoxProdPrime.subsingleton_or_subsingleton`, `SimpleGraph.Iso.isBoxProdPrime_iff`, `SimpleGraph.isBoxProdPrime_of_no_cross_common_neighbor`, `SimpleGraph.isBoxProdPrime_completeGraph_fin_three`, `SimpleGraph.isBoxProdPrime_pathGraph_three`, `SimpleGraph.cycleGraphFourIsoBoxProd`, `SimpleGraph.cycleGraphFourIsoBoxProd_apply`, `SimpleGraph.cycleGraphFourIsoBoxProd_symm_apply`, `SimpleGraph.not_isBoxProdPrime_cycleGraph_four`, `SimpleGraph.charpoly_lapMatrix_pathGraph_three_ring`, `SimpleGraph.isLaplacianIntegral_cycleGraph_four`, `SimpleGraph.charpoly_lapMatrix_pathGraph_four`, `SimpleGraph.not_isLaplacianIntegral_pathGraph_four`.

**Literature-linked results**

- *theorem, close match* — Closure properties, prime factorizations, and classification results for Laplacian integral graphs. (38 declarations; Balinska, Cvetkovic, Radosavljevic et al. 2002; Bai 2011; Merris 1998; Fiedler 1973)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Bıyıkoğlu, Leydold & Stadler 2007](https://doi.org/10.1007/978-3-540-73510-6), *Laplacian Eigenvectors of Graphs*; [Balinska, Cvetkovic, Radosavljevic et al. 2002](https://doi.org/10.2298/petf0213042b), *A survey on integral graphs*; [Grone, Merris & Sunder 1990](https://doi.org/10.1137/0611016), *The Laplacian Spectrum of a Graph*; [Merris 1998](https://doi.org/10.1016/s0024-3795(98)10148-9), *A note on Laplacian graph eigenvalues*; [Bai 2011](https://doi.org/10.1090/s0002-9947-2011-05393-6), *The Grone-Merris Conjecture*; [Fiedler 1973](https://doi.org/10.21136/cmj.1973.101168), *Algebraic connectivity of graphs*


