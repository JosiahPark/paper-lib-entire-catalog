# Foliation

Area `PaperLib.AlgebraicGeometry.Foliation` of DeepMind's PaperLib: 17 modules, 654 public theorems, 128 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BottConnection` | 36 | Saturated Submodules, Involutive Derivations, and Bott's Partial Connection |
| `CyclicQuotient` | 53 | Diagonal Cyclic-Quotient Actions and Semi-Invariant Polynomial Derivations |
| `Ekedahl/Correspondence` | 11 | Ekedahl's Correspondence for `p`-Closed Foliations |
| `Ekedahl/Factorization` | 3 | Height-One Purely Inseparable Factorization Over Perfect Fields |
| `Ekedahl/MorphismFoliation` | 40 | Morphism Foliations, Differential Annihilators, and Height-One Pure Inseparability |
| `Ekedahl/Quotient` | 24 | Quotient of a Characteristic-p Scheme by a Tangent Subsheaf |
| `Ekedahl/Subsheaf` | 69 | Tangent Subsheaves, Foliations, Morphism Annihilators, and Height-One Pure Inseparability |
| `Ekedahl/TangentSheaf` | 32 | Scheme Tangent Subsheaves, `p`-Closed Foliations, and Generic-Fiber Saturation |
| `FrobeniusPfaffian` | 21 | Algebraic Frobenius–Pfaffian Integrability and Closed `1`-Form Pencils |
| `JacobsonDegree` | 35 | Characteristic-`p` Iterated Derivations, `p`-Closed Foliations, and Jacobson's Degree Theorem |
| `KaehlerExterior` | 22 | Universal Kähler Exterior Derivative, Cartan–Palais Duality, and Conormal Submodules |
| `LeafIdeal` | 66 | Tangent Derivations to Ideals, Collinearity Ideals, and Algebraic Leaf Ideals |
| `PfaffianFoliation` | 65 | Pfaffian Foliations, Conormal–Derivation Galois Duality, and Point-Tangent Pairing |
| `RankJacobson` | 14 | Finite-Rank `p`-Closed Foliations and General Jacobson Correspondence |
| `SchemeCocycle` | 53 | Rank-One Scheme Foliations, Canonical Cocycle Line Bundles, and the Euler Foliation |
| `SeidenbergResolution` | 40 | Seidenberg Resolution of Surface Foliation Singularities |
| `SingularityIndex` | 70 | Surface Foliation Singularity Indices and Point-Blowup Transformation Laws |

### Saturated Submodules, Involutive Derivations, and Bott's Partial Connection

`PaperLib.AlgebraicGeometry.Foliation.BottConnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/BottConnection.lean) · 36 public theorems · 4 definitions · 675 lines

This module develops the module-theoretic and Lie-algebraic foundations of algebraic foliations on commutative algebras, extending `PaperLib.LinearAlgebra.Submodule.Saturation`:

1. **Quotient torsion-freeness, kernel saturation, and closure operator**: over an arbitrary ring `R`, a submodule `F : Submodule R E` is saturated (`F.IsSaturated`) if and only if the quotient `E ⧸ F` satisfies `Module.IsTorsionFree R (E ⧸ F)`, and the kernel of any linear map into a torsion-free module is saturated. Over a commutative semiring, `Submodule.saturation` packages as a bundled `ClosureOperator (Submodule R E)` whose closed elements are the saturated submodules.
2. **Reflexivity of saturated submodules over integral domains**: if `E` is a finitely generated reflexive module over an integral domain `R`, then every saturated submodule `F ≤ E` is reflexive (`Module.IsReflexive R F`), proved via base change to `FractionRing R` and denominator clearing; conversely, `(X) ≤ ℚ[X]` is free of rank one (hence reflexive) yet not saturated.
3. **Involutive derivation submodules, algebraic foliations, and Bott's partial connection**: for a commutative `k`-algebra `A`, we establish the `A`-scalar Leibniz-bracket identities on `Derivation k A A`, define involutive submodules (`Derivation.IsInvolutive`) and algebraic foliations (`Derivation.IsAlgebraicFoliation`), prove intersection closure and automatic rank-one involutivity, separate involutivity and saturation on `MvPolynomial (Fin 3) ℚ`, and construct Bott's flat partial connection `Derivation.bottConnection` on `Derivation k A A ⧸ F`.

**Main declarations**

- `Submodule.isSaturated_iff_moduleIsTorsionFree_quotient`: over any ring `R`, `F.IsSaturated` holds if and only if `Module.IsTorsionFree R (E ⧸ F)`.
- `LinearMap.isSaturated_ker`: the kernel of a linear map into a torsion-free module is saturated.
- `Submodule.saturationClosureOperator`: `Submodule.saturation` bundled as a `ClosureOperator` on `Submodule R E`.
- `Submodule.IsSaturated.isReflexive`: every saturated submodule of a finitely generated reflexive module over an integral domain is reflexive.
- `Derivation.IsInvolutive`: predicate that an `A`-submodule `F` of `Derivation k A A` is closed under the commutator Lie bracket.
- `Derivation.IsAlgebraicFoliation`: predicate that `F` is both saturated and involutive.
- `Derivation.bottConnection`: Bott's `A`-linear flat partial connection along an involutive submodule `F` acting by `k`-linear endomorphisms on `Derivation k A A ⧸ F`.

**Sources**: [Brunella 2015](https://doi.org/10.1007/978-3-319-14310-1), *Birational Geometry of Foliations*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bott 1972](https://doi.org/10.1007/bfb0058509), *Lectures on characteristic classes and foliations*; [Baum & Bott 1972](https://doi.org/10.4310/jdg/1214431158), *Singularities of holomorphic foliations*


### Diagonal Cyclic-Quotient Actions and Semi-Invariant Polynomial Derivations

`PaperLib.AlgebraicGeometry.Foliation.CyclicQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/CyclicQuotient.lean) · 53 public theorems · 6 definitions · 680 lines

Given a commutative ring `k`, a unit `ζ : kˣ`, and nonnegative integer weights `a₁ a₂ : ℕ`, this module constructs the diagonal linear action `g_{ζ, a₁, a₂}` on `k × k`, the diagonal `k`-algebra automorphism `σ_{ζ, a₁, a₂}` of `MvPolynomial (Fin 2) k`, and the induced affine-plane scheme automorphism on `Spec (.of (MvPolynomial (Fin 2) k))`. For a general commutative `k`-algebra `A`, building on `Derivation.conjAlgEquiv` (`σ_* D = σ ∘ D ∘ σ⁻¹`), we define `χ`-semi-invariance `PaperLib.Derivation.IsSemiInvariant` (`σ_* D = χ • D`) and the origin evaluation `PaperLib.Derivation.evalOrigin` on bivariate polynomial derivations.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Foliation.diagonalLinearAction`: diagonal `k`-linear action `(u₀, u₁) ↦ ((ζ ^ a₁ : kˣ) • u₀, (ζ ^ a₂ : kˣ) • u₁)` on `k × k`.
- `PaperLib.AlgebraicGeometry.Foliation.diagonalPolyAlgEquiv`: diagonal `k`-algebra automorphism of `MvPolynomial (Fin 2) k` sending `X 0 ↦ (ζ ^ a₁ : kˣ) • X 0` and `X 1 ↦ (ζ ^ a₂ : kˣ) • X 1`, with explicit inverse `diagonalPolyAlgEquiv ζ⁻¹ a₁ a₂`.
- `PaperLib.AlgebraicGeometry.Foliation.diagonalPlaneAut`: induced automorphism of the affine plane `Spec (.of (MvPolynomial (Fin 2) k))`.
- `PaperLib.Derivation.IsSemiInvariant`: `χ`-semi-invariance `D.conjAlgEquiv σ = (χ : k) • D` of an algebra derivation `D : Derivation k A A` under `σ : A ≃ₐ[k] A`.
- `PaperLib.Derivation.evalOrigin`: origin value `(D(X 0)(0, 0), D(X 1)(0, 0)) : k × k` of a bivariate polynomial derivation.

**Main results**

- `PaperLib.AlgebraicGeometry.Foliation.diagonalLinearAction_eq_self_iff`: isolated origin fixed-point criterion under coprime finite order `r ≥ 2`.
- `PaperLib.AlgebraicGeometry.Foliation.diagonalLinearAction_inv_evalOrigin_of_isSemiInvariant`, `PaperLib.AlgebraicGeometry.Foliation.evalOrigin_eq_smul_diagonalLinearAction_of_isSemiInvariant`, `PaperLib.AlgebraicGeometry.Foliation.ne_one_of_isSemiInvariant_diagonalPolyAlgEquiv`, and `evalOrigin_eq_zero_of_isSemiInvariant_diagonalPolyAlgEquiv_one` (in `PaperLib.AlgebraicGeometry.Foliation`): character transformation of `evalOrigin`, character nontriviality when `evalOrigin ≠ (0, 0)`, and origin vanishing when `χ = 1`, together with rational witnesses over `ℚ`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Ekedahl's Correspondence for `p`-Closed Foliations

`PaperLib.AlgebraicGeometry.Foliation.Ekedahl.Correspondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/Ekedahl/Correspondence.lean) · 11 public theorems · 3 definitions · 791 lines

Over a perfect field `k` of prime characteristic `p`, this module proves **Ekedahl's correspondence** (`\ref{ekedahl}`) relating `p`-closed tangent foliations `ℱ : (X ↘ Spec (.of k)).TangentSubsheaf` on a normal `k`-variety `X` to height-one purely inseparable `k`-morphisms `g : X ⟶ Z`:

1. **Function-field correspondence and Ekedahl's degree/inversion theorems**:
- `range_functionFieldMap_quotientHom_eq`: `Set.range (quotientHom p hX ℱ).functionFieldMap = Derivation.invariantSubfield k (genericFiber k ℱ)`.
- `finrank_quotientScheme`: `[K(X) : K(X / ℱ)] = p ^ ℱ.rank k`.
- `morphismFoliation_quotientHom`: `morphismFoliation (Spec (.of k)) (quotientHom p hX ℱ) = ℱ`.
- `finrank_eq_prime_pow_rank_morphismFoliation`: converse degree formula `[K(X) : K(Z)] = p ^ (morphismFoliation (Spec (.of k)) g).rank k`.
- `isIso_of_isPurelyInseparableMorphism_of_isSeparableMorphism`: Zariski rigidity for separable purely inseparable morphisms into normal integral schemes.
- `quotientEquivOfIsHeightOne`: canonical `k`-scheme isomorphism `quotientScheme p hX (morphismFoliation (Spec (.of k)) g) ≅ Z` under `X`, plus universal quotient descent `exists_factorThrough_quotientScheme`.
2. **`[Nontrivial]` Ekedahl witness on `𝔸¹` over `𝔽_p`**:
- `affineLine_zmod_quotient_witness`: takes `ℱ = ⊤` on `𝔸¹_{𝔽_p}` and exhibits a nontrivial normal quotient `Z`, height-one purely inseparable `quotientHom p hX ⊤`, `[K(X) : K(Z)] = p`, and full foliation recovery `morphismFoliation (Spec (.of (ZMod p))) q = ⊤`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.range_functionFieldMap_quotientHom_eq`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.finrank_quotientScheme`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.morphismFoliation_quotientHom`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.finrank_eq_prime_pow_rank_morphismFoliation`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.exists_factorThrough_quotientScheme`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.quotientEquivOfIsHeightOne`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.quotientHom_comp_quotientEquivOfIsHeightOne`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.quotientEquivOfIsHeightOne_inv_comp`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isOver_quotientEquivOfIsHeightOne`
- `AlgebraicGeometry.Scheme.Hom.isIso_of_isPurelyInseparableMorphism_of_isSeparableMorphism`
- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.affineLine_zmod_quotient_witness`

**Sources**: [Brunella 2015](https://doi.org/10.1007/978-3-319-14310-1), *Birational Geometry of Foliations*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Ekedahl 1987](https://doi.org/10.1090/pspum/046.2/927978), *Foliations and inseparable morphisms*; [Miyaoka 1987](https://doi.org/10.1090/pspum/046.1/927960), *Deformations of a morphism along a foliation and applications*; [Rudakov & Shafarevich 1976](https://doi.org/10.1070/im1976v010n06abeh001833), *Inseparable morphisms of algebraic surfaces*


### Height-One Purely Inseparable Factorization Over Perfect Fields

`PaperLib.AlgebraicGeometry.Foliation.Ekedahl.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/Ekedahl/Factorization.lean) · 3 public theorems · 0 definitions · 232 lines

Over a perfect field `k` of prime characteristic `p`, this module establishes the height-one factorization of arbitrary purely inseparable `k`-morphisms between normal `k`-varieties (`\ref{factorisation}`), together with the induced strong-induction principle on function-field degree and a negative witness showing that `F_X ≫ F_X` on `𝔸¹_{𝔽_p}` is purely inseparable without being of height one:

1. **Height-one factorization and induction (`\ref{factorisation}`)**:
- `exists_heightOne_factorization`: every non-separable purely inseparable `k`-morphism `f : X ⟶ Y` between normal `k`-varieties factors through the height-one quotient `g = quotientHom p hX (morphismFoliation (Spec (.of k)) f)` and a purely inseparable `k`-morphism `f₂ : X / ℱ ⟶ Y` of strictly smaller degree `[K(X/ℱ) : K(Y)] < [K(X) : K(Y)]`.
- `IsPurelyInseparableMorphism.induction_heightOne`: any property of `k`-morphisms between normal `k`-varieties that holds on height-one purely inseparable `k`-morphisms and is closed under composition holds for every purely inseparable `k`-morphism between normal `k`-varieties.
2. **Negative `[Nontrivial]` witness**:
- `not_isHeightOne_frobenius_sq_affineLine`: on `𝔸¹_{𝔽_p}`, the iterated Frobenius `X.frobenius p hX ≫ X.frobenius p hX` is purely inseparable yet not height-one purely inseparable.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.exists_heightOne_factorization`
- `AlgebraicGeometry.Scheme.Hom.IsPurelyInseparableMorphism.induction_heightOne`
- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.not_isHeightOne_frobenius_sq_affineLine`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Ekedahl 1987](https://doi.org/10.1090/pspum/046.2/927978), *Foliations and inseparable morphisms*; [Rudakov & Shafarevich 1976](https://doi.org/10.1070/im1976v010n06abeh001833), *Inseparable morphisms of algebraic surfaces*; [Shepherd-Barron 1991](https://doi.org/10.1007/bf01243913), *Geography for surfaces of general type in positive characteristic*


### Morphism Foliations, Differential Annihilators, and Height-One Pure Inseparability

`PaperLib.AlgebraicGeometry.Foliation.Ekedahl.MorphismFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/Ekedahl/MorphismFoliation.lean) · 40 public theorems · 11 definitions · 988 lines

For a morphism of schemes `f : X ⟶ Y` over a base scheme `S` (`[X.Over S] [Y.Over S] [f.IsOver S]`), this module constructs the tangent subsheaf `morphismFoliation S f` (`ℱ_f ⊆ 𝒯_{X/S}`) of derivations annihilating `f^{-1} 𝒪_Y`, connects it to relative differentials via the Jacobi–Zariski sequence, proves the generic-fiber separability criterion `ℱ_f = ⊥ ↔ f.IsSeparableMorphism`, and formalizes purely inseparable morphisms of height one together with `[Nontrivial]` witnesses on `𝔸¹` over `𝔽_p`:

1. **Foliation associated to a morphism (`morphismFoliation`)**:
- Local sections `(morphismFoliation S f).sections U` consist of derivations `ν : (U.ι ≫ (X ↘ S)).TangentDerivation` killing `f.appLE V W hWV s` on all `W ≤ U`.
- `morphismFoliationSectionsEquiv` identifies `(morphismFoliation S f).sections U` `Γ(X, U)`-linearly with `(U.ι ≫ f).TangentDerivation`.
- Involutivity, `p`-closedness, saturation (`[IsIntegral X]`), quasi-coherence and the foliation property (`[IsIntegral X] [LocallyOfFiniteType (X ↘ Spec (.of k))]`), plus `morphismFoliation_id` and `morphismFoliation_frobenius`.
2. **Annihilator of differentials via Jacobi–Zariski**:
- `mem_morphismFoliation_iff_differentialsPullback_comp_eq_zero` identifies `ν ∈ (morphismFoliation S f).sections U` with vanishing of the composite with `differentialsPullback (U.ι ≫ f) (Y ↘ S)`.
- `morphismFoliationSectionsEquivAnnihilator` and `morphismFoliationSectionsEquivDifferentialsHom` package the equivalences with annihilators of `f^* Ω_{Y/S} ⟶ Ω_{X/S}` and with `((U.ι ≫ f).differentials ⟶ 𝒪_U)`.
3. **Generic fiber and zero-iff-separable criterion**:
- `genericFiber_morphismFoliation` identifies `genericFiber k (morphismFoliation (Spec (.of k)) f)` with `Derivation.annihilatorSubmodule k (Set.range f.functionFieldMap)` and linearly with `Derivation Y.functionField X.functionField X.functionField`.
- `morphismFoliation_eq_bot_iff_isSeparableMorphism` proves `morphismFoliation (Spec (.of k)) f = ⊥ ↔ f.IsSeparableMorphism` for any dominant `k`-morphism of integral `k`-schemes with `X` locally of finite type over `k`.
4. **Height-one purely inseparable morphisms and `[Nontrivial]` witnesses**:
- `IsPurelyInseparableMorphism` and `IsHeightOnePurelyInseparable`, closure lemmas, Frobenius cover bridge, and reverse-Frobenius factorization (`factor_comp_eq_frobenius`) via `epi_of_surjective_of_isReduced`.
- `[Nontrivial]` positive and negative witnesses on `Spec (.of (ZMod p)[X])` (`𝔸¹_{𝔽_p}`).

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.morphismFoliation`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.morphismFoliationSectionsEquiv`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isInvolutive_morphismFoliation`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isPClosed_morphismFoliation`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isSaturated_morphismFoliation`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isQuasicoherent_morphismFoliation`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isFoliation_morphismFoliation`: the tangent subsheaf `ℱ_f` attached to a morphism `f : X ⟶ Y` over `S`.
- `TangentSubsheaf.mem_morphismFoliation_iff_differentialsPullback_comp_eq_zero`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.morphismFoliationSectionsEquivAnnihilator`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.morphismFoliationSectionsEquivDifferentialsHom`: identification of `ℱ_f` with annihilators of `differentialsPullback` and with `(Ω¹_{X/Y})^\vee`.
- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.genericFiber_morphismFoliation`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.genericFiberMorphismFoliationEquiv`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.morphismFoliation_eq_bot_iff_isSeparableMorphism`: generic fiber identification and separability criterion.
- `AlgebraicGeometry.Scheme.Hom.IsPurelyInseparableMorphism`, `AlgebraicGeometry.Scheme.Hom.IsHeightOnePurelyInseparable`, `AlgebraicGeometry.Scheme.Hom.IsHeightOnePurelyInseparable.factor_comp_eq_frobenius`: purely inseparable and height-one purely inseparable morphisms of integral schemes.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Ekedahl 1987](https://doi.org/10.1090/pspum/046.2/927978), *Foliations and inseparable morphisms*; [Miyaoka 1987](https://doi.org/10.1090/pspum/046.1/927960), *Deformations of a morphism along a foliation and applications*; [Langer 2014](https://doi.org/10.1007/s00222-014-0534-z), *Bogomolov's inequality for Higgs sheaves in positive characteristic*


### Quotient of a Characteristic-p Scheme by a Tangent Subsheaf

`PaperLib.AlgebraicGeometry.Foliation.Ekedahl.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/Ekedahl/Quotient.lean) · 24 public theorems · 8 definitions · 1,034 lines

For an integral scheme `X` in prime characteristic `p` (`hX : (p : Γ(X, ⊤)) = 0`) over a base scheme `S` and a tangent subsheaf `ℱ : (X ↘ S).TangentSubsheaf`, this module constructs the quotient scheme `X / ℱ` as the relative spectrum of the annihilated subalgebra presheaf of `(X.frobenius p hX)_* 𝒪_X` and establishes its basic algebraic-geometric properties:

1. **Quotient by a tangent subsheaf (`\ref{foltomor}`)**:
- Proves `IsAffineHom (X.frobenius p hX)` and defines `annihilatedSubalgebraPresheaf p hX ℱ` of sections of `(X.frobenius p hX)_* 𝒪_X` annihilated by all local sections of `ℱ`.
- Proves `IsCoequifibered` over integral schemes (`isCoequifibered_annihilatedSubalgebraPresheaf`) and defines `quotientScheme`, `quotientHom : X ⟶ quotientScheme`, and `quotientFactor : quotientScheme ⟶ X` satisfying `quotientHom ≫ quotientFactor = X.frobenius`, together with the `S`-scheme structure over perfect bases `[IsPerfect S p]`.
2. **Geometric properties and chart/function-field bridges**:
- Proves `IsUniversalHomeomorphism (quotientHom p hX ℱ)`, `IsIntegral`, and `IsNormalScheme` for `quotientScheme p hX ℱ`.
- Over a perfect field `k` of characteristic `p`, proves `IsFinite (quotientFactor p hX ℱ)`, `IsVarietyOver k` for `quotientScheme p hX ℱ`, `IsFrobCover (quotientHom p hX ℱ)`, and `IsHeightOnePurelyInseparable p hX (quotientHom p hX ℱ)`.
- Provides clean chart and function-field bridges (`frobeniusChartIso`, `quotientCoverChart`, `quotientHom_chart_comp`, `quotientHom_functionFieldMap_of_cov`) for Ekedahl's correspondence.

**Main declarations**

- `AlgebraicGeometry.Scheme.isAffineHom_frobenius`
- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.frobeniusSectionsEquiv`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.annihilatedSubalgebraPresheaf`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.quotientScheme`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.quotientHom`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.quotientFactor`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.quotientHom_comp_quotientFactor`
- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isUniversalHomeomorphism_quotientHom`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isIntegral_quotientScheme`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isNormalScheme_quotientScheme`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isFinite_quotientFactor`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isVarietyOver_quotientScheme`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isFrobCover_quotientHom`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.isHeightOnePurelyInseparable_quotientHom`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Brunella 2015](https://doi.org/10.1007/978-3-319-14310-1), *Birational Geometry of Foliations*; [Ekedahl 1987](https://doi.org/10.1090/pspum/046.2/927978), *Foliations and inseparable morphisms*; [Rudakov & Shafarevich 1976](https://doi.org/10.1070/im1976v010n06abeh001833), *Inseparable morphisms of algebraic surfaces*


### Tangent Subsheaves, Foliations, Morphism Annihilators, and Height-One Pure Inseparability

`PaperLib.AlgebraicGeometry.Foliation.Ekedahl.Subsheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/Ekedahl/Subsheaf.lean) · 69 public theorems · 13 definitions · 1,316 lines

For a morphism of schemes `f : X ⟶ S`, this module develops the subsheaf theory of the relative tangent sheaf `𝒯_{X/S}` (`Scheme.Hom.TangentDerivation`) needed for Ekedahl's correspondence:

1. **Tangent subsheaves and complete lattice (`Scheme.Hom.TangentSubsheaf`)**:
- Subsheaves of `Γ(X, U)`-submodules of `(U.ι ≫ f).TangentDerivation` closed under open restriction `Derivation.restrictLE` and the Zariski sheaf gluing axiom (`mem_of_sSup_eq`), equipped with a full `CompleteLattice` (`≤`, `⊥`, `⊤`, `⊓`, `sInf`, `sSup`, `⊔`).
2. **Quasi-coherence, saturation, Lie involutivity, `p`-closedness, and foliations**:
- `IsQuasicoherent`, `IsSaturated`, `IsInvolutive`, `IsPClosed`, and `IsFoliation`, together with lattice closure lemmas and domain characterizations on integral schemes.
3. **Generic fiber correspondence and rank**:
- `genericFiber`, `ofGenericSubspace`, `saturatedOrderIsoGenericFiber`, and `rank` for integral schemes locally of finite type over `Spec (.of k)`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.instCompleteLattice`: tangent subsheaves and their complete lattice structure.
- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.IsQuasicoherent`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.IsSaturated`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.IsInvolutive`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.IsPClosed`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.IsFoliation`: structural predicates on tangent subsheaves.
- `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.genericFiber`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.ofGenericSubspace`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.saturatedOrderIsoGenericFiber`, `AlgebraicGeometry.Scheme.Hom.TangentSubsheaf.rank`: generic fiber correspondence and rank.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Ekedahl 1987](https://doi.org/10.1090/pspum/046.2/927978), *Foliations and inseparable morphisms*; [Miyaoka 1987](https://doi.org/10.1090/pspum/046.1/927960), *Deformations of a morphism along a foliation and applications*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Scheme Tangent Subsheaves, `p`-Closed Foliations, and Generic-Fiber Saturation

`PaperLib.AlgebraicGeometry.Foliation.Ekedahl.TangentSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/Ekedahl/TangentSheaf.lean) · 32 public theorems · 9 definitions · 771 lines

Let `f : X ⟶ S` be a morphism of schemes, and in the geometric case `S = Spec (.of k)` let `X` be an integral `k`-scheme or normal `k`-variety over a field `k`. This module develops the sheaf-level foundation for Ekedahl's theory of foliations and `p`-closed foliations on schemes:

1. **Local module structure, open restriction, `p`-th power, and affine/generic charts on `Scheme.Hom.TangentDerivation`**:
- Global sections `Γ(X, ⊤)` act `Γ(X, ⊤)`-linearly on `f.TangentDerivation`, so `(U.ι ≫ f).TangentDerivation` is naturally a `Γ(X, U)`-module via `U.topSectionIso : Γ(X, U) ≅ Γ(U, ⊤)`.
- Open restriction `restrictLE` along `V ≤ U` preserves module operations, Lie brackets `⁅∂₁, ∂₂⁆`, and characteristic-`p` `p`-th powers `powChar p`, and satisfies sheaf locality on open covers.
- Over an affine open `U` mapping into an affine open `V` of `S`, `(U.ι ≫ f).TangentDerivation` identifies `Γ(X, U)`-linearly with `Derivation Γ(S, V) Γ(X, U) Γ(X, U)` (`affineAppLEEquiv`), specializing over `S = Spec (.of k)` to `affineEquiv`; on an integral `k`-scheme, nonempty open tangent derivations extend uniquely and injectively to `Derivation k X.functionField X.functionField` (`toFunctionField`).

**Main declarations**

- `AlgebraicGeometry.Scheme.Opens.topSectionIso`: canonical ring isomorphism `Γ(X, U) ≅ Γ(U, ⊤)`.
- `AlgebraicGeometry.Scheme.Hom.Derivation.restrictLE`, `AlgebraicGeometry.Scheme.Hom.Derivation.powChar`, `AlgebraicGeometry.Scheme.Hom.Derivation.affineAppLEEquiv`, `AlgebraicGeometry.Scheme.Hom.Derivation.affineEquiv`, `AlgebraicGeometry.Scheme.Hom.Derivation.toFunctionField`: local restriction, `p`-power, affine chart equivalences, and generic-point extension of tangent derivations.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Miyaoka 1987](https://doi.org/10.1090/pspum/046.1/927960), *Deformations of a morphism along a foliation and applications*; [Ekedahl 1987](https://doi.org/10.1090/pspum/046.2/927978), *Foliations and inseparable morphisms*; [Shepherd-Barron 1991](https://doi.org/10.1007/bf01243913), *Geography for surfaces of general type in positive characteristic*


### Algebraic Frobenius–Pfaffian Integrability and Closed `1`-Form Pencils

`PaperLib.AlgebraicGeometry.Foliation.FrobeniusPfaffian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/FrobeniusPfaffian.lean) · 21 public theorems · 6 definitions · 839 lines

Building on `PaperLib.AlgebraicGeometry.Foliation.BottConnection` and `PaperLib.AlgebraicGeometry.Foliation.KaehlerExterior`, this module establishes the Frobenius integrability criterion for split tangent subbundles and the closed `1`-form pencil theorem:

1. **Algebraic Frobenius–Pfaffian integrability criterion**: given a split `A`-basis `b : Module.Basis (Fin c ⊕ Fin r) A Ω[A⁄k]`, we identify the conormal submodule of the complementary derivation submodule `F` spanned by `b.coord (Sum.inr a)` with the `A`-span of `b (Sum.inl i)` and prove the three-way `List.TFAE` equivalence among Lie involutivity of `F`, differential-ideal closure `extDeriv k A ω ∈ wedgeOneSubmodule (conormalSubmodule F)` for all `ω ∈ conormalSubmodule F`, and vanishing of `extDeriv k A (b (Sum.inl i)) * pluckerForm b` for all `i : Fin c`, contrasted with the non-integrable contact `1`-form `d X₂ - X₀ d X₁` on `MvPolynomial (Fin 3) ℚ`.
2. **Integrable `1`-form kernels and closed pencils over fields**: we show that any `1`-form `ω` satisfying `extDeriv k A ω = ι θ * ι ω` (in particular, any closed `1`-form) has involutive kernel `kerForm ω` (hence an algebraic foliation over integral domains), and prove that two closed linearly dependent `1`-forms `ω₁, ω₂` (`ω₁ ≠ 0`) over a field extension `K / k` satisfy `ω₂ = g • ω₁` for a unique `g : K` with `ι(D k K g) * ι ω₁ = 0` and `v g = 0` along `kerForm ω₁`, and `g ∉ k` whenever `ω₁, ω₂` are `k`-linearly independent.

**Main declarations**

- `KaehlerDifferential.pluckerForm`: Plücker exterior product of the first `c` basis `1`-forms of `b : Module.Basis (Fin c ⊕ Fin r) A Ω[A⁄k]`.
- `KaehlerDifferential.conormalSubmodule_span_dual_inr`: identification of the conormal submodule of the `Sum.inr` dual derivation span with the `Sum.inl` basis `1`-form span.
- `KaehlerDifferential.frobeniusPfaffian_tfae`: three-way Frobenius–Pfaffian equivalence (`TFAE`).
- `KaehlerDifferential.kerForm`: kernel submodule `{v : Derivation k A A | ⟨ω, v⟩ = 0}` of a Kähler `1`-form `ω`.
- `KaehlerDifferential.isInvolutive_kerForm_of_extDeriv_eq_ι_mul_ι`, `KaehlerDifferential.isAlgebraicFoliation_kerForm_of_extDeriv_eq_ι_mul_ι`: integrability and algebraic foliation property of `kerForm ω` under `dω = ι θ ∧ ι ω`.
- `KaehlerDifferential.existsUnique_smul_of_ι_mul_ι_eq_zero`: unique `K`-proportionality of wedge-dependent `1`-forms over fields.
- `KaehlerDifferential.existsUnique_closed_pencil_ratio`: combined closed-pencil proportionality, closedness, and first-integral theorem over field extensions.

**Sources**: [Jouanolou 1979](https://doi.org/10.1007/bfb0063393), *Équations de Pfaff algébriques*; [Bryant, Chern, Gardner et al. 1991](https://doi.org/10.1007/978-1-4613-9714-4), *Exterior Differential Systems*; [Cerveau & Mattei 1982](https://openalex.org/W588182899), *Formes intégrables holomorphes singulières*; [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*


### Characteristic-`p` Iterated Derivations, `p`-Closed Foliations, and Jacobson's Degree Theorem

`PaperLib.AlgebraicGeometry.Foliation.JacobsonDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/JacobsonDegree.lean) · 35 public theorems · 6 definitions · 784 lines

In prime characteristic `p > 0`, Lie involutivity `⁅F, F⁆ ⊆ F` alone does not suffice to construct quotients by algebraic foliations; the missing obstruction is closure under the Frobenius `p`-power operation `v ↦ v^{[p]}` on derivations (`Derivation.powExpChar` from `PaperLib.Algebra.CharP.Derivation`), discovered by Jacobson and developed geometrically by Ekedahl, Miyaoka, and Shepherd-Barron.

**Main declarations**

- `Derivation.invariantSubalgebra`, `Derivation.invariantSubfield`: invariant `k`-subalgebra `A^S` and invariant subfield `K^S` of a set of derivations `S`.
- `Derivation.IsPClosed`: `p`-closedness of `A`-submodules of `Derivation k A A` under `Derivation.powExpChar p`.
- `Derivation.powExpChar_smul_of_apply_eq_zero`, `Derivation.lie_powExpChar`, `Derivation.lie_powExpChar_eq_iterate`: restricted Lie scalar and adjoint identities.
- `Derivation.isPClosed_one`, `Derivation.isPClosed_bot`, `Derivation.isPClosed_top`, `Derivation.IsPClosed.inf`, `Derivation.isPClosed_sInf`, `Derivation.isPClosed_iInf`: characteristic-zero automatic closure and lattice closure of `IsPClosed`.
- `Derivation.pow_char_mem_invariantSubalgebra`, `Derivation.pow_char_mem_invariantSubfield`: `p`-th powers lie in the invariant subalgebra and invariant subfield.
- `Derivation.annihilatorSubmodule`: the `K`-submodule `{w : Derivation k K K | ∀ y ∈ S, w y = 0}` of derivations annihilating a subset `S ⊆ K`.
- `Derivation.jacobson_moduleFinite_subspace`, `Derivation.jacobson_finiteDimensional`, `Derivation.jacobson_finrank_eq`, `Derivation.jacobson_irreducible_X_pow_sub_C`, `Derivation.jacobson_adjoin_singleton_eq_top`, `Derivation.jacobson_eq_annihilator`, `Derivation.jacobson_annihilatorSubmodule_eq`: Jacobson's degree-`p` and derivation-recovery theorem for rank-one `p`-closed foliations.
- `Derivation.isPClosed_span_singleton_iff`: rank-one `p`-closedness criterion over a field.
- `Derivation.isPClosed_span_pderiv_zero`, `Derivation.nonPClosedDerivation`, `Derivation.powExpChar_nonPClosedDerivation_X_zero`, `Derivation.powExpChar_nonPClosedDerivation_X_one`, `Derivation.powExpChar_nonPClosedDerivation_X_one_ne_zero`, `Derivation.not_isPClosed_span_nonPClosedDerivation`, `Derivation.isInvolutive_span_nonPClosedDerivation`: positive and negative `[Nontrivial]` polynomial witnesses on `MvPolynomial (Fin 2) (ZMod p)`.

**Sources**: [Jacobson 1964](https://doi.org/10.1007/978-1-4612-9872-4), *Lectures in Abstract Algebra, Volume III: Theory of Fields and Galois Theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Jacobson 1937](https://doi.org/10.1090/s0002-9947-1937-1501922-7), *Abstract derivation and Lie algebras*; [Jacobson 1944](https://doi.org/10.2307/2371772), *Galois Theory of Purely Inseparable Fields of Exponent One*


### Universal Kähler Exterior Derivative, Cartan–Palais Duality, and Conormal Submodules

`PaperLib.AlgebraicGeometry.Foliation.KaehlerExterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/KaehlerExterior.lean) · 22 public theorems · 6 definitions · 391 lines

This module constructs the coordinate-free exterior differential calculus of Kähler `1`-forms on an arbitrary commutative `k`-algebra `A`:

1. **Universal Kähler exterior derivative**: via `KaehlerDifferential.quotKerTotalEquiv` and `KaehlerDifferential.kerTotal`, we construct the unique `k`-linear exterior derivative `KaehlerDifferential.extDeriv k A : Ω[A⁄k] →ₗ[k] ExteriorAlgebra A Ω[A⁄k]` sending `a • D k A b` to `ι(D k A a) * ι(D k A b)`, and prove exactness `d(D k A b) = 0`, the `A`-scalar Leibniz rule `d(a • ω) = ι(D k A a) * ι ω + a • dω`, degree-two image membership in `⋀[A]^2 Ω[A⁄k]`, and uniqueness among `k`-linear maps.
2. **Bivector contraction and Cartan–Palais duality**: using interior contractions `CliffordAlgebra.contractLeft` and `ExteriorAlgebra.algebraMapInv`, we construct the `A`-linear bivector pairing `KaehlerDifferential.bivectorPair v w` along two derivations `v w : Derivation k A A` and prove the Cartan–Palais identity relating `bivectorPair v w (extDeriv k A ω)` to the commutator Lie bracket `⁅v, w⁆`.
3. **Conormal submodules and degree-two differential ideal pieces**: for an `A`-submodule `F ≤ Derivation k A A` and `M ≤ Ω[A⁄k]`, we define `KaehlerDifferential.conormalSubmodule F` and `KaehlerDifferential.wedgeOneSubmodule M` and show that `bivectorPair v w` vanishes on `wedgeOneSubmodule (conormalSubmodule F)` whenever `v, w ∈ F`.

**Main declarations**

- `KaehlerDifferential.extDeriv`: universal `k`-linear exterior derivative `Ω[A⁄k] →ₗ[k] ExteriorAlgebra A Ω[A⁄k]`.
- `KaehlerDifferential.extDeriv_smul`, `KaehlerDifferential.extDeriv_mem_exteriorPower_two`, `KaehlerDifferential.extDeriv_unique`: Leibniz rule, degree-two image, and uniqueness of `extDeriv`.
- `KaehlerDifferential.bivectorPair`: `A`-linear bivector contraction along two derivations `v w : Derivation k A A` on `ExteriorAlgebra A Ω[A⁄k]`.
- `KaehlerDifferential.bivectorPair_extDeriv`: Cartan–Palais duality formula for `extDeriv`.
- `KaehlerDifferential.conormalSubmodule`: conormal `A`-submodule `{ω | ∀ v ∈ F, ⟨ω, v⟩ = 0}` in `Ω[A⁄k]`.
- `KaehlerDifferential.wedgeOneSubmodule`: degree-two submodule `M ∧ Ω[A⁄k]` in `ExteriorAlgebra A Ω[A⁄k]`.
- `KaehlerDifferential.bivectorPair_eq_zero_of_mem_wedgeOneSubmodule`: vanishing of bivector contractions along `F` on `wedgeOneSubmodule (conormalSubmodule F)`.
- `KaehlerDifferential.extDeriv_X_zero_smul_D_X_one_ne_zero`: `[Nontrivial]` non-vacuity and non-tautology witness for `extDeriv` on `MvPolynomial (Fin 2) k`.

**Sources**: [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Palais 1954](https://doi.org/10.1090/s0002-9939-1954-0065996-0), *A Definition of the Exterior Derivative in Terms of Lie Derivatives*; [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*


### Tangent Derivations to Ideals, Collinearity Ideals, and Algebraic Leaf Ideals

`PaperLib.AlgebraicGeometry.Foliation.LeafIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/LeafIdeal.lean) · 66 public theorems · 6 definitions · 1,106 lines

This module develops the ideal-theoretic side of algebraic foliations over commutative algebras, connecting `Derivation k A A` and `Ω[A⁄k]` via tangent derivations, invariant ideals, bivariate collinearity ideals, and algebraic leaf ideals. All results are proved unconditionally under standard Lean axioms:

1. **Tangent derivations and invariant ideals** (`namespace Derivation`):
- `Derivation.tangentIdealSubmodule k I`: the `A`-submodule `{v : Derivation k A A | ∀ f ∈ I, v f ∈ I}` of `k`-derivations preserving an ideal `I : Ideal A`.
- `Derivation.isInvolutive_tangentIdealSubmodule` and `Derivation.isPClosed_tangentIdealSubmodule`: Lie involutivity and characteristic-`p` `p`-closedness of `tangentIdealSubmodule k I`.
- `Derivation.isSaturatedBy_primeCompl_tangentIdealSubmodule`: for a prime ideal `I`, `tangentIdealSubmodule k I` is saturated with respect to `I.primeCompl`, whereas `Derivation.not_isSaturated_tangentIdealSubmodule_span_X_zero` shows it need not be saturated with respect to non-zero-divisors lying in `I`.
- `Derivation.IsInvariantIdeal F I`: invariance of an ideal `I` under a derivation submodule `F ≤ Derivation k A A`, equivalent to `F ≤ tangentIdealSubmodule k I` and closed under lattice and ideal operations (`⊥`, `⊤`, `⊓`, `+`, `⊔`, `*`, `^`).
2. **Collinearity ideals and plane curves** (`namespace Derivation`):
- `Derivation.collinearIdeal v w`: the ideal generated by `2 × 2` Jacobian determinants `v P * w Q - v Q * w P`.
- `Derivation.collinearIdeal_le_ker_iff`: at an `R`-point `t : A →ₐ[R] R` into an integral domain `R`, `collinearIdeal v w ≤ RingHom.ker t.toRingHom` if and only if the point derivations `t ∘ v` and `t ∘ w` are linearly dependent over `R`.
- `Derivation.mvPolynomial_finTwo_collinearIdeal_eq_span`, `Derivation.dvd_det_of_mem_tangentIdealSubmodule_of_smooth`, and `Derivation.dvd_det_of_mem_tangentIdealSubmodule_of_isPrime`: bivariate Jacobian reduction and divisibility of `v P * w Q - v Q * w P` by `h` when `v, w` are tangent to `Ideal.span {h}` for a smooth or prime plane curve `h : MvPolynomial (Fin 2) k`.
3. **Algebraic leaf ideals** (`namespace KaehlerDifferential`):
- `KaehlerDifferential.IsAlgebraicLeafIdeal Ω I`: the leaf-scheme condition `Ω.map q = (Submodule.span A (D k A '' I)).map q` modulo `I • ⊤`, where `q = (I • (⊤ : Submodule A Ω[A⁄k])).mkQ`.
- `KaehlerDifferential.tangentIdealSubmodule_eq_of_isAlgebraicLeafIdeal` and `KaehlerDifferential.annihilatorDerivations_le_tangentIdealSubmodule`: recovery of `tangentIdealSubmodule k I` as derivations pairing into `I` against `Ω`, showing every foliation derivation is tangent to every algebraic leaf ideal.
- `KaehlerDifferential.idealAnnihilatorPointDerivations_eq_annihilatorPointDerivations`: coincidence of the tangent space to a leaf ideal at an `R`-point `t` with the point-tangent space `annihilatorPointDerivations t Ω` cut out by `Ω`.
4. **Polynomial witnesses**:
- Prime non-saturation witness for `Ideal.span {X₀}` on `MvPolynomial (Fin 2) k`.
- Nodal curve witness `I = Ideal.span {X₀ X₁}` and `Ω = Span(X₀ dX₁ + X₁ dX₀)` illustrating `IsAlgebraicLeafIdeal` and point-tangent recovery at `(1, 0)`.
- Characteristic-`p` vs. characteristic-`0` tangency witness for `Ideal.span {X₀ ^ p}`.

**Main definitions**

- `Derivation.tangentIdealSubmodule`: `A`-submodule of derivations preserving `I`.
- `Derivation.IsInvariantIdeal`: invariance predicate for `F` and `I`.
- `Derivation.collinearIdeal`: `2 × 2` Jacobian determinant ideal of two derivations.
- `KaehlerDifferential.IsAlgebraicLeafIdeal`: leaf-scheme Pfaffian equality modulo `I • ⊤`.
- `KaehlerDifferential.idealTangentDerivations`: `A`-submodule of derivations pairing into `I` along `Ω`.
- `KaehlerDifferential.idealAnnihilatorPointDerivations`: `R`-subspace of point derivations at `t` vanishing on `I`.

**Main results**

- `Derivation.mem_tangentIdealSubmodule_span_iff`, `Derivation.inf_le_tangentIdealSubmodule_inf`, `Derivation.inf_le_tangentIdealSubmodule_sup`, `Derivation.inf_le_tangentIdealSubmodule_mul`, `Derivation.le_tangentIdealSubmodule_pow`: ideal-closure laws for `tangentIdealSubmodule`.
- `Derivation.isPClosed_tangentIdealSubmodule`, `Derivation.isInvolutive_tangentIdealSubmodule`: `p`-closedness and Lie involutivity of `tangentIdealSubmodule k I`.
- `Derivation.isSaturatedBy_primeCompl_tangentIdealSubmodule`, `Derivation.not_isSaturated_tangentIdealSubmodule_span_X_zero`: prime-complement saturation and non-saturation witness on `MvPolynomial (Fin 2) k`.
- `Derivation.collinearIdeal_le_ker_iff`, `Derivation.collinearIdeal_le_ker_iff_compPointDerivation`, `Derivation.collinearIdeal_le_ker_iff_exists_smul`: point-collinearity criteria at an `R`-point.
- `Derivation.mvPolynomial_finTwo_collinearIdeal_eq_span`, `Derivation.dvd_det_of_mem_tangentIdealSubmodule_of_smooth`, `Derivation.dvd_det_of_mem_tangentIdealSubmodule_of_isPrime`: plane-curve collinearity divisibility.
- `KaehlerDifferential.span_D_ideal_span_map_mkQ`, `KaehlerDifferential.tangentIdealSubmodule_eq_of_isAlgebraicLeafIdeal`, `KaehlerDifferential.annihilatorDerivations_le_tangentIdealSubmodule`, `KaehlerDifferential.isInvariantIdeal_annihilatorDerivations`: leaf-ideal tangency and invariance.
- `KaehlerDifferential.idealAnnihilatorPointDerivations_eq_annihilatorPointDerivations`: point-tangent characterization on a leaf ideal.
- `KaehlerDifferential.isAlgebraicLeafIdeal_nodalCurve`, `KaehlerDifferential.isPClosed_tangentIdealSubmodule_zmod`: nodal curve and characteristic-`p` polynomial witnesses.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Pfaffian Foliations, Conormal–Derivation Galois Duality, and Point-Tangent Pairing

`PaperLib.AlgebraicGeometry.Foliation.PfaffianFoliation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/PfaffianFoliation.lean) · 65 public theorems · 11 definitions · 881 lines

This module develops the dual Pfaffian theory on Kähler `1`-forms `Ω[A⁄k]` and `k`-derivations `Derivation k A A` over an arbitrary commutative `k`-algebra `A`, building on `PaperLib.AlgebraicGeometry.Foliation.KaehlerExterior`, `PaperLib.AlgebraicGeometry.Foliation.BottConnection`, and `PaperLib.AlgebraicGeometry.Foliation.FrobeniusPfaffian`:

1. **Annihilator derivations and conormal–derivation Galois connection**:
- `KaehlerDifferential.annihilatorDerivations Ω`: the `A`-submodule of `Derivation k A A` annihilating every `1`-form in `Ω : Submodule A Ω[A⁄k]`, automatically saturated over any commutative ring `A` (`KaehlerDifferential.isSaturated_annihilatorDerivations`).
- Antitone Galois connection between `KaehlerDifferential.conormalSubmodule` and `KaehlerDifferential.annihilatorDerivations` (`KaehlerDifferential.le_conormalSubmodule_iff_le_annihilatorDerivations`), together with triple-application absorption identities.
- `KaehlerDifferential.pfaffianSaturation Ω`: the closure operator `conormalSubmodule (annihilatorDerivations Ω)` (`KaehlerDifferential.pfaffianSaturationClosureOperator`), contrasted with the non-saturated rank-one Pfaffian module `Span(X • dY)` on `k[X, Y]`.
2. **Pfaffian Frobenius integrability and algebraic foliations**:
- `KaehlerDifferential.IsIntegrablePfaffian Ω`: Frobenius condition `∀ ω ∈ Ω, extDeriv k A ω ∈ wedgeOneSubmodule Ω`.
- `KaehlerDifferential.isInvolutive_annihilatorDerivations` and `KaehlerDifferential.isAlgebraicFoliation_annihilatorDerivations`: every integrable Pfaffian submodule cuts out an involutive algebraic foliation `annihilatorDerivations Ω`.
3. **Point-tangent evaluation pairing at an `R`-point**:
- `KaehlerDifferential.IsPointDerivation t` and `KaehlerDifferential.pointDerivationSubmodule t`: the `R`-submodule of `R`-linear point derivations `A →ₗ[R] R` at an `R`-algebra morphism `t : A →ₐ[R] R`.
- `KaehlerDifferential.evalAtPoint t : Ω[A⁄R] →ₗ[R] (pointDerivationSubmodule t →ₗ[R] R)`: canonical `R`-bilinear pairing descending across `KaehlerDifferential.kerTotal R A` via the Leibniz kernel relation, together with `KaehlerDifferential.annihilatorPointDerivations`.
4. **Polynomial witnesses**:
- Integrability of the exact hyperbola `1`-form `X₀ dX₁ + X₁ dX₀ = d(X₀ X₁)` on `MvPolynomial (Fin 2) k` versus non-integrability of the contact `1`-form `dX₂ - X₀ dX₁` on `MvPolynomial (Fin 3) ℚ`.

**Main declarations**

- `KaehlerDifferential.annihilatorDerivations`: `A`-submodule of derivations annihilating `Ω`.
- `KaehlerDifferential.le_conormalSubmodule_iff_le_annihilatorDerivations`: conormal–derivation Galois connection.
- `KaehlerDifferential.pfaffianSaturation`, `KaehlerDifferential.pfaffianSaturationClosureOperator`: Pfaffian saturation closure operator.
- `KaehlerDifferential.IsIntegrablePfaffian`: differential-ideal Frobenius integrability of `Ω`.
- `KaehlerDifferential.isInvolutive_annihilatorDerivations`, `KaehlerDifferential.isAlgebraicFoliation_annihilatorDerivations`: involutivity and algebraic foliation structure of `annihilatorDerivations Ω`.
- `KaehlerDifferential.IsPointDerivation`, `KaehlerDifferential.pointDerivationSubmodule`, `KaehlerDifferential.evalAtPoint`, `KaehlerDifferential.annihilatorPointDerivations`: point-tangent spaces at `R`-points and canonical evaluation pairing with `Ω[A⁄R]`.
- `KaehlerDifferential.not_pfaffianSaturation_eq_self_X_smul_D_Y`, `KaehlerDifferential.isAlgebraicFoliation_annihilatorDerivations_hyperbola`, `KaehlerDifferential.not_isIntegrablePfaffian_span_contactForm`: polynomial witnesses.

**Sources**: [Jouanolou 1979](https://doi.org/10.1007/bfb0063393), *Équations de Pfaff algébriques*; [Brunella 2015](https://doi.org/10.1007/978-3-319-14310-1), *Birational Geometry of Foliations*; [Kunz 1986](https://doi.org/10.1007/978-3-663-14074-0), *Kähler Differentials*; [Cerveau & Mattei 1982](https://openalex.org/W588182899), *Formes intégrables holomorphes singulières*


### Finite-Rank `p`-Closed Foliations and General Jacobson Correspondence

`PaperLib.AlgebraicGeometry.Foliation.RankJacobson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/RankJacobson.lean) · 14 public theorems · 4 definitions · 973 lines

This module extends the rank-one Jacobson theory (`PaperLib.AlgebraicGeometry.Foliation.JacobsonDegree`) to arbitrary finite-rank Lie-involutive `p`-closed derivation submodules over fields of prime characteristic `p`:

1. **Involutivity, `p`-closedness, and height-`≤ 1` pure inseparability of annihilators**:
- Every annihilator submodule `Derivation.annihilatorSubmodule k S` of a subset `S ⊆ K` is automatically Lie-involutive (`Derivation.isInvolutive_annihilatorSubmodule`) and `p`-closed in exponential characteristic `p` (`Derivation.isPClosed_annihilatorSubmodule`).
- For any subset `S ⊆ Derivation k K K` in prime exponential characteristic `p`, every `p`-th power lies in `invariantSubfield k S` (`Derivation.pow_expChar_mem_invariantSubfield`), so `K / invariantSubfield k S` has height `≤ 1` and is purely inseparable (`Derivation.isPurelyInseparable_invariantSubfield`).
2. **General finite-rank Jacobson degree and recovery theorem**:
- For any finite-dimensional Lie-involutive `p`-closed `K`-subspace `F ≤ Derivation k K K` in prime characteristic `p` with invariant subfield `L = invariantSubfield k F`: `FiniteDimensional L K` (`Derivation.jacobson_finiteDimensional_of_isInvolutive`), exact degree `Module.finrank L K = p ^ Module.finrank K F` (`Derivation.jacobson_finrank_eq_of_isInvolutive`), and full annihilator recovery `F = annihilatorSubmodule k (L : Set K)` (`Derivation.jacobson_eq_annihilator_of_isInvolutive`).
- Conversely, for any finite-dimensional intermediate field `L : IntermediateField k K` of height `≤ 1` (`∀ x : K, x ^ p ∈ L`), `annihilatorSubmodule k (L : Set K)` is finite-dimensional over `K` (`Derivation.finiteDimensional_annihilatorSubmodule`), satisfies `invariantSubfield k (annihilatorSubmodule k (L : Set K) : Set _) = L.toSubfield` (`Derivation.invariantSubfield_annihilatorSubmodule_eq`), and has `Module.finrank L K = p ^ Module.finrank K (annihilatorSubmodule k (L : Set K))` (`Derivation.finrank_eq_prime_pow_annihilatorSubmodule`).
3. **`[Nontrivial]` rank-two witness**:
- Over fraction fields of `MvPolynomial (Fin 2) (ZMod p)` and `MvPolynomial (Fin 3) (ZMod p)` (`p` prime), the partial-derivative foliations are rank-two Lie-involutive `p`-closed foliations whose invariant extensions have exact degree `p ^ 2` (with the `Fin 3` witness additionally proper: `F ≠ ⊥` and `F ≠ ⊤`).

**Main declarations**

- `Derivation.isInvolutive_annihilatorSubmodule`: Lie involutivity of `annihilatorSubmodule k S`.
- `Derivation.isPClosed_annihilatorSubmodule`: `p`-closedness of `annihilatorSubmodule k S`.
- `Derivation.pow_expChar_mem_invariantSubfield`: `p`-th powers lie in `invariantSubfield k S` in exponential characteristic `p > 1`.
- `Derivation.isPurelyInseparable_invariantSubfield`: `IsPurelyInseparable (invariantSubfield k S) K` in prime exponential characteristic `p`.
- `Derivation.jacobson_finiteDimensional_of_isInvolutive`: finite-dimensionality of `K / K^F` for finite-rank involutive `p`-closed foliations.
- `Derivation.jacobson_finrank_eq_of_isInvolutive`: `Module.finrank K^F K = p ^ Module.finrank K F`.
- `Derivation.jacobson_eq_annihilator_of_isInvolutive`: `F = annihilatorSubmodule k (K^F : Set K)`.
- `Derivation.finiteDimensional_annihilatorSubmodule`: finite-dimensionality of `annihilatorSubmodule k (L : Set K)` for finite extensions `L / k` inside `K`.
- `Derivation.invariantSubfield_annihilatorSubmodule_eq`: recovery of a finite height-`≤ 1` intermediate field `L` as `invariantSubfield k (annihilatorSubmodule k (L : Set K))`.
- `Derivation.finrank_eq_prime_pow_annihilatorSubmodule`: converse degree formula `Module.finrank L K = p ^ Module.finrank K (annihilatorSubmodule k (L : Set K))`.
- `Derivation.pderivFraction`, `Derivation.finrank_invariantSubfield_pderivSpan_finTwo`, `Derivation.pderivSpan_finThree_witness`: `[Nontrivial]` rank-two partial-derivative witnesses on fraction fields of `MvPolynomial (Fin 2) (ZMod p)` and `MvPolynomial (Fin 3) (ZMod p)`.

**Sources**: [Jacobson 1964](https://doi.org/10.1007/978-1-4612-9872-4), *Lectures in Abstract Algebra, Volume III: Theory of Fields and Galois Theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Jacobson 1944](https://doi.org/10.2307/2371772), *Galois Theory of Purely Inseparable Fields of Exponent One*; [Jacobson 1937](https://doi.org/10.1090/s0002-9947-1937-1501922-7), *Abstract derivation and Lie algebras*; [Rudakov & Shafarevich 1976](https://doi.org/10.1070/im1976v010n06abeh001833), *Inseparable morphisms of algebraic surfaces*


### Rank-One Scheme Foliations, Canonical Cocycle Line Bundles, and the Euler Foliation

`PaperLib.AlgebraicGeometry.Foliation.SchemeCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/SchemeCocycle.lean) · 53 public theorems · 15 definitions · 980 lines

For an arbitrary morphism of schemes `f : X ⟶ S`, this module equips the relative tangent derivations `f.Derivation (SheafOfModules.unit X.ringCatSheaf)` (`Scheme.Hom.TangentDerivation f`) with their sectionwise commutator Lie bracket and `LieRing` structure, develops rank-one scheme foliations relative to indexed open families `U : ι → X.Opens` glued by inverse multiplicative Čech `1`-cocycles of `𝒪_X^×`, defines their canonical invertible sheaf `K_ℱ`, canonical Picard class `[K_ℱ] ∈ LineBundleClass X`, and residue-field singular locus `Sing(ℱ) ⊆ X`, and establishes chart independence and the affine-chart criterion for `Sing(ℱ)`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.TangentDerivation`, `AlgebraicGeometry.Scheme.Hom.Derivation.unitD`, `AlgebraicGeometry.Scheme.Hom.Derivation.instAddCommGroupUnit`, `AlgebraicGeometry.Scheme.Hom.Derivation.instBracketUnit`, `AlgebraicGeometry.Scheme.Hom.Derivation.lie_d`, `AlgebraicGeometry.Scheme.Hom.Derivation.lie_unitD`, and `AlgebraicGeometry.Scheme.Hom.Derivation.instLieRingUnit`: commutator bracket and Lie ring structure on `f.Derivation (SheafOfModules.unit X.ringCatSheaf)`.
- `AlgebraicGeometry.Scheme.Opens.sectionIso`, `AlgebraicGeometry.Scheme.Hom.Derivation.evalOpen`, and `AlgebraicGeometry.Scheme.Hom.Derivation.restrictOpen`: canonical open-immersion section identification `Γ(X, W) ≅ Γ(V, V.ι ⁻¹ᵁ W)` for `W ≤ V`, local section evaluation of open-chart tangent derivations, and restriction of global tangent derivations to open subschemes.
- `AlgebraicGeometry.RankOneSchemeFoliation`, `AlgebraicGeometry.RankOneSchemeFoliation.canonicalSheaf`, `AlgebraicGeometry.RankOneSchemeFoliation.canonicalClass`, and `AlgebraicGeometry.RankOneSchemeFoliation.singularLocus`: rank-one scheme foliations, glued canonical line bundle, canonical Picard class, and singular locus.
- `AlgebraicGeometry.RankOneSchemeFoliation.map_evalOpen_global_eq`, `AlgebraicGeometry.RankOneSchemeFoliation.mem_singularLocus_iff_of_mem`, and `AlgebraicGeometry.RankOneSchemeFoliation.mem_singularLocus_iff_of_isAffineOpen`: global-section overlap identity, chart independence, and affine-chart criterion for `Sing(ℱ)`.
- `AlgebraicGeometry.RankOneSchemeFoliation.ofGlobalDerivation`, `AlgebraicGeometry.RankOneSchemeFoliation.canonicalClass_ofGlobalDerivation`, `AlgebraicGeometry.Scheme.Hom.Derivation.ofSpecDerivation`, `AlgebraicGeometry.eulerGlobalDerivation`, `AlgebraicGeometry.eulerFoliation`, `AlgebraicGeometry.affineLineOrigin`, `AlgebraicGeometry.affineLineUnit`, `AlgebraicGeometry.affineLineOrigin_mem_singularLocus_eulerFoliation`, and `AlgebraicGeometry.affineLineUnit_notMem_singularLocus_eulerFoliation`: global-derivation foliations, triviality of their canonical Picard class, affine derivation lifts, and singular-locus classification for the Euler foliation on `𝔸¹_K`.

**Sources**: [Brunella 2015](https://doi.org/10.1007/978-3-319-14310-1), *Birational Geometry of Foliations*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Jouanolou 1979](https://doi.org/10.1007/bfb0063393), *Équations de Pfaff algébriques*; [Baum & Bott 1972](https://doi.org/10.4310/jdg/1214431158), *Singularities of holomorphic foliations*


### Seidenberg Resolution of Surface Foliation Singularities

`PaperLib.AlgebraicGeometry.Foliation.SeidenbergResolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/SeidenbergResolution.lean) · 40 public theorems · 5 definitions · 737 lines

At a singular point of an algebraic surface foliation over a field of characteristic zero whose linearization has a nonzero eigenvalue pair $p = (\lambda_1, \lambda_2) \ne (0, 0)$ (excluding nilpotent or zero linear parts), failure of reducedness (neither nondegenerate nor a saddle-node) forces $p$ to have a positive rational ratio and hence to take the coprime positive-integer form $p = (a \mu, b \mu)$ with $a, b \ge 1$, $\gcd(a, b) = 1$, and $\mu \in k^\times$. Each affine point blowup performs a Euclidean subtraction step on the positive integer weights $(a, b)$ while producing a reduced singularity on the complementary branch. This module formalizes single-branch Seidenberg orbits, global multiset blowup transitions, Euclidean resonance reduction, and finite-step resolution to reduced singularities both along chosen orbits and across arbitrary finite multisets of nonzero eigenvalue pairs avoiding $(0, 0)$.

**Main declarations**

- `AlgebraicGeometry.BlowupBranch`, `AlgebraicGeometry.BlowupBranch.compl`, `AlgebraicGeometry.blowupEigenpairBranch`, `AlgebraicGeometry.blowupEigenpairBranch_def`: two-valued point-blowup branch selector, complementary branch involution, and branch-indexed eigenvalue transformation.
- `AlgebraicGeometry.seidenbergOrbit`: single-branch Seidenberg blowup orbit stabilizing once a reduced eigenvalue pair is reached.
- `AlgebraicGeometry.SeidenbergMultisetStep`, `AlgebraicGeometry.seidenbergMultisetStep_def`: one-step multiset blowup relation replacing a non-reduced pair $p$ by both infinitely near branches $p^{(1)}$ and $p^{(2)}$.
- `AlgebraicGeometry.exists_coprime_pos_mul_of_not_isReducedEigenpair`: coprime positive-integer resonance factorization $p = (a \mu, b \mu)$ of non-reduced nonzero pairs over fields of characteristic zero.
- `AlgebraicGeometry.isNondegenerateEigenpair_blowupEigenpair₂_of_lt`, `AlgebraicGeometry.blowupEigenpair₁_natCast_mul_of_lt`, `AlgebraicGeometry.isNondegenerateEigenpair_blowupEigenpair₁_of_lt`, `AlgebraicGeometry.blowupEigenpair₂_natCast_mul_of_lt`, `AlgebraicGeometry.isSaddleNodeEigenpair_blowupEigenpair₁_self`, `AlgebraicGeometry.isSaddleNodeEigenpair_blowupEigenpair₂_self`: the three Euclidean subtraction and equal-weight saddle-node cases of a point blowup.
- `AlgebraicGeometry.exists_seidenbergOrbit_eventually_isReducedEigenpair`: finite-step stabilization of a single-branch Seidenberg orbit with reduced complementary branches.
- `AlgebraicGeometry.exists_reflTransGen_seidenbergMultisetStep_isReducedEigenpair`: finite-step global multiset Seidenberg resolution for every finite multiset avoiding $(0, 0)$, illustrated on the two-step resolution of $\{(2, 1)\}$ over $\mathbb{Q}$.

**Sources**: [Brunella 2015](https://doi.org/10.1007/978-3-319-14310-1), *Birational Geometry of Foliations*; [Jouanolou 1979](https://doi.org/10.1007/bfb0063393), *Équations de Pfaff algébriques*; [Seidenberg 1968](https://doi.org/10.2307/2373435), *Reduction of Singularities of the Differential Equation A dy = B dx*; [Camacho & Sad 1982](https://doi.org/10.2307/2007013), *Invariant Varieties Through Singularities of Holomorphic Vector Fields*


### Surface Foliation Singularity Indices and Point-Blowup Transformation Laws

`PaperLib.AlgebraicGeometry.Foliation.SingularityIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Foliation/SingularityIndex.lean) · 70 public theorems · 15 definitions · 659 lines

At an isolated singular point of an algebraic surface foliation, blowing up the origin of $\mathbb{A}^2_k$ in its two standard affine charts $(X_0, X_1) = (u_0, u_0 u_1)$ and $(X_0, X_1) = (v_0 v_1, v_1)$ transforms a diagonal linear derivation $\lambda_1 X_0 \partial_{X_0} + \lambda_2 X_1 \partial_{X_1}$ into infinitely near derivations with eigenvalue pairs $(\lambda_1, \lambda_2 - \lambda_1)$ and $(\lambda_1 - \lambda_2, \lambda_2)$. This module constructs the two affine point-blowup chart homomorphisms, diagonal plane derivations, reduced (nondegenerate and saddle-node) eigenvalue predicates over $\mathbb{Q}$-algebras, and the Camacho--Sad, Baum--Bott, and Brunella local indices, establishing chart derivation compatibility, similarity invariance, reciprocity, and point-blowup transformation laws.

**Main declarations**

- `AlgebraicGeometry.blowupChart₁`, `AlgebraicGeometry.blowupChart₁_def`, `AlgebraicGeometry.blowupChart₂`, `AlgebraicGeometry.blowupChart₂_def`: first and second affine point-blowup chart $k$-algebra homomorphisms on `MvPolynomial (Fin 2) k`.
- `AlgebraicGeometry.diagonalPlaneDerivation`, `AlgebraicGeometry.diagonalPlaneDerivation_def`, `AlgebraicGeometry.blowupEigenpair₁`, `AlgebraicGeometry.blowupEigenpair₁_def`, `AlgebraicGeometry.blowupEigenpair₂`, `AlgebraicGeometry.blowupEigenpair₂_def`: diagonal linear derivation $\lambda_1 X_0 \partial_{X_0} + \lambda_2 X_1 \partial_{X_1}$ and its two point-blowup eigenvalue branches.
- `AlgebraicGeometry.diagonalPlaneDerivation_blowupChart₁_apply`, `AlgebraicGeometry.diagonalPlaneDerivation_blowupChart₂_apply`, `AlgebraicGeometry.diagonalPlaneDerivation_comp_blowupChart₁`, `AlgebraicGeometry.diagonalPlaneDerivation_comp_blowupChart₂`: compatibility of diagonal derivations across both affine point-blowup charts.
- `AlgebraicGeometry.HasPosRatRatio`, `AlgebraicGeometry.IsNondegenerateEigenpair`, `AlgebraicGeometry.IsSaddleNodeEigenpair`, `AlgebraicGeometry.IsReducedEigenpair`: positive rational resonance and reduced eigenvalue pair predicates over $\mathbb{Q}$-algebras.
- `AlgebraicGeometry.camachoSad₁`, `AlgebraicGeometry.camachoSad₁_def`, `AlgebraicGeometry.camachoSad₂`, `AlgebraicGeometry.camachoSad₂_def`, `AlgebraicGeometry.baumBottEigenpair`, `AlgebraicGeometry.baumBottEigenpair_def`, `AlgebraicGeometry.baumBottMatrix`, `AlgebraicGeometry.baumBottMatrix_def`, `AlgebraicGeometry.brunellaLocal`, `AlgebraicGeometry.brunellaLocal_def`, `AlgebraicGeometry.brunellaBlowup`, `AlgebraicGeometry.brunellaBlowup_def`: Camacho--Sad, Baum--Bott, and Brunella local singularity indices and their similarity and blowup laws.

**Sources**: [Brunella 2015](https://doi.org/10.1007/978-3-319-14310-1), *Birational Geometry of Foliations*; [Jouanolou 1979](https://doi.org/10.1007/bfb0063393), *Équations de Pfaff algébriques*; [Baum & Bott 1972](https://doi.org/10.4310/jdg/1214431158), *Singularities of holomorphic foliations*; [Camacho & Sad 1982](https://doi.org/10.2307/2007013), *Invariant Varieties Through Singularities of Holomorphic Vector Fields*; [Seidenberg 1968](https://doi.org/10.2307/2373435), *Reduction of Singularities of the Differential Equation A dy = B dx*


