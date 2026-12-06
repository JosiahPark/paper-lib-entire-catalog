# Picard Functor

Area `PaperLib.AlgebraicGeometry.PicardFunctor` of DeepMind's PaperLib: 3 modules, 170 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EllipticJacobian` | 60 | Field-Point Evaluation of $\mathrm{Pic}^0$ and Elliptic Curve Self-Duality |
| `Poincare` | 45 | Universal Rigidified Poincaré Bundles and Group-Scheme Structure |
| `Splitting` | 65 | Section Splitting, Change of Rigidification, and Functoriality of Relative Picard |

### Field-Point Evaluation of $\mathrm{Pic}^0$ and Elliptic Curve Self-Duality

`PaperLib.AlgebraicGeometry.PicardFunctor.EllipticJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PicardFunctor/EllipticJacobian.lean) · 60 public theorems · 16 definitions · 986 lines

Over a base field $K$, the degree-zero relative Picard functor $\mathrm{Pic}^0_{X/K}$ of a smooth proper geometrically connected curve $f \colon X \to \mathrm{Spec}\,K$ evaluates at field extensions $L / K$ to the classical degree-zero Picard group $\mathrm{Pic}^0(X_L)$ of the base-changed curve $X_L = \mathrm{Spec}\,L \times_{\mathrm{Spec}\,K} X$. When $X = E$ is the projective Weierstrass model of an elliptic curve $W$ over $K$, the Mordell–Weil group $W_L(L)$ identifies canonically as an abelian group with $\mathrm{Pic}^0_{E/K}(\mathrm{Spec}\,L)$, the pointed Abel–Jacobi map separates $L$-rational points for every field extension $L / K$, and the congruent-number curve $y^2 = x^3 - x$ over $\mathbb{Q}$ exhibits three distinct non-identity rational two-torsion classes in $\mathrm{Pic}^0_{E_0/\mathbb{Q}}(\mathrm{Spec}\,\mathbb{Q})$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.LineBundleClass.picZeroOfHom`: the degree-zero Picard subgroup $\mathrm{Pic}^0(X)$ of a smooth proper geometrically connected curve $f \colon X \to \mathrm{Spec}\,K$.
- `TauCeti.AlgebraicGeometry.pullback_snd_mem_relativePicardDegreeZeroSubfunctor_iff`, `TauCeti.AlgebraicGeometry.pullback_snd_mem_relativePicardDegreeZeroSubgroup_iff`: pullback along $\mathrm{Spec}\,K \times_{\mathrm{Spec}\,K} X \to X$ lands in $\mathrm{Pic}^0_{X/K}(\mathrm{Spec}\,K)$ if and only if $\deg_K = 0$.
- `TauCeti.AlgebraicGeometry.relativePicardDegreeZeroSpecAddEquiv`, `TauCeti.AlgebraicGeometry.relativePicardDegreeZeroExtensionAddEquiv`: canonical abelian-group isomorphisms $\mathrm{Pic}^0_{X/K}(\mathrm{Spec}\,K) \simeq \mathrm{Pic}^0(X)$ and $\mathrm{Pic}^0_{X/K}(\mathrm{Spec}\,L) \simeq \mathrm{Pic}^0(X_L)$ for field extensions $L / K$.
- `TauCeti.AlgebraicGeometry.abelJacobiMapToPicZero_app_injective_of_genus_pos`: point separation for the degree-zero Abel–Jacobi map on field extensions of positive-genus curves.
- `WeierstrassCurve.genus_projModel`, `WeierstrassCurve.pointAddEquivRelativePicardDegreeZero`, `WeierstrassCurve.pointExtensionAddEquivRelativePicardDegreeZero`, `WeierstrassCurve.projModelPointsMulEquivRelativePicardDegreeZero`: genus $1$ of the projective model $E$ of an elliptic curve $W$ over $K$ and self-duality group isomorphisms $W_L(L) \simeq \mathrm{Pic}^0_{E/K}(\mathrm{Spec}\,L)$ and $\mathrm{Hom}_K(\mathrm{Spec}\,K, E) \simeq \mathrm{Pic}^0_{E/K}(\mathrm{Spec}\,K)$.
- `WeierstrassCurve.abelJacobiMap_projModelOver_app_injective`, `WeierstrassCurve.abelJacobiMapToPicZero_projModelOver_app_injective`: injectivity of the pointed Abel–Jacobi map of an elliptic curve on every field extension $L / K$.
- `WeierstrassCurve.congruentEllipticCurveRat`, `WeierstrassCurve.congruentPicZeroClassZero`, `WeierstrassCurve.congruentPicZeroClassOne`, `WeierstrassCurve.congruentPicZeroClassNegOne`, `WeierstrassCurve.instNontrivialCongruentRelativePicardDegreeZero`, `WeierstrassCurve.exists_three_two_torsion_congruentEllipticCurveRat`: arithmetic witness $W_0 \colon y^2 = x^3 - x$ over $\mathbb{Q}$ ($\Delta = 64$) exhibiting nontriviality and three distinct non-identity two-torsion classes in $\mathrm{Pic}^0_{E_0/\mathbb{Q}}(\mathrm{Spec}\,\mathbb{Q})$.

**Literature-linked results**

- *theorem, exact match* — Identification Pic^0_{X/K}(Spec L) ≅ Pic^0(X_L), injectivity of pointed Abel-Jacobi for genus >= 1, group isomorphism W(L) ≅ Pic^0_{E/K}(Spec L), and 2-torsion witnesses on y^2 = x^3 - x. (63 declarations; Silverman 2009; Bosch, Lütkebohmert & Raynaud 1990; Fantechi, Göttsche, Illusie et al. 2006)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*


### Universal Rigidified Poincaré Bundles and Group-Scheme Structure

`PaperLib.AlgebraicGeometry.PicardFunctor.Poincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PicardFunctor/Poincare.lean) · 45 public theorems · 14 definitions · 953 lines

When a contravariant commutative-group presheaf `F : Cᵒᵖ ⥤ CommGrpCat` on a braided cartesian monoidal category `C` has underlying set presheaf represented by an object `P : C` via `e : (F ⋙ forget CommGrpCat).RepresentableBy P`, Mathlib's `CommGrpObj.ofRepresentableBy` promotes `P` to a commutative group object of `C` whose unit `η[P]`, multiplication `μ[P]`, and inversion `ι[P]` correspond under `e.homEquiv` to `1`, the product of the two projection pullbacks of the universal element `e.homEquiv (𝟙 P)`, and the inverse of `e.homEquiv (𝟙 P)`. Moreover, the Yoneda comparison isomorphism `e.uniqueUpToIso e' : P ≅ P'` between any two representing objects is the unique morphism pulling back the universal element of `e'` to that of `e`, and it is an isomorphism of commutative group objects.

**Main declarations**

- `CategoryTheory.homEquiv_unit_ofRepresentableBy`, `CategoryTheory.homEquiv_mul_ofRepresentableBy`, `CategoryTheory.homEquiv_inv_ofRepresentableBy`, `CategoryTheory.homMulEquivOfRepresentableBy`, `CategoryTheory.isMonHom_uniqueUpToIso_ofRepresentableBy`, `CategoryTheory.yonedaCommGrpObj`.
- `TauCeti.AlgebraicGeometry.universalPoincareClass`, `TauCeti.AlgebraicGeometry.universalPoincareBundle`, `TauCeti.AlgebraicGeometry.universalDegreeZeroPoincareSection`, `TauCeti.AlgebraicGeometry.universalDegreeZeroPoincareClass`, `TauCeti.AlgebraicGeometry.universalDegreeZeroPoincareBundle`.
- `TauCeti.AlgebraicGeometry.homEquiv_eq_pullback_universalPoincareClass`, `TauCeti.AlgebraicGeometry.existsUnique_pullback_universalPoincareClass`, `TauCeti.AlgebraicGeometry.pullback_unit_universalPoincareClass`, `TauCeti.AlgebraicGeometry.pullback_mul_universalPoincareClass`, `TauCeti.AlgebraicGeometry.pullback_inv_universalPoincareClass`.
- `TauCeti.AlgebraicGeometry.existsUnique_classifying_rigidifiedIso`, `TauCeti.AlgebraicGeometry.existsUnique_rigidifiedIso_universalPoincareBundle`, `TauCeti.AlgebraicGeometry.existsUnique_rigidifiedIso_universalPoincareBundle_of_flat`, `TauCeti.AlgebraicGeometry.existsUnique_rigidifiedIso_universalPoincareBundle_of_universallyClosed`.
- `TauCeti.AlgebraicGeometry.existsUnique_pullback_universalPoincareClass_eq`, `TauCeti.AlgebraicGeometry.isMonHom_uniqueUpToIso_rigidifiedPicardFunctor`, `TauCeti.AlgebraicGeometry.pullback_universalPoincareClass_baseChange`, `TauCeti.AlgebraicGeometry.universalPoincareClass_baseChange`.
- `TauCeti.AlgebraicGeometry.rigidifiedPicardFunctorIdRepresentableByUnit`, `TauCeti.AlgebraicGeometry.multiplicativeCommGrpPresheaf`, `TauCeti.AlgebraicGeometry.instNontrivialMultiplicativeCommGrpPresheafRat`.

**Literature-linked results**

- *theorem, exact match* — Unique pullback classification by universalPoincareClass, group-law pullback identities for unit/multiplication/inversion, uniqueness up to group-object isomorphism, and bundle-level rigidity. (47 declarations; Bosch, Lütkebohmert & Raynaud 1990; Fantechi, Göttsche, Illusie et al. 2006)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Lange & Birkenhake 1992](https://doi.org/10.1007/978-3-662-02788-2), *Complex Abelian Varieties*


### Section Splitting, Change of Rigidification, and Functoriality of Relative Picard

`PaperLib.AlgebraicGeometry.PicardFunctor.Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PicardFunctor/Splitting.lean) · 65 public theorems · 14 definitions · 970 lines

For `f : X ⟶ S` and `T : Over S` with `X_T = T ×_S X`, the relative Picard presheaf sends `T` to `Pic(X_T) / p_T^* Pic(T)`. This file establishes:

1. **Contravariant functoriality (`def:ag-pf-relative-map`(a), `thm:ag-pf-change-section`(c))**: an `S`-morphism `h : X' ⟶ X` (`h ≫ f = f'`) induces `baseChangeHom` and pullbacks `relativePicardPresheafMap`, `relativePicardAddPresheafMap`, `relativePicardFppfSheafMap`, and `rigidifiedPicardFunctorMap`, with `relativePicardPresheaf f` trivial when `[IsIso f]`.
2. **Section splitting (`def:ag-pf-relative-map`(b), `prop:ag-pf-section-splitting`)**: a section `x₀ : S ⟶ X` splits `p_T^*`, normalizes classes into `ker(x_{0,T}^*)` (`sectionNormalizeHom`), identifies `ker(x_{0,T}^*) ≃* Pic_{X/S}(T)` (`sectionKerMulEquivRelativePicard`), and gives a natural decomposition `Pic(X_T) ≃* Pic(T) × Pic_{X/S}(T)` (`picardBaseChangeSplitMulEquiv`).
3. **Change of section and local-ring points (`thm:ag-pf-change-section`(a,b,d))**: two sections `x₀, x₁` of `f` are related by a unique comparison-compatible natural isomorphism `changeSectionIso` twisting `[L]` by `p_T^*([x_{1,T}^* L]⁻¹)` and satisfying the cocycle laws; over local rings and fields `p_T^* Pic(T)` vanishes (`relativePicardLocalRingMulEquiv`, `relativePicardSpecFieldMulEquiv`), yielding a nontrivial witness on `ℙ¹_ℚ`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.baseChangeHom`, `TauCeti.AlgebraicGeometry.relativePicardPresheafMap`, `TauCeti.AlgebraicGeometry.relativePicardAddPresheafMap`, `TauCeti.AlgebraicGeometry.relativePicardFppfSheafMap`, `TauCeti.AlgebraicGeometry.rigidifiedPicardFunctorMap`: contravariant functoriality in `S`-morphisms.
- `TauCeti.AlgebraicGeometry.sectionNormalizeHom`, `TauCeti.AlgebraicGeometry.sectionKerMulEquivRelativePicard`, `TauCeti.AlgebraicGeometry.picardBaseChangeSplitMulEquiv`: section normalization and natural split decomposition of `Pic(X_T)`.
- `TauCeti.AlgebraicGeometry.changeSectionIso`, `TauCeti.AlgebraicGeometry.toLineBundleClass_changeSectionIso_hom_app_apply`: unique change-of-section isomorphism, twist formula, and cocycle laws.
- `TauCeti.AlgebraicGeometry.relativePicardLocalRingMulEquiv`, `TauCeti.AlgebraicGeometry.relativePicardSpecFieldMulEquiv`, `TauCeti.AlgebraicGeometry.subsingleton_relativePicardPresheaf_obj_of_isIso`: local-ring/field evaluations and isomorphism triviality.

**Literature-linked results**

- *theorem, exact match* — Injectivity of base-change pullback along a section, natural splitting of Pic(T ×_S X), cocycle identities for change of rigidification section, and local-ring/field evaluations. (67 declarations; Bosch, Lütkebohmert & Raynaud 1990; Fantechi, Göttsche, Illusie et al. 2006)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Mumford 1966](https://doi.org/10.1515/9781400882069), *Lectures on Curves on an Algebraic Surface*


