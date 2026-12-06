# Limits

Area `PaperLib.CategoryTheory.Limits` of DeepMind's PaperLib: 30 modules, 1,452 public theorems, 546 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArrowCorrespondence/AdjointDescent` | 15 | Adjoint Limit-Colimit Descent Duality via Conjugate Mates |
| `ArrowCorrespondence/CospanMapping` | 70 | Restricted Arrow Cospans, Contravariant Mapping Pullbacks, and Čech Squares |
| `ArrowCorrespondence/Defs` | 47 | Restricted Arrow Correspondence Spans and Pullback Pasting |
| `CategoricalQuotient/Basic` | 52 | Invariant Morphisms and Universal Categorical Quotients |
| `CategoricalQuotient/Colimit` | 40 | Colimit Characterizations, Preservation, and Orbit Quotients |
| `CategoricalQuotient/CommutingAction` | 27 | Commuting Actions, Iterated Categorical Quotients, and Invariant Subalgebras |
| `Coimage` | 67 | Quotient Objects, Pushouts of Epimorphisms, and Categorical Coimages |
| `ConnectedComponents` | 31 | Functoriality, Equivalence Invariance, and Finite-Product Cohesion of Connected Components |
| `ConservativeCocompletion` | 24 | Free Conservative Cocompletions, Continuous Presheaves, and Kelly's Theorem 6.23 |
| `Filtered/Comparison` | 57 | Filtered Comparison Isomorphisms, Duality, and Canonical Evaluation |
| `Filtered/RelativeColimit` | 56 | Filtering Inductive Limits and Relative Colimit Functors |
| `Filtered/WellCofiltered` | 95 | Well-Cofiltered and Well-Filtered Categories |
| `FormalProduct` | 37 | Free Product Completion (`FormalProduct`) |
| `GraphIncidence` | 61 | Bipartite Graph Flag and Incidence-Subdivision Categories |
| `IsoComma` | 57 | Iso-Comma Categories, Groupoid Total Arrows, and Limit Closure |
| `LaxEqualizer` | 23 | Categorical and Symmetric Monoidal Lax Equalizers |
| `LaxSurjective` | 68 | Lax Surjective Functors and Twisted-Arrow Posetal Lifting |
| `ProjectiveSketch` | 16 | Ehresmann Projective Sketches and Model Categories |
| `QuillenGen/Basic` | 53 | Quillen Negation Monoids and Retracts of Cartesian Powers |
| `RelTwistedArrow/Basic` | 32 | Twisted Arrow Categories and the Relative Twisted Arrow Poset |
| `RelTwistedArrow/Decomposition` | 25 | Top-Source Coreflection and Inductive Pushout/Pullback Decomposition of `RelTwistedArrow` |
| `RelTwistedArrow/Fiber` | 45 | Pushout/Pullback Adjunctions, Factorization Subcategories, and Fiber Equivalence |
| `Span` | 85 | The Span Category and Semiadditive Comparison Morphisms |
| `StrictInitial` | 55 | Slice Characterization and Inheritance of Strict Initial and Strict Terminal Objects |
| `SurjectionQuotient` | 106 | Category of Nonempty Finite Surjections and Surjection Quotient Posets |
| `WalkingRetract` | 87 | The Walking Retract Category and Pullback Stability of Sections |
| `WeakPullback` | 56 | Weak Pullbacks, Beck--Chevalley Calculus, and Difunctional Relations |
| `ZeroCofinal/Basic` | 24 | Zero-Cofinal and Zero-Initial Functors: Definitions, Closure, and Witnesses |
| `ZeroCofinal/Cover` | 11 | Pushout and Pullback Decompositions of Covered Index Categories |
| `ZeroCofinal/KanExtension` | 30 | Pointwise Kan Extensions and Colimit/Limit Restriction for Zero-Cofinal Functors |

### Adjoint Limit-Colimit Descent Duality via Conjugate Mates

`PaperLib.CategoryTheory.Limits.ArrowCorrespondence.AdjointDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ArrowCorrespondence/AdjointDescent.lean) · 15 public theorems · 4 definitions · 334 lines

This module develops conjugate transition isomorphisms, whiskered mate naturality, contravariant right-adjoint transport of colimits to limits, and adjoint descent-to-codescent duality between right-adjoint equalizer forks and left-adjoint coequalizer coforks.

**Main declarations**

- `CategoryTheory.conjugateCompIso`: inverse conjugate natural isomorphism `L₁₂ ≅ L₁ ⋙ L₂` associated to a right-adjoint composition isomorphism `R₂ ⋙ R₁ ≅ R₁₂`.
- `CategoryTheory.conjugateSymm_whiskerLeft_naturality`: naturality of inverse conjugate mates with respect to left and right whiskering across composite adjunctions.
- `CategoryTheory.isLimitMapConeOpOfIsColimit`: contravariant right adjoints send opposite colimit cocones to limit cones.
- `CategoryTheory.conjugateCofork`, `CategoryTheory.nonempty_isColimit_conjugateCofork_iff`, `CategoryTheory.isColimitConjugateCoforkOfEqualizer`: conjugate codescent cofork and its coequalizer-equalizer duality, together with an active `[Nontrivial]` witness `CategoryTheory.exists_isColimit_conjugateCofork`.

**Literature-linked results**

- *theorem, close match* — Conjugate calculus of adjunctions and duality between equalizers and coequalizers of conjugate pairs. (5 declarations; Mac Lane 1971)

**Sources**: [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


### Restricted Arrow Cospans, Contravariant Mapping Pullbacks, and Čech Squares

`PaperLib.CategoryTheory.Limits.ArrowCorrespondence.CospanMapping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ArrowCorrespondence/CospanMapping.lean) · 70 public theorems · 20 definitions · 994 lines

This module develops arrow cospans in `CategoryTheory.Arrow`, their pushout-left (`CategoryTheory.Arrow.Cospan.IsPushoutLeft`) and restricted (`CategoryTheory.Arrow.Cospan.IsRestricted`) predicates, the categorical equivalence `(Arrow C)ᵒᵖ ≌ Arrow Cᵒᵖ` (`CategoryTheory.Arrow.opEquivalence`), contravariant functoriality turning restricted arrow cospans into restricted arrow correspondence spans, relative mapping cones and pullbacks $M(A_1, Y) \to M(A_0, Y) \times_{M(A_0, Z)} M(A_1, Z)$ (`CategoryTheory.Arrow.RelativeMappingCone` and `CategoryTheory.Arrow.RelativeMappingCone.IsPullbackCone`) carrying pushouts to pullbacks and co-Čech pushouts in `Arrow C` to Čech kernel pairs in `D`, and concrete separation witnesses.

**Main declarations**

- `CategoryTheory.Arrow.Cospan`, `CategoryTheory.Arrow.Cospan.IsPushoutLeft`, `CategoryTheory.Arrow.Cospan.IsRestricted`: arrow cospans and their pushout-left and restricted predicates.
- `CategoryTheory.Arrow.opFunctor`, `CategoryTheory.Arrow.unopFunctor`, `CategoryTheory.Arrow.opEquivalence`, `CategoryTheory.Arrow.Cospan.toOpCorrSpan`, `CategoryTheory.Arrow.Cospan.mapContravariant`: opposite arrow equivalence and contravariant transport of restricted arrow cospans to restricted arrow correspondence spans.
- `CategoryTheory.Arrow.RelativeMappingCone`, `CategoryTheory.Arrow.RelativeMappingCone.IsPullbackCone`, `CategoryTheory.Arrow.RelativeMappingCone.toPullbackCone`, `CategoryTheory.Arrow.RelativeMappingCone.ofPullbackCone`, `CategoryTheory.Arrow.RelativeMappingCone.ofHasPullback`, `CategoryTheory.Arrow.RelativeMappingCone.comparisonArrow`, `CategoryTheory.Arrow.RelativeMappingCone.pullbackMap`, `CategoryTheory.Arrow.RelativeMappingCone.mapArrowHom`, `CategoryTheory.Arrow.RelativeMappingCone.corrSpanOfCospan`: relative mapping cones, limit pullback mixin, bridges to `CategoryTheory.Limits.PullbackCone` and `HasPullback`, and functorial contravariant induced morphisms.
- `CategoryTheory.Arrow.RelativeMappingCone.isPullback_mapArrowHom_of_isPushout`, `CategoryTheory.Arrow.RelativeMappingCone.isRestricted_corrSpan_of_cospan`, `CategoryTheory.Arrow.isPushout_cocech_of_target_id`, `CategoryTheory.Arrow.RelativeMappingCone.isKernelPair_cech_of_cocech`: pushout-to-pullback base change, restricted cospan-to-span duality, and co-Čech-to-Čech kernel-pair duality.
- `CategoryTheory.Arrow.Cospan.isRestricted_mapContravariant_yoneda_of_right_eq_id`, `CategoryTheory.Arrow.Cospan.isRestricted_mapContravariant_yoneda_bool_of_right_eq_id`: contravariant exponentiation carries any pushout arrow cospan whose right leg has target identity to a restricted arrow correspondence span.

**Literature-linked results**

- *theorem, close match* — Levelwise pushouts in arrow categories, opposite-category duality between arrow cospans and correspondence spans, and mapping-cone pullback transfer. (6 declarations; Borceux 1994)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Restricted Arrow Correspondence Spans and Pullback Pasting

`PaperLib.CategoryTheory.Limits.ArrowCorrespondence.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ArrowCorrespondence/Defs.lean) · 47 public theorems · 13 definitions · 666 lines

This module develops arrow correspondence spans in `CategoryTheory.Arrow`, their pullback-left (`CategoryTheory.Arrow.CorrSpan.IsPullbackLeft`) and restricted (`CategoryTheory.Arrow.CorrSpan.IsRestricted`) predicates, canonical operations on arrow correspondence spans (identities, backward spans, forward spans, pullback pasting, binary Cartesian products, and covariant functoriality), levelwise pullback characterizations in `CategoryTheory.Arrow`, closure of pullback and restricted arrow spans under pasting and products, and concrete separation witnesses in `Type 0`.

**Main declarations**

- `CategoryTheory.Arrow.CorrSpan`, `CategoryTheory.Arrow.CorrSpan.IsPullbackLeft`, `CategoryTheory.Arrow.CorrSpan.IsRestricted`: arrow correspondence spans and their pullback-left and restricted predicates.
- `CategoryTheory.Arrow.CorrSpan.id`, `CategoryTheory.Arrow.CorrSpan.ofBackward`, `CategoryTheory.Arrow.CorrSpan.ofForward`, `CategoryTheory.Arrow.CorrSpan.paste`, `CategoryTheory.Arrow.prodObj`, `CategoryTheory.Arrow.prodHom`, `CategoryTheory.Arrow.CorrSpan.prod`, `CategoryTheory.Arrow.CorrSpan.map`: canonical operations and covariant functoriality on arrow correspondence spans.
- `CategoryTheory.Arrow.isPullback_of_levelwise`, `CategoryTheory.Arrow.isPullback_left_of_isPullback`, `CategoryTheory.Arrow.isPullback_right_of_isPullback`, `CategoryTheory.Arrow.isPullback_iff_levelwise_of_hasInitial`: levelwise pullback squares in `CategoryTheory.Arrow`.
- `CategoryTheory.Arrow.CorrSpan.isPullback_apex_paste`, `CategoryTheory.Arrow.CorrSpan.isPullbackLeft_paste`, `CategoryTheory.Arrow.CorrSpan.isRestricted_paste`, `CategoryTheory.Arrow.CorrSpan.isPullbackLeft_prod`, `CategoryTheory.Arrow.CorrSpan.isRestricted_prod`: stability of pullback and restricted arrow correspondence spans under pasting and binary Cartesian products.
- `CategoryTheory.Arrow.CorrSpan.isPullbackLeft_forward_id_unit_bool`, `CategoryTheory.Arrow.CorrSpan.not_isRestricted_forward_id_unit_bool`, `CategoryTheory.Arrow.CorrSpan.isIso_rightLeg_left_backward_proj_bool_unit`, `CategoryTheory.Arrow.CorrSpan.not_isPullbackLeft_backward_proj_bool_unit`, `CategoryTheory.Arrow.CorrSpan.exists_isPullbackLeft`, `CategoryTheory.Arrow.CorrSpan.exists_not_isPullbackLeft`, `CategoryTheory.Arrow.CorrSpan.exists_isRestricted`, `CategoryTheory.Arrow.CorrSpan.exists_not_isRestricted`: concrete set-level separation and `[Nontrivial]` witnesses for `CategoryTheory.Arrow.CorrSpan.IsPullbackLeft` and `CategoryTheory.Arrow.CorrSpan.IsRestricted`.

**Literature-linked results**

- *theorem, close match* — Levelwise characterization of pullbacks in functor/arrow categories and stability of pullback squares under pasting and products. (8 declarations; Mac Lane 1971)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


### Invariant Morphisms and Universal Categorical Quotients

`PaperLib.CategoryTheory.Limits.CategoricalQuotient.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/CategoricalQuotient/Basic.lean) · 52 public theorems · 8 definitions · 584 lines

This module develops the categorical theory of $G$-invariant morphisms (`PaperLib.CategoryTheory.IsGInvariantHom`) and universal categorical quotients (`PaperLib.CategoryTheory.IsCategoricalQuotient`) of an object in an arbitrary category equipped with an action by endomorphisms. We establish closure properties of $G$-invariant morphisms under postcomposition, monomorphisms, isomorphisms, reindexing, and functors; universal descent and the induced hom-set equivalence (`PaperLib.CategoryTheory.IsCategoricalQuotient.homEquiv`); the epimorphism property (`PaperLib.CategoryTheory.IsCategoricalQuotient.epi`); uniqueness of categorical quotients up to unique isomorphism (`PaperLib.CategoryTheory.IsCategoricalQuotient.uniqueUpToIso`, `PaperLib.CategoryTheory.IsCategoricalQuotient.existsUnique_iso`); functoriality along equivariant morphisms (`PaperLib.CategoryTheory.IsCategoricalQuotient.map`); and concrete `[Nontrivial]` witnesses for the sign action of $\mathbb{Z}^\times$ on $\mathbb{Z}$. Note that upstream `CategoryTheory.Quotient` constructs quotient *categories* by `HomRel` congruences on morphisms, whereas `PaperLib.CategoryTheory.IsCategoricalQuotient` expresses the universal categorical quotient of an object inside an ambient category.

**Main definitions**

- `PaperLib.CategoryTheory.IsGInvariantHom`, `PaperLib.CategoryTheory.IsCategoricalQuotient`: $G$-invariance and the universal categorical quotient property of a morphism $\pi : X \to Y$.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.desc`, `PaperLib.CategoryTheory.IsCategoricalQuotient.homEquiv`: universal descent of $G$-invariant morphisms and the canonical bijection $\mathrm{Hom}(Y, Z) \simeq \{f : X \to Z \mid f \text{ is } G\text{-invariant}\}$.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.uniqueUpToIso`: canonical comparison isomorphism between two categorical quotients of the same action.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.map`: functorial morphism induced between categorical quotients by an equivariant morphism.
- `PaperLib.CategoryTheory.intUnitsSignAct`, `PaperLib.CategoryTheory.natAbsTypeHom`: the sign action of $\mathbb{Z}^\times$ on $\mathbb{Z}$ and the absolute value map $\mathbb{Z} \to \mathbb{N}$ in the category of types.

**Main results**

- `PaperLib.CategoryTheory.IsGInvariantHom.comp`, `PaperLib.CategoryTheory.isGInvariantHom_comp_iff_of_mono`, `PaperLib.CategoryTheory.IsGInvariantHom.reindex`, `PaperLib.CategoryTheory.IsGInvariantHom.map`: closure properties of $G$-invariant morphisms under postcomposition, monomorphisms, isomorphisms, reindexing, and functors.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.epi`, `PaperLib.CategoryTheory.IsCategoricalQuotient.existsUnique_iso`, `PaperLib.CategoryTheory.IsCategoricalQuotient.uniqueUpToIso_refl`, `PaperLib.CategoryTheory.IsCategoricalQuotient.uniqueUpToIso_symm`, `PaperLib.CategoryTheory.IsCategoricalQuotient.uniqueUpToIso_trans`: epimorphism property, uniqueness of categorical quotients up to unique isomorphism, and coherence.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.fac_map`, `PaperLib.CategoryTheory.IsCategoricalQuotient.map_id`, `PaperLib.CategoryTheory.IsCategoricalQuotient.map_comp`: functoriality laws for categorical quotients along equivariant morphisms.
- `PaperLib.CategoryTheory.isCategoricalQuotient_natAbsTypeHom`, `PaperLib.CategoryTheory.isGInvariantHom_constZero`, `PaperLib.CategoryTheory.not_isCategoricalQuotient_constZero`: positive and negative `[Nontrivial]` witnesses on $\mathbb{Z}$ and $\mathbb{N}$.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Colimit Characterizations, Preservation, and Orbit Quotients

`PaperLib.CategoryTheory.Limits.CategoricalQuotient.Colimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/CategoricalQuotient/Colimit.lean) · 40 public theorems · 11 definitions · 609 lines

This module characterizes universal categorical quotients (`PaperLib.CategoryTheory.IsCategoricalQuotient`) as colimits in the ambient category, establishes preservation of categorical quotients and their descended morphisms under colimit-preserving functors and left adjoints, connects monoid actions via `CategoryTheory.SingleObj` and `Action` to colimits and trivial-action morphisms, and proves that the canonical projection onto the orbit quotient of a group action on a type is a categorical quotient in the category of types.

**Main definitions**

- `PaperLib.CategoryTheory.IsCategoricalQuotient.isColimitCofork`: colimit coequalizer cofork associated to a single-endomorphism categorical quotient.
- `PaperLib.CategoryTheory.endomorphismParallelFamily`, `PaperLib.CategoryTheory.endomorphismCotrident`, `PaperLib.CategoryTheory.IsCategoricalQuotient.isColimitEndomorphismCotrident`, `PaperLib.CategoryTheory.endomorphismParallelFamilyCompIso`: identity-augmented parallel family and wide-coequalizer cotrident realization of arbitrary-family categorical quotients.
- `PaperLib.CategoryTheory.actionHomTrivialEquiv`, `PaperLib.CategoryTheory.singleObjCocone`, `PaperLib.CategoryTheory.IsCategoricalQuotient.isColimitSingleObjCocone`: equivalence with equivariant morphisms into trivial actions and colimit cocone over `CategoryTheory.SingleObj`.
- `PaperLib.CategoryTheory.mulActionTypeAct`, `PaperLib.CategoryTheory.orbitQuotientTypeHom`, `PaperLib.CategoryTheory.intSignOrbitQuotientIsoNat`: endomorphism family and canonical orbit projection for group actions in the category of types, and the comparison isomorphism $\mathbb{Z}/\mathbb{Z}^\times \cong \mathbb{N}$.

**Main results**

- `PaperLib.CategoryTheory.IsCategoricalQuotient.of_isColimit_cofork`, `PaperLib.CategoryTheory.isCategoricalQuotient_punit_iff_nonempty_isColimit_cofork`, `PaperLib.CategoryTheory.isCategoricalQuotient_punit_of_retract`, `PaperLib.CategoryTheory.isCategoricalQuotient_punit_map_of_retract`: characterization of single-endomorphism categorical quotients as colimit coequalizer coforks and absoluteness of split-idempotent categorical quotients.
- `PaperLib.CategoryTheory.isGInvariantHom_iff_forall_endomorphismParallelFamily`, `PaperLib.CategoryTheory.IsCategoricalQuotient.of_isColimit_endomorphismCotrident`, `PaperLib.CategoryTheory.isCategoricalQuotient_iff_nonempty_isColimit_endomorphismCotrident`: characterization of arbitrary-family categorical quotients (including empty index types) as colimit wide-coequalizer cotridents.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.map_of_preservesColimit`, `PaperLib.CategoryTheory.IsCategoricalQuotient.map_desc_of_preservesColimit`, `PaperLib.CategoryTheory.IsCategoricalQuotient.map_of_adjunction`, `PaperLib.CategoryTheory.IsCategoricalQuotient.map_desc_of_adjunction`: preservation of categorical quotients and universal descent under colimit-preserving functors and left adjoints.
- `PaperLib.CategoryTheory.isGInvariantHom_singleObj_iff`, `PaperLib.CategoryTheory.isGInvariantHom_action_iff`, `PaperLib.CategoryTheory.IsCategoricalQuotient.of_isColimit_singleObjCocone`, `PaperLib.CategoryTheory.isCategoricalQuotient_singleObj_iff_nonempty_isColimit`: colimit characterization of categorical quotients for monoid actions over `CategoryTheory.SingleObj`.
- `PaperLib.CategoryTheory.isGInvariantHom_orbitQuotientTypeHom`, `PaperLib.CategoryTheory.isCategoricalQuotient_orbitQuotientTypeHom`, `PaperLib.CategoryTheory.not_isCategoricalQuotient_id_mulActionTypeAct_intUnits`: categorical quotient property of set-theoretic group orbit quotients and `[Nontrivial]` witnesses on $\mathbb{Z}$ under $\mathbb{Z}^\times$.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*


### Commuting Actions, Iterated Categorical Quotients, and Invariant Subalgebras

`PaperLib.CategoryTheory.Limits.CategoricalQuotient.CommutingAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/CategoricalQuotient/CommutingAction.lean) · 27 public theorems · 9 definitions · 442 lines

This module develops the descent of commuting endomorphism families across universal categorical quotients (`PaperLib.CategoryTheory.IsCategoricalQuotient`), the iterated Fubini law identifying sequential quotients by commuting actions with the product-action quotient, and the affine invariant-ring realization of categorical quotients in `(CommAlgCat R)ᵒᵖ`.

**Main definitions**

- `PaperLib.CategoryTheory.ActionsCommute`, `PaperLib.CategoryTheory.sumAction`, `PaperLib.CategoryTheory.prodAction`: pointwise commutativity of two endomorphism families `actG : G → (X ⟶ X)` and `actA : A → (X ⟶ X)`, their disjoint-sum action `G ⊕ A → (X ⟶ X)`, and their combined product action `G × A → (X ⟶ X)`.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.commutingEnd`: descent of a commuting action `actA` across a categorical quotient `π : X ⟶ Y` of `actG`.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.commutingSquareDesc`: canonical comparison arrow `XA ⟶ YA` in the commuting quotient square `X ⟶ XA ⟶ YA = X ⟶ Y ⟶ YA`.
- `PaperLib.CommAlgCat.invariantSubalgebra`, `PaperLib.CommAlgCat.opEndOfAlgEquiv`: invariant subalgebra `A^G` of a commutative `R`-algebra under `G → (A ≃ₐ[R] A)` and the induced contravariant endomorphism family in `(CommAlgCat R)ᵒᵖ`.
- `PaperLib.CommAlgCat.prodSwapAlgEquiv`, `PaperLib.CommAlgCat.diagonalToProdInvariantAlgEquiv`: coordinate transposition on `R × R` and diagonal identification of its invariant subalgebra with `R`.

**Main results**

- `PaperLib.CategoryTheory.isGInvariantHom_sumAction_iff`, `PaperLib.CategoryTheory.isGInvariantHom_prodAction_iff_of_hasId`: characterizations of invariance under disjoint-sum and unital product actions.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.fac_commutingEnd`, `PaperLib.CategoryTheory.IsCategoricalQuotient.commutingEnd_eq_of_fac`, `PaperLib.CategoryTheory.IsCategoricalQuotient.existsUnique_commutingEnd`, `PaperLib.CategoryTheory.IsCategoricalQuotient.commutingEnd_id_of_eq_id`, `PaperLib.CategoryTheory.IsCategoricalQuotient.commutingEnd_comp_of_eq_comp`: existence, uniqueness, and functoriality of the descended commuting action.
- `PaperLib.CategoryTheory.IsCategoricalQuotient.comp_of_commuting`, `PaperLib.CategoryTheory.IsCategoricalQuotient.fac_commutingSquareDesc`, `PaperLib.CategoryTheory.IsCategoricalQuotient.isCategoricalQuotient_commutingSquareDesc`: iterated categorical quotients and the categorical Fubini quotient square.
- `PaperLib.CommAlgCat.isGInvariantHom_op_iff`, `PaperLib.CommAlgCat.isCategoricalQuotient_op_invariantSubalgebraVal`: proof that `op (val) : op A ⟶ op (A^G)` is a universal categorical quotient in `(CommAlgCat R)ᵒᵖ`.
- `PaperLib.CommAlgCat.isCategoricalQuotient_op_prodSwap`: nontrivial categorical quotient witness on `R × R` under coordinate transposition.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Quotient Objects, Pushouts of Epimorphisms, and Categorical Coimages

`PaperLib.CategoryTheory.Limits.Coimage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/Coimage.lean) · 67 public theorems · 30 definitions · 1,117 lines

This module develops the dual poset of quotient objects of an object in an arbitrary category, the Hom-range intersection property and greatest lower bounds for binary and wide pushouts of epimorphisms, and the general theory of categorical coimages (`EpiFactorisation`, `IsCoimage`, `HasCoimage`, `HasCoimages`).

**Main definitions**

- `PaperLib.CategoryTheory.EpiUnder`, `PaperLib.CategoryTheory.QuotientObject`: epimorphic coslice objects under `X : C` and the partial order (with top element `⊤ = QuotientObject.mk (𝟙 X)`) of isomorphism classes of epimorphisms out of `X`, ordered by factorization (`[q'] ≤ [q]` iff `q'` factors through `q`), together with chosen representatives `QuotientObject.obj`, `QuotientObject.arrow`, `QuotientObject.underlyingIso`, `QuotientObject.ofLE`, and the order isomorphism `QuotientObject.orderIsoSubobjectOp` identifying `QuotientObject X ≃o Subobject (Opposite.op X)`.
- `PaperLib.CategoryTheory.Limits.EpiFactorisation`, `PaperLib.CategoryTheory.Limits.IsCoimage`, `PaperLib.CategoryTheory.Limits.CoimageFactorisation`, `PaperLib.CategoryTheory.Limits.HasCoimage`, `PaperLib.CategoryTheory.Limits.HasCoimages`, `PaperLib.CategoryTheory.Limits.coimage`, `PaperLib.CategoryTheory.Limits.coimage.π`, `PaperLib.CategoryTheory.Limits.coimage.ι`, `PaperLib.CategoryTheory.Limits.coimage.lift`, `PaperLib.CategoryTheory.Limits.coimageQuotientObject`: categorical coimages and their universal property, together with explicit constructions in `Type u` (`PaperLib.CategoryTheory.Limits.Types.epiFactorisation`, `PaperLib.CategoryTheory.Limits.Types.isCoimage`).

**Main results**

- `PaperLib.CategoryTheory.QuotientObject.isCoatom_iff`, `PaperLib.CategoryTheory.QuotientObject.mk_eq_top_iff`, `PaperLib.CategoryTheory.QuotientObject.mk_lt_top_iff`: characterization of top, proper, and maximal proper quotient objects.
- `PaperLib.CategoryTheory.IsPushout.epi_inl`, `PaperLib.CategoryTheory.IsPushout.epi_inr`, `PaperLib.CategoryTheory.IsPushout.epi_comp_inl`, `PaperLib.CategoryTheory.IsPushout.epi_comp_inr`, `PaperLib.CategoryTheory.IsPushout.isGLB_quotientObject`, `PaperLib.CategoryTheory.IsPushout.range_comp_eq_inter`, `PaperLib.CategoryTheory.natCard_range_epi_comp`: preservation of epimorphisms under pushouts, greatest lower bounds in `QuotientObject X`, Yoneda Hom-range intersection, and Hom-range cardinality invariance along epimorphisms.
- `PaperLib.CategoryTheory.Limits.hasWidePushout_of_isEmpty`, `PaperLib.CategoryTheory.Limits.isIso_widePushout_head_of_isEmpty`, `PaperLib.CategoryTheory.Limits.hasWidePushout_of_unique`, `PaperLib.CategoryTheory.Limits.epi_widePushout_head`, `PaperLib.CategoryTheory.Limits.epi_widePushout_ι`, `PaperLib.CategoryTheory.Limits.isGLB_quotientObject_widePushout_head`, `PaperLib.CategoryTheory.Limits.range_widePushout_head_comp`, `PaperLib.CategoryTheory.Limits.hasWidePushout_fin_of_hasPushout_epi`: wide pushouts over empty and singleton index types, epimorphic stability of head morphisms and legs (as scoped instances), greatest lower bounds in `QuotientObject X`, Hom-range intersection for wide pushouts, and inductive construction of finite wide pushouts of epimorphisms from binary pushouts of epimorphisms.
- `PaperLib.CategoryTheory.Limits.hasCoimage_iff_hasImage_op`, `PaperLib.CategoryTheory.Limits.hasCoimages_iff_hasImages_op`: opposite-category duality between categorical coimages and categorical images.
- `PaperLib.CategoryTheory.Limits.forall_isIso_coimage_π_imp_mono_iff_forall_mono_coimage_ι`, `PaperLib.CategoryTheory.Limits.forall_mono_imp_isIso_coimage_π_iff_balanced`, `PaperLib.CategoryTheory.Limits.mono_iff_isIso_coimage_π_of_balanced`, `PaperLib.CategoryTheory.Limits.not_mono_iff_exists_not_isIso_epi_factors_of_balanced`, `PaperLib.CategoryTheory.Limits.not_isIso_coimage_π_of_not_mono`, `PaperLib.CategoryTheory.Limits.not_mono_of_not_isIso_epi_factors`, `PaperLib.CategoryTheory.Limits.Types.instHasCoimages`, `PaperLib.CategoryTheory.Limits.Types.mono_iff_isIso_coimage_π`, `PaperLib.CategoryTheory.Limits.instHasCoimagesFinTwo`, `PaperLib.CategoryTheory.Limits.mono_coimage_ι_fin_two`, `PaperLib.CategoryTheory.Limits.exists_mono_and_not_isIso_coimage_π_fin_two`: characterization of monomorphic coimage inclusions via `IsIso (coimage.π f) → Mono f`, equivalence of the converse `Mono f → IsIso (coimage.π f)` with `Balanced C`, balanced-category monomorphism and proper-quotient factorization equivalences, and separating benchmark witnesses on `Type u` and `Fin 2`.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; Riehl 2017, *Category theory in context*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*


### Functoriality, Equivalence Invariance, and Finite-Product Cohesion of Connected Components

`PaperLib.CategoryTheory.Limits.ConnectedComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ConnectedComponents.lean) · 31 public theorems · 6 definitions · 541 lines

For any category `C`, `CategoryTheory.ConnectedComponents C` is the quotient of the object type of `C` by the zigzag equivalence relation `Zigzag`. This module establishes functoriality and natural transformation invariance of `Functor.mapConnectedComponents`, equivalence invariance of `ConnectedComponents`, the canonical bijection `ConnectedComponents (Discrete X) ≃ X`, binary and arbitrary finite indexed product preservation (`ConnectedComponents.prodEquiv`, `ConnectedComponents.piEquiv`, and `PreservesFiniteProducts Cat.connectedComponents`), the characterization of connected categories by unique inhabitance of `ConnectedComponents C`, and closure of preconnected and connected categories under arbitrary finite indexed products. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.CategoryTheory.Functor.mapConnectedComponents_id`, `PaperLib.CategoryTheory.Functor.mapConnectedComponents_comp`, `PaperLib.CategoryTheory.Functor.mapConnectedComponents_eq_of_natTrans`, `PaperLib.CategoryTheory.ConnectedComponents.equivOfEquivalence`: functoriality, natural-transformation invariance, and equivalence invariance of `ConnectedComponents`.
- `PaperLib.CategoryTheory.Discrete.instNontrivial`, `PaperLib.CategoryTheory.ConnectedComponents.isEmpty_iff`, `PaperLib.CategoryTheory.ConnectedComponents.nonempty_iff`, `PaperLib.CategoryTheory.ConnectedComponents.discreteEquiv`: inhabitance and discrete component bijection `ConnectedComponents (Discrete X) ≃ X`.
- `PaperLib.CategoryTheory.zigzag_prod_iff`, `PaperLib.CategoryTheory.ConnectedComponents.prodEquiv`, `PaperLib.CategoryTheory.zigzag_pi_iff`, `PaperLib.CategoryTheory.ConnectedComponents.piEquiv`, `PaperLib.CategoryTheory.Cat.instPreservesFiniteProductsConnectedComponents`: binary and finite-product decompositions of zigzags and connected components, and finite-product preservation of `Cat.connectedComponents` (Lawvere's categorical cohesion).
- `PaperLib.CategoryTheory.isPreconnected_iff_subsingleton_connectedComponents`, `PaperLib.CategoryTheory.isConnected_iff_nonempty_and_subsingleton_connectedComponents`, `PaperLib.CategoryTheory.isConnected_iff_nonempty_unique_connectedComponents`, `PaperLib.CategoryTheory.ConnectedComponents.uniqueOfIsConnected`, `PaperLib.CategoryTheory.IsPreconnected.pi`, `PaperLib.CategoryTheory.IsConnected.pi`, `PaperLib.CategoryTheory.isConnected_pi_fin_two`, `PaperLib.CategoryTheory.not_isConnected_discrete_bool`: connected-component characterizations of preconnected and connected categories, finite-product closure, and `[Nontrivial]` witnesses.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Free Conservative Cocompletions, Continuous Presheaves, and Kelly's Theorem 6.23

`PaperLib.CategoryTheory.Limits.ConservativeCocompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ConservativeCocompletion.lean) · 24 public theorems · 32 definitions · 1,064 lines

This module develops the general theory of free conservative cocompletions and continuous presheaves:

1. **Free conservative cocompletions**: `CategoryTheory.Limits.IsFreeConservativeCocompletionFor` formalizes the universal property of a fully faithful, cocontinuous functor `I : C ⥤ D` into a cocomplete category `D` such that every cocontinuous functor `F : C ⥤ E` into a cocomplete category `E` extends essentially uniquely to a cocontinuous functor `D ⥤ E`. Any two free conservative cocompletions of `C` are canonically equivalent under `C` (`CategoryTheory.Limits.Equivalence.ofFreeConservativeCocompletion`).
2. **Continuous presheaves and the continuous Yoneda adjunction**: for a small category `C : Type u`, `CategoryTheory.Presheaf.IsContinuous C` is the object property on `Cᵒᵖ ⥤ Type u` of presheaves sending small colimit cocones in `C` to limit cones in `Type u`. Representables are continuous (`CategoryTheory.Presheaf.isContinuousOfSize_yonedaObj`), yielding the fully faithful, dense, cocontinuous functor `CategoryTheory.Presheaf.continuousYoneda C`. For every cocomplete category `E` (`Category.{u} E`) and cocontinuous `F : C ⥤ E`, the left Kan extension `(CategoryTheory.Presheaf.continuousYoneda C).leftKanExtension F` is unconditionally left adjoint to `CategoryTheory.Presheaf.continuousNerve F` (`CategoryTheory.Presheaf.continuousYonedaLeftKanAdjunction`).
3. **Kelly's Theorem 6.23 via orthogonal reflection**: for any `u`-small family `Φ` of colimit cocones in `C` (`CategoryTheory.Presheaf.ColimitCoconeFamily C`), the full subcategory `Φ.ContinuousPresheaf` of `Φ`-continuous presheaves coincides with the orthogonality class of `Φ.localMorphisms` (`CategoryTheory.Presheaf.ColimitCoconeFamily.localMorphisms_isLocal_eq_isContinuous`), so orthogonal reflection establishes reflectivity (`CategoryTheory.Presheaf.ColimitCoconeFamily.isRightAdjoint_inclusion`), cocompleteness (`CategoryTheory.Presheaf.ColimitCoconeFamily.hasColimits`), and the universal `Φ`-cocontinuous extension property (`CategoryTheory.Presheaf.ColimitCoconeFamily.leftKanExtensionAdjunction`). When a `u`-small family generates `CategoryTheory.Presheaf.IsContinuous C`, `CategoryTheory.Presheaf.ContinuousPresheaf C` is reflective, cocomplete, and the free conservative cocompletion of `C`.
4. **Concrete witnesses on `Fin 3`**: the constant `PUnit` presheaf is continuous with respect to `0 ⊔ 1 = 1` in `Fin 3`, whereas the constant `Bool` presheaf fails continuity.

**Main definitions**

- `CategoryTheory.Functor.IsCocontinuousExtension`: predicate expressing that `G : D ⥤ E` preserves small colimits and satisfies `I ⋙ G ≅ F`.
- `CategoryTheory.Limits.IsFreeConservativeCocompletionFor`, `CategoryTheory.Limits.Equivalence.ofCompIso`: free conservative cocompletion predicate and equivalence constructor from mutually inverse functor compositions.
- `CategoryTheory.Presheaf.IsContinuousOfSize`, `CategoryTheory.Presheaf.IsContinuous`, `CategoryTheory.Presheaf.ContinuousPresheaf`, `CategoryTheory.Presheaf.continuousYoneda`, `CategoryTheory.Presheaf.continuousNerve`, `CategoryTheory.Presheaf.continuousYonedaLeftKanHomEquiv`, `CategoryTheory.Presheaf.continuousYonedaLeftKanAdjunction`: continuous presheaves, continuous Yoneda embedding, and continuous restricted Yoneda nerve.
- `CategoryTheory.Presheaf.ColimitCoconeFamily`, `CategoryTheory.Presheaf.ColimitCoconeFamily.IsContinuous`, `CategoryTheory.Presheaf.ColimitCoconeFamily.ContinuousPresheaf`, `CategoryTheory.Presheaf.ColimitCoconeFamily.comparisonMorphism`, `CategoryTheory.Presheaf.ColimitCoconeFamily.localMorphisms`, `CategoryTheory.Presheaf.ColimitCoconeFamily.yoneda`, `CategoryTheory.Presheaf.ColimitCoconeFamily.nerve`: `u`-small colimit cocone families, associated comparison morphisms, and restricted Yoneda embeddings and nerves.

**Main results**

- `CategoryTheory.Limits.Equivalence.ofFreeConservativeCocompletion`: essential uniqueness of free conservative cocompletions up to canonical equivalence under `C`.
- `CategoryTheory.Presheaf.isContinuousOfSize_yonedaObj`, `CategoryTheory.Presheaf.isContinuousOfSize_uliftYonedaObj`, `CategoryTheory.Presheaf.continuousYonedaLeftKanAdjunction`, `CategoryTheory.Presheaf.isFreeConservativeCocompletionFor_continuousYoneda`: continuity of representables, unconditional left Kan extension adjunction, and free conservative cocompletion under cocompleteness.
- `CategoryTheory.Presheaf.ColimitCoconeFamily.localMorphisms_isLocal_iff`, `CategoryTheory.Presheaf.ColimitCoconeFamily.localMorphisms_isLocal_eq_isContinuous`, `CategoryTheory.Presheaf.ColimitCoconeFamily.isRightAdjoint_inclusion`, `CategoryTheory.Presheaf.ColimitCoconeFamily.hasColimits`, `CategoryTheory.Presheaf.ColimitCoconeFamily.preservesColimit_yoneda`, `CategoryTheory.Presheaf.ColimitCoconeFamily.leftKanExtensionAdjunction`, `CategoryTheory.Presheaf.ColimitCoconeFamily.isFreeConservativeCocompletionFor_of_eq_isContinuous` (Kelly's Theorem 6.23 via orthogonal reflection).
- `CategoryTheory.Presheaf.isContinuous_const_punit_finThreeMax`, `CategoryTheory.Presheaf.not_isContinuous_const_bool_finThreeMax`: positive and negative continuity witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Kelly's theorem identifying the orthogonal reflection of presheaves at the colimit comparison morphisms as the free cocompletion preserving the given colimit cocones. (7 declarations; Kelly 1982)
- *theorem, close match* — Restricted-Yoneda nerve characterization of colimit-preserving extensions out of free conservative cocompletions. (2 declarations; Velebil & Kurz 2011)

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Velebil & Kurz 2011](https://openalex.org/W3148654663), *Equational presentations of functors and monads*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Filtered Comparison Isomorphisms, Duality, and Canonical Evaluation

`PaperLib.CategoryTheory.Limits.Filtered.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/Filtered/Comparison.lean) · 57 public theorems · 7 definitions · 784 lines

Let `J` be a filtered category, possibly empty, and let `F : J ⥤ C` send every morphism of `J` to an isomorphism in `C`. Any two objects `i j : J` map to a common object `k` via a cospan `u : i ⟶ k` and `v : j ⟶ k`, and the composite `F.map u ≫ inv (F.map v)` is independent of the choice of `k`, `u`, and `v`. This yields canonical comparison isomorphisms `PaperLib.CategoryTheory.Functor.filteredComparison F i j : F.obj i ≅ F.obj j` dual to `TauCeti`'s `CategoryTheory.Functor.cofilteredComparison`.

**Main definitions**

- `PaperLib.CategoryTheory.Functor.filteredComparison`: canonical comparison isomorphism `F.obj i ≅ F.obj j` for a morphism-inverting functor out of a filtered-or-empty category.
- `PaperLib.CategoryTheory.Functor.colimitEvalIso`, `PaperLib.CategoryTheory.Functor.limitEvalIso`: canonical colimit and limit evaluation isomorphisms for morphism-inverting diagrams over filtered and cofiltered categories.
- `PaperLib.CategoryTheory.natShiftIntFunctor`, `PaperLib.CategoryTheory.parallelPairSignFunctor`, `PaperLib.CategoryTheory.parallelPairSignCocone`, `PaperLib.CategoryTheory.isColimitParallelPairSignCocone`: concrete nontrivial functor examples and a non-filtered, non-cofiltered sharpness counterexample on `WalkingParallelPair ⥤ Type`.

**Main results**

- `PaperLib.CategoryTheory.Functor.filteredComparison_hom_eq`, `PaperLib.CategoryTheory.Functor.filteredComparison_hom_eq_map`, `PaperLib.CategoryTheory.Functor.filteredComparison_inv_eq_map`, `PaperLib.CategoryTheory.Functor.cofilteredComparison_inv_eq_map`: cospan-independence and agreement with `F.map` on morphisms.
- `PaperLib.CategoryTheory.Functor.filteredComparison_refl`, `PaperLib.CategoryTheory.Functor.filteredComparison_trans`, `PaperLib.CategoryTheory.Functor.filteredComparison_symm`, `PaperLib.CategoryTheory.Functor.filteredComparison_comp`, `PaperLib.CategoryTheory.Functor.filteredComparison_hom_comp_app`: groupoid cocycle laws, functoriality, and compatibility with natural transformations along functors between filtered-or-empty categories.
- `PaperLib.CategoryTheory.Functor.isIso_op_map`, `PaperLib.CategoryTheory.Functor.op_filteredComparison_unop`, `PaperLib.CategoryTheory.Functor.op_cofilteredComparison_unop`: opposite-category duality between `filteredComparison` and `cofilteredComparison`.
- `PaperLib.CategoryTheory.Functor.isEventuallyConstantFrom_of_isIso`, `PaperLib.CategoryTheory.IsFiltered.isEventuallyConstant_of_isIso`, `PaperLib.CategoryTheory.Functor.isEventuallyConstantTo_of_isIso`, `PaperLib.CategoryTheory.IsCofiltered.isEventuallyConstant_of_isIso`: bridges to eventually constant functors.
- `PaperLib.CategoryTheory.Functor.hasColimit_of_isFiltered_of_isIso`, `PaperLib.CategoryTheory.Functor.isIso_ι_app_of_isColimit`, `PaperLib.CategoryTheory.Functor.colimitEvalIso_trans_symm`, `PaperLib.CategoryTheory.Functor.hasLimit_of_isCofiltered_of_isIso`, `PaperLib.CategoryTheory.Functor.isIso_π_app_of_isLimit`, `PaperLib.CategoryTheory.Functor.symm_trans_limitEvalIso`: existence of colimits and limits, invertibility of cone/cocone legs, and factorization of comparison isomorphisms.
- `PaperLib.CategoryTheory.natShiftIntFunctor_filteredComparison_hom_apply`, `PaperLib.CategoryTheory.exists_ne_parallelPairSignFunctor_span`, `PaperLib.CategoryTheory.not_isIso_parallelPairSignFunctor_ι_app_one`: explicit nontrivial evaluations and non-cofiltered/non-filtered sharpness obstructions.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


### Filtering Inductive Limits and Relative Colimit Functors

`PaperLib.CategoryTheory.Limits.Filtered.RelativeColimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/Filtered/RelativeColimit.lean) · 56 public theorems · 17 definitions · 832 lines

Given a category `C` and a contravariant functor `F : Cᵒᵖ ⥤ E`, forming colimits of `F` over the slice categories `Over X` (`C / X`) converts contravariant pullback along `F` into a covariant relative colimit functor `PaperLib.CategoryTheory.Limits.relColimitFunctor F : C ⥤ E`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.Limits.AdmitsFilteringInductiveLimits`: predicate asserting that a category `E` admits colimits of all contravariant diagrams indexed by small, thin, cofiltered categories at universe level `w`.
- `PaperLib.CategoryTheory.Limits.overDiagram`, `PaperLib.CategoryTheory.Limits.relColimitObj`, `PaperLib.CategoryTheory.Limits.relColimitIota`, `PaperLib.CategoryTheory.Limits.relColimitCocone`, `PaperLib.CategoryTheory.Limits.relColimitDesc`, `PaperLib.CategoryTheory.Limits.relColimitHomEquiv`, `PaperLib.CategoryTheory.Limits.relColimitMap`, `PaperLib.CategoryTheory.Limits.relColimitFunctor`: slice diagram, objectwise relative colimits, universal descent, covariant transition morphisms, and the relative colimit functor.
- `PaperLib.CategoryTheory.Limits.relColimitObjMap`, `PaperLib.CategoryTheory.Limits.relColimitObjIso`, `PaperLib.CategoryTheory.Limits.relColimitNatTrans`, `PaperLib.CategoryTheory.Limits.relColimitWhiskerFunctor`: functoriality with respect to natural transformations of presheaves `Cᵒᵖ ⥤ E`.
- `PaperLib.CategoryTheory.Limits.relColimitInvLeg`, `PaperLib.CategoryTheory.Limits.relColimitInv`, `PaperLib.CategoryTheory.Limits.relColimitIso`: explicit roof-mediated inverses and isomorphisms over well-cofiltered categories.
- `PaperLib.CategoryTheory.Limits.relColimitComparison`: canonical cofiltered comparison isomorphisms between relative colimits.

**Main results**

- `PaperLib.CategoryTheory.Limits.admitsFilteringInductiveLimits_of_hasColimitsOfSize`, `PaperLib.CategoryTheory.Limits.admitsFilteringInductiveLimits_type`, `PaperLib.CategoryTheory.Limits.not_admitsFilteringInductiveLimits_nat`, `PaperLib.CategoryTheory.Limits.hasColimit_overDiagram`: existence, negative `[Nontrivial]` witness on `ℕ`, and existence of slice colimits over small well-cofiltered categories.
- `PaperLib.CategoryTheory.Limits.relColimitIota_naturality`, `PaperLib.CategoryTheory.Limits.relColimitIota_desc`, `PaperLib.CategoryTheory.Limits.relColimitObj_hom_ext`, `PaperLib.CategoryTheory.Limits.relColimitIota_map`, `PaperLib.CategoryTheory.Limits.relColimitMap_id`, `PaperLib.CategoryTheory.Limits.relColimitMap_comp`: cocone relations, extensionality, and functoriality laws for `relColimitFunctor`.
- `PaperLib.CategoryTheory.Limits.relColimitObjMap_relColimitMap`, `PaperLib.CategoryTheory.Limits.relColimitNatTrans_id`, `PaperLib.CategoryTheory.Limits.relColimitNatTrans_comp`: naturality of induced presheaf morphisms and whisker functor laws.
- `PaperLib.CategoryTheory.Limits.relColimitRoofHom_eq`, `PaperLib.CategoryTheory.Limits.relColimitInvLeg_eq_of_roof`, `PaperLib.CategoryTheory.Limits.relColimitMap_relColimitInv`, `PaperLib.CategoryTheory.Limits.relColimitInv_relColimitMap`, `PaperLib.CategoryTheory.Limits.isIso_relColimitMap`, `PaperLib.CategoryTheory.Limits.instIsIsoRelColimitMap`, `PaperLib.CategoryTheory.Limits.instIsIsoRelColimitFunctorMap`, `PaperLib.CategoryTheory.Limits.inv_relColimitMap`: invertibility of transition morphisms over well-cofiltered categories.
- `PaperLib.CategoryTheory.Limits.relColimitComparison_hom_eq_of_roof`, `PaperLib.CategoryTheory.Limits.relColimitComparison_eq_relColimitIso`, `PaperLib.CategoryTheory.Limits.relColimitComparison_trans`, `PaperLib.CategoryTheory.Limits.relColimitComparison_hom_naturality`: cocycle and naturality laws for relative colimit cofiltered comparisons.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Well-Cofiltered and Well-Filtered Categories

`PaperLib.CategoryTheory.Limits.Filtered.WellCofiltered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/Filtered/WellCofiltered.lean) · 95 public theorems · 10 definitions · 920 lines

This module develops relatively thin and relatively cothin categories, the common roof and common span properties, and well-cofiltered and well-filtered categories directly on Mathlib's `Category`, `Quiver.IsThin`, `IsGroupoid`, `Over`, `Under`, `IsCofiltered`, and `IsFiltered` infrastructure:

1. **Thin cofiltered and filtered criteria and slice nonemptiness**: In a thin category (`Quiver.IsThin`), parallel morphisms automatically equalize and coequalize, reducing `IsCofilteredOrEmpty`, `IsCofiltered`, `IsFilteredOrEmpty`, and `IsFiltered` to binary cone and cocone object existence (`PaperLib.CategoryTheory.isCofilteredOrEmpty_of_isThin_of_cone_objs`, `PaperLib.CategoryTheory.isCofiltered_of_isThin_of_cone_objs`, `PaperLib.CategoryTheory.isFilteredOrEmpty_of_isThin_of_cocone_objs`, `PaperLib.CategoryTheory.isFiltered_of_isThin_of_cocone_objs`), together with canonical identity witnesses `PaperLib.CategoryTheory.nonempty_over` and `PaperLib.CategoryTheory.nonempty_under`.
2. **Relatively thin and relatively cothin categories**: `PaperLib.CategoryTheory.IsRelativelyThin` (every slice `Over X` is thin, equivalently every morphism is right-cancellative / a monomorphism) and its dual `PaperLib.CategoryTheory.IsRelativelyCothin` (every coslice `Under X` is thin, equivalently every morphism is left-cancellative / an epimorphism), their permanence under thin categories, groupoids, discrete categories, faithful functors, categorical equivalences, slice/coslice passage, and opposite categories.
3. **Common roofs, common spans, and well-(co)filtered categories**: `PaperLib.CategoryTheory.HasCommonRoof`, `PaperLib.CategoryTheory.HasCommonSpan`, `PaperLib.CategoryTheory.IsWellCofiltered`, and `PaperLib.CategoryTheory.IsWellFiltered`, together with their (co)filtered, pullback/pushout, and groupoid sufficient conditions, common-roof and common-span characterizations, invariance under equivalence, inheritance by `Over X` and `Under X`, and opposite-category duality.
4. **Concrete nontrivial models and separation witnesses**: The preorder `ℕ` (both well-cofiltered and well-filtered), `PaperLib.CategoryTheory.ParallelArrowCat` (nontrivial category failing both relative thinness and relative cothinness), `PaperLib.CategoryTheory.CospanPoset` and its opposite (relatively thin / cothin posets failing common roofs / common spans), and `PaperLib.CategoryTheory.TwoObjZModTwoGroupoid` (a nontrivial connected groupoid with $\mathbb{Z}/2\mathbb{Z}$ hom-sets that is both well-cofiltered and well-filtered yet not thin).

**Main declarations**

- `PaperLib.CategoryTheory.isCofilteredOrEmpty_of_isThin_of_cone_objs`, `PaperLib.CategoryTheory.isCofiltered_of_isThin_of_cone_objs`, `PaperLib.CategoryTheory.isFilteredOrEmpty_of_isThin_of_cocone_objs`, `PaperLib.CategoryTheory.isFiltered_of_isThin_of_cocone_objs`, `PaperLib.CategoryTheory.nonempty_over`, `PaperLib.CategoryTheory.nonempty_under`: thin cofiltered/filtered criteria and slice/coslice nonemptiness witnesses.
- `PaperLib.CategoryTheory.IsRelativelyThin`, `PaperLib.CategoryTheory.IsRelativelyCothin`, `PaperLib.CategoryTheory.isRelativelyThin_iff_cancel_right`, `PaperLib.CategoryTheory.isRelativelyThin_iff_mono`, `PaperLib.CategoryTheory.isRelativelyCothin_iff_cancel_left`, `PaperLib.CategoryTheory.isRelativelyCothin_iff_epi`, `PaperLib.CategoryTheory.isRelativelyThin_op_iff`, `PaperLib.CategoryTheory.isRelativelyCothin_op_iff`: relative thinness and cothinness, cancellation/monomorphism/epimorphism characterizations, permanence properties, and opposite duality.
- `PaperLib.CategoryTheory.HasCommonRoof`, `PaperLib.CategoryTheory.HasCommonSpan`, `PaperLib.CategoryTheory.hasCommonRoof_of_isCofilteredOrEmpty`, `PaperLib.CategoryTheory.hasCommonRoof_of_hasPullbacks`, `PaperLib.CategoryTheory.hasCommonSpan_of_isFilteredOrEmpty`, `PaperLib.CategoryTheory.hasCommonSpan_of_hasPushouts`, `PaperLib.CategoryTheory.hasCommonRoof_op_iff`, `PaperLib.CategoryTheory.hasCommonSpan_op_iff`: common roof and common span properties, sufficient conditions, equivalence invariance, and opposite duality.
- `PaperLib.CategoryTheory.IsWellCofiltered`, `PaperLib.CategoryTheory.IsWellFiltered`, `PaperLib.CategoryTheory.isWellCofiltered_iff_hasCommonRoof`, `PaperLib.CategoryTheory.isWellCofiltered_iff_cancel_right_and_hasCommonRoof`, `PaperLib.CategoryTheory.isWellFiltered_iff_hasCommonSpan`, `PaperLib.CategoryTheory.isWellFiltered_iff_cancel_left_and_hasCommonSpan`, `PaperLib.CategoryTheory.instIsWellCofilteredOver`, `PaperLib.CategoryTheory.instIsWellFilteredUnder`, `PaperLib.CategoryTheory.instIsWellFilteredOp`, `PaperLib.CategoryTheory.instIsWellCofilteredOp`, `PaperLib.CategoryTheory.isWellFiltered_op_iff_isWellCofiltered`, `PaperLib.CategoryTheory.isWellCofiltered_op_iff_isWellFiltered`: well-cofiltered and well-filtered typeclasses, characterizations, slice/coslice closure, and opposite duality.
- `PaperLib.CategoryTheory.instIsWellCofilteredNat`, `PaperLib.CategoryTheory.instIsWellFilteredNat`, `PaperLib.CategoryTheory.ParallelArrowCat`, `PaperLib.CategoryTheory.CospanPoset`, `PaperLib.CategoryTheory.TwoObjZModTwoGroupoid`: `[Nontrivial]` models and separation witnesses.

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Free Product Completion (`FormalProduct`)

`PaperLib.CategoryTheory.Limits.FormalProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/FormalProduct.lean) · 37 public theorems · 48 definitions · 1,202 lines

This module constructs the free `w`-small product completion `FormalProduct.{w} C` of an arbitrary category `C` and establishes its universal property, opposite duality with `FormalCoproduct`, codensity, coconnected objects, presheaf embedding, connected-limit creation and completeness criterion, and functoriality. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.CategoryTheory.Limits.FormalProduct`, `PaperLib.CategoryTheory.Limits.FormalProduct.Hom`, `PaperLib.CategoryTheory.Limits.FormalProduct.category`, `PaperLib.CategoryTheory.Limits.FormalProduct.hom_ext`, `PaperLib.CategoryTheory.Limits.FormalProduct.isoOfComponents`: the category of `w`-small formal products of objects of `C`, where morphisms `(A_i)_{i ∈ I} ⟶ (B_j)_{j ∈ J}` consist of a reindexing `f : J → I` and component morphisms `φ j : A_{f j} ⟶ B_j`.
- `PaperLib.CategoryTheory.Limits.FormalProduct.opEquivalence`, `PaperLib.CategoryTheory.Limits.FormalProduct.unopEquivalence`: canonical duality equivalences `(FormalProduct.{w} C)ᵒᵖ ≌ FormalCoproduct.{w} Cᵒᵖ` and `FormalProduct.{w} C ≌ (FormalCoproduct.{w} Cᵒᵖ)ᵒᵖ`.
- `PaperLib.CategoryTheory.Limits.FormalProduct.fan`, `PaperLib.CategoryTheory.Limits.FormalProduct.isLimitFan`, `PaperLib.CategoryTheory.Limits.FormalProduct.instHasProducts`, `PaperLib.CategoryTheory.Limits.FormalProduct.productIsoSelf`: explicit `w`-small products in `FormalProduct.{w} C` and decomposition of every formal product as a product of singletons.
- `PaperLib.CategoryTheory.Limits.FormalProduct.incl`, `PaperLib.CategoryTheory.Limits.FormalProduct.fullyFaithfulIncl`, `PaperLib.CategoryTheory.Limits.FormalProduct.isPointwiseRightKanExtensionIdIncl`, `PaperLib.CategoryTheory.Limits.FormalProduct.instIsRightKanExtensionIdIncl`: the full embedding `C ⥤ FormalProduct.{w} C` and its codensity (`𝟭 (FormalProduct.{w} C)` is the pointwise right Kan extension of `incl C` along itself).
- `PaperLib.CategoryTheory.Limits.FormalProduct.IsCoconnected`, `PaperLib.CategoryTheory.Limits.FormalProduct.isCoconnected_iff_essImage_incl`: characterization of coconnected objects of `FormalProduct.{w} C` as precisely the essential image of `incl C`.
- `PaperLib.CategoryTheory.Limits.FormalProduct.isLeftAdjoint_incl_iff_hasProducts`: `incl C` admits a right adjoint if and only if `C` has all `w`-small products.
- `PaperLib.CategoryTheory.Limits.FormalProduct.coyonedaOp`, `PaperLib.CategoryTheory.Limits.FormalProduct.fullyFaithfulCoyonedaOp`, `PaperLib.CategoryTheory.Limits.FormalProduct.essImage_coyonedaOp_iff`: full embedding `FormalProduct.{v} C ⥤ (C ⥤ Type v)ᵒᵖ` whose essential image consists of `v`-small products of corepresentable functors.
- `PaperLib.CategoryTheory.Limits.FormalProduct.extend`, `PaperLib.CategoryTheory.Limits.FormalProduct.productPreservingEquivalence`: universal equivalence `(C ⥤ D) ≌ (ProductPreserving.{w} C D).FullSubcategory` via pointwise right Kan extension and restriction along `incl C` whenever `D` has `w`-small products.
- `PaperLib.CategoryTheory.Limits.FormalProduct.instCreatesLimitsOfShapeInclOfIsConnected`, `PaperLib.CategoryTheory.Limits.FormalProduct.hasLimitsOfSize_iff_hasConnectedLimits`: creation of connected limits by `incl C` and completeness characterization of `FormalProduct.{w} C`.
- `PaperLib.CategoryTheory.Limits.FormalProduct.map`, `PaperLib.CategoryTheory.Limits.FormalProduct.incl_comp_map`, `PaperLib.CategoryTheory.Limits.FormalProduct.instIsRightKanExtensionMap`, `PaperLib.CategoryTheory.Limits.FormalProduct.mapUniqueUpToIso`: strict extension `FormalProduct.map U` of a functor `U : C ⥤ D`, identification with the right Kan extension of `U ⋙ incl D` along `incl C`, and uniqueness up to natural isomorphism.

**Literature-linked results**

- *theorem, close match* — Characterization of coconnected objects, left adjoints to the canonical inclusion, and completeness of FormalProduct C via connected limits in C. (3 declarations; Hu & Tholen 1995; Adámek & Rosický 1994)

**Sources**: [Hu & Tholen 1995](https://doi.org/10.1016/0022-4049(94)00153-7), *Limits in free coproduct completions*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Bipartite Graph Flag and Incidence-Subdivision Categories

`PaperLib.CategoryTheory.Limits.GraphIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/GraphIncidence.lean) · 61 public theorems · 30 definitions · 756 lines

Given a vertex type `V`, an edge type `E`, and a flag (half-edge / dart) type `F` equipped with vertex endpoint map `src : F → V` and edge endpoint map `tgt : F → E`, this module develops two canonical small indexing categories and their categorical equivalence:

- `CategoryTheory.BipartiteFlagCat src tgt` ($J(G)$): objects are vertices `vertex v` and edges `edge e`, with identity endomorphisms, flags `f : F` with `src f = v` and `tgt f = e` as morphisms `vertex v ⟶ edge e`, and no morphisms from edges to vertices.
- `CategoryTheory.IncidenceWalkCat src tgt` ($I(G)$): objects are vertices `vertex v` and half-edges `halfEdge f`, with `halfEdge f₁ ⟶ halfEdge f₂` given by `ULift (PLift (tgt f₁ = tgt f₂))` and `vertex v ⟶ halfEdge f'` given by `{f : F // src f = v ∧ tgt f = tgt f'}`.
- `CategoryTheory.incidenceWalkToBipartiteFlag`: the canonical projection functor $I(G) \to J(G)$, unconditionally full and faithful, and an equivalence if and only if `tgt` is surjective (`CategoryTheory.incidenceWalkEquivBipartiteFlag`).
- Limit comparison along $I(G) \simeq J(G)$ (`CategoryTheory.hasLimit_incidenceWalk_iff`, `CategoryTheory.limitIncidenceWalkIso`) and explicit `Type`-valued limit sections (`CategoryTheory.bipartiteFlagLimitEquiv`).
- Specialization to simple graphs `G : SimpleGraph V` (`SimpleGraph.bipartiteFlagCat`, `SimpleGraph.incidenceWalkCat`, `SimpleGraph.incidenceWalkEquivBipartiteFlag`), positive witnesses on `⊤ : SimpleGraph (Fin 3)`, and sharpness witnesses for non-surjective `tgt`.

**Main declarations**

- `CategoryTheory.BipartiteFlagObj`, `CategoryTheory.BipartiteFlagCat`, `CategoryTheory.BipartiteFlagCat.flagHom`
- `CategoryTheory.IncidenceWalkObj`, `CategoryTheory.IncidenceWalkCat`, `CategoryTheory.IncidenceWalkCat.flagHom`, `CategoryTheory.IncidenceWalkCat.halfEdgeIso`
- `CategoryTheory.incidenceWalkToBipartiteFlag`, `CategoryTheory.incidenceWalkToBipartiteFlag_full`, `CategoryTheory.incidenceWalkToBipartiteFlag_faithful`, `CategoryTheory.incidenceWalkToBipartiteFlag_essSurj`, `CategoryTheory.incidenceWalkToBipartiteFlag_isEquivalence`, `CategoryTheory.incidenceWalkEquivBipartiteFlag`, `CategoryTheory.not_essSurj_of_not_surjective`, `CategoryTheory.essSurj_incidenceWalkToBipartiteFlag_iff`
- `CategoryTheory.hasLimit_incidenceWalk_iff`, `CategoryTheory.limitIncidenceWalkIso`, `CategoryTheory.bipartiteFlagSectionsEquiv`, `CategoryTheory.bipartiteFlagLimitEquiv`
- `SimpleGraph.dartEdge`, `SimpleGraph.bipartiteFlagCat`, `SimpleGraph.incidenceWalkCat`, `SimpleGraph.incidenceWalkEquivBipartiteFlag`, `SimpleGraph.triangleBipartiteFlagEquiv`, `SimpleGraph.triangleOppositeDartsIso`, `CategoryTheory.not_essSurj_emptyFlags`, `CategoryTheory.not_essSurj_constEdge_finTwo`

**Literature-linked results**

- *theorem, close match* — Equivalence invariance of limits along the projection from half-edge incidence walk categories to bipartite flag categories when every edge admits a half-edge. (5 declarations; Mac Lane 1971)

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*


### Iso-Comma Categories, Groupoid Total Arrows, and Limit Closure

`PaperLib.CategoryTheory.Limits.IsoComma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/IsoComma.lean) · 57 public theorems · 14 definitions · 892 lines

For functors `L : A ⥤ T` and `R : B ⥤ T` with common target `T`, this module develops four closely related aspects of comma and iso-comma categories on top of `TauCeti.CategoryTheory.Comma.Groupoid`, `Mathlib.CategoryTheory.MorphismProperty.Comma`, and `Mathlib.CategoryTheory.Limits.MorphismProperty` under standard Lean axioms:

1. **Componentwise isomorphisms and right-groupoid total arrows in `Comma L R`**: a morphism in `Comma L R` is an isomorphism if and only if both of its left and right projections are isomorphisms (`PaperLib.CategoryTheory.Comma.isIso_iff_isIso_left_and_isIso_right`, `PaperLib.CategoryTheory.Comma.jointlyReflectIsomorphisms_fst_snd`). Dually to `TauCeti`'s `Comma.totalEquiv` (in `TauCeti.CategoryTheory.Comma.Groupoid`, which assumes `[IsGroupoid A]`), when `[IsGroupoid B]` with `A` and `T` arbitrary categories, an arrow of `Comma L R` into a prescribed target `Y` is uniquely determined by component arrows `α` in `A` into `Y.left` and `β` in `B` into `Y.right`, forcing the source structure morphism `L.map α ≫ Y.hom ≫ R.map (inv β)` (`PaperLib.CategoryTheory.Comma.totalEquivRight`).
2. **The iso-comma category `IsoComma L R`** (weak 2-fiber product of `L` and `R`): defined as the full subcategory `(MorphismProperty.isomorphisms T).Comma L R ⊤ ⊤` of `Comma L R` spanned by objects whose structural morphism `L.obj a ⟶ R.obj b` is an isomorphism in `T`, equipped with projections `PaperLib.CategoryTheory.IsoComma.fst`, `PaperLib.CategoryTheory.IsoComma.snd`, forgetful inclusion `PaperLib.CategoryTheory.IsoComma.forget`, objectwise isomorphism `PaperLib.CategoryTheory.IsoComma.homIso`, constructors `PaperLib.CategoryTheory.IsoComma.mk`, `PaperLib.CategoryTheory.IsoComma.homMk`, `PaperLib.CategoryTheory.IsoComma.isoMk`, and the canonical natural isomorphism `PaperLib.CategoryTheory.IsoComma.natIso : IsoComma.fst L R ⋙ L ≅ IsoComma.snd L R ⋙ R`.
3. **Groupoid inheritance, symmetry, and target-groupoid comparison**: `IsoComma L R` inherits componentwise isomorphism detection and groupoid structure from `A` and `B` without requiring `T` to be a groupoid (`PaperLib.CategoryTheory.IsoComma.isGroupoid`), admits the involutive symmetry equivalence `PaperLib.CategoryTheory.IsoComma.flipEquivalence : IsoComma L R ≌ IsoComma R L` inverting structural isomorphisms, and satisfies `PaperLib.CategoryTheory.IsoComma.forgetEquivalenceOfIsGroupoid : IsoComma L R ≌ Comma L R` when `[IsGroupoid T]`. On the non-groupoid preorder category `Fin 2` (`0 ≤ 1`), `IsoComma (𝟭 (Fin 2)) (𝟭 (Fin 2))` is nontrivial while the arrow `(0, 1, 0 ≤ 1)` in `Comma (𝟭 (Fin 2)) (𝟭 (Fin 2))` lies outside the essential image of `IsoComma.forget`.
4. **Preservation and creation of limits and colimits**: dualizing Mathlib's colimit preservation for `Comma.fst` and `Comma.snd`, we establish `PaperLib.CategoryTheory.Comma.preservesLimitsOfShape_fst` and `PaperLib.CategoryTheory.Comma.preservesLimitsOfShape_snd`, prove limit and colimit closure of `(MorphismProperty.isomorphisms T).commaObj L R` when both `L` and `R` preserve `(co)limits` of shape `J`, and deduce `HasLimitsOfShape J (IsoComma L R)`, `CreatesLimitsOfShape J (IsoComma.forget L R)`, `HasColimitsOfShape J (IsoComma L R)`, and `CreatesColimitsOfShape J (IsoComma.forget L R)`.

**Main definitions**

- `PaperLib.CategoryTheory.Comma.totalEquivRight`: equivalence between `Quiver.Total (Comma L R)` and target triples `(Y, α, β)` with `α.right = Y.left` and `β.right = Y.right` when `[IsGroupoid B]`.
- `PaperLib.CategoryTheory.IsoComma`, `PaperLib.CategoryTheory.IsoComma.fst`, `PaperLib.CategoryTheory.IsoComma.snd`, `PaperLib.CategoryTheory.IsoComma.forget`, `PaperLib.CategoryTheory.IsoComma.homIso`, `PaperLib.CategoryTheory.IsoComma.mk`, `PaperLib.CategoryTheory.IsoComma.homMk`, `PaperLib.CategoryTheory.IsoComma.isoMk`, `PaperLib.CategoryTheory.IsoComma.natIso`: the iso-comma category and its structural API.
- `PaperLib.CategoryTheory.IsoComma.flipFunctor`, `PaperLib.CategoryTheory.IsoComma.flipEquivalence`, `PaperLib.CategoryTheory.IsoComma.fromCommaOfIsGroupoid`, `PaperLib.CategoryTheory.IsoComma.forgetEquivalenceOfIsGroupoid`: symmetry equivalence `IsoComma L R ≌ IsoComma R L` and target-groupoid equivalence `IsoComma L R ≌ Comma L R`.

**Main results**

- `PaperLib.CategoryTheory.Comma.isIso_iff_isIso_left_and_isIso_right`, `PaperLib.CategoryTheory.Comma.jointlyReflectIsomorphisms_fst_snd`: componentwise isomorphism characterization and joint isomorphism reflection in `Comma L R`.
- `PaperLib.CategoryTheory.IsoComma.isIso_iff_isIso_left_and_isIso_right`, `PaperLib.CategoryTheory.IsoComma.isGroupoid`, `PaperLib.CategoryTheory.IsoComma.isEquivalence_forget_of_isGroupoid`, `PaperLib.CategoryTheory.IsoComma.not_isEquivalence_forget_fin_two`: groupoid inheritance, groupoid-target equivalence, and non-groupoid witnesses on `Fin 2`.
- `PaperLib.CategoryTheory.Comma.preservesLimitsOfShape_fst`, `PaperLib.CategoryTheory.Comma.preservesLimitsOfShape_snd`, `PaperLib.CategoryTheory.Comma.isClosedUnderLimitsOfShape_isomorphisms_commaObj`, `PaperLib.CategoryTheory.Comma.isClosedUnderColimitsOfShape_isomorphisms_commaObj`, `PaperLib.CategoryTheory.IsoComma.hasLimitsOfShape`, `PaperLib.CategoryTheory.IsoComma.createsLimitsOfShapeForget`, `PaperLib.CategoryTheory.IsoComma.hasColimitsOfShape`, `PaperLib.CategoryTheory.IsoComma.createsColimitsOfShapeForget`: limit and colimit preservation and creation for `Comma` and `IsoComma`.

**Literature-linked results**

- *theorem, close match* — Componentwise isomorphism reflection by comma projections and strictness witness separating IsoComma from Comma. (3 declarations; Mac Lane 1971)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Categorical and Symmetric Monoidal Lax Equalizers

`PaperLib.CategoryTheory.Limits.LaxEqualizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/LaxEqualizer.lean) · 23 public theorems · 17 definitions · 813 lines

This module develops the category of lax equalizers (also known as inserters) $\mathrm{LEq}(F, G)$ of a parallel pair of functors $F, G : \mathcal{C} \to \mathcal{D}$, its symmetric monoidal structure, its creation and lifting of limits and colimits, and its functoriality (including constant-family functors into indexed products).

**Main declarations**

- `CategoryTheory.LaxEqualizer`: the lax equalizer (inserter) category of parallel functors `F G : C ⥤ D`, together with `CategoryTheory.LaxEqualizer.Hom` and `Category` structure.
- `CategoryTheory.LaxEqualizer.forget`: the faithful, isomorphism-reflecting forgetful functor `LaxEqualizer F G ⥤ C`, with `CategoryTheory.LaxEqualizer.isoMk` and `CategoryTheory.LaxEqualizer.isIso_iff_isIso_forget`.
- `CategoryTheory.LaxEqualizer.equivInserter`: canonical equivalence of categories `LaxEqualizer F G ≌ Inserter F G` linking to Mathlib's `CategoryTheory.Inserter`.
- `CategoryTheory.LaxEqualizer.map`: functoriality of lax equalizers with respect to functors `H : C ⥤ C'`, `K : D ⥤ D'` and natural transformations `α : H ⋙ F' ⟶ F ⋙ K`, `β : G ⋙ K ⟶ H ⋙ G'`.
- `CategoryTheory.LaxEqualizer.constPi`: constant-family functor from `LaxEqualizer F G` into the indexed-product lax equalizer, together with its monoidal and braided instances when the ambient categories and functors are monoidal/braided.
- `CategoryTheory.LaxEqualizer.instMonoidalCategory`: monoidal structure on `LaxEqualizer F G` for oplax monoidal `F` and lax monoidal `G`, with `Functor.Monoidal (forget F G)`.
- `CategoryTheory.LaxEqualizer.instBraidedCategory` and `CategoryTheory.LaxEqualizer.instSymmetricCategory`: braided and symmetric monoidal structures on `LaxEqualizer F G` for braided `F` and lax braided `G`, with `Functor.Braided (forget F G)`.
- `CategoryTheory.LaxEqualizer.coneOfPreserves`, `CategoryTheory.LaxEqualizer.isLimitConeOfPreserves`, `CategoryTheory.LaxEqualizer.instCreatesLimitForget`: lifting and creation of limits preserved by `G`.
- `CategoryTheory.LaxEqualizer.coconeOfPreserves`, `CategoryTheory.LaxEqualizer.isColimitCoconeOfPreserves`, `CategoryTheory.LaxEqualizer.instCreatesColimitForget`: lifting and creation of colimits preserved by `F`.
- `CategoryTheory.LaxEqualizer.boolNotObj` and `CategoryTheory.LaxEqualizer.not_full_forget_id_type`: nontrivial positive object witness `(Bool, not)` and negative witness showing `forget (𝟭 (Type 0)) (𝟭 (Type 0))` is not full.

**Literature-linked results**

- *theorem, close match* — Reflection of isomorphisms and creation of limits and colimits by the forgetful functor from an inserter (lax equalizer). (3 declarations; Kelly 1989)
- *theorem, close match* — Induced monoidal and braided monoidal structure on lax equalizers of monoidal/oplax-monoidal functors. (5 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Kelly 1989](https://doi.org/10.1017/s0004972700002781), *Elementary observations on 2-categorical limits*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Lax Surjective Functors and Twisted-Arrow Posetal Lifting

`PaperLib.CategoryTheory.Limits.LaxSurjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/LaxSurjective.lean) · 68 public theorems · 25 definitions · 1,121 lines

This module develops lax surjective functors, the functoriality and lax surjectivity of `CategoryTheory.TwistedArrow`, limit invariance along lax surjective functors for subsingleton- and poset-valued diagrams, the twisted-arrow posetal limit criterion, and lifting natural transformations along functors with posetal fibers, together with walking-arrow separation witnesses.

**Main definitions**

- `PaperLib.CategoryTheory.Functor.IsLaxSurjective`: predicate asserting that every object `d : D` admits a morphism `F.obj c ⟶ d`.
- `PaperLib.CategoryTheory.TwistedArrow.map`, `PaperLib.CategoryTheory.TwistedArrow.idObj`, `PaperLib.CategoryTheory.TwistedArrow.fromIdLeft`, `PaperLib.CategoryTheory.TwistedArrow.fromIdRight`, `PaperLib.CategoryTheory.TwistedArrow.diagFunctor`: functorial action of `F : C ⥤ D` on twisted arrow categories and the diagonal inclusion `Discrete C ⥤ CategoryTheory.TwistedArrow C`.
- `PaperLib.CategoryTheory.Functor.sectionsWhiskerLeft`, `PaperLib.CategoryTheory.Functor.sectionsEquivOfIsLaxSurjectiveSubsingleton`: section restriction along `α : I ⥤ J` and its canonical bijection for subsingleton-valued diagrams.
- `PaperLib.CategoryTheory.IsPosetalCat`, `PaperLib.CategoryTheory.Functor.SectionsCat`, `PaperLib.CategoryTheory.Functor.sectionsWhiskerLeftFunctor`, `PaperLib.CategoryTheory.Functor.sectionsWhiskerLeftFunctorFullyFaithful`, `PaperLib.CategoryTheory.Functor.sectionsCatDiscreteEquiv`: posetal (thin and skeletal) categories, the strict category of sections of a `Cat`-valued diagram, and its restriction functor.
- `PaperLib.CategoryTheory.twistedArrowEvalFunctor`, `PaperLib.CategoryTheory.twistedArrowEvalFunctorFullyFaithful`: evaluation of sections over `CategoryTheory.TwistedArrow C` at identity arrows.
- `PaperLib.CategoryTheory.FunctorFiber`, `PaperLib.CategoryTheory.Functor.HasPosetalFibers`, `PaperLib.CategoryTheory.twistedArrowFiberDiagram`, `PaperLib.CategoryTheory.NatTransFiber`, `PaperLib.CategoryTheory.natTransFiberEvalFunctor`, `PaperLib.CategoryTheory.natTransFiberEvalFunctorFullyFaithful`, `PaperLib.CategoryTheory.natTransFiberEquivSectionsCat`: strict functor and natural-transformation fibers, functors with posetal fibers, and the twisted-arrow fiber diagram.

**Main results**

- `PaperLib.CategoryTheory.Functor.IsLaxSurjective.id`, `PaperLib.CategoryTheory.Functor.IsLaxSurjective.comp`, `PaperLib.CategoryTheory.Functor.IsLaxSurjective.of_essSurj`, `PaperLib.CategoryTheory.Functor.IsLaxSurjective.of_natIso`, `PaperLib.CategoryTheory.Functor.isLaxSurjective_congr`: closure and invariance of lax surjectivity.
- `PaperLib.CategoryTheory.TwistedArrow.isLaxSurjective_map`, `PaperLib.CategoryTheory.TwistedArrow.isLaxSurjective_diagFunctor`: lax surjectivity of `TwistedArrow.map` (for essentially surjective functors) and `TwistedArrow.diagFunctor`.
- `PaperLib.CategoryTheory.Functor.sectionsWhiskerLeft_bijective_of_isLaxSurjective`, `PaperLib.CategoryTheory.Limits.isIso_limit_pre_of_isLaxSurjective_subsingleton`: limit invariance for pointwise subsingleton diagrams along lax surjective functors.
- `PaperLib.CategoryTheory.isPosetalCat_iff_isThin_and_skeletal`, `PaperLib.CategoryTheory.isPosetalCat_of_partialOrder`, `PaperLib.CategoryTheory.IsPosetalCat.pi`, `PaperLib.CategoryTheory.Functor.isPosetalCat_sectionsCat`, `PaperLib.CategoryTheory.Functor.exists_sectionsWhiskerLeftFunctor_obj_eq_iff`, `PaperLib.CategoryTheory.Functor.mem_essImage_sectionsWhiskerLeftFunctor_iff`: posetal limit invariance and essential image criterion along lax surjective functors.
- `PaperLib.CategoryTheory.exists_twistedArrowEvalFunctor_obj_eq_iff`, `PaperLib.CategoryTheory.mem_essImage_twistedArrowEvalFunctor_iff`: twisted-arrow posetal limit criterion on identity arrows.
- `PaperLib.CategoryTheory.isPosetalCat_functorFiber`, `PaperLib.CategoryTheory.isPosetalCat_twistedArrowFiberDiagram_obj`, `PaperLib.CategoryTheory.isPosetalCat_natTransFiber`, `PaperLib.CategoryTheory.exists_natTransFiberEvalFunctor_obj_eq_iff`, `PaperLib.CategoryTheory.mem_essImage_natTransFiberEvalFunctor_iff`: pointwise lifting of natural transformations along functors with posetal fibers.
- `PaperLib.CategoryTheory.exists_not_essSurj_not_isLaxSurjective_twistedArrowMap`, `PaperLib.CategoryTheory.exists_isLaxSurjective_not_essSurj`, `PaperLib.CategoryTheory.exists_not_isLaxSurjective_not_bijective_sectionsWhiskerLeft`, `PaperLib.CategoryTheory.exists_not_isLaxSurjective_not_full_sectionsWhiskerLeftFunctor`: walking-arrow separation witnesses.

**Literature-linked results**

- *theorem, close match* — Section-restriction invariance and limit comparison along lax-surjective functors and twisted arrow diagrams over posetal fibers. (6 declarations; Lurie 2009)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; Riehl 2017, *Category theory in context*


### Ehresmann Projective Sketches and Model Categories

`PaperLib.CategoryTheory.Limits.ProjectiveSketch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ProjectiveSketch.lean) · 16 public theorems · 17 definitions · 480 lines

This module formalizes Ehresmann's projective sketches $\mathcal{S} = (\mathcal{E}, I, J, D, c)$ (`PaperLib.CategoryTheory.Limits.ProjectiveSketch`), the model object property (`PaperLib.CategoryTheory.Limits.ProjectiveSketch.IsModel`), the full subcategory of models $\mathbf{Mod}(\mathcal{S}, \mathcal{C})$ (`PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model`) realized as `CategoryTheory.ObjectProperty.FullSubcategory`, functorial preservation, equivalence invariance, and limit-reflection of models under postcomposition (`PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.postcompose`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.postcomposeEquiv`), the cone-free sketch equivalence (`PaperLib.CategoryTheory.Limits.ProjectiveSketch.emptyModelEquiv`), and a concrete binary-product sketch with positive and negative `[Nontrivial]` model constructions (`PaperLib.CategoryTheory.Limits.ProjectiveSketch.binaryProductSketch`).

**Main definitions**

- `PaperLib.CategoryTheory.Limits.ProjectiveSketch`: Ehresmann projective sketch with an underlying category `E` and an indexed family of distinguished cones.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.IsModel`: limit-preserving `CategoryTheory.ObjectProperty` on `S.E ⥤ C`.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.instIsClosedUnderIsomorphismsIsModel`: isomorphism closure of `ProjectiveSketch.IsModel`.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model`: full subcategory `(S.IsModel (C := C)).FullSubcategory` of sketch models in `C`.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.isLimitOfIndex`: chosen `IsLimit` witness for the image of the `i`-th distinguished cone under a model `M : S.Model C`.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.postcompose`: functor `S.Model C ⥤ S.Model D` induced by a limit-preserving functor `G : C ⥤ D`, together with unitor (`postcomposeIdIso`), associator (`postcomposeCompIso`), and natural-isomorphism (`postcomposeIsoOfNatIso`) compatibility isomorphisms.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.postcomposeEquiv`: equivalence `S.Model C ≌ S.Model D` induced by an equivalence `e : C ≌ D`.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.empty`: cone-free projective sketch on `E` together with `emptyModelInverse` and `emptyModelEquiv : (empty E).Model C ≌ (E ⥤ C)`.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.binaryProductSketch`: concrete binary-product sketch over `WidePushoutShape Bool` with `binaryProductCone`, `binaryProductFunctor`, and `binaryProductModel`.

**Main results**

- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.isModel_iff`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.IsModel.nonempty_isLimit`: characterization of `ProjectiveSketch.IsModel` and limit-cone witness extraction.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.isModel_of_isEmpty`: every functor is a model whenever the cone index type `S.ι` is empty.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.isModel_congr`: invariance of `ProjectiveSketch.IsModel` under natural isomorphism.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.IsModel.comp_of_preservesLimit`: preservation of models under postcomposition with limit-preserving functors.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.IsModel.of_comp_of_reflectsLimit`: reflection of models under postcomposition with limit-reflecting functors.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.postcompose_obj_obj`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.postcompose_map_hom`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.postcomposeEquiv_functor_obj_obj`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.Model.postcomposeEquiv_inverse_obj_obj`: object and morphism actions of postcomposition functors and equivalences.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.isModel_empty`: every functor `E ⥤ C` is a model of `empty E`.
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.isLimitBinaryProductFunctor`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.binaryProductModel`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.exists_isModel`: positive `Type`-valued model constructions for `binaryProductSketch` (via `isModel_binaryProductSketch_binaryProductFunctor`).
- `PaperLib.CategoryTheory.Limits.ProjectiveSketch.not_isModel_binaryProductSketch_const`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.not_isModel_binaryProductSketch_const_bool`, `PaperLib.CategoryTheory.Limits.ProjectiveSketch.exists_not_isModel`: negative non-model results for constant nontrivial functors on `binaryProductSketch`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Quillen Negation Monoids and Retracts of Cartesian Powers

`PaperLib.CategoryTheory.Limits.QuillenGen.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/QuillenGen/Basic.lean) · 53 public theorems · 10 definitions · 630 lines

This module develops two general categorical constructions around diagonal lifting classes under standard Lean axioms:

1. **The Quillen negation monoid** (`PaperLib.CategoryTheory.MorphismProperty.QuillenGen`, `PaperLib.CategoryTheory.MorphismProperty.quillenAct`, `PaperLib.CategoryTheory.MorphismProperty.QuillenNegationMonoid`, `PaperLib.CategoryTheory.MorphismProperty.PropertyQuillenNegationMonoid`): the right action of the two-generator free monoid `{l, r}^*` on `MorphismProperty C` by iterated left and right lifting classes (`llp` and `rlp`), the universal absorption laws `l * r * l = l` and `r * l * r = r`, the global quotient monoid `QN(C)`, the relative quotient monoid `QN(C, P₀)` of a morphism property `P₀`, and the orbit predicates `InOrbit` and `IsProperNegationOf`.
2. **Retracts of Cartesian powers** (`PaperLib.CategoryTheory.Limits.IsRetractOfPower`, `PaperLib.CategoryTheory.Limits.terminal_from_mem_llp_rlp_of_retract_power`, `PaperLib.CategoryTheory.Limits.terminal_from_mem_llp_rlp_iff_isRetractOfPower`): in any category `C` with a terminal object `⊤_ C` and `v`-small products, a morphism `X ⟶ ⊤_ C` belongs to the double orthogonal `{A ⟶ ⊤_ C}^{lr}` if and only if `X` is a retract of a Cartesian power of `A`.

**Main definitions**

- `PaperLib.CategoryTheory.MorphismProperty.QuillenGen`, `PaperLib.CategoryTheory.MorphismProperty.quillenStep`, `PaperLib.CategoryTheory.MorphismProperty.quillenAct`: generators `l`, `r` and the right action of `FreeMonoid QuillenGen` on `MorphismProperty C`.
- `PaperLib.CategoryTheory.MorphismProperty.quillenCon`, `PaperLib.CategoryTheory.MorphismProperty.QuillenNegationMonoid`: universal congruence and Quillen negation monoid `QN(C)`.
- `PaperLib.CategoryTheory.MorphismProperty.propertyQuillenCon`, `PaperLib.CategoryTheory.MorphismProperty.PropertyQuillenNegationMonoid`, `PaperLib.CategoryTheory.MorphismProperty.InOrbit`, `PaperLib.CategoryTheory.MorphismProperty.IsProperNegationOf`: orbit congruence, relative Quillen negation monoid `QN(C, P₀)`, and orbit membership predicates.
- `PaperLib.CategoryTheory.Limits.IsRetractOfPower`: predicate asserting that an object `X` is a retract of a `v`-small Cartesian power of `A`.

**Main results**

- `PaperLib.CategoryTheory.MorphismProperty.quillenCon_lrl`, `PaperLib.CategoryTheory.MorphismProperty.quillenCon_rlr`, `PaperLib.CategoryTheory.MorphismProperty.quillenCon_lr_idem`, `PaperLib.CategoryTheory.MorphismProperty.quillenCon_rl_idem`: universal absorption and alternating-idempotence laws in `QN(C)`.
- `PaperLib.CategoryTheory.MorphismProperty.quillenCon_le_propertyQuillenCon`, `PaperLib.CategoryTheory.MorphismProperty.propertyQuillenCon_le_of_inOrbit`, `PaperLib.CategoryTheory.MorphismProperty.IsProperNegationOf.isomorphisms_le`: relative congruence refinement, orbit monotonicity, and inclusion of isomorphisms in proper negations.
- `PaperLib.CategoryTheory.Limits.terminal_from_mem_llp_rlp_of_retract_power`, `PaperLib.CategoryTheory.Limits.terminal_from_mem_llp_rlp_iff_isRetractOfPower`: characterization of retracts of Cartesian powers via `{A ⟶ ⊤_ C}^{lr}`.

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*


### Twisted Arrow Categories and the Relative Twisted Arrow Poset

`PaperLib.CategoryTheory.Limits.RelTwistedArrow.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/RelTwistedArrow/Basic.lean) · 32 public theorems · 15 definitions · 468 lines

This module defines the twisted arrow category `CategoryTheory.TwistedArrow` of a category, constructs pushout and pullback operations (`CategoryTheory.SurjectionQuotient.pushoutMap`, `CategoryTheory.SurjectionQuotient.comap`) and their Galois connection on `CategoryTheory.SurjectionQuotient`, and introduces the relative twisted arrow poset $\mathrm{Tw}(I)$ (`CategoryTheory.RelTwistedArrow`) of surjection chains $(I \twoheadrightarrow J \twoheadrightarrow K)$ together with its canonical twisted-arrow equivalences.

**Main declarations**

- `CategoryTheory.TwistedArrow`, `CategoryTheory.TwistedArrow.Hom`, `CategoryTheory.TwistedArrow.homMk`, `CategoryTheory.TwistedArrow.isoMk`: twisted arrow category $\mathrm{Tw}_{\mathrm{cat}}(\mathcal{C})$ contravariant in domains and covariant in codomains.
- `CategoryTheory.SurjectionQuotient.pushoutMap`, `CategoryTheory.SurjectionQuotient.comap`, `CategoryTheory.SurjectionQuotient.comap_le_iff_le_pushoutMap`, `CategoryTheory.SurjectionQuotient.pushoutMap_comap`, `CategoryTheory.SurjectionQuotient.comap_pushoutMap_eq_inf`: pushout/pullback Galois connection and surjection identities on $Q(I)$.
- `CategoryTheory.RelTwistedArrow`, `CategoryTheory.RelTwistedArrow.topTop`, `CategoryTheory.RelTwistedArrow.botBot`, `CategoryTheory.RelTwistedArrow.equivalenceTwistedArrowOp`, `CategoryTheory.RelTwistedArrow.equivalenceTwistedArrowUnder`: poset $\mathrm{Tw}(I)$ of chains $(q_J, q_K)$ with $q_K \le q_J$ and equivalences with opposite twisted arrow categories.

**Literature-linked results**

- *theorem, close match* — Galois connection between pullback (inverse image) and pushout (coimage) of equivalence relations/quotient partitions along a surjection. (4 declarations; Davey & Priestley 2002)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Top-Source Coreflection and Inductive Pushout/Pullback Decomposition of `RelTwistedArrow`

`PaperLib.CategoryTheory.Limits.RelTwistedArrow.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/RelTwistedArrow/Decomposition.lean) · 25 public theorems · 12 definitions · 340 lines

This module constructs the top-source coreflective subcategory ${}^0\mathrm{Tw}(I)$ (`PaperLib.CategoryTheory.RelTwistedArrow.TopSourceSubcat`) with terminal object $(\top, \top)$, defines the covering subcategories $\mathrm{Tw}(I)^{> 1}$ (`CardGtOneSubcat`) and $\mathrm{Tw}(I)^{\mathrm{pt}}$ (`BotTargetSubcat`) with terminal object $(\bot, \bot)$, proves the inductive cocartesian decomposition in `Cat` together with the corresponding pushout and pullback decompositions of colimits and limits, establishes the subsingleton equivalence $\mathrm{Tw}(I) \simeq \mathrm{Discrete}\,\mathrm{PUnit}$, and provides nontrivial positive and negative witnesses for object properties of `RelTwistedArrow`, all under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.RelTwistedArrow.topSourceProp`, `PaperLib.CategoryTheory.RelTwistedArrow.TopSourceSubcat`, `PaperLib.CategoryTheory.RelTwistedArrow.topSourceIncl`, `PaperLib.CategoryTheory.RelTwistedArrow.topSourceRetract`, `PaperLib.CategoryTheory.RelTwistedArrow.topSourceAdjunction`, `PaperLib.CategoryTheory.RelTwistedArrow.isTerminalTopTop`: coreflection onto ${}^0\mathrm{Tw}(I)$ and its terminal object $(\top, \top)$.
- `PaperLib.CategoryTheory.RelTwistedArrow.cardGtOneProp`, `PaperLib.CategoryTheory.RelTwistedArrow.CardGtOneSubcat`, `PaperLib.CategoryTheory.RelTwistedArrow.botTargetProp`, `PaperLib.CategoryTheory.RelTwistedArrow.BotTargetSubcat`, `PaperLib.CategoryTheory.RelTwistedArrow.isTerminalBotBot`: downward-closed covering subcategories $\mathrm{Tw}(I)^{> 1}$ and $\mathrm{Tw}(I)^{\mathrm{pt}}$.
- `PaperLib.CategoryTheory.RelTwistedArrow.equivalencePUnit`: subsingleton equivalence with `Discrete PUnit.{1}`.

**Main results**

- `PaperLib.CategoryTheory.RelTwistedArrow.instCoreflectiveTopSourceIncl`: `Coreflective` instance for the inclusion `topSourceIncl I`.
- `PaperLib.CategoryTheory.RelTwistedArrow.cardGtOneProp_iff_one_lt_card`: cardinality characterization of $\mathrm{Tw}(I)^{> 1}$ for nonempty finite $I$.
- `PaperLib.CategoryTheory.RelTwistedArrow.isPushout_cat_inductive`, `PaperLib.CategoryTheory.RelTwistedArrow.isPushout_colimit_inductive`, `PaperLib.CategoryTheory.RelTwistedArrow.isPullback_limit_inductive`: inductive cocartesian decomposition in `Cat` and pushout/pullback decompositions of colimits and limits.

**Literature-linked results**

- *theorem, close match* — Mayer-Vietoris pushout decomposition of categories and colimits/limits over open/closed poset covers of relative twisted arrow posets. (3 declarations; Kashiwara & Schapira 2006)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Pushout/Pullback Adjunctions, Factorization Subcategories, and Fiber Equivalence

`PaperLib.CategoryTheory.Limits.RelTwistedArrow.Fiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/RelTwistedArrow/Fiber.lean) · 45 public theorems · 26 definitions · 587 lines

This module develops functoriality of `CategoryTheory.RelTwistedArrow` along maps $f : I \to I'$ via `pushoutFunctor` and `comapFunctor`, coreflective target and source-factorization subcategories (`TargetSubcat`, `FactorSubcat`, `SourceFactorSubcat`) with their adjunctions, cofinality, and zero-cofinality, and the fiberwise product equivalence $\mathrm{Tw}(I)_\phi \simeq \prod_{i' \in I'} \mathrm{Tw}(I_{i'})$ (`CategoryTheory.RelTwistedArrow.fiberEquivalence`).

**Main declarations**

- `CategoryTheory.RelTwistedArrow.pushoutFunctor`, `CategoryTheory.RelTwistedArrow.comapFunctor`, `CategoryTheory.RelTwistedArrow.full_comapFunctor`, `CategoryTheory.RelTwistedArrow.isZeroCofinal_comapFunctor`: functorial pushout and pullback along $f : I \to I'$, fullness for surjections, and zero-cofinality.
- `CategoryTheory.RelTwistedArrow.targetProp`, `CategoryTheory.RelTwistedArrow.TargetSubcat`, `CategoryTheory.RelTwistedArrow.targetAdjunction`, `CategoryTheory.RelTwistedArrow.pushoutTargetAdjunction`, `CategoryTheory.RelTwistedArrow.final_comapToTarget`: coreflective target subcategory $\mathrm{Tw}(I)^f$ and cofinality of `comapToTarget f`.
- `CategoryTheory.RelTwistedArrow.factorProp`, `CategoryTheory.RelTwistedArrow.FactorSubcat`, `CategoryTheory.RelTwistedArrow.sourceFactorProp`, `CategoryTheory.RelTwistedArrow.SourceFactorSubcat`, `CategoryTheory.RelTwistedArrow.sourceFactorAdjunction`, `CategoryTheory.RelTwistedArrow.factorSourceFactorAdjunction`, `CategoryTheory.RelTwistedArrow.final_factorToSourceFactor`, `CategoryTheory.RelTwistedArrow.isZeroCofinal_factorIncl`: factorization subcategories $\mathrm{Tw}(I)_\phi$ and ${}^\phi\mathrm{Tw}(I)$, their adjunctions, cofinality, and zero-cofinality.
- `CategoryTheory.RelTwistedArrow.MapFiber`, `CategoryTheory.RelTwistedArrow.fiberProjFunctor`, `CategoryTheory.RelTwistedArrow.glueFiberQuotient`, `CategoryTheory.RelTwistedArrow.fiberGlueFunctor`, `CategoryTheory.RelTwistedArrow.fiberEquivalence`: fiberwise projection, gluing, and categorical product equivalence over fibers of $\phi$.

**Literature-linked results**

- *theorem, close match* — Quillen/Grothendieck finality and cofinality of retraction and inclusion functors on relative twisted arrow fibers. (4 declarations; Kashiwara & Schapira 2006)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### The Span Category and Semiadditive Comparison Morphisms

`PaperLib.CategoryTheory.Limits.Span` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/Span.lean) · 85 public theorems · 23 definitions · 916 lines

This module constructs the 1-category of spans `CategoryTheory.SpanCat C` on any category `C` with pullbacks, its canonical covariant and contravariant embeddings `forward` and `backward`, pullback-preserving functorial pushforward `mapFunctor`, and the Segal comparison and scalar endomorphism structures for functors out of `SpanCat C`.

**Main declarations**

- `CategoryTheory.SpanRoof`, `SpanRoof.Equiv`, `SpanRoof.setoid`, `CategoryTheory.SpanHom`: raw spans $X \leftarrow S \rightarrow Y$, apex isomorphism equivalence, and quotient hom-types.
- `CategoryTheory.SpanCat`, `SpanCat.instCategory`, `SpanCat.homMk`: the 1-category of spans $\mathrm{Span}(C)$ with composition by pullback.
- `SpanCat.ofForward`, `SpanCat.ofBackward`, `SpanCat.forward`, `SpanCat.backward`, `SpanCat.hom_eq_backward_comp_forward`, `SpanCat.forward_comp_backward`, `SpanCat.mapFunctor`, `SpanCat.forward_comp_mapFunctor`, `SpanCat.backward_comp_mapFunctor`: embeddings, factorization, pullback base-change, and functorial pushforward.
- `SpanCat.pointSpan`, `SpanCat.scalarSpan`, `SpanCat.scalarSpan_comp`, `SpanCat.segalComparison`, `SpanCat.scalarEndo`, `SpanCat.scalarEndo_comp_functor`, `SpanCat.segalComparison_comp_functor`, `SpanCat.isIso_segalComparison_comp_functor_of_isIso_piComparison`, `SpanCat.isIso_segalComparison_comp_functor`, `SpanCat.segalComparisonTerminalIso`, `SpanCat.isIso_segalComparison_terminal`, `SpanCat.isIso_segalComparison_of_iso`, `SpanCat.isIso_segalComparison_coprod`, `SpanCat.isIso_segalComparison_of_iso_coprod`: Segal comparisons, scalar endomorphisms, postcomposition transport, terminal isomorphism, and binary coproduct splitting.
- `SpanCat.exists_ne_hom_bool_finTwo`, `SpanCat.scalarSpan_bool_ne_id`, `SpanCat.scalarSpan_bool_comp_bool`, `SpanCat.powerSetFunctor`, `SpanCat.isIso_segalComparison_powerSetFunctor`, `SpanCat.scalarEndo_powerSetFunctor_bool`, `SpanCat.not_isIso_segalComparison_const_bool`, `SpanCat.exists_nontrivial_isIso_segalComparison_bool`, `SpanCat.exists_nontrivial_not_isIso_segalComparison_bool`: concrete `[Nontrivial]` witnesses in `Type 0`.

**Literature-linked results**

- *theorem, exact match* — Factorization of every span morphism into a backward leg followed by a forward leg and Beck-Chevalley base-change functoriality. (4 declarations; Bénabou 1967)
- *theorem, close match* — Characterization of finite-product-preserving functors on Span(C) via invertibility of Segal comparison morphisms. (4 declarations; Segal 1974)

**Sources**: [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*; [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Slice Characterization and Inheritance of Strict Initial and Strict Terminal Objects

`PaperLib.CategoryTheory.Limits.StrictInitial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/StrictInitial.lean) · 55 public theorems · 30 definitions · 1,051 lines

This module establishes the slice and coslice characterizations of strict initial and strict terminal objects, proves inheritance of `HasStrictInitialObjects` and `HasStrictTerminalObjects` across comma, costructured/structured arrow, slice, and coslice categories, establishes base-change preservation of initial objects in slice categories, and exhibits positive, negative, and boundary witnesses showing the sharpness of each hypothesis.

**Main definitions**

- `PaperLib.CategoryTheory.Over.uniqueHomOfIsInitial`, `PaperLib.CategoryTheory.Over.isInitialOfIsInitial`, `PaperLib.CategoryTheory.Over.isoOfIsInitial`, `PaperLib.CategoryTheory.Over.isInitialOfIsInitialLeft`, `PaperLib.CategoryTheory.Over.isInitialMkOfIsInitial`, `PaperLib.CategoryTheory.Over.isInitialLeftOfIsInitial`, `PaperLib.CategoryTheory.Over.isInitialEquivIsInitialLeft`, `PaperLib.CategoryTheory.Over.isInitialPullbackObj`: initiality, hom-uniqueness, canonical isomorphisms, and base-change preservation in `Over` (complementing `CategoryTheory.Over.isTerminalOfIsInitial`).
- `PaperLib.CategoryTheory.Under.isInitialOfIsTerminal`, `PaperLib.CategoryTheory.Under.isTerminalOfIsTerminal`, `PaperLib.CategoryTheory.Under.uniqueHomOfIsTerminal`, `PaperLib.CategoryTheory.Under.isoOfIsTerminal`, `PaperLib.CategoryTheory.Under.isTerminalOfIsTerminalRight`, `PaperLib.CategoryTheory.Under.isTerminalMkOfIsTerminal`, `PaperLib.CategoryTheory.Under.isTerminalRightOfIsTerminal`, `PaperLib.CategoryTheory.Under.isTerminalEquivIsTerminalRight`, `PaperLib.CategoryTheory.Under.isTerminalPushoutObj`: dual coslice constructors and cobase-change preservation in `Under`.
- `PaperLib.CategoryTheory.Comma.initialMk`, `PaperLib.CategoryTheory.Comma.isInitialInitialMk`, `PaperLib.CategoryTheory.Comma.terminalMk`, `PaperLib.CategoryTheory.Comma.isTerminalTerminalMk`, `PaperLib.CategoryTheory.CostructuredArrow.isInitialMk`, `PaperLib.CategoryTheory.StructuredArrow.isTerminalMk`: initial and terminal objects in comma, costructured arrow, and structured arrow categories, together with inherited `HasInitial`, `HasTerminal`, `HasStrictInitialObjects`, `HasStrictTerminalObjects`, `PaperLib.CategoryTheory.Over.preservesColimitEmptyPullback`, and `PaperLib.CategoryTheory.Under.preservesLimitEmptyPushout` instances.

**Main results**

- `PaperLib.CategoryTheory.hasStrictInitialObjects_iff_forall_isInitial_isTerminal_over`, `PaperLib.CategoryTheory.hasStrictInitialObjects_iff_forall_isInitial_isInitial_over`, `PaperLib.CategoryTheory.hasStrictInitialObjects_iff_forall_isInitial_equiv_punit`, `PaperLib.CategoryTheory.hasStrictInitialObjects_over_tfae` (and chosen-initial variants `PaperLib.CategoryTheory.hasStrictInitialObjects_iff_forall_isTerminal_over_initial`, `PaperLib.CategoryTheory.hasStrictInitialObjects_iff_forall_isInitial_over_initial`, `PaperLib.CategoryTheory.hasStrictInitialObjects_iff_nonempty_over_initial_equiv_punit`, `PaperLib.CategoryTheory.hasStrictInitialObjects_over_initial_tfae`): slice characterizations of `HasStrictInitialObjects C`.
- `PaperLib.CategoryTheory.hasStrictTerminalObjects_iff_forall_isTerminal_isInitial_under`, `PaperLib.CategoryTheory.hasStrictTerminalObjects_iff_forall_isTerminal_isTerminal_under`, `PaperLib.CategoryTheory.hasStrictTerminalObjects_iff_forall_isTerminal_equiv_punit`, `PaperLib.CategoryTheory.hasStrictTerminalObjects_under_tfae` (and chosen-terminal variants `PaperLib.CategoryTheory.hasStrictTerminalObjects_iff_forall_isInitial_under_terminal`, `PaperLib.CategoryTheory.hasStrictTerminalObjects_iff_forall_isTerminal_under_terminal`, `PaperLib.CategoryTheory.hasStrictTerminalObjects_iff_nonempty_under_terminal_equiv_punit`, `PaperLib.CategoryTheory.hasStrictTerminalObjects_under_terminal_tfae`): dual coslice characterizations of `HasStrictTerminalObjects C`.
- `PaperLib.CategoryTheory.Comma.hasStrictInitialObjects_of_isInitial`, `PaperLib.CategoryTheory.Comma.hasStrictTerminalObjects_of_isTerminal`, `PaperLib.CategoryTheory.CostructuredArrow.hasStrictInitialObjects_of_isInitial`, `PaperLib.CategoryTheory.StructuredArrow.hasStrictTerminalObjects_of_isTerminal`, `PaperLib.CategoryTheory.Over.hasStrictInitialObjects_of_isInitial`, `PaperLib.CategoryTheory.Under.hasStrictTerminalObjects_of_isTerminal`: inheritance of strict initial and strict terminal objects.
- `PaperLib.CategoryTheory.hasStrictInitialObjects_over_int`, `PaperLib.CategoryTheory.preservesColimit_empty_over_pullback_int`, `PaperLib.CategoryTheory.isReplete_and_hasStrictInitialObjects_over_int`, `PaperLib.CategoryTheory.hasInitial_under_int`, `PaperLib.CategoryTheory.not_hasStrictInitialObjects_under_int`, `PaperLib.CategoryTheory.hasInitial_and_not_hasStrictInitialObjects_under_int`, `PaperLib.CategoryTheory.exists_hasStrictInitialObjects_not_hasStrictInitialObjects_over`: positive, negative, and three-object boundary witnesses.

**Literature-linked results**

- *theorem, exact match* — Slice and coslice characterizations of strict initial and strict terminal objects. (6 declarations; Carboni, Lack & Walters 1993; Johnstone 2002)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Carboni, Lack & Walters 1993](https://doi.org/10.1016/0022-4049(93)90035-r), *Introduction to extensive and distributive categories*


### Category of Nonempty Finite Surjections and Surjection Quotient Posets

`PaperLib.CategoryTheory.Limits.SurjectionQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/SurjectionQuotient.lean) · 106 public theorems · 44 definitions · 1,232 lines

This module develops the category of nonempty finite sets and surjective maps alongside the complete lattice of surjection quotients of a set, its finite-partition duality, principal ideal and filter cofinality, and the categorical equivalence between the opposite under-category of surjections out of a nonempty finite set and its surjection quotient poset.

**Main declarations**

- `CategoryTheory.FinSetSurj`, `CategoryTheory.FinSetSurj.Skeleton`: the category of nonempty finite sets and surjective maps, together with its skeletal small model and essential smallness across universes.
- `CategoryTheory.SurjectionQuotient`: the complete lattice of equivalence classes of surjections out of $I$ ordered by factorization ($q_2 \le q_1$ when $I \twoheadrightarrow q_2$ factors through $I \twoheadrightarrow q_1$), with canonical order isomorphisms to `OrderDual` of `Setoid` and `Finpartition`.
- `CategoryTheory.SurjectionQuotient.infRetractFunctor`, `CategoryTheory.SurjectionQuotient.supRetractFunctor`, `CategoryTheory.SurjectionQuotient.principalIdealAdjunction`, `CategoryTheory.SurjectionQuotient.principalFilterAdjunction`: infimum and supremum retractions onto principal ideals and filters with `Functor.Final` and `Functor.Initial` instances.
- `CategoryTheory.FinSetSurj.underProjFunctor`, `CategoryTheory.FinSetSurj.underSectionFunctor`, `CategoryTheory.FinSetSurj.underOpEquivalence`: the categorical equivalence $(\mathrm{Under}\,I)^{\mathrm{op}} \simeq Q(I)$ together with `CategoryTheory.Functor.Final` and `CategoryTheory.Functor.Initial` instances and the Bell number $|Q(\mathrm{Fin}\,3)| = 5$.

**Literature-linked results**

- *theorem, close match* — Universal factorization of surjections through kernel setoids, duality with finite partitions, and enumeration of partitions of a 3-element set (Bell number B_3 = 5). (4 declarations; Davey & Priestley 2002)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### The Walking Retract Category and Pullback Stability of Sections

`PaperLib.CategoryTheory.Limits.WalkingRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/WalkingRetract.lean) · 87 public theorems · 36 definitions · 1,426 lines

This module constructs the walking retract category `CategoryTheory.WalkingRetract` ($\mathbb{R}$), establishes its equivalence with retract diagrams `CategoryTheory.RetractDiagram` in any category, proves its pushout presentation $\mathbb{R} \simeq \mathbf{3} \sqcup_{\mathbf{2}} \mathbf{1}$ in `Cat`, develops object and arrow evaluation functors together with the wide subcategory `CategoryTheory.WalkingRetract.Cart` of equifibered morphisms, and proves pullback cancellation for section squares, pullback stability of sections, and the discrete fibration theorem for the cartesian retraction-arrow functor `WalkingRetract.retractionArrowCart`.

**Main declarations**

- `CategoryTheory.WalkingRetract`, `CategoryTheory.WalkingRetract.Hom`, `CategoryTheory.WalkingRetract.instSmallCategory`, `CategoryTheory.WalkingRetract.universalRetract`: the walking retract category with objects `r`, `c`, generating section `d2 : r ⟶ c`, retraction `d0 : c ⟶ r`, idempotent `e = d0 ≫ d2 : c ⟶ c`, finite hom-set cardinalities (`1, 1, 1, 2`), and universal retract exhibit.
- `CategoryTheory.RetractDiagram`, `CategoryTheory.RetractDiagram.Hom`, `CategoryTheory.WalkingRetract.ofRetract`, `CategoryTheory.WalkingRetract.toRetract`, `CategoryTheory.WalkingRetract.ofRetractArrow`, `CategoryTheory.WalkingRetract.functorEquivRetractDiagram`: retract diagrams, morphisms, and the equivalence `(WalkingRetract ⥤ C) ≌ RetractDiagram C`.
- `CategoryTheory.WalkingRetract.d1Functor`, `CategoryTheory.WalkingRetract.toOneFunctor`, `CategoryTheory.WalkingRetract.qFunctor`, `CategoryTheory.WalkingRetract.jFunctor`, `CategoryTheory.WalkingRetract.pushoutFunctorEquiv`, `CategoryTheory.WalkingRetract.isPushout_cat`, `CategoryTheory.WalkingRetract.fullyFaithfulWhiskeringLeftQ`: strict pushout presentation $\mathbb{R} \simeq \mathbf{3} \sqcup_{\mathbf{2}} \mathbf{1}$ in `Cat` and full faithfulness of precomposition along `qFunctor`.
- `CategoryTheory.WalkingRetract.evalR`, `CategoryTheory.WalkingRetract.evalC`, `CategoryTheory.WalkingRetract.retractionArrow`, `CategoryTheory.WalkingRetract.sectionArrow`, `CategoryTheory.WalkingRetract.equifiberedMorphismProperty`, `CategoryTheory.WalkingRetract.Cart`: evaluation functors and the wide subcategory of equifibered morphisms of retract diagrams.
- `CategoryTheory.isPullback_section_of_isPullback_retraction`, `CategoryTheory.IsPullback.pullbackSection`, `CategoryTheory.IsPullback.isPullback_pullbackSection`, `CategoryTheory.WalkingRetract.equifibered_iff_isPullback_retraction`, `CategoryTheory.WalkingRetract.retractionArrowCart`, `CategoryTheory.WalkingRetract.isDiscreteFibration_retractionArrowCart`: automatic pullback of section squares, pullback stability of sections, retraction-square characterization of equifibered morphisms, and the discrete fibration property of `retractionArrowCart`.
- `CategoryTheory.WalkingRetract.not_isIso_e`, `CategoryTheory.WalkingRetract.exists_nontrivial_equifiberedMorphismProperty`, `CategoryTheory.WalkingRetract.exists_nontrivial_not_equifiberedMorphismProperty`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Pushout presentation of the walking retract category and equifibered/cartesian pullback characterizations of retract morphisms. (4 declarations; Lurie 2009)

**Sources**: [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; Riehl 2017, *Category theory in context*


### Weak Pullbacks, Beck--Chevalley Calculus, and Difunctional Relations

`PaperLib.CategoryTheory.Limits.WeakPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/WeakPullback.lean) · 56 public theorems · 9 definitions · 726 lines

This module develops a `CommSq`-based categorical API for weak pullback squares (`CategoryTheory.IsWeakPullback`), their equivalence with weak-pullback preservation (`CategoryTheory.IsWeakPullback.preservesWeakPullbacks_iff`, `CategoryTheory.Functor.PreservesWeakPullbacks.map_isWeakPullback`), elementwise, split-epi, and Beck--Chevalley characterizations in `Type u` (`CategoryTheory.isWeakPullback_types_iff`, `CategoryTheory.isWeakPullback_types_iff_splitEpi`, `CategoryTheory.isWeakPullback_types_iff_cograph_comp_graph`), the relational adjunction laws between `Function.graph` and `PaperLib.Function.cograph` (`CategoryTheory.graph_leftAdjoint_cograph`, `CategoryTheory.splitEpi_cograph_comp_graph`, `CategoryTheory.splitMono_graph_comp_cograph`), and Riguet's theory of difunctional relations and relational collages (`SetRel.IsDifunctional`, `SetRel.collage`, `SetRel.collageLift`, `SetRel.isDifunctional_iff_exists_cospan`, `SetRel.isWeakPullback_collage_of_isDifunctional`), with `ULift.{u} Bool` separating witnesses.

**Main definitions**

- `CategoryTheory.IsWeakPullback`, `CategoryTheory.IsWeakPullback.cone`, `CategoryTheory.IsWeakPullback.isWeakLimit`, `CategoryTheory.IsWeakPullback.lift`: `CommSq`-based weak pullback squares and mediating lifts.
- `SetRel.IsDifunctional`: Riguet's difunctional binary relations `R.comp (R.inv.comp R) ≤ R`.
- `SetRel.collage`, `SetRel.collageInl`, `SetRel.collageInr`, `SetRel.collageLift`: relational collage (cotabulator) pushouts in `Type u` and their universal mediating maps.

**Main results**

- `CategoryTheory.IsPullback.isWeakPullback`, `CategoryTheory.IsWeakPullback.flip`, `CategoryTheory.IsWeakPullback.flip_iff`, `CategoryTheory.IsWeakPullback.of_iso`, `CategoryTheory.IsWeakPullback.isWeakPullback_iff_isSplitEpi_pullbackLift`: closure, symmetry, isomorphism invariance, and split-epimorphism criterion for weak pullback squares.
- `CategoryTheory.IsWeakPullback.preservesWeakPullbacks_iff`, `CategoryTheory.Functor.PreservesWeakPullbacks.map_isPullback`, `CategoryTheory.IsWeakPullback.map`, `CategoryTheory.Functor.PreservesWeakPullbacks.map_isWeakPullback`: preservation of weak pullbacks by functors.
- `CategoryTheory.isWeakPullback_types_iff`, `CategoryTheory.isWeakPullback_types_iff_splitEpi`, `CategoryTheory.isWeakPullback_types_iff_surjective`, `CategoryTheory.isWeakPullback_types_iff_cograph_comp_graph`: elementwise, split-epi, surjectivity, and Beck--Chevalley characterizations of weak pullbacks in `Type u`.
- `CategoryTheory.id_le_graph_comp_cograph`, `CategoryTheory.cograph_comp_graph_le_id`, `CategoryTheory.graph_leftAdjoint_cograph`, `CategoryTheory.splitEpi_cograph_comp_graph`, `CategoryTheory.splitMono_graph_comp_cograph`: graph/cograph unit, counit, and inverse laws.
- `SetRel.isDifunctional_iff`, `SetRel.IsEquiv.isDifunctional`, `SetRel.isDifunctional_inv`, `SetRel.isDifunctional_graph_comp_cograph`: basic closure and zigzag characterization of difunctional relations.
- `SetRel.isPushout_collage`, `SetRel.collageLift_unique`, `SetRel.isDifunctional_iff_eq_graph_collageInl_comp_cograph_collageInr`, `SetRel.isDifunctional_iff_exists_cospan`, `SetRel.isWeakPullback_collage_iff_isDifunctional`, `SetRel.isWeakPullback_collage_of_isDifunctional`: cotabulator universal property and the Riguet--Carboni--Kelly--Wood characterization of difunctionality.
- `CategoryTheory.exists_isWeakPullback_not_isPullback`, `SetRel.exists_isDifunctional_not_isEquiv`, `SetRel.exists_not_isDifunctional`: separation witnesses on `ULift.{u} Bool`.

**Literature-linked results**

- *theorem, exact match* — Characterization of weak pullbacks in Set via relation composition and equivalence between difunctionality of a relation and the weak pullback property of its pushout collage. (5 declarations; Freyd & Scedrov 1990)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Riguet 1948](https://doi.org/10.24033/bsmf.1401), *Relations binaires, fermetures, correspondances de Galois*; [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Zero-Cofinal and Zero-Initial Functors: Definitions, Closure, and Witnesses

`PaperLib.CategoryTheory.Limits.ZeroCofinal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ZeroCofinal/Basic.lean) · 24 public theorems · 3 definitions · 312 lines

This module defines zero-cofinal and zero-initial functors (`CategoryTheory.Functor.IsZeroCofinal` and `CategoryTheory.Functor.IsZeroInitial`), establishes their morphism-closure characterizations, opposite-category duality, essential-surjectivity sufficiency, invariance under natural isomorphism, stability under composition with full functors and Cartesian products, and provides positive and negative `[Nontrivial]` witnesses.

**Main declarations**

- `CategoryTheory.Functor.IsZeroCofinal`, `CategoryTheory.Functor.IsZeroInitial`: zero-cofinal and zero-initial functors whose costructured or structured comma categories vanish outside the essential image.
- `CategoryTheory.Functor.isZeroCofinal_iff_forall_hom_mem_essImage`, `CategoryTheory.Functor.isZeroInitial_iff_forall_hom_mem_essImage`: characterization in terms of morphisms out of or into the essential image.
- `CategoryTheory.Functor.isZeroCofinal_op_iff`, `CategoryTheory.Functor.isZeroInitial_op_iff`, `CategoryTheory.Functor.IsZeroCofinal.of_essSurj`, `CategoryTheory.Functor.IsZeroInitial.of_essSurj`, `CategoryTheory.Functor.IsZeroCofinal.of_natIso`, `CategoryTheory.Functor.IsZeroInitial.of_natIso`, `CategoryTheory.Functor.IsZeroCofinal.comp`, `CategoryTheory.Functor.IsZeroInitial.comp`, `CategoryTheory.Functor.IsZeroCofinal.prod`, `CategoryTheory.Functor.IsZeroInitial.prod`: duality and closure properties.
- `CategoryTheory.Functor.exists_nontrivial_isZeroCofinal`, `CategoryTheory.Functor.exists_nontrivial_not_isZeroCofinal`, `CategoryTheory.Functor.exists_nontrivial_isZeroInitial`, `CategoryTheory.Functor.exists_nontrivial_not_isZeroInitial`: nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Sieve/cosieve closure characterizations, opposite duality, and stability under composition and products for sieve/cosieve embeddings. (5 declarations; Kashiwara & Schapira 2006)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Pushout and Pullback Decompositions of Covered Index Categories

`PaperLib.CategoryTheory.Limits.ZeroCofinal.Cover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ZeroCofinal/Cover.lean) · 11 public theorems · 10 definitions · 519 lines

This module establishes cocartesian pushout decompositions in `CategoryTheory.Cat` for an index category covered by two downward-closed full subcategories, together with the induced pushout decomposition of colimits and pullback decomposition of opposite limits.

**Main declarations**

- `CategoryTheory.ObjectProperty.isPushout_cat_of_cover`: cocartesian decomposition in `CategoryTheory.Cat` for two downward-closed full subcategories covering an index category.
- `CategoryTheory.ObjectProperty.colimitPreInfLeft`, `CategoryTheory.ObjectProperty.colimitPreInfRight`, `CategoryTheory.ObjectProperty.isPushout_colimit_of_cover`: comparison morphisms and pushout decomposition of colimits over a covered index category.
- `CategoryTheory.ObjectProperty.limitPreInfLeft`, `CategoryTheory.ObjectProperty.limitPreInfRight`, `CategoryTheory.ObjectProperty.isPullback_limit_of_cover`: comparison morphisms and pullback decomposition of opposite limits over a covered index category.

**Literature-linked results**

- *theorem, close match* — Mayer-Vietoris pushout of colimits and pullback of limits across a pair of sieve/cosieve full subcategories covering an index category. (3 declarations; Kashiwara & Schapira 2006)

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Riehl 2017, *Category theory in context*


### Pointwise Kan Extensions and Colimit/Limit Restriction for Zero-Cofinal Functors

`PaperLib.CategoryTheory.Limits.ZeroCofinal.KanExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Limits/ZeroCofinal/KanExtension.lean) · 30 public theorems · 10 definitions · 575 lines

This module develops pointwise left and right Kan extension existence, initial/terminal/zero evaluation outside the essential image, unit/counit evaluation isomorphisms, and colimit/limit restriction isomorphisms along fully faithful zero-cofinal and zero-initial functors.

**Main declarations**

- `CategoryTheory.Functor.hasPointwiseLeftKanExtensionAt_of_isZeroCofinal`, `CategoryTheory.Functor.hasPointwiseLeftKanExtension_of_isZeroCofinal`, `CategoryTheory.Functor.isInitialPointwiseLeftKanExtensionObj`, `CategoryTheory.Functor.isZero_pointwiseLeftKanExtension_obj_of_isZeroCofinal`, `CategoryTheory.Functor.pointwiseLeftKanExtensionObjIso`, `CategoryTheory.Functor.isPointwiseLeftKanExtensionOfIsZeroCofinal`, `CategoryTheory.Functor.isLeftKanExtension_of_isZeroCofinal`, `CategoryTheory.Functor.colimitPointwiseLeftKanExtensionIso`, `CategoryTheory.Functor.hasColimit_iff_of_isZeroCofinal`, `CategoryTheory.Functor.isIso_colimit_pre_of_isZeroCofinal`, `CategoryTheory.Functor.isIso_colimit_pre_of_isZeroCofinal_of_isZero`: pointwise left Kan extension and colimit restriction invariance along zero-cofinal functors.
- `CategoryTheory.Functor.hasPointwiseRightKanExtensionAt_of_isZeroInitial`, `CategoryTheory.Functor.hasPointwiseRightKanExtension_of_isZeroInitial`, `CategoryTheory.Functor.isTerminalPointwiseRightKanExtensionObj`, `CategoryTheory.Functor.isZero_pointwiseRightKanExtension_obj_of_isZeroInitial`, `CategoryTheory.Functor.pointwiseRightKanExtensionObjIso`, `CategoryTheory.Functor.isPointwiseRightKanExtensionOfIsZeroInitial`, `CategoryTheory.Functor.isRightKanExtension_of_isZeroInitial`, `CategoryTheory.Functor.limitPointwiseRightKanExtensionIso`, `CategoryTheory.Functor.hasLimit_iff_of_isZeroInitial`, `CategoryTheory.Functor.isIso_limit_pre_of_isZeroInitial`, `CategoryTheory.Functor.isIso_limit_pre_of_isZeroInitial_of_isZero`: pointwise right Kan extension and limit restriction invariance along zero-initial functors.

**Literature-linked results**

- *theorem, close match* — Extension by zero along open/closed sieve embeddings and colimit/limit invariance for diagrams vanishing outside the subcategory. (6 declarations; Kashiwara & Schapira 2006)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Riehl 2017, *Category theory in context*


