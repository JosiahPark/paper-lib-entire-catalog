# Compact Group

Area `PaperLib.Topology.CompactGroup` of DeepMind's PaperLib: 11 modules, 240 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cardinal` | 27 | Cardinal Invariants of Compact, Abelian, and Profinite Topological Groups |
| `Defs` | 110 | Connected Centers, Semisimple Compact Groups, and the Birkhoff Automorphism Group |
| `DensityWeight` | 9 | Density–Weight Inequality for Compact Groups and Comfort–Itzkowitz Monotonicity |
| `PeterWeyl/GotoCommutator` | 3 | Gotô's Single-Commutator Theorem and Semisimple Subalgebra Integration |
| `PeterWeyl/KillingCartan` | 23 | Complexified Maximal Tori, Killing Root Reflections, and Birkhoff Lie Differentials |
| `PeterWeyl/LeeSupplement` | 1 | Lee's Total Disconnected Supplement Theorem for Compact Hausdorff Groups |
| `PeterWeyl/LeviMalcev` | 5 | Projective-Limit Levi--Mal'cev Structure Theorem for Connected Compact Groups |
| `PeterWeyl/ProductAutSplit` | 2 | Product Automorphism Splitting and Central-Intersection Closed Supplements |
| `PeterWeyl/SimpleLiePinning` | 1 | Pinned Outer Automorphism Splitting for Center-Free Compact Lie Groups |
| `PeterWeyl/SimpleLieProduct` | 3 | Simple Lie Product Decomposition of Central Quotients of Semisimple Connected Compact Groups |
| `StructurePillars` | 56 | Global Structure Pillars for Connected and General Compact Groups |

### Cardinal Invariants of Compact, Abelian, and Profinite Topological Groups

`PaperLib.Topology.CompactGroup.Cardinal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/Cardinal.lean) · 27 public theorems · 0 definitions · 1,154 lines

This module develops the cardinal-invariant theory of regular spaces, Cartesian products, topological group quotients and extensions, compact Hausdorff abelian groups, and profinite groups under standard Lean axioms:

1. **Continuous-surjection, open-quotient, and regular-space cardinal bounds**: monotonicity of `TopologicalSpace.topologicalDensity` under continuous surjections and of `TopologicalSpace.topologicalWeight` under continuous open surjections, `ULift` universe invariance, exact weight of discrete spaces, submultiplicativity of topological density along arbitrary subgroup coset quotients $G \to G / N$ and continuous open surjective group homomorphisms (together with preimage subgroup restrictions), and the regular-space inequality $w(X) \le 2^{d(X)}$.
2. **Generalized Hewitt–Marczewski–Pondiczery theorem**: for every infinite cardinal $\kappa \ge \aleph_0$ and every family $(X_i)_{i \in I}$ of topological spaces with $\#I \le 2^\kappa$ and $d(X_i) \le \kappa$, the product space satisfies $d(\prod_{i \in I} X_i) \le \kappa$ (both in a single universe and across distinct universes).
3. **Topological weight of compact Hausdorff abelian groups via Pontryagin duality**: $w(G) = \#\widehat{G}$ for every compact Hausdorff abelian group $G$ (both finite and infinite).
4. **Additivity of topological weight in compact group extensions**: $w(G) \le \max(\aleph_0, \max(w(N), w(G / N)))$ for any closed subgroup $N$ of a compact Hausdorff group $G$, with equality $w(G) = \max(w(N), w(G / N))$ whenever $G$ is infinite.
5. **Ivanovskii–Kuz'minov finite-product homeomorphism and density bound for profinite groups**: every profinite group $G$ is homeomorphic to a product $\prod_{i \in I} K_i$ of nonempty finite discrete spaces over an index type with $\#I \le w(G)$, whence $w(G) \le 2^\kappa$ implies $d(G) \le \kappa$ for every $\kappa \ge \aleph_0$.

**Main declarations**

- `TopologicalSpace.lift_topologicalDensity_le_of_continuous_surjective`, `TopologicalSpace.topologicalDensity_le_of_continuous_surjective`, `TopologicalSpace.lift_topologicalWeight_le_of_continuous_isOpenMap_surjective`, `TopologicalSpace.topologicalWeight_le_of_continuous_isOpenMap_surjective`, `TopologicalSpace.topologicalDensity_uLift`, `TopologicalSpace.topologicalWeight_uLift`, `TopologicalSpace.topologicalDensity_le_mk`, `TopologicalSpace.topologicalWeight_eq_mk_of_discreteTopology`, `TopologicalSpace.topologicalWeight_le_two_pow_topologicalDensity`
- `TopologicalGroup.topologicalWeight_quotient_le`, `TopologicalGroup.topologicalDensity_le_mul_quotient`, `TopologicalGroup.topologicalDensity_le_of_quotient`, `TopologicalGroup.topologicalDensity_le_ker_mul_of_isOpenMap_surjective`, `TopologicalGroup.topologicalDensity_comap_le_ker_mul_of_isOpenMap_surjective`, `TopologicalGroup.topologicalDensity_comap_le_of_isOpenMap_surjective`
- `TopologicalSpace.topologicalDensity_pi_le_of_card_le_two_pow`, `TopologicalSpace.topologicalDensity_pi_le_of_lift_card_le_two_pow`
- `PontryaginDual.mk_pontryaginDual_of_finite`, `PontryaginDual.topologicalWeight_eq_mk_pontryaginDual`, `PontryaginDual.topologicalWeight_circle`
- `TopologicalGroup.topologicalWeight_le_max_of_isClosed`, `TopologicalGroup.topologicalWeight_eq_max_of_isClosed`
- `TopologicalGroup.exists_homeomorph_pi_finite_of_profinite`, `TopologicalGroup.topologicalDensity_le_of_profinite`
- `TopologicalSpace.topologicalDensity_real_fun_bool`, `TopologicalSpace.aleph0_lt_topologicalDensity_set_real_fun_bool`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for continuum-power cardinality laws #G = 2^{w(G)} and uncountability of infinite compact Hausdorff groups. (13 declarations; Kakutani 1943)
- *theorem, close match* — Main theorems and characterizations for continuum-power cardinality laws #G = 2^{w(G)} and uncountability of infinite compact Hausdorff groups. (14 declarations; Čech 1937)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Kunen & Vaughan 1984](https://doi.org/10.1016/c2009-0-12309-7), *Handbook of Set-Theoretic Topology*; [Kakutani 1943](https://doi.org/10.3792/pia/1195573431), *On cardinal numbers related with a compact abelian group*; [Čech 1937](https://doi.org/10.2307/1968839), *On Bicompact Spaces*


### Connected Centers, Semisimple Compact Groups, and the Birkhoff Automorphism Group

`PaperLib.Topology.CompactGroup.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/Defs.lean) · 110 public theorems · 22 definitions · 1,332 lines

This module develops foundational subgroup, semisimplicity, and automorphism-group structures for compact and locally compact topological groups under standard Lean axioms:

1. **Identity component of the center (`Subgroup.centerConnectedComponent`)**: For a topological group $G$, $Z_0(G) = Z(G)^\circ$ is the connected component of the identity inside the center $Z(G)$, embedded into $G$ via `(Subgroup.center G).subtype`. It is a connected, commutative, normal, topologically characteristic subgroup of $G$ (closed when $G$ is Hausdorff), contained in $Z(G) \cap G^\circ$ with equality when $G$ is commutative and strict inclusion on $\mathrm{SU}(2)$. We also prove that every totally disconnected normal subgroup of a preconnected topological group is central (`Subgroup.le_center_of_normal_of_totallyDisconnectedSpace`).
2. **Semisimple connected compact groups (`TopologicalGroup.IsSemisimpleConnectedCompact`)**: A group $G$ equipped with a topology is a semisimple connected compact group if it is a compact Hausdorff connected topological group satisfying $[G, G] = \top$. We establish invariance under continuous multiplicative equivalences, passage to closed normal quotients and binary products, both the trivial witness `PUnit` and the non-abelian witness `TauCeti.SU2`, and sharpness on `Circle`.
3. **Birkhoff automorphism group (`TopologicalGroup.BirkhoffAut`)**: While `TauCeti.ContinuousAut G` carries the profinite congruence topology, `BirkhoffAut G` equips the group of continuous automorphisms $G \simeq_t^* G$ with Birkhoff's two-sided compact-open topology induced from $C(G, G) \times C(G, G)$ via $\varphi \mapsto (\varphi, \varphi^{-1})$. We prove openness of the Birkhoff basic sets $\mathcal{B}(L, U) = \{\varphi : \forall x \in L,\, \varphi(x) \in U x \wedge \varphi^{-1}(x) \in U x\}$, show that they form a neighborhood basis of $1$, prove that `BirkhoffAut G` is a topological group on every locally compact group $G$ (Hausdorff whenever $G$ is Hausdorff), establish the exponential adjunction criterion `BirkhoffAut.continuous_iff_continuous_eval`, and construct continuous conjugation, invariant subgroup restriction, and invariant normal quotient descent homomorphisms.

**Main declarations**

- `Subgroup.centerConnectedComponent`, `Subgroup.mem_centerConnectedComponent_iff`, `Subgroup.centerConnectedComponent_le_center`, `Subgroup.centerConnectedComponent_le_connectedComponentOfOne`, `Subgroup.instNormalCenterConnectedComponent`, `Subgroup.isClosed_centerConnectedComponent`, `Subgroup.isConnected_centerConnectedComponent`, `Subgroup.instConnectedSpaceCenterConnectedComponent`, `Subgroup.instIsMulCommutativeCenterConnectedComponent`, `Subgroup.commGroupCenterConnectedComponent`, `Subgroup.isTopCharacteristic_centerConnectedComponent`, `Subgroup.centerConnectedComponent_su2_eq_bot`, `Subgroup.centerConnectedComponent_su2_lt_center_inf_connectedComponentOfOne`
- `Subgroup.le_center_of_normal_of_totallyDisconnectedSpace`, `Subgroup.le_center_of_normal_of_isTotallyDisconnected`, `Subgroup.normal_iff_le_center_of_totallyDisconnectedSpace`
- `TopologicalGroup.IsSemisimpleConnectedCompact`, `TopologicalGroup.IsSemisimpleConnectedCompact.of_continuousMulEquiv`, `TopologicalGroup.isSemisimpleConnectedCompact_congr`, `TopologicalGroup.IsSemisimpleConnectedCompact.quotient`, `TopologicalGroup.IsSemisimpleConnectedCompact.prod`, `TopologicalGroup.isSemisimpleConnectedCompact_punit`, `TopologicalGroup.connectedSpace_su2`, `TopologicalGroup.isSemisimpleConnectedCompact_su2`, `TopologicalGroup.not_isSemisimpleConnectedCompact_circle`
- `TopologicalGroup.BirkhoffAut`, `TopologicalGroup.BirkhoffAut.toContinuousAut`, `TopologicalGroup.BirkhoffAut.birkhoffBasicSet`, `TopologicalGroup.BirkhoffAut.isOpen_birkhoffBasicSet`, `TopologicalGroup.BirkhoffAut.hasBasis_nhds_one`, `TopologicalGroup.BirkhoffAut.instT2Space`, `TopologicalGroup.BirkhoffAut.instIsTopologicalGroup`, `TopologicalGroup.BirkhoffAut.continuous_eval`, `TopologicalGroup.BirkhoffAut.instContinuousSMul`, `TopologicalGroup.BirkhoffAut.continuous_of_continuous_eval`, `TopologicalGroup.BirkhoffAut.continuous_iff_continuous_eval`, `TopologicalGroup.BirkhoffAut.conjHom`, `TopologicalGroup.BirkhoffAut.conjNormalHom`, `TopologicalGroup.BirkhoffAut.subgroupHom`, `TopologicalGroup.BirkhoffAut.continuous_subgroupHom`, `TopologicalGroup.BirkhoffAut.quotientHom`, `TopologicalGroup.BirkhoffAut.continuous_quotientHom`, `Subgroup.mapBirkhoffAutQuotient`, `Subgroup.continuous_mapBirkhoffAutQuotient`, `Subgroup.mapBirkhoffAutQuotientHom`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for semisimple connected compact groups, identity-component centers, and Birkhoff's topological automorphism group Aut(G). (14 declarations; Iwasawa 1949)
- *theorem, close match* — Main theorems and characterizations for semisimple connected compact groups, identity-component centers, and Birkhoff's topological automorphism group Aut(G). (14 declarations; Bröcker & tom Dieck 1985)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Birkhoff 1936](https://zbmath.org/?q=an%3A0015.00702), *A note on topological groups*; [Iwasawa 1949](https://doi.org/10.2307/1969548), *On Some Types of Topological Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Density–Weight Inequality for Compact Groups and Comfort–Itzkowitz Monotonicity

`PaperLib.Topology.CompactGroup.DensityWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/DensityWeight.lean) · 9 public theorems · 1 definitions · 895 lines

Flags: 6 results depend on megatheorems

This module proves the two culminating cardinal-invariant theorems for compact and locally compact topological groups:

1. **Compact density–weight inequality (`TopologicalGroup.topologicalDensity_le_of_compact`)**: for every compact Hausdorff topological group $G$ and every infinite cardinal $\kappa \ge \aleph_0$ satisfying $w(G) \le 2^\kappa$, one has $d(G) \le \kappa$. The proof runs in four stages:
- *Stage 1 (connected compact Hausdorff abelian groups)*: `PontryaginDual.topologicalWeight_eq_mk_pontryaginDual` bounds $\#\widehat{A} \le 2^\kappa$. Connectedness of $A$ forces $\widehat{A}$ to be torsion-free, so `Additive (PontryaginDual A)` injects into its $\mathbb{Q}$-divisible hull $V = \mathrm{DivisibleHull}(\mathrm{Additive}\,\widehat{A})$, whose $\mathbb{Q}$-vector-space basis $J$ satisfies $\#J \le \#\widehat{A} \le 2^\kappa$. Dualizing the direct-sum decomposition $V \cong \bigoplus_J \mathbb{Q}$ and extending circle-valued characters from $\widehat{A}$ to $V$ yields a continuous surjection from $\prod_{j \in J} \widehat{\mathbb{Q}}$ onto $A$, where $\widehat{\mathbb{Q}}$ embeds into $\mathbb{T}^{\mathbb{Q}}$ and is therefore second-countable. Generalized Pondiczery then gives $d(A) \le \kappa$.
- *Stage 2 (semisimple connected compact groups)*: `semisimple_connected_compact_quotient_center` writes $G / Z(G) \simeq_t^* \prod_{i \in I} S_i$ with each $S_i$ a nontrivial compact finite-dimensional smooth real Lie group (hence second-countable) and $\#I \le \max(\aleph_0, w(G / Z(G))) \le 2^\kappa$; generalized Pondiczery together with Ivanovskii's profinite density bound on $Z(G)$ yields $d(G) \le \kappa$.
- *Stage 3 (connected compact Hausdorff groups)*: `connected_compact_levi_malcev` factors $G = Z_0(G) \cdot [G, G]$ as a continuous image of $Z_0(G) \times [G, G]$.
- *Stage 4 (arbitrary compact Hausdorff groups)*: reduction via $G^\circ$ and the profinite quotient $G / G^\circ$.
2. **Comfort–Itzkowitz Density Theorem (`TopologicalGroup.topologicalDensity_le_of_isClosed_subgroup`)**: for every locally compact Hausdorff topological group $G$ and closed subgroup $N \le G$, $d(N) \le d(G)$; in particular, every closed subgroup of a separable locally compact Hausdorff group is separable (`TopologicalGroup.separableSpace_of_isClosed_subgroup`).
3. **Concrete witnesses and sharpness**: exact density of `CantorGroup`, separability of every closed subgroup of `Multiplicative ℝ × Circle × CantorGroup`, and a separable compact Hausdorff space (`Ultrafilter ℕ`) containing a closed non-separable subspace (the Stone–Čech remainder $\beta\mathbb{N} \setminus \mathbb{N}$).

**Main declarations**

- `TopologicalGroup.topologicalDensity_le_of_compact_abelian_connected`, `TopologicalGroup.topologicalDensity_le_of_semisimpleConnectedCompact`, `TopologicalGroup.topologicalDensity_le_of_compact_connected`, `TopologicalGroup.topologicalDensity_le_of_compact`: compact density–weight inequality at all four stages.
- `TopologicalGroup.topologicalDensity_le_of_isClosed_subgroup`, `TopologicalGroup.separableSpace_of_isClosed_subgroup`: Comfort–Itzkowitz monotonicity of topological density for closed subgroups of locally compact Hausdorff groups.
- `TopologicalGroup.topologicalDensity_cantorGroup`, `TopologicalGroup.separableSpace_subgroup_real_circle_cantor`, `TopologicalGroup.exists_compact_t2_separable_closed_not_separable`: concrete witnesses and sharpness.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for topological weight and density cardinal inequalities for compact Hausdorff groups. (9 declarations; Kakutani 1943)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; Engelking 1989, *General Topology*; [Kakutani 1943](https://doi.org/10.3792/pia/1195573431), *On cardinal numbers related with a compact abelian group*


### Gotô's Single-Commutator Theorem and Semisimple Subalgebra Integration

`PaperLib.Topology.CompactGroup.PeterWeyl.GotoCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/PeterWeyl/GotoCommutator.lean) · 3 public theorems · 1 definitions · 1,139 lines

This module proves Morikuni Gotô's theorem (1949) for compact connected smooth real Lie groups with trivial Lie-algebra center, together with compact simply connected integration of centerless Lie subalgebras and kernel finiteness under injective Lie differentials:

1. **Gotô's single-commutator theorem** (`TopologicalGroup.goto_exists_commutatorElement_eq_of_center_eq_bot`): in any compact connected finite-dimensional smooth real Lie group whose Lie algebra has trivial center, every group element is a single commutator `⁅a, b⁆`.
2. **Compact simply connected semisimple subalgebra integration** (`TopologicalGroup.lie_exists_compact_connected_hom_of_center_eq_bot`): every centerless Lie subalgebra of a compact smooth real Lie group is the Lie-map image of a smooth homomorphism from a compact, connected, simply connected smooth real Lie group.
3. **Kernel finiteness under injective Lie differential** (`TopologicalGroup.lie_finite_ker_of_lieMap_injective`): any smooth Lie group homomorphism out of a compact smooth real Lie group with injective `lieMap` has finite kernel.

**Main declarations**

- `TopologicalGroup.goto_exists_commutatorElement_eq_of_center_eq_bot`
- `TopologicalGroup.lie_exists_compact_connected_hom_of_center_eq_bot`
- `TopologicalGroup.lie_finite_ker_of_lieMap_injective`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Gotô's commutator theorem expressing every element of [G, G] in a compact connected Hausdorff group as a single commutator. (3 declarations; Gotô 1949)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Gotô 1949](https://doi.org/10.2969/jmsj/00130270), *A Theorem on compact semi-simple groups*


### Complexified Maximal Tori, Killing Root Reflections, and Birkhoff Lie Differentials

`PaperLib.Topology.CompactGroup.PeterWeyl.KillingCartan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/PeterWeyl/KillingCartan.lean) · 23 public theorems · 5 definitions · 1,094 lines

This module establishes the Lie-algebraic and root-reflection foundations for outer automorphism splitting on center-free compact connected Lie groups:

1. Functorial Lie-algebra equivalences `bAutLieEquiv` induced by `BirkhoffAut L` via automatic smoothness of continuous Lie group automorphisms.
2. Two-plane orthogonal exponential rotation `Ad_lieExp_twoPlane_rotation` and positive-definiteness plus automorphism invariance of `-killingForm` on center-free compact Lie algebras.
3. Complexified maximal-torus Cartan subalgebras `complexifiedTorusSubalgebra`, purely imaginary root evaluation `torusWeightIm`, exponential root-space action, and explicit group-level Weyl reflections `exists_weyl_reflection_of_root`.

**Main declarations**

- `TopologicalGroup.bAutLieEquiv`
- `TopologicalGroup.killingForm_neg_posDef_and_aut_invariant`
- `TopologicalGroup.complexifiedTorusSubalgebra`
- `TopologicalGroup.isCartanSubalgebra_complexifiedTorusSubalgebra`
- `TopologicalGroup.torusWeightIm`
- `TopologicalGroup.exists_weyl_reflection_of_root`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for compact-form Killing-Cartan root-torus structure and Lie-group automorphisms of compact simple Lie groups. (23 declarations; Iwasawa 1949)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Iwasawa 1949](https://doi.org/10.2307/1969548), *On Some Types of Topological Groups*


### Lee's Total Disconnected Supplement Theorem for Compact Hausdorff Groups

`PaperLib.Topology.CompactGroup.PeterWeyl.LeeSupplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/PeterWeyl/LeeSupplement.lean) · 1 public theorems · 0 definitions · 886 lines

This module completes the proof of Lee's total disconnected supplement theorem (`compact_group_lee_supplement_proof`): every compact Hausdorff topological group `G` admits a closed totally disconnected subgroup `E ≤ G` such that `Subgroup.connectedComponentOfOne G ⊔ E = ⊤`, `(G° ⊓ E).Normal`, and `G° ⊓ E` is central in `G°`.

**Main declarations**

- `TopologicalGroup.compact_group_lee_supplement_proof`

**Literature-linked results**

- *theorem, exact match* — Main theorems and characterizations for Dong Hoon Lee's zero-dimensional closed supplement theorem G = G₀ E for compact Hausdorff groups. (1 declaration; Lee 1968)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Lee 1968](https://doi.org/10.1007/bf01114916), *Supplements for the identity component in locally compact groups*


### Projective-Limit Levi--Mal'cev Structure Theorem for Connected Compact Groups

`PaperLib.Topology.CompactGroup.PeterWeyl.LeviMalcev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/PeterWeyl/LeviMalcev.lean) · 5 public theorems · 0 definitions · 1,001 lines

This module proves the compact connected Lie Levi--Mal'cev splitting and lifts it across the Peter--Weyl Lie-quotient projective system to arbitrary connected compact Hausdorff topological groups:

1. **Compact connected Lie Levi--Mal'cev splitting** (`TopologicalGroup.lie_connected_compact_levi_malcev`, `TopologicalGroup.lie_surjective_map_centerConnectedComponent`, `TopologicalGroup.lie_finite_center_of_commutator_eq_top`): for any compact connected `IsFiniteDimRealLieGroup G`, `commutator G` is closed and connected with single-commutator generation, `Z₀(G) ⊔ commutator G = ⊤`, `Z₀(G) ⊓ commutator G` is finite, and `Z₀` is surjective under continuous surjective homomorphisms.
2. **Projective-limit connectedness criterion** (`TopologicalGroup.connectedSpace_of_forall_isLieQuotientKernel_connected`): a closed subgroup of a compact Hausdorff group whose image in every Lie quotient `G ⧸ N` is connected is itself connected.
3. **General Levi--Mal'cev theorem** (`TopologicalGroup.connected_compact_levi_malcev_proof`): for any connected compact Hausdorff topological group `G`, `commutator G` is closed and `IsSemisimpleConnectedCompact`, `Subgroup.centerConnectedComponent G ⊔ commutator G = ⊤`, and `Subgroup.centerConnectedComponent G ⊓ commutator G` is totally disconnected.

**Main declarations**

- `TopologicalGroup.lie_connected_compact_levi_malcev`
- `TopologicalGroup.lie_surjective_map_centerConnectedComponent`
- `TopologicalGroup.lie_finite_center_of_commutator_eq_top`
- `TopologicalGroup.connectedSpace_of_forall_isLieQuotientKernel_connected`
- `TopologicalGroup.connected_compact_levi_malcev_proof`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for Levi-Malcev central-semisimple decomposition G = Z₀(G)[G, G] for compact connected Hausdorff groups. (2 declarations; Malcev 1945)
- *theorem, close match* — Main theorems and characterizations for Levi-Malcev central-semisimple decomposition G = Z₀(G)[G, G] for compact connected Hausdorff groups. (3 declarations; Gotô 1949)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Malcev 1945](https://openalex.org/W2625933143), *On the theory of the Lie groups in the large*; [Gotô 1949](https://doi.org/10.2969/jmsj/00130270), *A Theorem on compact semi-simple groups*


### Product Automorphism Splitting and Central-Intersection Closed Supplements

`PaperLib.Topology.CompactGroup.PeterWeyl.ProductAutSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/PeterWeyl/ProductAutSplit.lean) · 2 public theorems · 2 definitions · 901 lines

This module proves two structural reductions on the path to Lee's total disconnected supplement theorem:

1. **Product automorphism splitting (`pi_simple_lie_birkhoffAut_split`)**: for any product `∀ i : I, S i` of compact, connected, center-free, abstractly simple finite-dimensional smooth real Lie groups, `BirkhoffAut (∀ i, S i)` contains a closed subgroup complementing `(BirkhoffAut.conjHom).range`.
2. **Pullback to a central-intersection supplement (`exists_closed_supplement_central_inf`)**: for every compact Hausdorff topological group `G`, pulling back along conjugation `G →ₜ* BirkhoffAut (G° / Z(G°)) ≃ₜ* BirkhoffAut (∀ i, S i)` produces a closed subgroup `H ≤ G` with `G° ⊔ H = ⊤` and `G° ⊓ H` central in `G°`.

**Main declarations**

- `TopologicalGroup.pi_simple_lie_birkhoffAut_split`
- `TopologicalGroup.exists_closed_supplement_central_inf`

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for automorphism group splitting on Cartesian products of pairwise non-isomorphic simple compact Lie groups. (2 declarations; Iwasawa 1949)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Iwasawa 1949](https://doi.org/10.2307/1969548), *On Some Types of Topological Groups*


### Pinned Outer Automorphism Splitting for Center-Free Compact Lie Groups

`PaperLib.Topology.CompactGroup.PeterWeyl.SimpleLiePinning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/PeterWeyl/SimpleLiePinning.lean) · 1 public theorems · 3 definitions · 1,406 lines

This module proves that for every compact, connected, center-free finite-dimensional smooth real Lie group `L`, the Birkhoff topological automorphism group `BirkhoffAut L` contains a finite (hence closed) subgroup `Γ` complementing the inner automorphism subgroup `(BirkhoffAut.conjHom).range`.

**Main declarations**

- `TopologicalGroup.lie_center_eq_bot_birkhoffAut_split`

**Literature-linked results**

- *theorem, exact match* — Main theorems and characterizations for compactness and finiteness properties of pinning-preserving automorphisms of compact simple Lie groups. (1 declaration; Bröcker & tom Dieck 1985)

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Simple Lie Product Decomposition of Central Quotients of Semisimple Connected Compact Groups

`PaperLib.Topology.CompactGroup.PeterWeyl.SimpleLieProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/PeterWeyl/SimpleLieProduct.lean) · 3 public theorems · 1 definitions · 1,387 lines

This module proves that connected center-free finite-dimensional smooth real Lie groups with simple Lie algebras are abstractly simple as groups, decomposes every compact connected center-free semisimple smooth real Lie group into a finite product of such simple Lie factors, and lifts this decomposition across the Peter--Weyl projective system to identify `G ⧸ Subgroup.center G` for any semisimple connected compact group `G`.

**Main declarations**

- `TopologicalGroup.isSimpleGroup_of_lieGroup_isSimple_center_eq_bot`
- `TopologicalGroup.lie_semisimple_center_eq_bot_equiv_pi`
- `TopologicalGroup.semisimple_connected_compact_quotient_center_proof`

**Literature-linked results**

- *theorem, exact match* — Main theorems and characterizations for canonical presentation of semisimple connected compact groups as central quotients of Cartesian products of simple simply connected compact Lie groups. (1 declaration; Gotô 1949)
- *theorem, close match* — Main theorems and characterizations for canonical presentation of semisimple connected compact groups as central quotients of Cartesian products of simple simply connected compact Lie groups. (2 declarations; Bröcker & tom Dieck 1985)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras*; [Gotô 1949](https://doi.org/10.2969/jmsj/00130270), *A Theorem on compact semi-simple groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Global Structure Pillars for Connected and General Compact Groups

`PaperLib.Topology.CompactGroup.StructurePillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CompactGroup/StructurePillars.lean) · 56 public theorems · 14 definitions · 1,413 lines

This module formalizes the global structure theory of connected and general compact Hausdorff topological groups (Hofmann and Morris, *The Structure of Compact Groups*, Chapter 9; Lee, 1968):

1. **Characteristic central-commutator intersections and central-quotient splittings** (`Subgroup.isTopCharacteristic_commutator`, `TopologicalGroup.centralIntersectionQuotientEquiv`).
2. **Closed normal subproduct rigidity of simple topological group products** (`Subgroup.piSubproduct`, `TopologicalGroup.eq_subproduct_of_isClosed_normal_pi`).
3. **Levi--Mal'cev, semisimple center-quotient, and Lee supplement pillars**: `TopologicalGroup.connected_compact_levi_malcev`, `TopologicalGroup.semisimple_connected_compact_quotient_center`, `TopologicalGroup.compact_group_lee_supplement`, and their product and Birkhoff semidirect quotient decompositions (`leviMalcevQuotientEquiv`, `leeSemidirectEquiv`).
4. **Abelian and profinite witnesses and sharpness of Hausdorffness** (`Circle`, `CantorGroup`, `IndiscretePerm3`).

**Public declarations** (extracted from source; the module docstring lists none)

`isTopCharacteristic_commutator`, `isTopCharacteristic_centerConnectedComponent_inf_commutator`, `centerConnectedComponent_inf_commutator_le_center`, `normal_map_centerConnectedComponent_inf_commutator`, `exists_mul_eq_of_normal_of_sup_eq_top`, `coe_mul_coe_eq_univ_of_normal_of_sup_eq_top`, `centralIntersectionQuotientEquiv`, `centralIntersectionQuotientEquiv_mk`, `centralIntersectionInternalEquiv`, `centralIntersectionInternalEquiv_apply`, `piSubproduct`, `mem_piSubproduct_iff`, `coe_piSubproduct`, `piSubproductContinuousMulEquiv`, `piSubproductContinuousMulEquiv_apply`, `quotientPiSubproductContinuousMulEquiv`, `quotientPiSubproductContinuousMulEquiv_mk`, `center_eq_bot_of_connected_isSimpleGroup`, `eq_subproduct_of_isClosed_normal_pi`, `eq_subproduct_of_isClosed_isConnected_normal_pi`, `connected_compact_levi_malcev`, `isClosed_commutator_of_connected_compact`, `isSemisimpleConnectedCompact_commutator`, `centerConnectedComponent_sup_commutator`, `centerConnectedComponent_mul_commutator_eq_univ`, `totallyDisconnectedSpace_centerConnectedComponent_inf_commutator`, `isClosed_centerConnectedComponent_inf_commutator`, `leviMalcevQuotientEquiv`, `leviMalcevQuotientEquiv_mk`, `connected_compact_quotient_delta_mulEquiv`, `semisimple_connected_compact_quotient_center`, `IsSemisimpleConnectedCompact.centerConnectedComponent_eq_bot`, `IsSemisimpleConnectedCompact.totallyDisconnectedSpace_center`, `IsSemisimpleConnectedCompact.exists_quotient_center_pi_simple_lie`, `compact_group_lee_supplement`, `leeComponentQuotientEquiv`, `leeComponentQuotientEquiv_mk`, `leeQuotientBirkhoffHom`, `leeQuotientBirkhoffHom_apply_mk`, `leeQuotientAction` …

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for central-intersection quotient isomorphisms, Levi-Malcev quotient splittings, and Lee semidirect-product decompositions for compact groups. (14 declarations; Gotô 1949)
- *theorem, close match* — Main theorems and characterizations for central-intersection quotient isomorphisms, Levi-Malcev quotient splittings, and Lee semidirect-product decompositions for compact groups. (14 declarations; Iwasawa 1949)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Lee 1968](https://doi.org/10.1007/bf01114916), *Supplements for the identity component in locally compact groups*; [Gotô 1949](https://doi.org/10.2969/jmsj/00130270), *A Theorem on compact semi-simple groups*; [Iwasawa 1949](https://doi.org/10.2307/1969548), *On Some Types of Topological Groups*


