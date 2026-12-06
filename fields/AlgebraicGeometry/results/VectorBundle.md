# Vector Bundle

Area `PaperLib.AlgebraicGeometry.VectorBundle` of DeepMind's PaperLib: 18 modules, 733 public theorems, 243 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DegeneracyDuality` | 16 | Fiber Duality for Vector-Bundle Morphisms |
| `DegeneracyLocus` | 29 | Degeneracy Loci of Vector-Bundle Morphisms |
| `Endomorphism/FixedLocus/Basic` | 39 | Fixed-Point Subschemes, Periodic Iterate Inclusions, and Affine Presentations |
| `Endomorphism/FixedLocus/Infinitesimal` | 22 | Infinitesimal Fixed-Point Differentials and Multiplicity-One Criteria |
| `Endomorphism/FixedLocus/Witnesses` | 21 | Explicit Affine-Line Fixed-Point Witnesses |
| `EtaleVectorBundleDescent/FixedRankBundle` | 61 | Fixed-Rank Vector Bundle Classes, Étale Trivializability, and Free-Bundle Matrix Coordinates |
| `EtaleVectorBundleDescent/FrobeniusPeriodicBundle` | 46 | Absolute Frobenius Pullback and Frobenius Periodicity of Vector Bundles |
| `EtaleVectorBundleDescent/LangSplittingAlgebra/Basic` | 45 | Affine Lang–Frobenius Matrix Splitting Algebras: Definitions and Universal Properties |
| `EtaleVectorBundleDescent/LangSplittingAlgebra/EtaleCover` | 38 | Affine Lang–Frobenius Matrix Splitting Algebras: Finiteness, Étaleness, and Covers |
| `EtaleVectorBundleDescent/MonodromyRepresentation` | 105 | Continuous General Linear Representations, Frobenius Twists, and Finite-Field Rationality |
| `FrobeniusPeriodic` | 48 | Frobenius-Periodic Vector Bundles, `Pic⁰` Torsion, and Möbius Period Counting |
| `HarderNarasimhan` | 69 | Scheme Harder–Narasimhan Filtrations, Extremal Slopes, and Slope Majorization |
| `LogCotangentDet` | 2 | Determinant Formula for Logarithmic Cotangent Sheaves |
| `LogarithmicChartExact` | 7 | Short-Exactness of Twisted Logarithmic Cotangent Sequences on Étale Blowup Charts |
| `LogarithmicTwist` | 12 | Gluing, Open-Locus Isomorphisms, and Twisted Inclusions of Logarithmic Cotangent Sheaves |
| `Parabolic` | 95 | Rank-Two Parabolic Structures, Mehta--Seshadri Stability, and Parabolic Higgs/Fuchsian Residues |
| `PoincareResidueMap` | 4 | Deligne's Generalized Poincaré Residue Exact Sequence |
| `SlopeTrichotomy` | 74 | Extended Mumford Slopes, Stability Trichotomy, and Morphism Rigidity |

### Fiber Duality for Vector-Bundle Morphisms

`PaperLib.AlgebraicGeometry.VectorBundle.DegeneracyDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/DegeneracyDuality.lean) · 16 public theorems · 10 definitions · 491 lines

Given a morphism `σ : V.obj ⟶ W.obj` between finite locally free sheaves on a scheme `X`, this module constructs the dual bundle morphism `dualHom σ`, the pointwise virtual rank difference `virtualRankDiff V W x`, the residue-field fiber spaces `fiberSpace x E` and linear maps `fiberHom x σ`, and the canonical fiber duality isomorphism `fiberSpaceDualEquiv x E : fiberSpace x E.dual ≃ₗ[κ(x)] Module.Dual (κ(x)) (fiberSpace x E)` intertwining `fiberHom x (dualHom σ)` with `(fiberHom x σ).dualMap`.

**Main declarations**

- `LinearMap.finrank_coker_sub_finrank_coker_dualMap`: over any field, the difference between the cokernel dimensions of `f` and `f.dualMap` equals `dim B - dim A`.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.dualHom`: the dual morphism `W.dual.obj ⟶ V.dual.obj` induced by precomposition on internal Hom into `𝒪_X`.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.virtualRankDiff`: the pointwise virtual rank difference `rk_x(W) - rk_x(V) ∈ ℤ`.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.fiberSpace`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.fiberHom`: the residue-field fiber `Γ(ι_x^* E, ⊤)` and the induced `κ(x)`-linear fiber map.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.fiberSpaceDualEquiv`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.fiberSpaceDualEquiv_fiberHom_dualHom`: canonical fiber duality equivalence and its naturality with respect to `dualHom`.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.rank_dual_apply`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.virtualRankDiff_dual`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.finrank_coker_fiberHom_dualHom`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.finrank_coker_fiberHom_sub_dualHom`: invariance of rank under dualization and the fiberwise cokernel dimension duality identity.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Degeneracy Loci of Vector-Bundle Morphisms

`PaperLib.AlgebraicGeometry.VectorBundle.DegeneracyLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/DegeneracyLocus.lean) · 29 public theorems · 14 definitions · 591 lines

Flags: 1 formalization caveat

Given a morphism `σ : V.obj ⟶ W.obj` between finite locally free sheaves on a scheme `X`, this module constructs the scheme-theoretic `l`-th degeneracy ideal sheaf `degeneracyIdealSheaf σ l` (for `l : ℤ`) as the `(l.toNat - 1)`-th Fitting ideal sheaf of `cokernel σ` when `l > 0` and `⊥` when `l ≤ 0`, together with the closed subscheme `degeneracySubscheme σ l`, closed degeneracy locus `degeneracyLocus σ l`, and locally closed stratum `degeneracyStratum σ l`, building on the fiber duality infrastructure in `PaperLib.AlgebraicGeometry.VectorBundle.DegeneracyDuality`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.isFiniteType_cokernel`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.finite_sections_cokernel`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracyIdealSheaf`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracySubscheme`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracySubschemeι`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracyLocus`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracySubschemeHomeomorphLocus`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracyStratum`: scheme-theoretic degeneracy ideal sheaves, closed subschemes, closed loci, and locally closed strata.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.finrank_residueFieldPullbackSections_cokernel`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.mem_degeneracyLocus_iff`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.mem_degeneracyLocus_dualHom_iff`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracyLocus_dualHom_eq`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.mem_degeneracyLocus_of_le_max_zero`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.not_mem_degeneracyStratum_of_lt_max_zero`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracyIdealSheaf_pullback`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.degeneracySubschemePullbackIso`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.exists_degeneracyLocus_witness_ratPoly`: fiberwise cokernel characterization, duality shift, lower rank bounds, base change, and nontrivial witnesses on `Spec (.of ℚ[X])`.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Fixed-Point Subschemes, Periodic Iterate Inclusions, and Affine Presentations

`PaperLib.AlgebraicGeometry.VectorBundle.Endomorphism.FixedLocus.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/Endomorphism/FixedLocus/Basic.lean) · 39 public theorems · 15 definitions · 493 lines

For a scheme endomorphism `f : X ⟶ X`, the categorical equalizer `f.fixedLocus := Limits.equalizer f (𝟙 X)` with monomorphic immersion `f.fixedLocusι : f.fixedLocus ⟶ X` retains nilpotent multiplicity and residue-field twists. This module develops difference ideals of ring endomorphisms, the fixed-point and `n`-periodic subschemes, their universal Hom and relative `ValuedPoint` equivalences, closed-immersion structure over separated morphisms and separated schemes, base-change compatibility, divisibility inclusions for `m ∣ n`, the identity isomorphism `Fix(𝟙 X) ≅ X`, and the affine coinvariant presentation `Spec (A ⧸ φ.diffIdeal) ≅ Fix(Spec φ)`.

**Main declarations**

- `RingHom.diffIdeal`: the difference ideal `⟨φ a - a | a ∈ A⟩` of a commutative ring endomorphism.
- `AlgebraicGeometry.Scheme.Hom.fixedLocus`, `AlgebraicGeometry.Scheme.Hom.fixedLocusι`, `AlgebraicGeometry.Scheme.Hom.fixedLocusLift`, `AlgebraicGeometry.Scheme.Hom.fixedLocusHomEquiv`, `AlgebraicGeometry.Scheme.Hom.fixedLocusValuedPointEquiv`, `AlgebraicGeometry.Scheme.Hom.isPullback_fixedLocusι_diagonal`, `AlgebraicGeometry.Scheme.Hom.isClosedImmersion_fixedLocusι`, and `AlgebraicGeometry.Scheme.Hom.fixedLocusBaseChangeIso`: categorical fixed-point subscheme, universal properties, closed-immersion structure, and base change.
- `AlgebraicGeometry.Scheme.Hom.periodicLocus`, `AlgebraicGeometry.Scheme.Hom.periodicLocusι`, `AlgebraicGeometry.Scheme.Hom.periodicLocusOneIso`, `AlgebraicGeometry.Scheme.Hom.periodicLocusInclusion`, and `AlgebraicGeometry.Scheme.Hom.isClosedImmersion_periodicLocusInclusion`: `n`-periodic subschemes and closed divisibility inclusions for `m ∣ n`.
- `AlgebraicGeometry.Scheme.fixedLocusIdIso`: canonical isomorphism `Fix(𝟙 X) ≅ X`.
- `AlgebraicGeometry.Spec.fixedLocusIso` and `AlgebraicGeometry.Spec.range_fixedLocusι`: affine difference-ideal presentation and set-theoretic zero-locus identification.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Infinitesimal Fixed-Point Differentials and Multiplicity-One Criteria

`PaperLib.AlgebraicGeometry.VectorBundle.Endomorphism.FixedLocus.Infinitesimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/Endomorphism/FixedLocus/Infinitesimal.lean) · 22 public theorems · 11 definitions · 828 lines

At a fixed point `x` of a scheme endomorphism `f : X ⟶ X`, the stalk pullback induces a local ring endomorphism `f.fixedStalkEnd hx : 𝒪_{X, x} →+* 𝒪_{X, x}` whose difference ideal equals the kernel of `f.fixedLocusι.stalkMap z`. At a `k`-rational fixed point `p : Spec (.of k) ⟶ X`, `fixedStalkEnd` acts as the identity on the residue field and induces contravariant cotangent and covariant Zariski tangent differentials `f.cotangentEnd` and `f.tangentEnd`. Over `Spec (.of k)`, this module establishes the canonical `k`-linear identifications `ZariskiCotangentSpace f.fixedLocus z ≃ₗ[k] coker(1 - df*_x)` and `ZariskiTangentSpace f.fixedLocus z ≃ₗ[k] ker(1 - df_x)` together with the three-way unramified multiplicity-one `TFAE` criterion `Scheme.Hom.fixedLocus_unramified_tfae`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AlgebraicGeometry.FixedLocus.instIsScalarTowerZariskiCotangentSpace`: scoped scalar tower compatibility on `ZariskiCotangentSpace X x` over `Spec (.of k)`.
- `AlgebraicGeometry.Scheme.Hom.fixedStalkEnd`: the local ring endomorphism `f^♯_x` on `𝒪_{X, x}` at `hx : f x = x`.
- `AlgebraicGeometry.Scheme.Hom.cotangentEnd`: the contravariant `κ(x)`-linear cotangent differential `df*_x` at a `k`-rational fixed point `p`.
- `AlgebraicGeometry.Scheme.Hom.tangentEnd`: the covariant `κ(x)`-linear Zariski tangent differential `df_x := (df*_x)^∨` at a `k`-rational fixed point `p`.
- `AlgebraicGeometry.Scheme.Hom.fixedLocusCotangentLinearEquiv`: canonical `k`-linear equivalence `ZariskiCotangentSpace f.fixedLocus z ≃ₗ[k] coker(1 - df*_x)`.
- `AlgebraicGeometry.Scheme.Hom.fixedLocusTangentLinearEquiv`: canonical `k`-linear equivalence `ZariskiTangentSpace f.fixedLocus z ≃ₗ[k] ker(1 - df_x)`.

**Main results**

- `AlgebraicGeometry.Scheme.Hom.fixedStalkEnd_id`, `AlgebraicGeometry.Scheme.Hom.fixedStalkEnd_comp`, `AlgebraicGeometry.Scheme.Hom.ker_stalkMap_fixedLocusι`, `AlgebraicGeometry.Scheme.Hom.residueField_map_fixedStalkEnd_eq_id`: functoriality of `fixedStalkEnd`, difference-ideal identification of `ker (f.fixedLocusι.stalkMap z)`, and residue-field triviality at a `k`-rational fixed point.
- `AlgebraicGeometry.Scheme.Hom.cotangentEnd_id`, `AlgebraicGeometry.Scheme.Hom.cotangentEnd_comp`, `AlgebraicGeometry.Scheme.Hom.tangentEnd_id`, `AlgebraicGeometry.Scheme.Hom.tangentEnd_comp`, `AlgebraicGeometry.Scheme.Hom.cotangentEnd_smul_base`: functoriality and `k`-linearity laws of cotangent and Zariski tangent differentials.
- `AlgebraicGeometry.Scheme.Hom.surjective_one_sub_cotangentEnd_iff_bijective`, `AlgebraicGeometry.Scheme.Hom.maximalIdeal_fixedLocus_stalk_eq_bot_iff_isField`, `AlgebraicGeometry.Scheme.Hom.surjective_one_sub_cotangentEnd_iff_ker_tangentEnd_eq_bot`, `AlgebraicGeometry.Scheme.Hom.surjective_one_sub_cotangentEnd_iff_maximalIdeal_eq_bot`, `AlgebraicGeometry.Scheme.Hom.ker_one_sub_tangentEnd_eq_bot_iff_maximalIdeal_eq_bot`, `AlgebraicGeometry.Scheme.Hom.fixedLocus_unramified_tfae`: multiplicity-one criteria and the three-way unramified `TFAE` equivalence under `LocallyOfFiniteType`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Explicit Affine-Line Fixed-Point Witnesses

`PaperLib.AlgebraicGeometry.VectorBundle.Endomorphism.FixedLocus.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/Endomorphism/FixedLocus/Witnesses.lean) · 21 public theorems · 11 definitions · 561 lines

This module constructs explicit transverse scaling (`μ_c : T ↦ c T` for `c ≠ 1`) and parabolic tangent (`τ : T ↦ T + T ^ 2`) endomorphism witnesses on the affine line `𝔸¹_k = Spec (.of k[X])` over an arbitrary field `k`:

- For `c ≠ 1`, `Fix(μ_c) ≅ Spec (.of k)` is reduced with one-dimensional coordinate quotient and `ker (1 - d(μ_c)_0) = ⊥`.
- For `τ : T ↦ T + T ^ 2`, `0` is the unique `k`-rational fixed point, yet `Fix(τ) ≅ Spec (.of (k[X] ⧸ Ideal.span {X ^ 2}))` is a non-reduced Artinian dual-number scheme of global-section dimension `2` whose cotangent and tangent differentials at `0` equal `1` and whose Zariski tangent space at `0` has dimension `1`.

**Main declarations**

- `AlgebraicGeometry.polyScaleAlgHom`, `AlgebraicGeometry.affineLineScaleEnd`, `AlgebraicGeometry.polyParabolicAlgHom`, `AlgebraicGeometry.affineLineParabolicEnd`, `AlgebraicGeometry.affineLineToSpec`, and `AlgebraicGeometry.affineLineOriginHom`: scaling and parabolic endomorphisms on `𝔸¹_k` fixing the origin.
- `AlgebraicGeometry.diffIdeal_polyScale`, `AlgebraicGeometry.quotientSpanXAlgEquiv`, `AlgebraicGeometry.affineLineScaleEndFixedLocusIsoSpec`, and `AlgebraicGeometry.isReduced_and_ker_tangentEnd_scaleEnd`: reduced multiplicity-one witness for transverse scaling `μ_c` (`c ≠ 1`).
- `AlgebraicGeometry.diffIdeal_polyParabolic`, `AlgebraicGeometry.unique_rationalFixedPoint_affineLineParabolicEnd`, `AlgebraicGeometry.affineLineParabolicEndFixedLocusIso`, `AlgebraicGeometry.finrank_quotient_span_X_sq`, `AlgebraicGeometry.not_isReduced_fixedLocus_affineLineParabolicEnd`, `AlgebraicGeometry.isArtinianScheme_fixedLocus_affineLineParabolicEnd`, `AlgebraicGeometry.fixedLocusParabolicGlobalSectionsAlgEquiv`, `AlgebraicGeometry.finrank_zariskiTangentSpace_fixedLocus_affineLineParabolicEnd`, `AlgebraicGeometry.cotangentEnd_affineLineParabolicEnd`, and `AlgebraicGeometry.tangentEnd_affineLineParabolicEnd`: non-reduced dual-number witness for parabolic `τ`.

**Sources**: [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Fixed-Rank Vector Bundle Classes, Étale Trivializability, and Free-Bundle Matrix Coordinates

`PaperLib.AlgebraicGeometry.VectorBundle.EtaleVectorBundleDescent.FixedRankBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/EtaleVectorBundleDescent/FixedRankBundle.lean) · 61 public theorems · 24 definitions · 1,265 lines

For a scheme $X$ and a rank $r \in \mathbb{N}$, this module develops isomorphism classes of constant-rank-$r$ finite locally free $\mathcal{O}_X$-modules, finite étale covers and étale-trivializable vector bundles, pullback and direct-sum functoriality, triviality in rank $0$ and over local rings, the rank-one Picard comparison, and $\Gamma(X, \mathcal{O}_X)$-algebra and automorphism-group matrix coordinates on free sheaves:

- `PaperLib.AlgebraicGeometry.IsFiniteEtaleCover`: finite étale surjective morphisms of schemes, with identity, composition, pullback, and Zariski-local-at-target permanence together with `[Nontrivial]` positive and negative witnesses.
- `PaperLib.AlgebraicGeometry.VectorBundleClass`, `PaperLib.AlgebraicGeometry.VectorBundleClass.pullback`, `PaperLib.AlgebraicGeometry.VectorBundleClass.directSum`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.IsEtaleTrivializable`, `PaperLib.AlgebraicGeometry.VectorBundleClass.IsEtaleTrivializable`, and `PaperLib.AlgebraicGeometry.VectorBundleClass.etaleTrivializableSet`: pointed isomorphism-class sets $\mathrm{Vect}_r(X)$, direct sums, and étale trivializability, together with permanence under pullback and direct sums.
- `PaperLib.AlgebraicGeometry.VectorBundleClass.instSubsingletonZero`, `PaperLib.AlgebraicGeometry.VectorBundleClass.instSubsingletonSpecOfIsLocalRing`, and `PaperLib.AlgebraicGeometry.VectorBundleClass.rankOneEquivPicard`: triviality in rank $0$ and over local rings, and the pullback-compatible identification $\mathrm{Vect}_1(X) \simeq \mathrm{Pic}(X)$.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeMatrixHom`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeEndRingEquivMatrix`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeAutMulEquivGL`, and `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.pullbackFreeAutHom`: canonical matrix coordinates on endomorphisms and automorphisms of $\mathcal{O}_X^{\oplus r}$ and compatibility with pullback.

**Main definitions**

- `PaperLib.AlgebraicGeometry.IsFiniteEtaleCover`: finite étale surjective scheme morphisms.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.freeEquivIso`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.freeSumIso`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.biprodCongr`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.pullbackFreeIso`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.pullbackBiprodIso`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeBiprodIso`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.isoFreeZero`: direct-sum, reindexing, rank-$0$, and pullback comparisons for finite free and fixed-rank sheaves.
- `PaperLib.AlgebraicGeometry.VectorBundleClass`, `PaperLib.AlgebraicGeometry.VectorBundleClass.pullback`, `PaperLib.AlgebraicGeometry.VectorBundleClass.directSum`, `PaperLib.AlgebraicGeometry.VectorBundleClass.pullbackEquiv`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.IsEtaleTrivializable`, `PaperLib.AlgebraicGeometry.VectorBundleClass.IsEtaleTrivializable`, `PaperLib.AlgebraicGeometry.VectorBundleClass.etaleTrivializableSet`: fixed-rank isomorphism classes and étale trivializability.
- `PaperLib.AlgebraicGeometry.VectorBundleClass.rankOneEquivPicard`: rank-one Picard equivalence intertwining scheme pullback.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.freeHomMatrix`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeMatrixHom`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeHomMatrix`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeEndRingEquivMatrix`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeAutMulEquivGL`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.pullbackFreeAutHom`: matrix coordinates on free bundles and pullback equivariance.

**Main results**

- `PaperLib.AlgebraicGeometry.isFiniteEtaleCover_iff`, `PaperLib.AlgebraicGeometry.isFiniteEtaleCover_SpecMap_algebraMap_prod`, `PaperLib.AlgebraicGeometry.not_isIso_SpecMap_algebraMap_prod`, `PaperLib.AlgebraicGeometry.not_isFiniteEtaleCover_SpecMap_fst`: characterization, permanence instances, and `[Nontrivial]` witnesses for finite étale covers.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.isZero_obj_of_rank_zero`, `PaperLib.AlgebraicGeometry.VectorBundleClass.instSubsingletonZero`, `PaperLib.AlgebraicGeometry.VectorBundleClass.nonempty_iso_free_spec_of_isLocalRing`, `PaperLib.AlgebraicGeometry.VectorBundleClass.instSubsingletonSpecOfIsLocalRing`: triviality in rank $0$ and over local rings.
- `PaperLib.AlgebraicGeometry.VectorBundleClass.pullback_id`, `PaperLib.AlgebraicGeometry.VectorBundleClass.pullback_comp`, `PaperLib.AlgebraicGeometry.VectorBundleClass.pullback_one`, `PaperLib.AlgebraicGeometry.VectorBundleClass.pullback_directSum`, `PaperLib.AlgebraicGeometry.VectorBundleClass.directSum_one_one`, `PaperLib.AlgebraicGeometry.VectorBundleClass.rankOneEquivPicard_one`, `PaperLib.AlgebraicGeometry.VectorBundleClass.rankOneEquivPicard_pullback`: functoriality, direct-sum calculus, and rank-one Picard comparison.
- `PaperLib.AlgebraicGeometry.VectorBundleClass.isEtaleTrivializable_one`, `PaperLib.AlgebraicGeometry.VectorBundleClass.IsEtaleTrivializable.pullback`, `PaperLib.AlgebraicGeometry.VectorBundleClass.IsEtaleTrivializable.directSum`: closure of étale trivializability under trivial bundles, pullback, and direct sums.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.pullback_map_freeMatrixHom`: pullback compatibility for free-bundle matrix coordinates.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.freeAutMulEquivGL_pullbackFreeAutHom` establishes equivariance of free-bundle automorphism matrix coordinates under scheme pullback.

**Sources**: [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Vistoli 2004](https://doi.org/10.48550/arxiv.math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


### Absolute Frobenius Pullback and Frobenius Periodicity of Vector Bundles

`PaperLib.AlgebraicGeometry.VectorBundle.EtaleVectorBundleDescent.FrobeniusPeriodicBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/EtaleVectorBundleDescent/FrobeniusPeriodicBundle.lean) · 46 public theorems · 14 definitions · 811 lines

On a scheme $X$ in prime characteristic $p$, this module develops the $p$-th power law for absolute Frobenius pullback on invertible sheaves and the Picard group, Frobenius periodicity and minimal Frobenius periods on fixed-rank vector bundle classes $\mathrm{Vect}_r(X)$, restriction of absolute Frobenius pullback to étale-trivializable bundles, twisting-sheaf periodicity witnesses on $\mathbb{P}^1_k$, and the entrywise $p^n$-th power action of $n$-fold absolute Frobenius pullback on automorphisms of free bundles $\mathcal{O}_X^{\oplus r}$:

- `PaperLib.AlgebraicGeometry.InvertibleSheaf.frobeniusPullbackIso`, `PaperLib.AlgebraicGeometry.LineBundleClass.pullback_frobenius`, and `PaperLib.AlgebraicGeometry.VectorBundleClass.rankOneEquivPicard_iterate_frobeniusPullback`: the canonical isomorphism $F_X^* \mathcal{L} \cong \mathcal{L}^{\otimes p}$ in characteristic $p$ and the iterated $p^n$-power law on $\mathrm{Vect}_1(X) \simeq \mathrm{Pic}(X)$.
- `PaperLib.AlgebraicGeometry.VectorBundleClass.frobeniusPullback`, `PaperLib.AlgebraicGeometry.VectorBundleClass.IsFrobeniusPeriodicAt`, `PaperLib.AlgebraicGeometry.VectorBundleClass.IsFrobeniusPeriodic`, `PaperLib.AlgebraicGeometry.VectorBundleClass.minimalFrobeniusPeriod`, `PaperLib.AlgebraicGeometry.VectorBundleClass.periodDividingSet`, `PaperLib.AlgebraicGeometry.VectorBundleClass.exactPeriodSet`, `PaperLib.AlgebraicGeometry.VectorBundleClass.periodDividingCount`, `PaperLib.AlgebraicGeometry.VectorBundleClass.exactPeriodCount`, restriction to `etaleTrivializableSet`, and twisting-sheaf periodicity witnesses on $\mathbb{P}^1_k$.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank` matrix equivariance (`freeAutMulEquivGL_pullbackFreeAutHom_iterateFrobenius`): iterated absolute Frobenius pullback acts on $\mathrm{Aut}_{\mathcal{O}_X}(\mathcal{O}_X^{\oplus r}) \cong \mathrm{GL}_r(\Gamma(X, \mathcal{O}_X))$ as the entrywise $p^n$-power Frobenius endomorphism.

**Main definitions**

- `PaperLib.AlgebraicGeometry.InvertibleSheaf.frobeniusPullbackIso`: canonical isomorphism $F_X^* \mathcal{L} \cong \mathcal{L}^{\otimes p}$ for an invertible sheaf in characteristic $p$.
- `PaperLib.AlgebraicGeometry.VectorBundleClass.frobeniusPullback`, `PaperLib.AlgebraicGeometry.VectorBundleClass.IsFrobeniusPeriodicAt`, `PaperLib.AlgebraicGeometry.VectorBundleClass.IsFrobeniusPeriodic`, `PaperLib.AlgebraicGeometry.VectorBundleClass.minimalFrobeniusPeriod`, `PaperLib.AlgebraicGeometry.VectorBundleClass.periodDividingSet`, `PaperLib.AlgebraicGeometry.VectorBundleClass.exactPeriodSet`, `PaperLib.AlgebraicGeometry.VectorBundleClass.periodDividingCount`, `PaperLib.AlgebraicGeometry.VectorBundleClass.exactPeriodCount`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.IsFrobeniusPeriodicAt`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.IsFrobeniusPeriodic`: Frobenius periodicity invariants and predicates for fixed-rank vector bundles and classes.
- `PaperLib.AlgebraicGeometry.VectorBundleClass.etaleTrivializableFrobeniusMap`, `PaperLib.AlgebraicGeometry.VectorBundleClass.etaleTrivializablePeriodDividingEquiv`: restriction of Frobenius pullback to étale-trivializable bundles.
- `PaperLib.AlgebraicGeometry.projectiveLine.twistingSheafClass`: rank-one twisting-sheaf classes $[\mathcal{O}_{\mathbb{P}^1_k}(d)]$ on $\mathbb{P}^1_k$.

**Main results**

- `PaperLib.AlgebraicGeometry.LineBundleClass.pullback_frobenius`, `PaperLib.AlgebraicGeometry.LineBundleClass.iterate_pullback_frobenius`, `PaperLib.AlgebraicGeometry.LineBundleClass.pullback_iterateFrobenius`, `PaperLib.AlgebraicGeometry.VectorBundleClass.rankOneEquivPicard_frobeniusPullback`, `PaperLib.AlgebraicGeometry.VectorBundleClass.rankOneEquivPicard_iterate_frobeniusPullback`: $p$-th and $p^n$-th power laws on $\mathrm{Pic}(X)$ and $\mathrm{Vect}_1(X)$.
- `PaperLib.AlgebraicGeometry.VectorBundleClass.IsEtaleTrivializable.frobeniusPullback`, `PaperLib.AlgebraicGeometry.projectiveLine.iterate_frobeniusPullback_twistingSheafClass`, `PaperLib.AlgebraicGeometry.projectiveLine.not_isFrobeniusPeriodic_twistingSheafClass`, `PaperLib.AlgebraicGeometry.projectiveLine.minimalFrobeniusPeriod_twistingSheafClass_zero`: étale-trivializable Frobenius permanence and $\mathbb{P}^1_k$ periodicity witnesses.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank` (`freeAutMulEquivGL_pullbackFreeAutHom_iterateFrobenius`): Frobenius equivariance of free-bundle automorphism matrix coordinates.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Lange & Stuhler 1977](https://doi.org/10.1007/bf01215129), *Vektorbündel auf Kurven und Darstellungen der algebraischen Fundamentalgruppe*; [Katz 2006](https://doi.org/10.1007/bfb0060523), *p-adic properties of modular schemes and modular forms*


### Affine Lang–Frobenius Matrix Splitting Algebras: Definitions and Universal Properties

`PaperLib.AlgebraicGeometry.VectorBundle.EtaleVectorBundleDescent.LangSplittingAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/EtaleVectorBundleDescent/LangSplittingAlgebra/Basic.lean) · 45 public theorems · 17 definitions · 804 lines

Given a commutative ring $R$, rank $r \in \mathbb{N}$, exponent $q \in \mathbb{N}$, and $A \in \mathrm{GL}_r(R)$, this module constructs the affine Lang–Frobenius matrix splitting algebra $\mathcal{A}_{\mathrm{LF}}(R, A, q) = R[X_{i, j}] / (X_{i, j}^q - (A X)_{i, j})$ and its localization $\mathcal{A}_{\mathrm{LF}}^\times(R, A, q) = \mathcal{A}_{\mathrm{LF}}(R, A, q)[\det(\bar{X})^{-1}]$, together with their universal properties, zero-matrix augmentation, change-of-basis isomorphism, and base-change compatibility. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Matrix.GeneralLinearGroup.langSplittingRelPoly`, `PaperLib.Matrix.GeneralLinearGroup.langSplittingIdeal`: the Lang–Frobenius relation polynomials $X_{i, j}^q - (A X)_{i, j}$ and the ideal $I_{A, q}$ they generate.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.genericMatrix`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.genericDet`: the affine splitting algebra $\mathcal{A}_{\mathrm{LF}}(R, A, q)$, its generic solution matrix $\bar{X}$, and its determinant $\det(\bar{X})$.
- `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.genericGL`: the localized splitting algebra $\mathcal{A}_{\mathrm{LF}}^\times(R, A, q)$ and its invertible generic matrix $\bar{X} \in \mathrm{GL}_r(\mathcal{A}_{\mathrm{LF}}^\times(R, A, q))$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.lift`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.algHomEquiv`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.lift`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.algHomEquiv`: universal $R$-algebra homomorphisms and classifying equivalences.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.zeroAugmentation`: zero-matrix augmentation $\varepsilon_0 : \mathcal{A}_{\mathrm{LF}}(R, A, q) \to R$ for $1 \le q$.
- `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.changeOfBasisAlgEquiv`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.changeOfBasisAlgEquivOfFrobeniusEnd`: change-of-basis $R$-algebra isomorphism induced by Frobenius conjugacy $C^{(p^n)} A_1 = A_2 C$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.baseChangeAlgEquiv`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.baseChangeAlgEquiv`: base-change isomorphisms $R' \otimes_R \mathcal{A}_{\mathrm{LF}}(R, A, q) \simeq_{R'} \mathcal{A}_{\mathrm{LF}}(R', A_{R'}, q)$ and $R' \otimes_R \mathcal{A}_{\mathrm{LF}}^\times(R, A, q) \simeq_{R'} \mathcal{A}_{\mathrm{LF}}^\times(R', A_{R'}, q)$.

**Main results**

- `PaperLib.Matrix.GeneralLinearGroup.powRingHom_pow_apply`, `PaperLib.Matrix.GeneralLinearGroup.two_le_prime_pow`: prime-power Frobenius iteration and lower bound $2 \le p^n$ for $n > 0$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.genericMatrix_pow_eq`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.genericGL_pow_eq`: entrywise Lang–Frobenius relations for $\bar{X}$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.algHom_ext`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.algHom_ext`: extensionality of algebra homomorphisms on the generic solution matrix.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.zeroAugmentation_comp_algebraMap`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.zeroAugmentation_genericDet`: section splitting and determinant annihilation under zero-matrix augmentation.
- `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.changeOfBasisAlgEquiv_one`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.changeOfBasisAlgEquiv_trans`: identity and cocycle composition laws for change-of-basis isomorphisms.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Lang 1956](https://doi.org/10.2307/2372673), *Algebraic Groups Over Finite Fields*; [Lange & Stuhler 1977](https://doi.org/10.1007/bf01215129), *Vektorbündel auf Kurven und Darstellungen der algebraischen Fundamentalgruppe*


### Affine Lang–Frobenius Matrix Splitting Algebras: Finiteness, Étaleness, and Covers

`PaperLib.AlgebraicGeometry.VectorBundle.EtaleVectorBundleDescent.LangSplittingAlgebra.EtaleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/EtaleVectorBundleDescent/LangSplittingAlgebra/EtaleCover.lean) · 38 public theorems · 4 definitions · 749 lines

Building on the affine Lang–Frobenius matrix splitting algebra $\mathcal{A}_{\mathrm{LF}}(R, A, q)$ and its determinant localization $\mathcal{A}_{\mathrm{LF}}^\times(R, A, q)$, this module establishes module finiteness, explicit submersive standard étale presentations, faithful flatness, projectivity, idempotent direct-factor decomposition of $\mathcal{A}_{\mathrm{LF}}^\times(R, A, p^n)$, non-unit and nontriviality results, and scheme-level finite étale cover properties over $\mathrm{Spec}(R)$. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.boundedMonomial`: the bounded monomials $\prod_{i, j} \bar{X}_{i, j}^{d(i, j)}$ ($0 \le d(i, j) < q$) spanning $\mathcal{A}_{\mathrm{LF}}(R, A, q)$ for $2 \le q$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.submersivePresentation`: explicit submersive presentation of $\mathcal{A}_{\mathrm{LF}}(R, A, q)$ over $R$ of relative dimension $0$ whenever $(q : R) = 0$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.detIdempotent`: the determinant idempotent $e = \det(A)^{-1} \det(\bar{X})^{p^n - 1} \in \mathcal{A}_{\mathrm{LF}}(R, A, p^n)$.
- `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.quotientOneSubDetIdempotentAlgEquiv`: the $\mathcal{A}_{\mathrm{LF}}(R, A, p^n)$-algebra isomorphism between $\mathcal{A}_{\mathrm{LF}}^\times(R, A, p^n)$ and $\mathcal{A}_{\mathrm{LF}}(R, A, p^n) / (1 - e)$ when $p \cdot 1_R = 0$ and $n > 0$.

**Main results**

- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.span_range_boundedMonomial_eq_top`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.moduleFinite`: module spanning and finiteness of $\mathcal{A}_{\mathrm{LF}}(R, A, q)$ for $2 \le q$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.etale`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.flat`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.faithfullyFlat`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.projective`: étaleness, flatness, faithful flatness, and projectivity of $\mathcal{A}_{\mathrm{LF}}(R, A, q)$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.isStandardSmoothOfRelativeDimension_zero` shows standard smoothness of relative dimension $0$ whenever $(q : R) = 0$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.genericDet_pow_eq`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.detIdempotent_mul_genericDet`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.isIdempotentElem_detIdempotent`: determinant Frobenius relation and idempotence in prime characteristic.
- `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.etale`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.moduleFinite`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.faithfullyFlat`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.projective`: finiteness, étaleness, faithful flatness (via Lang–Steinberg surjectivity), and projectivity of $\mathcal{A}_{\mathrm{LF}}^\times(R, A, p^n)$.
- `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.not_isUnit_genericDet`, `PaperLib.Matrix.GeneralLinearGroup.LangSplittingAlgebra.nontrivial`, `PaperLib.Matrix.GeneralLinearGroup.InvLangSplittingAlgebra.nontrivial`: non-unit determinant and nontriviality results (with rank-$1$ and rank-$2$ realizations over `ZMod p`).
- `PaperLib.AlgebraicGeometry.isFinite_and_etale_and_surjective_SpecMap_langSplittingAlgebra`, `PaperLib.AlgebraicGeometry.isFinite_and_etale_and_surjective_SpecMap_invLangSplittingAlgebra`: finite étale cover properties on `Spec`.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Continuous General Linear Representations, Frobenius Twists, and Finite-Field Rationality

`PaperLib.AlgebraicGeometry.VectorBundle.EtaleVectorBundleDescent.MonodromyRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/EtaleVectorBundleDescent/MonodromyRepresentation.lean) · 105 public theorems · 32 definitions · 1,298 lines

Flags: 1 formalization caveat

This module develops the representation-theoretic side of the correspondence between Frobenius-periodic vector bundles in positive characteristic and continuous discrete general linear representations of topological monoids and compact topological groups:

- `PaperLib.ContinuousMonoidHom.IsGLConj`, `PaperLib.ContinuousMonoidHom.GLConjClass`, `PaperLib.MonoidHom.IsGLConj`, and `PaperLib.MonoidHom.GLConjClass`: $\mathrm{GL}_r(k)$-conjugacy relations and quotient sets of continuous and algebraic representations $\rho : G \to \mathrm{GL}_r(k)$, contravariant pullback `comap`, isomorphism transport `congrEquiv`, and discrete comparison `equivMonoidHomGLConjClass`;
- `PaperLib.Matrix.GeneralLinearGroup.blockDiagSum`, `PaperLib.ContinuousMonoidHom.blockDiagSum`, and `PaperLib.ContinuousMonoidHom.GLConjClass.directSum`: block-diagonal direct sums of invertible matrices, continuous representations, and conjugacy classes;
- compact finite-quotient descent (`PaperLib.ContinuousMonoidHom.isOpen_ker_of_discreteTopology`, `PaperLib.ContinuousMonoidHom.discreteTopology_quotient_ker`, `PaperLib.ContinuousMonoidHom.finite_quotient_ker`, `PaperLib.ContinuousMonoidHom.quotientOpenNormalEquiv`, `PaperLib.ContinuousMonoidHom.existsUnique_quotient_comp_eq`) and rank-one unit-character identification (`PaperLib.Matrix.GeneralLinearGroup.finOneMulEquivUnits`, `PaperLib.ContinuousMonoidHom.isGLConj_fin_one_iff_eq`, `PaperLib.ContinuousMonoidHom.GLConjClass.rankOneEquivContinuousChar`);
- entrywise Frobenius twists and periodicity invariants (`frobeniusTwist`, `frobeniusMap`, `IsFrobeniusPeriodicAt`, `IsFrobeniusPeriodic`, `minimalFrobeniusPeriod`, `periodDividingSet`, `exactPeriodSet`, `periodDividingCount`, `exactPeriodCount`), the rank-one $p^n$-power character law, the Lang–Steinberg $\mathbb{F}_{p^n}$-rationality criterion (`frobeniusTwist_mk_eq_self_iff_exists_galoisField`), and witnesses over $\mathbb{F}_p$, $\overline{\mathbb{F}}_2$, and $\mathbb{F}_p(T)$.

**Main definitions**

- `PaperLib.MonoidHom.IsGLConj`, `PaperLib.MonoidHom.GLConjClass`, `PaperLib.ContinuousMonoidHom.IsGLConj`, `PaperLib.ContinuousMonoidHom.GLConjClass`, `PaperLib.ContinuousMonoidHom.GLConjClass.comap`, `PaperLib.ContinuousMonoidHom.GLConjClass.congrEquiv`, `PaperLib.ContinuousMonoidHom.GLConjClass.equivMonoidHomGLConjClass`: $\mathrm{GL}_r(k)$-conjugacy classes, pullback, isomorphism transport, and discrete comparison.
- `PaperLib.Matrix.GeneralLinearGroup.blockDiagSum`, `PaperLib.ContinuousMonoidHom.blockDiagSum`, `PaperLib.ContinuousMonoidHom.GLConjClass.directSum`: block-diagonal direct sums.
- `PaperLib.ContinuousMonoidHom.quotientOpenNormalEquiv`: open-normal quotient factorization equivalence.
- `PaperLib.Matrix.GeneralLinearGroup.finOneMulEquivUnits`, `PaperLib.ContinuousMonoidHom.finOneContinuousMulEquivUnits`, `PaperLib.ContinuousMonoidHom.GLConjClass.rankOneEquivContinuousChar`: rank-one character identification.
- `PaperLib.ContinuousMonoidHom.GLConjClass.frobeniusTwist`, `PaperLib.ContinuousMonoidHom.GLConjClass.frobeniusMap`, `PaperLib.ContinuousMonoidHom.GLConjClass.IsFrobeniusPeriodicAt`, `PaperLib.ContinuousMonoidHom.GLConjClass.IsFrobeniusPeriodic`, `PaperLib.ContinuousMonoidHom.GLConjClass.minimalFrobeniusPeriod`, `PaperLib.ContinuousMonoidHom.GLConjClass.periodDividingSet`, `PaperLib.ContinuousMonoidHom.GLConjClass.exactPeriodSet`, `PaperLib.ContinuousMonoidHom.GLConjClass.periodDividingCount`, `PaperLib.ContinuousMonoidHom.GLConjClass.exactPeriodCount`: Frobenius twists, periodicity predicates, minimal period, and period-dividing / exact-period sets and counts.

**Main results**

- `PaperLib.ContinuousMonoidHom.isOpen_ker_of_discreteTopology`, `PaperLib.ContinuousMonoidHom.discreteTopology_quotient_ker`, `PaperLib.ContinuousMonoidHom.finite_quotient_ker`, `PaperLib.ContinuousMonoidHom.existsUnique_quotient_comp_eq`: open-kernel finiteness and universal finite-quotient factorization on compact topological groups.
- `PaperLib.ContinuousMonoidHom.isGLConj_fin_one_iff_eq`, `PaperLib.ContinuousMonoidHom.GLConjClass.rankOneEquivContinuousChar_frobeniusTwist`, `PaperLib.ContinuousMonoidHom.GLConjClass.periodDividingSetRankOneEquiv`: rank-one character power law and fixed-locus equivalence.
- `PaperLib.ContinuousMonoidHom.GLConjClass.frobeniusTwist_mk_eq_self_iff_exists_galoisField`: $\mathbb{F}_{p^n}$-rationality criterion for Frobenius-twist-invariant representation classes.
- `PaperLib.ContinuousMonoidHom.GLConjClass.exists_ne_one_isFrobeniusPeriodicAt_zmod_two`, `PaperLib.ContinuousMonoidHom.GLConjClass.exists_not_isFrobeniusPeriodicAt_two`, `PaperLib.ContinuousMonoidHom.GLConjClass.exists_not_isFrobeniusPeriodicAt_zmod2`, `PaperLib.ContinuousMonoidHom.GLConjClass.exists_not_isFrobeniusPeriodic_ratFunc`: positive and negative Frobenius periodicity witnesses.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Lange & Stuhler 1977](https://doi.org/10.1007/bf01215129), *Vektorbündel auf Kurven und Darstellungen der algebraischen Fundamentalgruppe*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*


### Frobenius-Periodic Vector Bundles, `Pic⁰` Torsion, and Möbius Period Counting

`PaperLib.AlgebraicGeometry.VectorBundle.FrobeniusPeriodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/FrobeniusPeriodic.lean) · 48 public theorems · 8 definitions · 789 lines

For a scheme $X$ in prime characteristic $p$ (so that $p = 0$ in $\Gamma(X, \top)$), pullback along the absolute Frobenius endomorphism $F_X : X \to X$ acts on fixed-rank vector-bundle isomorphism classes $\mathrm{Vect}_r(X)$, raising line-bundle classes in $\mathrm{Pic}(X)$ to their $p$-th tensor powers and preserving the étale-trivializable locus $\mathrm{Vect}_r^{\mathrm{\acute{e}t}}(X)$. Building on the foundational definitions and power laws in `VectorBundle.EtaleVectorBundleDescent.FixedRankBundle`, `VectorBundle.EtaleVectorBundleDescent.FrobeniusPeriodicBundle`, and `TauCeti.AlgebraicGeometry.WeilDivisor.Scheme.PicZero`, this module establishes:

- the fixed-point $(p^n - 1)$-torsion criterion $(F_X^{(n)})^*(a) = a \iff a^{p^n - 1} = 1$ in $\mathrm{Pic}(X)$ and on $\mathrm{Vect}_1(X)$, together with the canonical identifications of $F_X^{(n)}$-fixed line-bundle classes and $\mathrm{Per}_1^{\mid n}(X)$ with $\mathrm{Pic}^0(X)[p^n - 1]$ for $n > 0$ on proper integral curves whose codimension-one stalks are discrete valuation rings;
- invariance of `FixedRank.IsEtaleTrivializable` under $\mathcal{O}_X$-module isomorphisms and the restricted pullback and direct-sum maps on $\mathrm{Vect}_r^{\mathrm{\acute{e}t}}(X)$;
- the minimal-period divisibility criterion for $(F_X^*)^{[n]}(c) = c$, the Lange–Stuhler cardinality identity on $\mathrm{Vect}_r^{\mathrm{\acute{e}t}}(X)$ when every class in $\mathrm{Per}_r^{\mid n}(X)$ is étale-trivializable, finiteness inheritance along divisors, the divisor-sum partition $N_r^{\mid m}(X) = \sum_{t \mid m} N_r^{= t}(X)$, and Möbius inversion for $N_r^{= n}(X)$ in $\mathbb{Z}$ and $\mathbb{Q}$;
- rank-$0$ period-count formulas and `[Nontrivial]` positive and negative Frobenius-periodicity witnesses on $\mathbb{P}^1_{\mathbb{F}_p}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.LineBundleClass.pullback_iterateFrobenius_eq_self_iff`, `TauCeti.AlgebraicGeometry.LineBundleClass.iterate_pullback_frobenius_eq_self_iff`, `TauCeti.AlgebraicGeometry.VectorBundleClass.iterate_frobeniusPullback_rank_one_eq_self_iff`: $(p^n - 1)$-torsion characterization of $n$-fold Frobenius fixed classes in $\mathrm{Pic}(X)$ and $\mathrm{Vect}_1(X)$.
- `TauCeti.AlgebraicGeometry.instFiniteDimensionalCohomologyTrivialOfIsCurveOver`, `TauCeti.AlgebraicGeometry.LineBundleClass.iterateFrobeniusFixedEquivPicZeroTorsion`, `TauCeti.AlgebraicGeometry.LineBundleClass.iterateFrobeniusFixedEquivCurvePicZeroTorsion`, `TauCeti.AlgebraicGeometry.VectorBundleClass.periodDividingSetRankOneEquivPicZeroTorsion`, `TauCeti.AlgebraicGeometry.VectorBundleClass.periodDividingSetRankOneEquivCurvePicZeroTorsion`: canonical bijections between $F_X^{(n)}$-fixed line-bundle / rank-one vector-bundle classes and $\mathrm{Pic}^0(X)[p^n - 1]$.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.isEtaleTrivializable_congr_obj`, `TauCeti.AlgebraicGeometry.VectorBundleClass.etaleTrivializablePullback`, `TauCeti.AlgebraicGeometry.VectorBundleClass.etaleTrivializableDirectSum`: sheaf-isomorphism invariance and restricted pullback and direct sum on `etaleTrivializableSet`.
- `TauCeti.AlgebraicGeometry.VectorBundleClass.minimalFrobeniusPeriod_one`, `TauCeti.AlgebraicGeometry.VectorBundleClass.iterate_frobeniusPullback_eq_self_iff`, `VectorBundleClass.mem_periodDividingSet_iff_minimalFrobeniusPeriod_dvd` (in `TauCeti.AlgebraicGeometry`), `TauCeti.AlgebraicGeometry.VectorBundleClass.natCard_etaleTrivializableFrobeniusFixed_eq`, `TauCeti.AlgebraicGeometry.VectorBundleClass.finite_periodDividingSet_of_dvd`, `TauCeti.AlgebraicGeometry.VectorBundleClass.finite_exactPeriodSet_of_dvd`, `TauCeti.AlgebraicGeometry.VectorBundleClass.periodDividingCount_eq_sum_exactPeriodCount`, `TauCeti.AlgebraicGeometry.VectorBundleClass.exactPeriodCount_intCast_eq_sum_moebius_mul`, `TauCeti.AlgebraicGeometry.VectorBundleClass.exactPeriodCount_ratCast_eq_sum_moebius_mul`: Lange–Stuhler cardinality reduction, divisor-sum partition, and Möbius inversion in $\mathbb{Z}$ and $\mathbb{Q}$.
- `TauCeti.AlgebraicGeometry.VectorBundleClass.periodDividingCount_rank_zero`, `TauCeti.AlgebraicGeometry.VectorBundleClass.exactPeriodCount_rank_zero_one`, `TauCeti.AlgebraicGeometry.VectorBundleClass.exactPeriodCount_rank_zero_of_one_lt`, `TauCeti.AlgebraicGeometry.projectiveLine.minimalFrobeniusPeriod_one_zmod`, `TauCeti.AlgebraicGeometry.projectiveLine.not_isFrobeniusPeriodic_twistingSheafClass_one_zmod`, `TauCeti.AlgebraicGeometry.projectiveLine.exists_isFrobeniusPeriodic_witnesses_zmod`: rank-$0$ counts and $\mathbb{P}^1_{\mathbb{F}_p}$ witnesses.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Lange & Stuhler 1977](https://doi.org/10.1007/bf01215129), *Vektorbündel auf Kurven und Darstellungen der algebraischen Fundamentalgruppe*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*


### Scheme Harder–Narasimhan Filtrations, Extremal Slopes, and Slope Majorization

`PaperLib.AlgebraicGeometry.VectorBundle.HarderNarasimhan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/HarderNarasimhan.lean) · 69 public theorems · 11 definitions · 1,053 lines

Harder–Narasimhan step filtrations (`PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration`), extremal slopes (`maxSlope`, `minSlope`), partial rank and degree sums (`hnPartialRank`, `hnPartialDeg`), prefix/total rank and degree additivity, extremal slope bounds, first-step destabilization, the three-way characterization of Mumford semistability on curves, explicit filtrations on curves and `projectiveLine k`, and breakpoint uniqueness and slope majorization with sharp equality criteria, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.hnPartialRank`, `PaperLib.AlgebraicGeometry.hnPartialDeg`: partial rank and degree prefix sums for tuples `Fin s → ℕ` and `Fin s → ℤ`.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration`: length-`s` ascending filtration of a constant-rank finite locally free sheaf `E : FixedRank X r`.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration.stepToTop`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration.IsHarderNarasimhan`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration.maxSlope`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration.minSlope`: canonical step-to-ambient morphisms, Harder–Narasimhan filtration predicate, and extremal slopes.
- `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration.ofSemistable`, `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration.ofBiprodLine`, `PaperLib.AlgebraicGeometry.projectiveLine.twistingBiprodStepFiltration`: canonical length-`1` and length-`2` split Harder–Narasimhan filtrations.

**Main results**

- Under `PaperLib.AlgebraicGeometry.FiniteLocallyFreeSheaf.FixedRank.StepFiltration`: `mono_stepToTop`, `stepRank_eq_hnPartialRank`, `vectorBundleDegree_step_eq_hnPartialDeg`, `minSlope_le_mumfordSlope`, `mumfordSlope_le_maxSlope`, `not_isMumfordSemistable_of_one_lt`, `tfae_isMumfordSemistable`, `isHarderNarasimhan_ofSemistable`, and `isHarderNarasimhan_ofBiprodLine`.
- Under `PaperLib.AlgebraicGeometry.projectiveLine`: `isHarderNarasimhan_twistingBiprodStepFiltration`, `not_isHarderNarasimhan_twistingBiprodStepFiltration_of_le`: explicit Harder–Narasimhan characterizations on `projectiveLine k`.
- `PaperLib.AlgebraicGeometry.existsUnique_hnBreakpoint_interval`, `PaperLib.AlgebraicGeometry.hnSlopeMajorization_discrepancy`, `PaperLib.AlgebraicGeometry.sum_mul_slope_le_hnPartialDeg_add`, `PaperLib.AlgebraicGeometry.sum_mul_slope_eq_hnPartialDeg_add_iff`, `PaperLib.AlgebraicGeometry.deg_le_hnPartialDeg_succ_of_intersections`, `PaperLib.AlgebraicGeometry.intersections_eq_of_deg_eq_hnPartialDeg_succ`: breakpoint uniqueness, rational discrepancy identity, slope majorization, and sharp equality.

**Sources**: [Okonek, Schneider & Spindler 1980](https://doi.org/10.1007/978-1-4757-1460-9), *Vector Bundles on Complex Projective Spaces*; [Friedman 1998](https://doi.org/10.1007/978-1-4612-1688-9), *Algebraic Surfaces and Holomorphic Vector Bundles*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*


### Determinant Formula for Logarithmic Cotangent Sheaves

`PaperLib.AlgebraicGeometry.VectorBundle.LogCotangentDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/LogCotangentDet.lean) · 2 public theorems · 7 definitions · 991 lines

This module proves Deligne's logarithmic cotangent determinant formula for normal crossings divisors and simple normal crossings arrangements on smooth schemes over a field `K`, under standard Lean axioms.

**Main results**

- `PaperLib.AlgebraicGeometry.lineBundleClass_det_logCotangent_of_isNormalCrossings`: for a normal crossings ideal sheaf `D` on a smooth `K`-scheme `X`, `[det Ω¹_X(log D)] = [det Ω¹_{X/K}] · [ℐ_D]⁻¹` in `LineBundleClass X`.
- `PaperLib.AlgebraicGeometry.lineBundleClass_det_logCotangent_snc`: for a finite simple normal crossings arrangement `𝒟` on a smooth `K`-scheme `X`, `[det Ω¹_X(log D)] = [det Ω¹_{X/K}] · ∏_{D ∈ 𝒟} [𝒪_X(D)]` in `LineBundleClass X`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*


### Short-Exactness of Twisted Logarithmic Cotangent Sequences on Étale Blowup Charts

`PaperLib.AlgebraicGeometry.VectorBundle.LogarithmicChartExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/LogarithmicChartExact.lean) · 7 public theorems · 7 definitions · 744 lines

Affine two-variable étale chart computations over a field `K` under standard Lean axioms: non-zero-divisor images of polynomial coordinates under étale ring homomorphisms, explicit two-variable matrix short-exact sequences, chart trivializations for `Ω¹_{X/K}` and `ι_{E,*} Ω¹_{E/K}`, and short-exactness on sections of the twisted logarithmic cotangent sequence `0 ⟶ Ω¹_X(log (D * E)) ⊗ 𝒪_X(-E) ⟶ Ω¹_X(log D) ⟶ ι_{E,*} Ω¹_{E/K} ⟶ 0` over an affine chart disjoint from `D` where `E` is cut out by one coordinate.

**Main definitions**

- `PaperLib.AlgebraicGeometry.subschemeDifferentialsRestriction`
- `PaperLib.AlgebraicGeometry.relativeDifferentialsChartEquiv`
- `PaperLib.AlgebraicGeometry.subschemeDifferentialsChartEquiv`

**Main results**

- `PaperLib.AlgebraicGeometry.etale_mvPoly_X_mem_nonZeroDivisors`
- `PaperLib.AlgebraicGeometry.shortExact_logTwist_matrix`
- `PaperLib.AlgebraicGeometry.shortExact_blowupPullback_matrix`
- `PaperLib.AlgebraicGeometry.subschemeDifferentialsRestriction_app_d`
- `PaperLib.AlgebraicGeometry.relativeDifferentialsChartEquiv_d_coord`
- `PaperLib.AlgebraicGeometry.subschemeDifferentialsChartEquiv_restriction`
- `PaperLib.AlgebraicGeometry.shortExact_logCotangentTwist_sections_of_chart`

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Esnault & Viehweg 1992](https://doi.org/10.1007/978-3-0348-8600-0), *Lectures on Vanishing Theorems*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Gluing, Open-Locus Isomorphisms, and Twisted Inclusions of Logarithmic Cotangent Sheaves

`PaperLib.AlgebraicGeometry.VectorBundle.LogarithmicTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/LogarithmicTwist.lean) · 12 public theorems · 14 definitions · 1,018 lines

Sheaf-of-modules and logarithmic-differential tools over a field `K` under standard Lean axioms: two-open-cover gluing in `X.Modules`, the open-locus isomorphism `Ω¹_{X/K} ⟶ Ω¹_X(log D)` away from `D.support`, the duality pairing between `Ω¹_X(log D)` and `𝒯_X(-log D)`, and the twisted logarithmic cotangent inclusion `Ω¹_X(log (D * E)) ⊗ 𝒪_X(-E) ⟶ Ω¹_X(log D)` for an effective Cartier divisor `E`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.glueHomOfTwoCover`
- `PaperLib.AlgebraicGeometry.cotangentToLogCotangentSectionsEquivOfDisjoint`
- `PaperLib.AlgebraicGeometry.logCotangentPairApp`
- `PaperLib.AlgebraicGeometry.idealSheafMulLogTangent`
- `PaperLib.AlgebraicGeometry.divisorLineBundleDualIsoIdealSheaf`
- `PaperLib.AlgebraicGeometry.logCotangentTwistInclusion`
- `PaperLib.AlgebraicGeometry.logCotangentDualEquiv`
- `PaperLib.AlgebraicGeometry.twistTensorEquivOfSpan`

**Main results**

- `PaperLib.AlgebraicGeometry.glueHomOfTwoCover_app_of_le_left`
- `PaperLib.AlgebraicGeometry.glueHomOfTwoCover_app_of_le_right`
- `PaperLib.AlgebraicGeometry.disjoint_support_of_ideal_eq_top`
- `PaperLib.AlgebraicGeometry.isIso_cotangentToLogCotangent_app_of_disjoint`
- `PaperLib.AlgebraicGeometry.cotangentToLogCotangentSectionsEquivOfDisjoint_apply`
- `PaperLib.AlgebraicGeometry.cotangentToLogCotangentSectionsEquivOfDisjoint_symm_apply`
- `PaperLib.AlgebraicGeometry.logCotangentPairApp_cotangentToLogCotangent`
- `PaperLib.AlgebraicGeometry.idealSheafMulLogTangent_app_tmul`
- `PaperLib.AlgebraicGeometry.isIso_ihomComparison_sectionsFunctor_unit`
- `PaperLib.AlgebraicGeometry.logCotangentDualEquiv_apply`
- `PaperLib.AlgebraicGeometry.logCotangentPairApp_twistInclusion_span`
- `PaperLib.AlgebraicGeometry.isIso_sectionsFunctor_logCotangentTwistInclusion_of_disjoint`

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Esnault & Viehweg 1992](https://doi.org/10.1007/978-3-0348-8600-0), *Lectures on Vanishing Theorems*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Rank-Two Parabolic Structures, Mehta--Seshadri Stability, and Parabolic Higgs/Fuchsian Residues

`PaperLib.AlgebraicGeometry.VectorBundle.Parabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/Parabolic.lean) · 95 public theorems · 23 definitions · 1,025 lines

Foundational linear-algebraic and numerical theory for parabolic structures on rank-`2` vector bundles over a finite parabolic divisor, induced rank-`1` subbundle parabolic degrees and Mehta--Seshadri parabolic stability/semistability, strongly parabolic Higgs residues, logarithmic Fuchsian connection residues, and residue-sum and determinant identities on `ℙ¹`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AlgebraicGeometry.ParabolicFlag`, `AlgebraicGeometry.ParabolicFlag.weightSum`, `AlgebraicGeometry.ParabolicFlag.map`, `AlgebraicGeometry.ParabolicFlag.inducedWeight`: fiberwise `1`-dimensional parabolic flag in a `2`-dimensional vector space with weights `0 ≤ weight₁ < weight₂ < 1`, linear equivalence transport, and induced subspace weight.
- `AlgebraicGeometry.RankTwoParabolicSubbundle`, `AlgebraicGeometry.RankTwoParabolicStructure`: fiberwise rank-`1` subbundle data and rank-`2` parabolic bundle structures over a finite divisor.
- `AlgebraicGeometry.RankTwoParabolicStructure.parabolicDegree`, `AlgebraicGeometry.RankTwoParabolicStructure.parabolicSlope`, `AlgebraicGeometry.RankTwoParabolicStructure.subbundleParabolicDegree`, `AlgebraicGeometry.RankTwoParabolicStructure.IsParabolicSemistable`, `AlgebraicGeometry.RankTwoParabolicStructure.IsParabolicStable`: parabolic degree/slope, induced subbundle parabolic degree, and Mehta--Seshadri stability.
- `AlgebraicGeometry.IsStronglyParabolicRes`, `AlgebraicGeometry.IsStronglyParabolicMat`: strongly parabolic Higgs residues on vector spaces and `2 × 2` matrices.
- `AlgebraicGeometry.IsParabolicConnRes`, `AlgebraicGeometry.residueAtInfty`: logarithmic parabolic connection residues with eigenvalue pair `(μF, μQ)` and residue at `∞`.

**Main results**

- `AlgebraicGeometry.ParabolicFlag.finrank_quotient`, `AlgebraicGeometry.ParabolicFlag.inf_line_ne_bot_iff_eq`, `AlgebraicGeometry.ParabolicFlag.inducedWeight_eq_ite_of_finrank_eq_one`: graded quotient dimension `1` and line-intersection weight dichotomy.
- `AlgebraicGeometry.RankTwoParabolicStructure.parabolicDegree_hyperelliptic_eq_zero`, `AlgebraicGeometry.RankTwoParabolicStructure.subbundleParabolicDegree_of_const_weights`, `AlgebraicGeometry.RankTwoParabolicStructure.not_isParabolicSemistable_of_lt_deg_add_sum_weight₁`, `AlgebraicGeometry.RankTwoParabolicStructure.not_isParabolicSemistable_of_deg_pos`, `AlgebraicGeometry.RankTwoParabolicStructure.isParabolicSemistable_of_bound`, `AlgebraicGeometry.RankTwoParabolicStructure.isParabolicStable_of_bound`: hyperelliptic zero-parabolic-degree identity, uniform-weight degree formula, and parabolic stability criteria.
- `AlgebraicGeometry.IsStronglyParabolicRes.sq_eq_zero`, `AlgebraicGeometry.IsStronglyParabolicRes.comp_eq_zero`, `AlgebraicGeometry.IsStronglyParabolicRes.trace_eq_zero`, `AlgebraicGeometry.IsStronglyParabolicRes.det_eq_zero`, `AlgebraicGeometry.isStronglyParabolicMat_iff_mulVec_and_col`: nilpotency, trace/determinant vanishing, and `2 × 2` matrix characterization.
- `AlgebraicGeometry.IsParabolicConnRes.lie_stronglyParabolic`, `AlgebraicGeometry.IsParabolicConnRes.trace_eq`, `AlgebraicGeometry.IsParabolicConnRes.det_eq`, `AlgebraicGeometry.IsParabolicConnRes.sq_eq_of_neg`, `AlgebraicGeometry.det_eq_neg_half_trace_sq_of_trace_eq_zero`, `AlgebraicGeometry.det_threePoleHiggs_eq`: Higgs--connection commutation, adapted-basis trace/determinant formulas, and three-pole Fuchsian determinant identity.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Mehta & Seshadri 1980](https://doi.org/10.1007/bf01420526), *Moduli of vector bundles on curves with parabolic structures*


### Deligne's Generalized Poincaré Residue Exact Sequence

`PaperLib.AlgebraicGeometry.VectorBundle.PoincareResidueMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/PoincareResidueMap.lean) · 4 public theorems · 14 definitions · 1,498 lines

This module constructs the Poincaré residue morphism for a simple normal crossings (SNC) divisor arrangement `𝒟` on a `K`-scheme `X` and proves Deligne's generalized Poincaré residue short exact sequence `0 ⟶ Ω¹_X(log 𝒟') ⟶ Ω¹_X(log 𝒟) ⟶ ⨁_{D ∈ 𝒟 \ 𝒟'} ι_{D,*} 𝒪_D ⟶ 0` for any sub-arrangement `𝒟' ⊆ 𝒟`, under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.poincareResidueComponent`: the Poincaré residue morphism `Ω¹_X(log 𝒟) ⟶ ι_{D,*} 𝒪_D` along a single component `D ∈ 𝒟`.
- `PaperLib.AlgebraicGeometry.poincareResidueMap`: the direct-sum Poincaré residue morphism `Ω¹_X(log 𝒟) ⟶ ⨁_{D ∈ 𝒟 \ 𝒟'} ι_{D,*} 𝒪_D`.

**Main results**

- `PaperLib.AlgebraicGeometry.poincareResidueMap_comp_π`: the `D`-th biproduct projection of `poincareResidueMap` equals `poincareResidueComponent`.
- `PaperLib.AlgebraicGeometry.logCotangentSubInclusion_comp_poincareResidueMap`: vanishing of the composite `Ω¹_X(log 𝒟') ⟶ Ω¹_X(log 𝒟) ⟶ ⨁_{D ∈ 𝒟 \ 𝒟'} ι_{D,*} 𝒪_D`.
- `PaperLib.AlgebraicGeometry.shortExact_poincareResidueMap`: exactness of the generalized Poincaré residue short complex.
- `PaperLib.AlgebraicGeometry.poincareResidueComponent_app_of_dlog`: the logarithmic-derivative residue identity `Res_D(df / f) = 1`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*


### Extended Mumford Slopes, Stability Trichotomy, and Morphism Rigidity

`PaperLib.AlgebraicGeometry.VectorBundle.SlopeTrichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/VectorBundle/SlopeTrichotomy.lean) · 74 public theorems · 7 definitions · 915 lines

Flags: 1 formalization caveat

On a scheme `X` over a field `k`, this module extends `FixedRank.mumfordSlope` to `WithTop ℚ` (`⊤` at rank zero), introduces strict Mumford semistability, Mumford instability, and locally free kernel--image factorizations in `X.Modules`, and establishes rank-zero vanishing, short-exact rank additivity on nonempty schemes, determinant/rational/extended seesaw laws, the three-way stability trichotomy, coprime exclusion, twist invariance, quotient slope inequalities, Hom-vanishing, Schur rank rigidity, even-degree rank-two line-bundle extensions, and `projectiveLine k` witnesses.

**Main declarations**

- `InvertibleSheaf.selfTensorDualIsoUnit`, `InvertibleSheaf.dualTensorSelfIsoUnit`, `InvertibleSheaf.exists_unit_hom_dual_ne_zero`, `FixedRank.extendedMumfordSlope`, `FixedRank.IsStrictlyMumfordSemistable`, `FixedRank.IsMumfordUnstable`, `FixedRank.IsKernelImageFactorization`, `FixedRank.isZero_obj_of_rank_eq_zero`, `FixedRank.shortExact_rank_eq`.
- `FixedRank.mumfordSlopeDet_shortExact_eq_of_isCurveOver`, `FixedRank.extendedMumfordSlope_shortExact_seesaw_iff`, `FixedRank.not_extendedMumfordSlope_seesaw_at_rank_zero`, `FixedRank.mumfordStability_trichotomy`, `FixedRank.not_isStrictlyMumfordSemistable_of_coprime`.
- `FixedRank.IsKernelImageFactorization.hom_eq_zero_of_isMumfordSemistable_of_lt`, `FixedRank.IsKernelImageFactorization.schur_rigidity_of_isMumfordStable_of_eq`, `FixedRank.even_degree_rank_two_extension`, `projectiveLine.mumfordStability_trichotomy_witnesses`, `projectiveLine.exists_isKernelImageFactorization_witnesses`.

**Sources**: [Okonek, Schneider & Spindler 1980](https://doi.org/10.1007/978-1-4757-1460-9), *Vector Bundles on Complex Projective Spaces*; [Friedman 1998](https://doi.org/10.1007/978-1-4612-1688-9), *Algebraic Surfaces and Holomorphic Vector Bundles*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*


