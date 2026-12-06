# Heegaard

Area `PaperLib.LowDimTopology.Heegaard` of DeepMind's PaperLib: 22 modules, 1,006 public theorems, 289 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConnectedSum/Basic` | 43 | Disjoint Sum and Pointed Connected Sum Definitions for Heegaard Region Systems |
| `ConnectedSum/DisjointSum` | 24 | Structural Decompositions for Disjoint Sums of Heegaard Region Systems |
| `ConnectedSum/Homology` | 18 | Connected-Sum Properties, Basepoint-Avoiding Hat Homology Equivalence, and Witnesses |
| `CoveringSystem` | 35 | Covering Heegaard Diagrams, Generator Product Bounds, and Integral Kernel Bases |
| `GoeritzGroup` | 53 | Goeritz and Extended Goeritz Groups of Heegaard Splittings |
| `Kunneth` | 30 | Leibniz Chain Differential and Künneth Theorem for Nice Heegaard Diagrams |
| `OzsvathSzaboThreeManifold` | 66 | Ozsváth–Szabó Heegaard Floer Complexes, Exact Sequences, and Surgery Triangle |
| `SpincGrading/Basic` | 31 | Combinatorial `Spin^c` Decomposition of Heegaard Chain and Hat Homology Modules |
| `SpincGrading/Examples` | 17 | Genus-One `Spin^c` and Maslov Parity Evaluations |
| `SpincGrading/MaslovIntegrality` | 5 | Unconditional Integrality of Combinatorial Lipshitz Maslov Indices |
| `SpincGrading/Parity` | 44 | `ZMod 2` Maslov Parity Grading and Combinatorial Hopf Euler Characteristic |
| `SplitProduct` | 90 | Symplectic Lagrangian Splitting and Algebraic Split Product for Heegaard Splittings |
| `Splitting` | 57 | Topological Classification of Handlebodies, Heegaard Surfaces, and Lens Space Genus |
| `Stabilization/Basic` | 92 | Index-One Punctured-Torus Stabilization: Core Data and Euler Normalization |
| `Stabilization/Domains` | 51 | Stabilization Invariance of Domains, Curve Homology, Maslov Index, and Niceness |
| `Stabilization/Homology` | 30 | Chain Complex Isomorphism, Hat Homology Invariance, and Iterated Stabilization |
| `Symmetry/Congr` | 56 | Structural Equivalences (`congr`) of Pointed Heegaard Diagrams |
| `Symmetry/Swap` | 42 | Curve-Swap Dual `(Σ, β, α, z)` of Pointed Heegaard Diagrams |
| `Symmetry/Transpose` | 21 | Transpose Duality of the Combinatorial Hat Differential and Homology |
| `TriangleMap/Basic` | 72 | Corner Point Measures, Corner Counts, and Combinatorial Euler Measure |
| `TriangleMap/HatMap` | 59 | Combinatorial Hat Triangle Map and Genus-One Torus Triple Witnesses |
| `TriangleMap/Maslov` | 70 | Boundary-Intersection Pairings and Sarkar's Triangle Maslov Index |

### Disjoint Sum and Pointed Connected Sum Definitions for Heegaard Region Systems

`PaperLib.LowDimTopology.Heegaard.ConnectedSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/ConnectedSum/Basic.lean) · 43 public theorems · 16 definitions · 627 lines

This module defines disjoint sums of finite Heegaard intersection systems (`TauCeti.HeegaardIntersectionSystem.disjointSum`) and disjoint sums and pointed connected sums of pointed Heegaard region incidence systems (`TauCeti.HeegaardRegionSystem.disjointSum` and `TauCeti.HeegaardRegionSystem.connectedSum`), together with the quotient basepoint and region carriers (`ConnectedSumBasepoint`, `ConnectedSumRegion`), merged Euler-characteristic assignment (`connectedSumChi`), and generator product equivalences.

**Main declarations**

- `TauCeti.HeegaardIntersectionSystem.disjointSum`, `TauCeti.HeegaardIntersectionSystem.disjointSumGeneratorEquiv`, `TauCeti.HeegaardIntersectionSystem.card_generator_disjointSum`: disjoint sum of intersection systems, generator product equivalence, and generator count multiplication.
- `TauCeti.HeegaardRegionSystem.ConnectedSumBasepoint`, `TauCeti.HeegaardRegionSystem.connectedSumBasepointMk`, `TauCeti.HeegaardRegionSystem.instNontrivialConnectedSumBasepoint`: quotient basepoint carrier identifying a chosen pair of basepoints and its algebraic/cardinality instances.
- `TauCeti.HeegaardRegionSystem.disjointSum`, `TauCeti.HeegaardRegionSystem.disjointSumGeneratorEquiv`, `TauCeti.HeegaardRegionSystem.ConnectedSumRegion`, `TauCeti.HeegaardRegionSystem.connectedSumRegionMk`, `TauCeti.HeegaardRegionSystem.connectedSum`, `TauCeti.HeegaardRegionSystem.connectedSumGeneratorEquiv`, `TauCeti.HeegaardRegionSystem.connectedSumChi`: disjoint sum and pointed connected sum of Heegaard region systems, quotient region carrier, generator equivalences, and merged Euler assignment.

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Structural Decompositions for Disjoint Sums of Heegaard Region Systems

`PaperLib.LowDimTopology.Heegaard.ConnectedSum.DisjointSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/ConnectedSum/DisjointSum.lean) · 24 public theorems · 6 definitions · 406 lines

This module establishes componentwise decompositions of connecting domains, periodic domains, weak admissibility, curve homology (`curveHomologyDisjointSumEquiv`), Ozsváth–Szabó `epsilon` classes, corner counts, niceness, Euler measures, and combinatorial Maslov indices on disjoint sums `H₁.disjointSum H₂` of finite pointed Heegaard region incidence systems.

**Main declarations**

- `TauCeti.HeegaardRegionSystem.isDomainBetween_disjointSum_iff`, `TauCeti.HeegaardRegionSystem.mem_periodicDomains_disjointSum_iff`, `TauCeti.HeegaardRegionSystem.periodicDomainsDisjointSumEquiv`, `TauCeti.HeegaardRegionSystem.weaklyAdmissible_disjointSum_iff`: componentwise splitting of connecting domains, periodic domains, and weak admissibility on `H₁.disjointSum H₂`.
- `TauCeti.HeegaardRegionSystem.splitArcChain`, `TauCeti.HeegaardRegionSystem.joinArcChain`, `TauCeti.HeegaardRegionSystem.splitArcCyclesHom`, `TauCeti.HeegaardRegionSystem.joinArcCyclesHom`, `TauCeti.HeegaardRegionSystem.curveHomologyDisjointSumEquiv`, `TauCeti.HeegaardRegionSystem.curveHomologyDisjointSumEquiv_epsilon_symm`: additive isomorphism decomposing `CurveHomology` and intertwining `epsilon` on disjoint sums.
- `TauCeti.HeegaardRegionSystem.pointMeasure_disjointSum_inl`, `TauCeti.HeegaardRegionSystem.pointMeasure_disjointSum_inr`, `TauCeti.HeegaardRegionSystem.generatorPointMeasure_disjointSum`, `TauCeti.HeegaardRegionSystem.cornerCount_disjointSum_inl`, `TauCeti.HeegaardRegionSystem.cornerCount_disjointSum_inr`, `TauCeti.HeegaardRegionSystem.isNice_disjointSum_iff`, `TauCeti.HeegaardRegionSystem.eulerMeasure_disjointSum`, `TauCeti.HeegaardRegionSystem.maslovIndex_disjointSum`: componentwise niceness and additivity of point measure, Euler measure, and combinatorial Maslov index on `H₁.disjointSum H₂`.

**Literature-linked results**

- *theorem, close match* — Componentwise splitting of connecting domains, periodic domains, weak admissibility, curve homology, and the Ozsváth–Szabó Spin^c difference class ε on disjoint unions of Heegaard diagrams. (5 declarations; Ozsváth & Szabó 2004)
- *theorem, close match* — Additivity of generator point measures, Euler measures, and Lipshitz's combinatorial Maslov index across disjoint sums of Heegaard region systems. (3 declarations; Lipshitz 2006)
- *theorem, close match* — A disjoint sum of pointed Heegaard region systems is nice if and only if both summands are nice. (1 declaration; Sarkar & Wang 2010)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*; [Lipshitz 2006](https://doi.org/10.2140/gt.2006.10.955), *A cylindrical reformulation of Heegaard Floer homology*; [Sarkar & Wang 2010](https://doi.org/10.4007/annals.2010.171.1213), *An algorithm for computing some Heegaard Floer homologies*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Connected-Sum Properties, Basepoint-Avoiding Hat Homology Equivalence, and Witnesses

`PaperLib.LowDimTopology.Heegaard.ConnectedSum.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/ConnectedSum/Homology.lean) · 18 public theorems · 6 definitions · 605 lines

This module establishes the pullback and descent properties for domains, periodic domains, weak admissibility, niceness, Euler measure, combinatorial Maslov index, hat domains, hat chain complexes, and hat Heegaard Floer homology over `ZMod 2` on pointed connected sums `H₁.connectedSum H₂ z₁ z₂`, together with nontriviality, multi-basepoint admissibility/niceness, negative niceness, and lens-space evaluation witnesses.

**Main declarations**

- `TauCeti.HeegaardRegionSystem.descendConnectedSumDomain`, `TauCeti.HeegaardRegionSystem.forall_basepoint_connectedSum_eq_zero_iff`, `TauCeti.HeegaardRegionSystem.connectedSumEquivDisjointSumGen`, `TauCeti.HeegaardRegionSystem.isDomainBetween_connectedSum_iff`, `TauCeti.HeegaardRegionSystem.mem_periodicDomains_connectedSum_iff`, `TauCeti.HeegaardRegionSystem.periodicDomainsConnectedSumEquiv`, `TauCeti.HeegaardRegionSystem.weaklyAdmissible_connectedSum_iff`: descent of basepoint-vanishing domains and identification of connecting domains, periodic domains, and weak admissibility on `H₁.connectedSum H₂ z₁ z₂` with those on `H₁.disjointSum H₂`.
- `TauCeti.HeegaardRegionSystem.cornerCount_connectedSum_inl_of_ne`, `TauCeti.HeegaardRegionSystem.cornerCount_connectedSum_inr_of_ne`, `TauCeti.HeegaardRegionSystem.isNice_connectedSum_iff`, `TauCeti.HeegaardRegionSystem.eulerMeasure_connectedSum_of_basepoint_eq_zero`, `TauCeti.HeegaardRegionSystem.maslovIndex_connectedSum_of_basepoint_eq_zero`: niceness equivalence and equality of Euler measure and Maslov index for basepoint-vanishing domains on pointed connected sums.
- `TauCeti.HeegaardRegionSystem.hatDomainsConnectedSumEquiv`, `TauCeti.HeegaardRegionSystem.hatCoefficient_connectedSum_eq_disjointSum`, `TauCeti.HeegaardRegionSystem.connectedSumChainEquivDisjointSum`, `TauCeti.HeegaardRegionSystem.connectedSumChainEquivDisjointSum_hatDifferential`, `TauCeti.HeegaardRegionSystem.connectedSumHatHomologyEquivDisjointSum`: basepoint-avoiding hat-domain, hat-coefficient, chain-complex, and hat-homology equivalences between pointed connected sums and disjoint sums.
- `TauCeti.HeegaardRegionSystem.instNontrivialConnectedSumRegion`, `TauCeti.HeegaardRegionSystem.weaklyAdmissible_and_isNice_circleTimesSphere_connectedSum`, `TauCeti.HeegaardRegionSystem.weaklyAdmissible_and_isNice_doublyPointed_trefoil_connectedSum`, `TauCeti.HeegaardRegionSystem.not_isNice_trefoil_connectedSum_circleTimesSphere`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_lensSpace_connectedSum_of_disjointSum`: nontriviality, multi-basepoint admissibility/niceness witnesses, and lens-space evaluations.

**Literature-linked results**

- *theorem, close match* — Identification of basepoint-avoiding connecting domains, periodic domains, weak admissibility, Euler measure, and Maslov index on H₁ # H₂ with those on the disjoint union. (6 declarations; Ozsváth & Szabó 2004)
- *theorem, close match* — Preservation of niceness under pointed connected sum (merging basepoint regions) and chain/homology isomorphism of combinatorial HF̂ over F₂ with the disjoint sum. (6 declarations; Sarkar & Wang 2010)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*; [Sarkar & Wang 2010](https://doi.org/10.4007/annals.2010.171.1213), *An algorithm for computing some Heegaard Floer homologies*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Covering Heegaard Diagrams, Generator Product Bounds, and Integral Kernel Bases

`PaperLib.LowDimTopology.Heegaard.CoveringSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/CoveringSystem.lean) · 35 public theorems · 9 definitions · 1,153 lines

This module develops three general combinatorial and linear-algebraic tools for pointed Heegaard diagrams and periodic-domain estimates, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Generator count product bounds (`TauCeti.HeegaardIntersectionSystem`)**: `card_generator_le_prod_alpha_card` and `card_generator_le_prod_beta_card` bound the generator count by the product of `α`- and `β`-fiber intersection counts, with `n = 2` equality and strict-inequality witnesses.
2. **Finite covering morphisms of region systems (`TauCeti.HeegaardRegionSystem`)**: `CoveringMap H' H` packages a region-weighted covering morphism with positive sheet degrees `regionDeg`, boundary-fiber matching, and basepoint lifting; `pullbackDomain` and `pushforwardDomain` preserve `periodicDomains`, yielding invariance of weak admissibility (`CoveringMap.weaklyAdmissible_iff`), alongside `coverGenus`, Riemann–Hurwitz identities, and a degree-`2` covering witness over `circleTimesSphere 0`.
3. **Maximal-minor integral kernel basis (`Matrix`)**: `exists_integral_kernel_basis_maxMinor` constructs a `ℚ`-independent integral kernel basis of size `b = n - r` with peak bound `R > 0`, `R • ker_ℤ ⊆ span_ℤ`, and Hadamard/AM-GM bound `R ≤ ((∑ i, ∑ j, |A i j|) / r) ^ r`, plus `Fin 2 × Fin 3` witnesses.

**Main definitions**

- `TauCeti.HeegaardIntersectionSystem.twoCurveEqualIntersection`, `TauCeti.HeegaardIntersectionSystem.twoCurveStrictIntersection`: `n = 2` Heegaard intersection systems attaining equality and strict inequality in the generator product upper bound.
- `TauCeti.HeegaardRegionSystem.CoveringMap`, `TauCeti.HeegaardRegionSystem.CoveringMap.pullbackDomain`, `TauCeti.HeegaardRegionSystem.CoveringMap.pushforwardDomain`: region-weighted covering morphisms between pointed Heegaard region systems, together with pullback and degree-weighted pushforward homomorphisms on domains.
- `TauCeti.HeegaardRegionSystem.coverGenus`, `TauCeti.HeegaardRegionSystem.doubleCoverCircleTimesSphere`, `TauCeti.HeegaardRegionSystem.doubleCoverCircleTimesSphereCoveringMap`: cover genus formula and an explicit degree-`2` covering over `circleTimesSphere 0`.

**Main results**

- `TauCeti.HeegaardIntersectionSystem.card_generator_le_prod_alpha_card`, `TauCeti.HeegaardIntersectionSystem.card_generator_le_prod_beta_card`, `TauCeti.HeegaardIntersectionSystem.card_generator_twoCurveEqualIntersection`, `TauCeti.HeegaardIntersectionSystem.card_generator_twoCurveStrictIntersection`: fiberwise product bounds on generator counts and concrete witnesses.
- `TauCeti.HeegaardRegionSystem.CoveringMap.alphaBoundary_pullbackDomain`, `TauCeti.HeegaardRegionSystem.CoveringMap.betaBoundary_pullbackDomain`, `TauCeti.HeegaardRegionSystem.CoveringMap.alphaBoundary_pushforwardDomain`, `TauCeti.HeegaardRegionSystem.CoveringMap.betaBoundary_pushforwardDomain`, `TauCeti.HeegaardRegionSystem.CoveringMap.pullbackDomain_mem_periodicDomains`, `TauCeti.HeegaardRegionSystem.CoveringMap.pushforwardDomain_mem_periodicDomains`, `TauCeti.HeegaardRegionSystem.CoveringMap.weaklyAdmissible_iff`: commutation of boundary maps with pullback and pushforward, periodic-domain preservation, and invariance of weak admissibility under finite coverings.
- `TauCeti.HeegaardRegionSystem.eulerChar_coverGenus`, `TauCeti.HeegaardRegionSystem.curveCount_coverGenus`, `TauCeti.HeegaardRegionSystem.weaklyAdmissible_doubleCoverCircleTimesSphere`: Riemann–Hurwitz identities and weak admissibility of the degree-`2` covering witness.
- `Matrix.exists_integral_kernel_basis_maxMinor`, `Matrix.integralKernelBasis_finTwoThree_witness`, `Matrix.integralKernelBasis_finTwoThree_sharp_witness`: Cramer/maximal-minor construction of an integral kernel basis with Hadamard/AM-GM peak bound and concrete `Fin 2 × Fin 3` witnesses.

**Literature-linked results**

- *theorem, related* — Fiberwise product upper bounds on Heegaard generator counts and invariance of periodic-domain nonnegativity (weak admissibility) under finite sheeted covering morphisms via pullback and pushforward of domains. (9 declarations; Ozsváth & Szabó 2004)
- *theorem, broader than source* — Cramer/maximal-minor construction of a Q-independent integral kernel basis of size n - r with Hadamard/AM-GM entry bound R ≤ ((∑ |A_{ij}|)/r)^r for periodic-domain lattices. (3 declarations; Bombieri & Vaaler 1983)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Bombieri & Vaaler 1983](https://doi.org/10.1007/bf01393823), *On Siegel's lemma*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic topology*


### Goeritz and Extended Goeritz Groups of Heegaard Splittings

`PaperLib.LowDimTopology.Heegaard.GoeritzGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/GoeritzGroup.lean) · 53 public theorems · 28 definitions · 1,307 lines

This module defines the Goeritz homeomorphism subgroup, extended Goeritz homeomorphism subgroup, isotopy-to-identity subgroups, topological Goeritz group, and extended Goeritz group of an arbitrary Heegaard splitting `s : TauCeti.HeegaardSplitting M`, together with their surface restriction homomorphisms, outer fundamental-group representations, parity exact sequence, semidirect product splittings along a handlebody-exchanging involution, and non-vacuity on the genus-one Clifford splitting of the three-sphere.

**Main definitions**

- `TauCeti.HeegaardSplitting.goeritzHomeoSubgroup`: self-homeomorphisms of `M` preserving both handlebodies `s.left` and `s.right` setwise.
- `TauCeti.HeegaardSplitting.extGoeritzHomeoSubgroup`: self-homeomorphisms of `M` either preserving both handlebodies or exchanging `s.left` and `s.right`.
- `TauCeti.HeegaardSplitting.extGoeritzParityHom`: the index-two parity homomorphism from `s.extGoeritzHomeoSubgroup` to `Multiplicative (ZMod 2)` when `s.left ≠ s.right`.
- `TauCeti.HeegaardSplitting.goeritzIsotopySubgroup`: elements of `s.goeritzHomeoSubgroup` isotopic to the identity through ambient isotopies preserving `s.left` and `s.right` at all times.
- `TauCeti.HeegaardSplitting.extGoeritzIsotopySubgroup`: elements of `s.extGoeritzHomeoSubgroup` isotopic to the identity through ambient isotopies preserving `s.surface` at all times.
- `TauCeti.HeegaardSplitting.GoeritzGroup`, `TauCeti.HeegaardSplitting.ExtGoeritzGroup`: the topological Goeritz and extended Goeritz groups as isotopy quotients.
- `TauCeti.HeegaardSplitting.goeritzToExtGoeritz`, `TauCeti.HeegaardSplitting.goeritzToMappingClassGroup`, `TauCeti.HeegaardSplitting.extGoeritzToMappingClassGroup`, `TauCeti.HeegaardSplitting.goeritzToOutFundamentalGroup`, `TauCeti.HeegaardSplitting.extGoeritzToOutFundamentalGroup`, `TauCeti.HeegaardSplitting.goeritzToSurfaceOutFundamentalGroup`, `TauCeti.HeegaardSplitting.extGoeritzToSurfaceOutFundamentalGroup`: canonical inclusion, Heegaard surface mapping-class restrictions, and outer fundamental-group actions.
- `TauCeti.HeegaardSplitting.extGoeritzHomeoSubgroupMulEquivSemidirect`, `TauCeti.HeegaardSplitting.extGoeritzGroupMulEquivSemidirect`: explicit semidirect product decompositions induced by a handlebody-swapping involution.
- `TauCeti.HeegaardSplitting.cliffordSwapHomeomorph`, `TauCeti.HeegaardSplitting.instNontrivialExtGoeritzGroupClifford`: explicit handlebody-swapping involution on `TauCeti.cliffordHeegaardSplitting` witnessing nontriviality of its extended Goeritz group.

**Main results**

- `TauCeti.HeegaardSplitting.normal_goeritzHomeoSubgroup_comap` and `TauCeti.HeegaardSplitting.index_goeritzHomeoSubgroup_comap_le_two`: normality and index bound `≤ 2` of the Goeritz homeomorphism group inside the extended Goeritz homeomorphism group.
- `TauCeti.HeegaardSplitting.mem_goeritzIsotopySubgroup_iff_coe_mem_extGoeritzIsotopySubgroup` and `TauCeti.HeegaardSplitting.injective_goeritzToExtGoeritz`: every surface-preserving ambient isotopy preserves each handlebody at every time, yielding unconditional injectivity of `s.goeritzToExtGoeritz`.
- `TauCeti.HeegaardSplitting.extGoeritzGroupQuotientRangeMulEquiv`: exact index-two quotient `s.ExtGoeritzGroup ⧸ s.goeritzToExtGoeritz.range ≃* Multiplicative (ZMod 2)` whenever a handlebody-swapping homeomorphism exists.

**Literature-linked results**

- *theorem, close match* — Extended Goeritz group allowing handlebody exchange, index-two parity exact sequence, semidirect product splitting along a handlebody-swapping involution, and Clifford genus-1 S³ witness. (8 declarations; Powell 1980)

**Sources**: [Goeritz 1933](https://doi.org/10.1007/bf02940650), *Die Abbildungen der Brezelfläche und der Vollbrezel vom Geschlecht 2*; [Powell 1980](https://doi.org/10.1090/s0002-9947-1980-0549161-6), *Homeomorphisms of S³ leaving a Heegaard surface invariant*; [Schultens 2014](https://doi.org/10.1090/gsm/151), *Introduction to 3-Manifolds*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Leibniz Chain Differential and Künneth Theorem for Nice Heegaard Diagrams

`PaperLib.LowDimTopology.Heegaard.Kunneth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/Kunneth.lean) · 30 public theorems · 13 definitions · 981 lines

This module proves the hat-domain splitting, Leibniz tensor-product differential formula, square-zero preservation, and algebraic `ZMod 2` Künneth isomorphism and dimension product formula for disjoint and pointed connected sums of weakly admissible nice Heegaard region systems.

**Main declarations**

- `TauCeti.HeegaardRegionSystem.disjointSumChainEquivTensor`, `TauCeti.HeegaardRegionSystem.connectedSumChainEquivTensor`: tensor hat-chain equivalences.
- `TauCeti.HeegaardRegionSystem.mem_hatDomains_disjointSum_iff`, `TauCeti.HeegaardRegionSystem.disjointSumChainEquivTensor_symm_comp_hatDifferential`, `TauCeti.HeegaardRegionSystem.connectedSumChainEquivTensor_symm_comp_hatDifferential`: hat-domain splitting and Leibniz tensor-product differential formulas.
- `TauCeti.HeegaardRegionSystem.hatDifferential_disjointSum_comp_self`, `TauCeti.HeegaardRegionSystem.hatDifferential_connectedSum_comp_self`, `TauCeti.HeegaardRegionSystem.hatHomologyDisjointSumEquivTensor`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_disjointSum`, `TauCeti.HeegaardRegionSystem.hatHomologyConnectedSumEquivTensor`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_connectedSum`: square-zero preservation, canonical `ZMod 2` Künneth homology isomorphisms, and dimension product formulas.
- `TauCeti.HeegaardRegionSystem.finrank_hatHomology_circleTimesSphere_connectedSum`, `TauCeti.HeegaardRegionSystem.hatDifferential_trefoil_connectedSum_circleTimesSphere_ne_zero`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_trefoil_connectedSum_circleTimesSphere`: genus-`2` evaluations and active non-zero differential Künneth witness.

**Literature-linked results**

- *theorem, close match* — Tensor-product splitting of the hat chain complex, Leibniz differential ∂(x ⊗ y) = ∂x ⊗ y + x ⊗ ∂y, and Künneth isomorphism HF̂(H₁ # H₂) ≅ HF̂(H₁) ⊗_{F₂} HF̂(H₂) for nice weakly admissible diagrams. (8 declarations; Ozsváth & Szabó 2004)
- *theorem, close match* — Combinatorial Maslov-index-one hat domain splitting on nice diagrams, forcing cross-summand domains to vanish by nonnegativity and Maslov additivity. (4 declarations; Sarkar & Wang 2010)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*; [Sarkar & Wang 2010](https://doi.org/10.4007/annals.2010.171.1213), *An algorithm for computing some Heegaard Floer homologies*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Ozsváth–Szabó Heegaard Floer Complexes, Exact Sequences, and Surgery Triangle

`PaperLib.LowDimTopology.Heegaard.OzsvathSzaboThreeManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/OzsvathSzaboThreeManifold.lean) · 66 public theorems · 42 definitions · 1,495 lines

Ozsváth–Szabó Heegaard Floer package for closed oriented 3-manifolds on `TauCeti.HeegaardRegionSystem` and Mathlib `ChainComplex` / `CochainComplex` over `ZMod 2`:

1. Basepoint-filtered domains (`floerDomains`), admissibility finiteness, `floerCoefficient`, `SpincGenerator`, and vanishing on `lensSpace`.
2. Differentials (`cfInfinityDiff`, `cfMinusDiff`, `cfPlusDiff`, `cfHatDiff`), graded submodules, `ChainComplex (ModuleCat.{u} (ZMod 2)) ℤ` complexes, and `spincCFPlus`.
3. `U`-action and short exact sequences `0 → CF^- → CF^∞ → CF^+ → 0` and `0 → CF^hat → CF^+ →[U] CF^+[2] → 0` with homology exact sequences.
4. `IsTowerGrading`, `isTowerGrading_sphereThree_iff` (`d(S³) = 0`), `finrank_hfHat_lensSpace`, and `finrank_spinc_hfHat_lensSpace`.
5. Mapping cone comparison (`coneComparisonMap`), `surgeryConnectingMap`, and `surgery_exact_triangle` via `CochainComplex.mappingCone` and `HomotopyCategory.homologyFunctor`.

**Public declarations** (extracted from source; the module docstring lists none)

`floerDomains`, `finite_floerDomains_of_weaklyAdmissible`, `finite_floerDomainMultiplicities_of_stronglyAdmissible`, `floerCoefficient`, `floerCoefficient_ne_zero_imp_sameSpinc`, `floerCoefficient_ne_zero_imp_relativeGrading`, `SpincGenerator`, `spincFloerCoefficient`, `stronglyAdmissible_lensSpace`, `floerDomains_lensSpace_eq_empty`, `floerCoefficient_lensSpace_eq_zero`, `supportFinset`, `cfInfinityDiff`, `cfInfinityDiff_comp_self`, `cfMinusDiff`, `cfMinusDiff_comp_self`, `cfPlusDiff`, `cfPlusDiff_comp_self`, `cfHatDiff`, `cfHatDiff_comp_self`, `cfInfinitySubmodule`, `cfMinusSubmodule`, `cfPlusSubmodule`, `cfHatSubmodule`, `mkGradedChainComplex`, `cfInfinityComplex`, `cfMinusComplex`, `cfPlusComplex`, `cfHatComplex`, `shiftTwoChainComplex`, `HFInfinity`, `HFMinus`, `HFPlus`, `HFHat`, `iotaMinusLinear`, `piPlusLinear`, `iotaHatLinear`, `uActionInfLinear`, `uActionMinusLinear`, `uActionPlusLinear` …

**Literature-linked results**

- *theorem, close match* — Basepoint-filtered Whitney domains, weak/strong admissibility finiteness, Spin^c/Maslov grading compatibility, graded CF^infty/CF^-/CF^+/CF^hat ChainComplex realizations over ZMod 2, and exactness of 0 -> CF^- -> CF^infty -> CF^+ -> 0 and 0 -> CF^hat -> CF^+ ->[U] CF^+[2] -> 0. (18 declarations; Ozsváth & Szabó 2004)
- *theorem, close match* — Unconditional lens space HF^hat finrank computations (dim HF^hat(L(p, q)) = p and dim HF^hat(L(p, q), s) = 1) and the mapping-cone triangle detection / surgery exact triangle. (8 declarations; Ozsváth & Szabó 2004)
- *theorem, close match* — U-tower grading predicate for the correction term d(Y, s), Spin^c-anchored integer Maslov grading spincCFPlus, and explicit evaluation of the U-tower gradings of S^3 showing d(S^3) = 0. (4 declarations; Ozsváth & Szabó 2003)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*; [Ozsváth & Szabó 2003](https://doi.org/10.1016/s0001-8708(02)00030-0), *Absolutely graded Floer homologies and intersection forms for four-manifolds with boundary*


### Combinatorial `Spin^c` Decomposition of Heegaard Chain and Hat Homology Modules

`PaperLib.LowDimTopology.Heegaard.SpincGrading.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/SpincGrading/Basic.lean) · 31 public theorems · 18 definitions · 505 lines

This module defines the combinatorial `Spin^c` equivalence relation `SameSpinc` (`ε(x, y) = 0`) and finite quotient `SpincQuotient` on a finite Heegaard region system (`TauCeti.HeegaardRegionSystem`), embeds `SpincQuotient` into `CurveHomology`, and decomposes both the generator chain module and combinatorial hat Heegaard Floer homology into direct sums indexed by `SpincQuotient`.

**Main declarations**

- `TauCeti.HeegaardRegionSystem.SameSpinc`, `TauCeti.HeegaardRegionSystem.spincSetoid`, `TauCeti.HeegaardRegionSystem.SpincQuotient`, `TauCeti.HeegaardRegionSystem.spincMk`: combinatorial `Spin^c` equivalence relation and quotient of generators.
- `TauCeti.HeegaardRegionSystem.spincToCurveHomology`, `TauCeti.HeegaardRegionSystem.spincToCurveHomology_injective`, `TauCeti.HeegaardRegionSystem.natCard_spincQuotient_le_curveHomology`, `TauCeti.HeegaardRegionSystem.card_spincQuotient_le_card_curveHomology`, `TauCeti.HeegaardRegionSystem.spincEquivCurveHomologyOfSurjective`: anchored embedding into `CurveHomology` and cardinality bounds.
- `TauCeti.HeegaardRegionSystem.spincChainPiece`, `TauCeti.HeegaardRegionSystem.spincChainProj`, `TauCeti.HeegaardRegionSystem.spincChainDecompose`: `Spin^c` chain submodules, projections, and direct-sum chain decomposition.
- `TauCeti.HeegaardRegionSystem.hatCoefficient_ne_zero_imp_sameSpinc`, `TauCeti.HeegaardRegionSystem.hatDifferential_mem_spincChainPiece`, `TauCeti.HeegaardRegionSystem.spincHatDifferential`, `TauCeti.HeegaardRegionSystem.hatDifferential_comp_self_eq_zero_iff_forall_spinc`, `TauCeti.HeegaardRegionSystem.spincHatCycles`, `TauCeti.HeegaardRegionSystem.spincHatBoundaries`, `TauCeti.HeegaardRegionSystem.spincHatHomology`, `TauCeti.HeegaardRegionSystem.hatHomologyEquivDirectSumSpinc`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_eq_sum_spinc`: preservation under `hatDifferential`, `Spin^c` hat homology summands, direct-sum splitting, and dimension additivity.

**Literature-linked results**

- *theorem, close match* — Combinatorial Spin^c equivalence (ε(x, y) = 0 ⇔ existence of a connecting domain), injective anchoring into H₁ curve homology, preservation of Spin^c classes by ∂̂, and direct-sum decomposition HF̂ ≅ ⨁_s HF̂(s). (11 declarations; Ozsváth & Szabó 2004)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Genus-One `Spin^c` and Maslov Parity Evaluations

`PaperLib.LowDimTopology.Heegaard.SpincGrading.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/SpincGrading/Examples.lean) · 17 public theorems · 1 definitions · 437 lines

This module evaluates the combinatorial `Spin^c` quotient, `Spin^c` hat homology ranks, `ZMod 2` Maslov parity grading, and combinatorial Hopf Euler characteristic on the canonical genus-one Heegaard diagrams: lens spaces `lensSpace p q r`, `circleTimesSphere r` (`S¹ × S²`), and the singly pointed genus-one trefoil diagram `trefoil`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.HeegaardRegionSystem.Examples.lensSpaceSpincEquiv`: explicit bijection `(lensSpace p q r).SpincQuotient ≃ ZMod p` sending `[x_a] ↦ a`.

**Main results**

- `PaperLib.HeegaardRegionSystem.Examples.lensSpaceSpincEquiv_mk`, `PaperLib.HeegaardRegionSystem.Examples.lensSpaceSpincEquiv_symm_apply`, `PaperLib.HeegaardRegionSystem.Examples.card_spincQuotient_lensSpace`, `PaperLib.HeegaardRegionSystem.Examples.sameSpinc_lensSpace_iff`, `PaperLib.HeegaardRegionSystem.Examples.finrank_spincHatHomology_lensSpace`: `Spin^c` bijection with `ZMod p`, cardinality `p`, and unit `ZMod 2`-dimension per `Spin^c` summand on `lensSpace p q r`.
- `PaperLib.HeegaardRegionSystem.Examples.circleTimesSphereGenerator_injective`, `PaperLib.HeegaardRegionSystem.Examples.sameSpinc_circleTimesSphere`, `PaperLib.HeegaardRegionSystem.Examples.card_spincQuotient_circleTimesSphere`, `PaperLib.HeegaardRegionSystem.Examples.card_spincQuotient_circleTimesSphere_zero`, `PaperLib.HeegaardRegionSystem.Examples.maslovParity_circleTimesSphere_zero_zero_one`, `PaperLib.HeegaardRegionSystem.Examples.finrank_spincHatHomologyEven_circleTimesSphere_zero`, `PaperLib.HeegaardRegionSystem.Examples.finrank_spincHatHomologyOdd_circleTimesSphere_zero`, `PaperLib.HeegaardRegionSystem.Examples.eulerChar_circleTimesSphere_zero`: generator injectivity, unique `Spin^c` class, opposite `ZMod 2` Maslov parities, unit even and odd homology dimensions, and vanishing combinatorial Euler characteristic on `circleTimesSphere 0`.
- `PaperLib.HeegaardRegionSystem.Examples.card_spincQuotient_trefoil`, `PaperLib.HeegaardRegionSystem.Examples.maslovParity_trefoil_unit_anchor_two`, `PaperLib.HeegaardRegionSystem.Examples.finrank_spincParityChainPiece_trefoil_unit_anchor_two`, `PaperLib.HeegaardRegionSystem.Examples.spincEulerChar_trefoil_unit_anchor_two`: unique `Spin^c` class, explicit `ZMod 2` Maslov parities, parity chain dimensions, and combinatorial Euler characteristic `-1` on `trefoil`.

**Literature-linked results**

- *theorem, close match* — Explicit Spin^c classification and HF̂ rank/parity evaluations on genus-one diagrams of lens spaces L(p, q) (p Spin^c classes, each of rank 1) and S¹ × S² (unique supported Spin^c class of even/odd ranks 1, 1 and Euler characteristic 0). (9 declarations; Ozsváth & Szabó 2004)
- *theorem, related* — Genus-one singly pointed trefoil diagram Spin^c uniqueness, Maslov parity grading, and Euler characteristic ±1. (4 declarations; Ozsváth & Szabó 2003)
- *theorem, related* — Explicit genus-one (1, 1)-diagram generators and Maslov gradings for torus/trefoil knots. (2 declarations; Goda, Matsuda & Morifuji 2005)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Ozsváth & Szabó 2003](https://doi.org/10.1016/j.aim.2003.05.001), *Holomorphic disks and knot invariants*; [Goda, Matsuda & Morifuji 2005](https://doi.org/10.1007/s10711-004-5403-2), *Knot Floer Homology of (1, 1)-Knots*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Unconditional Integrality of Combinatorial Lipshitz Maslov Indices

`PaperLib.LowDimTopology.Heegaard.SpincGrading.MaslovIntegrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/SpincGrading/MaslovIntegrality.lean) · 5 public theorems · 0 definitions · 207 lines

This module establishes the unconditional integrality of combinatorial Lipshitz disk Maslov indices on finite Heegaard region systems (`TauCeti.HeegaardRegionSystem`): for every domain `D` connecting generator `x` to generator `y` and every region Euler-characteristic assignment `χ`, the rational Maslov index `H.maslovIndex χ x y D` lies in `AddSubgroup.zmultiples (1 : ℚ)` (`∈ ℤ`). The proof reduces the quarter-integer point-measure term to a pointwise crossing-compatible modulo-`4` telescoping identity on `α`- and `β`-arc boundaries. Consequently, every periodic Maslov index and every singly pointed relative Maslov grading takes integer values.

**Main declarations**

- `TauCeti.HeegaardRegionSystem.IsDomainBetween.maslovIndex_mem_zmultiples_one`: unconditional integrality of `H.maslovIndex χ x y D` for any domain `D` connecting `x` to `y`.
- `TauCeti.HeegaardRegionSystem.IsDomainBetween.exists_int_maslovIndex_eq`: existential integer formulation of `maslovIndex_mem_zmultiples_one`.
- `TauCeti.HeegaardRegionSystem.periodicMaslovIndices_le_zmultiples_one`: every periodic Maslov index at a generator `x` lies in `AddSubgroup.zmultiples (1 : ℚ)`.
- `TauCeti.HeegaardRegionSystem.IsDomainBetween.maslovIndex_sub_two_mul_mem_zmultiples_one`: integrality of `μ(D) - 2 n_z(D)`.
- `TauCeti.HeegaardRegionSystem.relativeGrading_mem_zmultiples_one`: integrality of singly pointed relative Maslov gradings when periodic Maslov indices vanish.

**Literature-linked results**

- *theorem, close match* — Unconditional integrality of Lipshitz's combinatorial Maslov index μ(D) = e(D) + n_x(D) + n_y(D) ∈ ℤ for every integral domain connecting two Heegaard generators, plus integrality of periodic Maslov indices and relative gradings. (5 declarations; Lipshitz 2006)

**Sources**: [Lipshitz 2006](https://doi.org/10.2140/gt.2006.10.955), *A cylindrical reformulation of Heegaard Floer homology*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*


### `ZMod 2` Maslov Parity Grading and Combinatorial Hopf Euler Characteristic

`PaperLib.LowDimTopology.Heegaard.SpincGrading.Parity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/SpincGrading/Parity.lean) · 44 public theorems · 42 definitions · 1,175 lines

Flags: 1 formalization caveat

This module constructs the relative `ZMod 2` Maslov parity grading `maslovParity` on singly pointed genus-`n` Heegaard region systems (`TauCeti.HeegaardRegionSystem`) with even periodic Maslov indices, splits each `Spin^c` chain summand and hat homology module into even and odd parity pieces, and proves the combinatorial Hopf trace / Euler characteristic formula `dim HF̂₀ - dim HF̂₁ = #even - #odd` together with the Euler-characteristic rank lower bound and anchor independence.

**Main declarations**

- `HeegaardRegionSystem.maslovParity`, `HeegaardRegionSystem.maslovParity_def`, `HeegaardRegionSystem.maslovParity_of_not_sameSpinc`, `HeegaardRegionSystem.IsDomainBetween.maslovParity_eq_intCast`, `HeegaardRegionSystem.maslovParity_self`, `HeegaardRegionSystem.maslovParity_add`, `HeegaardRegionSystem.maslovParity_comm`, `HeegaardRegionSystem.maslovParity_eq_add_one_of_hatCoefficient_ne_zero`: `ZMod 2` Maslov parity, domain independence, additivity, symmetry, and parity flip under `hatDifferential`.
- `HeegaardRegionSystem.spincParityChainPiece`, `HeegaardRegionSystem.finrank_spincParityChainPiece`, `HeegaardRegionSystem.spincParityChainProj`, `HeegaardRegionSystem.spincParityChainIncl`, `HeegaardRegionSystem.spincChainPieceEquivParityProd`: even/odd `Spin^c` chain summands and direct-sum splitting.
- `HeegaardRegionSystem.spincHatDifferentialEven`, `HeegaardRegionSystem.spincHatDifferentialOdd`, `HeegaardRegionSystem.spincHatHomologyEven`, `HeegaardRegionSystem.spincHatHomologyOdd`, `HeegaardRegionSystem.spincHatHomologyEquivEvenProdOdd`, `HeegaardRegionSystem.eulerChar_spincHatHomology`, `HeegaardRegionSystem.natAbs_eulerChar_le_finrank_spincHatHomology`, `HeegaardRegionSystem.natAbs_spincEulerChar_congr_anchor`: even/odd homology splitting, combinatorial Hopf Euler characteristic formula, rank lower bound, and anchor independence.

**Literature-linked results**

- *theorem, close match* — Relative Z/2Z Maslov parity grading when periodic Maslov indices are even, degree-1 parity flip of ∂̂, even/odd homology splitting, Hopf Euler characteristic formula dim HF̂_even - dim HF̂_odd = #even - #odd, and anchor-independent rank lower bound. (10 declarations; Ozsváth & Szabó 2004)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Symplectic Lagrangian Splitting and Algebraic Split Product for Heegaard Splittings

`PaperLib.LowDimTopology.Heegaard.SplitProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/SplitProduct.lean) · 90 public theorems · 18 definitions · 1,063 lines

This module formalizes the genus-$g$ symplectic intersection form on the first integral homology $\mathbb{Z}^{2g}$ of a closed orientable surface in paired meridian/longitude coordinates $(a_0, x_0, \dots, a_{g-1}, x_{g-1})$, the complementary Lagrangian projections onto the two handlebody kernels $L_1 = \mathrm{span}(x_0, \dots, x_{g-1})$ and $L_2 = \mathrm{span}(a_0, \dots, a_{g-1})$, the intrinsic algebraic split product $$\mathrm{split}(v) = \omega_g(p_2(v), p_1(v)) = \sum_{i=0}^{g-1} a_i x_i,$$ its characterization as the diagonal of any Seifert or surface-linking bilinear form vanishing on the handlebody kernels, its invariance under handlebody block automorphisms $\mathrm{diag}(A, (A^{\mathsf{T}})^{-1})$ and handlebody exchange, its transformation laws under symplectic transvections, and its genus-$2$ identification with `PaperLib.Matrix.GeneralLinearGroup.splitProductVec` and `PaperLib.Matrix.GeneralLinearGroup.goeritzBlock`.

**Public declarations** (extracted from source; the module docstring lists none)

`evenIdx`, `oddIdx`, `evenIdx_val`, `oddIdx_val`, `evenIdx_two_zero`, `oddIdx_two_zero`, `evenIdx_two_one`, `oddIdx_two_one`, `heegaardSympForm`, `heegaardSympForm_def`, `heegaardSympForm_zero_left`, `heegaardSympForm_zero_right`, `heegaardSympForm_self`, `heegaardSympForm_skew`, `heegaardSympForm_add_left`, `heegaardSympForm_add_right`, `heegaardSympForm_neg_left`, `heegaardSympForm_neg_right`, `heegaardSympForm_smul_left`, `heegaardSympForm_smul_right`, `heegaardSympBilin`, `heegaardSympBilin_apply`, `isAlt_heegaardSympBilin`, `leftHandlebodyProj`, `rightHandlebodyProj`, `leftHandlebodyProj_apply`, `rightHandlebodyProj_apply`, `leftHandlebodyProj_apply_even`, `leftHandlebodyProj_apply_odd`, `rightHandlebodyProj_apply_even`, `rightHandlebodyProj_apply_odd`, `leftHandlebodyProj_add_rightHandlebodyProj`, `rightHandlebodyProj_add_leftHandlebodyProj`, `leftHandlebodyProj_idem`, `rightHandlebodyProj_idem`, `leftHandlebodyProj_rightHandlebodyProj`, `rightHandlebodyProj_leftHandlebodyProj`, `heegaardSympForm_leftHandlebodyProj`, `heegaardSympForm_rightHandlebodyProj`, `heegaardSympForm_eq_zero_of_mem_left` …

**Literature-linked results**

- *theorem, close match* — Symplectic meridian–longitude intersection form on H₁(Σ_g; ℤ) ≅ ℤ^{2g}, complementary handlebody Lagrangian projections, block handlebody automorphisms diag(A, (Aᵀ)⁻¹), and symplectic transvections. (8 declarations; Birman 1975)
- *theorem, related* — Algebraic cross-handlebody split product ω_g(p₂(v), p₁(v)) = ∑ a_i x_i and its characterization as the diagonal of any Seifert bilinear form vanishing on both handlebody kernels and skew-differing by ω_g. (7 declarations; Rolfsen 1976)

**Sources**: [Birman 1975](https://doi.org/10.1515/9781400881512-012), *On the equivalence of Heegaard splittings of closed, orientable 3-manifolds*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*


### Topological Classification of Handlebodies, Heegaard Surfaces, and Lens Space Genus

`PaperLib.LowDimTopology.Heegaard.Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/Splitting.lean) · 57 public theorems · 4 definitions · 828 lines

This module develops the topological classification of standard handlebodies by free-group rank, the point-set and 3-manifold topology of Heegaard surfaces and pieces of a Heegaard splitting, the unconditional Heegaard genus dichotomy and Waldhausen rank-versus-genus identity across all three-dimensional lens spaces $L(m; \ell_0, \ell_1)$ ($m \ge 1$), and finite-quotient lower bounds on Heegaard genus.

**Main declarations**

- `TauCeti.rank_fundamentalGroup_planarSurface`, `TauCeti.rank_fundamentalGroup_handlebody`, `TauCeti.nonempty_homeomorph_handlebody_iff`, `TauCeti.isEmpty_homeomorph_handlebody_of_ne`, `TauCeti.isEmpty_homeomorph_handlebody_zero_one`, `TauCeti.isEmpty_homeomorph_solidTorus_handlebody_two`: exact fundamental-group ranks and homeomorphism classification of standard handlebodies.
- `TauCeti.closure_interior_planarSurface`, `TauCeti.closure_interior_handlebody`: regular closedness of standard planar surfaces and handlebodies.
- `TauCeti.HeegaardSplitting.eq_genus_of_nonempty_homeomorph_left`, `TauCeti.HeegaardSplitting.eq_genus_of_nonempty_homeomorph_right`: intrinsic determination of the genus of a Heegaard splitting by either handlebody piece.
- `TauCeti.HeegaardSplitting.surface`, `TauCeti.HeegaardSplitting.surface_def`, `TauCeti.HeegaardSplitting.mem_surface_iff`, `TauCeti.HeegaardSplitting.surface_symm`, `TauCeti.HeegaardSplitting.surface_transHomeomorph`, `TauCeti.HeegaardSplitting.surface_eq_frontier_left`, `TauCeti.HeegaardSplitting.surface_eq_frontier_right`, `TauCeti.HeegaardSplitting.isClosed_surface`, `TauCeti.HeegaardSplitting.isCompact_left`, `TauCeti.HeegaardSplitting.isCompact_right`, `TauCeti.HeegaardSplitting.isCompact_surface`, `TauCeti.HeegaardSplitting.compactSpace`: the Heegaard surface and compactness of pieces, surface, and ambient space.
- `TauCeti.HeegaardSplitting.compl_interior_left`, `TauCeti.HeegaardSplitting.compl_interior_right`, `TauCeti.HeegaardSplitting.interior_left_eq_compl_right`, `TauCeti.HeegaardSplitting.interior_right_eq_compl_left`, `TauCeti.HeegaardSplitting.disjoint_interior_left_interior_right`, `TauCeti.HeegaardSplitting.left_diff_surface_eq_interior_left`, `TauCeti.HeegaardSplitting.right_diff_surface_eq_interior_right`: general point-set interior-complement duality for Heegaard splittings.
- `TauCeti.HeegaardSplitting.surfaceHomeomorphFrontierLeft`, `TauCeti.HeegaardSplitting.surfaceHomeomorphFrontierRight`, `TauCeti.HeegaardSplitting.nonempty_surface_homeomorph_frontier_handlebody`, `TauCeti.HeegaardSplitting.nonempty_surface`, `TauCeti.HeegaardSplitting.isPathConnected_surface`, `TauCeti.HeegaardSplitting.pathConnectedSpace`, `TauCeti.HeegaardSplitting.closure_interior_left`, `TauCeti.HeegaardSplitting.closure_interior_right`: 3-manifold boundary identification, path-connectedness, and regular closedness.
- `TauCeti.LensSpace.homeomorphSphereOne`, `TauCeti.LensSpace.heegaardGenus_one`, `TauCeti.LensSpace.rank_fundamentalGroup_one`, `TauCeti.LensSpace.heegaardGenus_eq_ite`, `TauCeti.LensSpace.rank_fundamentalGroup_eq_ite`, `TauCeti.LensSpace.heegaardGenus_eq_rank_fundamentalGroup`, `TauCeti.LensSpace.heegaardGenus_eq_zero_iff`, `TauCeti.LensSpace.heegaardGenus_eq_one_iff`: unconditional lens space Heegaard genus dichotomy and Waldhausen identity for all `m ≥ 1`.
- `TauCeti.finite_monoidHom_of_fg`, `TauCeti.card_monoidHom_le_pow_rank`, `TauCeti.card_monoidHom_fundamentalGroup_le_pow_heegaardGenus`, `TauCeti.le_heegaardGenus_of_surjective_pi_zmod`, `TauCeti.one_le_heegaardGenus_lensSpace_prime`: finite-quotient and elementary abelian `p`-rank lower bounds on Heegaard genus.

**Literature-linked results**

- *theorem, close match* — Topological classification of 3-dimensional handlebodies by free-group rank rk(π₁(V_g)) = g, frontier/interior duality of Heegaard surfaces, and fundamental-group rank / finite-quotient lower bounds on Heegaard genus. (8 declarations; Hempel 2004)
- *theorem, close match* — Identification L(1; ℓ₀, ℓ₁) ≅ₜ S³ and characterization of Heegaard genus zero among lens spaces. (3 declarations; Waldhausen 1968)
- *theorem, close match* — Exact Heegaard genus dichotomy (0 for m = 1, 1 for m ≥ 2) and rank-equals-genus identity g_H(L(m; ℓ₀, ℓ₁)) = rk(π₁) across all 3-dimensional lens spaces. (4 declarations; Bonahon & Otal 1983)

**Sources**: [Hempel 2004](https://doi.org/10.1090/chel/349), *3-Manifolds*; [Waldhausen 1968](https://doi.org/10.1016/0040-9383(68)90027-x), *Heegaard-Zerlegungen der 3-Sphäre*; [Bonahon & Otal 1983](https://doi.org/10.24033/asens.1455), *Scindements de Heegaard des espaces lenticulaires*; [Schultens 2014](https://doi.org/10.1090/gsm/151), *Introduction to 3-Manifolds*


### Index-One Punctured-Torus Stabilization: Core Data and Euler Normalization

`PaperLib.LowDimTopology.Heegaard.Stabilization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/Stabilization/Basic.lean) · 92 public theorems · 18 definitions · 789 lines

This module defines index-one punctured-torus stabilization on finite Heegaard intersection systems (`TauCeti.HeegaardIntersectionSystem`) and pointed Heegaard region incidence systems (`TauCeti.HeegaardRegionSystem`):

1. **Intersection-system stabilization (`HeegaardIntersectionSystem.stabilize`)**: adjoins a single transverse self-crossing `none : Option Point` on `(Fin.last n, Fin.last n)` while shifting the original curves via `Fin.castSucc`, constructs the explicit generator bijection `stabilizeGeneratorEquiv : (stabilize D).Generator ≃ D.Generator`, and identifies the stabilized generator `0`-chain `generatorChain_stabilizeGeneratorEquiv_symm`.
2. **Region-system stabilization and Euler normalization (`HeegaardRegionSystem.stabilize`, `stabilizeChi`)**: forms a connected sum with a punctured torus inside a chosen region `r₀`, updates region Euler characteristics via `stabilizeChi H χ r₀ := Function.update χ r₀ (χ r₀ - 1)`, and proves preservation of the closed-surface genus-`n` Euler normalization `∑ r, χ r - #(α ∩ β) = 2 - 2n`.

**Main declarations**

- `HeegaardIntersectionSystem.stabilize`, `HeegaardIntersectionSystem.stabilize_def`, `HeegaardIntersectionSystem.unstabilizePoint`, `HeegaardIntersectionSystem.unstabilizePerm`, `HeegaardIntersectionSystem.unstabilizeGenerator`, `HeegaardIntersectionSystem.stabilizeGenerator`, `HeegaardIntersectionSystem.stabilizeGeneratorEquiv`, `HeegaardIntersectionSystem.card_generator_stabilize`, `HeegaardIntersectionSystem.generatorChain_stabilizeGeneratorEquiv_symm`.
- `HeegaardRegionSystem.optionCongr_isCycleOn_stabilize`, `HeegaardRegionSystem.stabilize`, `HeegaardRegionSystem.stabilizeGeneratorEquiv`, `HeegaardRegionSystem.stabilizeChi`, `HeegaardRegionSystem.sum_stabilizeChi`, `HeegaardRegionSystem.sum_stabilizeChi_sub_card`, `HeegaardRegionSystem.sum_stabilizeChi_sub_card_eq_two_sub_two_mul`.

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Stabilization Invariance of Domains, Curve Homology, Maslov Index, and Niceness

`PaperLib.LowDimTopology.Heegaard.Stabilization.Domains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/Stabilization/Domains.lean) · 51 public theorems · 5 definitions · 663 lines

Building on `PaperLib.LowDimTopology.Heegaard.Stabilization.Basic`, this module proves exact combinatorial invariance of domains, periodic domains, curve homology, Lipshitz Maslov indices, admissibility, relative Maslov and Alexander gradings, and niceness under index-one punctured-torus stabilization. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Domains, periodic domains, weak admissibility, and curve homology**: boundary annihilation at the stabilized self-loop `none`, domain-connectivity equivalence `isDomainBetween_stabilize_iff`, strict equality of `periodicDomains` and `WeaklyAdmissible`, and the additive isomorphism `stabilizeCurveHomologyEquiv : (stabilize H r₀).CurveHomology ≃+ H.CurveHomology` intertwining the Ozsváth–Szabó class `epsilon`.
2. **Universal Maslov index invariance, admissibility, relative gradings, and niceness**: point measure shift `+ D r₀`, corner count shift `+ 4` at `r₀`, Euler measure shift `-2 * D r₀`, universal Lipshitz Maslov identity `maslovIndex_stabilize` for all integral domains `D : Region → ℤ`, invariance of `WeaklyAdmissibleAt`, `StronglyAdmissible`, `periodicMaslovIndices`, `relativeGrading`, `periodicAlexanderValues`, and `relativeAlexanderGrading`, basepoint-region niceness equivalence `isNice_stabilize_iff`, and a negative witness on `circleTimesSphere 0` showing that stabilizing in a non-basepoint bigon breaks `IsNice`.

**Main definitions**

- `PaperLib.HeegaardRegionSystem.unstabilizeArcChain`, `PaperLib.HeegaardRegionSystem.stabilizeArcChain`, `PaperLib.HeegaardRegionSystem.unstabilizeArcCyclesHom`, `PaperLib.HeegaardRegionSystem.stabilizeArcCyclesHom`, `PaperLib.HeegaardRegionSystem.stabilizeCurveHomologyEquiv`: restriction and zero-extension maps on arc `1`-chains and `1`-cycles, inducing the curve-homology isomorphism under stabilization.

**Main results**

- `PaperLib.HeegaardRegionSystem.isDomainBetween_stabilize_iff`, `PaperLib.HeegaardRegionSystem.periodicDomains_stabilize`, `PaperLib.HeegaardRegionSystem.weaklyAdmissible_stabilize_iff`, `PaperLib.HeegaardRegionSystem.stabilizeCurveHomologyEquiv_epsilon_symm`, `PaperLib.HeegaardRegionSystem.stabilizeCurveHomologyEquiv_epsilon`: invariance of connecting domains, periodic domains, weak admissibility, and Ozsváth–Szabó `epsilon` classes.
- `PaperLib.HeegaardRegionSystem.pointMeasure_stabilize_none`, `PaperLib.HeegaardRegionSystem.pointMeasure_stabilize_some`, `PaperLib.HeegaardRegionSystem.generatorPointMeasure_stabilize`, `PaperLib.HeegaardRegionSystem.cornerCount_stabilize_self`, `PaperLib.HeegaardRegionSystem.cornerCount_stabilize_of_ne`, `PaperLib.HeegaardRegionSystem.eulerMeasure_stabilize`, `PaperLib.HeegaardRegionSystem.maslovIndex_stabilize`: point-measure, corner-count, and Euler-measure shifts yielding universal invariance of Lipshitz's Maslov index.
- `PaperLib.HeegaardRegionSystem.weaklyAdmissibleAt_stabilize_iff`, `PaperLib.HeegaardRegionSystem.stronglyAdmissible_stabilize_iff`, `PaperLib.HeegaardRegionSystem.periodicMaslovIndices_stabilize`, `PaperLib.HeegaardRegionSystem.coe_relativeGrading_stabilize`, `PaperLib.HeegaardRegionSystem.relativeGrading_stabilize`, `PaperLib.HeegaardRegionSystem.periodicAlexanderValues_stabilize`, `PaperLib.HeegaardRegionSystem.coe_relativeAlexanderGrading_stabilize`, `PaperLib.HeegaardRegionSystem.relativeAlexanderGrading_stabilize`, `PaperLib.HeegaardRegionSystem.isNice_stabilize_iff`, `PaperLib.HeegaardRegionSystem.isNice_circleTimesSphere_zero_and_not_isNice_stabilize_one`: invariance of admissibility, relative Maslov/Alexander gradings, and basepoint-region niceness, with non-basepoint bigon counterexample on `circleTimesSphere 0`.

**Literature-linked results**

- *theorem, close match* — Exact preservation of connecting domains, periodic domains, weak/strong admissibility, and H₁ curve homology (intertwining ε) under index-one punctured-torus stabilization. (7 declarations; Ozsváth & Szabó 2004)
- *theorem, close match* — Cancellation between the Euler-measure shift -2D(r₀) and the two generator point-measure shifts +D(r₀) + D(r₀), yielding universal invariance of Lipshitz's Maslov index under stabilization. (5 declarations; Lipshitz 2006)
- *theorem, close match* — Stabilizing inside a basepoint region preserves niceness, whereas stabilizing inside a non-basepoint bigon adds 4 corners and destroys niceness. (2 declarations; Sarkar & Wang 2010)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Lipshitz 2006](https://doi.org/10.2140/gt.2006.10.955), *A cylindrical reformulation of Heegaard Floer homology*; [Sarkar & Wang 2010](https://doi.org/10.4007/annals.2010.171.1213), *An algorithm for computing some Heegaard Floer homologies*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Chain Complex Isomorphism, Hat Homology Invariance, and Iterated Stabilization

`PaperLib.LowDimTopology.Heegaard.Stabilization.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/Stabilization/Homology.lean) · 30 public theorems · 8 definitions · 698 lines

Building on `PaperLib.LowDimTopology.Heegaard.Stabilization.Basic` and `PaperLib.KnotTheory.FloerHomology.HeegaardAlexander`, this module establishes chain-level and homology-level invariance of combinatorial hat Heegaard Floer homology under index-one and `k`-fold iterated punctured-torus stabilization:

1. **Chain complex isomorphism (`stabilizeChainLinearEquiv`)**: induces a canonical `ZMod 2`-linear isomorphism on generator chain modules via `Finsupp.domLCongr (H.stabilizeGeneratorEquiv r₀)`.
2. **Hat homology invariance (`stabilizeHatHomologyLinearEquiv`)**: proves strict equality of `hatDomains` and `hatCoefficient`, chain-map intertwining with `hatDifferential`, linear isomorphisms on `hatCycles` and `hatHomology`, dimension preservation `finrank_hatHomology_stabilize`, and preservation of vanishing and square-zero differentials.
3. **Iterated `k`-fold stabilization and high-genus witnesses (`stabilizeIter`, `stabilizeChiIter`, `stabilizeIterHatHomologyLinearEquiv`)**: iterates stabilization `k` times along any region sequence `r : Fin k → Region` and constructs arbitrary-genus `(1 + k)` witnesses on `circleTimesSphere 0`, `lensSpace`, and singly pointed `trefoil`.

**Main definitions**

- `PaperLib.HeegaardRegionSystem.Homology.stabilizeChainLinearEquiv`: canonical `ZMod 2`-linear chain isomorphism induced by `stabilizeGeneratorEquiv`.
- `PaperLib.HeegaardRegionSystem.Homology.stabilizeHatCyclesLinearEquiv`: induced `ZMod 2`-linear isomorphism on hat cycles.
- `PaperLib.HeegaardRegionSystem.Homology.stabilizeHatHomologyLinearEquiv`: induced `ZMod 2`-linear isomorphism on hat Heegaard Floer homology.
- `PaperLib.HeegaardRegionSystem.Homology.IteratedOption`, `PaperLib.HeegaardRegionSystem.Homology.instFintypeIteratedOption`, `PaperLib.HeegaardRegionSystem.Homology.stabilizeIter`, `PaperLib.HeegaardRegionSystem.Homology.stabilizeChiIter`, `PaperLib.HeegaardRegionSystem.Homology.stabilizeIterGeneratorEquiv`, `PaperLib.HeegaardRegionSystem.Homology.stabilizeIterHatHomologyLinearEquiv`: `k`-fold iterated stabilization data, generator bijection, and hat homology isomorphism.

**Main results**

- `PaperLib.HeegaardRegionSystem.Homology.isDomainBetween_stabilize_iff`, `PaperLib.HeegaardRegionSystem.Homology.weaklyAdmissible_stabilize_iff`, `PaperLib.HeegaardRegionSystem.Homology.cornerCount_stabilize_eq`, `PaperLib.HeegaardRegionSystem.Homology.maslovIndex_stabilize`, `PaperLib.HeegaardRegionSystem.Homology.isNice_stabilize_iff`: single-step stabilization invariance of connecting domains, weak admissibility, corner counts, Maslov index, and niceness.
- `PaperLib.HeegaardRegionSystem.Homology.hatDomains_stabilize`, `PaperLib.HeegaardRegionSystem.Homology.hatCoefficient_stabilize`, `PaperLib.HeegaardRegionSystem.Homology.stabilizeChainLinearEquiv_comp_hatDifferential`, `PaperLib.HeegaardRegionSystem.Homology.stabilizeChainLinearEquiv_hatDifferential`, `PaperLib.HeegaardRegionSystem.Homology.finrank_hatHomology_stabilize`, `PaperLib.HeegaardRegionSystem.Homology.hatDifferential_stabilize_eq_zero_iff`, `PaperLib.HeegaardRegionSystem.Homology.hatDifferential_stabilize_comp_self_eq_zero_iff`: chain-map intertwining, hat homology invariance, and vanishing/square-zero equivalences.
- `PaperLib.HeegaardRegionSystem.Homology.weaklyAdmissible_stabilizeIter_iff`, `PaperLib.HeegaardRegionSystem.Homology.isNice_stabilizeIter_iff`, `PaperLib.HeegaardRegionSystem.Homology.finrank_hatHomology_stabilizeIter`: iterated stabilization invariance for weak admissibility, niceness, and hat homology dimension.
- `isNice_and_finrank_hatHomology_circleTimesSphere_stabilizeIter`, `finrank_hatHomology_lensSpace_stabilizeIter`, and `hatDifferential_ne_zero_and_finrank_trefoil_unit_torus_stabilizeIter` (in `PaperLib.HeegaardRegionSystem.Homology`): arbitrary-genus `(1 + k)` witnesses on `circleTimesSphere 0`, `lensSpace`, and singly pointed `trefoil`.

**Literature-linked results**

- *theorem, close match* — Canonical F₂-linear chain complex and hat homology isomorphisms under single and k-fold iterated index-one punctured-torus stabilization. (9 declarations; Ozsváth & Szabó 2004)
- *theorem, close match* — Iterated basepoint-region stabilization of nice Heegaard diagrams preserving combinatorial HF̂ across arbitrary genus. (4 declarations; Sarkar & Wang 2010)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Sarkar & Wang 2010](https://doi.org/10.4007/annals.2010.171.1213), *An algorithm for computing some Heegaard Floer homologies*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Structural Equivalences (`congr`) of Pointed Heegaard Diagrams

`PaperLib.LowDimTopology.Heegaard.Symmetry.Congr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/Symmetry/Congr.lean) · 56 public theorems · 8 definitions · 856 lines

This module develops structural equivalences (`congr`) for finite pointed Heegaard intersection and region incidence systems (`TauCeti.HeegaardIntersectionSystem` and `TauCeti.HeegaardRegionSystem`), proved unconditionally under standard Lean axioms. Relabelling the `α`- and `β`-curve indices independently, together with intersection points, complementary regions, and basepoints along bijections, induces canonical bijections on generators (`PaperLib.HeegaardIntersectionSystem.congrGeneratorEquiv`), additive isomorphisms on periodic domains (`PaperLib.HeegaardRegionSystem.periodicDomainsCongrEquiv`), invariance of domains, weak admissibility, corner counts, point measures, Euler measures, combinatorial Maslov indices, niceness, `hatCoefficient`s, and square-zero differentials (`PaperLib.HeegaardRegionSystem.hatDifferential_congr_comp_self_eq_zero_iff`), and a chain isomorphism `PaperLib.HeegaardRegionSystem.congrChainLinearEquiv` intertwining `hatDifferential` and descending to `PaperLib.HeegaardRegionSystem.congrHatHomologyLinearEquiv` on `hatHomology`.

**Main definitions**

- `PaperLib.HeegaardIntersectionSystem.congr`, `PaperLib.HeegaardIntersectionSystem.congrGeneratorEquiv`: structural equivalence on finite Heegaard intersection systems and their generators.
- `PaperLib.HeegaardRegionSystem.congr`, `PaperLib.HeegaardRegionSystem.congrGeneratorEquiv`, `PaperLib.HeegaardRegionSystem.periodicDomainsCongrEquiv`, `PaperLib.HeegaardRegionSystem.congrChainLinearEquiv`, `PaperLib.HeegaardRegionSystem.congrHatCyclesLinearEquiv`, `PaperLib.HeegaardRegionSystem.congrHatHomologyLinearEquiv`: structural equivalence on pointed Heegaard region systems and induced periodic-domain, chain, cycle, and homology isomorphisms.

**Main results**

- `PaperLib.HeegaardIntersectionSystem.congr_refl`, `PaperLib.HeegaardIntersectionSystem.congr_trans`, `PaperLib.HeegaardIntersectionSystem.generatorChain_congrGeneratorEquiv`: functoriality of intersection-system transport and preservation of generator `0`-chains.
- `PaperLib.HeegaardRegionSystem.congr_refl`, `PaperLib.HeegaardRegionSystem.congr_trans`, `PaperLib.HeegaardRegionSystem.isDomainBetween_congr_iff`, `PaperLib.HeegaardRegionSystem.weaklyAdmissible_congr_iff`, `PaperLib.HeegaardRegionSystem.maslovIndex_congr`, `PaperLib.HeegaardRegionSystem.isNice_congr_iff`, `PaperLib.HeegaardRegionSystem.hatDomains_congr`, `PaperLib.HeegaardRegionSystem.hatCoefficient_congr`, `PaperLib.HeegaardRegionSystem.hatDifferential_comp_congrChainLinearEquiv`, `PaperLib.HeegaardRegionSystem.hatDifferential_congr_comp_self_eq_zero_iff`: transport of connecting domains, weak admissibility, Maslov indices, niceness, hat coefficients, and the square-zero differential condition.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Curve-Swap Dual `(Σ, β, α, z)` of Pointed Heegaard Diagrams

`PaperLib.LowDimTopology.Heegaard.Symmetry.Swap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/Symmetry/Swap.lean) · 42 public theorems · 5 definitions · 408 lines

This module develops curve-swap duality (`swap`) for finite pointed Heegaard intersection and region incidence systems (`TauCeti.HeegaardIntersectionSystem` and `TauCeti.HeegaardRegionSystem`). Exchanging the oriented `α`- and `β`-curve progressions together with their left and right region incidences yields a strict involution `H.swap.swap = H` and an explicit generator bijection `TauCeti.HeegaardIntersectionSystem.swapGeneratorEquiv` preserving `generatorChain`. Domains in `H.swap` reverse direction (`H.swap.IsDomainBetween x y D ↔ H.IsDomainBetween (H.swapGeneratorEquiv y) (H.swapGeneratorEquiv x) D`), while periodic domains, weak admissibility, point measures, corner counts, Euler measures, combinatorial Maslov indices (up to generator order), niceness, `WeaklyAdmissibleAt`, and `StronglyAdmissible` are preserved.

**Main declarations**

- `TauCeti.HeegaardIntersectionSystem.swap`, `TauCeti.HeegaardIntersectionSystem.swapGeneratorEquiv`: curve-swap duality on finite Heegaard intersection systems and their generators.
- `TauCeti.HeegaardRegionSystem.swap`, `TauCeti.HeegaardRegionSystem.swapGeneratorEquiv`, `TauCeti.HeegaardRegionSystem.swapChainLinearEquiv`: curve-swap dual `(Σ, β, α, z)` on pointed Heegaard region systems and the induced generator chain linear equivalence.
- `TauCeti.HeegaardRegionSystem.isDomainBetween_swap_iff`, `TauCeti.HeegaardRegionSystem.periodicDomains_swap`, `TauCeti.HeegaardRegionSystem.weaklyAdmissible_swap_iff`, `TauCeti.HeegaardRegionSystem.pointMeasure_swap`, `TauCeti.HeegaardRegionSystem.generatorPointMeasure_swap`, `TauCeti.HeegaardRegionSystem.cornerCount_swap`, `TauCeti.HeegaardRegionSystem.isNice_swap_iff`, `TauCeti.HeegaardRegionSystem.eulerMeasure_swap`, `TauCeti.HeegaardRegionSystem.maslovIndex_swap`, `TauCeti.HeegaardRegionSystem.weaklyAdmissibleAt_swap_iff`, `TauCeti.HeegaardRegionSystem.stronglyAdmissible_swap_iff`: domain reversal, Maslov, niceness, and admissibility symmetries under curve-swap duality.

**Literature-linked results**

- *theorem, close match* — Curve-swap dual (Σ, β, α, z) reversing ambient 3-manifold orientation (-Y), reversing domain endpoints while preserving periodic domains and weak/strong admissibility. (9 declarations; Ozsváth & Szabó 2004)
- *theorem, close match* — Invariance of point measures, Euler measure, and Lipshitz's combinatorial Maslov index (with swapped endpoints) under exchanging α and β curves. (3 declarations; Lipshitz 2006)
- *theorem, close match* — Curve-swap duality preserves region corner counts and therefore preserves niceness. (1 declaration; Sarkar & Wang 2010)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*; [Lipshitz 2006](https://doi.org/10.2140/gt.2006.10.955), *A cylindrical reformulation of Heegaard Floer homology*; [Sarkar & Wang 2010](https://doi.org/10.4007/annals.2010.171.1213), *An algorithm for computing some Heegaard Floer homologies*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Transpose Duality of the Combinatorial Hat Differential and Homology

`PaperLib.LowDimTopology.Heegaard.Symmetry.Transpose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/Symmetry/Transpose.lean) · 21 public theorems · 4 definitions · 463 lines

This module establishes transpose duality for the combinatorial hat differential under curve-swap duality `H.swap` (`PaperLib.LowDimTopology.Heegaard.Symmetry.Swap`):

1. **Generator chain pairing**: equips `H.Generator →₀ ZMod 2` with the canonical symmetric nondegenerate `ZMod 2`-bilinear pairing `PaperLib.HeegaardRegionSystem.chainPairing` and the resulting dual isomorphism `PaperLib.HeegaardRegionSystem.chainDualEquiv`.
2. **Transpose duality and homology duality**: reversing domain endpoints under `H.swap` transposes `hatDomains` and `hatCoefficient`. With respect to `chainPairing`, `H.swap.hatDifferential` is the adjoint / `Module.Dual.transpose` of `H.hatDifferential`, yielding square-zero invariance (`hatDifferential_swap_comp_self_eq_zero_iff`), boundary rank equality (`finrank_hatBoundaries_swap`), the canonical choice-free dual homology isomorphism `swapHatHomologyDualLinearEquiv : H.swap.hatHomology χ ≃ₗ[ZMod 2] Module.Dual (ZMod 2) (H.hatHomology χ)`, and hat homology dimension equality `finrank_hatHomology_swap`.
3. **Worked example on the trefoil diagram**: on the singly pointed trefoil diagram `trefoil (fun _ : Unit ↦ 1)` with square-zero region Euler assignment `![-1, 1, 1]`, `hatCoefficient` is asymmetric while `finrank_hatHomology_swap` holds with `finrank = 1`.

**Main definitions**

- `PaperLib.HeegaardRegionSystem.chainPairing`, `PaperLib.HeegaardRegionSystem.chainDualEquiv`: canonical symmetric nondegenerate `ZMod 2`-bilinear generator chain pairing and induced dual space isomorphism.
- `PaperLib.HeegaardRegionSystem.swapHatHomologyDualLinearEquiv`, `PaperLib.HeegaardRegionSystem.swapHatHomologyLinearEquiv`: canonical pairing-induced dual homology isomorphism and `ZMod 2`-linear homology equivalence under curve-swap duality.

**Main results**

- `PaperLib.HeegaardRegionSystem.chainPairing_comm`, `PaperLib.HeegaardRegionSystem.chainPairing_nondegenerate`: symmetry and nondegeneracy of the canonical generator chain pairing.
- `PaperLib.HeegaardRegionSystem.hatDomains_swap`, `PaperLib.HeegaardRegionSystem.hatCoefficient_swap`, `PaperLib.HeegaardRegionSystem.hatCoefficient_swap_symm`: reversal of counted hat domains and matrix transposition of hat coefficients under `H.swap`.
- `PaperLib.HeegaardRegionSystem.chainPairing_swapChainLinearEquiv_hatDifferential_swap`, `PaperLib.HeegaardRegionSystem.hatDifferential_swap_eq_transpose`, `PaperLib.HeegaardRegionSystem.transpose_hatDifferential_eq`, `PaperLib.HeegaardRegionSystem.hatDifferential_swap_comp_self_eq_zero_iff`, `PaperLib.HeegaardRegionSystem.finrank_hatBoundaries_swap`: adjointness of `H.swap.hatDifferential` with `H.hatDifferential`, square-zero invariance, and boundary rank equality.
- `PaperLib.HeegaardRegionSystem.finrank_hatHomology_swap`: Poincaré / curve-swap dimension equality for combinatorial hat Heegaard Floer homology.
- `PaperLib.HeegaardRegionSystem.hatCoefficient_trefoil_unit_torus_asymmetric`, `PaperLib.HeegaardRegionSystem.hatCoefficient_swap_trefoil_unit_torus_two_zero`, `PaperLib.HeegaardRegionSystem.finrank_hatHomology_swap_trefoil_unit_torus`, `PaperLib.HeegaardRegionSystem.nontrivial_hatHomology_swap_trefoil_unit_torus`: asymmetry of `hatCoefficient` and nontriviality of the swapped hat homology on the singly pointed trefoil diagram `trefoil (fun _ : Unit ↦ 1)`.

**Literature-linked results**

- *theorem, close match* — Matrix transposition of ∂̂ under curve-swap duality (Σ, β, α, z) representing -Y, inducing the canonical choice-free cohomology/dual isomorphism HF̂(H.swap) ≅ (HF̂(H))* and Poincaré dimension equality over F₂. (9 declarations; Ozsváth & Szabó 2004)
- *theorem, related* — Combinatorial Maslov-1 domain reversal on nice diagrams and concrete non-symmetric differential witness on the singly pointed trefoil diagram. (2 declarations; Sarkar & Wang 2010)

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*; [Sarkar & Wang 2010](https://doi.org/10.4007/annals.2010.171.1213), *An algorithm for computing some Heegaard Floer homologies*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Corner Point Measures, Corner Counts, and Combinatorial Euler Measure

`PaperLib.LowDimTopology.Heegaard.TriangleMap.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/TriangleMap/Basic.lean) · 72 public theorems · 22 definitions · 691 lines

This module develops the linear combinatorial invariants on a pointed Heegaard triple region system `T : TauCeti.HeegaardTripleRegionSystem n PointAB PointBC PointAC Region Basepoint`:

1. **Corner neighborhoods and point measures**: four-corner neighborhoods (`cornerRegionAB`, `cornerRegionBC`, `cornerRegionAC`), four-corner point measures (`pointMeasureAB`, `pointMeasureBC`, `pointMeasureAC`) with curve-switching identities (`pointMeasureAB_apply_beta`, `pointMeasureBC_apply_gamma`, `pointMeasureAC_apply_gamma`), `1 / 4`-integrality, and generator point measures (`generatorPointMeasureAB`, `generatorPointMeasureBC`, `generatorPointMeasureAC`) with pairing formulas against `generatorChain`.
2. **Corner counts and Euler measure**: region corner counts `tripleCornerCount` and the combinatorial Euler measure `tripleEulerMeasure χ`, together with its decomposition into `∑ r, χ r * D r` minus the sum of all crossing point measures, evaluation on the constant domain `1`, and `1 / 4`-integrality.

**Main declarations**

- In `HeegaardTripleRegionSystem`:
- `cornerRegionAB`, `cornerRegionBC`, `cornerRegionAC`.
- `pointMeasureAB`, `pointMeasureBC`, `pointMeasureAC`, `pointMeasureAB_apply_beta`, `pointMeasureBC_apply_gamma`, `pointMeasureAC_apply_gamma`.
- `generatorPointMeasureAB`, `generatorPointMeasureBC`, `generatorPointMeasureAC`.
- `tripleCornerCount`, `tripleEulerMeasure`, `tripleEulerMeasure_eq_sub_sum_pointMeasure`, `tripleEulerMeasure_one`.

**Sources**: [Sarkar 2011](https://doi.org/10.4310/jsg.2011.v9.n2.a5), *Maslov index formulas for Whitney $n$-gons*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Lipshitz 2006](https://doi.org/10.2140/gt.2006.10.955), *A cylindrical reformulation of Heegaard Floer homology*


### Combinatorial Hat Triangle Map and Genus-One Torus Triple Witnesses

`PaperLib.LowDimTopology.Heegaard.TriangleMap.HatMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/TriangleMap/HatMap.lean) · 59 public theorems · 6 definitions · 759 lines

This module defines the combinatorial holomorphic triangle domains and bilinear hat triangle map over `ZMod 2` on a pointed Heegaard triple region system `T : TauCeti.HeegaardTripleRegionSystem n PointAB PointBC PointAC Region Basepoint`, and instantiates them on the genus-one torus Heegaard triple `torusTriple`:

1. **Combinatorial holomorphic triangle domains and bilinear hat triangle map**: counted triangle domains `hatTriangleDomains`, finiteness under `WeaklyAdmissible` when `triplyPeriodicDomains ≤ doublyPeriodicDomains`, subsingleton and unconditional finiteness when `triplyPeriodicDomains = ⊥`, `hatTriangleCoefficient`, and `hatTriangleMap`.
2. **Explicit genus-one torus Heegaard triple witnesses (`torusTriple`)**: the three-region torus triple `(T², α, β, γ, b)` representing `\overline{\mathbb{CP}^2} \setminus \bigsqcup_3 B^4` for `b : B → Fin 3`, `doublyPeriodicDomains = ⊥` and `WeaklyAdmissible` for `[Nonempty B]`, closed Maslov formula `2 * D 0 + (1 - (D 1 - D 2) ^ 2) / 4`, and explicit evaluations on doubly pointed `![0, 1]` and singly pointed `const Unit 0` and `const Unit 1`.

**Main definitions**

- `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleDomains`: nonnegative triangle domains with basepoint multiplicities zero and Sarkar Maslov index zero.
- `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleCoefficient`: modulo-two count of `hatTriangleDomains`.
- `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleMap`: `ZMod 2`-bilinear hat triangle map on free generator modules.
- `PaperLib.HeegaardTripleRegionSystem.HatMap.unitIntersectionSystem`, `PaperLib.HeegaardTripleRegionSystem.HatMap.unitGenerator`, `PaperLib.HeegaardTripleRegionSystem.HatMap.torusTriple`: single-crossing intersection system and genus-one torus Heegaard triple parameterized by `b : B → Fin 3`.

**Main results**

- `PaperLib.HeegaardTripleRegionSystem.HatMap.WeaklyAdmissible` finiteness (`finite_hatTriangleDomains_of_triplyPeriodicDomains_le`), `subsingleton_hatTriangleDomains_of_triplyPeriodicDomains_eq_bot`, `finite_hatTriangleDomains_of_triplyPeriodicDomains_eq_bot`, and `hatTriangleCoefficient_eq_one_iff_of_triplyPeriodicDomains_eq_bot`: finiteness, uniqueness, and odd-count criterion for counted triangle domains.
- `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleMap_single_single_apply`, `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleMap_apply_apply`, `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleMap_eq_zero_iff`: matrix-coefficient characterizations of `hatTriangleMap`.
- `PaperLib.HeegaardTripleRegionSystem.HatMap.triangleMaslovIndex_torusTriple_one`, `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleDomains_torusTriple_zero_one`, `PaperLib.HeegaardTripleRegionSystem.HatMap.bijective_hatTriangleMap_torusTriple_zero_one`, `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleDomains_torusTriple_zero`, `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleMap_torusTriple_zero`, `PaperLib.HeegaardTripleRegionSystem.HatMap.triplyPeriodicDomains_torusTriple_one`, `triplyPeriodicDomains_torusTriple_one_ne_doublyPeriodicDomains`, `PaperLib.HeegaardTripleRegionSystem.HatMap.triangleMaslovIndex_torusTriple_one_family`, `PaperLib.HeegaardTripleRegionSystem.HatMap.hatTriangleDomains_torusTriple_one`: explicit combinatorial evaluations and blowup quadratic Maslov formula on `torusTriple`.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Boundary-Intersection Pairings and Sarkar's Triangle Maslov Index

`PaperLib.LowDimTopology.Heegaard.TriangleMap.Maslov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Heegaard/TriangleMap/Maslov.lean) · 70 public theorems · 10 definitions · 974 lines

This module develops boundary-intersection quadratic forms and Sarkar's combinatorial Maslov index for Whitney triangles on a pointed Heegaard triple region system `T : TauCeti.HeegaardTripleRegionSystem n PointAB PointBC PointAC Region Basepoint`:

1. **Corner-averaged boundary pairings**: `boundaryPairingAB`, `boundaryPairingBC`, and `boundaryPairingCA`, sign-reversal under crossing compatibility (`boundaryPairingAB_eq_neg_beta`, `boundaryPairingBC_eq_neg_gamma`, `boundaryPairingCA_eq_neg_alpha`), invariance under negation and adding `1`, and `1 / 4`-integrality.
2. **Cyclic summation-by-parts identities**: on any `IsTriangleDomain x y w D`, the differences `boundaryPairingAB D - boundaryPairingCA D`, `boundaryPairingBC D - boundaryPairingAB D`, and `boundaryPairingCA D - boundaryPairingBC D` equal the corresponding generator point-measure differences.
3. **Sarkar's `ℤ/3ℤ`-symmetric triangle Maslov index**: `triangleMaslovIndex`, whole-surface shift `+ 2`, all three single-corner formulas (`triangleMaslovIndex_eq_ca`, `triangleMaslovIndex_eq_ab`, `triangleMaslovIndex_eq_bc`), `1 / 4`-integrality on triangle domains, and disk-triangle juxtaposition additivity along `(Σ, α, β)`, `(Σ, β, γ)`, and `(Σ, α, γ)`.

**Main declarations**

- In `HeegaardTripleRegionSystem`:
- `boundaryPairingAB`, `boundaryPairingBC`, `boundaryPairingCA`, `boundaryPairingAB_eq_neg_beta`, `boundaryPairingBC_eq_neg_gamma`, `boundaryPairingCA_eq_neg_alpha`.
- `IsTriangleDomain.boundaryPairingAB_sub_boundaryPairingCA`, `IsTriangleDomain.boundaryPairingBC_sub_boundaryPairingAB`, `IsTriangleDomain.boundaryPairingCA_sub_boundaryPairingBC`.
- `triangleMaslovIndex`, `triangleMaslovIndex_add_one`, `triangleMaslovIndex_add_one_eq_add_two`, `IsTriangleDomain.triangleMaslovIndex_eq_ca`, `IsTriangleDomain.triangleMaslovIndex_eq_ab`, `IsTriangleDomain.triangleMaslovIndex_eq_bc`, `IsTriangleDomain.triangleMaslovIndex_mem_zmultiples_inv_four`.
- `IsAlphaBetaDomainBetween.triangleMaslovIndex_add`, `IsBetaGammaDomainBetween.triangleMaslovIndex_add`, `IsTriangleDomain.triangleMaslovIndex_add_isAlphaGammaDomainBetween`.

**Literature-linked results**

- *theorem, exact match* — Sarkar's Z/3Z-symmetric combinatorial Maslov index formula for Whitney triangles on Heegaard triple diagrams, equivalence of the three single-corner boundary-pairing formulas via summation by parts, +2 shift under adding [Σ], and disk–triangle juxtaposition additivity. (14 declarations; Sarkar 2011)

**Sources**: [Sarkar 2011](https://doi.org/10.4310/jsg.2011.v9.n2.a5), *Maslov index formulas for Whitney $n$-gons*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*


