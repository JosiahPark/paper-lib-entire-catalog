# Degenerations Unobstructed Fano

Area `PaperLib.AlgebraicGeometry.DegenerationsUnobstructedFano` of DeepMind's PaperLib: 7 modules, 359 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConicSmoothing` | 94 | Toric Binomial Degeneration and Unobstructed Smoothing of the Plane Fano Conic |
| `ReesDegeneration` | 54 | Flat Local Degenerations and Weight-Rees Affine Families |
| `ReflexiveMinkowski/Basic` | 55 | Algebraic Polar Duality, Reflexive Lattice Polytopes, and Lattice Minkowski Sums |
| `SmoothFano` | 66 | Canonical and Anticanonical Polarizations, Fano Index, and Smooth Fano Curves |
| `UnobstructedFunctor/Basic` | 44 | Unobstructed Deformation Functors, Linear Obstruction Theories, and Formal Rigidity |
| `UnobstructedFunctor/ObstructedGerms` | 35 | Obstructed Truncated and Coordinate-Axes Cross-Germ Functors |
| `UnobstructedFunctor/PolyProRep` | 11 | Polynomial Pro-Representable Deformation Functors |

### Toric Binomial Degeneration and Unobstructed Smoothing of the Plane Fano Conic

`PaperLib.AlgebraicGeometry.DegenerationsUnobstructedFano.ConicSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DegenerationsUnobstructedFano/ConicSmoothing.lean) · 94 public theorems · 20 definitions · 1,169 lines

Formalizes under standard Lean axioms the plane conic toric degeneration $Q_{\mathrm{conic}} = X_0 X_1 - t X_2^2$, its $(1, 0, 0)$ weight-initial Rees realization, the isomorphism $C_u \cong \mathbb{P}^1_R$ over $\mathrm{Spec}(R)$ for $u \in R^\times$ (yielding smooth index-$2$ Fano polarization over fields), the reducible nodal special fiber at $t = 0$ with $2$-dimensional Zariski cotangent space, affine chart flatness, punctured Laurent smoothness, and rank-$1$ Tjurina module of the node.

**Main declarations**

- `MvPolynomial.conicDegenerationForm`, `MvPolynomial.conicFiberForm`, `MvPolynomial.polyEquivMvPoly`, `AlgebraicGeometry.projectivePlaneConic`, `AlgebraicGeometry.projectivePlaneConicChartEquiv`: $Q_{\mathrm{conic}}$, $Q_a$, $C_a$, and $D_+(X_2)$ chart identification with $\mathrm{NodeAlgebra}$.
- `MvPolynomial.conicToricWeight`, `Ideal.weightReesIdeal_span_singleton`, `Ideal.weightReesIdeal_span_conicFiberForm_one`, `Ideal.weightInitialIdeal_span_conicFiberForm_one`: $(1, 0, 0)$ weight-Rees realization.
- `AlgebraicGeometry.Proj.isoOfGradedAlgEquiv`, `AlgebraicGeometry.conicQuotientVeroneseAlgEquiv`, `AlgebraicGeometry.conicIsoProjectiveLine`: Veronese isomorphism $C_u \cong \mathbb{P}^1_R$.
- `NodeAlgebra.residueFieldLocalizationJacobianZeroAlgEquiv`, `NodeAlgebra.finrank_cotangentSpace_localization_jacobianIdeal_zero`, `NodeAlgebra.not_isRegularLocalRing_localization_jacobianIdeal_zero`: nodal singularity.
- `NodeAlgebra.totalSpaceAlgEquiv`, `NodeAlgebra.puncturedFamilyLaurentEquiv`, `MvPolynomial.tjurinaNodeAlgEquiv`, `MvPolynomial.finrank_tjurinaNode`: smoothing & Tjurina rank.

**Literature-linked results**

- *theorem, close match* — Proves Tjurina number τ = 1 for the planar node X_0 X_1 = 0 and establishes unobstructed flat toric smoothing of the nodal special fiber to smooth index-2 Fano conics. (3 declarations; Hartshorne 2009; Hartshorne 1977; Anderson 2012)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Gross 2005](https://doi.org/10.1007/s00208-005-0686-7), *Toric degenerations and Batyrev-Borisov duality*; [Anderson 2012](https://doi.org/10.1007/s00208-012-0880-3), *Okounkov bodies and toric degenerations*


### Flat Local Degenerations and Weight-Rees Affine Families

`PaperLib.AlgebraicGeometry.DegenerationsUnobstructedFano.ReesDegeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DegenerationsUnobstructedFano/ReesDegeneration.lean) · 54 public theorems · 13 definitions · 871 lines

This module formalizes flat local degenerations over local commutative rings and discrete valuation rings, together with the weight-Rees affine degeneration of an ideal `I ⊆ R[X_i]_{i ∈ σ}` to its top weight-initial ideal `I.weightInitialIdeal w` over `Spec R[t]`:

1. **Flat local degenerations and fiber disjointness**: building on `TauCeti.specialFiber` and `TauCeti.genericFiber`, base change preserves flatness of `(specialFiber R π).hom` and `(genericFiber R K π).hom`, and over any local domain with `maximalIdeal R ≠ ⊥` (in particular any discrete valuation ring) the images of `genericFiberι R K π` and `specialFiberι R π` in the total space are disjoint.
2. **Diamond-free polynomial evaluation algebras**: `Polynomial.PolyEval R c` equips `R` with the `R[X]`-algebra structure induced by `Polynomial.evalRingHom c` (`X ↦ c`) without creating global `Algebra R[X] R` diamonds when `R` is itself a polynomial ring.
3. **Weight-Rees degeneration algebra and affine family**: `Ideal.WeightReesAlg I w` equips the quotient `(MvPolynomial σ R)[X] ⧸ I.weightReesIdeal w` with its canonical `R`- and `R[X]`-algebra structures (`IsScalarTower R R[X] (I.WeightReesAlg w)`), `t`-regularity, `k[X]`-flatness over any field `k`, canonical `R`-algebra fiber equivalences `weightReesSpecialFiberAlgEquiv` (`t = 0`) and `weightReesGeneralFiberAlgEquiv` (`t = 1`), and Cartesian pullback squares `isPullback_weightReesSpecialFiber` and `isPullback_weightReesGeneralFiber` for `AlgebraicGeometry.weightReesFamily I w`.

**Main declarations**

- `TauCeti.instFlatSpecialFiberHom`, `TauCeti.instFlatGenericFiberHom`: flatness permanence for the special fiber and scalar-extended fiber of a flat morphism over `Spec R`.
- `TauCeti.disjoint_range_genericFiberι_specialFiberι_of_maximalIdeal_ne_bot`, `TauCeti.disjoint_range_genericFiberι_specialFiberι`: set-theoretic disjointness of generic and special fiber images over local domains with `maximalIdeal R ≠ ⊥` and over discrete valuation rings, with `[Nontrivial]` witnesses `dvr_powerSeries_rat_fibers_nonempty_and_disjoint` and `not_disjoint_range_genericFiberι_specialFiberι_poly_rat`.
- `Polynomial.PolyEval`, `Polynomial.PolyEval.ringEquiv`, `Polynomial.PolyEval.algEquiv`: wrapper equipping `R` with the `R[X]`-algebra structure `X ↦ c`.
- `Ideal.WeightReesAlg`, `Ideal.toWeightReesAlg`: the weight-Rees degeneration `R[X]`-algebra `(MvPolynomial σ R)[X] ⧸ I.weightReesIdeal w` and its quotient `R[X]`-algebra homomorphism.
- `Ideal.smul_X_injective_weightReesAlg`, `Ideal.mul_X_injective_weightReesAlg`, `Ideal.instFlatWeightReesAlg`: `t`-regularity over any commutative ring and `k[X]`-flatness over any field `k`, with `[Nontrivial]` witnesses `nontrivial_weightReesAlg_bot_rat` and `not_flat_weightReesAlg_const_two_int`.
- `Ideal.weightReesFiberHom`, `Ideal.weightReesSpecialFiberHom`, `Ideal.weightReesGeneralFiberHom`, `Ideal.weightReesFiberAlgEquiv`, `Ideal.weightReesSpecialFiberAlgEquiv`, `Ideal.weightReesGeneralFiberAlgEquiv`: evaluation homomorphisms and canonical `R`-algebra fiber isomorphisms at `t = c`, `t = 0` (`MvPolynomial σ R ⧸ I.weightInitialIdeal w`), and `t = 1` (`MvPolynomial σ R ⧸ I`).
- `AlgebraicGeometry.weightReesFamily`, `AlgebraicGeometry.instFlatWeightReesFamily`, `AlgebraicGeometry.isPullback_weightReesFiber`, `AlgebraicGeometry.isPullback_weightReesSpecialFiber`, `AlgebraicGeometry.isPullback_weightReesGeneralFiber`: the affine degeneration morphism `Spec (I.WeightReesAlg w) ⟶ Spec R[X]`, its flatness over a field, and the Cartesian squares identifying its schematic fibers over `t = c`, `t = 0`, and `t = 1`.

**Literature-linked results**

- *theorem, exact match* — Proves disjointness of generic and special fibers over nontrivial local bases, t-torsion-freeness of the weight-Rees algebra, and scheme-theoretic pullback identifications of special and general fibers. (4 declarations; Eisenbud 1995; Sturmfels 1995; Anderson 2012)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Anderson 2012](https://doi.org/10.1007/s00208-012-0880-3), *Okounkov bodies and toric degenerations*


### Algebraic Polar Duality, Reflexive Lattice Polytopes, and Lattice Minkowski Sums

`PaperLib.AlgebraicGeometry.DegenerationsUnobstructedFano.ReflexiveMinkowski.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DegenerationsUnobstructedFano/ReflexiveMinkowski/Basic.lean) · 55 public theorems · 9 definitions · 579 lines

Algebraic polar duality over linearly ordered fields via cone homogenization and finite-dimensional conic bipolarity, Batyrev reflexive lattice polytopes in $\mathbb{Q}^d$ with polar involutivity and unique radial-interior lattice point $0$, and general lattice Minkowski decomposition predicates and convex-hull additivity.

**Main declarations**

- `LinearMap.lowerPolar`, `LinearMap.convex_lowerPolar`, `LinearMap.zero_mem_lowerPolar`, `LinearMap.lowerPolar_antitone`, `LinearMap.lowerPolar_convexHull_insert_zero`, `LinearMap.homogenizedPairing`, `LinearMap.mem_lowerPolar_iff_prod_one_mem_dual_hull`, `LinearMap.lowerPolar_flip_lowerPolar_eval`, `LinearMap.lowerPolar_flip_lowerPolar_dotProduct`, `LinearMap.exists_mem_lowerPolar_and_not_mem_rat`.
- `AlgebraicGeometry.intToRatVec`, `AlgebraicGeometry.ratLatticePolytope`, `AlgebraicGeometry.HasZeroInRadialInterior`, `AlgebraicGeometry.ratPolarDual`, `AlgebraicGeometry.IsReflexiveRatPolytope`, `AlgebraicGeometry.IsReflexiveRatPolytope.ratPolarDual_ratPolarDual`, `AlgebraicGeometry.IsReflexiveRatPolytope.ratPolarDual`, `AlgebraicGeometry.IsReflexiveRatPolytope.not_smul_intToRatVec_mem_of_one_lt`, `AlgebraicGeometry.IsReflexiveRatPolytope.radialInterior_intToRatVec_eq_singleton_zero`.
- `AlgebraicGeometry.HasNontrivialLatticeMinkowskiDecomp`, `AlgebraicGeometry.IsLatticeMinkowskiIndecomposable`, `AlgebraicGeometry.hasNontrivialLatticeMinkowskiDecomp_iff_card`, `AlgebraicGeometry.isAddTorsionFree_of_injective_ratModule`, `AlgebraicGeometry.convexHull_finset_add`, `AlgebraicGeometry.convexHull_image_finset_add`, `AlgebraicGeometry.ratLatticePolytope_add`.

**Literature-linked results**

- *theorem, exact match* — Proves polar bipolarity, uniqueness of 0 as the sole interior lattice point of a reflexive polytope, and Minkowski-sum additivity of convex hulls of lattice configurations. (4 declarations; Cox, Little & Schenck 2011; Nill 2005)

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Oda 1987](https://doi.org/10.1007/978-3-642-72547-0), *Convex Bodies and Algebraic Geometry*; [Nill 2005](https://doi.org/10.1007/s00229-004-0532-3), *Gorenstein toric Fano varieties*; [Gross 2005](https://doi.org/10.1007/s00208-005-0686-7), *Toric degenerations and Batyrev-Borisov duality*


### Canonical and Anticanonical Polarizations, Fano Index, and Smooth Fano Curves

`PaperLib.AlgebraicGeometry.DegenerationsUnobstructedFano.SmoothFano` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DegenerationsUnobstructedFano/SmoothFano.lean) · 66 public theorems · 20 definitions · 950 lines

For a scheme $X$ smooth over $\mathrm{Spec}(R)$, the locally-constant-rank determinant of $\Omega^1_{X/R}$ defines the canonical sheaf $\omega_{X/R}$, its dual $\omega_{X/R}^\vee$, their Picard classes $\kappa_{X/R}, \alpha_{X/R} \in \mathrm{Pic}(X)$, and the relative tangent bundle $\mathcal{T}_{X/R} := (\Omega^1_{X/R})^\vee$. Over a field $k$, `Scheme.IsSmoothFanoOver` characterizes nonempty proper smooth $k$-schemes with ample $\alpha_{X/k}$, and `Scheme.HasAmpleFanoRoot` characterizes $r$-th ample Fano roots ($\alpha_{X/k} = h^r$, $r \ge 1$). We prove Picard duality, constant-rank and open-immersion identifications, $k$-isomorphism invariance, affine-space triviality and non-Fano separation, Fano root divisibility, the curve genus dichotomy ($\deg_k(\alpha_{C/k}) = 2 - 2 g$, Fano $\Rightarrow g = 0$), the index-$2$ Fano polarization and tangent cohomology ($\dim_k H^0 = 3$, $H^1 = H^2 = 0$) of $\mathbb{P}^1_k$, elliptic Weierstrass non-Fano contrast, and `[Nontrivial]` witnesses over $\mathbb{Q}$.

**Main declarations**

- `canonicalSheaf`, `anticanonicalSheaf`, `canonicalClass`, `anticanonicalClass`, `relativeTangentSheaf`, `Scheme.IsSmoothFanoOver`, `Scheme.HasAmpleFanoRoot`.
- `anticanonicalClass_eq_inv_canonicalClass`, `canonicalSheafIsoDeterminant`, `canonicalSheafIsoRelativeDifferentials`, `pullbackCanonicalSheafIso`, `pullback_canonicalClass_of_isOpenImmersion`, `pullback_anticanonicalClass_of_isOpenImmersion`, `Scheme.isSmoothFanoOver_congr`, `not_isSmoothFanoOver_mvPolynomial`.
- `Scheme.HasAmpleFanoRoot.isSmoothFanoOver`, `Scheme.HasAmpleFanoRoot.of_dvd`, `eulerDegree_anticanonicalClass_curve`, `genus_eq_zero_of_isSmoothFanoOver`, `not_isSmoothFanoOver_of_one_le_genus`, `subsingleton_cohomology_zero_npow_anticanonicalSheaf`, `canonicalClass_projectiveLine`, `anticanonicalClass_projectiveLine`, `instIsSmoothFanoOverProjectiveLine`, `hasAmpleFanoRoot_two_projectiveLine`, `not_exists_pow_eq_anticanonicalClass_projectiveLine`, `finrank_cohomology_zero_tangent_projectiveLine`, `subsingleton_cohomology_one_tangent_projectiveLine`, `subsingleton_cohomology_two_tangent_projectiveLine`, `not_isSmoothFanoOver_projModel`.

**Literature-linked results**

- *theorem, close match* — Proves canonical/anticanonical inverse relations, base-change functoriality, smooth Fano curve classification via P^1 of index 2, and non-Fano counterexamples in higher genus and affine space. (4 declarations; Iskovskikh & Prokhorov 1999; Sano 1996; Sano 1995; Prokhorov 2010)

**Sources**: [Iskovskikh & Prokhorov 1999](https://openalex.org/W2467515868), *Algebraic Geometry V: Fano Varieties*; [Kollár 1996](https://doi.org/10.1007/978-3-662-03276-3), *Rational Curves on Algebraic Varieties*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Sano 1996](https://doi.org/10.1017/s0027763000005663), *Classification of non-Gorenstein Q-Fano d-folds of Fano index greater than d − 2*; [Sano 1995](https://doi.org/10.2969/jmsj/04720369), *On classification of non-Gorenstein Q-Fano 3-folds of Fano index 1*; [Prokhorov 2010](https://doi.org/10.4171/dm/316), *Q-Fano threefolds of large Fano index. I*


### Unobstructed Deformation Functors, Linear Obstruction Theories, and Formal Rigidity

`PaperLib.AlgebraicGeometry.DegenerationsUnobstructedFano.UnobstructedFunctor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DegenerationsUnobstructedFano/UnobstructedFunctor/Basic.lean) · 44 public theorems · 13 definitions · 646 lines

Building on `PaperLib.AlgebraicGeometry.DeformationTheory.ObstructedTorsor` and the Artinian coefficient category `TauCeti.Deformation.ArtinLocalAlg W k`, this module develops Artinian ideal induction into isomorphisms and small extensions, unobstructedness and formal rigidity classes, small-extension obstruction theories, equivalence and permanence characterizations, and basic sharpness witnesses:

1. **Artinian ideal induction into small extensions**: Closure of any morphism predicate or `MorphismProperty` on `ArtinLocalAlg W k` containing all isomorphisms and small extensions under composition covers every surjective morphism (`ArtinLocalAlg.surjective_induction`, `ArtinLocalAlg.surjective_morphismProperty_induction`).
2. **Unobstructedness classes, formal rigidity, and small-extension obstruction theories**: Square-zero unobstructedness (`IsSquareZeroUnobstructedFunctor`), surjective unobstructedness (`IsSurjectivelyUnobstructedFunctor`), formal rigidity (`IsFormallyRigidFunctor`), lifting fibers (`LiftFiber`), and small-extension obstruction theories (`SmallExtObstructionTheory`) without Schlessinger preconditions on `F`, bridged from complete Fantechi–Manetti obstruction theories under `(H0)`, `(H2)`, and `(H4)` (`SmallExtObstructionTheory.ofCompleteObstructionTheory`).
3. **Unobstructedness equivalences, permanence, `T² = 0` criterion, and formal rigidity**: Three-way equivalence of small-extension, square-zero, and surjective unobstructedness (`isUnobstructedFunctor_tfae`), jet and first-order liftability, permanence under natural isomorphisms and pointwise products (`prodDefFunctor`), vanishing obstruction and tangent space criteria for `SmallExtObstructionTheory`, and the `(H0) + (H2) + (H4)` equivalence between formal rigidity and subsingleton tangent space (`isFormallyRigidFunctor_iff_subsingleton_tangentSpace`).
4. **Characterization witnesses**: Constant singleton deformation functor `trivialRigidDefFunctor`, positive and negative witnesses on `maxIdealDefFunctor` and `sqZeroMaxIdealDefFunctor`, and non-vacuity witness `sqZeroMaxIdealSmallExtObstructionTheory`.

**Main declarations**

- `Deformation.ArtinLocalAlg.surjective_induction`, `Deformation.ArtinLocalAlg.surjective_morphismProperty_induction`.
- `Deformation.IsSquareZeroUnobstructedFunctor`, `Deformation.IsSurjectivelyUnobstructedFunctor`, `Deformation.IsFormallyRigidFunctor`, `Deformation.LiftFiber`, `Deformation.SmallExtObstructionTheory`, `Deformation.smallExtTensorKerEquiv`, `Deformation.smallExtTensorAddAction`, `Deformation.SmallExtObstructionTheory.ofCompleteObstructionTheory`.
- `Deformation.isUnobstructedFunctor_tfae`, `Deformation.nonempty_obj_of_isUnobstructedFunctor`, `Deformation.exists_lift_dualNumbers_of_isUnobstructedFunctor`, `Deformation.surjective_map_jetTransition`, `Deformation.surjective_map_wittJetTransition`, `Deformation.prodDefFunctor`, `Deformation.SmallExtObstructionTheory.isUnobstructed_of_subsingleton`, `Deformation.SmallExtObstructionTheory.isFormallyRigid_of_subsingleton`, `Deformation.SmallExtObstructionTheory.nonempty_unique_obj_of_subsingleton`, `Deformation.isFormallyRigidFunctor_iff_subsingleton_tangentSpace`, `Deformation.forall_nonempty_unique_obj_iff`.
- `Deformation.trivialRigidDefFunctor`, `Deformation.not_isSquareZeroUnobstructedFunctor_sqZeroMaxIdealDefFunctor`, `Deformation.not_isSurjectivelyUnobstructedFunctor_sqZeroMaxIdealDefFunctor`, `Deformation.not_isFormallyRigidFunctor_maxIdealDefFunctor`, `Deformation.sqZeroMaxIdealSmallExtObstructionTheory`.

**Literature-linked results**

- *theorem, exact match* — Proves Artinian surjection induction, equivalence of small-extension, square-zero, and arbitrary-surjection unobstructedness, and formal rigidity via tangent-space vanishing. (4 declarations; Schlessinger 1968; Hartshorne 2009; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


### Obstructed Truncated and Coordinate-Axes Cross-Germ Functors

`PaperLib.AlgebraicGeometry.DegenerationsUnobstructedFano.UnobstructedFunctor.ObstructedGerms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DegenerationsUnobstructedFano/UnobstructedFunctor/ObstructedGerms.lean) · 35 public theorems · 13 definitions · 662 lines

Constructs two pro-representable sharpness witnesses over a field `k` satisfying Schlessinger's conditions `(H0)`–`(H4)` yet failing unobstructedness along `cubeAlgToDualNumbers k k`:

1. **Augmented dual-number functor `dualNumbersAugHomFunctor k`**: Sends `A : ArtinLocalAlg k k` to augmented `k`-algebra homomorphisms `k[ε] →ₐ[k] A`, naturally isomorphic (`dualNumbersAugHomNatIso`) to `sqZeroMaxIdealDefFunctor k k`, with one-dimensional tangent space (`dualNumbersAugHomTangentLinearEquiv`) and non-surjective transition map along `cubeAlgToDualNumbers k k` (`not_isUnobstructedFunctor_dualNumbersAugHomFunctor`).
2. **Coordinate-axes cross-germ functor `crossGermFunctor k`**: Sends `A : ArtinLocalAlg k k` to augmented `k`-algebra homomorphisms `k[S₁, S₂] ⧸ (S₁ S₂) →ₐ[k] A`, naturally isomorphic (`crossGermNatIso`) to `crossMaxIdealDefFunctor k` (`A ↦ {(a₁, a₂) ∈ 𝔪_A × 𝔪_A // a₁ * a₂ = 0}`), satisfying `(H0)`–`(H4)` with two-dimensional tangent space (`crossGermTangentLinearEquiv`, `finrank_tangentSpace_crossGermFunctor`) while the diagonal first-order deformation `crossGermDiagDualNumbers k` has no lift to `k[X]/(X³)` (`not_exists_lift_cubeAlgToDualNumbers_crossGermDiag`, `not_isUnobstructedFunctor_crossGermFunctor`).

**Main declarations**

- `Deformation.dualNumbersAugHomFunctor`, `Deformation.dualNumbersAugHomObjEquiv`, `Deformation.dualNumbersAugHomNatIso`, `Deformation.dualNumbersAugHomTangentLinearEquiv`, `Deformation.not_surjective_map_cubeAlgToDualNumbers_dualNumbersAugHom`, `Deformation.not_isUnobstructedFunctor_dualNumbersAugHomFunctor`.
- `Deformation.crossGermIdeal`, `Deformation.CrossGermAlg`, `Deformation.crossGermAugmentation`, `Deformation.crossGermFunctor`, `Deformation.crossMaxIdealDefFunctor`, `Deformation.crossGermObjEquiv`, `Deformation.crossGermNatIso`, `Deformation.crossGermTangentLinearEquiv`, `Deformation.finrank_tangentSpace_crossGermFunctor`, `Deformation.crossGermDiagDualNumbers`, `Deformation.not_exists_lift_cubeAlgToDualNumbers_crossGermDiag`, `Deformation.not_surjective_map_cubeAlgToDualNumbers_crossGermFunctor`, `Deformation.not_isUnobstructedFunctor_crossGermFunctor`.

**Literature-linked results**

- *theorem, close match* — Proves that both pro-represented germs satisfy Schlessinger's (H0)–(H4) yet fail unobstructedness along k[t]/(t^3) → k[ε]. (3 declarations; Schlessinger 1968; Hartshorne 2009; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


### Polynomial Pro-Representable Deformation Functors

`PaperLib.AlgebraicGeometry.DegenerationsUnobstructedFano.UnobstructedFunctor.PolyProRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DegenerationsUnobstructedFano/UnobstructedFunctor/PolyProRep.lean) · 11 public theorems · 4 definitions · 274 lines

Constructs the unobstructed polynomial pro-represented deformation functor `polyProRepFunctor W k ι : ArtinLocalAlg W k ⥤ Type (max u v z)` sending an Artinian local augmented `W`-algebra `A` to augmented `W`-algebra homomorphisms `W[T_i]_{i ∈ ι} →ₐ[W] A`:

1. **Universal evaluation equivalence and unobstructedness**: Identifies `(polyProRepFunctor W k ι).obj A` with `ι → maximalIdeal A.obj.left` (`polyProRepObjEquiv`) and proves `IsUnobstructedFunctor (polyProRepFunctor W k ι)` for every index type `ι`.
2. **Schlessinger conditions and tangent space**: Establishes Schlessinger's conditions `(H0)`, `(H1)`, `(H2)`, `(H4)` for arbitrary `ι` (and `(H3)` for `[Finite ι]`) together with the canonical `k`-linear tangent isomorphism `polyProRepTangentLinearEquiv : TangentSpace (polyProRepFunctor W k ι) ≃ₗ[k] (ι → k)`.
3. **Formal rigidity dichotomy**: Proves `IsFormallyRigidFunctor (polyProRepFunctor W k ι)` when `ι` is empty and refutes formal rigidity whenever `ι` is nonempty (`not_isFormallyRigidFunctor_polyProRepFunctor`).

**Main declarations**

- `Deformation.polyAugmentation`, `Deformation.polyProRepFunctor`, `Deformation.polyProRepObjEquiv`, `Deformation.instIsUnobstructedFunctorPolyProRepFunctor`, `Deformation.polyProRepTangentLinearEquiv`, `Deformation.instHasSchlessingerH0PolyProRepFunctor`, `Deformation.instHasSchlessingerH1PolyProRepFunctor`, `Deformation.instHasSchlessingerH2PolyProRepFunctor`, `Deformation.instHasSchlessingerH3PolyProRepFunctor`, `Deformation.instHasSchlessingerH4PolyProRepFunctor`, `Deformation.instIsFormallyRigidFunctorPolyProRepOfIsEmpty`, `Deformation.not_isFormallyRigidFunctor_polyProRepFunctor`.

**Literature-linked results**

- *theorem, exact match* — Establishes functorial evaluation equivalences, unobstructedness, and non-rigidity for nonempty variable sets ι. (3 declarations; Schlessinger 1968; Hartshorne 2009; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


