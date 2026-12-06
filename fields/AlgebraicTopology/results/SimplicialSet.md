# Simplicial Set

Area `PaperLib.AlgebraicTopology.SimplicialSet` of DeepMind's PaperLib: 42 modules, 2,114 public theorems, 821 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cohomology` | 59 | Simplicial Cochains, Normalized Cohomology, and the Algebraic Fundamental Group |
| `CoskeletalTower` | 48 | Coskeletal Postnikov Towers of Simplicial Sets and Kan Complexes |
| `CyclicNerve/ActionGroupoid` | 32 | Simplicial Isomorphism Between the Conjugation Action Groupoid Nerve and the Cyclic Nerve |
| `CyclicNerve/Basic` | 56 | The Cyclic Nerve of a Monoid and Connes' Cyclic Operators |
| `CyclicNerve/ConjugacyTrace` | 53 | Ordered Holonomy, Conjugacy Classification, Character Traces, and Twisted Fixed Points |
| `CyclicNerve/DihedralSymmetry` | 39 | Dihedral Symmetries, Opposite-Simplicial Duality, and Reflection Fixed Points |
| `CyclicNerve/SimplicialSymmetry` | 51 | Simplicial Bridges, Unit Conjugation Prism Homotopy, and Outer Automorphism Descent |
| `DoldKan/AdditiveFunctor` | 49 | Additive functoriality of the Dold–Kan correspondence |
| `DoldKan/CochainShift` | 43 | Homological Reindexing Shift from Cochain Complexes to Chain Complexes |
| `DoldKan/Cosimplicial` | 34 | The Cosimplicial Dold–Kan Correspondence |
| `DoldKan/Nondegenerate` | 78 | Nondegenerate and Normalized Dold–Kan Decompositions |
| `DoldKan/Presheaf` | 60 | Presheaf and Sheaf Dold–Kan Equivalences and Base-Comma Filtered Colimits |
| `ExFunctor` | 78 | Kan's Extension Functor `Ex` and the `Ex^∞` Tower |
| `FiniteCWModel` | 12 | Simplicial Mapping Cones and Finite Simplicial Models of Finite CW Complexes |
| `FiniteRealization` | 6 | Finite Simplicial Realizations, Product Quotients, and Connected-Strict-Fibers Criterion |
| `KanHomotopyFunctor` | 87 | Pointed Simplicial Homotopy Group Functor Bridge |
| `LocallyFinite` | 9 | Locally Finite Simplicial Sets, Vertex Stars, and Proper Cell Covers |
| `LocallyFiniteRealization` | 19 | Pullbacks of Proper Cell Covers and Realizations of Locally Finite Simplicial Sets |
| `MinimalKan` | 43 | Minimal Kan Fibrations and Minimal Kan Complexes |
| `OrderComplexNerve` | 8 | Poset Nerves, Order Complexes, and Simplicial Approximation |
| `PointedCircleFiniteness` | 71 | Pointed Simplicial Circle and Locally Finite Simplicial Sets |
| `PosetFiltered` | 24 | Poset-Filtered Simplicial Sets, Nerve Stratum Projections, and Admissible Horns |
| `PosetNerve` | 26 | The Barratt–Kan Poset Nerve and Nonsingular Subdivision Theorem |
| `PreorderNerve/NormalizedChains` | 29 | Preorder Nerves, Normalized Chains, and Simplicial Künneth Sequences |
| `PrincipalBundle/Classification` | 16 | Principal Simplicial `NA`-Bundles and Classification by `H²(X; A)` |
| `RealizationCW` | 32 | CW-Complex Structure on Geometric Realizations of Simplicial Sets |
| `Reedy/Simplicial` | 48 | Kan-Extension Cofinality and Simplicial Skeleton–Coskeleton Comparison |
| `SemiSimplicialHomology` | 97 | Semi-Simplicial Homology, Graded Chain Subcomplexes, and Triple Exactness |
| `SimplicialCategory/TensorCotensor` | 93 | Simplicial Tensors, Cotensors, and Cylinder–Path Duality |
| `SimplicialDistribution/ConvexSet` | 129 | Finitary Distribution Monad, Convex Algebras, Vertices, and Prime Filters |
| `SimplicialNerve/FullSubcategory` | 35 | Full subcategories and the simplicial nerve |
| `SimplicialNerve/Opposite` | 47 | The simplicial nerve of an opposite simplicial category |
| `SimplicialNerve/Product` | 57 | Terminal and Cartesian product simplicial categories and their simplicial nerves |
| `SingularHomologyBridge` | 10 | Simplicial Weak-Equivalence Homology Invariance and the Singular Homology Bridge |
| `StratifiedSimplicialSet/Basic` | 15 | Limits, Colimits, and Monomorphisms of Stratified Simplicial Sets |
| `StratifiedSimplicialSet/CartesianClosed` | 44 | Cartesian Closure and Pushout-Product Adjunction on Stratified Simplicial Sets |
| `StratifiedSimplicialSet/Complicial` | 68 | Complicial Lifting Criteria, Kan and Quasicategory Bridges, and Complicial Subcategories |
| `StratifiedSimplicialSet/ComplicialModel` | 67 | Complicial Simplices, Horns, and Elementary Anodyne Extensions |
| `StratifiedSimplicialSet/Defs` | 117 | Stratified Simplicial Sets |
| `StratifiedSimplicialSet/Truncation` | 106 | Truncation, Trivialization, Core, and Marked Simplicial Set Bridge |
| `Subdivision` | 47 | Barycentric Subdivision and Barratt's Last-Vertex Transformation |
| `TwistedProduct` | 72 | Twisted Cartesian Products of Simplicial Sets |

### Simplicial Cochains, Normalized Cohomology, and the Algebraic Fundamental Group

`PaperLib.AlgebraicTopology.SimplicialSet.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/Cohomology.lean) · 59 public theorems · 33 definitions · 920 lines

This module develops explicit simplex-valued simplicial cochains, normalized cochains and cohomology, the nerve characterization of simplicial maps into `nerve (SingleObj G)`, and the algebraic fundamental group `SSet.pi1 X` with its adjunction to `nerve (SingleObj G)`.

**Main declarations**

- `SSet.Cochain`, `SSet.coboundary`, `SSet.coboundary_coboundary`, `SSet.cochainPullback`: simplex-valued simplicial cochains `X _⦋n⦌ → A`, the alternating-face coboundary homomorphism satisfying `d ∘ d = 0`, and contravariant pullback along morphisms of simplicial sets.
- `SSet.cocycleSubgroup`, `SSet.coboundarySubgroup`, `SSet.coboundaryRangeInCocycle`, `SSet.Cohomology`, `SSet.cohomologyMk`, `SSet.cohomologyPullback`: cocycles, coboundaries, explicit quotient cohomology groups `Hⁿ(X; A)`, and functorial pullback.
- `SSet.IsNormalizedCochain`, `SSet.isNormalizedCochain_iff_sigma`, `SSet.isNormalizedCochain_two_iff`, `SSet.isNormalizedCochain_coboundary`, `SSet.normalizedCochainSubgroup`, `SSet.normalizedCocycleSubgroup`, `SSet.normalizedCoboundarySubgroup`, `SSet.NormalizedCohomology`, `SSet.normalizedCohomologyPullback`: normalized cochains vanishing on degenerate simplices, stability under coboundary, and normalized cohomology groups.
- `SSet.nerveHomEquiv`, `SSet.nerveHomMulOppositeEquiv`, `SSet.nerveHomMultiplicativeEquiv`: bijective characterization of morphisms `X ⟶ nerve (SingleObj G)` via normalized `1`-simplicial edge assignments satisfying the `SingleObj` composition identity `f (X.δ 0 τ) * f (X.δ 2 τ) = f (X.δ 1 τ)`, its `MulOpposite` dual `f (X.δ 2 τ) * f (X.δ 0 τ) = f (X.δ 1 τ)`, and the identification with normalized `1`-cocycles for `Multiplicative A`.
- `SSet.pi1`, `SSet.pi1.of`, `SSet.pi1.of_σ_zero`, `SSet.pi1.of_δ_zero_mul_δ_two`, `SSet.pi1.map`, `SSet.pi1NerveAdjunctionEquiv`, `SSet.pi1NerveSingleObjEquiv`, `SSet.instNontrivialPi1NerveSingleObjInt`, `SSet.instNontrivialCohomologyOneNerveZModTwo`: the algebraic fundamental group `π₁(X)` presented on `X _⦋1⦌`, the canonical adjunction `(SSet.pi1 X →* G) ≃ (X ⟶ nerve (SingleObj G))`, functoriality, recovery `SSet.pi1 (nerve (SingleObj G)) ≃* G`, and nontrivial witnesses.

**Literature-linked results**

- *theorem, exact match* — Coboundary square-zero identity d ∘ d = 0 for simplicial cochains. (1 declaration; Mac Lane 1963)

**Sources**: [Mac Lane 1963](https://doi.org/10.1007/978-3-642-62029-4), *Homology*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Coskeletal Postnikov Towers of Simplicial Sets and Kan Complexes

`PaperLib.AlgebraicTopology.SimplicialSet.CoskeletalTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/CoskeletalTower.lean) · 48 public theorems · 12 definitions · 904 lines

This module develops the coskeletal tower `{(cosk k).obj X}_{k ∈ ℕ}` of simplicial objects and simplicial sets, proving that every coskeleton of a Kan complex remains a Kan complex, realizes the exact Postnikov homotopy truncation in all dimensions, and satisfies a sharp sphere-filling criterion characterizing when `(coskAdj k).unit.app X : X ⟶ (cosk k).obj X` is a Kan fibration.

**Main declarations**

- `CategoryTheory.SimplicialObject.coskTransition`, `coskTransition_def`, `coskAdj_unit_coskTransition`, `coskTransition_refl`, `coskTransition_comp`, `isIso_truncation_map_coskAdj_unit`, `isIso_coskAdj_unit_app_of_le`, `isIso_coskTransition_app_of_le`: coskeletal tower transitions on `SimplicialObject C`, cocycle identities, and degreewise invertibility in dimensions `d ≤ k`.
- `SSet.instIsIsoCoskAdjUnitAppOfIsCoskeletal`, `SSet.instIsCoskeletalCoskObj`, `SSet.bijective_coskAdj_unit_app_of_le`, `SSet.coskUnitAppEquivOfLE`, `SSet.coskTransition`, `SSet.bijective_coskTransition_app_of_le`, `SSet.isIso_truncation_map_boundary_ι`, `SSet.existsUnique_boundary_extension_of_isCoskeletal`, `SSet.coskHomStdSimplexEquivBoundaryHom`, `SSet.π₀CoskSuccEquiv`, `SSet.bijective_mapπ₀_coskAdj_unit`, `SSet.instSubsingletonPiZeroOfIsCoskeletalZero`: `k`-coskeletality, low-dimensional bijections, boundary representation `(Δ[k + 1] ⟶ (cosk k).obj X) ≃ (∂Δ[k + 1] ⟶ X)`, and `π₀` behavior.
- `SSet.instKanComplexCoskObj`, `SSet.KanComplex.bijective_π_mapHom_coskAdj_unit`, `SSet.KanComplex.πCoskUnitMulEquiv`, `SSet.KanComplex.bijective_π_zero_map_coskAdj_unit`, `SSet.KanComplex.πZeroCoskUnitEquiv`, `SSet.subsingleton_π_of_isCoskeletal`, `SSet.uniquePiOfIsCoskeletal`, `SSet.KanComplex.πCoskSuccPostnikovMulEquiv`, `SSet.subsingleton_π_cosk_succ_of_lt`: Kan permanence and Postnikov homotopy truncation.
- `SSet.fibration_coskAdj_unit_iff`, `SSet.fibration_coskAdj_unit_iff_forall_boundary_extension`, `SSet.subsingleton_π_of_fibration_coskAdj_unit`, `SSet.instIsIsoCoskAdjTwoUnitNerveSingleObjInt`, `SSet.fibration_coskAdj_two_unit_nerve_singleObj_int`, `SSet.πOneCoskTwoNerveSingleObjIntMulEquiv`, `SSet.instNontrivialPiOneNerveSingleObjInt`, `SSet.instNontrivialPiOneCoskTwoNerveSingleObjInt`, `SSet.subsingleton_π_one_cosk_one_nerve_singleObj_int`, `SSet.not_fibration_coskAdj_one_unit_nerve_singleObj_int`: Kan fibration criterion for coskeleton units and sharpness witnesses on `nerve (SingleObj (Multiplicative ℤ))`.

**Literature-linked results**

- *theorem, exact match* — Low-dimensional invertibility, Kan-complex Postnikov truncation, and boundary-filling characterization of coskeletal unit Kan fibrations. (6 declarations; Goerss & Jardine 2009)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Simplicial Isomorphism Between the Conjugation Action Groupoid Nerve and the Cyclic Nerve

`PaperLib.AlgebraicTopology.SimplicialSet.CyclicNerve.ActionGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/CyclicNerve/ActionGroupoid.lean) · 32 public theorems · 6 definitions · 983 lines

For a group `G` acting on itself on the left by conjugation via `ConjAct G`, a degree-`n` simplex of the nerve `CategoryTheory.nerve (CategoryTheory.ActionCategory (ConjAct G) G)` is a composable chain of `n` conjugation arrows `x₀ ⟶ x₁ ⟶ ⋯ ⟶ xₙ` (`x_{k+1} = gₖ xₖ gₖ⁻¹`), parameterized via `TauCeti.ActionGroupoid.nerveEquiv (ConjAct G) G n` by `(x₀, g) : G × (Fin n → ConjAct G)`.

**Main definitions**

- `PaperLib.MonoidHom.toConjActMulActionHom`: equivariant conjugation action homomorphism induced by a group homomorphism `f : G →* H`.
- `PaperLib.CategoryTheory.ActionCategory.conjActMap`: induced functor `ActionCategory (ConjAct G) G ⥤ ActionCategory (ConjAct H) H` on conjugation action groupoids.
- `PaperLib.Monoid.closingHolonomyEquiv`: explicit coordinate shear equivalence `(G × (Fin n → ConjAct G)) ≃ (Fin (n + 1) → G)` between action-string coordinates and cyclic nerve tuples, with inverse `a ↦ (a₁ ⋯ aₙ a₀, a₁⁻¹, …, aₙ⁻¹)`.
- `PaperLib.Monoid.conjActionNerveEquiv`: degree-`n` equivalence `(CategoryTheory.nerve (CategoryTheory.ActionCategory (ConjAct G) G)) _⦋n⦌ ≃` `(PaperLib.Monoid.cyclicNerve G) _⦋n⦌` obtained by composing `TauCeti.ActionGroupoid.nerveEquiv` with `PaperLib.Monoid.closingHolonomyEquiv`.
- `PaperLib.Monoid.conjActionNerveIso`: bundled simplicial isomorphism `CategoryTheory.nerve (CategoryTheory.ActionCategory (ConjAct G) G) ≅` `PaperLib.Monoid.cyclicNerve G`.
- `PaperLib.Monoid.instKanComplexCyclicNerve`: `SSet.KanComplex (PaperLib.Monoid.cyclicNerve G)` instance for every group `G`.

**Main results**

- `PaperLib.Monoid.closingHolonomyEquiv_apply_zero`, `PaperLib.Monoid.closingHolonomyEquiv_apply_succ`, `PaperLib.Monoid.closingHolonomyEquiv_symm_fst`, `PaperLib.Monoid.closingHolonomyEquiv_symm_snd`, `PaperLib.Monoid.closingHolonomyEquiv_comp`: component evaluation and group-homomorphism equivariance APIs for `PaperLib.Monoid.closingHolonomyEquiv`.
- `PaperLib.Monoid.back_obj_last_eq_cyclicHolonomy`, `PaperLib.Monoid.back_obj_zero_eq_cyclicHolonomy_symm`: identities expressing the terminal vertex `(F.obj (Fin.last n)).back` as the ordered holonomy `PaperLib.Monoid.cyclicHolonomy (PaperLib.Monoid.conjActionNerveEquiv G n F)` and the initial vertex `(F.obj 0).back` as the cyclically shifted holonomy `PaperLib.Monoid.cyclicHolonomy` of `(PaperLib.Monoid.cyclicRotation G n).symm (PaperLib.Monoid.conjActionNerveEquiv G n F)`.
- `PaperLib.Monoid.conjActionNerveEquiv_δ`, `PaperLib.Monoid.conjActionNerveEquiv_σ`: exact commutation of `PaperLib.Monoid.conjActionNerveEquiv` with all simplicial faces `δ i` and degeneracies `σ j`.
- `PaperLib.Monoid.nerveMap_conjAct_comp_conjActionNerveIso`, `PaperLib.Monoid.nerveMap_conjActMap_comp_conjActionNerveIso`: naturality of `PaperLib.Monoid.conjActionNerveIso` with respect to group homomorphisms `f : G →* H`.
- `PaperLib.SSet.KanComplex.ofIso`, `PaperLib.SSet.KanComplex.congr`: transport of the `SSet.KanComplex` property along simplicial isomorphisms.
- `PaperLib.Monoid.exists_closingHolonomyEquiv_shear_perm_fin_three`, `PaperLib.Monoid.not_kanComplex_cyclicNerve_multiplicative_nat`: `[Nontrivial]` non-abelian shear witness on `Equiv.Perm (Fin 3)` and negative monoid witness showing that `PaperLib.Monoid.cyclicNerve M` is not a Kan complex in general when `M` is not a group.

**Sources**: [Loday 1992](https://doi.org/10.1007/978-3-662-21739-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Burghelea 1985](https://doi.org/10.1007/bf02567420), *The cyclic homology of the group rings*


### The Cyclic Nerve of a Monoid and Connes' Cyclic Operators

`PaperLib.AlgebraicTopology.SimplicialSet.CyclicNerve.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/CyclicNerve/Basic.lean) · 56 public theorems · 14 definitions · 817 lines

For an associative monoid `M`, the cyclic nerve (or Hochschild nerve) `PaperLib.Monoid.cyclicNerve M` is the simplicial set with `n`-simplices `(Fin (n + 1) → M)`, wrap-around Hochschild face maps `TauCeti.hochschildFace i` contracting adjacent entries (including `a (Fin.last (n + 1)) * a 0` at `i = Fin.last (n + 1)`), and non-initial identity-insertion degeneracy maps `PaperLib.Monoid.cyclicDegeneracy i`.

**Main definitions**

- `PaperLib.Monoid.cyclicDegeneracy`: the `i`-th cyclic degeneracy inserting `1` at coordinate `i.succ`.
- `PaperLib.Monoid.cyclicExtraDegeneracy`: the extra initial degeneracy inserting `1` at coordinate `0`.
- `PaperLib.Monoid.cyclicRotation`: Connes' forward cyclic rotation permutation on `Fin (n + 1) → M`.
- `PaperLib.Monoid.cyclicNerve`, `PaperLib.Monoid.cyclicNerveMap`, `PaperLib.Monoid.cyclicNerveIso`, `PaperLib.Monoid.cyclicNerveFunctor`: the cyclic nerve simplicial set and its functoriality on monoids.
- `PaperLib.Monoid.cyclicRotationHom`: the cyclic group action homomorphism on `n`-simplices.

**Main results**

- `PaperLib.Monoid.hochschildFace_cyclicDegeneracy_of_le`, `PaperLib.Monoid.hochschildFace_castSucc_cyclicDegeneracy_self`, `PaperLib.Monoid.hochschildFace_succ_cyclicDegeneracy_self`, `PaperLib.Monoid.hochschildFace_cyclicDegeneracy_of_gt`, `PaperLib.Monoid.cyclicDegeneracy_cyclicDegeneracy`: the face-degeneracy and degeneracy-degeneracy simplicial identities complementing `TauCeti.hochschildFace_hochschildFace`.
- `PaperLib.Monoid.cyclicRotation_cyclicDegeneracy_last`, `PaperLib.Monoid.hochschildFace_zero_cyclicExtraDegeneracy`, `PaperLib.Monoid.hochschildFace_last_cyclicExtraDegeneracy`, `PaperLib.Monoid.cyclicExtraDegeneracy_cyclicDegeneracy`, `PaperLib.Monoid.hochschildFace_succ_castSucc_cyclicExtraDegeneracy`: extra-degeneracy identities.
- `PaperLib.Monoid.hochschildFace_zero_cyclicRotation`, `PaperLib.Monoid.hochschildFace_succ_cyclicRotation`, `PaperLib.Monoid.cyclicDegeneracy_succ_cyclicRotation`, `PaperLib.Monoid.cyclicDegeneracy_zero_cyclicRotation`: Connes' cyclic commutation laws.
- `PaperLib.Monoid.cyclicRotationHom_injective`, `PaperLib.Monoid.cyclicRotation_ne_one`: faithfulness of the cyclic group action for nontrivial carriers.

**Sources**: [Loday 1992](https://doi.org/10.1007/978-3-662-21739-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*


### Ordered Holonomy, Conjugacy Classification, Character Traces, and Twisted Fixed Points

`PaperLib.AlgebraicTopology.SimplicialSet.CyclicNerve.ConjugacyTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/CyclicNerve/ConjugacyTrace.lean) · 53 public theorems · 9 definitions · 988 lines

For a monoid `M` and degree `n ≥ 0`, multiplying the coordinates of `a : Fin (n + 1) → M` in forward order defines the ordered holonomy `PaperLib.Monoid.cyclicHolonomy a = (List.ofFn a).prod` and its conjugacy class projection `PaperLib.Monoid.cyclicConjHolonomy a : ConjClasses M`. This module establishes:

1. **Ordered and conjugacy holonomy invariants**: invariance of `PaperLib.Monoid.cyclicHolonomy` under interior Hochschild faces `TauCeti.hochschildFace j.castSucc` and identity insertions `Fin.insertNth j 1`, full face and cyclic-rotation invariance on commutative monoids, conjugation transformation under `(finRotate (n + 1)).symm` and reversal on groups, full simplicial and cyclic invariance of `PaperLib.Monoid.cyclicConjHolonomy` on groups, and the canonical equivalence `PaperLib.Monoid.cyclicEdgeQuotEquivConjClasses` identifying the cyclic `1`-simplex quotient of `G` with `ConjClasses G`.
2. **Representation character trace functional**: for any representation `ρ : Representation k M V` on a finite free `k`-module `V`, the cyclic character trace `PaperLib.Representation.cyclicTrace` is invariant under all Hochschild faces, identity insertions, cyclic rotations, and unit conjugations, evaluates at `(1) : Fin 1 → M` to `Module.finrank k V`, and satisfies contragredient duality with `ρ.dual` under origin-anchored group inversion.
3. **Commuting cyclic-automorphism actions and twisted fixed-point formulas**: coordinatewise action `PaperLib.MulAut.tuplePerm` of `MulAut M` commutes with cyclic coordinate rotation and induces commuting `k`-linear permutation operators on `MonoidAlgebra k (Fin (n + 1) → M)` over any semiring `k`, evaluation at coordinate `0` gives an explicit bijection `PaperLib.MulAut.fixedPointsTwistedRotateEquiv`, cycle-index residue decomposition gives `PaperLib.MulAut.fixedPointsTwistedRotatePowEquiv` and the exact greatest-common-divisor fixed-point count `PaperLib.MulAut.card_fixedPoints_twisted_rotate_pow`, and on any group `G` twisted unit-holonomy elements are automatically `(n + 1)`-periodic, yielding `PaperLib.MulAut.fixedPointsUnitHolonomyEquiv`.

**Main definitions**

- `PaperLib.Monoid.cyclicHolonomy`, `PaperLib.Monoid.cyclicConjHolonomy`: ordered product `a₀ a₁ ⋯ aₙ ∈ M` and its conjugacy class in `ConjClasses M`.
- `PaperLib.Monoid.cyclicEdgeQuotEquivConjClasses`: bijection between the cyclic `1`-simplex edge quotient of a group `G` and `ConjClasses G`.
- `PaperLib.Representation.cyclicTrace`: cyclic character trace functional.
- `PaperLib.MulAut.tuplePerm`: coordinatewise `MulAut M` permutation action on `Fin (n + 1) → M`.
- `PaperLib.MulAut.fixedPointsTwistedRotateEquiv`, `PaperLib.MulAut.fixedPointsTwistedRotatePowEquiv`, `PaperLib.MulAut.fixedPointsUnitHolonomyEquiv`: explicit bijections for `φ`-twisted rotation fixed points and the unit-holonomy fiber.

**Main results**

- `PaperLib.Monoid.cyclicHolonomy_hochschildFace_castSucc`, `PaperLib.Monoid.cyclicHolonomy_insertNth_one`, `PaperLib.Monoid.cyclicHolonomy_comp_finRotate_symm`, `PaperLib.Monoid.cyclicHolonomy_hochschildFace`: interior face, degeneracy, and commutative monoid holonomy invariance.
- `PaperLib.Monoid.cyclicHolonomy_comp_finRotate_symm_group`, `PaperLib.Monoid.cyclicConjHolonomy_comp_finRotate_symm`, `PaperLib.Monoid.cyclicConjHolonomy_hochschildFace`, `PaperLib.Monoid.cyclicConjHolonomy_insertNth_one`, `PaperLib.Monoid.cyclicHolonomy_cons_inv_rev`: group rotation, conjugacy holonomy invariance, and origin-anchored reversal holonomy formula.
- `PaperLib.Monoid.exists_hochschildFace_eq_iff_isConj`: equivalence between the cyclic `1`-simplex edge relation on a group `G` and `IsConj`.
- `PaperLib.Representation.cyclicTrace_comp_finRotate_symm`, `PaperLib.Representation.cyclicTrace_hochschildFace`, `PaperLib.Representation.cyclicTrace_insertNth_one`, `PaperLib.Representation.cyclicTrace_conj_units`, `PaperLib.Representation.cyclicTrace_zero_const_one`, `PaperLib.Representation.cyclicTrace_cons_inv_rev`: full symmetry invariance, rank normalization, and contragredient duality of the cyclic character trace.
- `PaperLib.MulAut.commute_tuplePerm_finRotate`, `PaperLib.MulAut.commute_ofMulAction_tuplePerm_finRotate`, `PaperLib.MulAut.commute_ofMulAction_finRotate`, `PaperLib.MulAut.commute_ofMulAction_cyclicRotate`: commutation of linearized permutation representations on `MonoidAlgebra k (Fin (n + 1) → M)`.
- `PaperLib.MulAut.card_fixedPoints_twisted_rotate_pow`, `PaperLib.MulAut.pow_apply_eq_self_of_cyclicHolonomy_eq_one`: finite cardinality formula for `φ`-twisted rotation fixed points and automatic `(n + 1)`-periodicity of twisted unit-holonomy group elements.

**Sources**: [Loday 1992](https://doi.org/10.1007/978-3-662-21739-9), *Cyclic Homology*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Burghelea 1985](https://doi.org/10.1007/bf02567420), *The cyclic homology of the group rings*


### Dihedral Symmetries, Opposite-Simplicial Duality, and Reflection Fixed Points

`PaperLib.AlgebraicTopology.SimplicialSet.CyclicNerve.DihedralSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/CyclicNerve/DihedralSymmetry.lean) · 39 public theorems · 15 definitions · 995 lines

For a monoid `M` equipped with an involutive anti-automorphism `ι : M → M` (captured by `PaperLib.Monoid.IsInvolutiveAntiAut ι`, with canonical instances `Inv.inv` on any group `G`, `id` on any commutative monoid, and `star` on any `[StarMul M]`), the origin-anchored reversal `PaperLib.Monoid.cyclicReversal ι n` sends `(a₀, a₁, …, aₙ)` to `(ι(a₀), ι(aₙ), …, ι(a₁))`.

**Main definitions**

- `PaperLib.Monoid.IsInvolutiveAntiAut`, `PaperLib.Monoid.mulEquivMulOppositeOfIsInvolutiveAntiAut`: involutive anti-automorphisms of monoids and their opposite-monoid equivalences.
- `PaperLib.Monoid.cyclicReversal`, `PaperLib.Monoid.cyclicReversalPerm`, `PaperLib.Group.cyclicReversal`: origin-anchored reversal and its group specialization.
- `PaperLib.Monoid.cyclicDihedralHom`, `PaperLib.Monoid.cyclicDihedralRepresentation`: levelwise `DihedralGroup (n + 1)` action on cyclic simplices and its linearized permutation representation over any semiring `k`.
- `PaperLib.Monoid.cyclicNerveOpIso`: canonical isomorphism of simplicial sets `B^cyc_•(M) ≅ (B^cyc_•(M))ᵒᵖ`.

**Main results**

- `PaperLib.Monoid.cyclicReversal_apply_mod`, `PaperLib.Monoid.cyclicHolonomy_cyclicReversal_inv`, `PaperLib.Representation.cyclicTrace_cyclicReversal_inv`: modular coordinate evaluation and holonomy/contragredient trace duality.
- `PaperLib.Monoid.cyclicReversal_cyclicRotation_cyclicReversal`, `PaperLib.Monoid.cyclicDihedralHom_injective`: dihedral conjugation relation `r_{ι, n} ∘ tₙ ∘ r_{ι, n} = tₙ⁻¹` and faithfulness of the dihedral action for `2 ≤ n` on any nontrivial group.
- `PaperLib.Monoid.hochschildFace_rev_cyclicReversal`, `PaperLib.Monoid.cyclicDegeneracy_rev_cyclicReversal`: opposite-simplicial face and degeneracy compatibility.
- `PaperLib.Monoid.card_fixedPoints_sr_of_odd`, `PaperLib.Monoid.card_fixedPoints_sr_of_even_of_even`, `PaperLib.Monoid.card_fixedPoints_sr_of_even_of_odd`: exact parity `Nat.card` reflection fixed-point counts (unconditionally without `[Finite M]`).
- `PaperLib.Monoid.exists_isInvolutiveAntiAut_multiplicativeInt`, `PaperLib.Monoid.not_isInvolutiveAntiAut_id_perm_fin_three`: concrete positive and negative examples.

**Sources**: [Loday 1992](https://doi.org/10.1007/978-3-662-21739-9), *Cyclic Homology*; [Loday 1987](https://doi.org/10.1016/0001-8708(87)90032-6), *Homologies diédrale et quaternionique*; [Fiedorowicz & Loday 1991](https://doi.org/10.1090/s0002-9947-1991-0998125-4), *Crossed Simplicial Groups and their Associated Homology*


### Simplicial Bridges, Unit Conjugation Prism Homotopy, and Outer Automorphism Descent

`PaperLib.AlgebraicTopology.SimplicialSet.CyclicNerve.SimplicialSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/CyclicNerve/SimplicialSymmetry.lean) · 51 public theorems · 16 definitions · 1,018 lines

For a monoid `M` and group `G`, this module connects the degreewise holonomy, character trace, and automorphism invariants of `PaperLib.Monoid.cyclicNerve M` to Mathlib's simplicial homotopy, simplicial homology, and connected-component APIs (`SSet.π₀`, `SimplicialObject.Homotopy`, `SSet.chainComplexMap`, `SSet.homologyMap`), and establishes outer automorphism descent along `MulAut.OutAut G`.

**Main definitions**

- `PaperLib.Monoid.cyclicNervePiZeroEquivConjClasses`, `PaperLib.Monoid.cyclicHolonomySSetHom`, `PaperLib.Representation.cyclicTraceSSetHom`: `SSet.π₀` conjugacy bijection and constant simplicial morphisms.
- `PaperLib.MulAut.conjUnits`, `PaperLib.Monoid.cyclicConjPrism`, `PaperLib.Monoid.cyclicNerveConjHomotopy`, `PaperLib.Monoid.cyclicNerveConjChainHomotopy`, `PaperLib.Monoid.cyclicNerveGroupConjHomotopy`: unit conjugation prism homotopy and chain homotopy.
- `PaperLib.MulAut.cyclicNerveAutHom`, `PaperLib.MulAut.cyclicNervePiZeroPermHom`, `PaperLib.Monoid.cyclicNerveHomotopyOfOutAutMkEq`, `PaperLib.Monoid.cyclicNerveChainHomotopyOfOutAutMkEq`: automorphism actions and outer homotopy bridges.
- `PaperLib.MulAut.OutAut.cyclicNervePiZeroHom`, `PaperLib.MulAut.OutAut.conjClassesHom`: descended outer automorphism actions on `SSet.π₀` and `ConjClasses G`.

**Main results**

- `PaperLib.SSet.mapπ₀_eq_of_simplicialObjectHomotopy`, `PaperLib.Monoid.homologyMap_cyclicNerveMap_conjUnits`, `PaperLib.Monoid.mapπ₀_cyclicNerveMap_conjUnits`, `PaperLib.Monoid.homologyMap_cyclicNerveMap_conj`, `PaperLib.Monoid.mapπ₀_cyclicNerveMap_conj`: homological and `SSet.π₀` triviality of inner conjugation.
- `PaperLib.Monoid.outAutMk_eq_iff_inv_mul_mem_innerAut`, `PaperLib.Monoid.homologyMap_cyclicNerveMap_eq_of_outAutMk_eq`, `PaperLib.Monoid.mapπ₀_cyclicNerveMap_eq_of_outAutMk_eq`, `PaperLib.MulAut.OutAut.cyclicNervePiZeroEquivConjClasses_apply_cyclicNervePiZeroHom`: outer-automorphism homotopy invariance and equivariance of the conjugacy bijection.
- `PaperLib.Monoid.cyclicNerveMap_conj_swap_perm_fin_three_ne_id`, `PaperLib.MulAut.OutAut.cyclicNervePiZeroHom_inv_multiplicativeInt_ne_one`, `PaperLib.MulAut.OutAut.orderOf_cyclicNervePiZeroHom_inv_multiplicativeInt`: separation witnesses on `Equiv.Perm (Fin 3)` and `Multiplicative ℤ`.

**Sources**: [Loday 1992](https://doi.org/10.1007/978-3-662-21739-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Burghelea 1985](https://doi.org/10.1007/bf02567420), *The cyclic homology of the group rings*


### Additive functoriality of the Dold–Kan correspondence

`PaperLib.AlgebraicTopology.SimplicialSet.DoldKan.AdditiveFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/DoldKan/AdditiveFunctor.lean) · 49 public theorems · 11 definitions · 989 lines

Let `F : C ⥤ D` be an additive functor between idempotent complete additive categories (or between abelian categories `A` and `B`). Because the Dold–Kan idempotent `PInfty : K[X] ⟶ K[X]` is a universal integer-linear combination of compositions of face and degeneracy operators, applying `F.mapHomologicalComplex _` to `PInfty` intertwines canonically with `PInfty` on `((SimplicialObject.whiskering C D).obj F).obj X` with no exactness hypothesis on `F`.

**Main declarations**

- `AlgebraicTopology.DoldKan.map_QInfty_f`: degreewise commutation of `QInfty` with an additive functor.
- `AlgebraicTopology.DoldKan.map_PInfty_comp_alternatingFaceMapComplexIso_hom`, `AlgebraicTopology.DoldKan.alternatingFaceMapComplexIso_inv_comp_map_PInfty`, `AlgebraicTopology.DoldKan.map_QInfty_comp_alternatingFaceMapComplexIso_hom`, `AlgebraicTopology.DoldKan.alternatingFaceMapComplexIso_inv_comp_map_QInfty`: intertwining of `PInfty` and `QInfty` with `alternatingFaceMapComplexCompMapHomologicalComplexIso`.
- `CategoryTheory.Idempotents.DoldKan.NCompMapHomologicalComplexIso`, `CategoryTheory.Idempotents.DoldKan.ΓCompWhiskeringIso`: additive functoriality isomorphisms for pseudoabelian `N` and `Γ`, with retract compatibility, identity/composition coherence, and mate unit/counit characterizations.
- `CategoryTheory.Abelian.DoldKan.NCompMapHomologicalComplexIso`, `CategoryTheory.Abelian.DoldKan.ΓCompWhiskeringIso`, `CategoryTheory.Abelian.DoldKan.retractComparisonN`: additive functoriality isomorphisms for the abelian normalized Moore complex `N` and `Γ` without exactness assumptions.
- `CategoryTheory.Abelian.DoldKan.zmodTwoHomFunctor`, `CategoryTheory.Abelian.DoldKan.not_preservesFiniteColimits_zmodTwoHomFunctor`, `CategoryTheory.Abelian.DoldKan.not_isZero_N_mapHomologicalComplex_zmodTwoHomFunctor_X_zero`, `CategoryTheory.Abelian.DoldKan.not_isZero_whiskering_zmodTwoHomFunctor_N_X_zero`: concrete non-exact additive functor witness on `AddCommGrpCat.{0}`.

**Literature-linked results**

- *theorem, exact match* — Natural commutation of the Dold-Kan idempotent PInfty and normalized-chain equivalence with arbitrary additive functors. (5 declarations; Dold 1958)

**Sources**: [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Homological Reindexing Shift from Cochain Complexes to Chain Complexes

`PaperLib.AlgebraicTopology.SimplicialSet.DoldKan.CochainShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/DoldKan/CochainShift.lean) · 43 public theorems · 18 definitions · 982 lines

This module formalizes the degree-$n$ homological reindexing shift functor $\tau_{\le n} : \mathrm{Ch}^{\ge 0}(\mathcal{A}) \to \mathrm{Ch}_{\ge 0}(\mathcal{A})$ sending a nonnegatively graded cochain complex $K^\bullet$ to the nonnegatively graded chain complex $K_{n-\bullet}$ with $(K_{n-\bullet})_q = K^{n-q}$ for $q \le n$ and $(K_{n-\bullet})_q = 0$ for $q > n$, together with its short-complex comparisons, higher-degree vanishing, natural homology isomorphisms $H_q(K_{n-\bullet}) \cong H^{n-q}(K^\bullet)$, and a concrete non-degenerate witness in `AddCommGrpCat.{0}`.

**Main declarations**

- `PaperLib.CategoryTheory.cochainToChainShiftObj`, `PaperLib.CategoryTheory.cochainToChainShift`, `PaperLib.CategoryTheory.instPreservesZeroMorphismsCochainToChainShift`, `PaperLib.CategoryTheory.instAdditiveCochainToChainShift`: degree-$n$ cochain-to-chain shift complex and functor $\mathrm{Ch}^{\ge 0}(\mathcal{A}) \to \mathrm{Ch}_{\ge 0}(\mathcal{A})$.
- `PaperLib.CategoryTheory.isZero_cochainToChainShiftObj_X`, `PaperLib.CategoryTheory.isZero_cochainToChainShift_obj_X`, `PaperLib.CategoryTheory.isZero_cochainToChainShift_homology`: vanishing of $(K_{n-\bullet})_q$ and $H_q(K_{n-\bullet})$ for $q > n$.
- `PaperLib.CategoryTheory.shortComplex_homologyMap_ext_of_τ₂_eq`, `PaperLib.CategoryTheory.shortComplexHomologyIsoOfCompEqId`: middle-component homology extensionality and homology isomorphism criterion for short complexes in an abelian category.
- `PaperLib.CategoryTheory.cochainToChainShiftScMidIso`, `PaperLib.CategoryTheory.cochainToChainShiftScIso`, `PaperLib.CategoryTheory.cochainToChainShiftTopScHom`, `PaperLib.CategoryTheory.cochainToChainShiftTopScInv`, `PaperLib.CategoryTheory.cochainToChainShiftZeroScHom`, `PaperLib.CategoryTheory.cochainToChainShiftZeroScInv`: short-complex comparisons at intermediate and boundary degrees.
- `PaperLib.CategoryTheory.cochainToChainShiftHomologyTopIso`, `PaperLib.CategoryTheory.cochainToChainShiftHomologyIso`, `PaperLib.CategoryTheory.cochainToChainShiftHomologyZeroIso`, `PaperLib.CategoryTheory.cochainToChainShiftHomologyIsoOfTruncated`, `PaperLib.CategoryTheory.cochainToChainShiftHomologyIsoOfIsZeroX`, `PaperLib.CategoryTheory.cochainToChainShiftHomologyIsoOfIsStrictlyLE`: natural homology isomorphisms $H_q(K_{n-\bullet}) \cong H^{n-q}(K^\bullet)$ and bounded-above specializations.
- `PaperLib.CategoryTheory.mulTwoCochainComplex`, `PaperLib.CategoryTheory.mulTwoCochainComplex_d_zero_one_ne_zero`, `PaperLib.CategoryTheory.not_isZero_mulTwoCochainComplex_homology_one`, `PaperLib.CategoryTheory.not_isZero_cochainToChainShift_mulTwo_homology_zero`, `PaperLib.CategoryTheory.isZero_cochainToChainShift_mulTwo_homology_two`, `PaperLib.CategoryTheory.nontrivial_mulTwoCochainComplex_homology_one`, `PaperLib.CategoryTheory.nontrivial_cochainToChainShift_mulTwo_homology_zero`: non-degenerate witnesses in `AddCommGrpCat.{0}`.

**Literature-linked results**

- *theorem, close match* — Natural homology isomorphisms H_i(C(K, n)) ≅ H^{n - i}(K) for 0 &lt; i &lt; n and for cochain complexes strictly truncated above degree n. (4 declarations; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*


### The Cosimplicial Dold–Kan Correspondence

`PaperLib.AlgebraicTopology.SimplicialSet.DoldKan.Cosimplicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/DoldKan/Cosimplicial.lean) · 34 public theorems · 17 definitions · 706 lines

This file establishes the cosimplicial Dold–Kan correspondence `CosimplicialObject C ≌ CochainComplex C ℕ`, resolving the cosimplicial dualization TODO in `Mathlib.AlgebraicTopology.DoldKan.Equivalence` for both idempotent complete preadditive categories with finite products (pseudoabelian categories) and abelian categories, together with its split retraction, cochain homotopy equivalence, and cohomology comparison with `AlgebraicTopology.alternatingCofaceMapComplex`.

**Main declarations**

- `PaperLib.AlgebraicTopology.cosimplicialEquivSimplicialOp`: the categorical equivalence `CosimplicialObject C ≌ (SimplicialObject Cᵒᵖ)ᵒᵖ`.
- `PaperLib.AlgebraicTopology.cosimplicialAlternatingIso`: the natural isomorphism identifying the dualized alternating face map complex on `Cᵒᵖ` with `alternatingCofaceMapComplex C`.
- `PaperLib.CategoryTheory.Idempotents.DoldKan.cosimplicialN`, `PaperLib.CategoryTheory.Idempotents.DoldKan.cosimplicialΓ`, `PaperLib.CategoryTheory.Idempotents.DoldKan.cosimplicialEquivalence`: the pseudoabelian cosimplicial Dold–Kan functors and equivalence `CosimplicialObject C ≌ CochainComplex C ℕ`.
- `PaperLib.CategoryTheory.Idempotents.DoldKan.cosimplicialNToAlternatingCoface`, `PaperLib.CategoryTheory.Idempotents.DoldKan.alternatingCofaceToCosimplicialN`, `PaperLib.CategoryTheory.Idempotents.DoldKan.retractCosimplicialN`: the explicit section, retraction, and functorial retract making `cosimplicialN` a direct summand of `alternatingCofaceMapComplex C`.
- `PaperLib.CategoryTheory.Idempotents.DoldKan.homotopyEquivCosimplicialNAlternatingCoface`: the cochain homotopy equivalence between `cosimplicialN.obj X` and `(alternatingCofaceMapComplex C).obj X`.
- `PaperLib.CategoryTheory.Abelian.DoldKan.cosimplicialN`, `PaperLib.CategoryTheory.Abelian.DoldKan.cosimplicialΓ`, `PaperLib.CategoryTheory.Abelian.DoldKan.cosimplicialΓ_def`, `PaperLib.CategoryTheory.Abelian.DoldKan.cosimplicialEquivalence`: the cosimplicial Dold–Kan functors and equivalence for an abelian category `A`.
- `PaperLib.CategoryTheory.Abelian.DoldKan.cosimplicialNHomologyIsoAlternatingCoface`, `PaperLib.CategoryTheory.Abelian.DoldKan.cosimplicialNHomologyNatIsoAlternatingCoface`: the natural cohomology isomorphism `(cosimplicialN.obj X).homology q ≅ ((alternatingCofaceMapComplex A).obj X).homology q`.
- `PaperLib.CategoryTheory.Abelian.DoldKan.cosimplicialTwoTermComplex`, `PaperLib.CategoryTheory.Abelian.DoldKan.not_isZero_alternatingCoface_twoTermComplex_homology_one` and `PaperLib.CategoryTheory.Abelian.DoldKan.isZero_alternatingCoface_twoTermComplex_homology_two`: concrete nontrivial example in `AddCommGrpCat.{0}` separating non-vanishing degree-`1` cohomology from vanishing degree-`2` cohomology.

**Literature-linked results**

- *theorem, exact match* — Deformation retraction of the alternating coface complex onto the cosimplicial normalized cochain complex and natural cohomology isomorphism H^n(N(X)) ≅ H^n(C(X)). (4 declarations; Dold 1958; Kan 1958; Goerss & Jardine 2009)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*; [Kan 1958](https://doi.org/10.1090/s0002-9947-1958-0131873-8), *Functors Involving C.S.S. Complexes*


### Nondegenerate and Normalized Dold–Kan Decompositions

`PaperLib.AlgebraicTopology.SimplicialSet.DoldKan.Nondegenerate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/DoldKan/Nondegenerate.lean) · 78 public theorems · 36 definitions · 1,491 lines

Canonical normalized/degenerate decompositions for simplicial and cosimplicial objects in abelian categories (and concrete `ModuleCat R`), extending `Mathlib.AlgebraicTopology.DoldKan.*` and `PaperLib.AlgebraicTopology.SimplicialSet.DoldKan.Cosimplicial`.

**Main declarations**

- `PaperLib.AlgebraicTopology.DoldKan.homotopyQInftyToZero`, `PaperLib.AlgebraicTopology.DoldKan.degenerateSubobject`, `PaperLib.AlgebraicTopology.degenerateComplex`, `PaperLib.AlgebraicTopology.alternatingFaceMapComplexIsoNormalizedBiprodDegenerate`, `PaperLib.AlgebraicTopology.isZero_degenerateComplex_homology`, `PaperLib.AlgebraicTopology.instIsIsoNormalizedToNondegenerateQuotient`, `PaperLib.AlgebraicTopology.homotopyEquivAlternatingFaceMapNondegenerateQuotient`: simplicial splitting `K[X] ≅ N[X] ⊞ D[X]`, acyclicity of `D[X]`, and `N[X] ≅ K[X] / D[X]`.
- `PaperLib.AlgebraicTopology.DoldKan.cosimplicialPInfty`, `PaperLib.AlgebraicTopology.DoldKan.cosimplicialQInfty`, `PaperLib.AlgebraicTopology.DoldKan.homotopyCosimplicialQInftyToZero`, `PaperLib.AlgebraicTopology.DoldKan.cosimplicialNormalizedSubobject`, `PaperLib.AlgebraicTopology.DoldKan.cosimplicialDegenerateSubobject`, `PaperLib.AlgebraicTopology.cosimplicialNormalizedComplex`, `PaperLib.AlgebraicTopology.cosimplicialDegenerateComplex`: dual cochain projectors and normalized (`⋂ i, ker (X.σ i)`) / degenerate (`⨆ k, im (X.δ k.succ)`) subcomplexes.
- `PaperLib.AlgebraicTopology.alternatingCofaceMapComplexIsoNormalizedBiprodDegenerate`, `PaperLib.AlgebraicTopology.cosimplicialNormalizedIsoCosimplicialN`, `PaperLib.AlgebraicTopology.instIsIsoCosimplicialNormalizedToNondegenerateQuotient`, `PaperLib.AlgebraicTopology.isZero_cosimplicialDegenerateComplex_homology`, `PaperLib.AlgebraicTopology.homotopyEquivCosimplicialNormalizedAlternatingCoface`, `PaperLib.AlgebraicTopology.homotopyEquivAlternatingCofaceNondegenerateQuotient`: cosimplicial splitting `C[X] ≅ N_co[X] ⊞ D_co[X]`, `N_co[X] ≅ cosimplicialN.obj X`, `N_co[X] ≅ C[X] / D_co[X]`, and cochain homotopy equivalences.
- `PaperLib.CategoryTheory.CosimplicialObject`: `cosimplicialNormalizedSubmodule`, `cosimplicialDegenerateSubmodule`, `isCompl_cosimplicialNormalizedSubmodule_degenerateSubmodule`, `cosimplicialNormalizedToQuotientLinearEquiv` (`ModuleCat R` submodule characterizations), plus `[Nontrivial]` witnesses in `AddCommGrpCat.{0}`.

**Literature-linked results**

- *theorem, exact match* — Split short exactness of 0 → D(X) → C(X) → N(X) → 0, contractibility and vanishing homology of the degenerate subcomplex D(X), and the complementary submodule decomposition for R-modules. (5 declarations; Dold 1958; Kan 1958; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*; [Kan 1958](https://doi.org/10.1090/s0002-9947-1958-0131873-8), *Functors Involving C.S.S. Complexes*


### Presheaf and Sheaf Dold–Kan Equivalences and Base-Comma Filtered Colimits

`PaperLib.AlgebraicTopology.SimplicialSet.DoldKan.Presheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/DoldKan/Presheaf.lean) · 60 public theorems · 46 definitions · 1,059 lines

This module lifts the pseudoabelian and abelian Dold–Kan equivalences to presheaves and sheaves on categories and Grothendieck sites, defines Eilenberg–Mac Lane simplicial presheaves and simplicial homotopy group objects for chain and cochain presheaves, and proves that pullback simplicial homotopy groups along $u : \mathcal{B} \to \mathcal{T}$ commute with colimits over the base comma category $(u^{\mathrm{op}} \downarrow X^{\mathrm{op}})$, with a concrete `AddCommGrpCat.{0}` witness on `Fin 2`.

**Main declarations**

- `PaperLib.CategoryTheory.Idempotents.DoldKan.presheafN`, `PaperLib.CategoryTheory.Idempotents.DoldKan.presheafΓ`, `PaperLib.CategoryTheory.Idempotents.DoldKan.presheafEquivalence`, `PaperLib.CategoryTheory.Idempotents.DoldKan.sheafN`, `PaperLib.CategoryTheory.Idempotents.DoldKan.sheafΓ`, `PaperLib.CategoryTheory.Idempotents.DoldKan.sheafEquivalence`: pseudoabelian presheaf and sheaf Dold–Kan equivalences and limit/colimit preservation instances on `Idempotents.DoldKan.N` and `Γ`.
- `PaperLib.CategoryTheory.presheafNormalizedMooreComplex`, `PaperLib.CategoryTheory.presheafDoldKanGamma`, `PaperLib.CategoryTheory.presheafDoldKanEquivalence`, `PaperLib.CategoryTheory.sheafNormalizedMooreComplex`, `PaperLib.CategoryTheory.sheafDoldKanGamma`, `PaperLib.CategoryTheory.sheafDoldKanEquivalence`, `PaperLib.CategoryTheory.sheafΓCompDoldKanNIso`, `PaperLib.CategoryTheory.sheafΓCompDoldKanGammaIso`: abelian presheaf and sheaf Dold–Kan equivalences with evaluation, restriction, forgetful, and global-sections natural isomorphisms.
- `PaperLib.CategoryTheory.doldKanKPresheaf`, `PaperLib.CategoryTheory.doldKanCochainKPresheaf`, `PaperLib.CategoryTheory.doldKanPiFunctor`, `PaperLib.CategoryTheory.doldKanPiObj`, `PaperLib.CategoryTheory.doldKanPiMap`, `PaperLib.CategoryTheory.doldKanPiIsoCohomology`, `PaperLib.CategoryTheory.doldKanCochainPiIsoCohomology`, `PaperLib.CategoryTheory.isZero_doldKanCochainPiObj`: Eilenberg–Mac Lane simplicial presheaves, simplicial homotopy group functors/objects, homology/cohomology isomorphisms, and higher-degree vanishing.
- `PaperLib.CategoryTheory.isFiltered_costructuredArrow_op_iff_isCofiltered_structuredArrow`, `PaperLib.CategoryTheory.isFiltered_costructuredArrow_op_of_representablyFlat`, `PaperLib.CategoryTheory.preservesColimitsOfShape_costructuredArrow_homologyFunctor`, `PaperLib.CategoryTheory.preservesColimitsOfShape_costructuredArrow_of_representablyFlat`, and `PaperLib.CategoryTheory.preservesColimitsOfShape_costructuredArrow_of_isCofiltered_structuredArrow` (base-comma filteredness duality and $(\mathrm{AB5})$ homology colimit preservation).
- `PaperLib.CategoryTheory.doldKanPullbackPiIsoColimCohomology`, `PaperLib.CategoryTheory.ι_doldKanPullbackPiIsoColimCohomology_inv`, `PaperLib.CategoryTheory.doldKanCochainPullbackPiIsoColimCohomology`, `PaperLib.CategoryTheory.ι_doldKanCochainPullbackPiIsoColimCohomology_inv`, `PaperLib.CategoryTheory.doldKanPullbackPiIsoColimCohomologyOfAB5`, `PaperLib.CategoryTheory.doldKanCochainPullbackPiIsoColimCohomologyOfAB5`: commutation of pullback homotopy groups with base-comma colimits and `AB5OfSize` / cofiltered / flat specializations.
- `PaperLib.CategoryTheory.mulTwoCochainPresheaf`, `PaperLib.CategoryTheory.isFiltered_costructuredArrow_id_fin_two_zero`, `PaperLib.CategoryTheory.not_isZero_doldKanCochainPullbackPi_mulTwo`, `PaperLib.CategoryTheory.isZero_doldKanCochainPiObj_mulTwo_above`, `PaperLib.CategoryTheory.nontrivial_doldKanCochainPullbackPi_mulTwo`: `AddCommGrpCat.{0}` witness on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Cosimplicial/cochain Dold–Kan equivalences for presheaves and sheaves together with filtered-colimit commutation of Kan pullback cohomology under AB5 or representable flatness. (5 declarations; Jardine 2015; Kashiwara & Schapira 2006)

**Sources**: [Jardine 2015](https://doi.org/10.1007/978-1-4939-2300-7), *Local Homotopy Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Kan's Extension Functor `Ex` and the `Ex^∞` Tower

`PaperLib.AlgebraicTopology.SimplicialSet.ExFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/ExFunctor.lean) · 78 public theorems · 25 definitions · 1,055 lines

This module develops Kan's right adjoint extension functor `SSet.ex : SSet.{u} ⥤ SSet.{u}` to barycentric subdivision `SSet.sd`, Kan's natural embedding `SSet.toEx : 𝟭 SSet ⟶ SSet.ex` (the right adjoint mate of Barratt's last-vertex transformation `SSet.lastVertex`), and Kan's sequential colimit functor `SSet.exInfty : SSet.{u} ⥤ SSet.{u}`:

1. **Representable simplex equivalence and `toEx`**: `SSet.exObjEquiv` identifies `(ex.obj X) _⦋n⦌` with `SimplexCategory.sd.obj ⦋n⦌ ⟶ X`, bridged to `sdExAdjunction` and `stdSimplex.sdIso`. Transposing `SSet.lastVertex` yields `SSet.toEx`, characterized via counit and `sdLastVertex`.
2. **Iterated tower and `exInfty`**: `SSet.exIter` (`Ex^k`), transitions `SSet.exIterStep`, sequential diagram `SSet.exTower : ℕ ⥤ (SSet ⥤ SSet)`, colimit `SSet.exInfty` (with objectwise comparisons `SSet.exInftyIsoFlipCompColim`, `SSet.exInftyObjIsoColimit`), and `SSet.toExInfty`.
3. **Structural properties and sharpness**: limit and monomorphism preservation for `ex`, `exIter k`, and `exInfty`; explicit retraction `SSet.exSimplexRetraction`, universal monomorphism instances, degree-`0` and `π₀` equivalences, discrete rigidity (`constExIso`, `constExInftyIso`), and `Δ[1]` sharpness (`card ((ex.obj Δ[1]) _⦋1⦌) = 5 ≠ 3 = card (Δ[1] _⦋1⦌)`).

**Main declarations**

- `SSet.exObjEquiv`, `SSet.exObjZeroEquiv`, `SSet.toEx`, `SSet.exSimplexRetraction`, `SSet.toExZeroEquiv`, `SSet.π₀ExEquiv`, `SSet.constExIso`, `SSet.exStdSimplexEquiv`.
- `SSet.exIter`, `SSet.exIterStep`, `SSet.exTower`, `SSet.exTowerObj`, `SSet.exInfty`, `SSet.exIterToExInfty`, `SSet.toExInfty`, `SSet.exInftyIsoFlipCompColim`, `SSet.exInftyObjIsoColimit`, `SSet.toExInftyZeroEquiv`, `SSet.π₀ExInftyEquiv`, `SSet.constExInftyIso`.
- `SSet.sd_map_toEx_counit`, `SSet.exObjEquiv_toEx_app_apply`, `SSet.mono_ex_map`, `SSet.instMonoToExApp`, `SSet.bijective_toEx_app_zero`, `SSet.bijective_mapπ₀_toEx`, `SSet.instIsIsoToExConst`, `SSet.card_ex_stdSimplex_one_one`, `SSet.not_isIso_toEx_stdSimplex_one`.
- `SSet.mono_exInfty_map`, `SSet.instMonoToExInftyApp`, `SSet.bijective_toExInfty_app_zero`, `SSet.bijective_mapπ₀_toExInfty`, `SSet.instIsIsoToExInftyConst`, `SSet.not_isIso_toExInfty_stdSimplex_one`.

**Literature-linked results**

- *theorem, exact match* — Monomorphism preservation, connectedness invariance, and strictness witness on Delta[1] for Ex and Ex^infty. (4 declarations; Kan 1957)

**Sources**: [Kan 1957](https://doi.org/10.2307/2372558), *On c.s.s. Complexes*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Simplicial Mapping Cones and Finite Simplicial Models of Finite CW Complexes

`PaperLib.AlgebraicTopology.SimplicialSet.FiniteCWModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/FiniteCWModel.lean) · 12 public theorems · 13 definitions · 744 lines

This module constructs the simplicial cone `SSet.cone L` and the simplicial mapping cone `SSet.mappingCone φ` for a morphism `φ : L ⟶ K` in `SSet.{u}`, proves that `SSet.coneIncl L` is a monomorphism, that `|SSet.cone L|` is contractible, that `SSet.cone L` and `SSet.mappingCone φ` preserve `SSet.Finite`, and that geometric realization identifies `|SSet.mappingCone φ|` up to homotopy equivalence with `TauCeti.MappingCone |φ|`.

**Main declarations**

- `SSet.instFinitePushout`, `SSet.coprodToTopHomeomorph`: finiteness of pushouts of finite simplicial sets and the canonical homeomorphism `|X ⨿ Y| ≃ₜ |X| ⊕ |Y|`.
- `SSet.cone`, `SSet.cone_def`, `SSet.coneIncl`, `SSet.coneIncl_def`, `SSet.coneApex`, `SSet.coneApex_def`, `SSet.instMonoConeIncl`, `SSet.instFiniteCone`, `SSet.instContractibleSpaceToTopCone`: the simplicial cone, its base monomorphism, finiteness, and contractibility of its geometric realization.
- `SSet.mappingCone`, `SSet.mappingCone_def`, `SSet.mappingConeBase`, `SSet.mappingConeBase_def`, `SSet.instFiniteMappingCone`, `SSet.mappingConeToTopHomotopyEquiv`: the simplicial mapping cone, preservation of finiteness, and the homotopy equivalence `|SSet.mappingCone φ| ≃ₕ TauCeti.MappingCone (SSet.toTop.map φ).hom`.
- `SSet.isConnected_of_homotopyEquiv_toTop`: connectedness bridge from `[PathConnectedSpace X]` and `|K| ≃ₕ X` to `K.IsConnected`.
- `SSet.boundaryToTopHomeomorphSupSphere`, `SSet.exists_finite_sSet_homotopyEquiv_of_approx`: finite CW complex to finite simplicial set induction parameterized by finite simplicial approximation.
- `SSet.finite_boundary_two`, `SSet.boundaryTwoToTopHomeomorphCircle`, `SSet.isConnected_boundary_two`, `SSet.not_isConnected_coprod_stdSimplex_zero`: domain-authentic `[Nontrivial]` witnesses on `∂Δ[2]` and `Δ[0] ⨿ Δ[0]`.

**Literature-linked results**

- *theorem, exact match* — Finite simplicial model theorem for spaces of finite CW type via cell-by-cell mapping-cone induction and simplicial approximation. (2 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Finite Simplicial Realizations, Product Quotients, and Connected-Strict-Fibers Criterion

`PaperLib.AlgebraicTopology.SimplicialSet.FiniteRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/FiniteRealization.lean) · 6 public theorems · 1 definitions · 911 lines

This module provides two reusable Layer 3 simplicial-set theorems:

1. **Product Quotient for Finite Simplicial Realizations**: For any finite simplicial set `K` (`[K.Finite]`), the geometric realization `|K|` is compact Hausdorff, so the canonical nondegenerate-simplex cover `∐_{σ ∈ K.N} |Δ[σ.dim]| → |K|` is proper (`IsProperMap`). Consequently, for an *arbitrary* topological space `U` (no local compactness required), `∐_{σ} (|Δ[σ.dim]| × U) → |K| × U` is a closed surjective quotient map (`SSet.continuous_toTop_prod_of_finite_iff`).
2. **Connected-Strict-Fibers Weak Homotopy Equivalence Criterion for Kan Complexes**: Let `φ : A ⟶ B` be a morphism between Kan complexes such that for every finite simplicial set `K` and every `b : K ⟶ B`, the strict fiber `SSet.ihomOver φ b` of `(ihom K).map φ` over `b` is connected (`(SSet.ihomOver φ b).IsConnected`). Then `φ` induces bijections on `π₀` and on all positive homotopy groups `KanComplex.π (n + 1)` at every base vertex, hence is a weak homotopy equivalence (`SSet.isWeakHomotopyEquivalence_of_isConnected_ihomOver`) and a Kan–Quillen weak equivalence (`SSet.weakEquivalence_of_isConnected_ihomOver`).

**Main declarations**

- `SSet.finite_sigma_nonDegenerate`: bridge `[K.Finite] → Finite (Σ n, K.nonDegenerate n)`.
- `SSet.instCompactSpaceToTopOfFinite`, `SSet.instT2SpaceToTopOfFinite`: compactness and Hausdorffness of `|K|` for `[K.Finite]`.
- `SSet.continuous_toTop_prod_of_finite_iff`: for finite `K` and arbitrary `U, V`, a function `|K| × U → V` is continuous iff its precomposition with `toTopObjMk x × id` is continuous for every simplex `x : K _⦋n⦌`.
- `SSet.isWeakHomotopyEquivalence_of_isConnected_ihomOver`: connected strict fibers of `(ihom K).map φ` for all finite `K` imply `SSet.IsWeakHomotopyEquivalence φ` for Kan complexes `A, B`.
- `SSet.weakEquivalence_of_isConnected_ihomOver`: Kan–Quillen `modelCategoryQuillen.WeakEquivalence` corollary.
- `SSet.exists_not_isConnected_ihomOver_of_bool_to_punit`: nontrivial separation witness showing the connected-strict-fibers hypothesis is sharp.

**Literature-linked results**

- *theorem, close match* — Properness of the nondegenerate-simplex cover of a finite simplicial set and universal product quotient property. (3 declarations; Milnor 1957)
- *theorem, close match* — Connected-strict-fibers weak homotopy equivalence criterion for morphisms between Kan complexes. (2 declarations; Goerss & Jardine 2009)

**Sources**: [Milnor 1957](https://doi.org/10.2307/1969967), *The Geometric Realization of a Semi-Simplicial Complex*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Pointed Simplicial Homotopy Group Functor Bridge

`PaperLib.AlgebraicTopology.SimplicialSet.KanHomotopyFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/KanHomotopyFunctor.lean) · 87 public theorems · 26 definitions · 1,052 lines

This module connects `SSet.KanComplex.π` with `TauCeti.PointedSSet`, establishing functoriality, universal descent, isomorphism and retract invariance, binary product preservation, and concrete groupoid-nerve evaluations under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedBaseVertex`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPi`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiMap`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiMapHom`: pointed homotopy groups and induced maps and homomorphisms.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiFunctor`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiFunctorUnitIso`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiFunctorCounitIso`: functor to `Pointed` and simplicial-pointed equivalence bridges.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiEquivOfIso`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiMulEquivOfIso`: equivalences and group isomorphisms induced by pointed isomorphisms.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedProd`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedProdFst`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedProdSnd`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedProdLift`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedProdIsLimit`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.kanHomotopyGroupProdEquiv`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.kanHomotopyGroupProdMulEquiv`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiProdEquiv`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiProdMulEquiv`: binary products of pointed simplicial sets and product equivalences of homotopy groups.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedStdSimplexZero`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedDiscretePUnit`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedNerveInt`: concrete terminal and groupoid-nerve pointed simplicial sets.

**Main results**

- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.kanHomotopyGroup_map_id_comp`: functorial identity and composition laws.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPiFunctor_unitIso_counitIso_triangle`: triangle compatibility with `TauCeti.PointedSSet.simplicialPointedEquivalence`.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPi_lift_unique`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPi_lift_comp_map`: universal descent and naturality of lifting.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.kanComplex_of_iso`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.kanComplex_of_retract`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.kanHomotopyGroup_isoEquiv_pointed`: Kan complex closure under isomorphism and retract, pointed isomorphism invariance, and retract splitting.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.kanComplex_prod`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.kanComplex_pointedProd`: binary product closure for Kan complexes.
- `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPi_stdSimplexZero_subsingleton`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPi_discretePUnit_subsingleton`, `PaperLib.AlgebraicTopology.PointedKanDeltaInterop.pointedPi_nerveInt_nontrivial`: triviality for `Δ[0]` and discrete point nerves, and nontriviality of `π₁(Bℤ)`.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*


### Locally Finite Simplicial Sets, Vertex Stars, and Proper Cell Covers

`PaperLib.AlgebraicTopology.SimplicialSet.LocallyFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/LocallyFinite.lean) · 9 public theorems · 5 definitions · 576 lines

Develops combinatorial local finiteness (`SSet.LocallyFinite`) for simplicial sets `X : SSet.{u}` and its five-way equivalence with topological local compactness of `|X|` and properness of the canonical nondegenerate cell covers:

1. **Combinatorial definition (`SSet.LocallyFinite`)**: A simplicial set `X : SSet.{u}` is *locally finite* when every nondegenerate simplex `t : X.N` lies in only finitely many principal upper intervals `Set.Ici t` in the poset `X.N`. Every finite simplicial set `[X.Finite]` is locally finite (`SSet.LocallyFinite.of_finite`).
2. **Five-way combinatorial–topological equivalence (`SSet.locallyFinite_tfae`)**: For every `X : SSet.{u}`, the following are equivalent:
- `X.LocallyFinite` (`∀ t : X.N, (Set.Ici t).Finite`);
- finite vertex stars (`∀ v : X _⦋0⦌, (Set.ofPred fun s : X.N ↦ v ∈ s.subcomplex.obj (op ⦋0⦌)).Finite`);
- local compactness of the geometric realization (`LocallyCompactSpace |X|`);
- properness (`IsProperMap`) of the standard-simplex cover `SSet.nonDegenerateStdCover X : (Σ s : X.N, |Δ[s.dim]|) → |X|`;
- properness (`IsProperMap`) of the monogenous-subcomplex cover `SSet.nonDegenerateSubcomplexCover X : (Σ s : X.N, |(X.functorN.obj s)|) → |X|`.
3. **Separation witnesses**:
- `nerve (Discrete α)` is locally finite for every `α : Type u` (`SSet.instLocallyFiniteNerveDiscrete`), whereas `nerve (Discrete (ULift ℕ))` is not finite (`SSet.not_finite_nerve_discrete_nat`);
- `nerve (ULift ℕ)` (under the standard linear order on `ℕ`) is not locally finite (`SSet.not_locallyFinite_nerve_nat`).

**Main declarations**

- `SSet.LocallyFinite`, `SSet.locallyFinite_def`, `SSet.LocallyFinite.of_finite`.
- `SSet.nonDegenerateStdCover`, `SSet.nonDegenerateSubcomplexCover`, `SSet.surjective_nonDegenerateStdCover`, `SSet.surjective_nonDegenerateSubcomplexCover`.
- `SSet.locallyFinite_tfae`, `SSet.locallyCompactSpace_toTop_iff_locallyFinite`, `SSet.instLocallyCompactSpaceToTopOfLocallyFinite`, `SSet.isProperMap_nonDegenerateStdCover_iff_locallyFinite`, `SSet.isProperMap_nonDegenerateSubcomplexCover_iff_locallyFinite`.
- `SSet.instLocallyFiniteNerveDiscrete`, `SSet.not_finite_nerve_discrete_nat`, `SSet.not_locallyFinite_nerve_nat`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between combinatorial local finiteness, finite vertex stars, local compactness of |X|, and properness of canonical cell covers. (4 declarations; Fritsch & Piccinini 1990)

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Pullbacks of Proper Cell Covers and Realizations of Locally Finite Simplicial Sets

`PaperLib.AlgebraicTopology.SimplicialSet.LocallyFiniteRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/LocallyFiniteRealization.lean) · 19 public theorems · 12 definitions · 1,456 lines

Develops base change of colimits along proper topological covers in `TopCat.{u}` and `DeltaGenerated.{u}`, specializing to geometric realizations of locally finite simplicial sets:

1. **Categorical pullback-colimit comparison (`CategoryTheory.Limits.pullbackColimitComparison`)**: Given a diagram `D : J ⥤ C`, a cocone `c₀ : Cocone D`, and morphisms `φ : c₀.pt ⟶ A` and `f : B ⟶ A` in a category `C` with pullbacks, `pullbackDiagram D c₀ φ f` sends `j` to `pullback (c₀.ι.app j ≫ φ) f`, `pullbackCocone D c₀ φ f` has apex `pullback φ f`, and `pullbackColimitComparison D c₀ φ f : colimit (pullbackDiagram D c₀ φ f) ⟶ pullback φ f` commutes over `B` via `pullbackColimitToBase`.
2. **Base change along proper covers in `TopCat.{u}` and `DeltaGenerated.{u}`**:
- For any proper surjection `(Σ i : ι, E i) → Z` in `TopCat.{u}` and arbitrary morphisms `φ : Z ⟶ A` and `f : B ⟶ A` (with no separation assumptions on `A` or `B`), the pulled-back sigma cover `(Σ i : ι, pullback (g i ≫ φ) f) → pullback φ f` is a quotient map (`TopCat.isQuotientMap_pullback_sigma_of_isProperMap`), and whenever `c₀` is a colimit cocone with proper sigma cover, `pullbackCocone D c₀ φ f` is a colimit cocone in `TopCat.{u}` (`TopCat.isColimitPullbackCoconeOfIsProperMap`, `TopCat.isIso_pullbackColimitComparison_of_isProperMap`).
- For `[X.LocallyFinite]`, this gives unconditional `TopCat.{u}` pullback-colimit isomorphisms over `X.functorN` (`SSet.isIso_pullbackColimitComparison_functorN_toTop`) and, when `[X.Nonsingular]`, over `X.functorN'` (`SSet.isIso_pullbackColimitComparison_functorN'_toTop`).
- Whenever `[X.LocallyFinite]` holds and every naive `TopCat.{u}` simplex fiber product (for `|Δ[s.dim]|` or `|s.subcomplex|`) is `DeltaGeneratedSpace`, the naive total pullback `pullback φ f` is `DeltaGeneratedSpace` (`SSet.deltaGeneratedSpace_pullback_toTop_of_stdSimplex`, `SSet.deltaGeneratedSpace_pullback_toTop_of_functorN`), its coreflection counit is an isomorphism (`SSet.isIso_counit_pullback_toTop_of_stdSimplex`), and the `DeltaGenerated.{u}` comparison morphism `colimit (f^*(|Δ_•|)) ⟶ f^*(|X|)` is an isomorphism (`SSet.isIso_pullbackColimitComparison_functorN_toDeltaGenerated`, `SSet.isIso_pullbackColimitComparison_functorN'_toDeltaGenerated`, and unconditionally along open embeddings `SSet.isIso_pullbackColimitComparison_functorN_of_isOpenEmbedding`).
3. **Horn counterexample in `DeltaGenerated.{u}`**: Even on the finite nonsingular horn `Λ[2, 1] : SSet.{u}` over `A = ULift ℝ` and `B = ULift [0, 1]`, the unconditional `DeltaGenerated.{u}` pullback-colimit comparison fails to be an isomorphism (`SSet.exists_horn_not_isIso_pullbackColimitComparison_toDeltaGenerated`).

**Main declarations**

- `CategoryTheory.Limits.pullbackDiagram`, `CategoryTheory.Limits.pullbackCocone`, `CategoryTheory.Limits.pullbackColimitComparison`, `CategoryTheory.Limits.pullbackColimitToBase`.
- `TopCat.isQuotientMap_pullback_sigma_of_isProperMap`, `TopCat.coconeSigmaCover`, `TopCat.isQuotientMap_pullbackCocone_sigma`, `TopCat.isColimitPullbackCoconeOfIsProperMap`, `TopCat.isIso_pullbackColimitComparison_of_isProperMap`, `DeltaGenerated.isoPullbackToTop`, `DeltaGenerated.isIso_pullbackColimitComparison_of_toTop`.
- `SSet.isIso_pullbackColimitComparison_functorN_toTop`, `SSet.isIso_pullbackColimitComparison_functorN'_toTop`, `SSet.deltaGeneratedSpace_pullback_toTop_of_stdSimplex`, `SSet.deltaGeneratedSpace_pullback_toTop_of_functorN`, `SSet.isIso_counit_pullback_toTop_of_stdSimplex`, `SSet.isIso_pullbackColimitComparison_functorN_toDeltaGenerated`, `SSet.isIso_pullbackColimitComparison_functorN'_toDeltaGenerated`, `SSet.isIso_pullbackColimitComparison_functorN_of_isOpenEmbedding`, `SSet.exists_horn_not_isIso_pullbackColimitComparison_toDeltaGenerated`.

**Literature-linked results**

- *theorem, close match* — Base change of colimits along proper cell covers for locally finite simplicial sets in TopCat and DeltaGenerated. (5 declarations; Fritsch & Piccinini 1990)

**Sources**: [Vogt 1971](https://doi.org/10.1007/bf01222616), *Convenient categories of topological spaces for homotopy theory*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Minimal Kan Fibrations and Minimal Kan Complexes

`PaperLib.AlgebraicTopology.SimplicialSet.MinimalKan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/MinimalKan.lean) · 43 public theorems · 10 definitions · 948 lines

This module develops Quillen and Gabriel–Zisman's theory of minimal Kan fibrations and minimal Kan complexes on simplicial sets (`SSet`), establishing base-change and fiber permanence, the rigidity theorem that trivial minimal fibrations are isomorphisms, contractible rigidity and unique simplex representatives for homotopy groups, and the skeletal characterization of minimal groupoid nerves together with nontrivial positive and negative witnesses:

1. **Minimal Kan fibrations and minimal Kan complexes (`def:minimal_kan_fibration`)**: we define fiberwise cylinder homotopy relative to `∂Δ[n]` (`SSet.FiberwiseRelBoundaryHomotopic`), minimal Kan fibrations (`SSet.IsMinimalFibration`), and minimal Kan complexes (`SSet.IsMinimalKanComplex`), connect relative boundary homotopies directly to `SSet.RelativeMorphism.Homotopy`, and prove that `X` is a minimal Kan complex if and only if the unique morphism `X ⟶ T` to any terminal simplicial set `T` (in particular `Δ[0]` and `⊤_ SSet`) is a minimal Kan fibration.
2. **Isomorphism invariance, pullback stability, and fiber permanence (`prop:minimal_fibration_pullback_fiber`)**: we show that isomorphisms are minimal Kan fibrations, establish invariance of `SSet.IsMinimalFibration` across `Arrow` isomorphisms and commuting isomorphism squares as well as invariance of `SSet.IsMinimalKanComplex` under isomorphisms, prove pullback stability (`SSet.IsMinimalFibration.of_isPullback`) and preimage restriction stability (`A.fromPreimage p`), and deduce that every fiber `SSet.fiber p y` of a minimal Kan fibration is a minimal Kan complex.
3. **Quillen–Gabriel–Zisman rigidity (`thm:trivial_minimal_fibration_iso`)**: we prove that any minimal Kan fibration having the right lifting property with respect to all monomorphisms (or equivalently admitting a Dold `SSet.Shrinking`) is an isomorphism in `SSet`.
4. **Contractible rigidity and unique homotopy representatives (`cor:minimal_kan_rigidity_homotopy`)**: for a minimal Kan complex `X`, we prove that `X` is weakly contractible if and only if `X` is terminal (`Nonempty (Limits.IsTerminal X)` or `IsIso` to `Δ[0]`), that `π₀.mk : X _⦋0⦌ → π₀ X` is bijective (`SSet.π₀EquivOfIsMinimalKanComplex`), and that in every degree `n : ℕ` (both `n = 0` and `n + 1`) pointed simplices are homotopic relative to `∂Δ[n]` if and only if they are equal, making `KanComplex.π.mk` an explicit bijection (`SSet.KanComplex.πEquivPtSimplex`).
5. **Groupoid nerve characterization and nontrivial witnesses (`thm:groupoid_nerve_minimal_kan`)**: for any groupoid `C`, we prove `IsMinimalKanComplex (nerve C) ↔ Skeletal C`, deduce that `nerve (SingleObj G)` is a minimal Kan complex for every group `G` with `π₁(B G, *) ≃* Gᵐᵒᵖ` (`π₁(B G, *) ≃* G` when `G` is commutative, specialized to `Multiplicative ℤ` as a nontrivial positive witness), and exhibit `nerve (Codiscrete Bool)` as a Kan complex with nontrivial `0`-simplices and `1`-simplices that is not a minimal Kan complex.

**Main declarations**

- `SSet.FiberwiseRelBoundaryHomotopic`, `SSet.IsMinimalFibration`, `SSet.isMinimalFibration_iff`, `SSet.IsMinimalKanComplex`, `SSet.isMinimalKanComplex_iff`, `SSet.RelativeMorphism.Homotopy.eq_of_isMinimalKanComplex`, `SSet.isMinimalKanComplex_iff_isMinimalFibration_isTerminal_from`, `SSet.isMinimalKanComplex_iff_isMinimalFibration_to_stdSimplex_zero`, `SSet.isMinimalKanComplex_iff_isMinimalFibration_terminal_from`.
- `SSet.IsMinimalFibration.of_arrow_iso`, `SSet.isMinimalFibration_arrow_iso_iff`, `SSet.IsMinimalKanComplex.of_iso`, `SSet.isMinimalKanComplex_congr`, `SSet.IsMinimalFibration.of_isPullback`, `SSet.Subcomplex.isPullback_fromPreimage`, `SSet.Subcomplex.isMinimalFibration_fromPreimage`, `SSet.fiber.isPullback`, `SSet.fiber.isMinimalKanComplex`.
- `SSet.isIso_of_isMinimalFibration_of_rlp_monomorphisms`, `SSet.isIso_of_isMinimalFibration_of_shrinking`, `SSet.isIso_iff_rlp_monomorphisms_of_isMinimalFibration`.
- `SSet.isWeaklyContractible_iff_nonempty_isTerminal`, `SSet.isWeaklyContractible_iff_isIso_to_stdSimplex_zero`, `SSet.bijective_π₀_mk`, `SSet.π₀EquivOfIsMinimalKanComplex`, `SSet.PtSimplex.nonempty_homotopy_iff_eq`, `SSet.KanComplex.bijective_π_mk`, `SSet.KanComplex.πEquivPtSimplex`.
- `CategoryTheory.nerve.isMinimalKanComplex_iff_skeletal`, `CategoryTheory.nerve.instIsMinimalKanComplexSingleObj`, `CategoryTheory.nerve.instNontrivialSingleObjOne`, `CategoryTheory.nerve.singleObjπ₁MulEquivMulOpposite`, `CategoryTheory.nerve.singleObjπ₁MulEquiv`, `CategoryTheory.nerve.singleObjMultiplicativeIntπ₁MulEquiv`, `CategoryTheory.nerve.instNontrivialCodiscrete`, `CategoryTheory.nerve.not_isMinimalKanComplex_codiscrete_bool`, `CategoryTheory.nerve.kanComplex_and_not_isMinimalKanComplex_codiscrete_bool`.

**Literature-linked results**

- *theorem, exact match* — Pullback stability of minimal Kan fibrations, rigidity of trivial minimal fibrations, and skeletal characterization of minimal groupoid nerves. (5 declarations; Quillen 1967)

**Sources**: [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Poset Nerves, Order Complexes, and Simplicial Approximation

`PaperLib.AlgebraicTopology.SimplicialSet.OrderComplexNerve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/OrderComplexNerve.lean) · 8 public theorems · 9 definitions · 738 lines

This module bridges the geometric realization of the simplicial-set nerve of a partially ordered type (`|nerve P|`) with the weak geometric realization of its abstract simplicial order complex (`AbstractSimplicialComplex.Realization (TauCeti.AbstractSimplicialComplex.orderComplex P)`), and establishes the classical simplicial approximation theorem for finite abstract simplicial complexes via edgewise subdivision.

**Main declarations**

- `CategoryTheory.nerve.instFinite`: the nerve of a finite partially ordered type is a finite simplicial set.
- `CategoryTheory.nerve.toTopOrderComplexHomeomorph`: canonical homeomorphism `|nerve P| ≃ₜ AbstractSimplicialComplex.Realization (orderComplex P)` for any partial order `P`.
- `CategoryTheory.nerve.toTopOrderComplexHomeomorph_toTopObjMk_val`: on a simplex `c` with barycentric weights `w`, the homeomorphism pushes `w` forward along `c.obj`.
- `CategoryTheory.nerve.toTopOrderComplexHomeomorph_naturality`: naturality of the homeomorphism with respect to order homomorphisms `f : P →o Q`.
- `CategoryTheory.nerve.maxOrderHom`: the monotone map sending each nonempty finite chain in `Q` to its greatest element.
- `CategoryTheory.nerve.homotopic_orderComplexMap_maxOrderHom_barycentricSubdivision` and `CategoryTheory.nerve.homotopic_nerveMap_maxOrderHom_barycentricSubdivision`: the greatest-element map on the face poset of `orderComplex Q` induces a realization map homotopic to the canonical barycentric subdivision homeomorphism.
- `AbstractSimplicialComplex.exists_edgewise_simplicial_approximation`: classical simplicial approximation theorem for continuous maps between realizations of finite abstract simplicial complexes, using edgewise subdivisions.

**Literature-linked results**

- *theorem, exact match* — Naturality of the poset-nerve/order-complex homeomorphism and simplicial approximation for finite abstract simplicial complexes. (4 declarations; Hatcher 2002)

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; Hatcher 2002, *Algebraic topology*


### Pointed Simplicial Circle and Locally Finite Simplicial Sets

`PaperLib.AlgebraicTopology.SimplicialSet.PointedCircleFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/PointedCircleFiniteness.lean) · 71 public theorems · 12 definitions · 739 lines

This module bridges pointed simplicial sets (`TauCeti.PointedSSet`) and the pointed simplicial circle (`TauCeti.PointedSSet.circle`, underlying `SSet.S1`) with combinatorial local finiteness (`SSet.LocallyFinite`), local compactness of geometric realization, and properness of canonical nondegenerate cell covers. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.SimplicialSet.PointedLocallyFinite`: pointed local finiteness of a pointed simplicial set `X`, defined as local finiteness of `X.right`.
- `PaperLib.AlgebraicTopology.SimplicialSet.simplicialPointedHomEquiv`: hom-set equivalence induced by `TauCeti.PointedSSet.simplicialPointedEquivalence`.
- `PaperLib.AlgebraicTopology.SimplicialSet.nonDegenerateOrderEmbeddingOfMono`: order embedding `X.N ↪o Y.N` on nondegenerate simplices induced by a monomorphism `f : X ⟶ Y`.
- `PaperLib.AlgebraicTopology.SimplicialSet.basepointSubcomplex`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedSubcomplex`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedSubcomplexIncl`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedBasepointSubcomplex`: basepoint subcomplex and canonically pointed subcomplexes containing the `0`-dimensional basepoint.
- `PaperLib.AlgebraicTopology.SimplicialSet.pointedIntervalConst`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedCircleConst`, `PaperLib.AlgebraicTopology.SimplicialSet.toSimplicialPointedCircleHomEquiv`: constant based maps and universal descent equivalence for `TauCeti.PointedSSet.toSimplicialPointed.obj circle`.
- `PaperLib.AlgebraicTopology.SimplicialSet.pointedNerveDiscreteNat`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedNerveNat`: pointed nerves separating finiteness from pointed local finiteness.

**Main results**

- `PaperLib.AlgebraicTopology.SimplicialSet.pointedLocallyFinite_tfae`: six-way characterization of pointed local finiteness combining upper intervals, vertex stars, local compactness of `|X.right|`, and properness of canonical nondegenerate cell covers.
- `PaperLib.AlgebraicTopology.SimplicialSet.locallyFinite_of_iso`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedLocallyFinite_of_iso`, `PaperLib.AlgebraicTopology.SimplicialSet.unitIso_hom_app_point`, `PaperLib.AlgebraicTopology.SimplicialSet.unitIso_inv_app_point`, `PaperLib.AlgebraicTopology.SimplicialSet.counitIso_hom_app_point`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedLocallyFinite_iff_roundtrip`: isomorphism invariance, basepoint preservation, and transfer across `TauCeti.PointedSSet.simplicialPointedEquivalence`.
- `PaperLib.AlgebraicTopology.SimplicialSet.locallyFinite_of_mono`, `PaperLib.AlgebraicTopology.SimplicialSet.locallyFinite_subcomplex_hereditary`, `PaperLib.AlgebraicTopology.SimplicialSet.locallyFinite_iSup_subcomplex_iff`, `PaperLib.AlgebraicTopology.SimplicialSet.locallyFinite_sup_subcomplex_iff`: hereditary local finiteness along monomorphisms, subcomplexes, and finite suprema.
- `PaperLib.AlgebraicTopology.SimplicialSet.finite_simplicialCircle`, `PaperLib.AlgebraicTopology.SimplicialSet.locallyFinite_simplicialCircle`, `PaperLib.AlgebraicTopology.SimplicialSet.simplicialCircle_isPointedLocallyFinite`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedInterval_isPointedLocallyFinite`: finiteness, local finiteness, local compactness, and proper covers of `SSet.S1` and `TauCeti.PointedSSet.circle`.
- `PaperLib.AlgebraicTopology.SimplicialSet.s1_desc_comp`, `PaperLib.AlgebraicTopology.SimplicialSet.circleDesc_app_point`, `PaperLib.AlgebraicTopology.SimplicialSet.circleDesc_comp`, `PaperLib.AlgebraicTopology.SimplicialSet.circleDesc_unique`, `PaperLib.AlgebraicTopology.SimplicialSet.pointedCircleConst_app`: unpointed and based universal descent properties out of `SSet.S1` and `TauCeti.PointedSSet.circle`.
- `PaperLib.AlgebraicTopology.SimplicialSet.pointedLocallyFinite_pointedNerveDiscreteNat`, `PaperLib.AlgebraicTopology.SimplicialSet.not_finite_pointedNerveDiscreteNat`, `PaperLib.AlgebraicTopology.SimplicialSet.not_pointedLocallyFinite_pointedNerveNat`: separation between finiteness, pointed local finiteness, and arbitrary pointed simplicial sets.

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Poset-Filtered Simplicial Sets, Nerve Stratum Projections, and Admissible Horns

`PaperLib.AlgebraicTopology.SimplicialSet.PosetFiltered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/PosetFiltered.lean) · 24 public theorems · 18 definitions · 515 lines

Foundational bridges between simplicial sets `SSet.{u}`, poset nerves `CategoryTheory.nerve P`, and the category `DeltaGenerated.{u}` of delta-generated topological spaces:

1. **Delta-generated geometric realization–singular adjunction**: every geometric realization `|X|` is a `DeltaGeneratedSpace` (`SSet.instDeltaGeneratedSpaceToTopObj`), yielding the functor `SSet.toDeltaGenerated : SSet.{u} ⥤ DeltaGenerated.{u}` left adjoint to `DeltaGenerated.toSSet : DeltaGenerated.{u} ⥤ SSet.{u}` (`SSet.toDeltaGeneratedAdj`).
2. **Canonical stratum projection `|nerve P| → WithUpperSet P`**: every point of `Realization (orderComplex P)` has a nonempty finite chain support with a unique greatest element (`CategoryTheory.nerve.orderComplexStratum`), inducing a natural continuous stratum map `CategoryTheory.nerve.stratumContinuousMap : C(|nerve P|, WithUpperSet P)` and a natural transformation `PartOrd.nerveToDeltaGenerated : PartOrd.nerveFunctor ⋙ SSet.toDeltaGenerated ⟶ PartOrd.toDeltaGenerated`.
3. **Filtered standard simplices, horns, and admissibility**: degenerate flags `SSet.FilteredSimplex P n` (`Fin (n + 1) →o P`), over-objects `overObj` ($\Delta^{\mathcal{J}}$), `boundaryOverObj` ($\partial\Delta^{\mathcal{J}}$), and `hornOverObj` ($\Lambda^{\mathcal{J}}_k$) in `Over (nerve P)`, adjacent-repetition characterizations of `IsAdmissible` and `IsStrictlyAdmissible`, discrete-poset universality (`isStrictlyAdmissible_of_eq_of_le`), and sharpness witnesses on `Fin 2`.

**Main declarations**

- `SSet.instDeltaGeneratedSpaceToTopObj`, `SSet.toDeltaGenerated`, `DeltaGenerated.toSSet`, `SSet.toDeltaGeneratedAdj`.
- `CategoryTheory.nerve.orderComplexStratum`, `CategoryTheory.nerve.orderComplexStratum_mem_upperSet_iff`, `CategoryTheory.nerve.orderComplexStratumContinuousMap`, `CategoryTheory.nerve.stratumContinuousMap`, `CategoryTheory.nerve.isGreatest_stratumContinuousMap_toTopObjMk`, `CategoryTheory.nerve.stratumContinuousMap_naturality`, `PartOrd.nerveToDeltaGenerated`.
- `SSet.FilteredSimplex`, `SSet.FilteredSimplex.toNerve`, `SSet.FilteredSimplex.overObj`, `SSet.FilteredSimplex.boundaryOverObj`, `SSet.FilteredSimplex.hornOverObj`, `SSet.FilteredSimplex.boundaryInclusion`, `SSet.FilteredSimplex.hornInclusion`, `SSet.FilteredSimplex.IsAdmissible`, `SSet.FilteredSimplex.isAdmissible_iff_prev_or_next`, `SSet.FilteredSimplex.IsStrictlyAdmissible`, `SSet.FilteredSimplex.isStrictlyAdmissible_iff_eq_last`, `SSet.FilteredSimplex.isStrictlyAdmissible_of_eq_of_le`, `SSet.FilteredSimplex.finTwoLowerFlag`, `SSet.FilteredSimplex.finTwoUpperFlag`, `SSet.FilteredSimplex.isAdmissible_finTwoLowerFlag_zero`, `SSet.FilteredSimplex.not_isStrictlyAdmissible_finTwoLowerFlag_zero`, `SSet.FilteredSimplex.not_isAdmissible_finTwoLowerFlag_two`, `SSet.FilteredSimplex.isStrictlyAdmissible_finTwoUpperFlag_two`, `SSet.FilteredSimplex.not_isAdmissible_finTwoUpperFlag_zero`.

**Literature-linked results**

- *theorem, broader than source* — Naturality of the poset stratum projection and adjacent-repetition characterizations of admissible filtered horns. (3 declarations; Goerss & Jardine 2009)

**Sources**: [Vogt 1971](https://doi.org/10.1007/bf01222616), *Convenient categories of topological spaces for homotopy theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### The Barratt–Kan Poset Nerve and Nonsingular Subdivision Theorem

`PaperLib.AlgebraicTopology.SimplicialSet.PosetNerve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/PosetNerve.lean) · 26 public theorems · 16 definitions · 950 lines

This module develops the Barratt–Kan nondegenerate-simplex poset nerve `SSet.posetNerve` and its comparison with barycentric subdivision `SSet.sd`:

1. **Functoriality of the nondegenerate-simplex poset** (`SSet.N`): every morphism `f : X ⟶ Y` of simplicial sets induces an order-preserving pushforward `SSet.N.map f : X.N →o Y.N` sending each nondegenerate simplex to the unique nondegenerate generator of its subcomplex image (`SSet.N.subcomplex_map`), with `SSet.N.map_id` and `SSet.N.map_comp`; when `f` is a monomorphism, `SSet.N.orderEmbeddingOfMono f : X.N ↪o Y.N` is an order embedding acting directly on simplices.
2. **Barratt–Kan poset nerve and model comparison** (`SSet.posetNerve`, `SSet.sdToPosetNerve`): `SSet.posetNerve : SSet.{u} ⥤ SSet.{u}` sends `X` to `nerve X.N` (always nonsingular via `SSet.instNonsingularPosetNerveObj`); `SSet.stdSimplex.nonDegenerateOrderIsoChains` identifies `(Δ[n]).N` naturally with `NonemptyFiniteChains (ULift (Fin (n + 1)))`, yielding the model isomorphism `SimplexCategory.sdIsoPosetNerve` and left-Kan-extended natural transformation `SSet.sdToPosetNerve : SSet.sd ⟶ SSet.posetNerve` (`SSet.isIso_sdToPosetNerve_stdSimplex`).
3. **Barratt–Kan nonsingular subdivision theorem and sharpness on `SSet.S1`**: for any nonsingular simplicial set `X`, `SSet.posetNerve` sends `X.coconeN'` to a colimit cocone (`SSet.posetNerveIsColimitCoconeN'`), making `SSet.sdToPosetNerve.app X` an isomorphism (`SSet.isIso_sdToPosetNerve_of_nonsingular`, `SSet.sdIsoPosetNerveOfNonsingular`) and preserving nonsingularity (`SSet.instNonsingularSdObj`). Conversely, the simplicial circle `SSet.S1` is not nonsingular (`SSet.not_nonsingular_S1`), satisfies `posetNerve.obj SSet.S1 ≅ Δ[1]` (`SSet.posetNerveS1IsoStdSimplexOne`), and admits no isomorphism between `sd.obj SSet.S1` and `posetNerve.obj SSet.S1` (`SSet.isEmpty_iso_sd_posetNerve_S1`, `SSet.not_isIso_sdToPosetNerve_S1`).

**Main declarations**

- `SSet.N.map`, `SSet.N.orderEmbeddingOfMono`, `SSet.posetNerve`, `SSet.instNonsingularPosetNerveObj`.
- `SSet.stdSimplex.nonDegenerateOrderIsoChains`, `SSet.stdSimplex.nonDegenerateOrderIsoChains_map`, `SimplexCategory.sdIsoPosetNerve`, `SSet.sdToPosetNerve`, `SSet.isIso_sdToPosetNerve_stdSimplex`.
- `SSet.posetNerveIsColimitCoconeN'`, `SSet.isIso_sdToPosetNerve_of_nonsingular`, `SSet.sdIsoPosetNerveOfNonsingular`, `SSet.instNonsingularSdObj`, `SSet.exists_nontrivial_nonsingular_isIso_sdToPosetNerve`.
- `SSet.not_nonsingular_S1`, `SSet.s1NOrderIsoFinTwo`, `SSet.posetNerveS1IsoStdSimplexOne`, `SSet.isEmpty_iso_sd_posetNerve_S1`, `SSet.not_isIso_sdToPosetNerve_S1`.

**Literature-linked results**

- *theorem, exact match* — Functoriality of the nondegenerate-simplex poset and non-isomorphism sharpness witness on the singular circle S1. (4 declarations; Jardine 2004)

**Sources**: Jardine 2004, *Simplicial approximation*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Preorder Nerves, Normalized Chains, and Simplicial Künneth Sequences

`PaperLib.AlgebraicTopology.SimplicialSet.PreorderNerve.NormalizedChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/PreorderNerve/NormalizedChains.lean) · 29 public theorems · 24 definitions · 1,004 lines

This module develops homological infrastructure for nerves of arbitrary preorders and normalized simplicial chain complexes over commutative rings and principal ideal domains:

1. Nondegenerate simplices in `nerve P` for an arbitrary preorder `P`, with an explicit `[Nontrivial]` witness on the indiscrete preorder on `Fin 2`.
2. Canonical natural product isomorphism `nerve (P × Q) ≅ nerve P ⊗ nerve Q` for preorders.
3. Normalized Eilenberg–Zilber chain homotopy equivalence `N(X; R) ⊗ N(Y; R) ≃ N(X × Y; R)` with strictly natural normalized shuffle and Alexander–Whitney maps.
4. Natural split simplicial Künneth short exact sequence over a principal ideal domain `R` in every degree `k : ℕ` (including `k = 0`, without `ℕ` subtraction).
5. Relative normalized chain complex of a simplicial pair `P : SSetPair`, its short exact sequence, and its natural quasi-isomorphism with `P.chainComplex`.
6. Categorical equivalence `P ≌ Antisymmetrization P (· ≤ ·)`, induced simplicial weak homotopy equivalence on nerves, and induced isomorphisms on normalized homology.

**Main declarations**

- `PaperLib.Preorder.mem_range_nerve_σ_iff`, `PaperLib.Preorder.mem_nerve_degenerate_iff`, `PaperLib.Preorder.mem_nerve_nonDegenerate_iff`, `PaperLib.Preorder.Indiscrete`, `PaperLib.Preorder.indiscreteFinTwoSimplex`, `PaperLib.Preorder.indiscreteFinTwoSimplex_mem_nonDegenerate`, `PaperLib.Preorder.not_injective_indiscreteFinTwoSimplex_obj`.
- `PaperLib.CategoryTheory.nerve.prodIso`, `PaperLib.CategoryTheory.nerve.prodIso_hom_fst`, `PaperLib.CategoryTheory.nerve.prodIso_hom_snd`, `PaperLib.CategoryTheory.nerve.prodIso_hom_app_fst_obj`, `PaperLib.CategoryTheory.nerve.prodIso_hom_app_snd_obj`, `PaperLib.CategoryTheory.nerve.prodIso_inv_app_obj`, `PaperLib.CategoryTheory.nerve.prodIso_naturality`.
- `PaperLib.SSet.normalizedShuffle`, `PaperLib.SSet.normalizedAlexanderWhitney`, `PaperLib.SSet.normalizedEilenbergZilberHomotopyEquiv`, `PaperLib.SSet.normalizedShuffle_naturality`, `PaperLib.SSet.normalizedAlexanderWhitney_naturality`.
- `PaperLib.SSet.projective_normalizedChainComplex_X`, `PaperLib.SSet.normalizedKunnethToTor`, `PaperLib.SSet.normalizedKunnethShortComplex`, `PaperLib.SSet.normalizedKunnethShortComplex_shortExact`, `PaperLib.SSet.normalizedKunnethShortComplexMap`, `PaperLib.SSet.normalizedKunnethShortComplexSplitting`.
- `PaperLib.SSet.mono_normalizedChainComplexMap`, `PaperLib.SSetPair.normalizedChainComplex`, `PaperLib.SSetPair.normalizedChainComplexπ`, `PaperLib.SSetPair.normalizedChainComplexMap`, `PaperLib.SSetPair.normalizedChainComplexShortComplex`, `PaperLib.SSetPair.shortExact_normalizedChainComplexShortComplex`, `PaperLib.SSetPair.toNormalizedChainComplex`, `PaperLib.SSetPair.quasiIso_toNormalizedChainComplex`, `PaperLib.SSetPair.homologyIsoNormalizedHomology`, `PaperLib.SSetPair.homologyIsoNormalizedHomology_naturality`.
- `PaperLib.Preorder.antisymmetrizationEquivalence`, `PaperLib.Preorder.isWeakHomotopyEquivalence_nerve_antisymmetrization`, `PaperLib.Preorder.quasiIso_nerve_antisymmetrization_normalizedChainComplexMap`, `PaperLib.Preorder.nerveAntisymmetrizationNormalizedHomologyIso`.

**Literature-linked results**

- *theorem, close match* — Eilenberg-Zilber naturality, normalized Kunneth short exact sequence, and weak equivalence of preorder nerves under antisymmetrization. (6 declarations; Weibel 1994; Goerss & Jardine 2009)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*


### Principal Simplicial `NA`-Bundles and Classification by `H²(X; A)`

`PaperLib.AlgebraicTopology.SimplicialSet.PrincipalBundle.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/PrincipalBundle/Classification.lean) · 16 public theorems · 30 definitions · 1,022 lines

This module defines principal `NA`-bundles over a simplicial set `X` (`SSet.PrincipalBundle X A`), establishes the normalized cohomology comparison isomorphisms in degrees `1` and `2` (`NormalizedCohomology X A n ≃+ Cohomology X A n`), proves that every principal `NA`-bundle is isomorphic over `𝟙 X` to a twisted Cartesian product `twistedProduct X A γ` (and is in particular a Kan fibration), and proves the classification theorem identifying isomorphism classes of principal `NA`-bundles with `NormalizedCohomology X A 2` and `Cohomology X A 2` naturally under pullback.

**Main declarations**

- `SSet.normalizedCohomologyEquivOne`, `SSet.normalizedCohomologyEquivTwo`: canonical additive equivalences `NormalizedCohomology X A n ≃+ Cohomology X A n` (`n = 1, 2`).
- `SSet.PrincipalBundle`, `SSet.twistedProduct.toPrincipalBundle`, `SSet.PrincipalBundle.Hom`, `SSet.PrincipalBundle.Iso`, `SSet.PrincipalBundle.pullback`, `SSet.PrincipalBundle.homPullbackEquiv`, `SSet.PrincipalBundle.pullbackTwistedProductIso`: principal `NA`-bundles in `SSet.{u}`, equivariant bundle morphisms (automatically isomorphisms over `𝟙 X`), pullbacks, and the canonical bundle structure on `twistedProduct X A γ`.
- `SSet.PrincipalBundle.exists_iso_twistedProduct`, `SSet.PrincipalBundle.homTwistedProductEquivSection`, `SSet.PrincipalBundle.twistedProduct_iso_iff`, `SSet.PrincipalBundle.twistedProduct_iso_iff_cohomology`, `SSet.PrincipalBundle.fibration_proj`: twisted-product presentation, section bijection for morphisms between twisted products, cohomological isomorphism criterion, and Kan fibration permanence.
- `SSet.PrincipalBundle.IsoClass`, `SSet.PrincipalBundle.classifyingClass`, `SSet.PrincipalBundle.iso_iff_classifyingClass_eq`, `SSet.PrincipalBundle.classifyingClass_pullback`, `SSet.PrincipalBundle.classificationEquiv`, `SSet.PrincipalBundle.classificationCohomologyEquiv`, `SSet.instNontrivialPrincipalBundleIsoClassZModTwo`: classifying cohomology class, pullback naturality, classification bijections, and nontriviality witness on `nerveAddGroup (ZMod 2)`.

**Literature-linked results**

- *theorem, exact match* — Twisted Cartesian product presentation, Kan-fibration property, and natural cohomological classification of principal NA-bundles by H^2(X; A). (5 declarations; Goerss & Jardine 2009)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### CW-Complex Structure on Geometric Realizations of Simplicial Sets

`PaperLib.AlgebraicTopology.SimplicialSet.RealizationCW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/RealizationCW.lean) · 32 public theorems · 26 definitions · 968 lines

Constructs the canonical categorical and classical CW-complex structures on `|X| = SSet.toTop.obj X` for any `X : SSet.{u}`, relative CW structures for monomorphisms, finiteness bridges, Whitehead homotopy equivalences for simplicial weak homotopy equivalences, and natural opposite realization homeomorphisms `|X.op| ≃ₜ |X|` and `|nerve Cᵒᵖ| ≃ₜ |nerve C|`.

**Main declarations**

- `SSet.stdSimplexToTopIsoDisk`, `SSet.boundaryToTopIsoDiskBoundary`, `SSet.boundaryToTopArrowIso`: identifies `(|Δ[n]|, |∂Δ[n]|)` with `(𝔻 n, ∂𝔻 n)`.
- `SSet.toTopRelativeCWComplexOfMono`, `SSet.toTopCWComplex`, `SSet.instT2SpaceToTop`, `SSet.toTopClassicalCWComplex`, `SSet.toTopClassicalCWComplexCellEquiv`, `SSet.instCWTypeToTop`: CW structures, Hausdorffness, and `TauCeti.CWType |X|`.
- `SSet.isClosedEmbedding_toTop_map_of_mono`, `SSet.hasHomotopyExtensionProperty_range_toTop_map_of_mono`: monomorphisms realize to closed cofibrations.
- `SSet.nonDegenerateSigmaEquivN`, `SSet.finite_iff_finite_sigma_nonDegenerate`, `SSet.finite_toTopClassicalCWComplex`, `SSet.instFiniteCWTypeToTop`: finite CW type for finite `X`.
- `SSet.instContractibleSpaceToTopHorn`, `SSet.isWeakHomotopyEquivalence_toTop_map_of_anodyneExtensions`, `SSet.isWeakHomotopyEquivalence_toTop_map`, `SSet.homotopyEquivOfToTopIsWeakHomotopyEquivalence`, `SSet.homotopyEquivOfIsWeakHomotopyEquivalence`: horn contractibility, realization of anodyne extensions and weak homotopy equivalences, and Whitehead bridges.
- `SSet.toTopOpIso`, `SSet.opFunctorCompToTopIso`, `SSet.toTopOpHomeomorph`, `CategoryTheory.nerve.toTopOpIso`, `CategoryTheory.nerve.toTopOpHomeomorph`: natural opposite realization homeomorphisms.

**Literature-linked results**

- *theorem, exact match* — Realization of monomorphisms as closed cofibrations, finiteness of CW cells, and realization of weak homotopy equivalences. (5 declarations; Goerss & Jardine 2009)

**Sources**: [Milnor 1957](https://doi.org/10.2307/1969967), *The Geometric Realization of a Semi-Simplicial Complex*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; Hatcher 2002, *Algebraic topology*


### Kan-Extension Cofinality and Simplicial Skeleton–Coskeleton Comparison

`PaperLib.AlgebraicTopology.SimplicialSet.Reedy.Simplicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/Reedy/Simplicial.lean) · 48 public theorems · 29 definitions · 1,016 lines

This module establishes reflectivity, coreflectivity, finality, and initiality of latching and matching category embeddings into strict-degree comma categories of an arbitrary Reedy structure, deduces the canonical comparison isomorphisms between Reedy latching/matching objects and pointwise Kan-extension (co)limits from lower degrees, and identifies simplicial skeleta and coskeleta in degree `n + 1` with the Reedy latching and matching objects on `SimplexCategoryᵒᵖ`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.HomotopicalAlgebra.ReedyStructure.latchingToCostructuredArrow`, `PaperLib.HomotopicalAlgebra.ReedyStructure.latchingReflector`, `PaperLib.HomotopicalAlgebra.ReedyStructure.latchingReflectorAdjunction`, `PaperLib.HomotopicalAlgebra.ReedyStructure.reflectiveLatchingToCostructuredArrow`, `PaperLib.HomotopicalAlgebra.ReedyStructure.latchingObjIsoKanColimit`: reflective full embedding into `CostructuredArrow (r.degLT (r.deg x)).ι x` and colimit comparison isomorphism with `latchingObj W₂ F x`.
- `PaperLib.HomotopicalAlgebra.ReedyStructure.matchingToStructuredArrow`, `PaperLib.HomotopicalAlgebra.ReedyStructure.matchingCoreflector`, `PaperLib.HomotopicalAlgebra.ReedyStructure.matchingCoreflectorAdjunction`, `PaperLib.HomotopicalAlgebra.ReedyStructure.coreflectiveMatchingToStructuredArrow`, `PaperLib.HomotopicalAlgebra.ReedyStructure.matchingObjIsoKanLimit`: coreflective full embedding into `StructuredArrow x (r.degLT (r.deg x)).ι` and limit comparison isomorphism with `matchingObj W₁ F x`.
- `PaperLib.CategoryTheory.SimplicialObject.truncatedOpEquivDegLT`, `PaperLib.CategoryTheory.SimplicialObject.costructuredArrowTruncatedEquivDegLT`, `PaperLib.CategoryTheory.SimplicialObject.structuredArrowTruncatedEquivDegLT`, `PaperLib.CategoryTheory.SimplicialObject.reedyLatchingObjIso`, `PaperLib.CategoryTheory.SimplicialObject.reedyMatchingObjIso`, `PaperLib.CategoryTheory.SimplicialObject.reedyLatchingObjZeroIso`, `PaperLib.CategoryTheory.SimplicialObject.reedyMatchingObjZeroIso`: comma-category equivalences for `n`-truncated simplicial objects, canonical isomorphisms `((sk n).obj X) _⦋n + 1⦌ ≅ latchingObj ...` and `((cosk n).obj X) _⦋n + 1⦌ ≅ matchingObj ...`, and degree-`1` (`n = 0`) identifications with `X _⦋0⦌` and `X _⦋0⦌ ⨯ X _⦋0⦌`.

**Main results**

- `PaperLib.HomotopicalAlgebra.ReedyStructure.final_latchingToCostructuredArrow`, `PaperLib.HomotopicalAlgebra.ReedyStructure.hasColimit_latchingDiagram_iff`, `PaperLib.HomotopicalAlgebra.ReedyStructure.latchingObjIsoKanColimit_inv_latchingMap`: finality of the latching embedding and Kan-extension colimit comparison intertwining the latching morphism.
- `PaperLib.HomotopicalAlgebra.ReedyStructure.initial_matchingToStructuredArrow`, `PaperLib.HomotopicalAlgebra.ReedyStructure.hasLimit_matchingDiagram_iff`, `PaperLib.HomotopicalAlgebra.ReedyStructure.matchingMap_matchingObjIsoKanLimit_hom`: initiality of the matching embedding and Kan-extension limit comparison intertwining the matching morphism.
- `PaperLib.CategoryTheory.SimplicialObject.reedyLatchingObjIso_inv_latchingMap`, `PaperLib.CategoryTheory.SimplicialObject.matchingMap_reedyMatchingObjIso_hom`, `PaperLib.CategoryTheory.SimplicialObject.isIso_reedyLatchingMap_zero_iff`, `PaperLib.CategoryTheory.SimplicialObject.epi_reedyMatchingMap_zero_iff`, `PaperLib.CategoryTheory.SimplicialObject.reedySimplicialBoolDichotomy`: simplicial skeleton/coskeleton comparison, degree-`1` characterizations, and `[Nontrivial]` separation witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Finality of latching inclusions into strict-degree comma categories and simplicial Reedy latching/matching criteria. (4 declarations; Hirschhorn 2009)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


### Semi-Simplicial Homology, Graded Chain Subcomplexes, and Triple Exactness

`PaperLib.AlgebraicTopology.SimplicialSet.SemiSimplicialHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/SemiSimplicialHomology.lean) · 97 public theorems · 30 definitions · 1,434 lines

This module develops the homology of semi-simplicial sets (`Δ`-complexes) together with the general relative homology and triple long exact sequence for graded subcomplexes of chain complexes of modules over a unital ring `R`:

1. **Graded chain subcomplexes and relative homology (`ChainSubcomplex`)**:
- `ChainSubcomplex C` is the complete lattice of graded `R`-submodules `A.level n ⊆ C.X n` closed under the differentials of `C : ChainComplex (ModuleCat.{w} R) ℕ`.
- `ChainSubcomplex.toChainComplex` and `ChainSubcomplex.relChainComplex` construct the subcomplex and relative quotient chain complex `(A / B)_n`, yielding `ChainSubcomplex.relHomology` and functorial `ChainSubcomplex.relHomologyMap`.
- `ChainSubcomplex.IsRelCycle` and `ChainSubcomplex.relHomologyClass` characterize zero classes (`relHomologyClass_eq_zero_iff`) and images of pair inclusions (`relHomologyClass_mem_range_map_iff`) explicitly at the chain level.
- For nested subcomplexes `A ≤ B ≤ X`, `ChainSubcomplex.tripleShortComplex` and `ChainSubcomplex.tripleShortExact` realize `0 ⟶ B/A ⟶ X/A ⟶ X/B ⟶ 0`, giving exactness of the triple (`range_relHomologyMap_eq_ker_tripleConnecting`, `range_relHomologyMap_eq_ker_relHomologyMap`, `range_tripleConnecting_eq_ker_relHomologyMap`) and the explicit connecting formula `tripleConnecting_relHomologyClass` (Hatcher 2002, *Algebraic Topology*, p. 118).
2. **Semi-simplicial sets and their chain complexes (`SemiSimplicialSet`)**:
- `SemiSimplicialSet` (`SemiSimplexCategoryᵒᵖ ⥤ Type u`), face maps `SemiSimplicialSet.face`, simplicial face identities `SemiSimplicialSet.face_face`, free `R`-chains `SemiSimplicialSet.Chain`, alternating-sign boundary `SemiSimplicialSet.boundary` with `boundary_comp_boundary`, `SemiSimplicialSet.chainComplex`, and `SemiSimplicialSet.homology` (Hatcher 2002, *Algebraic Topology*, p. 103).
- `SemiSimplicialSet.Subcomplex` forms a complete lattice of face-closed simplex families, mapping via `Subcomplex.chainSubcomplex` into `ChainSubcomplex (chainComplex X R)`.
3. **Concrete nontrivial witness (`SemiSimplicialSet.twoEdgeCircle`)**:
- A finite two-vertex, two-parallel-edge `Δ`-complex model of `S¹` together with its fundamental `1`-cycle `e₀ - e₁`, proving `Nontrivial (homology twoEdgeCircle R 1)` whenever `Nontrivial R`, plus a relative subcomplex witness.

**Main declarations**

- `AlgebraicTopology.ChainSubcomplex`, `AlgebraicTopology.ChainSubcomplex.instCompleteLattice`, `AlgebraicTopology.ChainSubcomplex.toChainComplex`, `AlgebraicTopology.ChainSubcomplex.relChainComplex`, `AlgebraicTopology.ChainSubcomplex.relHomology`, `AlgebraicTopology.ChainSubcomplex.relHomologyMap`.
- `AlgebraicTopology.ChainSubcomplex.IsRelCycle`, `AlgebraicTopology.ChainSubcomplex.relHomologyClass`, `AlgebraicTopology.ChainSubcomplex.relHomologyClass_eq_zero_iff`, `AlgebraicTopology.ChainSubcomplex.relHomologyClass_mem_range_map_iff`.
- `AlgebraicTopology.ChainSubcomplex.tripleShortComplex`, `AlgebraicTopology.ChainSubcomplex.tripleShortExact`, `AlgebraicTopology.ChainSubcomplex.tripleConnecting`, `AlgebraicTopology.ChainSubcomplex.tripleConnecting_relHomologyClass`, `AlgebraicTopology.ChainSubcomplex.range_relHomologyMap_eq_ker_tripleConnecting`, `AlgebraicTopology.ChainSubcomplex.range_relHomologyMap_eq_ker_relHomologyMap`, `AlgebraicTopology.ChainSubcomplex.range_tripleConnecting_eq_ker_relHomologyMap`.
- `AlgebraicTopology.SemiSimplicialSet`, `AlgebraicTopology.SemiSimplicialSet.face`, `AlgebraicTopology.SemiSimplicialSet.face_face`, `AlgebraicTopology.SemiSimplicialSet.Chain`, `AlgebraicTopology.SemiSimplicialSet.boundary`, `AlgebraicTopology.SemiSimplicialSet.boundary_comp_boundary`, `AlgebraicTopology.SemiSimplicialSet.chainComplex`, `AlgebraicTopology.SemiSimplicialSet.homology`, `AlgebraicTopology.SemiSimplicialSet.Subcomplex`, `AlgebraicTopology.SemiSimplicialSet.Subcomplex.chainSubcomplex`.
- `AlgebraicTopology.SemiSimplicialSet.twoEdgeCircle`, `AlgebraicTopology.SemiSimplicialSet.twoEdgeCircleFundamentalCycle`, `AlgebraicTopology.SemiSimplicialSet.homologyClass_twoEdgeCircleFundamentalCycle_ne_zero`, `AlgebraicTopology.SemiSimplicialSet.nontrivial_homology_one_twoEdgeCircle`.

**Literature-linked results**

- *theorem, exact match* — Long exact sequence of a triple of chain subcomplexes and nontriviality of H_1 of the two-edge Delta-complex circle. (5 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


### Simplicial Tensors, Cotensors, and Cylinder–Path Duality

`PaperLib.AlgebraicTopology.SimplicialSet.SimplicialCategory.TensorCotensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/SimplicialCategory/TensorCotensor.lean) · 93 public theorems · 44 definitions · 1,484 lines

In a simplicial category `C`, currying enriched composition along `η : K ⟶ sHom X T` or braided composition along `ε : K ⟶ sHom P Y` defines `tensorComparison` and `cotensorComparison`, whose invertibility for all `Z : C` characterizes simplicial tensors (`IsSimplicialTensor`, `HasSimplicialTensors`) and simplicial cotensors (`IsSimplicialCotensor`, `HasSimplicialCotensors`). Evaluating on `0`-simplices yields ordinary universal bijections, uniqueness up to canonical isomorphism, unit and associativity coherences, and concrete instances on `SSet`. Chosen tensors and cotensors assemble into `tensorBifunctor` and `cotensorBifunctor` with two-variable adjunctions, and specializing `K = Δ[1]` characterizes edges of `sHom X Y` and elementary simplicial homotopies via cylinder and path objects.

**Main definitions**

- `PaperLib.CategoryTheory.SimplicialCategory.tensorComparison`, `PaperLib.CategoryTheory.SimplicialCategory.cotensorComparison`: enriched tensor and cotensor comparison morphisms.
- `PaperLib.CategoryTheory.SimplicialCategory.IsSimplicialTensor`, `PaperLib.CategoryTheory.SimplicialCategory.IsSimplicialCotensor`, `PaperLib.CategoryTheory.SimplicialCategory.HasSimplicialTensors`, `PaperLib.CategoryTheory.SimplicialCategory.HasSimplicialCotensors`: universal predicates and existence classes for simplicial tensors and cotensors.
- `PaperLib.CategoryTheory.SimplicialCategory.tensorObj`, `PaperLib.CategoryTheory.SimplicialCategory.tensorUnit`, `PaperLib.CategoryTheory.SimplicialCategory.cotensorObj`, `PaperLib.CategoryTheory.SimplicialCategory.cotensorCounit`: chosen simplicial tensor and cotensor objects and structure morphisms.
- `PaperLib.CategoryTheory.SimplicialCategory.tensorBifunctor`, `PaperLib.CategoryTheory.SimplicialCategory.tensorLeftAdj`, `PaperLib.CategoryTheory.SimplicialCategory.cotensorBifunctor`, `PaperLib.CategoryTheory.SimplicialCategory.cotensorRightOpAdj`, `PaperLib.CategoryTheory.SimplicialCategory.tensorCotensorSHomIso`, `PaperLib.CategoryTheory.SimplicialCategory.tensorCotensorAdj`: tensor and cotensor bifunctors and two-variable adjunctions.
- `PaperLib.CategoryTheory.SimplicialCategory.cylinderInl`, `PaperLib.CategoryTheory.SimplicialCategory.cylinderInr`, `PaperLib.CategoryTheory.SimplicialCategory.cylinderEdgeEquiv`, `PaperLib.CategoryTheory.SimplicialCategory.cylinderHomotopyEquiv`, `PaperLib.CategoryTheory.SimplicialCategory.pathFst`, `PaperLib.CategoryTheory.SimplicialCategory.pathSnd`, `PaperLib.CategoryTheory.SimplicialCategory.pathEdgeEquiv`, `PaperLib.CategoryTheory.SimplicialCategory.pathHomotopyEquiv`: cylinder and path-object characterizations of elementary simplicial homotopies.
- `PaperLib.CategoryTheory.SimplicialCategory.DiscreteBoolCat`, `PaperLib.CategoryTheory.SimplicialCategory.DiscreteBoolSimplicial`: discrete two-object simplicial category with `Type v`-sized hom-sets.

**Main results**

- `PaperLib.CategoryTheory.SimplicialCategory.IsSimplicialTensor.homEquiv`, `PaperLib.CategoryTheory.SimplicialCategory.IsSimplicialTensor.uniqueIso`, `PaperLib.CategoryTheory.SimplicialCategory.IsSimplicialCotensor.homEquiv`, `PaperLib.CategoryTheory.SimplicialCategory.IsSimplicialCotensor.uniqueIso`: ordinary hom-set bijections and uniqueness up to canonical isomorphism.
- `PaperLib.CategoryTheory.SimplicialCategory.tensorUnitIso`, `PaperLib.CategoryTheory.SimplicialCategory.cotensorUnitIso`, `PaperLib.CategoryTheory.SimplicialCategory.tensorAssocIso`, `PaperLib.CategoryTheory.SimplicialCategory.cotensorAssocIso`: unit and associativity isomorphisms for simplicial tensors and cotensors.
- `PaperLib.CategoryTheory.SimplicialCategory.instHasSimplicialTensorsSSet`, `PaperLib.CategoryTheory.SimplicialCategory.instHasSimplicialCotensorsSSet`: Cartesian products and internal homs exhibit tensors and cotensors in `SSet`.
- `PaperLib.CategoryTheory.SimplicialCategory.eHomWhiskerLeft_tensorCotensorSHomIso_hom`, `PaperLib.CategoryTheory.SimplicialCategory.eHomWhiskerRight_tensorCotensorSHomIso_hom`, `PaperLib.CategoryTheory.SimplicialCategory.tensorCotensorSHomIso_hom_naturality_sSet`, `PaperLib.CategoryTheory.SimplicialCategory.homEquiv'_tensorCotensorAdj_homEquiv`: enriched naturality and two-variable adjunction compatibility.
- `PaperLib.CategoryTheory.SimplicialCategory.not_hasSimplicialTensors_discreteBoolSimplicial`, `PaperLib.CategoryTheory.SimplicialCategory.not_hasSimplicialCotensors_discreteBoolSimplicial`: counterexamples showing `DiscreteBoolSimplicial` is neither tensored nor cotensored over `SSet`.

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Finitary Distribution Monad, Convex Algebras, Vertices, and Prime Filters

`PaperLib.AlgebraicTopology.SimplicialSet.SimplicialDistribution.ConvexSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/SimplicialDistribution/ConvexSet.lean) · 129 public theorems · 36 definitions · 1,478 lines

This module develops finitary $R$-valued distributions (`FinDist R X`) over a semiring `R`, the distribution monad $D_R$ on `Type u`, Eilenberg–Moore algebras (`ConvexAlgebra R A`, i.e. $R$-convex sets), convex morphisms and equivalences (`ConvexHom`, `ConvexEquiv`), subconvex subsets (`SubconvexSet`), vertices (`ConvexAlgebra.IsVertex`), and prime filters (`ConvexAlgebra.IsPrimeFilter`), building over the canonical zero-sum-free additive monoids (`IsZeroSumFree`) and Boolean semifield (`BoolSemifield`) in `PaperLib.Algebra.Semimodule.Boolean`.

**Main declarations**

- All declarations live in `namespace PaperLib`:
- `PaperLib.Finsupp.sum_eq_zero_iff_of_isZeroSumFree`, `PaperLib.BoolSemifield.natCast_eq_one_of_ne_zero`, `PaperLib.BoolSemifield.isUnit_natCast_of_ne_zero`, `PaperLib.NNReal.toBoolSemifield`.
- `PaperLib.FinDist`, `PaperLib.FinDist.pure`, `PaperLib.FinDist.map`, `PaperLib.FinDist.join`, `PaperLib.FinDist.changeScalar`, `PaperLib.FinDist.prod`, `PaperLib.FinDist.conv`, `PaperLib.FinDist.instMonoid`, `PaperLib.FinDist.mapMonoidHom`, `PaperLib.FinDist.functor`, `PaperLib.FinDist.monad`.
- `PaperLib.ConvexAlgebra`, `PaperLib.FinDist.instConvexAlgebra`, `PaperLib.Pi.instConvexAlgebra`, `PaperLib.ConvexHom`, `PaperLib.ConvexEquiv`, `PaperLib.FinDist.lift`, `PaperLib.FinDist.liftEquiv`, `PaperLib.ConvexAlgebra.toMonadAlgebra`.
- `PaperLib.SubconvexSet`, `PaperLib.ConvexAlgebra.IsVertex`, `PaperLib.FinDist.isVertex_iff`, `PaperLib.FinDist.not_isVertex_rat`, `PaperLib.FinDist.not_isVertex_pure_rat_bool`, `PaperLib.FinDist.exists_not_isPrimeFilter_zmodTwo`, `PaperLib.ConvexAlgebra.IsPrimeFilter`.
- `PaperLib.SubconvexSet.comap`, `PaperLib.ConvexHom.fiber`, `PaperLib.ConvexHom.isPrimeFilter_preimage_singleton`, `PaperLib.ConvexHom.isVertex_of_mem_fiber`.

**Sources**: [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Fritz 2009](https://doi.org/10.48550/arxiv.0903.5522), *Convex Spaces I: Definition and Examples*; [Kharoof & Okay 2025](https://doi.org/10.70930/tac/l15poasr), *Simplicial distributions, convex categories, and contextuality*


### Full subcategories and the simplicial nerve

`PaperLib.AlgebraicTopology.SimplicialSet.SimplicialNerve.FullSubcategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/SimplicialNerve/FullSubcategory.lean) · 35 public theorems · 7 definitions · 636 lines

Given an object property `P : ObjectProperty C` on an enriched ordinary category `C` over a monoidal category `V`, Mathlib equips the full subcategory `P.FullSubcategory` with an inherited `EnrichedOrdinaryCategory V` structure whose hom-objects, enriched identities, and enriched compositions coincide definitionally with those of `C`. This module develops the enriched inclusion functor `PaperLib.CategoryTheory.ObjectProperty.enrichedIota`, the universal enriched lift `PaperLib.CategoryTheory.ObjectProperty.enrichedLift` and equivalence `PaperLib.CategoryTheory.ObjectProperty.enrichedLiftEquiv`, and their specialization to the simplicial (homotopy coherent) nerve `SimplicialNerve` when `C` is a simplicial category (`V = SSet`).

**Main definitions**

- `PaperLib.CategoryTheory.ObjectProperty.enrichedIota`: the `V`-enriched full subcategory inclusion functor `EnrichedFunctor V P.FullSubcategory C`.
- `PaperLib.CategoryTheory.ObjectProperty.enrichedLift`: universal lift of a `V`-enriched functor `F : EnrichedFunctor V E C` with `∀ x, P (F.obj x)` to `EnrichedFunctor V E P.FullSubcategory`.
- `PaperLib.CategoryTheory.ObjectProperty.enrichedLiftEquiv`: the bundled equivalence `EnrichedFunctor V E P.FullSubcategory ≃ {F : EnrichedFunctor V E C // ∀ x, P (F.obj x)}`.
- `PaperLib.CategoryTheory.ObjectProperty.simplicialNerveFullSubcategoryIso`: canonical isomorphism `SimplicialNerve P.FullSubcategory ≅ (SimplicialNerve C).fullEnhancedSubcategory ...`.
- `PaperLib.CategoryTheory.ObjectProperty.fullEnhancedSubcategoryFromNerve`: restriction of `SimplicialNerve.fromNerve C` to the full enhanced subcategories on `P`.

**Main results**

- `PaperLib.CategoryTheory.ObjectProperty.mem_fullEnhancedSubcategory_simplicialNerve_iff`: vertexwise characterization of simplices in `(SimplicialNerve C).fullEnhancedSubcategory`.
- `PaperLib.CategoryTheory.ObjectProperty.fromNerve_comp_simplicialNerveFullSubcategoryIso_hom`: compatibility of `simplicialNerveFullSubcategoryIso` with `SimplicialNerve.fromNerve` and `P.nerveFullSubcategoryIso`.
- `isIso_rightMappingSpace_map_simplicialNerveMap_enrichedIota`, `isFullyFaithful_simplicialNerveMap_enrichedIota`: isomorphism on all right mapping spaces and `SSet.IsFullyFaithful` instance for `simplicialNerveMap (enrichedIota SSet P)`.
- `PaperLib.CategoryTheory.ObjectProperty.kanComplex_sHom_fullSubcategory`, `PaperLib.CategoryTheory.ObjectProperty.quasicategory_simplicialNerve_fullSubcategory`: local Kan and quasicategory inheritance for `P.FullSubcategory` when `C` is locally Kan.

**Literature-linked results**

- *theorem, close match* — Mapping-space full faithfulness and inheritance of local Kan fibrancy and quasicategory structure for full simplicial subcategories. (4 declarations; Riehl & Verity 2022)

**Sources**: [Cordier 1982](https://openalex.org/W2529186027), *Sur la notion de diagramme homotopiquement cohérent*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### The simplicial nerve of an opposite simplicial category

`PaperLib.AlgebraicTopology.SimplicialSet.SimplicialNerve.Opposite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/SimplicialNerve/Opposite.lean) · 47 public theorems · 14 definitions · 739 lines

For a linear order $J$, a path from $i$ to $j$ in the order dual $J^{\mathrm{od}}$ is a subset of the interval $[i, j]_{J^{\mathrm{od}}} = [j, i]_J$ containing both endpoints, ordered by subset inclusion. Preimage under the order-reversing involution $J \leftrightarrow J^{\mathrm{od}}$ therefore defines a covariant isomorphism of path posets from $\mathrm{Path}_{J^{\mathrm{od}}}(i, j)$ to $\mathrm{Path}_J(j, i)$ (`CategoryTheory.SimplicialThickening.Path.dualFunctor` and `CategoryTheory.SimplicialThickening.Path.dualInverse`). Passing to nerves on mapping spaces yields mutually inverse simplicial functors `CategoryTheory.SimplicialThickening.toOpDual` and `CategoryTheory.SimplicialThickening.fromOpDual` identifying the simplicial thickening of $J^{\mathrm{od}}$ with the opposite simplicial category of the simplicial thickening of $J$, naturally in monotone maps.

**Main declarations**

- `CategoryTheory.EnrichedFunctor.unop`, `CategoryTheory.EnrichedFunctor.opEquiv`: recovery of an enriched functor `C ⥤ D` from an enriched functor `Cᵒᵖ ⥤ Dᵒᵖ` over a braided monoidal base.
- `CategoryTheory.SimplicialThickening.Path.dualEquiv`, `CategoryTheory.SimplicialThickening.Path.dualFunctor`, `CategoryTheory.SimplicialThickening.Path.dualInverse`: the covariant isomorphism between path posets in $J^{\mathrm{od}}$ and reversed-endpoint path posets in $J$.
- `CategoryTheory.SimplicialThickening.toOpDual`, `CategoryTheory.SimplicialThickening.fromOpDual`: mutually inverse simplicial functors between `SimplicialThickening Jᵒᵈ` and `(SimplicialThickening J)ᵒᵖ`.
- `CategoryTheory.SimplicialNerve.opIso`: the natural isomorphism `SimplicialNerve Cᵒᵖ ≅ (SimplicialNerve C).op`, together with naturality in simplicial functors, compatibility with `SimplicialNerve.fromNerve` and `CategoryTheory.nerve.opIso`, and explicit action on vertices and edges.

**Sources**: [Cordier 1982](https://openalex.org/W2529186027), *Sur la notion de diagramme homotopiquement cohérent*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Terminal and Cartesian product simplicial categories and their simplicial nerves

`PaperLib.AlgebraicTopology.SimplicialSet.SimplicialNerve.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/SimplicialNerve/Product.lean) · 57 public theorems · 15 definitions · 1,136 lines

This file constructs the terminal simplicial category structure on the one-object discrete category `Discrete PUnit.{v + 1}` and the Cartesian product enrichment on `C × D`, and shows that the simplicial nerve `CategoryTheory.SimplicialNerve` preserves both terminal objects and binary products up to canonical isomorphism in `SSet`.

**Main definitions**

- `PaperLib.CategoryTheory.instEnrichedOrdinaryCategoryDiscretePUnit`, `PaperLib.CategoryTheory.EnrichedFunctor.toDiscretePUnit`, `PaperLib.CategoryTheory.EnrichedFunctor.instUniqueDiscretePUnit`: terminal enriched ordinary category on `Discrete PUnit` and universal property for enriched functors into it.
- `PaperLib.CategoryTheory.instEnrichedOrdinaryCategoryProd`, `PaperLib.CategoryTheory.EnrichedFunctor.fst`, `PaperLib.CategoryTheory.EnrichedFunctor.snd`, `PaperLib.CategoryTheory.EnrichedFunctor.prod`, `PaperLib.CategoryTheory.EnrichedFunctor.prodMap`, `PaperLib.CategoryTheory.EnrichedFunctor.prodEquiv`: product enriched ordinary category structure on `C × D` extending `TauCeti.tensorEnrichedCategory`, projections, and universal pairing.
- `PaperLib.CategoryTheory.nerve.tensorIso`, `PaperLib.CategoryTheory.SimplicialNerve.prodIso`: binary product preservation isomorphisms for `nerve` and `SimplicialNerve`.

**Main results**

- `PaperLib.SSet.instKanComplexTensorObj`, `PaperLib.SSet.instKanComplexTensorUnit`: Kan complex permanence under binary Cartesian products and the monoidal unit in `SSet`.
- `PaperLib.CategoryTheory.eHom_discretePUnit_eq`, `PaperLib.CategoryTheory.eId_discretePUnit_eq`, `PaperLib.CategoryTheory.eComp_discretePUnit_eq`, `PaperLib.CategoryTheory.eHomEquiv_discretePUnit_apply`: `simp` API for the terminal enriched ordinary category on `Discrete PUnit`.
- `PaperLib.CategoryTheory.SimplicialNerve.isTerminalDiscretePUnit`, `PaperLib.CategoryTheory.SimplicialNerve.discretePUnitIsoUnit`, `PaperLib.CategoryTheory.SimplicialNerve.discretePUnitIsoStdSimplex₀`, `PaperLib.CategoryTheory.SimplicialNerve.isTerminalOfUnique`, `PaperLib.CategoryTheory.SimplicialNerve.isIso_fromNerve_discretePUnit`: terminality of the simplicial nerve of a terminal simplicial category and comparison with the ordinary nerve.
- `PaperLib.CategoryTheory.eHomEquiv_prod_def`, `PaperLib.CategoryTheory.SimplicialCategory.homEquiv'_prod_fst`, `PaperLib.CategoryTheory.SimplicialCategory.homEquiv'_prod_snd`, `PaperLib.CategoryTheory.SimplicialCategory.instKanComplexHomProd`, `PaperLib.CategoryTheory.SimplicialNerve.quasicategory_prod`: product hom-equivalence API, local Kan permanence on `C × D`, and quasicategory conclusion for `SimplicialNerve (C × D)`.
- `PaperLib.CategoryTheory.SimplicialNerve.prodIso_hom_fst`, `PaperLib.CategoryTheory.SimplicialNerve.prodIso_hom_snd`, `PaperLib.CategoryTheory.SimplicialNerve.simplicialNerveMap_prodMap_comp_prodIso_hom`, `PaperLib.CategoryTheory.SimplicialNerve.fromNerve_comp_prodIso_hom`: projection, naturality, and `fromNerve`-compatibility properties for `SimplicialNerve.prodIso`.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Morrison & Penneys 2017](https://doi.org/10.1093/imrn/rnx217), *Monoidal Categories Enriched in Braided Monoidal Categories*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Simplicial Weak-Equivalence Homology Invariance and the Singular Homology Bridge

`PaperLib.AlgebraicTopology.SimplicialSet.SingularHomologyBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/SingularHomologyBridge.lean) · 10 public theorems · 6 definitions · 585 lines

This module proves that anodyne extensions and weak homotopy equivalences of simplicial sets induce quasi-isomorphisms on simplicial chain complexes with module coefficients and establishes the natural comparison isomorphism between simplicial homology `X.homology M k` and the singular homology of the geometric realization `|X|`.

**Main declarations**

- `SSet.preservesColimitsOfSize_chainComplexFunctor_obj`, `SSet.preservesMonomorphisms_chainComplexFunctor_obj`: small-colimit and monomorphism preservation of `(SSet.chainComplexFunctor (ModuleCat.{u} R)).obj M`.
- `SSet.quasiIso_chainComplexMap_horn_ι`: horn inclusions `Λ[n + 1, k].ι` induce quasi-isomorphisms on simplicial chain complexes.
- `SSet.quasiIso_chainComplexMap_of_anodyneExtensions`: anodyne extensions induce quasi-isomorphisms on simplicial chain complexes.
- `SSet.quasiIso_chainComplexMap_of_isWeakHomotopyEquivalence`, `SSet.isIso_homologyMap_of_isWeakHomotopyEquivalence`: simplicial weak homotopy equivalences induce quasi-isomorphisms on simplicial chains and isomorphisms on simplicial homology.
- `SSet.isWeakHomotopyEquivalence_sSetTopAdj_unit_app`: the unit `sSetTopAdj.unit.app X` is a simplicial weak homotopy equivalence for every simplicial set `X`.
- `SSet.homologyToTopSingularHomologyIso`, `SSet.homologyToTopSingularHomologyIso_def`, `SSet.homologyToTopSingularHomologyIso_hom`, `SSet.homologyMap_comp_homologyToTopSingularHomologyIso_hom`, `SSet.bijective_toTop_singularHomologyMap_iff`: natural comparison isomorphism between simplicial homology of `X` and singular homology of `|X|`.
- `SSet.nontrivial_boundary_two_homology_one_int`, `SSet.not_isIso_coprod_stdSimplex_zero_homologyMap_zero_int`: `[Nontrivial]` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Quasi-isomorphism invariance of simplicial chains under anodyne extensions and weak homotopy equivalences, and naturality of the singular comparison. (6 declarations; Goerss & Jardine 2009)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*


### Limits, Colimits, and Monomorphisms of Stratified Simplicial Sets

`PaperLib.AlgebraicTopology.SimplicialSet.StratifiedSimplicialSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/StratifiedSimplicialSet/Basic.lean) · 15 public theorems · 15 definitions · 879 lines

This module establishes small completeness and cocompleteness of `StratSSet`, preservation of small limits and colimits by `PaperLib.StratSSet.forget`, reflective and coreflective embeddings of `SSet` into `StratSSet`, stability properties of monomorphisms in `StratSSet`, and cellular generation of all monomorphisms by minimally stratified boundary inclusions and top-simplex marking extensions:

- Small limits and colimits in `StratSSet` lifted from `SSet` via infimum pullback and supremum pushforward stratifications, preservation of all limits and colimits of any size by `PaperLib.StratSSet.forget` (via `flatAdj : flat ⊣ forget` and `sharpAdj : forget ⊣ sharp`), and the coreflective (`flat`) and reflective (`sharp`) full embeddings of `SSet` into `StratSSet`;
- Characterization of monomorphisms in `StratSSet` as underlying monomorphisms in `SSet`, stability of `MorphismProperty.monomorphisms StratSSet` under pushouts, colimits of shape `J`, coproducts, filtered colimits, retracts, and transfinite compositions, and cellular generation `saturatedClosure generatingMonos = MorphismProperty.monomorphisms StratSSet` from `boundaryFlatInclusion n` and `flatToTopMarkedInclusion (n + 1)`.

**Main declarations**

- `PaperLib.StratSSet.limitStratification`, `PaperLib.StratSSet.liftCone`, `PaperLib.StratSSet.isLimitLiftCone`, `PaperLib.StratSSet.hasLimits`, `PaperLib.StratSSet.preservesLimitsOfSize_forget`: infimum pullback stratification on limit cones, small completeness of `StratSSet`, and limit preservation by `PaperLib.StratSSet.forget`.
- `PaperLib.StratSSet.colimitStratification`, `PaperLib.StratSSet.liftCocone`, `PaperLib.StratSSet.isColimitLiftCocone`, `PaperLib.StratSSet.hasColimits`, `PaperLib.StratSSet.preservesColimitsOfSize_forget`: supremum pushforward stratification on colimit cocones, small cocompleteness of `StratSSet`, and colimit preservation by `PaperLib.StratSSet.forget`.
- `PaperLib.StratSSet.coreflectiveFlat`, `PaperLib.StratSSet.reflectiveSharp`: coreflective and reflective full embeddings of `SSet` into `StratSSet`.
- `PaperLib.StratSSet.mono_iff_mono_map`, `PaperLib.StratSSet.mono_iff_injective`, `PaperLib.StratSSet.IsGeneratingMono`, `PaperLib.StratSSet.generatingMonos`, `PaperLib.StratSSet.saturatedClosure_generatingMonos_eq_monomorphisms`: monomorphisms of stratified simplicial sets, stability properties, and cellular generation by boundary and top-marking inclusions.

**Literature-linked results**

- *theorem, exact match* — Induced limit/colimit stratifications and generating monomorphisms in StratSSet. (4 declarations; Verity 2008; Ozornova & Rovelli 2020)
- *theorem, exact match* — Preservation of limits/colimits by StratSSet.forget, characterization of monomorphisms, and saturation of generating monomorphisms. (5 declarations; Verity 2008; Ozornova & Rovelli 2020)

**Sources**: [Verity 2008](https://doi.org/10.1016/j.aim.2008.06.003), *Weak complicial sets I. Basic homotopy theory*; [Ozornova & Rovelli 2020](https://doi.org/10.2140/agt.2020.20.1543), *Model structures for (∞,n)–categories on (pre)stratified simplicial sets and prestratified simplicial spaces*


### Cartesian Closure and Pushout-Product Adjunction on Stratified Simplicial Sets

`PaperLib.AlgebraicTopology.SimplicialSet.StratifiedSimplicialSet.CartesianClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/StratifiedSimplicialSet/CartesianClosed.lean) · 44 public theorems · 17 definitions · 779 lines

This module equips `StratSSet` with its chosen finite-product symmetric monoidal structure, constructs the stratified internal hom `stratInternalHom`, proves Cartesian closure (`MonoidalClosed StratSSet`), and establishes the two-variable pushout-product / pullback-hom lifting equivalences:

- Chosen terminal object `chosenTerminal` and binary product `chosenProd`, yielding `CartesianMonoidalCategory StratSSet`, `BraidedCategory StratSSet`, and `SymmetricCategory StratSSet`;
- Stratified internal hom `stratInternalHom X Y` as the subcomplex of `(ihom X.obj).obj Y.obj` of simplices `X ⊗ Δ[m]^♭ ⟶ Y` with positive-dimensional simplices marked iff extending to `X ⊗ Δ[m]_t ⟶ Y`, together with currying `stratCurry`, uncurrying `stratUncurry`, natural hom-equivalence `stratHomEquiv`, `Closed X`, and `MonoidalClosed StratSSet`;
- Two-variable lifting equivalences `pushoutProduct_hasLiftingProperty_iff`, `pushoutProduct_terminal_hasLiftingProperty_iff_pre`, `pushoutProduct_terminal_hasLiftingProperty_iff_pre_left`, and `whiskerLeft_hasLiftingProperty_iff_ihom_map`.

**Main declarations**

- `PaperLib.StratSSet.chosenTerminal`, `PaperLib.StratSSet.chosenProd`, `PaperLib.StratSSet.instCartesianMonoidalCategory`, `PaperLib.StratSSet.instBraidedCategory`, `PaperLib.StratSSet.instSymmetricCategory`: chosen finite products and symmetric monoidal structure on `StratSSet`.
- `PaperLib.StratSSet.stratInternalHomSubcomplex`, `PaperLib.StratSSet.stratInternalHomStrat`, `PaperLib.StratSSet.stratInternalHom`, `PaperLib.StratSSet.stratIhom`, `PaperLib.StratSSet.stratHomEquiv`, `PaperLib.StratSSet.instClosed`, `PaperLib.StratSSet.instMonoidalClosed`: internal hom and Cartesian closed structure on `StratSSet`.
- `PaperLib.StratSSet.pushoutProduct_hasLiftingProperty_iff`, `PaperLib.StratSSet.pushoutProduct_terminal_hasLiftingProperty_iff_pre`, `PaperLib.StratSSet.pushoutProduct_terminal_hasLiftingProperty_iff_pre_left`, `PaperLib.StratSSet.whiskerLeft_hasLiftingProperty_iff_ihom_map`: pushout-product / pullback-hom lifting equivalences in `StratSSet`.

**Literature-linked results**

- *theorem, exact match* — Two-variable pushout-product / pullback-hom lifting equivalences in the Cartesian closed category of stratified simplicial sets. (3 declarations; Verity 2008)

**Sources**: [Verity 2008](https://doi.org/10.1016/j.aim.2008.06.003), *Weak complicial sets I. Basic homotopy theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Complicial Lifting Criteria, Kan and Quasicategory Bridges, and Complicial Subcategories

`PaperLib.AlgebraicTopology.SimplicialSet.StratifiedSimplicialSet.Complicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/StratifiedSimplicialSet/Complicial.lean) · 68 public theorems · 15 definitions · 910 lines

This module develops `k`-complicial and strict `k`-complicial sets, explicit horn-and-thinness lifting characterizations of weak and strict complicial sets, discrete positive and negative witnesses on nontrivial vertex sets, stability under `coreFunctor k`, bridges to Kan complexes and quasicategories, and the full subcategories of complicial sets with their restricted `k`-core adjunction.

**Main definitions**

- `PaperLib.StratSSet.IsKComplicial`, `PaperLib.StratSSet.IsStrictKComplicial`: `k`-complicial and strict `k`-complicial predicates on `StratSSet`.
- `PaperLib.StratSSet.twoPointSharp`: two-point maximally stratified discrete simplicial set.
- `PaperLib.StratSSet.ComplicialSet`, `PaperLib.StratSSet.StrictComplicialSet`, `PaperLib.StratSSet.KComplicialSet`: full subcategories of weak, strict, and `k`-complicial sets in `StratSSet`.
- `PaperLib.StratSSet.strictComplicialToComplicial`, `PaperLib.StratSSet.kComplicialToComplicial`, `PaperLib.StratSSet.kComplicialInclusion`, `PaperLib.StratSSet.complicialCoreFunctor`, `PaperLib.StratSSet.kComplicialCoreAdj`: inclusion functors and the restricted `k`-core adjunction.

**Main results**

- `PaperLib.StratSSet.isComplicial_iff_rlp_sharp_stdSimplex_zero`, `PaperLib.StratSSet.isComplicial_iff_lifts`, `PaperLib.StratSSet.exists_complicialThinnessExtension_lift_iff`, `PaperLib.StratSSet.existsUnique_complicialThinnessExtension_lift_iff`, `PaperLib.StratSSet.isStrictComplicial_iff_unique_lifts`: explicit lifting criteria for weak and strict complicial sets.
- `PaperLib.StratSSet.isStrictComplicial_sharp_const`, `PaperLib.StratSSet.isStrictKComplicial_twoPointSharp`, `PaperLib.StratSSet.not_isComplicial_complicialThinnessDomain_two_one`: discrete strict `k`-complicial witnesses and negative witness `Δ^1[2]'`.
- `PaperLib.StratSSet.IsComplicial.coreFunctor_obj`, `PaperLib.StratSSet.IsComplicial.isKComplicial_coreFunctor`, `PaperLib.StratSSet.IsStrictComplicial.coreFunctor_obj`, `PaperLib.StratSSet.IsStrictComplicial.isStrictKComplicial_coreFunctor`: stability of weak and strict complicial sets under `coreFunctor k`.
- `PaperLib.StratSSet.isComplicial_sharp_iff_kanComplex`, `PaperLib.StratSSet.isZeroComplicial_sharp_iff_kanComplex`, `PaperLib.StratSSet.isZeroComplicial_iff_kanComplex_and_isZeroTrivial`, `PaperLib.StratSSet.kanComplex_thinCore_of_isComplicial`, `PaperLib.StratSSet.quasicategory_of_isOneComplicial`: Kan complex and quasicategory correspondences.

**Literature-linked results**

- *theorem, exact match* — Horn-and-thinness lifting criteria for weak and strict complicial sets and Kan-complex structure on the thin core. (3 declarations; Verity 2008)
- *theorem, close match* — Stability of weak and strict complicial sets under the k-core functor. (2 declarations; Ozornova & Rovelli 2020)

**Sources**: [Verity 2008](https://doi.org/10.1016/j.aim.2008.06.003), *Weak complicial sets I. Basic homotopy theory*; [Verity 2008](https://doi.org/10.1090/memo/0905), *Complicial sets characterising the simplicial nerves of strict ω-categories*; [Ozornova & Rovelli 2020](https://doi.org/10.2140/agt.2020.20.1543), *Model structures for (∞,n)–categories on (pre)stratified simplicial sets and prestratified simplicial spaces*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Complicial Simplices, Horns, and Elementary Anodyne Extensions

`PaperLib.AlgebraicTopology.SimplicialSet.StratifiedSimplicialSet.ComplicialModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/StratifiedSimplicialSet/ComplicialModel.lean) · 67 public theorems · 17 definitions · 840 lines

This module defines standard complicial simplices and horns, elementary complicial anodyne extensions, complicial fibrations, unique lifting, and the predicates defining weak and strict complicial sets:

- The `i`-admissible neighborhood `InHornNeighborhood`, standard `i`-admissible simplices `complicialSimplex` (`Δ^i[n]`), thinness domains and codomains `complicialThinnessDomain` (`Δ^i[n]'`) and `complicialThinnessCodomain` (`Δ^i[n]''`), and complicial horns `complicialHorn` (`Λ^i[n]`), together with face-marking characterizations;
- Regular complicial horn inclusions `complicialHornInclusion` and entire thinness extensions `complicialThinnessExtension`, including the `n ≤ 1` identity bridge to `n ≥ 1` indexing (`arrow_mk_complicialThinnessExtension_eq_id`, `hasLiftingProperty_complicialThinnessExtension_succ_iff`, `hasUniqueLiftingProperty_complicialThinnessExtension_succ_iff`);
- Elementary complicial anodyne extensions `IsElementaryAnodyne` / `elementaryAnodynes`, their weakly saturated closure `anodyneExtensions`, complicial fibrations `complicialFibrations`, unique lifting `HasUniqueLiftingProperty`, and the predicates `IsComplicial` and `IsStrictComplicial`.

**Main declarations**

- `PaperLib.StratSSet.InHornNeighborhood`, `PaperLib.StratSSet.complicialSimplex`, `PaperLib.StratSSet.complicialThinnessDomain`, `PaperLib.StratSSet.complicialThinnessCodomain`, `PaperLib.StratSSet.complicialHorn`: standard complicial simplices and horns in `StratSSet`.
- `PaperLib.StratSSet.complicialHornInclusion`, `PaperLib.StratSSet.complicialThinnessExtension`: elementary horn and thinness extensions and their low-dimensional identity bridge.
- `PaperLib.StratSSet.IsElementaryAnodyne`, `PaperLib.StratSSet.elementaryAnodynes`, `PaperLib.StratSSet.anodyneExtensions`, `PaperLib.StratSSet.complicialFibrations`, `PaperLib.StratSSet.IsComplicial`, `PaperLib.StratSSet.HasUniqueLiftingProperty`, `PaperLib.StratSSet.IsStrictComplicial`: complicial anodyne extensions, complicial fibrations, unique lifting, and weak and strict complicial set predicates.

**Literature-linked results**

- *theorem, exact match* — Verity's complicial simplices, admissible horns, thinness extensions, elementary anodynes, and weak/strict complicial sets. (10 declarations; Verity 2008; Ozornova & Rovelli 2020)
- *theorem, exact match* — Regularity of complicial horn inclusions, entirety of thinness extensions, RLP characterization of complicial fibrations, and strict-to-weak implication. (4 declarations; Verity 2008; Ozornova & Rovelli 2020)

**Sources**: [Verity 2008](https://doi.org/10.1016/j.aim.2008.06.003), *Weak complicial sets I. Basic homotopy theory*; [Ozornova & Rovelli 2020](https://doi.org/10.2140/agt.2020.20.1543), *Model structures for (∞,n)–categories on (pre)stratified simplicial sets and prestratified simplicial spaces*; [Riehl & Verity 2015](https://doi.org/10.1016/j.aim.2015.04.021), *The 2-category theory of quasi-categories*


### Stratified Simplicial Sets

`PaperLib.AlgebraicTopology.SimplicialSet.StratifiedSimplicialSet.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/StratifiedSimplicialSet/Defs.lean) · 117 public theorems · 36 definitions · 1,070 lines

This module defines stratifications on simplicial sets, their complete lattice structure and Galois connections, the category `StratSSet` of stratified simplicial sets, the forgetful functor `StratSSet.forget : StratSSet ⥤ SSet`, the minimal (`flat`) and maximal (`sharp`) stratification functors together with their adjunctions `flatAdj` and `sharpAdj`, the classes of regular and entire morphisms in `StratSSet`, the cellular boundary and top-marking simplex inclusions, and weakly saturated morphism closures.

**Main declarations**

- `PaperLib.SSet.IsStratification`, `PaperLib.SSet.Stratification`, `PaperLib.SSet.Stratification.equivNonDegenerate`, `PaperLib.SSet.Stratification.galoisConnection_map_comap`: stratifications on a simplicial set, their complete lattice structure, order isomorphism with subsets of positive-dimensional non-degenerate simplices, and pushforward–pullback Galois connection.
- `PaperLib.StratSSet`, `PaperLib.StratSSet.IsMarked`, `PaperLib.StratSSet.forget`, `PaperLib.StratSSet.flat`, `PaperLib.StratSSet.sharp`, `PaperLib.StratSSet.flatAdj`, `PaperLib.StratSSet.sharpAdj`: category of stratified simplicial sets and its minimal and maximal stratification adjunctions.
- `PaperLib.StratSSet.IsRegular`, `PaperLib.StratSSet.IsEntire`, `PaperLib.StratSSet.regularMorphisms`, `PaperLib.StratSSet.entireMorphisms`: regular and entire morphisms of stratified simplicial sets and characterization of isomorphisms as regular entire morphisms.
- `PaperLib.StratSSet.topMarkedSimplex`, `PaperLib.StratSSet.boundaryFlatInclusion`, `PaperLib.StratSSet.flatToTopMarkedInclusion`, `PaperLib.StratSSet.saturatedClosure`: top-marked simplices, generating cellular inclusions, and weakly saturated morphism closure in `StratSSet`.

**Literature-linked results**

- *theorem, exact match* — Stratified simplicial sets StratSSet, minimal (flat) and maximal (sharp) adjoints to forget, regular/entire morphisms, and saturated closure. (11 declarations; Verity 2008)
- *theorem, exact match* — Isomorphisms as regular+entire maps, regularity/entirety of generating simplex inclusions, and right-lifting stability of saturated closures. (4 declarations; Verity 2008)

**Sources**: [Verity 2008](https://doi.org/10.1016/j.aim.2008.06.003), *Weak complicial sets I. Basic homotopy theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Truncation, Trivialization, Core, and Marked Simplicial Set Bridge

`PaperLib.AlgebraicTopology.SimplicialSet.StratifiedSimplicialSet.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/StratifiedSimplicialSet/Truncation.lean) · 106 public theorems · 41 definitions · 1,054 lines

This module develops the maximal thin core `thinCore` (`sharp ⊣ thinCore`), the `k`-truncation, `k`-trivialization, and `k`-core functors (`truncFunctor k ⊣ coskFunctor k ⊣ coreFunctor k`) with their idempotent comonad/monad structures and `k = 0` specializations, simplex marking extensions and right-lifting criteria for `IsKTrivial k X`, and the reflection `toMarkedSSet ⊣ fromMarkedSSet` identifying `TauCeti.MarkedSSet` with `1`-trivial stratified simplicial sets.

**Main declarations**

- `PaperLib.StratSSet.thinSubcomplex`, `PaperLib.StratSSet.thinCore`, `PaperLib.StratSSet.sharpThinCoreAdj`: maximal thin subcomplex and right adjoint `U_♯` to `sharp`.
- `PaperLib.StratSSet.truncFunctor`, `PaperLib.StratSSet.coskFunctor`, `PaperLib.StratSSet.truncCoskAdj`, `PaperLib.StratSSet.coreSubcomplex`, `PaperLib.StratSSet.coreFunctor`, `PaperLib.StratSSet.coskCoreAdj`: `k`-truncation, `k`-trivialization, and `k`-core functors and their adjunctions.
- `PaperLib.StratSSet.truncComonad`, `PaperLib.StratSSet.coskMonad`, `PaperLib.StratSSet.coreComonad`, `PaperLib.StratSSet.coskTowerNatTrans`, `PaperLib.StratSSet.coreTowerNatTrans`: idempotent comonad/monad structures and tower comparison transformations.
- `PaperLib.StratSSet.IsKTrivial`, `PaperLib.StratSSet.aboveDimMarkedSimplex`, `PaperLib.StratSSet.flatToAboveDimMarkedSimplex`, `PaperLib.StratSSet.oneTrivialEnvelope`: `k`-triviality, triviality extensions, `1`-trivial envelopes, and lifting criteria.
- `PaperLib.StratSSet.toMarkedSSet`, `PaperLib.StratSSet.fromMarkedSSet`, `PaperLib.StratSSet.toFromMarkedAdj`, `PaperLib.StratSSet.fullyFaithfulFromMarkedSSet`: adjunction and `1`-trivial equivalence with `TauCeti.MarkedSSet`.

**Literature-linked results**

- *theorem, exact match* — Thin core adjunction, k-truncation/coskeleton/core adjoint triple, and adjunction between StratSSet and marked simplicial sets. (11 declarations; Verity 2008; Riehl & Verity 2022)
- *theorem, exact match* — Full faithfulness of MarkedSSet ↪ StratSSet with essential image the 1-trivial stratified simplicial sets. (3 declarations; Verity 2008; Riehl & Verity 2022)

**Sources**: [Verity 2008](https://doi.org/10.1016/j.aim.2008.06.003), *Weak complicial sets I. Basic homotopy theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Barycentric Subdivision and Barratt's Last-Vertex Transformation

`PaperLib.AlgebraicTopology.SimplicialSet.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/Subdivision.lean) · 47 public theorems · 13 definitions · 718 lines

This module develops the order-theoretic combinatorics and homotopical properties of barycentric subdivision `SSet.sd : SSet.{u} ⥤ SSet.{u}` and Barratt's natural last-vertex transformation `SSet.lastVertex : SSet.sd ⟶ 𝟭 SSet`:

1. **Chain maxima and initial-segment Galois insertions** (`PartialOrder.NonemptyFiniteChains`): every element `p : P` determines a singleton chain `singleton p`, making `NonemptyFiniteChains P` nontrivial whenever `P` is nontrivial. On a linearly ordered set `L`, `maxOrderHom : NonemptyFiniteChains L →o L` sends each nonempty finite chain to its greatest element naturally in `L`; when `L` has a least element and finite principal initial segments, `initialSegmentOrderEmbedding` (`x ↦ Finset.Iic x`) forms a `GaloisInsertion` (`galoisInsertionMaxInitialSegment`).
2. **Simplicial homotopies on poset nerves** (`CategoryTheory.nerve.homotopyOfLE`): pointwise inequality `∀ p, f p ≤ g p` between order-preserving maps `f g : P →o Q` induces an explicit `SSet.Homotopy` between `nerveMap f.monotone.functor` and `nerveMap g.monotone.functor`, yielding a simplicial deformation retraction of `nerve (NonemptyFiniteChains L)` onto `nerve L` (`homotopyIdMaxInitialSegment`).
3. **Barratt's last-vertex transformation and `π₀` invariance**: `SimplexCategory.sdLastVertex` admits section `SimplexCategory.sdInitialSection n` (an isomorphism at `n = 0`, `SimplexCategory.sdZeroIso`) and is a weak homotopy equivalence, making `SimplexCategory.sd.obj ⦋n⦌` and `SSet.sd.obj Δ[n]` weakly contractible and connected; left Kan extension yields `SSet.lastVertex : SSet.sd ⟶ 𝟭 SSet`, nonemptiness preservation `SSet.nonempty_sd_obj_iff`, and the connected-component equivalence `SSet.π₀SdEquiv : π₀ (SSet.sd.obj X) ≃ π₀ X` (`SSet.bijective_mapπ₀_lastVertex`).

**Main declarations**

- `PartialOrder.NonemptyFiniteChains.singleton`, `PartialOrder.NonemptyFiniteChains.maxOrderHom`, `PartialOrder.NonemptyFiniteChains.initialSegmentOrderEmbedding`, `PartialOrder.NonemptyFiniteChains.galoisInsertionMaxInitialSegment`.
- `CategoryTheory.nerve.homotopyOfLE`, `CategoryTheory.nerve.nerveMap_initialSegment_comp_maxOrderHom`, `CategoryTheory.nerve.homotopyIdMaxInitialSegment`.
- `SimplexCategory.sdLastVertex`, `SimplexCategory.sdInitialSection`, `SimplexCategory.sdZeroIso`, `SimplexCategory.sdHomotopyIdLastVertexInitialSection`, `SimplexCategory.isWeaklyContractible_sd_obj`, `SimplexCategory.isConnected_sd_obj`.
- `SSet.isWeaklyContractible_sd_stdSimplex`, `SSet.isConnected_sd_stdSimplex`, `SSet.lastVertex`, `SSet.sdVertexLift`, `SSet.nonempty_sd_obj_iff`, `SSet.π₀SdEquiv`, `SSet.bijective_mapπ₀_lastVertex`.

**Literature-linked results**

- *theorem, exact match* — Bijectivity of Barratt's last-vertex map on pi_0 and connectedness invariance under barycentric subdivision. (2 declarations; Kan 1957)

**Sources**: [Kan 1957](https://doi.org/10.2307/2372558), *On c.s.s. Complexes*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Twisted Cartesian Products of Simplicial Sets

`PaperLib.AlgebraicTopology.SimplicialSet.TwistedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSet/TwistedProduct.lean) · 72 public theorems · 26 definitions · 1,342 lines

This module develops the twisted Cartesian product `SSet.twistedProduct X A γ hγ_norm hγ_cocycle` (`NA ×_γ X`) associated to a normalized `2`-cocycle `γ : SSet.Cochain X A 2` on a simplicial set `X` with coefficients in an additive abelian group `A`, where `NA = nerve (SingleObj (ULift.{u} (Multiplicative A)))`.

**Main declarations**

- `SSet.nerveAddGroup`, `SSet.nerveAddGroup.eval`, `SSet.nerveAddGroup.mk`, `SSet.nerveAddGroup.edgeEquiv`, `SSet.nerveAddGroup.mk₂`, `SSet.nerveAddGroupSimplexEquiv`: degreewise abelian group structure and coordinate APIs on `N(A)`.
- `SSet.twistingFunc`, `SSet.twistingFunc_eval`, `SSet.twistingFunc_two`, `SSet.twistMap`: twisting function `η_γ : X _⦋n + 1⦌ → NA _⦋n⦌` and simplicial twist map `twistMap γ φ x`.
- `SSet.twistedProduct`, `SSet.twistedProduct.proj`, `SSet.twistedProduct.fiberIncl`, `SSet.twistedProduct.act`, `SSet.twistedProduct.fibration_proj`: twisted product `X_γ = NA ×_γ X`, projection, fiber inclusion, free transitive `NA`-action, and Kan fibration proof (`HomotopicalAlgebra.Fibration`).
- `SSet.twistedProduct.pullbackMap`, `SSet.twistedProduct.pullbackIsPullback`, `SSet.twistedProduct.pullbackIso`, `SSet.twistedProduct.isoOfCoboundary`, `SSet.twistedProduct.sectionEquiv`, `SSet.twistedProduct.exists_section_iff`: pullback isomorphism, coboundary isomorphism, section-cochain bijection, and section torsor.
- `SSet.twistedProduct.centralHom`, `SSet.twistedProduct.conj_fiber_eq`, `SSet.twistedProduct.centralHom_mem_center`, `SSet.twistedProduct.pi1_twisted_rel`, `SSet.twistedProduct.pi1ZModTwoTrivialIso`, `SSet.twistedProduct.pi1ZModTwoNontrivialIso`: algebraic fundamental group structure of `X_γ` and `ZMod 2 × ZMod 2` vs `ZMod 4` witnesses.

**Literature-linked results**

- *theorem, exact match* — Kan-fibration property of twisted Cartesian products, section existence criterion, and central extension relation on pi_1. (4 declarations; Goerss & Jardine 2009)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*


