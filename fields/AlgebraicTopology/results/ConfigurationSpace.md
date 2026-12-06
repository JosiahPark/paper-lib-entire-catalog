# Configuration Space

Area `PaperLib.AlgebraicTopology.ConfigurationSpace` of DeepMind's PaperLib: 17 modules, 811 public theorems, 330 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BottGaugeTorusGradedInterop/TorusSplittingBridge` | 46 | Bott Gauge-Torus Unipotency, Zero-Twist Splitting, and Hirzebruch Parity Classification |
| `CohenBraidBridge` | 6 | Singular Cohomology Cup-Product, Point-Augmentation, and Square-Zero Wedge Lemmas |
| `CohenBraidCohomology` | 34 | Infinite Configuration Contractibility and Cohen's Prime Configuration Cohomology |
| `ConfigThomChains` | 1 | Equivariant Relative Eilenberg–Zilber and the Thom Isomorphism for Labeled Configurations |
| `ConfigThomFiber` | 2 | Good-Pair Homology and Equivariant Fiber Local Homology for Labeled Configurations |
| `ConfigThomModel` | 10 | Balanced-Product Model for Labeled Configuration Subquotients |
| `FatDiagonal` | 62 | Pairwise Diagonals, the Fat Diagonal, and Metric Collision Clearance |
| `GrassmannianClassifying` | 16 | Infinite Grassmannian Tautological Bundles and Veronese Classifying Maps |
| `KontsevichGraph` | 27 | Kontsevich Admissible Graphs and Upper Half-Plane Configuration Spaces |
| `LabeledConfigModel` | 11 | Labeled Configuration Spaces and Canonical BCT Product-Weight Filtration |
| `MoebiusStructure` | 193 | Orbit Configuration Spaces, Admissible Product Configurations, and Ptolemaean Möbius Structures |
| `Multiplicity` | 77 | Multiplicity-Bounded Configuration Spaces and Centroid Safe Distance |
| `OrbitCovering` | 74 | Orbit Configuration Spaces, Wreath-Product Coverings, and Equivariant Deck Lifts |
| `PointMotion` | 42 | Compactly Supported Normed Cutoff Translations and Ambient Point Motions on Manifolds |
| `SubdivOrientedChainInterop/SubdivisionBoundaryBridge` | 74 | Order-Free Barycentric Subdivision on Oriented Simplicial Chains |
| `TwistedCubicalInterop/TwistedKanHomotopy` | 71 | Local Coefficient Cubical Chain and Kan Homotopy Bridge |
| `Unordered` | 65 | Coordinate-Free Unordered Configuration Spaces and Symmetric-Group Coverings |

### Bott Gauge-Torus Unipotency, Zero-Twist Splitting, and Hirzebruch Parity Classification

`PaperLib.AlgebraicTopology.ConfigurationSpace.BottGaugeTorusGradedInterop.TorusSplittingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/BottGaugeTorusGradedInterop/TorusSplittingBridge.lean) · 46 public theorems · 17 definitions · 1,358 lines

This module bridges the gauge-torus quotient geometry of `GeneralizedBottManifold` (`PaperLib.AlgebraicTopology.ToricTopology.BottTower.Manifold`) with the graded Borel–Hirzebruch cohomology ring `GeneralizedBottTower.BottCohomologyRing` (`PaperLib.AlgebraicTopology.ToricTopology.BottTower.Cohomology`) under standard Lean axioms.

**Main declarations**

- `AlgebraicTopology.BottTowerFibrationInterop.effGaugeWeight`, `AlgebraicTopology.BottTowerFibrationInterop.effExponentUpperMatrix`, `AlgebraicTopology.BottTowerFibrationInterop.effExponent_upperTriangular_unipotent_simp`, `AlgebraicTopology.BottTowerFibrationInterop.effGaugeTorusHom`, `AlgebraicTopology.BottTowerFibrationInterop.effGaugeTorusEquiv`: effective gauge weights, unipotent upper-triangular determinant identity, and continuous gauge-torus automorphisms.
- `AlgebraicTopology.BottTowerFibrationInterop.zeroTwist_orbitRel_iff`, `AlgebraicTopology.BottTowerFibrationInterop.zeroTwistBottWeakEquivariantDiffeomorph`, `AlgebraicTopology.BottTowerFibrationInterop.zeroTwistBottTower_prodSphere_isGradedRingEquiv`, `zeroTwistBottTower_prodSphere_isGradedRingEquiv_of_effExponent`: zero-twist geometric and graded cohomology ring splitting.
- `AlgebraicTopology.BottTowerFibrationInterop.hirzebruchTower`, `AlgebraicTopology.BottTowerFibrationInterop.hirzebruchShiftAlgEquiv`, `AlgebraicTopology.BottTowerFibrationInterop.hirzebruchRatTrivialAlgEquiv`, `AlgebraicTopology.BottTowerFibrationInterop.modTwo_of_hirzebruchRingEquiv`, `AlgebraicTopology.BottTowerFibrationInterop.hirzebruchTwoStage_parityCohomology_iso_iff`, `AlgebraicTopology.BottTowerFibrationInterop.isZTrivial_hirzebruchTower_iff`: Hirzebruch two-stage Bott tower cohomology and parity classification.
- `AlgebraicTopology.BottTowerFibrationInterop.hirzebruchSurface_bottStageTwo_witness`: concrete non-vacuity and sharpness witness separating $F_0$, $F_1$, and $F_2$.

**Sources**: [Choi, Masuda & Suh 2008](https://arxiv.org/abs/0803.2749), *Quasitoric manifolds over a product of simplices*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Grossberg & Karshon 1994](https://doi.org/10.1215/s0012-7094-94-07602-3), *Bott towers, complete integrability, and the extended character of representations*; [Civan & Ray 2005](https://doi.org/10.1007/s10977-005-1551-x), *Homotopy Decompositions and K-Theory of Bott Towers*


### Singular Cohomology Cup-Product, Point-Augmentation, and Square-Zero Wedge Lemmas

`PaperLib.AlgebraicTopology.ConfigurationSpace.CohenBraidBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/CohenBraidBridge.lean) · 6 public theorems · 2 definitions · 463 lines

This module provides general cohomological and algebraic comparison lemmas for singular cohomology rings and trivial square-zero extensions:

1. `PaperLib.AlgebraicTopology.singularCohomologyOne_eq_zeroOne`: unit identification between `TopCat.singularCohomologyOne` and `TopCat.singularCohomologyZeroOne`.
2. `PaperLib.AlgebraicTopology.twistedCup_constant_eq_singularCup`: compatibility of the twisted cup product for the constant local system with the untwisted singular cup product.
3. `PaperLib.AlgebraicTopology.singularCohomologyRing_pointAug_of_pos` and `PaperLib.AlgebraicTopology.singularCohomologyRing_of_zero_eq_pointAug`: positive-degree vanishing and degree-$0$ evaluation of point-induced augmentations on singular cohomology rings.
4. `PaperLib.AlgebraicTopology.trivSqZeroWedgeAlgEquiv` and `PaperLib.AlgebraicTopology.singularCohomologyRingTrivSqZeroWedge`: abstract $R$-algebra isomorphism from an augmented fiber product $E \sqcap S$ (with $E \simeq_{\mathrm{alg}} \mathrm{TrivSqZeroExt}\,R\,R$ compatibly with the augmentation) onto an ambient $R$-algebra $A$ split by an $R$-torsion-free square-zero element annihilating the augmentation ideal, together with its specialization to singular cohomology rings.

**Main declarations**

- `PaperLib.AlgebraicTopology.singularCohomologyOne_eq_zeroOne`
- `PaperLib.AlgebraicTopology.twistedCup_constant_eq_singularCup`
- `PaperLib.AlgebraicTopology.singularCohomologyRing_pointAug_of_pos`
- `PaperLib.AlgebraicTopology.singularCohomologyRing_of_zero_eq_pointAug`
- `PaperLib.AlgebraicTopology.trivSqZeroWedgeAlgEquiv`
- `PaperLib.AlgebraicTopology.singularCohomologyRingTrivSqZeroWedge`

**Sources**: [Cohen 1973](https://doi.org/10.1090/s0002-9904-1973-13306-3), *Cohomology of braid spaces*; [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*


### Infinite Configuration Contractibility and Cohen's Prime Configuration Cohomology

`PaperLib.AlgebraicTopology.ConfigurationSpace.CohenBraidCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/CohenBraidCohomology.lean) · 34 public theorems · 36 definitions · 1,498 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module develops, under standard Lean axioms together with one atomic published pillar from F. R. Cohen (1973, 1976), the equivariant/twisted cohomology infrastructure and odd-prime cohomology decompositions of Euclidean unordered configuration spaces $\mathrm{F}(\mathbb{R}^d, p)/\mathfrak{S}_p$:

1. **Contractibility of $\mathrm{F}(\mathbb{R}^\infty, n)$ and stabilization maps** (proved under standard Lean axioms):
- `PaperLib.AlgebraicTopology.instContractibleSpaceOrderedConfigHilbert`: explicit two-stage linear contraction of $\mathrm{F}(\ell^2(\mathbb{N}, \mathbb{R}), n)$ via the isometric Hilbert right shift $(1 - t)\mathrm{id} + t S$ followed by straight-line interpolation to the first-axis basepoint $i \mapsto i\,e_0$, realizing $\mathrm{F}(\mathbb{R}^\infty, n) \to \mathrm{F}(\mathbb{R}^\infty, n)/\mathfrak{S}_n$ as a contractible free $\mathfrak{S}_n$-cover.
- `PaperLib.AlgebraicTopology.euclideanToHilbert`, `PaperLib.AlgebraicTopology.orderedConfigStabilizeHilbert`, and `PaperLib.AlgebraicTopology.unorderedConfigStabilizeHilbert`: $\mathfrak{S}_n$-equivariant stabilization maps $\iota_{d, n}$ and $\iota_{d, n}/\mathfrak{S}_n$.
2. **Sign-power module $\mathcal{F}_n(q)$, self-duality, and twisted configuration cohomology** (proved under standard Lean axioms):
- `PaperLib.AlgebraicTopology.paritySignRep`: the rank-$1$ $\mathfrak{S}_n$-representation $\mathcal{F}_n(q)$ over $R$ with action $\pi \cdot x = \mathrm{sgn}(\pi)^q x$, together with `paritySignRepEvenIsoTrivial` (`Even q`), `paritySignRepCharTwoIsoTrivial` (`CharP R 2`), self-duality `ihomParitySignRepIso` ($\mathrm{Hom}_R(\mathcal{F}_n(q), R) \cong \mathcal{F}_n(q)$), and the concrete nontriviality witness `paritySignRep_three_nontrivial` for odd $q$ in characteristic $3$.
- `PaperLib.AlgebraicTopology.unorderedConfigLocalSystem`, `PaperLib.AlgebraicTopology.unorderedConfigTwistedCohomology`, and the untwisting isomorphisms `PaperLib.AlgebraicTopology.unorderedConfigTwistedCohomologyEvenIso` and `PaperLib.AlgebraicTopology.unorderedConfigTwistedCohomologyCharTwoIso`, together with the classifying-space comparison `PaperLib.AlgebraicTopology.unorderedConfigHilbertTwistedCohomologyIsoGroupCohomology` ($H^k(\mathrm{F}(\mathbb{R}^\infty, n)/\mathfrak{S}_n; \mathcal{F}_n(q)) \cong H^k(\mathfrak{S}_n; \mathcal{F}_n(q))$), geometric stabilization pullback `PaperLib.AlgebraicTopology.unorderedConfigStabilizeTwistedPullback`, and untwisted-on-twisted cup-product action `PaperLib.AlgebraicTopology.unorderedConfigUntwistedCupAction`.
3. **Connected $\sqcap$-product algebras and Cohen's exterior fiber algebra** (proved under standard Lean axioms):
- `PaperLib.AlgebraicTopology.ConnectedWedgeSubalgebra`: augmented fiber-product subalgebra $A \sqcap B = \{(a, b) \in A \times B : \varepsilon_A(a) = \varepsilon_B(b)\}$, with projection algebra homomorphisms `connectedWedgeFst`, `connectedWedgeSnd` and cross-annihilation `connectedWedgeInl_mul_connectedWedgeInr` ($A_+ \cdot B_+ = 0$).
- `PaperLib.AlgebraicTopology.cohenFiberAlg`: $\Lambda_R(a)$ ($\deg a = d - 1$) when `Even d` and $R$ when `Odd d`, with augmentation `cohenFiberAug` and nonvanishing generator `cohenFiberGen_ne_zero`.
4. **Cohen's unified odd-prime twisted configuration cohomology theorem (1973, 1976)** (`megatheorem`) and its two derived corollaries:
- `PaperLib.AlgebraicTopology.cohen_primeUnorderedConfig_twisted_cohomology`: for $d \ge 2$, odd prime $p$, and arbitrary twist exponent $q \in \mathbb{N}$, $(\iota_{d, p}/\mathfrak{S}_p)^*$ is injective for $k \le (d - 1)(p - 1)$, zero for $k \ge (d - 1)(p - 1) + 1$, surjective in every degree when `Odd (d + q)`, and when `Even (d + q)` surjective away from degree $m_0 = d - 1$ (`Even q`) or $m_0 = \frac{1}{2}(d - 1)(p - 1)$ (`Odd q`) with a complementary nonzero class $\lambda$ cup-annihilated by all positive-degree untwisted classes.
- `PaperLib.AlgebraicTopology.cohen_primeUnorderedConfig_even_cohomology` (derived corollary): for $d \ge 2$ and odd prime $p$, $H^*(\mathrm{F}(\mathbb{R}^d, p)/\mathfrak{S}_p; \mathbb{F}_p) \cong A_d \sqcap \mathrm{im}(\iota_{d, p}/\mathfrak{S}_p)^*$ as $\mathbb{F}_p$-algebras.
- `PaperLib.AlgebraicTopology.cohen_primeUnorderedConfig_odd_cohomology` (derived corollary): specialization to odd $q$.

**Megatheorems (literature results taken as axioms)**

- `cohen_primeUnorderedConfig_twisted_cohomology` — Cohen's Unified Twisted Prime Configuration Cohomology Theorem (1973 Thms. 1–2; 1976 LNM 533, Part III, Thms. 5.2–5.3) [Cohen 1973; Cohen, Lada & May 1976]

**Main definitions**

- `PaperLib.AlgebraicTopology.HilbertInfty`, `PaperLib.AlgebraicTopology.hilbertRightShiftIso`, `PaperLib.AlgebraicTopology.instContractibleSpaceOrderedConfigHilbert`
- `PaperLib.AlgebraicTopology.euclideanToHilbert`, `PaperLib.AlgebraicTopology.orderedConfigStabilizeHilbert`, `PaperLib.AlgebraicTopology.unorderedConfigStabilizeHilbert`
- `PaperLib.AlgebraicTopology.paritySignRepresentation`, `PaperLib.AlgebraicTopology.paritySignRep`, `PaperLib.AlgebraicTopology.paritySignRepEvenIsoTrivial`, `PaperLib.AlgebraicTopology.paritySignRepCharTwoIsoTrivial`, `PaperLib.AlgebraicTopology.ihomParitySignRepIso`
- `PaperLib.AlgebraicTopology.unorderedConfigLocalSystem`, `PaperLib.AlgebraicTopology.unorderedConfigTwistedCohomology`, `PaperLib.AlgebraicTopology.unorderedConfigTwistedCohomologyEvenIso`, `PaperLib.AlgebraicTopology.unorderedConfigTwistedCohomologyCharTwoIso`, `PaperLib.AlgebraicTopology.unorderedConfigHilbertTwistedCohomologyIsoGroupCohomology`, `PaperLib.AlgebraicTopology.unorderedConfigStabilizeTwistedPullback`, `PaperLib.AlgebraicTopology.unorderedConfigUntwistedCupAction`
- `PaperLib.AlgebraicTopology.ConnectedWedgeSubalgebra`, `PaperLib.AlgebraicTopology.connectedWedgeFst`, `PaperLib.AlgebraicTopology.connectedWedgeSnd`, `PaperLib.AlgebraicTopology.connectedWedgeInl`, `PaperLib.AlgebraicTopology.connectedWedgeInr`
- `PaperLib.AlgebraicTopology.cohenFiberModule`, `PaperLib.AlgebraicTopology.cohenFiberAlg`, `PaperLib.AlgebraicTopology.cohenFiberAug`, `PaperLib.AlgebraicTopology.cohenFiberGen`, `PaperLib.AlgebraicTopology.cohenFiberAlgOddEquiv`
- `PaperLib.AlgebraicTopology.singularCohomologyAugmentation`, `PaperLib.AlgebraicTopology.euclideanStandardOrderedConfig`

**Main results**

- `PaperLib.AlgebraicTopology.instContractibleSpaceOrderedConfigHilbert`
- `PaperLib.AlgebraicTopology.unorderedConfigTwistedCohomologyEvenIso`
- `PaperLib.AlgebraicTopology.unorderedConfigTwistedCohomologyCharTwoIso`
- `PaperLib.AlgebraicTopology.unorderedConfigHilbertTwistedCohomologyIsoGroupCohomology`
- `PaperLib.AlgebraicTopology.connectedWedgeInl_mul_connectedWedgeInr`
- `PaperLib.AlgebraicTopology.cohenFiberGen_ne_zero`
- `PaperLib.AlgebraicTopology.paritySignRep_three_nontrivial`
- `PaperLib.AlgebraicTopology.cohen_primeUnorderedConfig_twisted_cohomology`
- `PaperLib.AlgebraicTopology.cohen_primeUnorderedConfig_even_cohomology`
- `PaperLib.AlgebraicTopology.cohen_primeUnorderedConfig_odd_cohomology`

**Sources**: [Cohen 1973](https://doi.org/10.1090/s0002-9904-1973-13306-3), *Cohomology of braid spaces*; [Cohen, Lada & May 1976](https://doi.org/10.1007/bfb0080464), *The Homology of Iterated Loop Spaces*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*


### Equivariant Relative Eilenberg–Zilber and the Thom Isomorphism for Labeled Configurations

`PaperLib.AlgebraicTopology.ConfigurationSpace.ConfigThomChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/ConfigThomChains.lean) · 1 public theorems · 25 definitions · 1,493 lines

Proves `labeledConfigSubquotient_thom_twistedHomology_iso_of_iso` for `LabeledConfigSubquotient`: $\widetilde{H}_m(\mathrm{D}_k\mathrm{C}(M; S^n); R) = 0$ ($m < kn$) and $\widetilde{H}_m(\mathrm{D}_k\mathrm{C}(M; S^n); R) \simeq_R H_{m - kn}(\mathrm{F}(M, k)/\mathfrak{S}_k; \mathcal{F}_k(n))$ ($m \ge kn$) via an equivariant lift of `TopCat.shuffleRel`, coinvariant descent, fiber truncation to `signPowerRep`, and `IsQuotientCoveringMap.coinvariantsTensorSingularChainsRepIsoTwisted`.

**Public declarations** (extracted from source; the module docstring lists none)

`signPowerRep`, `labeledConfigSubquotient_thom_twistedHomology_iso_of_iso`

**Literature-linked results**

- *theorem, close match* — Equivariant Eilenberg-Zilber reduction and twisted Thom isomorphism identifying reduced singular homology of D_k C(M; S^n) with sgn^n-twisted homology of F(M, k)/𝔖_k shifted by kn. (2 declarations; Milnor & Stasheff 1974; Bödigheimer, Cohen & Taylor 1989)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bödigheimer, Cohen & Taylor 1989](https://doi.org/10.1016/0040-9383(89)90035-9), *On the homology of configuration spaces*


### Good-Pair Homology and Equivariant Fiber Local Homology for Labeled Configurations

`PaperLib.AlgebraicTopology.ConfigurationSpace.ConfigThomFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/ConfigThomFiber.lean) · 2 public theorems · 15 definitions · 1,165 lines

This module proves, strictly under standard Lean axioms, the two homological-topology steps for the Thom isomorphism on labeled configuration subquotients $\mathrm{D}_k \mathrm{C}(M; S^n)$:

1. **Good-pair relative homology identification** (`reducedSingularHomologyBalancedSubquotientIsoRelative`): $\widetilde{H}_m(\mathrm{BalancedSubquotient}(M, n, k); R) \cong H_m((S^n)^k \times_{\mathfrak{S}_k} \mathrm{F}(M, k),\, \mathrm{FW}_k(S^n) \times_{\mathfrak{S}_k} \mathrm{F}(M, k); R)$ via a radial sphere deformation retraction and Whitehead's quotient-product lemma.
2. **Equivariant fiber local homology** (`isZero_fiberPair_homology_of_ne`, `fiberPairTopHomologyIso`, `fiberPair_topHomology_perm_action`): $H_j((S^n)^k, \mathrm{FW}_k(S^n); R) = 0$ for $j \neq kn$, $H_{kn}((S^n)^k, \mathrm{FW}_k(S^n); R) \cong R$, and every permutation $g \in \mathfrak{S}_k$ acts on degree $kn$ by scalar multiplication by $\mathrm{sgn}(g)^n$.

**Public declarations** (extracted from source; the module docstring lists none)

`reducedSingularHomologyBalancedSubquotientIsoRelative`, `isZero_fiberPair_homology_of_ne`, `fiberPairTopHomologyIso`, `fiberPair_topHomology_perm_action`

**Literature-linked results**

- *theorem, related* — Fiber relative homology of ((S^n)^k, W_{n,k}) concentrated in degree kn with 𝔖_k-orientation action sgn(g)^n. (3 declarations; Milnor & Stasheff 1974)
- *theorem, related* — Good-pair excision identifying the reduced singular homology of the balanced subquotient with the relative homology of the balanced fiber bundle pair. (1 declaration; Bödigheimer, Cohen & Taylor 1989)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bödigheimer, Cohen & Taylor 1989](https://doi.org/10.1016/0040-9383(89)90035-9), *On the homology of configuration spaces*


### Balanced-Product Model for Labeled Configuration Subquotients

`PaperLib.AlgebraicTopology.ConfigurationSpace.ConfigThomModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/ConfigThomModel.lean) · 10 public theorems · 16 definitions · 938 lines

This module constructs the balanced-product model for the labeled configuration subquotient $\mathrm{D}_k \mathrm{C}(M; S^n)$ and establishes its covering-space and homeomorphism properties strictly under standard Lean axioms:

1. **Configuration nonemptiness on manifolds** (`nonempty_orderedConfig_of_manifold`): every connected manifold $M$ of dimension $d \ge 1$ admits $k$ pairwise distinct points for every $k \in \mathbb{N}$.
2. **Balanced-product model** (`BalancedTotal`, `balancedSub`, `BalancedSubquotient`) and quotient covering maps (`isQuotientCoveringMap_balancedTotal`, `isQuotientCoveringMap_balancedSub`) for the free $\mathfrak{S}_k$-actions on $(S^n)^k \times \mathrm{F}(M, k)$ and $\mathrm{FW}_k(S^n) \times \mathrm{F}(M, k)$.
3. **Subquotient homeomorphism** (`labeledConfigSubquotientHomeomorphBalanced`): $\mathrm{D}_k \mathrm{C}(M; S^n) \simeq_t ((S^n)^k \times_{\mathfrak{S}_k} \mathrm{F}(M, k)) / (\mathrm{FW}_k(S^n) \times_{\mathfrak{S}_k} \mathrm{F}(M, k))$.

**Public declarations** (extracted from source; the module docstring lists none)

`nonempty_orderedConfig_of_manifold`, `UnitSphere`, `SphereFiber`, `fatWedge`, `BalancedTotal`, `balancedTotalMk`, `balancedSub`, `balancedCollapseSetoid`, `BalancedSubquotient`, `balancedSubquotientMk`, `balancedSubquotientBasepoint`, `isQuotientCoveringMap_balancedTotal`, `balancedSubMk`, `isQuotientCoveringMap_balancedSub`, `labeledConfigSubquotientHomeomorphBalanced`

**Literature-linked results**

- *theorem, close match* — Homeomorphism identifying the k-th filtration subquotient D_k C(M; S^n) with the balanced smash-product bundle collapse ((F(M, k) × (S^n)^k)/𝔖_k) / ((F(M, k) × W_{n,k})/𝔖_k). (1 declaration; Bödigheimer, Cohen & Taylor 1989)
- *theorem, related* — Principal 𝔖_k-covering maps on balanced products over ordered configuration spaces and nonemptiness of F(M, k) for positive-dimensional manifolds. (3 declarations; Fadell & Husseini 2001)

**Sources**: [Bödigheimer, Cohen & Taylor 1989](https://doi.org/10.1016/0040-9383(89)90035-9), *On the homology of configuration spaces*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*


### Pairwise Diagonals, the Fat Diagonal, and Metric Collision Clearance

`PaperLib.AlgebraicTopology.ConfigurationSpace.FatDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/FatDiagonal.lean) · 62 public theorems · 4 definitions · 762 lines

Flags: 2 formalization caveats

Given a type `X` and an indexing type `I`, collisions between distinct coordinates in the Cartesian power `I → X` are cut out by the pairwise equality hyperplanes `pairDiagonal X I i j = {f | f i = f j}` and their off-diagonal union `fatDiagonal X I = ⋃ (i) (j) (_ : i ≠ j), pairDiagonal X I i j`. Its complement `(fatDiagonal X I)ᶜ` is the set of injective `I`-tuples, matching the range of the canonical inclusion `OrderedConfigurationSpace X I → (I → X)`.

**Main declarations**

- `PaperLib.Topology.pairDiagonal`, `PaperLib.Topology.fatDiagonal`, `PaperLib.Topology.compl_fatDiagonal`, `PaperLib.Topology.range_coe_orderedConfigurationSpace`: pairwise coordinate-equality loci, the fat diagonal, and complement duality with `OrderedConfigurationSpace X I`.
- `PaperLib.Topology.isClosed_pairDiagonal`, `PaperLib.Topology.isClosed_fatDiagonal`, `PaperLib.Topology.isOpen_compl_fatDiagonal`, `PaperLib.Topology.isClosed_pairDiagonal_iff`, `PaperLib.Topology.isClosed_fatDiagonal_iff_isOpenEmbedding_coe`, `PaperLib.Topology.t2Space_iff_isClosed_fatDiagonal`, `PaperLib.Topology.t2Space_isClosed_fatDiagonal_tfae`, `PaperLib.Topology.isClosed_fatDiagonal_fin_two_iff`, `PaperLib.Topology.fatDiagonal_indiscrete_bool_fin_three`: Hausdorff diagonal closedness, sharp iff converses, and the indiscrete pigeonhole witness.
- `PaperLib.Topology.t1_perfectSpace_iff_forall_isOpen_nonempty_infinite`, `PaperLib.Topology.dense_compl_fatDiagonal`, `PaperLib.Topology.denseRange_coe_orderedConfigurationSpace`, `PaperLib.Topology.interior_fatDiagonal_eq_empty`, `PaperLib.Topology.interior_pairDiagonal_eq_empty`, `PaperLib.Topology.isOpen_and_dense_compl_fatDiagonal`, `PaperLib.Topology.dense_compl_fatDiagonal_euclideanSpace`: open density of collision-free tuples on `T1Space`s without isolated points and real normed spaces.
- `PaperLib.Topology.tupleClearance`, `PaperLib.Topology.OrderedConfigurationSpace.clearance`, `PaperLib.Topology.lipschitzWith_tupleClearance`, `PaperLib.Topology.uniformContinuous_tupleClearance`, `PaperLib.Topology.continuous_tupleClearance`, `PaperLib.Topology.tupleClearance_eq_zero_iff`, `PaperLib.Topology.tupleClearance_pos_iff`, `PaperLib.Topology.compl_fatDiagonal_eq_iUnion_closed_clearance`: metric collision clearance, `2`-Lipschitz continuity, zero-locus characterization, and countable closed exhaustion.

**Sources**: [Fadell & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10517), *Configuration Spaces*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; Engelking 1989, *General Topology*


### Infinite Grassmannian Tautological Bundles and Veronese Classifying Maps

`PaperLib.AlgebraicTopology.ConfigurationSpace.GrassmannianClassifying` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/GrassmannianClassifying.lean) · 16 public theorems · 22 definitions · 1,295 lines

Flags: 2 results depend on megatheorems

This module develops, under standard Lean axioms (`0` new megatheorems), the universal finite-rank tautological vector bundle and complexification map on infinite Grassmannians, the multivariate Veronese classifying map for Euclidean unordered configuration spaces, and the planar Vandermonde bundle trivialization and single-stage nullhomotopy:

1. **Universal tautological bundle and complexification on $\mathrm{Gr}_r(\mathbb{K}^\infty)$**:
- `TauCeti.infiniteGrassmannian.tautologicalCore`: constructs $\gamma_r^{\mathbb{K}}$ as an object of `TauCeti.FiniteRankBundleCore 𝕜 (infiniteGrassmannian 𝕜 r)` via coordinate-projection charts and invertible matrix transitions across all finite stages.
- `TauCeti.infiniteGrassmannian.complexify`: constructs the continuous extension-of-scalars map $c_r \colon \mathrm{Gr}_r(\mathbb{R}^\infty) \to \mathrm{Gr}_r(\mathbb{C}^\infty)$.
2. **Multivariate Veronese classifying map for $\xi_{\mathbb{R}^d, r}$**:
- `AlgebraicTopology.veroneseMoment`, `AlgebraicTopology.linearIndependent_veroneseMoment`, and `AlgebraicTopology.veroneseClassifying`: proves linear independence of multivariate Veronese frames via squared-distance Lagrange interpolants and descends frame span to $\chi_{d, r} \colon \mathrm{F}(\mathbb{R}^d, r)/\mathfrak{S}_r \to \mathrm{Gr}_r(\mathbb{R}^\infty)$.
- `AlgebraicTopology.veronesePullbackIso`: constructs the canonical real vector-bundle isomorphism $\chi_{d, r}^* \gamma_r^{\mathbb{R}} \cong \xi_{\mathbb{R}^d, r}$, together with pullback of Stiefel–Whitney and dual Stiefel–Whitney classes.
3. **Planar Vandermonde trivialization and nullhomotopy ($d = 2$)**:
- `AlgebraicTopology.planarComplexPermTrivialIso`: proves $\xi_{\mathbb{R}^2, r}^{\mathbb{C}} \cong \underline{\mathbb{C}}^r$ via invertibility of the planar Vandermonde matrix.
- `AlgebraicTopology.homotopic_complexify_veroneseClassifying_two` and `AlgebraicTopology.singularCohomologyMap_complexify_veroneseClassifying_two_eq_zero`: interpolates in $\mathrm{Gr}_r(\mathbb{C}^{N + r})$ between the complexified Veronese frame and the planar Vandermonde frame inside $0^N \oplus \mathbb{C}^r$, proving $c_r \circ \chi_{2, r}$ is homotopic to a constant map and induces $0$ on positive-degree singular cohomology over every commutative ring $K$.

**Main declarations**

- `TauCeti.infiniteGrassmannian.exists_isChartFor`
- `TauCeti.infiniteGrassmannian.tautologicalCore`
- `TauCeti.infiniteGrassmannian.complexify`
- `Bundle.permRep`
- `AlgebraicTopology.veroneseDim`
- `AlgebraicTopology.veroneseMoment`
- `AlgebraicTopology.linearIndependent_veroneseMoment`
- `AlgebraicTopology.veroneseClassifying`
- `AlgebraicTopology.veronesePullbackIso`
- `AlgebraicTopology.bundleStiefelWhitney_veroneseClassifying`
- `AlgebraicTopology.bundleDualStiefelWhitney_veroneseClassifying`
- `AlgebraicTopology.planarComplexPermTrivialIso`
- `AlgebraicTopology.homotopic_complexify_veroneseClassifying_two`
- `AlgebraicTopology.singularCohomologyMap_complexify_veroneseClassifying_two_eq_zero`

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Vassiliev 1992](https://doi.org/10.1090/mmono/098), *Complements of Discriminants of Smooth Maps: Topology and Applications*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*


### Kontsevich Admissible Graphs and Upper Half-Plane Configuration Spaces

`PaperLib.AlgebraicTopology.ConfigurationSpace.KontsevichGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/KontsevichGraph.lean) · 27 public theorems · 9 definitions · 556 lines

Flags: 1 formalization caveat

This module formalizes, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the combinatorial graph carriers and upper half-plane configuration-space geometry underlying Kontsevich's deformation quantization formula:

1. **Kontsevich admissible graphs**: `PaperLib.Topology.KontsevichAdmissibleGraph n m`, encoding the connected, ordered-outgoing-star (multi-edge-permitting) variant of Kontsevich's admissible graphs on `n` aerial vertices (`Fin n`) and `m` boundary vertices (`Fin m`) with non-negative reduced configuration dimension `2 ≤ 2 * n + m`, edge count `edgeCount`, weight-dimensionality predicate `IsWeightDimensional` (`edgeCount = 2 * n + m - 2`), elementary star graphs `elementaryKontsevichGraph m` in `𝒢_{1, m}`, and emptiness of `𝒢_{0, m}` for all `m`.
2. **Upper half-plane scaling-translation group and configuration spaces**: the real orientation-preserving affine group `PaperLib.Topology.UpperHalfPlaneAffineGroup` (`z ↦ a * z + b` with `0 < a`), open configuration spaces `PaperLib.Topology.ConfUpperHalfPlane n m` and ordered boundary subspaces `PaperLib.Topology.OrderedBoundaryConfUpperHalfPlane n m`, and the sharp freeness equivalence `PaperLib.Topology.isFreeAction_confUpperHalfPlane_iff` proving that `UpperHalfPlaneAffineGroup` acts freely on `ConfUpperHalfPlane n m` if and only if `2 ≤ 2 * n + m`.
3. **Hyperbolic angle ratio and affine invariance**: `PaperLib.Topology.kontsevichAngleRatio p q = (q - p) / (q - star p)` for `p : ℍ` and `q : ℂ`, nonvanishing on the closed upper half-plane away from `p`, unit modulus on the real boundary `q.im = 0`, and exact invariance under `UpperHalfPlaneAffineGroup`.

**Main definitions**

- `PaperLib.Topology.KontsevichAdmissibleGraph`, `PaperLib.Topology.KontsevichAdmissibleGraph.edgeCount`, `PaperLib.Topology.KontsevichAdmissibleGraph.IsWeightDimensional`, `PaperLib.Topology.elementaryKontsevichGraph`.
- `PaperLib.Topology.UpperHalfPlaneAffineGroup`, `PaperLib.Topology.ConfUpperHalfPlane`, `PaperLib.Topology.OrderedBoundaryConfUpperHalfPlane`, `PaperLib.Topology.stdOrderedBoundaryConfUpperHalfPlane`.
- `PaperLib.Topology.kontsevichAngleRatio`.

**Main results**

- `PaperLib.Topology.isWeightDimensional_elementaryKontsevichGraph`, `PaperLib.Topology.isEmpty_kontsevichAdmissibleGraph_zero`: weight-dimensionality of elementary star graphs and emptiness of `𝒢_{0, m}`.
- `PaperLib.Topology.isFreeAction_confUpperHalfPlane_iff`: sharp freeness characterization `2 ≤ 2 * n + m` for the diagonal `UpperHalfPlaneAffineGroup`-action on `ConfUpperHalfPlane n m`.
- `PaperLib.Topology.kontsevichAngleRatio_ne_zero`, `PaperLib.Topology.norm_kontsevichAngleRatio_eq_one_of_im_eq_zero`, `PaperLib.Topology.kontsevichAngleRatio_smul`: nonvanishing on the closed upper half-plane, unit modulus along the real axis, and `UpperHalfPlaneAffineGroup`-invariance.

**Sources**: [Kontsevich 2003](https://doi.org/10.1023/b:math.0000027508.00421.bf), *Deformation Quantization of Poisson Manifolds*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*


### Labeled Configuration Spaces and Canonical BCT Product-Weight Filtration

`PaperLib.AlgebraicTopology.ConfigurationSpace.LabeledConfigModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/LabeledConfigModel.lean) · 11 public theorems · 36 definitions · 583 lines

Flags: 1 formalization caveat

This module develops, strictly under standard Lean axioms, the labeled configuration space $\mathrm{C}(M; X)$, its particle filtration $\mathrm{F}_k \mathrm{C}(M; X)$, its subquotients $\mathrm{D}_k \mathrm{C}(M; X) = \mathrm{F}_k / \mathrm{F}_{k-1}$, active-particle invariants, and the canonical Betti-vector-parameterized Bödigheimer–Cohen–Taylor (BCT) graded tensor model $\mathcal{C}(H_*, M, S^n)$ equipped with its canonical product-weight filtration $\mathfrak{F}_k$ and weight subquotients $\mathfrak{D}_k$:

1. **Labeled configuration spaces, filtrations, and active-particle invariants**:
- `PaperLib.AlgebraicTopology.LabeledConfigurationSpace`, `PaperLib.AlgebraicTopology.LabeledConfigFiltration`, and `PaperLib.AlgebraicTopology.LabeledConfigSubquotient`: quotient model of $\mathrm{C}(M; X) = (\coprod_{k \ge 0} \mathrm{F}(M, k) \times_{\mathfrak{S}_k} X^k)/\approx$, particle filtration $\mathrm{F}_k \mathrm{C}(M; X)$, and successive subquotients $\mathrm{D}_k \mathrm{C}(M; X) = \mathrm{F}_k / \mathrm{F}_{k-1}$.
- `PaperLib.AlgebraicTopology.labeledConfigActiveCard`, `PaperLib.AlgebraicTopology.instUniqueLabeledConfigFiltrationZero`, `PaperLib.AlgebraicTopology.instContractibleSpaceLabeledConfigFiltrationZero`, and `PaperLib.AlgebraicTopology.not_mem_filtration_pred_of_ne_basepoint`: well-defined active-particle count, singleton contractibility of $\mathrm{F}_0 \mathrm{C}(M; X)$, and strictness of the filtration when $M$ admits $k$ distinct points and $X$ has a non-basepoint label.
2. **Canonical May–Segal BCT tensor model and product-weight filtration**:
- `PaperLib.AlgebraicTopology.euclidLabeledSphere`, `PaperLib.AlgebraicTopology.euclidLabeledSphereFiltration`, and `PaperLib.AlgebraicTopology.euclidLabeledSphereFiltrationIncl`: Euclidean labeled sphere configuration space $\mathrm{C}(\mathbb{R}^r; S^s)$ (the May–Segal configuration model of $\Omega^r S^{r+s}$ for $s \ge 1$, and $S^s$ for $r = 0$) with its particle filtration.
- `PaperLib.AlgebraicTopology.BCTModelPiece`, `PaperLib.AlgebraicTopology.bctModelWeightSubspace`, `PaperLib.AlgebraicTopology.bctModelWeightSubquotient`, and their manifold specializations `PaperLib.AlgebraicTopology.BCTTensorPiece`, `PaperLib.AlgebraicTopology.bctWeightSubspace`, and `PaperLib.AlgebraicTopology.bctWeightSubquotient`: canonical product-weight filtration $\mathfrak{F}_k$ generated by factorwise particle filtrations with total weight at most $k$.
- `PaperLib.AlgebraicTopology.bctWeightSubspace_mono`, `PaperLib.AlgebraicTopology.bctWeightSummandMap_eq_zero_of_weight_lt_support`, `PaperLib.AlgebraicTopology.bctWeightSubspace_zero_pos`, `PaperLib.AlgebraicTopology.bctTensorPieceEquivOfFinrankEq`, and `PaperLib.AlgebraicTopology.bctWeightSubquotientEquivOfFinrankEq`: filtration monotonicity, support-weight lower bound, positive-degree vanishing of $\mathfrak{F}_0$, and canonical dependence solely on the $\mathbb{F}$-Betti numbers of $M$.

**Main declarations**

- `PaperLib.AlgebraicTopology.LabeledConfigurationSpace`
- `PaperLib.AlgebraicTopology.LabeledConfigFiltration`
- `PaperLib.AlgebraicTopology.LabeledConfigSubquotient`
- `PaperLib.AlgebraicTopology.labeledConfigActiveCard`
- `PaperLib.AlgebraicTopology.instUniqueLabeledConfigFiltrationZero`
- `PaperLib.AlgebraicTopology.not_mem_filtration_pred_of_ne_basepoint`
- `PaperLib.AlgebraicTopology.singularHomologyMod`
- `PaperLib.AlgebraicTopology.reducedSingularHomologyMod`
- `PaperLib.AlgebraicTopology.euclidLabeledSphere`
- `PaperLib.AlgebraicTopology.BCTModelPiece`
- `PaperLib.AlgebraicTopology.bctModelWeightSubspace`
- `PaperLib.AlgebraicTopology.bctModelWeightSubquotient`
- `PaperLib.AlgebraicTopology.BCTTensorPiece`
- `PaperLib.AlgebraicTopology.bctWeightSubspace`
- `PaperLib.AlgebraicTopology.bctWeightSubquotient`
- `PaperLib.AlgebraicTopology.bctWeightSubspace_mono`
- `PaperLib.AlgebraicTopology.bctWeightSummandMap_eq_zero_of_weight_lt_support`
- `PaperLib.AlgebraicTopology.bctWeightSubspace_zero_pos`
- `PaperLib.AlgebraicTopology.bctTensorPieceEquivOfFinrankEq`
- `PaperLib.AlgebraicTopology.bctWeightSubquotientEquivOfFinrankEq`

**Literature-linked results**

- *theorem, exact match* — Labeled configuration space C(M; X) with basepoint-deletion relation, particle filtration F_k C(M; X), subquotients D_k C(M; X), and the Bödigheimer-Cohen-Taylor product-weight filtration. (7 declarations; Bödigheimer, Cohen & Taylor 1989; McDuff 1975; Segal 1973; May 1972)
- *theorem, close match* — Strictness of the particle filtration on C(M; X) and monotonicity and degree-zero properties of the BCT product-weight filtration. (3 declarations; Bödigheimer, Cohen & Taylor 1989; McDuff 1975)

**Sources**: [Bödigheimer, Cohen & Taylor 1989](https://doi.org/10.1016/0040-9383(89)90035-9), *On the homology of configuration spaces*; [McDuff 1975](https://doi.org/10.1016/0040-9383(75)90038-5), *Configuration spaces of positive and negative particles*; [Segal 1973](https://doi.org/10.1007/bf01390197), *Configuration-spaces and iterated loop-spaces*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*


### Orbit Configuration Spaces, Admissible Product Configurations, and Ptolemaean Möbius Structures

`PaperLib.AlgebraicTopology.ConfigurationSpace.MoebiusStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/MoebiusStructure.lean) · 193 public theorems · 49 definitions · 1,490 lines

Flags: 3 formalization caveats

Coordinate-free diagonal group actions on `OrderedConfigurationSpace X I`, topological orbit configuration spaces `OrbitConfigurationSpace G X I`, admissible product configuration spaces `AdmissibleConfigurationSpace X Y I` and their `G × H`-orbit factorizations, and Buyalo's theory of positive cross-ratios, Möbius structures, Ptolemaean quadruples and circles, pseudo-semimetric and semimetric kernel cross-ratios, and equivariant transport on `OrderedConfigurationSpace S (Fin 4)`.

**Main declarations**

- `PaperLib.Topology.OrderedConfigurationSpace.{diagSMul, diagMulAction, properSMul_diagMulAction}`, `PaperLib.Topology.OrbitConfigurationSpace.{isOpenQuotientMap_mk, t2Space_iff_isClosed_orbitRel}`, `PaperLib.Topology.OrbitConfigurationSpace.{t2Space_of_isClosed_orbitRel, t2Space_of_properSMul}`, `PaperLib.Topology.OrbitConfigurationSpace.congrHomeomorph`: diagonal actions and orbit configuration spaces.
- `PaperLib.Topology.{admissibleConfigSet, isOpen_admissibleConfigSet}`, `PaperLib.Topology.{AdmissibleConfigurationSpace, admissibleProdHomeomorph}`, `PaperLib.Topology.{AdmissibleOrbitConfigurationSpace, admissibleOrbitProdHomeomorph}`: admissible product configurations and product orbit homeomorphisms.
- `PaperLib.Topology.{permSwap0123, permSwap0213, permSwap0312, permSwap23, permSwap12}`, `PaperLib.Topology.{permCycle123, permCycle132, IsPositiveCrossRatio, crossRatioTwo}`, `PaperLib.Topology.{moebiusMap, permCrossRatioVal, crossRatioSixSet}`, `PaperLib.Topology.IsPositiveCrossRatio.{apply_reindex, range_apply_reindex}`, `PaperLib.Topology.{IsPtolemaeanQuadruple, IsPtolemaeanCrossRatio, IsPtolemaeanCircle}`, `PaperLib.Topology.crossRatioAutSubgroup`: Buyalo positive cross-ratios, `S_4` determination, Ptolemaean structures, and automorphism groups.
- `PaperLib.Topology.{IsPseudoSemimetric, IsSemimetric, isSemimetric_dist, kernelCrossRatio}`, `PaperLib.Topology.{isPositiveCrossRatio_kernelCrossRatio, IsSemimetricCrossRatio}`, `PaperLib.Topology.{pullbackCrossRatio, pullbackSemimetric, crossRatioAutMulEquiv}`: semimetrics, kernel cross-ratios, equivariant transport, and Euclidean `ℝ` witnesses.

**Sources**: [Buyalo & Schroeder 2007](https://doi.org/10.4171/036), *Elements of Asymptotic Geometry*; [Kulkarni & Pinkall 1994](https://doi.org/10.1007/bf02572311), *A canonical metric for Möbius structures and its applications*; [Cohen & Suciu 2001](https://doi.org/10.1515/form.2001.020), *Monodromy of fiber-type arrangements and orbit configuration spaces*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*


### Multiplicity-Bounded Configuration Spaces and Centroid Safe Distance

`PaperLib.AlgebraicTopology.ConfigurationSpace.Multiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/Multiplicity.lean) · 77 public theorems · 14 definitions · 909 lines

Flags: 2 formalization caveats

Given a set `X`, an indexing type `I`, and `r : ℕ`, the *`r`-multiplicity diagonal* `multiplicityDiagonal r X I = {f : I → X | ∃ y, r ≤ (f ⁻¹' {y}).encard}` cuts out `I`-tuples having an `r`-fold collision in `X`. Its complement parametrizes the *non-`r`-equal configuration space* `NonREqualConfigurationSpace r X I`, equipped with the subspace topology from `I → X`, interpolating along an ascending filtration of embeddings from `OrderedConfigurationSpace X I` at `r = 2` to `I → X` once `Nat.card I < r`. Over a real normed or inner product space `E`, `r`-fold collision avoidance is quantified by the `ℝ≥0∞`-valued *centroid safe distance* `tupleSafeDistance r f` around each `r`-point sub-centroid `tupleSubCentroid r f ι`.

**Main declarations**

- `PaperLib.Topology.multiplicityDiagonal`, `PaperLib.Topology.NonREqualConfigurationSpace`, `PaperLib.Topology.forall_encard_preimage_lt_iff_notMem_multiplicityDiagonal`, `PaperLib.Topology.forall_encard_preimage_lt_iff_not_exists_emb`, `PaperLib.Topology.forall_encard_preimage_lt_iff_not_exists_orderEmb`: `r`-multiplicity diagonals, non-`r`-equal configuration spaces, and injection and order-embedding collision criteria.
- `PaperLib.Topology.multiplicityDiagonal_two`, `PaperLib.Topology.NonREqualConfigurationSpace.twoHomeomorphOrderedConfig`, `PaperLib.Topology.NonREqualConfigurationSpace.homeomorphPiOfCardLt`, `PaperLib.Topology.NonREqualConfigurationSpace.inclusionOfLe`, `PaperLib.Topology.NonREqualConfigurationSpace.reindexHomeomorph`, `PaperLib.Topology.NonREqualConfigurationSpace.mapOfEmbedding`, `PaperLib.Topology.isClosed_multiplicityDiagonal`, `PaperLib.Topology.NonREqualConfigurationSpace.isOpenEmbedding_coe`: boundary cases, filtration, functoriality, and Hausdorff openness.
- `PaperLib.Topology.tupleSubCentroid`, `PaperLib.Topology.sum_norm_sub_centroid_sq_add`, `PaperLib.Topology.sum_norm_sub_centroid_sq_le`, `PaperLib.Topology.tupleSafeDistance`, `PaperLib.Topology.tupleSafeDistance_eq_iInf_orderEmb`, `PaperLib.Topology.not_exists_forall_ofReal_norm_sub_le_of_lt_tupleSafeDistance`, `PaperLib.Topology.continuous_tupleSafeDistance`, `PaperLib.Topology.tupleSafeDistance_eq_top_iff`, `PaperLib.Topology.tupleSafeDistance_pos_iff`, `PaperLib.Topology.tupleSafeDistance_two_eq`: sub-tuple centroids, Huygens–Steiner identity, safe-distance continuity, overlap bound, positivity, and `r = 2` bridge.

**Sources**: [Björner, Lovász & Yao 1992](https://doi.org/10.1145/129712.129730), *Linear decision trees: volume estimates and topological bounds*; [Björner & Welker 1995](https://doi.org/10.1006/aima.1995.1012), *The Homology of "k-Equal" Manifolds and Related Partition Lattices*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; Engelking 1989, *General Topology*


### Orbit Configuration Spaces, Wreath-Product Coverings, and Equivariant Deck Lifts

`PaperLib.AlgebraicTopology.ConfigurationSpace.OrbitCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/OrbitCovering.lean) · 74 public theorems · 21 definitions · 1,436 lines

Given a map `p : E → X` and an index type `I`, the *covering orbit configuration space* `PaperLib.Topology.CoveringOrbitConfigurationSpace p I` consists of tuples `q : I → E` whose `p`-projections `p ∘ q : I → X` are pairwise distinct (equivalently, injective tuples lying in pairwise distinct `p`-fibers). When a group `π` acts on `E` preserving `p`-fibers, the full permutation wreath product `TauCeti.WreathProduct π I` (`(I → π) ⋊ Equiv.Perm I`) acts on the left by `(w • q) i = w.left i • q (w.right⁻¹ i)`, preserving the projected unordered configuration `q.proj : UnorderedConfigurationSpace X I`.

**Main declarations**

- `PaperLib.Topology.CoveringOrbitConfigurationSpace`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.proj`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.isOpenEmbedding_coe`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.isOpenQuotientMap_proj_of_isOpenQuotientMap`
- `PaperLib.Topology.CoveringOrbitConfigurationSpace.wreathMulAction`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.proj_wreathSMul`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.isQuotientCoveringMap_proj`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.isCoveringMap_proj`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.isCancelSMul_wreathMulAction`
- `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftHomotopy`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftHomotopy_of_homotopy`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.exists_lift_of_continuousMap`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftDeckHom`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftDeckHom_eq_of_homotopy`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftPermHom`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftPermStabilizer`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.index_liftPermStabilizer`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftFactorHom`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftFactorSetoid`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftFactorActionRel`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.liftFactorQuotientEquiv`
- `PaperLib.Topology.CoveringOrbitConfigurationSpace.enatCard_liftFactorQuotient_eq_sum_transversal`
- `PaperLib.Topology.CoveringOrbitConfigurationSpace.enatCard_liftFactorQuotient_eq_finsum`
- `PaperLib.Topology.CoveringOrbitConfigurationSpace.isQuotientCoveringMap_addCircle_coe`, `PaperLib.Topology.CoveringOrbitConfigurationSpace.exists_addCircle_fin2_orbitCovering_lifts`

**Sources**: [Cohen & Suciu 2001](https://doi.org/10.1515/form.2001.020), *Monodromy of fiber-type arrangements and orbit configuration spaces*; [Feichtner & Ziegler 2002](https://doi.org/10.1016/s0166-8641(01)00043-8), *On orbit configuration spaces of spheres*; [Fadell & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10517), *Configuration Spaces*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; Hatcher 2002, *Algebraic topology*


### Compactly Supported Normed Cutoff Translations and Ambient Point Motions on Manifolds

`PaperLib.AlgebraicTopology.ConfigurationSpace.PointMotion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/PointMotion.lean) · 42 public theorems · 5 definitions · 911 lines

Flags: 2 formalization caveats

Piecewise-affine radial cutoff profiles and compactly supported translations on real normed spaces, Banach contraction self-homeomorphisms and parametric inverse continuity on complete real normed spaces, chart-transported local ambient point-motion families on Hausdorff boundaryless topological manifolds, and simultaneous multi-point ambient motions over open neighborhoods in ordered configuration spaces.

**Main declarations**

- `PaperLib.Topology.radialCutoffProfile`, `PaperLib.Topology.lipschitzWith_radialCutoffProfile`, `PaperLib.Topology.cutoffTranslation`, `PaperLib.Topology.continuous_cutoffTranslation`, `PaperLib.Topology.lipschitzWith_radialCutoffProfile_smul`: piecewise-affine radial cutoff profile `max 0 (min 1 (2 - 2 * s / r))`, `(2 / r)`-Lipschitz regularity, and radial cutoff translations on real normed spaces.
- `PaperLib.Topology.cutoffTranslationHomeomorph`, `PaperLib.Topology.mapsTo_cutoffTranslationHomeomorph_ball`, `PaperLib.Topology.mapsTo_cutoffTranslationHomeomorph_closedBall`, `PaperLib.Topology.norm_cutoffTranslationHomeomorph_symm_sub_le`, `PaperLib.Topology.continuous_cutoffTranslationHomeomorph_eval`, `PaperLib.Topology.continuous_cutoffTranslationHomeomorph_symm_eval`: bi-Lipschitz Banach self-homeomorphisms for small displacements `‖v‖ < r / 2` and joint forward/inverse continuity over `Metric.ball 0 (r / 4) × E`.
- `PaperLib.Topology.normedPointMotionHomeomorph`, `PaperLib.Topology.normedPointMotionHomeomorph_refl`, `PaperLib.Topology.normedPointMotionHomeomorph_self`, `PaperLib.Topology.continuous_normedPointMotionHomeomorph_eval`, `PaperLib.Topology.continuous_normedPointMotionHomeomorph_symm_eval`: continuous local self-homeomorphism family moving a center `c : E` to every `z ∈ Metric.ball c (r / 4)` while fixing the exterior of `Metric.ball c r`.
- `PaperLib.Topology.exists_local_pointMotion_homeomorph`, `PaperLib.Topology.OrderedConfigurationSpace.exists_local_configMotion_homeomorph`: chart-transported single-point and simultaneous finite multi-point ambient motion families on Hausdorff boundaryless topological manifolds.

**Sources**: [Fadell & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10517), *Configuration Spaces*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Order-Free Barycentric Subdivision on Oriented Simplicial Chains

`PaperLib.AlgebraicTopology.ConfigurationSpace.SubdivOrientedChainInterop.SubdivisionBoundaryBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/SubdivOrientedChainInterop/SubdivisionBoundaryBridge.lean) · 74 public theorems · 17 definitions · 1,395 lines

Flags: 1 formalization caveat

Constructs the order-free and `[DecidableEq]`-free barycentric subdivision chain map on oriented `ℤ`-chains, bridging `TauCeti.PreAbstractSimplicialComplex.barycentricSubdivision`, `TauCeti.PreAbstractSimplicialComplex.SimplicialMap.barycentricSubdivisionMap`, and `AbstractSimplicialComplex.subdivisionSubcomplex` with `AbstractSimplicialComplex.orientedBoundary` and `orientedBoundaryLinearMap`. Vertex type `ι : Type u` is universe-polymorphic with no `[LinearOrder ι]`. Main items: `sdK`, `barycentricSubdivisionChainMap`, `barycentricSubdivision_orientedBoundary_comm`, `orientedBoundaryLinearMap_comp_zero`, `simplicialMapOrientedChain`, and `barycentricSubdivisionChainMap_naturality`.

**Public declarations** (extracted from source; the module docstring lists none)

`sdK`, `sdK_def`, `sdFlagVertex`, `sdFlagVertex_def`, `mem_sdFlagVertex_iff`, `sdFlagVertex_subset_cell`, `sdFlagVertex_card`, `sdFlagVertex_subset_of_le`, `sdFlagVertex_injective`, `sdFlagEmbedding`, `sdFlagEmbedding_def`, `sdFlagEmbedding_apply`, `mem_sdK_map_sdFlagEmbedding`, `sdFlagSimplex`, `sdFlagSimplex_def`, `sdFlagSimplex_face_val`, `sdFlagSimplex_face_injective`, `sdFlagSimplex_injective`, `sdFlagVertex_permute`, `sdFlagEmbedding_permute`, `sdFlagSimplex_permute`, `orientedSubdivisionOrdering`, `orientedSubdivisionOrdering_def`, `orientedSubdivisionOrdering_apply_sdFlagSimplex`, `orientedSubdivisionOrdering_apply_of_notMem_face`, `orientedSubdivisionOrdering_apply_ne_zero_iff`, `card_support_orientedChainEquivFinsupp_orientedSubdivisionOrdering`, `card_image_face_support_orientedSubdivisionOrdering`, `orientedSubdivisionOrdering_ne_zero`, `orientedSubdivisionOrdering_permute`, `orientedSubdivisionOrdering_of_equiv`, `orientedSubdivisionSimplex`, `orientedSubdivisionSimplex_def`, `orientedSubdivisionSimplex_ofOrdering`, `orientedSubdivisionSimplex_opposite`, `orientedSubdivisionSimplex_of_isOpposite`, `barycentricSubdivisionChainMap`, `barycentricSubdivisionChainMap_def`, `barycentricSubdivisionChainMap_elementaryChain`, `barycentricSubdivisionChainMap_elementaryChain_ofOrdering` …

**Sources**: [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*; [Munkres 2018](https://doi.org/10.1201/9780429493911), *Elements of Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Local Coefficient Cubical Chain and Kan Homotopy Bridge

`PaperLib.AlgebraicTopology.ConfigurationSpace.TwistedCubicalInterop.TwistedKanHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/TwistedCubicalInterop/TwistedKanHomotopy.lean) · 71 public theorems · 24 definitions · 1,301 lines

Bridges TauCeti's cubical chains with local coefficients (`TwistedCubicalChain`, `NormalizedTwistedCubicalChain`, `normalizedTwistedCubicalChainComplex`), TauCeti's twisted singular homology comparison (`twistedCubicalSingularHomotopyEquiv`), and Kan cubical sets (`singularCubicalSet`, `EdgeRel`, `combPiZero`).

**Public declarations** (extracted from source; the module docstring lists none)

`twistedCubicalChainConstantModuleEquiv`, `twistedCubicalChain_constantModule_equiv_ofCube`, `twistedCubicalChain_constantModule_equiv_ofSubcube`, `twistedCubicalChain_constantModule_equiv_symm_single`, `twistedCubicalChain_constantModule_equiv_comp_ofCube`, `twistedCubicalChain_constantModule_equiv_coefficientMap`, `twistedCubicalChain_constantModule_equiv_map`, `constantFunctorCocone`, `twistedCubicalChain_constantModule_equiv_augment`, `twistedCubicalChain_trivialCoeff_iso`, `twistedCubicalChain_trivialCoeff_iso_eq_constantModule`, `twistedCubicalChain_trivialCoeff_iso_ofCube`, `twistedCubicalChain_trivialCoeff_iso_ofSubcube`, `twistedCubicalChain_trivialCoeff_iso_symm_single`, `twistedCubicalChain_trivialCoeff_iso_comp_ofCube`, `twistedCubicalChain_trivialCoeff_iso_boundary`, `twistedCubicalChain_trivialCoeff_iso_symm_boundary`, `twistedCubicalChain_trivialCoeff_iso_degenerate`, `twistedCubicalChain_trivialCoeff_iso_mem_degenerate_iff`, `twistedCubicalChain_trivialCoeff_iso_map`, `normalizedTwistedCubicalChainTrivialEquiv`, `normalizedTwistedCubicalChain_trivialCoeff_equiv_mk`, `normalizedTwistedCubicalChain_trivialCoeff_equiv_ofCube`, `normalizedTwistedCubicalChain_trivialCoeff_equiv_symm_ofCube`, `normalizedTwistedCubicalChain_trivialCoeff_equiv_boundary`, `normalizedTwistedCubicalChain_trivialCoeff_equiv_map`, `normalizedTwistedCubicalChainComplexTrivialIso`, `normalizedTwistedCubicalChainComplex_trivialCoeff_iso_hom_f`, `normalizedTwistedCubicalChainComplex_trivialCoeff_iso_inv_f`, `normalizedTwistedCubicalChainComplex_trivialCoeff_iso_hom_naturality`, `normalizedTwistedCubicalChainComplexTrivialHomologyIso`, `normalizedTwistedCubical_homologyIso`, `normalizedTwistedCubical_homologyIso_hom`, `normalizedTwistedCubical_homologyIso_inv`, `twistedCubicalToSingular_comp_homotopy_hom`, `twistedSingularToCubical_comp_homotopy_hom`, `twistedCubicalToSingular_comp_chain_zero`, `twistedCubicalToSingular_comp_chain_succ`, `twistedSingularToCubical_comp_chain_zero`, `twistedSingularToCubical_comp_chain_succ` …

**Sources**: [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*; [Steenrod 1943](https://doi.org/10.2307/1969099), *Homology With Local Coefficients*; [Kan 1955](https://doi.org/10.1073/pnas.41.12.1092), *Abstract homotopy. I*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Coordinate-Free Unordered Configuration Spaces and Symmetric-Group Coverings

`PaperLib.AlgebraicTopology.ConfigurationSpace.Unordered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ConfigurationSpace/Unordered.lean) · 65 public theorems · 18 definitions · 908 lines

Given a type `X` and an indexing type `I`, the coordinate-free ordered configuration space `OrderedConfigurationSpace X I` carries a free left action of `Equiv.Perm I` by inverse-coordinate reindexing `(σ • p) i = p (σ⁻¹ i)`. This module defines the coordinate-free unordered configuration space `UnorderedConfigurationSpace X I` as the orbit quotient of `OrderedConfigurationSpace X I` by `Equiv.Perm I` with the quotient topology, and establishes its support bijection, unconditional properness, Hausdorff regular covering structure, functoriality, boundary cases, and canonical homeomorphism with `PaperLib.Sym.configSet X n`.

**Main declarations**

- `PaperLib.Topology.OrderedConfigurationSpace.instSMulPerm`, `PaperLib.Topology.OrderedConfigurationSpace.instMulActionPerm`, `PaperLib.Topology.OrderedConfigurationSpace.perm_smul_def`, `PaperLib.Topology.OrderedConfigurationSpace.perm_smul_apply`, `PaperLib.Topology.OrderedConfigurationSpace.instIsCancelSMulPerm`, `PaperLib.Topology.OrderedConfigurationSpace.instContinuousConstSMulPerm`, `PaperLib.Topology.OrderedConfigurationSpace.finHomeomorphOrderedConfigSet`: free continuous left `Equiv.Perm I`-action on `OrderedConfigurationSpace X I` and standard-arity ordered homeomorphism.
- `PaperLib.Topology.UnorderedConfigurationSpace`, `PaperLib.Topology.UnorderedConfigurationSpace.mk`, `PaperLib.Topology.UnorderedConfigurationSpace.inductionOn`, `PaperLib.Topology.UnorderedConfigurationSpace.lift`, `PaperLib.Topology.UnorderedConfigurationSpace.support`, `PaperLib.Topology.UnorderedConfigurationSpace.mk_eq_mk_iff_range_eq`, `PaperLib.Topology.UnorderedConfigurationSpace.support_ext`, `PaperLib.Topology.UnorderedConfigurationSpace.supportEquiv`, `PaperLib.Topology.UnorderedConfigurationSpace.ncard_support`, `PaperLib.Topology.UnorderedConfigurationSpace.natCard_support`, `PaperLib.Topology.UnorderedConfigurationSpace.supportFiniteEquiv`: coordinate-free unordered configuration space, orbit projection, support extensionality, and set-theoretic support bijections.
- `PaperLib.Topology.UnorderedConfigurationSpace.isOpenQuotientMap_mk`, `PaperLib.Topology.UnorderedConfigurationSpace.fiberEquiv`, `PaperLib.Topology.UnorderedConfigurationSpace.natCard_fiber`, `PaperLib.Topology.UnorderedConfigurationSpace.isClosedMap_mk`, `PaperLib.Topology.UnorderedConfigurationSpace.isProperMap_mk`, `PaperLib.Topology.UnorderedConfigurationSpace.instT2Space`, `PaperLib.Topology.UnorderedConfigurationSpace.isQuotientCoveringMap_mk`, `PaperLib.Topology.UnorderedConfigurationSpace.isCoveringMap_mk`, `PaperLib.Topology.UnorderedConfigurationSpace.isLocalHomeomorph_mk`, `PaperLib.Topology.UnorderedConfigurationSpace.isFiniteCover_mk`: unconditional open/closed/proper quotient structure, `Equiv.Perm I`-torsor fibers, Hausdorffness, and regular covering properties.
- `PaperLib.Topology.UnorderedConfigurationSpace.mapOfEmbedding`, `PaperLib.Topology.UnorderedConfigurationSpace.isEmbedding_mapOfEmbedding`, `PaperLib.Topology.UnorderedConfigurationSpace.isOpenEmbedding_mapOfEmbedding`, `PaperLib.Topology.UnorderedConfigurationSpace.congrHomeomorph`, `PaperLib.Topology.UnorderedConfigurationSpace.reindexHomeomorph`, `PaperLib.Topology.UnorderedConfigurationSpace.uniqueHomeomorph`, `PaperLib.Topology.UnorderedConfigurationSpace.finHomeomorphSymConfigSet`, `PaperLib.Topology.UnorderedConfigurationSpace.instNontrivialIntFinThree`: functoriality, boundary homeomorphisms, unconditional `PaperLib.Sym.configSet X n` bridge, and nontriviality on `ℤ`.

**Sources**: [Fadell & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10517), *Configuration Spaces*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; Hatcher 2002, *Algebraic topology*


