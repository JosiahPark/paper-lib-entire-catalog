# Sandpile

Area `PaperLib.Combinatorics.Sandpile` of DeepMind's PaperLib: 9 modules, 589 public theorems, 201 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelian` | 69 | Abelian Sandpile Model and Dhar's Burning Criterion |
| `Basic` | 99 | Sandpile Groups, Extended Sandpile Groups, and Discrete Harmonic Functions |
| `Duality` | 52 | Pontryagin Duality and Canonical Self-Duality of Sandpile Groups |
| `Dynamics` | 74 | Abelian Sandpile Dynamics, Confluence, and Recurrent-State Group |
| `Functoriality` | 80 | Functoriality of Discrete Laplacians, Harmonic Presheaves, and Lattice Open-Set Domains |
| `InstructionStack` | 49 | Instruction Stacks, Stochastic Toppling, and Diaconis–Fulton Confluence |
| `Orientation` | 40 | Graph Orientations, Hakimi's Criterion, and Stochastic Sandpile Recurrence |
| `Stochastic` | 45 | Stochastic Sandpile Model, Stabilisation Law, and Markov Recurrence |
| `SubdividedBanana` | 81 | Subdivided Banana Multigraphs, Spanning Trees, and Cyclic Jacobians |

### Abelian Sandpile Model and Dhar's Burning Criterion

`PaperLib.Combinatorics.Sandpile.Abelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/Abelian.lean) · 69 public theorems · 15 definitions · 1,345 lines

Flags: 1 formalization caveat

General theory of the Abelian sandpile model (ASM) on finite connected sinked simple graphs `G : SimpleGraph (Option V)`, where `none` represents the absorbing sink vertex and `some v` represents each non-sink vertex `v : V`.

**Main declarations**

- `SimpleGraph.IsSandpileStable`, `SimpleGraph.StableSandpile`, `SimpleGraph.one_le_degree_some`, `SimpleGraph.maxStableSandpile`: stability predicate `∀ v, c v < G.degree (some v)`, finite subtype of stable configurations, positivity of non-sink degrees on connected sinked graphs, and the maximal stable configuration `deg(v) - 1`.
- `SimpleGraph.detToppleAt`, `SimpleGraph.DetToppleStep`, `SimpleGraph.isSandpileStable_iff_forall_not_detToppleStep`, `SimpleGraph.degree_le_detToppleAt_of_ne`, `SimpleGraph.detToppleAt_comm`, `SimpleGraph.sandpileWeight`, `SimpleGraph.sandpileWeight_lt_of_detToppleStep`: deterministic toppling steps, normal-form characterization of stability, diamond confluence, and explicit sink-distance Lyapunov termination.
- `SimpleGraph.detStab`, `SimpleGraph.reflTransGen_detToppleStep_iff_eq_detStab`, `SimpleGraph.detStab_coe_of_stable`, `SimpleGraph.detStab_detToppleAt`, `SimpleGraph.detStab_add_left`, `SimpleGraph.detStab_add_right`: order-independent deterministic stabilisation and Abelian addition compatibility.
- `SimpleGraph.asmStepPMF`, `SimpleGraph.asmKernel`, `SimpleGraph.IsDetRecurrent`, `SimpleGraph.reaches_maxStableSandpile`, `SimpleGraph.isDetRecurrent_iff_reaches_from_maxStableSandpile`, `SimpleGraph.isDetRecurrent_iff_ae_infinite_visits`: the ASM Markov chain on `G.StableSandpile` and equivalence of recurrence with reachability from `maxStableSandpile` and almost-sure infinite visits from every initial probability law.
- `SimpleGraph.IsDharAllowed`, `SimpleGraph.sinkNeighbors`, `SimpleGraph.exists_reflTransGen_detToppleStep_nsmul_sinkNeighbors_ge`, `SimpleGraph.isDetRecurrent_iff_isDharAllowed`: Dhar's allowed/burning characterization of deterministically recurrent configurations.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*; [Bak, Tang & Wiesenfeld 1987](https://doi.org/10.1103/physrevlett.59.381), *Self-organized criticality: An explanation of the 1/f noise*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*


### Sandpile Groups, Extended Sandpile Groups, and Discrete Harmonic Functions

`PaperLib.Combinatorics.Sandpile.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/Basic.lean) · 99 public theorems · 45 definitions · 1,400 lines

For a finite multigraph `G : Graph α β` with a distinguished sink vertex `s : V(G)`, this module partitions the non-sink vertices `NonSink G s` into boundary vertices `Boundary G s` (adjacent to `s`) and interior vertices `Interior G s` (non-adjacent to `s`), introduces the reduced Laplacian operator `Δ = A - D` over arbitrary additive abelian groups `A`, and establishes the exact sequences and canonical isomorphisms linking the sandpile group `G(Γ)`, extended sandpile group `G̃(Γ)`, discrete harmonic functions `ℋ_A(Γ)`, and strictly harmonic functions `ker(Δ ⊗ A)`.

**Main declarations**

- `Sandpile.NonSink`, `Sandpile.IsBoundary`, `Sandpile.IsInterior`, `Sandpile.Boundary`, `Sandpile.Interior`, `Sandpile.splitLinearEquiv`, `Sandpile.extendBoundaryByZero`: vertex partition, coordinate splitting, and zero-extension from the boundary.
- `Sandpile.reducedLaplacianMatrix`, `Sandpile.reducedLaplacianHom`, `Sandpile.reducedLaplacianR`, `Sandpile.reducedLaplacianREquiv`, `Sandpile.interiorLaplacianHom`, `Sandpile.interiorLaplacianR`: reduced and interior Laplacian matrices and operators, symmetry, Kirchhoff determinant identity, and real invertibility.
- `Sandpile.Harmonic`, `Sandpile.HarmonicR`, `Sandpile.harmonicREquivBoundary`, `Sandpile.finrank_harmonicR`, `Sandpile.StrictlyHarmonic`, `Sandpile.strictlyHarmonic_le_harmonic`, `Sandpile.strictlyHarmonicIncl`: harmonic and strictly harmonic submodules and `dim_ℝ ℋ_ℝ(Γ) = |∂Γ|`.
- `Sandpile.SandpileGroup`, `Sandpile.natCard_sandpileGroup_eq_spanningTreeCount`, `Sandpile.finite_sandpileGroup`, `Sandpile.ExtendedDomain`, `Sandpile.intToExtendedDomain`, `Sandpile.extendedLaplacianHom`, `Sandpile.ExtendedSandpileGroup`, `Sandpile.sandpileToExtended`, `Sandpile.extendedFracPart`, `Sandpile.exact_sandpileToExtended_extendedFracPart`: sandpile and extended sandpile groups and the short exact sequence `0 → G(Γ) → G̃(Γ) → (ℝ/ℤ)^{∂Γ} → 0`.
- `Sandpile.extendedSandpileEquivHarmonicCircle`, `Sandpile.harmonicCircleEquivExtendedSandpile`, `Sandpile.sandpileGroupEquivStrictlyHarmonicCircle`: canonical isomorphisms `ℋ_{ℝ/ℤ}(Γ) ≃ₗ[ℤ] G̃(Γ)` and `G(Γ) ≃ₗ[ℤ] ker(Δ ⊗ ℝ/ℤ)` and their compatibility square.
- `Sandpile.CokerInterior`, `Sandpile.harmonicZToR`, `Sandpile.harmonicRToCircle`, `Sandpile.harmonicCircleToCokerInterior`, `Sandpile.connectedExtendedSubgroup`, `Sandpile.harmonicRQuotZEquivConnected`, `Sandpile.harmonicCircleQuotConnectedEquivCokerInterior`, `Sandpile.harmonicZToBoundary`, `Sandpile.boundaryToSandpile`, `Sandpile.sandpileToCokerInterior`, `Sandpile.boundaryGeneratedSubgroup`, `Sandpile.sandpileQuotBoundaryEquivCokerInterior`, `Sandpile.mem_boundaryGeneratedSubgroup_iff_mem_connectedExtendedSubgroup`, `Sandpile.harmonicRQuotZEquivHarmonicCircleOfBoundaryGenerated`, `Sandpile.harmonicRQuotZEquivExtendedSandpileOfBoundaryGenerated`: four-term exact sequences, `G₀(Γ) = G̃₀(Γ) ∩ G(Γ)`, and torus identification under boundary generation.
- `Sandpile.finite_cokerInterior`, `Sandpile.continuous_harmonicRToCircle`, `Sandpile.isConnected_connectedExtendedSubgroup`, `Sandpile.isOpen_connectedExtendedSubgroup`, `Sandpile.isClosed_connectedExtendedSubgroup`, `Sandpile.connectedExtendedSubgroup_eq_connectedComponent_zero`, `Sandpile.discreteTopology_quot_connectedExtendedSubgroup`: finiteness of `Coker(Δ°)` and the clopen identity-component characterization of `G̃₀(Γ)` in `ℋ_{ℝ/ℤ}(Γ)`.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*; [Schmidt & Verbitskiy 2009](https://doi.org/10.1007/s00220-009-0884-3), *Abelian Sandpiles and the Harmonic Model*; [Lang & Shkolnikov 2019](https://doi.org/10.1073/pnas.1812015116), *Harmonic dynamics of the abelian sandpile*


### Pontryagin Duality and Canonical Self-Duality of Sandpile Groups

`PaperLib.Combinatorics.Sandpile.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/Duality.lean) · 52 public theorems · 25 definitions · 1,141 lines

This module develops the circle Pontryagin dual `PontryaginDual A := A →+ AddCircle (1 : ℝ)` for arbitrary additive abelian groups (including exactness via divisibility of `ℝ/ℤ` and point separation via `ℚ/ℤ ↪ ℝ/ℤ`, the cardinality identity `Nat.card (PontryaginDual A) = Nat.card A` for finite `A`, the equivalence between divisibility of `A` and torsion-freeness of `PontryaginDual A`, and the canonical isomorphism between `PontryaginDual` of a direct limit and the inverse limit of Pontryagin duals), establishes the canonical symmetric nondegenerate self-duality `G(Γ) ≃+ PontryaginDual (G(Γ))` of finite connected sandpile groups, derives the canonical involutive bijection between sandpile monomorphisms and epimorphisms, and provides explicit nontrivial witnesses on the path `P₃`, the 4-cycle `C₄`, `AddCircle (1 : ℚ)`, and `ℤ`.

**Main declarations**

- `Sandpile.PontryaginDual`, `Sandpile.dualMap`, `Sandpile.ratAddCircleToReal`, `Sandpile.exists_pontryaginDual_apply_ne_zero`, `Sandpile.eq_zero_of_pontryaginDual_apply`, `Sandpile.dualMap_surjective_of_injective`, `Sandpile.dualMap_injective_of_surjective`, `Sandpile.injective_of_dualMap_surjective`, `Sandpile.surjective_of_dualMap_injective`, `Sandpile.dualMap_surjective_iff_injective`, `Sandpile.dualMap_injective_iff_surjective`, `Sandpile.characterModuleEquivPontryaginDual`, `Sandpile.finite_pontryaginDual`, `Sandpile.natCard_pontryaginDual_eq`, `Sandpile.divisible_iff_pontryaginDual_torsionFree`, `Sandpile.DirectLimitDualInvLimit`, `Sandpile.directLimitDualInvLimit_def`, `Sandpile.mem_directLimitDualInvLimit_iff`, `Sandpile.pontryaginDualDirectLimitEquivInvLimit`, `Sandpile.pontryaginDualDirectLimitEquivInvLimit_apply`, `Sandpile.pontryaginDualDirectLimitEquivInvLimit_symm_apply_of`, `Sandpile.directLimit_divisible_iff_dualInvLimit_torsionFree`: Pontryagin dual, exactness, finite cardinality, divisibility/torsion-free duality, and direct/inverse limit duality.
- `Sandpile.sandpilePairing`, `Sandpile.strictlyHarmonicToPontryaginDual`, `Sandpile.strictlyHarmonicEquivPontryaginDual`, `Sandpile.sandpileSelfDuality`, `Sandpile.sandpilePairingSelf`, `Sandpile.sandpilePairingSelf_symm`, `Sandpile.sandpilePairingSelf_eq_zero_left_iff`, `Sandpile.sandpilePairingSelf_eq_zero_right_iff`: canonical symmetric nondegenerate self-duality of finite connected sandpile groups.
- `Sandpile.sandpileDualHom`, `Sandpile.sandpilePairingSelf_dualHom_left`, `Sandpile.sandpileDualHom_involutive`, `Sandpile.sandpileDualHom_id`, `Sandpile.sandpileDualHom_comp`, `Sandpile.sandpileDualHom_surjective_iff_injective`, `Sandpile.sandpileDualHom_injective_iff_surjective`, `Sandpile.sandpileMonoEquivEpi`: canonical involutive correspondence between sandpile monomorphisms and epimorphisms.
- `Sandpile.pathThreeGraph`, `Sandpile.cycleFourGraph`, and explicit positive/negative witnesses for `IsBoundary`, `IsInterior`, `Harmonic`, `StrictlyHarmonic`, `finrank_harmonicR`, `SandpileGroup`, `ExtendedSandpileGroup`, `sandpileSelfDuality`, `divisible_iff_pontryaginDual_torsionFree`, and `DirectLimitDualInvLimit`.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Schmidt & Verbitskiy 2009](https://doi.org/10.1007/s00220-009-0884-3), *Abelian Sandpiles and the Harmonic Model*; [Lang & Shkolnikov 2019](https://doi.org/10.1073/pnas.1812015116), *Harmonic dynamics of the abelian sandpile*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*


### Abelian Sandpile Dynamics, Confluence, and Recurrent-State Group

`PaperLib.Combinatorics.Sandpile.Dynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/Dynamics.lean) · 74 public theorems · 20 definitions · 1,152 lines

For a finite multigraph `G : Graph α β` with sink `s : V(G)`, this module formalizes abelian sandpile dynamics on `NonSink G s → ℕ`: non-loop vertex degrees `nonSinkDegree`, stability `IsStable`, legal single-vertex toppling `CanTopple` and `topple`, legal toppling sequences `IsLegalToppleSeq` with odometers `seqOdometer` and terminal configurations `applyToppleSeq`, termination via the Green potential `relaxWeight`, the least-action principle `seqOdometer_le_of_isStable`, order-independent relaxation `relax` (`φ°`), recurrent states `IsRecurrent`, the `AddCommGroup` structure on `RecurrentState G s hG` via `(φ, ψ) ↦ (φ + ψ)°`, and `RecurrentState G s hG ≃+ SandpileGroup G s` with unique coset decomposition and `C₄` witnesses.

**Main declarations**

- `Sandpile.nonSinkDegree`, `Sandpile.natCast_nonSinkDegree_eq_neg_reducedLaplacianMatrix`, `Sandpile.nonSinkDegree_pos`: non-loop degree, `-Δ_{v,v}` identity, and positivity.
- `Sandpile.IsStable`, `Sandpile.CanTopple`, `Sandpile.topple`, `Sandpile.natCast_topple_of_canTopple`: stability, toppling threshold, and `φ + Δ δ_v` transition.
- `Sandpile.applyToppleSeq`, `Sandpile.IsLegalToppleSeq`, `Sandpile.seqOdometer`, `Sandpile.natCast_applyToppleSeq_of_isLegalToppleSeq`: legal toppling sequences and odometers.
- `Sandpile.relaxWeight`, `Sandpile.relaxWeight_pos`, `Sandpile.exists_stabilizing_toppleSeq`, `Sandpile.seqOdometer_le_of_isStable`, `Sandpile.relax`, `Sandpile.isStable_relax`, `Sandpile.eq_relax_of_isLegalToppleSeq_of_isStable`, `Sandpile.relax_of_isStable`, `Sandpile.sub_relax_mem_range_reducedLaplacianHom`, `Sandpile.relax_add_relax_left`, `Sandpile.relax_add_relax_right`: termination, least-action, confluence, and abelianness.
- `Sandpile.IsRecurrent`, `Sandpile.RecurrentState`, `Sandpile.recurrentToSandpile`, `Sandpile.recurrentEquivSandpileGroup`, `Sandpile.existsUnique_recurrent_decomposition`, `Sandpile.existsUnique_recurrent_decomposition_pair`, `Sandpile.not_isRecurrent_zero_of_isInterior`: recurrent group, isomorphism with `SandpileGroup`, unique `f = φ + Δ H` decomposition, and `cycleFourGraph` witnesses.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*; [Holroyd, Levine, Mészáros et al. 2008](https://doi.org/10.1007/978-3-7643-8786-0_17), *Chip-Firing and Rotor-Routing on Directed Graphs*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*


### Functoriality of Discrete Laplacians, Harmonic Presheaves, and Lattice Open-Set Domains

`PaperLib.Combinatorics.Sandpile.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/Functoriality.lean) · 80 public theorems · 34 definitions · 1,127 lines

This module develops the category of locally finite loopless discrete Laplacian domains (possibly infinite, with or without sink) with principal-submatrix embeddings, proves preservation of interior vertices and exterior vanishing along embeddings, constructs the contravariant functors of configuration spaces, interior configuration spaces, interior Laplacians, and discrete harmonic functions to `AddCommGrpCat`, bridges finite loopless multigraphs with a sink to Laplacian domains, and constructs the covariant Euclidean open-set lattice functor `Ω ⊆ ℝ^d ↦ Ω ∩ ℤ^d` together with its composite contravariant harmonic presheaf.

**Main declarations**

- `Sandpile.LaplacianDomain`, `Sandpile.IsDomainInterior`, `Sandpile.IsDomainBoundary`, `Sandpile.DomainInterior`, `Sandpile.DomainBoundary`: locally finite loopless Laplacian domains and their row-sum interior/boundary partition.
- `Sandpile.LaplacianEmbedding`, `Sandpile.instCategoryLaplacianDomain`, `Sandpile.isDomainInterior_map`, `Sandpile.laplacian_eq_zero_of_notMem_range`, `Sandpile.mapDomainInterior`: principal-submatrix embeddings, category structure, interior preservation, and exterior vanishing.
- `Sandpile.domainLaplacianHom`, `Sandpile.domainInteriorLaplacianHom`, `Sandpile.DomainHarmonic`, `Sandpile.domainLaplacianHom_comp_of_isDomainInterior`, `Sandpile.domainInteriorLaplacianHom_comp`, `Sandpile.domainHarmonicPullback`, `Sandpile.domainFunFunctor`, `Sandpile.domainInteriorFunFunctor`, `Sandpile.domainInteriorLaplacianNatTrans`, `Sandpile.domainHarmonicFunctor`, `Sandpile.domainHarmonicInclNatTrans`: operators, harmonic submodules, pullback compatibility, and contravariant functors to `AddCommGrpCat`.
- `Sandpile.laplacianDomainOfGraph`, `Sandpile.isDomainInterior_laplacianDomainOfGraph_iff`, `Sandpile.domainLaplacianHom_laplacianDomainOfGraph`, `Sandpile.domainHarmonicEquivHarmonic`: canonical bridge from finite loopless multigraphs with a sink.
- `Sandpile.latticeLaplacian`, `Sandpile.laplacianDomainOfLatticeSet`, `Sandpile.isDomainInterior_laplacianDomainOfLatticeSet_iff`, `Sandpile.laplacianEmbeddingOfLatticeSubset`, `Sandpile.latticeSetToLaplacianDomain`, `Sandpile.latticePointsInOpen`, `Sandpile.opensToLaplacianDomain`, `Sandpile.opensHarmonicPresheaf`: nearest-neighbor lattice domains, covariant open-set functor, and contravariant harmonic presheaf.
- `Sandpile.linearHarmonicZ1`, `Sandpile.instNontrivialDomainHarmonicLatticeZ1`, `Sandpile.quad_notMem_domainHarmonic_latticeZ1`, `Sandpile.intervalThreeSet`, `Sandpile.exists_isDomainInterior_and_isDomainBoundary_intervalThree`: nontrivial witnesses.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Schmidt & Verbitskiy 2009](https://doi.org/10.1007/s00220-009-0884-3), *Abelian Sandpiles and the Harmonic Model*; [Lang & Shkolnikov 2019](https://doi.org/10.1073/pnas.1812015116), *Harmonic dynamics of the abelian sandpile*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*


### Instruction Stacks, Stochastic Toppling, and Diaconis–Fulton Confluence

`PaperLib.Combinatorics.Sandpile.InstructionStack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/InstructionStack.lean) · 49 public theorems · 9 definitions · 940 lines

Flags: 1 formalization caveat

Combinatorial theory of deterministic `{0, 1}`-valued instruction stacks and stack-driven sandpile toppling on finite sinked simple graphs `G : SimpleGraph (Option V)`, following Diaconis and Fulton.

**Main declarations**

- `SimpleGraph.SandpileInstruction`, `SimpleGraph.InstructionStack`, `SimpleGraph.allTrueStack`, `SimpleGraph.shiftStack`, `SimpleGraph.stoToppleAt`, `SimpleGraph.StoStackStep`, `SimpleGraph.stackIncoming`, `SimpleGraph.stackOutgoing`, `SimpleGraph.mass_balance_of_reflTransGen_stoStackStep`: single-step instructions, instruction stacks indexed by `V × ℕ`, odometer shifts, elementary stochastic toppling, augmented configuration-odometer transitions, non-sink mass monotonicity, and odometer mass balance.
- `SimpleGraph.stoToppleAt_comm`, `SimpleGraph.stoStackStep_diamond`, `SimpleGraph.odometer_le_of_reflTransGen_stable`, `SimpleGraph.unique_stable_of_reflTransGen_stoStackStep`, `SimpleGraph.stoGreedyStep`, `SimpleGraph.exists_reflTransGen_stoStackStep_iff_exists_stoGreedyStep`: stack local diamond property, odometer least-action bound, uniqueness of terminal stable state and odometer, and equivalence with finite-time greedy halting.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Holroyd, Levine, Mészáros et al. 2008](https://doi.org/10.1007/978-3-7643-8786-0_17), *Chip-Firing and Rotor-Routing on Directed Graphs*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*


### Graph Orientations, Hakimi's Criterion, and Stochastic Sandpile Recurrence

`PaperLib.Combinatorics.Sandpile.Orientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/Orientation.lean) · 40 public theorems · 15 definitions · 1,406 lines

Combinatorial characterization of stochastically recurrent sandpile configurations on finite connected sinked simple graphs `G : SimpleGraph (Option V)`, following Chan, Marckert, and Selig and Hakimi's orientation theorem.

**Main declarations**

- `SimpleGraph.NonSinkOrientation`, `SimpleGraph.NonSinkOrientation.toDigraph`, `SimpleGraph.NonSinkOrientation.equivDigraphOrientation`, `SimpleGraph.NonSinkOrientation.inDegree`, `SimpleGraph.NonSinkOrientation.inDegree_toDigraph`, `SimpleGraph.NonSinkOrientation.sum_inDegree_eq_card_edges_add_cross`, `SimpleGraph.NonSinkOrientation.card_induce_edgeFinset_le_sum_inDegree`, `SimpleGraph.DominatesOrientation`, `SimpleGraph.dominatesOrientation_iff_exists_digraph`: orientations of the induced non-sink subgraph `G[V]`, canonical equivalence with `{D : Digraph V // D.IsOrientationOf (G.comap Option.some)}`, compatibility with `Digraph.inDegree`, induced-subgraph edge-counting identities, and orientation domination.
- `SimpleGraph.dominatesOrientation_maxStableSandpile`, `SimpleGraph.dominatesOrientation_mono`, `SimpleGraph.dominatesOrientation_add_right`, `SimpleGraph.dominatesOrientation_of_stoToppleAt`, `SimpleGraph.dominatesOrientation_of_stoStackStep`, `SimpleGraph.dominatesOrientation_of_reflTransGen_stoStackStep`: orientation domination of `maxStableSandpile` via sink-distance orientation and invariance under grain addition and stochastic topplings.
- `SimpleGraph.dominatesOrientation_iff_forall_subset_edge_le_sum`, `SimpleGraph.dominatesOrientation_iff_forall_subset_two_mul_le`: Hakimi's subgraph-density characterization of orientation domination on `G[V]`.
- `SimpleGraph.dominatesOrientation_of_isStoRecurrent`, `SimpleGraph.isStoRecurrent_of_dominatesOrientation`, `SimpleGraph.isStoRecurrent_iff_dominatesOrientation`, `SimpleGraph.isStoRecurrent_iff_exists_digraph_isOrientationOf`, `SimpleGraph.isStoRecurrent_iff_forall_subset_edge_le_sum`, `SimpleGraph.isStoRecurrent_iff_forall_subset_two_mul_le`, `SimpleGraph.card_edges_le_sum_of_isStoRecurrent`: parent-tree drainage reachability and complete characterizations of `IsStoRecurrent`.
- `SimpleGraph.onesStableFinThree`, `SimpleGraph.dominatesOrientation_onesStableFinThree`, `SimpleGraph.isStoRecurrent_onesStableFinThree`, `SimpleGraph.not_isDetRecurrent_onesStableFinThree`, `SimpleGraph.exists_isStoRecurrent_and_not_isDetRecurrent_fin_three`: strictness witness separating `IsDetRecurrent` from `IsStoRecurrent` on `K₄ = (⊤ : SimpleGraph (Option (Fin 3)))`.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Chan, Marckert & Selig 2013](https://doi.org/10.1016/j.jcta.2013.07.004), *A natural stochastic extension of the sandpile model on a graph*; [Hakimi 1965](https://doi.org/10.1016/0016-0032(65)90340-6), *On the degrees of the vertices of a directed graph*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*


### Stochastic Sandpile Model, Stabilisation Law, and Markov Recurrence

`PaperLib.Combinatorics.Sandpile.Stochastic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/Stochastic.lean) · 45 public theorems · 12 definitions · 1,099 lines

Probabilistic theory of the stochastic sandpile model (SSM) on finite connected sinked simple graphs `G : SimpleGraph (Option V)`, equipping instruction stacks with the product `Bernoulli(p)` probability measure `ℙ_p` (`p ∈ (0, 1)`), proving almost-sure stabilisation, constructing the order-independent stabilisation law `stoStab` and the SSM Markov chain, and characterizing stochastic recurrence and its `p`-independence following Diaconis–Fulton and Chan–Marckert–Selig.

**Main declarations**

- `SimpleGraph.sandpileInstPMF`, `SimpleGraph.sandpileStackMeasure`, `SimpleGraph.queriedSlots`, `SimpleGraph.sandpileStackMeasure_map_shiftStack`, `SimpleGraph.indepFun_restrict_queriedSlots_shiftStack`: product Bernoulli instruction-stack measure, shift invariance, and independence of queried prefixes from shifted tails.
- `SimpleGraph.haltingStackSet`, `SimpleGraph.measurableSet_haltingStackSet`, `SimpleGraph.sandpileStackMeasure_haltingStackSet`, `SimpleGraph.stoTermConfig`, `SimpleGraph.stoStab`, `SimpleGraph.stoStab_apply_eq_measure`, `SimpleGraph.stoStab_val`, `SimpleGraph.stoStab_eq_bind_stoToppleAt`, `SimpleGraph.stoStab_add_eq_bind`: almost-sure stack stabilisation, order-independent stochastic stabilisation law, one-step Markov toppling decomposition, and stochastic Abelian addition compatibility.
- `SimpleGraph.ssmStepPMF`, `SimpleGraph.ssmKernel`, `SimpleGraph.IsStoRecurrent`, `SimpleGraph.stoStab_pos_iff_exists_stoStackStep`, `SimpleGraph.reaches_ssmKernel_iff_exists_add_stoStackStep`, `SimpleGraph.isStoRecurrent_iff_reaches_from_maxStableSandpile`, `SimpleGraph.isStoRecurrent_iff_ae_infinite_visits`, `SimpleGraph.isStoRecurrent_iff_of_mem_Ioo`, `SimpleGraph.IsDetRecurrent.isStoRecurrent`: the SSM Markov chain on `G.StableSandpile`, characterization and `p`-independence of stochastic recurrence for `p ∈ (0, 1)`, and inclusion of deterministically recurrent configurations.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Chan, Marckert & Selig 2013](https://doi.org/10.1016/j.jcta.2013.07.004), *A natural stochastic extension of the sandpile model on a graph*; [Holroyd, Levine, Mészáros et al. 2008](https://doi.org/10.1007/978-3-7643-8786-0_17), *Chip-Firing and Rotor-Routing on Directed Graphs*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*


### Subdivided Banana Multigraphs, Spanning Trees, and Cyclic Jacobians

`PaperLib.Combinatorics.Sandpile.SubdividedBanana` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Sandpile/SubdividedBanana.lean) · 81 public theorems · 26 definitions · 1,455 lines

Flags: 1 formalization caveat

This module formalizes the `s`-subdivided banana multigraph `B_s` on two poles `v₀, v₁` joined by `m` paths of positive lengths `s : Fin m → ℕ` (`0 < s i`), proves its looplessness, connectedness (`0 < m`), and simplicity (`∀ i, 2 ≤ s i`), establishes an explicit bijection for its spanning-tree edge sets yielding `τ(B_s) = ∑ i, ∏ j ≠ i, s j`, constructs the integer potential function `bananaPotential` whose reduced Laplacian equals `-τ(B_s) • (v₀ - v₁)`, derives the branch-generator presentation of `SandpileGroup`, proves the potential formula for the canonical sandpile pairing, and establishes the cyclic Jacobian and monodromy-pairing proposition of Gaudet--Jensen--Ranganathan--Wawrykow--Weisman (2018): when `∑ i, b_i = p^r` with `p` prime and `gcd(s i, p) = 1` for all `i`, `v₀ - v₁` generates a cyclic sandpile group isomorphic to `ZMod (p ^ r)` with monodromy pairing `⟨x, y⟩ = ((∏ i, s i) * x * y / p ^ r) mod ℤ`.

**Main declarations**

- `Sandpile.BananaVertex`, `Sandpile.bananaPoleZero`, `Sandpile.bananaPoleOne`, `Sandpile.bananaBranchVertex`, `Sandpile.BananaEdge`, `Sandpile.bananaPathEndpoint`, `Sandpile.subdividedBananaGraph`, `Sandpile.subdividedBananaGraph_connected`, `Sandpile.simple_subdividedBananaGraph`.
- `Sandpile.bananaBranchWeight`, `Sandpile.bananaSpanningTreeEdgeSet`, `Sandpile.mem_spanningTreeSets_subdividedBananaGraph_iff`, `Sandpile.bananaSpanningTreeEquiv`, `Sandpile.spanningTreeCount_subdividedBananaGraph`.
- `Sandpile.bananaSink`, `Sandpile.bananaPoleZeroNonSink`, `Sandpile.bananaBranchVertexNonSink`, `Sandpile.bananaPathEndpointNonSink`, `Sandpile.bananaPoleDiff`, `Sandpile.bananaPotential`, `Sandpile.reducedLaplacianMatrix_mulVec_bananaPotential`, `Sandpile.bananaPotentialEval`, `Sandpile.bananaPotentialToZMod`, `Sandpile.bananaBranchGen`, `Sandpile.smul_bananaBranchGen_eq_poleDiff`, `Sandpile.sum_bananaBranchGen_eq_zero`, `Sandpile.sandpileGroup_subdividedBananaGraph_span`.
- `Sandpile.bananaMonodromyPairing`, `Sandpile.bananaPotential_pairing_eq`, `Sandpile.pos_of_sum_bananaBranchWeight_eq_prime_pow`, `Sandpile.bananaSandpileGroupEquivZMod`, `Sandpile.subdividedBananaGraph_isAddCyclic`, `Sandpile.subdividedBananaGraph_pairing_formula`, `Sandpile.bananaMonodromyPairing_formula`.
- `Sandpile.bananaOneTwoLengths`, `Sandpile.bananaOneTwo_witness`, `Sandpile.bananaThreeThreeThreeLengths`, `Sandpile.bananaThreeThreeThree_witness`.

**Sources**: [Corry & Perkinson 2018](https://doi.org/10.1090/mbk/114), *Divisors and Sandpiles*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*


