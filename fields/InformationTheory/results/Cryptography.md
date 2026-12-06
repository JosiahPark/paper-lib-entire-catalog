# Cryptography

Area `PaperLib.InformationTheory.Cryptography` of DeepMind's PaperLib: 18 modules, 645 public theorems, 151 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AccessStructure/Basic` | 58 | Monotone Access Structures, Weighted Thresholds, and Secret Sharing Schemes |
| `AccessStructure/Compartmented` | 53 | Compartmented Access Structures, Coalition Reconstruction, and Uniform Privacy |
| `ConditionalDisclosure/Basic` | 57 | Conditional Disclosure of Secrets: Characteristic Graphs, Cover Number, and Entropic Schemes |
| `ConditionalDisclosure/Linear` | 33 | Linear Conditional Disclosure of Secrets, Overlap Projections, and Capacity |
| `DifferentialUniformity/Basic` | 32 | Multiplicative $c$-Differential Uniformity over Finite Fields |
| `InformationTheoreticSecrecy/SecrecyLeftoverHash` | 49 | Shannon Perfect Secrecy, Shamir Secret Sharing, and Leftover Hash Lemma |
| `LinearHashSmoothing/ConditionalEntropy` | 10 | Conditional Rényi Entropy Decomposition Bounds |
| `LinearHashSmoothing/Distances` | 35 | Variational Distances, Base-$q$ Rényi Metrics, and Divergence Bridges |
| `LinearHashSmoothing/DualDistance` | 16 | Linear-Hash Smoothing and Dual Distance Criterion |
| `LinearHashSmoothing/Smoothing` | 12 | Linear-Code Smoothing and Pathegama–Barg Random Linear Code Smoothing Theorem |
| `RandomnessExtractor/Defs` | 41 | Min-Entropy, Weak Sources, and Strong Seeded Randomness Extractors |
| `RandomnessExtractor/LeftoverHash` | 22 | Leftover Hash Lemma |
| `RandomnessExtractor/UniversalHash` | 25 | Universal Hash Families |
| `SecretSharing/AccessStructure` | 9 | The Ding–Yuan Access-Structure Enumeration Theorem |
| `SecretSharing/MasseyScheme` | 30 | Minimal Codewords, Ashikhmin–Barg Criterion, and Massey Secret Sharing |
| `SemilinearWeightInterop/SemilinearCoweightBridge` | 61 | Semilinear Monomial Equivalences, Automorphism Groups, and Generalized Coweights |
| `ShannonShamirUniversalHash/ShannonPerfectSecrecyShamirLeftoverHash` | 38 | Shannon Perfect Secrecy, Shamir Secret Sharing, and the Leftover Hash Lemma |
| `UnimodularCazacBjorckInterop/UnimodularAmbiguityCazacBjorckMoyanoBridge` | 64 | Unimodular Ambiguity, Björck CAZAC, and Moyano Radar Volume Bridge |

### Monotone Access Structures, Weighted Thresholds, and Secret Sharing Schemes

`PaperLib.InformationTheory.Cryptography.AccessStructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/AccessStructure/Basic.lean) · 58 public theorems · 19 definitions · 890 lines

This module develops general monotone access structures on a participant type `P`, minimal authorized and maximal unauthorized coalitions, threshold and weighted threshold access structures (including the positive-weight perturbation theorem and the real-to-integer weight rationalization theorem on finite participant sets), general secret sharing schemes with unique secret recovery, the no-discarding condition and essential-participant share-size lower bound, information rates and ideal schemes, and concrete non-vacuity witnesses.

**Main definitions**

- `PaperLib.SecretSharing.AccessStructure`: monotone families of authorized finite coalitions `Finset P`, equipped with `SetLike`, `PartialOrder`, and `BoundedOrder` instances.
- `PaperLib.SecretSharing.AccessStructure.IsMinimalAuthorized`, `PaperLib.SecretSharing.AccessStructure.IsMaximalUnauthorized`, `PaperLib.SecretSharing.AccessStructure.minimalAuthorized`, `PaperLib.SecretSharing.AccessStructure.maximalUnauthorized`: minimal authorized and maximal unauthorized coalitions.
- `PaperLib.SecretSharing.AccessStructure.threshold`, `PaperLib.SecretSharing.AccessStructure.ofWeights`, `PaperLib.SecretSharing.AccessStructure.IsWeightedThreshold`, `PaperLib.SecretSharing.AccessStructure.IsIntWeightedThreshold`: threshold and weighted threshold access structures.
- `PaperLib.SecretSharing.AccessStructure.IsEssential`, `PaperLib.SecretSharing.SecretSharingScheme`, `PaperLib.SecretSharing.DeterministicScheme`, `PaperLib.SecretSharing.SecretSharingScheme.shareSet`, `PaperLib.SecretSharing.SecretSharingScheme.IsNoDiscarding`, `PaperLib.SecretSharing.SecretSharingScheme.informationRate`, `PaperLib.SecretSharing.SecretSharingScheme.IsIdeal`: essential participants, general and deterministic secret sharing schemes, share sets, no-discarding, information rate, and ideal schemes.
- `PaperLib.SecretSharing.weightedThresholdExample`, `PaperLib.SecretSharing.additiveSchemeZMod5`: concrete non-threshold weighted threshold access structure on `Fin 3` and ideal `(2, 2)` additive secret sharing scheme over `ZMod 5`.

**Main results**

- `PaperLib.SecretSharing.AccessStructure.exists_isMinimalAuthorized_subset`, `PaperLib.SecretSharing.AccessStructure.exists_isMaximalUnauthorized_superset`, `PaperLib.SecretSharing.AccessStructure.mem_iff_forall_isMaximalUnauthorized`: existence and minimal-maximal duality for monotone access structures.
- `PaperLib.SecretSharing.AccessStructure.isWeightedThreshold_ofWeights`, `PaperLib.SecretSharing.AccessStructure.isIntWeightedThreshold_iff_isWeightedThreshold`: positive-weight perturbation for non-negative real weights and equivalence between positive real weights and positive integer weights on finite participant sets.
- `PaperLib.SecretSharing.AccessStructure.isEssential_iff_exists_isMinimalAuthorized`, `PaperLib.SecretSharing.SecretSharingScheme.card_secrets_le_card_shareSet`, `PaperLib.SecretSharing.SecretSharingScheme.one_le_informationRate`, `PaperLib.SecretSharing.SecretSharingScheme.isIdeal_iff_of_card_secrets_le`: essential-participant characterization, share-size lower bound `|S| ≤ |Σ_i|`, and information-rate ideality criteria.

**Literature-linked results**

- *theorem, exact match* — Proves that every real weighted threshold access structure on a finite participant set admits an integer weight representation, characterizes essential participants via minimal authorized coalitions, separates weighted from unweighted thresholds, and verifies idealness of the additive ℤ/5ℤ scheme. (5 declarations; Beimel, Tassa & Weinreb 2008)

**Sources**: [Stinson 1992](https://doi.org/10.1007/bf00125203), *An explication of secret sharing schemes*; [Beimel, Tassa & Weinreb 2008](https://doi.org/10.1137/s0895480104445654), *Characterizing Ideal Weighted Threshold Secret Sharing*


### Compartmented Access Structures, Coalition Reconstruction, and Uniform Privacy

`PaperLib.InformationTheory.Cryptography.AccessStructure.Compartmented` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/AccessStructure/Compartmented.lean) · 53 public theorems · 13 definitions · 893 lines

This module develops compartmented access structures with lower bounds (`LCAS`), contiguous partition constructors indexed by compartment sizes, and coalition-level secret reconstruction, uniform privacy, and perfect idealness predicates for `PaperLib.SecretSharing.SecretSharingScheme`.

**Main definitions**

- `PaperLib.SecretSharing.CompartmentedAccessStructure`, `PaperLib.SecretSharing.CompartmentedAccessStructure.compartmentSize`, `PaperLib.SecretSharing.CompartmentedAccessStructure.compartmentOf`, `PaperLib.SecretSharing.CompartmentedAccessStructure.toAccessStructure`: monotone compartmented access structures with lower bounds (`LCAS`) on finite participant and compartment index types.
- `PaperLib.SecretSharing.cumulativeSize`, `PaperLib.SecretSharing.indexedParticipant`, `PaperLib.SecretSharing.CompartmentedAccessStructure.ofSizes`: canonical construction of a contiguous compartmented access structure from compartment sizes.
- `PaperLib.SecretSharing.SecretSharingScheme.CanReconstruct`, `PaperLib.SecretSharing.SecretSharingScheme.BlocksUnauthorizedReconstruction`, `PaperLib.SecretSharing.SecretSharingScheme.HasUniformPrivacy`, `PaperLib.SecretSharing.SecretSharingScheme.IsPerfectIdeal`: coalition reconstruction, unauthorized reconstruction blocking, information-theoretic uniform privacy, and perfect idealness (`HasUniformPrivacy ∧ IsIdeal`).
- `PaperLib.SecretSharing.additiveTwoPartyScheme`, `PaperLib.SecretSharing.compartmentedOfSizesExample`: concrete non-vacuity and sharpness witnesses.

**Main results**

- `PaperLib.SecretSharing.CompartmentedAccessStructure.sum_compartmentSize`, `PaperLib.SecretSharing.CompartmentedAccessStructure.toAccessStructure_unique_eq_threshold`, `PaperLib.SecretSharing.CompartmentedAccessStructure.globalThreshold_eq_and_eq_singleton_univ`: structural cardinality identities, single-compartment reduction to a threshold access structure, and boundary characterization `Γ_L = {P}` when `t_u = n_u` for all `u`.
- `PaperLib.SecretSharing.CompartmentedAccessStructure.notMem_toAccessStructure_singleton_of_two_le` excludes singleton coalitions when there are at least two compartments.
- `PaperLib.SecretSharing.SecretSharingScheme.canReconstruct_iff_recover_unique`, `PaperLib.SecretSharing.SecretSharingScheme.HasUniformPrivacy.isNoDiscarding`, `PaperLib.SecretSharing.additiveTwoPartyScheme_hasUniformPrivacy`, `PaperLib.SecretSharing.additiveTwoPartyScheme_isPerfectIdeal`, `PaperLib.SecretSharing.compartmentedOfSizesExample_props`: reconstruction equivalence, privacy-to-no-discarding implication, and verified witness properties.

**Literature-linked results**

- *theorem, exact match* — Proves compartment size/threshold invariants and verifies uniform privacy and perfect idealness for the additive two-party scheme along with a concrete LCAS witness. (5 declarations; Stinson 1992)

**Sources**: [Stinson 1992](https://doi.org/10.1007/bf00125203), *An explication of secret sharing schemes*; [Chen, Tang & Lin 2019](https://doi.org/10.1007/s10623-019-00657-2), *Efficient explicit constructions of compartmented secret sharing schemes*; [Wang, Xiang & Fu 2016](https://doi.org/10.1007/s12095-016-0205-6), *Secret sharing schemes for compartmented access structures*


### Conditional Disclosure of Secrets: Characteristic Graphs, Cover Number, and Entropic Schemes

`PaperLib.InformationTheory.Cryptography.ConditionalDisclosure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/ConditionalDisclosure/Basic.lean) · 57 public theorems · 27 definitions · 1,074 lines

Foundational formalization of Conditional Disclosure of Secrets (CDS) in Lean under standard Lean axioms:

1. **Characteristic bipartite graphs** (`PaperLib.InformationTheory.CDSInstance`, `PaperLib.InformationTheory.CDSInstance.ofFunction`): pairs of edge-disjoint bipartite simple graphs `(G_Q, G_U)` on `α ⊕ β` encoding qualified (authorized) and unqualified (unauthorized) input pairs, with bipartite adjacency, edge-disjointness, and coloring API.
2. **Connected qualified edge covers and minimum cover number** (`PaperLib.InformationTheory.CDSInstance.IsQualifiedPath`, `PaperLib.InformationTheory.CDSInstance.IsUnqualifiedPath`, `PaperLib.InformationTheory.CDSInstance.IsInternalQualifiedEdge`, `PaperLib.InformationTheory.CDSInstance.IsConnectedEdgeCover`, `PaperLib.InformationTheory.CDSInstance.pairCoverNumber`, `PaperLib.InformationTheory.CDSInstance.minCoverNumber`): connected subgraphs of `G_Q` covering an unqualified path together with an internal qualified edge, the universal lower bound `5 ≤ M.card` (`PaperLib.InformationTheory.CDSInstance.five_le_card_of_isConnectedEdgeCover`, `PaperLib.InformationTheory.CDSInstance.five_le_pairCoverNumber`, `PaperLib.InformationTheory.CDSInstance.five_le_minCoverNumber`) proved via bipartite walk parity, edge-disjointness, and the connected-graph edge bound `|V(M)| - 1 ≤ |M|`, and a sharp `5`-edge witness (`PaperLib.InformationTheory.CDSInstance.fiveEdgeWitness`).
3. **Entropic CDS schemes and capacity** (`PaperLib.InformationTheory.EntropicCDSScheme`, `PaperLib.InformationTheory.EntropicCDSScheme.probMeasure`, `PaperLib.InformationTheory.EntropicCDSScheme.secretRV`, `PaperLib.InformationTheory.EntropicCDSScheme.noiseRV`, `PaperLib.InformationTheory.EntropicCDSScheme.jointSignalRV`, `PaperLib.InformationTheory.EntropicCDSScheme.IsCDSScheme`, `PaperLib.InformationTheory.EntropicCDSScheme.rate`, `PaperLib.InformationTheory.CDSInstance.AchievableEntropicRate`, `PaperLib.InformationTheory.CDSInstance.entropicCapacity`): uniform secret-and-noise probability spaces, independence of secret and noise, secret entropy evaluation, deterministic signal conditional entropy vanishing, scheme correctness and security, communication rate `L / (2 * N)`, and non-vacuity witnesses over `ZMod 2`.

**Main definitions**

- `PaperLib.InformationTheory.CDSInstance`, `PaperLib.InformationTheory.CDSInstance.ofFunction`.
- `PaperLib.InformationTheory.CDSInstance.IsQualifiedPath`, `PaperLib.InformationTheory.CDSInstance.IsUnqualifiedPath`, `PaperLib.InformationTheory.CDSInstance.IsInternalQualifiedEdge`, `PaperLib.InformationTheory.CDSInstance.IsConnectedEdgeCover`, `PaperLib.InformationTheory.CDSInstance.pairCoverNumber`, `PaperLib.InformationTheory.CDSInstance.minCoverNumber`.
- `PaperLib.InformationTheory.EntropicCDSScheme`, `PaperLib.InformationTheory.EntropicCDSScheme.probMeasure`, `PaperLib.InformationTheory.EntropicCDSScheme.secretRV`, `PaperLib.InformationTheory.EntropicCDSScheme.noiseRV`, `PaperLib.InformationTheory.EntropicCDSScheme.jointSignalRV`, `PaperLib.InformationTheory.EntropicCDSScheme.IsCDSScheme`, `PaperLib.InformationTheory.EntropicCDSScheme.rate`, `PaperLib.InformationTheory.CDSInstance.AchievableEntropicRate`, `PaperLib.InformationTheory.CDSInstance.entropicCapacity`.

**Main results**

- `PaperLib.InformationTheory.CDSInstance.five_le_card_of_isConnectedEdgeCover`, `PaperLib.InformationTheory.CDSInstance.five_le_pairCoverNumber`, `PaperLib.InformationTheory.CDSInstance.five_le_minCoverNumber`, `PaperLib.InformationTheory.CDSInstance.fiveEdgeWitness_minCoverNumber`.
- `PaperLib.InformationTheory.EntropicCDSScheme.secretRV_indepFun_noiseRV`, `PaperLib.InformationTheory.EntropicCDSScheme.shannonEntropyRVReal_secretRV`, `PaperLib.InformationTheory.EntropicCDSScheme.condEntropyRVReal_jointSignalRV_self`, `PaperLib.InformationTheory.EntropicCDSScheme.IsCDSScheme.indepFun_of_unqualified`, `PaperLib.InformationTheory.CDSInstance.rate_le_one_of_isCDSScheme`, `PaperLib.InformationTheory.CDSInstance.entropicCapacity_le_one_of_qualified_adj`, `PaperLib.InformationTheory.EntropicCDSScheme.eqTwoBitScheme_isCDSScheme`.

**Sources**: [Cramer, Damgård & Nielsen 2015](https://doi.org/10.1017/cbo9781107337756), *Secure Multiparty Computation and Secret Sharing*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Gertner, Ishai, Kushilevitz & Malkin 2000](https://doi.org/10.1006/jcss.1999.1689), *Protecting data privacy in private information retrieval schemes*


### Linear Conditional Disclosure of Secrets, Overlap Projections, and Capacity

`PaperLib.InformationTheory.Cryptography.ConditionalDisclosure.Linear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/ConditionalDisclosure/Linear.lean) · 33 public theorems · 10 definitions · 1,077 lines

Foundational formalization of vector-linear Conditional Disclosure of Secrets (CDS) schemes over fields, noise-overlap projections, subspace-invariant signal alignment, linear CDS capacity, and the bridge to entropic CDS capacity in Lean under standard Lean axioms:

1. **Linear CDS schemes and overlap projections** (`PaperLib.InformationTheory.LinearCDSScheme`, `PaperLib.InformationTheory.LinearCDSScheme.noiseRowSpan`, `PaperLib.InformationTheory.LinearCDSScheme.noiseOverlapDim`, `PaperLib.InformationTheory.LinearCDSScheme.IsOverlapProjection`, `PaperLib.InformationTheory.LinearCDSScheme.exists_isOverlapProjection`, `PaperLib.InformationTheory.LinearCDSScheme.mul_eq_comp_of_mul_noise_mem`, `PaperLib.InformationTheory.LinearCDSScheme.rank_secret_diff_eq_of_isOverlapProjection`, `PaperLib.InformationTheory.LinearCDSScheme.secret_proj_eq_iff_of_isOverlapProjection`): `LinearCDSScheme` models linear CDS schemes with full-row-rank shared-noise precoders `(noiseMatrix v).rank = N` (with `0 < N`), which rules out unmasked secret coordinates on vertices without unqualified neighbors and is essential for basis-invariance of `IsOverlapProjection` and the `1 / 2` linear capacity upper bound on arbitrary qualified graphs; intersection subspaces `noiseRowSpan u ⊓ noiseRowSpan v` of dimension `noiseOverlapDim u v`; existence of overlap projection pairs `(Pu, Pv)`; unique factorization of row-aligned matrices through `Pu`; and basis-invariance of both the qualified secret-difference rank and the unqualified secret-projection equality.
2. **Linear feasibility, alignment laws, and capacity** (`PaperLib.InformationTheory.LinearCDSScheme.IsFeasible`, `PaperLib.InformationTheory.LinearCDSScheme.isFeasible_iff_forall`, `PaperLib.InformationTheory.LinearCDSScheme.IsFeasible.noiseAlignment`, `PaperLib.InformationTheory.LinearCDSScheme.IsFeasible.signalAlignment`, `PaperLib.InformationTheory.LinearCDSScheme.IsFeasible.mul_secret_eq_of_mul_noise_eq`, `PaperLib.InformationTheory.LinearCDSScheme.rate`, `PaperLib.InformationTheory.CDSInstance.AchievableLinearRate`, `PaperLib.InformationTheory.CDSInstance.linearCapacity`, `PaperLib.InformationTheory.CDSInstance.le_linearCapacity_of_isFeasible`, `PaperLib.InformationTheory.CDSInstance.linearCapacity_le_half_of_qualified_adj`): equivalence of existential and universal overlap-projection feasibility, qualified noise alignment `S.L ≤ S.noiseOverlapDim u v`, unqualified signal alignment, subspace-invariant signal alignment for arbitrary noise-aligned matrices, and the `1 / 2` capacity upper bound on arbitrary qualified graphs.
3. **Entropic embedding and non-vacuity witnesses** (`PaperLib.InformationTheory.LinearCDSScheme.toEntropicCDSScheme`, `PaperLib.InformationTheory.LinearCDSScheme.toEntropicCDSScheme_isCDSScheme`, `PaperLib.InformationTheory.CDSInstance.linearCapacity_le_entropicCapacity`, `PaperLib.InformationTheory.LinearCDSScheme.eqTwoBitScheme`, `PaperLib.InformationTheory.LinearCDSScheme.eqTwoBitScheme_isFeasible`, `PaperLib.InformationTheory.CDSInstance.eqTwoBitWitness_linearCapacity`): every feasible finite-field linear CDS scheme induces an entropic CDS scheme of identical rate (via linear decoding on qualified pairs and affine translation invariance of uniform shared randomness on unqualified pairs), yielding `G.linearCapacity ≤ G.entropicCapacity`, together with a concrete `ZMod 2` non-vacuity witness achieving rate `1 / 2`.

**Main definitions**

- `PaperLib.InformationTheory.LinearCDSScheme`, `PaperLib.InformationTheory.LinearCDSScheme.noiseRowSpan`, `PaperLib.InformationTheory.LinearCDSScheme.noiseOverlapDim`, `PaperLib.InformationTheory.LinearCDSScheme.IsOverlapProjection`, `PaperLib.InformationTheory.LinearCDSScheme.IsFeasible`, `PaperLib.InformationTheory.LinearCDSScheme.rate`, `PaperLib.InformationTheory.CDSInstance.AchievableLinearRate`, `PaperLib.InformationTheory.CDSInstance.linearCapacity`, `PaperLib.InformationTheory.LinearCDSScheme.toEntropicCDSScheme`, `PaperLib.InformationTheory.LinearCDSScheme.eqTwoBitScheme`.

**Main results**

- `PaperLib.InformationTheory.LinearCDSScheme.exists_isOverlapProjection`, `PaperLib.InformationTheory.LinearCDSScheme.mul_eq_comp_of_mul_noise_mem`, `PaperLib.InformationTheory.LinearCDSScheme.rank_secret_diff_eq_of_isOverlapProjection`, `PaperLib.InformationTheory.LinearCDSScheme.secret_proj_eq_iff_of_isOverlapProjection`, `PaperLib.InformationTheory.LinearCDSScheme.isFeasible_iff_forall`, `PaperLib.InformationTheory.LinearCDSScheme.IsFeasible.noiseAlignment`, `PaperLib.InformationTheory.LinearCDSScheme.IsFeasible.signalAlignment`, `PaperLib.InformationTheory.LinearCDSScheme.IsFeasible.mul_secret_eq_of_mul_noise_eq`, `PaperLib.InformationTheory.CDSInstance.linearCapacity_le_half_of_qualified_adj`, `PaperLib.InformationTheory.LinearCDSScheme.toEntropicCDSScheme_isCDSScheme`, `PaperLib.InformationTheory.CDSInstance.linearCapacity_le_entropicCapacity`, `PaperLib.InformationTheory.LinearCDSScheme.eqTwoBitScheme_isFeasible`, `PaperLib.InformationTheory.CDSInstance.eqTwoBitWitness_linearCapacity`.

**Sources**: [Cramer, Damgård & Nielsen 2015](https://doi.org/10.1017/cbo9781107337756), *Secure Multiparty Computation and Secret Sharing*; [Gertner, Ishai, Kushilevitz & Malkin 2000](https://doi.org/10.1006/jcss.1999.1689), *Protecting data privacy in private information retrieval schemes*


### Multiplicative $c$-Differential Uniformity over Finite Fields

`PaperLib.InformationTheory.Cryptography.DifferentialUniformity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/DifferentialUniformity/Basic.lean) · 32 public theorems · 7 definitions · 506 lines

For a function $f : F \to F$ on a finite field $F$ and elements $a, b, c \in F$, the multiplicative $c$-derivative of $f$ with respect to $a$ is ${}_c D_a f(x) = f(x + a) - c f(x)$, and the $c$-differential entry ${}_c \Delta_f(a, b) = \#\{x \in F : f(x + a) - c f(x) = b\}$ counts preimages of $b$ under ${}_c D_a f$. The $c$-differential uniformity of $f$ is ${}_c \Delta_f = \max \{ {}_c \Delta_f(a, b) : a, b \in F,\; a \ne 0 \text{ if } c = 1 \}$, which specializes at $c = 1$ to classical differential uniformity.

**Main declarations**

- `PaperLib.FiniteField.cDiffDeriv`, `PaperLib.FiniteField.cDiffCount`, `PaperLib.FiniteField.cDiffMaxOne`, `PaperLib.FiniteField.cDiffUniformity`: multiplicative $c$-derivative, $c$-differential multiplicity, unit-shift maximum ${}_c \Delta_f(1, \cdot)$, and $c$-differential uniformity ${}_c \Delta_f$.
- `PaperLib.FiniteField.IsDifferentiallyCUniform`, `PaperLib.FiniteField.IsPerfectCNonlinear`, `PaperLib.FiniteField.IsAlmostPerfectCNonlinear`: $(c, \delta)$-uniformity, perfect $c$-nonlinearity ($\mathrm{P}c\mathrm{N}$, ${}_c \Delta_f = 1$), and almost perfect $c$-nonlinearity ($\mathrm{AP}c\mathrm{N}$, ${}_c \Delta_f = 2$).
- `PaperLib.FiniteField.cDiffUniformity_le_iff`, `PaperLib.FiniteField.cDiffCount_le_cDiffUniformity`, `PaperLib.FiniteField.one_le_cDiffMaxOne`, `PaperLib.FiniteField.one_le_cDiffUniformity`, `PaperLib.FiniteField.cDiffCount_le_of_ringHom`: characterization, lower bounds, and subfield embedding monotonicity of $c$-differential counts.
- `PaperLib.FiniteField.cDiffUniformity_pow`, `PaperLib.FiniteField.cDiffUniformity_pow_le`, `PaperLib.FiniteField.cDiffUniformity_one_pow`: Yan--Mesnager--Zhou reduction of ${}_c \Delta_{x^d}$ for $c \ne 1$ to $\max(\max_{b \in F} {}_c \Delta_{x^d}(1, b), \gcd(d, |F| - 1))$, together with the $c = 1$ comparison and concrete witnesses on `ZMod 3`.

**Sources**: [Ellingsen, Felke, Riera et al. 2020](https://doi.org/10.1109/tit.2020.2971988), *c-differentials, multiplicative uniformity, and (almost) perfect c-nonlinearity*; [Nyberg 1994](https://doi.org/10.1007/3-540-48285-7_6), *Differentially uniform mappings for cryptography*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Shannon Perfect Secrecy, Shamir Secret Sharing, and Leftover Hash Lemma

`PaperLib.InformationTheory.Cryptography.InformationTheoreticSecrecy.SecrecyLeftoverHash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/InformationTheoreticSecrecy/SecrecyLeftoverHash.lean) · 49 public theorems · 11 definitions · 1,490 lines

Flags: 1 formalization caveat

Unified information-theoretic secrecy and randomness extraction in `InformationTheory.NetworkCrypto`, proved under standard Lean axioms:

1. **Shannon Perfect Secrecy & One-Time Pad Tightness**:
- `HasPerfectSecrecy`, `shannon_perfectSecrecy_keyCard_ge`, `shannon_perfectSecrecy_entropy_ge`, `hasPerfectSecrecy_groupOTP`, `hasPerfectSecrecy_addGroupOTP`, `hasPerfectSecrecy_iff_uniform_and_bijective_of_card_eq`, and concrete witnesses.
2. **Shamir `(t, n)` Threshold Secret Sharing**:
- `exists_shamirEvalPoints`, `shamirPoly`, `shamirShare`, `shamirReconstruct`, `shamirReconstruct_eq`, `shamirShare_restrict_uniform`, `shamirShare_hasPerfectSecrecy`, `shamirSecretSharing_perfectThreshold`, and `(2, 3)`-threshold witnesses over `ZMod 5`.
3. **Impagliazzo–Levin–Luby Leftover Hash Lemma**:
- `IsTwoUniversalHash`, `IsStronglyTwoUniversalHash`, `pmfL1Dist_eq_two_mul_statisticalDistance`, `pmfCollisionProb_eq_exp_neg_renyiTwo`, `pmfMinEntropy_le_pmfRenyiTwo`, `leftoverHashLemma_l1_collision_le`, `leftoverHashLemma_l1_renyiTwo_le`, `leftoverHashLemma_tv_renyiTwo_le`, `leftoverHashLemma_l1_minEntropy_le`, `leftoverHashLemma_sideInfo_l1_le`, and concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`HasPerfectSecrecy`, `hasPerfectSecrecy_iff`, `hasPerfectSecrecy_iff_mutualInfo_eq_zero`, `hasPerfectSecrecy_iff_posterior_eq_prior`, `hasPerfectSecrecy_iff_likelihood_const`, `shannon_perfectSecrecy_keyCard_ge`, `shannon_perfectSecrecy_entropy_ge`, `hasPerfectSecrecy_groupOTP`, `hasPerfectSecrecy_addGroupOTP`, `hasPerfectSecrecy_iff_uniform_and_bijective_of_card_eq`, `exists_zmod3_otp_and_fin2_impossibility`, `exists_shamirEvalPoints`, `shamirPoly`, `shamirPoly_eval_zero`, `shamirPoly_degree_lt`, `shamirPoly_coeff_zero`, `shamirPoly_coeff_succ`, `shamirPoly_ext`, `shamirShare`, `shamirReconstruct`, `shamirReconstruct_eq`, `shamirShare_restrict_uniform`, `shamirShare_hasPerfectSecrecy`, `shamirSecretSharing_perfectThreshold`, `exists_shamir_zmod5_two_three_witness`, `IsTwoUniversalHash`, `isTwoUniversalHash_iff`, `isTwoUniversalHash_iff_div_le`, `IsStronglyTwoUniversalHash`, `isStronglyTwoUniversalHash_iff`, `IsStronglyTwoUniversalHash.isTwoUniversalHash`, `isStronglyTwoUniversalHash_affineField`, `pmfL1Dist_eq_two_mul_statisticalDistance`, `pmfCollisionProb_eq_exp_neg_renyiTwo`, `pmfMinEntropy_le_pmfRenyiTwo`, `pmfCollisionProb_le_exp_neg_minEntropy`, `leftoverHashLemma_l1_collision_le`, `leftoverHashLemma_l1_renyiTwo_le`, `leftoverHashLemma_tv_renyiTwo_le`, `leftoverHashLemma_l1_minEntropy_le` …

**Sources**: [Cramer, Damgård & Nielsen 2015](https://doi.org/10.1017/cbo9781107337756), *Secure Multiparty Computation and Secret Sharing*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Shannon 1949](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x), *Communication Theory of Secrecy Systems*; [Shamir 1979](https://doi.org/10.1145/359168.359176), *How to Share a Secret*; [Carter & Wegman 1979](https://doi.org/10.1016/0022-0000(79)90044-8), *Universal classes of hash functions*; [Dodis, Ostrovsky, Reyzin & Smith 2008](https://doi.org/10.1137/060651380), *Fuzzy Extractors: How to Generate Strong Keys from Biometrics and Other Noisy Data*; [Håstad, Impagliazzo, Levin & Luby 1999](https://doi.org/10.1137/s0097539793244708), *A pseudorandom generator from any one-way function*


### Conditional Rényi Entropy Decomposition Bounds

`PaperLib.InformationTheory.Cryptography.LinearHashSmoothing.ConditionalEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/LinearHashSmoothing/ConditionalEntropy.lean) · 10 public theorems · 5 definitions · 543 lines

This module defines coordinate-subset marginal distributions `PaperLib.InformationTheory.marginalPMF` and conditional slice distributions `PaperLib.InformationTheory.condSlicePMF` on product spaces `I → A`, bridges conditional slices to first-coordinate conditional distributions `PaperLib.InformationTheory.condFstPMF`, and proves the conditional Rényi entropy decomposition bounds (`\label{thm:lhs-conditional-renyi}`).

**Main declarations**

- `PaperLib.InformationTheory.marginalPMF`, `PaperLib.InformationTheory.marginalPMF_def`, `PaperLib.InformationTheory.marginalPMF_apply`, `PaperLib.InformationTheory.marginalPMF_apply_fintype`: marginal probability mass function of `pX : PMF (I → A)` on a finite coordinate subset `R : Finset I`.
- `PaperLib.InformationTheory.condSlicePMF`, `PaperLib.InformationTheory.condSlicePMF_def`, `PaperLib.InformationTheory.condSlicePMF_apply`, `PaperLib.InformationTheory.toReal_condSlicePMF_apply`, `PaperLib.InformationTheory.support_condSlicePMF`: conditional slice probability mass function of `pX : PMF (I → A)` given coordinate restriction `(fun i : R ↦ x i.1) = z` for `z ∈ (marginalPMF pX R).support`.
- `PaperLib.InformationTheory.exists_mem_support_renyiEntropyBase_le_sub`: product conditional Rényi entropy bound $\min_{y \in \mathrm{supp}(p_Y)} H_p^{(q)}(X \mid Y = y) \le H_p^{(q)}(X, Y) - H_p^{(q)}(Y)$ for $q > 1$ and $p > 1$.
- `PaperLib.InformationTheory.exists_mem_support_condSlicePMF_renyiEntropyBase_le`: coordinate-slice conditional Rényi entropy bound $\min_{z \in \mathrm{supp}(p_{X_R})} H_p^{(q)}(X \mid X_R = z) \le H_p^{(q)}(X) - H_p^{(q)}(X_R)$ on `Fin n → A`.
- `PaperLib.InformationTheory.exists_mem_powersetCard_support_renyiEntropyBase_le`: uniform $r$-subset conditional Rényi entropy bound $\min_{R \in \binom{[n]}{r},\, z \in \mathrm{supp}(p_{X_R})} H_p^{(q)}(X \mid X_R = z) \le H_p^{(q)}(X) - \max_{R \in \binom{[n]}{r}} H_p^{(q)}(X_R)$.

**Literature-linked results**

- *theorem, close match* — Support characterizations and worst-case support conditional Rényi entropy decomposition bounds over coordinate subsets. (10 declarations; Pathegama & Barg 2025)

**Sources**: [Pathegama & Barg 2025](https://doi.org/10.1109/tit.2025.3619440), *Rényi Divergence-Based Uniformity Guarantees for k-Universal Hash Functions*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Variational Distances, Base-$q$ Rényi Metrics, and Divergence Bridges

`PaperLib.InformationTheory.Cryptography.LinearHashSmoothing.Distances` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/LinearHashSmoothing/Distances.lean) · 35 public theorems · 8 definitions · 952 lines

Flags: 5 formalization caveats

This module defines total variation ($\ell_1$) distance `PaperLib.InformationTheory.tvDistPMF` and $p$-variational distance `PaperLib.InformationTheory.pVarDist` on finite probability mass functions, first-coordinate conditional distributions `PaperLib.InformationTheory.condFstPMF`, base-$q$ Rényi entropy `PaperLib.InformationTheory.renyiEntropyBase`, base-$q$ Rényi divergence `PaperLib.InformationTheory.renyiDivBase`, base-$q$ Kullback–Leibler divergence `PaperLib.InformationTheory.klDivBase`, and base-$q$ mutual information `PaperLib.InformationTheory.mutualInfoBase` and `PaperLib.InformationTheory.mutualInfoRVBase`, and proves the quantitative metric and divergence bridges (`prop:lhs-bridges`).

**Main declarations**

- `PaperLib.InformationTheory.tvDistPMF`, `PaperLib.InformationTheory.tvDistPMF_def`, `PaperLib.InformationTheory.tvDistPMF_self`, `PaperLib.InformationTheory.tvDistPMF_comm`, `PaperLib.InformationTheory.tvDistPMF_nonneg`, `PaperLib.InformationTheory.tvDistPMF_triangle`: $\ell_1$ total variation distance on finite `PMF`s.
- `PaperLib.InformationTheory.pVarDist`, `PaperLib.InformationTheory.pVarDist_def`, `PaperLib.InformationTheory.pVarDist_self`, `PaperLib.InformationTheory.pVarDist_comm`, `PaperLib.InformationTheory.pVarDist_nonneg`, `PaperLib.InformationTheory.pVarDist_rpow_eq_of_pos`, `PaperLib.InformationTheory.pVarDist_pow_nat_eq`: $p$-variational distance $\mathbb{V}_p(p_1, p_2)$ and its $p$-th power identities.
- `PaperLib.InformationTheory.condFstPMF`, `PaperLib.InformationTheory.condFstPMF_def`, `PaperLib.InformationTheory.condFstPMF_apply`, `PaperLib.InformationTheory.toReal_condFstPMF_apply`, `PaperLib.InformationTheory.support_condFstPMF`: conditional distribution of the first coordinate given a supported second-coordinate outcome.
- `PaperLib.InformationTheory.renyiEntropyBase`, `PaperLib.InformationTheory.renyiEntropyBase_def`, `PaperLib.InformationTheory.renyiEntropyBase_fintype`, `PaperLib.InformationTheory.renyiDivBase`, `PaperLib.InformationTheory.renyiDivBase_def`, `PaperLib.InformationTheory.renyiDivBase_fintype_of_ac`, `PaperLib.InformationTheory.renyiDivBase_ofReal_fintype_of_ac`, `PaperLib.InformationTheory.klDivBase`, `PaperLib.InformationTheory.klDivBase_def`, `PaperLib.InformationTheory.klDivBase_eq`, `PaperLib.InformationTheory.klDivBase_fintype_of_ac`, `PaperLib.InformationTheory.mutualInfoBase`, `PaperLib.InformationTheory.mutualInfoBase_def`, `PaperLib.InformationTheory.mutualInfoRVBase`, `PaperLib.InformationTheory.mutualInfoRVBase_def`, `PaperLib.InformationTheory.mutualInfoRVBase_pmf_eq`: base-$q$ entropies, divergences, and mutual information.
- `PaperLib.InformationTheory.tvDistPMF_le_pVarDist`: $\ell_1$--$\ell_p$ comparison $\mathbb{V}(p_1, p_2) \le \mathbb{V}_p(p_1, p_2)$ for $p \ge 1$.
- `PaperLib.InformationTheory.klDivBase_le_renyiDivBase`, `PaperLib.InformationTheory.renyiEntropyBase_le_shannon_of_ne_top`, `PaperLib.InformationTheory.renyiEntropyBase_le_shannon`: order monotonicity $\mathbb{D}^{(q)}(p_1 \Vert p_2) \le \mathbb{D}_\alpha^{(q)}(p_1 \Vert p_2)$ and $H_\alpha^{(q)}(p) \le H_1^{(q)}(p)$ for $\alpha \ge 1$.
- `PaperLib.InformationTheory.tvDistPMF_le_sqrt_two_mul_log_mul_klDivBase`: Pinsker inequality $\mathbb{V}(p_1, p_2) \le \sqrt{2 (\ln q)\, \mathbb{D}^{(q)}(p_1 \Vert p_2)}$.
- `PaperLib.InformationTheory.renyiDiv_uniform_ne_top`, `PaperLib.InformationTheory.renyiDivBase_uniform_le_of_pVarDist_le`: uniform-reference $\mathbb{V}_p$-to-$\mathbb{D}_p^{(q)}$ bridge $\mathbb{D}_p^{(q)}(p_1 \Vert U_X) \le \frac{p}{p - 1} \log_q(1 + \delta)$.
- `PaperLib.InformationTheory.mutualInfoBase_le_of_forall_pVarDist_le`, `PaperLib.InformationTheory.mutualInfoRVBase_le_of_forall_pVarDist_le`: conditional $p$-variational smoothing bound on base-$q$ mutual information.

**Literature-linked results**

- *theorem, close match* — Metric properties of total variation and normalized p-variational distances and conditional distribution identities. (16 declarations; Pathegama & Barg 2025)
- *theorem, close match* — Order monotonicity of base-q Rényi entropy and divergence, Pinsker inequality, and quantitative bridges from p-variational distance to uniform Rényi divergence and mutual information. (19 declarations; van Erven & Harremoës 2014)

**Sources**: [Pathegama & Barg 2025](https://doi.org/10.1109/tit.2025.3619440), *Rényi Divergence-Based Uniformity Guarantees for k-Universal Hash Functions*; [van Erven & Harremoës 2014](https://doi.org/10.1109/tit.2014.2320500), *Rényi Divergence and Kullback-Leibler Divergence*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Linear-Hash Smoothing and Dual Distance Criterion

`PaperLib.InformationTheory.Cryptography.LinearHashSmoothing.DualDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/LinearHashSmoothing/DualDistance.lean) · 16 public theorems · 1 definitions · 693 lines

This module defines the linear-hash distribution `PaperLib.InformationTheory.linearHashPMF` of a probability mass function on `Fin n → F` under a generator matrix `G : Matrix (Fin m) (Fin n) F`, proves uniformity invariance and uniform $r$-subset privacy from dual minimum distance / column linear independence, establishes the random-generator dual-codeword probability and union bounds, and provides concrete sharpness results over `ZMod 2`.

**Main declarations**

- `PaperLib.InformationTheory.linearHashPMF`, `PaperLib.InformationTheory.linearHashPMF_def`, `PaperLib.InformationTheory.linearHashPMF_apply`: the linear-hash distribution $\mathcal{H}(p_X, G)$ and its explicit sum formula $\mathcal{H}(p_X, G)(\tilde{x}) = |F|^{-m} \sum_{k \in F^m} p_X(\tilde{x} - k G)$.
- `PaperLib.InformationTheory.linearHashPMF_uniform`: uniformity invariance $\mathcal{H}(U_{F^n}, G) = U_{F^n}$.
- `PaperLib.InformationTheory.no_nonzero_mem_euclideanDual_hammingNorm_le_iff`, `PaperLib.InformationTheory.no_nonzero_mem_euclideanDual_hammingNorm_le_iff_card_eq`: equivalence between dual minimum Hamming weight strictly exceeding `r` and linear independence of every subset of at most `r` (or exactly `r` when `r ≤ n`) columns of `G`.
- `PaperLib.InformationTheory.support_marginalPMF_uniform`: full support of coordinate-subset marginals of the uniform distribution on `Fin n → F`.
- `PaperLib.InformationTheory.linearHashPMF_condSlicePMF_uniform_eq_uniform`, `PaperLib.InformationTheory.linearHashPMF_condSlicePMF_uniform_eq_uniform_of_card_eq`, `PaperLib.InformationTheory.linearHashPMF_condSlicePMF_uniform_eq_uniform_of_dual`: uniform $r$-subset privacy $\mathcal{H}(U_{F^n \mid X_R = z}, G) = U_{F^n}$ whenever `R.card ≤ r` (or `R.card = r`).
- `PaperLib.InformationTheory.card_filter_mem_euclideanDual`, `PaperLib.InformationTheory.prob_mem_euclideanDual`: exact count $|F|^{m(n - 1)}$ and fraction $|F|^{-m}$ of matrices `G` whose dual code contains a given nonzero vector `x`.
- `PaperLib.InformationTheory.natCard_filter_exists_mem_euclideanDual_hammingNorm_le`, `PaperLib.InformationTheory.card_filter_exists_mem_euclideanDual_hammingNorm_le`, `PaperLib.InformationTheory.natCard_filter_not_forall_linearIndependent_col_le`, `PaperLib.InformationTheory.prob_not_forall_linearIndependent_col_le`: union bounds on the cardinality and fraction of generator matrices with dual minimum weight at most `r` (equivalently, failing `r`-column linear independence).
- `PaperLib.InformationTheory.forall_fin_four_zmod_two_not_two_col_linearIndependent`: concrete sharpness result (`m = 2, n = 4, r = 2`) over `ZMod 2`.

**Literature-linked results**

- *theorem, close match* — Equivalence between dual minimum Hamming distance > r and r-column linear independence, r-subset conditional uniformity of linear hashing, and random generator union bounds. (16 declarations; Pathegama & Barg 2025)

**Sources**: [Pathegama & Barg 2025](https://doi.org/10.1109/tit.2025.3619440), *Rényi Divergence-Based Uniformity Guarantees for k-Universal Hash Functions*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Linear-Code Smoothing and Pathegama–Barg Random Linear Code Smoothing Theorem

`PaperLib.InformationTheory.Cryptography.LinearHashSmoothing.Smoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/LinearHashSmoothing/Smoothing.lean) · 12 public theorems · 5 definitions · 1,458 lines

This module defines linear-code smoothing `PaperLib.InformationTheory.codeSmoothPMF` and the $(p, \varepsilon_s)$-smoothing predicate `PaperLib.InformationTheory.IsLinearCodeSmoothing`, bridges `codeSmoothPMF` to `PaperLib.InformationTheory.linearHashPMF` when the generator matrix has linearly independent rows, proves the Pathegama–Barg random linear code smoothing expectation bounds (`\label{thm:lhs-smoothing-expectation}`) in both unconditional and coordinate-slice conditional forms, derives Markov tail and existence bounds for good generator matrices, and provides concrete sharpness results over `ZMod 2`.

**Main declarations**

- `PaperLib.InformationTheory.codeSmoothPMF`, `PaperLib.InformationTheory.codeSmoothPMF_def`, `PaperLib.InformationTheory.codeSmoothPMF_apply`, `PaperLib.InformationTheory.codeSmoothPMF_generatedBy_eq_linearHashPMF`: linear-code smoothing distribution $\mathcal{S}(p_X, C)$ and its equivalence with `linearHashPMF` for full-row-rank generator matrices.
- `PaperLib.InformationTheory.IsLinearCodeSmoothing`, `PaperLib.InformationTheory.isLinearCodeSmoothing_def`, `PaperLib.InformationTheory.isLinearCodeSmoothing_iff`: predicate asserting $\mathbb{V}_p(\mathcal{S}(p_X, C), U_{F^n}) \le \varepsilon_s$.
- `PaperLib.InformationTheory.avg_pVarDist_pow_linearHashPMF_le`, `PaperLib.InformationTheory.avg_pVarDist_linearHashPMF_le`: Pathegama–Barg random linear code smoothing $p$-th moment and first-moment expectation bounds over uniform generator matrices `G : Matrix (Fin m) (Fin n) F`.
- `PaperLib.InformationTheory.avg_pVarDist_pow_linearHashPMF_condSlicePMF_le`, `PaperLib.InformationTheory.avg_pVarDist_linearHashPMF_condSlicePMF_le`: conditional coordinate-slice smoothing expectation bounds given `X_R = z`.
- `PaperLib.InformationTheory.prob_lt_of_avg_le`, `PaperLib.InformationTheory.exists_linearHashPMF_pVarDist_le`: Markov tail and good-fraction bounds and existence of a smoothing generator matrix.
- `PaperLib.InformationTheory.forall_fin_two_zmod_two_pure_zero_pVarDist`: concrete sharpness result (`m = 0` on `PMF.pure 0`) over `ZMod 2`.

**Literature-linked results**

- *theorem, close match* — Equivalence between full-row-rank code smoothing and linear hashing, Pathegama-Barg random linear code p-variational smoothing expectation bounds, and Markov existence guarantees. (12 declarations; Pathegama & Barg 2025)

**Sources**: [Pathegama & Barg 2025](https://doi.org/10.1007/s10623-025-01617-9), *Limitations of the decoding-to-LPN reduction via code smoothing*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Min-Entropy, Weak Sources, and Strong Seeded Randomness Extractors

`PaperLib.InformationTheory.Cryptography.RandomnessExtractor.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/RandomnessExtractor/Defs.lean) · 41 public theorems · 11 definitions · 617 lines

Flags: 1 formalization caveat

Foundational definitions and basic properties for discrete randomness extraction on finite alphabets, proved under standard Lean axioms: maximum point mass `pmfMaxProb`, base-2 min-entropy `pmfMinEntropyBits` (in bits), `IsMinEntropySource`, the joint output-seed distribution `extractorJointPMF`, `IsStrongSeededExtractor` with monotonicity, equivalence transport, and distinguishing-advantage bounds, a measure-space bridge `rvPMF` / `minEntropyBits` / `IsRVMinEntropySource` via `ProbabilityTheory.IndepFun`, and canonical equivalences for `BitVec n` and `GaloisField 2 n`.

**Main declarations**

- `PaperLib.InformationTheory.pmfMaxProb`, `PaperLib.InformationTheory.pmfMaxProb_def`, `PaperLib.InformationTheory.le_pmfMaxProb`, `PaperLib.InformationTheory.exists_pmfMaxProb_eq`, `PaperLib.InformationTheory.pmfMaxProb_pos`, `PaperLib.InformationTheory.pmfMaxProb_le_one`, `PaperLib.InformationTheory.inv_card_le_pmfMaxProb`, `PaperLib.InformationTheory.pmfMaxProb_pure`, `PaperLib.InformationTheory.pmfMaxProb_uniformFintype`.
- `PaperLib.InformationTheory.pmfMinEntropyBits`, `PaperLib.InformationTheory.pmfMinEntropyBits_def`, `PaperLib.InformationTheory.pmfMinEntropyBits_nonneg`, `PaperLib.InformationTheory.pmfMinEntropyBits_le_logb_card`, `PaperLib.InformationTheory.pmfMinEntropyBits_pure`, `PaperLib.InformationTheory.pmfMinEntropyBits_uniformFintype`, `PaperLib.InformationTheory.pmfMinEntropyBits_eq_zero_iff`, `PaperLib.InformationTheory.pmfMinEntropyBits_map_le`, `PaperLib.InformationTheory.pmfMinEntropyBits_map_equiv`, `PaperLib.InformationTheory.pmfMinEntropy_eq_ofReal_log_mul_pmfMinEntropyBits`.
- `PaperLib.InformationTheory.IsMinEntropySource`, `PaperLib.InformationTheory.isMinEntropySource_def`, `PaperLib.InformationTheory.isMinEntropySource_iff`, `PaperLib.InformationTheory.isMinEntropySource_iff_pmfMaxProb_le`, `PaperLib.InformationTheory.isMinEntropySource_iff_forall_le`, `PaperLib.InformationTheory.IsMinEntropySource.mono`, `PaperLib.InformationTheory.isMinEntropySource_zero`, `PaperLib.InformationTheory.isMinEntropySource_uniformFintype`.
- `PaperLib.InformationTheory.extractorJointPMF`, `PaperLib.InformationTheory.extractorJointPMF_def`, `PaperLib.InformationTheory.extractorJointPMF_apply`.
- `PaperLib.InformationTheory.IsStrongSeededExtractor`, `PaperLib.InformationTheory.isStrongSeededExtractor_def`, `PaperLib.InformationTheory.isStrongSeededExtractor_iff`, `PaperLib.InformationTheory.IsStrongSeededExtractor.mono`, `PaperLib.InformationTheory.IsStrongSeededExtractor.comp_seed_equiv`, `PaperLib.InformationTheory.IsStrongSeededExtractor.comp_input_equiv`, `PaperLib.InformationTheory.IsStrongSeededExtractor.comp_output_equiv`, `PaperLib.InformationTheory.IsStrongSeededExtractor.distinguishing_advantage_le`.
- `PaperLib.InformationTheory.rvPMF`, `PaperLib.InformationTheory.rvPMF_def`, `PaperLib.InformationTheory.rvPMF_apply`, `PaperLib.InformationTheory.minEntropyBits`, `PaperLib.InformationTheory.minEntropyBits_def`, `PaperLib.InformationTheory.IsRVMinEntropySource`, `PaperLib.InformationTheory.isRVMinEntropySource_def`, `PaperLib.InformationTheory.isRVMinEntropySource_iff`, `PaperLib.InformationTheory.IsStrongSeededExtractor.indepFun_statisticalDistance_le`.
- `PaperLib.InformationTheory.bitVecEquivFunBool`, `PaperLib.InformationTheory.galoisFieldTwoEquivFunBool`, `PaperLib.InformationTheory.card_galoisField_two`.

**Literature-linked results**

- *theorem, close match* — Pointwise 2^{-k} probability bound for k-sources, parameter monotonicity, and statistical distinguishing-advantage bounds for strong seeded randomness extractors. (6 declarations; Nisan & Ta-Shma 1999)

**Sources**: [Vadhan 2012](https://doi.org/10.1561/0400000010), *Pseudorandomness*; [Nisan & Ta-Shma 1999](https://doi.org/10.1006/jcss.1997.1546), *Extracting Randomness: A Survey and New Constructions*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*


### Leftover Hash Lemma

`PaperLib.InformationTheory.Cryptography.RandomnessExtractor.LeftoverHash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/RandomnessExtractor/LeftoverHash.lean) · 22 public theorems · 2 definitions · 602 lines

Collision probability, the $\ell_2$-to-total-variation bound, and the Impagliazzo–Levin–Luby Leftover Hash Lemma for universal hash families and dyadic universal hash collections on finite alphabets, proved under standard Lean axioms, together with concrete finite-field extraction over `GaloisField 2 n` and threshold sharpness lower bounds.

**Main declarations**

- `PaperLib.InformationTheory.pmfCollisionProb`, `PaperLib.InformationTheory.pmfCollisionProb_def`, `PaperLib.InformationTheory.pmfCollisionProb_nonneg`, `PaperLib.InformationTheory.pmfCollisionProb_le_one`, `PaperLib.InformationTheory.sum_sq_sub_inv_card_eq_pmfCollisionProb_sub`, `PaperLib.InformationTheory.inv_card_le_pmfCollisionProb`, `PaperLib.InformationTheory.pmfCollisionProb_uniformFintype`, `PaperLib.InformationTheory.pmfCollisionProb_le_pmfMaxProb`, `PaperLib.InformationTheory.pmfCollisionProb_le_two_rpow_neg_minEntropy`, `PaperLib.InformationTheory.IsMinEntropySource.pmfCollisionProb_le`, `PaperLib.InformationTheory.statisticalDistance_uniformFintype_le_half_sqrt`.
- `PaperLib.InformationTheory.hashExtractor`, `PaperLib.InformationTheory.hashExtractor_def`, `PaperLib.InformationTheory.hashExtractor_apply`, `PaperLib.InformationTheory.pmfCollisionProb_extractorJointPMF_hashExtractor_le`.
- `PaperLib.InformationTheory.IsUniversalHashFamily.statisticalDistance_hashExtractor_le`, `PaperLib.InformationTheory.IsUniversalHashFamily.isStrongSeededExtractor_of_card_le`, `PaperLib.InformationTheory.IsUniversalHashFamily.isStrongSeededExtractor_half_of_two_pow`, `PaperLib.InformationTheory.IsUniversalHashFinset.nonempty_coe`, `PaperLib.InformationTheory.IsUniversalHashFinset.isStrongSeededExtractor_half_of_two_pow`, `PaperLib.InformationTheory.IsUniversalHashFinset.isStrongSeededExtractor_half_of_equiv`, `PaperLib.InformationTheory.isStrongSeededExtractor_gfLinearHashProj`.
- `PaperLib.InformationTheory.exists_isMinEntropySource_statisticalDistance_ge`, `PaperLib.InformationTheory.not_isStrongSeededExtractor_of_lt_card`.

**Literature-linked results**

- *theorem, exact match* — Collision-probability bound ≤ 2^{-k} on k-sources, Cauchy-Schwarz l₂-to-total-variation bound, and the Impagliazzo-Levin-Luby Leftover Hash Lemma proving that 2-universal hash families are strong (k, ε)-seeded extractors with output length m ≤ k - 2 log₂(1/ε). (7 declarations; Dodis, Ostrovsky, Reyzin & Smith 2008)
- *theorem, close match* — Entropy-loss optimality and impossibility of strong extraction when output entropy exceeds source min-entropy. (2 declarations; Tomamichel, Schaffner, Smith & Renner 2011)

**Sources**: [Dodis, Ostrovsky, Reyzin & Smith 2008](https://doi.org/10.1137/060651380), *Fuzzy Extractors: How to Generate Strong Keys from Biometrics and Other Noisy Data*; [Tomamichel, Schaffner, Smith & Renner 2011](https://doi.org/10.1109/tit.2011.2158473), *Leftover Hashing Against Quantum Side Information*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*


### Universal Hash Families

`PaperLib.InformationTheory.Cryptography.RandomnessExtractor.UniversalHash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/RandomnessExtractor/UniversalHash.lean) · 25 public theorems · 9 definitions · 561 lines

This module develops $2$-universal hash families (Carter–Wegman) for randomness extraction under standard Lean axioms, providing both indexed hash families `H : S → U → V` over a finite nonempty seed type `S` and explicit finite hash collections `ℋ : Finset (U → V)` of dyadic cardinality `2 ^ d`, together with concrete algebraic constructions over finite fields and `GaloisField 2 n` (both indexed and as dyadic `Finset` families on bitstrings) as well as positive and seedless negative benchmark witnesses.

**Main declarations**

- `PaperLib.InformationTheory.IsUniversalHashFamily`: $2$-universality predicate on indexed families `H : S → U → V`, with `PaperLib.InformationTheory.isUniversalHashFamily_def`, `PaperLib.InformationTheory.isUniversalHashFamily_iff`, `PaperLib.InformationTheory.isUniversalHashFamily_iff_div_le`, `PaperLib.InformationTheory.isUniversalHashFamily_iff_two_pow`, and equivalence transport (`PaperLib.InformationTheory.IsUniversalHashFamily.comp_equiv`, `PaperLib.InformationTheory.IsUniversalHashFamily.comp_right_equiv`, `PaperLib.InformationTheory.IsUniversalHashFamily.equiv_comp`).
- `PaperLib.InformationTheory.IsUniversalHashFinset`: dyadic finite hash family predicate on `ℋ : Finset (U → V)` of cardinality `2 ^ d`, with `PaperLib.InformationTheory.isUniversalHashFinset_def`, `PaperLib.InformationTheory.isUniversalHashFinset_iff`, `PaperLib.InformationTheory.isUniversalHashFinset_iff_two_pow`, `PaperLib.InformationTheory.isUniversalHashFinset_iff_div_le`, `PaperLib.InformationTheory.IsUniversalHashFinset.isUniversalHashFamily_of_equiv`, and `PaperLib.InformationTheory.IsUniversalHashFinset.exists_equiv_isUniversalHashFamily`.
- `PaperLib.InformationTheory.addHomMulHash`, `PaperLib.InformationTheory.isUniversalHashFamily_addHomMulHash`, `PaperLib.InformationTheory.addHomAffineHash`, `PaperLib.InformationTheory.isUniversalHashFamily_addHomAffineHash`: finite-field multiplicative and Carter–Wegman affine universal hash families composed with any surjective additive group homomorphism `π : K →+ V`.
- `PaperLib.InformationTheory.gfLinearHashProj`, `PaperLib.InformationTheory.isUniversalHashFamily_gfLinearHashProj`, `PaperLib.InformationTheory.injective_gfLinearHashProj`, `PaperLib.InformationTheory.gfBitstringHashFinset`, `PaperLib.InformationTheory.isUniversalHashFinset_gfBitstringHashFinset`: concrete universal hash family from `GaloisField 2 n` (and `Fin n → Bool`) to `Fin m → Bool` (`{0, 1}^m`) for `n ≠ 0` and `m ≤ n`, plus seed injectivity and the induced `2 ^ n`-element `Finset` when `1 ≤ m`.
- `PaperLib.InformationTheory.not_isUniversalHashFamily_of_unique`, `PaperLib.InformationTheory.exists_not_isUniversalHashFamily_fin`, `PaperLib.InformationTheory.exists_isUniversalHashFamily_fin`, `PaperLib.InformationTheory.exists_isUniversalHashFinset_bool`: impossibility of nontrivial universal hashing with a singleton (`Unique`) seed space, concrete `Fin` sharpness counterexample, and concrete positive witnesses for both `IsUniversalHashFamily` and `IsUniversalHashFinset`.

**Literature-linked results**

- *theorem, exact match* — Collision probability bound ≤ 1/|V| for 2-universal hash families, finite-field multiplicative and affine 2-universality, and impossibility of seedless universal hashing when |U| > |V|. (6 declarations; Stinson 1994)

**Sources**: [Stinson 1994](https://doi.org/10.1007/bf01388651), *Universal hashing and authentication codes*; [Stinson 1994](https://doi.org/10.1016/s0022-0000(05)80007-8), *Combinatorial techniques for universal hashing*; [Mitzenmacher & Upfal 2005](https://doi.org/10.1017/cbo9780511813603), *Probability and Computing: Randomized Algorithms and Probabilistic Analysis*


### The Ding–Yuan Access-Structure Enumeration Theorem

`PaperLib.InformationTheory.Cryptography.SecretSharing.AccessStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/SecretSharing/AccessStructure.lean) · 9 public theorems · 0 definitions · 482 lines

This module proves the Ding–Yuan enumeration formulas for linear-code secret-sharing schemes on $C^\perp$ whenever every nonzero codeword of $C$ is minimal: the $q^{k-1}$ total count of minimal access sets under non-vanishing dealer evaluation (automatic for $d(C^\perp) \ge 2$), the dictator vs. $(q - 1) q^{k-2}$ dichotomy for $d(C^\perp) \ge 2$, and the democratic $(q - 1)^t q^{k-(t+1)}$ coalition involvement formula for $d(C^\perp) \ge 3$, proved under standard Lean axioms.

**Main results**

- (All declarations below live in `PaperLib.InformationTheory.Cryptography`.)
- `PaperLib.InformationTheory.Cryptography.card_minimalDualAccessSets_of_all_minimal`: sharp top-level count $|K|^{k - 1}$ under `∃ c ∈ C, c i₀ ≠ 0`.
- `PaperLib.InformationTheory.Cryptography.exists_eval_ne_zero_of_two_le_dual_minDist`, `PaperLib.InformationTheory.Cryptography.col_mem_span_singleton_iff_forall_eval_eq`: automatic dealer non-vanishing when $d(C^\perp) \ge 2$ and generator-matrix column proportionality characterization.
- `PaperLib.InformationTheory.Cryptography.mem_every_minimalDualAccessSet_of_col_multiple`, `card_minimalDualAccessSets_containing_of_not_col_multiple`: dictator and non-dictator coalition counts for $d(C^\perp) \ge 2$.
- `card_minimalDualAccessSets_containing_subset_of_three_le_dual_minDist`: democratic $(|K| - 1)^t |K|^{k - (t + 1)}$ coalition formula for $d(C^\perp) \ge 3$.
- `PaperLib.InformationTheory.Cryptography.LinearCode.IsMinimalCode.card_minimalDualAccessSets`, `LinearCode.IsMinimalCode.card_minimalDualAccessSets_containing_of_not_col_multiple`, `LinearCode.IsMinimalCode.card_minimalDualAccessSets_containing_subset_of_three_le_dual_minDist`: versions phrased directly for $1$-minimal linear codes (`C.IsMinimalCode 1`).

**Literature-linked results**

- *theorem, exact match* — Proves that when every nonzero codeword of C⊥ is minimal, there are q^{k-1} minimal access sets, characterizes dictatorial participants via collinear generator columns, counts minimal access sets containing a single non-collinear participant, and counts those containing a subset when d(C⊥) ≥ 3. (5 declarations; Ding & Yuan 2003)

**Sources**: [Ding & Yuan 2003](https://doi.org/10.1007/3-540-45066-1_2), *Covering and Secret Sharing with Linear Codes*; [Massey 1999](https://openalex.org/W1533708960), *Minimal Codewords and Secret Sharing*


### Minimal Codewords, Ashikhmin–Barg Criterion, and Massey Secret Sharing

`PaperLib.InformationTheory.Cryptography.SecretSharing.MasseyScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/SecretSharing/MasseyScheme.lean) · 30 public theorems · 5 definitions · 827 lines

This module develops minimal codewords in linear codes over fields, the Ashikhmin–Barg weight-ratio sufficient condition for universal codeword minimality, and Massey's correspondence between minimal access sets of the Euclidean dual code $C^\perp$ and normalized minimal codewords of $C$, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.Cryptography.StrictlyCoversWord`: strict Hamming-support containment $\mathrm{supp}(y) \subsetneq \mathrm{supp}(x)$.
- `PaperLib.InformationTheory.Cryptography.IsMinimalCodeword`: nonzero codewords of a linear code that strictly cover no nonzero codeword of the code.
- `PaperLib.InformationTheory.Cryptography.maxNonzeroWeight`: maximum Hamming weight $w_{\max}(C)$ among nonzero codewords of a finite linear code $C$.
- `PaperLib.InformationTheory.Cryptography.IsDualAccessSet`: participant subsets in the secret sharing scheme based on $C^\perp$ whose shares uniquely determine the dealer secret.
- `PaperLib.InformationTheory.Cryptography.IsMinimalDualAccessSet`: inclusion-minimal dual access sets.

**Main results**

- (All declarations below live in `PaperLib.InformationTheory.Cryptography`.)
- `LinearCode.isMinimalCode_one_iff_forall_isMinimalCodeword`: equivalence between $1$-minimal linear codes and universal codeword minimality.
- `PaperLib.InformationTheory.Cryptography.isMinimalCodeword_of_card_mul_minDist_gt`, `PaperLib.InformationTheory.Cryptography.isMinimalCodeword_of_minDist_div_maxNonzeroWeight_gt`, `PaperLib.InformationTheory.Cryptography.LinearCode.isMinimalCode_one_of_card_mul_minDist_gt`, `LinearCode.isMinimalCode_one_of_minDist_div_maxNonzeroWeight_gt`: Ashikhmin–Barg sufficient condition $q\,w_{\min}(C) > (q - 1)\,w_{\max}(C)$.
- `PaperLib.InformationTheory.Cryptography.card_participants`, `PaperLib.InformationTheory.Cryptography.isDualAccessSet_iff_ker`, `PaperLib.InformationTheory.Cryptography.isDualAccessSet_iff_exists_minimalDualAccessSet_subset`: participant count, kernel characterization, and monotone access structure properties.
- `PaperLib.InformationTheory.Cryptography.linearSecretRecovery`, `PaperLib.InformationTheory.Cryptography.secret_eq_neg_sum_of_mem_euclideanDual`, `PaperLib.InformationTheory.Cryptography.isDualAccessSet_iff_exists_codeword`, `PaperLib.InformationTheory.Cryptography.isDualAccessSet_iff_col_mem_span`: linear secret recovery, normalized codeword characterization, and column-span criterion.
- `PaperLib.InformationTheory.Cryptography.isMinimalDualAccessSet_iff_exists_minimalCodeword`, `PaperLib.InformationTheory.Cryptography.eq_of_isMinimalCodeword_same_participant_support`: Massey's bijection between minimal dual access sets and normalized minimal codewords, and uniqueness of the representing normalized minimal codeword.

**Literature-linked results**

- *theorem, exact match* — Proves that d / w_max > (q - 1) / q implies every nonzero codeword is minimal and hence the linear code is minimal. (2 declarations; Ashikhmin, Barg, Cohen & Huguet 1995)
- *theorem, exact match* — Proves linear secret reconstruction, equivalence of dual access sets with the zeroth column lying in the span of the participant columns, and Massey's bijection between minimal access sets and minimal dual codewords normalized to 1 at coordinate 0. (3 declarations; Massey 1999)

**Sources**: [Massey 1999](https://openalex.org/W1533708960), *Minimal Codewords and Secret Sharing*; [Ashikhmin, Barg, Cohen & Huguet 1995](https://doi.org/10.1007/3-540-60114-7_7), *Variations on minimal codewords in linear codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*


### Semilinear Monomial Equivalences, Automorphism Groups, and Generalized Coweights

`PaperLib.InformationTheory.Cryptography.SemilinearWeightInterop.SemilinearCoweightBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/SemilinearWeightInterop/SemilinearCoweightBridge.lean) · 61 public theorems · 10 definitions · 1,337 lines

This module bridges `TauCeti.InformationTheory.Coding.Semilinear.{Basic,Aut}` and `TauCeti.GroupTheory.Perm.WreathProduct.Basic` with Wei's generalized Hamming weight and coweight hierarchy (`PaperLib.InformationTheory.GeneralizedHammingWeight.Coweight`):

1. **Word and subcode cosupport invariance**: `semilinearMonomialEquiv` transports `wordCosupport`, `subcodeSupport`, and `subcodeCosupport` along coordinate relabelling, preserving `wordCoweight`, subcode dimension `Module.finrank`, and cosupport cardinality across `semilinearCodeEquiv` (`semilinearMonomialEquiv_preserves_wordCoweight`, `semilinearCodeEquiv_subcodeCosupport_card`).
2. **Wei hierarchy, threshold, and dual invariance**: `IsSemilinearEquivalent` preserves the entire generalized Hamming weight and generalized coweight hierarchies (`generalizedHammingWeight`, `generalizedCoweight`, `ghwFinset`, `coweightFinset`, `gapFinset`, `gapNumber`, `coweightThreshold`), Euclidean dual equivalence, scaled dual equivalence, and self-orthogonality/self-duality under `u_i^2 = 1`.
3. **Semilinear automorphism action on the subcode hierarchy**: `semilinearImage` induces group actions of `semilinearMonomialGroup` and `semilinearAut C` on subcodes `D ≤ C` preserving inclusions, dimensions, support and cosupport cardinalities, and partitioning the `r`-dimensional subcodes of `C` into orbits on which support/cosupport sizes are constant (`semilinearAut_actsOn_subcodeHierarchy`).
4. **Wreath–semidirect decomposition**: constructs the canonical semidirect-product action of `RingAut R` on `TauCeti.WreathProduct Rˣ ι`, proving surjectivity for all commutative semirings and the exact group isomorphism `(TauCeti.WreathProduct Rˣ ι ⋊[semilinearWreathAction R ι] RingAut R) ≃* semilinearMonomialGroup R ι` whenever `[Nontrivial R]` and `[Nonempty ι]` (`semilinearMonomialGroup_wreathSemidirect`), together with finite-field cardinality formulas and empty-index sharpness witnesses.
5. **Non-vacuity and strictness witnesses**: explicit witnesses over an order-`4` finite field (with nontrivial Frobenius automorphism and strict inclusion `monomialAut < semilinearAut` acting on 1-dimensional subcodes) and over `ZMod 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`wordCosupport_semilinearMonomialEquiv`, `mem_wordCosupport_semilinearMonomialEquiv`, `wordCosupport_semilinearMonomialEquiv_symm`, `semilinearMonomialEquiv_preserves_wordCoweight`, `wordCoweight_semilinearMonomialEquiv_symm`, `wordCoweight_apply_of_mem_semilinearMonomialGroup`, `wordCoweight_semilinearAut_apply`, `subcodeSupport_map_semilinearMonomialEquiv`, `subcodeCosupport_map_semilinearMonomialEquiv`, `ncard_subcodeSupport_map_semilinearMonomialEquiv`, `ncard_subcodeCosupport_map_semilinearMonomialEquiv`, `semilinearCodeEquiv_subcodeCosupport_card`, `semilinearCodeEquiv_subcodeSupport_card`, `ncard_subcodeCosupport_eq_of_isSemilinearEquivalent`, `ncard_subcodeSupport_eq_of_isSemilinearEquivalent`, `finrank_map_semilinearMonomialEquiv`, `subcodeOrderIsoOfSemilinearEquiv`, `subcodeOrderIsoOfSemilinearEquiv_apply`, `subcodeOrderIsoOfSemilinearEquiv_symm_apply`, `IsSemilinearEquivalent.generalizedHammingWeight_eq`, `IsSemilinearEquivalent.generalizedCoweight_eq`, `isSemilinearEquivalent_ghwFinset_eq`, `isSemilinearEquivalent_ghwSet_eq`, `isSemilinearEquivalent_coweightFinset_eq`, `isSemilinearEquivalent_coweightSet_eq`, `isSemilinearEquivalent_gapFinset_eq`, `isSemilinearEquivalent_gapSet_eq`, `isSemilinearEquivalent_gapNumber_eq`, `isSemilinearEquivalent_coweightThreshold_eq`, `semilinearMonomialEquiv_dotProduct`, `euclideanDual_map_semilinearMonomialEquiv`, `isSemilinearEquivalent_euclideanDual`, `isSemilinearEquivalent_scaledDual`, `isSemilinearEquivalent_isSelfOrthogonal_iff_of_sq_eq_one`, `isSemilinearEquivalent_isSelfDual_iff_of_sq_eq_one`, `semilinearImage`, `coe_semilinearImage`, `mem_semilinearImage`, `semilinearImage_one`, `semilinearImage_mul` …

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Wei 1991](https://doi.org/10.1109/18.133259), *Generalized Hamming weights for linear codes*


### Shannon Perfect Secrecy, Shamir Secret Sharing, and the Leftover Hash Lemma

`PaperLib.InformationTheory.Cryptography.ShannonShamirUniversalHash.ShannonPerfectSecrecyShamirLeftoverHash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/ShannonShamirUniversalHash/ShannonPerfectSecrecyShamirLeftoverHash.lean) · 38 public theorems · 6 definitions · 1,065 lines

This module formalizes three foundational pillars of information-theoretic cryptography over finite alphabets and finite fields:

1. **Shannon Perfect Secrecy**: wrapping `InformationTheory.HasPerfectSecrecy`, its equivalence with vanishing mutual information, Bayes posterior invariance, and likelihood constancy, post-processing invariance and injectivity transport, Shannon's key-space cardinality and key-entropy lower bounds (`Fintype.card M ≤ Fintype.card K` and `H(M) ≤ H(K)` without any full-support assumption), one-time pad secrecy over arbitrary finite groups and additive groups, and Shannon's tight-key-length equivalence (`pK` uniform and encryption key-bijective).
2. **Shamir $(t, n)$ Threshold Secret Sharing**: existence of $n$ distinct nonzero evaluation points in any finite field $\mathbb{F}_q$ with $q > n$, polynomial share evaluation `shamirShare` with additive homomorphism, scalar linearity, and share refreshing, exact Lagrange reconstruction `shamirReconstruct_eq` from any $t$ or more shares via polynomial interpolation, uniform marginals and perfect secrecy for any coalition of fewer than $t$ participants, and impossibility of perfect secrecy for coalitions of size at least $t$.
3. **2-Universal Hashing and the Impagliazzo–Levin–Luby Leftover Hash Lemma**: directly extending canonical `PaperLib.InformationTheory.IsUniversalHashFamily` with finite-field affine and inner-product constructions, defining base-2 Rényi-2 entropy `renyiTwoEntropyBits`, and proving the Leftover Hash Lemma in explicit $L^1$-sum, Rényi-2, and min-entropy `Computability.statisticalDistance` forms.

**Main definitions**

- `PaperLib.InformationTheory.Cryptography.HasPerfectSecrecy`: Shannon perfect secrecy predicate for a deterministic-key encryption map `enc : K → M → C`.
- `PaperLib.InformationTheory.Cryptography.shamirShare`: Shamir $(t, n)$ polynomial share evaluation map at participant `i : Fin n`.
- `PaperLib.InformationTheory.Cryptography.shamirLagrangeCoeff`: Lagrange interpolation coefficient at `0` for participant `i` within coalition `S`.
- `PaperLib.InformationTheory.Cryptography.shamirReconstruct`: secret reconstruction from coalition `S` via Lagrange interpolation at `0`.
- `PaperLib.InformationTheory.Cryptography.renyiTwoEntropyBits`: base-2 Rényi entropy of order `2` (in bits), $H_2(p) = -\log_2(\sum_u p(u)^2)$.

**Main results**

- **Shannon Perfect Secrecy & One-Time Pad**: `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_iff`, `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_iff_mutualInfo_eq_zero`, `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_iff_posterior_eq_prior`, `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_iff_likelihood_const`, `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_postprocess`, `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_postprocess_iff_of_injective`, `PaperLib.InformationTheory.Cryptography.shannonPerfectSecrecy_keyCard_ge_msgCard`, `PaperLib.InformationTheory.Cryptography.shannonPerfectSecrecy_keyEntropy_ge_msgEntropy`, `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_groupOTP`, `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_addGroupOTP`, `PaperLib.InformationTheory.Cryptography.hasPerfectSecrecy_iff_uniformKey_bijective_of_card_eq`.
- **Shamir $(t, n)$ Threshold Secret Sharing**: `PaperLib.InformationTheory.Cryptography.exists_shamirEvalPoints`, `PaperLib.InformationTheory.Cryptography.shamirShare_add`, `PaperLib.InformationTheory.Cryptography.shamirShare_smul`, `PaperLib.InformationTheory.Cryptography.shamirShare_refresh`, `PaperLib.InformationTheory.Cryptography.shamirReconstruct_congr`, `PaperLib.InformationTheory.Cryptography.shamirReconstruct_eq`, `PaperLib.InformationTheory.Cryptography.shamirShare_restrict_uniform`, `PaperLib.InformationTheory.Cryptography.shamirShare_hasPerfectSecrecy`, `PaperLib.InformationTheory.Cryptography.shamirShare_not_hasPerfectSecrecy_of_card_ge`, `PaperLib.InformationTheory.Cryptography.shamirThresholdScheme_perfectPrivacy_reconstruct`.
- **2-Universal Hashing & Leftover Hash Lemma**: `PaperLib.InformationTheory.Cryptography.isUniversalHashFamily_affineField`, `PaperLib.InformationTheory.Cryptography.isUniversalHashFamily_innerProd`, `PaperLib.InformationTheory.Cryptography.pmfCollisionProb_pos`, `PaperLib.InformationTheory.Cryptography.renyiTwoEntropyBits_nonneg`, `PaperLib.InformationTheory.Cryptography.renyiTwoEntropyBits_eq_pmfRenyiEntropy_two`, `PaperLib.InformationTheory.Cryptography.pmfCollisionProb_eq_two_rpow_neg_renyiTwoBits`, `PaperLib.InformationTheory.Cryptography.pmfMinEntropyBits_le_renyiTwoEntropyBits`, `PaperLib.InformationTheory.Cryptography.renyiTwoEntropyBits_uniformFintype`, `PaperLib.InformationTheory.Cryptography.renyiTwoEntropyBits_le_logb_card`, `PaperLib.InformationTheory.Cryptography.leftoverHashLemma_collision_l1Security`, `PaperLib.InformationTheory.Cryptography.leftoverHashLemma_minEntropy_l1Security`.

**Sources**: [Shannon 1949](https://doi.org/10.1002/j.1538-7305.1949.tb00928.x), *Communication Theory of Secrecy Systems*; [Shamir 1979](https://doi.org/10.1145/359168.359176), *How to Share a Secret*; [Carter & Wegman 1979](https://doi.org/10.1016/0022-0000(79)90044-8), *Universal classes of hash functions*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Unimodular Ambiguity, Björck CAZAC, and Moyano Radar Volume Bridge

`PaperLib.InformationTheory.Cryptography.UnimodularCazacBjorckInterop.UnimodularAmbiguityCazacBjorckMoyanoBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Cryptography/UnimodularCazacBjorckInterop/UnimodularAmbiguityCazacBjorckMoyanoBridge.lean) · 64 public theorems · 2 definitions · 883 lines

Bridges `Fin N → ℂ` ambiguity sequences, `ZMod N → ℂ` CAZAC sequences, discrete Fourier analysis, Björck's Legendre-phase CAZAC sequences, discrete Moyano--Sussman radar ambiguity volume conservation, and zero-Doppler Welch/Ye bounds.

**Main declarations**

- All declarations below are in `namespace InformationTheory.CazacGolaySiloInterop`:
- `toFinSeq`, `toZModSeq`, `isUnimodularSeq_toFinSeq_iff`, `isConstantAmplitude_toZModSeq_iff`, `isUnimodularSeq_natCast_iff`: canonical bridge between `Fin N → ℂ` and `ZMod N → ℂ` with algebraic, star, cyclic-shift, and `ZMod.finEquiv` APIs.
- `bjorckAngle_zero`, `bjorckAngle_abs_le_pi`, `norm_toFinSeq_bjorckSeq`, `bjorckSeq_natCast_isUnimodularSeq`, `bjorckSeq_isUnimodularSeq_simp`: Björck phase bounds and unimodular `Fin p → ℂ` embedding.
- `star_periodicAmbiguity_eq_periodicAF`, `periodicAmbiguity_eq_stdAddChar_mul_periodicAF`, `norm_periodicAF_eq_mul_norm_periodicAmbiguity`, `periodicAF_zero_doppler_eq_periodicAutoCorr`, `periodicAmbiguity_hermitianDelayDoppler_symm`, `periodicAmbiguity_neg_fst`, `norm_periodicAmbiguity_neg_neg`, `norm_periodicAmbiguity_neg_fst`, `periodicAmbiguity_cazac_zero_doppler_iff`: periodic ambiguity bridge and Hermitian delay--Doppler symmetries.
- `periodicAmbiguity_moyanoVolume_sumSq_eq`, `periodicAmbiguity_moyanoVolume_eq_mul_origin_sq`, `periodicAmbiguity_moyanoVolume_of_isUnimodularSeq`, `periodicAmbiguity_unitaryNorm_moyanoVolume_of_isUnimodularSeq`, `periodicAF_moyanoVolume_sumSq_eq`, `periodicAF_moyanoVolume_of_isUnimodularSeq`: discrete Moyano--Sussman radar ambiguity volume invariance.
- `dft_parseval_energy_eq`, `isUnimodularSeq_dftParseval_energy_simp`, `dft_periodicAmbiguity_zero_doppler`, `isPeriodicLAZ_singleton_of_isCazac`, `periodicMaxAF_singleton_eq_periodicYeBound_of_isCazac`, `isPeriodicLAZ_singleton_bjorckSeq`, `welchZeroDoppler_crossCorr_sumSq_ge`, `sarwate_cazac_crossCorr_sumSq_eq`: Parseval DFT energy, zero-Doppler Welch/Ye saturation by CAZAC and Björck sequences, and Sarwate's CAZAC identity.
- `bjorckSeven_bridge_witness`, `not_isPeriodicLAZ_constOneFour_zero`: concrete positive and negative witnesses.

**Sources**: [Golomb & Gong 2005](https://doi.org/10.1017/cbo9780511546907), *Signal Design for Good Correlation: For Wireless Communication, Cryptography, and Radar*; [Björck 1990](https://doi.org/10.1007/978-94-009-0665-5_10), *Functions of Modulus 1 on Z_n Whose Fourier Transforms Have Constant Modulus, and "Cyclic n-Roots"*; [Sussman 1962](https://doi.org/10.1109/tit.1962.1057703), *Least-square synthesis of radar ambiguity functions*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*; [Sarwate 1979](https://doi.org/10.1109/tit.1979.1056116), *Bounds on crosscorrelation and autocorrelation of sequences (Corresp.)*


