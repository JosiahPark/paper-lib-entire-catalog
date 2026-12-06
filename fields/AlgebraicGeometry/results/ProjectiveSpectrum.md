# Projective Spectrum

Area `PaperLib.AlgebraicGeometry.ProjectiveSpectrum` of DeepMind's PaperLib: 17 modules, 491 public theorems, 180 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BertiniPencil` | 4 | Bertini / Thom–Sard Complete-Intersection Slicing in Projective Space |
| `GradedModuleSheaf` | 50 | Sheaves associated with `ℤ`-graded modules on `Proj` |
| `MultigradedProj` | 22 | Multigraded Projective Spectra (`MultigradedProj`) |
| `Normal` | 29 | Normality of `Proj`, Invariant Subrings, and Valuation-Filtered Rees Algebras |
| `PartialMap` | 47 | Partial Projective Functoriality and Radical-Irrelevant Global Morphisms |
| `Projective` | 24 | Veronese Scheme Isomorphisms and Grothendieck's Projectivity Theorem for Finite-Type `Proj` |
| `QuotientSpreading` | 39 | Homogeneous Quotient Base Change, Affine-Cone Relative Spec, and Spreading Bridge |
| `RelativeBaseChange` | 14 | Base Change Functoriality, Open Restrictions, and Fibers of Relative `Proj` |
| `RelativePicardShift` | 3 | Picard Shift Formulas for Twisted Relative `Proj` and Projective Bundles |
| `RelativeProjectivity` | 15 | Grothendieck's Relative Projectivity Theorem |
| `RelativeTruncation` | 25 | Degree Truncation of Graded Quasi-Coherent Algebras and Separating Witnesses |
| `Saturation` | 68 | Irrelevant Saturation, the Projective Nullstellensatz, and Quasi-Sobriety |
| `Truncation` | 39 | Eventual Graded Equivalence and Canonical Projective Truncation Isomorphisms |
| `Veronese` | 37 | Veronese Graded Subrings, Prime Correspondence, and Homogeneous Localizations |
| `WeightedHilbert` | 39 | Weighted Polynomial Graded Dimensions, Rational Hilbert Series, and Coordinate-Locus Disjointness |
| `WeightedVeronese` | 20 | Coarse Projective Line Veronese Identification |
| `ZeroDimPoints` | 16 | Finite Projective Point Sets and Zero-Dimensional Homogeneous Ideals |

### Bertini / Thom–Sard Complete-Intersection Slicing in Projective Space

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.BertiniPencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/BertiniPencil.lean) · 4 public theorems · 4 definitions · 1,421 lines

Characteristic-zero Bertini / Thom–Sard perturbation of homogeneous regular sequences in `K[X_0, ..., X_n]` over algebraically closed fields:

1. Irrelevant saturation of homogeneous ideals extended by a positive-degree regular element (`isSaturated_of_isRegular_snoc`) and affine chart transfer of height and radicality.
2. Generic Jacobian smoothness at minimal primes of radical polynomial ideals in characteristic zero via separable derivation vanishing (`exists_jacobianMinor_notMem_of_isRadical_charZero`).
3. One-step Bertini pencil slicing (`exists_bertini_pencil_isRadical`), iterated complete-intersection perturbation (`exists_reduced_completeIntersection_perturbation`), and concrete witnesses.

**Main declarations**

- `MvPolynomial.isSaturated_of_isRegular_snoc`
- `MvPolynomial.exists_bertini_pencil_isRadical`
- `MvPolynomial.exists_reduced_completeIntersection_perturbation`
- `MvPolynomial.isSaturated_and_isRadical_projLine_rat`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Altman & Kleiman 1979](https://doi.org/10.1080/00927877908822375), *Bertini theorems for hypersurface sections containing a subscheme*; [Jouanolou 1979](https://doi.org/10.1007/bfb0063393), *Équations de Pfaff algébriques*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Sheaves associated with `ℤ`-graded modules on `Proj`

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.GradedModuleSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/GradedModuleSheaf.lean) · 50 public theorems · 26 definitions · 1,123 lines

Let `A = ⨁ᵢ 𝒜 i` be an `ℕ`-graded commutative ring and `M = ⨁ₖ ℳ k` be a `ℤ`-graded `A`-module, meaning `a • m ∈ ℳ (i + k)` whenever `a ∈ 𝒜 i` and `m ∈ ℳ k`. This file constructs the associated sheaf of `𝒪_{Proj A}`-modules `AlgebraicGeometry.Proj.gradedModuleSheaf 𝒜 ℳ` on `Proj A`, generalizing `AlgebraicGeometry.Proj.twistingSheaf` from `A(n)` to arbitrary `ℤ`-graded `A`-modules.

**Main declarations**

- `AlgebraicGeometry.ProjectiveSpectrum.GradedModuleAction`: compatibility `𝒜 i • ℳ k ≤ ℳ (i + k)`.
- `AlgebraicGeometry.ProjectiveSpectrum.shiftGrading`: the `n`-shifted grading `k ↦ ℳ (k + n)`.
- `AlgebraicGeometry.ProjectiveSpectrum.GradedModuleSheaf.IsFraction`, `AlgebraicGeometry.ProjectiveSpectrum.GradedModuleSheaf.isLocallyFraction`: local-fraction predicates for sections into `Mₓ`.
- `AlgebraicGeometry.Proj.gradedModuleSheaf`: the associated sheaf `M~` as an `𝒪_{Proj A}`-module.
- `AlgebraicGeometry.Proj.gradedModuleSheaf.const`, `AlgebraicGeometry.Proj.gradedModuleSheaf.const_eq_zero_iff`, `AlgebraicGeometry.Proj.gradedModuleSheaf.exists_eq_const_basicOpen`: fraction sections and their characterization on standard opens.
- `AlgebraicGeometry.Proj.isQuasicoherent_gradedModuleSheaf`: quasi-coherence of `M~`.
- `AlgebraicGeometry.Proj.gradedModuleSheaf.twistingMul`, `AlgebraicGeometry.Proj.gradedModuleSheaf.tensorTwistingIso`: the canonical isomorphism `𝒪(n) ⊗ M~ ≅ M(n)~` when degree-one standard opens cover `Proj A`.
- `AlgebraicGeometry.Proj.gradedModuleSheaf.map`, `AlgebraicGeometry.Proj.gradedModuleSheaf.mapIso`: functoriality in degree-zero `A`-linear maps.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Multigraded Projective Spectra (`MultigradedProj`)

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.MultigradedProj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/MultigradedProj.lean) · 22 public theorems · 19 definitions · 1,446 lines

Following Brenner--Schröer and Mayeux--Riche, this module constructs the multigraded projective scheme $\mathrm{Proj}_{\mathcal{F}}(A)$ associated to an internally $\iota$-graded commutative ring $(A, \mathcal{A})$ (for any additive commutative group $\iota$) and a family $\mathcal{F} : \tau \to \mathrm{GoodPotionIngredient}(\mathcal{A})$ of good potion ingredients over an index type $\tau$ satisfying `[Small.{max u v} τ]`, by gluing the affine charts $\mathrm{Spec}\,\mathrm{Potion}(\mathcal{F}_i)$ along the overlaps $\mathrm{Spec}\,\mathrm{Potion}(\mathcal{F}_i \vee \mathcal{F}_j)$ via `Scheme.GlueData`.

**Main declarations**

- `GradedRing.HomogeneousSubmonoid.isLocalization_potion_sup_sup_mul`: for good potion ingredients `S, T, U`, `(S ⊔ T ⊔ U).Potion` is the localization of `S.Potion` away from the product `GoodPotionIngredient.awayElem S T * GoodPotionIngredient.awayElem S U`.
- `AlgebraicGeometry.MultigradedProj.glueData`: the `Scheme.GlueData` gluing the charts `Spec (.of (ℱ i).Potion)` along `Spec (.of (ℱ i ⊔ ℱ j).Potion)` for `[Small.{max u v} τ]`.
- `AlgebraicGeometry.MultigradedProj`: the glued scheme `(glueData ℱ).glued`.
- `AlgebraicGeometry.MultigradedProj.ι`, `AlgebraicGeometry.MultigradedProj.openCover`, `AlgebraicGeometry.MultigradedProj.ι_comp_of_le`, `AlgebraicGeometry.MultigradedProj.pullbackιIso`: chart open immersions, standard affine open cover, containment compatibility, and pairwise fiber product identification.
- `AlgebraicGeometry.MultigradedProj.toSpecZero`, `AlgebraicGeometry.MultigradedProj.ι_toSpecZero`, `AlgebraicGeometry.MultigradedProj.instOverSpecZero`: canonical structure morphism to `Spec (.of (ULift.{v, u} (𝒜 0)))`.
- `AlgebraicGeometry.MultigradedProj.sumOpenCoverHom`, `AlgebraicGeometry.MultigradedProj.sumOpenCoverHom_toSpecZero`: descent morphism `Spec (.of S_c.Potion) ⟶ MultigradedProj S_f` over `Spec (.of (ULift.{v, u} (𝒜 0)))` when `c = ∑ p, f p` for same-degree homogeneous elements.
- `AlgebraicGeometry.MultigradedProj.mvPolynomial_fin2_multigradedProj_witness`: nontrivial witness over `MvPolynomial (Fin 2) ℤ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Brenner & Schröer 2003](https://doi.org/10.2140/pjm.2003.208.209), *Ample families, multihomogeneous spectra, and algebraization of formal schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Normality of `Proj`, Invariant Subrings, and Valuation-Filtered Rees Algebras

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.Normal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/Normal.lean) · 29 public theorems · 6 definitions · 903 lines

This module develops normality criteria for invariant subrings, intersections of integrally closed subrings, homogeneous localizations, projective spectra `Proj 𝒜`, and valuation-filtered `TauCeti.coeffSubalgebra`s, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Invariant subrings and intersections**: `FixedPoints.subring A G` and arbitrary intersections `⨅ i, S i` of integrally closed subrings of an integrally closed domain are integrally closed.
2. **Homogeneous localizations and `Proj 𝒜`**: for an integrally closed graded domain `A` and nonzero homogeneous `f`, `HomogeneousLocalization.Away 𝒜 f` is an integrally closed domain, and `Proj 𝒜` is a normal scheme (`TauCeti.AlgebraicGeometry.IsNormalScheme (Proj 𝒜)`).
3. **Valuation-filtered `TauCeti.coeffSubalgebra`s and `(p, X)`-adic valuations**: weighted Gauss valuations on `R[X]`, valuation filtrations `TauCeti.valuationFiltration`, normality of `TauCeti.coeffSubalgebra (valuationFiltration v hv)`, and the canonical `(p, X)`-adic valuation `Valuation.primeLinearValuation` whose filtration is `Ideal.span {C p, X} ^ d`.
4. **Concrete witnesses**: normality of `ℙ¹_ℚ` (`Proj (ℚ[X₀, X₁])`), normality of the blowup Rees algebra `TauCeti.coeffSubalgebra (fun d ↦ Ideal.span {C X, Y} ^ d)` on `ℚ[X][Y]` and of its `Proj`, and the non-normal cuspidal subring `ℚ[X^2, X^3] ⊆ ℚ[X]`.

**Main definitions**

- `Polynomial.weightedGaussValuation`: weighted Gauss valuation `f ↦ sup_d v(f_d) * γ^d` on `R[X]`.
- `TauCeti.valuationFiltration`: ideal filtration on `R` induced by a family of `ℤᵐ⁰`-valued valuations bounded by `1`.
- `Valuation.primeValuation`, `Valuation.primeLinearValuation`: the `p`-adic valuation on an integral domain `B` and the `(p, X)`-adic valuation on `B[X]`.
- `Subring.cuspidalRatSubring`: the cuspidal subring `{f : ℚ[X] | f.coeff 1 = 0}` of `ℚ[X]`.

**Main results**

- `FixedPoints.isIntegrallyClosed_subring`, `FixedPoints.isIntegrallyClosed_subalgebra`: integral closedness of fixed-point subrings and subalgebras under monoid actions.
- `Subring.isIntegrallyClosed_iInf_of_nonempty`, `Subring.isIntegrallyClosed_iInf`: integral closedness of intersections of integrally closed subrings.
- `HomogeneousLocalization.isDomain`, `HomogeneousLocalization.Away.isDomain`, `HomogeneousLocalization.Away.isIntegrallyClosed`: domain and integral closedness properties of homogeneous localizations.
- `AlgebraicGeometry.Proj.isNormalScheme`: normality of `Proj 𝒜` for an integrally closed `ℕ`-graded domain `A`.
- `TauCeti.isIntegrallyClosed_coeffSubalgebra_valuation`: normality of the `coeffSubalgebra` of a valuation filtration over an integrally closed domain.
- `Valuation.mem_primeLinearValuation_iff_mem_pow`, `TauCeti.isIntegrallyClosed_coeffSubalgebra_span_C_X`, `AlgebraicGeometry.Proj.isNormalScheme_coeffSubalgebra_span_C_X`: identification of the `(p, X)`-adic valuation filtration with `(C p, X)^d` and normality of the corresponding Rees algebra and blowup `Proj`.
- `AlgebraicGeometry.Proj.isNormalScheme_mvPolynomial_fin_two_rat`, `AlgebraicGeometry.Proj.nonempty_mvPolynomial_fin_two_rat`, `TauCeti.isIntegrallyClosed_rat_blowupRees`, `AlgebraicGeometry.Proj.isNormalScheme_rat_blowupRees`, `Subring.not_isIntegrallyClosed_cuspidalRatSubring`: concrete normality and non-normality witnesses.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Partial Projective Functoriality and Radical-Irrelevant Global Morphisms

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.PartialMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/PartialMap.lean) · 47 public theorems · 10 definitions · 823 lines

Let `f : 𝒜 →+*ᵍ ℬ` be a degree-preserving homomorphism of `ℕ`-graded commutative rings. Pulling back a relevant homogeneous prime ideal `q ∈ ProjectiveSpectrum ℬ` along `f` yields a relevant homogeneous prime ideal of `A` if and only if `𝒜₊` is not contained in `f⁻¹(q)`. This module constructs the Zariski open domain `G(f) = Proj ℬ \ V₊(f(𝒜₊) B)`, the continuous pullback map `ProjectiveSpectrum.partialComap`, the partial morphism of schemes `Proj.partialMap f : (Proj.domainOpen f).toScheme ⟶ Proj 𝒜`, and its global extension `Proj.mapOfIrrelevantLERadical f : Proj ℬ ⟶ Proj 𝒜` whenever `ℬ₊ ≤ √(f(𝒜₊) B)`.

**Main declarations**

- `ProjectiveSpectrum.domainOpen`, `AlgebraicGeometry.Proj.domainOpen`: the Zariski open domain `G(f) = Proj ℬ \ V₊(f(𝒜₊) B)` of a graded ring homomorphism `f : 𝒜 →+*ᵍ ℬ`.
- `ProjectiveSpectrum.partialComap`: the continuous pullback map `G(f) → ProjectiveSpectrum 𝒜`.
- `AlgebraicGeometry.Proj.partialMap`, `AlgebraicGeometry.Proj.mapOfIrrelevantLERadical`: the partial projective morphism `(Proj.domainOpen f).toScheme ⟶ Proj 𝒜` and its global extension.
- `AlgebraicGeometry.Proj.domainOpen_eq_top_iff`, `AlgebraicGeometry.Proj.mapOfIrrelevantLERadical_eq_map`, `AlgebraicGeometry.Proj.partialMap_comp`, `AlgebraicGeometry.Proj.mapOfIrrelevantLERadical_comp`: global-domain criterion, chart and `toSpecZero` compatibilities, and functoriality laws.
- `AlgebraicGeometry.Proj.mvPolyCastSuccHom`, `AlgebraicGeometry.Proj.nontrivial_proj_mvPoly_fin3_rat`, `AlgebraicGeometry.Proj.bot_lt_domainOpen_mvPolyCastSuccHom_and_lt_top`: `[Nontrivial]` and separation witnesses over `ℚ` with `⊥ < G(ψ) < ⊤`.

**Sources**: [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Veronese Scheme Isomorphisms and Grothendieck's Projectivity Theorem for Finite-Type `Proj`

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/Projective.lean) · 24 public theorems · 15 definitions · 845 lines

Gluing the homogeneous-localization equivalences of `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.Veronese` across standard affine charts constructs the canonical Veronese scheme isomorphism `Proj(A^{(d)}) ≅ Proj(A)` over `Spec(A_0)` and `Spec(R)`. Combining this isomorphism with Veronese degree-one generation proves Grothendieck's projectivity theorem: for any `ℕ`-graded `R`-algebra `A` finitely generated over `A_0` (without Noetherian or degree-one generation hypotheses), every graded piece `A_e` is a finitely generated `A_0`-module, `Proj(A)` is projective over `A_0`, and when `A_0` is module-finite over `R`, `Proj(A)` is projective over `R`.

**Main declarations**

- `AlgebraicGeometry.Proj.veroneseIso`, `AlgebraicGeometry.Proj.veroneseSubmoduleIso`
- `GradedRing.instGradeZeroModule`, `GradedRing.instGradeZeroIsScalarTower`, `AlgebraicGeometry.Proj.finite_grade_of_finiteType`
- `AlgebraicGeometry.Proj.isProjective_toSpecZero`, `AlgebraicGeometry.Proj.isProjectiveOver_gradeZero`, `AlgebraicGeometry.Proj.isProjective_toSpecCoeff_of_finiteType_gradeZero`, `AlgebraicGeometry.Proj.isProjectiveOver_of_finiteType_gradeZero`, `AlgebraicGeometry.Proj.isProjective_toSpecCoeff`, `AlgebraicGeometry.Proj.isProjectiveOver_coeff`
- `AlgebraicGeometry.Proj.ratEvenPolySubalgebra`, `AlgebraicGeometry.Proj.ratEvenPolyGrading`, `AlgebraicGeometry.Proj.adjoin_ratEvenPolyGrading_one_ne_top`, `AlgebraicGeometry.Proj.isProjective_toSpecCoeff_ratEvenPolyGrading`, `AlgebraicGeometry.Proj.adjoin_veroneseSubmodule_ratEvenPolyGrading_two_one_eq_top`

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Homogeneous Quotient Base Change, Affine-Cone Relative Spec, and Spreading Bridge

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.QuotientSpreading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/QuotientSpreading.lean) · 39 public theorems · 8 definitions · 1,307 lines

This module unifies graded polynomial base change, homogeneous ideal extension, projective quotient base change (`Proj (R[X₀, …, Xₙ] ⧸ I)`), affine-cone relative spectra of symmetric algebras (`Spec_X (Sym 𝒪_X^I)`), and spreading-out over finitely generated `ℤ`-subalgebras of a field. All results are established under standard Lean axioms.

**Main declarations**

- ### 1. Graded polynomial base change and homogeneous ideal functoriality
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.mvPolynomialMapGradedHom_id`, `mvPolynomialMapGradedHom_comp_simp`, `mvPolynomialMapGradedHom_X`, `mvPolynomialMapGradedHom_C`: identity, scalar-tower composition, and generator evaluation laws for `mvPolynomialMapGradedHom`.
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.homogeneousIdealBaseChange_id`, `homogeneousIdealBaseChange_mono`, `homogeneousIdealBaseChange_sup`, `homogeneousIdealBaseChange_top`, `homogeneousIdealBaseChange_le_iff`: lattice functoriality and extension-contraction adjunction for `homogeneousIdealBaseChange`.
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.dehomogenize_mvPolynomialMapGradedHom` and `homogeneousIdealBaseChange_dehomogenize_map`: equivariance of dehomogenization with coefficient base change on polynomials and homogeneous ideals.
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.homogeneousIdealBaseChangeQuotientEquiv`: explicit `S`-algebra isomorphism `S ⊗[R] (R[X₀, …, Xₙ] ⧸ I) ≃ₐ[S] S[X₀, …, Xₙ] ⧸ I_S`.
- ### 2. Projective quotient base-change functoriality and tower coherence
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.projQuotientBaseChangeIso` and `projectiveSpaceBaseChangeIso`: canonical cartesian base-change isomorphisms for `Proj (R[X₀, …, Xₙ] ⧸ I)` and `projectiveSpace R n`.
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.projectiveSpaceBaseChange_id`, `projectiveSpaceBaseChange_comp`, `projQuotientBaseChange_id`, `projQuotientBaseChange_tower_comp`: identity and scalar-tower functoriality.
- In `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop`: `projQuotientBaseChangeIso_closedImmersion_compat` and `homogeneousIdealBaseChange_projIso_compat`: closed-immersion pullback compatibility with `projQuotientGradingι` and iterated fiber-product pasting coherence across a scalar tower `R → S → T`.
- ### 3. Affine-cone relative Spec base change and projective-space chart coherence
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.affineSpaceOverBaseChangeIso` and `relativeSpecSymAlgFreePullbackIso`: base-change isomorphisms identifying `Spec_Y (Sym (f^* 𝒪_X^I))` with `𝔸(I; Y)` over `Y`, with projection compatibility `relativeSpecSymAlgFree_pullbackFst_compat`.
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.freeSymAlgSpecIso`, `freeSymAlgPullbackSpecIso`, `affineConeSpecIso`: explicit affine-cone and chart-level identifications with `Spec (MvPolynomial (Fin m) R)` compatible with base change.
- In `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop`: `projectiveSpaceBaseChange_chart_Spec_compat` and `projectiveSpaceBaseChange_relSpecCone_compat`: unified bridge connecting `projectiveSpaceBaseChange`, standard affine charts `projectiveSpaceChartIsoSpec`, affine-cone relative Spec base change `relativeSpecSymmetricAlgebraPullbackFst`, and dehomogenization.
- ### 4. Spreading-out compatibility with homogeneous base change
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.projQuotientBaseChange_spreading_tower` and `projQuotientBaseChange_spreading_sup`: cartesian spreading-out towers for `Proj I.quotientGrading` along finitely generated `ℤ`-subalgebras of a field `k`.
- ### 5. Projective conic base-change stability
- `PaperLib.AlgebraicGeometry.CartierRelSpecSerreInterop.homogeneousIdealBaseChange_projConicIdeal`: base-change stability for the projective conic `X₁ X₀ - X₂² = 0` under arbitrary ring homomorphisms.

**Literature-linked results**

- *theorem, close match* — Functorial base-change compatibility for homogeneous quotients, Proj closed immersions, standard affine charts, and relative Spec cones (5 declarations; Grothendieck & Dieudonné 1960)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Base Change Functoriality, Open Restrictions, and Fibers of Relative `Proj`

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.RelativeBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/RelativeBaseChange.lean) · 14 public theorems · 6 definitions · 569 lines

Building on the arbitrary base-change square `Proj_Y(f^* A) ≅ Proj_X(A) ×_X Y` from `PaperLib.AlgebraicGeometry.RelativeProj.BaseChange.Basic`, we prove that base change preserves the unradicalized irrelevant-ideal condition and commutes naturally with `relativeProjMap`, establish pseudofunctoriality along identity and composite morphisms, and deduce the canonical isomorphisms for open-subscheme restrictions and schematic fibers over residue fields.

**Main definitions**

- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjPullbackOpenIso`: canonical `W`-scheme isomorphism `Proj_W(W.ι^* A) ≅ (p_A ⁻¹ᵁ W).toScheme` for any open `W : X.Opens`.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjFiberIso`: canonical `Spec (X.residueField x)`-scheme isomorphism identifying the schematic fiber `p_A.fiber x` with `Proj` of global sections of the pullback along `X.fromSpecResidueField x`.

**Main results**

- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.irrelevant_le_map_pullback_map`: preservation of the unradicalized irrelevant-ideal containment under arbitrary base change.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjMap_pullback_relativeProjPullbackFst`: contravariant naturality of `relativeProjPullbackFst` with `CommMon.relativeProjMap`.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjPullbackFst_id`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjPullbackFst_comp`: pseudofunctoriality of `relativeProjPullbackFst` along identity and composite morphisms.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjPullbackOpenIso_hom_iota`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjPullbackOpenIso_hom_morphismRestrict`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjPullbackOpenIso_inv_fst`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjPullbackOpenIso_inv_toBase`: forward and inverse compatibilities for base change along open immersions.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjFiberIso_hom_toBase`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjFiberIso_hom_pullbackFst`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjFiberIso_inv_fiberToSpecResidueField`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjFiberIso_inv_fiberIota`: forward and inverse compatibilities for schematic fibers over residue fields.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Picard Shift Formulas for Twisted Relative `Proj` and Projective Bundles

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.RelativePicardShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/RelativePicardShift.lean) · 3 public theorems · 1 definitions · 461 lines

Building on `PaperLib.AlgebraicGeometry.RelativeProj.TwistPicard.ProjectiveBundle` and `PaperLib.AlgebraicGeometry.RelativeProj.TwistPicard.Cocycle`, this module establishes the Picard shift formulas for twisting a degree-one generated graded quasi-coherent algebra or a quasi-coherent module by an invertible sheaf $\mathcal{L}$, proved unconditionally under standard Lean axioms:

- $[\mathcal{O}_{\mathrm{Proj}_X(\mathcal{A}_{(\mathcal{L})})}(n)] = \tau_{\mathcal{A}, \mathcal{L}}^*[\mathcal{O}_{\mathrm{Proj}_X(\mathcal{A})}(n)] \cdot (p_{\mathcal{A}_{(\mathcal{L})}}^*[\mathcal{L}])^n$,
- $[\mathcal{O}_{\mathbb{P}_X(\mathcal{E} \otimes \mathcal{L})}(n)] = \tau_{\mathcal{E}, \mathcal{L}}^*[\mathcal{O}_{\mathbb{P}_X(\mathcal{E})}(n)] \cdot (\pi_{\mathcal{E} \otimes \mathcal{L}}^*[\mathcal{L}])^n$,

**Main results**

- `PaperLib.AlgebraicGeometry.relativeProjTwistingClass_twist`: Picard shift formula in $\mathrm{Pic}(\mathrm{Proj}_X(\mathcal{A}_{(\mathcal{L})}))$ for a graded quasicoherent algebra $\mathcal{A}$ generated in degree one.
- `PaperLib.AlgebraicGeometry.projectiveBundleTwistingClass_tensor_invertible`: Picard shift formula in $\mathrm{Pic}(\mathbb{P}_X(\mathcal{E} \otimes \mathcal{L}))$ for a quasicoherent module $\mathcal{E}$ and an invertible sheaf $\mathcal{L}$.
- `PaperLib.AlgebraicGeometry.projectiveBundleTwistIso_picardShift_ne_one_projectiveLine_rat`: nontrivial Picard shift witness over $\mathbb{P}^1_{\mathbb{Q}}$ with $\mathcal{E} = \mathcal{O}_X$ and $\mathcal{L} = \mathcal{O}_{\mathbb{P}^1_{\mathbb{Q}}}(1)$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Grothendieck's Relative Projectivity Theorem

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.RelativeProjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/RelativeProjectivity.lean) · 15 public theorems · 11 definitions · 983 lines

For a scheme `X` and an `ℕ`-graded commutative quasi-coherent `𝒪_X`-algebra `A`, this module establishes Grothendieck's relative projectivity theorem for `p_A : Proj_X(A) ⟶ X` and exhibits a non-degree-one-generated projective witness over any nontrivial affine base (and in particular over `Spec ℚ`):

- When `A` is generated in degree one, the canonical graded algebra morphism `Sym_{𝒪_X}(A_1) ⟶ A` induces a closed immersion `relativeProjToProjectiveBundle A hgen : Proj_X(A) ⟶ ℙ_X(A_1)` over `X`. Consequently, if `A_1` is of finite type, then `A.relativeProjToBase` is projective (`isProjective_relativeProjToBase_of_isGeneratedInDegreeOne`).
- Over a quasi-compact base scheme `[CompactSpace X]`, if `A(U)` is a finite-type `Γ(X, U)`-algebra and `Γ(A.X 0, U)` is a finite `Γ(X, U)`-module on every affine open `U ⊆ X`, affine communication and Veronese degree-one generation produce a positive integer `d > 0` such that `A.veronese d` is generated in degree one and `A.X d` is of finite type (`exists_veronese_isGeneratedInDegreeOne_and_isFiniteType`). Composing with the canonical Veronese isomorphism `A.relativeProjVeroneseIso d` yields projectivity of `A.relativeProjToBase` (`isProjective_relativeProjToBase_of_finiteType`).
- Over any nontrivial affine base `X = Spec (.of R)` (and in particular over `X = Spec (.of ℚ)`), the even-degree unit graded algebra `evenUnitAlgebra X` (with `𝒪_X` in even degrees and `0` in odd degrees) has `B_0 ≅ 𝒪_X` and `B_1 = 0`, is finitely generated on affine opens, is not generated in degree one, has `B^{(2)}` generated in degree one, and has nonempty projective relative `Proj`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjToProjectiveBundle`: canonical closed immersion `Proj_X(A) ⟶ ℙ_X(A_1)` over `X` when `A` is generated in degree one.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.evenUnitAlgebra`: the even-degree unit graded quasi-coherent `𝒪_X`-algebra having `𝒪_X` in even degrees and `0` in odd degrees.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.evenUnitAlgebraZeroIso`: canonical isomorphism `(evenUnitAlgebra X).obj.X 0 ≅ 𝟙_ X.Modules`.

**Main results**

- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.isClosedImmersion_relativeProjToProjectiveBundle`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjToProjectiveBundle_toBase`, and `PaperLib.AlgebraicGeometry.ProjectiveSpectrum` `.isProjective_relativeProjToBase_of_isGeneratedInDegreeOne`: degree-one generated relative projectivity over an arbitrary scheme.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum` `.exists_veronese_isGeneratedInDegreeOne_and_isFiniteType` and `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.isProjective_relativeProjToBase_of_finiteType`: Grothendieck's relative projectivity theorem over a quasi-compact base.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.isZero_evenUnitAlgebra_obj_X_one`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.finiteType_gradedSections_evenUnitAlgebra`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.finite_gradedSections_zero_evenUnitAlgebra`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum` `.isGeneratedInDegreeOne_veronese_two_evenUnitAlgebra`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.isProjective_relativeProjToBase_evenUnitAlgebra`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.not_isGeneratedInDegreeOne_evenUnitAlgebra_spec`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.nonempty_relativeProj_evenUnitAlgebra_spec`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum` `.exists_not_isGeneratedInDegreeOne_isProjective_spec`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum` `.not_isGeneratedInDegreeOne_evenUnitAlgebra_specRat`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.nonempty_relativeProj_evenUnitAlgebra_specRat`, and `PaperLib.AlgebraicGeometry.ProjectiveSpectrum` `.exists_not_isGeneratedInDegreeOne_isProjective_specRat`: properties of the even-degree unit algebra and non-degree-one-generated projective witnesses.

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Degree Truncation of Graded Quasi-Coherent Algebras and Separating Witnesses

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.RelativeTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/RelativeTruncation.lean) · 25 public theorems · 16 definitions · 870 lines

For an `ℕ`-graded commutative `𝒪_X`-algebra `A` and a cutoff `d₀ : ℕ`, this module constructs the **`d₀`-truncated graded algebra** `truncatedAlgebra A d₀` (with degree-`0` component `A_0`, zero in intermediate degrees `0 < n < d₀`, and `A_n` for `n ≥ d₀`), proves that its homogeneous components are quasi-coherent whenever those of `A` are, constructs the canonical graded inclusion `truncatedInclusion A d₀ : truncatedAlgebra A d₀ ⟶ A`, and deduces from the eventual isomorphism criterion in `PaperLib.AlgebraicGeometry.RelativeProj.PartialMap.RadicalMap` the canonical `X`-scheme isomorphism `relativeProjTruncatedIso A d₀ : Proj_X(A) ≅ Proj_X(A_{≥ d₀})`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedAlgebra` and `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedInclusion`: the `d₀`-truncated graded `𝒪_X`-algebra `A_{≥ d₀}` and its canonical graded algebra inclusion `A_{≥ d₀} ⟶ A`.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjTruncatedIso`: the canonical `X`-scheme isomorphism `Proj_X(A) ≅ Proj_X(A_{≥ d₀})`.
- `PaperLib.AlgebraicGeometry.GradedQuasicoherentAlgebra.truncated`, `PaperLib.AlgebraicGeometry.GradedQuasicoherentAlgebra.truncatedInclusion`, and `PaperLib.AlgebraicGeometry.GradedQuasicoherentAlgebra.relativeProjTruncatedIso`: bundled `GradedQuasicoherentAlgebra` truncation API.
- `PaperLib.AlgebraicGeometry.GradedQuasicoherentAlgebra.specRatCoordSymHom`: the coordinate inclusion `Sym_{𝒪_{Spec ℚ}}(𝒪^2) ⟶ Sym_{𝒪_{Spec ℚ}}(𝒪^3)`.

**Main results**

- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedAlgebra_X_of_pos`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedAlgebra_X_zero`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedAlgebra_X_of_ge`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedAlgebra_X_of_pos_of_lt`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.one_truncatedAlgebra`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.mul_truncatedAlgebra_of_pos`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.mul_truncatedAlgebra_of_neg`, and `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.isQuasicoherent_truncatedAlgebra`: component, unit, multiplication, and quasi-coherence API for `truncatedAlgebra A d₀`.
- `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedInclusion_hom_hom_of_pos`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedInclusion_hom_hom_zero`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.truncatedInclusion_hom_hom_of_pos_of_lt`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.isIso_truncatedInclusion_zero`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.isIso_truncatedInclusion_of_ge`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.eventually_isIso_truncatedInclusion`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.irrelevant_le_radical_map_truncatedInclusion`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjTruncatedIso_hom`, `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjTruncatedIso_hom_relativeProjToBase`, and `PaperLib.AlgebraicGeometry.ProjectiveSpectrum.relativeProjTruncatedIso_inv_relativeProjToBase`: eventual isomorphism, radical-irrelevant containment, and base-compatibility laws.
- In `PaperLib.AlgebraicGeometry.GradedQuasicoherentAlgebra`: `truncated_obj`, `truncatedInclusion_hom`, `relativeProjTruncatedIso_hom`, `relativeProjTruncatedIso_hom_relativeProjToBase`, and `relativeProjTruncatedIso_inv_relativeProjToBase`: bundled truncation projection and base-compatibility lemmas.
- In `PaperLib.AlgebraicGeometry.GradedQuasicoherentAlgebra`: `bot_lt_relativeProjDomainOpen_specRatCoordSymHom_and_lt_top`, `unitTruncatedTwoWitness_spec`, and `specRatUnitTruncatedTwoWitness`: non-vacuity and strict-radical separating witnesses over `Spec (.of R)` and `Spec ℚ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Irrelevant Saturation, the Projective Nullstellensatz, and Quasi-Sobriety

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.Saturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/Saturation.lean) · 68 public theorems · 5 definitions · 824 lines

This module develops irrelevant colon ideals, irrelevant saturations, saturated homogeneous ideals, the unconditional strong and weak projective Nullstellensätze, the order anti-isomorphism between Zariski closed subsets of `ProjectiveSpectrum 𝒜` and radical saturated homogeneous ideals, the irreducibility criterion for projective zero loci, `T₀` separation and quasi-sobriety of `ProjectiveSpectrum 𝒜` at full universe-polymorphic generality, and separation witnesses on `ℚ[X]` and `ℚ[X] ⧸ Ideal.span {X ^ 2}`.

**Main declarations**

- `Ideal.IsHomogeneous.pow`, `Ideal.IsHomogeneous.colon`, `HomogeneousIdeal.instCommMonoid`
- `HomogeneousIdeal.irrelevantColon`, `HomogeneousIdeal.irrelevantSaturation`, `HomogeneousIdeal.IsSaturated`, `HomogeneousIdeal.isSaturated_tfae`
- `HomogeneousIdeal.isRadical_irrelevantColon`, `HomogeneousIdeal.isSaturated_irrelevantColon`, `HomogeneousIdeal.isSaturated_irrelevantSaturation_of_fg`, `HomogeneousIdeal.not_irrelevant_le_iff_isSaturated`
- `ProjectiveSpectrum.vanishingIdeal_zeroLocus_eq_irrelevantColon_radical`, `ProjectiveSpectrum.vanishingIdeal_zeroLocus_eq_irrelevantSaturation_radical`, `ProjectiveSpectrum.zeroLocus_eq_empty_iff`, `ProjectiveSpectrum.zeroLocus_eq_empty_iff_of_fg`, `ProjectiveSpectrum.isEmpty_iff_irrelevant_le_radical_bot`, `ProjectiveSpectrum.isEmpty_iff_forall_isNilpotent`
- `ProjectiveSpectrum.closedsOrderIso`, `ProjectiveSpectrum.isIrreducible_zeroLocus_iff`, `ProjectiveSpectrum.isIrreducible_iff_isPrime_vanishingIdeal`, `ProjectiveSpectrum.instT0Space`, `ProjectiveSpectrum.instQuasiSober`
- `Polynomial.homogeneousSubmodule`, `Polynomial.instGradedAlgebraHomogeneousSubmodule`, `Polynomial.spanXSqHomogeneousIdeal`

**Sources**: [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*


### Eventual Graded Equivalence and Canonical Projective Truncation Isomorphisms

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/Truncation.lean) · 39 public theorems · 10 definitions · 647 lines

Any graded ring homomorphism `f : 𝒜 →+*ᵍ ℬ` surjective in all degrees `n ≥ d₀` satisfies `ℬ₊ ≤ √(f(𝒜₊) B)` and induces a closed immersion `Proj ℬ ⟶ Proj 𝒜`, while any graded ring homomorphism bijective in all degrees `n ≥ d₀` induces a scheme isomorphism `Proj ℬ ≅ Proj 𝒜`. Specializing to the `d₀`-truncated graded subring `A_{≥ d₀}^• = A_0 ⊕ ⨁_{n ≥ d₀} A_n` yields the canonical degree-truncation isomorphism `Proj 𝒜 ≅ Proj (GradedRing.truncatedGrade 𝒜 d₀)` over `Spec (𝒜 0)`. Over `ℚ[X]` at cutoff `d₀ = 2`, the unradicalized ideal containment fails while the radical containment holds and yields a global scheme isomorphism.

**Main declarations**

- `HomogeneousLocalization.Away.equivOfEventuallyBijective`, `AlgebraicGeometry.Proj.isClosedImmersion_mapOfIrrelevantLERadical_of_eventually_surjective`, `AlgebraicGeometry.Proj.isIso_mapOfIrrelevantLERadical_of_eventually_bijective`, `AlgebraicGeometry.Proj.isoOfEventuallyBijective`: eventual surjectivity closed immersions and eventual bijectivity isomorphisms.
- `GradedRing.truncatedSubring`, `GradedRing.truncatedGrade`, `GradedRing.truncatedInclusion`, `GradedRing.truncatedZeroRingEquiv`, `GradedAlgebra.truncatedSubalgebra`, `GradedAlgebra.truncatedSubmodule`, `AlgebraicGeometry.Proj.truncatedIso`: degree-truncated graded subrings/subalgebras and the canonical scheme isomorphism.
- `AlgebraicGeometry.Proj.ratPolyTruncatedTwoWitness`: strict radical functoriality witness on `ℚ[X]` at cutoff `d₀ = 2`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Veronese Graded Subrings, Prime Correspondence, and Homogeneous Localizations

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.Veronese` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/Veronese.lean) · 37 public theorems · 21 definitions · 771 lines

Formalizes the `d`-th Veronese subring `A^{(d)}` and reindexed `ℕ`-grading of an `ℕ`-graded commutative ring or `R`-algebra, the Veronese homogeneous prime correspondence and Zariski homeomorphism `ProjectiveSpectrum (veroneseGrade 𝒜 d) ≃ₜ ProjectiveSpectrum 𝒜`, and the canonical ring isomorphisms of degree-zero homogeneous localizations `(A^{(d)})_{(g)} ≃+* A_{(g)}` and stalks `(A^{(d)})_{(𝔮)} ≃+* A_{(𝔭_𝔮)}`.

**Main declarations**

- `GradedRing.veroneseSubring`, `GradedRing.veroneseGrade`, `GradedRing.veroneseGradedRing`, `GradedRing.veroneseZeroRingEquiv`
- `GradedAlgebra.veroneseSubalgebra`, `GradedAlgebra.veroneseSubmodule`, `GradedAlgebra.veroneseGradedAlgebra`, `GradedAlgebra.veroneseZeroAlgEquiv`, `GradedAlgebra.veroneseOneLinearEquiv`
- `ProjectiveSpectrum.veroneseContract`, `ProjectiveSpectrum.veroneseLift`, `ProjectiveSpectrum.veroneseHomeomorph`
- `HomogeneousLocalization.veroneseAwayRingEquiv`, `HomogeneousLocalization.veroneseAtPrimeRingEquiv`

**Sources**: [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Weighted Polynomial Graded Dimensions, Rational Hilbert Series, and Coordinate-Locus Disjointness

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.WeightedHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/WeightedHilbert.lean) · 39 public theorems · 13 definitions · 1,053 lines

Over a field $K$ and a positive weight tuple $w = (w_0, \dots, w_{n-1}) \in \mathbb{N}_{>0}^n$, this module develops:

1. **Weighted graded piece bases & exact dimensions**: explicit monomial `Module.Basis` for both `MvPolynomial.weightedHomogeneousSubmodule K w d` and its universe-lifted variant `weightedGradingSubmodule K w d` indexed by `weightedMonomialFinsetOfWeights w d`, yielding the exact `Module.finrank` formula in terms of `weightedMonomialCount`.
2. **Rational Hilbert series in `PowerSeries ℤ`**: the weighted polynomial generating series `weightedPolyHilbertSeries ws`, the recurrence `weightedPolyHilbertSeries_cons`, the rational product identity `weightedPolyHilbertSeries_mul_prod_eq_one`, hypersurface and codimension-$2$ complete-intersection Hilbert series, and exact `quotientPiece` dimension formulas.
3. **Coordinate-stratum disjointness criteria**: the coordinate-stratum vanishing ideal `coordVanishingIdeal K w S` and specialization `coordRestrict K S` sending `X (.up i)` to `0` for `i ∉ S`, showing that if a homogeneous ideal `I` contains polynomials specializing to pure nonzero powers `c_j * X (.up j) ^ k_j` for each `j ∈ S` (or a single pure power for `S = {j}`), then `V_+(I)` is disjoint from `V_+(coordVanishingIdeal K w S)` in `ProjectiveSpectrum` and in `weightedProjScheme K w`.
4. **Concrete `[Nontrivial]` witnesses**: Hilbert-series comparisons between weights `[1, 1, 2, 5]` (degree `10`) and `[1, 1, 3, 3]` (degree `9`), quotient graded dimensions, regular-pair complete-intersection dimensions, and coordinate-stratum disjointness and non-disjointness witnesses over `ℚ`.

**Main declarations**

- `AlgebraicGeometry.weightedHomogeneousMonomialBasis`, `AlgebraicGeometry.weightedGradingMonomialBasis`, `AlgebraicGeometry.finrank_weightedHomogeneousSubmodule`, `AlgebraicGeometry.finrank_weightedGradingSubmodule`
- `AlgebraicGeometry.weightedPolyHilbertSeries`, `AlgebraicGeometry.weightedPolyHilbertSeries_cons`, `AlgebraicGeometry.weightedPolyHilbertSeries_mul_prod_eq_one`, `AlgebraicGeometry.weightedHypersurfaceHilbertSeries`, `AlgebraicGeometry.weightedCompleteIntersectionHilbertSeries`, `AlgebraicGeometry.finrank_quotientPiece_weightedHypersurface`, `AlgebraicGeometry.finrank_quotientPiece_weightedCompleteIntersection`
- `AlgebraicGeometry.coordVanishingIdeal`, `AlgebraicGeometry.coordRestrict`, `AlgebraicGeometry.disjoint_zeroLocus_coordVanishingIdeal`, `AlgebraicGeometry.not_le_coordVanishingIdeal_weightedProjScheme`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Dolgachev 1982](https://doi.org/10.1007/bfb0101508), *Weighted projective varieties*


### Coarse Projective Line Veronese Identification

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.WeightedVeronese` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/WeightedVeronese.lean) · 20 public theorems · 7 definitions · 493 lines

Given a Geigle–Lenzing homogeneous coordinate algebra `WeightedCoordAlg p lam` ($S(\mathbf{p}, \boldsymbol{\lambda})$) over a commutative ring `k`, this module establishes the coarse projective line identification via the Veronese $k$-subalgebra along the canonical element $\vec{c} = \mathrm{canonical}(\mathbf{p})$, proved unconditionally under standard Lean axioms:

1. Injectivity of `m ↦ m • StringGroup.canonical p` for positive weights `0 < p i`.
2. The Veronese $k$-subalgebra `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseSubalgebra` ($\bigoplus_{m \ge 0} S(\mathbf{p}, \boldsymbol{\lambda})_{m\vec{c}}$) equipped with its internal `ℕ`-grading `coarsePiece` and graded algebra structure `coarseGradedAlgebra`.
3. The $\mathbb{N}$-graded $k$-algebra isomorphism `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseAlgEquiv` with `MvPolynomial (Fin 2) k` ($U_0 \mapsto x_0^{p_0}$, $U_1 \mapsto x_1^{p_1}$) and the degreewise $k$-linear equivalence `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarsePieceLinearEquiv`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseSubalgebra`: the coarse Veronese $k$-subalgebra $\sum_{m \ge 0} S(\mathbf{p}, \boldsymbol{\lambda})_{m\vec{c}}$.
- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarsePiece`: the degree-$m$ homogeneous piece of `coarseSubalgebra p lam` (`m : ℕ`).
- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseGradedAlgebra`: internal `ℕ`-graded $k$-algebra structure on `coarseSubalgebra p lam` for positive weights.
- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseAlgHom`, `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseAlgEquiv`: the canonical $k$-algebra homomorphism and isomorphism $k[U_0, U_1] \xrightarrow{\sim} S(\mathbf{p}, \boldsymbol{\lambda})_{\mathbb{N}\vec{c}}$.
- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarsePieceLinearEquiv`: degreewise $k$-linear isomorphism $k[U_0, U_1]_m \xrightarrow{\sim} S(\mathbf{p}, \boldsymbol{\lambda})_{m\vec{c}}$.

**Main results**

- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.nsmul_canonical_injective`: injectivity of $m \mapsto m\vec{c}$ for positive weights `0 < p i`.
- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.isInternal_coarsePiece`: internal direct-sum `ℕ`-grading of `coarseSubalgebra p lam`.
- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseAlgHom_mem_coarsePiece`, `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseAlgHom_bijective`, `PaperLib.AlgebraicGeometry.WeightedCoordAlg.coarseAlgEquiv_mem_coarsePiece_iff`: degree preservation, bijectivity, and homogeneous reflection for `coarseAlgHom` / `coarseAlgEquiv`.
- `PaperLib.AlgebraicGeometry.WeightedCoordAlg.nontrivial_coarseSubalgebra`: nontriviality of `coarseSubalgebra p lam` over any nontrivial commutative ring `k` for positive weights.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Finite Projective Point Sets and Zero-Dimensional Homogeneous Ideals

`PaperLib.AlgebraicGeometry.ProjectiveSpectrum.ZeroDimPoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveSpectrum/ZeroDimPoints.lean) · 16 public theorems · 2 definitions · 576 lines

Foundations for finite point sets and zero-dimensional closed subschemes in $\mathbb{P}^n_K = \mathrm{Proj}\,K[X_0, \dots, X_n]$:

1. Homogeneous point-evaluation ideals `homogEvalIdeal v` of coordinate vectors `v : σ → K`, together with scaling invariance, primality, and irrelevant saturation.
2. Projective Lagrange interpolation, exact Hilbert function values in degrees `m` with `r ≤ m + 1`, and homogeneous colon ideals for finite pairwise non-proportional point sets.
3. Classification of radical, saturated homogeneous ideals of eventually constant Hilbert function over algebraically closed fields as intersections of homogeneous point-evaluation ideals, plus concrete witnesses over `ℚ`.

**Main declarations**

- `MvPolynomial.homogEvalIdeal`, `MvPolynomial.homogEvalIdeal_def`, `MvPolynomial.mem_homogEvalIdeal_iff`, `MvPolynomial.mem_homogEvalIdeal_iff_of_isHomogeneous`, `MvPolynomial.homogEvalIdeal_smul`, `MvPolynomial.isPrime_homogEvalIdeal`, `MvPolynomial.isSaturated_homogEvalIdeal`
- `MvPolynomial.hilbertFun_iInf_homogEvalIdeal_le`, `MvPolynomial.hilbertFun_iInf_homogEvalIdeal_eq_of_ge`, `MvPolynomial.colon_iInf_homogEvalIdeal`, `MvPolynomial.colon_iInf_homogEvalIdeal_eq_self_iff`
- `MvPolynomial.exists_points_of_isRadical_isSaturated_hilbertFun_eventually_eq`
- `MvPolynomial.hilbertFun_twoPoints_projLine_rat`, `MvPolynomial.colon_twoPoints_projLine_rat_eq_self`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


