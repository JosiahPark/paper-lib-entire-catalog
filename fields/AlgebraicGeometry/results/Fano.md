# Fano

Area `PaperLib.AlgebraicGeometry.Fano` of DeepMind's PaperLib: 8 modules, 453 public theorems, 136 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CubicFourfold/FanoChow` | 50 | Intersection Theory on the Fano Variety of Lines of a Cubic Fourfold |
| `CubicFourfold/Lattice` | 83 | The Cubic Fourfold Middle Cohomology Lattice, Primitive Lattice, and Root Classes |
| `DegenerationsUnobstructedFano/LaurentMutation` | 93 | Algebraic Laurent Mutations and Constant-Term Period Invariance |
| `DegenerationsUnobstructedFano/ReflexiveMinkowski/DelPezzo` | 48 | Planar Reflexive del Pezzo Polygons and Twelve-Point Duality |
| `DegenerationsUnobstructedFano/ReflexiveMinkowski/Minkowski` | 21 | Altmann Lattice Minkowski Decompositions of Planar Reflexive Polygons |
| `ExtremalModels` | 53 | Extremal $\mathbb{Q}$-Fano Basket Realizations and Plurigenus Bridges |
| `GradedQcohProjInterop/ProjModuleBridge` | 35 | Graded Quasi-Coherent Algebra and Projective-Spectrum Module Sheaf Bridges |
| `SmallQuantumFanoRing/SmallQuantumSiebert` | 70 | Small Quantum Cohomology of Projective Spaces, Grassmannians, and Siebert–Tian Presentations |

### Intersection Theory on the Fano Variety of Lines of a Cubic Fourfold

`PaperLib.AlgebraicGeometry.Fano.CubicFourfold.FanoChow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Fano/CubicFourfold/FanoChow.lean) · 50 public theorems · 12 definitions · 785 lines

Characteristic-free Schubert calculus and Grothendieck projective-bundle Chow algebra for the Fano variety of lines $F = F(X) \subset \mathrm{Gr}(2, 6)$ of a smooth cubic fourfold $X \subset \mathbb{P}^5$, modeled over an arbitrary commutative ring $R$ inside the Grassmannian Schubert ring $\mathcal{S}_{2, 4}(R)$ (`MvPolynomial.SchubertRing R 2 4`) and the rank-two Grothendieck algebra of the tautological line incidence bundle $I = \mathbb{P}_{\mathrm{sub}}(\mathcal{U}_F)$.

**Main declarations**

- `PaperLib.AlgebraicGeometry.fanoFourfoldClass`, `PaperLib.AlgebraicGeometry.fanoFourfoldPluckerClass`, `PaperLib.AlgebraicGeometry.fanoFourfoldTautDualC2`, `PaperLib.AlgebraicGeometry.fanoFourfoldSecondTypeClass`, `PaperLib.AlgebraicGeometry.fanoFourfoldTripleLineClass`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect`: fundamental class $[F] = \gamma_{4, 3}$, Plücker hyperplane class $H_F = \sigma_1$, tautological second Chern class $c_2 = \sigma_{(1, 1)}$, surface of lines of second type $[S] = 5\sigma_2$, triple-line surface $[V] = 21 c_2$, and integration functional $\int_F \alpha = \deg_{2, 4}([F]\alpha)$.
- `PaperLib.AlgebraicGeometry.fanoFourfoldTautDualC2_eq_plucker_sq_sub_sigma2`, `PaperLib.AlgebraicGeometry.fanoFourfoldSecondTypeClass_eq_tautChern`, `PaperLib.AlgebraicGeometry.fanoFourfoldClass_eq_tautChern`, `PaperLib.AlgebraicGeometry.fanoFourfoldClass_eq_sigma`, `PaperLib.AlgebraicGeometry.fanoFourfoldClass_eq_schubertSum`: the three canonical expressions for $[F]$ in $\mathcal{S}_{2, 4}(R)$.
- `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_plucker_pow_four`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_plucker_sq_mul_c2`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_c2_sq`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_plucker_sq_mul_sigma2`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_sigma2_sq`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_secondType_sq`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_secondType_mul_tripleLine`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_c2_mul_sigma2`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_tripleLine_mul_sigma2`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_plucker_sq_mul_secondType`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_sigma2_mul_secondType`: exact intersection numbers on $F$.
- `PaperLib.AlgebraicGeometry.fanoIncidenceChern`, `PaperLib.AlgebraicGeometry.FanoIncidenceChow`, `PaperLib.AlgebraicGeometry.fanoIncidenceTaut`, `PaperLib.AlgebraicGeometry.fanoIncidencePullback`, `PaperLib.AlgebraicGeometry.fanoIncidencePushforward`, `PaperLib.AlgebraicGeometry.fanoIncidenceTaut_grothendieck_relation`, `PaperLib.AlgebraicGeometry.fanoIncidencePullback_tautDualC2`, `PaperLib.AlgebraicGeometry.fanoIncidencePushforward_one`, `PaperLib.AlgebraicGeometry.fanoIncidencePushforward_taut`, `PaperLib.AlgebraicGeometry.fanoIncidencePushforward_taut_sq`, `PaperLib.AlgebraicGeometry.fanoIncidencePushforward_taut_cube`, `PaperLib.AlgebraicGeometry.fanoIncidencePushforward_taut_pow_four`, `PaperLib.AlgebraicGeometry.nontrivial_fanoIncidenceChow`, `PaperLib.AlgebraicGeometry.fanoFourfoldIntersect_int_nonvanishing`: Grothendieck projective-bundle algebra of the universal line $q \colon I \to F$, pushforward formulas $q_*(l^k)$ for $0 \le k \le 4$, and `[Nontrivial]` / nonvanishing witnesses.

**Literature-linked results**

- *theorem, exact match* — Classical intersection numbers on F(X) (including self-intersection of the surface of lines of second type), Grothendieck relation on the incidence bundle, and Segre pushforward identity. (4 declarations; Huybrechts 2023; Amerik 2010; Fulton 1998)

**Sources**: [Huybrechts 2023](https://doi.org/10.1017/9781009280020), *The Geometry of Cubic Hypersurfaces*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Amerik 2010](https://doi.org/10.5802/afst.1211), *A computation of invariants of a rational self-map*


### The Cubic Fourfold Middle Cohomology Lattice, Primitive Lattice, and Root Classes

`PaperLib.AlgebraicGeometry.Fano.CubicFourfold.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Fano/CubicFourfold/Lattice.lean) · 83 public theorems · 21 definitions · 926 lines

Integral-lattice foundations of smooth complex cubic fourfolds on `TauCeti.IntegralLattice` and `PaperLib.LinearAlgebra.IntegralLattice`:

1. **Primitive lattice $\Lambda_0 = U^{\oplus 2} \oplus E_8^{\oplus 2} \oplus A_2$**: `positiveE₈PairLattice` and `cubicFourfoldPrimitiveLattice` (rank $22$, signature $(20, 0, 2)$, discriminant $3$), `cubicFourfoldPrimitiveDiscriminantQuadraticIsometry` onto `typeAStandardQuadraticModule 2`, and the $O(\Lambda_0) \to \{\pm 1\}$ discriminant action.
2. **Full cohomology lattice $\Lambda = H^4(X, \mathbb{Z}) = \langle 3 \rangle \perp_\gamma \Lambda_0$**: `cubicFourfoldCohomologyLattice` (rank $23$, signature $(21, 0, 2)$, odd unimodular), `cubicFourfoldHyperplaneSq` ($h^2$, norm $3$), `cubicFourfoldPrimitiveToCohomology`, and `cubicFourfoldPrimitiveIsoOrthogonalHyperplaneSq`.
3. **Short and long roots**: `IsCubicShortRoot` (norm $2$), `IsCubicLongRoot` (norm $6$, $3 \mid (v, x)$), isometry invariance, and concrete `[Nontrivial]` witnesses in $\Lambda_0$.

**Main declarations**

- `PaperLib.AlgebraicGeometry.positiveE₈PairLattice`, `PaperLib.AlgebraicGeometry.cubicFourfoldPrimitiveLattice`, `PaperLib.AlgebraicGeometry.cubicFourfoldPrimitiveDiscriminantEquiv`, `PaperLib.AlgebraicGeometry.cubicFourfoldPrimitiveDiscriminantQuadraticIsometry`, `PaperLib.AlgebraicGeometry.neg_notMem_discriminantKernel_cubicFourfoldPrimitiveLattice`, `PaperLib.AlgebraicGeometry.mem_or_neg_mul_mem_discriminantKernel_cubicFourfoldPrimitiveLattice`, `PaperLib.AlgebraicGeometry.cubicFourfoldGlueEquiv`, `PaperLib.AlgebraicGeometry.cubicFourfoldCohomologyLattice`, `PaperLib.AlgebraicGeometry.cubicFourfoldHyperplaneSq`, `PaperLib.AlgebraicGeometry.cubicFourfoldPrimitiveToCohomology`, `PaperLib.AlgebraicGeometry.orthogonal_span_cubicFourfoldHyperplaneSq_eq_range`, `PaperLib.AlgebraicGeometry.cubicFourfoldPrimitiveIsoOrthogonalHyperplaneSq`, `PaperLib.AlgebraicGeometry.IsCubicShortRoot`, `PaperLib.AlgebraicGeometry.IsCubicLongRoot`, `PaperLib.AlgebraicGeometry.cubicFourfoldShortRootWitness`, `PaperLib.AlgebraicGeometry.cubicFourfoldLongRootWitness`, `PaperLib.AlgebraicGeometry.cubicFourfoldNonRootWitness`.

**Literature-linked results**

- *theorem, exact match* — Signature (20, 2), discriminant 3, discriminant group order 3, and existence of short (v^2 = 2) and long (v^2 = 6, div = 3) roots in Lambda_0. (5 declarations; Hassett 2000; Nikulin 1980; Huybrechts 2023)

**Sources**: [Hassett 2000](https://doi.org/10.1023/a:1001706324425), *Special Cubic Fourfolds*; [Huybrechts 2023](https://doi.org/10.1017/9781009280020), *The Geometry of Cubic Hypersurfaces*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Voisin 1986](https://doi.org/10.1007/bf01389270), *Théorème de Torelli pour les cubiques de P^5*


### Algebraic Laurent Mutations and Constant-Term Period Invariance

`PaperLib.AlgebraicGeometry.Fano.DegenerationsUnobstructedFano.LaurentMutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Fano/DegenerationsUnobstructedFano/LaurentMutation.lean) · 93 public theorems · 14 definitions · 1,097 lines

Classical constant-term period sequences, integral weight-slice decompositions, and Coates--Corti--Galkin--Golyshev--Kasprzyk algebraic Laurent mutations on `AddMonoidAlgebra R M` (`R[M]`), covering nonzerodivisor presentation uniqueness, dual `(-w, h)`-mutation involution, shear-automorphism realization of pure-monomial mutations, invariance of zero-weight slices and constant-term periods, and the mirror del Pezzo mutation between `ℙ¹ × ℙ¹` and `ℙ(1, 1, 2)`.

**Main declarations**

- `PaperLib.AddMonoidAlgebra.constantTermPeriod`: classical constant-term period `n ↦ (f ^ n).coeff 0`.
- `PaperLib.AddMonoidAlgebra.weightSlice`, `PaperLib.AddMonoidAlgebra.HasWeightZero`: `k`-th `w`-weight slice `f_{[w = k]}` along `w : M →+ ℤ` and zero-weight predicate, bridged to `gradeBy`.
- `PaperLib.AddMonoidAlgebra.MutationPresentation`, `PaperLib.AddMonoidAlgebra.MutationPresentation.algebraicMutation`: bundled `(w, h)`-mutation presentations `c` of `f ∈ R[M]` and algebraic mutations `μ_{w, h}(c)`.
- `PaperLib.AddMonoidAlgebra.MutationPresentation.dual`, `PaperLib.AddMonoidAlgebra.shearAddEquiv`: reversed `(-w, h)`-mutation presentation with `(c.dual hh).algebraicMutation = f`, and shear automorphism `m ↦ m + w m • a` realizing pure-monomial mutations via `AddMonoidAlgebra.domCongr`.
- `PaperLib.AddMonoidAlgebra.MutationPresentation.weightSlice_zero_mul_pow_eq`, `PaperLib.AddMonoidAlgebra.MutationPresentation.constantTermPeriod_algebraicMutation`: mutation invariance of zero-weight slices `(φ * f ^ n)_{[w = 0]}` and constant-term periods.
- `PaperLib.AddMonoidAlgebra.diamondMirrorPoly`, `PaperLib.AddMonoidAlgebra.weightedP112MirrorPoly`, `PaperLib.AddMonoidAlgebra.p2MirrorPoly`, `PaperLib.AddMonoidAlgebra.diamondMutationPresentation`: mirror del Pezzo Laurent polynomials, `(w, 1 + x y)`-mutation, rational extreme-point vertices, period agreement (`1, 0, 4, 0, 36, ...`), and separation from `p2MirrorPoly` at `n = 3` (`6 ≠ 0`).

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Coates, Corti, Galkin et al. 2013](https://doi.org/10.4171/120-1/16), *Mirror Symmetry and Fano Manifolds*; [Akhtar, Coates, Galkin & Kasprzyk 2012](https://doi.org/10.3842/sigma.2012.094), *Minkowski Polynomials and Mutations*


### Planar Reflexive del Pezzo Polygons and Twelve-Point Duality

`PaperLib.AlgebraicGeometry.Fano.DegenerationsUnobstructedFano.ReflexiveMinkowski.DelPezzo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Fano/DegenerationsUnobstructedFano/ReflexiveMinkowski/DelPezzo.lean) · 48 public theorems · 18 definitions · 574 lines

Explicit planar lattice polygons in $\mathbb{Q}^2$: the $\mathbb{P}^2$ Fano triangle, the Fano diamond ($\mathbb{P}^1 \times \mathbb{P}^1$), the degree-$6$ del Pezzo hexagon, and the scaled diamond $2 P_\diamond$. Establishes halfspace descriptions, explicit polar duals, Batyrev reflexivity, twelve-point lattice-point counts, and non-reflexivity of $2 P_\diamond$ via half-integral polar vertices.

**Main declarations**

- `PaperLib.AlgebraicGeometry.intBox2`, `PaperLib.AlgebraicGeometry.rat_affine_le_of_mem`, `PaperLib.AlgebraicGeometry.int_affine_le_of_mem`, `PaperLib.AlgebraicGeometry.mem_intBox2_of_mem`.
- `PaperLib.AlgebraicGeometry.p2FanoVertices`, `PaperLib.AlgebraicGeometry.p2FanoPolytope`, `PaperLib.AlgebraicGeometry.p2FanoDualVertices`, `PaperLib.AlgebraicGeometry.p2FanoDualPolytope`, `PaperLib.AlgebraicGeometry.ratPolarDual_p2FanoPolytope`, `PaperLib.AlgebraicGeometry.isReflexiveRatPolytope_p2FanoPolytope`, `PaperLib.AlgebraicGeometry.isReflexiveRatPolytope_p2FanoDualPolytope`, `PaperLib.AlgebraicGeometry.card_p2FanoNonzero_add_dual`.
- `PaperLib.AlgebraicGeometry.fanoDiamondVertices`, `PaperLib.AlgebraicGeometry.fanoDiamondPolytope`, `PaperLib.AlgebraicGeometry.fanoDiamondDualVertices`, `PaperLib.AlgebraicGeometry.fanoDiamondDualPolytope`, `PaperLib.AlgebraicGeometry.ratPolarDual_fanoDiamondPolytope`, `PaperLib.AlgebraicGeometry.isReflexiveRatPolytope_fanoDiamondPolytope`, `PaperLib.AlgebraicGeometry.isReflexiveRatPolytope_fanoDiamondDualPolytope`, `PaperLib.AlgebraicGeometry.card_fanoDiamondNonzero_add_dual`.
- `PaperLib.AlgebraicGeometry.delPezzoHexagonVertices`, `PaperLib.AlgebraicGeometry.delPezzoHexagonPolytope`, `PaperLib.AlgebraicGeometry.delPezzoHexagonDualVertices`, `PaperLib.AlgebraicGeometry.delPezzoHexagonDualPolytope`, `PaperLib.AlgebraicGeometry.ratPolarDual_delPezzoHexagonPolytope`, `PaperLib.AlgebraicGeometry.isReflexiveRatPolytope_delPezzoHexagonPolytope`, `PaperLib.AlgebraicGeometry.isReflexiveRatPolytope_delPezzoHexagonDualPolytope`, `PaperLib.AlgebraicGeometry.card_delPezzoHexagonNonzero_add_dual`.
- `PaperLib.AlgebraicGeometry.scaledDiamondVertices`, `PaperLib.AlgebraicGeometry.scaledDiamondPolytope`, `PaperLib.AlgebraicGeometry.halfSquareRatVertices`, `PaperLib.AlgebraicGeometry.hasZeroInRadialInterior_scaledDiamondPolytope`, `PaperLib.AlgebraicGeometry.two_smul_e0_mem_scaledDiamondPolytope`, `PaperLib.AlgebraicGeometry.ratPolarDual_scaledDiamondPolytope`, `PaperLib.AlgebraicGeometry.halfSquareRatVertices_not_mem_range_intToRatVec`, `PaperLib.AlgebraicGeometry.halfSquareVertex_not_mem_range_intToRatVec`, `PaperLib.AlgebraicGeometry.not_isReflexiveRatPolytope_scaledDiamondPolytope`.

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Batyrev 1993](https://doi.org/10.48550/arxiv.alg-geom/9310003), *Dual Polyhedra and Mirror Symmetry for Calabi-Yau Hypersurfaces in Toric Varieties*; [Poonen & Rodriguez-Villegas 2000](https://doi.org/10.1080/00029890.2000.12005186), *Lattice Polygons and the Number 12*


### Altmann Lattice Minkowski Decompositions of Planar Reflexive Polygons

`PaperLib.AlgebraicGeometry.Fano.DegenerationsUnobstructedFano.ReflexiveMinkowski.Minkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Fano/DegenerationsUnobstructedFano/ReflexiveMinkowski/Minkowski.lean) · 21 public theorems · 10 definitions · 448 lines

Altmann lattice Minkowski decompositions for planar lattice polygons in $\mathbb{Q}^2$ and one-dimensional lattice segments in $\mathbb{Q}^1$: halfspace characterization and failure of reflexivity for the standard unit triangle $\Delta_2$, lattice Minkowski-indecomposability of $\Delta_2$, nontrivial Minkowski decompositions of $[0, 2]$ and the unit square $\square_2$, lattice-point cardinality invariance under lattice translation, and the two inequivalent decompositions of the degree-$6$ del Pezzo hexagon $P_{\mathrm{hex}}$ (two triangles versus segment plus parallelogram).

**Main definitions**

- `PaperLib.AlgebraicGeometry.standardUnitTriangleVertices`, `PaperLib.AlgebraicGeometry.standardUnitTriangle`: vertex set and rational convex hull of $\Delta_2 \subseteq \mathbb{Q}^2$.
- `PaperLib.AlgebraicGeometry.segmentZeroTwoVertices`, `PaperLib.AlgebraicGeometry.segmentZeroOneVertices`: vertex sets of $[0, 2]$ and $[0, 1]$ in $\mathbb{Z}^1$.
- `PaperLib.AlgebraicGeometry.unitSquareVertices`, `PaperLib.AlgebraicGeometry.unitHorizSegVertices`, `PaperLib.AlgebraicGeometry.unitVertSegVertices`: vertex sets of $\square_2$ and the unit coordinate segments in $\mathbb{Z}^2$.
- `PaperLib.AlgebraicGeometry.hexTriPosVertices`, `PaperLib.AlgebraicGeometry.hexTriNegVertices`, `PaperLib.AlgebraicGeometry.hexParallelogramVertices`: Altmann Minkowski summand vertex sets for the degree-$6$ del Pezzo hexagon $P_{\mathrm{hex}}$.

**Main results**

- `PaperLib.AlgebraicGeometry.mem_standardUnitTriangle_iff`, `PaperLib.AlgebraicGeometry.convex_standardUnitTriangle`, `PaperLib.AlgebraicGeometry.zero_mem_standardUnitTriangle`, `PaperLib.AlgebraicGeometry.intToRatVec_mem_standardUnitTriangle_iff`, `PaperLib.AlgebraicGeometry.not_hasZeroInRadialInterior_standardUnitTriangle`, `PaperLib.AlgebraicGeometry.not_isReflexiveRatPolytope_standardUnitTriangle`: halfspace and lattice-point characterizations of $\Delta_2$, origin boundary membership, and failure of reflexivity.
- `PaperLib.AlgebraicGeometry.subsingleton_or_of_standardUnitTriangle_eq_add`, `PaperLib.AlgebraicGeometry.isLatticeMinkowskiIndecomposable_standardUnitTriangleVertices`: lattice Minkowski-indecomposability of $\Delta_2$ over $\mathbb{Z}^2$.
- `PaperLib.AlgebraicGeometry.ratLatticePolytope_segmentZeroTwo_eq_add`, `PaperLib.AlgebraicGeometry.hasNontrivialLatticeMinkowskiDecomp_segmentZeroTwo`, `PaperLib.AlgebraicGeometry.ratLatticePolytope_unitSquare_eq_add`, `PaperLib.AlgebraicGeometry.hasNontrivialLatticeMinkowskiDecomp_unitSquareVertices`: nontrivial lattice Minkowski decompositions of $[0, 2]$ and $\square_2$.
- `PaperLib.AlgebraicGeometry.card_latticePoints_eq_of_vadd_eq`: invariance of lattice-point cardinality under lattice translation.
- `PaperLib.AlgebraicGeometry.delPezzoHexagonPolytope_eq_two_triangles`, `PaperLib.AlgebraicGeometry.delPezzoHexagonPolytope_eq_segment_add_parallelogram`, `PaperLib.AlgebraicGeometry.hasNontrivialLatticeMinkowskiDecomp_delPezzoHexagonVertices`, `PaperLib.AlgebraicGeometry.intToRatVec_mem_hexTriPos_iff`, `PaperLib.AlgebraicGeometry.intToRatVec_mem_hexTriNeg_iff`, `PaperLib.AlgebraicGeometry.intToRatVec_mem_unitHorizSeg_iff`, `PaperLib.AlgebraicGeometry.intToRatVec_mem_hexParallelogram_iff`, `PaperLib.AlgebraicGeometry.delPezzoHexagon_minkowski_summands_not_lattice_translate`: the two Altmann Minkowski decompositions of $P_{\mathrm{hex}}$ and their lattice-translate inequivalence.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex bodies: the Brunn-Minkowski theory*


### Extremal $\mathbb{Q}$-Fano Basket Realizations and Plurigenus Bridges

`PaperLib.AlgebraicGeometry.Fano.ExtremalModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Fano/ExtremalModels.lean) · 53 public theorems · 8 definitions · 722 lines

Plurigenus bridges comparing Reid's orbifold Euler characteristic with weighted hypersurface and complete-intersection Hilbert functions on $X_{10} \subset \mathbb{P}_K(1^4, 5)$ and $X_{6, 8} \subset \mathbb{P}_K(1, 1, 2, 2, 3, 4)$, together with six explicit extremal weighted and torsion Kawamata--Viehweg $\mathbb{Q}$-Fano basket models using cyclic class-group restriction homomorphisms from `ZMod.mulCastHom`:

1. Weighted hypersurface Fano baskets `PaperLib.AlgebraicGeometry.Fano.fanoBasketWeightedX6` ($q_{\mathbb{Q}} = 3$, $g = 7$), `PaperLib.AlgebraicGeometry.Fano.fanoBasketWeightedX10` ($q_{\mathbb{Q}} = 5$, $g = 5$), and `PaperLib.AlgebraicGeometry.Fano.fanoBasketWeightedX14` ($q_{\mathbb{Q}} = 7$, $g = 2$), matching `h0Twist` for $0 \le D \le 7$.
2. Extremal torsion Fano baskets `PaperLib.AlgebraicGeometry.Fano.fanoBasketTorsionIndex3` ($(q_{\mathbb{Q}}, q_{\mathrm{W}}) = (3, 1)$, `ZMod 3`), `PaperLib.AlgebraicGeometry.Fano.fanoBasketTorsionIndex4` ($(q_{\mathbb{Q}}, q_{\mathrm{W}}) = (4, 1)$, `ZMod 2`, witnessing sharpness of Prokhorov's bound $q_{\mathbb{Q}} \le 4$), and `PaperLib.AlgebraicGeometry.Fano.fanoBasketTorsionIndex7` ($(q_{\mathbb{Q}}, q_{\mathrm{W}}) = (7, 7)$, `ZMod 2`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.Fano.fanoBasketWeightedX6`, `PaperLib.AlgebraicGeometry.Fano.fanoBasketWeightedX10`, `PaperLib.AlgebraicGeometry.Fano.fanoBasketWeightedX14`: weighted hypersurface $\mathbb{Q}$-Fano baskets for $X_6$, $X_{10}$, and $X_{14}$ over `ZMod 1`.
- `PaperLib.AlgebraicGeometry.Fano.fanoBasketTorsionIndex3`, `PaperLib.AlgebraicGeometry.Fano.fanoBasketTorsionIndex4`, `PaperLib.AlgebraicGeometry.Fano.fanoBasketTorsionIndex7`: extremal torsion $\mathbb{Q}$-Fano baskets of indices $3$, $4$, and $7$.

**Main results**

- Inside `namespace PaperLib.AlgebraicGeometry.Fano`:
- `reidOrbifoldEulerChar_eq_weightedHypersurfaceX10_h0Pluricanonical` and `reidOrbifoldEulerChar_weightedHypersurfaceX10_values`: plurigenus bridge on $X_{10} \subset \mathbb{P}_K(1^4, 5)$ for $2 \le m \le 4$.
- `reidOrbifoldEulerChar_eq_weightedCompleteIntersectionX68_koszulHilbertTwist` and `reidOrbifoldEulerChar_weightedCompleteIntersectionX68_values`: Koszul Hilbert-twist bridge on $X_{6, 8} \subset \mathbb{P}_K(1, 1, 2, 2, 3, 4)$ for $2 \le m \le 3$.
- Kawamata--Viehweg, Bogomolov--Miyaoka, second Chern pairing, genus, Hilbert-twist agreement, Weil-index, and non-Cartier support theorems for the six extremal $\mathbb{Q}$-Fano baskets.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Graded Quasi-Coherent Algebra and Projective-Spectrum Module Sheaf Bridges

`PaperLib.AlgebraicGeometry.Fano.GradedQcohProjInterop.ProjModuleBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Fano/GradedQcohProjInterop/ProjModuleBridge.lean) · 35 public theorems · 15 definitions · 1,243 lines

Interoperability bridges between graded quasi-coherent `𝒪_X`-algebras, relative `Proj`, and associated sheaves of `ℤ`-graded modules on `Proj`:

1. **Degree-zero subalgebra and transported grading**: canonical `Γ(X, U)`-algebra equivalence `gradedQuasicoherentDegreeZeroSubalgebra A U`, compatible with `gradedSectionsEquiv`, `ιTotal`, open restrictions, and graded algebra morphisms, plus `transportGrading` and `projTransportGradingIso`.
2. **Affine relative `Proj` compatibility**: over `[IsAffine X]`, compatibility of `gradedSectionsEquiv`, `relativeProjIsoProj`, `Proj.toSpecZero`, `relativeSpecIsoSpec`, `relativeSpecToBase`, and basic-open restriction.
3. **Exactness of `Proj.gradedModuleSheaf.map`**: stalkwise and sheaf-level exactness and short exactness of `M ↦ M~` on degree-preserving `A`-linear maps.
4. **Pullback and functoriality**: section pullback, pushforward comparison, adjoint pullback `(Proj.map f hf)^* M~ ⟶ N~` on `const m s`, identity/composition laws, and witnesses over `Spec ℚ` and `ℙ¹_ℚ`.

**Main declarations**

- `gradedQuasicoherentDegreeZeroSubalgebra`, `gradedQuasicoherentDegreeZeroToTotalAlgHom`, `transportGrading`, `projTransportGradingIso`.
- `gradedSectionsEquiv_affineProj_compat`, `gradedSectionsEquiv_affineProj_toSpecCoeff`, `gradedSectionsEquiv_affineProj_relativeSpec_compat`, `gradedSectionsEquiv_affineProj_basicOpen_restrict`.
- `projGradedModuleSheaf_map_exact_stalk_fun`, `projGradedModuleSheaf_map_exact_stalk`, `projGradedModuleSheaf_map_shortExact_stalk`, `projGradedModuleSheaf_map_exact`, `projGradedModuleSheaf_map_shortExact`.
- `gradedModuleSheafComap`, `gradedModuleSheafPushforwardMap`, `projGradedModuleSheafPullbackMap`, `projGradedModuleSheaf_const_pullback`, `projGradedModuleSheaf_pullback_id`, `projGradedModuleSheaf_pullback_comp`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Small Quantum Cohomology of Projective Spaces, Grassmannians, and Siebert–Tian Presentations

`PaperLib.AlgebraicGeometry.Fano.SmallQuantumFanoRing.SmallQuantumSiebert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Fano/SmallQuantumFanoRing/SmallQuantumSiebert.lean) · 70 public theorems · 38 definitions · 1,481 lines

This module develops three foundational algebraic constructions in small quantum cohomology:

1. **Siebert–Tian presentation**: `SiebertTianPresentation`, `siebertTian_transitionMatrix_det_eq_one`, `siebertTian_evQ_surjective`, `siebertTian_ker_evQ`, `siebertTianQuantumPresentationIso`, and `siebertTianQuantumPresentationMvIso`.
2. **Projective space $\mathrm{QH}^*(\mathbb{P}^n)$**: `ProjectiveSmallQuantumCohom n Λ q`, `hyperplaneClass_pow_succ`, `projectiveSpaceSmallQuantumCohomIso`, `projectiveSpace_smallQuantumCohom_iso`, residue Poincaré pairing symmetry/Frobenius/nondegeneracy, and the Seidel `ZMod (n + 1)` action instantiated on `TauCeti.NovikovSeries R ℚ (Rat.castHom ℝ)`.
3. **Grassmannians $\mathrm{QH}^*(\mathrm{Gr}(k, k + m))$**: `schubertCompletePoly`, `quantumGiambelliPoly`, `GrassmannSmallQuantumCohom`, the `k = 1` isomorphism, the complete quantum Pieri/Giambelli relations of $\mathrm{Gr}(2, 4)$, and the explicit Siebert–Tian presentation `projectiveSiebertTianPresentation` for all `n : ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`qZeroEval`, `qZeroEval_def`, `qZeroEval_X_inl`, `qZeroEval_X_inr`, `xLift`, `xLift_def`, `xLift_X`, `qZeroEval_xLift`, `qLift`, `qLift_def`, `qLift_X`, `SiebertTianPresentation`, `SiebertTianPresentation.transitionMatrix`, `SiebertTianPresentation.transitionMatrix_apply`, `siebertTian_transitionMatrix_det_eq_one`, `siebertTian_evQ_surjective`, `siebertTian_ker_evQ`, `siebertTianQuantumPresentationIso`, `siebertTianQuantumPresentationIso_mk`, `siebertTianQuantumPresentationIso_qLift`, `SiebertTianPresentation.iterQuantRel`, `siebertTianQuantumPresentationMvIso`, `ProjectiveSmallQuantumCohom`, `zero_coeff`, `one_coeff`, `add_coeff`, `neg_coeff`, `sub_coeff`, `smul_coeff`, `mul_coeff`, `algebraMap_coeff`, `algebraMap_eq_smul_one`, `basis`, `basis_coeff`, `basis_zero`, `hyperplaneClass`, `hyperplaneClass_def`, `hyperplaneClass_eq_basis`, `hyperplaneClass_zero`, `hyperplaneClass_pow_succ` …

**Sources**: [Fulton & Pandharipande 1997](https://doi.org/10.1090/pspum/062.2/1492534), *Notes on stable maps and quantum cohomology*; [McDuff & Salamon 2004](https://openalex.org/W1519907557), *J-holomorphic Curves and Symplectic Topology*; [Siebert & Tian 1997](https://doi.org/10.4310/ajm.1997.v1.n4.a2), *On quantum cohomology rings of Fano manifolds and a formula of Vafa and Intriligator*; [Bertram 1997](https://doi.org/10.1006/aima.1997.1627), *Quantum Schubert Calculus*


