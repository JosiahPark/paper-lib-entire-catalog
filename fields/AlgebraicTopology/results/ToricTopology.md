# Toric Topology

Area `PaperLib.AlgebraicTopology.ToricTopology` of DeepMind's PaperLib: 25 modules, 1,356 public theorems, 478 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BorelQuotient` | 94 | Borel Constructions on Polyhedral Products and Classifying-Space Davis--Januszkiewicz Spaces |
| `BosioMeersseman` | 14 | Bosio–Meersseman Equivariant Diffeomorphism Theorem for Quadric Moment-Angle Manifolds |
| `BottTower/CharacteristicPair` | 14 | Characteristic Pairs and Quasitoric Cohomology of Generalized Bott Towers |
| `BottTower/Cohomology` | 59 | Borel–Hirzebruch Structure, Monomial Basis, and Functoriality of Bott Tower Cohomology |
| `BottTower/Defs` | 88 | Generalized Bott Towers and Borel–Hirzebruch Cohomology Rings |
| `BottTower/Fibration` | 21 | Stage Truncation Fibrations and Upper-Decoupled Smooth Fiber Bundles |
| `BottTower/Manifold` | 59 | Generalized Bott Manifolds, Complex Atlas, and Equivariant Diffeomorphisms |
| `BottTower/StabilizerRigidity` | 33 | Stabilizer-Ray Rigidity for Generalized Bott Manifolds |
| `Buchstaber` | 78 | Subtori, Elementary Abelian $2$-Subgroups, Characteristic Maps, and Buchstaber Numbers |
| `CharacteristicMap` | 88 | Characteristic Maps, Unimodular Nonsingularity, and Free Torus and Small-Cover Actions |
| `DualCharacteristicMap` | 110 | Dual Characteristic Maps, Binary Matroid Gale Duality, Colorability, and Optimal Partitions |
| `MomentAngle` | 116 | Moment-Angle Complexes, Coordinate Isotropy Subgroups, and Cubical Orbit Homeomorphisms |
| `PolyhedralJoin` | 58 | Topological and Simplicial Polyhedral Joins |
| `PolytopeCorners` | 16 | Linear and Quadratic Manifold-with-Corners Structures on Simple $H$-Polytopes |
| `ProductRigidity` | 4 | Rational Product-of-Projective-Spaces Rigidity for Quasitoric Manifolds |
| `QuadricManifold` | 9 | Smooth Manifold Structures on Quadric Moment-Angle Spaces |
| `QuadricMomentAngle` | 66 | Quadric Moment-Angle Spaces, Actions, Orbit Homeomorphisms, and Vertex Slack Coordinates |
| `Quasitoric` | 78 | Davis--Januszkiewicz Quasitoric Manifolds, Equivalence, Products, and $\mathbb{C}P^n$ |
| `QuasitoricBasis` | 40 | Polytope Face Bridges, Characteristic Invariance, and Vertex Degree-$2$ Bases |
| `QuasitoricCohomology` | 51 | Davis--Januszkiewicz and Jurkiewicz--Danilov Quasitoric Cohomology Rings |
| `RationalTorusEulerLoc/BorelRingDimension` | 3 | Regularity, Krull Dimension, and Global Dimension of Rational Torus Borel Rings |
| `RationalTorusEulerLoc/BorelTateLocalization` | 51 | Rational Borel Rings, Multiplicative Euler Localizations, and the Hasse–Tate Fracture Square |
| `SmallCover` | 41 | Davis--Januszkiewicz Small Covers, Real Loci of Quasitoric Manifolds, and Nerve Reconstruction |
| `StanleyReisner` | 100 | Stanley–Reisner Ideals, Face Rings, Minimal Non-Faces, and Flag Complexes |
| `TorusQuotientSector` | 65 | Complexity-One Linear Torus Quotients and Corner Sectors |

### Borel Constructions on Polyhedral Products and Classifying-Space Davis--Januszkiewicz Spaces

`PaperLib.AlgebraicTopology.ToricTopology.BorelQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BorelQuotient.lean) · 94 public theorems · 31 definitions · 1,107 lines

For arbitrary $\iota$, $(G_i)_{i \in \iota}$, and $F \in \mathrm{LowerSet}(\mathcal{P}(\iota))$, this module develops Borel subspaces on `TauCeti.BalancedProduct`, Milnor classifying-space Davis--Januszkiewicz spaces $\mathcal{DJ}_F(\underline{G})$ and moment-angle covers $\widetilde{\mathcal{Z}}_F(\underline{G})$, open-quotient polyhedral orbit descent, Borel--polyhedral commutation, contractible total-space projections, Borel disk retractions and boundary torsors, principal quotient coverings over finite $\iota$, join products, functoriality, and `Nontrivial` witnesses on $\partial \Delta^1$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.BalancedProduct.subspace`: Borel subspace $E \times_G^{\mathrm{sub}} A \subseteq E \times_G X$.
- `PaperLib.TopologicalSpace.davisJanuszkiewiczSpace`, `PaperLib.TopologicalSpace.milnorMomentAngleCover`: Milnor classifying-space Davis--Januszkiewicz space $\mathcal{DJ}_F(\underline{G})$ and moment-angle cover $\widetilde{\mathcal{Z}}_F(\underline{G})$ (with precomplex and abstract simplicial complex specializations in `PaperLib.PreAbstractSimplicialComplex` and `PaperLib.AbstractSimplicialComplex`).
- `PaperLib.TopologicalSpace.polyhedralProductOrbitHomeomorph`, `PaperLib.TopologicalSpace.complementPolyhedralProductOrbitHomeomorph`: orbit-quotient descent homeomorphisms for coordinatewise open quotient maps with $G_i$-orbit fibers.
- `PaperLib.TopologicalSpace.borelPolyhedralProductHomeomorph`, `PaperLib.TopologicalSpace.borelComplementPolyhedralProductHomeomorph`: Borel--polyhedral commutation homeomorphisms.
- `PaperLib.TopologicalSpace.milnorToDavisJanuszkiewicz`, `PaperLib.TopologicalSpace.milnorMomentAngleOrbitHomeomorphDavisJanuszkiewicz`, `PaperLib.TopologicalSpace.milnorMomentAngleCoverMap`, `PaperLib.TopologicalSpace.davisJanuszkiewiczMap`: classifying projections, orbit identifications, and homomorphism functoriality.

**Main results**

- `PaperLib.TopologicalSpace.isOpenQuotientMap_polyhedralProductFun`, `PaperLib.TopologicalSpace.isOpenQuotientMap_complementPolyhedralProductFun`: saturated open-quotient descent for polyhedral and complement polyhedral products.
- `PaperLib.TopologicalSpace.contractibleProdPolyhedralProductHomotopyEquiv`, `PaperLib.TopologicalSpace.contractibleProdComplementPolyhedralProductHomotopyEquiv`: homotopy invariance under products with arbitrary Tychonoff products of contractible spaces.
- `PaperLib.TopologicalSpace.borelComplexDiskHomotopyEquiv`, `PaperLib.TopologicalSpace.borelRealDiskHomotopyEquiv`, `PaperLib.TopologicalSpace.borelUnitComplexCircleHomeomorph`, `PaperLib.TopologicalSpace.borelUnitIntervalBoundaryHomeomorph`: Borel disk retractions and boundary torsor homeomorphisms.
- `PaperLib.TopologicalSpace.isQuotientCoveringMap_milnorToDavisJanuszkiewicz`, `PaperLib.TopologicalSpace.isCoveringMap_milnorToDavisJanuszkiewicz`, `PaperLib.TopologicalSpace.davisJanuszkiewiczSumJoinHomeomorph`, `PaperLib.TopologicalSpace.milnorMomentAngleCoverSumJoinHomeomorph`: principal covering structure over finite $\iota$ and join product decompositions.

**Literature-linked results**

- *theorem, exact match* — Milnor classifying-space Davis-Januszkiewicz space DJ(K), Borel quotient homeomorphism, and homotopy equivalence with ET ×_T Z_K. (6 declarations; Davis & Januszkiewicz 1991; Buchstaber & Panov 2015)
- *theorem, exact match* — Fibration/orbit properties of the Borel Davis-Januszkiewicz quotient and covering projection for discrete sign-group covers. (3 declarations; Buchstaber & Panov 2015; Bahri, Bendersky, Cohen & Gitler 2010)

**Sources**: [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Bahri, Bendersky, Cohen & Gitler 2010](https://doi.org/10.1016/j.aim.2010.03.026), *The polyhedral product functor: A method of decomposition for moment-angle complexes, arrangements and related spaces*


### Bosio–Meersseman Equivariant Diffeomorphism Theorem for Quadric Moment-Angle Manifolds

`PaperLib.AlgebraicTopology.ToricTopology.BosioMeersseman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BosioMeersseman.lean) · 14 public theorems · 4 definitions · 545 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module states the Bosio–Meersseman equivariant diffeomorphism theorem for quadric moment-angle manifolds of compact simple facet $H$-polytopes, derives its bundled weakly equivariant diffeomorphism and combinatorial-polytope corollaries, and proves three unconditional theorems (under standard Lean axioms):

1. Positive facet rescaling induces an explicit $(S^1)^F$-equivariant $C^\infty$ diffeomorphism $\mathcal{Z}_P \simeq_{\mathrm{diff}} \mathcal{Z}_{\mathrm{rescale}_\lambda(P)}$.
2. Ambient invertible affine transformations $x \mapsto A x + b$ induce an explicit $(S^1)^F$-equivariant $C^\infty$ diffeomorphism $\mathcal{Z}_P \simeq_{\mathrm{diff}} \mathcal{Z}_{A(P) + b}$.
3. Sharpness of the combinatorial-equivalence hypothesis: for the compact simple $4$-polytopes $P = \Delta^2 \times \Delta^2$ and $Q = \Delta^1 \times \Delta^3$ (both of dimension $n = 4$ with $6$ facets), no facet bijection $\sigma$ admits any $(t \mapsto t \circ \sigma^{-1})$- equivariant map $\mathcal{Z}_P \to \mathcal{Z}_Q$.

**Megatheorems (literature results taken as axioms)**

- `bosio_meersseman_equivariant_diffeomorph` — Bosio–Meersseman Equivariant Diffeomorphism Theorem [Bosio & Meersseman 2006]

**Main declarations**

- `PaperLib.GeomHPolytope.bosio_meersseman_equivariant_diffeomorph`: published external `megatheorem` (Bosio–Meersseman 2006, Theorem 4.1 / Corollary 4.7).
- `PaperLib.GeomHPolytope.torusPermContinuousMulEquiv`: coordinate-permutation topological group isomorphism `(F₁ → Circle) ≃ₜ* (F₂ → Circle)`.
- `PaperLib.GeomHPolytope.exists_weakEquivariantDiffeomorph_of_geomNerve_equiv`, `PaperLib.GeomHPolytope.exists_weakEquivariantDiffeomorph_of_isCombEquiv`: `@[megatheorem_corollary]` corollaries packaging the diffeomorphism into `PaperLib.AlgebraicTopology.WeakEquivariantDiffeomorph`.
- `PaperLib.GeomHPolytope.rescaleQuadricComplexDiffeomorph`, `PaperLib.GeomHPolytope.rescaleQuadricComplexWeakEquivariantDiffeomorph`, `PaperLib.GeomHPolytope.exists_equivariant_diffeomorph_rescale`: unconditional rescaling base case (standard Lean axioms).
- `PaperLib.GeomHPolytope.affineMap`, `PaperLib.GeomHPolytope.exists_equivariant_diffeomorph_affineMap`: unconditional ambient affine-equivalence base case (standard Lean axioms).
- `PaperLib.GeomHPolytope.not_exists_equivariant_map_prodSimplex_two_two_to_one_three`: hypothesis-sharpness counterexample showing dropping `hnerve` refutes existence of any equivariant map $\mathcal{Z}_{\Delta^2 \times \Delta^2} \to \mathcal{Z}_{\Delta^1 \times \Delta^3}$ (standard Lean axioms).

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. States that combinatorially equivalent compact simple H-polytopes with matching facet ordering yield T^F-equivariantly diffeomorphic quadric moment-angle manifolds. (1 declaration; Bosio & Meersseman 2006)
- *theorem, exact match* — Bundled rescaling equivariant diffeomorphism and affine image of geometric H-polytopes. (2 declarations; Bosio & Meersseman 2006)
- *theorem, exact match* — Weakly equivariant diffeomorphism corollaries from combinatorial equivalence and affine transformation invariance. (4 declarations; Bosio & Meersseman 2006)

**Sources**: [Bosio & Meersseman 2006](https://doi.org/10.1007/s11511-006-0008-2), *Real quadrics in Cn, complex manifolds and convex polytopes*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Characteristic Pairs and Quasitoric Cohomology of Generalized Bott Towers

`PaperLib.AlgebraicTopology.ToricTopology.BottTower.CharacteristicPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BottTower/CharacteristicPair.lean) · 14 public theorems · 5 definitions · 601 lines

This module connects $h$-stage generalized Bott towers (`PaperLib.AlgebraicTopology.GeneralizedBottTower`) to the Davis--Januszkiewicz quasitoric framework (`PaperLib.AlgebraicTopology.ToricTopology.{Quasitoric,QuasitoricCohomology}`) over the product of standard simplices $\prod_{i=0}^{h-1} \Delta^{n_i}$:

1. The integral characteristic linear map `GeneralizedBottTower.bottCharMap`, acting as the identity block on coordinate facets $\langle i, r.\mathrm{castSucc} \rangle$ and as the reduced characteristic matrix $\Lambda_* = -A^T$ on slanted facets $\langle k, \mathrm{last} \rangle$, specializing on `trivialGeneralizedBottTower` to `TopologicalSpace.piCharMap` of `TopologicalSpace.stdSimplexCharMap`.
2. Unimodular splitting `GeneralizedBottTower.isUnimodularlySplit_bottCharMap` on `AlgebraicTopology.prodSimplexLowerSet B.fiberDim`, proved by lower-triangular recursion across stages.
3. The graded $R$-algebra isomorphism `GeneralizedBottTower.bottToQuasitoricCohomologyAlgEquiv` identifying `B.BottCohomologyRing R` with `AlgebraicTopology.QuasitoricCohomologyRing (prodSimplexLowerSet B.fiberDim) B.bottCharMap R`, mapping each generator $x_i$ to the $i$-th slanted facet variable and preserving every homogeneous degree.

**Main declarations**

- `PaperLib.AlgebraicTopology.GeneralizedBottTower.bottCharMap`, `bottCharMap_classicalSingle_castSucc`, `bottCharMap_classicalSingle_last`, `bottCharMap_trivialGeneralizedBottTower_eq_piCharMap`: integral characteristic map of a generalized Bott tower and trivial-tower specialization.
- `PaperLib.AlgebraicTopology.GeneralizedBottTower.isUnimodularlySplit_bottCharMap`: unimodularity of `bottCharMap` on `prodSimplexLowerSet B.fiberDim`.
- `PaperLib.AlgebraicTopology.GeneralizedBottTower.charLinearForm_bottCharMap`, `bottQuasitoricVar_castSucc_eq`, `bottToQuasitoricCohomologyAlgEquiv`, `isGradedRingEquiv_bottToQuasitoricCohomologyAlgEquiv`: graded $R$-algebra isomorphism between Borel--Hirzebruch and Davis--Januszkiewicz cohomology rings.
- `PaperLib.AlgebraicTopology.GeneralizedBottTower.instNontrivialQuasitoricCohomologyRingBott`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.bottCharMap_twoStageBottTower_last_zero`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.twoStageBottTower_quasitoricVar_ne_zero`: nontriviality and concrete $2$-stage Bott tower witnesses.

**Literature-linked results**

- *theorem, exact match* — Unimodularity of the Bott characteristic matrix and graded ring isomorphism between Borel–Hirzebruch and Davis–Januszkiewicz quasitoric cohomology. (3 declarations; Davis & Januszkiewicz 1991; Choi, Masuda & Suh 2009; Buchstaber & Panov 2015)

**Sources**: [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Masuda & Panov 2008](https://doi.org/10.1070/sm2008v199n08abeh003959), *Semifree circle actions, Bott towers and quasitoric manifolds*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Borel–Hirzebruch Structure, Monomial Basis, and Functoriality of Bott Tower Cohomology

`PaperLib.AlgebraicTopology.ToricTopology.BottTower.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BottTower/Cohomology.lean) · 59 public theorems · 27 definitions · 1,415 lines

This module develops the structural algebra of the Borel–Hirzebruch cohomology ring $H^*(B_h; R)$ of an $h$-stage generalized Bott tower $B_h$ over any commutative ring $R$:

1. Stage truncation pullbacks $\iota_m : H^*(B_m; R) \to_{\mathrm{Alg}} H^*(B_h; R)$, base-stage Chern classes, the monic single-stage Borel–Hirzebruch polynomial $P_m(y) \in H^*(B_m; R)[y]$, the single-stage algebra equivalence $H^*(B_{m+1}; R) \simeq_R \mathrm{AdjoinRoot}(P_m)$, injectivity of all truncation pullbacks, and relative power-basis linear independence.
2. The canonical $R$-module monomial basis $\{ \prod_i x_i^{e_i} \mid 0 \le e_i \le n_i \}$ of $H^*(B_h; R)$, freeness and finiteness over $R$, grading characterization via vanishing of off-degree coordinates, the degree-$2$ coordinate functionals `h2Coord` and basis `h2Basis`, and the degree-$4$ quadratic coordinate functional `quadCoord`.
3. Single-fiber evaluation maps $H^*(B_h; R) \to_R R[t] / (t^{n_i + 1})$, power non-vanishing $z^{n_i} \neq 0$ over reduced rings, base change along ring homomorphisms $R \to+* S$ (including $\mathbb{Z} \hookrightarrow \mathbb{Q}$ and $\mathbb{Z}$-triviality implying $R$-triviality), and graded cohomology isomorphisms induced by admissible stage permutations.

**Main declarations**

- `PaperLib.AlgebraicTopology.GeneralizedBottTower.truncateCohomologyAlgHom`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.borelHirzebruchPoly`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.borelHirzebruchAlgEquiv`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.truncateCohomologyAlgHom_injective`: truncation pullbacks and single-stage Borel–Hirzebruch presentation.
- `PaperLib.AlgebraicTopology.GeneralizedBottTower.BottMonomialIndex`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.bottMonomial`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.bottMonomialBasis`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.mem_bottHomogeneousSubmodule_iff_coord_eq_zero`: canonical monomial basis and homogeneous degree characterization.
- `PaperLib.AlgebraicTopology.GeneralizedBottTower.h2Coord`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.h2Basis`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.quadCoord`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.bottCohomologyGen_sq_ne_zero`: degree-$2$ and degree-$4$ coordinate functionals.
- `PaperLib.AlgebraicTopology.GeneralizedBottTower.singleFiberEval`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.pow_fiberDim_ne_zero_of_h2Coord_ne_zero`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.mapScalarRingHom`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.IsZTrivial.isRingTrivial`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.permuteCohomologyAlgEquiv`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.isRingTrivial_permute`: single-fiber evaluation, base change, and stage permutation functoriality.

**Literature-linked results**

- *theorem, exact match* — Monic Borel–Hirzebruch relation polynomial, injectivity of stage-truncation pullbacks, free monomial basis of `H*(B_h; R)`, and admissible stage-permutation graded ring isomorphisms. (6 declarations; Borel & Hirzebruch 1958; Choi, Masuda & Suh 2009; Buchstaber & Panov 2015)

**Sources**: [Borel & Hirzebruch 1958](https://doi.org/10.2307/2372795), *Characteristic Classes and Homogeneous Spaces, I*; [Grossberg & Karshon 1994](https://doi.org/10.1215/s0012-7094-94-07602-3), *Bott towers, complete integrability, and the extended character of representations*; [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Masuda & Panov 2008](https://doi.org/10.1070/sm2008v199n08abeh003959), *Semifree circle actions, Bott towers and quasitoric manifolds*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Generalized Bott Towers and Borel–Hirzebruch Cohomology Rings

`PaperLib.AlgebraicTopology.ToricTopology.BottTower.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BottTower/Defs.lean) · 88 public theorems · 26 definitions · 944 lines

This module defines generalized Bott towers $B_h \to B_{h-1} \to \dots \to B_1 \to B_0 = \{\mathrm{pt}\}$ of iterated complex projective space bundles $B_i = P(\underline{\mathbb{C}} \oplus \xi_i) \to B_{i-1}$ with fiber dimensions $n_i \ge 1$ and split stage bundles $\xi_i = \bigoplus_{r=0}^{n_i - 1} \bigotimes_{k < i} \gamma_k^{\otimes (-a^i_{r, k})}$, together with admissible stage permutations and Borel–Hirzebruch cohomology ring presentations over an arbitrary commutative ring $R$.

**Main declarations**

- `PaperLib.AlgebraicTopology.GeneralizedBottTower`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.IsBottTower`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.IsTrivialTower`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.IsUpperDecoupled`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.trivialGeneralizedBottTower`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.twoStageBottTower`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.truncate`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.associatedMatrixEntry`: tower data, predicates, truncation, and associated matrix entries.
- `PaperLib.AlgebraicTopology.GeneralizedBottTower.IsAdmissibleStagePerm`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.permute`: admissible stage permutations.
- `PaperLib.AlgebraicTopology.GeneralizedBottTower.lineBundleRootPoly`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.stageRelationPoly`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.stageChernPoly`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.bottCohomologyIdeal`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.BottCohomologyRing`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.bottHomogeneousSubmodule`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.stageChernClass`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.totalStageChernClass`: Borel–Hirzebruch cohomology ring, grading, and Chern classes.
- `PaperLib.AlgebraicTopology.IsGradedRingEquiv`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.IsRingTrivial`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.IsQTrivial`, `PaperLib.AlgebraicTopology.GeneralizedBottTower.IsZTrivial`: graded ring isomorphisms and triviality.

**Sources**: [Bott & Samelson 1958](https://doi.org/10.2307/2372843), *Applications of the Theory of Morse to Symmetric Spaces*; [Grossberg & Karshon 1994](https://doi.org/10.1215/s0012-7094-94-07602-3), *Bott towers, complete integrability, and the extended character of representations*; [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Borel & Hirzebruch 1958](https://doi.org/10.2307/2372795), *Characteristic Classes and Homogeneous Spaces, I*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Stage Truncation Fibrations and Upper-Decoupled Smooth Fiber Bundles

`PaperLib.AlgebraicTopology.ToricTopology.BottTower.Fibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BottTower/Fibration.lean) · 21 public theorems · 19 definitions · 1,483 lines

This module constructs the canonical holomorphic stage-truncation projection `truncateProj B r hr : GeneralizedBottManifold B → GeneralizedBottManifold (B.truncate r hr)` for any $r \le h$, proves that whenever `B.IsUpperDecoupled r` it is a holomorphic (and real $C^\infty$) fiber bundle with model fiber $\prod_{j=0}^{h-r-1} \mathbb{C}P^{n_{r+j}}$ (`UpperFiber B r hr`) via `TauCeti.ComplexProjectiveSpace` and `TauCeti.ContMDiffFiberBundle`, and provides general fiber-transport lemmas along a model-fiber homeomorphism or diffeomorphism.

**Main declarations**

- `PaperLib.AlgebraicTopology.GeneralizedBottManifold.truncateProj`, `contMDiff_truncateProj`, `contMDiff_truncateProj_real`: canonical stage-truncation projection and its smoothness.
- `PaperLib.AlgebraicTopology.GeneralizedBottManifold.UpperFiber`, `UpperFiberModel`, `UpperFiberBundle`, `upperFiberTotalSpaceHomeomorph`, `upperFiberTrivialization`, `upperFiberBundleInstance`, `upperFiberContMDiffFiberBundle`, `upperFiberContMDiffFiberBundle_real`: upper-decoupled holomorphic and real $C^\infty$ fiber bundle structure.
- `PaperLib.AlgebraicTopology.contMDiffFiberBundle_restrictScalars`, `trivializationTransport`, `fiberBundleTransport`, `contMDiffFiberBundleTransport`: scalar restriction and fiber transport.

**Literature-linked results**

- *theorem, exact match* — Surjectivity, holomorphicity, and holomorphic/smooth fiber-bundle structure of stage-truncation projections on upper-decoupled generalized Bott towers. (4 declarations; Grossberg & Karshon 1994; Choi, Masuda & Suh 2009; Buchstaber & Panov 2015)

**Sources**: [Grossberg & Karshon 1994](https://doi.org/10.1215/s0012-7094-94-07602-3), *Bott towers, complete integrability, and the extended character of representations*; [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Masuda & Panov 2008](https://doi.org/10.1070/sm2008v199n08abeh003959), *Semifree circle actions, Bott towers and quasitoric manifolds*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Generalized Bott Manifolds, Complex Atlas, and Equivariant Diffeomorphisms

`PaperLib.AlgebraicTopology.ToricTopology.BottTower.Manifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BottTower/Manifold.lean) · 59 public theorems · 38 definitions · 1,486 lines

This module constructs the smooth complex manifold `GeneralizedBottManifold B` associated to a generalized Bott tower `B : GeneralizedBottTower h` as the compact torus quotient $(\prod_{i=0}^{h-1} S^{2 n_i + 1}) / (S^1)^h$, equips it with its standard holomorphic atlas of $(\mathbb{C}^\times)^h$-invariant affine charts, defines the canonical torus actions on `TauCeti.ComplexProjectiveSpace n` and `GeneralizedBottManifold B`, and establishes weakly equivariant biholomorphisms (and real $C^\infty$ diffeomorphisms) for trivial towers and admissible stage permutations.

**Main declarations**

- `PaperLib.AlgebraicTopology.BottSphereSpace`, `PaperLib.AlgebraicTopology.BottGaugeTorus`, `PaperLib.AlgebraicTopology.BottModelSpace`, `PaperLib.AlgebraicTopology.GeneralizedBottManifold`, `PaperLib.AlgebraicTopology.GeneralizedBottManifold.mk`: sphere-quotient model, compact Hausdorff topology, and quotient projection.
- `PaperLib.AlgebraicTopology.GeneralizedBottManifold.bottAffineOpen`, `PaperLib.AlgebraicTopology.GeneralizedBottManifold.bottAffineChart`, `PaperLib.AlgebraicTopology.GeneralizedBottManifold.instChartedSpace`, `PaperLib.AlgebraicTopology.GeneralizedBottManifold.instIsManifold`: holomorphic affine charts and complex manifold structure at every regularity order $r : \mathbb{N}\infty\omega$.
- `PaperLib.AlgebraicTopology.ProjectiveTorus`, `PaperLib.AlgebraicTopology.BottTorus`, `PaperLib.AlgebraicTopology.WeakEquivariantHomeomorph`, `PaperLib.AlgebraicTopology.WeakEquivariantDiffeomorph`: canonical torus actions and weakly equivariant homeomorphisms / diffeomorphisms.
- `PaperLib.AlgebraicTopology.trivialBottWeakEquivariantDiffeomorph`, `PaperLib.AlgebraicTopology.permuteWeakEquivariantDiffeomorph`: canonical weakly equivariant biholomorphisms for trivial towers and admissible stage permutations.

**Sources**: [Grossberg & Karshon 1994](https://doi.org/10.1215/s0012-7094-94-07602-3), *Bott towers, complete integrability, and the extended character of representations*; [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Masuda & Panov 2008](https://doi.org/10.1070/sm2008v199n08abeh003959), *Semifree circle actions, Bott towers and quasitoric manifolds*; [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Stabilizer-Ray Rigidity for Generalized Bott Manifolds

`PaperLib.AlgebraicTopology.ToricTopology.BottTower.StabilizerRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/BottTower/StabilizerRigidity.lean) · 33 public theorems · 21 definitions · 1,479 lines

This module classifies all $1$-dimensional (circle) stabilizer subgroups of the canonical half-dimensional torus action on a generalized Bott manifold $M(B_h)$, extracts the integer lattice automorphism induced by any continuous torus isomorphism, and proves weak-equivariant rigidity against the trivial product of complex projective spaces $\prod_{i=0}^{h-1} \mathbb{C}P^{n_i}$ via stabilizer-ray counts and linear-dependence circuit sizes.

**Main declarations**

- `PaperLib.AlgebraicTopology.BottTorusIndex`, `PaperLib.AlgebraicTopology.bottCircleHom`, `PaperLib.AlgebraicTopology.bottCircleSubgroup`, `PaperLib.AlgebraicTopology.coordWeight`, `PaperLib.AlgebraicTopology.slantedWeight`, `PaperLib.AlgebraicTopology.IsPrimitiveWeight`: coordinate and slanted weights of the torus action and their circle subgroups.
- `PaperLib.AlgebraicTopology.bottCircleSubgroup_eq_iff_of_isPrimitive`: two primitive weights generate the same circle subgroup if and only if they coincide up to sign.
- `PaperLib.AlgebraicTopology.IsCircleStabilizer`, `PaperLib.AlgebraicTopology.isCircleStabilizer_iff`: classification of all circle stabilizers of the `BottTorus B` action on `GeneralizedBottManifold B`.
- `PaperLib.AlgebraicTopology.torusEquivWeightEquiv`: extraction of the $\mathbb{Z}$-linear weight-lattice automorphism from a continuous isomorphism of compact tori.
- `PaperLib.AlgebraicTopology.weightRay`, `PaperLib.AlgebraicTopology.stabilizerRays`, `PaperLib.AlgebraicTopology.IsRayDependent`, `PaperLib.AlgebraicTopology.IsRayCircuit`: unoriented weight rays, stabilizer ray sets, and minimal $\mathbb{Q}$-linear-dependence circuits.
- `PaperLib.AlgebraicTopology.isTrivialTower_of_weakEquivariantHomeomorph_trivial`, `PaperLib.AlgebraicTopology.isTrivialTower_of_weakEquivariantHomeomorph_prodCP`, `PaperLib.AlgebraicTopology.isTrivialTower_of_weakEquivariantDiffeomorph_trivial`, `PaperLib.AlgebraicTopology.isTrivialTower_of_weakEquivariantDiffeomorph_prodCP`, `PaperLib.AlgebraicTopology.isZTrivial_of_weakEquivariantHomeomorph_trivial`, `PaperLib.AlgebraicTopology.nonempty_weakEquivariantDiffeomorph_prodCP_iff`: weak-equivariant rigidity theorems for generalized Bott manifolds.

**Literature-linked results**

- *theorem, close match* — Circle-stabilizer classification and weak-equivariant rigidity characterizing generalized Bott manifolds equivariantly homeomorphic/diffeomorphic to `∏ ℂP^{n_i}`, separating the first Hirzebruch surface. (5 declarations; Masuda & Panov 2008; Choi, Masuda & Suh 2009; Buchstaber & Panov 2015)

**Sources**: [Masuda & Panov 2008](https://doi.org/10.1070/sm2008v199n08abeh003959), *Semifree circle actions, Bott towers and quasitoric manifolds*; [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Subtori, Elementary Abelian $2$-Subgroups, Characteristic Maps, and Buchstaber Numbers

`PaperLib.AlgebraicTopology.ToricTopology.Buchstaber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/Buchstaber.lean) · 78 public theorems · 14 definitions · 1,477 lines

Flags: 4 formalization caveats

This module classifies continuous group homomorphisms between finite-dimensional circle tori via integer linear maps, characterizes topological subtori `Subgroup.IsSubtorus` via split lattice embeddings and elementary abelian $2$-subgroups `Subgroup.IsElemTwoRank` via cardinality and $\mathbb{Z}/2\mathbb{Z}$-dimension, defines the complex and real Buchstaber numbers $s(K)$ and $s_{\mathbb{R}}(K)$ on simplicial precomplexes and abstract simplicial complexes, proves the Fukukawa--Masuda inequalities $s(K) \le s_{\mathbb{R}}(K) \le |\iota| - |\sigma|$, connects facet-basis characteristic maps `AbstractSimplicialComplex.IsCharMap` over arbitrary commutative rings to square minor determinants and `IsUnimodularlySplit`, and establishes the extreme-value characterizations $s(K) = |\iota| - n \iff \mathrm{AdmitsIntegralCharMap}\,K\,n$ and $s_{\mathbb{R}}(K) = |\iota| - n \iff \mathrm{AdmitsModCharMap}\,K\,2\,n$ on pure $(n - 1)$-complexes.

**Main declarations**

- `MonoidHom.existsUnique_circle_eq_zpow`, `LinearMap.circleTorusHom_injective`, `MonoidHom.existsUnique_circleTorusHom_eq`: classification of continuous circle and torus homomorphisms.
- `Subgroup.IsSubtorus`, `Subgroup.isSubtorus_bot`, `Subgroup.IsSubtorus.le_card`, `Subgroup.IsSubtorus.eq`, `Subgroup.isSubtorus_iff_exists_split_circleTorusHom`: topological $r$-subtori of `(ι → Circle)` and split-lattice characterization.
- `Subgroup.IsElemTwoRank`, `Subgroup.toZMod2Submodule`, `Subgroup.isElemTwoRank_bot`, `Subgroup.IsElemTwoRank.le_card`, `Subgroup.IsElemTwoRank.eq`, `Subgroup.isElemTwoRank_iff_card_eq`, `Subgroup.isElemTwoRank_iff_finrank_eq`: elementary abelian $2$-subgroups of `(ι → ℤˣ)`.
- `PreAbstractSimplicialComplex.buchstaberNumber`, `PreAbstractSimplicialComplex.realBuchstaberNumber`, `AbstractSimplicialComplex.buchstaberNumber`, `AbstractSimplicialComplex.realBuchstaberNumber`, `PreAbstractSimplicialComplex.buchstaberNumber_le_realBuchstaberNumber`, `PreAbstractSimplicialComplex.realBuchstaberNumber_le_card_sub_of_mem`, `AbstractSimplicialComplex.buchstaberNumber_le_and_realBuchstaberNumber_le_of_dimension_eq`: complex and real Buchstaber numbers, attainment, vertex-bijection invariance, and Fukukawa--Masuda bounds.
- `LinearMap.charLinearMap`, `AbstractSimplicialComplex.IsCharMap`, `AbstractSimplicialComplex.AdmitsIntegralCharMap`, `AbstractSimplicialComplex.AdmitsModCharMap`, `AbstractSimplicialComplex.exists_basis_eq_iff_isUnit_det`, `AbstractSimplicialComplex.isCharMap_iff_isUnimodularlySplit`, `AbstractSimplicialComplex.IsCharMap.modCast`, `AbstractSimplicialComplex.buchstaberNumber_eq_card_sub_iff_admitsIntegralCharMap`, `AbstractSimplicialComplex.realBuchstaberNumber_eq_card_sub_iff_admitsModTwoCharMap`, `AbstractSimplicialComplex.buchstaberNumber_standardSuccSimplexBoundary`, `AbstractSimplicialComplex.realBuchstaberNumber_standardSuccSimplexBoundary`: facet-basis characteristic maps, determinant and unimodular-splitting equivalences, mod-$m$ reduction, extreme-value theorems, and concrete simplex-boundary benchmarks.

**Literature-linked results**

- *theorem, exact match* — Topological subtori, elementary abelian 2-subgroups, and integral/mod-2 characteristic map existence predicates. (5 declarations; Buchstaber & Panov 2015; Erokhovets 2008)
- *theorem, exact match* — Complex and real Buchstaber numbers defined as suprema of ranks of freely acting subtori / Z_2-subgroups on moment-angle complexes. (4 declarations; Buchstaber & Panov 2015; Erokhovets 2008)
- *theorem, exact match* — Characterization of maximal Buchstaber number m - dim via existence of integral/mod-2 characteristic maps and split lattice subtorus theorem. (6 declarations; Buchstaber & Panov 2015; Fukukawa & Masuda 2009)

**Sources**: [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Erokhovets 2008](https://doi.org/10.1070/rm2008v063n05abeh004565), *Buchstaber invariant of simple polytopes*; [Fukukawa & Masuda 2009](https://arxiv.org/abs/0908.3448), *Buchstaber invariants of skeleta of a simplex*


### Characteristic Maps, Unimodular Nonsingularity, and Free Torus and Small-Cover Actions

`PaperLib.AlgebraicTopology.ToricTopology.CharacteristicMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/CharacteristicMap.lean) · 88 public theorems · 19 definitions · 1,045 lines

For $F \in \mathrm{LowerSet}(\mathcal{P}(\iota))$ and simplicial complexes, we develop coordinate-nonsingular homomorphisms, face restrictions and unimodular splitting, induced torus and sign-group homomorphisms, isotropy--freeness and algebraic criteria, Davis--Januszkiewicz and Buchstaber--Panov nonsingularity theorems, compact Hausdorff small-cover quotient coverings, and $\mathbb{C}P^2$, weighted $(2, 1, 1)$, and $\mathbb{R}P^2$ witnesses.

**Main declarations**

- `Pi.classicalSingle`, `MonoidHom.IsCoordNonsingular`, `AddMonoidHom.IsAddCoordNonsingular`, `LinearMap.zeroExtend`, `LinearMap.faceRestrict`, `LinearMap.IsUnimodularlySplit`, `PreAbstractSimplicialComplex.IsUnimodularlySplit`, `AbstractSimplicialComplex.IsUnimodularlySplit`: coordinate-nonsingularity and face splitting.
- `LinearMap.addTorusHom`, `LinearMap.circleTorusHom`, `LinearMap.intUnitsHom`: induced torus and sign-group homomorphisms; `TopologicalSpace.smallCover`, `TopologicalSpace.smallCoverProj`, `TopologicalSpace.isQuotientCoveringMap_smallCoverProj`: small-cover quotient coverings.
- `TopologicalSpace.isCancelSMul_ker_momentAngleComplex_iff_isCoordNonsingular`, `TopologicalSpace.isCancelSMul_ker_realMomentAngleComplex_iff_isCoordNonsingular`, `LinearMap.ker_addTorusHom_inf_piCoord_finset_eq_bot_iff`, `TopologicalSpace.isCancelSMul_ker_circleTorusHom_momentAngleComplex_iff`, `TopologicalSpace.cp2StdCharMap`, `TopologicalSpace.weightedCp2CharMap`, `TopologicalSpace.rp2StdMod2CharMap`: freeness criteria and concrete `Fin 3` witnesses.

**Literature-linked results**

- *theorem, exact match* — Unimodular splitting condition on characteristic maps, induced torus/2-group homomorphisms, and small cover spaces. (7 declarations; Davis & Januszkiewicz 1991; Buchstaber & Panov 2015)
- *theorem, exact match* — Freeness of ker(exp Lambda) on Z_K iff unimodular face splitting, covering property of R Z_K -> M(P, lambda), and weighted CP^2 orbifold counterexample. (4 declarations; Davis & Januszkiewicz 1991; Buchstaber & Panov 2015)

**Sources**: [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Dual Characteristic Maps, Binary Matroid Gale Duality, Colorability, and Optimal Partitions

`PaperLib.AlgebraicTopology.ToricTopology.DualCharacteristicMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/DualCharacteristicMap.lean) · 110 public theorems · 21 definitions · 1,334 lines

Integral toric and mod-$2$ colorability, Davis--Januszkiewicz (D--J) equivalence and standard form, linear Gale duality between $[I_n \mid M]$ and $[M ; I_p]$, the $\mathfrak{S}_n \times \mathfrak{S}_p$-action on injective dual characteristic matrices (IDCM), join/link/wedge characteristic maps, and D--J-invariant optimal / weakly optimal partitions.

**Main declarations**

- `LinearMap.modTwoReduction`, `LinearMap.IsDJEquiv`, `LinearMap.exists_isDJEquiv_std_on_face`, `PreAbstractSimplicialComplex.IsToricColorable`, `PreAbstractSimplicialComplex.IsMod2Colorable`, `isToricColorable_map_equiv_iff`, `isMod2Colorable_map_equiv_iff`.
- `Matrix.stdCharMatrix`, `Matrix.stdCharMap`, `Matrix.dualCharMatrix`, `Matrix.charBinaryMatroid`, `Matrix.dualBinaryMatroid`, `Matrix.dual_charBinaryMatroid_eq`, `Matrix.dual_dualBinaryMatroid_eq`, `isUnimodularlySplit_stdCharMap_iff_indep_dual`, `Matrix.linearIndependent_stdCharMatrix_iff_dualCharMatrix_compl`.
- `Matrix.IsIDCMMatrix`, `Matrix.IsNonzeroIDCMMatrix`, `Matrix.idcmPermAct`, `Matrix.charBinaryMatroidIdcmPermActIso`, `Matrix.charBinaryMatroid_idcmPermAct_iso`.
- `LinearMap.sumCharMap`, `IsUnimodularlySplit.join`, `LinearMap.linkProjCharMap`, `IsToricColorable.link_singleton`, `LinearMap.wedgeCharMap`, `LinearMap.canonicalWedgeCharMap`, `IsUnimodularlySplit.wedgeFace`, `IsUnimodularlySplit.canonicalWedgeFace`.
- `PreAbstractSimplicialComplex.IsOptimalPartition`, `IsWeaklyOptimalPartition`, `LinearMap.IsDJEquiv.isOptimalPartition_iff`, `LinearMap.IsDJEquiv.isWeaklyOptimalPartition_iff`.

**Literature-linked results**

- *theorem, exact match* — Davis-Januszkiewicz equivalence, integral/mod-2 toric colorability, IDCM matrices, Gale-dual characteristic matrices, and optimal partitions. (8 declarations; Buchstaber & Panov 2015; Choi, Panov & Suh 2010)
- *theorem, exact match* — D-J standardization on maximal simplices, binary-matroid Gale duality witness, and optimal partition invariants. (5 declarations; Buchstaber & Panov 2015; Davis & Januszkiewicz 1991)

**Sources**: [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Choi, Panov & Suh 2010](https://doi.org/10.1112/jlms/jdq022), *Toric cohomological rigidity of simple convex polytopes*


### Moment-Angle Complexes, Coordinate Isotropy Subgroups, and Cubical Orbit Homeomorphisms

`PaperLib.AlgebraicTopology.ToricTopology.MomentAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/MomentAngle.lean) · 116 public theorems · 28 definitions · 1,137 lines

For an arbitrary index type $\iota$ and $F \in \mathrm{LowerSet}(\mathcal{P}(\iota))$, this module develops coordinate subgroups, coordinatewise equivariant polyhedral products, complex and real moment-angle complexes ($\mathcal{Z}_F$, $\mathbb{R}\mathcal{Z}_F$), cubical polyhedral complexes ($\mathcal{C}_F$), exact zero-support isotropy subgroups and face witnesses, the conjugation-fixed closed embedding $\mathbb{R}\mathcal{Z}_F \hookrightarrow \mathcal{Z}_F$, Buchstaber--Panov cubical orbit homeomorphisms, and `Nontrivial` witnesses on $\mathrm{Fin}\,2$.

**Main declarations**

- `Subgroup.piCoord`, `AddSubgroup.piCoord`: coordinate subgroups supported on $S \subseteq \iota$.
- `TopologicalSpace.IsInvariantPair`, `TopologicalSpace.polyhedralSupport_smul_eq`, `TopologicalSpace.instMulActionPolyhedralProduct`, `TopologicalSpace.instMulActionComplementPolyhedralProduct`: equivariant polyhedral products.
- `TopologicalSpace.unitComplexDisk`, `TopologicalSpace.norm_coe_unitComplexDisk_le_one`, `TopologicalSpace.unitComplexCircle`, `TopologicalSpace.momentAngleComplex`, `TopologicalSpace.realMomentAngleComplex`, `TopologicalSpace.unitIntervalOne`, `TopologicalSpace.cubicalPolyhedralComplex`: moment-angle and cubical polyhedral complexes.
- `TopologicalSpace.complexZeroSupport`, `TopologicalSpace.stabilizer_momentAngleComplex`, `TopologicalSpace.momentAngleFacePoint`, `TopologicalSpace.realZeroSupport`, `TopologicalSpace.stabilizer_realMomentAngleComplex`, `TopologicalSpace.realMomentAngleFacePoint`, `TopologicalSpace.intUnitsToCircle`, `TopologicalSpace.realToComplexMomentAngle`, `TopologicalSpace.isClosedEmbedding_realToComplexMomentAngle`: isotropy and real-locus embedding.
- `TopologicalSpace.momentAngleOrbitHomeomorphCubical`, `TopologicalSpace.realMomentAngleOrbitHomeomorphCubical`, `TopologicalSpace.momentAngleOrbitHomeomorphRealMomentAngleOrbit`: cubical orbit homeomorphisms.

**Literature-linked results**

- *theorem, exact match* — Complex and real moment-angle complexes Z_K, R Z_K, cubical polyhedral complexes, and equivariant orbit homeomorphisms. (5 declarations; Buchstaber & Panov 2015; Buchstaber & Panov 2002)
- *theorem, exact match* — Closed embedding of R Z_K as real locus of Z_K and cubical quotient map identifications. (3 declarations; Buchstaber & Panov 2015)

**Sources**: [Buchstaber & Panov 2002](https://doi.org/10.1090/ulect/024), *Torus Actions and Their Applications in Topology and Combinatorics*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*


### Topological and Simplicial Polyhedral Joins

`PaperLib.AlgebraicTopology.ToricTopology.PolyhedralJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/PolyhedralJoin.lean) · 58 public theorems · 28 definitions · 1,470 lines

Develops topological polyhedral joins (`IndexedTopJoin.polyhedralFace`, `IndexedTopJoin.polyhedralJoin`, `IndexedTopJoin.polyhedralJoinEmpty`), their lattice laws, closedness, binary join decomposition, finite CW subcomplex structures, the nested sigma-splitting homeomorphism (`IndexedTopJoin.sigmaHomeomorph`), simplicial polyhedral joins (`PreAbstractSimplicialComplex.polyhedralJoin`, `AbstractSimplicialComplex.polyhedralJoin`), and the geometric realization theorem (`AbstractSimplicialComplex.realizationHomeomorphPolyhedralJoin`).

**Main declarations**

- `IndexedTopJoin.sigmaHomeomorph`, `IndexedTopJoin.sigmaHomeomorph_mem_subjoin_iff`, `IndexedTopJoin.mem_support_sigmaHomeomorph_iff`, `IndexedTopJoin.coordOption_sigmaHomeomorph`, `IndexedTopJoin.sigmaHomeomorph_inl_inl`.
- `IndexedTopJoin.polyhedralFace`, `IndexedTopJoin.outsideSupport`, `IndexedTopJoin.polyhedralJoin`, `IndexedTopJoin.polyhedralJoinEmpty`, `IndexedTopJoin.polyhedralJoinEmptyJoinHomeomorph`, `IndexedTopJoin.polyhedralJoinSubcomplex`, `IndexedTopJoin.polyhedralJoinEmptySubcomplex`.
- `PreAbstractSimplicialComplex.polyhedralJoin`, `AbstractSimplicialComplex.polyhedralJoin`, `AbstractSimplicialComplex.realizationHomeomorphPolyhedralJoinEmpty`, `AbstractSimplicialComplex.polyhedralJoinEmptyPolyhedralJoinHomeomorph`, `AbstractSimplicialComplex.realizationHomeomorphPolyhedralJoin`, `AbstractSimplicialComplex.realizationHomeomorphPolyhedralJoinEmptyOfBot`.

**Literature-linked results**

- *theorem, exact match* — Topological and simplicial polyhedral joins and homeomorphism with geometric realization |K|. (5 declarations; Buchstaber & Panov 2015; Bahri, Bendersky, Cohen & Gitler 2010)
- *theorem, exact match* — Lattice distribution laws, closedness, and join-weight preservation for polyhedral joins. (4 declarations; Buchstaber & Panov 2015)

**Sources**: [Bahri, Bendersky, Cohen & Gitler 2010](https://doi.org/10.1016/j.aim.2010.03.026), *The polyhedral product functor: A method of decomposition for moment-angle complexes, arrangements and related spaces*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Linear and Quadratic Manifold-with-Corners Structures on Simple $H$-Polytopes

`PaperLib.AlgebraicTopology.ToricTopology.PolytopeCorners` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/PolytopeCorners.lean) · 16 public theorems · 9 definitions · 647 lines

Equipping the carrier `P.carrier` of a compact simple facet $H$-polytope `P : GeomHPolytope F n` in $\mathbb{R}^n$ with its vertex open star cover $\{U_v \mid v \in \mathrm{vert}(P)\}$, this module constructs the two canonical $C^\infty$ manifold-with-corners structures modeled on `EuclideanQuadrant n` (`𝓡c n`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. `GeomHPolytope.LinearPolytopeCorners`: active facet slack coordinates $x \mapsto (\mathrm{slack}_P(x)_{e_v(s)})_{s=1}^n \in \mathbb{R}_{\ge 0}^n$, with affine-linear transitions.
2. `GeomHPolytope.QuadraticPolytopeCorners`: square-root active facet slack coordinates $x \mapsto (\sqrt{\mathrm{slack}_P(x)_{e_v(s)}})_{s=1}^n \in \mathbb{R}_{\ge 0}^n$, induced by the quotient $\mathbb{R}\mathcal{Z}_P / (\mathbb{Z}^\times)^F \simeq P$ and $\mathcal{Z}_P / (S^1)^F \simeq P$, with smooth square-root transitions.

**Main definitions**

- `GeomHPolytope.LinearPolytopeCorners`, `GeomHPolytope.linearPolytopeCornersHomeomorph`, `GeomHPolytope.linearVertexChart`, `GeomHPolytope.chartedSpaceLinearPolytopeCorners`, `GeomHPolytope.instChartedSpaceLinearPolytopeCorners`: linear manifold-with-corners wrapper, homeomorphism onto `P.carrier`, vertex charts, and `ChartedSpace` instance.
- `GeomHPolytope.QuadraticPolytopeCorners`, `GeomHPolytope.quadraticPolytopeCornersHomeomorph`, `GeomHPolytope.quadraticVertexChart`, `GeomHPolytope.chartedSpaceQuadraticPolytopeCorners`, `GeomHPolytope.instChartedSpaceQuadraticPolytopeCorners`: quadratic manifold-with-corners wrapper, homeomorphism onto `P.carrier`, vertex charts, and `ChartedSpace` instance.

**Main results**

- `GeomHPolytope.isManifold_linearPolytopeCorners`, `GeomHPolytope.instIsManifoldLinearPolytopeCorners`, `GeomHPolytope.contMDiffOn_linearPolytopeCorners_iff`: $C^\infty$ manifold-with-corners atlas and chart-level regularity criterion for `P.LinearPolytopeCorners`.
- `GeomHPolytope.isManifold_quadraticPolytopeCorners`, `GeomHPolytope.instIsManifoldQuadraticPolytopeCorners`, `GeomHPolytope.contMDiffOn_quadraticPolytopeCorners_iff`: $C^\infty$ manifold-with-corners atlas and chart-level regularity criterion for `P.QuadraticPolytopeCorners`.

**Literature-linked results**

- *theorem, exact match* — Linear and quadratic C^inf manifold-with-corners structures and vertex charts on compact simple H-polytopes. (4 declarations; Buchstaber & Panov 2015; Bosio & Meersseman 2006)
- *theorem, exact match* — Smoothness of linear and quadratic corner atlases and coordinate characterization of smooth maps on simple polytopes. (4 declarations; Buchstaber & Panov 2015; Bosio & Meersseman 2006)

**Sources**: [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Bosio & Meersseman 2006](https://doi.org/10.1007/s11511-006-0008-2), *Real quadrics in Cn, complex manifolds and convex polytopes*


### Rational Product-of-Projective-Spaces Rigidity for Quasitoric Manifolds

`PaperLib.AlgebraicTopology.ToricTopology.ProductRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/ProductRigidity.lean) · 4 public theorems · 0 definitions · 1,091 lines

Proves the rational cohomological rigidity theorems of Choi--Panov--Suh and Choi--Masuda--Suh for quasitoric manifolds over compact simple $H$-polytopes whose rational cohomology ring is graded-isomorphic to $H^*(\prod_{i=0}^{h-1} \mathbb{C}P^{n_i}; \mathbb{Q})$ with all $n_i > 1$: linear factorization of sums of $r$-th powers ($r \ge 3$), generalized Bott-tower and combinatorial product-of-simplices rigidity, and concrete positive and negative witnesses.

**Main declarations**

- `AlgebraicTopology.exists_bottTower_of_ratCohomologyEquiv`: if a compact simple $d$-dimensional $H$-polytope `P` with unimodularly split characteristic map `Λ` has rational quasitoric cohomology ring graded-isomorphic to $H^*(\prod_{i=0}^{h-1} \mathbb{C}P^{n_i}; \mathbb{Q})$ with all $n_i > 1$, then $d = \sum_{i=0}^{h-1} n_i$ and `(P, Λ)` is equivalent to the characteristic pair of a $\mathbb{Q}$-trivial generalized Bott tower `B` with fiber dimensions `n ∘ σ`.
- `AlgebraicTopology.exists_prodSimplex_equiv_of_ratCohomologyEquiv`: combinatorial rigidity identifying `P.toFaceLowerSet` with `prodSimplexLowerSet n`.
- `AlgebraicTopology.exists_prodSimplex_two_ratCohomologyEquiv_witness`, `AlgebraicTopology.not_exists_ratCohomologyEquiv_stdSimplex_two_prod_two_two`: concrete positive ($\Delta^2 \times \Delta^2$) and negative ($\Delta^2$ vs $\mathbb{C}P^2 \times \mathbb{C}P^2$) witnesses.

**Literature-linked results**

- *theorem, exact match* — Rational product-of-CP^{n_i} cohomological rigidity identifying base polytope combinatorics with prod Delta^{n_i} and Bott-tower/quasitoric structure. (4 declarations; Choi, Panov & Suh 2010; Choi, Masuda & Suh 2009; Choi, Masuda & Suh 2011)

**Sources**: [Choi, Panov & Suh 2010](https://doi.org/10.1112/jlms/jdq022), *Toric cohomological rigidity of simple convex polytopes*; [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Choi, Masuda & Suh 2011](https://doi.org/10.1134/s0081543811080128), *Rigidity problems in toric topology: A survey*; [Masuda & Panov 2008](https://doi.org/10.1070/sm2008v199n08abeh003959), *Semifree circle actions, Bott towers and quasitoric manifolds*


### Smooth Manifold Structures on Quadric Moment-Angle Spaces

`PaperLib.AlgebraicTopology.ToricTopology.QuadricManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/QuadricManifold.lean) · 9 public theorems · 19 definitions · 1,121 lines

Constructs explicit $C^\infty$ linear-slice atlases on the quadric real and complex moment-angle spaces `P.QuadricRealMomentAngle` (dimension `n`, modeled on `𝓡 n`) and `P.QuadricComplexMomentAngle` (dimension `Fintype.card F + n`, modeled on `𝓡 (Fintype.card F + n)`) of any compact simple facet $H$-polytope `P : GeomHPolytope F n`, establishes that the ambient inclusions into `F → ℝ` and `F → ℂ` are $C^\infty$ smooth embeddings, and proves smoothness of the coordinatewise torus/sign translations and the real-locus inclusion.

**Main declarations**

- `GeomHPolytope.chartedSpaceQuadricReal`, `GeomHPolytope.instChartedSpaceQuadricReal`, `GeomHPolytope.isManifold_quadricReal`, `GeomHPolytope.instIsManifoldQuadricReal`, `GeomHPolytope.isSmoothEmbedding_quadricReal_val`, `GeomHPolytope.contMDiff_quadricReal_iff`: explicit $C^\infty$ linear-slice manifold structure and smooth embedding for $\mathbb{R}\mathcal{Z}_P \hookrightarrow \mathbb{R}^F$.
- `GeomHPolytope.chartedSpaceQuadricComplex`, `GeomHPolytope.instChartedSpaceQuadricComplex`, `GeomHPolytope.isManifold_quadricComplex`, `GeomHPolytope.instIsManifoldQuadricComplex`, `GeomHPolytope.isSmoothEmbedding_quadricComplex_val`, `GeomHPolytope.contMDiff_quadricComplex_iff`: explicit $C^\infty$ polar-shear linear-slice manifold structure and smooth embedding for $\mathcal{Z}_P \hookrightarrow \mathbb{C}^F$.
- `GeomHPolytope.contMDiff_smul_quadricComplex`, `GeomHPolytope.contMDiff_smul_quadricReal`, `GeomHPolytope.contMDiff_realToComplexQuadric`: smoothness of left translations and the real-to-complex inclusion.

**Literature-linked results**

- *theorem, exact match* — Smooth linear-slice manifold atlases on real and complex quadric moment-angle spaces. (2 declarations; Buchstaber & Panov 2015; Bosio & Meersseman 2006)
- *theorem, exact match* — Smoothness of real and complex quadric moment-angle manifolds, ambient smooth embeddings, and smoothness of the torus action and real-locus inclusion. (6 declarations; Buchstaber & Panov 2015; Bosio & Meersseman 2006)

**Sources**: [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Bosio & Meersseman 2006](https://doi.org/10.1007/s11511-006-0008-2), *Real quadrics in Cn, complex manifolds and convex polytopes*


### Quadric Moment-Angle Spaces, Actions, Orbit Homeomorphisms, and Vertex Slack Coordinates

`PaperLib.AlgebraicTopology.ToricTopology.QuadricMomentAngle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/QuadricMomentAngle.lean) · 66 public theorems · 19 definitions · 945 lines

Given a geometric facet $H$-polytope $P$ in $\mathbb{R}^n$ with facet index set $F$, this module defines the facet slack map, the quadric complex and real moment-angle spaces $\mathcal{Z}_P \subseteq \mathbb{C}^F$ and $\mathbb{R}\mathcal{Z}_P \subseteq \mathbb{R}^F$, their coordinatewise $(S^1)^F$- and $(\mathbb{Z}^\times)^F$-actions and stabilizers, compactness, orbit projections and orbit-space homeomorphisms onto `P.carrier`, canonical real section and real-locus inclusion, and open vertex stars with vertex-centered affine slack coordinates.

**Main declarations**

- `GeomHPolytope.slack`, `GeomHPolytope.injective_slack`, `GeomHPolytope.isClosedEmbedding_slack`, `GeomHPolytope.isClosedEmbedding_slackOnCarrier`: affine facet-slack map and embeddings.
- `GeomHPolytope.quadricComplexMomentAngleSet`, `GeomHPolytope.QuadricComplexMomentAngle`, `GeomHPolytope.quadricRealMomentAngleSet`, `GeomHPolytope.QuadricRealMomentAngle`: quadric complex and real moment-angle carriers with coordinatewise actions, compactness, and stabilizer formulas.
- `GeomHPolytope.complexOrbitProj`, `GeomHPolytope.complexOrbitHomeomorph`, `GeomHPolytope.realOrbitProj`, `GeomHPolytope.realOrbitHomeomorph`, `GeomHPolytope.canonicalSection`, `GeomHPolytope.realToComplexQuadric`: orbit projections, orbit-space homeomorphisms onto `P.carrier`, canonical real section, and real-to-complex inclusion.
- `GeomHPolytope.vertexOpen`, `GeomHPolytope.vertexActiveEquiv`, `GeomHPolytope.vertexInactiveEquiv`, `GeomHPolytope.vertexSlackHomeomorph`, `GeomHPolytope.vertexSlackExpr`, `GeomHPolytope.contDiff_vertexSlackExpr`: open vertex stars and vertex-centered affine slack coordinates.

**Literature-linked results**

- *theorem, exact match* — Quadric moment-angle spaces from H-polytope facet slacks, orbit homeomorphisms Z_P / T^F ≃ P, and local vertex slack coordinates. (6 declarations; Buchstaber & Panov 2015; Bosio & Meersseman 2006)
- *theorem, exact match* — Closed slack embedding of P, facet-stabilizer classification on Z_P, and C^inf smoothness of vertex slack parametrizations. (5 declarations; Buchstaber & Panov 2015; Bosio & Meersseman 2006)

**Sources**: [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Bosio & Meersseman 2006](https://doi.org/10.1007/s11511-006-0008-2), *Real quadrics in Cn, complex manifolds and convex polytopes*


### Davis--Januszkiewicz Quasitoric Manifolds, Equivalence, Products, and $\mathbb{C}P^n$

`PaperLib.AlgebraicTopology.ToricTopology.Quasitoric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/Quasitoric.lean) · 78 public theorems · 23 definitions · 1,199 lines

Given a topological space $X$ with a finite family of facets $F : \iota \to \mathrm{Set}\,X$ and an integral characteristic linear map $\Lambda : \mathbb{Z}^\iota \to \mathbb{Z}^\kappa$, this module constructs the Davis--Januszkiewicz quasitoric quotient $(X \times T^\kappa) / {\sim}$, its continuous torus action and orbit projection, compactness and Hausdorffness under closed facets, weakly equivariant homeomorphisms from characteristic pair equivalences, finite product splittings, and the explicit homeomorphism identifying the standard $n$-simplex model with `TauCeti.ComplexProjectiveSpace n`.

**Main declarations**

- `TopologicalSpace.activeFacetSet`, `TopologicalSpace.faceSubtorus`, `TopologicalSpace.isCompact_faceSubtorus`, `TopologicalSpace.isClosed_faceSubtorus`: active facet index sets and compact closed face subtori.
- `TopologicalSpace.quasitoricSetoid`, `TopologicalSpace.QuasitoricManifold`, `TopologicalSpace.quasitoricMk`, `TopologicalSpace.quasitoricOrbitProj`, `TopologicalSpace.instMulActionQuasitoricManifold`, `TopologicalSpace.instContinuousSMulQuasitoricManifold`, `TopologicalSpace.instCompactSpaceQuasitoricManifold`, `TopologicalSpace.t2Space_quasitoricManifold`, `TopologicalSpace.quasitoricOrbitHomeomorph`: quasitoric quotient space, continuous torus action, compactness, Hausdorffness, and orbit space.
- `LinearMap.circleTorusEquiv`, `TopologicalSpace.IsEquivCharMap`, `TopologicalSpace.map_faceSubtorus_eq`, `TopologicalSpace.quasitoricHomeomorphOfEquiv`, `TopologicalSpace.quasitoricHomeomorphOfEquiv_smul`, `TopologicalSpace.quasitoricOrbitProj_quasitoricHomeomorphOfEquiv`: characteristic pair equivalences and weakly equivariant homeomorphisms.
- `TopologicalSpace.stdSimplexCarrier`, `TopologicalSpace.stdSimplexFacet`, `TopologicalSpace.stdSimplexCharMap`, `TopologicalSpace.isUnimodularlySplit_stdSimplexCharMap`, `TopologicalSpace.stdSimplexToSphere`, `TopologicalSpace.stdSimplexQuasitoricHomeomorph`: standard simplex quasitoric model and homeomorphism with `TauCeti.ComplexProjectiveSpace n`.
- `TopologicalSpace.piFacet`, `TopologicalSpace.piCharMap`, `TopologicalSpace.quasitoricPiHomeomorph`, `TopologicalSpace.prodSimplexQuasitoricHomeomorph`: finite product decompositions and products of complex projective spaces.
- `TopologicalSpace.stdSimplexCharMap_two_eq_cp2StdCharMap`, `TopologicalSpace.instNontrivialQuasitoricStdSimplex`, `TopologicalSpace.exists_isEquivCharMap_fin_two`, `TopologicalSpace.exists_not_isEquivCharMap_fin_two`: concrete `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Davis-Januszkiewicz quotient M(P, Lambda), orbit space homeomorphism, characteristic equivalence, and CP^n / prod CP^{n_i} identifications. (6 declarations; Davis & Januszkiewicz 1991; Buchstaber & Panov 2015)
- *theorem, exact match* — Hausdorffness of quasitoric quotient M(P, Lambda) and unimodular splitting of standard simplex characteristic maps. (4 declarations; Davis & Januszkiewicz 1991; Buchstaber & Panov 2015)

**Sources**: [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Polytope Face Bridges, Characteristic Invariance, and Vertex Degree-$2$ Bases

`PaperLib.AlgebraicTopology.ToricTopology.QuasitoricBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/QuasitoricBasis.lean) · 40 public theorems · 10 definitions · 730 lines

Provides geometric-to-combinatorial $H$-polytope bridges (`GeomHPolytope.toFaceLowerSet`, `GeomHPolytope.carrierFacet`, `GeomHPolytope.prodSimplexCarrierToStdHomeomorph`), vertex facet avoidance and ridge exchange on compact simple $H$-polytopes, target-automorphism, column-sign, and polytope-nerve invariance for `TopologicalSpace.QuasitoricManifold` and `AlgebraicTopology.QuasitoricCohomologyRing`, and the free degree-$2$ vertex basis `AlgebraicTopology.quasitoricH2BasisOfVertex`.

**Main declarations**

- `GeomHPolytope.toFaceLowerSet`, `GeomHPolytope.empty_mem_toFaceLowerSet`, `GeomHPolytope.singleton_mem_toFaceLowerSet`, `GeomHPolytope.toFaceLowerSet_stdSimplex`, `GeomHPolytope.toFaceLowerSet_prodSimplex`, `GeomHPolytope.activeFacets_mem_geomNerve`, `GeomHPolytope.carrierFacet`, `GeomHPolytope.isClosed_carrierFacet`, `GeomHPolytope.prodSimplexCarrierToStdHomeomorph`, `GeomHPolytope.prodSimplexCarrierToStdHomeomorph_image_carrierFacet`, `GeomHPolytope.IsCompactSimpleHPolytope.exists_vertex_notMem`, `GeomHPolytope.IsCompactSimpleHPolytope.exists_ridge_exchange`: polytope face bridges, carrier facets, facet avoidance, and ridge exchange.
- `TopologicalSpace.signDiag`, `TopologicalSpace.quasitoricHomeomorphOfTargetEquiv`, `TopologicalSpace.quasitoricHomeomorphOfColumnSigns`, `TopologicalSpace.exists_quasitoricHomeomorph_of_geomNerve_equiv`, `TopologicalSpace.exists_quasitoricHomeomorph_prodComplexProjectiveSpace_of_equiv`, `AlgebraicTopology.isGradedRingEquiv_quasitoricCohomologyAlgEquivOfEquiv`, `AlgebraicTopology.quasitoricCohomologyAlgEquivOfTargetEquiv`, `AlgebraicTopology.quasitoricCohomologyAlgEquivOfColumnSigns`: target-automorphism, column-sign, and polytope-nerve invariance for quasitoric manifolds and cohomology rings.
- `AlgebraicTopology.map_eq_zero_of_mem_charLinearIdeal`, `AlgebraicTopology.vertexFaceEquiv`, `AlgebraicTopology.quasitoricH2BasisOfVertex`, `AlgebraicTopology.quasitoricH2BasisOfVertex_apply`: vertex face restriction isomorphism and free degree-$2$ vertex basis of `QuasitoricCohomologyRing`.

**Literature-linked results**

- *theorem, exact match* — H-polytope face lower set, target/sign-reversing equivariant homeomorphisms, and vertex-indexed basis of H^2(M(P, Lambda)). (4 declarations; Choi, Panov & Suh 2010; Buchstaber & Panov 2015)
- *theorem, exact match* — Simple-polytope ridge exchange, nerve-equivalence homeomorphism lifting, and graded cohomology ring invariance. (4 declarations; Choi, Panov & Suh 2010; Grünbaum 2003)

**Sources**: [Choi, Panov & Suh 2010](https://doi.org/10.1112/jlms/jdq022), *Toric cohomological rigidity of simple convex polytopes*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*


### Davis--Januszkiewicz and Jurkiewicz--Danilov Quasitoric Cohomology Rings

`PaperLib.AlgebraicTopology.ToricTopology.QuasitoricCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/QuasitoricCohomology.lean) · 51 public theorems · 14 definitions · 930 lines

Over an arbitrary commutative ring $R$, a finite facet index type $\iota$, a face lower set $F \in \mathrm{LowerSet}(\mathcal{P}(\iota))$, and an integral characteristic map $\Lambda : \mathbb{Z}^\iota \to \mathbb{Z}^\kappa$, this module develops the Davis--Januszkiewicz / Jurkiewicz--Danilov cohomology ring $$H^*(F, \Lambda; R) = R[X_i]_{i \in \iota} / (I_F + J_\Lambda),$$ where $I_F$ is the Stanley--Reisner ideal (`MvPolynomial.stanleyReisnerIdeal`) and $J_\Lambda$ is the ideal generated by the characteristic linear forms $\theta_j(\Lambda) = \sum_{i \in \iota} \Lambda(e_i)_j X_i$.

**Main declarations**

- `CombPolytope.toFaceLowerSet`, `CombPolytope.mem_toFaceLowerSet_iff`, `CombPolytope.coe_mem_toFaceLowerSet_iff`, `CombPolytope.toFaceLowerSet_eq_faceIdeal`: downward-closed polytope nerve as a `LowerSet (Set ι)`.
- `AlgebraicTopology.charLinearForm`, `AlgebraicTopology.charLinearIdeal`, `AlgebraicTopology.quasitoricCohomologyIdeal`, `AlgebraicTopology.QuasitoricCohomologyRing`, `AlgebraicTopology.quasitoricCohomologyMk`, `AlgebraicTopology.quasitoricCohomologyVar`, `AlgebraicTopology.quasitoricHomogeneousSubmodule`: characteristic linear forms, ideals, quotient cohomology rings, and homogeneous grading.
- `AlgebraicTopology.quasitoricCohomologyAlgEquivOfEquiv`, `AlgebraicTopology.map_quasitoricHomogeneousSubmodule_ofEquiv`, `AlgebraicTopology.exists_quasitoricCohomologyAlgEquiv_of_isEquivCharMap`: graded isomorphism invariance under characteristic pair equivalence.
- `AlgebraicTopology.stdSimplexLowerSet`, `AlgebraicTopology.stdSimplexQuasitoricCohomologyEquiv`, `AlgebraicTopology.map_quasitoricHomogeneousSubmodule_stdSimplex`: graded presentation for the standard $n$-simplex.
- `AlgebraicTopology.prodSimplexLowerSet`, `AlgebraicTopology.prodSimplexQuasitoricCohomologyEquiv`, `AlgebraicTopology.map_quasitoricHomogeneousSubmodule_prodSimplex`: graded presentation for finite products of standard simplices.
- `AlgebraicTopology.toFaceLowerSet_simplexCombPolytope`, `AlgebraicTopology.stdSimplex_var_pow_ne_zero`, `AlgebraicTopology.stdSimplex_var_pow_succ_eq_zero`, `AlgebraicTopology.instNontrivialQuasitoricCohomologyRingStdSimplex`, `AlgebraicTopology.cp1Cohomology_var_sq_eq_zero`, `AlgebraicTopology.cp1Cohomology_var_ne_zero`, `AlgebraicTopology.cp2Cohomology_var_cube_eq_zero`, `AlgebraicTopology.cp2Cohomology_var_sq_ne_zero`: `CombPolytope.simplexCombPolytope` agreement and concrete $n = 1, 2$ witnesses.

**Literature-linked results**

- *theorem, exact match* — Jurkiewicz-Danilov quasitoric cohomology ring presentation and explicit ring isomorphisms for H*(CP^n) and H*(prod CP^{n_i}). (6 declarations; Davis & Januszkiewicz 1991; Buchstaber & Panov 2015)
- *theorem, exact match* — Davis-Januszkiewicz ring isomorphism under characteristic equivalence and truncated polynomial relations t_i^{n_i+1} = 0 on products of projective spaces. (5 declarations; Davis & Januszkiewicz 1991; Buchstaber & Panov 2015)

**Sources**: [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Regularity, Krull Dimension, and Global Dimension of Rational Torus Borel Rings

`PaperLib.AlgebraicTopology.ToricTopology.RationalTorusEulerLoc.BorelRingDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/RationalTorusEulerLoc/BorelRingDimension.lean) · 3 public theorems · 0 definitions · 77 lines

This module proves that for every compact torus `T^r` and closed subgroup `H ≤ T^r`, the rational Borel ring `RationalBorelRing H` is a regular Noetherian ring of Krull dimension equal to `H.codim`, and in particular `TauCeti.globalDimension.{v} (RationalBorelRing (⊥ : ClosedTorusSubgroup r)) ≤ r` for every universe `v`.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.rationalBorelRing_isRegularRing`: `IsRegularRing (RationalBorelRing H)` for every closed subgroup `H ≤ T^r`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.ringKrullDim_rationalBorelRing`: `ringKrullDim (RationalBorelRing H) = H.codim`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.globalDimension_rationalBorelRing_bot_le`: `TauCeti.globalDimension.{v} (RationalBorelRing (⊥ : ClosedTorusSubgroup r)) ≤ r`.

**Literature-linked results**

- *theorem, exact match* — Regularity, Krull dimension H.codim, and global dimension bound of rational Borel rings H*(B(T^r/H); Q). (3 declarations; Greenlees 2007; Greenlees 1999; Greenlees 2012)

**Sources**: [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S1-equivariant stable homotopy theory*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*


### Rational Borel Rings, Multiplicative Euler Localizations, and the Hasse–Tate Fracture Square

`PaperLib.AlgebraicTopology.ToricTopology.RationalTorusEulerLoc.BorelTateLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/RationalTorusEulerLoc/BorelTateLocalization.lean) · 51 public theorems · 30 definitions · 801 lines

This module develops the rational equivariant Borel coefficient rings, inflation homomorphisms, essential-character Euler multiplicative sets, product rings over finite subgroups, localized Tate rings, and the Hasse–Tate pullback fracture square for compact tori `T^r = (ℝ / ℤ)^r`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.quotientCharacterSpace` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.RationalBorelRing`: the rationalized character space `X^*(T^r / H) ⊗_ℤ ℚ` and the rational Borel cohomology ring `R_H = H^*(B(T^r / H); ℚ) = Sym_ℚ(X^*(T^r / H) ⊗_ℤ ℚ)` (with characters in cohomological degree `-2`).
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelEulerClass` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelInflation`: Euler classes `c(χ) ∈ R_H` and functorial inflation maps `R_L →ₐ[ℚ] R_K` for `K ≤ L`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.essentialEulerSubmonoid` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.relativeEulerSubmonoid`: Greenlees's multiplicatively closed sets `ℰ_K = {∏ c(α) | ker α ≱ K}` of `K`-essential Euler classes.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.FiniteSubgroupBorelProduct`, `PaperLib.AlgebraicTopology.GreenleesRationalTorus.ConnectedComponentBorelProduct`, and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.CircleBorelProduct`: the full product rings `𝒪_ℱ = ∏_{dim K = 0} R_K`, `𝒪_{ℱ/H} = ∏_{K⁰ = H} R_K`, and `∏_{n ≥ 1} ℚ[c_n]` in rank `1`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleEulerSubmonoid` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.CircleTateRing`: the rank-`1` Euler multiplicative set and localized Tate ring `t_ℱ = ℰ_1⁻¹ 𝒪_ℱ`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.HasseTatePullback`: the Hasse–Tate pullback fracture reconstruction `N ×_{t_ℱ ⊗ V} V` from Borel completion and geometric fixed points.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.rationalBorelRing_quotientTorus_polyRing`: `R_H ≃ₐ[ℚ] MvPolynomial (Fin H.codim) ℚ`, establishing `IsDomain` and `IsNoetherianRing`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.multiplicativeEulerSet_essentialForK`: characterization, zero-avoidance, and monotonicity of the `K`-essential Euler submonoid `ℰ_K`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.finiteSubgroupBorelProductOneEquiv`: canonical `ℚ`-algebra isomorphism `𝒪_ℱ(T^1) ≃ₐ[ℚ] ∏_{n ≥ 1} ℚ[c_n]`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleBorelToTate_injective` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleTate_component_eventually_regular`: injectivity of `𝒪_ℱ → t_ℱ` and the restricted-product (finite-pole) structure of `t_ℱ`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.hasseTatePullback_universal`, `PaperLib.AlgebraicTopology.GreenleesRationalTorus.hasseTate_mayerVietoris_exact`, and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.hasseTatePullbackSphereEquivRat`: universal pullback property, Mayer–Vietoris exactness, and sphere `S⁰` fracture reconstruction.

**Literature-linked results**

- *theorem, exact match* — Rational Borel rings, character Euler classes, essential Euler multiplicative sets, CircleBorelProduct / CircleTateRing, and the Hasse-Tate pullback. (7 declarations; Greenlees 1999; Greenlees 2012)
- *theorem, exact match* — Polynomial presentation of H*(B(T/H); Q), injectivity of Borel inflation and Borel-to-Tate map, and Mayer-Vietoris exactness of the Hasse-Tate square. (6 declarations; Greenlees 1999; Greenlees 2007)

**Sources**: [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S1-equivariant stable homotopy theory*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*


### Davis--Januszkiewicz Small Covers, Real Loci of Quasitoric Manifolds, and Nerve Reconstruction

`PaperLib.AlgebraicTopology.ToricTopology.SmallCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/SmallCover.lean) · 41 public theorems · 11 definitions · 1,237 lines

Given a topological space $X$ with a finite family of facets $F : \iota \to \mathrm{Set}\,X$ and a mod-$2$ characteristic linear map $\lambda : (\mathbb{Z}/2\mathbb{Z})^\iota \to (\mathbb{Z}/2\mathbb{Z})^\kappa$, this module constructs the Davis--Januszkiewicz small-cover quotient `TopologicalSpace.SmallCoverManifold F lam`, establishes its continuous $(\mathbb{Z}^\times)^\kappa$-action, compactness, Hausdorffness under closed facets, orbit homeomorphism with $X$, and exact stabilizer subgroups, defines the conjugation involution `TopologicalSpace.quasitoricConj` on `QuasitoricManifold F Λ` and identifies its fixed-point locus weakly equivariantly with `SmallCoverManifold F Λ.modTwoReduction` under unimodular splitting and closed facets, reconstructs the facet nerve `P.geomNerve` of any compact simple $H$-polytope up to isomorphism from the $(\mathbb{Z}^\times)^n$-equivariant topology of its small cover, and deduces the quasitoric realizability obstruction for small covers homeomorphic to conjugation-fixed loci of quasitoric manifolds.

**Main declarations**

- `TopologicalSpace.faceSignSubgroup`, `TopologicalSpace.smallCoverSetoid`, `TopologicalSpace.SmallCoverManifold`, `TopologicalSpace.smallCoverMk`, `TopologicalSpace.smallCoverOrbitProj`, `TopologicalSpace.instMulActionSmallCoverManifold`, `TopologicalSpace.instContinuousSMulSmallCoverManifold`, `TopologicalSpace.instCompactSpaceSmallCoverManifold`, `TopologicalSpace.t2Space_smallCoverManifold`, `TopologicalSpace.smallCoverOrbitHomeomorph`, `TopologicalSpace.stabilizer_smallCoverMk`: Davis--Januszkiewicz small-cover quotient, action, orbit space, and stabilizer formula.
- `TopologicalSpace.quasitoricConj`, `TopologicalSpace.quasitoricConj_smul`, `TopologicalSpace.instMulActionIntUnitsFixedPointsQuasitoricConj`, `TopologicalSpace.instContinuousSMulIntUnitsFixedPointsQuasitoricConj`, `TopologicalSpace.quasitoricConjFixedWeakEquivariantHomeomorph`, `TopologicalSpace.polytopeQuasitoricConjFixedWeakEquivariantHomeomorph`: torus conjugation on `QuasitoricManifold` and weakly equivariant homeomorphism between its fixed-point locus and `SmallCoverManifold F Λ.modTwoReduction`.
- `TopologicalSpace.eq_and_exists_geomNerve_equiv_of_smallCoverWeakEquivariantHomeomorph`, `TopologicalSpace.exists_unimodularlySplit_of_weakEquivariantHomeomorph_quasitoricConjFixed`: orbit-strata nerve reconstruction for compact simple $H$-polytopes and quasitoric realizability obstruction, together with concrete `Nontrivial` witnesses.

**Literature-linked results**

- *theorem, exact match* — Small cover quotient M(P, lambda), orbit homeomorphism M / (Z/2)^n ≃ X, and real-locus homeomorphism Fix(tau) ≃ M(P, lambda mod 2). (5 declarations; Davis & Januszkiewicz 1991; Buchstaber & Panov 2015)
- *theorem, exact match* — Hausdorffness of small covers and reconstruction of combinatorial facet nerves from weakly equivariant homeomorphisms. (4 declarations; Davis & Januszkiewicz 1991; Masuda & Panov 2003)

**Sources**: [Davis & Januszkiewicz 1991](https://doi.org/10.1215/s0012-7094-91-06217-4), *Convex polytopes, Coxeter orbifolds and torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Masuda & Panov 2003](https://arxiv.org/abs/math/0306100), *On the cohomology of torus manifolds*


### Stanley–Reisner Ideals, Face Rings, Minimal Non-Faces, and Flag Complexes

`PaperLib.AlgebraicTopology.ToricTopology.StanleyReisner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/StanleyReisner.lean) · 100 public theorems · 22 definitions · 1,089 lines

This module develops squarefree monomials, minimal finite non-faces, flag simplicial complexes, Stanley–Reisner ideals, and Stanley–Reisner face rings over arbitrary vertex types `ι` and commutative semirings or rings `R`, without finiteness or decidability assumptions on `ι`.

**Main declarations**

- `LowerSet.IsMinimalNonFace`, `LowerSet.exists_subset_isMinimalNonFace`, `PreAbstractSimplicialComplex.IsMinimalNonFace`, `AbstractSimplicialComplex.IsMinimalNonFace`, `PreAbstractSimplicialComplex.IsFlag`, `AbstractSimplicialComplex.IsFlag`: minimal finite non-faces, flag complexes, and minimal non-face cardinality characterizations.
- `MvPolynomial.squarefreeMonomial`, `MvPolynomial.stanleyReisnerIdeal`, `PreAbstractSimplicialComplex.stanleyReisnerIdeal`, `AbstractSimplicialComplex.stanleyReisnerIdeal`, `MvPolynomial.mem_stanleyReisnerIdeal_iff`, `MvPolynomial.stanleyReisnerIdeal_eq_span_isMinimalNonFace`, `MvPolynomial.stanleyReisnerIdeal_sup`, `MvPolynomial.stanleyReisnerIdeal_inf`, `MvPolynomial.stanleyReisnerIdeal_iSup`, `MvPolynomial.squarefreeMonomial_mem_stanleyReisnerIdeal_iff`, `PreAbstractSimplicialComplex.stanleyReisnerIdeal_le_stanleyReisnerIdeal_iff`, `AbstractSimplicialComplex.stanleyReisnerIdeal_le_stanleyReisnerIdeal_iff`: squarefree monomials, Stanley–Reisner ideals, support criterion, De Morgan laws, and faithfulness.
- `MvPolynomial.stanleyReisnerIdeal_eq_iInf_span_X_compl`, `MvPolynomial.stanleyReisnerIdeal_isRadical`, `MvPolynomial.StanleyReisnerRing`, `MvPolynomial.stanleyReisnerMk`, `MvPolynomial.stanleyReisnerVar`, `PreAbstractSimplicialComplex.StanleyReisnerRing`, `AbstractSimplicialComplex.StanleyReisnerRing`: variable-ideal intersection, radicality, and Stanley–Reisner face rings.
- `AbstractSimplicialComplex.isFlag_iff_stanleyReisnerIdeal_eq_span_card_two`, `MvPolynomial.stanleyReisnerFactor`, `MvPolynomial.stanleyReisnerInl`, `MvPolynomial.stanleyReisnerInr`, `MvPolynomial.stanleyReisnerSumJoinAlgEquiv`, `PreAbstractSimplicialComplex.stanleyReisnerJoinAlgEquiv`, `AbstractSimplicialComplex.stanleyReisnerJoinAlgEquiv`: quadratic flag criterion, functorial quotient maps, and join tensor-product isomorphisms.
- `AbstractSimplicialComplex.isFlag_bot_fin_three`, `AbstractSimplicialComplex.stanleyReisnerIdeal_bot_fin_three`, `AbstractSimplicialComplex.not_isFlag_simplexBoundaryUniv_fin_three`, `AbstractSimplicialComplex.isMinimalNonFace_simplexBoundaryUniv_fin_three_iff`, `AbstractSimplicialComplex.not_isMinimalNonFace_pair_simplexBoundaryUniv_fin_three`, `AbstractSimplicialComplex.not_isMinimalNonFace_univ_bot_fin_three`, `AbstractSimplicialComplex.stanleyReisnerIdeal_simplexBoundaryUniv_fin_three`, `AbstractSimplicialComplex.span_card_two_simplexBoundaryUniv_fin_three_ne_stanleyReisnerIdeal`: flag, non-flag, and `IsMinimalNonFace` `Fin 3` witnesses.

**Literature-linked results**

- *theorem, exact match* — Minimal non-faces, flag simplicial complexes, Stanley-Reisner ideal I_K and face ring R[K], and join tensor isomorphism. (8 declarations; Stanley 1996; Buchstaber & Panov 2015)
- *theorem, exact match* — Quadratic generation of I_K iff K is a flag complex and Stanley-Reisner ring preservation under simplicial joins. (3 declarations; Stanley 1996; Buchstaber & Panov 2015)

**Sources**: [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*


### Complexity-One Linear Torus Quotients and Corner Sectors

`PaperLib.AlgebraicTopology.ToricTopology.TorusQuotientSector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ToricTopology/TorusQuotientSector.lean) · 65 public theorems · 40 definitions · 1,047 lines

Flags: 1 formalization caveat

For $(S^1)^n \curvearrowright \mathbb{C}^n$ and weights $c : \mathrm{Fin}\,n \to \mathbb{Z}$, the codimension-one relation subgroup $T_c = \{t \in (S^1)^n \mid \prod_i t_i^{c_i} = 1\}$ models linear complexity-one torus actions. We establish: (1) orthant boundary flattening $\partial \mathbb{R}_{\ge 0}^m \cong H_m \cong \mathbb{R}^{m - 1}$ and half-space splitting $\mathbb{R}_{\ge 0}^k \cong \mathbb{R}^{k - 1} \times \mathbb{R}_{\ge 0}$; (2) primitivity, path-connectedness, weight-matrix realization of $T_c$, and general-position criteria; (3) the general-position quotient $\mathbb{C}^m / T_c \cong H_m \times \mathbb{C} \cong \mathbb{R}^{m + 1}$ requiring only $0 < m$ and $\forall i,\, c_i \neq 0$; (4) the split corner-sector homeomorphism $\mathbb{C}^n / T_c \cong \mathbb{R}^{m + 1} \times \mathbb{R}_{\ge 0}^{n - m}$ (and half-space form $\mathbb{R}^n \times \mathbb{R}_{\ge 0}$ for $0 < m < n$, plus $c = 0$); (5) positive, boundary-sector, non-primitive, and disconnectedness sharpness witnesses.

**Main declarations**

- `OrthantBoundary`, `ZeroSumSpace`, `finMin`, `finAvg`, `orthantBoundaryHomeoZeroSum`, `zeroSumSpaceHomeoFinSucc`, `zeroSumSpaceHomeoFin`, `orthantBoundaryHomeoFin`, `nnrealPowHomeoBoundaryProd`, `nnrealPowHomeoHalfSpace`, `relationChar`, `relationSubtorus`, `IsPrimitiveWeights`, `isPrimitiveWeights_iff_gcd_eq_one`, `relationCharSection`, `isPrimitiveWeights_iff_forall_prime_not_dvd`, `exists_real_lift_sum_zero`, `pathConnectedSpace_relationSubtorus`, `weightLinearMap`, `relationKernel`, `range_weightLinearMap_circleTorusHom_eq`, `IsGeneralPositionWeights`, `unitPhase`, `generalPositionMap`, `isProperMap_generalPositionMap`, `quotientHomeoOfClosedMap`, `quotientHomeoOfSection`, `quotientRelationSubtorusHomeo`, `quotientRelationSubtorusHomeoFin`, `quotientRelationSubtorusHomeoEuclidean`, `complexOrbitCircleHomeoNNReal`, `piComplexOrbitFullTorusHomeo`, `supportCard`, `cornerDepth`, `quotientRelationSubtorusSplitHomeo`, `quotientRelationSubtorusCornerHomeo`, `quotientRelationSubtorusHalfSpaceHomeo`, `quotientRelationSubtorusZeroHomeo`, `quotientRelationSubtorusZeroHalfSpaceHomeo`, `quotientRelationSubtorusOneNegOneHomeo`, `quotientRelationSubtorusOneNegOneZeroHomeo`, `not_isConnected_relationSubtorus_two_two`.

**Literature-linked results**

- *theorem, narrower than source* — Orthant boundary spaces, relation subtorus T_c = ker(prod t_i^{c_i}), primitive/general-position weights, quotient homeomorphisms C^n / T_c, and corner depths. (9 declarations; Karshon & Tolman 2001; Buchstaber & Panov 2015)
- *theorem, broader than source* — Finite real arithmetic average helper used to center orthant boundary coordinates. (1 declaration; Karshon & Tolman 2001)
- *theorem, narrower than source* — Primitive-weight gcd characterization and connectedness of T_c, properness and orbit-separation of general-position quotient map, and disconnectedness for non-primitive weights. (6 declarations; Karshon & Tolman 2001; Buchstaber & Panov 2015)

**Sources**: [Karshon & Tolman 2001](https://doi.org/10.1090/s0002-9947-01-02799-4), *Centered complexity one Hamiltonian torus actions*; [Buchstaber & Panov 2015](https://doi.org/10.1090/surv/204), *Toric Topology*; [Buchstaber, Panov & Ray 2007](https://doi.org/10.17323/1609-4514-2007-7-2-219-242), *Spaces of Polytopes and Cobordism of Quasitoric Manifolds*


