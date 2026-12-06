# Hypergraph Regularity — AbelianRemovalProof – InducedRemoval

Area `PaperLib.Combinatorics.HypergraphRegularity` of DeepMind's PaperLib: 131 modules, 2,185 public theorems, 672 definitions. This file is part 1 of 2 (49 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianRemovalProof` | 2 | Proof of the Abelian-Group Linear-System Removal Lemma |
| `AbsorbingHamiltonicity` | 49 | Tight Hypergraph Hamiltonicity and Robust Out-Expander Hamiltonicity |
| `AbsorbingPath` | 9 | Absorbing Path |
| `AbsorbingPathSplice` | 13 | Absorbing Path Splicing and Reservoir Construction |
| `AddressPartition` | 47 | Address-Indexed Polyadic Partition Families |
| `AddressSpace` | 25 | Polyadic Address Spaces and Approximate Partition Refinement |
| `BlowUp` | 24 | Super-Regular Pairs and the Komlós–Sárközy–Szemerédi Blow-Up Lemma |
| `BlowUpApplications` | 24 | Blow-Up Applications: Dependent Random Choice, Cycle Powers, and Target Restrictions |
| `BlowUpBuffer` | 14 | Blow-Up Lemma: Buffer Selection, Scale Partition, and Parameter Calculus |
| `BlowUpEmbed` | 1 | Blow-Up Lemma: Phase 1 Sequential Embedding of Buffer Neighborhoods |
| `BlowUpProb` | 20 | Master Bad-Event Probability Bound and Deterministic Consequences |
| `BlowUpProof` | 1 | Blow-Up Lemma: Phase 3 Hall Matching and Full Assembly |
| `BlowUpQueue` | 1 | Blow-Up Lemma: Phase 2 Queue-Priority Embedding and Hall Inequalities |
| `BlowUpRestricted` | 3 | Komlós–Sárközy–Szemerédi Blow-Up Lemma with Target Restrictions |
| `BlowUpState` | 120 | Blow-Up Lemma: Embedding State, Candidate Sets, and Combined Potential `Φ` |
| `BlowUpTree` | 63 | Randomized Greedy Embedding Tree and Invariants for the Blow-Up Lemma |
| `BorelKernelRemoval` | 20 | Borel Kernel Removal Lemma on Hierarchical Cantor Towers |
| `BoxEnergy` | 65 | Transversal and Diagonal Box Energy, Extremal Evaluations, and Complement Duality |
| `CodegreeContainer` | 10 | Degree-Free Codegree-Functional Hypergraph Container Step |
| `CompletePartitePacking` | 4 | Complete `r`-Partite Packing Engines |
| `Container` | 37 | Hypergraph Containers: Co-Degree Boundedness, Container Theorem, Corollaries, and Sharpness |
| `ContainerScythe` | 1 | Balogh–Morris–Samotij Hypergraph Container Proof via the Weighted Scythe Algorithm |
| `ContainerTransference` | 54 | Hypergraph Containers: Co-Degree Functional, Iterated Trees, Enumeration, and Sparse Transference |
| `ContainerTree` | 3 | Container Tree |
| `CubeSzemeredi` | 12 | Furstenberg–Katznelson Cube Theorem and 1D Szemerédi via Simplex Removal |
| `DenseBlowupColoring` | 10 | Colorful Lower-Dense Subpairs in Sparse-Uniform Blow-Ups |
| `DiracTightCycle` | 1 | Rödl–Ruciński–Szemerédi Dirac Tight Hamiltonicity Assembly |
| `DirectedRegularity` | 9 | Directed Regularity |
| `DisjointTupleSample` | 4 | Probabilistic Disjoint-Tuple Extraction |
| `DistributionalCoding` | 1 | Conditional Distributional Transform |
| `EquitableComplex` | 46 | Equitable Polyadic Partition Families, Complex Regularity, and Address Bijections |
| `EquitablePartition` | 10 | Equitable Polyadic Partition Refinement, Polyad Slicing, and Slicing-Within-Cells |
| `EquitableWeakRegularity` | 4 | Equitable Weak Hypergraph Regularity |
| `FriezeKannan` | 34 | Stepped Box Predictions, Cut Discrepancy, and Weak Hypergraph Regularity |
| `GlobalRebalancing` | 2 | Local and Global Color Rebalancing for Energy-Stable Polyadic Pairs |
| `HypergraphPathCover` | 1 | Complete `k`-Partite Tiling Cover |
| `HypergraphProof` | 1 | Reduction of `r`-Uniform Hypergraph Removal (`2 ≤ r`) to Partite Removal |
| `HypergraphRemoval` | 10 | Hypergraph Removal Lemma, Graph Removal, Ruzsa–Szemerédi (6, 3), and Behrend Sharpness |
| `InducedRemoval/FiniteQuasirandom` | 3 | Stage-Wise Quasirandom Symmetric Colorings on Finite Product Spaces |
| `InducedRemoval/GridApprox` | 22 | Grid Discretization and Dyadic Approximation on Hypergraphon Cubes |
| `InducedRemoval/LoebCoding` | 3 | Countable Lower Generators and Symmetric Cantor Coding on Loeb Spaces |
| `InducedRemoval/LoebCounting` | 13 | Face `σ`-Algebras and the Loeb Hypergraph Counting Lemma |
| `InducedRemoval/LoebFactor` | 10 | Symmetric Loeb Hypergraph Factor Representation |
| `InducedRemoval/LoebFubini` | 17 | Keisler's Fubini Theorem on Loeb Probability Spaces |
| `InducedRemoval/LoebMeasure` | 59 | Loeb Probability Spaces on Finite-Set Ultraproducts and Hypergraph Counting |
| `InducedRemoval/LoebNoise` | 4 | Symmetric Independent Uniform Noise on Loeb Spaces |
| `InducedRemoval/LoebRosenblatt` | 2 | Symmetric Conditional Rosenblatt Transform on Loeb Spaces |
| `InducedRemoval/RemovalProof` | 4 | Induced Hypergraph Removal via Ultraproduct Loeb Spaces and Template Repair |
| `InducedRemoval/TemplateRepair` | 2 | Discretized Template Repair for Hypergraph Limits |

### Proof of the Abelian-Group Linear-System Removal Lemma

`PaperLib.Combinatorics.HypergraphRegularity.AbelianRemovalProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/AbelianRemovalProof.lean) · 2 public theorems · 0 definitions · 1,100 lines

Proves `Matrix.uniform_abelian_linear_removal_proof` and `Matrix.abelian_linear_removal_proof` (the Král'–Serra–Vena 2013 linear-system removal lemma for finite abelian groups whose order is coprime to `A.minorGcd.natAbs`, with `δ = δ(k, m, ε)` independent of `A` and `G`) in Lean with standard axioms, reducing to `LoebProduct.partite_hypergraph_removal`.

**Public declarations** (extracted from source; the module docstring lists none)

`uniform_abelian_linear_removal_proof`, `abelian_linear_removal_proof`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AbelianRemovalProof (Proof of the Abelian-Group Linear-System Removal Lemma). (2 declarations; Král', Serra & Vena 2009; Green 2005; Gowers 2007)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Král', Serra & Vena 2009](https://doi.org/10.1016/j.jcta.2008.12.003), *A combinatorial proof of the Removal Lemma for Groups*; [Green 2005](https://doi.org/10.1007/s00039-005-0509-8), *A Szemerédi-type regularity lemma in abelian groups, with applications*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*


### Tight Hypergraph Hamiltonicity and Robust Out-Expander Hamiltonicity

`PaperLib.Combinatorics.HypergraphRegularity.AbsorbingHamiltonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/AbsorbingHamiltonicity.lean) · 49 public theorems · 8 definitions · 1,014 lines

This module formalizes tight Hamilton cycles/paths in `k`-uniform hypergraphs, robust out-expanders and directed Hamilton cycles/paths in finite digraphs, the Rödl–Ruciński–Szemerédi Dirac Tight Hamiltonicity Theorem (proved under standard Lean axioms via `DiracTightCycle`), the Kühn–Osthus–Treglown Robust Out-Expander Hamiltonicity Theorem (pure-proof in Lean with standard axioms via absorbing and directed regularity) in the true parameter hierarchy `1 / N₁ ≪ ν ≤ τ ≪ η`, their standard consequences, and base cases under standard Lean axioms and sharpness counterexamples.

**Main declarations**

- `TauCeti.UniformHypergraph.HasTightHamiltonCycle`, `HasTightHamiltonPath`, `Iso.hasTightHamiltonCycle_iff`, `HasTightHamiltonCycle.hasTightHamiltonPath`
- `TauCeti.UniformHypergraph.dirac_tight_hamilton_cycle`: Rödl–Ruciński–Szemerédi Dirac Tight Hamiltonicity Theorem (under standard Lean axioms).
- `TauCeti.UniformHypergraph.dirac_tight_hamilton_cycle_three`, `dirac_tight_hamilton_path`: `k = 3` pair-codegree and tight-path corollaries (under standard Lean axioms).
- `TauCeti.UniformHypergraph.hasTightHamiltonCycle_complete`, `hasTightHamiltonCycle_two_of_dirac`, `exists_nontrivial_hasTightHamiltonCycle_and_not`, `exists_nontrivial_hasTightHamiltonPath_and_not`, `not_dirac_tight_hamilton_cycle_below_half`: base cases under standard Lean axioms, witnesses, and parity-split sharpness.
- `Digraph.robustOutNeighborhood`, `Digraph.IsRobustOutExpander`, `Digraph.not_isRobustOutExpander_of_lt`, `Digraph.HasDirectedHamiltonCycle`, `Digraph.HasDirectedHamiltonPath`, `Digraph.HasDirectedHamiltonCycle.isStronglyConnected`
- `Digraph.robust_out_expander_hamilton_cycle`: Kühn–Osthus–Treglown Robust Out-Expander Hamiltonicity Theorem (theorem under standard Lean axioms).
- `Digraph.robust_out_expander_hamilton_path`, `Digraph.robust_out_expander_strongly_connected`: Hamilton-path and strong-connectivity corollaries (theorems under standard Lean axioms).
- `Digraph.isRobustOutExpander_top_loopless`, `Digraph.hasDirectedHamiltonCycle_top_loopless`, `Digraph.hasDirectedHamiltonPath_top_loopless_fin4`, `Digraph.not_hasDirectedHamiltonPath_bot_fin4`, `Digraph.directedCycle`, `Digraph.hasDirectedHamiltonCycle_cycle`, `Digraph.not_hamilton_of_disjoint_cliques`, `Digraph.not_hamilton_of_zero_inDegree`, `Digraph.not_hamilton_of_tau_gt_eta`: proved in Lean with standard axioms, base cases, witnesses, and sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AbsorbingHamiltonicity (Tight Hypergraph Hamiltonicity and Robust Out-Expander Hamiltonicity). (15 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AbsorbingHamiltonicity (Tight Hypergraph Hamiltonicity and Robust Out-Expander Hamiltonicity). (15 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AbsorbingHamiltonicity (Tight Hypergraph Hamiltonicity and Robust Out-Expander Hamiltonicity). (15 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AbsorbingHamiltonicity (Tight Hypergraph Hamiltonicity and Robust Out-Expander Hamiltonicity). (4 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Rödl, Ruciński & Szemerédi 2008](https://doi.org/10.1007/s00493-008-2295-z), *An approximate Dirac-type theorem for k-uniform hypergraphs*; [Rödl, Ruciński & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.03.007), *Dirac-type conditions for hamiltonian paths and cycles in 3-uniform hypergraphs*; [Kühn, Osthus & Treglown 2009](https://doi.org/10.1016/j.jctb.2009.11.004), *Hamiltonian degree sequences in digraphs*


### Absorbing Path

`PaperLib.Combinatorics.HypergraphRegularity.AbsorbingPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/AbsorbingPath.lean) · 9 public theorems · 0 definitions · 1,040 lines

**Public declarations** (extracted from source; the module docstring lists none)

`head?_ofFn_eq`, `getLast?_ofFn_eq`, `nodup_ofFn_of_inj`, `isChain_ofFn`, `pairwise_ofFn_of_ne`, `chain_flatten_of_links`, `exists_greedy_inj_assign`, `hamilton_equiv_of_cycle_list`, `exists_absorbing_path`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AbsorbingPath (HypergraphRegularity.AbsorbingPath). (9 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Rödl, Ruciński & Szemerédi 2008](https://doi.org/10.1007/s00493-008-2295-z), *An approximate Dirac-type theorem for k-uniform hypergraphs*; [Rödl, Ruciński & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.03.007), *Dirac-type conditions for hamiltonian paths and cycles in 3-uniform hypergraphs*; [Kühn, Osthus & Treglown 2009](https://doi.org/10.1016/j.jctb.2009.11.004), *Hamiltonian degree sequences in digraphs*


### Absorbing Path Splicing and Reservoir Construction

`PaperLib.Combinatorics.HypergraphRegularity.AbsorbingPathSplice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/AbsorbingPathSplice.lean) · 13 public theorems · 4 definitions · 561 lines

Matching, tight-walk splicing, and absorbing chain / reservoir extraction for Dirac Hamiltonicity.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_injective_matching_of_deg`, `listPre`, `listSuf`, `absPre`, `absSuf`, `tightWalk_of_complete_kpartite`, `splice_absorbers_path`, `connect_paths_via_reservoir`, `exists_absorbing_path_and_reservoir`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AbsorbingPathSplice (Absorbing Path Splicing and Reservoir Construction). (13 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Rödl, Ruciński & Szemerédi 2008](https://doi.org/10.1007/s00493-008-2295-z), *An approximate Dirac-type theorem for k-uniform hypergraphs*; [Rödl, Ruciński & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.03.007), *Dirac-type conditions for hamiltonian paths and cycles in 3-uniform hypergraphs*; [Kühn, Osthus & Treglown 2009](https://doi.org/10.1016/j.jctb.2009.11.004), *Hamiltonian degree sequences in digraphs*


### Address-Indexed Polyadic Partition Families

`PaperLib.Combinatorics.HypergraphRegularity.AddressPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/AddressPartition.lean) · 47 public theorems · 22 definitions · 1,488 lines

Flags: 1 formalization caveat

Indexed polyadic partition families (`PartitePartitionFamily k a V`), `a`-labellings, polyads, cells, complexes, bijections, and the inductive construction criterion (`ofAddressIndexed`).

**Public declarations** (extracted from source; the module docstring lists none)

`clusterSetOf`, `crossEdgesOf`, `crossCliquesOf`, `finpartitionOfCluster`, `polyadOfSetAux`, `polyadsAux`, `PartitePartitionFamily`, `IsBounded`, `polyadOfSet`, `polyads`, `cellOfEdge`, `subEdgeOfClusters`, `parts_const_clusterSet`, `polyads_partite`, `complexOfSet`, `Refines`, `Labelling`, `exists_labelling`, `addressOfSet`, `addressOfSet_isSubAddress`, `existsUnique_subset_of_isSubAddress`, `nonemptyAddresses`, `polyadOfAddress`, `cellOfAddress`, `polyadOfAddress_eq_biUnion_cellOfAddress`, `mem_nonemptyAddresses_iff_crossCliques_nonempty`, `polyadOfAddress_bijOn`, `cellOfAddress_bijOn`, `cellOfAddress_partition`, `polyadOfAddress_crossCliques_partition`, `cellOfAddress_refines_polyadOfAddress`, `polyadOfAddress_bijective_of_all_nonempty`, `nonemptyAddresses_eq_univ_of_le_one`, `extendedPolyad`, `extendedPolyad_eq_biUnion_cellOfAddress`, `existsUnique_extendedPolyad`, `complexOfAddress`, `complexOfAddress_faces_eq_of_mem_crossCliques`, `card_polyads_le_of_bounded`, `card_parts_le_of_bounded` …

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AddressPartition (Address-Indexed Polyadic Partition Families). (15 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AddressPartition (Address-Indexed Polyadic Partition Families). (15 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AddressPartition (Address-Indexed Polyadic Partition Families). (15 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AddressPartition (Address-Indexed Polyadic Partition Families). (2 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Rödl, Nagle, Skokan et al. 2005](https://doi.org/10.1073/pnas.0502771102), *The hypergraph regularity method and its applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*


### Polyadic Address Spaces and Approximate Partition Refinement

`PaperLib.Combinatorics.HypergraphRegularity.AddressSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/AddressSpace.lean) · 25 public theorems · 8 definitions · 439 lines

Flags: 2 formalization caveats

Exact and approximate partition refinement (`PartRefines`, `ApproxPartRefines`), canonical polyadic address spaces (`AddressSpace a ℓ r`, `IsSubAddress`, `restrict`), and normalized `L¹`-distance between density functions on polyadic address spaces (`addressDensityDist`).

**Main declarations**

- `TauCeti.PartRefines`, `TauCeti.ApproxPartRefines`, `TauCeti.ApproxPartRefines.trans`
- `TauCeti.AddressSpace`, `TauCeti.IsSubAddress`, `TauCeti.AddressSpace.restrict`, `TauCeti.card_addressSpace`, `TauCeti.addressDensityDist`, `TauCeti.addressDensityDist_le_one`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AddressSpace (Polyadic Address Spaces and Approximate Partition Refinement). (15 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.AddressSpace (Polyadic Address Spaces and Approximate Partition Refinement). (10 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Rödl, Nagle, Skokan et al. 2005](https://doi.org/10.1073/pnas.0502771102), *The hypergraph regularity method and its applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*


### Super-Regular Pairs and the Komlós–Sárközy–Szemerédi Blow-Up Lemma

`PaperLib.Combinatorics.HypergraphRegularity.BlowUp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUp.lean) · 24 public theorems · 1 definitions · 989 lines

This module introduces `(ε, δ)`-super-regular pairs in finite simple graphs, proves the canonical Komlós–Sárközy–Szemerédi bounded-degree Blow-Up Lemma in Lean with standard axioms, derives its standard graph-embedding corollaries, and establishes base cases under standard Lean axioms and hypothesis-sharpness counterexamples.

**Main declarations**

- `SimpleGraph.IsSuperRegular`: `(ε, δ)`-super-regularity of a pair of vertex finsets `(s, t)`.
- `SimpleGraph.IsSuperRegular.le_edgeDensity`: nonempty `(ε, δ)`-super-regular pairs have edge density at least `δ`.
- `SimpleGraph.isSuperRegular_of_complete_between`, `SimpleGraph.IsSuperRegular.isCompleteBetween_of_card_le`: complete-between sufficiency and small-cluster completeness forcing.
- `SimpleGraph.blow_up_lemma`: canonical Komlós–Sárközy–Szemerédi Blow-Up Lemma.
- `SimpleGraph.blow_up_lemma_coloring`, `SimpleGraph.blow_up_lemma_spanning`, `SimpleGraph.blow_up_lemma_equipartite_clique_factor`: coloring, spanning, and equipartite clique-factor corollaries.
- `SimpleGraph.exists_copy_of_complete_between`, `SimpleGraph.exists_copy_of_degree_zero`, `SimpleGraph.exists_copy_of_isSuperRegular_small_clusters`: base cases in Lean with standard axioms.
- `SimpleGraph.not_blow_up_of_isUniform_without_minDegree`, `SimpleGraph.not_blow_up_without_bounded_maxDegree`, `SimpleGraph.not_blow_up_without_isUniform`: sharpness under standard Lean axioms counterexamples.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUp (Super-Regular Pairs and the Komlós-Sárközy-Szemerédi Blow-Up Lemma). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUp (Super-Regular Pairs and the Komlós-Sárközy-Szemerédi Blow-Up Lemma). (9 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Blow-Up Applications: Dependent Random Choice, Cycle Powers, and Target Restrictions

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpApplications` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpApplications.lean) · 24 public theorems · 4 definitions · 963 lines

This module extends `PaperLib.Combinatorics.HypergraphRegularity.BlowUp` with:

1. **Fox–Sudakov Dependent Random Choice (under standard Lean axioms)**: `SimpleGraph.bipartiteCommonNeighbors` and `SimpleGraph.exists_dependent_random_choice`, proved via double-counting over `t`-tuples in `B`, the power-mean inequality, first-moment averaging, and single-vertex deletion per bad `m`-subset.
2. **Spanning cycle powers, clique factors, and cyclic blow-up corollaries (in Lean with standard axioms)**: `SimpleGraph.cyclePowerGraph`, `SimpleGraph.HasSpanningCyclePower`, `SimpleGraph.HasSpanningCliqueFactor` (with positive/negative witnesses on `Fin 4`), the (under standard Lean axioms) divisibility reduction `SimpleGraph.HasSpanningCyclePower.hasSpanningCliqueFactor`, and `SimpleGraph.blow_up_lemma_spanning_cycle_power` / `SimpleGraph.blow_up_lemma_cyclic_clique_factor` derived from `SimpleGraph.blow_up_lemma_restricted`.
3. **KSS Blow-Up Lemma with target restrictions (under standard Lean axioms)**: `SimpleGraph.blow_up_lemma_restricted.{u, v}` (Komlós–Sárközy–Szemerédi 1997, for `κ`-balanced clusters) and its spanning specialization `SimpleGraph.blow_up_lemma_restricted_spanning`.
4. **Base cases and sharpness (under standard Lean axioms) obstructions**: unconditional restricted embeddings for complete-between clusters (`SimpleGraph.exists_copy_restricted_of_complete_between`), degree-zero graphs (`SimpleGraph.exists_copy_restricted_of_degree_zero`), and small clusters (`SimpleGraph.exists_copy_restricted_of_isSuperRegular_small_clusters`), plus sharpness refutations for empty targets (`SimpleGraph.not_blow_up_restricted_of_empty_target`) and large restricted sets (`SimpleGraph.not_blow_up_restricted_of_large_restricted_set`).

**Main declarations**

- `SimpleGraph.bipartiteCommonNeighbors`, `SimpleGraph.exists_dependent_random_choice`
- `SimpleGraph.cyclePowerGraph`, `SimpleGraph.HasSpanningCyclePower`, `SimpleGraph.HasSpanningCliqueFactor`, `SimpleGraph.HasSpanningCyclePower.hasSpanningCliqueFactor`
- `SimpleGraph.blow_up_lemma_spanning_cycle_power`, `SimpleGraph.blow_up_lemma_cyclic_clique_factor`
- `SimpleGraph.blow_up_lemma_restricted`, `SimpleGraph.blow_up_lemma_restricted_spanning`
- `SimpleGraph.exists_copy_restricted_of_complete_between`, `SimpleGraph.exists_copy_restricted_of_degree_zero`, `SimpleGraph.exists_copy_restricted_of_isSuperRegular_small_clusters`
- `SimpleGraph.not_blow_up_restricted_of_empty_target`, `SimpleGraph.not_blow_up_restricted_of_large_restricted_set`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpApplications (Blow-Up Applications: Dependent Random Choice, Cycle Powers, and Target Restrictions). (15 declarations; Fox & Sudakov 2010; Komlós, Sárközy & Szemerédi 1997; Kohayakawa, Łuczak & Rödl 1997)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpApplications (Blow-Up Applications: Dependent Random Choice, Cycle Powers, and Target Restrictions). (9 declarations; Fox & Sudakov 2010; Komlós, Sárközy & Szemerédi 1997; Kohayakawa, Łuczak & Rödl 1997)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Fox & Sudakov 2010](https://doi.org/10.1002/rsa.20344), *Dependent random choice*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Kohayakawa, Łuczak & Rödl 1997](https://doi.org/10.1007/bf01200906), *On K4-free subgraphs of random graphs*


### Blow-Up Lemma: Buffer Selection, Scale Partition, and Parameter Calculus

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpBuffer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpBuffer.lean) · 14 public theorems · 3 definitions · 1,155 lines

This module develops the combinatorial and analytic infrastructure for the proof of `SimpleGraph.blow_up_lemma`:

1. **Uniformity counting**: bad-vertex bounds and small-cluster forcing for `ε`-uniform pairs with lower-bounded edge density.
2. **Scale-tower partition**: pigeonhole gap separating small and large clusters for arbitrary unequal cluster sizes, together with universal small-cluster neighborhoods.
3. **Graph distance balls and buffer selection**: greedy extraction of distance-2 disjoint-neighbor subsets and globally distance-4 independent buffer sets with bounded cross-cluster neighborhood load.
4. **Equal-fiber padding and elementary bounds**: reduction to exact cluster-fiber equality, rational Chernoff/Bernoulli bounds (avoiding `Real.exp`/`Real.log`), decay-with-deletions tracking, and explicit non-circular parameter bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`blowUp_le_edgeDensity`, `blowUp_card_bad_lt`, `blowUp_card_nonneighbors_lt`, `blowUp_isCompleteBetween_of_small`, `blowUp_exists_scale_gap`, `blowUp_card_sdiff_universal_le`, `blowUp_card_touch_le`, `blowUp_exists_disj_nbhd_subset`, `blowUp_exists_buffer`, `blowUp_pad_equal_fibers`, `blowUp_sq_le_two_pow`, `blowUp_bernoulli_half`, `blowUp_decay_sub_step`, `BlowUpParams`, `blowUp_exists_params`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpBuffer (Blow-Up Lemma: Buffer Selection, Scale Partition, and Parameter Calculus). (14 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Blow-Up Lemma: Phase 1 Sequential Embedding of Buffer Neighborhoods

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpEmbed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpEmbed.lean) · 1 public theorems · 5 definitions · 1,345 lines

This module executes Phase 1 of the Komlós–Sárközy–Szemerédi Blow-Up Lemma proof via deterministic Method of Conditional Expectations over `BlowUpState`: it embeds `NB = N_H(BAll)` by processing each buffer vertex `b₀ ∈ BAll` in turn, choosing images for `N_H(b₀)` sequentially to keep the combined potential `Φ = Φ₁₂ + Φ₁₃ + Φ₂ ≤ 3 / 4` non-increasing while maintaining large reservoir candidate sets `candR b₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`blowUp_phase1_complete`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpEmbed (Blow-Up Lemma: Phase 1 Sequential Embedding of Buffer Neighborhoods). (1 declaration; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Master Bad-Event Probability Bound and Deterministic Consequences

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpProb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpProb.lean) · 20 public theorems · 7 definitions · 836 lines

This module formalizes the bad-witness event `BlowUpCfg.badEvent`, proves that its tree expectation from `initState` is strictly less than `1 / 2`, and derives the two deterministic consequences of `¬ badEvent` needed for the Komlós–Sárközy–Szemerédi Blow-Up Lemma:

1. **Timestamped bad witnesses**: `BlowUpCfg.priorNbrs`, `BlowUpCfg.priorSlice`, `BlowUpCfg.sliceAt`, and `BlowUpCfg.isBadWitness`, with exact persistence once `w ∈ σ.dom` and exact one-step characterization when `w = nextVertex σ`.
2. **Product-bound induction (`expVal_all_badWitness_le`)**: for any 3-independent witness family `X ⊆ W_i` and neighbor selector `w`, the expectation that every `u ∈ X` suffers `isBadWitness` is at most `(ε₀ / δ₃) ^ #{u ∈ X | w u ∉ σ.dom}`.
3. **Union bound (`expVal_badEvent_lt_half`)**: summing over `i : Fin r`, `F ⊆ V i`, 3-independent `X ⊆ W_i \ S` of size `x`, and `w ∈ ∏ u : X, N_H(u)` bounds `expVal initState (ind badEvent) < 1 / 2`.
4. **Consequences of `¬ badEvent`**: via the post-`S` invariant `BlowUpCfg.PostSInv` and the timestamp-ordered first-bad-step extractor `exists_badWitness_of_sliceAt_lt`, proves both non-abortion (`not_aborted_of_not_badEvent`) and the medium-set Hall condition on leftover buffer vertices (`medium_hall_of_not_badEvent`).

**Public declarations** (extracted from source; the module docstring lists none)

`stateInd`, `stateInd_of_pos`, `stateInd_of_neg`, `stateInd_nonneg`, `stateInd_le_one`, `stateInd_mono`, `priorNbrs`, `priorSlice`, `sliceAt`, `isBadWitness`, `priorNbrs_step_of_mem`, `priorSlice_step_of_mem`, `isBadWitness_step_of_mem`, `priorNbrs_step_self`, `priorSlice_step_self`, `isBadWitness_step_self`, `expVal_eq_zero_of_not_badWitness`, `expVal_all_badWitness_le`, `badEvent`, `expVal_badEvent_lt_half`, `exists_badWitness_of_sliceAt_lt`, `PostSInv`, `postSInv_of_prefix`, `postSInv_step`, `card_freeCluster_eq_card_unembedded`, `not_aborted_of_not_badEvent`, `medium_hall_of_not_badEvent`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpProb (Master Bad-Event Probability Bound and Deterministic Consequences). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpProb (Master Bad-Event Probability Bound and Deterministic Consequences). (5 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Blow-Up Lemma: Phase 3 Hall Matching and Full Assembly

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpProof.lean) · 1 public theorems · 0 definitions · 464 lines

This module completes the proof of the Komlós–Sárközy–Szemerédi Blow-Up Lemma by:

1. Finishing the buffer vertices `B_i` of every large cluster via Hall's Marriage Theorem in three regimes (small subsets via reservoir candidates, medium subsets via `Φ₁₂`, large subsets via `Φ₁₃`), and combining the large-cluster embedding with direct injections on small clusters.
2. Constructing `BlowUpEnv` from equal-fiber padded data via the scale-tower gap, distance-4 buffer, and deterministic reservoir, proving `SimpleGraph.blow_up_lemma_proof`.

**Public declarations** (extracted from source; the module docstring lists none)

`blow_up_lemma_proof`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpProof (Blow-Up Lemma: Phase 3 Hall Matching and Full Assembly). (1 declaration; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Blow-Up Lemma: Phase 2 Queue-Priority Embedding and Hall Inequalities

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpQueue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpQueue.lean) · 1 public theorems · 4 definitions · 1,037 lines

This module executes Phase 2 of the Komlós–Sárközy–Szemerédi Blow-Up Lemma proof starting from the Phase 1 state produced by `blowUp_phase1_complete`:

1. **Phase 2**: embeds `HRest = HMain \ NB` one vertex at a time, giving strict priority to the shrinking-candidate queue `Q`. Using the combined potential `Φ ≤ 3 / 4 < 1` and `InvHit`, we prove `Qhist ∩ X i` stays strictly smaller than `cQ * n i`, guaranteeing every unembedded vertex maintains a candidate set of size at least `σ₂ * n i`.
2. **Hall inequalities (`blowUp_embed_main`)**: extracts the three bipartite expansion inequalities for the buffer sets `B i` (`i ∈ Large`) from `candR`, `Φ₁₂ ≤ 3 / 4`, and `Φ₁₃ ≤ 3 / 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`blowUp_embed_main`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpQueue (Blow-Up Lemma: Phase 2 Queue-Priority Embedding and Hall Inequalities). (1 declaration; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Komlós–Sárközy–Szemerédi Blow-Up Lemma with Target Restrictions

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpRestricted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpRestricted.lean) · 3 public theorems · 1 definitions · 1,039 lines

This module completes the pure-proof under standard Lean axioms of the Komlós–Sárközy–Szemerédi Blow-Up Lemma with target restrictions (`κ`-balanced formulation):

1. **Buffer Hall matching and gluing (`BlowUpCfg.exists_restricted_copy_of_cfg`)**: given a halted state `σ` satisfying `EmbedInv`, `PostSInv`, `¬ badEvent x`, and `¬ bufDegFailEvent K`, verifies Hall's condition on `(B0 ∩ W_i \ σ.dom, freeCluster σ i)` across the small, medium, and large subset regimes, extracts an injective buffer assignment per cluster via Hall's Marriage Theorem, and glues it with `σ.val` into a restricted copy `φ : H.Copy G`.
2. **Asymptotic exact-fiber theorem (`blow_up_exact_asymptotic`)**: constructs explicit quantitative parameters `(ε₀, α₀, n₀)` for `1 ≤ r`, `1 ≤ Δ`, `0 < δ ≤ 1`, `0 < γ ≤ 1`, `1 ≤ κ`, builds a distance-4 separated buffer set via `exists_buffer_family`, invokes `expVal_badEvent_lt_half`, `expVal_bufDegFail_lt_half`, and `exists_good_halted_state`, and finishes via `exists_restricted_copy_of_cfg`.
3. **Full restricted Blow-Up Lemma (`blow_up_lemma_restricted_proved`)**: handles all edge cases (`r = 0`, `Δ = 0`, `1 < δ`, `1 < γ`), discharges small clusters via `IsSuperRegular.isCompleteBetween_of_card_le` and `exists_copy_restricted_of_complete_hall`, and reduces large clusters to exact fibers via `reduce_to_exact_fibers`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_restricted_copy_of_cfg`, `blow_up_exact_asymptotic`, `blow_up_lemma_restricted_proved`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpRestricted (Komlós-Sárközy-Szemerédi Blow-Up Lemma with Target Restrictions). (3 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Blow-Up Lemma: Embedding State, Candidate Sets, and Combined Potential `Φ`

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpState.lean) · 120 public theorems · 38 definitions · 1,306 lines

Flags: 8 formalization caveats

This module defines the embedding environment `BlowUpEnv`, partial-embedding state `BlowUpState`, the single-vertex update `stepCore`, core invariants `InvBasic` and `InvHit`, and the combined potential `Φ = Φ₁₂ + Φ₁₃ + Φ₂` together with its initial bound `Φ(init) ≤ 3 / 4` and its general one-step `Φ₂` supermartingale inequality.

**Public declarations** (extracted from source; the module docstring lists none)

`BlowUpEnv`, `BlowUpState`, `M`, `n`, `Large`, `X`, `Touch`, `U`, `BAll`, `HLarge`, `HMain`, `NB`, `HRest`, `k'`, `p₂`, `TSet`, `SSet`, `T12Set`, `candFull`, `used`, `free`, `cand`, `candR`, `badSet`, `isHit`, `M_eq`, `n_eq`, `card_X_eq`, `mem_X_iff`, `mem_Large_iff`, `mem_Touch_iff`, `mem_U_iff`, `mem_H_main_iff`, `mem_NB_iff`, `mem_H_rest_iff`, `k'_eq`, `p2_eq`, `mem_TSet_iff`, `mem_SSet_iff`, `mem_T12Set_iff` …

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpState (HypergraphRegularity.BlowUpState). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpState (HypergraphRegularity.BlowUpState). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpState (HypergraphRegularity.BlowUpState). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpState (HypergraphRegularity.BlowUpState). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpState (HypergraphRegularity.BlowUpState). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpState (HypergraphRegularity.BlowUpState). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpState (HypergraphRegularity.BlowUpState). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpState (HypergraphRegularity.BlowUpState). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Randomized Greedy Embedding Tree and Invariants for the Blow-Up Lemma

`PaperLib.Combinatorics.HypergraphRegularity.BlowUpTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BlowUpTree.lean) · 63 public theorems · 21 definitions · 1,279 lines

Flags: 2 formalization caveats

This module formalizes the state space, deterministic invariants, early queue-free guarantee, and finite probability tree expectation operator for the Komlós–Sárközy–Szemerédi Blow-Up Lemma with target restrictions:

1. **Embedding state and configuration**: `SimpleGraph.EmbedState` and `SimpleGraph.BlowUpCfg` package the partial embedding (`dom`, `val`, `stepNum`, `enteredQ`) and the priority ordering `sList ++ bList.flatMap nbBlock ++ bulkList` on `V(H) \ B0`.
2. **Candidate sets and transition step**: `BlowUpCfg.initCand`, `BlowUpCfg.cand`, `BlowUpCfg.freeCluster`, `BlowUpCfg.availCand`, `BlowUpCfg.goodChoices`, `BlowUpCfg.nextVertex`, and `BlowUpCfg.step`, together with exact one-step update formulas.
3. **Closed-form deterministic invariant (`BlowUpCfg.EmbedInv`)**: maintains partial copy validity, `stepNum` injectivity, buffer separation (`dom ∩ B0 ⊆ enteredQ`), queue-free and in-queue available-candidate bounds, and the global early-phase lower bound. Implies `#(goodChoices σ v) ≥ δ₃ * #(V (c v)) > 0` before halting and `enteredQ = ∅` throughout the entire `S ∪ N_H(B0)` prefix.
4. **Finite tree expectation (`BlowUpCfg.expVal`)**: recursive averaging over `goodChoices`, monotonicity, linearity, and reachable halted-state extraction (`exists_halted_of_expVal_lt`).

**Public declarations** (extracted from source; the module docstring lists none)

`EmbedState`, `EmbedState.activeQ`, `firstIn`, `firstIn_mem`, `firstIn_eq_getElem`, `BlowUpCfg`, `nbB0`, `nbList`, `order`, `initCand`, `cand`, `freeCluster`, `availCand`, `goodChoices`, `isHalted`, `remOrder`, `defaultA`, `defaultB`, `nextVertex`, `initState`, `step`, `initState_dom`, `initState_enteredQ`, `step_dom`, `step_val`, `step_stepNum`, `order_def`, `nbList_def`, `initCand_of_mem`, `initCand_of_notMem`, `mem_cand_iff`, `freeCluster_def`, `mem_freeCluster_iff`, `availCand_def`, `mem_availCand_iff`, `mem_step_enteredQ_iff`, `mem_nbB0_iff`, `mem_nbList_iff`, `disjoint_S_B0`, `disjoint_S_nbB0` …

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpTree (Randomized Greedy Embedding Tree and Invariants for the Blow-Up Lemma). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpTree (Randomized Greedy Embedding Tree and Invariants for the Blow-Up Lemma). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpTree (Randomized Greedy Embedding Tree and Invariants for the Blow-Up Lemma). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpTree (Randomized Greedy Embedding Tree and Invariants for the Blow-Up Lemma). (15 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BlowUpTree (Randomized Greedy Embedding Tree and Invariants for the Blow-Up Lemma). (3 declarations; Komlós, Sárközy & Szemerédi 1997; Komlós, Sárközy & Szemerédi 1998)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Komlós, Sárközy & Szemerédi 1998](https://doi.org/10.1002/(sici)1098-2418(199805)12:3<297::aid-rsa5>3.0.co;2-q), *An algorithmic version of the blow-up lemma*


### Borel Kernel Removal Lemma on Hierarchical Cantor Towers

`PaperLib.Combinatorics.HypergraphRegularity.BorelKernelRemoval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BorelKernelRemoval.lean) · 20 public theorems · 20 definitions · 1,089 lines

This module proves the infinitary Borel kernel removal lemma on finite hierarchical towers of Markov kernels valued in the Cantor space `ℕ → Bool`, which serves as the measure-theoretic core of the partite hypergraph simplex removal lemma and `Matrix.abelian_linear_removal`.

**Main definitions**

- `ProbabilityTheory.piKernel`: finite product of Markov kernels into `ι → (ℕ → Bool)`.
- `ProbabilityTheory.SubIdx`, `ProbabilityTheory.SubIdxOf`, `ProbabilityTheory.LevelIdx`, `ProbabilityTheory.StrictSub`: index types for a hierarchical `d`-level Cantor tower on `Fin m`.
- `ProbabilityTheory.towerMeasure`: inductively constructed probability measure on a `d`-level hierarchical Markov-kernel tower.

**Main results**

- `ProbabilityTheory.measure_cantor_density_bad_eq_zero`: dyadic cylinder Lebesgue density lemma for arbitrary finite Borel measures on `ι → (ℕ → Bool)`.
- `ProbabilityTheory.borel_kernel_removal`: if a finite family of measurable subsets depending on coordinate cones `T ⊆ e` (`e ∈ K`) has zero intersection measure in a `d`-level Markov-kernel tower, then removing a tower-null measurable subset from each cone leaves an empty intersection.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BorelKernelRemoval (Borel Kernel Removal Lemma on Hierarchical Cantor Towers). (15 declarations; Elek & Szegedy 2012; Loeb 1975)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BorelKernelRemoval (Borel Kernel Removal Lemma on Hierarchical Cantor Towers). (5 declarations; Elek & Szegedy 2012; Loeb 1975)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*


### Transversal and Diagonal Box Energy, Extremal Evaluations, and Complement Duality

`PaperLib.Combinatorics.HypergraphRegularity.BoxEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/BoxEnergy.lean) · 65 public theorems · 4 definitions · 762 lines

Flags: 2 formalization caveats

This module develops the box-density, complement, and partition-energy calculus for finite `r`-uniform hypergraphs (`TauCeti.UniformHypergraph r V`):

1. **Box-edge injectivity, coordinate symmetry, and singleton boxes**: injectivity of every edge-forming tuple in `H.boxEdges A`, invariance of `#(H.boxEdges A)` and `H.boxDensity A` under coordinate permutations `Equiv.Perm (Fin r)`, characterization of homomorphisms out of `complete r (Fin r)`, and indicator evaluation on singleton boxes `i ↦ {x i}`.
2. **Complement hypergraphs and ordered edge fractions**: the complement `r`-uniform hypergraph `H.compl`, involution and empty/complete duality, edge-count and edge-density complementation, disjoint-box edge partition and box-density complementation `H.compl.boxDensity A = 1 - H.boxDensity A`, and the global ordered edge fraction `H.orderedEdgeFraction` together with its `r! * #H.edges / |V|ʳ` formula, agreement with `(complete r (Fin r)).homDensity H`, and comparison `H.orderedEdgeFraction ≤ H.edgeDensity`.
3. **Orthogonal transversal–diagonal split of size-weighted box energy**: decomposition of `H.weightedEnergy P` into `H.transversalWeightedEnergy P` (injective cell assignments) and `H.diagWeightedEnergy P` (non-injective cell assignments), vanishing at `⊤` (for `2 ≤ r`) and `⊥`, and the cell-size bound `H.diagWeightedEnergy P ≤ (r.choose 2 : ℝ) * m / Fintype.card V` when every part of `P` has size at most `m`.
4. **Extremal partition energies, sandwich bounds, Popoviciu `1 / 4` range law, and witnesses**: exact evaluations `H.weightedEnergy ⊤ = (H.orderedEdgeFraction : ℝ) ^ 2` and `H.weightedEnergy ⊥ = H.orderedEdgeFraction`, global sandwich inequalities across all vertex partitions, the Popoviciu `1 / 4` bound on `H.weightedEnergy Q - H.weightedEnergy P`, concrete evaluations on `complete 3 (Fin 3)`, and `[Nontrivial V]` witnesses on `complete 2 V`.

**Main declarations**

- `TauCeti.UniformHypergraph.compl`: the complement `r`-uniform hypergraph with edges `univ.powersetCard r \ H.edges`.
- `TauCeti.UniformHypergraph.orderedEdgeFraction`: the global box density `H.boxDensity fun _ ↦ univ` in `ℚ`.
- `TauCeti.UniformHypergraph.transversalWeightedEnergy`, `TauCeti.UniformHypergraph.diagWeightedEnergy`: the injective and non-injective components of `H.weightedEnergy P`.
- `TauCeti.UniformHypergraph.card_boxEdges_comp_perm`, `TauCeti.UniformHypergraph.boxDensity_comp_perm`: coordinate permutation symmetry of box counts and box densities.
- `TauCeti.UniformHypergraph.card_boxEdges_univ`, `TauCeti.UniformHypergraph.orderedEdgeFraction_eq_div`, `TauCeti.UniformHypergraph.orderedEdgeFraction_eq_homDensity`, `TauCeti.UniformHypergraph.orderedEdgeFraction_le_edgeDensity`: full-box edge count, rational formula, homomorphism-density bridge, and comparison with unordered edge density.
- `TauCeti.UniformHypergraph.edgeDensity_compl`, `TauCeti.UniformHypergraph.boxDensity_compl`: global and pairwise-disjoint box-density complementation.
- `TauCeti.UniformHypergraph.weightedEnergy_eq_transversalWeightedEnergy_add_diagWeightedEnergy`, `TauCeti.UniformHypergraph.diagWeightedEnergy_le_of_card_le`: orthogonal split and cell-size upper bound on diagonal box energy.
- `TauCeti.UniformHypergraph.weightedEnergy_top`, `TauCeti.UniformHypergraph.weightedEnergy_bot`, `TauCeti.UniformHypergraph.orderedEdgeFraction_sq_le_weightedEnergy`, `TauCeti.UniformHypergraph.weightedEnergy_le_orderedEdgeFraction`, `TauCeti.UniformHypergraph.weightedEnergy_bot_sub_weightedEnergy_top_le_quarter`, `TauCeti.UniformHypergraph.weightedEnergy_sub_le_quarter`: extremal partition energies, global sandwich bounds, and Popoviciu quarter-gap bounds.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BoxEnergy (Transversal and Diagonal Box Energy, Extremal Evaluations, and Complement Duality). (15 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BoxEnergy (Transversal and Diagonal Box Energy, Extremal Evaluations, and Complement Duality). (15 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BoxEnergy (Transversal and Diagonal Box Energy, Extremal Evaluations, and Complement Duality). (15 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BoxEnergy (Transversal and Diagonal Box Energy, Extremal Evaluations, and Complement Duality). (15 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.BoxEnergy (Transversal and Diagonal Box Energy, Extremal Evaluations, and Complement Duality). (5 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*


### Degree-Free Codegree-Functional Hypergraph Container Step

`PaperLib.Combinatorics.HypergraphRegularity.CodegreeContainer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/CodegreeContainer.lean) · 10 public theorems · 20 definitions · 1,281 lines

Flags: 1 formalization caveat

This module proves the Saxton–Thomason (2015) / Morris–Saxton (2016, Theorem 4.2) codegree-functional hypergraph container step theorem under standard Lean axioms (without any maximum-degree `Δ_1` assumption) for every uniformity `r ≥ 2`:

1. **Unscaled codegree functional (`unscaledCodegreeFunctional`)**: `δ(H, τ) = (1 / #H.edges) * ∑ j ∈ Icc 2 r, (1 / τ ^ (j - 1)) * ∑ v, d_H^{(j)}(v)`, together with its definitional unfolding, nonnegativity, `mapEquiv` invariance, exact scaling relation to `H.codegreeFunctional τ`, and maximum-codegree upper bounds for general `r` and `r = 4`.
2. **Degree-normalized weighted scythe algorithm**: an induction on uniformity `r ≥ 1` over real-weighted `r`-uniform hypergraphs using subset-dependent saturation thresholds `D(T) = τ * w.codegree T`, avoiding any pointwise `Δ_1` or global `Δ_j` hypothesis while preserving the oracle-replay property.
3. **Codegree-functional container step theorem**: `exists_container_family_of_unscaledCodegreeFunctional` for all `r ≥ 2` and its `4`-uniform specialization `exists_container_family_four_uniform`, yielding a container family `𝒞` with `#𝒞 ≤ exp (τ * log (1 / τ) * |V| / δ)` and `#(H.induce C).edges ≤ (1 - δ) * #H.edges` for all `C ∈ 𝒞`.
4. **Concrete witnesses**: exact evaluation and non-vacuity witness on `complete 2 (Fin 4)`.

**Main declarations**

- `TauCeti.UniformHypergraph.unscaledCodegreeFunctional`, `TauCeti.UniformHypergraph.unscaledCodegreeFunctional_def`, `TauCeti.UniformHypergraph.unscaledCodegreeFunctional_nonneg`, `TauCeti.UniformHypergraph.unscaledCodegreeFunctional_mapEquiv`, `TauCeti.UniformHypergraph.unscaledCodegreeFunctional_eq_mul_codegreeFunctional`, `TauCeti.UniformHypergraph.unscaledCodegreeFunctional_le_sum_maxCodegree`, `TauCeti.UniformHypergraph.unscaledCodegreeFunctional_four_le`
- `TauCeti.UniformHypergraph.exists_container_family_of_unscaledCodegreeFunctional`, `TauCeti.UniformHypergraph.exists_container_family_four_uniform`
- `TauCeti.UniformHypergraph.unscaledCodegreeFunctional_complete_two_fin_four`, `TauCeti.UniformHypergraph.exists_nontrivial_unscaledCodegreeFunctional_witness`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.CodegreeContainer (Degree-Free Codegree-Functional Hypergraph Container Step). (10 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Balogh, Morris & Samotij 2014](https://doi.org/10.1090/s0894-0347-2014-00816-x), *Independent sets in hypergraphs*; [Saxton & Thomason 2015](https://doi.org/10.1007/s00222-014-0562-8), *Hypergraph containers*


### Complete `r`-Partite Packing Engines

`PaperLib.Combinatorics.HypergraphRegularity.CompletePartitePacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/CompletePartitePacking.lean) · 4 public theorems · 0 definitions · 318 lines

Erdős `K_r(M)` supersaturation, almost-perfect matchings, and greedy regular-box packing.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_complete_rpartite_of_dense`, `exists_almost_perfect_matching`, `exists_perm_of_image_eq`, `exists_greedy_kpartite_packing`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.CompletePartitePacking (Complete r-Partite Packing Engines). (4 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Rödl, Ruciński & Szemerédi 2008](https://doi.org/10.1007/s00493-008-2295-z), *An approximate Dirac-type theorem for k-uniform hypergraphs*; [Rödl, Ruciński & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.03.007), *Dirac-type conditions for hamiltonian paths and cycles in 3-uniform hypergraphs*; [Kühn, Osthus & Treglown 2009](https://doi.org/10.1016/j.jctb.2009.11.004), *Hamiltonian degree sequences in digraphs*


### Hypergraph Containers: Co-Degree Boundedness, Container Theorem, Corollaries, and Sharpness

`PaperLib.Combinatorics.HypergraphRegularity.Container` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/Container.lean) · 37 public theorems · 5 definitions · 1,168 lines

This module establishes the Balogh–Morris–Samotij / Saxton–Thomason hypergraph container method over `TauCeti.UniformHypergraph` (`PaperLib.Combinatorics.Hypergraph.Uniform`):

1. **Co-degree boundedness (`IsCodegreeBounded`)**: proved under standard Lean axioms, definition and calculus (`isCodegreeBounded_def`, `isCodegreeBounded_iff`, `IsCodegreeBounded.mono_const`, `IsCodegreeBounded.mono_tau`, `isCodegreeBounded_empty`, `codegree_le_one_of_card_eq`, `codegree_complete`, `IsCodegreeBounded.one_le_mul_card_pow`), `SimpleGraph.toUniformHypergraph` bridges and `isCodegreeBounded_toUniformHypergraph`, decidability of `IsStrongIndep`, and nontrivial positive/negative witnesses on `Fin 4`.
2. **Hypergraph container theorem (`hypergraph_container`)**: the universe-polymorphic Balogh–Morris–Samotij (2015) / Saxton–Thomason (2015) fingerprint-form hypergraph container theorem, proved under standard Lean axioms via the deterministic weighted scythe algorithm in `PaperLib.Combinatorics.HypergraphRegularity.ContainerScythe`.
3. **Container corollaries**: the bounded container-family theorem (`exists_container_family`), supersaturation-to-independent-set counting (`card_isStrongIndep_le_of_supersaturation`), and the simple-graph maximum-degree container corollary (`SimpleGraph.exists_container_family_of_maxDegree`).
4. **Base cases (under standard Lean axioms)**: exact zero-edge container theorems for `1`-uniform hypergraphs (`exists_container_one_uniform`), complete `r`-uniform hypergraphs (`exists_container_complete` with explicit `C = r * max 1 K`), and complete `r`-partite `r`-uniform hypergraphs (`completePartite`, `exists_container_completePartite`).
5. **Sharpness (under standard Lean axioms) and hypothesis-necessity counterexamples**: the `m`-edge perfect matching `matchingHypergraph` (`3 ^ m` strong independent sets, `3 ^ (m - k) ≤ #𝒞 * 2 ^ (m - k)` for any `k`-edge container family, and `not_container_without_codegree_bound` refuting the container theorem when the `ℓ = 2` co-degree condition is dropped) and the balanced complete bipartite graph `completeBipartite` (`bipartite_container_size_sharpness` proving `2 ≤ #𝒞` and `∃ A ∈ 𝒞, m ≤ #A` on `K_{m, m}`).

**Main declarations**

- `TauCeti.UniformHypergraph.IsCodegreeBounded`, `isCodegreeBounded_def`, `isCodegreeBounded_iff`, `IsCodegreeBounded.mono_const`, `IsCodegreeBounded.mono_tau`, `isCodegreeBounded_empty`, `codegree_le_one_of_card_eq`, `codegree_complete`, `IsCodegreeBounded.one_le_mul_card_pow`, `isCodegreeBounded_toUniformHypergraph`, `exists_nontrivial_isCodegreeBounded_and_not_isCodegreeBounded`
- `SimpleGraph.card_edges_toUniformHypergraph`, `SimpleGraph.degree_toUniformHypergraph`, `SimpleGraph.isStrongIndep_toUniformHypergraph_iff`, `SimpleGraph.card_edges_induce_toUniformHypergraph`
- `TauCeti.UniformHypergraph.hypergraph_container`
- `TauCeti.UniformHypergraph.exists_container_family`, `TauCeti.UniformHypergraph.card_isStrongIndep_le_of_supersaturation`, `SimpleGraph.exists_container_family_of_maxDegree`
- `TauCeti.UniformHypergraph.exists_container_one_uniform`, `TauCeti.UniformHypergraph.exists_container_complete`, `TauCeti.UniformHypergraph.completePartite`, `TauCeti.UniformHypergraph.exists_container_completePartite`
- `TauCeti.UniformHypergraph.matchingHypergraph`, `TauCeti.UniformHypergraph.card_isStrongIndep_matchingHypergraph`, `TauCeti.UniformHypergraph.card_container_family_matching_ge`, `TauCeti.UniformHypergraph.matchingHypergraph_not_container_of_degree_only`, `TauCeti.UniformHypergraph.not_container_without_codegree_bound`, `TauCeti.UniformHypergraph.completeBipartite`, `TauCeti.UniformHypergraph.bipartite_container_size_sharpness`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.Container (Hypergraph Containers: Co-Degree Boundedness, Container Theorem, Corollaries, and Sharpness). (15 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.Container (Hypergraph Containers: Co-Degree Boundedness, Container Theorem, Corollaries, and Sharpness). (15 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.Container (Hypergraph Containers: Co-Degree Boundedness, Container Theorem, Corollaries, and Sharpness). (7 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Balogh, Morris & Samotij 2014](https://doi.org/10.1090/s0894-0347-2014-00816-x), *Independent sets in hypergraphs*; [Saxton & Thomason 2015](https://doi.org/10.1007/s00222-014-0562-8), *Hypergraph containers*


### Balogh–Morris–Samotij Hypergraph Container Proof via the Weighted Scythe Algorithm

`PaperLib.Combinatorics.HypergraphRegularity.ContainerScythe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/ContainerScythe.lean) · 1 public theorems · 19 definitions · 1,450 lines

This module proves the fingerprint-form Balogh–Morris–Samotij hypergraph container theorem (`TauCeti.UniformHypergraph.exists_hypergraph_container`) under standard Lean axioms by induction on the uniformity `r ≥ 1` over real-weighted `r`-uniform hypergraphs:

1. **Weighted hypergraph calculus**: `WeightedHypergraph`, total weight, codegrees, induced restrictions, handshaking (`sum_codegree_powersetCard`, `sum_codegree_singleton`), and exact embedding of simple `TauCeti.UniformHypergraph` instances.
2. **Replayable container iteration**: any single-step constant-fraction container theorem with the oracle-replay property (`f I ⊆ T ⊆ I → f T = f I ∧ g T = g I`) iterates to an arbitrary edge-density threshold `ε > 0` using a single combined fingerprint `Finset V`.
3. **Deterministic weighted scythe algorithm**: restricting to high-degree vertices `Vhigh` and iteratively querying maximum-degree vertices builds an auxiliary `r`-uniform weighted hypergraph whose codegrees stay bounded by `2 * K * τ ^ ℓ * ‖w‖ / |V|`, yielding either a direct vertex-deletion container or a `(K', τ)`-codegree bounded `r`-uniform subproblem for the induction hypothesis.

**Main declarations**

- `TauCeti.UniformHypergraph.exists_hypergraph_container`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.ContainerScythe (Balogh-Morris-Samotij Hypergraph Container Proof via the Weighted Scythe Algorithm). (1 declaration; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Balogh, Morris & Samotij 2014](https://doi.org/10.1090/s0894-0347-2014-00816-x), *Independent sets in hypergraphs*; [Saxton & Thomason 2015](https://doi.org/10.1007/s00222-014-0562-8), *Hypergraph containers*


### Hypergraph Containers: Co-Degree Functional, Iterated Trees, Enumeration, and Sparse Transference

`PaperLib.Combinatorics.HypergraphRegularity.ContainerTransference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/ContainerTransference.lean) · 54 public theorems · 17 definitions · 1,347 lines

Flags: 5 formalization caveats

Saxton–Thomason co-degree functional, balanced supersaturation, iterated container trees, asymptotic `ℱ`-free hypergraph enumeration, and log-free sparse random transference over `TauCeti.UniformHypergraph`, deriving all container corollaries solely from the existing `TauCeti.UniformHypergraph.hypergraph_container` pillar (`Container.lean`) at `ε = 1 / 2`.

**Main declarations**

- `TauCeti.UniformHypergraph.avgDegree`, `maxCodegree`, `vertexMaxCodegree`, `normalizedCodegreeSum`, `codegreeFunctional`, `*_mapEquiv`, `continuousOn_codegreeFunctional`, `strictAntiOn_codegreeFunctional`, `codegreeFunctional_le_of_maxCodegree_le`, `isCodegreeBounded_of_maxCodegree_le`
- `TauCeti.UniformHypergraph.powersetLe`, `containerTreeDepth`, `IsBalancedSupersaturated`, `IsDisjointIncrementTuple`, `card_shrunk_container_le`, `sum_powersetLe_pow_le_exp`, `sum_disjointIncrement_mul_le`, `sum_bernoulliWeight_disjoint_mgf`, `bernoulliWeight_containerCell_le`, `ofEdgeSubset`, `IsFree`, `freeHypergraphs`, `turanNumber`, `turanDensity`, `largeIsStrongIndepProb`
- `TauCeti.UniformHypergraph.exists_stepContainer`, `exists_iteratedContainerTree`, `card_isStrongIndep_le_of_isBalancedSupersaturated`, `tendsto_log_card_freeHypergraphs_of_supersaturation`, `largeIsStrongIndepProb_le`
- `TauCeti.UniformHypergraph.exists_nontrivial_{codegreeFunctional_witness, isBalancedSupersaturated_and_not,isDisjointIncrementTuple_and_not,isFree_and_not}`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.ContainerTransference (Hypergraph Containers: Co-Degree Functional, Iterated Trees, Enumeration, and Sparse Transference). (15 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.ContainerTransference (Hypergraph Containers: Co-Degree Functional, Iterated Trees, Enumeration, and Sparse Transference). (15 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.ContainerTransference (Hypergraph Containers: Co-Degree Functional, Iterated Trees, Enumeration, and Sparse Transference). (15 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.ContainerTransference (Hypergraph Containers: Co-Degree Functional, Iterated Trees, Enumeration, and Sparse Transference). (9 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Balogh, Morris & Samotij 2014](https://doi.org/10.1090/s0894-0347-2014-00816-x), *Independent sets in hypergraphs*; [Saxton & Thomason 2015](https://doi.org/10.1007/s00222-014-0562-8), *Hypergraph containers*


### Container Tree

`PaperLib.Combinatorics.HypergraphRegularity.ContainerTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/ContainerTree.lean) · 3 public theorems · 2 definitions · 364 lines

Weighted hypergraph container theorem and disjoint-increment container tree.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_weightedContainer`, `exists_uniformHypergraph_container`, `exists_disjointContainerTree`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.ContainerTree (Weighted hypergraph container theorem and disjoint-increment container tree.). (3 declarations; Balogh, Morris & Samotij 2014; Saxton & Thomason 2015)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Balogh, Morris & Samotij 2014](https://doi.org/10.1090/s0894-0347-2014-00816-x), *Independent sets in hypergraphs*; [Saxton & Thomason 2015](https://doi.org/10.1007/s00222-014-0562-8), *Hypergraph containers*


### Furstenberg–Katznelson Cube Theorem and 1D Szemerédi via Simplex Removal

`PaperLib.Combinatorics.HypergraphRegularity.CubeSzemeredi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/CubeSzemeredi.lean) · 12 public theorems · 9 definitions · 931 lines

This module defines homothetic $k^m$-cubes (`Finset.HasHomotheticCube`) inside finite subsets of $\mathbb{N}^m$, proves the Furstenberg–Katznelson cube theorem (`Finset.furstenberg_katznelson_cube`) under standard Lean axioms directly from the Loeb-space hypergraph simplex removal lemma (`HypergraphRegularity.Loeb.simplex_removal_fin`), and derives the 1D finitary Szemerédi theorem for all progression lengths $k \ge 1$ (`Nat.szemeredi_arithProg_of_cube`).

**Main declarations**

- `Finset.HasHomotheticCube`, `Finset.hasHomotheticCube_def`, `Finset.hasHomotheticCube_iff`, `Finset.HasHomotheticCube.mono_subset`, `Finset.HasHomotheticCube.mono_side`, `Finset.HasHomotheticCube.of_one`, `Finset.hasHomotheticCube_empty`, `Finset.hasHomotheticCube_one_iff_arithProg`: homothetic cube predicate and its basic API.
- `Finset.hasHomotheticCube_full_box`, `Finset.not_hasHomotheticCube_lShape`, `Finset.not_hasHomotheticCube_empty_one`: benchmark positive and negative witnesses.
- `Finset.furstenberg_katznelson_cube`: Furstenberg–Katznelson homothetic cube theorem in $\mathbb{N}^m$ derived under standard Lean axioms via $(K - 1)$-uniform $K$-simplex removal ($K = k^m$).
- `Nat.szemeredi_arithProg_of_cube`: Szemerédi's theorem on `Finset.Icc 1 N` for all $k \ge 1$, obtained by specializing `Finset.furstenberg_katznelson_cube` to $m = 1$.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.CubeSzemeredi (Furstenberg-Katznelson Cube Theorem and 1D Szemerédi via Simplex Removal). (12 declarations; Furstenberg & Katznelson 1978; Gowers 2007; Rödl, Nagle, Skokan et al. 2005)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Furstenberg & Katznelson 1978](https://doi.org/10.1007/bf02790016), *An ergodic Szemerédi theorem for commuting transformations*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Rödl, Nagle, Skokan et al. 2005](https://doi.org/10.1073/pnas.0502771102), *The hypergraph regularity method and its applications*


### Colorful Lower-Dense Subpairs in Sparse-Uniform Blow-Ups

`PaperLib.Combinatorics.HypergraphRegularity.DenseBlowupColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/DenseBlowupColoring.lean) · 10 public theorems · 5 definitions · 1,375 lines

This module develops multicolor one-sided lower-dense subpair extraction on bipartite `(λ, p)`-sparse-uniform pairs following Conlon, Nenadov, and Trujić (*Adv. Comb.* 2022) and Kohayakawa and Rödl (*Combinatorica* 2003), proves logarithmic expected-degree lower bounds and matching-base blow-up extraction, establishes multiplicative Chernoff concentration for bipartite `(λ, p)`-sparse-uniformity in `SimpleGraph.binomialRandom`, and proves `k = 1` density inheritance and `1 / k` color-density ceiling sharpness witnesses under standard Lean axioms.

**Main declarations**

- Single-edge `k`-colored lower-dense extraction (`namespace SimpleGraph`, standard Lean axioms): `SimpleGraph.exists_monochromatic_isLowerDensePair_of_bipartiteSparseUniform_le`.
- Blow-up cluster scaling, expected-degree lower bounds, and matching-base blow-up extraction (`namespace SimpleGraph`, standard Lean axioms): `SimpleGraph.card_eq_inv_mul_of_dvd`, `SimpleGraph.IsBipartiteSparseUniform.log_div_sixteen_le_mul`, `SimpleGraph.exists_blowup_edgeLabeling_isLowerDensePair_of_degree_le_one`, `SimpleGraph.exists_blowup_edgeLabeling_isLowerDensePair_fin_one`.
- Binomial random graph bipartite `(λ, p)`-sparse-uniformity concentration (`namespace SimpleGraph`, standard Lean axioms): `SimpleGraph.hasLaw_card_interedges_binomialRandom`, `SimpleGraph.binomialRandom_not_isBipartiteSparseUniform_le`.
- Base cases and `1 / k` density ceiling sharpness (`namespace SimpleGraph`, standard Lean axioms): `SimpleGraph.isLowerDensePair_labelGraph_zero_of_isBipartiteSparseUniform`, `SimpleGraph.exists_edgeLabeling_edgeDensity_le_inv`, `SimpleGraph.not_forall_exists_labelGraph_isLowerDensePair_gt_inv`.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.DenseBlowupColoring (Colorful Lower-Dense Subpairs in Sparse-Uniform Blow-Ups). (10 declarations; Fox & Sudakov 2010; Komlós, Sárközy & Szemerédi 1997; Kohayakawa, Łuczak & Rödl 1997)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Janson, Łuczak & Ruciński 2000](https://doi.org/10.1002/9781118032718), *Random Graphs*; [Fox & Sudakov 2010](https://doi.org/10.1002/rsa.20344), *Dependent random choice*; [Komlós, Sárközy & Szemerédi 1997](https://doi.org/10.1007/bf01196135), *Blow-up Lemma*; [Kohayakawa, Łuczak & Rödl 1997](https://doi.org/10.1007/bf01200906), *On K4-free subgraphs of random graphs*


### Rödl–Ruciński–Szemerédi Dirac Tight Hamiltonicity Assembly

`PaperLib.Combinatorics.HypergraphRegularity.DiracTightCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/DiracTightCycle.lean) · 1 public theorems · 0 definitions · 187 lines

Assembles the absorbing chain, reservoir, `K_k(M)` tiling cover, and path-splicing lemmas into the Dirac tight Hamiltonicity theorem for `k`-uniform hypergraphs (`k ≥ 3`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_tight_hamilton_cycle_of_dirac`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.DiracTightCycle (Rödl-Ruciński-Szemerédi Dirac Tight Hamiltonicity Assembly). (1 declaration; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Rödl, Ruciński & Szemerédi 2008](https://doi.org/10.1007/s00493-008-2295-z), *An approximate Dirac-type theorem for k-uniform hypergraphs*; [Rödl, Ruciński & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.03.007), *Dirac-type conditions for hamiltonian paths and cycles in 3-uniform hypergraphs*; [Kühn, Osthus & Treglown 2009](https://doi.org/10.1016/j.jctb.2009.11.004), *Hamiltonian degree sequences in digraphs*


### Directed Regularity

`PaperLib.Combinatorics.HypergraphRegularity.DirectedRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/DirectedRegularity.lean) · 9 public theorems · 6 definitions · 1,087 lines

Flags: 1 formalization caveat

**Public declarations** (extracted from source; the module docstring lists none)

`dirArcCount`, `dirDensity`, `DirUniform`, `dirArcCount_empty_left`, `dirDensity_empty_left`, `dirArcCount_eq_sum_out`, `dirArcCount_eq_sum_in`, `dirArcCount_le_mul`, `dirArcCount_le_mul_of_dirDensity_lt`, `directed_szemeredi_regularity`, `exists_regular_cycle_path`, `exists_perm_cycle_decomp`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.DirectedRegularity (HypergraphRegularity.DirectedRegularity). (9 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Rödl, Ruciński & Szemerédi 2008](https://doi.org/10.1007/s00493-008-2295-z), *An approximate Dirac-type theorem for k-uniform hypergraphs*; [Rödl, Ruciński & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.03.007), *Dirac-type conditions for hamiltonian paths and cycles in 3-uniform hypergraphs*; [Kühn, Osthus & Treglown 2009](https://doi.org/10.1016/j.jctb.2009.11.004), *Hamiltonian degree sequences in digraphs*


### Probabilistic Disjoint-Tuple Extraction

`PaperLib.Combinatorics.HypergraphRegularity.DisjointTupleSample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/DisjointTupleSample.lean) · 4 public theorems · 1 definitions · 216 lines

Measure-free probabilistic extraction of pairwise vertex-disjoint tuples over `Fin m → (Fin L → V)` via a discrete Chernoff lower tail and pairwise-collision Markov bound.

**Public declarations** (extracted from source; the module docstring lists none)

`card_filter_hits_le_quarter_mean`, `tupleCollisions`, `card_mul_sum_tupleCollisions_le`, `exists_nat_mul_pow_lt_half_exp`, `exists_disjoint_tuple_sample`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.DisjointTupleSample (Probabilistic Disjoint-Tuple Extraction). (4 declarations; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Rödl, Ruciński & Szemerédi 2008](https://doi.org/10.1007/s00493-008-2295-z), *An approximate Dirac-type theorem for k-uniform hypergraphs*; [Rödl, Ruciński & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.03.007), *Dirac-type conditions for hamiltonian paths and cycles in 3-uniform hypergraphs*; [Kühn, Osthus & Treglown 2009](https://doi.org/10.1016/j.jctb.2009.11.004), *Hamiltonian degree sequences in digraphs*


### Conditional Distributional Transform

`PaperLib.Combinatorics.HypergraphRegularity.DistributionalCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/DistributionalCoding.lean) · 1 public theorems · 6 definitions · 1,374 lines

This module proves the **Conditional Distributional Transform** (`exists_distributional_transform`): given a `[0, 1]`-valued `ℒ`-measurable random variable `Y`, an independent uniform variable `W` (independent of `ℬ ⊔ comap Y`), and an `ℳ`-measurable version of the conditional CDF `μ[1_{Y ≤ q} | ℬ]` for every `q : ℚ` (with `ℳ ≤ ℬ ≤ ℒ`), there exist an `ℒ`-measurable uniform variable `U` independent of `ℬ` and an `ℳ ⊗ borel ℝ`-measurable quantile map `Q : Ω → ℝ → ℝ` recovering `Y =ᵐ[μ] fun x ↦ Q x (U x)`.

**Main results**

- `exists_distributional_transform`: constructs the randomized probability integral transform `U = F(Y-) + W * (F(Y) - F(Y-))` and generalized inverse quantile map `Q` recovering `Y` a.e.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.DistributionalCoding (Conditional Distributional Transform). (1 declaration; Elek & Szegedy 2012; Loeb 1975)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*


### Equitable Polyadic Partition Families, Complex Regularity, and Address Bijections

`PaperLib.Combinatorics.HypergraphRegularity.EquitableComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/EquitableComplex.lean) · 46 public theorems · 10 definitions · 1,252 lines

Core definitions and counting theory for equitable and exact-equitable polyadic partition families on canonical `TauCeti.PartitePartitionFamily k a V`, their equivalence with partite-complex regularity, perfect regularity and density partitions, and simplex-counting bijectivity of address maps. Re-exported publicly by `PaperLib.Combinatorics.HypergraphRegularity.EquitablePartition`.

**Main declarations**

- Finpartition bridge & polyad regularity calculus: `PartitePartitionFamily.finpartition`, `PartitePartitionFamily.truncate`, `isPolyadRegular_finpartition_iff_isPolyadicRegular`, `IsPolyadRegular.slice_one`, `IsPolyadRegular.density_shift`, `IsPolyadRegular.to_selfRegular`.
- Equitable & regular predicates: `PartitePartitionFamily.IsEquitable`, `PartitePartitionFamily.IsExactEquitable`, `PartitePartitionFamily.setComplex`, `PartitePartitionFamily.isEquitable_regularity_iff_setComplex`, `PartitePartitionFamily.IsEquitable.card_sdiff_crossEdgesOf_le`, `PartitePartitionFamily.IsPerfectlyRegular`, `PartitePartitionFamily.IsDensityPartition`, `PartitePartitionFamily.isPerfectlyRegular_iff_exists_isDensityPartition`.
- Address-space bijections & counting: `PartitePartitionFamily.exists_eps_all_nonemptyAddresses`.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.EquitableComplex (Equitable Polyadic Partition Families, Complex Regularity, and Address Bijections). (15 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.EquitableComplex (Equitable Polyadic Partition Families, Complex Regularity, and Address Bijections). (15 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.EquitableComplex (Equitable Polyadic Partition Families, Complex Regularity, and Address Bijections). (15 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.EquitableComplex (Equitable Polyadic Partition Families, Complex Regularity, and Address Bijections). (1 declaration; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Rödl, Nagle, Skokan et al. 2005](https://doi.org/10.1073/pnas.0502771102), *The hypergraph regularity method and its applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*


### Equitable Polyadic Partition Refinement, Polyad Slicing, and Slicing-Within-Cells

`PaperLib.Combinatorics.HypergraphRegularity.EquitablePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/EquitablePartition.lean) · 10 public theorems · 2 definitions · 1,456 lines

Publicly re-exports `PaperLib.Combinatorics.HypergraphRegularity.EquitableComplex` (equitable and exact-equitable partition families, complex-regularity equivalence, density partitions, and simplex-counting bijections) and develops weighted and cell-aligned polyad slicing, top-level extension (`PartitePartitionFamily.extendTop`), the exact-equitable partition refinement lemma, and nontrivial equitable witnesses.

**Main declarations**

- Polyad slicing: `isPolyadRegular_biUnion_sum`, `exists_polyad_weighted_slicing`, `exists_polyad_aligned_slicing`.
- Extension, bounds & refinement: `PartitePartitionFamily.extendVec`, `PartitePartitionFamily.revector`, `PartitePartitionFamily.extendTop`, `PartitePartitionFamily.exists_polyad_card_bounds`, `PartitePartitionFamily.exists_exactEquitable_refinement`.
- Witnesses: `PartitePartitionFamily.exists_equitable_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.EquitablePartition (Equitable Polyadic Partition Refinement, Polyad Slicing, and Slicing-Within-Cells). (10 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Rödl, Nagle, Skokan et al. 2005](https://doi.org/10.1073/pnas.0502771102), *The hypergraph regularity method and its applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*


### Equitable Weak Hypergraph Regularity

`PaperLib.Combinatorics.HypergraphRegularity.EquitableWeakRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/EquitableWeakRegularity.lean) · 4 public theorems · 2 definitions · 259 lines

Szemerédi-style equitable weak regularity (`exists_equitable_weak_regular_partition`) for `r`-uniform hypergraphs via box-regularity, atomisation, and equitabilisation.

**Public declarations** (extracted from source; the module docstring lists none)

`IsBoxRegular`, `isBoxRegular_iff`, `IsBoxRegular.comp_perm`, `irregularBoxes`, `mem_irregularBoxes_iff`, `exists_equitable_weak_regular_partition`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.EquitableWeakRegularity (Equitable Weak Hypergraph Regularity). (4 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*


### Stepped Box Predictions, Cut Discrepancy, and Weak Hypergraph Regularity

`PaperLib.Combinatorics.HypergraphRegularity.FriezeKannan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/FriezeKannan.lean) · 34 public theorems · 2 definitions · 678 lines

For an `r`-uniform hypergraph `H` on a finite vertex type `V` and a finite partition `P` of `V`, the stepped box prediction `H.steppedBoxCount P A` approximates the number of ordered edge tuples `#(H.boxEdges A)` in a Cartesian `r`-box `A : Fin r → Finset V` by replacing `H` on each cell `r`-box `(C 0, …, C (r - 1))` of `P` with its rational box density `H.boxDensity (C ·)`. The count-scaled hypergraph cut discrepancy `H.cutDiscrepancy P` is the maximum absolute deviation `|(H.boxEdges A).card - H.steppedBoxCount P A|` across all `r`-boxes `A`.

**Main declarations**

- `TauCeti.UniformHypergraph.steppedBoxCount`: stepped `r`-box edge prediction of `H` relative to a finite vertex partition `P`.
- `TauCeti.UniformHypergraph.cutDiscrepancy`: maximum deviation between `#(H.boxEdges A)` and `H.steppedBoxCount P A` over all `r`-boxes `A : Fin r → Finset V`.
- `TauCeti.UniformHypergraph.steppedBoxCount_eq_sum_part`: pointwise step-function formula summing `H.boxDensity (P.part ∘ x)` over `x ∈ Fintype.piFinset A`.
- `TauCeti.UniformHypergraph.steppedBoxCount_eq_card_boxEdges`: exactness of stepped predictions on `r`-boxes whose sides are unions of parts of `P`, together with global conservation `TauCeti.UniformHypergraph.steppedBoxCount_univ` and `⊥`/`⊤` evaluations.
- `SimpleGraph.steppedBoxCount_toUniformHypergraph` and `SimpleGraph.cutDiscrepancy_toUniformHypergraph`: exact agreement with graph stepped counts and cut discrepancy for `G.toUniformHypergraph`.
- `TauCeti.UniformHypergraph.abs_steppedBoxCount_sub_steppedBoxCount_le` and `TauCeti.UniformHypergraph.abs_cutDiscrepancy_sub_le_of_refines`: energy-gap stability of stepped box counts and cut discrepancy under partition refinement.
- `TauCeti.UniformHypergraph.exists_refinement_weightedEnergy_add_sq_lt`: single-step energy increment producing `Q ≤ P` with `#Q.parts ≤ 2 ^ r * #P.parts` and energy gain `> ε ^ 2`.
- `TauCeti.UniformHypergraph.frieze_kannan_refining`, `TauCeti.UniformHypergraph.frieze_kannan_cutDiscrepancy`, and `TauCeti.UniformHypergraph.frieze_kannan`: finite Frieze–Kannan weak hypergraph regularity in refining, cut-discrepancy, and uniform `r`-box forms.
- `TauCeti.UniformHypergraph.seven_ninths_le_cutDiscrepancy_complete_fin3_top`, `TauCeti.UniformHypergraph.cutDiscrepancy_complete_fin3_bot_lt_top`, and `TauCeti.UniformHypergraph.cutDiscrepancy_complete_two_top_pos_of_nontrivial`, and `TauCeti.UniformHypergraph.cutDiscrepancy_complete_two_bot_lt_top_of_nontrivial`: concrete `Fin 3` and `[Nontrivial V]` sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.FriezeKannan (Stepped Box Predictions, Cut Discrepancy, and Weak Hypergraph Regularity). (15 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.FriezeKannan (Stepped Box Predictions, Cut Discrepancy, and Weak Hypergraph Regularity). (15 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)
- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.FriezeKannan (Stepped Box Predictions, Cut Discrepancy, and Weak Hypergraph Regularity). (4 declarations; Frieze & Kannan 1999; Kohayakawa, Nagle, Rödl & Schacht 2009; Gowers 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*


### Local and Global Color Rebalancing for Energy-Stable Polyadic Pairs

`PaperLib.Combinatorics.HypergraphRegularity.GlobalRebalancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/GlobalRebalancing.lean) · 2 public theorems · 1 definitions · 1,299 lines

This module provides the local-to-global rebalancing machinery that turns an energy-stable pair of exact-equitable partition families `(P, P')` (`P'.Refines P`) into a perfectly `ε_P`-regular partition `G` approximating `H` in `L¹` while preserving exact `Q.parts k` and non-crossing containment.

**Main declarations**

- `TauCeti.exists_local_rebalance_on_subpolyad`: rebalances colors inside a single fine sub-polyad `Qhat` of a coarse polyad `Phat` (splitting cleanly into crossing and non-crossing cases).
- `TauCeti.exists_global_rebalance_of_stable_pair`: glues all local rebalancings via `isPolyadRegular_of_exact_glue` and bounds total edit distance via `weighted_l1_of_partial_refines`.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.GlobalRebalancing (Local and Global Color Rebalancing for Energy-Stable Polyadic Pairs). (2 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Rödl, Nagle, Skokan et al. 2005](https://doi.org/10.1073/pnas.0502771102), *The hypergraph regularity method and its applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*


### Complete `k`-Partite Tiling Cover

`PaperLib.Combinatorics.HypergraphRegularity.HypergraphPathCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/HypergraphPathCover.lean) · 1 public theorems · 1 definitions · 425 lines

Proves `exists_complete_kpartite_tiling`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_complete_kpartite_tiling`

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.HypergraphPathCover (Complete k-Partite Tiling Cover). (1 declaration; Rödl, Ruciński & Szemerédi 2008; Rödl, Ruciński & Szemerédi 2011; Kühn, Osthus & Treglown 2009)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Rödl, Ruciński & Szemerédi 2008](https://doi.org/10.1007/s00493-008-2295-z), *An approximate Dirac-type theorem for k-uniform hypergraphs*; [Rödl, Ruciński & Szemerédi 2011](https://doi.org/10.1016/j.aim.2011.03.007), *Dirac-type conditions for hamiltonian paths and cycles in 3-uniform hypergraphs*; [Kühn, Osthus & Treglown 2009](https://doi.org/10.1016/j.jctb.2009.11.004), *Hamiltonian degree sequences in digraphs*


### Reduction of `r`-Uniform Hypergraph Removal (`2 ≤ r`) to Partite Removal

`PaperLib.Combinatorics.HypergraphRegularity.HypergraphProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/HypergraphProof.lean) · 1 public theorems · 0 definitions · 328 lines

This module reduces the general `r`-uniform hypergraph removal lemma (`2 ≤ r`) to the finitary `r`-uniform partite hypergraph removal lemma proved in `LoebRemoval`:

- Every finite `r`-uniform pattern `F` on `U` is transported along an equivalence `eU : Fin k ≃ U` (`k = Fintype.card U`) to a family `E_F` of `r`-subsets of `Fin k`.
- Every finite `r`-uniform host hypergraph `H` on `V` (`N = Fintype.card V`) is blown up to a `k`-partite `r`-uniform hypergraph `H_p` on `Fin k × Fin N` whose partite hyperedges on `S ∈ E_F` are all tuples `u : S → Fin N` whose vertex image in `V` belongs to `H.edges`.
- Non-injective tuples `x : Fin k → Fin N` contribute at most `k ^ 2 * N ^ (k - 1)` partite copies, which is absorbed into `(δ_p / 2) * N ^ k` for `N ≥ N₀`, while small hosts `N < N₀` have zero injective homomorphisms and are already `F`-free.
- Deleting every host edge covered by any removed partite edge removes at most `ε * N ^ r` host edges and eliminates all embeddings of `F`.

**Main declarations**

- `TauCeti.UniformHypergraph.hypergraph_removal_ge_two`: the `r`-uniform hypergraph removal lemma for all `2 ≤ r`.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.HypergraphProof (Reduction of r-Uniform Hypergraph Removal (2 ≤ r) to Partite Removal). (1 declaration; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Rödl, Nagle, Skokan et al. 2005](https://doi.org/10.1073/pnas.0502771102), *The hypergraph regularity method and its applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*


### Hypergraph Removal Lemma, Graph Removal, Ruzsa–Szemerédi (6, 3), and Behrend Sharpness

`PaperLib.Combinatorics.HypergraphRegularity.HypergraphRemoval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/HypergraphRemoval.lean) · 10 public theorems · 3 definitions · 1,024 lines

This module proves the Rödl–Nagle–Skokan–Schacht–Kohayakawa (2005) / Gowers (2007) `r`-uniform hypergraph removal lemma unconditionally under standard Lean axioms and develops its main combinatorial consequences alongside base cases and sharpness obstructions:

1. **Unconditional `r`-uniform hypergraph removal lemma**: `TauCeti.UniformHypergraph.hypergraph_removal`, asserting that for every `1 ≤ r`, every finite `r`-uniform pattern `F` with at least one edge, and every `ε > 0`, there exists `δ > 0` such that any finite `r`-uniform host `H` with at most `δ * |V| ^ |U|` injective homomorphisms from `F` can be made `F`-free by deleting at most `ε * |V| ^ r` hyperedges.
2. **Removal corollaries (under standard Lean axioms)**:
- `TauCeti.UniformHypergraph.hypergraph_removal_homCount`: homomorphism-count formulation.
- `TauCeti.UniformHypergraph.simplex_removal`: specialization to the `r`-uniform `(r + 1)`-simplex `complete r (Fin (r + 1))`.
- `SimpleGraph.graph_removal`: general graph `F`-removal lemma for any finite simple graph `F` with an edge, via `SimpleGraph.toUniformHypergraph`.
- `SimpleGraph.triangle_removal_of_hypergraph_removal`: triangle removal lemma bridged to `SimpleGraph.cliqueFinset 3` and `SimpleGraph.CliqueFree 3`.
- `TauCeti.UniformHypergraph.ruzsa_szemeredi_six_three`: the Ruzsa–Szemerédi `(6, 3)`-theorem for `3`-uniform hypergraphs in which no `6` vertices span `3` hyperedges.
3. **Explicit base cases**:
- `TauCeti.UniformHypergraph.hypergraph_removal_one_uniform`: direct proof of the `1`-uniform removal lemma for arbitrary finite patterns `F` with an edge.
- `TauCeti.UniformHypergraph.hypergraph_removal_single_edge`: direct proof for a single `r`-uniform hyperedge `complete r (Fin r)` with explicit `δ = ε`.
4. **Sharpness and hypothesis-necessity counterexamples**:
- `TauCeti.UniformHypergraph.behrend_no_poly_removal`: Behrend's superpolynomial sharpness barrier showing that no polynomial dependence `δ(ε) = c * ε ^ d` suffices even for `r = 2` triangles.
- `TauCeti.UniformHypergraph.hypergraph_removal_zero_eps_false`: necessity of `0 < ε` for every `1 ≤ r` and every finite `r`-uniform pattern `F` with an edge.

**Main declarations**

- `TauCeti.UniformHypergraph.hypergraph_removal`: Rödl–Nagle–Skokan–Schacht–Kohayakawa / Gowers `r`-uniform hypergraph removal lemma (under standard Lean axioms).
- `TauCeti.UniformHypergraph.hypergraph_removal_homCount`: homomorphism-count removal corollary.
- `TauCeti.UniformHypergraph.simplex_removal`: `(r + 1)`-simplex removal corollary.
- `SimpleGraph.graph_removal`: general simple-graph `F`-removal lemma.
- `SimpleGraph.triangle_removal_of_hypergraph_removal`: triangle removal lemma via hypergraph removal.
- `TauCeti.UniformHypergraph.ruzsa_szemeredi_six_three`: Ruzsa–Szemerédi `(6, 3)`-theorem.
- `TauCeti.UniformHypergraph.hypergraph_removal_one_uniform`: proved under standard Lean axioms, `1`-uniform removal lemma.
- `TauCeti.UniformHypergraph.hypergraph_removal_single_edge`: proved under standard Lean axioms, single-edge removal lemma with explicit `δ = ε`.
- `TauCeti.UniformHypergraph.behrend_no_poly_removal`: proved under standard Lean axioms, Behrend superpolynomial lower bound against polynomial removal dependencies.
- `TauCeti.UniformHypergraph.hypergraph_removal_zero_eps_false`: sharpness in Lean with standard axioms of `0 < ε`.

**Literature-linked results**

- *theorem, close match* — Proved hypergraph regularity, removal, container, and blow-up theorems in HypergraphRegularity.HypergraphRemoval (Hypergraph Removal Lemma, Graph Removal, Ruzsa-Szemerédi (6, 3), and Behrend Sharpness). (10 declarations; Gowers 2007; Rödl, Nagle, Skokan et al. 2005; Kohayakawa, Nagle, Rödl & Schacht 2009)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*; [Rödl, Nagle, Skokan et al. 2005](https://doi.org/10.1073/pnas.0502771102), *The hypergraph regularity method and its applications*; [Kohayakawa, Nagle, Rödl & Schacht 2009](https://doi.org/10.1016/j.jctb.2009.05.005), *Weak hypergraph regularity and linear hypergraphs*


### Stage-Wise Quasirandom Symmetric Colorings on Finite Product Spaces

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.FiniteQuasirandom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/FiniteQuasirandom.lean) · 3 public theorems · 2 definitions · 990 lines

This module proves an elementary finite-space weighted Hoeffding inequality and uses it (for arity `j ≥ 2`, plus cyclic bucket splitting for `j = 1`) to construct symmetric finite colorings `c_n : (Fin j → Fin (N n)) → Fin (2 ^ n)` simultaneously quasirandom with respect to all `(j - 1)`-face cylinder intersections and `Nat.log 2 (n + 1)` arbitrary internal events whenever `∀ n, 8 ^ n ≤ N n`.

**Main Results**

- `atomFinset`, `faceInterFinset`: finite-stage Boolean atoms and `(j - 1)`-face cylinder intersections.
- `eventually_stage_quasirandom`: existence of symmetric colorings achieving discrepancy `1 / (n + 1) ^ 2 + j ^ 2 / N n` for all sufficiently large `n`.

**Literature-linked results**

- *theorem, close match* — Establishes stage-wise existence of symmetric finite colorings simultaneously quasirandom against all lower-face cylinder intersections and finitely many internal events. (3 declarations; Austin & Tao 2010; Elek & Szegedy 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Austin & Tao 2010](https://doi.org/10.1002/rsa.20300), *Testability and repair of hereditary hypergraph properties*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*


### Grid Discretization and Dyadic Approximation on Hypergraphon Cubes

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.GridApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/GridApprox.lean) · 22 public theorems · 8 definitions · 803 lines

This module introduces the basic combinatorial and measure-theoretic discretization primitives for the Austin–Tao template-repair step on `[0, 1]^{LowerFaces r r}`:

1. **Induced embeddings and repair templates**: `induceEmb`, `Template`, `ConformsTo`, and `IsPSafe`, encoding finite hypergraph repair rules on lower-face color patterns.
2. **Grid discretization and kernel classification**: `gridCell`, `gridMap`, `IsFaceInj`, and `kernelClass`, together with measure-theoretic pushforward and collision-probability bounds (`lowerMeasure_eq_volume_restrict`, `map_pi_comp_injective`, `lowerMeasure_not_isFaceInj_le`).
3. **Dyadic approximation (`exists_grid_approx`)**: any measurable `Fin 3`-valued function on `[0, 1]^{LowerFaces r r}` can be approximated in `lowerMeasure r r` arbitrarily closely by a finite grid template `g₀ : Template r k` with `k` arbitrarily large.

**Public declarations** (extracted from source; the module docstring lists none)

`induceEmb`, `Template`, `ConformsTo`, `IsPSafe`, `gridCell`, `gridMap`, `IsFaceInj`, `kernelClass`

**Literature-linked results**

- *theorem, close match* — Establishes measurability, symmetry, and L^1 martingale / dyadic grid approximation properties for Borel hypergraphon kernels. (22 declarations; Austin & Tao 2010; Elek & Szegedy 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Austin & Tao 2010](https://doi.org/10.1002/rsa.20300), *Testability and repair of hereditary hypergraph properties*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*


### Countable Lower Generators and Symmetric Cantor Coding on Loeb Spaces

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.LoebCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/LoebCoding.lean) · 3 public theorems · 0 definitions · 866 lines

This module provides two foundational tools for building symmetric factor representations on ultraproduct Loeb spaces `UltraTuple N U j`:

1. `exists_countable_lower_generators`: any countable family of `lowerSigma hN U (j' + 1)`- measurable sets is measurable in `⨆ i, comap (reindex i.succAbove) (generateFrom (range T))` for a single countable family `T` of Loeb-measurable sets on `UltraTuple N U j'`.
2. `exists_symmetric_coding`: any countable family `S` of Loeb-measurable sets on `UltraTuple N U j` (`j ≥ 1`) is captured up to null sets by a single symmetric uniform random variable `ξ` independent of `lowerSigma hN U j` together with a countable family `A` of `lowerSigma hN U j`-measurable sets, via orientation breaking with an atomless `1`-coordinate and base-4 `{0, 2}` Cantor coding.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_symmetric_coding`

**Literature-linked results**

- *theorem, close match* — Proves countable lower-arity generator extraction and symmetric Cantor-space Borel coding of countably generated lower-face sigma-algebras on ultraproduct Loeb spaces. (3 declarations; Elek & Szegedy 2012; Loeb 1975)

**Sources**: [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*


### Face `σ`-Algebras and the Loeb Hypergraph Counting Lemma

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.LoebCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/LoebCounting.lean) · 13 public theorems · 3 definitions · 638 lines

This module defines the lower-arity coordinate `σ`-algebras `faceSigma` and `lowerSigma` on `UltraTuple N U k` and proves conditional expectation replacement (`loeb_integral_replace_subset`) and the Loeb hypergraph counting lemma (`loeb_counting_lemma`) for arbitrary uniformity `r`.

**Public declarations** (extracted from source; the module docstring lists none)

`faceSigma`, `lowerSigma`, `reindexMeasurableEquiv`, `ae_measurable_slice_reindex_faceSigma`, `loeb_integral_mul_eq_condExp`, `loeb_integral_replace_subset`, `loeb_counting_lemma`

**Literature-linked results**

- *theorem, exact match* — Proves conditional-expectation replacement with respect to lower-face sigma-algebras and the Loeb hypergraph counting lemma for arbitrary uniformity. (13 declarations; Elek & Szegedy 2012; Gowers 2007; Loeb 1975)

**Sources**: [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*; [Gowers 2007](https://doi.org/10.4007/annals.2007.166.897), *Hypergraph regularity and the multidimensional Szemerédi theorem*


### Symmetric Loeb Hypergraph Factor Representation

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.LoebFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/LoebFactor.lean) · 10 public theorems · 5 definitions · 878 lines

This module constructs the symmetric Aldous–Hoover / Austin–Tao factor representation of a permutation-invariant Loeb-measurable `r`-uniform hypergraph set `H_set ⊆ UltraTuple N U r` (`r ≥ 2`) on the ultraproduct Loeb space `(UltraTuple N U m, loebMeasure hN hU m)`.

**Main Results**

- `LowerFaces`, `coordMap`, `reindexLower`, `restrictLower`, `lowerMeasure`: the lower-face coordinate space, symmetry action, restriction along `orderEmbOfFin`, and i.i.d. uniform product measure on `[0, 1]^{LowerFaces m r}`.
- `map_loebMeasure_coordMap`: if each `ξ j` (`1 ≤ j < r`) is `[0, 1]`-valued, Loeb-measurable, and uniform independent of `lowerSigma hN U j`, then `coordMap ξ m` pushes `loebMeasure hN hU m` forward to `lowerMeasure m r` for every `m : ℕ`.
- `exists_hypergraph_factor`: for fast-growing `N` (`∀ n, 8 ^ n ≤ N n`) and any symmetric Loeb-measurable `H_set ⊆ UltraTuple N U r` (`2 ≤ r`), there exist symmetric uniform lower-arity coordinates `ξ j` (`1 ≤ j < r`) and a symmetric Borel kernel `W : (LowerFaces r r → ℝ) → ℝ` (`0 ≤ W ≤ 1`) such that `W ∘ coordMap ξ r =ᵐ (loebMeasure hN hU r)[H_set.indicator 1 | lowerSigma hN U r]` and `Measure.map (coordMap ξ m) (loebMeasure hN hU m) = lowerMeasure m r` for every `m : ℕ`.

**Literature-linked results**

- *theorem, exact match* — Establishes the symmetric Aldous-Hoover / Elek-Szegedy Borel hypergraphon factor representation of permutation-invariant Loeb-measurable hypergraph sets. (10 declarations; Elek & Szegedy 2012; Austin & Tao 2010)

**Sources**: [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*; [Austin & Tao 2010](https://doi.org/10.1002/rsa.20300), *Testability and repair of hereditary hypergraph properties*


### Keisler's Fubini Theorem on Loeb Probability Spaces

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.LoebFubini` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/LoebFubini.lean) · 17 public theorems · 3 definitions · 1,021 lines

This module establishes Keisler's Fubini theorem for Loeb probability spaces on `UltraTuple N U (j + l)`, covering internal sets, Loeb null sets, arbitrary Loeb-measurable sets, and bounded Loeb-measurable real-valued functions.

**Public declarations** (extracted from source; the module docstring lists none)

`appendTuple`, `sliceFinset`, `loeb_fubini_internal`, `loeb_fubini_null`, `loeb_fubini_set`, `loeb_fubini_integral`

**Literature-linked results**

- *theorem, close match* — Proves Keisler's Fubini theorem for internal sets, Loeb null sets, general Loeb-measurable sets, and bounded Loeb-measurable functions on ultraproduct tuple spaces. (17 declarations; Loeb 1975; Elek & Szegedy 2012)

**Sources**: [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*


### Loeb Probability Spaces on Finite-Set Ultraproducts and Hypergraph Counting

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.LoebMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/LoebMeasure.lean) · 59 public theorems · 17 definitions · 1,078 lines

Flags: 2 formalization caveats

This module constructs Loeb probability spaces on finite-set ultraproducts `UltraTuple N U k` along a nonprincipal ultrafilter `U : Ultrafilter ℕ`, establishes countable saturation, exact internal a.e. approximation, coordinate-projection measure preservation, Keisler's Fubini theorem, and the Loeb hypergraph counting lemma for arbitrary uniformity `r`.

**Public declarations** (extracted from source; the module docstring lists none)

`ultraLim`, `ultraSetoid`, `UltraVertex`, `mkUltraVertex`, `repVertex`, `UltraTuple`, `UltraTuple.coords`, `mkUltraTuple`, `repTuple`, `UltraTuple.reindex`, `internalSet`, `IsInternal`, `exists_iInter_internalSet_eq_empty`, `internalDensity`, `internalAddContent`, `loebOuterMeasure`, `loebMeasurableSpace`, `loebMeasure`, `exists_internal_ae_eq`, `measurePreserving_reindex`, `loebMeasure_not_injective_eq_zero`

**Literature-linked results**

- *theorem, exact match* — Establishes countable saturation, Carathéodory measurability of internal sets, symmetric internal almost-everywhere approximation of Loeb-measurable sets, and measure-preserving coordinate projections. (59 declarations; Loeb 1975; Elek & Szegedy 2012)

**Sources**: [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*


### Symmetric Independent Uniform Noise on Loeb Spaces

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.LoebNoise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/LoebNoise.lean) · 4 public theorems · 0 definitions · 962 lines

This module constructs symmetric `[0, 1]`-valued Loeb-measurable uniform random variables on `UltraTuple N U j` (`j ≥ 1`) that are independent of both the lower-arity `σ`-algebra `lowerSigma hN U j` and any countable family of Loeb-measurable events (in particular, any Loeb-measurable real-valued function).

**Main Results**

- `exists_indep_uniform_sets`: given `1 ≤ j`, fast growth `∀ n, 8 ^ n ≤ N n`, and any countable family `S : ℕ → Set (UltraTuple N U j)` of Loeb-measurable sets, there exists an everywhere permutation-invariant Loeb-measurable `U_rv : UltraTuple N U j → ℝ` valued in `[0, 1]` that is uniform and independent of `lowerSigma hN U j ⊔ MeasurableSpace.generateFrom (Set.range S)`.
- `exists_indep_uniform_of_fun`: specialization to `lowerSigma hN U j ⊔ MeasurableSpace.comap Y _`.
- `measure_inter_lt_of_indep_uniform`: integration formula `(μ (E ∩ {x | U_rv x < W x})).toReal = ∫ x in E, W x ∂μ` for `[0, 1]`-valued `W` and `E` measurable in the independent `σ`-algebra.

**Literature-linked results**

- *theorem, close match* — Constructs symmetric [0, 1]-valued Loeb-measurable uniform random variables independent of the lower-arity face sigma-algebra and any countable family of Loeb-measurable events. (4 declarations; Elek & Szegedy 2012; Loeb 1975)

**Sources**: [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*; [Loeb 1975](https://doi.org/10.1090/s0002-9947-1975-0390154-8), *Conversion from Nonstandard to Standard Measure Spaces and Applications in Probability Theory*


### Symmetric Conditional Rosenblatt Transform on Loeb Spaces

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.LoebRosenblatt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/LoebRosenblatt.lean) · 2 public theorems · 0 definitions · 1,437 lines

This module proves the symmetric conditional Rosenblatt / probability-integral transform on `UltraTuple N U j` (`j ≥ 1`): given an everywhere permutation-invariant `[0, 1]`-valued Loeb-measurable function `Y`, there exist an everywhere permutation-invariant `[0, 1]`-valued Loeb-measurable random variable `ξ` that is uniform and independent of `lowerSigma hN U j`, and an everywhere permutation-invariant `lowerSigma hN U j`-measurable conditional CDF family `Gplus : ℚ → UltraTuple N U j → ℝ`, such that `{x | Y x ≤ q}` agrees almost everywhere with `{x | ξ x ≤ Gplus q x}` for every `q : ℚ`.

**Main Results**

- `measurable_reindex_lowerSigma`: coordinate permutations preserve `lowerSigma hN U j`.
- `exists_uniform_factor`: symmetric conditional Rosenblatt transform relative to `lowerSigma hN U j`.

**Literature-linked results**

- *theorem, close match* — Proves the symmetric conditional Rosenblatt transform representing any permutation-invariant [0, 1]-valued Loeb-measurable function via an independent uniform coordinate and a lower-face measurable quantile map. (2 declarations; Elek & Szegedy 2012; Austin & Tao 2010)

**Sources**: [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*; [Austin & Tao 2010](https://doi.org/10.1002/rsa.20300), *Testability and repair of hereditary hypergraph properties*


### Induced Hypergraph Removal via Ultraproduct Loeb Spaces and Template Repair

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.RemovalProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/RemovalProof.lean) · 4 public theorems · 2 definitions · 1,180 lines

This module proves the canonical finite-vertex (`Fin n`) form of the Alon–Fischer–Krivelevich– Szegedy (2000) / Rödl–Schacht (2009) / Austin–Tao (2010) induced `r`-uniform hypergraph removal lemma (`induced_hypergraph_removal_fin`):

1. **Subset non-membership counting and monotonicity**: `nonMemberSubsetsFin` counts `M`-element subsets of `Fin n` whose `induceEmb` fails `P M`, and `nonMemberSubsetsFin_ratio_mono` proves by double counting that the non-member fraction is monotone non-decreasing in `M`.
2. **Forbidden-pattern vanishing on the Loeb factor (`loeb_factor_forb`)**: given a fast-growing sequence `Hseq n` of `r`-uniform hypergraphs with vanishing non-member subset density, the symmetric Loeb factor kernel `W` from `exists_hypergraph_factor` satisfies the forbidden subhypergraph condition `hW_forb` via `loeb_counting_lemma`.
3. **Finite template pullback and edit-distance contradiction (`induced_hypergraph_removal_fin`)**: applying `exists_pSafe_template` to `W`, lifting its grid cells back to finite lower-face colorings `c_n` via `exists_internal_ae_eq`, and repairing `Hseq n` to `P`-members `H'_n` yields a Loeb-measure contradiction against any uniform `ε`-far counterexample sequence.

**Public declarations** (extracted from source; the module docstring lists none)

`nonMemberSubsetsFin`, `induced_hypergraph_removal_fin`

**Literature-linked results**

- *theorem, exact match* — Proves the induced r-uniform hypergraph removal lemma for hereditary hypergraph properties via ultraproduct Loeb spaces, hypergraphon factor representation, and template repair. (4 declarations; Austin & Tao 2010; Alon, Fischer, Krivelevich & Szegedy 2000; Elek & Szegedy 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Austin & Tao 2010](https://doi.org/10.1002/rsa.20300), *Testability and repair of hereditary hypergraph properties*; [Alon, Fischer, Krivelevich & Szegedy 2000](https://doi.org/10.1007/s004930070001), *Efficient Testing of Large Graphs*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*


### Discretized Template Repair for Hypergraph Limits

`PaperLib.Combinatorics.HypergraphRegularity.InducedRemoval.TemplateRepair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HypergraphRegularity/InducedRemoval/TemplateRepair.lean) · 2 public theorems · 0 definitions · 957 lines

This module completes the continuous-to-combinatorial repair step (Austin–Tao 2010) for a symmetric Borel hypergraphon kernel `W : (LowerFaces r r → ℝ) → ℝ` (`0 ≤ W ≤ 1`) that avoids all forbidden finite hypergraphs outside a hereditary class `P`:

1. **Compactness (`exists_compactness_bound`)**: since `Template r k` is finite and `P` is hereditary, there is a uniform size `M₀ ≥ r` such that checking `P`-safety of a template on `Fin M₀` suffices for `IsPSafe P T` on all sizes `m : ℕ`.
2. **Lebesgue density centers (`exists_density_centers`)**: sampling random centers in each grid cell produces arity-indexed centers `x₀` at which every arity-wise injective color pattern is a Lebesgue density point of its `kernelClass W` fiber while agreeing closely with a dyadic approximant `g₀`.
3. **Ramsey template extraction (`exists_pSafe_template`)**: applying multicolor `r`-uniform hypergraph Ramsey (`Finset.exists_isHypergraphRamsey`) on a carefully perturbed sample extracts a `P`-safe template `T : Template r k` that is `Equiv.Perm (Fin r)`-invariant on `IsFaceInj` patterns and agrees with `kernelClass W` on `gridMap hk` outside a set of `lowerMeasure r r` measure `< ε`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_pSafe_template`

**Literature-linked results**

- *theorem, exact match* — Proves Austin-Tao discretized template repair extracting a P-safe finite combinatorial repair template approximating any hereditary-avoiding symmetric Borel hypergraphon kernel. (2 declarations; Austin & Tao 2010; Elek & Szegedy 2012)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Loeb & Wolff 2000](https://doi.org/10.1007/978-94-011-4168-0), *Nonstandard Analysis for the Working Mathematician*; [Austin & Tao 2010](https://doi.org/10.1002/rsa.20300), *Testability and repair of hereditary hypergraph properties*; [Elek & Szegedy 2012](https://doi.org/10.1016/j.aim.2012.06.022), *A measure-theoretic approach to the theory of dense hypergraphs*


