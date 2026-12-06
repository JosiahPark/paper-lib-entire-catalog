# Chip Firing

Area `PaperLib.Combinatorics.ChipFiring` of DeepMind's PaperLib: 16 modules, 790 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 84 | Divisors, Chip-Firing, Dollar-Game Duality, and Graph Divisor Distance |
| `CriticalGroup` | 35 | Graph Critical Group, Kirchhoff Order Formula, and `q`-Reduced Divisors |
| `DirectedConfluence` | 24 | Global Confluence of Unlabeled Chip-Firing on Directed Graphs |
| `EdgeToggle` | 14 | Edge-Toggle Graphs and Critical Group Divisor Index Bounds |
| `GraphJacobian/Basic` | 60 | Divisors, Laplacians, Jacobian Groups, and Jacobian Polynomials on Serre Graphs |
| `GraphJacobian/MetricVolume` | 20 | Metric Cycle Space, Metric Jacobian Lattice, and the ABKS Volume Formula |
| `GraphJacobian/Pushforward` | 25 | Functorial Pushforward of Divisors and Jacobian Groups under Harmonic Morphisms |
| `LeastAction` | 39 | Greedy Chip-Firing, Borrowing Binge, and the Least Action Principle |
| `OrderedDigraphFlow` | 51 | Directed Chip-Firing and Integer Edge Flows on Ordered Digraphs |
| `Parallel` | 80 | Parallel Chip-Firing on Directed and Simple Graphs |
| `Parallel/Defs` | 77 | Parallel Chip-Firing Dynamics on Finite Simple Graphs |
| `Parallel/Nonclumpy` | 60 | Non-Clumpiness of Parallel Chip-Firing on Finite Simple Graphs |
| `PetriNet/Basic` | 31 | Weighted and Elementary Petri Nets |
| `PetriNet/Dynamics` | 16 | Discrete-Time Petri Net Dynamics and Delayed Firing Trajectories |
| `Reachability` | 50 | Unsigned Chip-Firing Dynamics, Reachability, and Isomorphism Equivariance |
| `StochasticAbacus` | 124 | Engel's Stochastic Abacus and Pass-the-Buck Absorbing Markov Chains |

### Divisors, Chip-Firing, Dollar-Game Duality, and Graph Divisor Distance

`PaperLib.Combinatorics.ChipFiring.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/Basic.lean) · 84 public theorems · 14 definitions · 970 lines

Flags: 3 formalization caveats

This module develops foundational combinatorial divisor and chip-firing theory on finite simple graphs `G : SimpleGraph V`, built directly on Mathlib's `SimpleGraph.lapMatrix`:

1. **Chip-firing operator and conservation**: `SimpleGraph.chipFire C v := C - G.lapMatrix ℤ *ᵥ v`, single-vertex lending (`Pi.single i 1`) and borrowing (`-Pi.single i 1`) moves, total-degree conservation (`SimpleGraph.sum_chipFire`), and equivalence under kernel shifts.
2. **Integral Laplacian kernel on connected graphs**: characterization of `G.lapMatrix ℤ *ᵥ w = 0` via reachability and via constant functions when `G.Connected`.
3. **Effective divisors, stable divisors, and dollar-game duality**: `SimpleGraph.IsEffectiveDivisor`, `SimpleGraph.canonicalStableDivisor` ($K(i) = d_i - 1$), `SimpleGraph.IsStableDivisor`, and the canonical involution $C \mapsto K - C$ exchanging effective and stable divisors and exchanging borrowing with lending.
4. **$L^1$ firing norm, move sequences, and divisor distance**: `SimpleGraph.firingNorm`, `SimpleGraph.DivisorEquiv`, `SimpleGraph.IsShortestPath`, `SimpleGraph.divisorDist`, realization via signed single-vertex move sequences (`SimpleGraph.moveSeqVec`), `SimpleGraph.IsClosestStableDivisor`, `SimpleGraph.IsClosestEffectiveDivisor`, `SimpleGraph.minStableDist`, and `SimpleGraph.minEffectiveDist`.
5. **Non-vacuity and sharpness witnesses**: lending stabilization on `completeGraph (Fin 3)` and non-constant Laplacian kernel on disconnected `⊥ : SimpleGraph (Fin 2)`.

**Main declarations**

- `SimpleGraph.chipFire`, `SimpleGraph.chipFire_def`, `SimpleGraph.chipFire_apply`, `SimpleGraph.chipFire_single_apply`, `SimpleGraph.chipFire_neg_single_apply`, `SimpleGraph.sum_chipFire`.
- `SimpleGraph.lapMatrix_mulVec_const_eq_zero`, `SimpleGraph.lapMatrix_int_mulVec_eq_zero_iff_forall_reachable`, `SimpleGraph.Connected.lapMatrix_mulVec_eq_zero_iff`, `SimpleGraph.Connected.chipFire_eq_iff`.
- `SimpleGraph.IsEffectiveDivisor`, `SimpleGraph.canonicalStableDivisor`, `SimpleGraph.IsStableDivisor`, `SimpleGraph.isStableDivisor_iff_lt_degree`, `SimpleGraph.isStableDivisor_canonicalStableDivisor_sub_iff`, `SimpleGraph.chipFire_canonicalStableDivisor_sub`.
- `SimpleGraph.firingNorm`, `SimpleGraph.DivisorEquiv`, `SimpleGraph.IsShortestPath`, `SimpleGraph.divisorDist`, `SimpleGraph.moveVec`, `SimpleGraph.moveSeqVec`, `SimpleGraph.DivisorEquiv.divisorDist_eq_min_moveSeq_length`, `SimpleGraph.IsClosestStableDivisor`, `SimpleGraph.IsClosestEffectiveDivisor`, `SimpleGraph.minStableDist`, `SimpleGraph.minEffectiveDist`.

**Sources**: [Klivans 2018](https://doi.org/10.1201/9781315206899), *The Mathematics of Chip-firing*; [Björner, Lovász & Shor 1991](https://doi.org/10.1016/s0195-6698(13)80111-4), *Chip-firing Games on Graphs*; [Baker & Shokrieh 2012](https://doi.org/10.1016/j.jcta.2012.07.011), *Chip-firing games, potential theory on graphs, and spanning trees*


### Graph Critical Group, Kirchhoff Order Formula, and `q`-Reduced Divisors

`PaperLib.Combinatorics.ChipFiring.CriticalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/CriticalGroup.lean) · 35 public theorems · 6 definitions · 703 lines

This module develops the algebraic and combinatorial theory of the critical group (or sandpile / Jacobian group) and `q`-reduced divisors of a finite simple graph `G : SimpleGraph V`:

1. **Divisor degree and degree-zero subgroup**: `SimpleGraph.divisorDeg`, `SimpleGraph.degZeroDivisors`, degree conservation under chip-firing, and linear equivalence characterized via `LinearMap.range (G.lapMatrix ℤ).mulVecLin`.
2. **Graph critical group and degree-zero quotient bridge**: `SimpleGraph.criticalGroup` as the integer torsion submodule `(G.lapMatrix ℤ).intCriticalGroup`, invariance under negating the Laplacian sign convention, degree-zero vanishing of all torsion classes, and for connected `G` the surjective homomorphism `SimpleGraph.Connected.toCriticalGroup` identifying `G.criticalGroup` with degree-zero divisors modulo `SimpleGraph.DivisorEquiv`.
3. **Kirchhoff critical group order formula**: for connected `G`, `Nat.card G.criticalGroup = G.spanningTreeCount`.
4. **`q`-reduced divisors**: `SimpleGraph.IsQReduced`, connectedness of graphs admitting a `q`-reduced divisor, uniqueness in each linear equivalence class, existence on connected graphs via shortest-path distance potentials, and unique `q`-reduced representatives for every element of `G.criticalGroup`.
5. **Concrete witnesses**: non-vacuity and sharpness computations on `completeGraph (Fin 3)` and the edgeless two-vertex graph `⊥ : SimpleGraph (Fin 2)`.

**Main declarations**

- `SimpleGraph.divisorDeg`, `SimpleGraph.degZeroDivisors`, `SimpleGraph.divisorEquiv_iff_sub_mem_range_lapMatrix`, `SimpleGraph.divisorEquiv_zero_iff_mem_range_lapMatrix`.
- `SimpleGraph.criticalGroup`, `SimpleGraph.finite_criticalGroup`, `SimpleGraph.intCriticalGroup_neg_lapMatrix`, `SimpleGraph.divisorDeg_eq_zero_of_mkQ_mem_intCriticalGroup`, `SimpleGraph.Connected.mkQ_mem_intCriticalGroup_iff`, `SimpleGraph.Connected.toCriticalGroup`, `SimpleGraph.Connected.toCriticalGroup_surjective`, `SimpleGraph.Connected.toCriticalGroup_eq_zero_iff`, `SimpleGraph.Connected.toCriticalGroup_eq_iff`, `SimpleGraph.Connected.dvd_iff_nsmul_divisorEquiv_zero`.
- `SimpleGraph.Connected.natCard_criticalGroup_eq_spanningTreeCount`.
- `SimpleGraph.IsQReduced`, `SimpleGraph.IsQReduced.connected`, `SimpleGraph.eq_of_isQReduced_of_divisorEquiv`, `SimpleGraph.Connected.exists_isQReduced_divisorEquiv`, `SimpleGraph.Connected.existsUnique_isQReduced_divisorEquiv`, `SimpleGraph.Connected.existsUnique_isQReduced_of_criticalGroup`.
- `SimpleGraph.natCard_criticalGroup_top_fin_three`, `SimpleGraph.isQReduced_single_sub_single_top_fin_three`, `SimpleGraph.not_exists_isQReduced_bot_fin_two`.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*


### Global Confluence of Unlabeled Chip-Firing on Directed Graphs

`PaperLib.Combinatorics.ChipFiring.DirectedConfluence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/DirectedConfluence.lean) · 24 public theorems · 8 definitions · 565 lines

This module proves the global confluence and vertex firing-count invariance theorem of Björner and Lovász (1992) for unlabeled chip-firing on arbitrary locally out-finite directed graphs `Digraph V`:

1. **Unlabeled chip-firing dynamics**: `Digraph.CanUnlabeledFire`, `Digraph.unlabeledFire`, `Digraph.unlabeledFireSeq`, `Digraph.IsLegalUnlabeledFiringSeq`, and `Digraph.IsStableUnlabeledConfig` on any `D : Digraph V` satisfying `∀ v : V, (D.outNeighborSet v).Finite`, with a finite-graph bridge via `Digraph.outDegree`.
2. **Conservation and commutation**: the per-vertex chip balance identity (`Digraph.IsLegalUnlabeledFiringSeq.unlabeledFireSeq_add_count_mul`), permutation invariance (`Digraph.IsLegalUnlabeledFiringSeq.unlabeledFireSeq_eq_of_perm`), and prefix commutation when moving a ready vertex past a disjoint firing list (`Digraph.IsLegalUnlabeledFiringSeq.comm_head_of_notMem`).
3. **Global confluence (Björner–Lovász 1992, Theorem 1.1)**: any terminating legal sequence from an initial configuration `c : V → ℕ` bounds every vertex's firing multiplicity and total length in every other legal sequence from `c` (`count_le_of_isStable`, `length_le_of_isStable`), so all terminating legal sequences from `c` fire every vertex the exact same number of times, have the exact same length, and reach the exact same stable configuration (`count_eq_of_isStable`, `length_eq_of_isStable`, `unlabeledFireSeq_eq_of_isStable`).
4. **Non-vacuity and sharpness witnesses**: an explicit stabilizing 3-vertex out-tree on `Fin 3` attaining a unique stable configuration and length bound, together with a 2-vertex directed cycle on `Fin 2` witnessing unbounded legal firing sequences when no stable configuration exists.

**Main declarations**

- `Digraph.CanUnlabeledFire`, `Digraph.unlabeledFire`, `Digraph.unlabeledFireSeq`, `Digraph.IsLegalUnlabeledFiringSeq`, `Digraph.IsStableUnlabeledConfig`
- `Digraph.canUnlabeledFire_iff_outDegree`
- `Digraph.IsLegalUnlabeledFiringSeq.unlabeledFireSeq_add_count_mul`
- `Digraph.IsLegalUnlabeledFiringSeq.unlabeledFireSeq_eq_of_perm`
- `Digraph.IsLegalUnlabeledFiringSeq.comm_head_of_notMem`
- `Digraph.IsLegalUnlabeledFiringSeq.count_le_of_isStable`
- `Digraph.IsLegalUnlabeledFiringSeq.length_le_of_isStable`
- `Digraph.IsLegalUnlabeledFiringSeq.count_eq_of_isStable`
- `Digraph.IsLegalUnlabeledFiringSeq.length_eq_of_isStable`
- `Digraph.IsLegalUnlabeledFiringSeq.unlabeledFireSeq_eq_of_isStable`
- `Digraph.exists_unique_stable_outTreeFinThree`, `Digraph.exists_unbounded_cycleFinTwo`

**Sources**: [Klivans 2018](https://doi.org/10.1201/9781315206899), *The Mathematics of Chip-firing*; [Björner & Lovász 1992](https://doi.org/10.1023/a:1022467132614), *Chip-Firing Games on Directed Graphs*


### Edge-Toggle Graphs and Critical Group Divisor Index Bounds

`PaperLib.Combinatorics.ChipFiring.EdgeToggle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/EdgeToggle.lean) · 14 public theorems · 5 definitions · 942 lines

This module formalizes single-edge toggling on finite simple graphs and the mutual divisibility bounds between the subgroup index of an elementary difference divisor `deltaDivisor x y` in `G.criticalGroup` and `Nat.gcd (Nat.card G.criticalGroup) (Nat.card (G.edgeToggle x y).criticalGroup)`:

1. **Single-edge toggle operation**: `SimpleGraph.edgeToggle`, decidability of adjacency, self-toggle identity, symmetry in endpoints, and involutivity `(G.edgeToggle x y).edgeToggle x y = G`.
2. **Elementary degree-zero difference divisor**: `SimpleGraph.deltaDivisor x y` placing `+1` at `x` and `-1` at `y`.
3. **Edge-toggle index divisibility bounds (Glass–Kaplan Theorem 13)**: for any connected finite simple graph `G` and vertices `x, y : V`, letting `S` be the cyclic subgroup of `G.criticalGroup` generated by `deltaDivisor x y`, `S.index` divides `Nat.gcd (Nat.card G.criticalGroup) (Nat.card (G.edgeToggle x y).criticalGroup)` and `Nat.gcd (Nat.card G.criticalGroup) (Nat.card (G.edgeToggle x y).criticalGroup)` divides `S.index ^ 2` (covering `x = y`, non-bridge toggles via Desnanot–Jacobi cofactor identities, and bridge deletions disconnecting `G`). Consequently, `deltaDivisor x y` generates `G.criticalGroup` if and only if `Nat.card G.criticalGroup` and `Nat.card (G.edgeToggle x y).criticalGroup` are coprime.
4. **Concrete witnesses**: generator criterion on `K₃` (`pathGraph 3` after edge deletion) and bridge sharpness on `pathGraph 3`.

**Main declarations**

- `SimpleGraph.edgeToggle`, `SimpleGraph.instDecidableRelEdgeToggleAdj`, `SimpleGraph.edgeToggle_self`, `SimpleGraph.edgeToggle_comm`, `SimpleGraph.edgeToggle_edgeToggle`.
- `SimpleGraph.deltaDivisor`, `SimpleGraph.coe_deltaDivisor`, `SimpleGraph.deltaDivisor_self`, `SimpleGraph.deltaDivisor_swap`.
- `SimpleGraph.Connected.edgeToggle_index_dvd_gcd`, `SimpleGraph.Connected.gcd_dvd_edgeToggle_index_sq`, `SimpleGraph.Connected.zmultiples_deltaDivisor_eq_top_iff`.
- `SimpleGraph.zmultiples_deltaDivisor_top_fin_three`, `SimpleGraph.zmultiples_deltaDivisor_pathGraph_three_bridge`.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Glass & Kaplan 2020](https://doi.org/10.1007/978-3-030-37853-0_4), *Chip-Firing Games and Critical Groups*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*


### Divisors, Laplacians, Jacobian Groups, and Jacobian Polynomials on Serre Graphs

`PaperLib.Combinatorics.ChipFiring.GraphJacobian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/GraphJacobian/Basic.lean) · 60 public theorems · 13 definitions · 976 lines

Divisor theory, loop-aware valency and adjacency matrices, graph Laplacians, the Jacobian (critical) group, Kirchhoff's matrix--tree theorem, and the Jacobian polynomial on finite `TauCeti.SerreGraph`s.

**Main declarations**

- `PaperLib.SerreGraph.divisorDeg`, `PaperLib.SerreGraph.degZeroDivisor`: integer divisor degree and degree-zero divisors on finite Serre graphs.
- `PaperLib.SerreGraph.valencyMatrixInt`, `PaperLib.SerreGraph.adjMatrixInt`, `PaperLib.SerreGraph.laplacianMatrix`, `PaperLib.SerreGraph.toGraphVertexEquiv`, `PaperLib.SerreGraph.laplacianMatrix_eq_weightedLaplacian_toGraph`: valency, adjacency, and Laplacian matrices and identification with `Γ.toGraph.weightedLaplacian (fun _ ↦ (1 : ℤ))`.
- `PaperLib.SerreGraph.laplacianMap`, `PaperLib.SerreGraph.divisorDeg_laplacianMap`, `PaperLib.SerreGraph.principalDivisors`, `PaperLib.SerreGraph.JacobianGroup`: chip-firing principal divisors and the Jacobian group `degZeroDivisor Γ ⧸ principalDivisors Γ`.
- `PaperLib.SerreGraph.jacobianGroupEquivIntCriticalGroup`, `PaperLib.SerreGraph.finite_jacobianGroup`, `PaperLib.SerreGraph.natCard_jacobianGroup_eq_spanningTreeCount`: isomorphism with `Matrix.intCriticalGroup (laplacianMatrix Γ)`, finiteness, and Kirchhoff's matrix--tree theorem.
- `PaperLib.SerreGraph.jacobianPoly`, `PaperLib.SerreGraph.eval_one_jacobianPoly`, `PaperLib.SerreGraph.isHomogeneous_jacobianPoly`: the Jacobian polynomial over `Γ.Edge`, unit-evaluation specialization, and homogeneity of genus degree.
- Concrete examples: `PaperLib.SerreGraph.rose_unit_valency_adj_laplacian`, `PaperLib.SerreGraph.natCard_rose_unit_jacobianGroup`, `PaperLib.SerreGraph.jacobianPoly_rose_unit`, `PaperLib.SerreGraph.thetaGraph`, `PaperLib.SerreGraph.thetaGraph_valency_adj_laplacian`, `PaperLib.SerreGraph.natCard_thetaGraph_jacobianGroup`, `PaperLib.SerreGraph.jacobianPoly_thetaGraph`.

**Literature-linked results**

- *theorem, close match* — Establishes Laplacian kernel and symmetry properties, canonical isomorphism between the Serre-graph Jacobian group and the matrix critical group, finiteness and Kirchhoff's matrix-tree cardinality formula |Jac(Gamma)| = |T(Gamma)|, and evaluations on trees and the theta graph. (60 declarations; Baker & Norine 2007; Biggs 1997; Bacher, de la Harpe & Nagnibeda 1997; An, Baker, Kuperberg & Shokrieh 2014)

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann-Roch and Abel-Jacobi theory on a finite graph*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*; [Bacher, de la Harpe & Nagnibeda 1997](https://doi.org/10.24033/bsmf.2303), *The lattice of integral flows and the lattice of integral cuts on a finite graph*; [An, Baker, Kuperberg & Shokrieh 2014](https://doi.org/10.1017/fms.2014.25), *Canonical Representatives for Divisor Classes on Tropical Curves and the Matrix-Tree Theorem*


### Metric Cycle Space, Metric Jacobian Lattice, and the ABKS Volume Formula

`PaperLib.Combinatorics.ChipFiring.GraphJacobian.MetricVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/GraphJacobian/MetricVolume.lean) · 20 public theorems · 10 definitions · 1,115 lines

This module develops the metric Jacobian lattice of a finite connected Serre graph `Γ` equipped with an orientation `O` and positive edge lengths `ℓ : Γ.Edge → ℝ`, and proves the An--Baker--Kuperberg--Shokrieh (ABKS) volume formula equating the squared covolume of the metric Jacobian lattice with the evaluation of `jacobianPoly Γ` at `ℓ`.

**Main declarations**

- `PaperLib.SerreGraph.IsOrientation.edge_bijOn`, `PaperLib.SerreGraph.IsOrientation.edgeEquiv`, `PaperLib.SerreGraph.IsOrientation.card_eq_card_edge`, `PaperLib.SerreGraph.IsOrientation.connected_supportGraph`: undirected edge bijection and support-graph connectivity from an orientation `O` of `Γ` (`IsOrientation` from `TauCeti.Combinatorics.Graph.Serre.Basic`).
- `PaperLib.SerreGraph.metricCycleEmbed`, `PaperLib.SerreGraph.metricCycleEmbed_injective`, `PaperLib.SerreGraph.inner_metricCycleEmbed`: the `√(ℓ e)`-scaled Euclidean embedding of `O`-chains into `EuclideanSpace ℝ O`.
- `PaperLib.SerreGraph.metricCycleSubspace`, `PaperLib.SerreGraph.metricJacobianLattice`, `PaperLib.SerreGraph.instDiscreteTopologyMetricJacobianLattice`, `PaperLib.SerreGraph.instIsZLatticeMetricJacobianLattice`, `PaperLib.SerreGraph.finrank_metricCycleSubspace`: the metric cycle subspace of dimension `PaperLib.HarmonicCover.genus Γ` and the full discrete metric Jacobian lattice inside it.
- `PaperLib.SerreGraph.abks_covolume_sq_eq_finsum`, `PaperLib.SerreGraph.abks_covolume_sq_eq_eval_jacobianPoly`: the ABKS volume formula via spanning forest fundamental cycle bases and the Cauchy--Binet determinant expansion.
- Concrete examples: `PaperLib.SerreGraph.finrank_metricCycleSubspace_rose_unit`, `PaperLib.SerreGraph.abks_covolume_sq_rose_unit`, `PaperLib.SerreGraph.finrank_metricCycleSubspace_thetaGraph`, `PaperLib.SerreGraph.abks_covolume_sq_thetaGraph`.

**Literature-linked results**

- *theorem, close match* — Proves the An-Baker-Kuperberg-Shokrieh (ABKS) volume formula equating the squared covolume of the metric Jacobian lattice with the Jacobian polynomial evaluated at the edge lengths via Cauchy-Binet over spanning-tree co-trees. (20 declarations; An, Baker, Kuperberg & Shokrieh 2014; Bacher, de la Harpe & Nagnibeda 1997; Baker & Norine 2007)

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [An, Baker, Kuperberg & Shokrieh 2014](https://doi.org/10.1017/fms.2014.25), *Canonical Representatives for Divisor Classes on Tropical Curves and the Matrix-Tree Theorem*; [Bacher, de la Harpe & Nagnibeda 1997](https://doi.org/10.24033/bsmf.2303), *The lattice of integral flows and the lattice of integral cuts on a finite graph*; [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann-Roch and Abel-Jacobi theory on a finite graph*


### Functorial Pushforward of Divisors and Jacobian Groups under Harmonic Morphisms

`PaperLib.Combinatorics.ChipFiring.GraphJacobian.Pushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/GraphJacobian/Pushforward.lean) · 25 public theorems · 4 definitions · 641 lines

Divisor pushforward for arbitrary Serre-graph morphisms, the Laplacian intertwining formula for harmonic morphisms, the induced surjective homomorphism on Jacobian groups, the kernel-index formula for Jacobian orders and spanning-tree counts, specializations to harmonic Galois covers, and a concrete non-free witness on `PaperLib.HarmonicCover.bananaTwoProj`.

**Main declarations**

- `PaperLib.SerreGraph.Hom.pushforwardDiv`, `PaperLib.SerreGraph.Hom.pushforwardDegZero`: functorial pushforward on integer divisors and degree-zero divisors.
- `PaperLib.SerreGraph.Hom.IsHarmonic.pushforwardDiv_laplacianMap_single`, `PaperLib.SerreGraph.Hom.IsHarmonic.pushforwardDiv_laplacianMap`, `PaperLib.SerreGraph.Hom.IsHarmonic.pushforwardDegZero_mem_principalDivisors`: harmonic intertwining of the graph Laplacian and preservation of principal divisors.
- `PaperLib.SerreGraph.Hom.IsHarmonic.pushforwardJacobian`, `PaperLib.SerreGraph.Hom.IsHarmonic.pushforwardJacobian_surjective`, `PaperLib.SerreGraph.Hom.IsHarmonic.natCard_ker_pushforwardJacobian_mul`, `PaperLib.SerreGraph.Hom.IsHarmonic.natCard_jacobianGroup_dvd`, `PaperLib.SerreGraph.Hom.IsHarmonic.natCard_ker_pushforwardJacobian_mul_spanningTreeCount`: induced Jacobian pushforward homomorphism, surjectivity, and kernel-order / spanning-tree index formulas.
- `PaperLib.SerreGraph.IsHarmonicCover.pushforwardJacobian_surjective`, `PaperLib.SerreGraph.IsHarmonicCover.natCard_ker_pushforwardJacobian_mul`, `PaperLib.SerreGraph.IsHarmonicCover.natCard_jacobianGroup_dvd`, `PaperLib.SerreGraph.IsHarmonicCover.natCard_ker_pushforwardJacobian_mul_spanningTreeCount`: specializations to harmonic Galois covers.
- `PaperLib.SerreGraph.natCard_segment_jacobianGroup`, `PaperLib.SerreGraph.natCard_bananaTwo_jacobianGroup`, `PaperLib.SerreGraph.pushforwardJacobian_bananaTwoProj_surjective`, `PaperLib.SerreGraph.natCard_ker_pushforwardJacobian_bananaTwoProj`: concrete non-free degree-2 cover results on `PaperLib.HarmonicCover.bananaTwoProj`.

**Literature-linked results**

- *theorem, close match* — Proves the harmonic Laplacian intertwining formula, preservation of principal divisors, surjectivity of Jacobian pushforward between connected graphs, the kernel-index divisibility formula for Jacobian orders and spanning-tree counts, and Galois harmonic-cover specializations. (25 declarations; Baker & Norine 2009; Urakawa 2000; Baker & Norine 2007; Biggs 1997)

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Baker & Norine 2009](https://doi.org/10.1093/imrn/rnp037), *Harmonic Morphisms and Hyperelliptic Graphs*; [Urakawa 2000](https://doi.org/10.1017/s0017089500030019), *A discrete analogue of the harmonic morphism and Green kernel comparison theorems*; [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann-Roch and Abel-Jacobi theory on a finite graph*; [Biggs 1997](https://doi.org/10.1112/s0024609397003305), *Algebraic Potential Theory on Graphs*


### Greedy Chip-Firing, Borrowing Binge, and the Least Action Principle

`PaperLib.Combinatorics.ChipFiring.LeastAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/LeastAction.lean) · 39 public theorems · 5 definitions · 592 lines

This module develops legal firing sequences, the greedy chip-firing game (without a sink), the dollar-game borrowing binge strategy, and the Abelian least action principle on finite simple graphs `G : SimpleGraph V`:

1. **Firing vectors of vertex lists**: `SimpleGraph.firingVector`, with non-negativity and exact $L^1$ norm equality `SimpleGraph.firingNorm_firingVector`.
2. **Legal and greedy lending sequences**: `SimpleGraph.IsLegalLendingSeq`, `SimpleGraph.IsGreedyLendingSeq`, and append/composition lemmas.
3. **Least action principle for chip-firing**: `SimpleGraph.IsLegalLendingSeq.firingVector_le_of_isStableDivisor` — if `l` is a legal lending sequence from `C` and `v₁ ≥ 0` reaches a stable divisor `G.chipFire C v₁`, then `firingVector l ≤ v₁` coordinatewise. Deduces uniqueness of the greedy firing vector and terminal stable divisor (`IsGreedyLendingSeq.firingVector_eq`, `IsGreedyLendingSeq.target_eq`), length minimality, and termination whenever a non-negative stabilizing firing vector exists.
4. **Borrowing binge strategy and dollar-game duality**: `SimpleGraph.IsLegalBorrowingSeq`, `SimpleGraph.IsBorrowingBingeSeq`, equivalence with greedy lending on `K_G - C`, borrowing-binge least action and order-independence, and winnability-to-borrowing-binge termination.
5. **Non-vacuity and sharpness witnesses**: greedy least-action witness and non-negativity sharpness witness on `completeGraph (Fin 3)`.

**Main declarations**

- `SimpleGraph.firingVector`, `SimpleGraph.firingNorm_firingVector`.
- `SimpleGraph.IsLegalLendingSeq`, `SimpleGraph.IsGreedyLendingSeq`.
- `SimpleGraph.IsLegalLendingSeq.firingVector_le_of_isStableDivisor`, `SimpleGraph.IsGreedyLendingSeq.firingVector_le_of_isStableDivisor`, `SimpleGraph.IsGreedyLendingSeq.firingVector_eq`, `SimpleGraph.IsGreedyLendingSeq.target_eq`, `SimpleGraph.IsGreedyLendingSeq.length_le_of_isStableDivisor`, `SimpleGraph.exists_isGreedyLendingSeq_of_exists_nonneg_isStableDivisor`, `SimpleGraph.exists_nonneg_isStableDivisor_of_divisorEquiv`, `SimpleGraph.exists_isGreedyLendingSeq_of_exists_isStableDivisor`.
- `SimpleGraph.IsLegalBorrowingSeq`, `SimpleGraph.IsBorrowingBingeSeq`, `SimpleGraph.isBorrowingBingeSeq_iff_isGreedyLendingSeq_canonicalStableDivisor_sub`, `SimpleGraph.IsBorrowingBingeSeq.firingVector_le_of_isEffectiveDivisor`, `SimpleGraph.IsBorrowingBingeSeq.firingVector_eq`, `SimpleGraph.IsBorrowingBingeSeq.target_eq`, `SimpleGraph.exists_isBorrowingBingeSeq_of_exists_isEffectiveDivisor`.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Björner, Lovász & Shor 1991](https://doi.org/10.1016/s0195-6698(13)80111-4), *Chip-firing Games on Graphs*; [Holroyd, Levine, Mészáros et al. 2008](https://doi.org/10.1007/978-3-7643-8786-0_17), *Chip-Firing and Rotor-Routing on Directed Graphs*


### Directed Chip-Firing and Integer Edge Flows on Ordered Digraphs

`PaperLib.Combinatorics.ChipFiring.OrderedDigraphFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/OrderedDigraphFlow.lean) · 51 public theorems · 8 definitions · 644 lines

This module develops the underlying simple-arc `Digraph` of an ordered directed multigraph `FlowPolytope.OrderedDigraph m E`, characterizes chip-firing updates via star out-flows and integer edge flows, establishes total chip conservation, forest flow uniqueness, Björner–Lovász confluence for induced firing flows and exit flows, and transitive ordered digraphs under standard Lean axioms.

**Main declarations**

- **Simple ordered digraphs and underlying `Digraph`**: `orderedDigraphToDigraph`, `IsSimpleOrderedDigraph`, `IsSimpleOrderedDigraph.outDegree_eq_outdeg`, `IsSimpleOrderedDigraph.inDegree_eq_indeg`, and `IsSimpleOrderedDigraph.canUnlabeledFire_iff`.
- **Chip-firing balance and conservation**: `starOutFlow`, `unlabeledFire_eq_intNetFlow_delta`, `firingEdgeFlow`, `unlabeledFireSeq_eq_sub_intNetFlow`, `intNetFlow_totalChipConservation`, `unlabeledFire_sum_eq`, and `unlabeledFireSeq_sum_eq`.
- **Flow equivalence, forest uniqueness, confluence, and exit flows**: `FlowEquivConfig`, `unique_flow_of_cycleRank_eq_zero`, `firingEdgeFlow_eq_of_isStable`, `intNetFlow_firingEdgeFlow_eq_of_isStable`, `exitFlowOfLegalFiringSeq`, and `exitFlowOfLegalFiringSeq_eq_of_isStable`.
- **Transitivity and concrete examples**: `IsTransitiveOrderedDigraph`, `isTransitiveOrderedDigraph_iff_isTrans`, `completeOrderedDigraphFour_confluentFiring`, and `exists_nonSimpleOrderedDigraph_outdeg_ne_outDegree`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural properties for ordered digraph chip-firing flows, integer net-flow conservation, flow equivalence, and confluence invariance. (15 declarations; Björner & Lovász 1992; Holroyd, Levine, Mészáros et al. 2008)
- *theorem, close match* — Proved theorems and structural properties for ordered digraph chip-firing flows, integer net-flow conservation, flow equivalence, and confluence invariance. (15 declarations; Björner & Lovász 1992; Holroyd, Levine, Mészáros et al. 2008)
- *theorem, close match* — Proved theorems and structural properties for ordered digraph chip-firing flows, integer net-flow conservation, flow equivalence, and confluence invariance. (15 declarations; Björner & Lovász 1992; Holroyd, Levine, Mészáros et al. 2008)
- *theorem, close match* — Proved theorems and structural properties for ordered digraph chip-firing flows, integer net-flow conservation, flow equivalence, and confluence invariance. (6 declarations; Björner & Lovász 1992; Holroyd, Levine, Mészáros et al. 2008)

**Sources**: [Björner & Lovász 1992](https://doi.org/10.1023/a:1022467132614), *Chip-Firing Games on Directed Graphs*; [Holroyd, Levine, Mészáros et al. 2008](https://doi.org/10.1007/978-3-7643-8786-0_17), *Chip-Firing and Rotor-Routing on Directed Graphs*


### Parallel Chip-Firing on Directed and Simple Graphs

`PaperLib.Combinatorics.ChipFiring.Parallel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/Parallel.lean) · 80 public theorems · 18 definitions · 1,384 lines

This module develops synchronous (parallel) chip-firing dynamics on finite directed graphs `D : Digraph V` and finite simple graphs `G : SimpleGraph V` (cf. Erich Prisner, *Parallel chip-firing on digraphs*, Complex Systems 8 (1994), 367–383):

1. **Parallel firing step and orbit**: `Digraph.parallelStep` fires simultaneously every vertex `v` with `D.outDegree v ≤ c v`, sending one chip along each outgoing arc; `Digraph.parallelOrbit` iterates `D.parallelStep`, conserving the total chip sum (`Digraph.sum_parallelStep`, `Digraph.sum_parallelOrbit`).
2. **Eventual periodicity and firing counts**: pigeonhole on bounded-sum configurations yields `Digraph.exists_preperiod_period_parallelOrbit`, giving the minimal preperiod `Digraph.parallelPreperiod`, minimal positive period `Digraph.parallelPeriod`, periodic orbit `Digraph.parallelPeriodicOrbit`, firing predicates `Digraph.parallelFire`, firing counts `Digraph.parallelFireCountWindow` and `Digraph.parallelFireCount`, the integer balance law `Digraph.parallelFireCount_mul_outDegree_eq_sum_inNeighbors`, and minimum period `Digraph.convergentPeriod`.
3. **Isomorphism equivariance**: `Digraph.Iso.parallelStep_comp`, `Digraph.Iso.parallelOrbit_comp`, `Digraph.Iso.parallelPreperiod_eq`, `Digraph.Iso.parallelPeriod_eq`, `Digraph.Iso.parallelPeriodicOrbit_comp`, `Digraph.Iso.parallelFire_iff`, `Digraph.Iso.parallelFireCount_eq`, and `Digraph.Iso.convergentPeriod_eq`.
4. **Non-sink inactivity and acyclicity**: every vertex outside a sink strongly connected component never fires in the periodic regime (`Digraph.parallelFireCount_eq_zero_of_not_isSink`, `Digraph.parallelFire_false_of_not_isSink`), whence every finite acyclic digraph stabilizes to period `1` (`Digraph.IsAcyclic.parallelPeriod_eq_one`); moreover, any orientation of an acyclic simple graph is acyclic (`Digraph.IsOrientationOf.isAcyclic_of_simpleGraph_isAcyclic`).
5. **Simple-graph specialization and Laplacian kernel criterion**: wrappers `SimpleGraph.parallelStep`, `SimpleGraph.parallelOrbit`, `SimpleGraph.parallelPreperiod`, `SimpleGraph.parallelPeriod`, `SimpleGraph.parallelPeriodicOrbit`, `SimpleGraph.parallelFire`, `SimpleGraph.parallelFireCountWindow`, and `SimpleGraph.parallelFireCount` around `G.toDigraph`, the integer Laplacian relation `SimpleGraph.coe_parallelPeriodicOrbit_eq_chipFire`, and the constant-firing-count return criteria on connected graphs (`SimpleGraph.parallelOrbit_eq_iff_const_fireCount_of_zero`, `SimpleGraph.Connected.parallelPeriodicOrbit_eq_iff_const_fireCountWindow`).
6. **Concrete witnesses**: periods `3` and `1` on `Digraph.cycleFinThree`, and vanishing non-sink firing count with preperiod `1` and period `2` on `Digraph.twoCycleWithTailFinThree`.

**Main declarations**

- `Digraph.parallelStep`, `Digraph.parallelOrbit`, `Digraph.exists_preperiod_period_parallelOrbit`
- `Digraph.parallelPreperiod`, `Digraph.parallelPeriod`, `Digraph.parallelPeriodicOrbit`
- `Digraph.parallelFire`, `Digraph.parallelFireCountWindow`, `Digraph.parallelFireCount`
- `Digraph.parallelFireCount_mul_outDegree_eq_sum_inNeighbors`, `Digraph.convergentPeriod`
- `Digraph.Iso.parallelStep_comp`, `Digraph.Iso.parallelOrbit_comp`, `Digraph.Iso.parallelPreperiod_eq`, `Digraph.Iso.parallelPeriod_eq`, `Digraph.Iso.parallelPeriodicOrbit_comp`, `Digraph.Iso.parallelFire_iff`, `Digraph.Iso.parallelFireCount_eq`, `Digraph.Iso.convergentPeriod_eq`
- `Digraph.parallelFireCount_eq_zero_of_not_isSink`, `Digraph.parallelFire_false_of_not_isSink`, `Digraph.IsAcyclic.parallelPeriod_eq_one`, `Digraph.IsOrientationOf.isAcyclic_of_simpleGraph_isAcyclic`
- `SimpleGraph.parallelStep`, `SimpleGraph.parallelOrbit`, `SimpleGraph.parallelPreperiod`, `SimpleGraph.parallelPeriod`, `SimpleGraph.parallelPeriodicOrbit`, `SimpleGraph.parallelFire`, `SimpleGraph.parallelFireCountWindow`, `SimpleGraph.parallelFireCount`, `SimpleGraph.toDigraph_outDegree_eq_degree`, `SimpleGraph.coe_parallelPeriodicOrbit_eq_chipFire`, `SimpleGraph.Connected.parallelPeriodicOrbit_eq_iff_const_fireCountWindow`, `SimpleGraph.parallelOrbit_eq_iff_const_fireCount_of_zero`

**Sources**: [Klivans 2018](https://doi.org/10.1201/9781315206899), *The Mathematics of Chip-firing*; [Prisner 1994](https://openalex.org/W2620676183), *Parallel Chip Firing on Digraphs*; [Ji, Li & Wang 2025](https://doi.org/10.1007/s00026-025-00760-3), *Periods and Atomic Firing Sequences of Parallel Chip-Firing Games on Directed Graphs*


### Parallel Chip-Firing Dynamics on Finite Simple Graphs

`PaperLib.Combinatorics.ChipFiring.Parallel.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/Parallel/Defs.lean) · 77 public theorems · 11 definitions · 973 lines

Flags: 1 formalization caveat

This module develops the foundational theory of deterministic parallel chip-firing dynamics on a finite simple graph `G : SimpleGraph V`:

1. **Firing indicators and single-step parallel evolution**: the vertex firing indicator `SimpleGraph.chipFireInd`, single-step parallel update `SimpleGraph.chipStep`, degree-threshold branching formulas, integer-cast identities, and matrix-vector representation via the integral graph Laplacian `SimpleGraph.lapMatrix`.
2. **Total chip count and conservation**: total chip count `SimpleGraph.chipCount` and its invariance under single and iterated parallel chip-firing steps.
3. **Cumulative firings and Laplacian telescoping**: cumulative firing counts `SimpleGraph.chipCumFire` over `t` parallel steps and telescoping expressions for `G.chipStep^[t] σ` via `SimpleGraph.lapMatrix`.
4. **Eventual periodicity, minimal period, and preperiod**: finiteness-driven eventual periodicity (Bitar–Goles), minimal positive period `SimpleGraph.chipPeriod`, minimal preperiod `SimpleGraph.chipPreperiod`, period divisibility, and periodic configurations `SimpleGraph.IsChipPeriodic`.
5. **Common firing count and rational activity**: Laplacian kernel characterization of periodic return on connected components and connected graphs (Jiang), common periodic firing count `SimpleGraph.chipCommonFire`, rational firing activity `SimpleGraph.chipActivity`, invariance along orbits on connected graphs, and comparisons with `0`, `1 / 2`, and `1`.
6. **Non-abundance and involution by complementation**: non-abundant configurations `SimpleGraph.IsChipNonAbundant` (`∀ v, σ v < 2 * G.degree v`), forward invariance, activity characterizations on periodic orbits, and the Kominers–Kominers / Jiang complement configuration `SimpleGraph.chipComplement` (`2 * G.degree v - 1 - σ v`) equivariantly intertwining parallel evolution and sending activity `a` to `1 - a`.

**Main declarations**

- `SimpleGraph.chipFireInd`, `SimpleGraph.chipStep`, `SimpleGraph.chipStep_eq_sub_lapMatrix_mulVec`
- `SimpleGraph.chipCount`, `SimpleGraph.chipCount_chipStep`, `SimpleGraph.chipCount_chipStep_iterate`, `SimpleGraph.chipStep_iterate_apply_le_chipCount`
- `SimpleGraph.chipCumFire`, `SimpleGraph.natCast_chipStep_iterate`, `SimpleGraph.chipStep_iterate_eq_sub_lapMatrix_mulVec`
- `SimpleGraph.exists_chipStep_periodic`, `SimpleGraph.chipPeriod`, `SimpleGraph.chipPeriod_dvd_of_eq`, `SimpleGraph.chipPreperiod`, `SimpleGraph.IsChipPeriodic`
- `SimpleGraph.chipStep_iterate_eq_self_iff_chipCumFire_eq_of_reachable`, `SimpleGraph.chipStep_iterate_eq_self_iff_forall_chipCumFire_eq`, `SimpleGraph.chipCommonFire`, `SimpleGraph.chipActivity`
- `SimpleGraph.IsChipNonAbundant`, `SimpleGraph.lt_two_mul_degree_of_chipCumFire_lt`, `SimpleGraph.IsChipPeriodic.isChipNonAbundant_of_chipActivity_lt_one`, `SimpleGraph.IsChipPeriodic.degree_le_of_chipActivity_eq_one`, `SimpleGraph.IsChipPeriodic.chipPeriod_eq_one_of_chipActivity_eq_one`
- `SimpleGraph.chipComplement`, `SimpleGraph.IsChipNonAbundant.chipComplement_chipComplement`, `SimpleGraph.IsChipNonAbundant.chipCount_chipComplement_add`, `SimpleGraph.IsChipNonAbundant.chipStep_chipComplement`, `SimpleGraph.IsChipNonAbundant.chipPeriod_chipComplement`, `SimpleGraph.IsChipNonAbundant.chipCommonFire_chipComplement`, `SimpleGraph.IsChipNonAbundant.chipActivity_chipComplement`

**Sources**: [Klivans 2018](https://doi.org/10.1201/9781315206899), *The Mathematics of Chip-firing*; [Björner, Lovász & Shor 1991](https://doi.org/10.1016/s0195-6698(13)80111-4), *Chip-firing Games on Graphs*; [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Baker & Shokrieh 2012](https://doi.org/10.1016/j.jcta.2012.07.011), *Chip-firing games, potential theory on graphs, and spanning trees*


### Non-Clumpiness of Parallel Chip-Firing on Finite Simple Graphs

`PaperLib.Combinatorics.ChipFiring.Parallel.Nonclumpy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/Parallel/Nonclumpy.lean) · 60 public theorems · 11 definitions · 1,441 lines

This module proves the Jiang–Scully–Zhang non-clumpiness theorem for parallel chip-firing automata on finite simple graphs `G : SimpleGraph V`, together with connected-component restriction, backward Lindley–Lyapunov estimates, balanced alternation at activity `1 / 2`, and sharpness examples:

1. **Connected-component restriction**: restricting a chip configuration `σ : V → ℕ` to a connected component `C : G.ConnectedComponent` with induced graph `C.toSimpleGraph` preserves vertex degrees, single-step firing indicators, iterated parallel chip-firing steps, and cumulative firing counts.
2. **Cyclic firing words and clumpiness**: cyclic `00` and `11` occurrence counts `SimpleGraph.chipCyclicCount00` and `SimpleGraph.chipCyclicCount11`, existence predicates `SimpleGraph.HasChipCyclic00` and `SimpleGraph.HasChipCyclic11`, clumpiness `SimpleGraph.IsChipClumpy`, and the identity `c₁₁(v) - c₀₀(v) = 2 * u_v(T) - T`.
3. **Backward Lindley excess and parity-corrected quadratic Lyapunov potential**: the drifting walk `SimpleGraph.chipLindleyWalk`, backward Lindley excess `SimpleGraph.chipLindleyExcess`, Lindley weight `SimpleGraph.chipLindleyWeight`, and parity-corrected quadratic potential `SimpleGraph.chipParityQuadPotential` (`d ^ 2 - d % 2`), together with the backward Lindley recursion, periodicity, cyclic `11`-counting bound, and edgewise Lyapunov bound.
4. **Jiang–Scully–Zhang non-clumpiness and balanced alternation**: exclusion of cyclic `11` when `2 * u_v(T) ≤ T`, exclusion of cyclic `00` when `T ≤ 2 * u_v(T)`, universal non-clumpiness on periodic orbits and eventual attractors, strict alternation at `2 * u_v(T) = T`, and minimal period `2` for connected-graph configurations of activity `1 / 2`.
5. **Worked examples and sharpness**: periodic orbits on `K_3` and `C_4`, transient `11` before entry into the periodic attractor on `P_4`, and the directed `4`-cycle counterexample showing necessity of undirected edge symmetry.

**Main declarations**

- `SimpleGraph.ConnectedComponent.chipFireInd_toSimpleGraph`, `SimpleGraph.ConnectedComponent.chipStep_toSimpleGraph`, `SimpleGraph.ConnectedComponent.chipStep_iterate_toSimpleGraph`, `SimpleGraph.ConnectedComponent.chipCumFire_toSimpleGraph`
- `SimpleGraph.chipCyclicCount00`, `SimpleGraph.chipCyclicCount11`, `SimpleGraph.HasChipCyclic00`, `SimpleGraph.HasChipCyclic11`, `SimpleGraph.IsChipClumpy`, `SimpleGraph.intCast_chipCyclicCount11_sub_chipCyclicCount00`
- `SimpleGraph.chipLindleyWalk`, `SimpleGraph.chipLindleyExcess`, `SimpleGraph.chipLindleyWeight`, `SimpleGraph.chipParityQuadPotential`, `SimpleGraph.chipLindleyExcess_succ_rec`, `SimpleGraph.chipCyclicCount11_le_sum_lindleyWeight_mul`, `SimpleGraph.four_mul_lindleyWeight_sub_mul_le_parityQuadPotential_sub`
- `SimpleGraph.chipCyclicCount11_eq_zero_of_two_mul_chipCumFire_le`, `SimpleGraph.chipCyclicCount00_eq_zero_of_le_two_mul_chipCumFire`, `SimpleGraph.not_isChipClumpy_of_iterate_eq`, `SimpleGraph.not_isChipClumpy_attractor`, `SimpleGraph.chipFireInd_succ_eq_one_sub_of_two_mul_chipCumFire_eq`, `SimpleGraph.chipPeriod_eq_two_of_chipActivity_eq_half`
- `SimpleGraph.directedCycle4Fire`, `SimpleGraph.directedCycle4Step`, `SimpleGraph.completeGraph_three_210_nonclumpy`, `SimpleGraph.cycleGraph_four_3111_period_two`, `SimpleGraph.pathGraph_four_1201_transient`, `SimpleGraph.directedCycle4_1001_clumpy`

**Sources**: [Klivans 2018](https://doi.org/10.1201/9781315206899), *The Mathematics of Chip-firing*; [Jiang, Scully & Zhang 2015](https://doi.org/10.1137/130933770), *Motors and Impossible Firing Patterns in the Parallel Chip-Firing Game*; [Kominers & Kominers 2010](https://doi.org/10.1007/s00013-010-0129-x), *A constant bound for the periods of parallel chip-firing games with many chips*


### Weighted and Elementary Petri Nets

`PaperLib.Combinatorics.ChipFiring.PetriNet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/PetriNet/Basic.lean) · 31 public theorems · 15 definitions · 381 lines

Core algebraic and structural theory of weighted and elementary Petri nets over a base scalar type `R`, place index type `P`, and transition index type `T`:

1. **Petri nets and incidence matrices**: pre-incidence matrix `pre : Matrix P T R`, post-incidence matrix `post : Matrix P T R`, net incidence matrix `incidence = post - pre`, elementary `{0, 1}` nets (`IsElementary`), place-conservative nets (`IsPlaceConservative`), and unit-weight nets (`IsUnitWeight`).
2. **Discrete state transition operators**: place-marking transition operator `stepPlace N dt qB uNeg uPos = qB + dt • (N.post *ᵥ uPos) - dt • (N.pre *ᵥ uNeg)` and transition-marking update `stepTransition dt qE uNeg uPos = qE - dt • uPos + dt • uNeg`, together with zero-duration symmetric firing reductions (`stepPlace_same`, `stepTransition_same`).
3. **$P$-invariants, $T$-invariants, and token conservation laws**: left-nullspace place invariants (`IsPInvariant`), right-nullspace steady-state transition flows (`IsTInvariant`), invariance of weighted place markings under $P$-invariants (`dotProduct_stepPlace_eq_of_isPInvariant`), place-token conservation (`sum_stepPlace_eq_of_isPlaceConservative`), and combined place-plus-transition token conservation (`sum_stepPlace_add_sum_stepTransition`) for unit-weight nets even under asynchronous input and output firings.
4. **Duality and concrete `Fin 2` witnesses**: arc-reversal dual net (`dual`) and concrete conservative and non-conservative `Fin 2` Petri nets.

**Main definitions**

- `PaperLib.PetriNet`: weighted Petri net with pre- and post-incidence matrices.
- `PaperLib.PetriNet.incidence`: net incidence matrix `post - pre`.
- `PaperLib.PetriNet.IsElementary`, `PaperLib.PetriNet.IsPlaceConservative`, `PaperLib.PetriNet.IsUnitWeight`: structural predicates on arc weights.
- `PaperLib.PetriNet.dual`: arc-reversed Petri net swapping `pre` and `post`.
- `PaperLib.PetriNet.stepPlace`, `PaperLib.PetriNet.stepTransition`: discrete place- and transition-marking update operators.
- `PaperLib.PetriNet.IsPInvariant`, `PaperLib.PetriNet.IsTInvariant`: left and right nullspace invariants of the incidence matrix.

**Main results**

- `PaperLib.PetriNet.isPlaceConservative_iff_sum_incidence_eq_zero`, `PaperLib.PetriNet.IsUnitWeight.isPlaceConservative`.
- `PaperLib.PetriNet.stepPlace_same`, `PaperLib.PetriNet.stepTransition_same`.
- `PaperLib.PetriNet.dotProduct_stepPlace_eq_of_isPInvariant`, `PaperLib.PetriNet.sum_stepPlace_eq_of_isPlaceConservative`, `PaperLib.PetriNet.stepPlace_eq_self_of_isTInvariant`, `PaperLib.PetriNet.sum_stepPlace_add_sum_stepTransition`.
- `PaperLib.PetriNet.exists_conservative_cycle_petriNet_fin2`, `PaperLib.PetriNet.exists_nonconservative_petriNet_fin2`.

**Literature-linked results**

- *theorem, exact match* — Algebraic incidence-matrix identities, place-invariant conservation laws, and structural properties of weighted and elementary Petri nets. (31 declarations; Angeli, De Leenheer & Sontag 2007; van Glabbeek & Plotkin 2009; Baez & Master 2020)

**Sources**: [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Angeli, De Leenheer & Sontag 2007](https://doi.org/10.1016/j.mbs.2007.07.003), *A Petri net approach to the study of persistence in chemical reaction networks*; [van Glabbeek & Plotkin 2009](https://doi.org/10.1016/j.tcs.2009.06.014), *Configuration structures, event structures and Petri nets*; [Baez & Master 2020](https://doi.org/10.1017/s0960129520000043), *Open Petri nets*


### Discrete-Time Petri Net Dynamics and Delayed Firing Trajectories

`PaperLib.Combinatorics.ChipFiring.PetriNet.Dynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/PetriNet/Dynamics.lean) · 16 public theorems · 8 definitions · 382 lines

Discrete-time state evolution of weighted Petri nets with explicit transition firing durations:

1. **Trajectory predicates**: `IsFiringTrajectory N dt K duration qB qE uNeg uPos` (over `k ∈ {0, ..., K - 1}`) and `IsWindowTrajectory` (over `k ∈ {1, ..., K}`), coupling place markings `qB`, transition markings `qE`, input firing vectors `uNeg`, output firing vectors `uPos`, step duration `dt`, and per-transition integer delays `duration : T → ℕ`.
2. **Zero-duration collapse and steady-state equivalence**: when `duration = 0`, output and input firing vectors coincide (`uPos k = uNeg k`), transition markings remain constant (`qE k = qE 0`), and under constant place markings and nonzero `dt` over an integral domain, the trajectory reduces to `N.incidence *ᵥ uNeg k = 0` (`isFiringTrajectory_duration_zero_iff`, `isFiringTrajectory_duration_zero_const_place_iff`).
3. **Telescoping laws and global token invariants**: exact cumulative sums for place and transition markings (`place_eq_add_sum`, `transition_eq_add_sum`), global place-plus-transition token conservation across arbitrary delayed trajectories (`sum_place_add_sum_transition_eq`), and multi-step $P$-invariant conservation (`dotProduct_place_eq_of_isPInvariant`).
4. **Delayed-firing witness**: a concrete `Fin 2` trajectory with positive transition delay `duration 0 = 1` exhibiting transient transition storage while conserving total tokens.

**Main definitions**

- `PaperLib.PetriNet.IsFiringTrajectory`: zero-indexed discrete-time delayed firing trajectory.
- `PaperLib.PetriNet.IsWindowTrajectory`: one-indexed window trajectory on `Finset.Icc 1 K`.

**Main results**

- `PaperLib.PetriNet.isWindowTrajectory_iff_isFiringTrajectory`.
- `PaperLib.PetriNet.isFiringTrajectory_duration_zero_iff`, `PaperLib.PetriNet.isFiringTrajectory_duration_zero_const_place_iff`.
- `PaperLib.PetriNet.IsFiringTrajectory.place_eq_add_sum`, `PaperLib.PetriNet.IsFiringTrajectory.transition_eq_add_sum`, `PaperLib.PetriNet.IsFiringTrajectory.sum_place_add_sum_transition_eq`, `PaperLib.PetriNet.IsFiringTrajectory.dotProduct_place_eq_of_isPInvariant`, `PaperLib.PetriNet.IsFiringTrajectory.sum_place_eq_of_isPlaceConservative`.
- `PaperLib.PetriNet.exists_delayed_firing_trajectory_fin2`.

**Literature-linked results**

- *theorem, exact match* — Token-balance equations, delayed-firing conservation identities, and steady-state balance theorems for discrete-time timed Petri net trajectories. (16 declarations; Bowden 2000; Ghomri & Alla 2007; Angeli, De Leenheer & Sontag 2007)

**Sources**: [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bowden 2000](https://doi.org/10.1016/s0895-7177(00)00072-8), *A brief survey and synthesis of the roles of time in petri nets*; [Ghomri & Alla 2007](https://doi.org/10.1016/j.nahs.2006.04.004), *Modeling and analysis using hybrid Petri nets*; [Angeli, De Leenheer & Sontag 2007](https://doi.org/10.1016/j.mbs.2007.07.003), *A Petri net approach to the study of persistence in chemical reaction networks*


### Unsigned Chip-Firing Dynamics, Reachability, and Isomorphism Equivariance

`PaperLib.Combinatorics.ChipFiring.Reachability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/Reachability.lean) · 50 public theorems · 6 definitions · 581 lines

This module develops unsigned chip-firing dynamics on `V → ℕ`, sequential prefix legality, nonempty reachability, and graph-isomorphism equivariance on finite simple graphs `G : SimpleGraph V`, building directly on `SimpleGraph.chipFire`, `SimpleGraph.firingVector`, and `SimpleGraph.IsLegalLendingSeq` from `PaperLib.Combinatorics.ChipFiring` (cf. Björner, Lovász, and Shor, *Chip-firing games on graphs*, European J. Combin. 12 (1991), 283–291; Klivans, *The Mathematics of Chip-Firing*, CRC Press, 2018):

1. **Sequential Laplacian firing updates (`SimpleGraph.fireSeqInt`)**: for a vertex word `Φ : List V` and `c : V → ℤ`, `G.fireSeqInt Φ c = G.chipFire c (firingVector Φ)` applies the integer Laplacian action along `firingVector Φ`, depending only on vertex multiplicities (`fireSeqInt_eq_of_count_eq`, `fireSeqInt_eq_of_perm`), conserving total chip count (`sum_fireSeqInt_eq`), and fixing `c` whenever every vertex fires uniformly once (`fireSeqInt_eq_self_of_count_eq_one`).
2. **Unsigned single-step and sequential legal firings (`SimpleGraph.fire`, `SimpleGraph.IsLegalFiring`, `SimpleGraph.fireSeq`, `SimpleGraph.IsLegalFiringSeq`)**: firing `v` from `c : V → ℕ` sends `v` to `c v - G.degree v` and adds `1` to each neighbor of `v`. Under `G.IsLegalFiring c v` (`G.degree v ≤ c v`), coercion to `V → ℤ` agrees with `G.chipFire` and `G.fireSeqInt [v]` (`coe_fire_eq_chipFire`, `coe_fire_eq_fireSeqInt`). Sequential legality `G.IsLegalFiringSeq c Φ` coincides with `G.IsLegalLendingSeq` (`isLegalFiringSeq_iff_isLegalLendingSeq`) and admits the prefix criterion `isLegalFiringSeq_iff_forall_take`.
3. **Nonempty reachability and isomorphism equivariance (`SimpleGraph.reachableConfigs`, `SimpleGraph.Iso.mem_reachableConfigs_iff`)**: `G.reachableConfigs c` collects chip configurations reachable from `c` via nonempty legal firing sequences, conserving total chip sum (`sum_eq_of_mem_reachableConfigs`), closed under composition (`mem_reachableConfigs_trans`), and equivariant under graph isomorphisms (`Iso.isLegalFiring_iff`, `Iso.fire_comp`, `Iso.fireSeq_comp`, `Iso.isLegalFiringSeq_iff`, `Iso.mem_reachableConfigs_iff`).
4. **Concrete witnesses**: on `pathGraph 2`, firing vertex `0` from `![2, 0]` legally reaches `![1, 1]` (`fire_pathGraph_two_mem_reachableConfigs`), whereas the zero configuration `0` admits no nonempty legal firing sequences (`reachableConfigs_pathGraph_two_zero_eq_empty`).

**Main declarations**

- `SimpleGraph.firingVector_eq_sum_single`
- `SimpleGraph.fireSeqInt`, `SimpleGraph.fireSeqInt_def`, `SimpleGraph.fireSeqInt_eq_chipFire`, `SimpleGraph.fireSeqInt_nil`, `SimpleGraph.fireSeqInt_single_self`, `SimpleGraph.fireSeqInt_single_of_adj`, `SimpleGraph.fireSeqInt_single_of_ne_not_adj`, `SimpleGraph.fireSeqInt_cons`, `SimpleGraph.fireSeqInt_append`, `SimpleGraph.fireSeqInt_add`, `SimpleGraph.sum_fireSeqInt_eq`, `SimpleGraph.fireSeqInt_eq_of_count_eq`, `SimpleGraph.fireSeqInt_eq_of_perm`, `SimpleGraph.fireSeqInt_eq_self_of_count_eq_one`
- `SimpleGraph.fire`, `SimpleGraph.fire_def`, `SimpleGraph.fire_apply_self`, `SimpleGraph.fire_apply_of_adj`, `SimpleGraph.fire_apply_of_ne_not_adj`, `SimpleGraph.coe_fire_eq_chipFire`, `SimpleGraph.coe_fire_eq_fireSeqInt`, `SimpleGraph.sum_fire_eq`
- `SimpleGraph.IsLegalFiring`, `SimpleGraph.isLegalFiring_def`, `SimpleGraph.isLegalFiring_iff`, `SimpleGraph.isLegalFiring_iff_fireSeqInt_nonneg`, `SimpleGraph.IsLegalFiring.mono`
- `SimpleGraph.fireSeq`, `SimpleGraph.fireSeq_nil`, `SimpleGraph.fireSeq_cons`, `SimpleGraph.fireSeq_append`
- `SimpleGraph.IsLegalFiringSeq`, `SimpleGraph.isLegalFiringSeq_nil`, `SimpleGraph.isLegalFiringSeq_cons`, `SimpleGraph.isLegalFiringSeq_append`, `SimpleGraph.isLegalFiringSeq_iff_isLegalLendingSeq`, `SimpleGraph.IsLegalFiringSeq.coe_fireSeq_eq_chipFire`, `SimpleGraph.IsLegalFiringSeq.coe_fireSeq_eq_fireSeqInt`, `SimpleGraph.IsLegalFiringSeq.sum_fireSeq_eq`, `SimpleGraph.IsLegalFiringSeq.take`, `SimpleGraph.IsLegalFiringSeq.drop`, `SimpleGraph.isLegalFiringSeq_iff_forall_take`
- `SimpleGraph.reachableConfigs`, `SimpleGraph.reachableConfigs_def`, `SimpleGraph.mem_reachableConfigs_iff`, `SimpleGraph.sum_eq_of_mem_reachableConfigs`, `SimpleGraph.mem_reachableConfigs_trans`, `SimpleGraph.fire_mem_reachableConfigs`
- `SimpleGraph.Iso.isLegalFiring_iff`, `SimpleGraph.Iso.fire_comp`, `SimpleGraph.Iso.fireSeq_comp`, `SimpleGraph.Iso.isLegalFiringSeq_iff`, `SimpleGraph.Iso.mem_reachableConfigs_iff`
- `SimpleGraph.fire_pathGraph_two_mem_reachableConfigs`, `SimpleGraph.reachableConfigs_pathGraph_two_zero_eq_empty`

**Sources**: [Klivans 2018](https://doi.org/10.1201/9781315206899), *The Mathematics of Chip-firing*; [Björner, Lovász & Shor 1991](https://doi.org/10.1016/s0195-6698(13)80111-4), *Chip-firing Games on Graphs*; [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*


### Engel's Stochastic Abacus and Pass-the-Buck Absorbing Markov Chains

`PaperLib.Combinatorics.ChipFiring.StochasticAbacus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ChipFiring/StochasticAbacus.lean) · 124 public theorems · 19 definitions · 1,413 lines

Flags: 1 formalization caveat

This module develops Engel's stochastic abacus (chip-firing with sink absorption) and the Pass-the-Buck absorbing Markov chain on finite simple graphs `G : SimpleGraph V`, following Engel (1976), Propp (2018), Snell (2009), Torrence (2019), Kemeny–Snell (1976), and Björner–Lovász–Shor (1991):

1. **Augmented Laplacian `I + L_G` and discrete maximum principle**: `SimpleGraph.augLaplacian`, matrix-vector action, symmetry, column sums, discrete maximum principle on arbitrary finite simple graphs (even disconnected) over `ℝ` and `ℤ`, invertibility over `ℝ` and `ℚ`, entrywise non-negativity and strict diagonal positivity of `(G.augLaplacian ℝ)⁻¹`, and isomorphism equivariance.
2. **Pass-the-Buck absorbing Markov chain**: block pair `(G.passTheBuckQ, G.passTheBuckR)`, one-step contraction (`isAbsorbingBlock_passTheBuck`), absorption probability matrix `G.passTheBuckWinMatrix = (G.augLaplacian ℝ)⁻¹`, symmetry `passTheBuckWinProb_symm`, path-measure bridge `markovChainLaw_passTheBuck_hittingAfter_eq`, and linear-system characterization `passTheBuckWinProb_eq_div_sum_of_augLaplacian_mulVec`.
3. **Engel's stochastic abacus dynamics**: `G.criticalLoading`, single-step and sequential abacus firing (`G.abacusFire`, `G.abacusFireSeq`, `G.IsLegalAbacusFire`, `G.IsLegalAbacusSeq`, `G.IsAbacusStable`), sink-drain conservation, least action principle `abacus_least_action`, confluence (`G.abacusStabilize`, `G.abacusOdometer`), abelian additivity, and step-by-step chip addition (`G.abacusStepConfig`, `G.abacusStepSinks`).
4. **Minimal restoration vector and Engel's fundamental theorem**: `G.IsRestorationVector`, existence and uniqueness of the minimal restoration vector `G.abacusRestoration` and period `G.restorationTotal`, scaling classification, exact periodicity of return to critical loading, Engel's theorem `passTheBuckWinProb_eq_abacusRestoration` and `markovChainLaw_passTheBuck_eq_abacusRestoration`, isomorphism equivariance, and concrete witnesses on `pathGraph 2` and `completeGraph (Fin 3)`.

**Public declarations** (extracted from source; the module docstring lists none)

`augLaplacian`, `augLaplacian_def`, `augLaplacian_apply`, `augLaplacian_apply_self`, `augLaplacian_apply_of_adj`, `augLaplacian_apply_of_ne_not_adj`, `augLaplacian_mulVec_apply`, `augLaplacian_mulVec_apply_diff`, `augLaplacian_isSymm`, `sum_augLaplacian_mulVec`, `augLaplacian_mulVec_one`, `nonpos_of_augLaplacian_mulVec_nonpos`, `nonneg_of_augLaplacian_mulVec_nonneg`, `eq_zero_of_augLaplacian_mulVec_eq_zero`, `nonpos_of_augLaplacian_int_mulVec_nonpos`, `nonneg_of_augLaplacian_int_mulVec_nonneg`, `eq_zero_of_augLaplacian_int_mulVec_eq_zero`, `isUnit_augLaplacian_real`, `isUnit_augLaplacian_rat`, `augLaplacian_inv_nonneg`, `augLaplacian_inv_diag_pos`, `Iso.augLaplacian_mulVec`, `passTheBuckQ`, `passTheBuckQ_def`, `passTheBuckQ_apply`, `passTheBuckR`, `passTheBuckR_def`, `passTheBuckR_apply`, `isAbsorbingBlock_passTheBuck`, `passTheBuckWinMatrix`, `passTheBuckWinMatrix_def`, `passTheBuckWinMatrix_apply`, `passTheBuckWinProb`, `passTheBuckWinProb_def`, `passTheBuckWinProb_apply`, `passTheBuckKernel`, `passTheBuckKernel_def`, `passTheBuckWinMatrix_eq_augLaplacian_inv`, `augLaplacian_mul_passTheBuckWinMatrix`, `passTheBuckWinMatrix_isSymm` …

**Sources**: Seneta 2006, *Non-negative Matrices and Markov Chains*; [Engel 1975](https://doi.org/10.1007/bf00590021), *The probabilistic abacus*; [Torrence 2019](https://doi.org/10.1080/00029890.2019.1577089), *Passing the Buck and Firing Fibonacci: Adventures with the Stochastic Abacus*; [Propp 2018](https://doi.org/10.1080/10724117.2018.1518840), *Prof. Engel's Marvelously Improbable Machines*; [Engel 1976](https://doi.org/10.1007/bf00144359), *Why does the probabilistic abacus work?*; [Björner, Lovász & Shor 1991](https://doi.org/10.1016/s0195-6698(13)80111-4), *Chip-firing Games on Graphs*


