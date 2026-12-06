# Duality

Area `PaperLib.AlgebraicTopology.Duality` of DeepMind's PaperLib: 19 modules, 513 public theorems, 146 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EuclideanSeparation` | 8 | Euclidean Separation and Local-Cell Inclusion Isomorphism for Embedded Submanifolds |
| `GysinDimension` | 60 | Gysin Half-Dimension Theorems and Graded Indecomposables |
| `HurewiczWhitehead` | 42 | Homotopical Connectivity, the Hurewicz Commutator Kernel, and Cohomological Whitehead Invariance |
| `LefschetzDuality` | 28 | Poincaré–Lefschetz Duality and Unimodularity Modulo Torsion |
| `MayerVietorisCochain` | 3 | Cochain Lifts and Relative-Chain Splitting for Mayer–Vietoris |
| `MayerVietorisSign` | 1 | Mayer–Vietoris Compatibility for the Poincaré Duality Map |
| `ModTwoThom` | 27 | Arbitrary-Base Thom Isomorphism, Unique Mod-2 Thom Class, and Whitney Sum |
| `NoncompactPoincareDuality` | 2 | Poincaré Duality for Noncompact Oriented Manifolds |
| `PoincareDuality` | 42 | Singular Cap-Product Poincaré Duality, Betti Symmetry, and Intersection Parity |
| `PoincareDuality/MasseyMilnor` | 85 | Triple Massey Products, Milnor's Linking Invariant, and Weak Homotopy Spans |
| `PoincareDuality/ShriekPushforward/Degree` | 47 | Cohomological Orientations, Künneth Mapping Degree, Mayer–Vietoris Bounds, and Sphere Witnesses |
| `PoincareDuality/ShriekPushforward/InterCore` | 13 | Homological Transverse Intersection Product on Poincaré Duality Spaces |
| `RealCoefficients` | 6 | Real-Coefficient Singular Homology, Cohomology, and Poincaré Duality |
| `ReducedAlexander` | 27 | Reduced Alexander Duality and Flat Scalar Extension on Reduced Singular Homology |
| `RelativeCap` | 26 | Torsion-Free Quotient Functoriality and Dual Relative Cap Products |
| `SemialgebraicAlexander` | 15 | Natural Alexander Duality for Compact Semialgebraic Sets |
| `SubmanifoldCohomology` | 23 | Neighborhood-to-Compact-Support Cohomology Isomorphism for Closed Embedded Submanifolds |
| `ThomIsomorphism` | 29 | Thom Isomorphism Classes and the Gysin Long Exact Sequence |
| `ZeroSection` | 29 | Zero-Section Retraction, Nowhere-Vanishing Sections, and the Thom–Euler Cup Identity |

### Euclidean Separation and Local-Cell Inclusion Isomorphism for Embedded Submanifolds

`PaperLib.AlgebraicTopology.Duality.EuclideanSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/EuclideanSeparation.lean) · 8 public theorems · 2 definitions · 388 lines

This module applies the neighborhood-to-compact-support cohomology isomorphism of `PaperLib.AlgebraicTopology.Duality.SubmanifoldCohomology` together with reduced Alexander duality (`PaperLib.AlgebraicTopology.Duality.ReducedAlexander`) and invariance of domain (`TauCeti.AlgebraicTopology.Singular.InvarianceOfDomain`) to establish:

- **Dimension bound**: if a nonempty open subset `Ω ⊆ ℝᵏ` embeds into a finite-dimensional real normed space `E`, then `k ≤ dim_ℝ E`.
- **Euclidean separation for closed embedded open-Euclidean submanifolds**: for a closed connected subset `F ⊆ B` of a space `B ≃ₜ ℝⁿ` homeomorphic to an open subset `Ω ⊆ ℝᵏ` (`k < n`), `H~_{n-k-1}(B \ F; ℚ) ≅ ℚ`, `H~_{n-k-1}(B \ F; ℝ) ≃ₗ[ℝ] ℝ`, and `H~_q(B \ F) = 0` for all `q < n - k - 1`. In codimension one (`k = n - 1`, `1 ≤ n`), `B \ F` has exactly two connected components and is disconnected.
- **Local-cell inclusion isomorphism**: if `B₀ ⊆ B` is an open contractible subset meeting `F` in a connected set, then the inclusion `B₀ \ F ↪ B \ F` induces an isomorphism on reduced singular homology in degree `n - k - 1` (over both `ℚ` and `ℝ`).

**Main declarations**

- `AlgebraicTopology.le_finrank_of_homeomorph_open`
- `AlgebraicTopology.reducedSingularHomologyComplSubmanifoldIsoRat`
- `AlgebraicTopology.isZero_reducedSingularHomology_compl_submanifold_lt`
- `AlgebraicTopology.euclideanSeparation_submanifold`
- `AlgebraicTopology.euclideanSeparation_codimOne`
- `AlgebraicTopology.isIso_reducedSingularHomology_map_of_openCell_subset`
- `AlgebraicTopology.isIso_reducedSingularHomology_real_map_of_openCell_subset`

**Literature-linked results**

- *theorem, close match* — Dimension bound from open embeddings, vanishing of H̃_q(ℝ^n \ M; ℚ) below n - d - 1, connectedness of ℝ^n \ M in codimension ≥ 2, and Jordan–Brouwer two-component separation in codimension 1. (4 declarations; Brouwer 1911; Brouwer 1911; Alexander 1922; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Alexander 1922](https://doi.org/10.1090/s0002-9947-1922-1501206-6), *A Proof and Extension of the Jordan-Brouwer Separation Theorem*; [Brouwer 1911](https://doi.org/10.1007/bf01456846), *Beweis der Invarianz des n-dimensionalen Gebiets*; [Brouwer 1911](https://doi.org/10.1007/bf01456847), *Beweis des Jordanschen Satzes für den n-dimensionalen Raum*


### Gysin Half-Dimension Theorems and Graded Indecomposables

`PaperLib.AlgebraicTopology.Duality.GysinDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/GysinDimension.lean) · 60 public theorems · 8 definitions · 1,179 lines

This module establishes the abstract linear-algebraic and topological Gysin dimension-doubling theorems, ring-level Gysin kernel characterizations on deleted total spaces and unit sphere bundles, and the graded decomposable/indecomposable quotient API for $\mathbb{N}$-graded algebras.

**Main declarations**

- `LinearMap.finiteDimensional_of_exact_triangle`, `LinearMap.finrank_eq_two_mul_finrank_range_of_exact_triangle`: finite-dimensionality and $\dim_K W = 2 \cdot \dim_K(\mathrm{im}\,p)$ for 3-term exact triangles over any division ring.
- `DirectSum.gysinTotalMul`, `DirectSum.gysinTotalPush`, `DirectSum.range_gysinTotalMul_eq_ker_lmap`, `DirectSum.range_lmap_eq_ker_gysinTotalPush`, `DirectSum.range_gysinTotalPush_eq_ker_gysinTotalMul`, `DirectSum.finiteDimensional_of_graded_gysin`, `DirectSum.finrank_eq_two_mul_finrank_range_of_graded_gysin`: graded Gysin assembly and half-dimension theorem.
- `TauCeti.sphereBundleProjGysinDimension`, `TauCeti.ker_gysinSlitPullback_eq_bot_of_lt`, `TauCeti.range_gysinSlitPullback_eq_top_of_lt`, `TauCeti.ker_singularCohomologyRingMap_slitProj`, `TauCeti.ker_modTwoCohomologyRingMap_slitProj`, `TauCeti.ker_modTwoCohomologyRingMap_sphereBundleProj`, `TauCeti.ker_modTwoCohomologyRingMap_of_homotopyEquiv_zeroSectionCompl`, `TauCeti.finiteDimensional_singularCohomologyRing_zeroSectionCompl`, `TauCeti.finrank_singularCohomologyRing_zeroSectionCompl_eq_two_mul_finrank_range`, `TauCeti.finrank_modTwoCohomologyRing_zeroSectionCompl_eq_two_mul_finrank_range`, `TauCeti.finiteDimensional_singularCohomologyRing_sphereBundle`, `TauCeti.finrank_singularCohomologyRing_sphereBundle_eq_two_mul_finrank_range`, `TauCeti.finrank_modTwoCohomologyRing_sphereBundle_eq_two_mul_finrank_range`, `TauCeti.finrank_singularCohomologyRing_eq_two_mul_of_homotopyEquiv_zeroSectionCompl`, `TauCeti.finrank_modTwoCohomologyRing_eq_two_mul_of_homotopyEquiv_zeroSectionCompl`: topological Gysin kernel and half-dimension theorems on $E^\times$, $S(E)$, and homotopy-equivalent sphere bundles.
- `GradedAlgebra.decomposables`, `GradedAlgebra.indecomposables`, `GradedAlgebra.adjoin_eq_top_of_indecomposables_surj`, `GradedAlgebra.adjoin_eq_top_of_connected_indecomposables_surj`, `GradedAlgebra.map_graded_eq_inf_range`, `GradedAlgebra.exists_mem_graded_mul_of_mem_ideal_span_singleton`, `GradedAlgebra.eq_zero_of_mem_graded_of_mem_ideal_span_singleton_of_lt`, `GradedAlgebra.pieceMapToImage`, `GradedAlgebra.indecomposablesMapToImage`, `GradedAlgebra.bijective_indecomposablesMapToImage_of_ker_eq_span_singleton`, `GradedAlgebra.indecomposablesEquivOfKerEqSpanSingleton`: graded decomposables, generation criterion, and principal-kernel indecomposable isomorphism theorem.
- `LinearMap.exists_exact_triangle_finrank_eq_two_mul`, `LinearMap.exists_not_finrank_eq_two_mul_of_missing_exactness`, `Polynomial.X_not_mem_decomposables_monomialSubmodule`, `Polynomial.X_sq_mem_decomposables_monomialSubmodule`, `Polynomial.nontrivial_indecomposables_monomialSubmodule_one`, `Polynomial.subsingleton_indecomposables_monomialSubmodule_two`: witnesses.

**Literature-linked results**

- *theorem, close match* — Exact-triangle total-dimension identity dim E = 2 dim im(π*), injectivity of the Gysin pullback below the fiber sphere degree, graded Nakayama generation from indecomposables, and Q(B) ≅ Q(im φ) when ker φ = (e) lies in decomposables. (5 declarations; Thom 1952; Milnor & Stasheff 1974; Milnor & Moore 1965)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*


### Homotopical Connectivity, the Hurewicz Commutator Kernel, and Cohomological Whitehead Invariance

`PaperLib.AlgebraicTopology.Duality.HurewiczWhitehead` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/HurewiczWhitehead.lean) · 42 public theorems · 4 definitions · 742 lines

This module develops $n$-connectedness of topological spaces (`TopologicalSpace.IsNConnected`), its characterizations via path-connectivity, simple connectivity, and $(n + 1)$-connected terminal maps, its invariance under weak homotopy equivalences, products, and real topological vector spaces, and positive-degree singular homology vanishing up to degree $n$. Building on `TauCeti`'s degree-one and higher Hurewicz isomorphisms and Whitehead's theorem on spaces of CW type, we establish:

1. **Poincaré–Hurewicz commutator kernel and perfectness criterion**: for a path-connected space $X$, the degree-one Hurewicz homomorphism $\pi_1(X, x_0) \to H_1(X; \mathbb{Z})$ is surjective with kernel equal to the commutator subgroup $[\pi_1(X, x_0), \pi_1(X, x_0)]$, so $H_1(X; \mathbb{Z})$ vanishes if and only if $\pi_1(X, x_0)$ is perfect.
2. **Finite-range homological Hurewicz connectivity criterion**: a $1$-connected space $X$ is $n$-connected ($n \ge 1$) if and only if $H_k(X; \mathbb{Z}) = 0$ for all $2 \le k \le n$.
3. **Cohomological, cup-product, Betti, and Euler invariance of weak homotopy equivalences**: every weak homotopy equivalence preserves singular Betti numbers over division rings and induces degreewise linear isomorphisms on singular cohomology over fields without CW hypotheses; between spaces of CW type, it induces degreewise linear isomorphisms on singular cohomology with arbitrary abelian coefficients, intertwines singular Alexander–Whitney cup products, and preserves topological Euler characteristics on spaces of finite CW type.
4. **Euclidean and spherical witnesses**: Euclidean spaces $\mathbb{R}^d$ are $n$-connected for all $n$, the unit $(n + 1)$-sphere $S^{n+1} \subseteq \mathbb{R}^{n+2}$ is $n$-connected and not $(n + 1)$-connected, and the unit $0$-sphere $S^0 \subseteq \mathbb{R}^1$ is neither $0$-connected nor weakly homotopy equivalent to $\mathbb{R}$.

**Main declarations**

- `TopologicalSpace.IsNConnected`, `TopologicalSpace.isNConnected_def`, `TopologicalSpace.isNConnected_iff`, `TopologicalSpace.IsNConnected.nonempty`, `TopologicalSpace.IsNConnected.subsingleton_homotopyGroup`, `TopologicalSpace.IsNConnected.mono`: $n$-connected topological spaces and basic monotonicity.
- `TopologicalSpace.isNConnected_zero_iff_pathConnectedSpace`, `TopologicalSpace.isNConnected_one_iff_simplyConnectedSpace`, `TopologicalSpace.isNConnected_iff_const_punit_isNConnected`, `ContinuousMap.IsWeakHomotopyEquivalence.isNConnected_space_iff`, `ContinuousMap.HomotopyEquiv.isNConnected_space_iff`, `Homeomorph.isNConnected_space_iff`, `TopologicalSpace.isNConnected_prod_iff`, `TopologicalSpace.isNConnected_of_topologicalVectorSpace`, `TopologicalSpace.IsNConnected.isZero_singularHomology`: characterizations, homotopy/product invariance, and singular homology vanishing of $n$-connected spaces.
- `TauCeti.HurewiczOne.hurewicz₁_surjective`, `TauCeti.HurewiczOne.ker_hurewicz₁_eq_commutator`, `TauCeti.HurewiczOne.subsingleton_homology_one_iff_commutator_eq_top`, `TauCeti.HurewiczOne.isZero_homology_one_iff_commutator_eq_top`: surjectivity, commutator kernel, and perfectness criterion for the degree-one Hurewicz map.
- `TopologicalSpace.isNConnected_iff_forall_isZero_singularHomology`, `TopologicalSpace.isNConnected_iff_forall_subsingleton_singularHomology`, `TopologicalSpace.isNConnected_iff_forall_isZero_singularHomology_of_simplyConnectedSpace`, `TopologicalSpace.isNConnected_iff_forall_subsingleton_singularHomology_of_simplyConnectedSpace`: finite-range homological Hurewicz connectivity criteria for $1$-connected and simply connected spaces.
- `ContinuousMap.IsWeakHomotopyEquivalence.bettiNumber_eq`, `ContinuousMap.IsWeakHomotopyEquivalence.singularCohomologyFieldEquiv`, `ContinuousMap.IsWeakHomotopyEquivalence.singularCohomologyFieldEquiv_def`, `ContinuousMap.IsWeakHomotopyEquivalence.singularCohomologyFieldEquiv_apply`, `ContinuousMap.IsWeakHomotopyEquivalence.isIso_singularCohomologyMap`, `ContinuousMap.IsWeakHomotopyEquivalence.singularCohomologyLinearEquiv`, `ContinuousMap.IsWeakHomotopyEquivalence.singularCohomologyLinearEquiv_def`, `ContinuousMap.IsWeakHomotopyEquivalence.singularCohomologyLinearEquiv_apply`, `ContinuousMap.IsWeakHomotopyEquivalence.singularCohomologyLinearEquiv_symm_apply`, `ContinuousMap.IsWeakHomotopyEquivalence.singularCohomologyLinearEquiv_singularCup`, `ContinuousMap.IsWeakHomotopyEquivalence.eulerChar_eq`: unconditional Betti/field-cohomology invariance and CW-type arbitrary-coefficient cohomological, cup-product, and Euler characteristic invariance of weak homotopy equivalences.
- `TopologicalSpace.isNConnected_euclideanSpace`, `ContinuousMap.isWeakHomotopyEquivalence_of_euclideanSpace`, `ContinuousMap.isWeakHomotopyEquivalence_const_real_euclideanSpace_two`, `TopologicalSpace.isNConnected_sphere`, `TopologicalSpace.not_isNConnected_succ_sphere`, `TopologicalSpace.sphereZeroPos`, `TopologicalSpace.not_isNConnected_zero_sphere_zero`, `ContinuousMap.not_isWeakHomotopyEquivalence_const_real_sphereZeroPos`: nontrivial positive and negative witnesses on Euclidean spaces and unit spheres.

**Literature-linked results**

- *theorem, exact match* — First Hurewicz abelianization theorem H_1(X; ℤ) ≅ π_1(X)/[π_1, π_1], homological characterization of n-connectedness for simply connected spaces, and invariance of Betti numbers, cup-product cohomology, and Euler characteristic under weak homotopy equivalences. (7 declarations; Whitehead 1949; Hatcher 2002; Whitehead 1978)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; [Whitehead 1949](https://doi.org/10.1090/s0002-9904-1949-09175-9), *Combinatorial homotopy. I*


### Poincaré–Lefschetz Duality and Unimodularity Modulo Torsion

`PaperLib.AlgebraicTopology.Duality.LefschetzDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/LefschetzDuality.lean) · 28 public theorems · 14 definitions · 937 lines

Building on the torsion-free quotient equivalences and dual relative singular cap products from `PaperLib.AlgebraicTopology.Duality.RelativeCap`, this module defines `R`-oriented Poincaré–Lefschetz duality pairs (`TopPair.IsLefschetzDualityPair`), establishes unimodularity (`LinearMap.IsPerfPair`) of the induced Poincaré–Lefschetz bilinear pairing modulo torsion over principal ideal domains, and constructs unconditional positive and negative topological witnesses on compact disk pairs `(D^{n+1}, S^n)` and the unit interval pair `(I^1, ∂I^1)`.

**Main declarations**

- `TopPair.IsLefschetzDualityPair`: predicate characterizing `R`-oriented Poincaré–Lefschetz duality pairs of formal dimension `d`, with chosen `TopPair.IsLefschetzDualityPair.fundamentalClass`, cap-product `R`-linear equivalences `capRelToAbsEquiv` and `capAbsToRelEquiv`, and torsion-free quotient equivalences `capRelToAbsModTorsionEquiv` and `capAbsToRelModTorsionEquiv`.
- `AlgebraicTopology.lefschetzPairingModTorsion`, `AlgebraicTopology.lefschetzPairingModTorsionRightEquiv`, `AlgebraicTopology.lefschetzPairingModTorsionLeftEquiv`, `AlgebraicTopology.lefschetzPairingModTorsionLeftEquivOfPID`, `AlgebraicTopology.isPerfPair_lefschetzPairingModTorsion`: module-level Poincaré–Lefschetz pairing modulo torsion, explicit right and left adjoint equivalences, and unconditional unimodularity (`LinearMap.IsPerfPair`) over principal ideal domains.
- `TopPair.IsLefschetzDualityPair.lefschetzPairingModTorsion`, `TopPair.IsLefschetzDualityPair.isPerfPair_lefschetzPairingModTorsion`: topological specialization on Poincaré–Lefschetz duality pairs with projective relative homology over a principal ideal domain.
- `TauCeti.isLefschetzDualityPair_diskBoundaryPair`, `TauCeti.isLefschetzDualityPair_cubeBoundaryPair_one`, `TauCeti.isPerfPair_cubeBoundaryPair_one_int`, `TauCeti.not_isLefschetzDualityPair_cubeEmptyBoundary`: positive witnesses on `(D^{n+1}, S^n)` and `(I^1, ∂I^1)` over every commutative ring, integral unimodularity on `(I^1, ∂I^1)`, and boundary omission failure on `(I^1, ∅)` over every nontrivial commutative ring.

**Literature-linked results**

- *theorem, exact match* — Dimension vanishing above n, perfection (unimodularity) of the Lefschetz intersection pairing modulo torsion over PIDs, and verification that (D^n, S^{n-1}) is a Lefschetz duality pair. (5 declarations; Hatcher 2002; Dold 1972; Bredon 1993)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Cochain Lifts and Relative-Chain Splitting for Mayer–Vietoris

`PaperLib.AlgebraicTopology.Duality.MayerVietorisCochain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/MayerVietorisCochain.lean) · 3 public theorems · 0 definitions · 571 lines

Auxiliary chain- and cochain-level constructions used in the compatibility of the Poincaré duality cap product with the Mayer–Vietoris connecting morphisms:

- `capChain_comp_eq_zero_of_subset`: capping a chain supported in `s ⊆ t` with a cochain vanishing on `t` yields zero.
- `exists_cochain_lift_compl_mayerVietorisδ`: explicit cochain lift for the complement Mayer–Vietoris connecting morphism `H^p(X, X \ (K ∪ B); L) ⟶ H^{p+1}(X, X \ (K ∩ B); L)`.
- `isSplitMono_singularChainComplexMap_of_injective`: degreewise split monomorphism on relative singular chain complexes for injective maps preserving complements.

**Public declarations** (extracted from source; the module docstring lists none)

`capChain_comp_eq_zero_of_subset`, `exists_cochain_lift_compl_mayerVietorisδ`, `isSplitMono_singularChainComplexMap_of_injective`

**Literature-linked results**

- *theorem, narrower than source* — Cap-product vanishing on subsets where a cochain vanishes, degreewise split monomorphisms induced by injective maps on chains, and cochain-level lifts of the complementary Mayer-Vietoris connecting morphism. (3 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


### Mayer–Vietoris Compatibility for the Poincaré Duality Map

`PaperLib.AlgebraicTopology.Duality.MayerVietorisSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/MayerVietorisSign.lean) · 1 public theorems · 0 definitions · 1,269 lines

Proof of Square 3 in the Mayer–Vietoris five-lemma argument for Poincaré duality: for an oriented topological $n$-manifold $M$ covered by open subsets $U, V$ with $U \cup V = M$, the duality map $D_M \colon H^p_c(M; L) \to H_{q+1}(M; L)$ ($p + q + 1 = n$) intertwines the compactly supported Mayer–Vietoris connecting morphism $\delta_c \colon H^p_c(M; L) \to H^{p+1}_c(U \cap V; L)$ with the homology Mayer–Vietoris connecting morphism $\delta_H \colon H_{q+1}(M; L) \to H_q(U \cap V; L)$ up to the sign $(-1)^{p+1}$.

**Main results**

- In `PaperLib.AlgebraicTopology.Duality.MayerVietorisSign`:
- `dualityMap_comp_mayerVietorisδ`: the Square 3 compatibility identity $D_M \gg \delta_H = (-1)^{p+1} (\delta_c \gg D_{U \cap V})$.

**Literature-linked results**

- *theorem, exact match* — Commutation of the cap-product duality map with the compactly supported cohomology and singular homology Mayer-Vietoris connecting morphisms up to the sign (-1)^(p+1) (Hatcher 2002, Lemma 3.36). (1 declaration; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


### Arbitrary-Base Thom Isomorphism, Unique Mod-2 Thom Class, and Whitney Sum

`PaperLib.AlgebraicTopology.Duality.ModTwoThom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/ModTwoThom.lean) · 27 public theorems · 21 definitions · 1,488 lines

Extends the Thom isomorphism theorem from compact bases and rank `≥ 2` to arbitrary topological bases and all finite ranks over any field, and constructs the unique mod-`2` Thom class, Thom isomorphism, naturality, and Whitney sum formula for `TauCeti.FiniteRankBundleCore ℝ B` under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.finiteRankThomPair`, `finiteRankThomClass`, `finiteRankThomEquiv`: Thom pair, unique mod-`2` Thom class, and mod-`2` Thom isomorphism for finite-rank real bundles.
- `PaperLib.AlgebraicTopology.finiteRankPullbackThomPairMap`, `finiteRankIsoThomPairIso`, `whitneySumThomPairIso`: induced Thom pair morphisms for pullbacks, isomorphisms, and `⊕`.

**Main results**

- `PaperLib.AlgebraicTopology.isThomIsoClass_of_isThomClass`: arbitrary-base Thom isomorphism over any field and in all finite ranks.
- `PaperLib.AlgebraicTopology.finiteRankThomClass_pullback`, `finiteRankThomClass_iso`, `finiteRankThomClass_whitneySum`: pullback naturality, isomorphism invariance, and Whitney sum.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of the mod-2 Thom class for finite-rank real vector bundles over finite-dimensional paracompact Hausdorff bases, pullback naturality, and the Whitney sum cross-product formula u_{E₁ ×_B E₂} = Δ*(u_{E₁} × u_{E₂}). (5 declarations; Thom 1952; Milnor & Stasheff 1974)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*


### Poincaré Duality for Noncompact Oriented Manifolds

`PaperLib.AlgebraicTopology.Duality.NoncompactPoincareDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/NoncompactPoincareDuality.lean) · 2 public theorems · 8 definitions · 1,356 lines

General Poincaré duality for arbitrary (not necessarily compact, not necessarily second-countable) Hausdorff oriented topological $n$-manifolds without boundary (Hatcher, Theorem 3.35), together with vanishing of compactly supported singular cohomology in degrees strictly greater than $n$ and pullback of homological orientations along local homeomorphisms.

**Main definitions**

- In `PaperLib.AlgebraicTopology.Duality.NoncompactPoincareDuality`:
- `dualityIso`: canonical isomorphism $D_M \colon H^p_c(M; L) \xrightarrow{\sim} H_q(M; L)$ for $p + q = n$ on any Hausdorff oriented $n$-manifold $M$.
- `homologicalOrientationComapOfIsLocalHomeomorph`: pullback of a homological orientation along a local homeomorphism between Hausdorff manifolds modelled on the same finite-dimensional space.

**Main results**

- In `PaperLib.AlgebraicTopology.Duality.NoncompactPoincareDuality`:
- `isZero_compactSupportCohomology_of_gt`: $H^p_c(M; L) = 0$ for every $p > n$ on a Hausdorff topological $n$-manifold $M$ without boundary.
- `bijective_dualityMap`: bijectivity of the duality map $D_M \colon H^p_c(M; L) \xrightarrow{\sim} H_q(M; L)$ for $p + q = n$ on any Hausdorff oriented $n$-manifold $M$.

**Literature-linked results**

- *theorem, exact match* — Noncompact Poincare duality H^p_c(M; L) ~= H_q(M; L) for p + q = n on oriented Hausdorff n-manifolds, vanishing of H^p_c(M; L) for p > n, and homological orientation pullback along local homeomorphisms. (4 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


### Singular Cap-Product Poincaré Duality, Betti Symmetry, and Intersection Parity

`PaperLib.AlgebraicTopology.Duality.PoincareDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/PoincareDuality.lean) · 42 public theorems · 7 definitions · 922 lines

This module formulates Poincaré duality directly in terms of the singular Alexander–Whitney cap product on a topological space $M$ over a commutative ring $R$ and develops its unconditional homological, Betti-number, cohomological intersection-pairing, Euler-characteristic, and $4r$-dimensional signature-parity consequences, together with closed sphere witnesses across all positive dimensions and non-compact or wrong-dimension counterexamples.

**Main declarations**

- `TopCat.singularCapWith`: the $R$-linear cap-product evaluation homomorphism $(- \frown \mu) : H^p(X; R) \to H_q(X; R)$ for $p + q = n$ and $\mu \in H_n(X; R)$, with unitality `TopCat.singularCapWith_constSingularCocycle_one`, cap–cup associativity `TopCat.singularCapWith_assoc`, Kronecker adjointness `TopCat.singularKronecker_singularCapWith`, and the projection formula `TopCat.singularHomologyMap_singularCapWith`.
- `TopologicalSpace.IsPoincareDualitySpace`: predicate (implemented as a `Prop`-valued typeclass) asserting that a topological space $M$ admits a fundamental class $\mu \in H_n(M; R)$ such that capping with $\mu$ is bijective whenever $p + q = n$ and both $H_k(M; R)$ and $H^k(M; R)$ vanish for $k > n$, with `TopologicalSpace.fundamentalClass`, `TopologicalSpace.poincareCapEquiv`, and `TopologicalSpace.poincareCapSubEquiv`.
- `TopCat.singularIntersectionPairing`: the cohomological intersection pairing $\mathcal{I}_\mu(\alpha, \beta) = \langle \alpha \smile \beta, \mu \rangle$, together with Betti symmetry (`TopologicalSpace.IsPoincareDualitySpace.bettiNumber_eq_of_add_eq`, `TopologicalSpace.IsPoincareDualitySpace.bettiNumber_eq_sub`), high-degree vanishing (`TopologicalSpace.IsPoincareDualitySpace.bettiNumber_eq_zero_of_gt`), and perfect-pairing unimodularity over fields (`TopCat.isPerfPair_singularIntersectionPairing`, `TopologicalSpace.IsPoincareDualitySpace.isPerfPair_singularIntersectionPairing`, `TopologicalSpace.IsPoincareDualitySpace.isPerfPair_singularIntersectionPairing_of_finiteCWType`).
- `AlgebraicTopology.truncatedEulerChar`: the truncated alternating Betti sum $\chi_n(M; K) = \sum_{k = 0}^n (-1)^k b_k(M; K)$, its agreement with `TauCeti.eulerChar` on spaces of finite CW type (`TopologicalSpace.IsPoincareDualitySpace.eulerChar_eq_truncatedEulerChar`), reflection (`TopologicalSpace.IsPoincareDualitySpace.truncatedEulerChar_eq_neg_one_pow_mul`), odd-dimensional vanishing (`TopologicalSpace.IsPoincareDualitySpace.truncatedEulerChar_eq_zero_of_odd`, `TopologicalSpace.IsPoincareDualitySpace.eulerChar_eq_zero_of_odd`), even middle-degree decomposition and modulo-two congruence (`TopologicalSpace.IsPoincareDualitySpace.truncatedEulerChar_two_mul`, `TopologicalSpace.IsPoincareDualitySpace.truncatedEulerChar_two_mul_emod_two`), and $4r$-dimensional signature parity (`TopologicalSpace.IsPoincareDualitySpace.signature_emod_two_eq_truncatedEulerChar`, `TopologicalSpace.IsPoincareDualitySpace.signature_emod_two_eq_eulerChar`).
- `TopologicalSpace.isPoincareDualitySpace_punit`, `TopologicalSpace.isPoincareDualitySpace_sphere_succ`, `TopologicalSpace.not_compactSpace_real`, `TopologicalSpace.not_isPoincareDualitySpace_one_real`, `TopologicalSpace.not_isPoincareDualitySpace_two_sphere_one`: positive witnesses over arbitrary commutative rings on `PUnit` and `TopCat.sphere (m + 1)` and negative witnesses on $\mathbb{R}$ and on the compact nontrivial circle `TopCat.sphere 1`.

**Literature-linked results**

- *theorem, exact match* — Bijectivity of the Poincaré cap product, complementary Betti number equality b_k = b_{n-k}, nondegeneracy of the intersection pairing over fields, vanishing of χ(X) in odd formal dimensions, and congruence σ(X) ≡ χ(X) (mod 2) in dimension 4m. (5 declarations; Spivak 1967; Hatcher 2002; Bredon 1993)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Spivak 1967](https://doi.org/10.1016/0040-9383(67)90016-x), *Spaces satisfying Poincaré duality*


### Triple Massey Products, Milnor's Linking Invariant, and Weak Homotopy Spans

`PaperLib.AlgebraicTopology.Duality.PoincareDuality.MasseyMilnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/PoincareDuality/MasseyMilnor.lean) · 85 public theorems · 24 definitions · 1,218 lines

Secondary cohomological operations, link-exterior evaluations, and topological weak homotopy span constructions underlying Poincaré and Alexander–Lefschetz duality, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. `PaperLib.GradedRing.IsDegreeOneDifferential` on $\mathbb{N}$-graded rings, bridged from `TauCeti.IsDGAlgebra`, with triple Massey homogeneity, the $2$-cocycle theorem, and coset indeterminacy in `PaperLib.GradedRing.masseyIndeterminacy`.
2. `PaperLib.GradedRing.IsLinkExteriorEval` and `PaperLib.GradedRing.milnorTripleLinking` over arbitrary `[AddCommGroup M]`, kernel indeterminacy characterization, defining-pair invariance, skew reversal, `PaperLib.GradedRing.cupTripleEval` vanishing, `PaperLib.ExteriorAlgebra.liftGradedDerivation`, and the integral Heisenberg nilmanifold witness (`milnorTripleLinking = (-2 : ℤ) ≠ 0`).
3. Genuine topological weak homotopy spans (`PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.singularHomologyIso`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.spanSingularHomologyMap`) with universal factorization, identity, roof composition, homotopy invariance, and `[Nontrivial R]` Euclidean/sphere witnesses, plus `PaperLib.Set.coverFiberGlue`, `PaperLib.Set.IsGluingCover`, `PaperLib.LinearMap.IsTreePathMap`, and `PaperLib.LinearMap.treeLiftChain`.

**Main definitions**

- `PaperLib.GradedRing.IsDegreeOneDifferential`, `PaperLib.GradedRing.instGradedMonoidNatCast`, `PaperLib.GradedRing.degreeOneCocycles`, `PaperLib.GradedRing.IsTripleMasseyPair`, `PaperLib.GradedRing.tripleMasseyCochain`, `PaperLib.GradedRing.masseyIndeterminacy`, `PaperLib.GradedRing.IsLinkExteriorEval`, `PaperLib.GradedRing.milnorTripleLinking`, `PaperLib.GradedRing.cupTripleEval`.
- `PaperLib.ExteriorAlgebra.liftGradedDerivation`, `PaperLib.ExteriorAlgebra.heisenbergDiff`, `PaperLib.ExteriorAlgebra.heisenbergLinkEval`.
- `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.singularHomologyIso`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.spanSingularHomologyMap`, `PaperLib.Set.coverFiberGlue`, `PaperLib.Set.IsGluingCover`, `PaperLib.LinearMap.IsTreePathMap`, `PaperLib.LinearMap.treeLiftChain`.

**Main results**

- `PaperLib.GradedRing.isDegreeOneDifferential_of_isDGAlgebra`, `PaperLib.GradedRing.IsTripleMasseyPair.tripleMasseyCochain_mem_two`, `PaperLib.GradedRing.IsTripleMasseyPair.d_tripleMasseyCochain`, `PaperLib.GradedRing.IsTripleMasseyPair.tripleMasseyCochain_sub_mem_masseyIndeterminacy`: triple Massey $2$-cocycle theorem and indeterminacy coset structure.
- `PaperLib.GradedRing.isLinkExteriorEval_iff_masseyIndeterminacy_le_ker`, `PaperLib.GradedRing.IsLinkExteriorEval.milnorTripleLinking_eq_of_isTripleMasseyPair`, `PaperLib.GradedRing.milnorTripleLinking_swap_of_skew`, `PaperLib.GradedRing.IsTripleMasseyPair.cupTripleEval_eq_zero`: defining-pair invariance, skew-reversal symmetry, and primary cup-form vanishing.
- `PaperLib.ExteriorAlgebra.eq_liftGradedDerivation`, `PaperLib.ExteriorAlgebra.isDegreeOneDifferential_liftGradedDerivation_iff`, `PaperLib.ExteriorAlgebra.milnorTripleLinking_heisenberg`, `PaperLib.ExteriorAlgebra.milnorTripleLinking_heisenberg_ne_zero`: graded derivations on exterior algebras and the integral Heisenberg witness (`-2 ≠ 0`).
- `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.comp_singularHomologyMap_eq_iff`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.spanSingularHomologyMap_roof_comp`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.spanSingularHomologyMap_comp_of_homotopic`: universal factorization, roof composition, and homotopy invariance of weak homotopy spans.
- `PaperLib.Set.IsGluingCover.surjective_fst_coverFiberGlue`, `PaperLib.LinearMap.treeLiftChain_eq_sum_step`, `PaperLib.LinearMap.map_treeLiftChain_eq_zero`: fiber-gluing projection surjectivity and closed cyclic tree-path $1$-cycles.

**Literature-linked results**

- *theorem, close match* — Cocycle property of the triple Massey cochain, well-definedness modulo Massey indeterminacy, and independence of Milnor's triple linking number from choices of bounding 1-cochains on a link exterior. (4 declarations; Milnor 1957; O’Neill 1979)

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Milnor 1957](https://doi.org/10.1515/9781400879915-022), *Isotopy of links*; [O’Neill 1979](https://doi.org/10.1090/s0002-9947-1979-0521692-6), *Higher order Massey products and links*


### Cohomological Orientations, Künneth Mapping Degree, Mayer–Vietoris Bounds, and Sphere Witnesses

`PaperLib.AlgebraicTopology.Duality.PoincareDuality.ShriekPushforward.Degree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/PoincareDuality/ShriekPushforward/Degree.lean) · 47 public theorems · 4 definitions · 593 lines

This module develops three reusable components of Poincaré duality degree and rank theory on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers:

1. **Cohomological orientations and Künneth mapping degree factorization** (`PaperLib.LinearEquiv.orientationClass`, `PaperLib.LinearEquiv.reverseOrientation`, `PaperLib.LinearEquiv.mappingDegree`, `PaperLib.LinearEquiv.kunnethOrientation`): orientation equivalences $\varphi : H \simeq_R R$, scalar mapping degree, unit-degree rigidity, Künneth tensor orientations, multiplicative degree factorization, and cylinder cross-section degree-$1$ descent.
2. **Mayer–Vietoris vanishing-intersection and pair-sequence complement rank bounds**: injectivity and finite-free `Module.finrank` bounds (`PaperLib.LinearMap.injective_of_ker_le_range_of_eq_zero`, `PaperLib.LinearMap.finrank_add_le_of_ker_le_range_of_eq_zero`, `PaperLib.LinearMap.sum_finrank_le_of_ker_le_range_of_eq_zero`), and four-term exact pair-sequence rank bounds over division rings (`PaperLib.LinearMap.finrank_range_add_one_eq_of_exact_pair_top`, `PaperLib.LinearMap.one_le_of_exact_pair_top`, `PaperLib.LinearMap.add_one_le_add_finrank_of_exact_four`).
3. **Non-vacuity and non-tautology witnesses on `TopCat.sphere (m + 1)`**: `[Nontrivial R]` positive and negative witnesses for `TopologicalSpace.poincareShriek`, `TopologicalSpace.poincareDualClass`, and `PaperLib.LinearEquiv.mappingDegree`.

**Main definitions**

- `PaperLib.LinearEquiv.orientationClass`, `PaperLib.LinearEquiv.reverseOrientation`, `PaperLib.LinearEquiv.mappingDegree`, `PaperLib.LinearEquiv.kunnethOrientation`: cohomological orientations, orientation reversal, scalar mapping degree, and Künneth tensor orientations.

**Main results**

- `PaperLib.LinearEquiv.mappingDegree_comp`, `PaperLib.LinearEquiv.isUnit_mappingDegree_of_linearEquiv`, `PaperLib.LinearEquiv.mappingDegree_kunneth`, `PaperLib.LinearEquiv.mappingDegree_cylinder`, `PaperLib.LinearEquiv.mappingDegree_eq_one_of_cylinder`: functoriality, unit rigidity, multiplicative Künneth degree factorization, and cylinder degree-$1$ descent.
- `PaperLib.LinearMap.injective_of_ker_le_range_of_eq_zero`, `PaperLib.LinearMap.finrank_add_le_of_ker_le_range_of_eq_zero`, `PaperLib.LinearMap.sum_finrank_le_of_ker_le_range_of_eq_zero`, `PaperLib.LinearMap.finrank_range_add_one_eq_of_exact_pair_top`, `PaperLib.LinearMap.one_le_of_exact_pair_top`, `PaperLib.LinearMap.add_one_le_add_finrank_of_exact_four`: Mayer–Vietoris vanishing-intersection and exact pair-sequence complement rank bounds.
- `PaperLib.TopologicalSpace.bijective_poincareShriek_id_sphere`, `PaperLib.TopologicalSpace.poincareDualClass_id_sphere_ne_zero`, `PaperLib.TopologicalSpace.poincareShriek_id_sphere_ne_zero`, `PaperLib.TopologicalSpace.poincareShriek_const_sphere_top_eq_zero`, `PaperLib.TopologicalSpace.not_injective_poincareShriek_const_sphere_zero`, `PaperLib.TopologicalSpace.poincareDualClass_const_sphere_eq_zero`, `PaperLib.LinearEquiv.exists_mappingDegree_eq_one_and_neg_one`: positive and negative sphere shriek and mapping-degree witnesses on `TopCat.sphere (m + 1)`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Homological Transverse Intersection Product on Poincaré Duality Spaces

`PaperLib.AlgebraicTopology.Duality.PoincareDuality.ShriekPushforward.InterCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/PoincareDuality/ShriekPushforward/InterCore.lean) · 13 public theorems · 1 definitions · 312 lines

This module develops the homological transverse intersection product `PaperLib.TopologicalSpace.poincareIntersection` on an $R$-oriented Poincaré duality space `[IsPoincareDualitySpace R n M]` over a commutative ring $R$, transporting `TopCat.singularCup` across `TopologicalSpace.poincareCapEquiv` to obtain $H_k(M; R) \to_R H_l(M; R) \to_R H_m(M; R)$ ($p + k = n$, $q + l = n$, $(p + q) + m = n$), together with direct cap-product evaluation, two-sided unitality of `TopologicalSpace.fundamentalClass`, Koszul codimension graded commutativity, odd-codimension self-intersection torsion/vanishing, and associativity, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.TopologicalSpace.poincareIntersection`: homological transverse intersection product on `[IsPoincareDualitySpace R n M]`.

**Main results**

- `PaperLib.TopologicalSpace.poincareIntersection_poincareCapEquiv`, `PaperLib.TopologicalSpace.poincareCapEquiv_symm_poincareIntersection`, `PaperLib.TopologicalSpace.poincareIntersection_eq_singularCapWith`: Poincaré duality intertwining and direct cap-product evaluation.
- `PaperLib.TopologicalSpace.poincareCapEquiv_symm_fundamentalClass`, `PaperLib.TopologicalSpace.poincareIntersection_fundamentalClass_left`, `PaperLib.TopologicalSpace.poincareIntersection_fundamentalClass_right`: two-sided unitality of `TopologicalSpace.fundamentalClass`.
- `PaperLib.TopologicalSpace.poincareIntersection_comm`, `PaperLib.TopologicalSpace.poincareIntersection_comm_of_even_mul`, `PaperLib.TopologicalSpace.two_smul_poincareIntersection_self_eq_zero_of_odd`, `PaperLib.TopologicalSpace.poincareIntersection_self_eq_zero_of_odd`, `PaperLib.TopologicalSpace.poincareIntersection_assoc`: Koszul codimension graded commutativity, odd-codimension self-intersection vanishing, and associativity.

**Sources**: [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Real-Coefficient Singular Homology, Cohomology, and Poincaré Duality

`PaperLib.AlgebraicTopology.Duality.RealCoefficients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/RealCoefficients.lean) · 6 public theorems · 8 definitions · 891 lines

This module establishes the canonical `ℤ`-linear equivalences identifying singular homology and cohomology with real coefficients viewed over `ℤ` and over `ℝ`, proves naturality on homology and compatibility with the Alexander–Whitney singular cap product, defines the real fundamental class of an oriented closed manifold in `H_n(M; ℝ)` over `ℝ`, proves its degree-scaling law under continuous maps, and derives real-coefficient Poincaré duality for closed oriented manifolds under standard Lean axioms.

**Main definitions**

- `PaperLib.RealHomology.realCoeffHomologyEquiv`: canonical `ℤ`-linear equivalence identifying `H_n(X; ℝ)` over `ℤ` and over `ℝ`.
- `PaperLib.RealHomology.realCoeffCohomologyEquiv`: canonical `ℤ`-linear equivalence identifying `H^p(X; ℤ → ℝ)` over `ℤ` and `H^p(X; ℝ)` over `ℝ`.
- `PaperLib.RealHomology.realCoeffFundamentalClass`: the real fundamental class of `(M, o)` in `H_n(M; ℝ)` over `ℝ`.

**Main results**

- `PaperLib.RealHomology.realCoeffHomologyEquiv_apply_naturality`: naturality of `realCoeffHomologyEquiv` under morphisms of simplicial sets `f : X ⟶ Y`.
- `PaperLib.RealHomology.realCoeffFundamentalClass_def`: explicit unfolding of `realCoeffFundamentalClass`.
- `PaperLib.RealHomology.map_realCoeffFundamentalClass_eq_degree_smul`: pushforward of `realCoeffFundamentalClass` along a continuous map scales by `oM.degree oN hE f`.
- `PaperLib.RealHomology.realCoeffHomologyEquiv_singularCap`: compatibility of `realCoeffHomologyEquiv` and `realCoeffCohomologyEquiv` with `TopCat.singularCap`.
- `PaperLib.RealHomology.bijective_singularCapWith_realCoeffFundamentalClass`: Poincaré duality for closed oriented manifolds with real coefficients under standard Lean axioms.

**Literature-linked results**

- *theorem, narrower than source* — Proved under standard Lean axioms (Hatcher, Algebraic Topology, 2002, Theorem 3.30). Real-coefficient Poincare duality for compact Hausdorff oriented n-manifolds: capping with realCoeffFundamentalClass o hE is bijective in all complementary degrees p + q = n, deduced from NoncompactPoincareDuality.bijective_dualityMap, compact-support comparison on compact spaces, and cap-product change-of-scalars compatibility. (1 declaration; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


### Reduced Alexander Duality and Flat Scalar Extension on Reduced Singular Homology

`PaperLib.AlgebraicTopology.Duality.ReducedAlexander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/ReducedAlexander.lean) · 27 public theorems · 12 definitions · 738 lines

Extends `AlgebraicGeometry.alexanderDualityIso` to all `p < dim_ℝ E` (including codimension one `p = dim_ℝ E - 1`) landing in `TauCeti.reducedSingularHomologyFunctor`, proves open-inclusion naturality and contractible vanishing, proves commutation of reduced singular homology with homology-preserving coefficient functors and flat scalar extensions (including `ℚ → ℝ`), and gives connected-component separation corollaries with concrete witnesses on `ℝ \ {0}` and `ℝ`.

**Main declarations**

- `AlgebraicTopology.reducedAlexanderDualityIsoOfAdd`, `AlgebraicTopology.reducedAlexanderDualityIso`, `AlgebraicTopology.reducedAlexanderDualityIso_hom_naturality`, `AlgebraicTopology.isZero_nbhdCohomology_closedCompactify_compl_of_contractible`.
- `AlgebraicTopology.reducedSingularHomologyIsoOfComp`, `AlgebraicTopology.extendScalarsSelfIso`, `AlgebraicTopology.reducedSingularHomologyExtendScalarsIso`, `AlgebraicTopology.reducedSingularHomologyRatToRealIso`.
- `AlgebraicTopology.isZero_reducedSingularHomology_real_of_rat`, `AlgebraicTopology.isIso_reducedSingularHomology_real_of_rat`, `AlgebraicTopology.nonempty_linearEquiv_real_of_iso_rat`, `AlgebraicTopology.natCard_connectedComponents_eq_two_of_iso_rat_zero`.

**Literature-linked results**

- *theorem, exact match* — Degree-zero and positive-degree naturality of reduced Alexander duality, acyclicity of the compactified complement of a contractible open subset, and two-component separation when H̃_0(X; ℚ) ≅ ℚ. (4 declarations; Alexander 1922; Dold 1972; Spanier 1981)

**Sources**: [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Alexander 1922](https://doi.org/10.1090/s0002-9947-1922-1501206-6), *A Proof and Extension of the Jordan-Brouwer Separation Theorem*


### Torsion-Free Quotient Functoriality and Dual Relative Cap Products

`PaperLib.AlgebraicTopology.Duality.RelativeCap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/RelativeCap.lean) · 26 public theorems · 7 definitions · 501 lines

This module establishes functoriality and linear-dual identifications on quotients of modules modulo their torsion submodules (`Submodule.torsion`), and constructs the right relative Alexander–Whitney singular cap product `H^p(X; R) × H_d(X, A; R) → H_q(X, A; R)` (`TopPair.rightSingularCap`) alongside the left relative cap product (`TopPair.singularCap`) on topological pairs `(X, A)`.

**Main declarations**

- `LinearMap.quotientTorsion`, `LinearEquiv.quotientTorsion`: functorial descent of `R`-linear maps and `R`-linear equivalences to quotients modulo `Submodule.torsion`.
- `Submodule.quotientTorsionLinearMapEquiv`, `LinearMap.quotientTorsionPairing`: identification of `R`-linear maps into a torsion-free module over an integral domain with linear maps on the torsion-free quotient, and canonical descent of bilinear pairings modulo torsion.
- `TopPair.rightSingularCap`: right relative singular cap product along `TopPair.rightAlexanderWhitneyDiagonal`, together with compatibility with `TopCat.singularCap`, naturality along maps of pairs, the degree-zero unit law (`TopPair.rightSingularCap_unit`), and Kronecker adjointness (`TopPair.rightSingularCap_comp_singularKronecker`) against `TopPair.singularCup`.
- `TopPair.leftSingularCapWith`, `TopPair.rightSingularCapWith`: evaluation of the left and right relative cap products on a fixed relative homology class `μ ∈ H_d(X, A; R)`.

**Literature-linked results**

- *theorem, exact match* — Naturality, unit normalization, and Kronecker-pairing compatibility ⟨β, [X, A] ⌢ α⟩ = ⟨α ⌣ β, [X, A]⟩ of the relative singular cap product. (4 declarations; Dold 1972; Spanier 1981)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Natural Alexander Duality for Compact Semialgebraic Sets

`PaperLib.AlgebraicTopology.Duality.SemialgebraicAlexander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/SemialgebraicAlexander.lean) · 15 public theorems · 5 definitions · 918 lines

This module establishes:

1. Semialgebraicity and compactness of the underlying space of a finite geometric simplicial complex in Euclidean space, via semialgebraicity of convex hulls of finite sets.
2. Identification of neighborhood cohomology with singular cohomology for compact semialgebraic subsets `A ⊆ EuclideanSpace ℝ (Fin n)`, both in Euclidean space and on its one-point sphere compactification `AlgebraicGeometry.SphereComp`.
3. Finite-dimensionality of `H~_0(Aᶜ; ℚ)` and `H_{n - 1}(A; ℚ)`, and a natural isomorphism `H_{n - 1}(A; ℚ) ≅ Dual ℚ (H~_0(Aᶜ; ℚ))` for `1 ≤ n` and compact semialgebraic `A`, natural with respect to inclusions `A' ⊆ A`.

**Main declarations**

- `AlgebraicTopology.isSemialgebraic_convexHull_finset`
- `AlgebraicTopology.isSemialgebraic_preimage_toLp_simplicialComplex_space`
- `AlgebraicTopology.isCompact_simplicialComplex_space`
- `AlgebraicTopology.nbhdToSingularCohomology`
- `AlgebraicTopology.isIso_nbhdToSingularCohomology`
- `AlgebraicTopology.closedCompactifyNbhdToSingularIso`
- `AlgebraicTopology.finite_connectedComponents_compl_of_isSemialgebraic`
- `AlgebraicTopology.finiteDimensional_reducedSingularHomology_zero_compl`
- `AlgebraicTopology.finiteDimensional_singularHomology_of_isCompact_isSemialgebraic`
- `AlgebraicTopology.semialgebraicAlexanderDualityIso`
- `AlgebraicTopology.semialgebraicAlexanderDualityIso_naturality`

**Literature-linked results**

- *theorem, close match* — Tautness isomorphism Ȟ^q(K) ≅ H^q(K), finiteness of homology and complement connected components, and naturality of semialgebraic Alexander duality. (4 declarations; Bochnak, Coste & Roy 1998; Dold 1972)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Neighborhood-to-Compact-Support Cohomology Isomorphism for Closed Embedded Submanifolds

`PaperLib.AlgebraicTopology.Duality.SubmanifoldCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/SubmanifoldCohomology.lean) · 23 public theorems · 12 definitions · 1,485 lines

For a closed subset `F ⊆ E` of a finite-dimensional real normed space `E` homeomorphic to an open subset `Ω ⊆ ℝᵏ` (`k < dim_ℝ E`), this module constructs the canonical natural restriction morphism from relative neighborhood cohomology in `SphereComp E` to compactly supported cohomology of open subsets `W ⊆ Ω`, and proves that it is an isomorphism in every degree for every open `W ⊆ Ω` via a four-step bootstrap (Euclidean boxes, Mayer–Vietoris five lemma, finite unions of boxes, and directed unions).

**Main declarations**

- `AlgebraicTopology.submanifoldImage`, `AlgebraicTopology.compactifySubmanifoldMap`, `AlgebraicTopology.nbhdToCompactSupportMap`, `AlgebraicTopology.nbhdCohomologyRes_comp_nbhdToCompactSupportMap`.
- `AlgebraicTopology.isIso_nbhdCohomologyRes_of_excision`, `AlgebraicTopology.isZero_compactSupportCohomology_of_gt`, `AlgebraicTopology.closedCompactify_union`, `AlgebraicTopology.closedCompactify_inter`.
- `AlgebraicTopology.isIso_nbhdToCompactSupportMap`.

**Literature-linked results**

- *theorem, close match* — Excision invariance of neighborhood cohomology, vanishing of compactly supported cohomology H^q_c(M; R) above dim M, and the isomorphism Ȟ^q(M_∞, {∞}; R) ≅ H^q_c(M; R) for closed topological submanifolds of ℝ^n. (3 declarations; Dold 1972; Bredon 1993; Whitney 1936)

**Sources**: [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Whitney 1936](https://doi.org/10.2307/1968482), *Differentiable Manifolds*


### Thom Isomorphism Classes and the Gysin Long Exact Sequence

`PaperLib.AlgebraicTopology.Duality.ThomIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/ThomIsomorphism.lean) · 29 public theorems · 6 definitions · 583 lines

Building on the zero-section deformation retraction, nowhere-vanishing section obstructions, and Thom–Euler cup-product identity in `PaperLib.AlgebraicTopology.Duality.ZeroSection`, this module introduces Thom isomorphism classes (`TauCeti.IsThomIsoClass`), constructs the three morphisms of the Gysin long exact sequence (`TauCeti.gysinCupEuler`, `TauCeti.gysinSlitPullback`, `TauCeti.gysinConnecting`) with exactness proved at all three positions, and establishes rank-zero Thom isomorphism and non-vanishing Euler class witnesses contrasted against positive-rank trivial bundles over `Circle`.

**Main declarations**

- `TauCeti.IsThomIsoClass`, `TauCeti.IsThomIsoClass.thomLinearEquiv`: Thom isomorphism classes for a `K`-module `M` and their bundled $K$-linear equivalences $H^p(B; M) \simeq_K H^m(E, E^\times; M)$.
- `TauCeti.gysinCupEuler`, `TauCeti.gysinSlitPullback`, `TauCeti.gysinConnecting`: the three Gysin sequence morphisms in `ModuleCat K`.
- `TauCeti.gysin_exact_base`, `TauCeti.gysin_exact_slit`, `TauCeti.gysin_exact_connecting`: exactness of the Gysin long exact sequence at $H^m(B; M)$, $H^n(E^\times; M)$, and $H^q(B; M)$.
- `TauCeti.trivialRankZeroThomClass`, `TauCeti.isThomIsoClass_trivialRankZeroThomClass`, `TauCeti.eulerClass_trivialRankZeroThomClass_ne_zero`, `TauCeti.eulerClass_trivialRankZeroThomClass_circle_int_ne_zero`, `TauCeti.eulerClass_trivial_circle_fin_one_eq_zero`: rank-zero Thom isomorphism and non-vanishing Euler class witnesses alongside positive-rank vanishing on `Circle`.

**Literature-linked results**

- *theorem, exact match* — Identification of the Thom restriction with cup-product by the Euler class e(E) = s*(j*(u)) and exactness of the Gysin sequence ⋯ → H^k(B) →^{⌣ e} H^{k+r}(B) →^{π₀*} H^{k+r}(E \ 0) →^δ H^{k+1}(B) → ⋯ at all three joints. (5 declarations; Thom 1952; Milnor & Stasheff 1974; Bott & Tu 1982)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*


### Zero-Section Retraction, Nowhere-Vanishing Sections, and the Thom–Euler Cup Identity

`PaperLib.AlgebraicTopology.Duality.ZeroSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Duality/ZeroSection.lean) · 29 public theorems · 3 definitions · 512 lines

For a real vector bundle $\pi : E \to B$ with model fiber $F$, zero section $\zeta : B \to E$, and Thom pair $(E, E^\times)$ (`TauCeti.thomPair F E`), this module constructs the fiberwise radial zero-section homotopy equivalence $B \simeq_{\mathrm{h}} E$ (`Bundle.zeroSectionHomotopyEquiv`), the induced mutual-inverse singular cohomology isomorphisms `TauCeti.thomPairProjCohomologyEquiv`, nowhere-vanishing continuous sections (`Bundle.HasNowhereVanishingSection`) on trivial and direct-sum stabilized bundles, the Thom–Euler cup-product identity $\zeta^*(j^*(\Phi_u(a))) = a \smile e(u)$ (`TauCeti.eulerClass_thomMap_eq_singularCup`), and the resulting primary Euler obstruction and stabilization vanishing theorems.

**Main declarations**

- `Bundle.zeroSectionHomotopyEquiv`: homotopy equivalence $B \simeq_{\mathrm{h}} E$ via the zero section and bundle projection.
- `TauCeti.thomPairProjCohomologyEquiv`: $k$-linear singular cohomology equivalence $H^n(B; R, M) \simeq_k H^n(E; R, M)$ with forward map $\pi^*$ and inverse $\zeta^*$.
- `Bundle.HasNowhereVanishingSection`: existence of a continuous nowhere-vanishing section, with `Bundle.hasNowhereVanishingSection_trivial`, `Bundle.hasNowhereVanishingSection_prod_trivial`, `Bundle.not_hasNowhereVanishingSection_rankZero`, and positive/negative `Circle` witnesses.
- `TauCeti.eulerClass_thomMap_eq_singularCup`: the Thom–Euler cup-product identity $\zeta^*(j^*(\Phi_u(a))) = a \smile e(u)$.
- `TauCeti.eulerClass_eq_zero_of_hasNowhereVanishingSection`, `TauCeti.not_hasNowhereVanishingSection_of_eulerClass_ne_zero`, `TauCeti.eulerClass_prod_trivial_eq_zero`: primary Euler obstruction and stabilization vanishing.

**Literature-linked results**

- *theorem, exact match* — Vanishing of the Euler class e(E) = 0 for any vector bundle admitting a nowhere-vanishing continuous section (in particular when splitting off a trivial positive-rank summand). (5 declarations; Milnor & Stasheff 1974; Bott & Tu 1982; Thom 1952)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Thom 1952](https://doi.org/10.24033/asens.998), *Espaces fibrés en sphères et carrés de Steenrod*


