# Plumbing

Area `PaperLib.LowDimTopology.Plumbing` of DeepMind's PaperLib: 17 modules, 769 public theorems, 131 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 7 | Shared Plumbing-Graph Extensionality, $\mathrm{Spin}^c$, Neighbor-Sum, and `A₂` Helpers |
| `ChainSymmetry` | 88 | Translation and Conjugation Symmetries of Lattice Homology |
| `CorrectionTerm` | 74 | Rational Covector Pairing, Absolute Maslov Grading, and the Lattice `d`-Invariant |
| `CyclicMonodromy` | 72 | Projective Hirzebruch–Jung Fractions, Cyclic Monodromy, and Toric Polygon Rays |
| `DiscriminantGroup/Basic` | 54 | Integral Lattice Models, Boundary First Homology, and Unimodularity of Plumbings |
| `DiscriminantGroup/BlowUp` | 14 | Neumann Blow-Up Bijections on Plumbing $\mathrm{Spin}^c$ Orbits |
| `DiscriminantGroup/SpinCOrbits` | 28 | Torsion $\mathrm{Spin}^c$ Orbits, Conjugation, and `E₈`/`A₂` Plumbing Witnesses |
| `DisjointUnion/Basic` | 41 | Disjoint Unions of Plumbing Graphs: Forms, $\mathrm{Spin}^c$ Orbits, and Weights |
| `DisjointUnion/CubeProduct` | 26 | Product Plumbing Cubes, Face Exponents, and Maslov Degree Additivity |
| `DisjointUnion/ExternalProduct` | 18 | External Chain Product, Leibniz Rule, and Homology Cross Product |
| `FundamentalCycle/Basic` | 33 | Antinef Cone and Artin's Fundamental Cycle on Plumbing Lattices |
| `FundamentalCycle/Examples` | 32 | All-Ones Genus Formula and Concrete Plumbing Witnesses |
| `FundamentalCycle/Rationality` | 38 | Laufer's Computation Sequence, Lattice Submodularity, and Rational Plumbings |
| `HirzebruchJung` | 81 | Laplacian Dominance, Hirzebruch–Jung Continued Fractions, and Linear Plumbings |
| `HirzebruchJungDuality` | 43 | Hirzebruch–Jung Duality, the Brieskorn–Hirzebruch Dedekind Identity, and Star-Shaped Plumbings |
| `Relabeling` | 54 | Vertex Relabeling Equivalences for Plumbing Graphs and Lattice Homology |
| `WeightSublevelHomology` | 66 | Weight-Sublevel Filtration and Lattice Homology Colimit Bridge |

### Shared Plumbing-Graph Extensionality, $\mathrm{Spin}^c$, Neighbor-Sum, and `A₂` Helpers

`PaperLib.LowDimTopology.Plumbing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/Basic.lean) · 7 public theorems · 0 definitions · 118 lines

This module consolidates foundational `TauCeti.PlumbingGraph` lemmas shared across the `PaperLib.LowDimTopology.Plumbing` modules:

1. **Extensionality (`TauCeti.PlumbingGraph.ext`)**: two plumbing graphs on the same vertex type agree when their underlying simple graphs and framing weight functions agree.
2. **Explicit $\mathrm{Spin}^c$-equivalence characterizations (`TauCeti.PlumbingGraph.isSpinCEquivalent_iff`, `TauCeti.PlumbingGraph.spinCSetoid_equiv_iff`, `TauCeti.PlumbingGraph.characteristicOrbit_eq_mk`)**: exposes the lattice-orbit definition of `PlumbingGraph.IsSpinCEquivalent`, the setoid relation of `PlumbingGraph.spinCSetoid`, and the quotient-class presentation of `PlumbingGraph.characteristicOrbit`.
3. **Adjacency indicator sums (`TauCeti.PlumbingGraph.sum_ite_adj_const`)**: summing a constant `c` over vertices adjacent to `i` equals `degree i • c` in any additive commutative monoid.
4. **Framing weights of `A₂` (`TauCeti.a2Plumbing_weight`)**: every vertex of `TauCeti.a2Plumbing` has framing weight `-2`, mirroring `TauCeti.e8Plumbing_weight`.

**Main declarations**

- `TauCeti.PlumbingGraph.ext`, `TauCeti.PlumbingGraph.ext_iff`: extensionality for `PlumbingGraph V` in `toSimpleGraph` and `weight`.
- `TauCeti.PlumbingGraph.isSpinCEquivalent_iff`: explicit lattice-translation characterization of `PlumbingGraph.IsSpinCEquivalent`.
- `TauCeti.PlumbingGraph.spinCSetoid_equiv_iff`: identification of `PlumbingGraph.spinCSetoid` equivalence with `PlumbingGraph.IsSpinCEquivalent`.
- `TauCeti.PlumbingGraph.characteristicOrbit_eq_mk`: identification of `PlumbingGraph.characteristicOrbit` with `Quotient.mk P.spinCSetoid`.
- `TauCeti.PlumbingGraph.sum_ite_adj_const`: constant adjacency indicator sum equals `P.toSimpleGraph.degree i • c`.
- `TauCeti.a2Plumbing_weight`: `a2Plumbing.weight v = -2` for all `v : Fin 2`.

**Sources**: [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.185), *On the Floer homology of plumbed three-manifolds*


### Translation and Conjugation Symmetries of Lattice Homology

`PaperLib.LowDimTopology.Plumbing.ChainSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/ChainSymmetry.lean) · 88 public theorems · 19 definitions · 1,025 lines

This module develops the lattice-translation and antipodal-reflection symmetries of Némethi's characteristic-two plumbing-lattice chain complex and its homology over `𝔽₂[U]`:

1. **Cube equivalences (`TauCeti.PlumbingCube`)**: `translate` (`(x, S) ↦ (x + m, S)`) and involutive `reflect` (`(x, S) ↦ (-x - ∑_{v ∈ S} E_v, S)` with vertex set `-C.vertices`), their interaction with cubical dimension, vertices, lower/upper faces, cube weights under `k + 2 A m` and `P.conjugate k`, and lower/upper face `U`-exponents.
2. **Chain equivalences (`TauCeti.PlumbingChain`, `TauCeti.PlumbingGraph`)**: `𝔽₂[U]`-linear automorphisms `translateChainEquiv`, `translateDegreeEquiv`, `reflectChainEquiv`, and `reflectDegreeEquiv`, intertwining `P.latticeDifferential`, `P.latticeDifferentialDegree`, and `P.latticeAugmentation`.
3. **Categorical chain-complex and homology isomorphisms (`TauCeti.PlumbingGraph`)**: `Spin^c`-orbit invariance (`IsSpinCEquivalent.latticeChainComplexIso`, `latticeChainHomologyIso`, `latticeShortComplexIso`, `latticeHomologyIso`) and `Spin^c` conjugation symmetry (`latticeChainComplexConjugateIso`, `latticeChainHomologyConjugateIso`, `latticeShortComplexConjugateIso`, `latticeHomologyConjugateIso`), with concrete `[Nontrivial]` witnesses on `TauCeti.a2Plumbing`.

**Main declarations**

- `TauCeti.PlumbingCube.translate`, `TauCeti.PlumbingCube.reflect`, `TauCeti.PlumbingCube.characteristicWeight_add_two_mulVec_eq_sub`, `TauCeti.PlumbingCube.characteristicWeight_conjugate_reflect`
- `TauCeti.PlumbingChain.translateChainEquiv`, `TauCeti.PlumbingChain.translateDegreeEquiv`, `TauCeti.PlumbingChain.reflectChainEquiv`, `TauCeti.PlumbingChain.reflectDegreeEquiv`
- `TauCeti.PlumbingGraph.IsSpinCEquivalent.translationVector`, `TauCeti.PlumbingGraph.IsSpinCEquivalent.latticeChainComplexIso`, `TauCeti.PlumbingGraph.IsSpinCEquivalent.latticeChainHomologyIso`, `TauCeti.PlumbingGraph.IsSpinCEquivalent.latticeHomologyIso`
- `TauCeti.PlumbingGraph.latticeChainComplexConjugateIso`, `TauCeti.PlumbingGraph.latticeChainHomologyConjugateIso`, `TauCeti.PlumbingGraph.latticeHomologyConjugateIso`, `TauCeti.PlumbingGraph.nontrivial_latticeHomology`, `TauCeti.a2ShiftedCanonicalCharacteristic`, `TauCeti.a2NonSelfConjugateCharacteristic`

**Literature-linked results**

- *theorem, exact match* — Cube-translation chain isomorphism showing that Némethi's F_2[U]-valued lattice complex and homology depend only on the Spin^c equivalence class [k] mod 2 A(Z^V). (7 declarations; Némethi 2008)
- *theorem, exact match* — Involutive antipodal reflection of plumbing cubes inducing a chain and homology isomorphism between characteristic covectors k and -k over F_2[U]. (7 declarations; Némethi 2008)

**Sources**: [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.185), *On the Floer homology of plumbed three-manifolds*


### Rational Covector Pairing, Absolute Maslov Grading, and the Lattice `d`-Invariant

`PaperLib.LowDimTopology.Plumbing.CorrectionTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/CorrectionTerm.lean) · 74 public theorems · 6 definitions · 1,022 lines

Flags: 3 formalization caveats

This module develops the rational inverse intersection pairing on covectors of a finite plumbing lattice, proves determinant sign reversal and orthogonal covector-square splitting under Neumann's vertex and edge blow-up moves, defines the Ozsváth–Szabó–Némethi lattice correction term (`d`-invariant) and establishes its invariance under $\mathrm{Spin}^c$ equivalence, conjugation, and Neumann blow-ups on negative-definite plumbings, lifts the relative Maslov grading to the absolute $\mathbb{Q}$-valued Maslov grading locating the minimal `U`-tower generator of lattice homology in exact degree `dInvariant`, and computes closed-form values for the empty plumbing, the negative-definite $E_8$ plumbing (Poincaré homology sphere), and negative-framing one-vertex lens space plumbings.

**Main declarations**

- `PlumbingGraph.covectorPairing`, `PlumbingGraph.covectorSquare`: the rational inverse intersection pairing $\langle k, \ell \rangle_{A^{-1}} \in \mathbb{Q}$ and covector square $k^2 \in \mathbb{Q}$ defined via the adjugate and determinant of `intersectionMatrix`.
- `PlumbingGraph.covectorPairing_eq_dotProduct_inv_mulVec`, `PlumbingGraph.covectorPairing_mulVec_right`, `PlumbingGraph.covectorSquare_mulVec`, `PlumbingGraph.IsNegativeDefinite.covectorSquare_nonpos`, `PlumbingGraph.IsNegativeDefinite.covectorSquare_eq_zero_iff`, `PlumbingGraph.covectorSquare_add_two_mulVec`: inverse-matrix realization, Poincaré-dual evaluation, negative definiteness on covectors, and $(k + 2 A m)^2 = k^2 - 8 \chi_k(m)$.
- `PlumbingGraph.det_intersectionMatrix_blowUpVertex`, `PlumbingGraph.det_intersectionMatrix_blowUpEdge`, `PlumbingGraph.covectorPairing_blowUpCovectorEquiv`, `PlumbingGraph.covectorSquare_blowUpCovectorEquiv`, `PlumbingGraph.covectorPairing_blowUpEdgeCovectorEquiv`, `PlumbingGraph.covectorSquare_blowUpEdgeCovectorEquiv`: exact determinant sign reversal $\det \widehat{A} = -\det A$ and orthogonal covector splittings under vertex and edge blow-ups.
- `PlumbingGraph.dInvariant`, `PlumbingGraph.orbitDInvariant`, `PlumbingGraph.dInvariant_eq_of_isSpinCEquivalent`, `PlumbingGraph.dInvariant_conjugate`, `PlumbingGraph.dInvariant_blowUpCharacteristic`, `PlumbingGraph.dInvariant_blowUpEdgeCharacteristic`: the lattice correction term, its descent to $\mathrm{Spin}^c$ orbits, conjugation symmetry, and Neumann blow-up invariance.
- `PlumbingCube.absMaslovDegree`, `PlumbingCube.absMaslovDegree_add_two_mulVec`, `PlumbingCube.absMaslovDegree_mk_empty_le_dInvariant`, `PlumbingCube.absMaslovDegree_mk_empty_eq_dInvariant_iff`, `PlumbingGraph.exists_tower_generator_absMaslovDegree_eq_dInvariant`: the absolute $\mathbb{Q}$-valued Maslov grading, its simultaneous $\mathrm{Spin}^c$ shift invariance, and the realization of `dInvariant` as the exact degree of a free `𝔽₂[U]`-tower generator.
- `PlumbingGraph.dInvariant_of_isEmpty`, `PlumbingGraph.e8Plumbing_dInvariant_canonical`, `PlumbingGraph.oneVertexPlumbing_dInvariant`, `PlumbingGraph.oneVertexPlumbing_neg_two_dInvariant_canonical`, `PlumbingGraph.oneVertexPlumbing_neg_two_dInvariant_two`: closed-form evaluations on $S^3$, the Poincaré homology sphere ($d = 2$), and lens spaces $L(-w, 1)$ ($1/4$ and $-1/4$ on $\mathbb{RP}^3$).

**Literature-linked results**

- *theorem, exact match* — Ozsváth–Szabó–Némethi lattice correction term d(P, k) = (k^2 + |V|)/4 - 2 inf χ_k and its invariance under Spin^c equivalence, conjugation, and Neumann blow-ups. (7 declarations; Ozsváth & Szabó 2003)
- *theorem, exact match* — Combinatorial blow-up invariance of the lattice correction term on negative-definite plumbing graphs. (3 declarations; Némethi 2005)
- *theorem, exact match* — Absolute rational Maslov grading on plumbing cubes locating a minimal U-tower generator of lattice homology in exact degree dInvariant. (4 declarations; Némethi 2008)

**Sources**: [Ozsváth & Szabó 2003](https://doi.org/10.1016/s0001-8708(02)00030-0), *Absolutely graded Floer homologies and intersection forms for four-manifolds with boundary*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.185), *On the Floer homology of plumbed three-manifolds*; [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Némethi 2005](https://doi.org/10.2140/gt.2005.9.991), *On the Ozsvath-Szabo invariant of negative definite plumbed 3-manifolds*


### Projective Hirzebruch–Jung Fractions, Cyclic Monodromy, and Toric Polygon Rays

`PaperLib.LowDimTopology.Plumbing.CyclicMonodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/CyclicMonodromy.lean) · 72 public theorems · 7 definitions · 754 lines

This module develops three interconnected tools in the lattice and plumbing geometry of cyclic chains of rational curves, torus-bundle monodromies, and toric four-manifold moment polygons:

1. **Projective Hirzebruch–Jung minus-continued fractions and blowup stabilization**: extending the rational minus-continued fraction `hjFraction` to the one-point compactification `OnePoint ℚ` (`ℚ ∪ {∞}`) via `hjDenom` and `hjProjectiveEval l = slopeValue (minusContinuant l, hjDenom l)`. This accommodates arbitrary integer sequences (including zero and negative entries), establishes coprimality of numerator and denominator, characterizes vanishing (`hjProjectiveEval l = 0 ↔ minusContinuant l = 0`), proves trailing-zero blowdown contraction `hjProjectiveEval (l ++ [c, 0]) = hjProjectiveEval l`, and proves Neumann edge-blowup stabilization in both sign conventions (`[c₁ + 1, 1, c₂ + 1]` preserving `hjMatrix` and `[c₁ - 1, -1, c₂ - 1]` negating `hjMatrix`, both preserving `hjProjectiveEval`).
2. **Pinwheel monodromy matrices and the general cyclic continued fraction criterion**: defining the unimodular step matrix `pinwheelStepMatrix a = [[a, 1], [-1, 0]]`, the involution `hjConjMatrix = diag(1, -1)` conjugating `pinwheelStepMatrix a` to `hjStepMatrix a`, and the cyclic monodromy product `pinwheelMonodromy l = (l.reverse.map pinwheelStepMatrix).prod` (matching `ϑₖ ∘ ⋯ ∘ ϑ₁` and equal to `(hjMatrix l).transpose`). For every nonempty integer list `l`, `pinwheelMonodromy l ∈ {1, -1}` holds if and only if `minusContinuant l.dropLast = 0 ∧ minusContinuant l.tail = 0`, and if and only if every cyclic rotation satisfies `hjProjectiveEval ((l.rotate r).dropLast) = (0 : ℚ)`. Concrete examples verify the Symington 3-fold `[-1, -1, -1]`, the McDuff–Symington 4-fold `[0, 0, 0, 0]`, the alternating 4-fold `[-1, -2, -1, -2]`, and the non-trivial monodromy `[1, 0, 0]`.
3. **Orlik–Raymond toric polygon ray determinant calculus**: defining the sign-invariant triple determinant `orlikRaymondSelfInt u v w = det(u, v) * det(v, w) * det(u, w)` via `symplecticProd`, proving Cramer's linear relation `symplecticProd v w • u + symplecticProd u v • w = symplecticProd u w • v` and the smooth-fan relation `symplecticProd u v • u + symplecticProd v w • w = orlikRaymondSelfInt u v w • v`, deriving the vanishing and equal-isotropy rule (`u = w ∨ u = -w`), and verifying the Hirzebruch surface `𝔽₂` example `[(1, -1), (0, 1), (1, -1), (2, -1)]` with self-intersections `-2, 0, 2, 0`.

**Main declarations**

- `TauCeti.hjDenom`, `TauCeti.hjMatrix_one_zero`, `TauCeti.isCoprime_minusContinuant_hjDenom`, `TauCeti.hjProjectiveEval`, `TauCeti.hjProjectiveEval_eq_zero_iff`: projective Hirzebruch–Jung continued fractions on `OnePoint ℚ` and vanishing characterization.
- `TauCeti.minusContinuant_append_zero`, `TauCeti.hjDenom_append_zero`, `TauCeti.hjProjectiveEval_append_zero`, `TauCeti.hjStepMatrix_blowup_one`, `TauCeti.hjStepMatrix_blowup_neg_one`, `TauCeti.hjMatrix_blowup_one`, `TauCeti.hjMatrix_blowup_neg_one`, `TauCeti.hjProjectiveEval_blowup_one`, `TauCeti.hjProjectiveEval_blowup_neg_one`: trailing-zero contraction and Neumann edge-blowup stabilization.
- `TauCeti.pinwheelStepMatrix`, `TauCeti.hjConjMatrix`, `TauCeti.pinwheelMonodromy`, `TauCeti.det_pinwheelMonodromy`, `TauCeti.pinwheelMonodromy_eq_transpose_hjMatrix`, `TauCeti.hjConjMatrix_mul_pinwheelMonodromy`, `TauCeti.pinwheelMonodromy_eq_pm_one_iff_hjMatrix`: pinwheel step matrices, conjugation/transpose bridges to `hjMatrix`, and `±1` equivalence.
- `TauCeti.hjMatrix_eq_pm_one_iff_two_continuants`, `TauCeti.hjMatrix_eq_pm_one_iff_forall_rotate_hjProjectiveEval`, `TauCeti.pinwheelMonodromy_eq_pm_one_iff_forall_rotate`: general cyclic continued fraction monodromy criterion and rotation invariance.
- `TauCeti.pinwheelMonodromy_symington_threefold`, `TauCeti.pinwheelMonodromy_mcduff_symington_fourfold`, `TauCeti.pinwheelMonodromy_alternating_fourfold`, `TauCeti.pinwheelMonodromy_not_pm_one_witness`: concrete cyclic monodromy examples.
- `TauCeti.orlikRaymondSelfInt`, `TauCeti.symplecticProd_cramer`, `TauCeti.orlikRaymondSelfInt_linear_relation`, `TauCeti.orlikRaymondSelfInt_eq_zero_iff`, `TauCeti.eq_neg_mul_smul_of_orlikRaymondSelfInt_eq_zero`, `TauCeti.eq_or_eq_neg_of_orlikRaymondSelfInt_eq_zero`, `TauCeti.orlikRaymondSelfInt_hirzebruch_two`: Orlik–Raymond ray determinant calculus, equal-isotropy rule, and `𝔽₂` example.

**Literature-linked results**

- *theorem, close match* — Characterization of cyclic integer sequences whose pinwheel / Hirzebruch–Jung monodromy equals ±I across all cyclic rotations. (3 declarations; Evans & Smith 2018)
- *theorem, exact match* — Orlik–Raymond determinant formula for the self-intersection number determined by three consecutive primitive edge-isotropy vectors in Z^2. (5 declarations; Orlik & Raymond 1970)

**Sources**: [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Symington 2003](https://doi.org/10.1090/pspum/071/2024634), *Four dimensions from two in symplectic topology*; [Evans & Smith 2018](https://doi.org/10.2140/gt.2018.22.1143), *Markov numbers and Lagrangian cell complexes in the complex projective plane*; [Orlik & Raymond 1970](https://doi.org/10.1090/s0002-9947-1970-0268911-3), *Actions of the Torus on 4-Manifolds. I*


### Integral Lattice Models, Boundary First Homology, and Unimodularity of Plumbings

`PaperLib.LowDimTopology.Plumbing.DiscriminantGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/DiscriminantGroup/Basic.lean) · 54 public theorems · 13 definitions · 639 lines

For a finite plumbing graph `P : PlumbingGraph V`, the symmetric integer intersection matrix `P.intersectionMatrix` equips `V → ℤ` with the intersection bilinear form `P.intersectionForm`. This module bridges `TauCeti.PlumbingGraph` with `TauCeti.IntegralLattice`, defines the algebraic boundary first homology module `P.BoundaryH1`, identifies it with the discriminant group of `P.negatedIntegralLattice`, and establishes a seven-way characterization of unimodularity:

1. **Integral lattice models:** constructs `P.integralLattice` and `P.negatedIntegralLattice` on `V → ℚ` via `IntegralLattice.ofGramMatrix (Pi.basisFun ℚ V)`, identifies their Gram matrices, restricted integral forms, determinants, and discriminants, and proves exact equivalences for `P.IsNegativeDefinite` and `P.intersectionMatrix.det ≠ 0`.
2. **Boundary first homology, discriminant groups, and unimodularity:** defines `P.intersectionRange` and `P.BoundaryH1 = (V → ℤ) ⧸ P.intersectionRange`, builds explicit isomorphisms `P.BoundaryH1 ≃ₗ[ℤ] P.negatedIntegralLattice.DiscriminantGroup` and `P.BoundaryH1 ≃+ P.negatedIntegralLattice.DiscriminantGroup` when `P.intersectionMatrix.det ≠ 0`, proves `Nat.card P.BoundaryH1 = P.intersectionMatrix.det.natAbs`, and establishes a seven-way `List.TFAE` equivalence for `P.IsUnimodular`.

**Main declarations**

- `TauCeti.PlumbingGraph.integralLattice`, `TauCeti.PlumbingGraph.negatedIntegralLattice`, `TauCeti.PlumbingGraph.integralLatticeBasis`, `TauCeti.PlumbingGraph.negatedIntegralLatticeBasis`, `TauCeti.PlumbingGraph.integralLatticeEquiv`, `TauCeti.PlumbingGraph.negatedIntegralLatticeEquiv`.
- `TauCeti.PlumbingGraph.isNegativeDefinite_iff_isPosDef_negatedIntegralLattice`, `TauCeti.PlumbingGraph.isNegativeDefinite_iff_isNegDef_integralLattice`, `TauCeti.PlumbingGraph.det_intersectionMatrix_ne_zero_iff_nondegenerate_negatedIntegralLattice`.
- `TauCeti.PlumbingGraph.intersectionRange`, `TauCeti.PlumbingGraph.BoundaryH1`, `TauCeti.PlumbingGraph.mkBoundaryH1`.
- `TauCeti.PlumbingGraph.boundaryH1LinearEquivDiscriminantGroup`, `TauCeti.PlumbingGraph.boundaryH1AddEquivDiscriminantGroup`, `TauCeti.PlumbingGraph.IsNegativeDefinite.boundaryH1AddEquivDiscriminantGroup`, `TauCeti.PlumbingGraph.natCard_boundaryH1_of_det_ne_zero`, `TauCeti.PlumbingGraph.IsNegativeDefinite.natCard_boundaryH1`.
- `TauCeti.PlumbingGraph.IsUnimodular`, `TauCeti.PlumbingGraph.isUnimodular_tfae`.

**Literature-linked results**

- *theorem, exact match* — Boundary first homology Z^V / A(Z^V), canonical isomorphism with the discriminant group of the negated intersection lattice, order |det A|, and seven-way unimodularity equivalence. (7 declarations; Nikulin 1980)

**Sources**: [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Mumford 1961](https://doi.org/10.1007/bf02698717), *The topology of normal singularities of an algebraic surface and a criterion for simplicity*


### Neumann Blow-Up Bijections on Plumbing $\mathrm{Spin}^c$ Orbits

`PaperLib.LowDimTopology.Plumbing.DiscriminantGroup.BlowUp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/DiscriminantGroup/BlowUp.lean) · 14 public theorems · 5 definitions · 560 lines

For a finite plumbing graph `P : PlumbingGraph V`, Neumann vertex blow-ups `P.blowUpVertex v` and edge blow-ups `P.blowUpEdge u v h` preserve the plumbed boundary three-manifold and hence induce canonical bijections on torsion $\mathrm{Spin}^c$ orbits `P.characteristicOrbits`.

**Main definitions**

- `PaperLib.LowDimTopology.Plumbing.unblowUpVertexCharacteristic`: restriction of a characteristic covector of `P.blowUpVertex v` along `blowUpCovectorEquiv v`.
- `PaperLib.LowDimTopology.Plumbing.unblowUpEdgeCharacteristic`: restriction of a characteristic covector of `P.blowUpEdge u v h` along `blowUpEdgeCovectorEquiv u v`.
- `PaperLib.LowDimTopology.Plumbing.blowUpVertexCharacteristicOrbitsEquiv`: explicit bijection `P.characteristicOrbits ≃ (P.blowUpVertex v).characteristicOrbits`.
- `PaperLib.LowDimTopology.Plumbing.blowUpEdgeCharacteristicOrbitsEquiv`: explicit bijection `P.characteristicOrbits ≃ (P.blowUpEdge u v h).characteristicOrbits`.

**Main results**

- `PaperLib.LowDimTopology.Plumbing.unblowUpVertexCharacteristic_blowUpCharacteristic`, `PaperLib.LowDimTopology.Plumbing.unblowUpEdgeCharacteristic_blowUpEdgeCharacteristic`: total-transform restriction is left inverse to characteristic blow-up lifting.
- `PaperLib.LowDimTopology.Plumbing.isSpinCEquivalent_blowUpCharacteristic_neg_one`, `PaperLib.LowDimTopology.Plumbing.isSpinCEquivalent_blowUpCharacteristic_iff`: $\mathrm{Spin}^c$-equivalence reduction and descent for vertex blow-ups.
- `PaperLib.LowDimTopology.Plumbing.isSpinCEquivalent_blowUpEdgeCharacteristic_neg_one`, `PaperLib.LowDimTopology.Plumbing.isSpinCEquivalent_blowUpEdgeCharacteristic_iff`: $\mathrm{Spin}^c$-equivalence reduction and descent for edge blow-ups.

**Sources**: [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### Torsion $\mathrm{Spin}^c$ Orbits, Conjugation, and `E₈`/`A₂` Plumbing Witnesses

`PaperLib.LowDimTopology.Plumbing.DiscriminantGroup.SpinCOrbits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/DiscriminantGroup/SpinCOrbits.lean) · 28 public theorems · 6 definitions · 417 lines

For a finite plumbing graph `P : PlumbingGraph V`, characteristic covectors modulo twice the image of `P.intersectionMatrix` form `P.characteristicOrbits` (indexing torsion $\mathrm{Spin}^c$ structures on the plumbed boundary three-manifold when `P` is negative definite).

**Main declarations**

- `TauCeti.PlumbingGraph.characteristicVectorEquiv`, `TauCeti.PlumbingGraph.boundaryH1EquivCharacteristicOrbits`, `TauCeti.PlumbingGraph.natCard_characteristicOrbits_of_det_ne_zero`, `TauCeti.PlumbingGraph.IsNegativeDefinite.natCard_characteristicOrbits`, `TauCeti.PlumbingGraph.IsUnimodular.uniqueCharacteristicOrbits`.
- `TauCeti.PlumbingGraph.conjugateOrbit`, `TauCeti.PlumbingGraph.conjugateOrbitEquiv`, `TauCeti.PlumbingGraph.conjugateOrbit_characteristicOrbit_eq_self_iff`, `TauCeti.PlumbingGraph.conjugateOrbit_boundaryH1EquivCharacteristicOrbits_eq_self_iff`.
- `TauCeti.e8Plumbing_intersectionMatrix_det`, `TauCeti.e8Plumbing_isUnimodular`, `TauCeti.e8Plumbing_subsingleton_boundaryH1`, `TauCeti.e8Plumbing_natCard_characteristicOrbits`, `TauCeti.instUniqueCharacteristicOrbitsE8Plumbing`, `TauCeti.a2Plumbing_intersectionMatrix_det`, `TauCeti.a2Plumbing_not_isUnimodular`, `TauCeti.a2Plumbing_natCard_boundaryH1`, `TauCeti.a2Plumbing_natCard_characteristicOrbits`, `TauCeti.a2Plumbing_nontrivial_characteristicOrbits`.

**Literature-linked results**

- *theorem, exact match* — Affine BoundaryH1-torsor parametrization of characteristic covector orbits Char(P) / 2 A(Z^V), cardinality |det A|, uniqueness for unimodular plumbings, and conjugation involution. (7 declarations; Ozsváth & Szabó 2003)

**Sources**: [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.185), *On the Floer homology of plumbed three-manifolds*


### Disjoint Unions of Plumbing Graphs: Forms, $\mathrm{Spin}^c$ Orbits, and Weights

`PaperLib.LowDimTopology.Plumbing.DisjointUnion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/DisjointUnion/Basic.lean) · 41 public theorems · 5 definitions · 580 lines

Geometrically, the disjoint union `P₁.disjointUnion P₂ : PlumbingGraph (V₁ ⊕ V₂)` of two finite plumbing graphs models the boundary connected sum $X(P_1) \natural X(P_2)$ of the plumbed four-manifolds and the oriented connected sum $Y(P_1) \# Y(P_2)$ of their plumbed three-manifold boundaries. Building on the vertex-relabeling equivalences in `PaperLib.LowDimTopology.Plumbing.Relabeling`, this module develops:

1. **Disjoint union (`PlumbingGraph.disjointUnion`) and monoidal structure**: coproduct plumbing graphs with zero cross edges and sum framings, commutativity (`map_sumComm_disjointUnion`), associativity (`map_sumAssoc_disjointUnion`), and empty-plumbing unit laws.
2. **Block-diagonal splitting of matrices, forms, definiteness, and determinants**: `intersectionMatrix_disjointUnion` via `Matrix.fromBlocks`, determinant multiplicativity, orthogonal splitting of `intersectionForm` along `LinearEquiv.sumArrowLequivProdArrow`, and the exact equivalence `(P₁.disjointUnion P₂).IsNegativeDefinite ↔ P₁.IsNegativeDefinite ∧ P₂.IsNegativeDefinite`.
3. **Splitting of characteristic covectors, $\mathrm{Spin}^c$ orbits, and weights**: `characteristicVectorsDisjointUnionEquiv`, `characteristicOrbitsDisjointUnionEquiv`, pointwise additivity of `characteristicWeight`, and `sInfCharacteristicWeight_disjointUnion` on negative-definite plumbings.

**Main declarations**

- `TauCeti.PlumbingGraph.disjointUnion`, `TauCeti.PlumbingGraph.emptyPlumbing`, `TauCeti.PlumbingGraph.map_sumCongr_disjointUnion`, `TauCeti.PlumbingGraph.map_sumComm_disjointUnion`, `TauCeti.PlumbingGraph.map_sumAssoc_disjointUnion`, `TauCeti.PlumbingGraph.map_emptySum_disjointUnion`, `TauCeti.PlumbingGraph.map_sumEmpty_disjointUnion`: disjoint union of plumbing graphs and symmetric monoidal laws up to canonical relabeling.
- `TauCeti.PlumbingGraph.intersectionMatrix_disjointUnion`, `TauCeti.PlumbingGraph.det_intersectionMatrix_disjointUnion`, `TauCeti.PlumbingGraph.det_neg_intersectionMatrix_disjointUnion`, `TauCeti.PlumbingGraph.intersectionForm_disjointUnion`, `TauCeti.PlumbingGraph.intersectionForm_disjointUnion_eq_sumArrowLequivProdArrow`, `TauCeti.PlumbingGraph.isNegativeDefinite_disjointUnion_iff`: block-diagonal intersection matrix, determinant multiplicativity, orthogonal form splitting, and negative-definiteness characterization.
- `TauCeti.PlumbingGraph.sumElimCharacteristic`, `TauCeti.PlumbingGraph.characteristicVectorsDisjointUnionEquiv`, `TauCeti.PlumbingGraph.characteristicOrbitsDisjointUnionEquiv`, `TauCeti.PlumbingGraph.characteristicWeight_disjointUnion_sumElim`, `TauCeti.PlumbingGraph.sInfCharacteristicWeight_disjointUnion`: product decomposition of characteristic covectors and $\mathrm{Spin}^c$ orbits, weight additivity, and minimal-weight additivity on negative-definite plumbings.

**Sources**: [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*


### Product Plumbing Cubes, Face Exponents, and Maslov Degree Additivity

`PaperLib.LowDimTopology.Plumbing.DisjointUnion.CubeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/DisjointUnion/CubeProduct.lean) · 26 public theorems · 4 definitions · 322 lines

This module develops the cubical geometry on the disjoint union `P₁.disjointUnion P₂` of two plumbing graphs on `V₁ ⊕ V₂`:

1. **Product cubes and projections (`PlumbingCube.prod`, `PlumbingCube.fst`, `PlumbingCube.snd`)**: the canonical equivalence `PlumbingCube.sumEquiv : PlumbingCube (V₁ ⊕ V₂) ≃ PlumbingCube V₁ × PlumbingCube V₂`, cubical dimension additivity (`dimension_prod`), and coordinatewise splitting of `eraseDirection`, `lowerFace`, and `upperFace`.
2. **Cube weight and face `U`-exponent compatibility**: exact additivity of characteristic cube weights (`characteristicWeight_prod`), together with preservation of left and right lower-face and upper-face `U`-exponents (`characteristicLowerFaceExponent_prod_inl`, `characteristicLowerFaceExponent_prod_inr`, `characteristicUpperFaceExponent_prod_inl`, `characteristicUpperFaceExponent_prod_inr`).
3. **Relative Maslov degree additivity (`maslovDegree_prod`)**: $\mathrm{gr}(U^{j_1 + j_2}(C_1 \times C_2)) = \mathrm{gr}(U^{j_1} C_1) + \mathrm{gr}(U^{j_2} C_2)$.

**Main declarations**

- `TauCeti.PlumbingCube.prod`, `TauCeti.PlumbingCube.fst`, `TauCeti.PlumbingCube.snd`, `TauCeti.PlumbingCube.sumEquiv`, `TauCeti.PlumbingCube.dimension_prod`: product decomposition of plumbing cubes on `V₁ ⊕ V₂` and additivity of cubical dimension.
- `TauCeti.PlumbingCube.eraseDirection_prod_inl`, `TauCeti.PlumbingCube.eraseDirection_prod_inr`, `TauCeti.PlumbingCube.lowerFace_prod_inl`, `TauCeti.PlumbingCube.lowerFace_prod_inr`, `TauCeti.PlumbingCube.upperFace_prod_inl`, `TauCeti.PlumbingCube.upperFace_prod_inr`: compatibility of product cubes with lower and upper cubical boundary faces.
- `TauCeti.PlumbingCube.characteristicWeight_prod`, `TauCeti.PlumbingCube.characteristicLowerFaceExponent_prod_inl`, `TauCeti.PlumbingCube.characteristicLowerFaceExponent_prod_inr`, `TauCeti.PlumbingCube.characteristicUpperFaceExponent_prod_inl`, `TauCeti.PlumbingCube.characteristicUpperFaceExponent_prod_inr`, `TauCeti.PlumbingCube.maslovDegree_prod`: additivity of characteristic cube weights, invariance of face `U`-exponents, and additivity of relative Maslov degrees.

**Sources**: [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*


### External Chain Product, Leibniz Rule, and Homology Cross Product

`PaperLib.LowDimTopology.Plumbing.DisjointUnion.ExternalProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/DisjointUnion/ExternalProduct.lean) · 18 public theorems · 5 definitions · 583 lines

This module constructs the `𝔽₂[U]`-bilinear external chain and homology cross products for the disjoint union `P₁.disjointUnion P₂` of finite plumbing graphs and records concrete examples:

1. **External chain product (`PlumbingChain.externalProduct`)**: `𝔽₂[U]`-bilinear map on plumbing chains sending basis cubes `(a₁ • C₁, a₂ • C₂)` to `(a₁ * a₂) • (C₁.prod C₂)`, respecting both cubical degree and homogeneous pieces of the relative Maslov grading.
2. **External Leibniz rule, homology cross product, and augmentation multiplicativity**: the unsigned Leibniz rule `latticeDifferential_externalProduct`, induced `𝔽₂[U]`-bilinear homology cross product `latticeHomologyExternalProduct`, multiplicativity of `latticeAugmentation`, and free `𝔽₂[U]`-tower generation by minimal-weight zero-cube cross products on negative-definite plumbings.
3. **Concrete examples on $A_2 \sqcup E_8$ and `Fin 2 ⊕ Fin 2`**: negative-definiteness, determinant `3`, vanishing canonical minimal weight for `a2Plumbing.disjointUnion e8Plumbing`, and negative-definite versus non-negative-definite disjoint-union examples on `Fin 2 ⊕ Fin 2`.

**Main declarations**

- `TauCeti.PlumbingChain.externalProduct`, `TauCeti.PlumbingChain.externalProduct_mem_degreePart`: `𝔽₂[U]`-bilinear external chain product and cubical-degree additivity.
- `TauCeti.PlumbingGraph.latticeDifferential_externalProduct`, `TauCeti.PlumbingGraph.externalProduct_mem_latticeChainMaslovGrading_piece`, `TauCeti.PlumbingGraph.latticeHomologyClass`, `TauCeti.PlumbingGraph.latticeHomologyExternalProduct`, `TauCeti.PlumbingGraph.latticeHomologyExternalProduct_class`, `TauCeti.PlumbingGraph.latticeAugmentation_externalProduct`, `TauCeti.PlumbingGraph.injective_smul_latticeHomologyExternalProduct_zeroCube`, `TauCeti.PlumbingGraph.exists_minimal_zeroCube_injective_externalProduct`, `TauCeti.PlumbingGraph.exists_injective_externalProduct_cycle`: unsigned Leibniz rule, Maslov homogeneity, homology cross product, augmentation multiplicativity, and injective `𝔽₂[U]`-tower generation on negative-definite plumbings.
- `TauCeti.a2Plumbing_disjointUnion_e8Plumbing_isNegativeDefinite`, `TauCeti.det_a2Plumbing_disjointUnion_e8Plumbing_intersectionMatrix`, `TauCeti.sInfCharacteristicWeight_a2Plumbing_disjointUnion_e8Plumbing_canonical`, `TauCeti.exists_isNegativeDefinite_and_not_disjointUnion_fin_two`: concrete ten-vertex $A_2 \sqcup E_8$ and `Fin 2 ⊕ Fin 2` examples.

**Sources**: [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1159), *Holomorphic disks and three-manifolds invariants: Properties and applications*


### Antinef Cone and Artin's Fundamental Cycle on Plumbing Lattices

`PaperLib.LowDimTopology.Plumbing.FundamentalCycle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/FundamentalCycle/Basic.lean) · 33 public theorems · 2 definitions · 385 lines

This module develops the order-theoretic foundation for effective cycles on finite plumbing lattices `TauCeti.PlumbingGraph`:

1. **Off-diagonal monotonicity and the antinef cone**: because off-diagonal entries of `P.intersectionMatrix` are nonnegative, `z ↦ P.intersectionForm z (Pi.single v 1)` is monotone in coordinates `i ≠ v`. Consequently the **antinef cone** `P.IsAntinef z` (`(A *ᵥ z) v ≤ 0` for all `v`) is closed under componentwise infimum `x ⊓ y`. On a negative-definite plumbing, every antinef vector satisfies `0 ≤ z`, strict positivity `1 ≤ z v` propagates along graph walks (hence holds everywhere for nonzero antinef cycles on preconnected graphs), and the cofactor vector `(-P.intersectionMatrix).adjugate *ᵥ 1` satisfies `1 ≤ u v` and `P.IsAntinef u`.
2. **Artin's fundamental cycle**: every finite negative-definite plumbing `P` admits a unique componentwise minimum `P.fundamentalCycle hP` among antinef vectors with `1 ≤ z v` for all `v` (coinciding with the minimum over `0 < z` when `P` is preconnected and `V` is nonempty), with `P.fundamentalCycle hP = 1` iff `degree v ≤ -P.weight v` everywhere.

**Main declarations**

- `TauCeti.PlumbingGraph.IsAntinef`, `TauCeti.PlumbingGraph.isAntinef_iff`, `TauCeti.PlumbingGraph.IsAntinef.inf`, `TauCeti.PlumbingGraph.IsNegativeDefinite.nonneg_of_isAntinef`, `TauCeti.PlumbingGraph.IsNegativeDefinite.one_le_of_isAntinef_of_ne_zero`: the antinef cone, lattice infimum closure, and positivity on negative-definite plumbings.
- `TauCeti.PlumbingGraph.fundamentalCycle`, `TauCeti.PlumbingGraph.IsNegativeDefinite.existsUnique_fundamentalCycle`, `TauCeti.PlumbingGraph.fundamentalCycle_le_of_pos_of_isAntinef`, `TauCeti.PlumbingGraph.fundamentalCycle_eq_ones_iff`: Artin's fundamental cycle, preconnected positivity characterization, and weak diagonal dominance.

**Literature-linked results**

- *theorem, exact match* — Antinef cone (A z ≤ 0), closure under componentwise infimum, strict positivity on connected negative-definite graphs, and existence/uniqueness of Artin's minimal fundamental cycle Z_P. (12 declarations; Artin 1966)
- *theorem, close match* — Foundational positivity and minimality properties of effective cycles with nonpositive intersections on negative-definite curve configurations. (2 declarations; Artin 1962)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Artin 1962](https://doi.org/10.2307/2372985), *Some Numerical Criteria for Contractability of Curves on Algebraic Surfaces*


### All-Ones Genus Formula and Concrete Plumbing Witnesses

`PaperLib.LowDimTopology.Plumbing.FundamentalCycle.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/FundamentalCycle/Examples.lean) · 32 public theorems · 3 definitions · 401 lines

This module evaluates the fundamental cycle, arithmetic genus, and Artin–Laufer rationality criterion on canonical families of finite plumbing graphs `TauCeti.PlumbingGraph` and provides sharpness and non-vacuity witnesses:

1. **Euler-characteristic and cycle-rank formulas for the all-ones cycle**: `χ_{K_P}(1) = |V| - |E(G)|` and `p_a(1) = 1 - |V| + |E(G)|`.
2. **Linear (`Hirzebruch–Jung`), `Aₙ`, and `E₈` plumbings**: every `linearPlumbing w` with `w i ≤ -2` (and hence `anPlumbing n`) has fundamental cycle `1` and is rational; `e8Plumbing` is connected, has exact fundamental cycle `![2, 4, 6, 5, 4, 3, 2, 3]` of self-intersection `-2` and arithmetic genus `0`, and is rational.
3. **Sharpness and non-vacuity witnesses**: `triangleMinusThreePlumbing` (`-3`-framed `K₃`) is connected and negative definite yet elliptic (`p_a(Z_P) = 1`, non-rational), `disconnectedMinusTwoPlumbing` witnesses sharpness of `Preconnected` for strict positivity of nonzero antinef cycles, and `exists_plumbing_nonvacuity_witnesses` witnesses non-vacuity and non-tautology of `IsAntinef`, `IsLauferStep`, and `IsRationalPlumbing`.

**Main declarations**

- `TauCeti.PlumbingGraph.characteristicWeight_canonical_ones`, `TauCeti.PlumbingGraph.arithmeticGenus_ones`: Euler-characteristic and cycle-rank formulas for the all-ones cycle.
- `TauCeti.linearPlumbing_fundamentalCycle`, `TauCeti.linearPlumbing_isRationalPlumbing`, `TauCeti.anPlumbing_fundamentalCycle`, `TauCeti.anPlumbing_isRationalPlumbing`: fundamental cycle and rationality of negative-definite linear and `Aₙ` plumbings.
- `TauCeti.e8Plumbing_connected`, `TauCeti.e8FundamentalCycle`, `TauCeti.e8Plumbing_fundamentalCycle`, `TauCeti.e8Plumbing_isRationalPlumbing`: exact fundamental cycle and rationality of `TauCeti.e8Plumbing`.
- `TauCeti.triangleMinusThreePlumbing`, `TauCeti.triangleMinusThreePlumbing_not_isRationalPlumbing`, `TauCeti.disconnectedMinusTwoPlumbing`, `TauCeti.disconnectedMinusTwoPlumbing_not_forall_one_le_single`, `TauCeti.exists_plumbing_nonvacuity_witnesses`: elliptic counterexample, disconnected sharpness witness, and non-vacuity witnesses.

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Némethi 2022](https://doi.org/10.1007/978-3-031-06753-2), *Normal Surface Singularities*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Laufer 1977](https://doi.org/10.2307/2374025), *On Minimally Elliptic Singularities*


### Laufer's Computation Sequence, Lattice Submodularity, and Rational Plumbings

`PaperLib.LowDimTopology.Plumbing.FundamentalCycle.Rationality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/FundamentalCycle/Rationality.lean) · 38 public theorems · 3 definitions · 591 lines

This module develops Laufer's computation sequence, Artin's arithmetic genus, lattice submodularity of characteristic weights, and the four-way Artin–Laufer rationality theorem on finite plumbing lattices `TauCeti.PlumbingGraph`:

1. **Laufer's computation sequence and Artin's arithmetic genus**: single-coordinate **Laufer steps** `P.IsLauferStep z z'` preserve upper bounds by antinef cycles, monotonically increase Artin's **arithmetic genus** `P.arithmeticGenus z = 1 - χ_{K_P}(z)`, and strongly normalize from `1` (and from `Pi.single v₀ 1` on preconnected graphs) to `P.fundamentalCycle hP`, yielding `0 ≤ P.arithmeticGenus (P.fundamentalCycle hP)`.
2. **Lattice submodularity and Artin–Laufer rationality**: supermodularity of `P.intersectionForm` makes `P.characteristicWeight k` submodular and `P.arithmeticGenus` supermodular on `V → ℤ`. On any nonempty preconnected negative-definite plumbing, this yields the four-way **Artin–Laufer rationality theorem**: `P.IsRationalPlumbing ↔ p_a(Z_P) ≤ 0 ↔ p_a(Z_P) = 0 ↔` every Laufer step from `Pi.single v₀ 1` has pairing `1`.

**Main declarations**

- `TauCeti.PlumbingGraph.IsLauferStep`, `TauCeti.PlumbingGraph.arithmeticGenus`, `TauCeti.PlumbingGraph.IsLauferStep.arithmeticGenus_le`, `TauCeti.PlumbingGraph.lauferSeq_length_le_sub_card`, `TauCeti.PlumbingGraph.exists_lauferSeq_fundamentalCycle_of_one_le`, `TauCeti.PlumbingGraph.exists_lauferSeq_fundamentalCycle_of_ones`, `TauCeti.PlumbingGraph.exists_lauferSeq_fundamentalCycle_of_single`, `TauCeti.PlumbingGraph.arithmeticGenus_fundamentalCycle_nonneg`: Laufer computation steps, arithmetic genus, strong normalization, and genus nonnegativity.
- `TauCeti.PlumbingGraph.characteristicWeight_inf_add_sup_le`, `TauCeti.PlumbingGraph.IsRationalPlumbing`, `TauCeti.PlumbingGraph.isRationalPlumbing_iff_arithmeticGenus_fundamentalCycle_nonpos`, `TauCeti.PlumbingGraph.isRationalPlumbing_iff_arithmeticGenus_fundamentalCycle_eq_zero`, `TauCeti.PlumbingGraph.isRationalPlumbing_iff_lauferSeq_intersectionForm_eq_one`: lattice submodularity of `χ_k` and the Artin–Laufer rationality theorem.

**Literature-linked results**

- *theorem, exact match* — Laufer's computation sequence (originally introduced in H. B. Laufer, 'On rational singularities', Amer. J. Math. 94 (1972), 597–608): single-vertex additions z ↦ z + E_v when z · E_v > 0 strongly normalize to Artin's fundamental cycle. (6 declarations; Laufer 1977)
- *theorem, exact match* — Artin's arithmetic genus p_a(z) = 1 - χ(z), lattice submodularity/supermodularity, and the four-way Artin–Laufer rationality theorem (p_a(Z) ≤ 0 ↔ p_a(Z) = 0 ↔ χ(Z) = 1 ↔ every Laufer step from E_{v_0} has pairing 1). (9 declarations; Artin 1966)
- *theorem, exact match* — Equivalence between rational plumbing graphs, vanishing fundamental-cycle arithmetic genus, and Laufer computation sequences with unit intersection steps. (2 declarations; Némethi 2005)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Laufer 1972](https://doi.org/10.1515/9781400881741), *Normal Two-Dimensional Singularities*; [Laufer 1977](https://doi.org/10.2307/2374025), *On Minimally Elliptic Singularities*; [Artin 1966](https://doi.org/10.2307/2373050), *On Isolated Rational Singularities of Surfaces*; [Némethi 2005](https://doi.org/10.2140/gt.2005.9.991), *On the Ozsvath-Szabo invariant of negative definite plumbed 3-manifolds*


### Laplacian Dominance, Hirzebruch–Jung Continued Fractions, and Linear Plumbings

`PaperLib.LowDimTopology.Plumbing.HirzebruchJung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/HirzebruchJung.lean) · 81 public theorems · 9 definitions · 1,012 lines

Flags: 2 formalization caveats

This module develops three foundational components of the combinatorics and lattice theory of finite plumbing graphs:

1. **Exact Laplacian quadratic identity and componentwise diagonal dominance**: expressing `-2 * P.intersectionForm x x` as the edge-difference energy plus twice the vertex-defect sum `(-P.weight i - degree i) * x i ^ 2` characterizes the isotropic nullspace under weak diagonal dominance `degree i ≤ -P.weight i`, yields the componentwise (Taussky-type) criterion for `P.IsNegativeDefinite`, proves that every acyclic plumbing with `degree i ≤ -P.weight i` and `P.weight i ≤ -2` is negative definite, and establishes the regular-graph sharpness obstruction illustrated by `triangleMinusTwoPlumbing` on `Fin 3`.
2. **Hirzebruch–Jung minus continued fractions**: the minus continuant `minusContinuant`, the `SL₂(ℤ)` transfer matrices `hjStepMatrix` and `hjMatrix`, determinant-one coprimality, reversal invariance, strict monotonicity and linear growth on lists with entries `≥ 2`, the rational Hirzebruch–Jung evaluation `hjFraction`, and existence and uniqueness of admissible expansions via the ceiling-Euclidean algorithm `hjExpand`.
3. **Linear (Hirzebruch–Jung) plumbings and the `Aₙ` family**: the path-graph plumbing `linearPlumbing w` and its `-2`-framed specialization `anPlumbing n`, acyclicity, connectivity, degree bounds, negative-definiteness when `w i ≤ -2`, and the tridiagonal determinant–continuant theorem `det (-(linearPlumbing w).intersectionMatrix) = minusContinuant (List.ofFn (-w))` (giving `det (-(anPlumbing n).intersectionMatrix) = n + 1`).

**Main declarations**

- `TauCeti.PlumbingGraph.neg_two_mul_intersectionForm_self`, `TauCeti.PlumbingGraph.intersectionForm_self_nonpos_of_degree_le_neg_weight`, `TauCeti.PlumbingGraph.intersectionForm_self_eq_zero_iff_of_degree_le_neg_weight`, `TauCeti.PlumbingGraph.eq_of_reachable_of_intersectionForm_self_eq_zero`: Laplacian decomposition, negative semidefiniteness, and isotropic nullspace under weak dominance.
- `TauCeti.PlumbingGraph.isNegativeDefinite_of_degree_le_neg_weight_of_reachable`, `TauCeti.PlumbingGraph.isNegativeDefinite_of_degree_le_neg_weight_of_preconnected`, `TauCeti.PlumbingGraph.isNegativeDefinite_of_isAcyclic_of_degree_le_neg_weight`: componentwise weak diagonal dominance and the acyclic `-2`-framing criterion.
- `TauCeti.PlumbingGraph.intersectionForm_ones_eq_zero_of_degree_eq_of_weight_eq_neg`, `TauCeti.PlumbingGraph.not_isNegativeDefinite_of_degree_eq_of_weight_eq_neg`, `TauCeti.triangleMinusTwoPlumbing`, `TauCeti.triangleMinusTwoPlumbing_not_isNegativeDefinite`: regular-graph isotropic obstruction and explicit `-2`-framed `K₃` witness on `Fin 3`.
- `TauCeti.minusContinuant`, `TauCeti.hjStepMatrix`, `TauCeti.hjMatrix`, `TauCeti.det_hjMatrix`, `TauCeti.isCoprime_minusContinuant_cons`, `TauCeti.minusContinuant_reverse`, `TauCeti.minusContinuant_lt_cons`, `TauCeti.length_add_one_le_minusContinuant`, `TauCeti.minusContinuant_replicate_two`: minus continuants, `2 × 2` transfer matrices, coprimality, reversal symmetry, and growth bounds.
- `TauCeti.hjFraction`, `TauCeti.hjFraction_cons_cons`, `TauCeti.one_lt_hjFraction`, `TauCeti.hjExpand`, `TauCeti.existsUnique_minusContinuant_eq`, `TauCeti.existsUnique_hjFraction_eq`: rational Hirzebruch–Jung continued fractions and unique ceiling-Euclidean expansion.
- `TauCeti.linearPlumbing`, `TauCeti.anPlumbing`, `TauCeti.anPlumbing_two_eq_a2Plumbing`, `TauCeti.linearPlumbing_isNegativeDefinite`, `TauCeti.anPlumbing_isNegativeDefinite`, `TauCeti.det_neg_linearPlumbing_intersectionMatrix`, `TauCeti.det_linearPlumbing_intersectionMatrix`, `TauCeti.det_neg_anPlumbing_intersectionMatrix`, `TauCeti.det_anPlumbing_intersectionMatrix`: linear plumbings, the `Aₙ` family, negative-definiteness, and the determinant–continuant theorem.

**Literature-linked results**

- *theorem, close match* — Laplacian quadratic identity and Taussky-type componentwise diagonal dominance criterion for negative definiteness of plumbing graphs, with -2-framed triangle sharpness witness. (5 declarations; Taussky 1949)
- *theorem, exact match* — Hirzebruch–Jung minus continuants, SL_2(Z) transfer matrices, existence and uniqueness of ceiling-Euclidean expansions with entries ≥ 2, linear and A_n plumbings, and tridiagonal determinant-continuant identity (originally Hirzebruch 1953, Math. Ann. 126). (18 declarations; Barth, Hulek, Peters & Van de Ven 2004)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Taussky 1949](https://doi.org/10.1080/00029890.1949.11990209), *A Recurring Theorem on Determinants*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hirzebruch & Zagier 1974](https://openalex.org/W1538404615), *The Atiyah-Singer Theorem and Elementary Number Theory*


### Hirzebruch–Jung Duality, the Brieskorn–Hirzebruch Dedekind Identity, and Star-Shaped Plumbings

`PaperLib.LowDimTopology.Plumbing.HirzebruchJungDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/HirzebruchJungDuality.lean) · 43 public theorems · 10 definitions · 1,082 lines

Flags: 1 formalization caveat

This module extends `PaperLib.LowDimTopology.Plumbing.HirzebruchJung` with five reusable arithmetical and graph-theoretic components for cyclic quotient singularities, Dedekind sums, and star-shaped (Seifert/Brieskorn) plumbings:

**Main declarations**

- **Modular inverse representative and reversal symmetry**: `hjInvRep p q := ((q : ZMod p)⁻¹).val`, its congruence, involution, and reflection API, and `hjExpand p (hjInvRep p q) = (hjExpand p q).reverse` with length and entry-sum invariance.
- **Closed-form expansions and entry-sum rigidity**: `hjExpand p 1 = [p]`, `hjExpand p (p - 1) = List.replicate (p - 1) 2`, `hjExpand (2 * m + 1) 2 = [m + 1, 2]`, `hjExpand (4 * m) (2 * m + 1) = [2, m + 1, 2]`, and `2 * (hjExpand p q).length ≤ (hjExpand p q).sum` with equality iff `q = p - 1`.
- **Riemenschneider duality**: `(hjExpand p q).sum + (hjExpand p (p - q)).sum = 3 * ((hjExpand p q).length + (hjExpand p (p - q)).length) - 2`.
- **Brieskorn–Hirzebruch Dedekind identity and cyclic Hitchin–Thorpe inequality**: `4 * GaussSum.dedekindSum q p = ((hjExpand p q).sum + (hjInvRep p q + q) / p) / 3 - (hjExpand p q).length` and the sharp inequality `2 * ((hjExpand p q).length + 1 - 1 / p) ≤ (hjExpand p q).sum + (hjInvRep p q + q) / p` with equality iff `q = p - 1`.
- **Star-shaped (Brieskorn) plumbings and Schur-complement negative definiteness**: `starPlumbing` and `hjStarPlumbing` on `StarVertex len := Option (Σ i : Fin r, Fin (len i))`, acyclicity, connectivity, `∑ i, q i / p i < b → (hjStarPlumbing b p q).IsNegativeDefinite`, plus the Brieskorn `(2, 3, 5)` (`E₈`) positive witness and affine `Ẽ₆` (`(3, 3, 3)`) sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Riemenschneider duality identity ∑ a_i + ∑ b_j = 3(len(a) + len(b)) - 2 relating the Hirzebruch–Jung expansions of p/q and p/(p - q). (1 declaration; Riemenschneider 1974)
- *theorem, exact match* — Brieskorn–Hirzebruch identity 4 s(q, p) = (∑ a_i + (q' + q)/p)/3 - k expressing the classical Dedekind sum from the Hirzebruch–Jung chain of (p, q). (1 declaration; Hirzebruch & Zagier 1974)
- *theorem, exact match* — Star-shaped Hirzebruch–Jung plumbing trees, Schur-complement negative-definiteness criterion, and Brieskorn Σ(2,3,5) (negative definite) vs. affine E_6 (not negative definite) witnesses. (7 declarations; Neumann & Raymond 1978)

**Sources**: [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Hirzebruch & Zagier 1974](https://openalex.org/W1538404615), *The Atiyah-Singer Theorem and Elementary Number Theory*; [Riemenschneider 1974](https://doi.org/10.1007/bf01351850), *Deformationen von Quotientensingularitäten (nach zyklischen Gruppen)*; [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Hitchin 1974](https://doi.org/10.4310/jdg/1214432419), *Compact four-dimensional Einstein manifolds*; [Neumann & Raymond 1978](https://doi.org/10.1007/bfb0061699), *Seifert manifolds, plumbing, µ-invariant and orientation reversing maps*


### Vertex Relabeling Equivalences for Plumbing Graphs and Lattice Homology

`PaperLib.LowDimTopology.Plumbing.Relabeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/Relabeling.lean) · 54 public theorems · 15 definitions · 893 lines

This module develops pushforward relabeling of plumbing graphs, cubes, and lattice chain complexes along a vertex bijection `e : V₁ ≃ V₂`:

1. **Graph relabeling (`PlumbingGraph.map`)**: covariant functoriality (`map_id`, `map_trans`), matrix reindexing (`intersectionMatrix_map`), and invariance of determinants, intersection forms, and negative-definiteness (`isNegativeDefinite_map_iff`).
2. **Characteristic covectors, $\mathrm{Spin}^c$ orbits, and weights**: bijections `characteristicVectorsMapEquiv` and `characteristicOrbitsMapEquiv` preserving `canonicalCharacteristic`, $\mathrm{Spin}^c$ conjugation, `characteristicWeight`, and `sInfCharacteristicWeight`.
3. **Cubical, chain, and homology equivalences**: `PlumbingCube.map` and `PlumbingCube.mapEquiv` preserving cubical dimension, lower and upper faces, cube weights, face `U`-exponents, and `maslovDegree`; `PlumbingChain.mapLinearEquiv` and `PlumbingChain.degreePartMapLinearEquiv` intertwining `latticeDifferential` and `latticeDifferentialDegree`; universe-polymorphic `𝔽₂[U]`-linear equivalences `latticeHomologyMapLinearEquiv` and `latticeChainHomologyMapLinearEquiv`, together with same-universe categorical isomorphisms `latticeShortComplexMapIso`, `latticeHomologyMapIso`, `latticeChainComplexMapIso`, and `latticeChainHomologyMapIso`.

**Main declarations**

- `TauCeti.PlumbingGraph.map`, `TauCeti.PlumbingGraph.mapEquiv`, `TauCeti.PlumbingGraph.intersectionMatrix_map`, `TauCeti.PlumbingGraph.det_intersectionMatrix_map`, `TauCeti.PlumbingGraph.intersectionForm_map`, `TauCeti.PlumbingGraph.isNegativeDefinite_map_iff`.
- `TauCeti.PlumbingGraph.characteristicVectorsMapEquiv`, `TauCeti.PlumbingGraph.characteristicOrbitsMapEquiv`, `TauCeti.PlumbingGraph.characteristicWeight_characteristicVectorsMapEquiv`, `TauCeti.PlumbingGraph.sInfCharacteristicWeight_characteristicVectorsMapEquiv`.
- `TauCeti.PlumbingCube.map`, `TauCeti.PlumbingCube.mapEquiv`, `TauCeti.PlumbingCube.characteristicWeight_map`, `TauCeti.PlumbingCube.maslovDegree_map`.
- `TauCeti.PlumbingChain.mapLinearEquiv`, `TauCeti.PlumbingChain.degreePartMapLinearEquiv`, `TauCeti.PlumbingGraph.latticeHomologyMapLinearEquiv`, `TauCeti.PlumbingGraph.latticeChainHomologyMapLinearEquiv`, `TauCeti.PlumbingGraph.latticeShortComplexMapIso`, `TauCeti.PlumbingGraph.latticeHomologyMapIso`, `TauCeti.PlumbingGraph.latticeChainComplexMapIso`, `TauCeti.PlumbingGraph.latticeChainHomologyMapIso`.

**Sources**: [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*; [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*


### Weight-Sublevel Filtration and Lattice Homology Colimit Bridge

`PaperLib.LowDimTopology.Plumbing.WeightSublevelHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/WeightSublevelHomology.lean) · 66 public theorems · 19 definitions · 1,357 lines

This module bridges characteristic-weight sublevel filtrations on plumbing lattice chain complexes, their finite-rank sublevel invariants, Némethi's graded-root `U`-filtration shift relations, and the filtered-colimit presentation of lattice homology over `𝔽₂[U]`. All results are proved under standard Lean axioms.

**Main Definitions**

- `PaperLib.LowDimTopology.Plumbing.WeightIntervalGap` and `PaperLib.LowDimTopology.Plumbing.WeightIntervalDegreeGap`: weight-interval gap predicates characterizing the absence of new cubes in `(N, M]`.
- `PaperLib.LowDimTopology.Plumbing.sublevelCubeFinset`, `PaperLib.LowDimTopology.Plumbing.sublevelCubeCard`, and `PaperLib.LowDimTopology.Plumbing.sublevelEulerChar`: finite cube counts and alternating cubical Euler characteristic of the weight-`≤ N` sublevel complex.
- `PaperLib.LowDimTopology.Plumbing.uSublevelEndo`, `PaperLib.LowDimTopology.Plumbing.uSublevelHomologyEndo`, and `PaperLib.LowDimTopology.Plumbing.weightNormalizedVertex`: the `U`-action endomorphisms and weight-normalized `0`-chains encoding graded-root shift relations.
- `PaperLib.LowDimTopology.Plumbing.latticeChainComplexColimitIso` and `PaperLib.LowDimTopology.Plumbing.latticeHomologyColimitIso`: canonical colimit isomorphisms for the weight-sublevel diagrams.

**Main Results**

- `PaperLib.LowDimTopology.Plumbing.weightSublevel_monotone_inclusion`: monotonicity, injectivity, and chain-map compatibility of characteristic-weight sublevel inclusions.
- `PaperLib.LowDimTopology.Plumbing.latticeDifferential_preserves_weightSublevel`: preservation of weight sublevels by the lattice differential, restriction to sublevel degrees, square-zero, and commutativity with inclusions.
- `PaperLib.LowDimTopology.Plumbing.characteristicWeightDegreePart_eq_iff`, `PaperLib.LowDimTopology.Plumbing.isIso_latticeWeightSublevelInclusion_of_gap`, and `PaperLib.LowDimTopology.Plumbing.isIso_latticeWeightSublevelHomologyFunctor_map_of_gap`: exact stabilization and isomorphism criteria on weight intervals without new cubes.
- `PaperLib.LowDimTopology.Plumbing.minimalWeightLevel_eulerChar_simp`: evaluation of `sublevelEulerChar` at the minimal weight level when no adjacent minimal-weight lattice points exist, specializing to `1` for a unique minimizer.
- `PaperLib.LowDimTopology.Plumbing.weightNormalizedVertex_succ` and `PaperLib.LowDimTopology.Plumbing.weightNormalizedVertex_edge_sub_mem_range`: adjacent-level `U`-shift and graded-root edge boundary relations, with Maslov homogeneity and augmentation invariance.
- `PaperLib.LowDimTopology.Plumbing.latticeHomology_colimitIso_exhaustion`: colimit compatibility and elementwise lifting/identification exhaustion for degreewise lattice homology, paired with sharp non-stabilization and concrete witnesses on `A₂` and `E₈`.

**Literature-linked results**

- *theorem, close match* — Characteristic-weight sublevel filtration on the cubical plumbing lattice complex, finiteness and Euler characteristic of sublevel cube complexes, isomorphism across empty weight intervals, and colimit recovery of full lattice homology over F₂[U]. (10 declarations; Némethi 2008)
- *theorem, close match* — Graded-root polynomial U-action shifting weight filtration levels, edge-difference boundary relations among weight-normalized 0-cubes, and negative-definite A₂ / E₈ plumbing witnesses. (6 declarations; Némethi 2005)

**Sources**: [Némethi 2008](https://doi.org/10.2977/prims/1210167336), *Lattice Cohomology of Normal Surface Singularities*; [Némethi 2005](https://doi.org/10.2140/gt.2005.9.991), *On the Ozsvath-Szabo invariant of negative definite plumbed 3-manifolds*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Neumann 1981](https://doi.org/10.1090/s0002-9947-1981-0632532-8), *A calculus for plumbing applied to the topology of complex surface singularities and degenerating complex curves*


