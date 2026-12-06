# Tropical

Area `PaperLib.AlgebraicGeometry.Tropical` of DeepMind's PaperLib: 17 modules, 828 public theorems, 285 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineToric` | 81 | Extended Real Topological Monoid and Affine Extended Tropicalizations |
| `BerkovichFan` | 30 | Global Toric Berkovich Spaces, Kato Stratum Comparisons, and Fan Retractions |
| `BerkovichSkeleton` | 69 | Payne's Berkovich–Tropical Analytification Bridge and Affine Toric Skeletons |
| `ConeComplex` | 67 | Generalized Extended Orthant Cone Complexes and Finite-Group Cone Quotients |
| `ConeComplexStarSubdiv/ConeComplexSubdivision` | 42 | Rational Cone Complexes, Star Subdivisions, and Common Refinements |
| `ConeOrbit` | 36 | Face Localization Embeddings and Affine Tropical Orbit Stratifications |
| `Curve/Basic` | 40 | Tropical Curves, End-Compactification, and Rational Functions |
| `Curve/ChipFiring` | 47 | Tropical Curve Chip Firing, Lattice Isometries, and Morphisms |
| `Curve/FiniteGeneration` | 5 | Finite Generation of the Rational Function Semifield of a Tropical Curve |
| `Curve/Subdivision` | 15 | Model Subdivisions and Morphism Criterion for Tropical Curves |
| `ExtendedFan` | 54 | Kajiwara–Payne Extended Tropical Toric Varieties, Orbit Stratification, and Compactness |
| `GraphHomology` | 77 | First Homology, Spanning Trees, and Edge Contractions of Dual Graphs |
| `Scheme` | 78 | Giansiracusa Bend Congruences, Affine Bend Loci, and Tropical Schemes |
| `ToricDivisor` | 106 | Toric Cartier Support Functions, Convexity, and Support Polyhedra |
| `ViroPatchworking/Basic` | 58 | Univariate Real-Exponent Viro Families and Lower-Hull Subdivisions |
| `ViroPatchworking/LinearProd` | 19 | Products of Viro Linear Factors and Subdivision Witnesses |
| `ViroPatchworking/Theorem` | 4 | Univariate Binomial Viro Patchworking Theorem |

### Extended Real Topological Monoid and Affine Extended Tropicalizations

`PaperLib.AlgebraicGeometry.Tropical.AffineToric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/AffineToric.lean) · 81 public theorems · 20 definitions · 987 lines

This module develops the topological monoid structure on the extended real line `WithTop ℝ = ℝ ∪ {⊤}` and the affine extended tropicalization `TauCeti.Toric.AffineExtendedTrop S` of additive commutative monoids and dual semigroups of lattice-rational cones:

1. **Extended real topological monoid (`WithTop ℝ`)**: explicit order-reversing order isomorphisms and homeomorphisms `WithTop.realOrderIsoUnitIco`, `WithTop.nonnegRealOrderIsoUnitIcc`, and `WithTop.nnrealNegLogOrderIso`, deducing local compactness, non-compactness of `WithTop ℝ`, compactness and closedness of `Set.Icc (0 : WithTop ℝ) ⊤`, openness and density of `ℝ` in `WithTop ℝ`, and global continuity of `+` (`ContinuousAdd`) and `min`.
2. **Affine extended tropicalizations (`TauCeti.Toric.AffineExtendedTrop`)**: the space `AffineExtendedTrop S` of additive monoid homomorphisms `S →+ WithTop ℝ` with its monomial evaluation topology, closed embedding into `S → WithTop ℝ`, compactness of `AffineExtendedTrop.nonnegLocus`, contravariant functoriality `AffineExtendedTrop.comap`, non-compactness of `AffineExtendedTrop ℕ ≃ₜ WithTop ℝ`, closed embedding into `Fin r → WithTop ℝ` for finite generating families (yielding second countability, metrizability, and local compactness for finitely generated monoids), the continuous Kato support map `AffineExtendedTrop.katoSupport`, and closedness of compatibility on submonoid joins.
3. **Dual-semigroup bipolarity and tropical torus action**: `mem_iff_forall_dualSemigroup_nonneg` for arbitrary lattice-rational cones `σ`, the tropical torus inclusion `TauCeti.Toric.ofVector`, and the continuous additive action of `V` on `AffineExtendedTrop (dualSemigroup hi σ)`.

**Main declarations**

- `WithTop.expNeg`, `WithTop.negLog`, `WithTop.nnrealNegLogOrderIso`, `WithTop.nnrealNegLogHomeomorph`, `WithTop.realOrderIsoUnitIco`, `WithTop.realHomeomorphUnitIco`, `WithTop.nonnegRealOrderIsoUnitIcc`, `WithTop.nonnegRealHomeomorphUnitIcc`, `WithTop.instLocallyCompactSpaceReal`, `WithTop.instContinuousAddReal`: order homeomorphisms and global continuity of addition on `WithTop ℝ`.
- `TauCeti.Toric.AffineExtendedTrop`, `TauCeti.Toric.AffineExtendedTrop.nonnegLocus`, `TauCeti.Toric.AffineExtendedTrop.comap`, `TauCeti.Toric.AffineExtendedTrop.natHomeomorph`, `TauCeti.Toric.AffineExtendedTrop.nontrivial_nat`, `TauCeti.Toric.AffineExtendedTrop.zero_mem_nonnegLocus_nat`, `TauCeti.Toric.AffineExtendedTrop.natHomeomorph_symm_neg_one_notMem_nonnegLocus`, `TauCeti.Toric.AffineExtendedTrop.genEmbedding`, `TauCeti.Toric.AffineExtendedTrop.katoSupport`: affine extended tropicalization and its topological properties.
- `TauCeti.Toric.IsLatticeRational.mem_iff_forall_dualSemigroup_nonneg`, `TauCeti.Toric.ofVector`, `TauCeti.Toric.instAddActionVectorAffineExtendedTrop`, `TauCeti.Toric.instContinuousVAddVectorAffineExtendedTrop`: rational cone bipolarity and continuous tropical torus action.

**Literature-linked results**

- *theorem, exact match* — Dual-cone membership characterization and continuity of the real torus embedding into affine extended tropicalizations. (3 declarations; Kajiwara 2008; Payne 2009)

**Sources**: [Kajiwara 2008](https://doi.org/10.1090/conm/460/09018), *Tropical toric geometry*; [Payne 2009](https://doi.org/10.4310/mrl.2009.v16.n3.a13), *Analytification is the limit of all tropicalizations*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### Global Toric Berkovich Spaces, Kato Stratum Comparisons, and Fan Retractions

`PaperLib.AlgebraicGeometry.Tropical.BerkovichFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/BerkovichFan.lean) · 30 public theorems · 9 definitions · 784 lines

Building on `PaperLib.AlgebraicGeometry.Tropical.BerkovichSkeleton` and `PaperLib.AlgebraicGeometry.Tropical.ExtendedFan`, this module glues affine Berkovich toric charts across finite toric fans and establishes the global Payne skeleton retraction and Kato characteristic comparisons. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Toric.faceMonoidAlgHom`, `PaperLib.Toric.faceBerkovichMap`: contravariant Berkovich face localizations between affine toric charts.
- `PaperLib.Toric.Fan.BerkovichChartSigma`, `PaperLib.Toric.Fan.berkovichChartRel`, `PaperLib.Toric.Fan.berkovichChartSetoid`, `PaperLib.Toric.Fan.BerkovichToric`, `PaperLib.Toric.Fan.berkovichChart`: glued Berkovich toric space and affine chart inclusions.
- `PaperLib.Toric.Fan.berkovichTropMap`, `PaperLib.Toric.Fan.berkovichGaussSkeleton`: global tropicalization projection and Payne Gauss skeleton section.

**Main results**

- `PaperLib.Toric.monoidAlgTrop_mem_tropConeStratum_iff`, `PaperLib.Toric.monoidAlgTrop_mem_tropConeStratum_iff_preimage_supp`: affine Kato fan characteristic comparisons.
- `PaperLib.Toric.isOpenEmbedding_faceBerkovichMap_of_inf_ker_eq`, `PaperLib.Toric.IsLatticeRational.isOpenEmbedding_faceBerkovichMap`: open topological embeddings for face localizations of affine Berkovich toric charts.
- `PaperLib.Toric.Fan.isOpenEmbedding_berkovichChart`, `PaperLib.Toric.Fan.isClosed_setOf_berkovichChart_eq`, `PaperLib.Toric.Fan.instT2SpaceBerkovichToric`: open chart embeddings, closed overlap loci, and Hausdorffness of `BerkovichToric Φ R`.
- `PaperLib.Toric.Fan.berkovichTropMap_berkovichGaussSkeleton`, `PaperLib.Toric.Fan.surjective_berkovichTropMap`, `PaperLib.Toric.Fan.isClosedEmbedding_berkovichGaussSkeleton`, `PaperLib.Toric.Fan.nontrivial_berkovichToric`: global Payne fan retraction and non-vacuity.

**Literature-linked results**

- *theorem, exact match* — Section identity trop o s = id, surjectivity of tropicalization, and closed-embedding property of the toric Gauss skeleton. (3 declarations; Payne 2009; Gubler 2013)

**Sources**: [Payne 2009](https://doi.org/10.4310/mrl.2009.v16.n3.a13), *Analytification is the limit of all tropicalizations*; [Kajiwara 2008](https://doi.org/10.1090/conm/460/09018), *Tropical toric geometry*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Gubler 2013](https://doi.org/10.1090/conm/589/11745), *A Guide to Tropicalizations*


### Payne's Berkovich–Tropical Analytification Bridge and Affine Toric Skeletons

`PaperLib.AlgebraicGeometry.Tropical.BerkovichSkeleton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/BerkovichSkeleton.lean) · 69 public theorems · 13 definitions · 948 lines

Building on `PaperLib.AlgebraicGeometry.Berkovich.Spectrum` and `PaperLib.AlgebraicGeometry.Tropical.AffineToric`, this module formalizes the affine and projective-limit components of Payne's Berkovich–tropical analytification bridge across commutative rings and monoid algebras:

1. **Pre-logarithmic coordinate tropicalization, Kato support compatibility, and monomial Gauss functions**: `BerkovichSeminorm.coordTrop`, `BerkovichSeminorm.monoidAlgTrop`, contravariant functoriality, compatibility with `TauCeti.Toric.AffineExtendedTrop.katoSupport` and `BerkovichSeminorm.supp`, and `BerkovichSeminorm.monomialGaussFun`.
2. **Linearly orderable monoids, dual semigroups, and torsion counterexample**: `AddCommMonoid.IsLinearlyOrderable` across `Fin d → ℤ`, `Fin r → ℕ`, additive submonoids, finitely generated cancellative root-cancellative monoids, and `TauCeti.Toric.dualSemigroup hi σ`, together with the torsion failure of multiplicativity on `AddMonoidAlgebra ℂ (ZMod 2)`.
3. **Payne's Gauss skeleton section and projective limit comparison**: `BerkovichSeminorm.gaussSkeleton`, `BerkovichSeminorm.universalLog`, `BerkovichSeminorm.freeCoordTropLimit`, `BerkovichSeminorm.FreeCoordTropLimit`, `BerkovichSeminorm.toFreeCoordTropLimit`, and `BerkovichSpectrum.toFreeCoordTropLimit` with closed-embedding and compactness theorems.

**Main declarations**

- `BerkovichSeminorm.coordTrop`, `BerkovichSeminorm.monoidAlgTrop`, `BerkovichSeminorm.monomialGaussFun`: pre-logarithmic coordinate tropicalization, monoid-algebra tropicalization, and monomial Gauss function.
- `AddCommMonoid.IsLinearlyOrderable`, `TauCeti.Toric.instIsLinearlyOrderableDualSemigroup`, `AddCommMonoid.not_isLinearlyOrderable_zmod_two`, `BerkovichSeminorm.not_isBerkovichSeminorm_monomialGaussFun_zmod_two`: linearly orderable additive monoids, dual-semigroup orderability, and torsion sharpness witnesses.
- `BerkovichSeminorm.gaussSkeleton`, `BerkovichSeminorm.isClosedEmbedding_gaussSkeleton`, `BerkovichSeminorm.universalLog`, `BerkovichSeminorm.isClosedEmbedding_universalLog`, `BerkovichSeminorm.FreeCoordHom`, `BerkovichSeminorm.freeCoordTropLimit`, `BerkovichSeminorm.FreeCoordTropLimit`, `BerkovichSeminorm.toFreeCoordTropLimit`, `BerkovichSeminorm.isClosedEmbedding_toFreeCoordTropLimit`, `BerkovichSpectrum.toFreeCoordTropLimit`, `BerkovichSpectrum.isClosedEmbedding_toFreeCoordTropLimit`, `BerkovichSpectrum.isCompact_range_toFreeCoordTropLimit`: Payne's Gauss skeleton section and projective-limit closed embeddings.

**Literature-linked results**

- *theorem, exact match* — Closed embedding and compactness of the image of the Berkovich spectrum inside the projective limit of tropicalizations. (3 declarations; Payne 2009; Berkovich 2012)

**Sources**: [Payne 2009](https://doi.org/10.4310/mrl.2009.v16.n3.a13), *Analytification is the limit of all tropicalizations*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### Generalized Extended Orthant Cone Complexes and Finite-Group Cone Quotients

`PaperLib.AlgebraicGeometry.Tropical.ConeComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/ConeComplex.lean) · 67 public theorems · 50 definitions · 1,494 lines

ACP generalized orthant cone complexes and extended orthant cone complexes as colimits of finite nonnegative orthants `ℝ≥0^E` and extended orthants `ℝ≥0∞^E`.

**Main declarations**

- `t2Space_quotient_orbitRel_of_finite`: Hausdorffness of finite-group orbit quotients.
- `Orthant`, `ExtendedOrthant`, `coneInterior`, `orthantToExtended`, `extendedOrthantHomeomorphNonnegLocus`, `coneFaceMap`, `isClosedMap_coneFaceMap`, `coneScale`, `coneScaleHomeomorph`.
- `OrthantDiagram`, `OrthantComplex`, `ConeComplex`, `ExtendedConeComplex`, `OrthantComplex.chart`, `ConeComplex.toExtended`, `compactSpace_extendedConeComplex`, `connectedSpace_orthantComplex`.
- `IsFaceDiagram`, `OrthantComplex.stratumMap`, `OrthantComplex.stratumEquiv`, `isClosed_chart_eq`, `t2Space_extendedConeComplex`, `t2Space_coneComplex`.
- `ConeComplexHom`, `ConeComplexHom.map`, `mapCone`, `mapExtended`, `surjective_map`, `injective_map`, `isClosedEmbedding_map`, `isClosedEmbedding_mapExtended`, `isClosedEmbedding_mapCone`, `homeomorphExtended`, `homeomorphCone`.
- `finTwoSubsetDiagram`: `S₂`-folded 2-orthant witness.

**Literature-linked results**

- *theorem, exact match* — Injectivity and closed-embedding criteria for morphisms of generalized and extended cone complexes. (3 declarations; Abramovich, Caporaso & Payne 2015)

**Sources**: [Abramovich, Caporaso & Payne 2015](https://doi.org/10.24033/asens.2258), *The tropicalization of the moduli space of curves*; [Kempf, Knudsen, Mumford & Saint-Donat 1973](https://doi.org/10.1007/bfb0070318), *Toroidal Embeddings I*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### Rational Cone Complexes, Star Subdivisions, and Common Refinements

`PaperLib.AlgebraicGeometry.Tropical.ConeComplexStarSubdiv.ConeComplexSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/ConeComplexStarSubdiv/ConeComplexSubdivision.lean) · 42 public theorems · 41 definitions · 1,409 lines

This module develops polyhedral-combinatorial foundations for logarithmic Chow rings and tropical moduli spaces in `AlgebraicGeometry.LogChowDoubleRamif`:

1. `RationalConeComplex`, `RationalConeComplexHom`, `realization`, `ofFan`, `ofSimplicialDiagram`.
2. `starSubdivision_strictRefinement_unimodularStep`: unimodular star subdivision strict refinement.
3. `barycentricSimplicialDiagram_noSelfGluing` and regular `barycentricCone`.
4. `isFaceOf_inf_exists_isFaceOf`, `isToricCone_inf`, `commonRefinementFan`, `ComplexSubdivision`, and `subdivisionPoset_filteredCommonRefinement`.
5. `tropicalCurveCellCone`, Hausdorff `tropicalCurveCellQuotient`, and concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`RationalConeComplex`, `faceLatMap_id_apply`, `faceRealMap_id_apply`, `faceLatMap_comp_apply`, `faceRealMap_comp_apply`, `faceRealMap_mem_cone`, `IsRegular`, `isRegular_iff`, `IsSimplicial`, `isSimplicial_iff`, `IsRegular.isSimplicial`, `HasNoSelfGluing`, `hasNoSelfGluing_iff`, `gluingRel`, `gluingSetoid`, `realization`, `realizationChart`, `realizationChart_def`, `exists_realizationChart_eq`, `realizationChart_face`, `isEmpty_realization_iff`, `RationalConeComplexHom`, `id`, `comp`, `realizationMap`, `realizationMap_chart`, `realizationMap_id`, `realizationMap_comp`, `RationalConeComplex.ofFan`, `isRegular_ofFan_iff`, `hasNoSelfGluing_ofFan`, `RationalConeComplexHom.ofFanHom`, `orthantRealMap`, `realOrthantCone`, `isRegularCone_realOrthantCone`, `SimplicialCellDiagram`, `edgeEmbed_id_apply`, `edgeEmbed_comp_apply`, `autToPerm`, `autToPerm_apply` …

**Literature-linked results**

- *theorem, exact match* — Filtered existence of common refinements of fan subdivisions and Hausdorffness of tropical-curve cell quotients. (3 declarations; Kempf, Knudsen, Mumford & Saint-Donat 1973; Abramovich, Caporaso & Payne 2015)

**Sources**: [Kempf, Knudsen, Mumford & Saint-Donat 1973](https://doi.org/10.1007/bfb0070318), *Toroidal Embeddings I*; [Abramovich, Caporaso & Payne 2015](https://doi.org/10.24033/asens.2258), *The tropicalization of the moduli space of curves*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*


### Face Localization Embeddings and Affine Tropical Orbit Stratifications

`PaperLib.AlgebraicGeometry.Tropical.ConeOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/ConeOrbit.lean) · 36 public theorems · 8 definitions · 1,221 lines

Building on `PaperLib.AlgebraicGeometry.Tropical.AffineToric`, this module establishes open face localizations, Kato prime-ideal duality, and the affine orbit–cone correspondence on `TauCeti.Toric.AffineExtendedTrop (dualSemigroup hi σ)`:

1. **Open face localizations (`TauCeti.Toric.faceExtendedTropMap`)**: for any face `τ.IsFaceOf σ` cut out by `m₀ ∈ dualSemigroup hi σ`, restriction `faceExtendedTropMap hi hτσ` is an open topological embedding onto `{x | x m₀ ≠ ⊤}`; consequently every face of a lattice-rational cone defines an open topological embedding `IsLatticeRational.isOpenEmbedding_faceExtendedTropMap` with intrinsic range `{x | ∀ m ∈ S_σ, m_ℝ|_τ = 0 → x m ≠ ⊤}`.
2. **Prime monoid ideals and affine strata**: the order isomorphism `TauCeti.Toric.faceKatoOrderIso` between faces `F : σ.Face` and prime monoid ideals in `KatoSpectrum (Multiplicative (dualSemigroup hi σ))`, distinguished basepoints `TauCeti.Toric.tropDistinguishedPoint`, and the partition of `Trop(S_σ)` into nonempty disjoint strata `TauCeti.Toric.tropConeStratum hi F`.
3. **Quotient-space homeomorphisms and closure order**: the `V`-equivariant homeomorphism `TauCeti.Toric.tropConeStratumHomeomorph : (V ⧸ Submodule.span ℝ (F : Set V)) ≃ₜ tropConeStratum hi F`, the closure formula `closure (tropConeStratum hi F) = ⋃ G ≥ F, tropConeStratum hi G`, and the open dense torus embedding `ofVector hi σ` for toric cones.

**Main declarations**

- `TauCeti.Toric.faceExtendedTropMap`, `TauCeti.Toric.isOpenEmbedding_faceExtendedTropMap_of_inf_ker_eq`, `TauCeti.Toric.IsLatticeRational.isOpenEmbedding_faceExtendedTropMap`, `TauCeti.Toric.IsLatticeRational.range_faceExtendedTropMap`: open face localization maps.
- `TauCeti.Toric.tropConeStratum`, `TauCeti.Toric.tropDistinguishedPoint`, `TauCeti.Toric.faceKatoPoint`, `TauCeti.Toric.faceKatoOrderIso`, `TauCeti.Toric.existsUnique_mem_tropConeStratum`: prime monoid ideal correspondence and affine stratum partition.
- `TauCeti.Toric.tropConeStratumOrbitMap`, `TauCeti.Toric.nontrivial_tropConeStratum_bot`, `TauCeti.Toric.tropConeStratumHomeomorph`, `TauCeti.Toric.closure_tropConeStratum`, `TauCeti.Toric.tropConeStratum_subset_closure_iff`, `TauCeti.Toric.botHomeomorphVector`, `TauCeti.Toric.IsToricCone.isOpenEmbedding_ofVector`, `TauCeti.Toric.IsToricCone.denseRange_ofVector`: affine orbit homeomorphisms, closure order, and dense torus embedding.

**Literature-linked results**

- *theorem, exact match* — Closure hierarchy of tropical cone strata and density of the open real torus N_R inside the affine extended tropicalization. (3 declarations; Kajiwara 2008; Payne 2009)

**Sources**: [Kajiwara 2008](https://doi.org/10.1090/conm/460/09018), *Tropical toric geometry*; [Payne 2009](https://doi.org/10.4310/mrl.2009.v16.n3.a13), *Analytification is the limit of all tropicalizations*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*


### Tropical Curves, End-Compactification, and Rational Functions

`PaperLib.AlgebraicGeometry.Tropical.Curve.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/Curve/Basic.lean) · 40 public theorems · 13 definitions · 923 lines

Abstract tropical curves modeled as finite connected metric multigraphs with finitely many unbounded rays, their end-compactification `ExtPoint`, the semifield `RatFunc` of piecewise integral-affine rational functions over `MaxTropical (WithBot ℝ)`, and concrete tropical curve witnesses.

**Main declarations**

- `TropicalCurve`, `TropicalCurve.instFactIsConnected`, `TropicalCurve.instFactHasPosInfEdgeLen`, `TropicalCurve.ExtPoint`, `TropicalCurve.inftySet`, `TropicalCurve.finiteSet`, `TropicalCurve.instTopologicalSpaceExtPoint`, `TropicalCurve.isOpen_extPoint_iff`, `TropicalCurve.continuous_extPoint_finite`, `TropicalCurve.isOpenMap_extPoint_finite`, `TropicalCurve.isOpenEmbedding_extPoint_finite`, `TropicalCurve.tendsto_rayMap_atTop_infty`, `TropicalCurve.dense_finiteSet`, `TropicalCurve.t2Space_extPoint`, `TropicalCurve.compactSpace_extPoint`, `TropicalCurve.connectedSpace_extPoint`.
- `isPiecewiseIntegralAffine_const`, `isPiecewiseIntegralAffine_max`, `isPiecewiseIntegralAffine_min`, `TropicalCurve.RatFunc`, `TropicalCurve.RatFunc.const`, `TropicalCurve.RatFunc.rayLimit`, `TropicalCurve.RatFunc.tendsto_rayLimit`, `TropicalCurve.RatFunc.evalExt`, `TropicalCurve.RatFunc.continuous_evalExt`, `TropicalCurve.RatFunc.evalExt_injective`, `TropicalCurve.RatFunc.mem_range_evalExt_iff`, `TropicalCurve.RatFunc.instSemifield`, `TropicalCurve.RatFunc.ofScalarHom`, `TropicalCurve.RatFunc.instAlgebraMaxTropical`, `TropicalCurve.RatFunc.evalFinite`, `TropicalCurve.RatFunc.ext_finite`.
- Concrete witnesses `unitSegmentCurve` and `realLineCurve`.

**Literature-linked results**

- *theorem, exact match* — Extensionality of tropical rational functions on finite points and nontriviality of the two-end boundary of the tropical line. (2 declarations; Mikhalkin & Zharkov 2008; Gathmann, Kerber & Markwig 2009)

**Sources**: [Mikhalkin & Zharkov 2008](https://doi.org/10.1090/conm/465/09104), *Tropical curves, their Jacobians and theta functions*; [Gathmann, Kerber & Markwig 2009](https://doi.org/10.1112/s0010437x08003837), *Tropical fans and the moduli spaces of tropical curves*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### Tropical Curve Chip Firing, Lattice Isometries, and Morphisms

`PaperLib.AlgebraicGeometry.Tropical.Curve.ChipFiring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/Curve/ChipFiring.lean) · 47 public theorems · 12 definitions · 921 lines

Distance formulas and point chip-firing rational functions on tropical curves, primitive integer vectors and lattice length in `ℝⁿ`, local lattice isometries from tropical curves into `ℝⁿ`, loopless models, tropical curve morphisms, and isomorphisms.

**Main declarations**

- `TropicalCurve.dist_edgeMap_eq_min_of_notMem_openEdgeSet`, `TropicalCurve.dist_rayMap_eq_add_of_notMem_openRaySet`, `TropicalCurve.isPiecewiseIntegralAffine_dist`, `TropicalCurve.chipFiringPointInf`, `TropicalCurve.chipFiringPoint`, `TropicalCurve.rightSlope_chipFiringPoint_edge`, `TropicalCurve.rightSlope_chipFiringPoint_ray`.
- `IsPrimitiveIntVec`, `IsPrimitiveIntVec.ne_zero`, `IsPrimitiveIntVec.neg`, `isPrimitiveIntVec_single`, `IsPrimitiveIntVec.eq_of_pos_smul_eq`, `latticeLength`, `latticeLength_nonneg`, `latticeLength_zero`, `latticeLength_smul_of_isPrimitiveIntVec`, `latticeLength_neg`.
- `TropicalCurve.IsLocalLatticeIsometry`, `TropicalCurve.IsLocalLatticeIsometry.isPiecewiseIntegralAffine_coord`, `TropicalCurve.IsLocalLatticeIsometry.continuous`, `TropicalCurve.IsLocalLatticeIsometry.exists_local_latticeLength_eq_edge`, `TropicalCurve.IsLocalLatticeIsometry.exists_local_latticeLength_eq_ray`.
- `TropicalCurve.IsLoopless`, `TropicalCurve.IsModelOf`, `TropicalCurve.IsModelMorphism`, `TropicalCurve.IsMorphism`, `TropicalCurve.IsIso`, `TropicalCurve.isMorphism_id_of_isLoopless`, `TropicalCurve.isIso_id_of_isLoopless`, `isLoopless_unitSegmentCurve`, `isLoopless_realLineCurve`.

**Literature-linked results**

- *theorem, exact match* — Continuity of tropical curve morphisms, identity morphisms on loopless models, and isomorphism characterization. (3 declarations; Mikhalkin & Zharkov 2008; Baker & Norine 2007)

**Sources**: [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann–Roch and Abel–Jacobi theory on a finite graph*; [Mikhalkin & Zharkov 2008](https://doi.org/10.1090/conm/465/09104), *Tropical curves, their Jacobians and theta functions*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*


### Finite Generation of the Rational Function Semifield of a Tropical Curve

`PaperLib.AlgebraicGeometry.Tropical.Curve.FiniteGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/Curve/FiniteGeneration.lean) · 5 public theorems · 8 definitions · 1,230 lines

Evaluation algebra homomorphisms from multivariate tropical rational functions `Tropical.RatFunc (Fin n)` into the semifield `Γ.RatFunc` of rational functions on a tropical curve `Γ`, together with the finite generation theorem showing that `Γ.RatFunc` is finitely generated as a semifield over `MaxTropical (WithBot ℝ)`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.Tropical.TropicalCurve.RatFunc.evalHomOfFin`: evaluation `MaxTropical (WithBot ℝ)`-algebra homomorphism `Tropical.RatFunc (Fin n) →ₐ[...] Γ.RatFunc` induced by a finite family of nonzero rational functions.

**Main results**

- `PaperLib.AlgebraicGeometry.Tropical.TropicalCurve.RatFunc.evalHomOfFin_X`
- `PaperLib.AlgebraicGeometry.Tropical.TropicalCurve.RatFunc.evalHomOfFin_C`
- `PaperLib.AlgebraicGeometry.Tropical.TropicalCurve.RatFunc.evalHomOfFin_unique`
- `PaperLib.AlgebraicGeometry.Tropical.TropicalCurve.RatFunc.evalFinite_evalHomOfFin`
- `PaperLib.AlgebraicGeometry.Tropical.TropicalCurve.RatFunc.exists_finite_generators`

**Literature-linked results**

- *theorem, close match* — Universal property of multivariate tropical rational evaluation and finite generation of the rational function semifield on a tropical curve. (2 declarations; Mikhalkin & Zharkov 2008; Maclagan & Sturmfels 2015)

**Sources**: [Mikhalkin & Zharkov 2008](https://doi.org/10.1090/conm/465/09104), *Tropical curves, their Jacobians and theta functions*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### Model Subdivisions and Morphism Criterion for Tropical Curves

`PaperLib.AlgebraicGeometry.Tropical.Curve.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/Curve/Subdivision.lean) · 15 public theorems · 12 definitions · 1,467 lines

Subdivision constructions for abstract tropical curves and a morphism criterion via pullbacks of injective local lattice isometries:

1. **Bounded-edge and ray subdivisions**: `subdivideEdgeModel` (lifting `MetricGraph.subdivideEdge` to `TropicalCurve`) and `subdivideRayModel` (splitting a ray at a positive threshold `R > 0` into a bounded edge of length `R` and a shifted ray), together with their end-compactification homeomorphisms, `IsModelOf` witnesses, and looplessness preservation.
2. **Batch loopless subdivisions**: `exists_loopless_subdivision_containing`, showing that every tropical curve admits a `Fin`-indexed loopless model in which any prescribed finite set of finite points (together with all original vertices) becomes part of the vertex set, yielding unconditional identity morphisms and isomorphisms `isMorphism_id` and `isIso_id`.
3. **Morphism criterion**: `isMorphism_of_comp_localLatticeIsometry`, proving that a continuous map `φ : Γ₂.ExtPoint → Γ₁.ExtPoint` preserving finite points is a tropical curve morphism whenever its composition with an injective local lattice isometry `θ₁ : Γ₁.graph.Point → Fin n → ℝ` has piecewise integral-affine coordinates on `Γ₂`.

**Main declarations**

- `TropicalCurve.subdivideEdgeModel`, `TropicalCurve.subdivideEdgeModel_graph`, `TropicalCurve.subdivideEdgeHomeomorph`, `TropicalCurve.subdivideEdgeHomeomorph_finite_vertex_none`, `TropicalCurve.subdivideEdgeHomeomorph_finite_vertex_some`, `TropicalCurve.subdivideEdgeHomeomorph_infty`, `TropicalCurve.isModelOf_subdivideEdgeModel`, `TropicalCurve.isLoopless_subdivideEdgeModel`
- `TropicalCurve.subdivideRayModel`, `TropicalCurve.subdivideRayHomeomorph`, `TropicalCurve.subdivideRayHomeomorph_finite_vertex_none`, `TropicalCurve.subdivideRayHomeomorph_finite_vertex_some`, `TropicalCurve.subdivideRayHomeomorph_infty`, `TropicalCurve.isModelOf_subdivideRayModel`, `TropicalCurve.isLoopless_subdivideRayModel`
- `TropicalCurve.exists_loopless_subdivision_containing`, `TropicalCurve.isMorphism_id`, `TropicalCurve.isIso_id`
- `TropicalCurve.isMorphism_of_comp_localLatticeIsometry`

**Literature-linked results**

- *theorem, close match* — Existence of loopless model subdivisions and pullback criterion for tropical curve morphisms. (2 declarations; Mikhalkin & Zharkov 2008; Gathmann, Kerber & Markwig 2009)

**Sources**: [Mikhalkin & Zharkov 2008](https://doi.org/10.1090/conm/465/09104), *Tropical curves, their Jacobians and theta functions*; [Gathmann, Kerber & Markwig 2009](https://doi.org/10.1112/s0010437x08003837), *Tropical fans and the moduli spaces of tropical curves*


### Kajiwara–Payne Extended Tropical Toric Varieties, Orbit Stratification, and Compactness

`PaperLib.AlgebraicGeometry.Tropical.ExtendedFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/ExtendedFan.lean) · 54 public theorems · 16 definitions · 1,102 lines

Building on `PaperLib.AlgebraicGeometry.Tropical.ConeOrbit`, this module glues affine extended tropical charts along finite toric fans and establishes their topological, orbit-theoretic, and complex-analytic comparison properties:

1. **Gluing, separation, and functoriality (`TauCeti.Toric.Fan.ExtendedTrop`)**: the quotient space `Φ.ExtendedTrop` glued from `{AffineExtendedTrop (dualSemigroup Φ.lattice σ.1)}`, open chart embeddings `Φ.chartι σ`, pairwise overlap formula, Hausdorffness via cone separation (`TauCeti.Toric.Fan.dualSemigroup_inf_eq_sup`), second countability, local compactness, continuous `V`-action, and covariant fan functoriality `TauCeti.Toric.FanHom.extendedTropMap`.
2. **Global orbit stratification and closure order (`TauCeti.Toric.Fan.tropOrbit`)**: nonemptiness, pairwise disjointness, and partition of `Φ.ExtendedTrop` by `{Φ.tropOrbit σ}_{σ : Φ.cones}`, homeomorphisms `(V ⧸ Submodule.span ℝ (σ.1 : Set V)) ≃ₜ Φ.tropOrbit σ`, closure order `Φ.tropOrbit τ ⊆ closure (Φ.tropOrbit σ) ↔ σ ≤ τ`, and open dense torus embedding `Φ.torusι` when `Nonempty Φ.cones`.
3. **Tropical completeness–compactness theorem and rank-one witnesses**: `CompactSpace Φ.ExtendedTrop ↔ Φ.cones = ∅ ∨ Φ.IsComplete` (and `CompactSpace Φ.ExtendedTrop ↔ Φ.IsComplete` for nonempty fans), verified on `affineRayFan` (`¬ CompactSpace affineRayFan.ExtendedTrop`) and `projectiveLineFan` (`CompactSpace projectiveLineFan.ExtendedTrop`).
4. **Complex-analytic logarithm map (`TauCeti.Toric.Fan.complexLogMap`)**: componentwise negative logarithms `TauCeti.Toric.affineComplexLogMap` on `AffineSemigroupComplexPoint S` glue to a continuous, surjective, proper, closed, torus-equivariant map `Φ.complexLogMap : Φ.AlgebraicComplexPoint → Φ.ExtendedTrop`.

**Main declarations**

- `TauCeti.Toric.Fan.ExtendedTrop`, `TauCeti.Toric.Fan.chartι`, `TauCeti.Toric.Fan.isOpenEmbedding_chartι`, `TauCeti.Toric.Fan.range_chartι_inter_range_chartι`, `TauCeti.Toric.Fan.instT2SpaceExtendedTrop`, `TauCeti.Toric.Fan.instSecondCountableTopologyExtendedTrop`, `TauCeti.Toric.Fan.instLocallyCompactSpaceExtendedTrop`, `TauCeti.Toric.FanHom.extendedTropMap`: glued extended toric variety, separation, and functoriality.
- `TauCeti.Toric.Fan.tropOrbit`, `TauCeti.Toric.Fan.tropBasepoint`, `TauCeti.Toric.Fan.existsUnique_mem_tropOrbit`, `TauCeti.Toric.Fan.tropOrbitHomeomorph`, `TauCeti.Toric.Fan.tropOrbit_subset_closure_iff`, `TauCeti.Toric.Fan.closure_tropOrbit`, `TauCeti.Toric.Fan.torusι`, `TauCeti.Toric.Fan.isOpenEmbedding_torusι`, `TauCeti.Toric.Fan.denseRange_torusι`: global tropical cone strata and dense torus.
- `TauCeti.Toric.Fan.compactSpace_extendedTrop_iff`, `TauCeti.Toric.Fan.compactSpace_extendedTrop_iff_isComplete`, `TauCeti.Toric.not_compactSpace_extendedTrop_affineRayFan`, `TauCeti.Toric.compactSpace_extendedTrop_projectiveLineFan`, `TauCeti.Toric.nontrivial_extendedTrop_projectiveLineFan`: tropical completeness–compactness criterion and rank-one witnesses.
- `TauCeti.Toric.affineComplexLogMap`, `TauCeti.Toric.complexTorusLog`, `TauCeti.Toric.Fan.complexLogMap`, `TauCeti.Toric.Fan.continuous_complexLogMap`, `TauCeti.Toric.Fan.surjective_complexLogMap`, `TauCeti.Toric.Fan.isProperMap_complexLogMap`, `TauCeti.Toric.Fan.isClosedMap_complexLogMap`, `TauCeti.Toric.Fan.complexLogMap_smul`: complex-analytic logarithm map.

**Literature-linked results**

- *theorem, exact match* — Continuity, surjectivity, properness, and closedness of the extended complex logarithm map X_Sigma(C) -> N_Sigma. (4 declarations; Kajiwara 2008; Payne 2009)

**Sources**: [Kajiwara 2008](https://doi.org/10.1090/conm/460/09018), *Tropical toric geometry*; [Payne 2009](https://doi.org/10.4310/mrl.2009.v16.n3.a13), *Analytification is the limit of all tropicalizations*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### First Homology, Spanning Trees, and Edge Contractions of Dual Graphs

`PaperLib.AlgebraicGeometry.Tropical.GraphHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/GraphHomology.lean) · 77 public theorems · 23 definitions · 1,350 lines

First integral homology $H_1(G, \mathbb{Z})$, edge-length integration pairings, spanning trees and forests, unique tree paths, fundamental cycle $\mathbb{Z}$-bases, and arbitrary edge-subset contractions $G/S$ on `TauCeti.DualGraph`.

**Main declarations**

- `TauCeti.DualGraph.boundaryMap`, `TauCeti.DualGraph.firstHomology`, `TauCeti.DualGraph.sum_boundaryMap_eq_zero`, `TauCeti.DualGraph.edgePairing`, `TauCeti.DualGraph.cyclePairing`, `TauCeti.DualGraph.cyclePairing_self_nonneg`, `TauCeti.DualGraph.cyclePairing_self_pos_of_ne_zero`.
- `TauCeti.DualGraph.EdgeAdj`, `TauCeti.DualGraph.IsConnectedEdgeSet`, `TauCeti.DualGraph.IsAcyclicEdgeSet`, `TauCeti.DualGraph.IsSpanningTree`, `TauCeti.DualGraph.reachSetoid`, `TauCeti.DualGraph.numComp`, `TauCeti.DualGraph.exists_spanningForest`, `TauCeti.DualGraph.exists_spanningTree`, `TauCeti.DualGraph.card_vertex_le_numComp_add_card`, `TauCeti.DualGraph.card_vertex_eq_numComp_add_card_iff`, `TauCeti.DualGraph.IsSpanningTree.card_eq`, `TauCeti.DualGraph.IsSpanningTree.compl_card_eq`, `TauCeti.DualGraph.IsSpanningTree.not_isLoop`, `TauCeti.DualGraph.isSpanningTree_iff_connected_card`, `TauCeti.DualGraph.isSpanningTree_iff_acyclic_card`, `TauCeti.DualGraph.IsConnectedEdgeSet.exists_treeChain`, `TauCeti.DualGraph.IsSpanningTree.treePath`.
- `TauCeti.DualGraph.IsSpanningTree.fundamentalCycle`, `TauCeti.DualGraph.IsSpanningTree.fundamentalBasis`, `TauCeti.DualGraph.instModuleFreeFirstHomology`, `TauCeti.DualGraph.instModuleFiniteFirstHomology`, `TauCeti.DualGraph.finrank_firstHomology`.
- `TauCeti.DualGraph.contractSetoid`, `TauCeti.DualGraph.ContractVertex`, `TauCeti.DualGraph.ContractEdge`, `TauCeti.DualGraph.contractVertexGenus`, `TauCeti.DualGraph.card_compVert_le_card_compEdge_add_one`, `TauCeti.DualGraph.contractEdges`, `TauCeti.DualGraph.arithmeticGenus_contractEdges`, `TauCeti.DualGraph.contractChains`, `TauCeti.DualGraph.boundaryMap_contractChains`, `TauCeti.DualGraph.contractHomology`, `TauCeti.DualGraph.isSpanningTree_union_lift`, `TauCeti.DualGraph.contractHomology_fundamentalCycle_of_notMem`, `TauCeti.DualGraph.contractHomology_fundamentalCycle_of_mem`, `TauCeti.DualGraph.cyclePairing_contractHomology`.
- `TauCeti.DualGraph.finrank_firstHomology_cycle_two`, `TauCeti.DualGraph.isSpanningTree_cycle_two_singleton_zero`, `TauCeti.DualGraph.fundamentalCycle_cycle_two`.

**Literature-linked results**

- *theorem, exact match* — Surjectivity and pairing compatibility of edge-contraction maps on H_1(G, Z) and first Betti number computation. (3 declarations; Mikhalkin & Zharkov 2008; Brannetti, Melo & Viviani 2010)

**Sources**: [Mikhalkin & Zharkov 2008](https://doi.org/10.1090/conm/465/09104), *Tropical curves, their Jacobians and theta functions*; [Brannetti, Melo & Viviani 2010](https://doi.org/10.1016/j.aim.2010.09.011), *On the tropical Torelli map*; [Biggs 1999](https://doi.org/10.1023/a:1018611014097), *Chip-Firing and the Critical Group of a Graph*


### Giansiracusa Bend Congruences, Affine Bend Loci, and Tropical Schemes

`PaperLib.AlgebraicGeometry.Tropical.Scheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/Scheme.lean) · 78 public theorems · 20 definitions · 1,113 lines

This module develops J. Giansiracusa and N. Giansiracusa's bend congruences on monoid semirings, finite-infimum double-attainment equivalences on topped linear orders, universal bend quotient algebras, nonarchimedean and Berkovich tropicalizations into bend loci, closedness of real extended bend loci, and classical tropical hypersurfaces on `Fin d → ℝ`. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `IsAddIdempotentSemiring`: typeclass for additively idempotent semirings (`a + a = a`), with instances for `IdempotentSemiring`, `AddMonoidAlgebra`, and `RingCon.Quotient`.
- `MinTropical.monoidHomEquivAddMonoidHom`: canonical equivalence `(Multiplicative S →* MinTropical α) ≃ (S →+ α)`.
- `AddMonoidAlgebra.eraseTerm`: term-deleted element `f.eraseTerm s₀` in `AddMonoidAlgebra O S`.
- `AddMonoidAlgebra.bendRel`, `AddMonoidAlgebra.bendCon`, `AddMonoidAlgebra.BendQuotient`, `AddMonoidAlgebra.bendQuotientMk`, `AddMonoidAlgebra.bendQuotientMapDomain`: elementary bend relations, generated Giansiracusa bend congruences, bend quotient algebras, canonical quotient maps, and functoriality under injective monoid homomorphisms.
- `AddMonoidAlgebra.tropEval`, `AddMonoidAlgebra.bendLocus`, `AddMonoidAlgebra.bendQuotientHomEquiv`: tropical evaluation homomorphisms, `T`-valued bend loci, and the universal property `(BendQuotient ℱ →ₐ[O] T) ≃ bendLocus ℱ T`.
- `AddMonoidAlgebra.coeCompAddHom`, `AddMonoidAlgebra.tropBendLocus`: torus embedding into `S →+ WithTop Γ` and extended tropical bend loci.
- `AddMonoidAlgebra.coeffTrop`, `AddMonoidAlgebra.semivalTropPoint`, `AddMonoidAlgebra.addValCoeffTrop`, `AddMonoidAlgebra.addValTropPoint`: coefficient tropicalization and coordinate tropicalization for nonarchimedean semivaluations and bundled `AddValuation`s.
- `BerkovichSeminorm.negLog`, `BerkovichSeminorm.tropMonoid`: negative-logarithm additive valuation and monoid-algebra tropicalization of Berkovich seminorms.
- `AddMonoidHom.piIntWithTopEquiv`: canonical identification `((Fin d → ℤ) →+ WithTop Γ) ≃ (Fin d → Γ)`.

**Main results**

- `Finset.forall_inf_erase_eq_iff`, `Finset.forall_inf_erase_eq_iff_inf_eq_top`: in a topped linear order, deleting any single element leaves a finite infimum unchanged iff all terms are `⊤` or the minimum is attained at least twice.
- `AddMonoidAlgebra.mem_bendLocus_iff_eraseTerm`, `AddMonoidAlgebra.bendLocus_image_mapDomain`: elementary-pair characterization and preimage functoriality for `bendLocus`.
- `AddMonoidAlgebra.mem_tropBendLocus_iff`, `AddMonoidAlgebra.coeComp_mem_tropBendLocus_iff`: extended and torus double-attainment bend locus theorems.
- `AddMonoidAlgebra.tropBendLocus_singleton_single`, `AddMonoidAlgebra.coeComp_notMem_tropBendLocus_singleton_single`, `AddMonoidAlgebra.nonempty_tropBendLocus_singleton_single_nat`: boundary monomial vanishing versus empty torus bend locus.
- `AddMonoidAlgebra.tropPoint_mem_tropBendLocus_of_eval_eq_top`, `AddMonoidAlgebra.addValPoint_mem_tropBendLocus`: nonarchimedean semivaluation and `AddValuation` tropicalization into the bend locus.
- `AddMonoidAlgebra.isClosed_tropBendLocus_real`, `AddMonoidAlgebra.isClosed_image_coe_tropBendLocus_real`: closedness of real extended affine bend loci in `TauCeti.Toric.AffineExtendedTrop S` and `S → WithTop ℝ`.
- `BerkovichSeminorm.tropMonoid_comap_quotient_mem_tropBendLocus`, `BerkovichSeminorm.closure_tropMonoid_subset_tropBendLocus`: inclusion of Berkovich quotient tropicalizations and their topological closure in the bend locus.
- `AddMonoidAlgebra.piIntWithTopEquiv_symm_mem_tropBendLocus_singleton_iff`, `AddMonoidAlgebra.exists_mem_and_notMem_tropBendLocus_fin2_real`: classical tropical hypersurface specialization on `Fin d → ℝ` and nontrivial positive/negative witnesses in dimension `2`.

**Literature-linked results**

- *theorem, exact match* — Inclusion of the closure of Berkovich tropicalizations in the tropical bend locus and double-minimum characterization. (3 declarations; Giansiracusa & Giansiracusa 2016)

**Sources**: [Giansiracusa & Giansiracusa 2016](https://doi.org/10.1215/00127094-3645544), *Equations of tropical varieties*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### Toric Cartier Support Functions, Convexity, and Support Polyhedra

`PaperLib.AlgebraicGeometry.Tropical.ToricDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/ToricDivisor.lean) · 106 public theorems · 19 definitions · 1,388 lines

Torus-invariant Cartier divisors on a finite toric fan `Φ` in an integral lattice `i : N →+ V` (`TauCeti.Toric.Fan i`): full-dimensional cone covers on complete fans, piecewise-linear support functions (`PaperLib.Toric.Fan.ToricCartierDivisor.supportFun` and `globalSupportFun`), support-function quotient groups (`PaperLib.Toric.Fan.ToricSupportGroup`), support polyhedra and integral support sets (`supportPolyhedron` and `integralSupportSet`), the four-way sublinearity and convexity equivalence (`isConvexSupport_tfae`), convex-hull/upper-envelope/Minkowski-sum identities, strict-convexity extreme-point vertex bijection and normal-cone recovery, and `projectiveLineFan` Fubini–Study potentials. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Toric.Fan.fullDimCones`, `PaperLib.Toric.Fan.ToricCartierDivisor.fullDimConesFinset`: full-dimensional cones `σ ∈ Φ.cones` with `Submodule.span ℝ (σ : Set V) = ⊤`.
- `PaperLib.Toric.Fan.ToricCartierDivisor`, `PaperLib.Toric.Fan.ToricCartierDivisor.supportFun`, `PaperLib.Toric.Fan.ToricCartierDivisor.globalSupportFun`, `PaperLib.Toric.Fan.ToricCartierDivisor.SupportEquiv`: torus-invariant Cartier data, piecewise-linear support functions, and support equivalence.
- `PaperLib.Toric.Fan.ToricSupportGroup`, `PaperLib.Toric.Fan.toToricSupportGroup`, `PaperLib.Toric.Fan.evalSupportGroup`, `PaperLib.Toric.Fan.principalCartier`, `PaperLib.Toric.Fan.principalSupportHom`: support-function quotient group and principal divisor homomorphism.
- `PaperLib.Toric.Fan.ToricCartierDivisor.supportPolyhedron`, `PaperLib.Toric.Fan.ToricCartierDivisor.integralSupportSet`, `PaperLib.Toric.Fan.ToricCartierDivisor.IsConvexSupport`, `PaperLib.Toric.Fan.ToricCartierDivisor.IsStrictlyConvexSupport`: real and integral support polyhedra and convexity / strict-convexity predicates.
- `PaperLib.Toric.Fan.ToricCartierDivisor.IsStrictlyConvexSupport.fullDimConesEquivExtremePoints`: vertex bijection `Φ_full ≃ Ext(Δ(D))` under strict convexity.
- `PaperLib.Toric.projectiveLineCartier`: degree-`d` Cartier divisor on `projectiveLineFan`.

**Main results**

- `PaperLib.Toric.IsLatticeRational.isClosed`, `PaperLib.Toric.IsToricCone.isClosed`: topological closedness of lattice-rational and toric cones in a Hausdorff real TVS.
- `PaperLib.Toric.Fan.iUnion_fullDimCones_eq_univ`, `PaperLib.Toric.Fan.fullDimCones_nonempty`, `PaperLib.Toric.Fan.exists_fullDimCone_isFaceOf`: full-dimensional cone cover and face containment for complete finite toric fans.
- `PaperLib.Toric.Fan.ToricCartierDivisor.continuous_supportFun`, `PaperLib.Toric.Fan.ToricCartierDivisor.supportFun_smul`, `PaperLib.Toric.Fan.ToricCartierDivisor.SupportEquiv.charOfCone_eq_of_mem_fullDimCones`, `PaperLib.Toric.Fan.principalSupportHom_injective`: continuity, positive homogeneity, class uniqueness on full cones, and injectivity of `principalSupportHom`.
- `PaperLib.Toric.Fan.ToricCartierDivisor.isCompact_supportPolyhedron`, `PaperLib.Toric.Fan.ToricCartierDivisor.finite_integralSupportSet`, `PaperLib.Toric.Fan.ToricCartierDivisor.isConvexSupport_tfae`, `PaperLib.Toric.Fan.ToricCartierDivisor.supportPolyhedron_eq_convexHull_fullDimCones`, `PaperLib.Toric.Fan.ToricCartierDivisor.supportPolyhedron_eq_convexHull_integralSupportSet`, `PaperLib.Toric.Fan.ToricCartierDivisor.supportPolyhedron_add`, `PaperLib.Toric.Fan.ToricCartierDivisor.globalSupportFun_eq_sup'_fullDimCones`, `PaperLib.Toric.Fan.ToricCartierDivisor.globalSupportFun_eq_sup'_integralSupportSet`, `PaperLib.Toric.Fan.ToricCartierDivisor.exists_mem_supportPolyhedron_apply_eq`: compactness, finiteness, 4-way convexity TFAE, polytope/upper-envelope reconstruction, and Minkowski additivity.
- `Fan.ToricCartierDivisor.IsStrictlyConvexSupport.cone_eq_normalCone_integralSupportSet` and `Fan.ToricCartierDivisor.IsStrictlyConvexSupport.cone_eq_normalCone_supportPolyhedron` (in `PaperLib.Toric`): outer normal-cone recovery under strict convexity.
- `PaperLib.Toric.globalSupportFun_projectiveLineCartier_of_nonneg`, `PaperLib.Toric.isConvexSupport_projectiveLineCartier_iff`, `PaperLib.Toric.isStrictlyConvexSupport_projectiveLineCartier_iff`, `PaperLib.Toric.nontrivial_toricCartierDivisor_projectiveLineFan`: projective-line Fubini–Study potentials, degree convexity thresholds, and nontriviality.

**Sources**: [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*


### Univariate Real-Exponent Viro Families and Lower-Hull Subdivisions

`PaperLib.AlgebraicGeometry.Tropical.ViroPatchworking.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/ViroPatchworking/Basic.lean) · 58 public theorems · 18 definitions · 667 lines

Foundational definitions and algebraic rescaling identities for univariate real-exponent Viro combinatorial patchworking on Mathlib's `AddMonoidAlgebra ℝ (ℕ × ℝ)`:

1. **Viro polynomial families**: `AlgebraicGeometry.ViroFamily`, `AlgebraicGeometry.viroPoly`, ring-homomorphism properties for `0 < t`, `AlgebraicGeometry.viroScaledX`, and `AlgebraicGeometry.viroLinearFactor`.
2. **Non-degenerate positive roots**: `AlgebraicGeometry.IsNondegPosRoot` and exact binomial root classification (`existsUnique_posRoot_of_oppositeSign_binomial`, `isNondegPosRoot_of_binomial_eval_eq_zero`, `not_posRoot_of_sameSign_binomial`).
3. **Convex lower-hull subdivisions**: `AlgebraicGeometry.ViroSubdivision`, `slope`, `intercept`, `edgeHeight`, `ofSlopes`, `IsConvex`, `facialPoly`, `remainderEval`, `remainderDerivEval`, `viroRescaling_eq`, `viroRescaling_deriv_eq`, `IsLowerHull`, `HasBinomialFacials`, `HasOppositeSignBinomialFacials`, and `sigmaFacialNondegPosRootEquivFin`.

**Main declarations**

- `AlgebraicGeometry.ViroFamily`, `AlgebraicGeometry.viroPoly`, `AlgebraicGeometry.viroScaledX`, `AlgebraicGeometry.viroLinearFactor`
- `AlgebraicGeometry.IsNondegPosRoot`, `AlgebraicGeometry.existsUnique_posRoot_of_oppositeSign_binomial`, `AlgebraicGeometry.isNondegPosRoot_of_binomial_eval_eq_zero`, `AlgebraicGeometry.not_posRoot_of_sameSign_binomial`
- `AlgebraicGeometry.ViroSubdivision`, `AlgebraicGeometry.ViroSubdivision.slope`, `AlgebraicGeometry.ViroSubdivision.intercept`, `AlgebraicGeometry.ViroSubdivision.edgeHeight`, `AlgebraicGeometry.ViroSubdivision.ofSlopes`, `AlgebraicGeometry.ViroSubdivision.IsConvex`, `AlgebraicGeometry.ViroSubdivision.facialPoly`, `AlgebraicGeometry.ViroSubdivision.remainderEval`, `AlgebraicGeometry.ViroSubdivision.remainderDerivEval`, `AlgebraicGeometry.ViroSubdivision.viroRescaling_eq`, `AlgebraicGeometry.ViroSubdivision.viroRescaling_deriv_eq`, `AlgebraicGeometry.ViroSubdivision.IsLowerHull`, `AlgebraicGeometry.ViroSubdivision.HasBinomialFacials`, `AlgebraicGeometry.ViroSubdivision.HasOppositeSignBinomialFacials`, `AlgebraicGeometry.ViroSubdivision.exists_nondegPosRoot_of_oppositeSign_binomial`, `AlgebraicGeometry.ViroSubdivision.sigmaFacialNondegPosRootEquivFin`

**Literature-linked results**

- *theorem, exact match* — Lower-hull characterization and existence of simple positive roots on opposite-sign binomial faces. (3 declarations; Viro 2006; Itenberg & Viro 1996)

**Sources**: [Viro 1984](https://doi.org/10.1007/bfb0099934), *Gluing of plane real algebraic curves and constructions of curves of degrees 6 and 7*; [Viro 2006](https://doi.org/10.48550/arxiv.math/0611382), *Patchworking real algebraic varieties*; [Itenberg & Viro 1996](https://doi.org/10.1007/bf03026748), *Patchworking algebraic curves disproves the Ragsdale conjecture*


### Products of Viro Linear Factors and Subdivision Witnesses

`PaperLib.AlgebraicGeometry.Tropical.ViroPatchworking.LinearProd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/ViroPatchworking/LinearProd.lean) · 19 public theorems · 3 definitions · 513 lines

Lower convex hulls of products of powers of linear Viro factors `∏ j, (1 + t^{α_j} X)^{d_j}`, monomial shifts of lower-hull subdivisions, and nontrivial positive and negative witnesses:

1. **Products of Viro linear factors**: `AlgebraicGeometry.viroLinearProd`, `AlgebraicGeometry.viroLinearProdSubdivision`, `AlgebraicGeometry.ViroSubdivision.shift`, `AlgebraicGeometry.isLowerHull_viroLinearProd`, and `AlgebraicGeometry.isLowerHull_single_mul_viroLinearProd`.
2. **Nontrivial witnesses**: `AlgebraicGeometry.exists_isLowerHull_and_hasOppositeSignBinomialFacials` and `AlgebraicGeometry.exists_not_isConvex_and_not_hasOppositeSignBinomialFacials`.

**Main declarations**

- `AlgebraicGeometry.viroLinearProd`, `AlgebraicGeometry.viroLinearProdSubdivision`
- `AlgebraicGeometry.ViroSubdivision.shift`
- `AlgebraicGeometry.isLowerHull_viroLinearProd`, `AlgebraicGeometry.isLowerHull_single_mul_viroLinearProd`
- `AlgebraicGeometry.exists_isLowerHull_and_hasOppositeSignBinomialFacials`, `AlgebraicGeometry.exists_not_isConvex_and_not_hasOppositeSignBinomialFacials`

**Literature-linked results**

- *theorem, exact match* — Exact lower-hull verification for products of linear Viro factors and nontrivial opposite-sign binomial witness. (2 declarations; Viro 2006)

**Sources**: [Viro 2006](https://doi.org/10.48550/arxiv.math/0611382), *Patchworking real algebraic varieties*; [Itenberg & Viro 1996](https://doi.org/10.1007/bf03026748), *Patchworking algebraic curves disproves the Ragsdale conjecture*


### Univariate Binomial Viro Patchworking Theorem

`PaperLib.AlgebraicGeometry.Tropical.ViroPatchworking.Theorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Tropical/ViroPatchworking/Theorem.lean) · 4 public theorems · 0 definitions · 717 lines

Analytic perturbation, vertex dominance, and root-bijection theorems for univariate real-exponent Viro polynomial families whose lower-hull facial subpolynomials are binomials:

1. **Local root continuation and vertex dominance**: quantitative remainder bounds on compact intervals, unique non-degenerate root lifting near each facial positive root, and corner monomial dominance eliminating positive roots outside rescaled facial windows.
2. **Univariate binomial Viro patchworking theorem**: `AlgebraicGeometry.ViroSubdivision.exists_nondegPosRootEquiv_of_hasBinomialFacials` and opposite-sign root-count corollaries `exists_nondegPosRootEquiv_fin_of_hasOppositeSignBinomialFacials`, `exists_ncard_nondegPosRoots_eq_of_hasOppositeSignBinomialFacials`, and `exists_ncard_posRoots_eq_of_hasOppositeSignBinomialFacials`.

**Main declarations**

- `ViroSubdivision.exists_nondegPosRootEquiv_of_hasBinomialFacials`
- `ViroSubdivision.exists_nondegPosRootEquiv_fin_of_hasOppositeSignBinomialFacials`
- `ViroSubdivision.exists_ncard_nondegPosRoots_eq_of_hasOppositeSignBinomialFacials`
- `ViroSubdivision.exists_ncard_posRoots_eq_of_hasOppositeSignBinomialFacials`

**Literature-linked results**

- *theorem, exact match* — Bijection and exact root count for positive real roots of small-t Viro polynomial families with binomial facial subpolynomials. (3 declarations; Viro 1984; Viro 2006; Itenberg & Viro 1996)

**Sources**: [Viro 1984](https://doi.org/10.1007/bfb0099934), *Gluing of plane real algebraic curves and constructions of curves of degrees 6 and 7*; [Viro 2006](https://doi.org/10.48550/arxiv.math/0611382), *Patchworking real algebraic varieties*; [Itenberg & Viro 1996](https://doi.org/10.1007/bf03026748), *Patchworking algebraic curves disproves the Ragsdale conjecture*


