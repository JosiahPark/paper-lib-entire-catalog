# Stack

Area `PaperLib.AlgebraicGeometry.Stack` of DeepMind's PaperLib: 20 modules, 846 public theorems, 445 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgSpacePoints` | 56 | Fiber Products, Underlying Topological Spaces, and Morphism Classes of Algebraic Spaces |
| `AlgebraicSpace/Limits` | 8 | Limits and Descent for Algebraic Spaces |
| `AlgebraicStack` | 45 | Algebraic Stacks, Deligne–Mumford Stacks, Finite Inertia, and Coarse Moduli Spaces |
| `ArtinModuli/OpenSmoothness` | 20 | Zariski Openness of Cokernel Surjectivity and Principal-Open Propagation of Universal Injectivity |
| `CoarseSheaf` | 12 | Coarse Étale Sheaves, Homotopy-Cartesian `π₀` Squares, and Closed Support |
| `CohenRing` | 6 | Finite-Type Unramified Cohen Ring Presentations for Artin Approximation |
| `Discrete` | 57 | Discrete Pseudofunctors, Sheaves of Sets, and Representable Scheme Stacks |
| `FormalCompletion` | 111 | De Rham Prestacks, Nil-Isomorphisms, and Formal Completions |
| `Groupoid` | 36 | Stacks in Groupoids, Maximal Groupoid Cores, and Local Sub-Pseudofunctors |
| `GroupoidTwoFiber` | 21 | Classifying Groupoids, Action Groupoids, and 2-Fiber Products |
| `Inertia` | 46 | Automorphism Group Sheaves, the Inertia Stack, and Rigidity |
| `KeelMori` | 45 | The Keel–Mori Coarse Moduli Space Theorem, Base Cases, and Infinite-Stabilizer Obstructions |
| `PicardQuot` | 66 | Picard, Grothendieck Quot/Hilbert, and Fogarty Moduli Representability Pillars |
| `QuotientInertia` | 81 | Inertia of Quotient Groupoids, Parabolic Correspondences, and Involutive Homotopy Fixed Points |
| `QuotientStack` | 69 | Quotient Prestacks, Stacks Project Reductions, and Rank-One Quiver Representation Stacks |
| `RelativeMapping` | 10 | Relative Mapping Spaces, Pushout-to-Pullback Duality, and Mapping Prestacks |
| `SmoothAtlas` | 54 | Smooth Atlases, Groupoid Stacks, and Artin's Stack Axiom |
| `StableCurves` | 35 | The Deligne–Mumford–Knudsen Moduli Stack `ℳ̄_{g,n}` of Stable Pointed Curves |
| `WeightedProjective` | 32 | Weighted Projective Stacks, Stacky Tori, and Coarse Torus Decomposition |
| `WittQuotient` | 36 | Commuting Quotient Groupoids, Drinfeld–Witt Stacks, and Teichmüller–Verschiebung Splittings |

### Fiber Products, Underlying Topological Spaces, and Morphism Classes of Algebraic Spaces

`PaperLib.AlgebraicGeometry.Stack.AlgSpacePoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/AlgSpacePoints.lean) · 56 public theorems · 38 definitions · 1,328 lines

Building on `TauCeti.AlgebraicGeometry.Spaces.AlgSpace.{u}`, this module develops fiber products, the underlying Zariski topological space of field-valued points, and scheme-representable and étale-local morphism and object classes for algebraic spaces, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Closure of `IsAlgebraicSpace` under fiber products (`Limits.pullback`) in `SchemePresheaf.{u}`, yielding `HasPullbacks AlgSpace.{u}`, pullback creation by `AlgSpace.toPresheaf`, and pullback preservation by `AlgSpace.ofScheme`.
2. The underlying Zariski topological space `Point X` (`|X|`) of equivalence classes of field-valued points `Spec K ⟶ X`, functorial continuous maps `homPointMap f : Point Y → Point X`, and the canonical homeomorphism `schemePointHomeomorph S : S ≃ₜ Point (AlgSpace.ofScheme.obj S)`.
3. Canonical scheme-representable and étale-local morphism and object classes on `AlgSpace.{u}`, base-change and composition permanence, scheme compatibility, and concrete witnesses.

**Main definitions**

- `AlgebraicGeometry.AlgSpace.ofSchemePullbackIso`: canonical isomorphism between the embedded scheme fiber product and the algebraic-space fiber product.
- `AlgebraicGeometry.AlgSpace.FieldPoint`, `AlgebraicGeometry.AlgSpace.FieldPoint.Rel`, `AlgebraicGeometry.AlgSpace.FieldPoint.setoid`, `AlgebraicGeometry.AlgSpace.Point`, `AlgebraicGeometry.AlgSpace.mkPoint`, `AlgebraicGeometry.AlgSpace.homPointMap`, `AlgebraicGeometry.AlgSpace.schemeToPoint`, `AlgebraicGeometry.AlgSpace.chartPointMap`, `AlgebraicGeometry.AlgSpace.IsOpenPointSet`, `AlgebraicGeometry.AlgSpace.schemePointEquiv`, `AlgebraicGeometry.AlgSpace.schemePointHomeomorph`: field-valued points, the underlying Zariski topological space `|X|`, functoriality, and the canonical scheme homeomorphism.
- `AlgebraicGeometry.AlgSpace.IsRepresentableHomProp`, `AlgebraicGeometry.AlgSpace.IsOpenImmersionHom`, `AlgebraicGeometry.AlgSpace.IsClosedImmersionHom`, `AlgebraicGeometry.AlgSpace.IsAffineHom`, `AlgebraicGeometry.AlgSpace.SchemeQuasiAffineHom`, `AlgebraicGeometry.AlgSpace.IsQuasiAffineHom`, `AlgebraicGeometry.AlgSpace.IsFiniteHom`: scheme-representable morphism properties on algebraic spaces.
- `AlgebraicGeometry.AlgSpace.IsEtaleLocalHom`, `AlgebraicGeometry.AlgSpace.IsEtaleHom`, `AlgebraicGeometry.AlgSpace.IsFlatHom`, `AlgebraicGeometry.AlgSpace.IsSmoothHom`, `AlgebraicGeometry.AlgSpace.IsLocallyOfFiniteTypeHom`, `AlgebraicGeometry.AlgSpace.IsLocallyOfFinitePresentationHom`, `AlgebraicGeometry.AlgSpace.IsSurjectiveHom`, `AlgebraicGeometry.AlgSpace.IsFaithfullyFlatHom`, `AlgebraicGeometry.AlgSpace.IsSeparatedHom`, `AlgebraicGeometry.AlgSpace.IsQuasiCompactHom`, `AlgebraicGeometry.AlgSpace.IsUniversallyClosedHom`, `AlgebraicGeometry.AlgSpace.IsProperHom`, `AlgebraicGeometry.AlgSpace.IsQcqsSpace`, `AlgebraicGeometry.AlgSpace.IsLocallyNoetherianSpace`, `AlgebraicGeometry.AlgSpace.IsNoetherianSpace`, `AlgebraicGeometry.AlgSpace.IsRegularSpace`, `AlgebraicGeometry.AlgSpace.IsGorensteinSpace`, `AlgebraicGeometry.AlgSpace.IsGorensteinHom`: étale-local morphism and object classes on algebraic spaces.

**Main results**

- `AlgebraicGeometry.AlgSpace.representableDiagonal_of_isPullback`, `AlgebraicGeometry.AlgSpace.isAlgebraicSpace_pullback`, `AlgebraicGeometry.AlgSpace.hasPullbacks`: closure of algebraic spaces under fiber products and existence/creation/preservation of pullbacks in `AlgSpace.{u}`.
- `AlgebraicGeometry.AlgSpace.Point.ind`, `AlgebraicGeometry.AlgSpace.mkPoint_eq_iff`, `AlgebraicGeometry.AlgSpace.homPointMap_id`, `AlgebraicGeometry.AlgSpace.homPointMap_comp`, `AlgebraicGeometry.AlgSpace.isOpen_point_iff`, `AlgebraicGeometry.AlgSpace.continuous_homPointMap`, `AlgebraicGeometry.AlgSpace.homPointMap_ofScheme_apply`: Zariski topology, continuity, and natural scheme homeomorphism on `Point`.
- `AlgebraicGeometry.AlgSpace.isEtaleLocalHom_id`, `AlgebraicGeometry.AlgSpace.IsEtaleLocalHom.comp`, `AlgebraicGeometry.AlgSpace.IsEtaleLocalHom.pullback_snd`, `AlgebraicGeometry.AlgSpace.IsEtaleLocalHom.of_ofScheme`: identity, composition, base-change, and scheme-embedding permanence for étale-local morphism classes.
- `AlgebraicGeometry.AlgSpace.isEtaleHom_ofScheme_iff`, `AlgebraicGeometry.AlgSpace.isFlatHom_ofScheme_iff`, `AlgebraicGeometry.AlgSpace.isSmoothHom_ofScheme`, `AlgebraicGeometry.AlgSpace.isSurjectiveHom_ofScheme_iff`, `AlgebraicGeometry.AlgSpace.isOpenImmersionHom_ofScheme_iff`, `AlgebraicGeometry.AlgSpace.isClosedImmersionHom_ofScheme_iff`, `AlgebraicGeometry.AlgSpace.isAffineHom_ofScheme_iff`, `AlgebraicGeometry.AlgSpace.isRegularSpace_ofScheme_iff`, `AlgebraicGeometry.AlgSpace.exists_algSpace_morphism_witness`: scheme compatibility equivalences and concrete separation witness over a field.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Artin 1974](https://doi.org/10.1007/bf01390174), *Versal deformations and algebraic stacks*; [Keel & Mori 1997](https://doi.org/10.2307/2951828), *Quotients by Groupoids*


### Limits and Descent for Algebraic Spaces

`PaperLib.AlgebraicGeometry.Stack.AlgebraicSpace.Limits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/AlgebraicSpace/Limits.lean) · 8 public theorems · 1 definitions · 465 lines

This module establishes the existence of fiber products and finite limits in the category `TauCeti.AlgebraicGeometry.Spaces.AlgSpace` of algebraic spaces, limit preservation for both the forgetful inclusion `AlgSpace.toPresheaf` and the Yoneda embedding `AlgSpace.ofScheme`, Zariski sheaf descent on open covers of test schemes, fppf-cover injectivity, and monomorphism reflection:

1. **Pullbacks of algebraic spaces**: For morphisms `f₁ : F₁ ⟶ G` and `f₂ : F₂ ⟶ G` of algebraic spaces, the presheaf fiber product `pullback f₁.hom f₂.hom` is an fppf sheaf (because `sheafToPresheaf Scheme.fppfTopology (Type u)` preserves pullbacks), has representable diagonal (`RepresentableDiagonal.pullback`, constructed by pulling back first along the diagonal of `F₁` and then along the diagonal of `F₂`), and admits an étale atlas obtained from a scheme representing `(U₁ ×_G U₂)` via base-change and composition stability (`pullbackPresheafIsAlgebraicSpace`, `IsAlgebraicSpace.pullback`).
2. **Categorical limits and preservation**: The predicate `IsAlgebraicSpace` is closed under isomorphisms, pullbacks, and empty products (`Spec ℤ` is terminal), yielding `HasPullbacks`, `HasFiniteLimits`, and `HasFiniteWidePullbacks` on `AlgSpace.{u}`, together with limit preservation (`PreservesLimitsOfShape WalkingCospan` and `PreservesFiniteLimits`) for `AlgSpace.toPresheaf` and `AlgSpace.ofScheme`.
3. **Zariski descent, fppf-cover injectivity, and monomorphisms**: Using `Scheme.zariskiPrecoverage_le_fppfPrecoverage` and `Scheme.Hom.singleton_mem_fppfPrecoverage`, morphisms `ofScheme.obj T ⟶ F` glue uniquely from overlap-compatible families on any open cover of `T` (`AlgSpace.zariskiHomEquiv`, `AlgSpace.hom_ext_of_openCover`), precomposition with an fppf cover `T' ⟶ T` is injective (`AlgSpace.injective_comp_of_fppf`), and `AlgSpace.toPresheaf` reflects monomorphisms (`AlgSpace.isMono_of_mono_hom`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.Stack.instIsClosedUnderIsomorphismsIsAlgebraicSpace`, `PaperLib.AlgebraicGeometry.Stack.instIsClosedUnderLimitsOfShapeWalkingCospanIsAlgebraicSpace`, `PaperLib.AlgebraicGeometry.Stack.instIsClosedUnderLimitsOfShapeDiscretePEmptyIsAlgebraicSpace`: scoped closure instances for `IsAlgebraicSpace` under isomorphisms, pullbacks, and empty products.
- `PaperLib.AlgebraicGeometry.Stack.AlgSpace.instHasPullbacks`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.instHasFiniteLimits`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.instHasFiniteWidePullbacks`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.instPreservesPullbacksToPresheaf`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.instPreservesFiniteLimitsToPresheaf`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.instPreservesPullbacksOfScheme`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.instPreservesFiniteLimitsOfScheme`: scoped finite limit instances in `AlgSpace.{u}` and preservation instances for `toPresheaf` and `ofScheme`.
- `PaperLib.AlgebraicGeometry.Stack.AlgSpace.zariskiHomEquiv`: Zariski open-cover gluing equivalence for morphisms from a covered scheme into an algebraic space.

**Main results**

- `PaperLib.AlgebraicGeometry.Stack.RepresentableDiagonal.pullback`, `PaperLib.AlgebraicGeometry.Stack.IsAlgebraicSpace.pullback`, `PaperLib.AlgebraicGeometry.Stack.pullbackPresheafIsAlgebraicSpace`: fiber products of algebraic spaces in `SchemePresheaf`.
- `PaperLib.AlgebraicGeometry.Stack.AlgSpace.hom_ext_of_openCover`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.zariskiHomEquiv_apply_coe`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.ofScheme_map_zariskiHomEquiv_symm`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.injective_comp_of_fppf`, `PaperLib.AlgebraicGeometry.Stack.AlgSpace.isMono_of_mono_hom`: Zariski gluing, fppf-cover injectivity, and monomorphism reflection for `AlgSpace.{u}`.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Knutson 1971](https://doi.org/10.1007/bfb0059750), *Algebraic Spaces*; [Artin 1970](https://doi.org/10.2307/1970602), *Algebraization of Formal Moduli: II. Existence of Modifications*; [Artin 1974](https://doi.org/10.1007/bf01390174), *Versal deformations and algebraic stacks*


### Algebraic Stacks, Deligne–Mumford Stacks, Finite Inertia, and Coarse Moduli Spaces

`PaperLib.AlgebraicGeometry.Stack.AlgebraicStack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/AlgebraicStack.lean) · 45 public theorems · 18 definitions · 1,018 lines

This module formalizes algebraic (Artin) stacks, Deligne–Mumford stacks, finite inertia and finite diagonal conditions, separated algebraic spaces, and coarse moduli algebraic spaces over `Scheme.{u}`, building directly on `PaperLib.AlgebraicGeometry.Stack.SmoothAtlas`, `PaperLib.AlgebraicGeometry.Moduli.CoarseSpace`, `TauCeti.AlgebraicGeometry.AlgebraicSpace.Basic`, and Mathlib's scheme morphism classes.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Stack.TwoFiberPoint`, `PaperLib.AlgebraicGeometry.Stack.twoFiberPresheaf`, `PaperLib.AlgebraicGeometry.Stack.twoFiberFst`, `PaperLib.AlgebraicGeometry.Stack.twoFiberSnd`: 2-fiber product presheaves `U ×_𝒳 V` and their canonical projections.
- `PaperLib.AlgebraicGeometry.Stack.StackSmoothAtlas`, `PaperLib.AlgebraicGeometry.Stack.StackEtaleAtlas`, `PaperLib.AlgebraicGeometry.Stack.IsAlgebraicStack`, `PaperLib.AlgebraicGeometry.Stack.IsDeligneMumfordStack`: smooth and étale atlases for algebraic and Deligne–Mumford stacks.
- `PaperLib.AlgebraicGeometry.Stack.totalHomProj`, `PaperLib.AlgebraicGeometry.Stack.HasFiniteInertia`, `PaperLib.AlgebraicGeometry.Stack.HasFiniteDiagonal`: finite inertia and finite diagonal representability conditions.
- `PaperLib.AlgebraicGeometry.Stack.IsSeparatedAlgSpace`, `PaperLib.AlgebraicGeometry.Stack.isoClassPresheafDiscreteSchIso`, `PaperLib.AlgebraicGeometry.Stack.IsCoarseModuliAlgSpace`, `PaperLib.AlgebraicGeometry.Stack.IsCoarseModuliAlgSpace.desc`, `PaperLib.AlgebraicGeometry.Stack.IsCoarseModuliAlgSpace.isoOfIsCoarseModuliAlgSpace`: separated algebraic spaces and coarse moduli algebraic spaces of scheme stacks.

**Main results**

- `PaperLib.AlgebraicGeometry.Stack.twoFiberPresheafIsoTotalHom`, `PaperLib.AlgebraicGeometry.Stack.HasAlgSpaceDiagonal.isAlgebraicSpace_twoFiberPresheaf`, `PaperLib.AlgebraicGeometry.Stack.twoFiberPresheafDiscreteIso`: comparison of `U ×_𝒳 V` with `totalHomPresheaf` over `U × V` and comparison for discrete pseudofunctors.
- `PaperLib.AlgebraicGeometry.Stack.HasSchemeRepresentableDiagonal.isRepresentable_twoFiberPresheaf` (and the algebraic-space variant): scheme/algebraic-space diagonal representability of `U ×_𝒳 V`.
- `PaperLib.AlgebraicGeometry.Stack.StackEtaleAtlas.toStackSmoothAtlas`, `PaperLib.AlgebraicGeometry.Stack.IsDeligneMumfordStack.toIsAlgebraicStack`, `PaperLib.AlgebraicGeometry.Stack.SmoothAtlas.toStackSmoothAtlas_discrete`, `PaperLib.AlgebraicGeometry.Stack.stackEtaleAtlas_discrete_of_etaleAtlas`, `PaperLib.AlgebraicGeometry.Stack.isDeligneMumfordStack_discrete_of_isAlgebraicSpace`, `PaperLib.AlgebraicGeometry.Stack.isAlgebraicStack_discrete_of_isAlgebraicSpace`, `PaperLib.AlgebraicGeometry.Stack.isDeligneMumfordStack_discrete_yoneda`, `PaperLib.AlgebraicGeometry.Stack.isAlgebraicStack_discrete_yoneda`: smooth/étale stack hierarchy and the discrete-stack dictionary for algebraic spaces and schemes.
- `PaperLib.AlgebraicGeometry.Stack.HasFiniteDiagonal.toHasFiniteInertia`, `PaperLib.AlgebraicGeometry.Stack.HasFiniteDiagonal.toHasSchemeRepresentableDiagonal`, `PaperLib.AlgebraicGeometry.Stack.hasFiniteInertia_discrete_of_isAlgebraicSpace`, `PaperLib.AlgebraicGeometry.Stack.hasFiniteInertia_discrete_yoneda`, `PaperLib.AlgebraicGeometry.Stack.isSeparatedAlgSpace_yoneda_iff`, `PaperLib.AlgebraicGeometry.Stack.hasFiniteDiagonal_discrete_yoneda_of_isSeparated`, `PaperLib.AlgebraicGeometry.Stack.HasFiniteInertia.finite_aut_spec_field`: finite inertia and finite diagonal implications, separated-scheme equivalences, and finiteness of field-valued automorphism groups `Finite (Aut x)`.
- `PaperLib.AlgebraicGeometry.Stack.IsCoarseModuliAlgSpace.comp_isoOfIsCoarseModuliAlgSpace_hom`, `PaperLib.AlgebraicGeometry.Stack.IsCoarseModuliAlgSpace.isoOfIsCoarseModuliAlgSpace_unique`, `PaperLib.AlgebraicGeometry.Stack.IsCoarseModuliAlgSpace.of_iso`, `PaperLib.AlgebraicGeometry.Stack.IsCoarseModuliAlgSpace.bijective_isSpecAlgClosedField`, `PaperLib.AlgebraicGeometry.Stack.IsCoarseModuliAlgSpace.existsUnique_scheme_factor`, `PaperLib.AlgebraicGeometry.Stack.isCoarseModuliAlgSpace_discrete_of_isAlgebraicSpace`, `PaperLib.AlgebraicGeometry.Stack.isCoarseModuliAlgSpace_discrete_yoneda`: uniqueness up to unique isomorphism, geometric-point bijectivity, scheme factorization, and discrete base cases.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Artin 1974](https://doi.org/10.1007/bf01390174), *Versal deformations and algebraic stacks*; [Deligne & Mumford 1969](https://doi.org/10.1007/bf02684599), *The irreducibility of the space of curves of given genus*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*; [Keel & Mori 1997](https://doi.org/10.2307/2951828), *Quotients by Groupoids*


### Zariski Openness of Cokernel Surjectivity and Principal-Open Propagation of Universal Injectivity

`PaperLib.AlgebraicGeometry.Stack.ArtinModuli.OpenSmoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/ArtinModuli/OpenSmoothness.lean) · 20 public theorems · 2 definitions · 583 lines

In Artin's representability and openness-of-versality theorems, propagating formal smoothness from a point `p ∈ Spec(B)` to an open neighborhood reduces to two constructibility principles for finitely presented tangent-obstruction modules over `B`:

1. For any `B`-linear map `u : P →ₗ[B] Q` into a finitely generated `B`-module `Q`, the stalk surjectivity locus `u.surjectiveLocus ⊆ Spec(B)` equals `(Module.support B (Q ⧸ range u))ᶜ`, is Zariski open, and propagates from `p` to universal tensor surjectivity of `u.rTensor M` over all `Localization.Away f`-modules `M` for some `f ∉ p.asIdeal`.
2. For any `B`-linear map `v : Q' →ₗ[B] N` from a finitely generated `B`-module `Q'` into a flat finitely presented `B`-module `N`, universal tensor injectivity of `v.rTensor M` over all `Localization.AtPrime p.asIdeal`-modules `M` implies flatness and projectivity of `coker(v_p)`, producing a `B_p`-linear retraction that spreads out to a `Localization.Away f`-linear retraction and universal tensor injectivity over all `Localization.Away f`-modules `M`.

**Main declarations**

- `LinearMap.surjectiveLocus`, `LinearMap.surjectiveLocus_eq_compl_support_coker`, `LinearMap.isOpen_surjectiveLocus`, `LinearMap.exists_away_surjective_of_mem_surjectiveLocus`, `LinearMap.localizedTensorEquiv`, and `LinearMap.exists_away_surjective_rTensor_of_mem_surjectiveLocus`.
- `LinearMap.exists_retraction_away_of_retraction_atPrime`, `LinearMap.exists_away_injective_rTensor_of_retraction_atPrime`, `LinearMap.flat_of_exact_of_forall_rTensor_injective`, `LinearMap.exists_retraction_of_flat_of_finitePresentation`, and `LinearMap.exists_away_injective_rTensor_of_forall_atPrime_injective`.
- `AlgebraicGeometry.isUnit_two_mul_X_quotient_X_sq_sub_one`, `AlgebraicGeometry.nontrivial_primeSpectrum_quotient_X_sq_sub_one`, `AlgebraicGeometry.surjectiveLocus_two_mul_X_quotient_X_sq_sub_one_eq_univ`, and `AlgebraicGeometry.nonempty_and_ne_univ_surjectiveLocus_int_quotient_X_sq_sub_one`.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Artin 1974](https://doi.org/10.1007/bf01390174), *Versal deformations and algebraic stacks*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Grothendieck 1965](https://doi.org/10.1007/bf02684322), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Seconde partie*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Coarse Étale Sheaves, Homotopy-Cartesian `π₀` Squares, and Closed Support

`PaperLib.AlgebraicGeometry.Stack.CoarseSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/CoarseSheaf.lean) · 12 public theorems · 18 definitions · 1,470 lines

This module develops the big-étale coarse sheaf `π₀(𝒴)` of a stack over `Scheme.{u}`, proves that fully faithful morphisms of stacks induce homotopy-cartesian `π₀` squares, characterizes reduced support of closed subschemes, and establishes the pointwise `k`-point support criterion over algebraically closed fields:

1. **Groupoid `π₀` and homotopy pullback squares**: `CategoryTheory.CatPi0`, `CategoryTheory.GrpdPi0PullbackObj`, `CategoryTheory.toGrpdPi0Pullback`, and `CategoryTheory.isEquivalence_toGrpdPi0Pullback_of_fullyFaithful`.
2. **Big étale coarse sheaf `π₀(𝒴)` and cartesian squares for fully faithful stack morphisms**: `TauCeti.AlgebraicGeometry.coarseEtaleSheaf`, `TauCeti.AlgebraicGeometry.coarseEtaleSheafMap`, `TauCeti.AlgebraicGeometry.toCoarseEtaleSheaf`, `TauCeti.AlgebraicGeometry.coarseEtaleSheafDiscreteIso`, `TauCeti.AlgebraicGeometry.IsFullyFaithfulStackMorphism`, `TauCeti.AlgebraicGeometry.StackPi0PullbackObj`, `TauCeti.AlgebraicGeometry.toStackPi0PullbackApp`, `TauCeti.AlgebraicGeometry.isEquivalence_toStackPi0PullbackApp_of_isFullyFaithful`.
3. **Reduced support of closed subschemes and algebraically closed pointwise criterion**: `AlgebraicGeometry.reducedSubscheme`, `AlgebraicGeometry.reducedSubschemeι`, `AlgebraicGeometry.IsSchemeSupportedIn`, `AlgebraicGeometry.isSchemeSupportedIn_iff_range_subset`, `AlgebraicGeometry.isSchemeSupportedIn_of_algClosed_pointwise`, and separation witnesses (`AlgebraicGeometry.isSchemeSupportedIn_origin_affineLine`, `AlgebraicGeometry.not_isSchemeSupportedIn_affineLine_origin`).

**Main declarations**

- `CategoryTheory.CatPi0`, `CategoryTheory.GrpdPi0PullbackObj`, `CategoryTheory.toGrpdPi0Pullback`, `CategoryTheory.isEquivalence_toGrpdPi0Pullback_of_fullyFaithful`
- `TauCeti.AlgebraicGeometry.coarseEtaleSheaf`, `TauCeti.AlgebraicGeometry.coarseEtaleSheafMap`, `TauCeti.AlgebraicGeometry.toCoarseEtaleSheaf`, `TauCeti.AlgebraicGeometry.coarseEtaleSheafDiscreteIso`
- `TauCeti.AlgebraicGeometry.IsFullyFaithfulStackMorphism`, `TauCeti.AlgebraicGeometry.StackPi0PullbackObj`, `TauCeti.AlgebraicGeometry.toStackPi0PullbackApp`, `TauCeti.AlgebraicGeometry.isEquivalence_toStackPi0PullbackApp_of_isFullyFaithful`
- `AlgebraicGeometry.reducedSubscheme`, `AlgebraicGeometry.reducedSubschemeι`, `AlgebraicGeometry.IsSchemeSupportedIn`, `AlgebraicGeometry.isSchemeSupportedIn_iff_range_subset`, `AlgebraicGeometry.isSchemeSupportedIn_of_algClosed_pointwise`
- `AlgebraicGeometry.isSchemeSupportedIn_origin_affineLine`, `AlgebraicGeometry.not_isSchemeSupportedIn_affineLine_origin`

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Keel & Mori 1997](https://doi.org/10.2307/2951828), *Quotients by Groupoids*; [Alper 2013](https://doi.org/10.5802/aif.2833), *Good moduli spaces for Artin stacks*


### Finite-Type Unramified Cohen Ring Presentations for Artin Approximation

`PaperLib.AlgebraicGeometry.Stack.CohenRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/CohenRing.lean) · 6 public theorems · 11 definitions · 589 lines

This module packages the finite-type unramified Cohen ring presentation `(Λ₁, V, Λ)` for any finite field `k` of prime characteristic `p = ringChar k` on top of `PaperLib.UnramifiedCohenRing`:

- `base` (`Λ₁`): a finite-type `ℤ`-domain of characteristic `0` with `base ⧸ (p) ≃+* k`,
- `dvr` (`V = (base)_(p)`): an unramified discrete valuation ring with uniformizer `p` and residue field `k`,
- `ring` (`Λ = V̂`): its `(p)`-adic completion, forming a `PaperLib.UnramifiedCohenRing k`.

**Main declarations**

- `PaperLib.UnramifiedCohenRing.existsUnique_hom_artinLocalAlg`: unique lifting from any unramified Cohen ring `C` of a perfect field `k` to any object of `ArtinLocalAlg.{0, u} ℤ k`.
- `PaperLib.AlgebraicGeometry.Stack.FiniteTypeCohenRing`: finite-type `(Λ₁, V, Λ)` presentation extending `PaperLib.UnramifiedCohenRing.{u, u} k`.
- `PaperLib.AlgebraicGeometry.Stack.mkFiniteTypeCohenRing`: canonical construction of `FiniteTypeCohenRing k` for any finite field `k`.
- `PaperLib.AlgebraicGeometry.Stack.FiniteTypeCohenRing.charZeroDVR`, `PaperLib.AlgebraicGeometry.Stack.FiniteTypeCohenRing.irreducible_ringChar_dvr`: derived characteristic-zero and uniformizer properties on `C.dvr`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Artin 1974](https://doi.org/10.1007/bf01390174), *Versal deformations and algebraic stacks*; [Artin 1969](https://doi.org/10.1007/bf02684596), *Algebraic approximation of structures over complete local rings*


### Discrete Pseudofunctors, Sheaves of Sets, and Representable Scheme Stacks

`PaperLib.AlgebraicGeometry.Stack.Discrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/Discrete.lean) · 57 public theorems · 14 definitions · 956 lines

Every contravariant set-valued presheaf `P : Cᵒᵖ ⥤ Type w` embeds into the `2`-category of category-valued pseudofunctors `LocallyDiscrete Cᵒᵖ ⥤ᵖ Cat.{w, w}` by viewing each section set `P(S)` as the discrete category `Discrete (P.obj (op S))` whose only morphisms are identities. Over the big category `Scheme.{u}` of schemes, composing with canonical object-universe lifting lands in `TauCeti.AlgebraicGeometry.SchPseudofunctor.{u}` (`LocallyDiscrete Scheme.{u}ᵒᵖ ⥤ᵖ Cat.{u, u + 1}`), placing representable functors of points `Hom_Sch(-, X)` in the exact ambient carrier of scheme prestacks and stacks.

**Main declarations**

- `PaperLib.CategoryTheory.Presheaf.discretePseudofunctor`: the discrete `Cat.{w, w}`-valued pseudofunctor associated to a presheaf `P : Cᵒᵖ ⥤ Type w`, with strong functoriality `PaperLib.CategoryTheory.Presheaf.discretePseudofunctorMap`.
- `PaperLib.CategoryTheory.Pseudofunctor.instIsDiscreteDescentData`: discrete-category instance on `F.DescentData f` whenever all fiber categories of `F` are discrete, together with the canonical bijection `PaperLib.CategoryTheory.Presheaf.discretePseudofunctorDescentDataEquiv` onto compatible families `Subtype (Presieve.Arrows.Compatible P f)`.
- `PaperLib.CategoryTheory.Presheaf.isPrestackFor_discretePseudofunctor_iff`, `PaperLib.CategoryTheory.Presheaf.isStackFor_discretePseudofunctor_iff`, `PaperLib.CategoryTheory.Presheaf.isPrestack_discretePseudofunctor_iff`, `PaperLib.CategoryTheory.Presheaf.isStack_discretePseudofunctor_iff`, `PaperLib.CategoryTheory.Presheaf.isStack_discretePseudofunctor_iff_isSheaf`: the presieve-level and site-level prestack–separated and stack–sheaf equivalences for `discretePseudofunctor P`.
- `PaperLib.CategoryTheory.uliftCatFunctor`: universe-lifting functor `Cat.{v, u} ⥤ Cat.{v, max u w}` via `ULift`.
- `PaperLib.AlgebraicGeometry.presheafSchPseudofunctor`, `PaperLib.AlgebraicGeometry.presheafSchPseudofunctorMap`, `PaperLib.AlgebraicGeometry.schemeSchPseudofunctor`, `PaperLib.AlgebraicGeometry.schemeSchPseudofunctorMap`: universe-lifted discrete scheme pseudofunctors and representable scheme stacks in `SchPseudofunctor.{u}`, together with their fiber equivalences and complete prestack/stack dictionary.
- `PaperLib.AlgebraicGeometry.instIsStackSchemeSchPseudofunctor`, `PaperLib.AlgebraicGeometry.isStack_schemeSchPseudofunctor_fpqcTopology`, `PaperLib.AlgebraicGeometry.isStack_schemeSchPseudofunctor_fppfTopology`, `PaperLib.AlgebraicGeometry.isStack_schemeSchPseudofunctor_etaleTopology`, `PaperLib.AlgebraicGeometry.isStack_schemeSchPseudofunctor_zariskiTopology`: subcanonical and big scheme-site stack theorems for representable scheme pseudofunctors.
- `PaperLib.TopologicalSpace.Opens.boolConstPresheaf`, `PaperLib.TopologicalSpace.Opens.not_isPrestack_discretePseudofunctor_boolConstPresheaf`, `PaperLib.TopologicalSpace.Opens.boolConstFuncPresheaf`, `PaperLib.TopologicalSpace.Opens.isPrestack_discretePseudofunctor_boolConstFuncPresheaf`, `PaperLib.TopologicalSpace.Opens.not_isStack_discretePseudofunctor_boolConstFuncPresheaf`: `[Nontrivial]` open-set site witnesses separating arbitrary discrete pseudofunctors, prestacks, and stacks.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### De Rham Prestacks, Nil-Isomorphisms, and Formal Completions

`PaperLib.AlgebraicGeometry.Stack.FormalCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/FormalCompletion.lean) · 111 public theorems · 43 definitions · 1,220 lines

For a commutative ring `R`, its reduced quotient `R_red := R ⧸ nilradical R` is the universal reduced commutative ring receiving a homomorphism from `R`. Passing to `R ↦ R_red` defines an idempotent endofunctor `reducedQuotientFunctor : CommRingCat.{u} ⥤ CommRingCat.{u}` with canonical quotient natural transformation `reducedQuotientProj : 𝟭 CommRingCat ⟶ reducedQuotientFunctor` that is an isomorphism on `R` if and only if `R` is reduced.

**Main declarations**

- `AlgebraicGeometry.reducedQuotientFunctor`, `AlgebraicGeometry.reducedQuotientProj`, `AlgebraicGeometry.instIsReducedReducedQuotient`, `AlgebraicGeometry.isIso_reducedQuotientProj_iff`, `AlgebraicGeometry.reducedQuotientIdemIso`.
- `AlgebraicGeometry.deRhamPrestack`, `AlgebraicGeometry.deRhamMap`, `AlgebraicGeometry.deRhamFunctor`, `AlgebraicGeometry.deRhamUnit`, `AlgebraicGeometry.deRhamUnit_naturality`, `AlgebraicGeometry.deRhamIdemIso`, `AlgebraicGeometry.deRhamGrpdStack`, `AlgebraicGeometry.deRhamGrpdMap`, `AlgebraicGeometry.deRhamGrpdUnit`, `AlgebraicGeometry.deRhamGrpdIdemIso`.
- `AlgebraicGeometry.FiberPair`, `AlgebraicGeometry.prestackFiberProduct`, `AlgebraicGeometry.prestackFiberProductFst`, `AlgebraicGeometry.prestackFiberProductSnd`, `AlgebraicGeometry.prestackFiberProduct_comm`, `AlgebraicGeometry.prestackFiberProductMap`, `AlgebraicGeometry.isPullback_prestackFiberProduct`, `AlgebraicGeometry.deRhamPrestackFiberProductIso`.
- `AlgebraicGeometry.formalCompletion`, `AlgebraicGeometry.formalCompletionFst`, `AlgebraicGeometry.formalCompletionSnd`, `AlgebraicGeometry.formalCompletionLift`, `AlgebraicGeometry.formalCompletionSquareMap`, `AlgebraicGeometry.formalCompletionMapLeft`, `AlgebraicGeometry.formalCompletionFiberProductIso`, `AlgebraicGeometry.formalCompletionFiberProductCommIso`.
- `AlgebraicGeometry.IsNilIsomorphism`, `AlgebraicGeometry.isNilIsomorphism_iff`, `AlgebraicGeometry.isNilIsomorphism_iff_bijective_of_isReduced`, `AlgebraicGeometry.isNilIsomorphism_of_isIso`, `AlgebraicGeometry.isNilIsomorphism_comp`, `AlgebraicGeometry.isNilIsomorphism_formalCompletionLift`, `AlgebraicGeometry.formalCompletionIsoOfNilIso`, `AlgebraicGeometry.formalCompletionCongrOfNilIso`.
- `AlgebraicGeometry.pointPrestack`, `AlgebraicGeometry.affineLinePrestack`, `AlgebraicGeometry.firstOrderDisk`, `AlgebraicGeometry.zeroSectionDisk`, `AlgebraicGeometry.infinitesimalJetPrestack`, `AlgebraicGeometry.zeroSectionJet`, `AlgebraicGeometry.infinitesimalJetUnitIso`, `AlgebraicGeometry.isIso_zeroSectionJet_iff`, `AlgebraicGeometry.formalCompletionZeroSectionJetIso`, `AlgebraicGeometry.exists_isNilIsomorphism_not_isIso`, `AlgebraicGeometry.exists_not_isNilIsomorphism`.

**Sources**: [Gaitsgory & Rozenblyum 2017](https://doi.org/10.1090/surv/221.1), *A Study in Derived Algebraic Geometry*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Berthelot & Ogus 1983](https://doi.org/10.1007/bf01389319), *F-isocrystals and de Rham cohomology. I*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Stacks in Groupoids, Maximal Groupoid Cores, and Local Sub-Pseudofunctors

`PaperLib.AlgebraicGeometry.Stack.Groupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/Groupoid.lean) · 36 public theorems · 12 definitions · 1,042 lines

Let `C` be a category and `F : LocallyDiscrete Cᵒᵖ ⥤ᵖ Cat.{v', u'}` be a contravariant category-valued pseudofunctor on `C`. Mathlib's `Pseudofunctor.IsPrestack` and `Pseudofunctor.IsStack` express descent of morphisms and effective descent of objects with respect to a Grothendieck topology `J` on `C`, without requiring the fiber categories `F.obj X` to be groupoids.

**Main declarations**

- `PaperLib.CategoryTheory.Pseudofunctor.IsInGroupoids`, `IsPrestackInGroupoids`, `IsStackInGroupoids`
- `PaperLib.CategoryTheory.Pseudofunctor.corePseudofunctor`, `PaperLib.CategoryTheory.Pseudofunctor.coreInclusion`
- `PaperLib.CategoryTheory.Pseudofunctor.IsPrestack.of_le`, `IsStack.of_le`, `IsPrestackInGroupoids.of_le`, `IsStackInGroupoids.of_le`
- `PaperLib.CategoryTheory.Pseudofunctor.instIsPrestackBot`, `instIsStackBot`, `instIsGroupoidDescentData`, `isIso_iff_of_sieve_mem`
- `PaperLib.CategoryTheory.Pseudofunctor.instIsInGroupoidsCorePseudofunctor`, `instIsPrestackCorePseudofunctor`, `instIsStackCorePseudofunctor`, `isInGroupoids_iff_forall_full_coreInclusion`, `isInGroupoids_iff_forall_isEquivalence_coreInclusion`
- `PaperLib.CategoryTheory.Pseudofunctor.ObjectProperty.IsLocal`, `instIsPrestackFullsubcategory`, `instIsStackFullsubcategory`, `isLocal_of_isStack_fullsubcategory`, `isLocal_iff_isStack_fullsubcategory`, `isLocal_toGrothendieck_iff`
- `PaperLib.CategoryTheory.Pseudofunctor.constBoolCatPseudofunctor`, `opensBoolFnPseudofunctor`, `opensBoolAllTrueProp`, `opensBoolConstProp`

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Deligne & Mumford 1969](https://doi.org/10.1007/bf02684599), *The irreducibility of the space of curves of given genus*


### Classifying Groupoids, Action Groupoids, and 2-Fiber Products

`PaperLib.AlgebraicGeometry.Stack.GroupoidTwoFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/GroupoidTwoFiber.lean) · 21 public theorems · 9 definitions · 458 lines

This module develops classifying groupoid functoriality (`SingleObj.mapHom`), action groupoids $[X/G]$ (`PaperLib.AlgebraicGeometry.ActionGrpd`), conjugation action groupoids $[G/G]$ (`PaperLib.AlgebraicGeometry.conjActionGrpd`) with their canonical equivalence to `CategoryTheory.InertiaCat (SingleObj G)`, and weak 2-fiber products (iso-comma categories) $C \times_E^{(2)} D$ (`PaperLib.AlgebraicGeometry.GrpdTwoFiber`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.ActionGrpd`: action groupoid $[X/G]$ of a left action $G \curvearrowright X$, with groupoid structure `ActionGrpd.instGroupoid`.
- `PaperLib.AlgebraicGeometry.conjActionGrpd`: conjugation action groupoid $[G/G]$ in `Grpd`.
- `PaperLib.AlgebraicGeometry.conjActionGrpdMap`: induced functor $[H/H] \to [G/G]$ for $\varphi : H \to G$.
- `PaperLib.AlgebraicGeometry.classifyingToConjGrpd`: identity-loop functor $\mathsf{B}G \to [G/G]$.
- `PaperLib.AlgebraicGeometry.GrpdTwoFiber`: weak 2-fiber product (iso-comma category) $C \times_E^{(2)} D$, with groupoid structure `GrpdTwoFiber.instGroupoid`.

**Main results**

- `PaperLib.AlgebraicGeometry.singleObjMapHom_faithful`, `PaperLib.AlgebraicGeometry.full_singleObjMapHom_iff`, `PaperLib.AlgebraicGeometry.not_full_singleObjMapHom_of_ne_top`, `PaperLib.AlgebraicGeometry.not_full_singleObjMapHom_bot_zmod2`: faithfulness and fullness characterization for subgroup inclusions $\mathsf{B}H \to \mathsf{B}G$.
- `PaperLib.AlgebraicGeometry.conjActionGrpdEquivInertia`: equivalence $[G/G] \simeq \mathrm{Inertia}(\mathsf{B}G)$.
- `PaperLib.AlgebraicGeometry.classifyingTwoFiberPointEquivCoset`: equivalence $\mathsf{B}H \times_{\mathsf{B}G}^{(2)} \mathrm{pt} \simeq G/H$ as discrete groupoids.
- `PaperLib.AlgebraicGeometry.conjActionTwoFiberPointEquivClassifying`: equivalence $[H/H] \times_{[G/G]}^{(2)} \mathsf{B}G \simeq \mathsf{B}H$.

**Literature-linked results**

- *theorem, exact match* — Faithfulness/fullness of subgroup classifying functors, `[G/G] ≃ Inertia(BG)`, `BH ×_{BG}^{(2)} pt ≃ G/H`, and `[H/H] ×_{[G/G]}^{(2)} BG ≃ BH`. (27 declarations; Olsson 2016; Mac Lane 1971; Laumon & Moret-Bailly 2000)

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*


### Automorphism Group Sheaves, the Inertia Stack, and Rigidity

`PaperLib.AlgebraicGeometry.Stack.Inertia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/Inertia.lean) · 46 public theorems · 18 definitions · 969 lines

For a category $D$, the *inertia category* $\mathrm{Inertia}(D)$ (`CategoryTheory.InertiaCat D`) has objects $(x, g)$ with $x \in D$ and $g \in \mathrm{Aut}_D(x)$, and morphisms $\phi : (x, g) \to (y, h)$ given by arrows $\phi : x \to y$ satisfying $g \mathbin{;} \phi = \phi \mathbin{;} h$. Applying $\mathrm{Inertia}(-)$ fiberwise to a category-valued pseudofunctor $\mathcal{F}$ yields the *inertia pseudofunctor* $\mathcal{I}_{\mathcal{F}}$ (`CategoryTheory.Pseudofunctor.inertiaPseudofunctor`), equipped with its forgetful strong transformation $\pi_{\mathcal{F}} : \mathcal{I}_{\mathcal{F}} \to \mathcal{F}$ (`CategoryTheory.Pseudofunctor.inertiaForget`) and identity section $e_{\mathcal{F}} : \mathcal{F} \to \mathcal{I}_{\mathcal{F}}$ (`CategoryTheory.Pseudofunctor.inertiaIdSection`). For $x \in \mathcal{F}(S)$, automorphisms of pullbacks $p^* x$ form the contravariant group presheaf $\underline{\mathrm{Aut}}_{\mathcal{F}}(x) : (\mathcal{C}/S)^{\mathrm{op}} \to \mathrm{Grp}$ (`CategoryTheory.Pseudofunctor.autPresheaf`), which is a $(J/S)$-sheaf of groups (`autSheaf`) when $\mathcal{F}$ is a prestack. We prove groupoid, prestack, and stack permanence for $\mathcal{I}_{\mathcal{F}}$, the `List.TFAE` rigidity criterion on groupoid fibers, and exhibit `[Nontrivial]` non-rigid (`constSingleObjPseudofunctor`) and rigid (`Discrete Bool`) witnesses.

**Main declarations**

- `CategoryTheory.InertiaCat`, `CategoryTheory.InertiaCat.Hom`, `CategoryTheory.InertiaCat.isoMk`, `CategoryTheory.InertiaCat.forget`, `CategoryTheory.InertiaCat.idSection`, `CategoryTheory.InertiaCat.map`, `CategoryTheory.InertiaCat.mapNatTrans`, `CategoryTheory.InertiaCat.mapNatIso`: the inertia category and its 2-functoriality.
- `CategoryTheory.Pseudofunctor.LocallyDiscreteOpToCat.pullAut`, `CategoryTheory.Pseudofunctor.autPresheaf`, `CategoryTheory.Pseudofunctor.autPresheafObjAutEquiv`, `CategoryTheory.Pseudofunctor.isSheaf_autPresheaf`, `CategoryTheory.Pseudofunctor.autSheaf`.
- `CategoryTheory.Pseudofunctor.inertiaPseudofunctor`, `CategoryTheory.Pseudofunctor.inertiaForget`, `CategoryTheory.Pseudofunctor.inertiaIdSection`.
- `CategoryTheory.InertiaCat.instIsGroupoid`, `CategoryTheory.Pseudofunctor.instIsGroupoidInertiaPseudofunctorObj`, `CategoryTheory.Pseudofunctor.isPrestackFor_inertiaPseudofunctor`, `CategoryTheory.Pseudofunctor.instIsPrestackInertiaPseudofunctor`, `CategoryTheory.Pseudofunctor.isStackFor_inertiaPseudofunctor`, `CategoryTheory.Pseudofunctor.instIsStackInertiaPseudofunctor`.
- `CategoryTheory.InertiaCat.isEquivalence_forget_iff_forall_subsingleton_aut`, `CategoryTheory.InertiaCat.rigidity_tfae`, `CategoryTheory.Pseudofunctor.fiber_rigidity_tfae`.
- `CategoryTheory.singleObjAutMulEquiv`, `CategoryTheory.Pseudofunctor.constSingleObjPseudofunctor`, `CategoryTheory.Pseudofunctor.isStack_bot_inertia_constSingleObj`, `CategoryTheory.Pseudofunctor.not_isEquivalence_inertiaForget_constSingleObj`, `CategoryTheory.Pseudofunctor.not_isEquivalence_inertiaForget_constSingleObj_zmod2`, `CategoryTheory.InertiaCat.isEquivalence_forget_discrete_bool`.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Abramovich, Graber & Vistoli 2008](https://doi.org/10.1353/ajm.0.0017), *Gromov-Witten theory of Deligne-Mumford stacks*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*; [Keel & Mori 1997](https://doi.org/10.2307/2951828), *Quotients by Groupoids*


### The Keel–Mori Coarse Moduli Space Theorem, Base Cases, and Infinite-Stabilizer Obstructions

`PaperLib.AlgebraicGeometry.Stack.KeelMori` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/KeelMori.lean) · 45 public theorems · 23 definitions · 1,255 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

This module states the Keel–Mori coarse moduli space theorem for algebraic stacks with finite inertia as a literature megatheorem (`PaperLib.AlgebraicGeometry.keel_mori_coarse_moduli_space`), derives its separatedness, uniqueness, and scheme-universal-property corollaries, and proves under standard Lean axioms:

1. **Base cases**: schemes (`𝔸¹_ℚ`), algebraic spaces, and finite-group affine action prestacks `[Spec A / G]` (including the non-fine witness `[𝔸¹_ℚ / (ℤ/2ℤ)]`).
2. **Sharpness counterexamples (`B𝔾_m` and `[𝔸¹/𝔾_m]`)**: `PaperLib.AlgebraicGeometry.invertibleSheafStack` (`B𝔾_m`) has infinite stabilizer `ℚˣ` at `𝒪_{Spec ℚ}` and fails `HasFiniteInertia` / `HasFiniteDiagonal`; `PaperLib.AlgebraicGeometry.lineBundleSectionStack` (`[𝔸¹/𝔾_m]`) has infinite stabilizer at the origin, fails `HasFiniteInertia`, admits no separated coarse moduli algebraic space, and admits no coarse moduli scheme (even non-separated).

**Megatheorems (literature results taken as axioms)**

- `keel_mori_coarse_moduli_space` — Keel–Mori coarse moduli space theorem [Keel & Mori 1997; Rydh 2013]

**Main definitions**

- Affine action groupoids `[Spec A / G]`: `PaperLib.AlgebraicGeometry.AffineActionObj`, `PaperLib.AlgebraicGeometry.instGroupoidAffineActionObj`, `PaperLib.AlgebraicGeometry.AffineActionObj.toIso`, `PaperLib.AlgebraicGeometry.affineActionPullback`, `PaperLib.AlgebraicGeometry.affineActionPrestack`, `PaperLib.AlgebraicGeometry.instIsInGroupoidsAffineActionPrestack`, `PaperLib.AlgebraicGeometry.isoClassPresheafAffineActionPrestackIso`, `PaperLib.AlgebraicGeometry.affineActionToQuotient`.
- Classifying stack `B𝔾_m` of invertible sheaves: `PaperLib.AlgebraicGeometry.unitInvertibleSheaf`, `PaperLib.AlgebraicGeometry.invertiblePullbackId`, `PaperLib.AlgebraicGeometry.invertiblePullbackComp`, `PaperLib.AlgebraicGeometry.invertibleSheafStack`, `PaperLib.AlgebraicGeometry.instIsInGroupoidsInvertibleSheafStack`, `PaperLib.AlgebraicGeometry.invertibleSheafStack.trivialObj`, `PaperLib.AlgebraicGeometry.autInvertibleSheafStackTrivialMulEquiv`.
- Quotient stack `[𝔸¹/𝔾_m]` of line bundles with global sections: `PaperLib.AlgebraicGeometry.LineBundleSection`, `PaperLib.AlgebraicGeometry.LineBundleSectionIso`, `PaperLib.AlgebraicGeometry.instGroupoidLineBundleSection`, `PaperLib.AlgebraicGeometry.LineBundleSectionIso.toIso`, `PaperLib.AlgebraicGeometry.lineBundleSectionPullback`, `PaperLib.AlgebraicGeometry.lineBundleSectionPullbackId`, `PaperLib.AlgebraicGeometry.lineBundleSectionPullbackComp`, `PaperLib.AlgebraicGeometry.lineBundleSectionStack`, `PaperLib.AlgebraicGeometry.instIsInGroupoidsLineBundleSectionStack`, `PaperLib.AlgebraicGeometry.lineBundleSectionStack.ofGlobalSection`, `PaperLib.AlgebraicGeometry.pullbackOfGlobalSectionIso`, `PaperLib.AlgebraicGeometry.ofGlobalSectionMulUnitIso`, `PaperLib.AlgebraicGeometry.autLineBundleSectionZeroMulEquiv`.

**Main results**

- Megatheorem and corollaries: `PaperLib.AlgebraicGeometry.keel_mori_coarse_moduli_space`, `PaperLib.AlgebraicGeometry.keel_mori_separated_of_finite_diagonal`, `PaperLib.AlgebraicGeometry.keel_mori_separated_deligneMumford`, `PaperLib.AlgebraicGeometry.keel_mori_unique_coarse_moduli_space`, `PaperLib.AlgebraicGeometry.keel_mori_scheme_universal_property`.
- Base cases (under standard Lean axioms): `PaperLib.AlgebraicGeometry.exists_coarseModuliAlgSpace_discrete_yoneda`, `PaperLib.AlgebraicGeometry.exists_separated_coarseModuliAlgSpace_discrete_yoneda`, `PaperLib.AlgebraicGeometry.exists_separated_coarseModuliAlgSpace_affineLine_rat`, `PaperLib.AlgebraicGeometry.exists_coarseModuliAlgSpace_discrete_of_isAlgebraicSpace`, `PaperLib.AlgebraicGeometry.finite_aut_affineActionPrestack`, `PaperLib.AlgebraicGeometry.isCoarseModuli_affineActionPrestack_of_finite`, `PaperLib.AlgebraicGeometry.coarseModuli_not_fine_affineActionPrestack_ratPoly_zmod2`.
- Infinite-stabilizer sharpness counterexamples (under standard Lean axioms): `PaperLib.AlgebraicGeometry.infinite_aut_invertibleSheafStack_rat`, `PaperLib.AlgebraicGeometry.not_hasFiniteInertia_invertibleSheafStack`, `PaperLib.AlgebraicGeometry.not_hasFiniteDiagonal_invertibleSheafStack`, `PaperLib.AlgebraicGeometry.infinite_aut_lineBundleSectionStack_zero_rat`, `PaperLib.AlgebraicGeometry.not_hasFiniteInertia_lineBundleSectionStack`, `PaperLib.AlgebraicGeometry.not_hasFiniteDiagonal_lineBundleSectionStack`, `PaperLib.AlgebraicGeometry.ne_isoClass_zero_one_lineBundleSectionStack`, `PaperLib.AlgebraicGeometry.not_exists_separated_coarseModuliAlgSpace_lineBundleSectionStack`, `PaperLib.AlgebraicGeometry.not_injective_app_spec_algClosed_of_scheme`, `PaperLib.AlgebraicGeometry.not_exists_coarseModuliScheme_lineBundleSectionStack`.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Keel & Mori 1997](https://doi.org/10.2307/2951828), *Quotients by Groupoids*; [Rydh 2013](https://doi.org/10.1090/s1056-3911-2013-00615-3), *Existence and properties of geometric quotients*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*


### Picard, Grothendieck Quot/Hilbert, and Fogarty Moduli Representability Pillars

`PaperLib.AlgebraicGeometry.Stack.PicardQuot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/PicardQuot.lean) · 66 public theorems · 22 definitions · 1,330 lines

Flags: **2 megatheorems** (stated, not proved) · 7 results depend on megatheorems

Three classical representability pillars on `Scheme.{u}` and `Spaces.IsAlgebraicSpace`, with (under standard Lean axioms) moduli functors, base cases, and sharpness counterexamples:

- Pillar 1 (`raynaud_artin_picard_representable`) and Pillar 2 (`grothendieck_quot_representable`) are `megatheorem` pillars accompanied by `@[megatheorem_corollary]` corollaries (Raynaud–Artin Picard representability and Grothendieck Quot/Hilbert representability).
- Pillar 3 (`fogarty_hilb_points_smooth`) is proved under standard Lean axioms via `FogartySmoothness` (Fogarty smoothness of `Hilb^n` of a smooth quasi-projective surface).

**Megatheorems (literature results taken as axioms)**

- `raynaud_artin_picard_representable` — Raynaud–Artin representability of the relative Picard functor [Artin 2015; Raynaud 1970; Bosch, Lütkebohmert & Raynaud 1990]
- `grothendieck_quot_representable` — Grothendieck's Quot scheme representability theorem [Altman & Kleiman 1980; Huybrechts & Lehn 2010]

**Main definitions**

- Relative representability: `overPresheafOfHom`, `overPresheafOfHomYonedaIso`, `IsRepresentedBySchemeOver`, `IsRepresentedByAlgSpaceOver`.
- Pillar 1: `IsCohomologicallyFlatInDimZero`, `relativePicardPresheafType`.
- Pillar 2: `IsRelativelyFlat`, `twistSheaf`, `twistSheafCongr`, `pullbackTwistSheafIso`, `HasHilbertPolynomialOverField`, `HasFiberwiseHilbertPolynomial`, `quotSetoid`, `overPullbackMap`, `pullbackQuotHom`, `quotPullbackHom`, `quotPullback`, `quotFunctorMap`, `quotFunctor`, `hilbFunctor`.
- Pillar 3: `IsFiniteFlatLengthNSubscheme`, `hilbPointsFunctor`.

**Main results**

- Relative representability: `IsRepresentedBySchemeOver.toIsRepresentedByAlgSpaceOver`.
- Pillar 1: `isCohomologicallyFlatInDimZero_id`, `isCohomologicallyFlatInDimZero_of_isIso_appTop`, `isCohomologicallyFlatInDimZero_of_geometricallyReduced_of_geometricallyConnected`, `raynaud_artin_picard_representable`, `exists_picard_algSpace_of_proper_flat`, `exists_picard_scheme_of_projective_field`, `isDeligneMumfordStack_discrete_picard`, `subsingleton_relativePicardPresheaf_id`, `isRepresentedBySchemeOver_relativePicard_id`, `isRepresentedByAlgSpaceOver_relativePicard_id`, `isRepresentedBySchemeOver_relativePicard_id_spec_rat`, `isRepresentedBySchemeOver_relativePicard_id_affineLine_rat`, `not_isProper_affineLine_rat`, `not_isCohomologicallyFlatInDimZero_empty_to_spec_rat`.
- Pillar 2: `IsRelativelyFlat.pullback`, `HasFiberwiseHilbertPolynomial.pullback`, `pullback_quot_map_id_coh`, `pullback_quot_map_comp_coh`, `epi_pullbackQuotHom`, `quotPullback_prop`, `quotFunctor_map_id`, `quotFunctor_map_comp`, `grothendieck_quot_representable`, `grothendieck_hilb_representable`, `isProper_quot_of_projective`, `isSeparated_quot_of_projective`, `isDeligneMumfordStack_discrete_quot`, `isSeparated_and_isProper_affine_quotScheme`, `affine_quotZero_iso_spec`, `affine_quotAlgebra_iso_hilb`, `not_isProper_hilbOne_affineLine_rat`.
- Pillar 3: `IsFiniteFlatLengthNSubscheme.comap`, `fogarty_hilb_points_smooth`, `smooth_fogarty_hilb_points`, `isDeligneMumfordStack_discrete_fogarty_hilb_points`, `smoothOfRelativeDimension_zero_hilbZero_spec_field`, `smoothOfRelativeDimension_two_hilbOne_affinePlane`, `smoothOfRelativeDimension_two_hilbOne_affinePlane_rat`, `not_formallySmooth_dualNumber`, `not_smooth_hilbOne_dualNumber_rat`.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Nakajima 1999](https://doi.org/10.1090/ulect/018), *Lectures on Hilbert Schemes of Points on Surfaces*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Raynaud 1970](https://doi.org/10.1007/bf02684651), *Spécialisation du foncteur de Picard*; [Altman & Kleiman 1980](https://doi.org/10.1016/0001-8708(80)90043-2), *Compactifying the Picard scheme*; [Fogarty 1968](https://doi.org/10.2307/2373541), *Algebraic Families on an Algebraic Surface*; [Artin 2015](https://doi.org/10.1515/9781400871230-003), *Algebraization of formal moduli: I*


### Inertia of Quotient Groupoids, Parabolic Correspondences, and Involutive Homotopy Fixed Points

`PaperLib.AlgebraicGeometry.Stack.QuotientInertia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/QuotientInertia.lean) · 81 public theorems · 30 definitions · 1,042 lines

Structural decompositions for action groupoids $[X/G]$, their inertia groupoids, abelian versus non-abelian conjugation loop spaces, double-coset and parabolic correspondences on weak 2-fibers of classifying groupoids, and homotopy fixed points of group involutions $(\mathsf{B}G)^\theta$.

**Main declarations**

- **Action groupoid decomposition**: `actionGrpdAutEquivStabilizer`, `sigmaSingleObjHom`, `sigmaStabilizerToActionGrpd`, `actionOrbitRep`, `actionGrpdToSigmaStabilizer`, `actionGrpdSigmaUnitIso`, `actionGrpdSigmaCounitIso`, `actionGrpdEquivSigmaStabilizer`, `zigzag_iff_nonempty_iso`, `connectedComponentsEquivIsoQuot`.
- **Inertia of quotient groupoids**: `StabilizerPair`, `StabilizerPair.instMulAction`, `StabilizerPair.equivSubtype`, `actionGrpdStabilizerEquivInertia`, `stabilizerToConjGrpd`, `stabilizerToActionGrpd`, `actionGrpdToStabilizer`, `actionGrpdToStabilizer_comp_stabilizerToActionGrpd`, `actionGrpdStabilizerEquivInertia_comp_forget`, `actionGrpdToStabilizer_comp_equivInertia`, `nontrivial_stabilizerPair_perm_fin3`.
- **Abelian loop space & non-abelian obstruction**: `conjActionGrpdEquivProd`, `forall_eq_of_iso_conjActionGrpd_iff_comm`, `conjOrbitQuotient_mul_comm`, `forall_eq_of_iso_conjActionGrpd_int`, `exists_iso_ne_conjActionGrpd_perm_fin3`, `not_forall_eq_of_iso_conjActionGrpd_perm_fin3`.
- **Double-coset & parabolic loop correspondence**: `orbitQuotientHomogeneousEquivDoubleCoset`, `classifyingTwoFiberConnectedComponentsEquivDoubleCoset`, `classifyingTwoFiberIsoClassesEquivDoubleCoset`, `classifyingGrpdMap_comp_classifyingToConjGrpd`, `parabolicLoopIdentitySection_comm`.
- **Involutive homotopy fixed points**: `InvolutionCocycle`, `InvolutionCocycle.instMulAction`, `InvolutionCocycle.equivSubtype`, `TwistedInvolutionGrpd`, `twistedFixedSubgroup`, `twistedFixedSubgroup_eq_stabilizer`, `twistedInvolutionAutEquiv`, `sigmaSingleObjCongr`, `twistedInvolutionGrpdEquivSigma`, `zmod2IdAut`, `nontrivial_orbitQuotient_involutionCocycle_zmod2`, `intInvAut`, `intInvAut_ne_refl`, `intInvCocycle`, `twistedFixedSubgroup_intInvAut_one`, `iso_intInvAut_zero_two`, `not_iso_intInvAut_zero_one`.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Gaitsgory & Rozenblyum 2017](https://doi.org/10.1090/surv/221.1), *A Study in Derived Algebraic Geometry*; [Abramovich, Graber & Vistoli 2008](https://doi.org/10.1353/ajm.0.0017), *Gromov-Witten theory of Deligne-Mumford stacks*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*


### Quotient Prestacks, Stacks Project Reductions, and Rank-One Quiver Representation Stacks

`PaperLib.AlgebraicGeometry.Stack.QuotientStack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/QuotientStack.lean) · 69 public theorems · 64 definitions · 1,489 lines

Under standard Lean axioms, quotient-stack infrastructure over `Scheme.{u}` compatible with `SchPseudofunctor.{u}`, `SchemePresheaf.{u}`, `Spaces.IsAlgebraicSpace`, and `Scheme.fppfTopology`.

**Main declarations**

- `PresheafAction`, `IsEquivariant`, `IsFreeAction`, `IsInvariantSubfunctor`, `IsInvariantSubscheme`, `quotientPresheaf`, `toQuotientPresheaf`, `quotientFppfSheaf`, `toQuotientFppfSheaf`.
- `ActionPrestackObj`, `actionPrestack`, `instIsInGroupoidsActionPrestack`, `autActionPrestackObjMulEquivStabilizer`, `isoClassPresheafActionPrestackIso`, `toActionPrestack`.
- `TwoFiberCat`, `inducedActionPrestackMap`, `ActionFiberPoint`, `actionFiberPresheaf`, `quotientActionFiberToY`, `actionTwoFiberEquivActionPrestack`, `isFreeAction_iff_forall_subsingleton_aut`, `actionPrestackToDiscreteQuotient`, `isEquivalence_actionPrestackToDiscreteQuotient_iff`, `quotientPresheafIsoFppfSheafOfIsAlgebraicSpace`, `HasBaseChangeProperty`, `immersionCheck_iff`, `openImmersionCheck_iff`, `closedImmersionCheck_iff`, `locallyClosedImmersionCheck_iff`, `SaturatedSubprestack`, `invariantSubfunctorOrderIsoSaturatedSubprestack`, `actionPrestackSubfunctorEquivFullsubcategory`.
- `RankOneQuiverRep`, `RankOneQuiverRep.pathMap`, `RankOneQuiverRep.evalRel`, `RankOneQuiverRep.AnnihilatesRel`, `quiverRepStack`, `torusPresheaf`, `quiverRepSpacePresheaf`, `quiverActionToRepStack`, `quiverActionToRepStackFullyFaithful`, `mem_essImage_quiverActionToRepStack_iff`, `isEquivalence_quiverActionToRepStack_of_trivial`, `exists_openCover_mem_essImage_quiverActionToRepStack`.
- `gmPresheaf`, `gmSpacePresheaf`, `affineLinePresheaf`, `isFreeAction_gm_left`, `quotientPresheafGmLeftIsoTerminal`, `not_isFreeAction_gm_affineLine`, `stabilizerGmAffineLineZeroRatMulEquiv`.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Alper 2013](https://doi.org/10.5802/aif.2833), *Good moduli spaces for Artin stacks*; [King 1994](https://doi.org/10.1093/qmath/45.4.515), *Moduli of representations of finite dimensional algebras*; [Artin 1974](https://doi.org/10.1007/bf01390174), *Versal deformations and algebraic stacks*


### Relative Mapping Spaces, Pushout-to-Pullback Duality, and Mapping Prestacks

`PaperLib.AlgebraicGeometry.Stack.RelativeMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/RelativeMapping.lean) · 10 public theorems · 32 definitions · 550 lines

This module develops (proved unconditionally under standard Lean axioms):

1. **Relative mapping spaces in `Type`**: for `i : Y → Z` and `f : N → M`, the fiber product `(Y, Z)^{N, M} = Y^N ×_{Z^N} Z^M` (`PaperLib.AlgebraicGeometry.RelativeMappingSpace`), its global-lift map `ofGlobalLift`, contravariant source pullback `pullSpace`, covariant target pushforward `mapTarget`, identity/empty/coproduct equivalences, and a concrete nontrivial witness over `Bool`.
2. **Pushout-to-pullback mapping equivalences in `Type v`**: evaluation equivalence `(Bool → Y) ≃ Y × Y` (`boolMappingEquiv`), pushout-to-pullback mapping equivalence `(P → Y) ≃ (A → Y) ×_{(S → Y)} (B → Y)` (`pushoutMappingEquiv`), and the induced pullback square `isPullback_mapping_of_isPushout`.
3. **Functor-category mapping prestacks (`C ⥤ Type v`) and `ArrowCorrespondence` bridge**: mapping and relative mapping prestacks `mappingPrestack`, `relativeMappingPrestack`, pointwise products/diagonals/pullbacks, natural isomorphisms for identities, coproducts, `ULift Bool`, and pushout squares, and the contravariant arrow-correspondence bridge carrying pushout squares to pullback squares and restricted arrow cospans to restricted arrow correspondence spans both in `Type v` and in `C ⥤ Type v`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.RelativeMappingSpace`, `PaperLib.AlgebraicGeometry.ofGlobalLift`, `PaperLib.AlgebraicGeometry.pullSpace`, `PaperLib.AlgebraicGeometry.mapTarget`, `PaperLib.AlgebraicGeometry.equivOfIdTarget`, `PaperLib.AlgebraicGeometry.equivOfIdSpace`, `PaperLib.AlgebraicGeometry.equivOfIsEmpty`, `PaperLib.AlgebraicGeometry.sumEquivProd`, `PaperLib.AlgebraicGeometry.sigmaEquivPi`.
- `PaperLib.AlgebraicGeometry.boolMappingEquiv`, `PaperLib.AlgebraicGeometry.pushoutMappingEquiv`.
- `PaperLib.AlgebraicGeometry.mappingPrestack`, `PaperLib.AlgebraicGeometry.relativeMappingPrestack`, `PaperLib.AlgebraicGeometry.relativeMappingPrestackLift`, `PaperLib.AlgebraicGeometry.mappingPrestackPull`, `PaperLib.AlgebraicGeometry.relativeMappingPrestackPull`, `PaperLib.AlgebraicGeometry.prestackProd`, `PaperLib.AlgebraicGeometry.prestackDiag`, `PaperLib.AlgebraicGeometry.prestackPullback`, `PaperLib.AlgebraicGeometry.mappingPrestackConst`, `PaperLib.AlgebraicGeometry.relativeMappingPrestackIdTargetIso`, `PaperLib.AlgebraicGeometry.relativeMappingPrestackIdSpaceIso`, `PaperLib.AlgebraicGeometry.mappingPrestackSumIso`, `PaperLib.AlgebraicGeometry.relativeMappingPrestackSumIso`, `PaperLib.AlgebraicGeometry.mappingPrestackBoolIso`, `PaperLib.AlgebraicGeometry.mappingPrestackPushoutIso`.
- `PaperLib.AlgebraicGeometry.cMapTypeObj`, `PaperLib.AlgebraicGeometry.cMapTypeHom`, `PaperLib.AlgebraicGeometry.cMapTypeCorrSpan`, `PaperLib.AlgebraicGeometry.cMapPrestackObj`, `PaperLib.AlgebraicGeometry.cMapPrestackHom`, `PaperLib.AlgebraicGeometry.cMapPrestackCorrSpan`.

**Main results**

- `PaperLib.AlgebraicGeometry.pullSpace_ofGlobalLift`, `PaperLib.AlgebraicGeometry.mapTarget_ofGlobalLift`, `PaperLib.AlgebraicGeometry.sumEquivProd_ofGlobalLift`, `PaperLib.AlgebraicGeometry.nontrivial_relativeMappingSpace_bool`.
- `PaperLib.AlgebraicGeometry.isPullback_mapping_of_isPushout`.
- `PaperLib.AlgebraicGeometry.mappingPrestackPull_comp_lift`, `PaperLib.AlgebraicGeometry.isPullback_cMapTypeHom_of_isPushout`, `PaperLib.AlgebraicGeometry.isRestricted_cMapTypeCorrSpan`, `PaperLib.AlgebraicGeometry.isPullback_cMapPrestackHom_of_isPushout`, `PaperLib.AlgebraicGeometry.isRestricted_cMapPrestackCorrSpan`.

**Literature-linked results**

- *theorem, close match* — Naturality of global lifts, contravariant pushout-to-pullback mapping squares, and restricted arrow-correspondence transfer in `Type v` and `C ⥤ Type v`. (10 declarations; Olsson 2006; Halpern-Leistner & Preygel 2023; Hall & Rydh 2019; Gaitsgory & Rozenblyum 2017)

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Gaitsgory & Rozenblyum 2017](https://doi.org/10.1090/surv/221.1), *A Study in Derived Algebraic Geometry*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Olsson 2006](https://doi.org/10.1215/s0012-7094-06-13414-2), *Hom-stacks and restriction of scalars*; [Halpern-Leistner & Preygel 2023](https://doi.org/10.1112/s0010437x22007667), *Mapping stacks and categorical notions of properness*; [Hall & Rydh 2019](https://doi.org/10.2140/ant.2019.13.1633), *Coherent Tannaka duality and algebraicity of Hom-stacks*


### Smooth Atlases, Groupoid Stacks, and Artin's Stack Axiom

`PaperLib.AlgebraicGeometry.Stack.SmoothAtlas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/SmoothAtlas.lean) · 54 public theorems · 17 definitions · 920 lines

This module formalizes smooth atlases, groupoid stacks, and Artin's stack axiom over schemes (unconditionally under standard Lean axioms): smooth surjective atlases on `SchemePresheaf` and their étale-local sections, stacks in groupoids (`IsInGroupoids`, `IsStackInGroupoids`, Artin's Axiom `[0]`), isomorphism and automorphism group sheaves on subcanonical sites, diagonal representability, the discrete presheaf embedding (`PaperLib.AlgebraicGeometry.Stack.discreteSchPseudofunctor`) and sheaf--stack dictionary, and the maximal groupoid core (`corePseudofunctor`) on quasi-coherent sheaves (`QuasicoherentSheaf`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.Stack.SmoothAtlas`, `PaperLib.AlgebraicGeometry.Stack.smoothAtlas_iff`: smooth atlases on `SchemePresheaf`.
- `PaperLib.AlgebraicGeometry.Stack.isomPresheafEquiv`, `PaperLib.AlgebraicGeometry.Stack.autGrpPresheaf`, `PaperLib.AlgebraicGeometry.Stack.autGrpPresheafForgetIso`: isomorphism equivalences and automorphism group presheaves for groupoid-valued pseudofunctors (`IsInGroupoids`).
- `PaperLib.AlgebraicGeometry.Stack.SatisfiesArtinStackAxiom`, `PaperLib.AlgebraicGeometry.Stack.totalHomPresheaf`, `PaperLib.AlgebraicGeometry.Stack.HasSchemeRepresentableDiagonal`, `PaperLib.AlgebraicGeometry.Stack.HasAlgSpaceDiagonal`: Artin's stack axiom `[0]`, total morphism presheaves on `Scheme`, and scheme/algebraic-space diagonal representability.
- `PaperLib.AlgebraicGeometry.Stack.liftCat`, `PaperLib.AlgebraicGeometry.Stack.discreteSchPseudofunctor`: universe-lifting functor on `Cat` and the discrete groupoid-valued scheme pseudofunctor (transparent aliases for `PaperLib.CategoryTheory.uliftCatFunctor` and `PaperLib.AlgebraicGeometry.presheafSchPseudofunctor`).
- `PaperLib.AlgebraicGeometry.Stack.coreAutMulEquiv`, `PaperLib.AlgebraicGeometry.Stack.fullyFaithfulAutMulEquiv`, `PaperLib.AlgebraicGeometry.Stack.moduleCatSelfEndMulEquiv`, `PaperLib.AlgebraicGeometry.Stack.unitQuasicoherentSheaf`, `PaperLib.AlgebraicGeometry.Stack.tildeSelfUnitQuasicoherentIso`, `PaperLib.AlgebraicGeometry.Stack.autCoreUnitQuasicoherentSheafMulEquivUnits`: canonical multiplicative identifications culminating in `Aut(𝒪_{Spec R}) ≃* Rˣ` in `corePseudofunctor Descent.qcohPseudofunctor`.

**Main results**

- `PaperLib.AlgebraicGeometry.Stack.smoothAtlas_yoneda_map_iff`, `PaperLib.AlgebraicGeometry.Stack.etaleAtlas_toSmoothAtlas`, `PaperLib.AlgebraicGeometry.Stack.SmoothAtlas.comp_iso`, `PaperLib.AlgebraicGeometry.Stack.SmoothAtlas.yoneda_map_comp`, `PaperLib.AlgebraicGeometry.Stack.exists_smoothAtlas_of_isAlgebraicSpace`: smooth-atlas permanence and existence for algebraic spaces.
- `PaperLib.AlgebraicGeometry.Stack.exists_etale_sections_of_smooth_surjective`, `PaperLib.AlgebraicGeometry.Stack.SmoothAtlas.exists_etale_lifts`, `PaperLib.AlgebraicGeometry.Stack.SmoothAtlas.isLocallySurjective_etale`, `PaperLib.AlgebraicGeometry.Stack.SmoothAtlas.isLocallySurjective_fppf`, `PaperLib.AlgebraicGeometry.Stack.smoothAtlas_and_not_etaleAtlas_affineLine`: étale-local sections of smooth surjective morphisms, étale/fppf local surjectivity, and separation from étale atlases by `𝔸¹_k ⟶ Spec k`.
- `PaperLib.AlgebraicGeometry.Stack.isSheaf_sigmaPresheaf_presheafHom`, `PaperLib.AlgebraicGeometry.Stack.isSheaf_autGrpPresheaf`, `PaperLib.AlgebraicGeometry.Stack.satisfiesArtinStackAxiom_iff`, `PaperLib.AlgebraicGeometry.Stack.isSheaf_totalHomPresheaf`, `PaperLib.AlgebraicGeometry.Stack.HasSchemeRepresentableDiagonal.toHasAlgSpaceDiagonal`: sheaf properties of isomorphism, total morphism, and automorphism group presheaves on subcanonical sites, and diagonal representability implications.
- `PaperLib.AlgebraicGeometry.Stack.isPrestack_discreteSchPseudofunctor_iff`, `PaperLib.AlgebraicGeometry.Stack.isStack_discreteSchPseudofunctor_iff`, `PaperLib.AlgebraicGeometry.Stack.isStackInGroupoids_discreteSchPseudofunctor_iff`, `PaperLib.AlgebraicGeometry.Stack.hasSchemeRepresentableDiagonal_discreteSchPseudofunctor`, `PaperLib.AlgebraicGeometry.Stack.satisfiesArtinStackAxiom_discrete_of_isAlgebraicSpace`, `PaperLib.AlgebraicGeometry.Stack.hasSchemeRepresentableDiagonal_discrete_of_isAlgebraicSpace`: the sheaf--stack dictionary for `discreteSchPseudofunctor` and realization of algebraic spaces as fppf stacks in groupoids with scheme-representable diagonal.
- `PaperLib.AlgebraicGeometry.Stack.not_isDiscrete_coreQcohPseudofunctor_rat`, `PaperLib.AlgebraicGeometry.Stack.not_isInGroupoids_qcohPseudofunctor`: nontrivial non-discrete groupoid core witness over `ℚ` and non-groupoidality of `qcohPseudofunctor`.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Artin 1974](https://doi.org/10.1007/bf01390174), *Versal deformations and algebraic stacks*; [Olsson 2003](https://doi.org/10.1016/j.ansens.2002.11.001), *Logarithmic geometry and algebraic stacks*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*


### The Deligne–Mumford–Knudsen Moduli Stack `ℳ̄_{g,n}` of Stable Pointed Curves

`PaperLib.AlgebraicGeometry.Stack.StableCurves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/StableCurves.lean) · 35 public theorems · 18 definitions · 1,328 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module constructs the moduli stack `PaperLib.AlgebraicGeometry.Stack.pointedPrestableStack` of `n`-pointed prestable curves and its open substack `PaperLib.AlgebraicGeometry.Stack.stableCurvesStack` (`ℳ̄_{g,n}`) of Deligne–Mumford–Knudsen stable `n`-pointed curves of arithmetic genus `g` directly on `PointedPrestableFamily`, states the Deligne–Mumford–Knudsen theorem as a canonical missing-pillar megatheorem (`PaperLib.AlgebraicGeometry.Stack.deligne_mumford_knudsen_stableCurves`), derives its Deligne–Mumford, algebraic-stack, finite-diagonal, finite-inertia, finite-automorphism, and separated coarse moduli space corollaries (via Keel–Mori), and proves under standard Lean axioms:

1. **Base cases**: `projectiveLine k` is a geometrically connected smooth proper curve over any field `k`, giving an unmarked prestable curve in `pointedPrestableStack 0` and the 3-pointed projective line `(ℙ¹_k, 0, 1, ∞)` with trivial automorphism group (`Subsingleton (Aut _)`) and vanishing `H¹(ℙ¹_k, 𝒪)`, yielding a concrete witness in `stableCurvesStack 0 3` (`ℳ̄_{0,3}`).
2. **Sharpness counterexample (`2 < 2 * g + n` fails at `g = 0, n = 0`)**: the unmarked projective line `ℙ¹_ℚ` admits infinitely many scaling automorphisms `X ↦ c • X` (`c : ℚˣ`), so it fails `IsStablePointedCurve 0 0` and witnesses `¬ HasFiniteInertia (pointedPrestableStack 0)` and `¬ HasFiniteDiagonal (pointedPrestableStack 0)`.

**Megatheorems (literature results taken as axioms)**

- `deligne_mumford_knudsen_stableCurves` — Deligne–Mumford–Knudsen theorem [Deligne & Mumford 1969; Knudsen 1983; Knudsen & Mumford 1976]

**Main definitions**

- `PaperLib.AlgebraicGeometry.Stack.pointedPrestablePullbackComp`: composition coherence for `PointedPrestableFamily.pullbackFunctor`.
- `PaperLib.AlgebraicGeometry.Stack.pointedPrestableStack`: the moduli stack of `n`-pointed prestable curves.
- `PaperLib.AlgebraicGeometry.Stack.IsStablePointedCurve`, `PaperLib.AlgebraicGeometry.Stack.isStablePointedCurveProperty`, `PaperLib.AlgebraicGeometry.Stack.StablePointedFamily`: Deligne–Mumford–Knudsen stability of `n`-pointed prestable curve families of arithmetic genus `g`.
- `PaperLib.AlgebraicGeometry.Stack.stablePointedPullback`, `PaperLib.AlgebraicGeometry.Stack.stablePointedPullbackId`, `PaperLib.AlgebraicGeometry.Stack.stablePointedPullbackComp`, `PaperLib.AlgebraicGeometry.Stack.stableCurvesStack`: the Deligne–Mumford–Knudsen moduli stack `ℳ̄_{g,n}`.
- `PaperLib.AlgebraicGeometry.Stack.projectiveLinePointedPrestable`, `PaperLib.AlgebraicGeometry.Stack.projectiveLineAffineSection`, `PaperLib.AlgebraicGeometry.Stack.projectiveLineThreePointed`, `PaperLib.AlgebraicGeometry.Stack.stableCurvesStack.projectiveLineThreePointedObj`: concrete `ℙ¹_k` witnesses.
- `PaperLib.AlgebraicGeometry.Stack.projectiveLineScaleLinearEquiv`, `PaperLib.AlgebraicGeometry.Stack.projectiveLineScaleAut`: scaling automorphisms of `ℙ¹_k`.

**Main results**

- `PaperLib.AlgebraicGeometry.Stack.deligne_mumford_knudsen_stableCurves`: for `2 < 2 * g + n`, `ℳ̄_{g,n}` is a Deligne–Mumford stack with finite diagonal (megatheorem).
- `PaperLib.AlgebraicGeometry.Stack.isDeligneMumfordStack_stableCurves`, `PaperLib.AlgebraicGeometry.Stack.isAlgebraicStack_stableCurves`, `PaperLib.AlgebraicGeometry.Stack.hasFiniteDiagonal_stableCurves`, `PaperLib.AlgebraicGeometry.Stack.hasFiniteInertia_stableCurves`, `PaperLib.AlgebraicGeometry.Stack.exists_separated_coarseModuli_stableCurves`, `PaperLib.AlgebraicGeometry.Stack.finite_aut_stableCurves_spec_field`: corollaries combining Deligne–Mumford–Knudsen with Keel–Mori.
- `PaperLib.AlgebraicGeometry.Stack.projectiveLine.geometricallyConnected_field`, `PaperLib.AlgebraicGeometry.Stack.projectiveLinePointedPrestable_toBase`, `PaperLib.AlgebraicGeometry.Stack.nonempty_pointedPrestableStack_zero`, `PaperLib.AlgebraicGeometry.Stack.projectiveLineThreePointed_toBase`, `PaperLib.AlgebraicGeometry.Stack.subsingleton_aut_projectiveLineThreePointed`, `PaperLib.AlgebraicGeometry.Stack.isStablePointedCurve_projectiveLineThreePointed`, `PaperLib.AlgebraicGeometry.Stack.stableCurvesStack_projectiveLineThreePointedObj_of`, `PaperLib.AlgebraicGeometry.Stack.subsingleton_aut_stableCurvesStack_projectiveLineThreePointed`: base-case rigidity and stability of `(ℙ¹_k, 0, 1, ∞) ∈ ℳ̄_{0,3}` under standard Lean axioms.
- `PaperLib.AlgebraicGeometry.Stack.projectiveLineScaleLinearEquiv_apply`, `PaperLib.AlgebraicGeometry.Stack.projectiveLineScaleAut_asIso_hom_hom`, `PaperLib.AlgebraicGeometry.Stack.projectiveLineScaleAut_injective`, `PaperLib.AlgebraicGeometry.Stack.infinite_aut_projectiveLinePointedPrestable`, `PaperLib.AlgebraicGeometry.Stack.infinite_aut_projectiveLinePointedPrestable_rat`, `PaperLib.AlgebraicGeometry.Stack.not_isStablePointedCurve_projectiveLinePointedPrestable_rat`, `PaperLib.AlgebraicGeometry.Stack.not_hasFiniteInertia_pointedPrestableStack_zero`, `PaperLib.AlgebraicGeometry.Stack.not_hasFiniteDiagonal_pointedPrestableStack_zero`: sharpness counterexamples at `g = 0, n = 0` under standard Lean axioms.

**Sources**: [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Deligne & Mumford 1969](https://doi.org/10.1007/bf02684599), *The irreducibility of the space of curves of given genus*; [Knudsen 1983](https://doi.org/10.7146/math.scand.a-12001), *The projectivity of the moduli space of stable curves, II: The stacks M_{g,n}*; [Knudsen & Mumford 1976](https://doi.org/10.7146/math.scand.a-11642), *The projectivity of the moduli space of stable curves. I: Preliminaries on "det" and "Div"*


### Weighted Projective Stacks, Stacky Tori, and Coarse Torus Decomposition

`PaperLib.AlgebraicGeometry.Stack.WeightedProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/WeightedProjective.lean) · 32 public theorems · 35 definitions · 1,029 lines

This module formalizes positive weight vectors $\mathbf{a} \in \mathbb{Z}_{>0}^n$, ring-polymorphic weighted $\mathbb{G}_m$-actions on affine space $\mathbb{A}^n$, the unit-ideal punctured locus $\mathbb{A}^n \setminus \{0\}$, and the split torus $\mathbb{G}_m^n$, the corresponding quotient prestacks $[\overline{\mathscr{P}(\mathbf{a})}]$, $[\mathscr{P}(\mathbf{a})]$, and $[\mathscr{T}(\mathbf{a})]$, the Bézout splitting $[\mathscr{T}(\mathbf{a})(R)] \cong T(\mathbf{a})(R) \times (R^\times / (R^\times)^{\gcd(\mathbf{a})})$ over any commutative ring $R$, and the infinitude of $[\mathscr{P}(m)(F)] \cong F^\times / (F^\times)^m$ for $m \ge 2$ over any number field $F$.

**Main declarations**

- `AlgebraicGeometry.IsPosWeightVec`, `AlgebraicGeometry.weightSum`, `AlgebraicGeometry.weightGcd`, `AlgebraicGeometry.weightLcm`, `AlgebraicGeometry.reducedWeights`, `AlgebraicGeometry.exists_bezout_reducedWeights`.
- `AlgebraicGeometry.PuncturedAffine`, `AlgebraicGeometry.mem_puncturedAffine_field_iff`, `AlgebraicGeometry.mem_puncturedAffine_localRing_iff`, `AlgebraicGeometry.weightedSmul`.
- `AlgebraicGeometry.WeightedProjCompletePts`, `AlgebraicGeometry.WeightedProjPts`, `AlgebraicGeometry.weightedDiagHom`, `AlgebraicGeometry.kerWeightedDiagMulEquivRootsOfUnity`, `AlgebraicGeometry.WeightedStackyTorusPts`, `AlgebraicGeometry.WeightedCoarseTorusPts`, `AlgebraicGeometry.KummerQuotient`.
- `AlgebraicGeometry.weightedStackyTorusMulEquivCoarseProd`, `AlgebraicGeometry.weightedStackyTorusMulEquivCoarseOfGcdOne`, `AlgebraicGeometry.infinite_kummerQuotient_of_two_le`, `AlgebraicGeometry.infinite_weightedProjPts_dim_one_of_two_le`.
- `AlgebraicGeometry.affineSpacePresheaf`, `AlgebraicGeometry.puncturedAffinePresheaf`, `AlgebraicGeometry.torusSpacePresheaf`, `AlgebraicGeometry.weightedProjCompletePrestack`, `AlgebraicGeometry.weightedProjPrestack`, `AlgebraicGeometry.weightedStackyTorusPrestack`.

**Sources**: [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Abramovich, Graber & Vistoli 2008](https://doi.org/10.1353/ajm.0.0017), *Gromov-Witten theory of Deligne-Mumford stacks*; [Vistoli 1989](https://doi.org/10.1007/bf01388892), *Intersection theory on algebraic stacks and on their moduli spaces*; [Keel & Mori 1997](https://doi.org/10.2307/2951828), *Quotients by Groupoids*; [Alper 2013](https://doi.org/10.5802/aif.2833), *Good moduli spaces for Artin stacks*


### Commuting Quotient Groupoids, Drinfeld–Witt Stacks, and Teichmüller–Verschiebung Splittings

`PaperLib.AlgebraicGeometry.Stack.WittQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Stack/WittQuotient.lean) · 36 public theorems · 20 definitions · 982 lines

Associativity of double additive quotient groupoids $[Q_B / C] \simeq [Q_C / B]$ arising from commuting short exact sequences on an abelian group $A$, applied to the Drinfeld–Witt quotient equivalence $[\mathbb{G}_a(R) / W(R)[F^m]] \simeq [F_*^m W(R) / F_* W(R)]$, its Bökstedt specialization at $m = 0$, the Teichmüller–Verschiebung product splitting $[F_*^m W(R) / F_* W(R)] \simeq \mathrm{Discrete}(R) \times \mathsf{B}(W(R)[F^m])$ over semiperfect rings of characteristic $p$, and explicit strict-inclusion and semiperfect nontriviality witnesses for $W(R)[F^n] \subsetneq W(R)[F^{n+1}]$.

**Main declarations**

- **Commuting additive quotient groupoids**: `addTransMulAction`, `doubleAddTransMulAction`, `trivialStabilizerActionGrpdEquivDiscrete`, `surjectiveActionGrpdEquivClassifying`, `doubleActionGrpdEquivLeft`, `doubleActionGrpdSwapEquiv`, `doubleActionGrpdEquivRight`, `commutingQuotientGrpdEquiv`, `actionGrpdProdSplitEquiv`.
- **Witt Frobenius iterates and exactness**: `wittFrobeniusIter`, `wittFrobeniusKernel`, `wittFrobeniusIter_verschiebung`, `wittFrobeniusIter_succ_verschiebung`, `wittFrobeniusIter_surjective`, `ker_wittConstantCoeff_eq_range_verschiebung`, `ker_wittFrobeniusIter_rangeRestrict`.
- **Drinfeld–Witt quotient equivalences**: `wittQuotientRangeEquiv`, `wittQuotientGrpdEquiv`, `bokstedtQuotientGrpdEquiv`.
- **Teichmüller–Verschiebung splitting**: `teichmullerVerschiebungEquiv`, `teichmuller_add_verschiebung_add_verschiebung`, `teichmuller_add_verschiebung_add_frobeniusIter_verschiebung`, `wittQuotientSplitEquiv`, `wittKernelQuotientSplitEquiv`.
- **Strict-inclusion & semiperfect nontriviality witnesses**: `wittFrobeniusKernel_strictMono`, `polyTruncIdeal`, `teichmuller_mem_wittFrobeniusKernel_succ`, `teichmuller_not_mem_wittFrobeniusKernel`, `wittFrobeniusKernel_lt_succ_polyQuot`, `nnRatTruncIdeal`, `SemiperfectTruncRing`, `semiperfectTruncRing_frobenius_surjective`, `nontrivial_wittFrobeniusKernel_semiperfectTruncRing`.

**Sources**: [Oort 1966](https://doi.org/10.1007/bfb0097479), *Commutative group schemes*; [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Gaitsgory & Rozenblyum 2017](https://doi.org/10.1090/surv/221.1), *A Study in Derived Algebraic Geometry*; [Pink, Wedhorn & Ziegler 2015](https://doi.org/10.2140/pjm.2015.274.183), *F-zips with additional structure*; [Berthelot & Ogus 1983](https://doi.org/10.1007/bf01389319), *F-isocrystals and de Rham cohomology. I*


